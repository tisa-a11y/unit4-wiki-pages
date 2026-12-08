# Trim plan sheets: save point, 7 Dec 2026

**Status: HELD STAGED ONLY on Draft PR #24 (`[RUL-20261207-20]`, `0` trimwork pages published to `main`)** (`date -u`: `2026-12-08T02:25:00Z` · Draft PR #24 on branch `staged/trim-sheets-save-point-20261206` · cross-family reviewed `VERDICT: PASS` (`Blocking: None`) by Gemini 4 Carbon & Claude Opus 5.5 · **next action**: hold staged without publishing per Tisa's `17:58 PT` directive *"don't publish trimwork pages yet. we have some important updates coming up"* `[RUL-20261207-20]`, apply her upcoming updates when received, and await her final publish go `[RUL-20261206-11]`). Not a cut, order or install release. Nothing here is published to the live wiki or installed anywhere. Tisa decides on publishing.

This folder is one complete edition of the Unit 4 trim plan as three distinct, room-separated paged PDFs, with everything needed to change it and print it again. Beads `unit4-xtm`, `unit4-7b9`. Tisa asked for it on 6 Dec 2026: the first complete PDF and plan "has to be complete, kind of like a save point" [RUL-20261206-26], and it lives on GitHub so the next editor can edit the HTML and correct the PDFs through the repo [RUL-20261206-33]. Updated 7 Dec 2026 for Tisa's Dec 7 rulings [RUL-20261207-03, -05, -06, -10, -13, -14, -15, -17, -20, -21].

If you are the next editor, read section 7, "How to change this plan".

```
SAVE-POINT.md          this file
living-dining/         Living and Dining sheets: HTML and its PDF
bedroom/               Bedroom sheets: HTML and its PDF
hallway/               Hallway sheets: HTML and its PDF
src/                   the source: data (JSON) and generator (Python)
  data/                living-dining.json, bedroom.json, hallway.json, unit-plan.json, sheet-layout.json
  build_sheet_sets.py  the builder you run
  tools/check_sheet_sets.py
```

## 1. The three PDFs

| Set | Rev | PDF | Pages |
|---|---|---|---|
| Living and Dining | R2 | `living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.pdf` | 23 |
| Bedroom | R3 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf` | 12 |
| Hallway | R4 | `hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf` | 11 |

46 pages in all. Letter landscape. Every sheet has a title block with a small key plan (the wall in red, an arrow for the way you look, north up), the scale and the sheet number. One wall per sheet, each wall drawn face on at 1/2 in. = 1 ft. Lettering is 8 pt or more. No pictures.

The numbered sheets are the 21 of the recommended sheet list. A sheet whose notes or details do not fit at readable size continues on a lettered sheet (LD-03a after LD-03). That is why 21 numbered sheets print as 44 pages.

**No wall has been taped.** Every size is from the October scan model or an earlier drawing. Each wall sheet says which in its SIZES box, and has blanks ( ____ ) for the tape numbers.

sha256 of the files in this save point:

```
18105324e326875b8c852c81ebe95f85fdd3312f02f0c303c52fda3d4407f238  living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.pdf
e9de5286867fc09cb2388a2b06499191e872a5be99868257f9ba1a7310ba16e9  living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.html
23fc7a0c1a16349d1972808cfb7ceeb45534fa1f5c642aa5c88a6c488982bef6  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf
375384e8a86272c7ea5c8729ffda4aa37843c2341fe1433d70b8a02f38a0f067  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
5fdcd40e0cd13989a7c2378ba830c334c5917b0daac9edc25bfd27a0f5afaf3f  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf
ffc90430ba998634ab489ae9ae6e9f8bf6d59106f638688bc528a66fd46c9f12  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.html
```

Each HTML file is the exact source of the PDF beside it. It is static: no script, no outside file, every drawing inline. A PDF printed again from the same HTML has the same pages but a different hash, because Chrome writes the print time into the file. Compare page count and pages, not the PDF hash. The HTML hash does not change: the same data and code give the same bytes.

Source files (first 12 characters of sha256):

```
c3b71fd4d46e  src/build_sheet_sets.py
4111fa433b40  src/build_trim_update.py
e1f84c3558cf  src/trimdraw.py
0be26413157d  src/details.py
4f27fd4288da  src/pagekit.py
7eb533bea278  src/tools/check_sheet_sets.py
3db488a6436f  src/data/living-dining.json
f3b8b57a5b5d  src/data/bedroom.json
5fe15843fa3c  src/data/hallway.json
b6811ecbf661  src/data/unit-plan.json
5c76dd5bc75c  src/data/sheet-layout.json
```

## 2. Locked: printed on the sheets as accepted

Words in quotation marks are Tisa's own, from the rulings ledger. The ledger row is in the second column.

| What | Ledger row |
|---|---|
| Living and Dining: Option A, no middle chair rail (`0 LF` chair rail across all Living and Dining walls). Bedroom: Option B with a 2 in. middle chair rail. | RUL-20261202-01, RUL-20261207-17 |
| Distinct room-separated trim plan sets (Living Room + Dining Room, Hallway, Bedroom). | RUL-20261207-10 |
| Ready-made stock, no in-house milling: "we will buy, no milling". | RUL-20261202-04 |
| Outlets: "horizontal and centered in the 4" space margin between the baseboard and start of the trim". | RUL-20261204-10 |
| Lath and plaster walls: "remember that it's lathe and plaster". | RUL-20261204-10 |
| Or reuse an existing opening: "either the 4" band rule or re-use existing outlet positions where there are already holes, especially when they were placed in the baseboard". | RUL-20261204-12 |
| Living south (LS): two equal frame bays west of the fireplace mantel. | RUL-20261207-14 |
| Dining west (DW): zero outlets on the Dining Subpanel wall. | RUL-20261207-15 |
| Firm colour-drench decision: one white colour drench across walls, trim and ceilings (exact white shade and sheens open). | RUL-20261207-06, RUL-20261207-13 |
| 100% horizontal-only receptacle orientation across all room sheets (4-1/2 by 2-3/4 in. horizontal plate, whether new in the 4 in. gap or reusing an existing baseboard/band location): "The full trim plan doesn't have my updated horizontal only orientation for the receptacles". | RUL-20261207-03 |
| The Dining buffet is built in: "Yes, built-in". | RUL-20261204-22 |
| Her word for it is buffet. | RUL-20261206-08 |
| The buffet is centred on the Dining south wall: "it should be centered". | RUL-20261206-16 |
| The trim plan is the plan alone, with no concept pictures. | RUL-20261206-14 |
| The plan is issued as a static paged PDF. | RUL-20261206-07 |
| New room outlets are old-work boxes with Romex fished from the attic: "for the new circuits we will just fish the wire". Access is by attic drill-down or a local opening with a patch. | RUL-20261206-21 |
| Confirmed vertical field datums: baseboard height 9-1/2 in. (9.5 in.), floor to bottom of upper rail 104 in. (not 103 in.), clear wall space 94-1/2 in. (94.5 in.): "baseboard height is confirmed to be 9.5, but distance from floor to bottom of the upper chair rail is actually 104\" and not 103\". The wall space between the baseboard and upper chair rail is actually 94.5\"". | RUL-20261207-21 |
| Hold publication awaiting upcoming updates: "don't publish trimwork pages yet. we have some important updates coming up". | RUL-20261207-20 |

Nothing on the sheets says when wire is pulled.

Carried from the room specs, not from the ledger, and tagged REC on the sheets: the frame heights (Living and Dining lower frames 13-1/2 to 37 in., upper 41 to 100 in. = 59 in. keeping 4 in. reveal below the confirmed 104 in. upper rail under T6; Bedroom lowers 13-1/2 to 31 in., rail 35 to 37 in., uppers 41 to 100 in. = 59 in., raising Bedroom frame net takeoff by +1.00 ft from 143.17 ft to 144.17 ft), keeping the original baseboard, casings and high rail, and fitting four separate pieces per frame on the wall.

## 3. Open: drawn to the recommendation and marked OPEN

Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item. On the sheets an open item is orange and dashed, and each PDF's cover lists its open items. "Row" is the row in the decisions short list (R2) that root holds for Tisa.

| Row | Open item | Recommended, not yet accepted | Where it is drawn |
|---|---|---|---|
| T1 | The sheet list | 21 numbered sheets in three PDFs (Living and Dining 11, Bedroom 5, Hallway 5), Letter landscape, one wall per sheet, 1/2 in. = 1 ft | every sheet |
| T2 | Dining south: frames around the buffet | Treat the buffet like the mantel: one lower and one upper frame each side at the normal room heights, and one frame centred over the buffet, 8 in. narrower than the buffet, starting 8 in. above its top | LD-07, LD-07a |
| T3 | Buffet top piece | Put the original piece back if it is found; do not buy a new one. The frame above starts from the highest point of the buffet | LD-07 |
| T4 | Hallway scheme | Rail from 39-1/2 to 42 in.; lower panels from 13-1/2 to 35-1/2 in.; one frame on the wide pier between the Bath and Laundry doors, the other piers rail only; a single outline at the entry | H-01, H-02, H-03 |
| T6 | The reveal rule for every room | When a taped wall is not the drawn size, hold every 4 in. gap and let the frames change. Frames on one wall stay equal and share the difference; upper frames take any height difference. A frame under 12 in. wide becomes plain wall; one over about 60 in. splits in two | LD-01, BR-01; applied when tape numbers arrive |
| T7 | Dining west: the old Kitchen doorway | A dashed opening, infill planned, closure on hold; trim across it is dashed new work, fitted after the wall is closed | LD-08, LD-08a |
| T8 | Living bay wall | Paint only, no frames | LD-00b |
| T9 | Moulding profile | Try Ornamental Mouldings 589 in poplar first, 1-1/4 by 3/8 in. Hold a cut end against the original casing; it passes if it stands lower than the casing edge. If not, try House of Fara 719 the same way. The purchase stays Tisa's | LD-10b, BR-04c |
| T10 | Exact white shade & sheens | Locked one-white colour drench [RUL-20261207-06, -13]; exact white shade (recommended top pick: White Dove OC-17; sample against Pure White OC-64 and Swiss Coffee OC-45) and sheen ladder (flat ceiling, scrubbable matte walls and 1-1/4 in. picture frames, satin waterborne alkyd-urethane on baseboards, casings, 104 in. upper rail, doors, mantel and built-in buffet) stay open for Tisa | covers; no sheet depends on it |
| DN-1 | Dining north (DN) outlet count ("too many?" [RUL-20261207-05]) | Keep 1 horizontal outlet on Dining north (drop second outlet): the ~11-ft unbroken wall line between the Hall door and DE pocket opening satisfies the 6-ft spacing rule with 1 outlet | LD-00, LD-05, LD-09b |

Also open, and outside the sheets: row T11, what happens to the two concept picture files and to the old R1 trim plan that shows them (archived from active Wiki galleries per [RUL-20261207-17]).

## 4. Holds shown on the sheets

- **Dining south (LD-07).** The 3-bay built-in buffet elevation follows Dec 4 site photo `IMG_0788` (projecting flat top cornice, plinth rail, 3-shelf open side bays, and a full-width upper center cubby over 4 left drawers and 2 right open shelves, nominal ~56 in. tall, rising above the 37 in. lower-frame zone so `over-buffet` starts at `N3 + 8` up to `R − 4`) [RUL-20261207-05]. Its outer width `N2`, top height `N3` and the five frames remain placeholders (not to scale; blanks N1 to N6 on LD-07a) until the numbers arrive through Tisa. It is not taken from the October scan of the piece.
- **Dining west (LD-08).** The closure of the old Kitchen doorway, and the Dining Subpanel side-entry notch and wall closure.
- **Pocket piers (LD-04, LD-06).** No screws and no boxes in the pocket cavities.
- **Living south (LD-03).** Mantel width 60 in., shelf top 50 in. and centre 71 in. from the east return are assumed, with write-ins. Upright Dec 4 site photo `IMG_0786` confirms plain plaster above the ~50 in. mantel shelf up to the 104 in. upper rail (zero wood overmantel clash with `LS-U2`). The mantel trim hold is recorded as active.

## 5. How to rebuild

Run these from the folder that holds this file. Python 3 only; nothing to install.

**The HTML (plain Python):**

```
python3 -B src/build_sheet_sets.py
```

It reads `src/data/*.json` and writes the three `...Sheets..._EN.html` files into `living-dining/`, `bedroom/` and `hallway/`. It prints one line per sheet, then any WARNING lines. Read the warnings: they are written for the person who just edited the data.

**The PDFs, route A (the builder calls Google Chrome):**

```
python3 -B src/build_sheet_sets.py --pdf
```

**The PDFs, route B (Chrome alone, one file at a time):**

```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
```

`--user-data-dir` gives Chrome a throwaway profile, so the command also works while Chrome is open. It was proven with that flag. Without it the command was not run, because Chrome was open on the build Mac.

**The PDFs by hand:** open the HTML file in Chrome, choose Print, destination "Save as PDF". The paper size (Letter landscape), the zero margins and the background colours are set inside the HTML.

**The checks (need Chrome):**

```
python3 -B src/tools/check_sheet_sets.py
```

**Deciding again which block goes on which sheet (needs Chrome):**

```
python3 -B src/build_sheet_sets.py --refit --pdf
```

Without `--refit` the builder uses the stored layout in `src/data/sheet-layout.json`. Use `--refit` after an edit that makes a sheet fuller or emptier. If Chrome is installed somewhere else, set `CHROME=/path/to/chrome` first.

In the author's own working folder the three room folders sit one level down, in `trim-update/`. The scripts handle both layouts.

## 6. Checks run on this save point

Refreshed on 7 Dec 2026 (`2026-12-08T02:08:00Z`), on the files hashed in section 1.

| Check | Result |
|---|---|
| Build (`/usr/bin/python3` 3.9.6 + Python 3.14.7 `py_compile -W error`) | 23, 12 and 11 sheets (46 total); 0 warnings, 0 compile errors |
| `check_sheet_sets.py`: every block and drawing inside its sheet; no title-block text cut short; lettering 8 pt or more; no two labels in a drawing overlap; no picture, link, script or outside file; no price, crew name, retired wording or private link; one PDF page per sheet, each 11 x 8.5 in. | PASS, 0 findings across 46 pages and 1,534 drawing labels. Smallest lettering 10.66 CSS px (8.00 pt) |
| Plain headless Chrome `--print-to-pdf` rebuild | 23, 12, 11 pages (`792 x 612` pt Letter landscape) |
| `PDFKit` full-PDF text + non-stream + `Tj/TJ` airlock scan across all 3 PDFs (101,714 extracted chars) | PASS, 0 hits (`0` prices, `0` crew/vendor names, `0` shift dates/weekdays, `0` retired room/device codes, `0` Todoist IDs, `0` banned words, `0` `"orientation not measured"`) |
| 150 DPI PNG rasterization of all 44 pages and direct visual inspection of all changed sheets (`LD-00`, `LD-00a`, `LD-02`, `LD-03`, `LD-03a`, `LD-04`, `LD-05`, `LD-06`, `LD-07`, `LD-07a`, `LD-08`, `LD-09`, `LD-09a`, `LD-09b`, `BR-00`, `BR-00a`, `BR-02`, `BR-03`, `BR-04`, `BR-04a`, `BR-04b`, `H-00`, `H-00a`, `H-02`, `H-03`) | PASS: 100% horizontal-only receptacle symbols, zero chair rail in Living & Dining, accurate 3-bay built-in buffet elevation on `LD-07` matching `IMG_0788`, solid locked `T5` west mantel frames, zero `Dining Subpanel`-wall outlets, firm white colour-drench note, zero text/line overlaps |
| Cross-family independent reviews (`Gemini 4 Carbon` + `Claude Opus 5.5` Re-Review) | `VERDICT: PASS` (`Blocking: None`) in `04 Reviews/2026-12-07 Claude-CrossFamily Crew-Wiki Walls-and-Floors Room-Separated-Trim and Bathroom-Plans Re-Review.md` |
| The wiki repo's `python3 -B tools/fast_preflight.py` | `"ok": true`, 28 JS files checked, exit code 0 |
| The wiki repo's 9-gate `.githooks/pre-push` (`tools/pre_push_gate.py`) | Run in full on branch push |

Not done / Held:

- **Held staged per Tisa `[RUL-20261207-20]` (`2026-12-07 17:58:43 PT`):** *"don't publish trimwork pages yet. we have some important updates coming up"*. Do NOT merge to `main` until Tisa shares her upcoming updates and gives her explicit publish go [RUL-20261206-11].
- **No Spanish edition.** English only.

## 7. How to change this plan

Written for someone who can edit text files and run one Python command, with no build tools.

**The rule.** The data (`src/data/*.json`) and the generator (`src/*.py`) are the source. The HTML and PDF files are made from them. Change the source, rebuild, print. A direct edit to a generated HTML file is allowed for a quick correction, and it must be listed in section 9, because the next generator run would otherwise drop it.

### 7.1 Where things are

| To change | Edit |
|---|---|
| A wall's numbers | `src/data/living-dining.json` (walls LN, LW, LS, DN, DE, DS, DW), `src/data/bedroom.json` (walls A, C), `src/data/hallway.json` (faces E, L, R; L2 is the other reading shown on H-02a). Find the wall by its `"id"` |
| The words in a wall's SIZES box | that wall's `"source_line"` |
| The notes beside a wall | that wall's `"sheet_notes"` |
| Words inside a wall drawing | that wall's record: `"length_label"`, `"cl_label"`, `"label"`, `"label_lines"`, `"lines"`, `"tags"`, `"notes_on_wall"`. Search the file for the words you see on the sheet |
| Covers, the locked and open boxes, sheet titles, captions, "How to read these sheets" | `src/build_sheet_sets.py`. One function per PDF: `living_dining()`, `bedroom()`, `hallway()`. Sentences used in more than one place are near the top: `OUTLET_LOCK`, `FISH_LOCK`, `COLOUR_LOCK`, `T1`, `T6`, `T9`, `T10` |
| Outlet cards, frame schedules, the method list, key plan labels | `src/build_trim_update.py`, functions `bedroom_page()`, `living_dining_page()`, `hallway_page()` |
| Words inside the detail drawings (heights, corners, rough-in, plate position) | `src/details.py` |
| Legend entries | `src/pagekit.py` |
| Line styles and colours; how a wall is drawn | `src/trimdraw.py`. In `FRAME_STYLE`, `"proposed"` is the orange dashed OPEN style |
| Which block sits on which sheet | `src/data/sheet-layout.json`. Written by `--refit`; it can also be edited by hand (7.5) |
| The floor outline in the key plans | `src/data/unit-plan.json`. It comes from the scan model. Leave it alone |

All sizes are inches. `x` runs along the wall from station 0. `y` is height above the finished floor.

A note in `"sheet_notes"` starts with a tag in double braces. The ones in use: `{{rec}}` recorded, `{{inf}}` worked out, `{{unk|WRITE IN}}` a number to write in, `{{obs|PHOTO}}` seen in a photo, `{{model|SCAN}}` from the scan model, `{{prop|OPEN}}` recommended and not accepted, `{{lock|LOCKED}}` decided by Tisa, `{{hold}}` on hold. Put `LOCKED` only on a decision that has a ledger row, and put quotation marks only round Tisa's exact words.

### 7.2 Write in a tape measurement

A wall record holds its widths as plain numbers. Nothing spaces itself again.

1. **Record the number.** In the wall's `"sheet_notes"`, find the WRITE IN note and replace the blank `____` with the number. Do the same for a blank inside the drawing: search for `____` in that wall's record.
2. **Mark the wall taped.** Add a line to the wall record with your own number and date, for example `"taped": "121-1/4 in., 12 Dec 2026",`. The cover count ("Measured walls in this room: 1 of 2"), the "How to read" box, the title blocks and the tape list on LD-10a follow from it.
3. **Rewrite `"source_line"`** so the SIZES box says which numbers are now tape numbers. The builder warns while that line still says "not a tape".
4. **If the taped width is not the drawn width, redraw the wall.** Change:
   - `"length"`, and the words under the drawing in `"length_label"` (and `"length_label_print"` where the wall has one);
   - `"cl"` and `"cl_label"`, if the wall has a centre line;
   - `"x0"` and `"x1"` of each frame in `"frames"`;
   - `"chain_edges"`, the dimension row under the drawing: it rises from 0 to the wall width through every frame edge;
   - in the Bedroom and Hallway, `"x1"` of a full-length rail in `"rails"`;
   - `"x"` of an outlet in `"devices"` that sits on the centre line.

   How the frames change is the reveal rule, row T6, which is still open. A wall redrawn by that rule is still a recommendation.
5. Rebuild, read the warnings, and look at that wall's sheet.

Heights work the same way: `"y0"` and `"y1"` of each frame, and the height marks in `"ladder"` and `"pieces"`. The nominal room heights (baseboard top 9-1/2, upper-rail underside 104) are in `"datums"` at the top of each file.

Living and Dining only: the builder compares walls LS, DN and DE with the scan numbers in `unit-plan.json` and warns when they differ. Marking the wall `"taped"` ends that warning. The mantel on LS is the entry in `"openings"` with `"kind": "mantel"` (`"x0"`, `"x1"`, and `"h"` for the shelf top). The assumed mantel width and casing width used in the checks are `"illustrative_mantel_in"` and `"implied_casing_in"` at the top of `living-dining.json`.

### 7.3 Add or drop a frame

1. In the wall's `"frames"` list, delete the frame's `{ ... }` entry, or add one such as `{"id": "LN-U4", "x0": 60, "x1": 80, "y0": 41, "y1": 100}`. Sizes are outside edge to outside edge. Keep the commas between entries right.
2. For a frame that is recommended and not accepted, add `"status": "proposed"`. It is then drawn orange and dashed.
3. Update `"chain_edges"` so the dimension row lists the edges that are left.
4. Rebuild. The frame schedules, the frame counts and each outlet card's "trim in front of this bay" follow by themselves. In the Bedroom the builder notes that the frames no longer match the earlier recorded count; that is a note, not a stop.
5. Dining south has no frames to add or drop yet: see 7.6.

### 7.4 Change wording

Find the file in 7.1, change the words, rebuild. A longer note can push a sheet past its title block: see 7.5.

### 7.5 When a sheet gets too full or too empty

The builder does not measure text. It puts each block where `src/data/sheet-layout.json` says. After an edit that adds lines:

- **Look at the sheet on screen.** Open the HTML in a browser. Anything that no longer fits is shown running past the sheet edge or over the title block. It is never hidden on screen. In the PDF it would be cut off, so look before printing.
- **With Chrome:** run `python3 -B src/build_sheet_sets.py --refit`. Chrome tries each block and keeps it on a sheet only if it fits there; the rest moves to a lettered continuation sheet. Then run the checks.
- **Without Chrome:** edit `sheet-layout.json` by hand. It has one part per PDF (`ld`, `br`, `h`), then one list per numbered sheet. Each entry in a list is one printed sheet, such as `{"sid": "BR-03", "title": "...", "blocks": [0, 1, 2]}`; the numbers are that numbered sheet's blocks in order. Move the last number to the next entry of the same list, or add an entry such as `{"sid": "BR-03a", "title": "Wall C: notes", "blocks": [5]}`. The sheet list on the cover and the "n of N" numbers follow.

A new note or block that the layout file does not know is put at the end of its sheet, with a warning.

The fit was decided with the fonts of the build Mac (Helvetica Neue). On a machine with other fonts, look at every sheet or run `--refit`.

### 7.6 Releasing the Dining south hold

Dining south (wall DS) is the one wall where a data edit alone is not enough. While it is on hold, the builder stops, in words, if its `"frames"` list is not empty or its placeholder is switched off. When the numbers N1 to N6 are in and Tisa has accepted the layout (rows T2 and T3):

1. In `living-dining.json`, wall `DS`: put the real frames in `"frames"` and empty `"diagram_frames"`; give `"builtin"` its real `"x0"`, `"x1"` and `"top"` and set `"placeholder"` to false; add `"chain_edges"`; rewrite `"hold_lines"`, `"notes_on_wall"`, `"sheet_notes"`, `"dim_rows"` and `"source_line"`.
2. In `src/build_trim_update.py`, function `living_dining_page()`: remove the four `hard(..., ds_msg)` lines.
3. In `src/build_sheet_sets.py`, function `living_dining()`: change sheet LD-07's hold text and scale note; remove or rewrite the LD-07a blocks (the N1 to N6 table, the rule steps, the placeholder box); in the Dining schedule add `DS` to the wall list and to `klass`, and remove the fixed "HOLD: blanks N1 to N6" row.
4. Rebuild with `--refit`, run the checks, and look at LD-07, LD-07a and LD-10a.

This is a code change as well as a data change. Have it reviewed.

### 7.7 After any change

1. Rebuild the HTML. Read the warnings.
2. Look at the changed sheets on screen.
3. Print the PDFs (route A, route B or by hand) and compare the page counts with the sheet counts the builder printed.
4. If Chrome is at hand, run the checks.
5. Update this file: the hashes and page counts in section 1, anything that moved between sections 2 and 3, and section 9.
6. A change to a construction fact starts in the room's governing spec, not here.

## 8. Limits of this edition

- No tape numbers. Living north is drawn at 124 in., a note on the 2 Nov design drawing, while the scan model reads 127-13/16 in. Living west is drawn at 140 in., a schematic, while the scan reads 142-9/16 in. Both numbers are printed on those sheets. Neither wall was redrawn from the scan.
- The Dining south recommendation (row T2): root told the author on 6 Dec that the oversight seat was still checking two points of it, 8 in. against 4 in. above the buffet and the number of upper frames. No change had reached the author when this was written.
- Seen in the 14 Oct photos and noted in words, not drawn: wall switches on Living north and Dining north, the hearth, an opened plaster patch on Hallway face L, and the state of the lower wall on Dining north.
- Three sheets are mostly empty: LD-01a, LD-04a and BR-01b.
- A few thin lines cross a label and stay readable: the centre line on LD-03a and LD-07, the door meeting line on LD-04 and LD-06, and the guide lines on H-04.
- 44 pages is a lot to read. Tisa has since asked for plan PDFs to be packaged into smaller groupings [RUL-20261206-36]. That regrouping is planned separately and is not applied here.
- The earlier scrolling web pages of the trim plan (the 4 Dec draft) are not part of this edition and are not in this folder.
- `src/build_trim_update.py` still holds the code of those earlier pages. The sheet builder runs it in memory and takes drawings, schedules and outlet cards from it.

## 9. Hand edits not yet in the data

None.

When you correct a generated HTML file directly, add a line here: the date, the file, the sheet, what you changed and why. Remove the line once the same change is in `src/` and the files are rebuilt.
