# SAVE-POINT — Isolated Kitchen Hood Exhaust Exit Plan (`plans/kitchen-hood-exhaust/`, Rev R1)

- **Watermark (`date -u`):** `2026-12-10T01:02:00Z` (`2026-12-09 17:02 PT`)
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (pushed before first drawing per `[RUL-20261206-33]`)
- **Edition & Publish State:** Staged English edition (`builder-en.html` / `builder-en.pdf` + `guided-en.html` / `guided-en.pdf`), iterating in English only per `[RUL-20261208-12]`. Awaiting Tisa's pre-publish review & publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating the Spanish (`_es`) edition.

## 1. Objective & Locked Owner Rulings
- **`[RUL-20261209-01]` (Tisa, `2026-12-09 16:34–16:37 PT`):**
  1. *"there shouldn't be any elbows, it should go straight up through the roof. i need the full plan, and for the interactive plan to be updated with this route only."*
  2. *"i need to know what materials i need to buy and how much. the attic height should be recorded somewhere"*
  3. *"The priority is to create an isolated plan for the hood exhaust exit first, complete with all the materials that are needed and steps. this is mandatory."*
- **`[RUL-20261208-07]` (Kitchen Electrical R14):** Range hood hardwire (`HD-1`) lands on **Dining Subpanel Circuit `#7`** (`15 A` AFCI + breaker handle lock, white `14/2` NM-B, `120 V`, `415 W` max).
- **`[RUL-20261203-04]` (Kitchen West Range Wall):** Rectangular painted wood ceiling box closes the top gap above the `8-5/8" × 7-1/2"` stainless chimney cover; old left-chase former kitchen duct stays completely disconnected (trace & measure diameter before capping separately).

## 2. Verified Dimensions & Vertical Straight-Up Pipe Takeoff
- **Kitchen West Range Wall (`kitchen/SPEC.md` §1, §3):** `66-1/4"` wide (`Facing West`: South step corner = `0"` left, North wall corner = `66-1/4"` right); hood & `6"` pipe centerline = **`33"`** from South; finished ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"`).
- **Appliance Manuals Cross-Checked (`documents/manuals/`):**
  - **Range Hood (`Zephyr Savona ZSA-E30AS`, Spec `may08.0101` & Install Manual `AUG06.0301` pp. 1–7):** `29-7/8"` W × `19-7/16"` D × `10-3/4"` (`10-25/32"`) canopy height; `8-5/8"` W × `7-1/2"` D telescoping chimney cover (`110"–117"` stock reach); `685 CFM`; **`6"` vertical round outlet only** (`100` equivalent-ft max duct budget; `6"` roof cap = `30` eq. ft).
  - **Gas Range (`Viking VGCC5304BSS`, Install Manual p. 11):** `30"` gas range, `36"` cooktop height, `1"` rear island trim, sets **`30"–36"`** hood bottom clearance above cooktop -> **`66"–72"` AFF** (`67"` AFF planned -> `77-3/4"` AFF hood top collar).
- **Recorded Attic Clear Cavity Height (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53, `attic-hatch-plan-data.json` line 20):** **`66"` (`5 ft 6 in.`)** clear height.
- **Calculated Net Straight Pipe & Buy Quantity (`0` Elbows):**
  - Kitchen rise (`43-3/4"` at `67"` hood, `38-3/4"` at `72"` hood) + ceiling joists/plaster (`~8"–10"`, `9"` nominal) + recorded **`66"`** clear attic cavity + flat-roof rafters/deck/cap collar (`~10"–14"`, `12"` nominal) = **`123"` to `135"` (`10-1/4 ft` to `11-1/4 ft`, `130-3/4"` nominal) straight vertical `6"` pipe**.
  - **Buy quantity:** **`3` sticks of `6" × 5-ft` (`15 ft` total) `26-gauge` smooth galvanized steel round snap-lock duct pipe** (`2` sticks = `10 ft` falls `3"–15"` short) + **`2` `6"` crimped couplings** + **no elbows**.
  - **Zephyr Equivalent Length:** `11 ft` straight + `0 ft` elbows + `30 ft` roof cap = **`41` equivalent ft** (`<= 100` eq. ft limit).

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Pages / Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical single-source dimensions, materials takeoff & exclusions | `7,942` | deterministic JSON input |
| `src/build_hood_exhaust.py` | Deterministic HTML + programmatic equal-scale SVG generator | `51,210` | Python 3 stdlib generator |
| `src/check_hood_exhaust.py` | Print-sheet text hygiene + Playwright overflow / SVG clip / `<text>` overlap gate | `4,291` | automated author gate |
| `builder-en.html` | Builder Plan HTML source (`HE-01..HE-05`) | `45,662` | `b1e1edccf7f3be61f3ee2148d65f3082e34a68816338050f14becd2793ecf29c` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (**5 pages**: `HE-01..HE-05`) | `1,035,725` | `480de34660b335617911df6ff59df6889c7226873e2279908b4da3dc0b8bcb86` |
| `guided-en.html` | Guided Plan HTML source (`Part 0..Part 6`) | `49,308` | `235faefd3201553dec801b349ff964a90fbfc3b91d1bc54368ea9650a90d52d3` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (**7 pages**: `Part 0..Part 6`) | `1,023,881` | `69cd2d3b2a0cf7fcc4b5df1080872c44d380b5fa082e50a7ecc78389e2568a53` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py` / `builder-en.html` / `guided-en.html` directly) and regenerate HTML:
   ```bash
   python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run the print-sheet hygiene & Playwright layout/SVG-collision check:
   ```bash
   python3 tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   # With Playwright venv:
   .venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
   ```
3. Rebuild `builder-en.pdf` and `guided-en.pdf` with plain Google Chrome:
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=plans/kitchen-hood-exhaust/builder-en.pdf \
     "file://$(pwd)/plans/kitchen-hood-exhaust/builder-en.html"

   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --print-to-pdf=plans/kitchen-hood-exhaust/guided-en.pdf \
     "file://$(pwd)/plans/kitchen-hood-exhaust/guided-en.html"
   ```
4. Visually inspect every rendered page PNG before committing.

## 5. Open Field & Owner Items (Printed Explicitly as Open)
1. **Field check before buying flashing / cutting roof:** Confirm plumb alignment from the `33"` hood collar through the existing `6"` ceiling hole to the roof rafters across the `66"` attic, confirm `>= 3 ft` lot-line/window and `>= 10 ft` air-intake clearances, and identify the existing flat-roof membrane type so the flashing base and sealant match watertight.
2. **OPEN — Painted rectangular ceiling box color & final taped height:** Shape/material (`1×12` primed solid pine over `2×2` cleats) is locked; cut height waits for final post-raise cover-to-ceiling tape check (`4-1/2"` to `11-1/2"` range), and paint shade/sheen awaits Tisa's kitchen ceiling/wall paint selection.
3. **OPEN — Old left-chase duct cap:** Keep disconnected; trace endpoints and measure old duct diameter before buying an end cap.

## 6. Skills Loaded (`read_file` Verified)
- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-08-r25`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-08-r7`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-08-r9`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-08-r15`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-08-r6`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/Agent-Skills/skills/hvac-venting-flue/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/trade-roofing-exterior/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-materials-and-orders/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-08-r11`)

## 7. Next Action
- Update `plans/kitchen-west-ks4/` interactive plan + `content/data/kitchen-west-ks4-plan-data.json` to the straight-up no-elbow roof route only, pass pre-push/usability gates, run 3-Role Claude Opus 5.5 pre-publish review, and present staged Draft PR + PDFs + full shopping takeoff to Tisa.
