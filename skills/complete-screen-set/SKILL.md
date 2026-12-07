---
license: MIT
name: complete-screen-set
description: >
  Every game ships a complete screen set — title, how-to, settings, pause,
  game over, victory, credits, loading — wired into one state machine with
  defined transitions, back behavior, and persistence. No orphan screens, no
  dead ends. Use when planning game UI, when a game lacks menus or states,
  "add a main menu", "settings screen", or when checking that a game's
  screen coverage is complete before shipping.
---

# Complete screen set — a game is a set of rooms, not one arena

Games without menus, settings, or endings read as tech demos. This skill is
the mandatory inventory: which screens exist, how they connect, and what each
must contain. The intake may trim screens — only with the user's consent.

## The inventory (default: all 8)

| Screen | Purpose | Must contain |
| --- | --- | --- |
| 1. Loading/boot | init + first paint | progress or honest spinner, game name |
| 2. Title | identity + entry | game name (display type), primary action, audio credit line, version |
| 3. How to play | teach | control map per device (PC glyphs vs touch icons), 3–5 rules max |
| 4. Settings | comfort | audio sliders, shake/flash toggles (accessibility), quality tier, sensitivity; persisted |
| 5. Gameplay HUD | play | per `premium-ui-craft` HUD rules + pause affordance |
| 6. Pause | breath | resume, restart, settings, quit-to-title; game state frozen (timers too!) |
| 7. Game over / Victory | consequence | result summary (score/wave/time), best score, retry / next / quit |
| 8. Credits | respect | sources, asset attributions (license-compliant per `open-source-sourcing`), made-with line |

Genre extras (add when relevant): level select/map, inventory/character,
shop, dialogue overlay, end-cutscene, save-slot select.

## State machine rules

- One explicit state enum drives everything (`BOOT, TITLE, HOWTO, SETTINGS,
  PLAYING, PAUSED, GAMEOVER, VICTORY, CREDITS`) — UI.show(screen) is called
  BY state transitions, never haphazardly.
- **Back behavior is defined everywhere:** Esc/Back button routes
  PLAYING→PAUSED, PAUSED→PLAYING (or TITLE on quit-confirm), menus→previous.
  No screen is a dead end; quitting asks "leave the run?" if progress would
  lose.
- **Pause really pauses:** dt, timers, spawns, audio ducking — all halted;
  resume with a short count-in or fade (no instant frame-killing ambush).
- Settings persist to `localStorage` (namespaced, versioned, validated on
  load — corrupt data falls back to defaults, never crashes).
- Transitions pass through one function (fade/slide via `premium-ui-craft`
  motion language) — no hard swaps.

## Screen completeness audit (before any "done")

- [ ] All 8 screens reachable by real input from boot
- [ ] Every screen: layout passes `premium-ui-craft` anti-cheap checklist
- [ ] Back/quit paths tested (including mid-run quit)
- [ ] Settings actually change the game (wire sliders to real values!)
- [ ] Game over → retry restarts CLEAN (state reset checklist: wave, ammo,
      health, spawns, camera, audio, input flags)
- [ ] Mobile screenshots of every screen (landscape) + rotate hint on portrait
- [ ] Best score loads and updates (localStorage write verified)

## Pack integration

Screens are planned from `game-intake` answers; visual standard from
`premium-ui-craft`; mobile obligations from `mobile-web-controls`; copy from
`game-humanizer`; save/settings persistence from `save-systems`. The state
machine itself is a `ai-mistake-traps` hotspot (restart-reset bugs, pause
leaks) and is verified by `zero-guesswork`'s real-input Playwright pass —
every screen screenshotted, every transition driven by actual clicks/keys.
