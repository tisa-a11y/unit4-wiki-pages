# Trim plan sheets: save point — English Builder Plans, Simplified Guided Plans & Dual-Listing (draft staged 17 Dec 2026)

- **Status:** **DRAFT STAGED FOR OWNER REVIEW — DO NOT PUBLISH OR MERGE WITHOUT TISA'S GO** (`[RUL-20261206-11]`)
- **Bead:** `unit4-xtm` (`unit4-dm0` and `unit4-7b9` folded into `unit4-xtm` by root on `2026-12-17T08:07Z`)
- **Branch & Draft PR:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`, Draft PR `#72` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/72`)
- **UTC watermark:** `2026-12-17T10:28:00Z`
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

## 3. Artifact and SHA-256 manifest (`81` PDF pages total: `61` Builder + `20` Guided, `0` hand edits)

### 3A. Simplified English Guided Plans (`20` parts / Letter portrait pages + mobile `390×844` single-part view)

| File | Parts / Pages | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html` | `5` parts (`Part 1`..`Part 5`) | `1cd640df33148d18fed3a34e7046993b10affa56ff8667293a58741b7d6eab38` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf` | `5` Letter portrait pages | `d9198e85cf979a30df23ffbf0ded0f85e86dd83ff9d9e1b24188efc74423633c` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.html` | `6` parts (`Part 1`..`Part 6`) | `db9923d56c761ddcd37750f8166c499f5392c089d88c0ef4c4308c5f734e5e34` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` | `6` Letter portrait pages | `6da017fa4d5739c9592ea18104d1416dc3422002e6c955288c651fcf8f04e337` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.html` | `4` parts (`Part 1`..`Part 4`) | `a3ba518bea9dae92da415903c0d0d5f8cce370bebaf625c090ecf2e12a806436` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf` | `4` Letter portrait pages | `846c825c91aedf33d4021d2f6c4b68c43b2dfd0362950ec4daaf1278b38b8a1a` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.html` | `5` parts (`Part 1`..`Part 5`) | `e36b02cab3e2ca6092440afd8dec0ea99fc5a027eea358cfd14ae0bd2494cf1e` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf` | `5` Letter portrait pages | `2ea7661f35934c52575b96ddab8534bb5ff5476d7cce9a85631b488030de85d2` |
| `src/build_guided_plans.py` | Guided Plan HTML/SVG/PDF generator | `9c7dce8549b4f36b935c6c43b3496e989bd138adfddede1666d77d68472f785f` |
| `src/tools/update_wiki_documents_json.py` | Dual-listing & `pdf-files.json` updater | `a4c1dbd98b965548a9e7d1e173042acb5df91320ba05341dbf3dc21c8ccfbebc` |

### 3B. Reissued English Builder Plans (`61` Letter landscape pages)

| File | Pages / Role | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html` | `17` sheets (`LR-00`..`LR-06b`) | `397fcaea3e5e2eac170f63e109f0ba1394781c976635aff9f238b084d583c2c6` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | `17` Letter landscape pages | `9f53e08780b4b66dfd9fb6c1ae6ef67dc79060fab8f6e8995e8c8ea350818a47` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html` | `18` sheets (`DR-00`..`DR-07b`) | `e4a1c7d327849c9577b2e9b1c3c0aaf91f029495cf7d64cc824cf02c220cbb73` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | `18` Letter landscape pages | `f864b614d9751bc5bcf4f3191c8f52f8e07b8f6ab8ad634ecf4c4cd196dbb502` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html` | `13` sheets (`BR-00`..`BR-05b`) | `94ddc22db4cf46157f432b186246ece7a9512b3ef1088a73e4439859d95b540e` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | `13` Letter landscape pages | `7637301e9251ecfd83bb4dd06d7f86ceef5cfce39c0d75b431c3e360ea106652` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html` | `13` sheets (`H-00`..`H-04d`) | `c3c4561a4eb2887b7e0776e06173a8355bef14bbb1b3ef6eae05f9d621de999e` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | `13` Letter landscape pages | `3f647590312a0ec2508a3575af641c4ddb6b5051db48c696935df62bc350dfd5` |
| `src/build_sheet_sets.py` | Sheet paginator & schedules | `bc49afdcfab854375adcbbba6600e0bb6f97a461e49431d86a14e5781048c055` |
| `src/build_trim_update.py` | Figure & key-plan builder | `6c890c0cdf74b8739e67b7782147bbb17298358c41dafd02b3e68abe3ebe97db` |
| `src/details.py` | Section & detail SVG generator | `47943c19de5646ab157507a32023887852fc6387a018cc5edb98922562e80a73` |
| `src/pagekit.py` | Legend, frame row & CSS helpers | `e6fa26a716be904a3a53215785a696576965aa5957132f5e8a2416339535ebf3` |
| `src/trimdraw.py` | `1:1` room elevation SVG engine | `f85c6b55152543f6273effc043da68b9ae86fc80eaa928a47556712040705632` |
| `src/tools/check_sheet_sets.py` | Sheet & PDF verification gate | `d7a9f16220efcb729cbed98d3189e8a4773c49523acaa6ed468ef698ecc128be` |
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

## 4. Guided Plan `390×844` Page-Usefulness Audit (`20 / 20` Parts PASS)

**Preset mobile targets (`references/page-usefulness-audit.md`):**
- `Part 1` (Design, Room Map & Field Decisions): `<= 1.8` screens (`844 px`/screen), `<= 11` tappable controls, `<= 430` total visible words (including SVG callouts & footer buttons).
- `Parts 2..N` (Single-Wall Build Parts & Paint/Shopping List): `<= 2.4` screens, `<= 11` tappable controls, `<= 430` total visible words.
- **Mobile & Print Gates (`20 / 20` PASS):** `scrollWidth == 390` (`0` horizontal overflow), `100%` of tap targets `>= 44×44 px`, `0` SVG text overlaps or frame spills, `0` `"AFF"` / `"O.C."` / `"typ."` / project codes / decimals / `$` / SKUs outside final shopping part, single-part print (`Print part` button & `Cmd+P` on `#part-N`) prints only the active part in English without UI chrome, and full-file headless Chrome `--print-to-pdf` outputs `5 / 6 / 4 / 5` Letter pages `1:1`.

| Guided Plan | Part | Title | Screens (`390×844`) | Controls | Total Words | Min SVG px | Single-Part Print | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Living Room R3** | `Part 1` | Finished design & where to start | `1.41 / 1.8` | `10 / 11` | `305 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Living Room R3** | `Part 2` | South fireplace wall | `1.65 / 2.4` | `10 / 11` | `388 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Living Room R3** | `Part 3` | North wall (hallway opening to bay) | `1.64 / 2.4` | `10 / 11` | `397 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Living Room R3** | `Part 4` | West pocket-door wall (to Dining Room) | `1.65 / 2.4` | `10 / 11` | `356 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Living Room R3** | `Part 5` | Paint prep & shopping list | `1.82 / 2.4` | `10 / 11` | `390 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 1` | Finished design & where to start | `1.48 / 1.8` | `11 / 11` | `317 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 2` | South built-in buffet wall | `1.68 / 2.4` | `11 / 11` | `376 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 3` | North wall (hallway door to corner) | `1.66 / 2.4` | `11 / 11` | `378 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 4` | East pocket-door wall (to Living Room) | `1.67 / 2.4` | `11 / 11` | `344 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 5` | West window & Dining Subpanel wall | `1.68 / 2.4` | `11 / 11` | `375 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Dining Room R3** | `Part 6` | Paint prep & shopping list | `1.76 / 2.4` | `11 / 11` | `384 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Bedroom R4** | `Part 1` | Finished design & where to start | `1.41 / 1.8` | `9 / 11` | `305 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Bedroom R4** | `Part 2` | North headboard wall | `1.68 / 2.4` | `9 / 11` | `406 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Bedroom R4** | `Part 3` | South wall (opposite bed) | `1.57 / 2.4` | `9 / 11` | `324 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Bedroom R4** | `Part 4` | Dark paint prep & shopping list | `1.85 / 2.4` | `9 / 11` | `409 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Hallway R5** | `Part 1` | Finished design & where to start | `1.37 / 1.8` | `10 / 11` | `297 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Hallway R5** | `Part 2` | East entry wall (facing unit door) | `1.64 / 2.4` | `10 / 11` | `354 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Hallway R5** | `Part 3` | North doorway wall (Bath & Laundry doors) | `1.71 / 2.4` | `10 / 11` | `348 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Hallway R5** | `Part 4` | South gallery wall (three panels & outlet) | `1.69 / 2.4` | `10 / 11` | `372 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |
| **Hallway R5** | `Part 5` | Paint prep & shopping list | `1.80 / 2.4` | `10 / 11` | `399 / 430` | `7.94 px` | `1` sheet, `0` nav | **PASS** |

## 5. Open owner selections, field-tape checks, and author verification receipt

- **Open for Tisa (shown as open choices):**
  1. **Shared picture-frame moulding profile (one store choice for all four rooms):** Choice A (`about 1-1/4 in. × 3/8 in.` unfinished hardwood, Lowe's `105671`), Choice B (`1-3/4 in. × 9/16 in.` primed hardwood, Lowe's `158485`), or Choice C (`1-3/4 in. × 3/4 in.` unfinished hardwood, Lowe's `123318`), plus Bedroom middle chair-rail stock and Hallway `2-1/2 in.` gallery chair-rail stock.
  2. **Bay/panel options:** Living North `1 : 2 : 1` wide-middle vs `3` equal bays; Dining North `2` equal bays vs `3` equal bays; Bedroom North `Lower 2` behind bed vs plain wall; Hallway East entry panel single outline vs double inner outline; `8 in.` working gap above Living fireplace shelf and Dining buffet top.
  3. **Finish & device selections:** Horizontal receptacle cover-plate style; exact white color-drench shade/sheen (Living, Dining, Hallway) and exact dark color-drench shade/sheen (Bedroom) after room-light sample boards.
- **Author checks completed (`2026-12-17`):**
  - `check_sheet_sets.py`: `CHECKS PASS` (`0` findings across `1,527` Builder drawing labels + `src/*.py` hygiene).
  - `tools/check_print_sheets.py`: `PRINT SHEETS PASS (0 findings)` across all `8` HTML plans (`4` Builder + `4` Guided).
  - `tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` (including `check_wall_trim_dual_listing`, `build.py --check`, JS syntax, seed validation, and backend airlock).
  - Visual & Playwright inspection: all `61 / 61` Builder PDF pages + all `20 / 20` Guided PDF pages rendered at `150 DPI` and visually inspected; all `20 / 20` Guided parts verified at `390×844` mobile & single-part print; all `4` Crew Wiki routes (`#living-dining`, `#bedroom`, `#hallway`, `#paint-floors`) and `#doc:<id>` PDF/HTML viewers verified in Playwright.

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
