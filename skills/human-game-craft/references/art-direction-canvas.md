# Art-direction canvas — template + three filled examples

Write yours before building. Keep it visible (project note, top of the scene file).
Every asset/light/effect is judged against it; violations get flagged.

## Template

> **World:** [place + time, concrete — "a flooded shopping mall in 2087", not "a sci-fi city"]
> **Mood:** [3 adjectives maximum]
> **Palette:** anchor `#hex` + accent `#hex` + neutral `#hex`
> **Material language:** [every surface must fit one of these lines: e.g. "matte painted metal · wet concrete · warm practical lights"]
> **Camera:** [distance, angle, energy]
> **Reference touchstones:** [2 named things — a film, a real place, another game]
> **We do NOT:** [3 explicit refusals]

## Example 1 — "Low-poly cozy" (mobile farming/runner)

> **World:** A terraced tea valley at harvest, late afternoon.
> **Mood:** warm, busy, fragrant.
> **Palette:** anchor `#7A9B5E` (leaf green) + accent `#E8A33D` (harvest amber) + neutral `#F3EDE2` (rice paper).
> **Material language:** matte low-poly, flat-shaded, no gloss anywhere; cloth weave on sacks; steam as soft billboards.
> **Camera:** third-person, slightly high, gentle lag, never cinematic-crash.
> **Reference touchstones:** Studio Ghibli's *My Neighbor Totoro* countryside; the terraces of Mù Cang Chải.
> **We do NOT:** neon, bloom on the sky, purple shadows, more than 3 hues per frame.

## Example 2 — "Neon arcade" (fast runner/shooter)

> **World:** A rain-slicked elevated highway loop at 2 a.m., 2087.
> **Mood:** electric, reckless, lonely.
> **Palette:** anchor `#1B1F3B` (night indigo) + accent `#FF4D6D` (tail-light pink) + neutral `#8892B0` (wet asphalt grey).
> **Material language:** wet asphalt (high roughness variation), painted metal with wear, emissive strips ONLY on interactive things.
> **Camera:** low, close, FOV widens with speed; camera shake reserved for crashes.
> **Reference touchstones:** *Blade Runner 2049* highway shots; *Thumper*'s readability at speed.
> **We do NOT:** bloom on everything (emissive-lamps only), daylight palettes, UI as translucent flat rectangles.

## Example 3 — "Grounded survival" (first-person, PC)

> **World:** A tidal flat with beached trawlers, north coast, overcast morning.
> **Mood:** exposed, practical, quiet.
> **Palette:** anchor `#5C6B73` (slate sea) + accent `#C96F4A` (rust orange) + neutral `#E0D6C8` (bone).
> **Material language:** rusted steel, wet rope, salt-stained canvas; PBR with real roughness maps; nothing shiny-clean.
> **Camera:** first-person, head-bob subtle (≤ 4mm), no FOV kick except sprint.
> **Reference touchstones:** *The Long Dark*'s restraint; BBC coastal documentaries' flat light.
> **We do NOT:** lens flare, god rays through clouds, saturated sunsets, HUD chrome beyond a diegetic watch.

## How to use during a build

1. Paste the canvas into `GAME-NOTE.md` (Constraints section).
2. When importing or generating an asset, check: which material-language line does
   it fit? If none — retouch or reject.
3. When adding a light/effect, check "We do NOT" first; most overreach dies there.
4. In the Human Review, Q5 scores palette/material coherence against this canvas.
