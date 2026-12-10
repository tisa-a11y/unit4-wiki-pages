# SAVE POINT · Whole-unit electrical R13 (rooms outside the kitchen) · 10 Dec 2026

- **Location:** `tisa-a11y/unit4-wiki-pages`, `plans/whole-unit-electrical/`, branch `root/whole-unit-electrical-r13` (PR 42).
- **Status:** Not a cut, order or install release. Fix passes 1 and 2 done (10 Dec, §11 and §12), staged for the owner's review on branch `root/whole-unit-electrical-r13`; not merged, not published. English only. **The Spanish files are stale:** `builder-es.*` here is still R12, and Bathroom R6 `builder-es.*` predates this pass; Spanish is made at the owner's publish go.
- **Replaces:** R12 Builder sheets E-01 to E-06A (16 sheets, Dec 7: rooms on #10 and #17, furnace on 15 and 16, the retired kitchen attic boxes, no Stage 2 route). The R12 Spanish Builder (`builder-es.html/.pdf`) is left in place, untouched and stale, until the Spanish edition is made.
- **Covers:** breakers 8 (room lights) and 11 to 14 (living and bedroom, dining and hallway, bathroom, laundry), Stage 2: every room run goes now to its own metal attic ceiling box, capped; nothing for 11 to 14 connects to the Dining Subpanel now. The kitchen and the Dining Subpanel layout stay in Kitchen electrical R14.2, Part 1 (PR 47, not yet merged; same paths), not redrawn here.

## 1. Files

| File | What | Pages | SHA-256 (first 16) |
|---|---|---|---|
| `src/build_r13.py` | generator: facts, words and drawings for both editions | — | `84a4403fc4e850d4` |
| `src/guided.css`, `src/builder.css` | styles, taken from Kitchen electrical R14.1 | — | — |
| `diy-en.html` / `diy-en.pdf` | Guided Plan (crew), Parts 0 to 7 plus the owner list | 23 | `bf180b01cb40b840` / `e75e17efe807d5fc` |
| `builder-en.html` / `builder-en.pdf` | Builder Plan, Parts 0 to 8 plus open decisions | 10 | `f2d95159226dba64` / `e99ce69b1ede3409` |
| `index.html`, `whole-unit-elec-guide.js` | replaced Interactive page: red notice points rooms to R13 and subpanel to R14.1 Part 1; Print PDF and Cmd+P print the active part in the on-screen language with localized whole-plan PDF links | — | — |

The print button (`#u4hPdfBtn`) and browser print (`Cmd+P`) on the whole-unit page print the part currently on screen, in the language currently on screen (`EN`, `ES`, or `RU`), without interactive controls, and include a localized whole-plan PDF link bar (`./diy-en.pdf`, `./builder-en.pdf`, and Kitchen R14 Part 1 `g-1-{en,es}.pdf` / `k-1-{en,es}.pdf`); the R9 master-sheet button is gone from this page and from `plans/dining-subpanel/` (which keeps Kitchen R14 Part 1). In `plans/vendor/u4-plan-nav.js` only the `whole-unit-electrical` print entry changed.

## 2. Locked (from the electrical SPEC and CURRENT-DECISIONS)

- 11 ROOMS-A, 20 A AFCI: living 3 (LS-W, LS-E, LN-1) and bedroom 3 (B1, B2, B3); 12 ROOMS-B, 20 A AFCI: dining 3 (O-1, O-2, O-3) and H1 on the hallway wall opposite the bathroom; 13 BATH, 20 A BR120 with GFCI outlets: bathroom devices only; 14 LAUN, 20 A AFCI/GFCI: the WashTower outlet at 18″, back of the closet, east wall; 8 lights, all but the bathroom and laundry closet, room feeds join 8 at the light box above the panel later.
- Stage 2 now: Romex to JB-COMMON (11 and 12), JB-BATH (13), JB-LAUNDRY (14), capped and labelled. Later (Builder Part 8 only): Romex to JB-CONDUIT-A, #12 THHN and one green ground down conduit A.
- Attic boxes metal and bonded: JB-COMMON and JB-BATH 4-11/16″ square by 2-1/8″; JB-LAUNDRY 4″ square from the owner's stock. Fills: JB-COMMON 32 5/8 of 42, JB-BATH 22 1/2 of 42 (four cables), JB-LAUNDRY 13 1/2 of 30 1/4, JB-CONDUIT-A 41 1/16 of 71 1/2, light box 29 of 42.
- Room outlets horizontal, old-work plastic boxes of 20 cu in or more, centred 2″ above the baseboard top in the 4″ band (modeled 9 1/2″ to 13 1/2″); B3 in the existing baseboard opening; no box in the pocket-door wall; no outlet on the panel wall.
- Attic guard strips 1×2 within 6 ft of the hatch, the walkway and box approaches; flat for one cable, on edge where cables cross; screwed to joists only.

## 3. OPEN (printed with options; none blocks the rough-in)

Owner (each with its recommendation, as on Builder sheet 10 and the Guided owner page): (1) room lights: switch type per room, hallway one or two switches, fittings; recommended plain dimmers in dining, living and bedroom, two plain hallway switches as now (a vacancy switch there needs a two-location model), fittings with the room design. (2) breaker 10 owner; recommended the HVAC contractor. (3) bedroom closet low-voltage cable: what it serves; recommended a labelled spare for now. (4) toilet outlet (T1) plate: A horizontal at 13″ (15/16″ clear of the bead) or B vertical at 14″ (1 1/16″); recommended A. (5) the old switch-height box on the hallway wall facing the bathroom; recommended leave as found until (1) is decided. (6) a fourth outlet in a room only if the electrician says a wall needs one; recommended three per room. WashTower nameplate: settled from the LG spec sheet, checked by the electrician at delivery.
Field (crew, inside printed limits): each of the ten outlet stations (OPEN ____″, start points printed); access per wall box in closed plaster (attic drill-down with fire-caulked top plate, or local opening with patch); each attic box spot along the cable line.

## 4. Sources read

- P `continuity/`: front door and documentation map, `CURRENT-DECISIONS.md`; P `electrical/SPEC.md`; room SPECs `bathroom`, `laundry`, `hallway`, `living-dining`, `bedroom`, `attic`, `hvac`.
- Repo: `docs/FRONTEND-STYLE-GUIDE.md` (§ orthogonal routes, 390 px labels), `docs/BACKEND-ARCHITECTURE.md`, `AGENTS.md`, `CLAUDE.md`, `HANDOFF-r13.md`, Bathroom R6 (`plans/bathroom-electrical/`).
- Manuals (`documents/manuals/`, P `manuals/`): Eaton BRP20L125G and BR AFCI/DF, LG WKG101HVA builder spec sheet and install manual, Lutron MS-VPS2 spec sheet and submittal 369666, Leviton GFTR2, Panasonic FV-0511VQC1, AllModern W009505111, Southwire MSBFAN, Wago 221.
- Reviews: Gemini build review (pass 1); Antigravity records and reader reviews of `75a5f1a` (pass 2).

## 5. Spec conflicts found (the electrical SPEC wins; P files not edited)

- `bathroom/SPEC.md` and `hallway/SPEC.md` still put H1 on 13 (bathroom wall, Face L, in the baseboard) with a 5× 12/2 JB-BATH fill.
- `living-dining/SPEC.md` (#10 living and bedroom, #17 dining, hallway on #13) and `bedroom/SPEC.md` (#10; B1, B2 at 11 1/2″) carry the Dec 7 numbering.
- The electrical SPEC lists JB-BATH at 27.6 cu in, which matches five 12/2 (the old H1 count); four cables come to 22 1/2. Kitchen R14.1 Builder sheet 5 prints 27 5/8.
- The room survey model puts bedroom Wall A east of the closet at 99 1/2″; the bedroom SPEC measures 122 1/8″ from the closet-niche opening. B1 and B2 are printed as 14 1/16″ in from each end, taped on site.
- The bathroom plan's names B20-L and B20-R are reversed for a person facing the west wall: measuring north from the SW door casing edge (matching Bathroom electrical plan R6 BE-02), B20-R (7 1/2″) is on your left nearer the door, V1 is at 24 1/2″, and B20-L (38″) is on your right nearer the tub (`bathroom-plan-data.json` still carries older `local_bath_y_in` `44.5`/`71.0` figures from the north wall). Both R13 editions now use the BE-02 SW-door-casing stations and BSW → B20-R → B20-L sconce order.
- `hvac/SPEC.md` still gives breaker 10 to our crew (flagged in the electrical SPEC).

## 6. Still stale elsewhere (not edited here)

`documents/electrical` master sheets R9 and their `wiki-pdfs` copies; the e-* packets and `documents/electrical/packets/packets.json`; `content/data/whole-unit-electrical-master-data.json` (Dec 7 numbering, JB-KIT-WEST/SOUTH, H1 on 13, modeled JB spots); `plans/dining-subpanel/` (replaced notice only); `builder-es.*` R12 here; `content/packets.json` entry `whole-unit-electrical-master-r9`; the room SPECs listed above.

## 7. Checks (this save point)

- `python3 tools/check_print_sheets.py diy-en.html`: PASS (0). `builder-en.html`: 16 findings, all code section numbers read as decimals (CEC 210.12, 314.16 and the like); Builder code citations are required.
- `python3 tools/fast_preflight.py`: ok after `python3 tools/build.py`. Usability gate (scratch baselines): 13 of 13 PASS. Touched unit suites OK (one flaky swipe test passed on rerun). Interactive completeness: ok for bathroom, whole-unit, dining-subpanel.
- Every page of both PDFs rendered at 1400 px and read: `/private/tmp/claude-501/s/140628734046/scratchpad/ag/r13-png/`.
- Phone 390×844, Guided (screens · visible body words incl. drawing labels · controls), targets: part and step pages 2 screens and 220 words; decision, check and owner pages 1 1/2 screens and 260 words; 0 controls on every sheet; 0 px sideways overflow.
  Part 0: 1.41·178·0, 1.45·167·0, 1.16·108·0. Part 1: 1.76·172·0, call 1.19·234·0, 0.79·106·0, 0.98·127·0. Part 2: 1.75·153·0, call 1.06·208·0, 0.89·103·0. Part 3: 1.64·166·0, 1.05·131·0, 1.22·134·0, 0.92·106·0. Part 4: 1.47·140·0. Part 5: 1.53·157·0, 1.11·178·0. Part 6: 1.50·153·0, call 1.11·194·0, 0.73·95·0. Part 7: 1.21·234·0. Owner: 0.92·170·0. All within target (also within target including header/footer text).
- Author self-check (`plan-producer` review checklist, top — all PASS): crew-screen test met on every Guided part page (what, where from a named start, bring, check, and the on-site call with range, limits, start, who); Builder and Guided carry different jobs (Builder: schedule, code basis, placement tables, fills, takeoff, later hookup; Guided: steps, run pictures, Your call cards, check page, owner list); 390×844 counts above; printing: `#u4hPdfBtn` and `Cmd+P` on `plans/whole-unit-electrical/index.html` print the active part in the on-screen language (`EN`, `ES`, `RU`) without interactive controls and include localized links to the whole plan PDFs.

## 8. How to change

Edit `src/build_r13.py` (facts at the top, words in `guided()` and `builder()`), then from the repo root:
```sh
python3 plans/whole-unit-electrical/src/build_r13.py
cd plans/whole-unit-electrical
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=diy-en.pdf diy-en.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=builder-en.pdf builder-en.html
```
The HTML files are also plain static pages: a direct edit works, but the next generator run overwrites it.

## 9. Skills used

plan-producer 2026-12-09-r26 (+ review checklist), unit4-plan-producer 2026-12-09-r8, builder-drawings 2026-12-08-r9, trade-electrical 2026-12-08-r13 (+ circuit walkthrough method), unit4-electrical-specialist 2026-12-08-r11, sf-code-check 2026-12-08-r4, unit4-ux-ui-and-usability 2026-12-09-r7, verification-before-completion 2026-12-09-r10.

## 10. Review-start preview (owner)

- **Opened in front of the owner:** 2026-12-10 00:08 PST, Claude Code Browser pane on the MacBook (`preview_start`, pane shown), Guided Plan `diy-en.html`.
- **Phone link (tailnet only, Mac mini preview server `:8446`, same bytes as this branch at 15cc98f):**
  - Guided: https://mac-mini.tailcf4007.ts.net:8446/r13/plans/whole-unit-electrical/diy-en.html
  - Builder: https://mac-mini.tailcf4007.ts.net:8446/r13/plans/whole-unit-electrical/builder-en.html
  - Bathroom R6 Builder: https://mac-mini.tailcf4007.ts.net:8446/r13/plans/bathroom-electrical/builder-en.html
- **Note:** a first phone link sent at 2026-12-09 23:58 PST pointed at `index.html` (the replaced subpanel page); corrected to the Guided and Builder links above.
- **Final review started:** three Antigravity reviewers (records, build, reader), same candidate, at the same time.

## 11. Fix pass 1 (10 Dec 2026, Claude Opus 5.5 headless worker for the Unit 4 root seat)

**Inputs:** Gemini build review (FAIL, 24 blocking, 7 minor), every finding checked against the pages, the electrical SPEC, CURRENT-DECISIONS, the manuals in P (`Lutron-MS-OPS2-MS-VPS2-Vacancy-Switch-Spec-Sheet.pdf`, `LG-WKG101HVA-Builder-Spec-Sheet.pdf`) and the page rules. Records and reader reviews fold in at phase 2.

**What changed**
- Merged `origin/main` (26 commits); `index.html` regenerated with `tools/build.py`; the Electrical documents list is main's plus the two R13 PDFs.
- Kitchen links and tags: R14.1 to R14.2 (paths unchanged on `ag/kitchen-electrical-r14-2`).
- Room-SPEC re-check (§4 above, against the SPECs rewritten 9 Dec ~22:00): bathroom, hallway, living-dining and bedroom now carry 11/12/13 with H1 on 12; the electrical SPEC now gives JB-BATH 22.5. `hvac/SPEC.md` now gives the attic service light and GFCI outlet to the HVAC contractor (breaker 10 stays an open owner choice in CURRENT-DECISIONS). Still open: `bathroom/SPEC.md` sconce stations (44 1/2″/71″ from the north wall) and "vertical 13″" T1; the bedroom Wall A model vs taped length (B1/B2 stay 14 1/16″ from each end, taped).
- Later hookup connector counts fit their ports (JB-COMMON 221-413 per circuit hot and neutral, grounds on two jumpered 221-415; light box a second 221-415 per group; JB-CONDUIT-A 8× 221-412, two jumpered 221-415; JB-BATH, JB-LAUNDRY counts); neutrals grouped 11–14 at conduit A.
- Circuit 13 one value with Bathroom R6: six runs, 112 ft now; later run to JB-CONDUIT-A 32 ft in both.
- Hallway lights both ways (owner rule: both options get full instructions): A two switches, 14/3 through the attic, neutral in both boxes; B one switch. New Guided page (Part 5 step 3) and two figures. Room-light lengths computed per room (14/2 190 ft with A; 14/3 36 ft).
- T1: already roughed in; flush with 1 5/8″ furring + 1/2″ board; plate options A (horizontal, centre 13″, 15/16″ clear) and B (vertical, centre 14″, 1 1/16″ clear) drawn in a close-up, printed OPEN on both owner lists.
- B3: new 20 cu in old-work box in its old opening (no keep-the-box allowance). Old switch boxes replaced by 20 cu in old-work plastic boxes once their wires test dead.
- Fire caulk at every top-plate hole, three cables at most per hole; box sizes for V1, T1 (22 cu in), BSW (32 cu in); MS-VPS2H white lead to neutral (Lutron 369666); plain TR duplex for the WashTower (LG spec sheet loads); code basis 210.12(B), Title 24 §160.5(a), 210.52(D)/(H), 404.2(C), 406.9(C).
- Owner no-how-to rule applied: strip lengths and lever-connector use removed (R6 and R13).
- Bathroom R6 Builder (and its `documents/bathroom` and `wiki-pdfs` copies): plastic sconce boxes (SPEC: every new wall box plastic), grab-list additions, 221-413 count, chains closed (west 1 5/8″ return; south casings and return, split verify in field), MS-VPS2H neutral, T1 options, 406.9(C) label.
- Findings rejected, with reasons, are in the job report (`~/.local/share/u4-workers/r13-fix-1/report.md` §3): O-2/O-3 swap (pages were right), wall chains for field-decided stations, 30.3 vs 30 1/4, R6 URL (correct), 8″ conductor tail (owner rule), outlet spacing as an owner code deviation, a spare 221-412.

**Pages and checks**
- Guided 23 pages (new `g-part5-hall`), Builder 10, Bathroom R6 4; one page per sheet.
- `tools/check_print_sheets.py`: R13 Guided 0, Builder 0; R6 138 (pre-existing baseline 137; +2 code section numbers read as decimals, −1 backend phrase).
- 390×844 (screens · words · controls), targets as §6: Part 0 1.46·196·0, 1.50·188·0, 1.19·120·0. Part 1 1.76·170·0, call 1.28·256·0, 0.82·119·0, 1.01·130·0. Part 2 1.75·150·0, call 1.09·212·0, 0.92·104·0. Part 3 1.64·163·0, 1.17·159·0, 1.60·182·0, 0.95·112·0. Part 4 1.52·154·0. Part 5 1.55·170·0, 1.11·167·0, hallway 1.20·138·0. Part 6 1.50·150·0, call 1.11·196·0, 0.76·95·0. Part 7 1.26·247·0. Owner 1.00·194·0. Sideways overflow 0 px. All within target.
- Rendered and looked at (PNG, `tools/pdf_pages.js`): Guided sheets 1, 2, 5, 6, 12, 13, 14, 17, 18, 19, 20, 22, 23; Builder sheets 2, 3, 5, 6, 8, 9, 10; Bathroom R6 BE-01 and BE-03. Fixed from the look: hallway figure line through the switch 1 label, west-wall B20-R label over the wall edge, T1 close-up label touching plate B, takeoff capping count (24, not 32), R6 BE-01 photo-check text pushed off the sheet (R6 text then checked page by page against the pre-pass PDF: nothing clipped). Guided sheets 3, 7, 9, 10, 15, 16, 21 and Builder 1, 4, 7 changed by a sentence each: checked by the 390×844 counts and the print-sheet checker, not opened as PNG.
- `tools/fast_preflight.py` ok; pre-push gate 9/9 on every push (usability 13/13).

**Not changed (left):** the bathroom Interactive (`bathroom-electrical-app.js`, EN/ES/RU) still says metal octagon sconce boxes, strip 7/16″, ~45 ft and ~160 ft; Spanish files stale (above); kitchen R14.2 light-box text says one 5-port connector set fits later joins (it does not for six cables).

## 12. Fix pass 2 (10 Dec 2026, Claude Opus 5.5 headless worker for the Unit 4 root seat)

**Inputs:** Antigravity records review (PASS WITH FIXES, 3 blocking) and reader review (FAIL, 18 blocking, 1 minor), both of `75a5f1a`; each finding checked against the current pages, the SPECs, CURRENT-DECISIONS, the style guide and the page rules. The full table, with rejections and reasons, is in the job report (`~/.local/share/u4-workers/r13-fix-2/report.md` §3); SPEC proposals for root in `spec-proposals.md` there.

**What changed**
- Drawings: floor-plan runs drawn square (no diagonals), routed round the ceiling lights; run pictures draw every cable as its own line, up, across the attic and down (bathroom: three separate home runs, no mid-air joins). Builder sheet 1: O-1, JB-COMMON, JB-LAUNDRY and JB-CONDUIT-A labels clear of each other and the run lines; white halo on bold SVG labels. Guided sheet 1 recropped: every label at least 10 px on a 390 px phone (was 6.8 to 9.3). Part 5 light box label clear of the panel. Bedroom and Bathroom labels off the lines.
- Words: LN-1 starts mid-wall, about 70″ east of the hallway casing (was "127″ from the NW corner"); "light housing" → the light's 24 cu in ceiling box; closet ceiling closes only once the hatch is in and the furnace no longer needs the opening; ground check joins every ground; JB-LAUNDRY 2-1/8″ deep; JB keyed; L6/D6 dropped; White 14/3 in the cable colours; owner page adds breaker 10 and a fourth outlet, with a recommendation on every item; hallway recommendation now plain switches (matches the owner report).
- Models and manual links where devices are named (Builder schedule, bathroom, laundry, capping; Guided bathroom and laundry). BLT fixture: model not chosen yet.
- Printing: "Print this part" in the top bar (44 px); Cmd+P inside a part prints that part with a "Whole plan: …pdf" line; at the top of the page (and in the plain-Chrome PDF build) the whole plan prints. Parts list rows link to their part.
- Bathroom R6: "Issued for review · 10 Dec 2026" on BE-01 to BE-04 ("Final QC" gone); JB-BATH text follows its drawing (48″E × 34″S, set on site); purchasing status column, store SKUs and "Zero Pricing" removed; BE-03 draws both T1 plate options (close-up) and its grab line no longer fixes T1 vertical; toilet label no plan coordinate. Copies in `documents/bathroom` and `wiki-pdfs` updated.
- Bathroom Interactive (English strings only; ES and RU untouched): plastic round sconce boxes, no strip lengths, ~112 ft now and ~32 ft later.

**Checks**
- 390×844 (screens · words incl. header and footer · controls): Part 0 1.48·209·0, 1.48·197·7, 1.19·143·0. Part 1 1.76·193·0, call 1.28·277·0, 0.82·142·0, 1.01·153·0. Part 2 1.75·173·0, call 1.09·235·0, 0.92·127·0. Part 3 1.68·195·4, 1.17·182·0, 1.60·205·0, 0.95·135·0. Part 4 1.55·184·1. Part 5 1.55·193·0, 1.11·190·0, hallway 1.20·161·0. Part 6 1.50·176·0, call 1.11·224·0, 0.76·118·0. Part 7 1.26·275·0. Owner 1.28·274·0. About 21 words per page are header and footer; body words within target everywhere. Sideways overflow 0 px.
- SVG labels (Playwright): Guided 0 overlaps, none under 10 px at 390; Builder 0 overlaps at 1400 (three two-line tags touch their own second line by 3 px).
- Print: button and Cmd+P inside Part 3 print its four sheets with the whole-plan line; at the top all 23; Builder per sheet.
- `tools/check_print_sheets.py`: Guided 0; Builder 28 (all code section numbers, the same count on `6fef73d`, not 0 as pass 1 recorded); R6 128 (was 138).
- Completeness check PASS (bathroom, whole-unit); `node --check` on the bathroom app; fast preflight ok; PDFs Guided 23/23, Builder 10/10, R6 4/4.
- Looked at as PNG: Guided 1, 3 (roof deck label moved off the dashed line), 4, 7, 8, 14 and the 390 px Part 0 list; Builder 1, 3, 4; R6 BE-01, BE-03, BE-04 header.
