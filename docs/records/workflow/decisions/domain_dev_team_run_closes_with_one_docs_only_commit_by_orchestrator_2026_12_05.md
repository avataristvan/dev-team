type: domain
topic: workflow
perspective: user
created: 1796498528.137727
cue: I am finishing a dev-team run, or asking whether the orchestrator may commit without a further request.
---

Decision: Closing a run ends with one docs-only commit per repository by the orchestrator (records, FOCUS/BACKLOG, handoff, saved sources, the plan's deletion), paths staged by name, files already dirty before the reflect excluded, never a push or an amend. Starting a dev-team run counts as the user's request for the chunk merges and for this commit. Before the plan folder is deleted, each chunk decision is checked to be a record or deliberately not written, and evidence only the plan holds is saved under docs/sources.
Why: `mem review` compares base..HEAD, so uncommitted records are invisible to the review the user is promised. The user's rule otherwise forbids commits without a request. In a project run records, FOCUS/BACKLOG and plans stayed uncommitted.
Scope: the dev-team plugin. Evidence: skills/dev-team/SKILL.md "Closing the run", README.md.

## Edges

- related: [domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05](domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05.md)
- related: [domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05](domain_dev_team_plan_is_file_in_docs_plans_orchestrator_writes_progress_2026_11_05.md)
