# Shelf 6 — 3D modeling plugins (45)

All recipes are three.js r170+; verify API names against the installed build.

### 1. box-blockout — hero massing from BoxGeometry groups. Params: bevel later, blockout first, scale in meters.
### 2. bevel-extrude — ExtrudeGeometry with bevelEnabled, bevelThickness=0.02–0.06×size, bevelSize=same, bevelSegments=2–3.
### 3. shape-hole — panel with cutouts: `shape.holes.push(holePath)` before extrude.
### 4. lathe-profile — revolve Vector2[] profile (LatheGeometry, segments=24–48). Vases, wheels, columns, bottles.
### 5. tube-cable — TubeGeometry along CatmullRomCurve3, radius=0.01–0.03, radialSegments=6–8. Cables, pipes, ropes.
### 6. parametric-cloth — ParametricGeometry(u,v) sine/noise displacement for tarps, terrain patches.
### 7. panel-plate — inset face: duplicate face, scale 0.96, offset along normal −0.01. Mech paneling.
### 8. panel-lines — dark 1px grooves via thin box strips on surfaces (cheaper than texture at close range).
### 9. greeble-grid — InstancedMesh of 3 box variants scattered on a surface; scale 0.02–0.12; seeded.
### 10. vent-slats — N thin rotated boxes in a frame; pitch = width/1.8. Instanced.
### 11. bolt-ring — InstancedMesh bolts around a circle (count = ceil(r*12)), each rotated to face outward.
### 12. rivet-line — bolts along a CatmullRom curve on hulls; skip where curve curvature > threshold.
### 13. handle-grip — TubeGeometry S-curve + two anchor cylinders. Doors, railings.
### 14. pipe-junction — cylinder + 2–4 elbow torus segments; elbow radius = 1.5×pipe radius.
### 15. railing-run — posts (instanced) + top/bottom tube along a path; post spacing ≤ 1.2m.
### 16. stair-flight — steps = boxes with tread 0.28, riser 0.17, auto-landings; merge into one geometry.
### 17. window-grid — facade inset rectangles (shape holes) + emissive pane quads behind; pane lit fraction 30–60%.
### 18. door-frame — extrude door profile with 2 holes (frame + threshold); bevel size 0.01.
### 19. column-doric — lathe with entasis (radius = r*(1 + 0.04*sin(π·y/h))). Reads "architectural" instantly.
### 20. arch — torus half + two box piers; keystone box rotated 0 at crown.
### 21. dome — SphereGeometry hemisphere + lathe lantern on top; thetaLength=Math.PI/2.
### 22. roof-gabled — 6-vertex buffer geometry (research recipe: 4 eaves + 2 ridge), computeVertexNormals.
### 23. roof-hip — 5-vertex pyramid variant with central ridge line.
### 24. building-shell — rect footprint Shape → ExtrudeGeometry(depth=floors×3.2) → rotateX(−π/2) → roof plugin.
### 25. facade-strip — instanced window units on extruded shell faces; density by seed.
### 26. crate-hero — box + bevel + inset panels + corner protectors (8 small boxes) + stencil decal quad.
### 27. barrel-steel — lathe profile (bulge 4%) + 2 torus hoops + top cap with bolt-ring.
### 28. drum-concrete — cylinder + noise-displaced vertices (amplitude 0.5%) + chipped top (remove random cap tris).
### 29. traffic-cone — lathe + 2 torus bands (emissive white), squashed base box.
### 30. streetlight — cylinder pole + curved TubeGeometry arm + emissive head capsule + point light.
### 31. fence-chainlink — plane with alpha-tested grid texture OR instanced wire quads; posts every 2.5m.
### 32. tree-stylized — trunk: tube along curve; canopy: 3–7 displaced icospheres, flat-shaded; vertex-color gradient.
### 33. rock-cluster — 3–5 icosahedrons with per-vertex noise displacement (fbm, amp 0.25), flat-shaded.
### 34. grass-tuft — 3 crossed alpha quads or instanced blades (triangle strips), wind shader hook.
### 35. rubble-pile — instanced random tetra/box shards around a point; scale falls off with radius.
### 36. chain-link — torus links (rotation alternating 90°), merged; or verlet points + tube per segment.
### 37. weapon-rifle — group hierarchy: receiver(box+bevel) / barrel(cylinder) / grip(angled box) / stock / magazine / sight rails. Proportions: receiver ≈ 0.45×total length.
### 38. weapon-melee — blade: extrude profile with bevel; guard: lathe; grip: cylinder with tube wraps.
### 39. vehicle-shell — silhouette extrude (side profile Shape → ExtrudeGeometry width) + wheel wells (shape holes) + cabin glass inset.
### 40. wheel-assembly — lathe tire + cylinder rim + bolt-ring + brake disc; instanced ×4.
### 41. character-blob — capsule torso + sphere head + capsule limbs (stylized); pivot groups at joints for animation.
### 42. eye-pair — sphere + darker iris sphere slightly offset + tiny emissive highlight sphere. "Life" in 3 primitives.
### 43. hard-surface-smooth — vertex normals split: `toNonIndexed()` for flat facets; keep indexed for smooth forms.
### 44. decal-quad — polygonOffset quad on surface for markings/numbers; alpha-tested texture.
### 45. merge-static — `BufferGeometryUtils.mergeGeometries([...])` per material for whole props; one draw call.

⚠ Modeling rules: units in meters; `geometry.center()` after extrude/lathe; compute normals after
displacement; bevels on ALL visible silhouette edges; count triangles via `renderer.info` after each prop.
