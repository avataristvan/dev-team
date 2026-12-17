---
name: review
description: "Review step of a coder after implementing a chunk: runs git diff in the worktree, asks the Fabrica librarian, spawns the standard code reviewer (inner_reviewer), the quality reviewer (dev-team:simplify) and fabrica:anchor-lint in parallel, merges the results into the [retro] and applies or justifies each finding. Load it after implementing a chunk, before reporting back."
---

# Dev-team review

The coder loads this skill after implementing a chunk, before reporting back to the orchestrator. The coder never judges its own anchors.

**Harness.** This skill runs in Claude Code and in Antigravity. Tool names below are Claude Code's. In Antigravity: `${CLAUDE_PLUGIN_ROOT}` is not expanded and means the plugin folder, the folder two levels above this file's path in your skills list (`~/.gemini/config/plugins/dev-team`); `Agent(subagent_type="<plugin>:<name>", ...)` is `invoke_subagent` with the `TypeName` `<name>` without the plugin prefix (`the-coder`, `librarian`, `anchor-lint`), and `subagent_type="general-purpose"` is `TypeName` `self`; `model` maps opus → `pro`, sonnet → `inherit`, haiku → `flash`; `Skill(skill="<plugin>:<name>")` means: read the `SKILL.md` of `<name>` at the path your skills list gives and follow it; several `Agent` calls in one message are several `invoke_subagent` calls in one turn. A spawned agent runs in the background and reports with a message after your turn: where the text says to wait for a task notification, say in one line what waits on it and end the turn.

**inner_reviewer: `pr-review-toolkit:code-reviewer`.** This is the standard code reviewer. It stays unchanged: no foreign output format is imposed on it. If that agent type is not available, use `general-purpose` with the same prompt and the instruction "review this diff for correctness bugs and violations of the project's CLAUDE.md; list concrete findings with file and line".

**quality_reviewer: the skill `dev-team:simplify` in team mode.** The inner reviewer asks whether the code is correct; this one asks what a correctness review does not: reuse, quality, efficiency, architecture, hostile input. Each perspective finds only what it is asked about, so they run side by side, not instead of each other.

At this boundary follow the Fabrica handoff protocol (skill `fabrica:handoff-protocol`). The dev-team requires Fabrica; if `fabrica:librarian` or `fabrica:anchor-lint` is not available, do not review without them: report `blocked: Fabrica not installed` in your `[retro]`.

## Steps

1. **Diff.** Run `git diff <Base>` in your own worktree, with the Base sha from your prompt. `git diff HEAD` is empty once you have committed. Include new files, e.g. run `git add -N .` first, or use `git status` and read them.
   Ask the librarian with the changed paths, always, because spawn depth differs per caller: `Agent(subagent_type="fabrica:librarian", model="haiku")` with the area path (nearest ancestor with `docs/records/`), the changed paths, the chunk spec and the question "which decisions/learnings concern this change, and does it contradict one?".
2. **Spawn the reviewers in parallel** (one message, one `Agent` call each, `model: sonnet`):
   - the `inner_reviewer` with the usual prompt: Focus (2-3 concerns from the chunk spec), Context (file paths), Verify (exit criterion), and "run `git diff <Base> --name-only` in the worktree path to see the changes";
   - the quality reviewer, `general-purpose` with: "Load the skill `dev-team:simplify` and follow it in team mode. Diff: `git diff <Base>` in <worktree path> (include new files). Chunk spec: <main-checkout path of chunks.md>, Chunk N. Change nothing; return its Output.";
   - `fabrica:anchor-lint` with what the handoff protocol says a caller passes to it: chunk, worktree path, the diff as text, `anchors:` verbatim from the chunk's entry in chunks.md (main-checkout path from your prompt), area path, the librarian answer from step 1.
   Then wait for every task-notification. No polling, no sleep loops.
3. **Merge** the results into your `[retro]`: `reviewer_findings` (the quality reviewer's lines prefixed `quality:`), `anchor_verdicts`, `records_consulted`, `record_candidates`. Apply every finding or justify skipping it (`applied` / `skipped`); a quality finding that would take you outside the chunk's scope is skipped with that reason. The quality reviewer's `pre-existing` lines go to `next:`, never into the code. A `violated` anchor is fixed or reported as blocked, never silently skipped.

The spawn-wait rule from the coder definition holds: after spawning, do nothing but wait for the notification.
