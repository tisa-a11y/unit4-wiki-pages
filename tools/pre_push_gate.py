#!/usr/bin/env python3
"""Hard blocking 8-gate pre-push verifier for Unit 4 Crew Wiki, Interactive Plans & Printable Playbooks."""
from __future__ import annotations

import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SMB_CANDIDATES = [
    "/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4",
    os.path.expanduser("~/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4"),
    os.path.expanduser("~/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4"),
]
U4_SMB = next((p for p in _SMB_CANDIDATES if os.path.isdir(p)), _SMB_CANDIDATES[0])
COMPLETENESS_SCRIPT = os.path.join(ROOT, "tools", "check_interactive_plan_completeness.py")
AIRLOCK_SCRIPT = os.path.expanduser(
    "~/Agent-Skills/skills/renovation-inventory-and-accounting/scripts/renovation_accounting.py"
)

def airlock_project_args(script: str = AIRLOCK_SCRIPT, project_root: str = U4_SMB) -> list[str]:
    """Pass the Unit 4 root to the airlock when the installed script reads project values at run time.

    Since skill renovation-inventory-and-accounting 2026-12-09-r7 the Drive-ID, retired-code and timesheet
    checks come from the project's overlay, so the gate passes --project-root and fails closed when the
    values are missing. An older installed script has no such flag; then nothing is added.
    """
    if not (project_root and os.path.isdir(project_root) and os.path.isfile(script)):
        return []
    try:
        res = subprocess.run([sys.executable, script, "validate-airlock", "--help"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return []
    if "--project-root" not in res.stdout:
        return []
    return ["--project-root", project_root, "--require-project-values"]


EDITABLE_PLAN_PAIRS = [
    ("plans/bathroom-electrical", "bathroom/bathroom-plan-data.json", True),
    ("plans/bathroom-tile", "bathroom/bathroom-plan-data.json", False),
    ("plans/bathroom-wainscot", "bathroom/bathroom-plan-data.json", False),
    ("plans/kitchen-electrical", "kitchen/kitchen-electrical-plan-data.json", True),
    ("plans/kitchen-floor-plan", "kitchen/kitchen-cabinet-schedule.json", False),
    ("plans/kitchen-west-ks4", "kitchen/kitchen-west-ks4-plan-data.json", True),
    ("plans/kitchen-hood-exhaust", "kitchen/kitchen-hood-exhaust-plan-data.json", False),
    ("plans/dining-subpanel", "electrical/whole-unit-electrical-master-data.json", True),
    ("plans/whole-unit-electrical", "electrical/whole-unit-electrical-master-data.json", True),
    ("plans/attic-hatch", "attic/attic-hatch-plan-data.json", False),
    ("plans/hvac-layout", "hvac/hvac-layout-plan-data.json", False),
    ("plans/murphy-door", "laundry/murphy-door-plan-data.json", False),
]


def run_step(label: str, cmd: list[str], env: dict[str, str] | None = None) -> None:
    print(f"[pre-push] {label}: {' '.join(cmd)}", flush=True)
    res = subprocess.run(cmd, cwd=ROOT, env=env)
    if res.returncode != 0:
        print(f"[pre-push] FAILED: {label} (exit {res.returncode})", file=sys.stderr)
        sys.exit(res.returncode)


def check_printable_playbooks() -> None:
    print("[pre-push] 6/8 Printable Playbook 1-Wall-Per-Page & Owner-Lock Gate", flush=True)
    errors: list[str] = []
    # Kitchen Walk-In Electrical Playbook must have >=5 dedicated 1-wall/section pages (KE-01..KE-05), never crammed 2-page dump
    for lang in ("EN", "ES"):
        kp = os.path.join(ROOT, "documents", "kitchen", f"2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{lang}.html")
        if os.path.exists(kp):
            ktxt = open(kp, "r", encoding="utf-8").read()
            page_cnt = len(re.findall(r'class="[^"]*\b(?:sheet-page|u4-print-page|page-sheet)\b', ktxt))
            if page_cnt < 5:
                errors.append(f"{kp}: has only {page_cnt} sheet pages (<5 required for 1-wall-per-page KE-01..KE-05)")
        bp = os.path.join(ROOT, "documents", "bathroom", f"2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{lang}.html")
        if os.path.exists(bp):
            btxt = open(bp, "r", encoding="utf-8").read()
            if re.search(r"\b(dimmer|dimmers|atenuador|atenuadores)\b", btxt, re.I):
                errors.append(f"{bp}: contains banned Bathroom dimmer term (Tisa locked zero dimmers in Bathroom)")
    if errors:
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)


_HEX_OID_RE = re.compile(r"^[0-9a-f]+$")


def _is_valid_remote_ref(ref: str) -> bool:
    if not ref.startswith("refs/"):
        return False
    if ".." in ref or "@{" in ref or ref.endswith("."):
        return False
    for ch in ref:
        if ord(ch) <= 32 or ord(ch) == 127 or ch in "~^:?*[\\":
            return False
    parts = ref.split("/")
    if len(parts) < 2 or parts[0] != "refs":
        return False
    for comp in parts:
        if not comp or comp.startswith(".") or comp.endswith(".lock"):
            return False
    return True


def is_pure_delete_push(stdin_text: str) -> bool:
    """Return True ONLY when git pre-push stdin has >=1 valid deletion line (`(delete) <0*40|64> refs/... <hex_oid>`) and nothing else."""
    raw_lines = [ln.rstrip("\r") for ln in (stdin_text or "").splitlines() if ln.strip()]
    if not raw_lines:
        return False
    for ln in raw_lines:
        parts = ln.split(" ")
        if len(parts) != 4:
            return False
        local_ref, local_oid, remote_ref, remote_oid = parts
        if local_ref != "(delete)":
            return False
        if local_oid not in ("0" * 40, "0" * 64):
            return False
        if not _is_valid_remote_ref(remote_ref):
            return False
        if len(remote_oid) != len(local_oid) or remote_oid == local_oid or not _HEX_OID_RE.fullmatch(remote_oid):
            return False
    return True


def main() -> int:
    if not sys.stdin.isatty():
        stdin_payload = sys.stdin.read()
        if is_pure_delete_push(stdin_payload):
            print("[pre-push] Remote ref deletion only (local_sha=0000...); skipping 9-gate content suite.", flush=True)
            return 0

    run_step("1/8 Deterministic index.html build parity", [sys.executable, "tools/build.py", "--check"])

    node_bin = "/opt/homebrew/bin/node" if os.path.exists("/opt/homebrew/bin/node") else "node"
    js_files = sorted(
        p for p in glob.glob(os.path.join(ROOT, "plans", "**", "*.js"), recursive=True)
        if not p.endswith(".min.js")
    )
    print(f"[pre-push] 2/8 JavaScript syntax check ({len(js_files)} files)", flush=True)
    for jf in js_files:
        r = subprocess.run([node_bin, "--check", jf], cwd=ROOT)
        if r.returncode != 0:
            print(f"[pre-push] JS syntax error in {jf}", file=sys.stderr)
            return r.returncode

    if not os.path.isdir(U4_SMB):
        print(f"[pre-push] FAILED: Canonical SMB mount missing or unreachable: {U4_SMB}", file=sys.stderr)
        return 2
    if not os.path.isfile(COMPLETENESS_SCRIPT):
        print(f"[pre-push] FAILED: Completeness checker script missing: {COMPLETENESS_SCRIPT}", file=sys.stderr)
        return 2
    if not os.path.isfile(AIRLOCK_SCRIPT):
        print(f"[pre-push] FAILED: Airlock checker script missing: {AIRLOCK_SCRIPT}", file=sys.stderr)
        return 2

    run_step("3/8 Canonical Room Seed Validation", [
        sys.executable, os.path.join(U4_SMB, "work-control/unit4_pipeline.py"), "validate-seeds"
    ])

    print(f"[pre-push] 4/8 Interactive Plan Completeness Gate ({len(EDITABLE_PLAN_PAIRS)} plans)", flush=True)
    for pdir, sjson, is_elec in EDITABLE_PLAN_PAIRS:
        cmd = [
            sys.executable, COMPLETENESS_SCRIPT,
            "--plan-dir", os.path.join(ROOT, pdir),
            "--seed-json", os.path.join(U4_SMB, sjson),
            "--require-5slot", "--require-status-sync", "--require-live-refresh",
            "--forbid-crew-and-dates", "--forbid-bulk-master-plans",
        ]
        if is_elec:
            cmd.append("--require-inline-wire-specs")
        r = subprocess.run(cmd, cwd=ROOT)
        if r.returncode != 0:
            print(f"[pre-push] FAILED completeness on {pdir}", file=sys.stderr)
            return r.returncode

    print("[pre-push] 5/8 Zero-Price Public Airlock Gate", flush=True)
    import json as _json
    plan_or_bom_suffixes = ("-plan-data.json", "cabinet-schedule.json", "electrical-master-data.json", "inventory-ledger.json")
    AIRLOCK_PROJECT_ARGS = airlock_project_args()
    for target in sorted(glob.glob(os.path.join(ROOT, "content", "data", "*.json"))):
        raw_t = open(target, "r", encoding="utf-8").read()
        _json.loads(raw_t)
        if re.search(r"\$\s*\d", raw_t) or re.search(r"\bD04\b", raw_t) or "1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC" in raw_t:
            print(f"[pre-push] Public leak ($ / D04 / Private ID) in {target}", file=sys.stderr)
            return 2
        if target.endswith(plan_or_bom_suffixes):
            r = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", target, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
            if r.returncode != 0:
                print(f"[pre-push] Airlock violation in {target}: {r.stdout} {r.stderr}", file=sys.stderr)
                return r.returncode
    smb_ledger = os.path.join(U4_SMB, "work-control", "UNIT4-PHYSICAL-INVENTORY-LEDGER.json")
    if not os.path.isfile(smb_ledger):
        print(f"[pre-push] FAILED: Physical inventory ledger missing: {smb_ledger}", file=sys.stderr)
        return 2
    r = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", smb_ledger, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"[pre-push] Airlock violation in {smb_ledger}: {r.stdout} {r.stderr}", file=sys.stderr)
        return r.returncode

    check_printable_playbooks()

    env_smb = dict(os.environ, UNIT4_SMB_CHECK="1", UNIT4_SMB_ROOT=U4_SMB, PYTHONDONTWRITEBYTECODE="1") if os.path.isdir(U4_SMB) else None
    run_step("7/8 Offline + SMB Feature Health & Zero-Leak Contracts", [
        sys.executable, "-m", "unittest", "tests/test_unit4_feature_health.py", "tests/test_fast_preflight.py"
    ], env=env_smb)
    _py_candidates = [
        os.path.join(ROOT, ".venv", "bin", "python3"),
        os.path.expanduser("~/Code/unit4-wiki-pages/.venv/bin/python3"),
        "/opt/homebrew/bin/python3",
        sys.executable,
    ]
    gate_py = sys.executable
    for _cand in _py_candidates:
        if os.path.isfile(_cand):
            _probe = subprocess.run([_cand, "-c", "import playwright"], capture_output=True)
            if _probe.returncode == 0:
                gate_py = _cand
                break
    run_step("8/9 Editorial Heuristics, Repair DOM & Interactive Plan Readability Suite", [
        gate_py, "-m", "unittest",
        "tests/test_usability_editorial.py",
        "tests/test_editorial_dom.py",
        "tests/test_interactive_plan_readability.py",
        "tests/test_wiki_repair_dom.py",
    ])
    run_step("9/9 Full 13-Gate Browser Usability, Dark Contrast, SVG Collision & Parity Suite", [
        gate_py, "tools/usability_gate.py",
    ])
    print("[pre-push] ALL 9 GATES PASSED.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
