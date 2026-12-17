# Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan · Builder Plan R1 (EN) · SAVE POINT

- **Status:** STAGED for Tisa's review. English only. Not merged, not published. Draft PR on branch `kitchen-walnut-shelf-blocking-plan` (brief named this branch; the overlay's `feat/<slug>-<date>` pattern was not used).
- **Written:** 2026-12-16 18:46 PST; updated 19:01 PST for the pie-safe slit method; draft PR 70 (`date`).
- **Author runtime:** Claude Code subagent, Anthropic Claude Opus 5.5 (`claude-opus-5-5`), started by the Unit 4 PM seat (Claude Code, Fable 5.2).
- **Not yet done (plan-producer §6):** presentation to Tisa at review start, the three-role review, Guided and Interactive plans, Spanish. No served phone preview route exists for unmerged plan pages (overlay).

## Files
| File | SHA-256 |
|---|---|
| `builder-en.html` | `b5753775bd653f5f55175e061e722c71d998c275eaff188849548d4b6b579989` |
| `builder-en.pdf` (8 Letter landscape pages) | `d57a0996a731a04aa8b023455a0fcc801eeb753ed27ae12f1308193cedc13974` |
| `src/build_shelf_blocking_plan.py` | `dca018b921ae84e573c80a2d421474f850a96fae930b593f3b19e1c652d41c82` |
| `assets/pie-safe-top-slit.jpg` (crop of `wiki-images/kitchen-south-sink-open-studs.jpg`, top of the pie safe; embedded in KSH-04) | `6c765a11c1e61791643eb964af972f8bcdc2cec8d97ae86fed0b396ac7e1ebc8` |
| `assets/south-wall-2026-11-21.jpg` (resized IMG_6104; no longer used on a sheet, kept) | `6861f62e5cb41ceb03e26dc571bcb6780507840d82dc5df9af862b4f4c4958c9` |

Rebuild: `python3 plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py` (writes HTML, plain headless Chrome PDF, runs the DOM sheet audit). Needs `plans/trim-sheets/src/data/unit-plan.json` for the key plan.

## What it was built from
- **Base (Gemini-built, copied):** `plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py` from branch `feat/kitchen-wainscot-and-crown-20261216` (PR 68, "imported as authored, 16 Dec"): `Svg` helper, `fr()` fractions, `mini_key`, `title_block`, sheet CSS, `BANNED` list, DOM checker, Chrome PDF build. Changes: paths, stem, title-block wording, and the static check now allows one embedded `data:` image. That set has no South wall elevation (South is "no wainscot"), so the South wall drawing is new, from the numbers below.
- **Facts:** Google Doc `15rna63ewqjV72k5aME4E1x5lprsUTcziEwXuolR_upM` sections 1 (South wall geometry), 3 (A to E) and 4 item 2. Pendant P1 (sections 2, 4.1) excluded. Kitchen record `kitchen/SPEC.md` (pie-safe decision lines 117, 161; close-in hold line 5; shelves line 184). Electrical record `electrical/SPEC.md` (S1/S2 42 in. AFF updated 2026-12-16; sink wall limits; pie safe opening about 26 to 59 in.). `continuity/CURRENT-DECISIONS.md` row on pie-safe sealing (Tisa, 2026-12-16 18:23 PT). Photos IMG_6103/6104/6105 (21 Nov).
- **Gemini shelf HTML or renderings:** none found. The walnut Doc holds two inline images, both marketplace photos of the disqualified LED wafer pack (pendant section). No Drive file in to-triage is a shelf sheet. The separate Doc `2026-12-16 ... High-End-Design-Directions ...` holds web product reference photos (one of walnut shelves with a brass rail, one brass bracket set), not generated renderings; not added.

## Locked vs open
- From the write-up (taken as settled per Tisa: "it already determined the height"): shelves 26-1/2 to about 66 W, bottoms 54 / 68-1/4 / 82-1/2 AFF, 11 deep, 1-3/4 thick (for M1); blocking 2x6 flat, #10 x 3, 24 to 70 W, rows centred 54-3/4 / 69 / 83-1/4.
- Rulings (Tisa 2026-12-16): pie safe top sealed before walled off; method `[RUL-20261216-12]` (18:51 PT) and the PM's follow-up from Tisa's zoomed photo (kitchen/SPEC.md pie-safe line): the gap is the thin full-width slit where the sloped top board meets the back boards, daylight at its left end; from inside, mist and hand-scrape (lead-safe, HEPA), foam backer rod, full-width polyurethane bead, wood strip first if over about 1/2 in.; no canned foam alone, no lid, no flashing tape, no outside work; the three round side vents stay open; the cover wall is built tight. KSH-00, KSH-04, KSH-06 carry it. The kitchen record now reads the 22 Nov "no open shelves" as about the recess itself, so that item left the open list.
- Mounting M1/M2/M3: OPEN, owner later. Blocking drawn for all three.
- PM suggestions on the sheets (labelled): solid backing 46 to 86 AFF at the two M3 bracket lines (the write-up blocks only 46 to 52 for Shelf 1; Shelves 2/3 bracket legs reach 60-7/8 and 75-1/8, below Rows 2/3); two screws per block end.
- Open list: KSH-06 (17 items).
- PM review fixes (2026-12-16 evening): picture rail removed from KSH-01 per Tisa's ruling of no existing moulding (`[RUL-20261216-10]`, `-11`), noted as open-list row 17; KSH-01 legend moved below the drawing so no text crosses a drawn object; KSH-00 names the source in plain words (walnut shelves write-up in to-triage, 16 Dec 2026, Google Doc; layout from the kitchen wainscot and crown sheet set R1), no Drive link on the sheet.

## Checks
- Sheet audit (copied DOM checker): PASS, 0 findings, min SVG label 11.5 px, min HTML 12 px, no banned words, no decimals, no `$`.
- PDF: 8 pages, plain headless Chrome.
- By eye: every sheet rendered (Chrome screenshot of the HTML, cropped per sheet, because no PDF rasterizer is installed on this Mac) and opened; overlaps and clipped labels fixed. Orientation: facing south, SE corner 0 at left.
- `tools/fast_preflight.py`: ok. Pre-push gate: ALL 9 GATES PASSED on each push.
- Not run: 390x844 audit (Builder Plan only), the three-role review.

## Readability pass (PM request with Tisa's words, 2026-12-16 ~19:35 PST)
- Number style: number, non-breaking space, `in.`; fractions trade style `68-1/4 in.` (Unicode fraction glyphs cannot show 11/16 or 15/16, so one style throughout). Fastener sizes (`#10 x 3 in.`) and lumber (`2x6`) as the trade writes them.
- No sentence carries three or more measurements: those became lists or tables (label first). Ranges read `24 in. to 70 in. from the SE corner`. Single-letter position and source codes removed from text and drawings; "t" replaced by "floor build-up"; subfloor heights in their own columns. Correction (Tisa via oversight, 19:36 PT: "AFF is fine to keep as short hand, but the rest is just clutter"): AFF kept as trade shorthand, defined once in the KSH-00 key and used in table headers; mounting codes M1/M2/M3 replaced by plain names (concealed steel rods, aluminium rail, brass brackets); S1/S2 kept because the electrical plan uses them (said in the key).
- New sheet KSH-07, "Where each number comes from"; only field-verify items say "check on site". Key heights on drawings are 12.5 to 13 px bold; notes stay 11.5 px.
- No value changed.
