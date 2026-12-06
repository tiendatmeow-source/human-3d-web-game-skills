# Release readiness — the last gate before the game goes public

Run after the five game-router done-steps and (if used) the peak loop. Every line
is a check someone actually performs — unticked means not released.

## Build & verify
- [ ] `npm run build` clean; production bundle served (`npm run preview`) and
      `verify_game.mjs --fail-on-warn` exits 0 against the PREVIEW URL, not dev
- [ ] Desktop + mobile screenshots reviewed from the production build
- [ ] Console: 0 errors, 0 warnings, 0 failed requests (deprecations fixed)
- [ ] Works in the target browsers (Chrome + Safari/iOS minimum for web games)

## Content & text
- [ ] No placeholders anywhere: `grep -ri "TODO\|lorem\|Item Name\|Test level" src/`
- [ ] All strings through `game-humanizer`; sample scored ≥ 70 (`humanizer-score`)
- [ ] CREDITS.md complete (CC-BY entries have author + license + source + changes)
- [ ] ASSETS.md provenance complete (`open-source-sourcing` manifest)

## Gameplay & states
- [ ] First 60 seconds and first death playtested; difficulty curve holds
- [ ] Restart from game-over AND pause both produce a clean world (object count test)
- [ ] Save → load round-trips exactly; settings persist; mute persists
- [ ] Pause on tab hidden; no input leaks under overlays; `prefers-reduced-motion`

## Performance & devices
- [ ] Measured on a real mid-tier mobile viewport (fps number recorded in report)
- [ ] pixelRatio capped; textures compressed (KTX2/Draco/meshopt where relevant)
- [ ] Memory stable across 3 full runs (renderer.info watchdog: no growth)

## Release hygiene
- [ ] Version bumped; CHANGELOG/game note updated; peak scores recorded (if run)
- [ ] Store/itch page text is the humanized version (not the first draft)
- [ ] License file intact; third-party notices match what shipped
- [ ] The Human Review rubric re-run on the FINAL build (not the last iteration)
- [ ] Someone who has not seen the game played it for 5 minutes without coaching;
      every failure they hit is written down (fix before release or list as known)

## Known issues policy
Anything unfixed is listed in the release notes honestly ("Known: rain audio cuts
on some Android devices"). Silent known issues are how reputations die.
