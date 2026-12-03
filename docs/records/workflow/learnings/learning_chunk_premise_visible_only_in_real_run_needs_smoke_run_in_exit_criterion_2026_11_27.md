type: learning
topic: workflow
perspective: orchestrator
created: 1795815293.082648
cue: I am writing the exit criterion of a chunk whose correctness depends on model behaviour in a real run (eval, agent prompt, hook).
---

Observed: In the librarian-status-line run, `degraded` had been defined so broadly that every question naming non-record files counted as degraded. The tech-lead plan review, two in-chunk code reviews and anchor-lint all missed it. Only the end-to-end smoke run required in chunk 3 (setup eval, `--parts doctor`) showed it, and chunk 4 was added to fix it.
Cause: The error was in the definition's premise, which shows only in real model behaviour; reviews and unit tests read the text and the code, not a run (inferred by the orchestrator from which check caught it).
Evidence: merges 26738ad (chunk 3) and 2f3d587 (chunk 4); [domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27](../../../../../fabrica/docs/records/plugin/decisions/domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27.md). Rule that follows: a chunk whose premise only shows in a real run lists that run in its exit criterion, not only tests and reviews.

## Edges

- related: [domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27](../../../../../fabrica/docs/records/plugin/decisions/domain_librarian_degraded_covers_only_its_own_read_scope_2026_11_27.md)
- related: [learning_dev_team_run_librarian_status_stale_install_skipped_review_stale_chunk_step_2026_11_27](learning_dev_team_run_librarian_status_stale_install_skipped_review_stale_chunk_step_2026_11_27.md)
- related: [learning_reviews_check_plan_against_itself_user_question_on_premise_was_the_most_useful_check_2026_11_27](../../../../../fabrica/docs/records/workflow/learnings/learning_reviews_check_plan_against_itself_user_question_on_premise_was_the_most_useful_check_2026_11_27.md)
