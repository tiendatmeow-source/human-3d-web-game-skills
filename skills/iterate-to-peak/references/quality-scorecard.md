# Quality scorecard — 8 dimensions × 0–10 (peak rubric)

Score from played evidence (screenshots, real input, measurements). Whole numbers.
"Average game" = 5, "shipped indie hit" = 8, "best-in-class for its scope" = 9–10.

## D1 — Gameplay & loop (weight ×2)
| Score | Meaning |
|---|---|
| 0–2 | Broken or no loop |
| 3–4 | Loop runs but is unfair/random/boring |
| 5–6 | Works, has a curve, minor tuning gaps |
| 7–8 | Tight verbs, tuned difficulty, clear goals, restarts clean |
| 9–10 | Every session tells a story; playtesters ask for "one more run" |

## D2 — Visuals & art direction
| 0–2 | Greybox / default materials |
| 3–4 | Some style, inconsistent |
| 5–6 | Coherent palette, readable, some polish |
| 7–8 | Canvas-driven direction, composition, lighting intent, variation |
| 9–10 | Screenshot-worthy moments; instantly recognizable identity |

## D3 — Feel & motion (game-feel)
| 0–2 | Linear, snappy, weightless |
| 3–4 | Basic easing only |
| 5–6 | Satisfying core actions, some feedback |
| 7–8 | Anticipation/follow-through, tiered feedback, camera alive |
| 9–10 | Every touch feels physical; juice without noise |

## D4 — Audio
| 0–2 | Silence or default beeps |
| 3–4 | One loop + a few SFX |
| 5–6 | Matched SFX, sane mixing, mute works |
| 7–8 | Layered impacts, dynamics, silence used, volume buses |
| 9–10 | Audio carries mood; players notice the sound design |

## D5 — Text & voice (game-humanizer)
| 0–2 | Placeholder / robotic text |
| 3–4 | Functional but generic |
| 5–6 | Clean, consistent terms, no tells |
| 7–8 | Human voice per surface, concrete detail, scored ≥70 |
| 9–10 | Text adds world and character; memorable lines |

## D6 — UX & accessibility
| 0–2 | Missing states, unreadable, no mobile play |
| 3–4 | Basic flow works, gaps in states/feedback |
| 5–6 | All states present, touch targets, reduced-motion |
| 7–8 | Keyboard/focus complete, contrast pass, safe areas, honest UI |
| 9–10 | Feels designed for everyone; nothing janky in the edges |

## D7 — Performance & stability
| 0–2 | Crashes, leaks, or <30fps target device |
| 3–4 | Runs but stutters; console noise |
| 5–6 | Stable 60 desktop / 30+ mobile; 0 errors/warnings |
| 7–8 | Measured budgets (draw calls, memory), pooling, no GC churn |
| 9–10 | Smooth on low-end; perf story documented and enforced |

## D8 — Code health & content depth
| 0–2 | Spaghetti, magic numbers everywhere |
| 3–4 | Works, hard to change |
| 5–6 | One config, clear modules, disposed resources |
| 7–8 | Typed boundaries, tested core, content pipeline documented |
| 9–10 | A stranger could extend it in a day; content-rich for its scope |

## Sheet

```
D1 gameplay _/20 (×2)  D2 visuals _/10  D3 feel _/10  D4 audio _/10
D5 text _/10  D6 UX _/10  D7 perf _/10  D8 code _/10   TOTAL _/90
Target: user-stated, else all ≥7 and total ≥ 55 = "peak" for scope
```
