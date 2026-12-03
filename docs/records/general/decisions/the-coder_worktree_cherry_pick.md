type: anti-pattern
topic: general
perspective: the-coder
created: 1780051982.796525
valid_until: 1795969445.345211
---

Tried: Dateien einzeln von Worktree-Pfad ins Haupt-Repo kopieren nach parallelem Agent-Run.
Failed because: Renames und Deletes gehen lautlos verloren; keine atomare Transaktion; Herkunft im Git-Log unsichtbar.
Instead: git cherry-pick worktree-agent-XXXXX vom Haupt-Branch aus. Atomar, behandelt alle Änderungstypen korrekt, macht Herkunft im Log sichtbar. Bei Konflikten (zwei Agents ändern dieselbe Datei): cherry-pick --continue nach manueller Auflösung. Prävention: in Agent-Prompts explizit getrennte Dateien zuweisen.

## Edges

- superseded_by: [pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29](pattern_dev_team_coders_isolated_in_worktrees_orchestrator_merges_branches_2026_11_29.md)
