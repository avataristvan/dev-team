type: domain
topic: architecture
perspective: user
created: 1792362453.956963
cue: A coder was sent back with test output, or I am changing what the coder test hook runs.
---

Decision: Tests run deterministically via a SubagentStop hook, not by the coder's habit. The hook ships in the dev-team plugin (`hooks/coder_tests.py`, registered in `hooks/hooks.json`, timeout 900), only for `dev-team:the-coder`. It runs the first non-comment line of `.claude/test-command` in the `worktree:` path of the coder's `[retro]` block, and only a command the user approved by hash and only below trusted roots. Red or not runnable: it blocks the coder once with the output tail; with `stop_hook_active` nothing runs. It no longer lives in `~/.claude` (the earlier setup, a global script registered in settings.json that trusted everything below ~/workspace, is gone).
Why: running tests is a duty, so it belongs in an enforcing mechanism, not in a learning ([pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18](../../../../../fabrica/docs/records/architecture/decisions/pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md)); the hook enforces that, the role still decides how ([domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../../../../fabrica/docs/records/architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)). The hash approval exists because a coder can write `.claude/test-command`.
Scope: the hardening decisions are [domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01](../../workflow/decisions/domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01.md) and [domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05](../../workflow/decisions/domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05.md). Coverage is still missing; see the BACKLOG of ai-architecture.

## Edges

- derived_from: [pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18](../../../../../fabrica/docs/records/architecture/decisions/pattern_duties_belong_in_enforcing_mechanisms_not_learnings_2026_10_18.md)
- related: [domain_hooks_enforce_that_roles_decide_how_2026_10_10](../../../../../fabrica/docs/records/architecture/decisions/domain_hooks_enforce_that_roles_decide_how_2026_10_10.md)
- related: [domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01](../../workflow/decisions/domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01.md)
- related: [domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05](../../workflow/decisions/domain_dev_team_test_hook_runs_only_for_retro_worktree_path_2026_11_05.md)
