# Unit 4 Frontend Style Guide & UI Contract (Canonical)

Updated 2026-12-11: Guided Plan field sections and English review sequence (governing source: project continuity/CURRENT-DECISIONS.md); 2026-12-10 room-page & Home plan ordering (Interactive -> Guided -> Builder -> Reference, newest date first) and 3 distinct plan-type visual widgets/icons; 2026-12-09 plan roles, crew screens, mobile optimization for Interactive Plans, source widget, print language

- **Style & Frontend Owner:** `@ag-unit-4-wiki-frontend` (`antigravity:conv:0ed9bd5d`) / `@ag-unit4-wiki-layout` (`antigravity:conv:a164fda8`)
- **Owner Directives (Tisa Vo):**
  - *2026-11-20 05:18–05:19 PT:* *"you're in charge of style choices and front end stuff, so you should be sharing style rules with anyone who's building for the front end"*
  - *2026-11-20 13:46 PT (Visual Reversal):* *"i don't like the new style on the wiki. i'd prefer the new elements corresponded with the old style."* -> **Classic Old Wiki Style Wins Everywhere!**
  - *2026-11-20 14:02 PT (Universal Pin Dragger):* *"I want the dragger available on every page even the regular pdf ones so that the user can ask questions about specific aspects or correct static documents."*
  - *2026-12-09 (Plan Roles, Crew Screens, Mobile-First & Print):* *"Also are the builder plans actually different from the guided plans? Remember the guidelines for what each is supposed to be for. Guided plans are used in the field and shouldn't be overloaded with information, but also account for open decisions to make and how to make them, and the interactive plan needs to be bite size and intuitive for mobile first"* · *"The user experience should be intuitive. Also it should print out in English or Spanish depending on whatever's displayed on the page"* · *"for instance, mobile optimization for the interactive plans"*
  - *2026-12-10 05:32 PT (Plan Ordering, Newest-First Dates & 3 Plan-Type Visual Widgets):* *"I want each page reorgnized so that Interactive plans are at the top, followed by guided plans, followed by Builder Plans. The plans should be organized by date with the most recent first. Also, there should be 3 different icons or widgets to differentiate between the types of plans. Use good UX/UI judgment to decide how they should be presented"*
- **Scope:** Mandatory for ALL agents building, integrating, or reviewing human-facing UI on `tisa-a11y/unit4-wiki-pages` (`index.html`, `src/template.html`, `plans/*/index.html`, `.viewer` PDF pages, and all future interactive modules).
- **Privacy:** Strictly zero currency symbols or plan-supplied prices (an Interactive Plan calculator may show prices typed locally by the user for comparison only, never saved or printed), zero private owner data, zero secrets.

---

## 0. Core Product Principles — Home Weekly Overview, Onsite-vs-Backend Airlock & Three Plan Types

0. **`#home` weekly overview & Onsite-vs-Backend Airlock:**
   - **Weekly overview first (product rule F-37 in `docs/PRODUCT-FEATURES-AND-CONTRACTS.md`, Tisa 2026-12-04):** the first block under the `Unit 4 Wiki` header is `#u4-home-focus-week`: about three or four plain-language focus lines for the week, each with small links one level down to the room, plan or relevant existing cards (short link labels; never raw Todoist IDs or board URLs in the text). No task cards, step lists, holds grid or delivery checks on `#home`; those stay on room and plan pages. Directory grids (`#u4-home-plans-strip`) render below it.
   - **Hard Onsite-Worker vs. Backend-Tracking Airlock (Zero PM/Owner Clutter on Crew Wiki):** Keep onsite worker usability and readability **100% separate** from backend PM, purchasing, and governance tracking (`STATUS-NOW.md §4`, `to-triage/_deferred/`, Todoist, Pro Quotes, and `#decisions` Project Planning). **NEVER** put vendor quotes (`"collect Brett's quote"`), showroom errands (`"coordinate at Daltile"`), owner appliance shopping, store returns (`"return oversized 20×32 cabinet"`), open crew-assignment deliberations (`"Installer & Date Open"`, `"Ervin & Joel not assigned"`), vendor reschedule backstories (`"Lowe's rescheduled..."`), revision/sheet codes (`Rev R9`, `KE-01`) in onsite crew prose (issued Builder Plans do carry revision, sheet ID, issue date and status in their technical title block), or `Todoist` IDs/board URLs in prose on `#home` (the weekly overview may link existing cards by a short label), room pages, room checklists, `#roadmap`, or crew plans (`Gate 13` `BACKEND_CLUTTER_RE` + `home_rhythm` fail closed in `pre_push_gate.py`).

1. **One Set of Facts, Three Plan Types (Builder Plan -> Guided Plan -> Interactive Plan — Updated 2026-12-09):**
   Tisa (`2026-12-07`, `[RUL-20261207-46, -47]`): *"We'll call them Builder Plans, Guided Plans, Interactive Plans"* · *"the key word is \"guided\""* · *"the interactive plan uses the guided plan as the basis"*. Use these three names only; do not say `"DIY teaching units"` or `"DIY guide"`, and keep **Guided Plans** in small work sections that match the wall, assembly or segment a worker uses at one time. *(Superseded 2026-12-09: the earlier 3-layer `"DIY teaching units"` wording and `"Walk-In — Where to Start"` card on `#home` are replaced by the three plan roles in §11 and the `#home` weekly overview in §0.0.)* All three carry the same accepted facts, dimensions, tolerances, and holds; audience and medium are separate choices. `1:1` in this guide means equal X/Y digital scale (true geometry), not life-size printing; issued sheets state their plotting scale where it matters.
   - **Governing Spec Per Room (`<room>/SPEC.md` + plan data resolved per `plan_id` through the `:8444` plan map; a room can have several plan JSONs, for example `kitchen-floor-plan` -> `kitchen/kitchen-cabinet-schedule.json`):** Single source of truth per room so dimensions inside a room never drift across trades, while rooms stay completely independent (**never force someone working in the Bathroom to open a Kitchen or Whole-Unit sheet**).
   - **Builder Plan:** The complete trade reference (measured elevations, details, schedules, fill tables, materials takeoff, tolerances, holds, code citations, and rationale).
   - **Guided Plan:** An illustrated field guide. Each section starts with orientation and a useful drawing or real photo, then short numbered actions, the tools/materials/equipment for that work, a useful tip and a completion check. Put open choices beside the affected work. Keep the guide readable on a phone and standalone in print; no dense paragraphs, code citations, history or trade notes.
   - **Interactive Plan (`plans/*`):** Built from the Guided Plan — bite-size, intuitive, mobile first, one task per screen, with controls only where they beat paper and the Guided Plan's fuller notes one tap away. Ship **one focused plan per trade/job** (never lump multiple trades or rooms into one bulk Master Plan).
   - **Crew-screen test pointer:** For the full crew-screen test, off-screen exclusion list, and per-type rules, follow **`plan-producer` §0A** (`/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md`, r26+); do not copy the test here.
   - **Printable PDFs (`_EN.pdf` / `_ES.pdf`):** Generated from the same accepted facts and grouped by job scope (pagination follows legibility, never a fixed page count). Printing from an Interactive Plan prints the current part in the displayed language with a whole-plan link (`RU` falls back to `EN`), and `Cmd+P` prints the current part cleanly (§4.6, §11.2).
2. **Zero Hardcoded Crew Names or Shift Dates in Plans:** Builder Plans, Guided Plans, Interactive Plans, and reference PDFs **NEVER** hardcode crew names (`Ervin`, `Joel`, `Alex`, `Wilma`) or shift dates as authored assignments or schedules — they state **only physical steps, execution order, dimensions, materials, wire sizes/colors, and trade prerequisites**. No agent ever marks a crew assignment or schedule item locked without Tisa's explicit ruling.
3. **Simplicity & Invisible Automation (Crew Adoption Beats Feature Count):**
   - Never add extra toolbar pills, mode switches, or required metadata dropdowns to default crew screens (secondary toggles tuck inside collapsed `Options ▾`).
   - **Auto-Detected Spanish (`es`) on First Open:** `navigator.language.startsWith("es")` opens in Mexican Spanish on tap 0 when no `?lang=` or `u4_lang` exists.
   - **Silent Wake Refresh + Step Resume:** Phone unlock (`visibilitychange` / `focus`) silently fetches `:8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`) in `< 200ms` while keeping exact `#step=`, language, theme, and zoom/pan state.
   - **2-Tap Pin & Photo Notes (`Tap -> Speak/Snap -> Send`):** Auto-attaches `{ room, planId, stepId, xPct, yPct, uiLanguage }` silently with zero dropdowns.

---

## 1. Two-Layer Separation of Concerns (Preserve Technical Work — Hide Backend Plumbing)

| Layer | Owner | What Lives Here | Visibility |
|---|---|---|---|
| **Technical Engine, Data & Print Layer** | `@ag-unit-4-specialists` + `@ag-unit-4-backend` | True-scale (`scaleX === scaleY`) geometry, code/trade calculations, resolved plan JSONs, backend `:8444` / `:8791` endpoints, `window.U4PLAN` contract, complete EN/ES print sheets paginated for legibility with no fixed page count (`?print=1` / `@media print`) | **Backend / Print / Hidden `#blueprint-sheet-shell` ONLY** — NEVER default human screen |
| **Human-First Live Wiki UI Layer** | `@ag-unit-4-wiki-frontend` (style owner) | Classic Old Wiki flat aesthetic, mobile-first Interactive Plans, plain-language crew copy, global `EN/ES/RU` + `Dark/Light` sync, universal pin dragger & Live AI widget | **Default live screen** on `tisa-a11y.github.io/unit4-wiki-pages` |

**Hard Rule:** NEVER throw away Specialist technical work, AND NEVER ship a raw Specialist CAD/engineering workbench as the default screen of a live wiki page. Every interactive module MUST follow this style guide and clear the pre-publish review gate (`plan-producer` §6, `CURRENT-DECISIONS.md` §A) plus Tisa's publish go (`[RUL-20261206-11]`) before merging to `main`. *(Superseded 2026-12-09: the earlier `@ag-unit-4-wiki-frontend + @ag-unit-4-qa` merge-gate wording is replaced by the current pre-publish review & publish-gate rules; mechanical/non-judgment frontend and records work runs on Gemini 4 Neon per Tisa 2026-12-09: "use gemini neon for non judgment or specialist work. the antigravity subagents should be on neon".)*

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
  - **Mobile `390px` Zero-Overflow + `44 px` Tap Target Authoring (`[P2-U11]`, Updated 2026-12-09):** Author every interactive tap target (top-bar buttons, part tabs, source-widget buttons, checkboxes, sliders, Previous/Next buttons) to **`>= 44 px`** (`unit4-interactive-plan-builder` r17 §0 rule 6); the automated usability gate keeps **`36 px`** as the hard floor at `@media (max-width: 640px)` with `scrollWidth <= innerWidth + 2`. Both Light and Dark themes must pass WCAG contrast (`>= 4.5:1`, §14.3). *(Superseded 2026-12-09: `.u4h-seg-item` and `.u4h-plans-btn` were removed from `.u4h-topbar` under `[RUL-20261209-02]`; see §4.1.)*

---

## 3. Global App-Wide `EN/ES/RU` & `Dark/Light` Sync Contract (`[P1-U1]` + `[P2-U8]`)

Both the main wiki (`src/template.html`) AND all interactive plans (`plans/vendor/u4-plan-nav.js` + `ks4-5step-guide.js`) share ONE identical preference sync contract:
1. **Shared Web Storage Keys (wrapped in safe `try/catch`):** `localStorage` holds `u4_lang` (`"en" | "es" | "ru"`), `u4_theme` (`"light" | "dark"`), floating dock position, and per-plan crew tick-list checkmarks; `sessionStorage` holds room-page collapsible Documents section folds (`u4_docgrp:<room>:<group>`, PR 37). *(NEVER store plan data, offline edit queues, credentials, or prices in web storage.)*
2. **Load Precedence:** URL `?lang=` / `?theme=` (if valid, persist to `localStorage`) → `localStorage` (`u4_lang` / `u4_theme`) → fallback (`"en"`, or auto-detected `"es"`, and `prefers-color-scheme: dark` for theme).
3. **Immediate DOM Application:** Set `document.documentElement.lang` AND explicit `document.documentElement.setAttribute("data-theme", theme)` (`"light"` or `"dark"`) immediately on load before paint.
4. **Seamless Propagation:** Toggling language or theme persists to `localStorage`, updates URL search params via `window.history.replaceState(...)`, forwards BOTH `?lang=` & `&theme=` on every cross-link (`withPlanParams()`, `wikiBackUrl()`, `planUrl()`), and listens to `window.addEventListener("storage", ...)` for instant cross-tab sync.
5. **Favicon (`[P2-U10]`):** Every `plans/*/index.html` includes `<link rel="icon" type="image/png" href="../../wiki-images/favicon-32.png">`. *(Superseded 2026-12-09: `#u4hAllPlansPop` / `#u4hAllPlansBtn` `Escape` popover focus rule retired when `All Plans ▾` was removed from the plan top bar under `[RUL-20261209-02]`.)*

---

## 4. Mandatory Human-First Layout, Flow, Print & Copy Rules

1. **One Clean Top Bar (Zero Other-Plans Switchers, Zero Top Banners `[RUL-20261209-02]`):** Keep `.u4h-topbar` focused strictly on the active plan: `← <Room>`, `☰ Menu`, `EN | ES | RU`, `☀ / ☾`, `↻`, `⊕ Note / Pin`, and `Print PDF` (sticky on desktop `>= 761px`; compact two-row `<= 88px` non-sticky `position: relative` on mobile `<= 760px` so scrolling gives the full phone screen to the drawing). Do **not** render sibling-plan bars (`.u4h-seg-switch`) or `All Plans ▾` (`#u4hAllPlansBtn`) in the plan header, and place active hold banners (`#u4hHoldStrip`), update notices (`#keUpdateLine`), datum strips (`.u4h-datum-strip`), and measurement drawers (`#u4PlanFacts`) **below** the active step (`order: 10..12`) so zero notes sit above the plan drawing.
2. **Focused Part-by-Part Flow, Bottom Nav & Horizontal Touch Swipe (`[RUL-20261209-03]`, Updated 2026-12-09):** Label sections **"Part 1", "Part 2"** (`"Parte 1"` in Spanish; never print internal `"Go N"` labels). Keep the **active part's tab visible** in the horizontal part strip (scroll the active pill into view so it is never clipped behind `→`), include clear **Previous** and **Next** buttons at the **bottom of each part**, and support **single-finger horizontal touch swipe** anywhere on the unzoomed part (`swipe left -> Next part`, `swipe right -> Previous part`, automatically resetting scroll to top; disabled while zoomed `> 1×`, pinning, or dragging a slider/handle).
3. **Zero Backend Plumbing Visible to Humans (Blocking QA Gate):** Never show `Tailnet Live`, `Off-tailnet`, `EOD Review`, `measure_boundary`, raw snake_case tags, `rev-2026...` stamps, `Download JSON`, or engineering override forms on default human screens.
4. **Equipment & Supplies Naming (Tisa, 2026-11-20 05:31 PT):** Always label the collapsed per-segment tool/supply reference drawer **`🔧 Equipment & Supplies ▾`** (EN) / **`🔧 Equipo y suministros ▾`** (ES), broken down per part and updating live as choices change.
5. **Strict Input Bounds Validation (`[P1-U5]`):** Calculators (such as Murphy Door 9-point `b7`–`b15`) MUST validate plausible architectural bounds (e.g., `18"–48"` W, `60"–96"` H, `60"–110"` Diag, `2"–12"` Jamb) and hold cut size at `— × —` with a clear EN/ES warning rather than ever displaying negative cut dimensions.
6. **Printing Follows the Displayed Part and Language (Updated 2026-12-09):** Per Tisa (`2026-12-09`): *"Also it should print out in English or Spanish depending on whatever's displayed on the page"*. The `Print PDF` control prints the **current part in the displayed language**, with a link to the **whole plan** in that language; a language with no translated edition (`RU`) falls back to `EN`. Browser print (`Cmd+P`) MUST print the current part cleanly with navigation, interactive controls, and floating buttons hidden.
7. **Live AI Voice (#1 Priority) & Specialist Chat Widget on Every Page (`plans/vendor/u4-live-ai-widget.{css,js}`, `[RUL-20261207-44]`):** Mounted on the main wiki, all `#plan:*` interactive guides (embedded `#u4PlanShell`, standalone mobile/desktop, and `u4-mode-blueprint` layout tools), and all published static HTML Builder/Guided/packet/document pages — while hiding 100% of widget chrome under `@media print` and `?print=1` (`html[data-u4-print="1"]`). Prioritizes Google `models/gemini-3.8-live` Live Voice via Mac mini `:8791` (`POST /api/unit4/voice-token` with `{room, planId, uiLanguage, speechLocale}`, 18 tools, viewport `<svg><text>` callout reading, iOS-bounded SVG-to-Canvas JPEG snapshots, and 1-tap Mute/Unmute), and routes typed questions & secondary `Ask AI` pins to `POST /api/unit4/specialist-support` (`<12s` ceiling, zero `Gemini Flash`) when Live Voice is off, with graceful Chrome 142+ Local Network Access (`LNA`) fallback.

---

## 5. Direct 2-Way Synced SVG Element Dragging (Native Pointer Events — Wave E)

Whenever an interactive plan allows adjusting physical positions (KS4 Zephyr hood/blocking, Attic staggered L-path platform, Kitchen Electrical counter/sink outlets, HVAC `F1`/`R1`/`S1`/`S2`/`S3`/`JD-1` reactive Manual D ducts), users MUST be able to drag elements directly via native Pointer Events:
- Bind `pointerdown` with `setPointerCapture(e.pointerId)` + non-passive `touchmove` scroll lock + `pointermove`/`pointerup`/`pointercancel` cleanup.
- **On-Element Labeled Handles (Added 2026-12-09):** Drag handles sit directly **on the box/element they move** and are **labeled with what they move** (never unlabeled dashed circles floating off the side of the drawing), with **zero overlapping labels or handles**.
- Mutate SVG transforms/paths, reactive ductwork, numeric KPIs, PASS/FAIL banners, and paired sliders **in place** during `pointermove` (NEVER wipe parent `innerHTML` mid-drag!).
- Keep 2-way sync with paired slider/number inputs and print state so Print/PDF always reflects the user's state.
- Include keyboard `tabindex="0"`, ARIA attributes, and Arrow-key nudges.

---

## 6. Universal Pin/Circle Dragger on EVERY Page — Defaulted to Field Note / Triage (`[RUL-20261207-45]`)

Users MUST have a consistent drag-or-tap spot marker tool on **every interactive plan, every published static HTML Builder/Guided/packet/document sheet, AND every main wiki / PDF viewer page** so they can point at any specific detail on a drawing, photo, or PDF page to send a field note/correction to `to-triage/` (default) or ask AI a question:
- **Interactive Plans & Static HTML Plan/Packet Sheets (`plans/vendor/u4-pin-dragger.{css,js}` + KS4 `#dragMarkPill`):**
  - Renders classic old-wiki **`⊕ Drag / Tap to Pin Spot`** (`⊕ Arrastrar / Tocar punto`) pill above drawings & site photos (sticky bottom dock on `body.u4-mode-human` mobile standalone so wide static blueprint sheets preserve full horizontal pan, and visible in `u4-mode-blueprint` layout tools; leave bottom clearance so floating `⊕` and AI docks never cover a control, §13.6).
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
- **Classic Old-Wiki Controls (`.u4-zoom-bar no-print`):** Slim flat toolbar directly above `.u4-zoom-viewport` (never overlapping compass roses, titles, or photo subjects; hidden when unzoomed on mobile `<= 760px`) with **`−`** | **`100%`** (click to reset) | **`+`** (`100%`–`300%`), EN/ES localized labels synced to `u4_lang`, and dark/light parity.
- **Gestures & Scroll Discipline:**
  - `Ctrl` / `⌘` + Mouse Wheel (including macOS trackpad pinch) zooms smoothly around cursor focal point (`100%`–`300%`). Plain wheel without `Ctrl`/`⌘` NEVER intercepts normal vertical page scrolling.
  - 2-finger touch pinch zooms smoothly around midpoint via Pointer Events multi-touch tracking (`touch-action: pan-y` at `100%`, switching to `touch-action: none` only while zoomed `> 1×`).
  - Drag-to-pan activates **ONLY when zoom `> 1×`**, **NOT** armed for pin drop (`.is-pin-armed` / `.drop-target`), and **NOT** starting on a fixture drag handle, SVG mark, pin dot, or interactive button/input — clamped strictly to the stage bounds.
- **1:1 Coordinate & Pin Lock:** `<svg>` / `<img>` + `.u4-pin-layer` live inside `.u4-zoom-stage` (`transform: translate3d(tx, ty, 0) scale(z)` with `--u4-inv-scale` keeping pin badges crisp); all fixture drag handlers and pin drops compute coordinates from live transformed `getBoundingClientRect()` so dragging & pinning remain 1:1 accurate at `100%`, `200%`, and `300%` zoom. Hidden cleanly on `@media print` and `body.u4-mode-blueprint`.

---

## 8. Companion Canonical Skills & Specialist-Pack Usage (Updated 2026-12-09)

Load only the skills the current task needs (`~/Agent-Skills/skills/<name>/SKILL.md`):
- **Plan Production, UX & Wiki UI:** `@plan-producer` (r26+), `@unit4-plan-producer`, `@unit4-interactive-plan-builder` (r17+), `@unit4-ux-ui-and-usability` (r7+), `@unit4-wiki-lead`, `@unit4-gemini-live-voice`.
- **Trade & PM Specialist Packs (On Demand Only — Updated 2026-12-09):** Load trade specialist packs (`@unit4-electrical-specialist`, `@unit4-hvac-and-venting`, `@unit4-attic-framing-and-fire`, `@unit4-plumbing-and-gas`, `@unit4-tile-and-waterproofing`, etc.) **only for real trade work, read on demand rather than whole** (`CURRENT-DECISIONS.md` §A, Agent usage, Tisa 2026-12-09). Never load full specialist packs for mechanical frontend or documentation updates. *(Superseded 2026-12-09: the earlier blanket instruction to load all trade/PM specialists alongside this style guide is replaced by on-demand loading.)*

---

## 9. Calm Side Panel (Unified Rooms, `Plans & Docs` First, Zero Nested File Dropdowns), Room-Page Plan Sections, Compact Switches & Modern AI Helper UI (Updated 2026-12-09 `[RUL-20261209-01, -10, -11]`, PR 35 & PR 37)

- **Calm Side Panel — No Interactive Plans & No 3rd-Level File Dropdowns (`[RUL-20261209-01, -10]`):** Keep `nav#rail` (desktop left rail and mobile `☰ Menu` drawer) and the standalone plan drawer (`#u4hStandaloneRail`) strictly focused on `OVERVIEW` (`Home`, `Roadmap`, `Project Planning`) and `PROJECTS` (one unified room entry per room, auto-expanding **only** the active room via single-room accordion so `nav#rail` never overflows). Place **`· Plans & Docs`** (`Planos y docs` ES / `Планы и документы` RU) **first** in each room's subsection list as a single-click jump to `#<room>/sec-docs` — never render 3rd-level truncated `.rail-doc-list` file dropdowns or `#u4-rail-plans-grp` inside the narrow `240px` sidebar, and cross-list plans that apply to multiple pages (such as Kitchen/Dining Subpanel electrical plans across `Kitchen`, `Electrical`, and `Living & Dining`, or Doorway B Murphy Door across `Laundry Closet` and `Hallway`) in **each** applicable room's `Plans & Docs` section (`[RUL-20261209-11]`).
- **Room-Page Collapsible Plan Sections — Interactive First, Newest Date First, Three Distinct Plan-Type Widgets & Outdated Plans Off the Lists (Updated 2026-12-10, `unit4-c4f`; supersedes Dec 9 PR 35/37 Builder-first order):** Per Tisa (`2026-12-10 05:32 PT`): *"I want each page reorgnized so that Interactive plans are at the top, followed by guided plans, followed by Builder Plans. The plans should be organized by date with the most recent first. Also, there should be 3 different icons or widgets to differentiate between the types of plans."* (updating `2026-12-09` PR 35 & PR 37).
  - Every room page's `Plans & Docs` list (`content/pages/*/documents.json` -> `docsBlock()` in `src/template.html`) groups current entries into collapsible `<details class="u4-doc-group" open>` sections in this **mandatory canonical order**:
    1. **Interactive Plans** (`Planos interactivos` ES / `Интерактивные планы` RU) — **top** (mobile-first tap-through tool)
    2. **Guided Plans** (`Planos guiados` ES / `Пошаговые планы` RU) — **second** (step-by-step field crew guide + field decisions)
    3. **Builder Plans** (`Planos de obra` ES / `Рабочие планы` RU) — **third** (complete trade drawings, schedules & code reference)
    4. **Reference** (`Documentos de referencia` ES / `Справочные материалы` RU — OEM manuals, spec sheets, directories) — **fourth** (when present)
  - **Sorted by Date (Most Recent First):** Every active plan entry in `content/pages/*/documents.json` (and `SIDEBAR_PLANS` in `#u4-home-plans-strip` on `#home`) MUST carry an ISO `"date": "YYYY-MM-DD"`, and `docsBlock()` (`u4SortDocsNewestFirst()`) sorts items inside each section **descending by date (most recent first)** with deterministic index tie-breaking, displaying the formatted date pill (`Dec 10`) inside every plan card.
  - **Three Distinct Plan-Type Icons & Visual Widgets (`u4PlanTypeIconSvg()` + `.u4-doc-group.is-kind-*` + `a.u4-plan-card.is-kind-*`, Light & Dark WCAG `>= 6.6:1`):**
    1. **Interactive Plans (`is-kind-interactive`, Slate-Teal `--u4-pk-int-*`):** Custom `18×18` **touch-sliders control widget SVG**, solid teal `28×28` group badge & `36×36` card tile, `4 px` teal left border, soft teal card surface, `Tap-through tool` role pill, and solid `INTERACTIVE` badge.
    2. **Guided Plans (`is-kind-guided`, Forest-Sage `--u4-pk-gui-*`):** Custom `18×18` **step-checklist playbook SVG**, solid forest-sage `28×28` group badge & `36×36` card tile, `4 px` sage left border, `Field crew guide` role pill, and `GUIDED · PDF` badge.
    3. **Builder Plans (`is-kind-builder`, Drafting-Ochre `--u4-pk-bld-*`):** Custom `18×18` **architect's drafting set-square & dimension ruler SVG**, solid ochre `28×28` group badge & `36×36` card tile, `4 px` ochre left border, `Full trade reference` role pill, and `BUILDER · PDF` badge.
    *(Supporting `Reference` manuals use a neutral slate open-manual book SVG and `REFERENCE · PDF` badge.)*
  - Each `<summary>` shows the plan-type icon widget, section title + count (`Interactive Plans (4)`), role pill, and chevron as a `>= 46 px` collapsible row (`Enter`/`Space`/tap folds and persists per room/group in `sessionStorage` `u4_docgrp:<room>:<group>`). Every plan row puts its `36×36` icon tile, full-width title, type badge, and date pill inside one unified `>= 54 px` tappable `<a>` card (zero orphan pills outside `<a>`).
  - **Outdated plans off the lists, files kept:** Remove superseded/history entries from room `documents.json` lists (no History fold; rooms with no current plan omit the `Plans & Docs` section) and keep remaining packets `inMenu: false` so plans are never duplicated as Guides rows. **Never delete the underlying superseded files.**
- **Plans first on the Electrical page (2026-12-10, `fix/electrical-page-restore-nav`):** Per Tisa: *"The electrical page is also awful. this is so bad i don't know what we had before that made it more navigable and usable but i want it back"*. A room whose `content/pages/<room>/page.json` sets `"plansFirst": true` renders `Plans & Docs` (`#sec-docs`) directly under the lead picture and key facts, before the checklist and photos, the position the Electrical page's `Guides` list held on 2026-12-08 (`c0061bc`), so the page order matches the side panel (`· Plans & Docs` first). Electrical sets it; other rooms keep checklist → photos → Plans & Docs until they opt in. The editorial room-order rule (`tools/usability_editorial.py`) reads the page's `plansFirst` setting: documents → checklist on pages that set it, checklist → documents everywhere else, both after the hero and before the field note and collapsed details.
- **Room-Page Photo Sections Are Swipe Strips on Mobile (2026-12-10, `unit4-cj7`):** Per Tisa: *"right now i want to make rendered images and mockups swipeable on moible rather than a huge list that i have to scroll down before getting to the Plans & Docs"* · *"rendered images & mockups are one element and reference photos are another element. they should both be swipable."* At `<= 640px`, `Rendered Images & Mockups` and `Reference Photos` each render as their own horizontal scroll-snap strip through the shared `renderPhotoStripComponent()` (one whole image per view at its natural aspect ratio, never cropped or capped to a fixed pixel height, own heading and `k / N` indicator, `44 px` Previous/Next, arrow keys, tap opens the zoom/pan lightbox); empty sections collapse to the header and upload buttons. Desktop keeps the grid. Any new room photo section uses the same component.
- **Active Link Styling (No Extra Filter Clutter):** Style active sidebar links with a soft tinted pill (`var(--accent-soft)` background, `var(--accent)` text, `inset 2.5px 0 0 var(--accent)` left bar) and subtle `1px solid var(--line)` group dividers between `OVERVIEW` and `PROJECTS`. Do NOT add a sidebar `"Jump to"` search filter or extra accordion JS that fights the native room tree.
- **Compact Sliding Top-Bar Switches:** Use compact sliding segmented `EN | ES | RU` and inline-SVG Sun/Moon switches across the main wiki, mobile header, all interactive plans, and standalone docs.
- **Modern AI Helper Popover (`#u4VoiceChatDialog`):** Compact bottom-right auto-height card (`height: auto`, collapses empty transcript so it never blocks drawings), symbol-only `32×32` circular voice (waveform / stop square) and mute (mic / slashed-mic, `M` shortcut) controls across dialog header, floating dock, and live minibar, hidden redundant `#waVoiceStatus` banners during idle/live/muted states (and hidden flatlined RMS dots when muted), zero robotic welcome bubble or repeated sender labels, and a unified 2-deck composer card.
- **Pure-CSS & Script Syntax Gate:** Prefer pure CSS (`:empty`, `:has()`, `[aria-pressed]`, SVG masks) over `MutationObserver` for UI state styling (never call `setAttribute` unconditionally inside an attribute-watching `MutationObserver` on the same subtree), and always run `node --check` on extracted inline `<script>` blocks in `index.html` before pushing to `main`.

---

## 10. Gold Standard Interactive Plans — Controls That Beat Paper, Per-Part Source Widget & Wall-by-Wall Rules (Updated 2026-12-09)

`plans/kitchen-west-ks4/` remains the model Interactive Plan (`CURRENT-DECISIONS.md` §A, §C2) because a worker standing in front of the wall works **one segment at a time** with true-scale drawings, live field-decision controls, and per-segment Equipment & Supplies. On `2026-12-09`, Tisa added concrete standards for controls, source widgets, and mobile-first ergonomics (`unit4-interactive-plan-builder` r17 §0 rule 6, `plan-producer` r26 §0A, `unit4-ux-ui-and-usability` r7). Every Unit 4 Interactive Plan MUST satisfy these rules:

1. **One Focused Trade Per Plan & One Part Per Working Segment (Zero Bulk Master Plans):** Group work the way the crew builds it (one wall, one route, or one working segment per part), numbered **"Part 1", "Part 2"** (`"Parte 1"` ES — never print `"Go N"`). Never lump multiple trades or rooms into one master plan. *(Superseded 2026-12-09: the earlier note to leave `kitchen-west-ks4` untouched was superseded when `[RUL-20261209-04]` updated KS4 Step 3 to the straight-up hood route.)*
2. **Interactive Controls Must Beat Paper (`unit4-interactive-plan-builder` r17 §0 rule 6):**
   Per Tisa (`2026-12-09`): *"part 1 of the interactive kitchen plan with the subpanel is kind of useless. the interactive parts of it don't help with anything."* · *"more useful would be some kind of subpanel widget or image on each subsequent plan page that highlights the breaker or relevant ins and outs when the a circuit is selected"* · *"sure a tick list is good"*.
   - **Earn their place:** Keep a control only when it answers a question faster than paper does. Anti-patterns: a tap-list that repeats a printed table, filter chips over a short list, or a one-time yes/no question that changes nothing else on the page. Show those as print, one line, or a tick.
   - **Per-part source widget:** When a part's work starts at a shared source (such as the Dining Subpanel, a manifold, or a main line), every part carries a compact source widget near the drawing (collapsing to a one-line strip showing the current selection, §13.7). Selecting a circuit/item highlights its breaker/slot, exit (top knockout or bottom), and route; **the reverse tap works too** (tapping the drawing selects the item in the widget).
   - **Tick lists that remember:** Checklists that persist their ticks on the device are welcome where the crew checks work off (e.g., Part 1 or before-cover checks).
   - **Intuitive with no hint text:** A first-time user operates every control without instructional hint text; the selected item is unmistakable; Next and Previous are obvious. If a control needs explaining, simplify the control.
   - **Tap targets & clean labels:** Author interactive targets to **`>= 44 px`** (the automated usability gate keeps `36 px` as the floor); **no overlapping labels**.
3. **One Straight-On Equal-Scale Wall SVG & Crew-Screen Discipline (No Overloading):**
   Each part leads with a straight-on equal-scale (`scaleX === scaleY`) SVG of that wall or section, paired with only what helps the person standing in front of it: orientation cue + exact `0"` tape landmark, immediate working values inline (such as `YELLOW 12/2 (20A)` vs `WHITE 14/2 (15A)`, box type/depth, Sharpie tag), lean field-decision controls (§13.3), red mistake guard (only when real), pass check, and collapsed per-segment **`🔧 Equipment & Supplies ▾`** updating live. Follow **`plan-producer` §0A** for the full crew-screen test — keep core tasks and checks un-accordioned (§13.4) and leave code citations, rationale, fill tables, and trade notes in the Builder Plan.
4. **True Orthogonal Physical Routes & Job-Specific Facts Only:** Never draw diagonal crow-flies polylines across empty room air. Draw orthogonal stud-bore bands and attic joist-bay spines with inline wire size/color and Sharpie labels. Assume basic trade skill (Tisa, 2026-12-08): omit basic splicing, wire-stripping, or stud-drilling how-to; state only job-specific connections, splits, run heights, and no-drill zones.
5. **"Right Way vs. Wrong Way" Physical Collision Cutaways:** Whenever a tight clearance or trade trap exists (e.g., `4"×4"` box protruding outside Zephyr's `8-5/8"` chimney vs flush 1-gang offset, subpanel steel back behind East drywall, separate under-sink circuit neutrals, or lapped porcelain niche jambs), include an inline SVG cutaway showing why the wrong way fails.
6. **Bilingual Switching & Language-Matched Print (`EN | ES | RU`, plus `EN + ES` where supported):** Checked Mexican Spanish on publication; printing outputs the current part in the displayed language with a whole-plan link (`RU -> EN` fallback) and clean `Cmd+P` (§4.6).
7. **One Clear Height System & Tape-Readable Fractions:** Use inches and fractions (`1/8"` or governed precision, never decimals), one height system per card (inches above finished floor, with a live bare-subfloor `+t` toggle where finish flooring is not installed yet so nobody subtracts on a ladder).
8. **Zero Hardcoded Crew Names/Dates, Exact OEM Models/Manuals & No Code Citations on Crew Screens:** State physical prerequisites only. Show each used appliance's exact name, model, and manual link from the manuals library (`"model not chosen yet"` if open, never guessed). *(Superseded 2026-12-09: the earlier §10.7 rule placing 2025 SF/CA code citations beside crew wall steps is replaced by `plan-producer` §0A — code citations stay in the Builder Plan; crew screens state code or maker limits in plain words only where they constrain a field decision.)*
9. **100% Programmatic Equal-Scale SVGs + Real Site Photos Only (Zero AI-Hallucinated Technical Drawings):** Never use AI/diffusion raster images for dimensional elevations, tile layouts, stick cut maps, wire routes, or construction stage diagrams; compute all technical visuals as deterministic equal-scale SVGs from resolved plan data + real camera photos from `reference-photos/`.

---

## 11. Who Interactive Plans Are For, the Three-Plan Role Split & 2-Bucket Visuals (Updated 2026-12-09)

1. **Who Each Plan Type Serves (Zero Hardcoded Assignments Inside Plans):**
   - **On-site worker on a phone (`Interactive Plan` primary reader; also `Guided Plan` reader):** Someone who knows their way around a bit, standing in front of the wall on a `390×844` phone mid-task without flipping pages (`plan-producer` §0A). Needs bite-size one-task-per-screen flow, plain language (`EN` or checked Mexican Spanish), intuitive controls that beat paper, lean field-decision controls with live checks, and the Guided Plan's fuller notes one tap away. *(Superseded 2026-12-09: the earlier §11.1 line placing a `"Walk-In — Where to Start"` `1 -> 2 -> 3` card on `#home` is replaced by `#home` weekly overview F-37 in §0.0; each focused plan carries its own start.)*
   - **Capable builder or licensed trade (`Builder Plan` reader):** Electricians, HVAC contractors, plumbers, carpenters, and inspectors who need the complete trade reference: measured elevations, schedules, fill tables, takeoff, tolerances, holds, code citations, and rationale.
   - **Project Owner (`Tisa Vo`):** Reviews staged plans and phone/desktop renders on MacBook Pro or iPhone before giving the publish go (`[RUL-20261206-11]`), pins corrections via `⊕`, and settles open owner choices.
2. **The Three-Plan Role Split (Replaces Old Mode A / Mode B Split — Updated 2026-12-09):**
   Per Tisa (`2026-12-09`, `[RUL-20261209-08]`): *"Also are the builder plans actually different from the guided plans? Remember the guidelines for what each is supposed to be for. Guided plans are used in the field and shouldn't be overloaded with information, but also account for open decisions to make and how to make them, and the interactive plan needs to be bite size and intuitive for mobile first"*.
   - **Builder Plan:** The complete trade reference — nothing left out (elevations, details, schedules, fill tables, takeoff, tolerances, holds, code citations, rationale).
   - **Guided Plan:** Follow the field-guide composition in §0.1. Make the drawing dominant, divide the job into usable work sections, and put each action beside the detail it concerns. Show what to check, open options and maker limits in plain words. Do not use a page count as a reason to compress the guide.
   - **Interactive Plan:** Bite-size, intuitive, mobile first, one task per screen, built from the Guided Plan; controls only where they beat paper; Guided Plan's fuller notes one tap away; open decisions shown as live controls (when setting a position/size) or short `"decide on site"` prompts linking to the Guided Plan's how-to.
   - **Edition sequence:** Stage and render the complete English revision for owner review. Begin Spanish only after explicit approval of that English version; follow the governing project `continuity/CURRENT-DECISIONS.md`.
   - **Full test pointer:** See **`plan-producer` §0A** (`/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md`, r26+) for the complete crew-screen test and per-type review criteria (do not duplicate the test here).
   - **Printing (Updated 2026-12-09):** Printing from an Interactive Plan prints the **current part in the displayed language**, with a link to the whole plan in that language; `RU` falls back to `EN`. `Cmd+P` prints the current part cleanly without UI controls (§4.6). *(Superseded 2026-12-09: the earlier Mode A / Mode B whole-plan-only `?print=1&snapshot=1` split is replaced by the three-plan split and displayed-part/displayed-language print rule.)*
3. **Strict 2-Bucket Visual Upload Taxonomy (Zero AI Dimensional Rasters):**
   - **Programmatic equal-scale `<svg>`:** All dimensional plans, single-wall elevations, orthogonal wire/pipe/duct routes, and cut maps.
   - **`renders[]` (`<room>/owner-endorsed-concepts/`):** Design mockups and finish concepts ONLY (design intent, never site proof; move superseded concepts to `_superseded/`).
   - **`references[]` (`<room>/reference-photos/`):** Real Unit 4 camera site photographs and field tape-measure photos ONLY (zero AI renders).

---

## 12. Data-Accurate Diagrams, Crew Navigation & Pin/Refresh Userflow, and Usability Gate (Updated 2026-12-09)

1. **100% Data-Driven SVG Geometry (`renderAll(planData)`):**
   - Compute every shape, device coordinate, bore band, and dimension label dynamically from resolved `planData` using a single `pxPerInch` scale (`scaleX === scaleY`). Never hardcode static SVG coordinates that fail to update on drag or refresh. Continuous `dimension_chains` must sum to `overall_in` within `<= 1/16"`.
2. **Onsite Crew Plan Navigation, Source Widget & Print Userflow (Added 2026-12-09):**
   - **Walk the wall in one scroll:** Open a part -> active part tab stays visible in the top strip -> view the straight-on wall SVG above the fold -> interact with the compact per-part **source widget** near the drawing (tap a circuit to light its breaker, exit, and route; tap the drawing to select it back; collapses to a one-line strip) -> adjust any lean field-decision card (1-line range + slider + number box synced with on-box SVG handles) -> check off work on persistent tick lists -> move on via **Previous / Next** buttons at the bottom of the part or horizontal touch swipe (auto-scrolling to top).
   - **Print from the screen:** Tap `Print PDF` to print the current part in the displayed language (with a link to the whole plan; `RU` falls back to `EN`), or press `Cmd+P` to print the current part cleanly with controls hidden.
3. **End-to-End Field-Edit, Drag-Pin + Add Measurement/Comment & `↻ Refresh` (`?live_refresh=1`) Userflow:**
   - **Stage 1 (Spot & Anchor):** `100%–300%` `u4-zoom-pan` + `60fps` pointer-captured handle drag or `⊕ Drag / Tap to Pin Spot` (zoom-invariant `x_norm, y_norm` on `:8444` SVG; `x_pct, y_pct` on `:8791` PDF/intake).
   - **Stage 2 (Measurement/Comment Card):** Viewport-clamped (`left: 8px; right: 8px` on `<= 560px`) card with **`Field Note / Correction`** (plain note + 1-tap `/dictate` mic + `Enter`-to-send, context auto-attached with zero required dropdowns, `12s` `AbortController`) vs. **`Ask AI`**.
   - **Stage 3 (Resilient Persistence):** Posts to `:8444/.../override` on tailnet (`base_rev` `409` guard, `r+b` inode-safe write), falls back cleanly to `:8791/api/unit4/wiki-intake` (`TriageEnvelope v1` in `to-triage/`) off-tailnet, and preserves typed text with `Retry` / `Copy` if offline (never storing plan data or prices in `localStorage`).
   - **Stage 4 (`pin_autofix_router.py`):** Maps pin to on-demand specialist skills only as needed for real trade work (zero `*-guide` stubs), inverts `(x_pct, y_pct) -> (x_in, y_in)`, applies verified field tape facts (`field-verified`), and clamps non-Tisa scope/design/assignment asks to `Open — Needs Tisa`.
   - **Stage 5 (One-Tap `↻ Refresh` `#u4hRefreshBtn` + Silent Wake Refresh):** Topbar **`↻ Refresh` / `↻ Actualizar`** (and silent `visibilitychange` wake check) fetches `GET :8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`), swaps `planData`, and re-renders all SVGs/tables/holds in `< 200ms` while preserving `#step=`, `u4_lang`, `u4_theme`, subfloor toggle, and zoom/pan state.
   - **Stage 6 (`to-triage/` -> `STATUS-NOW.md` & Post-Gate `to-triage/_done/` Archive):** `unit4_pipeline.py` + `safe_unit4_write.py` keeps `STATUS-NOW.md`, `CURRENT-UNIT4-BRIEF.{md,json}`, `<room>/SPEC.md`, resolved plan JSONs, per-trade `_EN`/`_ES` PDFs, and `:8791` Live Voice in step (each affected surface is verified separately: a saved JSON is not a refreshed runtime, an exported PDF, or a deployed static page), then moves handled records to `to-triage/_done/` (`sessions/` is frozen historical archive only).
4. **Automated Usability, Phone-Audit & Completeness Gate (Blocking CI/QA):**
   - Every page and interactive plan must pass `tools/fast_preflight.py`, `tools/usability_editorial.py` (`<= 55` words/block, `<= 35` words/check row, concrete action verbs, `0` leaked hashes/coords/`snake_case`, room rhythm, Face-On orientation), `check_interactive_plan_completeness.py` (inline wire size/color on electrical runs, orthogonal routes, dimension-chain sums, `status_sync`/`active_holds`, `live_refresh=1`, `0` hardcoded crew names/dates, `0` multi-trade master-plan lumping, `0` currency / retired 3-character panel codes / Private IDs), AND the **`plan-producer` §0A crew-screen test + `390×844` mobile audit** (§13).
   - Meet checker word and slot limits by clean composition and splitting, never by filler or by dropping an essential dimension, hold, or check.

---

## 13. Mobile Optimization for Interactive Plans (`390×844` Phone-First — Added 2026-12-09)

Per Tisa (`2026-12-09`): *"go through each page of the interactive plan and make sure it's actually helpful for the user and doesn't overwhelm with unnecessary information, especially for mobile first"* · *"for instance, mobile optimization for the interactive plans"*. Built from the `2026-12-09` `390×844` phone audit:

1. **Design at `390×844` First — Per-Part Targets Recorded Before Review:**
   Author and inspect every Interactive Plan part at `390×844` before desktop polish. Give each part explicit targets for **screens of scrolling**, **tappable controls**, and **words**, then measure and record the actual counts against those targets in the plan's `SAVE-POINT.md` before review (`plan-producer` §0A). Typical targets: **`1.5–2.5` screens** of scrolling and **`6–12` tappable controls** per part; fix any part over target before review.
2. **One Scroll Per Wall (No Sub-Tabs) + Visible Active Tab + Bottom Next/Previous:**
   Keep each wall or segment as **one continuous vertical scroll** instead of splitting a single wall into sub-tabs (e.g., `2.1` / `2.2`). Keep the **active part's tab visible** in the top part strip (scroll it into view; never clip it behind `→`), and place clear **Previous** and **Next** buttons at the **bottom of each part** (in addition to horizontal touch swipe, `[RUL-20261209-03]`).
3. **One Lean Field Card Per Adjustable Spot (No Bloat, Clear Unset Placeholders):**
   Each adjustable field-decision spot uses one compact card containing only: **(a) the allowed range as one line**, **(b) a slider**, and **(c) a number box** (in 2-way sync with the SVG handle).
   - **No `"Range and limits"` accordion.**
   - **No `"Use suggested"` button.**
   - **No `"Quick check"` accordion.**
   - **A placeholder must not look like a set value:** an unset suggested start must be visibly styled as a placeholder/unset state so a worker never mistakes it for a confirmed field measurement.
4. **No Accordions Around the Core Task or the Checks:**
   Keep the wall drawing, core actions, active holds, and pass checks directly visible on the part without collapsing them behind `<details>`. Use accordions **only for optional reference** (such as `🔧 Equipment & Supplies ▾`, appliance manuals, or optional deeper notes).
5. **Readable Drawing Text at `390 px` & On-Box Labeled Drag Handles:**
   All `<svg>` text MUST remain legible at `390 px` viewport width (**no `7–9 px` labels**; the phone audit flagged `7 px` labels on east/south wall SVGs). Place **drag handles directly on the box/element they move**, labeled with what they move (never unlabeled dashed circles floating off the margin), with **no overlapping labels or handles**.
6. **Floating Buttons (`AI`, `⊕`) Never Cover a Control:**
   Reserve sufficient bottom padding and right-edge clearance so floating Live AI and `⊕` pin docks never overlap a number input, button, hold notice, or check row while scrolling or at the bottom of a part.
7. **Compact Per-Part Source Widget Near the Drawing:**
   Keep the shared-source widget (such as the Dining Subpanel) right near the wall drawing and **collapsible to a one-line strip showing the current selection**. Selecting a circuit highlights its breaker, exit, and route; tapping the drawing selects the circuit back (§10.2).
8. **Tap Targets: `44 px` Authoring Target (`36 px` Gate Floor):**
   Author every tappable control to **`>= 44 px`** height/hit area (`unit4-interactive-plan-builder` r17 §0 rule 6); the automated usability gate keeps **`36 px`** as the hard floor.
9. **Zero Sideways Overflow & Light/Dark Contrast Pass:**
   Enforce `scrollWidth <= innerWidth + 2` at `390 px` across `EN | ES | RU` (`0` sideways scroll or clipped controls), and verify **both Dark and Light themes pass WCAG contrast (`>= 4.5:1`)**.

---

## 14. Mandatory Regular-vs-Plan Parity, Dark-Mode Contrast & Pre-Return Gate (`2026-11-30` Lock, formerly duplicate §3)

Every agent or subagent creating or modifying `plans/*` or `src/template.html` MUST enforce these 5 creation-time rules and verify by impact **before** returning or pushing. Inspect the affected views directly, and run `tools/usability_gate.py` when the change reaches the shared UI it checks (rule 5; product spec §4):
1. **Desktop Persistent Sidebar Parity (`>= 761px`):** Never hide `nav#rail` behind a `100vw` `#u4PlanShell` on desktop. Keep `nav#rail` (`240px`) docked on the left with `#u4PlanShell` at `left: 240px` (`left: 0` when collapsed via Genie).
2. **Mobile Header & Above-the-Fold SVG Parity (`390×844`, `[RUL-20261209-01, -02]`):** Place `☰ Menu` (`#u4hSidebarBtn` with visible text) at the **top-right** of Row 1 matching regular mobile wiki pages (`genieIn`/`genieOut` from top-right), keep `.u4h-topbar` compact (`<= 88px`, max 2 rows, `position: relative` so it scrolls away cleanly), render **at most `1`** `.u4h-tab-nav-shell` (`← Prev / Next →`) stepper bar at the top (paired with bottom Previous/Next buttons, §13.2), move active hold/update/datum/facts notes below the active step, lead every step card with the primary equal-scale `<svg>` drawing, and ensure the active `<svg>` starts promptly near the top of the phone screen (**`firstSvgTop <= 310px`**).
3. **Dark-Mode WCAG Contrast (`>= 4.5:1`):** NEVER pair `color: #ffffff` with `background: var(--accent)` (`--accent` is `#7cc0dc` in Dark mode = `2.01:1` fail). Always pair `background: var(--accent)` with `color: var(--panel)`.
4. **Zero SVG Clipping, Zero Overlapping Pills & 100% Orthogonal Wires:** Every `<svg>` label/pill must fit inside `viewBox` (`Gate 7`), offset adjacent wall device badges (`>= 20px` center-to-center), keep all SVG text readable at `390 px` (no `7–9 px` labels), and route every wire segment orthogonally (`dx === 0 || dy === 0`).
5. **Verify by impact before returning:** inspect the affected desktop and mobile (`390×844`) views of the changed page or plan, in Light and Dark where theming is touched. Run `.venv/bin/python3 tools/usability_gate.py --json` when the change reaches the shared UI it checks (see `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` §4), and report any failure.
