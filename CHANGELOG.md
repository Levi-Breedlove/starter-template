# Release and upgrade notes

## 1.1.2

- Choose temporary storage by workload, verify automatic cleanup and protect persistent data. Measure memory and disk separately for tests, integration, builds and scans.
- Prefer native tools throughout the repository. For Docker projects, verify the default Engine builder and bound cache growth. This update changes guidance and checks only. It installs no services and removes no data.

## 1.1.1

- Use the maintainer's versioned guidance for each technology, and record the decision and verification in existing project records.
- Check capacity and recovery early. For container projects, track shared storage, temporary workloads, persistent data and retention. The template adds no runtime or automatic cleanup.

## 1.1.0

- Resume the selected eligible story with its pass condition and rejection case. Use `status --brief` for the short view.
- Show remaining active effort separately from waiting. Existing tasks keep their IDs, review gates and execution policy. New story fields are opt-in.
- Plan vertical slices around demonstrable outcomes. Record each failure case and the reason for each dependency.
- Generate editable draw.io and SVG views from a project-owned architecture model using the included diagram guide. The starter contains no project diagram. Rendering uses Node.js and a verified official icon archive. Neither is needed for ordinary planning.

## 1.0.2

- Updated the developer README. The installed workflow was unchanged.

## 1.0.1

- Provide a concise developer README for Codespaces onboarding and project organization. The first-feature guide follows one appointment-booking change from requirement through verification.
- Seed reusable naming and ownership conventions in new project structure records. Existing applications retain their own structure documents and mappings during adoption and upgrade.

## 1.0.0

A version tag identifies an accepted distribution build. This series introduces a preinitialized GitHub template, five project foundations, seven conversational entry points, an executable specification workflow, on-demand official AWS guidance and optional operation-scoped local emulation. The ongoing project's requirements, data and deployment decisions belong to its developer.

## Upgrading an adopted application

Commit or otherwise preserve existing work under its normal controls. Use a separate checkout of the intended release. Preview the bootstrap against the application with its original adoption mode and `--upgrade`. Review the mappings, package changes and managed instruction block, then repeat the same command with `--apply`. Run the installed `doctor`, review the saved handoff, and reverify affected work before continuing. If local edits conflict with managed bytes, inspect the original and new versions and resolve the conflict deliberately. Keep user-owned records and existing task authority.

Choose a tagged revision after release, and retain the previous package revision for recovery. An application generated from a GitHub template has its own Git history. A later template release does not update that application automatically.
