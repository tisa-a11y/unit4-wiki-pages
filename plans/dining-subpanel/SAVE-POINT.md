# SAVE POINT · Unit 4 Dining Subpanel Builder Plan & Interactive Plan (`Eaton BRP20L125G`)

- **Date (`date -u`):** `2026-12-08T07:50:00Z` (`2026-12-07` PT · Staged `Rev R12` incl. `[RUL-20261207-32..43, -46..52]`)
- **Branch:** `feat/electrical-two-counters-no-smoke-lv-20261207` (staged git-first save point; `0` merge to `main`; owner decides publication `[RUL-20261206-11, RUL-20261207-39]`)
- **Plan Types (`[RUL-20261207-47]`):** **Builder Plan** (`builder-en.html`, `builder-es.html` -> `builder-en.pdf`, `builder-es.pdf`, 7 sheets `DS-01..DS-07`, synced with `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{EN,ES}.{html,pdf}` and `wiki-pdfs/`) and **Interactive Plan** (`index.html`, `whole-unit-elec-guide.js`).

## 1. Files & Hashes

- **Notice update (`unit4-3d4`):** Replaced the 1-page read-first notice sheet (`#R15-NOTICE`, EN in `builder-en.html`, ES in `builder-es.html`) at the front of the Dining Subpanel Builder Plan with an 8-point plain-name notice warning that these older sheets print old breaker numbers and giving the current Dining Subpanel breaker list plus one-pass wiring rules, updated the compact top banner on `index.html`, and rebuilt `builder-en.pdf` / `builder-es.pdf` (`8` pages; sheets `DS-01..DS-07` unchanged).

| Artifact | Path | Pages | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/dining-subpanel/builder-en.html` | 8 (`R15-NOTICE`, `DS-01..DS-07`) | `2100d3e439195740122b99c25774f2465ba12235b422968a634affc2c8338328` |
| Builder Plan HTML (ES) | `plans/dining-subpanel/builder-es.html` | 8 (`R15-NOTICE`, `DS-01..DS-07`) | `b399fb6b02a2c92a41f975b147b31c7ce2b30ec8bdb13548fd3c6b1678ba4fc3` |
| Builder Plan PDF (EN) | `plans/dining-subpanel/builder-en.pdf` | 8 | `5b45eca1fcd41825ee4980b4a64d72556523f5f45939f6a14a12004253f3dfc3` |
| Builder Plan PDF (ES) | `plans/dining-subpanel/builder-es.pdf` | 8 | `79118beeb679b04a67ae235b7678d315d777635ba832e3d73563af0f8ce56941` |
| Interactive Plan App | `plans/dining-subpanel/whole-unit-elec-guide.js` | 3 steps | `c1f0c3b84355eeeab14de9727925ed3508bf817dda983c8ef62c9a5dc0e33407` |
| Canonical Electrical Seed | `content/data/whole-unit-electrical-master-data.json` | — | `2544d63b0832d9a642cc18639aeab385e5ee01d873fd5980a1f20b616a7ed58c` |

## 2. Locked Rulings Recorded in Backend (`[RUL-20261207-50]` — Printed in Plain Words on Sheets)

- **`14` Active Circuits + `6` Open Spares (`#3, #11, #12, #18, #19, #20`):** `#1` East Counter (`E1, E2`), `#2` South & West Counters (`S1, S2, W1, W2` via `JB-KIT-SOUTH -> JB-KIT-WEST`), `#3` Open Spare (`[RUL-20261207-19]`), `#4–#9` Kitchen appliances & non-bath lighting (`[RUL-20261206-24, -25]`), `#10` Living (`3`) + Bedroom (`3`, w/ South `B3` reusing baseboard opening) (`[RUL-20261207-33, -35, -37, -41]`), `#11–#12` Open Spares (`0` smoke/LV breakers `[RUL-20261207-09, -18]`), `#13` Bathroom (`7` devices) + Hallway `H1` horizontal IN unset `9-1/2"` baseboard -> `JB-BATH` (`[RUL-20261207-36, -38, -48]`), `#14` Laundry `18"` AFF rear (`[RUL-20261207-08]`), `#15–#16` NEXT HVAC, `#17` Dining (`3` `O-1..O-3`, `0` on `Dining Subpanel` wall `[RUL-20261207-15, -34, -37]`), `#18–#20` Open Spares.

## 3. `CEC 314.16` Box-Fill Receipts (`cec_box_fill_and_clearance_check.py`)

- **`JB-BATH` (`5× 12/2`, `c12=10, egcs=5, clamps=0`):** `25.31 / 42.0 cu in` (`16.69 cu in` spare — **PASS**; `27.56 / 42.0` if `clamps=1`)
- **`JB-COMMON` (`3× 12/2`..`5× 12/2`):** `15.75..25.31 / 42.0 cu in` (**PASS**)
- **`JB-KIT-SOUTH` (`5× 12/2 + 2× 14/2`):** `34.44 / 42.0 cu in` (`7.56 cu in` spare — **PASS**)
- **`JB-KIT-WEST` (`2× 12/2 + 4× 14/2`):** `28.38 / 42.0 cu in` (`13.62 cu in` spare — **PASS**)

## 4. Skills Loaded (`read_file`)

- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-08-r10`, also `2026-12-07-r5`) + `references/review-checklist.md`
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-07-r2`) + `references/specialists-unit4.md`
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-07-r6`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-07-r2`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-07-r5`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-11-30-r6`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-03-r2`)
- `/Users/tisavo/Agent-Skills/skills/lighting-designer/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-04-r3`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-04-r2`)
- `/Users/tisavo/Agent-Skills/skills/unit4-attic-framing-and-fire/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/millwork-paneling-moulding/SKILL.md` (`2026-12-04-r3`)
- `/Users/tisavo/Agent-Skills/skills/renovation-governing-docs/SKILL.md` (`2026-12-04-r2`)
- `/Users/tisavo/Agent-Skills/skills/verification-before-completion/SKILL.md` (`2026-12-07-r8`)

## 5. How to Change This Plan (Plain Text Editor + Google Chrome Only)

1. Update `content/data/whole-unit-electrical-master-data.json` (and `tools/panel_view.py` for `DS-01..DS-05`), or edit `DS-06..DS-07` directly in `documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{EN,ES}.html`.
2. Run `python3 tools/panel_view.py build && python3 tools/panel_view.py check && python3 tools/panel_view_pdf.py` (or print directly via headless Google Chrome `--headless=new --no-pdf-header-footer --print-to-pdf=...`), then copy the rebuilt HTML/PDF into `plans/dining-subpanel/builder-{en,es}.{html,pdf}`.
