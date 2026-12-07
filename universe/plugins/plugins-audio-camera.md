# Shelf 3 — Audio & camera plugins (45)

## Audio (1–27) — Web Audio unless noted

### 1. master-bus — master gain → compressor (threshold -18dB, ratio 4) → destination. All sounds through it.
### 2. bus-mixer — music/sfx/ui buses with persisted gains; mute = master gain 0 (persisted).
### 3. sfx-blaster — one-shot from oscillator+noise: ADSR envelope recipes in `webaudio-sfx`.
Params: attack 2–10ms, decay per sound type.
### 4. pitch-var — randomize playbackRate ±(4–8%) and gain ±2dB per hit; kills machine-gun repetition.
### 5. pool-voices — voice cap (e.g. 24), oldest-stolen policy; ⚠ never unbounded AudioBufferSourceNodes.
### 6. layered-footsteps — 2 layers: impact thud + surface texture (gravel/grass/metal); alternate variants per foot.
### 7. surface-router — material → sound set mapping (raycast hit object.userData.surface).
### 8. occlusion-fake — raycast player→source: blocked → lowpass 800Hz + gain -8dB.
### 9. distance-rolloff — `gain = clamp(1 - d/maxDist, 0, 1)^2` with maxDist per emitter.
### 10. reverb-send — ConvolverNode with generated impulse (1.2s decaying noise) on send bus; wet per zone.
### 11. ducking — music gain dips -6dB under dialogue/stinger, recovers 800ms after.
### 12. music-stinger — victory/defeat one-shot layered OVER music, then music resolves.
### 13. adaptive-music — 2–3 intensity layers (pad / drums / lead) crossfaded by game state (calm/combat/boss).
### 14. music-transition — crossfade layers over 1–2 bars; ⚠ schedule on the audio clock, not rAF.
### 15. heartbeat-lowhp — 2-thump loop, rate scales with health < 30% (1.2Hz→1.8Hz).
### 16. breathing-effort — sprint/jump exertion one-shots, throttled ≥1.5s apart.
### 17. reload-foley — 3-part sequence (mag-out, mag-in, rack) at fixed offsets 0 / 0.5 / 0.85 × reloadTime.
### 18. shell-casings — tiny metallic tinks at random 50–150ms after shot, pan randomized.
### 19. ui-click — dry tick 8ms, pitch up on confirm, down on cancel.
### 20. ui-hover — feathered whisper tick, gain ≤ -26dB (felt, not heard).
### 21. level-up-chime — 3-note arpeggio (root-fifth-octave), bell timbre, 0.9s.
### 22. countdown-tick — metronome ticks for wave countdown, final tick = downbeat of music re-entry.
### 23. ambient-bed — 2 layered loops (room tone + weather) offset lengths (e.g. 23s & 31s) to avoid phasing.
### 24. random-oneshots — scheduled ambience (creaks/drips/birds): Poisson-ish timer 8–20s, pan random, gain -20dB.
### 25. wind-layer — filtered noise, gain modulated by low-freq noise (0.05–0.1Hz).
### 26. radio-chatter — burst of bandpassed noise + AM stutter on squad events, 0.6s.
### 27. audio-unlock — resume AudioContext on first gesture; show "tap for sound" if suspended after start.

## Camera (28–45)

### 28. follow-smooth — `pos += (target - pos) * (1 - exp(-k*dt))`, k=6 (snappier 10 for combat).
### 29. look-ahead — offset camera toward velocity direction, clamp 1.2u, ease 0.5.
### 30. camera-bounds — clamp to arena AABB with soft margin (lerp near edges).
### 31. trauma-shake (camera) — from shelf-2 #14; camera offset only, never the simulated body.
### 32. recoil-spring — rotational kick + spring return: `kick += v; v -= k*kick*dt; v *= damp`.
### 33. sway-bob — walk bob: pos sine 0.03u @ step-rate, roll 0.4°; scales with speed; fades when idle.
### 34. landing-dip — dip camera 0.12u on landing scaled by fall speed, ease-out recovery 180ms.
### 35. fov-by-speed — FOV base 70 → +8 at max speed, lerp k=3; sprint adds +4 more.
### 36. punch-in-kill — brief FOV -4 + zoom on killshot, 120ms out.
### 37. orbit-slow — menu camera: slow orbit around landmark (0.02 rad/s), eased start.
### 38. dolly-reveal — scripted bezier dolly for intros (title/boss reveal), eased, skippable.
### 39. lock-on-frame — frame player + target: midpoint look, distance-scaled FOV clamp.
### 40. cinemachine-3rd — shoulder cam: follow + collision spherecast pull-in when walls intrude.
### 41. spectator-orbit — death cam: orbit death point 2u, look-at corpse/killer, 4s then UI.
### 42. screen-shake-reduce — settings 0–100% multiplies trauma output (default 70%).
### 43. camera-noise — subtle 2-axis perlin (amplitude 0.01u, 0.3Hz) idle life for cinematic shots.
### 44. transition-blend — camera state blend (menu→play): position/quaternion lerp 600ms ease-in-out.
### 45. hit-react-directional — camera kick along hit vector (small, decaying), distinct from trauma.

⚠ Camera rules: shake/kick applied as offsets AFTER pose math; all springs use dt-based
exponential smoothing (`1 - exp(-k*dt)`), never raw per-frame lerp (framerate-dependent!).
