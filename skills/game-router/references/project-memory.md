# Project memory note — carry state across sessions

On T3 work (whole game, big polish), maintain one file `GAME-NOTE.md` at the project
root (or at the top of the PR description). Keep it under 60 lines. Update it at the
end of every session. Corrections must never restart finished work.

```markdown
# GAME NOTE — <project name> (<date>)

## Constraints (stable)
- Stack & pinned versions: three r187, R3F 9.8, Rapier 0.20…
- Art direction paragraph from human-game-craft (paste verbatim)
- Targets: desktop + mobile portrait; 60fps on mid mobile
- Do NOT: <things the user asked to leave alone>

## Done (with evidence)
- [x] Core loop: move/jump/collide — repro: hold D + Space (2026-12-06)
- [x] Lane system + pooling — screenshot QA pass desktop

## Pending asset jobs
- GLB: lighthouse (hero), 3 rock variants — art direction: wet concrete + warm lights

## Text registry (for the final game-humanizer pass)
- UI: HUD score label, pause menu (5 strings) — drafted, NOT yet humanized
- Lore: item descriptions x12 — pending

## Next actions (ordered)
1. Camera collision pass (camera-systems)
2. Set-piece: the flood reveal (human-game-craft Part 2.5)
3. Full text sweep + humanizer-score ≥ 70
4. Mobile QA evidence
```

Rules:
- **Done items need a repro or evidence**, not "finished".
- **Text registry** exists so the humanizer pass never misses a string.
- **Next actions** are ordered and small; the next session starts by reading this file.
- On completion, archive the note as `GAME-NOTE.final.md` with the four done-steps
  and their evidence attached.
