"""Write the Claude Code copies of the agents: `agents/*.md` -> `claude-agents/*.md`.

`agents/` is the one source, read as is by Antigravity, which loads agents only from there and rejects
`model: haiku|sonnet`. Claude Code reads `claude-agents/` (named in `.claude-plugin/plugin.json`); the
copy differs only in the frontmatter: `claude-<key>: X` (tools, model, color) becomes `<key>: X`, and the
Antigravity-only `tools: [...]` (its native names; Antigravity refuses unknown tool names at run time),
`subagent:` and `mainAgent:` are dropped. Stdlib only.

    python3 scripts/sync_claude_agents.py          # write the copies
    python3 scripts/sync_claude_agents.py --check  # exit 1 if a copy is stale or missing
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE, TARGET = ROOT / "agents", ROOT / "claude-agents"
DROP = ("tools:", "subagent:", "mainAgent:")
RENAME = ("claude-tools:", "claude-model:", "claude-color:")


def claude_copy(text: str) -> str:
    head, sep, body = text.partition("\n---\n")
    if not text.startswith("---\n") or not sep:
        raise ValueError("no frontmatter")
    lines = []
    for line in head.split("\n"):
        if line.startswith(DROP):
            continue
        lines.append(line[len("claude-"):] if line.startswith(RENAME) else line)
    return "\n".join(lines) + sep + body


def expected() -> dict[str, str]:
    return {p.name: claude_copy(p.read_text()) for p in sorted(SOURCE.glob("*.md"))}


def main(argv: list[str]) -> int:
    want = expected()
    have = {p.name: p.read_text() for p in sorted(TARGET.glob("*.md"))} if TARGET.is_dir() else {}
    if "--check" in argv:
        stale = sorted(n for n in set(want) | set(have) if want.get(n) != have.get(n))
        for name in stale:
            print(f"stale: claude-agents/{name} (run scripts/sync_claude_agents.py)")
        return 1 if stale else 0
    TARGET.mkdir(exist_ok=True)
    for name in set(have) - set(want):
        (TARGET / name).unlink()
    for name, text in want.items():
        (TARGET / name).write_text(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
