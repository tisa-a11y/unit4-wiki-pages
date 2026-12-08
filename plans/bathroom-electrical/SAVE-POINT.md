# SAVE POINT · Unit 4 Bathroom Electrical Builder Plan & Interactive Plan (`#13` + Hallway Baseboard `H1` -> `JB-BATH`)

- **Date (`date -u`):** `2026-12-08T07:45:00Z` (`2026-12-07` PT · Staged `Rev R5 / R12 Sync` incl. `[RUL-20261207-48]`)
- **Branch:** `feat/electrical-two-counters-no-smoke-lv-20261207` (staged git-first save point; `0` merge to `main`; owner decides publication `[RUL-20261206-11, RUL-20261207-39]`)
- **Commit:** `git log -1 --format=%h -- plans/bathroom-electrical/SAVE-POINT.md`
- **Plan Types (`[RUL-20261207-47]`):** **Builder Plan** (`builder-en.html`, `builder-es.html` -> `builder-en.pdf`, `builder-es.pdf`, synced with `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.{html,pdf}` and `wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.pdf`) and **Interactive Plan** (`index.html`, `bathroom-electrical-app.js` hydrated from `content/data/bathroom-plan-data.json`).

## 1. Files & Hashes

| Artifact | Path | Pages | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/bathroom-electrical/builder-en.html` (`== documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.html`) | 4 sheets (`BE-01..BE-04`) | `ed9b7f757f8792d664f0422da54b9a16144f316933c0975886535984064e9b4d` |
| Builder Plan HTML (ES) | `plans/bathroom-electrical/builder-es.html` (`== documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES.html`) | 4 sheets (`BE-01..BE-04`) | `9f1e10ff3ff1c5fb9a266b92a611201c2981f99ccb64fdf916b1ae20884be5cc` |
| Builder Plan PDF (EN) | `plans/bathroom-electrical/builder-en.pdf` (`== documents/bathroom/..._EN.pdf == wiki-pdfs/..._EN.pdf`) | 4 | `17bca3fcc2517b79afae5b97aba288f3027c80fea6789ee05bd3d049d74be38e` |
| Builder Plan PDF (ES) | `plans/bathroom-electrical/builder-es.pdf` (`== documents/bathroom/..._ES.pdf == wiki-pdfs/..._ES.pdf`) | 4 | `864d6e1bc59e87c7dad029b3e41f96491089a4004b386b191fee84cd02134472` |
| Interactive Plan App | `plans/bathroom-electrical/bathroom-electrical-app.js` | 4 steps | `69961889525835ce55b2174560de2fae8b575cff2f5e24550c5395411388d59b` |
| Canonical Bathroom JSON Seed | `content/data/bathroom-plan-data.json` | — | `3fdcbd6143d46d20e38b0c1d1aab5a938dc8dc5d38a2fd674d6098358413bcb6` |

## 2. Locked (Printed as Accepted)

| Ruling / Fact | Source |
|---|---|
| Bathroom circuit `#13` (`20A` `YELLOW 12/2`, `Dining Subpanel` Space `#13`, `Eaton BR120`) carries `7` Bathroom devices (`V1`, `T1`, `BSW` 2-gang ON/OFF switches, `BLT`, `B20-R`, `B20-L`, `BFAN` on `V1 LOAD`) plus **1 Hallway horizontal baseboard outlet `H1`** on the hallway side (`Face L`) of the still-open Bathroom wall running straight up to attic `JB-BATH`. | `RUL-20261207-36`, `RUL-20261207-38`, `RUL-20261207-48`, `bathroom/SPEC.md`, `hallway/SPEC.md`, `electrical/SPEC.md` |
| **Hallway `H1` Baseboard Placement & Sequencing Gate (`[RUL-20261207-48]`):** Because that hallway baseboard has not been set yet, mount horizontal box `H1` **IN the `9-1/2"` hallway baseboard** (wood sealed; supersedes placing `H1` in the `4"` band above baseboard) on Hallway `Face L` and pull `~16 ft` `YELLOW 12/2` straight up through open studs to attic `JB-BATH` **BEFORE** closing the Bathroom wall and **BEFORE** setting that hallway baseboard. | `RUL-20261207-36`, `RUL-20261207-38`, `RUL-20261207-48` |
| **`JB-BATH` `CEC 314.16` Box-Fill Receipt:** `4-11/16" × 2-1/8"` deep steel square box (`42.0 cu in`), `5× 12/2` cables (`#13` home-run + `V1` + `T1` + `BSW` + `H1`), external NM clamps (`clamps=0`), `10× #12` insulated conductors (`22.50 cu in`) + `5` EGCs (`1× 2.25 + 4× 0.5625 = 2.81 cu in`) = **`25.31 / 42.0 cu in` (`60.3%`, `16.69 cu in` spare — PASS)** via `4× Wago 221-415` (`1` Hot, `1` Neutral, `2` Ground linked by `6"` `#12` bare/green jumper). *(Even with `clamps=1`: `27.56 / 42.0 cu in` PASS.)* | `cec_box_fill_and_clearance_check.py box-fill --box-cu-in 42.0 --c12 10 --egcs 5 --largest-egc-awg 12` |
| **ON/OFF Switches Only in `BSW`:** Gang 1 = non-dimming Title 24 §160.5(a) manual-ON vacancy ON/OFF switch (`Lutron MS-VPS2H` -> `BLT`); Gang 2 = plain single-pole Decora ON/OFF paddle switch (`B20-R`, `B20-L`). Zero dimmers in Bathroom. | `bathroom/SPEC.md` |
| **Site Reference Photos:** Every site reference photo uses `object-fit: contain` (zero `object-fit: cover` cropping). | Owner direction `2026-12-07 22:37 PT` |

## 3. Open Items & Four Neutral Electrician Confirmations Printed on Sheet

1. **OPEN — Hallway `H1` Exact Horizontal Tape Station (`____"`):** Write-in blank `____"` in the unset `9-1/2"` hallway baseboard on Hallway `Face L` printed on `BE-04` until field tape markout confirms stud bay.
2. **Neutral Electrician Confirmation 1 (`CEC 210.11(C)(3)` vs `CEC 210.52(H)`):** Confirm shared Bathroom `#13` branch feeding Hallway `H1`; **if the electrician or inspector refuses `H1` on `#13`, re-feed `H1`'s `12/2` whip in the attic from shared room-outlet circuit `#10` (`JB-COMMON`) — NEVER omit or drop `H1` (`[RUL-20261207-38]`).**
3. **Neutral Electrician Confirmation 2 (`CEC 210.12(A)` AFCI Check):** Adding a Hallway receptacle to Space `#13` triggers AFCI review (`Eaton BR120` vs `Eaton BRN120AFCS` / dual-function AFCI/GFCI breaker).
4. **Neutral Electrician Confirmation 3 (`LINE` vs `LOAD` GFCI Tie-In):** Confirm whether `H1` splices on `JB-BATH` `LINE` (with a `20A` TR duplex or local GFCI at `H1`) or downstream of GFCI protection.
5. **Neutral Electrician Confirmation 4 (`9-1/2"` Baseboard Fit `[RUL-20261207-48]`):** Electrician confirms the box and horizontal faceplate fit the `9-1/2"` baseboard profile.
6. **OPEN — Bathroom `T1` Cover-Plate Trim Clearance (`builder-drawings` `2026-12-07-r6` §3.12):** At `13"` AFF vertical center, a standard `4-1/2" × 2-3/4"` cover plate's bottom edge sits at `10-3/4"` AFF (`1/16"` above the `10-11/16"` lower wainscot bead top); printed on `BE-03` as `OPEN: recommended raising T1 above 13" AFF or setting T1 horizontal centered in Bay 3; not yet accepted`.

## 4. Skills Loaded (`read_file`) & Verification Receipts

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

1. Edit `plans/bathroom-electrical/builder-en.html` and `plans/bathroom-electrical/builder-es.html` (and copy to `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.html`). Each HTML file is 100% self-contained with inline SVGs and embedded photos.
2. Rebuild each 4-page PDF with plain Google Chrome (zero extra build tools required):
   ```sh
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/bathroom-electrical/builder-en.pdf plans/bathroom-electrical/builder-en.html
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/bathroom-electrical/builder-es.pdf plans/bathroom-electrical/builder-es.html
   ```
   Copy `builder-en.pdf` -> `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf` and `wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf` (same for `ES`).
3. For Interactive Plan updates, edit `plans/bathroom-electrical/bathroom-electrical-app.js` and `content/data/bathroom-plan-data.json`, then run `node --check plans/bathroom-electrical/bathroom-electrical-app.js` and `python3 tools/check_interactive_plan_completeness.py --plan-dir plans/bathroom-electrical --seed-json content/data/bathroom-plan-data.json --require-5slot --require-status-sync --require-live-refresh --forbid-crew-and-dates --forbid-bulk-master-plans --require-inline-wire-specs`.
