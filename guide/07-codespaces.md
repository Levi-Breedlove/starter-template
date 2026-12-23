# GitHub Codespaces readiness

Codespaces is a first-class development environment for this workflow. Keep the
existing configured Codex client, official AWS toolkit and project controls.
The ordinary in-session consultation works even when optional nested native
execution is unavailable. This template does not provision or authenticate a
client, install packages, alter trust, or create a background process.

## Sustainable development and container lifecycle

### Choose storage by lifetime

Start with the smallest useful test. At onboarding and before a costly step,
inspect only the resources it needs. Use the mapped environment record for
changes and keep a compact result with the existing check.

| Need | Default | Verify |
| --- | --- | --- |
| Small, disposable data | Framework-native in-memory fixtures when behavior is equivalent | Check memory headroom. Use the real engine separately for dialect, locking, migrations and restart behavior. |
| Larger fixtures, extraction or scratch output | A private, per-run temporary directory on a filesystem with space | Use a scoped helper such as Python's `TemporaryDirectory` or a shell trap with `mktemp -d`. Clean only the owned directory on normal exit and handled failure. |
| Disposable Linux container files | Size-limited `tmpfs` only when memory permits | It can swap. Verify the mount and the container memory limit. Use disk for large or unpredictable writes. |
| Reproducible, expensive inputs | Native dependency and build caches with measured size or age limits | A cold build must still work. Confirm reuse on the next build and monitor retained bytes. |
| Development database or other state needed after recreation | An explicitly owned named volume or approved durable path | Separate test data. Check restart and recreation, and independently verify recovery before removal. |
| Unique work and release evidence | Git for source, approved protected backups for unique data, approved registry for release digests and rollback | Verify the remote revision or restore, keep a small receipt and follow retention policy. Never rely on a cache or scratch copy for recovery. |

Keep secrets out of fixtures, image layers, archives and logs. Use the approved
secret mechanism. Save only necessary sanitized diagnostics before teardown.
After interruption, inspect any leftovers and confirm ownership and authority
before removal. A hard kill can skip cleanup. Codespaces preserves the workspace
across container rebuilds. A workspace copy alone cannot recover a lost Codespace.

### Size each operation independently

On Linux inspect the real paths, including the actual working directory and
the temporary directory selected by the tool. For example:

```sh
scratch="${TMPDIR:-/tmp}"
findmnt -T "$scratch"
df -B1 -T . "$scratch"
df -i . "$scratch"
```

`/tmp` may share the workspace disk. Check the backing mount, quotas and
available inodes. Count a shared filesystem once. Check effective memory
limits and usage separately (for example, cgroup v2 `memory.max` and
`memory.current`, including parent limits). A tmpfs size is no promise of
available RAM. Account for concurrent tasks and temporary expansion.

For quick tests, integration, image builds and scans, compare available
resources with that operation's additional peak demand plus a justified
recovery margin. Respect approved limits. Avoid a universal free-space
percentage or applying a clean build estimate to a quick test. When demand is
unknown, run a bounded, monitored trial if permitted and safe. Otherwise report
the missing measurement. Hold only the affected operation. Keep independent
security and release gates intact.

### Use Docker only for container workloads

For container projects only, first use built-in read-only diagnostics (when
supported by the installed versions and available Docker connection):

```sh
df -hT
df -i
docker context show
docker buildx ls
docker buildx inspect
docker system df -v
docker ps -a --size
docker image ls --digests
docker volume ls
```

Verify the approved context, endpoint and its default Docker Engine builder
with the `docker` driver and bundled BuildKit. Inspect local scripts, Compose
and CI for `BUILDX_BUILDER`, `--builder`, builder setup actions and context
overrides. A selected Buildx builder can differ from the one used by
`docker build`. Prefer ordinary `docker build` with no overrides. Inspect the
correct cache with `docker buildx du --builder NAME` using the verified name.
If the builder differs, resolve the selection for this invocation or report
the conflict. Do not silently change shared settings, provision a second
builder or replace an approved pipeline. Require a documented capability gap,
approval and equivalence checks for any exception.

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

Keep stable dependencies before frequently changed code in the Dockerfile.
Use native BuildKit garbage collection and log rotation where supported.
Review existing limits before proposing changes. Avoid per-run cache purges.
Use Compose profiles for optional services. Run one-off tests with
`docker compose run --rm SERVICE` or reuse a running service. The flag removes
the one-off container. Check dependencies, logs, volumes and bind mounts
separately. A normal `docker compose down` preserves named volumes. Never use
`--volumes` as routine teardown. Build, scan and exercise the actual candidate
with its dependencies early, then verify the exact release digest before
authorized promotion.

### Check the next cycle

Record before, peak (when observed) and after values by resource. Repeat with
unchanged inputs and exercise a controlled failure. Verify no abandoned test
containers, databases or scratch files, intentional state survives recreation,
and cache growth settles within the chosen bound. Investigate unexplained
growth. A before/after delta alone cannot establish the peak.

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
