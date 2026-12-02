# Play Nice Registry

## Scope
- This directory owns source-specific pattern and response research files and the GitHub Pages site. The public source of truth is [`considerable/play-nice`](https://github.com/considerable/play-nice). Each source has its own `*-rules.md` file; overlap between files is intentional.
- Store patterns, suggested responses, source references, and fictional test cases. Keep the release API independent of customer events, attachments, alerts, and user identities.

## Canonical authoring format
- Read registry content from the canonical Markdown on the `main` branch. Use a commit-SHA GitHub permalink when a consumer needs an immutable citation or version.
- Only the authenticated owner of the `considerable` account may author, approve, commit, or publish registry changes. Do not solicit or accept pull requests, issues, discussions, wiki edits, public review comments, or changes from bots or other accounts.
- Use Git commits for attribution, change history, and auditability. The absence of public contribution features is intentional: the repository is public for reading, not collaborative editing.
- Give every rule a stable, unique ID and consistently named fields for its source, pattern, conditions, remedy, escalation or safety constraints where relevant, prohibited behavior, and match and non-match fixtures. Preserve the established heading and field-label structure so humans and agents can parse it predictably.
- Treat compiled JSON, manifests, database rows, indexes, and signed bundles as generated artifacts. Never edit them as an independent source of truth, and ensure they can be reproduced from the canonical Markdown.
- Validate unique IDs, required fields, LinkedIn or other source links, fixture presence, declarative-condition syntax, and schema compatibility before publication.
- Keep each source's candidate rules in its own `*-rules.md` file. Do not merge or deduplicate candidates across sources unless explicitly requested. Use source-qualified stable IDs and do not imply source endorsement of interpretations.

## Architecture
- Compile the canonical Markdown into versioned machine-readable data rather than maintaining a separate editable database representation.
- GitHub is the publication origin. GitHub Pages may serve `play-nice.org`, but rendered pages are views of repository content and never a separate authority.
- A future API, editor UI, database, or drafting aid is optional. It must read from and write back to the canonical Markdown through an owner-authored Git commit and must not create a second editable authority.
- Restrict publishing to the repository owner. Record the source commit, publisher, and publication time for each generated release.
- Use a stable rule ID, declarative conditions over documented event fields, remedy template, source reference, and match and non-match test cases. Validate and test rules before publication. Distribute data rather than executable SQL or code.
- If an API is added, keep `GET /v1/playbooks/latest` as the release manifest endpoint and `GET /v1/playbooks/{version}` for immutable releases. Include the source commit, release and schema versions, minimum compatible app version, and bundle verification metadata in the publication contract.
- If JSON bundles are produced, sign and verify them before updating any latest pointer. Keep publishing retry-safe, preserve old releases for rollback, and keep signing credentials out of source and logs.

## Development
- Inspect existing dependencies and commands before adding tooling. Keep changes scoped to this directory. Coordinate changes to rule schema, API, and signature verification with the organizer.
- Use fictional cases for previews and fixtures. Verify Markdown validation, deterministic compilation, publication, download, backward compatibility, and relevant failure paths with the repository's checks.
- First milestone: validate and compile the approval-near-deadline rule from the canonical Markdown, publish it, and verify that a demo organizer can fetch and validate its signed release.
