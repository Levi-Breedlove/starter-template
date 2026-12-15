# AWS architecture diagrams

Use this view to explain one user journey or a single deployment boundary. Identify the audience and the question it needs to answer. Trace each component and connection to the project architecture, contract, task or explicit assumption. Label proposals as proposed. Keep current and future states in separate views.

## Start with one source

Open the existing project model in `docs/diagrams/architecture.json` if present. A Project Scaffolder plan also works as input. Keep the complete consultation private. For a new view, use the [generic example](../../templates/architecture.json) as a shape reference and replace the sample topology. Include only services the project uses. Keep a stable component ID and a short role for each icon. Map the actual task IDs when useful.

Use the [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/) archive and compare the [AWS reference diagrams](https://docs.aws.amazon.com/reference-architecture-diagrams/) for the relevant services. Confirm material service behavior in current AWS documentation. The spacing and line conventions here match Project Scaffolder. They are project choices. The example is illustrative.

## Compose the view

- Read left to right. Put the actor outside AWS, followed by the actual entry point, compute and state. Put identity, supporting services and observability in separate lanes. Connect services directly where that is how the workload behaves.
- Frame only the actual boundaries. Keep global services outside a Region frame. Show VPCs, Availability Zones, public and private subnets only where applicable. Use a separate network view when a full deployment would obscure the request path.
- Use a white canvas, original 48 pixel service artwork, 32 pixel boundary marks, dark labels and a short muted role. Use one component per cell with consistent gutters. Leave clear lanes for elbows and keep all endpoint labels visible. Place groups using inclusive grid coordinates.
- Label the connection with a short action or protocol. Use solid request arrows, dashed trust relationships, dotted operational signals and dash-dot events. State any trust direction in the adjacent prose. The legend uses only the types present.
- Start with one to twelve components per view. Split dense drawings by question before shrinking labels. The renderer accepts up to 48 nodes, 24 groups, 96 links and a 12 by 12 grid per view.

## Regenerate offline

The diagram command uses the project's Python interpreter and Node.js 18 or newer with no packages. It runs only when invoked. It needs the [reviewed July 2026 ZIP](https://d1.awsstatic.com/onedam/marketing-channels/website/public/shared/architecture-icon-release/Icon-package_07312026.5846e92413caa21490223536cc97f1269e44fa92.zip) outside Git. Check AWS for a newer pack before new work. An update requires reviewing the archive digest, aliases and rendering together. Never bypass the digest check. No AWS credentials, hosted diagram service or network access are needed by the renderer.

From a new application root, set `AWS_ICONS_ZIP` to the local file. Use the existing project model, or point the second command at `.aws-workflow/templates/architecture.json` for the example.

```sh
python3 .aws-workflow/scripts/architecture.py --icons "$AWS_ICONS_ZIP" --list
python3 .aws-workflow/scripts/architecture.py docs/diagrams/architecture.json --icons "$AWS_ICONS_ZIP" --output .workflow-state/architecture-review
```

In the maintenance checkout omit the `.aws-workflow/` prefix. Choose a fresh directory for each run. The command refuses to overwrite a prior drawing. Inspect the result before adopting the three files in `docs/diagrams/`. Preserve manual edits in draw.io and reconcile them in the source model first. Export PNG from the approved SVG at sufficient resolution if needed.

## Review the actual result

1. Compare the source, SVG and editable draw.io at reading size. Confirm the component IDs, arrow direction, labels, frame membership, colors, icon dimensions and connected edge endpoints. Move one grouped component in a disposable draw.io copy to check editability.
2. Trace one successful path and its relevant denial or failure. Confirm service scope, access paths, boundaries and ownership. Adjust rows or columns for obscured labels, crossings, missing arrows or collisions. Split the view if it remains dense.
3. Link the diagram from the system design and supply a short text description of the path and its limitations. Record what was visually checked and which service decisions remain open. A rendering check provides no deployment or operating evidence.
