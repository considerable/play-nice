# Changelog

All notable changes to Play Nice—including the public rules registry, Pages site, application, and managed infrastructure—are recorded here.

## 2026-12-03

### Organizer app

- Rebuilt the organizer prototype as a polished responsive commitment desk, with prominent deadline urgency, source evidence, editable follow-up drafts, accessible landmarks and focus states, and local copy controls. Preserved fictional alert behavior for pending, received, and distant approvals and rebuilt the visual experience with FastAPI, Jinja, and dependency-free CSS/JavaScript.
- Fixed the Docker/Caddy runtime path: the app image now includes templates and static assets, installs runtime dependencies without triggering package discovery, exposes a container health check, waits for app health before Caddy starts, and supports a loopback-only local browser override. Verified the image builds, app and edge remain healthy/running, HTTP redirects to HTTPS, HTTPS serves the page, and CSS/JavaScript assets return 200 with correct content types.
- Added the first FastAPI organizer prototype, showing a fictional pending approval, its delivery cutoff and supporting event, and a follow-up draft.
- Added a Docker/Caddy HTTPS deployment path for customer-controlled hostnames, with automatic certificate issuance and renewal, HTTP-to-HTTPS redirection, security headers, and a private non-root app container.
- Fixed container source-file permissions and verified the app runs as UID 10001. All 8 app tests passed; the local Docker smoke test returned HTTP 308 and HTTPS 200. No production hostname, certificate, DNS, or deployment was changed.
- Replaced framework-specific app instructions and completed milestone prompts with framework-neutral guidance and a clean-start rebuild brief. Copilot owns visual and technology choices while canonical, human- and agent-readable rules remain in Markdown, with embedded JSON allowed for structured fields.
- Made Compose container startup, rendered-page asset checks, logs, and desktop/mobile inspection mandatory Copilot acceptance checks; config parsing or development-server previews alone cannot complete a containerized app task.

## 2026-12-02

### Source-specific rules research

- Added separate `*-rules.md` research files for CCOHS, Acas, the Workplace Bullying Institute, *Difficult Conversations*, *Crucial Conversations*, and *The Bully at Work*.
- Kept overlapping candidates in each source file with source-qualified IDs and explicit scope, jurisdiction, and attribution limits.
- Updated registry guidance, the README, and the Pages landing page to describe the source-per-file model.

### Agentic Infrastructure as Code

- Added `infra/state.json` as the machine-readable authority for managed GitHub, Pages, HTTPS, and Route 53 state.
- Added an idempotent plan/apply reconciler with account checks, root-credential refusal, scoped DNS updates, and post-apply drift verification.
- Added repository-wide agent policy, an operations runbook, and unit tests for declaration validation and DNS normalization.
- Colocated the infrastructure runbook at `infra/OPERATIONS.md` with the desired state, reconciler, and tests.

### Public registry origin

- Established [`considerable/play-nice`](https://github.com/considerable/play-nice) as the public, owner-maintained source repository.
- Established [`docs/stefanie-costi-rules.md`](https://github.com/considerable/play-nice/blob/main/docs/stefanie-costi-rules.md) as the canonical human- and agent-readable rules file.
- Configured GitHub Pages and Route 53 for `play-nice.org`.
- Enabled GitHub Pages HTTPS enforcement after certificate issuance; HTTP traffic redirects to the canonical HTTPS site as edge caches refresh.
- Renamed `registry/` to `docs/`, renamed `website/` to `app/`, and made `docs/` the GitHub Pages publishing source.
- Added a visual Pages landing page and explicit Mermaid initialization so architecture and publication-flow diagrams render in browsers.
- Designated [`https://play-nice.org/stefanie-costi-rules.md`](https://play-nice.org/stefanie-costi-rules.md) as the stable download URL for the Markdown registry. HTTPS is canonical; requests made over HTTP should redirect to HTTPS after GitHub finishes provisioning the domain certificate.
- Kept [`https://play-nice.org/`](https://play-nice.org/) as the human-facing landing page. The GitHub source file remains authoritative if the rendered site or download endpoint differs from the repository.
