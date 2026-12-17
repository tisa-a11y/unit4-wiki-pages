# Dining Subpanel Builder Plan: save point, 2026-12-17

**Status: staged on branch `dining-subpanel-breaker-numbers-reconciled` (Step B complete: DS-01..DS-07 brought to one pass to `electrical/SPEC.md`), waiting for Steps B–F and root review.** Not a cut, order or install release.

- **Location:** `tisa-a11y/unit4-wiki-pages` branch `dining-subpanel-breaker-numbers-reconciled` (`/Users/tisavo/Code/unit4-wiki-pages-dining-subpanel-20261217`).
- **Last source on `origin/main`:** commit `a618b1909762151d0e2207b0a77efa3e13dbcdf8` (`Merge pull request #74 from tisa-a11y/fix/electrical-r14-notice-one-pass`).
- **Reused current references:** `plans/kitchen-electrical/builder-en.html` on `main` (`go1-layout`, `go1-split`, `go1-stage2`, `go1-check`) and `origin/electrical-r15-one-pass-redraw:plans/whole-unit-electrical/builder-en.html` (`6811b39ff26bfa919db9f21f9ae892029f481243`, sheets `E-02` and `E-03`).
- **Handoff original:** `/Users/tisavo/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/03 Audits/2026-12-17_Root_Dining-Subpanel-Plan_Breaker-Numbers-Reconciled_Handoff-to-Antigravity.md`
- **Work-record task:** `unit4-3d4` (`~/.local/bin/u4bd`).
- **Producer:** `plan-producer` `2026-12-16-r36` + overlay `unit4-plan-producer` `2026-12-16-r17`.
- **Drafter:** Google, Antigravity desktop app, Gemini 4 Carbon (High) (`ee35afce-d541-455e-b71b-b4736e54e868`).
- **Plan type page read against:** Builder Plan (`plan-producer/references/plan-type-specs.md` §1).
- **Specialist pack:** `LOADED 7dd6ebc5961a` (`electrical` suite).

## 1. Files & Hashes (Step A)

| Artifact | Path | Pages | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/dining-subpanel/builder-en.html` | 8 (`R15-NOTICE`, `DS-01..DS-07`; `DS-01..DS-07` updated to one pass in Step B) | `abf145039bd7fd0279d3e9be064a727bcf5b00ec4eca2e1650cb0fb998917a79` |
| Builder Plan PDF (EN) | `plans/dining-subpanel/builder-en.pdf` | 8 | `eca2c6704a39f071c108b599c7ff87e4d6605ba6be12c83d8984ed38ed97c5c6` |

## 2. Locked (from `electrical/SPEC.md` Rev R15 L3–64 & Dining Subpanel Schedule L127–151)

- **One pass (`Rev R15`, `2026-12-16`):** Every active branch circuit (spaces 1 to 8 and 11 to 14, plus all four non-kitchen room-light `14/2` feeds joining circuit 8 in the Kitchen Light Box) is pulled, landed and connected now in NM-B cable. Stage 2 hold, Conduit A (`JB-CONDUIT-A`), THHN transition wires, and Conduit D (`JB-CONDUIT-D`) are retired.
- **Schedule 1 to 20 (gap-free):** `1` kitchen east counter (`20 A AFCI`, `12/2`, lower north exit); `2` kitchen south & west counters (`20 A AFCI`, two `12/2` split in panel: south cable lower south, range cable top north bundle); `3` refrigerator (`20 A AFCI/GFCI`, `12/2`, lower north exit); `4` dishwasher (`20 A AFCI`, `12/2`, lower south exit, model OPEN); `5` disposal outlet (`15 A AFCI`, `14/2`, lower south exit, active unswitched); `6` gas range (`15 A AFCI`, `14/2`, top north bundle to GFCI outlet in right base cabinet); `7` range hood (`15 A AFCI + lock-off`, `14/2`, top north bundle); `8` unit lights (`15 A AFCI`, `14/2`, top north-inner to Kitchen Light Box); `9` attic furnace (HVAC contractor); `10` attic service outlet (OPEN: HVAC contractor or unit crew); `11` Living 3 + Bedroom 3 outlets (`20 A AFCI`, `12/2`, top north half from common rooms attic box); `12` Dining 3 + Hallway 1 outlet opposite bathroom (`20 A AFCI`, `12/2`, top north half from common rooms attic box; zero outlets on Dining Subpanel wall); `13` Bathroom devices only (`20 A BR120` + wall GFCIs, `12/2`, top north half from bathroom attic box); `14` Laundry closet WashTower duplex at `18 in` AFF (`20 A AFCI/GFCI`, `12/2`, top north half from laundry attic box); `15–20` six open spares grouped at bottom.
- **South-side 80 A feeder & main-lug-only panel:** `Eaton BRP20L125G` (`125 A`, 20 spaces, cover `BRPX2A20L1F`, `65 in` AFF center, no local main breaker, protected by accessible `80 A` downstairs feeder breaker); `80 A` feeder (`3 × #4 AWG Cu + 1 × #8 AWG Cu` in `1 in EMT`) enters the south side knockout (`2-5/8 in` down, centered `1-3/8 in` bore in south stud, plastic insulating bushing).

## 3. OPEN (printed as OPEN on the sheets; zero open owner choices carry `Recommended`)

1. **Space 4 — Dishwasher model:** model not chosen yet.
2. **Space 8 — Kitchen dimmers, sink pendant fixture & hallway light switching:** two plain dimmers (model not chosen yet); sink pendant fixture type not chosen yet; hallway light 1-switch vs 2-switch control open.
3. **Space 10 — Attic service outlet installer (& attic utility light):** HVAC contractor or unit crew (attic utility light decided by contractors).
4. **Top spare conduits (`Conduit B` alone, or `Conduit B` and `Conduit C`):** whether one or two empty `1-1/4 in EMT` top spare conduits are run (if only `Conduit B` is run, seal the `Conduit C` knockout).
5. **Exact room-outlet stations on circuits 11 and 12 & upstream service check:** exact horizontal stations taped on site; `40 A -> 100 A` main disconnect upgrade verified against existing service-entrance conductors by licensed C-10 electrician.

## 4. Skills Loaded (`read_file`)

- `/Users/tisavo/.gemini/config/skills/skill-routing/SKILL.md` (`2026-12-16-r1`)
- `/Users/tisavo/.gemini/config/skills/plan-producer/SKILL.md` (`2026-12-16-r36`) + `references/plan-type-specs.md` + `references/review-checklist.md` + `references/save-point-template.md`
- `/Users/tisavo/.gemini/config/skills/unit4-plan-producer/SKILL.md` (`2026-12-16-r17`)
- `/Users/tisavo/.gemini/config/skills/builder-drawings/SKILL.md` (`2026-12-16-r11`)
- `/Users/tisavo/.gemini/config/skills/trade-electrical/SKILL.md` (`2026-12-16-r18`)
- `/Users/tisavo/.gemini/config/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-16-r12`)
- `/Users/tisavo/.gemini/config/skills/unit4-spec-and-plan-sync/SKILL.md` (`2026-12-16-r6`)
- `/Users/tisavo/.gemini/config/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-16-r10`)
- `/Users/tisavo/.gemini/config/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-16-r20`)
- `/Users/tisavo/.gemini/config/skills/unit4-wiki-lead/SKILL.md` (`2026-12-16-r13`)
- `/Users/tisavo/.gemini/config/skills/sf-code-check/SKILL.md` (`2026-12-16-r7`)
- `/Users/tisavo/.gemini/config/skills/rebate-reservation-guard/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/.gemini/config/skills/beads-work-record/SKILL.md` (`2026-12-04-r4`)
- `/Users/tisavo/.gemini/config/skills/verification-before-completion/SKILL.md` (`2026-12-16-r11`)

## 4A. Name list (plain names printed on sheets vs. record shorthand never printed unkeyed)

| Plain name printed on sheets | Record code in `electrical/SPEC.md` (not printed unkeyed) |
|---|---|
| `Dining Subpanel` | `Dining Subpanel` (retired 3-char code banned) |
| `Kitchen Electrical plan` / `Bathroom Electrical plan` / `Whole-Unit Electrical plan` | `Rev R15`, `KE-01..05`, `BE-01..04`, `E-01..12` |
| `Circuit 1 — Kitchen east counter outlets (Counter 1)` | `SA-A`, `E1`, `E2` |
| `Circuit 2 — Kitchen south and west counter outlets (south cable / range cable)` | `SA-B`, `2A`, `2B`, `S1`, `S2`, `W1`, `W2` (`W2-N` withdrawn) |
| `Circuit 3 — Refrigerator` | `REF`, `REF-1` |
| `Circuit 4 — Dishwasher` | `DW`, `DW-L` |
| `Circuit 5 — Disposal outlet` | `GD`, `GD-R` |
| `Circuit 6 — Gas range` | `RG`, `RG-1` |
| `Circuit 7 — Range hood` | `HD`, `HD-1` |
| `Circuit 8 — Unit lights` / `Kitchen Light Box` | `LT`, `SW-ENTRY`, `R1..R5`, `P1` |
| `Circuit 9 — Attic furnace` | `HVAC`, `F1` |
| `Circuit 10 — Attic service outlet` | `ATTIC-SVC`, `AREC` |
| `Circuit 11 — Living Room and Bedroom outlets` / `common rooms attic box` | `ROOMS-A`, `JB-COMMON`, `LS-W`, `LS-E`, `LN-1`, `B1..B3` |
| `Circuit 12 — Dining Room and Hallway outlets` / `common rooms attic box` | `ROOMS-B`, `JB-COMMON`, `O-1..O-3`, `H1` |
| `Circuit 13 — Bathroom devices only` / `bathroom attic box` | `BATH`, `JB-BATH`, `V1`, `T1`, `BSW`, `B20-L/R`, `BLT`, `BFAN` |
| `Circuit 14 — Laundry closet outlet` / `laundry attic box` | `LAUN`, `JB-LAUNDRY` |
| `Conduit B` (`Conduit B attic box`) & `Conduit C` (`Conduit C attic box`) | `JB-CONDUIT-B`, `JB-CONDUIT-C` (`JB-CONDUIT-A` & `D` retired) |

## 5. How to change this plan

1. Edit `plans/dining-subpanel/builder-en.html` directly in any plain text editor.
2. Rebuild the PDF with plain headless Google Chrome:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/dining-subpanel/builder-en.pdf plans/dining-subpanel/builder-en.html`
3. Visually inspect every rendered PDF page, run `python3 tools/check_print_sheets.py plans/dining-subpanel/builder-en.html`, update hashes in `plans/dining-subpanel/SAVE-POINT.md`, commit, and push.
