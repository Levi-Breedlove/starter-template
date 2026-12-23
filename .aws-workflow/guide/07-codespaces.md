# GitHub Codespaces readiness

Codespaces is a first-class development environment for this workflow. Keep the
existing configured Codex client, official AWS toolkit and project controls.
The ordinary in-session consultation works even when optional nested native
execution is unavailable. This template does not provision or authenticate a
client, install packages, alter trust, or create a background process.

## Sustainable development and container lifecycle

At first use, and before a heavy build or integration cycle, inspect relevant
local capacity and recovery requirements. Record the observed filesystem, free
space, inode availability, tool versions, required build/test peak and safety
margin in the mapped environment record. Use ordinary work receipts for changes;
a new report or monitoring script is not needed on every iteration.

For container projects only, first use built-in read-only diagnostics (when
supported by the installed versions and available Docker connection):

```sh
df -hT
df -i
docker system df -v
docker ps -a --size
docker image ls --digests
docker volume ls
docker buildx ls
docker buildx du
```

Reconcile filesystem usage with Docker shared/unique layers, BuildKit caches,
container writable layers, named and anonymous volumes, logs, dependency caches,
worktrees, archives and extensions. Do not sum shared image sizes. Classify
objects by ownership, requirement, reproducibility and recovery needs; measure
actual reclaimed bytes and repeat-build peak consumption when cleanup is approved.

Use the selected project's existing Dockerfile and Compose model. Prefer
multi-stage/minimal runtime images, pinned reusable bases and dependencies,
`.dockerignore` exclusions, a single canonical local integration project where
appropriate, named persistent volumes, and temporary tests and opt-in auxiliary
services. Reuse tested artifacts across verification; bound caches/logs with
supported settings appropriate to observed demand. Keep necessary release
identities and recoverable artifacts, not a local copy of each checkpoint.
Durable registry retention requires separate authorization and access.

Do not run a broad prune, full Codespace rebuild, volume removal, resizing or
other destructive operation merely because space is low. Confirm exact targets,
ownership, preservation, recoverability, expected bytes and authority first.
Normal test teardown follows the project's authorized lifecycle and must not
remove persistent data or protected evidence. If storage remains insufficient,
stop the affected build and explain the measured gap. Preserve current work and
apply other independent, authorized improvements instead.

Official sources: [Docker build practices](https://docs.docker.com/build/building/best-practices/),
[Docker disk usage](https://docs.docker.com/reference/cli/docker/system/df/),
[BuildKit cache usage](https://docs.docker.com/reference/cli/docker/buildx/du/),
[Compose teardown](https://docs.docker.com/reference/cli/docker/compose/down/),
[Codespaces rebuild behavior](https://docs.github.com/en/codespaces/developing-in-a-codespace/rebuilding-the-container-in-a-codespace).
Review version-specific upstream guidance before applying a change; a read-only
inventory does not prove the environment is ready or a cleanup is safe.

## Check the correct execution context

Open a **regular VS Code integrated terminal in Codespaces**, rather than a shell
command launched by a running agent. The process that starts Codex must have
the supported access to its existing state directories. Do not elevate privileges,
remount protected paths, copy credentials into the workspace, or disable sandbox
or approval controls.

From the application root, use the installed workflow CLI:

```sh
python3 .aws-workflow/scripts/workflow.py --root . native-check --pilot
```

This is a read-only metadata check, not a model invocation. The command returns
1 on a missing prerequisite, an apparently nonwritable state directory, or an
unresolved metadata check. A zero exit means **no known blocker**, not proven
native startup. The default native runner also checks these observable
prerequisites before reserving a run or dispatching a model. Ordinary
`doctor` still checks package and mapped context, independently of native
execution readiness.

Review the actual client version and available command options in that same
ordinary terminal:

```sh
codex --version
codex exec --help
```

Confirm the actual configured state locations in your existing supported client
configuration, without printing secret files or modifying the settings. Codex
defaults its state home to `~/.codex` unless `CODEX_HOME` is set. SQLite state
may use `CODEX_SQLITE_HOME`, but a configured `sqlite_home` takes precedence.
Other settings such as `log_dir` may also affect startup. The metadata check does
not read configuration or authenticate, cannot see configured overrides, and
cannot prove file-specific write access or policy permission. Relative environment
overrides require operator review; the preflight conservatively refuses them.

| Observation | Smallest useful next step |
| --- | --- |
| Ordinary terminal shows no known blocker; nested agent shell reports read-only state | Use the ordinary terminal for the separately authorized native trial, preserving the documented sandbox and approval settings. Do not launch it recursively from the restricted agent. |
| Ordinary terminal also reports read-only state | Stop. Have the environment owner restore supported client state access or use an existing authorized configured client. Do not bypass a managed mount. |
| Client or required executable missing | Use the official setup instructions through the user's normal installation process. Do not install as a side effect of preflight. |
| State directories appear writable but startup fails | Retain the actual sanitized startup error; review actual configured locations and client controls with the environment owner. Do not repeat an allocated pilot stage. |

Check the launch terminal before reserving an additional native invocation. Retain the observed result, existing authorization and any failed attempts. Inspect an interrupted run before deciding whether another attempt is permitted.

## Start the natural consultation

Open the adopted application root in Codex and type **`start`** (or say
“Start my AWS project”). Codex checks local setup and reads the mapped context
using the [quickstart](00-quickstart.md). On first use, it should welcome the
developer, reflect known intent and ask only material questions. For example:

> Welcome! I'll be your AWS consultant and delivery partner. I'll help turn
> your idea into a practical design, requirements, tasks, and verified work.
> What outcome are you trying to deliver, and who will use it?

If a goal or existing project is supplied, reuse it and explain the next
recommendation instead of asking again. Save actual answers in the mapped
records. Resume saved consultation or implementation on later turns.
Installation and hooks do not send unsolicited messages or authorize model
runs or AWS operations. Record the selected client and actual result when evaluating first-use behavior.

Official references:
[Codex environment variables](https://learn.chatgpt.com/docs/config-file/environment-variables),
[configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference),
[GitHub Codespaces persistence](https://docs.github.com/en/codespaces/developing-in-a-codespace/persisting-environment-variables-and-temporary-files).
