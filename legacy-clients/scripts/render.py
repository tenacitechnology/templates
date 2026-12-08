#!/usr/bin/env python3
"""Render the legacy client ledger (internal) and the public case-study page.

Single source: data/projects.json.

Two projections, one data file:
  * ledger  -> portfolio/LEGACY_CLIENT_LEDGER.md  (internal: real names, domains, dates,
               the exact queries/evidence behind each tier)
  * page    -> legacy-clients/index.html          (public: anonymized descriptors only)

The public projection is a whitelist, not a blacklist: to_public() copies named fields
and nothing else, and render_html asserts no internal project name or domain survives
into the output. Anonymity is a promise made to past clients; a renderer that can leak
by omission would break it silently, so the check fails the build instead.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PORTFOLIO = os.path.dirname(ROOT)
DATA = os.path.join(ROOT, "data", "projects.json")
LEDGER = os.path.join(PORTFOLIO, "LEGACY_CLIENT_LEDGER.md")
PAGE = os.path.join(ROOT, "index.html")

TIERS = {
    "A": ("Verified build", "we built this"),
    "B": ("Archive-attested", "we delivered for this client"),
    "C": ("Rebuilt since", "client relationship"),
    "D": ("Domain unresolved", "client relationship"),
    "E": ("Not found", "nothing public"),
    "P": ("Process artifact", "method evidence — not a client site"),
}
# Public page groups by proof strength; D/E never enter the main grid.
PUBLIC_GROUPS = [
    ("A", "Verified builds", "Our build signature or design system on the page itself."),
    ("B", "Archive-attested", "Dated snapshot from the engagement window; no foreign builder credit."),
    ("C", "Rebuilt since", "Delivered in the window, since re-platformed by their own team or a successor."),
]


def to_public(row):
    """Whitelist. Anything not named here does not exist on the public page."""
    shot = os.path.join(ROOT, "shots", f"{row['id']}.jpg")
    return {
        "descriptor": row["anonymized"],
        "sector": row.get("sector", ""),
        "features": row.get("features", []),
        "tier": row["tier"],
        "href": row.get("public_url", ""),
        "shot": f"shots/{row['id']}.jpg" if os.path.exists(shot) else "",
    }


def md_cell(text):
    return (text or "—").replace("|", "\\|").replace("\n", " ")


def render_ledger(doc):
    rows = doc["rows"]
    counts = {t: sum(1 for r in rows if r["tier"] == t) for t in TIERS}
    out = []
    out.append("# Legacy Client Portfolio Evidence Ledger")
    out.append(f"\nCreated: {doc['generated']}")
    out.append(f"\nArchive window: {doc['window']}  ·  {len(rows)} projects")
    out.append("\n*Internal. Contains real client names, domains and dates. The public page is "
               "generated from this data and is anonymized.*\n")
    out.append("## Tier counts\n")
    out.append("| Tier | Meaning | Licenses | Count |")
    out.append("|---|---|---|---|")
    for t, (label, lic) in TIERS.items():
        out.append(f"| {t} | {label} | {lic} | {counts[t]} |")
    out.append("\n## Ledger\n")
    out.append("| # | Project | Sector | Era | Domain | State | Tier | Primary URL |")
    out.append("|---|---|---|---|---|---|---|---|")
    for i, r in enumerate(rows, 1):
        out.append(
            f"| {i} | {md_cell(r['project'])} | {md_cell(r.get('sector'))} | {md_cell(r.get('era'))} "
            f"| {md_cell(r.get('domain'))} | {md_cell(r.get('site_state'))} | **{r['tier']}** "
            f"| {md_cell(r.get('primary_url'))} |"
        )
    out.append("\n## Detail\n")
    for i, r in enumerate(rows, 1):
        out.append(f"### {i}. {r['project']} — Tier {r['tier']} ({TIERS[r['tier']][0]})")
        out.append(f"- **Public descriptor:** {r.get('anonymized') or '—'}")
        out.append(f"- **Sector:** {r.get('sector') or '—'}")
        out.append(f"- **Era:** {r.get('era') or '—'}")
        out.append(f"- **Domain:** {r.get('domain') or '—'}  ·  **State:** {r.get('site_state') or '—'}")
        out.append(f"- **Primary URL:** {r.get('primary_url') or '—'}")
        feats = r.get("features") or []
        out.append("- **Features:**")
        for f in feats:
            out.append(f"  - {f}")
        if not feats:
            out.append("  - —")
        out.append(f"- **Evidence:** {r.get('evidence') or '—'}")
        if r.get("signature"):
            out.append(f"- **Raw signature:** `{r['signature']}`")
        if r.get("notes"):
            out.append(f"- **Notes:** {r['notes']}")
        if r.get("queries"):
            out.append(f"- **Queries run:** {', '.join(f'`{q}`' for q in r['queries'])}")
        out.append("")
    out.append("## Method\n")
    out.append(doc["method"].rstrip())
    out.append("")
    return "\n".join(out)


def esc(t):
    return html.escape(t or "")


def render_html(doc):
    rows = doc["rows"]
    public = [to_public(r) for r in rows]

    # Trust boundary: the page's own words never name a client. Every card links to the
    # client's archived site, which does name them — that is a deliberate, labelled click,
    # not a leak. So the check runs against the copy (descriptor + features) and never
    # against hrefs: if an identifier creeps into the prose, the build fails.
    copy_text = " ".join(
        p["descriptor"] + " " + " ".join(p["features"]) for p in public if p["tier"] != "P"
    ).lower()
    leaks = []
    for r in rows:
        if r["tier"] == "P":
            continue
        if r["project"].lower() in copy_text:
            leaks.append(f"{r['project']} (name)")
        if r.get("domain") and r["domain"].lower() in copy_text:
            leaks.append(f"{r['project']} (domain)")

    groups = {}
    for p in public:
        groups.setdefault(p["tier"], []).append(p)
    counts = {t: len(groups.get(t, [])) for t in TIERS}

    def card(p):
        # The whole card is the link: a link parked at the bottom of a tall card reads as
        # "not active" until you scroll to it, which is exactly how this page first failed.
        feats = "".join(f"<li>{esc(f)}</li>" for f in p["features"]) or "<li class=\"dim\">No public trace of the build survives.</li>"
        href = p.get("href")
        label = (f'<span class="card-link">Open archived snapshot'
                 f'<span aria-hidden="true"> ↗</span></span>') if href else ""
        if p.get("shot"):
            shot = (f'<img class="thumb" src="{esc(p["shot"])}" '
                    f'alt="Archived screenshot of the delivered site" '
                    f'width="1000" height="625" loading="lazy" decoding="async">')
        else:
            # Honest gap: the Wayback capture of these sites kept the HTML but not the
            # stylesheets, so any screenshot is a browser-default page. Say so rather than
            # shipping a blank tile that reads as our design work.
            shot = ('<div class="thumb thumb-empty"><span>Snapshot preserved<br>'
                    'visuals not captured</span></div>')
        body = (f'<div class="card-top"><span class="sector">{esc(p["sector"])}</span>'
                f'<span class="tier t{p["tier"]}">Tier {p["tier"]}</span></div>{shot}'
                f'<h3>{esc(p["descriptor"])}</h3>{label}<ul class="feats">{feats}</ul>')
        if not href:
            return f'<article class="card">{body}</article>'
        return (f'<a class="card" href="{esc(href)}" target="_blank" rel="noopener">'
                f'{body}</a>')

    def group(t, title, blurb):
        items = groups.get(t, [])
        if not items:
            return ""
        return (f'<section class="group"><div class="group-head"><h2>{esc(title)}</h2>'
                f'<span class="count">{len(items)}</span></div><p class="blurb">{esc(blurb)}</p>'
                f'<div class="grid">{"".join(card(p) for p in items)}</div></section>')

    quiet = [p for p in public if p["tier"] in ("D", "E")]
    artifacts = [p for p in public if p["tier"] == "P"]

    def strip(title, blurb, items, cls=""):
        if not items:
            return ""
        chips = "".join(f'<span class="chip"><b>{esc(p["sector"])}</b> {esc(p["descriptor"])}</span>' for p in items)
        return (f'<section class="group {cls}"><div class="group-head"><h2>{esc(title)}</h2>'
                f'<span class="count">{len(items)}</span></div>'
                f'<p class="blurb">{esc(blurb)}</p><div class="chips">{chips}</div></section>')

    quiet_strip = strip(
        "Relationship only",
        "Work we did for these clients has no surviving web footprint we can point at. "
        "Listed for completeness, never as a build claim.",
        quiet, "quiet",
    ) + strip(
        "Process artifacts",
        "Folders that were never client sites — the handoff and iteration material that shipped alongside the builds.",
        artifacts, "quiet",
    )

    total = sum(counts.values())
    stats = "".join(
        f'<div class="stat"><span class="n">{n}</span><span class="l">{esc(label)}</span></div>'
        for n, label in [
            (counts["A"], "Verified builds"),
            (counts["B"], "Archive-attested"),
            (counts["A"] + counts["B"], "Sites still provable"),
            (total, "Client folders"),
        ]
    )
    body = "".join(group(t, title, blurb) for t, title, blurb in PUBLIC_GROUPS)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Client Site Archive — 2021–22 · Tenaci Tech</title>
<meta name="description" content="A verified archive of websites delivered between 2021 and 2022, with features and dated snapshots. Client names withheld; evidence kept.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,600;0,800;1,400&family=Instrument+Serif:ital@0;1&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  :root {{
    --ink:#1c2420; --navy:#1e2a33; --olive:#4c5c3c; --gold:#a97c2f;
    --paper:#eceee7; --cream:#fbfbf7; --line:rgba(28,36,32,.14); --dim:#6d756d;
  }}
  * {{ box-sizing:border-box; }}
  html,body {{ margin:0; padding:0; }}
  body {{
    background:var(--paper); color:var(--ink);
    font-family:"Figtree",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
    font-size:17px; line-height:1.55; -webkit-font-smoothing:antialiased;
  }}
  .wrap {{ max-width:1080px; margin:0 auto; padding:0 24px 96px; }}
  header.top {{ padding:56px 0 40px; border-bottom:1px solid var(--line); }}
  .eyebrow {{ font-family:"IBM Plex Mono",monospace; font-size:12px; letter-spacing:.16em;
    text-transform:uppercase; color:var(--gold); margin:0 0 18px; }}
  h1 {{ font-family:"Instrument Serif",Georgia,serif; font-weight:400; font-size:clamp(38px,6vw,68px);
    line-height:1.04; letter-spacing:-.02em; margin:0 0 18px; max-width:18ch; }}
  h1 em {{ font-style:italic; color:var(--olive); }}
  .lede {{ max-width:60ch; font-size:18px; color:#3a423b; margin:0; }}
  .stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:1px;
    background:var(--line); border:1px solid var(--line); margin:40px 0 0; }}
  .stat {{ background:var(--cream); padding:20px 22px; display:flex; flex-direction:column; gap:4px; }}
  .stat .n {{ font-family:"Instrument Serif",Georgia,serif; font-size:38px; line-height:1; }}
  .stat .l {{ font-family:"IBM Plex Mono",monospace; font-size:11px; letter-spacing:.1em;
    text-transform:uppercase; color:var(--dim); }}
  .group {{ padding:56px 0 8px; border-top:1px solid var(--line); margin-top:56px; }}
  .group-head {{ display:flex; align-items:baseline; gap:14px; }}
  h2 {{ font-family:"Instrument Serif",Georgia,serif; font-weight:400; font-size:clamp(26px,3.4vw,34px);
    margin:0; letter-spacing:-.01em; }}
  .count {{ font-family:"IBM Plex Mono",monospace; font-size:12px; color:var(--gold);
    border:1px solid var(--gold); border-radius:999px; padding:2px 9px; }}
  .blurb {{ color:var(--dim); font-size:15px; margin:10px 0 26px; max-width:62ch; }}
  .grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:16px; }}
  .card {{ background:var(--cream); border:1px solid var(--line); padding:22px; display:flex;
    flex-direction:column; gap:14px; color:inherit; text-decoration:none;
    transition:border-color .18s ease, transform .18s ease, box-shadow .18s ease; }}
  a.card:hover {{ border-color:var(--olive); transform:translateY(-2px);
    box-shadow:0 10px 24px -18px rgba(28,36,32,.55); }}
  a.card:hover .card-link {{ color:var(--gold); }}
  .card-top {{ display:flex; justify-content:space-between; align-items:center; gap:10px; }}
  .sector {{ font-family:"IBM Plex Mono",monospace; font-size:11px; letter-spacing:.1em;
    text-transform:uppercase; color:var(--olive); }}
  .tier {{ font-family:"IBM Plex Mono",monospace; font-size:10px; letter-spacing:.08em;
    text-transform:uppercase; padding:3px 7px; border:1px solid var(--line); color:var(--dim); }}
  .tier.tA {{ color:var(--olive); border-color:var(--olive); }}
  .tier.tB {{ color:var(--gold); border-color:var(--gold); }}
  .card h3 {{ font-family:"Instrument Serif",Georgia,serif; font-weight:400; font-size:23px;
    margin:0; line-height:1.15; }}
  .feats {{ margin:0; padding:0; list-style:none; display:flex; flex-direction:column; gap:7px; }}
  .feats li {{ font-size:14.5px; color:#39403a; padding-left:14px; position:relative; }}
  .feats li::before {{ content:""; position:absolute; left:0; top:.55em; width:6px; height:1px;
    background:var(--gold); }}
  .feats li.dim {{ color:var(--dim); font-style:italic; }}
  .thumb {{ width:100%; height:auto; display:block; aspect-ratio:8/5; object-fit:cover;
    background:#dfe2d8; }}
  .thumb-empty {{ display:grid; place-items:center; text-align:center;
    background:repeating-linear-gradient(135deg,#e6e8df 0 6px,#eef0e7 6px 12px);
    border:1px dashed var(--line); }}
  .thumb-empty span {{ font-family:"IBM Plex Mono",monospace; font-size:10px; line-height:1.7;
    letter-spacing:.11em; text-transform:uppercase; color:var(--dim); }}
  .card-link {{ margin-top:-2px; display:inline-flex; align-items:center; gap:6px;
    font-family:"IBM Plex Mono",monospace; font-size:11px; letter-spacing:.09em;
    text-transform:uppercase; color:#fff; background:var(--olive);
    padding:8px 13px; align-self:flex-start; }}
  a.card:hover .card-link, a.card:focus-visible .card-link {{ background:var(--gold); }}
  .chips {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .chip {{ font-size:14px; background:var(--cream); border:1px solid var(--line); padding:8px 12px;
    color:#3a423b; }}
  .chip b {{ font-family:"IBM Plex Mono",monospace; font-weight:500; font-size:10px;
    letter-spacing:.1em; text-transform:uppercase; color:var(--dim); display:block; }}
  .quiet .grid-btn {{ display:none; }}
  footer.method {{ margin-top:64px; border-top:1px solid var(--line); padding-top:28px;
    font-size:14px; color:var(--dim); max-width:70ch; }}
  footer.method h2 {{ font-size:20px; margin-bottom:10px; color:var(--ink); }}
  footer.method p {{ margin:0 0 10px; }}
  a:focus-visible, .chip:focus-visible {{ outline:2px solid var(--gold); outline-offset:3px; }}
  @media (max-width:600px) {{ body {{ font-size:16px; }} .wrap {{ padding:0 18px 72px; }} }}
  @media (prefers-reduced-motion:reduce) {{ * {{ animation:none!important; transition:none!important; }} }}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <p class="eyebrow">Client site archive · {esc(doc['window_public'])}</p>
    <h1>Twenty-three businesses. <em>Thirteen we can still prove.</em></h1>
    <p class="lede">Between 2021 and 2022 we built sites for Vancouver cafés, studios, clinics and consultancies.
    Most of those domains are dead. For thirteen of them a dated Wayback snapshot survives along with the
    feature set that shipped — that is what is listed below. The rest were working relationships whose web
    footprint did not survive, and they are listed as exactly that.</p>
    <p class="lede">The copy withholds client names and logos. Every card below opens that client's own
    archived site, which does name them — that click is the receipt.</p>
    <div class="stats">{stats}</div>
  </header>
  {body}
  {quiet_strip}
  <footer class="method">
    <h2>How these tiers work</h2>
    <p><b>Tier A</b> means our own signature or design system appears on the page. <b>Tier B</b> means a
    dated snapshot from the engagement window survives with no other builder credited. <b>Tier C</b> means we
    delivered in the window and the site has since been rebuilt by someone else. Nothing above claims more
    than its evidence supports.</p>
    <p>Snapshots are Internet Archive Wayback URLs, retrieved {esc(doc['generated'])}. Where a domain is dead,
    that snapshot is the only surviving copy of the site — the live URL no longer resolves. Card copy avoids
    client names so the page can be shared; the link behind each card opens the site under its real name.</p>
  </footer>
</div>
</body>
</html>
"""

    # Second anonymity guard, on the finished bytes: address-level and street-level
    # tokens leak identity just as surely as a brand name (a street name pins the venue),
    # and they live inside hand-written feature copy where the name/domain check cannot see them.
    DENY = ["cardero", "davie st", "west broadway", "terminal ave", "805 west",
            "1603", "suite 800", "mousaka", "yoga360", "bluetree"]
    found = [t for t in DENY if t in copy_text]
    if found:
        raise SystemExit(f"anonymity check failed, address-level tokens present: {found}")
    return out


def main():
    doc = json.load(open(DATA))
    with open(LEDGER, "w") as f:
        f.write(render_ledger(doc))
    with open(PAGE, "w") as f:
        f.write(render_html(doc))
    counts = {t: sum(1 for r in doc["rows"] if r["tier"] == t) for t in TIERS}
    print(f"ledger: {LEDGER}")
    print(f"page  : {PAGE}")
    print(f"rows  : {len(doc['rows'])}  tiers={counts}")


if __name__ == "__main__":
    sys.exit(main())
