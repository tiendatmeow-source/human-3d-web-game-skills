---
license: MIT
name: webaudio-sfx
description: >
  Synthesize game sound effects procedurally with the Web Audio API — jump, coin,
  hit, explosion, pickup, footstep, UI clicks, ambience — with zero audio files and
  zero licensing concerns. Envelope recipes (ADSR + oscillator/noise recipes) as
  copy-ready code, mixing rules (volume buses, headroom, autoplay unlock), and
  polish rules (layering, silence, dynamic variation). Use when a game has no
  sound, needs SFX without downloading assets, "add sound effects", "procedural
  audio", or when sourced audio is unavailable or off-style.
---

# WebAudio SFX — real sound, zero assets, zero license risk

A silent game feels unfinished; default beeps feel cheap. Procedural synthesis
solves both: sounds are code (your copyright), tuned to the game's style, tiny in
bundle size. This skill covers SFX; music generation is out of scope (source it
via `open-source-sourcing` or `threejs-audio-generator`).

## Core model (everything is an envelope)

Every sound = oscillator(s)/noise → **envelope** (ADSR) → optional **filter** →
gain (bus) → destination. The envelope IS the sound; the oscillator is the pitch.

```js
// master buses (create ONCE; persist mute + volumes in localStorage)
const master = ctx.createGain(); master.connect(ctx.destination);
const sfx = ctx.createGain(); sfx.connect(master);
const music = ctx.createGain(); music.connect(master);

function blip({ type='sine', freq=440, freqEnd=220, dur=0.15, attack=0.002,
                decay=0.12, peak=0.3, filterHz=null }, when=ctx.currentTime) {
  const t = when;
  const osc = ctx.createOscillator(); osc.type = type;
  osc.frequency.setValueAtTime(freq, t);
  osc.frequency.exponentialRampToValueAtTime(Math.max(1, freqEnd), t + dur);
  const g = ctx.createGain();
  g.gain.setValueAtTime(0, t);
  g.gain.linearRampToValueAtTime(peak, t + attack);           // A
  g.gain.exponentialRampToValueAtTime(0.0001, t + attack + decay); // D/S→R
  let node = osc;
  if (filterHz) { const f = ctx.createBiquadFilter(); f.frequency.value = filterHz; osc.connect(f); node = f; }
  node.connect(g); g.connect(sfx);
  osc.start(t); osc.stop(t + dur + 0.05);
}
```

Full recipes (12 sounds with exact parameters): `references/envelope-recipes.md`.

## The recipe rules

- **Pitch direction = meaning.** Rising pitch = gain/positive (coin, pickup);
  falling = loss/hit (damage, death). Players read this pre-consciously.
- **Attack 1–5ms for hits, 20–80ms for ambience.** Percussive sounds need snap;
  anything longer smears the impact.
- **Noise = texture.** White noise + fast decay = footstep/hit; lowpassed noise =
  wind/wave; bitcrushed noise = retro.
- **Variation kills repetition.** Randomize pitch ±5–10% and level ±1.5dB per play
  (seeded per session is fine); the same sample 10× is the audio version of
  grid-perfect placement (human-game-craft tells).
- **Layer, don't fatten.** One clean sound beats one loud sound. Big events =
  2–3 layers (thump + crack + tail) fired together — never one mega-waveform.

## Mixing & lifecycle rules

- **Buses: master → (music | sfx)**. Never connect nodes straight to destination.
- **Headroom:** peak 0.25–0.35 per SFX; total never clips (master ≤ 0.8).
- **Autoplay policy:** create/resume `AudioContext` on first user gesture; games
  must play muted until then and say so in one quiet line.
- **Mute is sacred:** persistent (localStorage), instant, covers buses, no sound
  bleeds through (verify in the verify loop with audio checks).
- **Pool or dispose:** repeated one-shots should reuse gain nodes or disconnect
  after `onended`; long sessions must not grow audio nodes (zero-guesswork check).
- **Dynamics:** the human layer's audio tells apply — silence before set-pieces,
  intensity tiers (footstep < pickup < hit < boss).

## Verify (rigor layer)

Playwright can capture audio state but not your ears: verify code-side (buses
exist, mute works, node count stable) and ask the user to listen at least once for
T3 builds. `verify_game.mjs` still guards the console while audio initializes.

## Pack integration (human-3d-web-game-skills v4)
- `game-router` loads this skill for sound work without assets (or when sourced audio is off-style). It pairs with `audio-design` (composition/mixing) and `threejs-audio-generator` (AI-generated audio) — recipes here are the zero-license, zero-download path.
- Rigor layer applies: audio node counts must stay stable (no growth over a session), mute must be verifiable in code, autoplay unlock must be gesture-safe — all checkable in the verify loop.
- Human layer applies: variation per play (anti-repetition), intensity tiers, silence as punctuation (`human-game-craft` audio tells).
