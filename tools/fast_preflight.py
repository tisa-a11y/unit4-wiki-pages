#!/usr/bin/env python3
"""Sub-2-second zero-Playwright static preflight for Unit 4 Crew Wiki & Interactive Plans."""
from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys
import time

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

BROKEN_MD_LINK_RE = re.compile(r"\[[^\]]+\]\(https?://[^)\s]*$", re.MULTILINE)
DANGLING_BRIEF_TAIL_RE = re.compile(
    r"^\s*-\s+\*\*[^*]+\*\*\s+.*\s+\b(?:the|a|an|of|to|for|with|and|or|in|on|at|by|from|is|are|that|which)\s*$",
    re.IGNORECASE | re.MULTILINE,
)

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


def check_markdown_brief_links(md_text: str) -> list[str]:
    issues = [m.group(0) for m in BROKEN_MD_LINK_RE.finditer(md_text)]
    issues.extend(m.group(0).strip() for m in DANGLING_BRIEF_TAIL_RE.finditer(md_text))
    return issues


def main() -> int:
    t0 = time.monotonic()
    r = subprocess.run([sys.executable, "tools/build.py", "--check"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(f"[fast-preflight] FAIL build.py --check:\n{r.stdout}{r.stderr}\n")
        return r.returncode

    node_bin = "/opt/homebrew/bin/node" if os.path.exists("/opt/homebrew/bin/node") else "node"
    js_files = sorted(
        p for p in glob.glob(os.path.join(ROOT, "plans", "**", "*.js"), recursive=True)
        if not p.endswith(".min.js")
    )
    for jf in js_files:
        rj = subprocess.run([node_bin, "--check", jf], cwd=ROOT, capture_output=True, text=True)
        if rj.returncode != 0:
            sys.stderr.write(f"[fast-preflight] FAIL JS syntax {jf}:\n{rj.stderr}\n")
            return rj.returncode

    if os.path.isdir(U4_SMB):
        rv = subprocess.run(
            [sys.executable, os.path.join(U4_SMB, "work-control/unit4_pipeline.py"), "validate-seeds"],
            cwd=ROOT, capture_output=True, text=True,
        )
        if rv.returncode != 0:
            sys.stderr.write(f"[fast-preflight] FAIL validate-seeds:\n{rv.stdout}{rv.stderr}\n")
            return rv.returncode

        brief_md = os.path.join(U4_SMB, "work-control", "CURRENT-UNIT4-BRIEF.md")
        if os.path.isfile(brief_md):
            bad_links = check_markdown_brief_links(open(brief_md, encoding="utf-8").read())
            if bad_links:
                sys.stderr.write(f"[fast-preflight] FAIL truncated link(s) in CURRENT-UNIT4-BRIEF.md: {bad_links}\n")
                return 2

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
            rc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            if rc.returncode != 0:
                sys.stderr.write(f"[fast-preflight] FAIL completeness {pdir}:\n{rc.stdout}{rc.stderr}\n")
                return rc.returncode

    plan_or_bom_suffixes = ("-plan-data.json", "cabinet-schedule.json", "electrical-master-data.json", "inventory-ledger.json")
    AIRLOCK_PROJECT_ARGS = airlock_project_args()
    for target in sorted(glob.glob(os.path.join(ROOT, "content", "data", "*.json"))):
        raw_t = open(target, encoding="utf-8").read()
        json.loads(raw_t)
        if target.endswith(plan_or_bom_suffixes) and os.path.isfile(AIRLOCK_SCRIPT):
            ra = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", target, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
            if ra.returncode != 0:
                sys.stderr.write(f"[fast-preflight] FAIL airlock {target}:\n{ra.stdout}{ra.stderr}\n")
                return ra.returncode

    if os.path.isdir(U4_SMB) and os.path.isfile(AIRLOCK_SCRIPT):
        smb_ledger = os.path.join(U4_SMB, "work-control", "UNIT4-PHYSICAL-INVENTORY-LEDGER.json")
        if os.path.isfile(smb_ledger):
            ra = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", smb_ledger, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
            if ra.returncode != 0:
                sys.stderr.write(f"[fast-preflight] FAIL airlock {smb_ledger}:\n{ra.stdout}{ra.stderr}\n")
                return ra.returncode

    dt = time.monotonic() - t0
    print(json.dumps({"ok": True, "js_checked": len(js_files), "elapsed_sec": round(dt, 2)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
