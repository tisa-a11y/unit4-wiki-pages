# Kitchen 3-Part Easy-Install Wainscot & White PVC Ceiling Crown Builder Plan, Guided Plan & Lowe’s Takeoff: Save Point

English Builder Plan (`10` Letter-landscape sheets, `Sheet 1` to `Sheet 10`) + English Guided Plan (`6` responsive mobile / Letter-portrait parts, `Part 0` + `Parts 1 to 5`, with full-height `0"`–`121-1/2"` equal-scale full-wall renderings across all 6 Kitchen walls) + 1-Page Printable SF Lowe’s `#3095` Bulk Quote & Store Takeoff Sheet (`Unit4-Kitchen-Wainscot-and-Crown-Lowes-Takeoff_EN.{html,pdf}`).

## Status (17 Dec 2026 — `2026-12-18T00:30:00Z`)

- **Staged working draft for Tisa's review on branch `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`, Bead `unit4-61d.1`). Not published.** Not linked from any wiki page, not merged to `main`, no Spanish (`_ES`) in this pass.
- Authored 16 Dec by a Gemini seat, ported to git 16 Dec by Claude Code (Anthropic, Claude Opus 5.5), and redesigned/expanded 17 Dec by Google Antigravity desktop (Gemini 4 Carbon High, conversation `516c1cb5-5dd8-45b1-94d7-0574e92e9154`) directly from Tisa's `2026-12-17 01:26–15:54 PT` directions (`to-triage/2026-12-17_0212_tisa_owner_Kitchen-Only-Primed-MDF-Wainscot-Fridge-Check-and-Edwardian-Casing-Rulings.md`): **100% Kitchen-only scope**, **3 open-wall wainscot sections + verified continuous `9-1/4" × 3/4"` stock `1×10` primed pine baseboard behind the Haier refrigerator**, **3-Part Easy-Install Lowe’s System (`SF Lowe’s #3095`: Part 1 snip-to-fit waterproof white cellular PVC `11/16"×1-1/8"` base cap `#209629` + `5/16"×3/4"` box cove-bead `#999424` cut with handheld `45°` miter snips `#5300902`; Part 2 lightweight `12-ft` `3-5/8"` waterproof white cellular PVC ceiling crown `#443055`; Part 3 off-the-shelf no-rip `1×10` `9-1/4"` primed pine baseboard `#6841438` + primed MDF S4S `1×3` `#5949`, `1×4` `#6093`, `1×2` `#5733`)**, **reused original Edwardian doorway casing transition details**, **low wall outlets & entry dimmer switch marked approximate and not set**, **6 real-life moulding & finished look photos embedded in all deliverables**, and **standalone 1-page printable SF Lowe’s `#3095` Pro-Desk Bulk Quote & Store Takeoff Sheet**.

## Owner decisions

- **Wainscot height: SETTLED (Tisa, 16 Dec 2026, about 17:52 PT).** Her words: "wainscot height should match the final height of the countertop."
  - Recorded in `continuity/CURRENT-DECISIONS.md` section B and `kitchen/SPEC.md` (Cabinetry) through `safe_unit4_write.py`, by the Unit 4 PM seat.
  - The sheets draw the 36" target and set the cap top from the installed countertop on site, so the two meet flush.
  - The 45" and 41" to 42" options are dropped.
- **No existing Kitchen moulding; board and batten: SETTLED (Tisa, 16 Dec 2026, 18:45 and 18:47 PT, `[RUL-20261216-10]`, `[RUL-20261216-11]`).**
  - Her words: "the kitchen has no molding at all whatsoever and no picture frame molding. what's being built out is a board and batten moulding plan" and "the kitchen walls and ceiling were complete demoed".
  - Recorded in `continuity/CURRENT-DECISIONS.md` and `kitchen/SPEC.md` §4 by the PM seat.
  - Carried at `ec9dc1f` and `edc3c4e`: every piece of Kitchen trim is new, including a new 1×12 base ripped to 9-1/2" (3 sticks), and the wainscot is called board and batten.
- **Old South-wall (pie-safe) recess: SETTLED (Tisa, 16 Dec 2026, 18:51 PT, `[RUL-20261216-12]`).** Seal only the gaps at the top against rain; the side vents stay open for airflow.
  - Recorded in `continuity/CURRENT-DECISIONS.md` and `kitchen/SPEC.md` (Concept, §7) by the PM seat.
  - Carried at `d4aae04` (KW-09 S1/S2, KW-10 Step 1).
- **Sink pendant: SETTLED (Tisa, 16 Dec 2026, 18:44 PT, `[RUL-20261216-09]`).** It sits at the centre of the new sink base, 91-1/2" W, which KW-02 already draws.
- **West Nook: two equal panels: SETTLED (Tisa, 16 Dec 2026, 19:01 PT, `[RUL-20261216-13]`).** Her words: "two equal panels sounds fine, but there's the return that's also empty".
  - Recorded in `continuity/CURRENT-DECISIONS.md` section B by the PM seat.
  - The sheets draw two equal 25-3/4" bays with one centre stile, and a 3-1/4" corner stile at the step corner (millwork review).
  - CURRENT-DECISIONS row 136 now records 25-3/4" bays, as drawn (synced by the PM seat after round 8; file SHA-256 `408576df96bf…`).
  - Her second clause is resolved: she meant the nook's own return, the step, which keeps its one matching bay ("i mean the west wall is a nook with a return").
- **W2-N (root's clause, 16 Dec 2026, in `electrical/SPEC.md` cable B and CURRENT-DECISIONS):** centre 5-3/4" E of the bare west studs (window 5-1/2" to 6-1/2"), about 4-1/8" to 5-1/8" from the stone face. Taped reach to the range-side counter end 23-1/2" or less (code 24"). The box sits on new 2x blocking, never on the corner post. If the post face is more than 4-1/2" from the bare studs: stop and ask. Carried at `a6884c4`.
- **Required low wall outlets (`N-LOW` and `W-NOOK`, sorted 16 Dec evening, `continuity/CURRENT-DECISIONS.md` row 221):** required outlets under the wall-space rule (`CEC 210.52(A)`) with proposed positions (`70-9/16"` east on North Bay 2 and `44"` north on West Nook North Bay, both at `13-1/2"` AFF); printed as `"Required outlet, proposed position"` on `KW-04`, `KW-05`, `KW-09` and `KW-10`.
- **West range wall backer, low island trim & rear clearance: SETTLED (Tisa, 17 Dec 2026, `[RUL-20261217-12..14]`).**
  - Behind the `30"` Viking `VGCC5304BSS` range (plus about `3"` each side), `1/2"` cement backer board runs from the floor (`0"`) up; `1/2"` drywall stays behind the `18"` base cabinets (`KW-00`, `KW-06` elevation and section, `KW-10` Step 2).
  - The low `1"` island trim with no backguard stands (`LOCKED`), and rear clearance is closed (zero flammability/backguard doubt printed on the sheets).
- **West range wall stone ledge: ON HOLD, PENDING OWNER (Tisa, 17 Dec 2026: *"put the ledge plan on hold until i get more info"*).**
  - `KW-06` (and cross-references on `KW-00`, `KW-02`, `KW-08`, `KW-09`, `KW-10`, `KW-11`) stamps the West range wall stone ledge, `2×6` ledge blocking, and steel cleats **`ON HOLD, pending owner`**, prints **zero ledge height** anywhere on the sheets, and points to the **west range wall plan (draft pull request 73)**.
- **Still open, all Tisa's (printed as `OPEN` / `PROPOSED` on the sheets):**
  - West range ledge height, depth, continuous vs. two side pieces, `W1` height (`39-1/2"` proposed), exact heatproof stone slab, and left-edge finish (`Cloé Jolly` trim vs. painted wood).
  - Unassigned `1/4"` across the `66-1/4"` West range wall (`18" + 30" + 18" = 66"` in `kitchen/SPEC.md`), and whether `Cloé Crème` tile stops at `117-1/2"` AFF inside the `9-5/8"` hood-crown gap or continues `4"` higher to `121-1/2"` AFF.
  - Group 1 (Living + Dining), Group 2 (Bedroom) and Group 3 (Hallway) store frame profiles, Group 4 (Bathroom) optional under-cap moulding, and whether `KW-01` and `KW-11` stay in this kitchen set or move to their own whole-unit trim plan.

## Direct Owner Rulings Carried (`2026-12-17 01:26–02:12 PT`, Tisa Vo -> `ag-unit4-desktop-516c1cb5`)

Logged verbatim in `to-triage/2026-12-17_0212_tisa_owner_Kitchen-Only-Primed-MDF-Wainscot-Fridge-Check-and-Edwardian-Casing-Rulings.md`:
1. **Kitchen-only scope (`02:07:09–02:09:36 PT`):** *"you're only supposed to be scoped to the kitchen"* · *"Yes, strip out whole unit map and make this kitchen only"*. Removed the whole-unit 5-group map and `Groups 1–4` rollup, renamed the output files to `Unit4-Kitchen-Wainscot-and-Crown-Builder-Plan_EN.{html,pdf}`, and excluded the out-of-scope West range-wall stone-ledge section (*"this has nothing to do with the waincoting so not your problem"*, `01:26:28 PT`), covering only the two `28-5/16"` range-wall `4"` ceiling crown runs flanking the `8-5/8"` hood shroud (`[RUL-20261217-25, -29]` also withdrew moving the right range counter outlet `W2-N` to the North wall).
2. **3 open-wall wainscot sections + verified refrigerator backing (`02:08:42 PT`):** *"and there are only 3 sections of open wall that need the wainscoting, while i need you to verify whether the area behind the fridge needs it"*. Verified against `manuals/Haier-QJS15HYRFS-Installation-Manual.pdf` (`49-1000588 Rev. 1`, pp. 7–9, 20) & Spec Sheet (p. 2): Haier requires a **`2"` (`50 mm`) rear condenser air clearance** (`0"` sides, `0"` top). Behind the `28"` fridge (`54"`–`82"` north) and on the `14-1/2"` hallway pier (`82"`–`96-1/2"` north), install **no `36"` wainscot** (a `1-1/2"` cap at `36"` AFF would choke rear airflow or push the counter-depth fridge out); run **`9-1/2" × 3/4"` baseboard continuously (`42-1/2"`)** from the `18"` base cabinet side to the reused Hallway Edwardian casing, sitting cleanly inside the `2"` rear air gap (`1-1/4"` air space left) and cutting out of Stick 3.
3. **Factory-primed MDF S4S boards approved for wainscot (`02:09:18 PT`):** *"i also specified to the gemini session that i'm totally okay with using cheaper mdf for this"*. Specified factory-primed MDF S4S boards (`1×3` battens, `1×4` top rail, `1×2` flat cap, `1×12` ripped to `9-1/2"` baseboard) alongside the `4"` primed MDF ceiling crown, with double shellac/urethane sealing on all raw cut and ripped edges and elastomeric paintable caulk along the floor joint (noting solid finger-jointed primed pine as a 1-for-1 substitute for the `3` floor baseboard sticks if preferred).
4. **Simple Kitchen takeoff totals + Reused original Edwardian doorway casing details (`02:11:11 PT`):** *"i only needed the material and total for takeoff. ugh this is stupid. keep in mind that we are reusing the original edwardian casing, so addressing how two different profiles are supposed to meet should be addressed"*. Added enlarged `Detail 1` (same-wall plinth square-butt vs. thinner moulded edge `45°` eased chamfer at East Hallway opening) and `Detail 2` (inside-corner batten scribe + `1-1/2"` proud cap `45°` mitered self-return `1/8"` shy of casing at Southwest rear door) on `Sheet 7`, plus a clean 5-row Kitchen-only material & stick takeoff on `Sheet 9` (`4 × 16-ft` crown + `12 × 8-ft` boards = `16` sticks total).
5. **Spacious, code-free human readability (`02:12:05–02:12:14 PT`):** *"The builder plan also has to be human readable. this means you have to format it so that it's cloean to read. right now it's messy and convoluted and full of messy numbers and codes"*. Stripped every shorthand code (`KW-..`, `C-1..C-6R`, `KD-1..KD-4`, `G1..G5`, `W2-N`, `N-LOW`, `W-NOOK`, `SW-ENTRY`, `REF-1`, `HD-1`), increased cell/card breathing room, and verified all 9 rendered pages visually at `1650 px`.

## Files

| File | SHA-256 |
|---|---|
| `Unit4-Kitchen-Wainscot-and-Crown-Builder-Plan_EN.html` | `555e9d3b19879e0fa7b15a9bb685bb50c01aedc7c881a4d44a614fad0fe0b4e1` |
| `Unit4-Kitchen-Wainscot-and-Crown-Builder-Plan_EN.pdf` (10 pages, `792 × 612 pt`) | `96e9a17b55b63411ed5de8b04ec369f07079d63c5434b644482328c26b9fce44` |
| `Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN.html` | `81302ad80ff9667738b16f53e2d1a81c4a8947238cc78f8b1cd8b63f09eee77c` |
| `Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN.pdf` (6 pages, `612 × 792 pt`) | `28ec176926331e07fbb11e60a5f0e1431126500eda21861b31ec35802439807a` |
| `Unit4-Kitchen-Wainscot-and-Crown-Lowes-Takeoff_EN.html` | `bd978b40c4caec8bf2ad08facfc3b1f36f5e9909c04308e3940056b0849762ed` |
| `Unit4-Kitchen-Wainscot-and-Crown-Lowes-Takeoff_EN.pdf` (1 page, `612 × 792 pt`) | `336e6eea085c26beb46d094b50c5b2d9e4a30d919f25fca3972b2b6f6210a6a7` |
| `src/build_kitchen_wainscot_plan.py` | `c74cd490f7bca69667d4057a53e4acc3eee61b37d426e16513150272d2c1349b` |
| `src/build_kitchen_wainscot_guided_plan.py` | `b69ae3d13ed174db26e01388765ac8dc56c19e0a61d8f4595cbd8d41cf3f8700` |
| `src/build_kitchen_lowes_takeoff.py` | `97b1c50d9f6473267b694f267d30b8a7cf861208e22277c12f08fb18893a843f` |
| `src/data/moulding-photos-b64.json` | `4b2878d091dc873e0884e5ae617aacdbd28d2c3f19273f35ea3ad6e2d40a00db` |

As-authored (16 Dec to-triage) hashes, kept for provenance: PDF `decdafa37b15…`, HTML `07639b405e52…`, source tar `a80979581100…`. The first commit on the branch holds those bytes unchanged.

## How to change this plan

Edit `src/build_kitchen_wainscot_plan.py` (Builder Plan), `src/build_kitchen_wainscot_guided_plan.py` (Guided Plan), or `src/build_kitchen_lowes_takeoff.py` (1-Page Lowe's Takeoff Sheet), then from the repo root:

```
PYTHONDONTWRITEBYTECODE=1 python3 -B plans/trim-sheets/kitchen/src/build_kitchen_wainscot_plan.py
PYTHONDONTWRITEBYTECODE=1 python3 -B plans/trim-sheets/kitchen/src/build_kitchen_wainscot_guided_plan.py
PYTHONDONTWRITEBYTECODE=1 python3 -B plans/trim-sheets/kitchen/src/build_kitchen_lowes_takeoff.py
python3 tools/check_print_sheets.py plans/trim-sheets/kitchen/*.html
```

The generator writes the HTML and the plain-Chrome PDF into this folder and runs its own sheet audit (DOM fit, overlap, clipping, banned words). It reads the shared unit floor plan from `plans/trim-sheets/src/data/unit-plan.json`. Never hand-edit the HTML.

## Changes made in the port (16 Dec, Claude Code)

1. Generator made to run from the repo: reads `../../src/data/unit-plan.json`, writes into this folder, builds the PDF with plain Chrome, and falls back to Chrome `--dump-dom` for its audit when Selenium is not installed. With no other edit it reproduced the staged HTML byte for byte.
2. **W2-N window matched to `electrical/SPEC.md` (16 Dec):** "5-1/2" to 6-1/2" E" became "5-1/2" to 6", never more" (KW-00, KW-04, KW-11). The electrician check behind the 16 Dec STOP box found 6-1/2" can break the 24" wall-line reach.
3. **Ceiling lights matched to `electrical/SPEC.md` circuit 8 (16 Dec):** removed the cancelled "main ceiling light" from KW-02, and moved the sink pendant from 87" W to 91-1/2" W. The five recessed lights are a draft with positions not fixed, so they are not drawn here.
4. Readability: `tools/check_print_sheets.py` found 45 items (arrows, exclamation marks, "zero prices" notes, `<=`/`>=` shorthand, "w/ C-10", "#8"). All rewritten in plain words; now 0.
5. KW-09 panel 1: the ledge swatch overlapped the panel's subtitle. Moved down.

## Author checks (16 Dec, on the pushed candidate)

- Generator sheet audit: 12 sheets, min HTML text 12px, min SVG label 12.5px, 283 labels, 0 DOM findings, 0 banned words: PASS.
- `tools/check_print_sheets.py`: 0 findings: PASS.
- `tools/fast_preflight.py`: ok.
- All 12 PDF pages rasterized (`tools/pdf_pages.js`, 1650 px wide) and looked at.

## Holds and open items (as R1 prints them)

- HOLD: ceiling crown blocking goes in, and open-wall tape checks are recorded, before the ceiling drywall. Over East 13" to 27-1/2" N (Dining Subpanel strip), crown nails go up into ceiling blocking only.
- OPEN: floor buildup t (about 3/4") and finished ceiling height after the new drywall.
- OPEN: NW corner stud edge for W2-N; low wall outlets N-LOW and W-NOOK with the electrician.
- West nook: settled as 2 equal bays (`[RUL-20261216-13]`; see Owner decisions). Still a field check: the SW door casing deduction.

## Known gaps not fixed in the port (for the review fix pass)

- KW-11 lists the Living + Dining frame moulding as 1-3/4" #123318, but that profile is still Tisa's open choice (16 Dec Lowe's take-off note), and the published R3 sheets name #105671.
- KW-10 stick bars for the 1×4 rail and 1×2 cap draw only one stick each, while the text lists three.
- The kitchen wainscot and crown are not yet in `kitchen/SPEC.md` or `continuity/CURRENT-DECISIONS.md`; they live only in the 16 Dec owner record. Write them in once Tisa settles the height.

## Fix pass after review round 1 (16 Dec 2026, Claude Code)

- **Height.** Wording now says "wainscot top at finished countertop height": a 36" target, set from the installed counter. The stile formula is printed for a counter or baseboard that differs.
- **Open owner choices.** Marked OPEN on the sheets, not silently decided:
  - West nook: 1 bay drawn, 2 bays dashed, "do not cut nook stiles until chosen".
  - Group 1 frame profile.
  - Range-wall left tile edge finish.
- **W2-N.** An electrical specialist check (Claude Opus 5.5 subagent; trade-electrical, unit4-electrical-specialist, sf-code-check) found that "5-1/2" to 6" from the finished west face" fails the 24" reach at 6" (24-1/4").
  - Sheets now say: 5-3/4" E of the bare west studs (5-1/2" to 6-1/2", never more); 4-1/8" to 5-1/8" from the stone face; about 22-5/8" of reach; box on new 2x blocking, not on the corner post.
  - KD-1 chain: 1/2" + 7/8" + 4-3/8" + 19-3/4" = 25-1/2".
  - **`electrical/SPEC.md` and CURRENT-DECISIONS still carry the old window.** So does the published kitchen electrical STOP box. The correction was sent to the Unit 4 PM seat to write through `safe_unit4_write.py` and route.
- **Range-wall rough-in hold added (KW-06, KW-10).**
  - 2x6 ledge blocking (41" start in the W1 bay).
  - Steel cleats at 43-3/4".
  - Cable setback with nail plates.
  - Hood height and shroud VERIFY IN FIELD.
  - Natural or sintered stone only.
  - Close-in hold before step 2.
- **North wall.** The wainscot starts 1/8" off the counter (caulk joint), 89-7/8" net, three equal 26-5/8" bays, stile west edges at 25-5/8", 54-3/4", 83-7/8" and 113" E.
- **Step.** The nook runs through the inside corner; the step bay is 25-3/4"; the outside end is a 45° mitered return.
- **Drawings.**
  - KW-05: true open-door envelope.
  - KD-4: redrawn as a plan.
  - KW-07: 29-1/2" + 1/4" chain.
  - KW-10: every packed stick drawn; C-6L 37" and C-6R 34".
  - Low outlet labels moved out of the baseboard.
  - KW-01: label clear of the wall line.
- **Words.**
  - A key on KW-00 defines AFF, t and every tag.
  - Circuit tags written as words.
  - History text and "0 …" fields removed.
  - The cable-boring how-to now points to the electrical plan.
  - Fasteners completed: cap into rail, blocking screws, base nails, 23-ga 1-3/8" max, pre-drill MDF return tips.
  - P1 clearance taken to the canopy edge (about 7").
- **Not done (needs Tisa or another plan):**
  - Whether the whole-unit rollup moves off this plan.
  - A South wall elevation.
- **Checks:** generator audit 0 findings; `tools/check_print_sheets.py` 0; all 12 pages rasterized and looked at.

## Review (16 Dec 2026, round 1): FAIL, a fix pass is needed

- The receipt is in the Unit 4 share: `04 Reviews/2026-12-16_Kitchen-Wainscot-Crown-R1_Cross-Family-Review_Gemini.md`.
- Route: consumer Gemini, Task mode, Carbon, one chat per role. Candidate `409c86e`. 0 candidate bytes changed.
- Results:
  - Records: PASS WITH FIXES.
  - Build: FAIL (6 blocking).
  - Reader: FAIL (6 blocking).
- The merged fix list (12 groups) is in the receipt. One Reader finding was rejected: the KW-05 crown band is drawn at 4".
- The W2-N datum item goes to the electrical specialist and `electrical/SPEC.md` before the sheets change.
- Build and Reader each recommend: keep the wainscot at 36", and build the West nook as 2 bays. Both are still Tisa's decisions, along with:
  - the Group 1 frame profile;
  - whether the whole-unit rollup stays on this kitchen plan.

## Review (16 Dec 2026, round 2): FAIL, second fix pass done

- Same route and receipt file (round 2 section). Candidate `93afb66`. 0 candidate bytes changed.
- Results:
  - Records: PASS WITH FIXES (3 blocking).
  - Build: FAIL (6 blocking).
  - Reader: FAIL (14 blocking).
- All three agree the height ruling is carried on every sheet and nothing prints the 45" or 41" to 42" options.
- The blocking items were checked in the generator before fixing. All were real. The main ones:
  - KW-02 still printed W2-N at "6\" E" and a 90" wainscot.
  - The whole-unit rollup was not marked OPEN.
  - KW-11 row 6 printed a 23" reach limit (the limit is 24").
  - The two hood return tips cannot come from Stick 1's 6-1/4" offcut.
  - The ledge blocking and cleats had no fasteners.
  - KW-10 Step 1 listed only three rough-in boxes.
  - Several crew-facing codes had no definition: pie-safe, cable B, cabinet catalogue codes, revision tags, KS-1/KS-2/KS-B1.
  - Labels crossed lines on KW-01, KW-03, KW-04, KW-05, KW-07 and KW-08.
- Second fix pass, commit `549b79f`:
  - Every blocking item is fixed.
  - So are most non-blocking items: KW-11 lengths in feet and inches, slab OPEN on KW-06, plain cabinet names, the crown baseline and bottom-edge check, and the G2 "20 to 22" sticks.
- Not done:
  - A South wall elevation (non-blocking).
  - A printed "no glue" line: the house rules ban unused-item notes, so KW-10 says "Mechanical Only".
  - A recommendation printed beside the owner's open items: they are Tisa's to decide.
- Checks: generator audit 0 findings; `check_print_sheets.py` 0; `fast_preflight.py` ok; all 12 pages rasterized and looked at.
- Review round 3 follows on the same route.

## Review (16 Dec 2026, round 3): Records PASS, a third fix pass is done

- Same route and receipt file (round 3 section). Candidate `549b79f`.
- Results:
  - Records: PASS, Blocking: None.
  - Reader: FAIL, Blocking: 3. All three were labels crossing drawing lines: the W1 and Subpanel labels on KW-02, the hood label on KW-06, and the hall dimension on KW-07.
  - Build: FAIL, Blocking: 1. The ledge cleat and backer screws ("2\" max") could poke out the back of the 1-1/2" blocking toward the cables, and the cleat legs would hold the backer off the wall.
- Third fix pass, commits `45ee301` (Reader and Records) and `331c9ce` (Build):
  - Labels moved, with leaders, and checked on the rasterized pages.
  - Cleats: #12 screws, 1-1/2" long at most. Backer: 1-1/4" cement-board screws. Both stop inside the blocking.
  - The backer is notched around the cleat legs, which keeps the SPEC order (cleats before close-in).
  - Small notes also fixed:
    - approximate E1, E2, S1 and S2 stations;
    - circuit 2A and 2B in the key;
    - the rail and cap net length (15 ft 1-1/8 in);
    - the KW-09 reveal and stile clearance;
    - the cap nail length.
- Checks: generator audit 0 findings; `check_print_sheets.py` 0; all 12 pages rasterized and looked at.
- Review round 4 follows on the final candidate.

## Review (16 Dec 2026, round 4): Blocking None on all three roles

- Candidate `331c9ce`.
- Results:
  - Build: PASS, Blocking: None (chat `7604cf96f5521f03`).
  - Reader: PASS, Blocking: None (chat `ed4703c90660eb68`).
  - Records: PASS, Blocking: None (chat `80b88fd973ae3399`).
- Records found a newer owner ruling in `kitchen/SPEC.md` §4 and CURRENT-DECISIONS: Tisa, 16 Dec 2026, 18:45 PT, `[RUL-20261216-10]` and `-11`.
  - Her words: "the kitchen has no molding at all whatsoever and no picture frame molding. what's being built out is a board and batten moulding plan".
  - Why: the kitchen walls and ceiling were completely demoed.
  - The decision row names this plan (PR 68) as affected.

## Owner ruling carried (commit `ec9dc1f`)

- Every piece of Kitchen trim is new:
  - The 9-1/2" base is new 1×12, ripped: 3 sticks, drawn on KW-10 and ordered on KW-11 (16 ft 3-3/4 in).
  - KW-03 and KW-10 Step 6 now say "new base".
  - KW-11 row 12 is now a new-base height check.
  - KW-00 adds the lock note "All Kitchen Trim Is New".
- "Shaker" wording on the sheets becomes "board-and-batten" (the stiles are the battens). The stack and sizes do not change.
- Checks: generator audit 0; `check_print_sheets.py` 0; all 12 pages rasterized and looked at.
- Review round 5 runs on this candidate.

## Preview to Tisa

- 16 Dec 2026, about 17:35 PT, at review start: the PDF was sent to Tisa through the Claude app's file delivery, which reaches her phone. The phone link is the GitHub view of the PDF on the branch: `https://github.com/tisa-a11y/unit4-wiki-pages/blob/feat/kitchen-wainscot-and-crown-20261216/plans/trim-sheets/kitchen/Unit4-Kitchen-and-Whole-Unit-Wainscot-Crown-Plan-Sheets_R1_EN.pdf`. The same link was opened in the Claude Code Browser pane (tab-3). The pane could not be brought forward, because the session was not open in any app window then.
- Draft PR: tisa-a11y/unit4-wiki-pages#68 (do not merge).
- Work record: Bead `unit4-61d.1`.

## Review (16 Dec 2026, round 5): Build PASS; Reader and Records 1 blocking (the same item), fixed

- Candidate `d2d5d0b` (the ruling carried).
- Results:
  - Build: Blocking: None (chat `9d3bc23146300f26`).
  - Reader: Blocking: 1 (chat `37c2526ad740c9f6`).
  - Records: Blocking: 1 (chat `9901a45752f9e708`).
- Blocking (Reader and Records, the same item): the KW-10 Section B header still said "order 9 × 8-ft sticks (crosscuts only)". It now says 12 sticks, and that only the 1×12 base is ripped.
- Non-blocking fixes taken (commit `edc3c4e`):
  - KW-01 G5 now says "new 9-1/2" base".
  - The North base runs to the B18 cabinet side and is fitted on site (KW-04, KW-10 stick bar and Step 6, KW-11 footnote).
  - KW-10: Step 4 primes the ripped base edge; Step 6 waits for the finished floor; the fastening row now names the base.
  - KW-11: base net length is 16 ft 3-5/8 in plus the fit; row 12 gets its inch mark.
- Kept for the next revision:
  - a Group 1 OPEN line on the cover (it overflowed KW-00 before);
  - ceiling-blocking wording on KW-02;
  - batten toe-nailing;
  - a KW-05 label nudge.
- Checks: generator audit 0; `check_print_sheets.py` 0; `fast_preflight.py` ok; all 12 pages rasterized and looked at.
- Round 6 confirms the fixes on `edc3c4e`.

## Review (16 Dec 2026, round 6): Blocking None on all three roles

- Candidate `edc3c4e`. 0 candidate bytes changed during the review.
- Results:
  - Build: Blocking: None, PASS (chat `9cef3ea717076b24`).
  - Reader: Blocking: None, PASS (chat `8ed57d8b8ad744bd`).
  - Records: Blocking: None, PASS (chat `0cb24512cbb85fdf`).
- Records noted (non-blocking) that KW-09 and KW-10 still called the old South-wall recess "sealed". Tisa's 18:51 PT ruling `[RUL-20261216-12]` seals only the top rain gap; the side vents stay open.
  - Because a crew could read "sealed" as sealing the vents shut, this was fixed at `d4aae04`.
  - KW-10 Step 1 also names the South shelf blocking (kitchen/SPEC §7).
  - The KW-11 base note moves out of the * footnote.
- Records round 7 confirms `d4aae04`.
- Kept for the next revision (round 6 non-blocking):
  - the Step-corner base return;
  - countersunk cleat screws;
  - priming after cutting;
  - rail and cap return length;
  - the KW-04 base graphic;
  - label nudges on KW-05 and KW-06;
  - the KD-3 station wording.

## Review (16 Dec 2026, round 7, Records only): Blocking None; review complete

- Candidate `d4aae04` (the sheets) with SAVE-POINT at `7957c7b`. 0 candidate bytes changed during the review.
- Records (chat `2557e812fb140ce5`): Blocking: None, PASS.
  - The three wording changes match the pie-safe ruling and the SPEC.
  - The generator diff changes nothing else.
  - The earlier rulings are still carried; the airlock is clean; the hashes match.
- Non-blocking:
  - The pie-safe ruling is now listed with the others under Owner decisions (this edit).
  - The KW-11 North-base note could move onto its own line (next revision).
- **Review status: Blocking: None on the final sheets.** All three roles passed in round 6, and Records confirmed the post-review wording change in round 7.
- Staged for Tisa. Not merged, not published, no Spanish.

## Fix pass after round 7 (16 Dec 2026, commit `a6884c4`)

Inputs came from the PM seat (Claude Code, Fable 5.2): root's W2-N clause, Tisa's two-panel nook ruling, and a millwork review by the PM seat's Claude Opus subagent, which used outside research.

- **Records re-hashed before relying on them** (SHA-256):
  - `electrical/SPEC.md` `d103cec4dc50…`
  - `continuity/CURRENT-DECISIONS.md` `1edbe921925c…`
  - `kitchen/SPEC.md` `dae7c5b4a66e…`
- **West Nook: two equal 25-3/4" bays.**
  - Stiles: south end 0" to 2-1/2"; centre 28-1/4" to 30-3/4" N.
  - The 3-1/4" corner stile, ripped from 1×4, sits on the nook side at 56-1/2" to 59-3/4" N. The step stile butts its face, so both faces show 2-1/2".
  - Stile count: 8 × 1×3 plus 1 corner stile from the spare 1×4 stick. The order stays at 12 × 8-ft.
  - W-NOOK stays at 44" N, in the north bay (bay centre 43-5/8").
- **W2-N reach:** now "23-1/2" or less" on KW-04, KD-1 and KW-11 row 6. KW-04 adds the corner-post stop rule.
- **Millwork findings taken:**
  - rip only the base and the 1 corner stile (the KW-03 note and subtitle, the KW-10 header);
  - smooth Level 5 drywall in the bays (KW-03);
  - KD-4: the cap stands 1-1/2" proud, so self-return it at a thinner casing (check on site);
  - the spare crown stick covers a recut (KW-10);
  - the fridge pier stays base only.
- **Millwork finding not taken:** a 1×10 base at 9-1/4". The plan keeps a 1×12 ripped to 9-1/2", which the review allowed.
- **Priming:** Tisa's "prime it after it's on" comment was about the dry-room picture-frame moulding. The whole-unit rollup sheets (KW-01, KW-11) print no priming rule. The kitchen KW-10 Step 4 pre-prime comes from the 16 Dec kitchen owner record, §3.
- **Picture rail:** the sheets show none in the Kitchen. The 103-1/2" / 104" rails on KW-01 belong to Groups 1 and 3.
- **Checks:** generator audit 0; `check_print_sheets.py` 0; `fast_preflight.py` ok; all 12 pages rasterized and looked at.
- Review round 8 (Build, Reader, Records) runs on this candidate.

## Review (16 Dec 2026, round 8): Blocking None on all three roles

- Candidate `a6884c4`. 0 candidate bytes changed during the review.
- Results:
  - Build: Blocking: None, PASS (chat `2f79de60e8afab68`).
  - Reader: Blocking: None, PASS (chat `dd2a6d4a7eec957b`).
  - Records: Blocking: None, PASS (chat `3aab6e92c7533be1`).
- Records judged that the sheets should keep 25-3/4". CURRENT-DECISIONS row 136 should be updated from "about 26-1/8"". That edit is the PM seat's, and the PM has been told.
- Non-blocking fixes taken at `90d2706`:
  - KW-09: "10"+ off stiles". At 44" N, W-NOOK now clears the corner stile by 10-1/4", so the old "10-1/2"+" was no longer true.
  - KW-10 Step 2: wainscot bays Level 5.
  - KW-05: self-return the cap at the SW casing.
  - KD-1: "center".
  - SAVE-POINT: the old "West nook 1 or 2 bays" line now says the nook is settled.
- Kept for the next revision:
  - W-NOOK could move to the bay centre, 43-5/8" N; that is the electrician's call;
  - the corner-post stop rule could be repeated on KD-1 and KW-11;
  - table column wrapping;
  - the KW-05 step subtitle wording;
  - the KD-1 note on backer sequence.
- Records round 9 confirms `90d2706`.

## Review (16 Dec 2026, round 9, Records only): Blocking None; review complete

- Candidate `90d2706` (the sheets) with SAVE-POINT at `6b8efad`. 0 candidate bytes changed during the review.
- Records (chat `31081023ae688fff`): Blocking: None, PASS.
  - The four text edits are verbatim, and the generator diff holds nothing else.
  - "10"+ off stiles" is true for both low outlets: N-LOW clears by 11-1/16", W-NOOK by 10-1/4".
  - The rulings are carried and the hashes match.
- Non-blocking:
  - The KW-02 NOOK summary still says "deduct proud SW door casing" (next revision).
  - The SAVE-POINT nook lines were behind the synced CURRENT-DECISIONS row; fixed here.
  - `kitchen/SPEC.md` §2 still lists the West nook bays as open. That file is the PM seat's, and the PM has been told.
- **Review status: Blocking: None on the final sheets `90d2706`.** All three roles passed in round 8, and Records confirmed the follow-up text edits in round 9.
- Staged for Tisa. Not merged, not published, no Spanish.


## 17 Dec 2026 Draft Fixes, Human Readability Pass & Owner-Spec Review (`ag-unit4-desktop-516c1cb5`)

Updated from `49e08f7` in dedicated clone `/Users/tisavo/Code/unit4-wiki-pages-wainscot-fixes-20261217` on branch `feat/kitchen-wainscot-and-crown-20261216` (Google, Antigravity desktop, Gemini 4 Carbon High; commits `5281946`, `9b314f1`, `eaaf446`).

- **Plain-names list (`plan-producer` §3.1):**
  - Title blocks and cover carry the plain plan name and `"Staged Builder Plan · English"` (removed `"Rev R1"` and `"16 Dec 2026"` across `KW-00`..`KW-11` and `<title>`).
  - Subfloor note uses plain words (`"Subfloor: add ~3/4\" floor buildup"`, zero algebraic `t`).
  - Directions and dimensions use full words (`north`, `south`, `east`, `west`, `wide`, `tall`, `deep`, `above 45"`, `at 39-1/2"`; zero letters stuck to numbers like `"9\" N"` or `"25-3/4\" W"`).
  - Plain cabinet and room names (`Range-right 18" base`, `Left 18" base`, `Right 18" base`, `Dining Subpanel`, `covered South recess`, `Viking VGCC5304BSS`, `Zephyr Savona ZSA-E30AS`, `Haier QJS15HYRFS`).
  - Zero occurrences of `permit`, `inspection`, `inspector`, `$`, `"D04"`, crew names, shift dates, or rear-clearance flammability doubt.
- **Page-read & 17 Dec range-wall fixes carried (`KW-00`..`KW-11`):**
  1. `KW-10` Step 1 (`page 11`): reworded pre-drywall electrical/framing step with zero `permit`/`inspection`/`inspector` language.
  2. `KW-04`, `KW-05`, `KW-09`, `KW-10` (`pages 5, 6, 10, 11`): `N-LOW` and `W-NOOK` labeled `"Required outlet, proposed position"` (`CEC 210.52(A)`).
  3. `KW-00`, `KW-03`, `KW-10` (`pages 1, 4, 11`): separated `LOCKED` wainscot-meets-countertop ruling from `RECOMMENDED` board-and-batten stack makeup (`9-1/2"` base + `22-1/4"` battens + `3-1/2"` rail + `3/4" × 1-1/2"` cap).
  4. `KW-06` (`page 7`): added equal-scale (`13.5 px/in` X & Y) cross-section through the proposed stone riser (`3/4"`) and rodded cap ledge (`1-1/4"` × `3-1/2"` projection, `2-3/4"` usable lip, `1/4"` steel L-cleat with `2-1/2"` tongue and `#12 × 1-1/2"` max screw, `1/2"` cement backer notched at cleat and continuing to `0"` floor behind range, `2×6` blocking `~2"` above horizontal `W1` box, `1-1/4"+` cable bore with `1/16"` nail plate, `100%` high-temp silicone); drew concealed `2×6` ledge blocking, three steel cleats, hood wood blocking (`68"–86"` & `104"–121-1/2"`), and floor-up range backer directly on the `1/2"`-per-1-ft framing elevation; stamped ledge & `W1` `PROPOSED / OPEN` with pointer to draft PR `#73`; closed rear clearance (`[RUL-20261217-12..14]`).
  5. Spec alignment (`KW-01`, `KW-02`, `KW-04`, `KW-05`, `KW-06`, `KW-07`, `KW-08`, `KW-09`, `KW-10`, `KW-11`): `18" + 30" + 18" = 66"` + explicit `1/4"` unassigned wall gap on `66-1/4"` West range wall (`KW-06`, `KW-08` `KD-1`); hood bottom `67"` (`67"–68"` target `VERIFY IN FIELD`); `5/8"` clear painted reveal above `40"` upstand (`KW-07`, `KW-09`); `104"` confirmed Living & Dining upper rail (`KW-01`); `2"` Bedroom chair rail (`35"–37"` AFF) + `OPEN` profile (`KW-01`, `KW-11`); `5` Hallway lower `21"` frames (`13-1/2"–34-1/2"` AFF) + `38-1/2"–41"` rail + `OPEN` profile (`KW-01`, `KW-11`); Bathroom `43"` pine stack + `OPEN` under-cap moulding (`KW-01`, `KW-11`); `45"` to `117-1/2"` tile behind shroud with top `4"` in `9-5/8"` crown gap flagged to confirm (`KW-06`, `KW-08` `KD-2`); OEM models cited (`Viking VGCC5304BSS`, `Zephyr Savona ZSA-E30AS`, `Haier QJS15HYRFS`) + `REF-1` (`KW-06`, `KW-07`); `KW-09` clearance diagrams marked `"schematic, not to scale"`.
- **12-page human readability & print-size visual check (`1650 px` PNGs):**
  - Generator sheet audit: `12` sheets, min HTML `12px`, min SVG `11px`, `356` SVG labels, `external=none`, `banned=none`, `DOM findings=0`: **PASS**.
  - `tools/check_print_sheets.py`: `0` findings: **PASS**.
  - Split slash-joined multi-measurement table cells onto one measurement per line across `KW-02`, `KW-04`..`KW-07`, `KW-11`; cleared label/line touches on `KW-01`, `KW-02`, `KW-04` (`North bay 2` vs. `31-3/4"` rail and `N-LOW` box), `KW-05`, `KW-06`, `KW-08` (`KD-1`..`KD-4`), `KW-10`, and `KW-11`. All `12/12` rasterized pages verified visually clean.
- **Next action (`2026-12-17T09:26:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for root check and Tisa's review. Do not merge until Tisa gives her publish go.
- **09:26Z Hold Update (`put the ledge plan on hold until i get more info`):** Stamped the West range wall stone ledge (`KW-06`, plus cross-references on `KW-00`, `KW-02`, `KW-08`, `KW-09`, `KW-10`, `KW-11`) **`ON HOLD, pending owner`** and removed every printed ledge height (`0` occurrences of `43-3/4"`, `45"` ledge, `36"–45"`, `40-1/4"–45-3/4"`, or `9"` stone ledge across all 12 sheets), re-verified via `check_print_sheets.py` (`0` findings), embedded DOM audit (`0` findings), and print-size (`1650 px`) PNG inspection.


## 17 Dec 2026 (`10:32Z`) Kitchen-Only Redesign, Fridge OEM Check & Edwardian Casing Pass (`ag-unit4-desktop-516c1cb5`)

- Rebuilt as a spacious, code-free **9-sheet Kitchen-only Builder Plan** (`Sheet 1` to `Sheet 9`, `Unit4-Kitchen-Wainscot-and-Crown-Builder-Plan_EN.{html,pdf}` from `src/build_kitchen_wainscot_plan.py`) carrying all six direct owner directives from `2026-12-17 01:26–02:12 PT`.
- **Verification checks passed:**
  - `build_kitchen_wainscot_plan.py` embedded sheet audit: `9` sheets, min HTML `12px`, min SVG `11px`, `249` SVG labels, `external=none`, `banned=none` (including active regex bans on all cryptic codes and whole-unit tags), `DOM findings=0`: **PASS**.
  - `python3 tools/check_print_sheets.py`: `0` findings: **PASS**.
  - Visual print-size (`1650 px` wide) PNG inspection of all `9/9` PDF pages (`page_01.png`..`page_09.png`): zero text-to-line or text-to-box collisions, zero clipped title-block strings, generous whitespace, and clear visual hierarchy.
- **Next action (`2026-12-17T10:32:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for Tisa's review and publish go.


## 17 Dec 2026 (`11:00Z`) Builder Approximate-Device Fix & 6-Part English Guided Plan (`ag-unit4-desktop-516c1cb5`)

- **Builder Plan update (`02:44:35 PT`, *"the low outlet and switch places are approximate and aren't set"*):** Updated `Sheet 1`, `Sheet 3`, `Sheet 4`, `Sheet 5`, and `Sheet 9` so the North & West nook low wall outlets and the North entry dimmer switch box are drawn dashed and explicitly labeled **`approximate, not set`** (removing hyper-precise `70-9/16"` / fixed `48"` framing). Re-verified `SHEET AUDIT: PASS` (`0` DOM findings), `check_print_sheets.py` (`0` findings), and print-size (`1650 px`) PNGs.
- **English Guided Plan authored (`02:45:00 PT`, *"but it looks good, move onto the guided plan next"*):**
  - Built `Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN.{html,pdf}` (`6` Letter pages, `Part 0` + `Parts 1 to 5`, `17` custom step-by-step inline SVG diagrams, zero scripts, zero external assets, zero bare trade abbreviations `AFF`/`O.C.`/`CEC`, zero codes/SKUs/prices/crew names/dates).
  - **`390×844` Mobile Page-Usefulness Audit (`plan-producer/references/page-usefulness-audit.md`, verified in Playwright `390×844` + `1100×844` + `1400 px` PDF PNGs):**
    - Horizontal overflow (`scrollWidth > innerWidth`): `none` (`390 == 390`).
    - All top-nav & footer tap targets: `>= 44.0 × 44.0 px` (all 6 jump links fit on 1 row inside `390 px`).
    - `part-0` (*What We Are Building & Where to Start*): `1.26 / 1.50` screens (`1,061 px`), `1 / 6` controls, `250 / 250` words -> **PASS**.
    - `part-1` (*Part 1 · Open Ceiling Blocking, Ripping & Sealing MDF*): `1.72 / 2.50` screens (`1,456 px`), `1 / 10` controls, `319 / 320` words -> **PASS**.
    - `part-2` (*Part 2 · Hang the 4" Primed MDF Ceiling Crown*): `1.79 / 2.50` screens (`1,510 px`), `1 / 10` controls, `316 / 320` words -> **PASS**.
    - `part-3` (*Part 3 · Fit 9-1/2" Baseboard & Meet Reused Door Casings*): `1.79 / 2.50` screens (`1,512 px`), `1 / 10` controls, `318 / 320` words -> **PASS**.
    - `part-4` (*Part 4 · Build the North Wall 3-Bay Wainscot*): `1.74 / 2.50` screens (`1,469 px`), `1 / 10` controls, `320 / 320` words -> **PASS**.
    - `part-5` (*Part 5 · Build the West Nook & Step, Then Caulk & Paint*): `1.66 / 2.50` screens (`1,398 px`), `1 / 10` controls, `317 / 320` words -> **PASS**.
    - `tools/check_print_sheets.py` across both Builder (`9` sheets) and Guided (`6` sheets): `0` findings (**PASS**).
- **Next action (`2026-12-17T11:00:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for Tisa's review of the Guided Plan (and Interactive Plan next if desired).


## 17 Dec 2026 (`22:07Z`) Full-Wall Guided Renderings & Real-Life Moulding Photos in Both Plans (`ag-unit4-desktop-516c1cb5`)

- **Owner requests carried (`2026-12-17 03:39:13–03:41:15 PT`):**
  1. *"the guided plan doesn't have any full wall renderings"* -> Rebuilt every part of `Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN.{html,pdf}` so **100% of parts lead with a full-height (`0"` floor to `121-1/2"` ceiling), true equal-scale (`scaleX === scaleY`) full-wall or full-room rendering** covering all 6 Kitchen walls (`Part 0` full-height `121-1/2"` stack + Kitchen walk-in map; `Part 1` full Kitchen reflected ceiling & `2×4` crown blocking plan; `Part 2` full-height West Range Wall `66-1/4"` & South Sink/Window Wall `147"` crown renderings; `Part 3` full-height East Refrigerator Wall `126-1/4"` rendering; `Part 4` full-height North Wall `115-1/2"` 3-bay wainscot rendering; `Part 5` full-height Step Return `31-1/2"` & West Rear-Door Nook `59-3/4"` wainscot renderings), followed by 3 horizontal step-by-step cards (`1`-column on `390×844` mobile).
  2. *"look up some real life photos to both plans to show the type of moulding and what it should look like."* -> Sourced, visually verified (`read_file`), and packaged 4 whole, upright, uncropped real-life photographs (`object-fit: contain`, inline `data:image/jpeg;base64,...` in `src/data/moulding-photos-b64.json`, `0` external network requests) into **both** the Builder Plan (`Sheet 2` of `10`: *Real-Life Moulding Profiles & Finished Look*) and the Guided Plan (`Part 0 · Start Here` 4-card photo strip):
     - **Finished half-wall board-and-batten wainscot & flat `1×2` ledge cap** (showing flat base, vertical `1×3` battens, smooth painted bays with low outlets clear of battens, `1×4` top rail, and proud `1×2` flat cap).
     - **Factory-primed white MDF S4S square-edge board stock** (showing smooth primed face and raw MDF cut core to double-seal with shellac primer).
     - **`4"` factory-primed white MDF Colonial ceiling crown moulding & cross-section silhouette**.
     - **Installed white Colonial ceiling crown `45°` mitered self-return end & coped `90°` inside corner** (illustrating the `45°` returns `1/2"` off the `8-5/8"` metal hood cover and coped room corners).
- **Verification checks passed (`2026-12-17T22:07:00Z`):**
  - `build_kitchen_wainscot_plan.py`: `10` sheets, min HTML `11.47px`, min SVG `10.9px`, `250` SVG labels, `4/4` photos decoded (`object-fit: contain`), `external=none`, `banned=none`, `DOM findings=0` -> **SHEET AUDIT: PASS**.
  - `build_kitchen_wainscot_guided_plan.py`: `6` parts (`6` PDF pages), `4/4` photos decoded (`object-fit: contain`), `external=none`, `banned=none`, `findings=0` -> **GUIDED AUDIT: PASS**.
  - True `390×844` Playwright mobile audit (`device_scale_factor=2`): `scrollWidth = 390` (`0` overflow), all 6 top-nav jump pills on 1 row (`>= 44.0 × 44.0 px`), `part-0` `1.23 / 1.50` screens (`1,038 px`, `200 / 250` words), `part-1..5` `1.49–1.60 / 2.50` screens (`121–149 / 300` words) -> **PASS**.
  - `python3 tools/check_print_sheets.py plans/trim-sheets/kitchen/*.html`: `0` findings across all `16` sheets -> **PASS**.
  - Visual PNG inspection (`read_file`) of all `10` Builder PDF pages (`1650 px`), all `6` Guided PDF pages (`1400 px`), and `390×844` mobile screenshots: **PASS**.
  - `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` -> **PASS**.
- **Next action (`2026-12-17T22:07:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for Tisa's review of both updated plans (and Interactive Plan next if desired; do not merge without Tisa's explicit publish go).


## 17 Dec 2026 (`22:37Z`) Ornate Edwardian Trim Add-Ons: Interior Box Cove-Bead & Flush Under-Cap Base Cap (`ag-unit4-desktop-516c1cb5`)

- **Owner request carried (`2026-12-17 14:15:56 PT`):** *"That looks great. Add in an optional cove bead interior inside the boxes, and maybe a basecap underneath the flat cap flush for more ornate edwardian look"*.
- **Added across BOTH the 10-sheet Builder Plan (`Sheets 1, 2, 4, 5, 6, 8, 9, 10`) and 6-part Guided Plan (`Parts 0, 1, 4, 5`):**
  1. **Under-Cap Base-Cap Moulding (`11/16" × 1-3/8"` primed base cap, `+3 × 8-ft` sticks / `15 ft 3 in` net):** Nailed onto the upper face of the `1×4` top rail right underneath the `3/4"` front overhang of the `1×2` flat cap (sitting flush within `1/16"` of the front cap edge and wrapping the same `45°` self-returns `1/8"` shy of the reused Southwest door casing and at the Step range corner) — **zero change** to the `36"` counter-flush cap height or `22-1/4"` batten cuts.
  2. **Interior Cove-Bead Box Trim (`1/2" × 3/4"` primed cove-bead stop, `+8 × 8-ft` sticks / `48 ft 6 in` net, `24` `45°`-mitered pieces across `6` boxes):** Mitered tight inside all `6` wainscot boxes (`3` North, `1` Step, `2` West Nook), stepping back `1/4"` behind the `3/4"` stiles/rails (`23-ga` `1-1/4"` micro-pins) and clearing approximate low outlet cover plates.
  3. **Expanded 6-photo real-life reference gallery (`moulding-photos-b64.json`, `0` external URLs):** Added real-life close-up photo of `45°`-mitered white cove-bead inside board-and-batten panel boxes and studio profile photo + silhouette of primed white Edwardian base-cap / cove-bead moulding alongside the base board-and-batten, primed MDF S4S board, `4"` MDF crown profile, and installed crown `45°` return photos.
- **Verification checks passed (`2026-12-17T22:37:00Z`):**
  - `build_kitchen_wainscot_plan.py`: `10` sheets, `6/6` photos decoded (`object-fit: contain`), `external=none`, `banned=none`, `DOM findings=0` -> **SHEET AUDIT: PASS**.
  - `build_kitchen_wainscot_guided_plan.py`: `6` parts (`6` PDF pages), `6/6` photos decoded (`object-fit: contain`), `external=none`, `banned=none`, `findings=0` -> **GUIDED AUDIT: PASS**.
  - True `390×844` Playwright mobile audit: `scrollWidth = 390` (`0` overflow), `6/6` photos `object-fit: contain`, `part-0` `1.26 / 1.50` screens (`243 / 250` words), `part-1..5` `1.49–1.62 / 2.50` screens (`121–154 / 300` words) -> **PASS**.
  - `python3 tools/check_print_sheets.py plans/trim-sheets/kitchen/*.html`: `0` findings across all `16` sheets -> **PASS**.
  - Visual PNG inspection (`read_file`) of all updated Builder & Guided PDF sheets + `390×844` mobile screenshots: **PASS**.
  - `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` -> **PASS**.
- **Next action (`2026-12-17T22:37:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for Tisa's review. Do not merge without Tisa's explicit publish go.


## 17 Dec 2026 (`2026-12-18T00:30Z`) 3-Part Easy-Install SF Lowe’s `#3095` System & 1-Page Printable Pro-Desk Bulk Quote Takeoff (`ag-unit4-desktop-516c1cb5`)

- **Owner requests carried (`2026-12-17 15:48–15:54 PT`):**
  - *"it looks good, but is their a cheaper version that can be used"* · *"i mean maybe a different material, something easier to cut and install"*
  - *"i like the 3 part easy install system. but make sure these are available at lowe's"* · *"i'm putting in a bulk quote order"* · *"and takeoff sheet to bring to lowe's"*
- **Verified Active Lowe’s Item & Model Numbers (`SF Lowe’s #3095 · 491 Bayshore Blvd, San Francisco, CA 94124`) & Updated Across All 3 Deliverables (`29` Sticks Total: `6 × 12-ft` + `23 × 8-ft`):**
  1. **Part 1 — Ornate Edwardian Trim in Waterproof White Cellular PVC (`11 × 8-ft` sticks, snips by hand with `45°` miter snips, skips shellac):**
     - **Under-cap base cap (`3 × 8-ft` sticks):** *Royal Building Products `11/16" × 1-1/8" × 8-ft` Colonial White PVC Base Cap* — **Lowe’s Item `#209629`**, Model `02450` (tucks `1/16"` shy/flush under the `3/4"` overhang of the `1×2` flat cap; store pine alt: `Reliabilt 8167`).
     - **Interior box cove-bead (`8 × 8-ft` sticks / `24` `45°`-mitered pieces across `6` boxes):** *Royal Building Products `5/16" × 3/4" × 8-ft` Sculpted White PVC Cove-Bead* — **Lowe’s Item `#999424`**, Model `5073276` (PVC cove alt: **Item `#1125349`**).
     - **Handheld `45°` PVC Miter Snips (`1` tool):** *Kobalt Stainless Steel Miter Snips* — **Lowe’s Item `#5300902`**, Model `54361` (store alt: *Craftsman* **Item `#2496263`**).
  2. **Part 2 — Lightweight Waterproof `12-ft` White Cellular PVC Ceiling Crown (`6 × 12-ft` sticks across all `6` Kitchen walls, 1-person overhead hang, steam-proof near hood):**
     - *Royal Building Products `9/16" × 3-5/8" × 12-ft` White Cellular PVC Crown Moulding* — **Lowe’s Item `#443055`**, Model `02435` (`~2-5/8"` wall drop, `118-7/8"`–`121-1/2"` AFF, `1` clean `45°` scarf over ceiling blocking on `147"` South wall; wider/longer alts: **Item `#165767`** `4-5/8" × 12-ft` MDF or **Item `#229867`** `4 × 16-ft` pine).
  3. **Part 3 — Off-the-Shelf Square-Edge Flat Structural Boards (`12 × 8-ft` sticks, zero table-saw ripping required):**
     - **Stock `9-1/4"` floor baseboard (`3 × 8-ft` sticks):** *Reliabilt `1×10 × 8-ft` (`3/4" × 9-1/4"` actual) Primed S4S Finger-Joint Pine Board* — **Lowe’s Item `#6841438`**, Model `FJPMD1X10 8` (skips table-saw ripping and resists Kitchen mop water / fridge drips; alts `#2280064` or `1×12` `#333370`). Vertical `1×3` battens adjust `1/4"` to **`22-1/2"` target** (`9-1/4" + 22-1/2" + 3-1/2" + 3/4" = 36"` flush with installed counter).
     - **`1×3 × 8-ft` vertical battens (`3` sticks):** *Reliabilt Primed S4S MDF* — **Lowe’s Item `#5949`**, Model `MDFP1X3OU08` (pine alt **Item `#1320683`**).
     - **`1×4 × 8-ft` top rail + Nook corner batten (`3` sticks):** *Reliabilt Primed S4S MDF* — **Lowe’s Item `#6093`**, Model `MDFP1X4OU08` (pine alt **Item `#333346`**; corner batten installs full `3-1/2"` width or rips `1/4"` to `3-1/4"`).
     - **`1×2 × 8-ft` flat counter-height cap (`3` sticks):** *Reliabilt Primed S4S MDF* — **Lowe’s Item `#5733`**, Model `L5262128` (alts **Item `#240599`** MDF or **Item `#811231`** pine).
     - **Elastomeric trim caulk (`2` `10-oz` white tubes):** *DAP Dynaflex 230* — **Lowe’s Item `#553856`**, Model `18300`.
  4. **Standalone 1-Page Printable Lowe’s Takeoff Sheet (`Unit4-Kitchen-Wainscot-and-Crown-Lowes-Takeoff_EN.{html,pdf}` from `src/build_kitchen_lowes_takeoff.py`):** 1-page Letter-portrait Pro-Desk sheet with embedded base64 photos, primary Lowe’s Item `#` & Model `#`, store alternates, stick counts, and `Shelf ___ / Order ___` write-in blanks (`0` `$` prices in repo HTML/PDF).
- **Verification checks passed (`2026-12-18T00:30:00Z`):**
  - `build_kitchen_wainscot_plan.py`: `10` sheets, min HTML `11.87px`, min SVG `10.9px`, `272` SVG labels, `6/6` photos `object-fit: contain`, `external=none`, `banned=none`, `DOM findings=0` -> **SHEET AUDIT: PASS**.
  - `build_kitchen_wainscot_guided_plan.py`: `6` parts (`6` PDF pages), `6/6` photos `object-fit: contain`, `external=none`, `banned=none`, `findings=0` -> **GUIDED AUDIT: PASS**.
  - `build_kitchen_lowes_takeoff.py`: `1` page (`scrollHeight=1054/1054px`), `6/6` photos `object-fit: contain`, `0` `$` prices, `findings=0` -> **LOWES TAKEOFF AUDIT: PASS**.
  - True `390×844` Playwright mobile audit: `scrollWidth = 390` (`0` overflow), `part-0` `1.24 / 1.50` screens (`248 / 250` words), `part-1..5` `1.53–1.64 / 2.50` screens (`126–163 / 300` words) -> **PASS**.
  - `python3 tools/check_print_sheets.py plans/trim-sheets/kitchen/*.html`: `0` findings across all `17` printed pages -> **PASS**.
  - Visual PNG inspection (`read_file`) of all `10` Builder pages, all `6` Guided pages, `1` Lowe’s Takeoff page, and `390×844` mobile screenshots: **PASS**.
  - `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` -> **PASS**.
- **Next action (`2026-12-18T00:30:00Z`):** Staged on `feat/kitchen-wainscot-and-crown-20261216` (draft PR `#68`) for Tisa's Lowe's bulk quote order and publish review. Do not merge without Tisa's explicit publish go.
