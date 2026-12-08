#!/usr/bin/env python3
"""Fill card-checkout.js with a real Gumroad https URL. Does not deploy or push.
Usage:
  python3 tools/wire_gumroad_url.py --slug contractor-back-office-kit --url https://gumroad.com/l/YOUR_SLUG
Then commit the changed card-checkout.js and open a PR. Do not invent a URL.
"""
from __future__ import annotations
import argparse, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JS = ROOT / "card-checkout.js"

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--slug", default="contractor-back-office-kit")
    p.add_argument("--url", required=True)
    args = p.parse_args()
    url = args.url.strip()
    slug = args.slug.strip()
    if not re.match(r"^https://", url, re.I):
        print("URL must start with https://", file=sys.stderr); return 2
    if any(x in url.upper() for x in ("PLACEHOLDER", "EXAMPLE.COM", "YOUR_SLUG", "PASTE")):
        print("Refusing a placeholder URL. Paste the real Gumroad product link.", file=sys.stderr); return 2
    if "gumroad.com" not in url.lower() and "payhip.com" not in url.lower():
        print("Warning: URL is not on gumroad.com; continuing anyway because a card link can be any https checkout.", file=sys.stderr)
    text = JS.read_text(encoding="utf-8")
    pat = re.compile(r'("%s"\s*:\s*")([^"]*)(")' % re.escape(slug))
    if not pat.search(text):
        print(f"Slug {slug!r} not found in {JS}", file=sys.stderr); return 2
    new, n = pat.subn(r"\1" + url.replace("\\", "\\\\").replace('"', "") + r"\3", text, count=1)
    JS.write_text(new, encoding="utf-8")
    print(f"Set {slug} -> {url} in {JS.relative_to(ROOT)}")
    print("Pay-by-card button stays hidden until this file is deployed with that https URL.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
