# Trim plan sheets: save point — EN & ES Builder Plans, 1-Wall-Per-Page Scaled Guided Plans & Dual-Listing (17 Dec 2026)

- **Status:** **PUBLISHED CANDIDATE — ROUND-1 3-ROLE REVIEW RESOLVED (`2026-12-17`, `/goal`)** (`[RUL-20261206-11]`, `[RUL-20261217-95..103]`)
- **Bead:** `unit4-xtm` (`unit4-dm0` and `unit4-7b9` folded into `unit4-xtm` by root on `2026-12-17T08:07Z`)
- **Branch & PR:** `trim-sheets-dec15-handoff` in `tisa-a11y/unit4-wiki-pages`, PR `#72` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/72`)
- **UTC watermark:** `2026-12-17T22:55:00Z`
- **Authoring seat:** Google Antigravity (desktop app), Gemini 4 Carbon (High), conversation `2adc9125-d8bc-4fd0-9831-dcd664ad59ef` (`BEADS_ACTOR=ag-mbp-2adc9125`)
- **Owner preview & publish-go receipt (`plan-producer` §6):** Staged rendered previews (`trim_1page_guided_plans_preview.md`, `15` rendered 150-DPI wall PNGs `w15-*-page-01..04.png`, and local Chrome PDFs `Unit4-*-Trim-Guided-Plan_*_EN.pdf` opened directly in Antigravity's built-in PDF/image viewer; Note: no served-preview route for unmerged staged plan pages reachable on Tisa's iPhone currently exists per `unit4-plan-producer` r17 §Review and publish) presented to Tisa at `2026-12-17T11:22Z–11:37Z`. Tisa inspected `Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` Page 4 (`03:29 PT`, flagging Type3 PDF.js stroked-font glyphs), confirmed the `Type3=0` TrueType fix, and issued explicit publish go at `2026-12-17 03:37:52 PT` (`"/goal ok make sure you build one of these for each room, then go ahead and publish to hte wiki"`, resumed `13:41:45 PT`).
- **Skills & governing architecture docs loaded:** `skill-routing` (`2026-12-16-r1`), `plan-producer` (`2026-12-16-r36` + `references/plan-type-specs.md` + `references/review-checklist.md` + `references/page-usefulness-audit.md`), `unit4-plan-producer` (`2026-12-16-r17`), `builder-drawings` (`2026-12-16-r11`), `millwork-paneling-moulding` (`2026-12-08-r4`), `unit4-ux-ui-and-usability` (`2026-12-16-r10`), `trade-carpentry` (`2026-12-04-r1`), `interior-designer` (`2026-12-16-r6`), `sf-code-check` (`2026-12-16-r7`), `using-git-worktrees` (`2026-12-04-r5`), plus `docs/FRONTEND-STYLE-GUIDE.md` and `docs/BACKEND-ARCHITECTURE.md`.

## 1. Handoff chain and preserved originals (off the sheets)

- **PM handoff brief:** `to-triage/2026-12-16_2341_claude-pm_Room-Trim-Plans-Reissue-Handoff.md` (from Unit 4 PM seat, Anthropic Claude Code, Claude Fable 5.2, session `26376188`; taken over on `unit4-xtm` by `claude-root-fable-5e5c842f`).
- **Original Gemini write-up (14 Dec 2026, updated 15 Dec 2026):** `to-triage/_done/2026-12-14_tisa_owner_Trim-Builder-Plans-R3-R4-R5-Locked-EN-ES-Publish-Handoff.gdoc` (Google Doc `17ERYzzUgiOgPXP0cVlISno6rDEpJPHCmGxFIK40OXKU`, kept in place).
- **Original Gemini Dec 15 source & HTML bundle:** `to-triage/unit4-trim-sheets-en-es-src-html-20261215.tar.gz` (kept as filed; imported verbatim as commit `7550f49` on branch `trim-sheets-dec15-handoff`).
  - **Exact starting files in commit `7550f49` built upon here:** `plans/trim-sheets/src/build_sheet_sets.py`, `plans/trim-sheets/src/build_trim_update.py`, `plans/trim-sheets/src/details.py`, `plans/trim-sheets/src/data/living-dining.json`, `plans/trim-sheets/SAVE-POINT.md`, and the baseline generator/data files from `63a5208` (`plans/trim-sheets/src/pagekit.py`, `plans/trim-sheets/src/trimdraw.py`, `plans/trim-sheets/src/es_translate.py`, `plans/trim-sheets/src/tools/check_sheet_sets.py`, `plans/trim-sheets/src/tools/update_wiki_documents_json.py`, `plans/trim-sheets/src/data/bedroom.json`, `plans/trim-sheets/src/data/hallway.json`, `plans/trim-sheets/src/data/sheet-layout.json`, `plans/trim-sheets/src/data/unit-plan.json`), adding `plans/trim-sheets/src/build_guided_plans.py` and `plans/trim-sheets/src/es_builder_dec17.py`, generating all eight standalone EN & ES 1-wall-per-page Guided Plans (`*_Guided-Plan_*_{EN,ES}.{html,pdf}`) and all eight EN & ES Builder Plans (`*_Trim-Plan-Sheets_*_{EN,ES}.{html,pdf}`), and dual-listing all 16 documents in both their room sections and `Walls & Floors`.
- **Live baseline on `origin/main`:** Dec 14 English Builder Plan set (`plans/trim-sheets/`, PR `#61`), merged through `origin/main` (`7522dd5`).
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

### 3A. 1-Wall-Per-Page Scaled Guided Plans — English & Mexican Spanish (`30` Letter landscape pages + `390×844` mobile view)

| File | Lang & Pages (`1` Wall / Page, `1/2" = 1'-0"`) | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html` | EN · `4` wall pages | `108616da25f54ba2f1e6eb27d312f04357652bb226e3d38a443720f48fa5761c` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf` | EN · `4` pages (`Type3=0`) | `6975e788efcbcfed4263e0477135df144661e455dcdaf11a6668cc975c090124` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_ES.html` | ES · `4` wall pages | `7c3c37ce31ec50bd3ffd18dac807044054ffc7f02bb82def4b65b74635718be4` |
| `living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_ES.pdf` | ES · `4` pages (`Type3=0`) | `37736c65d1de92c09385e8d66ce97b8726b9a9b3d5b25915970f931a622856bb` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.html` | EN · `4` wall pages | `29275b2f6feab0ac736dc29ebca5b3bbc9dbe484859fa23bc2dbcc4814830790` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf` | EN · `4` pages (`Type3=0`) | `a2a549342f5aa8d30188d5a39e44d9fb3910edfe401dfe005616a21ff36548b0` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_ES.html` | ES · `4` wall pages | `c3235df3d40e9f99da483df73a24cf7f1034c694265bc7aecc52781cb94b39df` |
| `dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_ES.pdf` | ES · `4` pages (`Type3=0`) | `3e0c94a0e88565dcf182711cd9fb00f61c7a581a65826494ce4bfa7b95687d93` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.html` | EN · `4` wall pages | `4efe7a83fa64f9c3ce914e41048b1da7f60d2aacb9fad4c88303c6cedcc9b28a` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf` | EN · `4` pages (`Type3=0`) | `2a06fc71e3d3d0d538daafc3fceca508252aaea55e0cd267fd427e6b21d8a345` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_ES.html` | ES · `4` wall pages | `e2d6a758fe1634ea18b17a3ede611092b0f60ece2f1bc17f3a8f15c0645d5462` |
| `bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_ES.pdf` | ES · `4` pages (`Type3=0`) | `64db3344c57f1efe2e1837a9d571ea83385d243a71164ebf7e69fe2ef4678aae` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.html` | EN · `3` wall pages | `3589cbc939abf02924ccf62366d40af196a860654d2fb34dba547c878e688f95` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf` | EN · `3` pages (`Type3=0`) | `742217a9e437f30ee2eb3de2e6c68f1457ad06f932d17f47adb184209c2adba2` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_ES.html` | ES · `3` wall pages | `b7cb7470ad5e61469741f28ce7f00520c08fccb6309bde20ab748fc2e79b4cf6` |
| `hallway/Unit4-Hallway-Trim-Guided-Plan_R5_ES.pdf` | ES · `3` pages (`Type3=0`) | `2a567de7c30d78ab49ce21f0a80fa132e5f22f0f9ed32a8b56f1a035385ff8dc` |

### 3B. Reissued Builder Plans — English & Mexican Spanish (`122` Letter landscape pages, `Type3=0`)

| File | Lang & Sheets | SHA-256 |
|---|---|---|
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html` | EN · `17` sheets (`LR-00`..`LR-06b`) | `48ee75b95278db2c0198050156d2f6477e277825fd4f7f4b66f6f03d2d05f609` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf` | EN · `17` pages (`Type3=0`) | `10aa9594e92729f73dcf85469224e4fe758e01d33fa2eb27fcfbebfcf8bd98a4` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.html` | ES · `17` sheets (`LR-00`..`LR-06b`) | `dd2019f5eb7335df9c6484fa8102d33a0e1af4b93ed84fbab11267209d17ccec` |
| `living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_ES.pdf` | ES · `17` pages (`Type3=0`) | `b1aa47b3e755530642c5ccf9ab738cf6d0d4dc13edddc49054effe605386ca3c` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html` | EN · `18` sheets (`DR-00`..`DR-07b`) | `b70ca6fdde55da0eae07e26b52d0cf4b7964711a77747211966dba63849ccfe1` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf` | EN · `18` pages (`Type3=0`) | `277d43b08b33080a12fdd89d855e9920af0caa28ccfe818451742c29f4f012cd` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.html` | ES · `18` sheets (`DR-00`..`DR-07b`) | `3120a998efc0a5da34a3d2765f1204a92f0b3bf2de6d1c0bf8094f9b8bef7de8` |
| `dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES.pdf` | ES · `18` pages (`Type3=0`) | `e56dc4810383d86c0b7f1814f2316e9101b14b74824697c067f7528df85d3fd6` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html` | EN · `13` sheets (`BR-00`..`BR-05b`) | `ebd8e4cef01d378e1326d64a15b92ebc287e9789c38d9920954f6e2779ff3d26` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf` | EN · `13` pages (`Type3=0`) | `f6277d9cf15a75ca6c3a4b6ef26d1f1a5fac919cccf04ced439c0054179521ad` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.html` | ES · `13` sheets (`BR-00`..`BR-05b`) | `893b089f66327579cef26b30e6808dd455c4289a4108b84f27a28f15e4058f0f` |
| `bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_ES.pdf` | ES · `13` pages (`Type3=0`) | `4892ad8594d801a555380bcff027f92cbdcef49c14c79221636d62e318510f58` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html` | EN · `13` sheets (`H-00`..`H-04d`) | `cd0b3d3347d302e6c8e6e37d1e991947ac4fc47a9524ef3a1eb7cb62fd8f9f7c` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf` | EN · `13` pages (`Type3=0`) | `4a96ab24c2339d370013c583eaf9579923b72e49ba9e4f74f3c18670b40506ae` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.html` | ES · `13` sheets (`H-00`..`H-04d`) | `f3d5c0ec0352db7925e18119bb32e2839fbabe42cad11899da792f44fcf48072` |
| `hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_ES.pdf` | ES · `13` pages (`Type3=0`) | `d8ba6703178872772538e34e6b4747aecb899ad51fa2ff4e84992ad1c9ffc10a` |

### 3C. Source generators, translators, tools & shared room JSON

| File | Role | SHA-256 |
|---|---|---|
| `src/build_guided_plans.py` | 1-wall-per-page `1/2" = 1'-0"` scaled EN & ES Guided Plan generator | `03102528cf7436fa69ae800137b96195c91f923fce62523a0317770871d3f7d8` |
| `src/build_sheet_sets.py` | Builder Plan sheet paginator & schedules (EN & ES) | `0d27977a1b7238542ebedeef8a673686184a2113eb209fd4f4160410a6449571` |
| `src/build_trim_update.py` | Figure & key-plan builder | `e70b2d4152714f593e05ec2d7b2072b84837543e8a113d25f32628e07be86001` |
| `src/details.py` | Section & detail SVG generator | `8eb721e5d91f81ff677fe28a63794366d1d1584a551de8a3ccb6d9550f4348f9` |
| `src/pagekit.py` | Legend, frame row & CSS helpers (`0` `-apple-system`) | `736ac13530c1640c53db19531858fd93d9270fb7d137202dd63bdc3188b99839` |
| `src/trimdraw.py` | Room elevation SVG engine (`rect` text halos, `0` Type3 strokes) | `282385c953dae01f1f4c3c40e6a6b526201af1597ab006a915a81ce6ecb1cf8f` |
| `src/es_translate.py` | Pure-stdlib HTML/SVG Spanish translator for Builder Plans | `7122a017eb3379d0e5de9cf3b8c8651e4cda263a5fb585034c30f85250e0a9a2` |
| `src/es_builder_dec17.py` | Dec 17 Mexican-Spanish dictionary (`1,006` plain-name Builder strings) | `7ee06436098da3370685402868549cf80bf605322bf6f0f62c00f9a0d146828c` |
| `src/tools/check_sheet_sets.py` | Sheet, PDF & `Type3=0` font verification gate (`*_E[NS].pdf`) | `8cd535d0b6a9e5149f05aeaed41647f95c5c00b1900dad378db72f1887437d5c` |
| `src/tools/update_wiki_documents_json.py` | EN & ES dual-listing & `pdf-files.json` updater | `9560540392fc3101247a6e333e6994dc364da9f279e53134ac10c2545f88d3a8` |
| `src/data/living-dining.json` | Living & Dining room geometry/notes (`Room Circuit 9/10`) | `a5085e2553bc869a56d2925dcbbee477e9edf9d274a460544e355bc91f9dbc8d` |
| `src/data/bedroom.json` | Bedroom geometry/notes (`Room Circuit 9`) | `c25be1cd7dcce44643db69e63a7258cd9315fdf9a371676e54c2af22243b24af` |
| `src/data/hallway.json` | Hallway geometry/notes (`Room Circuit 10`, `104-1/16"` South rail) | `146421e8da2d3a4b306a279ac02d608766c0b14b04a209ab9671adb55e86c164` |
| `src/data/sheet-layout.json` | Deterministic Chrome block layout | `b14607a8e4eb49636cad8f782c5c5bf9c6f8f852e1aa9dbe708da7410a124f8a` |
| `src/data/unit-plan.json` | Whole-unit room outline & active-wall locator vectors | `b6811ecbf66138e0e169ede2a41fb900734863240a090ec168f973e9ddbdbc7c` |

### 3D. Dual-Listing in Room Sections AND `Walls & Floors` (`#paint-floors`) — EN & ES Parity

All 16 plans (`8` Guided Plans + `8` Builder Plans across EN & ES) are dual-listed in **both** their respective room sections and `Walls & Floors`, paired via `pairId`, registered in `content/data/pdf-files.json` + `content/data/document-dates.json`, and compiled into `index.html`:
- **`Living & Dining` (`#living-dining`, `content/pages/living-dining/documents.json`):** `u4-living-room-trim-guided-plan-r3-{en,es}`, `u4-dining-room-trim-guided-plan-r3-{en,es}`, `u4-living-room-trim-builder-plan-r3-{en,es}`, `u4-dining-room-trim-builder-plan-r3-{en,es}` (`8` entries).
- **`Bedroom` (`#bedroom`, `content/pages/bedroom/documents.json`):** `u4-bedroom-trim-guided-plan-r4-{en,es}`, `u4-bedroom-trim-builder-plan-r4-{en,es}` (`4` entries).
- **`Hallway` (`#hallway`, `content/pages/hallway/documents.json`):** `u4-hallway-trim-guided-plan-r5-{en,es}`, `u4-hallway-trim-builder-plan-r5-{en,es}` (`4` entries).
- **`Walls & Floors` (`#paint-floors`, `content/pages/paint-floors/documents.json`):** all `8` Guided Plans + all `8` Builder Plans (`16` entries).

## 4. 1-Wall-Per-Page Guided Plan Equal-Scale (`1/2" = 1'-0"`) & `390×844` Mobile Usefulness Audit (`30 / 30` EN & ES Wall Pages PASS)

- **Owner direction (`2026-12-17 02:43–03:37 PT`, `[RUL-20261217-97..103]`):** *"what i want from the guided plan is a wall by wall ... without so much extra info"*, *"plus your renderings in teh guided plan aren't to scale at all"*, *"no one or two walls per sheet, don't jam them all"*, *"so one wall per page should be fine"*, `"/goal ok make sure you build one of these for each room, then go ahead and publish to hte wiki"`.
- **Equal `1/2" = 1'-0"` (`1 : 24`) Architectural Print Scale (`S = 4.00` inside identical `780 × 554` `viewBox` across all `30` EN & ES wall pages):**
  - Printed on Letter Landscape (`780 CSS px` = `8.125 in.` stage width): `12` real inches = `48 CSS px` = `0.500 in.` (`1/2" = 1'-0"` at `100%` print; header warns `do not measure off phone`).
  - Desktop (`1280×900`): `4.1656 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`).
  - Mobile (`390×844`): `1.7948 px/in` across every wall in X and Y (`max_scale_spread = 0.00000 px/in`), with `12.2 px` HTML `Frame sizes`, `Heights from floor`, `Steps & holds`, and `Check` bullets readable without pinch-zooming.
  - Print / PDF: strictly `1` wall per page (`4 / 4 / 4 / 3` = `15` EN pages + `15` ES pages verified at `150 DPI` and in PDF.js), `0` Type3 fonts, `0` jammed multi-wall grids, `0` store SKUs on Guided sheets (`[RUL-20261214-06]`).

| Guided Plan | Lang | PDF Pages (`1` Wall/Page) | Desktop `px/in` (`Δ`) | Mobile `px/in` (`Δ`) | Screens / Wall (`390×844`) | `scrollW` | Controls (`>=44px`) | Words / Wall Page | HTML Facts Font | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **Living Room R3** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.09–1.21 / 2.4` | `390` | `11 / 11` (`100%`) | `180–239 / 430` | `12.2 px` | **PASS** |
| **Dining Room R3** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.19–1.23 / 2.4` | `390` | `11 / 11` (`100%`) | `225–243 / 430` | `12.2 px` | **PASS** |
| **Bedroom R4** | EN | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.09–1.21 / 2.4` | `390` | `11 / 11` (`100%`) | `181–248 / 430` | `12.2 px` | **PASS** |
| **Hallway R5** | EN | `3` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.15–1.19 / 2.4` | `390` | `10 / 11` (`100%`) | `193–220 / 430` | `12.2 px` | **PASS** |
| **Sala R3** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.12–1.27 / 2.4` | `390` | `11 / 11` (`100%`) | `193–256 / 430` | `12.2 px` | **PASS** |
| **Comedor R3** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.19–1.25 / 2.4` | `390` | `11 / 11` (`100%`) | `235–261 / 430` | `12.2 px` | **PASS** |
| **Recámara R4** | ES | `4` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.10–1.23 / 2.4` | `390` | `11 / 11` (`100%`) | `192–269 / 430` | `12.2 px` | **PASS** |
| **Pasillo R5** | ES | `3` pages | `4.1656` (`0.00000`) | `1.7948` (`0.00000`) | `1.17–1.21 / 2.4` | `390` | `10 / 11` (`100%`) | `209–244 / 430` | `12.2 px` | **PASS** |

## 5. Open owner selections, field-tape checks, and author verification receipt

- **Open for Tisa (shown as open choices):**
  1. **Shared picture-frame moulding profile (one store choice for all four rooms):** Choice A (`about 1-1/4 in. × 3/8 in.` unfinished hardwood, Lowe's `105671`), Choice B (`1-3/4 in. × 9/16 in.` primed hardwood, Lowe's `158485`), or Choice C (`1-3/4 in. × 3/4 in.` unfinished hardwood, Lowe's `123318`), plus Bedroom middle chair-rail stock and Hallway `2-1/2 in.` gallery chair-rail stock.
  2. **Bay/panel options:** Living North `1 : 2 : 1` wide-middle vs `3` equal bays; Dining North `2` equal bays vs `3` equal bays; Bedroom North `Lower 2` behind bed vs plain wall; Hallway East entry panel single outline vs double inner outline; `8 in.` working gap above Living fireplace shelf and Dining buffet top.
  3. **Finish & device selections:** Horizontal receptacle cover-plate style; exact white color-drench shade/sheen (Living, Dining, Hallway) and exact dark color-drench shade/sheen (Bedroom) after room-light sample boards.
- **Author checks completed (`2026-12-17`):**
  - `check_sheet_sets.py --require-es`: `CHECKS PASS` (`0` findings across `3,054` EN & ES Builder drawing labels + `src/*.py` hygiene + `0` `/Subtype /Type3` fonts across all `16` EN & ES Guided & Builder PDFs).
  - `tools/check_print_sheets.py`: `PRINT SHEETS PASS (0 findings)` across all `16` HTML plans (`8` Builder + `8` Guided).
  - `tools/fast_preflight.py`: `{"ok": true, "js_checked": 42}` (including `check_wall_trim_dual_listing`, `build.py --check`, JS syntax, seed validation, and backend airlock).
  - Visual & Playwright inspection + Cross-Family 3-Role Pre-Publish Review (`04 Reviews/2026-12-17_Claude-Opus-Route2_Room-Trim-Plans-PR-72_{Records,Build,Reader}-Review_R1.md`): all `122 / 122` EN & ES Builder PDF pages + all `30 / 30` EN & ES 1-wall-per-page Guided PDF pages rendered at `150 DPI` and visually inspected; all Round-1 `Records`, `Build`, and `Reader` findings resolved (`continuity/CURRENT-DECISIONS.md` & `continuity/TISA-RULINGS.md` `[RUL-20261217-95..103]` synced in place; Guided pages omit store SKUs/codes and carry `12.2 px` phone-readable 1-item-per-line `Frame sizes`, `Heights from floor`, `Steps & holds`, and `Check`; `"1:1"` replaced everywhere with `1/2" = 1'-0"` print scale + `do not measure off phone`; Builder candidate/fastening tables standardized to `1 in.` plaster-and-lath with `2-1/8" 18-ga` / `2-1/2" 16-ga` stud nails; `LR-00b` & `DR-00b` key-plan labels unclipped; room receptacles synced to `Room Circuit 9/10` per `[RUL-20261217-85]`); all `4` Crew Wiki routes (`#living-dining`, `#bedroom`, `#hallway`, `#paint-floors`) verified in both EN and ES UI languages.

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
