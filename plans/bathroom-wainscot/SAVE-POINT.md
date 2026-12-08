# Bathroom 43" Primed Pine Wainscot, Window/Door Casing & 28" Door — Save Point (Rev R5)

- **UTC Watermark (`date -u`):** `2026-12-08T06:14:43Z`
- **Bead:** `unit4-ctj` (Deliverable 2 — Bathroom Wainscot Builder Plan & DIY Teaching Guide, EN & ES)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/bathroom-wainscot-20261207`
- **Publication Status:** **HELD STAGED ONLY** on `origin/feat/bathroom-wainscot-20261207` (`0` merge to `main`). Awaiting owner review and explicit publish go per `[RUL-20261206-11]`, `[RUL-20261207-20]`, and `[RUL-20261207-40]`.
- **Governing Room Spec:** `bathroom/SPEC.md` (single shared plan data seed: `plans/bathroom-wainscot/src/data/bathroom-wainscot.json`).
- **Existing Interactive Onsite Module:** `plans/bathroom-wainscot/index.html` and `plans/bathroom-wainscot/bathroom-wainscot-app.js` preserved untouched so `#plan:bathroom-wainscot` interactive checks remain green.

---

## 1. Staged Deliverables & Cryptographic Digests

All four self-contained static HTML documents (inline programmatic `1:1` SVGs + inline `data:image/jpeg;base64` upright Unit 4 Bathroom photos, zero external network assets/scripts/stylesheets) and their plain-Chrome Letter-landscape (`11 × 8.5 in.` / `792 × 612 pt`) PDFs are generated from **one shared JSON source** (`src/data/bathroom-wainscot.json`):

| Deliverable | Kind & Language | Sheets / PDF Pages | Size (bytes) | Full `sha256` |
|---|---|---:|---:|---|
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html` | Builder Plan (EN) | `9` | `228,481` | `de84cfa8e1c8f20bd808f26199356b02ff2dfc49ae14c721cea450accf887771` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf` | Builder Plan PDF (EN) | `9` | `1,937,640` | `1488159f34e301c7f5aa2b54a207c36367a0bf3043d87ba0d5cb7d770c8fdf0e` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html` | Builder Plan (ES) | `9` | `228,352` | `b9be57da3f6b36fdb2a662b960cd8e2f3d9ff7213abfabe33dda7bebd4dc2e9e` |
| `Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.pdf` | Builder Plan PDF (ES) | `9` | `1,939,151` | `8527fde75f725586c0c5f608efd815d742a5ba754e346006e8e15fc17f8bb1b7` |
| `Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN.html` | DIY Teaching Guide (EN) | `10` | `173,393` | `cb04d493af12cbef2273d24407bdc86bbb47a3cc80dbf4687cbae13cb8fe7601` |
| `Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN.pdf` | DIY Teaching Guide PDF (EN) | `10` | `1,503,784` | `ee04cd8ed70ec70d415869edf149e1032c5e6fdd1eab8dcb03a22e1f02a3eef1` |
| `Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES.html` | DIY Teaching Guide (ES) | `10` | `172,532` | `508b5996901c71b444610ad8779b1a1dd97ea151384d9fb338730d8b4f76d827` |
| `Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES.pdf` | DIY Teaching Guide PDF (ES) | `10` | `1,493,269` | `7d15f31a51f57ceb4fa5046a177e67e0b6f54a4fce873e1c742a64b18b62afad` |

### Generator & Checker Sources (`plans/bathroom-wainscot/src/`)

| Source Path | Role | `sha256[:12]` |
|---|---|---|
| `src/data/bathroom-wainscot.json` | Single shared EN/ES geometry, cut-map, BOM & DIY steps seed | `1752911e80dd` |
| `src/data/bathroom-photos-b64.json` | Compressed EXIF-upright JPEG data URIs (`IMG_0792..0795`) | `93eeffe417e8` |
| `src/build_bathroom_wainscot.py` | Single-source HTML & headless-Chrome PDF generator | `d03a0fad7cfa` |
| `src/svg_diagrams.py` | All 10 measured programmatic `1:1` SVGs + DIY teaching SVGs | `9cff536ef038` |
| `src/tools/check_bathroom_wainscot.py` | Headless-Chrome fit, lettering (`>= 8pt`), overlap, hygiene & parity checker | `761e65c702f6` |

---

## 2. Locked Owner Rulings vs. Open / Parked Items

### Locked Rulings Applied in Rev R5

1. **`9-1/2"` Primed Solid Pine Baseboard & 100% `3/4"` Solid Pine Wainscot (`[RUL-20261207-31]`, `[RUL-20261207-40]`):**
   - Owner ruling (`"Yes, 9-1/2 pine"`): all three dry wainscot walls (`West`, `South pier`, `East`) use a **`9-1/2"` (`9.50"`) actual height × `3/4"` thick flat primed solid pine baseboard** set on `1/8"` composite floor shims above laid `12×24` Calacatta Gem floor tile (`#5093` Warm Gray `100%` silicone gunned LAST after enamel).
   - **Uniform `3/4"` (`0.75"`) S4S Primed Solid Pine** across the entire assembly (`0` MDF anywhere; retired `1×8` / `7-1/4"` / `29-1/4"` / `21/32"` MDF / `#163` alternates removed). Explicit stock check note warns that nominal `1×10` S4S is `9-1/4"` — purchase true `9-1/2" × 3/4"` primed pine baseboard stock (or rip `1×12` S4S pine to `9-1/2"`).
   - **Exact `43.00"` AFF Vertical Stack Closure:** `1/8"` floor shim (`0.00"`–`0.125"`) + `9-1/2"` pine base (`0.125"`–`9.625"` / `9-5/8"`) + `27-1/8"` `1×3` pine stiles (`9-5/8"`–`36-3/4"`) + `5-1/2"` `1×6` pine top rail (`36-3/4"`–`42-1/4"`) + `3/4" × 1-1/2"` pine cap nose (`42-1/4"`–`43.00"`) = **`43.000"` AFF exact** (flush with `43.00"` West wood windowsill).
   - **Inner `#8167` Solid Pine Bead Sight Openings (`1-1/16"` actual face -> deduct `2-1/8"`):** Sight height = **`25.00"`** exact; sight widths = `9-11/16"` West side bays (`9-3/4"` center bay), `10-1/4"` East bays, `10-7/16"` South 2-bay (`20.00"` South 1-bay alternate).
2. **Zero Ceiling Crown Molding (`[RUL-20261207-40]`):**
   - **`No crown molding (0 LF) locked per [RUL-20261207-40]`** — all ceiling crown removed from elevations, sections, sequence steps, DIY guide, and materials takeoff.
3. **Step-1 Open-Wall Hallway `H1 -> JB-BATH` Electrical Gate (`[RUL-20261207-36, -38]` + `2026-12-07 21:09 PT`):**
   - Prominently gated on `BW-01`, `BW-02`, `DIY-01`, and `DIY-03`: before closing or wainscoting the Bathroom wall, rough in Hallway horizontal outlet `H1` (`4"` band above `9-1/2"` Hallway baseboard on hallway `Face L`) and pull `YELLOW 12/2 (20A)` straight up the open Bathroom wall to attic `JB-BATH` (`42.0 cu in` metal box on shared Bathroom Circuit `#13`, `5× 12/2` = `25.31 / 42.0 cu in` PASS; `1×2` wood furring attic cable guards per `CEC 334.23` with `0` roof screws; `1/16"` nail plates; `CBC 718.2` top-plate firestop; licensed electrician confirms shared-circuit code note & LINE/LOAD tie-in at Dining Subpanel `BR120`).
4. **Window, Door, Blocking, Tile Stops & Electrical Trim Locks:**
   - Wet-zone window casing is **solid primed pine `1×6`** (`0` MDF, `0` tile inside casing zone, `43.00"` wood stool datum, `3/16"` jamb reveal).
   - `28" × 1-3/8"` Bathroom door swings **outward** into Hallway (`West` hinges, `East` privacy latch, `1/8"` uniform slab gap, `1×6` solid pine casing).
   - Surface-mount `B19` mirror cabinet (`15.75" × 23.62" × 3.54"`, SKU `W117828521`) over `50"`–`73.62"` AFF `2×6` blocking (`CL = 22-3/4"`, edges aligned over `W-S2` & `W-S3`).
   - `J-01` `1-5/8"` East furring (`35"`–`82-1/8"` S) converts `12"` bare drain center to `10"` finished rough-in; `1/2"` Mold-Guard drywall (`#313288`) hung with `0` stud shims (`0.08"` Easy Sand 45/90 `10"`–`12"` Level 5 feather to `0.42"` HardieBacker); `35"` Run C & Run D `AO 0025` `2"×6"` (`S4269`) surface bullnose (`0` metal/Schluter trim); `0` dimmers on `BSW`; `CEC 314.20` `0.00"` flush listed box extender on `T1` (`13"` AFF).
5. **Coatings & Sealant Chemistry Sequence (`trade-painting-finishes`):**
   - `2` coats pigmented shellac/oil primer on ALL cut pine end-grain and bottom edges **before nailing** -> `18ga` Type `304/316` stainless brads -> paintable elastomeric acrylic-urethane caulk on wood seams -> `2` finish coats waterborne alkyd satin/semi-gloss enamel **FIRST** -> `#5077` Frost & `#5093` Warm Gray `100%` silicone gunned **ONLY LAST** after enamel cure and grout dry time (`52–60°F`). **Never apply pure `100%` silicone under paint.**
6. **Toilet Check Parked (`[RUL-20261207-31]`):**
   - Toilet position, tank width, and pull/reset check (`[RUL-20261207-24]`) are parked for later check per Dec 7 owner ruling.

### Remaining Open Items Printed Honestly on Sheets (`OPEN`)

| ID | Item | Drawn Basis & Field Gate |
|---|---|---|
| `O1` | 3 pre-cut field clear spans | Hold cutting 18 pine sticks until `1×6` pine casings, `J-01` furring & `35"` bullnose tile stops are installed: `West = ____ in.` (`~45-1/2"`), `East = ____ in.` (`~47-1/8"`), `South pier = ____ in.` (`32-5/8"` 2-bay vs. `≈25"`–`27-1/8"` 1-bay alternate shown side-by-side on `BW-06` / `DIY-08`). |
| `O2` | Exact white color-drench paint shade & sheen percentages | One-white color drench is locked across walls, pine trim & ceiling; exact white shade and sheen percentages (Bath Matte upper walls/ceiling + waterborne alkyd Satin/Semi-Gloss pine wainscot/casings/door) remain open for owner sample check. |
| `O3` | `IMG_0792` recessed `B19` & `IMG_0795` `BSW` casing clearance | Confirm rectangular recessed cabinet seen in Dec 4 `IMG_0792` was removed for surface `B19` blocking, verify `B20-L/R` symmetry (`x=7-1/2"` & `x=38"`, `65"` AFF), and tape East door jamb to `BSW` 2-gang box (`____ in.`, need `>= 5-3/4"`) before nailing `1×6` door casing. |

---

## 3. Canonical Skills Loaded & Specialist Calculator Receipts (`[RUL-20261204-03]`)

### Canonical `SKILL.md` Files Loaded via `read_file` (17 Total)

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

### Deterministic Specialist Briefs & Calculator Receipts Executed

- **`specialist_suite.py brief --json` hydrated (5 suites):** `millwork-paneling-moulding`, `architectural-paint-and-color`, `drywall-edwardian-plaster-and-acoustics`, `tile-setting-and-porcelain-fabrication`, `pre-closein-and-field-verification`.
- **`stick_yield_and_bay_solver.py`:**
  - `bays --wall 45.5 --bays 3 --stile 2.5`: `bay_width_in=11.8333` (`11-13/16"` sides / `11-7/8"` center, `closure_within_16th=true`)
  - `bays --wall 47.125 --bays 3 --stile 2.5`: `bay_width_in=12.375` (`12-3/8"`, `drift=0.0`)
  - `bays --wall 32.625 --bays 2 --stile 2.5`: `bay_width_in=12.5625` (`12-9/16"`, `drift=0.0`)
  - `bays --wall 27.125 --bays 1 --stile 2.5`: `bay_width_in=22.125` (`22-1/8"`, `drift=0.0`); `--bays 2`: `bay_width_in=9.8125` (`9-13/16"`)
  - `sticks --pieces 27.125x12 --stock 96 --kerf 0.125 --end-trim 0.5`: `4` sticks (`pieces_plus_kerfs_in=81.625`, `13-3/4"`–`13-7/8"` offcut per stick; `11` required + `1` full spare `#12`)
  - `sticks` on `#01–#02`, `#07–#08`, `#17–#18` (`47.125x1,45.5x1,32.625x1`): `2` sticks per group (`2-5/8"` & `62-3/4"` offcuts; `3/4"×1-1/2"` cap noses & `3-1/4"` Method A SE corner stile rip from `#02` & `#08` `62-3/4"` offcuts)
  - `sticks` on `#09–#16` `#8167` bay beads (`27.125x2` + horizontal pair): `1` stick per bay (`15-5/8"`–`17-1/8"` offcuts)
- **`cec_box_fill_and_clearance_check.py box-fill --c12 10 --egcs 5 --box-vol 42.0`:** `passes=true`, `total_required_cu_in=25.31`, `spare_cu_in=16.69` (`JB-BATH` `#13`).
- **`closein_gate_and_scale_datum_calc.py`:** `HOLD_DO_NOT_COVER` active on open-wall rough-in items; `datum --wall-w 45.5 --wall-h 90 --x-in 22.75 --y-aff 43`: `x_pct=50.0, y_top_pct=52.222`.
- **`board_shim_and_stc_assembly_calc.py --plaster-in 0.50 --board-in 0.50 --glancing-light`:** `required_stud_furring_shim_in=-0.0625` (`0` shims), `recommended_ga214_finish_level=5`.
- **`tile_layout_and_sliver_check.py --span 43.0 --tile-h 2.94 --joint 0.0625`:** `15` courses, `starter_cut_in=1.97`, `top_cut_in=1.935`, `passes_all_sliver_gates=true`.
- **`subfloor_flatness_and_coating_spread_calc.py paint --sqft 120 --coats 2`:** `exact_gallons=0.75`, `purchase_whole_gallons=1`.

---

## 4. How to Change This Plan & Rebuild With Plain Google Chrome

1. **Edit the single shared source:** Update dimensions, rulings, cut-map rows, materials rows, or EN/ES DIY steps in `plans/bathroom-wainscot/src/data/bathroom-wainscot.json` (and diagram layout in `plans/bathroom-wainscot/src/svg_diagrams.py` if geometry changes).
2. **Rebuild all 4 self-contained HTMLs & PDFs:**
   ```bash
   python3 -B plans/bathroom-wainscot/src/build_bathroom_wainscot.py
   ```
   Or rebuild any individual HTML to PDF directly with plain Google Chrome and zero external tools:
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf="plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.pdf" \
     "file:///Users/tisavo/Code/unit4-wiki-pages/plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html"
   ```
3. **Run the mechanical & DOM sheet checker (`0` findings required):**
   ```bash
   python3 -B plans/bathroom-wainscot/src/tools/check_bathroom_wainscot.py
   ```
   Verified receipt on Rev R5:
   - `Builder-Plan_R5_EN`: `9` sheets · `9` PDF pages `(792, 612) pt` · `min HTML 10.80px` · `min SVG 11.07px` · `398` SVG labels · **`0` findings**
   - `Builder-Plan_R5_ES`: `9` sheets · `9` PDF pages `(792, 612) pt` · `min HTML 10.80px` · `min SVG 11.07px` · `398` SVG labels · **`0` findings**
   - `DIY-Guide_R5_EN`: `10` sheets · `10` PDF pages `(792, 612) pt` · `min HTML 10.80px` · `min SVG 11.15px` · `321` SVG labels · **`0` findings**
   - `DIY-Guide_R5_ES`: `10` sheets · `10` PDF pages `(792, 612) pt` · `min HTML 10.80px` · `min SVG 11.15px` · `321` SVG labels · **`0` findings**
   - Visual readback completed across all `38` rendered sheet PNGs.
