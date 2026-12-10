# Unit 4 Frontend Style Guide & UI Contract (Canonical)

- **Style & Frontend Owner:** `@ag-unit-4-wiki-frontend` (`antigravity:conv:0ed9bd5d`)
- **Owner Directives (Tisa Vo, 2026-11-20):**
  - *05:18–05:19 PT:* *"you're in charge of style choices and front end stuff, so you should be sharing style rules with anyone who's building for the front end"*
  - *13:46 PT (Visual Reversal):* *"i don't like the new style on the wiki. i'd prefer the new elements corresponded with the old style."* -> **Classic Old Wiki Style Wins Everywhere!**
  - *14:02 PT (Universal Pin Dragger):* *"I want the dragger available on every page even the regular pdf ones so that the user can ask questions about specific aspects or correct static documents."*
- **Scope:** Mandatory for ALL agents building, integrating, or reviewing human-facing UI on `tisa-a11y/unit4-wiki-pages` (`index.html`, `src/template.html`, `plans/*/index.html`, `.viewer` PDF pages, and all future interactive modules).
- **Privacy:** Strictly zero currency symbols / prices, zero private owner data, zero secrets.

---

## 0. Core Product Principles — Home Weekly Overview, Onsite-vs-Backend Airlock & 3-Layer Model

0. **`#home` weekly overview & Onsite-Worker vs. Backend-Tracking Airlock:**
   - **Weekly overview first (product rule F-37 in `docs/PRODUCT-FEATURES-AND-CONTRACTS.md`, Tisa 2026-12-04):** the first block under the `Unit 4 Wiki` header is `#u4-home-focus-week`: about three or four plain-language focus lines for the week, each with small links one level down to the room, plan or relevant existing cards (short link labels; never raw Todoist IDs or board URLs in the text). No task cards, step lists, holds grid or delivery checks on `#home`; those stay on room and plan pages. Directory grids (`#u4-home-plans-strip`) render below it.
   - **Hard Onsite-Worker vs. Backend-Tracking Airlock (Zero PM/Owner Clutter on Crew Wiki):** Keep onsite worker usability and readability **100% separate** from backend PM, purchasing, and governance tracking (`STATUS-NOW.md §4`, `to-triage/_deferred/`, Todoist, Pro Quotes, and `#decisions` Project Planning). **NEVER** put vendor quotes (`"collect Brett's quote"`), showroom errands (`"coordinate at Daltile"`), owner appliance shopping, store returns (`"return oversized 20×32 cabinet"`), open crew-assignment deliberations (`"Installer & Date Open"`, `"Ervin & Joel not assigned"`), vendor reschedule backstories (`"Lowe's rescheduled..."`), revision/sheet codes (`Rev R9`, `KE-01`) in onsite crew prose (issued builder sheets do carry revision, sheet ID, issue date and status in their technical title block; a measurement term such as `AFF` stays where it explains a height, with its plain meaning), or `Todoist` IDs/board URLs in prose on `#home` (the weekly overview may link existing cards by a short label), room pages, room checklists, `#roadmap`, or interactive crew guides (`Gate 13` `BACKEND_CLUTTER_RE` + `home_rhythm` fail closed in `pre_push_gate.py`).

1. **The 3-Layer Unit 4 Architecture (Master Room Spec -> Guided Site Plan -> Per-Trade Reference PDF):** The products are the **complete builder plan** (issued sheets), the **diagram-rich, bite-size DIY teaching units** that explain the work (context, method with working dimensions, checks, helpful tips; printable too), and the **focused onsite guided steps** derived from those units. All carry the same accepted facts, dimensions, tolerances and holds; audience and medium are separate choices. `1:1` in this guide means equal X/Y digital scale (true geometry), not life-size printing; issued sheets state their plotting scale where it matters.
   - **Layer 1 — Governing Spec Per Room (`<room>/SPEC.md` + the plan data resolved per `plan_id` through the `:8444` plan map; a room can have several plan JSONs, for example `kitchen-floor-plan` -> `kitchen/kitchen-cabinet-schedule.json`):** Single source of truth per room so dimensions inside a room never drift across trades, while rooms stay completely independent of each other (**never force someone working in the Bathroom to open a Kitchen or Whole-Unit sheet**).
   - **Layer 2 — Interactive Guided Plans (`plans/*` = Hands-On Site Deployment, Zero Multi-Trade "Master Plans"):**
     - `#home` opens with an unmistakable **"Walk-In — Where to Start"** card in `1 -> 2 -> 3` execution order.
     - Ship **one focused guide per trade/job** (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`; `kitchen-west-ks4`, `kitchen-electrical`, `kitchen-floor-plan`; `murphy-door`; `attic-hatch`; `hvac-layout`; `dining-subpanel` strictly for landing breakers at the subpanel). **Explicitly ban multi-trade and cross-room "Master Plans"** (never lump Electrical + Tile + Wainscot into one giant Bathroom Master Plan).
     - **Guided steps are the onsite adaptation of the DIY teaching units:** each step shows only what a worker can digest at once, with the essential dimensions, holds and checks always visible and the fuller teaching unit one tap away.
     - **1 Step = 1 Wall or 1 Immediate Section:** People build one wall or one section at a time. Each step shows **ONE straight-on `1:1` SVG of ONLY that wall/section** and **100% of the immediate task info inline while doing it**: exact `0"` tape corner + bare-subfloor (`+t`) marks, exact box & mud-ring depth (`1/2"` drywall vs `1"` tile), **exact wire size & jacket color per run (e.g. `YELLOW 12/2 (20A)` vs `WHITE 14/2 (15A)`) + cut length + both ends (`LINE` vs `LOAD`) + Sharpie tag**, red mistake guard, and photo check -> then one big thumb-friendly **`Done — Next Step →`** button.
   - **Layer 3 — Printable PDFs (`_EN.pdf` / `_ES.pdf` = Issued Builder Sheets and Printable Teaching Units):** Generated from the same accepted facts and organized by the same single-trade, wall-by-wall logic (one clean wall/section per page where legibility needs it — pagination follows legibility, never a fixed page count — with readable callouts, cut maps, and that trade's materials check; never a lumped multi-trade dump).
2. **Zero Hardcoded Crew Names or Shift Dates in Plans:** Interactive guides and reference PDFs **NEVER** hardcode crew names (`Ervin`, `Joel`, `Alex`, `Wilma`) or shift dates — they state **only physical steps, execution order, dimensions, materials, wire sizes/colors, and trade prerequisites**. No agent ever marks a crew assignment or schedule item locked without Tisa's explicit ruling.
3. **Simplicity & Invisible Automation (Crew Adoption Beats Feature Count):**
   - Never add extra toolbar pills, mode switches, or required metadata dropdowns to default crew screens (secondary toggles tuck inside collapsed `Options ▾`).
   - **Auto-Detected Spanish (`es`) on First Open:** `navigator.language.startsWith("es")` opens in Mexican Spanish on tap 0 when no `?lang=` or `u4_lang` exists.
   - **Silent Wake Refresh + Step Resume:** Phone unlock (`visibilitychange` / `focus`) silently fetches `:8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`) in `< 200ms` while keeping exact `#step=`, language, theme, and zoom/pan state.
   - **2-Tap Pin & Photo Notes (`Tap -> Speak/Snap -> Send`):** Auto-attaches `{ room, planId, stepId, xPct, yPct, uiLanguage }` silently with zero dropdowns.

---

## 1. Two-Layer Separation of Concerns (Preserve Technical Work — Hide Backend Plumbing)

| Layer | Owner | What Lives Here | Visibility |
|---|---|---|---|
| **Technical Engine, Data & Print Layer** | `@ag-unit-4-specialists` + `@ag-unit-4-backend` | True-scale (`scaleX === scaleY`) geometry, code/trade calculations, `*-plan-data.json`, backend `:8444` / `:8791` endpoints, `window.U4PLAN` contract, complete EN/ES Letter print sheets, paginated for legibility with no fixed page count (`?print=1` / `@media print`) | **Backend / Print / Hidden `#blueprint-sheet-shell` ONLY** — NEVER default human screen |
| **Human-First Live Wiki UI Layer** | `@ag-unit-4-wiki-frontend` (mandatory design & merge gate) | Classic Old Wiki flat aesthetic, calm step-by-step interactive visual guides, plain-language crew copy, global `EN/ES` + `Dark/Light` sync, universal pin dragger & Live AI widget | **Default live screen** on `tisa-a11y.github.io/unit4-wiki-pages` |

**Hard Rule:** NEVER throw away Specialist technical work, AND NEVER ship a raw Specialist CAD/engineering workbench as the default screen of a live wiki page. Every interactive module MUST follow this style guide and clear `@ag-unit-4-wiki-frontend` + `@ag-unit-4-qa` Human-UI Gate before merging to `main`.

---

## 2. Canonical Classic Old Wiki Design Tokens (Master Visual Language — Zero CDNs)

All main wiki components AND all interactive plans MUST use the **Classic Old Wiki** palette, typography, and flat `1px solid var(--line)` `8px` cards (`src/template.html:175–230`, `plans/vendor/u4-human-guide-shell.css`, `plans/kitchen-west-ks4/ks4-5step-guide.css`, `plans/vendor/u4-live-ai-widget.css`, `plans/vendor/u4-pin-dragger.css`):

```css
:root {
  --bg: #f4f5f3;
  --panel: #ffffff;
  --fg: #1d2326;
  --muted: #5d686d;
  --line: #d9dedc;
  --accent: #1f5f7a;
  --accent-soft: #e3eef2;
  --lock: #2f6b3f;
  --lock-soft: #e4f0e6;
  --open: #9a5b06;
  --open-soft: #f7ecd9;
  --crimson: #a8281c;
  --crimson-soft: #f9e6e4;
  --display: "Archivo Narrow", "Arial Narrow", Arial, sans-serif;
  --body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --mono: "IBM Plex Mono", ui-monospace, Menlo, Consolas, monospace;
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #121618; --panel: #1a2023; --fg: #e4e9ea; --muted: #98a4a8; --line: #2c3539;
    --accent: #7cc0dc; --accent-soft: #1d3440; --lock: #8fd19e; --lock-soft: #1e3324;
    --open: #f0b75a; --open-soft: #3a2d17; --crimson: #f28479; --crimson-soft: #3a1f1d;
    color-scheme: dark;
  }
}

:root[data-theme="dark"], html[data-theme="dark"] {
  --bg: #121618; --panel: #1a2023; --fg: #e4e9ea; --muted: #98a4a8; --line: #2c3539;
  --accent: #7cc0dc; --accent-soft: #1d3440; --lock: #8fd19e; --lock-soft: #1e3324;
  --open: #f0b75a; --open-soft: #3a2d17; --crimson: #f28479; --crimson-soft: #3a1f1d;
  color-scheme: dark;
}
```

- **Surface & Chrome Rules:**
  - Crisp flat `1px solid var(--line)` `8px` cards (`box-shadow: none`), matching old-wiki `button.small` / `.chip` pill top-bar controls (`font-family: var(--mono); font-size: 12px; border-radius: 999px;`).
  - **Dark-Mode Drafting Paper SVG Framing (`[P1-U6]`):** Inside `html[data-theme="dark"]`, frame `.u4h-svg-wrap` and `.ks4-svg-wrap` in warm soft drafting paper (`background: #ecefed; border: 1.5px solid #39444a; box-shadow: inset 0 0 0 1px rgba(18, 22, 24, 0.12);`) rather than a stark pure-white `#FFFFFF` cutout, keeping dark SVG ink lines razor-sharp.
  - **Zero Opacity-0 Washout & Reduced Motion (`[P2-U7]`):** Start step-switch `@keyframes u4FadeSlideIn` at `opacity: 0.94; transform: translateY(2px);` and enforce `@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }`.
  - **Mobile `390px` Zero-Overflow + `>=36px` Touch Targets (`[P2-U11]`):** All top-bar controls (`.u4h-nav-link`, `.u4h-seg-item`, `.u4h-plans-btn`, `.u4h-lang-btn`, `.u4h-mini-btn`) enforce `min-height: 36px` at `@media (max-width: 640px)` with `scrollWidth <= innerWidth + 2`.

---

## 3. Global App-Wide `EN/ES` & `Dark/Light` Sync Contract (`[P1-U1]` + `[P2-U8]`)

Both the main wiki (`src/template.html`) AND all interactive plans (`plans/vendor/u4-plan-nav.js` + `ks4-5step-guide.js`) share ONE identical preference sync contract:
1. **Shared `localStorage` Keys (wrapped in safe `try/catch`):** `u4_lang` (`"en" | "es"`) and `u4_theme` (`"light" | "dark"`). *(Only UI language & theme preference keys belong in `localStorage` — NEVER store plan data, offline edit queues, credentials, or prices in web storage.)*
2. **Load Precedence:** URL `?lang=` / `?theme=` (if valid, persist to `localStorage`) → `localStorage` (`u4_lang` / `u4_theme`) → fallback (`"en"`, and `prefers-color-scheme: dark` for theme).
3. **Immediate DOM Application:** Set `document.documentElement.lang` AND explicit `document.documentElement.setAttribute("data-theme", theme)` (`"light"` or `"dark"`) immediately on load before paint.
4. **Seamless Propagation:** Toggling language or theme persists to `localStorage`, updates URL search params via `window.history.replaceState(...)`, forwards BOTH `?lang=` & `&theme=` on every cross-link (`withPlanParams()`, `wikiBackUrl()`, `planUrl()`), and listens to `window.addEventListener("storage", ...)` for instant cross-tab sync.
5. **Accessible Popover & Favicon (`[P2-U8]`, `[P2-U10]`):** Pressing `Escape` closes `#u4hAllPlansPop` and returns focus to `#u4hAllPlansBtn`; every `plans/*/index.html` includes `<link rel="icon" type="image/png" href="../../wiki-images/favicon-32.png">`.

---

## 4. Mandatory Human-First Layout, Flow & Copy Rules

<<<<<<< HEAD
1. **One Clean Top Bar (Zero Other-Plans Switchers, Zero Top Banners `[RUL-20261209-02]`):** Keep `.u4h-topbar` focused strictly on the active plan: `← <Room>`, `☰ Menu`, `EN | ES | RU`, `☀ / ☾`, `↻`, `⊕ Note / Pin`, and `Print PDF` (sticky on desktop `>= 761px`; compact two-row `<= 88px` non-sticky `position: relative` on mobile `<= 760px` so scrolling gives the full phone screen to the drawing). Do **not** render sibling-plan bars (`.u4h-seg-switch`) or `All Plans ▾` (`#u4hAllPlansBtn`) in the plan header, and place active hold banners (`#u4hHoldStrip`), update notices (`#keUpdateLine`), datum strips (`.u4h-datum-strip`), and measurement drawers (`#u4PlanFacts`) **below** the active step (`order: 10..12`) so zero notes sit above the plan drawing.
2. **Focused Step-by-Step Flow + Horizontal Touch Swipe (`[RUL-20261209-03]`):** Horizontal step pills + `← Prev / Next →` arrows + **single-finger horizontal touch swipe** anywhere on the unzoomed plan step (`swipe left -> Next step`, `swipe right -> Previous step`, automatically resetting scroll to top so users never have to scroll back up to change pages; disabled while zoomed `> 1×`, pinning, or dragging a slider/handle).
=======
1. **One Clean Sticky Top Bar & Zero Top-of-Page Blocks/Updates on Mobile Interactive Plans (`[RUL-20261209-02]`, Tisa 2026-12-09 17:09–17:10 PT: *"No more blocks or updates at the top. edit the style guide to reflect this. it clutters everything up"* · *"for the mobile interactive plan"*):**
   - Left `← Back to <Room>` + segmented sibling switcher + `All Plans ▾`; Right `Español (MX)` / `English (EN)`, `☾ Dark / ☀ Light`, `Print / PDF`.
   - **Never place hold blocks, status/update banners, plan-measurement strips, or changelog callouts at the top of mobile interactive plans** above the active step card and drawing. The mobile interactive screen must open straight from the compact top bar into the active step heading and `1:1` SVG drawing with zero top-of-page banner clutter (keep step-specific guards inline inside that step's crew card or tucked below the drawing).
2. **Focused Step-by-Step Flow:** Horizontal step pills + bottom `← Prev / Step X of N / Next →` pager (`window.scrollTo(0, 0)`), supporting `#step=<stepId>`.
>>>>>>> 259b1a6 (feat(ks4,style-guide): lock straight-up 0-elbow 66in-attic hood route & ban top blocks on mobile interactive plans)
3. **Zero Backend Plumbing Visible to Humans (Blocking QA Gate):** Never show `Tailnet Live`, `Off-tailnet`, `EOD Review`, `measure_boundary`, raw snake_case tags, `rev-2026...` stamps, `Download JSON`, or engineering override forms on default human screens.
4. **Equipment & Supplies Naming (Tisa, 2026-11-20 05:31 PT):** Always label the collapsed per-step tool/supply drawer **`🔧 Equipment & Supplies ▾`** (EN) / **`🔧 Equipo y suministros ▾`** (ES).
5. **Strict Input Bounds Validation (`[P1-U5]`):** Calculators (such as Murphy Door 9-point `b7`–`b15`) MUST validate plausible architectural bounds (e.g., `18"–48"` W, `60"–96"` H, `60"–110"` Diag, `2"–12"` Jamb) and hold cut size at `— × —` with a clear EN/ES warning rather than ever displaying negative cut dimensions.
6. **Live AI Voice (#1 Priority) & Specialist Chat Widget on Every Page (`plans/vendor/u4-live-ai-widget.{css,js}`, `[RUL-20261207-44]`):** Mounted on the main wiki, all `#plan:*` interactive guides (embedded `#u4PlanShell`, standalone mobile/desktop, and `u4-mode-blueprint` layout tools), and all published static HTML builder/DIY/packet/document pages — while hiding 100% of widget chrome under `@media print` and `?print=1` (`html[data-u4-print="1"]`). Prioritizes Google `models/gemini-3.8-live` Live Voice via Mac mini `:8791` (`POST /api/unit4/voice-token` with `{room, planId, uiLanguage, speechLocale}`, 18 tools, viewport `<svg><text>` callout reading, iOS-bounded SVG-to-Canvas JPEG snapshots, and 1-tap Mute/Unmute), and routes typed questions & secondary `Ask AI` pins to `POST /api/unit4/specialist-support` (`<12s` ceiling, zero `Gemini Flash`) when Live Voice is off, with graceful Chrome 142+ Local Network Access (`LNA`) fallback.

---

## 5. Direct 2-Way Synced SVG Element Dragging (Native Pointer Events — Wave E)

Whenever an interactive plan allows adjusting physical positions (KS4 Zephyr hood/blocking, Attic staggered L-path platform, Kitchen Electrical South wall pie-safe/sink, HVAC `F1`/`R1`/`S1`/`S2`/`S3`/`JD-1` reactive Manual D ducts), users MUST be able to drag elements directly via native Pointer Events:
- Bind `pointerdown` with `setPointerCapture(e.pointerId)` + non-passive `touchmove` scroll lock + `pointermove`/`pointerup`/`pointercancel` cleanup.
- Mutate SVG transforms/paths, reactive ductwork, numeric KPIs, PASS/FAIL banners, and paired sliders **in place** during `pointermove` (NEVER wipe parent `innerHTML` mid-drag!).
- Keep 2-way sync with hidden `#blueprint-sheet-shell` controls (`#rng-walkway-l`, `#rng-piesafe`, `#rng-sink`) so Print/PDF always reflects the user's state.
- Include keyboard `tabindex="0"`, ARIA attributes, and Arrow-key nudges.

---

## 6. Universal Pin/Circle Dragger on EVERY Page — Defaulted to Field Note / Triage (`[RUL-20261207-45]`)

Users MUST have a consistent drag-or-tap spot marker tool on **every interactive plan, every published static HTML builder/DIY/packet/document sheet, AND every main wiki / PDF viewer page** so they can point at any specific detail on a drawing, photo, or PDF page to send a field note/correction to `to-triage/` (default) or ask AI a question:
- **Interactive Plans & Static HTML Plan/Packet Sheets (`plans/vendor/u4-pin-dragger.{css,js}` + KS4 `#dragMarkPill`):**
  - Renders classic old-wiki **`⊕ Drag / Tap to Pin Spot`** (`⊕ Arrastrar / Tocar punto`) pill above drawings & site photos (sticky bottom dock on `body.u4-mode-human` mobile standalone so wide static blueprint sheets preserve full horizontal pan, and visible in `u4-mode-blueprint` layout tools).
  - Supports **BOTH drag-and-drop** (floating dashed ghost circle) **AND 1-tap arm mode** (solid crimson pill with dark high-contrast text `#0D1116` in dark mode `[P2-U9]`).
  - Zero interference with element dragging while disarmed (`pointer-events: none` on overlay layer).
  - Dropping a pin disarms immediately, dismisses the helper toast (`bottom: 76px`, clear of `.u4-lai-dock`), raises `.u4-pin-pop` to `z-index: 96` (hiding floating AI/pin dock pills on `<= 640px` mobile via `:has(.u4-pin-pop:not([hidden]))` so buttons never overlap), and opens a viewport-clamped inline callout card (`left: 8px; right: 8px; width: auto` on `<= 560px` mobile `[P1-U4]`) with:
    - **Default Intent (`[RUL-20261207-45]`):** **`Field Note / Correction` (`intent: "fix"`, first active tab)** -> posts to `:8791/api/unit4/wiki-intake` (`to-triage/`) with normalized `(xPct, yPct)`, active `planId`/step/page, and pinned element label (or `:8444/.../override` on tailnet SVG plans),
    - **Secondary Intent:** **`Ask AI` (`intent: "ask"`, second tab)** -> forwards the pinned spot + nearby `<svg><text>` callouts to the active `models/gemini-3.8-live` session when Live Voice is on, or `POST :8791/api/unit4/specialist-support` via `U4LiveAi.open(text, locationTag)` / `U4GeminiLiveAssistant.askSpot` when Live Voice is off,
    - Optional voice dictation mic (`SpeechRecognition` / `/api/unit4/dictate`),
    - Draggable repositioning & delete/clear controls, 100% hidden under `@media print` and `?print=1` (`html[data-u4-print="1"]`).
- **Main Wiki & Static PDF Viewer (`.viewer` in `src/template.html` — owned by `@ag-unit4-pm-macbook`):**
  - Mirror the exact same classic old-wiki `⊕ Drag / Tap to Pin Spot` pill, ghost ring, numbered pin markers, default `Field Note / Correction` (`intent: "fix"` -> `:8791/api/unit4/wiki-intake` -> `to-triage/`), and secondary `Ask AI` (`U4GeminiLiveAssistant.askSpot` -> `#u4VoiceChatDialog`) over `.viewer` PDF pages and static room photos/cards, capturing `{ docId, pdfPage, xPct, yPct }`.

---

## 7. Smooth Zoom & Pan on Interactive Drawings & Reference Photos (`plans/vendor/u4-zoom-pan.{css,js}` — Wave F)

Per Tisa (`2026-11-20`: *"Make the interactive images zoomable"*), every interactive SVG drawing (`.u4h-svg-wrap`, KS4 `.ks4-svg-wrap`) and every reference photo (`.u4h-photo-card`) across all interactive plans MUST support smooth zoom & pan without disrupting normal scrolling, fixture dragging, or pin accuracy:
- **Classic Old-Wiki Controls (`.u4-zoom-bar no-print`):** Slim flat toolbar directly above `.u4-zoom-viewport` (never overlapping compass roses, titles, or photo subjects) with **`−`** | **`100%`** (click to reset) | **`+`** (`100%`–`300%`), EN/ES localized labels synced to `u4_lang`, and dark/light parity.
- **Gestures & Scroll Discipline:**
  - `Ctrl` / `⌘` + Mouse Wheel (including macOS trackpad pinch) zooms smoothly around cursor focal point (`100%`–`300%`). Plain wheel without `Ctrl`/`⌘` NEVER intercepts normal vertical page scrolling.
  - 2-finger touch pinch zooms smoothly around midpoint via Pointer Events multi-touch tracking (`touch-action: pan-y` at `100%`, switching to `touch-action: none` only while zoomed `> 1×`).
  - Drag-to-pan activates **ONLY when zoom `> 1×`**, **NOT** armed for pin drop (`.is-pin-armed` / `.drop-target`), and **NOT** starting on a fixture drag handle, SVG mark, pin dot, or interactive button/input — clamped strictly to the stage bounds.
- **1:1 Coordinate & Pin Lock:** `<svg>` / `<img>` + `.u4-pin-layer` live inside `.u4-zoom-stage` (`transform: translate3d(tx, ty, 0) scale(z)` with `--u4-inv-scale` keeping pin badges crisp); all fixture drag handlers and pin drops compute coordinates from live transformed `getBoundingClientRect()` so dragging & pinning remain 1:1 accurate at `100%`, `200%`, and `300%` zoom. Hidden cleanly on `@media print` and `body.u4-mode-blueprint`.
---

## 8. Companion Canonical Skills (Harvested & Synced 2026-11-22)

Load these synced `~/Agent-Skills` modules alongside this style guide:
- **Wiki, Plan & Voice UI:** `@unit4-wiki-lead`, `@unit4-interactive-plan-builder`, `@unit4-ux-ui-and-usability`, `@unit4-gemini-live-voice` (`tisa-renovation-specialists`).
- **General Frontend & Human Copy:** `@frontend-design-and-web-ui` (`tisa-superpowers-atomic`), `@ux-writing-and-plain-copy` (`tisa-business-and-dossiers`).
- **Trade & PM Specialists:** `@unit4-attic-framing-and-fire`, `@unit4-hvac-and-venting`, `@unit4-electrical-specialist`, `@unit4-plumbing-and-gas`, `@unit4-tile-and-waterproofing`, `@unit4-project-manager`, `@unit4-project-planning`, `@unit4-materials-and-orders`, `@unit4-decision-thinking-partner` (`tisa-renovation-specialists`).



---

## 9. Calm Side Panel (Zero Interactive-Plan Clutter), Compact Switches & Modern AI Helper UI (Updated 2026-12-09 `[RUL-20261209-01]`)

- **Calm Side Panel — No Interactive Plans in `nav#rail` or `#u4hStandaloneRail` (`[RUL-20261209-01]`):** Keep `nav#rail` (desktop left rail and mobile `☰ Menu` drawer) and the standalone plan drawer (`#u4hStandaloneRail`) strictly focused on `OVERVIEW` (`Home`, `Roadmap`, `Project Planning`) and `PROJECTS` (room pages, with room `Documents (...)` sub-lists collapsed by default and filtered to non-interactive PDFs/docs only). Never inject `#u4-rail-plans-grp` or `.rail-doc-link.is-interactive` rows into the side panel; surface all 10 interactive plans via `#u4-home-plans-strip` on `#home`, room-page launch cards/document tables, and `<select id="jump">`.
- **Active Link Styling (No Extra Filter Clutter):** Style active sidebar links with a soft tinted pill (`var(--accent-soft)` background, `var(--accent)` text, `inset 2.5px 0 0 var(--accent)` left bar) and subtle `1px solid var(--line)` group dividers between `OVERVIEW` and `PROJECTS`. Do NOT add a sidebar "Jump to" search filter or extra accordion JS that fights the native room tree.
- **Compact Sliding Top-Bar Switches:** Use compact sliding segmented `EN | ES` and inline-SVG Sun/Moon switches across the main wiki, mobile header, all interactive plans, and standalone docs.
- **Modern AI Helper Popover (`#u4VoiceChatDialog`):** Compact bottom-right auto-height card (`height: auto`, collapses empty transcript so it never blocks drawings), symbol-only `32×32` circular voice (waveform / stop square) and mute (mic / slashed-mic, `M` shortcut) controls across dialog header, floating dock, and live minibar, hidden redundant `#waVoiceStatus` banners during idle/live/muted states (and hidden flatlined RMS dots when muted), zero robotic welcome bubble or repeated sender labels, and a unified 2-deck composer card.
- **Pure-CSS & Script Syntax Gate:** Prefer pure CSS (`:empty`, `:has()`, `[aria-pressed]`, SVG masks) over `MutationObserver` for UI state styling (never call `setAttribute` unconditionally inside an attribute-watching `MutationObserver` on the same subtree), and always run `node --check` on extracted inline `<script>` blocks in `index.html` before pushing to `main`.

---

## 10. The `kitchen-west-ks4` Gold Standard — Wall-by-Wall Guided Plans & Inline Wire/Material Rules (Locked 2026-11-29)

Per Tisa (`2026-11-29`), `plans/kitchen-west-ks4/` succeeded because a builder walking into the room cold at 8:00 a.m. works **one wall or one immediate section at a time** with every number and wire size right in front of them. Every Unit 4 interactive guided plan (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`; `kitchen-electrical`, `kitchen-floor-plan`; `attic-hatch`, `hvac-layout`, `murphy-door`, `dining-subpanel` — while leaving `kitchen-west-ks4` untouched) MUST satisfy all 8 rules below (`@unit4-interactive-plan-builder` `2026-11-29-r4`):

1. **One Focused Trade Per Guide & `1 Step = 1 Wall or 1 Immediate Section` (Zero Bulk Master Plans):** Never lump multiple trades (e.g., Electrical + Tile + Wainscoting) or multiple rooms into one master plan. Primary steps follow real job-site wall-by-wall execution order (`Step 1` = Walk In, Orient, Verify Trade Prerequisites & Mark Red No-Screw/No-Box Zones -> `Step 2..N-1` = One Wall or Section per step -> `Final Step` = Nail Plates, Firestop & a requested tape-measure photo, not required).
2. **One Straight-On `1:1` Wall/Section SVG + Complete Inline 5-Slot Crew Card (Zero Hunting Across Tabs):** Every step renders **ONE straight-on `1:1` SVG of ONLY that wall/section** paired with: **(a) `where`** (`Facing East: Left = North, Right = South` + exact `0"` tape corner), **(b) `grab` (`🔧 Equipment & Supplies ▾` + Inline Run Specs)** showing **exact wire gauge & jacket color per run (`YELLOW 12/2 (20A)` vs `WHITE 14/2 (15A)`), cut length, box type, mud-ring depth (`1/2"` drywall vs `1"` tile), breaker SKU, and Sharpie tag right while doing that run**, **(c) `actions`** (`>= 3` numbered tap-to-check actions highlighting that exact box/run on the SVG), **(d) `guard`** (Red Stop & Mistake Guard), and **(e) `check`** (measurable pass check + optional photo request + big **`Done — Next Step →`** button).
3. **True Orthogonal Physical Wire, Pipe & Duct Routes (Zero Diagonal Crow-Flies Lines):** Never draw diagonal crow-flies polylines across empty room air. Draw exact orthogonal stud-bore bands (with both bare-subfloor `+3/4"` and `AFF` heights, e.g., `48"–50"` East strictly below `53"–77"` `Subpanel` red zone, `24"–30"` South) and ceiling/attic joist-bay spines (`>= 1-1/2"` below flat roof deck, `0` roof screws, accessible J-Boxes, `1/16"` steel nail plates `< 1-1/4"`, box staples `<= 8"`/`12"`, and `36"` labeled slack coils at `Subpanel`), with inline wire size, color, `LINE`-vs-`LOAD` yoke, and Sharpie label on each run.
4. **"Right Way vs. Wrong Way" Physical Collision Cutaways:** Whenever a tight clearance or trade trap exists (e.g., `4"×4"` box sticking `2-11/16"` outside Zephyr's `8-5/8"` chimney vs flush `2"×3"` 1-gang offset `±2-1/4"`, subpanel steel back `1/8"–5/8"` behind East drywall, separate `#5`/`#6` under-sink neutrals, or `24"×48"` lapped porcelain niche jambs), include an inline SVG cutaway showing why the wrong way fails.
5. **1-Tap Bilingual `EN + ES` Crew Huddle Mode (`EN | ES | EN+ES | RU`):** Support a 1-tap side-by-side `EN + ES` Crew Huddle toggle alongside single-language modes so English and Spanish builders can read the same wall step together on one screen.
6. **Live Bare-Subfloor (`+3/4"`) vs. Finished-Floor (`AFF`) Tape Math:** Default to Bare Wood Subfloor whenever finish flooring is not installed yet, updating SVG labels and step text live so nobody subtracts on a ladder.
7. **Zero Hardcoded Crew Names/Dates & Inline Primary OEM/Code Callouts:** Never hardcode crew names or shift dates into plans (state physical prerequisites only), and surface appliance manual cutouts/clearances and 2025 SF/CA code rules right beside the active wall step.
8. **100% Programmatic `1:1` SVGs + Real Site Photos Only (Zero AI-Hallucinated Technical Drawings):** Never use AI/diffusion raster images for dimensional elevations, tile layouts, stick cut maps, wire routes, or construction stage diagrams; compute all technical visuals as deterministic `1:1` (`scaleX === scaleY`) SVGs from canonical `<room>-plan-data.json` + real camera photos from `reference-photos/`.

---

## 11. Who Interactive Plans Are For, 3-Layer Role Split & 2-Bucket Visuals (Locked 2026-11-29)

1. **Four Real-World Job-Site Readers (Zero Hardcoded Assignments Inside Plans):**
   - **Lead Carpenter & On-Site Builders:** 8:00 a.m. open-stud walk-in with tape & iPad/iPhone; needs `#home` **"Walk-In — Where to Start"** `1 -> 2 -> 3` card, wall-by-wall `1:1` SVGs, bare-subfloor (`+t`) marks, inline `YELLOW 12/2` / `WHITE 14/2` wire specs per run, visible holds, and 2-tap `⊕ Drag / Tap to Pin Spot` + `↻ Refresh`.
   - **Bilingual & Spanish-Speaking Crew:** `390px` phone or printed per-trade Letter reference sheets; needs idiomatic Mexican Spanish (`Español (MX)`), 1-tap **`EN + ES` Side-by-Side Crew Huddle** mode, single-wall diagrams *above* text, Right-vs-Wrong cutaways, and optional verification-photo requests.
   - **Project Owner (`Tisa Vo`):** Reviewing on MacBook Pro or iPhone; needs clean room independence, strict 2-bucket visuals, `1:1` data-accurate SVG geometry, instant pin + comment/measurement + `↻ Refresh`, and EOD `accept`/`reject` governance.
   - **Visiting Subcontractors & Inspectors (`NEXT HVAC`, Plumbers, SF DBI):** Zero chat history; needs clean per-trade reference sheets (`body.u4-mode-sheet` & `_EN`/`_ES` PDFs), 2025 SF/CA code callouts, OEM cutouts, and `Subpanel` breaker landing schedule.
2. **Guided Site Deployment vs. Clean Reference PDFs (From the Same Accepted Facts):**
   - **Interactive Guided Plan (`Mode A`, `body.u4-mode-human`):** Hands-on site deployment — walks one trade through **one wall or immediate section per step** with inline wire/box/material specs, live `STATUS-NOW.md` state (`status_sync`), and red hold banners (`active_holds`).
   - **Printable Reference PDFs (`Mode B`, `?print=1&snapshot=1&lang=en|es` -> `_EN.pdf` / `_ES.pdf`):** Clean per-trade reference sheets generated from the same room spec with the same wall-by-wall logic (`1` clean wall/section per page, cut maps, and that trade's zero-price SKU list — never a multi-trade dump).
3. **Strict 2-Bucket Visual Upload Taxonomy (Zero AI Dimensional Rasters):**
   - **Programmatic `1:1` `<svg>`:** All dimensional plans, single-wall elevations, orthogonal wire/pipe/duct routes, and cut maps.
   - **`renders[]` (`<room>/owner-endorsed-concepts/`):** Design mockups and finish concepts ONLY (design intent, never site proof; move superseded concepts to `_superseded/`).
   - **`references[]` (`<room>/reference-photos/`):** Real Unit 4 camera site photographs and field tape-measure photos ONLY (zero AI renders).

---

## 12. Data-Accurate `1:1` Diagrams, 6-Stage Pin + Measurement + `↻ Refresh` Userflow & Usability Gate

1. **100% Data-Driven SVG Geometry (`renderAll(planData)`):**
   - Compute every shape, device coordinate, bore band, and dimension label dynamically from `planData` using a single `pxPerInch` scale (`scaleX === scaleY`). Never hardcode static SVG coordinates that fail to update on drag or refresh. Continuous `dimension_chains` must sum to `overall_in` within `<= 1/16"`.
2. **End-to-End Field-Edit, Drag-Pin + Add Measurement/Comment & `↻ Refresh` (`?live_refresh=1`) Userflow:**
   - **Stage 1 (Spot & Anchor):** `100%–300%` `u4-zoom-pan` + `60fps` pointer-captured handle drag or `⊕ Drag / Tap to Pin Spot` (zoom-invariant `x_norm, y_norm` on `:8444` SVG; `x_pct, y_pct` on `:8791` PDF/intake).
   - **Stage 2 (Measurement/Comment Card):** Viewport-clamped (`left: 8px; right: 8px` on `<= 560px`) card with **`Correct / Field Measurement`** (plain note + 1-tap `/dictate` mic + `Enter`-to-send, context auto-attached with zero required dropdowns, `12s` `AbortController`) vs. **`Ask AI`**.
   - **Stage 3 (Resilient Persistence):** Posts to `:8444/.../override` on tailnet (`base_rev` `409` guard, `r+b` inode-safe write), falls back cleanly to `:8791/api/unit4/wiki-intake` (`TriageEnvelope v1` in `to-triage/`) off-tailnet, and preserves typed text with `Retry` / `Copy` if offline (never storing plan data or prices in `localStorage`).
   - **Stage 4 (`pin_autofix_router.py`):** Maps pin to `<= 5` full specialist skills (zero `*-guide` stubs), inverts `(x_pct, y_pct) -> (x_in, y_in)`, applies verified field tape facts (`field-verified`), and clamps non-Tisa scope/design/assignment asks to `Open — Needs Tisa`.
   - **Stage 5 (One-Tap `↻ Refresh` `#u4hRefreshBtn` + Silent Wake Refresh):** Sticky topbar **`↻ Refresh` / `↻ Actualizar`** (and silent `visibilitychange` wake check) fetches `GET :8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`), swaps `planData`, and re-renders all SVGs/tables/holds in `< 200ms` while preserving `#step=`, `u4_lang`, `u4_theme`, subfloor toggle, and zoom/pan state.
   - **Stage 6 (`to-triage/` -> `STATUS-NOW.md` & Post-Gate `to-triage/_done/` Archive):** `unit4_pipeline.py` + `safe_unit4_write.py` keeps `STATUS-NOW.md`, `CURRENT-UNIT4-BRIEF.{md,json}`, `<room>/SPEC.md`, `<room>-plan-data.json`, per-trade `_EN`/`_ES` PDFs, and `:8791` Live Voice in step (each affected surface is verified separately: a saved JSON is not a refreshed runtime, an exported PDF or a deployed static page), then moves all handled records (session minutes, field notes, pins, checks) to `to-triage/_done/` (`sessions/` is frozen historical archive only).
3. **Automated Usability & Completeness Gate (Blocking CI/QA):**
   - Every page and interactive plan must pass `tools/usability_editorial.py` (`<= 55` words/block, `<= 35` words/check row, concrete action verbs, `0` leaked hashes/coords/`snake_case`, room rhythm, Face-On orientation) and `check_interactive_plan_completeness.py` (`5` crew slots, inline wire size/color on electrical runs, orthogonal routes, dimension-chain sums, `status_sync`/`active_holds`, `live_refresh=1`, `0` hardcoded crew names/dates, `0` multi-trade master-plan lumping, `0` currency/`"D04"`/Private IDs).
   - These word and slot limits are what the checkers enforce today. Meet them by composition and splitting, never by filler or by dropping an essential dimension, hold or check; changing a limit is a code change by the checker's owner.

## 3. Mandatory Regular-vs-Plan Parity, Dark-Mode Contrast & Subagent Pre-Return Gate (`2026-11-30` Lock)

Every agent or subagent creating or modifying `plans/*` or `src/template.html` MUST enforce these 5 creation-time rules and verify by impact **before** returning or pushing. Inspect the affected views directly, and run `tools/usability_gate.py` when the change reaches the shared UI it checks (rule 5; product spec §4):
1. **Desktop Persistent Sidebar Parity (`>= 761px`):** Never hide `nav#rail` behind a `100vw` `#u4PlanShell` on desktop. Keep `nav#rail` (`240px`) docked on the left with `#u4PlanShell` at `left: 240px` (`left: 0` when collapsed via Genie).
2. **Mobile Header, Zero Top-Block Clutter & Above-the-Fold SVG Parity (`390×844`, `[RUL-20261209-01, -02]`):** Place `☰ Menu` (`#u4hSidebarBtn` with visible text) at the **top-right** of Row 1 matching regular mobile wiki pages (`genieIn`/`genieOut` from top-right), keep `.u4h-topbar` compact (`<= 88px`, max 2 rows, `position: relative` so it scrolls away cleanly), render **at most `1`** `.u4h-tab-nav-shell` (`← Prev / Next →`) stepper bar per screen, **render ZERO top status/hold/update/measurement blocks between the top bar and the active step card on mobile interactive plans** (moving active hold/update/datum/facts notes below the active step), lead every step card with the primary `1:1` `<svg>` drawing, and ensure the active `1:1` `<svg>` starts promptly near the top of the phone screen (**`firstSvgTop <= 310px`** across all active interactive plans).
3. **Dark-Mode WCAG Contrast (`>= 4.5:1`):** NEVER pair `color: #ffffff` with `background: var(--accent)` (`--accent` is `#7cc0dc` in Dark mode = `2.01:1` fail). Always pair `background: var(--accent)` with `color: var(--panel)`.
4. **Zero SVG Clipping, Zero Overlapping Pills & 100% Orthogonal Wires:** Every `<svg>` label/pill must fit inside `viewBox` (`Gate 7`), offset adjacent wall device badges (`>= 20px` center-to-center), and route every wire segment orthogonally (`dx === 0 || dy === 0`).
5. **Verify by impact before returning:** inspect the affected desktop and mobile views of the changed page or plan, in light and dark where theming is touched. Run `.venv/bin/python3 tools/usability_gate.py --json` when the change reaches the shared UI it checks (see `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` §4), and report any failure.
