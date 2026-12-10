# SAVE-POINT — Isolated Kitchen Hood Exhaust & Flat-Roof Penetration Plans (`plans/kitchen-hood-exhaust/`, Rev R8)

- **Watermark (`date -u`):** `2026-12-10T06:10:19Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R8` 3-tier suite with clear role separation across all 3 products:
  1. **Builder Plan (`builder-en.html/pdf`, 5 pp `HE-01..HE-05`):** Full technical drafting reference (`1:48` section, Vertical Dimension Chain, `1:6` details, 4-column Net-vs-Buy Schedule, CMC/SFMC/NRCA code limits, 8-step reference sequence, all 3 pipe sticks oriented crimped end down).
  2. **Dedicated Guided Plan (`guided-en.html/pdf`, 9 pp `Part 0..Part 8`):** Warm `#fffefa` field Crew-Guide (`src/guided_crew_edition.py`) with 16 focused diagrams (Part 0 overview & parts key + 15 dedicated `360`-unit action drawings across `Parts 1..5`), rule-12 `Field decision` cards (`Who decides`, `Limits & why`, `How to decide & what changes`), plain-English `makeup-air check` explanation, `Ask the owner` callouts, zero code section numbers on step/end pages, non-breaking compound fractions (`span.nb`), and printable checkbox cards for Supplies (`Part 6`) and Tools (`Part 7`).
  3. **Dedicated Mobile-First Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json` + `plans/vendor/u4-plan-nav.js`, 5 steps, one step on screen at a time):** Phone-native `360`-unit SVGs above the fold (`firstSvgTop <= 300 px`), segmented field-decision controls with live pass/stop response tips, full-card `>= 48px` touch checkboxes with live completion badges, 1-tap collapsible per-step `Equipment & Supplies (Step N)`, stacked mobile shopping cards with hardware-store checkboxes, thumb-zone pager, and horizontal touch swipe.
  Iterating printed sheets in English first per `[RUL-20261208-12]`; verified `origin/main` has zero `plans/kitchen-hood-exhaust/`; awaiting Tisa's pre-publish review & publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Locked Owner Rulings vs. Recommended Design Choices Awaiting Owner Confirmation
- **Locked Owner Rulings:**
  - **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` smooth rigid metal hood exhaust through `121-1/2"` ceiling, `66"` attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
  - **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Confirmed **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) is roughed in on site, and asked whether the `R1` flat-roof cap height was too low above the roof penetration.
  - **`[RUL-20261209-06]` (Tisa, `2026-12-09 17:28 PT`):** *"I want a dedicated guided plan and interactive plan just for the vent installation since roof penetration and all that is very complicated. it should be complete with equipment and supplies needed"*
  - **`[RUL-20261209-07]` (Tisa, `2026-12-09 20:54:59 PT`):** *"Also ensure it actually usable for a mobile first experience and is intuitive for a user"*
  - **`[RUL-20261209-08]` (Tisa, `2026-12-09 20:59:06 PT`):** *"Also are the builder plans actually different from the guided plans? Remember the guidelines for what each is supposed to be for. Guided plans are used in the field and shouldn't be overloaded with information, but also account for open decisions to make and how to make them, and the interactive plan needs to be bite size and intuitive for mobile first"*
  - **`[RUL-20261208-07]` (applied circuit reading in `kitchen/SPEC.md`):** Tisa ruled to consolidate the breakers; `kitchen/SPEC.md` applies that ruling by landing the hood hardwire (`HD-1`) on Dining Subpanel Circuit `#7` (`15 A` AFCI + breaker handle lock, white `14/2`).
  - **`[RUL-20261209-01, -02, -03]`:** Zero top hold/update/measurement blocks above active step on mobile (`firstSvgTop <= 300 px` target) + horizontal touch swipe step navigation.
- **RECOMMENDED (Drawn in `R8` Awaiting Tisa's Confirmation):**
  1. **Flat-Roof Penetration Assembly:** **`8"–12"` tall-cone flat-roof pipe flashing jack (`>= 8"` NRCA vertical base flashing, matched and bonded by a licensed roofer)** + **pipe trimmed to `installed cone height + 4"` (`12"–16"` above roof deck; `14"` nominal for a `10"` cone)** + **`6"` storm collar** + **raised `6"` metal gooseneck exhaust cap with backdraft damper & `1/4"`–`1/2"` pest mesh (`12"–18"` clear discharge opening above flat roof, `18"–24"` overall cap height)**.
  2. **3-Sided Painted Ceiling Box Construction:** Governing `kitchen/SPEC.md` decides a painted rectangular ceiling box; `R8` recommends and draws at **true `1:6` equal scale** a **3-sided box cut from `1×14` primed solid pine (`10-3/8"` front overlapping two `7-5/8"` side returns × `[measured ceiling gap + 1" overlap]` tall, coated on all 6 faces with stain-blocking shellac/alkyd primer)** fastened to **four `2×2` corner cleat blocks (`1-1/2"` tall vertically × `1-1/2"` wide × `1-3/4"` running east out from wall tile so each stays `9/16"` clear of the `6"` pipe)** screwed **up from below** (`#10 × 3-1/2"` screws when plaster + lath is `1"` or less, or `#10 × 4"` screws when plaster + lath is `1"` to `1-1/2"`) into **two `12"`-long flat `2×4` attic blocks (`0"` to `12"` east off the west-wall framing top plate, `~1/4"` clear south and north of the `6-1/2"` hole, toe-screwed sideways into joists or `2×4` cross-headers with zero downward screws into lath)**, with red ASTM E814 fireblock caulk gunned flush at the `121-1/2"` ceiling.

## 2A. Verified vs. Planned Dimensions & Straight-Up Vertical Takeoff (`0` Elbows, All 3 Sticks Crimped End Down)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South = `0"` left, North = `66-1/4"` right: `18"` south base + `30"` range bay + `18"` north base + `1/4"` north wall filler scribe — verify on site); planned hood & `6"` pipe centerline = **`33"`** (`3-3/4"` collar center off finished wall tile -> `3/4"` behind pipe at `33"` center, `7/8"` to `1-3/4"` along curved pipe wall opposite the offset `35-1/4"` planned `1-gang` box with `2-3/4"` cover plate); Magicplan ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"` — verify floor buildup on site).
- **Appliances (`documents/manuals/`):** `Zephyr Savona ZSA-E30AS` (`29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D telescoping stainless chimney covers `111"–117"` AFF; `685 CFM`; `6"` vertical round outlet; `100` eq. ft max) over `Viking VGCC5304BSS` (`30"` gas range, `36"` target cooktop, `1"` island trim -> `30"–36"` clearance = `66"` min AFF up to `measured HD-1 cover-plate bottom − 12"`, **`70-1/4"` upper stop if plate bottom is `82-1/4"` AFF; `67"` AFF planned** -> `77-3/4"` collar).
- **Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)** recorded near hallway hatch (verify at `33"` plumb line).
- **Net Straight `6"` Pipe & Pre-Cut Top Stick (`142-3/4"` / `11 ft 10-3/4 in` Nominal; All 3 Sticks Crimped End Down):** `43-3/4"` kitchen rise + `~9"` ceiling joists + `66"` attic + `~10"` roof rafters + `14"` nominal above-roof riser (`installed cone height + 4"`, `12"–16"`) = **`142-3/4"` (`11 ft 10-3/4 in` nominal; `11 ft 3 in to 12 ft 7 in` full rounded range across `67"–72"` hood height, `8"–12"` cone, and `3"` attic/framing variation)** -> **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe (`15 ft`; all 3 sticks oriented crimped end pointing DOWN; cut plain upper end of third stick to `[top end of middle pipe section up to top of roof deck (~10-1/4") + 1-1/2" lap + cone height (8"–12") + 4"]` = `23-3/4"` to `27-3/4"`, `25-3/4"` at `10"` cone, before lowering) + `2` backup connector sleeves (couplings) + `0` elbows** (`42` of `100` eq. ft).

## 2B. Measured `390×844` Mobile Crew-Screen Counts (`plan-producer` `2026-12-09-r26` §0A)
Measured via headless Chrome Playwright at `390×844` CSS px (`standalone=1&lang=en`, per-step and full-list drawers in default collapsed state):

| Crew Screen | First SVG Top (`target <= 310 px`) | Scroll Height (`target <= 2.95 screens`) | Tappable Controls (`target <= 18 task / <= 25 total`) | Visible Words (`target <= 255 stage / <= 345 incl. SVG`) | Result |
|---|---:|---:|---:|---:|---|
| Step 1 (`#step-1`) | `250 px` (`<= 310 px`) | `2.66 screens` (`<= 2.95`) | `17` task / `23` total (`<= 18` / `<= 25`) | `237` stage / `311` incl. SVG (`<= 255` / `<= 345`) | PASS |
| Step 2 (`#step-2`) | `250 px` (`<= 310 px`) | `2.66 screens` (`<= 2.95`) | `14` task / `20` total (`<= 18` / `<= 25`) | `237` stage / `311` incl. SVG (`<= 255` / `<= 345`) | PASS |
| Step 3 (`#step-3`) | `250 px` (`<= 310 px`) | `2.49 screens` (`<= 2.95`) | `12` task / `18` total (`<= 18` / `<= 25`) | `249` stage / `336` incl. SVG (`<= 255` / `<= 345`) | PASS |
| Step 4 (`#step-4`) | `250 px` (`<= 310 px`) | `2.45 screens` (`<= 2.95`) | `12` task / `18` total (`<= 18` / `<= 25`) | `225` stage / `305` incl. SVG (`<= 255` / `<= 345`) | PASS |
| Step 5 (`#step-5`) | `231 px` (`<= 310 px`) | `2.55 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `237` stage / `330` incl. SVG (`<= 255` / `<= 345`) | PASS |

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical single-source dimensions, supplies, tools & 5 rule-12 field decisions | `22,906` | `76371058620f05526e6438620ccf43b52893d354c2e3c976ba8ea64be2f70e45` |
| `src/build_hood_exhaust.py` | Deterministic R8 Technical Builder Plan (5pp) HTML & SVG generator + nowrap fractions | `94,880` | `5de62b4012ebf82fa9bd7d8aa5232127f9b9b76221be70c36a8a8a6848a52534` |
| `src/guided_crew_edition.py` | Deterministic R8 Crew-Guide Edition Guided Plan (9pp, 16 diagrams, rule-12 decision cards) | `66,274` | `1dc50973b83133cef0c1255b8ff6e74689dbe1e38fa3f0096d68d362453f4b67` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt / nowrap-fraction gate | `6,281` | `f1c8b6e9d2b3a3d17291da4a25424dc71eccff43b2f2875a786828a4a5a856f6` |
| `builder-en.html` | Technical Builder Plan HTML source (HE-01..HE-05) | `56,472` | `752a3c2cc60b85fd8ec092177a632925c6c00a7dea2ecaec41b609b5e1cb5914` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (5 pages: HE-01..HE-05) | `855,274` | `0eafbb449829e13088ef8ad8aa39096a1f83ae63a82ce422276b333c32d976be` |
| `guided-en.html` | Crew-Guide Edition Guided Plan HTML source (Part 0..Part 8) | `88,492` | `308a204ea1eb598d8a550b72c9d9eebc50cbb4d42cc46ae6a7e2d39faa50165f` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (9 pages: Part 0..Part 8) | `1,721,047` | `462d6919c5a5942e8f1d6cbfdbd59069fc14995a841eafac6a4a9d6df489c88d` |
| `index.html` | Mobile-first one-step-at-a-time Interactive Plan shell & responsive mobile card CSS | `10,340` | `0aae7d9e9efbe92e10c435bd4c826992690e49ec3ec3fb95dad2a25b113e1e1b` |
| `hood-exhaust-app.js` | Mobile-first Interactive Plan renderer, 360-unit phone SVGs, segmented live controls & checklists | `107,508` | `3717e35964bf969f897d301546f92f4413a93731c516be11a379a721428261bc` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (byte-identical to SMB kitchen/) | `27,225` | `0008e9122ff89392a9bb098720461128c05d140fa20b3e3d7c58af7e9a3f9aa8` |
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
3. Rebuild `builder-en.pdf` (5 pages) and `guided-en.pdf` (9 pages) with plain Google Chrome and isolated `--user-data-dir`:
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

## 5. Open Field & Owner Items (Printed Explicitly as Open)
1. **OPEN (Recommended, drawn here, waiting for owner's OK) — Flat-roof tall flashing (`8"–12"` cone + `cone + 4"` pipe trim + storm collar + `6"` gooseneck damper cap) & 3-sided `1×14` pine ceiling-box on four `2×2` corner cleats:** Awaiting owner confirmation.
2. **OPEN — Makeup-air check (pre-cut hold):** Heating contractor confirms enough fresh air enters the flat so the `685 CFM` hood cannot pull attic gas-furnace exhaust backward before cutting the flat roof (recommended: confirm natural-infiltration draft check path before roof cut, verified at heating start-up; crew waits for owner's go).
3. **OPEN — Ceiling-box paint color & sheen:** Recommended match to kitchen ceiling white in wipeable satin/semi-gloss; final cut height waits for post-raise cover-to-ceiling tape check (`4-1/2"`–`10-1/2"` gap + `1"` overlap).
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
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-materials-and-orders/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-08-r11`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-08-r13`)
- `/Users/tisavo/Agent-Skills/skills/preserve-drive-file-id/SKILL.md` (`2026-12-03-r1`)
