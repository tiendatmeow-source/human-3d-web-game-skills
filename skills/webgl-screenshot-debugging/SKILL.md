---
license: MIT
name: webgl-screenshot-debugging
description: >
  Screenshot-first debugging for WebGL and three.js games: the eight classic
  bugs that code review never sees, canvas blankness heuristics, state hooks
  for evidence, and the discipline of reading every frame before trusting it.
  Use when verifying any WebGL/three.js game, when a canvas is blank, dark,
  tiny, or stale, when "it runs but the screen looks wrong", or when building
  the QA loop of a 3D web game.
---

# WebGL screenshot debugging — the screen is the only witness

A WebGL game can run "perfectly" with zero console errors while rendering a
black void. Code reading cannot catch this class of bug; the screenshot can.
Eight real bugs, caught only by looking — the catalog every 3D web game hits:

## The catalog (symptom → cause → fix)

| # | Symptom | Root cause | Fix |
| --- | --- | --- | --- |
| 1 | Canvas totally blank, network 404 | three r167+ splits `three.module.js` → imports `three.core.js`; copying one file 404s and nothing initializes | copy **all** of `node_modules/three/build/*.js`, or bundle with esbuild |
| 2 | Canvas stuck tiny (300×150) | `<canvas>` is a replaced element — `position:fixed; inset:0` does not stretch it | set `width:100%; height:100%` explicitly on the canvas |
| 3 | Title/UI never appears | overlay defaults `display:none` and nothing ever calls show at boot | explicit first `UI.show(...)` in the boot sequence |
| 4 | Scene renders near-black "flat dark" | dark base colors × tone mapping × weak lights — flat blackness is a LIGHTING failure tell, not a mood | light ladder: hemi ≈ 2+, dir ≈ 3+, point w/ decay 2 ≈ 100–160, exposure ≈ 1.2–1.5; verify on screenshot |
| 5 | HUD number frozen ("24/24" forever) | DOM text does not follow game state by itself | wire every dynamic HUD field to a per-frame update |
| 6 | Spawn composition broken (wall in face) | procedural obstacles allowed near player start | carve a safe zone (radius ~5u) around spawn + landmark in the opening view |
| 7 | Camera teleports / looks at sky | `movementX/Y` spikes (trackpads, synthetic pointer-lock events) integrate into huge angles | clamp per-event deltas (±160) before applying look |
| 8 | "GPU stall due to ReadPixels" warnings | the QA harness screenshots the canvas in headless GL — the harness, not the game | isolate + document as harness-induced (zero-guesswork Pillar 4); never "fix" game code for it |

## Evidence instruments (build them before debugging)

- **`window.__gameState()`** — read-only snapshot: state machine name, wave,
  score, health, ammo, player position + look angles, enemies alive/to spawn,
  fps, draw calls. The debugger's single source of truth during playtests.
- **`window.__gameDebug`** — safe mutators/direct handles for the test driver
  (start game, damage player, spawn): test-only surface, documented as such.
- **Non-blank heuristic** — a rendered frame is suspect if `pngBytes` is tiny
  or `uniqueByteValues` is ~1: blank canvas compresses to almost nothing.
  (A healthy 1280×800 frame is typically tens of KB with 200+ unique values.)
- **Real-input driver** — Playwright scripts that click buttons, press keys,
  hold mouse buttons, tap touch targets: proves the wiring, not just the
  render. State reads must come from `__gameState`, not from the DOM.

## Harness artifacts vs real bugs

Headless software GL runs at 3–24 fps — that is the harness, not the game;
watch `drawCalls` (tens = healthy, hundreds = investigate) instead. Pointer
lock, `screen.orientation.lock`, and autoplay audio all behave differently
headless: wrap in try/catch, assert *graceful degradation*, and compare
against a real screenshot rather than a headless pixel-perfect expectation.

## The discipline

1. Screenshot at fixed checkpoints: boot, first frame of play, mid-combat,
   game over. Both desktop and mobile viewports.
2. **Read every screenshot before trusting anything** (this rule alone caught
   bugs 2, 4, 6 in real builds). Reading means looking: composition, lighting,
   HUD values, missing UI.
3. Fix on sight, re-shoot, re-read. A fix is not a fix until the next
   screenshot shows it.
4. Only then write the report.

## Pack integration

The muscle of `zero-guesswork`'s verify loop (uses its
`scripts/verify_game.mjs`), fed by `quality-first` (read the screenshot even
when the log is clean) and `build-research` (bug #1-class facts get checked
against the installed three.js). For mobile frames see `mobile-web-controls`;
for production artifacts run this against the built file per
`single-file-html-build`.
