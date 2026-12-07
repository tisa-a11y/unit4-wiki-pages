# HANDBACK-R6 — K1 residual: run-9 drawing order on E-06A-kitchen

Executor: bounded executor (Claude Fable), worktree `/Users/tisavo/Code/unit4-whole-electrical-update-20261204`, branch `feat/whole-unit-electrical-master-20261204`.
Base: `8b70728bec9a14c1e4ae0bae85c261174d039c69` (HANDBACK-R5). Finding: 6d readback / oversight — the "North entry · lighting branch" card (`<g data-kitchen-run="9">`, hard-coded in `.field-review/branch-r4/kitchen.py`) drew run 9 lighting junction → JB-KIT-LIGHT → SW-ENTRY, contradicting the corrected K1 sentence under it.

**Corrections commit: `1f46ccad9da1e177fdb24ab6a2561daf3fdf263b`** — "E-06A-kitchen: draw run 9 feed to SW-ENTRY before JB-KIT-LIGHT (K1 residual)" (trailer `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>` as instructed). This file is committed on top in a second commit.

## Path data, before → after

Nodes (unchanged, from the kitchen source `4bea53d` `accessible_attic_jboxes` and the card's own markup): lighting junction diamond (169,141); JB-KIT-LIGHT (128,132); SW-ENTRY (141,108), end marker circle at SW-ENTRY; label `SW-ENTRY` at (139,102).

| | Before (one path) | After (two paths, same `<g data-kitchen-run="9">`) |
|---|---|---|
| Segment 1 — feed, shared lighting junction → SW-ENTRY | `M169 141H155V132H128V108H141` (169,141 → 155,141 → 155,132 → **128,132 = JB-KIT-LIGHT** → 128,108 → 141,108) | `M169 141H155V108H141` (169,141 → 155,141 → 155,108 → 141,108; touches no other node) |
| Segment 2 — switched cables, SW-ENTRY → JB-KIT-LIGHT | — | `M141 108H128V132` (141,108 → 128,108 → 128,132; the former x=128 leg, reversed) |

Exact HTML change in both masters (verified `head.replace(OLD,NEW) == current`, one occurrence, nothing else):

- OLD: `<g data-kitchen-run="9"><path d="M169 141H155V132H128V108H141" stroke="#345b51" stroke-width="1.7" stroke-dasharray="none" fill="none"/><circle cx="141" cy="108" r="2.5" fill="white" stroke="#29473d"/></g>`
- NEW: `<g data-kitchen-run="9"><path d="M169 141H155V108H141" stroke="#345b51" stroke-width="1.7" stroke-dasharray="none" fill="none"/><path d="M141 108H128V132" stroke="#345b51" stroke-width="1.7" stroke-dasharray="none" fill="none"/><circle cx="141" cy="108" r="2.5" fill="white" stroke="#29473d"/></g>`

Style: the sheet distinguishes *runs* (circuits) by dash pattern (`none`, `5 2`, `2 2`) and shows the Subpanel → lighting-junction feed grey-dashed; it has no feed-vs-switched convention, so both segments keep run 9's existing solid style and no legend was added.

Generator (`.field-review/branch-r4/kitchen.py`): line 38 `card()` now emits one `<path>` per segment when `trace` is a tuple (single-string traces produce byte-identical markup, so runs 2/3/5/6/7/8 are unchanged); line 48 run-9 tuple is `(9,('M169 141H155V108H141','M141 108H128V132'),'none',(141,108),(139,102,'SW-ENTRY','end'))`.

## How the outputs were regenerated (and what "the chain" really is)

The author's scripts are one-shot migrations, not an idempotent build: `project.py` and `light-tree.py` rewrite the masters from the pre-R3 base, and `kitchen.py` additionally edits `content/data/whole-unit-electrical-master-data.json`, `content/packets.json`, `plans/whole-unit-electrical/master-details.{js,css}` and *inserts* the E-06A-kitchen section. Re-running them on the committed candidate would duplicate the section and touch out-of-scope files, so they were not re-run end-to-end (R5 did not run them either; it edited their strings and ran `check.py`).

What was done instead, so the markup still comes from the generator code:
1. A scratch driver `exec`s `kitchen.py`'s own `lab()`/`card()` definitions (lines 30–43, read from the file) and its line-48 `rows.append(card('JB-KIT-LIGHT', …))` with the same inputs (kitchen source `4bea53d` via `git show` in `/Users/tisavo/Code/unit4-kitchen-electrical-author-20261204`). **Fidelity proof:** before editing, the generated article was found verbatim (count 1) in both masters.
2. After editing `kitchen.py`, the same driver produced the new article; it replaced the old article in both masters (count 1 each).
3. `python3 .field-review/branch-r4/check.py` (the author's render tool) regenerated both PDFs and `kitchen-routes-{EN,ES}.png` / `mobile-es.png`.

## SHA-256 (after)

| File | sha256 |
|---|---|
| `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html` | `e413913e53aec7f16dff172db720b982ab16dd7ebede2a1b19ccbe05ea23cd57` |
| `documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html` | `e7c443f8fb1ca6e4c263a11897ef110cd741e7601967b086318243ec89b48b0b` |
| `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf` | `734e8f6a8c096ae0cd92a552cb2fcfdbfe8319cd3e4b821b0e60a6c41f79e592` |
| `wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf` | `65c6cdb4d35f6bf5bd4c4ce8338d6d5fa49e03a208573a65ab24ec49a6d5284a` |
| `.field-review/branch-r4/kitchen-routes-EN.png` | `3937fb67632bfc9998fde2c8d0622f55a39d078efb48ad544177918b57cf8375` |
| `.field-review/branch-r4/kitchen-routes-ES.png` | `c07631cee65e52280a36f4f8e62a8310d981355b3c267258e0524d2485e3d217` |
| `.field-review/branch-r4/mobile-es.png` | `641e38c6b904b870b335c820f9232f5f2f099ed92860e7e7f19af96a32949923` |
| `.field-review/branch-r4/kitchen.py` | `2524b0ec5601cb978206d10c86e4d0c4fe3511b3d52ded72273c149caeb3c9a3` |
| `.field-review/branch-r4/attic-map-and-flow.json` | `7a707108a8ac1eb690f28ec2551205fbb07c1eb7648c2bc65ebab8ddd6479daf` |

`mobile-es.png` regenerated byte-identical (it shows the atlas's second article). `wiki-images/…E01_*.png` untouched (page 1 unchanged).

## Verification commands and results

- `python3 -m py_compile .field-review/branch-r4/kitchen.py` → ok.
- HTML diff vs `8b70728`: EN and ES `head has OLD once: True | cur has NEW once: True | cur has OLD: 0 | head.replace(OLD,NEW)==cur: True`. `git show --stat 1f46cca`: 2 HTML (1 line each), 2 PDFs, 2 PNGs, `kitchen.py` (4 lines).
- `python3 .field-review/branch-r4/check.py` → `exit=0`; `attic-map-and-flow.json`: EN pdf `734e8f6a…e592`, ES `65c6cdb4…284a`, `pages 13`, `printed_routes [3,7,8,2,5,6,9]`, iframe navigation `whole-unit-electrical/es`@390 and `dining-subpanel/en`@1024 true, seven kitchen routes true. (The tool's own asserts cover: E-02A/E-06A/E-06A-routes bodies unchanged vs `9a5db8f`, 13 sheets, kitchen leaf fits, `[data-kitchen-run]` count 7.)
- Read-only 13-sheet fit check (Playwright + installed Chrome, 1152 px print media, author's overflow rows): EN `sheets=13 all_fit=True`, ES `sheets=13 all_fit=True`; rendered K1 and kitchen-interface sentences unchanged from R5.
- PDF text readback (macOS PDFKit): EN/ES `pages=13`, K1 and S1 strings present, `#17–#18` absent.
- Visual: `kitchen-routes-EN.png` viewed — the solid run-9 line leaves the Lighting JB diamond, runs up to the SW-ENTRY circle first, then back along the north wall and down to the JB-KIT-LIGHT square.
- Run-9 footage: no per-run length/footage text is tied to run 9 on E-06A-kitchen, in the masters (no "62 ft" text exists in the whole-unit masters), or in `planned_wire_routes`/schedule space 9 of `content/data/whole-unit-electrical-master-data.json` (route prose only, no feet). Nothing to change; the kitchen sheets' "≈ 62 ft" origin note remains the kitchen owner's item (d34.3 / e1).
- `python3 tools/fast_preflight.py` (CLAUDE.md rule-4 gate, run after the commit; working tree clean afterwards), tail:
    [fast-preflight] FAIL airlock /Users/tisavo/Code/unit4-whole-electrical-update-20261204/content/data/whole-unit-electrical-master-data.json:
    FIREWALL BLOCKED (exit 2): Forbidden financial key pattern 'source_receipt' in public payload
    
    exit=2

  **Pre-existing, not caused here:** the airlock FAIL is on `content/data/whole-unit-electrical-master-data.json` key `source_receipt`. That key is present in the author's candidate `7a1619f` (1 occurrence) and absent at the merge base `5b96152`; `git diff --stat 7a1619f HEAD -- content/` is empty, so none of the R5/R6 commits touched it. It is the candidate owner's item (airlock, CLAUDE.md rule 3), outside this bounded correction.

## Not done

- Not pushed; no installs; no stash; no model/service calls beyond the tool's ephemeral localhost file server.
- `project.py` / `light-tree.py` were not re-run (see above); they were not changed in this round.
- `.field-review/branch-r4/attic-map-and-flow.json` rewritten by the tool, left untracked as before.
- The interactive routes (`plans/whole-unit-electrical`) render the same E-06A-kitchen markup through the master-details iframe (check.py's navigation check passed); no separate interactive build was run.
