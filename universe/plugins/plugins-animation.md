# Shelf 7 — Animation & effects plugins (45)

### 1. ease-library — easeOutCubic/Back/Elastic/InOutQuad one-liners (shelf-4 #12); never linear on visible motion.
### 2. tween-mover — position/rotation/scale tween with ease + real-time duration + kill-on-dispose.
### 3. stagger-reveal — N elements enter with i×60ms delay, translateY 12px + fade.
### 4. loop-bounce — sine y-bob: `y = base + sin(t*freq)*amp`; amp=0.02–0.06 for idle life.
### 5. squash-land — on impact: scaleY 0.82, scaleXZ 1.12, ease-out recovery 180ms.
### 6. anticipation-pull — wind-up 200–400ms opposite the action before every attack/dash.
### 7. follow-through — appendages trail: per-joint spring (stiff 120, damp 14), 3-joint chains.
### 8. overshoot-settle — target reached with +6% overshoot then settle (easeOutBack, 300ms).
### 9. stagger-bones — sequential joint delays down a chain (spine→neck→head: 40ms steps).
### 10. look-at-slerp — head/eye aim: quaternion.slerp toward target, clamp yaw ±70°, pitch ±30°.
### 11. blink-timer — random 2.5–6s blinks: scaleY 0.1 for 80ms on eye group.
### 12. breathing — chest scale 1±0.015 at 0.25Hz; idle only.
### 13. tail-spring — verlet chain (5–8 points) with gravity + parent constraint (shelf-5 style, <10 lines/chain).
### 14. cloth-verlet — grid points + distance constraints + gravity; 3 iterations; pinned edge.
### 15. hair-strand — 3–6 point chains with sphere collision vs head.
### 16. antenna-wiggle — spring joint, stiff 200, damp 8, driven by parent velocity.
### 17. foot-plant-ik — raycast under each foot → two-bone IK target; pelvis drops by min offset; foot rotation clamp 35°.
### 18. foot-ik-blend — IK weight = grounded ? 1 : 0 with 150ms crossfade (avoids pop).
### 19. two-bone-ik — law-of-cosines solver for thigh+shin or upper+forearm; pole vector for knee/elbow direction.
### 20. fabrik-chain — FABRIK iterations 5–10 for tentacles/tails/ropes; joint limits via angle clamp per iteration.
### 21. aim-offset — upper-body additive rotation from look direction (−40°..40° mapped to blend).
### 22. lean-into-turn — body roll = clamp(angularVelocity × k, −12°, 12°), spring recovery.
### 23. procedural-shake-head — no-noise-no: layered noise (0.5Hz + 2Hz, tiny amp) for handheld/idle realism.
### 24. hit-react-additive — on hit: additive pose toward hit vector, decay 300ms (best procedural entry point!).
### 25. ragdoll-lite — verlet skeleton points + bone-length constraints; enable on death only.
### 26. motion-trail — ribbon of past transforms (16 samples), alpha taper (shelf-2 #10) on fast moves.
### 27. speed-warp — playbackRate ∝ velocity/clip-speed on locomotion clips (kills foot sliding).
### 28. blend-1d — speed blend: weights = distance to clip speeds, normalized (idle/walk/run).
### 29. blend-2d — speed×direction blend (8 clips on compass points), barycentric weights.
### 30. clip-crossfade — action.crossFadeFrom(prev, 0.25s) on every state change; never hard clip swap.
### 31. additive-pose — THREE.AnimationUtils.makeClipAdditive for lean/aim layers over base clips.
### 32. root-motion-extract — sample root bone delta per frame, apply to controller; hybrid: RM for stops/turns.
### 33. anim-event-hooks — clip.time markers emitting onHit/onFootfall/onFire events (effects attach here).
### 34. mixer-dispose — stop all actions + mixer.uncacheRoot on teardown (leak trap #19 sibling).
### 35. char-fade-death — dissolve shader (shelf-2 #17) or scale-sink 0.6s + ragdoll handoff.
### 36. spawn-pop — scale 0→1.06→1 with overshoot + dust ring (shelf-2 #7).
### 37. telegraph-anim — pre-attack: emissive ramp + pose windup ≥400ms (boss-design grammar).
### 38. effect-timeline — small sequencer: `at(t, fn)` list driven by one clock (set pieces, intros).
### 39. camera-cut — timeline camera cuts with 2-frame black or 1-frame freeze (cinematic language).
### 40. slow-mo-ramp — timeScale 1→0.3 over 120ms, hold, ramp back over 400ms (real-time restore timer!).
### 41. screen-space-trail — afterimage pass (previous frame blended 8%) for dash/ult moments.
### 42. particle-emitter-anim — burst(count, spread, speed) + cone(direction) + lifetime jitter ±20%.
### 43. gpu-trail-strip — instanced strip quads oriented to velocity; 32 segments; additive.
### 44. decal-fade — decals fade alpha over ttl then return to pool (shelf-2 #4).
### 45. reduced-motion-alt — `matchMedia('(prefers-reduced-motion)')` → replace shake/slow-mo with tints.

⚠ Animation rules: springs and smoothing are dt-based (`1-exp(-k*dt)`); hit-stop and slow-mo use
REAL-TIME restore timers; every loop's first/last frame must match (pelvis, feet, spine); animate
hierarchy from joint pivots — never move a mesh meant to rotate around its center.
