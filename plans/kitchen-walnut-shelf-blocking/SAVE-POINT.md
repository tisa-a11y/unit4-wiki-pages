# Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan · Builder Plan R1 (EN) · SAVE POINT

- **Status:** STAGED for Tisa's review. English only. Not merged, not published. Draft PR on branch `kitchen-walnut-shelf-blocking-plan` (brief named this branch; the overlay's `feat/<slug>-<date>` pattern was not used).
- **Written:** 2026-12-16 18:46 PST (`date`).
- **Author runtime:** Claude Code subagent, Anthropic Claude Opus 5.5 (`claude-opus-5-5`), started by the Unit 4 PM seat (Claude Code, Fable 5.2).
- **Not yet done (plan-producer §6):** presentation to Tisa at review start, the three-role review, Guided and Interactive plans, Spanish. No served phone preview route exists for unmerged plan pages (overlay).

## Files
| File | SHA-256 |
|---|---|
| `builder-en.html` | `639c1f8fc389f731f4944c96763f5158a9fcaa66b209d1654d377c8bc8792596` |
| `builder-en.pdf` (7 Letter landscape pages) | `54eba907144488e4311095500fd6965cd8efc240ffd5251dc16f569fb43847c3` |
| `src/build_shelf_blocking_plan.py` | `abbad087fce13c368194e942f16296cd4d803d653cfcac1ad2f72ec41410d6ff` |
| `assets/south-wall-2026-11-21.jpg` (resized copy of IMG_6104, embedded in KSH-04) | `6861f62e5cb41ceb03e26dc571bcb6780507840d82dc5df9af862b4f4c4958c9` |

Rebuild: `python3 plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py` (writes HTML, plain headless Chrome PDF, runs the DOM sheet audit). Needs `plans/trim-sheets/src/data/unit-plan.json` for the key plan.

## What it was built from
- **Base (Gemini-built, copied):** `plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py` from branch `feat/kitchen-wainscot-and-crown-20261216` (PR 68, "imported as authored, 16 Dec"): `Svg` helper, `fr()` fractions, `mini_key`, `title_block`, sheet CSS, `BANNED` list, DOM checker, Chrome PDF build. Changes: paths, stem, title-block wording, and the static check now allows one embedded `data:` image. That set has no South wall elevation (South is "no wainscot"), so the South wall drawing is new, from the numbers below.
- **Facts:** Google Doc `15rna63ewqjV72k5aME4E1x5lprsUTcziEwXuolR_upM` sections 1 (South wall geometry), 3 (A to E) and 4 item 2. Pendant P1 (sections 2, 4.1) excluded. Kitchen record `kitchen/SPEC.md` (pie-safe decision lines 117, 161; close-in hold line 5; shelves line 184). Electrical record `electrical/SPEC.md` (S1/S2 42 in. AFF updated 2026-12-16; sink wall limits; pie safe opening about 26 to 59 in.). `continuity/CURRENT-DECISIONS.md` row on pie-safe sealing (Tisa, 2026-12-16 18:23 PT). Photos IMG_6103/6104/6105 (21 Nov).
- **Gemini shelf HTML or renderings:** none found. The walnut Doc holds two inline images, both marketplace photos of the disqualified LED wafer pack (pendant section). No Drive file in to-triage is a shelf sheet. The separate Doc `2026-12-16 ... High-End-Design-Directions ...` holds web product reference photos (one of walnut shelves with a brass rail, one brass bracket set), not generated renderings; not added.

## Locked vs open
- From the write-up (taken as settled per Tisa: "it already determined the height"): shelves 26-1/2 to about 66 W, bottoms 54 / 68-1/4 / 82-1/2 AFF, 11 deep, 1-3/4 thick (for M1); blocking 2x6 flat, #10 x 3, 24 to 70 W, rows centred 54-3/4 / 69 / 83-1/4.
- Rulings (Tisa 2026-12-16): pie safe top sealed before walled off; method `[RUL-20261216-12]` (18:51 PT): seal the top gaps against rain from inside, leave the side vents open for airflow, no work from outside; product is the crew's pick. KSH-00, KSH-04, KSH-06 updated to it. The kitchen record now reads the 22 Nov "no open shelves" as about the recess itself, so that item left the open list.
- Mounting M1/M2/M3: OPEN, owner later. Blocking drawn for all three.
- PM suggestions on the sheets (labelled): pie-safe top seal method (plywood or 2x plus exterior polyurethane sealant, lead-safe handling); solid backing 46 to 86 AFF at the two M3 bracket lines (the write-up blocks only 46 to 52 for Shelf 1; Shelves 2/3 bracket legs reach 60-7/8 and 75-1/8, below Rows 2/3); two screws per block end.
- Open list: KSH-06 (16 items).

## Checks
- Sheet audit (copied DOM checker): PASS, 0 findings, min SVG label 11.5 px, min HTML 12 px, no banned words, no decimals, no `$`.
- PDF: 7 pages, plain headless Chrome.
- By eye: every sheet rendered (Chrome screenshot of the HTML, cropped per sheet, because no PDF rasterizer is installed on this Mac) and opened; overlaps and clipped labels fixed. Orientation: facing south, SE corner 0 at left.
- Not run: 390x844 audit (Builder Plan only), `tools/fast_preflight.py`, the three-role review.
