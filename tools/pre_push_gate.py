#!/usr/bin/env python3
"""Hard blocking 9-gate pre-push verifier for Unit 4 Crew Wiki, Interactive Plans & Printable Playbooks."""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import time
from typing import Any, Dict, Optional, Sequence

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SMB_CANDIDATES = [
    "/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4",
    os.path.expanduser("~/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4"),
    os.path.expanduser("~/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4"),
]
_READONLY_MIRROR_CANDIDATES = [
    os.path.expanduser("~/Tisa AI/Agent Shared - Mini Hosted (Drive)/1231 11th Avenue Unit 4"),
    os.path.expanduser(
        "~/Library/CloudStorage/GoogleDrive-tisa.vo@gmail.com/Other computers/My Mac/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4"
    ),
]
U4_SMB = next((p for p in _SMB_CANDIDATES if os.path.isdir(p)), _SMB_CANDIDATES[0])
U4_READ_ROOT = U4_SMB if os.path.isdir(U4_SMB) else next((p for p in _READONLY_MIRROR_CANDIDATES if os.path.isdir(p)), "")
COMPLETENESS_SCRIPT = os.path.join(ROOT, "tools", "check_interactive_plan_completeness.py")
AIRLOCK_SCRIPT = os.path.expanduser(
    "~/Agent-Skills/skills/renovation-inventory-and-accounting/scripts/renovation_accounting.py"
)
DEFAULT_RECEIPT_TTL_SEC = 900
RECEIPT_FILENAME = "unit4-pre-push-pass-receipt.json"


def airlock_project_args(script: str = AIRLOCK_SCRIPT, project_root: str = U4_SMB) -> list[str]:
    """Pass the Unit 4 root to the airlock when the installed script reads project values at run time."""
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

# Valid wiki page keys and interactive plan slugs accepted by `tools/usability_gate.py --only-pages`.
USABILITY_GATE_WIKI_PAGES = frozenset({
    "home",
    "roadmap",
    "decisions",
    "kitchen",
    "bathroom",
    "hvac",
    "attic-access",
    "electrical",
    "laundry",
    "bedroom",
    "living-dining",
    "hallway",
    "paint-floors",
})

USABILITY_GATE_PLAN_SLUGS = frozenset({
    "kitchen-west-ks4",
    "kitchen-floor-plan",
    "kitchen-electrical",
    "dining-subpanel",
    "attic-hatch",
    "hvac-layout",
    "murphy-door",
    "bathroom-wainscot",
    "bathroom-electrical",
    "bathroom-tile",
})

TIER1_PAGE_FILES = frozenset({
    "en.md",
    "es.md",
    "ru.md",
    "checklist.json",
    "key-facts.json",
    "visuals.json",
    "documents.json",
    "page.json",
})

TIER1_EXACT_FILES = frozenset({
    "index.html",
    "CHANGELOG.md",
    "README.md",
    "content/data/unit4-oem-manuals-index.json",
    "wiki-assets/unit4-backend-knowledge.json",
})

TIER3_PREFIXES = (
    "src/",
    "plans/vendor/",
    "tools/",
    ".githooks/",
    "tests/",
)

TIER3_EXACT_FILES = frozenset({
    "content/packets.json",
    "content/data/pdf-files.json",
    "content/data/document-dates.json",
})

DATA_SEED_TO_PAGES: Dict[str, tuple[str, ...]] = {
    "bathroom-plan-data.json": ("bathroom", "bathroom-electrical", "bathroom-tile", "bathroom-wainscot"),
    "kitchen-electrical-plan-data.json": ("kitchen", "electrical", "kitchen-electrical"),
    "kitchen-cabinet-schedule.json": ("kitchen", "kitchen-floor-plan"),
    "kitchen-plan-data.json": ("kitchen", "kitchen-floor-plan"),
    "kitchen-west-ks4-plan-data.json": ("kitchen", "kitchen-west-ks4"),
    "whole-unit-electrical-master-data.json": ("electrical", "dining-subpanel"),
    "attic-hatch-plan-data.json": ("attic-access", "attic-hatch"),
    "hvac-layout-plan-data.json": ("hvac", "hvac-layout"),
    "murphy-door-plan-data.json": ("laundry", "murphy-door"),
    "laundry-plan-data.json": ("laundry", "murphy-door"),
    "bedroom-plan-data.json": ("bedroom",),
    "living-dining-plan-data.json": ("living-dining",),
    "hallway-plan-data.json": ("hallway",),
}


def _normalize_rel_path(path: str) -> str:
    norm = str(path).strip().replace("\\", "/")
    while norm.startswith("./"):
        norm = norm[2:]
    return norm.lstrip("/")


def collect_changed_files_against_base(root: str = ROOT, base_ref: str = "origin/main") -> Optional[list[str]]:
    """Return sorted changed/untracked repo paths vs `base_ref`, or None if git/base_ref cannot be resolved."""
    try:
        ref_check = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", base_ref],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=5,
        )
        if ref_check.returncode != 0:
            return None
        changed: set[str] = set()
        git_cmds = (
            ["git", "diff", "--name-only", "-z", f"{base_ref}...HEAD"],
            ["git", "diff", "--name-only", "-z", "HEAD"],
            ["git", "ls-files", "--others", "--exclude-standard", "-z"],
        )
        for cmd in git_cmds:
            res = subprocess.run(cmd, cwd=root, capture_output=True, text=False, timeout=10)
            if res.returncode != 0:
                return None
            for raw in res.stdout.decode("utf-8", errors="surrogateescape").split("\0"):
                norm = _normalize_rel_path(raw)
                if norm:
                    changed.add(norm)
        return sorted(changed)
    except (OSError, subprocess.SubprocessError):
        return None


def classify_push_impact(changed_files: Optional[Sequence[str]], *, force_full: bool = False) -> Dict[str, Any]:
    """Classify changed repo paths into fail-closed Tier 3 (full), Tier 2 (scoped plan/seed), or Tier 1 (copy/docs)."""
    all_plan_dirs = [p for p, _, _ in EDITABLE_PLAN_PAIRS]

    def _tier3(reason: str) -> Dict[str, Any]:
        return {
            "tier": 3,
            "reason": reason,
            "only_pages": [],
            "plan_dirs": list(all_plan_dirs),
            "run_js_check": True,
            "run_playbooks": True,
        }

    if force_full:
        return _tier3("forced full gates (--full-gates or UNIT4_PRE_PUSH_FULL=1)")
    if changed_files is None:
        return _tier3("cannot resolve base ref or git diff (fail-closed)")

    norm_files = sorted({_normalize_rel_path(p) for p in changed_files if str(p or "").strip()})
    if not norm_files:
        return _tier3("no changed files detected against base ref (fail-closed)")

    seed_basename_to_plan_dirs: Dict[str, list[str]] = {}
    valid_editable_plan_dirs: set[str] = set()
    for pdir, sjson, _ in EDITABLE_PLAN_PAIRS:
        valid_editable_plan_dirs.add(pdir)
        seed_basename_to_plan_dirs.setdefault(os.path.basename(sjson), []).append(pdir)

    tier2_triggered = False
    only_pages: set[str] = set()
    plan_dirs: set[str] = set()
    run_js_check = False

    for path in norm_files:
        if path.startswith(TIER3_PREFIXES) or path in TIER3_EXACT_FILES:
            return _tier3(f"core/shared path changed: {path}")

        if path in TIER1_EXACT_FILES:
            continue
        if path.startswith("docs/") or path.startswith("04 Reviews/"):
            continue
        if path.startswith("documents/manuals/"):
            rel_man = path[len("documents/manuals/"):]
            if "/" not in rel_man and (rel_man.endswith(".md") or rel_man.endswith(".json")):
                continue
            return _tier3(f"unscoped manual asset changed: {path}")

        if path.startswith("content/pages/"):
            parts = path.split("/")
            if len(parts) == 4 and parts[2] in USABILITY_GATE_WIKI_PAGES and parts[3] in TIER1_PAGE_FILES:
                only_pages.add(parts[2])
                continue
            return _tier3(f"unscoped content/pages path changed: {path}")

        if path.startswith("plans/"):
            parts = path.split("/")
            if len(parts) >= 3:
                plan_slug = parts[1]
                if plan_slug != "vendor" and plan_slug in USABILITY_GATE_PLAN_SLUGS:
                    tier2_triggered = True
                    only_pages.add(plan_slug)
                    pdir = f"plans/{plan_slug}"
                    if pdir in valid_editable_plan_dirs:
                        plan_dirs.add(pdir)
                    if path.endswith(".js") and not path.endswith(".min.js"):
                        run_js_check = True
                    continue
            return _tier3(f"plan path outside Tier 2 --only-pages allowlist: {path}")

        if path.startswith("content/data/"):
            parts = path.split("/")
            if len(parts) == 3 and parts[2] in DATA_SEED_TO_PAGES:
                tier2_triggered = True
                for pg in DATA_SEED_TO_PAGES[parts[2]]:
                    only_pages.add(pg)
                for pdir in seed_basename_to_plan_dirs.get(parts[2], ()):
                    plan_dirs.add(pdir)
                continue
            return _tier3(f"unscoped content/data path changed: {path}")

        return _tier3(f"unrecognized/high-impact path changed: {path}")

    if tier2_triggered:
        sorted_pages = sorted(only_pages)
        return {
            "tier": 2,
            "reason": f"scoped plan/seed change ({len(norm_files)} file(s); pages={','.join(sorted_pages)})",
            "only_pages": sorted_pages,
            "plan_dirs": sorted(plan_dirs),
            "run_js_check": run_js_check,
            "run_playbooks": False,
        }

    return {
        "tier": 1,
        "reason": f"copy/docs/metadata-only change ({len(norm_files)} file(s))",
        "only_pages": [],
        "plan_dirs": [],
        "run_js_check": False,
        "run_playbooks": False,
    }


def _resolve_git_dir(root: str = ROOT) -> Optional[str]:
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--git-dir"],
            cwd=root,
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if res.returncode != 0:
        return None
    gdir = res.stdout.strip()
    if not gdir:
        return None
    return gdir if os.path.isabs(gdir) else os.path.abspath(os.path.join(root, gdir))


def _receipt_path(root: str = ROOT) -> Optional[str]:
    gdir = _resolve_git_dir(root)
    if not gdir or not os.path.isdir(gdir):
        return None
    return os.path.join(gdir, RECEIPT_FILENAME)


def compute_exact_tree_digest(root: str = ROOT) -> str:
    """Compute a SHA-256 fingerprint of the exact git index + working tree bytes (1-byte sensitive)."""
    h = hashlib.sha256()
    h.update(b"unit4-exact-tree-v1\0")

    # 1. HEAD tree OID (not commit OID, so committing an already-verified working tree preserves the exact tree digest)
    head_tree = subprocess.run(
        ["git", "rev-parse", "--verify", "HEAD^{tree}"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=5,
    )
    h.update(b"HEAD_TREE:" + (head_tree.stdout.strip().encode("utf-8") if head_tree.returncode == 0 else b"UNBORN") + b"\0")

    # 2. Index state (`git ls-files --stage -z`) so staged index changes are always bound
    ls_stage = subprocess.run(
        ["git", "ls-files", "--stage", "-z"],
        cwd=root,
        capture_output=True,
        text=False,
        timeout=10,
        check=True,
    )
    h.update(b"INDEX_STAGE_LEN:" + str(len(ls_stage.stdout)).encode("ascii") + b"\0")
    h.update(hashlib.sha256(ls_stage.stdout).digest())

    # 3. Every tracked and untracked non-ignored file's actual raw disk bytes (immune to racy-git mtime/size collisions)
    ls_all = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        capture_output=True,
        text=False,
        timeout=10,
        check=True,
    )
    rel_paths = sorted({p for p in ls_all.stdout.decode("utf-8", errors="surrogateescape").split("\0") if p})
    h.update(b"WORKTREE_FILES:" + str(len(rel_paths)).encode("ascii") + b"\0")
    for rel in rel_paths:
        full = os.path.join(root, rel)
        h.update(rel.encode("utf-8", errors="surrogateescape") + b"\0")
        try:
            lst = os.lstat(full)
        except FileNotFoundError:
            h.update(b"MISSING\0")
            continue
        mode_bits = stat.S_IFMT(lst.st_mode) | (lst.st_mode & 0o111)
        h.update(f"M:{mode_bits:o}\0".encode("ascii"))
        if stat.S_ISLNK(lst.st_mode):
            target = os.readlink(full)
            h.update(b"L:" + target.encode("utf-8", errors="surrogateescape") + b"\0")
        elif stat.S_ISREG(lst.st_mode):
            fh_sha = hashlib.sha256()
            with open(full, "rb") as fh:
                while True:
                    chunk = fh.read(131072)
                    if not chunk:
                        break
                    fh_sha.update(chunk)
            h.update(f"S:{lst.st_size}:".encode("ascii") + fh_sha.digest() + b"\0")
        else:
            h.update(b"OTHER\0")
    return h.hexdigest()


def _configured_receipt_ttl() -> int:
    raw = os.environ.get("UNIT4_PRE_PUSH_RECEIPT_TTL_SEC", "").strip()
    if raw:
        try:
            return max(0, int(raw))
        except ValueError:
            return DEFAULT_RECEIPT_TTL_SEC
    return DEFAULT_RECEIPT_TTL_SEC


def write_pass_receipt(
    root: str = ROOT,
    tree_digest: Optional[str] = None,
    *,
    ttl_seconds: Optional[int] = None,
    now_epoch: Optional[float] = None,
    tier: int = 3,
) -> str:
    """Atomically write a short-lived pass receipt inside `.git/` (never dirtying the working tree)."""
    rpath = _receipt_path(root)
    if not rpath:
        raise RuntimeError(f"Cannot locate .git directory for receipt under {root}")
    digest = tree_digest or compute_exact_tree_digest(root)
    now_val = float(time.time() if now_epoch is None else now_epoch)
    ttl_val = DEFAULT_RECEIPT_TTL_SEC if ttl_seconds is None else int(ttl_seconds)
    payload = {
        "schema": "unit4-pre-push-pass-receipt/1",
        "tree_digest": digest,
        "tier": int(tier),
        "created_epoch": round(now_val, 3),
        "ttl_seconds": ttl_val,
        "pid": os.getpid(),
    }
    tmp_path = f"{rpath}.tmp.{os.getpid()}"
    fd = os.open(tmp_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, (json.dumps(payload, indent=2) + "\n").encode("utf-8"))
        os.fsync(fd)
    finally:
        os.close(fd)
    os.replace(tmp_path, rpath)
    return rpath


def load_valid_pass_receipt(
    root: str = ROOT,
    tree_digest: Optional[str] = None,
    *,
    now_epoch: Optional[float] = None,
    min_tier: int = 1,
) -> Optional[Dict[str, Any]]:
    """Return the receipt dict iff it exists, matches `tree_digest` byte-for-byte, meets `min_tier`, and has not expired."""
    rpath = _receipt_path(root)
    if not rpath or not os.path.isfile(rpath) or os.path.islink(rpath):
        return None
    try:
        with open(rpath, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or data.get("schema") != "unit4-pre-push-pass-receipt/1":
        return None
    expected_digest = tree_digest or compute_exact_tree_digest(root)
    if data.get("tree_digest") != expected_digest:
        return None
    try:
        created = float(data["created_epoch"])
        ttl = min(int(data.get("ttl_seconds", DEFAULT_RECEIPT_TTL_SEC)), _configured_receipt_ttl())
        rec_tier = int(data.get("tier", 3))
    except (KeyError, TypeError, ValueError):
        return None
    if rec_tier < int(min_tier):
        return None
    if ttl <= 0:
        return None
    now_val = float(time.time() if now_epoch is None else now_epoch)
    age = now_val - created
    if age < -5.0 or age > ttl:
        return None
    out = dict(data)
    out["tier"] = rec_tier
    out["age_seconds"] = round(max(0.0, age), 2)
    return out


def run_step(label: str, cmd: list[str], env: dict[str, str] | None = None, *, root: str = ROOT) -> None:
    print(f"[pre-push] {label}: {' '.join(cmd)}", flush=True)
    res = subprocess.run(cmd, cwd=root, env=env)
    if res.returncode != 0:
        print(f"[pre-push] FAILED: {label} (exit {res.returncode})", file=sys.stderr)
        sys.exit(res.returncode)


def check_printable_playbooks(root: str = ROOT) -> None:
    print("[pre-push] 6/9 Printable Playbook 1-Wall-Per-Page & Owner-Lock Gate", flush=True)
    errors: list[str] = []
    for lang in ("EN", "ES"):
        kp = os.path.join(root, "documents", "kitchen", f"2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{lang}.html")
        if os.path.exists(kp):
            ktxt = open(kp, "r", encoding="utf-8").read()
            page_cnt = len(re.findall(r'class="[^"]*\b(?:sheet-page|u4-print-page|page-sheet)\b', ktxt))
            if page_cnt < 5:
                errors.append(f"{kp}: has only {page_cnt} sheet pages (<5 required for 1-wall-per-page KE-01..KE-05)")
        bp = os.path.join(root, "documents", "bathroom", f"2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_{lang}.html")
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


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(add_help=True, description=__doc__)
    parser.add_argument("--no-receipt", action="store_true", help="Ignore any cached tree pass receipt")
    parser.add_argument("--full-gates", action="store_true", help="Force Tier 3 full 9-gate + 13-page Playwright run")
    # Git passes `<remote_name> <remote_url>` positional args to `.githooks/pre-push` if forwarded
    parser.add_argument("git_hook_args", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    if not sys.stdin.isatty():
        stdin_payload = sys.stdin.read()
        if is_pure_delete_push(stdin_payload):
            print("[pre-push] Remote ref deletion only (local_sha=0000...); skipping 9-gate content suite.", flush=True)
            return 0

    force_run = args.no_receipt or os.environ.get("UNIT4_PRE_PUSH_FORCE", "").strip().lower() in ("1", "true", "yes")
    force_full = args.full_gates or os.environ.get("UNIT4_PRE_PUSH_FULL", "").strip().lower() in ("1", "true", "yes")
    changed_files = collect_changed_files_against_base(ROOT)
    impact = classify_push_impact(changed_files, force_full=force_full)
    tier = int(impact["tier"])
    print(f"[pre-push] Impact classification: Tier {tier} — {impact['reason']}", flush=True)

    tree_digest: Optional[str] = None
    try:
        tree_digest = compute_exact_tree_digest(ROOT)
    except Exception:
        tree_digest = None

    if not force_run and tree_digest:
        receipt = load_valid_pass_receipt(ROOT, tree_digest, min_tier=tier)
        if receipt is not None:
            print(
                f"[pre-push] Valid Tier {receipt['tier']} pass receipt for exact tree {tree_digest[:12]} "
                f"({receipt['age_seconds']}s old, ttl={receipt['ttl_seconds']}s); skipping duplicate run.",
                flush=True,
            )
            return 0

    if tier in (1, 2):
        run_step("0/9 Fast static & changed-page editorial preflight", [sys.executable, "tools/fast_preflight.py"])
    else:
        run_step("0/9 Fast static & changed-page editorial preflight", [sys.executable, "tools/fast_preflight.py", "--editorial-only"])

    run_step("1/9 Deterministic index.html build parity", [sys.executable, "tools/build.py", "--check"])

    if impact["run_js_check"]:
        node_bin = "/opt/homebrew/bin/node" if os.path.exists("/opt/homebrew/bin/node") else "node"
        js_files = sorted(
            p for p in glob.glob(os.path.join(ROOT, "plans", "**", "*.js"), recursive=True)
            if not p.endswith(".min.js")
        )
        print(f"[pre-push] 2/9 JavaScript syntax check ({len(js_files)} files)", flush=True)
        for jf in js_files:
            r = subprocess.run([node_bin, "--check", jf], cwd=ROOT)
            if r.returncode != 0:
                print(f"[pre-push] JS syntax error in {jf}", file=sys.stderr)
                return r.returncode
    else:
        print(f"[pre-push] 2/9 Tier {tier}: no plan JS files changed; skipping JS syntax check.", flush=True)

    smb_online = os.path.isdir(U4_SMB)
    if not os.path.isfile(COMPLETENESS_SCRIPT):
        print(f"[pre-push] FAILED: Completeness checker script missing: {COMPLETENESS_SCRIPT}", file=sys.stderr)
        return 2
    if not os.path.isfile(AIRLOCK_SCRIPT):
        print(f"[pre-push] FAILED: Airlock checker script missing: {AIRLOCK_SCRIPT}", file=sys.stderr)
        return 2

    if smb_online:
        run_step("3/9 Canonical Room Seed Validation", [
            sys.executable, os.path.join(U4_SMB, "work-control/unit4_pipeline.py"), "validate-seeds"
        ])
    else:
        print("[pre-push] 3/9 Canonical Room Seed Validation (SMB unmounted on MacBook Pro; validating repo content/data/*.json mirrors)", flush=True)
        repo_seeds = sorted(
            p for p in glob.glob(os.path.join(ROOT, "content", "data", "*.json"))
            if p.endswith(("-plan-data.json", "cabinet-schedule.json", "electrical-master-data.json"))
        )
        if not repo_seeds:
            print("[pre-push] FAILED: No repo room seed JSON mirrors found under content/data/", file=sys.stderr)
            return 2
        for rs in repo_seeds:
            parsed = json.loads(open(rs, "r", encoding="utf-8").read())
            if not isinstance(parsed, dict) or not parsed:
                print(f"[pre-push] FAILED: Empty or non-object seed JSON: {rs}", file=sys.stderr)
                return 2

    if tier == 1:
        print("[pre-push] 4/9 Tier 1 copy/docs-only change: skipping interactive plan completeness loop.", flush=True)
    else:
        target_plan_dirs = set(impact["plan_dirs"])
        pairs_to_check = (
            list(EDITABLE_PLAN_PAIRS)
            if tier == 3
            else [pair for pair in EDITABLE_PLAN_PAIRS if pair[0] in target_plan_dirs]
        )
        if pairs_to_check:
            print(f"[pre-push] 4/9 Interactive Plan Completeness Gate ({len(pairs_to_check)} plans)", flush=True)
            for pdir, sjson, is_elec in pairs_to_check:
                if smb_online:
                    seed_path = os.path.join(U4_SMB, sjson)
                else:
                    repo_mirror = os.path.join(ROOT, "content", "data", os.path.basename(sjson))
                    seed_path = repo_mirror if os.path.isfile(repo_mirror) else (os.path.join(U4_READ_ROOT, sjson) if U4_READ_ROOT else repo_mirror)
                if not os.path.isfile(seed_path):
                    print(f"[pre-push] FAILED: Seed JSON missing for {pdir}: {seed_path}", file=sys.stderr)
                    return 2
                cmd = [
                    sys.executable, COMPLETENESS_SCRIPT,
                    "--plan-dir", os.path.join(ROOT, pdir),
                    "--seed-json", seed_path,
                    "--require-5slot", "--require-status-sync", "--require-live-refresh",
                    "--forbid-crew-and-dates", "--forbid-bulk-master-plans",
                ]
                if is_elec:
                    cmd.append("--require-inline-wire-specs")
                r = subprocess.run(cmd, cwd=ROOT)
                if r.returncode != 0:
                    print(f"[pre-push] FAILED completeness on {pdir}", file=sys.stderr)
                    return r.returncode
        else:
            print(f"[pre-push] 4/9 Tier {tier}: no editable interactive plan pairs affected; skipping completeness loop.", flush=True)

    print("[pre-push] 5/9 Zero-Price Public Airlock Gate", flush=True)
    plan_or_bom_suffixes = ("-plan-data.json", "cabinet-schedule.json", "electrical-master-data.json", "inventory-ledger.json")
    AIRLOCK_PROJECT_ARGS = airlock_project_args(project_root=U4_SMB if smb_online else U4_READ_ROOT)
    for target in sorted(glob.glob(os.path.join(ROOT, "content", "data", "*.json"))):
        raw_t = open(target, "r", encoding="utf-8").read()
        json.loads(raw_t)
        if re.search(r"\$\s*\d", raw_t) or re.search(r"\bD04\b", raw_t) or "1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC" in raw_t:
            print(f"[pre-push] Public leak ($ / D04 / Private ID) in {target}", file=sys.stderr)
            return 2
        if target.endswith(plan_or_bom_suffixes):
            r = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", target, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
            if r.returncode != 0:
                print(f"[pre-push] Airlock violation in {target}: {r.stdout} {r.stderr}", file=sys.stderr)
                return r.returncode
    ledger_root = U4_SMB if smb_online else U4_READ_ROOT
    if ledger_root:
        smb_ledger = os.path.join(ledger_root, "work-control", "UNIT4-PHYSICAL-INVENTORY-LEDGER.json")
        if not os.path.isfile(smb_ledger):
            print(f"[pre-push] FAILED: Physical inventory ledger missing: {smb_ledger}", file=sys.stderr)
            return 2
        r = subprocess.run([sys.executable, AIRLOCK_SCRIPT, "validate-airlock", "--input", smb_ledger, *AIRLOCK_PROJECT_ARGS], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"[pre-push] Airlock violation in {smb_ledger}: {r.stdout} {r.stderr}", file=sys.stderr)
            return r.returncode

    if impact["run_playbooks"]:
        check_printable_playbooks()
    else:
        print(f"[pre-push] 6/9 Tier {tier}: no printable playbooks changed; skipping playbook gate.", flush=True)

    env_smb = dict(os.environ, UNIT4_SMB_CHECK="1", UNIT4_SMB_ROOT=U4_SMB, PYTHONDONTWRITEBYTECODE="1") if os.path.isdir(U4_SMB) else None
    run_step("7/9 Offline + SMB Feature Health & Zero-Leak Contracts", [
        sys.executable, "-m", "unittest", "tests/test_unit4_feature_health.py", "tests/test_fast_preflight.py"
    ], env=env_smb)

    if tier == 1:
        run_step("8/9 Fast Editorial Heuristics & DOM Contract Suite", [
            sys.executable, "-m", "unittest",
            "tests/test_usability_editorial.py",
            "tests/test_editorial_dom.py",
        ])
        files_preview = ", ".join((changed_files or [])[:6])
        if changed_files and len(changed_files) > 6:
            files_preview += f", +{len(changed_files) - 6} more"
        print(
            f"[pre-push] 9/9 Tier 1 copy/docs-only change ({files_preview}): "
            "skipping 13-page Playwright suite (fast_preflight + DOM/airlock checks passed).",
            flush=True,
        )
    else:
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
        if tier == 2:
            scoped_arg = ",".join(impact["only_pages"])
            run_step(f"9/9 Tier 2 Scoped Browser Usability Suite (--only-pages {scoped_arg})", [
                gate_py, "tools/usability_gate.py", "--only-pages", scoped_arg,
            ])
        else:
            run_step("9/9 Full 13-Gate Browser Usability, Dark Contrast, SVG Collision & Parity Suite", [
                gate_py, "tools/usability_gate.py",
            ])

    try:
        post_digest = compute_exact_tree_digest(ROOT)
        write_pass_receipt(ROOT, post_digest, tier=tier)
        if tier == 3:
            print(f"[pre-push] ALL 9 GATES PASSED (recorded Tier 3 pass receipt for tree {post_digest[:12]}).", flush=True)
        else:
            print(f"[pre-push] TIER {tier} PRE-PUSH GATES PASSED (recorded Tier {tier} pass receipt for tree {post_digest[:12]}).", flush=True)
    except Exception:
        if tier == 3:
            print("[pre-push] ALL 9 GATES PASSED.", flush=True)
        else:
            print(f"[pre-push] TIER {tier} PRE-PUSH GATES PASSED.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
