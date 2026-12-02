# Play Nice repository guidance

## Scope

- Treat this public repository as the source of truth for the rules registry, Pages site, application design, and managed infrastructure intent.
- Follow the more specific `AGENTS.md` in `app/` or `docs/` when working in those directories.

## Agentic infrastructure as code

- `infra/state.json` is the canonical desired state for the GitHub repository, GitHub Pages, and the managed Route 53 records. Do not infer desired infrastructure from chat history or live state.
- `infra/OPERATIONS.md` is the human runbook. `infra/reconcile.py` is the only repository-provided mutation path. `CHANGELOG.md` records completed changes but is not desired state.
- Before proposing or applying infrastructure work, run `python3 infra/reconcile.py plan`. Report every drift item and preserve resources outside the managed keys in `infra/state.json`.
- An infrastructure change requires this sequence: edit desired state, review the diff, run the plan, obtain explicit authorization for live mutation, run `python3 infra/reconcile.py apply --yes`, re-run the plan, and record a changelog entry.
- Never apply with AWS root credentials. Use a least-privilege role limited to the declared hosted zone and read-only identity checks. Keep credentials, tokens, account secrets, transient plans, and command output containing secrets out of Git.
- Never delete unmanaged DNS records, repositories, domains, deployments, or data. Expanding the managed resource set requires an owner-reviewed change to the desired-state schema and reconciler.
- Keep reconciliation idempotent: a successful apply followed by plan must report no drift. Fail closed on an unexpected account, repository owner, malformed state, or unsupported schema version.

## Repository governance

- Only the authenticated `considerable` owner may author, approve, commit, or publish changes.
- Keep generated and live state subordinate to committed desired state. Do not hand-edit generated artifacts or silently repair drift without first updating or confirming the declaration.
