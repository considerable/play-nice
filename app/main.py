from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterable

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI(title="Play Nice")
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")

@app.middleware("http")
async def add_secure_transport_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response

FICTIONAL_TIMELINE = [
    {
        "id": "evt-001",
        "timestamp": datetime(2026, 12, 1, 9, 30),
        "kind": "approval_request",
        "subject": "Release approval requested",
        "summary": "Request sent to Morgan Lee for approval of the Friday release.",
        "actor": "Avery Chen",
        "cutoff": datetime(2026, 12, 4, 17, 0),
        "status": "pending",
    },
    {
        "id": "evt-002",
        "timestamp": datetime(2026, 12, 2, 14, 15),
        "kind": "reminder",
        "subject": "Approval reminder sent",
        "summary": "A reminder noted that approval is required before the release cutoff.",
        "actor": "Avery Chen",
        "cutoff": datetime(2026, 12, 4, 17, 0),
        "status": "pending",
    },
    {
        "id": "evt-003",
        "timestamp": datetime(2026, 11, 28, 10, 45),
        "kind": "approval_request",
        "subject": "Vendor access approval received",
        "summary": "Morgan Lee approved vendor access before the Wednesday cutoff.",
        "actor": "Morgan Lee",
        "cutoff": datetime(2026, 12, 2, 12, 0),
        "status": "received",
    },
    {
        "id": "evt-004",
        "timestamp": datetime(2026, 12, 3, 11, 20),
        "kind": "approval_request",
        "subject": "Budget review requested",
        "summary": "Request sent for budget review, with a cutoff later in the month.",
        "actor": "Avery Chen",
        "cutoff": datetime(2026, 12, 18, 17, 0),
        "status": "pending",
    },
]


def detect_pending_approvals(
    events: Iterable[dict],
    as_of: datetime,
    warning_window: timedelta = timedelta(days=2),
) -> list[dict]:
    alerts = []
    for event in events:
        cutoff = event.get("cutoff")
        if (
            cutoff is None
            or event.get("kind") != "approval_request"
            or event.get("status") != "pending"
        ):
            continue
        if as_of <= cutoff <= as_of + warning_window:
            alert = dict(event)
            alert["hours_until_cutoff"] = round(
                (cutoff - as_of).total_seconds() / 3600,
                1,
            )
            alerts.append(alert)
    return sorted(alerts, key=lambda alert: alert["cutoff"])


def build_follow_up(alert: dict) -> str:
    cutoff = alert["cutoff"].strftime("%A at %-I:%M %p")
    return (
        f"Hi Morgan, could you share an update on the approval for "
        f"{alert['subject'].lower()}? The delivery cutoff is {cutoff}. "
        "Please let me know when the decision will be made and whether "
        "anything may need to move."
    )


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    as_of = datetime(2026, 12, 3, 9, 0)
    alerts = detect_pending_approvals(FICTIONAL_TIMELINE, as_of)
    supporting_event = next(
        (
            event
            for event in FICTIONAL_TIMELINE
            if event["id"] == alerts[0]["id"]
        ),
        None,
    ) if alerts else None
    draft = build_follow_up(alerts[0]) if alerts else None
    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "alerts": alerts,
            "supporting_event": supporting_event,
            "draft": draft,
            "as_of": as_of,
            "FICTIONAL_TIMELINE": FICTIONAL_TIMELINE,
        },
    )
