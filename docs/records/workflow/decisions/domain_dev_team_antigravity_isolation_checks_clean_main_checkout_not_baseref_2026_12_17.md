type: domain
topic: workflow
perspective: agent
created: 1797540657.88109
cue: I am changing preflight or the git isolation rules, or an Antigravity coder workspace contains unexpected changes.
---

Decision: In Antigravity the coder's isolation is invoke_subagent with Workspace "share" (or "branch"; on a git repo both behave the same). preflight.py therefore checks for a clean main checkout (outside docs/plans/, .claude/, .agents/) instead of baseRef. It runs as a PreToolUse hook on invoke_subagent (detected by "toolCall" in the payload, output only {"decision":"deny","reason":...}) and as --check --harness antigravity.
Why: Verified live by the Antigravity agent: the workspace is a real git worktree of the main checkout under the harness's app data, starting from the local HEAD (no worktree.baseRef exists there), its git-common-dir is the main repo, and it takes the main checkout's uncommitted changes along. The Claude Code risk (stale remote base) is absent; the Antigravity risk is unrelated changes leaking into the chunk.
Scope: hooks/preflight.py, skills/dev-team/SKILL.md "Git isolation in Antigravity". Claude Code keeps the baseRef rule of the related record.

## Edges

- related: [domain_dev_team_coders_always_worktree_base_check_baseref_head_2026_11_05](domain_dev_team_coders_always_worktree_base_check_baseref_head_2026_11_05.md)
- related: [domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17](domain_dev_team_two_harnesses_the_coder_source_is_antigravity_claude_copy_generated_2026_12_17.md)
- related: [pattern_dev_team_antigravity_merge_first_then_kill_coder_2026_12_17](pattern_dev_team_antigravity_merge_first_then_kill_coder_2026_12_17.md)
