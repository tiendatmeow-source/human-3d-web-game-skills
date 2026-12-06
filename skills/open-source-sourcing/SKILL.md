---
license: MIT
name: open-source-sourcing
description: >
  Find, vet, and use open-source game assets and code from reputable sources:
  curated catalog of CC0/CC-BY/MIT libraries (Kenney, Poly Haven, Quaternius,
  OpenGameArt, Khronos glTF samples, freesound, game-icons, three.js examples),
  a license decision tree that refuses NC/ND/unknown terms, attribution workflow
  (CREDITS.md + ASSETS.md manifest), and a fetch_asset.py script that downloads
  assets and records license + sha256 at fetch time. Use when the game needs
  models, textures, HDRIs, audio, fonts, icons, or reference code "from the
  internet", "free assets", "open source", "CC0", or when the user asks to source
  game resources instead of generating them.
---

# Open-Source Sourcing — vetted assets, clean licenses, recorded provenance

A game needs real assets at some point. Sourcing is not "download and drop in":
an unvetted asset is a license time bomb and often an art-direction clash. This
skill gives the pack a trusted pipeline: **find → vet license → fetch + record →
integrate → attribute**.

## The rules (before any download)

1. **License first.** Decide the license BEFORE the file touches the project.
   Allowed by default: **CC0, MIT, Apache-2.0, BSD, OFL, CC-BY** (with attribution).
   Refused by default: **NC** (non-commercial), **ND** (no-derivatives), **"free
   to use" without a stated license**, custom licenses you have not read.
2. **Record at fetch time** — `scripts/fetch_asset.py` writes the ASSETS.md entry
   (name, source URL, author, license, sha256, date) as it downloads. Never
   "add credits later"; later never happens.
3. **Attribution is not optional for CC-BY** — author + license link in CREDITS.md
   and, where the game has one, the credits screen. CC0 gets a courtesy line.
4. **Art direction is a filter** (human-game-craft): an off-style asset is rejected
   even if its license is perfect. One canvas sentence kills most candidates.
5. **Derivatives inherit.** Editing a CC-BY-SA asset makes the derivative share-alike
   — check compatibility before shipping modified copyleft content in a closed game.
6. **Code ≠ assets.** For source code, MIT/Apache/BSD are fine; GPL in a web game
   is a decision to discuss with the user, not a silent include.

Full catalog: `references/source-catalog.md`. License decision tree + attribution
templates: `references/license-rules.md`.

## The workflow

```
1. List what the game actually needs (per art-direction canvas) — 5 items, not 50.
2. Search the catalog top-down: CC0 aggregators first (Kenney, Poly Haven,
   Quaternius), then per-license sites (OpenGameArt, freesound, Sketchfab CC0).
3. Vet: license page read in full + style match vs the canvas + format sane
   (glTF/GLB preferred; textures power-of-two; audio ogg/mp3).
4. Fetch with the script (records provenance):
   python <pack>/skills/open-source-sourcing/scripts/fetch_asset.py \
     <url> --name rock_moss_01 --license CC0 --author "Poly Haven" \
     --source https://polyhaven.com/a/rock_moss_01 --out assets/models
5. Integrate: compress (gltf-transform: Draco/meshopt/KTX2) and normalize scale.
6. Attribute: CREDITS.md updated by the script; verify entry completeness.
7. Human-layer check: the asset family passes the variation/coherence rules.
```

## Anti-patterns

- **"I found it on Google."** Search results are not licenses. Read the license.
- **Attribution backlog.** "I'll credit later" → ship with missing credits → takedown.
- **Asset hoarding.** 200 downloaded models and a game that uses 6. Source per need.
- **Style soup.** Five free packs, five art styles — the canvas decides, not the deal.
- **Silent license upgrades.** CC-BY is not CC0. "Free download" is not "free to use".
- **Hotlinking.** Host assets with the game; external URLs rot and leak traffic.

## When to generate instead (and vice versa)

- Need one hero asset with a very specific look → generate (`threejs-3d-generator`,
  `create-game-assets`) and own the result.
- Need a crowd of common props (rocks, trees, crates) → source CC0 families
  (consistent sets beat one-off generation).
- Need reference code for a technique (shaders, controllers) → source from the
  code list (three.js examples, pmndrs, Babylon) and adapt with attribution.

## Pack integration (human-3d-web-game-skills v4)
- `game-router` loads this skill when assets/code must come from the internet instead of generation. Sourced assets then pass the human layer like any asset: `human-game-craft`'s art-direction canvas is a hard filter (style beats license-perfect).
- Provenance is a rigor concern: `scripts/fetch_asset.py` records ASSETS.md at fetch time (zero-guesswork "never backfill later"), and the release checklist (`zero-guesswork/references/release-readiness.md`) blocks shipping with incomplete credits.
- Prefer sourcing for crowds of common props (consistent CC0 families); prefer generation (`threejs-3d-generator`, `create-game-assets`) for hero assets with a specific look.
