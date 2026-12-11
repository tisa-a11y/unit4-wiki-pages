# SAVE-POINT — Kitchen Hood Exhaust English field-guide draft

## Current review draft — 2026-12-11T11:48:48Z

**Status: DRAFT — technical-source reconciliation pending.** The English Guided Plan has been rebuilt into readable work segments and rendered for layout review. Root is auditing and correcting the upstream Builder/data basis. This draft is **not an installation release, an approved English edition, or a published plan**. The visible top banner says “Draft · Technical review in progress.” Tisa requires English approval before any Spanish work.

### Current owner direction and scope

- Tisa wants an actual field guide: work-sized segments, dominant images/diagrams, useful tips, tools/materials/equipment at the work, and clear navigation. Existing Part numbers are preserved.
- The ceiling box is canceled. Its wood boards, box-only attic cleats and box fabrication instructions are removed from this English draft. The metal-cover extension is one compact **open-for-later** card; no product choice or cut/attachment detail is supplied.
- Attic-to-roof work has priority. The top **Attic & roof** link opens the route-survey section. Roof exit, waterproofing, support connection and makeup-air conditions remain unresolved where applicable. Cone/curb alternatives are not treated as necessary or exhaustive.
- Current work is survey/preparation. Final hookup, duct installation and further cuts remain held. The connection and duct segments explicitly describe later work; circuit 7 remains off during the hookup hold.
- `guided-en.html/pdf` is the complete presentation draft with nine work sections: orientation; hood mounting; connection access; attic/roof survey; duct joining; duct support; open roof detail; supplies/tools; checks/references with the open metal-extension card. It is still subject to upstream technical corrections.
- `readability-preview-en.html/pdf` is a two-section sample: orientation and representative hood mounting. It supersedes the earlier wood-box sample. Root opened the sample visibly at `http://127.0.0.1:8768/readability-preview-en.html`; owner approval is not recorded.
- Builder, Interactive and Spanish outputs are outside this author's edit scope. Their inherited R10 information is not validated by this draft. Root owns their technical reconciliation and the eventual normal-hook push/PR; no merge or publication is authorized here.

### Sources and open technical dependencies

- Current installed hood height, floor buildup and cover-to-ceiling gap are unverified in `kitchen/SPEC.md`. Neither the historical nine-inch gap nor planned 67-inch AFF hood bottom is used as a measured fabrication value. The 66-inch attic height was recorded near the hatch, not verified on the hood line.
- The schematic straight six-inch route and no-rafter-cut condition come from the existing project direction. The existing ceiling opening must be checked against the actual hood outlet. Drawings explain relationships; they do not establish measured site geometry.
- The hood mount reference is the original Zephyr Savona manual, printed page 4 (PDF page 5): mounting line 9 9/16 inches above hood bottom, 9 27/32-inch mounting spread checked on the actual hood/template, hang on wall screws and tighten from inside. Viking's 30–36-inch cooktop clearance governs. Exact screw selection remains open; the SPEC's 1½-inch wood bite is retained pending upstream review.
- **Inherited details still under audit:** down-facing crimp/1½-inch duct overlap, three #8 × ½-inch joint screws and sealing sequence; 1½-inch strap/#10 × 1½-inch support screws and actual load-bearing connection; inferred 12-inch electrical plate clearance/90° whip fit; planned duct stock; makeup-air and completion checks. The new support diagram explicitly leaves the connection unresolved. The guide must be synchronized to root's accepted Builder/data corrections before it can be treated as authoritative.
- The real photo is `wiki-images/kitchen-west-range-open-studs.jpeg` (Oct 26 `IMG_5152.jpeg`, P03 in the kitchen source register). It shows historic west-wall orientation, not an installed hood or present ceiling gap. The supposed Dec 4 hood photo was found to depict a hallway and is not used.

### Verified presentation checks

- Fast static preflight: `{"ok": true, "js_checked": 42, "elapsed_sec": 10.41}`.
- Existing folder checker: `PRINT SHEETS PASS (0 findings) {}` and `CHECKS PASS (0 print-sheet, overflow, clip, overlap, or <8pt typography findings)`.
- Direct Chrome readback at **390×844 light/dark** and **1440×1000 light**, for both full guide and sample: zero page errors, horizontal overflow, SVG text clipping or visible link/summary targets below 44px. Native contents links were clicked, not only checked as strings.
- Attic & roof link lands at route top **16.45px** on 390px and **15.94px** on 1440px. Smooth scrolling was removed so a click lands immediately. Every contents link makes its heading visible; the last desktop section naturally stops at document bottom with its heading at 157.83px.
- Plain Chrome PDFs: **9 Letter pages** for the full guide and **2 Letter pages** for the sample. Read back the rasterized full PDF contact sheet and the detailed mounting page; no orphan footer page remains. Controls do not print. Author screenshots/check JSON live under `/tmp/hood-field-guide/` (temporary evidence, not published assets).
- Full-guide phone section heights: overview 1,399px / 1.66 screens; mounting 1,559px / 1.85; connection 1,252px / 1.48; survey 1,210px / 1.43; joints 1,193px / 1.41; support 1,238px / 1.47; roof 1,007px / 1.19; supplies 1,142px / 1.35; checks 1,275px / 1.51. Visible words range 150–303 including labels/navigation. The draft-status banner raises overview height; source-audit status is kept visible rather than hidden to meet a count target.
- **Not yet done:** upstream technical reconciliation, resulting re-render, independent technical/reader review, Tisa's English approval, normal push gates and publication. No Spanish was changed.

### Branch and loaded skills

Working branch: `feat/hood-readable-english-20261211`. Root verified remote branch presence at unchanged `e9dc93740465783f4e5f1cd89395adaf352e80f2` before new drawing. Initial ordinary push exposed unrelated inherited gate failures, corrected in separate commits by root/another owner. Root controls the next ordinary push; no hook bypass is authorized.

Loaded: `plan-producer` r30; `unit4-plan-producer` r12; `builder-drawings` r10; `unit4-ux-ui-and-usability` r8; `unit4-interactive-plan-builder` r18; page-usefulness-audit and review-checklist references. Consulted repo AGENTS, frontend/backend/product/content documentation and relevant kitchen/attic/decision sources. No specialist approval is claimed.

### How to edit this draft without replacing the Builder output

The editable HTML files are standalone and can be edited directly. For durable regeneration, edit `src/guided_crew_edition.py`; `build_crew_guided_html(data)` retains the shared generator interface. During root's Builder audit, regenerate **only** Guided:

```python
from pathlib import Path
import importlib.util, json, sys
source = Path("plans/kitchen-hood-exhaust/src/guided_crew_edition.py")
spec = importlib.util.spec_from_file_location("guided_crew", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
sys.path.insert(0, str(source.parent))
from build_hood_exhaust import nowrap_fractions
plan_data = json.loads((source.parent / "hood-exhaust-data.json").read_text())
(source.parent.parent / "guided-en.html").write_text(
    nowrap_fractions(module.build_crew_guided_html(plan_data)))
```

Rebuild either PDF in plain Chrome: open the matching HTML → Print → Save as PDF, Letter, backgrounds on, browser headers/footers off. No build framework or package install is needed. The normal shared generator will call the new Guided renderer when root intentionally rebuilds all upstream outputs later.

### Current draft hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| `src/guided_crew_edition.py` | 38,113 | `bdf90b128719523917f8b0fc4ffcbec0479cbaa3ed9e96ab8b72d9d25dbbaae6` |
| `guided-en.html` | 764,999 | `ff7bcaae41e70953c6f410ab68cfbd001cf7487bb3e05fe439dcd633b0e9bd96` |
| `guided-en.pdf` | 1,703,313 | `223b94a09d32cc1e96a80328c50da2c126228199586444f8572d9f910c3d1a5c` |
| `readability-preview-en.html` | 745,713 | `868907b076a89786b79495651d03e3b6c5bd8fc4d14b1e30fa588a77ff50edae` |
| `readability-preview-en.pdf` | 1,263,641 | `9ac29788032fb246cd84201a193f59e0263a8b6f45ba85a3b0c629e31d92e39b` |

## Historical R10 save point (superseded where the current draft and owner direction say otherwise)

The following preserved receipt describes the previous R10 edition. Its “staged” wording is stale because PR #38 was merged. Its canceled ceiling-box instructions, presumed exhaustive roof options and nominal field dimensions are historical, not current instructions.

- **Watermark (`date -u`):** `2026-12-10T08:26:44Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R10` 3-tier suite implementing **`[RUL-20261209-14]`** (*"if there are options, give instructions for both, don't make me choose what I haven't researched or had time to look into"*) and **`[RUL-20261209-13]`** (*"skip the opus reviewer"*):
  1. **Builder Plan (`builder-en.html/pdf`, 6 pp `HE-01..HE-06`):** Full technical drafting reference with side-by-side `1:6` & schematic details, pipe-cut formulas, waterproofing sequences, and net-vs-buy schedules for **BOTH Flat-Roof Options** (`HE-03`: Option A `8"–12"` Tall Cone vs. Option B Site-Built `11"×11"` Inside `2×10`/`2×12` Wood Curb `8"+` above membrane + `45°` cants + `14-1/2"` curb cap), **BOTH 3-Sided Ceiling-Box Joinery Options** (`HE-02`: Option A Square Butt-Lap `1×14` Pine vs. Option B `45°`-Mitered `3/4"` Poplar on the same four `2×2` cleats), and **BOTH Pre-Cut Makeup-Air Paths** (`HE-05`: Path A Natural Infiltration Draft Check vs. Path B Interlocked `6"`–`8"` Damper).
  2. **Dedicated Guided Plan (`guided-en.html/pdf`, 10 pp `Part 0..Part 8` across `Sheet 1..10`):** Warm `#fffefa` field Crew-Guide (`src/guided_crew_edition.py`) with **19 focused diagrams**, dedicated full-sheet **`Part 4A` (Sheet 5/10: Roof Option A Tall Cone)** AND **`Part 4B` (Sheet 6/10: Roof Option B Wood Curb)**, dual-option ceiling-box instructions in **`Part 5` (Sheet 7/10)**, rule-12 `Field decision` cards explaining when and how to choose on site without blocking on an unresearched owner pick, and printable checkbox cards for Supplies (`Part 6`, with separate Option A & Option B rows) and Tools (`Part 7`).
  3. **Dedicated Mobile-First Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json` + `plans/vendor/u4-plan-nav.js`, 5 steps, one step on screen at a time):** Phone-native `360`-unit SVGs above the fold (`firstSvgTop <= 260 px`, zero SVG text clipping) with **live 1-tap `[Option A: Tall Cone]` / `[Option B: Wood Curb]` toggles on Steps 3 & 4** and **`[Option A: Butt-Lap Pine]` / `[Option B: 45° Poplar]` toggles on Step 5** that dynamically redraw the step SVG, pipe/board cut math, step checklist, and active shopping badge while keeping all screens under the `390×844` control (`<= 18` task) and word (`<= 255` stage) budgets.
  Iterating printed sheets in English first per `[RUL-20261208-12]`; verified `origin/main` has zero `plans/kitchen-hood-exhaust/`; pre-publish gate runs on the 3 independent specialized Gemini reviewers (`[RUL-20261209-09]`; Opus skipped per `[RUL-20261209-13]`); awaiting Tisa's publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Locked Owner Rulings & Dual-Option Coverage (`[RUL-20261209-14]`)
- **Locked Owner Rulings:**
  - **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` smooth rigid metal hood exhaust through `121-1/2"` ceiling, `66"` attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
  - **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Confirmed **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) is roughed in on site (`West wall wood hood backing` kept as a prerequisite under the West Range Wall Plan to verify before close-in), and asked whether the `R1` flat-roof cap height was too low above the roof penetration.
  - **`[RUL-20261209-06 .. -08]` (Tisa, `2026-12-09 17:28–20:59 PT`):** Dedicated Guided Plan, Builder Plan, and mobile-first Interactive Plan complete with equipment & supplies, genuinely distinct by purpose, and intuitive on phone.
  - **`[RUL-20261209-09]` & `[RUL-20261209-13]` (Tisa, `2026-12-09 22:27:54 & 23:19:58 PT`):** Run 3 independent specialized Gemini reviewers with loaded role-specific skills; skip the Claude Opus reviewer.
  - **`[RUL-20261209-14]` (Tisa, `2026-12-09 23:24:57 PT`):** *"if there are options, give instructions for both, don't make me choose what I haven't researched or had time to look into"* — Both viable options are fully drawn, dimensioned, scheduled, and instructed side by side:
    1. **Flat-Roof Penetration (`8"` minimum vertical height above membrane; both use the same `3 × 5-ft` `26-gauge` pipe sticks & `12"–18"` clear raised `6"` gooseneck damper cap):**
       - **Roof Option A (Tall-Cone Flashing Jack — positive-draining roof):** `8"–12"` tall-cone flat-roof flashing jack bonded by crew + pipe cut to `cone + 4"` (`12"–16"` above deck; `23-3/4"–27-3/4"` pre-cut 3rd stick) + `6"` storm collar `1/4"` above cone + `6"` gooseneck cap.
       - **Roof Option B (Site-Built Wood Roof Curb — ponding zone or thick gravel roof):** `11"×11"` inside (`14"×14"` outside) `2×10` (`9-1/4"`) or `2×12` (`11-1/4"`) Douglas fir curb anchored `8"+` above membrane + four `45°` cant strips + crew base flashing wrapped up & over curb top + pipe cut to `curb + 3"` (`12-1/4"–14-1/4"` above deck; `~24"–26"` pre-cut 3rd stick) + `14-1/2"×14-1/2"` metal counterflashing cap adapter screwed horizontally through `2"` side skirt only + `6"` storm collar & gooseneck cap.
    2. **3-Sided Painted Ceiling Box (`8-7/8" × 7-5/8"` clear inside opening on the same four `2×2` corner cleats & two `12"` `2×4` attic blocks; ripped to `measured gap + 1"`):**
       - **Ceiling-Box Option A (Square Butt-Lap `1×14` Primed Pine):** Straight `90°` cuts (`10-3/8"` front overlapping two `7-5/8"` square side returns), shellac/alkyd primer on all 6 faces, `18-gauge` corner brads + `16-gauge` cleat nails.
       - **Ceiling-Box Option B (`45°`-Mitered `3/4"` Primed Poplar — zero visible end-grain):** `45°` front miters (`10-3/8"` outer front + two `8-3/8"` outer sides), PVA-glued & cross-pinned on bench, all 6 faces primed, slid over the same 4 cleats & pinned (`16-gauge`).
    3. **Pre-Cut Makeup-Air Check (`685 CFM` hood + attic gas furnace):**
       - **Path A:** Heating contractor confirms natural infiltration passes worst-case closed-window furnace draft check (verified at heating start-up; `0` added duct).
       - **Path B:** Heating contractor installs an interlocked `6"`–`8"` fresh-air makeup damper in heating scope via current relay on Circuit 7 (this straight-up `6"` hood duct installs identically).

## 2A. Verified vs. Planned Dimensions & Straight-Up Vertical Takeoff (`0` Elbows, All 3 Sticks Crimped End Down)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South = `0"` left, North = `66-1/4"` right: `18"` south base + `30"` range bay + `18"` north base + `1/4"` north wall filler scribe — verify on site); planned hood & `6"` pipe centerline = **`33"`** (`3-3/4"` collar center off finished wall tile -> `3/4"` behind pipe at `33"` center, `7/8"` to `1-3/4"` along curved pipe wall opposite the offset `35-1/4"` planned `1-gang` box with `2-3/4"` cover plate); Magicplan ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"` — verify floor buildup on site).
- **Appliances (`documents/manuals/`):** `Zephyr Savona ZSA-E30AS` (`29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D telescoping stainless chimney covers `111"–117"` AFF; `685 CFM`; `6"` vertical round outlet; `100` eq. ft max) over `Viking VGCC5304BSS` (`30"` gas range, `36"` target cooktop, `1"` island trim -> `30"–36"` clearance = `66"` min AFF up to `measured HD-1 cover-plate bottom − 12"`, **`70-1/4"` upper stop if plate bottom is `82-1/4"` AFF; `67"` AFF planned** -> `77-3/4"` collar).
- **Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)** recorded near attic hatch (verify at `33"` plumb line).
- **Net Straight `6"` Pipe (`142-3/4"` Option A / `141"–143"` Option B Nominal; `11 ft 3 in to 12 ft 7 in` Full Range Across Both Options):** **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe (`15 ft`; all 3 sticks oriented crimped end pointing DOWN; 1st stick lowered vertically from the `66"` attic through the ceiling hole into the `77-3/4"` hood collar) + `2` backup connector sleeves + `0` elbows** (`42` of `100` eq. ft).

## 2B. Measured `390×844` Mobile Crew-Screen Counts (`plan-producer` `2026-12-09-r26` §0A — Option A & Option B Verified)
Measured via headless Chrome Playwright at `390×844` CSS px (`?lang=en&embed=1`, drawers collapsed, all step tabs & arrows `>= 44 px` tall, zero SVG text clipping in both Option A and Option B):

| Crew Screen | First SVG Top (`target <= 310 px`) | Scroll Height (`target <= 2.95 screens`) | Tappable Controls (`target <= 18 task / <= 25 total`) | Visible Words (`target <= 255 stage / <= 355 incl. SVG`) | Result |
|---|---:|---:|---:|---:|---|
| Step 1 (`#step-1`, Option A) | `258 px` (`<= 310 px`) | `2.66 screens` (`<= 2.95`) | `18` task / `24` total (`<= 18` / `<= 25`) | `240` stage / `314` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 2 (`#step-2`, Option A) | `258 px` (`<= 310 px`) | `2.74 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `241` stage / `315` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 3 (`#step-3`, Option A) | `258 px` (`<= 310 px`) | `2.63 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `244` stage / `333` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 4 (`#step-4`, Option A) | `239 px` (`<= 310 px`) | `2.59 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `236` stage / `317` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 5 (`#step-5`, Option A) | `258 px` (`<= 310 px`) | `2.79 screens` (`<= 2.95`) | `17` task / `23` total (`<= 18` / `<= 25`) | `247` stage / `341` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 4 (`#step-4`, Option B Curb) | `258 px` (`<= 310 px`) | `2.69 screens` (`<= 2.95`) | `14` task / `20` total (`<= 18` / `<= 25`) | `246` stage / `331` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 5 (`#step-5`, Option B Poplar) | `258 px` (`<= 310 px`) | `2.79 screens` (`<= 2.95`) | `17` task / `23` total (`<= 18` / `<= 25`) | `248` stage / `342` incl. SVG (`<= 255` / `<= 355`) | PASS |

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical R10 dual-option dimensions, supplies (Option A & Option B), tools & 5 rule-12 field decisions | `24,989` | `83c368e660e9e20011f2ad53ecebccfff9b560e35a6a3d241db3edfb56ab4188` |
| `src/build_hood_exhaust.py` | Deterministic R10 Technical Builder Plan (6pp HE-01..HE-06) HTML & SVG generator covering both options | `73,345` | `8f49175123549b57bcdf942d310986410342ea275eadbeb43eb069d1261e7e29` |
| `src/guided_crew_edition.py` | Deterministic R10 Crew-Guide Edition Guided Plan (10pp, 19 diagrams incl. Part 4A & Part 4B) | `77,137` | `b495887111b26b025e408ea0526dc589b5cd165d56f40d1a11030781f36d254f` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt / nowrap-fraction gate | `6,281` | `f1c8b6e9d2b3a3d17291da4a25424dc71eccff43b2f2875a786828a4a5a856f6` |
| `builder-en.html` | Technical Builder Plan HTML source (HE-01..HE-06) | `71,431` | `308b493fe6312a122a3d15b95aec0c1d722e2fc15d48bc4f300dee0fa7f265eb` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (6 pages: HE-01..HE-06) | `1,001,825` | `ce299753920d36044d41237bb44ed2271ea1f9b0a9a3037bccfa816229cf685a` |
| `guided-en.html` | Crew-Guide Edition Guided Plan HTML source (Part 0..Part 8 incl. Part 4A & Part 4B) | `103,889` | `ca0470a52beb41753508c9fda251ee02e61a79e62ab58bc9b272f7fb93b72957` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (10 pages: Sheet 1..10) | `1,972,579` | `708c99678fcf86462b2e04bfa807e53b143377caf1cf285b8c1bb994084104c0` |
| `index.html` | Mobile-first one-step-at-a-time Interactive Plan shell, >=44px tab targets & clean @media print CSS | `10,731` | `99cd7a3e316a0730dde21b7a4c8a5b6b9e771255349e505c43ef06d00cc7172f` |
| `hood-exhaust-app.js` | Mobile-first Interactive Plan renderer with live Roof Option A/B & Box Option A/B SVG + step toggles | `128,051` | `a5fe11bb8755ef258e5511a6184d9b5daca5193c5097c9c326cea82a02bd936e` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (byte-identical to SMB kitchen/) | `28,704` | `3f5090845fefd3fd077cc12d05ee64d4b3f08b695f5b1be3fa9898ce1369ef98` |
| `content/data/kitchen-west-ks4-plan-data.json` | Companion West Range Wall JSON seed synced 1:1 with straight-up R10 dual-option route | `61,132` | `dcfb739af8b4d65098015e808f676ce0e9a96a3788d2a47680645817a1d4c14f` |
| `plans/vendor/u4-plan-nav.js` | Shared interactive nav & STATIC_PDF_MAP entry (EN guided-en.pdf; empty ES hidden) | `83,020` | `904c97936d5b565448717d8f343f1b57abe98893e8e74971c0e4784865b9457a` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py` / `src/guided_crew_edition.py`) and regenerate HTML:
   ```bash
   python3 -B plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run print-sheet hygiene, overflow, SVG collision, `>= 8.0 pt` effective font-size, and `span.nb` unbroken-fraction gate:
   ```bash
   python3 -B tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   /Users/tisavo/Code/unit4-pages-fix2-staging/.venv/bin/python3 -B plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
   ```
3. Rebuild `builder-en.pdf` (6 pages) and `guided-en.pdf` (10 pages) with plain Google Chrome and isolated `--user-data-dir`:
   ```bash
   TMP_CHROME_DIR="$(mktemp -d)"
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --user-data-dir="$TMP_CHROME_DIR/b" --print-to-pdf=plans/kitchen-hood-exhaust/builder-en.pdf \
     "file://$(pwd)/plans/kitchen-hood-exhaust/builder-en.html"
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --user-data-dir="$TMP_CHROME_DIR/g" --print-to-pdf=plans/kitchen-hood-exhaust/guided-en.pdf \
     "file://$(pwd)/plans/kitchen-hood-exhaust/guided-en.html"
   rm -rf "$TMP_CHROME_DIR"
   ```

## 5. Open Field & Owner Items (Both Options Instructed; Printed Explicitly as Open)
1. **OPEN (Both Options Fully Instructed — Select After Roof Check) — Flat-roof exit Option A (`8"–12"` tall cone) vs. Option B (`11"×11"` inside `2×10`/`2×12` wood curb `8"+` tall + curb cap):** Crew inspects slope and membrane in Part 2 before buying Option A or Option B flashing materials.
2. **OPEN (Both Options Fully Instructed) — 3-sided ceiling box Option A (square butt-lap `1×14` pine) vs. Option B (`45°`-mitered `3/4"` poplar) & paint color:** Both use the same four `2×2` cleats; confirm paint shade/sheen with owner before topcoat and cut height after raising covers.
3. **OPEN (Both Paths Documented) — Pre-cut makeup-air check (Path A natural infiltration draft test vs. Path B interlocked `6"`–`8"` fresh-air damper):** Heating contractor confirms before roof cut; crew waits for owner's go.
4. **OPEN — Old south-chase former kitchen duct cap:** Keep disconnected; trace endpoints and measure diameter before buying cap.

## 6. Skills Loaded (`read_file` Verified)
- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-09-r26`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-09-r8`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-08-r9`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-09-r17`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-09-r7`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/hvac-venting-flue/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-09-r5`)
- `/Users/tisavo/Agent-Skills/skills/trade-roofing-exterior/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/trade-painting-finishes/SKILL.md` (`2026-11-30-r2`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-materials-and-orders/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-08-r11`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-08-r13`)
- `/Users/tisavo/Agent-Skills/skills/preserve-drive-file-id/SKILL.md` (`2026-12-03-r1`)
