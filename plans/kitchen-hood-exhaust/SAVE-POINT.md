# Kitchen hood exhaust R14 · English visual step-by-step review · December 14, 2026

- **Watermark (`date -u`):** `2026-12-14T11:04:15Z`
- **Bead:** `unit4-c7l` | **Branch:** `feat/hood-readable-english-20261211` (Draft PR `#56`; staged for owner English review — NOT merged to `main`, NOT published `[RUL-20261206-11]`)
- **Presented to Tisa (`2026-12-14T11:04Z`):**
  - **Built-in Browser Preview:** `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/guided-en.html` (and `builder-en.html`)
  - **Phone-Reachable Guided PDF (Google Drive):** `https://drive.google.com/file/d/1jBz-TGUdSo7nYS534KTKVfi4pRP92J5l/view` (`2026-12-14 Hood Exhaust R14 English Guided.pdf`, 4 Letter pages)
  - **Phone-Reachable Builder PDF (Google Drive):** `https://drive.google.com/file/d/1teqnlE7rR0tMw5WQZ--6oe_LnsdxfwG7/view` (`2026-12-14 Hood Exhaust R14 English Builder.pdf`, 5 Letter pages)
- **Author runtime:** Google Antigravity CLI, headless, Gemini 4 Neon (High) (parent orchestrator `@ag-mbp-57ae6142`, Google Antigravity IDE, Gemini 4 Carbon Medium)
- **Scope (`[RUL-20261214-06]`):** Rebuilt `guided-en.html/pdf` (**4 Letter pages**) and `builder-en.html/pdf` (**5 Letter pages**) as an everyday-English visual step-by-step guide with **one real photo or clean color SVG diagram beside every single step (Steps 1–10)**.
  - **Zero SKUs, store `#` numbers, brand/model codes, `<input>` forms, `Bring` paragraphs, link dumps, or engineering/code homework** anywhere in `guided-en` (all 4 pages) or in Pages 1–4 (Steps 1–10) of `builder-en`.
  - **Page 1 (`Parts on Site`):** 6-card visual photo grid (`3×2` desktop/print, `2×3` mobile) using real white-background product photos (`round-metal-duct-example.jpg`, `spring-damper.jpg`, `tall-cone-flashing.jpg`, `storm-collar.jpg`, `screened-rain-cap.jpg`) + clean supplies illustration SVG, plain everyday names/quantities, and 1-line `Before you start` safety bar (`Dining Subpanel` breaker `#7`; upper stainless hood cover left off for later).
  - **Page 2 (`Attic Pipe`, Steps 1–3):** Step 1 (Unit 4 attic site photo `assets/attic-preview.jpg` -> straight laser line just right of the two old pipes), Step 2 (`2×4` block between ceiling beams + 2 metal straps SVG), Step 3 (`6″` spring flapper `ARROW UP ↑` + top strap to side of roof beam SVG).
  - **Page 3 (`Roof Hole`, Steps 4–6):** Step 4 (Unit 4 roof site photo `assets/roof-preview.jpg` -> dry-day `12″` gravel scrape to black tar), Step 5 (clean `6-1/4″` round hole between roof beams SVG), Step 6 (test-fit `12″` tall cone & cut top pipe `4″–6″` above cone SVG).
  - **Page 4 (`Seal & Tape`, Steps 7–10):** Step 7 (cold black roof cement + `6″` yellow mesh + gravel SVG), Step 8 (storm ring + black roof caulk + screened rain cap with 3 screws SVG), Step 9 (3 short `1/2″` screws + silver foil tape on all indoor joints & seams SVG), Step 10 (ceiling fireblock caulk + `6″` trim ring & roof hose-test watched from attic SVG).
  - **Page 5 (`Builder` ONLY — `Owner Materials List & Pre-Checked Specs`):** 12-row owner ordering table (`Qty | Part | Model / Store SKU`, zero prices) plus 4 pre-checked engineering/code notes (hood already mounted, duct equivalent length `~41 eq. ft` well under `100 eq. ft`, rooftop clearances `2025 CMC §502.2.1` passed, makeup air checked `2022/2025 CMC Ch. 5 & Ch. 7, SF DBI M-07`). Spanish waits for approved English (`[RUL-20261208-12]`).

## R14 File Pins (SHA-256)

| File | Bytes | SHA-256 |
|---|---:|---|
| `guided-en.html` | `36,561` | `f5b2fc128727960b5187d7b0d46709e3cb644da0982feadbdfda7805c003d795` |
| `guided-en.pdf` | `3,893,710` | `e3306901a801127ad7e738a035c47ad48e4f1cbf62592e52924a83986726882a` |
| `builder-en.html` | `41,269` | `891f707bb8a46d285b1a652ad3405e9065fc89f1e64fa12223b6e62537108c39` |
| `builder-en.pdf` | `4,039,807` | `df817326d36b60c5c70bb731ad93ff0d31c29dfe150b6a60e0419f59c079d304` |
| `src/field_edition.py` | `44,242` | `80a88248004cec321bb1810e4ad8d7607fcb5570b69e3412a08012f1c5e3c89d` |
| `src/hood-exhaust-data.json` | `29,388` | `39fec70dbc38546bf2fb0babfb3b5045a6089e76f9531fecc18398674ca00c82` |
| `assets/component-reference/README.md` | `3,399` | `fe493c69e5443146626ec56c8d19330fdc58aa3b14d89285748a7a95b11c5c8a` |
| `assets/component-reference/source-manifest.json` | `9,074` | `5badcd26796f500b6b24096a8d7341b0d4a4b371b5bf17f0f03a617203fc99ed` |

## R14 Checks & Visual Verification

- `python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py`: PASS
- `/Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py`: `PRINT SHEETS PASS (0 findings) {}` / `CHECKS PASS (0 print-sheet, overflow, clip, overlap, or <8pt typography findings)`
- Plain Chrome headless PDFs: `guided-en.pdf` = **4 Letter pages** (`612×792 pt`), `builder-en.pdf` = **5 Letter pages** (`612×792 pt`); all 9 PDF pages rasterized via PDFKit into `/tmp/hood-r14-renders/` and visually inspected via `read_file`.
- Playwright `390×844` mobile light & dark + `1440×1000` desktop checks on both HTML files: **6/6 PASS** (`0` horizontal overflow, `0` nav overflow, `7/7` images loaded, `0` `<44px` tap targets, `0` console/page errors); PNG renders saved in `/tmp/hood-r14-renders/` and visually inspected via `read_file`.
- `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42, "elapsed_sec": 23.87}`
- Hygiene scan across R14 outputs & `SAVE-POINT.md`: `0` currency symbols, `0` retired 3-character panel codes, `0` permit/inspection terms, `0` SKUs/brands/jargon/forms on Guided (Pages 1–4) or Builder Pages 1–4.

## R14 Skills Loaded (`read_file`)

- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-11-r31`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-11-r13`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-09-r10`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-11-r9`)
- `/Users/tisavo/Agent-Skills/skills/trade-hvac/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/unit4-attic-framing-and-fire/SKILL.md` (`2026-12-09-r3`)

---

## Historical notes below · superseded for R14

# Kitchen hood exhaust R13 · English review · December 14, 2026

- **Watermark (`date -u`):** `2026-12-14T10:07:02Z`
- **Bead:** `unit4-c7l` | **Branch:** `feat/hood-readable-english-20261211` (Draft PR `#56`; staged for owner English review — NOT merged to `main`, NOT published `[RUL-20261206-11]`)
- **Presented to Tisa (`2026-12-14T10:12Z`):**
  - **Built-in Browser Preview:** `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/guided-en.html` (and `builder-en.html`) opened in Antigravity built-in browser pane
  - **Phone-Reachable Guided PDF (Google Drive):** `https://drive.google.com/file/d/1jBz-TGUdSo7nYS534KTKVfi4pRP92J5l/view` (`2026-12-14 Hood Exhaust R13 English Guided.pdf`, 4 Letter pages)
  - **Phone-Reachable Builder PDF (Google Drive):** `https://drive.google.com/file/d/1teqnlE7rR0tMw5WQZ--6oe_LnsdxfwG7/view` (`2026-12-14 Hood Exhaust R13 English Builder.pdf`, 4 Letter pages)
- **Author runtime:** Google Antigravity CLI, headless, Gemini 4 Neon (High)
- **Scope (`[RUL-20261214-05]`):** English Builder (`builder-en.html/pdf`, 4 Letter pages) and Guided (`guided-en.html/pdf`, 4 Letter pages) rewritten for the confirmed tar-and-gravel flat roof using 12 exact off-the-shelf items (zero prices). Installed `Zephyr Savona ZSA-E30AS` is the starting point; decorative upper stainless cover extension stays open/deferred; no ceiling box. Spanish waits for approved English (`[RUL-20261208-12]`).
- **Removed from R12:** 2-channel steel rail shelf, split steel band with bolted ears, clips, structural load-table homework, custom shop-fabricated J-cap, `29 sq in` / `3/8"` custom mesh homework, and commercial hot/torch/JM-primer/cap-sheet & airflow/combustion-meter clutter.
- **Four matching parts (`Parts & route`, `Attic support`, `Roof dry-fit`, `Seal & test`):**
  1. **Part 1 (`Parts & route`):** 12-item off-the-shelf Shopping List (`7 pcs 6"×24" 26-ga` `Imperial GV0380` `#607441` — single-wall only, never 2-layer Type B gas vent; `Fantech RSK6` `#105887833`; `FAMCO TFP6` `12"` flat-roof tall cone; `Imperial #8330929` storm collar; `FAMCO CTS6` `1/4"`-screened rain cap; `Oatey #301700` `3/4"×10-ft` hanger strap + `~4 ft` `2×4` & `#10×3"` screws; `#8×1/2"` hex screws `#35258`; `Nashua 324A` `UL 181A-P` foil tape `#2561123`; `Henry 208R` Wet Patch `1 gal`; `Henry 183` `6"×25-ft` yellow fiberglass mesh `#50255571`; `Loctite PL Roof & Flashing` `#68457`; `3M FB 136` `#98434` + `Imperial BM0370` `6"` trim collar `#37415`), plumb check right of old flues (`assets/attic-preview.jpg`), `Dining Subpanel` circuit `7` lockout, clearances (`3 ft` openings/lot line, `10 ft` public way, `100` eq. ft limit).
  2. **Part 2 (`Attic support`):** Redrawn plan & side-elevation SVGs showing `2×4` cross-block screwed between sound joists (`#10×3"` screws, no joist notches, clear of porcelain wiring), two `3/4"` galvanized load straps (`2× #8×1/2"` screws each), accessible vertical `Fantech RSK6` inline spring backdraft damper (`Air ↑`, blades free of screws), and one upper rafter-side sway strap (no roof-deck fasteners).
  3. **Part 3 (`Roof dry-fit`):** Confirmed tar-and-gravel flat roof (`assets/roof-preview.jpg`) + dry-fit cut-length SVG (`Clear gap + Bottom overlap + Top overlap`). Dry-day `12"` gravel scrape to solid asphalt outside ponding, `6-1/4"` round deck hole clear of rafters, dry-fit `FAMCO TFP6` `12"` tall cone, top pipe cut to finish `4"–6"` above cone (`16"–18"` above deck), dry-fit `FAMCO CTS6` cap.
  4. **Part 4 (`Seal & test`):** Redrawn roof-section SVG (`FAMCO TFP6` tall cone + cold 3-course `Henry 208R`/`183` mesh + `Imperial #8330929` storm collar + `Loctite PL` + `FAMCO CTS6` cap) + 3-screw & `UL 181A-P` foil tape SVG; ceiling fireblock (`3M FB 136`) + `Imperial BM0370` trim collar; hose/rain dry check & multi-speed outdoor airflow test once circuit `7` is live.

## R13 File Pins (SHA-256)

| File | Bytes | SHA-256 |
|---|---:|---|
| `builder-en.html` | `37,470` | `e4888ce24b7002a47b51ac73cdc1626f9b5cd5227c7064dfd9ef86b49292b064` |
| `builder-en.pdf` | `3,433,760` | `394cf4083a943a8eac1e07beca4e1c48c570b7af0b2be77b71a40d4921e4cc1b` |
| `guided-en.html` | `37,538` | `677edb97d76e494fd702c9f7e9cac2a45d98c6f5e81ec5bbb8338b85e53993d5` |
| `guided-en.pdf` | `3,429,328` | `7a09bba6896e0d434cef89e133a4bea23d4320d905a96f815d0beabb1397308b` |
| `src/field_edition.py` | `39,327` | `f091925d0859b6ecc5745a29fe6aa0a647ed7f39e7c07ed205e31530248d9659` |
| `src/hood-exhaust-data.json` | `29,985` | `f309b89eb3a9fb642ebac8639386d4af20eeff17b0cf29e77c97dcbbb0dc4631` |

## R13 Checks & Visual Verification

- `python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py`: PASS
- `/Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py`: `PRINT SHEETS PASS (0 findings) {}` / `CHECKS PASS (0 print-sheet, overflow, clip, overlap, or <8pt typography findings)`
- Plain Chrome headless PDFs: `builder-en.pdf` = **4 Letter pages**, `guided-en.pdf` = **4 Letter pages**; all 8 PDF pages visually inspected via `read_file`.
- Playwright `390×844` mobile light & dark + `1440×1000` desktop checks on both HTML files: **6/6 PASS** (`0` horizontal overflow, `0` broken images, `0` `<44px` tap targets, `0` console/page errors); PNG renders saved in `/tmp/hood-r13-renders/`.
- `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42, "elapsed_sec": 10.72}`
- Hygiene scan across R13 outputs: `0` currency symbols, `0` retired 3-character panel codes, `0` permit/inspection terms, `0` retired R12 steel-rail/J-cap/JM terms.

## R13 Skills Loaded (`read_file`)

- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-11-r31`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-11-r13`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-09-r10`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-11-r9`)
- `/Users/tisavo/Agent-Skills/skills/trade-hvac/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/unit4-attic-framing-and-fire/SKILL.md` (`2026-12-09-r3`)

---

## Historical notes below · superseded for R13

# Kitchen hood exhaust R12 · English review · December 11, 2026

Start with [Builder](builder-en.html) or [Builder PDF](builder-en.pdf), then [Guided](guided-en.html) or [Guided PDF](guided-en.pdf). Four matching parts cover layout, support, dry fit and sealing. The installed hood is the starting point. No box. Decorative metal extension deferred.

**Survey and mockup only.** This is a design proposal on draft PR #56. It does not authorize purchases, cutting, loading, hookup or publication. The interactive plan and the live site remain older editions. English approval precedes translation. Reconcile the interactive plan before publication.

## How to change this plan

- Edit the two work sequences in `src/field_edition.py`, Builder first. Figures, equipment, cautions, field labels and navigation are shared. Only `field_edition` in `src/hood-exhaust-data.json` feeds these views. Its other entries serve as historical inputs to previous samples.
- From this folder run `python3 src/build_hood_exhaust.py` then `python3 src/check_hood_exhaust.py`. In Chrome print each English HTML to PDF on Letter at 100% with background graphics on and browser headers and footers off. Use a fresh profile for blank PDF forms. Confirm four pages and check photo orientation.
- Serve the repository over localhost for the shared measurement log. Entries are browser-local, never a synced construction record. Direct file opens work for reading and printing only. Full photos use the owner’s attic and roof JPEGs from December 11 with identifying metadata removed. The small previews keep the print versions portable.

## Design checks before field use

- Verify the actual outlet, ceiling opening and rated closure, flue service, wiring, loose fill, local framing and roof clearances. Confirm applicable edition and ventilation intake classification before locating the hole. Check the [SF M-07 gas table](https://media.api.sf.gov/documents/Information_Sheet_M-07_8.6.26.pdf), SFMC §504.3, [CMC](https://epubs.iapmo.org/2025/CMC/) §§402.4.1, 502.1, 502.2.1 and 504 and the [Savona manual](https://docs.zephyronline.com/docs/brand_essentials/products/manuals/savonaa_manual.pdf). Confirm makeup air and pressure interaction with fuel appliances, including at simultaneous maximum exhaust. Verify the whip and damper before blocking access.
- SMACNA HVAC Duct Construction Standards, Metal and Flexible, fourth edition, Fig. 5-10 informs the split-band proposal. The upper guide is for lateral restraint. Two channels are one lower support. Obtain load data for the actual pipe gauge, band fixings, connection to steel, spans, brackets, wood members and anchors before transferring any load. No assumed span, universal number of supports or order quantity.
- [Artis hard-connect illustration](https://www.artiscaps.com/wp-content/uploads/J-Vent-Roof-Vent-Cap-Hard-Connect-Galvanized.pdf) illustrates form only. Stock ⅛″ mesh is outside the reviewed ¼″ to ½″ opening range. Proposed ⅜″ clear screen and 29 sq in net area are design targets. Verify fabrication, acceptance, duct compatibility, pressure loss, wind attachment, corrosion resistance, metal flashing thickness under applicable CBC §1503.2.1, flange width and socket depth. No selected stock SKU.
- [JM BUR guide §4.3, printed page 4-4](https://www.jm.com/content/dam/jm/global/en/commercial-roofing/Installation-Application_Guides/RS-7868-BUR-Application-Guide.pdf#page=61) supplies the conditional asphalt flange treatment. Verify actual binder, wood nailers, flange elevation above highest water, compatible stripping materials, laps, cure and surfacing. Stop if incompatible. Record final cap height and actual joint overlaps during dry fit. No automatic tall cone or curb.

## Historical notes below · superseded for R12


# SAVE-POINT — Hood attic installation sample; full R11 remains withdrawn

## Current bounded sample — 2026-12-11T13:08:16Z

**Partial installation-detail preview only. Not a completed plan, approved design or field release.** The rejected full Builder/Guided/sample editions remain visibly withdrawn, with their old PDFs unchanged. The hood is already hung. No remounting content enters this new sample.

### Candidate and source chain

- One new preview: `attic-assembly-preview-en.html`, with the **Builder attic installation detail first** and its matching **Guided attic work section** second. Their joint geometry and proposed working facts use the same `installation_detail_proposal` in root-owned `src/hood-exhaust-data.json` (source commit `05379a1`).
- The C20 basis is `to-triage/2026-12-11_agent_Hood-Remaining-Installation-Detail.md`. Root integrates the technical proposal; it is not owner approval. Three equally spaced short sheet-metal screws are explicitly a construction proposal. Exact screw length, actual product engagement, support attachment and roof system remain unresolved.
- Existing generators reused: `src/build_hood_exhaust.py --attic-sample-only` calls the bounded Builder detail and Guided section; shared fact resolution is in `src/hood_plan_common.py`. This command does not regenerate or replace the rejected editions.
- The work stays in one continuous attic section: protect/plumb; lock/cut/deburr; hand-held dry-fit one joint at a time; establish permanent support before transferring weight; fasten; seal; check. No free-standing stack on the hood. Quick links return to Prepare / Fit / Support / Seal / Check. Tools collapse on screen and expand in print.
- Current HTML: `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/attic-assembly-preview-en.html`. The Guided section is `#attic-assembly`, Builder detail `#builder-attic-detail`. Local Mac-only serving; no phone-reachable unmerged HTML route is claimed.

### Early presentation and direct checks

- Root reported actually opening the sample in visible Codex in-app browser tab 6 and using `#action-3`; desktop dark rendering, top-aligned instructions and one-joint-at-a-time wording were observed. This receipt was recorded near the live UTC check at **2026-12-11T13:06:47Z**; it is an early partial preview, **not formal final review or owner approval**.
- Python compilation and `git diff --check`: pass. `fast_preflight.py`: `{"ok": true, "js_checked": 42, "elapsed_sec": 19.95}` before headless rendering. No shared navigation/theme template changed; direct isolated-view checks used, no full suite or push gate run by this author.
- Three configurations checked: 390×844 light/dark and 1440×1000 light. Zero horizontal overflow, SVG label clipping or duplicate IDs. All five in-section links used and landed visibly; tools opened/closed. Print tools visible; minimum effective SVG text **8.77 pt**. One clipping label found during authoring was fixed and all three configurations rerun.
- Phone metrics, tools collapsed: Builder **3.86 screens / 616 words / 4 links**; Guided **5.20 screens / 750 visible words / 6 controls**. The Guided work group exceeds the earlier **2–2.5-screen** preset. This is recorded, not called a target pass: Tisa's later direction and root's explicit instruction preserve substantive work together rather than removing instructions or splitting it into sparse pages. The five action links provide return points within the continuous section.
- Plain Chrome PDF: **5 letter pages (2 Builder + 3 Guided)**. Padding/diagram layout tightened, print labels retained at readable size. It remains a partial sample packet, not a reissued full plan. Phone, desktop and rasterized print checked; further print consolidation may follow feedback, without removing needed instructions.
- Render/check receipts: `/tmp/hood-field-guide/attic-sample-checks.json`; `/tmp/hood-field-guide/attic-attic-assembly-390-light.png` and `-390-dark.png`; `/tmp/hood-field-guide/attic-attic-assembly-1440-light.png`; Builder equivalents replace `attic-assembly` with `builder-attic-detail`; print pages `/tmp/hood-field-guide/attic-print-final-1.png` through `-5.png`.
- HTML SHA256: `8d32851a24bc320760e9286b5b02d9ae694f3a35677caaaa8218fd5e4dcc0dee`
- PDF SHA256: `65471a79cc6c3662c62680f2d5d702eac0c214964f563427c56decee40c3d6ef`

### Next step / ownership

Root reviews this bounded rendered sample and carries the actual framing attachment and roof proposal forward. **Do not expand the full set until root requests it.** Do not push, publish, translate or revise Interactive in this author subtask. Roof report is available at `to-triage/2026-12-11_agent_Hood-Roof-Detail-Proposal.md` for the later stage; not integrated here. Root owns JSON/canonical records and branch push. Author owns the existing renderers, new preview HTML/PDF and this save point; preserve all other owners' changes.

Loaded for this pass: plan-producer **r31**, unit4-plan-producer **r13**, builder-drawings **r10**, UX **r9**; routed trade-hvac **r3**, unit4-hvac-and-venting **r3**, sf-code-check **r4**, trade-carpentry, unit4-attic-framing-and-fire **r3**, unit4-interactive-plan-builder. Technical co-author supplied the C20 report; this author did not claim structural verification.

---

# SAVE-POINT — Kitchen Hood Exhaust: withdrawn / owner rejected

## Current status — 2026-12-11T12:34:15Z

**Withdrawn. Tisa rejected candidate `637b45397978b5fa1082d07a93660984a52042df`. Do not build from or publish that edition.** Its source/history is preserved. It was pushed to the working branch after the normal gates, but there is no PR, merge, publication or owner approval.

**Accepted current field state: the hood is already hung.** The remaining scope is the connection/duct route above the installed hood, through the attic to the roof exit. Do not send the crew through remounting instructions. The owner rejected the many short pages and component descriptions in place of useful installation steps and requirements. The replacement must use a few substantive work groupings; component photos should explain the installation detail they serve.

**Current action is quarantine only.** Builder, Guided and sample HTML each show a sticky “Withdrawn · Owner rejected this edition” banner, plus a withdrawn label on every section. Their generators apply the same quarantine so regeneration cannot silently restore an apparently current draft. Links to the old candidate PDFs are labeled “Rejected PDF.” Work content has not been redesigned. Await the vent-design specialist's technical brief before a new Builder/Guided edition.

- Root owns the governing rejection record and `src/hood-exhaust-data.json` status (`R11-WITHDRAWN`).
- Correct Mac-local preview URLs: `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/builder-en.html`, `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/guided-en.html`, and `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/readability-preview-en.html`. Earlier receipts omitted the `plans/kitchen-hood-exhaust/` path; corrected below. No remote HTML/iPhone route is claimed.
- **PDFs were not regenerated for this withdrawal.** Their bytes remain those of the rejected candidate. Root renamed the Drive copies WITHDRAWN/REJECTED. The unchanged local PDFs are historical; the HTML banners do not retroactively alter PDF bytes.
- Direct quarantine check: all three in-memory generators retained exactly one withdrawal banner; all six 390px/1440px anchored previews showed the sticky banner and per-section withdrawn label with no horizontal overflow. Generator Python compilation passed. No broad push gate was run for this local quarantine; no push is authorized in this subtask.
- Next owner: root obtains the buildable technical brief; the plan author then rebuilds Builder first for only the remaining installed-hood-to-roof work, and derives a compact useful Guided edition. Preserve the current source/data/photo ownership and the rejected history.

### Unchanged rejected PDF pins

- `readability-preview-en.pdf`: `f7fdd67f809b6a67e886c633a1f65b99fe64632678af049d626b679d2d3c7e28`
- `builder-en.pdf`: `0e75a171fe0fe282130d0a76794bfd55d14e7e1084bd3a5f54a4992654392a05`
- `guided-en.pdf`: `fbedda07f317771d8f9b0a7f852b55ed8aa42d368278f879bdef7c422d424806`

---

# Rejected R11 candidate — historical author receipt

## Rejected candidate 637b453 — previous author record — 2026-12-11T12:16:50Z

**Status: corrected Builder and matching English Guided presentation draft; technical review still open.** Survey/preparation only. No installation release, English approval, push, merge or publication is claimed. Spanish waits for Tisa's approved English version. Interactive remains the older R10 consumer and still requires source reconciliation.

### Current ownership and checkpoint

- Worktree `/Users/tisavo/.codex/worktrees/hood-readable/unit4-wiki-pages`, branch `feat/hood-readable-english-20261211`.
- Root owns `src/hood-exhaust-data.json`, canonical project records, source/code acceptance, ordinary push gates and PR/publication. Root committed R11 facts and component photos in `510eab6`; the accepted code basis and generalized joint-overlap rule are included through root commit `5871087`.
- `/root/hood_english_sample` owns Builder/Guided renderers, new focused `src/hood_plan_common.py`, their EN HTML/PDFs, sample HTML/PDF and this save point. Preserve the other owners' changes.
- Current outputs: **Builder 6 Letter pages; Guided 10 Letter pages/work segments; sample 2 Letter pages.** This supersedes the first 9-page readability draft committed in `b07540e`.
- Root presented the corrected English candidate visibly to Tisa in the Codex in-app browser at **2026-12-11T12:15:12Z**: `http://127.0.0.1:8768/plans/kitchen-hood-exhaust/guided-en.html` overview, then `#g-part-4` roof photographs; the tab was marked Deliverable. Root also visually read Builder `#he-04`. This is a Mac-local preview; no remote HTML/iPhone route is claimed. Owner approval and publication remain pending. Independent technical re-review is in progress against the pinned candidate.

### What was corrected

1. Replaced the R10 Builder renderer with six focused technical sheets: field datums; mounting/power; duct joints/support; roof functions/site inputs; seated-pipe cut formula; materials/prerequisites/checks.
2. Removed canceled wood-box fabrication, box-only backing/cleats and related buying lists from active Builder/Guided/sample outputs. Metal-cover extension remains one compact open/deferred item.
3. Removed assumed cone/curb geometry, nominal top-pipe cuts, roof-hole diameter, membrane adhesive recipes, universal roof-upstand claims and generic ceiling caulk/fireblock recipes. Actual roof covering, assembly and penetration closure remain open. The only owner-confirmed roof condition is an SF flat roof.
4. The shared JSON `resolved_facts` now supplies planned datums, dimensions and known/open state to both renderers. The common module renders source-based mounting geometry, dashed/broken unmeasured attic/roof zones and the field-cut diagram. Planned 67-inch hood bottom, 121½-inch ceiling and provisional ¾-inch floor buildup remain explicitly provisional; the range glyph now uses its source-planned36-inch cooktop datum; no near-hatch attic reading is used as the hood-axis height.
5. Top-piece formula: measure **A** from the actual seated middle-pipe top to the selected assembly's required pipe top, then add **J**, the actual overlap/insertion at the joint per the confirmed connection. The nesting diagram is explicitly schematic and does not select joint direction. The hood and lower joints must already be seated. No numerical field cut is issued, and cap engagement is not counted twice.
6. OEM mounting uses the shared 9 9/16-inch rise / 9 27/32-inch spread and actual hood/template verification. Viking 30–36-inch clearance and the SPEC's minimum 1½-inch wood bite are retained with screw selection open. Grounding, individual 120V/60Hz supply and circuit7 status are visible; the 12-inch whip allowance is labeled a planning allowance, not an OEM requirement or verified fit.
7. Guided is a practical reader of the same basis, with tools at each segment, clear hold boundaries and an immediate **Attic & roof** jump. It adds a measured top-piece segment after the roof selection segment. Visible work sections are now sequential **Parts1–10** in reading order; existing anchor IDs remain compatible. The deferred metal extension has no part number.
8. Four real manufacturer photographs explain pipe, support ring, flashing and cap. Every caption says **Example**, states its limits and links to the source. The ring is not a selected vertical support; separate flashing is not cap support; the cap has its own flange; the two roof photos are not shown as mating components. The historical Unit4 west-wall photograph is clearly earlier, before the hood was installed.

### SF code audit and exact remaining work

The separate source audit was read in full: `P/to-triage/2026-12-11_agent_Hood-SF-Code-Check.md` (UTC `2026-12-11T12:00:57Z`, SHA256 `e4b175c628e4e4518c7d11c04dab7d5e9cdb2a507f38193c1952bab6cb0a4fdf`). It grades the original Builder, **not this later candidate**. Applicable project code edition remains unknown; the report distinguishes 2022/2025 CMC. Do not copy backend permit/inspection discussion onto crew pages.

- The present candidate preserves the audit's UNKNOWN status for exact duct gauge requirement, joint direction/insertion/screw recipe, vertical load-bearing support/spacing, ceiling assembly/closure, roof assembly and makeup-air design. Secure sealed metal joints, independent support, exterior discharge and equipment grounding are explained without inventing the unresolved detail.
- **Accepted source integration complete:** all nine `resolved_facts.verified_requirements` are reflected in Builder and Guided. Builder retains the conditional2022/2025 comparison and primary links. Guided uses `crew_requirements()` for plain field wording; variable product ratings/screen sizes/distances are read from the owning source strings and fail explicitly if that source format changes. Guided carries the useful UL181A rating,3ft opening/property check,10ft-above-public-way check,screen/backdraft/weatherproofing checks, and unresolved intake separation without backend edition/table prose.
- **Next:** finish independent re-review of the exact committed candidate; resolve any findings; root handles the ordinary push gates and Tisa’s English approval. The original code-audit receipt is not a PASS for this new plan. Installation remains held; no unresolved detail was silently selected.
- Actual site survey still needed: hood/floor/cover values, existing ceiling opening/axis, framing and attic height at that axis, roof covering/slope/condition, adjacent openings/intakes/property edges and selected roof/support/closure details. No final connection or cutting release follows from this save point.
- Root received a roof aerial screenshot at `P/to-triage/2026-12-11_tisa_owner_Hood-Roof-Aerial-Reference.png`; it is general roof-layout evidence with unknown imagery date, not proof of roofing material. It has not been inserted into these sheets. Closer roof photos were offered for later.

### Author checks and limits

- `python3 tools/fast_preflight.py`: `{"ok": true, "js_checked": 42, "elapsed_sec": 11.31}`.
- Current folder checker: `PRINT SHEETS PASS (0 findings) {}` / `CHECKS PASS (0 print-sheet, overflow, clip, overlap, or <8pt typography findings)`.
- Plain Chrome outputs: **Builder6, Guided10, sample2 Letter pages**. Rasterized all18 final pages and inspected the complete `pin-*-contact.png` sheets plus the full-size code/roof pages and phone roof/support views. No split footer page, clipped label or missing photo was found.
- Direct Chrome **390×844 light/dark** and **1440×1000 light** checks on Builder and Guided: zero page errors, missing images, horizontal overflow, SVG text clipping or visible link/summary targets under44px. All contents links were clicked. The Guided header attic link lands at the route top within1px of the16px anchor offset; no smooth-scroll timing dependency remains.
- The regenerated sample was separately checked at the same three view settings with working mount/back links and zero geometry/target errors.
- **390×844 usefulness audit:** unchanged targets: overview at most1.5screens/6controls; work sections at most2–2.5screens/10–12controls. All sections pass; none required raised targets. Word references are220overview/300work, also met. Controls below count the section; the headerPDF/attic links plus contents summary add3global controls at the page top (overview total5). Visual work segments retain their diagrams/photos. Supplies and final checks are compact reference/checklist segments.

| Part / area | Screens | Words | Section controls | Result |
|---|---:|---:|---:|---|
| 1 Overview | 1.45 | 148 | 2 | PASS |
| 2 Hood mounting | 1.58 | 245 | 2 | PASS |
| 3 Power access | 1.37 | 182 | 3 | PASS |
| 4 Attic survey | 1.42 | 182 | 2 | PASS |
| 5 Duct joints | 1.57 | 233 | 3 | PASS |
| 6 Duct supports | 1.48 | 205 | 3 | PASS |
| 7 Roof exit | 1.66 | 254 | 4 | PASS |
| 8 Final pipe cut | 1.58 | 206 | 2 | PASS |
| 9 Supplies/tools | 1.39 | 154 | 2 | PASS |
| 10 Final checks | 1.53 | 199 | 4 | PASS |

- A retired-prescription scan of all three active HTML outputs found no old27¼-inch cut,6½-inch roof-hole prescription,NRCA claim,ASTME814 sealant recipe,box attic-block instruction or cone/curb cut formula.
- Evidence: `/tmp/hood-field-guide/final-author-checks.json`, `pin-builder-contact.png`, `pin-guided-contact.png`, `pin-sample-contact.png` (temporary author evidence, not publication assets). All9 final desktop/mobile/light/dark configurations passed page errors, image load, horizontal overflow, SVG containment and44px targets; source cut-rule equality and visible Parts1–10 were also checked. Layout checks do not establish field fit, code applicability or installation compliance.

### How to change/rebuild the English candidate

Editable standalone HTML remains directly usable in plain Chrome. For durable regeneration, edit the owning data/renderer and run:

```bash
python3 plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
```

This rebuilds Builder, Guided and the synchronized two-section sample from the current shared data. `--builder-only` updates only Builder; `--guided-only` updates Guided and sample. `src/hood_plan_common.py` is a focused helper for shared dimension/diagram/photo rendering, not a new application framework. No Interactive/Spanish file is regenerated.

Print each HTML in plain Chrome → Save as PDF, Letter, backgrounds on, browser headers/footers off. Then run:

```bash
python3 tools/fast_preflight.py
/Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3 plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
```

Root retains normal push orchestration. Never bypass the hook; no merge/publication without the owner's applicable authorization.

### Loaded skills

`plan-producer`r30; `unit4-plan-producer`r12; `builder-drawings`r10; `unit4-ux-ui-and-usability`r8; `unit4-interactive-plan-builder`r18; page-usefulness/review-checklist references. Re-ran skill routing for Builder edits and consulted baseline and required plan sources. The separate code review's specialist loading is documented in its own receipt and is not claimed as this author's independent code approval.

### Current file pins

| File | Bytes | SHA-256 |
|---|---:|---|
| `src/hood-exhaust-data.json` | 20,958 | `2d052dca92d8100010f3031e893f34d4afc6ead13b19dbee19e9bfcee001e1e9` |
| `src/build_hood_exhaust.py` | 21,522 | `fc0b71f058e948bb338c2ca49d7b9d7f14745cf8e60dc2f2691b3a4addd54fd1` |
| `src/guided_crew_edition.py` | 31,856 | `1db60bfbd37ad1f673672adfc155d292da124ca39a99f70863158a49e8d747d9` |
| `src/hood_plan_common.py` | 8,455 | `f2385ef4da293b07f6cf748f94ade12f13c226aecef06f4198c67a172008ed42` |
| `builder-en.html` | 26,576 | `1835478754afe3093ddff7fae132e8639006293c645dbcd6a184a80545b93f60` |
| `builder-en.pdf` | 1,009,372 | `0e75a171fe0fe282130d0a76794bfd55d14e7e1084bd3a5f54a4992654392a05` |
| `guided-en.html` | 765,956 | `fb582e014a78101b823df9952a87e5c2e356734353064f8fb864b4884470ca43` |
| `guided-en.pdf` | 1,783,212 | `fbedda07f317771d8f9b0a7f852b55ed8aa42d368278f879bdef7c422d424806` |
| `readability-preview-en.html` | 745,018 | `66783249931b98a258e5a5a75246b779f96d6a3e0317e8c08c0e849afecf3617` |
| `readability-preview-en.pdf` | 911,026 | `f7fdd67f809b6a67e886c633a1f65b99fe64632678af049d626b679d2d3c7e28` |
| `assets/component-reference/source-manifest.json` | 6,668 | `021c2c8886e60e1ac62521659aad2bb0aea8062cfbb322ca868e5db3514b7937` |

## Historical R10 save point (superseded where the current draft and owner direction say otherwise)

The following preserved receipt describes the previous R10 edition. Its “staged” wording is stale because PR #38 was merged. Its canceled ceiling-box instructions, presumed exhaustive roof options and nominal field dimensions are historical, not current instructions.

- **Watermark (`date -u`):** `2026-12-10T08:26:44Z`
- **Bead:** `unit4-c7l` (`IN_PROGRESS`, actor `ag-unit4-pm2-macbook`)
- **Repository & Branch:** `tisa-a11y/unit4-wiki-pages` · `feat/kitchen-hood-exhaust-20261209` (Draft PR `#38`: https://github.com/tisa-a11y/unit4-wiki-pages/pull/38)
- **Edition & Publish State:** Staged `R10` 3-tier suite implementing **`[RUL-20261209-14]`** (*"if there are options, give instructions for both, don't make me choose what I haven't researched or had time to look into"*) and **`[RUL-20261209-13]`** (*"skip the opus reviewer"*):
  1. **Builder Plan (`builder-en.html/pdf`, 6 pp `HE-01..HE-06`):** Full technical drafting reference with side-by-side `1:6` & schematic details, pipe-cut formulas, waterproofing sequences, and net-vs-buy schedules for **BOTH Flat-Roof Options** (`HE-03`: Option A `8"–12"` Tall Cone vs. Option B Site-Built `11"×11"` Inside `2×10`/`2×12` Wood Curb `8"+` above membrane + `45°` cants + `14-1/2"` curb cap), **BOTH 3-Sided Ceiling-Box Joinery Options** (`HE-02`: Option A Square Butt-Lap `1×14` Pine vs. Option B `45°`-Mitered `3/4"` Poplar on the same four `2×2` cleats), and **BOTH Pre-Cut Makeup-Air Paths** (`HE-05`: Path A Natural Infiltration Draft Check vs. Path B Interlocked `6"`–`8"` Damper).
  2. **Dedicated Guided Plan (`guided-en.html/pdf`, 10 pp `Part 0..Part 8` across `Sheet 1..10`):** Warm `#fffefa` field Crew-Guide (`src/guided_crew_edition.py`) with **19 focused diagrams**, dedicated full-sheet **`Part 4A` (Sheet 5/10: Roof Option A Tall Cone)** AND **`Part 4B` (Sheet 6/10: Roof Option B Wood Curb)**, dual-option ceiling-box instructions in **`Part 5` (Sheet 7/10)**, rule-12 `Field decision` cards explaining when and how to choose on site without blocking on an unresearched owner pick, and printable checkbox cards for Supplies (`Part 6`, with separate Option A & Option B rows) and Tools (`Part 7`).
  3. **Dedicated Mobile-First Interactive Plan (`index.html` + `hood-exhaust-app.js` + `content/data/kitchen-hood-exhaust-plan-data.json` + `plans/vendor/u4-plan-nav.js`, 5 steps, one step on screen at a time):** Phone-native `360`-unit SVGs above the fold (`firstSvgTop <= 260 px`, zero SVG text clipping) with **live 1-tap `[Option A: Tall Cone]` / `[Option B: Wood Curb]` toggles on Steps 3 & 4** and **`[Option A: Butt-Lap Pine]` / `[Option B: 45° Poplar]` toggles on Step 5** that dynamically redraw the step SVG, pipe/board cut math, step checklist, and active shopping badge while keeping all screens under the `390×844` control (`<= 18` task) and word (`<= 255` stage) budgets.
  Iterating printed sheets in English first per `[RUL-20261208-12]`; verified `origin/main` has zero `plans/kitchen-hood-exhaust/`; pre-publish gate runs on the 3 independent specialized Gemini reviewers (`[RUL-20261209-09]`; Opus skipped per `[RUL-20261209-13]`); awaiting Tisa's publish go per `[RUL-20261206-11]` before merging to `origin/main` and generating `_es.pdf`.

## 1. Locked Owner Rulings & Dual-Option Coverage (`[RUL-20261209-14]`)
- **Locked Owner Rulings:**
  - **`[RUL-20261209-04]` (Tisa, `2026-12-09 16:34–16:37 PT`):** Straight-up vertical `6"` smooth rigid metal hood exhaust through `121-1/2"` ceiling, `66"` attic cavity, and flat roof with **`0` elbows**; isolated plan with full materials buy takeoff mandatory; `plans/kitchen-west-ks4/` updated to this route only.
  - **`[RUL-20261209-05]` (Tisa, `2026-12-09 17:24–17:26 PT`):** Confirmed **ONLY** the `1-gang` hood electrical rough-in box (`HD-1`, Dining Subpanel Circuit `#7`) is roughed in on site (`West wall wood hood backing` kept as a prerequisite under the West Range Wall Plan to verify before close-in), and asked whether the `R1` flat-roof cap height was too low above the roof penetration.
  - **`[RUL-20261209-06 .. -08]` (Tisa, `2026-12-09 17:28–20:59 PT`):** Dedicated Guided Plan, Builder Plan, and mobile-first Interactive Plan complete with equipment & supplies, genuinely distinct by purpose, and intuitive on phone.
  - **`[RUL-20261209-09]` & `[RUL-20261209-13]` (Tisa, `2026-12-09 22:27:54 & 23:19:58 PT`):** Run 3 independent specialized Gemini reviewers with loaded role-specific skills; skip the Claude Opus reviewer.
  - **`[RUL-20261209-14]` (Tisa, `2026-12-09 23:24:57 PT`):** *"if there are options, give instructions for both, don't make me choose what I haven't researched or had time to look into"* — Both viable options are fully drawn, dimensioned, scheduled, and instructed side by side:
    1. **Flat-Roof Penetration (`8"` minimum vertical height above membrane; both use the same `3 × 5-ft` `26-gauge` pipe sticks & `12"–18"` clear raised `6"` gooseneck damper cap):**
       - **Roof Option A (Tall-Cone Flashing Jack — positive-draining roof):** `8"–12"` tall-cone flat-roof flashing jack bonded by crew + pipe cut to `cone + 4"` (`12"–16"` above deck; `23-3/4"–27-3/4"` pre-cut 3rd stick) + `6"` storm collar `1/4"` above cone + `6"` gooseneck cap.
       - **Roof Option B (Site-Built Wood Roof Curb — ponding zone or thick gravel roof):** `11"×11"` inside (`14"×14"` outside) `2×10` (`9-1/4"`) or `2×12` (`11-1/4"`) Douglas fir curb anchored `8"+` above membrane + four `45°` cant strips + crew base flashing wrapped up & over curb top + pipe cut to `curb + 3"` (`12-1/4"–14-1/4"` above deck; `~24"–26"` pre-cut 3rd stick) + `14-1/2"×14-1/2"` metal counterflashing cap adapter screwed horizontally through `2"` side skirt only + `6"` storm collar & gooseneck cap.
    2. **3-Sided Painted Ceiling Box (`8-7/8" × 7-5/8"` clear inside opening on the same four `2×2` corner cleats & two `12"` `2×4` attic blocks; ripped to `measured gap + 1"`):**
       - **Ceiling-Box Option A (Square Butt-Lap `1×14` Primed Pine):** Straight `90°` cuts (`10-3/8"` front overlapping two `7-5/8"` square side returns), shellac/alkyd primer on all 6 faces, `18-gauge` corner brads + `16-gauge` cleat nails.
       - **Ceiling-Box Option B (`45°`-Mitered `3/4"` Primed Poplar — zero visible end-grain):** `45°` front miters (`10-3/8"` outer front + two `8-3/8"` outer sides), PVA-glued & cross-pinned on bench, all 6 faces primed, slid over the same 4 cleats & pinned (`16-gauge`).
    3. **Pre-Cut Makeup-Air Check (`685 CFM` hood + attic gas furnace):**
       - **Path A:** Heating contractor confirms natural infiltration passes worst-case closed-window furnace draft check (verified at heating start-up; `0` added duct).
       - **Path B:** Heating contractor installs an interlocked `6"`–`8"` fresh-air makeup damper in heating scope via current relay on Circuit 7 (this straight-up `6"` hood duct installs identically).

## 2A. Verified vs. Planned Dimensions & Straight-Up Vertical Takeoff (`0` Elbows, All 3 Sticks Crimped End Down)
- **Kitchen West Range Wall (`kitchen/SPEC.md`):** `66-1/4"` wide (`Facing West`: South = `0"` left, North = `66-1/4"` right: `18"` south base + `30"` range bay + `18"` north base + `1/4"` north wall filler scribe — verify on site); planned hood & `6"` pipe centerline = **`33"`** (`3-3/4"` collar center off finished wall tile -> `3/4"` behind pipe at `33"` center, `7/8"` to `1-3/4"` along curved pipe wall opposite the offset `35-1/4"` planned `1-gang` box with `2-3/4"` cover plate); Magicplan ceiling = **`121-1/2"` AFF** (`122-1/4"` off bare subfloor at provisional `t = 3/4"` — verify floor buildup on site).
- **Appliances (`documents/manuals/`):** `Zephyr Savona ZSA-E30AS` (`29-7/8"` W × `19-7/16"` D × `10-3/4"` canopy; `8-5/8"` W × `7-1/2"` D telescoping stainless chimney covers `111"–117"` AFF; `685 CFM`; `6"` vertical round outlet; `100` eq. ft max) over `Viking VGCC5304BSS` (`30"` gas range, `36"` target cooktop, `1"` island trim -> `30"–36"` clearance = `66"` min AFF up to `measured HD-1 cover-plate bottom − 12"`, **`70-1/4"` upper stop if plate bottom is `82-1/4"` AFF; `67"` AFF planned** -> `77-3/4"` collar).
- **Attic Clear Cavity (`attic/SPEC.md` line 60, `hvac/SPEC.md` line 53):** **`66"` (`5 ft 6 in.`)** recorded near attic hatch (verify at `33"` plumb line).
- **Net Straight `6"` Pipe (`142-3/4"` Option A / `141"–143"` Option B Nominal; `11 ft 3 in to 12 ft 7 in` Full Range Across Both Options):** **`3` sticks of `6" × 5-ft` `26-gauge` smooth galvanized pipe (`15 ft`; all 3 sticks oriented crimped end pointing DOWN; 1st stick lowered vertically from the `66"` attic through the ceiling hole into the `77-3/4"` hood collar) + `2` backup connector sleeves + `0` elbows** (`42` of `100` eq. ft).

## 2B. Measured `390×844` Mobile Crew-Screen Counts (`plan-producer` `2026-12-09-r26` §0A — Option A & Option B Verified)
Measured via headless Chrome Playwright at `390×844` CSS px (`?lang=en&embed=1`, drawers collapsed, all step tabs & arrows `>= 44 px` tall, zero SVG text clipping in both Option A and Option B):

| Crew Screen | First SVG Top (`target <= 310 px`) | Scroll Height (`target <= 2.95 screens`) | Tappable Controls (`target <= 18 task / <= 25 total`) | Visible Words (`target <= 255 stage / <= 355 incl. SVG`) | Result |
|---|---:|---:|---:|---:|---|
| Step 1 (`#step-1`, Option A) | `258 px` (`<= 310 px`) | `2.66 screens` (`<= 2.95`) | `18` task / `24` total (`<= 18` / `<= 25`) | `240` stage / `314` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 2 (`#step-2`, Option A) | `258 px` (`<= 310 px`) | `2.74 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `241` stage / `315` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 3 (`#step-3`, Option A) | `258 px` (`<= 310 px`) | `2.63 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `244` stage / `333` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 4 (`#step-4`, Option A) | `239 px` (`<= 310 px`) | `2.59 screens` (`<= 2.95`) | `15` task / `21` total (`<= 18` / `<= 25`) | `236` stage / `317` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 5 (`#step-5`, Option A) | `258 px` (`<= 310 px`) | `2.79 screens` (`<= 2.95`) | `17` task / `23` total (`<= 18` / `<= 25`) | `247` stage / `341` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 4 (`#step-4`, Option B Curb) | `258 px` (`<= 310 px`) | `2.69 screens` (`<= 2.95`) | `14` task / `20` total (`<= 18` / `<= 25`) | `246` stage / `331` incl. SVG (`<= 255` / `<= 355`) | PASS |
| Step 5 (`#step-5`, Option B Poplar) | `258 px` (`<= 310 px`) | `2.79 screens` (`<= 2.95`) | `17` task / `23` total (`<= 18` / `<= 25`) | `248` stage / `342` incl. SVG (`<= 255` / `<= 355`) | PASS |

## 3. Staged Artifact Inventory & SHA-256 Hashes
| File | Role | Bytes | SHA-256 |
|---|---|---:|---|
| `src/hood-exhaust-data.json` | Canonical R10 dual-option dimensions, supplies (Option A & Option B), tools & 5 rule-12 field decisions | `24,989` | `83c368e660e9e20011f2ad53ecebccfff9b560e35a6a3d241db3edfb56ab4188` |
| `src/build_hood_exhaust.py` | Deterministic R10 Technical Builder Plan (6pp HE-01..HE-06) HTML & SVG generator covering both options | `73,345` | `8f49175123549b57bcdf942d310986410342ea275eadbeb43eb069d1261e7e29` |
| `src/guided_crew_edition.py` | Deterministic R10 Crew-Guide Edition Guided Plan (10pp, 19 diagrams incl. Part 4A & Part 4B) | `77,137` | `b495887111b26b025e408ea0526dc589b5cd165d56f40d1a11030781f36d254f` |
| `src/check_hood_exhaust.py` | Print-sheet hygiene + Playwright overflow / SVG clip / overlap / >=8pt / nowrap-fraction gate | `6,281` | `f1c8b6e9d2b3a3d17291da4a25424dc71eccff43b2f2875a786828a4a5a856f6` |
| `builder-en.html` | Technical Builder Plan HTML source (HE-01..HE-06) | `71,431` | `308b493fe6312a122a3d15b95aec0c1d722e2fc15d48bc4f300dee0fa7f265eb` |
| `builder-en.pdf` | Plain-Chrome Letter PDF (6 pages: HE-01..HE-06) | `1,001,825` | `ce299753920d36044d41237bb44ed2271ea1f9b0a9a3037bccfa816229cf685a` |
| `guided-en.html` | Crew-Guide Edition Guided Plan HTML source (Part 0..Part 8 incl. Part 4A & Part 4B) | `103,889` | `ca0470a52beb41753508c9fda251ee02e61a79e62ab58bc9b272f7fb93b72957` |
| `guided-en.pdf` | Plain-Chrome Letter PDF (10 pages: Sheet 1..10) | `1,972,579` | `708c99678fcf86462b2e04bfa807e53b143377caf1cf285b8c1bb994084104c0` |
| `index.html` | Mobile-first one-step-at-a-time Interactive Plan shell, >=44px tab targets & clean @media print CSS | `10,731` | `99cd7a3e316a0730dde21b7a4c8a5b6b9e771255349e505c43ef06d00cc7172f` |
| `hood-exhaust-app.js` | Mobile-first Interactive Plan renderer with live Roof Option A/B & Box Option A/B SVG + step toggles | `128,051` | `a5fe11bb8755ef258e5511a6184d9b5daca5193c5097c9c326cea82a02bd936e` |
| `content/data/kitchen-hood-exhaust-plan-data.json` | Canonical Interactive Plan JSON seed (byte-identical to SMB kitchen/) | `28,704` | `3f5090845fefd3fd077cc12d05ee64d4b3f08b695f5b1be3fa9898ce1369ef98` |
| `content/data/kitchen-west-ks4-plan-data.json` | Companion West Range Wall JSON seed synced 1:1 with straight-up R10 dual-option route | `61,132` | `dcfb739af8b4d65098015e808f676ce0e9a96a3788d2a47680645817a1d4c14f` |
| `plans/vendor/u4-plan-nav.js` | Shared interactive nav & STATIC_PDF_MAP entry (EN guided-en.pdf; empty ES hidden) | `83,020` | `904c97936d5b565448717d8f343f1b57abe98893e8e74971c0e4784865b9457a` |

## 4. How to Change This Plan (Plain Chrome, Zero Special Build Tools)
1. Edit `plans/kitchen-hood-exhaust/src/hood-exhaust-data.json` (or `src/build_hood_exhaust.py` / `src/guided_crew_edition.py`) and regenerate HTML:
   ```bash
   python3 -B plans/kitchen-hood-exhaust/src/build_hood_exhaust.py
   ```
2. Run print-sheet hygiene, overflow, SVG collision, `>= 8.0 pt` effective font-size, and `span.nb` unbroken-fraction gate:
   ```bash
   python3 -B tools/check_print_sheets.py plans/kitchen-hood-exhaust/builder-en.html plans/kitchen-hood-exhaust/guided-en.html
   /Users/tisavo/Code/unit4-pages-fix2-staging/.venv/bin/python3 -B plans/kitchen-hood-exhaust/src/check_hood_exhaust.py
   ```
3. Rebuild `builder-en.pdf` (6 pages) and `guided-en.pdf` (10 pages) with plain Google Chrome and isolated `--user-data-dir`:
   ```bash
   TMP_CHROME_DIR="USD (mktemp -d)"
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --user-data-dir="USD TMP_CHROME_DIR/b" --print-to-pdf=plans/kitchen-hood-exhaust/builder-en.pdf \
     "file://USD (pwd)/plans/kitchen-hood-exhaust/builder-en.html"
   "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
     --user-data-dir="USD TMP_CHROME_DIR/g" --print-to-pdf=plans/kitchen-hood-exhaust/guided-en.pdf \
     "file://USD (pwd)/plans/kitchen-hood-exhaust/guided-en.html"
   rm -rf "USD TMP_CHROME_DIR"
   ```

## 5. Open Field & Owner Items (Both Options Instructed; Printed Explicitly as Open)
1. **OPEN (Both Options Fully Instructed — Select After Roof Check) — Flat-roof exit Option A (`8"–12"` tall cone) vs. Option B (`11"×11"` inside `2×10`/`2×12` wood curb `8"+` tall + curb cap):** Crew inspects slope and membrane in Part 2 before buying Option A or Option B flashing materials.
2. **OPEN (Both Options Fully Instructed) — 3-sided ceiling box Option A (square butt-lap `1×14` pine) vs. Option B (`45°`-mitered `3/4"` poplar) & paint color:** Both use the same four `2×2` cleats; confirm paint shade/sheen with owner before topcoat and cut height after raising covers.
3. **OPEN (Both Paths Documented) — Pre-cut makeup-air check (Path A natural infiltration draft test vs. Path B interlocked `6"`–`8"` fresh-air damper):** Heating contractor confirms before roof cut; crew waits for owner's go.
4. **OPEN — Old south-chase former kitchen duct cap:** Keep disconnected; trace endpoints and measure diameter before buying cap.

## 6. Skills Loaded (`read_file` Verified)
- `/Users/tisavo/Agent-Skills/skills/plan-producer/SKILL.md` (`2026-12-09-r26`)
- `/Users/tisavo/Agent-Skills/skills/unit4-plan-producer/SKILL.md` (`2026-12-09-r8`)
- `/Users/tisavo/Agent-Skills/skills/builder-drawings/SKILL.md` (`2026-12-08-r9`)
- `/Users/tisavo/Agent-Skills/skills/unit4-interactive-plan-builder/SKILL.md` (`2026-12-09-r17`)
- `/Users/tisavo/Agent-Skills/skills/unit4-ux-ui-and-usability/SKILL.md` (`2026-12-09-r7`)
- `/Users/tisavo/Agent-Skills/skills/unit4-hvac-and-venting/SKILL.md` (`2026-12-09-r3`)
- `/Users/tisavo/Agent-Skills/skills/hvac-venting-flue/SKILL.md` (`2026-12-08-r2`)
- `/Users/tisavo/Agent-Skills/skills/appliance-install-crosscheck/SKILL.md` (`2026-12-09-r5`)
- `/Users/tisavo/Agent-Skills/skills/trade-roofing-exterior/SKILL.md` (`2026-12-03-r1`)
- `/Users/tisavo/Agent-Skills/skills/trade-carpentry/SKILL.md` (`2026-12-04-r1`)
- `/Users/tisavo/Agent-Skills/skills/trade-painting-finishes/SKILL.md` (`2026-11-30-r2`)
- `/Users/tisavo/Agent-Skills/skills/sf-code-check/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-materials-and-orders/SKILL.md` (`2026-12-08-r4`)
- `/Users/tisavo/Agent-Skills/skills/unit4-electrical-specialist/SKILL.md` (`2026-12-08-r11`)
- `/Users/tisavo/Agent-Skills/skills/trade-electrical/SKILL.md` (`2026-12-08-r13`)
- `/Users/tisavo/Agent-Skills/skills/preserve-drive-file-id/SKILL.md` (`2026-12-03-r1`)
