# Kitchen West Range Wall: 9 in. Stone Ledge and Blocking · Builder Plan R1 (EN) · SAVE POINT

- **Status:** STAGED IN PROGRESS for owner review. English Builder Plan only (`builder-en.html`, `builder-en.pdf`). Not merged, not published to `main`.
- **Task:** `unit4-u7h` (Beads via `~/.local/bin/u4bd`)
- **Branch:** `kitchen-west-range-wall-ledge-and-blocking` (cut from `origin/main` `63a5208`)
- **Watermark (`date -u`):** `2026-12-17T07:57:43Z`
- **Author runtime:** Google, Antigravity desktop app (Unit 4 project, MacBook Pro), model Gemini 4 Carbon (High), conversation `c48a8226-b6e9-4164-91db-c1172cd3bbe6`.
- **Not in this draft (per handoff):** Guided Plan, on-screen interactive guide rewrite (`plans/kitchen-west-ks4/index.html` untouched), Mexican Spanish translation (waits until after English approval at publish), and saving the two inline concept renderings (another seat is saving those into `kitchen/owner-endorsed-concepts/` with a source record; design-intent previews only, never placed on plan sheets).

## 1. Handoff Chain & Governing Sources

1. **Owner record (originating handoff):** `to-triage/2026-12-16_tisa_owner_Kitchen-9in-Stone-Ledge-Lower-Outlets-4in-Ceiling-Crown-and-36in-Shaker-Wainscot-Plan.gdoc` (Google Doc `1F5d_6vbYAoJzeqB_iZqPePkLKg2JkYomBloZs8HgBc4`, owner session 2026-12-16 01:50 to 02:01 PT, drafted with Consumer Gemini).
2. **Concept renderings (design intent only, not shop drawings):** Inline hero views from Google Doc `1F5d_6vbYAoJzeqB_iZqPePkLKg2JkYomBloZs8HgBc4`, archived in project folder `kitchen/owner-endorsed-concepts/` with a source record.
3. **Governing room & electrical specifications (govern where sources differ):**
   - `kitchen/SPEC.md` (§3 base run, §4 9 in. stone ledge & Cloé tile, §5 counter outlets & future-range raceway, §6 hood & crown, §7.2 substrate, §7.3 framing & cleats, §8.5 material takeoff).
   - `electrical/SPEC.md` (Rev R15 single-pass: Circuit 2 Cable B left range-wall outlet & relocated North-wall outlet, Circuit 6 right-cabinet range outlet + empty 1 in. EMT future-range raceway, Circuit 7 hood hardwire box).
   - `continuity/CURRENT-DECISIONS.md` (§B Kitchen & §B2 Kitchen Electrical rulings through 2026-12-16).
4. **OEM installation manuals verified on file:**
   - `manuals/Viking-VGCC5304BSS-Installation-Manual.pdf` (`F20543H EN`, 30 in. gas range: 0 in. rear clearance with 1 in. island trim only against non-combustible wall; side trim 3/8 in. above 36 in. countertop; 30 in. to 36 in. hood bottom height above counter; 6 in. side clearance to combustible walls above 36 in.; 120 V / 60 Hz, 0.83 A, dedicated 15 A circuit, cord-and-plug receptacle-type GFCI; anti-tip bracket 22-1/4 in. from right side of range).
   - `manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf` (`AUG06.0301`) & `manuals/Zephyr-ZSA-E30AS-Spec-Sheet.pdf` (`may08.0101`, 30 in. wall hood: 29-7/8 in. net width, 19-7/16 in. depth, 8-5/8 in. wide by 7-1/2 in. deep chimney shroud, mounting bracket line 9-9/16 in. above hood bottom with 9-27/32 in. screw spread, 6 in. rigid metal duct, 120 V, 415 W / 3.4 A dedicated 15 A circuit).
5. **Root handoff brief:** `03 Audits/2026-12-16_Root_Kitchen-West-Range-Wall-Ledge-and-Blocking_Handoff-to-Antigravity.md` (written 2026-12-16 late evening PT by Unit 4 root seat, Anthropic Claude Code desktop, Claude Fable 5.2, session `5e5c842f`).
6. **Starting code & drawing baseline:** `plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py` (`KW-06` West Range Wall sheet) on `origin/feat/kitchen-wainscot-and-crown-20261216` (Draft PR 68), paired with Builder Plan readability rules from `plan-producer` (`2026-12-16-r36`), `unit4-plan-producer` (`2026-12-16-r17`), and `origin/kitchen-walnut-shelf-blocking-plan` (Draft PR 70).

## 2. Files in `plans/kitchen-west-ks4/` (Builder Plan Draft Addition)

| File | Role | SHA-256 |
|---|---|---|
| `SAVE-POINT.md` | Durable handoff & build record (this file) | Updated at final stage commit |
| `src/build_ks4_ledge_builder_plan.py` | Programmatic equal-scale SVG & HTML/PDF sheet generator | Pending sheet build commit |
| `builder-en.html` | Self-contained Letter landscape static HTML Builder Plan (EN) | Pending sheet build commit |
| `builder-en.pdf` | Plain-Chrome multi-page PDF rebuilt from `builder-en.html` | Pending sheet build commit |
| `kitchen-west-ks4-plan-data.proposed.patch` | Unified diff bringing `kitchen/kitchen-west-ks4-plan-data.json` in line with `kitchen/SPEC.md` (for root to apply via `safe_unit4_write.py`) | Pending patch commit |

## 3. Locked vs. Open Summary

### Locked (`kitchen/SPEC.md` & `electrical/SPEC.md`)
- **Wall span & orientation:** `66-1/4 in.` West range chimney-breast wall (`121-1/2 in.` ceiling AFF; verify both in field after new `1/2 in.` ceiling drywall). Facing West: Left is the South outside step corner (`0 in.` tape origin); Right is the North inside corner (`66-1/4 in.`).
- **Base run (`0 in.` to `36 in.` AFF):** `18 in.` left base cabinet (`0 in.` to `18 in.`), `30 in.` Viking `VGCC5304BSS` range opening (`18 in.` to `48 in.`, `1 in.` island trim, range side trim `3/8 in.` above `36 in.` countertop), `18 in.` right base cabinet (`48 in.` to `66 in.`, plus `1/4 in.` scribe to `66-1/4 in.`).
- **9 in. heatproof stone riser + 3-1/2 in. cap ledge (`36 in.` to `45 in.` AFF across full `66-1/4 in.`):**
  - `100%` heatproof natural stone (quartzite, honed marble or limestone, granite, soapstone) or sintered porcelain slab ONLY; resin-bound engineered quartz is prohibited behind the rear oven exhaust.
  - Riser: `36 in.` to `43-3/4 in.` AFF (`7-3/4 in.` net stone height), `2 cm` (`3/4 in.`) thick, with **ONE cutout only** (left counter outlet at `9 in.` from South step, `39-1/2 in.` AFF).
  - Cap ledge: `43-3/4 in.` to `45 in.` AFF, `3 cm` (`1-1/4 in.`) thick, `3-1/2 in.` total projection from backer face, fiberglass- or stainless-rodded underside, `2-3/4 in.` clear usable lip in front of the `3/4 in.` riser, bearing on both the riser top and three concealed `1/4 in.` steel L-cleats with high-temperature `100%` silicone (mechanical fasteners + silicone only; never wood glue).
- **Pre-backer framing, cleats & electrical rough-in:**
  - Wall substrate: `1/2 in.` HardieBacker 500 (`0.42 in.` actual) directly on studs across the West range wall (`0` stud shims; feather `~1/16 in.` transition where meeting `1/2 in.` drywall).
  - Continuous `2x6` horizontal solid-wood blocking between West-wall studs across all `66-1/4 in.`, centered at `43 in.` AFF (`40-1/4 in.` to `45-3/4 in.` AFF; add floor build-up `~3/4 in.` off bare subfloor), **except in the left counter outlet bay where the blocking bottom starts at `41 in.` AFF** so the horizontal outlet box at `39-1/2 in.` AFF clears.
  - Three concealed `1/4 in.` steel L-cleats (`2-1/2 in.` horizontal tongue) anchored into studs / `2x6` blocking at `43-3/4 in.` AFF; backer board notched around vertical legs; screw lengths sized so tips stop inside blocking without piercing rear cables.
  - Cables passing behind blocking (`YELLOW 12/2` Counter Circuit 2 Cable B and `WHITE 14/2` Range Circuit 6) stay at least `1-1/4 in.` back from stud faces (`CEC 300.4(D)`) with `1/16 in.` steel nail plates.
  - Left counter outlet: horizontal 1-gang plastic new-work box at `9 in.` North of South step, centered at `39-1/2 in.` AFF, adjustable/tile depth ring finishing flush with backer + `3/4 in.` stone, Biscuit `20 A` TR GFCI + screwless plate.
  - Right counter outlet relocated off West stone onto North-wall `1/2 in.` drywall: centered `5-3/4 in.` East of **bare West-wall stud face** (allowed window `5-1/2 in.` to `6-1/2 in.` from bare studs; `4-1/8 in.` to `5-1/8 in.` East of finished stone face), `39-1/2 in.` AFF, horizontal on new `2x` horizontal blocking between corner post and next North stud (never mounted on corner post; corner post east face `<= 4-1/2 in.` from bare West studs or stop and ask; counter wall-line reach `<= 23-1/2 in.` for `CEC 210.52(C)(1)`).
  - Gas range `120 V` `15 A` cord-and-plug GFCI outlet (`WHITE 14/2` Circuit 6 on `15 A` standard AFCI breaker) inside right base cabinet (`50 in.` to `64 in.` North of South step, `12 in.` to `20 in.` AFF, accessible through cabinet back cutout), plus one empty `1 in.` EMT future-range conduit down the West wall to a covered metal box behind the range (clear of the left-side gas shutoff, anti-tip bracket, and `2x6` ledge blocking).
  - Upper/lower hood `2x6` blocking (`68 in.` to `86 in.` AFF and `104 in.` to `121-1/2 in.` AFF, leaving `8 in.` to `10 in.` clear center duct bay) and roughed-in 1-gang metal hood hardwire box (`33 in. ± 2-1/4 in.` North, `83 in.` to `86 in.` AFF, `~1 in.` proud for backer + tile, `WHITE 14/2` Circuit 7).
  - Pre-drywall `2x4` flat ceiling crown blocking at both hood-shroud crown return points (`24 in.` to `42 in.` North) before new `1/2 in.` ceiling drywall goes up.
- **Tile field & 4 in. MDF ceiling crown (`45 in.` to `121-1/2 in.` AFF):**
  - `66-1/4 in.` W × `72-1/2 in.` H (`45 in.` to `117-1/2 in.` AFF; runs to `121-1/2 in.` inside the `9-5/8 in.` hood-shroud crown gap) = `33.36 sq ft` gross (`38.36 sq ft` with `15%` waste), tiled continuously behind the removable Zephyr Savona `ZSA-E30AS` canopy and `8-5/8 in.` wide chimney shroud.
  - Bedrosians Cloé Crème `2-1/2 in. × 8 in.` (`2.5 × 8`) glossy ceramic tile (`DECCLOCRE28G`, locked 2026-12-16; check owner leftover cartons first), horizontal centered running bond, `1/16 in.` joints (`2-9/16 in.` course pitch -> `~28.29` courses: `28` full courses + top cut course tucked under crown; verify with 10-tile stack pull).
  - Right inside `90°` corner (`66-1/4 in.` North): `1/8 in.` color-matched `100%` silicone movement joint only (`TCNA EJ171`; zero metal trim, zero cement grout in corner).
  - `4 in.` painted primed MDF ceiling crown (`117-1/2 in.` to `121-1/2 in.` AFF) over new `1/2 in.` ceiling drywall in two symmetric `28-5/16 in.` net runs with `45°` mitered self-returns `1/2 in.` clear each side of the `8-5/8 in.` shroud; seal all cut MDF faces with two coats of shellac primer against cooking steam.

### Open (Printed on Sheets as OPEN, Never Decided Silently)
1. **Exact heatproof natural stone or sintered porcelain slab** for the `3/4 in.` riser and `1-1/4 in.` cap ledge (must be non-combustible natural stone or sintered porcelain; resin-bound engineered quartz ruled out; recommend choosing the same natural quartzite, granite, soapstone, or sintered slab as the main kitchen countertops so counter + riser + ledge template in one fabrication order).
2. **Left outside `90°` South step corner (`0 in.`, `72-1/2 in.` vertical tile edge):** matching Cloé Crème `1/2 in. × 8 in.` (`0.5 × 8`) Gloss Ceramic Jolly miter-edge trim (`DECCLOCREJOLG`, `10` net / `12` ordered pieces) **OR** painted solid-wood Edwardian corner trim (zero metal/Schluter allowed; recommend Cloé Crème Ceramic Jolly `DECCLOCREJOLG` for a heat- and grease-washable glazed ceramic edge adjacent to the range).
3. **Range-wall tile provenance reconciliation in `kitchen/SPEC.md`:** `kitchen/SPEC.md` §4 line 217 locks Cloé (`2026-12-16 18:44 PT`), while line 220 & §8.4 still retain the pre-lock note referencing `2026-12-15` "decide later" (and store sheet `Cloé White` vs. Doc `Cloé Crème DECCLOCRE28G` / `5×5` `DECCLOCRE55G`); recommend root clean up the stale §4/§8.4 TBD sentences and confirm `Cloé Crème 2-1/2 × 8 (DECCLOCRE28G)` after checking leftover cartons.
4. **Zephyr Savona `ZSA-E30AS` upper stainless chimney cover extension (`Z1C-00SA` or custom brake-metal wrap):** `OPEN` / deferred after `6 in.` rigid duct passes rough-in (`0` drywall ceiling box; recommend ordering OEM `Zephyr Z1C-00SA` stainless extension once installed hood bottom height AFF is taped on site).
5. **Dining Subpanel top spare conduits (`1` vs. `2` empty `1 in.` EMT spares):** determines whether the future electric/induction range `1 in.` EMT conduit stubbed into the attic runs continuously into the `Dining Subpanel` now or couples in the accessible attic above the panel (`electrical/SPEC.md` Circuit 6).

## 4A. Name List (Internal Codes -> Plain Builder Plan Names)

Internal record codes (`K-S4`, `W1`, `W2-N`, `HD-1`, `RG-1`, `B18`, `C-6L`, `C-6R`, `DECCLOCRE28G`, `DECCLOCREJOLG`) are translated to plain trade names on the drawings and callouts, with model/item numbers confined to the Materials & Appliance Schedule:

| Internal Record Code | Plain Name Printed on Builder Plan Sheets |
|---|---|
| `K-S4` | West range wall (`66-1/4 in.` chimney breast) |
| `W1` | Left range-wall counter outlet (`9 in.` from South step, `39-1/2 in.` AFF, in stone riser) |
| `W2-N` | Relocated North-wall counter outlet (`5-3/4 in.` East of bare West studs, `39-1/2 in.` AFF, in `1/2 in.` drywall) |
| `RG-1` / `RG` | Range cord outlet inside right base cabinet (`50 in.` to `64 in.` from South step, `12 in.` to `20 in.` AFF) |
| `HD-1` | Hood hardwire box (`33 in. ± 2-1/4 in.` from South step, `83 in.` to `86 in.` AFF, inside chimney shroud) |
| `Left B18` / `Right B18` | Left `18 in.` base cabinet / Right `18 in.` base cabinet (`+ 1/4 in.` scribe) |
| `C-6L` / `C-6R` | Left and right `4 in.` MDF ceiling crown runs (`28-5/16 in.` each, `45°` returns at hood shroud) |
| `t` (`+t`) | Finished floor build-up (`about 3/4 in.`, check on site; subfloor heights shown in their own column) |

## 4B. Carried From Handoff & Governing Spec Supersessions

| Handoff Item (Doc `1F5d_6vbY...`) | Status in Builder Plan | Governing Spec Reconciliation |
|---|---|---|
| `66-1/4 in.` West range wall: `18 in.` base + `30 in.` Viking range + `18 in.` base (`+1/4 in.` scribe) | Carried (Sheets 1, 2, 4) | Matches `kitchen/SPEC.md` §3 & §4 (`VERIFY IN FIELD`). |
| `9 in.` heatproof stone assembly (`36 in.` to `45 in.` AFF): `3/4 in.` (`2 cm`) riser (`36 in.` to `43-3/4 in.`) + `1-1/4 in.` (`3 cm`) rodded cap ledge (`43-3/4 in.` to `45 in.`, `3-1/2 in.` deep, `2-3/4 in.` clear lip); natural/sintered stone only | Carried (Sheets 1, 3, 5) | Matches `kitchen/SPEC.md` §4 & Viking `VGCC5304BSS` manual p. 8; exact slab `OPEN`. |
| Single stone cutout for left counter outlet at `9 in.` North, `39-1/2 in.` AFF, horizontal, adjustable/tile depth ring | Carried (Sheets 1, 2, 3) | Matches `kitchen/SPEC.md` §4/§5 & `electrical/SPEC.md` Cable B. |
| Right counter outlet moved to North wall `1/2 in.` drywall at `39-1/2 in.` AFF | Carried with root's `CEC 210.52(C)(1)` correction (Sheet 2) | **Spec governs over Doc wording:** Doc said `6 in. E of NW corner`; `kitchen/SPEC.md` §5 & `electrical/SPEC.md` fix center at **`5-3/4 in.` East of bare West-wall stud face** (`5-1/2 in.` to `6-1/2 in.` from bare studs; `4-1/8 in.` to `5-1/8 in.` from finished stone face) on new `2x` blocking (never corner post), keeping counter wall-line reach `<= 23-1/2 in.`. |
| Continuous `2x6` blocking across `66-1/4 in.` centered at `43 in.` AFF (`40-1/4 in.` to `45-3/4 in.` AFF) | Carried with electrician clearance rule (Sheets 2, 3) | **Spec governs over Doc wording:** In the **left counter outlet bay only**, `kitchen/SPEC.md` §7.3 & `electrical/SPEC.md` start blocking bottom at **`41 in.` AFF** (not `40-1/4 in.`) so the horizontal box at `39-1/2 in.` AFF clears; cables pass `>= 1-1/4 in.` behind stud faces with nail plates. |
| Three concealed `1/4 in.` steel L-cleats (`2-1/2 in.` horizontal tongue) at `43-3/4 in.` AFF + high-temp `100%` silicone (no wood glue) | Carried (Sheets 2, 3, 5) | Matches `kitchen/SPEC.md` §4/§7.3; backer notched around vertical legs; screw length limited so rear cables are never pierced. |
| Clearances to hood blocking (`68 in.` to `86 in.` and `104 in.` to `121-1/2 in.` AFF) & empty `1 in.` EMT future-range conduit | Carried (Sheet 2) | Matches `kitchen/SPEC.md` §5/§6/§7.3 & `electrical/SPEC.md` Circuits 6 & 7. |
| Tile field `66-1/4 in. × 72-1/2 in.` (`45 in.` to `117-1/2 in.` AFF; continuous behind removable hood & shroud), Cloé Crème `2-1/2 × 8`, `~28-1/4` courses at `2-9/16 in.` pitch (`1/16 in.` joints) | Carried (Sheets 1, 4, 5) | Matches `kitchen/SPEC.md` §4/§8.5; prints Cloé lock alongside spec's Dec 15 vs. Dec 16 provenance note and leftover-carton check. |
| Left outside corner (`0 in.`): Cloé Crème `1/2 × 8` Jolly (`DECCLOCREJOLG`) or painted solid-wood corner trim; Right inside corner: `100%` silicone movement joint | Carried (Sheets 4, 5) | Left outside corner printed as `OPEN` owner choice (both options drawn); right inside corner locked to `1/8 in.` color-matched `100%` silicone. |
| `4 in.` painted primed MDF ceiling crown (`117-1/2 in.` to `121-1/2 in.` AFF) over new `1/2 in.` ceiling drywall, `45°` returns `1/2 in.` off `8-5/8 in.` shroud | Carried (Sheets 1, 2, 4, 5) | Matches `kitchen/SPEC.md` §6/§7.3 (`2 × 28-5/16 in.` runs, shellac-sealed MDF cuts). |

## 5. Checks Run

- Initial `SAVE-POINT.md` preflight & push check in progress; full sheet audit (`tools/check_print_sheets.py`, DOM bounding-box audit, `tools/fast_preflight.py`, `tools/check_interactive_plan_completeness.py`, `tools/usability_gate.py`, `tools/pre_push_gate.py`, unit tests, and page-by-page PDF visual inspection) recorded here as each sheet lands.

## 6. How to Change This Plan

1. Edit `plans/kitchen-west-ks4/src/build_ks4_ledge_builder_plan.py` (all governing dimensions live in the `D` data dictionary at the top of the generator; fractions are formatted automatically with zero decimals).
2. Rebuild `plans/kitchen-west-ks4/builder-en.html`, rebuild `plans/kitchen-west-ks4/builder-en.pdf` via plain headless Chrome, and run the built-in DOM bounding-box & banned-token audit:
   ```bash
   python3 plans/kitchen-west-ks4/src/build_ks4_ledge_builder_plan.py
   python3 tools/check_print_sheets.py plans/kitchen-west-ks4/builder-en.html
   ```
   Or rebuild the PDF directly with plain Chrome (no special build tools required):
   ```bash
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
     --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" \
     --print-to-pdf=plans/kitchen-west-ks4/builder-en.pdf \
     plans/kitchen-west-ks4/builder-en.html
   ```
3. Visually inspect every rendered PDF page before committing, update SHA-256 hashes in `SAVE-POINT.md`, and run `python3 tools/pre_push_gate.py --no-receipt` before pushing to the review branch. Do not merge to `main` without the owner's explicit publish approval.
