# Trim plan sheets: save point — English Builder Plan reissue (draft staged 17 Dec 2026)

- **Status:** **DRAFT STAGED FOR OWNER REVIEW — DO NOT PUBLISH OR MERGE WITHOUT TISA'S GO** (`[RUL-20261206-11]`)
- **Bead:** `unit4-xtm` (`unit4-dm0` and `unit4-7b9` folded into `unit4-xtm` by root on `2026-12-17T08:07Z`)
- **Branch & Draft PR:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`, Draft PR `#72` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/72`)
- **UTC watermark:** `2026-12-17T08:48:00Z`
- **Authoring seat:** Google Antigravity (desktop app), Gemini 4 Carbon (High), conversation `2adc9125-d8bc-4fd0-9831-dcd664ad59ef` (`BEADS_ACTOR=ag-mbp-2adc9125`)
- **Skills loaded (`~/.gemini/config/skills/`):** `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36` + `references/plan-type-specs.md` + `references/review-checklist.md`), `unit4-plan-producer` (`2026-12-16-r17`), `builder-drawings` (`2026-12-16-r11`), `millwork-paneling-moulding` (`2026-12-08-r4`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `trade-carpentry` (`2026-12-04-r1`), `interior-designer` (`2026-12-16-r6`), `sf-code-check` (`2026-12-16-r7`), `using-git-worktrees` (`2026-12-04-r5`).

## 1. Handoff chain and preserved originals (off the sheets)

- **PM handoff brief:** `to-triage/2026-12-16_2341_claude-pm_Room-Trim-Plans-Reissue-Handoff.md` (from Unit 4 PM seat, Anthropic Claude Code, Claude Fable 5.2, session `26376188`; taken over on `unit4-xtm` by `claude-root-fable-5e5c842f`).
- **Original Gemini write-up (14 Dec 2026, updated 15 Dec 2026):** `to-triage/_done/2026-12-14_tisa_owner_Trim-Builder-Plans-R3-R4-R5-Locked-EN-ES-Publish-Handoff.gdoc` (Google Doc `17ERYzzUgiOgPXP0cVlISno6rDEpJPHCmGxFIK40OXKU`, kept in place).
- **Original Gemini Dec 15 source & HTML bundle:** `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` (kept as filed; imported verbatim as commit `7550f49` on branch `trim-sheets-dec15-handoff`).
  - **Exact starting files in commit `7550f49` built upon here:** `plans/trim-sheets/src/build_sheet_sets.py`, `plans/trim-sheets/src/build_trim_update.py`, `plans/trim-sheets/src/details.py`, `plans/trim-sheets/src/data/living-dining.json`, `plans/trim-sheets/SAVE-POINT.md`, and the baseline generator/data files from `63a5208` (`plans/trim-sheets/src/pagekit.py`, `plans/trim-sheets/src/trimdraw.py`, `plans/trim-sheets/src/tools/check_sheet_sets.py`, `plans/trim-sheets/src/data/bedroom.json`, `plans/trim-sheets/src/data/hallway.json`, `plans/trim-sheets/src/data/sheet-layout.json`, `plans/trim-sheets/src/data/unit-plan.json`), replacing the Dec 15 HTML outputs `plans/trim-sheets/{living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3,dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3,bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4,hallway/Unit4-Hallway-Trim-Plan-Sheets_R5}_EN.html` and removing the stale Dec 15 `*_ES.html` files on this branch (`es_translate.py` and `tools/update_wiki_documents_json.py` remain untouched for publish-time use).
- **Live baseline on `origin/main`:** Dec 14 English set (`plans/trim-sheets/`, PR `#61`).
- **PR `#24` cross-check (`unit4-xtm`):** Both items flagged on `unit4-xtm` from Draft PR `#24` are verified carried in full across this reissued set: (1) `100%` horizontal-only room receptacles (`4-1/2 in. × 2-3/4 in.` 1-gang plates in the `4 in.` reveal above the retained baseboard or reusing verified existing openings horizontally; `3` Living on Circuit 11, `3` Dining on Circuit 12 with `0` on the Dining Subpanel wall, `3` Bedroom on Circuit 11 reusing the South wall baseboard opening, `1` Hallway on South gallery wall opposite Bathroom on Circuit 12) and (2) Dining South permanent 3-bay built-in buffet (`145-11/16 in.` taped wall, `76-1/4 in. × 54-1/2 in.` top mantel over `72 in.` cabinet base, `DR-04` / `DR-04a`).
- **Required-by-code note (`plan-producer` §5):** These four Builder Plans apply surface picture-frame wall moulding and middle chair rails onto existing rooms without changing room layouts, openings, fixtures, or electrical circuit designs (existing room receptacle counts and positions come from the governing room specs and `electrical/SPEC.md` and are shown only for trim clearance and coordination).

## 2. Plain Name List (`plan-producer` §5 — record codes never printed on sheets)

Heights are measured in inches above the finished floor (`AFF`), aligned to the retained 9-1/2 in. baseboards and retained upper picture rails as they sit. Horizontal distances are measured in inches from each wall's named starting point (`0 in.` mark at the left corner or outer casing edge, facing the wall from inside the room).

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
| **Upper 1, Upper 2, Upper 3 / Lower 1, Lower 2, Lower 3** (left to right on each wall; `Overmantel` on Living South; `Over-buffet` on Dining South; `Upper 2 (over bed)` and `Lower 2 (behind bed)` on Bedroom North; `Entry panel`, `Middle panel`, `Panel 1..3` in Hallway) | `LN-U1..L3`, `LW-U1..L2`, `LS-U1..L3`, `DN-U1..L2`, `DE-U1..L2`, `DS-U1..L3`, `DW-U1..L2`, `H-A..H-F`, `C-U1..L3`, `E-1`, `L-P1..P3`, `R-1..R-3` |
| **Hallway corners named physically** (north-west inside corner; west outside corner; north-east inside corner; east outside corner at Living Room return; south-west inside corner) | `P7`, `P0`, `P1`, `P4`, `P5` |
| **Bathroom door** (28 in. outward-swing) and **Laundry closet door** (bookcase door) | `Bath door A`, `Laundry door B` |
| **Room outlets named by wall and position** (`North outlet`, `East flank outlet`, `West flank outlet`; `West bedside`, `East bedside`, `South baseboard outlet`; `Hallway outlet`) | `L-N1`, `L-S1`, `L-S2`, `O-1`, `O-2`, `O-3`, `B1`, `B2`, `B3`, `H1` |
| **Three open frame-moulding candidates (one owner pick at store for all four rooms):** (A) About 1-1/4 in. wide by 3/8 in. thick, unfinished hardwood (Lowe's item 105671); (B) 1-3/4 in. wide by 9/16 in. thick, primed hardwood (Lowe's item 158485); (C) 1-3/4 in. wide by 3/4 in. thick, unfinished hardwood (Lowe's item 123318) | `EverTrue 589-8WHW`, `OML43G-8FT`, `OML43-8FTWHW`, `Group 1..3` |

## 3. Reissued English Builder Plan artifacts and SHA-256 manifest (`61` pages total, `0` hand edits)

All drawings retain the `1-3/4 in.` candidate face width (`frame_face_nominal: 1.75`) and `100%` identical `(x0, x1, y0, y1)` frame coordinates from commit `7550f49`. Spanish `*_ES.html` files are excluded until owner approval of the English Builder Plans and explicit publish go (`[RUL-20261211]` English-first rule).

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

## 4. Open owner selections, field-tape checks, and author verification receipt

- **Open for Tisa (printed as `OPEN` on the sheets):**
  1. **Shared picture-frame moulding profile (one store choice for all four rooms):** Candidate A (`about 1-1/4 in. × 3/8 in.` unfinished hardwood, Lowe's `105671`), Candidate B (`1-3/4 in. × 9/16 in.` primed hardwood, Lowe's `158485`), or Candidate C (`1-3/4 in. × 3/4 in.` unfinished hardwood, Lowe's `123318`), plus Bedroom middle chair-rail stock and Hallway `2-1/2 in.` gallery chair-rail stock (`LR-06a`, `DR-07a`, `BR-05a`, `H-04c`).
  2. **Bay/panel options already shown on sheets:** Living North `1 : 2 : 1` centre-wide vs `3` equal bays (`LR-02`); Dining North `2` equal bays vs `3` equal bays (`DR-02`); Bedroom North `Lower 2` behind bed vs plain wall (`BR-02`); Hallway East entry panel single outline vs double inner outline (`H-01`); `8 in.` working gap above Living fireplace shelf (`LR-03`) and Dining buffet top (`DR-04`).
  3. **Finish & device selections:** Horizontal receptacle cover-plate style; exact white color-drench shade/sheen (Living, Dining, Hallway) and exact dark color-drench shade/sheen (Bedroom) after room-light sample boards.
- **Field-tape checks & active holds before cutting:** Untaped horizontal wall/pier spans (`Living North`, `Living West`, `Dining North`, `Dining East`, `Dining West`, `Bedroom North`, `Bedroom South`, `Hallway East/North/South`), Living Room `103-1/2 in.` vs `104 in.` local upper-rail check, Dining South side-gap endpoint re-tape (mantel ends vs cabinet base sides), Dining West former Kitchen doorway closure & Dining Subpanel cover/riser pins-only hold, Bedroom closet ceiling temporary attic-access hold, and Hallway South switch-height open wire-box electrician check.
- **Author checks completed (`2026-12-17`):**
  - `check_sheet_sets.py`: `CHECKS PASS` (`0` findings across `1,527` drawing labels; min HTML font `10.67 px`; `0` banned words/scripts/external assets).
  - `tools/check_print_sheets.py`: `PRINT SHEETS PASS (0 findings)`.
  - `audit_r36_and_specs.py`: `0` internal codes, `0` decimals, `0` prices, `0` provenance badges, `100%` identical `(x0, x1, y0, y1)` frame coordinates vs commit `7550f49`.
  - Plain Chrome CLI PDF parity: `17 / 18 / 13 / 13` pages matched `1:1`.
  - Visual inspection: all `61 / 61` PDF pages rendered at `150 DPI` via CoreGraphics and inspected page-by-page. Full Spec Conformance Table recorded on Draft PR `#72` and in `to-triage/2026-12-17_0050_antigravity_Room-Trim-Plans-Reissue-Draft-Report.md`.

## 5. How to change this plan

Edit the room data in `plans/trim-sheets/src/data/*.json` and the Python layout/drawing source in `plans/trim-sheets/src/` (`build_sheet_sets.py`, `build_trim_update.py`, `details.py`, `trimdraw.py`, `pagekit.py`), never the generated `.html` files directly. Rebuild and check from `plans/trim-sheets/`:

```bash
python3 -B src/build_sheet_sets.py --en-only --refit --pdf
python3 -B src/tools/check_sheet_sets.py
python3 ../../tools/check_print_sheets.py living-room/*_EN.html dining-room/*_EN.html bedroom/*_EN.html hallway/*_EN.html
```

Or print any single HTML to PDF with plain Google Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html
```
