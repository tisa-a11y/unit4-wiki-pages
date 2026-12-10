# SAVE-POINT — Isolated Kitchen Hood Exhaust & Flat-Roof Penetration Plans (`plans/kitchen-hood-exhaust/`, Rev R2)

- **Watermark (`date -u`):** `2026-12-10T02:12:47Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R2` 3-tier suite — Builder Plan (`builder-en.html/pdf`, 5 pp), Dedicated Guided Plan (`guided-en.html/pdf`, 8 pp), and Dedicated Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json`, 5 interactive steps in `EN | ES | RU` + `EN+ES` huddle). Iterating printed sheets in English first per `[RUL-20261208-12]`; awaiting Tisa's pre-publish review & publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Objective & Locked Owner Rulings (`[RUL-20261209-04, -05, -06]`)
- **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` rigid metal hood exhaust through `121-1/2"` ceiling, `66"` clear attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
- **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Upgraded low roof cap to NRCA/code-compliant **flat-roof penetration assembly**: **`8"–12"` tall-cone flat-roof pipe flashing jack (`>= 8"` vertical base flashing)** + **`6"` storm collar** + **raised `6"` metal gooseneck / high-throat damper cap (`12"–18"` clear discharge opening above flat roof, `18"–24"` overall cap height)**. Recorded **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) as confirmed roughed-in on site (requiring the `90°` flex whip to land in the hood *before* setting the `6"` pipe, and keeping hood bottom `>= 12"` below the measured `HD-1` cover plate bottom).
- **`[RUL-20261209-06]` (Tisa, `2026-12-09 17:28 PT`):** *"I want a dedicated guided plan and interactive plan just for the vent installation since roof penetration and all that is very complicated. it should be complete with equipment and supplies needed"*
- **`[RUL-20261209-01, -02, -03]`:** Zero top hold/update/measurement blocks above active step on mobile (`firstSvgTop <= 310px`) + horizontal touch swipe step navigation.

## 2. Verified Dimensions & Straight-Up Vertical Takeoff (`0` Elbows)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South step corner = `0"` left, North corner = `66-1/4"` right); hood & `6"` pipe centerline = **`33"`**; ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"`).
- **Appliance Manuals (`documents/manuals/`):**
  - **Range Hood (`Zephyr Savona ZSA-E30AS`, `AUG06.0301` & `may08.0101`):** `29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D chimney cover (`110"–117"` reach); `685 CFM`; `6"` vertical round outlet (`100` eq. ft max).
  - **Gas Range (`Viking VGCC5304BSS`, Manual p. 11):** `30"` gas range, `36"` cooktop, `1"` island trim; sets `30"–36"` hood clearance (`66"–72"` AFF; **`67"` AFF planned** -> `77-3/4"` collar; upper height also capped at `measured HD-1 plate bottom − 12"`).
- **Recorded Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)**.
- **Net Straight `6"` Pipe & Buy Quantity:**
  - `43-3/4"` kitchen rise (at `67"` hood) + `~9"` ceiling joists + **`66"`** attic + `~10"` roof rafters/deck + `~15"` above-roof riser through `8"–12"` tall cone into gooseneck throat = **`143-3/4"` nominal (`136"`–`148"` = `11-1/3` to `12-1/3 ft`)**.
  - **Buy:** **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe** (`15 ft`, `14 ft 9 in.` usable; crimped male ends point **down** toward hood) + **`2` `6"` couplings** + **`0` elbows** (`42` of `100` equivalent ft).

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical single-source dimensions, supplies, tools & field decisions | `16,287` | `9a3688251a03eabd7df061d7e6c086afb7a5e131785fb4511984e616b9091b39` |
| `src/build_hood_exhaust.py` | Deterministic R2 Builder + Guided HTML & equal-scale SVG generator | `80,007` | `a2c3ed6e340130895710b196fe39bb2e0f140fea9d5f3c1c941f6ec53712e946` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt font gate | `5,897` | `3e378da8a7252779d5bec61bc203c75e0b6526856e1092816019aa1c8bd24686` |
| `builder-en.html` | Builder Plan HTML source (HE-01..HE-05) | `48,388` | `04f0f124f5e4bc6180a1e8041c6cd1eb5f3e149ce146fcd7c4fe8001fb10968b` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (5 pages: HE-01..HE-05) | `859,964` | `531b223f8d8eebd69d9a601e814e427dc53273653f5507ca0dc22c7467e526f0` |
| `guided-en.html` | Dedicated Guided Plan HTML source (Part 0..Part 7) | `62,311` | `9a7aae9251c08fc0464a8caec85e6543a6edfc0cfd12be4e553241bd76357401` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (8 pages: Part 0..Part 7) | `1,113,018` | `ee6baeb7fc86d98c040227d0a56bb0ac1f9ece1bb5f01859a04d7bd13054a02a` |
| `index.html` | Dedicated Interactive Plan shell (Steps 1–5, u4-mode-human) | `1,302` | `bff399bd6f921bcbdfd2768d55c7a33d1eb152861b14344a5ec0db5e2d1f7840` |
| `hood-exhaust-app.js` | Dedicated Interactive Plan renderer, 1:1 SVGs, live controls & Equipment/Supplies | `78,506` | `9937e1fdf3110d8f9bdb3259d52c87011d953c2307d6274a4308ffe0153b36da` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (also synced to SMB kitchen/) | `34,434` | `53a51ea61178fb83ddd0e594e827c09cfdd35d40a26f7b380138a5062f653a48` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py`) and regenerate Builder & Guided HTML:
   ```bash
   python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run print-sheet hygiene, overflow, SVG collision, and `>= 8.0 pt` effective font-size gate:
   ```bash
   python3 tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   .venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
   ```
3. Rebuild `builder-en.pdf` (5 pages) and `guided-en.pdf` (8 pages) with plain Google Chrome:
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=plans/kitchen-hood-exhaust/builder-en.pdf "file://$(pwd)/plans/kitchen-hood-exhaust/builder-en.html"
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=plans/kitchen-hood-exhaust/guided-en.pdf "file://$(pwd)/plans/kitchen-hood-exhaust/guided-en.html"
   ```
4. For the Dedicated Interactive Plan, edit `plans/kitchen-hood-exhaust/hood-exhaust-app.js` and `content/data/kitchen-hood-exhaust-plan-data.json` (keep synced with SMB `kitchen/kitchen-hood-exhaust-plan-data.json`) and run `python3 tools/fast_preflight.py`.

## 5. Open Field & Owner Items (Printed Explicitly as Open)
1. **Pre-cut field checks:** Confirm owner release, dry weather, active roof/attic leak dry-check, plumb alignment from existing `6"` ceiling hole across `66"` attic, `>= 3 ft` lot/window & `>= 10 ft` intake setbacks, and existing flat-roof membrane type (`SBS` / `Built-Up` / `TPO-PVC-EPDM`).
2. **OPEN — Makeup-air check (`685 CFM` hood + `80% AFUE` Category I attic gas furnace & gas range, `CMC` Ch. 7):** Run worst-case furnace draft/spillage test at HVAC commissioning with hood on High (`685 CFM`) and doors/windows closed (recommended first step), or add dedicated makeup air if needed.
3. **OPEN — Painted rectangular ceiling box (shape decided in `kitchen/SPEC.md`; recommended 3-sided `1×12` primed pine over `2×2` cleats) — paint color & final taped cut height (`4-1/2"`–`11-1/2"`).**
4. **OPEN — Old left-chase duct cap:** Keep disconnected; trace endpoints and measure old duct diameter before buying cap.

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
- `/Users/tisavo/Agent-Skills/skills/preserve-drive-file-id/SKILL.md` (`2026-12-03-r1`)
