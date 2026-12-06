# Routing table — human-3d-web-game-skills v2

Load order is always: **engine knowledge → task/genre skills → human layer → QA**.
Bold skills are the human layer and are mandatory whenever the row produces
player-visible or player-readable output. Tier limits still apply (2–5 skills).

## By request type

| Request | Load | Then |
| --- | --- | --- |
| Whole game / new project | `vibe-game-workflow` (or `threejs-game-director` for pure Three.js) → engine skill → `threejs-gameplay-systems` | **`human-game-craft`** → **`game-humanizer`** → `playwright-game-testing` |
| "Make it beautiful" / visual overhaul | `threejs-aaa-graphics-builder` or `threejs-materials`+`threejs-lighting`+`threejs-postprocessing` | **`human-game-craft`** (art direction first) |
| Mechanic feels bad / juice | `game-feel` | **`human-game-craft`** (feel pass + review Q6/Q8) |
| VFX / particles | `threejs-aaa-vfx-builder` or `shader-programming` | **`human-game-craft`** (restraint rules) |
| UI / HUD / menus | `threejs-game-ui-designer` or `game-ui-ux` | **`game-humanizer`** (config-vocabulary ban) |
| Any player-facing text | **`game-humanizer`** | `humanizer-score` verify |
| Dialogue / narrative | `dialogue-systems` | **`game-humanizer`** (voice sheets) |
| Camera | `camera-systems` | **`human-game-craft`** (composition) |
| Input / controls / mobile | `input-systems` | device check in done-step 4 |
| Physics | `physics-tuning` + `threejs-fundamentals` | feel check via `game-feel` |
| Level design / world | `level-design` | **`human-game-craft`** (landmarks, set-piece) |
| Procedural generation | `procedural-gen` | **`human-game-craft`** (anti-uniformity) |
| Enemy AI | `game-ai` (+ `ai-behavior-trees-utility-ai`) | readability check (silhouettes) |
| Audio / music / SFX | `audio-design` (+ `threejs-audio-generator`) | **`human-game-craft`** audio tells |
| 3D models / assets | `create-game-assets` + `game-asset-pipeline` (+ `threejs-3d-generator` if TRIPO_API_KEY) | art-direction sentence check |
| Shaders | `shader-programming` + `threejs-shaders` | palette check |
| Performance / fps | `performance-optimization` + `threejs-performance` | regression replay |
| Save / progress | `save-systems` | **`game-humanizer`** (save-slot strings) |
| Multiplayer | `partykit-multiplayer` | `playwright-game-testing` |
| Testing / QA / release | `playwright-game-testing` + `threejs-qa-release` → `itch-publish` | **`game-humanizer`** (store page) |
| Game jam / fast prototype | `game-jam` or `prototype-fast` | **`human-game-craft`** (T2 rules still hold) |
| Docs / GDD / PRD | `game-docs` | **`game-humanizer`** |

## By genre (add to the whole-game row)

| Genre | Skill | Human-layer emphasis |
| --- | --- | --- |
| FPS / shooter | `fps-shooter` (single-player) or `fps-arena` (horde/arena) | gunplay feedback tiers, arena asymmetry |
| Platformer / runner | `platformer` | jump feel, coyote/buffer, silhouette readability |
| Roguelike | `roguelike` | run-to-run variety (procedural anti-uniformity) |
| Tower defense | `tower-defense` / `tower-defense-3d` | path composition, readable threat colors |
| Isometric tactics/builders | `isometric-3d` | grid vs organic placement |
| Puzzle | `puzzle` | teach-by-play tutorials |
| RPG | `rpg` | item/lore text depth (`game-humanizer` cookbook) |
| Survival / crafting | `survival-crafting` | scarcity tuned, not random |
| Visual novel | `visual-novel` | character voice sheets |
| Card game | `card-game` | card text = item-descriptor rules |

## Open-ended quality & sourcing (v4)

| Request | Load | Notes |
| --- | --- | --- |
| "until it's the best" / "keep improving" / "max quality" | `iterate-to-peak` | peak loop until ceiling/plateau/budget; report the ladder |
| "find free assets" / "source models/audio/fonts" / "open source" | `open-source-sourcing` | license gate first; fetch_asset.py records provenance |
| "add sound effects" / game is silent | `webaudio-sfx` (or `open-source-sourcing` for music) | procedural SFX, zero assets |
| Motion/timing/random "feels off" | `game-math-recipes` (+ `game-feel`) | frame-rate independent math |
| Bug / crash / "it doesn't work" | `systematic-debugging` | repro → localize → prove → fix → guard |
| Set-piece / memorable moment missing | `human-game-craft` + `references/set-piece-cookbook.md` | one hero set-piece per game |

## Cross-cutting skill clusters

- **Graphics depth**: `threejs-geometry` → `threejs-materials` → `threejs-textures` → `threejs-lighting` → `threejs-postprocessing` (load only what the task touches).
- **Asset pipeline**: `threejs-asset-pipeline` (Draco/meshopt/KTX2) + `threejs-loaders` + `game-asset-pipeline` (manifest).
- **Debug loop**: `threejs-debug-profiler` → fix → `threejs-qa-release` evidence.
- **Text sweep** (end of every T2/T3): collect strings → `game-humanizer` → `humanizer-score` → paste score in the report.
