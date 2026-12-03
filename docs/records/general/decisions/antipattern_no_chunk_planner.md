type: anti-pattern
topic: general
perspective: agent
created: 1782649971.430081
---

Tried: Single orchestrator spawning a large implementation agent directly (e.g. 130 D-Bus methods in one shot).
Failed because: No chunk planning → agent runs unbounded, violates chunk-first principle, no intermediate verification gates, can't be parallelized meaningfully.
Instead: Always insert a Planner/Chunk-cutter step first. Planner returns a chunk list. Then spawn Coder + Reviewer per chunk, potentially in parallel across independent chunks.

## Edges

- related: [pattern_dev_team_chunked](pattern_dev_team_chunked.md)
