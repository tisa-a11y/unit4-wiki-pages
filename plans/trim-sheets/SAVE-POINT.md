# Trim plan sheets: save point — English Builder Plan reissue (draft in progress, 16 Dec 2026)

- **Status:** **DRAFT STAGED FOR OWNER REVIEW — DO NOT PUBLISH OR MERGE WITHOUT TISA'S GO** (`[RUL-20261206-11]`)
- **Bead:** `unit4-dm0`
- **Branch:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`
- **Authoring seat:** Google Antigravity (desktop app), Gemini 4 Carbon (High), conversation `2adc9125-d8bc-4fd0-9831-dcd664ad59ef`
- **Skills loaded:** `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36`), `unit4-plan-producer` (`2026-12-16-r17`), `builder-drawings` (`2026-12-16-r11`), `millwork-paneling-moulding` (`2026-12-08-r4`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `trade-carpentry` (`2026-12-04-r1`), `interior-designer` (`2026-12-16-r6`), `sf-code-check` (`2026-12-16-r7`), `using-git-worktrees` (`2026-12-04-r5`).

## 1. Handoff chain and preserved originals (off the sheets)

- **PM handoff brief:** `to-triage/2026-12-16_2341_claude-pm_Room-Trim-Plans-Reissue-Handoff.md` (from Unit 4 PM seat, Anthropic Claude Code, Claude Fable 5.2, session `26376188`).
- **Original Gemini write-up (14 Dec 2026, updated 15 Dec 2026):** `to-triage/_done/2026-12-14_tisa_owner_Trim-Builder-Plans-R3-R4-R5-Locked-EN-ES-Publish-Handoff.gdoc` (kept in place).
- **Original Gemini Dec 15 source & HTML bundle:** `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` (kept as filed; imported verbatim as commit `7550f49` on `trim-sheets-dec15-handoff`).
- **Live baseline on `origin/main`:** Dec 14 English set (`plans/trim-sheets/`).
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
| **Dining Room — West window and Dining Subpanel wall** | `DW` |
| **Bedroom — North headboard wall** | `Wall A` / `BED-A` |
| **Bedroom — East bay-window wall** (paint only) | `Wall B` |
| **Bedroom — South wall (shared with Living Room)** | `Wall C` / `BED-C` |
| **Bedroom — West entry and closet wall** (plain wall) | `Wall D` |
| **Hallway — East entry wall** | `Face E` / `H-E` / `Face A` |
| **Hallway — North doorway wall** | `Face L` / `H-L` / `Face B` |
| **Hallway — South gallery wall** | `Face R` / `H-R` / `Face C` |
| **Upper 1, Upper 2, Upper 3 / Lower 1, Lower 2, Lower 3** (left to right on each wall; `Overmantel` on Living South; `Over-buffet` on Dining South; `Upper 2 (over bed)` and `Lower 2 (behind bed, open)` on Bedroom North; `Entry panel`, `Middle panel`, `Panel 1..3` in Hallway) | `LN-U1..L3`, `LW-U1..L2`, `LS-U1..L3`, `DN-U1..L2`, `DE-U1..L2`, `DS-U1..L3`, `DW-U1..L2`, `H-A..H-F`, `C-U1..L3`, `E-1`, `L-P1..P3`, `R-1..R-3` |
| **Hallway corners named physically** (north-west inside corner; outside corner to north wall; north-east inside corner; south-east outside corner at Living Room return; south-west inside corner) | `P7`, `P0`, `P1`, `P4`, `P5` |
| **Bathroom door** (28 in. outward-swing) and **Laundry closet door** (Murphy bookcase door) | `Bath door A`, `Laundry door B` |
| **Room outlets named by wall and position** (`North wall outlet`, `East fireplace outlet`, `West fireplace outlet`; `North wall outlet`, `East buffet outlet`, `West buffet outlet`; `West bedside outlet`, `East bedside outlet`, `South baseboard outlet`; `South hallway outlet`) | `L-N1`, `L-S1`, `L-S2`, `O-1`, `O-2`, `O-3`, `B1`, `B2`, `B3`, `H1` |
| **Three open frame-moulding candidates (one owner pick at store for all four rooms):** (1) About 1-1/4 in. wide by 3/8 in. thick, unfinished hardwood (Lowe's item 105671); (2) 1-3/4 in. wide by 9/16 in. thick, primed hardwood (Lowe's item 158485); (3) 1-3/4 in. wide by 3/4 in. thick, unfinished hardwood (Lowe's item 123318) | `EverTrue 589-8WHW`, `OML43G-8FT`, `OML43-8FTWHW`, `Group 1..3` |

## 3. Language state

- **English only (`_EN.html` + `_EN.pdf`):** Rebuilding on this branch. Stale Dec 15 Spanish HTML files (`*_ES.html`) removed from this branch so nothing stale ships (originals remain preserved in `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` and commit `7550f49`). Spanish is built after owner approval and publish go.

## 4. How to change this plan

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
