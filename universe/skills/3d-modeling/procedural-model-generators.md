---
license: MIT
name: procedural-model-generators
description: >
  Procedural asset generators in three.js: buildings from footprint to facade,
  rocks, trees, fences, furniture, and kit families — seeded so QA reproduces
  exactly, merged so scenes stay fast. Use when generating many models,
  building cities/forests/dungeons, "make 100 variations", procedural props,
  or any scene that needs model volume without hand-authoring each asset.
---

# Procedural model generators — families, not one-offs

One hand-crafted crate is a prop; fifty hand-crafted crates is a waste. This
skill builds GENERATORS: parameterized functions that emit model families
with controlled variation.

## Generator contract (every generator in the pack)

```js
function makeThing(seed, params = {}) {
  const rand = mulberry32(seed);          // reproducible — QA runs your seed
  // …build from parts…
  return group;                            // named parts, centered, meters
}
```
- **Seeded** (`game-math-recipes` mulberry32) — the seed is the asset ID.
- **Params object** with documented ranges (size 0.8–1.2×, floors 3–8…).
- **Named Group parts** so downstream animation/material swap works.
- **Merged per material** before returning (or returns parts for merging).
- **Triangle budget enforced** per tier (`modeling-optimization`).

## The building generator (proven recipe)

1. **Footprint:** rect or L-shape `THREE.Shape` (XZ plane).
2. **Extrude:** `ExtrudeGeometry(footprint, {depth: floors×floorHeight,
   bevelEnabled:false})` then `rotateX(-π/2)` (extrude runs +Z → +Y).
3. **Roof:** flat (the extrusion cap) | gabled (6-vertex custom BufferGeometry
   — 4 eaves + 2 ridge points) | hip (5-vertex variant).
4. **Facade:** instanced window units on wall faces; lit fraction 30–60%
   (emissive quads behind glass insets) — windows sell scale.
5. **Variation knobs:** floors 3–12, floorHeight 2.8–3.6m, facade style,
   roof type, palette per district (seeded).
6. **Merge** whole blocks per material (`BufferGeometryUtils`) — a block of
   30 buildings must be a handful of draw calls.

## Vegetation & terrain families

- **Tree generator:** trunk curve (bend jitter 5–10°, taper), canopy cluster
  (3–7 displaced icospheres, asymmetric), color gradient, LOD: full →
  canopy-only → billboard.
- **Rock generator:** icosahedron + fbm displacement (amp 0.25), 3 size
  classes; cluster rule (1 large + 2–4 small leaning on it).
- **Grass/debris scatter:** Poisson-ish grid with jitter, density masks by
  height/slope, InstancedMesh with per-instance scale/rotation/color.

## Kit families (the multiplier)

Design kits as part libraries with connection rules: fence posts + rails +
gates; pipe segments + elbows + flanges; wall panels + trim + windows.
Generators assemble kits along paths (a fence = posts every 2.5m along a
CatmullRom). **Kit rule:** every kit ≥ 8 parts, ≥ 3 connection types, all
parts snapped to a shared grid module (e.g. 0.5m).

## Quality gates for generated content

- Uniqueness: render 6 seeded instances side by side — if any two read as
  clones at play distance, raise variation (scale/rotation jitter, part
  swap).
- Belonging: generated assets pass the same `model-detail-pass` ladder
  appropriate to their tier (generators automate steps 2–3; wear comes from
  vertex-color noise).
- Reproducibility: same seed → identical geometry (assert by hash).

## Pack integration

Uses `threejs-modeling-core` constructors + `game-math-recipes` seeded RNG;
placement rules from `procedural-gen`/`level-design`; optimization from
`modeling-optimization`; recipes in plugins shelf 6 (#24–35). Verified by
`zero-guesswork` screenshots of seeded batches.
