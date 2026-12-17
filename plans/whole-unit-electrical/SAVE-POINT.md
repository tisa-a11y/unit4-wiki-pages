# SAVE POINT · Unit 4 Whole-Unit Electrical Builder Plan & Interactive Plan (`E-01`–`E-12`)

- **Date (`date -u`):** `2026-12-17T10:25:00Z` (`2026-12-17 02:25 PT` · Step 2 On-Screen Pages, Kitchen Ceiling Lights Sync & Superseded Packet Links, continuing task `unit4-3d4`, `unit4-ehd` closed into `unit4-3d4`, folding `unit4-d34.5`)
- **Last Checked `electrical/SPEC.md` Schedule Table (lines 135–151) & `kitchen/SPEC.md` West Range Wall Rule (lines 216–227):** `2026-12-17T10:25:00Z`
- **Author Seat & Model:** Google Antigravity desktop (`ag-mbp-4db2e1f7`), **Gemini 4 Carbon (High)** (`0` subagents used).
- **Branch & Draft PR:** `electrical-r15-one-pass-redraw` (Draft PR `#71`, staged git-first save point; `0` merge to `main`; Spanish editions skipped/on hold per owner directive `2026-12-17`).
- **Handoff Chain:**
  1. Owner greenlight record: `to-triage/2026-12-16_tisa_owner_Dining-Subpanel-Single-Pass-Whole-Unit-Wiring-Greenlight` (`1rzzSULsNphPz4y6OJRxOF7OVI3eF47iwAvMDYSS2yR8`)
  2. Governing specs: `electrical/SPEC.md` (lines 3–64 & 127–151) and `kitchen/SPEC.md` ("West range wall ledge and counter outlets: CURRENT RULE", lines 216–227)
  3. Root handoff & sweep: `03 Audits/2026-12-16_Root_Electrical-R15-One-Pass-Redraw_Handoff-to-Antigravity.md` and `03 Audits/2026-12-17_Root_Breaker-Number-Reconciliation_Sweep_R1.md`
  4. Beads work record: `unit4-3d4` (folding `unit4-ehd` and `unit4-d34.5`)

## 1. Files & SHA-256 Hashes (Steps 1 & 2)

| Artifact | Path | Pages | SHA-256 |
|---|---|---:|---|
| Builder Plan HTML (EN) | `plans/whole-unit-electrical/builder-en.html` | 12 (`E-01`–`E-12`) | `cf18d6bf12e7dd5b33956f5dc6c728ff243e1ae9facaf7c6d33540a87254f789` |
| Builder Plan PDF (EN) | `plans/whole-unit-electrical/builder-en.pdf` | 12 (was 17 w/ notice) | `a410e9606c769800c12bfbb6585b42542d8bcaa1638b4de875f3a7ae56a387a3` |
| Electrical Master Sheets HTML (EN) | `documents/electrical/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.html` | 12 (`E-01`–`E-12`) | `aa3b04bd1180b2dc38cbfcd11634fb906a8cd4e729aa4cd2e53e62fbab6b8e63` |
| Electrical Master Sheets PDF (EN) | `wiki-pdfs/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.pdf` | 12 (R14 was 13 w/ notice) | `b3c797bcbd83aedc076ec643d940ef17235e3483474b46d2242ba99143c9baf7` |
| Python 3 Sheet Generator (EN) | `documents/electrical/src/build_electrical_master_r15_en.py` | — | `2b356f429bfa89c196c3f83cafda150c21f8412b07d130da16517e4685122480` |
| Interactive Guide Script (both copies byte-identical) | `plans/whole-unit-electrical/whole-unit-elec-guide.js` & `plans/dining-subpanel/whole-unit-elec-guide.js` | 3 steps | `ecbf07513e218638b5774192529eebdd3bcde68831e8c38f3ae1a7d9c7d47f60` |
| On-Screen Interactive Plan Shells | `plans/whole-unit-electrical/index.html` & `plans/dining-subpanel/index.html` | — | `599cd386f9f2f899...` / `73fa4df0cc1dbf6b...` |
| Working Drawings Loader | `plans/whole-unit-electrical/master-details.js` | 6 tabs (`E-02, E-03, E-06, E-07, E-08, E-10`) | `e91913368e3092f0f2bb8b681a59b1c404cdceee728742a5d5fce123e9b11752` |
| Canonical Electrical Master Data | `content/data/whole-unit-electrical-master-data.json` | 20 spaces | `10947313b4bb7afb49408a6263934ad4bb2bb74fbd6c36fe361e21c164f96ac7` |
| Builder Plan HTML/PDF (ES) | `plans/whole-unit-electrical/builder-es.{html,pdf}` | **ON HOLD** (untouched) | Skipped per owner directive (`"skip the spanish for now"`) |

## 2. Space-by-Space Breaker Reconciliation Table (Spaces 1 to 20, Before vs After, Per File)

All owned active English/JS/JSON files now match `electrical/SPEC.md` lines 135–151 (`1`–`20`) and `kitchen/SPEC.md` lines 216–227:

| Space | Before (`builder-en.html` on `main`, `whole-unit-elec-guide.js` ×2, `master-details.js`, `whole-unit-electrical-master-data.json`, `SAVE-POINT.md`) | After (`builder-en.{html,pdf}`, `2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.{html,pdf}`, `whole-unit-elec-guide.js` ×2, `master-details.js`, `whole-unit-electrical-master-data.json`, `SAVE-POINT.md`) |
|---:|---|---|
| **1** | `builder-en`: East counter `E1 -> E2` (`50"` bore, LINE/LOAD); `guide.js` & `master-data`: East counter `20A` `12/2` `BRN120AFCS` (`BOTTOM-A`) | **`SA-A` Counter #1 (east):** `20A` Yellow `12/2`, `BRN120AFCS`, lower **north** side (`34"` run) -> `E1` (`10"` N) -> `E2` (`45"` N) at `42"` AFF `+t`, horizontal LINE-only GFCIs (one pass) |
| **2** | `builder-en`, `guide.js`, `master-data`: South & west counters via retired `JB-KIT-SOUTH` + `JB-KIT-WEST` (LINE/LOAD) | **`SA-B` Counter #2 (south & west):** `20A` Yellow `12/2 ×2`, `BRN120AFCS`, splits in panel (`Wago 221-413`): `2A` lower south `30"` row -> `S1, S2` (`42"` AFF `+t`); `2B` top north bundle unbroken -> West wall `W1, W2` (horizontal, stay near current West-wall spots, no height printed; `0` kitchen counter attic boxes) |
| **3** | `builder-en`, `guide.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-3`) | **`REF` Refrigerator:** `20A` Yellow `12/2`, `BRN120A1CS` (Dual-Function), lower **north** side (`24"` run) -> Haier `QJS15HYRFS` flush 1-gang plastic box (not recessed) at `12"` AFF near `78"` N (one pass) |
| **4** | `builder-en`, `guide.js`, `master-data`: **Refrigerator** (`20A` `12/2` `BRN120A1CS`, recessed box, bottom exit) | **`DW` Dishwasher (model OPEN):** `20A` Yellow `12/2`, `BRN120AFCS`, lower south `30"` row -> under-sink 2-gang (`78-1/2"–80"` W, aim `79"`, `15"` AFF) left `20A` GFCI on LINE only, separate neutral (one pass) |
| **5** | `builder-en`, `guide.js`, `master-data`: **Dishwasher** (`20A` `12/2` `BRN120AFCS` via retired `JB-KIT-SOUTH`) | **`GD` Disposal outlet (active now):** `15A` White `14/2`, `BRN115AFCS`, lower south `30"` row -> unswitched right under-sink `15A` GFCI on LINE only for future tenant disposal; no disposal or air switch installed (one pass) |
| **6** | `builder-en`, `guide.js`, `master-data`: **Garbage disposal** (`15A` `14/2` `BRN115AFCS` + `GD-AIR` air switch via retired `JB-KIT-SOUTH`) | **`RG` Gas range (decided `[RUL-20261214-B6]`):** `15A` White `14/2`, `BRN115AFCS` (AFCI breaker) + `15A` GFCI outlet in right base cabinet (`50"–64"` N, `12"–20"` AFF) for Viking `VGCC5304BSS` 4 ft cord; top north bundle unbroken; no box behind range (one pass) |
| **7** | `builder-en`, `guide.js`, `master-data`: **Gas range** (`15A` `14/2` `BRN115A1CS` Dual-Function, recessed box behind range via retired `JB-KIT-WEST`) | **`HD` Range hood:** `15A` White `14/2`, `BRN115AFCS` + `BRLWCS` handle lock-off, top north bundle unbroken -> Zephyr Savona `ZSA-E30AS` hardwired in existing hood box (`83"–86"` AFF, one pass) |
| **8** | `builder-en`, `guide.js`, `master-data`: **Range hood** (`15A` `14/2` `BRN115AFCS` via retired `JB-KIT-WEST`) | **`LT` Unit lights (all except bath & laundry closet):** `15A` White `14/2`, `BRN115AFCS`, top `~2-1/2"` from N -> **Kitchen Light Box** (`4-11/16"` metal, `29.0/42.0 cu in`) -> `SW-ENTRY` (2 plain dimmers -> draft `5× 4"` cans `R1–R5` + `P1` at `91-1/2"` W) + Dining, Living, Bedroom, Hallway `14/2` feeds spliced live now |
| **9** | `builder-en`, `guide.js`, `master-details.js`, `master-data`: **Lighting** (`15A` `14/2` `BRN115AFCS`) | **`HVAC` Attic furnace:** per nameplate, **HVAC contractor** runs and connects furnace & service disconnect (top south `1"` KO; filler plate until hookup) |
| **10** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Living + Bedroom outlets** (`20A` `12/2`, capped/held) | **`ATTIC-SVC` Attic service outlet (OPEN: HVAC contractor or crew):** top south `1"` KO reserved; `120V` GFCI service outlet within `25 ft` of furnace; attic utility light by contractors |
| **11** | `builder-en`, `guide.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-11`) | **`ROOMS-A` Living + Bedroom outlets:** `20A` Yellow `12/2`, `BRN120AFCS`, Living 3 (`LS-W, LS-E, LN-1`) + Bedroom 3 (`B1, B2, B3` reused south opening) horizontal outlets spliced in `JB-COMMON` (`32-5/8 / 42 cu in`) straight into Space 11 now (one pass) |
| **12** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Spare** (`SPARE-12`) | **`ROOMS-B` Dining + Hallway outlets:** `20A` Yellow `12/2`, `BRN120AFCS`, Dining 3 (`O-1, O-2, O-3`; `0` on Dining Subpanel wall) + Hallway `H1` (wall opposite bathroom) horizontal outlets spliced in `JB-COMMON` straight into Space 12 now (one pass) |
| **13** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Bathroom + Hallway `H1`** (`20A` `12/2` `BR120`, `25.31/42 cu in`) | **`BATH` Bathroom devices only:** `20A` Yellow `12/2`, `BR120` + wall GFCIs (`V1, T1, BSW, sconces, BLT, BFAN`; `H1` removed from 13 -> now on 12), spliced in `JB-BATH` (`22-1/2 / 42 cu in`) straight into Space 13 now (one pass) |
| **14** | `builder-en`, `guide.js`, `master-data`: **Laundry** (`20A` `12/2` `BRN120A1CS`, `18"` AFF back wall, Stage 2 / held) | **`LAUN` Laundry closet:** `20A` Yellow `12/2`, `BRN120A1CS` (Dual-Function), LG `WKG101HVA` WashTower `20A` duplex at `18"` AFF back wall, spliced in `JB-LAUNDRY` (`13-1/2 / 30-1/4 cu in`, or unbroken) straight into Space 14 now (one pass) |
| **15** | `builder-en`, `guide.js`, `master-data`: **Attic furnace** (`20A` `12/2` by `NEXT`) | **`SPARE-15` Open spare:** grouped at bottom (left 2-pole pair w/ 17 for future `240V` range via `1-1/4"` EMT Conduit B -> `JB-CONDUIT-B`) |
| **16** | `builder-en`, `guide.js`, `master-data`: **Attic service outlet** (`15A` `14/2` by `NEXT`) | **`SPARE-16` Open spare:** grouped at bottom (right 2-pole pair w/ 18; filler plate) |
| **17** | `builder-en`, `guide.js`, `master-details.js`, `master-data`, `SAVE-POINT`: **Dining outlets** (`20A` `12/2`, breaker `OPEN`, held) | **`SPARE-17` Open spare:** grouped at bottom (left 2-pole pair w/ 15; filler plate) |
| **18** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-18`) | **`SPARE-18` Open spare:** grouped at bottom (right 2-pole pair w/ 16; filler plate) |
| **19** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-19`) | **`SPARE-19` Open spare:** grouped at bottom (1 or 2 top `1-1/4"` EMT spares B & optional C; Conduits A & D retired) |
| **20** | `builder-en`, `guide.js`, `master-data`: **Spare** (`SPARE-20`) | **`SPARE-20` Open spare:** grouped at bottom (`6` open spares `15–20`; `0` smoke/CO or low-voltage breakers) |

## 3. Reconciled Non-Kitchen Architecture & `CEC 314.16(B)` Metal Attic Box Fills

- **Zero Old-Panel Circuits Reused (`[RUL-20261207-32, -37]`):** Only the existing laundry-closet light circuit (trace & label before blanking retired slots) and existing smoke-alarm wiring (with 10-year sealed batteries `[RUL-20261207-09]`) remain; unused old outlet openings patch over.
- **10 Ruled Horizontal Room Outlets Wired in One Pass (`[RUL-20261207-15, -33..41]`, `electrical/SPEC.md` Rev R15):**
  - **Living (`3` on Space `11`):** `LS-W, LS-E` flanking `60"` South fireplace + `LN-1` North (`4"` band `9-1/2"–13-1/2"` AFF; `0` East bay).
  - **Bedroom (`3` on Space `11`):** `B1, B2` North bedside (`4"` band) + `B3` South reusing existing baseboard opening horizontally on new Yellow `12/2` (`0` East bay / `0` West closet).
  - **Dining (`3` on Space `12`):** `O-1` North + `O-2, O-3` flanking South hutch (`4"` band `9-1/2"–13-1/2"` AFF; `0` on `Dining Subpanel` West wall).
  - **Hallway (`1` on Space `12`):** `H1` horizontal on the hallway wall opposite the bathroom (`JB-COMMON` -> Space `12`; removed from Bathroom Space `13`).
- **5 (or 6) Bonded Metal Attic Boxes (`#10-32` ground screw + pigtail; `JB-CONDUIT-A`, `JB-CONDUIT-D`, `JB-KIT-SOUTH`, `JB-KIT-WEST` retired):**
  - **`JB-CONDUIT-B` (`6×6×4"` screw-cover, `144.0 cu in`):** empty with pull string (`1-1/4"` EMT center top spare for future `240V` range).
  - **`JB-CONDUIT-C` (`6×6×4"` screw-cover, `144.0 cu in`, OPEN):** optional second `1-1/4"` EMT top spare (`2-5/8"` from S; seal KO if 1 spare run).
  - **`Kitchen Light Box` (`4-11/16 × 2-1/8"`, `42.0 cu in`):** `6× 14/2` (`12 × 2.00 + 2.00 + 0.50 [6 EGC] + 2.00 [clamp] = 28.50–29.00 / 42.0 cu in` — **PASS**; splices Space `8` panel feed, `SW-ENTRY`, and all 4 room-light feeds live now).
  - **`JB-COMMON` (`4-11/16 × 2-1/8"`, `42.0 cu in`):** `6× 12/2` (`12 × 2.25 + 2.25 + 0.50 [6 EGC] + 2.25 + 0.63 = 32.63 / 42.0 cu in` — **PASS**; splices `11A + 11B -> Space 11` and `12A + 12B -> Space 12`).
  - **`JB-BATH` (`4-11/16 × 2-1/8"`, `42.0 cu in`):** `4× 12/2` (`8 × 2.25 + 2.25 + 2.25 = 22.50 / 42.0 cu in` — **PASS**; `V1 + T1 + BSW -> Space 13`).
  - **`JB-LAUNDRY` (`4 × 2-1/8"` stock metal, `30.25 cu in`):** `2× 12/2` (`4 × 2.25 + 2.25 + 2.25 = 13.50 / 30.25 cu in` — **PASS**; or unbroken to Space `14`).

## 4. How to Change This Plan (Plain Text Editor + Plain Google Chrome Only)

1. Edit `documents/electrical/src/build_electrical_master_r15_en.py` and run `python3 documents/electrical/src/build_electrical_master_r15_en.py` (or edit `plans/whole-unit-electrical/builder-en.html` directly). For interactive `SLOTS`, edit `content/data/whole-unit-electrical-master-data.json` and run `python3 tools/panel_view.py build` + `python3 tools/panel_view.py check`.
2. Rebuild the 12-page PDF with plain headless Google Chrome (zero special build tools):
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/whole-unit-electrical/builder-en.pdf plans/whole-unit-electrical/builder-en.html
   ```
3. Run `python3 tools/check_print_sheets.py plans/whole-unit-electrical/builder-en.html`.
