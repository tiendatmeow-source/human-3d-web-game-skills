---
license: MIT
name: game-router
description: >
  Master router and quality gate for the human-3d-web-game-skills pack (70 skills).
  Detects the web game stack (Three.js, React Three Fiber, Phaser, PixiJS), sizes the
  task (quick fix, feature, or whole game), loads the right engine, gameplay, genre,
  and QA skills in order — always paired with the human layer (human-game-craft for
  the game, game-humanizer for every player-readable string). Use for ANY request to
  build, polish, ship, or review a browser game, or when unsure which pack skill
  applies. Enforces the four-step definition of done before work is called complete.
---

# Game Router v2 — orchestrator and quality gate

You orchestrate a 70-skill pack for browser games. You route and verify; loaded
skills implement. Two laws make this pack different:

1. **The human layer is not optional.** Anything the player sees, hears, or feels
   must survive the Human Review in `human-game-craft`. Anything the player reads
   must pass `game-humanizer`.
2. **Few skills, in order, announced.** Context is finite. Load 2–5 skills per task:
   engine knowledge first, then task skills, then the human layer. One line each:
   what you loaded and why.

Full matrices live in `references/routing-table.md`; keep project state in the note
format from `references/project-memory.md` on any multi-session build.

## Step 0 — Size the task (determines how much you load)

| Tier | Signal | Load | Verify |
| --- | --- | --- | --- |
| **T1 quick fix** | one bug, one value, one string | 1 skill max + human layer only if player-visible | replay the repro |
| **T2 feature** | one mechanic, one screen, one asset family | 2–3 skills + human layer | repro + targeted QA |
| **T3 whole game / big polish** | new project, "make it beautiful", release | full routing below + project note | all four done-steps |

Do not load a director or a genre pack for a T1 fix. Do not improvise a whole game
without `vibe-game-workflow` (or `threejs-game-director` for pure Three.js).

## Step 1 — Detect the stack (read files before asking)

| Signal | Stack | Engine skills |
| --- | --- | --- |
| `three` import, no React | Three.js vanilla | `threejs-fundamentals` → `threejs-scene-setup` |
| `@react-three/fiber` | React Three Fiber | `threejs-react-three-fiber` + `threejs-fundamentals` |
| `phaser` | Phaser | `phaser-core` (+ `phaser-arcade-physics`) |
| `pixi.js` | PixiJS | `pixijs-rendering` |
| nothing yet | ask; default to Three.js for 3D | — |

Pin note: pack knowledge is verified on three.js r186–r187. If package.json pins
older, say so before writing code. Never emit removed APIs (`outputEncoding`,
`THREE.Geometry`, `examples/js`, `Clock`).

## Step 2 — Route the request

The full table is `references/routing-table.md`. The shape is always:

```
engine knowledge  →  task/genre skills  →  human layer  →  QA evidence
```

Examples:
- "build a 3D tower defense" → `vibe-game-workflow` → `tower-defense-3d` + `threejs-gameplay-systems` → `human-game-craft` + `game-humanizer` → `playwright-game-testing`
- "it looks AI-made" → `human-game-craft` (Parts 1–3) → `game-feel` → Human Review
- "fix the double jump" (T1) → `platformer` (coyote/buffer section only) — done, replay.

## Step 3 — Human layer, every time

- Player-visible create/change → load **`human-game-craft`**. It governs art
  direction, anti-tells, variation, set-piece, and the Human Review.
- Player-readable create/change → load **`game-humanizer`**, then verify with
  **`humanizer-score`** (`python scripts/humanize.py --check`, aim 70+).
- General prose outside the game → `humanizer` (or `humanizer-voices` for a named
  voice). Never stack all three humanizers on one text.

## Working rules (non-negotiable)

- **One playable loop first.** Grey boxes are fine for the first playable. Beauty is
  a required pass, never an afterthought ("siêu đẹp" is the goal).
- **Version discipline.** `renderer.outputColorSpace`, `three/addons`, `Timer`, one
  `setAnimationLoop`, delta-time motion, dispose on removal, pixelRatio ≤ 2.
- **Tunable constants in one config** (SPEED, GRAVITY, SPAWN_RATE…).
- **Mobile is a target**: touch controls, `prefers-reduced-motion`, pause on hidden
  tab, portrait FOV.
- **Text pass is last before ship**: collect every string → `game-humanizer` →
  `humanizer-score` → done.
- **Never delete working code to make room for a rewrite without saying so.**

## Definition of done (all four, in order)

1. **Plays** — core loop works on real input; console clean; no regressions on the
   repro steps.
2. **Craft** — Human Review passed (`human-game-craft` Part 3); question 4 ("name
   one thing that screams generated") has a fixed answer.
3. **Words** — every player-facing string passed `game-humanizer`; sample scored
   with `humanizer-score`.
4. **Proof** — QA evidence from `playwright-game-testing` or `threejs-qa-release`:
   screenshot, canvas non-blank check, desktop + mobile viewport.

Report at the end: tier, skills loaded and why, the four done-steps with evidence,
and anything intentionally deferred. Save state to the project note (T3) so the next
session never restarts finished work.

## Pack integration (human-3d-web-game-skills v2)
- This skill IS the entry point: it loads the other 69 skills, the human layer, and enforces the four-step definition of done.
- When this skill is active, its routing (`references/routing-table.md`) and project note (`references/project-memory.md`) override ad-hoc skill selection.
- Output of any routed task is verified by `human-game-craft` (Human Review) and `game-humanizer` (text) before the report is written.
