# Legacy Client Portfolio Evidence Ledger — 23 projects, 2021–22

Created: 2026-12-08

## Problem Frame

The business-development claim ("we did this") rests on a Finder screenshot of 23 client folders from 2021–22 — `CarderoCafe`, `AmberPacific`, `PilatesInc`, `YOGA 360`, and 19 others. The folders are the only surviving local trace of that era; they are **not on this machine** (checked: `~`, `/Volumes/mac`, `~/Library/CloudStorage/GoogleDrive-…/My Drive`). What survives publicly is the clients' own websites — live for some, dead for most.

Today there is no artifact that answers, per project: *what did we build, is it still up, and can I show it?* Without one, the 2021–22 era is unshowable and the business-development and scaling claims collapse into assertion.

The proof we need is a per-project row that resolves to a **clickable URL that a stranger can open** — the live site, or a dated Internet Archive snapshot from the engagement window.

## Goal Capsule

**Objective:** A single verified ledger — project → features → website (live, or archive-evidenced) — plus a deployed case-study page, so the 2021–22 era becomes demonstrable rather than claimed.

**Means:** Per-project domain resolution and archive archaeology, with confidence labeled on every row instead of asserted.

**Not the goal:** A redesign of the current J4V portfolio, client outreach, or recovering the original source files.

## Scope

**In scope**
- The 23 folders in the screenshot (listed below), plus any further folders the user supplies.
- Public website evidence: live site state, Wayback snapshots inside the engagement window, and features readable from archive HTML.
- Two artifacts: canonical markdown ledger + HTML case-study page deployed to `tenaci-tech.com/portfolio/`.

**Out of scope**
- The current J4V / Tenaci portfolio era (`j4v-top-coach`, `j4v-founders-deck-x7k2`, `j4v-architecture-v3-4b80`, dashboards) — already curated in `J4V_PORTFOLIO_CURATION.md`.
- Recovering deleted source files, or contacting past clients.
- Revenue/ROI numbers for these engagements — not recoverable from public evidence.

**Assumption (recorded, not resolved):** every folder is treated as our build, with confidence labeled separately. Per user decision, this is a list-as-is policy — the ledger never asserts a build it cannot evidence, and the confidence field carries that distinction.

## Project Inventory (source: screenshot, 2026-12-08 13.17.38.jpg, 401×858)

Folder modified-dates are **year-truncated at the image edge** — the screenshot is 401px wide, so the capture itself clipped them. Treat dates as month/day within 2021–2022, never as precise evidence.

| # | Folder | Folder mtime (as visible) |
|---|---|---|
| 1 | Amare | 12/11/202? |
| 2 | AmberPacific | 11/19/202? |
| 3 | Blue tree | 11/9/202? |
| 4 | CarderoCafe | 8/4/2021 |
| 5 | chris funk | 9/13/202? |
| 6 | classic pkg | 10/29/202? |
| 7 | Design suggestions | 7/31/202? |
| 8 | DesignInteriors | 9/4/2021 |
| 9 | DrGregMoloney | 4/1/2022 |
| 10 | green leaf salad bar | 6/22/202? |
| 11 | Living Lotus | 7/22/202? |
| 12 | Madelin604 | 9/1/2021 |
| 13 | mitierra | 1/7/2022 |
| 14 | MVMT | 7/7/2021 |
| 15 | operate remote | 6/16/202? |
| 16 | perti | 1/15/202? |
| 17 | PilatesInc | 8/12/202? |
| 18 | support link | 6/19/202? |
| 19 | Tattoers | 4/7/2022 |
| 20 | TheModernVancouver | 2/17/202? |
| 21 | ThePenthouse | 2/9/2022 |
| 22 | vuff | 12/14/202? |
| 23 | YOGA 360 | 3/25/202? |

`support link` and `Design suggestions` are not clients — they are artifacts of client work. Classified separately: evidence of *method* (support handoff, design iteration), not of a shipped site.

## Evidence Model

One row per project, seven fields. Every field is either evidenced (with a source URL) or empty — never filled by inference.

| Field | Definition | Required evidence |
|---|---|---|
| `project` | Folder name, verbatim | screenshot |
| `domain` | The client's website domain | resolved by the ladder below |
| `site_state` | `live` / `dead-domain` / `live-different-build` / `unknown` | HTTP status + rendered check |
| `primary_url` | The URL a stranger can open today | live URL or Wayback snapshot URL |
| `features` | What the site does, in build terms | nav/route/script/asset census of the captured page |
| `confidence` | Tier below | the evidence that supports the tier |
| `era` | Engagement window used for archive search | folder mtime ±6 months |

### Confidence tiers

| Tier | Meaning | Evidence that earns it |
|---|---|---|
| **A — Verified build** | We built it, and the page proves it | our credit in page source/footer, our deploy signature, or design tokens matching our system, on a snapshot inside the window |
| **B — Archive-attested** | The site existed in the window; ours by folder record | dated Wayback snapshot inside the window, no foreign builder credit |
| **C — Rebuilt since** | Site now runs someone else's build | live site with a different generator/stack than the window snapshot |
| **D — Domain unresolved** | Business located, site never confirmed | only directory/social presence |
| **E — Not found** | No public trace | negative result on every ladder step, recorded with queries run |

Tier A is the only tier that supports "we built this" publicly. B supports "we delivered for this client". C and D support "client relationship" only — the HTML page must not present A-tier language for them.

## Method — domain resolution ladder

Run in order per project; stop at the first step that yields a confirmed domain. Every step's query is recorded in the ledger so a negative result is reproducible.

1. **Name → domain sweep.** Candidate domains from the business name across `.com .ca .co`, checked live and against Wayback CDX. Cheap, resolves the majority.
2. **Search by business name + city.** The folder set is Vancouver-weighted (`TheModernVancouver`, `Madelin604`, `CarderoCafe` are all Vancouver). Query `<name> Vancouver` and read the top results for an owned domain.
3. **CDX confirmation.** `web.archive.org/cdx/search/cdx?url=<domain>&from=<window-start>&to=<window-end>&filter=statuscode:200`. Snapshots inside the window promote the row to Tier B; snapshots only *before* the window flag a wrong-domain guess.
4. **Directory/social fallback.** Instagram, LinkedIn, BIA pages — a business that is still trading but has no site lands at Tier D.
5. **Record negative.** Tier E with the exact queries run, so the absence is auditable rather than a shrug.

### Feature census

Read from the winning URL (live if ours, else the in-window snapshot). Extract: page title, routes/nav labels, platform signature (generator meta, Shopify/Wix/WordPress markers, script bundles), and commerce/interaction surfaces (cart, booking, forms, maps, galleries). Convert platform facts into **build features** — "Shopify storefront with product catalogue" is a feature; "Powered by Shopify" alone is not.

### Rendering rule (proven in pilot)

`curl` returns an empty `<title>` on JS-rendered sites — verified on `amberpacificstudios.com` and `pilatesinc.ca`, both of which return HTTP 200 but serve a JS shell. Any live site whose curl body has no title, or under ~2KB of visible text, gets re-read with `browser_exec` (`page_info` + `js` DOM read). Archive snapshots render acceptably from raw HTML and do not need this escalation.

## Phases

**Phase 1 — Resolve domains (23 rows).** Ladder steps 1–2 for every project, batched ~6 per pass, appending each result to the ledger file rather than holding it in context. Output: every row has a domain or an explicit Tier E.

**Phase 2 — Archive evidence (dead + changed sites).** CDX window query per confirmed domain; capture the best in-window snapshot URL plus its first-seen date. Output: `primary_url` populated for every resolvable row.

**Phase 3 — Feature census.** Live-ours and archive rows get the census above. Output: `features` populated; platform signature recorded verbatim in a notes column so features stay checkable.

**Phase 4 — Confidence assignment.** Apply the tiers against the collected evidence only. No row is promoted for narrative convenience.

**Phase 5 — Markdown ledger (canonical).** `portfolio/LEGACY_CLIENT_LEDGER.md` — the inventory table, per-project detail blocks, method appendix, and the Tier E negative log. This file is the source of truth; everything downstream renders from it.

**Phase 6 — HTML case-study page.** `portfolio/legacy-clients/index.html`, built from the ledger, grouped by proof strength: Verified builds → Archive-attested → Rebuilt since. Tier C/D/E rows appear in an appendix strip, never in the main grid. Deploy per the `static-site-deploy` skill (rsync → md5 verify → git commit), target `tenaci-tech.com/portfolio/legacy-clients/`.

**Phase 7 — Verify deploy.** Fetch the deployed URL, confirm 200 and that every Tier A/B row's link resolves. Report the deployed URL.

## Pilot — method proven on 3 projects (real results, 2026-12-08)

| Project | Domain | Live | In-window snapshots | Result |
|---|---|---|---|---|
| CarderoCafe | `carderocafe.com` | dead (NXDOMAIN) | 8+ in 2021–22 (2021-08-03, 2021-09-17, 2022-01-06…) | Tier B candidate. Snapshot shows `Cardero Cafe` + `Powered by Shopify` → Shopify storefront |
| AmberPacific | `amberpacificstudios.com` | 200 | 8+ in 2021–22 | Tier B/C candidate. Live site is a sectioned studio site (about/aerial/corporate/commercial) |
| PilatesInc | `pilatesinc.ca` (guess) | 200 | **zero in window** | Wrong-domain signal → ladder must run, name→TLD guessing alone is insufficient |

**What the pilot settled**
- Wayback CDX with a date window works and returns usable snapshot URLs — the archive path is viable for dead domains.
- Naive `<name>.ca` guessing produces false positives; the window query is what catches them (PilatesInc).
- No attribution credit appeared in `carderocafe.com`'s archived HTML. With the list-as-is policy, that row is Tier B, not A — exactly why the confidence field exists.
- Archive HTML is feature-readable without a browser; live JS sites are not.

## Decisions

- **D1 — Confidence is a first-class field, not a footnote.** Every row carries its tier and the evidence behind it. A ledger that says "we built all 23" is unusable in a pitch; one that says "6 verified, 9 archive-attested, 8 relationship-only" is defensible.
- **D2 — Markdown is canonical, HTML is generated.** One source, one render. Editing client claims in two files guarantees drift in exactly the field where drift is most expensive.
- **D3 — curl first, `browser_exec` only on empty shells.** Escalating every site to a browser costs minutes per row; the curl title check separates the two cases correctly. Proven on two sites in the pilot.
- **D4 — Archive window = folder mtime ±6 months**, capped at 2023. A snapshot from 2024 shows someone else's later build and would misattribute it. Where mtime is year-ambiguous, the window widens to all of 2021–22 and the row's date basis is marked approximate.
- **D5 — Non-client folders are classified, not dropped.** `support link` and `Design suggestions` are evidence of method; listing them under a "process artifacts" heading is honest and still useful.

## Risks / Unresolved

- **Year-truncated dates.** The screenshot clipped the years; the window for most rows is "somewhere in 2021–22". Mitigated by widening the CDX query and marking the date basis approximate per row.
- **Domain ownership drift.** A domain may have changed hands since 2022; a live site that looks unrelated is Tier C, not a loss. Where the business is defunct, a parked page is not evidence of anything.
- **Public naming of clients.** Publishing names and logos of 2021–22 clients on a public page assumes those relationships permit it. Recommend a name-only, no-logo treatment unless permission exists — a decision for the user before Phase 6.
- **Attribution gaps.** Expect Tier A to be rare: 2021-era static builds often carried no credit. The ledger's value comes from the B/C split, not from maximizing A.
- **Unrecoverable features.** Archive snapshots capture the rendered page, not the build process; deeper claims (custom CMS, integrations) stay out where no snapshot survives.

## Definition of Done

- Every one of the 23 folders has a row with `domain`, `site_state`, `primary_url` (or an explicit `—`), `features` (or `—`), `confidence`, and `era`.
- Every Tier E row lists the queries run to reach it.
- `portfolio/LEGACY_CLIENT_LEDGER.md` exists and self-checks: row count = 23 + user additions, no row with an empty confidence field.
- The HTML page is live at `tenaci-tech.com/portfolio/legacy-clients/`, returns 200, and every link in its main grid resolves.
- Tier A/B/C/D/E counts are reported to the user, with the deployed URL.

## Next Action

Phase 1 domain resolution for the remaining 20 projects (the 3 pilot rows are already resolved). Before that: confirm whether the HTML page may name clients publicly, or should use anonymized descriptors until permission is confirmed.
