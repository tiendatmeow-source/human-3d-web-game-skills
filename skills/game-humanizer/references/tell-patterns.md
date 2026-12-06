# Tell patterns — 30 patterns with detect, fix, and restraint

Order: strongest/most common first. Patterns 1–8 fix on one sighting; *weak alone*
patterns (marked ⚠) fire only when a second tell appears in the same passage — a
careful writer may use them on purpose. Machine rhetoric (1–20) applies to all game
text; game tells (21–30) apply to player-facing game content.

## Machine rhetoric

| # | Pattern | Detect | Fix (thought level) | Restraint |
|---|---------|--------|---------------------|-----------|
| 1 | Not-X-but-Y | "not just/only X, it's/that's Y", "X rather than Y" contrast stunts | State what it IS, with one fact | — |
| 2 | One-line closer | Short final line restating/emphasizing ("And that changes everything.") | Delete or fold into previous sentence | — |
| 3 | Profound emptiness | "At its core…", "What this really means…", "It's about more than…" | Replace with the specific mechanism/event | — |
| 4 | Staged run-up | "Here's the thing.", "Honestly?", "The truth is?", "Let's be real." | Delete the stage line | — |
| 5 | Arguing with no one | "This isn't your average…", "I'm not saying X, but…" | Cut; assert positively | — |
| 6 | Rule-of-three padding | Three parallel same-weight items ("fast, fluid, and fun") | One precise claim, or two with evidence | ⚠ if items are concrete facts |
| 7 | Sales superlatives | epic, immersive, stunning, breathtaking, unforgettable, revolutionary, next-level, amazing | The concrete effect on the player | ⚠ "epic" ok in genre name "epic fantasy" tag only |
| 8 | Stock AI vocabulary | delve, tapestry, seamless, robust, elevate, unleash, embark, realm, ignite, unleash your inner X, testament to, landscape (figurative) | Rebuild around a verb the game has | ⚠ "realm" ok as literal game noun |
| 9 | Uniform rhythm | ≥4 consecutive sentences within ±25% length | Vary deliberately; a short line must earn its place | — |
| 10 | Throat-clearing opening | First sentence announces the topic ("In this article…", "Today we…", "When it comes to…") | Start on the event/fact | — |
| 11 | Takeaway ending | Final sentence restates the message as a lesson | End on a consequence, image, or instruction | — |
| 12 | Hedging stack | ≥2 qualifiers in one clause ("somewhat uniquely challenging") | One honest word | — |
| 13 | Empty intensifier + noun | "truly one-of-a-kind experience", "incredibly detailed world" | The detail itself | — |
| 14 | Chatbot residue | "I hope this helps", "Feel free to", "Certainly!", "In conclusion" | Delete | — |
| 15 | Exclamation inflation | ≥2 "!" per screen/page, or "!" on instructions | Keep at most one per surface, on a genuine beat | ⚠ arcade UI style may keep energy without "!" |
| 16 | Emoji spam | ≥2 emoji per string; emoji as bullet decoration | Zero emoji in UI; one max in store copy if the brand voice has it | ⚠ |
| 17 | Colon-header cadence | Headers like "X: The Y of Z" repeated | Vary header shapes | ⚠ |
| 18 | Metacommentary | Text about the text ("It's worth noting that…", "As mentioned…") | Delete or merge | — |
| 19 | Question-answer staging | Rhetorical question then answer ("What does this mean? It means…") | Assert the answer | ⚠ dialogues may use real questions |
| 20 | Symmetric contrast lists | "Whether you're X or Y, …" / "From X to Y" | Address the actual audience once | ⚠ |

## Game tells

| # | Pattern | Detect | Fix | Restraint |
|---|---------|--------|-----|-----------|
| 21 | Generic fantasy/sci-fi naming | Eldoria, Shadowdark, Dark Lord, Commander Vex of the Void, "the ancient evil" | Borrow from real language/trade/place: "Saltmarket", "Old Gully", "Aunt Vee's Lighthouse" | Genre-parody games may use them ON PURPOSE (note it) |
| 22 | Placeholder lore | "Long ago, an ancient evil awakened…" fits any game | Anchor lore to ONE specific image/object/event of THIS world | — |
| 23 | Manual-style tutorial | "Press the space bar to perform a jump action." | Moment of need, ≤12 words, in-fiction where possible | Accessibility text may be plainer |
| 24 | Feature-list store page | Bullet list of features leads the page | Verb of the game first; features are evidence | — |
| 25 | Config-panel strings | "PlayerSpeedMultiplier", "Graphics: Ultra High Quality", raw enum names | "Difficulty: Rough", "Screen shake" | — |
| 26 | Stat-dump item text | Only numbers, or purple prose with no mechanics | One concrete detail (origin, maker, smell) + the mechanical truth | — |
| 27 | Universal dialogue | Any character could say any line | Speaker sheet: diction, rhythm, what they'd never say; read aloud | — |
| 28 | Score-screen closure | Game ends on stats only | One closing image/line rhyming with the opening | — |
| 29 | Apologetic loading text | "Loading… please wait", "Almost there!" | One specific tip or lore beat | — |
| 30 | Adjective-chain names | "Mighty Eternal Dragon of the Burning Peaks" | One strong noun + one modifier max | Epic-tier items may carry ceremony — sparingly |

## Scan-and-fix loop

```bash
python scripts/tell_scan.py --file strings.json     # flags + rough score
python scripts/tell_scan.py --text "Embark on…"     # single string
python scripts/tell_scan.py --file store.md --json  # machine-readable
```

The scanner is deterministic (regex + heuristics). It flags; it cannot judge
genericness or voice — that is the method's steps 1–4. Never treat a clean scan as
a humanized text; always run the method.
