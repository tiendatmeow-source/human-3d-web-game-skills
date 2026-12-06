---
name: game-humanizer
description: >
  Make every string in a game read like a person wrote it: menus, HUD, tutorials,
  dialogues, quests, item and skill descriptions, level names, loading tips, store
  and itch pages, patch notes, trailers. Removes AI-writing tells (not-X-but-Y,
  one-line closers, rule-of-three padding, generic fantasy naming, sales superlatives)
  and game-specific AI tells (placeholder lore, manual-style tutorials, feature-list
  store pages). Use whenever creating or rewriting player-facing text in a game or
  its marketing. Keeps facts; adds concrete detail; never fakes typos.
  Verify results with humanizer-score.
---

# Game Humanizer — words a player would swear a person wrote

Game text fails in two ways: it sounds like a chatbot ("Embark on an epic journey!")
or it sounds like a spec sheet ("Press WASD to move. Press Space to jump."). Players
tune both out. This skill fixes both while preserving every fact and the game's lore.

For long-form prose outside the game (blog posts, emails), use `humanizer` instead.
This skill owns everything a player reads.

## The tells — kill on sight

**Machine-rhetoric tells (any game text):**
1. **Not-X-but-Y**: "It's not just a weapon — it's a promise." Rewrite as a plain
   positive statement with a fact in it.
2. **One-line closers**: "Let that sink in." "And that changes everything." Delete.
3. **Profound sayings with no information**: "At its core, this is a story about
   hope." Replace with the specific thing it is about.
4. **Staged run-ups**: "Here's the thing." "Honestly?" "The truth is?" Delete the
   stage, start on the substance.
5. **Arguing with no one**: "This isn't your average tower defense." Cut; state what
   it is instead.
6. **Rule-of-three padding**: "Fast, fluid, and fun." Use one precise claim or two
   with evidence; three identical-weight adjectives are a flag.
7. **Sales superlatives**: epic, immersive, stunning, breathtaking, unforgettable,
   revolutionary, next-level. Replace with the concrete effect: "You will die on the
   third floor. Bring friends."
8. **Stock AI vocabulary**: delve, tapestry, seamless, robust, elevate, unleash,
   embark, realm, ignite, unleash your inner X. Rebuild the sentence around a verb
   the game actually has.
9. **Uniform rhythm**: every sentence the same mid-length, every bullet the same
   shape. Vary deliberately; short lines earn their place.
10. **Throat-clearing & takeaway endings**: openings that announce the topic,
    closings that restate it. Start on the event; end on the consequence.
11. **Hedging stacks / empty qualifiers**: "somewhat uniquely challenging", "a truly
    one-of-a-kind experience". One honest word beats three soft ones.
12. **Chatbot residue**: "I hope this helps", "Feel free to", emoji spam, fake
    enthusiasm (!!!). Delete. Humor is allowed; performative cheer is not.

**Game-specific tells:**
13. **Generic fantasy/sci-fi naming**: Eldoria, Shadowdark, The Dark Lord, Commander
    Vex of the Void. Names should sound borrowed from a real language, trade, or
    place: "Saltmarket", "Old Gully", "Aunt Vee's Lighthouse".
14. **Placeholder flavor**: lore that could describe any game ("Long ago, an ancient
    evil awakened…"). Anchor lore to ONE specific image, object, or event from THIS
    game's world.
15. **Manual-style tutorials**: "Press WASD to move your character in the world."
    Teach at the moment of need, one short sentence, inside the fiction where
    possible ("Left stick — walk. Trust it.").
16. **Feature-list store pages**: "Featuring: 50 levels, 10 weapons, …" Lead with
    what the player DOES and FEELS; features are evidence, not the headline.
17. **Config-panel strings**: "PlayerSpeedMultiplier", "Graphics: Ultra High
    Quality". Write settings like a game: "Difficulty: Rough", "Screen shake".
18. **Item descriptions as stat dumps or as purple prose.** The human middle: one
    concrete detail (who made it, where it came from, what it smells like) + the
    mechanical truth.

## The method (every pass)

1. **Extract facts first.** List every claim, number, name, control, and mechanic
   the text must keep. The rewrite may never lose one, and may never invent one.
2. **Find the point.** One sentence: what must the player know/feel/do? Everything
   serves it.
3. **Rewrite around the point.** Merge, split, reorder. Add a concrete detail only
   if it is true in the game's world (a place, a person, a material, a number).
4. **Voice check.** Each speaker and each surface has a voice:
   - *UI/HUD*: short, calm, lowercase-friendly, no exclamation marks.
   - *Tutorial*: second person, present tense, max ~12 words per line.
   - *Dialogue*: a character sheet (diction, rhythm, what they would never say);
     read lines aloud — if any character could say any line, rewrite.
   - *Store page*: specific and confident; the first sentence contains the verb of
     the game.
   - *Patch notes*: plain, honest, grouped by what players notice.
5. **Tells re-scan.** Walk the list above against the draft. Fix remaining tells at
   the thought level, not the word level (swapping "delve" for "explore" under the
   same empty sentence is not a fix).
6. **Score it.** Run `humanizer-score` (`python scripts/humanize.py --check`) on
   prose-heavy text; aim for 70+. Its report is advisory; facts and voice win ties.

## Rules of restraint

- **Never invent facts, names, or lore.** If the world lacks a detail, either use a
  true one or leave the sentence plainer. Flag missing world detail to the user.
- **No fake roughness.** No forced typos, no slang the game's voice wouldn't use,
  no contractions crammed into formal lore text.
- **Informal text stays informal.** Angry NPC lines, drunk dialogue, and grunts
  survive untouched unless they carry real tells.
- **Code, IDs, and localization keys are sacred.** Never rewrite keys, variables,
  or paths — only their display strings.
- **One voice per surface.** A grim survival game does not get a winking store page
  unless the wink is the game's actual tone.

## Quick patterns (before → after)

- "Embark on an epic adventure across a vast mysterious realm!" →
  "Three days of water. A coastline nobody has mapped. Go."
- "This unique weapon features powerful stats and is not just strong — it's a
  game-changer!" →
  "Harbor rifle. Fires once every two seconds, kicks like a mule, never jams in
  the rain."
- "Press the space bar to perform a jump action." →
  "Space — jump. Hold it to clear the wide ones."
- "Our game offers stunning visuals and immersive gameplay." →
  "Hand-painted ruins, one continuous map, and a lantern that actually lights the
  room you are standing in."

## Workflow snippets

- Whole-string sweep: collect every string from UI components, dialogue files, and
  level data into one list → rewrite per voice → re-scan tells → score a sample.
- Store page: first sentence = the core verb; second = the setting with one real
  detail; then mechanics as evidence; close on the honest difficulty promise.
- Dialogue pass: attach each line to a speaker sheet; rewrite; read aloud; cut any
  line that explains what the player already saw.
