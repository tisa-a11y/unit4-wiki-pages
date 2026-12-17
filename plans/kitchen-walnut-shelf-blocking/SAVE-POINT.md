# Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan · Builder Plan R1 (EN) & Guided Plan R1 (EN) · SAVE POINT

- **Status:** **STAGED, waiting for Tisa's review.** Not a cut, order, or install release. English only (`_ES` waits for Tisa's publish go). Not merged to `main`, not published. Both `builder-en` (7 Letter landscape sheets) and `guided-en` (7 Letter portrait sheets / 7 mobile parts) are updated in lockstep to Tisa's direct `2026-12-17 01:27–02:47 PT` rulings in this session.
- **Location:** `tisa-a11y/unit4-wiki-pages`, branch `kitchen-walnut-shelf-blocking-plan` (Draft PR `#70`).
- **Work-record task:** Bead `unit4-qc9` (Guided Plan sub-bead `unit4-6c7`).
- **Watermark (`date -u`):** `2026-12-17T11:04:00Z` (`2026-12-17 03:04 PT`).
- **Producers:** `plan-producer` (`2026-12-16-r36`) + `unit4-plan-producer` (`2026-12-16-r17`).
- **Authors / Runtimes:**
  - **Builder Plan R1 initial draft (2026-12-16 18:46–19:35 PT):** Anthropic, Claude Code subagent, Claude Opus 5.5 (`claude-opus-5-5`), coordinated by Unit 4 PM seat (Claude Code, Claude Fable 5.2).
  - **Builder Plan & Guided Plan R1 (EN) human-readability, owner-spec review, and direct owner-ruling revision (2026-12-16 23:15 PT – 2026-12-17 02:18 PT):** Google, Antigravity desktop app, **Gemini 4 Carbon (High)** (`conversationId: d096e744-5482-4964-ab1c-47d6599a9ef9`).
- **Plan type pages read against (`plan-producer/references/plan-type-specs.md`):** `1. Builder Plan`, `2. Guided Plan`, and `What all three plans share`.

---

## 1. Files

| File | Edition & Pages | SHA-256 |
|---|---|---|
| `builder-en.html` | Builder Plan R1 (EN), 7 sheets | `fd4c74409717f9ef963454417583c32120ba6b7b3b04c6efa5272e06e8172524` |
| `builder-en.pdf` | Builder Plan R1 PDF, 7 Letter landscape pages | `1ef31169b3a3515f8e92555f3037aad18e43fe01d64074fdeec8fcc52d8c21d7` |
| `src/build_shelf_blocking_plan.py` | Shared geometry `D` + Builder Plan HTML/PDF generator & DOM sheet audit | `42b3985ea5b9c977e0a65a8b42922c7283b0dfda5fbdd16a28406f97d27eddeb` |
| `guided-en.html` | Guided Plan R1 (EN), 7 mobile parts / 7 sheets (`14` concise steps) | `2a04cd057d4a23c399adeae47562cae4f1a328f1f7cd113093cbf5babcecaa18` |
| `guided-en.pdf` | Guided Plan R1 PDF, 7 Letter portrait pages | `2a8532d4273e8eed553c3b595685373895b2e9de0fb52582f280605258ca9c07` |
| `src/build_guided_shelf_blocking_plan.py` | Guided Plan HTML/PDF generator (imports `D` from `build_shelf_blocking_plan.py`) + print & `390×844` audit | `0f8a2bb6918d3184996b6c2a30d12a6d7ba11295ecb5e6e77b94dd94bb7dbc64` |
| `assets/pie-safe-top-slit.jpg` | Whole upright close-up of the top of the old pie safe (Builder Sheet 5 & Guided Part 1) | `6c765a11c1e61791643eb964af972f8bcdc2cec8d97ae86fed0b396ac7e1ebc8` |
| `assets/foam-backer-rod-example.jpg` | Component example photo: flexible grey closed-cell foam backer rod (Builder Sheet 5 & Guided Part 1 Step 2) | `fe8514fc83f20eb92a93299c584492042c9a86f1da04beb7386a96a90b58901a` |
| `assets/mount-opt1-steel-rods.jpg` | Real-life example photo: Option 1 concealed steel rod bar sliding into solid wood shelf (Builder Sheet 6 & Guided Part 5) | `6f888371ab6436611636d0860bd70720e1d6d97a49513240eabd628d63a40e2d` |
| `assets/mount-opt2-aluminum-rail.jpg` | Real-life example photo: Option 2 extruded aluminum rail in routed back slot + bottom set screw (Builder Sheet 6 & Guided Part 5) | `21ae98f624d3ade9c9ec2816ccfa21ae7ee893947b32bb752cec0a346004922a` |
| `assets/mount-opt3-brass-brackets.jpg` | Real-life example photo: Option 3 solid cast brass under-shelf L-bracket mounted on wall (Builder Sheet 6 & Guided Part 5) | `34b040021b0034e5164b601333e766befe4ed43bb24c9b439ecfca6551a314d9` |
| `assets/south-wall-2026-11-21.jpg` | Resized open-stud wall photo (`IMG_6104`, retained in `assets/`, not printed on sheets) | `6861f62e5cb41ceb03e26dc571bcb6780507840d82dc5df9af862b4f4c4958c9` |

---

## 2. Locked (Settled Facts & Direct Owner Rulings, Including `2026-12-17 01:27–01:58 PT`)

- **Upfront `Highlights` section on Sheet 1 / Start Here (Tisa, `2026-12-17 01:37:50 PT`):**
  1. **3 walnut shelves:** bottoms settled at `54 in.`, `68-1/4 in.`, and `82-1/2 in.` above the finished floor (`+ ~3/4 in.` floor build-up from bare subfloor = `54-3/4`, `69`, `83-1/4 in.`); solid American black walnut with matte clear waterborne or hardwax-oil finish; drawn `11 in.` deep and `1-3/4 in.` thick (depth and thickness open with mounting).
  2. **3 open mounting options with real-life example photos (Tisa, `2026-12-17 02:46:39 PT`: *"i want real life photos of examples of the mounting options"*; owner chooses later; zero option labelled Recommended):** concealed steel rods, aluminum interlocking rail, or exposed cast brass brackets — each illustrated with an authentic real-life camera photograph on Builder Sheet 6 and Guided Part 5.
  3. **`2-1/2 in.` gap on either side (Tisa, `2026-12-17 01:27:35 PT`: *"the builder plan is wrong. there's supposed to be gaps between both the cabinet and the window casing"*):** settled `2-1/2 in.` clear gap between the shelves and the `24 in.` SE corner upper cabinet (shelves start at `26-1/2 in.`) AND `2-1/2 in.` clear gap between the shelves and the outer left edge of the window casing (`~66 in.` shelf right end once `~68-1/2 to 69-1/2 in.` window casing is installed and measured; shelf length `~39-1/2 to 40 in.`). The scribed `0 in.` butt-joint alternative is retired.
  4. **Pie safe top gap sealed first (`[RUL-20261216-12]` + Tisa, `2026-12-17 01:39–01:58 PT`):** making the two-story-high exterior pocket 100% moisture-tight cannot be guaranteed, so seal the small, non-uniform top gap from inside before blocking and drywall go in — **push flexible closed-cell foam backer rod into the top gap first** (example photo included; **zero rigid wood filler strip**, zero spray foam alone, zero lid/flashing tape), run an exterior polyurethane sealant bead over it to keep rain from adding excess moisture, and **leave the three round left-side vents open** so air circulates and any moisture can evaporate and escape. **Zero invented `"new cover wall"` diagram or instructions** (the south wall studs in front of the pie safe are already framed).
- **Localized hardware blocking zones ONLY + site wood scraps (Tisa, `2026-12-17 01:31–01:35 PT`):**
  - Block **only the localized zones where mounting hardware lands**, never full-width horizontal bars across the row:
    - **Left (`29 to 36 in.`) & Right (`56-1/2 to 63-1/2 in.`):** `46 to 56-1/2 in.`, `60-1/4 to 70-3/4 in.`, and `74-1/2 to 85 in.` above the finished floor (covers ends/outer rods of the `34 in.` steel bar and `34–36 in.` aluminum rail, plus the `7-3/8 in.` lower legs of the two `~33 in.` & `~59 in.` cast brass brackets).
    - **Mid patches (`43-1/2 to 49 in.`):** `52-1/2 to 56-1/2 in.`, `66-3/4 to 70-3/4 in.`, and `81 to 85 in.` above the finished floor (covers center rod / middle rail screws around the `46-1/4 in.` shelf centerline).
  - **Use solid wood scraps already on site** (crew decides lumber pieces; only block where an existing stud does not already cover a zone; nothing to buy for blocking wood).
  - **Calm, non-overwhelming step layout & self-orienting landmark wording (Tisa, `2026-12-17 02:47:38 PT` with screenshot of Step 4: *"overwhelming and orientation wording is confusing"*):** replaced the 24-cell `"From southeast corner"` / dual-column table in Guided Part 2 with two calm steps — Step 4 pulls from the **`0 in.` left corner toward the window** (3 lines: Left `29–36 in.`, Center `43-1/2–49 in.`, Right `56-1/2–63-1/2 in.`), and Step 5 stands the tape on a `~3/4 in.` flooring scrap to mark two 3-line height boxes (`Left & Right columns` vs `Center column`). Both zoomed blocking drawings start visibly at **`0 in.` left corner** (`0 to 76/78 in.`) instead of a cropped `14 in.` offset.
  - **Lean trade instructions:** zero carpentry/drywall how-to lectures (`"leave room for drywall"`, `"flush with rough-sawn studs"`, `svg_stud_flush`), and zero `"lead-safe prep kit"` lectures (crew has Festool extractors and knows how to prep).
- **No existing wall moulding (`[RUL-20261216-10, -11]`):** walls and ceiling demoed to framing; new `4 in.` painted perimeter ceiling crown (`117-1/2 to 121-1/2 in. AFF`) drawn as locked top-of-wall context on Builder Sheet 2 and Guided Start Here.
- **Sink-wall counter outlets (`42 in. AFF` settled):** horizontal GFCI counter outlets settled at `42 in. AFF`, field-set near `~30 in.` (`<= 38 in.`) and `~55 in.` (`>= 48 in.`), `>= 4 in.` clear of brass-bracket lines.

---

## 3. OPEN (Printed as Open)

1. **Shelf mounting hardware (Owner, later — zero option labelled Recommended):** Option 1 concealed steel rods (`SHF160856`, `34 in.`), Option 2 aluminum interlocking rail (Hovr Classic/Slim, `34–36 in.`), or Option 3 exposed cast brass L-brackets (`9-7/8 x 7-3/8 in.`, 6 total).
2. **Shelf depth & thickness (Owner, with mounting choice):** `11 in.` drawn (`10-3/4 to 11-1/4 in.` S4S, or `10 in.`); `1-3/4 in.` drawn (`1-3/4 to 2 in.` for rods; `1-1/4 to 1-1/2 in.` for rail or brass). For thinner shelves, confirm whether bottom faces (`54 / 68-1/4 / 82-1/2 in.`, recommended to match `54 in.` corner upper) or top faces hold.
3. **Field checks on site:** floor build-up (`~3/4 in.` scrap check), foam backer rod diameter & polyurethane sealant pick + window-base dark-wood moisture check, stud centers (`26 to 66 in.`), pipe near `20 in.`, horizontal counter outlet stations at `42 in. AFF`, installed window casing outer left edge (`~68-1/2 to 69-1/2 in.`, setting exact shelf cut length with `2-1/2 in.` gaps on both sides), and SE corner to rear-door casing (`114 in.` vs `115 in.`).

---

## 4. Checks Run

1. **Automated print & readability checkers (`0` findings on both files):**
   - `python3 tools/check_print_sheets.py plans/kitchen-walnut-shelf-blocking/builder-en.html`: **`PRINT SHEETS PASS (0 findings) {}`**.
   - `python3 tools/check_print_sheets.py plans/kitchen-walnut-shelf-blocking/guided-en.html`: **`PRINT SHEETS PASS (0 findings) {}`**.
   - `python3 plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py`: **`SHEET AUDIT: PASS`** (`7 sheets · min HTML 12px · min SVG 11.5px · 118 SVG labels · external=none · banned=none · DOM findings=0`).
   - `python3 plans/kitchen-walnut-shelf-blocking/src/build_guided_shelf_blocking_plan.py`: **`GUIDED PLAN AUDIT: PASS`** (`7 sheets · min HTML 8.5pt · min SVG 8.36pt · external=none · banned=none · step_skus=none · multi_meas=none · print_findings=0 · mobile_findings=0`).
2. **`390×844` Mobile Page-Usefulness Audit (`plan-producer/references/page-usefulness-audit.md`):**
   - Viewport `390×844`: `scrollWidth = 390 / 390 px` (`0` horizontal overflow; `0` split `.nb` fractions; all SVG labels `>= 10.46 px` without zoom).

| Part / Page (`guided-en.html`) | Purpose (one line) | Screens (`actual / target`) | Controls (`actual / target`) | Words (`actual / target`) | Min Mobile SVG (`px`) | Verdict |
|---|---|---:|---:|---:|---:|---|
| `Part 0 · Start Here` (Page 1) | Finished window-wall design with `2-1/2 in.` end gaps, 4-bullet Highlights, plain left-corner datum, and 3 holds | `1.09 / 1.50` (`920 px`) | `0 / 6` | `342 / 450` | `10.78` | **PASS** |
| `Part 1 · Seal the pie safe top gap` (Page 2) | Clean top gap, push closed-cell foam backer rod in first (with example photo), seal over it, leave vents open (Steps 1–3) | `1.62 / 2.50` (`1371 px`) | `0 / 10` | `425 / 600` | `10.86` | **PASS** |
| `Part 2 · Block the hardware zones` (Page 3) | Pull from `0 in.` left corner for 3 columns, stand tape on flooring scrap for 3 shelf heights, fasten site scraps (Steps 4–6) | `1.64 / 2.50` (`1381 px`) | `0 / 10` | `514 / 700` | `10.46` | **PASS** |
| `Part 3 · Open-wall check` (Page 4) | Write down installed blocking patches, stud centers, `42 in.` outlets & pipe from `0 in.` left corner (Steps 7–9) | `0.91 / 2.50` (`770 px`) | `0 / 10` | `270 / 500` | `10.78` | **PASS** |
| `Part 4 · Close in` (Page 5) | Confirm 3 pre-drywall checks and close south wall with `1/2 in.` drywall and paint (Steps 10–11) | `0.69 / 2.50` (`581 px`) | `0 / 10` | `232 / 450` | `10.70` | **PASS** |
| `Part 5 · Shelves last` (Page 6) | Real-life example photos of all 3 open mounting choices, measure window trim for `2-1/2 in.` gaps both sides, mount (Steps 12–14) | `2.00 / 2.50` (`1687 px`) | `0 / 10` | `585 / 650` | `10.78` | **PASS** |
| `Shopping List` (Page 7) | Site-stock-first check (blocking uses site wood scraps), foam backer rod + sealant, and 3 open hardware candidates | `1.11 / 1.50` (`941 px`) | `0 / 6` | `406 / 500` | `11.04` | **PASS** |

3. **Visual Eye Inspection of All 14 PDF Pages:** Rasterized all 7 Builder pages and all 7 Guided pages at 150 DPI via macOS `CoreGraphics` and inspected every page by eye (`0` overlap, overflow, clipping, or z-order occlusion).
4. **Peer Session Readability Handoff (`2026-12-17 02:18 PT`):** Sent full 4-layer readability, print-sheet, Playwright `390×844` DOM audit, and `CoreGraphics` PDF rasterizer checklist directly to Antigravity session `ccb5bac2-9b83-41f3-a8be-1c27bf89938c` per Tisa's instruction.

---

## 5. How to Change This Plan

```bash
python3 plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py
python3 plans/kitchen-walnut-shelf-blocking/src/build_guided_shelf_blocking_plan.py
```
Inspect every rendered PDF page as an image, update hashes in `SAVE-POINT.md`, and commit and push to `kitchen-walnut-shelf-blocking-plan`.
