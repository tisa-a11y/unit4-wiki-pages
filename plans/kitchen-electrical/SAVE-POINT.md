# Kitchen electrical plan: save point

Model revision `2026-12-06-ke-r10c2` (R10 correction 2). Branch `codex/kitchen-electrical-update-20261204`. Bead `unit4-d34.3`.

This file is the pick-up point. It says what the plan holds now, how to change it and how to rebuild it. The commit that carries this file is the save point; read `git log -3` for its id.

Status: staged for the owner's review. Not published, not released for site work. The owner decides on publishing.

## What is in the set

| Edition | Source of the print | PDF | Pages | sha256 (first 12) |
|---|---|---|---|---|
| Builder drawings, English | `builder-en.html` | `builder-en.pdf` | 26 | `0430c105332d` |
| Builder drawings, Spanish | `builder-es.html` | `builder-es.pdf` | 26 | `a1a987342f60` |
| Illustrated guide, English | `diy-en.html` | `diy-en.pdf` | 20 | `c12fb6759c5a` |
| Illustrated guide, Spanish | `diy-es.html` | `diy-es.pdf` | 20 | `e5595441c579` |

The onsite step-by-step guide is `index.html` (English, Spanish, Russian). Chrome stamps the build time into each PDF, so a rebuilt PDF has a new sha256 even when no page changed. Compare page counts and pages, not hashes.

Each of the four HTML files stands alone: its CSS and every drawing (SVG) are inside the file. It needs no other file from the repo to display or print. The only outside references are ordinary links (the other editions, the manuals, the two project documents). There are no exceptions.

## Locked (accepted by the owner)

| Item | What the sheets print | Ledger row |
|---|---|---|
| Entry light controls | Two LED dimmers in one 2-gang old-work box at the kitchen entry. Gang 1: main ceiling light. Gang 2: the two sink pendants. Box fill by the project checker: 24.0 cubic in. required for three 14/2 cables, two dimmers, grounds and internal clamps. | `RUL-20261206-24` (owner, 2026-12-06 16:33 PT) |
| Under-cabinet lighting | None. No whip, feed, switch leg or junction-box branch for it is in this plan. | `RUL-20261206-25` (owner, 2026-12-06 16:34 PT) |
| Cable type | Romex throughout: yellow 12/2 on the 20 A circuits, white 14/2 on the 15 A circuits. | `RUL-20261204-31` |

## Open (drawn to the recommendation, not yet accepted)

Each prints once on the "Open items and locked decisions" sheet and again where it applies, as "OPEN: recommended ...; not yet accepted". The figures are drawn to the recommendation and say so in their caption.

| Key in `builder.js` | Item | Recommendation printed | Where it also prints |
|---|---|---|---|
| `range` | #7 range ignition outlet | A dual-function breaker at the Dining Subpanel and a plain tamper-resistant outlet behind the range | Builder: panel, connections, dedicated-endpoint sheets. Guide: step 12 |
| `outletheight` | Counter outlet height | Every counter outlet centre 44 in. above the finished floor | Builder: east, south, west sheets. Guide: step 2 |
| `pendants` | Sink pendant centres | The two pendants centred on the sink, 12 in. each side of its centre line | Builder: north sheet. Guide: step 6 |
| `hoodfeed` | Hood supply box position | Set the hood supply box by the printed tape rule, with the hood hung | Builder: west sheet. Guide: step 5 |
| `hoodbox` | Painted box above the hood | A painted box above the hood in the ceiling colour, built after the tile | Builder: west sheet. Guide: step 5 |
| `southroute` | South wall cable route | Keep the overhead route through the attic junction box | Builder: south sheet. Guide: step 4 |

When the owner accepts one: move its text from `openItems` to `acceptedItems` in `builder.js` with the ledger row as `cite`, remove its key from the `openFor` list in `teaching.js` and from the sheet that calls `openItem(l,'<key>')`, and change the count in the lead sentence of `openSheet` in `details.js`. Then rebuild.

## How to change this plan

The rule: **the plan data and the generator files are the source. The HTML, the PDFs and one block of `index.html` are generated from them.** Change the source, run the generator, rebuild the PDFs.

### Which file to edit

| To change | Edit | Notes |
|---|---|---|
| A number: a device station or height, a wall length, a cabinet edge, a route length, a breaker size | `content/data/kitchen-electrical-plan-data.json` | Devices: `kitchen_devices` (`station_in`, `aff_in`). Walls and cabinets: `room_geometry_in.walls`. Routes: `planned_wire_routes` (`cut_length_ft`, `breaker_amps`, `wire_gauge_awg`, `jacket_color`). Where the private `project-candidate/` folder is present, make the same change in `project-candidate/kitchen/kitchen-electrical-plan-data.json`. |
| A sentence on a builder wall sheet | `plans/kitchen-electrical/builder.js` | `wallNotes`, `guarded`, `sourceLine`, `openItems`, `acceptedItems`. |
| A sentence on the other builder sheets (panel, junction boxes, routes, connections, release checks, fishing) | `plans/kitchen-electrical/details.js` | Inside `pages()`. |
| A sentence on a wiring sheet | `plans/kitchen-electrical/wiring.js` | The `types` list: `title`, `act`, `method`, `tip`, `check`. |
| A step of the illustrated guide or the onsite guide | `plans/kitchen-electrical/teaching.js` | The `units` list. One list feeds both. |
| A label on an elevation or the floor plan | `plans/kitchen-electrical/artwork.js` | `elevationSheet`, `keyplan`, `devNames`. |
| A label on a route trace, the junction-box map or the fishing figure | `plans/kitchen-electrical/details.js` | `trace`, `jboxMap`, `fishDiagram`. |
| A label on a wiring figure | `plans/kitchen-electrical/wiring.js` | `diagram`, `legend`. |
| An open item or a locked item | `plans/kitchen-electrical/builder.js` | `openItems`, `acceptedItems`. See the section above. |
| Type size, spacing, colours, page margins | `plans/kitchen-electrical/editions.css` | The generator copies this file into each HTML. Page size and margins are the `@page` line. |

**Spanish text** lives beside the English in the same files. Text is written as a group of three in the order English, Spanish, Russian, for example `['Counter outlet height','Altura de contactos de cubierta','Высота розеток столешницы']` or `a('Marking schedule','Tabla de trazos','Таблица разметки')`. Change the second entry for Spanish. Keep all three in step.

**Generated, do not edit as the source:** `builder-en.html`, `builder-es.html`, `diy-en.html`, `diy-es.html`, the four PDFs, the `<script id="ke-issued">` block inside `plans/kitchen-electrical/index.html`, and the `cold_start_playbook` block in both plan-data files.

### Rebuild, step by step

Run from the repo root.

1. Only if step text changed in `teaching.js`, `details.js` or `wiring.js` (needs Node):
   `node tools/sync_kitchen_electrical_playbook.cjs`
2. Regenerate the four HTML files and the onsite snapshot (needs Node):
   `node plans/kitchen-electrical/render-editions.cjs`
3. Rebuild the four PDFs. Any one of these routes gives the same 26, 26, 20 and 20 pages:
   - **Chrome and Python, no packages:** `python3 tools/build_kitchen_electrical_pdfs.py`
   - **Chrome only, one file at a time:**
     `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --print-to-pdf=plans/kitchen-electrical/builder-en.pdf plans/kitchen-electrical/builder-en.html`
     and the same line for `builder-es`, `diy-en` and `diy-es`.
   - **By hand:** open the HTML in Chrome, File > Print, Destination "Save as PDF", Paper size Letter, Margins Default, "Headers and footers" off, "Background graphics" on.
   - **With Playwright installed (optional):** `python3 tools/build_kitchen_electrical_pdfs.py --playwright`. Add `--check-figures` to measure every figure: smallest text, a line through a label, text outside the drawing, overlapping labels, equal x and y scale.

Routes proven on 2026-12-06 with Chrome 158: the Playwright route and the Chrome-only command line gave the same page count for all four files (26, 26, 20, 20) and the same characters on every page.

### Hand edits

A direct edit to a generated HTML file is allowed for a quick correction, for example a typo. The next generator run rebuilds that HTML from the source and drops the edit. So every hand edit must be listed under "Hand edits not yet in the data" at the bottom of this file until someone carries it into the source file named in the table above.

Two files are never hand-edited:
- the repo's root `index.html` (repo rule 1; it is compiled by `tools/build.py`);
- the `<script id="ke-issued">` block in `plans/kitchen-electrical/index.html` (the generator writes it).

### Rules the sheets must keep

- No prices with a currency symbol, no crew or vendor names, no shift dates, no old panel code (write "Dining Subpanel"), no task ids on anything a reader of the wiki gets. `tests/test_kitchen_electrical_public_airlock.py` checks this for the kitchen electrical files.
- Permit and inspection wording stays exactly as printed. It changes only on the owner's word.
- Drawings are HTML and SVG written by hand in the generator files. No generated pictures.
- Elevations are face-on from inside the room, one trade, equal x and y scale. Smallest printed text 8 pt.
- Every route strip and step prints the cable jacket colour (yellow 12/2, white 14/2).
- Every elevation carries its source line: model or tape, and the date of the tape.

## Checks last run (2026-12-06, on the committed files)

| Check | Result |
|---|---|
| `python3 tools/fast_preflight.py` | ok, 33 scripts |
| `python3 -m unittest tests/test_kitchen_electrical_public_airlock.py` | 7 tests pass: no crew first name in the thirteen kitchen electrical consumers or the shell consumers, each fails closed when a name is injected or a file is missing; jacket-colour badge on every route in all four editions and on the onsite route strip |
| `python3 tools/build_kitchen_electrical_pdfs.py --check-figures` | pass, 0 figures with a finding. 66 figures. Smallest figure text 8.56 pt (builder), 8.44 pt (guide). Smallest page text 8 pt. No struck label, no text outside a drawing, no overlap, x and y scale equal |
| `python3 -m unittest tests/test_unit4_browser_e2e.py` | 7 of 8 pass. The one failure is the bathroom-electrical "42.0 cu in" assertion, which fails the same way before this work and is outside this plan |
| `python3 -m unittest tests/test_interactive_plan_readability.py` | kitchen electrical: 0 findings. The test still fails on attic-hatch (28) and kitchen-west-ks (20), the same counts as before this work |
| `tests/test_unit4_feature_health.py`, `test_editorial_dom.py`, `test_usability_editorial.py`, `test_completeness_crew_date_scope.py` | pass (8 live-service tests skipped by design) |
| `tests/test_fast_preflight.py` | 1 error in the K-S4 live-refresh test, which reads only `plans/kitchen-west-ks4/` files this work did not touch |
| Every page of `builder-en.pdf` (26) and `diy-en.pdf` (20) rendered to PNG and looked at; Spanish pages with changed figures looked at | no struck label, no unlabelled object found |
| Not run | `tools/pre_push_gate.py`, `tools/usability_gate.py`, live-service checks, a phone-width look at the onsite page beyond the e2e test, any site measurement |

## Known gaps (recorded, not fixed here)

- Blank area: builder west sheet ends on a third page that is about 85% blank (page 8); the guide's step 12 ends on a page about 70% blank (page 17); junction-box, circuit 9 and several text sheets leave the lower half blank. The north elevation is mostly empty wall because it has one device.
- Every wall length and fixed-object position is from the Magicplan model, not a dated tape. The field cross-check figures on record have no date or method. The sheets say so; a taped set of wall lengths would replace the source lines.
- The governing electrical SPEC on the project share (`electrical/SPEC.md`, lines 28, 53 and 130) still describes a 3-gang entry switch and an under-cabinet light. This work did not change it. Repo rule 4 puts the SPEC first for construction facts, so the SPEC needs the two owner rulings (`RUL-20261206-24`, `RUL-20261206-25`) written into it before this plan is published.
- The live project model is still R9. Promotion of the model keys and the refresh are separate steps (see `project-candidate/RELEASE-MAP.md`).
- The live project's `site_state` and `status_sync` text still carries crew first names (12 lines) and the public model still carries five task ids that predate this work (lines 125, 175, 3811, 3847, 3858). The names are reworded in the public model on this branch; a refresh from the live project would bring them back and fail the new test until the projection rewords them.
- The private candidate (`project-candidate/`) still holds crew names and task ids. It is not a wiki consumer. It is tracked only on the local working branch `codex/kitchen-electrical-update-20261204` and must not go to a public remote as it stands. The local branch `codex/kitchen-electrical-save-point-public-20261206` carries the same commits without that folder; everything in this file works from it, and `tools/sync_kitchen_electrical_playbook.cjs` skips the private file when it is absent.
- The older R9 workspace script loaded by the onsite page (`kitchen-electrical-renderer.js`) still says "3-Gang Switch" in its hidden layout-comparison pane. Other plans (whole-unit electrical, dining subpanel, kitchen floor plan, cabinet schedule) still describe three entry switches and an under-cabinet light.
- The onsite page keeps its compact elevations; only the print editions use the page-width elevation.
- Guide step 13 highlights the east wall only. The fishing figure's studs and plate are not labelled. Route trace mini-plans carry no wall names.
- The kitchen Wago estimate in the takeoff was adjusted by arithmetic for the smaller entry box only, and `ceiling_light_boxes: 4` in the takeoff was not reviewed; an electrician's count has not replaced either.

## Hand edits not yet in the data

None.
