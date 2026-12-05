type: pattern
topic: general
perspective: agent
created: 1795969444.941781
cue: I am about to run dev-team coders in parallel, or tempted to copy files back from a coder worktree or let coders touch git state.
---

Rule: Every dev-team coder chunk runs with `isolation: "worktree"`, sequential ones too. Coders run no stateful git (`stash`, `reset --hard`, `checkout --`, `clean -f`). Only the orchestrator brings the work back, by merging the chunk branch (`git merge --no-ff`) into the main repo, running the full suite, and only then removing worktree and branch.
When: Spawning the-coder chunks; collecting their results.
Why: In a real four-chunk parallel run in one shared tree, `stash` and `reset --hard` wiped other chunks' uncommitted work at least twice; recovery was luck and diligence. Copying files back from the worktree was tried and fails: renames and deletes are lost silently, there is no atomic transaction and the origin is invisible in the log (an earlier note even claimed worktrees need the parent to copy and commit; it does not hold with branch merges). Cherry-pick or merge of the branch is atomic, handles every change type and shows the origin; conflicts mean two chunks touched the same file, so plans assign disjoint files. Current mechanism: `skills/dev-team/SKILL.md` (git isolation, base check) in the dev-team plugin. The worktree base (`baseRef: head`) is a separate trap, see the related records.

## Edges

- supersedes: [the-coder_worktree_no_git](the-coder_worktree_no_git.md)
- supersedes: [the-coder_worktree_cherry_pick](the-coder_worktree_cherry_pick.md)
- supersedes: [antipattern_shared_tree_destructive_git_dev_team](antipattern_shared_tree_destructive_git_dev_team.md)
- supersedes: [fix_dev_team_worktree_isolation_2026_07_31](../learnings/fix_dev_team_worktree_isolation_2026_07_31.md)
- related: [pattern_harness_isolation_verify_base_first_2026_10_10](../../../../../../docs/records/workflow/decisions/pattern_harness_isolation_verify_base_first_2026_10_10.md)
- related: [domain_dev_team_coders_always_worktree_base_check_baseref_head_2026_11_05](../../workflow/decisions/domain_dev_team_coders_always_worktree_base_check_baseref_head_2026_11_05.md)
- related: [learning_isolation_worktree_branches_from_remote_default_not_local_head_2026_11_29](../../../../../../docs/records/workflow/learnings/learning_isolation_worktree_branches_from_remote_default_not_local_head_2026_11_29.md)
- related: [domain_dev_team_orchestrator_cleans_worktrees_unlock_remove_never_force_2026_12_05](../../workflow/decisions/domain_dev_team_orchestrator_cleans_worktrees_unlock_remove_never_force_2026_12_05.md)
