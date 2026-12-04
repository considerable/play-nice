# Second milestone: secure app traffic with HTTPS

Secure browser-to-app traffic in the customer deployment with a certificate that does not add a certificate purchase cost. Prefer Let's Encrypt with automatic issuance and renewal when it fits the deployment; compare alternatives such as AWS Certificate Manager only if you include any additional infrastructure costs. Do not present the certificate as making the whole deployment free.

## Discovery and design

- Follow the repository `AGENTS.md` and `app/AGENTS.md`. Inspect the current app, deployment files, domain assumptions, and available checks before choosing an implementation.
- Summarize the proposed TLS termination point, certificate lifecycle, required DNS and network prerequisites, operational cost, and acceptance criteria before editing.
- Treat `play-nice.org` as the public GitHub Pages rules registry, not as the app hostname. Do not repoint its DNS, change its Pages settings, or issue an app certificate for it.
- Target a customer-controlled hostname. If no hostname or deployment environment is defined, make the deployment configurable and document the missing customer-specific values rather than inventing them.

## Implementation and security requirements

- Keep changes within `app/`. Do not change live DNS, firewall/security-group rules, cloud resources, deployments, or files under `infra/` as part of this task.
- If HTTPS requires new or changed infrastructure outside `app/`, report the exact proposed changes and stop for the owner's direction. The current infrastructure declaration/reconciler does not manage the customer app's compute or networking; do not expand its managed resources or mutate live state.
- Provide a production HTTPS path with automatic certificate renewal, HTTP-to-HTTPS redirection, and only the narrowly required ACME challenge handling. Keep local development usable without a public hostname or production certificate.
- Configure the application and reverse proxy so TLS termination does not make client identity or scheme headers spoofable. Trust forwarded headers only from the configured proxy; keep the app listener private behind that proxy where the deployment supports it.
- Add appropriate secure transport headers deliberately. Do not enable long-lived HSTS until the documented hostname and HTTPS deployment have been verified, and avoid settings that could lock a customer into a broken hostname.
- Keep private keys, issued certificates, ACME account state, credentials, and customer data out of Git and logs. Persist certificate state only in appropriately restricted deployment storage.
- Use current official documentation for the selected certificate/proxy/cloud service. Do not obtain or install a production certificate during development or tests.

## Verification and handoff

- Add focused tests or configuration validation for the HTTPS redirect, proxy/header trust, and relevant security behavior. Use a local or staging-safe path; never require a real customer domain or production certificate for tests.
- Use the project-local Python virtual environment as specified in `app/AGENTS.md` for Python commands. Never install into system Python.
- Run relevant app tests and checks, inspect the full diff, and make no more than five repair rounds after the initial implementation. Report checks and any assumptions or remaining deployment prerequisites.
- Open or update a pull request for owner review. Do not merge, deploy, issue a production certificate, or change live infrastructure. Stop for the owner's decision on any customer-specific DNS or network prerequisites.
