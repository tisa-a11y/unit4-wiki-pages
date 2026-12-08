# Trim plan sheets: save point, 7 Dec 2026

**Status: HELD STAGED ONLY on Draft PR #24 (`[RUL-20261207-20]`, `0` trimwork pages published to `main`)** (`date -u`: `2026-12-08T08:19:55Z` · Draft PR #24 on branch `staged/trim-sheets-save-point-20261206` · **four separate individual-room Builder Plan PDFs (`[RUL-20261207-23, -47]`: Living Room 16pp, Dining Room 18pp, Bedroom 12pp, Hallway 10pp = 56 pages)** incorporating `[RUL-20261207-21..30]`, `[RUL-20261207-32..38]`, `[RUL-20261207-41..43]`, `[RUL-20261207-46..50, -52]`, the 30-item Claude Root 4-Opus Audit fix pass of `3125753`, and the 9-item + Opus pre-publish polish pass on `ce4f928` · **next action**: hold staged for non-author review and owner's final publish go `[RUL-20261206-11]`). Not a cut, order or install release. Nothing here is published to the live wiki or installed anywhere. The owner decides on publishing.

This folder is one complete edition of the Unit 4 trim Builder Plan as **four separate individual-room paged PDFs** (`Living Room`, `Dining Room`, `Bedroom`, `Hallway`), with everything needed to change it and print it again. Beads `unit4-xtm`, `unit4-7b9`. Built HTML-first on GitHub (`[RUL-20261206-26, -33]`) and updated for `[RUL-20261207-03, -05, -06, -10, -13..15, -17, -20..30, -32..38, -41..43, -46..50, -52]`.

If you are the next editor, read section 4, "How to change and rebuild this plan".

```
SAVE-POINT.md          this file
living-room/           Living Room sheets: HTML and its PDF (LR-00..LR-06a, 16 pages)
dining-room/           Dining Room sheets: HTML and its PDF (DR-00..DR-07b, 18 pages)
bedroom/               Bedroom sheets: HTML and its PDF (BR-00..BR-04c, 12 pages)
hallway/               Hallway sheets: HTML and its PDF (H-00..H-04a, 10 pages)
src/                   the source: data (JSON) and generator (Python)
  data/                living-dining.json, bedroom.json, hallway.json, unit-plan.json, sheet-layout.json
  build_sheet_sets.py  the builder you run
  tools/check_sheet_sets.py
```

## 1. The four individual-room Builder Plan PDFs

| Room Set | Rev | PDF | Pages |
|---|---|---|---|
| Living Room | R2 | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf` | 16 |
| Dining Room | R2 | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf` | 18 |
| Bedroom | R3 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf` | 12 |
| Hallway | R4 | `hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf` | 10 |

56 pages in all (`25` numbered base sheets: Living Room `7`, Dining Room `8`, Bedroom `5`, Hallway `5`). Letter landscape (`11 × 8.5 in.`). Every sheet has a title block with `"Builder Plan"` (`[RUL-20261207-47]`), a single-room key plan, scale bar (`1/2 in. = 1 ft` on elevations), and sheet number. Lettering is 8 pt (`10.66 CSS px`) or larger. Zero pictures, zero `$` pricing, zero crew names, zero personal first names (`"owner"` used throughout), zero decimals, and zero backend plumbing (`0` ruling IDs, `0` photo/file names, `0` internal study tags or superseded history notes on user-facing sheets `[RUL-20261207-49, -50]`).

sha256 of the files in this save point:

```
d859af2b1f729f3424791e18d0a2202b8219b866b28eb0b91e4d513f44e1dc26  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.pdf
08f7225f9c528160e6d9487574743d12b31d7fc2edc86573483348ff3a23bbf7  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R2_EN.html
a5ae5ab3d998118825ca6d01f1237097cd062d1cb37ee92e11d4379a66927597  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.pdf
66ceb202ffbc028dc42fe5523884eaefb2a2a4c318e48abe6e700b6ac4dc9631  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN.html
5d3f6f318332e161523b9d4d830374bce59083689d8d4ff9110b6a8efa964870  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf
d28aad6d927c820676f7fc38b75e15376041400315b822e3c9f2dd22fca291a2  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.html
6f710e782a35d3a4adf5646f1f31cdd137328c6a42189b1c04df32f03b66f957  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.pdf
44d2462c66b1da0ebe8c299640c8bcb309abad6102872131b5abafee741ff88f  hallway/Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN.html
```

Source files (first 12 characters of sha256):

```
38e70aed6cb1  src/build_sheet_sets.py
2c9bd14726e8  src/build_trim_update.py
91198e294f9d  src/details.py
e78b9b840d10  src/pagekit.py
e57a658408ef  src/trimdraw.py
d349986d8913  src/tools/check_sheet_sets.py
80526da1c360  src/data/bedroom.json
7072a8d1713a  src/data/hallway.json
88720e04dd90  src/data/living-dining.json
7b07f1117f53  src/data/sheet-layout.json
b6811ecbf661  src/data/unit-plan.json
```

## 2. Locked & decided rulings incorporated on the sheets

| What | Ledger row |
|---|---|
| Four separate individual-room trim Builder Plan PDFs (Living Room, Dining Room, Hallway, Bedroom) with `"Builder Plan"` in the title block and human-readable fractional/plain-language copy (`0` ruling IDs, `0` photo/file names, `0` decimals, `0` internal tags or superseded history notes on sheets). | RUL-20261207-10, RUL-20261207-23, RUL-20261207-47, RUL-20261207-49, RUL-20261207-50 |
| Living Room & Dining Room: Option A, no middle chair rail (`0 LF`). Bedroom: Option B with a `2 in.` middle chair rail (`35–37 in.` AFF; Wall C `4 + 30-13/16 + 4 + 43 + 4 + 30-13/16 + 4 = 120-5/8 in.`). Ready-made stock, zero milling. | RUL-20261202-01, RUL-20261202-04, RUL-20261207-17 |
| Hallway gallery chair rail height `DECIDED` (owner delegated, designer recommendation): `2-1/2 in.` chair rail at `38-1/2 to 41 in.` AFF (`HX-41` in design study record, rail top on shared `41 in.` upper-frame line of Living/Dining & Bedroom; `≈19-3/4 LF` gross / `≈18-3/4 LF` after 2 in. casing allowance, exact solver `19.66 / 18.83 LF`, never pooled with Bedroom `2 in.` rail `≈20-1/4 LF`), `21 in.` lower frames at `13-1/2 to 34-1/2 in.` AFF, and empty upper gallery wall `41 to 104 in.` AFF (superseding `39-1/2–42 in.` R3 study and retiring `HX-B` and `HX-37`, kept off user-facing sheets). | RUL-20261207-42, RUL-20261207-43, RUL-20261207-50 |
| Confirmed vertical datums: `9-1/2 in.` baseboard top, `104 in.` rail underside (`94-1/2 in.` clear) in Dining, Bedroom & Hallway; in Living Room printed as `9-1/2 in.` confirmed baseboard top while `104 in.` room-spec rail stays `OPEN` pending re-tape (`103-1/2 in.` on fireplace photo). | RUL-20261207-21, RUL-20261207-26, RUL-20261207-27 |
| Living south (`LS`): taped `170 in.` governs (earlier untaped scan width retired); 3 upper & 2 lower stacked frames (`≈44-1/2 in.` flanks `4 in.` off `65 in.` shelf ends + `LS-U2` locked at `≈65 in.` shelf width × `≈43-3/4 in.` at `56-1/4–100 in.` AFF, `4 in.` to side frames); all labelled *"hold 4 in, cut to fit on site"*. | RUL-20261207-26..30 |
| Dining south (`DS`): field-taped `76-1/4 × 54-1/2 in.` 3-bay built-in buffet (`72 in.` base + `2-1/8 in.` overhangs; an original upper top piece appears not to have existed, retiring `T3`); `DS-U2` locked at `≈76-1/4 in.` mantel width × `≈37-1/2 in.` (`62-1/2–100 in.` AFF, `4 in. ` to side frames; Exception 2 `≈6-1/8 in.` beside base `LOCKED`); side gaps drawn on `146 in.` mantel-end assumption (`145-11/16 in.` full-wall tape vs `≈146-5/8 in.` superseded scan) pending re-tape. | RUL-20261204-22, RUL-20261206-16, RUL-20261207-22, -25, -26, -28, -30 |
| No old-panel circuit reused; TWO shared daisy-chained room circuits branching from the attic spine & junction boxes (`0` old-panel circuits reused; specific circuit assignment `#10` Living & Bedroom, `#17` Dining tagged `REC` from electrical record; unused holes `"patch over"`; Face R switch-height wire box `"electrician to confirm, then patch, or as the electrician directs"`). | RUL-20261207-32, RUL-20261207-37 |
| Ten ruled room outlets (`100%` horizontal-only; standard `4-1/2 × 2-3/4 in.` plate dimensions, plate style `OPEN`): Living `3` (`L-S1, L-S2` + `1` North `L-N1`; `0` East bay); Dining `3` (`O-1` North recommended at `71-3/4 in.` `OPEN` w/ `≈68-7/16 in.` alt + `O-2, O-3` flanking buffet; `0` on `DW`, plus `53–121-1/2 in.` AFF no-nail riser bay above `Dining Subpanel`); Bedroom `3` (`B1, B2` new bedside openings + `B3` opposite bed using the `1` existing Bedroom baseboard opening `[RUL-20261207-41]`, photo observation marked `"seen in photo, verify"`, taking new `12/2` on shared room circuit `REC: #10`); Hallway `1` (`H1` horizontal **IN the `9-1/2 in.` hallway baseboard** `[RUL-20261207-48]` on hallway side of still-open Bathroom wall `Face L`, installed **before** setting that baseboard and **before** closing the Bathroom wall, fed on Bathroom circuit `REC: #13` with 4 neutral electrician checks: `CEC 210.52(H)` vs `210.11(C)(3)` re-feed fallback, `AFCI` `210.12(A)`, Bath GFCI `LINE` vs `LOAD`, and confirming box + horizontal plate fit the `9-1/2 in.` baseboard). | RUL-20261207-03, -15, -33..38, -41, -48 |
| Firm white colour-drench decision across walls, trim and ceilings (exact white shade and sheen ladder open). Static paged PDFs with no concept pictures; held staged unpublished. | RUL-20261206-07, -14, RUL-20261207-06, -13, -20 |

## 3. Open items printed as OPEN on the sheets

| Item | Open question / working value | Where drawn |
|---|---|---|
| Object gap (`8 in.`) | `≈8 in.` clear vertical gap above `48-1/4 in.` fireplace shelf (`LS-U2`) and `54-1/2 in.` buffet top (`DS-U2`) is a working value open for owner | LR-03..03b, DR-04..04a |
| Living `LN` bays, rail & untaped walls | `LN` `27/54/27` (`1:2:1`) vs. three equal frames; Living rail `104 in.` spec vs `103-1/2 in.` fireplace photo; unverified `LN` (`124 in.` note vs `≈127-13/16 in.` scan + switch clash on `IMG_0787`) & `LW`/`DE` (`IMG_0789` flared head-casing ears) | LR-00..06, DR-03 |
| Dining `DN` count & `DS` side-gap edge | `DN` two equal `42-1/2 in.` bays vs. three frames across `≈97 in.` clear run (+ `DN-U1` switch clash); re-tape `DS` `35-3/16 in.` L & `34-9/16 in.` R gaps to both `76-1/4 in.` mantel ends and `72 in.` cabinet base | DR-00, DR-02, DR-04, DR-04a |
| Outlet stations & spacing | Exact taped stations for all 10 ruled outlets (`L-N1, L-S1, L-S2, O-1..O-3, B1..B3, H1`); electrician confirms wall-spacing (>3) and Hallway `H1` (`CEC 210.52(H)` / `210.11(C)(3)`, `AFCI` `210.12(A)`, Bath GFCI `LINE` vs `LOAD`, and `9-1/2 in.` baseboard box/plate fit `[RUL-20261207-48]`) | LR-02/05b, DR-02/06b, BR-02..04b, H-00/02 |
| Bedroom `H-E` & split threshold | Whether to install or omit `H-E` (`67 × 17-1/2 in.`, dashed) behind bed; split threshold (`~60 in.` vs `48 in.`) with named wide-frame exceptions (54 in. Living north centre, ≈65 in. Living overmantel, ≈76-1/4 in. Dining over-buffet, 67 in. Bedroom headboard) | BR-00/02/04c, LR-01, DR-01, BR-01 |
| Hallway pier & outline choices | Face L frames-on-piers (`L-P2 only` `43-7/8 LF` [`43.90`], `L-P3 only` `40-3/4 LF` [`40.75`], or `both L-P2 + L-P3` `50-1/2 LF` [`50.50`] single `E-1`; unframed pier is `rail only`, never called `"plain"`), Face E single vs. double outline (`+7-5/8 LF` [`+7.60`]), narrow end piers (`L-P1` & `Face R` west pier), and `Face R` switch-height open wire box `HOLD` (`≈3–7 in.` above `41 in.` rail) | H-00..04a |
| Profile SKU, plate style & white shade | Counter-match `1-1/4 in.` profile (`Ornamental 589` vs `House of Fara 719`); plate style selection (confirming standard `4-1/2 × 2-3/4 in.` height); exact white shade & sheen ladder | LR-06a, DR-07a, BR-04c, H-04a, covers |

## 4. How to change and rebuild this plan

Edit geometry in `src/data/{living-dining,bedroom,hallway}.json` or wording/layout in `src/build_trim_update.py` and `src/build_sheet_sets.py`, then run from `plans/trim-sheets/`:

```bash
python3 -B src/build_sheet_sets.py --refit --pdf
python3 -B src/tools/check_sheet_sets.py
```

Each room's static `.html` file is self-contained (inline SVG, zero scripts/external assets) and prints 1:1 to its `.pdf` in plain Google Chrome (`Letter` landscape, `0` margins).

## 5. Checks run on this save point (`2026-12-08T08:19:55Z`)

| Check | Result |
|---|---|
| `python3 -B src/build_sheet_sets.py --refit --pdf` | `16 + 18 + 12 + 10 = 56` sheets across 4 individual-room PDFs (`792 × 612 pt`) |
| `python3 -B src/tools/check_sheet_sets.py` | **`CHECKS PASS`, `0` findings** across 56 pages and `1,759` drawing labels (`476 + 533 + 414 + 336`), including `.box, .card, .src` horizontal overflow check, `rect[data-frame-inner]` inner-moulding label-fit gate, `0` banned backend/decimal/shorthand/scale tokens (`0` `RUL-*`, `0` `IMG_*`, `0` file names, `0` `\d+\.\d+`, `0` `HX-*`, `0` `true scale`/`1:1`/`Magicplan`), and `0` `src/*.py` personal-name or retired-dimension hits; smallest lettering `10.66 px` (`8.00 pt`); `0` outside files/scripts |
| Visual PNG inspection (`Playwright` + Chrome) | All 56 rendered `.sheet` PNGs rendered to `/private/tmp/trim-r3-fix-pngs/` and visually inspected (`0` `CL` crossings on `LR-03` & `DR-04`, `0` inner-frame label crossings across all sets, `H-02`/`H-02a` `H1` unobstructed inside `9-1/2 in.` baseboard with leader to `4 in.` gap, `DR-05`/`DR-05a` `53–121-1/2 in.` no-nail riser bay + dashed `DW-U2`/`DW-L2`, `H-04` clean 3-column room-band alignment) |
| Staged branch gate (`[RUL-20261207-20]`) | Pushed to `origin/staged/trim-sheets-save-point-20261206` (Draft PR #24) ONLY; `0` trimwork pages on `origin/main` |

## 6. Canonical specialist skills loaded (`read_file`) & calculator receipts (`[RUL-20261204-03]`, `[RUL-20261207-46..50, -52]`)

- **Skills loaded (`read_file`):**
  1. `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-08-r10`, refreshed across `2026-12-07-r5` and `2026-12-07-r3` from `2026-12-06-r2` for §0A Builder Plan / Guided Plan / Interactive Plan, §4 human readability & backend plumbing off user-facing sheets, and §6 3-reviewer standard `[RUL-20261207-47, -49, -50, -52]`) + `references/review-checklist.md`
  2. `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-07-r2`, refreshed from `2026-12-07-r1`) + `references/specialists-unit4.md`
  3. `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-07-r6`, refreshed across `2026-12-07-r5` / `-r4` from `2026-12-06-r3` for §2.4 one fact one value, §2.5 `LOCKED` vs `DECIDED`/`REC`/`OPEN`, §3.5 equal horizontal and vertical scale, §3.10–12 cover-plate clearance against trim, and §4 frame-edge/decimal/tag checker scope)
  4. `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-08-r9`, refreshed from `2026-12-07-r2` / `-r1`)
  5. `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-07-r5`, refreshed from `2026-12-04-r4`)
  6. `/Users/tisavo/Agent-Skills/skills/interior-designer/SKILL.md` (`2026-12-04-r2`)
  7. `/Users/tisavo/Agent-Skills/skills/unit4-interior-designer/SKILL.md` (`2026-12-04-r2`)
  8. `/Users/tisavo/Agent-Skills/skills/design-color-cohesion/SKILL.md` (`2026-12-04-r1`)
  9. `/Users/tisavo/Agent-Skills/skills/millwork-paneling-moulding/SKILL.md` (`2026-12-04-r3`)
  10. `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
  11. `/Users/tisavo/Agent-Skills/skills/cabinet-schedule/SKILL.md` (`2026-12-04-r1`)
  12. `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-11-30-r6`)
  13. `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-04-r3`)
  14. `/Users/tisavo/Agent-Skills/skills/renovation-governing-docs/SKILL.md` (`2026-12-04-r2`)
  15. `/Users/tisavo/Agent-Skills/skills/verification-before-completion/SKILL.md` (`2026-12-07-r8`)
- **Specialist suite & Hallway `38-1/2–41 in.` (`13-1/2–34-1/2 in.` `21 in.` lower frames, `38-1/2–41 in.` `2-1/2 in.` rail) calculator receipts:**
  - `specialist_suite.py brief millwork-paneling-moulding --json` (exit `0`, `pack_id: carpentry.millwork-paneling-moulding`, `schema_version: 1.1.0`)
  - `.agents/skills/millwork-paneling-moulding/scripts/stick_yield_and_bay_solver.py` (`bays` + `sticks --stock 96 --json`, exit `0`): `Face E` `32.577 × 21 in.` (`closure_within_16th: true`); `Face L` `L-P2` `37.5 × 21 in.` (`true`), `L-P3` `18.625 × 21 in.` (`true`); `Face R` `3 × 29.4375 × 21 in.` (`true`); single-outline `E-1` kerf-aware `8-ft` sticks: `L-P2 only` `43.90 LF` (`43-7/8 LF`, `7` sticks, `21.61%` offcut), `L-P3 only` `40.75 LF` (`40-3/4 LF`, `6` sticks, `15.10%` offcut), `both L-P2 + L-P3` `50.50 LF` (`50-1/2 LF`, `7` sticks, `9.82%` offcut); double-outline `E-1` `+7.60 LF` (`+7-5/8 LF`, `51.49 / 48.35 / 58.10 LF` = `≈51-1/2 / ≈48-3/8 / ≈58-1/8 LF` after casing, or `52.66 / 49.18 / 59.61 LF` = `≈52-3/4 / ≈49-1/4 / ≈59-5/8 LF` pre-casing); `2-1/2 in.` rail `19.66 LF` (`≈19-3/4 LF`) gross / `18.83 LF` (`≈18-3/4 LF`) after 2 in. casing allowance.
