# Story delivery tasks

### T-001 — Resume the first demonstrable user outcome

- [ ] T-001 complete
- Activity: needs verification
- Contract / design: REQ-001, REQ-002 / DES-001
- Prerequisites: none
- Story: Engineer resumes the selected user outcome
- Priority: 1
- Outcome stage: first
- Scope and exclusions: Inspection, compact context, task template and navigation tests. Keep execution authority unchanged.
- Acceptance: Show the current eligible story and its pass condition ahead of alternatives.
- Rejection: A blocked focus stays out of the work list.
- Verification: CHK-001

### T-002 — Show remaining effort without losing the consultation

- [ ] T-002 complete
- Activity: needs verification
- Contract / design: REQ-003, REQ-004 / DES-002
- Prerequisites: T-001
- Dependency reason: The concise forecast and consultation use the verified task selection.
- Story: Developer sees what is left and why
- Priority: 2
- Outcome stage: integrated
- Scope and exclusions: Read-only summaries, consultation and examples. Exclude date promises.
- Acceptance: Reuse answers, show active categories, missing estimates and external waits.
- Rejection: Ignore invalid estimates without granting authority or falsely claiming completion.
- Verification: CHK-002

### T-003 — Verify the distributable workflow

- [ ] T-003 complete
- Activity: needs verification
- Contract / design: REQ-005 / DES-003
- Prerequisites: T-001, T-002
- Dependency reason: The distribution includes both changes.
- Story: Maintainer validates the isolated candidate locally
- Priority: 3
- Outcome stage: engineering
- Scope and exclusions: Local packaging and regression only.
- Acceptance: Verify repeat adoption, package identity and the complete offline suite.
- Rejection: Preserve existing application edits and decline a conflicting upgrade.
- Verification: CHK-003

## Verification matrix

| Check | Requirement | Task | Method and expected result | Evidence |
| --- | --- | --- | --- | --- |
| CHK-001 | REQ-001, REQ-002 | T-001 | Test all four-task orderings, blocked and missing selections, legacy ordering, safety and context bounds. | See work record |
| CHK-002 | REQ-003, REQ-004 | T-002 | Test category arithmetic, missing inputs, a new booking consultation and a resumed change. | See work record |
| CHK-003 | REQ-005 | T-003 | Compare package trees and run source, adoption and application checks on Linux. | See work record |
