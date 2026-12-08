# Trim plan sheets: save point, 7 Dec 2026

**Status: HELD STAGED ONLY on Draft PR #24 (`[RUL-20261207-20]`, `0` trimwork pages published to `main`)** (`date -u`: `2026-12-08T03:39:20Z` · Draft PR #24 on branch `staged/trim-sheets-save-point-20261206` · **four separate individual-room PDFs (`[RUL-20261207-23]`: Living Room 16pp, Dining Room 18pp, Bedroom 12pp, Hallway 11pp = 57 pages)** incorporating Tisa's `104"` upper-rail / `94.5"` clear wall space (`[RUL-20261207-21]`) field-taped Living South 3-upper / 2-lower fireplace wall (`[RUL-20261207-26, -27]`), and field-taped Dining South 3-bay built-in buffet (`[RUL-20261207-22, -25, -26]`) · **next action**: hold staged without publishing per Tisa's `17:58 PT` directive *"don't publish trimwork pages yet. we have some important updates coming up"* `[RUL-20261207-20]` and await any remaining updates + her final publish go `[RUL-20261206-11]`). Not a cut, order or install release. Nothing here is published to the live wiki or installed anywhere. Tisa decides on publishing.

This folder is one complete edition of the Unit 4 trim plan as **four separate individual-room paged PDFs** (`Living Room`, `Dining Room`, `Bedroom`, `Hallway`), with everything needed to change it and print it again. Beads `unit4-xtm`, `unit4-7b9`. Tisa asked for it on 6 Dec 2026: the first complete PDF and plan "has to be complete, kind of like a save point" [RUL-20261206-26], and it lives on GitHub so the next editor can edit the HTML and correct the PDFs through the repo [RUL-20261206-33]. Updated 7 Dec 2026 for Tisa's Dec 7 rulings [RUL-20261207-03, -05, -06, -10, -13..15, -17, -20..23, -25..27].

If you are the next editor, read section 7, "How to change this plan".

```
SAVE-POINT.md          this file
living-room/           Living Room sheets: HTML and its PDF (LR-00..LR-06, 16 pages)
dining-room/           Dining Room sheets: HTML and its PDF (DR-00..DR-07b, 18 pages)
bedroom/               Bedroom sheets: HTML and its PDF (BR-00..BR-04, 12 pages)
hallway/               Hallway sheets: HTML and its PDF (H-00..H-04, 11 pages)
src/                   the source: data (JSON) and generator (Python)
  data/                living-dining.json, bedroom.json, hallway.json, unit-plan.json, sheet-layout.json
  build_sheet_sets.py  the builder you run
  tools/check_sheet_sets.py
```

## 1. The four individual-room PDFs

| Room Set | Rev | PDF | Pages |
|---|---|---|---|
| Living Room | R2 | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf` | 16 |
| Dining Room | R2 | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf` | 18 |
| Bedroom | R3 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf` | 12 |
| Hallway | R4 | `hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf` | 11 |

57 pages in all (`25` numbered sheets: Living Room `7`, Dining Room `8`, Bedroom `5`, Hallway `5`). Letter landscape. Every sheet has a title block with a small key plan (only that set's room tinted, the wall in red, an arrow for the way you look, north up), the scale and the sheet number. One wall per sheet, each wall drawn face on at 1/2 in. = 1 ft. Lettering is 8 pt or more. No pictures.

**Measured walls:** Living south (`LS`, `LR-03`) carries Tisa's `[RUL-20261207-26, -27]` fireplace tape read (`170"` wall, `65" × 48-1/4"` mantel shelf, `58-3/4"` calculated body, `55-5/8"` body flanks, `120"` ceiling, locked `3` upper / `2` lower approximate *"hold 4 in, cut to fit on site"* frames, with `103-1/2"` vs `104"` Living rail flagged for re-tape), and Dining south (`DS`, `DR-04`) carries Tisa's `[RUL-20261207-22, -25, -26]` `76-1/4" × 54-1/2"` 3-bay built-in buffet drawn on the `146"` mantel-end working assumption (*"hold 4 in, cut to fit on site"* with gap endpoints, `72"` body & full wall flagged to re-tape). Retained `9-1/2"` baseboard and `104"` upper-rail underside (`94-1/2"` clear `[RUL-20261207-21]`) are owner-confirmed field datums. All other wall widths come from the October scan model or an earlier drawing, with blanks (`____`) for tape numbers.

sha256 of the files in this save point:

```
3a28cd86f87c07723db23c9522b915e66ab8b1ff1ea9ecbaf8059dbf0c3d0487  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf
c955005962bc9d741936443a468e3e7665d6c533b080b4fdf1d014a4a5e11b65  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.html
9b7b1973e5f19e9ccfdacd8c6ac58284cf3b4d4b1b304b838827a10cb23a4f73  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf
21965ec8660e4f602603608a3e0f48fbd7afedca626750b87b799eb8e7073ed8  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.html
84d861248c6f1e3f7b61aae5fb6bf530883aade90496ec50869307cb40903a8e  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf
909deeb1088b9fb6558794587b0a4ae2010344ba8c48128a8be04f2304164331  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
e19a7679ca36a84a7e361ea70851f97699cb02cf31faadb7c1fa58a4254b789b  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf
99acedf72ec780b2f8fe5f2341033017014cfd80549c04b4bf42cdeb36c52587  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.html
```

Source files (first 12 characters of sha256\):

```
dbe7bde92a47  src/build_sheet_sets.py
aabd40407992  src/build_trim_update.py
099ce6cbe663  src/details.py
4f27fd4288da  src/pagekit.py
821f38d9479c  src/trimdraw.py
99db0477f79f  src/tools/check_sheet_sets.py
f3b8b57a5b5d  src/data/bedroom.json
5fe15843fa3c  src/data/hallway.json
65296251d390  src/data/living-dining.json
5a9379b2289a  src/data/sheet-layout.json
b6811ecbf661  src/data/unit-plan.json
```

## 2. Locked: printed on the sheets as accepted

| What | Ledger row |
|---|---|
| Four separate individual-room trim plan PDFs (Living Room, Dining Room, Hallway, Bedroom): "two separate rooms". | RUL-20261207-10, RUL-20261207-23 |
| Living Room and Dining Room: Option A, no middle chair rail (`0 LF` chair rail). Bedroom: Option B with a 2 in. middle chair rail. | RUL-20261202-01, RUL-20261207-17 |
| Confirmed vertical field datums: baseboard 9-1/2 in., floor to underside of upper rail 104 in. (retiring 103 in.), clear wall space 94-1/2 in. (retiring 93-1/2 in.). | RUL-20261207-21 |
| Dining south 3-bay built-in buffet field-taped: 76-1/4 in. top mantel = 72 in. base + 2-1/8 in. overhangs, 54-1/2 in. high (49-1/2 in. to 104 in. rail; 65-1/2 in. to 120 in. ceiling), 32 in. center bay over 2×2 open cubbies, 15-1/2 in. 3-shelf side bays, and 35-3/16 in. left / 34-9/16 in. right gaps to cabinet sides (33-1/16 & 32-7/16 in. to mantel ends). | RUL-20261204-22, RUL-20261206-08, RUL-20261206-16, RUL-20261207-22 |
| Ready-made stock, no in-house milling: "we will buy, no milling". | RUL-20261202-04 |
| 100% horizontal-only receptacle orientation across all room sheets (4-1/2 by 2-3/4 in. horizontal plate, whether new in the 4 in. gap or reusing an existing baseboard/band location). | RUL-20261204-10, RUL-20261204-12, RUL-20261207-03 |
| Living south (LS) fireplace wall & projecting-feature rule: 3 upper & 2 lower stacked frames (one ≈44-1/2 in. frame each side per row, 4 in. off 65 in. shelf ends for plumb stiles, zero notching, plus LS-U2 ≈52 × ≈42 in. at 58–100 in.), centred on the feature and labelled “hold 4 in, cut to fit on site” (superseding T5 on LS). | RUL-20261207-26, RUL-20261207-27 |
| Dining west (DW): zero outlets on the Dining Subpanel wall. | RUL-20261207-15 |
| Firm colour-drench decision: one white colour drench across walls, trim and ceilings (exact white shade and sheens open). | RUL-20261207-06, RUL-20261207-13 |
| The trim plan is the plan alone, with no concept pictures, issued as a static paged PDF. | RUL-20261206-14, RUL-20261206-07 |
| New room outlets are old-work boxes with Romex fished from the attic. | RUL-20261206-21 |
| Hold publication awaiting upcoming updates: "don't publish trimwork pages yet. we have some important updates coming up". | RUL-20261207-20 |

## 3. Open: drawn to the recommendation and marked OPEN

| Row | Open item | Recommended, not yet accepted | Where it is drawn |
|---|---|---|---|
| T1 | The sheet list | 25 numbered sheets in four individual-room PDFs (Living Room 7, Dining Room 8, Bedroom 5, Hallway 5), Letter landscape, one wall per sheet, 1/2 in. = 1 ft | every sheet |
| T2 | Dining south: 5 frames around the taped 76-1/4 × 54-1/2 in. buffet + mandatory gap-endpoint re-tape [RUL-20261207-25] | Mantel-end working assumption (146 in.): East DS-L1 (27-3/16 × 23-1/2) & DS-U1 (27-3/16 × 59), West DS-L3 (26-9/16 × 23-1/2) & DS-U3 (26-9/16 × 59) [25-1/16 & 24-7/16 if cabinet-side], and over-buffet DS-U2 (68-1/4 × 37-1/2 at 62-1/2 to 100 in.). Re-tape gaps to both edges, 72 in. base & full wall before cutting | DR-04, DR-04a |
| T3 | Buffet top piece | Put the original piece back if found; do not buy a new one | DR-04 |
| T4 | Hallway scheme | Rail from 39-1/2 to 42 in.; lower panels from 13-1/2 to 35-1/2 in.; one frame on L-P2, other piers rail only; single outline at entry | H-01, H-02, H-03 |
| T6 | The reveal rule & 59 in. upper frames | Hold every 4 in. gap (putting upper frame tops at 104 − 4 = 100 in., 59 in. tall) and let frames absorb tape differences | LR-01, DR-01, BR-01 |
| T7 | Dining west: old Kitchen doorway | Dashed opening, infill planned, closure on hold; trim across it is dashed new work after closure | DR-05, DR-05a |
| T8 | Living bay wall | Paint only, no frames | LR-00b |
| T9 | Moulding profile | Try Ornamental Mouldings 589 in poplar first (1-1/4 × 3/8 in.) against original casing; else House of Fara 719 | LR-06a, DR-07a, BR-04c |
| T10 | Exact white shade & sheens | Locked one-white colour drench; exact white shade and sheen ladder open for Tisa | covers |
| DN-1 | Dining north (DN) outlet count ("too many?" [RUL-20261207-05]) | Keep 1 horizontal outlet on Dining north (drop second outlet) | DR-00, DR-02, DR-06b |

## 4. How to rebuild

```
python3 -B src/build_sheet_sets.py --pdf
python3 -B src/tools/check_sheet_sets.py
```

If an edit adds or removes blocks on a sheet, run `python3 -B src/build_sheet_sets.py --refit --pdf` first so Chrome updates `src/data/sheet-layout.json`.

## 5. Checks run on this save point

Refreshed on 7 Dec 2026 (`2026-12-08T03:39:20Z`), on the files hashed in section 1.

| Check | Result |
|---|---|
| Build (`python3 -B src/build_sheet_sets.py --pdf`) | 16, 18, 12 and 11 sheets (57 total across 4 individual-room PDFs) |
| `check_sheet_sets.py` across all 4 PDFs | `CHECKS PASS`, **0 findings** across 57 pages and 1,748 drawing labels; smallest lettering 10.66 CSS px (8.00 pt); `0` banned words, `0` outside files/scripts |
| Visual render inspection (`LR-00`, `LR-00b`, `LR-03`, `LR-06`, `DR-00`, `DR-00b`, `DR-04`, `DR-04a`, `DR-07`) | PASS: clean single-room key plans, true-scale `76-1/4" × 54-1/2"` 3-bay built-in buffet with `32"` columned center bay + 2×2 open white cubbies + `15-1/2"` 3-shelf side bays and 5 dashed `OPEN` frames on `DR-04`, zero label overlaps |
| Held staged (`[RUL-20261207-20]`) | Pushed to `staged/trim-sheets-save-point-20261206` (Draft PR #24) ONLY; `0` trimwork pages published to `main` |

## 6. Hand edits not yet in the data

None.
