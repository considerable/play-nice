# Play Nice

Play Nice helps people track workplace commitments, spot delivery risks, and follow up with the facts. It borrows a workflow from security monitoring: collect events, match them against published rules, and show the evidence behind each alert.

## Public source of truth

The read-only public source of truth is [`considerable/play-nice`](https://github.com/considerable/play-nice). Candidate rules are organized into one Markdown file per source under [`docs/`](docs/). The original Stefanie Costi review remains at [`docs/stefanie-costi-rules.md`](https://github.com/considerable/play-nice/blob/main/docs/stefanie-costi-rules.md); its stable download URL is [`https://play-nice.org/stefanie-costi-rules.md`](https://play-nice.org/stefanie-costi-rules.md). Overlap among source files is intentional. Use a commit-SHA GitHub permalink for immutable citations.

The repository is publicly readable but owner-maintained. Only the `considerable` account may author, approve, or publish changes. Issues, discussions, the wiki, projects, and other public contribution channels are not part of the design. This repository does not accept pull requests or public comments; feedback must use a separately designated private channel if one is published in the future.

[`play-nice.org`](https://play-nice.org) is the public web address for the project and may be served from this repository with GitHub Pages. The GitHub repository and canonical Markdown remain authoritative if the website is unavailable or presents a rendered copy.

Suppose you request IAM approval on Tuesday for a Friday release. On Thursday, the approval is still pending. Play Nice can flag the approaching cutoff, show the original request, and draft a follow-up asking when the decision will be made and what may need to move. You review the draft before sending it.

## Two applications

| Directory | Application | Where it runs | What it owns |
|---|---|---|---|
| [app/](app/) | Play Nice | The user's or employer's cloud account | Commitments, timelines, attachments, alerts, and follow-up drafts |
| [docs/](docs/) | Play Nice Registry and Pages source | Public GitHub repository and `play-nice.org` | Canonical patterns, suggested responses, source references, test cases, and landing page |
| [infra/](infra/) | Agentic IaC | GitHub and AWS control planes | Declared GitHub, Pages, HTTPS, and Route 53 desired state |

```mermaid
flowchart LR
    User["User browser"] --> Organizer["Play Nice · customer cloud"]
    Organizer --> Records["DuckDB · events and alerts"]
    Organizer --> Attachments["Private object storage · original files"]
    Organizer -->|"Read or fetch validated rules"| Registry["considerable/play-nice · public GitHub"]
    Owner["considerable · sole publisher"] -->|"Edit, validate, and publish"| Registry
```

The organizer evaluates patterns in the customer account. Work records, extracted text, alerts, and user identities stay there. The work browser needs access to the organizer's hostname. The organizer server fetches updates from the registry and can continue using its last verified release while the registry is unreachable.

## Agentic Infrastructure as Code

Infrastructure is managed from committed intent rather than chat history or provider consoles. [`infra/state.json`](infra/state.json) declares the supported GitHub and Route 53 state, and [`infra/reconcile.py`](infra/reconcile.py) compares that declaration with live providers before any mutation.

```mermaid
flowchart LR
    State["infra/state.json<br/>desired state"] --> Plan["Agent runs<br/>read-only plan"]
    Live["GitHub and AWS<br/>live state"] --> Plan
    Plan --> Review["Owner reviews<br/>Git diff and drift"]
    Review -->|"Explicit approval"| Apply["Scoped idempotent apply"]
    Apply --> Live
    Apply --> Verify["Post-apply plan<br/>must show no drift"]
```

[`infra/OPERATIONS.md`](infra/OPERATIONS.md) defines the human runbook, the root [`AGENTS.md`](AGENTS.md) defines agent safety and authorization rules, and [`CHANGELOG.md`](CHANGELOG.md) records completed changes. Apply refuses AWS root credentials and preserves resources outside the declaration's explicitly managed keys.

## From article to alert

An article provides the source for a pattern and its suggested response. The owner defines the observable pattern, remedy, sources, and fictional examples in the canonical Markdown registry. Git commits provide the change and audit history. Publication validates that human- and agent-readable source and may compile it into machine-readable release artifacts; generated files are never edited as an independent source of truth.

```mermaid
sequenceDiagram
    participant E as Sole owner
    participant R as Public GitHub registry
    participant O as Organizer
    participant U as User
    E->>R: Edit canonical Markdown
    R-->>E: Validate rules, sources, and test cases
    E->>R: Commit and publish to main
    R->>R: Optionally compile a versioned release
    O->>R: Check for the latest compatible release
    R-->>O: Return manifest and signed bundle
    O->>O: Verify bundle and evaluate customer events
    O-->>U: Show alert, evidence, and follow-up draft
```

Each alert records the rule ID and release version. A check runs after new events arrive and on a schedule, so a deadline can trigger an alert even when no new event arrives.

## Planned implementation

- **Organizer.** A browser app in a customer-controlled cloud account. Its agents may choose or replace the interface and implementation stack to achieve a polished, accessible experience with the fewest maintainable moving parts. Canonical patterns and remedies remain in human- and agent-readable Markdown under `docs/`, with embedded JSON permitted when it improves structured use. The app may validate, cache, or compile those sources but must not make a private database or proprietary format a competing source of truth. Customer records and attachments stay in the customer deployment and require server-side authentication and authorization.
- **Registry.** GitHub hosts the public, canonical Markdown registry. Validation checks stable IDs, required fields, source links, fixtures, and schema compatibility. The `considerable` account is the sole publisher; no database or editor UI is authoritative.
- **Website.** GitHub Pages may render this repository at `play-nice.org`. Pages is a presentation and distribution layer, not a second content store.
- **Machine-readable releases.** A build may compile versioned JSON from a specific Git commit. Consumers must record the source commit and validate the schema before activation. A compiled artifact must be reproducible from the canonical Markdown and must never supersede it.
- **Infrastructure.** The committed desired-state declaration is authoritative. Agents plan drift, obtain explicit approval, reconcile through provider CLIs, and verify convergence. Provider consoles and conversational instructions are not durable state.

## First milestone

The owner publishes **Approval pending near deadline** in the canonical Markdown registry. The organizer reads a validated version tied to a Git commit. A fictional timeline with an outstanding approval triggers an alert with a linked event and a reviewable follow-up draft. A timeline with an approval received before the cutoff produces no alert.

This README describes the design and first milestone. See [Application development guidance](app/AGENTS.md) and [Registry and Pages guidance](docs/AGENTS.md) for component-specific instructions.
