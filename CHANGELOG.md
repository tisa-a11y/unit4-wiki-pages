# Unit 4 Crew Wiki & Interactive Plans — Changelog

Canonical release log for `https://tisa-a11y.github.io/unit4-wiki-pages/` (`tisa-a11y/unit4-wiki-pages`), Mac mini Live AI/Intake (`:8791`), and Mac mini Plan Edits (`:8444`).
Mirrored on SMB/Drive at `work-control/UNIT4-WIKI-CHANGELOG.md`. Companion feature & contract reference: `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`).

---

## [2026-11-29 — Carbon-High Hardening, Rev R9 Master Electrical R2, Feature Contracts & E2E Health Suite]

### Added
- **Master Product Feature & Frontend–Backend Contract Matrix (`F-01`–`F-30`):** Added `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`) documenting every Unit 4 feature's frontend owner/files, backend `:8791`/`:8444`/SMB contract, source of truth, explicit Verification Tier (`Tier 1`–`Tier 4`), automated test ID, and falsifiable Definition of Done.
- **Automated Feature Health & Browser E2E Test Suites (`18/18` Passing):**
  - `tests/test_unit4_feature_health.py` (`15` tests): Offline stdlib repo contract checks + live `:8791` (`/health`, `OPTIONS` PNA preflight, `POST /voice-token` Origin check, `18/18` `VOICE_TOOLS` wire parity, `/knowledge` `?q=`/`?query=`, `/gallery?room=bathroom` & `room=attic`, `GET /product-lookup`, `/intake/health`), live `:8444` full payload + strict `seed_ready is True` across all 12 allowlisted plans, `packets.json` PDF/HTML target traversal, live Beads CLI check, and zero-currency / zero-`"D04"` guards across repo & SMB specs.
  - `tests/test_unit4_browser_e2e.py` (`3` Playwright E2E tests): Headless Chromium behavioral verification of `#u4PlanShell` parent-to-iframe `EN | ES | RU` and `Light | Dark` synchronization, `u4-zoom-pan` real scale transformation (`100%` -> `150%` -> `Reset 100%`), `u4-pin-dragger` initialization, all 7 Bathroom `#13` devices (`BFAN, BLT, BSW, B20-L, B20-R, V1, T1`) plotted on the Whole-Unit Map, and `#electrical` + Whole-Unit Interactive Electrical Plan rendering across desktop (`1440×900`) and mobile (`390×844`) with zero `"D04"`, zero currency, and zero horizontal overflow.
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
