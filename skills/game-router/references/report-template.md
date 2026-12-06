# Report template — every task ends with this (append to the conversation)

```markdown
## Task report — <one-line task> (tier: T1/T2/T3)

**Skills loaded:** <skill> (<why one line each)>

**Done-steps (game-router):**
1. Plays — repro/steps verified: <what was run/typed/observed>
2. Craft — Human Review: <N/50 | n/a (not player-visible)> · worst rows fixed: <…>
3. Words — strings through game-humanizer: <count> · humanizer-score sample: <NN/100>
4. Rigor — zero-guesswork:
   facts verified: <e.g. "Timer exists in three@0.186; config path read from src/config/game.config.ts">
   verify_game.mjs: <N runs> · final console: <0 errors / 0 warnings>
   screenshots reviewed: <desktop ✓ what was seen · mobile ✓ what was seen>
   easy-to-miss checklist: <surfaces walked | n/a>
   deferred details: <none | list + reasons>
5. Proof — evidence files: <qa-<feature>/desktop.png, mobile.png, report.json | test output>

**Peak (if iterate-to-peak ran):** baseline <NN/90> → final <NN/90>, <N> iterations,
stop: <ceiling | plateau | budget>, ladder: <D# x→y · …>

**Assets (if sourced/generated):** <N fetched via fetch_asset.py (ASSETS.md updated)
| N generated | CREDITS.md updated ✓>

**Deferred / known gaps (honest):** <none | list>

**Next actions (ordered, if any):** <1…>
```

Rules: no step may contain unverified claims (zero-guesswork: evidence or it did not
happen). "n/a" is allowed only with a reason ("T1 string fix — not player-visible").
