# dev-team

A Claude Code plugin that runs large implementation tasks through a small agent team: plan in chunks, review the plan, one coder per chunk with its own review, tests enforced by a hook, and a reflect gate before the next chunk.

## The problem

Give a single agent a big task and it delivers a big bang: one long session, one large diff, no plan anyone checked, and no review until the end, when nobody wants to unpick it. Whatever it learned along the way (a wrong path, an API surprise, a test that only passes in one mode) is gone when the session ends, and the next task starts from zero.

What helps with human teams helps here too: split the work, have someone else look at the plan before building, review every piece before it is merged, and stop between pieces to adjust the plan.

## How it works: Plan → Code → Review → Reflect

```
/dev-team:dev-team <task>
  │
  ├─ Plan     dev-team:chunk-plan (fresh agent)
  │             reads the code, cuts the task into chunks at layer boundaries,
  │             each with scope, model, exit criterion and a self-contained coder prompt
  │           └─ Tech-lead review: a second the-coder reads the plan cold
  │                and names where a coder would have to guess; findings go into the plan
  │           └─ The plan is a file: docs/plans/<slug>/chunks.md, with a status per chunk
  │
  ├─ Code     one dev-team:the-coder per chunk, each in its own git worktree from a checked base
  │           └─ Review: the coder runs dev-team:review on its own diff
  │                (standard code reviewer + anchor check against recorded decisions), fixes or justifies each finding
  │           └─ Test hook: when the coder stops, the project's test command runs; red sends it back once
  │
  ├─ Reflect  the orchestrator reads each coder's [retro] block before the next spawn:
  │           blocked? learned something that changes the next chunk? findings skipped for a good reason?
  │
  ├─ Final review  after the last merge, a fresh reviewer reads the whole diff; one coder fixes the findings
  │
  └─ Close    one /fabrica:reflect, the plan is closed, one docs-only commit; starting a run
              authorizes the chunk merges and that commit, never a push
```

| Part | Kind | Role |
|---|---|---|
| `dev-team:dev-team` | skill | Orchestrator: spawns planner and coders, merges worktrees, runs the reflect gate |
| `dev-team:chunk-plan` | skill | Planner: chunk plan plus the mandatory tech-lead review |
| `dev-team:the-coder` | agent | Implements one chunk; also the tech lead for plan reviews |
| `dev-team:review` | skill | The coder's review step after each chunk |
| `hooks/coder_tests.py` | SubagentStop hook | Runs `.claude/test-command` when a coder stops |
| `hooks/preflight.py` | PreToolUse hook + check | Denies coder worktrees without `worktree.baseRef: "head"`; the orchestrator's preflight before planning |

## Why chunks

A chunk is at most about 200 lines of new code, ends at a layer or capability boundary, leaves the code compilable, and has an exit criterion someone else can check ("looks good" doesn't count). That size fits one coder session, keeps each review readable, and gives the orchestrator a point to stop and adjust before a mistake spreads into the next chunk. Chunks on disjoint files run in parallel.

In the user's own projects the team builds in capability-centric DDD from the first file on (domain, application, infrastructure, ui; one class per capability), also where it looks like more than the task needs: the next stage usually follows soon, and a reader finds every piece by its layer and capability. Foreign code gets judgment instead of a rule: its conventions are followed and nothing is restructured; a substantial extension on top of it goes beside it as capabilities behind a thin adaptor, minimal-invasive. A structure stated in the project's `CLAUDE.md` wins.

The planner runs every exit-criterion grep against the current tree before writing it down: a grep that already matches before the chunk starts is a hidden scope item or a wrong criterion.

## How the reviews catch errors

- **Plan review before any code.** A fresh agent that has not seen the planning reads the plan cold. Its prompt is deliberately open ("where would a coder have to guess?"); a checklist up front would only steer it towards the concerns the planner already had.
- **Review inside each coder.** The coder has its diff reviewed before reporting back, side by side from two angles: a standard code reviewer for correctness, and a quality reviewer (`dev-team:simplify`) for reuse, quality, efficiency, architecture and hostile input. A review finds only what its prompt asks about, so the angles add up rather than overlap. The coder lists every finding with `applied` or `skipped` plus a reason; the orchestrator audits that list at the reflect gate.
- **Final review of the whole diff.** With two or more code chunks, a fresh reviewer checks what no chunk review sees: how the chunks work together, logic two chunks built twice, and the fixes made after each review. One coder chunk works in the findings. The planner prevents most duplication up front: it names existing code each chunk must reuse, plans a behaviour-preserving refactoring as its own chunk when it makes the next one simpler, and puts a helper that parallel chunks need into an earlier chunk.
- **Tests by mechanism, not by habit.** The SubagentStop hook runs the project's test command whenever a coder stops and sends it back once if they are red. A duty that matters belongs in something that enforces it.
- **Anchor check.** Each chunk carries the recorded decisions that bound it as `anchors`; `fabrica:anchor-lint` checks the diff against each one (held / violated / not applicable). A violated anchor is fixed or reported as blocked, never silently skipped.
- **Hard stop on contradictions.** If the librarian says a chunk would reverse a recorded decision, the coder builds nothing and reports `blocked: contradicts <record path>`; the user decides. Agents that had only been *told* the reason still built and flagged it afterwards.

Some rules come from incidents. In a four-chunk parallel run, one coder ran `git stash` for a "clean baseline" while others were editing the same tree and wiped their work; since then every coder gets its own git worktree, stateful git commands are forbidden, and only the orchestrator merges. Worktrees branch from origin's default branch unless told otherwise, so a merged but unpushed chunk would be missing from the next one. The orchestrator therefore requires `"worktree": {"baseRef": "head"}` and records each chunk's base commit, and the coder checks it before building.

## An example

[`examples/chunk-plan-example.md`](examples/chunk-plan-example.md) is a real chunk plan from a build-config cleanup, pseudonymised and shortened: global rules, facts the planner verified in a scratch copy, five chunks with exit criteria, the parallel spawn order, the result, and a post-run correction. The correction shows a limit too: a config change broke the dev server while every exit criterion passed, because none of them loaded a page in dev mode.

## Install

The dev-team requires [Fabrica](https://github.com/avataristvan/fabrica) (see below); install it first, following its README. Then:

```bash
claude plugin marketplace add avataristvan/dev-team
claude plugin install dev-team@dev-team
```

**Antigravity.** The same checkout is also an Antigravity plugin (`.antigravity-plugin/plugin.json`, hooks in the root `hooks.json`): install Fabrica there first, then `agy plugin install ./dev-team` and restart `agy`. Skills and agent carry a **Harness** paragraph that maps the Claude Code tool names. Differences: a coder works in a `Workspace: "share"` worktree, which starts from the local HEAD (no `baseRef` setting), so the preflight checks for a clean main checkout instead (`preflight.py --check <repo> --harness antigravity`, and a PreToolUse hook on `invoke_subagent`); Antigravity has no SubagentStop, so the orchestrator runs the test command itself before each merge (`coder_tests.py --run <workspace>`, same approval gate); after the merge it ends the coder with `manage_subagents` kill, which removes the worktree. `agents/the-coder.md` is in Antigravity's format; `claude-agents/the-coder.md` is its generated Claude Code copy.

Recommended alongside:
- [`pr-review-toolkit`](https://github.com/anthropics/claude-plugins-official) for its `code-reviewer` agent, the default inner reviewer. Without it, the review step falls back to a general-purpose agent with a review prompt. Change the reviewer in `skills/review/SKILL.md` (the **inner_reviewer** line).

## Usage

- `/dev-team:dev-team <task>` runs the whole loop.
- `/dev-team:simplify [<git range>]` reviews and cleans up the current diff on its own, e.g. before a commit: the same checklist the quality reviewer uses inside the team.
- `/dev-team:chunk-plan <task>` only plans (Claude also loads it on its own when you ask for a plan or a breakdown into chunks). It writes `docs/plans/<slug>/chunks.md` in the area (the folder with `docs/records/`); `/dev-team:dev-team <slug>` resumes such a plan at its first chunk not yet done.
- Set `"worktree": {"baseRef": "head"}` in the project's `.claude/settings.json` or `.claude/settings.local.json`. Only these project files count, never `~/.claude/settings.json`. A plugin cannot set it for you. The orchestrator runs `hooks/preflight.py --check` before planning, and a PreToolUse hook denies every coder spawn with a worktree while the setting is missing.
- Declare your test command in `.claude/test-command` (first non-comment line, e.g. `pytest -q` or `./gradlew test`) to enable the test hook.
- The hook only runs inside trusted roots: by default the session's project; set `DEV_TEAM_TRUSTED_ROOTS` (paths separated by `:`) to widen it, e.g. to a folder with all your projects. A test command in a repo outside those roots never runs.
- The hook never runs a command just because a file declares it: a coder can write `.claude/test-command` too. The first time a command appears, and whenever it changes, the hook doesn't run it and shows you the approval call instead (`python3 <plugin>/hooks/coder_tests.py --approve <repo> <sha256>`, which stores the approval only if the command still matches the hash you were shown; without the hash it only shows the command); approvals are stored as hashes in `~/.claude/dev-team/approved-test-commands.json`.
- What an approval means: the command runs without a permission prompt, unsandboxed, on the code the coder just wrote (that is what running tests is). Approve only commands you would run on that code yourself. Declarations containing control or format characters are refused.
- Project-specific rules (build commands, platform conventions, gotchas) belong in the project's `CLAUDE.md`; the coder reads them but does not write them. New lessons come back as record candidates in its `[retro]`.

## Requires Fabrica

The team's memory across sessions comes from [Fabrica](https://github.com/avataristvan/fabrica), and the team does not run without it: the planner and every coder ask the librarian for recorded decisions at their boundaries, chunks carry decisions and anchors, the review runs the anchor check, and the `[retro]` blocks feed record candidates to the archivist via `/fabrica:reflect`. Without those steps the reviews would only check code quality, not whether a chunk breaks a decision that was already made. If Fabrica is missing, the orchestrator stops and says so instead of running a reduced team.

To plan from an interview instead of a one-line task, see [briefing-interviewer](https://github.com/avataristvan/briefing-interviewer): its implementation-ready briefing ends with "then `/dev-team:chunk-plan`".

## Status

This is the team I use day to day, packaged as a plugin. It is a working tool, not a polished product: the rules in it are the ones that survived real runs, and some open edges remain (for example, the review step needs git to see the changes).

## License

MIT, see [LICENSE](LICENSE).
