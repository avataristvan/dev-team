type: pattern
topic: general
perspective: the-coder
created: 1780049216.508159
valid_until: 1795969445.135034
---

Worktrees haben keine Git-Permissions — Parent-Agent muss Änderungen zurückkopieren und committen.
When: bei parallelen the-coder-Agents mit isolation=worktree.
Why: der Worktree-Branch ist isoliert; ohne git-Permission des Parent bleibt der Commit nur staged. Workflow: Agent macht Änderungen, Parent kopiert Dateien zurück, Parent committet.

## Edges

- related: [the-coder_worktree_cherry_pick](the-coder_worktree_cherry_pick.md)
- superseded_by: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
