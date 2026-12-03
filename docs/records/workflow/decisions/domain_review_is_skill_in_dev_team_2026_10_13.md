type: domain
topic: workflow
perspective: user
created: 1791928698.053524
cue: I am designing or changing how a chunk review checks the coder against its decisions and todos
---

Decision: The reviewer checks every anchor the coder had. Review is a skill, not one agent: it spawns the standard code reviewer unchanged and, in parallel, `ai-mem:anchor-lint`. The caller passes the what; skill and agent fix the how.
Why: The standard reviewer keeps its job and format. Spawn depth stays 2 because the caller asks the librarian first (a third-level spawn is unverified). Split out of the ai-mem record [domain_review_is_skill_with_anchor_lint_agent_2026_10_12](../../../../../fabrica/docs/records/workflow/decisions/domain_review_is_skill_with_anchor_lint_agent_2026_10_12.md), which keeps the agent's side.
Scope: review step of /dev-team. Goes live once the user record todo_user_record_review_values gives anchor-lint a yardstick.

## Edges

- derived_from: [domain_chunk_plan_carries_all_boundary_anchors_2026_10_12](domain_chunk_plan_carries_all_boundary_anchors_2026_10_12.md)
- related: [learning_review_design_converged_stepwise_2026_10_12](../../../../../docs/records/workflow/learnings/learning_review_design_converged_stepwise_2026_10_12.md)
- related: [learning_review_without_git_works_with_file_list_2026_10_21](../../../../../docs/records/workflow/learnings/learning_review_without_git_works_with_file_list_2026_10_21.md)
