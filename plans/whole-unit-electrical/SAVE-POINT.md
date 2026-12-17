# SAVE POINT · Unit 4 Whole-Unit Electrical Builder Plan & Interactive Plan (`E-01..E-06A`)

- **Date (`date -u`):** `2026-12-08T07:50:00Z` (`2026-12-07` PT · Staged `Rev R12` incl. `[RUL-20261207-32..43, -46..52]`)
- **Branch:** `feat/electrical-two-counters-no-smoke-lv-20261207` (staged git-first save point; `0` merge to `main`; owner decides publication `[RUL-20261206-11, RUL-20261207-39]`)
- **Plan Types (`[RUL-20261207-47]`):** **Builder Plan** (`builder-en.html`, `builder-es.html` -> `builder-en.pdf`, `builder-es.pdf`, 16 sheets `E-01..E-06A`, synced with `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.html` and `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.pdf`) and **Interactive Plan** (`index.html`, `whole-unit-elec-guide.js`, `master-details.js`).

## 1. Files & Hashes

- **Notice update (`unit4-3d4`):** Replaced the 1-page read-first notice sheet (`#R15-NOTICE`, EN in `builder-en.html`, ES in `builder-es.html`) at the front of the Whole-Unit Electrical Builder Plan with an 8-point plain-name notice warning that these older sheets print old breaker numbers and giving the current Dining Subpanel breaker list plus one-pass wiring rules, updated the compact top banner on `index.html`, and rebuilt `builder-en.pdf` / `builder-es.pdf` (`17` pages; sheets `E-01..E-06A` unchanged).

| Artifact | Path | Pages | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/whole-unit-electrical/builder-en.html` | 17 (`R15-NOTICE`, `E-01..E-06A`) | `e2ca5a0b9bbb81942ef515cd518686f48de97e9152b07e7d1d13f14d2d73cd07` |
| Builder Plan HTML (ES) | `plans/whole-unit-electrical/builder-es.html` | 17 (`R15-NOTICE`, `E-01..E-06A`) | `7afc9590c1f8b23608f730cb5cf333e97039b73388342e3c13cbfebaef2fd8a3` |
| Builder Plan PDF (EN) | `plans/whole-unit-electrical/builder-en.pdf` | 17 | `6709f433d68b1d6ad75195bf07f9c0720c15540e80b32c1cf15fc4a6a435b170` |
| Builder Plan PDF (ES) | `plans/whole-unit-electrical/builder-es.pdf` | 17 | `d2029a3951699190b40e9652b721267aec10ae6a34308e98ab92967c17c0e880` |
| Interactive Plan App | `plans/whole-unit-electrical/whole-unit-elec-guide.js` | 5 steps | `a0ac9e6170806fdffeb59c58c18b15b6dce5408776241a21b1ad81b7a070ced9` |
| Attic Detail App | `plans/whole-unit-electrical/master-details.js` | — | `9ded35b74f334eb94b13e3c0794ac559e7f17adcf8ca88831f651ce309bb6425` |

## 2. Locked 10-Outlet Non-Kitchen Architecture & `CEC 314.16` Receipts

- **Zero Old-Panel Circuits Reused (`[RUL-20261207-32, -37]`):** Only the existing laundry-closet light circuit and existing smoke-detector wiring (with 10-year sealed batteries `[RUL-20261207-09]`) remain; unused old outlet holes patch over; old-panel room light/switch re-feed (`DNL/DNS, LVL/LVS, BDL/BDS, HL1/2, HSW1/2`) is printed as `OPEN`.
- **10 Ruled Horizontal Room Outlets (`[RUL-20261207-15, -33..41, -48]`):**
  - **Living (`3` on `#10`):** `LS-W, LS-E` flanking `60"` South fireplace + `LN-1` North (`4"` band `9-1/2"–13-1/2"` AFF; `0` East bay).
  - **Dining (`3` on `#17`):** `O-1` North + `O-2, O-3` flanking South hutch (`4"` band `9-1/2"–13-1/2"` AFF; `0` on `Dining Subpanel` West wall).
  - **Bedroom (`3` on `#10`):** `B1, B2` North bedside (`4"` band) + `B3` South reusing existing baseboard opening horizontally on new `12/2` `#10` (`0` East bay / `0` West closet).
  - **Hallway (`1` on `#13 -> JB-BATH`):** `H1` horizontal **IN the unset `9-1/2"` hallway baseboard** (wood sealed) on open Bathroom wall `Face L`, wired `~16 ft YELLOW 12/2` straight up open studs to `JB-BATH` before Bathroom wall closes and before setting that baseboard, with 4 neutral electrician confirmations (`CEC 210.11(C)(3)/210.52(H)` `#10` fallback, `210.12(A)` AFCI, `LINE/LOAD` GFCI, `9-1/2"` baseboard box/plate fit).

- **`JB-BATH` (`5× 12/2`, `c12=10, egcs=5, clamps=0`):** `25.31 / 42.0 cu in` (`16.69 cu in` spare — **PASS**; `27.56 / 42.0` if `clamps=1`)
- **`JB-COMMON` (`3× 12/2`..`5× 12/2`):** `15.75..25.31 / 42.0 cu in` (**PASS**)
- **`JB-KIT-SOUTH` (`5× 12/2 + 2× 14/2`):** `34.44 / 42.0 cu in` (`7.56 cu in` spare — **PASS**)
- **`JB-KIT-WEST` (`2× 12/2 + 4× 14/2`):** `28.38 / 42.0 cu in` (`13.62 cu in` spare — **PASS**)

## 3. Skills Loaded (`read_file`)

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

## 4. How to Change This Plan (Plain Text Editor + Google Chrome Only)

1. Edit `plans/whole-unit-electrical/builder-en.html` and `builder-es.html` (or edit `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.html` + run `python3 tools/panel_view.py build`).
2. Print to PDF with plain Google Chrome:
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --print-to-pdf=plans/whole-unit-electrical/builder-en.pdf plans/whole-unit-electrical/builder-en.html`
