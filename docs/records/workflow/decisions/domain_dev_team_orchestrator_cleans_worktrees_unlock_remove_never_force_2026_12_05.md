type: domain
topic: workflow
perspective: user
created: 1796498528.597467
cue: I am cleaning up dev-team coder worktrees after a merge, or git worktree remove refuses because of a lock.
---

Decision: After the coder's task notification and a green merge, the orchestrator cleans up with `git worktree unlock <path>`, `git worktree remove <path>`, `git branch -d <branch>`. If one of them is refused, nothing is forced (`-f`, `-D`); the leftover worktrees are reported to the user.
Why: Worktrees from Agent(isolation: "worktree") are locked by the orchestrating session (the lock reason names its pid), so plain removal fails while that session runs. The user chose unlock-then-remove; the dev-team orchestrator added the no-force rule while implementing. This replaces two earlier pieces of advice, forced removal with `-f -f` after a merge check and leaving the cleanup to the user, and the earlier inferred cause of the lock (a still resumable agent).
Scope: the dev-team plugin. Evidence: skills/dev-team/SKILL.md, "Git isolation for every chunk" step 4. The command sequence removed five merged worktrees and branches in a running orchestrator session (reported by that session, 2026-12-05); it has not yet been exercised through the edited skill.

## Edges

- contradicts: [learning_finished_coder_worktrees_stay_locked_remove_only_after_merge_check_2026_11_24](../../../../../docs/records/workflow/learnings/learning_finished_coder_worktrees_stay_locked_remove_only_after_merge_check_2026_11_24.md)
- contradicts: [learning_worktree_agents_refuse_compound_commands_and_orchestrator_cannot_remove_locked_worktrees_2026_11_28](../../../../../../docs/records/tooling/learnings/learning_worktree_agents_refuse_compound_commands_and_orchestrator_cannot_remove_locked_worktrees_2026_11_28.md)
- related: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](../../general/decisions/pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
- related: [pattern_dev_team_antigravity_merge_first_then_kill_coder_2026_12_17](pattern_dev_team_antigravity_merge_first_then_kill_coder_2026_12_17.md)
