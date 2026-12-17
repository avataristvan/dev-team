type: domain
topic: workflow
perspective: user
created: 1793560925.220068
cue: I am changing or debugging the dev-team SubagentStop test hook or the .claude/test-command approval.
---

Decision: The dev-team test hook (hooks/coder_tests.py, SubagentStop) runs a .claude/test-command only if the user approved exactly that command for that declaring checkout by sha256 (`--approve <repo> <sha256>`, stored in ~/.claude/dev-team/approved-test-commands.json). Trusted roots (DEV_TEAM_TRUSTED_ROOTS, else CLAUDE_PROJECT_DIR) are checked before any git call and before reading a declaration; declarations with control, format or unusual whitespace characters are refused.
Why: A coder can write the declaration, so writing it must never be enough to execute it. Raised by the automated security review and the user.
Scope: dev-team/hooks/coder_tests.py. Remaining limit, accepted and documented in the README: approved tests run the coder's code unsandboxed.

## Edges

- related: [learning_commit_security_review_finds_narrower_point_after_every_amend_2026_11_01](../../../../../docs/records/workflow/learnings/learning_commit_security_review_finds_narrower_point_after_every_amend_2026_11_01.md)
- related: [learning_settings_env_block_reaches_bash_tool_hook_tests_need_env_u_2026_11_01](../../../../../../docs/records/general/learnings/learning_settings_env_block_reaches_bash_tool_hook_tests_need_env_u_2026_11_01.md)
- related: [domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05](domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05.md)
- related: [domain_coder_tests_run_by_subagentstop_hook_2026_10_19](../../architecture/decisions/domain_coder_tests_run_by_subagentstop_hook_2026_10_19.md)
- related: [domain_dev_team_antigravity_tests_run_by_orchestrator_before_merge_no_subagentstop_2026_12_17](domain_dev_team_antigravity_tests_run_by_orchestrator_before_merge_no_subagentstop_2026_12_17.md)
