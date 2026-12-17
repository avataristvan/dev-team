type: domain
topic: workflow
perspective: agent
created: 1793904421.552797
cue: I am spawning dev-team coders in worktrees and they may start from stale code, or I am setting up a project for dev-team.
---

Decision: Every dev-team coder runs with isolation "worktree", sequential ones too. The project must set "worktree": {"baseRef": "head"} in .claude/settings.json, because a plugin cannot ship that setting. The orchestrator records `git rev-parse HEAD` as Base before each spawn, and the coder stops with `blocked: wrong base` if its HEAD differs. This replaces the manual `git worktree add` workaround.
Why: The default baseRef "fresh" branches from origin's default branch, so merged but unpushed chunks were missing (observed 2026-11-05 in fabrica). Uncommitted files are never carried over.
Scope: dev-team/skills/dev-team/SKILL.md "Base check". Unverified: the setting name worktree.baseRef was taken from a claude-code-guide review and not checked against the Claude Code docs; verify before relying on it.

## Edges

- derived_from: [learning_worktree_isolation_stale_base_2026_10_10](../../../../../../docs/records/plugin/learnings/learning_worktree_isolation_stale_base_2026_10_10.md)
- derived_from: [learning_worktree_isolation_branches_from_origin_2026_10_10](../../../../../../docs/records/workflow/learnings/learning_worktree_isolation_branches_from_origin_2026_10_10.md)
- related: [pattern_harness_isolation_verify_base_first_2026_10_10](../../../../../../docs/records/workflow/decisions/pattern_harness_isolation_verify_base_first_2026_10_10.md)
- related: [learning_dev_team_base_ref_setting_is_read_from_session_start_dir_2026_11_24](../../../../../docs/records/workflow/learnings/learning_dev_team_base_ref_setting_is_read_from_session_start_dir_2026_11_24.md)
- related: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](../../general/decisions/pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
- related: [learning_isolation_worktree_branches_from_remote_default_not_local_head_2026_11_29](../../../../../../docs/records/workflow/learnings/learning_isolation_worktree_branches_from_remote_default_not_local_head_2026_11_29.md)
- related: [domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17](domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17.md)
