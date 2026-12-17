# Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan · Builder Plan R1 (EN) & Guided Plan R1 (EN) · SAVE POINT

- **Status:** **STAGED, waiting for Tisa's review.** Not a cut, order, or install release. English only (`_ES` waits for Tisa's publish go). Not merged to `main`, not published. **Sequencing note (`2026-12-17T08:08:52Z`):** Guided Plan R1 (`guided-en.html` / `guided-en.pdf`, commit `73a8cff`) is **paused and set aside untouched** while the Builder Plan completes human-readability and owner-spec review first; Guided Plan text will be synced once the Builder Plan passes.
- **Location:** `tisa-a11y/unit4-wiki-pages`, branch `kitchen-walnut-shelf-blocking-plan` (Draft PR `#70`).
- **Work-record task:** Bead `unit4-qc9` (Guided Plan sub-bead `unit4-6c7` paused).
- **Watermark (`date -u`):** `2026-12-17T08:24:02Z` (`2026-12-17 00:24 PT`).
- **Producers:** `plan-producer` (`2026-12-16-r36`) + `unit4-plan-producer` (`2026-12-16-r17`).
- **Authors / Runtimes:**
  - **Builder Plan R1 initial draft (2026-12-16 18:46–19:35 PT):** Anthropic, Claude Code subagent, Claude Opus 5.5 (`claude-opus-5-5`), coordinated by Unit 4 PM seat (Claude Code, Claude Fable 5.2).
  - **Builder Plan `plan-producer` r36 conformance (`7ca2f6c`), Guided Plan R1 draft (`73a8cff`, set aside), and Builder Plan human-readability + owner-spec self-review pass (2026-12-16 23:15 PT – 2026-12-17 00:24 PT):** Google, Antigravity desktop app, **Gemini 4 Carbon (High)** (`conversationId: d096e744-5482-4964-ab1c-47d6599a9ef9`).
- **Plan type pages read against (`plan-producer/references/plan-type-specs.md`):** `1. Builder Plan`, `2. Guided Plan`, and `What all three plans share`.
- **Not yet done (`plan-producer` §6):** PM eye-check & staged presentation to Tisa at review start, three-role review (`Records`, `Build`, `Reader`), Interactive Plan, and Mexican Spanish translation on publish go. No served iPhone preview route currently exists for unmerged staged plan pages (`unit4-plan-producer` overlay note).

---

## 1. Files

| File | Edition & Pages | SHA-256 |
|---|---|---|
| `builder-en.html` | Builder Plan R1 (EN), 7 sheets | `9e9a18c7ad4f119eafa0172688f8ee1500e7f36241f994aa5c50364a04796f79` |
| `builder-en.pdf` | Builder Plan R1 PDF, 7 Letter landscape pages | `8f4e27765fe585b48b63d6071c634e2db0ad2f74b4304a7069d9399681d9d19c` |
| `src/build_shelf_blocking_plan.py` | Shared geometry `D` + Builder Plan HTML/PDF generator & DOM sheet audit | `9e470f3a38b39bd90c0dadf91596763088f535bd70a13241c7f6f9324fc4a727` |
| `guided-en.html` | Guided Plan R1 (EN), 7 mobile parts / 8 sheets *(paused at `73a8cff`)* | `ace35ceb1c095cf6167a9ffad84f1f5765c7fc1fbf065fc0bdb048919f86a6e4` |
| `guided-en.pdf` | Guided Plan R1 PDF, 8 Letter portrait pages *(paused at `73a8cff`)* | `3d7bc4a3f66bb6f8ef92f5cfe6eea716c45c0f661a4344780481c35d14f7d091` |
| `src/build_guided_shelf_blocking_plan.py` | Guided Plan HTML/PDF generator *(paused at `73a8cff`)* | `2b5ecfb6bd82e021228977e6b5a56cdbf9252823ff200d74818e42bb1966650d` |
| `assets/pie-safe-top-slit.jpg` | Whole upright close-up of the top of the old pie safe (embedded in Builder Sheet 5 & Guided Part 1) | `6c765a11c1e61791643eb964af972f8bcdc2cec8d97ae86fed0b396ac7e1ebc8` |
| `assets/south-wall-2026-11-21.jpg` | Resized open-stud wall photo (`IMG_6104`, retained in `assets/`, not printed on sheets) | `6861f62e5cb41ceb03e26dc571bcb6780507840d82dc5df9af862b4f4c4958c9` |

---

## 2. Locked (Settled Facts & Owner Rulings)

- **Binding order of work (Tisa, 2026-12-16):** (1) seal the pie safe top slit from inside while leaving its three round side vents open; (2) install the wood blocking; (3) open-wall check; (4) close in; (5) shelves last.
- **Pie safe owner rules (`[RUL-20261216-12]`, 2026-12-16 18:23–18:51 PT, `continuity/CURRENT-DECISIONS.md` §B & `kitchen/SPEC.md` ll. 117, 161):** seal the full-width top slit against rain strictly from inside the kitchen before closing the wall (exterior is 2 stories up; no outside work), inspect and repair any water-entry damage near the window base first, keep the three round left-side vents open for cavity airflow, and build the new cover wall air-tight (`1/2 in.` drywall, `0` stud shims, taped/sealed seams and perimeter) to keep outside air out of the kitchen.
- **No existing wall moulding (`[RUL-20261216-10]`, `[RUL-20261216-11]`):** kitchen walls and ceiling were fully demoed to framing; no picture rail or old trim remains. New `4 in.` painted perimeter ceiling crown (`117-1/2 to 121-1/2 in.` above the finished floor) is drawn as locked top-of-wall context on Sheet 2 (`kitchen/SPEC.md` ll. 229–230).
- **Three solid American black walnut open shelves (heights, wood species/finish & window clearance settled; mounting, depth, thickness & left-end open):** matte clear waterborne or hardwax-oil finish; bottoms settled at `54 in.`, `68-1/4 in.`, and `82-1/2 in.` above the finished floor (`54-3/4 in.`, `69 in.`, and `83-1/4 in.` off bare subfloor at `3/4 in.` estimated floor build-up); drawn at `26-1/2 in.` to about `66 in.` from the southeast corner (`11 in.` deep, `1-3/4 in.` thick drawn; tops `55-3/4 in.`, `70 in.`, `84-1/4 in.`); never butt `0 in.` against window casing or sill horns (`kitchen/SPEC.md` ll. 166–170).
- **Pre-drywall wood blocking:** three horizontal rows of `2x6` framing lumber laid flat (`1-1/2 in.` deep, `5-1/2 in.` tall), room face flush with stud faces within `1/16 in.`, `24 in.` to `70 in.` from the southeast corner, fastened with `#10 x 3 in.` structural wood screws; row centers `54-3/4 in.`, `69 in.`, and `83-1/4 in.` above the finished floor (`52 to 57-1/2 in.`, `66-1/4 to 71-3/4 in.`, `80-1/2 to 86 in.` above the finished floor; add about `3/4 in.` floor build-up from bare subfloor); plus lower `2x6` blocks under Row 1 (`46 to 52 in.` above the finished floor across `31–35 in.` and `57–61 in.`) so exposed brass brackets remain viable (`kitchen/SPEC.md` ll. 164, 172).
- **Sink-wall counter outlet height (`kitchen/SPEC.md` ll. 171, 238; `electrical/SPEC.md` ll. 56, 115; `CURRENT-DECISIONS.md` §B l. 212):** horizontal GFCI counter outlets settled at `42 in.` above the finished floor (`2 in.` above the `40 in.` stone upstand, replacing `44 in.`); exact left-right stations (`~30 in.` and `~55 in.`, first `<= 38 in.`, second `>= 48 in.`, `<= 48 in.` apart) are field-set on site (`>= 4 in.` off any brass-bracket line).

---

## 3. OPEN (Printed as Open on Builder Plan Sheets 1, 3, 5, 6 & 7)

1. **Shelf mounting hardware (Owner, later — zero option labelled Recommended per owner rule):** concealed steel rods (`Option 1 (OPEN)`, candidate Shelfology Aksel HD `34 in.`, `SHF160856`, centreline `~46-1/4 in.`, optional `1/4 to 3/8 in.` brass front rail), interlocking aluminum rail (`Option 2 (OPEN)`, candidate Hovr Classic/Slim `34–36 in.`), or exposed cast brass L-brackets (`Option 3 (OPEN)`, `9-7/8 x 7-3/8 in.`). Pre-drywall blocking supports all three.
2. **Full-height brass-bracket column fill above `52 in.` (Site lead / framing, before close-in):** **recommended** to extend solid `2x` blocks from `46 in. to 86 in.` above the finished floor (above the required `46 to 52 in.` lower blocks) at about `33 in.` and `59 in.` from the southeast corner now so Shelves 2 and 3 lower bracket legs (`60-7/8 in.` and `75-1/8 in.`) also hit solid wood if brass brackets are chosen.
3. **Shelf depth & thickness (Owner, with mounting choice):** `11 in.` drawn (`10-3/4 to 11-1/4 in.` S4S board, or `10 in.`); `1-3/4 in.` drawn (`1-3/4 to 2 in.` for rods; `1-1/4 to 1-1/2 in.` for rail or brass). If a thinner shelf is chosen, confirm whether bottom faces (`54 / 68-1/4 / 82-1/2 in.`, **recommended** to align Shelf 1 with the `54 in.` corner upper) or top faces (`55-3/4 / 70 / 84-1/4 in.`) hold the drawn heights.
4. **Left shelf end detail (Owner, before cutting shelves):** **recommended** `2-1/2 in.` gap at `26-1/2 in.` from the `24 in.` corner wall cabinet (matching the `2-1/2 in.` right gap at the window casing, shelf length `~39-1/2 to 40 in.`), vs. `0 in.` scribed butt joint at `24 in.` (shelf length `~42 in.`).
5. **Pie safe interior sealing method & sealant product pick (Crew / site lead, Step 1):** **recommended** method is wet mist & hand-scrape loose paint lead-safe with HEPA vacuum, wood strip if cleaned slit `> 1/2 in.`, closed-cell foam backer rod, and exterior polyurethane sealant bead (no spray foam alone, no lid, no flashing tape); exact polyurethane sealant SKU picked on site.
6. **Field measurements on site:** finished floor build-up (`~3/4 in.`), cleaned pie-safe top slit width & window-base wood moisture, row-center datum confirmation before marking, stud centers (`20 to 76 in.`), insulated pipe near `20 in.`, horizontal counter outlet stations at `42 in.` above the finished floor (`~30 in.` and `~55 in.`), installed window casing outer left edge (`~68-1/2 to 69-1/2 in.`) + head trim (`~96 to 100 in.`), and southeast corner to rear-door casing (`114 in.` vs `115 in.`).

---

## 4. Sources Read & Skills / Specialists Loaded

- **Originating handoff & write-up provenance (kept here in `SAVE-POINT.md`, never printed on plan sheets per `plan-producer` r36):**
  - Consumer Gemini write-up (2026-12-16): Google Doc `15rna63ewqjV72k5aME4E1x5lprsUTcziEwXuolR_upM` (pointer `to-triage/2026-12-16_tisa_owner_Kitchen-P1-Pendant-Profiles-Walnut-Shelf-Depth-and-Plan-Staging.gdoc`), sections 1, 3 (A–E), and 4 item 2 (pendant P1 excluded).
  - Builder Plan layout base: `plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py` (branch `feat/kitchen-wainscot-and-crown-20261216`, PR 68) + `plans/trim-sheets/src/data/unit-plan.json`.
  - Guided Plan handoff & open-questions records: `to-triage/2026-12-16_2306_claude-pm_Kitchen-Walnut-Shelf-Guided-Plan-Handoff.md`, `to-triage/2026-12-16_1927_claude-pm_Walnut-Shelf-Plan-Open-Questions.md`.
  - Governing Unit 4 project records read: `AGENTS.md`, `START-HERE.md`, `DOCUMENTATION-MAP.md`, `STATUS-NOW.md`, `work-control/CURRENT-UNIT4-BRIEF.md`, `continuity/CURRENT-DECISIONS.md` (§A & §B), `kitchen/SPEC.md` (pie-safe lines 117 & 161, close-in hold line 5, walnut shelves lines 162–173, cabinet context lines 109–121 & 193–199), `electrical/SPEC.md` (Rev R15 sink-wall `S1`/`S2` 42 in. AFF & clearances), `work-control/project-context/unit4-interior-design-overlay.md`, `docs/FRONTEND-STYLE-GUIDE.md`, `docs/BACKEND-ARCHITECTURE.md`.
  - Site photos read: `assets/pie-safe-top-slit.jpg` (crop of `wiki-images/kitchen-south-sink-open-studs.jpg`), `assets/south-wall-2026-11-21.jpg` (`IMG_6104`).
- **Skills loaded from `~/.gemini/config/skills/<name>/SKILL.md` (`read_file`):**
  - `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36`, plus `references/plan-type-specs.md`, `references/page-usefulness-audit.md`, `references/review-checklist.md`, `references/save-point-template.md`), `unit4-plan-producer` (`2026-12-16-r17`, plus `references/rules.md`, `references/specialists-unit4.md`), `builder-drawings` (`2026-12-16-r11`), `unit4-interactive-plan-builder` (`2026-12-16-r20`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `kitchen-rough-in-before-closein` (`2026-12-08-r5`), `trade-carpentry` (`2026-12-04-r1`), `sf-code-check` (`2026-12-16-r7`), `unit4-electrical-specialist` (`2026-12-16-r12`), `interior-designer` (`2026-12-16-r6`), `unit4-interior-designer` (`2026-12-16-r5`).
- **Required-by-code & layout note (`plan-producer` §5.4):** This plan adds pre-drywall wood blocking, interior pie-safe rain-slit sealing, and three open wall shelves; it adds, removes, or relocates zero electrical devices, plumbing fixtures, or wall openings. Existing sink-wall counter outlet locations, no-cable blocking screw zones (`46 to 86 in.` high, `24 to 70 in.` from the southeast corner), and `1/16 in.` steel nail-plate protection (`within 1-1/4 in.` of stud face) are drawn on Builder Sheets 2–4 and Guided Part 2 (`Steps 5 & 9`).

---

## 4A. Name List (`plan-producer` §5 — Plain Names Printed; Record Codes Never Printed on Guided Plan)

- **Horizontal start point (`0 in.`):** `the southeast corner` (left end when standing in the kitchen facing the south wall) — Builder shorthand: `SE corner` (written out in full on Guided Plan).
- **Height start point:** `above the finished floor` (and `up from the bare wood subfloor`, adding the site-measured `floor build-up` of about `3/4 in.`) — Builder shorthand: `AFF`; earlier shorthand `t` / `+t` (never printed).
- **Wall:** `the south wall, with the window` — record code: `KS` (never printed).
- **Adjacent wall elements:** `the corner wall cabinet` and `its crown` (record code `WDC2440`, never printed); `the corner base cabinet`, `the 15 in. base cabinet`, `the dishwasher space`, `the sink base cabinet`, `the base end filler` (record codes `LS36`, `B15`, `DW24`, `SB33`, never printed); `the counter` and `the 4 in. stone backsplash lip`; `the south window` and `the window trim`; `the rear door`.
- **Hidden wall elements:** `the old pie safe` (recessed cupboard), `the pie safe top slit`, `the three round left-side vents`, `the cover wall`, `the insulated pipe near the corner`.
- **Electrical devices on wall:** `the left counter outlet box` and `the right counter outlet box` — record codes: `S1`, `S2` (removed from both Builder and Guided plans).
- **Framing & finish parts:** `Row 1`, `Row 2`, `Row 3` (`2x6` wood blocking laid flat); `vertical wood backing at the brass-bracket lines`; `Shelf 1`, `Shelf 2`, `Shelf 3` (dark walnut open shelves).
- **Three open mounting options:** `concealed steel rods`, `aluminum rail`, `cast brass brackets` — record codes: `M1`, `M2`, `M3` (never printed).
- **Sheet & part labels:** Builder Plan `Sheet 1` to `Sheet 7` (retired `KSH-00..07` removed); Guided Plan `Start Here`, `Part 1` to `Part 5` (`Step 1` to `Step 19`), and `Shopping List`.

---

## 4B. Carried From the Handoff (`plan-producer` §2.5 — Zero Missed Values)

| Fact / Dimension / Recommendation | Value | Builder Plan Location | Guided Plan Location |
|---|---|---|---|
| South wall width & ceiling height | `147 in.` wide; `121-1/2 in.` ceiling | Sheet 2 | Start Here (Page 1) |
| Finished floor build-up estimate | `about 3/4 in.` (measure on site) | Sheets 1, 3, 7 | Start Here, Part 2 Step 5 |
| Corner wall cabinet & crown | `0 to 24 in.` W, `54 to 94 in.` H; crown `94 to 97 in.` H out to `26-1/2 in.` | Sheets 1, 2, 3 | Start Here, Part 2, Part 5 |
| Base cabinets, counter & stone lip | Bases `0–36`, `36–51`, `51–75`, `75–108`, filler `108–111-1/2 in.`; counter `36 in.`, lip `40 in.` | Sheets 1, 2, 3, 7 | Start Here, Part 2, Part 5 |
| South window & outer trim edge | Clear `72-7/8 to 106-11/16 in.`, sill `45-15/16 in.`, head `104-1/16 in.`; trim edge `~68-1/2 to 69-1/2 in.`; head trim `~96 to 100 in.` | Sheets 2, 3, 7 | Start Here, Part 5 Step 17 |
| Rear door & casing | Trim `114 in.`, opening `116-3/8 to 142-1/4 in.`, `78-5/8 in.` high | Sheet 2 | Start Here |
| Old pie safe outline & top-slit seal | `~26 to 59 in.`; mist/hand-scrape lead-safe + HEPA, strip if `> 1/2 in.`, backer rod, polyurethane bead; 3 side vents open; tight cover wall | Sheets 1, 2, 5, 7 | Start Here, Part 1 Steps 1–4, Part 4 Steps 14–16 |
| No existing moulding / picture rail | Walls & ceiling demoed; picture rail omitted | Sheet 2 (omitted per ruling) | Start Here |
| Insulated pipe near corner | `about 20 in.` from corner, under `52 in.` (check on site) | Sheets 2, 3, 4, 7 | Start Here, Part 2 Step 5, Part 3 Step 12 |
| Counter outlet boxes | `42 in.` AFF settled (horizontal GFCI); starts `~30 in.` (`<= 38 in.`) & `~55 in.` (`>= 48 in.`), set on site | Sheets 1, 2, 3, 4, 6, 7 | *(Guided Plan paused at `73a8cff`)* |
| Three walnut shelves | American black walnut, matte clear; bottoms settled `54`, `68-1/4`, `82-1/2 in.` (`54-3/4`, `69`, `83-1/4 in.` off subfloor); depth (`11 in.` drawn), thickness (`1-3/4 in.` drawn), left end (`26-1/2 in.` vs `24 in.`), and mounting OPEN | Sheets 1, 2, 3, 4, 6, 7 | *(Guided Plan paused at `73a8cff`)* |
| Three `2x6` flat blocking rows | `24 to 70 in.`, `1-1/2 x 5-1/2 in.` flush to stud faces, `#10 x 3 in.` screws; centers `54-3/4`, `69`, `83-1/4 in.` (`52–57-1/2`, `66-1/4–71-3/4`, `80-1/2–86 in.`) | Sheets 1, 2, 3, 4 | Start Here, Part 2 Steps 6–7, Part 3 Step 10, Shopping List |
| Suggested brass-bracket backing | `about 33 in.` & `59 in.`, solid `2x` from `46 to 86 in.` for `7-3/8 in.` legs (`46-5/8`, `60-7/8`, `75-1/8 in.`) | Sheets 2, 3, 6, 7 | Start Here, Part 2 Step 8 |
| No-cable zone & steel nail plates | `2-1/2 in.` screw leaves `1/2 in.` tip behind block; clear wires `46–86 in.` H × `24–70 in.` W; `1/16 in.` nail plates within `1-1/4 in.` | Sheet 4 | Part 2 Step 9, Shopping List |
| Open-wall check & tape photo | Row bottoms/tops off subfloor, stud centers `20–76 in.`, outlets, pipe, cables; helpful tape photo | Sheets 1, 4 | Part 3 Steps 10–13 |
| Candidate mounting options & SKUs | Concealed steel rods (`34 in.` bar `29-1/4 to 63-1/4 in.`, `SHF160856`, `6x #12 x 2-1/2 in.`), aluminum rail (`34–36 in.`, Hovr Classic/Slim), cast brass (`9-7/8 x 7-3/8 in.`, `>= 4 in.` from outlet) | Sheet 6 | Part 5 (options SVG + Step 19, zero SKUs), Shopping List (Page 8, with candidate product IDs) |

---

## 5. Checks Run

1. **Sample step first at `390×844` (`plan-producer` §5):** Rendered representative blocking step (`Cut and screw 2x6 blocks flat and flush with stud faces`) at `390×844` via Playwright before expanding the Guided Plan; caught and fixed hyphen-wrap splitting on fractions (`<span class="nb">` with `\u2011`), screw-line overlap on `"Old stud"` SVG text, and verbose copy height so all parts meet the Unit 4 `390×844` preset targets.
2. **Sheet-by-sheet & step-by-step read against `references/plan-type-specs.md`:**
   - **Builder Plan (`Sheet 1` to `Sheet 7`, human-readability + owner-spec self-review pass):** Read each sheet against `1. Builder Plan` (`plan-type-specs.md`) and `review-checklist.md`, and cross-checked every requirement against `kitchen/SPEC.md`, `electrical/SPEC.md`, and `continuity/CURRENT-DECISIONS.md` §B. `tools/check_print_sheets.py plans/kitchen-walnut-shelf-blocking/builder-en.html`: **`PRINT SHEETS PASS (0 findings) {}`** (cleared all 17 prior findings: 8 Unicode arrows replaced with vector SVG `arrow_poly`, 3 `"not required"` / `"no glue"` unused-item notes removed, 6 long `.tb-proj` strings shortened to 40 chars). DOM sheet audit: **`SHEET AUDIT: PASS (7 sheets, min HTML 12px, min SVG 11.5px, 121 SVG labels, external=none, banned=none, DOM findings=0)`**. Removed `"recommended"` label from concealed steel rods on Sheet 6 (`Option 1..3` all marked `(OPEN)`), marked shelf depth/thickness/left-end/mounting OPEN on Sheet 1 & Sheet 7, added American black walnut + matte clear finish, added `4 in.` ceiling crown context on Sheet 2, separated `46–52 in.` required lower brass blocks from `46–86 in.` recommended full-height fill on Sheet 3, updated counter outlets to settled `42 in. AFF` horizontal GFCIs with field-set stations, separated required pie-safe rules from recommended sealing method on Sheet 5, and added Materials takeoff + Tolerances on Sheet 7. All 7 PDF pages rasterized at 150 DPI via macOS CoreGraphics and inspected by eye (`0` overflow, overlap, line crossing, or hyphen-split fractions).
   - **Guided Plan (`Page 1` to `Page 8`, paused at commit `73a8cff`):** Set aside untouched per root directive (`2026-12-17T08:08:52Z`) until the Builder Plan passes review. Prior `73a8cff` audit results retained below for reference:
3. **390×844 Page-Usefulness Audit (`plan-producer/references/page-usefulness-audit.md` + `unit4-plan-producer` presets: `Part 0 <= 1.5 screens / 6 controls`, `Wall parts <= 2.5 screens / 10 controls`):**
   - Viewport `390×844`: `scrollWidth = 390 px == innerWidth = 390 px` (`0` horizontal overflow; `0` split `.nb` dimensions; `0` `<44px` controls; all SVG text `>= 10.46 px` without zoom; static print/browser `Cmd+P` outputs clean English 8-page Letter PDF).

| Part / Page (`guided-en.html`) | Purpose (one line) | Screens (`actual / target`) | Controls (`actual / target`) | Words (`actual / target`) | Min Mobile SVG (`px`) | Verdict |
|---|---|---:|---:|---:|---:|---|
| `Part 0 · Start Here` (Page 1) | Show finished south-wall shelf design, `0 in.` southeast corner & floor build-up rules, site checks, and 3 holds | `1.21 / 1.50` (`1025 px`) | `0 / 6` | `393 / 450` | `10.62` | **PASS** |
| `Part 1 · Seal the pie safe top slit` (Page 2) | Seal the old pie-safe top slit lead-safe from inside while keeping its 3 round left-side vents open (Steps 1–4) | `1.78 / 2.50` (`1503 px`) | `0 / 10` | `555 / 600` | `10.86` | **PASS** |
| `Part 2 · Install the wood blocking` (Pages 3–4) | Check build-up/outlets/pipe, mark & fasten 3 flush `2x6` rows, check brass backing, protect cables (Steps 5–9) | `2.45 / 2.50` (`2065 px`) | `0 / 10` | `754 / 850` | `10.86` | **PASS** |
| `Part 3 · Open-wall check` (Page 5) | Measure & record row heights off bare subfloor, stud centers, outlets, pipe, cables, and optional tape photo (Steps 10–13) | `1.31 / 2.50` (`1103 px`) | `0 / 10` | `423 / 500` | `10.78` | **PASS** |
| `Part 4 · Close in` (Page 6) | Confirm holds and hang/seal `1/2 in.` drywall air-tight over the vented pie-safe cover wall (Steps 14–16) | `1.06 / 2.50` (`899 px`) | `0 / 10` | `390 / 450` | `10.86` | **PASS** |
| `Part 5 · Shelves last` (Page 7) | Compare 3 open mounting choices, measure installed window trim, cut walnut, laser-level, and fasten into blocking (Steps 17–19) | `1.57 / 2.50` (`1322 px`) | `0 / 10` | `544 / 650` | `10.46` | **PASS** |
| `Shopping List` (Page 8) | Check site stock/spans first and reference per-part supplies plus candidate mounting hardware product numbers | `1.20 / 1.50` (`1013 px`) | `0 / 6` | `441 / 500` | `11.04` | **PASS** |

4. **Repository pre-push gate (`tools/pre_push_gate.py`):** All 9 gates + 13 browser usability gates run on every `git push` (never bypassed).

---

## 6. How to Change This Plan

1. **Edit the shared geometry or generators** (never hand-edit derived HTML alone if using the generators):
   - Shared dimensions `D` & Builder Plan sheets: `plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py`
   - Guided Plan parts & steps (imports `D` directly): `plans/kitchen-walnut-shelf-blocking/src/build_guided_shelf_blocking_plan.py`
2. **Rebuild HTML, plain-Chrome PDF, and run audits:**
   ```bash
   python3 plans/kitchen-walnut-shelf-blocking/src/build_shelf_blocking_plan.py
   python3 plans/kitchen-walnut-shelf-blocking/src/build_guided_shelf_blocking_plan.py
   ```
   *(Or rebuild either PDF directly from its static HTML with plain Google Chrome: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=guided-en.pdf guided-en.html`.)*
3. **Inspect every page as an image**, update hashes in `SAVE-POINT.md`, and commit and push to the branch.
