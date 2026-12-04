# Application Agentic SDL

This directory contains the Play Nice browser application. GitHub Copilot is the implementation agent when the owner assigns an app task; it is not an approver, merger, deployer, or infrastructure operator. Follow the repository-root `AGENTS.md` and the task brief named by the owner.

## Product outcome

Help people track workplace commitments, see when a pending decision threatens a delivery date, inspect the evidence behind an alert, and prepare a considerate follow-up for their own review. Do not send messages automatically. Customer records, attachments, extracted text, identities, and alerts stay in the customer's deployment.

The public rules registry is a read-only dependency. Its canonical patterns and remedies are the source-specific Markdown files under `docs/`, readable by both people and agents. The app may validate, cache, index, or compile those sources for efficient use, but must preserve attribution and traceability to the Markdown file and source commit. Do not move the canonical rules into an opaque database, hosted CMS, or proprietary format. Embedded JSON blocks inside Markdown are allowed when they make structured fields clearer and more reliable for agents and people.

## Design and technology choices

- Own the product and visual design. Make deliberate, high-quality choices for layout, typography, color, density, wording, and interactions; do not settle for unstyled browser defaults or mechanically copy a supplied screenshot.
- The current implementation is a prototype, not an architectural contract. You may replace its interface, server, language, framework, templates, build tools, or container setup when that is the simplest maintainable way to satisfy the assigned outcome.
- Choose the fewest moving parts that serve both people and agents well. Keep canonical rules transparent and human-editable; use structured data or a generated artifact only when it is reproducible from and subordinate to the Markdown source.
- Explain substantial stack changes in the pull request. Avoid paid services, external CDNs, remote fonts, and unnecessary third-party runtime dependencies unless the owner approves them.

## Delivery workflow

- Read root and app guidance, the assigned task, the current app, deployment files, and available checks before designing. Put a concise design direction and acceptance criteria in the PR description, then implement without waiting for style preferences; the owner has delegated those decisions to Copilot.
- Use fictional records in fixtures and demos. Do not access customer data or commit personal data, secrets, private keys, certificates, credentials, or local database files.
- Keep app and deployment changes in `app/`. Add the required concise dated entry to the repository-root `CHANGELOG.md` in the same PR; that is the routine exception to app-only scope. Do not change `docs/` registry content, `infra/`, live DNS, cloud resources, deployments, or production customer data.
- For visual changes, inspect the rendered app at desktop and narrow/mobile widths using available local preview or browser tools. Check semantics, keyboard operation, visible focus, readable contrast, and responsive behavior; include screenshots in the PR when available.
- Run relevant tests and a production build using tools appropriate to the chosen stack. Do not assume Python or create a Python virtual environment unless the selected stack requires it.
- When the app is containerized, a successful Compose configuration parse is not runtime verification. Build the image, start the full app and edge stack, confirm services remain running without restart loops, and exercise the app through the published local edge. Verify HTTP redirects to HTTPS, HTTPS returns the page, and every CSS/JavaScript asset referenced by that page returns successfully with the expected content type. Inspect startup and proxy logs for errors. Run desktop and narrow/mobile browser checks against this containerized app, not only a development server.
- Docker runtime verification is a completion requirement for container changes. If the Docker daemon is unavailable, do not report the task as complete or present the PR as ready for approval; keep it draft/unverified and state the exact blocker and remaining check for the owner.
- Make no more than five focused repair rounds after the initial implementation. Inspect the final diff and report the design rationale, stack choice, checks, limitations, and deployment prerequisites.
- Open or update a pull request to `main` for the authenticated `considerable` owner. Request owner review where available. Never approve or merge the PR, publish a release, issue a production certificate, or deploy it. If an owner decision or external prerequisite is missing, explain it and stop at that boundary.
