---
license: MIT
name: single-file-html-build
description: >
  Package a web game as ONE self-contained HTML file that runs from file://,
  shares by a single link or attachment, and hosts anywhere: esbuild IIFE
  bundle inlined into the page, with the classic String.replace dollar-trap
  defused and the production artifact itself verified. Use when the user says
  "build to html", "one file", "single file game", "export the game",
  "package it", "make it shareable", or when shipping/deploying a web game.
---

# Single-file HTML build — one file, zero install

A game nobody can open is a game nobody plays. One self-contained HTML file
removes every excuse: no server, no build step for the player, no CDN, works
from a double-click (`file://`), an email attachment, itch.io, Dropbox, or any
static host.

## Pipeline (proven, in order)

1. **Develop with modules.** ES modules + import map during development —
   clean imports, fast reload, honest dependency graph.
2. **Bundle with esbuild:**
   ```bash
   npx esbuild src/main.js --bundle --minify --format=iife --target=es2020 \
     --outfile=dist/bundle.js
   ```
   `iife` is mandatory — a classic script with no imports runs anywhere,
   including `file://` where module CORS rules kill `type="module"`.
3. **Inline with a build script** (Node/Python) that:
   - strips the `<script type="importmap">` block entirely,
   - replaces the `<script type="module" src="...">` entry with
     `<script>` + bundle text + `</script>`,
   - writes `dist/<game>.html`.
4. **Gate on the output** (mechanically, not by eye):
   ```bash
   grep -c 'src="/src/main.js"' dist/game.html   # must print 0
   grep -o '<script[^>]*>' dist/game.html | wc -l # must be 1
   ```
5. **Verify the PRODUCTION artifact** — run `verify_game.mjs` against the
   built file on a static server, read its screenshots. Dev passing is not
   prod passing: this exact loop caught a corrupted build that dev testing
   never saw.

## The dollar-trap (a real ship-stopper)

`String.replace(pattern, replacement)` interprets `$&`, `$'`, `` $` ``, `$$`
**inside the replacement string**. A minified bundle contains these sequences
constantly — so inlining a bundle with a string replacement silently
duplicates or shreds the surrounding HTML (in the wild: the module tag
reappeared four times, plus `SyntaxError: Unexpected token '<'`).

```js
// WRONG — bundle text is full of $& and $'
html.replace(tag, '<script>' + bundle + '</script>')

// RIGHT — replacement function: return value used verbatim
html.replace(tag, () => '<script>' + bundle + '</script>')
```

Also never regex-replace inside the bundle itself; treat it as opaque text.

## Size and asset budget

- Bare HTML (code only): keep under ~2 MB; report the size.
- Assets inline as base64 grow ~33% — warn above 5 MB total, split heavy media
  to sidecar files (and say so) instead of a 40 MB "single file".
- Vendor only what runs: three.js ships multiple build files
  (`three.module.js` imports `three.core.js` since r167) — bundling resolves
  this automatically; manual copying must copy **all** referenced files.

## Release checklist (every box, every time)

- [ ] `grep` gates pass (no stale `src=`, exactly one `<script>`)
- [ ] `verify_game.mjs` on the built file: 0 errors, 0 failed requests; both
      desktop and mobile canvases non-blank
- [ ] Built-file screenshots read by a human pass (composition, HUD, states)
- [ ] `file://` smoke: open the file directly, title screen renders, one input
      works
- [ ] Size reported; media sidecars listed if any
- [ ] Game states survive the bundle: boot → play → game over → restart

## Pack integration

Executes `zero-guesswork` release-readiness on the production artifact and
`quality-first` (the prod verify is not optional even when dev looked fine).
Uses `webgl-screenshot-debugging` for canvas heuristics and `mobile-web-controls`
for the touch pass on the built file. Deploy targets (Vercel, itch.io, Dropbox)
are just hosts for this same file — the artifact does not change.
