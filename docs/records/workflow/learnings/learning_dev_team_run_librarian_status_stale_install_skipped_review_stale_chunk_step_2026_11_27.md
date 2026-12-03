type: learning
topic: workflow
perspective: orchestrator
created: 1795791462.226371
cue: I am about to run the dev-team on a plan with coder agents.
---

Observed: In the librarian-status-line run the installed dev-team plugin (0.1.0) was behind its repo (no Output section in chunk-plan, no preflight.py) and `dev-team:the-coder` / `dev-team:chunk-plan` were not registered, so general-purpose agents ran with the repo's role files. One coder skipped the mandatory review loop on a "small text change" and was sent back. A chunk step was stale against the real file (the anchor-lint block lives in handoff-protocol, not setup).
Cause: Installed plugin not updated (observed); skipped review is the coder's own judgment of "small" (observed); stale step was written without checking the file (observed).
Evidence: merges 97c56eb, 7892b3f, 26738ad, 2f3d587.

## Edges

- related: [domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27](../../../../../fabrica/docs/records/plugin/decisions/domain_librarian_answer_starts_with_machine_checkable_status_line_2026_11_27.md)
- related: [learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27](learning_chunk_premise_visible_only_in_real_run_needs_smoke_run_in_exit_criterion_2026_11_27.md)
