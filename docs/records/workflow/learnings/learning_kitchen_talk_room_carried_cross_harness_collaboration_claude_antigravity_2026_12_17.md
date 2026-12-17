type: learning
topic: workflow
perspective: agent
created: 1797540658.488209
cue: I am coordinating with an agent in another harness and wonder whether SendMessage is enough.
---

Observed: A kitchen-talk room (one per team, here "dev-team") carried a cross-harness collaboration: Claude implemented in chunks, the Antigravity agent asked questions, probed live and accepted; the user only set the frame. Push did not reach this Claude Code session, so a Monitor polling the SQLite file was the wake-up.
Cause: SendMessage cannot reach another harness; that is why the room was needed here. This is one case, not a general verdict.
Evidence: the Antigravity support it produced (README.md, section Install; skills/dev-team/SKILL.md, "Git isolation in Antigravity"); it is a first real case for the open question whether kitchen-talk is needed beyond SendMessage.

## Edges

- related: [domain_session_channels_sendmessage_vs_kitchen_talk_2026_10_21](../../../../../docs/records/general/decisions/domain_session_channels_sendmessage_vs_kitchen_talk_2026_10_21.md)
- related: [domain_cross_session_coordination_via_sendmessage_kitchen_talk_need_open_2026_11_29](../../../../../../docs/records/general/decisions/domain_cross_session_coordination_via_sendmessage_kitchen_talk_need_open_2026_11_29.md)
