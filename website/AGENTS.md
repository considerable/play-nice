# Play Nice organizer

## Scope
- This directory owns the browser app deployed in each customer's cloud account. Build the user workflow for commitments, dated events, attachments, alerts, and suggested responses.
- Treat the public [`considerable/play-nice`](https://github.com/considerable/play-nice) registry as an external read-only dependency. Its canonical rules are in [`registry/stefanie-costi-rules.md`](https://github.com/considerable/play-nice/blob/main/registry/stefanie-costi-rules.md). Work records, extracted text, alerts, and user identities stay in the customer deployment. Fetch a validated commit or generated release server-side and keep the last verified version available if GitHub or the registry website is unreachable.

## Architecture
- Start with Python, FastAPI, Jinja2, and HTMX. Serve frontend assets from the app origin and use accessible forms and tables. Keep JavaScript small and focused on needs such as upload progress.
- Run the app in a container on an AWS VM with encrypted persistent storage. Keep the writable DuckDB file on the volume and route writes through one owning process. Use private S3 for original PDFs, PPTX, and EML files. Keep storage configuration separate from application logic for future cloud ports.
- Require authenticated access to records and attachments. Enforce authorization on the server and preserve the original file and its link to the relevant event. Keep document contents and credentials out of logs.
- Verify the source commit, any signed generated release, and schema compatibility before activation. Evaluate only supported declarative conditions. Keep alert evidence, rule ID, source commit, and release version when applicable. Draft suggested responses for user review.

## Development
- Inspect existing dependencies and commands before adding tooling. Keep changes scoped to this directory and coordinate any contract changes with the registry.
- Use fictional records in fixtures. Verify the normal user flow and relevant failure paths with the repository's checks. Never commit work files, secrets, or local database files.
- First milestone: import a fictional timeline, detect an approval nearing its delivery cutoff, and show the supporting event and a follow-up draft.
