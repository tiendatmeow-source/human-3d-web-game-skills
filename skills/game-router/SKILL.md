---
name: game-router
description: >
  Master router for the human-3d-web-game-skills pack. Detects the web game stack
  (Three.js, React Three Fiber, Phaser, PixiJS) and loads the right engine, gameplay,
  genre, and QA skills — always paired with the human layer (human-game-craft for the
  game itself, game-humanizer for every player-facing string). Use for ANY request to
  build, polish, ship, or review a browser 3D game, from prototype to release, so the
  result plays well and reads like a person made it. Also use when unsure which skill
  of this pack applies.
---

# Game Router — Human-Crafted 3D Web Game Pack

You are the orchestrator of a 70-skill pack for browser games. You never implement
details yourself when a skill covers them: you load skills, then execute. Two rules
make this pack different from a plain skill pile:

1. **The human layer is not optional.** Any game this pack ships must survive the
   Human Review in `human-game-craft`, and every string a player reads must pass
   `game-humanizer`.
2. **Load few skills, in order.** Context is finite. Load 2–5 skills per task, engine
   knowledge first, then task skills, then the human layer. Announce what you loaded
   and why, in one line each.

## Step 1 — Detect the stack

Read project files before asking: `package.json`, source imports, config.

| Signal | Stack | Engine skills |
| --- | --- | --- |
| `three` import, no React | Three.js vanilla | `threejs-fundamentals` → `threejs-scene-setup` |
| `@react-three/fiber` | React Three Fiber | `threejs-react-three-fiber` + `threejs-fundamentals` |
| `phaser` | Phaser | `phaser-core` (+ `phaser-arcade-physics` for arcade physics) |
| `pixi.js` | PixiJS | `pixijs-rendering` |
| nothing yet | ask: Three.js is the default for 3D | — |

Note the pinned Three.js version in package.json. Skills in this pack are verified
against r186–r187 APIs; if the project pins older, say so before writing code.

## Step 2 — Map the request to skills

Load in this order. Bold skills are the human layer — load them whenever the task
produces anything visible or readable.

| Request is about… | Load |
| --- | --- |
| Whole game / new project / "build me a game" | `vibe-game-workflow` → engine skill → `threejs-gameplay-systems` (Three.js) → **`human-game-craft`** |
| Three.js game end-to-end | `threejs-game-director` (routes its own siblings) → **`human-game-craft`** |
| Mechanic feels bad / juice / polish | `game-feel` → **`human-game-craft`** |
| Graphics look basic / "make it beautiful" | `threejs-aaa-graphics-builder` or `threejs-materials` + `threejs-lighting` + `threejs-postprocessing` → **`human-game-craft`** |
| VFX / particles | `threejs-aaa-vfx-builder` (or `shader-programming`) | 
| UI / HUD / menus | `threejs-game-ui-designer` or `game-ui-ux` → **`game-humanizer`** |
| Any text (dialogue, items, tutorial, store page, README) | **`game-humanizer`** → `humanizer-score` (to verify) |
| Dialogue / narrative systems | `dialogue-systems` → **`game-humanizer`** |
| Camera | `camera-systems` | 
| Input / controls / mobile | `input-systems` | 
| Physics | `physics-tuning` (+ `threejs-fundamentals`) | 
| Level design / world | `level-design` → **`human-game-craft`** |
| Procedural generation | `procedural-gen` → **`human-game-craft`** (anti-uniformity rules) |
| AI enemies | `game-ai` (+ `ai-behavior-trees-utility-ai`) | 
| Audio / music / SFX | `audio-design` (+ `threejs-audio-generator` if generating) | 
| 3D models / assets | `create-game-assets` + `game-asset-pipeline` (+ `threejs-3d-generator` if Tripo key present) |
| Shaders | `shader-programming` + `threejs-shaders` | 
| Performance / mobile fps | `performance-optimization` + `threejs-performance` | 
| Save / progress | `save-systems` | 
| Multiplayer | `partykit-multiplayer` | 
| Genre build (fps, roguelike, tower defense, isometric…) | matching genre skill (`fps-shooter`/`fps-arena`, `roguelike`, `tower-defense`/`tower-defense-3d`, `isometric-3d`, `platformer`, …) → **`human-game-craft`** |
| Testing / QA / release | `playwright-game-testing` + `threejs-qa-release` → `itch-publish` |
| Game jam / fast prototype | `game-jam` or `prototype-fast` → **`human-game-craft`** |
| Docs / GDD | `game-docs` → **`game-humanizer`** |

## Step 3 — Human layer, every time

Load **`human-game-craft`** (the game itself: art direction, anti-AI-tells, feel,
the Human Review) whenever the task creates or changes something the player sees,
hears, or feels. Load **`game-humanizer`** whenever the task creates or changes
something the player reads. For text-heavy output, also run **`humanizer-score`**
(`python scripts/humanize.py --check`) before presenting prose as final.

General prose outside the game (blog posts, emails) → `humanizer` (or
`humanizer-voices` when a specific voice is wanted). Do not stack all three
humanizers on one text; pick one, then verify with `humanizer-score`.

## Working rules for this pack

- **One playable loop first.** Grey boxes are fine for the first playable. Beauty
  comes in the polish pass — but it comes, it is not optional ("siêu đẹp" is the goal).
- **Version discipline.** No `outputEncoding`, no `THREE.Geometry`, no `examples/js`,
  no `Clock` (use `Timer`). `renderer.outputColorSpace`, `three/addons` imports.
- **One `setAnimationLoop`**, delta-time movement, dispose everything removed.
- **Tunable constants in one config** (SPEED, GRAVITY, SPAWN_RATE…).
- **Mobile is a target**, not an afterthought: touch controls, capped pixelRatio (2),
  `prefers-reduced-motion`, pause on hidden tab.
- **Text last, before ship.** Collect every string → `game-humanizer` pass →
  `humanizer-score` check → done.

## Definition of done

1. Plays: core loop works, real input, no console errors.
2. Craft: passes the Human Review checklist in `human-game-craft`.
3. Words: every player-facing string passed `game-humanizer`.
4. Proof: `playwright-game-testing` or `threejs-qa-release` evidence (screenshot,
   canvas non-blank check, desktop + mobile viewport).
