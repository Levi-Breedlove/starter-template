# Starter Template release package

## Scope

Qualify [the maintenance candidate](../../evidence/0006-story-delivery/qualification.md) for a reusable GitHub starter. Its new behavior covers outcome selection, estimates, handoff integrity and project-specific architecture rendering. The proposed version is v1.1.0. The prepared clean commit `b3cd4c04114deea45b360c0a43feafea786914ba` has application tree `3ea1dd8872f1cf4e2ec0df0bf4c437ac962a7faf`. It descends from [v1.0.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.0.2). No consumer repository is an upgrade target.

## Qualification and release order

The Linux suite, copied application, upgrade and independent code review passed. The [distribution procedure](../../docs/distribution.md) requires a separate first-use observation in the configured Codespace before promotion. Use the clean application tree with the single prompt `start`, a 360-second timeout and no retries. Check included usage first. Capture the actual greeting, questions, inspection, file changes and completion. Preserve the observation even if it fails.

After the observation passes, verify the reviewed source, the current base and immutable application tree again. Merge the maintenance PR under repository controls. Advance the template branch only from `028d20f7e8cb43de7b962cf61c255e3350b96af6`. Verify its tree, default branch and template setting, then tag the exact distribution. Refresh the planner pin and verify its export against that commit. Existing projects keep their own history and upgrade deliberately.

## Stop and recover

Stop before a mismatched tree, unexpected branch movement, failed test, unavailable authority, missing first-use evidence or a charge. Keep the preceding release available. If a published revision needs correction, restore the prior verified tree through a reviewed forward commit, keep existing tags immutable and issue a corrected tag. Roll the planner back to its previous verified version when needed. No AWS infrastructure, deployment preview, database change or account operation is part of this package.
