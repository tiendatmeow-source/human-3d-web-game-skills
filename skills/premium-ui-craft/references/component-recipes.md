# Component recipes — premium UI building blocks (12 detailed)

Deeper than the plugin shelf (game-plugin-library shelf 1 has the compact 45):
these are full component specs with tokens, states, and motion. Read together:
shelf for breadth, this file for depth.

## Tokens (design constants — derive from the art direction anchor)

```
--space-1: 4px … --space-8: 64px      (8px rhythm)
--radius-s: 6px  --radius-m: 12px  --radius-l: 20px
--type-caption: 12px  --body: 16px  --subtitle: 20px  --title: 28px  --display: 44px+
--ease-out: cubic-bezier(0.22, 1, 0.36, 1)   --ease-pop: cubic-bezier(0.34, 1.56, 0.64, 1)
--dur-fast: 150ms  --dur-med: 250ms  --dur-slow: 400ms
--surface: <anchor-derived deep neutral>  --paper: <warm off-white>
--accent: <palette accent>  --danger: <palette red>
```

## 1. hero-button (primary CTA — Deploy / Retry)
Height 56px, padding 32px, radius-m, uppercase 16px letterspacing 0.18em.
Fill: accent @ 12% + 1px accent border; text paper. Hover: fill 22% + lift
1px + soft accent glow (0 8px 24px accent@25%). Press: scale 0.97 (ease-fast).
Focus-visible: 2px accent ring offset 3px. Loading: label swaps to 16px
spinner arc. Width auto but ≥200px.

## 2. ghost-button (secondary)
Height 48px, transparent, 1px paper@25% border, paper@80% text. Hover:
border paper@60%, text 100%. Never accent-filled — hierarchy is sacred.

## 3. glass-panel (overlay/menu surface)
`background: rgba(surface, 0.72); backdrop-filter: blur(18px) saturate(1.2)`;
fallback `rgba(surface, 0.9)` where backdrop-filter unsupported. 1px
paper@10% top border (glass edge), radius-l, shadow `0 24px 64px rgba(0,0,0,0.5)`.
Padding space-6 (32px).

## 4. menu-stack (vertical action list)
Gap 12px, items full-width of panel minus padding. Enter: stagger 80ms,
each item `translateY(12px)→0` + fade, ease-out. Order = importance top-down.

## 5. hud-health (designed bar)
Height 14px, radius-s, track paper@10%, fill linear-gradient(100deg, danger,
#ff7a6b) with 1px inner top highlight (white@20%). Drain lerp 0.12 + ghost
layer (paper@20%) delayed 250ms. Below 25%: bar-pulse-low (plugin #4) +
vignette tint. Width clamp(220px, 24vw, 360px).

## 6. hud-ammo-widget
Big number (title size, tabular-nums) + " / 24" reserve (subtitle,
paper@60%). On fire: digit micro-pop (scale 1.06, 90ms). On reload: reserve
arcs a spinner around the " / N"; on empty: number blinks accent 2Hz + "R"
keycap hint beside.

## 7. wave-banner
Center-top 12vh, uppercase letterspacing 0.22em, subtitle size, paper.
Enter `translateY(-16px)→0` + fade 200ms; hold 1.4s; exit fade 250ms. A thin
accent rule (2px × 48px) sits under the text and expands to 96px on enter.

## 8. damage-vignette-layer
Fullscreen pointer-events-none layer, `radial-gradient(ellipse at center,
transparent 52%, rgba(danger, a) 100%)`, a: 0→0.55 in 60ms then decay 450ms
ease-out. Stacking: up to 3 concurrent, alpha = max.

## 9. settings-row
Label left (body), control right (min-width 220px), row height 56px, 1px
paper@8% divider. Slider (plugin #33) with live value right-aligned
tabular-nums. Focus-visible on row: surface lift + accent left-edge 3px.

## 10. toast-banner (styled spec of plugin #11)
Glass-panel at 72% opacity, radius-m, min-height 44px, icon slot 20px +
one line of human copy (game-humanizer). Max width 560px, centered,
top 9vh. Slide+fade per motion language; queue never stacks >2.

## 11. gameover-panel
Glass-panel 560px. Reveal choreography: title (display, 0ms) → rule line
(80ms) → stats grid rows stagger 60ms → buttons stagger 80ms — all ease-out
from `translateY(16px)`. "NEW BEST" ribbon (accent, rotated -4°) pops
(overshoot) at 400ms when earned. Total reveal ≤ 1.2s.

## 12. transition-shell (screen wrapper)
Every screen mounts inside a shell handling enter/exit: forward = slide-left
+ fade (280ms ease-in-out), back = slide-right. Under reduced-motion:
opacity-only 120ms. The shell also owns focus: on enter, focus the primary
action; on exit, return focus to the invoker.

## Composition rules (apply to every screen)

- One focal element; two is a fight.
- 8px rhythm visible in final screenshots.
- All six states verified on interactive elements (hover shot + keyboard
  focus shot in QA).
- Contrast measured: body ≥ 4.5:1, large ≥ 3:1.
- Copy through `game-humanizer`; icons one family, one stroke weight.
