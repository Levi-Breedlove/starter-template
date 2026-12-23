# Environment capabilities: AWS project

**State:** Not assessed. The bootstrap helper uses only local Python file I/O.

Record available Codex surface/version, repository access, local verification
commands, and capability evidence when observed. Distinguish installed, available,
loaded, and tested plugins. Public documentation checks do not need account access.

For each applicable workload (quick test, integration, build, scan), record the
backing mount, available bytes and inodes, memory limit and headroom, measured
peak, recovery margin and post-run usage. Mark unknowns. Choose in-memory,
temporary disk, bounded cache or durable storage by size and required lifetime.
Record cleanup on success and failure and persistence across repeated runs.
Where containers apply, record the context, default builder and driver,
Docker/Compose/BuildKit versions and observed storage
by category, shared-layer accounting, peak build/test usage and a capacity
margin. Classify persistent data, protected evidence and reproducible artifacts;
record the retention owner and authorized cleanup boundary. Use actual observed
results, not default estimates. Omit checks irrelevant to the selected stack.

No AWS credentials, accounts, permissions, regions, resources, deployment access,
native hooks, or model orchestration are configured or tested by adoption.
Preserve existing `.codex` configuration and check supported setup documentation
before a separately authorized capability change.
