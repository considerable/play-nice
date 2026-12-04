# Play Nice app

This directory contains the browser app and its deployment configuration. The prototype currently runs as a private container behind Caddy; Copilot may replace or simplify that implementation while carrying out the rebuild brief. Keep this README aligned with the implementation that is actually committed.

## Run locally with Docker

From the repository root:

```sh
APP_HOSTNAME=localhost docker compose -f app/compose.yaml up --build -d
```

Open [https://localhost](https://localhost). Caddy uses a local certificate authority for `localhost`; macOS browsers may warn until that local root certificate is deliberately trusted on this Mac. Local development must not request a public certificate.

Check the local endpoints:

```sh
curl -I http://localhost/
curl -kI https://localhost/
```

HTTP should redirect to HTTPS and the HTTPS request should return the app response. The `-k` flag is only for checking the local certificate; do not use it for production endpoints.

Stop the local stack with:

```sh
docker compose -f app/compose.yaml down
```

For browser-layout inspection only, the loopback override exposes the app
container directly at `http://127.0.0.1:8000` while Caddy continues to verify
the local HTTP/HTTPS edge:

```sh
APP_HOSTNAME=localhost docker compose \
  -f app/compose.yaml \
  -f app/compose.local-browser.yaml \
  up --build -d
```

The override is not for production. The base Compose deployment keeps the app
listener unpublished and routes browser traffic through Caddy.

## Customer deployment boundary

- Use a customer-controlled hostname, not `play-nice.org`, which belongs to the public rules registry and Pages site.
- A publicly trusted certificate needs a real hostname under the customer's control and successful public validation. DNS, public ports, certificate issuance, and deployment are customer/owner operations; this repository change does not perform them.
- Keep certificate and ACME state in restricted persistent deployment storage, outside Git. Keep the app listener private behind the HTTPS edge and trust forwarded headers only from the configured proxy.
- Do not increase HSTS duration or declare production HTTPS verified until the actual hostname and HTTPS path have been checked.

## Rules data boundary

The canonical rules and remedies remain in the source-specific Markdown files under `docs/`. Embed JSON in those Markdown files where explicit machine-readable fields help, and keep any app index, cache, or compiled representation traceable to its Markdown file and Git commit. Derived forms are not a second source of truth.
