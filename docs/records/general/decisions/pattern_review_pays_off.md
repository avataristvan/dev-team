type: pattern
topic: general
perspective: agent
created: 1783147057.054519
cue: You are tempted to skip the code-reviewer step of a dev-team chunk because the change looks small or the review costs time.
---

Rule: Ein Plan→Code→Review-Loop (chunk-plan → the-coder → code-reviewer) lohnt sich bei nicht-trivialen Fixes, auch wenn er zusätzliche Zeit/Kosten pro Chunk verursacht.
When: Bei jeder Implementierung, die mehr als eine triviale Änderung umfasst — besonders bei Refactorings bestehender Logik (z.B. Reordering von Checks, neue Parameter mit Seiteneffekten auf bestehende Pfade).
Why: In dieser Session hat der Review-Schritt in zwei aufeinanderfolgenden Dev-Team-Läufen je einen echten, subtilen Regressions-Bug gefangen (V/A-Prefix-Stripping-Regression, fehlende Range-Validierung), die beide sonst durchgerutscht wären. Die Kosten des Reviews zahlen sich nachweislich zurück, sobald auch nur ein Bug dadurch nicht in Produktion landet. Die allgemeine, vom Nutzer bestätigte Fassung (jede nicht-triviale Arbeit vor dem Commit) steht im Root-Record [feedback_code_review_value_2026_07_31](../../../../../../docs/records/general/decisions/feedback_code_review_value_2026_07_31.md); dieser hier ist der dev-team-Beleg für die Schleife.

## Edges

- related: [feedback_code_review_value_2026_07_31](../../../../../../docs/records/general/decisions/feedback_code_review_value_2026_07_31.md)
