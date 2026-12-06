# Formula catalog — copy-ready, trap-annotated

TS-ish pseudocode; all time values in seconds. Verified formulas — prefer these
over recalled ones (zero-guesswork Pillar 1).

## Easing (over t in [0,1])
```ts
const easeOutCubic = (t: number) => 1 - Math.pow(1 - t, 3);       // settle
const easeInCubic  = (t: number) => t * t * t;                     // wind-up
const easeInOutCubic = (t: number) => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2;
const easeOutBack = (t: number) => { const c = 1.70158; return 1 + (c+1)*Math.pow(t-1,3) + c*Math.pow(t-1,2); }; // overshoot "pop"
const easeOutElastic = (t: number) => t === 0 ? 0 : t === 1 ? 1 :
  Math.pow(2, -10*t) * Math.sin((t*10 - .75) * (2*Math.PI/3)) + 1; // rare; reserve for coins
```
Trap: `easeOutBack` overshoots past 1 — never use for health bars or clamped values.

## Frame-rate independent damping & springs
```ts
// damping toward target (sharpness: 5=soft, 20=snappy)
pos += (target - pos) * (1 - Math.exp(-sharpness * dt));

// critically damped spring (smooth, no overshoot)
const omega = 2 / smoothTime, x = omega * dt;
const exp = 1 / (1 + x + 0.48*x*x + 0.235*x*x*x);
vel += (target - pos) * omega * omega * dt;
vel *= exp; pos += vel * dt;
```

## Camera
```ts
// lag follow: keep distance, smooth position (use damping above per axis)
// FOV breathing: fov = baseFov + Math.sin(time * 0.5) * 1.5;  (subtle: ±1–2°)
// landing dip: offset y = -dip * easeOutCubic(min(1, tSinceLand / 0.25)) then recover
// trauma shake (see SKILL.md #3) — decays; square the trauma; noise-based offsets
function noise1(seed: number, t: number) { const i = Math.floor(t), f = t - i;
  const h = (n: number) => { const s = Math.sin(n * 127.1 + seed) * 43758.5453; return s - Math.floor(s); };
  return h(i) * (1 - f) + h(i + 1) * f; } // smooth 1D value noise
```

## Bobbing & breathing motion
```ts
bobY = Math.sin(time * bobSpeed) * bobAmp;           // walk: bobSpeed ≈ 2*stepRate*Math.PI
swayX = Math.sin(time * swaySpeed) * swayAmp;         // idle sway: slow (0.5–1.5)
squash = 1 + Math.sin(time * 2) * 0.02;              // breathing scale: ±2% max
```
Trap: anchor bobbing to *distance traveled*, not time, for footsteps (a standing
character must not bob).

## Randomness
```ts
// mulberry32 (SKILL.md #4). Weighted table:
function pickWeighted<T>(items: {w: number, v: T}[], rand: () => number): T {
  const total = items.reduce((s, i) => s + i.w, 0); let r = rand() * total;
  for (const i of items) { r -= i.w; if (r <= 0) return i.v; } return items[items.length-1].v; }
// Pity timer (guarantee rare drop by attempt N):
// effectiveW = baseW * (1 + Math.max(0, attempts - pityStart) * pityScale)
// jitter placement: x = baseX + (rand() - .5) * spreadX; rotY = (rand() - .5) * spreadRot
```

## Object pooling (index math)
```ts
// ring buffer pool of size N
const obj = pool[next]; next = (next + 1) % N;
// grid index: idx = y * cols + x;  x = idx % cols;  y = Math.floor(idx / cols);
// cooldown: ready = (now - lastUsed) >= cooldown;  charge: 0..1 = (now - start) / duration
```

## Spawn curves & difficulty
```ts
// linear ramp with cap: value = min(cap, base + rate * elapsed)
// exponential pressure: value = base * Math.pow(growth, elapsed / step)
// spawn interval shrinks smoothly: interval = max(minI, startI * Math.pow(decay, wave))
// fair spawns: guarantee a gap every k rows (see genres skills), never all-blocked rows
```

## Damage & stats
```ts
// quadratic falloff: dmg = maxDmg * Math.pow(1 - clamp01(dist / maxDist), 2)
// diminishing returns (armor): red = dmg * (1 - armor / (armor + k))   // k: half-value const
// crit with bad-luck protection: chance = base + missedCrits * bonusPerMiss (reset on crit)
```

## Grid & wrap
```ts
// shortest distance on a wrap-around axis (lanes, torus worlds):
let d = ((b - a + period/2) % period + period) % period - period/2;
// snap to grid: Math.round(v / cell) * cell
// chebyshev vs manhattan distance: king-move vs rook-move adjacency — pick one and be consistent
```

## Cooldown & input windows
```ts
// coyote time: groundedGrace = 0.1s after leaving ground
// jump buffer: jumpPressedAt stored; allow jump if (now - jumpPressedAt) < 0.12 AND canJump
// double-tap detect: if (now - lastTap < 0.28) onDoubleTap();
```

## Anti-patterns (math)
- `setInterval` for game timing → use the game loop + accumulators.
- `+= 1` per frame → `+= speed * dt`.
- `Math.random()` in level generation → seeded RNG.
- Unbounded arrays of dead entities → pooling + swap-remove.
- Comparing floats with `==` → `Math.abs(a - b) < epsilon` (epsilon ≈ 1e-6).
