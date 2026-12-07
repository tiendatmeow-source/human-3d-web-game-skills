---
license: MIT
name: game-intake
description: >
  Mandatory pre-build questionnaire: never write game code before asking the
  user the intake questions — device (PC vs mobile), art style (realistic vs
  stylized), genre, screens, controls, audio, difficulty, and perf targets.
  Device answers hard-wire requirements (mobile = full HUD + auto fullscreen
  landscape). Use when the user requests a game, a demo, or any playable
  experience, before any planning or code, or when the brief is missing
  device, style, or scope.
---

# Game intake — ask before you build

Building first and asking later is how AI wastes hours on the wrong game. The
intake is a HARD GATE: no planning file, no asset, no code line exists before
the questionnaire is answered. Ask via the ask-user UI with options (fast to
answer), free text always available.

## The questionnaire (in this order — group 1 is mandatory)

**Group 1 — the two answers that rewire everything**

1. **Device?** — `PC / laptop` · `Phone / tablet` · `Both`
   - PC → keyboard + mouse, desktop composition, click-to-lock-pointer UX.
   - **Mobile → HARD requirements: complete touch HUD (stick, action buttons,
     health/ammo/score), auto fullscreen + landscape lock on start, portrait
     rotate-hint fallback, safe-area handling, ≥84px targets.**
   - Both → build mobile-complete, desktop-embellished.
2. **Art style?** — `Realistic` · `Stylized` (and which: cel / painterly /
   low-poly clean / neon / retro) · `Mixed` — this sets the quality bar from
   `art-style-mastery`; nothing ships below the chosen bar.

**Group 2 — the shape of the game**

3. **Genre & core loop?** — FPS / RPG / platformer / puzzle / survival /
   strategy / rhythm / other (one sentence of the loop).
4. **Theme / world?** — setting, mood, references ("like X but Y").
5. **Single-player or multiplayer?** (and local/online).

**Group 3 — the experience edges**

6. **Screens beyond gameplay?** — confirm the `complete-screen-set`
   (title, how-to, settings, pause, game over, victory, credits) or trim with
   consent.
7. **Controls?** — anything unusual (gamepad, one-hand, accessibility needs).
8. **Audio?** — music yes/no, SFX style, mute expectations.
9. **Difficulty & session length?** — casual/hardcore, 5-minute or 50-minute
   sessions (this paces `progression-systems`).
10. **Success bar?** — "fun prototype" / "shippable" / "premium" → maps to
    the `iterate-to-peak` target score.

## Rules

- **Ask, do not assume.** Missing an answer = ask; never fill gaps with
  guesses (that is `zero-guesswork` Pillar 1 applied to design).
- **Two hard wires:** device → control/HUD/fullscreen contract; style →
  quality bar. Both are re-checked at every verify cycle.
- **Record the answers** in the project note (GAME-NOTE.md) as the Contract
  section — future sessions re-read it instead of re-asking.
- Fast path: if the user's request already contains the answers ("mobile
  realistic FPS"), confirm only the missing groups in ONE question batch —
  never a questionnaire the user already answered.

## The contract record

```
INTAKE — <game> <date>
device: <PC|mobile|both> → <control/HUD/fullscreen obligations>
style: <realistic|stylized:x> → <quality bar per art-style-mastery>
genre/loop: …   theme: …   screens: …   controls: …   audio: …
difficulty/session: …   success bar: <prototype|shippable|premium>
```

## Pack integration

First gate of `game-router` (routing depends on these answers), feeds
`art-style-mastery` (style bar), `complete-screen-set` (screens),
`mobile-web-controls` (device contract), `premium-ui-craft` (HUD scope), and
`quality-first` (success bar + the one-hour floor applies regardless).
Verified like everything else — by `zero-guesswork`.
