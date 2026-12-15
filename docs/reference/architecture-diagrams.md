# AWS architecture diagrams

Use this view to explain one user journey or a single deployment boundary. Identify the audience and the question it needs to answer. Trace each component and connection to the project architecture, contract, task or explicit assumption. Label proposals as proposed. Keep current and future states in separate views.

## Start with one source

Start with the actual project architecture and implementation evidence. For a fresh project, leave the diagrams directory empty until there is a design to show. Never seed it with another project's layout, services, vocabulary or assumptions. Identify the user journey, propose only relevant boundaries and confirm consequential choices before drawing.

Read the project's existing `docs/diagrams/architecture.json` when present. A Project Scaffolder plan also works as input. Keep the complete consultation private. If a model is needed, create it from the agreed design with the following fields.

| Field | Content |
| --- | --- |
| `name` | Project or view title, up to 90 characters |
| `diagram.nodes[]` | Stable `id`, catalog `icon`, one-based `col` and `row`, short `role` and optional project `taskIds` |
| `diagram.groups[]` | `kind`, `label`, inclusive `left`, `right`, `top`, `bottom`. Kinds are cloud, account, region, zone, vpc, private, public or tier |
| `diagram.links[]` | `from` and `to` node IDs, action `label`, and `kind` chosen from request, trust, logs or event |

Keep node IDs between 1 and 31 characters, starting with a letter. Use letters, digits, underscores and hyphens. Use roles up to 32 characters, group labels up to 26 and link labels up to 24. Omit unused groups and links. Use distinct grid positions from 1 to 12. Inspect every layer for assumptions that belong to a different project.

Use the [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) archive and compare the [AWS reference diagrams](https://docs.aws.amazon.com/reference-architecture-diagrams/) for the relevant services. Confirm material service behavior in current AWS documentation. The spacing and line conventions here match Project Scaffolder. They are project choices. The example is illustrative.

## Choose only the views the project needs

| Question | Maintained view | When to use it |
| --- | --- | --- |
| Which services participate in the main user outcome? | AWS system architecture in `docs/diagrams/` | Once the AWS design is established. Render the source model as an editable draw.io file and an SVG. |
| What can start next? | Dependency graph derived from the canonical `tasks.md` | While sequencing work. Leave completion in the task list and derive the visual from its IDs and prerequisites. |
| Which call fails, retries or crosses an asynchronous boundary? | Sequence diagram alongside the scoped design | When ordering matters. Include the failure path and the observable result. |
| Where are the network, account and data boundaries? | Separate deployment or data flow view | When a second view would clarify trust, tenancy, routing or failover. Use only evidenced boundaries. |
| How does a release reach its target and recover? | Pipeline or recovery view linked to the runbook | When a real pipeline or operational procedure exists. Keep release decisions in their existing records. |

Keep lightweight flow or sequence sketches in the feature design using Mermaid. Use the AWS renderer for service and boundary drawings. The [workflow overview](../workflow-architecture.md) and [first-feature walkthrough](../../guide/03-first-feature.md) explain how to work. They do not describe a new application's architecture. For a consequential design choice link the existing decision record with its context, outcome and consequences. Reuse the project review process.

## Compose the view

- Read left to right. Put the actor outside AWS, followed by the actual entry point, compute and state. Put identity, supporting services and observability in separate lanes. Connect services directly where that is how the workload behaves.
- Frame only the actual boundaries. Keep global services outside a Region frame. Show VPCs, Availability Zones, public and private subnets only where applicable. Use a separate network view when a full deployment would obscure the request path.
- Use a white canvas, original 48 pixel service artwork, 32 pixel boundary marks, dark labels and a short muted role. Use one component per cell with consistent gutters. Leave clear lanes for elbows and keep all endpoint labels visible. Place groups using inclusive grid coordinates.
- Label the connection with a short action or protocol. Use solid request arrows, dashed trust relationships, dotted operational signals and dash-dot events. State any trust direction in the adjacent prose. The legend uses only the types present.
- Start with one to twelve components per view. Split dense drawings by question before shrinking labels. The renderer accepts up to 48 nodes, 24 groups, 96 links and a 12 by 12 grid per view.

## Regenerate offline

The diagram command uses the project's Python interpreter and Node.js 18 or newer with no packages. It runs only when invoked. It needs the [reviewed July 2026 ZIP](https://d1.awsstatic.com/onedam/marketing-channels/website/public/shared/architecture-icon-release/Icon-package_07312026.5846e92413caa21490223536cc97f1269e44fa92.zip) outside Git. Check AWS for a newer pack before new work. An update requires reviewing the archive digest, aliases and rendering together. Never bypass the digest check. No AWS credentials, hosted diagram service or network access are needed by the renderer.

From the application root, set `AWS_ICONS_ZIP` to the local file. Use the project model with the catalog IDs shown by the first command.

```sh
python3 .aws-workflow/scripts/architecture.py --icons "$AWS_ICONS_ZIP" --list
python3 .aws-workflow/scripts/architecture.py docs/diagrams/architecture.json --icons "$AWS_ICONS_ZIP" --output .workflow-state/architecture-review
```

In the maintenance checkout omit the `.aws-workflow/` prefix. Choose a fresh directory for each run. The command refuses to overwrite a prior drawing. Inspect the result before adopting the three files in `docs/diagrams/`. Preserve manual edits in draw.io and reconcile them in the source model first. Export PNG from the approved SVG at sufficient resolution if needed.

## Review the actual result

1. Compare the source, SVG and editable draw.io at reading size. Confirm the component IDs, arrow direction, labels, frame membership, colors, icon dimensions and connected edge endpoints. Move one grouped component in a disposable draw.io copy to check editability.
2. Trace one successful path and its relevant denial or failure. Confirm service scope, access paths, boundaries and ownership. Adjust rows or columns for obscured labels, crossings, missing arrows or collisions. Split the view if it remains dense.
3. Link the diagram from the system design and supply a short text description of the path and its limitations. Record what was visually checked and which service decisions remain open. A rendering check provides no deployment or operating evidence.
