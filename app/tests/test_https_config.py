from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


APP_DIR = Path(__file__).resolve().parents[1]


def test_index_has_secure_transport_headers_without_hsts():
    response = TestClient(app).get("/")

    assert response.status_code == 200
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["referrer-policy"] == "no-referrer"
    assert response.headers["x-frame-options"] == "DENY"
    assert "camera=()" in response.headers["permissions-policy"]
    assert "strict-transport-security" not in response.headers


def test_caddy_configuration_enables_automatic_https_and_private_proxy():
    caddyfile = (APP_DIR / "Caddyfile").read_text()

    assert "{$APP_HOSTNAME:localhost}" in caddyfile
    assert "reverse_proxy app:8000" in caddyfile
    assert 'Strict-Transport-Security "max-age=300"' in caddyfile
    assert "/.well-known/acme-challenge" not in caddyfile


def test_compose_keeps_app_private_and_exposes_proxy_ports():
    compose = (APP_DIR / "compose.yaml").read_text()
    dockerfile = (APP_DIR / "Dockerfile").read_text()

    assert '"80:80"' in compose
    assert '"443:443"' in compose
    assert "172.16.0.0/12" in dockerfile
    assert "COPY static ./static" in dockerfile
    assert "healthcheck:" in compose
    app_service = compose.split("  app:", 1)[1].split("  proxy:", 1)[0]
    assert "ports:" not in app_service


def test_local_browser_override_uses_loopback_only():
    override = (APP_DIR / "compose.local-browser.yaml").read_text()

    assert '"127.0.0.1:8000:8000"' in override
