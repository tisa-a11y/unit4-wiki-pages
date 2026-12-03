# Unit 4 Crew Wiki (`unit4-wiki-pages`) — Agent Rules
1. Governing specs live on SMB (`/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/<room>/SPEC.md`); never hand-edit `index.html` or commit duplicate `plans/*.json` seeds (use `content/data/*.json`).
2. Keep all interactive `plans/*` and static printable playbooks strictly `1:1` (`scaleX === scaleY`), single-trade, Face-On interior orientation, bare-subfloor `+t` consistent across geometry + labels, and offline-safe (`plans/vendor/`).
3. Enforce the Onsite-vs-Backend Airlock: zero `$` pricing, zero crew names, zero shift dates, zero retired `D04` codes (`Dining Subpanel` only), zero store-return chatter, and zero raw Todoist IDs.
4. Run `python3 tools/fast_preflight.py` (`<10s`) first, visually inspect Regular-vs-Plan desktop/mobile Light/Dark screenshots and rasterized `_EN`/`_ES` PDF pages (`#u4PlanShell` / `?print=1`), then pass `tools/pre_push_gate.py` (`9/9` incl. `usability_gate.py` `13/13`).
5. Require an independent non-author cross-family review (`04 Reviews/`) with `Blocking: None` before pushing substantive plan/UI changes to `origin/main`.
