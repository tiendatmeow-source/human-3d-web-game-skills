---
license: MIT
name: hard-surface-modeling
description: >
  Hard-surface models in code: panel systems, chamfer treatments, greebles,
  vents, fasteners, and surface breakup that make mechanical props read as
  manufactured — with per-part bevel and inset recipes for three.js. Use when
  modeling weapons, vehicles, robots, machinery, sci-fi props, architecture
  details, or any manufactured object that must not look like plain boxes.
---

# Hard-surface modeling — manufactured things read as manufactured

A box is a box until it has panels, bevels, and fasteners. Hard-surface is
the discipline of those three layers, applied with restraint (camera-path
80/20 from `game-detail-density`).

## The chamfer doctrine

**Every visible silhouette edge gets a bevel** — bevels catch light and are
the single strongest "modeled" signal. Width 0.5–2% of object size
(`bevelSize = bevelThickness = size*0.01`), segments 2. Where ExtrudeGeometry
cannot bevel (merged primitives), fake it: overlay thin bright strips on
edge lines, or scale-inset the whole mesh 0.98 inside an un-inset shell.

## Panel systems (2–3 depths per surface)

- **Layer 0** — base surface.
- **Layer 1** — inset plates: face scaled 0.92–0.97, offset −1–3cm along the
  normal. Every panel keeps ≥2cm gaps visible at play distance.
- **Layer 2** — raised lips/frames around groups of panels (extrude strips).
- **Panel lines:** thin dark boxes (2–4mm) sunk into surfaces — sharper than
  textures at close range and free of UV work.

Panel layout rules: no uniform grids (seeded jitter on width 0.8–1.2×);
panels follow the object's construction logic (access hatches where parts
join, not random rectangles); one hero panel per face (bigger, more layered).

## Fasteners & greebles (instanced)

- Bolt rings on circular parts (`plugins-modeling` #11), rivet lines along
  seams (#12), corner protectors on crates (#26).
- Greeble scatter (#9): 2–3 box variants, scale 0.02–0.12, density high on
  hero zones only. Greebles cluster around "function" (motor housings,
  connector plates) — random scatter reads as noise.
- Vents (#10): slat pitch = width/1.8, always inset in a frame.

## Material zoning (sells the build)

Three material slots per prop is typical: **painted metal** (roughness 0.45,
metalness 0.8), **bare/edge metal** (roughness 0.3, brighter), **rubber/
plastic** (roughness 0.85, dark). Wear lives on the bare slot — edges and
corners get a brighter roughness band (vertex-color or second material on
bevel strips).

## The detail ladder for hard-surface

1. Silhouette: proportions + bevels on silhouette edges.
2. Panels: 2–3 depths, construction logic, jittered.
3. Fasteners: bolts/rivets at seams and corners.
4. Function: handles, hinges, cables (#5 tube), latches.
5. Wear: edge brightening, decals (#44), sticker/stencil layer.

Zoom-crop check per ladder step — detail that does not read at 2× is deleted,
not kept "for later" (`game-detail-density` verify).

## Pack integration

Builds on `threejs-modeling-core` (constructors) and feeds
`weapon-vehicle-modeling` / `model-detail-pass`. Recipes in
`game-plugin-library` shelf 6. Verified by `zero-guesswork` screenshot reads;
triangles counted (`modeling-optimization`) after every prop.
