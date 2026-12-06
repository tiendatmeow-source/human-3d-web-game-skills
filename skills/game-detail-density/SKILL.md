---
license: MIT
name: game-detail-density
description: >
  Make games read as high-detail, high-fidelity work: layered micro-detail
  (geometry breakup, material wear, secondary motion, ambient life, audio
  layers) invested in camera-path order, verified by zoom-crop screenshots so
  no detail is wasted off-screen. Use when the user asks for "high detail",
  "more detail", "premium graphics", "looks cheap", "make it look expensive",
  "AAA feel", or when the detail level of a scene must rise above flat shapes.
---

# Game detail density — detail that reads, in the order the eye pays

"More detail" is not "more polygons". Perceived fidelity comes from stacked,
intentional layers — and the stack has an invest order, because a camera never
sees half of what a scene contains.

## The five layers (invest in this order)

1. **Silhouette & composition** — varied object sizes, clustered not uniform
   (seeded jitter: position/rotation/scale), landmark anchor in view. A scene
   of flat boxes cannot be rescued by textures.
2. **Surface breakup** — every large flat area gets at least TWO of:
   roughness/color variation, decals (stains, stripes, numbers), edge wear
   (brighter/chipped edges), normal-map grain, trim/skirt geometry at the
   floor line. Untextured big planes are the #1 "AI generated" tell.
3. **Micro-geometry** — chamfers instead of hard 90° edges (they catch light),
   insets/panels on big faces, greebles where the camera lingers, small props
   implying use (tools, cables, cups, bolts). Cheap trick: instanced kit-bash
   parts scattered per material theme.
4. **Motion life** — nothing truly static: idle sway/breathing on characters,
   secondary motion (cloth, antennas, dangling parts lag behind), flicker on
   emissive sources, dust/mist drifting, distant activity (traffic, birds,
   rain). Perlin-driven, seeded, amplitude tiny (1–3% of object size).
5. **Audio density** — layered loops (room tone + weather + machinery), one-shots
   on a schedule with random pitch/gain (creaks, drips), positional detail
   (footsteps per surface). Silence is also a layer: use it deliberately.

## Camera-path 80/20

Detail follows the eye: 80% of the budget goes where the camera spends 80% of
its time (player spawn view, fight arenas, hero props, UI-adjacent areas).
Peripheral geometry gets silhouette + surface layers only. To check where the
budget went: replay the game's camera path and screenshot at 5 fixed moments.

## Verify detail with zoom crops (mandatory)

Detail invisible at play-camera distance is wasted. For each hero area, read
1. the full frame, and 2. a **zoom crop** (2×) of one interesting corner. If
the crop looks flat, add layers 2–3 there; if it looks noisy, subtract.
Everything at once = noise; detail needs rest areas to read.

## Density vs performance

- Instance repeated detail (bolts, grass, debris) — `InstancedMesh`, not
  clones.
- Merge static detail into a few meshes; keep draw calls in the tens for
  scenes, low hundreds worst case (assert via `renderer.info.render.calls`).
- LOD the layers: micro-geometry and motion fade with distance before
  silhouettes do.
- Budget by screenshot and `drawCalls` together: pretty frame + 400 calls =
  fix before shipping.

## The diminishing-returns ladder

Silhouette → surface → micro → motion → audio. A level-5 surface beats a
level-9 silhouette investment every time: players see the flat wall, not the
3 mm chamfer. When in doubt, spend the hour on material breakup.

## Pack integration

Executes the detail dimension of `iterate-to-peak` and `quality-first`; obeys
`human-game-craft` art direction (detail serves the palette and mood, never
random noise) and its anti-tell list. Every claim about detail is verified
through `zero-guesswork`'s screenshot loop (`webgl-screenshot-debugging` zoom
crops); perf enforced via
`threejs-performance`/`performance-optimization`. Scatter variation uses the
seeded RNG recipes in `procedural-gen`/`game-math-recipes`.
