# Trim plan sheets: save point — EN & ES Builder Plans, 1-Wall-Per-Page True-Scale Guided Plans & Dual-Listing (17 Dec 2026)

- **Status:** **OWNER PUBLISH GO GRANTED (`2026-12-17 03:37:52 PT`, `/goal`) — PRE-PUBLISH 3-ROLE REVIEW & MERGE CANDIDATE** (`[RUL-20261206-11]`)
- **Bead:** `unit4-xtm` (`unit4-dm0` and `unit4-7b9` folded into `unit4-xtm` by root on `2026-12-17T08:07Z`)
- **Branch & PR:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`, PR `#72` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/72`)
- **UTC watermark:** `2026-12-17T22:04:00Z`
- **Authoring seat:** Google Antigravity (desktop app), Gemini 4 Carbon (High), conversation `2adc9125-d8bc-4fd0-9831-dcd664ad59ef` (`BEADS_ACTOR=ag-mbp-2adc9125`)
- **Owner preview & publish-go receipt (`plan-producer` §6):** Staged rendered previews (`trim_1page_guided_plans_preview.md`, `15` rendered 150-DPI wall PNGs `w15-*-page-01..04.png`, and local Chrome PDFs `Unit4-*-Trim-Guided-Plan_*_EN.pdf` opened directly in Antigravity's built-in PDF/image viewer; Note: no served-preview route for unmerged staged plan pages reachable on Tisa's iPhone currently exists per `unit4-plan-producer` r17 §Review and publish) presented to Tisa at `2026-12-17T11:22Z–11:37Z`. Tisa inspected `Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` Page 4 (`03:29 PT`, flagging Type3 PDF.js stroked-font glyphs), confirmed the `Type3=0` TrueType fix, and issued explicit publish go at `2026-12-17 03:37:52 PT` (`"/goal ok make sure you build one of these for each room, then go ahead and publish to hte wiki"`, resumed `13:41:45 PT`).
- **Skills & governing architecture docs loaded:** `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36` + `references/plan-type-specs.md` + `references/review-checklist.md` + `references/page-usefulness-audit.md`), `unit4-plan-producer` (`2026-12-16-r17`), `builder-drawings` (`2026-12-16-r11`), `millwork-paneling-moulding` (`2026-12-08-r4`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `trade-carpentry` (`2026-12-04-r1`), `interior-designer` (`2026-12-16-r6`), `sf-code-check` (`2026-12-16-r7`), `using-git-worktrees` (`2026-12-04-r5`), plus `docs/FRONTEND-STYLE-GUIDE.md` and `docs/BACKEND-ARCHITECTURE.md`.

## 1. Handoff chain and preserved originals (off the sheets)

- **PM handoff brief:** `to-triage/2026-12-16_2341_claude-pm_Room-Trim-Plans-Reissue-Handoff.md` (from Unit 4 PM seat, Anthropic Claude Code, Claude Fable 5.2, session `26376188`; taken over on `unit4-xtm` by `claude-root-fable-5e5c842f`).
- **Original Gemini write-up (14 Dec 2026, updated 15 Dec 2026):** `to-triage/_done/2026-12-14_tisa_owner_Trim-Builder-Plans-R3-R4-R5-Locked-EN-ES-Publish-Handoff.gdoc` (Google Doc `17ERYzzUgiOgPXP0cVlISno6rDEpJPHCmGxFIK40OXKU`, kept in place).
- **Original Gemini Dec 15 source & HTML bundle:** `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` (kept as filed; imported verbatim as commit `7550f49` on branch `trim-sheets-dec15-handoff`).
  - **Exact starting files in commit `7550f49` built upon here:** `plans/trim-sheets/src/build_sheet_sets.py`, `plans/trim-sheets/src/build_trim_update.py`, `plans/trim-sheets/src/details.py`, `plans/trim-sheets/src/data/living-dining.json`, `plans/trim-sheets/SAVE-POINT.md`, and the baseline generator/data files from `63a5208` (`plans/trim-sheets/src/pagekit.py`, `plans/trim-sheets/src/trimdraw.py`, `plans/trim-sheets/src/es_translate.py`, `plans/trim-sheets/src/tools/check_sheet_sets.py`, `plans/trim-sheets/src/tools/update_wiki_documents_json.py`, `plans/trim-sheets/src/data/bedroom.json`, `plans/trim-sheets/src/data/hallway.json`, `plans/trim-sheets/src/data/sheet-layout.json`, `plans/trim-sheets/src/data/unit-plan.json`), adding `plans/trim-sheets/src/build_guided_plans.py` and `plans/trim-sheets/src/es_builder_dec17.py`, generating all eight standalone EN & ES 1-wall-per-page Guided Plans (`*_Guided-Plan_*_{EN,ES}.{html,pdf}`) and all eight EN & ES Builder Plans (`*_Trim-Plan-Sheets_*_{EN,ES}.{html,pdf}`), and dual-listing all 16 documents in both their room sections and `Walls & Floors`.
- **Live baseline on `origin/main`:** Dec 14 English Builder Plan set (`plans/trim-sheets/`, PR `#61`), merged through `origin/main` (`df15d2b`).
- **PR `#24` cross-check (`unit4-xtm`):** Both items flagged on `unit4-xtm` from Draft PR `#24` are verified carried in full across both the Builder Plans and Guided Plans (EN & ES): (1) `100%` horizontal-only room receptacles (`4-1/2 in. × 2-3/4 in.` 1-gang plates in the `4 in.` reveal above the retained baseboard or reusing verified existing openings horizontally; `3` Living, `3` Dining with `0` on the Dining Subpanel wall, `3` Bedroom reusing the South wall baseboard opening, `1` Hallway on South gallery wall opposite Bathroom) and (2) Dining South permanent 3-bay built-in buffet (`145-11/16 in.` taped wall, `76-1/4 in. × 54-1/2 in.` top mantel over `72 in.` cabinet base).
- **Required-by-code note (`plan-producer` §5):** These plans apply surface picture-frame wall moulding and middle chair rails onto existing rooms without changing room layouts, openings, fixtures, or electrical circuit designs (existing room receptacle counts and positions come from the governing room specs and `electrical/SPEC.md` and are shown only for trim clearance and coordination).

## 2. Plain Name List (`plan-producer` §5 — record codes never printed on sheets)

Heights are measured in inches above the finished floor (`AFF` / `NPT` on Builder Plans; written out in plain words on Guided Plans), aligned to the retained 9-1/2 in. baseboards and retained upper picture rails as they sit. Horizontal distances are measured in inches from each wall's named starting point (`0 in.` mark at the left corner or outer casing edge, facing the wall from inside the room).

| Plain name printed on the sheets (EN / ES) | Record / handoff shorthand (not printed) |
|---|---|
| **Living Room — North wall** / *Sala — Muro norte* | `LN` / `L01` |
| **Living Room — West pocket-door wall** / *Sala — Muro oeste puertas corredizas* | `LW` / `L02` |
| **Living Room — South fireplace wall** / *Sala — Muro sur de chimenea* | `LS` / `L03` |
| **Living Room — East bay-window wall** (paint only) / *Mirador este (solo pintura)* | `L04` |
| **Dining Room — North wall** / *Comedor — Muro norte* | `DN` / `D01` |
| **Dining Room — East pocket-door wall** / *Comedor — Muro este puertas corredizas* | `DE` / `D03` |
| **Dining Room — South buffet wall** / *Comedor — Muro sur de aparador fijo* | `DS` / `D02` |
| **Dining Room — West window and Dining Subpanel wall** / *Muro oeste ventana y Subtablero de Comedor* | `DW` |
| **Bedroom — North headboard wall** / *Recámara — Muro norte de cabecera* | `Wall A` / `BED-A` |
| **Bedroom — East bay-window wall** (paint only) / *Mirador este (solo pintura)* | `Wall B` |
| **Bedroom — South wall (shared with Living Room)** / *Muro sur (compartido con Sala)* | `Wall C` / `BED-C` |
| **Bedroom — West entry and closet wall** (plain wall) / *Muro oeste entrada y clóset (liso)* | `Wall D` |
| **Hallway — East entry wall** / *Pasillo — Muro este de entrada* | `Face E` / `H-E` / `Face A` |
| **Hallway — North doorway wall** / *Pasillo — Muro norte de puertas* | `Face L` / `H-L` / `Face B` |
| **Hallway — South gallery wall** / *Pasillo — Muro sur de galería* | `Face R` / `H-R` / `Face C` |
| **Upper 1..3 / Lower 1..3** (*Superior 1..3 / Inferior 1..3*; `Overmantel` / *Sobre repisa*; `Over-buffet` / *Sobre aparador*; `Entry panel` / *Marco de entrada*; `Middle panel` / *Marco central*; `Panel 1..3` / *Marco 1..3*) | `LN-U1..L3`, `LW-U1..L2`, `LS-U1..L3`, `DN-U1..L2`, `DE-U1..L2`, `DS-U1..L3`, `DW-U1..L2`, `H-A..H-F`, `C-U1..L3`, `E-1`, `L-P1..P3`, `R-1..R-3` |
| **Hallway corners & doors named physically** | `P7`, `P0`, `P1`, `P4`, `P5`, `Bath door A`, `Laundry door B` |
| **Room outlets named by wall and position** | `L-N1`, `L-S1`, `L-S2`, `O-1`, `O-2`, `O-3`, `B1`, `B2`, `B3`, `H1` |
| **Three open frame-moulding candidates (one owner pick at store for all four rooms):** (A) About 1-1/4 in. wide by 3/8 in. thick, unfinished hardwood (Lowe's item 105671); (B) 1-3/4 in. wide by 9/16 in. thick, primed hardwood (Lowe's item 158485); (C) 1-3/4 in. wide by 3/4 in. thick, unfinished hardwood (Lowe's item 123318) | `EverTrue 589-8WHW`, `OML43G-8FT`, `OML43-8FTWHW`, `Group 1..3` |

## 3. Artifact and SHA-256 manifest (`152` PDF pages total: `122` Builder + `30` 1-Wall-Per-Page Guided across EN & ES, `0` hand edits, `Type3=0`)

### 3A. 1-Wall-Per-Page True-Scale Guided Plans — English & Mexican Spanish (`30` Letter landscape pages + `390×844` mobile view)

| File | Lang & Pages (`1` Wall / Page, `1/2" = 1'-0"`) | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html` | EN · `4` wall pages | `aae8f3f0d4980cc4198c41e1905c13e28ade0272986f29cf777a9a5be7611047` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf` | EN · `4` pages (`Type3=0`) | `52f31fc389f40ffa4304689fd590e4e144ba34e978fb07bdc09d20911c73a818` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_ES.html` | ES · `4` wall pages | `11b3bdfd66eb8e56d6034cd0f3053c7b9c305a0cee3e096b241951caa4dfea2c` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_ES.pdf` | ES · `4` pages (`Type3=0`) | `2f3117883b3b0d03357249618077f4c86b90dad82106090e95da661b6a542878` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.html` | EN · `4` wall pages | `6ce19c6443da5f3089965c9d12a490bbcd7994e3a0ac0bdfa10fac24d31c7bbe` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` | EN · `4` pages (`Type3=0`) | `5b42977bba26b95be38e3151218f9f990d9910f141e1ef0f394defdd51c7f45f` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_ES.html` | ES · `4` wall pages | `819e4e64fe7817dde07aa6c80db17c7ad45a1ccfe30729c6312e45e574b0e8b6` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_ES.pdf` | ES · `4` pages (`Type3=0`) | `23ae7d9e405dd28a1877987b4bcd26957a83db4a06eea2c770f7e68513ba5779` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.html` | EN · `4` wall pages | `64021444f4bb928f39a6f2842be42174400735c172a5ef30719859a935cac5e7` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf` | EN · `4` pages (`Type3=0`) | `1c2c8707abae9ec9c7f5b43f947a9816fe8ca08974e45ca74c21e0a51582e5eb` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_ES.html` | ES · `4` wall pages | `2e621816a96826c214c8bf9e39297f70104c85438638b6c9f7b218aec2428f50` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_ES.pdf` | ES · `4` pages (`Type3=0`) | `5f8dce36e5bd614002b31227114b7eb58e9befad37d615bc5c25e5ab2ecaea5f` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.html` | EN · `3` wall pages | `d1ca20a114b89e8143d3123e584c02747c1fcaff3e8a1f50d2542245601926cc` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf` | EN · `3` pages (`Type3=0`) | `0ce7e3bd11aedd44ce806826fa411a69ded8131396d657fb4a099fe92fed9017` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_ES.html` | ES · `3` wall pages | `92e775f1fcba4bc70d161858c9dcf0f2a4f430f1dc9e65806e6bff95869d4ef8` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_ES.pdf` | ES · `3` pages (`Type3=0`) | `bcf05d9184ee2d5ebdb1ecf880863b37618673d7f0e0d94132382dd72c4c57e3` |

### 3B. Reissued Builder Plans — English & Mexican Spanish (`122` Letter landscape pages, `Type3=0`)

| File | Lang & Sheets | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html` | EN · `17` sheets (`LR-00`..`LR-06b`) | `105d2cd2b7f78b326c394ebf6620b16c4d5f63d8543c6deb761ac1539b7ba0a2` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | EN · `17` pages (`Type3=0`) | `a298f10d35210518fd0a9367590d68ac71a44ddfa66f46f6aee958dbd73225ce` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.html` | ES · `17` sheets (`LR-00`..`LR-06b`) | `31a9304154510f0b567d212b57f39ad7d9d23fb317bd9df138875074350278f6` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.pdf` | ES · `17` pages (`Type3=0`) | `9695598096456edc029e90d0b6e6a0284cc3718e7f57e556f364f059fb5caeb9` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html` | EN · `18` sheets (`DR-00`..`DR-07b`) | `8885d5ddf9caf8472a001e39902ae78f110c84144885ed95959f640f096b7e7e` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | EN · `18` pages (`Type3=0`) | `0765a65572b5579eeccd8ff30d6b361576a3b0a8ba94e06348f25da396ca1413` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.html` | ES · `18` sheets (`DR-00`..`DR-07b`) | `022b02b4b2f9bdbe43eb81c134803dfac2979a2fa736a62f114642a0f59b9084` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.pdf` | ES · `18` pages (`Type3=0`) | `b30dad317ad1ca25d903905d6727f2a57f7bd7935ed497ee5138496374109080` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html` | EN · `13` sheets (`BR-00`..`BR-05b`) | `2fd36f0736cd37a79a55665f21a331f4186e58688827d7fe9e06537f4c3caeb5` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | EN · `13` pages (`Type3=0`) | `75d817df21f5216afe1064040da420840c48885e36d21e5115dd7f197b8f4619` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.html` | ES · `13` sheets (`BR-00`..`BR-05b`) | `0e1d035a70bc238504691b11c18a27046fcc5706231fa8483447b468cc2e2eab` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.pdf` | ES · `13` pages (`Type3=0`) | `60feeb01eaf3c27eaa72bedca2eedac8510f3711a21496f1bb0b15fdea8a5117` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html` | EN · `13` sheets (`H-00`..`H-04d`) | `f91e5de0219c35146396cdfd8201da3c5e9b23b1cc77e4f1d09205fcc950625b` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | EN · `13` pages (`Type3=0`) | `929c532ddba899a172ff9bb714de04dd63bab946e38eb4747e73705a40c34176` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.html` | ES · `13` sheets (`H-00`..`H-04d`) | `b1a065c901cd917656511edfa237972456212ce7f5cde2f231a50fd71af233dc` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.pdf` | ES · `13` pages (`Type3=0`) | `971ec4b703188496d2071b368ea06a4eeb91aa706a3005f62fb65904617b2ffb` |

### 3C. Source generators, translators, tools & shared room JSON

| File | Role | SHA-256 |
|---|---|---|
| `src/build_guided_plans.py` | 1-wall-per-page `1:1` scale EN & ES Guided Plan generator | `49956b3a2e973fb740d0b03b62195004a17002099a19f1617057d68e567ba9d9` |
| `src/build_sheet_sets.py` | Builder Plan sheet paginator & schedules (EN & ES) | `bc49afdcfab854375adcbbba6600e0bb6f97a461e49431d86a14e5781048c055` |
| `src/build_trim_update.py` | Figure & key-plan builder | `6c890c0cdf74b8739e67b7782147bbb17298358c41dafd02b3e68abe3ebe97db` |
| `src/details.py` | Section & detail SVG generator | `47943c19de5646ab157507a32023887852fc6387a018cc5edb98922562e80a73` |
| `src/pagekit.py` | Legend, frame row & CSS helpers (`0` `-apple-system`) | `736ac13530c1640c53db19531858fd93d9270fb7d137202dd63bdc3188b99839` |
| `src/trimdraw.py` | `1:1` room elevation SVG engine (`rect` text halos, `0` Type3 strokes) | `282385c953dae01f1f4c3c40e6a6b526201af1597ab006a915a81ce6ecb1cf8f` |
| `src/es_translate.py` | Pure-stdlib HTML/SVG Spanish translator for Builder Plans | `9d946527193217b466db0701c69a34acf0981e888a5ebaa2acaae5556cd37d51` |
| `src/es_builder_dec17.py` | Dec 17 Mexican-Spanish dictionary (`945` plain-name Builder strings) | `eb4332480d66b2b7d93de0aadf71ff5f03e430fb70c2c7fb9fbf8717ceb6a88e` |
| `src/tools/check_sheet_sets.py` | Sheet, PDF & `Type3=0` font verification gate (`*_E[NS].pdf`) | `8cd535d0b6a9e5149f05aeaed41647f95c5c00b1900dad378db72f1887437d5c` |
| `src/tools/update_wiki_documents_json.py` | EN & ES dual-listing & `pdf-files.json` updater | `caccbf700c6d67a60464eb699bac9bac2bc8ebaf9f7c2db5a3640c3ddc10d484` |
| `src/data/living-dining.json` | Living & Dining room geometry/notes | `b71a5c24722d1f192cea2c42587fc624ad4a8ac5714ab42060a58e6d6e816b5f` |
| `src/data/bedroom.json` | Bedroom geometry/notes | `c24b4ae71f69d3d4960b99797220419558f11f59bdd486f33951d95a507c5dbb` |
| `src/data/hallway.json` | Hallway geometry/notes | `21b95dad64bf572a31d77444df93e53c70704baa67b4ca80d71fab5a28750075` |
| `src/data/sheet-layout.json` | Deterministic Chrome block layout | `f312afeca73c6c048ba717ace3e7d14ee184f1d2ab541b3457116bdd4ee3d67d` |
| `src/data/unit-plan.json` | Whole-unit room outline & active-wall locator vectors | `b6811ecbf66138e0e169ede2a41fb900734863240a090ec168f973e9ddbdbc7c` |

### 3D. Dual-Listing in Room Sections AND `Walls & Floors` (`#paint-floors`) — EN & ES Parity

All 16 plans (`8` Guided Plans + `8` Builder Plans across EN & ES) are dual-listed in **both** their respective room sections and `Walls & Floors`, paired via `pairId`, registered in `content/data/pdf-files.json` + `content/data/document-dates.json`, and compiled into `index.html`:
- **`Living & Dining` (`#living-dining`, `content/pages/living-dining/documents.json`):** `u4-living-room-trim-guided-plan-r3-{en,es}`, `u4-dining-room-trim-guided-plan-r3-{en,es}`, `u4-living-room-trim-builder-plan-r3-{en,es}`, `u4-dining-room-trim-builder-plan-r3-{en,es}` (`8` entries).
- **`Bedroom` (`#bedroom`, `content/pages/bedroom/documents.json`):** `u4-bedroom-trim-guided-plan-r4-{en,es}`, `u4-bedroom-trim-builder-plan-r4-{en,es}` (`4` entries).
- **`Hallway` (`#hallway`, `content/pages/hallway/documents.json`):** `u4-hallway-trim-guided-plan-r5-{en,es}`, `u4-hallway-trim-builder-plan-r5-{en,es}` (`4` entries).
- **`Walls & Floors` (`#paint-floors`, `content/pages/paint-floors/documents.json`):** all `8` Guided Plans + all `8` Builder Plans (`16` entries).

## 4. 1-Wall-Per-Page Guided Plan `1:1` Scale & `390×844` Mobile Usefulness Audit (`30 / 30` EN & ES Wall Pages PASS)

- **Owner direction (`2026-12-17 02:43–03:37 PT`):** *"what i want from the guided plan is a wall by wall ... without so much extra info"*, *"plus your renderings in teh guided plan aren't to scale at all"*, *"no one or two walls per sheet, don't jam them all"*, *"so one wall per page should be fine"*, `"/goal ok make sure you build one of these for each room, then go ahead and publish to hte wiki"`.
- **Exact `1/2" = 1'-0"` (`1 : 24`) True `1:1` Architectural Scale (`S = 4.00` inside identical `780 × 554` `viewBox` across all `30` EN & ES wall pages):**
  - Printed on Letter Landscape (`780 CSS px` = `8.125 in.` stage width): `12` real inches = `48 CSS px` = `0.500 in.` (`1/2" = 1'-0"`).
  - Desktop (`1280×900`): `4.1656 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`).
  - Mobile (`390×844`): `1.7948 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`).
  - Print / PDF: strictly `1` wall per page (`4 / 4 / 4 / 3` = `15` EN pages + `15` ES pages verified at `150 DPI` and in PDF.js), `0` Type3 fonts, `0` jammed multi-wall grids, `0` prose filler pages.

| Guided Plan | Lang | PDF Pages (`1` Wall/Page) | Desktop `px/in` (`Δ`) | Mobile `px/in` (`Δ`) | Screens / Wall (`390×844`) | `scrollW` | Controls (`>=44px`) | Words / Wall Page | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **Living Room R3** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.82 / 2.4` | `390` | `11 / 11` (`100%`) | `141–172 / 430` | **PASS** |
| **Dining Room R3** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.82 / 2.4` | `390` | `11 / 11` (`100%`) | `162–177 / 430` | **PASS** |
| **Bedroom R4** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.82 / 2.4` | `390` | `11 / 11` (`100%`) | `141–186 / 430` | **PASS** |
| **Hallway R5** | EN | `3` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `10 / 11` (`100%`) | `154–167 / 430` | **PASS** |
| **Sala R3** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `11 / 11` (`100%`) | `143–177 / 430` | **PASS** |
| **Comedor R3** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.85 / 2.4` | `390` | `11 / 11` (`100%`) | `168–180 / 430` | **PASS** |
| **Recámara R4** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `11 / 11` (`100%`) | `146–191 / 430` | **PASS** |
| **Pasillo R5** | ES | `3` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `0.83 / 2.4` | `390` | `10 / 11` (`100%`) | `162–172 / 430` | **PASS** |

## 5. Open owner selections, field-tape checks, and author verification receipt

- **Open for Tisa (shown as open choices):**
  1. **Shared picture-frame moulding profile (one store choice for all four rooms):** Choice A (`about 1-1/4 in. × 3/8 in.` unfinished hardwood, Lowe's `105671`), Choice B (`1-3/4 in. × 9/16 in.` primed hardwood, Lowe's `158485`), or Choice C (`1-3/4 in. × 3/4 in.` unfinished hardwood, Lowe's `123318`), plus Bedroom middle chair-rail stock and Hallway `2-1/2 in.` gallery chair-rail stock.
  2. **Bay/panel options:** Living North `1 : 2 : 1` wide-middle vs `3` equal bays; Dining North `2` equal bays vs `3` equal bays; Bedroom North `Lower 2` behind bed vs plain wall; Hallway East entry panel single outline vs double inner outline; `8 in.` working gap above Living fireplace shelf and Dining buffet top.
  3. **Finish & device selections:** Horizontal receptacle cover-plate style; exact white color-drench shade/sheen (Living, Dining, Hallway) and exact dark color-drench shade/sheen (Bedroom) after room-light sample boards.
- **Author checks completed (`2026-12-17`):**
  - `check_sheet_sets.py --require-es`: `CHECKS PASS` (`0` findings across `3,054` EN & ES Builder drawing labels + `src/*.py` hygiene + `0` `/Subtype /Type3` fonts across all `16` EN & ES Guided & Builder PDFs).
  - `tools/check_print_sheets.py`: `PRINT SHEETS PASS (0 findings)` across all `16` HTML plans (`8` Builder + `8` Guided).
  - `tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` (including `check_wall_trim_dual_listing`, `build.py --check`, JS syntax, seed validation, and backend airlock).
  - Visual & Playwright inspection: all `122 / 122` EN & ES Builder PDF pages + all `30 / 30` EN & ES 1-wall-per-page Guided PDF pages rendered at `150 DPI` and visually inspected; PDF.js canvas rendering verified in Crew Wiki `#doc:<id>` viewer; all `30 / 30` wall pages verified for exact `1:1` architectural scale (`Δ = 0.00000 px/in`) on `1280×900` desktop and `390×844` mobile; all `4` Crew Wiki routes (`#living-dining`, `#bedroom`, `#hallway`, `#paint-floors`) verified in both EN and ES UI languages.

## 6. How to change these plans

Edit the room data in `plans/trim-sheets/src/data/*.json` and the Python generators/dictionaries in `plans/trim-sheets/src/` (`build_sheet_sets.py`, `es_translate.py`, and `es_builder_dec17.py` for Builder Plans; `build_guided_plans.py` for Guided Plans; `tools/update_wiki_documents_json.py` for Crew Wiki dual-listing), never the generated `.html` files directly. Rebuild and check from the repo root:

```bash
python3 -B plans/trim-sheets/src/build_sheet_sets.py --refit --pdf
python3 -B plans/trim-sheets/src/build_guided_plans.py --pdf
python3 -B plans/trim-sheets/src/tools/check_sheet_sets.py --require-es
python3 tools/check_print_sheets.py plans/trim-sheets/*/*.html
python3 -B plans/trim-sheets/src/tools/update_wiki_documents_json.py . --include-es
python3 tools/build.py
python3 tools/fast_preflight.py
```

Or print any single HTML to PDF with plain Google Chrome:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html
```
