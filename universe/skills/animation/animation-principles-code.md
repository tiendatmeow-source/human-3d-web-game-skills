---
license: MIT
name: animation-principles-code
description: >
  The 12 animation principles translated into code parameters: squash and
  stretch ratios, anticipation timings, follow-through springs, slow-in/out
  easings, arcs, staging and secondary action — every principle as numbers a
  tween or procedural system can execute. Use when animating anything in
  code, when motion "feels stiff or robotic", when tuning tweens/springs, or
  when game animation must look hand-animated.
---

# Animation principles as code — 12 rules, 12 parameter sets

Motion written by engineers drifts robotic because principles live as
feelings instead of numbers. Here each principle IS a parameter recipe.

## The principle → parameter table

| Principle | Code form | Numbers |
| --- | --- | --- |
| 1. Squash & stretch | scale along motion axis | 10–20% deformation, 2–4 frames, ease-out recovery |
| 2. Anticipation | wind-up before action | 200–400ms opposite motion, smaller than the action (1/3) |
| 3. Staging | one focal action per screen moment | silence other motion (amp × 0.3) during hero beats |
| 4. Straight-ahead vs pose | procedural (continuous) vs key poses | procedural for physics; pose-to-pose for character beats |
| 5. Follow-through / overlap | spring chains on appendages | stiff 100–200, damp 10–20, delay 0–80ms per joint |
| 6. Slow-in / slow-out | easing everywhere | easeOutCubic default; easeOutBack for pops; NEVER linear on visible motion |
| 7. Arcs | paths curved, not straight | quadratic bezier or sine offsets along motion |
| 8. Secondary action | layered idle/loops | breathing 0.25Hz ±1.5%, blink 2.5–6s |
| 9. Timing = weight | duration by mass | heavy 500–900ms, medium 250–450ms, light/UI 120–220ms |
| 10. Exaggeration | brief overshoot | 6–15% overshoot, one bounce max (easeOutBack) |
| 11. Solid drawing | 3D consistency | motion keeps volume (scale axes compensate: squashY ⇒ stretchXZ) |
| 12. Appeal | silhouette + rhythm | clear silhouettes per key pose; motion has a readable beat |

## The two laws that prevent 90% of stiff motion

1. **Everything eases.** Any visible property change routes through an
   easing function or spring. Linear motion is a defect except for constant
   machines (conveyors — and even those get micro-jitter).
2. **Everything returns to rest.** Overshoot, squash, shake settle within
   their duration. Permanent deformation is a bug (juice is transient).

## Springs vs tweens (pick deliberately)

- **Tween** (eased duration): UI, scripted moves, anything with a known end.
- **Spring** (stiff/damp): reactive motion (hit reactions, follow-through,
  camera recovery) — duration is emergent, feels physical.
  Integration: `v += (target-x)*stiff*dt; v *= Math.exp(-damp*dt); x += v*dt`.
- **Sine/noise** (continuous): idle life, wind, breathing — amplitudes tiny
  (1–3% of the object).

## Weight cheat-sheet

| Mass | Duration | Ease | Extra |
| --- | --- | --- | --- |
| Paper/dust | 800–1500ms | easeOutSine | drift arcs |
| UI/small prop | 120–220ms | easeOutCubic/Back | slight overshoot |
| Character limb | 250–450ms | easeInOutCubic | follow-through 2 joints |
| Heavy object/door | 500–900ms | easeInOutQuad | settle thud + dust |

## Pack integration

Numbers feed `game-feel` (juice tiers) and `game-plugin-library` shelf 7;
springs/verlet implementations live in `procedural-animation`; tween systems
in `plugins-systems-math` #11–13. Every animated claim verified by
`zero-guesswork` screenshots/GIF-by-frames — motion is read like visuals.
