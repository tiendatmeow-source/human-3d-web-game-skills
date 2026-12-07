---
license: MIT
name: threejs-modeling-core
description: >
  Model 3D entirely in code with three.js BufferGeometry mastery: primitives
  as clay, Shape/Extrude/Lathe/Tube/Parametric constructors, holes, normals,
  flat-vs-smooth, merging, and the transforms discipline that makes code-built
  models predictable. Use when building any 3D model from code, "make a model
  in three.js", procedural props, or when geometry APIs are needed for
  game assets without external files.
---

# Three.js modeling core — geometry as clay

Every model in this pack is code: no Blender round-trips, no downloads. The
constructor vocabulary below covers ~95% of game props. Master it and any
object becomes a recipe.

## The constructor vocabulary

| Constructor | Makes | Key params |
| --- | --- | --- |
| Box/Cylinder/Sphere/Cone/Torus/Capsule | blocking masses | radialSegments ≥ 12 visible |
| Shape → ShapeGeometry | flat plates, cutouts | moveTo/lineTo/bezierCurveTo, `holes[]` |
| Shape → **ExtrudeGeometry** | solids with depth | depth, bevelEnabled, bevelThickness, bevelSize, bevelSegments(2–3), extrudePath |
| **LatheGeometry** | rotationally symmetric | Vector2[] profile, segments 24–48 |
| **TubeGeometry** | cables/pipes/rails | Curve3 path, radius, radialSegments 6–8 |
| ParametricGeometry | cloth/terrain patches | fn(u,v)→Vector3 |
| BufferGeometry from scratch | roofs, custom topology | Float32Array positions + setAttribute + setIndex + computeVertexNormals |

```js
// The canonical solid-with-bevel (panel plates, casings, letters):
const shape = new THREE.Shape();
shape.moveTo(-w/2, -h/2); shape.lineTo(w/2, -h/2);
shape.lineTo(w/2, h/2);   shape.lineTo(-w/2, h/2); shape.closePath();
const geo = new THREE.ExtrudeGeometry(shape, {
  depth: d, bevelEnabled: true,
  bevelThickness: 0.02, bevelSize: 0.02, bevelSegments: 2,
});
geo.center();                       // predictable pivots — ALWAYS after extrude/lathe
```

## Hard rules (each one prevents a real bug)

1. **Units are meters.** A 2m character, a 0.3m mug. Mixed scales break
   lighting, fog, physics, and camera near/far together.
2. **`geometry.center()` after every extrude/lathe** — or the pivot sits at a
   corner and rotation becomes chaos.
3. **Normals:** `computeVertexNormals()` after any vertex displacement (black
   mesh = missing normals). **Flat vs smooth:** `toNonIndexed()` gives
   per-face normals (crisp hard-surface facets); indexed keeps smooth normals
   (organic forms). Choose per material region, not accidentally.
4. **Holes:** `shape.holes.push(holePath)` — windows, cutouts, rings; hole
   winding must oppose the outer path.
5. **Merge statics:** `BufferGeometryUtils.mergeGeometries([...])` per
   material — one prop = one draw call. Then `dispose()` the sources.
6. **Segments budget:** silhouette-facing curves get segments (32–48 lathe),
   hidden/back faces get 8–12. Check `renderer.info.render.triangles`.
7. **Transforms compose in Groups:** every prop is a Group with named parts
   (receiver, barrel, grip) — animation and swapping depend on hierarchy.

## The model pipeline (every asset, no exceptions)

1. **Blockout** — primitive masses at correct proportions (readable from
   silhouette alone). NO detail yet.
2. **Primary forms** — replace boxes with extrudes/lofted shapes; bevels on
   silhouette edges (`bevelSize` 0.5–2% of object size).
3. **Secondary forms** — panels, insets, frames, joints (`hard-surface-modeling`).
4. **Detail pass** — bolts, vents, wear, decals (`model-detail-pass`).
5. **Verify** — render 3 angles + a 2× zoom crop; silhouette, then surface,
   then micro (`game-detail-density` ladder applied to the MODEL).

## Pack integration

The "what" behind `game-plugin-library` shelf 6 (modeling recipes) and the
deep skills `hard-surface-modeling`, `organic-modeling-code`,
`procedural-model-generators`, `modeling-optimization`. Every model claim is
verified the `zero-guesswork` way — screenshot the asset from the game camera.
API names checked against the installed three.js (`build-research` when unsure).
