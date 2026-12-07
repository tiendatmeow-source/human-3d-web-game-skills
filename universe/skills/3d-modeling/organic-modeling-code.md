---
license: MIT
name: organic-modeling-code
description: >
  Organic 3D models in code: lathe profiles, parametric surfaces, displaced
  spheres, tube creatures, smoothing passes, and asymmetry rules that keep
  code-built creatures and plants from looking machined. Use when modeling
  characters, creatures, trees, rocks, food, blobs, terrain props, or any
  natural form in three.js without external assets.
---

# Organic modeling in code — curves, displacement, asymmetry

Organic is the opposite of hard-surface: no right angles, continuous
curvature, and deliberate asymmetry. Four constructors do almost everything.

## The four organic constructors

1. **LatheGeometry** — the workhorse: vases, bottles, limbs, tree trunks,
   body torsos. Profile = Vector2[] with eased curvature; smooth the profile
   with Chaikin subdivision (2 iterations) before lathing if it looks faceted.
2. **ParametricGeometry** — leaves, ears, tarps, terrain patches:
   `fn(u,v)` with sine/noise displacement. Edges droop (`z += -0.1*sin(πu)`).
3. **Displaced primitives** — rocks, blobs, canopies: IcosahedronGeometry
   (detail 2–3) + per-vertex `fbm(noise)` displacement (amplitude 0.15–0.3),
   then `computeVertexNormals()`. Flat-shade for rocks, smooth for blobs.
4. **TubeGeometry along curves** — trunks, tentacles, tails, stems: radius
   function tapering toward the tip (radius tapers ×(1-t)×0.8+0.2).

## Making it breathe (the anti-machined rules)

- **Asymmetry is mandatory:** displace every organic mesh with a seeded noise
  offset (scale ±3%, rotation ±2° on sub-parts). Perfect symmetry is the #1
  organic tell.
- **Smooth what curves, facets what breaks:** smooth normals on bodies;
  flat normals on rocks/crystals (`toNonIndexed()`).
- **Vertex-color gradients:** roots darker than tips, undersides darker than
  tops (`color.setHSL(h, s, l * (0.7 + 0.3*n.y))`). Cheap AO-like depth.
- **Silhouette first:** a creature must read as itself from a black
  silhouette. Check: render `MeshBasicMaterial({color:0})` screenshot.

## Character construction (stylized, code-built)

Proportions as ratios of head-height H (stylized 5–7 heads): torso 1.6H
(capsule), hips 0.8H, limbs 2-segment capsules, hands/feet 0.4H boxes with
rounded bevels. Joints = Groups at anatomical pivots (`character-modeling-code`
has the full rig recipe). Eyes sell life: sphere + darker iris sphere offset
+ tiny emissive highlight (#42 plugin) + blink timer (animation shelf).

## Vegetation quick recipes

- **Tree:** trunk tube along a curved path (bend 5–10°), canopy = 3–7
  displaced icospheres clustered asymmetrically, vertex-color gradient
  (tops lighter). Wind hook: per-canopy sine sway (amp 2°).
- **Grass:** instanced triangle blades with wind shader (vertex offset by
  `sin(time + worldPos)` × height²).
- **Rocks:** cluster recipe (#33): 3–5 displaced icosahedra, nested to read
  as one outcrop.

## Smoothing & repair

Laplacian smoothing pass for lumpy meshes: `v = lerp(v, avg(neighbors), 0.5)`
× 2–3 iterations. Never smooth hard edges — smooth per smoothing-group
(vertex clusters by angle < 30°). After any displacement: recompute normals,
recompute bounding sphere (raycasting depends on it).

## Pack integration

Pairs with `threejs-modeling-core` and `model-detail-pass` (organic detail =
surface noise, scars, veins), served by plugins shelf 6 (#32–34, #41–42).
Verified `zero-guesswork`: silhouette screenshot + zoom crop per asset.
