#!/usr/bin/env python3
"""tell_scan.py — deterministic AI-tell scanner for game text (game-humanizer v2).

Flags patterns from references/tell-patterns.md using regex + heuristics and
outputs a rough 0-100 human score (100 = no tells found). It flags; it cannot
judge genericness or voice — run the full method in SKILL.md after scanning.

Usage:
  python tell_scan.py --text "Embark on an epic adventure..."
  python tell_scan.py --file strings.md
  python tell_scan.py --file strings.json --json
"""
import argparse, json, re, sys

# (id, category, label, regex) — patterns 1-20 machine rhetoric, 21-30 game tells
PATTERNS = [
    ("1",  "rhetoric", "Not-X-but-Y", r"(?i)\bnot (just|only|simply|merely)\b[^.;!?]{0,60}\b(but|it'?s|that'?s)\b"),
    ("2",  "rhetoric", "One-line closer", r"(?i)(let that sink in|and (just )?like that|and that changes everything|nothing else matters|period\.$)"),
    ("3",  "rhetoric", "Profound emptiness", r"(?i)(at its core|at the end of the day|what (this )?really (means|matters)|it'?s about more than)"),
    ("4",  "rhetoric", "Staged run-up", r"(?i)^(here'?s the thing|honestly\?|the truth is|let'?s be real|the fact is)[, ]"),
    ("5",  "rhetoric", "Arguing with no one", r"(?i)(this isn'?t your average|i'?m not saying .{1,60}, but)"),
    ("6",  "rhetoric", "Rule-of-three padding", r"(?i)\b\w+, \w+, and (fun|beautiful|powerful|epic|amazing|great)\b"),
    ("7",  "rhetoric", "Sales superlative", r"(?i)\b(epic|immersive|stunning|breathtaking|unforgettable|revolutionary|next-level|amazing|incredible) (adventure|experience|journey|gameplay|graphics|world|visuals)\b"),
    ("8",  "rhetoric", "Stock AI vocabulary", r"(?i)\b(delve|tapestry|seamless(ly)?|robust|elevate[sd]?|unleash(es|ed|ing)?|embark(s|ed|ing)?|ignite[sd]?|testament to|vibrant (world|community)|rich tapestry)\b"),
    ("9",  "rhetoric", "Throat-clearing opening", r"(?i)^(in this (article|guide|post)|when it comes to|today we|in the world of)\b"),
    ("10", "rhetoric", "Takeaway-lesson ending", r"(?i)(in conclusion|ultimately,? (the|this|remember)|remember,? the (real|true) (lesson|magic))\s*$"),
    ("11", "rhetoric", "Hedging stack", r"(?i)\b(somewhat|slightly|fairly|rather|quite|relatively) \w+,? (and )?(somewhat|slightly|fairly|rather|quite|relatively|uniquely)\b"),
    ("12", "rhetoric", "Empty intensifier", r"(?i)\b(truly|really|genuinely|absolutely) (one-of-a-kind|special|unique|amazing|incredible)\b"),
    ("13", "rhetoric", "Chatbot residue", r"(?i)(i hope (this|that) helps|feel free to|certainly!|in conclusion,|as an ai)"),
    ("14", "rhetoric", "Exclamation inflation", r"!(?:[^!]*!){1,}"),
    ("15", "rhetoric", "Emoji spam", r"[\U0001F000-\U0001FAFF\u2600-\u27BF].*[\U0001F000-\U0001FAFF\u2600-\u27BF]"),
    ("16", "rhetoric", "Rhetorical QA staging", r"(?i)\bwhat does (this|that) mean\? (it means|this means)"),
    ("17", "rhetoric", "Universal-audience line", r"(?i)\bwhether you(?:'?re| are) .{2,50} or .{2,50}, "),
    ("18", "rhetoric", "Metacommentary", r"(?i)(it'?s worth (noting|mentioning)|as (mentioned|discussed) (earlier|above)|needless to say)"),
    ("19", "rhetoric", "Colon-header cadence", r"(?m)^#{1,4} [^\n:]{2,40}: (the|a|an) [^\n]{2,40}$"),
    ("20", "rhetoric", "Adjective-chain name", r"\b(Mighty|Eternal|Ancient|Legendary|Ultimate) (and )?(Mighty|Eternal|Ancient|Legendary|Ultimate|Dragon|Lord|Sword|Blade)\b"),
    ("21", "game", "Generic fantasy naming", r"(?i)\b(Eldoria|Eldorath|Shadowdark|Shadowfen|Dark Lord|the ancient evil|the fallen kingdom|Aetheria|Valdoria)\b"),
    ("22", "game", "Placeholder lore opener", r"(?i)^(long ago|once upon a time|in a land far away|since the dawn of time)[, ]"),
    ("23", "game", "Manual-style tutorial", r"(?i)\bpress (the )?(space ?bar|[wasd]|arrow keys|left mouse|right mouse|e key)\b to \w+ (your |the )?\w+"),
    ("24", "game", "Feature-list store copy", r"(?i)^features:\s*$"),
    ("25", "game", "Config-panel string", r"\b(Player|Enemy|Game|Graphics|Audio)[A-Z][A-Za-z]+(Multiplier|Speed|Scale|Setting|Enabled|Count)\b"),
    ("26", "game", "Stat-dump item text", r"(?i)^(consumable|weapon|armor|accessory)\.\s*(restores|increases|decreases|grants)"),
    ("27", "game", "Universal dialogue", r"(?i)^(greetings,? (traveler|adventurer|hero)|well met,? (traveler|adventurer))"),
    ("28", "game", "Score-screen closure", r"(?i)^(congratulations!? (you|your) (run|game|adventure) (is|has) (ended|come to an end))"),
    ("29", "game", "Apologetic loading text", r"(?i)^(loading\.+|please wait\.+|almost there!|thank you for (your )?patience)"),
    ("30", "game", "Score-screenspeak ('your epic')", r"(?i)your (epic|legendary|incredible|amazing) (adventure|journey|quest|run)"),
]

def scan_text(text):
    hits = []
    for pid, cat, label, rx in PATTERNS:
        m = re.search(rx, text)
        if m:
            snippet = m.group(0)[:80]
            hits.append({"id": pid, "category": cat, "label": label, "match": snippet})
    # heuristic: uniform rhythm on long texts
    sents = [s.strip() for s in re.split(r"[.!?]+\s", text) if len(s.strip()) > 15]
    if len(sents) >= 5:
        lens = sorted(len(s) for s in sents)
        if lens[-1] <= lens[0] * 1.6:
            hits.append({"id": "9", "category": "rhetoric", "label": "Uniform rhythm (heuristic)", "match": f"{len(sents)} sentences, lengths {lens[0]}-{lens[-1]}"})
    # rough score: 100 - 7 per tell - 5 per extra, floor 0
    score = max(0, 100 - 7 * len(hits) - 5 * max(0, len(hits) - 3))
    return score, hits

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text")
    ap.add_argument("--file")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    text = args.text
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            raw = f.read()
        try:
            data = json.loads(raw)  # strings registries may be JSON
            text = json.dumps(data, ensure_ascii=False)
        except (json.JSONDecodeError, ValueError):
            text = raw
    if not text:
        ap.error("provide --text or --file")
    score, hits = scan_text(text)
    if args.json:
        print(json.dumps({"score": score, "tells": hits}, ensure_ascii=False, indent=2))
    else:
        print(f"tell_scan score: {score}/100  ({len(hits)} tells)")
        for h in hits:
            print(f"  [{h['id']:>2}] {h['label']}: “{h['match']}”")
        if not hits:
            print("  clean — still run the method (genericness needs judgement)")
    sys.exit(0 if score >= 70 else 1)

if __name__ == "__main__":
    main()
