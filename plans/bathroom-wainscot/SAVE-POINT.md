# Bathroom 43" Pine Wainscot — Save Point (Rev R7 · English · 2026-12-16)

- **Why R7:** the Dec 16 site-photo review (to-triage `2026-12-16_tisa_owner_Bathroom-Wainscot-Cap-Sill-and-Tile-Depth-Report.pdf`) found three drawing errors in R6, checked against `content/data/bathroom-plan-data.json` (`west_sill_bottom_tile_edge` z=43, owner tape photo) and the Dec 4 East wall photo (IMG_0794):
  1. 43" is the **bottom** of the West window sill (top ~44-3/8"). The cap top stays at 43", tucked under the sill. BW-03, BW-08(b) and all "flush with the 43\" stool" wording fixed.
  2. 3/4" pine sits ~3/8" **proud** of 3×6 tile + thinset. Item 3 detail redrawn (true proportion, 28 px/in).
  3. The East wall is already closed flat (no 1-5/8" furring step). 8B Options A/B, the furring screws and the East option toggle removed; East uses the same joint as the West.
- **Tisa, 2026-12-16:** keep the 2×6 bullnose on both 35" edges (the report's square-cut field-tile option was declined). Tile stops at 35" and runs up to the underside of the sill.
- **Also fixed:** BW-01 decisions list overflowed the page in R6 (last two hidden); all nine now fit. Toilet label no longer claims 9-1/8" to pine; "check tank clearance before reset" instead. Cut lengths and stick map unchanged from R6.
- **Added to R7 (Dec 16 owner record `2026-12-16_tisa_owner_Bathroom-Wainscot-R6-Fixes-Under-Cap-Options-and-Pedestal-Spacer.md`, relayed by the side chat with Tisa's "yes, pass them on and hold the publish"):**
  - Under-cap moulding is an OPEN owner choice `[RUL-20261209-14]` (no longer the owned cove by default): options A / B1 / B2 / C1 / C2 drawn side by side at true proportion on new **BW-10** and Guided **G-05B**, referenced from BW-01 (decision O5), BW-02 (row 04C), BW-07, BW-08 and BW-09; live selector with board counts in the interactive Part 5. No prices or store item numbers in crew pages.
  - West pedestal sink: hidden 3/4" pine spacer pad in Bay 2 (BW-03 drawing + note, Guided Part 2, interactive Part 2) and pre-mount checks (no back lip above 36-3/4"; spout ≤ ~41-1/2").
  - Sill field notes: horn overhangs ~1"; trim 1/8" off stiles if the sill bottom reads 42-7/8"; cap stays at 43" with a 45° return if a new sill sits higher.
- **Tisa, 2026-12-16 (in this session):** mock up the toilet-wall tile to board-and-batten transition. New **BW-11** and Guided **G-03B** (face-on East wall, numbered points, plan cut at 60"); simplified version in interactive Part 3.
- **Cross-family review pass 1 (Gemini) fixes:** BW-02 row 07 "Nail packs"; wiki cards rev/date R7 2026-12-16; "3/8\" step" label clear of the line; "43\" stool" wording → "sill (bottom at 43\")"; BW-05 switch-margin callout no longer clipped.
- **Published 2026-12-16 on Tisa's go** ("you have my express approval to send it when it's completed and live"): PR #62 merged `d2eeb4c`, live bytes verified for both PDFs, the app and both index pages. Emailed John in the R6 thread with the tile-edge pages (BW-03, BW-08, BW-11) attached separately plus both full PDFs. Cross-family review receipt: `04 Reviews/2026-12-16_Bathroom-Wainscot-R7_Cross-Family-Review_Gemini.md` (3 passes, Blocking: None). Under-cap choice tracked as Needs-Tisa `nt-20261216-6842`.
- **Source of truth:** `src/data/bathroom-wainscot.json` + `src/svg_diagrams.py`, built by `src/build_bathroom_wainscot.py`. Interactive: `index.html` + `bathroom-wainscot-app.js` (`?v=r7b`). English only.

| File | Pages | sha256[:12] |
|---|---:|---|
| `builder-en.html` / `.pdf` | 11 | `bcf146ca56d1` / `cae1d4c25ecc` |
| `guided-en.html` / `.pdf` | 8 | `5fb908d3f39f` / `ef12471ffd7a` |
| `bathroom-wainscot-app.js` | — | `0af27f6a5fec` |

## Checks run (2026-12-16)
- `tools/fast_preflight.py`: pass. Interactive completeness (`--require-5slot --require-live-refresh --forbid-crew-and-dates`): pass, 0 warnings. `test_interactive_plan_readability`, `test_usability_editorial`: OK.
- `tools/check_print_sheets.py`: advisory findings at R6 level (Builder 82 both; Guided 35 → 39, from the new labels), all-caps titles, repeated header/footer lines and "=" chains; no decimals, prices, names or codes.
- Builder pages 1, 3, 4, 8 and Guided pages 1, 3, 4 rasterized and looked at; Interactive Part 3 looked at on a 375×812 phone view, dark theme.

---

## Prior save point (R6, 2026-12-14) — history

- **Source of truth:** `src/data/bathroom-wainscot.json` + `src/svg_diagrams.py`, built by `src/build_bathroom_wainscot.py` (Builder + Guided, HTML + PDF). Interactive: `index.html` + `bathroom-wainscot-app.js` (same numbers).
- **Stack (Dec 13–14 purchase):** 1/8" shim · 1×8 base to 7-3/8" · 1×3 stiles 29-3/8" · 1×6 rail to 42-1/4" · 1×2 flat cap to 43" · 8167 bead · owned cove. No adhesive or glue. 0 MDF. 1/8+7-1/4+29-3/8+5-1/2+3/4 = 43".
- **Item 3:** BW-08 / Guided Parts 2–3: 8A West drawn; 8B East Option A (proud, pine end-cap) vs Option B (flush) — OPEN for Tisa.
- **English only.** No `_ES` edition until Tisa approves. The R5 EN/ES files in this folder are superseded by `builder-en.*` / `guided-en.*` and are no longer listed on the wiki.

| File | Pages | sha256[:12] |
|---|---:|---|
| `builder-en.html` / `.pdf` | 9 | `efca1356ea31` / `22953e707a21` |
| `guided-en.html` / `.pdf` | 6 | `d0c2b070443b` / `81f666294abf` |
| `bathroom-wainscot-app.js` | — | `eb0f23193fef` |

## Independent review (2026-12-14)
- Cross-family, non-author: Gemini (`gemini-4-neon-high`, Antigravity `agy -p`, plan mode). First pass: 7 blocking (stale station-table stick numbers, stale 9-1/2" section geometry and outlet clearance, Stile 1 vs Stile 4, 2-Narrow option, new-casing wording, 8B Option B geometry, tile base leftovers). All 7 fixed, plus non-blocking: cap overhang in app, owner name in crew text, PARKED toilet labels. Not fixed: `src/tools/check_bathroom_wainscot.py` still targets R5 (non-blocking #8); Spanish source strings still R5 (#10; no Spanish edition is built).

## Checks run (2026-12-14)
- `tools/fast_preflight.py`: pass.
- `tools/check_interactive_plan_completeness.py --plan-dir plans/bathroom-wainscot --require-5slot --require-live-refresh --forbid-crew-and-dates`: pass, 0 warnings.
- `tools/check_print_sheets.py`: editorial findings remain (Builder 83, down from 112 in R5; Guided 35), mostly all-caps drawing titles and repeated header/footer lines; 0 decimals, 0 split fractions, 0 prices, names or retired codes.
- Every PDF page rasterized and looked at (Builder 9, Guided 6); Interactive Parts 1–3 looked at on a 390×844 phone view, dark theme.

---

## Prior save point (R5, 2026-12-08) — history
# Bathroom 43" Primed Pine Wainscot, Window/Door Casing & 28" Door — Save Point (Rev R5 · Stage 1 Builder Plan)

- **UTC Watermark (`date -u`):** `2026-12-08T07:49:44Z`
- **Bead:** `unit4-ctj` (Deliverable 2 — Stage 1: **Builder Plan** EN & ES; Stage 2 **Guided Plan** and Stage 3 **Interactive Plan** sequenced after Stage 1 Builder Plan clears independent cross-family review and owner publish review per `[RUL-20261207-47]` and owner sequencing instruction `2026-12-07 22:42:53 PT` in `antigravity:conv:2cc3aaa4`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/bathroom-wainscot-20261207` (rebased onto `origin/main` `031b722`)
- **Publication Status:** **HELD STAGED ONLY** on `origin/feat/bathroom-wainscot-20261207` (`0` merge to `main`; `0` changes outside `plans/bathroom-wainscot/`). Ready for independent pre-publish re-review and awaiting owner publish go per `[RUL-20261206-11]`, `[RUL-20261207-20]`, `[RUL-20261207-40]`, and `[RUL-20261207-52]`.
- **Governing Room Spec & Data Seed:** `bathroom/SPEC.md` · single shared plan data seed `plans/bathroom-wainscot/src/data/bathroom-wainscot.json` (`v2.2.0`).
- **Existing Interactive Plan Shell:** `plans/bathroom-wainscot/index.html` and `plans/bathroom-wainscot/bathroom-wainscot-app.js` preserved untouched during Stage 1; scheduled to update from the Stage 2 **Guided Plan** per `[RUL-20261207-47]`.

---

## 1. Stage 1 Staged Deliverables & Cryptographic Digests (Builder Plan EN & ES)

Both self-contained static HTML documents (inline programmatic equal-scale SVGs + inline `data:image/jpeg;base64` **full uncropped `3:4` portrait (`510 × 680`) EXIF-upright Unit 4 Bathroom photos**, `object-fit: contain`, zero external scripts/stylesheets/files, zero backend identifiers on visible sheets per `[RUL-20261207-50]`) and their plain-Chrome Letter-landscape (`11 × 8.5 in.` / `792 × 612 pt`) PDFs are generated from **one shared JSON source** (`src/data/bathroom-wainscot.json`):

| Deliverable | Plan Type & Language | Sheets / PDF Pages | Size (bytes) | Full `sha256` |
|---|---|---:|---:|---|
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html` | Builder Plan (EN) | `9` | `356,516` | `4c3dbcc89b3cbf25f884a21176f56b65ee66ee9e4b1ac872c98e0aadfddd82fb` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf` | Builder Plan PDF (EN) | `9` | `2,317,201` | `baf5b3d7d406641e7b1b79dac2e08dbef4845f2110047cdbab9d56ccf6427ddd` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html` | Builder Plan (ES) | `9` | `356,485` | `a3e6eac90e363c41b8828c733ab357857cb66913f5cc60857447b9e8a809c0eb` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.pdf` | Builder Plan PDF (ES) | `9` | `2,303,439` | `7d13aff89278e4fae1a9ffd0abe95d8956064a0074d314406e9686a7c8a34267` |

> **Three-Plan Sequencing (`[RUL-20261207-47]` & `2026-12-07 22:42:53 PT` owner order):** Stage 1 stages ONLY the **Builder Plan** (`EN` & `ES`). Once Stage 1 clears independent review and publishes on owner go, Stage 2 authors the drawing-led **Guided Plan** (`plan-producer` §0A Rules 1–12, design introduction page + 1 sample step page first), followed by Stage 3 **Interactive Plan** built from the Guided Plan.

### Generator & Checker Sources (`plans/bathroom-wainscot/src/`)

| Source Path | Role | `sha256[:12]` |
|---|---|---|
| `src/data/bathroom-wainscot.json` | Single shared EN/ES geometry, closed corner/joint chains, cut-map & BOM seed | `a9d3871801d0` |
| `src/data/bathroom-photos-b64.json` | Full uncropped `3:4` (`510 × 680`) EXIF-upright JPEG data URIs (`IMG_0792..0795`) | `f459d816f08f` |
| `src/build_bathroom_wainscot.py` | Single-source HTML & headless-Chrome PDF generator (Stage 1 Builder Plan) | `caf313457866` |
| `src/svg_diagrams.py` | All 10 programmatic equal-scale SVGs (`0` `"1:1"`, `0` decimals, plotted print ratios) | `5e51cfabbd7f` |
| `src/tools/check_bathroom_wainscot.py` | 6-layer fit, lettering, shape-fit, leader-collision, readability/backend-off-sheet & chain-closure checker | `bbf17b869586` |

---

## 2. Locked Owner Rulings, Parked Holds, Recommended Closures & Open Items

### Locked Owner Rulings Applied in Rev R5 (`LOCKED`)

1. **`9-1/2"` Primed Solid Pine Baseboard, `3/4"` Solid Pine Wainscot & Zero Crown (`[RUL-20261207-31]`, `[RUL-20261207-40]`):**
   - Owner ruling (`"Yes, 9-1/2 pine"`): all three dry wainscot walls (`West`, `South pier`, `East`) use a **`9-1/2"` actual height × `3/4"` thick flat primed solid pine baseboard** on `1/8"` composite floor shims above laid floor tile (`#5093` Warm Gray `100%` silicone applied LAST after enamel cure).
   - **Uniform `3/4"` S4S Primed Solid Pine** across the entire assembly (`0` MDF anywhere; `0 LF` ceiling crown molding; stock check warns nominal `1×10` is `9-1/4"`).
   - **Exact `43"` AFF Vertical Stack Closure (`44-3/4"` above bare subfloor at `+1-3/4"` build-up ref):** `1/8"` floor shim + `9-1/2"` pine base (`9-5/8"` AFF) + `27-1/8"` `1×3` pine stiles (`36-3/4"` AFF) + `5-1/2"` `1×6` pine top rail (`42-1/4"` AFF) + `3/4" × 1-1/2"` pine cap nose (`43"` AFF) = **`43"` AFF exact**, flush with the `43"` West wood window stool.
2. **Pre-Sealed `1×6` (`5-1/2"`) Solid Pine Tub-Wall Window Casing, `43"` Wood Stool & `28"` Outward Door (`[RUL-20261207-48]`):**
   - Tub-wall window keeps solid pine `1×6` (`5-1/2"` actual × `3/4"`) casing and `43"` wood stool (no stone stool, no PVC, no MDF, no tile inside casing zone).
   - **Pre-Install 6-Side Sealer Step (`[RUL-20261207-48]`):** Brush `2` coats of pigmented shellac or oil wood sealer onto **all faces, backs, and cut end grain** of the `43"` wood window stool and `5-1/2"` pine window/door casings before installation, then paint `2` coats waterborne alkyd enamel after install.
   - `28" × 1-3/8"` Bathroom door swings **outward** into Hallway (`West` hinges, `East` latch, `1/8"` uniform slab gap, `3/16"` jamb reveal).
3. **Hallway Horizontal Baseboard Outlet `H1` Before Wall Closes (`[RUL-20261207-36, -38, -48]` & `2026-12-07 21:09 PT`):**
   - `H1` mounts **horizontally IN the `9-1/2"` hallway baseboard** on the hallway doorway wall (installed BEFORE that hallway baseboard is set and BEFORE the open Bathroom wall closes); yellow `12/2` runs straight up the open wall to the attic Bathroom junction box on shared Circuit `#13` (`BW-01` carries a clean 1-line open-wall hold pointer to the Bathroom Electrical Plan; electrician confirms shared-circuit code compliance, AFCI/GFCI tie-in at Dining Subpanel, and box/cover-plate fit inside the `9-1/2"` baseboard).
4. **Stud Fastening Without Required Glue (`[RUL-20261207-51]`):**
   - Fasten `9-1/2"` base, `5-1/2"` (`1×6`) top rail, `27-1/8"` stiles, and `3/4" × 1-1/2"` cap directly into `2×4` studs / `2×6` blocking using **Type `304/316` stainless `15` or `16` ga finish nails** (`2-1/2"` on West & South; **`3-1/2"` on East wall** to pass through `1-5/8"` furring into `2×4` studs). Pin `#8167` inner beads and under-cap cove with `18` ga stainless brads. Construction adhesive is NOT required (`[RUL-20261207-51]`).
5. **Human-Readable Sheets & Backend-Off-Document (`[RUL-20261207-46, -47, -49, -50]`):**
   - Fractions only (`0` decimals on sheets), true plotted print ratios alongside graphic scale bars (`0` `"1:1"`), plain words + `BW-01` Tag Key, and `0` backend identifiers (`RUL-*`, `.json` / `IMG_*` file names, `measure_boundary` enums, or unverified store SKUs) on user-facing sheets. Stock and store item numbers are checked after plan approval (`[RUL-20261207-31]`).

### Parked Owner Hold (`PARKED`)

- **`P1` — Toilet Position, Tank Width & Pull/Reset Hold (`[RUL-20261207-31]`, parking `[RUL-20261207-24]`):** Badged `PARKED` on `BW-01` and shown as an explicit `HOLD / PARKED` gate in Stage 4 of `BW-02` and on `BW-04`.

### Recommended Geometry Closures (`RECOMMENDED` — Drawn Consistently Across `BW-03..09`)

- **Option A SE Inside Corner (`3-1/4"` `E-S4` from Stick `#02` `63-1/2"` offcut) + `1/8"` `#5077` Silicone Tile-Stop Deductions:**
  - **West (`~45-1/2"` assumed span):** `0"–45-3/8"` wood (`W-S1` `0"–2-1/2"`, `B1` `11-3/4"` / `9-5/8"×25"` sight, `W-S2` `14-1/4"–16-3/4"`, `B2` `11-7/8"` / `9-3/4"×25"` sight, `W-S3` `28-5/8"–31-1/8"`, `B3` `11-3/4"` / `9-5/8"×25"` sight, `W-S4` `42-7/8"–45-3/8"`) + `1/8"` `#5077` silicone joint (`45-3/8"–45-1/2"`) = **`45-1/2"` exact**.
  - **East (`~47-1/8"` assumed span):** `0"–1/8"` `#5077` silicone joint + `47"` wood (`E-S1` `1/8"–2-5/8"`, `B1` `12-1/16"` / `9-15/16"×25"` sight, `E-S2` `14-11/16"–17-3/16"`, `B2` `12-1/8"` / `10"×25"` sight, `E-S3` `29-5/16"–31-13/16"`, `B3` `12-1/16"` / `9-15/16"×25"` sight, `E-S4` `43-7/8"–47-1/8"` [`3-1/4"` = `2-1/2"` visible + `3/4"` behind `S-S1`]) = **`47-1/8"` exact**.
  - **South (`~32-5/8"` assumed rough pier):** `0"–3/4"` occupied by East `E-Base` / `E-S4` / `E-Rail` + `31-7/8"` South wood (`S-S1` `3/4"–3-1/4"`, `B1` `12-3/16"` / `10-1/16"×25"` sight, `S-S2*` `15-7/16"–17-15/16"`, `B2*` `12-3/16"` / `10-1/16"×25"` sight, `S-S3` `30-1/8"–32-5/8"`) = **`32-5/8"` exact** (`Alt B1` `~27-1/8"` rough -> `26-3/8"` clear wood -> `1` bay `21-3/8"` outer / `19-1/4"×25"` sight).

### Open Items Printed Honestly on Sheets (`OPEN` — With One Recommendation Each)

| ID | Open Item | Drawn / Working Basis | One Recommendation |
|---|---|---|---|
| `O1` | Three pre-cut clear wall spans (`West`, `East`, `South`) | Drawn on assumed `~45-1/2"` West, `~47-1/8"` East, `~32-5/8"` South | Set `43"` stool, `5-1/2"` casings, `1-5/8"` furring & `35"` tile bullnoses first, then tape all 3 spans (`____ in.`) before cutting |
| `O1b` | South pier `2`-Bay vs. `1`-Bay layout (`BW-06`) | Both `2`-bay (`~31-7/8"` wood) & `1`-bay (`~26-3/8"` wood) drawn at equal scale | Choose `Alt B1` (`1`-bay, `19-1/4" × 25"` sight) if clear wood span between `E-S4` and `5-1/2"` door casing measures `~24-1/2"–26-3/8"` |
| `O2` | Bathroom white paint, exact shade & sheen ladder | Printed `OPEN` on `BW-01` & `BW-02` (no false bathroom drench lock) | Confirm exact white shade & sheen ladder on sample boards in bathroom light (moisture-resistant matte upper walls + waterborne alkyd satin/semi-gloss pine trim) |
| `O3a` | Hallway `H1` exact horizontal baseboard station | Printed `OPEN (Hall H1 = ____ in.)` on `BW-01` & `BW-05` | Tape on hallway doorway wall clear of back-to-back `BSW` stud cavity before setting `9-1/2"` hallway base |
| `O3b` | East `T1` outlet height (`15-1/2"` AFF) & `BSW` jamb clearance (`>= 6-3/16"`) | `T1` drawn at `15-1/2"` AFF (`2-9/16"` plate clearance above `10-11/16"` bead); `BSW` flagged on `BW-05` | Set `T1` at `15-1/2"` AFF (or horizontal in panel) with listed flush extender (`CEC 314.20`); confirm `>= 6-3/16"` bare jamb to `BSW` box edge (`5-1/2"` casing + `3/16"` reveal + `1/2"` plate overhang) |
| `O3c` | Dec 4 West wall site photo reconciliation (`B19`, `V1`, `B20-L/R`) | Recessed box shown dashed red on `BW-03`; `V1` marked `(verify)` | Confirm recessed cabinet is removed for surface `B19` `2×6` blocking and verify `V1` & `B20-L/R` stations against Bathroom Electrical Plan before drywall finish |

---

## 3. Canonical Skills Loaded & Specialist Calculator Receipts (`[RUL-20261204-03]`)

### Canonical & Workspace `SKILL.md` Files Loaded via `read_file` (19 Total — Refreshed Versions)

1. `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-07-r5`)
2. `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-07-r2`)
3. `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-07-r6`)
4. `/Users/tisavo/Agent-Skills/skills/millwork-paneling-moulding/SKILL.md` (`2026-12-04-r3`)
5. `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-07-r2`)
6. `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-07-r5`)
7. `/Users/tisavo/Agent-Skills/skills/verification-before-completion/SKILL.md` (`2026-12-07-r8`)
8. `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
9. `/Users/tisavo/Agent-Skills/skills/trade-painting-finishes/SKILL.md` (`2026-11-30-r2`)
10. `/Users/tisavo/Agent-Skills/skills/trade-drywall-plaster/SKILL.md` (`2026-12-04-r1`)
11. `/Users/tisavo/Agent-Skills/skills/unit4-tile-and-waterproofing/SKILL.md` (`2026-12-04-r3`)
12. `/Users/tisavo/Agent-Skills/skills/trade-tile/SKILL.md` (`2026-12-04-r2`)
13. `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-11-30-r6`)
14. `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-03-r2`)
15. `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-04-r3`)
16. `/Users/tisavo/Agent-Skills/skills/interior-designer/SKILL.md` (`2026-12-04-r2`)
17. `/Users/tisavo/Agent-Skills/skills/renovation-governing-docs/SKILL.md` (`2026-12-04-r2`)
18. `/Users/tisavo/Agent-Skills/skills/unit4-wiki-lead/SKILL.md` (`2026-12-04-r6`)
19. `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/.agents/skills/frontend-design/SKILL.md` (`2026-12-03-r1`)

### Deterministic Specialist Briefs & Calculator Receipts Executed

- **`specialist_suite.py brief --json` hydrated (5 suites):** `millwork-paneling-moulding`, `architectural-paint-and-color`, `drywall-edwardian-plaster-and-acoustics`, `tile-setting-and-porcelain-fabrication`, `pre-closein-and-field-verification`.
- **`stick_yield_and_bay_solver.py` (re-run on Option A + `1/8"` silicone-deducted spans):**
  - `West 45.5" - 0.125" = 45.375"` (`2 × 11-3/4"` + `1 × 11-7/8"`, `closure_within_16th=true`).
  - `East 47.125" - 0.125" - 0.75" = 46.25" visible` (`2 × 12-1/16"` + `1 × 12-1/8"` + `3-1/4"` `E-S4`, `closure_within_16th=true`).
  - `South 32.625" - 0.75" = 31.875"` (`2 × 12-3/16"`, `rounded_sum_drift_in=0.0`); `South Alt 27.125" - 0.75" = 26.375"` (`1-bay 21-3/8"`, `2-bay 9-7/16"`, `rounded_sum_drift_in=0.0`).
  - `Sticks #01/#07/#17` (`47" + 45-3/8"` -> `2-7/8"` offcut), `#02/#08` (`31-7/8"` -> `63-1/2"` offcut for `3-1/4"` `E-S4` + `1-1/2"` cap rips), `#03–#06` (`10` `1×3` stiles + `2` full `27-1/8"` spares, `13-3/4"` offcuts), `#09–#16` (`1` stick/bay, `16-3/8"`–`17-1/4"` offcuts).
- **`cec_box_fill_and_clearance_check.py`:** `JB-BATH` `5× 12/2` = `25.31 / 42.0 cu in` (`passes=true`).
- **`board_shim_and_stc_assembly_calc.py`:** `0` stud shims, `GA-214 Level 5` skim under glancing window light.
- **`tile_layout_and_sliver_check.py`:** `43.0"` wet stop = `15` courses (`passes_all_sliver_gates=true`).
- **`subfloor_flatness_and_coating_spread_calc.py`:** `120 sq ft × 2 coats` = `0.75 gal` (`1 gal` whole-can purchase).

---

## 4. How to Change This Plan & Rebuild With Plain Google Chrome

1. **Edit the single shared source:** Update dimensions, rulings, cut-map rows, or materials rows in `plans/bathroom-wainscot/src/data/bathroom-wainscot.json` (and diagram layout in `plans/bathroom-wainscot/src/svg_diagrams.py` if geometry changes).
2. **Rebuild Stage 1 Builder Plan EN & ES HTMLs and PDFs via generator:**
   ```bash
   python3 -B plans/bathroom-wainscot/src/build_bathroom_wainscot.py
   ```
   Or rebuild directly from `plans/bathroom-wainscot/` with plain Google Chrome and zero special build tools (`plan-producer` §1.3):
   ```bash
   cd plans/bathroom-wainscot
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" \
     --print-to-pdf=Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf \
     Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" \
     --print-to-pdf=Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.pdf \
     Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html
   ```
3. **Run the 6-layer mechanical, closure, readability & DOM sheet checker (`0` findings required):**
   ```bash
   python3 -B plans/bathroom-wainscot/src/tools/check_bathroom_wainscot.py
   ```
