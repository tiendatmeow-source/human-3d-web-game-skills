# Shelf 5 — Mechanics & game-feel plugins (45)

### 1. coyote-time — jump allowed ≤120ms after leaving ground. `if (t - groundedAt < 0.12) jumpOk`.
### 2. jump-buffer — press jump ≤120ms before landing → auto-jump on touchdown.
### 3. variable-jump — release early cuts upward velocity ×0.45 (short hop vs full hop).
### 4. squash-stretch — scale 1±(0.1–0.2) along motion axis, 2–4 frames, ease back (the life primitive).
### 5. apex-float — reduced gravity (×0.6) near jump apex (|vy| < threshold) — feels great, invisible.
### 6. ledge-grab — coyote window at ledges + mantle tween (0.25s) when forward+blocked+low velocity.
### 7. dash — burst velocity with cooldown; i-frames 120ms option; afterimages (shelf-2 #11); input buffer.
### 8. dodge-roll — 0.4s curve motion (bezier), i-frames 250ms, stand-up lock 150ms.
### 9. slide — crouch + speed boost decaying over 0.8s, FOV +6, camera tilt 4°.
### 10. sprint-fov — from camera shelf #35; stamina optional (drain 20/s, regen 12/s after 1s idle).
### 11. recoil-pattern — per-weapon kick pattern array (vertical+horizontal), reset after 0.35s no-fire.
### 12. spread-accuracy — cone angle grows with fire rate/movement, recovers exp(-k*dt); crosshair reflects it.
### 13. hitscan-fire — ray from camera with spread cone; impact fx + tracer + hitmarker (all pooled).
### 14. projectile-arc — ballistic with gravity, swept collision (math shelf #23), bounce count.
### 15. headshot-flag — hit capsule top region → damage ×2 + distinct sound + red hitmarker.
### 16. damage-numbers-crit — crits: scale 1.6, arc trajectory, accent color (UI shelf #9).
### 17. hit-stop — shelf-2 #13; here the RULE: trigger once per impact, scaled to damage tier.
### 18. knockback — impulse along hit vector `k / (1 + mass)`, vertical pop for heavies; decays with friction.
### 19. hit-react-flash — mesh emissive white 80ms on damage (material clone or uniform).
### 20. enemy-telegraph — pre-attack pose/color/sound ≥400ms (per `boss-encounter-design` table).
### 21. stagger-meter — accumulate stagger on hits; proc = stagger state 1.2s (mini-stun, distinct anim).
### 22. wave-spawner — `count = base + perWave*wave`, spawn interval eased, maxAlive cap, seeded spawn points.
### 23. spawn-wave-banner — "WAVE 2 · 6 INCOMING" toast + countdown ticks before wave active.
### 24. wave-clear-breath — 3s calm between waves: heal +25, banner "Gate secure · wave 3 in 3", music duck.
### 25. enemy-pool — fixed pool (e.g. 44) with alive/toSpawn counters; reuse meshes (perf + stability).
### 26. enemy-seek — seek + separation steering (math #27/28); stop radius around player (attack range).
### 27. enemy-attack-timer — telegraph → damage window → recovery; interruptible by stagger.
### 28. aggro-switch — distance + LOS + damage-taken priority for target selection.
### 29. loot-drop — weighted table + pity (math #3/4); drop lands visibly, magnet radius 2u.
### 30. pickup-magnet — items drift toward player within radius, collect on touch, +floating text.
### 31. xp-orb — orbs fly to XP bar position (world→screen tween) — connects kill to progression visually.
### 32. level-up-burst — full heal option + banner + arena reaction (light pulse 300ms) + chime.
### 33. combo-counter — kills within 3s window increment; UI toast at 5/10/25 with distinct stingers.
### 34. rage-ult — meter fills on damage dealt/dealt-taken; ult = slow-mo 2s + FOV punch + timeScale 0.4.
### 35. interact-prompt — proximity + LOS → outline highlight + "Hold E" prompt with radial fill.
### 36. hold-to-charge — charge bar 0–1 over 1s; release = power ∝ charge; cancel on damage.
### 37. physics-prop — kickable small props (mass 0.2–2): impulse on touch, sleep thresholds.
### 38. breakable — 2-stage mesh (intact → debris pool + sound + decal), hp per stage.
### 39. trap-hazard — damage volume with telegraph cycle (safe 2s → warn 1s → active 1.5s), visual state machine.
### 40. checkpoint — trigger volume saves run state snapshot (restore = full state copy).
### 41. door-gate — requires N kills/key; opening tween 1.2s + light change (world answers "where next").
### 42. arena-lock — boss fight: barriers rise at triggers, clear on victory; enemy containment.
### 43. slow-mo-timer — real-time scaled timeScale with UI unaffected (UI on real clock); auto-restore.
### 44. death-cam — camera shelf #41; stats panel slides in at +2s; retry prominent.
### 45. new-best-flag — when run beats best: gold "NEW BEST" ribbon on game over, persisted.

⚠ Feel rules: every mechanic = 2–4 stacked responses within ~100ms (`game-feel`); buffer
windows 100–150ms; i-frames explicit and generous on the generous side; all timers real-time safe.
