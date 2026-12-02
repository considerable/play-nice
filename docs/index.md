---
title: Play Nice
---

# Play Nice

Play Nice helps people track workplace commitments, spot delivery risks, and follow up with the facts. It borrows a workflow from security monitoring: collect events, match them against published rules, and show the evidence behind each alert.

## Public source of truth

The public source of truth is [`considerable/play-nice`](https://github.com/considerable/play-nice). Candidate rules are organized into one Markdown file per source under [`docs/`](https://github.com/considerable/play-nice/tree/main/docs); overlapping candidates are retained.

[Download the Stefanie Costi review](https://play-nice.org/stefanie-costi-rules.md) or use a commit-specific GitHub permalink when an immutable citation is required.

```mermaid
flowchart LR
    Owner["considerable<br/>sole publisher"] -->|"Edit and publish"| GitHub["Public GitHub repository<br/>source of truth"]
    GitHub -->|"Publish docs/"| Pages["play-nice.org<br/>human and agent access"]
    GitHub -->|"Fetch validated rules"| App["Play Nice app<br/>customer cloud"]
    App --> Records["Private events<br/>and alerts"]
    App --> Evidence["Private evidence<br/>and attachments"]
```

The public repository contains rules, remedies, source references, and fictional test cases. Customer records, evidence, alerts, and identities remain in the customer deployment.

## From source to alert

```mermaid
sequenceDiagram
    actor Owner as Sole publisher
    participant Repo as Public GitHub registry
    participant App as Customer-hosted app
    actor User
    Owner->>Repo: Edit canonical Markdown
    Repo-->>Owner: Validate rules, links, and fixtures
    Owner->>Repo: Publish to main
    App->>Repo: Fetch a validated version
    App->>App: Match rules against private events
    App-->>User: Show alert, evidence, and draft response
```

Each match is a prompt for human review, not proof of misconduct. Suggested responses remain under user control.

## Governance

The repository is publicly readable and maintained solely by the `considerable` account. It does not accept public contributions or comments. The registry is a research prototype and not legal advice.

The site and DNS use [Agentic Infrastructure as Code](https://github.com/considerable/play-nice/blob/main/infra/OPERATIONS.md): desired state is committed, agents produce a drift plan, the owner approves mutations, and reconciliation must finish with no drift.

- [Read the canonical rules](https://github.com/considerable/play-nice/blob/main/docs/stefanie-costi-rules.md)
- [Browse source-specific rules files](https://github.com/considerable/play-nice/tree/main/docs)
- [CCOHS rules](https://play-nice.org/ccohs-rules.md)
- [Acas rules](https://play-nice.org/acas-rules.md)
- [Workplace Bullying Institute rules](https://play-nice.org/workplace-bullying-institute-rules.md)
- [The Bully at Work rules](https://play-nice.org/the-bully-at-work-rules.md)
- [Difficult Conversations rules](https://play-nice.org/difficult-conversations-rules.md)
- [Crucial Conversations rules](https://play-nice.org/crucial-conversations-rules.md)
- [Download the Markdown registry](https://play-nice.org/stefanie-costi-rules.md)
- [View the application directory](https://github.com/considerable/play-nice/tree/main/app)
- [Review the changelog](https://github.com/considerable/play-nice/blob/main/CHANGELOG.md)
- [Read the infrastructure runbook](https://github.com/considerable/play-nice/blob/main/infra/OPERATIONS.md)
