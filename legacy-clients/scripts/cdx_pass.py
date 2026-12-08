#!/usr/bin/env python3
"""Wayback CDX pass for the legacy client ledger.

The live sweep (sweep.py) reused site_probe.probe(), whose snapshot count collapses
"zero in-window snapshots" and "the CDX call failed" into snaps=0. That distinction
is the whole basis of the wrong-domain flag, so this pass re-queries CDX and records
cdx_ok explicitly: only cdx_ok=true licenses a "no archive" conclusion.

Serial-ish (2 workers) with retry — archive.org times out under the 5-way concurrency
the live sweep used.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data", "sweep.jsonl")
UA = {"User-Agent": "Mozilla/5.0 (compatible; legacy-ledger/1.0)"}
CDX = ("http://web.archive.org/cdx/search/cdx?url={domain}"
       "&from=20210101&to=20230630&output=json&collapse=timestamp:6"
       "&filter=statuscode:200&limit=25")


def cdx_lookup(domain, attempts=3):
    for i in range(attempts):
        req = urllib.request.Request(CDX.format(domain=domain), headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                body = r.read().decode("utf-8", "replace").strip()
            if not body or body == "[]":
                return True, []          # real negative: archived search returned nothing
            if body.startswith("["):
                parsed = json.loads(body)
                return True, [row[1] for row in parsed[1:]]
            time.sleep(1 + i)            # unexpected payload: treat as transient
        except Exception:
            time.sleep(2 + 2 * i)
    return False, []                     # never claim a negative we did not observe


def main():
    rows = [json.loads(line) for line in open(DATA) if line.strip()]
    todo = [r for r in rows if not r.get("cdx_ok")]
    print(f"cdx pass: {len(todo)} of {len(rows)} candidates", flush=True)

    def run(r):
        ok, snaps = cdx_lookup(r["domain"])
        r["cdx_ok"] = ok
        r["snaps"] = [f"https://web.archive.org/web/{ts}/https://{r['domain']}/" for ts in snaps]
        r["snap_ts"] = snaps
        return r

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(run, todo))

    by_domain = {r["domain"]: r for r in rows}
    by_domain.update({r["domain"]: r for r in results})
    with open(DATA, "w") as f:
        for r in by_domain.values():
            f.write(json.dumps(r) + "\n")

    checked = sum(1 for r in by_domain.values() if r.get("cdx_ok"))
    withsnaps = [r for r in by_domain.values() if r.get("snaps")]
    print(f"cdx_ok: {checked}/{len(by_domain)}   candidates with in-window snapshots: {len(withsnaps)}")
    for r in sorted(withsnaps, key=lambda x: (x["project"], -len(x["snaps"]))):
        print(f"  {r['project']:<22} {r['domain']:<28} live={str(r['live']):<8} snaps={len(r['snaps']):<2} first={r['snap_ts'][0]}")


if __name__ == "__main__":
    sys.exit(main())
