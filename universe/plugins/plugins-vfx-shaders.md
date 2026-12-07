# Shelf 2 — VFX & shader plugins (45)

### 1. muzzle-flash — additive cone + point light, ttl=60ms, random yaw ±8°, scale jitter 0.9–1.1.
### 2. tracer — stretched quad between muzzle and hit, ttl=80ms, additive, width tapers.
⚠ pool; never one mesh per bullet frame.
### 3. impact-sparks — 6–12 particles along reflect vector, gravity=9, ttl=300ms, color per surface.
### 4. impact-decal — pooled decal quad projected on hit normal. Params: pool=32, fade 4s, polygonOffset.
### 5. bullet-hole-ring — dark ring + rim light on metal; dent normal on soft surfaces.
### 6. smoke-puff — soft billboards, rise 0.5m/s, grow 1→2.2, alpha 0.5→0, ttl=1.2s.
### 7. dust-ring — ground ring on landing: expanding torus alpha fade, 400ms.
### 8. footstep-puff — 3–5 tiny particles per footfall on loose surfaces, seeded offsets.
### 9. speed-lines — radial edge streaks when velocity > 80% max. Opacity ∝ speed.
### 10. trail-ribbon — position history ribbon (16 samples), width tapers, additive; for dashes/projectiles.
⚠ fixed-size ring buffer; never array push.
### 11. dash-afterimages — 3 ghost meshes at past transforms, alpha 0.4→0 over 250ms.
### 12. screen-flash — full-screen quad flash. Params: white alpha 0.35, 120ms; hit=red tint 0.2.
### 13. hit-stop — global timeScale 0 for 2–4 frames (real-time restore timer! `ai-mistake-traps` #15).
### 14. trauma-shake — `shake = trauma²` driving noise offsets. Decay: trauma -= 1.6*dt. Roll ±3%.
### 15. punch-zoom — FOV punch +6 then ease back, 180ms (on explosions only).
### 16. chromatic-aberration-pulse — RGB offset 2–4px on heavy hits, 150ms, post pass.
### 17. dissolve-effect — noise-threshold dissolve: `if (noise < t) discard` + edge glow band at threshold.
### 18. dissolve-in — spawn reveal with the same shader reversed, 500ms + edge glow.
### 19. shield-bubble — fresnel rim (`pow(1-dot(n,v), 2)`), hex noise, hit ripple at contact point.
### 20. force-field-grid — scrolling UV grid on dome, pulse on hit, alpha by view angle.
### 21. hologram — additive scanlines (UV y * 60 fract), flicker (hash(time)), slight vertex jitter.
### 22. neon-strip — emissive bar with 2-layer material (core bright + halo billboard), bloom-masked.
### 23. wet-ground — darkened albedo + blurred planar reflection fake (mirrored camera RT at 25% res) + ripple normals.
### 24. puddle-ripple — expanding normal rings on raindrop hits, 3–5 concurrent, 600ms.
### 25. rain-system — GPU streaks (instanced), wind vector, spawn box follows camera; splash ring pool on ground.
### 26. snow-system — instanced flakes, sine drift, accumulate decal near ground fade.
### 27. god-rays — screen-space radial blur from sun position (occlusion RT), intensity by view-sun angle.
### 28. fog-planes — layered soft-alpha planes for depth, subtle scroll.
### 29. heat-haze — UV distortion pass near fire: noise offset scaled by distance.
### 30. fire-shader — scrolling 2-octave noise, alpha ramp upward, color ramp orange→red→smoke.
### 31. electricity-arc — procedural bolt between points (midpoint displacement, 4 iterations), ttl=80ms flicker.
### 32. magic-orb — fresnel sphere + inner core sprite + orbiting sparks (3 instanced rings).
### 33. portal-swirl — polar UV vortex, edge glow, particles infalling.
### 34. toon-ramp — 3-band ramp texture on lighting: `vec3 ramp = texture(ramp, vec2(NdotL*0.5+0.5, 0))`.
### 35. outline-inverted-hull — back-face hull scaled 1.02 along normals, `side: BackSide`, black.
### 36. fresnel-rim — `pow(1 - dot(normal, viewDir), 3)` added to emissive for stylized pop.
### 37. posterize — color quantization post pass (levels=5) + slight dither.
### 38. pixelate — render at low RT res, `NearestFilter` upscale; grid overlay option.
### 39. palette-swap — indexed color LUT pass for enemy states (enrage = shifted LUT).
### 40. vignette-grain — vignette `smoothstep(1.3, 0.4, dist)` + animated grain ≤3% (taste, not noise).
### 41. luma-bloom — bright-pass threshold 0.82, 2-tap blur chain, additive ≤ 0.5 strength. ⚠ emissives only.
### 42. color-grade-lift — shadows tint cool, highlights warm (LUT or lift/gamma/gain), subtle.
### 43. underwater-wobble — sine UV distortion + blue tint + floating particles when camera submerged.
### 44. confetti-burst — instanced quads, gravity + flutter rotation, 2s, victory-only.
### 45. shockwave-ring — screen-space distortion ring expanding from center on big kills, 350ms.

⚠ Global VFX rules: pool everything spawned per-frame; additive materials `depthWrite:false`;
max concurrent emitters budget per scene; reduced-motion replaces shake/flash with tints.
