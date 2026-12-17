type: pattern
topic: workflow
perspective: agent
created: 1797540658.277543
cue: I am cleaning up after a coder chunk in Antigravity.
---

Rule: In Antigravity, merge the coder's branch first, then end the coder with manage_subagents kill. Do not use git worktree unlock/remove or branch -d there.
When: cleanup after each chunk in Antigravity.
Why: The kill deletes the worktree and its subagent-* branch without residue (live probe by the Antigravity agent). Killing before the merge loses the chunk. Evidence: skills/dev-team/SKILL.md "Git isolation in Antigravity".

## Edges

- related: [domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17](domain_dev_team_antigravity_isolation_checks_clean_main_checkout_not_baseref_2026_12_17.md)
- related: [domain_dev_team_orchestrator_cleans_worktrees_unlock_remove_never_force_2026_12_05](domain_dev_team_orchestrator_cleans_worktrees_unlock_remove_never_force_2026_12_05.md)
