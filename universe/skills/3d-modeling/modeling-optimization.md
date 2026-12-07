---
license: MIT
name: modeling-optimization
description: >
  Keep code-built models fast: triangle budgets by prop tier, merging and
  instancing discipline, LOD ladders, bounding volumes, material reuse, and
  the renderer.info audit that proves a scene is within budget. Use when a
  scene drops frames, when generating model-heavy content, when any model is
  finished (budget check), or when draw calls/triangles must be controlled.
---

# Modeling optimization — detail that survives the frame budget

A beautiful model that tanks the frame rate is a broken model. Optimization
is part of modeling, applied continuously — not a desperate pass at the end.

## Budgets (assert, don't assume)

| Tier | Triangles | Draw calls (whole scene) | Notes |
| --- | --- | --- | --- |
| Hero prop | 3–15k | 1 | player-held/viewed close |
| Sub prop | 0.5–3k | 1 (merged) | enemies, furniture |
| Set prop | 0.1–1k | merged batch | background |
| Scene total | ≤ 300k visible | ≤ 100 typical, ≤ 250 worst | assert via `renderer.info` |

`renderer.info.render.triangles` and `.calls` are read in the verify loop
(`webgl-screenshot-debugging` hooks) every session — drift is a defect.

## The merge-then-instance doctrine

1. **Merge** everything static per material:
   `BufferGeometryUtils.mergeGeometries([...])`. A district block becomes a
   handful of meshes. Then dispose source geometries.
2. **Instance** everything repeated: `InstancedMesh` for bolts, grass,
   windows, debris — 1 draw call per variant regardless of count.
3. **Never** leave 50 `Mesh` clones of the same crate; that is 50 draw calls
   for 1 worth of information.

## LOD ladders (model families, not just engines)

Three authored levels per repeated asset: L0 full model → L1 simplified
(remove fasteners/greebles, halve segments) → L2 silhouette (low-poly shell
or billboard). Swap by camera distance (20m/60m example); for stylized games
2 levels often suffice. Vegetation always: full → cross-quad billboard.

## Geometry hygiene

- Remove hidden geometry (crate bottom on the ground, interior faces of
  sealed boxes — 30–50% savings typical).
- Segment counts follow curvature and camera distance (a background pipe
  needs 6 radial segments, not 24).
- `computeBoundingSphere()` after edits (culling + raycasting accuracy);
  `frustumCulled = true` remains default.
- Vertex colors instead of texture swaps for variation (cheaper than unique
  materials); material count is a budget too (≤ 20 materials/scene typical).

## The audit loop (per asset, per scene)

1. Model done → `renderer.info` snapshot (triangles, calls, geometries,
   textures in `renderer.info.memory`).
2. Over budget → simplify in ladder order: greebles → segments → detail
   geometry → LOD level.
3. Scene check: camera fly-through with `drawCalls` overlay; hot spots get
   merging first, LOD second.
4. Report the numbers (evidence or silence — `quality-first`).

## Pack integration

Closes the loop opened by `threejs-modeling-core`/`model-detail-pass` (add
detail) with the discipline to keep it (`game-detail-density` perf rules).
Uses `threejs-performance`/`performance-optimization` for the wider scene;
verified the `zero-guesswork` way with numbers in the report.
