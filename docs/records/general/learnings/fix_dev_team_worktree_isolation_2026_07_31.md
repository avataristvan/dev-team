type: learning
topic: general
perspective: agent
created: 1785489076.156269
valid_until: 1795969445.829193
---

Update (2026-07-31): the shared-tree destructive-git anti-pattern (see [[antipattern_shared_tree_destructive_git_dev_team]]) is now fixed at the source — ~/.claude/commands/dev-team.md was edited directly (no separate plugin source file exists for this personal command, no ${CLAUDE_PLUGIN_ROOT} involved, so direct edit is correct here, unlike plugin-sourced skills). Added: (1) mandatory `isolation: "worktree"` on every parallel `the-coder` Agent spawn going forward, (2) an explicit git-safety line in the Coder-Prompt-Template forbidding stash/reset --hard/checkout --/clean -f (status/diff/log/add/commit only), (3) a merge step in the Reflect-Gate — orchestrator merges each chunk's branch (`git merge --no-ff <chunk-branch>`) from the main repo after all parallel chunks land, re-runs the full suite, only then cleans up worktrees/branches. Next time /dev-team runs with parallel chunks, verify these steps actually get followed in practice (this was a policy fix, not yet battle-tested against a live incident).

## Edges

- fixes: [antipattern_shared_tree_destructive_git_dev_team](../decisions/antipattern_shared_tree_destructive_git_dev_team.md)
- superseded_by: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](../decisions/pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
