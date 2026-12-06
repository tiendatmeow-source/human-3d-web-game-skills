---
license: MIT
name: mobile-web-controls
description: >
  Fullscreen landscape mobile controls for web games: fullscreen + orientation
  lock with iOS rotate-hint fallback, dynamic virtual stick, look-drag clamps,
  thumb-zone button arcs, coarse-pointer gating, and safe-area handling — with
  the Playwright touch pass to prove it. Use when building or verifying mobile
  web game controls, "fullscreen on phone", "landscape lock", "touch controls",
  "virtual joystick", or any mobile-first browser game.
---

# Mobile web controls — thumbs first, fallbacks always

Mobile is not "desktop with taps". Three hard platform facts shape everything:
fullscreen requires a user gesture, orientation lock is unsupported on iOS
Safari, and thumbs own two bottom arcs of a landscape screen.

## Fullscreen + landscape lock (with graceful truth)

1. Request fullscreen **inside a user-gesture handler** (the start button):
   `document.documentElement.requestFullscreen()` in try/catch.
2. On `fullscreenchange`, attempt
   `screen.orientation.lock('landscape')`. Desktop Chrome throws
   `TypeError`-ish refusals; iOS Safari lacks the API entirely → both must
   degrade silently.
3. **Rotate-hint fallback** (mandatory where lock fails): an overlay
   ("Turn the phone sideways") driven by `matchMedia('(orientation: portrait)')
   + resize`, shown only while playing and only on coarse pointers.
4. Provide a persistent **FULL SCREEN** button as a manual path — users
   leave fullscreen by accident constantly.
5. Respect `prefers-reduced-motion` for shake/flash; respect `safe-area-inset-*`
   for notches (extend HUD padding, never let buttons live under the notch).

## Touch UI geometry (landscape, ~5.5–6.7")

| Element | Placement | Size |
| --- | --- | --- |
| Move stick | left half, **dynamic origin** (appears where the thumb lands) | ~120px travel radius |
| Look | right half drag; per-move delta clamped (±160) like mouse look | whole right half |
| FIRE | bottom-right thumb arc | ≥ 84px diameter |
| JUMP / RELOAD | arcs beside FIRE (priority = distance from thumb rest) | ≥ 72px |
| Pause / FS | top corners | ≥ 44px tap |

Rules: `touch-action: none` on the game surface; multi-touch tracked by
`pointerId`/`touch.identifier` (stick pointer ≠ look pointer ≠ button
pointer); buttons fire on `pointerdown` (not up) for responsiveness; no
double-tap zoom (`user-scalable=no` + touch-action).

## Gating: controls must know the device

- Show touch controls under `@media (pointer: coarse)` **plus** a
  `body.playing`-class gate — a desktop must never see virtual buttons
  (they cover the mouse-driven frame).
- Detect nothing by user-agent; `pointer: coarse` + `maxTouchPoints` are
  sufficient and honest.

## The touch test pass (Playwright)

- Device emulation: landscape viewport (e.g. 844×390), `hasTouch: true`,
  `isMobile: true`.
- Drive real taps: tap start button (fullscreen request fires), tap-and-hold
  FIRE (ammo must decrement in `__gameState`), drag look (yaw/pitch change,
  clamped), stick drag (position changes).
- Screenshot both **portrait** (rotate hint visible) and **landscape**
  (controls visible, HUD clear of thumbs). Read both.

## Pack integration

Extends `input-systems` and `fps-shooter` to the thumb; verified by
`webgl-screenshot-debugging` (the touch frame is read like any other) and
`zero-guesswork` (every fallback try/caught and tested headless). Text on
controls and hints goes through `game-humanizer` ("Turn the phone sideways",
never "PLEASE ROTATE YOUR DEVICE!!!").
