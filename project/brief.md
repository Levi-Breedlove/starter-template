# Project brief: Codex AWS Consulting and Delivery Bootstrap

**Current use:** Framework maintenance.  
**Owner:** Repository owner.  
**Scope basis:** The user's request for a complete, independent AWS consulting/specification/delivery template, with adaptive interviewing, greenfield and brownfield support, official AWS tooling, executable workflow support and neutral repository content.

## Desired outcome

A developer can give Codex a rough idea or existing project. Codex leads the consultation, reuses known answers, recommends technical choices from requirements, creates a coherent design and task plan, implements authorized work and reports meaningful verification. Saved context should support continuation without repeated discovery.

## Confirmed constraints

| Topic | Established decision |
| --- | --- |
| Agent | Codex; guided consultation is the default. |
| Questions | Ask only consequential gaps, at most three per turn; save answers as work develops. |
| AWS | Use relevant official Agent Toolkit for AWS capabilities available on the selected surface. Check authentication per operation. Defer sign-in and account-dependent work until the relevant authorized cloud integration or delivery stage. Reuse official installations. |
| Research | Current official sources; independent of personal skills. |
| Adoption | Greenfield and brownfield; preserve existing architecture, tools, files and delivery authority. |
| Implementation | Deterministic state/checks in local code; model judgment in concise instructions and reusable procedures. |
| Content | Standalone neutral workflow; no third-party workflow product names or domains. |
| Efficiency | Reduce repeated context and unnecessary work while preserving required quality, authority and evidence; measure improvements before ranking approaches. |
| Authority | Repository work and offline verification authorized; no AWS account/resource access or paid unattended service authorized. |

## Current work and remaining choices

The [story delivery specification](../specs/0006-story-delivery/requirements.md) covers this branch. The [developer workflow execution plan](../specs/0004-developer-workflow/exec-plan.md) records the earlier delivery. The [focused context](../specs/0003-efficient-context/requirements.md) and [consultant workflow](../specs/0002-consultant-workflow/requirements.md) retain the underlying contracts. Python is the local tool implementation, not an application runtime selection. No application stack, region, IaC framework, pipeline, budget or deployment target is selected by this bootstrap.

The requested setup/specification/reconciliation/controller source is implemented. Real-client behavior, actual hook loading, public toolkit availability on an adopter's surface, and cloud deployment need distinct observed trials. The user's standing manual approval applies before additional credit-consuming native model execution. No comparative model/product benchmark has been run. The local standard-library implementation remains the selected runtime.

## Continuation

[Current handoff](../delivery/current-handoff.md) · [Current tasks](../specs/0006-story-delivery/tasks.md) · [Historical foundation](../specs/0001-workflow-foundation/tasks.md)
