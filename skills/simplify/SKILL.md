---
name: simplify
description: "Quality review of a diff from five perspectives a correctness review does not take: reuse, code quality, efficiency, architecture, hostile input. Standalone it fixes what it finds (use it before committing code that lives on, or when asked to simplify or clean up changed code); inside the dev-team review it only reports, and the coder applies."
argument-hint: "[<git range>]"
---

# Simplify

A review finds only what its prompts ask about. This one asks five questions of a diff: is something rebuilt that already exists, is it written in a way that will hurt later, does it do needless work, does it break the project's structure, and what does hostile input do to it.

**Harness.** This skill runs in Claude Code and in Antigravity. Tool names below are Claude Code's. In Antigravity: `Agent(subagent_type="general-purpose", ...)` is `invoke_subagent` with the `TypeName` `self`; several `Agent` calls in one message are several `invoke_subagent` calls in one turn; a spawned agent reports with a message after your turn: say in one line what waits on it and end the turn.

## Two modes

- **Standalone** (`/dev-team:simplify [<git range>]`, e.g. right before a commit): review `git diff HEAD` (staged and unstaged, plus new files), or the range given, then fix the findings yourself and summarise.
- **Team** (spawned by the skill `dev-team:review` as its quality reviewer): change nothing. Return the findings and the `pre-existing` list (see Output); the coder applies them.

Skip the whole review for code that runs once and is not kept, such as a one-time migration: the effort has no later payoff. Say so in one line.

## Rules for every finding

- **Only the change.** Judge the changed lines and what they directly call. A problem in untouched code around them is `pre-existing`: name it, never fix it. A chunk changes only its scope, and a commit only what it is about.
- **The project's rules are the yardstick.** The project's `CLAUDE.md` comes first, then the coder's rules (agent `dev-team:the-coder`: sections Capability-Centric Domain Driven Design, Code Change Discipline, Clean Code Rules). Where an item below disagrees with them, they win. In particular: three similar lines are no duplication; report a missing abstraction only at the fourth occurrence, or when it has a clear name that says what it is for.
- **Defensible only.** Report what you would defend in a review: a concrete cost now or a named risk. No taste, no hypothetical futures.

## Size

Small diff (roughly under 40 changed lines, or one or two files): go through all perspectives yourself. Larger diff, standalone: spawn one `general-purpose` agent per perspective in parallel (one message), each with the full diff, this file's path and its perspective; wait for all, then merge. In team mode you already are the spawned agent: go through all perspectives yourself and spawn nothing.

## Perspectives

### 1. Reuse

- Search for existing functions, helpers and utilities that the new code rebuilds: adjacent files, shared or core modules, the standard library, dependencies the project already has. Name the existing one to use.
- Inline logic an existing helper already covers: path handling, string parsing, environment lookups, type guards, retries.

### 2. Quality

- Redundant state: stored what can be derived, a cache nobody needs, an observer or effect where a direct call does.
- Parameter sprawl: one more parameter where the function should be generalised or split.
- Copy-paste with a small variation (threshold above).
- Leaky abstraction: internals exposed, an existing boundary bypassed.
- Raw strings or numbers where the codebase already has a constant, enum or type for them.
- Comments that say what the code does, narrate the change or name the task; keep only a non-obvious why.
- Nesting that adds nothing, e.g. UI wrapper elements whose children already carry the layout.

### 3. Efficiency

- Repeated work: the same file read twice, the same call, N+1 lookups.
- Independent slow operations run one after another.
- New blocking work on a hot path: startup, per request, per frame, per event.
- Updates that fire although nothing changed (in loops, timers, handlers): a missing change guard, or a wrapper that ignores its callers' "no change".
- Check-then-act: an existence check before an operation that could simply be tried and its error handled.
- Unbounded growth, missing cleanup, listeners never removed.
- Loading everything to use one item.

### 4. Architecture

In the user's own projects the structure is capability-centric DDD as the coder's DDD section describes it, mandatory; in foreign code it is the code's own conventions. A structure the project's `CLAUDE.md` states wins, and so do its platform rules. Check the change against it:

- Dependency direction: no inner layer imports an outer one.
- Purity of the inner layer: no framework, platform or I/O types where the project forbids them (which ones, the project's `CLAUDE.md` says).
- Concrete infrastructure created inside UI code instead of injected or built in the composition root.
- Orchestration of several domain objects in UI or infrastructure code instead of a use case.
- One feature's inner layers importing another feature's; shared code belongs where the project keeps it.
- An interface or an implementation in the wrong layer.

- Own project: new functionality written into an existing file or a catch-all module instead of its own capability.
- Foreign code: a touch out of proportion, i.e. its conventions broken, code restructured, or core files changed beyond what the fix or the adaptor's hook needs.

### 5. Hostile input

Where the change carries data from outside (user, files, network, environment, model output) into paths, globs, shell commands, SQL, regular expressions, templates or deserialisers: what does a crafted value do? Missing quoting, path traversal, injection, unbounded size. Validate at the boundary, not deep inside.

## Output

- **Team:** one finding per line, `file:line — <perspective> — what is wrong — what it costs`, or `none`; then `pre-existing:` with the same format, or `none`. Nothing else.
- **Standalone:** after fixing, a short summary: fixed (perspective, file), skipped (why), pre-existing (not touched). Run the project's tests if you changed behaviour-carrying code.
