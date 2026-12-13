# Consult

## Trigger

Use this procedure for a new project, a substantial change, or uncertainty that affects the next delivery. Codex leads an adaptive interview and turns its findings into requirements, a reasoned design, and actionable tasks. The user supplies product intent and decisions only they can make; Codex does the engineering investigation.

For greenfield work, establish product and operating constraints before committing to services. For brownfield work, begin with [Brownfield intake](brownfield.md) and preserve the accepted architecture. Public consultation does not require AWS credentials.

## Inputs

- The user's request, supplied material, and decisions already made in this conversation.
- The project brief, relevant specifications and decisions, and current handoff; use the adopted project's mapped paths when they differ from this bootstrap.
- Actual repository structure, implementation, tests, and the adoption report where applicable.
- Existing implementation and access authorization, with any cost or environment limits.

## Stages

### 1. Read before interviewing

When a planner already handled intake, follow its decision links to the current revision. Reuse the accepted subset, its exclusions and outstanding proof. Keep one interview and the existing specification. Reopen only the decision affected by conflicting evidence. A planning handoff confers no execution authority.

Start with the user outcome, your recommendation and why it matters. Explain unfamiliar terms in the context of the work. If a cheaper or simpler approach preserves the agreed outcome, offer it with its tradeoff. Give the developer a concrete next demonstration and a way to tell whether it passed. When no decision remains, continue within the existing scope.

Inspect the available context and relevant code. Classify each material point as an established fact, an engineering implication, a proposed default, or a genuine unresolved decision. Cite its local evidence or decision source. Reuse known answers; ask again only when evidence conflicts or a new circumstance changes their consequence.

Begin with a brief account of the intended outcome, constraints already understood, and the next uncertainty to resolve. A very vague request may need a product question before deeper research. A well-specified request may need no interview questions.

### Save the project foundations

Use the manifest's project paths. Develop the brief with the product purpose, users, scope and objectives. Record system-wide behavior and acceptance outcomes in the project requirements. As the developer makes decisions, maintain the accepted stack and engineering standards in the technology record, repository conventions and component ownership in the structure record, and the system design, data flow and trust boundaries in the architecture record. Cite existing brownfield documents and preserve their ownership. Link consequential decisions in the mapped decisions directory and diagrams when a drawing clarifies the design.

Update the relevant record as each answer arrives. Leave open choices explicit. Read the brief and handoff on resume, then consult the foundations implicated by the current question or change. In a feature or defect specification, link the applicable project foundations and describe the local behavior, design and checks. Select their mapped paths for this work as described in [specification operations](../docs/reference/specification-operations.md).

### 2. Investigate and lead with a recommendation

Derive technical obligations from the behavior: consistency, authorization, retries, failure handling, migration, recovery, and verification where relevant. Discover the relevant official AWS toolkit capabilities through [AWS guidance and access](../guide/02-aws-guidance-and-access.md). Assess authentication for the specific operation. Use public guidance during design and local verification, including [AWS Emulator compatibility](../guide/08-aws-emulator.md) when useful. Honor a documentation-only or no-skills instruction by using official documentation directly. Research is public unless account inspection has separately been authorized.

Recommend an approach and explain why it fits the known requirements. Compare alternatives only when they materially change cost, operations, delivery, or risk. Preserve the established stack. Separate current-source facts, assumptions used for estimates, recommendations, and actual decisions. Never invent an AWS bill, service quota, live configuration, or accepted budget.

### 3. Interview in small adaptive rounds

Ask **zero to three material questions per round**. Ask none when the next verified outcome is clear. Explain the consequence of each and offer a reasoned recommendation when possible. Accept free-form answers, corrections, and a justified deferral. Do not send a fixed questionnaire or ask the user to choose AWS services that Codex can evaluate from the requirements.

Questions usually concern missing user journeys, business rules, sensitive data, compatibility promises, delivery priorities, recovery expectations, or spending/access authority. These are areas to investigate, not mandatory questions. Inspect existing answers and research technical facts first. Workload quantities may begin as labeled planning assumptions when safe to revise; a new spending limit or business policy cannot be silently assumed.

After each answer, update the authoritative brief or work contract, refine the current draft, and identify whether the answer creates a new material dependency. Continue only with the questions still needed. Stop interviewing when the next scope can be specified and verified; defer questions belonging to a later delivery.

### 4. Persist the consultation as it develops

Keep project-wide answers in the project brief; keep feature-specific answers in `requirements.md`, and defect-specific answers in `bugfix.md`. Link to the authoritative answer instead of maintaining duplicate transcripts. Each consequential answer records the question, answer or deferral, source, affected requirement or decision, and any superseded answer. Record recommendations separately from accepted choices.

Save useful drafts even while a decision is pending. The current handoff names the unresolved question, why it matters, what can continue, and the exact next action. Do not leave the project's only durable knowledge in chat.

### 5. Build and review the connected specification

Choose the route in [Feature](feature.md) or [Bugfix](bugfix.md). Draft testable requirements with stable identifiers; analyze interactions, contradictions, ambiguous terms, boundary conditions, and assumptions. Resolve engineering findings directly where supported. Bring a product conflict back as a focused question with a proposed resolution.

Follow the route's actual review order: requirements then design; design then derived requirements; or the combined Quick Spec review after drafting all three documents. A review records what was inspected, its revision, findings, reviewer, and outcome. Existing delegated authority may cover the next transition; it never permits fabricating user acceptance. See [the interview guide](../guide/06-consultation-interview.md) for the distinction.

### 6. Generate tasks and continue within scope

Create bounded tasks with requirements, dependencies, acceptance checks, and evidence obligations once the route's planning conditions are satisfied. Identify the first unblocked task and which checks require a later authorized environment. Continue implementation when already authorized. A planning-only request finishes with a concrete reviewable plan and continuation point.

## Outputs

- An updated brief and work contract with decisions, assumptions, sources, and material unanswered questions.
- A selected route, connected requirements/design/tasks, and actual phase review records.
- Relevant cost, security, decision, and operating references without duplicated task authority.
- A current handoff that resumes the interview or the next eligible task.

## Completion evidence

The scope answers the user's objective. Required behavior is observable; the design addresses it; the task graph and checks cover it. Each material unresolved decision has an owner and consequence. Actual acceptance and authorization have sources. Drafted documents and public research do not establish implementation, deployment, or live AWS verification.

## Continue, pause, and resume

Continue useful research, drafting, and authorized work while unrelated questions remain open. Pause dependent work for a consequential unresolved decision, a real approval control, or missing authority/access. Ask only for the smallest missing decision and explain why it is necessary. Resume from saved answers, drafts, current code, and evidence; use [Reconcile](reconcile.md) if they have changed. Do not restart the interview or request the same authorization again.
