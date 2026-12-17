# Trim plan sheets: save point — English Builder Plans, 1-Wall-Per-Page True-Scale Guided Plans & Dual-Listing (draft staged 17 Dec 2026)

- **Status:** **DRAFT STAGED FOR OWNER REVIEW — DO NOT PUBLISH OR MERGE WITHOUT TISA'S GO** (`[RUL-20261206-11]`)
- **Bead:** `unit4-xtm` (`unit4-dm0` and `unit4-7b9` folded into `unit4-xtm` by root on `2026-12-17T08:07Z`)
- **Branch & Draft PR:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`, Draft PR `#72` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/72`)
- **UTC watermark:** `2026-12-17T11:37:00Z`
- **Authoring seat:** Google Antigravity (desktop app), Gemini 4 Carbon (High), conversation `2adc9125-d8bc-4fd0-9831-dcd664ad59ef` (`BEADS_ACTOR=ag-mbp-2adc9125`)
- **Skills loaded (`~/.gemini/config/skills/`):** `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36` + `references/plan-type-specs.md` + `references/review-checklist.md` + `references/page-usefulness-audit.md`), `unit4-plan-producer` (`2026-12-16-r17`), `builder-drawings` (`2026-12-16-r11`), `millwork-paneling-moulding` (`2026-12-08-r4`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `trade-carpentry` (`2026-12-04-r1`), `interior-designer` (`2026-12-16-r6`), `sf-code-check` (`2026-12-16-r7`), `using-git-worktrees` (`2026-12-04-r5`).

## 1. Handoff chain and preserved originals (off the sheets)

- **PM handoff brief:** `to-triage/2026-12-16_2341_claude-pm_Room-Trim-Plans-Reissue-Handoff.md` (from Unit 4 PM seat, Anthropic Claude Code, Claude Fable 5.2, session `26376188`; taken over on `unit4-xtm` by `claude-root-fable-5e5c842f`).
- **Original Gemini write-up (14 Dec 2026, updated 15 Dec 2026):** `to-triage/_done/2026-12-14_tisa_owner_Trim-Builder-Plans-R3-R4-R5-Locked-EN-ES-Publish-Handoff.gdoc` (Google Doc `17ERYzzUgiOgPXP0cVlISno6rDEpJPHCmGxFIK40OXKU`, kept in place).
- **Original Gemini Dec 15 source & HTML bundle:** `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` (kept as filed; imported verbatim as commit `7550f49` on branch `trim-sheets-dec15-handoff`).
  - **Exact starting files in commit `7550f49` built upon here:** `plans/trim-sheets/src/build_sheet_sets.py`, `plans/trim-sheets/src/build_trim_update.py`, `plans/trim-sheets/src/details.py`, `plans/trim-sheets/src/data/living-dining.json`, `plans/trim-sheets/SAVE-POINT.md`, and the baseline generator/data files from `63a5208` (`plans/trim-sheets/src/pagekit.py`, `plans/trim-sheets/src/trimdraw.py`, `plans/trim-sheets/src/tools/check_sheet_sets.py`, `plans/trim-sheets/src/tools/update_wiki_documents_json.py`, `plans/trim-sheets/src/data/bedroom.json`, `plans/trim-sheets/src/data/hallway.json`, `plans/trim-sheets/src/data/sheet-layout.json`, `plans/trim-sheets/src/data/unit-plan.json`), replacing the Dec 15 Builder HTML outputs, adding `plans/trim-sheets/src/build_guided_plans.py` and the four standalone English Guided Plans (`*_Guided-Plan_*_EN.{html,pdf}`), dual-listing all eight plans in their room sections and `Walls & Floors`, and excluding stale Dec 15 `*_ES.html` files until owner publish go (`[RUL-20261211]` English-first rule).
- **Live baseline on `origin/main`:** Dec 14 English Builder Plan set (`plans/trim-sheets/`, PR `#61`), merged through `origin/main` (`df15d2b`).
- **PR `#24` cross-check (`unit4-xtm`):** Both items flagged on `unit4-xtm` from Draft PR `#24` are verified carried in full across both the Builder Plans and Guided Plans: (1) `100%` horizontal-only room receptacles (`4-1/2 in. × 2-3/4 in.` 1-gang plates in the `4 in.` reveal above the retained baseboard or reusing verified existing openings horizontally; `3` Living, `3` Dining with `0` on the Dining Subpanel wall, `3` Bedroom reusing the South wall baseboard opening, `1` Hallway on South gallery wall opposite Bathroom) and (2) Dining South permanent 3-bay built-in buffet (`145-11/16 in.` taped wall, `76-1/4 in. × 54-1/2 in.` top mantel over `72 in.` cabinet base).
- **Required-by-code note (`plan-producer` §5):** These plans apply surface picture-frame wall moulding and middle chair rails onto existing rooms without changing room layouts, openings, fixtures, or electrical circuit designs (existing room receptacle counts and positions come from the governing room specs and `electrical/SPEC.md` and are shown only for trim clearance and coordination).

## 2. Plain Name List (`plan-producer` §5 — record codes never printed on sheets)

Heights are measured in inches above the finished floor (`AFF` on Builder Plans; written out as `"above the finished floor"` on Guided Plans), aligned to the retained 9-1/2 in. baseboards and retained upper picture rails as they sit. Horizontal distances are measured in inches from each wall's named starting point (`0 in.` mark at the left corner or outer casing edge, facing the wall from inside the room).

| Plain name printed on the sheets | Record / handoff shorthand (not printed) |
|---|---|
| **Living Room — North wall** | `LN` / `L01` |
| **Living Room — West pocket-door wall** | `LW` / `L02` |
| **Living Room — South fireplace wall** | `LS` / `L03` |
| **Living Room — East bay-window wall** (paint only) | `L04` |
| **Dining Room — North wall** | `DN` / `D01` |
| **Dining Room — East pocket-door wall** | `DE` / `D03` |
| **Dining Room — South buffet wall** | `DS` / `D02` |
| **Dining Room — West window and Dining Subpanel wall** (`West Subpanel wall`) | `DW` |
| **Bedroom — North headboard wall** | `Wall A` / `BED-A` |
| **Bedroom — East bay-window wall** (paint only) | `Wall B` |
| **Bedroom — South wall (shared with Living Room)** | `Wall C` / `BED-C` |
| **Bedroom — West entry and closet wall** (plain wall) | `Wall D` |
| **Hallway — East entry wall** | `Face E` / `H-E` / `Face A` |
| **Hallway — North doorway wall** | `Face L` / `H-L` / `Face B` |
| **Hallway — South gallery wall** | `Face R` / `H-R` / `Face C` |
| **Upper 1, Upper 2, Upper 3 / Lower 1, Lower 2, Lower 3** (`Overmantel`; `Over-buffet`; `Upper 2 (over bed)` and `Lower 2 (behind bed)`; `Entry panel`, `Middle panel`, `Panel 1..3`) | `LN-U1..L3`, `LW-U1..L2`, `LS-U1..L3`, `DN-U1..L2`, `DE-U1..L2`, `DS-U1..L3`, `DW-U1..L2`, `H-A..H-F`, `C-U1..L3`, `E-1`, `L-P1..P3`, `R-1..R-3` |
| **Hallway corners & doors named physically** | `P7`, `P0`, `P1`, `P4`, `P5`, `Bath door A`, `Laundry door B` |
| **Room outlets named by wall and position** (`North outlet`, `East flank outlet`, `West flank outlet`; `West bedside`, `East bedside`, `South baseboard outlet`; `Hallway outlet`) | `L-N1`, `L-S1`, `L-S2`, `O-1`, `O-2`, `O-3`, `B1`, `B2`, `B3`, `H1` |
| **Three open frame-moulding candidates (one owner pick at store for all four rooms):** (A) About 1-1/4 in. wide by 3/8 in. thick, unfinished hardwood (Lowe's item 105671); (B) 1-3/4 in. wide by 9/16 in. thick, primed hardwood (Lowe's item 158485); (C) 1-3/4 in. wide by 3/4 in. thick, unfinished hardwood (Lowe's item 123318) | `EverTrue 589-8WHW`, `OML43G-8FT`, `OML43-8FTWHW`, `Group 1..3` |

## 3. Artifact and SHA-256 manifest (`76` PDF pages total: `61` Builder + `15` 1-Wall-Per-Page Guided, `0` hand edits)

### 3A. 1-Wall-Per-Page True-Scale English Guided Plans (`15` Letter landscape pages + `390×844` mobile view)

| File | Wall Pages (`1` Wall / Page, `1/2" = 1'-0"`) | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html` | `4` pages (`South Fireplace`, `North`, `West Pocket Doors`, `East Bay`) | `57e361ab661831ce52222fdf5f63a4ac2775b6f8045861d32fdbfe1ef1124d63` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf` | `4` Letter landscape pages (`1` wall/page, `Type3=0`) | `9ae513ba1eb0cda55a70330746c3968eb1c235577791cc6ad2c537f5b3e527cc` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.html` | `4` pages (`South Buffet`, `East Pocket Doors`, `North`, `West Subpanel HOLD`) | `a6008a5ac6bc6d3ece24ee0d72cb019772adb5868e817e5d9acbffc13509cab1` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` | `4` Letter landscape pages (`1` wall/page, `Type3=0`) | `fd0c3929fb442e19968dfbe793e7b6514cd49d3a9d99d645a29ad35e3f3e740f` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.html` | `4` pages (`North Headboard`, `South`, `East Bay`, `West Entry & Closet`) | `e43a94197e48614c1a9aa4b9611862c40ef11607dbb0de5711dba4b52607c270` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf` | `4` Letter landscape pages (`1` wall/page, `Type3=0`) | `43f1ca6c612a11a088c9d53d408cdb5b5df5f822c9e08c3d6824021f31545ac3` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.html` | `3` pages (`East Entry`, `North Doors`, `South Gallery`) | `98d10134926c30058b3fdc44867ae258d3d66f8285936116279b47f50616e16a` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf` | `3` Letter landscape pages (`1` wall/page, `Type3=0`) | `9da0b84fda4013ca8bb88dea4aa24ddb68c954099f17eba9926f6f90791f8e16` |
| `src/build_guided_plans.py` | 1-wall-per-page `1:1` scale Guided Plan HTML/SVG/PDF generator | `9ec136fffb4afa4b6c76ee97a63d4c71b667db5c4ecd3f63442bec9a03e27ebd` |
| `src/tools/update_wiki_documents_json.py` | Dual-listing & `pdf-files.json` updater | `caccbf700c6d67a60464eb699bac9bac2bc8ebaf9f7c2db5a3640c3ddc10d484` |

### 3B. Reissued English Builder Plans (`61` Letter landscape pages, `Type3=0`)

| File | Pages / Role | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html` | `17` sheets (`LR-00`..`LR-06b`) | `105d2cd2b7f78b326c394ebf6620b16c4d5f63d8543c6deb761ac1539b7ba0a2` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | `17` Letter landscape pages (`Type3=0`) | `7537ae80af4c9a0f5cb5c653db71efbb20f11143eba0d8d3c21f5f226f57b598` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html` | `18` sheets (`DR-00`..`DR-07b`) | `8885d5ddf9caf8472a001e39902ae78f110c84144885ed95959f640f096b7e7e` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | `18` Letter landscape pages (`Type3=0`) | `f21396a7535f5f40cba99efe71d263c634519ae8ea16aeaaea497bf3dded5cca` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html` | `13` sheets (`BR-00`..`BR-05b`) | `2fd36f0736cd37a79a55665f21a331f4186e58688827d7fe9e06537f4c3caeb5` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | `13` Letter landscape pages (`Type3=0`) | `bd8d40236ed12906bdc31707569b448e456bc86d92c52f17a43dffe0c49d16ba` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html` | `13` sheets (`H-00`..`H-04d`) | `f91e5de0219c35146396cdfd8201da3c5e9b23b1cc77e4f1d09205fcc950625b` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | `13` Letter landscape pages (`Type3=0`) | `d8786f33207d5dda2934df981f476d34fbe39f4a0c5b0fdbfc1ae8dd96ac3e99` |
| `src/build_sheet_sets.py` | Sheet paginator & schedules | `bc49afdcfab854375adcbbba6600e0bb6f97a461e49431d86a14e5781048c055` |
| `src/build_trim_update.py` | Figure & key-plan builder | `6c890c0cdf74b8739e67b7782147bbb17298358c41dafd02b3e68abe3ebe97db` |
| `src/details.py` | Section & detail SVG generator | `47943c19de5646ab157507a32023887852fc6387a018cc5edb98922562e80a73` |
| `src/pagekit.py` | Legend, frame row & CSS helpers | `736ac13530c1640c53db19531858fd93d9270fb7d137202dd63bdc3188b99839` |
| `src/trimdraw.py` | `1:1` room elevation SVG engine (`rect` text halos, `0` Type3 strokes) | `282385c953dae01f1f4c3c40e6a6b526201af1597ab006a915a81ce6ecb1cf8f` |
| `src/tools/check_sheet_sets.py` | Sheet, PDF & `Type3=0` font verification gate | `3b2b4e25717eb4da627cfb86eb2277c14fb53c86cf07f433660cf5f3e2416e06` |
| `src/data/living-dining.json` | Living & Dining room geometry/notes | `b71a5c24722d1f192cea2c42587fc624ad4a8ac5714ab42060a58e6d6e816b5f` |
| `src/data/bedroom.json` | Bedroom geometry/notes | `c24b4ae71f69d3d4960b99797220419558f11f59bdd486f33951d95a507c5dbb` |
| `src/data/hallway.json` | Hallway geometry/notes | `21b95dad64bf572a31d77444df93e53c70704baa67b4ca80d71fab5a28750075` |
| `src/data/sheet-layout.json` | Deterministic Chrome block layout | `75da2a23dc98aece8692bd08236f9a879039702efebc8cbd731c84a7ab82f961` |

### 3C. Dual-Listing in Room Sections AND `Walls & Floors` (`#paint-floors`)

All eight plans (`4` Guided Plans + `4` Builder Plans) are dual-listed in **both** their respective room sections and `Walls & Floors`, registered in `content/data/pdf-files.json` + `content/data/document-dates.json`, and compiled into `index.html`:
- **`Living & Dining` (`#living-dining`, `content/pages/living-dining/documents.json`):** `u4-living-room-trim-guided-plan-r3-en`, `u4-dining-room-trim-guided-plan-r3-en`, `u4-living-room-trim-builder-plan-r3-en`, `u4-dining-room-trim-builder-plan-r3-en`.
- **`Bedroom` (`#bedroom`, `content/pages/bedroom/documents.json`):** `u4-bedroom-trim-guided-plan-r4-en`, `u4-bedroom-trim-builder-plan-r4-en`.
- **`Hallway` (`#hallway`, `content/pages/hallway/documents.json`):** `u4-hallway-trim-guided-plan-r5-en`, `u4-hallway-trim-builder-plan-r5-en`.
- **`Walls & Floors` (`#paint-floors`, `content/pages/paint-floors/documents.json`):** all `4` Guided Plans + all `4` Builder Plans (`8` entries).
- **Viewer (`#doc:<id>` in `src/template.html`):** opens the local PDF in `.viewer.is-pdf` with zoom/pin tools, suppresses dead Google Drive links on local `PDF_BLOBS` IDs, and provides a 1-tap `Open full page` button to `d.htmlPath` (`Unit4-*-Trim-Guided-Plan_*_EN.html` / `Unit4-*-Trim-Plan-Sheets_*_EN.html`).

## 4. 1-Wall-Per-Page Guided Plan `1:1` Scale & `390×844` Mobile Usefulness Audit (`15 / 15` Wall Pages PASS)

- **Owner direction (`2026-12-17 02:43–03:10 PT`):** *"what i want from the guided plan is a wall by wall ... without so much extra info"*, *"plus your renderings in teh guided plan aren't to scale at all"*, *"no one or two walls per sheet, don't jam them all"*, *"so one wall per page should be fine"*.
- **Exact `1/2" = 1'-0"` (`1 : 24`) True `1:1` Architectural Scale (`S = 4.00` inside identical `780 × 554` `viewBox` across all `15` wall pages):**
  - Printed on Letter Landscape (`780 CSS px` = `8.125 in.` stage width): `12` real inches = `48 CSS px` = `0.500 in.` (`1/2" = 1'-0"`).
  - Desktop (`1280×900`): `4.1656 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`).
  - Mobile (`390×844`): `1.7948 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`).
  - Print / PDF: strictly `1` wall per page (`4 / 4 / 4 / 3` = `15` pages verified at `150 DPI`), `0` jammed multi-wall grids, `0` prose filler pages, `141–186` words per wall page, `0.82–0.83` screens per wall on `390×844` mobile.

| Guided Plan | PDF Pages (`1` Wall/Page) | Desktop `px/in` (`Δ`) | Mobile `px/in` (`Δ`) | Screens / Wall (`390×844`) | `scrollW` | Controls (`>=44px`) | Words / Wall Page | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Living Room R3** | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.82 / 2.4` | `390` | `10 / 11` (`100%`) | `141–172 / 430` | **PASS** |
| **Dining Room R3** | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `10 / 11` (`100%`) | `162–177 / 430` | **PASS** |
| **Bedroom R4** | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `10 / 11` (`100%`) | `141–186 / 430` | **PASS** |
| **Hallway R5** | `3` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `9 / 11` (`100%`) | `154–167 / 430` | **PASS** |

## 5. Open owner selections, field-tape checks, and author verification receipt

- **Open for Tisa (shown as open choices):**
  1. **Shared picture-frame moulding profile (one store choice for all four rooms):** Choice A (`about 1-1/4 in. × 3/8 in.` unfinished hardwood, Lowe's `105671`), Choice B (`1-3/4 in. × 9/16 in.` primed hardwood, Lowe's `158485`), or Choice C (`1-3/4 in. × 3/4 in.` unfinished hardwood, Lowe's `123318`), plus Bedroom middle chair-rail stock and Hallway `2-1/2 in.` gallery chair-rail stock.
  2. **Bay/panel options:** Living North `1 : 2 : 1` wide-middle vs `3` equal bays; Dining North `2` equal bays vs `3` equal bays; Bedroom North `Lower 2` behind bed vs plain wall; Hallway East entry panel single outline vs double inner outline; `8 in.` working gap above Living fireplace shelf and Dining buffet top.
  3. **Finish & device selections:** Horizontal receptacle cover-plate style; exact white color-drench shade/sheen (Living, Dining, Hallway) and exact dark color-drench shade/sheen (Bedroom) after room-light sample boards.
- **Author checks completed (`2026-12-17`):**
  - `check_sheet_sets.py`: `CHECKS PASS` (`0` findings across `1,527` Builder drawing labels + `src/*.py` hygiene + `0` `/Subtype /Type3` fonts across all `8` Guided & Builder PDFs).
  - `tools/check_print_sheets.py`: `PRINT SHEETS PASS (0 findings)` across all `8` HTML plans (`4` Builder + `4` Guided).
  - `tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` (including `check_wall_trim_dual_listing`, `build.py --check`, JS syntax, seed validation, and backend airlock).
  - Visual & Playwright inspection: all `61 / 61` Builder PDF pages + all `15 / 15` 1-wall-per-page Guided PDF pages rendered at `150 DPI` and visually inspected; all `15 / 15` wall pages verified for exact `1:1` architectural scale (`Δ = 0.00000 px/in`) on `1280×900` desktop and `390×844` mobile; all `4` Crew Wiki routes (`#living-dining`, `#bedroom`, `#hallway`, `#paint-floors`) and `#doc:<id>` PDF/HTML viewers verified in Playwright.

## 6. How to change these plans

Edit the room data in `plans/trim-sheets/src/data/*.json` and the Python generators in `plans/trim-sheets/src/` (`build_sheet_sets.py` for Builder Plans; `build_guided_plans.py` for Guided Plans; `tools/update_wiki_documents_json.py` for Crew Wiki dual-listing), never the generated `.html` files directly. Rebuild and check from the repo root:

```bash
python3 -B plans/trim-sheets/src/build_sheet_sets.py --en-only --refit --pdf
python3 -B plans/trim-sheets/src/build_guided_plans.py --pdf
python3 -B plans/trim-sheets/src/tools/check_sheet_sets.py
python3 tools/check_print_sheets.py plans/trim-sheets/*/*_EN.html
python3 -B plans/trim-sheets/src/tools/update_wiki_documents_json.py .
python3 tools/build.py
python3 tools/fast_preflight.py
```

Or print any single HTML to PDF with plain Google Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html
```
