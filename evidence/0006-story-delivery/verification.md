# Story delivery verification

**Result.** All three local checks passed on December 13, 2026 in an isolated Linux x86_64 workspace using Python 3.12.16. The implementing engineer performed the checks and self-review. Codespaces qualification, independent release review, native first use, account operations and deployment remain untested for this candidate.

[Source candidate](https://github.com/Levi-Breedlove/starter-template/commit/1828b21b5b0340cb35044b47c6321a1b7d7c1a69) · [Baseline](https://github.com/Levi-Breedlove/starter-template/commit/5a3ded19d31b15f2475fe8c63eb9f1ec5c1ea628) · [Acceptance matrix](../../specs/0006-story-delivery/tasks.md) · [Evidence inputs](../../specs/0006-story-delivery/work.json)

## CHK-001 · Resume the right work

The [comparison](../../evaluations/compare_delivery.py) creates a temporary specification for each ordering of four otherwise eligible tasks. The saved choice is T-004. Both versions read the same task text and settings. The baseline ignores the new preference. A second pass holds T-004. The program fails if a suggestion is ineligible, repeated or missing from the expected three.

| Measured result | Baseline | Candidate |
| --- | ---: | ---: |
| Eligible choice listed first | 6 of 24 | 24 of 24 |
| Eligible choice visible among three | 18 of 24 | 24 of 24 |
| Blocked choice incorrectly suggested | 0 of 24 | 0 of 24 |
| Mean compact characters in the eligible cases | 1,654 | 1,798 |

The candidate spends 144 more characters per packet here to include the pass conditions. This measures selection at startup. No developer time, model usage, cost reduction or project speedup follows from these counts. The [navigation tests](../../tests/test_story_delivery.py) also exercise missing and malformed choices, real prerequisites, older task text, failed validation and bounded context.

## CHK-002 · One consultation and a visible estimate

A new booking request needs an outcome and a collision rule. The consulting recommendation is to preserve the first reservation and decline a second request. If this rule is unsettled, ask the decision owner how to handle the second customer. Once the brief supplies the answer, the local fixture displays zero repeated questions. With four current design decisions it displays three, each with a recommendation and reason. A future verification question stays out of the round.

The [packaged correction test](../../tests/test_distribution.py) uses an existing local contract. It reproduces an overwrite in a sequential, in-memory booking function. The short view consistently returns the selected task and rejection check. After repair the function confirms A, rejects B and retains A. The test records input-bound evidence, advances through completion, then changes the requirement to a waitlist. The earlier review is stale, the earlier pass no longer completes the task and no task is suggested. This fixture does not test concurrent requests or a managed database.

The synthetic example shows **45 active minutes** across 5 owner, 25 implementation, 10 verification and review, and 5 rework minutes. It keeps 15 minutes of waiting separate. Another case prices just one of four tasks and leaves the total unknown. Verified work leaves the estimate. These numbers test arithmetic. Forecasting a real project needs current scope and comparable observations. The 24-hour demonstration objective remains unmeasured.

## CHK-003 · Reproduce and upgrade

| Check | Observed result |
| --- | --- |
| Source suite | 220 tests passed in the candidate run. The baseline had 207. |
| Clean application | Three builds, including one from the committed source export, produced the same 103-file Git tree `197d2bfe262cfaa49f51a62769b41190c8a95ffd`. |
| Application checks | Setup ready with no selected work. The repository checker verified 78 Markdown files, 253 local links and 12 required files. |
| Previous distribution | The baseline reproduced the released 102-file v1.0.2 tree `3c883b2cf7210a815c02530a5946e6f8c8385eeb`. |
| Upgrade | Preview wrote nothing. Applying preserved edits in the application, brief and handoff. All 77 managed files matched the candidate. Applying again returned unchanged. |
| Conflict | A local edit to the managed task template blocked preview and apply. Every pre-existing file retained its bytes. |
| Existing repository | The adoption test preserved the mapped technology record, user instructions, application, infrastructure, CI, backlog and unsaved changes. |

The earlier active selection was `0004-developer-workflow`. Inspecting it on the baseline found four stale evidence warnings and six completion errors. Those historical records remain intact. The current checks apply only to `0006-story-delivery`. Do not use the old pilot as evidence of native behavior for this revision.

## Reproduce the local checks

Use an unused output directory and a separate trusted checkout of the baseline. From the candidate maintenance root run the following. The comparison creates only temporary work. The distribution procedure covers setup checks and the separate promotion controls.

```sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B scripts/check_repository.py
python3 -B evaluations/compare_delivery.py --root ../baseline
python3 -B evaluations/compare_delivery.py --root .
python3 -B scripts/package_template.py --output ../candidate
python3 -B ../candidate/.aws-workflow/scripts/workflow.py --root ../candidate doctor
python3 -B ../candidate/.aws-workflow/scripts/check_repository.py --root ../candidate
```

The maintainer can retrieve the tested source and retained receipts from this repository. Rebuild the application and compare the full tree before promotion. A change to the relevant inputs requires rechecking the affected scope. [Distribution procedure](../../docs/distribution.md)
