---
license: MIT
name: iterate-to-peak
description: >
  Relentless improvement loop that takes a game from "working" to its best possible
  state: scores 8 quality dimensions, picks the weakest, improves one notch, verifies,
  re-scores, and repeats until the quality plateaus or every dimension hits target.
  Includes a 0-10 scorecard rubric (gameplay, visuals, feel, audio, text, UX, perf,
  code health), an improvement playbook mapping score gaps to proven moves, and
  plateau rules that stop polishing when returns vanish. Use when the user says
  "until it's the best", "keep improving", "max quality", "optimize until peak",
  "polish to the max", "make it as good as it can be", or wants iteration without
  a fixed end.
---

# Iterate to Peak — the loop that stops at the ceiling, not at "done"

"Done" is where most AI builds stop. This skill defines **peak**: every quality
dimension at target, or a proven plateau with evidence. It runs on top of the
pack's layers — human (`human-game-craft`, `game-humanizer`), rigor
(`zero-guesswork`) — and never below them.

## The Peak Loop

```
0. BASELINE  — score the game with the scorecard (references/quality-scorecard.md)
               Play it (screenshots + real input), do not score from code.
1. PICK      — the LOWEST-scoring dimension. Ties → the one players feel first
               (gameplay/feel beats code health).
2. PLAN      — one notch (≤ 2 points) using the matching section of
               references/improvement-playbook.md. One dimension per iteration.
3. CHANGE    — smallest change that moves the score. No big-bang rewrites.
4. VERIFY    — zero-guesswork loop: verify_game.mjs screenshots, 0 console
               errors/warnings, easy-to-miss checklist for touched surfaces.
5. RE-SCORE  — the same rubric, honestly. If the score did not move, the change
               failed — revert or rethink; never count it.
6. REPEAT    — go to 1 until STOP.
```

## STOP rules (any one ends the loop)

- **Ceiling:** every dimension ≥ 9 (or the user's stated target).
- **Plateau:** 3 consecutive iterations each moved the total < 1.0 point. Report
  the plateau honestly — this is the peak for this codebase/budget.
- **Budget:** tier limits (T2: 5 iterations · T3: 12 · user-stated budget wins).
- **Regressions:** if any dimension drops ≥ 2 points twice, stop, stabilize, report.

## Scoring honesty (non-negotiable)

- Score from **played evidence** (screenshots, recordings, real play), never from
  the code's intention. "Should look nice" is not a 7.
- A dimension you cannot measure this session gets `N/A — not verified`, not a
  guessed number (zero-guesswork Pillar 1).
- Keep the score history in the project note: `D1 gameplay 5→7→8 · D2 visuals 4→6…`.
  The ladder climbed IS the report.

## Anti-patterns

- **Polishing the 9 while a 4 rots.** Always the lowest first.
- **Unmeasured iteration.** "I improved the lighting" without a re-score is noise.
- **Dimension ping-pong.** One dimension per iteration; finished means re-scored.
- **Big-bang rewrites mid-loop.** Small changes, verified each step.
- **Ignoring the loop's own cost.** Each iteration must leave the game shippable.

## Report (append to game-router's report)

```
Peak: baseline total 38/80 → final total 63/80 (iterations: 9, budget 12)
Peak: ladder — gameplay 5→8 · visuals 4→8 · feel 4→7 · text 6→8 · perf 7→8 · …
Peak: stop reason: plateau (3 iters < 1.0) | ceiling | budget
Peak: remaining gaps (honest): audio 6 (needs real music), code health 7
```

## Pack integration (human-3d-web-game-skills v4)
- `game-router` loads this skill when the request implies an open-ended ceiling ("until it's the best", "keep improving", "max quality"). It runs ON TOP of the human and rigor layers — it never replaces their gates.
- Every iteration is a full zero-guesswork cycle (verify_game screenshots, 0 console errors/warnings) and respects the human layer (Human Review, text score) as dimensions of the scorecard.
- Its score history and stop reason land in the task report via game-router's `references/report-template.md`.

### Apex tier (v5) — no time ceiling on quality
- When the user grants unlimited time ("take as long as you need", "best
  possible", "100% power"), the iteration budget EXPANDS: the default cap is
  removed and only the ceiling/plateau rules stop the loop. `quality-first`
  governs every trade-off.
- If scope outruns the real budget, cut SCOPE with the user's consent —
  never cut verification, detail, or polish silently.
- Detail density is a first-class scorecard dimension now: a scene that is
  correct but flat cannot score past 6/10 on visuals (see
  `game-detail-density` for the investment ladder).
- No scorecard is final until `adversarial-review` returns SHIP — a "peak"
  that a griefer can break in ten minutes is not a peak.

### Apex tier (v6) — bars and floors
- The scorecard now scores against the CHOSEN STYLE BAR
  (`art-style-mastery`): realistic-bar games cannot peak below the realistic
  checklist; stylized games are scored on family consistency. "Looks fine"
  is scored against a bar, not against nothing.
- Screen coverage (`complete-screen-set`) and UI quality (`premium-ui-craft`)
  are scorecard dimensions — a peak game has its rooms, not just its arena.
- The One-Hour Floor applies before the first scorecard is even taken: peak
  hunting starts after the floor, never instead of it.
