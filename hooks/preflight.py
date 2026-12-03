#!/usr/bin/env python3
"""Deterministic preconditions of a dev-team run, as a PreToolUse hook and as a check for the orchestrator.

A precondition that matters belongs in a mechanism, not in an instruction the orchestrator may skip.

- Hook (stdin, PreToolUse on the `Agent` tool): a `the-coder` spawn with `isolation: "worktree"`
  is denied unless the project sets `worktree.baseRef` to `"head"`. Without it a worktree starts
  from origin's default branch, so merged but unpushed chunks are missing. A plan review (no
  worktree) and every other agent pass untouched.
- Check (`preflight.py --check [<project>]`): the orchestrator runs it before planning. It prints
  one line per precondition and exits 1 if one blocks: the baseRef setting, a clean main checkout
  (only `docs/plans/` and `.claude/` may be dirty), and, as a note, whether `.claude/test-command` is declared
  and approved.
- Settings are read only from the project: `.claude/settings.json` and `.claude/settings.local.json`
  (the local file wins), never from `~/.claude/settings.json`. A project's preconditions live in
  the project.
- Project: `CLAUDE_PROJECT_DIR`, else the event's `cwd` (hook) or the current directory (check).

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


def handle(event: dict) -> dict | None:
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


def _dirty_outside_plans(project: Path) -> list[str] | None:
    """Paths `git status` reports outside docs/plans/ and .claude/, or None if the project is no git checkout."""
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
        if not path.startswith(ALLOWED_DIRTY):
            paths.append(path)
    return paths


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


def check(project: Path) -> int:
    blocking = False
    problem = _base_problem(project)
    if problem:
        blocking = True
        print(f"FAIL: {problem}")
    else:
        print(f'ok:   worktree.baseRef is "{REQUIRED_BASE}"')
    dirty = _dirty_outside_plans(project)
    if dirty is None:
        blocking = True
        print(f"FAIL: {project} is not a git checkout")
    elif dirty:
        blocking = True
        shown = ", ".join(dirty[:10]) + (f" (+{len(dirty) - 10} more)" if len(dirty) > 10 else "")
        print(f"FAIL: uncommitted changes outside {', '.join(ALLOWED_DIRTY)}: {shown}")
    else:
        print(f"ok:   main checkout clean outside {', '.join(ALLOWED_DIRTY)}")
    try:
        print(_test_command_note(project))
    except Exception as exc:  # noqa: BLE001 -- a note must not break the check
        print(f"note: test command not checked: {exc}")
    return 1 if blocking else 0


def main() -> None:
    if len(sys.argv) in (2, 3) and sys.argv[1] == "--check":
        project = sys.argv[2] if len(sys.argv) == 3 else os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
        sys.exit(check(Path(project).expanduser().resolve()))
    try:
        event = json.load(sys.stdin)
        result = handle(event) if isinstance(event, dict) else None
        if result:
            sys.stdout.write(json.dumps(result))
    except BaseException:  # noqa: BLE001 -- a hook must not raise
        pass


if __name__ == "__main__":
    main()
