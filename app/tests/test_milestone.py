from datetime import datetime

from fastapi.testclient import TestClient

from app.main import FICTIONAL_TIMELINE, app, build_follow_up, detect_pending_approvals


def test_detects_pending_approval_near_cutoff():
    alerts = detect_pending_approvals(
        FICTIONAL_TIMELINE,
        datetime(2026, 12, 3, 9, 0),
    )

    assert len(alerts) == 1
    assert alerts[0]["id"] == "evt-001"
    assert alerts[0]["hours_until_cutoff"] == 32.0


def test_received_approval_before_cutoff_produces_no_alert():
    event = dict(FICTIONAL_TIMELINE[0], status="received")

    alerts = detect_pending_approvals(
        [event],
        datetime(2026, 12, 3, 9, 0),
    )

    assert alerts == []


def test_pending_approval_outside_window_produces_no_alert():
    event = dict(
        FICTIONAL_TIMELINE[0],
        cutoff=datetime(2026, 12, 10, 17, 0),
    )

    alerts = detect_pending_approvals(
        [event],
        datetime(2026, 12, 3, 9, 0),
    )

    assert alerts == []


def test_follow_up_names_cutoff_and_requests_decision():
    alert = detect_pending_approvals(
        FICTIONAL_TIMELINE,
        datetime(2026, 12, 3, 9, 0),
    )[0]

    draft = build_follow_up(alert)

    assert "Friday at 5:00 PM" in draft
    assert "when the decision will be made" in draft
    assert "anything may need to move" in draft


def test_index_shows_alert_evidence_and_draft():
    response = TestClient(app).get("/")

    assert response.status_code == 200
    assert "Needs attention" in response.text
    assert "Release approval requested" in response.text
    assert "Source evidence" in response.text
    assert "Request sent to Morgan Lee" in response.text
    assert "Follow-up draft" in response.text
    assert 'id="follow-up"' in response.text
    assert 'Nothing is sent automatically' in response.text


def test_false_alert_events_are_still_visible_without_alerts():
    received = dict(FICTIONAL_TIMELINE[2])
    distant = dict(FICTIONAL_TIMELINE[3])

    alerts = detect_pending_approvals(
        [received, distant],
        datetime(2026, 12, 3, 9, 0),
    )

    assert alerts == []


def test_page_includes_accessible_landmarks_and_mobile_stylesheet():
    response = TestClient(app).get("/")
    stylesheet = TestClient(app).get("/static/styles.css")

    assert 'href="#main-content"' in response.text
    assert 'id="main-content"' in response.text
    assert 'aria-labelledby="attention-heading"' in response.text
    assert 'aria-label="Timeline summary"' in response.text
    assert stylesheet.status_code == 200
    assert "@media (max-width: 700px)" in stylesheet.text
