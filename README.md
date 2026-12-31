![Pantheon banner depicting a gathering of mythological figures](assets/images/gods-banner.png)

# Pantheon

The word *pantheon* comes from the Latin *Panthĕon*, which in turn comes from the Greek *Pántheion*, meaning “of all the gods.”

Pantheon brings a team of specialized AI agents to Claude Code and OpenCode. Explore, build, review, and learn with a workflow designed around explicit human approval.

This repository contains agent profiles, two shared skills, and a pull request template. The installer copies selected files; it does not install either runtime, configure models, credentials or MCP servers, or verify that a runtime discovers or follows the profiles.

**Explore:** [Quick start](#quick-start) · [Agents](#agents) · [Workflow](#workflow) · [Skills and template](#skills-and-template) · [Validation](#validation)

## Quick start

Clone the public repository and preview the default agent installation without writing files:

```bash
git clone https://github.com/Maty910/pantheon.git
cd pantheon
./install.sh --runtime opencode
```

After reviewing the preview, explicitly apply all components for OpenCode:

```bash
./install.sh --runtime opencode --components all --apply
```

Existing files with different contents cause a conflict. To keep their previous bytes while replacing them, review the plan and add `--backup` to an apply command. See the installation details below for both runtimes, destinations, and safety limits.

<details>
<summary>Installation details</summary>

1. Use Linux with Bash, Git, and standard shell utilities (`cmp`, `cp`, `mkdir`, `mktemp`, `mv`, `chmod`). Python 3 is needed to run the tests. Install Claude Code and/or OpenCode separately.
2. Clone the repository as shown above and choose a trusted Git revision in a checkout rooted at the installer. Apply requires a valid HEAD, a clean tracked tree, and the installer and selected sources tracked and byte-identical to HEAD. Untracked extras are not copied. Tracked `assume-unchanged` or `skip-worktree` entries block apply. Gitless or archive installs are not supported.
3. Select `--runtime claude`, `--runtime opencode`, or `--runtime both`. The runtime is required even for the runtime-independent template. Preview is the default; `--dry-run` makes it explicit. Preview reports the source revision and tracked-tree state when known.
4. Select components with `--components agents,skills,template`, any distinct comma-separated subset, or `--components all`. The default is `agents`. For example:

   ```bash
   ./install.sh --runtime claude --components skills,template --dry-run
   ./install.sh --runtime both --components all --dry-run
   ```

5. After inspecting the plan, use `--apply` to write files. It cannot be combined with `--dry-run`. Add `--backup` only with `--apply` to replace differing files after saving their previous bytes. Identical files are left unchanged and do not produce backups.

   ```bash
   ./install.sh --runtime both --components all --apply --backup
   ```

Agents and skills go to `~/.claude/{agents,skills}` and/or `~/.config/opencode/{agents,skills}`. The template is copied once to `~/.local/share/pantheon/templates/pull-request.md` for **manual use**; this is not a GitHub auto-discovery location. Copies do not establish effective runtime discovery or access. OpenCode can also discover Claude skill paths; see the [OpenCode](https://opencode.ai/docs/skills) and [Claude Code](https://code.claude.com/docs/en/skills) documentation.

When OpenCode agent or skill destinations are selected, a nonempty `XDG_CONFIG_HOME` different from `$HOME/.config` is rejected. Backups use `~/.local/state/pantheon/backups` regardless of `XDG_STATE_HOME`. Apply reports the full source commit for that operation, but creates no persistent installation manifest.

Preflight checks all selected sources and destinations before writes, rejects unsafe symlinks and blocks differing files unless backup is requested. It is not atomic: an I/O error may leave a partial installation, and concurrent changes between checks and writes are not prevented. There is no automatic rollback or uninstall.

The public OpenCode profiles use native V2 frontmatter (`permissions`, `shell`,
`subagent`) and do not pin a model or variant, so each installation inherits the
model selected by the local runtime. Odin picks a model tier (light, standard,
high) per delegated task; map each tier to a concrete model in your local global
instructions (for example `~/.config/opencode/AGENTS.md`), never in the public
profiles. Without a mapping, subagents keep their inherited model. Odin's
profile also allows the optional Hemogram MCP (`hemogram_*`) for work context
and task claims when it is installed. They deny external-directory access by
default; these are profile rules, not proof of runtime enforcement. No private
path access is automatically enabled. Review permissions and the profiles before
use.

</details>

## Agents

These tables introduce the team; their order is not the execution order. Each agent has a profile for both runtimes.

### Primary agents

| Agent | Mythological identity | Role | Profiles |
| --- | --- | --- | --- |
| Odin | God of wisdom and poetry; All-Father (Nordic) | Read-only architecture, coordination, mentoring, diagrams, and delegation | [Claude](agents/claude/odin.md) · [OpenCode](agents/opencode/odin.md) |
| Thor | God of thunder; Odin’s son (Nordic) | Implements and validates approved scope | [Claude](agents/claude/thor.md) · [OpenCode](agents/opencode/thor.md) |
| Themis | Titaness of divine order and justice (Greek) | Defines pre-change contracts and TDD behavior | [Claude](agents/claude/themis.md) · [OpenCode](agents/opencode/themis.md) |
| Heimdall | Guardian of Bifröst (Nordic) | Performs the technical gate before final approval | [Claude](agents/claude/heimdall.md) · [OpenCode](agents/opencode/heimdall.md) |
| Nemesis | Goddess of retribution (Greek) | Adds regression tests before final review or records justified N/A | [Claude](agents/claude/nemesis.md) · [OpenCode](agents/opencode/nemesis.md) |
| Saga | Goddess associated with storytelling (Nordic) | Delivery summaries and PR descriptions | [Claude](agents/claude/saga.md) · [OpenCode](agents/opencode/saga.md) |
| Athena | Goddess of wisdom, crafts, and strategic warfare (Greek) | Learning synthesis and teachback for substantial changes | [Claude](agents/claude/athena.md) · [OpenCode](agents/opencode/athena.md) |

### Supporting agents

| Agent | Mythological identity | Role | Profiles |
| --- | --- | --- | --- |
| Iris | Goddess of the rainbow; messenger of the gods (Greek) | Product discovery, prioritization, and planning | [Claude](agents/claude/iris.md) · [OpenCode](agents/opencode/iris.md) |
| Hermes | God of travel and boundaries; messenger of the gods (Greek) | Read-only codebase mapping and flow exploration | [Claude](agents/claude/hermes.md) · [OpenCode](agents/opencode/hermes.md) |

### OpenCode capabilities

The OpenCode profiles use ordered V2 permission rules. Read-only specialists keep
`edit` and `shell` denied; Thor remains the intentional writer, and Nemesis keeps
its test-only edit scope. Odin is still read-only but has expanded access to
read-only research, Code Mode (`execute`), the integrated browser, web search,
skills, structured `question` prompts, and any configured `subagent` (including
built-in and future agents). Native automation listing is allowed, mutating
automation actions ask for approval, and automation deletion is denied.

Odin uses Mermaid diagrams to explain concepts and project behavior and asks
scope questions in batches of at most five with concrete options and a
recommendation when the `question` tool is available. Browser and automation
guardrails remain profile rules; check effective permissions in the runtime.

## Workflow

The normative [workflow](WORKFLOW.md) describes the intended authorities, state
transitions, evidence and limitations.

### Session architecture

Odin is the primary conversational agent. Each logical project session has one
conversation; a project may have multiple independent sessions, not a global
hub. This map shows conditional coordination relationships, **not execution
order**. The read-only Orchestration session is an internal technical role, not
a god or an installed-by-default profile.

Two paths remain to be verified: an authorized child session with effective
nested delegation, or a separate session linked through session or dispatcher
mechanisms actually exposed and authorized. Odin may dispatch directly only
when permitted, but direct dispatch alone does not establish a pilot PASS. PASS
requires separate coordination and one aggregated notification (delivery or
decision), without individual worker notifications or results interrupting the
primary session; all other applicable criteria still apply. Keep project, session
and snapshot evidence isolated; neither authority nor human OKs transfer.

```mermaid
flowchart LR
  M[User] <--> O[Odin: primary project conversation]
  O <-->|when available and authorized| S[Orchestration session: internal read-only role]
  subgraph Agents[Specialized agents]
    direction TB
    D[Iris and Hermes: discovery]
    T[Themis: contract]
    X[Thor: execution]
    H[Heimdall: review]
    N[Nemesis: regression]
    G[Saga: draft]
    A[Athena: optional teaching]
  end
  S -->|dispatch only if verified and authorized| D & T & X & H & N & G & A
```

### Delivery workflow

Odin selects the route using scope, reversibility and impact. A direct,
unambiguous request can authorize a simple local change and its local checks.
An ambiguous checkout, conflicting edits, new permissions, sensitive changes
or external effects exclude the simple route. Parallel Thor batches require
the isolation, authorization and review conditions in the normative workflow.

```mermaid
flowchart TD
  O{Odin: scope and risk}
  O -->|Read-only| R[Answer from evidence; delegate missing evidence only]
  O -->|Simple authorized change| X[Thor: verify checkout, edit and validate]
  X --> Q{Independent review requested?}
  Q -->|No| D[Odin: result, diff and evidence]
  Q -->|Yes| H[Heimdall: review]
  H --> D
  O -->|Material impact or uncertainty| T[Themis contract and contextual OK when needed]
  T --> Y[Thor: verify checkout, implement and validate]
  Y --> G[Applicable independent review, regression and final validation]
  G --> S[Saga draft and final OK when required]
  S --> D
```

Corrections within scope reuse the original authorization. Corrections from
Nemesis resume that same stage after applicable re-review. A later snapshot
change invalidates any final approval for the previous snapshot.

The user pushes and opens the PR manually only when separately authorized. The
[retro](skills/retro/SKILL.md) skill is opt-in after delivery for a requested
retrospective or verified escape. Documented roles do not guarantee runtime
discovery, permissions, enforcement, or parity. OpenCode Desktop is the first
target for future verification; Claude Code CLI and the Code tab in Claude
Desktop require separate future checks.

The current installer does not copy `WORKFLOW.md`. Installed profiles therefore
may not have the normative document available in a target project; missing
required instructions block the affected gate. Distributing or installing it is
separate work and is not authorized by this description.

### Future UI evidence schema

When UI evidence is applicable and separately authorized, admissible material
may be organized under `docs/prd/evidencia/`; this table grants no access or
permission to create files. Each flow needs all three measured widths and an
explicit authorized reviewer verdict per capture, separate from E2E.

| Flow | Route and steps | Expected | Viewport | HEAD | Snapshot/diff identity | Capture | Visual verdict and reviewer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Invented example | `/sample`, open panel | Panel visible | 1440, 1024, 390 each | Actual HEAD | Actual snapshot | Authorized only | Explicit for each image |

## Skills and template

| Resource | Purpose |
| --- | --- |
| [review](skills/review/SKILL.md) | Read-only, evidence-based review with independent refutation of blocking candidates. |
| [retro](skills/retro/SKILL.md) | Evidence-based retrospective that proposes verifiable quality improvements without executing them. |

The [pull request template](templates/pull-request.md) is a manual aid for describing scope, validation, and risks. Copying it to the personal template store does not make GitHub discover it automatically.

## Validation

Run the installer fixture suite from the repository:

```bash
python3 -B -m unittest discover -s tests -p test_install.py -v
```

The [evaluation documents](evals/README.md) contain declarative protocol scenarios. Their presence does not prove runtime behavior.

See the [changelog](CHANGELOG.md) and [MIT license](LICENSE).
