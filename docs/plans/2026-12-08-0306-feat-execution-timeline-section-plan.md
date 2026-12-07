---
artifact_contract: ce-unified-plan/v1
title: "Execution Timeline Section - Plan"
type: feat
date: 2026-12-08
product_contract_source: ce-plan-bootstrap
execution: code
---

# Execution Timeline Section - Plan

## Goal Capsule

- **Objective:** J4V leadership reading the founders deck sees the full execution sequence — every date, what happens, what TenaciTech delivers, and what leadership must do — and can trust the dates, because porting/A2P risk is pre-absorbed and a slipped gate visibly moves the timeline.
- **Means:** a new section 7, "Execution Timeline," in `j4v-founders-deck-x7k2/index.html` — a horizontal timeline rail adapted from the sibling deck's `tl-nav` pattern (KTD1), with an NDA terms panel, leadership asks, and a delay adjuster (KTD3).
- **Authority hierarchy:** this plan > existing deck conventions (tokens, motion discipline, brand rule) > implementer judgment on visual detail.
- **Stop conditions:** the brand sweep (`grep -ri "gohighlevel\|highlevel\|leadconnector\|\bghl\b"`) matches anything in shipped HTML; live bytes do not match local after deploy; the section requires vertical page scroll inside the rail on any viewport.
- **Execution profile:** single-file static HTML edit plus rsync deploy to the existing obscured URL; no backend, no new dependencies.
- **Who finishes:** the implementer lands U1–U5, verifies per the Verification Contract, and pushes.

---

## Product Contract

### Summary

Add a leadership-facing Execution Timeline as section 7 of the J4V founders deck: a horizontal rail running from Dec 9 (Day 0) through Mar 8 (all 50 coaches live), carrying the nine business milestones and six implementation phases, an NDA exclusivity panel, the leadership asks, and an interactive delay adjuster that shifts committed dates when a leadership-owned gate slips.

### Problem Frame

The deck persuades — gap, map, calculator, architecture, use cases — but never commits. Leadership leaves without dates they can hold TenaciTech to, and without seeing their own obligations (NDA, coach list, payment) as gating items. The real execution plan exists in `tenacitechnology/j4v-x-tenaci` (`Planning/Execution Timeline — HQ Intake + Per-Coach Sub-Accounts.md`), whose critical path is number porting (1–3 weeks per batch) and A2P vetting; dates promised without absorbing that risk would be dishonest. This section turns the next three months into a commitment device: buffered dates on a horizontal rail, leadership's asks beside them, and a live adjuster that shows the cost of slippage instead of hiding it.

### Key Decisions

- **KD1. Reuse the v3 `tl-nav` rail pattern, rotated horizontal** (session-settled: user-directed — chosen over GSAP pinned scroll-jack and generic scroll-snap card rails: matches the deck's vanilla stack, native touch/keyboard behavior, reduced-motion safe). Governs R2, R3.
- **KD2. Day 1 anchors to the NDA signing; Dec 9–10 are Day 0** (session-settled: user-directed — chosen over Day 1 = first meeting: the commitment clock starts at signature, not at conversation). Governs R4.
- **KD3. NDA terms are two-sided exclusivity** (session-settled: user-directed — TenaciTech transacts with no one outside J4V once the NDA is signed; J4V does not copy the system or take it to another provider). Governs R6.
- **KD4. Fleet framed as 50 coaches this year, remainder after proof of concept** (session-settled: user-directed — chosen over 138: owner requirement recorded in the repo timeline; the deck's earlier 138 references stay untouched). Governs R7.
- **KD5. Buffer policy: +1 week on phases that are TenaciTech's own work, +2 weeks on port/A2P-dependent phases** (session-settled: user-approved — chosen over a flat +2 everywhere: buffers sized to where the schedule risk actually lives). Governs R5.
- **KD6. A delay adjuster moves the timeline when leadership gates slip** (session-settled: user-directed — chosen over static dates only: non-compliance on the requirements moves the dates, live on screen). Governs R8.

### Requirements

**Structure and content**

- R1. A new section 7, "Execution Timeline," sits between Use cases and The offer to J4V in `j4v-founders-deck-x7k2/index.html`, using the deck's `sec-label` numbered-heading style.
- R4. Day numbering follows the confirmed mapping: Dec 9–10 = Day 0 (meeting, NDA sent); Day 1 = Dec 15 (NDA signed); Day 2 = Dec 16 (Top-50 invitations); Days 3–4 = Dec 17–18 (demos); Day 7 = Dec 21 (Onboarding Phase 0 + payment); Day 11 = Dec 25 (Christmas greetings); Day 18 = Jan 1 (New Horizon message); Day 21 = Jan 4 (Onboarding Phase 1).
- R5. The rail continues past Jan 4 through implementation Phases 0–5 at buffered committed dates: Phase 0 Foundations Dec 21–Jan 3; Phase 1 coach sites + NFC cards live Jan 4–17; Phase 2 engine connected + backfill Jan 18–Feb 7; Phase 3 HQ intake by Feb 7; Phase 4 billing + hardening by Feb 14; Phase 5 scale waves completing with all 50 coaches live by Mar 8.
- R7. A "What we need from you" strip lists the leadership asks beside the rail: sign the NDA by Dec 15, approve and invite the Top 50 by Dec 16, confirm Phase 0 payment by Dec 21, deliver port and DNS data by Dec 22; it also frames the fleet as 50 coaches this year with the remainder targeted after proof of concept.

**Interaction**

- R2. The timeline renders horizontally: a spine running across the section with large week numerals (W01 onward) and smaller vertical tick lines for days, following the reference index style (big tabular numerals, hairline dividers) rendered in the deck's own tokens. (KD1)
- R3. Each milestone carries title, date, Day N, activities, and TenaciTech output; activating a milestone expands its details horizontally with a spring reveal in the `tl-nav` idiom. (KD1)
- R8. A delay adjuster provides date inputs for the four leadership-owned gates (NDA signed, Top-50 approved, Phase 0 payment, port/DNS data delivered), defaults to plan dates, recomputes every downstream committed date when a gate moves later, and displays "timeline moved by N days." (KD6)

**Compliance and motion**

- R6. An NDA terms panel states the two-sided exclusivity (TenaciTech commits the project to J4V exclusively once signed; J4V does not copy or rebuild the system with another provider) plus standard mechanics — confidentiality scope, term length, return/destroy on request — visibly labeled as draft placeholders pending counsel's clauses. (KD3)
- R9. The section never names GoHighLevel, GHL, HighLevel, or LeadConnector; the product is "TenaciTech Engine." (Brand rule from the project handoff.)
- R10. Every animation honors `prefers-reduced-motion` with instant-state fallbacks, matching the deck's existing `REDUCED` handling.

### Success Criteria

- Leadership reads the full sequence in one horizontal pass; the section never requires vertical scrolling inside the rail.
- Every date shown is a buffered committed date; no unbuffered repo base date appears on the rail.
- Changing any gate input recomputes downstream dates without a page reload — shifting only the dates downstream of that gate per the KTD3 dependency mapping, and never earlier than plan — and updates the moved-by indicator; the unadjusted plan dates remain recoverable (reset).

### Scope Boundaries

**Deferred to Follow-Up Work**

- Replacing the draft NDA placeholder clauses with counsel's real terms.
- Updating the deck's earlier 138-coach references to 50, if the owner wants fleet framing consistent deck-wide.

**Considered and not built**

- GSAP pinned scroll-jacked horizontal scroll — rejected in KD1; adds a dependency and fights mobile.
- Backend persistence of adjusted timelines — the adjuster is session-local by design; the deck is a presentation, not a planning tool.
- Whole-page vertical scroll-snap (the v3 deck has it) — out of scope; this plan touches one section.

---

## Planning Contract

### Key Technical Decisions

- KTD1. **Adapt the sibling deck's `tl-nav` pattern into an in-section horizontal rail; import no library** (session-settled: user-directed — chosen over GSAP ScrollTrigger pinning: the deck ships vanilla JS + Motion One, and the pattern already exists in the family). The CSS technique ports from `j4v-architecture-v3-4b80/index.html` (the `.tl-nav` block, ~lines 510–543): spine as a `::before` rule, tick as item `::before`, label expand via `grid-template-columns: 0fr → 1fr` with the spring `cubic-bezier(0.34,1.56,0.64,1)` — with the axis swapped so the spine runs horizontally and details expand along the rail. Instantiates KD1 / governs R2, R3.
- KTD2. **The plan-date rail ships as static HTML; JS re-renders only when the delay adjuster changes a gate.** The static markup is authored from one MILESTONES data array (ISO date strings; Day N and week index derived from the Dec 15 anchor, never hardcoded per item), so the no-JS rendering the Definition of Done requires has an owner and matches the deck's static-HTML-with-JS-enhancement build. On gate change, one render function recomputes and re-renders the rail — the deck's calculator idiom (one `recalc` owns the model, renderers own the display). Governs R4, R5, R10.
- KTD3. **The delay adjuster is a pure function over gate dates:** each downstream committed date = max(plan date, gate date + its offset); native `Date`, no date library. Gate-to-downstream mapping follows the repo timeline's dependency table and the plan's own milestone sequence (NDA gates everything after Dec 15; Top-50 approval gates the Dec 17–18 demos and everything downstream of them; payment gates Phases 0–5; port/DNS data gates Phase 2 completion and Phase 5 — the port/DNS gate models the final batch's data delivery, the worst case across batches). Instantiates KD6 / governs R8.
- KTD4. **The rail is an `overflow-x: auto` region with scroll-snap on week groups; the page itself never scrolls sideways.** Keyboard focusable with arrow-key traversal, per the established scroll-snap timeline pattern. Governs R2, R10.

### High-Level Technical Design

```mermaid
flowchart LR
  A[MILESTONES data array<br/>ISO dates, titles, activities, outputs] --> B[renderRail]
  C[GATE inputs<br/>NDA · Top-50 · payment · port/DNS] --> D[computeDates<br/>pure: max of plan vs gate+offset]
  D --> B
  B --> E[Horizontal spine<br/>week numerals + day ticks]
  B --> F[Milestone items<br/>tl-item pattern]
  F -->|activate| G[Detail panel<br/>0fr to 1fr spring expand]
  D --> H[Moved-by indicator<br/>N days + reset]
```

Two timeline zones share one spine: the **commitment window** (Dec 9 – Jan 4, daily ticks, Day numbers) and the **implementation runway** (Jan 4 – Mar 8, weekly ticks, phase items). The zone boundary sits at Onboarding Phase 1 so the rail's density matches what leadership needs to scrutinize.

### Assumptions

- Repo week 0 anchors to Dec 21 (Onboarding Phase 0 + payment). If payment slips, the adjuster — not a re-plan — absorbs it.
- Port batches run per the repo's wave plan: 2 waves of ~20–25 coaches, port clock 1–3 weeks per batch, staggered so the last port completes inside the Phase 5 window. The Mar 8 all-50-live commitment holds under this plan's worst case; if the wave plan itself slips, the adjuster's port/DNS gate absorbs it.
- Draft NDA placeholder clauses are acceptable for the leadership meeting; counsel's terms replace them later (deferred, not blocking).

### Buffer Arithmetic

Repo base durations from `Planning/Execution Timeline — HQ Intake + Per-Coach Sub-Accounts.md`, buffered per KD5. Only the committed dates appear on the rail.

| Phase | Repo base window | Buffer | Committed dates on the rail |
|---|---|---|---|
| P0 Foundations (snapshot, HQ sub-account, port paperwork) | Dec 21–27 | +1 wk (own work, holiday window) | Dec 21 – Jan 3 |
| P1 Coach sites + NFC cards live | Dec 21 – Jan 3 | +1 wk (own work) | Jan 4–17 |
| P2 Engine connected, leads backfilled, activation tests | Dec 28 – Jan 24 | +2 wks (port/A2P-dependent) | Jan 18 – Feb 7 |
| P3 HQ intake (main number, ring group, routing) | Jan 4–24 | parallel with P2, completes by P2's end | by Feb 7 |
| P4 Billing, provisioning runbook, monitoring | Jan 11–31 | +1 wk (own work) | by Feb 14 |
| P5 Scale waves → all 50 live | ~Feb 15–22 | +2 wks (port-completion bound) | by Mar 8 |

### Sources

- `tenacitechnology/j4v-x-tenaci` → `Planning/Execution Timeline — HQ Intake + Per-Coach Sub-Accounts.md` — phase tasks, durations, dependency table, external dependencies (ports 1–3 wks/batch, A2P 3–7 days, GoDaddy wildcard DNS), 50-coach fleet supersession.
- `tenacitechnology/j4v-x-tenaci` → `Planning/Session Handoff — Founders Deck → Execution Timeline Presentation.md` — brand rule, deploy workflow (rsync + md5 + brand sweep), palette, leadership-audience rule (outcomes and dates over mechanisms).
- `j4v-architecture-v3-4b80/index.html` — the `.tl-nav` rail pattern and its scrollspy.
- `j4v-founders-deck-x7k2/index.html` — insert point (after Use cases, before `<!-- REVENUE -->`), design tokens, `REDUCED` motion handling, calculator input idiom.

---

## Implementation Units

### U1. Section scaffold and milestone data model

- **Goal:** the section exists in the right position with all timeline content modeled as data.
- **Requirements:** R1, R4, R5 (data only), R9
- **Dependencies:** none
- **Files:** `j4v-founders-deck-x7k2/index.html` (modify)
- **Approach:**
  1. Insert `<div class="sec-label"><span class="n">7</span><h2>Execution Timeline</h2></div>` plus a section container after the Use cases block and before `<!-- REVENUE -->`.
  2. Add a `MILESTONES` array: nine business milestones (Dec 9 meeting; Dec 10 NDA to Licari; Dec 15 NDA signed; Dec 16 Top-50 invitations; Dec 17–18 demos; Dec 21 Phase 0 + payment; Dec 25 greetings; Jan 1 New Horizon; Jan 4 Phase 1) and six phase items (P0–P5 with the buffered ranges from R5), each with ISO date(s), title, activities, TenaciTech output, and type (`milestone` | `phase`).
  3. Derive Day N from the Dec 15 = Day 1 anchor (Dec 9–10 clamp to Day 0); derive week index W01 = Dec 9–15 onward.
  4. Follow the deck's existing script organization: data near the other model constants, render functions below, per KTD2. The initial rail render is static HTML authored from the array — not JS-injected — so the no-JS rendering the Definition of Done requires works with scripts disabled.
- **Patterns to follow:** the deck's calculator constants + `recalc` ownership; `sec-label` markup at the other six sections.
- **Test scenarios:**
  - Happy path: the section renders between Use cases and The offer, numbered 7, with all 15 items present in the DOM in date order.
  - Day mapping: Dec 15 renders "Day 1", Dec 9 and Dec 10 render "Day 0", Jan 4 renders "Day 21".
  - Week derivation: Dec 9–15 items sit under W01; Dec 30–Jan 5 under W04; phase items carry their buffered date ranges exactly as R5 states.
  - Brand: the rendered section text contains no GoHighLevel/GHL/HighLevel/LeadConnector strings.
- **Verification:** served locally, the section appears in source order with correct Day/week labels and no console errors.

### U2. Horizontal rail and detail reveal

- **Goal:** the rail renders horizontally in the reference style and milestones expand their details with the spring reveal.
- **Requirements:** R2, R3, R10
- **Dependencies:** U1
- **Files:** `j4v-founders-deck-x7k2/index.html` (modify)
- **Approach:**
  1. Port the `.tl-nav` CSS from `j4v-architecture-v3-4b80/index.html` into deck-scoped classes with the axis swapped: horizontal spine (`::before` rule across the rail), vertical day ticks (item `::before`), week numerals large in the reference's numbered-index style using deck tokens (navy/olive/gold, tabular-nums).
  2. The rail is an `overflow-x: auto` region, `scroll-snap-type: x proximity`, week groups as snap points, `tabindex="0"` with an aria-label; the page body never scrolls horizontally (KTD4). Milestone items and day ticks keep a minimum 40×40px touch target on mobile — the v3 source hides its nav below 1400px, so tap sizing is specified here, not inherited.
  3. Click/Enter/Space on a milestone sets the active item (one at a time); its detail panel expands via `grid-template-columns: 0fr → 1fr` + opacity with the `cubic-bezier(0.34,1.56,0.64,1)` spring — the horizontal reveal.
  4. `prefers-reduced-motion`: details render expanded-state-instant (no transition), matching the deck's `REDUCED` pattern.
- **Patterns to follow:** `.tl-nav` CSS in the v3 deck; the tier-card expand/collapse Motion usage in the founders deck for the animated path.
- **Test scenarios:**
  - Happy path: clicking a milestone expands its detail panel horizontally showing title, date, Day N, activities, and TenaciTech output; clicking another collapses the first.
  - Scroll: on a 390px-wide viewport the rail scrolls horizontally with snap; `document.body` shows no horizontal overflow.
  - Keyboard: tabbing to the rail and pressing arrows/Enter moves and activates items.
  - Reduced motion: with `prefers-reduced-motion` emulated, activation shows details instantly with no transition.
  - Edge: the last milestone (Mar 8) is fully reachable by scroll and its detail panel does not clip at the rail's right edge.
- **Verification:** browser-driven check of the four interactions above on desktop and mobile widths, per the frontend-verify discipline.

### U3. NDA terms panel and leadership asks strip

- **Goal:** the section states the exclusivity terms and leadership's four obligations beside the rail.
- **Requirements:** R6, R7, R9
- **Dependencies:** U1
- **Files:** `j4v-founders-deck-x7k2/index.html` (modify)
- **Approach:**
  1. "What we need from you" strip: four asks with their dates (sign NDA by Dec 15; approve + invite Top 50 by Dec 16; confirm Phase 0 payment by Dec 21; deliver port and DNS data by Dec 22), styled as deck cards. Section stacking order is committed: asks strip → rail → adjuster controls → NDA panel, so the asks read before the dates they gate.
  2. NDA terms panel: the two exclusivity commitments as plain statements, then the standard mechanics (confidentiality scope, 2-year term, return/destroy on request) under a visible "draft — pending counsel" label.
  3. Fleet framing line: 50 coaches this year as proof of concept; remaining coaches targeted next year.
  4. Plain leadership language — outcomes and dates, no mechanism talk (handoff rule).
- **Test scenarios:**
  - Content: both exclusivity directions appear (TenaciTech → J4V-only once signed; J4V → no rebuild with another provider) and placeholders carry the draft label.
  - The four asks render with their Dec 15 / Dec 16 / Dec 21 / Dec 22 dates and stay visible without scrolling the rail.
  - Brand sweep of the new markup exits clean.
- **Verification:** read-back of the rendered section in the browser; grep of the file for banned terms exits 1.

### U4. Delay adjuster

- **Goal:** leadership gate dates are editable and every downstream committed date recomputes live.
- **Requirements:** R8, R5 (recompute), R10
- **Dependencies:** U1, U2
- **Files:** `j4v-founders-deck-x7k2/index.html` (modify)
- **Approach:**
  1. Four date inputs in the deck's `calc-input` idiom: NDA signed (default Dec 15), Top-50 approved (Dec 16), Phase 0 payment (Dec 21), port/DNS data delivered (Dec 22). A cleared or invalid input falls back to that gate's plan default date — the rail never renders NaN or blank dates.
  2. `computeDates(gates)`: each milestone/phase date = max(plan date, relevant gate + offset), per the repo dependency mapping in KTD3; NDA slip propagates to all later items.
  3. On change: re-render affected dates, show "Timeline moved by N days" (max slip across the chain), offer a reset to plan dates.
  4. Adjusted dates update in place on the rail; base plan dates remain visible as the struck/reference value when they differ.
  5. Reduced motion: dates swap instantly.
- **Test scenarios:**
  - Happy path: moving NDA to Dec 20 shifts Day 1 to Dec 20 and every downstream date by 5 days; the indicator reads "moved by 5 days."
  - Chain rule: moving only port/DNS data +7 days shifts Phase 2 completion and Phase 5 (all-50-live) but not the Dec business milestones.
  - Reset: restoring defaults returns every date and removes the indicator.
  - Edge: an earlier-than-plan gate date never moves any date earlier than plan (max rule).
  - Edge: a cleared date input falls back to its plan default; the rail never renders NaN or blank dates.
  - No-JS / reduced motion: the static plan dates remain fully readable.
- **Verification:** browser-driven input changes produce the expected shifted dates and indicator; reset restores the plan state.

### U5. Verify, brand-sweep, and deploy

- **Goal:** the updated deck is live at the existing URL with byte-level proof.
- **Requirements:** R9 (sweep), all (live verification)
- **Dependencies:** U1, U2, U3, U4
- **Files:** `j4v-founders-deck-x7k2/index.html` (modify)
- **Approach:**
  1. Local verify: `python3 -m http.server` on a fresh port; drive the section in a real browser (rail scroll, reveal, adjuster, reduced-motion emulation).
  2. Brand sweep: `grep -ri "gohighlevel\|highlevel\|leadconnector\|\bghl\b" j4v-founders-deck-x7k2 --include="*.html"` must exit 1 (HTML only — PNGs false-positive).
  3. Deploy per the handoff workflow: `rsync -az -e "ssh -o BatchMode=yes"` the site folder to `root@tenaci-tech.com:/var/www/portfolio/j4v-founders-deck-x7k2/`; compare `md5 -q` local against `curl -s <live URL> | md5 -q`.
  4. Drive the live URL in a browser (interactions still work in production), then `git add/commit/push origin main` in `~/portfolio`.
- **Execution note:** deploy is the established workflow from the project handoff — follow it verbatim, including the md5 read-back; HTTP 200 alone proves nothing on this SPA-fallback server.
- **Test scenarios:**
  - Live bytes: local and live md5 match.
  - Live behavior: rail, reveal, and adjuster all function on the production URL.
  - Noindex preserved: the deployed file still carries the `noindex, nofollow, noarchive` meta (it is already in the source — verify it survives the edit).
- **Verification:** the three checks above pass and the commit is pushed.

---

## Verification Contract

| Gate | Command / method | Proves |
|---|---|---|
| Local render | `python3 -m http.server <fresh port>` in `j4v-founders-deck-x7k2/`, drive in browser | U1–U4 interactions per unit test scenarios |
| Brand rule | `grep -ri "gohighlevel\|highlevel\|leadconnector\|\bghl\b" j4v-founders-deck-x7k2 --include="*.html"` exits 1 | R9 |
| Reduced motion | Browser emulation of `prefers-reduced-motion` | R10 |
| Mobile overflow | 390px viewport; rail scrolls, `document.body` does not | KTD4, R2 |
| Live parity | `md5 -q j4v-founders-deck-x7k2/index.html` == `curl -s https://tenaci-tech.com/portfolio/j4v-founders-deck-x7k2/ \| md5 -q` | Deploy integrity |
| Live behavior | Drive the production URL | U5 |

## Definition of Done

- All five units verified against their test scenarios, locally and live.
- Every date on the rail is a buffered committed date matching R5; Day numbers match R4.
- Brand sweep exits 1 on shipped HTML; the section reads in plain leadership language.
- The delay adjuster shifts and resets dates correctly; unadjusted plan dates are always recoverable.
- Reduced-motion and no-JS renderings remain fully readable.
- No GSAP or pinned-scroll dependency introduced — the section ships on the deck's existing vanilla + Motion One stack (KD1).
- Live md5 matches local; changes committed and pushed to `tenacitechnology/templates` main.
