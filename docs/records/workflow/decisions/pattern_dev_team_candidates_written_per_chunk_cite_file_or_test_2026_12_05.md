type: pattern
topic: workflow
perspective: agent
created: 1796498528.366176
cue: I am the dev-team orchestrator noting record candidates and their evidence during a multi-chunk run.
---

Rule: Write each chunk's record candidates while the chunk is fresh, with the reason in the text, and cite a file or a test as evidence, never the chunk's commit sha.
When: the reflect gate after every chunk of a dev-team run.
Why: The user may squash before the push, which orphans the sha. In a project run, candidates written at the end attached the wrong chunk's sha to two of seven records, and one finding from the tech-lead plan review existed only in the untracked chunks.md.
Evidence: skills/dev-team/SKILL.md, "Reflect gate" step 3.

## Edges

- related: [domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05](domain_dev_team_reflects_once_after_final_review_no_archivist_spawn_2026_12_05.md)
- related: [domain_dev_team_run_closes_with_one_docs_only_commit_by_orchestrator_2026_12_05](domain_dev_team_run_closes_with_one_docs_only_commit_by_orchestrator_2026_12_05.md)
