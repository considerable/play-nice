# Play Nice operations

## Operating model

Play Nice uses **Agentic Infrastructure as Code**: infrastructure intent is declared in Git, an authorized agent creates a reviewable drift plan, and the same repository reconciles approved changes through provider CLIs. Live GitHub or AWS configuration is never the source of truth.

| Concern | Authority |
| --- | --- |
| Desired infrastructure | [`infra/state.json`](infra/state.json) |
| Reconciliation behavior | [`infra/reconcile.py`](infra/reconcile.py) |
| Agent safety and workflow | [`AGENTS.md`](AGENTS.md) |
| Registry content | [`docs/stefanie-costi-rules.md`](docs/stefanie-costi-rules.md) |
| Historical changes | [`CHANGELOG.md`](CHANGELOG.md) |
| Live state | GitHub and AWS, reconciled from the declaration |

## Managed resources

The declaration manages only:

- repository visibility, homepage, and optional collaboration features for `considerable/play-nice`;
- GitHub Pages source, custom domain, and HTTPS enforcement;
- the `A` and `AAAA` record sets for `play-nice.org` and the `CNAME` record for `www.play-nice.org` in one Route 53 hosted zone.

NS, SOA, and any record not identified by name and type in `infra/state.json` are outside the reconciler's authority and must be preserved.

## Prerequisites

- Python 3.9 or newer; the reconciler uses only the standard library.
- Authenticated `gh` CLI access as the declared sole publisher.
- Authenticated AWS CLI access to the declared account through a least-privilege role. AWS root credentials are prohibited for apply.
- Permissions to read repository, Pages, identity, and hosted-zone state. Apply additionally needs repository administration, Pages administration, and `route53:ChangeResourceRecordSets` for the declared zone.

No credentials belong in the repository or desired-state file.

## Plan

Always begin with a read-only plan:

```bash
python3 infra/reconcile.py plan
```

Exit status `0` means live state matches the declaration. Exit status `2` means drift exists. Any other nonzero status means the state could not be safely evaluated.

Review both the declaration diff and the reported live drift. A plan never authorizes an apply.

## Apply

After the owner explicitly approves the exact plan:

```bash
python3 infra/reconcile.py apply --yes
```

Apply validates the GitHub login and AWS account, refuses AWS root credentials, changes only declared fields and record sets, and performs a final plan. A clean final plan is the completion condition.

## Change workflow

1. Edit `infra/state.json`; do not start by changing a provider console.
2. Update `OPERATIONS.md`, `AGENTS.md`, or the reconciler if the contract changes.
3. Run the local validation and read-only plan.
4. Review the Git diff and drift plan.
5. Obtain explicit owner authorization for live changes.
6. Apply through the reconciler.
7. Verify no drift, Pages HTTPS, and the intended public endpoints.
8. Add the completed change to `CHANGELOG.md` and commit the declaration and documentation.

## Verification

```bash
python3 -m unittest discover -s infra -p 'test_*.py'
python3 infra/reconcile.py plan
curl --fail --silent --show-error --head https://play-nice.org/
curl --fail --silent --show-error --head https://play-nice.org/stefanie-costi-rules.md
```

## Recovery and rollback

- Revert the desired-state commit, inspect the resulting plan, and apply the approved rollback. Do not repair the live provider first and document it afterward.
- GitHub Pages content rolls back by reverting the relevant repository commit.
- DNS rollback must use explicit record values from a reviewed prior declaration. The reconciler never deletes undeclared records.
- If reconciliation fails partway through, stop, collect a fresh plan, and reason from current live state. Re-running apply is safe only after reviewing that new plan.

## Known boundaries

- GitHub may permit public forks or comments on surfaces it does not expose as permanently disableable repository settings. The declared settings disable every supported optional collaboration feature, but policy and platform capability are not identical.
- Domain registration, Route 53 registrar configuration, account creation, billing, credentials, and destructive resource removal are intentionally unmanaged.
