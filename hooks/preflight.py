#!/usr/bin/env python3
"""Deterministic preconditions of a dev-team run, as a PreToolUse hook and as a check for the orchestrator.

A precondition that matters belongs in a mechanism, not in an instruction the orchestrator may skip.

- Hook (stdin, PreToolUse on the `Agent` tool): a `the-coder` spawn with `isolation: "worktree"`
  is denied unless the project sets `worktree.baseRef` to `"head"`. Without it a worktree starts
  from origin's default branch, so merged but unpushed chunks are missing. A plan review (no
  worktree) and every other agent pass untouched.
- Antigravity hook (stdin carries `toolCall`, PreToolUse on `invoke_subagent`): a `the-coder` spawn
  with `Workspace` `"share"` or `"branch"` is denied unless the main checkout is a git checkout and
  clean outside `docs/plans/`, `.claude/` and `.agents/`. There is no baseRef there: the workspace
  starts from the local checkout and takes its uncommitted changes along, so a dirty checkout is
  what would leak into a chunk. Output is `{"decision": "deny", "reason": ...}`, nothing else.
- Check (`preflight.py --check [<project>] [--harness antigravity]`): the orchestrator runs it before
  planning. It prints one line per precondition and exits 1 if one blocks: the baseRef setting (Claude
  Code only), a clean main checkout (only `docs/plans/` and `.claude/` may be dirty, in Antigravity also
  `.agents/`), and, as a note, whether `.claude/test-command` is declared and approved.
- Settings are read only from the project: `.claude/settings.json` and `.claude/settings.local.json`
  (the local file wins), never from `~/.claude/settings.json`. A project's preconditions live in
  the project.
- Project: `CLAUDE_PROJECT_DIR`, else the event's `cwd` (hook) or the current directory (check). In
  Antigravity the event's first `workspacePaths` entry, else its `cwd` (the hook process itself runs
  in the plugin folder).

Stdlib only; the hook exits 0 with nothing on stderr whatever stdin holds.
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

ROLE = "the-coder"  # matched bare or namespaced (`dev-team:the-coder`)
AGENT_TOOLS = ("Agent", "Task")
SETTINGS = (Path(".claude", "settings.json"), Path(".claude", "settings.local.json"))  # later wins
REQUIRED_BASE = "head"
PLAN_DIR = "docs/plans/"
ALLOWED_DIRTY = (PLAN_DIR, ".claude/")  # the plan and session config are no chunk input
AGY_TOOL = "invoke_subagent"
AGY_ISOLATED = ("share", "branch")
AGY_ALLOWED_DIRTY = ALLOWED_DIRTY + (".agents/",)  # Antigravity's project config, like .claude/


def _base_ref(project: Path) -> str | None:
    """Effective `worktree.baseRef` from the project's own settings files, or None if unset or unreadable."""
    value = None
    for name in SETTINGS:
        try:
            data = json.loads((project / name).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        worktree = data.get("worktree") if isinstance(data, dict) else None
        if isinstance(worktree, dict) and "baseRef" in worktree:
            value = worktree["baseRef"]
    return value if isinstance(value, str) else None


def _base_problem(project: Path) -> str | None:
    found = _base_ref(project)
    if found == REQUIRED_BASE:
        return None
    now = "is not set" if found is None else f'is "{found}"'
    return (f'worktree.baseRef {now} in {project}/.claude/settings.json or settings.local.json; '
            f'the dev-team needs "worktree": {{"baseRef": "{REQUIRED_BASE}"}} there, '
            f'otherwise a coder worktree starts from origin and misses unpushed chunks')


def _is_coder(agent_type: object) -> bool:
    return isinstance(agent_type, str) and agent_type.split(":")[-1] == ROLE


def _agy_project(event: dict) -> Path | None:
    paths = event.get("workspacePaths")
    first = paths[0] if isinstance(paths, list) and paths else None
    project = first if isinstance(first, str) and first else event.get("cwd")
    return Path(project) if isinstance(project, str) and project else None


def handle_antigravity(event: dict) -> dict | None:
    call = event.get("toolCall")
    if not isinstance(call, dict) or call.get("name") != AGY_TOOL:
        return None
    args = call.get("args")
    if not isinstance(args, dict) or not _is_coder(args.get("TypeName")):
        return None
    if args.get("Workspace") not in AGY_ISOLATED:
        return None
    project = _agy_project(event)
    if project is None:
        return None
    dirty = _dirty_outside(project, AGY_ALLOWED_DIRTY)
    if dirty is None:
        problem = f"{project} is not a git checkout"
    elif dirty:
        problem = (f"uncommitted changes outside {', '.join(AGY_ALLOWED_DIRTY)} in {project}: {_shown(dirty)}; "
                   f"an isolated workspace takes them along into the chunk")
    else:
        return None
    return {"decision": "deny",
            "reason": f"dev-team preflight: {problem}. Show the user this line; spawn no coder until it is fixed."}


def handle(event: dict) -> dict | None:
    if "toolCall" in event:
        return handle_antigravity(event)
    if event.get("tool_name") not in AGENT_TOOLS:
        return None
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict) or not _is_coder(tool_input.get("subagent_type")):
        return None
    if tool_input.get("isolation") != "worktree":
        return None
    project = os.environ.get("CLAUDE_PROJECT_DIR") or event.get("cwd")
    if not isinstance(project, str) or not project:
        return None
    problem = _base_problem(Path(project))
    if problem is None:
        return None
    return {"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": f"dev-team preflight: {problem}. Show the user this line; spawn no coder until it is set.",
    }}


def _dirty_outside(project: Path, allowed: tuple[str, ...]) -> list[str] | None:
    """Paths `git status` reports outside the `allowed` prefixes, or None if the project is no git checkout."""
    try:
        done = subprocess.run(["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
                              cwd=project, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    if done.returncode != 0:
        return None
    entries, paths = done.stdout.split("\0"), []
    skip_next = False
    for entry in entries:
        if skip_next:  # the original path of a rename/copy
            skip_next = False
            continue
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        skip_next = "R" in status or "C" in status
        if not path.startswith(allowed):
            paths.append(path)
    return paths


def _shown(paths: list[str]) -> str:
    return ", ".join(paths[:10]) + (f" (+{len(paths) - 10} more)" if len(paths) > 10 else "")


def _test_command_note(project: Path) -> str:
    """Reuses the test hook's own lookup and approval, so the rule has one source."""
    spec = importlib.util.spec_from_file_location("coder_tests", Path(__file__).with_name("coder_tests.py"))
    if spec is None or spec.loader is None:
        return "note: test hook not found next to preflight.py"
    tests = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tests)
    found = tests._command(project, None)
    if not found:
        return "note: no .claude/test-command, the test hook will not run"
    command, declared_in = found
    if tests._approved(command, declared_in):
        return f"ok:   test command approved: {command}"
    return (f"note: test command `{command}` is not approved, the hook will not run it; "
            f"approve with: {tests._approve_call(declared_in, tests._digest(command))}")


def check(project: Path, antigravity: bool = False) -> int:
    blocking = False
    if not antigravity:
        problem = _base_problem(project)
        if problem:
            blocking = True
            print(f"FAIL: {problem}")
        else:
            print(f'ok:   worktree.baseRef is "{REQUIRED_BASE}"')
    allowed = AGY_ALLOWED_DIRTY if antigravity else ALLOWED_DIRTY
    dirty = _dirty_outside(project, allowed)
    if dirty is None:
        blocking = True
        print(f"FAIL: {project} is not a git checkout")
    elif dirty:
        blocking = True
        print(f"FAIL: uncommitted changes outside {', '.join(allowed)}: {_shown(dirty)}")
    else:
        print(f"ok:   main checkout clean outside {', '.join(allowed)}")
    try:
        print(_test_command_note(project))
    except Exception as exc:  # noqa: BLE001 -- a note must not break the check
        print(f"note: test command not checked: {exc}")
    return 1 if blocking else 0


def main() -> None:
    args = sys.argv[1:]
    if args[:1] == ["--check"]:
        rest = args[1:]
        antigravity = rest[-2:] == ["--harness", "antigravity"]
        if antigravity:
            rest = rest[:-2]
        if len(rest) <= 1 and "--harness" not in rest:
            project = rest[0] if rest else os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
            sys.exit(check(Path(project).expanduser().resolve(), antigravity))
    try:
        event = json.load(sys.stdin)
        result = handle(event) if isinstance(event, dict) else None
        if result:
            sys.stdout.write(json.dumps(result))
    except BaseException:  # noqa: BLE001 -- a hook must not raise
        pass


if __name__ == "__main__":
    main()
