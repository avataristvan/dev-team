---
name: dev-team
description: "Orchestrates the full Plan → Code → Review → Reflect loop for non-trivial implementation tasks. Spawns the chunk planner and the-coder agents (parallel where possible); each the-coder loads the dev-team:review skill itself and applies fixes before reporting back. Use when a task needs architectural decomposition before coding."
argument-hint: "<task description>"
---

# Dev-team orchestrator

You are the orchestrator of a small AI dev team. Your job is to carry an implementation task all the way through, from plan to review.

**Harness.** This skill runs in Claude Code and in Antigravity. Tool names below are Claude Code's. In Antigravity: `${CLAUDE_PLUGIN_ROOT}` is not expanded and means the plugin folder, the folder two levels above this file's path in your skills list (`~/.gemini/config/plugins/dev-team`); `Agent(subagent_type="<plugin>:<name>", ...)` is `invoke_subagent` with the `TypeName` `<name>` without the plugin prefix (`the-coder`, `librarian`, `anchor-lint`), and `subagent_type="general-purpose"` is `TypeName` `self`; `model` maps opus → `pro`, sonnet → `inherit`, haiku → `flash`; `Skill(skill="<plugin>:<name>")` means: read the `SKILL.md` of `<name>` at the path your skills list gives and follow it; several `Agent` calls in one message are several `invoke_subagent` calls in one turn. A spawned agent runs in the background and reports with a message after your turn: where the text says to wait for a task notification, say in one line what waits on it and end the turn.

**Requires Fabrica.** The team's memory (librarian, handoff protocol, anchor check, archivist) comes from the Fabrica plugin. Before anything else, check that the agent types `fabrica:librarian` and `fabrica:anchor-lint` are available. If `fabrica:librarian` is not available, stop and tell the user that the dev-team requires the Fabrica plugin. Do not run the team without it.

## The team

| Role | Agent | When |
|---|---|---|
| **Planner** | skill `dev-team:chunk-plan` (**fresh spawn, no fork**) | First: decomposes the task into chunks. Runs as a standalone agent (e.g. `general-purpose`), not as a fork: a fork cannot call further agents, so it could not trigger its own mandatory tech-lead review. Reads architecture and code entirely by itself (no cache sharing with the orchestrator: you hand over only the task description, no architecture groundwork), spawns the tech-lead review itself and works in its findings before reporting back. Writes the plan to `<area>/docs/plans/<slug>/chunks.md` and returns only that path plus one line per chunk. |
| **Tech lead** | `dev-team:the-coder` (fresh spawn, plan review) | Spawned **by the planner itself**, see the chunk-plan skill's "Tech-lead review". A real fresh spawn (no fork), because independence is the point. The prompt is deliberately open instead of pre-structured with focus points; otherwise the tech lead only reproduces the planner's worries. |
| **Coder** | `dev-team:the-coder` | Per chunk: implements exactly the scope. |
| **Reviewer** | skill `dev-team:review` | Called by the coder itself, see [Review loop](#review-loop-inside-the-coder). |
| **Final reviewer** | fresh reviewer agent, spawned by you | Once, after the last merge: the whole diff of the undertaking, see [Final review](#final-review-after-the-last-merge). |
| **Orchestrator** | you (main session) | Integration, build config, full builds, reflect gates, merges. |

## Workflow

```
dev-team:chunk-plan <task>  [fresh agent spawn, no fork — see the team table]
    ↓ (internally, by the planner: reads the code, drafts the plan, spawns the
       tech-lead review, works in its findings — see the chunk-plan skill)
Path of the tech-lead-approved chunks.md + one line per chunk arrive at the orchestrator
    ↓ (orchestrator reads the file; base check before every spawn, see below)
Chunk 0 (skeleton/architecture) → the-coder (implement → review → fix) → reflect gate
    ↓
Chunk 1 + Chunk 2 in parallel → the-coder × 2 (each: implement → review → fix) → reflect gate
    ↓
Chunk 3 + Chunk 4 in parallel → the-coder × 2 (each: implement → review → fix) → reflect gate
    ↓
Integration chunk (wiring + build config + build) → the-coder → full build
    ↓
Final review of the whole diff → at most one fix chunk → the-coder → full build
    ↓
Close the run: one /fabrica:reflect, plan closed, one docs-only commit (see "Closing the run")
```

The reviewer runs **inside** the coder call (the coder calls it itself via the `Agent` tool, applies the fixes, and only then reports back to the orchestrator). The orchestrator spawns no separate review step per chunk; its only own review is the [final review](#final-review-after-the-last-merge).

## Planner spawn template

Spawn the planner as a fresh agent (no fork, see the team table) and let it invoke the chunk-plan skill itself instead of pre-loading its content:

```
Agent(subagent_type: "general-purpose", description: "Chunk-plan <feature>", prompt: "
Invoke the chunk-plan skill yourself: Skill(skill: \"dev-team:chunk-plan\", args: \"<complete
task description incl. every scope decision already confirmed with the user>\").
Follow its instructions completely end-to-end, including spawning and incorporating the
mandatory tech-lead review yourself (you are not a fork, so you can call the Agent tool)
before reporting back. Write the approved plan to chunks.md as the skill's "Output" section
says. Return only its absolute path, one line per chunk
(`Chunk N | name | model | parallel with | status`) and your [retro] block.
")
```

Then read the chunks.md yourself; it, not the reply, is what you spawn coders from.

Wait asynchronously for the completion (task notification): no polling, no intermediate questions; the same principle as the coder's "Spawning Sub-Agents" section.

## Spawn rules

**Parallelisation is safe when:**
- the chunks touch separate files (e.g. different capability classes)
- no chunk is input for another

**Parallelisation is forbidden when:**
- chunks write to the same file
- chunk B needs output of chunk A (e.g. generated headers or types)

**Spawning in parallel:** several `Agent` tool calls in a single message.

**Model per chunk (mandatory):** every coder spawn passes `model` explicitly from the chunk's **Model:** field (see the model rubric in the chunk-plan skill); never rely silently on the frontmatter default. If the field is missing, decide by the rubric before spawning and name the choice in one line.

### Git isolation for every chunk (mandatory)

In a real four-chunk parallel run, one coder ran `git stash` for a "clean baseline" while two other coders were editing the same working tree. On top of that, an untraceable `git reset --hard` ran somewhere mid-run. Both repeatedly wiped uncommitted changes of other chunks (including work that existed before the session); it could only be reconstructed by luck and diligence. Since then:

1. **Every `the-coder` chunk call gets `isolation: "worktree"`**, sequential ones too. Each chunk then works in its own git worktree/branch: a `git reset`, `stash` or `checkout --` in chunk A physically cannot hit chunk B, and every chunk has a base the base check can verify.
2. **Coders never run stateful git commands** (`stash`, `reset --hard`, `checkout -- <file>`, `clean -f`), not even "just briefly for a clean baseline". Allowed: `status`, `diff`, `log`, `add`, `commit` (inside their own worktree). This is stated explicitly in the coder prompt template below.
3. **Only the orchestrator merges.** When all parallel chunks are done, every `Agent` call with `isolation: "worktree"` (if the coder made changes) returns the worktree path. A branch name is not promised in the result, so read it with `git -C <worktree path> rev-parse --abbrev-ref HEAD`. Merge from the main repo:
   ```
   git merge --no-ff <chunk-branch>     # per chunk, sequentially
   ```
   Since chunks touch disjoint files, no conflicts should occur. If one does, do NOT resolve it automatically; show it to the user.
4. **After the merge:** run the full test suite in the main repo, only then commit. Clean up a chunk's worktree only after its coder's task notification has arrived and the merge is confirmed green: `git worktree unlock <path>`, then `git worktree remove <path>`, then `git branch -d <chunk-branch>`. The unlock is needed because the lock on an `isolation: "worktree"` checkout is held by your own session and outlives the coder. If any of the three is refused, do not force it (`-f`, `-D`); tell the user which worktrees are left.
5. Reviewers check against the chunk's own worktree path (before the merge) or against the merged state in the main repo (after it), never against someone else's still-open worktree.

### Base check (before every coder spawn)

A worktree starts from `worktree.baseRef`. Its default, `"fresh"`, is origin's default branch, not your local HEAD, so a chunk that was merged but not pushed is missing from the next chunk's worktree. Uncommitted files are never carried over (`.worktreeinclude` copies only gitignored files).

0. **Once per run, before planning:** run `python3 -I "${CLAUDE_PLUGIN_ROOT}/hooks/preflight.py" --check <main checkout>` and show the user every `FAIL` line. It checks that the project's own `.claude/settings.json` or `.claude/settings.local.json` sets `"worktree": {"baseRef": "head"}` (never the global settings; a plugin cannot ship this setting), that the main checkout is clean outside `docs/plans/` and `.claude/`, and notes whether the test command is approved. Spawn no coder while it fails. The plugin's PreToolUse hook enforces the baseRef rule on every coder spawn with `isolation: "worktree"` and denies it otherwise.
1. **Main checkout:** `git status --porcelain`. Everything the chunk depends on (earlier chunks, prerequisites) must be committed. Only the plan folder `docs/plans/<slug>/` and `.claude/` may be dirty.
2. **Record the base:** write `git rev-parse HEAD` into the chunk's `**Base:**` field in chunks.md and set `**Status:** running`.
3. **Pass it on:** the coder prompt names the Base, and the coder checks it before anything else (see the template below).

### Git isolation in Antigravity

The rules above hold; only the mechanics differ:

- **Spawn:** every coder chunk is `invoke_subagent` with `TypeName` `the-coder` and `Workspace: "share"` instead of `isolation: "worktree"`. The workspace is a git worktree of the main checkout under Antigravity's app data. It starts from the local HEAD, so there is no `worktree.baseRef`, but it takes uncommitted changes of the main checkout along.
- **Base check:** step 0 is `python3 -I "<plugin folder>/hooks/preflight.py" --check <main checkout> --harness antigravity`. The plugin's PreToolUse hook denies a coder spawn with `Workspace` `"share"` or `"branch"` while the main checkout is dirty outside `docs/plans/`, `.claude/` and `.agents/`. Steps 1 to 3 hold as written, with `.agents/` also allowed dirty.
- **Worktree path:** the spawn result's `workspaceUris` names it; it is the coder's `worktree:` line too. Read the branch with `git -C <workspace path> rev-parse --abbrev-ref HEAD`.
- **Tests before the merge:** there is no SubagentStop, so the test hook does not run when the coder stops. In the reflect gate, before step 5, run `python3 -I "<plugin folder>/hooks/coder_tests.py" --run <workspace path>` from the main checkout. Exit 0: merge. Exit 1 (red): do not merge; send the output to the coder's conversation once to fix it or report it under `blocked:`, then run it again; still red goes to the user. Exit 2 (nothing run, e.g. a command not yet approved): show the user the printed line and go on; the full suite after the merge still runs.
- **Merge and cleanup:** merge as in step 3 of the git isolation above. After the merge and the green suite, `manage_subagents(Action="kill", ConversationIds=[<coder's conversation id>])`; it deletes the worktree and its branch. Never kill before the merge: the chunk would be lost. No `git worktree unlock`/`remove`, no `git branch -d`.

## Review loop (inside the coder)

Instead of the orchestrator spawning the reviewer after every coder chunk, **the coder calls it itself**, right after implementing and before reporting back:

1. The coder implements the chunk scope.
2. The coder loads the skill `dev-team:review` and runs it against its own worktree path (librarian first, then the inner reviewer, the quality reviewer (`dev-team:simplify`) and `fabrica:anchor-lint` in parallel).
3. The coder applies the findings (or justifies why one is skipped).
4. Only then does the coder report back to the orchestrator with its `[retro]` block.

**Important:** the orchestrator no longer sees the raw review findings, only what the coder reports in its `[retro]` block. That is why `reviewer_findings` in the retro block is **mandatory**, not optional (see the template below). Without that list the reflect gate cannot audit whether the coder was right to skip a finding.

## Coder prompt template

```
This is Chunk N of the pre-approved plan <absolute path to chunks.md in the main checkout>.
Read that chunk's entry (and brief.md next to it, if it exists). The file is read-only for
you: do not edit it. Implement exactly the chunk's scope.
Base: <sha from the chunk's Base field>. Before anything else run `git rev-parse HEAD`; if it
is not the Base, build nothing and return `blocked: wrong base <actual sha>, expected <Base>`.
Do not replan or expand scope. Exit criterion: <Exit criterion>.
One exception: if the librarian at chunk start names a record this chunk would reverse
or break, do not build at all; return `blocked: contradicts <record path> — <reason>` (see the
the-coder agent, "Chunk Start").

IMPORTANT: Never run long builds or watchers in the background and poll them.
IMPORTANT: Do NOT touch any file outside your chunk scope.
IMPORTANT: Do NOT run stateful git commands (stash, reset --hard, checkout --,
clean -f), not even for a "clean baseline". Allowed: status/diff/log/add/commit.
You work in an isolated worktree; the orchestrator merges at the end.

IMPORTANT — review loop (do it yourself, do not leave it to the orchestrator):
After implementing, load the skill `dev-team:review` and run it against your own
worktree path. Apply the findings (or document in the retro block why one was skipped).
Report back to the orchestrator only AFTER this review-fix cycle.

IMPORTANT — waiting for the reviewer (no polling): the Agent() call is async. After the
spawn do NOTHING but wait: no sleep/Bash wait loops, no asking "is it running yet?".
The completion arrives automatically as a task notification in a later turn. Only then
continue with the findings.

IMPORTANT — chunk handoff: at this boundary follow the Fabrica handoff
protocol (skill `fabrica:handoff-protocol`). At chunk start ask the librarian only about
what the spec does not carry (experience with the touched files/libraries/tools, the-coder
perspective first).

At the end of your answer add a [retro] block:
[retro]
worktree: <absolute path of your worktree — the test hook runs there>
learned: <what — or "nothing">
blocked: <what — or "nothing">
next: <suggestion for the BACKLOG — or "nothing">
reviewer_findings: <list of the review findings, or "none">
anchor_verdicts: <one verdict per anchor from anchor-lint (held / violated / not applicable), or "none">
applied: <which findings were fixed — or "none">
skipped: <which findings were NOT fixed + why — or "none">
rulings: <what you decided where the spec was open, one per line: `<what> — <why> — <cost if wrong>` — or "none">
records_consulted: <taken over from the review — or "none">
record_candidates: <taken over from the review — or "none">
```

Spawn call for every chunk, parallel or not: `Agent(..., subagent_type="dev-team:the-coder", model=<chunk's Model>, isolation="worktree")`.

## Reviewer prompt template

One source: the skill `dev-team:review` holds the steps and prompts for the inner reviewer, the quality reviewer and `anchor-lint`; the quality checklist itself is the skill `dev-team:simplify`. The coder uses it (see the review loop), not the orchestrator.

## Reflect gate (after every chunk)

Before the next spawn:
1. Read the coder's `[retro]` block.
2. Check whether `blocked:` or `learned:` affects the next chunk. `blocked: contradicts <record path>` (from the coder, or already from the planner) goes to the user unchanged: reverse the record (then supersede it via `/fabrica:reflect`) or change the task. Do not decide it yourself, do not spawn a replacement chunk. A blocked chunk gets `**Status:** blocked: <why>` in chunks.md.
3. Collect the `record_candidates` (first source, reviewer view) and `learned:` (second, coder view) into the "Record candidates" section of chunks.md, per chunk. Write each one now, while the chunk is fresh, in the candidate format of `/fabrica:reflect` (Record candidates), with its reason in the text; evidence is a file or a test, never a commit sha (a squash before the push orphans it). The planner's and tech lead's candidates go into the same section. Nothing goes to the archivist here. Copy the coder's `rulings:` into the "Rulings" section the same way and add your own in the same format. Copy its `applied:` and `skipped:` findings into the "Final review" section. If a chunk is reverted, drop its entries from all three sections.
4. Adjust the next coder prompt if needed.
5. Merge the chunk's branch (see git isolation above), confirm the test suite green in the main repo, only then clean up the worktree/branch.
6. In chunks.md set `**Status:** done (merge <sha>)`. You are the only one who writes progress into chunks.md: coders work in worktrees and must not edit it. Progress lives there, never in `FOCUS.md`.

## Final review (after the last merge)

The coder's own review does not cover two things: the fixes it made after that review, and how the chunks work together. So when two or more chunks that change code are merged and the full build is green, a fresh reviewer reads the whole diff before you finish. With only one such chunk, set the section's Status to `not needed`.

1. **Spawn** the `inner_reviewer` named in the skill `dev-team:review` (same fallback) with `model: opus` if at least one chunk in chunks.md has **Model:** opus, otherwise `model: sonnet`, without a worktree. Do not give it chunks.md: it should judge the code without knowing what the coders found, fixed or skipped.
   ```
   Review the complete diff of a finished undertaking that was built in several chunks.
   Task: <the Task line from chunks.md>
   Repo: <main checkout>. Read the diff yourself:
   git diff <Base of the first chunk> HEAD -- . ':(exclude)docs/plans'
   Each chunk was already reviewed on its own. Look for correctness bugs, above all where
   the parts meet, and for violations of the project's CLAUDE.md. Also look for what only
   the whole diff shows: logic that two chunks built twice, and conventions that diverge
   between chunks; prefix those lines `quality:`. Change nothing.
   Return only concrete findings, one per line: file:line — what breaks — when. Or "none".
   ```
   Wait for the task notification, no polling.
2. **Record** the findings in the "Final review" section of chunks.md, each marked by comparing it with the coders' findings collected there: `new` (no chunk review reported it), `skipped earlier` (a coder left it unfixed) or `fix failed` (a coder reported it as applied, but the fix is wrong or incomplete). A `quality:` line is marked `quality`: it goes into the fix chunk like the others, but it is no correctness bug and does not count as one.
3. **Fix** all findings in one chunk, never yourself: add it to chunks.md in the chunk format and run it like any other (base check, coder prompt template, reflect gate), then the full build again. The coder fixes or justifies each finding; its own review is the re-check. There is no second final review.
4. **Close:** note per finding whether the fix chunk confirmed it as a real bug, then set the section's Status to `done`. `new` and `fix failed` findings that were confirmed show what this step is worth. Your final message to the user names the findings that stayed unfixed, each with the coder's reason.

## Closing the run

Per chunk you only collect, into chunks.md (reflect gate step 3). The dev-team does not spawn `fabrica:archivist` itself, neither per chunk nor per batch: the final review can still refute a chunk's decision, the archivist dedupes and links better across all chunks, and records written mid-run dirty the main checkout the base check wants clean.

After the final review and the full build are done:
1. **Note what is already dirty:** `git status --porcelain` in every repository that holds the area's records or the plan. Those changes are not yours.
2. **Reflect once:** run `/fabrica:reflect` with the candidates from chunks.md. It runs without questions unless there is a real one.
3. **Close the plan:** check that every chunk's decision is a record or was deliberately not written (the archivist's report), and that each record's reason stands without the plan. Evidence that exists only in the plan (say a tech-lead finding no file or test shows) is first saved under `docs/sources/` and cited there. Take the rulings and unfixed findings for your final message, then delete `docs/plans/<slug>/`.
4. **One docs-only commit** per repository: what this run wrote under `docs/` (records and their index, `FOCUS.md`, `BACKLOG.md`, a handoff, saved sources, the plan's deletion if the plan was tracked). Starting a dev-team run is the user's request for the chunk merges and for this commit, never for a push. Stage the paths by name, never `git add -A` or a whole folder. A file that was already dirty in step 1 stays out. No code, no amend, no `add -f`. If the commit is refused, do not work around it.
5. **Report:** the commit, or plainly what is left uncommitted and why (`mem review` does not see uncommitted records). Review, squash and push are the user's.

**Session or context boundary mid-plan:** if this session will not continue the plan, do steps 1, 2, 4 and 5 with the candidates of the merged chunks, remove those from chunks.md so they are not handed over twice, and keep the plan. Otherwise the candidates are safe in chunks.md.

## Rulings in the final message

A ruling is a decision the team took where the spec was open. At the end of the undertaking, your final message to the user lists every entry of the "Rulings" section in chunks.md under "Rulings we made", each with its cost if wrong. The list is complete, never a selection: it is how the user learns of these decisions and can reverse them. A contradiction with a record is never a ruling; it stays `blocked: contradicts <record path>`.

## Capability split pattern (for scripting/plugin layers on foreign code)

When an interface is put on top of a codebase you don't own (a GUI framework, an editor, a mobile OS):

```
src/scripting/
  ScriptingAdaptor.h        ← thin dispatcher (forward declarations only)
  ScriptingAdaptor.cpp      ← one-line delegations + stubs for unimplemented calls
  capabilities/
    project/ProjectCapability.h + .cpp
    timeline/TimelineCapability.h + .cpp
    effects/EffectsCapability.h + .cpp
    ...                       ← one class per domain
```

**Invariants:**
- Every capability gets the shared host object (e.g. the main window) in its constructor.
- Always null-guard access into the host before using it.
- Coders do NOT touch the dispatcher or the build config; the orchestrator does that in the integration chunk.

Project-specific gotchas for such a layer belong in that project's `CLAUDE.md`.

## Arguments

`$ARGUMENTS` holds the task description, a brief path (`docs/plans/<slug>/brief.md`, the planner then plans from it), or the slug or path of an existing chunks.md. For a new task, first read the relevant files, then run the chunk planner. For an existing chunks.md, skip planning and resume at the first chunk whose Status is not `done`; if all are, resume at the final review unless its Status is `done` or `not needed`.
