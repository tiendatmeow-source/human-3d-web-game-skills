# Shelf 4 — Systems & math plugins (45)

### 1. mulberry32 — seeded RNG: `t += 0x6D2B79F5; r = imul(t^t>>>15, 1|t); r ^= r + imul(r^r>>>7, 61|r); return ((r^r>>>14)>>>0)/4294967296`.
### 2. rng-helpers — `range(a,b)`, `int(a,b)`, `pick(arr)`, `chance(p)`, `shuffle(arr)` on one seeded stream.
### 3. weighted-pick — `items[...]` by weight table (loot rolls). Cumulative + binary search.
### 4. pity-counter — guarantee within N: `if (rolls >= N) force; reset on hit`.
### 5. dice-roller — xdy+z parser (2d6+1) with seeded source (RPG damage).
### 6. object-pool — generic pool: `acquire()` / `release()` / `prewarm(n)`; cap + oldest-recycle.
### 7. event-bus — `on/off/emit` with namespaced keys + dispose-all per run (leak trap #18).
### 8. signal-lite — typed events for gameplay hooks (onHit, onKill, onWaveClear) — juice attaches here.
### 9. state-machine — enum states + `can[a][b]` transition table; illegal transitions throw in dev.
### 10. state-stack — push/pop for pause-over-play overlays (UI states over gameplay state).
### 11. tween-lib — `tween(obj, to, {ms, ease, onUpdate})` with real-time clock; shared ticker; kill-on-dispose.
### 12. easings — easeOutCubic `1-(1-t)³`, easeInOutQuad, easeOutBack `1+2.7(t-1)³+1.7(t-1)²`, easeOutElastic.
### 13. spring-damper — `v += (target-x)*stiff*dt; v *= exp(-damp*dt); x += v*dt` (dt-correct!).
### 14. exp-smooth — `x += (target-x)*(1-exp(-k*dt))` — THE smoothing primitive (camera, HUD values).
### 15. cooldown-map — `readyAt` timestamps per ability id; `isReady(id)`, `trigger(id)`.
### 16. statemachine-timer — scheduled transitions (wave countdown) on real time, cancellable.
### 17. fixed-step — accumulator loop: `acc += dt; while(acc >= step){update(step); acc -= step}` step=1/60.
### 18. dt-clamp — `dt = Math.min(raw, 0.05)` + tab-sleep guard (trap #14).
### 19. fps-meter — rolling average (30 frames) + worst-frame tracker for perf reports.
### 20. spatial-hash — uniform grid for neighbor queries (separation, pickups): cell = 2×query radius.
### 21. quadtree-lite — insert/query for large sparse maps; rebalance every N frames.
### 22. bvh-raycast-helper — build once on static world; raycast against BVH not mesh list.
### 23. aabb-sweep — swept-AABB move for fast projectiles (no tunneling).
### 24. capsule-vs-box — player capsule resolution with depenetration vector.
### 25. nav-grid — A* on grid with binary heap; smoothed path (string-pulling).
### 26. flow-field — BFS field from goal for crowd movement (many enemies, one target).
### 27. steering-seek — `steer = normalize(target-pos)*maxSpeed - vel`, clamp force (with separation).
### 28. flock-separation — neighbor repulsion ∝ 1/d² from spatial hash.
### 29. los-check — segment vs occluders; used by AI and audio occlusion.
### 30. curve-lib — Catmull-Rom spline sample + arc-length reparameterization (paths, camera rails).
### 31. bezier-3 — cubic bezier + tangent (projectile arcs, skill shots).
### 32. noise-perlin — 2D/3D gradient noise (jitter, terrain, shake); seeded permutation table.
### 33. fbm — fractal Brownian motion (3 octaves default) for terrain/clouds/wear masks.
### 34. remap — `v = (v-inMin)/(inMax-inMin)*(outMax-outMin)+outMin` + clamp variant.
### 35. clamp-lerp-angle — shortest-path angle lerp (yaw damping without wrap bugs).
### 36. world-screen — project/unproject helpers with viewport clamp (damage numbers, markers).
### 37. save-schema — `{v: version, data}` with `migrate(json)` chain + try/catch defaults (traps #31/32).
### 38. local-storage-safe — try/catch wrapper: get/set/remove/JSON with quota + private-mode resilience.
### 39. settings-store — typed settings (sliders 0–1, enums) + change signals + persistence.
### 40. run-stats — kills, shotsFired, shotsHit, accuracy, timeMs, damageTaken — the result-screen feed.
### 41. best-score — `max()` update + localStorage + "NEW BEST" flag query.
### 42. frame-budget — per-system timing probe (performance.now spans) logged to console table in dev.
### 43. assert-invariants — dev-mode `debug.assert(ammo>=0 && isFinite(x))` hot paths (trap #37).
### 44. dispose-bag — collect `() => void` disposers; `bag.dispose()` on teardown (trap #18/19).
### 45. platform-detect — `pointerCoarse = matchMedia('(pointer: coarse)').matches`, touch points, orientation — drives control contracts.

⚠ Math rules: angles in radians internally; all smoothing dt-based; seeded RNG only
for world generation (gameplay crits may use Math.random unless reproducibility is needed).
