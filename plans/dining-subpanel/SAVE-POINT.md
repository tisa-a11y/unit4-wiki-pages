# Dining Subpanel Builder Plan: save point, 2026-12-17

**Status: staged on branch `dining-subpanel-breaker-numbers-reconciled` (Steps A–F complete: DS-01 to DS-07 reconciled to `electrical/SPEC.md` in one pass, `#R15-NOTICE` removed, EN panel-view SVGs updated, reconciliation and review tables recorded), waiting for root review and draft PR.** Not a cut, order or install release.

- **Location:** `tisa-a11y/unit4-wiki-pages` branch `dining-subpanel-breaker-numbers-reconciled` (`/Users/tisavo/Code/unit4-wiki-pages-dining-subpanel-20261217`).
- **Last source on `origin/main`:** commit `a618b1909762151d0e2207b0a77efa3e13dbcdf8` (`Merge pull request #74 from tisa-a11y/fix/electrical-r14-notice-one-pass`).
- **Reused current references:** `plans/kitchen-electrical/builder-en.html` on `main` (`go1-layout`, `go1-split`, `go1-stage2`, `go1-check`) and `origin/electrical-r15-one-pass-redraw:plans/whole-unit-electrical/builder-en.html` (`6811b39ff26bfa919db9f21f9ae892029f481243`, sheets `E-02` and `E-03`).
- **Handoff original:** `/Users/tisavo/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/03 Audits/2026-12-17_Root_Dining-Subpanel-Plan_Breaker-Numbers-Reconciled_Handoff-to-Antigravity.md`
- **Work-record task:** `unit4-3d4` (`~/.local/bin/u4bd`, `BEADS_ACTOR=ag-dining-subpanel-carbon-ee35afce`).
- **Producer:** `plan-producer` `2026-12-16-r36` + overlay `unit4-plan-producer` `2026-12-16-r17`.
- **Drafter:** Google, Antigravity desktop app, Gemini 4 Carbon (High) (`ee35afce-d541-455e-b71b-b4736e54e868`).
- **Plan type page read against:** Builder Plan (`plan-producer/references/plan-type-specs.md` §1).
- **Specialist pack:** `LOADED 7dd6ebc5961a` (`electrical` suite).
- **Spanish status:** On hold per owner ruling 2026-12-17 (`"skip the spanish for now"` in handoff line 3) — `plans/dining-subpanel/builder-es.{html,pdf}` and `documents/electrical/panel-view/Dining-Subpanel_{panel-front,cable-entries}_ES.svg` left untouched.

## 1. Files & Hashes (Owned Artifacts)

| Artifact | Path | Pages / Size | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/dining-subpanel/builder-en.html` | 7 (`DS-01..DS-07`, `#R15-NOTICE` removed) | `c09c86d7a758b13328eedac6cd8e4da8482fa559bc94bf0ff72c32f16be793be` |
| Builder Plan PDF (EN) | `plans/dining-subpanel/builder-en.pdf` | 7 pages (Letter landscape) | `c241d88ee9db02eba48dee15ec06d20653649d22a3f478d0c35f455b307a6e10` |
| Panel Front SVG (EN) | `documents/electrical/panel-view/Dining-Subpanel_panel-front_EN.svg` | `540 × 672` viewBox | `e269dba236d79ca6505f399049eccdd8c6d92e021e2b4a33dc75cdb3d3a1cd62` |
| Cable Entries SVG (EN) | `documents/electrical/panel-view/Dining-Subpanel_cable-entries_EN.svg` | `540 × 672` viewBox | `984c68d4b71387fd6615b0f7506328fac079061acf5ce0d0d36f63592a2a2209` |

## 2. Space-by-Space Reconciliation Table (Spaces 1 to 20)

Zero remaining differences between `plans/dining-subpanel/builder-en.{html,pdf}` (+ `Dining-Subpanel_{panel-front,cable-entries}_EN.svg`) and `electrical/SPEC.md` lines 3–64 & 135–151.

| Space | Before (`origin/main` `a618b1909762` across `DS-01..DS-07`) | Now (`DS-01..DS-07` & EN `panel-view` SVGs) | Diff vs. `electrical/SPEC.md` |
|---:|---|---|---|
| **1** | **DS-01/02/03/05:** Kitchen east counter (`E1, E2`), `20 A AFCI`, `12/2`, bottom (or top fallback) exit | **DS-01/02/03/05/06/07:** Kitchen east counter (1), `20 A AFCI` (`BRN120AFCS`), Yellow `12/2`, **One pass**, lower north side exit (separate stud hole, 2 horizontal east counter GFCIs on LINE only; wall layout in Kitchen Electrical plan) | `0` |
| **2** | **DS-01/02/03:** Kitchen south & west counters (`S1, S2, W1, W2` via `JB-KIT-SOUTH -> JB-KIT-WEST` attic boxes), `20 A AFCI`, single `12/2`, top exit | **DS-01/02/03/05/06/07:** Kitchen south & west counters (2, split in panel on Wago `221-413`), `20 A AFCI` (`BRN120AFCS`), two Yellow `12/2`, **One pass**: south cable leaves lower south via drilled row to 2 south counter GFCIs; range cable leaves top north 3-cable bundle unbroken across attic to 2 west range-wall counter GFCIs (`W2-N` withdrawn) | `0` |
| **3** | **DS-01/02/03:** `Spare` (`filler plate`; DS-03: `"Space 3 is a spare"`) | **DS-01/02/03/05/06/07:** `Refrigerator` (`Haier QJS15HYRFS`, single flush plastic box, not recessed), `20 A AFCI/GFCI` dual-function (`BRN120A1CS`), Yellow `12/2`, **One pass**, lower north side exit | `0` |
| **4** | **DS-01/02:** `Refrigerator`, `20 A AFCI/GFCI` (`BRN120A1CS`), `12/2` | **DS-01/02/03/04/05/06/07:** `Dishwasher (model open)`, `20 A AFCI` (`BRN120AFCS`), Yellow `12/2`, **One pass** (model `OPEN` on DS-04), lower south drilled row to left under-sink GFCI outlet (LINE only, separate neutral from space 5) | `0` |
| **5** | **DS-01/02/07:** `Dishwasher`, `20 A AFCI` (`BRN120AFCS`), `12/2` (DS-07: `"#5 DW & #6 GD Separate"`) | **DS-01/02/03/05/06/07:** `Disposal outlet (unswitched)`, `15 A AFCI` (`BRN115AFCS`), White `14/2`, **One pass**, lower south drilled row to right under-sink GFCI outlet (LINE only, separate neutral from space 4; active unswitched for future disposal, no disposal or air switch installed) | `0` |
| **6** | **DS-01/02/07:** `Disposal` (`OPEN` / switched), `15 A AFCI`, `14/2` (DS-07: `"#5 DW & #6 GD Separate"`) | **DS-01/02/03/05/06/07:** `Gas range` (`Viking VGCC5304BSS`), `15 A AFCI` (`BRN115AFCS`) feeding GFCI outlet in right base cabinet (no GFCI breaker, no outlet behind range), White `14/2`, **One pass**, top north-edge 3-cable bundle unbroken across attic | `0` |
| **7** | **DS-01/02/03:** `Gas range`, `15 A AFCI/GFCI` dual-function, `14/2` (DS-03: `"Space 7. Dual function stays"`) | **DS-01/02/03/05/06/07:** `Range hood` (`Zephyr Savona ZSA-E30AS`, hardwired in existing hood box, AFCI only), `15 A AFCI + lock-off` (`BRN115AFCS + BRLWCS`), White `14/2`, **One pass**, top north-edge 3-cable bundle unbroken across attic | `0` |
| **8** | **DS-01/02/07:** `Range hood`, `15 A AFCI + BRLWCS`, `14/2` (DS-07: `"#8 Hood: Add BRLWCS Lock"`) | **DS-01/02/03/04/05/06/07:** `Unit lights (non-bath/laundry)`, `15 A AFCI` (`BRN115AFCS`), White `14/2`, **One pass**, top north-inner (`2-1/2 in` N) straight to `42 cu in` metal Kitchen Light Box splicing kitchen entry 2-gang (2 plain dimmers, model `OPEN`; five 4 in cans + sink pendant, fixture `OPEN`) and 4 room-light feeds (Dining, Living, Bedroom, Hallway; hallway 1- vs 2-switch `OPEN`) live now | `0` |
| **9** | **DS-01/02/03/04:** `Unit lights` (incl. attic lights/hatch switch, Stage 1 kitchen only), `15 A AFCI`, `14/2` | **DS-01/02/03/05/07:** `Attic furnace`, per nameplate (`HVAC` contractor runs and connects furnace + disconnect; filler plate until hookup; crew keeps hatch/walkway/platform clear), top south edge (`1 in` S) | `0` |
| **10** | **DS-01/02/03/04/06/07:** `Living (3) & Bedroom (3) outlets`, `20 A AFCI`, `12/2`, **HELD / Stage 2 capped unconnected in attic** (`"Hold 1 on circuits 10 and 17"`) | **DS-01/02/03/04/05/07:** `Attic service outlet (OPEN)`, `120 V GFCI` within `25 ft` of attic furnace ahead of disconnect, **OPEN** (installed by HVAC contractor or unit crew; filler plate until hookup), top south edge (`1 in` S) | `0` |
| **11** | **DS-01/02:** `Spare` (`filler plate`) | **DS-01/02/03/04/05/06/07:** `Living (3) & Bedroom (3) outlets` (6 horizontal outlets; south bedroom reuses existing baseboard opening), `20 A AFCI` (`BRN120AFCS`), Yellow `12/2`, **One pass** wired and connected now via `42 cu in` metal common rooms attic box (`32-5/8 cu in` fill), top north half (2-cable clamp & fire-caulked hole) | `0` |
| **12** | **DS-01/02/03:** `Spare` (`filler plate`; DS-03: `"space 12 is a spare"`) | **DS-01/02/03/04/05/06/07:** `Dining (3) & Hallway (1) outlets` (4 horizontal outlets; none on Dining Subpanel wall; Hallway outlet on wall opposite bathroom, moved off space 13), `20 A AFCI` (`BRN120AFCS`), Yellow `12/2`, **One pass** wired and connected now via `42 cu in` metal common rooms attic box, top north half (2-cable clamp & fire-caulked hole) | `0` |
| **13** | **DS-01/02/03/04/06/07:** `Bathroom (7 devices) + Hallway H1` horizontal in unset `9-1/2 in` baseboard (`5× 12/2` in `JB-BATH`), `20 A BR120` | **DS-01/02/03/05/06/07:** `Bathroom devices only` (vanity GFCI feeding exhaust fan, toilet GFCI, 2-gang non-dimming switches for ceiling light and sconces; Hallway outlet removed to Space 12), `20 A std` (`Eaton BR120` + wall GFCIs), Yellow `12/2`, **One pass** via `42 cu in` metal bathroom attic box (`22-1/2 cu in` fill), top north half | `0` |
| **14** | **DS-01/02/03:** `Laundry closet outlet` (`18 in AFF`), `20 A AFCI/GFCI` (`BRN120A1CS`), `12/2`, single-top KO map | **DS-01/02/03/05/06/07:** `Laundry closet outlet` (`18 in AFF` rear duplex for `LG WKG101HVA` gas WashTower), `20 A AFCI/GFCI` dual-function (`BRN120A1CS`), Yellow `12/2`, **One pass** via `30-1/4 cu in` metal laundry attic box (`13-1/2 cu in` fill, or unbroken), top north half | `0` |
| **15** | **DS-01/02/03:** `NEXT HVAC furnace` (HVAC contractor; DS-03: `"spaces 15 and 16 to NEXT"`) | **DS-01/02/03/07:** `Spare (pair 15 & 17)`, `Filler plate` (grouped bottom spares `15–20`; pairs with 17 for future 240 V range via empty `1-1/4 in EMT` `Conduit B` after 80 A load check) | `0` |
| **16** | **DS-01/02/03:** `NEXT attic service receptacle` (DS-03: `"Space 16 is the attic service receptacle"`) | **DS-01/02/03/07:** `Spare (pair 16 & 18)`, `Filler plate` (grouped bottom spares `15–20`; pairs with 18 via empty `1-1/4 in EMT` `Conduit B`, or `C` if 2nd spare run) | `0` |
| **17** | **DS-01/02/03/04/06/07:** `Dining Room (3 outlets O-1..O-3)`, `20 A AFCI` (breaker OPEN), `12/2`, **HELD / Stage 2 capped unconnected in attic** | **DS-01/02/03/07:** `Spare (pair 15 & 17)`, `Filler plate` (grouped bottom spares `15–20`; pairs with 15 for future 240 V range via `Conduit B`) | `0` |
| **18** | **DS-01/02:** `Spare`, `Filler plate` | **DS-01/02/03/07:** `Spare (pair 16 & 18)`, `Filler plate` (grouped bottom spares `15–20`; pairs with 16 via `Conduit B` or `C`) | `0` |
| **19** | **DS-01/02/03:** `Spare`, `Filler plate` (DS-03: `"Space 19. A cable leg for a future bidet is left ready"`) | **DS-01/02/03/07:** `Spare`, `Filler plate` (grouped bottom spares `15–20`; alarms & closet LV take no spaces; Conduits A & D retired) | `0` |
| **20** | **DS-01/02:** `Spare`, `Filler plate` | **DS-01/02/03/07:** `Spare`, `Filler plate` (grouped bottom spares `15–20`; Conduits A & D retired) | `0` |

## 3. Author Review & Human-Readability Audit Table (Step F)

| Spec / Handoff Requirement | Status | Where Verified |
|---|---|---|
| Every space 1–20 matches `electrical/SPEC.md` L135–151 (numbers, circuits, amps, cables, breaker types, exits, attic boxes) | **Met** | `DS-01`, `DS-02`, `Dining-Subpanel_panel-front_EN.svg`, `Dining-Subpanel_cable-entries_EN.svg` (row-by-row check before every push; Space 4 `One pass` + `(model open)`, Space 6 `15 A AFCI` + right-base GFCI, Space 10 `OPEN`) |
| Agreement with live Kitchen Electrical Part 1A–1D (`go1-layout`, `go1-split`, `go1-stage2`, `go1-check`) & Whole-Unit `E-02`/`E-03` (`6811b39`) | **Met** | `DS-01`, `DS-02`, `DS-05`, `DS-06`, `DS-07` (note: West range-wall `W2-N` withdrawal of 2026-12-17 in `electrical/SPEC.md` L138 followed over draft `E-03`) |
| One pass (`Rev R15`, `electrical/SPEC.md` L3–64): spaces 1–8 and 11–14 + 4 room-light feeds pulled, spliced and landed in NM-B now; Stage 2 hold, Conduits A & D, and THHN transitions retired | **Met** | `DS-01`..`DS-07`, `Dining-Subpanel_cable-entries_EN.svg` |
| South-side 80 A feeder (`1 in EMT`, `3× #4 + 1× #8 Cu`, centered `1-3/8 in` south-stud bore, plastic bushing; no north feeder/conduit; no rear entry; main-lug-only protected by 80 A downstairs breaker) | **Met** | `DS-01`, `DS-03`, `DS-05`, `DS-06`, `DS-07`, `Dining-Subpanel_cable-entries_EN.svg` |
| Active holds match `electrical/SPEC.md` only (Stage 2 hold removed; Dining-side collar hold, Kitchen 53–77 in no-screw & 77–121-1/2 in plated riser/crown block, Door 4 hatch cut hold & laundry rating check, isolated neutral & OML43 swing) | **Met** | `DS-03`, `DS-06`, `DS-07` |
| Ten new horizontal room outlets (Living 3 + Bedroom 3 on 11; Dining 3 + Hallway 1 opposite bathroom on 12; none on Dining Subpanel wall) & top spares (`Conduit B` `7-1/8 in` ctr, `Conduit C` `2-5/8 in` S if 2nd run, seal C KO if 1) | **Met** | `DS-01`, `DS-02`, `DS-03`, `DS-04`, `DS-05`, `DS-06` |
| Read-first `#R15-NOTICE` sheet removed once `DS-01..DS-07` are current (`8 -> 7` PDF pages) | **Met** | `plans/dining-subpanel/builder-en.html`, `plans/dining-subpanel/builder-en.pdf` (`7` pages verified) |
| Panel drawings in `documents/electrical/panel-view/` updated (English only; Spanish skipped per 2026-12-17 owner hold `"skip the spanish for now"`) | **Met** | `Dining-Subpanel_panel-front_EN.svg`, `Dining-Subpanel_cable-entries_EN.svg` (`_ES.svg` untouched) |
| Panel named `"Dining Subpanel"` only; plain plan names (no revision codes as plan names); no dates in title blocks or headings; no crew names; no prices; zero occurrences of `permit`, `inspect`, `inspection`, or `inspector`; zero screen units (`px`) on sheets; Dining Room treated as an ordinary room (no `CEC 210.52(B)` kitchen rule cited) | **Met** | `check_print_sheets.py` (`0` findings) + regex verification across all 7 sheets and 2 EN SVGs |
| No kitchen outlet heights or wall positions printed on Dining Subpanel sheets (points to `Kitchen Electrical plan`) | **Met** | `DS-01`..`DS-07` (zero kitchen counter/fridge/range/sink outlet heights or X/Y wall coordinates printed) |
| Every spec open item printed `OPEN` (Space 4 DW model, Space 8 dimmers/pendant/hall switch, Space 10 installer, 1 vs 2 spare conduits, exact room stations, upstream 100 A/old-panel trace); zero open choices carry `"Recommended"` | **Met** | `DS-01`, `DS-02`, `DS-04` (`0` occurrences of `Recommended` / `rec.` anywhere in `builder-en.html` or EN SVGs) |
| Programmatic SVGs at equal scale (`DS-06` elevation & stud-bay section at exact equal H & V scale with scale bars and snugly sized `.svg-box` with zero blank band; `DS-01` & `DS-07` labeled `Schematic diagram (not to scale)`); every rendered sheet visually checked as PNG (`0` clipped text, `0` lines through text, `>= 8pt` body) | **Met** | Playwright 2x print PNG renders of `DS-01..DS-07` + standalone `panel-front_EN` & `cable-entries_EN` SVGs visually checked via `read_file` |
| Pre-push gates (`build.py --check`, `fast_preflight.py`, `check_print_sheets.py`, `test_interactive_plan_readability`, and full `.githooks/pre-push` Tier 2/Tier 3 suite) pass without modification | **Met** | Passed before every push; `git status` clean; non-owned files untouched |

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
| `Space 1 — Kitchen east counter (1)` | `SA-A`, `E1`, `E2` |
| `Space 2 — Kitchen south & west counters (2, split)` | `SA-B`, `2A`, `2B`, `S1`, `S2`, `W1`, `W2` (`W2-N` withdrawn) |
| `Space 3 — Refrigerator` | `REF`, `REF-1` |
| `Space 4 — Dishwasher (model open)` | `DW`, `DW-L` |
| `Space 5 — Disposal outlet (unswitched)` | `GD`, `GD-R` |
| `Space 6 — Gas range` | `RG`, `RG-1` |
| `Space 7 — Range hood` | `HD`, `HD-1` |
| `Space 8 — Unit lights` / `Kitchen Light Box` | `LT`, `SW-ENTRY`, `R1..R5`, `P1` |
| `Space 9 — Attic furnace` | `HVAC`, `F1` |
| `Space 10 — Attic service outlet (OPEN)` | `ATTIC-SVC`, `AREC` |
| `Space 11 — Living & Bedroom outlets` / `common rooms attic box` | `ROOMS-A`, `JB-COMMON`, `LS-W`, `LS-E`, `LN-1`, `B1..B3` |
| `Space 12 — Dining & Hallway outlets` / `common rooms attic box` | `ROOMS-B`, `JB-COMMON`, `O-1..O-3`, `H1` |
| `Space 13 — Bathroom devices only` / `bathroom attic box` | `BATH`, `JB-BATH`, `V1`, `T1`, `BSW`, `B20-L/R`, `BLT`, `BFAN` |
| `Space 14 — Laundry closet outlet` / `laundry attic box` | `LAUN`, `JB-LAUNDRY` |
| `Conduit B` (`6×6×4 in` metal attic box) & `Conduit C` (`6×6×4 in` metal attic box) | `JB-CONDUIT-B`, `JB-CONDUIT-C` (`JB-CONDUIT-A` & `D` retired) |

## 5. How to change this plan

1. Edit `plans/dining-subpanel/builder-en.html` directly in any plain text editor (and update `documents/electrical/panel-view/Dining-Subpanel_{panel-front,cable-entries}_EN.svg` if `DS-01` panel-front or cable-entry drawings change).
2. Rebuild the PDF with plain headless Google Chrome:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/dining-subpanel/builder-en.pdf plans/dining-subpanel/builder-en.html`
3. Visually check every rendered PDF page (`7` pages, `DS-01` to `DS-07`), run `python3 tools/check_print_sheets.py plans/dining-subpanel/builder-en.html`, update SHA-256 hashes in `plans/dining-subpanel/SAVE-POINT.md`, commit, and push.
