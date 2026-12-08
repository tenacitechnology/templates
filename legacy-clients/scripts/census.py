#!/usr/bin/env python3
"""Feature census for legacy client candidates.

For each candidate domain with in-window Wayback snapshots, fetch the raw archived
page (id_ = original bytes, no Wayback toolbar) and extract the facts that both
(a) describe what the site did, and (b) discriminate our client from a namesake
brand: platform marker, builder credit, locality, business type, nav surface.

Writes data/census.json keyed by domain. Serial-ish with retry — archive.org 429s
under concurrency.
"""
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SWEEP = os.path.join(ROOT, "data", "sweep.jsonl")
OUT = os.path.join(ROOT, "data", "census.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; legacy-ledger/1.0)"}

PLATFORMS = {
    "squarespace": ["static1.squarespace.com", "squarespace.com", "sqs-block"],
    "wix": ["wix.com", "parastorage.com", "wixstatic"],
    "shopify": ["cdn.shopify.com", "shopify.com", "Powered by Shopify"],
    "wordpress": ["wp-content", "wp-json", "wordpress"],
    "webflow": ["webflow.com", "webflow.js"],
    "godaddy": ["godaddy", "wsimg.com"],
    "duda": ["duda", "dudamobile"],
    "react/js": ["_next/static", "__NEXT_DATA__", "react-dom"],
}
CREDIT_PATTERNS = [
    r"site\s+by[^<\n]{0,60}", r"designed\s+by[^<\n]{0,60}", r"built\s+by[^<\n]{0,60}",
    r"web\s+design[^<\n]{0,50}", r"powered\s+by[^<\n]{0,50}", r"©[^<\n]{0,80}",
    r"copyright[^<\n]{0,80}",
]
CITIES = ["vancouver", "british columbia", "burnaby", "richmond", "victoria",
          "north vancouver", "surrey", "coquitlam", "kelowna", "whistler"]


def fetch(url, attempts=3, timeout=45):
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception:
            time.sleep(2 + 2 * i)
    return ""


def text_of(h):
    h = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", h)
    t = re.sub(r"(?s)<[^>]+>", " ", h)
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip()


def census(domain, ts):
    url = f"https://web.archive.org/web/{ts}id_/https://{domain}/"
    body = fetch(url)
    if not body:
        return {"domain": domain, "ts": ts, "fetched": False}

    low = body.lower()
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", body)
    desc = re.search(r'(?is)<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']{0,200})', body)
    gen = re.findall(r'(?is)<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']{0,80})', body)
    nav = []
    for m in re.finditer(r'(?is)<a[^>]*href=["\'][^"\'#]*["\'][^>]*>\s*([A-Za-z][A-Za-z &/\'-]{2,26})\s*</a>', body):
        v = html.unescape(m.group(1).strip())
        if v.lower() not in [n.lower() for n in nav]:
            nav.append(v)
    txt = text_of(body)
    credits = []
    for pat in CREDIT_PATTERNS:
        for m in re.finditer(pat, txt, re.I):
            s = m.group(0).strip()
            if s not in credits:
                credits.append(s)
    return {
        "domain": domain, "ts": ts, "fetched": True,
        "bytes": len(body),
        "title": html.unescape(re.sub(r"\s+", " ", title.group(1))).strip()[:100] if title else "",
        "desc": html.unescape(desc.group(1)).strip()[:160] if desc else "",
        "generator": gen[:2],
        "platform": [p for p, marks in PLATFORMS.items() if any(mk.lower() in low for mk in marks)],
        "cities": [c for c in CITIES if c in txt.lower()],
        "phones": re.findall(r"tel:([+0-9()\-. ]{7,20})", body)[:3],
        "nav": nav[:14],
        "credits": credits[:6],
        "headline": txt[:600],
    }


def main():
    rows = [json.loads(l) for l in open(SWEEP) if l.strip()]
    targets = {}
    for r in rows:
        if r.get("snaps") and not r.get("census_done"):
            # first + middle snapshot give the most stable read
            ts = r["snap_ts"]
            targets[r["domain"]] = [ts[0], ts[len(ts) // 2]] if len(ts) > 2 else ts[:1]

    existing = {}
    if os.path.exists(OUT):
        existing = json.load(open(OUT))
    print(f"census: {len(targets)} candidate domains", flush=True)

    def run(item):
        domain, stamps = item
        return domain, [census(domain, t) for t in stamps]

    with ThreadPoolExecutor(max_workers=3) as pool:
        for domain, results in pool.map(run, list(targets.items())):
            existing[domain] = results
            r0 = results[0]
            print(f"\n### {domain}  ({r0.get('ts')}) bytes={r0.get('bytes')} fetched={r0.get('fetched')}", flush=True)
            print(f"  title  : {r0.get('title','')[:80]}", flush=True)
            print(f"  plat   : {r0.get('platform')}  gen={r0.get('generator')}  cities={r0.get('cities')}", flush=True)
            print(f"  nav    : {r0.get('nav', [])[:10]}", flush=True)
            print(f"  credits: {r0.get('credits', [])[:3]}", flush=True)
            print(f"  head   : {r0.get('headline','')[:220]}", flush=True)

    json.dump(existing, open(OUT, "w"), indent=1)
    print("\nCENSUS-DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
