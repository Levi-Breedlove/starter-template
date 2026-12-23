# Current handoff

**December 22, 2026 | Development lifecycle review.** This candidate builds on `main` at `13f4d968`. It adds version-specific maintainer guidance, capacity checks and conditional container practices to onboarding and generated instructions. The published template remains at v1.1.0.

The new lifecycle regression passed. Two local installer previews produced identical bytes, all 80 managed hashes matched, and the 106-file preview passed the installed doctor and link checks. A repeat preview proposed zero changes. The existing application's mapped technology record and instruction prefix survived a brownfield preview.

The Windows suite ran 231 tests with 21 failures, 28 errors and five skips. All 47 affected test methods reproduced the same failure and error cases on unchanged `main`. Both builds stopped when Windows denied a hard link. The preview verifies planned contents only.

**Next for the maintainer.** Reverify [T-002 and T-003](../specs/0006-story-delivery/tasks.md) on Linux, including the full suite, clean packaging and upgrade checks. Follow the existing distribution procedure before promotion. The prior qualification below covers its original revision.

**Previous release.** The verified predecessor is [v1.0.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.0.2), commit `028d20f7e8cb43de7b962cf61c255e3350b96af6`. Its [maintenance pull request](https://github.com/Levi-Breedlove/starter-template/pull/3) records the tested distribution and release scope.

**December 15 qualification.** [Story delivery](../specs/0006-story-delivery/tasks.md) is complete for the reviewed source. The [current qualification](../evidence/0006-story-delivery/qualification.md) records the updated evidence, 230 Linux checks, reproducible package, real upgrade and independent review. The [December 13 checks](../evidence/0006-story-delivery/verification.md) are retained for their original revision.

**v1.1.0 handoff.** The [first consultation](../evidence/0006-story-delivery/first-consultation.md) passed in Work Mode. The [release package](releases/starter-story-delivery.md) identifies the exact distribution, recovery point and scope. Check the live [template branch](https://github.com/Levi-Breedlove/starter-template/tree/template) and [version tags](https://github.com/Levi-Breedlove/starter-template/tags) for promotion status. Existing application repositories retain their own release history.

**Earlier evidence.** Refer to the [native pilot](../evidence/0004-developer-workflow/native-pilot-closeout.md), [first-use observation](../evidence/0004-developer-workflow/native-first-use.json) and [documentation review](../evidence/0005-repository-documentation/closeout-review.md) when their tested scope applies. The [prior maintainer handoff](https://github.com/Levi-Breedlove/starter-template/blob/64e3a990667fe8a6bdf7d9f91c24652c3d5d7b1b/delivery/current-handoff.md) preserves the dated chronology. Use the [distribution procedure](../docs/distribution.md) for a separately authorized release.
