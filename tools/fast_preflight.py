#!/usr/bin/env python3
"""Fast zero-Playwright static preflight for Unit 4 Crew Wiki & Interactive Plans."""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time
from typing import Iterable, Optional, Sequence

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS_DIR)
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from usability_editorial import BACKEND_CLUTTER_RE, CONTEXT_RE, VERB_RE  # noqa: E402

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

BROKEN_MD_LINK_RE = re.compile(r"\[[^\]]+\]\(https?://[^)\s]*$", re.MULTILINE)
DANGLING_BRIEF_TAIL_RE = re.compile(
    r"^\s*-\s+\*\*[^*]+\*\*\s+.*\s+\b(?:the|a|an|of|to|for|with|and|or|in|on|at|by|from|is|are|that|which)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
CYRILLIC_RE = re.compile(r"[А-Яа-яЁё]")
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
SECTION_H2_RE = re.compile(r"(?:^##\s+|\<h2\b)", re.IGNORECASE | re.MULTILINE)
AGENT_BRIEF_RE = re.compile(r'<section\s+id=["\']agent-brief["\'][^>]*>.*?</section>', re.DOTALL | re.IGNORECASE)
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
HTML_LANG_SUFFIX_RE = re.compile(r"^(.+)\.(en|es|ru)\.html$", re.IGNORECASE)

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


def check_markdown_brief_links(md_text: str) -> list[str]:
    issues = [m.group(0) for m in BROKEN_MD_LINK_RE.finditer(md_text)]
    issues.extend(m.group(0).strip() for m in DANGLING_BRIEF_TAIL_RE.finditer(md_text))
    return issues


def _strip_editorial_exclusions(text: str) -> str:
    cleaned = AGENT_BRIEF_RE.sub("", text)
    cleaned = HTML_COMMENT_RE.sub("", cleaned)
    return cleaned


def _read_utf8(path: str, *, errors: str = "strict") -> str:
    with open(path, "r", encoding="utf-8", errors=errors) as fh:
        return fh.read()


def _count_h2_headings(md_text: str) -> int:
    no_code = FENCED_CODE_RE.sub("", md_text)
    no_comments = _strip_editorial_exclusions(no_code)
    return len(SECTION_H2_RE.findall(no_comments))


def detect_changed_pages_and_plans(root: str = ROOT) -> tuple[list[str], list[str]]:
    """Return `(changed_page_slugs, changed_plan_slugs)` from git working tree, index, and branch commits."""
    pages: set[str] = set()
    plans: set[str] = set()
    git_dir = os.path.join(root, ".git")
    if not os.path.exists(git_dir):
        return [], []

    rel_paths: list[str] = []
    try:
        st = subprocess.run(
            ["git", "status", "--porcelain", "-z", "--untracked-files=all"],
            cwd=root,
            capture_output=True,
            text=False,
            timeout=5,
        )
        if st.returncode == 0 and st.stdout:
            entries = st.stdout.decode("utf-8", errors="replace").split("\0")
            idx = 0
            while idx < len(entries):
                entry = entries[idx]
                if len(entry) >= 4:
                    xy = entry[:2]
                    rel_paths.append(entry[3:])
                    if "R" in xy or "C" in xy:
                        idx += 1
                        if idx < len(entries) and entries[idx]:
                            rel_paths.append(entries[idx])
                idx += 1
    except (OSError, subprocess.SubprocessError):
        pass

    for ref_expr in ("HEAD", "origin/main...HEAD"):
        try:
            df = subprocess.run(
                ["git", "diff", "--name-only", "-z", ref_expr],
                cwd=root,
                capture_output=True,
                text=False,
                timeout=5,
            )
            if df.returncode == 0 and df.stdout:
                rel_paths.extend(p for p in df.stdout.decode("utf-8", errors="replace").split("\0") if p)
        except (OSError, subprocess.SubprocessError):
            pass

    for rel in rel_paths:
        parts = rel.replace("\\", "/").strip("/").split("/")
        if len(parts) >= 3 and parts[0] == "content" and parts[1] == "pages":
            pages.add(parts[2])
        elif len(parts) >= 2 and parts[0] == "plans" and os.path.isdir(os.path.join(root, "plans", parts[1])):
            plans.add(parts[1])
    return sorted(pages), sorted(plans)


def _parse_slug_args(raw_slugs: Optional[Sequence[str]]) -> list[str]:
    if not raw_slugs:
        return []
    out: list[str] = []
    for token in raw_slugs:
        for part in re.split(r"[,\s]+", str(token or "").strip()):
            cleaned = part.strip().lstrip("#")
            if cleaned.startswith("content/pages/"):
                cleaned = cleaned[len("content/pages/"):].split("/", 1)[0]
            elif cleaned.startswith("plans/"):
                cleaned = cleaned[len("plans/"):].split("/", 1)[0]
            if cleaned and cleaned not in out:
                out.append(cleaned)
    return out


def _check_single_page_editorial(page_dir: str, slug: str) -> list[str]:
    issues: list[str] = []
    if not os.path.isdir(page_dir):
        return [f"content/pages/{slug}: directory does not exist"]

    # 1. page.json EN/ES/RU label parity
    pj_path = os.path.join(page_dir, "page.json")
    if os.path.isfile(pj_path):
        try:
            pj = json.loads(_read_utf8(pj_path))
        except ValueError as exc:
            issues.append(f"content/pages/{slug}/page.json: invalid JSON ({exc})")
            pj = {}
        if isinstance(pj, dict):
            labels = {k: str(pj.get(k) or "").strip() for k in ("labelEn", "labelEs", "labelRu")}
            if any(labels.values()) and not all(labels.values()):
                missing = [k for k, v in labels.items() if not v]
                issues.append(f"content/pages/{slug}/page.json: EN/ES/RU parity missing {missing}")
            elif labels.get("labelRu") and not CYRILLIC_RE.search(labels["labelRu"]):
                issues.append(f"content/pages/{slug}/page.json: labelRu lacks Cyrillic text ({labels['labelRu']!r})")

    # 2. checklist.json verbs, context, and EN/ES/RU parity
    ck_path = os.path.join(page_dir, "checklist.json")
    if os.path.isfile(ck_path):
        try:
            ck_raw = json.loads(_read_utf8(ck_path))
        except ValueError as exc:
            issues.append(f"content/pages/{slug}/checklist.json: invalid JSON ({exc})")
            ck_raw = {}
        steps = ck_raw.get("steps", []) if isinstance(ck_raw, dict) else (ck_raw if isinstance(ck_raw, list) else [])
        for idx, step in enumerate(steps):
            if not isinstance(step, dict):
                issues.append(f"content/pages/{slug}/checklist.json[{idx}]: item must be an object")
                continue
            for lang_key in ("en", "es", "ru"):
                txt = str(step.get(lang_key) or "").strip()
                if not txt:
                    issues.append(f"content/pages/{slug}/checklist.json[{idx}]: missing {lang_key!r} text (EN/ES/RU parity)")
                    continue
                if lang_key == "ru":
                    if not CYRILLIC_RE.search(txt):
                        issues.append(
                            f"content/pages/{slug}/checklist.json[{idx}].ru: lacks Cyrillic translation ({txt[:60]!r})"
                        )
                else:
                    unparen = re.sub(r"\([^)]*\)", "", txt)
                    if not VERB_RE.search(unparen) or not CONTEXT_RE.search(txt):
                        issues.append(
                            f"content/pages/{slug}/checklist.json[{idx}].{lang_key}: checklist item needs a concrete verb "
                            f"plus a fixture/location or measurable check/hold ({txt[:80]!r})"
                        )
            st_vals = {k: str(step.get(k) or "").strip() for k in ("statusEn", "statusEs", "statusRu")}
            if any(st_vals.values()) and not all(st_vals.values()):
                missing_st = [k for k, v in st_vals.items() if not v]
                issues.append(
                    f"content/pages/{slug}/checklist.json[{idx}]: status EN/ES/RU parity missing {missing_st}"
                )

    # 3. key-facts.json EN/ES/RU parity
    kf_path = os.path.join(page_dir, "key-facts.json")
    if os.path.isfile(kf_path):
        try:
            kf_rows = json.loads(_read_utf8(kf_path))
        except ValueError as exc:
            issues.append(f"content/pages/{slug}/key-facts.json: invalid JSON ({exc})")
            kf_rows = []
        if isinstance(kf_rows, list):
            for idx, row in enumerate(kf_rows):
                if not isinstance(row, dict):
                    continue
                for req_k in ("kEn", "kEs", "kRu", "vEn", "vEs", "vRu"):
                    val = str(row.get(req_k) or "").strip()
                    if not val:
                        issues.append(
                            f"content/pages/{slug}/key-facts.json[{idx}]: missing {req_k} (EN/ES/RU parity)"
                        )
                ru_joined = f"{row.get('kRu', '')} {row.get('vRu', '')}".strip()
                if ru_joined and not CYRILLIC_RE.search(ru_joined):
                    issues.append(
                        f"content/pages/{slug}/key-facts.json[{idx}]: Russian key-fact lacks Cyrillic ({ru_joined[:60]!r})"
                    )

    # 4. documents.json EN/ES/RU parity on active entries
    doc_path = os.path.join(page_dir, "documents.json")
    if os.path.isfile(doc_path):
        try:
            docs = json.loads(_read_utf8(doc_path))
        except ValueError as exc:
            issues.append(f"content/pages/{slug}/documents.json: invalid JSON ({exc})")
            docs = []
        if isinstance(docs, list):
            for idx, doc in enumerate(docs):
                if not isinstance(doc, dict) or doc.get("history"):
                    continue
                t_vals = {k: str(doc.get(k) or "").strip() for k in ("titleEn", "titleEs", "titleRu")}
                if any(t_vals.values()) and not all(t_vals.values()):
                    missing_t = [k for k, v in t_vals.items() if not v]
                    issues.append(
                        f"content/pages/{slug}/documents.json[{idx}] ({doc.get('id', '?')}): missing {missing_t}"
                    )
                g_vals = {k: str(doc.get(k) or "").strip() for k in ("groupEn", "groupEs", "groupRu")}
                if any(g_vals.values()) and not all(g_vals.values()):
                    missing_g = [k for k, v in g_vals.items() if not v]
                    issues.append(
                        f"content/pages/{slug}/documents.json[{idx}] ({doc.get('id', '?')}): missing {missing_g}"
                    )

    # 5. Markdown en.md / es.md / ru.md parity & section heading parity
    md_paths = {lang: os.path.join(page_dir, f"{lang}.md") for lang in ("en", "es", "ru")}
    if any(os.path.isfile(p) for p in md_paths.values()):
        missing_mds = [f"{lang}.md" for lang, p in md_paths.items() if not os.path.isfile(p)]
        if missing_mds:
            issues.append(f"content/pages/{slug}: missing Markdown translation file(s) {missing_mds}")
        else:
            md_texts = {lang: _read_utf8(p) for lang, p in md_paths.items()}
            non_empty = {lang: bool(txt.strip()) for lang, txt in md_texts.items()}
            if len(set(non_empty.values())) != 1:
                issues.append(f"content/pages/{slug}: Markdown emptiness mismatch across EN/ES/RU ({non_empty})")
            elif non_empty["en"]:
                if not CYRILLIC_RE.search(md_texts["ru"]):
                    issues.append(f"content/pages/{slug}/ru.md: lacks Cyrillic text")
                h_en = _count_h2_headings(md_texts["en"])
                h_es = _count_h2_headings(md_texts["es"])
                h_ru = _count_h2_headings(md_texts["ru"])
                if h_en != h_es:
                    issues.append(
                        f"content/pages/{slug}: section heading count mismatch between en.md ({h_en}) and es.md ({h_es})"
                    )
                if h_en > 0 and h_ru == 0:
                    issues.append(
                        f"content/pages/{slug}/ru.md: has 0 section headings while en.md has {h_en}"
                    )

    # 6. HTML block *.{en,es,ru}.html sibling parity
    html_stems: set[str] = set()
    for fname in sorted(os.listdir(page_dir)):
        m_html = HTML_LANG_SUFFIX_RE.match(fname)
        if m_html:
            html_stems.add(m_html.group(1))
    for stem in sorted(html_stems):
        h_paths = {lang: os.path.join(page_dir, f"{stem}.{lang}.html") for lang in ("en", "es", "ru")}
        missing_h = [f"{stem}.{lang}.html" for lang, p in h_paths.items() if not os.path.isfile(p)]
        if missing_h:
            issues.append(f"content/pages/{slug}: missing HTML sibling(s) {missing_h}")
            continue
        h_texts = {lang: _read_utf8(p) for lang, p in h_paths.items()}
        h_non_empty = {lang: bool(txt.strip()) for lang, txt in h_texts.items()}
        if len(set(h_non_empty.values())) != 1:
            issues.append(f"content/pages/{slug}/{stem}.*.html: emptiness mismatch across EN/ES/RU ({h_non_empty})")
        elif h_non_empty["ru"] and not CYRILLIC_RE.search(h_texts["ru"]):
            issues.append(f"content/pages/{slug}/{stem}.ru.html: lacks Cyrillic text")

    # 7. Backend clutter airlock (all pages except decisions)
    if slug != "decisions":
        for fname in sorted(os.listdir(page_dir)):
            fpath = os.path.join(page_dir, fname)
            if not os.path.isfile(fpath) or not fname.endswith((".md", ".html", ".json")):
                continue
            cleaned = _strip_editorial_exclusions(_read_utf8(fpath, errors="replace"))
            m_clutter = BACKEND_CLUTTER_RE.search(cleaned)
            if m_clutter:
                issues.append(
                    f"content/pages/{slug}/{fname}: backend PM/purchasing/assignment clutter matched {m_clutter.group(0)!r}"
                )

    return issues


def _check_single_plan_clutter(plan_dir: str, plan_slug: str) -> list[str]:
    issues: list[str] = []
    if not os.path.isdir(plan_dir):
        return issues
    for dirpath, dirnames, filenames in os.walk(plan_dir):
        dirnames[:] = [d for d in dirnames if d not in ("vendor", "__pycache__", "node_modules")]
        for fname in sorted(filenames):
            if fname.endswith(".min.js") or not fname.endswith((".html", ".js", ".json")):
                continue
            fpath = os.path.join(dirpath, fname)
            rel = os.path.relpath(fpath, os.path.dirname(os.path.dirname(plan_dir)))
            cleaned = _strip_editorial_exclusions(_read_utf8(fpath, errors="replace"))
            m_clutter = BACKEND_CLUTTER_RE.search(cleaned)
            if m_clutter:
                issues.append(f"{rel}: backend PM/purchasing/assignment clutter matched {m_clutter.group(0)!r}")
    return issues


WALL_TRIM_PLAN_RE = re.compile(
    r"(?i)(?:"
    r"trim[-_\s]?plan|"
    r"trim[-_\s]?sheets|"
    r"wall[-_\s]?trim|"
    r"wainscot|"
    r"moulding|molding|"
    r"three[-_\s]?wall.*design|"
    r"installation[-_\s]?method[-_\s]?amendment|"
    r"u4-packet-e-4"
    r")"
)
WALL_TRIM_EXCLUDE_RE = re.compile(
    r"(?i)(?:west-range-hood|vent-hood-wall|hood-exhaust|murphy)"
)
WALL_TRIM_ROOM_SLUGS = ("bathroom", "bedroom", "living-dining", "hallway", "kitchen", "laundry")


def _infer_wall_trim_rooms(doc: dict, found_in_rooms: Sequence[str]) -> tuple[str, ...]:
    blob = " ".join(
        str(doc.get(k) or "")
        for k in ("id", "path", "title", "titleEn")
    ).lower()
    if "u4-packet-e-4" in blob or "installation-method_amendment" in blob or "tape-fit" in blob:
        return ("bedroom", "living-dining", "hallway")
    inferred: list[str] = []
    if "bathroom" in blob or "wainscot" in blob:
        inferred.append("bathroom")
    if any(tok in blob for tok in ("living-room", "dining-room", "living-dining", "living & dining", "living and dining")):
        inferred.append("living-dining")
    if "bedroom" in blob:
        inferred.append("bedroom")
    if "hallway" in blob or "three-wall" in blob:
        inferred.append("hallway")
    if "kitchen" in blob:
        inferred.append("kitchen")
    if "laundry" in blob:
        inferred.append("laundry")
    if not inferred:
        for r in found_in_rooms:
            if r in WALL_TRIM_ROOM_SLUGS and r not in inferred:
                inferred.append(r)
    return tuple(inferred)


def check_wall_trim_dual_listing(pages_root: str) -> list[str]:
    """Ensure every active wall/trim/moulding/wainscot plan exists in BOTH its room(s) and Walls & Floors (paint-floors)."""
    pf_doc_path = os.path.join(pages_root, "paint-floors", "documents.json")
    if not os.path.isfile(pf_doc_path):
        return []

    docs_by_page: dict[str, dict[str, dict]] = {}
    for slug in (*WALL_TRIM_ROOM_SLUGS, "paint-floors"):
        dpath = os.path.join(pages_root, slug, "documents.json")
        if not os.path.isfile(dpath):
            continue
        try:
            raw = json.loads(_read_utf8(dpath))
        except ValueError:
            continue
        if not isinstance(raw, list):
            continue
        active_map: dict[str, dict] = {}
        for entry in raw:
            if isinstance(entry, dict) and not entry.get("history") and entry.get("id"):
                active_map[str(entry["id"])] = entry
        docs_by_page[slug] = active_map

    if "paint-floors" not in docs_by_page:
        return []

    seen_docs: dict[str, dict] = {}
    doc_locations: dict[str, list[str]] = {}
    for slug, active_map in docs_by_page.items():
        for doc_id, entry in active_map.items():
            seen_docs.setdefault(doc_id, entry)
            doc_locations.setdefault(doc_id, []).append(slug)

    issues: list[str] = []
    for doc_id in sorted(seen_docs):
        entry = seen_docs[doc_id]
        probe = " ".join(
            str(entry.get(k) or "")
            for k in ("id", "path", "title", "titleEn")
        )
        if WALL_TRIM_EXCLUDE_RE.search(probe) or not WALL_TRIM_PLAN_RE.search(probe):
            continue

        present_in = doc_locations.get(doc_id, [])
        target_rooms = _infer_wall_trim_rooms(entry, present_in)
        if "paint-floors" not in present_in:
            issues.append(
                f"wall/trim dual-listing: {doc_id!r} ({entry.get('titleEn') or entry.get('title')}) "
                f"is listed in {present_in} but missing from content/pages/paint-floors/documents.json (Walls & Floors)"
            )
        if not target_rooms:
            issues.append(
                f"wall/trim dual-listing: {doc_id!r} ({entry.get('titleEn') or entry.get('title')}) "
                f"is in Walls & Floors (paint-floors) without a matching room section"
            )
        for room_slug in target_rooms:
            if room_slug in docs_by_page and room_slug not in present_in:
                issues.append(
                    f"wall/trim dual-listing: {doc_id!r} ({entry.get('titleEn') or entry.get('title')}) "
                    f"is missing from content/pages/{room_slug}/documents.json"
                )
    return issues


def check_changed_pages_editorial(
    root: str = ROOT,
    pages: Optional[Iterable[str]] = None,
    plans: Optional[Iterable[str]] = None,
    *,
    check_all_if_clean: bool = True,
) -> list[str]:
    """Run sub-second static editorial checks (checklist verbs, backend clutter, EN/ES/RU parity)."""
    pages_root = os.path.join(root, "content", "pages")
    if not os.path.isdir(pages_root):
        return []

    if pages is not None:
        target_pages = list(dict.fromkeys(pages))
        target_plans = list(dict.fromkeys(plans or ()))
    else:
        changed_pages, changed_plans = detect_changed_pages_and_plans(root)
        if changed_pages or changed_plans or not check_all_if_clean:
            target_pages = changed_pages
            target_plans = changed_plans
        else:
            target_pages = sorted(
                d for d in os.listdir(pages_root) if os.path.isdir(os.path.join(pages_root, d))
            )
            target_plans = []

    issues: list[str] = []
    for slug in target_pages:
        issues.extend(_check_single_page_editorial(os.path.join(pages_root, slug), slug))
    for plan_slug in target_plans:
        issues.extend(_check_single_plan_clutter(os.path.join(root, "plans", plan_slug), plan_slug))
    if check_all_if_clean or "paint-floors" in target_pages or any(r in target_pages for r in WALL_TRIM_ROOM_SLUGS):
        issues.extend(check_wall_trim_dual_listing(pages_root))
    return issues


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=ROOT, help="Repository root directory (default: repo root)")
    parser.add_argument("--pages", nargs="*", default=None, help="Optional page slugs to check editorially")
    parser.add_argument("--editorial-only", action="store_true", help="Run only the fast changed-page editorial check")
    args = parser.parse_args(argv)

    t0 = time.monotonic()
    target_root = os.path.abspath(args.root)
    explicit_pages = _parse_slug_args(args.pages) if args.pages is not None else None

    editorial_issues = check_changed_pages_editorial(
        target_root,
        pages=explicit_pages,
        check_all_if_clean=(explicit_pages is None),
    )
    if editorial_issues:
        sys.stderr.write("[fast-preflight] FAIL changed-page editorial check:\n")
        for item in editorial_issues:
            sys.stderr.write(f"  - {item}\n")
        return 2

    if args.editorial_only or not os.path.isfile(os.path.join(target_root, "tools", "build.py")):
        dt = time.monotonic() - t0
        print(json.dumps({"ok": True, "editorial_only": True, "elapsed_sec": round(dt, 3)}))
        return 0

    r = subprocess.run([sys.executable, "tools/build.py", "--check"], cwd=target_root, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(f"[fast-preflight] FAIL build.py --check:\n{r.stdout}{r.stderr}\n")
        return r.returncode

    node_bin = "/opt/homebrew/bin/node" if os.path.exists("/opt/homebrew/bin/node") else "node"
    js_files = sorted(
        p for p in glob.glob(os.path.join(target_root, "plans", "**", "*.js"), recursive=True)
        if not p.endswith(".min.js")
    )
    for jf in js_files:
        rj = subprocess.run([node_bin, "--check", jf], cwd=target_root, capture_output=True, text=True)
        if rj.returncode != 0:
            sys.stderr.write(f"[fast-preflight] FAIL JS syntax {jf}:\n{rj.stderr}\n")
            return rj.returncode

    if os.path.isdir(U4_SMB):
        rv = subprocess.run(
            [sys.executable, os.path.join(U4_SMB, "work-control/unit4_pipeline.py"), "validate-seeds"],
            cwd=target_root, capture_output=True, text=True,
        )
        if rv.returncode != 0:
            sys.stderr.write(f"[fast-preflight] FAIL validate-seeds:\n{rv.stdout}{rv.stderr}\n")
            return rv.returncode

        brief_md = os.path.join(U4_SMB, "work-control", "CURRENT-UNIT4-BRIEF.md")
        if os.path.isfile(brief_md):
            bad_links = check_markdown_brief_links(_read_utf8(brief_md))
            if bad_links:
                sys.stderr.write(f"[fast-preflight] FAIL truncated link(s) in CURRENT-UNIT4-BRIEF.md: {bad_links}\n")
                return 2

        completeness_script = os.path.join(target_root, "tools", "check_interactive_plan_completeness.py")
        for pdir, sjson, is_elec in EDITABLE_PLAN_PAIRS:
            cmd = [
                sys.executable, completeness_script,
                "--plan-dir", os.path.join(target_root, pdir),
                "--seed-json", os.path.join(U4_SMB, sjson),
                "--require-5slot", "--require-status-sync", "--require-live-refresh",
                "--forbid-crew-and-dates", "--forbid-bulk-master-plans",
            ]
            if is_elec:
                cmd.append("--require-inline-wire-specs")
            rc = subprocess.run(cmd, cwd=target_root, capture_output=True, text=True)
            if rc.returncode != 0:
                sys.stderr.write(f"[fast-preflight] FAIL completeness {pdir}:\n{rc.stdout}{rc.stderr}\n")
                return rc.returncode

    plan_or_bom_suffixes = ("-plan-data.json", "cabinet-schedule.json", "electrical-master-data.json", "inventory-ledger.json")
    AIRLOCK_PROJECT_ARGS = airlock_project_args()
    for target in sorted(glob.glob(os.path.join(target_root, "content", "data", "*.json"))):
        raw_t = _read_utf8(target)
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
