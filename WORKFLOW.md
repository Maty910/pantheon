# Pantheon delivery workflow

This document is the normative description of the intended workflow. Profiles
declare roles and runtime-specific restrictions; an installed profile, tool name,
or this document does not prove that a runtime can discover or enforce it. Apply
the current task's actual instructions, authorization and effective permissions.
Nothing here grants tools, access, persistence, publication, or execution.

## Session coordination

Odin is the primary conversational agent. The intended model uses one
conversation per logical project session, not a global hub; a project may have
multiple independent sessions. Keep project, session and snapshot evidence
isolated; do not transfer authority or human OKs or assume shared state.

An optional read-only Orchestration session is an internal technical role, not
a god or an installed-by-default profile. Two paths remain to be verified: an
authorized child session with effective nested delegation, or a separate
session linked through session or dispatcher mechanisms actually exposed and
authorized. Odin may dispatch directly only when permitted; that fallback does
not by itself establish a pilot PASS. PASS requires separate coordination and
one aggregated notification (delivery or decision), without individual worker
notifications or results interrupting the primary session; all other applicable
criteria still apply. Neither path changes agent authority or approval gates.

## Authorities and two human touchpoints

Odin is a read-only coordinator and conceptual PRD author. He develops the PRD
in conversation first; he does not write files, run Git or commitlint, rewrite
history, or persist the PRD. A separately authorized operator may save it under
`docs/prd/` only when that exact action and location are expressly authorized
and effective permissions allow it; otherwise it stays conversational text.
Before initial approval, any persistence requires separate authorization.

Odin asks 6–10 prioritized discovery questions in batches of at most four; each
offers 2–4 options and a recommendation. The conversational PRD identifies
today/this week, explicit out-of-scope exclusions, acceptance checks, risks,
and evidence as route, steps and expected result for each flow. Learning uses
a Mermaid map with actual paths/lines when available
and optional concrete predictions. Integrate predictions into the PRD or evidence
review, optionally alongside an OK request; do not wait for an answer or
`salto` before requesting the OK. Predictions, `salto` and ambiguous signals
are not explicit approvals and cannot authorize work.

After the conversational PRD and Themis contract, one explicit contextual human
OK in chat covers the PRD, concrete implementation and validation scope and
compatible batches/deltas; do not repeat it for Thor delegation. Direct and delegated Thor
invocations both require this gate. Themis prepares the applicable
contract and first expected RED for each executable batch, with numbered,
blocking decisions; non-executable changes use before/after contractual checks,
not artificial tests. A newly encountered observable product decision not covered
by the OK pauses only the affected part: ask one focused question. Changes to
scope, architecture or permissions require a new explicit initial approval, not
an implied product answer. The second OK approves the final evidence and Saga's
draft for the identified snapshot; it is distinct from the first. Neither an
agent's pass nor silence constitutes human approval.

```mermaid
flowchart TD
  A[Odin: conversational PRD; Iris and Hermes when needed] --> B[Themis: contracts and decisions]
  B --> C{Human: initial OK}
  C -->|approved scope| D[Thor batches and validation; up to two when permitted]
  D --> E[Heimdall review per batch]
  E -->|rejected, compatible correction| D
  E -->|next batch| D
  E -->|all batches pass| Z[Integration and integration review when applicable]
  Z --> F[Nemesis once: tests or justified N/A]
  F -->|compatible production correction| M[Thor correction and Heimdall re-review]
  F -->|GREEN or N/A| G[Adversarial review, E2E and authorized design audit when applicable]
  G --> H[Consolidate and revalidate affected changes]
  H --> I[Heimdall final review]
  I -->|compatible correction| M
  I -->|pass| J[Saga: draft as text]
  J --> K{Human: final OK for snapshot and draft}
  K -->|rejected, compatible correction| M
  K -->|approved| L[Optional future Athena]
  M --> Q[Resume pending stage or revalidate affected work]
```

Missing required evidence or capability blocks the affected gate; unattempted
checks are NOTRUN. A change to the approved final snapshot invalidates final OK:
revalidate the affected surface, repeat applicable technical review and obtain
a new final OK. A rejected batch returns to Thor and Heimdall. If Nemesis needs
production changes, return those to Thor and Heimdall; the same Nemesis stage
continues only after the corrected material is review-ready. After compatible
correction and re-review, resume the pending stage or revalidate affected work;
do not automatically start another Nemesis stage or treat an unresolved RED as
GREEN.

## Batch execution and review

Odin maintains an Engram ledger per batch: pending, assigned, closed; consult
it before deltas and reconcile it at closure and resumption. If access or
permission is missing, report that limitation and do not invent persisted state.
The ledger does not grant access or replace the actual approval.

Thor records the original RED command, output, status and expected behavioral
failure, then GREEN and relevant checks for each batch. A controlled mutant is
used only where applicable, authorized and safely restorable. Run the applicable
full suite once at closure, not once per batch; document baseline and regressions.
Heimdall reads the actual diff and its boundaries, consumes evidence and does not
credit mocks that hide the behavior under review. Every production delta returns
to Thor and Heimdall. If review finds scope, architecture or permission expansion,
stop that part for renewed approval.

Up to two Thor writers may work concurrently only on non-overlapping scopes in
distinct canonical worktrees, with verified capacity, effective permissions and
explicit authorization for the worktrees, their base, destination and effects.
The canonical paths, base, destination and effects must also be verifiable.
Use isolated, immutable, identifiable snapshots for each batch and its review.
Heimdall reviews each batch; where concurrent work is integrated, review the
integrated result before the single Nemesis stage. If any condition is missing,
use the safe serial path. Thor batch N+1 and Heimdall batch N may also overlap
only on isolated, immutable, identifiable snapshots (for example, an authorized
archive when viable) and only with actual capacity and permissions.
A checkpoint links session, snapshot identity and state. After a rate limit,
resume the same session only when that identity is verifiable; do not invent a
replacement. Prioritize review and evidence over speculative parallelism.

Thor reuses the assigned worktree; creating or switching to another requires
explicit approval of the operation, canonical paths and effects, plus effective
permission. Before work, establish canonical root, branch, HEAD, access to Git
metadata including shared metadata, external dependencies, validation side
effects and non-interference with the main checkout. Missing necessary authority
or evidence blocks the affected operation. This policy grants no general access,
and prompt instructions do not prove runtime enforcement.

After all batches, run one Nemesis stage, restricted to tests and fixtures, or
record an objective N/A for non-executable artifacts. Then perform applicable
adversarial review and real E2E, followed by authorized design auditors when
applicable. Consolidate deltas, revalidate affected surfaces and send the final
diff and evidence to Heimdall. Saga prepares a 5–10 line text draft with decisions
and limits; it is not a remote PR. Obtain final OK only after that draft and final
review. Athena is optional future teaching, never an approval gate.

For a diff exceeding 400 added plus removed lines or 10 files, partition review
by coherent area and include an integration pass. Critical work requires two
independent judges with distinct models when both are verifiable; each blocking
candidate also requires independent refutation. Missing independence, model
identity, a necessary skill or refuter blocks the affected conclusion; do not
invent substitutions or automatic fallback. `/verify` and design methods
(including impeccable/Emil when applicable) are used only when actually available
and authorized. Do not manually activate manual-only skills or simulate hooks.

## Evidence, runtime and privacy boundaries

For applicable UI work, capture each flow at measured 1440, 1024 and 390 viewport
widths. Each capture includes route, steps, expected result, HEAD and a distinct
snapshot/diff identity. The operator captures; Heimdall itself opens each exact
final-snapshot image in the same final technical review, compares it with the
expected result and supplies its own explicit visual verdict per capture,
separate from E2E. Another reviewer's verdict is not a substitute. Missing a
width, image, identity, evidence, access or permission blocks the affected gate
or is NOTRUN as appropriate, never a pass; matching HEAD alone does not identify
a dirty diff. After compatible corrections, revalidate the affected surface and
obtain and inspect new affected captures. A synthetic case is not real E2E. No
applicable UI is justified N/A.

README's future evidence table is a schema for admissible material only, not
permission to create a directory, PRD, screenshots, or publish any artifact.
Do not include sensitive, work or private information in the repository,
examples, logs, evidence, changelog or handoff; use invented cases, not copies
of private incidents. Verify Git provenance only with effective authority and
without publishing private context, internal identifiers or recipes. No push,
remote PR, tag or release follows automatically. A release requires its own
authorized, privacy-reviewed plan; never assume a tag or version exists.

For a future release, first obtain separate authorization and verify the intended
repository, Git metadata access, provenance and privacy of the tree and applicable
history without disclosing private contents. Inspect existing versions and tags
only with permission; propose the next version and release notes for human review,
without assuming either exists. After explicit approval, the authorized human
handles push, PR, tag and release using verified repository rules. If any required
evidence or permission is missing, block that operation rather than probing it.

Report for each runtime separately: capabilities declared by profiles, effective
permissions actually established, and execution observed. Document checks
prove neither runtime behavior nor parity. Do not infer Claude behavior from
OpenCode or vice versa, bypass denied capabilities, install tools, or broaden
permissions. OpenCode Desktop is the first target for future verification;
Claude Code CLI and the Code tab in Claude Desktop require separate future
checks. This is a target design, not a claim that these capabilities are present.
Report PASS, FAIL, BLOCKED or NOTRUN per check and runtime with
real evidence; N/A requires a reason. The selected repository's accessible
instructions and authorized validation scope remain binding.
