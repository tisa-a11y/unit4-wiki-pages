# Kitchen wainscot, 4" MDF ceiling crown and whole-unit trim rollup: save point

Rev R1, English Builder Plan. 12 Letter-landscape sheets, KW-00 to KW-11.

## Status (16 Dec 2026)

- **Staged for Tisa's review on branch `feat/kitchen-wainscot-and-crown-20261216`. Not published.** Not linked from any wiki page, not merged, no Spanish, no crew email.
- Authored 16 Dec by a Gemini seat with no shell (Cloud + MacBook Pro), staged in Unit 4 `to-triage/`. Ported to git the same day by Claude Code (Anthropic, Claude Opus 5.5) on the MacBook Pro.
- Spanish waits for Tisa's publish go (plan-producer §1 rule 6).

## Open question for Tisa (blocks the publish go, not the review)

After seeing R1 drawn at **36" (counter height)**, Tisa asked: "is that what's recommended for ktichens? that height?" The owner record still says 36" LOCKED, so R1 stays at 36" until she answers. Candidates the review compares:
1. **36"**, level with the counter (R1 as drawn).
2. **45"**, level with the West range stone ledge.
3. **41" to 42"**, about one third of the 121-1/2" ceiling (the Hallway rail sits at 41").

Second, smaller choice: West rear-door nook as **1 wide bay** (drawn) or **2 bays**.

A change to 45" or 41" moves every wainscot sheet, the stick counts and the W2-N / entry-switch clearances. It does not change the crown, ceiling blocking or the stone ledge.

## Files

| File | SHA-256 |
|---|---|
| `Unit4-Kitchen-and-Whole-Unit-Wainscot-Crown-Plan-Sheets_R1_EN.html` | `f565d2a063ef298f0c8b7222f8299910a863ab43030300c1ef2582df91defd88` |
| `Unit4-Kitchen-and-Whole-Unit-Wainscot-Crown-Plan-Sheets_R1_EN.pdf` (12 pages) | `d8417e0f1c7971abc39bd0b11cc8f2a2f1a2e333986eaf149bb8a7ca80efd737` |
| `src/build_kitchen_whole_unit_wainscot_plan.py` | `4bdeda6ebd44083c733b20d70f64c8c20ea342bdc21add255b192c0f9ca155e9` |

As-authored (to-triage) hashes, kept for provenance: PDF `decdafa37b15…`, HTML `07639b405e52…`, source tar `a80979581100…`. The first commit on the branch holds those bytes unchanged.

## How to change this plan

Edit `src/build_kitchen_whole_unit_wainscot_plan.py`, then from the repo root:

```
PYTHONDONTWRITEBYTECODE=1 python3 -B plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py
python3 tools/check_print_sheets.py plans/trim-sheets/kitchen/*.html
```

The generator writes the HTML and the plain-Chrome PDF into this folder and runs its own sheet audit (DOM fit, overlap, clipping, banned words). It reads the shared unit floor plan from `plans/trim-sheets/src/data/unit-plan.json`. Never hand-edit the HTML.

## Changes made in the port (16 Dec, Claude Code)

1. Generator made to run from the repo: reads `../../src/data/unit-plan.json`, writes into this folder, builds the PDF with plain Chrome, and falls back to Chrome `--dump-dom` for its audit when Selenium is not installed. With no other edit it reproduced the staged HTML byte for byte.
2. **W2-N window matched to `electrical/SPEC.md` (16 Dec):** "5-1/2" to 6-1/2" E" became "5-1/2" to 6", never more" (KW-00, KW-04, KW-11). The electrician check behind the 16 Dec STOP box found 6-1/2" can break the 24" wall-line reach.
3. **Ceiling lights matched to `electrical/SPEC.md` circuit 8 (16 Dec):** removed the cancelled "main ceiling light" from KW-02, and moved the sink pendant from 87" W to 91-1/2" W. The five recessed lights are a draft with positions not fixed, so they are not drawn here.
4. Readability: `tools/check_print_sheets.py` found 45 items (arrows, exclamation marks, "zero prices" notes, `<=`/`>=` shorthand, "w/ C-10", "#8"). All rewritten in plain words; now 0.
5. KW-09 panel 1: the ledge swatch overlapped the panel's subtitle. Moved down.

## Author checks (16 Dec, on the pushed candidate)

- Generator sheet audit: 12 sheets, min HTML text 12px, min SVG label 12.5px, 283 labels, 0 DOM findings, 0 banned words: PASS.
- `tools/check_print_sheets.py`: 0 findings: PASS.
- `tools/fast_preflight.py`: ok.
- All 12 PDF pages rasterized (`tools/pdf_pages.js`, 1650 px wide) and looked at.

## Holds and open items (as R1 prints them)

- HOLD: ceiling crown blocking goes in, and open-wall tape checks are recorded, before the ceiling drywall. Over East 13" to 27-1/2" N (Dining Subpanel strip), crown nails go up into ceiling blocking only.
- OPEN: floor buildup t (about 3/4") and finished ceiling height after the new drywall.
- OPEN: NW corner stud edge for W2-N; low wall outlets N-LOW and W-NOOK with the electrician.
- OPEN: West nook 1 bay or 2 bays; SW door casing deduction.

## Known gaps not fixed in the port (for the review fix pass)

- KW-11 lists the Living + Dining frame moulding as 1-3/4" #123318, but that profile is still Tisa's open choice (16 Dec Lowe's take-off note), and the published R3 sheets name #105671.
- KW-10 stick bars for the 1×4 rail and 1×2 cap draw only one stick each, while the text lists three.
- The kitchen wainscot and crown are not yet in `kitchen/SPEC.md` or `continuity/CURRENT-DECISIONS.md`; they live only in the 16 Dec owner record. Write them in once Tisa settles the height.

## Review (16 Dec 2026, round 1): FAIL, a fix pass is needed

- The receipt is in the Unit 4 share: `04 Reviews/2026-12-16_Kitchen-Wainscot-Crown-R1_Cross-Family-Review_Gemini.md`.
- Route: consumer Gemini, Task mode, Carbon, one chat per role. Candidate `409c86e`. 0 candidate bytes changed.
- Results:
  - Records: PASS WITH FIXES.
  - Build: FAIL (6 blocking).
  - Reader: FAIL (6 blocking).
- The merged fix list (12 groups) is in the receipt. One Reader finding was rejected: the KW-05 crown band is drawn at 4".
- The W2-N datum item goes to the electrical specialist and `electrical/SPEC.md` before the sheets change.
- Build and Reader each recommend: keep the wainscot at 36", and build the West nook as 2 bays. Both are still Tisa's decisions, along with:
  - the Group 1 frame profile;
  - whether the whole-unit rollup stays on this kitchen plan.

## Preview to Tisa

- 16 Dec 2026, about 17:35 PT, at review start: the PDF was sent to Tisa through the Claude app's file delivery, which reaches her phone. The phone link is the GitHub view of the PDF on the branch: `https://github.com/tisa-a11y/unit4-wiki-pages/blob/feat/kitchen-wainscot-and-crown-20261216/plans/trim-sheets/kitchen/Unit4-Kitchen-and-Whole-Unit-Wainscot-Crown-Plan-Sheets_R1_EN.pdf`. The same link was opened in the Claude Code Browser pane (tab-3). The pane could not be brought forward, because the session was not open in any app window then.
- Draft PR: tisa-a11y/unit4-wiki-pages#68 (do not merge).
- Work record: Bead `unit4-61d.1`.
