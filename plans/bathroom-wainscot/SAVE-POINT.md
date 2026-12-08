# Bathroom 43" Primed Pine Wainscot, Window/Door Casing & 28" Door — Save Point (Rev R5 · Stage 1 Base Builder Plan)

- **UTC Watermark (`date -u`):** `2026-12-08T06:53:01Z`
- **Bead:** `unit4-ctj` (Deliverable 2 — Stage 1: Base Builder Plan EN & ES; Stage 2 DIY Teaching Guide sequenced after Base Builder Plan clears independent review & publishes per owner sequencing order `2026-12-07 22:42:53 PT`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/bathroom-wainscot-20261207`
- **Publication Status:** **HELD STAGED ONLY** on `origin/feat/bathroom-wainscot-20261207` (`0` merge to `main`). Ready for independent Opus review and awaiting owner publish go per `[RUL-20261206-11]`, `[RUL-20261207-20]`, and `[RUL-20261207-40]`.
- **Governing Room Spec:** `bathroom/SPEC.md` (single shared plan data seed: `plans/bathroom-wainscot/src/data/bathroom-wainscot.json`).
- **Existing Interactive Onsite Module:** `plans/bathroom-wainscot/index.html` and `plans/bathroom-wainscot/bathroom-wainscot-app.js` preserved untouched so `#plan:bathroom-wainscot` interactive checks remain green.

---

## 1. Stage 1 Staged Deliverables & Cryptographic Digests (Base Builder Plan EN & ES)

Both self-contained static HTML documents (inline programmatic `1:1` SVGs + inline `data:image/jpeg;base64` **full uncropped `3:4` portrait (`510 × 680`) EXIF-upright Unit 4 Bathroom photos**, zero `object-fit: cover` clipping, zero external network assets/scripts/stylesheets) and their plain-Chrome Letter-landscape (`11 × 8.5 in.` / `792 × 612 pt`) PDFs are generated from **one shared JSON source** (`src/data/bathroom-wainscot.json`):

| Deliverable | Kind & Language | Sheets / PDF Pages | Size (bytes) | Full `sha256` |
|---|---|---:|---:|---|
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html` | Base Builder Plan (EN) | `9` | `346,956` | `f092a7c682590aab2bec058dd2ea93f4c57028bdc9c4b90826b346df17fa6107` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf` | Base Builder Plan PDF (EN) | `9` | `2,158,576` | `bfff68207016323eebef533925422342c724d03848639237020a45b9e6356e13` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html` | Base Builder Plan (ES) | `9` | `346,802` | `1c36e2ba566ad9ba3af9ee6952a64e21266cf43f64621cf802e8d46882a5d092` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.pdf` | Base Builder Plan PDF (ES) | `9` | `2,157,172` | `8f1d8476566087f5e9aeacfba773e1dc21040469e4ab151c7fe44e8598b08875` |

> **Stage 2 Sequencing Note (`2026-12-07 22:42:53 PT` owner ruling):** The redesigned visual DIY Teaching Guide (`EN` & `ES`) is intentionally deferred to Stage 2 and removed from Stage 1 PR scope so the Base Builder Plan clears independent review and publishes first.

### Generator & Checker Sources (`plans/bathroom-wainscot/src/`)

| Source Path | Role | `sha256[:12]` |
|---|---|---|
| `src/data/bathroom-wainscot.json` | Single shared EN/ES geometry, cut-map & BOM seed | `98bf8572bb73` |
| `src/data/bathroom-photos-b64.json` | Full uncropped `3:4` (`510 × 680`) EXIF-upright JPEG data URIs (`IMG_0792..0795`) | `f459d816f08f` |
| `src/build_bathroom_wainscot.py` | Single-source HTML & headless-Chrome PDF generator (Stage 1 Builder default) | `999713e02fa5` |
| `src/svg_diagrams.py` | All 10 measured programmatic `1:1` SVGs | `9cff536ef038` |
| `src/tools/check_bathroom_wainscot.py` | Headless-Chrome fit, lettering (`>= 8pt`), overlap, uncropped-photo (`3:4` ratio), hygiene & parity checker | `2269cc37888c` |

---

## 2. Locked Owner Rulings vs. Open / Parked Items

### Locked Rulings Applied in Rev R5

1. **`9-1/2"` Primed Solid Pine Baseboard & 100% `3/4"` Solid Pine Wainscot (`[RUL-20261207-31]`, `[RUL-20261207-40]`):**
   - Owner ruling (`"Yes, 9-1/2 pine"`): all three dry wainscot walls (`West`, `South pier`, `East`) use a **`9-1/2"` (`9.50"`) actual height × `3/4"` thick flat primed solid pine baseboard** set on `1/8"` composite floor shims above laid `12×24` Calacatta Gem floor tile (`#5093` Warm Gray `100%` silicone gunned LAST after enamel).
   - **Uniform `3/4"` (`0.75"`) S4S Primed Solid Pine** across the entire assembly (`0` MDF anywhere; retired `1×8` / `7-1/4"` / `29-1/4"` / `21/32"` MDF / `#163` alternates removed). Explicit stock check warns that nominal `1×10` S4S is `9-1/4"` — purchase true `9-1/2" × 3/4"` primed pine baseboard stock (or rip `1×12` S4S pine to `9-1/2"`).
   - **Exact `43.00"` AFF Vertical Stack Closure:** `1/8"` floor shim (`0.00"`–`0.125"`) + `9-1/2"` pine base (`0.125"`–`9.625"` / `9-5/8"`) + `27-1/8"` `1×3` pine stiles (`9-5/8"`–`36-3/4"`) + `5-1/2"` `1×6` pine top rail (`36-3/4"`–`42-1/4"`) + `3/4" × 1-1/2"` pine cap nose (`42-1/4"`–`43.00"`) = **`43.000"` AFF exact** (flush with `43.00"` West wood windowsill).
   - **Inner `#8167` Solid Pine Bead Sight Openings (`1-1/16"` actual face -> deduct `2-1/8"`):** Sight height = **`25.00"`** exact; sight widths = `9-11/16"` West side bays (`9-3/4"` center bay), `10-1/4"` East bays, `10-7/16"` South 2-bay (`20.00"` South 1-bay alternate).
2. **Zero Ceiling Crown Molding (`[RUL-20261207-40]`):**
   - **`No crown molding (0 LF) locked per [RUL-20261207-40]`** — all ceiling crown removed from elevations, sections, sequence steps, and materials takeoff.
3. **Step-1 Open-Wall Hallway `H1 -> JB-BATH` Electrical Gate (`[RUL-20261207-36, -38]` + `2026-12-07 21:09 PT`):**
   - Prominently gated on `BW-01` and `BW-02`: before closing or wainscoting the Bathroom wall, rough in Hallway horizontal outlet `H1` (`4"` band above `9-1/2"` Hallway baseboard on hallway `Face L`) and pull `YELLOW 12/2 (20A)` straight up the open Bathroom wall to attic `JB-BATH` (`42.0 cu in` metal box on shared Bathroom Circuit `#13`, `5× 12/2` = `25.31 / 42.0 cu in` PASS; `1×2` wood furring attic cable guards per `CEC 334.23` with `0` roof screws; `1/16"` nail plates; `CBC 718.2` top-plate firestop; licensed electrician confirms shared-circuit code note & LINE/LOAD tie-in at Dining Subpanel `BR120`).
4. **Full Uncropped Site Reference Photos (`IMG_0792..0795` on `BW-03`, `BW-04`, `BW-05`):**
   - All four real Unit 4 Bathroom site photos render at full uncropped `3:4` portrait (`object-fit: contain`, verified mechanically against `naturalWidth / naturalHeight == 0.750` in headless Chrome) with floor-to-ceiling landmark callouts.
5. **Window, Door, Blocking, Tile Stops, Electrical Trim & Coatings Chemistry Locks:**
   - Wet-zone window casing is **solid primed pine `1×6`** (`0` MDF, `0` tile inside casing zone, `43.00"` wood stool datum, `3/16"` jamb reveal).
   - `28" × 1-3/8"` Bathroom door swings **outward** into Hallway (`West` hinges, `East` privacy latch, `1/8"` uniform slab gap, `1×6` solid pine casing).
   - Surface-mount `B19` mirror cabinet (`15.75" × 23.62" × 3.54"`, SKU `W117828521`) over `50"`–`73.62"` AFF `2×6` blocking (`CL = 22-3/4"`, edges aligned over `W-S2` & `W-S3`).
   - `J-01` `1-5/8"` East furring (`35"`–`82-1/8"` S) converts `12"` bare drain center to `10"` finished rough-in; `1/2"` Mold-Guard drywall (`#313288`) hung with `0` stud shims (`0.08"` Easy Sand 45/90 `10"`–`12"` Level 5 feather to `0.42"` HardieBacker); `35"` Run C & Run D `AO 0025` `2"×6"` (`S4269`) surface bullnose (`0` metal/Schluter trim); `0` dimmers on `BSW`; `CEC 314.20` `0.00"` flush listed box extender on `T1` (`13"` AFF).
   - `2` coats pigmented shellac/oil primer on ALL cut pine end-grain before nailing -> `18ga` Type `304/316` stainless brads -> paintable acrylic-urethane caulk on wood seams -> `2` finish coats waterborne alkyd enamel **FIRST** -> `#5077` Frost & `#5093` Warm Gray `100%` silicone **ONLY LAST** (`0%` silicone under paint).
   - Toilet position, tank width, and pull/reset check (`[RUL-20261207-24]`) are parked for later check per `[RUL-20261207-31]`.

### Remaining Open Items Printed Honestly on Sheets (`OPEN`)

| ID | Item | Drawn Basis & Field Gate |
|---|---|---|
| `O1` | 3 pre-cut field clear spans | Hold cutting 18 pine sticks until `1×6` pine casings, `J-01` furring & `35"` bullnose tile stops are installed: `West = ____ in.` (`~45-1/2"`), `East = ____ in.` (`~47-1/8"`), `South pier = ____ in.` (`32-5/8"` 2-bay vs. `≈25"`–`27-1/8"` 1-bay alternate shown side-by-side on `BW-06`). |
| `O2` | Exact white color-drench paint shade & sheen percentages | One-white color drench is locked across walls, pine trim & ceiling; exact white shade and sheen percentages (Bath Matte upper walls/ceiling + waterborne alkyd Satin/Semi-Gloss pine wainscot/casings/door) remain open for owner sample check. |
| `O3` | `IMG_0792` recessed `B19` & `IMG_0795` `BSW` casing clearance | Confirm rectangular recessed cabinet seen in Dec 4 `IMG_0792` was removed for surface `B19` blocking, verify `B20-L/R` symmetry (`x=7-1/2"` & `x=38"`, `65"` AFF), and tape East door jamb to `BSW` 2-gang box (`____ in.`, need `>= 5-3/4"`) before nailing `1×6` door casing. |

---

## 3. Canonical Skills Loaded & Specialist Calculator Receipts (`[RUL-20261204-03]`)

### Canonical & Workspace `SKILL.md` Files Loaded via `read_file` (18 Total)

1. `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-06-r2`)
2. `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-07-r1`)
3. `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-06-r3`)
4. `/Users/tisavo/Agent-Skills/skills/millwork-paneling-moulding/SKILL.md` (`2026-12-04-r3`)
5. `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-07-r1`)
6. `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-04-r4`)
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
18. `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/.agents/skills/frontend-design/SKILL.md` (`2026-12-03-r1`)

### Deterministic Specialist Briefs & Calculator Receipts Executed

- **`specialist_suite.py brief --json` hydrated (5 suites):** `millwork-paneling-moulding`, `architectural-paint-and-color`, `drywall-edwardian-plaster-and-acoustics`, `tile-setting-and-porcelain-fabrication`, `pre-closein-and-field-verification`.
- **`stick_yield_and_bay_solver.py`:** `West 45.5"` (`11-13/16"` / `11-7/8"`), `East 47.125"` (`12-3/8"`), `South 32.625"` (`12-9/16"`), `South 27.125"` (`22-1/8"` 1-bay / `9-13/16"` 2-bay), `Stiles 27.125x12` (`4` sticks, `13-3/4"` offcuts, `11 + 1` spare), `Base/Rail/Cove` (`2` sticks/group), `#8167 Beads #09–#16` (`1` stick/bay).
- **`cec_box_fill_and_clearance_check.py`:** `JB-BATH` `5× 12/2` = `25.31 / 42.0 cu in` (`passes=true`, `spare=16.69 cu in`).
- **`closein_gate_and_scale_datum_calc.py`:** `HOLD_DO_NOT_COVER` active; `datum` `(22.75", 43")` on `45.5"×90"` = `(50.0%, 52.222%)`.
- **`board_shim_and_stc_assembly_calc.py`:** `0` stud shims, `GA-214 Level 5` under glancing window light.
- **`tile_layout_and_sliver_check.py`:** `43.0"` wet stop = `15` courses (`1.97"` starter, `1.935"` top, `passes_all_sliver_gates=true`).
- **`subfloor_flatness_and_coating_spread_calc.py`:** `120 sq ft × 2 coats` = `0.75 gal` (`1 gal` whole-can purchase).

---

## 4. How to Change This Plan & Rebuild With Plain Google Chrome

1. **Edit the single shared source:** Update dimensions, rulings, cut-map rows, or materials rows in `plans/bathroom-wainscot/src/data/bathroom-wainscot.json` (and diagram layout in `plans/bathroom-wainscot/src/svg_diagrams.py` if geometry changes).
2. **Rebuild Stage 1 Base Builder Plan EN & ES HTMLs and PDFs:**
   ```bash
   python3 -B plans/bathroom-wainscot/src/build_bathroom_wainscot.py
   ```
   Or rebuild directly with plain Google Chrome and zero external tools:
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf="plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf" \
     "file:///Users/tisavo/Code/unit4-wiki-pages/plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html"
   ```
3. **Run the mechanical, uncropped-photo & DOM sheet checker (`0` findings required):**
   ```bash
   python3 -B plans/bathroom-wainscot/src/tools/check_bathroom_wainscot.py
   ```
   Verified receipt on Rev R5 Stage 1:
   - `Builder-Plan_R5_EN`: `9` sheets · `9` PDF pages `(792, 612) pt` · `min HTML 10.73px` · `min SVG 11.07px` · `398` SVG labels · uncropped `3:4` photos verified · **`0` findings**
   - `Builder-Plan_R5_ES`: `9` sheets · `9` PDF pages `(792, 612) pt` · `min HTML 10.73px` · `min SVG 11.07px` · `398` SVG labels · uncropped `3:4` photos verified · **`0` findings**
