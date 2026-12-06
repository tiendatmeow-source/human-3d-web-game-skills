#!/usr/bin/env python3
"""strings_extract.py — build a text registry from game code for the humanizer pass.

Part of game-humanizer (human-3d-web-game-skills). Scans source files for UI-ish
string literals and writes them to a registry file (JSON or text) so the
game-humanizer sweep never misses a string (game-router's text registry rule).

Usage:
  python strings_extract.py src/ --out text-registry.json
  python strings_extract.py src/components --ext .tsx,.jsx --min-len 3 --out reg.json
  python strings_extract.py src/ --format text   # plain list instead of JSON

Heuristic: quoted literals with letters AND (space or punctuation), length within
range; skips imports/paths/urls/enum-like SCREAMING_CASE/css units/console args.
It OVER-reports rather than under-reports — a false positive is a 2-second discard;
a missed string ships as placeholder text.
"""
import argparse, json, os, re, sys

SKIP_PATTERNS = [
    re.compile(r'^[\w./\\-]+\.(js|ts|tsx|jsx|json|png|jpg|jpeg|glb|gltf|mp3|ogg|wav|woff2?|css|svg|html)$', re.I),
    re.compile(r'^(https?://|/|\./|\.\./)'),                # urls & paths
    re.compile(r'^[A-Z0-9_]+$'),                            # SCREAMING_CASE enums/keys
    re.compile(r'^(GET|POST|PUT|DELETE|PATCH)$'),
    re.compile(r'^[-.#]?[\d.\s]*(px|em|rem|%|vh|vw|s|ms|deg|fr)$', re.I),
    re.compile(r'^[\d.\s+-]+$'),                            # pure numbers
    re.compile(r'^[a-z][a-zA-Z0-9]*$'),                     # single camelCase identifiers
]
LIT = re.compile(r"""(['"])((?:\\.|(?!\1)[^\\\n])*)\1""")
TEXT_NODE = re.compile(r'>([^<>{}]{2,})<')            # JSX/HTML text children
MARKUP_EXT = ('.jsx', '.tsx', '.html', '.vue', '.svelte')
CODE_CHARS = re.compile(r'[=&|;$()`\[\]]')

def interesting(s: str, min_len: int, max_len: int) -> bool:
    if not (min_len <= len(s) <= max_len):
        return False
    if not re.search(r'[A-Za-z]{2,}', s):
        return False
    has_space_or_punct = bool(re.search(r'[\s.!?,;:\'"\u2026]', s))
    looks_phrase = bool(re.search(r'[A-Za-z]{2,}.*[A-Za-z]{2,}', s))
    if not (has_space_or_punct and looks_phrase):
        return False
    for p in SKIP_PATTERNS:
        if p.match(s.strip()):
            return False
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('path')
    ap.add_argument('--out', default='text-registry.json')
    ap.add_argument('--ext', default='.js,.ts,.jsx,.tsx,.html,.vue,.svelte')
    ap.add_argument('--min-len', type=int, default=3)
    ap.add_argument('--max-len', type=int, default=160)
    ap.add_argument('--format', choices=['json', 'text'], default='json')
    a = ap.parse_args()
    exts = tuple(e.strip() for e in a.ext.split(','))
    found = []
    for root, dirs, files in os.walk(a.path):
        dirs[:] = [d for d in dirs if d not in ('node_modules', '.git', 'dist', 'build')]
        for fn in sorted(files):
            if not fn.endswith(exts):
                continue
            fp = os.path.join(root, fn)
            try:
                text = open(fp, encoding='utf-8', errors='ignore').read()
            except OSError:
                continue
            for m in LIT.finditer(text):
                s = m.group(2)
                try:
                    s = bytes(s, 'utf-8').decode('unicode_escape') if '\\u' in s or '\\x' in s else s
                except Exception:
                    pass
                if interesting(s, a.min_len, a.max_len):
                    line = text[:m.start()].count('\n') + 1
                    found.append({'file': fp, 'line': line, 'text': s})
            if fn.endswith(MARKUP_EXT):
                for m in TEXT_NODE.finditer(text):
                    s = m.group(1).strip()
                    if CODE_CHARS.search(s):
                        continue
                    if not (a.min_len <= len(s) <= a.max_len and re.search(r'[A-Za-z]{2,}', s)):
                        continue
                    if any(p.match(s) for p in SKIP_PATTERNS):
                        continue
                    line = text[:m.start()].count('\n') + 1
                    found.append({'file': fp, 'line': line, 'text': s})
    seen, uniq = set(), []
    for f in found:
        key = f['text']
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    if a.format == 'json':
        json.dump({'count': len(uniq), 'strings': uniq}, open(a.out, 'w', encoding='utf-8'),
                  ensure_ascii=False, indent=2)
    else:
        with open(a.out, 'w', encoding='utf-8') as f:
            for u in uniq:
                f.write(f"{u['file']}:{u['line']}\t{u['text']}\n")
    print(f"strings_extract: {len(uniq)} unique strings -> {a.out}")
    print("next: run game-humanizer over the registry, then humanizer-score on samples.")

if __name__ == '__main__':
    main()
