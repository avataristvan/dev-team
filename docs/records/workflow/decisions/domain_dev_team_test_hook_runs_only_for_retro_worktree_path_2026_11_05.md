type: domain
topic: workflow
perspective: agent
created: 1793904421.802221
cue: I am changing hooks/coder_tests.py or wondering why the test hook did or did not run after a coder or tech-lead stop.
---

Decision: The dev-team test hook no longer falls back to the event's cwd. It runs only for an absolute `worktree:` path in the coder's last [retro]; a plan review reports `worktree: none`. It does not skip on an empty git status.
Why: The tech lead (also the-coder) otherwise triggered the test suite during a plan review. "Skip when git status is empty" was rejected: after the coder commits, status is empty, so real chunks would be skipped.
Scope: dev-team/hooks/coder_tests.py (_work_dir). Checked by hand in a scratch repo, 11 cases, all as expected.

## Edges

- related: [domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01](domain_dev_team_test_hook_runs_only_hash_approved_commands_2026_11_01.md)
- related: [domain_coder_tests_run_by_subagentstop_hook_2026_10_19](../../architecture/decisions/domain_coder_tests_run_by_subagentstop_hook_2026_10_19.md)
