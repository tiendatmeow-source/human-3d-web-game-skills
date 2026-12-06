# The Playwright verify loop — see the game, then fix it

Run this loop **during** the build after every player-visible change, and once more
before any report. Not only at the end. Screenshots are the truth about pixels.

## The loop

```
1. dev server up (npm run dev — keep it running in a process, not one-shot)
2. node <pack>/skills/zero-guesswork/scripts/verify_game.mjs http://localhost:5173 --out qa
3. READ qa/desktop.png and qa/mobile.png (open as images) + qa/report.json
4. triage:
   - console errors      → fix NOW (Pillar 4), then re-run
   - console warnings    → fix NOW (they rot into bugs), then re-run
   - page errors         → fix NOW
   - failed requests     → fix or explain (missing asset is a bug, not noise)
   - blank canvas        → fix rendering, then re-run
   - visual problems     → fix what you SEE: overlap, clipping, misalignment,
                           wrong colors, layout shift, unreadable text
5. re-run until: 0 errors, 0 warnings, screenshots reviewed and acceptable
6. keep the final qa/ folder as evidence; name it qa-<feature> when iterating
```

## How to read a screenshot (actually look)

- **First 3 seconds:** where does the eye go? Is the game visible and framed right?
- **Text:** any clipping, overlap, tiny fonts, contrast failures?
- **Canvas:** is content rendered (non-blank, correct size, not stretched)?
- **Compare with intent:** does this match the art-direction canvas in
  `human-game-craft`? Palette? Material language?
- **Mobile:** is the HUD in safe areas? Touch targets big enough? Portrait FOV sane?

If you cannot tell whether something rendered, raise `--wait` (seconds) and re-run —
slow-loading scenes screenshot too early.

## verify_game.mjs options

```bash
node scripts/verify_game.mjs <url> [--out qa] [--fail-on-warn] [--wait 3]
                             [--desktop-only] [--mobile-only] [--json]
```

- `--fail-on-warn` — exit non-zero on warnings too (use before release).
- `--wait N` — seconds to let the scene settle before shots (default 2).
- `--json` — machine-readable report on stdout; always also writes `<out>/report.json`.

It needs `playwright` (`npm i -D playwright && npx playwright install chromium`).
If the project cannot install it, use the project's own `playwright-game-testing`
or `threejs-qa-release` skills — but someone must look at real pixels either way.

## Rules of the loop

- **Never claim visuals from code.** "The canvas should show X" is a guess; the
  screenshot decides.
- **Fix-then-rerun, not fix-and-assume.** Every fix gets a new screenshot.
- **Errors first, beauty second.** A clean console is the floor; visuals are above it.
- **One change, one loop.** Batch changes make triage impossible.
