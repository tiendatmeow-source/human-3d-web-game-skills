---
license: MIT
name: procedural-animation
description: >
  Procedural animation systems: hit reactions first, two-bone IK and FABRIK
  solvers, foot placement with plant phases and pelvis adjustment, aim IK,
  spring-chain secondary motion, Verlet cloth, and velocity-driven lean —
  layered over keyframes, computed at runtime. Use when characters must react
  to the world, feet slide or float, capes/hair/tails need physics, aim must
  track targets, or when animation needs runtime adaptation.
---

# Procedural animation — computed motion, layered over clips

Procedural animation ADJUSTS poses at runtime (IK, springs, physics) on top
of keyframe clips. Entry order matters: the classic mistake is starting with
foot IK (hard); the classic win is starting with hit-reacts (small, visible).

## Entry ladder (do them in this order)

1. **Hit-reacts** (start here) — additive pose toward the hit vector on head
   and arms: `additive.rotation += hitDir * force * decay(t)`, decay 300ms.
   No terrain, no chains — immediate believability.
2. **Aim/look IK** — head+spine slerp toward target: distribute rotation
   (spine 30%, neck 30%, head 40%), clamp yaw ±70°, pitch ±30°.
3. **Secondary motion** — spring chains (below).
4. **Two-bone IK** — limbs reaching (hands to grips, holds).
5. **Foot placement IK** (hardest — last).

## Two-bone IK (law of cosines — closed form)

Given bones L1, L2 and target distance d: `cosA = (L1² + d² − L2²)/(2·L1·d)`
gives the shoulder/hip angle; elbow/knee from the triangle. Pole vector
defines the bend plane (knees forward). Solve in 3 lines of trig; clamp d to
|L1−L2|+ε…L1+L2−ε (reach limits).

## FABRIK (chains > 2 bones — tails, tentacles, ropes)

Forward-And-Backward Reaching IK: iterate toward target along the chain, then
back along constraints; **5–10 iterations** converge for game use. Joint
limits = angle clamp per iteration. Implementable in ~30 lines of JS.

## Foot placement IK (the full recipe)

1. Raycast down from each foot's FK position → ground point + normal.
2. IK target = ground point; solve the leg (two-bone).
3. **Pelvis drops** by the lowest foot offset (both feet reach their ground).
4. Foot rotation aligns to normal, **clamped to 35–40°** (ankle realism).
5. **Plant phases kill sliding:** apply IK offsets at foot-plant, HOLD until
   lift (gated by animation events/contact state). Blending weight 0→1 over
   150ms avoids pops.

## Secondary motion (springs & Verlet)

- **Spring chain** (hair, tails, pouches, antennae): points follow parents
  with `v += (restPos − p)·stiff·dt + gravity·dt; v *= exp(−damp·dt); p += v·dt`.
  Stiff 100–300 (floppy→rigid), damp 8–20. **< 10 lines per chain**; a ponytail
  (5 pts) + cape (8 pts) costs nothing and reads everywhere.
- **Body collision:** sphere push-out vs body colliders (cape over shoulders,
  hair beside head).
- **Verlet cloth** (capes, banners): points store prev position; integrate,
  then enforce distance constraints 2–4 iterations. Unconditionally stable —
  ropes/chains never explode.

## Velocity-driven body

Lean into turns: `roll = clamp(angularVel × k, −12°, 12°)` spring-recovered.
Procedural noise (0.5Hz + 2Hz, tiny amp) on idle for handheld life. Speed
lean for acceleration: pitch = clamp(ax × 0.02, −6°, 4°).

## Rules

- Procedural layers run AFTER mixer.update, as ADDITIVE offsets — never
  replace the clip's base pose.
- Every solver has an enable weight (0–1) for crossfades.
- Perf: solvers on visible characters only; LOD2+ gets springs only.
- Test each layer solo (one-button test, `animation-principles-code`).

## Pack integration

Layers over `skeletal-animation-threejs`; springs follow
`animation-principles-code` numbers; implementations in plugins shelf 7
(#13–25). Verified `zero-guesswork`: screenshots at plant phase, mid-turn,
mid-hit; sliders prove clamps.
