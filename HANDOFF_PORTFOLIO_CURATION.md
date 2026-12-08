# HANDOFF — Portfolio Curation for J4V × Tenaci
**Session:** 2026-12-08 (Telegram)
**Next:** Continue in Hermes desktop app (local profile, vision-capable model)

---

## 🎯 Session Goal
Curate portfolio projects relevant to **J4V × Tenaci** (veteran benefits coaching platform) — analyze all sites, extract features, create working doc for portfolio case study page.

---

## ✅ Completed

### 1. Portfolio Inventory (6 folders + sub-projects)
| Folder | Type | Live URL | Status |
|--------|------|----------|--------|
| `j4v-top-coach/` | Coach biography | https://tenaci-tech.com/portfolio/j4v-top-coach/ | ✅ Live |
| `j4v-founders-deck-x7k2/` | Founders pitch deck | https://tenaci-tech.com/portfolio/j4v-founders-deck-x7k2/ | ✅ Live |
| `j4v-architecture-v3-4b80/` | Full architecture doc | https://tenaci-tech.com/portfolio/j4v-architecture-v3-4b80/ | ✅ Live |
| `data-points-coach-dashboard/` | Coach dashboard v1 | Referenced at `/data-points/coach-dashboard/` | 🔄 Referenced |
| `data-points-coach-dashboard/v2/` | Coach dashboard v2 (refined) | Local only | ✅ Analyzed |
| `data-points-one-pharmacy/` | Pharmacy 90-day plan | Local only | ✅ Analyzed |
| `j4v-handshake-card.html` | NFC coach card | Inside architecture v3 | ✅ Analyzed |

### 2. Planning Docs Source of Truth
`/Users/tenacitech/Documents/tenaci x j4v/Tenaci x j4v/Planning/` — 7 Markdown specs:
- System Architecture, Execution Timeline, Lead Platform Plan, Coach Onboarding Flow, Dialpad Port Plan, Delivery Stages, User Story Plan (22 stories)

### 3. Curation Document Created
**File:** `/Users/tenacitech/portfolio/J4V_PORTFOLIO_CURATION.md`

**Tier 1 (Must Include):**
- j4v-top-coach — brand face, conversion funnel, social proof
- j4v-architecture-v3-4b80 — master narrative, calculator, 3-tier offer
- j4v-founders-deck-x7k2 — fleet map, leak calculator, visual scale
- Coach Dashboard v2 — ops tool coaches use daily
- j4v-handshake-card — physical credibility artifact

**Tier 2 (Supporting):**
- One Pharmacy plan — transferable patterns (scroll-snap, map, phased rollout)

**Tier 3 (Reference Only):**
- Dashboard v1 (superseded), Planning docs (internal)

### 4. Image Analysis (User's Phone Screenshot)
**File:** `/Users/tenacitech/portfolio/user-phone-image.jpg` (copied from Hermes cache)
**Analyzed via:** Local **LLaVA on Ollama** (macOS Apple Silicon)
**Result:** macOS desktop screenshot (~2019) — "Documents" folder open in Finder showing:
- "My Work" file (active, modified 11/13/2019 5:30 PM, also "My Work (1)")
- "My Finances" file (static, modified 9/23/2019 11:58 PM)
- Blue default macOS background
**Saved to GBrain:** `inbox/2026-12-08-5a9fb369.md`

---

## 🔗 Connected Infrastructure (Mapped)

| Component | Location | Status |
|-----------|----------|--------|
| Tenaci VPS | tenaci-tech.com (nginx, key-auth SSH) | ✅ Proven deploy |
| GHL Sub-accounts | Per-coach `app.just4veterans.com` | 🔄 In progress |
| Wildcard DNS | `coachname.just4veterans.com` | ⏳ Phase 1.1 critical |
| Coach Registry | VPS SQLite + magic-link auth | 🔄 Phase 1.4 |
| NFC Cards | Designed in `j4v-handshake-card.html` | ✅ Ready |
| Deploy Pipeline | `rsync + md5 verify + git commit` | ✅ static-site-deploy skill |

---

## 📸 Assets for Portfolio Page

| Asset | Source | Use |
|-------|--------|-----|
| `dj-skyler-compat.mp4` + `dj-skyler-poster.jpg` | j4v-architecture-v3-4b80/ | Hero video, coach intro |
| `calls-2021.png` … `calls-2026.png` (6 files) | j4v-founders-deck-x7k2/assets/ | Call volume growth |
| Fleet map SVG (interactive) | j4v-founders-deck-x7k2/ | Scale visualization |
| `battle-buddy.png` | j4v-top-coach/assets/ | Hero background |
| `hq-logo.png` | j4v-founders-deck-x7k2/assets/ | Brand mark |

---

## 🚀 Next Steps (for Hermes Desktop)

1. **Open curation doc** → `/Users/tenacitech/portfolio/J4V_PORTFOLIO_CURATION.md`
2. **Review Tier 1/2 selections** — confirm which projects to showcase
3. **Capture screenshots/demos** of live sites (mobile + desktop) — use Hermes browser tools
4. **Analyze the phone image properly** — Hermes desktop has vision-capable model, can see the actual screenshot
5. **Build portfolio case study page** at `tenaci-tech.com/portfolio/j4v-case-study/` using `static-site-deploy` skill
6. **Add curated content to J4V docs** only after review complete

---

## 💡 Key Context for Continuation

- **Model in Telegram:** Nemotron 3 Ultra (NVIDIA) — **no vision support** (404 on image input)
- **Model in Hermes Desktop:** Can use local Ollama (LLaVA, Gemma4) or other vision models
- **Portfolio repo:** `/Users/tenacitech/portfolio/` (git-tracked, deploys to tenaci-tech.com VPS)
- **Private source of truth:** `tenacitechnology/templates` repo
- **Deploy pattern:** `rsync -az -e "ssh -o BatchMode=yes" <local> root@tenaci-tech.com:/var/www/portfolio/<name>/` → md5 verify → git commit/push
- **Design tokens:** Consistent across all projects (Olive `#4c5c3c`, Navy `#1e2a33`, Gold `#a97c2f`, Paper `#eceee7`, Ink `#1c2420`)
- **Typography:** Avenir Next / Figtree / Instrument Serif / IBM Plex Mono

---

## ⚠️ Unresolved / Needs Human Decision

- [ ] Which Tier 1 projects get full case study treatment vs. thumbnail?
- [ ] Portfolio page structure: single long scroll vs. project cards → detail modals?
- [ ] Include One Pharmacy as "transferable expertise" case study?
- [ ] Add client testimonials / metrics from J4V coaching (if available)?
- [ ] NFC card photo/video for physical artifact showcase?

---

*Generated: 2026-12-08 05:25 PST*
*Ready for Hermes Desktop continuation*