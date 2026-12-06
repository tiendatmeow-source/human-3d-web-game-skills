---
license: MIT
name: adversarial-review
description: >
  Red-team pass before anything ships: play the game like someone trying to
  break it, min-max the economy, spam the inputs, hunt AI tells, and triage
  findings P0-P2 with deterministic gates instead of self-assessment. Use
  when declaring a game or feature done, when the user says "check it
  thoroughly", "find the problems", "is it really done", or when quality
  claims need evidence rather than confidence.
---

# Adversarial review — break it before players do

Every game has a critic, a speedrunner, and a griefer waiting for it. Invite
all three into the QA pass. This skill is the pack's final gate: findings here
outweigh every "it looks good".

## The three personas (play all three, in this order)

**1. The griefer — break the systems.**
- Spam every input: mash all buttons, hold fire forever, reload with full
  mag, jump into corners, pause during reload/wave-transition/animation.
- Lifecycle stress: restart mid-wave, resize during play, tab away and back,
  rapid start/quit cycles, localStorage full/cleared.
- Numbers abuse: ammo ≤ mag always, health ∈ [0, max], timers ≥ 0, positions
  inside arena bounds, `NaN`/`Infinity` never reachable (check
  `__gameState` after every grief).

**2. The speedrunner — break the economy and pacing.**
- Min-max everything: cheapest win path, XP loops, exploit spawn logic,
  corner-camp the AI, kite forever. If one strategy dominates 80%+ of
  situations, it is a design defect.
- Sequence breaks: skip content, reach out-of-bounds, trigger states out of
  order (game over before play, wave 3 before wave 1).

**3. The critic — read and look like a stranger.**
- First 3 seconds: what is this, what do I do? (composition + copy)
- Every string through the `game-humanizer` lens: typos, register breaks,
  AI tells ("immersive", "revolutionary", exclamation marks).
- Zoom-crop every hero area (`game-detail-density`): flat = finding.

## Triage — severity, not feelings

| Pri | Class | Examples | Rule |
| --- | --- | --- | --- |
| P0 | Breaks progress/state | save loss, soft-lock, NaN, crash, unwinnable | fix before ANY "done" |
| P1 | Breaks feel/fairness | input lag, lying hitbox, dominant strategy, unreadable telegraph | fix before release |
| P2 | Polish debt | one flat texture, one stiff transition | declare in report with plan |

A "done" claim is valid only with **zero open P0/P1**. P2 items ship openly
listed — never silently.

## Deterministic gates over confidence

- Verdicts come from instruments: `__gameState` assertions, console logs
  (0 errors), report.json, screenshots — not from the reviewer's mood.
- The reviewer never grades its own homework alone: re-run the zero-guesswork
  verify loop after fixes and attach the fresh report to the verdict.
- "I think it is fine" is inadmissible evidence (see `quality-first`).

## Report format (keep it brutally short)

```
ADVERSARIAL REVIEW — <game> <date>
P0: <count> — <each one line + fix status>
P1: <count> — <each one line + fix status>
P2: <count> — declared items>
EVIDENCE: report.json path · screenshot paths · grief-script runs
VERDICT: SHIP / FIX FIRST (with the specific blocking items)
```

## Pack integration

The last rung of `quality-first`; runs the instruments of `zero-guesswork`
(`verify_game.mjs`, state hooks) and the eyes of `webgl-screenshot-debugging`;
covers the seams of `game-feel`, `progression-systems`, `boss-encounter-design`,
and `mobile-web-controls` (touch grief: palm taps, stuck stick). When this
skill's verdict says FIX FIRST, nothing else matters until it says SHIP.
