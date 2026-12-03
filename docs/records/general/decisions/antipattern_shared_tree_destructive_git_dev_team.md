type: anti-pattern
topic: general
perspective: agent
created: 1785488666.803333
valid_until: 1795969445.593885
---

Tried: letting parallel the-coder chunk-agents in a dev-team workflow run freely in the same (non-worktree-isolated) git working tree, including whatever git commands they judged necessary for their own chunk (e.g. `git stash` to get a clean baseline, or an unflagged `git reset --hard` from an unidentified source).
Failed because: stateful/destructive git commands (stash, reset --hard, checkout --) are not scoped to one agent's files — they operate on the whole working tree. During a real 4-chunk parallel run (ai-mem repo, 2026-07-31), this wiped ALL uncommitted tracked-file changes at least twice mid-flight, including another chunk's already-completed work and pre-existing uncommitted work that predated the session entirely. Recovery was possible only because each affected coder still remembered its own diff and redid it from scratch, and the orchestrator re-verified every file via `git diff` + full test suite before committing — this only worked by luck/diligence, not by design.
Instead: for parallel dev-team chunks that touch disjoint files in a shared tree, either (a) instruct every coder-prompt to treat git as read-only (status/diff/log only — no stash/reset/checkout) and let the orchestrator own all stateful git operations, or (b) use `isolation: "worktree"` per chunk so each coder gets its own checkout and destructive commands can't cross-contaminate. The orchestrator must always re-verify the full diff and run the full test suite after all chunks land, before committing — don't trust individual chunk-agent "done" reports at face value when they occurred in a shared tree.

## Edges

- related: [pattern_reflect_between_chunks](../../../../../fabrica/docs/records/general/decisions/pattern_reflect_between_chunks.md)
- superseded_by: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
