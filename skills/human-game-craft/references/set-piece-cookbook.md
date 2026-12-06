# Set-piece cookbook — 12 memorable moments with implementation notes

A set-piece is the moment a player describes to a friend (human-game-craft Part 2.4).
Pick ONE that fits the game's verb and art-direction canvas. Implement with the
skills you already have — listed per entry.

1. **The collapse** — a landmark falls/stops the route behind you (level-design +
   procedural destruction via swap-remove + dust VFX from `threejs-aaa-vfx-builder`).
   Note: camera shake via trauma (game-math-recipes), hit-stop 80ms at start.
2. **The reveal** — fog/mountain/door opens onto the whole world (camera-systems:
   slow dolly + FOV widen 8°; fog color script shift; music: silence → bed).
3. **The chase** — scripted pressure from behind for 20–30s (spawn pressure curve in
   config; guaranteed fair gaps; whoosh SFX per proximity tier).
4. **The lighting shift** — the same space becomes another mood mid-level (light
   color/intensity lerped over 2s; `human-game-craft` palette rules hold both moods).
5. **The flood/storm** — rising hazard that rewrites the play space (procedural-gen
   water plane + climb-to-safe-zones; audio bed layers up).
6. **The quiet room** — deliberate silence and rest between pressures (audio-design:
   drop all layers; one detail object with lore via `game-humanizer`).
7. **The mirrored boss intro** — the boss does YOUR move back (game-ai: telegraphed
   copy of the player verb; UI: no HUD for 3 seconds).
8. **The long fall** — vertical set-piece with control restraint (camera behind,
   wind whoosh layer; land = hit-stop 100ms + trauma 0.6 + squash).
9. **The platform ride** — a moving set with a view (level-design: curated camera
   framing; enemies as spectators, not threats, for 10s).
10. **The betrayal of physics** — gravity flips / the room rotates (input-systems:
    controls stay the same, world changes; 1.5s transition with easeInOut).
11. **The handoff** — the toy you mastered becomes the tool (e.g., dash → bridge):
    gameplay-systems: recontextualize, don't add a new verb.
12. **The ending rhyme** — the last shot mirrors the first (title/ending composition
    match; `game-humanizer` closing line — cookbook pair #12 pattern).

## Selection rules
- Fits the core verb (a set-piece that uses a verb the player never used is noise).
- 20–60 seconds long. Longer = cutscene; shorter = moment, not a set-piece.
- Playable, not cinematic-only: the player acts inside it.
- Budget: one per level arc; one "hero" set-piece per game (the memory anchor).
- After implementing: Human Review Q1 must now answer itself (rubric row 1 → ≥4).
