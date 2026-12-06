#!/usr/bin/env python3
"""fetch_asset.py — download an open-source game asset and record provenance.

Part of open-source-sourcing (human-3d-web-game-skills). Downloads the asset,
computes sha256, and appends an entry to ASSETS.md with license + author + source
at fetch time (never "add credits later"). Refuses NC/ND/unknown licenses unless
--allow-unknown is given.

Usage:
  python fetch_asset.py <url> --name rock_moss_01 --license CC0 \
      --author "Poly Haven" --source https://polyhaven.com/a/rock_moss_01 \
      [--license-url https://creativecommons.org/publicdomain/zero/1.0/] \
      [--out assets/models] [--assets-md ASSETS.md] [--allow-unknown] [--dry-run]
"""
import argparse, datetime, hashlib, os, re, sys, urllib.request

REFUSED = re.compile(r'(?i)\b(NC\b|-NC\b|ND\b|-ND\b|non-?commercial|no-?deriv|unknown|tbd)')
ALLOWED_HINT = re.compile(r'(?i)\b(CC0|public domain|MIT|Apache|BSD|OFL|CC-?BY)\b')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('url')
    ap.add_argument('--name', required=True)
    ap.add_argument('--license', required=True)
    ap.add_argument('--author', required=True)
    ap.add_argument('--source', required=True)
    ap.add_argument('--license-url', default='')
    ap.add_argument('--out', default='assets')
    ap.add_argument('--assets-md', default='ASSETS.md')
    ap.add_argument('--allow-unknown', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    # License gate (rule 1 of the skill)
    if REFUSED.search(a.license) and not a.allow_unknown:
        print(f"REFUSED: license '{a.license}' matches NC/ND/unknown. "
              f"Choose a free license or pass --allow-unknown after asking the user.")
        sys.exit(3)
    if not ALLOWED_HINT.search(a.license):
        print(f"WARN: license '{a.license}' is not a recognized free license — double-check it.")
        if not a.allow_unknown:
            print("      (pass --allow-unknown only after reading the license terms)")
            sys.exit(3)

    # Derive filename from URL
    fname = a.url.split('?')[0].rstrip('/').split('/')[-1] or (a.name + '.bin')
    fname = re.sub(r'[^\w.\-]', '_', fname)
    dest = os.path.join(a.out, fname)

    sha = 'dry-run'
    if not a.dry_run:
        os.makedirs(a.out, exist_ok=True)
        req = urllib.request.Request(a.url, headers={'User-Agent': 'human-3d-web-game-skills/fetch_asset'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
        except Exception as e:
            print(f"DOWNLOAD FAILED: {e}")
            sys.exit(2)
        with open(dest, 'wb') as f:
            f.write(data)
        sha = hashlib.sha256(data).hexdigest()
        print(f"downloaded: {dest} ({len(data)} bytes, sha256 {sha[:16]}…)")
    else:
        print(f"dry-run: would download {a.url} -> {dest}")

    # Provenance entry (rule 2: record at fetch time)
    today = datetime.date.today().isoformat()
    entry = (
        f"\n| {a.name} | `{dest}` | [{fname}]({a.url}) | {a.author} | {a.license}"
        f"{f' ([text]({a.license_url}))' if a.license_url else ''} | {a.source} | {today} | `{sha[:16]}` |"
    )
    md = a.assets_md
    if not os.path.exists(md):
        with open(md, 'w', encoding='utf-8') as f:
            f.write("# Asset provenance manifest\n\n"
                    "Every row was written at fetch time by fetch_asset.py. Do not delete rows.\n\n"
                    "| Name | File | Download | Author | License | Source page | Retrieved | sha256 |\n"
                    "| --- | --- | --- | --- | --- | --- | --- | --- |\n")
    with open(md, 'a', encoding='utf-8') as f:
        f.write(entry + "\n")
    print(f"provenance recorded in {md}")

    # Attribution reminder (rule 3)
    if re.search(r'(?i)CC-?BY', a.license):
        print(f"REMINDER: CC-BY requires attribution — add to CREDITS.md/credits screen:\n"
              f'  - "{a.name}" by {a.author} — {a.license} — {a.source}')
    else:
        print(f"courtesy credit suggested: \"{a.name}\" by {a.author} — {a.license} — {a.source}")

if __name__ == '__main__':
    main()
