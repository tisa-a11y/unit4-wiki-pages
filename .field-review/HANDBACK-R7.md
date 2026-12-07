# HANDBACK-R7 — rename `source_receipt` → `source_record` (public firewall key pattern)

Executor: bounded executor (Claude Fable), worktree `/Users/tisavo/Code/unit4-whole-electrical-update-20261204`, branch `feat/whole-unit-electrical-master-20261204`. Base `fea768136cf4f282c6e48412eee9a3c0bdea6fa9` (HANDBACK-R6).

**Commit: `1c8ea55db7215e21895f6b845238468e3b42e46f`** — "electrical master data: rename source_receipt to source_record (public firewall key pattern)". This file is committed on top in a second commit.

## 1. Data file

`content/data/whole-unit-electrical-master-data.json`, line 696, key path `$/key_landmarks_in/dining_subpanel/cable_entry_coordination/source_receipt` → `source_record`. Value unchanged (`to-triage/2026-12-04_1607_agent_attic-electrical-spine-and-circuit-retirement-receipt.md`). Verified: exactly one occurrence; JSON parses; parsed tree identical except the key name; exactly one line differs; file is 1 byte shorter.

| | sha256 |
|---|---|
| pre (fea7681) | `95952a26465582ec2086df444cd0dd03b4ea256a96f0a09f52de975d789010a7` |
| post (1c8ea55) | `8e810a018e860ba983fa91971f9f60bc26f6879f3bbe1beb9495e4531560aea9` |

## 2. Staging inputs / generators under `.field-review` (all untracked; renamed, 1 occurrence each, JSON re-parsed / Python compiled)

| File | pre sha256 | post sha256 | Pinned by |
|---|---|---|---|
| `.field-review/authority.py` (line 41) | `66cc86417ca4d17c6286a8efbca22407754f09e6e8dc5c3678904fb187b10c11` | `3c9ce2a18f3df5f7e3017d2e0dc5b915946d12a66a17d50371ee487c9fcd60f0` | none found |
| `.field-review/master-field-operations.json` (line 58) | `c6ae7e651bae36d1c05a92e9ef7440c46211a4299bfb23f676da29e820663f3b` | `534efc5d370cb69631df02933cfffeccfec42c262b9fb330bba29ce4975643ea` | `panel-r2/CANDIDATE-READBACK-R2.json` (`c6ae7e65…`); `CANDIDATE-READBACK.json` pins an older `b575d845…` that was already stale before this change |
| `.field-review/branch-r3/staged-D-r5-plus-author-drawing.json` (line 696) | `59defb8d5bfb844260f0f5021774c125618ac9dd932fc503aeb7caac7c242426` | `cefc8e1d0192eed7dcf4d4287e67c14737ce781a53e43a6dc2ca6e070b0f4505` | `HANDBACK-R3.md` ("produces the exact JSON in this candidate, SHA-256 59defb8d…") |
| `.field-review/branch-r4/scoped-field-operations-current-R4.json` (line 323) | `b2c9e0d7446b393bb5d8f91d9ab66a2950ef3a777b5d922b87e3fe157c861226` | `fc23f87d10b15841e6f533fca8bc57714aa9ac1509d3b3203cba395ca674bf57` | `branch-r4/CANDIDATE-READBACK-R4.json` artifacts (`b2c9e0d7…`) |
| `.field-review/branch-r4/scoped-field-operations-R4.json` (line 323) | `590855b562397607d1f33b0ad0332919f401f4e7668789f15e1b46dfda40ac9e` | `6f4f2f287db290fa6b4cdda32ee8f365d71c357bc580777fa21ae25869e53b56` | none found |

Pin impacts (not silently broken; readbacks/handbacks themselves were not edited): `panel-r2/CANDIDATE-READBACK-R2.json` → `master-field-operations.json`; `HANDBACK-R3.md` → `staged-D-r5-plus-author-drawing.json`; `branch-r4/CANDIDATE-READBACK-R4.json` → `scoped-field-operations-current-R4.json` and its `master` pin `95952a26…` (the data file itself, now `8e810a01…`). Anyone replaying those receipts must expect the one-key rename.

Left untouched (clearly historical snapshots, still contain `source_receipt`): `.field-review/panel-r2/original-master-ops.json`, `.field-review/branch-r3/scoped-field-operations-R3.json`, `.field-review/branch-r3/whole-unit-electrical-master-data.json.base` (pre-R3 base copy), and the prose mention in `.field-review/HANDBACK-R6.md`.

## 3. Consumers

`grep -rln source_receipt` over the whole worktree (excluding `.git`): outside `.field-review` the only hit was the data JSON itself — no HTML, JS or Python (`index.html`, `plans/`, `tools/`, `documents/`) reads the key. `git status` after the change: only `content/data/whole-unit-electrical-master-data.json` modified; both HTML masters and both PDFs unchanged (not regenerated).

## 4. Airlock

`python3 ~/Agent-Skills/skills/renovation-inventory-and-accounting/scripts/renovation_accounting.py validate-airlock --input content/data/whole-unit-electrical-master-data.json`

    FIREWALL BLOCKED (exit 2): Room plan JSON root contains unapproved/non-whitelisted key(s): ['non_kitchen_attic_spine_field_plan_2026_12_04', 'owner_direction_2026_12_04_outlet_band_and_wall_access']
    exit=2

Before the rename the same command returned `FIREWALL BLOCKED (exit 2): Forbidden financial key pattern 'source_receipt' in public payload`. It now fails only on the expected, known rule (two non-whitelisted root keys: `non_kitchen_attic_spine_field_plan_2026_12_04`, `owner_direction_2026_12_04_outlet_band_and_wall_access`), which is being fixed elsewhere; those keys were not touched. `tools/fast_preflight.py` was not re-run (it wraps the same airlock and would report the same root-key failure).

## Not done

- Not pushed; no installs; no stash; no `/Volumes` writes; no PDF/HTML regeneration.
- The five `.field-review` files are untracked and stay untracked (only the tracked data file is in the commit), as instructed ("commit tracked changes").
- Readback/handback pins listed above were not rewritten.
