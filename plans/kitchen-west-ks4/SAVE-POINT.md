ON HOLD by the owner, 2026-12-17 01:21 PT, until she has more information; work stopped at this commit

# Kitchen West Range Wall: Stone Ledge Configuration & Blocking · Builder Plan R1 (EN) · SAVE POINT

- **Status:** STAGED working draft for owner review. Not merged, not published to `main`.
- **Task:** `unit4-u7h` (Beads via `~/.local/bin/u4bd`; continues existing `plans/kitchen-west-ks4` after closed hood-venting task `unit4-d34.4`)
- **Branch / Draft PR:** `kitchen-west-range-wall-ledge-and-blocking` (cut from `origin/main` `63a5208`), Draft PR `#73` (`https://github.com/tisa-a11y/unit4-wiki-pages/pull/73`)
- **Watermark (`date -u`):** `2026-12-17T08:45:30Z`
- **Author runtime:** Google, Antigravity desktop app (Unit 4 project, MacBook Pro), model Gemini 4 Carbon (High), conversation `c48a8226-b6e9-4164-91db-c1172cd3bbe6`.
- **Not in this draft:** Guided Plan and Mexican Spanish translation (excluded per root scope; Spanish waits until after English approval at publish).

## 1. Exact Starting Files & Handoff Chain

### Exact Files Started From (on `origin/main` `63a5208` & `origin/feat/kitchen-wainscot-and-crown-20261216`)
1. `plans/kitchen-west-ks4/index.html` (`origin/main` `63a5208`)
2. `plans/kitchen-west-ks4/ks4-renderer.js` (`origin/main` `63a5208`)
3. `plans/kitchen-west-ks4/ks4-5step-guide.js` (`origin/main` `63a5208`)
4. `plans/kitchen-west-ks4/ks4-styles.css` & `plans/kitchen-west-ks4/ks4-5step-guide.css` (`origin/main` `63a5208`)
5. `plans/kitchen-west-ks4/README.md` & `plans/kitchen-west-ks4/assets/P03-IMG_5152.jpeg` (`origin/main` `63a5208`)
6. `kitchen/kitchen-west-ks4-plan-data.json` (project SMB copy, last task `unit4-d34.4`)
7. `plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py` (`KW-06` West Range Wall sheet and `Before the Backer Goes On` hold on `origin/feat/kitchen-wainscot-and-crown-20261216`, Draft PR 68)
8. `plans/trim-sheets/src/data/unit-plan.json` (shared floor-plan polygon for title-block key plans)

### Governing Handoff & Folder Pointers
- Owner handoff record: `to-triage/2026-12-16_tisa_owner_Kitchen-9in-Stone-Ledge-Lower-Outlets-4in-Ceiling-Crown-and-36in-Shaker-Wainscot-Plan.gdoc` (Google Doc `1F5d_6vbYAoJzeqB_iZqPePkLKg2JkYomBloZs8HgBc4`).
- Root handoff: `03 Audits/2026-12-16_Root_Kitchen-West-Range-Wall-Ledge-and-Blocking_Handoff-to-Antigravity.md` + final scope update (`2026-12-17T08:43:48Z`).
- Owner concept renderings folder (design intent only, never placed on plan sheets): `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/kitchen/owner-endorsed-concepts/`.

## 2. Settled vs. Open Scope Drawn on Builder Plan (`builder-en.html` / `builder-en.pdf`)

### Settled (Drawn as LOCKED)
1. **Wall board (`Sheet 6` & `Sheet 5`):** `1/2 in.` cement backer board (`HardieBacker 500`) runs from the floor (`0 in.`) all the way up behind the `30 in.` range opening plus `~3 in.` overlap each side (`~15 in.` to `~51 in.` from the South step), and across the whole `66-1/4 in.` wall above the `36 in.` counter line up to the `117-1/2 in.` crown line (`121-1/2 in.` inside the `9-5/8 in.` hood shroud gap). `1/2 in.` drywall stays below the `36 in.` counter line behind the two `18 in.` base cabinets (direct to studs, no shims).
2. **Range (`Sheet 2` & `Sheet 6`):** Viking `VGCC5304BSS` `30 in.` gas range with the low `1 in.` island trim only (`37-3/8 in.` AFF top; no high backguard).
3. **Tile above the ledge (`Sheet 2` & `Sheet 7`):** Bedrosians Cloé Crème `2-1/2 in. × 8 in.` glossy ceramic (`DECCLOCRE28G`, `1/16 in.` joints = `2-9/16 in.` pitch; check leftover owner cartons first) up to `117-1/2 in.` AFF (underside of the crown), continuous behind the removable Zephyr Savona `ZSA-E30AS` canopy and `8-5/8 in.` shroud (`1/8 in.` color-matched `100%` silicone at right inside North corner).
4. **Stone material rule (`Sheet 5`):** `100%` heatproof natural stone (quartzite, granite, soapstone, honed marble/limestone) or sintered porcelain slab only for the riser and rodded cap. Never resin-bound engineered quartz behind this range.
5. **Outlets (`Sheet 3`, `Sheet 4`, `Sheet 5`):** Left horizontal box (`W1`) is the only box on the West range wall (`9 in.` north of the South step, single cutout in left stone riser), fed **from the side or from below** so **no cable crosses the `2x6` blocking band**. Right counter outlet (`W2-N`) moves onto the North wall in `1/2 in.` drywall (`5-3/4 in.` east of bare West studs, `5-1/2 in.` to `6-1/2 in.` window, `~6 in.` nominal from NW corner, horizontal on new `2x` blocking). Range `15 A` GFCI outlet inside right base cabinet (`50–64 in.`, `12–20 in.` AFF) + empty `1 in.` EMT conduit to low flush metal box behind range.
6. **Crown (`Sheet 2` & `Sheet 7`):** `4 in.` painted primed MDF ceiling crown (`117-1/2 in.` to `121-1/2 in.` AFF) in two `28-5/16 in.` pieces with `45°` mitered self-returns `1/2 in.` clear each side of the `8-5/8 in.` hood shroud.

### Open Owner Design Choices (Drawn as PROPOSED / OPEN)
7. **Ledge height & ledge depth (`Sheet 1`, `Sheet 3`, `Sheet 5`, `Sheet 8`):**
   - Governing rule drawn: outlet boxes on this wall sit horizontal tucked beneath the ledge; the ledge sits just above the cover plate, and the `2x6` blocking sits about `2 in.` above wherever the receptacle lands.
   - **Case A (Proposal of Record):** Horizontal box center `39-1/2 in.` AFF (`40-1/4 in.` off subfloor); riser `36 in.` to `43-3/4 in.` AFF; rodded cap `43-3/4 in.` to `45 in.` AFF; `3-1/2 in.` proposed projection (`2-3/4 in.` clear usable lip, open design dimension); `2x6` blocking band `40-1/4 in.` to `45-3/4 in.` AFF (`41 in.` bottom in `W1` bay); steel L-cleats at `43-3/4 in.` AFF.
   - **Case B (Existing Box Left at Present Height, Turned Horizontal):** Present box height is not on file (printed as a field measurement to take off bare subfloor with the arithmetic formulas to set blocking at `Center + 2 in.` to `Center + 7-1/2 in.` and cap underside just above the plate).
8. **Ledge span layout (`Sheet 2`, `Sheet 3`, `Sheet 8`):** **Layout 1** (one continuous `66-1/4 in.` ledge + `66-1/4 in.` `2x6` blocking + `3` steel cleats) vs. **Layout 2** (two side pieces `18 in.` left + `18-1/4 in.` right stopping at the `30 in.` range + side-bay `2x6` blocking only + `4` steel cleats, `2` per side, with Cloé tile running down to the `1 in.` range trim).
9. **Exact heatproof stone slab & left outside South step corner tile edge (`Sheet 5`, `Sheet 7`, `Sheet 8`):** Exact natural/sintered stone slab (`OPEN`); left outside `90°` step corner (`OPEN` between Cloé Crème `1/2 in. × 8 in.` Gloss Ceramic Jolly `DECCLOCREJOLG` vs. painted solid-wood corner trim; never metal trim).

## 3. Name List (Internal Record Codes -> Plain Builder Plan Names)

| Internal Record Code | Plain Name Printed on Builder Plan Sheets |
|---|---|
| `K-S4` | West range wall (`66-1/4 in.` chimney breast) |
| `W1` | Left counter outlet (`9 in.` north of South step, horizontal in stone riser, fed from side/below) |
| `W2-N` | North-wall counter outlet (`5-3/4 in.` east of bare West studs, horizontal in `1/2 in.` drywall) |
| `RG-1` / `RG` | Range cord GFCI outlet inside right base cabinet (`50–64 in.`, `12–20 in.` AFF) |
| `HD-1` | Hood hardwire box (`33-1/8 in. ± 2-1/4 in.`, `83–86 in.` AFF, inside shroud) |
| `Left B18` / `Right B18` | Left `18 in.` base cabinet / Right `18 in.` base cabinet (`+ 1/4 in.` scribe) |
| `C-6L` / `C-6R` | Left and right `4 in.` MDF ceiling crown runs (`28-5/16 in.` each) |

## 4. How to Change This Builder Plan

```bash
python3 plans/kitchen-west-ks4/src/build_ks4_ledge_builder_plan.py
python3 tools/check_print_sheets.py plans/kitchen-west-ks4/builder-en.html
```
Or rebuild the PDF directly from `plans/kitchen-west-ks4/builder-en.html` with plain Chrome:
```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" \
  --print-to-pdf=plans/kitchen-west-ks4/builder-en.pdf \
  plans/kitchen-west-ks4/builder-en.html
```
