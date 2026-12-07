---
license: MIT
name: vfx-effect-systems
description: >
  VFX as systems: pooled particle emitters, GPU instancing for bursts, trails
  and ribbons, effect timelines, layering and budgets, event-driven spawning
  from gameplay signals, and the performance rules that keep effects alive
  under spam. Use when building particle systems, combat effects, explosions,
  magic, weather, or when effects must be event-driven and pooled rather than
  ad hoc.
---

# VFX effect systems — effects are architecture, not one-offs

Every effect in a game is spawned by an event, lives for a budgeted time,
and must never leak. This skill is the system layer; the visual recipes live
in `game-plugin-library` shelf 2.

## The event → effect contract

Gameplay emits signals (`plugins-systems-math` #8): `onHit(pos, normal, type)`,
`onKill(pos)`, `onExplode(pos, radius)`, `onFootstep(pos, surface)`. Effects
SUBSCRIBE; gameplay never constructs particles directly. One signal may fan
out to 3–5 effects (impact = sparks + decal + flash + sound + shake) —
the stacked-feedback rule (`game-feel`).

## Emitter architecture (pooled, always)

```js
class ParticlePool {
  constructor(max, makeParticle) { /* prewarm max, all dead initially */ }
  spawn(props)  { /* take oldest dead or steal oldest alive (cap!) */ }
  update(dt)    { /* integrate alive: pos += vel*dt; vel += g*dt; life -= dt */ }
}
```
- **Hard cap per pool** (200 sparks, 40 smoke, 16 decals…). Cap overflow
  steals oldest — never allocates.
- **InstancedMesh under the hood** for anything > 12 concurrent (one draw
  call per effect type).
- Attributes: position, velocity, life, size, color, rotation — all
  Float32Arrays; `instanceMatrix.needsUpdate` per frame.
- CPU sim for hundreds; GPU sim (shader-driven) only when thousands are
  needed — measure first (`modeling-optimization` budget culture).

## Lifetime & blending rules

- Alpha = `life/maxLife` with ease-out; size grows for smoke, shrinks for
  sparks; color ramps (hot→cool) in shader or per-instance lerp.
- Additive for energy (sparks, fire, magic): `blending: AdditiveBlending,
  depthWrite: false`.
- Alpha for matter (smoke, dust, debris): normal blending, sorted-ish
  (`renderOrder` by distance buckets).
- **Bright→dark trajectory:** bursts start bright/white then darken — the
  readable energy curve.

## Trails & ribbons

Position-history ribbon (ring buffer 16–32 samples) rebuilt as a strip each
frame; width tapers with age; additive. For projectiles/dashes. Fixed-size
buffers only (trap #10 discipline).

## Timelines (choreographed moments)

Big effects (boss spawn, victory) are TIMELINES, not single spawns:
`at(t, fn)` sequences (0ms flash → 80ms shake → 120ms debris burst → 300ms
ring → 500ms dust settle). One clock (real-time), cancellable on state change
(no orphan bursts after restart — dispose on `resetRun`).

## Budgets & verification

| Effect class | Concurrent cap | Draw calls |
| --- | --- | --- |
| Sparks/debris | 200–400 instanced | 1 |
| Smoke/dust | 30–60 | 1 |
| Decals | 24–48 pooled | 1 |
| Fullscreen (flash/vignette) | 1 each | 1 quad |

Verify: spam the trigger 10×/s for 30s while watching `renderer.info.calls`
and frame time (adversarial griefer pass); screenshot each effect at
peak + decay; reduced-motion alternative documented
(`plugins-animation` #45).

## Pack integration

Event hooks from `game-feel`/`plugins-systems-math`; visual recipes shelf 2;
timelines serve `choreography-timeline`; pooling discipline matches
`ai-mistake-traps` #20. Verified `zero-guesswork`: screenshot + numbers.
