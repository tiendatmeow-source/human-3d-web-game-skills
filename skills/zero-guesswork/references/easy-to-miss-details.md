# Easy-to-miss details — the checklist a picky player feels but never names

Walk this list for every surface you touch before calling it done. A detail you
noticed and skipped counts as half-done work: fix it, or defer it explicitly with
a reason in the report.

## UI states (every interactive element)
- [ ] default · hover · pressed · focus-visible (keyboard!) · disabled · selected/active
- [ ] loading state (spinner/skeleton that matches the final layout — no shift)
- [ ] empty state (0 items: an intentional screen, not a blank box)
- [ ] error state (what the player sees when something fails — designed, not an alert())
- [ ] long content (name 3× longer than yours: wrap/ellipsis, never overflow the box)
- [ ] rapid double-click / key mashing (no double-fire, no desync)
- [ ] hover on touch (nothing important lives only in hover)

## Layout & responsive
- [ ] mobile portrait AND landscape; small screens (320px wide)
- [ ] notch/safe-area insets; no content under browser chrome or home bars
- [ ] touch targets ≥ 44px; spacing between adjacent targets
- [ ] no horizontal scroll anywhere; game canvas resizes with its container
- [ ] consistent spacing scale (4/8/12/16…), aligned baselines, equal icon strokes
- [ ] z-index ladder documented (HUD < modals < toasts), no random big numbers

## Accessibility (part of craft, not a checkbox)
- [ ] keyboard reachable and operable; focus order sane; focus never trapped (except modals, on purpose)
- [ ] contrast ≥ 4.5:1 for text; game-critical colors not the only signal
- [ ] prefers-reduced-motion honored (no camera shake, calmer speeds)
- [ ] audio mute control exists; mute persists; nothing autoplays loud

## Lifecycle & resources (the silent killers)
- [ ] every addEventListener removed on unmount; every RAF/setInterval cancelled
- [ ] ResizeObserver/MutationObserver disconnected; media listeners gone
- [ ] every geometry/material/texture/render-target disposed; renderer disposed
- [ ] scene changes don't stack scenes; restart leaves zero objects behind (count them)
- [ ] no per-frame allocations in useFrame/tick (no `new` in the hot loop)

## Data & edge cases
- [ ] 0 items · 1 item · max items; empty strings; emoji/CJK names; negative numbers
- [ ] localStorage guarded with try/catch (private mode, quota)
- [ ] save → load round-trips exactly (test it, don't reason about it)
- [ ] settings changes apply immediately AND survive reload
- [ ] time/delta spikes (tab was hidden): clamp dt, no physics explosion

## Gameplay edges
- [ ] pause when tab hidden / window blurred; resume without input burst
- [ ] death → respawn: no duplicate player, no ghost enemies, score correct
- [ ] restart from pause and from game-over both produce a clean world
- [ ] input during cutscenes/overlays does not move the player underneath
- [ ] difficulty/spawn numbers live in one config, tuned — not wild guesses

## Audio details
- [ ] volume buses (master/music/sfx); mute respected everywhere
- [ ] no audio before user gesture (autoplay policy); first tap unlocks cleanly
- [ ] long sessions don't stack audio nodes (pool or dispose)

## Perf details that show up late
- [ ] pixelRatio capped (≤2); shadows sized sane; texture sizes power-of-two
- [ ] instancing or pooling for repeated objects; no GC stutter from churn
- [ ] measured, not assumed: fps on a mid-tier mobile viewport at least once

## Copy & content details
- [ ] no placeholder strings anywhere (grep for TODO, lorem, "Item Name", "Test")
- [ ] consistent terminology (one of: "run" / "level" / "stage" — not all three)
- [ ] numbers in UI match the config values (a mismatch is a bug players feel)
- [ ] every string went through `game-humanizer` (router's done-step)
