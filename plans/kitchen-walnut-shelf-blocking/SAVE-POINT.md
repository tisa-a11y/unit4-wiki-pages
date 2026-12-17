# Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan · Builder Plan R1 (EN) & Guided Plan R1 (EN) · SAVE POINT

- **Status:** **STAGED, waiting for Tisa's review.** Not a cut, order, or install release. English only (`_ES` waits for Tisa's publish go). Not merged to `main`, not published.
- **Location:** `tisa-a11y/unit4-wiki-pages`, branch `kitchen-walnut-shelf-blocking-plan` (Draft PR `#70`).
- **Work-record task:** Bead `unit4-qc9`.
- **Watermark (`date -u`):** `2026-12-17T07:52:03Z` (`2026-12-16 23:52 PT`).
- **Producers:** `plan-producer` (`2026-12-16-r36`) + `unit4-plan-producer` (`2026-12-16-r17`).
- **Authors / Runtimes:**
  - **Builder Plan R1 initial draft (2026-12-16 18:46–19:35 PT):** Anthropic, Claude Code subagent, Claude Opus 5.5 (`claude-opus-5-5`), coordinated by Unit 4 PM seat (Claude Code, Claude Fable 5.2).
  - **Builder Plan `plan-producer` r36 conformance pass (`7ca2f6c`) & Guided Plan R1 (EN) draft (2026-12-16 23:15–23:52 PT):** Google, Antigravity desktop app, **Gemini 4 Carbon (High)** (`conversationId: d096e744-5482-4964-ab1c-47d6599a9ef9`).
- **Plan type pages read against (`plan-producer/references/plan-type-specs.md`):** `1. Builder Plan`, `2. Guided Plan`, and `What all three plans share`.
- **Not yet done (`plan-producer` §6):** PM eye-check & staged presentation to Tisa at review start, three-role review (`Records`, `Build`, `Reader`), Interactive Plan, and Mexican Spanish translation on publish go. No served iPhone preview route currently exists for unmerged staged plan pages (`unit4-plan-producer` overlay note).

---

## 1. Files

| File | Edition & Pages | SHA-256 |
|---|---|---|
| `builder-en.html` | Builder Plan R1 (EN), 7 sheets | `bb45b9c6a64ca0d255e8308cb58c983c8e213afa24818436b72c168b255ecec5` |
| `builder-en.pdf` | Builder Plan R1 PDF, 7 Letter landscape pages | `2612e1d0ffa8a5509610d3ab0b056e04ae920bab8c4bd95116d7de027710ef02` |
| `src/build_shelf_blocking_plan.py` | Shared geometry `D` + Builder Plan HTML/PDF generator & DOM sheet audit | `8418f17af1ae2658e2fcf7a4e4926163dcec60be77ce1973ecf3cd5ab1e68c25` |
| `guided-en.html` | Guided Plan R1 (EN), 7 mobile parts / 8 sheets | `ace35ceb1c095cf6167a9ffad84f1f5765c7fc1fbf065fc0bdb048919f86a6e4` |
| `guided-en.pdf` | Guided Plan R1 PDF, 8 Letter portrait pages | `3d7bc4a3f66bb6f8ef92f5cfe6eea716c45c0f661a4344780481c35d14f7d091` |
| `src/build_guided_shelf_blocking_plan.py` | Guided Plan HTML/PDF generator (imports `D` from `build_shelf_blocking_plan.py`) + print & `390×844` audit | `2b5ecfb6bd82e021228977e6b5a56cdbf9252823ff200d74818e42bb1966650d` |
| `assets/pie-safe-top-slit.jpg` | Whole upright close-up of the top of the old pie safe (embedded in Builder Sheet 5 & Guided Part 1) | `6c765a11c1e61791643eb964af972f8bcdc2cec8d97ae86fed0b396ac7e1ebc8` |
| `assets/south-wall-2026-11-21.jpg` | Resized open-stud wall photo (`IMG_6104`, retained in `assets/`, not printed on sheets) | `6861f62e5cb41ceb03e26dc571bcb6780507840d82dc5df9af862b4f4c4958c9` |

---

## 2. Locked (Settled Facts & Owner Rulings)

- **Binding order of work (Tisa, 2026-12-16):** (1) seal the pie safe top slit from inside while leaving its three round side vents open; (2) install the wood blocking; (3) open-wall check; (4) close in; (5) shelves last.
- **Pie safe sealing method (`[RUL-20261216-12]`, 2026-12-16 18:23–18:51 PT, `continuity/CURRENT-DECISIONS.md` §B & `kitchen/SPEC.md`):** seal the thin full-width top slit where the sloped top board meets the back boards (daylight at left end) strictly from inside the kitchen: mist wet and hand-scrape loose paint (treat as lead, HEPA vacuum, no dry sanding), fit a wood strip first if the cleaned slit exceeds about `1/2 in.`, press in closed-cell foam backer rod, and tool a full-width polyurethane sealant bead. No canned spray foam alone, no lid, no flashing tape, no outside work. The three round left-side vents stay open for cavity airflow; the new cover wall is built air-tight (`1/2 in.` drywall, no shims, sealed seams/edges) to keep outside air out of the kitchen.
- **No existing wall moulding (`[RUL-20261216-10]`, `[RUL-20261216-11]`):** kitchen walls and ceiling were fully demoed to framing; no picture rail or old trim remains.
- **Three dark walnut open shelves (settled heights & span per Tisa, 2026-12-16: *"it already determined the height"*):** `26-1/2 in.` to about `66 in.` from the southeast corner (`2-1/2 in.` gap at each end; length about `39-1/2 in.`); `11 in.` deep; bottoms at `54 in.`, `68-1/4 in.`, and `82-1/2 in.` above the finished floor (`54-3/4 in.`, `69 in.`, and `83-1/4 in.` off bare subfloor at `3/4 in.` estimated floor build-up); drawn at `1-3/4 in.` thickness (tops `55-3/4 in.`, `70 in.`, `84-1/4 in.`).
- **Pre-drywall wood blocking:** three horizontal rows of `2x6` framing lumber laid flat (`1-1/2 in.` deep, `5-1/2 in.` tall), room face flush with stud faces, `24 in.` to `70 in.` from the southeast corner, fastened with `#10 x 3 in.` structural wood screws; row centers `54-3/4 in.`, `69 in.`, and `83-1/4 in.` above the finished floor (`52 to 57-1/2 in.`, `66-1/4 to 71-3/4 in.`, `80-1/2 to 86 in.` above the finished floor; add about `3/4 in.` floor build-up from bare subfloor).

---

## 3. OPEN (Printed as Open, With One Recommendation Each)

1. **Shelf mounting hardware (Owner, later):** concealed steel rods (**recommended**: Shelfology Aksel HD `34 in.`, `SHF160856`), interlocking aluminum rail (Hovr Classic/Slim), or exposed cast brass L-brackets (`9-7/8 x 7-3/8 in.`). The `2x6` blocking serves all three.
2. **Vertical wood backing at the two brass-bracket lines (Owner / site lead, before close-in):** **recommended** to add solid `2x` blocks from `46 in. to 86 in.` above the finished floor at about `33 in.` and `59 in.` from the southeast corner now so Shelves 2 and 3 lower bracket legs (`60-7/8 in.` and `75-1/8 in.`) also land on solid wood if brass brackets are chosen.
3. **Left shelf end detail (Owner, before cutting shelves):** **recommended** `2-1/2 in.` gap from the `24 in.` corner wall cabinet (matching the `2-1/2 in.` right gap at the window trim), vs. scribing tight to the corner cabinet.
4. **Left and right counter outlet box height (Electrician & owner, before blocking):** `42 in.` above the finished floor (`electrical/SPEC.md`) vs. `44 in.` (16 Dec shelving write-up); **recommended** to confirm on site with the electrician before blocking (both sit below `46 in.`). If brass brackets are chosen later, keep at least `4 in.` from the left outlet box (`~30 in.`) to the left bracket line (`~33 in.`).
5. **Shelf depth & thinner-shelf height datum (Owner, with mounting choice):** confirm `11 in.` depth; if a `1-1/4 in.` to `1-1/2 in.` shelf is chosen (rail or brass), confirm whether bottom faces (`54 / 68-1/4 / 82-1/2 in.`) or top faces (`55-3/4 / 70 / 84-1/4 in.`) hold the drawn heights (**recommended:** keep bottom faces at `54 / 68-1/4 / 82-1/2 in.` so Shelf 1 aligns with the `54 in.` corner cabinet bottom).
6. **Field measurements on site:** finished floor build-up (`~3/4 in.`), cleaned pie-safe top slit width (`> 1/2 in.` wood-strip check) and damp-wood inspection, row-center datum confirmation before marking, stud centers (`20 to 76 in.`), insulated pipe near `20 in.`, counter outlet centers near `30 in.` and `55 in.`, and installed window trim outer left edge (`~68-1/2 to 69-1/2 in.`) + head trim height (`~96 to 100 in.`).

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
| Counter outlet boxes | `about 30 in.` & `55 in.` from corner; height `42 in.` or `44 in.` (open check) | Sheets 2, 3, 4, 6, 7 | Start Here, Part 2 Step 5, Part 3 Step 12, Part 5 Step 19 |
| Three walnut shelves | `26-1/2 to ~66 in.` (`~39-1/2 in.` L, `2-1/2 in.` end gaps), `11 in.` D, `1-3/4 in.` T drawn; bottoms `54`, `68-1/4`, `82-1/2 in.` (`54-3/4`, `69`, `83-1/4 in.` off subfloor) | Sheets 1, 2, 3, 4, 6, 7 | Start Here, Part 5 Steps 17–18, Shopping List |
| Three `2x6` flat blocking rows | `24 to 70 in.`, `1-1/2 x 5-1/2 in.` flush to stud faces, `#10 x 3 in.` screws; centers `54-3/4`, `69`, `83-1/4 in.` (`52–57-1/2`, `66-1/4–71-3/4`, `80-1/2–86 in.`) | Sheets 1, 2, 3, 4 | Start Here, Part 2 Steps 6–7, Part 3 Step 10, Shopping List |
| Suggested brass-bracket backing | `about 33 in.` & `59 in.`, solid `2x` from `46 to 86 in.` for `7-3/8 in.` legs (`46-5/8`, `60-7/8`, `75-1/8 in.`) | Sheets 2, 3, 6, 7 | Start Here, Part 2 Step 8 |
| No-cable zone & steel nail plates | `2-1/2 in.` screw leaves `1/2 in.` tip behind block; clear wires `46–86 in.` H × `24–70 in.` W; `1/16 in.` nail plates within `1-1/4 in.` | Sheet 4 | Part 2 Step 9, Shopping List |
| Open-wall check & tape photo | Row bottoms/tops off subfloor, stud centers `20–76 in.`, outlets, pipe, cables; helpful tape photo | Sheets 1, 4 | Part 3 Steps 10–13 |
| Candidate mounting options & SKUs | Concealed steel rods (`34 in.` bar `29-1/4 to 63-1/4 in.`, `SHF160856`, `6x #12 x 2-1/2 in.`), aluminum rail (`34–36 in.`, Hovr Classic/Slim), cast brass (`9-7/8 x 7-3/8 in.`, `>= 4 in.` from outlet) | Sheet 6 | Part 5 (options SVG + Step 19, zero SKUs), Shopping List (Page 8, with candidate product IDs) |

---

## 5. Checks Run

1. **Sample step first at `390×844` (`plan-producer` §5):** Rendered representative blocking step (`Cut and screw 2x6 blocks flat and flush with stud faces`) at `390×844` via Playwright before expanding the Guided Plan; caught and fixed hyphen-wrap splitting on fractions (`<span class="nb">` with `\u2011`), screw-line overlap on `"Old stud"` SVG text, and verbose copy height so all parts meet the Unit 4 `390×844` preset targets.
2. **Sheet-by-sheet & step-by-step read against `references/plan-type-specs.md`:**
   - **Builder Plan (`Sheet 1` to `Sheet 7`, commit `7ca2f6c`):** Read each sheet against `1. Builder Plan`. Removed Sheet 8 (`Where each number comes from`), cover write-up source line, all `"write-up"` / `"electrical record"` / `"kitchen record"` / `"electrical plan"` / `(owner, 16 Dec)` / `(22 Nov)` / Row 17 `"Records only"` pointers, `KSH-*` codes, and `S1`/`S2` electrical codes; added Sheet 1–7 index and preserved `~30 in. / 55 in.` outlet check-on-site positions on Sheet 4. DOM audit: `PASS (0 findings, min HTML 12px, min SVG 11.5px, 120 SVG labels)`. All 7 PDF pages rasterized at 140 DPI via macOS CoreGraphics and inspected by eye (`0` overflow, overlap, or clipping).
   - **Guided Plan (`Page 1` to `Page 8`, `Start Here` + `Parts 1–5` + `Shopping List`):** Read every part and all 19 steps against `2. Guided Plan` while drafting. `tools/check_print_sheets.py`: **`PRINT SHEETS PASS (0 findings) {}`**. Print DOM & `.sheet-main` fit audit: **`PASS (0 findings, 8 sheets, min HTML 8.5pt, min SVG 8.36pt, 0 external tags, 0 banned/shorthand codes, 0 step SKUs, 0 multi-measurement bullets)`**. All 8 PDF pages rasterized at 150 DPI via macOS CoreGraphics AND all 7 mobile `390×844` part views rendered via Playwright and inspected by eye (caught and fixed Page 7 `.sheet-main` bottom clip on Step 19, Page 5 `Hook 2` line touch, Page 1 `Walnut shelves` crown touch, and mobile footer spacing).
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
