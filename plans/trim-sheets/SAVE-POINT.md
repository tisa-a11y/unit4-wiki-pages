# Trim plan sheets: save point, 6 Dec 2026

**Status: staged, waiting for Tisa's review.** Not a cut, order or install release. Nothing here is published to the wiki or installed anywhere. Tisa decides on publishing.

This folder is one complete edition of the Unit 4 trim plan as three paged PDFs, with everything needed to change it and print it again. Bead `unit4-xtm`. Tisa asked for it on 6 Dec 2026: the first complete PDF and plan "has to be complete, kind of like a save point" [RUL-20261206-26], and it lives on GitHub so the next editor can edit the HTML and correct the PDFs through the repo [RUL-20261206-33].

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
| Living and Dining | R2 | `living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.pdf` | 22 |
| Bedroom | R3 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf` | 12 |
| Hallway | R4 | `hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf` | 10 |

44 pages in all. Letter landscape. Every sheet has a title block with a small key plan (the wall in red, an arrow for the way you look, north up), the scale and the sheet number. One wall per sheet, each wall drawn face on at 1/2 in. = 1 ft. Lettering is 8 pt or more. No pictures.

The numbered sheets are the 21 of the recommended sheet list. A sheet whose notes or details do not fit at readable size continues on a lettered sheet (LD-03a after LD-03). That is why 21 numbered sheets print as 44 pages.

**No wall has been taped.** Every size is from the October scan model or an earlier drawing. Each wall sheet says which in its SIZES box, and has blanks ( ____ ) for the tape numbers.

sha256 of the files in this save point:

```
e9541e309b30f9b7ea20542e9c1a7b5ce55cb4b534b34bcec254373c027046d4  living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.pdf
5286f931500818d7fc464beaf286552e6f8faf9877175c50770e284d76eeaa50  living-dining/Unit4-Living-Dining-Trim-Plan-Sheets_R2_EN.html
999ff31d1d9cc6d76e65ffab24faf249b7bb245d8ef0f631f3a294b190f687f2  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf
d82a8518e2afd65cbc9fce0417218af8647e33a0481aff47c78a8934665bac1a  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
4b3ad6af184781b55d32cc728efb503d03becb70593668a9c44fe30650bf54e2  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf
8bfbd78807eb1d3d28b2efe926b34cca1d14a04f2b70f4c8ef439332e2369235  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.html
```

Each HTML file is the exact source of the PDF beside it. It is static: no script, no outside file, every drawing inline. A PDF printed again from the same HTML has the same pages but a different hash, because Chrome writes the print time into the file. Compare page count and pages, not the PDF hash. The HTML hash does not change: the same data and code give the same bytes.

Source files (first 12 characters of sha256):

```
3d8581f7e692  src/build_sheet_sets.py
70a36ccfb486  src/build_trim_update.py
99d860524288  src/trimdraw.py
8164206c897b  src/details.py
2ffbf7600660  src/pagekit.py
7eb533bea278  src/tools/check_sheet_sets.py
a8c33c6aa8c3  src/data/living-dining.json
b5bda12dd370  src/data/bedroom.json
08974965c901  src/data/hallway.json
b6811ecbf661  src/data/unit-plan.json
e4975062a4ef  src/data/sheet-layout.json
```

## 2. Locked: printed on the sheets as accepted

Words in quotation marks are Tisa's own, from the rulings ledger. The ledger row is in the second column.

| What | Ledger row |
|---|---|
| Living and Dining: Option A, no middle chair rail. Bedroom: Option B with a 2 in. middle chair rail. | RUL-20261202-01 |
| Ready-made stock, no in-house milling: "we will buy, no milling". | RUL-20261202-04 |
| Outlets: "horizontal and centered in the 4" space margin between the baseboard and start of the trim". | RUL-20261204-10 |
| Lath and plaster walls: "remember that it's lathe and plaster". | RUL-20261204-10 |
| Or reuse an existing opening: "either the 4" band rule or re-use existing outlet positions where there are already holes, especially when they were placed in the baseboard". | RUL-20261204-12 |
| The Dining buffet is built in: "Yes, built-in". | RUL-20261204-22 |
| Her word for it is buffet. | RUL-20261206-08 |
| The buffet is centred on the Dining south wall: "it should be centered". | RUL-20261206-16 |
| The trim plan is the plan alone, with no concept pictures. | RUL-20261206-14 |
| The plan is issued as a static paged PDF. | RUL-20261206-07 |
| New room outlets are old-work boxes with Romex fished from the attic: "for the new circuits we will just fish the wire". Access is by attic drill-down or a local opening with a patch. | RUL-20261206-21 |

Nothing on the sheets says when wire is pulled.

Carried from the room specs, not from the ledger, and tagged REC on the sheets: the frame heights (Living and Dining lower frames 13-1/2 to 37 in., upper 41 to 99 in.; Bedroom rail 35 to 37 in.), keeping the original baseboard, casings and high rail, and fitting four separate pieces per frame on the wall.

## 3. Open: drawn to the recommendation and marked OPEN

Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item. On the sheets an open item is orange and dashed, and each PDF's cover lists its open items. "Row" is the row in the decisions short list (R2) that root holds for Tisa.

| Row | Open item | Recommended, not yet accepted | Where it is drawn |
|---|---|---|---|
| T1 | The sheet list | 21 numbered sheets in three PDFs (Living and Dining 11, Bedroom 5, Hallway 5), Letter landscape, one wall per sheet, 1/2 in. = 1 ft | every sheet |
| T2 | Dining south: frames around the buffet | Treat the buffet like the mantel: one lower and one upper frame each side at the normal room heights, and one frame centred over the buffet, 8 in. narrower than the buffet, starting 8 in. above its top | LD-07, LD-07a |
| T3 | Buffet top piece | Put the original piece back if it is found; do not buy a new one. The frame above starts from the highest point of the buffet | LD-07 |
| T4 | Hallway scheme | Rail from 39-1/2 to 42 in.; lower panels from 13-1/2 to 35-1/2 in.; one frame on the wide pier between the Bath and Laundry doors, the other piers rail only; a single outline at the entry | H-01, H-02, H-03 |
| T5 | Living south, long west side | Two equal frames, about 33-3/8 in. each | LD-03 |
| T6 | The reveal rule for every room | When a taped wall is not the drawn size, hold every 4 in. gap and let the frames change. Frames on one wall stay equal and share the difference; upper frames take any height difference. A frame under 12 in. wide becomes plain wall; one over about 60 in. splits in two | LD-01, BR-01; applied when tape numbers arrive |
| T7 | Dining west: the old Kitchen doorway | A dashed opening, infill planned, closure on hold; trim across it is dashed new work, fitted after the wall is closed | LD-08, LD-08a |
| T8 | Living bay wall | Paint only, no frames | LD-00b |
| T9 | Moulding profile | Try Ornamental Mouldings 589 in poplar first, 1-1/4 by 3/8 in. Hold a cut end against the original casing; it passes if it stands lower than the casing edge. If not, try House of Fara 719 the same way. The purchase stays Tisa's | LD-10b, BR-04c |
| T10 | Colour | Chantilly Lace in the Living room and Bedroom: flat ceiling, washable matte walls, satin enamel on woodwork and doors. The Hallway joins after two sample boards are looked at. The Dining room is not settled by this | covers; no sheet depends on it |

Also open, and outside the sheets: row T11, what happens to the two concept picture files and to the old R1 trim plan that shows them.

## 4. Holds shown on the sheets

- **Dining south (LD-07).** The buffet outline and the five frames are placeholders, not to scale. The sizes are blanks N1 to N6 (LD-07a) until the numbers arrive through Tisa. The placeholder outline is the middle half of the wall and half the nominal rail height. It is not taken from the October scan of the piece.
- **Dining west (LD-08).** The closure of the old Kitchen doorway, and the Dining Subpanel side-entry notch and wall closure.
- **Pocket piers (LD-04, LD-06).** No screws and no boxes in the pocket cavities.
- **Living south (LD-03).** Mantel width 60 in., shelf top 50 in. and centre 71 in. from the east return are assumed, with write-ins. The mantel trim hold is recorded as active.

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

All on 6 Dec 2026, on the files hashed in section 1.

| Check | Result |
|---|---|
| Build | 22, 12 and 10 sheets; no warnings |
| `check_sheet_sets.py`: every block and drawing inside its sheet; no title-block text cut short; lettering 8 pt or more; no two labels in a drawing overlap; no picture, link, script or outside file; no price, crew name, retired wording or private link; one PDF page per sheet, each 11 x 8.5 in. | PASS, 0 findings. Smallest lettering 10.66 CSS px, which is 8 pt |
| PDF route A against route B | Same page counts (22, 12, 10). All 44 pages pixel-identical at 100 dpi |
| Print with Chrome's headers and footers left on, standing in for the print dialog | Same page counts; all 44 pages pixel-identical. The print dialog itself was not driven by hand |
| A plain Python rebuild | Byte-identical HTML: in the working folder, in a bare copy holding only `src/`, and inside the repo clone |
| Every page opened as an image by the author | 44 of 44 |
| Edit tests in throwaway copies: a wall marked taped, a frame dropped, a frame added, a long note added, a wall length changed | The build did not stop; counts, schedules and title blocks followed; the warnings said what to look at |
| Privacy scan of this folder: prices, crew names, the retired Subpanel code, dates of shifts, weekday names, private links and IDs, e-mail addresses, machine paths | 0 hits in the HTML, Python, JSON and Markdown files |
| The wiki repo's `python3 tools/fast_preflight.py`, with this folder added | `"ok": true`, 28 JS files checked, exit code 0. The same result as before the folder was added |
| The wiki repo's own static privacy check over `plans/**` (in `tools/usability_gate.py`) | 0 failures |

Not done:

- **No independent review.** Only the author has looked at this edition. The repo rule asks for a non-author review from another model family before a substantive plan change goes to `main`.
- **No Spanish edition.** English only.
- **The text inside the PDFs was not scanned separately**; there was no PDF text extractor on the build Mac. The PDFs are prints of the scanned HTML, and their metadata holds only the title and Chrome's name.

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
| Covers, the locked and open boxes, sheet titles, captions, "How to read these sheets" | `src/build_sheet_sets.py`. One function per PDF: `living_dining()`, `bedroom()`, `hallway()`. Sentences used in more than one place are near the top: `OUTLET_LOCK`, `FISH_LOCK`, `T1`, `T6`, `T9`, `T10` |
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

Heights work the same way: `"y0"` and `"y1"` of each frame, and the height marks in `"ladder"` and `"pieces"`. The nominal room heights (baseboard top 9-1/2, high-rail underside 103) are in `"datums"` at the top of each file.

Living and Dining only: the builder compares walls LS, DN and DE with the scan numbers in `unit-plan.json` and warns when they differ. Marking the wall `"taped"` ends that warning. The mantel on LS is the entry in `"openings"` with `"kind": "mantel"` (`"x0"`, `"x1"`, and `"h"` for the shelf top). The assumed mantel width and casing width used in the checks are `"illustrative_mantel_in"` and `"implied_casing_in"` at the top of `living-dining.json`.

### 7.3 Add or drop a frame

1. In the wall's `"frames"` list, delete the frame's `{ ... }` entry, or add one such as `{"id": "LN-U4", "x0": 60, "x1": 80, "y0": 41, "y1": 99}`. Sizes are outside edge to outside edge. Keep the commas between entries right.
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
