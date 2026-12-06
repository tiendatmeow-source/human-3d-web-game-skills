# The AI-game tells — full catalog (detect + fix)

Five families. A build carrying 3+ unfixed tells across families reads as generated
no matter how good the code is. Full-text companion: `game-humanizer`'s
`references/tell-patterns.md` for words; this catalog is for everything else.

## A. Visual tells

| # | Tell | Detect | Fix |
|---|------|--------|-----|
| A1 | Grid-perfect placement | Equal spacing between ≥4 objects | Seeded jitter (pos ±15%, rot ±10°), clusters of odd counts |
| A2 | Identical repetition | Same mesh + rotation + scale ≥3× | 3–5 variants, mirrored copies, scale 0.8–1.25 |
| A3 | Default material grey | `MeshStandardMaterial` with default roughness/metalness | Write the material language; every surface maps to one line of it |
| A4 | Untextured color blobs | Color-only materials on hero objects | Procedural or authored maps; at least roughness variation |
| A5 | Flat lighting | Ambient + single directional, no mood | Key/fill/rim intent; warm-cool contrast; shadow direction legible |
| A6 | Even exposure everywhere | No bright/dark zones | Light the subject, dim the rest; pools of light, not a wash |
| A7 | Palette soup | >6 dominant hues, or purple+cyan+neon default | 1 anchor + 1 accent + neutrals, written in the canvas with hex |
| A8 | Over-bloom beauty | Bloom on sky/white surfaces | Emissive-only bloom (lamps, magic, UI glow); high threshold, low strength |
| A9 | No focal point | Eye lands nowhere on first frame | Leading lines, contrast on subject, frame the hero |
| A10 | Greybox shipped | Programmer art in final build | Art pass is part of done; primitives get bevels, color, real ground |
| A11 | Stock asset clash | 5 styles in one scene | One art-direction sentence rejects off-style assets at import |
| A12 | Symmetric arena | Mirror halves with no events | Asymmetry with a reason (collapse, river bend, boss scar) |
| A13 | Fog as wallpaper | Uniform fog hiding distance | Fog with a color script (near cool → far warm), matches sky |
| A14 | Sticker UI | Flat 2D panels floating on 3D with no anchor | Anchor UI in the world (wrist panel, signposts) or design it as part of the frame |

## B. Design tells

| # | Tell | Detect | Fix |
|---|------|--------|-----|
| B1 | Feature-checklist game | ≥5 systems, none tuned | One loop deep; cut features that don't serve the verb |
| B2 | Difficulty from randomness | Deaths with no lesson | Tune numbers in one config; test the first 60s and the first death |
| B3 | Difficulty curve flat | Minute 1 == minute 10 | Introduce verbs/pressure on a schedule; one spike per arc |
| B4 | Menu as config panel | Raw names, enum values visible | Settings read like a game ("Difficulty: Rough"), via `game-humanizer` |
| B5 | Manual-style tutorial | "Press W to move" wall of text | Teach-by-play; one line at the moment of need |
| B6 | Empty reward loop | Coins with nothing to buy | Rewards change verbs (new move, new route), not just numbers |
| B7 | Uniform density | Same enemy/item count per area | Density map: quiet zones before set-piece, pressure after |
| B8 | Save/progress guesswork | Player unsure what persists | Explicit save feedback ("Saved — Lighthouse") |
| B9 | Placeholder content shipped | "Item Name", "TODO", lorem | Text sweep (`game-humanizer`) before QA, never after release |

## C. Motion & feel tells

| # | Tell | Detect | Fix |
|---|------|--------|-----|
| C1 | Linear motion | Objects snap/lerp at constant rate | Eased tweens everywhere (overshoot=pop, ease-out=settle) |
| C2 | No anticipation/follow-through | Attacks start instantly, end instantly | 3-part moves: anticipate → act → recover |
| C3 | No impact feedback | Hits change only HP | `game-feel`: shake + hit-stop + flash + knockback, tiered |
| C4 | Floaty or instant jump | No variable height, no hang | Gravity tuning, variable jump, coyote time, buffer |
| C5 | Camera glued | Camera never breathes | Lag, subtle bob, impact push; `camera-systems` |
| C6 | Stiff characters | No idle variation | 2–3 idles, look-ats, weight shifts |

## D. Audio tells

| # | Tell | Detect | Fix |
|---|------|--------|-----|
| D1 | One loop, one volume | Music never changes | Dynamic layers; drop before set-piece |
| D2 | Default beeps | UI/menu SFX are raw synth blips | Warm the palette; match material language (wood vs metal) |
| D3 | No silence | Constant noise | Silence is punctuation; use it before events |
| D4 | Mono impact | Big hit == small hit sound | Stack 3–5 layers on big events only |

## E. Flow & release tells

| # | Tell | Detect | Fix |
|---|------|--------|-----|
| E1 | No memorable moment | Nothing to describe to a friend | Design one set-piece (Part 2.4) |
| E2 | First minute is a lobby | Menu → settings → tutorial before play | Hands on the verb within 15 seconds |
| E3 | Ending is a score screen | No closure beat | One closing image/line that rhymes with the opening |
| E4 | Uniform pacing | Same intensity every minute | Quiet → pressure → release map per level |
