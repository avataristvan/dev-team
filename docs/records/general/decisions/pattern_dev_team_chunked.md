type: pattern
topic: general
perspective: user
created: 1782731908.260854
cue: I am changing the dev-team stage order, or wondering why the planner is a fresh spawn and not a fork.
---

Rule: Non-trivial implementation runs as Planner (fresh spawn) -> Tech-Lead review (fresh the-coder, spawned by the planner) -> Coder per chunk -> Reviewer (invoked by the coder itself). The stage definitions live in the plugin skills (`skills/dev-team`, `skills/chunk-plan`, `skills/review`); this record keeps only the reasons.
When: Changing the team flow, or deciding whether a stage may be a fork.
Why: Chunking prevents unbounded agents and gives verification gates at planning and implementation. The Tech-Lead step closes an asymmetry: code got independent review, the plan never did. A fork cannot call the Agent tool, so any stage that must itself spawn agents (the Tech-Lead review, and therefore the Planner that triggers it) cannot be a fork; the context saving of a fork is accepted as a cost, finishing the job end-to-end outweighs it. Forks are for pure exploration where independence does not matter and shared context is the point.

## Edges

- related: [antipattern_no_chunk_planner](antipattern_no_chunk_planner.md)
