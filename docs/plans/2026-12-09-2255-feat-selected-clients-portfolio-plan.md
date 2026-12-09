---
title: Selected Clients Portfolio Subpage - Plan
type: feat
date: 2026-12-09
artifact_contract: ce-unified-plan/v1
product_contract_source: ce-plan-bootstrap
execution: code
---

# Selected Clients Portfolio Subpage - Plan

**Target repo:** templates (`~/portfolio`)

## Goal Capsule

- **Objective:** A visitor at `tenaci-tech.com/selected-clients/` can scan Tenaci Tech's client work — 13 legacy builds plus 10 current live sites — filter it by capability (CRM, booking, e-commerce, CMS), and click through to proof: a live URL or a dated Wayback snapshot.
- **Means:** One self-contained static page in `selected-clients/`, deployed through the existing nginx-alias portfolio pattern (KTD1).
- **Authority:** This plan governs; the static-site-deploy skill governs deploy mechanics; `LEGACY_CLIENT_LEDGER.md` governs legacy client facts.
- **Stop conditions:** nginx `nginx -t` failure; any live byte-check mismatch; a current client whose live site cannot be screenshotted (record and continue with a placeholder tile, flag in report).
- **Execution profile:** Single session; content assembly, page build, screenshots, deploy.
- **Ships when:** Definition of Done checks pass on the live URL.

---

## Product Contract

### Summary

Build `/selected-clients/`, a Tenaci-branded static subpage that presents 23 client projects as a filterable card grid — screenshot, name, capability tags, short description, technology applied, and an outbound proof link per card — following the card anatomy of the user's reference mockup and the deploy pattern of the existing `legacy-clients` page.

### Problem Frame

tenaci-tech.com sells CRM, booking, e-commerce, and CMS work but shows no current-era proof: the only portfolio surface is `/portfolio/legacy-clients/`, a 2021–22 archive whose domains are mostly dead and whose branding (cream/olive/gold) belongs to that archive, not the main site. Prospective clients evaluating a CRM or booking engagement have nothing current to click. The user holds a list of 10 live client sites plus the 13 provable legacy builds, and wants them presented as one branded, capability-filtered collection at a clean path on the main domain.

### Requirements

**Page and brand**

- R1. The page is served at `https://tenaci-tech.com/selected-clients/` as a self-contained static page, with a 301 from the no-trailing-slash URL.
- R2. The page wears the main site's brand: Space Grotesk, ink `#191A23`, white background, lime accent `hsl(80 100% 70%)`, matching `tenaci-tech.com`'s UX feel — not the legacy archive's cream/olive/gold skin and not the reference mockup's palette.
- R3. A hero states what the collection is (selected client work across CRM, booking, e-commerce, and CMS) in the main site's plain, human-first voice.

**Card grid**

- R4. Each of the 23 projects renders as a card: screenshot thumbnail, project name or descriptor, capability tag(s), a short description, the technology applied, and a pill CTA linking out — following the reference anatomy (numbered thumb, title, category label, three short lines, CTA). Current-era cards render first, legacy-era cards after; the thumbnail numbers follow that order.
- R5. The 13 legacy projects keep the ledger's anonymization policy (descriptor, not client name) and link to their dated Wayback snapshots — except the ServiceNow consultancy card, which links its live site as the ledger's reference build; their screenshots come from the existing archive set, with fresh captures from the snapshots for the five projects the archive page shows as placeholder tiles.
- R6. The 10 current projects are named openly and link to their live URLs, with capability tags that describe Tenaci's actual role (per KD1).
- R7. A capability filter (All / CRM / Booking / ECOM / CMS) filters the grid client-side without reload, with per-chip counts.
- R8. The grid is responsive (multi-column down to single-column) and the full unfiltered grid is visible with JavaScript disabled; filtering is a progressive enhancement. Filter chips are real `<button>` elements with `aria-pressed` and visible `:focus-visible` styling per the legacy-clients pattern, and every thumbnail carries descriptive alt text.

**Data and deploy**

- R9. Each project is one card block in the page markup (KTD2), so adding a project is a single-block edit (the user will add more).
- R10. Every referenced screenshot exists locally in the page folder — no hotlinked or dev-server asset URLs.
- R11. The page is deployed via the nginx alias + 301 pattern, byte-verified live, and committed to the templates repo.
- R12. The deploy is additive-only: no existing nginx location block, site folder, or demo page is modified, and the named live demos — `/portfolio/j4v-founders-deck-x7k2/`, `/data-points/coach-dashboard/v2/`, `/portfolio/j4v-top-coach/` — serve identical bytes before and after the deploy (session-settled: user-directed — chosen over trusting the alias pattern's isolation: the user has demos on these pages now).
- R13. The main site's navigation gains a "Selected Clients" link to `/selected-clients/`, in both the desktop and mobile menus (session-settled: user-directed — chosen over leaving the page unlinked: the user asked for the menu entry explicitly).

### Key Decisions

- **KD1. Name current clients openly; legacy stays anonymized** (session-settled: user-approved — chosen over anonymizing all cards or dropping enterprise names: the current sites are public live URLs the user offered as their own client work). Capability tags describe Tenaci's role (e.g. "CRM build", "booking system") rather than implying whole-site ownership where the engagement was partial. Governs R5, R6.
- **KD2. The "Crm" list entry is deferred** (session-settled: user-directed — chosen over guessing a project: user will supply it later). Governs R9.
- **KD3. The page is linked from the main site's menu** (session-settled: user-directed — chosen over an unlinked page reachable only by URL: the user asked for a main-menu entry). Governs R13.

### Scope Boundaries

- SPA changes are limited to the navigation link (R13): no other sections, styling, routing, or content of the main site is touched.
- No individual case-study pages — cards link out to live sites or snapshots.
- No new project entries beyond the 23 listed; the deferred "Crm" entry arrives as a later single-entry data edit per R9.
- Considered and not built: hotlinking client-site images (rejected — R10 requires local assets); building the page as an SPA route (rejected — KTD1); copying the reference mockup's cream/green/gold palette (rejected — R2); Wayback fallback snapshots for the 10 current cards (rejected — a rotted live link is visible to visitors and fixable as a one-block edit later; not stored data and not expensive to add then).

#### Deferred to Follow-Up Work

- The "Crm" project entry, pending user details (KD2).

### Sources

- Reference layout: user-supplied mockup screenshot (numbered screenshot thumb → title → category label → 3 lines → pill CTA, 4-column grid).
- Awwwards references for selected-work presentation: [Paul Dunbar Selected Work](https://studiodunbar.xyz/) (Honorable Mention 2026), [Jesper Landberg](http://jesperlandberg.com) (SOTD portfolio).
- Legacy facts and shots: `LEGACY_CLIENT_LEDGER.md`, `legacy-clients/index.html`, `legacy-clients/shots/`.
- Brand tokens: SPA `src/index.css` in `tenacitechnology/tenaci-tech-site`.
- Deploy mechanics: the `static-site-deploy` skill (nginx alias + 301, rsync, byte verification).

---

## Planning Contract

### Key Technical Decisions

- KTD1. **Static page via the portfolio nginx-alias pattern, not an SPA route.** The page lives in `selected-clients/` in the templates repo and deploys to `/var/www/selected-clients/` with an alias block and exact-match 301, the same shape as `legacy-clients`. Chosen over a route in the React SPA: every portfolio surface ships this way, it deploys without touching the main site's build, and the clean path `/selected-clients/` is what the user named.
- KTD2. **Static card markup is the single data owner; JS only enhances.** Each project is one HTML card block in the page carrying its data as attributes (`data-capability`, link kind); the filter chips count and toggle cards from the DOM at load. Chosen over a runtime-rendered JS array (this plan's first draft, rejected in review): R8 requires the full grid with JavaScript disabled and R9 requires a one-edit addition, and a runtime array fails the first while a static-plus-array duplicate fails the second. Static markup satisfies both with no build step, and chip counts derive from the DOM so they cannot drift. Adding a project is adding one card block.
- KTD3. **Fresh local screenshots for current sites; copied shots for legacy.** The 10 live sites are captured headless at a consistent viewport into `selected-clients/shots/`; the 13 legacy shots are copied from `legacy-clients/shots/` so the page folder is self-contained per R10.
- KTD4. **Brand tokens lifted from the SPA, layout anatomy from the mockup.** CSS custom properties carry the SPA's Space Grotesk / `#191A23` / lime accent; card structure follows the reference mockup's anatomy. The mockup contributes layout only — its palette and fonts are not used (R2).
- KTD5. **Nav link is a real anchor, and the SPA ships as a rebuilt dist.** The SPA's nav maps one `navLinks` array through a `scrollTo` handler that only understands `#anchor` hrefs, so the "Selected Clients" entry is rendered as a plain `<a href="/selected-clients/">` in both the desktop and mobile menus rather than forcing a route through `scrollTo`. The change lands in `src/sections/Navigation.tsx` of `tenacitechnology/tenaci-tech-site`, the SPA is rebuilt (`tsc -b && vite build`), and `dist/` is rsynced to `/var/www/kimi-site/dist` — the main site's documented web root. Chosen over teaching `scrollTo` about paths: one link does not justify touching the shared handler.

### Assumptions

- Brompton Bikes, The Graze Company, Living Lotus, Jackson Hole Buffalo Meat, and Dermeleve are tagged ECOM from their live storefronts (cart/checkout observed in extraction); Be SMP carries Booking from its booking funnel; the legacy Pilates, Penthouse, and Yoga 360 builds carry Booking from their registration/enquiry funnels; exact per-card stacks and the tags for Healthgrid, Made in the 604, EssilorLuxottica, and EyeMed are verified against the live sites during U1 and corrected there if wrong.
- A headless capture of each live site is acceptable to those clients' sites (single GET per page, normal browser behavior).

### Sources & Research

- Ledger tier policy (A/B anonymized, names withheld publicly) — `LEGACY_CLIENT_LEDGER.md`.
- Sibling page structure and shot inventory — `legacy-clients/index.html`, `legacy-clients/shots/`.
- Brand tokens — `tenaci-tech-site` SPA `src/index.css` (`--foreground: 230 12% 11%`, `--accent: 80 100% 70%`, Space Grotesk).
- Awwwards search via awwwards-mcp for selected-work card grids (references in Product Contract Sources).

---

## Implementation Units

### U1. Project dataset and copy

- **Goal:** All 23 project entries compiled with final card copy, ready to be written as card blocks (KTD2).
- **Requirements:** R4, R5, R6, R9; KD1, KD2
- **Dependencies:** none
- **Files:** `selected-clients/index.html` (card markup)
- **Approach:**
  1. Compile the 10 current entries (roster fixed by the user's request):
     1. Healthgrid — https://myhealthgrid.com/
     2. Brompton Bikes Australia — https://bromptonbikes.com.au/
     3. The Graze Company Calgary — https://thegrazecompanycalgary.com/
     4. Living Lotus Chocolate — https://www.livinglotus.net/
     5. Be SMP Ink — https://be-smp.com/
     6. Made in the 604 — https://www.madeinthe604.ca/
     7. Jackson Hole Buffalo Meat — https://jhbuffalomeat.com/
     8. EssilorLuxottica (Direct-to-Consumer brands) — https://www.essilorluxottica.com/en/brands/direct-to-consumer/
     9. Dermeleve — https://dermeleve.com/
     10. EyeMed — https://www.eyemed.com/en-us/
  2. Compile the 13 legacy entries from `LEGACY_CLIENT_LEDGER.md` (descriptor, era, Wayback URL, features → 3 short lines, capability tags, stack).
  3. Verify each current entry's stack/tags against its live site where the extraction was thin (Brompton, Graze, EssilorLuxottica, EyeMed); correct tags where the observation disagrees with the Assumptions.
  4. Check each of the 13 Wayback snapshot URLs resolves (HTTP 200) before it goes on a card; a dead snapshot is flagged in the final report, not shipped silently.
- **Patterns to follow:** legacy card fields in `legacy-clients/index.html`; the ledger's tier/anonymization columns.
- **Test expectation: none — content assembly; correctness is proven by U2's render checks and U4's link checks.**
- **Verification:** The 23 entries are complete — 10 current named per the roster above, 13 legacy descriptors; every entry has name-or-descriptor, url, link kind (live vs archive), at least one capability tag from {CRM, Booking, ECOM, CMS}, stack, and shot path; order is current-era first, legacy after (R4); the deferred "Crm" entry is absent (KD2); all 13 Wayback URLs returned 200.

### U2. Page shell, brand, and card grid

- **Goal:** `selected-clients/index.html` renders the branded hero and all 23 cards as static markup.
- **Requirements:** R2, R3, R4, R8; KTD2, KTD4
- **Dependencies:** U1
- **Files:** `selected-clients/index.html`
- **Approach:**
  1. Port brand tokens (Space Grotesk, `#191A23`, lime accent) into CSS custom properties per KTD4.
  2. Hero: collection title + one-paragraph lede in the main site's voice (R3).
  3. Write the 23 cards as static HTML blocks (source of record per KTD2): numbered screenshot thumb, title/descriptor, capability tag label, three short lines (stack / feature / outcome-style, mirroring the mockup's bullet rhythm), pill CTA ("Visit site" for live, "View archived snapshot" for legacy); each card carries its capabilities in a `data-capability` attribute for the filter.
  4. Responsive grid: 4 columns desktop → 2 → 1; cards readable at every step (R8).
  5. No-JS path is free with static markup: the full grid renders with JavaScript disabled; JS only adds chip filtering on top (KTD2).
- **Patterns to follow:** card/grid CSS idioms in `legacy-clients/index.html`; main-site voice from tenaci-tech.com copy.
- **Test scenarios:**
  - Happy path: opening the page locally shows 23 cards, each with a thumbnail, title, at least one capability tag, three content lines, and exactly one CTA.
  - Link kinds: legacy cards link to `web.archive.org` snapshot URLs; current cards link to their live `https://` URLs; all CTAs open in a new tab.
  - No-JS: with JavaScript disabled, all 23 cards are visible and readable (R8).
  - Responsive: at 375px width the grid is single-column with no horizontal scroll; at 768px two columns.
- **Verification:** Local `python3 -m http.server` smoke: page title, 23 cards counted in DOM, zero 404s in the server log for the page's own assets.

### U3. Capability filter chips

- **Goal:** All / CRM / Booking / ECOM / CMS chips filter the grid client-side with counts.
- **Requirements:** R7, R8; KTD2
- **Dependencies:** U2
- **Files:** `selected-clients/index.html`
- **Approach:** The five chips are static markup (All / CRM / Booking / ECOM / CMS); at load, JS counts the cards per `data-capability` and writes each chip's count — a chip whose count is zero is hidden, so the CRM chip appears automatically when the deferred KD2 entry lands. Clicking a chip toggles card visibility by capability membership; chips are `<button>` elements with `aria-pressed`, keyboard-operable, with `:focus-visible` styling per the legacy-clients pattern (R8); active chip state is visually distinct in the lime accent; no reload, no URL routing.
- **Test scenarios:**
  - Happy path: clicking "ECOM" shows only cards tagged ECOM and the chip shows the matching count; clicking "All" restores 23 cards.
  - Multi-tag: a card tagged both CMS and Booking appears under both chips.
  - Counts: each chip's number equals the rendered card count for that filter; a zero-count chip is not rendered.
  - No-JS: chips are hidden without JS and the full grid remains visible (R8).
  - Keyboard: Tab reaches every chip; Enter/Space toggles the filter; focus is visibly indicated.
- **Verification:** In a driven browser, each chip's visible-card count equals its label count; "All" restores 23.

### U4. Screenshots

- **Goal:** Every card's thumbnail exists locally in `selected-clients/shots/`.
- **Requirements:** R5, R10; KTD3
- **Dependencies:** U1
- **Files:** `selected-clients/shots/`
- **Approach:**
  1. Capture the 10 live sites headless at one consistent desktop viewport (above-the-fold), saved as optimized jpg/webp under ~200KB each.
  2. Copy the 8 legacy shots the archive page already uses from `legacy-clients/shots/`; capture the 5 projects shown there as placeholder tiles (Pilates Inc, Amber Pacific Studios, Classic Packaging, The Modern Vancouver, Yoga 360) fresh from their dated Wayback snapshots into `selected-clients/shots/`; any snapshot that defeats capture keeps a branded placeholder tile and is flagged in the final report.
  3. Wire each card's `img src` to its local shot; any live site that defeats capture gets a branded placeholder tile and is flagged in the final report (Goal Capsule stop condition).
- **Test expectation: none — asset assembly; proven by existence and load checks below.**
- **Verification:** Every shot path referenced by a card exists on disk; a local serve shows zero image 404s; each image is a real screenshot (spot-check 3 in a browser), not an error page.

### U5. Deploy and live verification

- **Goal:** The page is live at `https://tenaci-tech.com/selected-clients/`, byte-verified, committed, and pushed.
- **Requirements:** R1, R11; KTD1
- **Dependencies:** U2, U3, U4
- **Files:** `selected-clients/` (whole folder); nginx config on the VPS (alias block + 301 companion, via the static-site-deploy skill's proven procedure)
- **Approach:**
  1. Probe key auth (`ssh -o BatchMode=yes root@<vps> "echo KEYOK"`); back up the nginx config before editing.
  2. Record the pre-deploy bytes of the three protected demos (`/portfolio/j4v-founders-deck-x7k2/`, `/data-points/coach-dashboard/v2/`, `/portfolio/j4v-top-coach/`) with `curl -s -o /dev/null -w "%{http_code} %{size_download}"` (R12).
  3. Insert the `location = /selected-clients { return 301 /selected-clients/; }` companion and the `location /selected-clients/ { alias /var/www/selected-clients/; ... }` block inside the 443 server block, before `location /`; the edit is insert-only — no existing block is touched (R12). `nginx -t` (gate on exit code), reload.
  4. rsync the folder to `/var/www/selected-clients/` — that root only, no `--delete` at any shared root; verify remote md5 matches local.
  5. Byte-verify the page and every shot over the live URL; re-run the three demo byte checks and require identical values (R12); drive the live URL in a real browser (filter chips work, thumbnails render, CTAs resolve) per the static-site-deploy skill.
  6. Commit only `selected-clients/` (never `git add -A` — concurrent sessions share the repo) and push to `tenacitechnology/templates`.
- **Execution note:** Follow the static-site-deploy skill exactly for the nginx edit and read-backs; its pitfalls (config backup, stderr verdict, per-destination rsync, byte-over-status verification) are the contract here.
- **Test scenarios:**
  - The no-slash URL returns 301 to the slash URL; the slash URL returns the page bytes (not the SPA shell — check title and byte size).
  - Protected demos (R12): the three named demo URLs return the same status and byte size after the reload as they did before it.
  - Every referenced shot URL returns 200 with matching byte size and an image content-type.
  - On the live URL, the ECOM chip filters to the same count as local; a legacy CTA reaches its Wayback snapshot; a current CTA reaches the live client site.
- **Verification:** All byte checks pass; live browser drive confirms render + filter; `git log` on templates shows the `selected-clients/` commit.

### U6. Main-menu link in the SPA

- **Goal:** tenaci-tech.com's desktop and mobile menus carry a "Selected Clients" link to the live page.
- **Requirements:** R13; KD3, KTD5
- **Dependencies:** U5 (the link must never point at a URL that serves the SPA shell — the alias goes live first)
- **Files:** `src/sections/Navigation.tsx` in `tenacitechnology/tenaci-tech-site` (local `~/tenacitech/app`)
- **Approach:**
  1. Before editing, run `git status` + `git log --oneline -5` on the SPA repo — the user runs concurrent agent sessions on these repos; committed sibling work is built and deployed as one state, uncommitted sibling work is a stop-and-report (never deploy past it).
  2. Add the "Selected Clients" entry and render it as a plain `<a href="/selected-clients/">` in both the desktop `navLinks` map and the mobile overlay menu (KTD5); leave the anchor-scroll entries and `scrollTo` handler untouched.
  3. Rebuild the SPA (`tsc -b && vite build`); confirm the build output contains the new link.
  4. rsync `dist/` to `/var/www/kimi-site/dist` on the VPS; verify remote md5 of `index.html` matches local.
  5. Commit the Navigation change to `tenacitechnology/tenaci-tech-site` (only that file staged) and push.
- **Patterns to follow:** existing nav link styling in `Navigation.tsx` (font-grotesk, `#191A23`, lime hover).
- **Test scenarios:**
  - Desktop menu shows "Selected Clients" alongside the four anchor links; clicking it loads `/selected-clients/` (the real page, not the SPA shell).
  - Mobile overlay menu shows the same link and it works at 375px width.
  - The four existing anchor links still smooth-scroll to their sections (regression check on the shared menu).
  - Main-site regression: home page renders identically apart from the new menu entry; the three protected demos still serve their R12 bytes.
- **Verification:** On the live site, the menu link resolves to the selected-clients page in a driven browser; `curl` byte checks on the three protected demos are unchanged.

---

## Verification Contract

| Gate | Command / method | Proves |
|---|---|---|
| Local smoke | `python3 -m http.server` in `~/portfolio`, open `/selected-clients/` | Page renders, 23 cards, no asset 404s (U2, U4) |
| Filter behavior | Driven browser on local then live URL | Chip counts equal visible cards; All restores 23 (U3) |
| No-JS fallback | Browser with JS disabled | Full grid visible (R8) |
| Live bytes | `curl -s -o /dev/null -w "%{http_code} %{size_download}"` per page + shot URL | Deployed bytes match local exactly (R11) |
| Demo isolation | Same curl byte check on the three protected demo URLs, before vs after reload | Existing demos unchanged (R12) |
| Redirect | `curl -sI https://tenaci-tech.com/selected-clients` | 301 to slash URL (R1) |
| Live drive | Real browser on the live URL | Render, filter, outbound CTAs on production (U5) |
| Menu link | Driven browser: desktop + mobile menu → "Selected Clients" | Link resolves to the real page; anchor links still scroll (R13, U6) |
| SPA deploy | Remote md5 of `/var/www/kimi-site/dist/index.html` vs local build | Main-site dist matches the verified build (U6) |
| Repo state | `git log --oneline -1` in `~/portfolio` and `~/tenacitech/app` | `selected-clients/` committed in templates; Navigation change committed in tenaci-tech-site |

## Definition of Done

- `https://tenaci-tech.com/selected-clients/` serves the branded page (301 from the no-slash URL); title and bytes are the new page, not the SPA shell.
- 23 cards render in current-era-first order — 10 named current cards linking to live sites, then 13 anonymized legacy cards linking to dated snapshots (the ServiceNow consultancy card links its live site) — each with screenshot, capability tag(s), short description, technology, and CTA.
- The All / CRM / Booking / ECOM / CMS filter works on the live URL with accurate counts; the full grid is visible without JS.
- Every thumbnail is a local file under `selected-clients/shots/`; no hotlinked or localhost asset references anywhere in the page.
- `selected-clients/` is committed and pushed to `tenacitechnology/templates` (only that folder staged).
- The three protected demos (`/portfolio/j4v-founders-deck-x7k2/`, `/data-points/coach-dashboard/v2/`, `/portfolio/j4v-top-coach/`) serve byte-identical responses after the deploy (R12).
- The main site's desktop and mobile menus link "Selected Clients" to the live page; the four anchor links still smooth-scroll (R13).
- Any site that could not be screenshotted is reported by name with its placeholder noted; no silent gaps.
- Abandoned-attempt artifacts (scratch capture scripts, failed screenshots, temp files) are removed or left in scratch, not committed.
