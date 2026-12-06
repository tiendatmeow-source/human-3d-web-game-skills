# Envelope recipes — 12 copy-ready Web Audio SFX

All recipes use the `blip()`/`noise()` primitives from SKILL.md. Tune within the
suggested ranges; verify by ear (T2/T3) and by code-checks (rigor layer).
Time budget per sound: < 2KB of code, no files.

## 1. Jump (rising, springy)
`blip({ type:'square', freq:220, freqEnd:660, dur:0.18, attack:0.003, decay:0.16, peak:0.25 })`
Variation: start freq ±20Hz. Pair with a 30ms triangle "spring" at 330Hz for texture.

## 2. Land / thump (low, short)
`blip({ type:'sine', freq:140, freqEnd:45, dur:0.12, attack:0.002, decay:0.11, peak:0.35 })`
Hard land: add noise burst 40ms through 900Hz lowpass.

## 3. Coin / pickup (two-note sparkle)
`blip({ type:'square', freq:988, freqEnd:988, dur:0.06, peak:0.22 })`
then `blip({ type:'square', freq:1319, freqEnd:1319, dur:0.14, peak:0.22 }, ctx.currentTime + 0.06)`
Golden rule: the 2nd note is the "value" note — higher = rarer.

## 4. Hit / damage (noise crack + body)
noise burst 50ms (white, 2kHz lowpass, peak 0.3) + `blip({ type:'triangle', freq:180, freqEnd:80, dur:0.1, peak:0.3 })`
Layered, fired together (see rules). Player hit adds a 60Hz sine thump.

## 5. Explosion (3 layers)
(a) noise swell: white noise, 100ms attack to peak 0.35, 400ms decay, lowpass sweep 2kHz→200Hz
(b) sub: `blip({ type:'sine', freq:90, freqEnd:35, dur:0.5, peak:0.4 })`
(c) crackle tail: amplitude-modulated noise, 600ms, peak 0.12

## 6. Footstep (short filtered noise, varied)
noise 35ms, lowpass 700–1200Hz (random), peak 0.1–0.14, pitchless. Alternate two
filter settings L/R steps. On grass: highpass 1.5kHz variant.

## 7. UI click (dry, tiny)
`blip({ type:'square', freq:1200, freqEnd:900, dur:0.035, attack:0.001, decay:0.03, peak:0.12 })`
Hover: 0.02s at 0.06 peak. Disabled: two 25ms squares at 300Hz.

## 8. Error / deny (flat buzz)
`blip({ type:'sawtooth', freq:220, freqEnd:165, dur:0.18, attack:0.004, decay:0.17, peak:0.18 })` ×2 (repeat at +0.14s).

## 9. Level-up / success (small arpeggio)
Square notes [523, 659, 784, 1047] at 80ms spacing, peak 0.22, each freqEnd=freq
(no sweep). Final note 2× duration. This is the "win" vocabulary — keep it unique.

## 10. Whoosh / dash (filtered noise sweep)
white noise 180ms through bandpass: frequency exponential 300→3000Hz, Q=1.2,
peak 0.18. Reverse for "arrival". Great for camera moves and transitions.

## 11. Ambient bed (procedural wind/room)
brown noise (integrate white) → lowpass 300Hz → gain LFO (0.05Hz, ±0.03 around 0.06).
Layer 2–3 beds at different LFO rates; never a static loop point. Keep total ≤0.1.

## 12. Countdown / tension tick
`blip({ type:'triangle', freq:660, freqEnd:660, dur:0.05, peak:0.2 })` at 1s (or
0.5s) intervals; final tick an octave up. Silence between ticks is the effect.

## Parameter quick table
| Sound | Type | Freq→End | Dur | Peak | Feel |
|---|---|---|---|---|---|
| jump | square | 220→660 | .18 | .25 | rising |
| land | sine | 140→45 | .12 | .35 | heavy |
| coin | square | 988→1319 | .2 | .22 | bright |
| hit | noise+tri | 2k LP + 180→80 | .1 | .3 | impact |
| explode | 3-layer | sweeps | .9 | .35 | big |
| click | square | 1200→900 | .035 | .12 | dry |
| error | saw | 220→165 | .18 | .18 | flat |
| whoosh | noise BP | 300→3000 | .18 | .18 | motion |
