# SAVE POINT · Unit 4 Bathroom Electrical Builder Plan & Interactive Plan (`#13` Bathroom Only -> `JB-BATH`, Stage 2)

- **Date (`date -u`):** `2026-12-10T05:08:20Z` (`2026-12-09` PT · Staged `Rev R6` = sync to Whole-unit electrical plan `R13`)
- **Branch:** `root/whole-unit-electrical-r13` (staged git-first save point; `0` merge to `main`; owner decides publication)
- **Commit:** `git log -1 --format=%h -- plans/bathroom-electrical/SAVE-POINT.md`
- **Plan Types:** **Builder Plan** (`builder-en.html`, `builder-es.html` -> `builder-en.pdf`, `builder-es.pdf`, synced with `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.{html,pdf}` and `wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.pdf`) and **Interactive Plan** (`index.html`, `bathroom-electrical-app.js` hydrated from `content/data/bathroom-plan-data.json`).
- **Governing source:** `1231 11th Avenue Unit 4/electrical/SPEC.md` (circuit schedule row `13`, `JB-BATH`, Stage 2). It wins over `bathroom/SPEC.md` and `hallway/SPEC.md`, which still show `H1` on `#13` (stale; owners of those SPECs to update).

## 0. What Changed in R6 (EN only)

1. **Hallway outlet `H1` removed from this plan.** `H1` is now on circuit `12` (Dining 3 + `H1`, to `JB-COMMON`), on the hallway wall opposite the bathroom. The bathroom-wall `H1` spot is withdrawn. `BE-04` carries one line: the hallway outlet is in the Whole-unit electrical plan `R13`. Removed: `BE-01` `H1` drop + pill, grab-list row `07`, `BE-04` `H1` box/base/leader + three pills, `H1` sequencing gate, the four electrician confirmations about `H1` on `#13`, `H1` in the open-wall gate and photo check. Interactive Plan: `H1` device, both `H1` SVG routes, step-4 `H1` grab row and actions (`e4c`, `e4d`), handbook item 5, hold-strip clause, materials row, in EN/ES/RU.
2. **Stage 2 (now):** bathroom runs (`BSW`, `V1` LINE, `T1` LINE) go up to `JB-BATH`, capped and labelled; nothing connects to the subpanel now. **Later:** one `12/2` from `JB-BATH` to `JB-CONDUIT-A` above the Dining Subpanel, then THHN down conduit A to breaker `13` (crew text says "later"). `BE-01` route redrawn as a dashed later run to a "Later: JB-CONDUIT-A · Above Dining Subpanel" box.
3. **`JB-BATH` box fill recomputed** for `4× 12/2` (see §2). Wagos at `JB-BATH` `4× 221-415 + #12 jumper` -> `3× 221-415` (later). Grab list `7× 415` -> `6× 415`; cable `~175 ft` -> `~160 ft` (the `~45 ft` allowance is now the later run to `JB-CONDUIT-A`); `8 devices` -> `7 Bath Devices`.
4. **Stale numbering:** "Spare #19" / "SPARE #19 READY" removed from `T1` (tag now `T1 BIDET 12/2`). Printed decimals `15.5` / `42.0` cu in -> `15-1/2` / `42`. Final `#13` test marked "later, once connected". Revision label `R5` -> `R6` on all sheets.
5. Interactive Plan: handbook item 5 is now "JB-BATH Box Fill" (`4× 12/2 = 22-1/2 / 42.0 cu in`, `3× Wago 221-415` later); step 4 keeps `3` checkable actions (old `e4b` split into `e4b` + `e4e`).

## 1. Files & Hashes

| Artifact | Path | Pages | SHA-256 |
|---|---|---|---|
| Builder Plan HTML (EN) | `plans/bathroom-electrical/builder-en.html` (`documents/bathroom/..._EN.html` = same bytes plus the `2` AI-helper/pin-dragger `<link>` + `2` `<script>` lines, as before) | 4 sheets (`BE-01..BE-04`) | `e4f330e91c0805d457bd4e05cda21e2f72916a86ee8ff6bdd203906480b487df` (documents copy `95468af896020713ed68b68378b757a7ef637be9e6693696f7e843be0bbae44d`) |
| Builder Plan HTML (ES) | `plans/bathroom-electrical/builder-es.html` (`== documents/bathroom/..._ES.html`) | 4 sheets | `9f1e10ff3ff1c5fb9a266b92a611201c2981f99ccb64fdf916b1ae20884be5cc` (**still R5; Spanish follows at the owner's publish go**) |
| Builder Plan PDF (EN) | `plans/bathroom-electrical/builder-en.pdf` (`== documents/bathroom/..._EN.pdf == wiki-pdfs/..._EN.pdf`) | 4 | `3508c12ada116ebdc74a73f6d2576c0c9ff207389a842c83b20cde55021c6481 (fix pass 2)` |
| Builder Plan PDF (ES) | `plans/bathroom-electrical/builder-es.pdf` (`== documents/bathroom/..._ES.pdf == wiki-pdfs/..._ES.pdf`) | 4 | `864d6e1bc59e87c7dad029b3e41f96491089a4004b386b191fee84cd02134472` (**still R5; Spanish follows at the owner's publish go**) |
| Interactive Plan App | `plans/bathroom-electrical/bathroom-electrical-app.js` | 4 steps | `4ef39b49ce4bf5498fe343b60f57bb1acde6287adf5d68b935fa554045fe1a50 (fix pass 2)` |
| Canonical Bathroom JSON Seed | `content/data/bathroom-plan-data.json` (not edited by R6; the app does not read `H1` from it) | — | `1f6b3525a4a7a1220382af2c198dfd55e51ad6493a5f011089eecc98838e91a7` at time of writing |

## 2. Locked (Printed as Accepted)

| Fact | Source |
|---|---|
| Circuit `13` BATH: `20A` `12/2`, `BR120` breaker + GFCI outlets at the wall. Feeds bathroom devices only: `V1` (`48"` above the floor, West), `T1` (`13"`, East, own pre-tile `12/2` leg), `BSW` (2-gang, `48"`, South entry East pier; gang 1 vacancy ON/OFF for `BLT`, gang 2 ON/OFF for the `B20` sconces; zero dimmers), `B20-L`/`B20-R` at `65"`, `BLT` ceiling light, `BFAN` on `V1 LOAD`. | `electrical/SPEC.md` schedule row `13` |
| `H1` is on circuit `12` (Dining 3 + `H1`, `JB-COMMON`), hallway wall opposite the bathroom; not in this plan. | `electrical/SPEC.md` schedule row `12` + `H1` row |
| Stage 2 now: runs capped and labelled in `JB-BATH`; nothing connects to the subpanel. Later: Romex `JB-BATH` -> `JB-CONDUIT-A` above the panel, THHN down conduit A to breaker `13`. | `electrical/SPEC.md` |
| **`JB-BATH` `CEC 314.16` box-fill receipt:** metal `4-11/16" × 2-1/8"` square, `42.0 cu in`, bonded with ground pigtail. `4× 12/2` (`BSW`, `V1`, `T1`, later feed to `JB-CONDUIT-A`) = `8× #12` (`18.0`) + `4` EGCs (`2.25`, one allowance up to four; box-bond pigtail not counted) + clamp allowance (`2.25`) = **`22-1/2 of 42 cu in` PASS (`19-1/2` spare)**; with external clamps only `20-1/4`. Make-up when connected later: `3× Wago 221-415` (`4` blacks, `4` whites, `4` cable grounds + `1` pigtail). The SPEC's `27.6` is the old five-cable count (`27-9/16`). | `trade-electrical/scripts/cec_box_fill_and_clearance_check.py box-fill --c12 8 --egcs 4 --largest-egc-awg 12 --clamps 1 --box-vol 42.0` -> `22.5`, passes |
| ON/OFF switches only in `BSW` (Lutron `MS-VPS2H` vacancy -> `BLT`; plain Decora ON/OFF -> `B20-R`, `B20-L`). Zero dimmers. | `electrical/SPEC.md`, `bathroom/SPEC.md` |
| Site reference photos use `object-fit: contain`. | Owner direction `2026-12-07 22:37 PT` |

## 3. Open Items

1. **OPEN — `T1` cover-plate trim clearance:** at `13"` vertical center a standard `4-1/2" × 2-3/4"` plate's bottom edge sits at `10-3/4"` (`1/16"` above the `10-11/16"` lower wainscot bead). Printed on `BE-03` as `OPEN: recommended raising T1 above 13" or setting T1 horizontal centered in Bay 3; not yet accepted`.
2. **OPEN — Spanish builder (`builder-es.html/.pdf` and ES copies) still R5 with `H1`:** Spanish follows at the owner's publish go.
3. **Stale elsewhere (not in this plan's files):** `bathroom/SPEC.md` and `hallway/SPEC.md` still put `H1` on `#13` (`5× 12/2 = 25.31`); `content/data/bathroom-plan-data.json` still says "Spare #19" for `T1` in several text fields (not rendered by this app).
4. **Pre-existing, not changed:** sconce boxes printed as `4"×1-1/2"` metal octagon; `check_print_sheets.py` style findings (arrows, `=` chains, `!`, all-caps runs) predate R6.

## 4. Skills Loaded & Verification Receipts (R6)

- `plan-producer`, `unit4-plan-producer`, `builder-drawings`, `trade-electrical`, `unit4-electrical-specialist`, `verification-before-completion` (all from `/Users/tisavo/Agent-Skills/skills/`), plus the electrical specialist pack `b2637646c57d`.
- `node --check` app: pass. `check_interactive_plan_completeness.py` (§5 step 3 command): PASS, `0` warnings. `fast_preflight.py`: ok.
- `UNIT4_PUBLISH=1 python3 -m unittest tests.test_unit4_feature_health tests.test_interactive_plan_readability tests.test_sidebar_and_mobile_plan_declutter`: `22` run, OK, `8` skipped (live-endpoint and SMB checks gated by `UNIT4_LIVE_HEALTH` / `UNIT4_SMB_CHECK`).
- `test_unit4_browser_e2e` bathroom test: step-1 `"42.0 cu in"` and step-4 `"Title 24"` / `"West hinges"` assertions fail; those strings are not in the visible step text at `HEAD` either (known failure on `main`).
- `check_print_sheets.py builder-en.html`: `158` -> `137` findings; `0` new finding types (the `3` "new" lines are the R5 -> R6 footer text of an existing repeated-footer finding).
- PDF `4` pages, each rendered to PNG at `1600` px and read back (no `H1`, fill line correct, nothing clipped).

## 5. How to Change This Plan (Plain Text Editor + Google Chrome Only)

1. Edit `plans/bathroom-electrical/builder-en.html` and `plans/bathroom-electrical/builder-es.html`, then copy to `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.html` keeping the `2` AI-helper/pin-dragger `<link>` lines before `</head>` and `2` `<script>` lines before `</body>`. Each HTML file is self-contained with inline SVGs and embedded photos.
2. Rebuild each 4-page PDF with plain Google Chrome (zero extra build tools required):
   ```sh
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/bathroom-electrical/builder-en.pdf plans/bathroom-electrical/builder-en.html
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=plans/bathroom-electrical/builder-es.pdf plans/bathroom-electrical/builder-es.html
   ```
   Copy `builder-en.pdf` -> `documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf` and `wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf` (same for `ES`).
3. For Interactive Plan updates, edit `plans/bathroom-electrical/bathroom-electrical-app.js` and `content/data/bathroom-plan-data.json`, then run `node --check plans/bathroom-electrical/bathroom-electrical-app.js` and `python3 tools/check_interactive_plan_completeness.py --plan-dir plans/bathroom-electrical --seed-json content/data/bathroom-plan-data.json --require-5slot --require-status-sync --require-live-refresh --forbid-crew-and-dates --forbid-bulk-master-plans --require-inline-wire-specs`.

## 6. Fix pass 2 (10 Dec 2026, R13 fix pass 2)
- BE-01 to BE-04 print "Issued for review · 10 Dec 2026"; BE-04 "Final QC" gone. BE-01 JB-BATH text gives the drawn modeled spot (48″E × 34″S, set on site); the grab list has no purchasing status column, no store SKUs; footers drop "Zero Pricing". BE-03 draws both T1 plate options in a close-up (A horizontal at 13″, 15/16″ clear; B vertical at 14″, 1 1/16″ clear) and no longer fixes T1 vertical.
- Interactive app (English only): plastic round sconce boxes (15-1/2 cu in or more), no strip lengths, ~112 ft now + ~32 ft later. ES and RU strings untouched and now stale on those points.
- English HTML hash: `43e2079576e18565…`; PDF hash above (4 pages, same bytes in `documents/bathroom` and `wiki-pdfs`). `check_print_sheets.py`: 128 findings (was 138).
