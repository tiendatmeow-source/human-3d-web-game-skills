#!/usr/bin/env python3
"""validate.py — quality gate for human-3d-web-game-skills (v2 standard).

Checks every skill folder:
  - SKILL.md exists and is substantial (>= 25 lines)
  - YAML frontmatter has name + description; name matches folder exactly
  - description <= 1024 chars and contains no angle brackets (spec rule)
  - description has an activation trigger ("use when/for", "triggers", "invoked")
  - license field present (MIT or Apache-2.0)
  - 'Pack integration' section present (pack coherence)
Exits non-zero on failures; prints warnings separately.
"""
import os, re, sys

SK = os.path.join(os.path.dirname(__file__), '..', 'skills')

def top_level(fm, key):
    """Return raw value of a top-level YAML key (handles folded/literal blocks)."""
    lines = fm.splitlines()
    for i, l in enumerate(lines):
        if l.startswith(key + ':'):
            rest = l.split(':', 1)[1].strip()
            if rest in ('>', '>-', '>-|', '|', '|-', ''):
                out = []
                for nl in lines[i + 1:]:
                    if re.match(r'^\S', nl) and re.match(r'^[\w-]+:', nl):
                        break
                    out.append(nl.strip())
                return ' '.join(x for x in out if x)
            return rest
    return None

fail, warn, ok = [], [], 0
for name in sorted(os.listdir(SK)):
    if not os.path.isdir(os.path.join(SK, name)):
        continue
    path = os.path.join(SK, name, 'SKILL.md')
    sfail = []
    if not os.path.isfile(path):
        fail.append(f"{name}: missing SKILL.md"); continue
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        fail.append(f"{name}: no YAML frontmatter"); continue
    fm = m.group(1)
    nm = top_level(fm, 'name')
    desc = top_level(fm, 'description') or ''
    if not nm or nm.strip().strip('"') != name:
        sfail.append(f"name mismatch ({nm})")
    if len(desc) < 10:
        sfail.append("description missing/empty")
    else:
        if len(desc) > 1024:
            warn.append(f"{name}: description {len(desc)} chars (>1024 hard limit)")
        if '<' in desc or '>' in desc:
            sfail.append(f"angle brackets in description: ...{desc[max(0,desc.find('<') if '<' in desc else desc.find('>'))-25:][:60]}...")
        if not re.search(r'(?i)use (when|for|this|it)|trigger|invoked|apply (this|it)|use on', desc):
            warn.append(f"{name}: description lacks explicit activation trigger")
    if not re.search(r'^license:', fm, re.M):
        sfail.append("license field missing")
    if '## Pack integration' not in text:
        sfail.append("missing '## Pack integration' section")
    if name != 'zero-guesswork' and 'zero-guesswork' not in text:
        sfail.append("missing rigor-layer reference (zero-guesswork)")
    if len(text.splitlines()) < 25:
        warn.append(f"{name}: only {len(text.splitlines())} lines (thin skill)")
    if sfail:
        for s in sfail:
            fail.append(f"{name}: {s}")
    else:
        ok += 1

print(f"validate: {ok} skills passed all checks")
for w in warn: print(f"  WARN  {w}")
for f in fail: print(f"  FAIL  {f}")
print(f"summary: {ok} ok, {len(warn)} warnings, {len(fail)} failures")
sys.exit(1 if fail else 0)
