# Trim plan sheets: save point, 14 Dec 2026 (EN + ES paired release)

**Status: OWNER-APPROVED ENGLISH & SPANISH (`_EN` + `_ES`) BUILDER PLANS READY FOR PUBLISH TO `main`** (`date -u`: `2026-12-14T11:48:30Z` · **eight individual-room Builder Plan PDFs (`4 EN + 4 ES`, 1:1 sheet & geometry parity): Living Room R3 [15pp × 2], Dining Room R3 [16pp × 2], Bedroom R4 [11pp × 2], Hallway R5 [10pp × 2] = 104 pages total** · `0` findings on `check_sheet_sets.py` across all 104 pages and `3,174` drawing labels · `0` findings on `tools/check_print_sheets.py` across all 8 HTMLs).

## 1. The eight paired individual-room Builder Plan PDFs (`_EN` + `_ES`)

| Room Set | Rev | English PDF (`_EN`) | Spanish PDF (`_ES`) | Pages | Procurement Group |
|---|---|---|---|---|---|
| Living Room | R3 | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.pdf` | 15 + 15 | Group 1: Living + Dining Together (`1-1/4"` matching profile, `0 LF` chair rail) |
| Dining Room | R3 | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.pdf` | 16 + 16 | Group 1: Living + Dining Together (`1-1/4"` matching profile, `0 LF` chair rail) |
| Bedroom | R4 | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.pdf` | 11 + 11 | Group 2: Bedroom (`1-1/4"` frames + `36"` chair rail; dark color-drench) |
| Hallway | R5 | `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.pdf` | 10 + 10 | Group 3: Hallway (`5` locked `21"` lower frames + `2-1/2"` gallery rail `38-1/2"`–`41"`) |

### Artifact SHA-256 hashes

```
a1770f6c2659e4295a07ff448696ae1366e9e0f6b7f9f30230fc459340cb9765  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf
fc4a5144b10f97901dc3f73561b5be579c491d306e3494417af69a4178e370d8  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html
0a6ef447b27350d5b5f12c02794136725065334c201d7c0df1454518f039b1ee  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.pdf
a9eba6f428dc4c7c81651b8b4db5e0e356c953ffddb344bd11d9123dcf76a354  living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.html
09e71d9dab997548c6a6789946434d02d7d0caec6794511ed4883f4cf8ad656b  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf
5540f533e1d55dd2812b3e6bfdd4afede1db062404b10329cfaad9acef328ef4  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html
9d452be111608b33714993c9623d5465605dfe4f5cc60aa370a699753787e37c  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.pdf
4db0e46cbb46d2dd5801ca513cde6346342b73e42bebc5cf03b3fd6a01faf571  dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.html
59ed2975d45455f9604ed0d37ebb16d4167cc515ecff1d6365cab6442ffc324f  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf
10a5b75f4eb05ae3b4337b934a56c33b4a32aad30097b616c6af26a1eed75323  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html
454614b31da4492cd17fd9b97cdcc0b44b78fb7b120e794f2236f268f1c6556f  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.pdf
d95d94c8e608e20bc09273ff189e5bc2c6603bf52f4e7b8e8b30201efe13532d  bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.html
9ff585d461cf791852e1e68c8ae0e816b6f0fd9ff8a06073544b5bb0c5843778  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf
13f0940c20c0342e137f6eb9ff6d77b9b052e8b2c80e55c33e7463f36a6ab7a1  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html
36a033f3b25d463301660cf828748bc9b062a0f3dda012f22fed33c06ace32f8  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.pdf
ec9baa00310f5739c3d014af1a7290ade73a30cafdd68de869a6fb1f9074b4cb  hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.html
```

### Source SHA-256 prefixes (12 chars)

```
73c4f1f16757  src/build_sheet_sets.py
c60c5a477fd5  src/build_trim_update.py
199011fe8a77  src/es_translate.py
fd3cbd00bf65  src/details.py
ef2b50374368  src/pagekit.py
f362fefbcef8  src/trimdraw.py
c7e83c9de7c2  src/tools/check_sheet_sets.py
c5571a8a6183  src/tools/update_wiki_documents_json.py
df66cd652ee7  src/data/bedroom.json
48a72b11e1cc  src/data/hallway.json
42c30a580985  src/data/living-dining.json
8085bc91967d  src/data/sheet-layout.json
b6811ecbf661  src/data/unit-plan.json
```

## 2. Locked Owner Decisions Incorporated (14 Dec 2026)

1. **Group 1 — Living Room + Dining Room (`R3`, matching `1-1/4"` solid hardwood profile, `0 LF` middle chair rail)**:
   - Living Room (`103-1/2"` rail underside, `58-1/2"` side uppers, `65" × 43-1/4"` `LS-U2` on `170"` taped `LS` wall, East bay paint-only, Circuit `11`): `194-1/2 LF` net → **`28` `8-ft` sticks packed / `30` order**.
   - Dining Room (`104"` rail underside, `59"` side uppers, `76-1/4" × 37-1/2"` `DS-U2` on `145-11/16"` taped `DS` wall, `DW` doorway infill & `Subpanel` pins-only riser bay on `HOLD`, Circuit `12`): `222 LF` net (`32` packed / `34` order) for 2-bay `DN`, or `234-3/8 LF` net (`34` packed / `36` order) for 3-bay `DN`.
   - **Combined Living + Dining pooled total**: **`416-1/2 LF` net (`479 LF` at `+15%`) = `59` `8-ft` sticks packed / `64` order** (2-bay `DN`), or **`429 LF` net (`493-1/4 LF` at `+15%`) = `60` packed / `66` order** (3-bay `DN`).
2. **Group 2 — Bedroom (`R4`, independent profile allowed, dark color-drench, middle chair rail centered at `36"` AFF, Circuit `11`)**:
   - `1-1/4"` frames: **`144 LF` net = `20` `8-ft` sticks packed / `22` order** (with `H-E` behind bed) or **`130 LF` net = `18` packed / `20` order** (without `H-E`).
   - Middle chair rail (`35"`–`37"` band): **`20-3/8 LF` net = `3 × 8-ft` sticks packed / `4` order** (`1` stud bevel-scarf/wall) or **`2 × 12-ft` seamless / `3` order**.
3. **Group 3 — Hallway (`R5`, independent profile allowed, white color-drench, `2-1/2"` gallery chair rail at `38-1/2"`–`41"` AFF, zero ceiling crown, `H1` on `Face R` opposite Bathroom on Circuit `12`)**:
   - **North Doorway Wall (`Face L`) LOCKED (`2026-12-14`)**: **middle stretch `L-P2` only (`37-1/2" × 21"`)** between Bathroom and Laundry doors gets a lower panel; narrower west and east Bedroom-end stretches carry chair rail only (Options 2 & 3 retired).
   - **`1-1/4"` lower frames (`5` panels: `E-1`, `L-P2`, `R-1..R-3`)**: **`43-7/8 LF` net (`50-1/2 LF` at `+15%`) = `7 × 8-ft` sticks packed / `8` order** (`+7-5/8 LF` / `+0` sticks if `E-1` gets an inner double outline).
   - **`2-1/2"` gallery chair rail**: **`19-2/3 LF` net (`22-5/8 LF` at `+15%`) = `3 × 8-ft` sticks packed / `4` order** or **`2 × 12-ft` seamless / `3` order**.
4. **Zero construction adhesive & wood-sealing / lead-safe order of work**: `18-ga` `2"` brads into studs + `23-ga` opposing angled pins into wood lath (`23-ga` short pins only on pocket piers & `Subpanel` riser bay; `15-ga`/`16-ga` `2-1/2"` finish nails into studs on rails), prime/seal all faces, backs, and cut ends.

## 3. Rebuild & verification commands

```bash
python3 -B src/build_sheet_sets.py --refit --pdf
python3 -B src/tools/check_sheet_sets.py
```

## 2026-12-15 Owner Lock — Living + Dining Profile Locked to Lowe's #123318
- Owner locked `Ornamental Mouldings OML43-8FTWHW` (`Lowe's Item #123318`, `3/4 in. T × 1-3/4 in. W × 8 ft` unfinished solid white hardwood Colonial moulding) for Living Room + Dining Room together (`0 LF` chair rail; `64` sticks 2-bay DN / `66` sticks 3-bay DN).
- Updated `living-dining.json` (`frame_face_nominal: 1.75`, locked shortlist), `details.py` (`1-3/4 in.` proportional frame elevations, corner detail, projection/4-in margin check, `EL-1` Subpanel clear inside `1-3/4 in.` frame `11-1/4 in.` below / `22-1/4 in.` above / `~10-1/2 in.` sides), `build_sheet_sets.py`, `es_translate.py`, and `update_wiki_documents_json.py`.
- Rebuilt all 8 EN + ES HTMLs and Letter-landscape PDFs (`15 + 16 + 11 + 10 = 52 EN + 52 ES = 104` sheets); `check_sheet_sets.py` (`CHECKS PASS`, `0` findings across `3,174` labels) and `check_print_sheets.py` (`PRINT SHEETS PASS`, `0` findings).
