# Unit 4 Crew Wiki & Interactive Plans — Changelog

Canonical release log for `https://tisa-a11y.github.io/unit4-wiki-pages/` (`tisa-a11y/unit4-wiki-pages`), Mac mini Live AI/Intake (`:8791`), and Mac mini Plan Edits (`:8444`).
Mirrored on SMB/Drive at `work-control/UNIT4-WIKI-CHANGELOG.md`. Companion feature & contract reference: `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`).

---

## [2026-11-29 — Carbon-High Hardening, Complete Bathroom Master Plan Rev R4, Electrical R9 R2, 2-Bucket Visuals, Usability Suite & John PM Plugin R5]

### Added
- **Complete Actionable + Concept Bathroom Master Plan (`Rev R4`, Bead `unit4-u0l`):**
  - Canonical `content/data/bathroom-master-plan-data.json` (`Rev R4 · r1`, `schema 1.0.0`, `sha256: 56558dbdbbb3`, `30` trilingual BOM items across 6 categories, `7/7` Circuit `#13` devices in `1:1` parity with `whole-unit-electrical-master-data.json` `r5`, `18`-stick `96"` 3-bay `43"` wainscot yield map + left-to-right tape-measure ticks, `2-5/8"` anti-sliver `3×6` tile course & `2× 24"×48"` porcelain niche slab cut schedule, `14` wood-blocking targets, `0` `"D04"`, `0` `"Alex"`, `0` currency) synced to `:8444` (`base_rev: "rev-20261129-bath-r4"`) and `:8791` `base-knowledge.json` (`43` records) + Google Doc `12IFJpmiblZaR2jUGz_NHz7ojzsGqWbj1MRvwOfemtZk`.
  - Builder-grade 6-sheet Landscape Letter Master PDFs `2026-11-29_U4_Bathroom_Master-Plan_RevR4_{EN,ES}.{html,pdf}` (`B-01`–`B-06`, pure Mexican Spanish on ES, visually verified across all 12 EN+ES pages) + 3 new Gemini Rev R4 architectural shop/sequence diagrams (`North-Tub-Alcove-and-Tile-Elevation.jpg` w/ side-by-side `11"×19"` & `7.5"×14"` niches `@ +36"`, `3Bay-Wainscot-Carpentry-Shop-Assembly.jpg`, `4Stage-Construction-Sequence.jpg`).
  - Rebuilt **5-Tab Complete Interactive Bathroom Master Plan** (`plans/bathroom-tile/`, `EN | ES | RU`, Light/Dark, Desktop & Mobile: `1. Build Sequence`, `2. Materials & SKUs`, `3. Wainscot & Cuts`, `4. Tile & Site Photos`, `5. Plan, #13 & PDFs`) + visual-first `#bathroom` room page incorporating Tisa's `19:45 PT` pin `u4-auto-1796010347216` (**Alex wall-tile hold removed; Bathroom floor grout & `3×6` wall tile assigned to Ervin & Joel returning Tuesday, Dec 1** after frosted window + solid primed pine `1×6` casing).
- **Strict 2-Bucket Visual Taxonomy (`Mockups & Designs` vs. `Real Site Reference Photos`):**
  - Enforced across SMB (`<room>/owner-endorsed-concepts/` vs. `<room>/reference-photos/`), `:8791/api/unit4/gallery?room=bathroom` (`6` active Rev R3/R4 mockups/diagrams in `renders[]` vs. `5` real Unit 4 camera site/field photos in `references[]`), and `#bathroom` (`#sec-renders` vs. `#sec-visuals`, moving superseded 2-bay PVC render to `_superseded/`).
- **Updated Project Manager Plugin for John Speer (`R5 / v0.5.0`) + 10-Seat `#unit-4` Triage & PM Skill Sync:**
  - Built & verified `work-control/2026-11-29_U4_John-PM-Package_R5.zip` (+ in-place update of `2026-11-14_U4_John-PM-Package_R4.1.zip` `ino=38999308` & `START-GUIDE.pdf` `ino=39119053` preserving John's existing shared Drive links), registered **Unit 4 Triage** (`c_c0bb99eebc2acc9a`, `10/10` Unit 4 seats posting in `#unit-4`), and updated 15 local + 6 Cloud Gemini PM/Triage/Wiki skills & runbooks in place.
- **Master Product Feature & Frontend–Backend Contract Matrix (`F-01`–`F-30`):** Added `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`) documenting every Unit 4 feature's frontend owner/files, backend `:8791`/`:8444`/SMB contract, source of truth, explicit Verification Tier (`Tier 1`–`Tier 4`), automated test ID, and falsifiable Definition of Done.
- **Automated Feature Health, Browser E2E & Human-First Usability Audit Suites (`20/20` Passing):**
  - `tests/test_unit4_feature_health.py` (`8` offline repo contracts + `4` live HTTP `:8791`/`:8444`/Pages + `3` SMB/Beads governance = `15` tests): Deterministic build/JSON/PDF/test-ID checks + live `:8791` (incl. strict 2-bucket `renders[]` Mockups vs `references[]` Real Site Photos) (`/health`, `OPTIONS` PNA preflight, `POST /voice-token` Origin check, `18/18` `VOICE_TOOLS` wire parity, `/knowledge` `?q=`/`?query=`, `/gallery?room=bathroom` & `room=attic`, `GET /product-lookup`, `/intake/health`), live `:8444` full payload + strict `seed_ready is True` across all 12 allowlisted plans, `packets.json` PDF/HTML target traversal, live Beads CLI check, and zero-currency / zero-`"D04"` guards across repo & SMB specs.
  - `tests/test_unit4_browser_e2e.py` (`5` Playwright E2E & Human-First Usability tests): Bidirectional `#u4PlanShell` `EN <-> ES <-> RU` & `Light <-> Dark` DOM sync, button-clicked `u4-zoom-pan` CSS `scale()` + zoomed `U4PinDragger` `±3.5%` accuracy, exact `r5` 58-device Electrical SVG coordinate parity, 5-tab Bathroom Master Plan `Rev R4` + 2-bucket gallery verification, and `usability_editorial.py` (`0` raw Todoist hashes/coords/camera IDs in prose, concise scannable blocks, room `overview -> hero -> checklist -> documents -> field note -> collapsed details` rhythm, True Interior Face-On Cardinal Orientation `East: ← N | S →` catching mirror reversals, and mobile tap ergonomics).
- **Whole-Unit Electrical Master Plan (`Rev R9 Option 2`, Builder-Grade R2 + `r5` Seed, Bead `unit4-oaw`):**
  - Canonical 58-device `1:1` whole-unit seed `content/data/whole-unit-electrical-master-data.json` (`r5`, `schema 2.4.0`, `sha256: aeac820570ae`, `0` `"D04"`, `0` currency) incorporating Tisa's Bathroom pin `u4-auto-1796005338601` (`BFAN` @ `12-1/2"` E × `15"` S / Whole-Unit `219.5", 15.0"` + `BLT`, `BSW` @ `48"` AFF, `B20-L/R` @ `65"` AFF, `V1`, `T1`), Bedroom `±47"` headboard symmetry (`B1 @ 14-1/16"`, `B2 @ 108-1/16"`, `B3 @ 60-5/16"`), `BED-CL-LV` NW closet low-voltage pre-wire, `CEC 210.52(B)` Dining `D2/D3` split-ready leg (`Spare #17`), `#4` Fridge `15A` TR Recessed Duplex / `20A` `5-20R` (`CEC 210.21(B)(3)`), and `#7` Range `BRN115A1CS` / `BRP115DF`.
  - Builder-grade R2 6-sheet landscape Letter Master PDFs (`E-01`–`E-06`, EN & ES) rendered from modular HTML sources (plotting all `58/58` `1:1` devices on `E-01`, dedicated 4th North Wall `#9` elevation on `E-03`, dimensioned elevations on `E-04`, Bathroom ceiling/vanity inset on `E-05`, zero text overlaps across all 12 EN+ES pages) + Hero `E-01` diagram + rebuilt Whole-Unit Interactive Electrical Plan (`16` clickable circuit filter chips, 6 room wall-elevation drill-downs + `+t` bare-subfloor toggle, interactive 20-space Eaton `BRP20L125G` panel schedule, 1-click Master PDF export).
- **Bathroom Rev R3 Printable PDFs & Dual Gallery (`unit4-421`, `08c7c0a`):**
  - Rendered 2-page EN & ES `Unit4-Bathroom-Wall-Trim-Plan_R3_{EN,ES}.pdf` (+ embedded `reference-photos/` JPEGs, `0` currency leaks; R1 archived to `_superseded/`), upgraded `:8444` `bathroom` seed to `rev-20261129-bath-r3`, and published all 3 Rev R3 JPEGs to `:8791` `#bathroom` dual galleries.
- **Zero-Token `#unit-4` -> Drive `gateway-inbox/LATEST-INBOUND.md` Sync (`F-30`) & Full 9-Seat `#unit-4` Integration:**
  - Un-restricted `#unit-4` (`visibility="shared"`), registered both **Gemini Unit 4 Wiki Lead** (`@gemini-unit4-wiki-lead-d963b2`) and **Gemini Unit 4 Project Manager** (`@gemini-unit4-pm-6deae2`), deployed `com.tisa.unit4-gateway-inbox-sync` on Mac mini (`20s` poll, zero LLM cost, zero Gemini popups), verified all `9/9` active Unit 4 seats posting receipts in `#unit-4`, and hardened all 70 `.agents/agents/*.md` profiles + 27 mirrored `.agents/skills/unit4-*` skills.

### Fixed
- **Zoom/Pan Boot-Order Race (`plans/vendor/u4-zoom-pan.js`):** Added `MutationObserver` bootstrap on `document.body` so `U4ZoomPan` mounts `.u4-zoom-bar` reliably even when loaded before dynamic Human-Guide DOM roots (`#u4hBody` / `#u4hCanvasStage`).
- **Outer Margins & Clipped Top Bar on Interactive Plans (`unit4-15n`, `e4e1f05`):** Restored proper `.u4h-main` desktop/mobile outer margins and unclipped `.u4h-topbar` in `u4-human-guide-shell.css` and `kelec-human-guide.js`.
- **Eliminated Retired `"D04"` Subpanel Label Repo-, Seed- & Skill-Wide:** Replaced all remaining `"D04"` strings across `whole-unit-electrical-master-data.json`, `kitchen-electrical-plan-data.json`, `plans/kitchen-electrical/*`, `content/pages/electrical/documents.json`, `electrical/SPEC.md`, `START-HERE.md`, and `unit4-*` skills with **Dining Subpanel** / **Subpanel** (`Subtablero Comedor` ES / `Щиток столовой` RU).
- **`:8791` Backend Contract Gaps (`PID 3146`):** Fixed `room=attic` gallery alias (`G-1`), `interactivePlans` map pointing `attic-hvac` to `./plans/hvac-layout/` + adding bathroom plans (`G-2`), and `?q=`/`?query=` parity + `GET /api/unit4/product-lookup` + `/api/unit4/intake/health` (`G-3`).
- **Broken Repo JSON:** Fixed JSON syntax error in `content/data/bathroom-plan-data.json` by syncing validated Rev R3 JSON.

---

## [2026-11-25 — Trilingual `EN | ES | RU` Release, Floor Plan Sync & Usability Repair (`496109e` -> `482569c` -> `d5b9b40`)]
- Added full 3-language (`EN | ES | RU`) segmented toggle and content across 15 room pages and 8 interactive plans (`7df3556`).
- Updated Kitchen & Whole-Unit Floor Plans (`12"` trash, `30"` East upper `E-U2`, `18"` East drawers, `24"` finished-front DW, retired bathroom pocket door -> `28"` outward-swing hallway door) and Bathroom tile piece takeoff (`a69fdbf`).
- Shipped Electrical `Rev R8` (`14` new subpanel circuits + `6` open spares, `0` subpanel spaces for Existing-Panel reused circuits, 10-year sealed-battery Smoke/CO) (`482569c`, `d5b9b40`).
- Closed cross-family usability repair (`496109e`, `40/40` regression tests) fixing `#roomTechnical` pin anchors, zoom controls, lightbox delegation, and mobile dock state.

---

## [2026-11-24 — All-Rooms `RoomModel v1` Backend (`:8444` v3) & R10 Static PDF Sync]
- Upgraded `:8444` (`unit4-plan-edits-all-rooms-v3`) to serve 12 allowlisted plans (6 trade modules + 6 room `RoomModel v1` seeds preserving Magicplan baselines separately from ranked field measurements).
- Locked Bathroom wall tile stops (`35"` East/West, `71-1/4"` top line, zero-metal `2"×6"` bullnose `0025S42691P4`) and retired bathroom pocket door (`28"` outward-swing hallway door).

---

## [2026-11-20 — Waves C, D, E, F & G (`500e155` -> `ebfdac5` -> `e95fb7a`)]
- **Wave G (`e95fb7a`):** Unified persistent `#u4PlanShell` iframe + `postMessage` bridge so one Gemini Live AI session (`:8791` R9, 18 tools, strict `uiLanguage` lock, `16kHz` PCM `AudioWorkletNode`, 3-state mobile bottom sheet) persists unbroken across all wiki pages, PDFs, and interactive plans.
- **Wave F (`ebfdac5`):** Added Universal Pin/Circle Dragger + `100%–300%` Zoom/Pan (`u4-zoom-pan.{js,css}`) across room pages, PDFs, and interactive plans.
- **Wave E (`500e155`):** Restored classic old-wiki palette (`#f4f5f3` light / `#121618` dark), global `u4_lang`/`u4_theme` sync, ACCA Manual D reactive HVAC ducts, Murphy Door 9-point highlighter, and dual per-room galleries (`renders` & `references`).
- **Waves C & D:** Wrapped interactive plans in the Two-Layer Human-First UI Gate (`UNIT4-FRONTEND-STYLE-GUIDE.md`) and indexed `UNIT4-BACKEND-ARCHITECTURE-AND-RUNBOOK.md`.
