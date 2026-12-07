---
license: MIT
name: distance-rolloff
description: >-
  Distance rolloff. gain = clamp(1 - d/maxDist, 0, 1) squared with per-emitter max distance. Params: curve=squared. Use when 3D audio
---

# Distance rolloff

gain = clamp(1 - d/maxDist, 0, 1) squared with per-emitter max distance.

**Params:** `curve=squared`

**Use when:** 3D audio

## Pack integration

Micro-skill in the `universe/` library (category: audio). Read alongside its category deep skills and `game-plugin-library` shelves; verify every application the `zero-guesswork` way. Seed provenance: curated for human-3d-web-game-skills v7.
