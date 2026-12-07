---
license: MIT
name: premium-ui-craft
description: >
  Beautiful game UI/UX: layout grids, type scales, motion design, state
  coverage, iconography, transitions, responsive HUD geometry, and the
  component recipes that make menus and HUDs look designed rather than
  defaulted. Use when building any game menu, HUD, settings screen, or when
  the user says "beautiful UI", "polished interface", "UI looks cheap",
  "make the UI pop", or when screens must reach premium visual quality.
---

# Premium UI craft — interfaces that look designed on purpose

Game UI is the part players stare at longest. Default buttons and unstyled
divs scream "generated". This skill is the visual and interaction standard for
every screen the pack ships.

## The layout system (start every screen from these)

- **Grid:** 8px base unit; 12-column overlay grid for menu layouts; HUD safe
  frame = viewport − (`safe-area-inset` + 24px).
- **Type scale** (ratio 1.25–1.333): caption 12 · body 16 · subtitle 20 ·
  title 28 · display 44+. Two typefaces max: one display (character) + one
  UI (legibility). Uppercase + letterspacing for small labels only.
- **Hierarchy:** one focal element per screen (the biggest thing = the most
  important action). Everything else is support. If two elements compete,
  one is wrong.
- **Alignment:** text-left / icon-left; numbers right-aligned in columns;
  centered only for singular statements (titles, game-over).

## The motion language

- Every state change moves: 150–250ms ease-out for small things, 300–400ms
  for panels, overshoot ease for pops (buttons, badges).
- Screen transitions: fade+slide (direction = navigation direction: forward
  slides left, back slides right). Never hard cuts between screens.
- Idle life: menus breathe (subtle float/glow/particle drift ≤ 2px/s) —
  dead-static menus read as unfinished.
- `prefers-reduced-motion`: replace motion with opacity-only.

## State coverage (a button has 6 lives)

default · hover · pressed · focus-visible · disabled · loading/working.
Missing hover or focus-visible is a defect. Every interactive element gets a
hover affordance (color/lift/glow) and a pressed confirmation (scale 0.97 or
inset shadow).

## HUD design rules

- Information hierarchy: survival info (health) always visible top-left;
  resources (ammo/score) grouped with consistent rhythm; alerts center-top;
  stick/action zones never overlap info.
- Bars are designed: rounded caps, gradient fill, subtle inner shadow,
  animated drain (lerp), tick marks at meaningful thresholds.
- Damage/feedback on the HUD itself: health vignette, ammo blink on low,
  hit direction indicators. The HUD reacts to the game — a HUD that ignores
  combat is a spreadsheet.
- Mobile: everything ≥ 44px tap, action buttons ≥ 84px, in thumb arcs
  (`mobile-web-controls`); desktop: keyboard glyphs for shortcuts shown on
  buttons.

## Color & contrast

- UI palette derives from the art direction anchor: surfaces from the
  neutral family, accents from the palette accent (never default blue links).
- Text contrast ≥ 4.5:1 body / 3:1 large (verify with the contrast ratio,
  not by eye). Dim text (paper @ 60–80%) for secondary info.
- Dark-game UI: never pure white on pure black; use paper/cream and deep
  neutrals.

## Anti-cheap checklist (run per screen)

- [ ] One focal element, clear hierarchy
- [ ] Grid-aligned; 8px rhythm visible
- [ ] Type scale respected (no arbitrary sizes)
- [ ] All 6 states on every interactive element
- [ ] Transition in/out defined; idle life present
- [ ] Contrast ratios measured
- [ ] Iconography consistent (one icon family, one stroke weight)
- [ ] Microcopy passes `game-humanizer`
- [ ] Reads on both desktop and mobile screenshots

## Pack integration

Judged by `human-game-craft` (Human Review includes UI) and gated by
`quality-first`; screens come from `complete-screen-set`; HUD geometry from
`mobile-web-controls`; component recipes in `references/component-recipes.md`;
motion numbers align with `game-feel` (UI is feedback too). All verified the
`zero-guesswork` way — by
screenshots (`webgl-screenshot-debugging`) at both viewports.
