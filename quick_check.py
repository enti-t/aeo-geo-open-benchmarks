#!/usr/bin/env python3
"""
Zero-Friction Authority — 4-Point Raw HTML Quick Check (Open-Source Lite CLI)
Tests a live URL or local HTML file as a non-JS AI retrieval bot (OAI-SearchBot / PerplexityBot)
across the 4 most common surface traps:
  1. <title> & canonical inside <head> (catches Next.js 15/16 streaming metadata into <body>)
  2. <main>/<article> byte offset (<25KB crawler truncation boundary) & SSR word count
  3. First <img> loading="lazy" above-the-fold LCP trap
  4. Unified JSON-LD @graph + @id + sameAs entity reconciliation

Full 825-line 7-category 100-point scorer, IndexNow/Wikidata readiness engine, 6 datasets,
12-chapter book & drop-in Claude Code / Cursor / Antigravity skill:
  -> https://zero-friction-authority.onrender.com/  (Launch code FIRST10 = $50 off)
"""

import json
import os
import re
import ssl
import sys
import urllib.request


def fetch_raw_html(target: str) -> str:
    if os.path.exists(target):
        with open(target, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    ctx = ssl.create_default_context()
    if os.path.exists("/etc/ssl/cert.pem"):
        ctx.load_verify_locations("/etc/ssl/cert.pem")
    req = urllib.request.Request(
        target,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
        return resp.read().decode("utf-8", errors="replace")


def run_quick_check(target: str) -> None:
    html = fetch_raw_html(target)
    head_match = re.search(r"<head\b[^>]*>(.*?)</head>", html, re.I | re.S)
    head_html = head_match.group(1) if head_match else ""

    title_in_head = bool(re.search(r"<title\b[^>]*>.*?</title>", head_html, re.I | re.S))
    title_in_body = not title_in_head and bool(re.search(r"<title\b[^>]*>.*?</title>", html, re.I | re.S))
    has_canonical = bool(re.search(r'<link\b[^>]*rel=["\']canonical["\']', head_html, re.I))

    main_match = re.search(r"<(?:main|article)\b", html, re.I)
    main_offset = main_match.start() if main_match else -1

    clean_text = re.sub(r"<(?:script|style|noscript|svg)\b[^>]*>.*?</(?:script|style|noscript|svg)>", " ", html, flags=re.I | re.S)
    words = re.findall(r"\b\w+\b", re.sub(r"<[^>]+>", " ", clean_text))

    first_img = re.search(r"<img\b[^>]*>", html, re.I)
    hero_lazy = bool(first_img and re.search(r'loading=["\']lazy["\']', first_img.group(0), re.I))

    ld_blocks = re.findall(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.I | re.S)
    has_graph, has_sameas = False, False
    for raw in ld_blocks:
        try:
            parsed = json.loads(raw.strip())
            blob = json.dumps(parsed)
            if '"@graph"' in blob:
                has_graph = True
            if '"sameAs"' in blob:
                has_sameas = True
        except Exception:
            pass

    print("=" * 74)
    print(f"ZERO-FRICTION QUICK CHECK (OAI-SearchBot Raw HTML): {target}")
    print("=" * 74)
    print(f"  SSR Word Count : {len(words)} words  |  JSON-LD Blocks : {len(ld_blocks)}")
    print(f"  <main> Offset  : {'Byte ' + str(main_offset) if main_offset >= 0 else 'MISSING (<main> not found)'}")
    print("-" * 74)

    issues = 0
    if title_in_body:
        issues += 1
        print("  [CRITICAL] <title> streamed inside <body> (configure Next.js htmlLimitedBots).")
    elif not title_in_head:
        issues += 1
        print("  [HIGH    ] Missing <title> inside <head>.")
    if not has_canonical:
        issues += 1
        print("  [HIGH    ] Missing <link rel='canonical'> inside <head>.")
    if main_offset < 0:
        issues += 1
        print("  [WARN    ] Missing <main> or <article> semantic landmark for AI reader extractors.")
    elif main_offset > 25000:
        issues += 1
        print(f"  [WARN    ] <main> starts at byte {main_offset:,} (>25KB crawler truncation risk).")
    if len(words) < 200:
        issues += 1
        print(f"  [CRITICAL] Thin non-JS HTML ({len(words)} words). OAI-SearchBot/PerplexityBot do not run JS.")
    if hero_lazy:
        issues += 1
        print("  [HIGH    ] First <img> uses loading='lazy' (hurts mobile LCP; use fetchpriority='high').")
    if len(ld_blocks) == 0:
        issues += 1
        print("  [CRITICAL] Zero JSON-LD structured data blocks found in raw HTML.")
    elif not (has_graph and has_sameas):
        issues += 1
        print(f"  [WARN    ] {len(ld_blocks)} JSON-LD block(s) found, but missing unified '@graph' or 'sameAs' links.")

    if issues == 0:
        print("  [PASS    ] Passed all 4 surface quick-checks!")
    print("-" * 74)
    print("  Want your exact 100-point score across all 7 categories (Ghost Citations,")
    print("  BLUF chunking, Princeton GEO stats, CWV/INP, E-E-A-T & auto-fix AI skill)?")
    print("  -> https://zero-friction-authority.onrender.com/  (Code FIRST10 = $50 off)")
    print("=" * 74)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 quick_check.py <https://example.com | path/to/page.html>")
        sys.exit(1)
    run_quick_check(sys.argv[1])
