#!/usr/bin/env python3
"""Signature scan: look for our own builder credit in archived pages.

Tier A requires our signature on the page, not a plausible match. The one confirmed
signature so far is "Website crafted by Perti Solutions Inc" (drgregmoloney.com,
2021-12-25). This pass greps every candidate snapshot for that family of markers plus
common theme/agency credits, so attribution is read from bytes rather than assumed.

Writes data/signatures.json: {domain: {ts, hits: [...], foreign: [...]}}
"""
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CENSUS = os.path.join(ROOT, "data", "census.json")
OUT = os.path.join(ROOT, "data", "signatures.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; legacy-ledger/1.0)"}

OURS = ["perti solutions", "perti.ca", "tenaci", "tenaci-tech", "tenacitech"]
FOREIGN = ["hopscotch", "giles design", "nu expression", "vapour", "theme by", "made by "]


def fetch(url, attempts=3, timeout=45):
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception:
            time.sleep(1 + i)
    return ""


def scan(domain, ts):
    body = fetch(f"https://web.archive.org/web/{ts}id_/https://{domain}/")
    if not body:
        return None
    low = body.lower()
    hits = sorted({k for k in OURS if k in low})
    foreign = []
    for k in FOREIGN:
        if k in low:
            i = low.find(k)
            foreign.append(re.sub(r"\s+", " ", low[max(0, i - 40):i + 40]).strip())
    built = re.findall(r"(?:crafted|designed|built|made)\s+by[^<\n]{0,50}", low)
    return {"domain": domain, "ts": ts, "hits": hits,
            "foreign": foreign[:3], "built_by": [re.sub(r"\s+", " ", b) for b in built[:3]]}


def main():
    census = json.load(open(CENSUS))
    targets = [(d, e[0]["ts"]) for d, e in census.items() if e and e[0].get("fetched")]
    print(f"signature scan: {len(targets)} snapshots", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = [r for r in pool.map(lambda t: scan(*t), targets) if r]
    out = {r["domain"]: r for r in results}
    json.dump(out, open(OUT, "w"), indent=1)
    for d, r in sorted(out.items()):
        mark = "OURS" if r["hits"] else ("foreign" if r["foreign"] else "-")
        print(f"  {d:<28} {mark:<8} hits={r['hits']} built_by={r['built_by']} foreign={r['foreign'][:1]}")


if __name__ == "__main__":
    sys.exit(main())
