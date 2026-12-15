# Story delivery and architecture verification

December 15, 2026. These observations cover the maintenance contract and generated application files. The separate native first-use check and release decision are recorded in [the release package](../../delivery/releases/starter-story-delivery.md).

| Input | Identity |
| --- | --- |
| Maintenance baseline | [5a3ded1](https://github.com/Levi-Breedlove/starter-template/commit/5a3ded19d31b15f2475fe8c63eb9f1ec5c1ea628) |
| Reviewed source | [ce4a701](https://github.com/Levi-Breedlove/starter-template/commit/ce4a701de16ac995d868fc6d45e21388c31cc0ff) |
| Git source tree | `71f413f46e8191f91d4df8dffb739e1459ac7e36` |
| Git application tree | `3ea1dd8872f1cf4e2ec0df0bf4c437ac962a7faf` |
| Prior distribution | [v1.0.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.0.2) at `028d20f7e8cb43de7b962cf61c255e3350b96af6` |
| Official artwork SHA-256 | `d2d166c453526471749d520e0db022c459abef759d2946cf2dd1d1c992dc6526` |

The [qualification job](https://github.com/Levi-Breedlove/starter-template/actions/runs/49513835612/job/152435202653) used Ubuntu 24.04, Python 3.12.3 and Node 22.23.5. The [single-run definition](https://github.com/Levi-Breedlove/starter-template/blob/4474cab1c00c39a7f28d86a515b61473a2a3c74b/.github/workflows/starter-qualification.yml) fetched the three pinned commits and checked the icon archive digest before testing. No repository write token, AWS credentials or model invocation was used in that job. The first [226-test run](https://github.com/Levi-Breedlove/starter-template/actions/runs/49512962440) and [December 13 receipt](verification.md) retain their own scope.

## CHK-001 · Resume the selected eligible outcome

The [comparison](../../evaluations/compare_delivery.py) checked all 24 task orders with and without a hold on the selected task. The baseline placed the eligible selection first 6 times and in the first three 18 times. The revision placed it first all 24 times. Neither implementation suggested the blocked selection. Average compact context length increased from 1,654 to 1,798 characters in the eligible case. The [story checks](../../tests/test_story_delivery.py) also passed for dependencies, legacy ordering, malformed input, interrupted work, changed evidence and context limits. These are selection measurements only.

## CHK-002 · Consultation and remaining effort

The new booking fixture reused the saved conflict rule and kept the consultation to at most three current questions. The [installed correction test](../../tests/test_distribution.py) reproduced an overwrite, preserved the first reservation after correction and withdrew stale completion when the requirement changed. The effort tests separated waits and missing estimates from active categories, removed verified work from the forecast and reconsidered it after evidence changed. The booking fixture tests sequential behavior. It makes no concurrency or cloud claim.

## CHK-003 · Package, reproduce and upgrade

All 230 tests passed without skips. The source checker inspected 136 Markdown files and 531 links. Both clean installations produced the same 106-file tree. The disposable Git copy matched the same tree, reported ready with no active work, and passed checks on 79 Markdown files and 259 links. Greenfield, mapped brownfield and repeat installation tests passed. Upgrading a disposable v1.0.2 copy preserved synthetic edits to application code, the project brief and the handoff. A managed-file conflict stopped preview and apply without file changes. Restoring the managed file allowed installation, all 80 managed hashes matched, and a repeat apply made no changes.

Four integration fixtures exercised requirements-first, design-first, quick and plan-led exports against the new package. Each resumed the selected specification with no validation issues and no work implicitly authorized. The fixture without a design stayed diagram-free.

## Independent review

A fresh Codex reviewer inspected the diff against the maintenance baseline, the acceptance criteria, implementation and job evidence. The first review reproduced split Unicode characters, invalid deep boundary dimensions and malformed task references. It also recommended checking the renderer assets at installation. The fixes encode all files before creating the output directory, preserve Unicode code points, reserve space for nested frames, require valid unique task references and check both scripts and the guide.

The reviewer independently recomputed both Git trees, confirmed all 80 managed hashes, checked invalid IDs and Unicode, replayed 1, 6, 13, 14 and 24 boundaries and reproduced three project diagrams byte for byte. The revised source passed independent code review with no remaining blocking findings. Native startup, live deployment and branch promotion require separate observations.
