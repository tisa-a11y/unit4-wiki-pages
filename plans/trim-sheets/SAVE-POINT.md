# Trim plan sheets: save point, 14 Dec 2026

**Status: FINALIZED ENGLISH BUILDER PLANS READY FOR PUBLISH TO `main`** (`date -u`: `2026-12-14T10:14:00Z` · **four separate individual-room Builder Plan PDFs: Living Room R3 [15pp], Dining Room R3 [16pp], Bedroom R4 [11pp], Hallway R5 [10pp] = 52 pages** · reconciled against `CURRENT-DECISIONS.md` [`2026-12-14`], `electrical/SPEC.md` [`Rev R13`/`R14`], `living-dining/SPEC.md`, `bedroom/SPEC.md`, `hallway/SPEC.md`, and the Dec 8 pre-publish check · Spanish `_ES` edition queued immediately after owner sign-off on these finalized English Builder Plans per the Dec 11 English-first rule).

```
SAVE-POINT.md          this file
living-room/           Living Room R3 HTML + PDF (LR-00..LR-06a, 15 pages)
dining-room/           Dining Room R3 HTML + PDF (DR-00..DR-07a, 16 pages)
bedroom/               Bedroom R4 HTML + PDF (BR-00..BR-05a, 11 pages)
hallway/               Hallway R5 HTML + PDF (H-00..H-04b, 10 pages)
src/                   JSON geometry + Python SVG/HTML/PDF generator & checkers
  data/                living-dining.json, bedroom.json, hallway.json, unit-plan.json, sheet-layout.json
  build_sheet_sets.py  generator (--refit --pdf)
  tools/               check_sheet_sets.py, update_wiki_documents_json.py
```

## 1. The four finalized individual-room Builder Plan PDFs (14 Dec 2026)

| Room Set | Rev | PDF | Pages | Procurement Group |
|---|---|---|---|---|
| Living Room | R3 | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | 15 | Group 1: Living + Dining Together (`1-1/4"` matching profile, `0 LF` chair rail) |
| Dining Room | R3 | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | 16 | Group 1: Living + Dining Together (`1-1/4"` matching profile, `0 LF` chair rail) |
| Bedroom | R4 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | 11 | Group 2: Bedroom (`1-1/4"` frames + middle chair rail at `36"` AFF; dark color-drench) |
| Hallway | R5 | `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | 10 | Group 3: Hallway (`1-1/4"` lower `21"` frames + `2-1/2"` gallery rail `38-1/2"`–`41"` AFF) |

52 pages total (`11 × 8.5 in.` Letter landscape, `1/2 in. = 1 ft` equal H/V elevation scale, `>= 8 pt` / `10.66 CSS px` minimum lettering, `0` external assets/scripts, `0` banned internal/decimal/retired tokens).

### Artifact SHA-256 hashes

```
807da54b725557edf349fa22a5e980835896e1d71e148cf1ca721fa44f1b4ffd  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf
fc4a5144b10f97901dc3f73561b5be579c491d306e3494417af69a4178e370d8  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html
ccb23dccf451338fa7060673218539b8472f6612b966b594ffcdd4a4b4a8a189  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf
5540f533e1d55dd2812b3e6bfdd4afede1db062404b10329cfaad9acef328ef4  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html
ad46714598fa4b003b5cd2728cec63c760048d05ead4937d5ef040e210d80e97  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf
10a5b75f4eb05ae3b4337b934a56c33b4a32aad30097b616c6af26a1eed75323  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html
358bde02dbaee76e5282862fcfafc7292acd2f914959dbc53635dba24d665dd2  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf
13f0940c20c0342e137f6eb9ff6d77b9b052e8b2c80e55c33e7463f36a6ab7a1  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html
```

### Source SHA-256 prefixes (12 chars)

```
9721e35a5ec2  src/build_sheet_sets.py
c60c5a477fd5  src/build_trim_update.py
fd3cbd00bf65  src/details.py
ef2b50374368  src/pagekit.py
f362fefbcef8  src/trimdraw.py
d64070cbffcb  src/tools/check_sheet_sets.py
df66cd652ee7  src/data/bedroom.json
48a72b11e1cc  src/data/hallway.json
42c30a580985  src/data/living-dining.json
a4f0dc7de614  src/data/sheet-layout.json
b6811ecbf661  src/data/unit-plan.json
```

## 2. Key Dec 8–14 reconciliations locked into R3 / R4 / R5

1. **Three independent procurement groups & strict Living + Dining matching lock**:
   - **Group 1 (Living + Dining combined)**: strictly matching `1-1/4"` solid hardwood picture-frame profile across both rooms, **NO chair rail (`0 LF`)** in either room (`416-1/2 LF` net / `479 LF` at `+15%` = **`59` `8-ft` sticks packed / `64` order** with 2-bay `DN`; `429 LF` net / `493-1/4 LF` at `+15%` = **`60` packed / `66` order** with 3-bay `DN`).
   - **Group 2 (Bedroom independent)**: `1-1/4"` picture-frame moulding (`144 LF` net / **`20` `8-ft` sticks packed / `22` order** with `H-E`; `130 LF` net / **`18` packed / `20` order** without `H-E`) + middle chair rail centered at `36"` AFF (`20-3/8 LF` net = **`3` `8-ft` sticks packed / `4` order** with 1 stud scarf/wall, or **`2 × 12-ft` seamless / `3` order**), **monochrome dark color-drench**.
   - **Group 3 (Hallway independent)**: `2-1/2"` gallery chair rail at `38-1/2"`–`41"` AFF (`19-2/3 LF` net = **`3` `8-ft` sticks packed / `4` order**, or **`2 × 12-ft` seamless / `3` order`; never pooled with Bedroom rail) + `21"` lower frames at `13-1/2"`–`34-1/2"` AFF (`43-7/8 LF` net = **`7` `8-ft` sticks packed / `8` order** for Option 1 `L-P2` only; `40-3/4 LF` = **`6` packed / `7` order** Option 2; `50-1/2 LF` = **`7` packed / `8` order** Option 3; `+7-5/8 LF` / `+0` to `+1` stick if `E-1` double-outlined), **white color-drench**, zero ceiling crown (`104"` upper rail stays).
2. **Living Room `103-1/2"` confirmed rail datum**: `94"` clear wall space (`9-1/2"` base to `103-1/2"` rail underside), `58-1/2"` upper side frames (`41"`–`99-1/2"` AFF), `65" × 43-1/4"` `LS-U2` (`56-1/4"`–`99-1/2"` AFF).
3. **Dining South `145-11/16"` single taped closure**: side flanks `26-3/4"` east / `26-11/16"` west (`4 + 26-3/4 + 4 + 76-1/4 + 4 + 26-11/16 + 4 = 145-11/16"`), retiring the old `146"` working split.
4. **Hallway `Face R` & `H-D1` rail terminations + `H1` relocation**: `Face R` dimensioned with four `4"` gaps and three `29-7/16" × 21"` panels (`R-1`, `R-2`, `R-3`); `H-D1` shows mitred `45°` self-returns `1/4"` clear of door casings/P4, `45°` outside mitre wrap at `P0`, and square butt-and-scribe at `P7`/`P1`; `H1` relocated to `Face R` south wall opposite Bathroom horizontal in the `4"` gap above `9-1/2"` baseboard on **Circuit 12** (retiring the Dec 7 `Face L` in-baseboard Bath-circuit arrangement).
5. **Whole-Unit Electrical Plan Rev R14 circuit sync**: Circuit `11` (`Living` + `Bedroom` daisy-chained: `L-N1`, `L-S1`, `L-S2`, `B1`, `B2`, `B3`), Circuit `12` (`Dining` + `Hallway`: `O-1`, `O-2`, `O-3`, `H1`), `"Subpanel"` nomenclature on `DW`.
6. **Zero construction adhesive & pre-1978 lead-safe / wood-sealing order of work**: `18-ga` `2"` brads into studs + `23-ga` opposing angled pins into wood lath (`23-ga` short pins only on pocket piers & Subpanel riser bay; `15-ga`/`16-ga` `2-1/2"` finish nails into studs on rails & `DW` baseboard infill), prime/seal all faces, backs, and cut ends, `4"` spacer block check against existing rails/baseboards.

## 3. Checks run (`2026-12-14T10:13Z`)

| Check | Result |
|---|---|
| `python3 -B src/build_sheet_sets.py --refit --pdf` | `15 + 16 + 11 + 10 = 52` pages (`792 × 612 pt`) |
| `python3 -B src/tools/check_sheet_sets.py` | **`CHECKS PASS` (`0` findings across 52 pages and `1,587` drawing labels; min text `10.66 px` / `8.00 pt`; `0` banned tokens; `0` external files/scripts)** |
| `python3 tools/check_print_sheets.py` | **`PRINT SHEETS PASS (0 findings) {}`** across all 4 HTMLs |
| Visual PNG inspection | Rendered & inspected all 4 full-set contact sheets (`living_r3`, `dining_r3_v2`, `bedroom_r4_v2`, `hallway_r5_v2`): zero label collisions, zero orphan continuation pages |
