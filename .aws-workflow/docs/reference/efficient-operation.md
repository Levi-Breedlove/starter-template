# Efficient operation

Aim for the least unnecessary work that still establishes the requested outcome. The [evaluation protocol](../../evaluations/README.md) measures that claim; no unmeasured worldwide-best or model-superiority claim follows from the template's design.

## Match depth to the work

| Depth | Use when | Expected work |
| --- | --- | --- |
| Direct | A small change is understood and has no consequential ambiguity. | Inspect the relevant context, make the change and perform proportionate verification. |
| Quick | A bounded change needs connected planning but its material questions can be resolved up front. | Clarify, draft the connected artifacts and conduct the combined review. |
| Standard | Uncertainty, dependencies or consequential tradeoffs need staged investigation. | Follow the selected requirements-first or design-first sequence, with the actual reviews and evidence required by the project. |

Bugfix and planning-only work retain their specific contracts. Route names should not become another questionnaire. Reuse accepted decisions and ask only the next consequential gap. Apply stronger reasoning to ambiguity, architecture, difficult failures and consequential review; use a lighter approach for bounded work only when the resulting quality is sufficient. Do not change the selected model or settings merely because a generic ranking suggests it.

## Keep context actionable

Use the selected task, its checks and the latest scoped evidence as the daily reading path. For an adopted repository use the manifest's mapped paths. Do not refresh the whole project on an ordinary retry.

Use `context --compact`: a startup packet capped at 6,000 serialized characters and a prompt-refresh packet capped at 1,200. The limits include JSON escaping and exclude the CLI's terminal newline. Use the [handoff](../../../delivery/current-handoff.md) to locate the actual evidence for the current project. These are character limits, not measured token or cost claims.

Use the packet to find the current phase, consequential questions, blocking issues and next eligible work. Read required source records that have not been inspected. Reuse already loaded context when the report fingerprint and relevant sources remain current; do not reread every guide on every turn. A matching fingerprint means the report is unchanged, not that external systems or every source file are unchanged. A changed request, source conflict or unavailable evidence requires reassessment.

Keep full status/audit inspection available for detail and make omitted information visible. Compact output must not silently turn blocked or stale work into readiness. OpenAI recommends concise hook/plugin context because accumulated output can impair performance. [Hook output guidance](https://learn.chatgpt.com/docs/hooks)

## Select the next outcome

Keep an existing task store and its priority rules. For a native work item use `python3 .aws-workflow/scripts/workflow.py status --brief` from the project root after selection. The complete record remains available with `status --json`. A suggestion is advisory. Check current instructions, the specific task, prerequisites across specifications and actual execution authority.

For a new story, write the following alongside the existing contract, dependency and check links in [tasks](../../templates/tasks.md). Earlier task formats remain supported. Adding story fields to a reviewed plan changes the contract and requires reconciliation. Leave accepted plans in place unless a change is needed.

| Field | Meaning |
| --- | --- |
| Story | Name the user and demonstrable result. For shared setup, identify its first consumer. |
| Priority | Use an integer from 1 to 9999. Lower numbers come first, with file order as the tie break. |
| Outcome stage | Enter exactly one of `first`, `integrated`, `engineering` or `release`. This opts the task into story validation. |
| Acceptance and Rejection | Use separate lines for the observable result and the denial or recovery to verify. Link each to an actual check in the matrix. |
| Dependency reason | For a task with prerequisites, say what specifically cannot pass yet. Record preferred order as priority instead. |

The engine filters by phase, validation, evidence, blockers and dependencies first. It suggests the eligible saved focus, then in-progress work, then priority. It shows at most two alternatives. A missing or held focus stays out of the list. Pick a task from the **current** work item only. Carry forward a focus only when the handoff and project authority agree. Never start additional workers from a suggestion.

## Estimate and learn

When the project uses native work metadata, add this optional example object under the key `delivery` in the selected `work.json`. The key `focus` refers to a task in this specification. Set it at an authorized checkpoint and clear or replace it as the selection changes. Estimates and focus are advisory. They leave the task ledger, review decisions and execution policy intact.

```json
{
  "focus": "T-001",
  "minutes": {
    "T-001": {"owner": 5, "implementation": 25, "review": 10, "rework": 5, "wait": 15}
  }
}
```

Use remaining whole minutes. Allocate each active interval once across owner decisions, implementation including foreground AI assistance, verification and review, or corrective work. The example has 45 active minutes and 15 external waiting minutes. Omit wait if unknown. Without all four active values, the task stays unpriced. Existing tasks without a stage fall under unassigned. Use the category totals in `delivery.forecast` from `status --json`.

Report **incremental** effort for the first working result, the rest of the integrated journey, remaining engineering and operational hardening, then deployment, validation and publication. Include each shared prerequisite once at its earliest required stage. These are estimates for this specification. They exclude validly completed work. Do not treat partial coverage as a total, add waits to active time or convert overlapping intervals to calendar dates.

At each verified checkpoint, record measured active minutes by category, elapsed time, external waits, reviewer, user interventions, failures and observable usage in the existing receipt with the revision, inputs, environment and result. Compare only equivalent verified outcomes. For example, if three comparable draft operations took 25, 30 and 50 active minutes, use a provisional median of 30 with a 25 to 50 observed range for another comparable draft. Keep unrelated provider and deployment work uncalibrated. The 24-hour integrated demonstration is a benchmark objective for suitable scope. Report misses and incomplete coverage.

## Delegate and verify for a reason

Use separate agents for bounded independent investigation, implementation scopes or fresh review when the expected quality or elapsed-time benefit justifies coordination. Give each agent a concrete question, relevant inputs, write ownership and a completion condition. Return findings and evidence references instead of raw logs. Keep one integrating owner and verify the combined candidate.

Subagents perform additional model/tool work. Official guidance highlights read-heavy parallel tasks and cautions that concurrent editing adds conflict and coordination costs. Agent count is therefore not a measure of effectiveness. [Subagent guidance](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Run checks affected by the actual change, then required integration gates. Repeat checks for changed inputs, a reproduced failure or a required gate. Once the evidence resolves the concrete risk and requirements, finish delivery rather than adding optional tests or documentation. A missing required result remains unfinished.

## Use code for exact rules

The local engine checks identifiers, dependencies, phase preconditions and declared evidence freshness. The installer checks paths and collisions. Codex supplies interpretation, recommendations and meaningful verification. A hash cannot authenticate a review or prove a test ran. Use the existing [tooling contract](workflow-tooling.md); do not create a parallel task tracker or bypass actual client, CI or AWS controls.

Measure improvements against representative, repeatable [greenfield and brownfield scenarios](../../evaluations/README.md). This document starts no paid/model/native-client/AWS trial, installs no plugin and enables no background service. Continue within actual task authority and report unobserved results as unobserved.
