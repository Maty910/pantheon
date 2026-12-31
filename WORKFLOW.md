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

## Authorities and routing

Odin is a read-only coordinator and conceptual PRD author. He develops the PRD
in conversation first; he does not write files, run Git or commitlint, rewrite
history, or persist the PRD. A separately authorized operator may save it under
`docs/prd/` only when that exact action and location are expressly authorized
and effective permissions allow it; otherwise it stays conversational text.
Before initial approval, any persistence requires separate authorization.

When discovery is needed, Odin uses OpenCode's structured `question` tool when it
is available and permitted, asking 6–10 prioritized questions in batches of at
most five; each offers 2–4 options and a recommendation. If the tool is
unavailable or cannot render, Odin falls back to concise chat questions without
bypassing permissions. A selected option is input, not automatic approval. The
conversational PRD identifies today/this week, explicit out-of-scope exclusions,
acceptance checks, risks, and evidence as route, steps and expected result for
each flow. Learning uses a Mermaid map with actual paths/lines when available
and optional concrete predictions. Odin also uses Mermaid diagrams when they
clarify concepts, architecture, flows, states, or project behavior; diagrams
stay in conversation unless persistence is separately authorized, contain no
secrets or personal data, and do not substitute for runtime evidence. Integrate
predictions into the PRD or evidence review, optionally alongside an OK request;
do not wait for an answer or `salto` before requesting the OK. Predictions,
`salto` and ambiguous signals are not explicit approvals and cannot authorize
work.

Odin is the single interlocutor and chooses the shortest applicable route:

1. **Read-only.** Answer when evidence is sufficient; use a specialist only for
   missing evidence they can obtain under effective permissions.
2. **Simple change.** The user's direct, unambiguous request authorizes a known,
   local and reversible edit and foreseeable local checks. Pass the original
   authorization, checkout, scope and checks to Thor. Thor verifies the checkout
   before writing, implements and validates, and returns evidence for Odin to
   deliver with the diff. No Themis, Heimdall, Nemesis, Saga or additional OK by
   default. If the user asks for independent review, add Heimdall without inventing
   a contract or asking for a second implementation OK.
3. **Material impact or uncertainty.** Use Themis when behavior, scope or
   tradeoffs need agreement. Get one explicit contextual OK when the resulting
   implementation and validation scope is not already authorized. Choose
   Heimdall when independent review is required, including applicable visual
   gates; Nemesis for a specific regression gap; and Saga for a formal or
   requested draft. When the delivery requires a final OK, obtain it for the
   identified snapshot after all required checks, reviews and any draft.

Exclude ambiguous destinations, conflicting user edits, new permissions,
secrets or access controls, migrations, external effects, publication and
hard-to-reverse work from the simple route. Authorization is separate from
effective tool permissions. Direct and delegated Thor invocations both verify
authorization and the applicable preconditions. Compatible batches and
corrections reuse that authorization; an unexpected failure or finding outside
scope pauses the affected operation. Never weaken checks or treat an unresolved
failure as a pass. Odin asks one focused question with a recommendation when
only the user can decide. Neither an agent's pass nor silence constitutes approval.

### Expanded read-only capabilities

Odin remains read-only with `edit` and `shell` denied. Under the OpenCode V2
profiles, Odin may use read-only research tools, Code Mode (`execute`), the
integrated browser, web search, skills, and the structured `question` tool.
Permissions allow invoking any configured `subagent` — including Pantheon
specialists, built-in `general`/`explore` when available, and future agents.
Odin launches subagents in fresh sessions and parallelizes independent read-only
work when authorized; parallel writers still require isolated worktrees,
disjoint scopes, and review.

Odin selects each subagent's model per invocation by task tier: light (bounded
search, summaries, mechanical edits), standard (mapping, implementation,
contracts, tests, routine review) or high (architecture, risky changes, hard
debugging, final review). The public profiles name no OpenCode model; the
tier-to-model mapping is local configuration, for example in the user's global
`AGENTS.md`. Without a mapping, subagents keep their configured or inherited
model. Unavailable models are reported, never switched automatically. When no
configured agent fits, Odin may create an ad hoc specialist through a
general-purpose subagent; it is read-only unless Odin assigns a concrete,
already authorized write scope, and it then verifies the checkout and returns
evidence for the required review. The optional Hemogram MCP provides work
context and task claims; claims coordinate work but do not authorize edits.

Native automation listing is allowed; create, update, pause, and resume require
an `ask` permission and contextual approval of the exact schedule, target, and
effects. Deletion is denied. Browser use and automations follow the profile's
safety boundaries; successful execution, effective permission, and explicit user
authorization remain distinct evidence. These are profile rules, not proof of
runtime enforcement.

```mermaid
flowchart TD
  A{Odin: choose route}
  A -->|Read-only| R[Answer; delegate only missing evidence]
  A -->|Simple authorized change| B[Thor: verify checkout, implement, validate]
  B --> Q{Independent review requested?}
  Q -->|No| D[Odin: result, diff and evidence]
  Q -->|Yes| H[Heimdall: applicable evidence and verdict]
  H --> D
  A -->|Material impact or uncertainty| C[Themis contract when needed, contextual OK for uncovered scope]
  C --> E[Thor: verify checkout, implement, validate]
  E --> F[Required batch or integration review, and Nemesis for additional regression coverage]
  F --> G[Applicable adversarial, E2E, visual and final technical review]
  G --> I[Saga draft and snapshot-bound final OK when required]
  I --> D
  G -->|Compatible correction| E
```

Missing required evidence or capability blocks the affected gate; unattempted
checks are NOTRUN. A changed formally approved snapshot requires affected
revalidation and re-review before a renewed final OK. Return rejected work to
Thor and any applicable re-review. If Nemesis needs a production correction,
resume the same Nemesis stage once the corrected material is review-ready.

## Batch execution and review

Odin maintains an Engram ledger per batch: pending, assigned, closed; consult
it before deltas and reconcile it at closure and resumption. If access or
permission is missing, report that limitation and do not invent persisted state.
The ledger does not grant access or replace the actual approval.

For executable behavior, Thor records the original RED command, output, status
and expected failure, then GREEN, refactor and revalidation. When a Themis
contract is not required, derive the focused test from the authorized behavior.
For non-executable artifacts use proportionate before/after checks, not artificial
tests. A controlled mutant is
used only where applicable, authorized and safely restorable. Run the applicable
full suite once at closure, not once per batch; document baseline and regressions.
Heimdall reads the actual diff and its boundaries, consumes evidence and does not
credit mocks that hide the behavior under review. A production correction
returns to Thor and any affected independent review. If review finds scope,
architecture or permission expansion, stop that part for renewed approval.

There is no fixed cap on concurrent subagents or Thor writers; Odin sizes it
to the independent workstreams. Writers may work concurrently only on non-overlapping scopes in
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

Odin establishes the intended checkout and known requirements without assigning
Git to Hermes or defaulting to a terminal handoff to the user. Unverified execution
checks go in Thor's handoff or the same approval proposal. Thor reuses the
assigned worktree; creating or switching to another requires
explicit approval of the operation, canonical paths and effects, plus effective
permission. Before writing, compare canonical root, branch, HEAD, worktree and
index state with the authorized conditions, and establish required Git and shared
metadata access, effective permissions, external dependencies and side effects.
A mismatch or missing required evidence blocks writing. This policy grants no
general access, and prompt instructions do not prove runtime enforcement.

If selected, run one Nemesis stage, restricted to tests and fixtures, after
implementation and applicable batch reviews and before final review. Do not
invent tests for non-executable artifacts. Run required adversarial review, real
E2E, authorized design review and affected revalidation before the applicable
final technical review. Saga uses that evidence for formal delivery, or the diff
and checks for a requested simple-change draft. The draft is not a remote PR.
Athena is optional future teaching, never an approval gate.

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
without publishing private context, internal identifiers or recipes. A push,
remote PR, tag or release requires explicit authorization for the operation and
verified destination and snapshot. An editing or review OK does not cover it.
A release requires its own privacy-reviewed plan; never assume a tag or version exists.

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
