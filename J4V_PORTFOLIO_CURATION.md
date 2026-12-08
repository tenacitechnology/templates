# J4V × Tenaci Portfolio Curation
*Private working doc — curate before adding to J4V docs*

---

## 🌐 Live / Deployed Websites

| Project | Live URL | Status | Relevance to J4V |
|---------|----------|--------|------------------|
| **j4v-top-coach** | https://tenaci-tech.com/portfolio/j4v-top-coach/ | ✅ Live | **Core** — DJ Skyler biography, VA claims coaching brand |
| **j4v-founders-deck-x7k2** | https://tenaci-tech.com/portfolio/j4v-founders-deck-x7k2/ | ✅ Live | **Core** — Scale architecture pitch, fleet map, leak calculator |
| **j4v-architecture-v3-4b80** | https://tenaci-tech.com/portfolio/j4v-architecture-v3-4b80/ | ✅ Live | **Core** — Full narrative: market gap, 5-part engine, 3-tier offer |
| **Coach Dashboard (data-points)** | https://tenaci-tech.com/data-points/coach-dashboard/ | 🔄 Referenced | **Core** — Coach KPI dashboard, pipeline, kanban |
| **j4v-handshake-card** | (part of architecture v3) | ✅ In repo | **Core** — NFC/digital handshake card for coaches |

---

## 📁 Local Portfolio Projects (6 folders)

### 1. **j4v-top-coach/** — DJ Skyler Biography Site
**Live:** https://tenaci-tech.com/portfolio/j4v-top-coach/
**Features:**
- Chapter-based narrative scroll (6 chapters: Corpsman → 25 Years → CMC → Holy Grail → Record → Field Reports → Method)
- Fixed ruler header with sliding chapter marker (gold accent)
- Hero: full-bleed video/parallax background (`battle-buddy.png`) with scrim gradients
- GSAP ScrollTrigger animations (respects `prefers-reduced-motion`)
- CTA booking flow (4-step: Who → Where → When → Review)
- Testimonial cards: 6 fictionalized composite veterans (J4V-118 through J4V-140)
- Typography: Figtree + Instrument Serif (italic pivot) + IBM Plex Mono
- Palette: Ink `#0d1117`, Bone `#EDE8DF`, Gold `#C9A15C`
- **J4V Relevance:** ⭐⭐⭐ **Primary brand site** — shows coaching methodology, social proof, conversion funnel

---

### 2. **data-points-coach-dashboard/** — Coach Dashboard v1
**Referenced:** https://tenaci-tech.com/data-points/coach-dashboard/
**Features:**
- Sticky navy pill header (brand star + coach avatar + demo badge)
- Double-bezel stat cards (New Leads, Booked, In Progress, Closed Won)
- Kanban board: New → Contacted → Booked → In Progress → Won/Lost
- Pipeline table with sortable columns, stage pills, timestamps
- Semantic color tokens: Olive `#4c5c3c`, Green `#3e7a55`, Blue `#3d6486`, Brick `#a4443c`
- Avenir Next typography, 18px base
- Responsive grid (auto-fit minmax 210px)
- **J4V Relevance:** ⭐⭐⭐ **Ops tool** — coach-facing dashboard for pipeline management

---

### 3. **data-points-coach-dashboard/v2/** — Coach Dashboard v2 (Refined)
**Features:**
- Same token system, refined stat cards with trend indicators (↑/↓)
- Enhanced board with filters, search, column totals
- Coach avatar + ID in header
- Demo badge for stakeholder presentations
- **J4V Relevance:** ⭐⭐⭐ **Iteration** — production-ready dashboard UI

---

### 4. **data-points-one-pharmacy/** — One Pharmacy 90-Day Ramp Plan
**Features:**
- Scroll-snap slide presentation (full-screen sections)
- Leaflet.js interactive map (pharmacy location + delivery zones)
- Dual theme: light (paper `#f5f4f0`) / dark (ink `#131519`) toggle
- Giant uppercase typography (clamp 44–118px) with accent color `#0f9d63`
- Ramp cards: Weeks 1-2 Foundations → 3-4 Launch → 5-7 Optimize → 8-12 Scale
- Delivery logistics: motorbike courier, boat runs to Buenavista/south
- Payment: GCash/Maya QR codes at counter + delivery
- **J4V Relevance:** ⭐ **Transferable pattern** — scroll-snap presentation, map integration, phased rollout framework

---

### 5. **j4v-founders-deck-x7k2/** — Founders Deck (Scale Architecture Pitch)
**Live:** https://tenaci-tech.com/portfolio/j4v-founders-deck-x7k2/
**Features (2687 lines, 192KB):**
- Fleet coverage map: inline SVG (viewBox `-14 -15 960 540`) — Knoxville HQ → 49 state lines
- Counter animation: 16,835,100 → 15,151,590 (veterans served)
- 3-2-1 countdown → "Ready for J4V's new horizon?" + Yes gate
- 46 top-50 pins + 8-12 olive trajectory lines each
- 67 bench pins (lighter gold, glowing halos) + 2-3 gold draw-in lines
- Per-state click-to-zoom explore mode
- Leak calculator (missed calls → revenue loss)
- Missed-calls chart with modal drill-down
- HQ seal badge (full-bleed 64px Enterprise)
- Call volume charts 2021-2026 (PNG assets)
- Palette: Navy `#0D1A2B`, Olive `#4C5C3C`, Gold `#A97C2F`, Red `#a4443c`, Cream `#fbfbf7`
- **J4V Relevance:** ⭐⭐⭐ **Primary pitch deck** — visualizes scale, market gap, engine

---

### 6. **j4v-architecture-v3-4b80/** — Scale Architecture v3 (Full Narrative)
**Live:** https://tenaci-tech.com/portfolio/j4v-architecture-v3-4b80/
**Features (1669 lines):**
- Market gap: 99.03% veterans unserved (138/14,000+ coaches)
- 5-part engine: Intake → Alter-Ego Response → Booking → Coach Portal → Claim
- Projection calculator (interactive: coaches, conversion, revenue)
- 3-tier offer: **Deploy** ($665K) / **Engage** / **Overwatch**
- Timeline: Phase 0 (foundations) → Phase 1 (websites engine-dark) → Phase 2 (engine connection) → Phase 3 (HQ intake) → Phase 4 (billing) → Phase 5 (scale waves)
- `dj-skyler-compat.mp4` video embed + `dj-skyler-poster.jpg`
- `motion.mini.js` for scroll animations
- `j4v-handshake-card.html` — NFC/digital business card
- **J4V Relevance:** ⭐⭐⭐ **Master architecture doc** — complete system spec

---

### 7. **j4v-handshake-card.html** — NFC Coach Business Card
**Features:**
- Standalone card: coach photo, name, specialty, phone, email
- `tenaci-tech.com/portfolio/j4v-top-coach/` URL display
- "Pay" pill button (Stripe-ready placeholder)
- Olive/gold/navy token consistency
- Print-ready + NFC tap target
- **J4V Relevance:** ⭐⭐ **Physical/digital touchpoint** — coach credibility at events

---

---

## 📋 Planning Docs (Source of Truth)
`/Users/tenacitech/Documents/tenaci x j4v/Tenaci x j4v/Planning/`

| Doc | Purpose |
|-----|---------|
| `System Architecture — J4V x Tenaci.md` | Complete technical architecture (VPS, GHL, DNS, coach sites, dashboard) |
| `Execution Timeline — HQ Intake + Per-Coach Sub-Accounts.md` | 6-phase rollout (Phase 0-5) with 22-story user plan |
| `J4V x Tenaci — Lead Platform Plan.md` | Lead capture, routing, subdomain strategy (`coachname.just4veterans.com`) |
| `Coach Onboarding Flow.md` | 4-stage onboarding: intake → profile audit → tech provisioning → go-live |
| `Coach Notification & Dialpad Port Plan.md` | 5-phase number port from Dialpad to LC Phone |
| `Delivery Stages — Leadership View.md` | 50 coaches live by Mar 8, full network Year 1 |
| `User Story Plan — Problem to Solution.md` | 22 stories across A-F epics (Intake → Coach Portal → Billing → Scale) |

---

## 🎯 Curation Recommendations for J4V Portfolio

### **Tier 1 — Must Include (Core J4V Story)**
| Project | Why | Format |
|---------|-----|--------|
| j4v-top-coach | Brand face, conversion funnel, social proof | Live site link + screenshots |
| j4v-architecture-v3-4b80 | Complete system narrative, calculator, tiers | Live site link + PDF export |
| j4v-founders-deck-x7k2 | Visual scale proof (fleet map, leak calc) | Live site link + slide deck |
| Coach Dashboard (v2) | Ops tool coaches actually use | Screenshots + feature list |
| j4v-handshake-card | Physical credibility artifact | Photo + NFC demo video |

### **Tier 2 — Supporting Evidence**
| Project | Why | Format |
|---------|-----|--------|
| data-points-one-pharmacy | Proves scroll-snap presentation pattern, map integration, phased rollout | Case study: "Pharmacy → Veteran coaching transfer" |

### **Tier 3 — Reference Only (Don't Show)**
| Project | Reason |
|---------|--------|
| data-points-coach-dashboard v1 | Superseded by v2 |
| Planning docs | Internal — reference for you, not for clients |

---

## 🔗 Connected Infrastructure

| Component | Location | Status |
|-----------|----------|--------|
| **Tenaci VPS** | tenaci-tech.com (nginx, key-auth SSH) | ✅ Proven deploy pipeline |
| **GHL Sub-accounts** | Per-coach `app.just4veterans.com` | 🔄 In progress |
| **Wildcard DNS** | `coachname.just4veterans.com` | ⏳ Phase 1.1 (critical path) |
| **Coach Registry** | VPS SQLite + magic-link auth | 🔄 Phase 1.4 |
| **NFC Cards** | Physical + digital handshake | ✅ Designed (j4v-handshake-card) |
| **Deploy Pipeline** | `rsync -az + md5 verify + git commit` | ✅ Proven (static-site-deploy skill) |

---

## 📸 Assets for Portfolio Presentation

| Asset | Source | Use |
|-------|--------|-----|
| `dj-skyler-compat.mp4` | j4v-architecture-v3-4b80/ | Hero video, coach intro |
| `dj-skyler-poster.jpg` | j4v-architecture-v3-4b80/ | Video poster, social cards |
| `calls-2021.png` through `calls-2026.png` | j4v-founders-deck-x7k2/assets/ | Call volume growth charts |
| `hq-logo.png` | j4v-founders-deck-x7k2/assets/ | Brand mark |
| `battle-buddy.png` | j4v-top-coach/assets/ | Hero background |
| Fleet map SVG | j4v-founders-deck-x7k2/ | Scale visualization |

---

## ✅ Next Steps
1. **Review this list** — mark Tier 1/2 projects to include
2. **Capture screenshots** of live sites (mobile + desktop)
3. **Record 30s screen demos** of: coach dashboard, architecture calculator, fleet map
4. **Build portfolio page** at `tenaci-tech.com/portfolio/j4v-case-study/` using `static-site-deploy`
5. **Add to J4V docs** only after curation complete

---

*Generated from: portfolio folders + planning docs + live site audit*
*Date: 2026-12-08*