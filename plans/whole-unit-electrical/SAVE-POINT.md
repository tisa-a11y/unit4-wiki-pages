# SAVE POINT · Whole-unit electrical R13 (rooms outside the kitchen)

- **Status:** staged for the owner's review on branch `root/whole-unit-electrical-r13`; not merged. English only (Spanish follows at the owner's publish go).
- **Replaces:** R12 Builder sheets E-01 to E-06A (16 sheets, Dec 7: rooms on #10 and #17, furnace on 15 and 16, the retired kitchen attic boxes, no Stage 2 route). The R12 Spanish Builder (`builder-es.html/.pdf`) is left in place, untouched and stale, until the Spanish edition is made.
- **Covers:** breakers 8 (room lights) and 11 to 14 (living and bedroom, dining and hallway, bathroom, laundry), Stage 2: every room run goes now to its own metal attic ceiling box, capped; nothing for 11 to 14 connects to the Dining Subpanel now. The kitchen and the Dining Subpanel layout stay in Kitchen electrical R14.1, Part 1 (not redrawn here).

## 1. Files

| File | What | Pages | SHA-256 (first 16) |
|---|---|---|---|
| `src/build_r13.py` | generator: facts, words and drawings for both editions | — | `50776476a19c5392` |
| `src/guided.css`, `src/builder.css` | styles, taken from Kitchen electrical R14.1 | — | — |
| `diy-en.html` / `diy-en.pdf` | Guided Plan (crew), Parts 0 to 7 plus the owner list | 22 | `a626f03413e705bb` / `e6d4315807177c56` |
| `builder-en.html` / `builder-en.pdf` | Builder Plan, Parts 0 to 8 plus open decisions | 10 | `9ef540420c02b618` / `8393be9a42862d5e` |
| `index.html` | replaced Interactive page: red notice now points rooms to R13 and the subpanel to R14.1 Part 1 | — | — |

The print button on the whole-unit page opens `diy-en.pdf` in every language (no Spanish edition yet); the R9 master-sheet button is gone from this page and from `plans/dining-subpanel/` (which keeps Kitchen R14 Part 1). In `plans/vendor/u4-plan-nav.js` only the `whole-unit-electrical` print entry changed.

## 2. Locked (from the electrical SPEC and CURRENT-DECISIONS)

- 11 ROOMS-A, 20 A AFCI: living 3 (LS-W, LS-E, LN-1) and bedroom 3 (B1, B2, B3); 12 ROOMS-B, 20 A AFCI: dining 3 (O-1, O-2, O-3) and H1 on the hallway wall opposite the bathroom; 13 BATH, 20 A BR120 with GFCI outlets: bathroom devices only; 14 LAUN, 20 A AFCI/GFCI: the WashTower outlet at 18″, back of the closet, east wall; 8 lights, all but the bathroom and laundry closet, room feeds join 8 at the light box above the panel later.
- Stage 2 now: Romex to JB-COMMON (11 and 12), JB-BATH (13), JB-LAUNDRY (14), capped and labelled. Later (Builder Part 8 only): Romex to JB-CONDUIT-A, #12 THHN and one green ground down conduit A.
- Attic boxes metal and bonded: JB-COMMON and JB-BATH 4-11/16″ square by 2-1/8″; JB-LAUNDRY 4″ square from the owner's stock. Fills: JB-COMMON 32 5/8 of 42, JB-BATH 22 1/2 of 42 (four cables), JB-LAUNDRY 13 1/2 of 30 1/4, JB-CONDUIT-A 41 1/8 of 71 1/2, light box 29 of 42.
- Room outlets horizontal, old-work plastic boxes of 20 cu in or more, centred 2″ above the baseboard top in the 4″ band (modeled 9 1/2″ to 13 1/2″); B3 in the existing baseboard opening; no box in the pocket-door wall; no outlet on the panel wall.
- Attic guard strips 1×2 within 6 ft of the hatch, the walkway and box approaches; flat for one cable, on edge where cables cross; screwed to joists only.

## 3. OPEN (printed with options; none blocks the rough-in)

Owner: (1) room lights: switch type per room (plain dimmer or vacancy switch), hallway one or two switches, fittings; recommended plain dimmers in dining, living, bedroom, vacancy switch in the hallway, two hallway switches. (2) breaker 10 owner (HVAC contractor recommended). (3) bedroom closet low-voltage cable: what it serves. (4) WashTower nameplate at delivery (electrician). (5) the old switch-height box on the hallway wall facing the bathroom (hold). (6) outlet spacing past three per room (electrician confirms).
Field (crew, inside printed limits): each of the ten outlet stations (OPEN ____″, start points printed); access per outlet (attic drill-down or local opening with patch); each attic box spot along the cable line.

## 4. Spec conflicts found (the electrical SPEC wins; P files not edited)

- `bathroom/SPEC.md` and `hallway/SPEC.md` still put H1 on 13 (bathroom wall, Face L, in the baseboard) with a 5× 12/2 JB-BATH fill.
- `living-dining/SPEC.md` (#10 living and bedroom, #17 dining, hallway on #13) and `bedroom/SPEC.md` (#10; B1, B2 at 11 1/2″) carry the Dec 7 numbering.
- The electrical SPEC lists JB-BATH at 27.6 cu in, which matches five 12/2 (the old H1 count); four cables come to 22 1/2. Kitchen R14.1 Builder sheet 5 prints 27 5/8.
- The room survey model puts bedroom Wall A east of the closet at 99 1/2″; the bedroom SPEC measures 122 1/8″ from the closet-niche opening. B1 and B2 are printed as 14 1/16″ in from each end, taped on site.
- The bathroom plan's names B20-L and B20-R are reversed for a person facing the west wall (B20-L, at 44 1/2″, is on the right); the Builder notes it.
- `hvac/SPEC.md` still gives breaker 10 to our crew (flagged in the electrical SPEC).

## 5. Still stale elsewhere (not edited here)

`documents/electrical` master sheets R9 and their `wiki-pdfs` copies; the e-* packets and `documents/electrical/packets/packets.json`; `content/data/whole-unit-electrical-master-data.json` (Dec 7 numbering, JB-KIT-WEST/SOUTH, H1 on 13, modeled JB spots); `plans/dining-subpanel/` (replaced notice only); `builder-es.*` R12 here; `content/packets.json` entry `whole-unit-electrical-master-r9`; the room SPECs listed above.

## 6. Checks (this save point)

- `python3 tools/check_print_sheets.py diy-en.html`: PASS (0). `builder-en.html`: 16 findings, all code section numbers read as decimals (CEC 210.12, 314.16 and the like); Builder code citations are required.
- `python3 tools/fast_preflight.py`: ok after `python3 tools/build.py`. Usability gate (scratch baselines): 13 of 13 PASS. Touched unit suites OK (one flaky swipe test passed on rerun). Interactive completeness: ok for bathroom, whole-unit, dining-subpanel.
- Every page of both PDFs rendered and read: `/private/tmp/claude-501/s/140628734046/scratchpad/wu-r13/final/`.
- Phone 390×844, Guided (screens · words incl. drawing labels · controls), targets: part and step pages 2 screens and 220 words; decision, check and owner pages 1 1/2 screens and 260 words; 0 controls on every sheet; 0 px sideways overflow.
  Part 0: 1.39·201·0, 1.43·181·0, 1.16·131·0. Part 1: 1.76·193·0, call 1.19·257·0, 0.79·125·0, 0.95·137·0. Part 2: 1.75·172·0, call 1.00·212·0, 0.84·110·0. Part 3: 1.64·186·0, 0.99·142·0, 1.07·115·0, 0.92·123·0. Part 4: 1.47·161·0. Part 5: 1.53·178·0, 0.93·142·0. Part 6: 1.50·173·0, call 1.11·215·0, 0.73·114·0. Part 7: 1.19·250·0. Owner: 0.92·190·0. All within target.
- Author self-check (`plan-producer` review checklist, top): crew-screen test met on every Guided part page (what, where from a named start, bring, check, and the on-site call with range, limits, start, who); Builder and Guided carry different jobs (Builder: schedule, code basis, placement tables, fills, takeoff, later hookup; Guided: steps, run pictures, Your call cards, check page, owner list); 390×844 counts above; printing: the page print button opens the whole Guided PDF (English in every language), not the current part.

## 7. How to change

Edit `src/build_r13.py` (facts at the top, words in `guided()` and `builder()`), then from the repo root:
```sh
python3 plans/whole-unit-electrical/src/build_r13.py
cd plans/whole-unit-electrical
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=diy-en.pdf diy-en.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=builder-en.pdf builder-en.html
```
The HTML files are also plain static pages: a direct edit works, but the next generator run overwrites it.

## 8. Skills used

plan-producer 2026-12-09-r26 (+ review checklist), unit4-plan-producer 2026-12-09-r8, builder-drawings 2026-12-08-r9, trade-electrical 2026-12-08-r13 (+ circuit walkthrough method), unit4-electrical-specialist 2026-12-08-r11, sf-code-check 2026-12-08-r4, unit4-ux-ui-and-usability 2026-12-09-r7, verification-before-completion 2026-12-09-r10.
