# Kitchen electrical plan: save point

## Interactive Plan rework: Dining Subpanel widget on Parts 1–7, Part 1 tick list, mobile-first cuts & print-follows-screen (2026-12-09, staged on `root/interactive-panel-widget`, DO NOT MERGE)

Staged for owner review; the "Interactive Plan paused" update line (`#keUpdateLine`) stays until Tisa gives the publish go. Guided and Builder HTML/PDFs, `goes.js`, `src/template.html` navigation, `plans/vendor/u4-plan-nav.js`, and the whole-unit plan are untouched.

### What changed
- **Dining Subpanel widget (`interactive.js`, `interactive.css`):** seen from the dining room in true proportion (all 20 spaces, conduits A–D, top 8 + `2B 6 7` bundle, staggered bottom exits `1, 2A, 3, 4, 5`). Open by default on Parts 1, 6, 7 (all 8 chips); compact single-bar header with inline breaker chips on Parts 2–5 that opens the panel diagram automatically when any chip or wall box/run is tapped. Reverse tap verified on wall boxes/runs; breaker 2 shows both legs (`2A`/`2B`) with the current wall first.
- **Part 1 tick list:** replaced old space list, filter chips, and clamp question with the widget, hold card, circuit 2 split card, attic conduit-box row (`atticArt`), stage-2 summary, and a 6-item persistent tick list (`localStorage` `ke-r14-checks` across all parts, with Clear button).
- **Gate 13 editorial duplicates fixed:** Part 2 `Runs for circuits 1 and 3` shares one range line (`24″–34″ above the finished floor`) inside a compact expandable card; Part 8 manual links use distinct concise EN/ES labels (`manualLabel()`).
- **Part 6 before-close ticks:** all 21 ticks (15 wall-by-wall + 6 `Every wall` / `Todos los muros`) stay visible (unfolded) with tightened wording to stay under the readability word gate (`308/320` EN, `334/355` ES).
- **Mobile-first 390×844 cuts (no body-text shrinking):** removed redundant double bottom padding below `#keUpdateLine`, compacted Part 0 corner drawing and combined floor/counter card, single-line slider row headers with `up`/`arriba` height markers, side-by-side collapsed `Equipment & Supplies` + `Field checklist` drawers, fixed right-edge datum arrows (`← N / S →`, `← E / W →`, `← S / N →`), and fixed ES Part 1 attic labels (`Subtablero`, `solera superior`).
- **Print follows the screen:** `Print PDF` opens `./packets/g-N-{en,es}.pdf` for the active part (RU falls back to EN) with a `Guided Plan · PDF` whole-plan link; `Cmd+P` prints the active part cleanly without controls both standalone (`interactive.css` `@media print` + `data-print-human`) and embedded in the wiki (`src/template.html` print rule + rebuilt `index.html`).

### 390×844 metrics vs. targets (EN, initial load)
`Form ctls` counts the part's form/tick controls (buttons, sliders, inputs, checkboxes); `All ctls` counts every interactive element in `.ke-part` including SVG clickable runs/boxes/handles, widget chips/toggle, open-choice links, and bottom drawers/links/Prev-Next.

| Part | Target (scr / form ctls) | Screens before (main) | Screens after | Form ctls after | All ctls before -> after | Words before -> after | SVG min px |
|---|---|---|---|---|---|---|---|
| 0 | <= 1.5 / <= 6 | 2.33 | **1.43** (ES 1.45) | **5** | 13 -> 10 | 144 -> 87 | 11.8 |
| 1 | — | 2.87 | 2.70 (ES 2.75) | 6 | 52 -> 22 | 216 -> 288 | 11.8 |
| 2 | <= 2.0 / <= 10 | 3.30 | **2.00** (ES 2.12) | **6** | 38 -> 28 | 241 -> 201 | 11.2 |
| 3 | <= 2.5 / <= 12 | 2.73 | **2.46** (ES 2.56) | **12** (+4 ticks) | 35 -> 39 | 199 -> 223 | 11.5 |
| 4 | <= 2.5 / <= 10 | 3.42 | **2.45** (ES 2.54) | **10** | 39 -> 34 | 237 -> 222 | 11.2 |
| 5 | — | 1.18 | 1.76 (ES 1.93) | 8 | 5 -> 22 | 56 -> 157 | 11.4 |
| 6 | — | 2.37 | 2.92 (ES 2.95) | 21 | 16 -> 34 | 140 -> 281 | 11.8 |
| 7 | — | 1.91 | 2.09 (ES 2.14) | 5 | 13 -> 32 | 87 -> 163 | 11.4 |
| 8 | — | 2.76 | 2.16 (ES 2.31) | 0 | 20 -> 16 | 247 -> 252 | — |

All 9 parts (EN & ES): `0` horizontal overflow (`scrollWidth === 390`), `0` small tap targets (`>= 44px`), `0` JS errors, `svgMin >= 11.2px`.

### Guided IDs embedded (`#ke-guided`)
21 sheet IDs embedded in `plans/kitchen-electrical/index.html` (EN & ES): `g-go0-design`, `g-go0-start`, `g-go1-panel`, `g-go1-stage2`, `g-go2-boxes`, `g-go2-pull`, `g-go3-plan`, `g-go3-corner`, `g-go3-sink`, `g-go3-pull`, `g-go4-plan`, `g-go4-boxes`, `g-go4-pull`, `g-go5-run`, `g-go5-boxes`, `g-go5-pull`, `g-go5-pendant`, `g-go6-check`, `g-go7-devices`, `g-go8-models`, `g-go8-takeoff` (plus `spaces`, `panel`, `manuals`; 19 sheet IDs read by `interactive.js`).

### Untranslated strings left (English fallback on ES until publish pass)
`exitWords.bundle`, `exitWords.top8`, `p1Ticks[1..5]`, `clearTicks`, `westOfFridge`, `northOfSink`, `outFromSouth`, `decideOnSite`.

### Baselines refreshed (Gate 12)
Only the 8 `tests/usability-baselines/kitchen-electrical-{desktop,mobile}-{en,es}-{light,dark}.png` files, visually inspected after the redesign; all 16 `kitchen-*` and `bathroom-tile-*` baselines untouched.

### Author self-check (`plan-producer/references/review-checklist.md`)
PASS — crew-screen test met on all 9 parts; Builder/Guided/Interactive remain distinct; 390×844 counts recorded above with Parts 0, 2, 3, 4 within EN screen/form-control targets (ES Parts 2–4 run 0.04–0.12 screens over due to longer Spanish copy; all 44px targets and readability limits pass); Print PDF + Cmd+P + RU fallback verified; controls operate without hint text.

Skills loaded (`read_file`): `unit4-interactive-plan-builder` (2026-12-09-r17), `plan-producer` (2026-12-09-r26 + `references/review-checklist.md`), `unit4-ux-ui-and-usability` (2026-12-09-r7), `builder-drawings` (2026-12-08-r9), `unit4-electrical-specialist` (2026-12-08-r11).

## R14.2: Builder code sections, wall-box fill, circuit 8 takeoff & Eaton panel model; Guided rebuilt as field-decision crew guide (2026-12-09, English and Spanish)

Basis: Tisa's 2026-12-09 Builder-vs-Guided direction ("Guided plans are used in the field and shouldn't be overloaded with information, but also account for open decisions to make and how to make them"), PR #43 Spanish circuit-3 fix preserved, and 2025 CEC / 2025 CBC (R-2) code check.

- **Builder Plan (`24` pages EN, `24` pages ES; `builder-en.pdf` `c0236af66767`, `builder-es.pdf` `815fee5b4898`):**
  - Every `Code:` cell carries its 2025 CEC or CBC citation in a Builder-only field (`code`, `codeNote` on `goes.js` `FIELD` rows) so the Interactive Plan keeps plain-word limits.
  - Framing and fireblocking in R-2 cite the CBC (dropping `IRC R602.6.1` and `CRC` house citations). The steel top-plate strap over the `1-1/4″` conduit holes (`50%` of plate width) stays as good practice, not a code requirement.
  - `CEC 334.80` bundling notes state the rule applies to more than two cables in one sealed hole and caps the derated result at the `60 °C` column (`20 A` for `12/2`, `15 A` for `14/2`).
  - Unverified code sections are marked `"section to confirm"` (`"sección por confirmar"` in ES): `CEC 312.5(C)`, `CEC 314.16(B)` box-fill sub-rules, `CEC 314.28` pull-box length rule, `CEC 314.17(B)(3)` `8″` 1-gang staple exception, `CBC` fireblocking section, and `CBC` top-plate strap section.
  - Added the **Wall-box fill** table for new-work boxes on Part 7 (`go7-devices`), added **circuit 8** (`66 ft` white `14/2`, `142 ft` plan / `164 ft` with `15%` waste, `18` box snap-in connectors) to the Part 8 takeoff and parts count (`go8-takeoff`), named the subpanel **`Eaton BRP20L125G`** and knockout drawing **`Eaton catalog CA08100002E, p. 33`** in the models table (`go8-decisions`), and aligned circuit 2 split labels to **`"2A sink wall"` / `"2B range wall"`** (`"2A muro de la tarja"` / `"2B muro de la estufa"`).
- **Guided Plan (`21` pages EN down from `32`, `21` pages ES down from `32`; `diy-en.pdf` `d478fe570227`, `diy-es.pdf` `68d0a48b466f`):**
  - Zero code citations, rationale, history, manual tables, circuit-by-circuit takeoff, or trade derating notes.
  - **Part 0 (`g-go0-floor`):** adds a two-column index of all `24` on-site field decisions (`"Your call"`) and the part where each comes up.
  - **Parts 1–5:** every step with a field decision carries an inline **`Your call`** (`A decidir en obra`) box with the allowed range, plain-word limit, starting mark, and who settles it — including outlets `6–12″` above the actual counter, `East 1 + South 1 <= 48″`, fridge-wall runs `24–34″`, fridge outlet start `78″` printed in text and on the tape, sink-wall drilled row `28–32″`, under-sink box `14–20″`, `"if South 1 moves, recheck East 1"`, range-wall `2B` cut-over `40–48″`, range outlet `12–20″` clear of drawer slides, and future range box clear of the gas outlet.
  - **Every working step:** carries **`With what`** (`Con qué`) listing materials, hardware, and hole sizes to bring, with zero drilling or splicing technique; Part 7 counter-GFCI step states `"Counter GFCI outlets: LINE terminals only."`
  - **Owner choices at the marking step:** north-wall (entry) outlet ask at Part 2 (`g-go2-boxes`) and step-wall outlet ask at Part 4 (`g-go4-plan`), each stating what a yes adds (`one box and a short cable on circuit 1 or 2`).
  - **Part 8 (`g-go8-models`):** condensed from 4 sheets (`G29–32`) to **1 single end page** containing the open owner choices in plain words and the shopping list.
  - **Guided sheet IDs (`21` kept/updated, `11` merged/removed; all `9` Interactive `link` anchors preserved):**
    - Kept/updated (`21`): `g-go0-start`, `g-go0-floor`, `g-go1-panel`, `g-go1-split`, `g-go1-stage2`, `g-go2-boxes`, `g-go2-holes`, `g-go3-plan`, `g-go3-boxes`, `g-go3-pull`, `g-go4-plan`, `g-go4-boxes`, `g-go4-runs`, `g-go5-run`, `g-go5-boxes`, `g-go5-pull`, `g-go6-check`, `g-go7-devices`, `g-go7-outlets`, `g-go7-lights`, `g-go8-models`.
    - Merged into preceding sheet (`8`): `g-go1-check` -> `g-go1-stage2`, `g-go2-check` -> `g-go2-holes`, `g-go4-attic` -> `g-go4-boxes`, `g-go4-check` -> `g-go4-runs`, `g-go5-ceiling` -> `g-go5-boxes`, `g-go5-check` -> `g-go5-pull`, `g-go6-photos` -> `g-go6-check`, `g-go7-test` -> `g-go7-lights`.
    - Removed to Builder-only (`3`): `g-go8-decided`, `g-go8-limits`, `g-go8-takeoff`.
- **Mobile `390×844` & Author Self-Check (`plan-producer` `2026-12-09-r26`):**
  - `diy-en.html`: `21` sheets, `44.8` total screens (`2.11` avg / `3.00` max screens per sheet), `356` avg / `519` max words per sheet (`7,475` total), `24` nav controls (hidden in `@media print`), `0 px` horizontal overflow.
  - `diy-es.html`: `21` sheets, `47.5` total screens (`2.23` avg / `3.12` max screens per sheet), `399` avg / `583` max words per sheet (`8,371` total), `24` nav controls (hidden in `@media print`), `0 px` horizontal overflow.
  - All `38` per-part packets (`k-0..8`, `g-0..8`, `index` EN/ES) rebuilt and matched word-for-word; `check_print_sheets.py` `0` findings across all editions and packets; every page of `diy-en.pdf`, `builder-en.pdf`, `diy-es.pdf`, and changed `builder-es.pdf` rendered at `1400 px` and visually verified.
  - Not touched per R14.2 scope: `interactive.js`, `interactive.css` (and `#ke-guided` interactive slot), `src/template.html`, `plans/vendor/u4-plan-nav.js`, `e-*` packets, `documents/electrical/packets/packets.json`, `whole-unit-electrical-master-data.json`.

## R14.1 final: panel top from the knockout map, four conduits each to its own box, metal attic boxes (2026-12-09, English and Spanish)

Basis: Eaton catalog CA08100002E page 33 (V1-T1-75), the X2 box knockout drawing, undimensioned; spots scaled to about
1/8 in, "tape-check on the panel". Box 14.30 W x 21.10 H x 3.80 D; cover BRPX2A20L1F. Tisa's rules, 2026-12-09: each
conduit to its own box; group the existing circuits; spare conduits as roomy as possible; Romex at the outer edges.
- Panel top, south to north (from the dining room): 9 and 10 (HVAC contractor) at the two 1/2-3/4 knockouts about 1 in
  from the south end; conduit C, 1-1/4 in EMT, empty, at the 5-ring knockout about 2.6 in; conduit B, 1-1/4 in EMT,
  empty, the center knockout (the roomiest, for the future range or larger cables); 8 at the 1/2-3/4 knockout about
  2.5 in from the north end; conduit D, 1 in EMT, empty, about 1.2 in, back row; the bundle 2B/6/7 about 1.0 in, front
  row, one connector listed for three cables, beside the north stud. Unused single 1/2 in knockouts stay closed.
- South side: conduit A, 1 in EMT, through the side knockout about 2.6 in below the top at mid-depth with 1-1/4 to 1 in
  reducing washers, a centered 1-3/8 in hole in the south stud (39% of a 2x4), then a 90 up; later 11 to 14 as THHN
  (4 hots: 2 black, 2 red; 4 whites; 1 green; about 10 ft each). The only bent run keeps the three top conduits empty.
- Top plate: the bundle and 8 in two north holes, 9 and 10 in one south hole, one hole per conduit (about 1-3/4 in for
  1-1/4 in EMT, 1-3/8 in for 1 in); a steel strap over the 1-1/4 in holes (IRC R602.6.1), Builder only.
- Attic: each conduit to its own metal box in a row on a backer board across the joists above the panel; the two
  6x6x4 boxes are 4.55 in apart on their conduits, so C is drawn higher than B (my layout call). Light box at the north
  end. A 4-11/16 x 2-1/8 with a 1-1/2 in ring (41 1/8 of 71 1/2); B and C 6x6x4 screw cover (144; pull-box rule for #4
  and up noted); D 4-11/16 x 2-1/8 (42); light box 4-11/16 (29 of 42); JB-COMMON 4-11/16 (32 5/8); JB-BATH 4-11/16
  (27 5/8); JB-LAUNDRY 4 in owner stock (13 1/2 of 30). NEC 2020 ground allowance. Fills print as fractions.
- Takeoff now: 1 in EMT 2 x 10 ft, 1-1/4 in 2 x 10 ft, a 1 in elbow and 2 couplings, insulated-throat connectors and
  one-hole straps 4 of each size, reducing washers, 4 pull strings, 2 x 6x6x4, 5 x 4-11/16 with covers, one ring, the
  4 in box on hand, 8 ground screws, a backer board, a steel strap (Builder only). No bushings.
- Builder Part 1 is now four sheets (go1-check added for field decisions, supplies and the check): Builder 24 pages.

Where: goes.js (panel front, connector table, box table, the attic row drawing, sheets go1-stage2 and go1-check,
schedule, Part 0/6/8 rows, takeoff), guided.js (Part 1 front, top plate and attic row drawings and steps; Part 5 light
box in the row; Part 6), go-lights.js, guided-words-es.js, builder-es.html (by hand; drawings moved over by text map,
footers renumbered), interactive.js and the slot in index.html, details.js, teaching.js, plan data, packets.json,
room-page Builder page counts.

## R14.1 first pass: panel top on both edges, four conduits, metal attic boxes (2026-12-09; panel top, conduits and boxes superseded above)

Owner rulings, 2026-12-09, through the coordinator (on top of the section below, which they supersede for the panel top):
- Panel top, seen from the dining room: north edge (right), tight to the stud, 8 then the bundle 2B/6/7 outermost;
  south edge only a stub for "9, 10 (HVAC contractor)"; three empty 1 in EMT from the center; a fourth EMT leaves the
  south side of the box and bends up ("one of them can exit from the side and have a bend"). Feeder enters on the north
  side, on hold. Top plate: two holes at the north end (the bundle; 8); drawn with the side EMT rising past the south stud.
- "I want 4 conduit pipes going up to the ceiling": four 1 in EMT, connectors 4, bushings 8, pull strings 4.
- 11 to 14: no Romex from the panel now. Rooms end now in JB-COMMON (11, 12), JB-BATH (13), JB-LAUNDRY (14), capped.
  Later Romex runs from each to JB-CONDUIT-A (11, 12) or JB-CONDUIT-B (13, 14), a metal 4 in square box on top of its
  own EMT directly above the panel, spliced there to THHN down the EMT to the breaker. Of the other two EMT, one is the
  future range, one a spare. Schedule rows 11 to 14: "Later: THHN in EMT". Non-kitchen lights on 8 join at the attic
  light box, later. Crew pages say "later"; no inspection or permit wording.
- "all the junction boxes are metal": every attic junction box (JB-CONDUIT-A/B, JB-KIT-LIGHT, JB-COMMON, JB-BATH,
  JB-LAUNDRY) is a metal 4 in square box; the light box gets a 1-1/2 in extension ring; bonding (ground pigtail to the
  green screw) is Builder reference only. Wall outlet and switch boxes stay plastic new-work boxes. Takeoff adds
  "2 x 4 in square metal junction boxes, on the conduit tops (owner has 4 in boxes on hand)".
- Builder subpanel sheet, reference note: "Each knockout: one listed connector, with no more cables than it is listed
  for, and never more than 3." (root code check: NEC 312.5(C), no San Francisco amendment).
- Revision marker: headers "Issued for work · 9 Dec 2026" ("Para obra · 9 dic 2026"), footers "Rev R14.1"; file names
  and wiki titles stay R14. No change line added: the cover and index carry no revision line.

Where: goes.js, guided.js, guided-words-es.js, go-lights.js, builder.js, details.js, teaching.js, interactive.js
(panel top), plan data (box mounts, policy, connector notes), the Interactive slot in index.html (by hand),
builder-es.html (by hand, panel drawing moved over by text map), content/packets.json and the electrical
documents.json Part 1 notes. Page counts unchanged.

Follow-ups: the plan data 11 to 14 slot entries still describe the old Romex runs to JB-COMMON (not printed); the
unit-wide sheets, e-* packets, documents/electrical/packets/packets.json, whole-unit-electrical-master-data.json and
the dining-subpanel plan still carry the old numbers and the old panel top.

## Breakers 2 and 3 swapped, panel top layout, range outlet in the right base (2026-12-09, English and Spanish, released as R14; panel top superseded above)

Owner rulings, 2026-12-09, through the coordinator:
- Breakers: 1 Counter #1 (east counter); 2 Counter #2 (south and west counters), split at the panel into cable 2A (sink
  wall) and 2B (range wall), BRN120AFCS; 3 the fridge, BRN120A1CS, dropping from its 24 in run to the 12 in box. Spanish
  "Cubierta #1 (cubierta este)", "Cubierta #2 (cubiertas sur y oeste)". Lit per part: 1 all; 2 breakers 1 and 3;
  3 2A, 4, 5; 4 2B, 6, 7; 5 8.
- Panel top: "any romex run that goes up to the attic should be on the outer edges of the subpanel since the studs flank
  the box. the conduits should be centered". Every up-going cable heads north (range bundle, lights, Stage 2), so all of
  them leave at the north (right, seen from the dining room) edge beside the stud; the two spare 1 in EMT leave from the
  center; the south edge carries nothing up. Order center to edge: EMT, EMT, 11, 12, 13, 14, 8, bundle 2B/6/7.
- Range outlet: "The range outlet should be at the right base". RG-CAB is the range outlet on circuit 6, back wall of the
  right base, allowed 50 to 64 in north of the step and 12 to 20 in up, clear of the drawer slides; suggested start
  52 in, 12 in up, set on site. Viking VGCC5304BSS manual: 4 ft cord (pages 8, 12), leaves in the 4 3/8 in band along the
  floor of the opening (page 13), passes into the right base low on its side; worst case (cord leaving at the south end)
  about 29 + 1 + 13 = 43 in of 48 in. Protection stays the owner's: (a) GFCI outlet with a standard AFCI breaker (manual
  page 4) or (b) AFCI/GFCI breaker with a plain outlet. The outlet behind the range (RG-1, 3 in up in the Viking pocket),
  its 15 in level run and its box-table row are removed everywhere. The empty future-range conduit and its covered box
  are unchanged. Takeoff: one wall box and one outlet fewer, #6 about 34 ft, white 14/2 about 76 ft (88 ft with waste).

Where: plan data, goes.js (Builder and FIELD/CTL/ES rows), guided.js and guided-words-es.js, builder.js, details.js,
artwork.js, wiring.js, teaching.js, interactive.js and the Interactive slots in index.html (Guided words patched by hand,
render-interactive.cjs cannot read the new Guided structure), builder-es.html by hand. Page counts unchanged: Builder
23, Guided 32; packets match word for word.

Not touched (old 2 and 3 numbers remain there): the unit-wide electrical sheets (plans/whole-unit-electrical), the e-* packets,
documents/electrical/packets/packets.json, whole-unit-electrical-master-data.json, the dining-subpanel plan.

## Guided Plan R14 as crew task cards (2026-12-08, English and Spanish)

`diy-en.html` and `diy-en.pdf` now come from `guided.js` with its own `guided.css`, called by `render-editions.cjs`
(the old `guided*` functions in `goes.js` and `go-lights.js` are no longer rendered). The form is the owner-accepted
Part 2 sample ("This is the right form"): each part has a title, one "You're facing ..." cue and the Dining Subpanel
with that part's breakers lit; then numbered actions in work order, each with only its own numbers and one big
drawing of just that bit of wall, at one equal x and y scale (the two cable diagrams say "not to scale").

| Part | Sheets (Interactive anchor first) | Actions |
|---|---|---|
| 0 Start | g-go0-start, g-go0-floor | corners; t; check |
| 1 Dining Subpanel | g-go1-panel, g-go1-split, g-go1-stage2, g-go1-check | knockouts; circuit 2 split (shown once); top plate holes; 11 to 14; conduits; check |
| 2 Fridge wall | g-go2-boxes, g-go2-holes, g-go2-check | mark; drill; pull; check |
| 3 Sink wall | g-go3-plan, g-go3-boxes, g-go3-pull | SE corner (2A, 4, 5 only; pipe to scale at 20 in); mark; row; pull; check |
| 4 Range wall | g-go4-plan, g-go4-boxes, g-go4-attic, g-go4-runs, g-go4-check | counter boxes; range outlet in the right base and the boxes behind the range; attic bundle; level runs; pull; check |
| 5 Lights | g-go5-run, g-go5-boxes, g-go5-ceiling, g-go5-pull, g-go5-check | attic box; entry box; ceiling boxes; attic runs (paths as drawn); pull; check |
| 6 Before close | g-go6-check, g-go6-photos | walk; photos; ask the owner about the entry and step walls |
| 7 Devices | g-go7-devices, g-go7-outlets, g-go7-lights, g-go7-test | counter outlets; fridge and under-sink; range wall; dimmers and pendant; breakers and tests |
| 8 End pages | g-go8-models, g-go8-decided, g-go8-limits, g-go8-takeoff | owner choices (full list); decided and models; the electrician's limits (hole sizes, plates, staples, cables per hole); cable and parts |

32 sheets = 32 Letter pages (`diy-en.pdf`), one or two actions per page, none split. Builder Plan unchanged (23 pages).
Owner choices print only as "Ask the owner before ..." at their step and in full on Part 8. Hole sizes, nail plates,
staples and cables per hole print only on the Part 8 electrician page. Cable jacket badges on every pull step (1 to 8).

How to change: edit `guided.js` (facts come from goes.js FIELD `ctl` numbers, go-lights.js and the plan data; numbers
without a field are set at the top of guided.js with their source), run `node plans/kitchen-electrical/render-editions.cjs`,
`python3 tools/build_kitchen_electrical_pdfs.py`, then `python3 tools/build_plan_packets.py plans/kitchen-electrical/packets/packets.json`.

Spanish (2026-12-08, its own update): `diy-es.html` is rendered by `guided(data,'es')` from the same sheets, ids, order
and drawings, with every printed phrase looked up in `guided-words-es.js` (Mexican Spanish crew wording; 589 phrases,
numbers written {n} and cable badges {pill}); a missing phrase stops the render. A few Spanish labels are nudged a few
units with `ESX()`; the Part 8 tables close up slightly on paper (`ES_PRINT_CSS`, Spanish file only). 32 pages.
`builder-es.html` stays the hand-made Spanish Builder Plan, now with the fridge outlet at 12 in (Part 0 table, Part 2
drawing, table and cable route, Part 8 decided); its notices are gone; 23 pages. `packets.json` carries both languages
(`packets-es.json` is merged and removed); every packet matches the full sets word for word.

Known, not done here: the Interactive Plan's embedded Guided words (`#ke-guided`, render-interactive.cjs) still copy the
earlier Guided Plan; its fridge height slider cannot show 12 in; interactive.js still prints "Panel strip on this wall".
Builder Plan English, circuit 2 route row: "... north in its own holes, up into the fridge box" still says up; the box is
now below the 24 in run (goes.js builderFridge cable table, line 460); the Spanish Builder says it drops.

## Interactive Plan R14, parts 0 to 8 (2026-12-08, English and Spanish, staged, local commit, not pushed)

`index.html` is now the Interactive Plan (the R9 legacy shell and its red out-of-date notice are gone). It uses the
Guided numbering: part 0 start, 1 Dining Subpanel, 2 fridge wall, 3 south wall (sink), 4 west range wall,
5 kitchen lights (a "coming next" tab with a Guided Plan link; it reads go-lights.js FIELD rows when that file lands),
6 before the walls close, 7 devices after close-in, 8 decisions and models. `?step=start|panel|fridge|south|range|lights|close|devices|decisions`
(0 to 8 also work; old ids east, boxes, datum, walk alias to the new parts).

| File | What it holds |
|---|---|
| `index.html` | page shell, static five-slot fallback, `#ke-issued` snapshot (render-editions.cjs), `#ke-guided` Guided words (render-interactive.cjs) |
| `interactive.js` | the parts: live drawings (equal x and y scale), controls, drag handles, box sheet, owner option cards, Equipment & Supplies, checklist, manuals, the EN/ES UI words |
| `checks.js` | pure limit checks (Node-testable): range, counter height (20 in code limit), coverage (24 in, 48 in between outlets), corner sum, runs and row clearances, top plate hole count, stud hole |
| `interactive.css` | the page's own styles on top of the shared shell |
| `kelec-human-guide.js` | glue: plan nav, hold bar (`B.guarded`), AI helper, `U4PlanControl` |
| `goes.js` (appended block only) | `ctl` numbers and Spanish words on every FIELD row, Spanish on every OWNER row |
| `render-interactive.cjs` | copies the Guided words (both languages), the Builder panel schedule and the manuals list into `#ke-guided` |

How to change a range: edit the FIELD row's words in `goes.js` and the matching `ctl` numbers in the appended block,
then run `node plans/kitchen-electrical/render-editions.cjs && node plans/kitchen-electrical/render-interactive.cjs`.
`tests/test_kitchen_electrical_interactive.py` fails if a `ctl` number is not printed in its row's words or differs from the snapshot.
After any Guided text change, run `render-interactive.cjs` so the Interactive Plan says the same words.

Open gaps (not built here):
- Run pictures (`runPicture`/`splitPicture`) are not shown as part entries; each wall drawing carries the runs instead.
- South 1's zone does not trim to a typed pipe position (spec cut order item 4); the pipe is a fixed "identify it" mark.
- No wall photo on part 3 (no real south wall photo is wired into this page).
- Kitchen lights (part 5) wait for go-lights.js.

Checks on this commit: listed in the commit message and the session report.

## Current state: R14 by crew go, go 0 to go 4 and go 6 to go 8 (2026-12-08, English only, staged, local commits, not pushed)

Go 6 to go 8 added on top of go 4 (go 5, kitchen lights, is built by another session in its own worktree; this branch prints only "kitchen lights: see go 5" in go 6 to go 8).

| Edition | PDF | Pages | Per go |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 19 | go 0: 1-2 · go 1: 3-5 · go 2: 6-7 · go 3: 8-11 · go 4: 12-15 · go 6: 16 · go 7: 17 · go 8: 18-19 |
| Guided Plan, English | `diy-en.pdf` | 17 | go 0: 1-2 · go 1: 3-4 · go 2: 5-6 · go 3: 7-10 · go 4: 11-13 · go 6: 14 · go 7: 15 · go 8: 16-17 |

- Go 6, before the walls close: one check table by wall (panel, fridge wall, south wall, range wall, attic), checks for every wall, the photo record, what stops the cover. One page in each plan (a second page would be near-empty).
- Go 7, devices after close-in: one table for every device (device, circuit, what goes in, connection: LINE only, pigtail, or grounds joined, anything unusual), then the breakers and the tests. One page in each plan.
- Go 8: decided list, open owner choices in short, models and manuals, cable takeoff per circuit (plan lengths, totals with 15% waste), parts count for circuits 1 to 7. Builder 2 pages, Guided 2 (models and manuals; cable and parts takeoff).
- Attic hole wording (coordinator, matching electrical/SPEC.md): 1 in holes for the bundle (3/4 in for one cable), never wider than a third of the joist depth.

Checks on this commit: check_print_sheets PASS (0) on both English files; figure check 0 issues on both; `fast_preflight.py` ok; the four test files OK (37 tests, 8 skipped by environment). Every go 6 to go 8 page rendered and looked at.

## Earlier state: R14 by crew go, go 0 to go 4 (commit 9dc57c8, superseded by the section above)

Go 4, the west range wall, added on top of go 0 to go 3, with the oversight fixes to go 0 to go 3. Order now (coordinator, 2026-12-08): go 0 start, go 1 Dining Subpanel, go 2 fridge wall, go 3 south wall (sink), go 4 west range wall, go 5 kitchen lights (separate pages, another session), go 6 before the walls close, go 7 devices after close-in, go 8 decisions, models and manuals, cable takeoff.

| Edition | PDF | Pages | Per go |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 15 | go 0: 1-2 · go 1: 3-5 · go 2: 6-7 · go 3: 8-11 · go 4: 12-15 |
| Guided Plan, English | `diy-en.pdf` | 13 | go 0: 1-2 · go 1: 3-4 · go 2: 5-6 · go 3: 7-10 · go 4: 11-13 |

Go 4 carries: the west wall elevation facing west (zero stated: north of the south step corner, the south end of the 66 1/4 in range bay) with every box band; a placement row for West 1, West 2, the right-base cabinet box, the range outlet (plug and gas shutoff fit in the Viking pocket), the existing hood box (35 1/4 in = hood centerline 33 in + 2 1/4 in, same zero) and the future range box on empty 1 in EMT; the circuit 3 split seen from the range wall; an attic view with the drilled diagonal (no attic box, no splice); the bundling check (six wires at 80%: 12 AWG 24 A, 14 AWG 20 A); range protection drawn as two options, suggested start (a); the step-wall outlet as an owner choice; field decisions with range, limits, start and who.

Fixes to go 0 to go 3 in the same commit: under-sink box start 15 in, range 14 to 20 in, inside the sink base, never behind the dishwasher, no code claim (every "GFCI buttons 15 to 48 in" line removed, also in `artwork.js`); pipe drawn vertical only at about 20 in, "identify on site"; photo labels beside their circles; Guided cable chips read "yellow 12/2 cable (20 A)" / "white 14/2 cable (15 A)" (Cu NM-B on the Builder Plan only); splice how-to and basic wiring lines cut. Data fixes: fridge slot note (78 in N, 44 in, flush), under-sink slot notes 15 in, trade-scope note renumbered to the current panel, "Arc-fault" to "AFCI".

Checks on this commit: check_print_sheets PASS (0) on both English files; figure check 0 issues on both (min figure text 8.39 pt); `fast_preflight.py` ok (35 scripts); the four test files OK (37 tests, 8 skipped: live-service and SMB checks gated by environment). Every go 4 page rendered and looked at.

## Earlier state: R14 restructured by crew go, go 0 to go 3 (commit 3983ac3, superseded by the section above)

Author: root subagent (Claude Opus 5.5). Branch `root/kitchen-electrical-r14-20261208`, on top of `ec6d63b`. Stop point set by the coordinator: go 0, the Dining Subpanel and the first two wall segments; the rest waits for oversight.

Order (owner rulings 2026-12-08, CURRENT-DECISIONS "Plan segments"): go 0 start, go 1 Dining Subpanel, go 2 fridge wall, go 3 south wall (sink), go 4 west range wall, go 5 before the walls close, go 6 devices after close-in, go 7 decisions and models; kitchen lights are their own segment, later.

| Edition | PDF | Pages | Per go |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 11 | go 0: 1-2 · go 1: 3-5 · go 2: 6-7 · go 3: 8-11 |
| Guided Plan, English | `diy-en.pdf` | 10 | go 0: 1-2 · go 1: 3-4 · go 2: 5-6 · go 3: 7-10 |
| Spanish | `builder-es.*`, `diy-es.*` | 24 / 19 | left as at `ec6d63b`; made at publishing |

Source: `plans/kitchen-electrical/goes.js` (new; every page and drawing of this structure), `render-editions.cjs` (English only, calls goes.js), `artwork.js` (east-wall runs: circuits 1 and 2 in their own holes, 24 to 34 in, starts 34 and 24), `editions.css` (print rules scoped to `.sheet.go`: one sheet per printed page, no text halo in print so text is not extracted twice).

What the pages carry:
- Field decisions: every one has a range, its limits and their source, a suggested start and who settles it; a short list in go 0. Box spots are in each go's placement table (start, range along the wall and up the wall, faces, why).
- Counter outlets lead with the height above the counter: 8 in above the counter (44 in on a 36 in counter), range 6 to 12 in (42 to 48 in).
- Dining Subpanel: breaker order 1 to 20, which way each cable leaves, the circuit 3 split (one breaker, one pigtail, no new box), the top bundle with its knockout and clamp and the bundling check, the connector count (11 or 12 cable connectors and 2 EMT connectors), Stage 2 runs capped in attic boxes, two empty 1 in EMT, one marked for the future range. Nothing is pulled for the future range now: later as stranded THHN/THWN-2 wires in conduit all the way, never Romex.
- Fridge wall: circuits 1 and 2 in their own holes, out of the 30 in row.
- South wall: opens with the circuit 3 split seen from that wall; one shared corner page with the 11 corner steps; sink-box reasons with the zones elevation (the elevation also draws the row, rises and drops).

Checks run on this commit: check_print_sheets PASS (0) on both English files; figure check 0 issues on both English files (min figure text 8.39 pt); `fast_preflight.py` ok; the four test files OK (37 tests, 8 skipped). Every page rendered and looked at.

Test changed: `tests/test_kitchen_electrical_public_airlock.py` no longer requires per-circuit route strips (the R14 layout prints routes in tables); it still requires a jacket badge, checked against the plan data, for every circuit 1 to 8 in each English edition.

## Earlier state: R14 Builder Plan, third pass (2026-12-08, English only, superseded by the section above)

Author: root (Claude Opus 5.5). Branch `root/kitchen-electrical-r14-20261208`. Commits `4533130` (first pass), `36b6b10` (second pass, described below), `323fa17` (this pass, pushed with the pre-push gate passing) `f31f29b` (appliance and device models table, pushed) and the commit after it (specialist pack check). Not published; the owner decides.

| Edition | PDF | Pages | Notes |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 27 | rebuilt; every page rendered and looked at; no overlap or clipping |
| Guided Plan, English | `diy-en.pdf` | 18 | rebuilt because the shared sources changed; not reworked |
| Builder and Guided Plan, Spanish | `builder-es.*`, `diy-es.*` | 24 / 20 | left exactly as at `a92d311` (R13); made at publishing |

Applied in this pass (owner decisions relayed by the coordinator, 2026-12-08):
- Box placement table on every wall sheet, one row per box: center height above the finished floor and above the bare subfloor; distance from a named landmark; orientation; why these numbers (code, maker's manual, trade practice or owner's choice); fixed or set on site. Covers every outlet, the range cabinet box, the hood box, the future 240 V box, the entry dimmer box (6 in from the NE corner beside the hallway casing, clear of the door swing), the main light, the pendant and the lighting attic box. A cable-runs table follows on the walls with in-wall rows. These replace the old marking schedule (`artwork.js` `PLACE`, `placement()`, `runsTable()`).
- Plastic snap-in cable connectors where cables leave the panel and enter boxes: panel sheet paragraph with the count, one per knockout: 10 (12 if the connectors on hand are listed for fewer than three cables and the two bundles use side-by-side knockouts). Plan data takeoff `plastic_snap_in_cable_connectors_panel` and `_boxes`. The builder edition has no separate materials page; the takeoff in the plan data is the materials list.
- Airlock test (`tests/test_kitchen_electrical_public_airlock.py`): checks the English editions by default and the Spanish ones only when `UNIT4_PUBLISH=1`, with a comment citing plan-producer section 1 rule 6 (English first; Spanish made at publishing).
- The circuits 11 and 12 old-work boxes in the whole-unit data are left alone (owner).
- Appliance and device models (Tisa, 2026-12-08): a table on the "Before the walls are closed" sheet replaces the two manual links. Name, exact model and manual link come only from the Unit 4 manuals library (`content/data/unit4-oem-manuals-index.json`); circuits come from the current plan data, never from the library's notes column. Rows: Viking VGCC5304BSS range, Zephyr ZSA-E30AS hood, Haier QJS15HYRFS fridge, dishwasher (model not chosen yet, open decision), InSinkErator Badger 5XP disposal and SinkTop STS-OO (option A only), Leviton GFTR2 (20 A) and GFTR1 (15 A, circuit 5 and option (a)), Lutron Maestro MSCL-VP153M dimmers, Eaton type BR breakers by circuit, Eaton BRP20L125G panel, Southwire MSB1G and MSBFAN boxes, WAGO 221. Open question printed on the sheet: the library's Lutron model also has a vacancy sensor while the plan says plain dimmers; confirm before buying.
- Plan data: the last five "arc-fault" wordings for circuit 6 now say AFCI breaker.
- Specialist pack check (pack `24f1d7ae0b21`, owner rule 2026-12-08: no electrical planning without the full specialist knowledge). Fixes to decided work:
  - Range outlet horizontal: a vertical outlet is taller than the range maker's 4 3/8 in outlet zone (manual page 13).
  - Fridge outlet: plain TR duplex on its 20 A circuit; a single outlet there must be 20 A (CEC 210.21(B)).
  - Sink box 14 to 15 in, range cabinet box and circuit 6 level run 12 to 15 in: GFCI buttons inside the 15 to 48 in reach range (method, Layer 7 code test).
  - Stapling: within 8 in of a 1-gang plastic box without clamps, 12 in of other boxes, every 4 1/2 ft, never more than two cables per staple; the three-cable bundle on a stacker or a staple listed for three (CEC 334.30, 314.17).
  - At least 6 in of free wire in every box, 3 in past the front (CEC 300.14).
  - Attic: guard strips on both sides, at least as tall as the cables (1x2 flat for one cable, on edge for the bundle); cables and boxes at least 1 1/2 in below the roof deck (CEC 300.4(E)).
  - Corner drilling note (method, Layer 5) on the circuit 3 route sheet.
  - Entry dimmers: ganging rating and side fins.
  - Ceiling lights: find joists from the attic, never cut one; JA8 lamps (Title 24).
  - Pendant: the sink centre is settled at 87 in (RUL-20261208-14); "if the sink moves" wording removed.
  - Range protection: open, with the recommendation (a) as the range maker's manual advises (RUL-20261208-23).
- Coordinator corrections after `01bf69d` (Tisa, 2026-12-08):
  - Dimmers: two plain dimmers, no remote and no hub (her final word in RUL-20261208-15); the remote-pairing line is removed. The dimmer model is open: the library's Lutron MSCL-VP153M has a vacancy sensor; "confirm a plain dimmer model before buying".
  - Fridge outlet decided: a regular flush box, not recessed, toward the north (left) edge for reach; the plug sits in the 2 in back clearance the Haier QJS15HYRFS manual (p. 8) requires.
  - Lighting is its own pass, not last: "connected after the outlet circuits" wording replaced on the north sheet and the field list.

Checks run on this commit:

| Check | Result |
|---|---|
| `python3 tools/check_print_sheets.py plans/kitchen-electrical/builder-en.html` | PRINT SHEETS PASS (0 findings) |
| `python3 tools/build_kitchen_electrical_pdfs.py --playwright --check-figures` (to a scratch folder) | builder-en 0 figures with issues, diy-en 0 |
| `python3 tools/fast_preflight.py` | ok, 34 scripts |
| `unittest` airlock, readability, feature health, fast_preflight | 37 run, OK (8 skipped by design: live and SMB checks) |
| Node render of the onsite snapshot | no NaN or undefined |
| Every page of `builder-en.pdf` rendered to PNG and looked at | no overlap or clipping |
| Pre-push gate | runs on push; result in the commit's handback |

## Earlier state: R14 Builder Plan, second pass (commit 36b6b10, superseded by the section above)

Author: root (Claude Opus 5.5). Branch `root/kitchen-electrical-r14-20261208`. First R14 commit `4533130` (pushed); this pass is the commit after it. Not published; the owner decides.

| Edition | PDF | Pages | Notes |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 26 | R14, rebuilt; every page rendered and looked at |
| Guided Plan, English | `diy-en.pdf` | 18 | rebuilt because the shared sources changed; not reworked |
| Builder and Guided Plan, Spanish | `builder-es.*`, `diy-es.*` | 24 / 20 | left exactly as at `a92d311` (R13). Owner rule: English only; Spanish is made at publishing |

Applied in this pass (owner decisions relayed by the coordinator, 2026-12-08):
- Plan data carries the new circuit numbers itself (kitchen 1 to 8, 9 attic furnace, 10 attic outlet, Stage 2 11 to 14, spares 15 to 20); `cn()` is identity; revision label "Rev R14".
- Counter outlets: all six (E1, E2, S1, S2, W1, W2) are GFCI outlets wired on LINE only, pigtails carry power on, nothing on LOAD; all mounted horizontal, centered 44 in; positions set on site within the limits note on each counter wall sheet. S1 and S2 suggested at about 30 and 55 in on new blocking in the pie-safe cover wall.
- Circuit 3 split at the panel with a pigtail. Cable A: one 30 in drilled row (shared with circuits 4 and 5) around the SE corner, under the pie-safe recess, up into S1 and S2. Cable B: straight up from the panel top with circuits 6 and 7 (one knockout with a three-cable connector, one top-plate hole, fire-caulked; derating stated), across the attic, straight down into W1; a second cable level at about 44 in behind the range to W2, nail plates on every stud.
- No kitchen west or south attic box. Circuits 6 and 7 run unbroken from the panel, no attic splices.
- Circuit 6: drops into a range cabinet box low in the right base cabinet (station 62, 12 in, set on site), then level at about 12 in to the plain TR outlet behind the range. Protection is OPEN (owner choice): (a) GFCI outlet in the cabinet box with a standard AFCI breaker, per the range maker's manual, or (b) AFCI/GFCI breaker with the cabinet box as a covered junction.
- Circuit 8: one 14/2 from breaker 8 straight up to the lighting attic box directly above the panel (deep plastic, at least 30 cu in, three 5-port connectors); one 14/2 across the attic and down to the entry 2-gang box (two ordinary dimmers); two 14/2 back up, one to the main light, one to the pendant (87 in, 13 in out). No remotes or hubs. Lights connected after the outlet circuits; their in-wall cables are pulled before close-in.
- Fridge: one recessed plain TR outlet about 78 in north of the SE corner, 44 in up, set on site behind the fridge near its north side.
- Disposal: OPEN (owner choice): option A, a disposal with an air push button and one 1 1/4 in hole set at countertop templating (products named only as suggested), or option B, no disposal. Same rough-in; no wall switch. The fixed air-button hole at 90 in is no longer drawn.
- Under-sink box: plastic deep 2-gang; the two circuit grounds join in one lever connector with a pigtail to each GFCI.
- Boxes: every new box is a plastic new-work box nailed to a stud, joist or blocking; no metal-box bonding. Exceptions: the hood box (already installed, stays) and the future 240 V range box (metal, for the conduit ground). Old-work and lath-and-plaster wording removed, including the fish page.
- Foam-insulated pipe drawn on the south wall (about 20 in from the SE corner, low run at about 22 in), estimated from photos; measure before drilling.
- Attic routing note: walls straight up, down or level; attic along the joists or on a diagonal through drilled holes (middle of the joist, 2 in from the edges, at most a third of the depth, away from the ends); guard strips where cables lie on joist tops near the hatch; fasten within 12 in of boxes and every 4 1/2 ft; seal top-plate and fire-blocking holes with fire caulk.
- Wording: "AFCI breaker" and "AFCI/GFCI breaker"; "GFCI outlet (Test and Reset buttons)" first time on a sheet; no "reset outlet".
- Cut lengths and the materials takeoff updated (12/2 net 79.9 ft, 14/2 net 127.7 ft; attic boxes; lever connectors; plastic boxes; cable connector; nail plates).

Checks run on this commit:

| Check | Result |
|---|---|
| `python3 tools/check_print_sheets.py plans/kitchen-electrical/builder-en.html` | PRINT SHEETS PASS (0 findings) |
| `python3 tools/build_kitchen_electrical_pdfs.py --playwright --check-figures` (to a scratch folder) | builder-en 0 figures with issues, diy-en 0; Spanish still fails (R13 files kept as they were) |
| `python3 tools/fast_preflight.py` | ok, 34 scripts |
| `unittest tests/test_unit4_feature_health.py tests/test_fast_preflight.py` | OK (8 skipped by design) |
| `unittest tests/test_interactive_plan_readability.py` | OK |
| `unittest tests/test_kitchen_electrical_public_airlock.py` | 12 pass, 1 error: `test_every_edition_prints_the_jacket_colour_on_every_route` raises KeyError 9 on `builder-es.html` and `diy-es.html` (R13 Spanish files still print circuit 9; the plan data now ends at 8). It needs the Spanish editions regenerated from R14, or the test limited to English while the English-only rule holds. Reported to the coordinator; not bypassed |
| Node render of the onsite snapshot | no NaN or undefined |

Not done: Spanish editions; the Guided Plan beyond what the shared sources force; plan packets (3 failures as at `a92d311`); the legacy renderer's free text; non-kitchen old-work boxes in the whole-unit data (rooms 11 and 12) left as they were.

## Earlier state: R14 first pass (commit 4533130, superseded by the section above)


Author: root (Claude Opus 5.5), taking over from Antigravity (out of credit). Branch `root/kitchen-electrical-r14-20261208`, from `a92d311`. Not published; the owner decides.

| Edition | PDF | Pages | Notes |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 24 | R14, rebuilt |
| Guided Plan, English | `diy-en.pdf` | 19 | rebuilt only because the shared sources changed; not reworked |
| Builder and Guided Plan, Spanish | `builder-es.*`, `diy-es.*` | 24 / 20 | left exactly as at `a92d311` (R13). Owner rule 2026-12-08: build English only until the plan is fixed; Spanish is made at publishing |

Applied in R14 (owner decisions given to root, 2026-12-08):
- Panel renumbering, printed numbers only. Kitchen: old 1 is 1 (east counter), 4 is 2 (fridge), 2 is 3 (south and west counters), 5 is 4 (dishwasher), 6 is 5 (disposal), 7 is 6 (range), 8 is 7 (hood), 9 is 8 (lights). Others: 15 is 9 (attic furnace) and 16 is 10 (attic service outlet), both HVAC; 10 is 11 (living and bedroom outlets); 17 is 12 (dining and hallway outlets); 13 bathroom; 14 laundry closet outlet; 15 to 20 spare. The plan data keeps its old internal ids (`sp`, `space`); the map is `CIRCUIT` / `cn()` in `artwork.js`. Breakers, cables and loads unchanged.
- Two stages: Stage 1 kitchen circuits 1 to 7 and the kitchen lights on 8, wired and connected; Stage 2 the rest, connect later. Printed on sheet 1, the panel sheet and the Decisions page.
- Pendant: ONE pendant on circuit 8, centered on the sink, 87 in west of the inside SE corner, 13 in out from the finished south wall, shade bottom 68 in above the finished floor; moves with the sink center (owner decision relayed by the coordinator; supersedes the two-pendant briefs). Plan data `T1-T2-T3` now holds one station, `offset_from_south_wall_in` 13 and `shade_bottom_aff_in` 68; takeoff `ceiling_light_boxes` 4 changed to 2.
- Lights switch from two places (both groups). Open item 2: three-way recommended (3-way dimmer at the entry and a 3-way switch at a second 2-gang box per group, one 14/3 per group; entry box at least 36 cubic inches, second box at least 24); wireless remote is the other option. Two dimmers only. No under-cabinet lighting.
- Hood supply box: shown as already installed at its scheduled position (35 1/4 in, 84 1/2 in), with the on-site check that its edges clear the 30 to 36 in duct strip; the duct strip is now drawn from the hood top (about 82 in). The dry-hung hood step is gone.
- Future 240 V range: 6/3 Romex from the panel up to its own attic junction box, capped, no breaker; one empty 1 in EMT down the range wall to a covered 4 in square box at 24 in from the south step, 2 3/8 in up, inside the range maker's low zone (manual p13), pull string, labeled. 6/3 is the author's sizing for a 50 A range; the electrician confirms.
- Panel sheet: two spare 1 in EMT from the panel top to the attic with pull strings; circuits 11 to 14 Romex up to one attic junction box, capped, not connected.
- Decisions page heading: "Each open item says whether the sheets draw it"; each open item carries a drawn / not drawn line. Open items now: 1 range outlet protection, 2 second switch spot wiring, 3 south wall route, 4 north wall and step wall outlets (owner question). The lighting attic box spot moved out of the open list (it is a field placement, stated on the attic box sheet).
- Footer: "Rev R14" (constant `REV` in `builder.js`; the plan data `revision` field still says R9.4 and is not printed).
- k13 check non-blocking items: box type and size column on the connections sheet; air button printed as a counter hole with an air tube; switched-cable legend only on the circuit 8 page; entry dimmer label no longer clipped; circuit 3 feed crossing drawn as a crossing; wiring-sheet wording rewritten; "circuits 9" gone.
- Owner correction: the SE corner upper and the 30 in east upper are decided. Plan data `opt-upper-east` status `locked` (was `provisional_optional`). Neither upper is drawn on these sheets.
- The onsite page's embedded snapshot (`render-editions.cjs` pick lists) now carries the hood height fields and the pendant offset and shade height, which the R14 sheets read.
- Fractions print with a non-breaking space so a whole number and its fraction never split across lines.

Checks run on this commit:

| Check | Result |
|---|---|
| `python3 tools/check_print_sheets.py plans/kitchen-electrical/builder-en.html` | PRINT SHEETS PASS (0 findings) |
| `python3 tools/build_kitchen_electrical_pdfs.py --playwright --check-figures` (to a scratch folder) | builder-en 0 figures with issues, diy-en 0. The Spanish files still fail (4 and 3) because they are the R13 files kept as they were |
| `python3 tools/fast_preflight.py` | ok, 34 scripts |
| `python3 -m unittest tests/test_kitchen_electrical_public_airlock.py` | 13 pass |
| `python3 -m unittest tests/test_interactive_plan_readability.py` | pass |
| `python3 -m unittest tests/test_unit4_feature_health.py` | pass (8 skipped by design) |
| `python3 -m unittest tests/test_plan_packets.py` | 3 failures, the same 3 as at `a92d311` (packets not rebuilt since R12) |
| Every page of `builder-en.pdf` rendered to PNG and looked at | no overlap or clipping found |

Not done here: Spanish editions; packets (stale since R12); Guided Plan rework; the interactive page's option toggles still list the old two-pendant and three-light modes; `diy-en` still fails the print-sheet check with repeated sentences and one equals chain, as before R14.

## Earlier state: R13 Builder Plan clean-up (superseded by R14 above)

Author: Antigravity Unit 4 Secondary PM (`ag-unit4-pm2-macbook`, Claude Opus 5.5 seat). Bead `unit4-3d4`. Branch `feat/electrical-two-counters-no-smoke-lv-20261207`. Not published; the owner decides.

| Edition | PDF | Pages | sha256 (first 12) PDF / HTML |
|---|---|---|---|
| Builder Plan, English | `builder-en.pdf` | 24 | `583497e43830` / `6477ae7922d1` |
| Builder Plan, Spanish | `builder-es.pdf` | 24 | `1351fce76e5c` / `b6dce49f75d2` |

The Guided Plan (`diy-*`) is NOT rebuilt yet. It still comes from the old `teaching.js` and fails plan-producer section 0A. It waits until the owner accepts this Builder Plan (owner: "the kitchen guided plan only after the Kitchen section is right").

What changed in the generator (fixed at the source, not page by page):
- `builder.js`: no ruling ids, timestamps or "accepted by the owner" labels on sheets; routes written as sentences (no arrow strips); circuit 2 route matches the drawing and the electrical SPEC (splits at the south attic box: south branch S1 then S2, attic branch to the west attic box then W1 then W2); circuit 9 follows the SPEC and the panel plan (feed into the lighting attic box, drop to the entry dimmers, two switched cables back up, circuit continues to other rooms); entry dimmer box sized at 32 cubic inches or more; open items print once on a Decisions page with one-line flags where they apply; source lines, "drawn to the recommendation" and permit wording removed; hood step rewritten as a check of the already-installed box against the duct (the hood box is in; owner field fact 2026-12-04).
- `details.js`: Decisions page (decided list plus six open items); plain box names; connector counts in words; release checks without permit text, plus nail plates, stapling and top-plate sealing; no blank page (circuits 8 and 9 on their own pages).
- `artwork.js`: plain drawing labels and a schedule with an "On drawing" key column; heights above bare subfloor shown with a 3/4 in. floor; graphic 24 in. scale bar on every elevation; no "model, not taped" notes.
- `wiring.js`: plain words, no arrows or = chains; links printed once.
- `editions.css`: no all-caps kicker or footer.
- New check: `tools/check_print_sheets.py` (ruling ids, timestamps, arrows, = chains, >= and <=, decimals, all-caps runs, exclamation marks, backend and unused-item phrases, permit wording, repeated sentences). Result on both Builder editions: PRINT SHEETS PASS (0 findings).

Owner answers applied (RUL-20261208-04): kitchen lights switch from two places (three-way 14/3 recommended, wireless remote as the alternative); pendant layout along the sink run OPEN pending the lighting designer; no smoke-alarm breaker text.

Open items printed (Decisions page): 1 range outlet protection; 2 pendant layout along the sink run; 3 second switch spot and method; 4 south wall overhead route; 5 north wall and step wall outlets (code spacing question for the owner and electrician); 6 lighting attic box exact spot.

Rebuild: `node plans/kitchen-electrical/render-editions.cjs`, then for each edition `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=builder-en.pdf builder-en.html` from `plans/kitchen-electrical/`. Then `python3 tools/check_print_sheets.py plans/kitchen-electrical/builder-en.html plans/kitchen-electrical/builder-es.html`.

Skills loaded (read_file): `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (2026-12-08-r13), `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (2026-12-08-r3), `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (2026-12-08-r10). Fix lists applied: `work-control/2026-12-08_U4_Electrical-Readability-Audit_7d63f37_R1.md`, `-Records-Review_7d63f37_R1.md`, `-Build-Review_7d63f37_R1.md`, `-Process-Review_R1.md` (kitchen items).

## History below (R11, superseded by the section above)


Model revision `2026-12-07-ke-r11` (R11). Branch `feat/electrical-two-counters-no-smoke-lv-20261207`. Bead `unit4-d34.7`.

This file is the pick-up point. It says what the plan holds now, how to change it and how to rebuild it. The commit that carries this file is the save point; read `git log -3` for its id.

Status: staged for the owner's review. Not published, not released for site work. The owner decides on publishing.

## What is in the set

| Edition | Source of the print | PDF | Pages | sha256 (first 12) |
|---|---|---|---|---|
| Builder drawings, English | `builder-en.html` | `builder-en.pdf` | 26 | `7d9f96ba9550` |
| Builder drawings, Spanish | `builder-es.html` | `builder-es.pdf` | 26 | `fd2492928e48` |
| Illustrated guide, English | `diy-en.html` | `diy-en.pdf` | 21 | `c223e0b6f748` |
| Illustrated guide, Spanish | `diy-es.html` | `diy-es.pdf` | 21 | `a44056c779e4` |

The onsite step-by-step guide is `index.html` (English, Spanish, Russian). Chrome stamps the build time into each PDF, so a rebuilt PDF has a new sha256 even when no page changed. Compare page counts and pages, not hashes.

Each of the four HTML files stands alone: its CSS and every drawing (SVG) are inside the file. It needs no other file from the repo to display or print. The only outside references are ordinary links (the other editions, the manuals, the two project documents). There are no exceptions.

## Locked (accepted by the owner)

| Item | What the sheets print | Ledger row |
|---|---|---|
| Entry light controls | Two LED dimmers in one 2-gang old-work box at the kitchen entry. Gang 1: main ceiling light. Gang 2: the two sink pendants. Box fill by the project checker: 24.0 cubic in. required for three 14/2 cables, two dimmers, grounds and internal clamps. | `RUL-20261206-24` (owner, 2026-12-06 16:33 PT) |
| Under-cabinet lighting | None. No whip, feed, switch leg or junction-box branch for it is in this plan. | `RUL-20261206-25` (owner, 2026-12-06 16:34 PT) |
| Cable type | Romex throughout: yellow 12/2 on the 20 A circuits, white 14/2 on the 15 A circuits. | `RUL-20261204-31` |
| Two countertop receptacle circuits | Only two dedicated 20 A yellow 12/2 countertop circuits: #1 East (E1 LINE -> E2 LOAD) and #2 South + West (JB-KIT-SOUTH [34.44 / 42 cu in] splits to S1 LINE -> S2 LOAD and JB-KIT-WEST -> W1 LINE -> W2 LOAD). Dining Subpanel Space #3 is a spare. | `RUL-20261207-19` (owner, 2026-12-07 17:33 PT) |
| Zero smoke-alarm or low-voltage planned breakers | Dining Subpanel carries 14 active circuits (#1, #2, #4–#10, #13–#17) and 6 spares (#3, #11, #12, #18–#20); Space #12 is a spare and BED-CL-LV takes 0 panel spaces. | `RUL-20261207-09`, `RUL-20261207-18` |

## Open (drawn to the recommendation, not yet accepted)

Each prints once on the "Open items and locked decisions" sheet and again where it applies, as "OPEN: recommended ...; not yet accepted". The figures are drawn to the recommendation and say so in their caption.

| Key in `builder.js` | Item | Recommendation printed | Where it also prints |
|---|---|---|---|
| `range` | #7 range ignition outlet | A dual-function breaker at the Dining Subpanel and a plain tamper-resistant outlet behind the range | Builder: panel, connections, dedicated-endpoint sheets. Guide: step 12 |
| `outletheight` | Counter outlet height | Every counter outlet centre 44 in. above the finished floor | Builder: east, south, west sheets. Guide: step 2 |
| `pendants` | Sink pendant centres | The two pendants centred on the sink, 12 in. each side of its centre line | Builder: north sheet. Guide: step 6 |
| `hoodfeed` | Hood supply box position | Set the hood supply box by the printed tape rule, with the hood hung | Builder: west sheet. Guide: step 5 |
| `hoodbox` | Painted box above the hood | A painted box above the hood in the ceiling colour, built after the tile | Builder: west sheet. Guide: step 5 |
| `southroute` | South wall cable route | Keep the overhead route through the attic junction box | Builder: south sheet. Guide: step 4 |

When the owner accepts one: move its text from `openItems` to `acceptedItems` in `builder.js` with the ledger row as `cite`, remove its key from the `openFor` list in `teaching.js` and from the sheet that calls `openItem(l,'<key>')`, and change the count in the lead sentence of `openSheet` in `details.js`. Then rebuild.

## How to change this plan

The rule: **the plan data and the generator files are the source. The HTML, the PDFs and one block of `index.html` are generated from them.** Change the source, run the generator, rebuild the PDFs.

### Which file to edit

| To change | Edit | Notes |
|---|---|---|
| A number: a device station or height, a wall length, a cabinet edge, a route length, a breaker size | `content/data/kitchen-electrical-plan-data.json` | Devices: `kitchen_devices` (`station_in`, `aff_in`). Walls and cabinets: `room_geometry_in.walls`. Routes: `planned_wire_routes` (`cut_length_ft`, `breaker_amps`, `wire_gauge_awg`, `jacket_color`). Where the private `project-candidate/` folder is present, make the same change in `project-candidate/kitchen/kitchen-electrical-plan-data.json`. |
| A sentence on a builder wall sheet | `plans/kitchen-electrical/builder.js` | `wallNotes`, `guarded`, `sourceLine`, `openItems`, `acceptedItems`. |
| A sentence on the other builder sheets (panel, junction boxes, routes, connections, release checks, fishing) | `plans/kitchen-electrical/details.js` | Inside `pages()`. |
| A sentence on a wiring sheet | `plans/kitchen-electrical/wiring.js` | The `types` list: `title`, `act`, `method`, `tip`, `check`. |
| A step of the illustrated guide or the onsite guide | `plans/kitchen-electrical/teaching.js` | The `units` list. One list feeds both. |
| A label on an elevation or the floor plan | `plans/kitchen-electrical/artwork.js` | `elevationSheet`, `keyplan`, `devNames`. |
| A label on a route trace, the junction-box map or the fishing figure | `plans/kitchen-electrical/details.js` | `trace`, `jboxMap`, `fishDiagram`. |
| A label on a wiring figure | `plans/kitchen-electrical/wiring.js` | `diagram`, `legend`. |
| An open item or a locked item | `plans/kitchen-electrical/builder.js` | `openItems`, `acceptedItems`. See the section above. |
| Type size, spacing, colours, page margins | `plans/kitchen-electrical/editions.css` | The generator copies this file into each HTML. Page size and margins are the `@page` line. |

**Spanish text** lives beside the English in the same files. Text is written as a group of three in the order English, Spanish, Russian, for example `['Counter outlet height','Altura de contactos de cubierta','Высота розеток столешницы']` or `a('Marking schedule','Tabla de trazos','Таблица разметки')`. Change the second entry for Spanish. Keep all three in step.

**Generated, do not edit as the source:** `builder-en.html`, `builder-es.html`, `diy-en.html`, `diy-es.html`, the four PDFs, the `<script id="ke-issued">` block inside `plans/kitchen-electrical/index.html`, and the `cold_start_playbook` block in both plan-data files.

### Rebuild, step by step

Run from the repo root.

1. Only if step text changed in `teaching.js`, `details.js` or `wiring.js` (needs Node):
   `node tools/sync_kitchen_electrical_playbook.cjs`
2. Regenerate the four HTML files and the onsite snapshot (needs Node):
   `node plans/kitchen-electrical/render-editions.cjs`
3. Rebuild the four PDFs. Any one of these routes gives the same 26, 26, 21 and 21 pages:
   - **Chrome and Python, no packages:** `python3 tools/build_kitchen_electrical_pdfs.py`
   - **Chrome only, one file at a time:**
     `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --print-to-pdf=plans/kitchen-electrical/builder-en.pdf plans/kitchen-electrical/builder-en.html`
     and the same line for `builder-es`, `diy-en` and `diy-es`.
   - **By hand:** open the HTML in Chrome, File > Print, Destination "Save as PDF", Paper size Letter, Margins Default, "Headers and footers" off, "Background graphics" on.
   - **With Playwright installed (optional):** `python3 tools/build_kitchen_electrical_pdfs.py --playwright`. Add `--check-figures` to measure every figure: smallest text, a line through a label, text outside the drawing, overlapping labels, equal x and y scale.

Routes proven on 2026-12-06 with Chrome 158: the Playwright route and the Chrome-only command line gave the same page count for all four files (26, 26, 21, 21) and the same characters on every page.

### Hand edits

A direct edit to a generated HTML file is allowed for a quick correction, for example a typo. The next generator run rebuilds that HTML from the source and drops the edit. So every hand edit must be listed under "Hand edits not yet in the data" at the bottom of this file until someone carries it into the source file named in the table above.

Two files are never hand-edited:
- the repo's root `index.html` (repo rule 1; it is compiled by `tools/build.py`);
- the `<script id="ke-issued">` block in `plans/kitchen-electrical/index.html` (the generator writes it).

### Rules the sheets must keep

- No prices with a currency symbol, no crew or vendor names, no shift dates, no old panel code (write "Dining Subpanel"), no task ids on anything a reader of the wiki gets. `tests/test_kitchen_electrical_public_airlock.py` checks this for the kitchen electrical files.
- Permit and inspection wording stays exactly as printed. It changes only on the owner's word.
- Drawings are HTML and SVG written by hand in the generator files. No generated pictures.
- Elevations are face-on from inside the room, one trade, equal x and y scale. Smallest printed text 8 pt.
- Every route strip and step prints the cable jacket colour (yellow 12/2, white 14/2).
- Every elevation carries its source line: model or tape, and the date of the tape.

## Checks last run (2026-12-06, on the committed files)

| Check | Result |
|---|---|
| `python3 tools/fast_preflight.py` | ok, 33 scripts |
| `python3 -m unittest tests/test_kitchen_electrical_public_airlock.py` | 7 tests pass: no crew first name in the thirteen kitchen electrical consumers or the shell consumers, each fails closed when a name is injected or a file is missing; jacket-colour badge on every route in all four editions and on the onsite route strip |
| `python3 tools/build_kitchen_electrical_pdfs.py --check-figures` | pass, 0 figures with a finding. 64 figures. Smallest figure text 8.56 pt (builder), 8.44 pt (guide). Smallest page text 8 pt. No struck label, no text outside a drawing, no overlap, x and y scale equal |
| `python3 -m unittest tests/test_unit4_browser_e2e.py` | 7 of 8 pass. The one failure is the bathroom-electrical "42.0 cu in" assertion, which fails the same way before this work and is outside this plan |
| `python3 -m unittest tests/test_interactive_plan_readability.py` | kitchen electrical: 0 findings. The test still fails on attic-hatch (28) and kitchen-west-ks (20), the same counts as before this work |
| `tests/test_unit4_feature_health.py`, `test_editorial_dom.py`, `test_usability_editorial.py`, `test_completeness_crew_date_scope.py` | pass (8 live-service tests skipped by design) |
| `tests/test_fast_preflight.py` | 1 error in the K-S4 live-refresh test, which reads only `plans/kitchen-west-ks4/` files this work did not touch |
| Every page of `builder-en.pdf` (26) and `diy-en.pdf` (20) rendered to PNG and looked at; Spanish pages with changed figures looked at | no struck label, no unlabelled object found |
| Not run | `tools/pre_push_gate.py`, `tools/usability_gate.py`, live-service checks, a phone-width look at the onsite page beyond the e2e test, any site measurement |

## Packets (regrouping of the same sheets, staged)

Owner, 2026-12-06: "51 pages is a LOT. Package them into more manageable groupings". The two editions are also printed as eight packets of one job each. A packet is a cover page, then whole sheets copied byte for byte from `builder-en.html`, `builder-es.html`, `diy-en.html` or `diy-es.html`. Nothing on a sheet changes. The full editions above stay as they are until the owner says to retire them.

The packet files are in `plans/kitchen-electrical/packets/`. The manifest is `packets.json` in that folder. It lists each packet with its key, English and Spanish titles, who it is for, its sheet ids in order and its page counts. The one-page index is `index-en.pdf` and `index-es.pdf`.

| Packet | Title | Sheets | Pages EN | Pages ES | PDF |
|---|---|---|---|---|---|
| K-0 | Start here and open items | orientation, open-items | 4 | 4 | `k-0-en.pdf`, `k-0-es.pdf` |
| K-1 | The four walls | wall-east, wall-south, wall-west, wall-north | 10 | 10 | `k-1-en.pdf`, `k-1-es.pdf` |
| K-2 | Panel, attic boxes and routes | panel, attic-boxes, routes-1, routes-4, routes-6, routes-8 | 8 | 8 | `k-2-en.pdf`, `k-2-es.pdf` |
| K-3 | Connections | connections, wiring-feed, wiring-split, wiring-light-legs, wiring-dedicated | 6 | 6 | `k-3-en.pdf`, `k-3-es.pdf` |
| K-4 | Field checks and wall access | field, wall-access | 3 | 3 | `k-4-en.pdf`, `k-4-es.pdf` |
| D-1 | Guide steps 1 to 4: mark the east and sink walls | step-1, step-2, step-3, step-4 | 7 | 7 | `d-1-en.pdf`, `d-1-es.pdf` |
| D-2 | Guide steps 5 to 9: range wall, lights, attic boxes, fish and feed | step-5, step-6, step-7, step-8, step-9 | 9 | 9 | `d-2-en.pdf`, `d-2-es.pdf` |
| D-3 | Guide steps 10 to 13 and open items | step-10, step-11, step-12, step-13, open-items | 8 | 8 | `d-3-en.pdf`, `d-3-es.pdf` |
| Index | Kitchen electrical · packets | (new page) | 1 | 1 | `index-en.pdf`, `index-es.pdf` |

Page counts include each packet's cover page. Builder 26 pages become 31 in five packets; the guide's 21 become 24 in three. K-1 is at the 10-page cap.

The cover page of each packet prints, in this order: what the packet is for; its sheets; the locked decisions and the "OPEN: recommended ...; not yet accepted" lines that print on those sheets, copied word for word from them; where the full open-items sheet is; and which packet to open next. The cover's own headings and the "For" lines are new wording, in `tools/build_plan_packets.py` (`WORDS`) and in `packets.json`. Their Spanish is agent-written and has not been read by a native speaker.

### Rebuild the packets

Run from the repo root, after the full editions are rebuilt (steps 1 to 3 above):

`python3 tools/build_plan_packets.py plans/kitchen-electrical/packets/packets.json`

It writes every packet HTML and the index, prints each PDF with Chrome, writes the page counts into `packets.json`, then runs the checks. Python 3 and Google Chrome only. `--no-pdf` writes the HTML only; `--check` checks without writing.

Without Python: open a packet HTML in Chrome, File > Print, Save as PDF, "Headers and footers" off, "Background graphics" on. A hand edit to a packet HTML is lost on the next run; edit the source named in "Which file to edit" instead.

To move a sheet to another packet: edit its id in the `sheets` list of `packets.json`, then run the command. The check fails if a sheet is in two packets or in none.

### Checks run on the packets (2026-12-06)

| Check | Result |
|---|---|
| Sheet tally | Every one of the 19 builder sheets and 14 guide sheets is in exactly one packet |
| Page cap | Every packet 10 pages or fewer, English and Spanish; each index one page |
| Same words | Each packet page after the cover matches, word for word, one page of a fresh Chrome print of the full edition. All 26, 26, 21 and 21 pages matched, none left over |
| Same sheets | Each sheet in a packet HTML is byte for byte the sheet in the full-edition HTML |
| `python3 -m unittest tests/test_plan_packets.py` | 7 pass: airlock (no crew or vendor name, no currency price, no retired panel code, no scheduling prose, no Todoist id) on every packet and index file, fail closed on a missing file and on injection; tally; page cap; byte-for-byte sheets; committed HTML matches a fresh build |
| `python3 -m unittest tests/test_kitchen_electrical_public_airlock.py` | 7 pass |
| `python3 tools/fast_preflight.py` | ok, 33 scripts |
| Pages looked at | The cover of every packet and both indexes, English and Spanish (18 pages); one body page of each packet (K-0 p2, K-1 p2, K-2 ES p2, K-3 p3, K-4 ES p3, D-1 p2, D-2 ES p4, D-3 p7) |

## Known gaps (recorded, not fixed here)

- Blank area: builder west sheet ends on a third page that is about 85% blank (page 8); the guide's step 12 ends on a page about 70% blank (page 17); junction-box, circuit 9 and several text sheets leave the lower half blank. The north elevation is mostly empty wall because it has one device.
- Every wall length and fixed-object position is from the Magicplan model, not a dated tape. The field cross-check figures on record have no date or method. The sheets say so; a taped set of wall lengths would replace the source lines.
- The governing electrical SPEC on the project share (`electrical/SPEC.md`) now carries the two owner rulings (`RUL-20261206-24`, `RUL-20261206-25`): a 2-gang entry box with two dimmers and no under-cabinet light (spec change installed on the owner's word, `RUL-20261206-35`).
- The live project model is still R9. Promotion of the model keys and the refresh are separate steps (see `project-candidate/RELEASE-MAP.md`).
- The live project's `site_state` and `status_sync` text still carries crew first names (12 lines) and task ids. The public model on this branch carries neither: names are reworded, and holds print as text with no task id, vendor name or delivery note. A refresh from the live project would bring them back and fail `tests/test_kitchen_electrical_public_airlock.py` until the projection rewords them.
- The private candidate (`project-candidate/`) still holds crew names and task ids. It is not a wiki consumer. It is tracked only on the local working branch `codex/kitchen-electrical-update-20261204` and must not go to a public remote as it stands. The local branch `codex/kitchen-electrical-save-point-public-20261206` carries the same commits without that folder; everything in this file works from it, and `tools/sync_kitchen_electrical_playbook.cjs` skips the private file when it is absent.
- The older R9 workspace script loaded by the onsite page (`kitchen-electrical-renderer.js`) now shows the 2-gang dimmer box, two room-outlet breakers (#10, #17) and fished Romex in its layout-comparison pane. Other plans (whole-unit electrical, dining subpanel, kitchen floor plan, cabinet schedule) still describe three entry switches and an under-cabinet light.
- The onsite page keeps its compact elevations; only the print editions use the page-width elevation.
- Guide step 13 highlights the east wall only. The fishing figure's studs and plate are not labelled. Route trace mini-plans carry no wall names.
- The kitchen Wago estimate in the takeoff was adjusted by arithmetic for the smaller entry box only, and `ceiling_light_boxes: 4` in the takeoff was not reviewed; an electrician's count has not replaced either.

## Hand edits not yet in the data

None.

## Root page check (2026-12-08)

Root looked at all 27 Builder and 18 Guided English pages. Fixed four stale Guided lines (lighting on #8 not #9, attic box holds circuit 8 only, fridge box flush and not recessed, circuit 6 through the range cabinet box). Checks: builder-en print sheets PASS; figure check builder-en 0, diy-en 0; airlock, readability, feature health and preflight unit tests 37 run OK (8 skipped). Known and not from this pass: diy-en print-sheet check reports 29 repeated-sentence findings, same as the previous commit; `fast_preflight.py` fails on the site_state watermark date (2026-12-07 vs 2026-12-08) for every seed.
