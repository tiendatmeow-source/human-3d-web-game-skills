---
license: MIT
name: game-humanizer
description: >
  Make every string in a game read like a person wrote it: menus, HUD, tutorials,
  dialogues, quests, item and skill descriptions, level names, loading tips, store
  and itch pages, patch notes, trailers. 20 machine-rhetoric tells plus 10
  game-specific tells (placeholder lore, manual-style tutorials, config-panel UI,
  generic fantasy naming, feature-list store pages) with per-surface voice sheets,
  a before/after cookbook, and a deterministic tell scanner (scripts/tell_scan.py).
  Use whenever creating or rewriting player-facing text. Keeps facts; adds concrete
  detail; never fakes typos. Verify with tell_scan.py and humanizer-score.
---

# Game Humanizer v2 — words a player would swear a person wrote

Game text fails in two ways: it sounds like a chatbot ("Embark on an epic journey!")
or it sounds like a spec sheet ("Press WASD to move."). Players tune both out. This
skill fixes both while preserving every fact and the game's own lore.

Scope split: this skill owns **everything a player reads**. General prose outside the
game (blogs, emails, docs) → `humanizer` (or `humanizer-voices`). The game itself
(art, feel) → `human-game-craft`. Verification: `scripts/tell_scan.py` (fast,
deterministic) and `humanizer-score` (judgement-based, 0–100).

## The tells — kill on sight

Full catalog with detect rules, before/after, and restraint notes: 
`references/tell-patterns.md` (30 patterns). The deadliest ten:

**Machine rhetoric**
1. **Not-X-but-Y** — "not just a weapon, it's a promise." → plain positive with a fact.
2. **One-line closers** — "Let that sink in." → delete.
3. **Profound emptiness** — "At its core, this is about hope." → the specific thing.
4. **Staged run-ups** — "Here's the thing." "Honestly?" → start on the substance.
5. **Rule-of-three padding** — "Fast, fluid, and fun." → one precise claim, or two with evidence.
6. **Sales superlatives** — epic, immersive, stunning, unforgettable → the concrete effect: "You will die on the third floor."
7. **Stock AI vocabulary** — delve, tapestry, seamless, robust, unleash, embark, realm → rebuild around a verb the game actually has.
8. **Uniform rhythm** — every sentence same length → vary; short lines earn their place.

**Game-specific**
9. **Generic naming & placeholder lore** — "Eldoria", "Long ago an ancient evil…" → names borrowed from real trade/place/language; lore anchored to ONE specific image of THIS world.
10. **Manual-style text** — "Press the space bar to perform a jump action." → teach at the moment of need, inside the fiction: "Space — jump. Hold it to clear the wide ones."

(Also flagged: feature-list store pages, config-panel strings, stat-dump item
descriptions, chatbot residue, emoji spam, exclamation inflation, throat-clearing
openings, takeaway endings, hedging stacks.)

## The method (every pass)

1. **Extract facts.** Every claim, number, name, control, mechanic to keep. The
   rewrite loses none and invents none. If the world lacks a needed detail, make the
   sentence plainer — never fabricate lore.
2. **Find the point.** One sentence: what must the player know/feel/do?
3. **Rewrite around the point.** Merge, split, reorder. Add only *true* concrete
   detail (a place, person, material, number from the game's data).
4. **Voice check** per surface — sheets in `references/voice-sheets.md`:
   UI/HUD (short, calm) · tutorial (≤12 words, moment of need) · dialogue
   (character sheet + read-aloud test) · item/lore (one concrete detail + the
   mechanical truth) · store page (verb first) · patch notes (plain, player-noticed).
5. **Tells re-scan** at the thought level — swapping "delve"→"explore" under the
   same empty sentence is not a fix. Use `python scripts/tell_scan.py --file X` and
   fix the thought behind each flag.
6. **Score.** `humanizer-score --check` on prose-heavy text; aim 70+. Facts and
   voice win any tie against the score.

## Rules of restraint

- Never invent facts, names, or lore; flag missing world detail to the user.
- No fake roughness: no forced typos, no slang outside the game's voice, no
  contractions crammed into formal lore.
- Informal text stays informal (angry NPC lines survive unless they carry tells).
- Code, IDs, localization keys are sacred — rewrite display strings only.
- One voice per surface; a grim survival game gets no winking store page unless the
  wink is its actual tone.

## Quick patterns (before → after)

- "Embark on an epic adventure across a vast mysterious realm!" →
  "Three days of water. A coastline nobody has mapped. Go."
- "This unique weapon features powerful stats and is not just strong — it's a
  game-changer!" → "Harbor rifle. Fires once every two seconds, kicks like a mule,
  never jams in the rain."
- "Press the space bar to perform a jump action." → "Space — jump. Hold it to clear
  the wide ones."
- "Our game offers stunning visuals and immersive gameplay." → "Hand-painted ruins,
  one continuous map, and a lantern that actually lights the room you are in."

More in `references/cookbook.md` (12 pairs across UI/tutorial/dialogue/items/store).

## Workflows

- **Whole-string sweep** (T2/T3, from `game-router`): collect strings via the
  project note's text registry → rewrite per voice → `tell_scan.py` clean → score a
  sample with `humanizer-score` → report the score in the done-steps.
- **Store page**: first sentence = core verb; second = setting with one real detail;
  mechanics as evidence; close on the honest difficulty promise.
- **Dialogue pass**: attach lines to speaker sheets; read aloud; cut any line that
  re-explains what the player already saw.

## Pack integration (human-3d-web-game-skills v2)
- This skill IS the human layer for everything the player reads. `game-router` loads it on any player-facing text; `human-game-craft` routes its Q9 findings here.
- Deterministic check first (`scripts/tell_scan.py`), judgement pass second, verify with `humanizer-score` (aim 70+) — never one without the method.
- General prose outside the game goes to `humanizer` / `humanizer-voices`; this skill owns game strings only.

### Rigor layer (v3)
- `zero-guesswork` is mandatory on every task touching this skill: never guess (verify APIs against the installed version, read project facts, ask when the answer changes the outcome), never half-do a detail (walk its `references/easy-to-miss-details.md` for every surface touched), verify the REAL game with `zero-guesswork`'s Playwright screenshots during the build — not only at the end — and fix every console error and warning the moment it appears. Today's warning is tomorrow's bug.
