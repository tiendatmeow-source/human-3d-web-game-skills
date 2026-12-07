# Trap catalog — 54 failure modes of AI-built games

Format: `ID · trap — DETECTION → FIX`. Verified in real builds; add new
traps with the game they were caught in.

## 1. State & lifecycle (P0 territory)

1. **Restart doesn't reset** — after retry, wave/score/ammo/spawns/enemies/
   camera/audio persist in some field. DETECTION: snapshot `__gameState()`
   at boot vs after restart+3s; diffs = traps. → FIX: one `resetRun()`
   touching EVERY run-scoped field; assert snapshot equality in QA.
2. **Game over mid-transition** — dying during wave-clear banner or pause
   overlay stacks screens. DETECTION: force damage during every banner. →
   FIX: state machine rejects illegal transitions explicitly.
3. **Boot race** — input accepted before init done (click Deploy before
   world loads → crash). DETECTION: spam start on frame 1. → FIX: enable
   input only on `ready` state.
4. **Double-start** — two Deploy taps create two game loops (double speed
   forever). DETECTION: tap twice fast; count `__gameLoops` probe. → FIX:
   idempotent `start()` guard + disable button on first press.
5. **State drift between DOM and engine** — overlay says PAUSED, loop still
   simulating. DETECTION: pause then read `__gameState().state`. → FIX: UI
   derives FROM state, never mutates it alone.
6. **z-index/overlay orphan** — dead screen still intercepting clicks.
   DETECTION: click through every "hidden" overlay. → FIX: `display:none` +
   `pointer-events:none` on hide.

## 2. Input

7. **Double-fire (mouse+touch)** — touch devices emit both pointer and mouse
   events → one tap = two shots. DETECTION: tap on emulated touch; ammo
   decrements 2. → FIX: bind pointer events once, or `preventDefault` on
   touchend, or `pointerType` gate.
8. **Stuck keys** — holding W through alt-tab or pause keeps moving on refocus.
   DETECTION: hold key, blur, refocus, release outside. → FIX: clear input
   map on `blur`/`visibilitychange`/pause.
9. **Look spike** — `movementX/Y` bursts (trackpad, pointer-lock synthetics).
   DETECTION: scripted fast drags; watch pitch clamp. → FIX: per-event clamp.
10. **Lost capture mid-drag** — stick/look dies when finger crosses a
    button. DETECTION: drag across UI. → FIX: `setPointerCapture`, and
    buttons must not steal the stick pointerId.
11. **Button press vs release** — actions on `pointerup` feel laggy and drop
    when finger slides off. DETECTION: press-drag-off-release. → FIX: act on
    `pointerdown`, cancel on `pointercancel`.
12. **Scroll/zoom stealing gestures** — page scrolls under the game on
    mobile. DETECTION: two-finger pinch on game. → FIX: `touch-action:none`,
    `overscroll-behavior:none`, `user-scalable=no`.

## 3. Timers & time

13. **setInterval/setTimeout leak** — restarts stack intervals (speed
    doubles each run). DETECTION: `__leakProbe()` counts after 3 restarts. →
    FIX: rAF-driven time accumulators + dispose lists; no bare intervals.
14. **Tab-sleep dt spike** — returning after 5 min teleports entities
    (dt=300). DETECTION: `document.hidden` then return. → FIX: clamp dt
    (≤ 1/20 s) per frame.
15. **Scaled-timer deadlock** — hit-stop/pause sets timeScale 0, timers
    scheduled on scaled time never resume. DETECTION: hit-stop during every
    ability. → FIX: real-time timers (performance.now deltas) for pauses.
16. **Frame-based logic** — speeds tied to fps (60 vs 144 Hz different
    games). DETECTION: run at 30 fps and 120 fps; compare positions. → FIX:
    multiply everything by dt.
17. **Cooldown clock restarts on reuse** — ability spam resets its own
    cooldown. DETECTION: spam button. → FIX: cooldown = timestamp check.

## 4. Memory & disposal

18. **Event listener accumulation** — each game start adds window listeners.
    DETECTION: probe counter across restarts. → FIX: `dispose()` removes
    every listener; bind via named refs.
19. **GPU leak** — geometries/materials/textures never disposed; VRAM grows
    per restart. DETECTION: `renderer.info.memory` over 5 restarts. → FIX:
    dispose tree on scene teardown.
20. **Particle system runaway** — pooled effects unbounded under spam.
    DETECTION: hold FIRE 60 s; count objects. → FIX: hard caps + oldest-first
    recycle.
21. **Closure captures stale state** — handlers referencing old run's
    player. DETECTION: restart mid-action. → FIX: handlers read via refs
    owned by the current run container.

## 5. Audio

22. **Autoplay rejection unhandled** — `AudioContext` suspended forever in
    some browsers. DETECTION: load with no gesture. → FIX: create/resume on
    first gesture; degrade silently.
23. **Per-frame sound spam** — hit SFX fires every frame of overlap.
    DETECTION: stand in damage zone. → FIX: one-shot per logical event,
    throttle by cooldown.
24. **No audio cleanup** — old run's music keeps playing over restart.
    DETECTION: restart during music. → FIX: stop/duck all buses in `resetRun`.
25. **Mute not persisted / not obeyed by new voices** — DETECTION: mute,
    restart, spawn new sound. → FIX: central gain bus + persisted setting.

## 6. Mobile & resize

26. **Resize without re-layout** — HUD stays at old coordinates.
    DETECTION: resize mid-run. → FIX: CSS-driven layout + resize → renderer
    setSize + camera aspect.
27. **Orientation flip mid-game** — landscape lock failed and rotate breaks
    canvas. DETECTION: rotate while playing. → FIX: resize handler +
    rotate-hint state.
28. **Safe-area cut** — controls under the notch/home indicator.
    DETECTION: device frames with notches. → FIX: `env(safe-area-inset-*)`.
29. **Landscape-only tested, portrait broken** — rotate hint missing or
    unstyled. DETECTION: portrait screenshot. → FIX: `mobile-web-controls`
    fallback.
30. **Tap targets too small / too close** — fingers hit neighbors.
    DETECTION: thumb-arc review. → FIX: ≥84px primary, ≥16px gaps.

## 7. Saves & storage

31. **Corrupt JSON crash** — user-edited/old localStorage kills boot.
    DETECTION: write garbage to the key; reload. → FIX: try/catch + schema
    validation + defaults.
32. **Unversioned schema** — new fields crash old saves. DETECTION: load v1
    data in v2 build. → FIX: versioned migrations.
33. **Quota/unavailable storage** — Safari private mode throws.
    DETECTION: stub storage throwing. → FIX: wrap all access in try/catch.
34. **Best score overwritten by lower score** — DETECTION: score lower than
    best. → FIX: `max()` write.

## 8. Balance & rules

35. **Off-by-one wave** — wave 0 shown; or `3+2w` spawning 1 enemy.
    DETECTION: unit-test wave sizes [1..10]. → FIX: pure functions + tests.
36. **Division by zero** — reload time 0, mag 0, distance 0 normalize.
    DETECTION: property tests with zeros. → FIX: guard denominators.
37. **NaN propagation** — one NaN position freezes/corrupts everything.
    DETECTION: NaN scan of `__gameState` after each grief. → FIX: clamp +
    isFinite asserts on writes.
38. **Infinite economy** — sell price ≥ buy price loop. DETECTION:
    `adversarial-review` speedrunner pass. → FIX: sink/faucet math
    (`progression-systems`).
39. **Enemy stacking at spawn** — all mobs at one point, unkillable mass.
    DETECTION: watch spawn frames. → FIX: spawn scatter + separation.
40. **Difficulty cliff/spike** — win rate drops >40% between waves.
    DETECTION: simulated runs. → FIX: pacing table tuning.

## 9. WebGL & rendering

41. **Context loss unhandled** — GPU reset = black canvas forever.
    DETECTION: `canvas.dispatchEvent('webglcontextlost')`. → FIX: listen +
    restore or honest message.
42. **Draw call explosion** — hundreds of unmerged meshes.
    DETECTION: `renderer.info.render.calls` budget. → FIX: instancing/merge.
43. **Transparent sort artifacts** — particles render behind glass wrongly.
    DETECTION: look through transparent surfaces. → FIX: `depthWrite:false`,
    render order tuning.
44. **Tone-mapping/exposure mismatch** — UI colors differ from design.
    DETECTION: palette screenshot compare. → FIX: `NoToneMapping` for UI
    layers or design in-output color space.
45. **Non-power-of-two texture artifacts** — mipmaps/clamp warnings.
    DETECTION: console warnings. → FIX: POT textures or `generateMipmaps:false`.

## 10. Text & UX

46. **Stale HUD** — ammo/health/score not wired to state. DETECTION: fire
    and watch; compare DOM vs `__gameState`. → FIX: per-frame UI sync.
47. **Dead-end screens** — a screen with no way back. DETECTION: tap every
    path. → FIX: `complete-screen-set` back rules.
48. **Missing loading/ready state** — frozen frame looks like a crash.
    DETECTION: throttle CPU and load. → FIX: loading UI + ready gate.
49. **Text overflow/cutoff at small sizes** — DETECTION: 360px viewport
    screenshot. → FIX: clamp() type, wrapping tests.
50. **Countdown/time text stale** — banners never dismiss. DETECTION: wait
    through each banner. → FIX: real-time scheduled dismissal + state assert.
51. **Low-health communicates nothing** — no vignette/audio/visual.
    DETECTION: drop to 10 HP. → FIX: layered feedback (`game-feel`).
52. **Confirm-less destructive action** — quit mid-run loses progress
    silently. DETECTION: quit at wave 9. → FIX: confirm dialog.
53. **Version string missing** — cannot tell which build is running.
    DETECTION: look at title/credits. → FIX: `?v=` + visible version.
54. **New trap** — <description>: DETECTION: … → FIX: … (append here; the
    catalog grows every war story.)
