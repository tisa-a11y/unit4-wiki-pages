# Kitchen Electrical Plan — SAVE-POINT (`Rev R15`, 2026-12-17)

## 2026-12-17 · `Rev R15` English release: west range wall counter outlets stay in place (horizontal), attic furnace/outlet removed & spaces 11–14 promoted to 9–12, front warning pages removed (`unit4-d34.3`)

- **Task & branch:** `unit4-d34.3` · branch `kitchen-electrical-west-wall-outlets-stay` (PR `#78`).
- **Last source for two-box west range wall:** commit `35d6167` (pre-2026-12-16 two-box west range wall geometry merged into current `main` `Rev R15`, keeping `main` current for East/South `42″` counter outlets, `12″` fridge outlet, one-pass Dining Subpanel `Part 1A–1D`, and `Part 5` draft ceiling lights).
- **spec checked:** `2026-12-17 23:24:00 UTC (2026-12-17 15:24:00 PT)` (`kitchen/SPEC.md` line 216 "West range wall ledge and counter outlets: CURRENT RULE"; `electrical/SPEC.md` lines 13, 17, 28, 31, 39–41, 50–51, 56, 60, 62, 71, 77, 84, 115, 129–151).
- **What changed and why:**
  1. **Front warning pages removed & English plan approved for publish (`[RUL-20261217-105]`, `[RUL-20261217-106]`, 2026-12-17 15:18–15:19 PT):** Removed the front red `role="alert"` warning boxes (`CHANGE_BOX.en` and `STOP_BOX.en` in `render-editions.cjs`, plus English `changeBox()` in `interactive.js`) since every rule they carried is now drawn and stated directly on the plan sheets (`Part 0` through `Part 8`). `builder-en.pdf` now opens directly on `Part 0: Before You Start` (`23` pages, 1 page per sheet), `diy-en.pdf` opens directly on `Part 0: Before You Start` (`24` pages, 1 page per sheet), `packets/index-en.pdf` is `1` page (`47` pages across all packets), and every English packet (`k-0-en..k-8-en`, `g-0-en..g-8-en`) opens directly on the first sheet of its part.
  2. **Attic furnace & attic outlet removed; spaces 11–14 promoted to 9–12 (`[RUL-20261217-84]`, `[RUL-20261217-85]`, 2026-12-17 14:01 PT):** Removed the attic furnace (former space 9) and attic service outlet (former space 10) from the Kitchen Electrical plan and `content/data/kitchen-electrical-plan-data.json` entirely (including top-south `HVAC` SVG exit lines/labels on `panelRomexSvg()` and `panelBackSvg()`, `HVAC` feeder clearance mentions, `HVAC` / `ATTIC-SVC` slots, routes, and pull/tag schedule rows). Promoted non-kitchen branch circuits from spaces `11–14` to **`9`** (`ROOMS-A` Living 3 + Bedroom 3 outlets via `JB-COMMON`), **`10`** (`ROOMS-B` / `DINING-R` Dining 3 + Hallway `H1` outlets via `JB-COMMON`), **`11`** (`BATH` Bathroom devices via `JB-BATH`), and **`12`** (`LAUN` Laundry closet `18″` AFF WashTower duplex via `JB-LAUNDRY`); spaces **`13–20`** are eight open spares (`12` active circuits, `8` open spares).
  3. **West range wall counter outlets (`W1`, `W2`):** On 2026-12-17 the owner withdrew lowering the west wall counter outlets to `39-1/2″` and moving the right-hand outlet to `W2-N` on the north wall (`[RUL-20261217-22..-31, -58]`). Both `W1` (left of range, `~9″` N of south step, range `4″–14″`) and `W2` (right of range, `~57″` N, range `52″–62″`) stay in place on the west range wall, are not lowered, do not move to the north wall, and change to horizontal orientation (`20 A` GFCI on `LINE` only). No height is printed for `W1` or `W2` (field measurement to take). Removed everywhere in English: `39-1/2″`, `W2-N`, Builder sheet `go4-north`, Guided sheet `g-go4-north`, `5-3/4″` bare-stud window, corner-post bore / `4-1/2″` stop-and-ask, north-wall `2×` blocking, and `23-1/2″` reach check.
  4. **Stone ledge removed from electrical drawings (`[RUL-20261217-30, -59, -64]`):** Removed the `9″` stone riser, `45″` cap ledge, `43-3/4″` steel cleats, `40-1/4″–45-3/4″` (`41″` in `W1` bay) `2×6` blocking band, and `"1-gang adjustable box (or tile ring), flush with the 3/4″ stone"`. Printed in their place: *"The stone ledge on this wall is being decided; its blocking height is not final; this wall is not closed with board until told; see the west range wall plan."*
  5. **Cable B route (`#2` Counter #2, range wall):** Up from the Dining Subpanel top with circuits 6 and 7, across the attic (no splice), down to `W1`, then level through centered `3/4″` mid-stud holes across the wall behind the range to `W2` (`6 ft` plan cut length, `53 ft` circuit 2 total; Yellow `12/2` total `105 ft` / `121 ft` w/ 15% waste), staying below any ledge blocking (drops behind blocking `>= 1-1/4″` from stud faces or down the next bay entering from the side; `1/16″` steel nail plates within `1-1/4″` of a stud face).
  6. **Sweep label & English data fixes:** Fixed three `#5 Spare` labels in `guided.js` (`#5 · Disposal` / `#5 disposal` / `#5 Disposal` in `diy-en.{html,pdf}`, `index.html`, and packets `g-3-en`, `g-7-en`); fixed `details.js` comment `/* #9:` -> `/* #8:`; reconciled English `content/data/kitchen-electrical-plan-data.json` wording for spaces `8..12`, east-wall `E1`-to-`E2` leg height (`42 in AFF +t suggested`), `JB-BATH` / circuit `#11` `T1` leg, and `interactive_option_toggles.counter_outlet_height_mode` (`42_aff_east_south_west_in_place`).
  7. **On hold / untouched:** Spanish editions, Spanish packets, and Spanish drawing/JSON strings skipped per owner 2026-12-17 directive (*"skip the spanish for now"*); `0` `*-es.*` or `guided-words-es.js` files modified. Unused `plans/kitchen-electrical/kitchen-electrical-renderer.js` left untouched.
- **Changed English sheets & packets:**
  - **Builder Plan (`builder-en.html`, `builder-en.pdf`, `23` pages, 0 front warning pages):** `go0-start` (Sheet 1), `go0-corner` (Sheet 2), `go1-layout` (Sheet 3), `go1-split` (Sheet 4), `go1-stage2` (Sheet 5), `go1-check` (Sheet 6), `go2-runs` (Sheet 8), `go4-boxes` (Sheet 12), `go4-bundle` (Sheet 13), `go4-cables` (Sheet 14), `go4-check` (Sheet 15), `go6-check` (Sheet 20), `go7-devices` (Sheet 21), `go8-decisions` (Sheet 22), `go8-takeoff` (Sheet 23); **removed:** front warning boxes (`CHANGE_BOX.en`, `STOP_BOX.en`) and `go4-north`.
  - **Guided Plan (`diy-en.html`, `diy-en.pdf`, `24` pages, 0 front warning pages):** `g-go0-floor` (Sheet 2), `g-go1-panel` (Sheet 3), `g-go1-split` (Sheet 4), `g-go1-stage2` (Sheet 5), `g-go3-plan` (Sheet 8), `g-go3-runs` (Sheet 11), `g-go4-plan` (Sheet 12), `g-go4-counter` (Sheet 13), `g-go4-boxes` (Sheet 14), `g-go4-runs` (Sheet 15), `g-go6-check` (Sheet 19), `g-go7-devices` (Sheet 20), `g-go7-outlets` (Sheet 21), `g-go8-models` (Sheet 23); **removed:** front warning boxes (`CHANGE_BOX.en`, `STOP_BOX.en`) and `g-go4-north`.
  - **Interactive Plan (`plans/kitchen-electrical/index.html`):** Rebuilt without the top English red change-alert box, with updated `goes.js`, `guided.js`, `interactive.js`, and embedded `#ke-issued` (`content/data/kitchen-electrical-plan-data.json`), plus updated Gate 12 English visual baselines.
  - **English Packets (`plans/kitchen-electrical/packets/`):** Rebuilt `packets.json` (`23` Builder pp + `24` Guided pp = `47` pp total, `index-en.pdf` `1` page), `index-en.{html,pdf}`, `k-0-en..k-8-en.{html,pdf}`, and `g-0-en..g-8-en.{html,pdf}`.

| Artifact | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 23 | 2199459 | `9fc577932e90d94a` |
| `diy-en.pdf` | 24 | 2448132 | `b448340b88d65c78` |
| `packets/index-en.pdf` | 1 | 207450 | `15c9e15ec6c5475f` |
| `packets/k-0-en.pdf` | 2 | 474221 | `5793c3df47b78379` |
| `packets/k-1-en.pdf` | 4 | 604040 | `790c78e4bf81e5b2` |
| `packets/k-2-en.pdf` | 2 | 442835 | `73a3034128596d3b` |
| `packets/k-3-en.pdf` | 3 | 578019 | `a9b8d41fbaaa1315` |
| `packets/k-4-en.pdf` | 4 | 578776 | `7d0e0772df260d8e` |
| `packets/k-5-en.pdf` | 4 | 704216 | `a373f01a082941f2` |
| `packets/k-6-en.pdf` | 1 | 253921 | `a922525264c0e9a9` |
| `packets/k-7-en.pdf` | 1 | 280726 | `9c5668c50a5ad2e2` |
| `packets/k-8-en.pdf` | 2 | 306427 | `7bdd2f75f1c7ccfa` |
| `packets/g-0-en.pdf` | 2 | 690060 | `11ffa9f03459edf6` |
| `packets/g-1-en.pdf` | 3 | 622251 | `3b2501de5cfa728a` |
| `packets/g-2-en.pdf` | 2 | 718258 | `3b08fd123eca7604` |
| `packets/g-3-en.pdf` | 4 | 790067 | `778780cedc41d89b` |
| `packets/g-4-en.pdf` | 4 | 958276 | `3c9ec33bf7c263e1` |
| `packets/g-5-en.pdf` | 3 | 731891 | `61a14ae34d668ead` |
| `packets/g-6-en.pdf` | 1 | 433131 | `01d1b08b104132f1` |
| `packets/g-7-en.pdf` | 3 | 680249 | `69a5babe0c858170` |
| `packets/g-8-en.pdf` | 2 | 416461 | `6ee65ee643ac2d7d` |

## 2026-12-16 · `Rev R15` fix round: the cross-family review's seven blocking findings

- Hold strip removed (no hold left; Part 0 says only "One or two spare conduits: not yet decided. Light positions are a draft, not fixed").
- Kitchen Light Box: one name, 4-11/16″ × 2-1/8″ metal, six 14/2 spliced live now; retired conduit boxes A and D gone from Guided Parts 5 and 8; spare boxes and EMT per R15.
- Interactive Part 2: circuits 1 and 3 run 24″ to 34″ in every language.
- One pass in Part 6 and Guided Part 7 (no "nothing connected", no late landing of breakers).
- West 1 adjustable box or tile ring in every supplies list and box table; W2-N rules on the Interactive Part 4.1 card.
- Guided Part 3: sink centre 91 1/2″, under-sink box 78 1/2″ to 80″ (aim 79″) from the delivered cabinet or the vendor's final drawing, no disposal; ES figure matches EN.
- Label collisions fixed (14/2 wire label, the West 2 blocking note, R4, R5 and the DRAFT callout, the Spanish plate card); "centrado" and the 1-3/8″ bore in Spanish; Spanish panel term "Subtablero"; blank overflow pages removed; plan data to R15 (revision, circuit 12 rows, JB-BATH fill, playbook, connectors, W1 box).

## 2026-12-16 · `Rev R15`: the whole unit wired and connected in one pass

Source: `electrical/SPEC.md` section "Rev R15 change, 2026-12-16: the whole unit is wired and connected in one pass" (Tisa: "this is the greenlight to wire everything up"). The plan revision goes to R15 to match that governing revision.

- **One pass:** the two-stage story is gone from Part 0, the Part 1 sheets (Builder go1-*, Guided g-go1-*), the breaker directory and schedule, the DECIDED row (now "One pass"), the WALL_CHECKS Subpanel and Attic rows, the FIELD rows, the parts list and the plan data notes. Circuits 1 to 8 and 11 to 14 and the room-light feeds are pulled, landed and connected now.
- **Dining Subpanel:** 80 A feeder into the south-side knockout through a centred 1-3/8″ bore in the south stud; Conduits A and D and their boxes are not installed; spare Conduit B (top centre) and optional Conduit C, each to its own covered 6 × 6 × 4″ box; "One or two spare conduits: not yet decided" printed; 11 to 14 leave the top north half as four cables through two top-plate holes, two per hole. Front, back and attic drawings redrawn.
- **Attic boxes:** the Kitchen Light Box (4-11/16″ × 2-1/8″) splices the four room-light feeds now; 11 to 14 splice in JB-COMMON, JB-BATH and JB-LAUNDRY now.
- **Change box** (STOP style, EN and ES) at the top of the Builder and Guided plans and in the Interactive plan. The two STOP boxes stay; their feeder line now names the south-stud bore.
- **Not changed (conflict for root):** circuits 1 and 3 still leave the lower NORTH side, per Tisa's 2026-12-14 words in CURRENT-DECISIONS; the R15 knockout table says the north side is closed and lists 1, 2A, 3, 4, 5 at the bottom.
- Gate 12 visual baselines for kitchen-electrical updated after looking at the captures (the change box moves the page down).
- Checks: fast_preflight ok; interactive 14/14; airlock 16/16; figure check: no new findings against main; packets: 74 existing problems plus 32 from the new change-box front page (the same kind as the existing STOP-box pages).

| Artifact | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| builder-en.pdf | 27 | 1993505 | 58c20603e9f97fee |
| builder-es.pdf | 29 | 2050223 | 3bc561211c8722c3 |
| diy-en.pdf | 28 | 2392509 | 7e4e50005cc87963 |
| diy-es.pdf | 28 | 2432528 | 4d82befc79b2e33c |

## 2026-12-16 · `Rev R14.4`: the 16 Dec decisions drawn into the Builder, Guided and Interactive plans

- **Order of work for the lights (corrects the entry below):** before the north wall closes, only the entry dimmer box and its three cables go in (cable 2 and the two dimmer legs, coiled in the attic), plus cable 1 to the attic light box. No ceiling hole, no pendant box and no bracing before the ceiling drywall and the cabinets. The line below that says "P1's braced box … before close-in" is superseded.
- **Lights are a DRAFT:** R1–R5 and P1 are drawn at their draft spots with their ranges; every Part 5 sheet carries the DRAFT heading and the "Draft · Owner review" stamp in every language. P1's fixture and hang height are printed as open.
- **Counter outlets:** E1, E2, S1, S2 at 42″; W1 and W2 at 39-1/2″, under the stone ledge (plan data, FIELD rows, every drawing).
- **West 2 on the north wall (W2-N):** centre 5-3/4″ east of the bare west wall studs (5-1/2″ to 6-1/2″, never more; about 4-1/8″ to 5-1/8″ from the finished stone face), on new 2× blocking, never on the corner post; reach check 23-1/2″ or less (code maximum 24″). A new Builder sheet `go4-north` and a new Guided sheet `g-go4-north` draw it; packets K-4 and G-4 carry them.
- **Sink run (cabinet changes 2026-12-15/16):** corner base 0–36″, 15″ base 36–51″, dishwasher 51–75″, 33″ sink base 75–108″. The sink centre 91-1/2″ is derived and follows the cabinet order; it is printed that way. The under-sink 2-gang box sits at 78 1/2″ to 80″ (aim 79″), set with the plumber. No disposal: circuit 5 and the right outlet stay for a tenant.
- **STOP boxes:** kept. Their "drawings still show …" lines now say the drawings show the change; the West 2 bullet carries the corrected bare-stud window.
- **Spanish:** generated editions through `guided-words-es.js`; `builder-es.html` rebuilt sheet by sheet from the English Builder with a translation memory taken from the R14.3 pair, plus new Spanish for every new line.
- **Not changed here:** the two-stage hold and feeder text (Part 0, Part 1, the "Two stages" decision row); the wiki room pages outside this plan.


## 2026-12-16 · STOP page 2: kitchen ceiling lights (5 recessed + sink pendant)

- **Owner record 2026-12-16:** "Kitchen 5-Can Recessed + Sink Pendant Plan", plus the greenlight E-06. Tisa, 2026-12-16: "we will run the lights after the cabinets are in".
  - The main light, the 2 flush mounts and the 87″ pendant are replaced by R1–R5: 4″ canless IC airtight JA8 downlights on Dimmer 1.
  - P1 goes at 91-1/2″ W, 13″ N on Dimmer 2.
  - The lights run after the cabinets, except the entry-box cables and P1's braced box, which go in before close-in.
- **A second STOP/ALTO box** follows the outlet box in `render-editions.cjs` and `builder-es.html`, on its own page.
- **Electrician check** (Claude Opus subagent): 5 must-fix items, all applied.
  - R1's range narrowed to 83–86″ W, for the hood lip.
  - R4 at 36–40″ N, taped from P1.
  - R2 three-cable splice box.
  - Pre-close-in items.
  - Finished-face datum.
- **Gemini cross-family review:** pass 1 found 2 blocking items (the R2 4″ square box at least 1-1/2″ deep, and ES "vuelta de cable"), both applied. Pass 2 receipt is in `04 Reviews/`.
- **Records:** `electrical/SPEC.md` circuit 8 and `continuity/CURRENT-DECISIONS.md`.
- **Still to do:** the Part 5 drawings and data (L1-MAIN, T1-T2-T3) are not redrawn yet.

## 2026-12-16 · `Rev R14.3` + 16 Dec STOP box: counter outlets lowered, West 2 to the north wall

- **Owner ruling (locked 2026-12-16):** the owner record for the Kitchen 9-in stone ledge. Tisa, 2026-12-16: "the two west wall outlets how they need to be lowered".
  - W1 and the new W2-N go to a box center of 39-1/2″ AFF `+t`.
  - W2 leaves the west wall. It goes on the North partition wall, 6″ east of the finished west wall face: 5-1/2″ to 6″, never more, so the code reach of 24″ or less holds.
  - E1, E2, S1 and S2 go to 42″.
- **Done as a crew STOP box**, the same pattern as 14 Dec. It is the `STOP_BOX` constant in `render-editions.cjs`; the hand-made `builder-es.html` carries the same ES box.
  - It prints on its own first page, so every packet sheet stays whole.
  - Every height gives the finished floor and the bare subfloor, assuming a 3/4″ floor.
  - It also carries the range-wall stone-ledge blocking and cleat rules:
    - the W1 bay blocking starts at 41″;
    - cables pass behind the blocking, at least 1-1/4″ from the stud faces;
    - nail plates sit below the blocking.
- **Checks:**
  - electrician check (Claude Opus subagent): 3 must-fix items, all applied;
  - Gemini cross-family review: pass 1 found 4 blocking items, all applied, and pass 2 is filed in `04 Reviews/`;
  - `fast_preflight` ok;
  - `test_kitchen_electrical_interactive` 14/14;
  - `test_kitchen_electrical_public_airlock` 16/16;
  - `build_plan_packets.py`: only the existing STOP-box page-1 and index-2-page warnings remain.
- **Still to do (redraw):**
  - plan data `kitchen_devices` `aff_in` and W2 position, and the stale west bore band of 50;
  - every drawing and table that shows 44″ or W2 on the west wall;
  - the Interactive page has no STOP box, the same as 14 Dec.
  - The Dining Subpanel single-pass greenlight of 16 Dec is folded in by `Rev R15` (entry above).
- Records: `electrical/SPEC.md`, `continuity/CURRENT-DECISIONS.md`, and the change note `to-triage/2026-12-16_1425_agent_CHANGE-NOTE_Kitchen-Counter-Outlets-Lowered-STOP-Box.md`.

| Artifact | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 25 | 2,257,953 | `67353fa40f7fa610` |
| `builder-es.pdf` | 26 | 2,298,123 | `5caca69bc0459d01` |
| `diy-en.pdf` | 25 | 2,550,913 | `84b8e9c5a39d9831` |
| `diy-es.pdf` | 25 | 2,658,951 | `3dd85e08517700c1` |
| `packets/k-4-en.pdf` | 5 | 674,968 | `a4924600c62ffbb1` |
| `packets/k-4-es.pdf` | 5 | 687,144 | `985bb0bfc6b80f51` |
| `packets/g-4-en.pdf` | 5 | 1,061,528 | `c61126f286b277de` |
| `packets/g-4-es.pdf` | 5 | 1,074,411 | `88089175c325557a` |

## 2026-12-14 11:58 UTC · `Rev R14.3` follow-up: top future conduits B/C/D & bottom-north Conduit A

- **Owner clarification applied (Tisa, 2026-12-14)**:
  - **Conduit A (`1″ EMT`, Phase 2 — rest of building, circuits 11–14 later)**: moved off the upper north side to a **bottom knockout at the north end** of the subpanel, in its **own knockout** (not shared with existing bottom branch cables), routed by the electrician to `JB-CONDUIT-A` (`Box A` in Guided/Interactive). Removed every prior "upper north side / turns up outside D" reference across Builder, Guided, Interactive, and Spanish (`Part 0`, `1A/1B/1C/1D`, `Part 6`).
  - **Future top conduits B, C, D**: added as dashed EMT exiting the **top** of the subpanel in both Part 1B drawings (`panelRomexSvg()` front and mirrored `panelBackSvg()` kitchen-side back, with north = left in back view) as well as Part 1C (`atticRow()`), Guided, Interactive, and Spanish — clear of `HVAC`, `8 · Lights`, and `2B · 6 · 7` with zero overlaps.
  - **Purpose labels on every drawing**:
    - EN: `A · 1″ EMT · Phase 2 (rest of building) · bottom`, `B · 1-1/4″ EMT · future range`, `C · 1-1/4″ EMT · spare`, `D · 1″ EMT · spare`
    - ES: `A · EMT 1″ · Fase 2 (resto del edificio) · abajo`, `B · EMT 1-1/4″ · estufa futura`, `C · EMT 1-1/4″ · reserva`, `D · EMT 1″ · reserva`
- **Verification**:
  - `build_kitchen_electrical_pdfs.py --check-figures`: `0` overlaps, `0` struck borders, `0` outside labels on all 12 edited Part 1B/1C figures across EN & ES Builder and Guided; visual inspection of Playwright PNGs of `go1-split`, `go1-stage2` (EN & ES), `g-go1-split`, `g-go1-stage2` (EN & ES), and Interactive `1.2`/`1.3` (EN & ES).
  - `tests/test_kitchen_electrical_interactive.py`: `14/14 PASS`; `UNIT4_PUBLISH=1 tests/test_kitchen_electrical_public_airlock.py`: `16/16 PASS`.

| R14.3 Artifact (follow-up) | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 25 | 1,801,786 | `8c90a847313c9dc1` |
| `builder-es.pdf` | 26 | 1,836,648 | `8ec861cd97b8bc02` |
| `diy-en.pdf` | 25 | 2,294,324 | `6ba070d49127d020` |
| `diy-es.pdf` | 25 | 2,393,499 | `c9e2424e2c7beb9d` |
| `packets/k-1-en.pdf` | 4 | 673,492 | `b3cac077807586e7` |
| `packets/k-1-es.pdf` | 4 | 688,460 | `a531e537eba1d893` |
| `packets/g-1-en.pdf` | 3 | 684,575 | `6dc6e3986f769785` |
| `packets/g-1-es.pdf` | 3 | 699,228 | `323cbd021b9370ff` |
| `index.html` | 1 | 62,972 | `f3d13a818089b7da` |

## 2026-12-14 11:11 UTC · `Rev R14.3` Subpanel redraw, kitchen-back view, and Mexican Spanish sync

- **Settled owner decisions applied (2026-12-14, `continuity/CURRENT-DECISIONS.md`)**:
  1. **Circuits 1 & 3 north-side exits**: leave the Dining Subpanel's **NORTH** side (`RIGHT` facing the panel door from dining = `LEFT` seen from the kitchen / back of the panel). Every subpanel drawing labels `SOUTH` and `NORTH` and adds `(from the kitchen: north = left)` (ES: `(desde la cocina: norte = izq.)`).
  2. **80 A feeder south-side entry**: `1″ EMT` comes high through the **SOUTH exterior wall** directly into a **SOUTH-SIDE knockout** (never from north; no longer bottom). Electrician confirms clearance from `2A/4/5` south-side connectors and HVAC conduit, lug bending space, and exterior seal/flashing.
  3. **Bottom knockouts no longer reserved**: branch cables already run out the bottom stay, each in a listed connector.
  4. **Flanking doorframe studs & recessed blocking**: removed every `"weight-bearing flanking studs"` wording and `CBC 2308.5.10` 40% bearing-stud drilling limit for this bay. The two flanking studs are the old doorframe and are **not structural**; everything between them is **recessed blocking** that holds the panel. Cables may lie on the recessed blocking only if they sit at least **1-1/4″ behind the flanking stud faces**; never on a stud face; holes closer than 1-1/4″ get a 1/16″ steel nail plate.
  5. **Range circuit 6 settled**: standard 15 A AFCI breaker + 15 A GFCI outlet in the right base cabinet (removed from open owner choices).
- **New Part 1B drawing (`panelBackSvg()`)**: added the mirrored **BACK of the subpanel as seen from the kitchen** (`NORTH` on the left, `SOUTH` on the right) in Builder Part 1B (`go1-split`), Guided Part 1B (`g-go1-split`), and Interactive Step `1.2` (`EN` & `ES`), showing mirrored exits, flanking doorframe studs, recessed blocking setback rule, existing bottom cables staying, and the 80 A feeder entering the south side on the right.
- **Mexican Spanish full rebuild**: re-translated `builder-es.html` from the new `builder-en.html` into Mexican Spanish (`subtablero`, `pastilla`, `costado norte/sur`, `contacto`, `cubierta`, `barreno`, `placa de acero`, 23 sheets, exact SVG parity), added R14.3 phrases to `guided-words-es.js`, and rebuilt `diy-es.html`, `guided-words.js`, and `index.html`.
- **Red STOP box preserved verbatim**: kept the 2026-12-14 red STOP / ALTO correction box intact at the top of `builder-en.html`, `builder-es.html`, `diy-en.html`, `diy-es.html`, and their standalone packets.
- **Revision bumped `R14.2` -> `R14.3`** across printable Builder/Guided editions and packets; `#8` cable jacket badge restored on Part 1C (`go1-stage2` EN & ES).
- **Checks verified**:
  - `python3 tools/pre_push_gate.py`: **PASS (9/9 Tier 2 gates, 13/13 browser usability gates across desktop/mobile EN/ES light/dark, 44/44 readability/editorial tests, 0 warnings)**.
  - `tests/test_kitchen_electrical_interactive.py` (15/15 PASS) and `UNIT4_PUBLISH=1 tests/test_kitchen_electrical_public_airlock.py` (16/16 PASS across EN & ES).
  - Visual inspection of Playwright print-media PNGs of changed EN/ES sheets (`go1-split`, `go1-stage2`, `go2-boxes`, `g-go1-split`, `g-go2-holes`) + `--check-figures` confirmed 0 overlaps and 0 struck borders on all edited/new Part 1B/1C subpanel SVGs.
  - Note on `tools/build_plan_packets.py`: wrote all 38 packet HTMLs/PDFs + `index-{en,es}.html/.pdf` and updated `packets.json` with exact sheet tally (0 missing/duplicate); its PDF word-comparison check exits `1` only because the verbatim red STOP box in `prefix` prints on page 1 of every packet and pushes `index-{en,es}.pdf` to 2 pages (pre-existing behavior from commit `c772dbf`).

| R14.3 Artifact | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 25 | 2,201,143 | `09c2d4f5c336d12e` |
| `builder-es.pdf` | 26 | 2,241,667 | `52607d9809b911ef` |
| `diy-en.pdf` | 25 | 2,499,940 | `5f8d7d3b981ff3ab` |
| `diy-es.pdf` | 25 | 2,604,414 | `56f6a448370b8c48` |
| `packets/k-1-en.pdf` | 4 | 655,917 | `cb5b10d2c79ac1b0` |
| `packets/k-1-es.pdf` | 4 | 675,056 | `43d56ab37e86ef43` |
| `packets/g-1-en.pdf` | 3 | 675,801 | `af610260c42fe617` |
| `packets/g-1-es.pdf` | 3 | 687,148 | `ef0733da75b9c1be` |
| `packets/k-2-en.pdf` | 3 | 506,321 | `1f9bb53e4c3fe703` |
| `packets/k-2-es.pdf` | 4 | 518,535 | `d61e715ba8b6a8d6` |
| `packets/g-2-en.pdf` | 3 | 780,180 | `916dbd2c54a15bfe` |
| `packets/g-2-es.pdf` | 3 | 790,682 | `15c193c1204845e9` |
| `index.html` | 1 | 62,086 | `ef15dca577d3b8a4` |

## 2026-12-11 13:27 UTC · English Part 1 breaker directory for owner review

- The Builder, Guided and Interactive Part 1 directories use one shared circuit list in `goes.js`. It groups circuits 1–8 and 9–14, then gives spare circuits 15–20 one row. The list identifies the dual-function breakers on 3 and 14, the open GFCI decision on 6, and the standard breaker with GFCI outlets on 13.
- Interactive circuit numbers 1–14 still open the circuit detail. The separate knockout and conduit drawings and later wall circuit highlights remain available.
- Plain Chrome rebuilt full English editions and the two Part 1 packets. Packet HTML matches the full sheets. All other English full-edition HTML sheets, 43 Spanish files, and the Interactive Spanish data match the prior draft. Browser checks at 390 px and 1280 px and the print sheet audit passed.
- The English draft is ready for owner review. Spanish translation, the governing SMB route text update, and publication are pending.

| English PDF | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 23 | 2,058,246 | `e64eaa08d6a18fbd` |
| `diy-en.pdf` | 24 | 2,371,930 | `7dd4de2326262496` |
| `packets/k-1-en.pdf` | 4 | 512,201 | `aee2c9e5ae78f3ba` |
| `packets/g-1-en.pdf` | 3 | 554,165 | `5a0b1b3c8bfcf690` |

Rebuild the English HTML with `node plans/kitchen-electrical/render-editions.cjs` and refresh the Interactive data with `node plans/kitchen-electrical/render-interactive.cjs`. Print the English full editions and Part 1 packets from their HTML in Chrome with CSS page size and background graphics, browser headers off.

## 2026-12-11 12:17 UTC · English Parts 1 and 2 draft for owner review

- Part 1 is electrician only. Breaker spaces 3 (fridge) and 14 (laundry, later) carry the AFCI/GFCI asterisk. Space 6 stays open and unstarred. The printed Guided directory fills the working width.
- Facing the panel from Dining, circuits 1 and 3 use separate lower north/right exits. Circuit 1 drops outside the protected strip, crosses south on the 34″ AFF home-run row and rises to East 1. The separate East 1–East 2 cable stays at box height (44″ suggested). Circuit 3 uses its 24″ row.
- Conduit A (1″ EMT) leaves upper north/right and turns up outside the other routes to its own attic box. B, C and D leave the top. The electrician verifies the factory knockouts, fittings and framing clearances before drilling. The 80 A feeder entry remains on hold. Keep bottom knockouts closed and leave the back intact.
- The latest English Part 3 keeps the wall drawings in place of the sink-wall photo. The English Part 6 check reflects the new panel exits. Plain Chrome printed both full English editions and the Guided and Builder packets for Parts 1, 2, 3 and 6.
- Verified Parts 1 and 2 in Interactive at 390 px and 1280 px. The revised packet sheets match the full HTML section bytes and the packet page counts. The print sheet audit reported zero findings. The 43 Spanish files and the Spanish Interactive words snapshot match the prior revision.
- Owner review precedes the Spanish translation and release. The current SMB governing route text still needs its coordinated update. The archived Dec 8 PDFs in `wiki-pdfs/` are not the current catalog targets.

| English PDF | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 23 | 2,091,099 | `38b4ac71e53da413` |
| `diy-en.pdf` | 24 | 2,372,718 | `2249e899d65e3a5b` |
| `packets/g-1-en.pdf` | 3 | 566,052 | `3b9ae5447bbe6db5` |
| `packets/k-1-en.pdf` | 4 | 551,098 | `84d9a689845fee98` |
| `packets/g-2-en.pdf` | 2 | 677,461 | `fd379bbc4859ed89` |
| `packets/k-2-en.pdf` | 2 | 436,207 | `5eb7b22630c4d257` |
| `packets/g-3-en.pdf` | 4 | 763,533 | `44e8bd07e08e9703` |
| `packets/k-3-en.pdf` | 3 | 574,533 | `66cec16cf10cf7e8` |
| `packets/g-6-en.pdf` | 1 | 406,916 | `e74ba31e58aac990` |
| `packets/k-6-en.pdf` | 1 | 248,764 | `1adc9b394b417e35` |

## 2026-12-11 11:48 UTC · English Part 3 sink-wall revision for owner review

- The English Builder Plan retains the sink-wall elevation and engineering diagrams. Its framing photo was removed from sheet 10.
- The English Guided Plan uses the existing box-placement elevation beside the framing landmarks on sheet 8. The English Interactive Plan retains its existing drawings in steps 3.1 and 3.2.
- All 43 Spanish source and output files, shared photo assets and the generated Interactive index match the prior revision byte for byte. Other English full-edition HTML sheets match the prior revision byte for byte.
- Printed and visually checked the affected pages in both full editions and both standalone packets. Verified both Interactive steps at 390×844 in English and Spanish, with zero horizontal overflow. The English steps had no sink-wall photo. The Spanish steps retained their reference photo.
- Print sheet audit found zero issues. All 22 Kitchen Electrical Interactive and plan-packet tests passed.
- Owner review and approval of the English change are pending. English PDFs were rebuilt from their HTML in plain Chrome. The previous check results below are historical.

| English PDF | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `builder-en.pdf` | 23 | 2,132,607 | `2e8e4dbf0d48c4e3` |
| `diy-en.pdf` | 24 | 2,255,236 | `7657d5eb8c9c0be1` |
| `packets/k-3-en.pdf` | 3 | 578,476 | `39d5a2634e211263` |
| `packets/g-3-en.pdf` | 4 | 767,836 | `c8528488a442b263` |

## Status
- **State**: Published-ready (`EN` + `ES` full plans, coverless standalone Parts `0..8`, Interactive Plan `EN`/`ES` parity, and wiki JSON/DOM catalogs synced on linear branch `feat/kitchen-electrical-r14-2-20261210` directly on top of `origin/main` `75f41eb`).
- **Owner rulings applied (`2026-12-10`)**:
  1. **Corner-stud drilling section excised everywhere** (moved to standalone Corner-Stud Drilling Manual): removed `Drill the SE corner` (`guided.js`), `go3-corner` sheet & `CORNER_STEPS` (`goes.js`), and `3.2 Through the corner` / `Can the corner be drilled?` gate (`interactive.js`).
  2. **Part 3: Sink Wall visual-manual overhaul**: minimal-word visual manual showing rear cover-wall cavity stapling to the **back** of the new `3 1/2"` wood studs (`0` holes, off dead sheet-metal flues, `~20"` pipe identified first, cavity fire-blocked top & bottom), solid-stud hole sizing chart (`1` cable `3/4"`, `2` cables `7/8"–1"`, `3` cables max `1"`), **compact impact driver** (or right-angle drill) + **`1/4"` hex stubby auger bits** (`4 1/2"–6"`) vs `7/16"` fat shanks & flat spade bits, hammer-on pronged `1/16"` steel nail plates, and top-plate/fireblock caulk rule (sideways stud holes stay uncaulked).
  3. **Real Unit 4 camera site photos, OEM hardware photos & wayfinding**: self-contained `photos.js` embeds real Unit 4 Sink Wall (`6104`) and Range Wall framing photos with callouts, OEM/tool photos (compact impact driver, flat spade bit exclusion, caulk gun, Wago `221` lever connector, `20 A` TR GFCI, Southwire wall/ceiling boxes, InSinkErator air-switch kit), and job-order progress strips across Guided Parts `0..8`.
  4. **Subpanel & Parts 1/2/4/5/7/8 rules preserved**: `Part 1: Subpanel (Electrician Only)` (crew skips Part 1 and leaves `36"` coils), side-knockout Romex exits with snap-on plastic connectors, bottom reserved for `80 A` feeder conduit (on hold), `44"` straight Part 2 run, `14/2` vs `12/2` + empty future `240 V` conduit on Part 4, metal attic light box (`size TBD`) + `4` ceiling light boxes (`1` main + `2` south flush mounts + `87"` sink pendant) on Part 5, and obsolete Dec 8 `#keUpdateLine` hidden.

## Primary Edition Hashes & Page Counts
| Edition | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `diy-en.pdf` | 24 | 839,543 | `15b4fe4c9dde67b6` |
| `diy-es.pdf` | 24 | 837,154 | `d69501a9c11003c5` |
| `builder-en.pdf` | 23 | 339,347 | `e96fa0bc07fd8df1` |
| `builder-es.pdf` | 23 | 341,463 | `b033a8aba1ee3453` |
| `packets/g-3-en.pdf` | 4 | 278,404 | `ac380e38ba214b11` |
| `packets/g-3-es.pdf` | 4 | 278,702 | `229365edb7acd6c1` |
| `packets/k-3-en.pdf` | 3 | 89,105 | `b3b6e9f6d6f248c5` |
| `packets/k-3-es.pdf` | 3 | 90,258 | `c29a408785187130` |
| `index.html` | 1 | 60,332 | `40ed788786d9f432` |

## 390×844 Mobile Page-Usefulness Audit (Verified in Chromium)
- **Horizontal overflow (`scrollWidth - innerWidth`)**: `0 px` across all `9` Interactive parts (`EN` & `ES`) and all `9` standalone Guided packets (`g-0..8`).
- **Console / page errors**: `0`.
- **Interactive Plan (`390×844`, all `<details>` collapsed by default)**:
  - `Part 0 (Start)`: `2.05` screens · `157` words
  - `Part 1 (Subpanel · Electrician Only)`: `2.87–3.57` screens · `242–341` words
  - `Part 2 (Fridge Wall)`: `2.36–3.25` screens · `193–277` words
  - `Part 3 (South / Sink Wall)`: `3.1` = `4.07` screens (`362` words, 4 live box sliders + counter check + site photo drawer + 2 open owner cards); `3.2` = `3.37` screens (`353` words, `30"` route slider + live 1-stud hole checker + hardware & site photo drawers)
  - `Part 4 (West Range Wall)`: `2.53–3.47` screens · `189–303` words
  - `Part 5 (Kitchen Lights)`: `1.18` screens · `73` words (4 Guided section drawers)
  - `Part 6 (Before Closing Walls)`: `2.03` screens · `215` words
  - `Part 7 (Devices)`: `2.00` screens · `215` words
  - `Part 8 (Decisions & Supplies)`: `2.73` screens · `329` words

## Mechanical Checks Executed (`PASS`)
- `tools/check_print_sheets.py builder-en.html builder-es.html diy-en.html diy-es.html` -> `0 findings`
- `UNIT4_PUBLISH=1 tests.test_kitchen_electrical_public_airlock` -> `16/16 OK`
- `tests.test_kitchen_electrical_interactive.InteractiveChecksNodeTests` + `390×844` Chromium browser suite -> `OK`
- `tests.test_plan_packets` (`kitchen-electrical` EN+ES byte-for-byte + page count + airlock) -> `OK`
- `tools/fast_preflight.py` (`42` JS files) -> `ok: true`
- `tools/check_interactive_plan_completeness.py` -> `0 warnings`
- `tools/build.py --check` -> `index.html is up to date`

## 2026-12-10 · Rev R14.2 Full Visual Audit & Dual-Section Publish (`#electrical` + `#kitchen`)
- Fixed all Guided, Builder, and Interactive SVG label collisions, Sheet 9 `splitPicture` side-KO exit (bottom closed for 80 A feeder), Interactive Part 5 `lightsArt()` diagram + step cards, visible Sink/Range framing photos, sibling drag-handle labels, and `10 Dec 2026` / `10 dic 2026` issue dates across all 42 EN/ES PDFs.
- Published Interactive Plan R14.2, Full Guided Plan (24 pp) + Parts 0–8, Full Builder Plan (23 pp) + Parts 0–8, and standalone `Drilling Corner Studs for Romex Cables` Visual Field Manual (3 pp, EN/ES + HTML sources) at the top of both `#electrical` and `#kitchen` (`plansFirst: true`).
