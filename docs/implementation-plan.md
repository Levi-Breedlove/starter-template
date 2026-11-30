# Implementation priorities

## Repository hygiene and sustainable development

**Planning record.** This is the maintenance roadmap for the next bounded specification. The released application starter is [v1.0.2](https://github.com/Levi-Breedlove/starter-template/tree/v1.0.2). Existing applications select their own changes. Implementation, promotion and adoption are separate decisions. At activation, use the existing [specification workflow](reference/specification-operations.md). Its task ledger owns completion.

### Order and effort

| Trigger | Work and owner | Estimated focused effort |
| --- | --- | --- |
| Next ordinary checkpoint in an active application | The existing engineer uses the current handoff, selected task and cited evidence. Update the next action, its pass condition, relevant waits and the latest receipt. Keep the dated narrative in the evidence record. Finish the current engineering obligations first. | 0.5–1 hour once, within ordinary delivery |
| After qualification and before portfolio publication | The existing engineer and usual reviewer classify one high-traffic document and one checkpoint family using the application's existing documentation map. Publish a bounded, reversible change only for candidates with verified references and recovery. | 4–8 hours for the first bounded set |
| Before the next substantial consumer implementation | The template maintainer scopes the changes below against current guides, existing examples and checks. Use the existing spec, review and distribution procedure for the accepted slice. | 2–3 hours to specify, 5–9 hours to implement and verify if authorized |
| A reviewed maintenance release exists and a parked consumer is due to resume | The consumer engineer compares the release with its own contracts and records adopt, adapt or defer in its existing handoff. Keep approved design and task IDs. | 0.5–1 hour for assessment |

These estimates cover active work. Release decisions, access waits and application deployment time are separate. Finish the first bounded set before considering another.

### Proposed specification

**Navigation and ownership.** Give each subject one maintained home. The handoff selects work, the task owns completion and acceptance, and the receipt records what happened. Keep the current decision, next action, pass condition and evidence link within the initial handoff view. Read other documents when a named question requires them. Replace superseded narrative with a link to its immutable revision and path. Git owns engineering records. A configured tracker owns management fields and follows its project's cadence.

**Evidence and retirement.** Use the existing receipt format. Record the criterion or step, tested source and relevant input versions, method, result including meaningful warnings or skips, evidence location, scope and reviewer when required. Give required artifacts a custodian, durable location, digest or version, retention trigger and retrieval procedure. Put sanitized receipts in Git, retrievable images in the approved registry and sensitive originals or unique recovery material in approved restricted storage. Verify retrieval from outside the producing workspace according to the existing evidence contract. A checksum proves identity only when the bytes can be retrieved.

| File class | Treatment during the bounded cleanup |
| --- | --- |
| Active operating documentation | Keep one guide per subject and point other entrypoints to it. |
| Authoritative specifications and task records | Preserve IDs, requirements, decisions, acceptance mappings and reviewed history. |
| Required verification evidence | Preserve the original or its approved durable location, identity, scope and access procedure. |
| Superseded historical material | Resolve the exact path at a retained immutable revision before shortening the living document. |
| Generated or redundant artifacts | Check consumers, packaging, uniqueness and retention. Demonstrate reproduction or retrieval, update references, then propose retirement in a normal reviewable commit. Hold uncertain cases. |

**Reproducible development.** Version the environment recipe, dependency locks or image digests, fixture generator and seed, database schema and initialization, and test-certificate generation. Generate fresh test keys and keep private material out of Git. A fresh disposable workspace must recreate the expected data and a trusted connection, reject an untrusted one, and repeat the relevant outcome without old container IDs, mounts, caches or a prior workstation. Keep disposable state separate from evidence needed to recover or substantiate an earlier result.

**AWS reuse.** For a material infrastructure decision, start with the service documentation and targeted discovery in the official AWS Agent Toolkit. Compare the closest maintained pattern for architecture fit, security, supported versions, ownership and operating cost. Consult the relevant catalogs below as needed. Record the chosen pattern or the specific reason for custom work in the existing design or task. Reuse the prior comparison while its inputs hold. [AWS Documentation](https://docs.aws.amazon.com/) · [AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/patterns/welcome.html) · [AWS Architecture Center](https://aws.amazon.com/architecture/) · [AWS Solutions Library](https://aws.amazon.com/solutions/) · [AWS Solutions Constructs](https://docs.aws.amazon.com/solutions/latest/constructs/welcome.html) · [Official AWS samples](https://github.com/aws-samples) · [AWS Agent Toolkit](https://github.com/aws/agent-toolkit-for-aws)

**Proportionate engineering.** Use Direct for a known, low-risk edit, Quick for a bounded change with connected requirements, design and checks, and Standard where cross-component behavior, risk or uncertainty warrants separate design and review. Reuse source-bound evidence when the criterion, inputs, environment and reviewer scope still apply. Rerun the affected checks and required integration gates after a material change or failure. Use the current engineer and established tools. Once the specified outcome and checks pass, close that work.

### How to verify the proposed improvements

Use the existing checkpoints and review. These observations belong to the affected change or release.

| Outcome | Observable result |
| --- | --- |
| Daily navigation and growth | A developer starting at the normal entry finds the selected task, pass condition, latest proof and resolver within five minutes using the handoff and its direct links. Sample two ordinary checkpoint diffs. Each updates current state once and links earlier results without appending a second narrative. |
| Authority and preservation | Each edited subject maps to one current owner. Changed references resolve. Before and after maps preserve the accepted IDs, decisions, scopes and evidence links. Retired paths resolve at a retained revision or verified archive. A normal revert restores the prior arrangement. |
| Evidence and environment | For each affected evidence class, retrieve a representative required artifact outside its original workspace and verify its identity. Recreate one synthetic scenario from documented inputs in a clean workspace and record its success and expected rejection. Keep historical custody and managed-service proof separately labeled. |
| Proportionate effort and reuse | An ordinary fix stays on its current task. The review identifies affected checks, reused receipts and any required integration gate. One representative AWS choice cites a maintained pattern or explains the material mismatch in the existing decision record. |
| Greenfield, brownfield and distribution | A clean starter opens with its intended entrypoints. An existing mapped project retains its files, local edits, task authority and evidence on repeat adoption. Run affected regressions and the existing required release suite. For distributed changes compare two builds, manifest hashes, file modes and source/distribution link checks. Confirm private evidence and maintenance history are excluded. Follow the [existing distribution procedure](distribution.md) for any separately authorized promotion. |

## Existing framework work

The [developer workflow plan](../specs/0004-developer-workflow/exec-plan.md) and its [task ledger](../specs/0004-developer-workflow/tasks.md) own the earlier release. [Focused context](../specs/0003-efficient-context/tasks.md), the [consultant workflow](../specs/0002-consultant-workflow/tasks.md) and the [foundation backlog](../specs/0001-workflow-foundation/tasks.md) retain their contracts. The frozen [native pilot](../evidence/0004-developer-workflow/native-pilot-closeout.md), [first-use observation](../evidence/0004-developer-workflow/native-first-use.json) and [v1.0.2 maintenance PR](https://github.com/Levi-Breedlove/starter-template/pull/3) record their own observed results. Consult those records when their scope applies.

Keep Python's standard-library implementation. Revisit hook, adapter or CI coverage, language migration, additional orchestration or an AWS release/recovery exercise only when a concrete project need and its normal authority justify it.
