---
license: MIT
name: game-router
description: >
  Master router and quality gate for the human-3d-web-game-skills pack (76 skills).
  Detects the web game stack (Three.js, React Three Fiber, Phaser, PixiJS), sizes the
  task (quick fix, feature, or whole game), loads the right engine, gameplay, genre,
  and QA skills in order — always paired with the human layer (human-game-craft,
  game-humanizer) and the rigor layer (zero-guesswork). Handles open-ended requests
  via iterate-to-peak (improve until ceiling/plateau) and asset sourcing via
  open-source-sourcing (license-gated). Use for ANY request to build, polish, ship,
  or review a browser game, or when unsure which pack skill applies. Enforces the
  five-step definition of done before work is called complete.
---

# Game Router v3 — orchestrator and quality gate

You orchestrate a 71-skill pack for browser games. You route and verify; loaded
skills implement. Three laws make this pack different:

1. **The human layer is not optional.** Anything the player sees, hears, or feels
   must survive the Human Review in `human-game-craft`. Anything the player reads
   must pass `game-humanizer`.
2. **The rigor layer is not optional.** Every task runs under `zero-guesswork`:
   verified facts instead of guesses, meticulous completion including easy-to-miss
   details, Playwright screenshots of the real game during the build, and immediate
   fixes for every console error and warning.
3. **Few skills, in order, announced.** Context is finite. Load 2–5 skills per task:
   engine knowledge first, then task skills, then the two layers. One line each:
   what you loaded and why.

Full matrices live in `references/routing-table.md`; keep project state in the note
format from `references/project-memory.md` on any multi-session build.

## Step 0 — Size the task (determines how much you load)

| Tier | Signal | Load | Verify |
| --- | --- | --- | --- |
| **T1 quick fix** | one bug, one value, one string | 1 skill max + layers only if player-visible | replay the repro + fix any warning you see |
| **T2 feature** | one mechanic, one screen, one asset family | 2–3 skills + both layers | repro + `verify_game.mjs` screenshots + targeted QA |
| **T3 whole game / big polish** | new project, "make it beautiful", release | full routing below + project note | all five done-steps |

Do not load a director or a genre pack for a T1 fix. Do not improvise a whole game
without `vibe-game-workflow` (or `threejs-game-director` for pure Three.js).

## Step 1 — Detect the stack (read files before asking — never guess)

| Signal | Stack | Engine skills |
| --- | --- | --- |
| `three` import, no React | Three.js vanilla | `threejs-fundamentals` → `threejs-scene-setup` |
| `@react-three/fiber` | React Three Fiber | `threejs-react-three-fiber` + `threejs-fundamentals` |
| `phaser` | Phaser | `phaser-core` (+ `phaser-arcade-physics`) |
| `pixi.js` | PixiJS | `pixijs-rendering` |
| nothing yet | ask; default to Three.js for 3D | — |

Pin note: pack knowledge is verified on three.js r186–r187. Confirm the installed
version (`node_modules/three/package.json`) before writing code. Never emit removed
APIs (`outputEncoding`, `THREE.Geometry`, `examples/js`, `Clock`).

## Step 2 — Route the request

The full table is `references/routing-table.md`. The shape is always:

```
engine knowledge → task/genre skills → human layer + rigor layer → QA evidence
```

Examples:
- "build a 3D tower defense" → `vibe-game-workflow` → `tower-defense-3d` + `threejs-gameplay-systems` → `human-game-craft` + `game-humanizer` + `zero-guesswork` → `playwright-game-testing`
- "it looks AI-made" → `human-game-craft` (Parts 1–3) → `game-feel` + `zero-guesswork` → Human Review
- "fix the double jump" (T1) → `platformer` (coyote/buffer section only) — replay, keep console clean.

## Step 3 — The two layers, every time

- Player-visible create/change → **`human-game-craft`** (art direction, anti-tells,
  Human Review).
- Player-readable create/change → **`game-humanizer`**, then verify with
  **`humanizer-score`** (`python scripts/humanize.py --check`, aim 70+).
- **Every task** → **`zero-guesswork`** (verify facts, complete details, Playwright
  screenshots of the real game during the build, zero-error policy).
- General prose outside the game → `humanizer` (or `humanizer-voices`). Never stack
  all three humanizers on one text.

## Step 4 — Special modes (v4)

- **Open-ended quality** — "until it's the best", "keep improving", "max quality":
  load `iterate-to-peak` and run its loop until ceiling, plateau, or budget. The
  five done-steps still gate every iteration; the peak ladder goes in the report.
- **Asset sourcing** — "find free/open-source models, audio, fonts, code":
  load `open-source-sourcing`; license gate BEFORE download; provenance recorded
  with `fetch_asset.py`; style gate = the art-direction canvas.
- **Silent game** — load `webaudio-sfx` for procedural SFX (zero assets/zero license).
- **Bug hunting** — load `systematic-debugging` (repro → localize → prove → fix →
  guard) and `game-math-recipes` when symptoms smell like timing/randomness.
- **Text registry** — before any full text sweep, run `game-humanizer`'s
  `scripts/strings_extract.py` over the source so no string is missed.

## Working rules (non-negotiable)

- **One playable loop first.** Grey boxes are fine for the first playable. Beauty is
  a required pass, never an afterthought ("siêu đẹp" is the goal).
- **Version discipline.** `renderer.outputColorSpace`, `three/addons`, `Timer`, one
  `setAnimationLoop`, delta-time motion, dispose on removal, pixelRatio ≤ 2.
- **Tunable constants in one config** (SPEED, GRAVITY, SPAWN_RATE…).
- **Mobile is a target**: touch controls, `prefers-reduced-motion`, pause on hidden
  tab, portrait FOV.
- **Zero-error policy.** Console errors and warnings are fixed the moment they
  appear — never silenced, never deferred, never stacked under new features.
- **Text pass is last before ship**: collect every string → `game-humanizer` →
  `humanizer-score` → done.
- **Never delete working code to make room for a rewrite without saying so.**

## Definition of done (all five, in order)

1. **Plays** — core loop works on real input; no regressions on the repro steps.
2. **Craft** — Human Review passed (`human-game-craft` Part 3); Q4 has a fixed answer.
3. **Words** — every player-facing string passed `game-humanizer`; sample scored.
4. **Rigor** — `zero-guesswork` report complete: facts verified listed,
   `verify_game.mjs` run with 0 console errors / 0 warnings, screenshots actually
   reviewed (desktop + mobile), easy-to-miss checklist walked for touched surfaces,
   deferred details listed with reasons (or none).
5. **Proof** — QA evidence archived (`playwright-game-testing` / `threejs-qa-release`):
   screenshots, canvas non-blank check, desktop + mobile viewport.

Report at the end (template: `references/report-template.md`): tier, skills loaded
and why, the five done-steps with evidence, peak ladder if run, and anything
intentionally deferred. Save state to the project note (T3) so the next session
never restarts finished work.

## Pack integration (human-3d-web-game-skills v3)
- This skill IS the entry point: it loads the other 70 skills, enforces both layers (human + rigor), and gates the five-step definition of done.
- Its routing (`references/routing-table.md`) and project note (`references/project-memory.md`) override ad-hoc skill selection whenever it is active.
- Every routed task ends with a report containing verified evidence only — claims without evidence are rewritten or cut.

### Apex tier (v5) — new routes, sixth done-step
- **Doctrine route:** `quality-first` loads on ANY task implying quality over
  speed ("no time limit", "best result", "100% power", "premium") — it may
  expand iteration budgets and forbids silent scope cuts.
- **Research route:** `build-research` loads when the task touches unknown
  APIs, current-world facts, or domain numbers (economy, pacing) — cited
  sources, then verification.
- **Detail route:** `game-detail-density` + `world-building-craft` load when
  the request says "more detail / premium / AAA / world feels empty".
- **Design route:** `progression-systems` (leveling, loot, economy) and
  `boss-encounter-design` (bosses, finales, elite fights) load on RPG/encounter
  work.
- **Ship route:** `single-file-html-build` for packaging/deploying web games;
  `mobile-web-controls` for any mobile/touch/fullscreen requirement.
- **Sixth done-step — Ship gate:** `adversarial-review` verdict must read
  SHIP (zero open P0/P1) before any deliverable is called done. Its report
  lines join the five done-steps in the task report.

### Intake gate (v6) — ask first, route second
- **Before ANY planning or code**, `game-intake` runs its questionnaire and
  records the Contract in the project note. Two answers hard-wire the build:
  **device** (mobile ⇒ complete touch HUD + auto fullscreen landscape +
  rotate-hint + safe areas — enforced at every verify) and **art style**
  (realistic vs stylized ⇒ the quality bar from `art-style-mastery`; nothing
  ships below it).
- Routing table extensions: `premium-ui-craft` on any menu/HUD work;
  `complete-screen-set` on every full game (the 8-screen inventory is
  mandatory unless the user trims it); `ai-mistake-traps` on EVERY verify
  cycle (it aims the bug hunt); `game-plugin-library` as the default
  how-to before improvising any standard feature.
- **The One-Hour Floor** (see `quality-first`) is part of done: reports carry
  the work timeline; sub-hour "done" is rejected.
