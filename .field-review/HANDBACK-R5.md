# HANDBACK-R5 — K1 and S1 text corrections (6d independent review R3)

Executor: bounded text-correction executor (Claude Fable 5.1), worktree `/Users/tisavo/Code/unit4-whole-electrical-update-20261204`, branch `feat/whole-unit-electrical-master-20261204`.
Input candidate: `7a1619f70704d2a5866b0bfec2427852060b5779`. Review applied: `WHOLE-UNIT-ELECTRICAL-INDEPENDENT-REVIEW-R3.md` (Claude 6d), sections "Required corrections" K1 and S1 only.

**New HEAD (corrections commit): `0ad28892deeb4302658d57516c24e5efcb35c795`** — "E-06A/E-02: K1 kitchen #9 order and S1 spare label (6d R3 corrections)". This handback file is committed on top of it in a second commit (its sha is reported in the executor's final message; it cannot be written into itself).

## Before / after (every changed string)

Lines are 1-based. HTML "before" lines are in `7a1619f`; "after" lines are in `0ad2889`. The HTML lines after the spares box shift by −1 because one `<text>` element was removed.

| Item | File | Line before → after | Before | After |
|---|---|---|---|---|
| K1 | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | 1604 → 1603 | Kitchen branch: JB-KIT-LIGHT → SW-ENTRY → kitchen lights. | Kitchen branch: shared lighting junction → SW-ENTRY (one feed) → three switched cables → JB-KIT-LIGHT → main light, pendants, under-cabinet. |
| K1 | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | 1604 → 1603 | Cocina: JB-KIT-LIGHT → SW-ENTRY → luces. | Cocina: caja de luces compartida → SW-ENTRY (una alimentación) → tres cables conmutados → JB-KIT-LIGHT → luz principal, colgantes, bajo gabinete. |
| K1 (kitchen-interface sheet E-06A-kitchen) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | 1605 → 1604 | The proposed non-bathroom lighting junction sends a branch to JB-KIT-LIGHT and the entry controls. | The proposed non-bathroom lighting junction sends one feed to SW-ENTRY (entry controls); three switched cables then run to JB-KIT-LIGHT. |
| K1 (kitchen-interface sheet E-06A-kitchen) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | 1605 → 1604 | La caja propuesta de luces fuera del baño deriva hacia JB-KIT-LIGHT y el control de entrada. | La caja propuesta de luces fuera del baño envía una alimentación a SW-ENTRY (control de entrada); tres cables conmutados llegan después a JB-KIT-LIGHT. |
| S1 (E-02 riser spares box, SVG text) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | 376–377 → 376 | `#11 Only` (y=164) + `#17–#18` (y=176, second text element) | `#11, #19–#20` (y=164; the y=176 text element removed) |
| S1 (E-02 riser spares box, SVG text) | `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | 376–377 → 376 | `Solo #11` (y=164) + `#17–#18` (y=176, second text element) | `#11, #19–#20` (y=164; the y=176 text element removed) |
| S1 generator | `.field-review/branch-r3/project.py` | 12 → 12 | pair `('#17–#20</text>','#17–#18</text>')` | two pairs replacing the base `#11 Only`/`Solo #11` + `#17–#20` text elements with the single `#11, #19–#20` element (EN and ES) |
| K1 generator (intermediate text) | `.field-review/branch-r3/project.py` | 73 → 73 | `→ JB-KIT-LIGHT → SW-ENTRY → kitchen lights. → …` / `→ JB-KIT-LIGHT → SW-ENTRY → luces de cocina. → …` | `→ shared lighting junction → SW-ENTRY (one feed) → three switched cables → JB-KIT-LIGHT → main light, pendants, under-cabinet. → …` / `→ caja de luces compartida → SW-ENTRY (una alimentación) → tres cables conmutados → JB-KIT-LIGHT → luz principal, colgantes, bajo gabinete. → …` |
| K1 generator (final text) | `.field-review/branch-r3/light-tree.py` | 28 → 28 | `.replace(<old intermediate>, "Kitchen branch: JB-KIT-LIGHT → SW-ENTRY → kitchen lights. …")` (+ ES) | `.replace(<new intermediate>, "Kitchen branch: shared lighting junction → … under-cabinet. …")` (+ ES) |
| K1 generator (kitchen-interface) | `.field-review/branch-r4/kitchen.py` | 48 → 48 | same two sentences as the HTML before (EN/ES) | same two sentences as the HTML after (EN/ES) |

S1 wording decision: the reviewer's fix is that the box "read `#11, #19–#20`". The box had two value lines (`#11 Only` / `#17–#18`); they are replaced by the single literal `#11, #19–#20` on the first line and the second (now empty) line is dropped. The box, its `3 SPARES` / `3 RESERVAS` heading, position and the J-box note are untouched (rendered check: spares box reads "3 SPARES / #11, #19–#20").

## SHA-256 (after)

| File | sha256 |
|---|---|
| `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | `1b1b417af0a16a43bc0880a9f428d413ce29f0722b4564596bee7d8b44634a47` |
| `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | `4d62695bd2c07675d115f194be21678f554034aa35be767acf0dae32be7d1b82` |
| `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf` | `9cf68a91647e6461dfed5792d0f5033b6643269e422fc7f5e092c0bb61647926` |
| `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf` | `5a553ca54f891383764e563a2b7bc2be6aded4533c0b09bc4dbbf587fbf599a1` |
| `.field-review/branch-r4/kitchen-routes-EN.png` | `37171501582a34a65ca8c13639d328c6ac469a1155e8eff65327f4eec40b704e` |
| `.field-review/branch-r4/kitchen-routes-ES.png` | `c264fc8cef1e70cd4ecaf1e859599c3f38b0d42b6bd2b3aa64617eb5ec3b02eb` |
| `.field-review/branch-r4/mobile-es.png` | `641e38c6b904b870b335c820f9232f5f2f099ed92860e7e7f19af96a32949923` |
| `.field-review/branch-r4/attic-map-and-flow.json` | `f062034d64cb50ac1940e69568b8d54fafe821beace35714c8884152958e2735` |
| `.field-review/branch-r3/project.py` | `a29c86eb5fd13ea02a14a5873362721b2ec1ad31c067c9f10af0a3aadebd29a0` |
| `.field-review/branch-r3/light-tree.py` | `2ab1071d19deac9072999297fd6d4647a8ffb773b45df50a1efad2ba6f45a9f3` |
| `.field-review/branch-r4/kitchen.py` | `310be7738b2da79083c0f521a6c9d5da39902dbb4f1d0fb92ae64bbd4237fe61` |

`mobile-es.png` was regenerated by the author's tool and is byte-identical to the R4 copy (it shows the kitchen atlas article, not the changed sentences). `wiki-images/2026-11-29_U4_electrical-master-E01_*.png` (E-01, page 1) were not regenerated: page 1 is unchanged and the author's E-01 preview step (`.field-review/branch-r3/pdf.py`, pypdfium2, asserts 12 pages) is not runnable here (`pypdfium2` is not installed in the author's Python 3.14 and the assert is stale at 13 pages). Their hashes are unchanged: EN `66b1c144772330fe739871924b1d5e5f61552c56a8319564a01dc0e012c8771d`, ES `dc010cf5f39d10eb5095d3bc4bbe8b339c5d215d04ffba9e41ab0ac6e421ef78`.

## Commands run (from the worktree root) and output tails

1. Edits: one scratch script applying exact-match, count==1 replacements to the two HTML masters and the three generator scripts, then `python3 -m py_compile .field-review/branch-r3/project.py .field-review/branch-r3/light-tree.py .field-review/branch-r4/kitchen.py` → `compiled-ok`.
2. Grep, old strings (`JB-KIT-LIGHT → SW-ENTRY`, `sends a branch to JB-KIT-LIGHT`, `deriva hacia JB-KIT-LIGHT`, `#17–#18`, `#11 Only`, `Solo #11`) in EN/ES HTML → `0` / `0`. New strings (`shared lighting junction → SW-ENTRY (one feed)`, `caja de luces compartida → SW-ENTRY (una alimentación)`, `sends one feed to SW-ENTRY`, `envía una alimentación a SW-ENTRY`, `#11, #19–#20`) → EN `3`, ES `3`. `project.py` still contains `#11 Only`/`Solo #11` once each, only as the *source* side of its base-to-candidate replacement pairs (the base HTML carries those strings).
3. PDF + previews, the author's R4 tool exactly as the R4 readback records: `python3 .field-review/branch-r4/check.py` → exit 0 (all built-in asserts passed: E-02A/E-06A/E-06A-routes bodies unchanged vs `9a5db8f`, 13 sheets, kitchen leaf fits, printed routes `[3,7,8,2,5,6,9]`, iframe navigation on `whole-unit-electrical/es` @390 and `dining-subpanel/en` @1024). Output `.field-review/branch-r4/attic-map-and-flow.json`: EN `pdf_sha256 9cf68a91…7926`, ES `5a553ca5…99a1`, `pages 13`.
4. PDF text readback (macOS PDFKit via `osascript -l JavaScript`, no third-party tooling): EN `pages=13 | OLD #17–#18=false | OLD #11 Only=false | OLD JB-KIT-LIGHT → SW-ENTRY=false | OLD sends a branch=false | NEW #11, #19–#20=true | NEW EN K1=true | NEW EN KI=true`; ES `pages=13 | OLD #17–#18=false | OLD Solo #11=false | OLD JB-KIT-LIGHT → SW-ENTRY=false | OLD deriva hacia=false | NEW #11, #19–#20=true | NEW ES K1=true | NEW ES KI=true`.
5. Read-only render/fit check (Playwright + installed Chrome, 1152 px, print media, the same per-sheet overflow rows the author used in `branch-r3/check.py`; writes nothing): EN `sheets=13 all_fit=True spares_text=['#11, #19–#20']`; ES `sheets=13 all_fit=True spares_text=['#11, #19–#20']`; every row `[id, 0, -3|-13]`. Rendered inner text of `#E-06A-branches` first span and the `#E-06A-kitchen` circuit-9 paragraph equals the "after" strings above in both languages.
6. `git diff --stat` before commit: only the two HTML masters (7 +/−) and the two PDFs (binary). `git add` of the nine files listed in the commit; `git commit`; `git log --oneline -2` → `0ad2889 E-06A/E-02: K1 kitchen #9 order and S1 spare label (6d R3 corrections)` over `7a1619f`.

## Not done / notes for the owner

- Nothing beyond K1 and S1 was changed: no data JSON, schedule rows, E-02A, guide, box counts, fill numbers, E-03/E-05 bodies, CSS or interactive routes.
- Not pushed. No installs, no publishing, no model calls, no services started beyond the tool's own ephemeral localhost file server.
- `.field-review/` was entirely untracked at `7a1619f`; this commit adds only the three edited generator scripts and the two regenerated `kitchen-routes-*.png` previews from it (plus this file in the follow-up commit). The rest of `.field-review/` stays untracked as the author left it. `attic-map-and-flow.json` was rewritten by the author's tool (new PDF hashes) but left untracked.
- `.field-review/check_render.py` was not run: it is the pre-R3 renderer (1100 px viewport, 9-sheet era, writes PDFs and E-02A/E-04A/E-06A screenshots) and would have overwritten the R4-tool PDFs with a different build; the author's current tool is `branch-r4/check.py`, which was used. `pdfcheck.py` (asserts 9 pages) and `branch-r3/pdf.py` (asserts 12 pages, needs pypdfium2) are stale for the 13-page master and were not run.
- Reviewer K1 integration note (kitchen sheets' "Dining Subpanel → SW-ENTRY, ≈ 62 ft" origin → "shared lighting junction → SW-ENTRY") is for the kitchen owner (d34.3 / kitchen review e1) and was not touched here.
