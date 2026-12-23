# Official source ledger

AWS toolkit and emulator entries reviewed on 2026-11-24. Earlier reference review on 2026-11-22. These sources support product integration and AWS operation boundaries. Repository workflow choices are the project's own design. Current files contain no third-party workflow comparison or copied prompt collection.

The GitHub, feature planning, architecture diagram and decision record references below were checked on 2026-12-15.

| Topic | Primary source | Use |
| --- | --- | --- |
| New repository handoff | [GitHub template creation](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template) | Each application starts independently. A complete Site ZIP already includes the starter. |
| Feature planning | [Feature specifications](https://kiro.dev/docs/specs/feature-specs/) | Use traceable requirements, a scoped design and a task plan. Use a sequence view when interactions need one. |
| AWS service drawings | [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) and [reference architectures](https://docs.aws.amazon.com/reference-architecture-diagrams/) | Select current artwork and relevant service patterns. Keep project layout decisions distinct from AWS requirements. |
| Design rationale | [AWS decision record process](https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html) | Retain the context and consequences of significant architecture choices. |
| Codex project instructions | [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Project instruction discovery and scope. |
| Codex native events | [Hooks](https://learn.chatgpt.com/docs/hooks) | Supported event/configuration shapes and client trust requirements. |
| Codex delegation | [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) | Supported delegation; repository roles do not themselves register agents. |
| Noninteractive execution | [Codex exec](https://learn.chatgpt.com/docs/non-interactive-mode) | Potential future bounded worker adapter. |
| SDK | [Codex SDK](https://learn.chatgpt.com/docs/codex-sdk) | Potential programmatic orchestration boundary. |
| Persistent client interface | [App Server](https://learn.chatgpt.com/docs/app-server) | Future option only if a persistent controller is needed. |
| AWS toolkit setup | [Quick start](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) | Official agent integration and public-versus-credentialed use. |
| AWS toolkit source | [aws/agent-toolkit-for-aws](https://github.com/aws/agent-toolkit-for-aws) | Published official implementation and identity. |
| Guidance discovery | [Skills](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/skills.html) | Search and retrieve relevant official guidance when allowed. |
| AWS tool scope | [MCP tools](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/understanding-mcp-server-tools.html) | Public information versus operational actions. |
| Official Codex plugin identities | [Codex marketplace](https://github.com/aws/agent-toolkit-for-aws/blob/main/.agents/plugins/marketplace.json) | Discover the current official catalog and per-plugin manifest before selecting capabilities. |
| Local AWS integration | [Emulator compatibility](https://docs.aws.amazon.com/emulator/latest/userguide/check-project.html) · [security](https://docs.aws.amazon.com/emulator/latest/userguide/security.html) · [published releases](https://github.com/aws/aws-emulator/releases) | Match API behavior to fidelity evidence and isolate each local test job. |
| AWS permissions | [Toolkit IAM](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/security_iam_service-with-iam.html) | Actual service authorization. |
| CDK preview behavior | [cdk diff](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.html) | Method-dependent side effects. |
| Existing resources | [CloudFormation import](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html) | Adoption validation limitations. |
| Deployed divergence | [CloudFormation drift](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html) | Coverage and observation limitations. |

## Technology-specific guidance

For non-AWS choices, consult the maintainer's applicable version of official
documentation, release notes and security advisories, not AWS documentation
alone. Record the actual version, source, implication and verification in the
mapped technology or work record. Do not infer availability from a link.

Container and Codespaces guidance reviewed on 2026-12-22:

| Topic | Primary source | Use |
| --- | --- | --- |
| Container build design | [Docker build best practices](https://docs.docker.com/build/building/best-practices/) | Use appropriate multi-stage builds, shared stages, trusted bases and small runtime images. |
| Image and container storage | [Docker disk usage](https://docs.docker.com/reference/cli/docker/system/df/) | Reconcile shared and unique storage rather than adding virtual image sizes. |
| Build cache | [Buildx disk usage](https://docs.docker.com/reference/cli/docker/buildx/du/) | Inspect the relevant builder's cache and reclaimable/shared records. |
| Local stack lifecycle | [Compose teardown](https://docs.docker.com/reference/cli/docker/compose/down/) | Respect project scope, persistent data ownership and actual cleanup permission. |
| Codespace recovery | [Codespaces rebuild](https://docs.github.com/en/codespaces/developing-in-a-codespace/rebuilding-the-container-in-a-codespace) | Understand cache and persistence boundaries before any rebuild. |
| Builder selection | [Docker builders](https://docs.docker.com/build/builders/) | Check the context, driver and overrides before assuming which builder is active. |
| Build retention | [Cache optimization](https://docs.docker.com/build/cache/optimize/) and [garbage collection](https://docs.docker.com/build/cache/garbage-collection/) | Reuse stable layers and check the builder's native retention settings. |
| One-off workloads | [Compose run](https://docs.docker.com/reference/cli/docker/compose/run/) and [tmpfs mounts](https://docs.docker.com/engine/storage/tmpfs/) | Remove one-off containers, bound memory use and account for swap. |
| Scoped scratch | [Python temporary files](https://docs.python.org/3/library/tempfile.html) | Prefer scoped directories with automatic cleanup, including on exceptions. |

Documentation review is not a live client test. Fixture results, actual client observations and eventual AWS outcomes are recorded separately under the relevant work item. No video-derived implementation claim is required by the current build; historical research delivery is retained only as a historical receipt.
