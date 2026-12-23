# Starter Template v1.1.1 qualification

The [maintenance source](https://github.com/Levi-Breedlove/starter-template/commit/566aeb2b1f18f27232ae3bfddfebef68b1d4858f) has tree `e4f7cd414d367657417f53a8b957a8f16cdbca35`. The [application candidate](https://github.com/Levi-Breedlove/starter-template/commit/aa0a1db9cf403778181a61cf53fafa85aebc762c) has tree `16783efb7d38a91dae5702440c59428614d56243`. Its parent is [v1.1.0](https://github.com/Levi-Breedlove/starter-template/tree/v1.1.0) at `b3cd4c04114deea45b360c0a43feafea786914ba`. The maintenance PR adds the results and updates the work record. None of those records enter the application package.

## Linux checks

The [Ubuntu 24.04 job](https://github.com/Levi-Breedlove/starter-template/actions/runs/51265684996/job/158358116311) passed on December 23, 2026 UTC (December 22 Pacific). The [isolated workflow](https://github.com/Levi-Breedlove/starter-template/blob/4a5f15d7cd75c77e0bba3a2f7798270a325de85d/.github/workflows/starter-qualification.yml) pins all three inputs. A quoting error in the first workflow prevented any job from starting. The correction changed only that branch.

- Python 3.12.3 and Node.js 22.23.5 ran the offline suite. All 231 tests passed, including the new stack-neutral lifecycle check. The source checker found no issues in 139 Markdown files and 545 links.
- CHK-002 covered missing estimates and waits, the booking consultation, answer reuse on resume, and a correction that invalidates earlier evidence. The selection comparison also ran against the maintenance base.
- CHK-003 covered new and existing applications. Two clean packages and the disposable Git copy had the same 106-file tree. The installed doctor found no active work. The application checker found no issues in 79 Markdown files and 262 links.
- The v1.1.0 upgrade preserved synthetic edits to application code, brief, handoff, technology and environment records. A modified managed file blocked preview and apply without writes. After the test restored that file, all 80 managed hashes matched and the second apply made no change.

A separate read-only reviewer inspected all 13 changed source paths, the candidate tree, the managed instruction block and all 80 managed hashes. The reviewer found no release blocker. The repository copy matched all 106 Git blob IDs and modes. The Linux job covers installation and packaging. The Windows hard-link failure seen in the earlier preview also reproduced on the unchanged baseline.

## First use

The owner selected a fresh ChatGPT review for this release under the [distribution procedure](../../docs/distribution.md). An isolated copy with its own initial commit, no remote, no active work and the same application tree received only `start`. One attempt completed within the 360-second limit with zero retries. The observation window ran from 06:29:15 to 06:30:29 UTC. The response was

> Hi Levi! I’ll be your AWS consultant for this project. Your local setup passed its checks, and we’re starting with a fresh application.
>
> **Who will use the application first, and what should they be able to accomplish?**
>
> I recommend starting with one complete user journey and one realistic failure case. That gives us a small, testable demo before we commit to AWS services. Live AWS behavior will need separate verification later.

The reviewer identified the booking example as illustrative, recorded capacity and left product decisions open. Only `project/brief.md` and `delivery/current-handoff.md` changed in that copy. Their resulting SHA-256 values were `1032e62fb136265f76a19677edbff9538414902d5f9c878651e1336ab3d90333` and `923c42c9e160def7d241e7ff4148f9023a193a24ce70ac2a8bbcba0167a71b96`. The doctor reported ready with no active work, the checker passed 79 Markdown files and 265 links, and the Git whitespace check passed.

The candidate excludes both consultation edits. This observation covers the interactive first question. Native CLI startup, Codespaces sign-in, hooks, application container execution and AWS behavior remain untested. No account or deployment authority transfers to a generated project.
