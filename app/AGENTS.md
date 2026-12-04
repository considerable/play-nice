# Play Nice organizer

## Agentic SDL: GitHub Copilot
- This file is the application’s Agentic SDL: the standing workflow for GitHub Copilot when the owner assigns application work. Treat GitHub Copilot coding agent as an implementation agent, not as an autonomous approver or publisher. Follow the root `AGENTS.md` governance and the scope below.
- For an assigned app task, first inspect the existing app, repository instructions, relevant tests, and available development commands. Summarize the intended design and acceptance criteria in the task/PR context before making changes; ask the owner if a product or security decision materially changes the requested behavior.
- Implement the smallest coherent change on the task branch. Keep app work within `app/` unless the owner explicitly authorizes a cross-directory change. Do not perform live infrastructure mutations, deploy, release, or access customer data as part of the app workflow.
- Run the relevant existing checks and tests, plus focused tests for changed behavior. Inspect the final diff and report what changed, checks run, and any known limitations.
- Iterate in bounded repair rounds: after each test run, use the failures or review findings to make a focused correction and rerun the affected checks. Make no more than five repair rounds after the initial implementation. If important checks still fail, stop, explain the remaining failures and blockers, and leave the work unmerged for the owner.
- When implementation and checks are complete, open or update a pull request targeting the repository’s normal branch, with a concise summary, design rationale, test results, and limitations. Assign/request review from the authenticated `considerable` owner. Stop for the owner’s approval; never approve, merge, or publish the PR yourself. If GitHub Copilot cannot open a PR in the current environment, leave the branch and provide the equivalent review summary and diff for the owner.

## Scope
- This directory owns the browser app deployed in each customer's cloud account. Build the user workflow for commitments, dated events, attachments, alerts, and suggested responses.
- Treat the public [`considerable/play-nice`](https://github.com/considerable/play-nice) registry as an external read-only dependency. Its canonical rules are in [`docs/stefanie-costi-rules.md`](https://github.com/considerable/play-nice/blob/main/docs/stefanie-costi-rules.md). Work records, extracted text, alerts, and user identities stay in the customer deployment. Fetch a validated commit or generated release server-side and keep the last verified version available if GitHub or the registry website is unreachable.

## Architecture
- Start with Python, FastAPI, Jinja2, and HTMX. Serve frontend assets from the app origin and use accessible forms and tables. Keep JavaScript small and focused on needs such as upload progress.
- Run the app in a container on an AWS VM with encrypted persistent storage. Keep the writable DuckDB file on the volume and route writes through one owning process. Use private S3 for original PDFs, PPTX, and EML files. Keep storage configuration separate from application logic for future cloud ports.
- Require authenticated access to records and attachments. Enforce authorization on the server and preserve the original file and its link to the relevant event. Keep document contents and credentials out of logs.
- Verify the source commit, any signed generated release, and schema compatibility before activation. Evaluate only supported declarative conditions. Keep alert evidence, rule ID, source commit, and release version when applicable. Draft suggested responses for user review.

## Development
- Inspect existing dependencies and commands before adding tooling. Keep changes scoped to this directory and coordinate any contract changes with the registry.
- Keep reusable, approved application task prompts in `app/tasks/*.md` so the owner can review, invoke, and revise them over time. When a task names one of these briefs, treat it as the task-specific acceptance criteria alongside this file; do not replace or broaden its scope without the owner's direction.
- For every completed app change, add a concise dated entry to the repository-root `CHANGELOG.md` in the same pull request. This required entry is the routine exception to the app-only file scope; the owner should not have to add it after review.
- Use a project-local Python virtual environment for Python development. Reuse an existing environment when present; otherwise create `app/.venv` when Python tooling is needed. Run Python and pip through that environment (for example, `app/.venv/bin/python` and `app/.venv/bin/python -m pip`), never install packages into system Python, and keep the environment and generated files out of commits.
- Use fictional records in fixtures. Verify the normal user flow and relevant failure paths with the repository's checks. Never commit work files, secrets, or local database files.
- First milestone: import a fictional timeline, detect an approval nearing its delivery cutoff, and show the supporting event and a follow-up draft.
