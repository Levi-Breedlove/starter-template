# Current handoff

**December 23, 2026 | Storage lifecycle patch.** [v1.1.2 qualification](releases/storage-1.1.2.md)
records 233 passing Ubuntu tests, repeated default-builder checks, independent
review and a fresh consultation. For promotion verify the [default branch](https://github.com/Levi-Breedlove/starter-template/tree/template)
and [v1.1.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.1.2)
against distribution `fff9e9fcac93548e3f77e5ca8a107d6865d01192`. Verify the same pin in
Project Scaffolder and retain the private backup. Git and Site release records
govern publication status. Existing projects require separate adoption.

## Previous qualification

**December 22, 2026 | Development lifecycle patch.** [v1.1.1 qualification](../evidence/0006-story-delivery/lifecycle-1.1.1.md) covers the stack-specific documentation, capacity and recovery checks, and conditional Docker guidance. All 231 Linux tests passed. Both builds produced the same 106-file tree. The existing-project checks preserved local edits. A fresh ChatGPT session completed the owner-approved first-use check. Native Codespaces startup was outside this release check.

**Release verification.** Compare the [default template](https://github.com/Levi-Breedlove/starter-template/tree/template) and [version tags](https://github.com/Levi-Breedlove/starter-template/tags) with the qualified distribution `aa0a1db9cf403778181a61cf53fafa85aebc762c`. The Project Scaffolder bundle should use that same revision. The previous distribution [v1.1.0](https://github.com/Levi-Breedlove/starter-template/tree/v1.1.0) remains available for recovery. Existing repositories keep their own project records.

## Earlier release history

**Predecessor to v1.1.0.** The verified predecessor is [v1.0.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.0.2), commit `028d20f7e8cb43de7b962cf61c255e3350b96af6`. Its [maintenance pull request](https://github.com/Levi-Breedlove/starter-template/pull/3) records the tested distribution and release scope.

**December 15 qualification.** [Story delivery](../specs/0006-story-delivery/tasks.md) is complete for the reviewed source. The [December 15 qualification](../evidence/0006-story-delivery/qualification.md) records the updated evidence, 230 Linux checks, reproducible package, real upgrade and independent review. The [December 13 checks](../evidence/0006-story-delivery/verification.md) are retained for their original revision.

**v1.1.0 handoff.** The [first consultation](../evidence/0006-story-delivery/first-consultation.md) passed in Work Mode. The [release package](releases/starter-story-delivery.md) identifies the exact distribution, recovery point and scope. Check the live [template branch](https://github.com/Levi-Breedlove/starter-template/tree/template) and [version tags](https://github.com/Levi-Breedlove/starter-template/tags) for promotion status. Existing application repositories retain their own release history.

**Earlier evidence.** Refer to the [native pilot](../evidence/0004-developer-workflow/native-pilot-closeout.md), [first-use observation](../evidence/0004-developer-workflow/native-first-use.json) and [documentation review](../evidence/0005-repository-documentation/closeout-review.md) when their tested scope applies. The [prior maintainer handoff](https://github.com/Levi-Breedlove/starter-template/blob/64e3a990667fe8a6bdf7d9f91c24652c3d5d7b1b/delivery/current-handoff.md) preserves the dated chronology. Use the [distribution procedure](../docs/distribution.md) for a separately authorized release.
