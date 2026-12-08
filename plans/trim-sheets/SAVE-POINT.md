# Trim plan sheets: save point, 7 Dec 2026

**Status: HELD STAGED ONLY on Draft PR #24 (`[RUL-20261207-20]`, `0` trimwork pages published to `main`)** (`date -u`: `2026-12-08T04:59:57Z` · Draft PR #24 on branch `staged/trim-sheets-save-point-20261206` · **four separate individual-room PDFs (`[RUL-20261207-23]`: Living Room 17pp, Dining Room 18pp, Bedroom 12pp, Hallway 10pp = 57 pages)** incorporating `[RUL-20261207-21..30]` and `[RUL-20261207-32..38]` plus consolidated review items `A1–A5`, `L1–L7`, `D1–D8`, `H1–H6`, `B1–B5` · **next action**: hold staged for non-author review and owner's final publish go `[RUL-20261206-11]`). Not a cut, order or install release. Nothing here is published to the live wiki or installed anywhere. The owner decides on publishing.

This folder is one complete edition of the Unit 4 trim plan as **four separate individual-room paged PDFs** (`Living Room`, `Dining Room`, `Bedroom`, `Hallway`), with everything needed to change it and print it again. Beads `unit4-xtm`, `unit4-7b9`. Built HTML-first on GitHub (`[RUL-20261206-26, -33]`) and updated for `[RUL-20261207-03, -05, -06, -10, -13..15, -17, -20..30, -32..38]`.

If you are the next editor, read section 4, "How to change and rebuild this plan".

```
SAVE-POINT.md          this file
living-room/           Living Room sheets: HTML and its PDF (LR-00..LR-06b, 17 pages)
dining-room/           Dining Room sheets: HTML and its PDF (DR-00..DR-07b, 18 pages)
bedroom/               Bedroom sheets: HTML and its PDF (BR-00..BR-04c, 12 pages)
hallway/               Hallway sheets: HTML and its PDF (H-00..H-04a, 10 pages)
src/                   the source: data (JSON) and generator (Python)
  data/                living-dining.json, bedroom.json, hallway.json, unit-plan.json, sheet-layout.json
  build_sheet_sets.py  the builder you run
  tools/check_sheet_sets.py
```

## 1. The four individual-room PDFs

| Room Set | Rev | PDF | Pages |
|---|---|---|---|
| Living Room | R2 | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf` | 17 |
| Dining Room | R2 | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf` | 18 |
| Bedroom | R3 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf` | 12 |
| Hallway | R4 | `hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf` | 10 |

57 pages in all (`25` numbered base sheets: Living Room `7`, Dining Room `8`, Bedroom `5`, Hallway `5`). Letter landscape (`11 × 8.5 in.`). Every sheet has a title block with a single-room key plan, scale bar (`1/2 in. = 1 ft` on elevations), and sheet number. Lettering is 8 pt (`10.66 CSS px`) or larger. Zero pictures, zero `$` pricing, zero crew names, zero personal first names (`"owner"` used throughout).

sha256 of the files in this save point:

```
06349b18861c05d87db9ee2e0cb056041f17f04de67741dd233a04062303dce7  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf
387dd24ce3513662d8c22e468da66fd249d54a8f617684433176803f1d31eb96  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.html
a7e8c97ced60f7e3f5d91abdcbf2a5932004e7016a245ec9feb749c94981cf75  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf
16a4058ad15ace33b45366ba1ea90c410d5dc734ef8a0df16828ddcd45e13279  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.html
0a59cbb912ffbd0f0a5387e13fdbb3e2353b5405710f8b73835bc441ab0128c5  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf
dad5b9bda5dad8df4004691a1c3ac14d896d76faaf9429afcd3b9ce5a3360f5c  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
98c8e6574c3b1f99fd1f452d091ebf31162e347c8526969ae7b096e8caa651b8  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf
32d5aa508bdde59fac0a8debab129aed4ef9898fbda6f4db3973eb6be73e775c  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.html
```

Source files (first 12 characters of sha256):

```
5c98224c0b09  src/build_sheet_sets.py
8b874015f073  src/build_trim_update.py
8f7e40df7698  src/details.py
26756488e837  src/pagekit.py
950c1640bbfc  src/trimdraw.py
f3137bf7fbd6  src/tools/check_sheet_sets.py
6088af11ff91  src/data/bedroom.json
d9f660615f92  src/data/hallway.json
797cbb11ec5e  src/data/living-dining.json
45662e4d4482  src/data/sheet-layout.json
b6811ecbf661  src/data/unit-plan.json
```

## 2. Locked rulings incorporated on the sheets

| What | Ledger row |
|---|---|
| Four separate individual-room trim plan PDFs (Living Room, Dining Room, Hallway, Bedroom). | RUL-20261207-10, RUL-20261207-23 |
| Living Room & Dining Room: Option A, no middle chair rail (`0 LF`). Bedroom: Option B with a `2 in.` middle chair rail (`35–37 in.` AFF; Wall C `4 + 30-13/16 + 4 + 43 + 4 + 30-13/16 + 4 = 120-5/8 in.`). Ready-made stock, zero milling. | RUL-20261202-01, RUL-20261202-04, RUL-20261207-17 |
| Confirmed vertical datums: `9-1/2 in.` baseboard top, `104 in.` rail underside (`94-1/2 in.` clear) in Dining, Bedroom & Hallway; in Living Room printed on every sheet as `104 in. spec, pending re-tape (103-1/2 in. on fireplace photo)`. | RUL-20261207-21, RUL-20261207-26, RUL-20261207-27 |
| Living south (`LS`): taped `170 in.` governs (old `≈179-3/4 in.` scan figure retired); 3 upper & 2 lower stacked frames (`≈44-1/2 in.` flanks `4 in.` off `65 in.` shelf ends + `LS-U2` locked at `≈65 in.` shelf width × `≈43-3/4 in.` at `56-1/4–100 in.` AFF, `4 in.` to side frames); all labelled *"hold 4 in, cut to fit on site"*. | RUL-20261207-26..30 |
| Dining south (`DS`): field-taped `76-1/4 × 54-1/2 in.` 3-bay built-in buffet (`72 in.` base + `2-1/8 in.` overhangs; no original upper top piece existed, retiring `T3`); `DS-U2` locked at `≈76-1/4 in.` mantel width × `≈37-1/2 in.` (`62-1/2–100 in.` AFF, `4 in.` to side frames); side gaps drawn on `146 in.` mantel-end assumption pending re-tape. | RUL-20261204-22, RUL-20261206-16, RUL-20261207-22, -25, -26, -28, -30 |
| No old-panel circuit reused; TWO shared daisy-chained room circuits (`#10` Living & Bedroom; `#17` Dining) branching from the attic spine & junction boxes (`"existing opening, on room circuit"` or `"new opening, on room circuit"`; unused holes `"patch over"`). | RUL-20261207-32, RUL-20261207-37 |
| Ten ruled room outlets (`100%` horizontal-only `4-1/2 × 2-3/4 in.` plates): Living `3` (`L-S1, L-S2` + `1` North `L-N1`; `0` East bay); Dining `3` (`O-1` North + `O-2, O-3` flanking buffet; `0` on `DW`); Bedroom `3` (`B1, B2` bedside + `B3` opposite bed in existing baseboard opening); Hallway `1` (`H1` on open Bathroom wall `Face L`, fed from **Bathroom circuit `#13`** before wall close-in, with neutral electrician flag). | RUL-20261207-03, -15, -33..38 |
| Firm white colour-drench decision across walls, trim and ceilings (exact white shade and sheen ladder open). Static paged PDFs with no concept pictures; held staged unpublished. | RUL-20261206-07, -14, RUL-20261207-06, -13, -20 |

## 3. Open items printed as OPEN on the sheets

| Item | Open question / working value | Where drawn |
|---|---|---|
| Object gap (`8 in.`) | `≈8 in.` clear vertical gap above `48-1/4 in.` fireplace shelf (`LS-U2`) and `54-1/2 in.` buffet top (`DS-U2`) is a working value open for owner | LR-03..03b, DR-04..04a |
| Living rail & untaped walls | Living rail `104 in.` spec vs `103-1/2 in.` fireplace photo; unverified `LN` (`124 in.` note vs `≈127-13/16 in.` scan + `IMG_0787` switch clash) & `LW`/`DE` (`IMG_0789` flared head-casing ears) | LR-00..06, DR-03 |
| Dining south side-gap edge | Re-tape `35-3/16 in.` L & `34-9/16 in.` R gaps to both `76-1/4 in.` mantel ends and `72 in.` cabinet base | DR-04, DR-04a |
| Outlet stations & spacing | Exact taped stations for the 10 ruled outlets (`L-N1, L-S1, L-S2, O-1..O-3, B1..B3, H1`); electrician confirms code wall-spacing (>3) and `H1` on `20A` Bathroom circuit `#13` | LR-02/05, DR-02/06, BR-02..04, H-02 |
| Bedroom `H-E` & split threshold | Whether to keep/omit `H-E` behind bed; `T6` split threshold (`~60 in.` vs `48 in.`) with named wide-frame exceptions (`LN-U2/L2`, `LS-U2`, `DS-U2`, `H-B/H-E`) | BR-00/02, LR-01, DR-01, BR-01 |
| Hallway study choices | Rail vs no rail, rail height (`39-1/2–42` vs `35–37`), `L-P2` vs `L-P3`, narrow piers `L-P1`/`R` west, `Face E` outline, and `Face R` open wire box `HOLD` | H-00..04a |
| Profile SKU & white shade | Counter-match `1-1/4 in.` profile (`Ornamental 589` vs `House of Fara 719`); confirm `2-3/4 in.` plate height; choose exact white shade & sheen ladder | LR-06a, DR-07a, BR-04c, covers |

## 4. How to change and rebuild this plan

Edit geometry in `src/data/{living-dining,bedroom,hallway}.json` or wording/layout in `src/build_trim_update.py` and `src/build_sheet_sets.py`, then run from `plans/trim-sheets/`:

```bash
python3 -B src/build_sheet_sets.py --refit --pdf
python3 -B src/tools/check_sheet_sets.py
```

Each room's static `.html` file is self-contained (inline SVG, zero scripts/external assets) and prints 1:1 to its `.pdf` in plain Google Chrome (`Letter` landscape, `0` margins).

## 5. Checks run on this save point (`2026-12-08T04:59:57Z`)

| Check | Result |
|---|---|
| `python3 -B src/build_sheet_sets.py --refit --pdf` | `17 + 18 + 12 + 10 = 57` sheets across 4 individual-room PDFs (`792 × 612 pt`) |
| `python3 -B src/tools/check_sheet_sets.py` | **`CHECKS PASS`, `0` findings** across 57 pages and `1,766` drawing labels; smallest lettering `10.66 px` (`8.00 pt`); `0` banned words; `0` outside files/scripts |
| Extra hygiene & visual PNG inspection | `0` `D1..D6` in Dining HTML; `0` retired `179*` in Living HTML; `0` `"new feed"` / `"Tisa"` across all 4 HTMLs; 36 rendered PNG sheets visually inspected |
| Staged branch gate (`[RUL-20261207-20]`) | Pushed to `origin/staged/trim-sheets-save-point-20261206` (Draft PR #24) ONLY; `0` trimwork pages on `origin/main` |
