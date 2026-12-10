# SAVE-POINT — Isolated Kitchen Hood Exhaust & Flat-Roof Penetration Plans (`plans/kitchen-hood-exhaust/`, Rev R7)

- **Watermark (`date -u`):** `2026-12-10T05:17:21Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R7` 3-tier suite with unmistakable differentiation across all 3 products:
  1. **Builder Plan (`builder-en.html/pdf`, 5 pp `HE-01..HE-05`):** Full technical drafting reference (1:48 section, Vertical Dimension Chain, 1:6 details, 4-column Net-vs-Buy Schedule, CMC/SFMC/NRCA code limits, 8-step reference sequence).
  2. **Dedicated Guided Plan (`guided-en.html/pdf`, 9 pp `Part 0..Part 8`):** Warm `#fffefa` Crew-Guide Edition (`src/guided_crew_edition.py`) with 16 focused diagrams (one dedicated `360`-unit drawing beside every single numbered action `1`, `2`, `3`), short 2–3 sentence blocks, explicit `Field decision` and `Ask the owner` callouts right where choices happen, and printable checkbox cards for Supplies (`Part 6`) and Tools (`Part 7`).
  3. **Dedicated Mobile-First Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json` + `plans/vendor/u4-plan-nav.js`, 5 bite-size steps):** Phone-native `360`-unit SVGs above the fold, segmented field-decision controls with live pass/stop response tips, full-card `>= 48px` touch checkboxes with live completion badges, 1-tap collapsible per-step `Equipment & Supplies`, stacked mobile shopping cards with hardware-store checkboxes, thumb-zone pager, and horizontal touch swipe.
  Iterating printed sheets in English first per `[RUL-20261208-12]`; awaiting Tisa's pre-publish review & publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Locked Owner Rulings vs. Recommended Design Choices Awaiting Owner Confirmation
- **Locked Owner Rulings:**
  - **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` smooth rigid metal hood exhaust through `121-1/2"` ceiling, `66"` attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
  - **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Confirmed **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) is roughed in on site, and asked whether the `R1` flat-roof cap height was too low above the roof penetration.
  - **`[RUL-20261209-06]` (Tisa, `2026-12-09 17:28 PT` & `20:54–20:59 PT`):** Dedicated Guided Plan (field crew-guide form, not overloaded, accounting for open/field decisions and how to make them, visually distinct from Builder Plan) and Dedicated Mobile-First Bite-Size Interactive Plan just for the hood vent & roof penetration installation, complete with equipment and supplies needed.
  - **`[RUL-20261208-07]` (applied circuit reading in `kitchen/SPEC.md`):** Tisa ruled to consolidate the breakers; `kitchen/SPEC.md` applies that ruling by landing the hood hardwire (`HD-1`) on Dining Subpanel Circuit `#7` (`15 A` AFCI + breaker handle lock, white `14/2`).
  - **`[RUL-20261209-01, -02, -03]`:** Zero top hold/update/measurement blocks above active step on mobile (`firstSvgTop <= 310px`) + horizontal touch swipe step navigation.
- **RECOMMENDED (Drawn in `R7` Awaiting Tisa's Confirmation):**
  1. **Flat-Roof Penetration Assembly:** **`8"–12"` tall-cone flat-roof pipe flashing jack (`>= 8"` NRCA vertical base flashing)** + **pipe trimmed to `installed cone height + 4"` (`12"–16"` above roof deck; `14"` nominal for a `10"` cone)** + **`6"` storm collar** + **raised `6"` metal gooseneck exhaust cap with backdraft damper & `1/4"`–`1/2"` pest mesh (`12"–18"` clear discharge opening above flat roof, `18"–24"` overall cap height)**.
  2. **3-Sided Painted Ceiling Box Construction:** Governing `kitchen/SPEC.md` decides a painted rectangular ceiling box; `R7` recommends and draws at **true `1:6` equal scale** a **3-sided U-collar cut from `1×14` primed solid pine (`10-3/8"` front overlapping two `7-5/8"` side returns × `[measured ceiling gap + 1" overlap]` tall)** fastened to **four `2×2` corner cleat blocks (`1-1/2"` tall vertically × `1-1/2"` wide × `1-3/4"` long, sitting at least `9/16"` clear of the `6"` pipe)** screwed **up from below** (`#10 × 3-1/2"` screws when plaster + lath is `1"` or less, or `#10 × 4"` screws when plaster + lath is `1"` to `1-1/2"`) into **two `12"`-long flat `2×4` attic blocks (`0"` to `12"` east off the west-wall framing top plate alongside the south `26-1/4"–29-3/4"` and north `36-1/4"–39-3/4"` sides of the `6-1/2"` hole, toe-screwed sideways into joists or cross-headers with zero downward screws into lath)**, with red ASTM E814 fireblock caulk gunned flush at the `121-1/2"` ceiling.

## 2. Verified vs. Planned Dimensions & Straight-Up Vertical Takeoff (`0` Elbows, Stick-by-Stick Assembly)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South = `0"` left, North = `66-1/4"` right: `18"` south base + `30"` range bay + `18"` north base + `1/4"` north wall filler scribe — verify on site); planned hood & `6"` pipe centerline = **`33"`** (`3-3/4"` collar center off finished wall tile -> `3/4"` behind pipe at `33"` center, `7/8"` to `1-3/4"` along curved pipe wall opposite the offset `35-1/4"` planned `1-gang` box with `2-3/4"` cover plate); Magicplan ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"` — verify on site).
- **Appliances (`documents/manuals/`):** `Zephyr Savona ZSA-E30AS` (`29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D telescoping stainless chimney covers `111"–117"` AFF; `685 CFM`; `6"` vertical round outlet; `100` eq. ft max) over `Viking VGCC5304BSS` (`30"` gas range, `36"` target cooktop, `1"` island trim -> `30"–36"` clearance = `66"` min AFF up to `measured HD-1 cover-plate bottom − 12"`, **`70-1/4"` upper stop if plate bottom is `82-1/4"` AFF; `67"` AFF planned** -> `77-3/4"` collar).
- **Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)** recorded near hallway hatch (verify at `33"` plumb line).
- **Net Straight `6"` Pipe & Pre-Cut Top Stick (`142-3/4"` / `11 ft 10-3/4 in` Nominal Unified Across All Records):** `43-3/4"` kitchen rise + `~9"` ceiling joists + `66"` attic + `~10"` roof rafters + `14"` nominal above-roof riser (`installed cone height + 4"`, `12"–16"`) = **`142-3/4"` (`11 ft 10-3/4 in` nominal; `11 ft 3 in to 12 ft 7 in` rounded buying range including `3"` up-or-down field attic/framing allowance)** -> **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe (`15 ft`; pre-cut third stick to `[middle attic joint to roof deck (~10-1/4") + 1-1/2" lap + cone height (8"–12") + 4"]` = `23-3/4"` to `27-3/4"`, `25-3/4"` at `10"` cone, before lowering) + `2` connector sleeves (couplings) + `0` elbows** (`42` of `100` eq. ft).

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical single-source dimensions, supplies, tools & 5 plain-English field decisions | `21,009` | `6428ee0ce6f9d320ec008e9fb0cb2b8b804d69be870be022ae48629b8dee4c27` |
| `src/build_hood_exhaust.py` | Deterministic R7 Technical Builder Plan (5pp) HTML & SVG generator | `93,749` | `37b6357dd4431b678ff33e7fee9a5dfae6dbb9d8dca0769724d39c1a4d7090bb` |
| `src/guided_crew_edition.py` | Deterministic R7 Crew-Guide Edition Guided Plan (9pp, 16 diagrams, decision cards) | `64,866` | `9d61ce5d304c76ae43d3527c44a0e91c5a4144d11320d3c214c8df5a11b8ecd2` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt font gate | `5,897` | `3e378da8a7252779d5bec61bc203c75e0b6526856e1092816019aa1c8bd24686` |
| `builder-en.html` | Technical Builder Plan HTML source (HE-01..HE-05) | `50,750` | `f29d4bb5208ebdd30289d42acb38cdc00c2b22337db057dd5abfe2ac1fdc8e35` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (5 pages: HE-01..HE-05) | `804,892` | `dc051f92447dd2512e4849337d42b3055a374e858d8916856117831081237724` |
| `guided-en.html` | Crew-Guide Edition Guided Plan HTML source (Part 0..Part 8) | `79,812` | `0bd24c9a8f9149040c6daae511e95e16f2c8d02cafa35bcc47a6a545150f471d` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (9 pages: Part 0..Part 8) | `1,700,188` | `331d4626780213a693f6bfcb9d014dac53503c213ff36edaa888e19f4b0279ff` |
| `index.html` | Mobile-first Bite-Size Interactive Plan shell & responsive mobile card CSS | `8,121` | `184cfadd42854b1643c4e0d2a0a9475869a3dc70d2c8e39d1673a35294849b72` |
| `hood-exhaust-app.js` | Mobile-first Interactive Plan renderer, 360-unit phone SVGs, segmented live controls & checklists | `103,086` | `70ad2e60fa4984930d6db24ebe468f08fe96b07235a17638845b26406c42c081` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (byte-identical to SMB kitchen/) | `25,444` | `7630778f9216713706433a5b468b032569ce4c8e1771560340e948a7f752e949` |
| `plans/vendor/u4-plan-nav.js` | Shared interactive nav & STATIC_PDF_MAP entry (EN guided-en.pdf; empty ES hidden) | `83,020` | `904c97936d5b565448717d8f343f1b57abe98893e8e74971c0e4784865b9457a` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py` / `src/guided_crew_edition.py`) and regenerate HTML:
   ```bash
   python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run print-sheet hygiene, overflow, SVG collision, and `>= 8.0 pt` effective font-size gate:
   ```bash
   python3 tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   /Users/tisavo/Code/unit4-pages-fix2-staging/.venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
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
1. **OPEN (Recommended drawn) — Flat-roof tall flashing (`8"–12"` cone + `cone + 4"` pipe trim + storm collar + `6"` gooseneck damper cap) & 3-sided `1×14` pine ceiling-box on four `2×2` corner cleats:** Awaiting owner confirmation.
2. **OPEN — Makeup-air applicability check (pre-cut hold):** Resolve before cutting the flat roof (recommended: heating contractor confirms natural-infiltration / worst-case furnace draft test path before roof cut, verified at heating-system commissioning with hood at `685 CFM`; see Heating / HVAC Plan).
3. **OPEN — Ceiling-box paint color & sheen:** Recommended match to kitchen ceiling white in wipeable satin/semi-gloss; final cut height waits for post-raise cover-to-ceiling tape check (`4-1/2"`–`10-1/2"` gap + `1"` overlap).
4. **OPEN — Old south-chase former kitchen duct cap:** Keep disconnected; trace endpoints and measure diameter before buying cap.

## 6. Skills Loaded (`read_file` Verified)
- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-08-r25`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-08-r7`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-08-r9`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-09-r16`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-08-r6`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/hvac-venting-flue/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-09-r5`)
- `/Users/tisavo/Agent-Skills/skills/trade-roofing-exterior/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-materials-and-orders/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-08-r11`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-08-r13`)
- `/Users/tisavo/Agent-Skills/skills/preserve-drive-file-id/SKILL.md` (`2026-12-03-r1`)
