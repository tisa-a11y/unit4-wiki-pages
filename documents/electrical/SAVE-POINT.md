# SAVE POINT · Unit 4 whole-unit electrical plans · panel schedule and panel view

Date: 2026-12-06. Branch `feat/whole-unit-electrical-master-20261204`. This is a staged save point. Nothing here is
published or installed; the owner decides on publishing. The commit is the one that contains this file:
`git log -1 --format=%h -- documents/electrical/SAVE-POINT.md`.

The edition is complete: every sheet has its HTML source and its PDF. What the owner has decided is printed as accepted
with its row in the owner rulings file. What is not decided is printed as open, with one recommendation, and the drawings
are drawn to that recommendation and say so. A later editor builds on this.

## 1. Locked (printed as accepted)

| What | Owner row |
|---|---|
| Two room receptacle circuits: space 17 for the four dining room receptacles, space 10 for the bedroom, hallway and living room. The Dining Subpanel schedule is 16 circuits (14 settled, 2 by NEXT) and 4 spares (11, 18, 19, 20). | RUL-20261206-21 |
| The ten new room outlets in closed walls get Romex fished into old-work boxes. No empty tube in any wall. | RUL-20261206-21 |
| That Romex is pulled to the attic junction box now and left unconnected: no splices made up in that box, nothing landed at the breaker, ends capped and tagged. Nothing is connected or energized. | RUL-20261206-22 |
| More than one spare conduit to the spare breaker spaces of the Dining Subpanel. Metal conduit, no smurf tube (ENT) in a wall or the attic. | RUL-20261206-22, RUL-20261206-23, RUL-20261206-12 |
| Kitchen entry: two dimmers in a 2-gang box, one for the main ceiling light and one for the sink pendants. | RUL-20261206-24 |
| No under-cabinet lighting. | RUL-20261206-25 |
| Wiring is NM cable (Romex) for every circuit. | RUL-20261204-31 |
| One lighting circuit (9) for everything except the bathroom; laundry receptacle on its own circuit (14); space 12 is the smoke and CO alarms only; the laundry closet light stays on its old circuit; the panel has one name, Dining Subpanel. | RUL-20261204-11, -12, -13, -14, -26 |

Hold 1 ("no wire pull yet for the room receptacle circuits") is printed exactly as it was. The owner's later dated
sentence is printed beside it. The two read against each other; see open item 4.

## 2. Open (printed as "OPEN: recommended ...; not yet accepted")

All six are in one Open items block (master set sheet E-02A, sheet 4 of 5; Dining Subpanel plan sheet DS-04) and at the
place each applies.

1. OPEN: recommended two 1-1/4 in. EMT for the spare conduits, sized by the electrician; not yet accepted. *Where it shows: sheet 1, Top 9 and 10; this sheet; sheet 5, step 9.*
2. OPEN: recommended the cable entry pairs and order drawn on sheet 1; not yet accepted. Settled by photographing the can (field steps 1 to 4). *Where it shows: sheet 1 drawing; sheet 2 column “Enters by”.*
3. OPEN: recommended one marked position for the room receptacle junction box on the attic spine, with the dining junction box at or beside it, before any Romex is cut to length; not yet accepted. Two positions are on file. *Where it shows: this sheet; attic view, phase 2.*
4. OPEN: recommended that hold 1 be reworded to hold the connecting only, since the owner now has the wire pulled to the box; not yet accepted. Hold 1 is printed unchanged. *Where it shows: Holds, sheet 3.*
5. OPEN: recommended the same arc-fault breaker type as space 10 for space 17; not yet accepted. No breaker for space 17 is on the materials record. *Where it shows: sheet 2, space 17.*
6. OPEN: recommended both sink pendants on one of the two kitchen entry dimmers, as drawn; not yet accepted. Her words say “pendant light”. *Where it shows: lighting sheet E-06A.*

Also on hold, unchanged: the 80 A feeder from the existing panel (side, knockout and wall notches not chosen; no cutting
and no wall closure until the feeder check clears).

The size of the spare conduits is the electrician's sizing. The owner asked for more than one conduit; she has not
confirmed a count above one or a size.

## 3. The files

| Document | HTML source | HTML sha256 | PDF (derived) | Pages | PDF sha256 |
|---|---|---|---|---|---|
| Whole-unit electrical master set (EN) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | `607dc5ba13c5e06567618535229810b5a614a38ae21c07e9c7b79b8e94c8447a` | `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf` | 16 | `f8b3b4fd158c7cbfa0a49b6358fe3a2baaaa36e246874ca8af61e5510b4b2216` |
| Dining Subpanel plan (EN) | `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html` | `8611b39bd62435cb1226293b41dee66a680dbe39a3a5c1387d13478ed2b65c7b` | `wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf`<br>`documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf` | 7 | `95ff7cab7095366a7028679abd30bd31517d0228438096d604dbe1fe3cb66419` |
| Kitchen walk-in electrical playbook (EN) | `documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.html` | `fa464e853138a3bf7482d7ddf62522dd9b56aa6efa93777b4c26b2fde696ed2e` | `wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf`<br>`documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf` | 5 | `834e06641cdb109ba2c3b82b74e05e32caa01724112f95c3c81168427bd598c0` |
| Whole-unit electrical master set (ES) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | `52c2c69efdedd435025f5e2802689da48c168aa0771250ed4ed9509074889815` | `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf` | 16 | `0010193cf2c9896cf985c14e7b102272e8e9ccf6c209e0ff7b81389a888c31ac` |
| Dining Subpanel plan (ES) | `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.html` | `f4daada1ec3d084c7e8f78cd3695dbc3c4ee4ac5d92366eda1fa8648641f8e6d` | `wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.pdf`<br>`documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.pdf` | 7 | `78b55aae2e6b74662e2795ccb63a712e0f5fa7e26e450792346153d59b4e07c4` |
| Kitchen walk-in electrical playbook (ES) | `documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.html` | `5079328a4107c5d12a9354289d7129a5b48125db3fa5d64cc35f42adb6c95fa0` | `wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf`<br>`documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf` | 5 | `10b4c9c59bbd4953115b4ee7181a65ab13f9cf46c2b5e1f9c48fd2fb054522a5` |

A rebuilt PDF has a new sha256 every time (the file carries its creation time). Compare page counts and look at the pages.

Each HTML prints on its own: drawings are inline, and no picture, font or script is loaded from another file. Nothing has
to travel with an HTML file.

Standalone copies of the two panel drawings (same drawings as inside the HTML, for use elsewhere):

- `documents/electrical/panel-view/Dining-Subpanel_cable-entries_EN.svg` · `2709a19390075c44`
- `documents/electrical/panel-view/Dining-Subpanel_cable-entries_ES.svg` · `415f289b5c543c21`
- `documents/electrical/panel-view/Dining-Subpanel_panel-front_EN.svg` · `dc50ffa198118eb2`
- `documents/electrical/panel-view/Dining-Subpanel_panel-front_ES.svg` · `97ea79e2296937dc`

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
| `python3 tools/panel_view.py check` | PASS. 16 circuits (14 settled, 2 by NEXT) and 4 spares (11, 18, 19, 20). 12 generated blocks and 4 drawings match the schedule. |
| Same check with one amp cell changed in the Dining Subpanel plan | FAIL, as it should: "block 'ds-panel' differs from the schedule" |
| Same check with a wrong circuit count sentence added to the electrical page | FAIL, as it should: the count is compared with the schedule |
| Same check with one label changed in a drawing file | FAIL, as it should: "drawing differs from the schedule" |
| `python3 tests/test_panel_view.py` | 5 of 5 ok |
| `python3 tools/fast_preflight.py` | ok true, 29 script files checked |
| Airlock on the master data (`renovation_accounting.py validate-airlock`) | exit 0, airlock verified |
| Page counts, Chrome-only route and Playwright route | the same on both: master set 16, Dining Subpanel plan 7, kitchen playbook 5, in English and Spanish. Paper 11 by 8.5 in. on every page. |
| Each sheet fits its page (measured in print layout) | all 16 + 7 + 5 sheets fit, English and Spanish |
| The two interactive plans load their data (headless Chrome, both plans opened, the nine field steps and the spare conduit text read back) | loaded |
| Text size | no text under 8 pt on the five panel sheets (E-02A), DS-01 to DS-05, E-04A and the four E-06A sheets |
| Pages opened and looked at by the author | all 16 master sheets and all 7 Dining Subpanel sheets in English; in Spanish the panel drawing sheet, the open items sheet and the room-light sheet |

## 6. Not done at this save point

- **Text under 8 pt remains** in the drawings on master sheets E-01, E-02, E-03, E-04, E-05 and E-06, on DS-06 and DS-07,
  and on the five kitchen playbook sheets (smallest about 3.3 to 5.3 pt). These drawings are scaled down to fit and need a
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

## 9. Hand edits not yet in the data

None at this save point. Every generated block and drawing matches the data (the check passes).

When you make a direct edit inside a generated block or to a generated SVG, add a line here: date, file, sheet, what
changed. Remove the line once the same change is in the master data or the generator.
