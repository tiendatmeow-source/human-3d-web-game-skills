# Third-Party Notices

This repository bundles skill files from open-source projects. Original licenses
apply to the bundled portions. Modifications are noted below (mainly folder/`name`
renames to avoid collisions, and curation).

**v2.0.0 blanket modification note:** every bundled skill received normalized
metadata (a `license` field per its upstream license, `metadata.pack/version`
where absent) and an appended `## Pack integration` section linking it to the
router and human layer. Two `threejs-*` descriptions gained an explicit
"Use when…" trigger sentence. Upstream skill instructions are otherwise unaltered.

| Upstream project | License | Bundled skills (folder names in this repo) | Modifications |
| --- | --- | --- | --- |
| [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills) | MIT | `threejs-fundamentals`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-textures`, `threejs-animation`, `threejs-loaders`, `threejs-shaders`, `threejs-postprocessing`, `threejs-interaction`, `threejs-performance`, `threejs-react-three-fiber`, `threejs-asset-pipeline` | Copied as-is |
| [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | MIT | `threejs-game-director`, `threejs-gameplay-systems`, `threejs-aaa-graphics-builder`, `threejs-aaa-vfx-builder`, `threejs-game-ui-designer`, `threejs-3d-generator`, `threejs-image-generator`, `threejs-audio-generator`, `threejs-debug-profiler`, `threejs-qa-release` | Copied as-is (self-contained skills) |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache-2.0 | `threejs-scene-setup`, `threejs-materials-lighting`, `threejs-gltf-loading`, `phaser-core`, `phaser-arcade-physics`, `pixijs-rendering` (web-engines); `game-feel`, `game-ui-ux`, `level-design`, `camera-systems`, `input-systems`, `audio-design`, `game-ai`, `ai-behavior-trees-utility-ai`, `shader-programming`, `performance-optimization`, `physics-tuning`, `procedural-gen`, `dialogue-systems`, `save-systems`, `create-game-assets` (disciplines); `fps-shooter`, `platformer`, `roguelike`, `tower-defense`, `puzzle`, `rpg`, `survival-crafting`, `visual-novel`, `card-game` (genres); `prototype-fast`, `game-jam`, `itch-publish`, `game-docs` (workflows) | Curated web-relevant subset; engine bundles (Godot/Unity/Unreal/…) excluded. Apache-2.0 notices preserved in skill files where present |
| [shipshitgames/skills](https://github.com/shipshitgames/skills) | MIT | `vibe-game-workflow`, `game-asset-pipeline`, `playwright-game-testing`, `partykit-multiplayer`, `fps-arena`, `tower-defense-3d`, `isometric-3d` | Copied as-is; 2D sprite skills and engine-specific `shipshit-engine` excluded |
| [blader/humanizer](https://github.com/blader/humanizer) | MIT | `humanizer` | Copied as-is |
| [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) | MIT | `humanizer-voices` (upstream: `humanizer`) | Renamed folder + `name:` frontmatter to avoid collision |
| [HarshithNayakaL/humanizer-claude-skill](https://github.com/HarshithNayakaL/humanizer-claude-skill) | MIT | `humanizer-score` (upstream: `humanizer`) | Renamed folder + `name:` frontmatter to avoid collision |

## Patents

Apache-2.0 bundled skills include the upstream patent grant and termination
clause as stated in the Apache License, Version 2.0
(http://www.apache.org/licenses/LICENSE-2.0).

## Original content

`game-router`, `human-game-craft`, `game-humanizer`, `install.sh`, this notices
file, and the repository README are original work in this repository (MIT).
