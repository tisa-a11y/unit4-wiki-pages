# SAVE POINT · Unit 4 Electrical Master Sheets & Whole-Unit Electrical Builder Plan (One-Pass Update, `unit4-3d4`)

- **Date (`date -u`):** `2026-12-17T23:22:00Z` (`2026-12-17 15:22 PT` · Published to `origin/main` on owner approval `[RUL-20261217-104]` after formal owner decision `[RUL-20261217-84]` & `[RUL-20261217-85]` removing attic furnace, attic outlet, and attic lights & promoting circuits 11–14 to spaces 9–12, plus embedded TrueType `Arial` PDF rendering fix on `electrical-r15-one-pass-redraw`, task `unit4-3d4`, PR `#71`)
- **Last Checked `electrical/SPEC.md` Schedule Table (lines 135–149) & `kitchen/SPEC.md` West Range Wall Rule (lines 216–227):** `2026-12-17T22:22:00Z`
- **Author Seat & Model:** Google Antigravity desktop (`ag-mbp-4db2e1f7`), **Gemini 4 Carbon (High)** (`0` subagents used).
- **Handoff Chain:** Owner record `to-triage/2026-12-16_tisa_owner_Dining-Subpanel-Single-Pass-Whole-Unit-Wiring-Greenlight` (`1rzzSULsNphPz4y6OJRxOF7OVI3eF47iwAvMDYSS2yR8`) -> `electrical/SPEC.md` (lines 3–64 & 127–151) & `kitchen/SPEC.md` (lines 216–227) -> `03 Audits/2026-12-16_Root_Electrical-R15-One-Pass-Redraw_Handoff-to-Antigravity.md` & `03 Audits/2026-12-17_Root_Breaker-Number-Reconciliation_Sweep_R1.md` -> existing plan task `unit4-3d4` (`unit4-ehd` closed into `unit4-3d4`; `unit4-d34.5` folded in).
- **Scope & Spanish Hold:** Updates `documents/electrical/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.html` + `wiki-pdfs/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.pdf` (`12` pages exact), `plans/whole-unit-electrical/*`, `plans/dining-subpanel/whole-unit-elec-guide.js` (byte-identical to `plans/whole-unit-electrical/whole-unit-elec-guide.js`) & `plans/dining-subpanel/index.html`, and `content/data/whole-unit-electrical-master-data.json`. Spanish editions are skipped/on hold per owner directive (`2026-12-17`: `"skip the spanish for now"`). Rev R14 and Rev R9 files below remain untouched on disk as history.

## Steps 1 & 2 Files & SHA-256 Manifest

| File | Role | Pages | SHA-256 |
|---|---|---:|---|
| `documents/electrical/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.html` | Self-contained English HTML + programmatic equal-scale inline SVG source (`E-01`–`E-12`, plain plan names, zero header dates, stroke-free `Arial` SVG text) | 12 sheets | `db1860cfced29204738aa07de82ad79180e57f5d1a9f56f85bcbf262c32dd23d` |
| `wiki-pdfs/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.pdf` | Plain-Chrome Portrait Letter English PDF (`1.84 MB` embedded TrueType `ArialMT`; `1` sheet = `1` page exact) | 12 pages | `71103eaa55129823e094a0d84288624c59be727c14ebc0e5819e531317f48cf1` |
| `plans/whole-unit-electrical/builder-en.html` | Whole-Unit Electrical Builder Plan HTML (EN, synced from generator) | 12 sheets | `468a0770d6536f86faaa1d391972a3f7d00c833186279bfe07d2cf569d97b41c` |
| `plans/whole-unit-electrical/builder-en.pdf` | Plain-Chrome Whole-Unit Electrical Builder Plan PDF (EN, `1.84 MB` embedded TrueType `ArialMT`) | 12 pages | `cafc677b9a0e90f3f001dfb631f9c8919ab578ae4d1ae37bc0ba489576383d85` |
| `documents/electrical/src/build_electrical_master_r15_en.py` | Python 3 stdlib generator for both `_EN.html` and `builder-en.html` | — | `39d19f8cc415125f6a67845f599e2b78a110e54e2d2c31131acf5c2cfe6df6f8` |
| `plans/whole-unit-electrical/whole-unit-elec-guide.js` & `plans/dining-subpanel/whole-unit-elec-guide.js` | Byte-identical 3-step interactive subpanel guide scripts (`SLOTS` synced via `tools/panel_view.py build`; stale-`:8444` schedule guard) | — | `783ce3bb08b0832135799367bddb139bf878a74550b8e62bc73ec4b1c6e86985` |
| `plans/whole-unit-electrical/index.html` & `plans/dining-subpanel/index.html` | Reconciled on-screen interactive pages (temporary out-of-date notices removed; active one-pass hold strip unhidden) | — | `599cd386f9f2f899...` / `73fa4df0cc1dbf6b...` |
| `plans/whole-unit-electrical/master-details.js` | Reconciled working-drawings loader (`E-02, E-03, E-06, E-07, E-08, E-10`) | — | `be490eabf9a89a0eaa2f505758b6d58fcafd44cf0c4fe988cb29807df67f8eda` |
| `content/data/whole-unit-electrical-master-data.json` | Canonical 20-space whole-unit electrical master data (`1–12` active, `13–20` eight spares, `0` attic HVAC, draft 5-can `R1–R5` + `P1` kitchen ceiling lights & 33″ sink base) | — | `88a351af5262b39fb61bdf7ec4523367e9f2d3b31f0623565887ac9dc60a908e` |

## Step 1 Space-by-Space Breaker Reconciliation Table (Spaces 1 to 20, Before vs After, Per File)

| Space | Before (`builder-en.html` on `main`, `whole-unit-elec-guide.js` ×2, `master-details.js`, `whole-unit-electrical-master-data.json`, `plans/whole-unit-electrical/SAVE-POINT.md`) | After (`builder-en.{html,pdf}`, `2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.{html,pdf}`, `whole-unit-elec-guide.js` ×2, `master-details.js`, `whole-unit-electrical-master-data.json`, `SAVE-POINT.md`) |
|---:|---|---|
| **1** | `builder-en`: East counter `E1 -> E2` (`50"` bore, LINE/LOAD); `guide.js` & `master-data`: East counter `20A` `12/2` `BRN120AFCS` (`BOTTOM-A`) | **`SA-A` Counter #1 (east):** `20A` Yellow `12/2`, `BRN120AFCS`, lower **north** side (`34"` run) -> `E1` (`10"` N) -> `E2` (`45"` N) at `42"` AFF `+t`, horizontal LINE-only GFCIs (one pass) |
| **2** | `builder-en`, `guide.js`, `master-data`: South & west counters via retired `JB-KIT-SOUTH` + `JB-KIT-WEST` (LINE/LOAD) | **`SA-B` Counter #2 (south & west):** `20A` Yellow `12/2 ×2`, `BRN120AFCS`, splits in panel (`Wago 221-413`): `2A` lower south `30"` row -> `S1, S2` (`42"` AFF `+t`); `2B` top north bundle unbroken -> West wall `W1, W2` (horizontal, stay near current West-wall spots, no height printed; `0` kitchen counter attic boxes) |
| **3** | `builder-en`, `guide.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-3`) | **`REF` Refrigerator:** `20A` Yellow `12/2`, `BRN120A1CS` (Dual-Function), lower **north** side (`24"` run) -> Haier `QJS15HYRFS` flush 1-gang plastic box (not recessed) at `12"` AFF near `78"` N (one pass) |
| **4** | `builder-en`, `guide.js`, `master-data`: **Refrigerator** (`20A` `12/2` `BRN120A1CS`, recessed box, bottom exit) | **`DW` Dishwasher (model OPEN):** `20A` Yellow `12/2`, `BRN120AFCS`, lower south `30"` row -> under-sink 2-gang (`78-1/2"–80"` W, aim `79"`, `15"` AFF) left `20A` GFCI on LINE only, separate neutral (one pass) |
| **5** | `builder-en`, `guide.js`, `master-data`: **Dishwasher** (`20A` `12/2` `BRN120AFCS` via retired `JB-KIT-SOUTH`) | **`GD` Disposal outlet (active now):** `15A` White `14/2`, `BRN115AFCS`, lower south `30"` row -> unswitched right under-sink `15A` GFCI on LINE only for future tenant disposal; no disposal or air switch installed (one pass) |
| **6** | `builder-en`, `guide.js`, `master-data`: **Garbage disposal** (`15A` `14/2` `BRN115AFCS` + `GD-AIR` air switch via retired `JB-KIT-SOUTH`) | **`RG` Gas range (decided `[RUL-20261214-B6]`):** `15A` White `14/2`, `BRN115AFCS` (AFCI breaker) + `15A` GFCI outlet in right base cabinet (`50"–64"` N, `12"–20"` AFF) for Viking `VGCC5304BSS` 4 ft cord; top north bundle unbroken; no box behind range (one pass) |
| **7** | `builder-en`, `guide.js`, `master-data`: **Gas range** (`15A` `14/2` `BRN115A1CS` Dual-Function, recessed box behind range via retired `JB-KIT-WEST`) | **`HD` Range hood:** `15A` White `14/2`, `BRN115AFCS` + `BRLWCS` handle lock-off, top north bundle unbroken -> Zephyr Savona `ZSA-E30AS` hardwired in existing hood box (`83"–86"` AFF, one pass) |
| **8** | `builder-en`, `guide.js`, `master-data`: **Range hood** (`15A` `14/2` `BRN115AFCS` via retired `JB-KIT-WEST`) | **`LT` Unit lights (all except bath & laundry closet):** `15A` White `14/2`, `BRN115AFCS`, top `~2-1/2"` from N -> **Kitchen Light Box** (`4-11/16"` metal, `29.0/42.0 cu in`) -> `SW-ENTRY` (2 plain dimmers -> draft `5× 4"` cans `R1–R5` + `P1` at `91-1/2"` W) + Dining, Living, Bedroom, Hallway `14/2` feeds spliced live now |
| **9** | `builder-en`, `guide.js`, `master-details.js`, `master-data`: **Lighting** (`15A` `14/2` `BRN115AFCS`) | **`ROOMS-A` Living + Bedroom outlets (promoted from 11, `[RUL-20261217-85]`):** `20A` Yellow `12/2`, `BRN120AFCS`, Living 3 (`LS-W, LS-E, LN-1`) + Bedroom 3 (`B1, B2, B3` reused south opening) horizontal outlets spliced in `JB-COMMON` (`32-5/8 / 42 cu in`) straight into Space 9 now (attic furnace removed entirely) |
| **10** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Living + Bedroom outlets** (`20A` `12/2`, capped/held) | **`ROOMS-B` Dining + Hallway outlets (promoted from 12, `[RUL-20261217-85]`):** `20A` Yellow `12/2`, `BRN120AFCS`, Dining 3 (`O-1, O-2, O-3`; `0` on Dining Subpanel wall) + Hallway `H1` (wall opposite bathroom) horizontal outlets spliced in `JB-COMMON` straight into Space 10 now (attic service outlet & attic light removed entirely) |
| **11** | `builder-en`, `guide.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-11`) | **`BATH` Bathroom devices only (promoted from 13, `[RUL-20261217-85]`):** `20A` Yellow `12/2`, `BR120` + wall GFCIs (`V1, T1, BSW, sconces, BLT, BFAN`; `H1` on 10), spliced in `JB-BATH` (`22-1/2 / 42 cu in`) straight into Space 11 now (one pass) |
| **12** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-12`) | **`LAUN` Laundry closet (promoted from 14, `[RUL-20261217-85]`):** `20A` Yellow `12/2`, `BRN120A1CS` (Dual-Function), LG `WKG101HVA` WashTower `20A` duplex at `18"` AFF back wall, spliced in `JB-LAUNDRY` (`13-1/2 / 30-1/4 cu in`, or unbroken) straight into Space 12 now (one pass) |
| **13** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Bathroom + Hallway `H1`** (`20A` `12/2` `BR120`, `25.31/42 cu in`) | **`SPARE-13` Open spare:** grouped at bottom (left 2-pole pair w/ 15 for future `240V` range via `1-1/4"` EMT Conduit B -> `JB-CONDUIT-B`; filler plate) |
| **14** | `builder-en`, `guide.js`, `master-data`: **Laundry** (`20A` `12/2` `BRN120A1CS`, `18"` AFF back wall, Stage 2 / held) | **`SPARE-14` Open spare:** grouped at bottom (right 2-pole pair w/ 16; filler plate) |
| **15** | `builder-en`, `guide.js`, `master-data`: **Attic furnace** (`20A` `12/2` by `NEXT`) | **`SPARE-15` Open spare:** grouped at bottom (left 2-pole pair w/ 13; filler plate) |
| **16** | `builder-en`, `guide.js`, `master-data`: **Attic service outlet** (`15A` `14/2` by `NEXT`) | **`SPARE-16` Open spare:** grouped at bottom (right 2-pole pair w/ 14; filler plate) |
| **17** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Dining outlets** (`20A` `12/2`, breaker `OPEN`, held) | **`SPARE-17` Open spare:** grouped at bottom (second left 2-pole pair w/ 19; filler plate) |
| **18** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-18`) | **`SPARE-18` Open spare:** grouped at bottom (second right 2-pole pair w/ 20; filler plate) |
| **19** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-19`) | **`SPARE-19` Open spare:** grouped at bottom (1 or 2 top `1-1/4"` EMT spares B & optional C; Conduits A & D retired) |
| **20** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-20`) | **`SPARE-20` Open spare:** grouped at bottom (`8` open spares `13–20` for up to four 2-pole breakers; `0` smoke/CO or low-voltage breakers) |

## Step 3 Author Spec-vs-Sheet Self-Review & Human Readability Summary

All 12 sheets (`E-01`–`E-12`, Portrait Letter `12` pages exact, `<= 1001px < 1002px`, `0` SVG text collisions) and both interactive plan surfaces (`/plans/whole-unit-electrical/` and `/plans/dining-subpanel/` at `1440×900` desktop and `390×844` mobile, `0px` horizontal overflow, `0` JS errors) were visually inspected as rendered PNGs against `electrical/SPEC.md` (lines 3–64 & 135–151), `kitchen/SPEC.md` (lines 216–227), the Kitchen Recessed Lighting & Sink Pendant Plan (`1rsZ8TJHLkePuQI7BRAvS0iv938tJ0Xk3PruGsMZnZ5I`), and `unit4-d34.5` (attic spine & old-panel circuit retirement). Full row-by-row self-review table is recorded in `plans/whole-unit-electrical/SAVE-POINT.md` §4. Superseded packets `u4-packet-e-4-{en,es}` and `2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN` are marked `history: true` (`pin: false`) across `electrical`, `hallway`, `bedroom`, `living-dining`, and `paint-floors`, replaced by `2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN` (`12` pages). Spanish editions remain untouched on hold per owner `2026-12-17` directive.

---

# SAVE POINT · Unit 4 Whole-Unit Electrical Master Sheets · Rev R14 (EN + ES Published) & Legacy Panel View · 10 Dec 2026

Date (`date -u`): `2026-12-10T16:00:00Z` (`2026-12-10` PT · Published `Rev R14` EN + ES 12-sheet Builder Plan on `main`, bead `unit4-jbo`).

* **Active Published Builder Plan (`Rev R14`, 12 Sheets `E-01`–`E-12`):** `documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_{EN,ES}.html` and `wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_{EN,ES}.pdf` (`#doc:2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN` / `_ES`, packet key `whole-unit-electrical-master-r9` in `content/packets.json` and pinned Builder Plan in `content/pages/electrical/documents.json`).
* **Legacy `Rev R9` Preserved on Disk for Backwards Compatibility:** `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.html` and `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.pdf` remain untouched on disk (unpinned / `history: true` in `documents.json`) so `tools/panel_view.py`, `tests/test_panel_view.py`, `tests/test_unit4_feature_health.py`, and existing `#doc:2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN` bookmarks continue resolving without 404s.
* **Evidence State (`verification-before-completion`):** **`published` (Tisa publish go given `2026-12-10`)** — English `v3` source passed three-role Consumer Gemini review (Records, Electrical Build, Reader) and `§6.3` fix pass; rebuilt on MacBook Pro via plain headless Google Chrome (`12` pages exact, zero spill); lockstep 100% single-language Spanish counterpart (`_ES`) generated, printed via plain headless Google Chrome (`12` pages exact), visually inspected across all `12/12` 110-DPI PNG pages (`0` overlaps/clipping), and verified by `tools/check_print_sheets.py` (`0` prose/symbol/airlock findings beyond 13 `CEC`/`SFEC` code section decimals in both `_EN` and `_ES`).

## R14.0 Review-Start Presentation & Three-Role Review Receipts (`plan-producer` §6.2 & §6.3)

* **Review-Start Owner Presentation (`§6.2(a)`):**
  * **Surface Opened:** Consumer Gemini inline PDF preview chip + Canvas live HTML & Save-Point panes (`2026-12-10T05:53:30-08:00`, America/Los_Angeles).
  * **Phone-Openable Staged Drive Folder & PDF Link:** [Review inputs for Gemini › 2026-12-10-u4-electrical-master-r14-v2](https://drive.google.com/drive/folders/16LYIOZIOlPCkrHKUfydt3n5Zt1rlqfrJ) · [Review-Start Staged PDF](https://drive.google.com/file/d/1TqSWm3G7JR2tVUTyR5JnxJHbQdqEq0v-/view?usp=drivesdk) (pre-fix candidate `dc472dc99d2764fa` HTML / `7b5fd91278f2705a` PDF; `0` candidate bytes modified during review); post-fix `v3` bundle staged in `2026-12-10-u4-electrical-master-r14-v3-publish` (`18Pa08Zx6kor-vWDKwQ4mJkId6fUdVv2S`).
* **Three Isolated Review Runs Completed (`2026-12-10T05:53–06:08-08:00`) & `§6.3` Fix Pass Applied in `v3` (`7536e067cee4d8c3`):**
  1. **Role 1 — Records, Rulings, Hashes & Airlock Gate Review (`SPECIALIST-PACK: none`, `PASS WITH FIXES` -> all 4 Blocking + 4 Non-blocking items closed):** Verified `0` hard airlock leaks across all 10 regex categories, `0` non-code findings in `tools/check_print_sheets.py`, and `9/9` OPEN choices. Closed retired/changelog prose on `E-01`/`E-03`/`E-08`/`E-10`, linked all co-listed devices on `E-11`, added `T1` rough-in status note (`[RUL-20261208-04]`), and aligned `"model not chosen yet"` on `KIT-MAIN` & `BLT`.
  2. **Role 2 — Electrical Build, OEM Manual & SF/CA Code Review (`trade-electrical` `2026-12-09-r14` + 22 OEM PDFs, no `SAVE-POINT.md`, `PASS WITH FIXES` -> all 3 Blocking + 5 Non-blocking items closed):** Verified `1–20` breaker schedule, `scaleX == scaleY` across every SVG, and `13/13` `CEC 314.16(B)` box fills (`2025 CEC 314.16(B)(5)` `>4` EGC `+1/4` rule). Closed Eaton `BRN...` coiled white pigtail-neutral wiring (`E-03`, `E-11`, `E-12`), `2025 CEC 406.9(C)` `0″–96″` × `36″` prohibited tub zone and `6″–13″ N × 48″ AFF` green `V1` safe zone (`E-09`), `22/22` direct OEM manual PDF links (`E-11`), `E-02` `Circuit 8` vs `Conduit D` alignment, `E-04` `E2` `32″–52″ N`, `E-06`/`E-12` `1″ EMT` + `4-11/16″` covered metal range-wall box, `E-09` `1 1/2″+` (`18+ cu in`) `4″` round plastic sconce box depth, and `E-12` `MSB1G` (`18 1/2 cu in` single-cable ends) vs `20–22+ cu in` feed-through boxes.
  3. **Role 3 — Human-First Reader & Builder Usability Review (`SPECIALIST-PACK: none`, `plan-producer` + `builder-drawings` + `unit4-ux-ui-and-usability`, no `SAVE-POINT.md`, `FAIL` on `v2` -> every sheet Blocking & Non-blocking item closed in `v3`):** Resolved all SVG line-over-text touches, added explicit tape corners/subfloor `+3/4″` heights/baseboard `+2″` trim-band rules, `Bath plan locator` (`BSW`, `BLT`, `BFAN`), and spelled-out Wago/box terms across `E-01`–`E-12`.

## R14.1 Final Published Files & SHA-256 Manifest (`Rev R14`)

* **Notice update (`unit4-3d4`):** Updated the 1-page read-first notice sheet (`#R15-NOTICE`, EN in `_EN.html`, ES in `_ES.html`) at the front of the whole-unit electrical master sheets to plain plan names, added the Conduit C knockout seal sentence, and rebuilt `wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_{EN,ES}.pdf` (`13` pages; sheets `E-01`–`E-12` unchanged; master sheets already carry current breaker numbers, unlike the two older plans).

| File | Role | Sheets / Pages | Bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| `documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html` | Self-contained English static HTML + programmatic equal-scale inline SVG source | 13 sheets (`R15-NOTICE`, `E-01`–`E-12`) | `176,438` | `e5884b0f97cbe76fbc0936653458cf05cd13d8d74289526bc7e6f228ebd1ddf7` |
| `documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.html` | Lockstep 100% single-language Spanish static HTML + equal-scale inline SVG source | 13 sheets (`R15-NOTICE`, `E-01`–`E-12`) | `176,995` | `ec4c5309a722f100082346e5c0c708ed46cafd35e6d639dee53712d3dc5e9ebb` |
| `wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.pdf` | Plain-Chrome Portrait Letter English Builder Plan PDF (`1` sheet = `1` page exact; notice + `E-01`–`E-12`) | 13 pages | `10,030,136` | `8f234ea6a57f761cee9a82b4870c42e57d2399614015c901c06c11f9ade41f28` |
| `wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.pdf` | Plain-Chrome Portrait Letter Spanish Builder Plan PDF (`1` sheet = `1` page exact; notice + `E-01`–`E-12`) | 13 pages | `10,366,434` | `2b4b87637071c6fa407ab5970f6be1cca4e7de1ed64410f0dfa08e32ac008825` |
| `documents/electrical/src/build_electrical_master_r14_v3.py` | Python 3 stdlib generator for `_EN.html` | — | `138,793` | `535eb7abcec361f0e379fa03476b845a1d6ae8056ce8ad31cf7f1faf53e39db0` |
| `documents/electrical/src/build_electrical_master_r14_es.py` | Lockstep Spanish generator deriving `_ES.html` from `_EN.html` | — | — | `7a1cd3d38cb7534038264c71ea6af92ee7f8cc43478aec571a18313760c23de0` |

### How to Rebuild `Rev R14` HTML & PDFs (Plain Python 3 + Plain Google Chrome Only)

1. **Edit directly or regenerate HTML:**
   * English generator: `python3 documents/electrical/src/build_electrical_master_r14_v3.py` (or edit `documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html` directly).
   * Spanish generator: `python3 documents/electrical/src/build_electrical_master_r14_es.py` (reads `_EN.html` and writes `documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.html`).
2. **Rebuild PDFs with plain headless Google Chrome (zero special build tools):**
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.pdf documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=wiki-pdfs/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.pdf documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.html
   ```
3. **Check sheet purity & recompile wiki shell:**
   ```bash
   python3 tools/check_print_sheets.py documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.html
   python3 tools/build.py
   ```

## R14.2 Locked Decisions Applied in `Rev R14` (from `electrical/SPEC.md` R13/R14.1 & `CURRENT-DECISIONS.md` through 10 Dec 2026)

| Governing Fact | Source Receipt |
| --- | --- |
| **Dining Subpanel (`Eaton BRP20L125G`) renumbered 1 to 20 with no gaps + Dec 9 swap of Breakers 2 & 3:** `1` Counter #1 (east `E1` `8″ N [4″–12″]`, `E2` `45″ N [32″–52″]`), `2` Counter #2 (south `S1, S2` on `2A` + west `W1, W2` on `2B`, split inside panel via `Wago 221-413`), `3` Refrigerator (`Haier QJS15HYRFS`, flush 1-gang box at `12″` AFF near `76″` N), `4` Dishwasher (model not chosen yet), `5` Disposal (OPEN Option A air button / Option B none), `6` Gas Range (`Viking VGCC5304BSS`, outlet inside right base cabinet `50″–64″` N, zero box behind range; protection OPEN), `7` Range Hood (`Zephyr Savona ZSA-E30AS`, hardwired + `BRLWCS` handle lock-off), `8` Unit Lights (kitchen active Stage 1; Dining, Living, Bedroom, Hallway join attic light box in Stage 2), `9` Attic Furnace (HVAC contractor), `10` Attic Service Outlet (OPEN: HVAC contractor vs our crew), `11` Living (3) + Bedroom (3) horizontal outlets, `12` Dining (3, zero on subpanel wall) + Hallway `H1` (wall facing Bath), `13` Bathroom devices only (`BR120` + wall GFCIs at `V1` and `T1`), `14` Laundry Closet `LG WKG101HVA` duplex at `18″` AFF (`18 3/4″` subfloor) back east wall, `15–20` six open spares grouped at bottom (`3×` 2-pole pairs). Owned `BRN...` AFCI/DF breakers land their coiled white pigtails on the isolated subpanel neutral bar. | `[RUL-20261207-08, -09, -15, -18, -19, -32..41]`, `[RUL-20261208-04, -05, -07, -08, -11, -13..24, -27]`, Tisa 2026-12-09 (swap 2 & 3; range outlet in right base); Eaton `MZ003008EN` p. 8 (`BRN` pigtail wiring) |
| **Four empty EMT conduits (`A, B, C, D`), each ending in its own bonded metal box on a backer board above the panel:** Top south-to-north: `9 & 10` (`1″` from S), Conduit `C` (`1 1/4″` EMT, `2 5/8″` from S to `JB-CONDUIT-C` `6×6×4` `144 cu in`, mounted higher), Conduit `B` (`1 1/4″` EMT, center to `JB-CONDUIT-B` `6×6×4` `144 cu in` for future `240 V` range stranded THHN, paired with `1″` EMT wall drop to covered `4-11/16″` metal box at `41″` N), Circuit `8` (`2 1/2″` from N routing into `Kitchen Light Box` `4-11/16″` `42 cu in`), Conduit `D` (`1″` EMT, `1 1/4″` from N to `JB-CONDUIT-D` `4-11/16″` `42 cu in`), `2B+6+7` bundle (`1″` from N, beside north stud). South side: Conduit `A` (`1″` EMT, `2 5/8″` below top, `1 1/4″`-to-`1″` reducing washers, `1 3/8″` hole in south stud, `90°` elbow up to `JB-CONDUIT-A` `4-11/16″` + `1 1/2″` ring `71 1/2 cu in`). | `[RUL-20261208-10]`, Tisa 2026-12-09 (4 conduits, each to its own metal box, panel knockout layout from Eaton `CA08100002E` p. 33) |
| **Two-stage separation (zero permit/inspection wording on sheets):** Stage 2 room cables (`11, 12` to `JB-COMMON` `32 5/8` of `42 cu in`; `13` to `JB-BATH` `22 1/2` of `42 cu in`; `14` to `JB-LAUNDRY` `13 1/2` of `30 1/4 cu in`) are pulled in Romex now, individually capped with `Wago 221-412`, and labelled; nothing for `11–14` connects to the subpanel now. Later, Romex links run to `JB-CONDUIT-A` (`41 1/16` of `71 1/2 cu in`) and splice to `#12 THHN` (`4` hots, `4` whites, `1` green `#12` EGC) down Conduit `A`. Non-kitchen room lights join `Kitchen Light Box` (`29` of `42 cu in`, bridged `2× 221-415` per bus) later without conduit. | `[RUL-20261208-08, -10]`, Tisa 2026-12-09 |
| **Box material split & retired attic boxes:** Every new wall/ceiling device box is plastic (`20–22+ cu in` for feed-throughs/GFCIs; `MSB1G` `18 1/2 cu in` on 1-cable ends only; `1 1/2″+` deep `4″` round sconce boxes); every attic/conduit junction box (+ future `240 V` range wall box) is bonded metal (`#10-32` green ground screw + pigtail). Retired boxes `JB-KIT-SOUTH`, `JB-KIT-WEST`, and `JB-SMOKE-LT` and retired outlet `D5` are omitted completely from all sheets (`plan-producer` §4). | `[RUL-20261208-21, -22]`, Tisa 2026-12-09 |
| **Active Holds & Floor Datums Preserved:** (1) `80 A` (`#4 AWG Cu` in `1″` EMT) north-side feeder notches & wall closure ON HOLD (`6hvRcQ4XC9mr56g7`); Kitchen East `13″–27 1/2″` N × `53″–77″` AFF red no-screw zone + `1/16″` steel plates above `77″`; (2) Stage 2 disconnected from subpanel now; (3) Door 4 landing `24″×36″` hatch ceiling-cut HOLD (`6j3RvWmJ329qPCc7`). Kitchen & Laundry add `+t (~3/4″)` off bare subfloor; Bathroom reads off laid tile; Stage 2 closed-plaster trim bands measure `2″` up from existing `9 1/2″` baseboard top (`no +t`). | `[RUL-20261202-02, -03]`, `electrical/SPEC.md` |

## R14.3 Open Owner Choices in `Rev R14` (Both Options Instructed per `[RUL-20261209-14]`; None Blocks Rough-In)

1. **Circuit 5 Disposal:** Option A air push button (`InSinkErator Badger` + `SinkTop STS`, `1 1/4″` hole at templating) vs Option B no disposal (`14/2` and right under-sink `15 A` GFCI run now either way). Recommended: Option A.
2. **Circuit 6 Gas Range Protection (`Viking VGCC5304BSS`):** Option A `15 A` GFCI outlet in right base cabinet + `15 A` AFCI breaker vs Option B plain `15 A` tamper-resistant outlet + `15 A` Dual-Function AFCI/GFCI breaker. Recommended: Option A (per Viking manual).
3. **Circuit 8 Kitchen Dimmers, Main Light & Sink Pendant:** Two plain wall dimmers, main ceiling fixture, and single sink pendant (`87″` W of SE, `13″` out, `68″` shade bottom; models not chosen yet). Recommended: plain slider LED+ dimmers and ~`9″` milk-glass stem pendant.
4. **Circuit 4 Dishwasher Model:** `24″` finished-front dishwasher (`model not chosen yet`; `20 A` `12/2` and left under-sink `20 A` GFCI rough in now).
5. **Kitchen North & Step Walls:** Settle with hired electrician whether fixed cabinets exempt those wall segments or require an added counter/wall receptacle on Circuit 1 or 2 before drywall.
6. **Circuit 10 Attic Service Outlet:** Option A HVAC contractor installs vs Option B our crew runs `12/2` GFCI (attic light is contractors'). Recommended: Option A.
7. **Circuit 8 Non-Kitchen Room Switches & Hallway Switching:** Plain room dimmers vs switches in Dining/Living/Bedroom; Hallway Option A two switches (`36 ft` White `14/3` traveler + neutral at both boxes) vs Option B single switch by Front Door 4 (`14/2` only). Recommended: plain room dimmers; Hallway Option A.
8. **Circuit 13 Bathroom `T1` Plate Orientation & `V1` Tub-Zone Shift:** `T1` (rough-in leg already in wall per `[RUL-20261208-04]`) Option A horizontal at `13″` AFF (`15/16″` clear above base bead) vs Option B vertical at `14″` AFF (`1 1/16″` clear); confirm shifting `V1` from legacy `24 1/2″` N into the `6″–13″` N (`10″` N target) × `48″` AFF green safe zone outside the `0″–96″` `2025 CEC 406.9(C)` `36″` tub zone (`20″–56″` N) and clear of `B19` (`14 7/8″–30 5/8″` N, `50″` AFF bottom) and the `43″` wainscot cap. Recommended: `T1` Option A; `V1` at `10″` N × `48″` AFF.
9. **Bedroom Closet Low-Voltage Cable & Old Hallway Switch-Height Box:** Closet low-voltage cable purpose/termination (recommended: coil labelled spare to attic before closing closet ceiling); old hallway switch-height box facing Bath (recommended: hold until #7 is decided, then test dead and patch over if unused).

## R14.4 Cross-Spec Notes Flagged for Follow-Up

* `bathroom/SPEC.md` and `UNIT4-OEM-MANUALS-INDEX.md` still contain older lines referencing metal octagon sconce boxes and `V1` at `24 1/2″` N × `48″` AFF; `E-09` specifies `1 1/2″+` deep `4″` round plastic sconce boxes (`18+ cu in`) per `[RUL-20261208-21]` and places `V1` in the `6″–13″` N × `48″` AFF safe zone outside `2025 CEC 406.9(C)`.
* Legacy `content/data/whole-unit-electrical-master-data.json`, `tools/panel_view.py` (`RevR9` markers below), and `documents/electrical/packets/e-1..e-6` remain bound to the superseded `RevR9` HTML files below so `tests/test_panel_view.py` and old bookmarks continue passing without breakage.

---

# Legacy Save Point Record (`Rev R9 / R12` · `tools/panel_view.py` Marker & Packet Contract)

Date (`date -u`): `2026-12-08T07:50:00Z` (`2026-12-07` PT · Historical `Rev R9 / R12` `tools/panel_view.py` save point preserved for legacy `2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.html`). The commit is the one that contains this file:
`git log -1 --format=%h -- documents/electrical/SAVE-POINT.md`.

The edition is complete: every sheet has its HTML source and its PDF. What the owner has decided is printed as accepted
with its row in the owner rulings file. What is not decided is printed as open, with one recommendation, and the drawings
are drawn to that recommendation and say so. A later editor builds on this.

## 1. Locked (printed as accepted)

| What | Owner row |
|---|---|
| Two room receptacle circuits: space 17 for the new dining room receptacles (zero outlets on the Dining Subpanel wall [RUL-20261207-15]), space 10 for the bedroom, hallway and living room. The Dining Subpanel schedule is 14 circuits (12 owner-scope, 2 by NEXT) and 6 spares (3, 11, 12, 18, 19, 20). | RUL-20261206-21, RUL-20261207-15, RUL-20261207-18, RUL-20261207-19 |
| Only two dedicated 20 A yellow 12/2 kitchen countertop receptacle circuits: space 1 for the east counter (E1 -> E2) and space 2 for the south and west counters (splitting in JB-KIT-SOUTH [34.44 / 42 cu in] to S1 -> S2 and JB-KIT-WEST -> W1 -> W2). Space 3 is a spare. | RUL-20261207-19 |
| Zero smoke-alarm or low-voltage planned breakers in the Dining Subpanel: space 12 is a spare, existing smoke detector wiring is reused with a 10-year battery alarm, BED-CL-LV takes 0 panel spaces, and 6 attic 4-11/16 in junction boxes are locked (JB-SMOKE-LT retired). | RUL-20261207-09, RUL-20261207-18 |
| Laundry closet #14 WashTower receptacle settled at 18 in AFF all the way in the back. | RUL-20261207-08 |
| The ten new room outlets in closed walls get Romex fished into old-work boxes. No empty tube in any wall. | RUL-20261206-21 |
| That Romex is pulled to the attic junction box now and left unconnected: no splices made up in that box, nothing landed at the breaker, ends capped and tagged. Nothing is connected or energized. | RUL-20261206-22 |
| More than one spare conduit to the spare breaker spaces of the Dining Subpanel. Metal conduit, no smurf tube (ENT) in a wall or the attic. | RUL-20261206-22, RUL-20261206-23, RUL-20261206-12 |
| Kitchen entry: two dimmers in a 2-gang box, one for the main ceiling light and one for the sink pendants. | RUL-20261206-24 |
| No under-cabinet lighting. | RUL-20261206-25 |
| Wiring is NM cable (Romex) for every circuit. | RUL-20261204-31 |
| One lighting circuit (9) for everything except the bathroom; laundry receptacle on its own circuit (14, 18 in AFF in back); space 12 is a spare (RUL-20261204-13 superseded by RUL-20261207-09, -18); the laundry closet light stays on its old circuit; the panel has one name, Dining Subpanel. | RUL-20261204-11, -12, -14, -26; RUL-20261207-08, -09, -18 |

Hold 1 ("no wire pull yet for the room receptacle circuits") is printed exactly as it was. The owner's later dated
sentence is printed beside it. The two read against each other; see open item 4.

## 2. Open (printed as "OPEN: recommended ...; not yet accepted")

All nine remaining open items are in one Open items block (master set sheet E-02A, sheet 4 of 5; Dining Subpanel plan sheet DS-04) and at the
place each applies (former item 7, the 18 in laundry receptacle check, was settled by RUL-20261207-08).

1. OPEN: recommended two 1-1/4 in. EMT for the spare conduits, sized by the electrician; not yet accepted. *Where it shows: sheet 1, Top 9 and 10; this sheet; sheet 5, step 9.*
2. OPEN: recommended the cable entry pairs and order drawn on sheet 1; not yet accepted. Settled by photographing the can (field steps 1 to 4). *Where it shows: sheet 1 drawing; sheet 2 column “Enters by”.*
3. OPEN: recommended one marked position for the room receptacle junction box on the attic spine, with the dining junction box at or beside it, before any Romex is cut to length; not yet accepted. Two positions are on file. *Where it shows: this sheet; attic view, phase 2.*
4. OPEN: recommended that hold 1 be reworded to hold the connecting only, since the owner now has the wire pulled to the box; not yet accepted. Hold 1 is printed unchanged. *Where it shows: Holds, sheet 3.*
5. OPEN: recommended the same arc-fault breaker type as space 10 for space 17; not yet accepted. No breaker for space 17 is on the materials record. *Where it shows: sheet 2 (DS-02, E-02A sheet 2) and E-02, space 17 breaker cell; E-02 materials list; panel drawing ("breaker OPEN").*
6. OPEN: recommended both sink pendants on one of the two kitchen entry dimmers, as drawn; not yet accepted. Her words say “pendant light”. *Where it shows: E-03 (north wall drawing and step 3), the four E-06A sheets, KE-04.*
7. OPEN: recommended re-feeding the existing outlets L1, L3, L4 on circuit 10 and D1, D4 on circuit 17; not yet accepted. Circuit 10 is scheduled for its eight new outlets (B1 to B5, H1, L2, L5; spec lines 54, 100, 135); re-feed of existing devices is unresolved (spec lines 41, 99). *Where it shows: sheet 2 spaces 10 and 17; DS-03 / E-02A sheet 3; E-01; E-04; E-04A; E-06A-routes and -branches; electrical page.*
8. OPEN: recommended circuit 9 runs first to a lighting junction box on the attic spine; not yet accepted. The route of record is the spec's scheduled route: space 9 by the east riser to SW-ENTRY and JB-KIT-LIGHT (spec lines 28, 53, 132). Spec line 171 calls the shared lighting junction a design target not yet reconciled into the schedule. E-06A is drawn to the recommendation and says so; E-03 and KE-04 draw the scheduled route and print the OPEN line. *Where it shows: sheet 2 space 9; E-03; E-06A (all four); KE-04.*
9. OPEN: recommended up to three attic boxes beyond the six locked ones (the lighting, dining and living junctions); not yet accepted. Six are locked (JB-SMOKE-LT retired per RUL-20261207-09); materials lists count six. *Where it shows: E-06; E-06A-routes and -branches.*

Also on hold, unchanged: the 80 A feeder from the existing panel (side, knockout and wall notches not chosen; no cutting
and no wall closure until the feeder check clears).

The size of the spare conduits is the electrician's sizing. The owner asked for more than one conduit; she has not
confirmed a count above one or a size.

## 3. The files

| Document | HTML source | HTML sha256 | PDF (derived) | Pages | PDF sha256 |
|---|---|---|---|---|---|
| Whole-unit electrical master set (EN) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | `fa7dc1c15bfca409da7ebb88e4d1dd657fd23671b9d86d52e147b63216840067` | `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf` | 16 | `99a7c0b82adf1d7f52d9db61549810a4df8798d0fadcda9ed98ebd5a3ce5028a` |
| Dining Subpanel plan (EN) | `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html` | `3711406e62d7c6df40071a896c48a5bb469d53a5259137413300641129b6be64` | `wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf`<br>`documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf` | 7 | `10dc3eacc4949d8368163625923812de2dd98ab218a78f6c0018aac16414810d` |
| Kitchen walk-in electrical playbook (EN) | `documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.html` | `c50145cdd1a54cd62ae5573c1393c54fd918cfe7616c420304ff41a1cefabd39` | `wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf`<br>`documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf` | 5 | `03f1395d5781a0c01225d083e3e9dd384246d246a34c1c30e84ad12bafd74b81` |
| Whole-unit electrical master set (ES) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | `5e701a6891f4881f13650aee8011058856c17bc61a41c285cab9e8b7779a3b98` | `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf` | 16 | `ffd85735036cc9bc9dd3f6a9320a00b018d43c8bbc361028ea1c41acd4ff1324` |
| Dining Subpanel plan (ES) | `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.html` | `91bae8ac153558bfb56e1cd454a044c5f86e80eb484a4940ee2eb3db41871e07` | `wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.pdf`<br>`documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.pdf` | 7 | `ccf949ebf42cfee14b41eabb19dcec8c332ac0055bcf4bfecde003a3074b6942` |
| Kitchen walk-in electrical playbook (ES) | `documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.html` | `9284fc5f4338b1ee8a85699cc6102ccdaae0731e46d5a29f8f101e1f431666f9` | `wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf`<br>`documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf` | 5 | `9ca0cb7a7ed908a517ecf9c25d25dd4abe20a49de0a1906339e0ccf452a30718` |

A rebuilt PDF has a new sha256 every time (the file carries its creation time). Compare page counts and look at the pages.

Each HTML prints on its own: drawings are inline, and no picture, font or script is loaded from another file. Nothing has
to travel with an HTML file.

Standalone copies of the two panel drawings (same drawings as inside the HTML, for use elsewhere):

- `documents/electrical/panel-view/Dining-Subpanel_cable-entries_EN.svg` · `9f49c0fdf1d05582`
- `documents/electrical/panel-view/Dining-Subpanel_cable-entries_ES.svg` · `92bd22afc6754c31`
- `documents/electrical/panel-view/Dining-Subpanel_panel-front_EN.svg` · `0d6f2454037e3edf`
- `documents/electrical/panel-view/Dining-Subpanel_panel-front_ES.svg` · `d69d89c3a2ec37c1`

Other sources: `content/data/whole-unit-electrical-master-data.json` (the one panel schedule), `tools/panel_view.py`
(generator and check), `tools/panel_view_pdf.py` (PDF build), `tests/test_panel_view.py` (tests).
Page previews (PNG, one per sheet, EN and ES): `.field-review/panel-view-r1/`. They are evidence, not needed to rebuild.

## 4. How to change this plan

Written for someone with a text editor and Google Chrome, and nothing else.

**The rule.** The master data and the generator are the source for the panel sheets. Everything between a pair of
markers `<!-- PANEL-VIEW:BEGIN name -->` and `<!-- PANEL-VIEW:END name -->` in an HTML file is written by
`tools/panel_view.py` and is replaced the next time it runs. Everything outside those markers is hand-written and is
edited directly in the HTML.

A direct edit inside a generated block, or to a generated SVG file, is allowed for a quick correction. It must then be
listed at the bottom of this file under "Hand edits not yet in the data", because the next generator run drops it.

| To change | Edit this | Then |
|---|---|---|
| A breaker row (name, amps, breaker, cable, status, where the cable goes) | `content/data/whole-unit-electrical-master-data.json`, list `subpanel_schedule_20_spaces`, the row with that `space` number. Printed fields: `name`, `short_label`, `panel_label`, `breaker_plain`, `breaker_short`, `goes_next` (each of these holds the English under `en` and the Spanish under `es`; change both), `amps`, `eaton_breaker_sku`, `cable`, `cable_short`, `status`, and `knockout` (the `id` of a cable entry, such as `TOP-G`; the entries list gives it its printed name, such as "Top 7"). | Run the generator, then rebuild the PDFs. |
| A cable entry (which knockout, which pair of circuits, the order) | Same file, `key_landmarks_in` → `dining_subpanel` → `panel_view` → `entries` (`id`, `order`, `spaces`, `crew_name` with `en` and `es`, `toward`). A circuit moves to another entry by changing its row's `knockout` and both entries' `spaces`. | Same. |
| An open item | Same place, `open_items`. Each has `en` and `es` and must start "OPEN: recommended" (Spanish: "ABIERTO: se recomienda"). When the owner decides one, remove it there and add the decision with its row to `settled_owner_notes`. | Same. |
| The spare conduit label | Same place, `entries`, the entry with `id` `TOP-RACEWAY`. | Same. |
| A field step | Same place, `field_steps`. | Same. |
| A heading or fixed sentence on the five panel sheets | `tools/panel_view.py`, the `NOTES` table (one block of English, one of Spanish) and `SHEET_TITLES`. | Same. |
| Anything on the other sheets (E-01 to E-06, E-04A, the four E-06A sheets, DS-06, DS-07, the kitchen playbook) | The HTML file itself, English and Spanish files both. | Rebuild the PDFs. |

**Where the Spanish lives.** For the panel sheets: beside the English in the master data (`es` next to `en`) and in the
Spanish block of `NOTES` in `tools/panel_view.py`. For the hand-written sheets: in the `_ES.html` file. Spanish and
Russian text is agent-written and has not been read by a native speaker.

**Commands, from the repo root.**

1. Regenerate the panel sheets and drawings from the data (Python 3, no extra packages):
   `python3 tools/panel_view.py build`
2. Check that every panel view agrees with the schedule (same):
   `python3 tools/panel_view.py check`
3. Rebuild every PDF (Python 3 and Google Chrome, nothing else):
   `python3 tools/panel_view_pdf.py`
   It prints the page count of each PDF and says so if a sheet has grown past its page.
4. Rebuild the wiki shell (`index.html`; never edit that file by hand):
   `python3 tools/build.py`

**With no Python at all.** Edit the HTML, then for each file either run

`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --print-to-pdf=OUT.pdf FILE.html`

or open the HTML in Chrome, choose Print, Save as PDF, with "Headers and footers" off and "Background graphics" on. The
paper size (letter, landscape) and margins are set inside each HTML, so no print setting has to be chosen. Save the PDF
over every path listed for that document in the table in section 3 (some documents keep two copies). Then list the edit
under "Hand edits not yet in the data" if it was inside a generated block.

**If a sheet runs onto a second page** after an edit, the page count goes up by one. Shorten the text on that sheet.

The Playwright script `.field-review/panel-view-r1/render.py` is the author's checking route (it measures whether each
sheet fits, measures text sizes and takes the PNG previews). It is not needed to rebuild anything.

## 5. Checks run at this save point, with results

| Check | Result |
|---|---|
| `python3 tools/panel_view.py check` | PASS. 14 circuits (12 settled owner-scope, 2 by NEXT) and 6 spares (3, 11, 12, 18, 19, 20). 12 generated blocks and 4 drawings match the schedule. |
| Same check with one amp cell changed in the Dining Subpanel plan | FAIL, as it should: "block 'ds-panel' differs from the schedule" |
| Same check with a wrong circuit count sentence added to the electrical page | FAIL, as it should: the count is compared with the schedule |
| Same check with one label changed in a drawing file | FAIL, as it should: "drawing differs from the schedule" |
| `python3 tests/test_panel_view.py` | 5 of 5 ok (stale-claim test now also covers a 38 in laundry height printed without OPEN) |
| Re-check after the 2026-12-06 cross-family review (PR 19 findings 2 to 5) | `panel_view.py check` PASS; page counts unchanged (16, 7, 5 in EN and ES); every changed page rendered at 110 dpi and looked at in EN and ES; no text runs past a footer or off a page (PyMuPDF bounding-box check). The schedule table prints at 8 pt (was 8.2 pt) with tighter rows so the longer cells still fit one page |
| `python3 tools/fast_preflight.py` | ok true, 29 script files checked |
| Airlock on the master data (`renovation_accounting.py validate-airlock`) | exit 0, airlock verified |
| Page counts, Chrome-only route and Playwright route | the same on both: master set 16, Dining Subpanel plan 7, kitchen playbook 5, in English and Spanish. Paper 11 by 8.5 in. on every page. |
| Each sheet fits its page (measured in print layout) | all 16 + 7 + 5 sheets fit, English and Spanish |
| The two interactive plans load their data (headless Chrome, both plans opened, the nine field steps and the spare conduit text read back) | loaded |
| Text size | no text under 8 pt on the five panel sheets (E-02A), DS-01 to DS-05, E-04A and the four E-06A sheets |
| Pages opened and looked at by the author | all 16 master sheets and all 7 Dining Subpanel sheets in English; in Spanish the panel drawing sheet, the open items sheet and the room-light sheet. After the review fixes: E-01, E-02, E-02A sheets 1, 2 and 4, E-03, E-04, E-04A, E-05, E-06, the four E-06A sheets, DS-02, DS-04, DS-06, DS-07 and KE-04, English and Spanish |

## 6. Not done at this save point

- **Text under 8 pt remains** in the drawings on master sheets E-01, E-02, E-03, E-04, E-05 and E-06, on DS-06 and DS-07,
  and on the five kitchen playbook sheets (smallest about 3.3 to 5.3 pt). The OPEN lines added inside the E-03 north wall
  drawing are at the same drawing scale; each is also printed at full size in the step list below it. These drawings are scaled down to fit and need a
  redraw; raising the type alone makes labels collide.
- **Source line.** The two panel drawings carry their own line under the drawing ("Source: model, not tape"). On every
  other sheet the line is in the sheet footer and covers all drawings on that sheet. It says model and project spec; no
  drawing in this edition was checked by tape.
- **Older drawings not redrawn.** E-04 and E-06 still draw one common attic box for the room receptacles; the schedule
  and the E-06A sheets give the dining room its own junction on circuit 17. E-05 and E-02 still carry the notes
  "split-ready" beside spare spaces. Two positions are on file for the room receptacle junction box; one has to be chosen
  and marked before any Romex is cut to length (open item 3).
- **No field fact about the installed can is on record:** space numbering, knockouts, bar positions, top plate width,
  whether that wall carries load. The field steps sheet collects them.
- **Code text was not opened** for this edition; code sections are cited as the specialist knows them. The manufacturer
  catalog pages for the panel were not opened.
- **Spanish diagrams.** DS-06, DS-07, E-03, E-04 and E-05 drawing labels are now in Spanish. Left in English on purpose:
  hold wording ("HOLD Side Notches & Wall Closure (PG&E / Breaker Check)", "80A FEEDER HOLD" in the DS-06 title,
  "HOLD 2" on E-02), product and code tokens (LINE, LOAD, GFCI, AFCI, DW, CL, AFF). E-01 still has "HATCH" and the legend
  header; E-02 still has "Sink LINE GFCIs".
- **Circuit 18 run tag.** The living room leg on E-06A-routes still carries the internal attribute `data-run="18"`; it
  prints as circuit 10 and is not visible.
- **The legacy generator** `tools/generate_official_electrical_modules_r5.py` is not run by the build and is not checked.

## 7. Proposed SPEC changes (not made here; the project spec changes by its own release route)

`electrical/SPEC.md` (sha256 starts 0c310f6da0fc when read):

| Line | Says now | Proposed |
|---|---|---|
| 14 | Hold 1 names "empty-ENT runs" and gives all ten drops to circuit 10 | Romex fished, no empty tube; D2 and D3 on circuit 17; add the owner's sentence of 2026-12-06 16:30 PT (RUL-20261206-21, -22) |
| 28 | Circuit 9: "Entry 3-Switch (3-gang)" with an under-cabinet leg | Two dimmers in a 2-gang box; main light and sink pendants (RUL-20261206-24, -25) |
| 53 | Schedule row 9 ends "Under-Cab" | Remove; two dimmers |
| 54 | Row 10 carries D2, D3 "split-ready to 17" | Row 10: bedroom, hallway, living room. Row 17: dining room receptacles, settled (RUL-20261206-21) |
| 73 | Task line names "empty ENT" | Romex fished into old-work boxes |
| 94 | "Approved boxes + empty ENT (smurf tube)" for non-kitchen outlets | Romex fished from the attic junction box; no ENT in a wall or the attic |
| 95 | "no smurf tube needed on open ceiling" | Keep the direct wiring; drop the smurf tube reference |
| 99 | Circuit 10 feeds the dining drops with a leg "split-ready" to spare 17 | Two circuits: 10 and 17 |
| 120 | Sequence step names non-kitchen boxes with empty ENT | Boxes and fished Romex, pulled to the junction box, not connected |
| 130 | JB-KIT-LIGHT branches "3-gang switch legs" including the east upper under-cabinet whip | Two switched cables: main light, sink pendants |
| 133 | JB-COMMON consolidates all of circuit 10 with a dining leg "split-ready" to spare 17 | Room receptacle box for circuit 10; dining junction on circuit 17 at or beside it; one position marked |
| 140, 149 | "Not changed" notes that still describe the old schedule and ten drops on circuit 10 | Bring in line with rows 10 and 17 |
| 168 | "empty spare raceway" to the subpanel | More than one spare conduit, metal (EMT); size open (recommended two 1-1/4 in.) |

Companions: `electrical/CURRENT.md` line 8 ("non-kitchen empty ENT"); `electrical/SPEC.es.md` lines 12, 32, 34 (ENT
vacío); `electrical/CHECKLIST.md` lines 28, 40 (empty ENT); `STATUS-NOW.md` line 37 (electrical holds text);
`hallway/SPEC.md` line 43 ("H1 outlet box & empty ENT").

## 8. Existing permit and inspection wording (left as it was; none added)

- Master set, E-04 hold bar: "HOLD 1: #10 and #17 room outlets — hold wire pulls pending inspection/release." and, in
  HOLD 2, "pending PG&E service and main/feeder breaker details."
- Dining Subpanel plan, DS-06: "HOLD Side Notches & Wall Closure (PG&E / Breaker Check)" and "close the wall before
  feeder sign-off."
- Dining Subpanel plan, DS-07: "ONLY after the main feeder is landed and inspected."
- Electrical page (`content/pages/electrical/en.md`, and the es and ru pages): "No wire pull for #10 or #17 before
  inspection." and "no wire pull before inspection."
- Kitchen playbook, sheet 5: "before feeder sign-off".
- Interactive plan guide strings and the master data carry the same hold sentences ("before rough inspection").
- `docs/FIELD-ELECTRICAL-GUIDE-HANDBOOK.md` line 25: "NO wire pull before SF DBI electrical rough-in inspection sign-off".

## 9. Packets (regrouping of the same sheets, staged)

Owner, 2026-12-06: "51 pages is a LOT. Package them into more manageable groupings". The Dining Subpanel plan and the
master sheets are also printed as six packets of one job each. A packet is a cover page, then whole sheets copied byte
for byte from the full-set HTML. Nothing on a sheet changes. The full sets in section 3 stay as they are until the owner
says to retire them.

Files: `documents/electrical/packets/`. Manifest: `documents/electrical/packets/packets.json` (each packet's key,
English and Spanish titles, who it is for, its sheet ids in order, its page counts). One-page index: `index-en.pdf`,
`index-es.pdf`.

| Packet | Title | Sheets | Pages EN | Pages ES | PDF |
|---|---|---|---|---|---|
| E-1 | Dining Subpanel | DS-01, DS-02, DS-05, DS-06, DS-07 | 6 | 6 | `e-1-en.pdf`, `e-1-es.pdf` |
| E-2 | Owner decisions and open items | DS-03, DS-04 | 3 | 3 | `e-2-en.pdf`, `e-2-es.pdf` |
| E-3 | Whole-unit overview | E-01, E-02, E-06 | 4 | 4 | `e-3-en.pdf`, `e-3-es.pdf` |
| E-4 | Room outlets and room lights | E-04, E-04A, E-06A, E-06A-routes, E-06A-branches | 6 | 6 | `e-4-en.pdf`, `e-4-es.pdf` |
| E-5 | Bathroom and laundry | E-05 | 2 | 2 | `e-5-en.pdf`, `e-5-es.pdf` |
| E-6 | Kitchen from the panel | E-03, E-06A-kitchen | 3 | 3 | `e-6-en.pdf`, `e-6-es.pdf` |
| Index | Whole-unit electrical · packets | (new page) | 1 | 1 | `index-en.pdf`, `index-es.pdf` |

Page counts include each packet's cover page: 24 pages in six packets, plus the index, against 28 pages in the three
full sets.

Not carried into a packet:
- The master set's own copy of the five Dining Subpanel sheets (E-02A, sheets 1 to 5). The same sheets print once, as
  DS-01 to DS-05 in E-1 and E-2. Compared line by line, the copies differ from the DS sheets only in their header and in
  one footer line each, which restates what the DS sheet already says (for example DS-05 already says to switch off the
  feeding breaker and test that the panel is dead before the cover comes off).
- The older Kitchen walk-in electrical playbook (KE-01 to KE-05). It is not regrouped and not changed by this job: its
  files equal the save-point branch. Whether the Kitchen electrical builder drawings supersede it is a recommendation
  not yet accepted by the owner; nothing on the playbook says so.

Each cover prints: what the packet is for; its sheets; the lines on those sheets that cite an owner ruling ("[RUL-...]")
and the "OPEN: recommended ...; not yet accepted" lines on those sheets, copied word for word, drawing (SVG) text
included (a sentence a drawing wraps over several lines is read as one); where the full list is
(DS-03 and DS-04, packet E-2); and which packet to open next. E-2's cover points to its own two sheets instead of
repeating them. The cover headings and "For" lines are new wording, in `tools/build_plan_packets.py` (`WORDS`) and
`packets.json`; their Spanish is agent-written and has not been read by a native speaker.

### Rebuild the packets

From the repo root, after the full sets are rebuilt (section 4):

`python3 tools/build_plan_packets.py documents/electrical/packets/packets.json`

It writes every packet HTML and the index, prints each PDF with Chrome, writes the page counts into `packets.json` and
runs the checks. Python 3 and Google Chrome only. `--no-pdf` writes the HTML only; `--check` checks without writing.
Without Python: open a packet HTML in Chrome, Print, Save as PDF, "Headers and footers" off, "Background graphics" on.
A hand edit to a packet HTML is lost on the next run: edit the full-set HTML or the data (section 4), then rebuild.
To move a sheet to another packet, move its id between `sheets` lists in `packets.json` and run the command.

### Checks run on the packets (2026-12-06)

| Check | Result |
|---|---|
| Sheet tally | Each of the 7 DS sheets and 11 master sheets is in exactly one packet; the 5 E-02A sheets are listed as not carried |
| Page cap | Every packet 10 pages or fewer, English and Spanish; each index one page |
| Same words | Each packet page after the cover matches, word for word, one page of a fresh Chrome print of its full set. DS 7 of 7 pages (EN and ES); master 11 of 16, the 5 left over being exactly the E-02A pages |
| Same sheets | Each sheet in a packet HTML is byte for byte the sheet in the full-set HTML |
| `python3 -m unittest tests/test_plan_packets.py` | 8 pass (new: a ruling tag and an OPEN line inside a drawing reach the cover): airlock (no crew or vendor name, no currency price, no retired panel code, no scheduling prose, no Todoist id) on every packet and index file, fail closed on a missing file and on injection; tally; page cap; byte-for-byte sheets; committed HTML matches a fresh build. One exact phrase is allowed: E-05's heading "LOCKED DECISIONS (NOV 24–26)" / "DECISIONES BLOQUEADAS (NOV 24–26)", the dates the decisions were locked, which the shell's scheduling pattern would otherwise read as a shift date |
| `python3 tests/test_panel_view.py`, `python3 tools/panel_view.py check` | pass |
| `python3 -m unittest tests/test_unit4_feature_health.py` | 18 pass (8 live-service tests skipped by design) |
| `python3 tools/fast_preflight.py` | ok, 29 scripts |
| Pages looked at | The cover of every packet and both indexes, English and Spanish (14 pages); one body page of each packet (E-1 EN p2, E-2 ES p3, E-3 EN p2, E-4 ES p4, E-5 EN p2, E-6 ES p2). Rebuilt after the review fixes: covers of E-1, E-3, E-4, E-6 looked at again; they now list the drawing ruling on DS-01 and the OPEN lines printed on their sheets |

Fixed after review: open item 6 (sink pendants) now prints as an OPEN line on E-03, the E-06A sheets and KE-04, so the
E-4 and E-6 covers list it.

## 10. Hand edits not yet in the data

None at this save point. Every generated block and drawing matches the data (the check passes). The 2026-12-06 review
fixes to the generated sheets were made in the master data and in `tools/panel_view.py`, then regenerated.

When you make a direct edit inside a generated block or to a generated SVG, add a line here: date, file, sheet, what
changed. Remove the line once the same change is in the master data or the generator.


## 11. Rev R12 Outlet Redraw, Baseboard H1 & Zero-Backend Sheet Purity (`2026-12-08T07:50:00Z`)

- **Ruled 10-Outlet Architecture (`[RUL-20261207-15, -32..41, -48]`):** `0` old-panel circuits reused (except laundry-closet light & existing smoke-detector wiring w/ 10-yr sealed batteries); unused old outlet holes patch over; old-panel room light/switch re-feed (`DNL/DNS, LVL/LVS, BDL/BDS, HL1/2, HSW1/2`) printed as `OPEN`. Living (`3` on `#10`: `LS-W, LS-E, LN-1`), Dining (`3` on `#17`: `O-1, O-2, O-3`, `0` on `Dining Subpanel` wall), Bedroom (`3` on `#10`: `B1, B2` North + `B3` South reused baseboard opening), Hallway (`1` on `#13`: `H1` horizontal IN unset `9-1/2"` baseboard on open Bathroom wall `Face L -> JB-BATH`, `5× 12/2 = 25.31/42.0 cu in` PASS, 4 neutral electrician confirmations).
- **Zero Backend Clutter on User-Facing Sheets (`[RUL-20261207-49, -50, -52]`):** `0` `[RUL-...]`, `0` `.json` filenames, `0` internal schema keys, `0` `"1:1"` on scaled drawings (`Equal H & V scale (not full size)`), fractional linear inch dimensions, and `T1` `4-1/2"` cover-plate clearance against `10-11/16"` lower wainscot bead printed as `OPEN`.
- **Skills Loaded (`read_file`):**
- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-08-r10`, also `2026-12-07-r5`) + `references/review-checklist.md`
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-07-r2`) + `references/specialists-unit4.md`
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-07-r6`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-07-r2`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-07-r5`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-11-30-r6`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-03-r2`)
- `/Users/tisavo/Agent-Skills/skills/lighting-designer/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-04-r3`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-04-r2`)
- `/Users/tisavo/Agent-Skills/skills/unit4-attic-framing-and-fire/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/millwork-paneling-moulding/SKILL.md` (`2026-12-04-r3`)
- `/Users/tisavo/Agent-Skills/skills/renovation-governing-docs/SKILL.md` (`2026-12-04-r2`)
- `/Users/tisavo/Agent-Skills/skills/verification-before-completion/SKILL.md` (`2026-12-07-r8`)
