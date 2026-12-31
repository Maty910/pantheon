# Changelog

## [Unreleased]

## [0.4.0] - 2026-12-31

- Let Odin choose each subagent's model per task by difficulty tier (light,
  standard, high) in both runtimes; OpenCode tier-to-model mappings stay in
  local configuration and unavailable models are never switched automatically.
- Let Odin create ad hoc specialists through general-purpose subagents,
  read-only by default and writing only within an authorized scope Odin assigns.
- Remove the fixed two-writer cap and the 1–5 agent scale; parallelism follows
  the task's independent workstreams under the existing isolation rules.
- Allow the optional Hemogram MCP in Odin's OpenCode profile.

## [0.3.0] - 2026-12-27

- Migrate the OpenCode agent profiles to native V2 `permissions` arrays using
  `shell` and `subagent`, and remove pinned `model`/`variant` fields so each
  installation inherits its local model selection.
- Expand Odin's read-only capabilities with Code Mode (`execute`), the
  integrated browser, web search, skills, structured `question` prompts, and
  invocation of any configured subagent, including built-in and future agents.
  Native automation listing is allowed, mutating automation actions ask for
  approval, deletion is denied, and `edit`/`shell` remain denied.
- Add Mermaid explanation guidance and batches of up to five structured
  questions to Odin, and port Thor's generic OpenCode V2 execution contract.
- Remove personal data and project-specific paths from the touched OpenCode
  profiles, and document the expanded capabilities and release boundary.
- Add agent contract tests for native V2 frontmatter, required permissions,
  read-only boundaries, and absence of personal data in OpenCode profiles.

## [0.2.0]

- Document a two-touchpoint workflow with batch review, evidence boundaries,
  a regression stage before final approval and a text-only delivery draft.
- Add synthetic protocol variants and distinguish declared, effective and
  observed capabilities by runtime. No release or publication is implied.

## [0.1.0] - 2026-11-13

- Prepare public OpenCode profiles with external access denied by default and
  conservative generic path denies; local access requires separate review.
- Prepare a public snapshot without asserting that a clean root, tag, or release
  has already been created or published.
- Add a preview-first copy installer for the Claude and OpenCode agent sets,
  with Git provenance checks and optional private backups.
- Add isolated installer behavior tests and usage documentation.
- Add explicit `--components` selection for agents, shared review/retro skills,
  and a runtime-independent personal PR template; the default remains agents.
  Global preflight, clean tracked HEAD provenance, preview and private backup
  safeguards apply to the selection. Custom XDG configuration is rejected only
  when OpenCode agent or skill destinations are selected. Copying skills does
  not guarantee runtime discovery or isolation; the template is for manual use,
  not GitHub project auto-discovery.

Versions are planned to follow SemVer, including pre-1.0 versions, with Git
tags in the form `vX.Y.Z`. This describes a future convention; it does not
assert that a release has been published or a tag created.
