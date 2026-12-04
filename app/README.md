# Play Nice organizer deployment

The production browser-facing edge uses Caddy. Caddy terminates TLS, automatically
obtains and renews Let’s Encrypt certificates for a public customer hostname,
redirects HTTP to HTTPS, and proxies requests to the private FastAPI container.

## Prerequisites

- A customer-controlled DNS A or AAAA record for the app hostname.
- TCP ports 80 and 443 reachable from the public internet.
- A VM with a persistent Docker volume for Caddy certificate state.
- A writable Caddy data volume and a Docker host that can resolve `app`.

Do not use `play-nice.org` as the app hostname; it is the public rules registry.

## Local development

The app can run directly over HTTP without Caddy:

```sh
app/.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Docker deployment

Copy the example environment file, set the customer hostname, and start the stack:

```sh
cp app/.env.example app/.env
docker compose --env-file app/.env -f app/compose.yaml up -d
```

For a public hostname, Caddy requires DNS and public ports 80 and 443 before it
can issue a certificate. The stack does not issue or install a certificate during
development or tests. Caddy stores certificate and ACME state in named Docker
volumes. Do not add private keys or credentials to Git.

The app container has no published host port. Caddy is the only service listening
externally. Uvicorn trusts Docker's private 172.16.0.0/12 proxy range. If the
deployment proxy network differs, set it deliberately in `app/Dockerfile` before
deploying.

The 300-second HSTS duration is short and can be increased only after the
documented hostname and HTTPS deployment have been verified. HSTS is not enabled
in local HTTP responses.
