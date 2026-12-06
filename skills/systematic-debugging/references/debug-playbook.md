# Debug playbook — instruments, patterns, and worked examples

## Instruments to build once per game (10 minutes, saves hours)

```js
// 1. State hook (the single most useful game debug tool)
window.__gameState = () => ({
  score, state: game.state, player: { x: player.position.x, y: player.position.y,
  grounded: player.grounded }, enemies: enemies.length, poolNext, fps: Math.round(1/dtAvg),
});
// Playwright/verify_game can then assert on TEXT, not screenshots alone.

// 2. Watchdog for runaway loops/growth
setInterval(() => console.table({ children: scene.children.length,
  geometries: renderer.info.memory.geometries, textures: renderer.info.memory.textures,
  calls: renderer.info.render.calls }), 5000);

// 3. Time-dilation flag (slow the game to see bugs)
const TIME_SCALE = new URLSearchParams(location.search).get('slow') ? 0.2 : 1;
```

## Worked example (the protocol in 8 lines)

Symptom: "player sometimes falls through the floor after landing hard."
1. Repro: hold jump from max height on the stairs, ~30% of attempts at 144Hz.
2. Evidence: no errors; state hook shows `grounded=false` for one frame after impact.
3. Localize: fails more at high fps → suspect frame-rate-dependent math.
4. Hypotheses: (a) dt-dependent lerp moves player > step height in one frame;
   (b) raycast misses between frames; (c) collider tunneling.
5. Test (a) first: log `dy` per frame during fall — spike to 0.4m at 144Hz. Confirmed.
6. Fix cause: clamp per-frame movement + sweep test (not "increase floor thickness").
7. Guard: add the state-hook assertion (`grounded` true within 100ms of landing) to
   the Playwright suite.
8. Message: "fix tunneling on hard land: sweep test + dt clamp (repro at 144Hz)."

## Common bug → first probe table
| Symptom | First probe |
| --- | --- |
| Object invisible | Is it in the frustum? material side? scale 0? layers mask? |
| Flickering surfaces | z-fighting: compare camera near/far, coplanar faces |
| Tint wrong after texture | colorSpace missing on the texture (sRGB) |
| Works in Chrome, not Safari | float textures, audio autoplay, `backdrop-filter`, viewport units |
| Random crash on mobile | memory (dispose audit), DPR, thermal, WebGL context loss handler |
| Input double-fires | mouse + pointer events both bound; touch generates both |
| Save corrupts | JSON round-trip test; version field missing; NaN in state |
| Stutter every N seconds | GC from per-frame allocation (perf panel: look for sawtooth memory) |

## Bisect recipes

```bash
# regression across commits (repro script exits 0 = good):
git bisect start HEAD <known-good>
git bisect run ./repro.sh          # mechanical, no thinking required

# bisect the render stack: disable passes/materials one at a time via a debug menu
# bisect the state: dump __gameState() to a log each 100ms, diff good vs bad runs
```

## When you are stuck (escalation ladder)
1. Repro smaller (cut everything not needed).
2. Explain the bug out loud to the project note — the gap in the explanation is the bug.
3. Rubber-duck in writing; list what you KNOW vs what you ASSUME; test assumptions.
4. Search upstream issues (three.js forum/GitHub) with the exact error text.
5. Rebuild the feature minimal (new branch) — the rewrite often takes less time than
   the hunt, and the diff between versions reveals the cause.
6. Ask the user with your hypothesis list and the repro attached.
