# Kitchen Electrical Plan — SAVE-POINT (`Rev R14.2`, 2026-12-10)

## Status
- **State**: Published-ready (`EN` + `ES` full plans, coverless standalone Parts `0..8`, Interactive Plan `EN`/`ES` parity, and wiki JSON/DOM catalogs synced on linear branch `feat/kitchen-electrical-r14-2-20261210` directly on top of `origin/main` `75f41eb`).
- **Owner rulings applied (`2026-12-10`)**:
  1. **Corner-stud drilling section excised everywhere** (moved to standalone Corner-Stud Drilling Manual): removed `Drill the SE corner` (`guided.js`), `go3-corner` sheet & `CORNER_STEPS` (`goes.js`), and `3.2 Through the corner` / `Can the corner be drilled?` gate (`interactive.js`).
  2. **Part 3: Sink Wall visual-manual overhaul**: minimal-word visual manual showing rear cover-wall cavity stapling to the **back** of the new `3 1/2"` wood studs (`0` holes, off dead sheet-metal flues, `~20"` pipe identified first, cavity fire-blocked top & bottom), solid-stud hole sizing chart (`1` cable `3/4"`, `2` cables `7/8"–1"`, `3` cables max `1"`), **compact impact driver** (or right-angle drill) + **`1/4"` hex stubby auger bits** (`4 1/2"–6"`) vs `7/16"` fat shanks & flat spade bits, hammer-on pronged `1/16"` steel nail plates, and top-plate/fireblock caulk rule (sideways stud holes stay uncaulked).
  3. **Real Unit 4 camera site photos, OEM hardware photos & wayfinding**: self-contained `photos.js` embeds real Unit 4 Sink Wall (`6104`) and Range Wall framing photos with callouts, OEM/tool photos (compact impact driver, flat spade bit exclusion, caulk gun, Wago `221` lever connector, `20 A` TR GFCI, Southwire wall/ceiling boxes, InSinkErator air-switch kit), and job-order progress strips across Guided Parts `0..8`.
  4. **Subpanel & Parts 1/2/4/5/7/8 rules preserved**: `Part 1: Subpanel (Electrician Only)` (crew skips Part 1 and leaves `36"` coils), side-knockout Romex exits with snap-on plastic connectors, bottom reserved for `80 A` feeder conduit (on hold), `44"` straight Part 2 run, `14/2` vs `12/2` + empty future `240 V` conduit on Part 4, metal attic light box (`size TBD`) + `4` ceiling light boxes (`1` main + `2` south flush mounts + `87"` sink pendant) on Part 5, and obsolete Dec 8 `#keUpdateLine` hidden.

## Primary Edition Hashes & Page Counts
| Edition | Pages | Bytes | SHA-256 (first 16) |
|---|---:|---:|---|
| `diy-en.pdf` | 24 | 839,543 | `15b4fe4c9dde67b6` |
| `diy-es.pdf` | 24 | 837,154 | `d69501a9c11003c5` |
| `builder-en.pdf` | 23 | 339,347 | `e96fa0bc07fd8df1` |
| `builder-es.pdf` | 23 | 341,463 | `b033a8aba1ee3453` |
| `packets/g-3-en.pdf` | 4 | 278,404 | `ac380e38ba214b11` |
| `packets/g-3-es.pdf` | 4 | 278,702 | `229365edb7acd6c1` |
| `packets/k-3-en.pdf` | 3 | 89,105 | `b3b6e9f6d6f248c5` |
| `packets/k-3-es.pdf` | 3 | 90,258 | `c29a408785187130` |
| `index.html` | 1 | 60,332 | `40ed788786d9f432` |

## 390×844 Mobile Page-Usefulness Audit (Verified in Chromium)
- **Horizontal overflow (`scrollWidth - innerWidth`)**: `0 px` across all `9` Interactive parts (`EN` & `ES`) and all `9` standalone Guided packets (`g-0..8`).
- **Console / page errors**: `0`.
- **Interactive Plan (`390×844`, all `<details>` collapsed by default)**:
  - `Part 0 (Start)`: `2.05` screens · `157` words
  - `Part 1 (Subpanel · Electrician Only)`: `2.87–3.57` screens · `242–341` words
  - `Part 2 (Fridge Wall)`: `2.36–3.25` screens · `193–277` words
  - `Part 3 (South / Sink Wall)`: `3.1` = `4.07` screens (`362` words, 4 live box sliders + counter check + site photo drawer + 2 open owner cards); `3.2` = `3.37` screens (`353` words, `30"` route slider + live 1-stud hole checker + hardware & site photo drawers)
  - `Part 4 (West Range Wall)`: `2.53–3.47` screens · `189–303` words
  - `Part 5 (Kitchen Lights)`: `1.18` screens · `73` words (4 Guided section drawers)
  - `Part 6 (Before Closing Walls)`: `2.03` screens · `215` words
  - `Part 7 (Devices)`: `2.00` screens · `215` words
  - `Part 8 (Decisions & Supplies)`: `2.73` screens · `329` words

## Mechanical Checks Executed (`PASS`)
- `tools/check_print_sheets.py builder-en.html builder-es.html diy-en.html diy-es.html` -> `0 findings`
- `UNIT4_PUBLISH=1 tests.test_kitchen_electrical_public_airlock` -> `16/16 OK`
- `tests.test_kitchen_electrical_interactive.InteractiveChecksNodeTests` + `390×844` Chromium browser suite -> `OK`
- `tests.test_plan_packets` (`kitchen-electrical` EN+ES byte-for-byte + page count + airlock) -> `OK`
- `tools/fast_preflight.py` (`42` JS files) -> `ok: true`
- `tools/check_interactive_plan_completeness.py` -> `0 warnings`
- `tools/build.py --check` -> `index.html is up to date`

## 2026-12-10 · Rev R14.2 Full Visual Audit & Dual-Section Publish (`#electrical` + `#kitchen`)
- Fixed all Guided, Builder, and Interactive SVG label collisions, Sheet 9 `splitPicture` side-KO exit (bottom closed for 80 A feeder), Interactive Part 5 `lightsArt()` diagram + step cards, visible Sink/Range framing photos, sibling drag-handle labels, and `10 Dec 2026` / `10 dic 2026` issue dates across all 42 EN/ES PDFs.
- Published Interactive Plan R14.2, Full Guided Plan (24 pp) + Parts 0–8, Full Builder Plan (23 pp) + Parts 0–8, and standalone `Drilling Corner Studs for Romex Cables` Visual Field Manual (3 pp, EN/ES + HTML sources) at the top of both `#electrical` and `#kitchen` (`plansFirst: true`).
