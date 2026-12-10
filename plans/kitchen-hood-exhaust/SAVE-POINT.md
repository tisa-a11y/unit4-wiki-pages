# SAVE-POINT — Isolated Kitchen Hood Exhaust & Flat-Roof Penetration Plans (`plans/kitchen-hood-exhaust/`, Rev R4)

- **Watermark (`date -u`):** `2026-12-10T03:32:55Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R4` 3-tier suite — Builder Plan (`builder-en.html/pdf`, 5 pp), Dedicated Guided Plan (`guided-en.html/pdf`, 9 pp), and Dedicated Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json`, 5 interactive steps). Iterating printed sheets in English first per `[RUL-20261208-12]`; awaiting Tisa's pre-publish review & publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Locked Owner Rulings vs. Recommended Design Choices Awaiting Owner Confirmation
- **Locked Owner Rulings:**
  - **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` smooth rigid metal hood exhaust through `121-1/2"` ceiling, `66"` attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
  - **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Confirmed **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) is roughed in on site, and asked whether the `R1` flat-roof cap height was too low above the roof penetration.
  - **`[RUL-20261209-06]` (Tisa, `2026-12-09 17:28 PT`):** Dedicated Guided Plan and Dedicated Interactive Plan just for the hood vent & roof penetration installation, complete with equipment and supplies needed.
  - **`[RUL-20261208-07]` (applied circuit reading in `kitchen/SPEC.md`):** Tisa ruled to consolidate the breakers; `kitchen/SPEC.md` applies that ruling by landing the hood hardwire (`HD-1`) on Dining Subpanel Circuit `#7` (`15 A` AFCI + breaker handle lock, white `14/2`).
  - **`[RUL-20261209-01, -02, -03]`:** Zero top hold/update/measurement blocks above active step on mobile (`firstSvgTop <= 310px`) + horizontal touch swipe step navigation.
- **RECOMMENDED (Drawn in `R4` Awaiting Tisa's Confirmation):**
  1. **Flat-Roof Penetration Assembly:** **`8"–12"` tall-cone flat-roof pipe flashing jack (`>= 8"` NRCA vertical base flashing)** + **pipe trimmed to `installed cone height + 4"` (`12"–16"` above roof deck; `14"` nominal for a `10"` cone)** + **`6"` storm collar** + **raised `6"` metal gooseneck exhaust cap with backdraft damper & `1/4"`–`1/2"` pest mesh (`12"–18"` clear discharge opening above flat roof, `18"–24"` overall cap height)**.
  2. **3-Sided Painted Ceiling Box Construction:** Governing `kitchen/SPEC.md` decides a painted rectangular ceiling box; `R4` recommends and draws at **true `1:6` equal scale** a **3-sided U-collar cut from `1×14` primed solid pine (`10-3/8"` front overlapping two `7-5/8"` side returns × `[measured ceiling gap + 1" overlap]` tall)** fastened to **four `1-3/4"`-long `2×2` corner cleat blocks** (tucked into the 4 inside corners of the `8-7/8" × 7-5/8"` outline, sitting **`9/16"` to `5/8"` clear of the `6"` pipe**) with **`#10 × 3-1/2"` wood screws** into **two default flat `2×4` attic blocks pressed flush on top of the ceiling lath** (with red ASTM E814 fireblock caulk sealing the `1/4"` ceiling gap and no clashing metal trim ring under the cleats).

## 2. Verified Dimensions & Straight-Up Vertical Takeoff (`0` Elbows, Stick-by-Stick Assembly)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South = `0"` left, North = `66-1/4"` right: `18"` south base + `30"` range bay + `18"` north base + `1/4"` north wall filler scribe); hood & `6"` pipe centerline = **`33"`** (`3-3/4"` collar center off finished wall tile -> `3/4"` behind pipe at `33"` center, `1"` to `1-3/4"` in front of offset `35-1/4"` `1-gang` box); ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"`).
- **Appliances (`documents/manuals/`):** `Zephyr Savona ZSA-E30AS` (`29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D telescoping stainless chimney covers `110"–117"`; `685 CFM`; `6"` vertical round outlet; `100` eq. ft max) over `Viking VGCC5304BSS` (`30"` gas range, `36"` cooktop, `1"` island trim -> `30"–36"` clearance = `66"` min AFF up to `measured HD-1 plate bottom − 12"`, **`67"` AFF planned** -> `77-3/4"` collar).
- **Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)** recorded near hallway hatch (verify at `33"` plumb line).
- **Net Straight `6"` Pipe & Pre-Cut Top Stick (`142-3/4"` / `11 ft 10-3/4 in` Nominal Unified Across All Records):** `43-3/4"` kitchen rise + `~9"` ceiling joists + `66"` attic + `~10"` roof rafters + `14"` nominal above-roof riser (`installed cone height + 4"`, `12"–16"`) = **`142-3/4"` (`11 ft 10-3/4 in` nominal; `11 ft 3 in to 12 ft 7 in` rounded buying range)** -> **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe (`15 ft`, pre-cut third stick to `[middle attic joint to roof deck + 1-1/2" lap + cone height + 4"]` before lowering) + `2` connector sleeves (couplings) + `0` elbows** (`42` of `100` eq. ft).

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical single-source dimensions, supplies, tools & plain-English field decisions | `19,227` | `e6a0f54da67170258b99739563f8e2b87c4c592d171cf2ee66cf9e1eb7f98af8` |
| `src/build_hood_exhaust.py` | Deterministic R4 Builder (5pp) + Guided (9pp) HTML & true-scale SVG generator | `93,408` | `ed93ed91c6f985c3af10e71096895fff4da22ab7a7226b9d9c9c0d8aecf8a15f` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt font gate | `5,897` | `3e378da8a7252779d5bec61bc203c75e0b6526856e1092816019aa1c8bd24686` |
| `builder-en.html` | Builder Plan HTML source (HE-01..HE-05) | `49,464` | `079475db51565572a027ba9128d9aed84df71fa9306b9f63726726abdc14f2a3` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (5 pages: HE-01..HE-05) | `737,040` | `c99c64687bb1b1fa47f05d9ab2c123b6a3074402821c8de46dafac9ecc55ce4a` |
| `guided-en.html` | Dedicated Guided Plan HTML source (Part 0..Part 8) | `80,551` | `b02b90a41c133fe217aceac820d0c77d6469a992c7bc8b7b66d4fd55ecdbd684` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (9 pages: Part 0..Part 8) | `1,141,037` | `39cfa12554a5fb00a4630b17c70c93a4ea5c4c16a2e91c840fb8877c7fb89dc4` |
| `index.html` | Dedicated Interactive Plan shell (Steps 1–5, u4-mode-human) | `1,302` | `bff399bd6f921bcbdfd2768d55c7a33d1eb152861b14344a5ec0db5e2d1f7840` |
| `hood-exhaust-app.js` | Dedicated Interactive Plan renderer, 1:1/1:6 SVGs, live controls & Equipment/Supplies | `84,192` | `0d1448f203303fe4d4bed77627cf4e19ec69f8204680c990d4288011430dd9e7` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (byte-identical to SMB kitchen/) | `23,728` | `50633a7d557605ea022a02239ee4ef5a754482c1ff13854a57f6ae1dafcf337e` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py`) and regenerate HTML:
   ```bash
   python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run print-sheet hygiene, overflow, SVG collision, and `>= 8.0 pt` effective font-size gate:
   ```bash
   python3 tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   .venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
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
2. **OPEN — Ceiling-box paint color & sheen:** Recommended match to kitchen ceiling white in wipeable satin/semi-gloss; final cut height waits for post-raise cover-to-ceiling tape check (`4-1/2"`–`11-1/2"` gap + `1"` overlap).
3. **OPEN — Makeup-air commissioning check:** Verified at heating-system commissioning; see Heating / HVAC Plan.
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
