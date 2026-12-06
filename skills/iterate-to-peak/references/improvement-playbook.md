# Improvement playbook — from score gap to proven moves

One dimension per iteration. Moves are ordered by points-per-effort within each
gap band. Verify each move with the zero-guesswork loop before re-scoring.

## D1 Gameplay (when 3–6)
- Tuning table first: put every number in one config; adjust one knob per playtest.
- Fix the first 60 seconds and the first death — they define perceived fairness.
- Add input buffering + coyote time (platformers), spawn guarantees (roguelikes),
  readable threat telegraphs (all genres).
- Cut or defer any system not serving the core verb.

## D2 Visuals (when 3–6)
- Palette + material language first (human-game-craft canvas) — cheapest big jump.
- ACES tone mapping + HDR environment + one key light with real shadows.
- Fog with color script; background depth (parallax/gradient dome).
- Variation pass: seeded jitter, 3–5 asset variants (kills the AI look).
- Then: bloom on emissives only, vignette 10–15%, subtle grain.

## D3 Feel (when 3–6)
- Easing everywhere (overshoot=pop, ease-out=settle); ban linear tweens.
- game-feel pass: hit-stop + shake on impact, squash/stretch on jump/land.
- Camera lag + landing dip + impact push.
- Anticipate → act → recover on attacks and interactions.

## D4 Audio (when 3–6)
- webaudio-sfx skill: procedural SFX for jump/coin/hit (zero assets).
- Layer 3 sounds on big impacts only; silence before set-pieces.
- Volume buses (master/music/sfx) + persistent mute + autoplay-safe unlock.

## D5 Text (when 3–6)
- Full string sweep via game-humanizer + strings_extract.py registry.
- Kill placeholders (grep TODO/lorem/"Item Name"); one terminology set.
- Concrete detail on items/quests; tutorial ≤12 words at moment of need.

## D6 UX (when 3–6)
- State matrix per control (default/hover/focus/disabled/loading/error/empty).
- Mobile: 44px targets, safe areas, portrait FOV, no page scroll while playing.
- Focus-visible rings, contrast ≥4.5:1, prefers-reduced-motion.
- Pause on tab hidden; settings persist; restart truly clean.

## D7 Perf (when 3–6)
- Measure first (threejs-debug-profiler / browser perf panel): draw calls, memory.
- pixelRatio cap 2; instancing/pooling; dispose audit; texture compression.
- Kill per-frame allocations; clamp delta; shadow map size sane.
- Re-measure on a mobile viewport — numbers, not vibes.

## D8 Code & content (when 3–6)
- One config block; extract magic numbers; name modules after verbs.
- Dispose/lifecycle audit (zero-guesswork checklist); add the missing edge cases.
- Content: 2–3 more levels/variants using the existing pipeline (depth over breadth).

## Crossing 6→8 (any dimension)
The jump from "good" to "great" is intent + consistency: re-run the human layer
(Human Review, text score), re-run the verify loop on every viewport, and cut one
weak element instead of adding two new ones. Restraint is the 8→9 ingredient.

## 8→10 caution
Only chase 9–10 when the user asks and the budget allows. Beyond 8, each point
costs double; the plateau rules exist so you spend the budget where players feel it.
