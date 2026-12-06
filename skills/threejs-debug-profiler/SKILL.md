---
name: threejs-debug-profiler
description: "Debug and profile Three.js browser games: blank canvases, HDR bloom NaN blackouts, composer/depth feedback bugs, render and runtime errors, asset and audio loading, animation/retargeting bugs, resize, mobile input, plus performance profiling of draw calls, triangles, textures, memory, shader/VFX/post-processing cost, and bundle size. Use when diagnosing defects or optimizing frame times; not for greenfield feature authoring."
license: MIT
metadata:
  pack: human-3d-web-game-skills
  version: "2.0.0"
---

# Three.js Debug Profiler

Find root causes and optimize measured bottlenecks without breaking playability.

Resolve `<this-skill-dir>` from the actual loaded skill file; resolve sibling skills beside it before runner-discovered alternatives.

Follow the changed behavior's scope. Reuse the lead's existing reproduction and evidence; verify the affected path after a fix. A passing focused check only needs broader testing when shared behavior changed or an unresolved risk warrants it. Return measurements and defects to the lead for the consolidated verification pass.

## Reference

`references/debug-playbook.md` — ordered triage for blank canvas, asset and audio loading, loop/animation/physics, input and mobile, the profiling sequence, and the `__THREE_GAME_DIAGNOSTICS__` shape. Read it when debugging or profiling anything non-obvious.

## Debug

Reproduce first, with the same command and URL the user had, and read the console, page, and network errors. Find the module that owns the failure (renderer, loop, camera, scene, assets, audio, input, physics, UI, or base path), fix the root cause there, and retest the exact broken path. The playbook's triage order covers the common causes, such as more than one active loop, a canvas whose display size doesn't match its drawing buffer, and wrong delta units.

## Profile

Profile the production preview when user-facing performance matters. Baseline one fixed scenario, classify the bottleneck (CPU, GPU draw, fragment, vertex, memory, or network), change one thing, and re-measure the same scenario, confirming visuals and playability held. The playbook lists the metrics to baseline and the optimizations in order of payoff.

## Report

Lead with the root cause or the measured bottleneck. Then files changed, baseline and post metrics, commands, screenshots, the broken path retested, and residual risks.

## Pack integration (human-3d-web-game-skills v2)
- Whole-game requests enter through `game-router` (which pairs you with the human layer) or `threejs-game-director` for pure Three.js builds. Do not skip the director on broad work.
- Preserve art direction across passes: keep the one-paragraph direction from `human-game-craft` in the project notes and judge every asset against it.
- Ship gate is the pack's four steps: playable → Human Review (`human-game-craft`) → text pass (`game-humanizer`) → QA evidence (screenshots + canvas checks, desktop and mobile).

### Rigor layer (v3)
- `zero-guesswork` is mandatory on every task touching this skill: never guess (verify APIs against the installed version, read project facts, ask when the answer changes the outcome), never half-do a detail (walk its `references/easy-to-miss-details.md` for every surface touched), verify the REAL game with `zero-guesswork`'s Playwright screenshots during the build — not only at the end — and fix every console error and warning the moment it appears. Today's warning is tomorrow's bug.
