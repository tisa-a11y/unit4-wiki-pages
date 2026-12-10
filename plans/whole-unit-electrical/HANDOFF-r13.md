# HANDOFF · Whole-unit electrical R13 (branch `root/whole-unit-electrical-r13`)

From the Claude worker to Antigravity, 9 Dec 2026. Staged for the owner's review: **do not merge**. Publishing is the owner's call. Plan facts and status are in `SAVE-POINT.md` (same folder). This file is the work list.

## Done and verified
- **Parts (R13, English).** The generator `src/build_r13.py` writes `diy-en.html` and `builder-en.html`; the PDFs come from plain Chrome.
  - **Guided Plan:** 22 pages.
    - Part 0: the whole job, the parts in order and the two repeated pieces.
    - Parts 1 to 5: breakers 11 (living and bedroom), 12 (dining and H1), 13 (bathroom), 14 (laundry) and 8 (room lights).
    - Part 6: the attic boxes and guard strips.
    - Part 7: the close-in check.
    - A last page lists what to ask the owner.
  - **Builder Plan:** 10 pages.
    - Part 0: start here and the schedule for 8 and 11 to 14, with the code basis.
    - Parts 1 to 3: placement tables and run pictures, then the bathroom.
    - Parts 4 and 5: the laundry and the room lights.
    - Part 6: attic box fills.
    - Part 7: takeoff.
    - Part 8: later hookup (Builder only).
    - A last page lists the open decisions.
  - Every page of both PDFs was rendered and looked at.
  - The Guided Plan was measured at 390×844. The counts are in `SAVE-POINT.md` §6.
- **Plan-type roles** (the owner's rule, plan-producer r26):
  - The Guided Plan carries steps (what, where from a named start, bring, check) and "Your call on site" cards (check first, range, start at, limits, what sets them, who settles). It has no code citations.
  - The Builder Plan carries the code basis, fills, takeoff and rationale.
  - The author self-check is recorded in `SAVE-POINT.md` §6.
- **Bathroom-electrical fix.** `plans/bathroom-electrical` is now R6 in English:
  - H1 is removed from circuit 13 in the Builder, its `documents/bathroom` copy, its `wiki-pdfs` copy and the Interactive Plan.
  - JB-BATH now holds four 12/2: 22 1/2 of 42 cu in.
  - Two Interactive checklist and task lines are reworded with concrete verbs, so the editorial gate passes.
  - The Spanish Builder is untouched; Spanish comes at publish.
- **Print buttons.**
  - Whole-unit page (`plans/whole-unit-electrical/index.html` + `whole-unit-elec-guide.js`): Print PDF (`#u4hPdfBtn`) and browser print (`Cmd+P`) print the **current part on screen, in the language on screen (`EN`, `ES`, `RU`)**, cleanly without interactive controls, and include a localized whole-plan PDF link bar (`./diy-en.pdf`, `./builder-en.pdf`, and Kitchen R14 Part 1 `g-1-{en,es}.pdf` / `k-1-{en,es}.pdf`). `STATIC_PDF_MAP["whole-unit-electrical"]` in `plans/vendor/u4-plan-nav.js` points to `diy-en.pdf`, and commit `2ac2c91` set the whole-unit header plan id to `whole-unit-electrical`.
  - Dining-subpanel page: still prints Kitchen R14 Part 1 (`g-1-en`/`g-1-es`).
  - Checked live on a local server in all three languages on both pages, with no page errors.
- **R9 button removal.** The "⬇ Panel Schedule PDF / PDF del Subtablero" button (R9 master sheets in `wiki-pdfs`) is removed from both `plans/whole-unit-electrical/whole-unit-elec-guide.js` and `plans/dining-subpanel/whole-unit-elec-guide.js`.
- The red replaced notice on the whole-unit page now points rooms to R13 and the subpanel to R14.1 Part 1, in EN, ES and RU.
- The Electrical documents list has the two R13 PDFs. `index.html` was rebuilt with `tools/build.py`.
- The `CHANGELOG.md` entry is added.

## Remains, item by item
1. **Push & PR #42 (done, staged — do not merge).** Pushed to `origin/root/whole-unit-electrical-r13` and updated PR #42 body (including commit `2ac2c91`, current-part language-aware printing + whole-plan PDF links, and cross-family review fixes).
2. **Cross-family review (done on branch).** Antigravity (Gemini 4 Carbon High) reviewed all 22 Guided pages, 10 Builder pages, and 4 Bathroom R6 pages at 1400 px (`/private/tmp/claude-501/s/140628734046/scratchpad/ag/r13-png/`, report at `/private/tmp/claude-501/s/140628734046/scratchpad/ag/r13-report.md`) and fixed all findings: SVG label/wall/run collisions and 390 px whole-unit floor-plan label sizing; West-wall Bathroom stations synced to Bathroom R6 `BE-02` (`B20-R` 7 1/2″, `V1` 24 1/2″, `B20-L` 38″ from SW door casing; `BSW → B20-R → B20-L`; South-wall door drawn; `T1` cover-plate check noted); Part 5 `White 14/3`, closed-plaster switch fishing, and hallway switch-height box hold guard; top-plate fire caulk; `JB-CONDUIT-A` exact `41 1/16 of 71 1/2` fill; and Builder Part 8 `"Later, once Stage 1 is complete and the walls are closed"` (replacing `"signed off"`).
3. **Owner review.** Send the staged PDFs to the owner with the open items listed in `SAVE-POINT.md` §3:
   - the room-light switch type and hallway switching;
   - breaker 10;
   - the closet low-voltage cable;
   - the WashTower nameplate;
   - the old hallway switch-height box;
   - outlet spacing (plus Bathroom R6 BE-03 T1 cover-plate trim clearance).
5. **Spanish.** At the owner's publish go, make `diy-es` and `builder-es`. R12 `builder-es.*` is still in this folder and stale. Then point the `es` entry of `STATIC_PDF_MAP["whole-unit-electrical"]` at `diy-es.pdf`.
6. **Not asked for, still stale on the replaced pages.** The "Working drawings" panel (`master-details.js`, inside the collapsed plan-facts box on both the whole-unit and dining-subpanel pages) still embeds and links the R9 sheets E-02A, E-04A and E-06A. The page notice already says "do not use"; remove the panel only if asked.
7. **Doc targets in P (not done).** Under the Unit 4 overlay these need the plan's row in the plan module backlog and DOCUMENTATION-MAP Part D. The room SPEC conflicts in `SAVE-POINT.md` §4 also need fixing by their owner:
   - bathroom, hallway, living-dining and bedroom are still on the old numbering;
   - the electrical SPEC still says JB-BATH 27.6.

## Files involved
- `plans/whole-unit-electrical/`: `src/build_r13.py`, `src/guided.css`, `src/builder.css`, `diy-en.html`, `diy-en.pdf`, `builder-en.html`, `builder-en.pdf`, `index.html` (notice), `whole-unit-elec-guide.js` (R9 button, plan id), `SAVE-POINT.md` and this file.
- `plans/dining-subpanel/whole-unit-elec-guide.js`: the R9 button is removed.
- `plans/vendor/u4-plan-nav.js`: the whole-unit print entry only (Antigravity owns this file).
- `plans/bathroom-electrical/`: `builder-en.html`, `builder-en.pdf`, `bathroom-electrical-app.js`, `SAVE-POINT.md`.
- Bathroom copies: `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.html/.pdf` and `wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf`.
- Wiki files: `content/pages/electrical/documents.json`, `index.html` (built), `CHANGELOG.md`.

## Checks to run
- `python3 tools/fast_preflight.py`. Ok last run.
- `python3 tools/check_print_sheets.py plans/whole-unit-electrical/diy-en.html plans/whole-unit-electrical/builder-en.html`:
  - Guided: 0 findings.
  - Builder: 16 findings, all CEC section numbers read as decimals. Builder citations are required.
- `UNIT4_PUBLISH=1 python3 -m unittest tests.test_panel_view tests.test_interactive_plan_readability tests.test_sidebar_and_mobile_plan_declutter tests.test_replaced_plan_notices tests.test_unit4_feature_health tests.test_kitchen_electrical_public_airlock`. All OK. The murphy-door swipe test in sidebar_and_mobile failed once and passed on rerun (flaky).
- `python3 tools/usability_gate.py --update-baselines --baselines-dir <scratch>`: 13 of 13 PASS after the bathroom wording fix.
- `tools/check_interactive_plan_completeness.py`, with the flags in the bathroom `SAVE-POINT.md` §5, for the bathroom-electrical, whole-unit-electrical and dining-subpanel folders: all exit 0.
- The pre-push hook gates run on push.
- Known failures on main, not from this branch: `test_unit4_browser_e2e` (4), `test_plan_pages_ai_and_drag_ask` (1), `test_plan_packets` (stale e-1).

## Gotchas
- **Do not hand-edit the R13 HTML.** Edit `src/build_r13.py`, run it, then rebuild both PDFs with plain Chrome (commands in `SAVE-POINT.md` §7). The HTML is overwritten on every run.
- **Print-sheet checker:**
  - It fails on three ALL-CAPS tags in a row in SVG text (for example JB-COMMON JB-BATH JB-LAUNDRY); interleave a plain label.
  - It flags repeated sentences of 60 characters or more across sheets, and words like "zero", "optional" and "permit".
- **Sheet count must equal page count:** 22 Guided, 10 Builder. Builder Part 1 is close to full: a longer legend spills it onto an 11th page.
- **Builder plan figures** get their label size from CSS (`.fp12` to `.fp19`) so print labels stay 8 pt or more.
- **Face-on walls** are drawn as seen from inside the room: on the west wall, north (the tub) is on the right. The bathroom's B20-L is therefore on the right.
- **Placeholders:**
  - Modeled X/Y positions (the room survey) are not measurements.
  - The attic box spots and all ten outlet stations are set on site.
  - The fireplace and hutch are drawn for context only.
- **Panel guide scripts:** `plans/whole-unit-electrical/whole-unit-elec-guide.js` and `plans/dining-subpanel/whole-unit-elec-guide.js` are separate copies; edit both when a change applies to both.
- **Crew pages:**
  - Never print the owner's name, crew names, prices, the retired subpanel short code, ruling IDs or permit or inspection words. Say "later".
  - Do not read or write `continuity/TISA-RULINGS.md`.
- **Playwright:** the browser cache is missing. Launch with `executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`.

## Pictures
Every page, rendered: `/private/tmp/claude-501/s/140628734046/scratchpad/wu-r13/final/` (`diy-p01..22.png`, `builder-p01..10.png`, contact sheets). Bathroom R6 pages: `/private/tmp/claude-501/s/140628734046/scratchpad/wu-r13/bath/`. The scratch folder can be cleared by a reboot: rerender with `osascript -l JavaScript tools/pdf_pages.js png FILE.pdf PAGE OUT.png 1100`.
