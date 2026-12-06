---
license: MIT
name: game-math-recipes
description: >
  The 25 math recipes game code gets wrong: easing/lerp with frame-rate independence,
  spring damping, camera lag and trauma shake with decay, bobbing and breathing
  motion, seeded jitter and weighted random, object pooling indices, wrapping and
  shortest-angle interpolation, spawn curves, cooldown timers, and damage falloff.
  Copy-ready TypeScript formulas with the traps called out. Use whenever writing
  motion, timing, randomness, camera, spawning, or numeric gameplay code — or when
  something "feels off" and the cause is probably math.
---

# Game Math Recipes — the formulas, with the traps named

Most "gameplay bugs" are math bugs: frame-rate-dependent lerp, angle wraps that
spin the long way, shake that never decays, random that repeats. This skill is the
correct, copy-ready versions. Deep catalog: `references/formula-catalog.md`.

## The five that bite every project

**1. Never lerp toward a target per-frame with a raw factor** (frame-rate dependent!):
```ts
// WRONG at 144Hz: pos += (target - pos) * 0.1;        // speed varies with fps
// RIGHT: frame-rate independent damping (Freya Holmér's formula):
pos += (target - pos) * (1 - Math.exp(-sharpness * dt));
```

**2. Angle interpolation takes the SHORT way around:**
```ts
function lerpAngle(a: number, b: number, t: number) {
  const d = ((b - a + Math.PI) % (Math.PI * 2)) - Math.PI; // wrap to [-π, π]
  return a + d * t;
}
```

**3. Trauma shake: square the value, decay toward zero** (feels right; linear doesn't):
```ts
trauma = Math.max(0, trauma - dt * decayRate);     // decayRate ≈ 1.5–2.5
const shake = trauma * trauma;                      // quadratic = perceptually linear
camera.position.x = baseX + noise(seed, time) * maxOffset * shake;
```

**4. Seeded random — never `Math.random()` for level content** (reproducibility):
```ts
function mulberry32(seed: number) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0;
  let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
  return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const rand = mulberry32(1234);                     // same level every run
```

**5. Delta-time clamping** (tab-switch physics explosions):
```ts
const dt = Math.min((now - last) / 1000, 1 / 20);  // clamp huge gaps to 50ms
```

## Rule of thumb

- **Motion** is exp-damping or springs (never raw lerp with dt).
- **Timing** uses seconds + accumulators (never frame counts).
- **Randomness** for content = seeded; for feel (jitter) = unseeded is fine.
- **Anything that repeats** = pooled or instanced (index math in the catalog).
- **Numbers players see** live in the config block (game-router rule).

Full formulas — pooling indices, weighted tables, spawn curves with pity timers,
falloff damage, coyote/buffer windows, sine bobbing, breathing FOV, radial menus,
grid math, easing catalog — in `references/formula-catalog.md`.

## Pack integration (human-3d-web-game-skills v4)
- This skill is the numerics layer under gameplay, camera, feel, and procedural work. `game-router` loads it whenever code moves things, times things, or randomizes things — and whenever something "feels off" and math is the prime suspect.
- Its formulas implement `zero-guesswork`'s "no guessing" rule for math: copy the verified formula (frame-rate independent damping, angle wrap, seeded RNG, dt clamp) instead of recalling one from memory.
- Movement/feel results still pass `game-feel` and `human-game-craft` (linear motion is an AI-game tell; this skill is where the fix lives).
