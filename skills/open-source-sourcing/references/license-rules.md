# License decision tree + attribution templates

## Decision tree (run before every fetch)

```
Is the license stated on the asset's own page?
├─ NO  → STOP. "Free", "no copyright", "use freely" without a license = refuse
│        (or ask the user to accept the risk explicitly).
└─ YES → Which license?
   ├─ CC0 / public domain     → ALLOW. Courtesy credit (no legal need).
   ├─ MIT / Apache-2.0 / BSD  → ALLOW (code). Keep the license notice file.
   ├─ OFL                     → ALLOW (fonts). Keep copyright notice in CSS.
   ├─ CC-BY (any version)     → ALLOW with attribution. Record author + license
   │                            URL NOW (fetch_asset.py does it). Credit screen.
   ├─ CC-BY-SA                → ALLOW only if the game can stay share-alike on
   │                            the derivative. Ask the user for closed/commercial.
   ├─ CC-BY-NC / CC-BY-ND     → REFUSE by default. NC blocks commercial, ND blocks
   │                            adaptation (compression = adaptation risk).
   ├─ Custom ("itch license") → READ it fully. Classify into the rows above.
   └─ GPL / AGPL (code)       → ASK the user. GPL in a shipped web game is a
                                copyleft decision, not a default.
```

## What counts as "adaptation" (why ND and sloppy edits matter)
Compression (Draco/KTX2), retopology, format conversion, texture downscale, and
atlas packing can all count as derivatives. If a license forbids derivatives, do
not process the asset — or ask the user.

## Attribution templates (CREDITS.md / credits screen)

```markdown
## Art
- "Forest Kit" by Quaternius — CC0 — https://quaternius.com/packs/ultimatenature.html
- "Rock Moss 01" texture by Poly Haven — CC0 — https://polyhaven.com/a/rock_moss_01

## Audio
- "Impact Metal Heavy" by Kenney — CC0 — https://kenney.nl/assets
- "Explosion Boom 04" by [Author] — CC-BY 3.0 — https://freesound.org/s/123456/ —
  modified (trimmed + normalized)

## Fonts
- "Pixelify Sans" by [Author] — OFL — https://fonts.google.com/specimen/Pixelify+Sans

## Code
- Adapted from three.js example "webgl_loader_gltf" — MIT — https://github.com/mrdoob/three.js
```

CC-BY checklist per entry: **name of author · license name + version · source URL ·
note of modifications** (modifications must be stated).

## CREDITS.md file rules
- Lives at the project root; the build's credits screen reads from it (or is kept
  in sync manually — checked in the release checklist).
- `fetch_asset.py` appends entries automatically; never delete rows, mark
  "removed" instead (audit trail).
- Group by Art / Audio / Fonts / Code / Tools.

## Common traps
- **"Editorial use only" / "personal use"** assets (many "free" sites) → refuse.
- **Attribution inside a README nobody ships** → put it in the game's credits too.
- **Assuming a pack is one license** (Kenney is CC0; some Itch packs mix) → per asset.
- **AI-generated assets from a service** → check that service's commercial terms
  (Tripo, etc. output rights vary by plan), record "generated with X" in CREDITS.
- **Stock photos as textures** → most stock licenses forbid game use. Use CC0 scans.
