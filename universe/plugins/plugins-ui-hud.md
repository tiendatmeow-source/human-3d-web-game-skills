# Shelf 1 — UI & HUD plugins (45)

Format: `### N. name — what. Params. Snippet/formula.` ⚠ = foot-gun.

### 1. anim-bar — health/XP bar with animated drain. Params: lerp=0.12, delayMs=250 (ghost layer).
`shown += (target - shown) * (1 - Math.pow(1 - lerp, dt*60))`; ghost bar trails behind.
### 2. bar-segments — segmented ammo/stamina bar. Params: gap=2px, segmentMin=8px.
Fill = ceil(value/max * segments); last segment blinks below 25%.
### 3. bar-ticks — threshold notches on bars (25/50/75%). 2px ticks, paper@20%.
### 4. bar-pulse-low — pulse loop below threshold. Params: threshold=0.25, freq=1.6Hz, scale=1.04.
### 5. damage-vignette — red radial edge flash on hurt. Params: alpha=0.55→0 over 450ms, ease-out.
CSS `radial-gradient(ellipse, transparent 55%, rgba(220,40,60,a) 100%)`.
### 6. heal-flash — soft green-white edge glow, 300ms, alpha≤0.3 (never confusable with damage).
### 7. hit-direction-arc — wedge at screen edge toward damage source. Params: arc=40°, ttl=800ms.
### 8. hitmarker — 4-tick X on crosshair. Params: scale 1.3→1, 120ms; color=paper, kill=accent.
### 9. damage-numbers — floating combat text. Params: rise=60px/s, ttl=800ms, crit scale=1.6 + arc offset.
World-to-screen project; clamp into safe frame. ⚠ pool them; never create per frame.
### 10. score-countup — score animates to target. Params: speed=max(50, delta*4) per s.
### 11. toast-banner — center-top messages ("Wave 2 · 6 incoming"). Params: inMs=200 slide, holdMs=1400, outMs=250.
Queue, never stack >2. Copy via `game-humanizer`.
### 12. toast-stack — corner notifications (pickup lines). Params: max=3, ttl=2.5s, collapse-on-expire.
### 13. dialog-modal — pause-safe modal. Params: scrim=0.55, panel radius=12, enter=scale .96→1 200ms.
Focus trap + Esc handler + `aria-modal`.
### 14. confirm-dialog — destructive action guard ("Leave the run?"). Two buttons; default focus = safe one.
### 15. radial-menu — hold-to-open action wheel. Params: radius=96px, deadzone=18px, snap=8 sectors.
### 16. icon-button-6state — default/hover/pressed/focus/disabled/loading. Hover=lift 1px + glow; pressed=scale .97.
### 17. keycap-hint — keyboard glyph chip on buttons ("R", "Esc"). 20px box, 1px border, paper@70%.
### 18. touch-button-arcs — mobile action buttons in thumb arcs. FIRE ≥84px, secondary ≥72px, gap≥16px.
### 19. virtual-stick — dynamic-origin stick. Params: travel=120px, deadzone=0.15, fade-on-release=250ms.
### 20. look-pad — right-half drag look with per-event clamp ±160 (`ai-mistake-traps` #9).
### 21. cooldown-sweep — radial sweep overlay on ability icons. `conic-gradient(accent p%, paper10% 0)`.
### 22. progress-skill — skill unlock node. Params: locked=grayscale+lock icon, ready=glow pulse, done=check stamp.
### 23. xp-bar-flash — level-up burst: full-bar flash + particles + "LEVEL 5" banner, 600ms.
### 24. quest-tracker — right-edge objective list. Params: max=4 shown, checkbox tick animation 250ms.
### 25. minimap — top-right, player arrow + dots. Params: size=clamp(96px, 12vw, 160px), rotate-with-player option.
### 26. compass-ribbon — top edge compass strip for landmark bearing. Landmark pins with distance.
### 27. crosshair-family — dot/cross/circle/shotgun-spread. Spread = lerp toward movement+fire error.
### 28. crosshair-react — crosshair colors on target (hover=accent) and expands on fire (recoil-linked).
### 29. ammo-widget — "22 / 24" with reserve fade + reload spinner arc while reloading + blink on 0.
### 30. weapon-name-plate — bottom-left weapon label, fade after 3s of no switch.
### 31. wave-meter — top-center "WAVE 3 · 5 INCOMING" → live enemy count. Letterspacing 0.2em, uppercase.
### 32. boss-healthbar — bottom-center, name above, phase notches, lerp drain + red ghost. Enters with slide.
### 33. settings-slider — custom range with filled track + big thumb + live value. Full keyboard support.
### 34. settings-toggle — switch with 200ms thumb travel + track color crossfade.
### 35. settings-segment — segmented control (quality Low/Med/High). Sliding active pill 200ms.
### 36. key-rebind-row — press-any-key capture, conflict detect, "Reset to default".
### 37. pause-overlay — scrim + blurred game (CSS `backdrop-filter`, fallback dark scrim), slide-in panel.
### 38. gameover-panel — staggered content reveal (title→stats→buttons), 80ms stagger, ease-out.
### 39. stats-grid — result rows (score, waves, accuracy %, time). Number countup on reveal.
### 40. medal-row — rank/medal icons (S/A/B/C) with pop-in overshoot.
### 41. loading-bar — real progress (asset count), fake-smooth lerp, tip line below (human copy).
### 42. spinner-arc — 270° arc spinner, 900ms linear rotate; respect reduced-motion (static + text).
### 43. tooltip-card — hover/focus tooltip. Params: delay=250ms, offset=12px, edge-flip when clipped.
### 44. onboarding-coach — spotlight + one-line coach mark ("Drag to look"), dismiss on first success.
### 45. screen-transition — forward=slide-left+fade, back=slide-right+fade. Params: 280ms ease-in-out.
