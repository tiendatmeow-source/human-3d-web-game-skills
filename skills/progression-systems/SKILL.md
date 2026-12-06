---
license: MIT
name: progression-systems
description: >
  RPG and game progression math that actually paces: XP curve formulas
  (polynomial, exponential, piecewise), time-to-level design rules, economy
  faucet/sink ratios, loot tables with pity and salvage, and the pacing table
  that ties levels to content. Use when building leveling, XP, skill trees,
  loot, crafting economies, shop pricing, or when balancing any progression
  system in an RPG, roguelike, or survival game.
---

# Progression systems — pace the power, do not dump it

Progression is a pacing instrument: every level-up, drop, and purchase decides
how the next hour feels. Numbers here are design, not decoration — inventing
them by feel is how games become grindy or trivial.

## XP curves — pick deliberately

| Curve | Formula | Character | Use |
| --- | --- | --- | --- |
| Linear | `XP(n) = A·n` | flat, predictable | tutorials, very short games |
| Polynomial | `XP(n) = A·n^B` (B = 1.5–3.0) | smooth, standard RPG feel | core of most games |
| Exponential | `XP(n) = A·r^(n-1)` (r = 1.05–1.20) | steep tail, soft-gates endgame | live-service, long tail |
| Piecewise | one of the above per band | intentional pacing | the professional default |

**Piecewise pattern:** linear for the tutorial band → polynomial across the
core campaign → exponential into endgame → flat/linear again for post-cap
(paragon) drip. **Flat zones** (constant time-per-level for 2–4 levels) after
big unlocks give players room to absorb a new system — use them on purpose.

## The design rule that prevents 40-hour levels

**Decide target hours-per-level per tier FIRST, then derive XP thresholds
from the expected XP-per-hour rate. Never the reverse.**

```
TTL(L) = ΔXP(L) / XPrate(L)        # time-to-level must land on target
ΔXP(L) = target_hours(L) × XPrate(L)
```

Worked sanity table (adapt scalars to the game):

| Band | Target TTL | XPrate | ΔXP |
| --- | --- | --- | --- |
| Tutorial (1–5) | ~10 min | ~1,800/h | 300 |
| Core (6–15) | 30–90 min | ~1,800/h | 900–2,700 |
| Late (16–19) | ~3 h | ~1,800/h | 5,400 |
| Cap push (20) | ~6 h | ~1,800/h | 10,800 |

Then cross-check the **encounters-per-level**: XP-per-encounter × encounters
per hour ≈ XPrate. If a level needs 60 identical fights, the curve is wrong
regardless of what the table says. Map the journey hour-by-hour (hour, level,
zone, activity, expected XP/h, gold/h) before writing code.

## Economy — faucets, sinks, pricing

- **Faucets = 1.1–1.3× sinks per tier.** Slower accumulation feels fair;
  sinks > faucets feels punishing; faucets ≫ sinks makes currency meaningless.
- **Pricing formula:** `price = earnings-per-hour × hours-of-value` — weapons
  1–3 h, consumables a fraction of an hour, major purchases 5–20 h.
- Every currency needs **multiple sinks** (gear, consumables, crafting,
  housing, rerolls). One sink = one balance hole.
- Sell-trash loot is boring loot: common drops feed crafting or salvage;
  fewer drops of higher quality beats floods of vendor junk.

## Loot — variable spice, fixed backbone

- Mix **variable rewards** (drops, chests) with **fixed rewards** (level-ups,
  quest completion, milestones) — the fixed stream prevents dry-streak churn.
- **Pity/dupe protection** on rare pulls: a floor like "guaranteed within
  N kills / pulls".
- Risk must price the reward: a chest behind a boss pays boss prices.
- Seeded RNG (`mulberry32` recipes in `game-math-recipes`) so QA can reproduce
  a drop table.

## Skill trees & unlocks

- Branches must change **how** the player plays, not just bigger numbers
  (new verb > +5% stat).
- One unlock visible in advance ("reach level 8 to see the next") keeps the
  pull; burst unlocks feel chaotic.
- Respec exists (cost-free early, priced late) — mistakes in a 40-hour system
  are design bugs.

## Pack integration

Numbers verified via `build-research` sources and the formulas above;
implementation math follows `game-math-recipes` (seeded RNG, curves) and every
balance claim is proven with tests/reports under `zero-guesswork` (evidence or
silence). Paced
against `game-feel` moment-to-moment rewards and hardened by
`adversarial-review` (min-max the economy before players do). Text on level-ups
and unlocks through `game-humanizer`. Test curves as code: unit-test TTL at
each tier band before shipping.
