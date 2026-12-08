# Unit 4 Crew Wiki & Interactive Plans — Changelog

Canonical release log for `https://tisa-a11y.github.io/unit4-wiki-pages/` (`tisa-a11y/unit4-wiki-pages`), Mac mini Live AI/Intake (`:8791`), and Mac mini Plan Edits (`:8444`).
Mirrored on SMB/Drive at `work-control/UNIT4-WIKI-CHANGELOG.md`. Companion feature & contract reference: `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`).

---

## 2026-12-08 — Kitchen electrical Builder Plan R14 third pass, English (staged, not published)
- **What:** a box placement table on every wall sheet (heights above the finished floor and the bare subfloor, distance from a named landmark, orientation, reason, fixed or set on site) for every box, including the entry dimmers, ceiling lights, lighting attic box, range cabinet box, hood box and future 240 V box; plastic snap-in cable connectors on the panel sheet and in the takeoff (10, or 12 with side-by-side knockouts); the airlock test checks Spanish editions only when `UNIT4_PUBLISH=1` (plan-producer section 1 rule 6).
- **What (corrections):** plain dimmers with no remote or hub, dimmer model open; fridge outlet in a regular flush box (Haier manual p. 8, 2 in back clearance); lighting is its own pass.
- **What (specialist pack check):** range outlet horizontal to fit the maker's 4 3/8 in zone; fridge duplex rule on its 20 A circuit; sink box, range cabinet box and circuit 6 run at 15 in; stapling, free-wire, guard-strip and roof-deck rules; corner drilling note; dimmer pairing and ganging; JA8 lamps; sink centre settled; range protection recommendation (a).
- **What (follow-up commit):** appliance and device models table (name, exact model, circuit, manual link from the Unit 4 manuals library) on the "Before the walls are closed" sheet; circuit 6 data wording says AFCI breaker.
- **Why:** owner decisions relayed by the coordinator, 2026-12-08; the airlock test failed on the R13 Spanish files kept by the English-first rule.
- **Bead:** unit4-3d4. **SHA:** the commit that contains this entry.

## 2026-12-08 — Kitchen electrical Builder Plan R14 second pass, English (staged, not published)
- **What:** plan data renumbered (kitchen 1 to 8, Rev R14); all counter outlets GFCI on LINE only, horizontal, set on site within limits; circuit 3 split (cable A in one 30 in row with 4 and 5; cable B bundled with 6 and 7 from the panel top, W1 to W2 level cut-over); no kitchen west or south attic box; circuit 8 straight up to a lighting box above the panel, split at the entry dimmers; fridge outlet at 78 in, 44 in; range cabinet box with protection left OPEN (GFCI outlet plus AFCI breaker, or AFCI/GFCI breaker); disposal left OPEN (option A or B); every new box plastic new-work, no metal-box bonding; foam pipe drawn; attic routing and fire-caulk notes; AFCI wording; cut lengths and takeoff updated. Builder English 26 pages, Guided English 18; Spanish left as at a92d311.
- **Why:** owner decisions relayed by the coordinator, 2026-12-08.
- **Bead:** unit4-3d4. **SHA:** the commit that contains this entry.

## 2026-12-08 — Kitchen electrical Builder Plan R14, English (staged, not published)
- **What:** panel renumbered on every sheet (kitchen 1 to 8, others 9 to 14, spares 15 to 20); two stages; one pendant on the sink center on circuit 8; lights switched from two places with three-way recommended and box sizes; hood box shown as installed with the duct-strip check; future 240 V range Romex and empty EMT; two spare EMT from the panel; circuits 11 to 14 run to a capped attic box; Decisions heading fixed; footer Rev R14; k13 check non-blocking fixes. Builder and Guided Plan English rebuilt (24 and 19 pages); Spanish left as at a92d311.
- **Why:** owner decisions relayed by root, 2026-12-08; Antigravity out of credit.
- **Bead:** unit4-3d4. **SHA:** the commit that contains this entry.

## 2026-12-06 — Whole-unit electrical packets: walk-in playbook note prints OPEN (staged, not published)
- **What:** the packet index (EN, ES) and `packets.json` no longer say the builder drawings replace the kitchen walk-in playbook or that it is marked superseded; they say it is not carried into a packet, with "OPEN: recommended the Kitchen electrical builder drawings replace it; not yet accepted". Index pages and packet E-3 ES (Spanish E-01 and E-06 now say Subtablero del Comedor) rebuilt.
- **Why:** PR 22 re-review finding 1; [RUL-20261206-26].
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Whole-unit electrical publish fixes: hero images, electrical checklist and roadmap (staged, not published)
- **What:** the two E-01 preview images on the electrical page are re-rendered from the fixed E-01 sheet (no crew name, Dining Subpanel, room outlets on 10 and 17, 18 a spare, re-feeds OPEN); the Spanish E-01 and E-06 drawings say "SUBTABLERO DEL COMEDOR" instead of "SUBTABLERO (20-ESP)" (master ES PDF rebuilt, 16 pages). The electrical checklist and the roadmap no longer call for empty tube or ENT on 10: boxes for the new room outlets on 10 and 17, 12/2 Romex fished later; the laundry 14 line prints height OPEN: 38 in on the schedule, 18 in reported. Hold and inspection words on those lines unchanged.
- **Why:** re-review of PR 19, findings 1 and 2 (publish scope); [RUL-20261206-21], [RUL-20261206-26].
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Kitchen electrical after the main merge: space 12 label and riser count (staged, not published)
- **What:** on the kitchen files taken from main, the 12 lines the `panel_view` check flags are corrected at the source: space 12 reads "smoke and CO alarms only" / "smoke/CO alarms" instead of the old alarm-circuit code (`details.js`, plan data notes and Sharpie tags; machine ids unchanged); the east-wall riser note and the attic exit label no longer print a home-run count (the count in the riser is not settled: spec line 12 still says 15 while #17 was added and two circuits leave low). `builder-en/es.html`, both builder PDFs (26 and 26 pages; page 11 text only) and the K-2 packet (page 2) regenerated by the kitchen SAVE-POINT route and the packet build. All other kitchen paths stay identical to main.
- **Why:** PR 19 finding 1; root decision to carry these lines in PR 19; electrical/SPEC.md (space 12 alarms only).
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Kitchen entry switch stragglers: 2-gang, two dimmers (staged, not published)
- **What:** after merging main (kitchen electrical pair), the remaining "3-gang" entry switch wording outside the kitchen plan folder now reads 2-gang with two dimmers (main ceiling light, sink pendants): kitchen floor plan north-wall note (EN, ES, RU), the home checklist line in `content/data/todoist-mirror.json` (EN, ES), and the field handbook SW-ENTRY and switched-load rows (no under-cabinet light). Compiled `index.html`: "3-gang" 1 -> 0.
- **Why:** owner rulings [RUL-20261206-24], [RUL-20261206-25]; PR 19 review finding 1.
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Whole-unit electrical plan and electrical page: same relocation, Ask-AI dock clearance (staged, not published)
- **What:** the whole-unit electrical interactive plan (also opened by the Module 2 Whole-Unit-Segments R5 guide link) gets the same short hold bar, collapsed full-text panel, collapsed working drawings and sentence-split step rows as the Dining Subpanel plan; both guides' "Steps" heading now spans only its text so the fixed Ask-AI dock no longer covers it. The electrical page Concept keeps its first sentence; the next two sentences move, word for word, into a second paragraph directly under it (EN, ES, RU). Expanded-page sentence check before vs after: 0 missing on both pages, all languages.
- **Why:** pre-push gate 9 (floater overlap) and gate 13 (editorial block and overview limits); root ruling: relocate, do not reword.
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Dining Subpanel interactive plan: hold strip and long steps relocated for readability (staged, not published)
- **What:** the Dining Subpanel hold bar is now a short line built from phrases already in it (side-entry notches and wall closure until feeder check; wire pull for #10 and #17; neutral bar unbonded). The full hold text, word for word in EN, ES and RU, moves into the collapsed "Plan measurements and active holds" panel directly under the bar, using the merged PR 23 markup and shared CSS. The imported working drawings (panel map, schedule, attic branches) sit in a collapsed "Working drawings" panel. Long step rows are split at sentence breaks into separate rows; no words changed. Expanded-page sentence check (EN, ES, RU, all 3 steps): every sentence from before is still on the page.
- **Why:** pre-push readability gate (stage word limits, block word limits, comma count); root ruling: relocate, do not delete or reword.
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.
- **Not changed:** `plans/whole-unit-electrical/` and the shared `master-details.js`; permit, inspection and utility hold wording.

## 2026-12-06 — Whole-unit electrical packets: review fixes (staged)
- **What:** after the cross-family review of PR 22 (Blocking: 3): the kitchen walk-in playbook (KE-01, EN and ES, both PDF copies) equals the save-point branch again (the unaccepted "SUPERSEDED" note is gone); `tools/build_plan_packets.py` reads drawing (SVG) text for ruling tags as well as OPEN lines, joining a sentence a drawing wraps over several lines; `tests/test_plan_packets.py` gains that case (8 pass); packets rebuilt from the fixed save point, so the E-1, E-4 and E-6 covers list the drawing ruling and the OPEN lines. Page counts unchanged (6, 3, 4, 6, 2, 3; index 1). The kitchen electrical packets built with the same tool come out byte-identical.
- **Why:** packet job is regrouping only; covers must list what is locked and open on their sheets [RUL-20261206-26].
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.

## 2026-12-06 — Whole-unit electrical: the Dining Subpanel plan and master sheets regrouped into packets (staged)

- **What:** `documents/electrical/packets/` holds six packets of one job each, English and Spanish, plus a one-page index: E-1 Dining Subpanel (DS-01, 02, 05, 06, 07; 6 pages), E-2 owner decisions and open items (DS-03, 04; 3), E-3 whole-unit overview (E-01, E-02, E-06; 4), E-4 room outlets and room lights (E-04, E-04A, three E-06A sheets; 6), E-5 bathroom and laundry (E-05; 2), E-6 kitchen from the panel (E-03, E-06A kitchen; 3). Each packet is a cover page, then whole sheets copied byte for byte from the full sets. Not carried into a packet: the master's E-02A copies of DS-01 to DS-05, and the older kitchen walk-in playbook (unchanged; the "SUPERSEDED" line first added to KE-01 was removed after review, since the owner has not accepted that recommendation). No sheet changed. Manifest `packets/packets.json`; builder `tools/build_plan_packets.py`; PDF reader `tools/pdf_pages.js`; test `tests/test_plan_packets.py` (same files as the kitchen electrical packets branch).
- **Why:** owner, 2026-12-06: "51 pages is a LOT. Package them into more manageable groupings". Groupings from `work-control/PLAN-PDF-PACKET-GROUPING-PLAN.md` section 3, recommended and not yet accepted by the owner.
- **Checked:** every sheet in exactly one packet or listed as not carried; every packet 10 pages or fewer; every packet page after the cover matches one page of a fresh full-set print word for word (DS 7 of 7, master 11 of 16 with the 5 E-02A pages left over); `tests/test_plan_packets.py` 7 pass; `tests/test_panel_view.py` and `tools/panel_view.py check` pass; `tests/test_unit4_feature_health.py` 18 pass (8 skipped); `tools/fast_preflight.py` ok. Every cover and index page, one body page of each packet and the marked playbook page looked at as pictures. Staged on a draft pull request into the whole-unit save-point branch; not published.

## 2026-12-06 — Whole-unit electrical save point: review fixes, open items printed where they are drawn (staged, not published)
- **What:** after the cross-family review of PR 19 (Blocking: 5), the unresolved items now print as "OPEN: recommended ...; not yet accepted" on the sheet that draws them, in English and Spanish: space 17 breaker (DS-02, E-02, E-02A sheet 2, E-02 materials list, panel drawing); both sink pendants on one dimmer (E-03, the four E-06A sheets, KE-04); the circuit 14 laundry receptacle height (38 in on the schedule, a receptacle roughed in at 18 in reported; not equated) on DS-02, E-04A, E-05, E-06A and the electrical page (en, es, ru); circuit 10 lists its eight new outlets and the re-feed of existing L1, L3, L4 (and D1, D4 on 17) prints OPEN on DS-02, DS-03, E-01, E-04, E-04A, E-06A; circuit 9 prints the spec's scheduled route with the attic lighting junction as OPEN; attic boxes beyond the locked seven print OPEN. Open items block grows from 6 to 10 items. Spanish drawing labels translated on DS-06, DS-07, E-03, E-04, E-05 (hold wording left as printed); clipped and overlapping labels fixed on E-01, E-04 ES, E-05 ES, E-06 and the E-06A Spanish sheets; E-05 EN gains the attic 1x2 guard strip note. The subpanel-name sentence no longer cites RUL-20261204-12 (wrong row; no row found). Russian subtitle reads 16 + 4. `tools/panel_view.py` stale check: a 38 in laundry height is allowed only beside OPEN.
- **Why:** owner save-point rule [RUL-20261206-26]; electrical/SPEC.md lines 39, 41, 54, 58, 61, 97, 99 to 101, 132 to 137, 150, 171.
- **Bead:** unit4-d34.3. **SHA:** the commit that contains this entry.
- **Not changed:** permit, inspection and utility hold wording; kitchen electrical interactive plan and its data (handled on the kitchen branch).

## 2026-12-06 — Whole-unit electrical save point: owner decisions of Dec 6 printed as locked; open items printed as open (staged, not published)
- **What:**
  - **Locked, printed as accepted with the owner row:** two room receptacle circuits, space 17 for the dining room and space 10 for the bedroom, hallway and living room; the schedule reads 16 circuits (14 settled, 2 by NEXT) and 4 spares (11, 18, 19, 20) [RUL-20261206-21]. Romex to the ten new room outlets is pulled to the attic junction box now and left unconnected at both ends [RUL-20261206-22]. More than one spare conduit to the Dining Subpanel [RUL-20261206-22, -23]. Two dimmers in a 2-gang box at the kitchen entry [RUL-20261206-24]. No under-cabinet lighting [RUL-20261206-25]. Romex for every circuit [RUL-20261204-31].
  - **Open, printed as "OPEN: recommended ...; not yet accepted" in one Open items block and at the place each applies:** spare conduit size (two 1-1/4 in. EMT, sized by the electrician); cable entry pairs and order; one marked position for the room receptacle junction box; the wording of hold 1; the breaker for space 17; both sink pendants on one dimmer. Drawings are drawn to the recommendation and say so.
  - **Hold 1 is printed unchanged** ("no wire pull yet"), with the owner's later dated sentence beside it. Nothing is connected or energized.
  - **Sheets:** the panel view is five generated sheets in the master set (E-02A: drawing, schedule, decisions and holds, open items, field steps; the set is 16 sheets) and the Dining Subpanel plan is seven sheets (DS-01 to DS-05 generated, DS-06 and DS-07 hand-authored). Kitchen entry drawings and notes on E-03, E-06A and the kitchen plan files show two dimmers and no under-cabinet leg. A leftover line that gave space 18 to the living room is corrected. The field electrical handbook lines for the kitchen entry box now read 2-gang, two dimmers, no third gang.
  - **Print:** panel sheets, E-04A and the four E-06A sheets have no text under 8 pt. Every hand-authored sheet footer says its drawings come from the plan model and project spec, not tape. Four overlapping labels on the E-06A floor plan are moved apart.
  - **Rebuild without build tools:** `tools/panel_view_pdf.py` prints every PDF with Google Chrome alone (Python standard library only) and checks page counts; `tests/test_panel_view.py` runs with or without pytest; `documents/electrical/SAVE-POINT.md` says what is locked, what is open, how to change the plan and how to rebuild it.
  - **Check tightened:** `tools/panel_view.py check` now also fails on superseded wording for space 17, on the old single-conduit and "recommended, not yet accepted" labels, on a 3-gang entry box or an under-cabinet leg in the plans, on a home-run count that disagrees with the schedule, and on space 18 named for the living room.
- **Why:** the owner asked for one complete edition as a save point: what is locked goes in, what is open is printed as open, and a later editor builds on it. She also asked that the next editor be able to change the HTML and rebuild the PDFs without special tools.
- **Bead / task:** unit4-d34 (whole-unit electrical update, phase 1). **SHA:** the commit that carries this entry; see `documents/electrical/SAVE-POINT.md`.
- **Not changed, still open:** nothing is published or installed. Drawings on E-01 to E-06, DS-06, DS-07 and the kitchen walk-in playbook still carry text under 8 pt (they need a redraw). The project `electrical/SPEC.md` and its companions still carry the old schedule, the 3-gang entry box, the under-cabinet light and the empty-ENT wording (list in SAVE-POINT.md). No field fact about the installed can is on record. Spanish and Russian text is agent-written, not read by a native speaker.

## 2026-12-06 — Dining Subpanel: one panel schedule, one panel drawing built from it (phase 1; local candidate, not published)
- **What:**
  - **One schedule.** `subpanel_schedule_20_spaces` in `content/data/whole-unit-electrical-master-data.json` is the only panel schedule: plain names, amps, breaker type, cable, one of five statuses (SETTLED, PROPOSED, OPEN, SPARE, BY OTHERS (NEXT)), proposed cable entry and where the cable goes next. It reads 16 circuits (13 settled, 2 by NEXT, 1 proposed) and 4 spares (11, 18, 19, 20). Machine ids are kept; crew-facing text carries no circuit codes.
  - **One drawing.** `tools/panel_view.py build` draws the front of the panel and the cable-entry view as SVG from that schedule (`documents/electrical/panel-view/*.svg`) and writes them, the schedule table, the decisions sheet and the field-step sheet into marked blocks of the master set (sheet E-02A, now four sheets, plus the short table on E-02) and of the Dining Subpanel plan (DS-01 to DS-04; the two older sheets are now DS-05 and DS-06), EN and ES, and the seed table in both interactive guide scripts.
  - **A check that fails.** `tools/panel_view.py check` fails when a generated block or drawing differs from the schedule, when any tracked text file that mentions the panel carries an old count, an old spare list, a circuit code, or a withdrawn label, or when a plan lacks the count sentence.
  - **Other panel views corrected to the schedule:** electrical and roadmap pages, kitchen electrical plan and playbook counts, manuals index, packets, the wiki shell strings, the field electrical handbook.
  - **Spare raceway to the Dining Subpanel:** drawn and labelled "one 1-1/2 in. EMT · empty, pull string only · recommended, not yet accepted", with the line "If one room circuit is chosen and five spares remain: two 1-1/4 in. EMT" and the sheet line "Spare raceway is metal conduit. No smurf tube (ENT) in a wall or the attic." Material labels are from `SF-ENT-CODE-QUESTION-FINISH-R2.md`; size and count are from `DECISIONS-ELECTRICAL-RECOMMENDATIONS-R1.md` decision 6 and `SPARE-RACEWAY-SIZE-RECOMMENDATION-R1.md`. The field sheet has write-in blanks for the knockouts available in the panel top, the knockout used, the top plate width, the tube length and whether the wall carries load. No route, fill or length is stated.
  - **Two build notes, printed as recommendations and not as decisions:** home-run cables pass the top plate through several holes with no more than two cables in each (carried, not read today); the ten new room outlets in closed walls get Romex fished from the attic junction box into old-work boxes of 20 cu in or more, with no empty tube in any wall (recommended, not yet accepted; hold 1 on the wire pull is unchanged).
  - **Three sheet facts corrected on the master set:** the room areas behind the two-circuit recommendation now add up (128.2 + 89.5 + 158.7 + 222.7 = 599.1 sq ft); a crew member's first name is off sheets E-01, E-04A and E-06A; on E-06A the three-circuit room receptacle proposal is marked superseded by the one-or-two block and the third feed is labelled as the living room leg of circuit 10.
  - **Derived files:** PDFs of the master set, the Dining Subpanel plan and the kitchen walk-in playbook re-rendered from the HTML with `.field-review/panel-view-r1/render.py`; PNG previews beside it.
- **Why:** an audit found 17 places showing the panel with three circuit counts (14, 15, 17). The owner put the electrical release on hold until one schedule drives every panel view. Owner rows drawn: RUL-20261204-11, -12, -13, -14, -25, -26, -30, -31 and RUL-20261206-12; RUL-20261206-03 (questions are resolved with a basis, not listed) and RUL-20261206-13 (no new permit or inspection wording) shaped the text.
- **Bead / task:** unit4-d34 (whole-unit electrical update, phase 1: panel schedule and panel view). **SHA:** `64f9d79` (schedule, first pass), `fb56711` (generator, sheets, check), `fcdb7cb` (check tightened) and the commit that adds the spare raceway size label.
- **Not changed, still open:** nothing is published or installed. The project `electrical/SPEC.md`, `CURRENT.md` and `STATUS-NOW.md` still carry the old schedule and the empty-ENT wording (correction list in the phase 1 handback). No field fact about the installed can is on record: space numbering, knockouts, bar positions and the bottom exit are drawn as proposed, each with the field step that settles it. Room receptacles on two circuits (10 and 17) is a specialist recommendation the owner has not accepted. Spanish and Russian text is agent-written and not native-read. Other rooms' plan data still say "ENT" and the laundry receptacle at 38 in; those are not panel views and were left for their owners. `tools/generate_official_electrical_modules_r5.py` (legacy generator) was not touched and is not scanned by the check.

## 2026-12-04 — Whole-unit electrical master sheets RevR9 corrected (hold scope, hall light circuit, panel spares)
- **What:** in the EN and ES HTML masters `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{EN,ES}.html` and in `content/data/whole-unit-electrical-master-data.json`: HOLD 1 now names the #10, #17 and #18 room outlets (it named only #10); the hall light label on E-01 reads HL1(#9), not #18; the E-02A directory lists spaces 11, 19 and 20 as spares, not 17 and 18. Device hold strings for D2, D3 (#17) and L2, L5 (#18) name their own circuit. PDFs in `wiki-pdfs/` are re-derived from the HTML masters.
- **Why:** a skill-backed electrician check of the candidate found the three sheet errors; the held dining and living outlets had moved to #17 and #18 while the hold text still named #10. The hold itself is unchanged: no wire pull before inspection or release.
- **Bead:** unit4-d34. **SHA:** `a503490` (sheets, data rule, PDFs) and the following commit (device hold strings, this entry).
- **Not changed, still open:** AFCI note for #17 and #18; attic spine bundling limit; Spanish sheets still carry some English labels and the E-04 panel 1 title overruns its frame in Spanish.

## 2026-12-06 — Kitchen electrical: the two editions regrouped into packets (staged)

- **Rebuilt after the PR 20 review fixes:** K-2 carries the corrected panel sheet (16 active / 4 spare, #17 Dining Room outlets). Only `k-2-{en,es}` changed; page counts unchanged; all 26, 26, 20, 20 full-set pages matched word for word (`unit4-d34.3`).
- **What:** `plans/kitchen-electrical/packets/` holds eight packets of one job each, English and Spanish, plus a one-page index: K-0 start here and open items (4 pages), K-1 the four walls (10), K-2 panel, attic boxes and routes (8), K-3 connections (6), K-4 field checks and wall access (3), D-1 guide steps 1 to 4 (7), D-2 steps 5 to 9 (8), D-3 steps 10 to 13 and open items (8). Each packet is a cover page, then whole sheets copied byte for byte from the full editions. No fact, number, wording or drawing on a sheet changed; the full editions are unchanged. Manifest `packets/packets.json`; builder `tools/build_plan_packets.py` (Python stdlib and Chrome); PDF reader `tools/pdf_pages.js` (macOS PDFKit through osascript) for the word-for-word check; test `tests/test_plan_packets.py`.
- **Why:** owner, 2026-12-06: "51 pages is a LOT. Package them into more manageable groupings". Groupings from `work-control/PLAN-PDF-PACKET-GROUPING-PLAN.md` section 3, recommended and not yet accepted by the owner.
- **Checked:** every sheet in exactly one packet; every packet 10 pages or fewer; every packet page after the cover matches one page of a fresh full-edition print word for word (26, 26, 20, 20 pages, none left over); `tests/test_plan_packets.py` 7 pass; `tests/test_kitchen_electrical_public_airlock.py` 7 pass; `tools/fast_preflight.py` ok. Every cover and index page, and one body page of each packet, looked at as a picture. Staged on a draft pull request into the kitchen electrical save-point branch; not published.

## 2026-12-06 — Kitchen electrical save point: review fixes (PR 20 review, three blocking) (`unit4-d34.3`)

- **What:**
  - **Panel (blocking 1):** two room-outlet breakers per the owner's answer. `#10` feeds Bedroom, Hall and Living outlets only; `#17` (DINING-R, 20 A, 12/2) feeds Dining Room outlets D1 to D4. 16 active spaces, 4 open spares (#11, #18 to #20). Source: `details.js` (EN/ES/RU note) and `subpanel_dining` in the plan data; mirrored in the onsite page header, the panel-count pill and the layout-comparison workspace (`kitchen-electrical-renderer.js`). The #17 breaker supplier stays open in the plan data, as in the spec. Builder PDFs rebuilt: 26 and 26 pages, page 11 changed only; guide PDFs unchanged (20, 20).
  - **Comparison workspace and plan data (blocking 2):** the entry box is a 2-gang box with two dimmers (main light, sink pendants), with no under-cabinet light anywhere; room outlets are 12/2 Romex fished from old-work boxes to JB-COMMON and left unconnected there, with no empty tube in any wall (slot text, whole-unit route #10, JB-COMMON, the tag schedule, the panel hold card, and the workspace box count, which no longer adds a 3-gang box). `E-U2` survives only as the east upper cabinet name.
  - **Public airlock (blocking 3):** raw task ids, the task link, store and contractor names and store-return/delivery notes are gone from the plan data and the renderer. Holds print as text with no raw id. Two unread data keys renamed with them (`on_site_note`, `on_hand_70111_ft`, `rough_box_shortfalls_unit_wide`, `hvac_contractor_scope_circuits`, `medium: hvac_contractor_attic`); no code reads them.
  - **Test:** `tests/test_kitchen_electrical_public_airlock.py` adds a backend-leak airlock over all 13 kitchen electrical consumers (the plan data, renderer and onsite page named): raw task ids (including one glued to a snake_case word, which a `\b` pattern misses), task links, vendor names, return and delivery notes. It fails closed on a missing or emptied consumer and on injection into every consumer; fixtures are assembled at run time.
  - `SAVE-POINT.md`: branch name, builder PDF hashes and three stale known-gap lines corrected.
- **Why:** Gemini-Carbon PR 20 review (2026-12-06), Blocking 1 to 3; owner rulings RUL-20261206-21, -22, -24, -25; `electrical/SPEC.md`; CLAUDE.md rule 3.
  - **Onsite hold bar:** `#u4hHoldStrip` was an empty strip since the R10 rework. It now prints the lead sentence of the plan's own hold text (`builder.js` `guarded`, EN/ES/RU) and hides when there is none; the rest of that text, permit wording unchanged, stays in step 1. Covered by the airlock test.
  - **Visual baselines:** the eight `tests/usability-baselines/kitchen-electrical-*.png` refreshed with the gate's `--update-baselines` (page reworked at R10 plus this fix; the old baselines dated from 2026-11-30 and 2026-12-02 and showed the R9 tabbed page). No other page's baseline moved.
- **Unchanged:** permit and inspection wording; the six open items.

## 2026-12-06 — Kitchen electrical R10 correction 2: save point (`unit4-d34.3`)

- **What (`767c25b`, model revision `2026-12-06-ke-r10c2`):**
  - **Locked, printed as accepted with the ledger row:** two LED dimmers in one 2-gang box at the kitchen entry, main ceiling light and the two sink pendants, box fill 24.0 cubic in. by the project checker (`RUL-20261206-24`); no under-cabinet lighting, with its whip, feed, switch leg and junction-box branch removed (`RUL-20261206-25`); Romex throughout (`RUL-20261204-31`).
  - **Open, printed once on an "Open items and locked decisions" sheet and where each applies, as "OPEN: recommended ...; not yet accepted":** range outlet protection, counter outlet height, sink pendant centres, hood supply box rule, painted box above the hood, south wall overhead route. Figures are drawn to the recommendation and say so.
  - **Six review fixes:** a source line under every elevation (Magicplan model, not taped, with the field cross-check and its difference; east wall 126-1/4 in. model against 125 in. on record) and "position from model, confirm by tape" on each fixed object; the crew-name sentence removed from the tools line and the public model reworded; the three wiring figures draw the equipment ground, hot and neutral letters and switched legs their legends name; each elevation at page width with labelled objects and station strings, smallest figure text 8.44 pt; the cable jacket colour badge on every route strip and step; one wording per open item.
  - **Tests:** `tests/test_kitchen_electrical_public_airlock.py` (new) fails closed when a crew first name appears in any kitchen electrical consumer or a consumer goes missing, and requires the jacket badge on every route in all four editions and the onsite strip. The onsite route #4 case in `tests/test_unit4_browser_e2e.py` requires the badge again.
  - **Rebuild without the test stack:** `plans/kitchen-electrical/SAVE-POINT.md` (what is locked and open, which file to edit, every rebuild route, hand-edit rule), `tools/build_kitchen_electrical_pdfs.py` (Chrome command line only; Playwright and the figure check are optional flags) and `tools/sync_kitchen_electrical_playbook.cjs`.
- **Why:** the independent review of correction 1 returned six findings. Tisa, 2026-12-06: "we only need two dimmers. there are only the kitchen pendant light and the main kitchen light"; "there will be no undercabinet lighting. it's too complicated right now"; "update the plans with the information we've locked in now, anything still open we can resolve later ... the first complete pdf and plan has to be complete, kind of like a save point"; "make sure the consumer gemini will be able to edit the html to reproduce the filles and edit the repo to make modifications and corrections to the pdfs".
- **Checked:**
  - `tools/fast_preflight.py` passes. The new airlock and badge tests pass (7). `tests/test_unit4_browser_e2e.py`: 7 of 8 pass; the one failure is the bathroom-electrical "42.0 cu in" assertion, unchanged and outside this plan. Readability sweep: 0 findings for this plan.
  - Four PDFs: 26, 26, 20 and 20 Letter pages. The Playwright route and the Chrome-only command line give the same page counts and the same characters on every page. Figure check under print media: 66 figures, 0 findings. Every English page was rendered and looked at; Spanish pages with changed figures were looked at.
  - Staged for the owner's review. Not published and not released for site work. The live project model is still R9.

## 2026-12-06 — Kitchen electrical R10: builder sheets, illustrated guide, onsite steps; correction 1 (`unit4-d34.3`)

- **What:**
  - **R10 (`46b426d`, follow-up `debbe6b`):** `plans/kitchen-electrical/` now holds three products from one model: builder sheets (`builder-{en,es}.html` and PDFs), an illustrated static guide (`diy-{en,es}.html` and PDFs) and the onsite thirteen-step guide (`index.html`, EN/ES/RU). `render-editions.cjs` derives the four HTML editions and the onsite snapshot from `artwork.js`, `builder.js`, `details.js`, `wiring.js` and `teaching.js`.
  - **Correction 1 (`2ab8464`, model revision `2026-12-06-ke-r10c1`):**
    - **#9:** the unit's one lighting circuit. The kitchen sheets draw it from the SW-ENTRY box onward and print no run length. The run from the Dining Subpanel belongs to the whole-unit electrical set, which is being redrawn; its length is not measured. The R9 62 ft figure stays in the model only as a labelled whole-circuit allowance.
    - **#12:** smoke/CO alarms only. The auxiliary-light wording is removed. The laundry-closet light stays on its own existing circuit; which circuit is unknown until traced.
    - **Release checks sheet:** each citation names a source that exists and what it supports (Kitchen SPEC sections 1, 3 and 5 and the Nov 22 owner decisions; Electrical SPEC by heading name; the whole-unit set Rev R9; KE01–05 Rev I; handbook Table 3A; Zephyr p. 3; Viking pp. 4, 12, 13; 2025 SF Electrical Code §§ 89.120 and 89.127). The reference line now prints in Spanish and Russian.
    - **#7 range protection:** one answer, labelled as recommended by the electrical specialist and not yet accepted by the owner. The existing hold wording stays.
    - **Onsite guide:** `#step=<id>` hash links open the named step again. The first-step hold shows as two short paragraphs.
    - **Model:** five breaker strings corrected from `BRN115AFC` to `BRN115AFCS`.
    - **Tests:** the kitchen-electrical cases in `tests/test_unit4_browser_e2e.py` test the R10 guide (step ids, face-on wall elevations at one scale against `content/data`, route strips, collapsed details, Wago table on the builder connections sheet, `diy-*.pdf` and `builder-*.pdf`, step selector with previous/next). The R9 handbook drawer, the four R9 views, the cable map and the tab-arrow bar no longer exist on this page.
- **Why:** Tisa, 2026-12-04: "i want a kitchen electrical plan clean up and update as well"; "All the lighting should be on one circuit"; "spaces 12 and 16 are duplicates"; "laundry closet light left to its own circuit". The independent review of R10 found no wiring error and held publication for the #9 and #12 wording, the citations, this changelog entry and the stale browser test.
- **Checked:**
  - `tools/fast_preflight.py` passes. `tests/test_unit4_browser_e2e.py`: 7 of 8 pass; the one failure is the bathroom-electrical "42.0 cu in" assertion, which fails the same way before this change and is outside this plan.
  - Editorial sweep of the thirteen onsite steps in English and Spanish: 0 findings. The first-step readability findings for this plan went from 2 to 0.
  - Four PDFs printed through Chrome and read back: 17, 17, 13 and 13 Letter pages, no text beyond the page. Changed sheets and onsite steps rasterized and inspected.
  - Not released for site work. The live project model is still R9; promotion of the model keys and the refresh are separate steps.
## 2026-12-07 — K-S4 and attic: plan measurements get their own panel; the hold bar keeps only the hold
- **What:** in `plans/kitchen-west-ks4` and `plans/attic-hatch`, the fact strip from P4 S3 moves out of the hold bar into a collapsed **"Plan measurements and active holds (N)"** panel (`#u4PlanFacts`; ES "Medidas del plano y candados activos (N)"), once per page under the hold bar.
  - **What the panel holds:** the same facts, conclusions, model notes and active holds as before, bound to the accepted revision and re-rendered on every refresh.
  - **What its title shows:** "Not refreshed" or "models not reconciled" when they apply.
  - **Unchanged:** no fact, number, hold text or plan data changed.
  - **Print:** `tools/generate_static_plan_pdfs.py` reads the strip from the panel, so the printed EN/ES sheets are byte-identical to before (preview render compared).
  - **Styling:** in `plans/vendor/u4-human-guide-shell.css`.
- **Why:** the strip pushed the hold bar to 113–331 words and steps to 484–634 words, over the crew readability caps (26/30 words per block, 320/355 per step; root decision: conform, don't exempt).
- **Attic wording (root-approved):**
  - The hold-bar sentence drops only its parenthetical. It still reads "measure joist bay B first".
  - Check row 2's title is now just "2. Measure joist bay B" (ES "2. Medir el claro B entre vigas").
  - The unrated 1906 ceiling (RUL-20261202-03) is still stated in that row's detail line and in the panel's hold.
  - The attic hold label no longer prints the raw Todoist ID (repo rule 3). The ID stays in `data-u4-hold` and the plan data.
  - The attic preview print still passes every producer check.

## 2026-12-07 — Pre-push gate: K-S4 refresh test follows the F-14 contract
- **What:** `tests/test_fast_preflight.py::test_ks4_live_refresh_applies_changed_measurements_to_rendered_view` is rewritten to the root-decided refresh contract (F-14 and the plan-refresh paragraph in `docs/PRODUCT-FEATURES-AND-CONTRACTS.md`):
  - A refresh is a whole K-S4 revision, built from the bundled `content/data` copy.
  - Partial or malformed input is rejected, keeps the last accepted revision and prints "Not refreshed".
  - A null fact prints "measure on site".
  - A run longer than the wall and a hood clearance outside 30"–36" are accepted and print as failing.
  - Another hood model prints "not reconciled".
  - The original geometry and label checks stay, read from the printed text.
  - The test stub gains the `insertAdjacentHTML`/`remove` methods the guide now calls.
  - The hidden `ks4-renderer.js` following a refresh is a recorded F-14 gap, so it is not asserted.
  - No plan code, data or rendered page changed.
- **Why:** `5badc30` (P4 S3, 2026-12-04) bound the printed guide to whole plan-data revisions, which the old test could not exercise (TypeError, then partial payloads rejected), so step 7 of `tools/pre_push_gate.py` was red on `main`.

## 2026-12-05 — K-S4 data copy: match the project seed after the 03:37Z refresh
- **What:** `content/data/kitchen-west-ks4-plan-data.json` goes from `4377fbac` to the project seed `dbf7adc1`.
  - Only the status projection changed: the watermark, the status SHA and the source generation, in `site_state` and `status_sync`.
  - No plan content changed.
- **Why:** the triage install moved STATUS-NOW to `42f4e5ff`, and 405's refresh re-stamped every plan seed (receipt `33f0616b`).

## 2026-12-05 — K-S4 served copies: published EN/ES PDFs and current plan data
- **What:** the wiki now serves 405's Dec 5 K-S4 publication (EN `1a36fab1`, ES `810ff65e`) in both alias copies (`documents/kitchen/` and `wiki-pdfs/`). `content/data/kitchen-west-ks4-plan-data.json` is replaced with the current project seed after its privacy-key fix and status re-stamp (`4377fbac`).
  - **What this fixes on the public plan page:** before this, the stale data copy showed the ceiling gap as OPEN and the old hold wording ("before cutting the ceiling"), and the route clause fell back to the built-in text.
  - **Unchanged:** `document-dates.json`, because the reissued PDFs still print "Rev R4 · 2026-11-30".
- **Why:** the d34.4 served readback found that the live wiki still served Dec 2 PDFs and a pre-hood data copy.

## 2026-12-05 — F-35: inventory store and shopping view marked planned, not installed
- **What:** the F-35 product-map row and its current contract row now separate two things.
  - **Deployed:** the calculator and airlock.
  - **Planned, not installed:** the inventory store and the generated shopping view (`unit4-d34.6`).
  - **Contract wording:** with unknown stock, `net_to_buy` is a planning upper bound. The rows point to the new `references/inventory-and-shopping.md` workflow and the project map `work-control/inventory/README.md`. The current stock record stays the physical-inventory ledger until the store is released.
  - **Unchanged:** the History rows.
- **Why:** oversight plan `PM-INVENTORY-AND-SHOPPING-SYSTEM-PLAN-R1.md` (3d9a6e9f), accepted by root (unit4-d34.6). The project copy follows through 405's refresh.

## 2026-12-05 — K-S4 Step 3: hood field status (ceiling hole drilled, box installed)
- **What:** Step 3 now says, as owner-reported and not verified, that the 6" ceiling hole is already drilled and the hood box is installed.
  - **Instructions:** they no longer call for a first ceiling cut or setting the box. They ask the crew to measure the existing hole and the installed box's position.
  - **Survey drawer:** a first step says to measure the existing hole and not cut a second one. Status: "no further cut, roof opening or final hookup".
  - **Drawing:** the drawing labels the hole "drilled (reported)".
  - **Materials (root review):** the hood box is "installed (reported), excluded from buying". The ring, clamp, cable and lock-off are checked against stock and what is already fitted, not assumed. Ceiling-opening treatment (as the actual assembly requires, no second cut) stays listed with roof penetration treatment, because drilling the hole does not complete its treatment.
  - **Unchanged:** position, clearance, roof opening and duct remain unknown, and the remaining route and roof checks are kept.
- **Why:** Tisa's Dec 4 field report via root (unit4-d34.4). Seed leaves are staged separately for 49c: `appliances.hood.field_reports`, plus vent_route and hold wording.

## 2026-12-04 — K-S4 Step 3: hood exhaust through the roof (hood-venting portion only)
- **What:**
  - **Step 3 drawing:** the guide's Step 3 replaces the old existing-duct options (attic tie-in, side takeoff, flex) with one dedicated roof route, drawn bottom-up: 6" outlet, painted ceiling box, attic, flashing, roof cap and damper. The old left-chase duct is drawn separately, with no connection to the new run.
  - **Step 3 inputs and text:** new fields for the measured run (straight feet and elbows, plus 30 ft for the roof cap) check the manual's 100 equivalent-ft budget. The check never shows "pass"; it reads "survey only" until a run is entered and states that entered values are not a field approval. The route clause comes from `appliances.hood.vent_route` in the plan data, and the three survey steps (hood, attic, roof) are in EN/ES/RU.
  - **Old route notes:** a note asking for an old route now changes nothing and says why. The toast no longer claims "applied" for answered notes.
  - **Materials and tools:** duct, roof and penetration items read "measure first, not estimated", and the hole saw is replaced by tape and light.
  - **Renderer:** the left-chase callouts now describe it as the former hood duct, kept separate. The ceiling-gap choice `option_a_soffit` is labelled as the selected painted rectangular box, adds no tile, and is accepted by the patch filter.
  - **Unchanged:** the electrical cutaway, box controls, other steps, title and URLs.
- **Root review R1 corrections:**
  - **Run fields:** five explicit fields: straight feet, 90° and 45° elbows, and the manual's two transition types (1 ft and 5 ft). Counts must be whole numbers of zero or more, with 0 entered where there are none. Missing or invalid values are listed, and no total appears until all five are valid.
  - **Source links:** the source line links to the served project copies of the manual (SHA-256 `ca84927a`) and spec sheet (`8a82a9aa`), from `unit4-oem-manuals-index.json`.
  - **Option label:** the ceiling-gap "open" option no longer says a decision waits on mockup photos.
  - **Readability:** the route text, survey steps and budget moved into a collapsed drawer, so the readability test reports no new violations.
- **Why:** Tisa's Dec 4 instruction to vent the hood through the roof instead of the existing duct, limited to the K-S4 hood-venting portion (unit4-d34.4; root handoff `e6947afa`; technical contribution `INTEGRATION.md` `4f3f5533`).
- **Bead:** unit4-d34.4. **Plan data:** project seed field-level update staged for 49c (`944d4573` → `19618278`). The wiki data copy follows through 405's refresh.

## 2026-12-04 — Bathroom wall-trim reference R3 reissued (B19 status; zero dimmers)
- **What:** reissued the Rev R3 bathroom wall-trim reference PDFs and their HTML copies, in EN and ES. Both alias families carry the same bytes: `documents/bathroom/Unit4-Bathroom-Wall-Trim-Plan_R3_{EN,ES}.pdf` and `wiki-pdfs/bathroom-wall-trim-plan-r3-{en,es}.pdf`. The document and packet `date` is now 2026-12-04, and the `index.html` is regenerated. URLs are unchanged.
- **Why:**
  - The medicine cabinet (B19) was still shown as LOCKED. The replacement is not selected, so the R3 cabinet is now named as a candidate only, and the clearances that depend on it are marked to recheck.
  - The pre-cut checks now say photos are requested, not required.
  - The Figure 1 caption now says the drawing shows an unselected cabinet.
  - EN keeps the Dec 2 zero-dimmer switch wording (from `d3d1829`), which matches Tisa's Nov 30 lock. That wording is now also carried into the project source.
- **Bead:** unit4-d34.2. **Source:** the project `bathroom/` R3 HTML, released by 49c (EN `724b5a6c`, then the zero-dimmer follow-up `c770a03b`; ES `b83b4acf`). PDFs: EN `45abc7df`, ES `986e360e`. The previous bytes stay in git history: `d3773d45`/`8351f9e1` (EN) and `39e2b1c5` (ES).

## 2026-12-04 — Home weekly overview; agent brief refreshed (`unit4-d34` / P5)

- **What:**
  - **Home:** the weekly area is now about four plain-language focus lines from `content/pages/home/<lang>.md`, each linking one level down to the room or plan. The literal card fragments `this-week.{en,es,ru}.html` (eight task cards plus a holds and deliveries grid) are removed. `goalsBlock()` renders the bundled home source, not the live STATUS feed. The weekly lines no longer show the drywall delivery, which Tisa reported as already verified.
  - **Rule:** written once as F-37 in `docs/PRODUCT-FEATURES-AND-CONTRACTS.md`.
  - **Editorial gate:** the home rules now check that the focus comes first, that each line links, and that there are no cards or holds grid on Home. The old card-count rule is gone.
  - **Agent brief:** `content/start-here.md` (the hidden agent-brief build input) is refreshed from the installed project `START-HERE.md` R5 (`3fe27a82`), above its generated tail. It no longer carries the old mandatory-photo / reopen / Handbook R10 / 4-target rollout instructions.
  - **Pre-push crew/date check (root-approved scope repair; code review R1 F1 corrected):** `check_interactive_plan_completeness.py` binds the crew/date rule to schema and surface roles instead of scanning whole files or reacting to nearby words. In seeds, it checks assignment and schedule fields (`owner`, `installer_assignment`, `lead_owner_on_site`, `scheduled_date`…) and the instruction fields of authored action records (`actions`, `instruction`, `text`, `where`, `grab`, `steps_*`, `where_to_start`). A record's guard, check, hold, title and context fields are not read as assignments. Provenance subtrees are skipped (`source`, `evidence`…) and the derived `site_state`/`status_sync`. In plan files, it checks the where/grab/actions `data-crew-slot` elements of plan HTML, read with a nesting-aware parser (guard/check slots carry holds and verification facts), and explicit assignment/schedule properties. There is no exemption for words like "Updated", and a leaf named `who` or `date` is not treated as an assignment. Text outside those roles is not machine-classified, and the report says so in `coverage` (`COVERAGE:` lines in text output). Recorded facts, negative crew decisions ("Ervin & Joel are NOT doing tile") and measurement sources stay; authored step text and explicit owner/scheduled-date fields are flagged. All other hygiene checks are unchanged. `tests/test_completeness_crew_date_scope.py` holds the reviewer's paired examples.
  - **K-S4 guide:** the hold formatter's `"$1"` regex back-references, which the currency check read as a dollar figure, are now callback functions. The output is identical, and `fast_preflight` passes end to end.
- **Why:** Tisa, 2026-12-04: "the weekly priority should be a human read list that then links to relevant cards somewhere else, or to a plan", higher level than a task list ("maybe 3 or 4 summary lines"). Oversight trace: the home branch rendered literal card fragments, not a maintained source.
- **Checked:**
  - Home renders EN, ES and RU at desktop and mobile widths: focus first, 4 lines, all 10 links resolve, no cards or holds grid, 0 editorial findings, no page errors.
  - Build and smoke test pass, and the editorial unit tests pass.

## 2026-12-04 — K-S4 printed sheets: readable holds; no on-screen directions on paper (`jg-gcl.61.4`)

- **What:** two print regions from root's visual readback of the delivered R7 sheets (`P4-KS4-FINAL-DELIVERED-READABILITY-R1.md`, `fb5ae186`).
  - **Holds:** the hold header shows authored hold Markdown as words with real links. A todoist.com task link labelled with that task's own ID reads "Todoist card" / "tarjeta de Todoist"; every other label (for example a manufacturer or waterproofing link) stays as authored, in the display and in the printed-hold check, and `**` and backticks are formatting. On paper, each row (plan data, each hold, notes) is its own line in the hold bar (`hold_lines`, K-S4 only), and the PDF keeps the links. The governing hold text is unchanged. The printed-hold check applies the same transform to the input text, and the manifest records every hold's original link labels and URLs (`printed_fact_check.hold_links`).
  - **Sheet 5:** with no tile chosen, paper says "tile not chosen" and "choose size or product in the live plan" (ES: "azulejo sin elegir" / "elige azulejo en el plano en vivo"), and the step heading says the tile is not chosen on paper. The paper wording follows the actual state: with a size or sized product chosen it adds nothing; with a product chosen whose size is not stated it says so ("size not stated", pattern and quantities not drawn). The "pick … below" / "search a product, then calculate" directions stay on the live page only (`no-print` in drawings, the new `u4-live-only` in headings; `u4-print-only` holds the paper wording). Nothing is chosen and no quantity is released.
  - **8 pt floor:** a raised drawing label is never rounded below the floor; this applies only where normal rounding would land under 8 pt.
- **Checked** (repo data, offline): K-S4 EN+ES complete, 5 sheets, 19/19, smallest drawing text 8.0017 pt. No raw Markdown or bare Todoist IDs in the hold bars; no live-only directions on paper. The attic output is identical apart from the producer script embedded in it. Root review R1 corrections: 20 focused checks (link rule in guide and producer, paper wording in all four tile states, label fit) and the 33 lookup checks pass; the current-state K-S4 HTML is byte-identical to the reviewed render.
## 2026-12-04 — P5 product contract: current requirements separated from history (`jg-gcl.61.3`)

- **What:** `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` §2 now gives one current contract per feature: supported input → outcome and failure behaviour, producer/consumer/source, task or evidence pointer, and known limits with an owner. The 2026-11-29 rows move whole (commands, owner and source cells, DoD, evidence) to History, after their still-intended outcomes were mapped into the current rows.
  - **F-17:** the fire-rating gate follows the data's recorded ceiling status; only `CLEARED_UNRATED_1906_LANDING_CEILING` clears it, and the framing, joist bay B, route and inspection holds stay.
  - **F-22:** acceptance is the requested completeness and readable text (8 pt where the plan declares it), not a page count or file size.
  - **F-04, F-31, F-32:** timing figures are dated observations, not requirements. **F-06, F-08:** tool-name parity and dictation endpoint checks are configuration evidence, not a tool effect or a correct transcript.
  - **Sources:** §0.1, §0.3 and F-36 point to master-library `tools/unit4-specialist-plugin/` and the project `START-HERE.md` instead of the R5/R6 package text. F-29, F-31 and §3 rules 7 and 9 use the accepted skill routing, `u4bd` and the per-plan source/render map (`PLAN_SPECS`, or a stand-alone static source) instead of the prototype router, room-JSON hydration, five layers and adjacent HTML for every PDF.
  - **§2.11:** installed changes (T1a, optional photos, intake) point to their receipts; T1b, T3 and ordinary use stay open (405; root coordinates).
  - Versions, PIDs and release state point to `u4bd`, release receipts, `work-control/project-manager-state/CURRENT.md` and `START-HERE.md`. F-25's current contract keeps its meaning.
- **Why:** Product-Contract-Current-vs-History-Repair-Plan-R1 (PC1–PC3, `ccca52cc`), accepted in the P5 amendment ("Product contract table — current requirements and historical evidence").
- **Checked:** every line of the previous document is kept verbatim (current text or History) except the deliberately rewritten ones (header, §0 intro, §0.1 row 1, §1 intro, F-25 cells, §2.11 implementation state, §3 intro); all tables keep consistent column counts. No service, browser or model run.
  - **Also:** §3 rule 4 no longer states fixed room and plan counts; the rule 11 example no longer names the old `~/Code/unit4-beads` ledger path; F-04 names the voice result fields that are pending release.
  - **Conformance R1 (248392dd):** rule 11 runs the selected checks once through the verifier (the standalone unittest run is removed) and §4 adds "Checks by impact"; the historical F-25 row is restored whole from `dae6706a`; F-36 names the maintained notebook producer `tools/unit4-notebook-corpus/build_corpus_v3.py` and states the Ring-1 boundary semantically, with the 6.3.10 validator PASS and its coverage.

## 2026-12-04 — P5 product lookup: results are proposals; no-match keeps the current tile

- **What:** the three kitchen lookup callers (`ks4-renderer.js`, `kitchen-floorplan-renderer.js`, `ks4-5step-guide.js`) read the backend's `unit4-product-lookup/2` result (405 contract R1 `0e91aea5`).
  - **Never automatic:** a lookup never changes the selection by itself. A match shows as a proposal with "Use this tile". `ambiguous`, `no_match`, `unavailable`, an error, and any response without the declared `unit4-product-lookup/2` schema (read as an unconfirmed legacy result) all leave the current tile, box coverage, trim and waste unchanged.
  - **Deliberate use:** "Use this tile" or a picked suggestion fills only the product's known fields. Unknown fields stay unknown instead of keeping the previous tile's values, trim and waste choices are left alone, and saving remains a separate step.
  - **Offline suggestions:** need a positive match and are labelled "suggestions (not identified)". A photo is never matched offline.
  - **Fields:** nullable fields and tri-state booleans; "false" strings no longer read as true. A stated non-tile `kind` never matches a tile request; `kind: "unspecified"` (kind not stated by the source) stays unknown, is shown as such and can still be chosen deliberately. Metal trim parts stay visible, flagged against the zero-metal rule, and are no longer removed or reworded.
  - **Labels:** come from `source`, `method.used` and `identification` (verified catalog record or unverified model extraction), plus unknown/invalid fields, `unavailable_reason`, "link not opened" and project conflicts. Titles and hints in EN/ES no longer promise auto-fill.
  - `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` F-25: current contract and acceptance (identity, status, source and caller selection preservation); the historical evidence column stays dated history.
  - **Source review R1 corrections (`1f46d2a3`):**
    - **F1:** all three callers keep `kind: "unspecified"` products as unknown, selectable proposals. Only a declared `/2` schema is read as a contract outcome.
    - **F2:** a selected product's own facts govern its dependent outputs.
      - The renderer clears the previous size sketch on selection. An unknown-size product is not drawn ("Selected product size unknown: pattern not drawn"), and a size the user picks afterwards is labelled as their sketch, not the product's size.
      - A selected product's bullnose count uses only its listed matching bullnose part or `bullnose_length_in`. When neither is listed, or bullnose is listed as not available, the count prints as unresolved.
      - Without a selected product, the renderers' 8" piece and the guide's tile-long-side piece are labelled "assumed".
      - The guide no longer clamps looked-up sizes to 1–24": a 24"×48" product is calculated as 24"×48". The pattern grid is not drawn below 1".
      - The user's trim and waste choices are unchanged.
    - **F3:** when the backend is unavailable, its reason, "link not opened", conflicts and guidance stay with the offline suggestions in the renderers. The guide keeps SKU, source URL, thickness, matching trim parts (with metal conflicts), source trim suggestions and invalid fields, and shows brand, SKU, parts and unknown fields. Its choice buttons add SKU and size, so same-name products are distinguishable.
    - **R2 follow-up:** the guide keeps the chosen product as committed state (`tileSelected`), separate from lookup attempts. A later failed, ambiguous or unapplied lookup no longer changes the chosen product or its bullnose count (known or unresolved); only "Use this tile", a preset or a typed size changes it. Both renderers match a bullnose part on its type and name together, so a part typed "edge" but named "…bullnose…" counts.
    - **Checked:** headless browser, lookup endpoint mocked, no real lookup.
      - 33 of 33 focused checks pass, covering the R2 lifecycle and type/name matcher cases, unspecified kind, missing schema, size cleared and unknown-size label, sketch label, unresolved/assumed/12" bullnose, 24"×48" unclamped, SKU-distinguished candidates, and the reason and link fact kept with offline suggestions.
      - The earlier R1 checks still pass.
      - The K-S4 printed guide is byte-identical to the previous head except for its source stamp: EN+ES complete, 19/19.
- **Why:** root decision (P5 amendment, product lookup fact integrity) and oversight plan R1 `ec3e3c9b`.
- **Checked** (headless browser, lookup endpoint mocked; no real lookup or model call): all 3 callers keep the selection on no-match, unavailable, legacy, appliance and an unapplied match; offline suggestions only on a positive match; "Use this tile" sets the known fields and leaves box/bullnose unknown (no 10 sq ft / "available" carry-over); an unrelated photo leaves the guide's tile unchanged; the metal conflict is visible. K-S4 printed guide still complete EN+ES.

## 2026-12-04 — P4 S3 kitchen K-S4: printed guide bound to the plan data

- **What:**
  - **Data handling:** the K-S4 range-wall guide validates one plan input and applies it all-or-nothing. That covers 20 dimension, appliance and band facts plus the model names. A missing hold list or field rejects the input through `U4PlanNav.rejectPlanData`, and the guide keeps the last accepted revision.
  - **Fact strip:** it leads the printed hold bar on every sheet. It shows the revision, each fact with its verify/provisional status, the run verdict, model notes and holds.
  - **Conclusions recomputed from the facts:** run vs wall (scribe or over), hood clearance against the range maker's minimum and maximum, the lower/upper block bands, the 1-gang box band, and the tile area. Unknown inputs print "measure on site", "≈" and "unresolved". A dragged hood height is a labelled what-if.
  - **Drawings:** the elevation, chimney cutaway and tile wall carry geometry markers, so their proportions are checked. Studs are drawn relative to the centreline.
  - **Model-specific sheets** (bracket/chimney/duct/box, Viking gas limits) print "not reconciled" when the data names another model or value.
- **Producer:** K-S4 `fact_bindings`, `ks4_derived_states`, string holds bound by position, the `#u4gBody`/`#u4gHoldStrip` observer scope, `baseline_literals`, and bare-fraction parsing.
- **Checked:**
  - repo data, an asymmetric run longer than a 64" wall with a new ceiling and hood, an unknown wall and hood height, another hood model, and a too-low hood: all complete, with each printed conclusion equal to the producer's recomputation;
  - a missing hold list: rejected;
  - browser: accepted, rejected and failed refresh each report correctly.
- **Review R1 corrections (d1b98783):**
  - **F1:** the hood box band in the drawing, the Step 3 status and the key-facts row now use the same derived record as the fact checks. An unknown hood height or box band prints "≈… (unresolved)" with Step 3 UNRESOLVED (amber), never PASS; a band outside the hood's range prints CHECK. An accepted zero floor build-up stays zero (`effectiveFloorT`).
  - **F2:** the producer prints authored key/value rows outside the crew slots (e.g. key-facts: pressure test, anti-tip, box 1" proud for tile) as a two-column table under their title, in authored order; they count as printed items (K-S4 now 19/19).
  - **F3:** K-S4 opts into the 8pt print minimum (`min_text_pt`); the box sub-label moves to two lines.
  - Checked: repo data, box band 90–96 (prints 90"–93" + PASS everywhere), unknown hood (≈83"–86" unresolved), zero build-up (subfloor = AFF): all complete EN+ES, 5 sheets, 19/19.
- **Known boundary:** the hidden blueprint renderer (ks4-renderer.js, S2) still loads the local data file on its own. It is not printed, and only the printed guide's acceptance counts.

## 2026-12-04 — P4 S3 attic: fire-rating gate from the plan data

- **What:** the attic guide reads the ceiling fire-rating gate from `enclosure_rules.fire_rating_gate` in the plan data. With the recorded `CLEARED_UNRATED_1906_LANDING_CEILING`, the hold strip, framing subtitle and pre-cut check 2 say "unrated ceiling; measure joist bay B before cutting", not "confirm fire-rating". A missing or unknown gate stays a hold, and the on-page buttons are a local what-if. The producer recomputes the gate (`fire_gate`) and checks the printed state.
- **Why:** Tisa's ruling RUL-20261202-03 (attic SPEC: Gate 1 cleared); 405 observed the stale line in the first published pair.
- **Print composition (delivered PDF review R1, 79f39a12):**
  - AH-04 checks print the title in bold over its explanation. The guide marks `u4h-check-title` and `u4h-check-desc`, and the producer keeps that boundary.
  - The attic opts in to a wider drawing column (`diagram_ratio` 2.3).
  - **Minimum printed text (review R2, root's ≥8pt decision):** a plan may declare `min_text_pt`; the attic declares 8.0. The producer raises the sheet's HTML text to that size. A print-time script measures each drawing's fitted scale and raises any SVG label that would print smaller, recording the result in the manifest (`min_text`). The attic map, framing and lid labels are laid out for that size: two-line map title, rotated Laundry label, one closet label above its box, wider equipment labels, a larger compass, a two-line walkway ribbon, and AH-02/AH-03 captions moved clear of the drawings. Geometry and content are unchanged.
  - The cable-guard label moves to two lines in the hallway, clear of the room and landing labels.
  - Other plans keep their layout; the dining HTML is byte-identical.
- **Fire gate status (review R2):** the guide and the producer use one explicit table of supported statuses. Only `CLEARED_UNRATED_1906_LANDING_CEILING` clears the gate; any other value, including `UNRATED_PENDING_CONFIRMATION`, stays a hold.
- **Fire wording:** the fire-door alternatives (lid hardware, lumber list, framing notes) also follow the data's fire-rating gate.
- **Checked:** EN and ES complete, 4 sheets, 19/19 items; smallest printed text 8.0pt (HTML and SVG) on both. Repo data complete, printing `non_rated` with 0 "confirm fire-rating" phrases. The gate-missing case is complete and prints `hold`. The merged guide (88e2be0) is incomplete under the new check.

## [2026-12-04 — Attic printed guide bound to the plan data; producer checks the printed slots (P4 S3, `jg-gcl.61.4`)]
- **What:**
  - `plans/attic-hatch/attic-human-guide.js`: a declared fact adapter (hatch clear width and length, walkway minimum width, platform, attic height, joist bay B, active holds, data revision). The guide's text, checks, KPI cards and true-scale map (hatch box, walkway band, platform) now state these from the accepted input, in EN/ES/RU. The walkway width stays its own field when it shares a number with the hatch width. A `null` input prints "measure on site" and draws the hatch dashed. A refresh applies one revision to all facts together, or keeps the previous values and says "Not refreshed".
  - Photo wording in the attic checks and quick card: mark-out is the hold; a photo is requested, not required.
  - `plans/vendor/u4-plan-nav.js`: a new optional `onRefreshFailed` callback; a refresh that loads no plan data now says so instead of "Plan view is already up to date".
  - `tools/generate_static_plan_pdfs.py`: `fact_bindings` for attic-hatch, read back from the printed view (`data-u4-fact`, `data-u4-hold`, `data-u4-geom`, sheet text) and compared with the served input; results in each manifest's `printed_fact_check`. The attic sheet title and kicker no longer hard-code 24" × 36".
- **Why:** root's S3 decision (`P4-S3-ROOT-DECISION.md`): the printed guide must show the accepted facts, checked in the printed output rather than by the guide's own report.
- **Review R1 corrections (`P4-S3-ATTIC-SOURCE-REVIEW-R1.md`):**
  - Conclusions that depend on the facts now come from the same input. The proposed wood kit (data) counts as reconciled only with the clear opening it was proposed for (R6: 24" × 36"); otherwise the guide says "not reconciled: re-derive before cutting". The joist bay gate (B equal to the kit width fits, wider needs side backing, narrower needs a header) uses the measured B from the data; a local what-if is labelled and never outlives a new measured value. Furnace pass and clear margins are recomputed from the furnace width and depth in the data. The walkway route uses the platform and furnace depth from the data. An unresolved platform is drawn dashed.
  - A missing `active_holds` list rejects the input; an explicit empty list means no holds.
  - Shared nav: a page that refuses a loaded payload calls `U4PlanNav.rejectPlanData(reason)`. The shared revision, context and print stamp then stay on the last accepted payload, no other component applies it, and the toast says "loaded but not accepted".
  - The producer recomputes the printed conclusions (kit state, bay decision, furnace pass) and the margins from the input and compares them with the printed page.
- **Review R2 corrections (`P4-S3-ATTIC-SOURCE-REVIEW-R2.md`):**
  - The walkway route keeps track of whether its inputs (hatch width, platform size, furnace depth) are known. If any is unknown, the drawn route is labelled provisional (≈ length), sheet counts are approximate, and no 20 ft verdict is printed.
  - The framing drawing is now proportional: kit, clear opening and furnace come from the data at one common scale, with unknown sizes dashed and marked. Joist lines are drawn only once bay B is measured.
  - The producer also checks the route verdict (unresolved when a route input is unknown; otherwise it must agree with its printed length) and five framing ratios.
- **Checked:** attic with repo data and with the 26.75" width case are both complete, with the hatch slots and drawing at 26.75 and the walkway at 24; a `null` width prints unresolved; an input missing a declared field is incomplete and the sheet says "Not refreshed". Next/Back reaches all 4 steps in order; refresh applies a new revision and a failed refresh is reported. All six plans previewed once (shared nav changed): attic and dining complete, the other four preview only.

## [2026-12-04 — Printable plan PDFs: declared input, per-pair manifest, issue only when complete (P4 S2, `jg-gcl.61.4`)]
- **What:** `tools/generate_static_plan_pdfs.py`
  - renders offline from a declared input (repo `content/data/` at the recorded commit, or `--snapshot`), replacing the test mock that answered backend calls with success;
  - writes `<base_name>.manifest.json` per EN/ES pair: input bytes actually read, rendered data revision, selected versus printed items, `complete`/`incomplete`;
  - prints the data revision and "printed offline" on every sheet, in place of the old footer slogan;
  - replaces `documents/` and `wiki-pdfs/` only when every requested pair is complete, and leaves the issued files untouched otherwise;
  - retires `--sync-smb` (project copies go through the pipeline's validated publication step).
- `plans/generate_official_pdfs.py` (an unstaged second producer of superseded 2026-11-20 names, with no code callers) is removed; git history keeps it.
- **Why:** P4 S2 of the plan creation and test repair plan (companion `Plan-Publication-Route-Assessment-R2` `e19b30b4`; root amendment in `P5-WIKI-PRODUCT-AND-EXECUTION-AMENDMENT.md`).
- **Review R1 corrections:**
  - **Acceptance:** a pair is complete only if each plan renderer reports it applied the read input at its revision (`window.U4AcceptedInput`, added to the six plan renderers after their existing identity checks; hvac and murphy gain an `element_id` check), and the input has Spanish wherever it has English.
  - **Manifest:** binds the renderer, shared-script and producer hashes, plus the scope and editions.
  - **Publication:**
    - `--out-dir` inside `documents/` or `wiki-pdfs/` is refused;
    - issuing writes the whole set with readback and restores every changed file on failure;
    - the issued manifests are written last.
- **Review R2 corrections:**
  - **Printed view:** only acceptance by the component that is printed (the guide in `#u4hBody`, recorded as `printed-guide`) counts.
    - The five plans whose visible guide still shows built-in content (attic, both kitchens, hvac, murphy) are preview only until S3 connects their guides to the data. Their sheets say "PREVIEW, not issued".
    - dining-subpanel's guide applies its data and can issue.
  - **Inputs:** each repo input is read once, and those exact bytes are hashed, checked and served.
  - **Destinations:** staged outputs and issued destinations are checked after resolving symlinks. A stage path resolving into `documents/` or `wiki-pdfs/` is refused before rendering, and an issued destination that is a symlink or resolves outside them is refused before publishing.
  - **HVAC data:** the 5 missing `label_es` (movable nodes) are added to `content/data/hvac-layout-plan-data.json`.
- **Not changed:** S1 pagination and item counts; the issued PDFs in this commit (none regenerated).

## [2026-12-04 — Verification photos are requested, not required (`jg-gcl.61.3`)]
- **What:**
  - **Home "This week":** the hold card ("Open-Wall Verification Photos Required") becomes a request in EN/ES/RU, and states that required inspections and holds still apply.
  - **Electrical page:** the open-wall photo becomes "if you can"; the hatch hold is kept.
  - **Spec §2.11:** gains the photo rule and the state of the backend legacy hold (405 is removing it).
  - **F-26, style guide (final step, check slot, crew needs) and backend runbook (Lane A, step 2 heading):** these stop treating photos as gates.
- **Why:** Tisa, 2026-12-04: "verification photo should be requested in the instructions as part of the checklist, but remove it as a requirement" (Todoist-Reporting-Test-Contract-Addendum-R2 9214be45).
- **Conformance R1 residuals:** photo prerequisites in maintained page sources are replaced by the actual check, with the photo requested, in EN/ES/RU:
  - Home (`en/es/ru.md` holds and the tile step; the `this-week` tile card);
  - Bathroom (rough-in close; tile after window and waterproofing checks);
  - HVAC and Electrical-RU (hold notes, checklist);
  - Kitchen (mockup reconcile, close-in hold, checklist);
  - Kitchen sink north and laundry checklists;
  - Roadmap "don't" column;
  - Attic access;
  - the Project Planning decision text.

  The real holds (joists, route, PG&E, inspections, rough-in sign-off) are kept. The generated `index.html` was read back with 0 remaining prerequisite phrases.
- **Evidence:** `build.py --check`; `fast_preflight` ok. No test asserts the old card text.

---

## [2026-12-04 — P5: product specification, help and agent docs (`jg-gcl.61.3`)]
- **`docs/PRODUCT-FEATURES-AND-CONTRACTS.md`:**
  - **Header and authority:** the header names the repo as source and the project copy as byte-identical; PIDs and test counts are replaced by runbook and health-endpoint pointers.
  - **§0 opening:** who it is for.
  - **§0.2:** the content model (governing facts → builder plan → DIY teaching units → onsite steps), with per-plan source routes.
  - **§0.3:** status vocabulary (intended / implemented / deployed / verified / known limits). "Live & Verified" now reads *Deployed*.
  - **§1:** a dated current-evidence table (2026-12-04), with W1/W2/W3 and live audio marked pending.
  - **§2.2:** a voice capability and limits table.
  - **§2.4:** the input-to-outcome lifecycle; triaged ≠ done.
  - **§2.10:** access.
  - **§2.11:** the settled PM operations contract.
  - **§3 rules 12–13:** honest action results; Subpanel wording.
  - **§4:** maintenance and release, with rollback by release receipts.
  - **History:** the 2026-11-29 rollup moves here.
- **Help:** Home "How this wiki works" in EN/ES/RU (`content/pages/home/about.*.html`), using the deployed button labels, plus a "How this works" link in the AI Helper dialog. No new menu item.
- **Agent docs:**
  - `content/README.md` gains "Where a change belongs".
  - `README.md` states source versus copies.
  - Repo rule 3 (`AGENTS.md` / `CLAUDE.md`) is updated for Subpanel wording.
  - The P5 draft `d3a81b63` (builder → DIY → onsite; 1:1, page-count, title-block, word-limit and publication-evidence contradictions) is folded into the style guide and backend docs.
- **Subpanel wording (Tisa: one subpanel, so call it Subpanel):** 662 display-text replacements in 74 repo files (content pages and data, plan renderers, the template, docs, the PDF generator titles, and test/checker messages). "Dining Subpanel" / "Subtablero (del) Comedor" become "Subpanel" / "Subtablero". `build.py` maps retired `D04` to "Subpanel". Plan ID `dining-subpanel`, element IDs, file names and circuit/equipment identifiers are unchanged. History sections and `CHANGELOG.md` are kept as written. Published PDFs are not regenerated here; they are re-rendered at publication. The governing project records with the old wording go through their owners' routes.
- **Todoist (Tisa, 2026-12-04):** spec §2.11 states the human-trigger policy and the current implementation gap (`stage_new_task` has no trusted human binding yet; containment is 405's).
- **Root conformance R1 corrections (P5-CONTENT-CONFORMANCE-R1):**
  - **F1:** the reviewed P4 S1 producer is merged in, so the documented `--only`/`--out-dir` preview exists. The README PDF route points to it, with the older generator named as a compatibility route.
  - **F2:** the legacy plan-lookup aliases (`dining subpanel`, `subtablero comedor`) are kept beside the new ones; display text stays Subpanel/Subtablero.
  - **F3:** the blanket verification gates and the "exact 2-page" and "strictly 1:1" wording in `AGENTS.md`/`CLAUDE.md`, the style guide, `README.md` and spec rules 9–11 are replaced in place by impact-based checks, legibility pagination and true proportion. Enforced hooks are unchanged.
  - **F4:** the §2 evidence column is labelled historical; F-06/F-32/F-34/F-36 carry dated **Now** notes; the lifecycle row no longer says "Finalizing Tonight".
  - **F5:** the backend runbook and the README name the repo as source and the project file as a derived copy; the spec names Beads, not this document, for task state.
- **Why:** P5 content plan r2 13cd6469 accepted with constraints P5-6D-1..4 (P5-WIKI-CONTENT-PLAN-ACCEPTANCE 10a97fdd).
- **Evidence:** `build.py --check`. Help block rendered at 390 px and 1440 px in EN and ES, with no horizontal overflow; dialog link labels checked.
## [2026-12-04 — P4 S1: printable plans paginate instead of truncating (`jg-gcl.61.4`)]
- **`tools/generate_static_plan_pdfs.py`:** removed every count and length cap on printed content: actions (10/8), tables (2) and rows (23), cabinet cards (20), fallback notes (8/7), KPIs (4/3), and the `word_cap` cuts on holds, crew slots, actions, cells and subtitles. Removed the 5.55pt compact table and the rule that hid crew slots/actions/KPIs on tall-table pages. An in-page paginator moves overflow (whole blocks, list items or table rows with a repeated head) to continuation sheets that repeat the header and hold bar, then renumbers the sheets. The run refuses a PDF if any block still overflows, or if the printed item count differs from the selected source count. Drawing header: "true proportion, fitted to the sheet (not to print scale)" instead of "1:1 Scale Drawing". New `--only <plan_id>` and `--out-dir <dir>` options give a preview without touching published files.
- **Root review fixes (P4-S1-SOURCE-REVIEW 6e807a99):**
  - **Notes:** notes are no longer dropped for length (≥520 characters) or hidden when a sheet has actions or tables. A note is left out only when its whole text is already printed on that sheet (R2 fix: no minimum length or remainder threshold). Any note with content of its own is kept complete and counts toward the selected-item check.
  - **Scale wording:** printed output never claims a print scale. Drawing text, `aria-label`/`title`/`desc`, sheet titles and the KS4/kitchen document titles and kickers say "true proportion" instead of "1:1 scale".
- **Why:** companion plan-creation repair plan R1 (T3) and addendum I3: the generator cut actions, holds and schedule rows before anyone could inspect them.
- **Evidence:** preview of dining-subpanel and kitchen-floor-plan, EN and ES. Dining-subpanel: 3 steps → 4 sheets (the 20-space schedule continues onto one sheet), 44/44 items. Kitchen-floor-plan: 7 sheets, 25/25 items. Pages were inspected directly. Published PDFs are not regenerated here; that happens through the maintained publication route (P4 S2).
## [2026-12-04 — P5 W2/W3: embedded Ask keeps the question; standalone helper reports only what it can do (`jg-gcl.61` P5)]
- **W2 embedded cold-start Ask (`src/template.html`, `index.html` rebuilt):** a question forwarded from an embedded plan without a trusted tap no longer calls `startGeminiLiveSession(null)` (which returned silently). The question stays in the ask box with an EN/ES hint: tap ↑ for a written wiki answer (existing text-first route) or Start voice. Start voice sends it only if the box still holds that exact text; a connecting session queues it; a trusted tap starts as before. No synthetic-gesture exception. Pin "Ask" status now says "Opened in AI Helper", not "Sent".
- **W3 standalone plan helper (`plans/vendor/u4-live-ai-widget.js`):** declares to Gemini only the 13 tools this page handles (filters the shared setup); `open_document`/`focus_section`/`go_to_document_page`/`load_pm_skill`/`apply_pm_action` and unknown names return `ok:false`, `UNSUPPORTED_ON_STANDALONE_PLAN`, `performed:false` instead of `ok:true` with context. Parent-shell handlers unchanged.
- **Root source review R1 fixes:** (1) an owned question stays in the box until the live session actually sends it. A token/mic failure or cancel puts it back, never over later typing (`settleAskDraft` / `restoreUnsentAskDraft`). (2) Tool declaration and dispatch share one capability list read from the page's real controllers. On bathroom-tile (no `applyChange`), a non-zoom `update_plan_state` returns `performed:false`, and zoom works. (3) R2 fix: an explicit controller `false`, or `{ok|success|applied: false}`, now returns `PLAN_REJECTED_CHANGE` with `performed:false`. State objects and the legacy `undefined` still count as success, and the zoom fallback is reported separately (`controllerApplied` / `zoomApplied`). `sendPromptToLiveAgent` now returns true/false, and the draft settles only after a local send.
- **Why:** companion wiki feature assessment R1 (W2, W3) via root P5 amendment. **Evidence:** build `--check` up to date; bounded node check of the changed functions 21/21 after the review fixes. Real-page capability read on bathroom-tile and kitchen-electrical. Live voice/question events not yet performed (pending rows under root).

---

## [2026-12-02 — Pre-Push Zero-SHA Delete-Ref Fast Path & Contract Rule 11 Zero-Skip Parity (`unit4-bjp`)]
- **`pre_push_gate.py` Remote Branch Deletion Fast Path & Rule 11 Contract Sync (`unit4-bjp`):** Added `is_pure_delete_push()` (`tests/test_fast_preflight.py`) so `git push origin --delete <branch>` (`local_sha == "0"*40` across all ref lines) skips the 90s 9-gate browser/PDF suite while normal pushes, mixed push+delete payloads, malformed lines, and manual TTY invocations run all 9 fail-closed gates. Synced §3 Rule 11 (`Fail-Fast Post-Deploy Live & Completion Verification — Zero Skip Masking` with `--require-zero-skips`) into `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` matching SMB `work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md` 1:1.

---

## [2026-12-02 — Full-Plan `1:1` SVG, Secondary Renderer, Printable Playbook & Seed/Airlock Parity (`unit4-xbp`)]
- **Interactive Plan `1:1` SVG & Secondary Renderer SPEC Parity Across All `10/10` Plans (`unit4-xbp`):** Removed the false `SUBPANEL #13` box from `#plan:bathroom-electrical` Step 1 and BE-01, drew the physical `4-11/16"` square metal `JB-BATH` ceiling splice box at `12-1/2"` E × `15"` S with `1×2` wood furring attic cable guards, fixed `BSW` `55-13/16"` East-pier centering (`32-5/8"` net pier, zero dimmers) and `B20` `4"×1-1/2"` octagon boxes; un-mirrored `kitchen-electrical-renderer.js` (`FACING EAST` Kitchen & `FACING WEST` Dining) and `kitchen-floorplan-renderer.js`; unified bare-subfloor (`+t`) vs. finished-floor geometry and labels in `kfp-human-guide.js`; rebuilt `#plan:dining-subpanel` Step 1 into uniform `1:1` elevation (`2.45 px/in`) + `1:1` top-down stud-bay section (`9.0 px/in`) with `80A / #4 AWG Cu` (`1"` EMT) feeder lock; wired atomic live-refresh validation, reduced `1/16"` `fmtFrac(v)` carry, dynamic cabinet/hood/blocking/outlet/centerline geometry (including coupled `ks4-renderer.js` hood width and Step 5 `counter + 8"` `W1`/`W2` outlet height), and active AFF vs. subfloor (`+t`) crew instructions across `ks4-5step-guide.js` and `ks4-renderer.js`; and synced Dec 2 unrated 1906 landing ceiling (`3/4"` lid + foam gasket kit) and `LG WKG101HVA` (`16A` combined vs. `10A+15A` C-10 check) across `#plan:attic-hatch`, `#plan:hvac-layout`, and `#plan:murphy-door`.
- **Printable `_EN.pdf` / `_ES.pdf` Playbook Sync, Canonical Seed Deduplication, Vendored Offline JS & Public Todoist Airlock (`unit4-xbp`):** Updated `BE-01`, `BW-05` (`5` exact pages, `32-5/8"` pier math), `Wall-Trim-Plan_R3_EN`, `KE-01..02` (`E-U2` `24"–54"` N, orthogonal `#2/#5/#6/#9`), `E-01..E-06` (`Rev R9.3` `80A` feeder, deduplicated directly in `wiki-pdfs/`), and all `12` static PDFs (`DS`, `KS4`, `KF` `7` `1-Wall-Per-Page` sheets, `AH`, `HV`, `MD` EN/ES via in-process Playwright). Deleted all `15` duplicate `plans/*.json` seeds in favor of `content/data/*.json`, vendored `plans/vendor/marked.min.js` & `purify.min.js` locally, added repo `AGENTS.md` / `CLAUDE.md` visual rubric + zero-tempfile `build.py` checks, and scrubbed embedded Todoist `cardsById` records, task URLs/IDs, crew names, and scheduling prose from `content/data/todoist-mirror.json`, `content/data/project-planning-decisions.js`, and `content/pages/*`.

---

## [2026-11-30 — Attic `1×2` Wooden Cable Guard Strips (`CEC 334.23 / 320.23(A)`), Global 6-Surface Specialist Rollout & Visible `specialists/` Directory (`unit4-d5q`)]
- **Attic `1×2` Ordinary Furring Lumber Cable Guard Strips Across All Electrical Plans, Specs, BOMs, Printable PDFs & C-10 Calculator (`unit4-d5q`):** Added Tisa's locked Attic cable-guard rule (`CEC 334.23 -> CEC 320.23(A)`: ordinary `1×2` wood furring guard strips screwed into ceiling joists alongside exposed attic cables near the `24"×36"` hatch, `24"` walkway, and `30"×30"` furnace platform, standing at least as high as the cables for physical protection while the NM-B jacket provides electrical insulation; `0` roof screws) across `electrical/SPEC.{md,es.md}`, `electrical/CHECKLIST.md`, `UNIT4-FIELD-ELECTRICAL-GUIDE-HANDBOOK.md`, `attic/{SPEC,CHECKLIST}.md`, `UNIT4-PHYSICAL-INVENTORY-LEDGER.{json,md}` (Lowe's `#4511` untreated furring strips, `to_measure_verify_stock`), all `4` canonical JSON seeds (`whole-unit-electrical-master-data.json`, `kitchen-electrical-plan-data.json`, `bathroom-plan-data.json` `MAT-ELEC-GUARD-1X2`, `attic-hatch-plan-data.json`), interactive guides (`#plan:kitchen-electrical`, `#plan:bathroom-electrical`, `#plan:dining-subpanel`), `#electrical` page/checklist, `18` EN/ES printable PDFs, and `cec_box_fill_and_clearance_check.py` (`attic-guard` CLI + `:8443/api/unit4/mcp` `unit4_run_calculator` `11/11` TDD tests `OK`).
- **Global 6-Surface Specialist Exposure & Visible `specialists/` Front Door (`unit4-d5q`):** Added visible `specialists/00-START-HERE-SPECIALISTS-AND-DOCUMENTATION.md`, installed global Antigravity plugin `~/.gemini/config/plugins/tisa-renovation-specialists` (`v6.0`), `69` Ring-1 `~/.claude/agents/*.md` profiles, and `68` `~/.codex/agents/*.toml` profiles across both MacBook Pro and Mac mini, wired `Handy John/.agents/skills.json`, and synced all 5 canonical documentation layers in place (`ADOPTION_LAYERS_OK`).

---

## [2026-11-30 — `13/13` Usability Gate (`rev017`), `#home` Focus-This-Week Snapshot Schema, Onsite-vs-Backend Airlock & Regular-vs-Plan Parity (`unit4-83x`)]
- **`#home` Focus-This-Week First + Snapshot Summary Cards & Onsite-vs-Backend Airlock (`rev017`, `unit4-83x`):** Rebuilt `content/pages/home/this-week.{en,es,ru}.html`, `content/pages/home/{en,es,ru}.md`, and `src/template.html` so **`#u4-home-focus-week` (`Focus This Week — Onsite Snapshot`)** is strictly the **first** block on `#home` (`2`-column / mobile-stacked `.u4-snapshot-card` summary cards `<= 28` words each with direct `Open Plan →` & `Print PDF ↗` buttons), followed by `#u4-home-holds-week` (`Active Holds & Scheduled Deliveries`), moving `#u4-home-plans-strip` strictly below both. Purged backend PM/purchasing/quote/store-return/assignment/Todoist clutter across `#home`, `#kitchen`, `#bathroom`, `#roadmap`, and `#hvac`, codified permanent rules across `docs/FRONTEND-STYLE-GUIDE.md` ↔ `work-control/UNIT4-FRONTEND-STYLE-GUIDE.md`, `AGENTS.md`, `unit4-ux-ui-and-usability/SKILL.md`, and `unit4-wiki-lead/SKILL.md` (`st_ino` preserved), and enforced fail-closed `home_rhythm` + `BACKEND_CLUTTER_RE` checks in `tools/usability_editorial.py` (`24/24` unit tests `OK`).
- **True Regular-vs-Plan Desktop/Mobile Parity, WCAG Dark-Mode Contrast & `9/9` Fail-Closed `pre_push_gate.py` (`rev017`, `unit4-83x`):** Kept `nav#rail` (`240px`) docked open beside `#u4PlanShell` (`left: 240px`) on desktop (`>= 761px`) with Genie collapse/expand, aligned mobile Row 1 `#u4hSidebarBtn` (`☰ Menu`, `>= 36px` tall) at the top-right (`x=311, y=7`) with `genieIn`/`genieOut` drawer, eliminated mobile sibling-pill clipping and duplicate `.u4h-tab-nav-shell` stepper bars, pulled all interactive plan primary `1:1` SVGs above the `540px` mobile fold, fixed all `52` dark-mode contrast failures (`var(--panel)` ink on `var(--accent)` + `#u4hPdfBtn` specificity fix), resolved `bathroom-electrical` Step 1 `viewBox` clipping and `kitchen-electrical` Step 1 `#9` orthogonal routing + `HD-1`/`RG-1` badge spacing, restored `4/4` `test_wiki_repair_dom.py` checks (`#roomTechnical`, zero duplicate `#sec-details`), declared `Pillow>=13.0.0` in `requirements-dev.txt`, and wired `test_wiki_repair_dom.py` + `tools/usability_gate.py` (`13/13 PASS` with non-update Pillow pixel comparison) into `tools/pre_push_gate.py` (`9/9` fail-closed gates).

---

## [2026-11-30 — Genie Sidebar on Desktop, Mobile & All `10/10` Interactive Plans + Checklist/Seed Scrubber (`rev016`)]
- **Genie Sidebar on Desktop & Mobile + Full Navigation Bar on All `10/10` Interactive Plans (`rev016`):** Added `@keyframes genieLeftIn` / `genieLeftOut` sidebar collapse/expand on desktop (`#desktopRailBtn` + `#railGenieCloseBtn`) alongside mobile `#menuBtn`, elevated `body.u4-in-plan nav.rail.open` (`z-index: 9610`) over `#u4PlanShell` via `u4:toggle-rail` `postMessage`, and shipped **`☰ Sidebar`** (`#u4hSidebarBtn` + standalone `#u4hStandaloneRail` Genie drawer on `?standalone=1`) across all `10/10` interactive plans, verified end-to-end by Playwright `test_08_genie_sidebar_desktop_mobile_and_interactive_plans`.
- **Root-Cause Seed Date/Crew Scrubber & Checklist Parity:** Added `sanitize_plan_seed_obj()` in `work-control/sync_status_and_plans.py` so `reconcile_plans_site_state()` never leaks volatile calendar shift dates or crew names from `SPEC.md`/`CHECKLIST.md` into `*-plan-data.json`, and synced `electrical/CHECKLIST.md` (plus ES/RU `checklist.json` `#12 SMOKE-LT`), `bathroom/CHECKLIST.md`, `kitchen/CHECKLIST.md`, and `STATUS-NOW.md` (`st_ino` preserved).

---

## [2026-11-30 — Human-Readable Interactive Plans Overhaul (`10/10` Plans, Side-by-Side Wire Cards, 2-Column Spec Grids & Fail-Closed Readability Gate — `unit4-kmg`)]
- **Human-Readable Interactive Plans Overhaul Across All `10/10` Crew Guides (`unit4-kmg`, `?v=rev015`):** Replaced dense comma-stuffed bullet paragraphs, tiny ALL-CAPS shouting headers, engineer shorthand (`Cu NM-B`, `>=`, `<=`, `w/`, `0 ft 14/3`, `42 cu in`, `1A./1B.`), and multi-room `JB-*` clutter across `kitchen-electrical`, `bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`, `dining-subpanel` / `whole-unit-electrical`, `kitchen-west-ks4`, `kitchen-floor-plan`, `murphy-door`, `attic-hatch`, and `hvac-layout` with calm sentence-case headings (`Where to Stand`, `Wire & Boxes for This Step`, `Steps`, `Watch Out:`, `Ready for Next Step:`), side-by-side `.u4h-wire-card` wire cards (`YELLOW 12/2 · 20A` vs `WHITE 14/2 · 15A` with right-aligned cut-length pills and dark-mode contrast tokens), and 2-column `.u4h-kv-row` spec grids while preserving `100%` of inline physical measurements, safety holds, and open-wall photo gates. Removed duplicate `↻ Refresh` buttons and redundant `Drag ⊕` banners below `#u4hTopbar`, reconciled the 3 QA copy checks from `2026-11-30_U4_Wiki-d3752c5-release-QA.md` (`whole-unit-electrical-master-data.json` `7`-box EN/ES prep parity incl. `JB-SMOKE-LT`, Spanish Kitchen continuous `53"–121.5"` East riser callout, and `kitchen-west-ks4-plan-data.json` staging-only hold copy), regenerated all `20/20` static printable EN/ES PDFs, and wired `tests/test_interactive_plan_readability.py` (`<= 320w` EN / `<= 355w` ES per step, `<= 26w` EN / `<= 30w` ES per block, zero comma-stuffed soup) into Gate 8 of `tools/pre_push_gate.py`.

---

## [2026-11-30 — 1:1 Static Printable Plan PDFs (`20/20` EN+ES Across All `10/10` Plans) + Top `← Prev` / `Next →` Tab Arrow Navigation (`unit4-4f8`)]
- **1:1 Static Printable Plan PDFs (`EN` + `ES`) & Direct 1-Click Print/Open PDF UX Everywhere (`unit4-4f8`):** Added `tools/generate_static_plan_pdfs.py` and published clean landscape Letter static printable `_EN.pdf` & `_ES.pdf` reference plans (`1:1` vector SVGs, zero web UI controls, zero `$` pricing, zero `"D04"`, zero hardcoded crew names/dates, scannable QR + rev stamp) for all `6` plans that previously lacked dedicated current static PDFs (`Dining-Subpanel_Breaker-and-JBox-Plan_RevR9`, `Kitchen_West-Range-Hood-Plan_RevR4`, `Kitchen_Floor-and-Cabinet-Plan_RevR4`, `Attic_Hatch-and-Walkway-Plan_RevR6`, `HVAC_Furnace-and-Duct-Plan_RevR5`, `Laundry_Murphy-Bookcase-Door-Plan_RevR3` — completing `20/20` static PDFs across all `10/10` active interactive plans in `documents/<room>/`, `wiki-pdfs/`, and SMB `<room>/`). Wired `#u4hPdfBtn` (`Print PDF` / `Imprimir PDF`), inline top `🖨️ Printable Static Plan: [Open / Print Plan PDF (EN) ↗] [ES PDF ↗]`, `#home` quick-launch pairs, left sidebar `PDF` badges, `#doc:` viewer `🖨️ Print / Open Static PDF ↗`, `packets.json`, and all room `documents.json` files.
- **Top `← Prev` & `Next →` Tab Arrow Navigation & Clickable Tab Chrome (`plans/vendor/u4-plan-nav.js` + `u4-human-guide-shell.css` `?v=rev014`):** Wrapped every interactive `[role="tablist"]` across all `10/10` plans in `.u4h-tab-nav-shell` with flanking `← Prev` / `Next →` buttons, live `Tab X of N · Click any tab or use ← / → arrows` counter, keyboard `ArrowLeft`/`ArrowRight` navigation, raised clickable tab borders, and surfaced `kitchen-electrical`'s 4 view tabs above the fold (`test_all_10_plans_top_tab_arrows_and_static_printable_pdfs` passing across desktop `1440px` & mobile `390px`).

---

## [2026-11-30 — Live Deploy (`a4a41b0`..`9aed00f`+): End-to-End Unfolded `KE-01..KE-05` Routes, `Rev R9.3` `15+5` & `7`-JBox Electrical Locks, Zero-Dimmer Bathroom `RevR4`, Fail-Closed 8-Gate `pre-push` & `50`-Source Gemini Notebook]
- **End-to-End Multi-Wall Electrical Playbooks & Focused Bathroom `RevR4` Guides (`Carbon`-Built, Beads `unit4-845`, `unit4-oaw`, `unit4-u0l`, `unit4-b47`):** Deployed unfolded continuous `East 126-1/4" + South 147"` L-elevation (`KE-02`), `Subpanel -> JB-KIT-WEST -> West` (`KE-03`), and `Subpanel -> SW-ENTRY -> JB-KIT-LIGHT` (`KE-04`) routes across `#plan:kitchen-electrical` and 5-page `1:1` `2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{EN,ES}.pdf` (`100%` full-card SVG scale, Spanish-localized internal SVG labels, Kitchen East `13"–27.5" N × 53"–121.5" AFF` steel-plate riser guard), `#plan:bathroom-electrical` + `2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{EN,ES}.pdf` (`BSW` zero dimmers w/ `Lutron MS-VPS2H` vacancy ON/OFF + Decora ON/OFF, `4"×1-1/2"` `15.5 cu in` metal octagon sconce boxes), and `#plan:dining-subpanel` (`15` active circuits incl. `#12 SMOKE-LT` + `7×` `4-11/16"` `42 cu in` owner Attic metal J-Boxes incl. `JB-SMOKE-LT` + `5` spares `#11, #17–#20`, `250-ft` `14/3` `#6240743` retained `on_site`).
- **Fail-Closed 8-Gate `pre-push` Hook, Repo-Versioned Completeness Validator & Incremental Deploy Policy (`unit4-wrv`, `unit4-yth`, `unit4-ctx`):** Hardened `tools/pre_push_gate.py` + repo-versioned `tools/check_interactive_plan_completeness.py` (`13/13` tests `PASS`) so missing `U4_SMB`, completeness, or airlock dependencies fail closed (`exit 2`), all `11/11` interactive plans (incl. `dining-subpanel` and `kitchen-west-ks4`) enforce zero crew names (`John`/`Ervin`/`Joel`/`Alex`/`Wilma`), zero weekdays, zero `Off-tailnet`, zero ISO `date:` props, and `EN`/`ES`/`RU` `JB-*` enumeration parity, and ready slices push immediately to `origin/main` once `8/8` gates pass (`UNIT4_LIVE_HEALTH=1` `15/15 OK`, `test_unit4_browser_e2e.py` `6/6 OK`, AG PM `3b859310` `GO LIVE VERIFIED`, OpenAI Codex `gpt-6-astra` `PASS` `0` Blocking, Consumer Gemini `50`-Source Notebook `PASS`).

---

## [2026-11-30 — Specialist Suites v2.0 Two-Ring Architecture (`F-36`), Unified `R6` Plugin, Quota Discipline & Baton-Pass Rollover]
- **Hierarchical Trade Specialist Suites `v2.0.0`, Two-Ring Unit 4 Decoupling, 18 Stdlib Calculators & Unified `R6` Plugin (`F-36`, Beads `unit4-dqo` / `unit4-ff4`):** Decoupled all `8` General Trade Suites, `22` Subspecializations, `22` `TradeResearchContext v2.0.0` packs, `22` unique dedicated craft playbooks (`0` shared placeholders), `18` Python 3.9/3.14 stdlib `--json` calculators (`100%` subspec coverage), and `69` reusable `.agents/agents/*.md` profiles (`207/207` reusable files `PASS` `specialist_suite.py validate` with `0` Unit 4 leaks and `overlay_removal_simulation_pass: true`), while preserving all `27` `unit4-*` skills and `49` verified `%PDF-` OEM manuals (`26` models in `unit4-appliances.json`), live `:8791` (`PID 66525`) `/api/unit4/specialist-support` + `/api/unit4/manuals` + `64KB` `/pm-skill` hydration, unshared `Unit 4 Specialization Notebook` (`8357fb12-0da7-4b24-ad21-eda98239c0cc`), and Tisa's `04:46–04:51 PT` locks (Bath `BSW` zero dimmers `MS-VPS2H`, `Dining Subpanel` `15` active incl. `#12 SMOKE-LT` via 7th Attic J-Box `JB-SMOKE-LT` + `5` spares, Kitchen East `53"–121.5"` AFF steel-plate zone) inside removable `work-control/project-context/unit4-context-overlay.json`; built `work-control/2026-11-30_U4_PM-and-Specialist-Suite_Plugin_R6.zip` (`391` files) and `work-control/notebook-sources-v2/` (`8` Master Handbooks) and documented the architecture in `UNIT4-BACKEND-ARCHITECTURE-AND-RUNBOOK.md §8` and `UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`.
- **Historical Post-Mortem & Architecture Record (`03 Audits/2026-11-30_U4_Session-Compaction-Quota-and-Baton-Pass-Architecture-Review_R1.md`):** Documented overnight token-burn root causes (`450k–479k` uncompacted parent contexts, `01:12 AM` 5-hour credit-window subagent pause, `agentapi send-message "/compact"` `<SYSTEM_MESSAGE>` limitation, and `:8787` `160 MB` JSONL CPU loop), locked Unit 4 model routing (**Neon / Frost / Argon** for lighter Antigravity work — **never `Flash`**; **Consumer Gemini** separate quota pool for independent review & code/manual research; backticked `@ag-*` handles in `#unit-4`), and handed off `SessionStart` auto-registration + `150k`-token Baton-Pass session rollover to Gateway Lead under Bead `jg-gcl.85`.

---

## [2026-11-29 — 3-Layer Guided Plans & Per-Trade PDFs, Software Product Hub, `to-triage/_done/` Gate, Usability Suite & John PM Plugin R5]

### Added
- **3-Layer Room Spec -> Wall-by-Wall Interactive Guided Plan -> Per-Trade Reference PDF Standard, Software Product Hub & `to-triage/_done/` Pipeline (`F-31`–`F-33`, John PM `R5 / v0.5.1`):**
  - Codified Tisa's **3-Layer Model** across `AGENTS.md`, `CLAUDE.md` (1:1 synced, Nov 9 Todoist hold purged across `CLAUDE.md`, `.claude/`, and `.agents/`), `START-HERE.md`, `docs/FRONTEND-STYLE-GUIDE.md`, `docs/BACKEND-ARCHITECTURE.md`, `docs/PRODUCT-FEATURES-AND-CONTRACTS.md`, and Unit 4 skills (`7` legacy `*-guide` stubs removed across all 6 surfaces): (1) **Layer 1:** one master spec per room (`<room>/SPEC.md` + `<room>-plan-data.json`) keeping rooms independent; (2) **Layer 2:** `#home` Walk-In start card + one focused guided plan per trade (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`; `kitchen-west-ks4`, `kitchen-electrical`, `kitchen-floor-plan`; `murphy-door`; `attic-hatch`; `hvac-layout`; `dining-subpanel` strictly for breaker landing — **zero multi-trade Master Plans**, `1 Step = 1 Wall/Section` with inline `YELLOW 12/2` / `WHITE 14/2` wire gauge/color per run, and **zero hardcoded crew names or shift dates**); (3) **Layer 3:** clean single-trade, wall-by-wall `_EN` / `_ES` reference PDFs.
  - Upgraded `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` with `§0 Software Product Hub` (`Renovation Accounting, Payroll & Inventory Engine` under `unit4-ctx`) and reconciled `§3 Rule 3` to the real `u4:set-pref`, `u4:sync-pref`, `u4:lang-change`, `u4:plan-context`, and `u4:plan-cmd` / `u4:plan-cmd-result` iframe bridge contracts.
  - Enforced `sessions/` as a frozen historical archive (`to-triage/_done/` receives **all** post-gate routed session minutes, field notes, pins, and completed-task checks), synced Lowe's drywall reschedule to **Mon, Dec 7 (`11 a.m.–3 p.m. PT`, curbside — no Nov 30 unload)** + `4`-sheet attic OSB kerf takeoff + open Bathroom tile installer/date status (`Ervin & Joel` NOT assigned to Bathroom tile), added `CURRENT.md` across all `10/10` room folders, and fixed John's `R5 / v0.5.1` PM package (`START.html` JS syntax verified, `UNIT4-JOHN-ADAPTER.md` & `R4.1.zip`/`R5.zip` synced in place preserving Drive File IDs).
- **KS4 Cold-Start Playbook Gold Standard (`UNIT4-FRONTEND-STYLE-GUIDE.md §10`, Bead `unit4-845`), Bathroom/Electrical Data Seeds (`unit4-u0l`, `unit4-oaw`) & 5-Layer Continuity Gate:**
  - Canonical `bathroom-master-plan-data.json` (`30` zero-price BOM items, `7/7` Circuit `#13` devices, `18`-stick `96"` 3-bay `43"` wainscot yield map, `2× 24"×48"` porcelain niche slab schedule, `0` `"D04"`, `0` currency; Bathroom tile installer & date kept open with zero hardcoded crew names/dates) and `whole-unit-electrical-master-data.json` (`58/58` `1:1` devices, `Dining Subpanel` `65"` AFF box center).
  - Upgraded `unit4-tile-and-waterproofing` (`2026-11-29-r2` w/ `tile_layout_and_sliver_check.py`), `unit4-interactive-plan-builder` (`2026-11-29-r4` w/ `check_interactive_plan_completeness.py`), `UNIT4-SPECIALIST-SKILL-AND-NOTEBOOK-MATRIX.md` (`resolve_skills.py --hydrate-json`), and `work-control/pin_autofix_router.py` (`:8444?live_refresh=1`).
- **Strict 2-Bucket Visual Taxonomy (`Mockups & Designs` vs. `Real Site Reference Photos`):**
  - Enforced across SMB (`<room>/owner-endorsed-concepts/` vs. `<room>/reference-photos/`), `:8791/api/unit4/gallery?room=bathroom` (`6` active Rev R3/R4 mockups/diagrams in `renders[]` vs. `5` real Unit 4 camera site/field photos in `references[]`), and `#bathroom` (`#sec-renders` vs. `#sec-visuals`, moving superseded 2-bay PVC render to `_superseded/`).
- **Updated Project Manager Plugin for John Speer (`R5 / v0.5.0`) + 10-Seat `#unit-4` Triage & PM Skill Sync:**
  - Built & verified `work-control/2026-11-29_U4_John-PM-Package_R5.zip` (+ in-place update of `2026-11-14_U4_John-PM-Package_R4.1.zip` `ino=38999308` & `START-GUIDE.pdf` `ino=39119053` preserving John's existing shared Drive links), registered **Unit 4 Triage** (`c_c0bb99eebc2acc9a`, `10/10` Unit 4 seats posting in `#unit-4`), and updated 15 local + 6 Cloud Gemini PM/Triage/Wiki skills & runbooks in place.
- **Master Product Feature & Frontend–Backend Contract Matrix (`F-01`–`F-30`):** Added `docs/PRODUCT-FEATURES-AND-CONTRACTS.md` (`work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md`) documenting every Unit 4 feature's frontend owner/files, backend `:8791`/`:8444`/SMB contract, source of truth, explicit Verification Tier (`Tier 1`–`Tier 4`), automated test ID, and falsifiable Definition of Done.
- **Automated Feature Health, Browser E2E & Human-First Usability Audit Suites (`20/20` Passing):**
  - `tests/test_unit4_feature_health.py` (`8` offline repo contracts + `4` live HTTP `:8791`/`:8444`/Pages + `3` SMB/Beads governance = `15` tests): Deterministic build/JSON/PDF/test-ID checks + live `:8791` (incl. strict 2-bucket `renders[]` Mockups vs `references[]` Real Site Photos) (`/health`, `OPTIONS` PNA preflight, `POST /voice-token` Origin check, `18/18` `VOICE_TOOLS` wire parity, `/knowledge` `?q=`/`?query=`, `/gallery?room=bathroom` & `room=attic`, `GET /product-lookup`, `/intake/health`), live `:8444` full payload + strict `seed_ready is True` across all 12 allowlisted plans, `packets.json` PDF/HTML target traversal, live Beads CLI check, and zero-currency / zero-`"D04"` guards across repo & SMB specs.
  - `tests/test_unit4_browser_e2e.py` (`5` Playwright E2E & Human-First Usability tests): Bidirectional `#u4PlanShell` `EN <-> ES <-> RU` & `Light <-> Dark` DOM sync, button-clicked `u4-zoom-pan` CSS `scale()` + zoomed `U4PinDragger` `±3.5%` accuracy, exact `r5` 58-device Electrical SVG coordinate parity, 5-tab Bathroom Master Plan `Rev R4` + 2-bucket gallery verification, and `usability_editorial.py` (`0` raw Todoist hashes/coords/camera IDs in prose, concise scannable blocks, room `overview -> hero -> checklist -> documents -> field note -> collapsed details` rhythm, True Interior Face-On Cardinal Orientation `East: ← N | S →` catching mirror reversals, and mobile tap ergonomics).
- **Whole-Unit Electrical Master Plan (`Rev R9 Option 2`, Builder-Grade R2 + `r5` Seed, Bead `unit4-oaw`):**
  - Canonical 58-device `1:1` whole-unit seed `content/data/whole-unit-electrical-master-data.json` (`r5`, `schema 2.4.0`, `sha256: aeac820570ae`, `0` `"D04"`, `0` currency) incorporating Tisa's Bathroom pin `u4-auto-1796005338601` (`BFAN` @ `12-1/2"` E × `15"` S / Whole-Unit `219.5", 15.0"` + `BLT`, `BSW` @ `48"` AFF, `B20-L/R` @ `65"` AFF, `V1`, `T1`), Bedroom `±47"` headboard symmetry (`B1 @ 14-1/16"`, `B2 @ 108-1/16"`, `B3 @ 60-5/16"`), `BED-CL-LV` NW closet low-voltage pre-wire, `CEC 210.52(B)` Dining `D2/D3` split-ready leg (`Spare #17`), `#4` Fridge `15A` TR Recessed Duplex / `20A` `5-20R` (`CEC 210.21(B)(3)`), and `#7` Range `BRN115A1CS` / `BRP115DF`.
  - Builder-grade R2 6-sheet landscape Letter Master PDFs (`E-01`–`E-06`, EN & ES) rendered from modular HTML sources (plotting all `58/58` `1:1` devices on `E-01`, dedicated 4th North Wall `#9` elevation on `E-03`, dimensioned elevations on `E-04`, Bathroom ceiling/vanity inset on `E-05`, zero text overlaps across all 12 EN+ES pages) + Hero `E-01` diagram + rebuilt Whole-Unit Interactive Electrical Plan (`16` clickable circuit filter chips, 6 room wall-elevation drill-downs + `+t` bare-subfloor toggle, interactive 20-space Eaton `BRP20L125G` panel schedule, 1-click Master PDF export).
- **Bathroom Rev R3 Printable PDFs & Dual Gallery (`unit4-421`, `08c7c0a`):**
  - Rendered 2-page EN & ES `Unit4-Bathroom-Wall-Trim-Plan_R3_{EN,ES}.pdf` (+ embedded `reference-photos/` JPEGs, `0` currency leaks; R1 archived to `_superseded/`), upgraded `:8444` `bathroom` seed to `rev-20261129-bath-r3`, and published all 3 Rev R3 JPEGs to `:8791` `#bathroom` dual galleries.
- **Zero-Token `#unit-4` -> Drive `gateway-inbox/LATEST-INBOUND.md` Sync (`F-30`) & Full 9-Seat `#unit-4` Integration:**
  - Un-restricted `#unit-4` (`visibility="shared"`), registered both **Gemini Unit 4 Wiki Lead** (`@gemini-unit4-wiki-lead-d963b2`) and **Gemini Unit 4 Project Manager** (`@gemini-unit4-pm-6deae2`), deployed `com.tisa.unit4-gateway-inbox-sync` on Mac mini (`20s` poll, zero LLM cost, zero Gemini popups), verified all `9/9` active Unit 4 seats posting receipts in `#unit-4`, and hardened all 70 `.agents/agents/*.md` profiles + 27 mirrored `.agents/skills/unit4-*` skills.

### Fixed
- **Zoom/Pan Boot-Order Race (`plans/vendor/u4-zoom-pan.js`):** Added `MutationObserver` bootstrap on `document.body` so `U4ZoomPan` mounts `.u4-zoom-bar` reliably even when loaded before dynamic Human-Guide DOM roots (`#u4hBody` / `#u4hCanvasStage`).
- **Outer Margins & Clipped Top Bar on Interactive Plans (`unit4-15n`, `e4e1f05`):** Restored proper `.u4h-main` desktop/mobile outer margins and unclipped `.u4h-topbar` in `u4-human-guide-shell.css` and `kelec-human-guide.js`.
- **Eliminated Retired `"D04"` Subpanel Label Repo-, Seed- & Skill-Wide:** Replaced all remaining `"D04"` strings across `whole-unit-electrical-master-data.json`, `kitchen-electrical-plan-data.json`, `plans/kitchen-electrical/*`, `content/pages/electrical/documents.json`, `electrical/SPEC.md`, `START-HERE.md`, and `unit4-*` skills with **Dining Subpanel** / **Subpanel** (`Subtablero Comedor` ES / `Щиток столовой` RU).
- **`:8791` Backend Contract Gaps (`PID 3146`):** Fixed `room=attic` gallery alias (`G-1`), `interactivePlans` map pointing `attic-hvac` to `./plans/hvac-layout/` + adding bathroom plans (`G-2`), and `?q=`/`?query=` parity + `GET /api/unit4/product-lookup` + `/api/unit4/intake/health` (`G-3`).
- **Broken Repo JSON:** Fixed JSON syntax error in `content/data/bathroom-plan-data.json` by syncing validated Rev R3 JSON.

---

## [2026-11-25 — Trilingual `EN | ES | RU` Release, Floor Plan Sync & Usability Repair (`496109e` -> `482569c` -> `d5b9b40`)]
- Added full 3-language (`EN | ES | RU`) segmented toggle and content across 15 room pages and 8 interactive plans (`7df3556`).
- Updated Kitchen & Whole-Unit Floor Plans (`12"` trash, `30"` East upper `E-U2`, `18"` East drawers, `24"` finished-front DW, retired bathroom pocket door -> `28"` outward-swing hallway door) and Bathroom tile piece takeoff (`a69fdbf`).
- Shipped Electrical `Rev R8` (`14` new subpanel circuits + `6` open spares, `0` subpanel spaces for Existing-Panel reused circuits, 10-year sealed-battery Smoke/CO) (`482569c`, `d5b9b40`).
- Closed cross-family usability repair (`496109e`, `40/40` regression tests) fixing `#roomTechnical` pin anchors, zoom controls, lightbox delegation, and mobile dock state.

---

## [2026-11-24 — All-Rooms `RoomModel v1` Backend (`:8444` v3) & R10 Static PDF Sync]
- Upgraded `:8444` (`unit4-plan-edits-all-rooms-v3`) to serve 12 allowlisted plans (6 trade modules + 6 room `RoomModel v1` seeds preserving Magicplan baselines separately from ranked field measurements).
- Locked Bathroom wall tile stops (`35"` East/West, `71-1/4"` top line, zero-metal `2"×6"` bullnose `0025S42691P4`) and retired bathroom pocket door (`28"` outward-swing hallway door).

---

## [2026-11-20 — Waves C, D, E, F & G (`500e155` -> `ebfdac5` -> `e95fb7a`)]
- **Wave G (`e95fb7a`):** Unified persistent `#u4PlanShell` iframe + `postMessage` bridge so one Gemini Live AI session (`:8791` R9, 18 tools, strict `uiLanguage` lock, `16kHz` PCM `AudioWorkletNode`, 3-state mobile bottom sheet) persists unbroken across all wiki pages, PDFs, and interactive plans.
- **Wave F (`ebfdac5`):** Added Universal Pin/Circle Dragger + `100%–300%` Zoom/Pan (`u4-zoom-pan.{js,css}`) across room pages, PDFs, and interactive plans.
- **Wave E (`500e155`):** Restored classic old-wiki palette (`#f4f5f3` light / `#121618` dark), global `u4_lang`/`u4_theme` sync, ACCA Manual D reactive HVAC ducts, Murphy Door 9-point highlighter, and dual per-room galleries (`renders` & `references`).
- **Waves C & D:** Wrapped interactive plans in the Two-Layer Human-First UI Gate (`UNIT4-FRONTEND-STYLE-GUIDE.md`) and indexed `UNIT4-BACKEND-ARCHITECTURE-AND-RUNBOOK.md`.
