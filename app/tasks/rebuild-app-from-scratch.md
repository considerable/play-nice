# Rebuild the Play Nice app from scratch

Redesign and rebuild the prototype in `app/` as a polished, usable browser experience. The owner is deliberately leaving the visual direction and implementation choices to Copilot. Make those choices yourself and carry the work through implementation and testing; do not pause to ask the owner to pick a palette, layout, or framework.

## Product job

Help a person track workplace commitments and dated events, notice a pending decision approaching a delivery cutoff, understand the evidence behind that alert, and prepare a considerate follow-up draft for their own review. Never send the draft automatically.

Preserve and improve this essential scenario using fictional example events:

- A pending approval is approaching a known delivery cutoff.
- The alert makes the deadline and urgency easy to scan.
- The user can inspect the supporting event and when/who it came from.
- A useful follow-up draft is visible and clearly remains under the user's control.
- A received decision or a deadline outside the alert window does not produce a false alert.

## Design ownership

- Create a distinct, intentional visual identity suitable for a thoughtful workplace-organizing product. Use your judgment; the screenshot in the conversation is evidence of the unstyled starting point, not a design reference to copy.
- Establish a coherent typographic, spacing, color, and component system. Make the alert, deadline urgency, source evidence, and draft visually distinct and easy to understand.
- Design for desktop and narrow/mobile screens. Avoid browser-default styling, cramped forms, decorative clutter, excessive animation, and controls that look interactive but do nothing.
- Make the interface accessible: semantic landmarks and headings, keyboard-operable controls, visible focus, readable contrast, useful labels, and reduced-motion support if animation is used.

## Technology, data, and architecture freedom

- Inspect the current app, then choose the simplest maintainable stack for the product and desired interface. FastAPI, Jinja2, HTMX, Python, Docker details, and current file structure are not requirements; retain, replace, or remove them based on a brief, concrete rationale.
- A small server-rendered app with well-crafted CSS may be simpler than a single-page framework. Choose a frontend framework only if it materially improves the experience without disproportionate build or operational complexity.
- Canonical patterns and remedies remain in human- and agent-readable source-specific Markdown files under `docs/`. Do not rewrite, relocate, or replace them with a database, CMS, or proprietary format. Embed JSON blocks in Markdown when they improve structure or machine parsing. Any app cache, index, or compiled artifact must be reproducible from and traceable to the Markdown and its Git commit.
- Keep the app straightforward to run locally and package. Prefer few dependencies, no paid services, no external CDNs or remote fonts, and no unnecessary deployment layers.
- Preserve the HTTPS and privacy boundaries in `app/AGENTS.md` and `app/README.md`. Do not use `play-nice.org` as the app hostname.

## Work and handoff

- Read root and app guidance, inspect the implementation and checks, and state your design direction and acceptance criteria in the PR description before implementation.
- Work in `app/`, plus the required repository-root `CHANGELOG.md` entry. Use fictional data. Do not access customer records, change live infrastructure or DNS, deploy, or request a production certificate.
- Implement the product behavior and visual redesign as one coherent experience. Update or replace tests to cover alert logic, evidence and draft rendering, and important accessibility/responsive expectations where practical.
- Run relevant tests and a production build for the chosen stack. A Compose config parse alone does not verify the Docker image or app.
- Build and start the full local Compose stack. Confirm the app and edge services stay running without restart loops; request the page through the edge and verify HTTP-to-HTTPS redirect, HTTPS page response, and successful responses/content types for every linked local CSS and JavaScript asset. Inspect container logs for startup, import, missing-file, and proxy errors.
- Perform desktop and narrow/mobile browser inspection against the running Compose app, not only against a development server. Include screenshots in the PR when available.
- These container runtime checks are required before marking this task complete or the PR ready. If Docker is unavailable, leave the PR draft/unverified and report the exact blocker; do not substitute a config parse or direct development-server preview.
- Make no more than five focused repair rounds after initial implementation. Report stack choice, design rationale, checks, screenshots, and any limitations or production prerequisites.
- Open or update a pull request for owner review. Do not approve, merge, or deploy it.
