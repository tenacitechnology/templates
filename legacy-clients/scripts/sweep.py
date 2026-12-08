#!/usr/bin/env python3
"""Batch domain sweep for the legacy client ledger.

Sweeps candidate domains per project (name -> .com/.ca/.co) and probes each with
the web-archaeology site_probe module (live status + windowed Wayback snapshots).

Writes one JSON object per candidate to data/sweep.jsonl. Resumable: candidates
already present in the output are skipped.
"""
import importlib.util
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROBE_PATH = os.path.expanduser(
    "~/.hermes/skills/research/web-archaeology/scripts/site_probe.py"
)
OUT = os.path.join(ROOT, "data", "sweep.jsonl")
WINDOW = ("20210101", "20230630")

spec = importlib.util.spec_from_file_location("site_probe", PROBE_PATH)
probe_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe_mod)

# project -> explicit candidates (slug guesses, TLD sweep applied to each)
PROJECTS = {
    "Amare": ["amare", "amarevancouver"],
    "AmberPacific": ["amberpacificstudios", "amberpacific"],
    "Blue tree": ["bluetree", "blue-tree"],
    "CarderoCafe": ["carderocafe", "cardero-cafe"],
    "chris funk": ["chrisfunk", "chrisfunkdesign"],
    "classic pkg": ["classicpkg", "classicpackaging"],
    "DesignInteriors": ["designinteriors", "design-interiors"],
    "DrGregMoloney": ["drgregmoloney", "gregmoloney"],
    "green leaf salad bar": ["greenleafsaladbar", "greenleaf"],
    "Living Lotus": ["livinglotus", "thelivinglotus"],
    "Madelin604": ["madelin604", "madelin"],
    "mitierra": ["mitierra", "mitierracafe"],
    "MVMT": ["mvmt", "mvmtvancouver"],
    "operate remote": ["operateremote", "operate-remote"],
    "perti": ["perti", "pertiagency"],
    "PilatesInc": ["pilatesinc", "pilates-inc"],
    "Tattoers": ["tattoers", "thetattoers"],
    "TheModernVancouver": ["themodernvancouver", "modernvancouver"],
    "ThePenthouse": ["thepenthouse", "penthousevancouver"],
    "vuff": ["vuff", "vuffvancouver"],
    "YOGA 360": ["yoga360", "yoga-360"],
}
TLDS = ["com", "ca", "co"]


def candidates():
    out = []
    for project, slugs in PROJECTS.items():
        for slug in slugs:
            for tld in TLDS:
                out.append((project, f"{slug}.{tld}"))
    return out


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    done.add(json.loads(line)["domain"])
                except Exception:
                    pass

    todo = [(p, d) for p, d in candidates() if d not in done]
    print(f"probing {len(todo)} candidates ({len(done)} already done)", flush=True)

    def run(item):
        project, domain = item
        try:
            r = probe_mod.probe(domain, WINDOW[0], WINDOW[1])
        except Exception as e:
            r = {"domain": domain, "live": None, "title": "", "snaps": [], "flags": [f"ERROR {e}"]}
        r["project"] = project
        return r

    with ThreadPoolExecutor(max_workers=5) as pool, open(OUT, "a") as f:
        for r in pool.map(run, todo):
            f.write(json.dumps(r) + "\n")
            f.flush()
            print(
                f"{r['project']:<22} {r['domain']:<28} live={str(r['live']):<8} "
                f"snaps={len(r['snaps']):<2} {r['title'][:40]}",
                flush=True,
            )
    print("SWEEP-DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
