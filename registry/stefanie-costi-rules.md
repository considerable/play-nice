# Stefanie Costi pattern and remedy prototype

Status: research prototype; not legal advice  
Source reviewed: [Stefanie Costi's LinkedIn activity](https://www.linkedin.com/in/stefanie-costi/recent-activity/all/)  
Reviewed: 2026-12-02  
Requested source window: 2025-01-01 through 2026-12-02  
Observed archive coverage: LinkedIn activity labeled `1mo` through `1yr`, reviewed in chronological feed order through the 2025 portion of the archive

## Purpose and limits

This document translates recurring themes in Stefanie Costi's public posts into candidate rules for the Play Nice pattern and remedies registry. It is an interpretation, not a transcript or endorsement. The rules should help a person notice concerning sequences and preserve options; they must not label a person a bully, decide credibility, diagnose intent, or make a legal finding.

LinkedIn exposes activity through an incrementally loaded feed and displays older entries with relative labels rather than exact publication dates. The review repeatedly loaded the archive through entries labeled `1yr`, covering the requested 2025–2026 period, and examined the resulting corpus for recurring patterns and remedies. This is a thematic review, not a forensic archive or a guarantee that LinkedIn returned every post. Deleted, restricted, unavailable, or algorithmically omitted entries cannot be reviewed. Before publication, an editor should verify each linked post, add its exact publication date, review the rules with employment counsel in supported jurisdictions, and obtain permission if attribution goes beyond ordinary citation.

## Two-year corpus themes

Across the 2025–2026 archive, the most persistent workplace themes were:

- engineered failure through exclusion, withheld information, unclear or changing instructions, clashing priorities, delayed approvals, and impossible workloads;
- retaliation or intensified scrutiny after complaints, including ostracism, micromanagement, performance management, investigation, and managed exits;
- procedural unfairness in grievances, disciplinary meetings, investigations, performance plans, redundancies, releases, and forced-resignation situations;
- organizational enabling through conflicts of interest, predetermined findings, inconsistent standards, protected revenue earners, silent bystanders, and HR without authority or independence;
- pressure tactics involving artificial deadlines, Friday or holiday correspondence, renamed performance plans, and demands to sign before obtaining advice;
- evidence and safety concerns, including lawful recordkeeping, confidentiality, covert recording, off-duty social media, mental-health effects, and the danger of taking irreversible action while distressed;
- structural workload and career traps, including chronic understaffing, uncompensated role loading, micromanagement, unsupported promotions, broken advancement promises, and loyalty being used against an employee; and
- recovery-oriented remedies: contemporaneous documentation, written clarification, support people, independent advice, boundaries, health support, proportionate escalation, and a planned rather than impulsive exit.

## Proposed event vocabulary

The prototype assumes normalized events with these fields:

| Field | Example values |
| --- | --- |
| `event_type` | `instruction`, `deadline`, `approval`, `meeting`, `complaint`, `performance_feedback`, `workload`, `role_change`, `exclusion`, `employment_document` |
| `actor_role` | `manager`, `hr`, `coworker`, `executive`, `employer_representative` |
| `occurred_at` | ISO-8601 timestamp |
| `recorded_at` | ISO-8601 timestamp |
| `channel` | `email`, `chat`, `meeting`, `phone`, `system`, `letter` |
| `attributes` | Declarative facts such as `deadline_changed`, `support_person_offered`, or `complaint_preceded_event` |
| `evidence_refs` | User-controlled references to lawfully retained material; never raw evidence in a public bundle |

Rules correlate events within a tenant-defined time window. A match is a prompt for human review, not proof of misconduct.

## Candidate rules

### SC-001 — Approval held near a deadline

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** A required approval remains pending close to a recorded deadline and the requester is later blamed for delay.
- **Conditions:** `approval.status = pending`; approval was requested before the configured lead-time threshold; `deadline.due_at` is within 48 hours; a later `performance_feedback` or `blame` event references lateness.
- **Remedy:** Show the approval request, deadline, and follow-ups in one timeline. Suggest a neutral written status update: “Approval was requested on [date]. The deadline is [date]. Please confirm approval or a revised due date.” Preserve the original request and response metadata.
- **Escalation:** If the same approver and outcome recur twice in 60 days, suggest a workload or process review with a support person.
- **Do not:** Accuse the approver of sabotage or send messages automatically.
- **Match fixture:** Fictional analyst Rowan requests approval Monday for a Friday filing, follows up Thursday, receives approval Monday, and is criticised for missing Friday.
- **Non-match fixture:** Approval is requested Friday morning for a Friday deadline that the requester had known about for two weeks.

### SC-002 — Conflicting urgent work without prioritization

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** One person receives overlapping urgent tasks that cannot reasonably be completed together, asks for prioritization, and receives no decision or is blamed for the unchosen task.
- **Conditions:** At least two active tasks overlap; combined estimates exceed recorded capacity; both are marked urgent; a written prioritization request exists; no prioritization response precedes the first deadline.
- **Remedy:** Present workload and deadlines without inferring motive. Offer: “I can complete [A] or [B] by Friday. Which should take priority, and which deadline should move?” Record any decision.
- **Escalation:** Repeated matches should suggest a capacity conversation, workload risk assessment, or union/employee-representative support where applicable.
- **Match fixture:** Fictional engineer Amina is assigned two eight-hour deliverables due the same day, asks which comes first, and receives no answer.
- **Non-match fixture:** Two tasks overlap, but the manager immediately moves one deadline.

### SC-003 — Material instruction or brief changed after work began

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** Deliverable requirements change after work begins, followed by criticism that relies on the new requirements.
- **Conditions:** A dated instruction exists; a later instruction changes scope, acceptance criteria, or due date; feedback treats the later instruction as if it were original.
- **Remedy:** Generate a versioned instruction summary and invite confirmation: “My understanding changed from [old] to [new] on [date]. Please confirm the revised deliverable and deadline.”
- **Do not:** Characterize an ordinary, acknowledged change request as bullying.
- **Match fixture:** Fictional designer Luca completes an approved brief; the brief changes after submission; the original work is called noncompliant.
- **Non-match fixture:** The brief changes, the change is acknowledged, and time is added.

### SC-004 — Exclusion followed by out-of-loop criticism

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** A person is removed from relevant meetings or channels and later criticised for lacking information available only there.
- **Conditions:** An `exclusion` or attendance change affects a role-relevant source; the missing information is referenced later; adverse feedback follows within 30 days.
- **Remedy:** Show the access gap and suggest requesting inclusion, minutes, decisions, and an owner for communicating changes.
- **Match fixture:** Fictional coordinator Mei is removed from a weekly planning meeting, then criticised for not implementing a decision made only there.
- **Non-match fixture:** Mei misses the meeting voluntarily and receives complete minutes the same day.

### SC-005 — First-notice “ongoing” performance concern

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** Feedback is described as longstanding or repeated, but the available record contains no earlier notice, examples, or coaching.
- **Conditions:** Feedback includes `ongoing`, `repeated`, or an equivalent structured flag; no prior related feedback exists in the configured lookback period; the employee records that this is first notice.
- **Remedy:** Prompt a calm request for dates, examples, expected standard, support, review date, and an opportunity to respond. Add the employee's disagreement without overwriting the employer's record.
- **Do not:** Conclude that earlier conversations did not occur merely because the system lacks them.
- **Match fixture:** Fictional employee Noor receives an “ongoing accuracy problem” letter after two years of positive reviews and no recorded examples.
- **Non-match fixture:** Three dated coaching records and acknowledged examples precede the formal feedback.

### SC-006 — Predetermined or procedurally unfair performance plan

- **LinkedIn source:** [“Some employers have rebranded the Performance Improvement Plan”](https://www.linkedin.com/posts/stefanie-costi_some-employers-have-worked-out-that-calling-activity-7508329328057716736-JiL2)
- **Pattern:** A performance process begins without notice, uses vague or unattainable targets, offers little support, or moves the goalposts after targets are met.
- **Conditions:** Two or more safeguards are absent: advance purpose notice, examples, measurable targets, reasonable duration, support/resources, support-person option, stable success criteria, acknowledgement of achieved targets.
- **Remedy:** Create a fairness checklist; request concrete examples, measurable outcomes, dependencies, resources, review cadence, and written confirmation that meeting the targets satisfies the plan. Suggest a support person where policy or law permits.
- **Escalation:** If success criteria change after being met, recommend independent review and timely professional advice.
- **Match fixture:** Fictional salesperson Elias joins a “quick chat,” finds HR present, receives vague targets, meets the numerical target, and is then told the target never mattered.
- **Non-match fixture:** A plan gives examples, attainable metrics, training, weekly feedback, and closes successfully when the targets are met.

### SC-007 — Complaint followed by possible retaliation

- **LinkedIn source:** [“Being punished for speaking up at work is NOT okay”](https://www.linkedin.com/posts/stefanie-costi_being-punished-for-speaking-up-at-work-is-activity-7348508702754209792-vPKB)
- **Pattern:** Soon after a grievance or protected report, the reporter experiences new exclusion, adverse duty changes, unusual scrutiny, threats, or previously unraised criticism.
- **Conditions:** A `complaint` precedes one or more adverse events within the configured window; the adverse event is new or materially intensified compared with the baseline.
- **Remedy:** Separate chronology from causation. Preserve the complaint, policy route, responses, duty changes, meeting invitations, and feedback. Suggest raising the change in writing, checking conflicts of interest, bringing a support person, and obtaining jurisdiction-specific advice promptly.
- **Safety:** Never tell a user that retaliation is proven. Surface emergency, health, union, regulator, or legal resources according to locale and severity.
- **Match fixture:** Fictional nurse Priya reports harassment; the next week her duties are removed and performance concerns appear for the first time.
- **Non-match fixture:** A documented reorganization planned before the complaint changes duties across the entire team.

### SC-008 — Complaint handler conflict or blocked independence

- **LinkedIn source:** [“Being punished for speaking up at work is NOT okay”](https://www.linkedin.com/posts/stefanie-costi_being-punished-for-speaking-up-at-work-is-activity-7348508702754209792-vPKB)
- **Pattern:** The complaint handler reports to, is directed by, or has a material relationship with the subject of the complaint, or management can block findings without independent review.
- **Conditions:** A declared relationship or reporting-line conflict exists; no mitigation or independent reviewer is recorded.
- **Remedy:** Suggest a written conflict query and request an alternate investigator, review channel, board/oversight route, or external process where available. Track recommendations separately from management decisions.
- **Match fixture:** Fictional HR adviser Sam is assigned to investigate the executive who controls Sam's performance review, with no independent oversight.
- **Non-match fixture:** The conflict is disclosed and an external investigator with a separate reporting line is appointed.

### SC-009 — Repeat complaints and turnover around one actor

- **LinkedIn source:** [“When a toxic employer says ‘We didn’t know’”](https://www.linkedin.com/posts/marian-durga-hammond-09270590_workplaceculture-leadership-career-activity-7482719455933026304-vBgm)
- **Pattern:** Multiple independent complaints, transfers, stress absences, or departures cluster around the same actor while leadership repeatedly excuses the behavior because of seniority, tenure, or revenue.
- **Conditions:** At least three independently sourced events within 12 months; privacy-safe correlation; leadership disposition repeatedly records no action or an exemption rationale.
- **Remedy:** Trigger an aggregate organizational review, not an accusation. Recommend independent investigation, consistent standards, retention-cost analysis, and protection against retaliation.
- **Privacy:** Individual users must not see other employees' cases. Only authorized reviewers may see thresholded, de-identified aggregates.
- **Match fixture:** Five fictional team members separately report similar public humiliation by the same director and three transfer out.
- **Non-match fixture:** Several departures occur for documented unrelated reasons and no common conduct is reported.

### SC-010 — Enabler or audience reinforcement

- **LinkedIn source:** [“HR can enable, target, or be silenced”](https://pl.linkedin.com/posts/beata-koniuszek-75877185_mobbingpolskimmetoo-przywr%C3%B3%C4%87myszacunekdlaprawapracy-activity-7526184211926376448-lVD0)
- **Pattern:** Harmful remarks are normalized through laughter, repetition, cover, or pressure to join in.
- **Conditions:** A witnessed harmful-conduct event includes audience reinforcement or a request to participate; repeated instances increase confidence.
- **Remedy:** Offer safe bystander options scaled to power and risk: do not amplify, check in privately with the target, record what was witnessed, redirect in the moment if safe, or use an appropriate reporting channel.
- **Do not:** Penalize a person for nervous laughter or silence; these can be safety responses.
- **Match fixture:** A manager repeatedly mocks a junior employee and asks the team to join in; coworkers repeat the nickname.
- **Non-match fixture:** A mutually welcomed joke occurs once and stops immediately when discomfort is expressed.

### SC-011 — Deadline pressure to sign away rights

- **LinkedIn source:** [“Some employers have rebranded the Performance Improvement Plan”](https://www.linkedin.com/posts/stefanie-costi_some-employers-have-worked-out-that-calling-activity-7508329328057716736-JiL2)
- **Pattern:** An employment deed, release, settlement, resignation, or similar document is presented with a very short deadline and pressure to sign before advice can reasonably be obtained.
- **Conditions:** `employment_document.requires_signature = true`; deadline is under the locale/editor threshold; document may waive claims; pressure language or refusal to allow review is recorded.
- **Remedy:** Display a high-priority warning: do not sign automatically; preserve the document and deadline; request additional time in writing; contact a union, employee representative, or qualified local lawyer urgently. Show any statutory deadline separately from the employer's deadline.
- **Safety:** The application must not interpret the document, recommend acceptance/rejection, or promise that an extension or claim exists.
- **Match fixture:** Fictional employee Ana receives a release at 4 p.m. and is told the payment disappears unless signed by noon tomorrow.
- **Non-match fixture:** Ana receives the document with 21 days to review and an express invitation to seek advice.

### SC-012 — Holiday or leave-period termination pressure

- **LinkedIn source:** [“It’s beginning to look a lot like Christmas in toxic workplaces”](https://www.linkedin.com/feed/update/urn:li:activity:7531913672806256640/)
- **Pattern:** Termination, redundancy, or settlement action is timed immediately before a holiday or known leave period, reducing access to advice while legal or contractual clocks may continue.
- **Conditions:** An adverse employment event occurs within the configured holiday/leave window; a response deadline falls during closure; access to advice is plausibly constrained.
- **Remedy:** Highlight all deadlines, including uncertainty about which clocks continue; suggest preserving evidence lawfully, seeking advice urgently, asking for an extension, and avoiding pressured signatures.
- **Do not:** Infer that holiday timing was deliberate without evidence.
- **Match fixture:** A fictional employee is made redundant on the last business day before a shutdown and given a response deadline during the closure.
- **Non-match fixture:** A consultation began months earlier, advisers remain available, and deadlines resume after the closure.

### SC-013 — Unsustainable role loading

- **LinkedIn source:** [“Some workplace bullies don’t raise their voice”](https://www.linkedin.com/feed/update/urn:li:activity:7533681844362338304/)
- **Pattern:** A person consistently performs multiple roles or materially excessive work without matching capacity, priorities, compensation review, or deadline adjustment; exceptional effort becomes the baseline.
- **Conditions:** Sustained workload exceeds recorded capacity; overtime or missed breaks recur; staffing gap persists; management records output as normal capacity or begins adverse feedback when it slips.
- **Remedy:** Build a workload ledger, request written priorities and trade-offs, identify health and safety impacts, and propose staffing, scope, deadline, or compensation review. Encourage health support when the user reports harm.
- **Match fixture:** Fictional analyst Ben absorbs two vacant roles for four months, works late nightly, and is criticised when one deadline slips.
- **Non-match fixture:** Ben temporarily covers one role for a week with reduced scope, overtime approval, and a scheduled handback.

### SC-014 — Reputation attack or smear sequence

- **LinkedIn source:** [“Smear campaigns at work”](https://www.linkedin.com/feed/update/urn:li:activity:7532957133093511168/)
- **Pattern:** False or unverified negative claims spread beyond people who need to know, causing isolation or professional harm.
- **Conditions:** At least two dissemination events or one broad publication; claim is disputed; recipients lack a clear operational need; impact is recorded.
- **Remedy:** Preserve exact statements, dates, senders, recipients, and measurable impact; correct material facts through an appropriate channel; avoid counter-smears; seek professional advice where career or legal interests are at risk.
- **Do not:** Prompt mass rebuttals, diagnose jealousy, or encourage covert collection that breaches law or policy.
- **Match fixture:** A fictional manager tells several teams that an employee falsified data before any investigation and the employee loses project access.
- **Non-match fixture:** A confidential, good-faith allegation is sent only to the authorized investigator.

### SC-015 — Forced-resignation risk

- **LinkedIn source:** [“Being punished for speaking up at work is NOT okay”](https://www.linkedin.com/posts/stefanie-costi_being-punished-for-speaking-up-at-work-is-activity-7348508702754209792-vPKB)
- **Pattern:** Serious unresolved conduct, nonpayment, unsafe conditions, or escalating adverse changes lead a person to consider resignation.
- **Conditions:** The user records an intention to resign and one or more serious preceding events; no legal conclusion is computed.
- **Remedy:** Pause irreversible steps. Suggest urgent jurisdiction-specific advice before resigning, a chronology, policy review, lawful evidence preservation, health/safety support, and an assessment of immediate danger. If staying is unsafe, prioritize personal safety over documentation.
- **Safety:** Never advise a person to remain in danger or state that constructive dismissal has occurred.
- **Match fixture:** Fictional worker Dani considers resigning after repeated harassment reports are ignored and duties are removed.
- **Non-match fixture:** Dani plans to resign solely to take a better role and reports no adverse conduct.

### SC-016 — Unlawful or unsafe evidence collection risk

- **LinkedIn source:** [“How to document mistreatment at work”](https://www.linkedin.com/posts/stefanie-costi_bullying-harassment-work-activity-7308268540648701952-C-Bn)
- **Pattern:** A distressed user plans to copy broad confidential, client, or coworker data to prove a concern.
- **Conditions:** Proposed evidence export contains third-party personal data, client records, trade secrets, or bulk business information; entitlement to retain it is unclear.
- **Remedy:** Stop bulk collection. Preserve a contemporaneous personal chronology and only material the person is lawfully entitled to retain. Recommend prompt legal, union, privacy, or compliance advice about specific documents.
- **Match fixture:** A fictional employee plans to download an entire client database before access is disabled.
- **Non-match fixture:** The employee keeps their own employment letter and personal notes, consistent with applicable policy and law.

### SC-017 — Predetermined or conflicted investigation

- **LinkedIn source:** [“Workplace investigations should NEVER be predetermined”](https://www.linkedin.com/posts/denise-charles-assoc-cipd-level-7-54689991_workplaceculture-employeevoice-hr-activity-7496986905872535553-jESe)
- **Pattern:** An investigation appears controlled by its subject, uses leading questions, ignores relevant evidence, departs from policy, or has findings overridden without an independent reasoned review.
- **Conditions:** Two or more procedural safeguards are absent: independent investigator, disclosed scope, neutral questions, opportunity to respond, relevant-witness review, conflict disclosure, reasoned findings, or a review route.
- **Remedy:** Produce a procedural checklist and neutral chronology. Suggest requesting the scope, applicable policy, investigator relationship, allegations, response opportunity, outcome reasons, and review mechanism in writing. Recommend independent advice for serious allegations.
- **Do not:** Predict the outcome, coach false answers, or label an investigation corrupt from an adverse result alone.
- **Match fixture:** A fictional executive accused of harassment selects the investigator, approves the questions, and discards findings without written reasons.
- **Non-match fixture:** An external investigator discloses the scope, interviews relevant witnesses, gives both parties a response opportunity, and issues reasoned findings.

### SC-018 — Disciplinary purpose hidden as a “quick chat”

- **LinkedIn source:** [“If HR and your manager want to ‘have a chat’”](https://www.linkedin.com/posts/allan-halse-a7302740_workplacebullyingnz-psychologicalharmnz-activity-7491401413844197376-jrkt)
- **Pattern:** A meeting described as informal unexpectedly includes HR, allegations, a warning, a performance plan, or pressure to respond immediately.
- **Conditions:** The invitation omits a disciplinary or performance purpose; the meeting produces a formal adverse document or allegation; no reasonable preparation or support-person opportunity is recorded.
- **Remedy:** Before ambiguous meetings, offer: “Please confirm the purpose, attendees, whether this may lead to disciplinary action, and whether I may bring a support person.” If already underway, suggest requesting time to review and respond rather than signing or answering under pressure.
- **Match fixture:** Fictional worker Talia accepts a five-minute catch-up and arrives to find HR and a final warning ready for signature.
- **Non-match fixture:** The invitation states the allegations and possible consequences, supplies documents, and allows time and a support person.

### SC-019 — Performance plan renamed but functionally unchanged

- **LinkedIn source:** [“Some employers have rebranded the Performance Improvement Plan”](https://www.linkedin.com/posts/stefanie-costi_some-employers-have-worked-out-that-calling-activity-7508329328057716736-JiL2)
- **Pattern:** A “coaching,” “development,” “capability,” or “support” process functions as formal performance management without corresponding safeguards.
- **Conditions:** Regardless of title, the process contains mandatory targets, monitoring, adverse consequences, or exit language; the organization treats it as informal to avoid notice, representation, or review safeguards.
- **Remedy:** Classify by function, not label. Request written confirmation of status, consequences, measures, evidence, support, duration, review rights, and the policy governing the process.
- **Match fixture:** A fictional “development plan” includes weekly surveillance and states that any missed target may result in termination, but management denies it is performance management.
- **Non-match fixture:** Optional coaching has no adverse consequence and is requested by the employee.

### SC-020 — Covert-recording legal and policy risk

- **LinkedIn source:** [“How to document mistreatment at work”](https://www.linkedin.com/posts/stefanie-costi_bullying-harassment-work-activity-7308268540648701952-C-Bn)
- **Pattern:** A person considers secretly recording a workplace conversation to prove mistreatment.
- **Conditions:** Recording is proposed or detected; participant consent, jurisdiction, device location, and workplace policy are unknown or contested.
- **Remedy:** Warn that recording law and admissibility vary by jurisdiction and circumstance. Do not initiate recording. Suggest contemporaneous notes, a written follow-up, a support person, or urgent qualified advice about the specific location and meeting.
- **Safety:** Never describe covert recording as universally lawful merely because the recorder participates in the conversation.
- **Match fixture:** A fictional employee plans to hide a phone in a disciplinary meeting without checking local law or policy.
- **Non-match fixture:** All participants expressly consent to an official recording stored under an agreed policy.

### SC-021 — Unsupported promotion or “sinking ship” assignment

- **LinkedIn source:** [“A promotion can be a set up, not a reward”](https://www.linkedin.com/posts/stefanie-costi_a-promotion-can-be-a-set-up-not-a-reward-activity-7350320631118241792-e0SJ)
- **Pattern:** A promotion or expanded leadership role comes with inherited failure, impossible expectations, insufficient authority, resources, training, or mentorship, followed by personal blame.
- **Conditions:** Role scope materially expands; at least two required dependencies are missing; risks were known or raised; adverse feedback follows outcomes outside the person's control.
- **Remedy:** Before acceptance or early in role, document mandate, authority, baseline risks, staffing, budget, success measures, dependencies, transition support, and review dates. Track inherited conditions separately from post-appointment decisions.
- **Do not:** Treat every stretch assignment as a setup.
- **Match fixture:** Fictional manager Dev inherits a failing unit, cannot hire or change process, and is measured against an immediate turnaround target.
- **Non-match fixture:** Dev receives authority, budget, a documented baseline, mentorship, and adjusted first-year measures.

### SC-022 — Repeated advancement promise without commitment

- **LinkedIn source:** [“How to document mistreatment at work”](https://www.linkedin.com/posts/stefanie-costi_bullying-harassment-work-activity-7308268540648701952-C-Bn)
- **Pattern:** Promotion, salary review, ownership, bonus, or leadership promises recur while dates and criteria continually move and the employee supplies extra labor in reliance on them.
- **Conditions:** Two or more materially similar promises occur; no written criteria or decision date is honored; workload or responsibility increases; no documented business change explains the delay.
- **Remedy:** Create a promise ledger and request concrete criteria, decision owner, date, compensation effect, and written outcome. Suggest deciding personal limits if no commitment is made.
- **Do not:** Represent an informal aspiration as a contractual entitlement.
- **Match fixture:** A fictional employee leads a team for eighteen months after three “promotion next quarter” promises with no criteria or decision.
- **Non-match fixture:** A promotion is deferred once due to a documented hiring freeze and reviewed on the agreed date.

### SC-023 — Micromanagement escalation

- **LinkedIn source:** [“Being a micromanager is the quickest way to lose your best people”](https://www.linkedin.com/posts/stefanie-costi_workplacebullying-harassment-career-activity-7320242451212816386-qAk9)
- **Pattern:** Monitoring intensifies beyond role or risk needs through approval of routine communications, constant updates, unnecessary rewrites, task-level control, or selective surveillance.
- **Conditions:** Monitoring frequency materially exceeds the team baseline or prior baseline; autonomy has decreased without a documented operational, training, or performance reason; delivery is impaired or health impact is recorded.
- **Remedy:** Quantify requests and time cost; ask for outcome-based expectations, update cadence, decision rights, and a review date. Distinguish legitimate short-term supervision from persistent selective control.
- **Match fixture:** A proven fictional specialist must obtain approval for every email and provide hourly updates only after raising a complaint.
- **Non-match fixture:** A new regulated-role employee receives the same time-limited review process as all new starters.

### SC-024 — Off-duty social-media employment risk

- **LinkedIn source:** [“Can you be fired for posting on personal social media?”](https://www.linkedin.com/posts/stefanie-costi_can-you-be-fired-for-posting-on-your-personal-activity-7492768085553172481-32kF)
- **Pattern:** Personal social-media activity becomes the basis for workplace concern or discipline.
- **Conditions:** Employer action references off-duty content; relevant policy, employment connection, confidentiality, harassment, discrimination, reputational impact, or protected activity requires contextual review.
- **Remedy:** Preserve the exact post, audience settings, policy, employer correspondence, and chronology. Avoid deleting or posting further commentary impulsively; obtain union or jurisdiction-specific legal advice before responding to serious allegations.
- **Safety:** Do not promise that “personal account” or “outside work” makes content immune from employment consequences.
- **Match fixture:** A fictional employee receives a show-cause letter citing a personal post and is given one day to respond.
- **Non-match fixture:** The employer raises no concern and the post has no workplace connection.

### SC-025 — Reasonable management action versus harmful conduct

- **LinkedIn source:** [“Reasonable management action is not a licence to bully people”](https://www.linkedin.com/posts/michael-mulley-7b5a0a57_employeerelations-humanresources-activity-7495258766389694464-e3U3)
- **Pattern:** A user labels ordinary feedback, direction, discipline, or performance management as bullying, or an employer uses “reasonable management action” to excuse humiliating or procedurally unfair conduct.
- **Conditions:** The underlying action and the manner of delivery can be evaluated separately; facts exist about purpose, proportionality, process, consistency, tone, examples, support, and opportunity to respond.
- **Remedy:** Present a two-axis review: whether the management objective appears legitimate and whether the method appears reasonable and procedurally fair. Route uncertainty to qualified local advice.
- **Do not:** Treat criticism or an unwanted decision as bullying by itself; equally, do not treat a legitimate objective as permission for humiliation, threats, or discrimination.
- **Match fixture:** A legitimate accuracy issue is addressed through public ridicule, impossible targets, and selective punishment.
- **Non-match fixture:** Specific private feedback is delivered respectfully with examples, support, attainable expectations, and a fair response opportunity.

### SC-026 — Boundary erosion through after-hours availability

- **LinkedIn source:** [“How to document mistreatment at work”](https://www.linkedin.com/posts/stefanie-costi_bullying-harassment-work-activity-7308268540648701952-C-Bn)
- **Pattern:** Repeated after-hours messages, immediate-response expectations, missed breaks, or guilt for personal commitments make permanent availability the norm.
- **Conditions:** Contact and work recur outside recorded hours; response expectations are explicit or inferred from consequences; no on-call arrangement, emergency, time adjustment, or workload accommodation applies.
- **Remedy:** Summarize the pattern and invite a written boundary discussion about working hours, urgency definitions, on-call responsibilities, response times, workload, and applicable right-to-disconnect or overtime rules.
- **Match fixture:** A fictional employee is criticised for not answering routine emails at 10 p.m. despite no on-call duty.
- **Non-match fixture:** A genuine emergency triggers a single after-hours contact under a compensated on-call arrangement.

## Cross-rule remedy design

Every user-facing match should offer the same safe sequence:

1. **Orient:** State the observed facts and uncertainty in neutral language.
2. **Preserve:** Build a dated chronology and point to lawfully retained supporting material.
3. **Clarify:** Provide a short, editable written-confirmation template.
4. **Protect:** Surface policy routes, conflicts, support-person options, health and safety support, and anti-retaliation monitoring.
5. **Escalate proportionately:** Suggest a manager, independent HR channel, union, regulator, emergency service, or qualified lawyer depending on severity and locale.
6. **Avoid irreversible action:** Do not auto-send, accuse, resign, sign, waive rights, or remove data.

## Publication requirements

Before these rules enter a signed playbook bundle:

- Replace prose conditions with a versioned declarative schema.
- Add durable source references for each rule and archive only what licensing permits.
- Separate universal process guidance from jurisdiction-specific legal modules.
- Have Australian employment counsel review claims derived from legal-advice posts; add counsel for every other supported locale.
- Test for false positives involving ordinary performance management, legitimate investigations, reorganizations, and good-faith complaints.
- Apply minimum-count privacy thresholds to aggregate rules such as SC-009.
- Require an editor to document rationale, reviewer, publication date, and change history.
- Keep all people, employers, and incidents in fixtures fictional.

## Suggested first implementation

Implement **SC-001 — Approval held near a deadline** first. It matches the registry's initial milestone, relies on relatively objective timestamps, and can produce a low-risk remedy without deciding intent. Pair it with SC-002 and SC-003 later to form an “engineered failure” family while keeping each match independently explainable.
