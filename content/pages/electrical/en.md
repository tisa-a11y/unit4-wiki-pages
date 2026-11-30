# Electrical

## Whole-Unit Master Plan (Rev R9 · Option 2 Wall-Reset Hybrid)
- **Interactive Whole-Unit Plan:** Open the [Whole-Unit Interactive Electrical Plan](./plans/kitchen-electrical/index.html) (clickable circuit filter `#1–#16` + Existing Panel, all 6 room elevations with live `+t` bare-subfloor datum toggle, interactive 20-space Eaton panel schedule, and 1-click Master PDF export).
- **Official 6-Sheet Master PDF Set (`E-01`–`E-06`, Rev R9):** [Open Master Sheets PDF — English](#doc:2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN) · [Open Master Sheets PDF — Spanish](#doc:2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES) · [Hood Test-Hang Wiring & Photos Sheet](#doc:2026-11-20_U4_kitchen_zephyr-savona-mock-hookup_04-hood-electrical_R2_EN).
- **Protection Architecture (Zero Double-GFCI):** Option 2 Wall-Reset Hybrid — wall Slim TR GFCI + AFCI-only/standard breaker (`#1, #2, #3, #5, #6, #13`) OR Dual-Function AFCI/GFCI breaker at the Dining Subpanel behind heavy appliances (`#4` Fridge, `#7` Range, `#14` WashTower). Reused room lights, switches, and outlets stay on the **Existing Panel (`0` subpanel spaces)**; Smoke & CO alarms use listed **10-year sealed-battery units** (`0` hardwired `14/3` ceiling pulls).

## Dining Subpanel (`#1`–`#20`) — 14 New Circuits + 6 Open Spares
- **Dining Subpanel & Clear Space:** Eaton `BRP20L125G` (`125A` main-lug, 20 spaces) on the shared Kitchen East / Dining West wall (`X = 147"`, `Y = 213.75"`), opening East into the Dining Room. Keep `30" W × 36" D × 78" H` clear in front of the Dining Subpanel, put **zero outlets on the Dining Subpanel wall**, and keep **zero screws, boxes, or back-entries** in the Kitchen back zone (`13"–27-1/2"` N, `53"–77"` AFF).
- **Kitchen (`#1`–`#9`, New Romex):**
  - `#1` **East Counter** (`20A BRN120AFCS + Wall GFCI · 12/2` → `East 1 @ 10"` GFCI, `East 2 @ 45"` LOAD @ `44"` AFF `+t`).
  - `#2` **South Counter** (`20A BRN120AFCS + Wall GFCI · 12/2` → `South 1 @ 24"` GFCI, `South 2 @ 62"*` LOAD @ `44"` AFF `+t`; Pie-Safe sealed flush).
  - `#3` **West Counter** (`20A BRN120AFCS + Wall GFCI · 12/2` → `West 1 @ 9"` GFCI, `West 2 @ 57"` LOAD, `~1"` tile mud rings; `1/2"` drywall + `1/2"` HardieBacker, zero shims).
  - `#4` **Fridge** (`20A BRN120A1CS DF at Subpanel · 12/2` → `REF-1` **15A White TR Recessed Duplex** per CEC/NEC 210.21(B)(3) or **20A Single Recessed 5-20R** @ `68"` N, `15"` AFF).
  - `#5` **Dishwasher** (`20A BRN120AFCS + Under-Sink 20A Slim GFCI LINE-only · 12/2` → left yoke `76"*`, `14"` AFF, separate neutral; `24"` finished-front DW) & `#6` **Disposal** (`15A BRN115AFCS + Under-Sink 15A 5-15R Slim GFCI LINE-only · 14/2` → right yoke + Air Button `90"*`).
  - `#7` **Gas Range** (`15A BRN115A1CS / BRP115DF* · 14/2` → `RG-1` `15A` TR Recessed @ `33"` N, `3"` AFF beside `<=2"` gas shutoff; confirm Viking manual p. 4 with C-10).
  - `#8` **Range Hood** (`15A BRN115AFCS + BRLWCS* lock (confirm vs BRLW1) · 14/2` → hardwired flush 1-gang `2"×3"` `~1"` proud @ `33" ± 2-1/4"` N, `83"–86"` AFF; zero outlet/GFCI).
  - `#9` **Kitchen Lights** (`15A BRN115AFCS · 14/2` → `Entry 3-Switch @ 6"` W of NE, `48"` AFF → Main, Sink Pendants `75"/99"`, Under-Cab LEDs).
- **Common Rooms (`#10` New Only; `#11` & `#12` Open Spares):**
  - `#10` **New Common-Room Outlets ONLY** (`20A BRN120AFCS · 12/2`): `D2, D3, L2, L5, H1` (`18"` AFF Plain White TR) + `Bed B1–B5` (`11-1/2"` AFF Plain Black TR horizontal plates). **HOLD empty-ENT / no-wire-pull before inspection** (`6hvRcQ7Gmh3fG5m7`). Reused outlets (`D1, D4, L1, L3, L4`) and all original room lights/switches stay on the Existing Panel (`0` subpanel spaces).
  - `#11` & `#12` **Open Spares:** `#11` future Bedroom split from Attic J-Box; `#12` open because original room lights stay on the Existing Panel.
- **Bathroom, Laundry & Attic (`#13`–`#16`) + Open Spares (`#17`–`#20`):**
  - `#13` **Bathroom All-in-One** (`20A Standard BR120, AFCI-exempt CEC 210.12(B) · 100% 12/2 Yellow`): **7 mapped `#13` devices** via `JB-BATH` — `V1` (`48"` AFF West) and `T1` (`12-1/2"–13"` AFF East @ `73-7/16"` S, `>36"` tub rim, separate pre-tile `12/2` leg for future `#19` bidet) wired LINE-only so lights/fan stay ON if a GFCI trips; `BSW` South-wall main switch (`9"` E of SW, `48"` AFF); `BLT` main ceiling light; `BFAN` Panasonic `FV-0511VQC1` exhaust fan (`12-1/2"` E × `15"` S over NW tub end); and `B20-L` / `B20-R` West vanity side sconces (`44-1/2"` & `71"` S @ `65"` AFF flanking `B19`). Pocket door **RETIRED** → `28"` outward-swing hallway door (solid South stud wall).
  - `#14` **Laundry WashTower** (`20A BRN120A1CS DF at Subpanel · 12/2`): `1×` Plain White TR duplex East wall @ `38"` AFF for both `120V` plugs of LG `WKG101HVA` (clears `8-1/4"` Murphy door; move WashTower in BEFORE hanging Murphy door).
  - `#15` **Attic Furnace F1** (`15A/20A` per nameplate, `12/2` to F1 Disconnect @ `174", 258"`) & `#16` **Attic Service & Lights** (`15A` + LINE-only `15A` TR GFCI `<=25 ft`, Hatch Switch outside Door 4, `2×` enclosed rafter LEDs) — **NEXT HVAC scope**.
  - `#17`–`#20` **Open Spares:** `#17` Liv/Din, `#18` Bed, `#19` Bidet, `#20` Open.

## Active Holds Before Fastening or Pulling Wire
1. **Non-Kitchen Empty-ENT / No-Wire-Pull-Before-Inspection Hold (`6hvRcQ7Gmh3fG5m7`):** Applies to ALL new `#10` closed-wall drops (`D2, D3, L2, L5, H1, B1–B5`) until owner/C-10 post-inspection release.
2. **Dining Subpanel Side-Entry Notch & Framing-Closure Hold (`6hvRcQ4XC9mr56g7`):** Reconcile `80A/#4 Cu` vs. `100A/#3 Cu` feeder with NEXT HVAC before cutting side-entry notches or closing framing; zero screws `53"–77"` AFF on Kitchen back.
3. **Attic Door-4 Hatch Cut Hold (`6j3RvWmJ329qPCc7`) & `@verification-photo` Pre-Close-In Gate:** Hold outside-Door-4 `24"×36"` hatch cuts until rescheduled NEXT planning markout; verify South window CL (`87"` vs. `90"`) and bare-subfloor thickness `+t` (`est. 3/4"`) before fastening boxes; pull separate pre-tile Toilet `12/2` leg before bathroom wall tile.
