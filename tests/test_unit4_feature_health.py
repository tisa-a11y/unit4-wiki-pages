"""Automated Feature Health & Frontend-Backend Contract Test Suite for Unit 4.

Run offline (CI/local repo contracts — stdlib only):
    python3 -m unittest tests/test_unit4_feature_health.py -v

Run full live health verification (GitHub Pages + :8791 + :8444 + SMB/Beads):
    UNIT4_LIVE_HEALTH=1 UNIT4_SMB_CHECK=1 python3 -m unittest tests/test_unit4_feature_health.py -v
"""

from __future__ import annotations

import ast
import json
import os
import re
import ssl
import subprocess
import sys
import unittest
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
_SMB_CANDIDATES = [
    p for p in [
        os.environ.get("UNIT4_SMB_ROOT", ""),
        "/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4",
        str(Path.home() / "Tisa AI" / "Agent Shared - Mini Hosted" / "1231 11th Avenue Unit 4"),
        str(Path.home() / "Agent Shared - Mini Hosted" / "1231 11th Avenue Unit 4"),
    ] if p
]
SMB_ROOT = next((Path(p) for p in _SMB_CANDIDATES if Path(p).is_dir()), Path(_SMB_CANDIDATES[0]))
BEADS_REPO = Path.home() / "Code" / "unit4-beads"

# Matches "$100", "$ 100", "$25.88" while excluding JS regex backrefs like "$1" in replace()
CURRENCY_PRICE_RE = re.compile(r"\$\s*\d{1,3}(?:,\d{3})*(?:\.\d{2})|\$\s*\d{2,}")

PAGES_BASE = os.environ.get("UNIT4_PAGES_BASE", "https://tisa-a11y.github.io/unit4-wiki-pages")
LIVE_8791_BASE = os.environ.get("UNIT4_8791_BASE", "https://mac-mini.tailcf4007.ts.net")
LIVE_8444_BASE = os.environ.get("UNIT4_8444_BASE", "https://mac-mini.tailcf4007.ts.net:8444")

REQUIRED_PLANS = [
    "kitchen-west-ks4",
    "kitchen-floor-plan",
    "kitchen-electrical",
    "whole-unit-electrical",
    "attic-hatch",
    "hvac-layout",
    "murphy-door",
    "bathroom-wainscot",
    "bathroom-electrical",
    "bathroom-tile",
    "bathroom-measurements",
]

ALLOWLISTED_8444_PLANS = [
    "kitchen-west-ks4",
    "kitchen-floor-plan",
    "kitchen-electrical",
    "attic-hatch",
    "hvac-layout",
    "murphy-door",
    "bathroom",
    "kitchen",
    "bedroom",
    "living-dining",
    "hallway",
    "laundry",
]

EXPECTED_8444_SCHEMA_KEYS = {
    "room",
    "roomKey",
    "plan_id",
    "planId",
    "schema_version",
    "schema",
    "base_rev",
    "rev",
    "revision",
    "roomWidthIn",
    "walls",
    "devices",
    "meta",
    "seed",
    "data",
}


def _http_fetch(url, method="GET", headers=None, data=None, timeout=12):
    hdrs = {"User-Agent": "unit4-feature-health/2.1"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read()


def _collect_repo_test_methods() -> set[str]:
    found: set[str] = set()
    for py_path in sorted((REPO_ROOT / "tests").glob("test_unit4_*.py")):
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
        mod_name = py_path.name
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name.startswith("test_"):
                        found.add(f"{mod_name}::{item.name}")
                        found.add(f"{mod_name}::{node.name}.{item.name}")
    return found


class OfflineRepoContractTests(unittest.TestCase):
    """Offline Frontend <-> Backend contract & zero-leak tests (8 tests, stdlib-only, CI-safe)."""

    def test_build_check_up_to_date(self):
        r1 = subprocess.run(
            [sys.executable, "tools/build.py", "--check"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(r1.returncode, 0, msg=f"build.py --check failed:\n{r1.stdout}\n{r1.stderr}")

    def test_template_shell_required_contract_ids(self):
        tpl = (REPO_ROOT / "src" / "template.html").read_text(encoding="utf-8")
        for token in (
            'id="rail"',
            'id="u4PlanShell"',
            'id="u4PlanFrame"',
            "u4_lang",
            "u4_theme",
            "genieIn",
            "genieOut",
            "repForm",
            "u4VoiceMinBar",
            "u4VoiceChatDialog",
            "u4CameraModal",
            'd.lang === "ru"',
        ):
            self.assertIn(token, tpl, msg=f"Missing required shell contract token {token!r} in src/template.html")

    def test_vendor_shared_assets_present_and_clean(self):
        for rel in (
            "plans/vendor/u4-human-guide-shell.css",
            "plans/vendor/u4-plan-nav.js",
            "plans/vendor/u4-zoom-pan.js",
            "plans/vendor/u4-zoom-pan.css",
            "plans/vendor/u4-live-ai-widget.js",
            "plans/vendor/u4-live-ai-widget.css",
            "plans/vendor/u4-pin-dragger.js",
        ):
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), msg=f"Missing shared vendor asset: {rel}")
            self.assertGreater(p.stat().st_size, 200, msg=f"Unexpectedly empty vendor asset: {rel}")

    def test_all_interactive_plans_exist_and_zero_currency_leaks(self):
        for plan_id in REQUIRED_PLANS:
            idx = REPO_ROOT / "plans" / plan_id / "index.html"
            self.assertTrue(idx.is_file(), msg=f"Missing interactive plan entrypoint: {idx}")
            txt = idx.read_text(encoding="utf-8")
            self.assertIsNone(CURRENCY_PRICE_RE.search(txt), msg=f"Currency leak ($) in plans/{plan_id}/index.html")

    def test_content_data_json_valid_and_zero_currency_leaks(self):
        data_dir = REPO_ROOT / "content" / "data"
        json_files = sorted(data_dir.glob("*.json"))
        self.assertGreaterEqual(len(json_files), 10, msg="Too few JSON files found in content/data/")
        for jf in json_files:
            raw = jf.read_text(encoding="utf-8")
            json.loads(raw)
            self.assertIsNone(CURRENCY_PRICE_RE.search(raw), msg=f"Currency leak ($) in {jf.name}")

    def test_packets_json_traverses_and_verifies_master_pdfs(self):
        packets_path = REPO_ROOT / "content" / "packets.json"
        raw = packets_path.read_text(encoding="utf-8")
        packets = json.loads(raw)
        self.assertIsInstance(packets, list)
        self.assertGreater(len(packets), 5)
        self.assertIsNone(CURRENCY_PRICE_RE.search(raw))

        checked_pdfs = 0
        checked_html = 0
        missing = []
        for entry in packets:
            if not isinstance(entry, dict) or entry.get("history"):
                continue
            for field in ("docEn", "docEs", "pdfEn", "pdfEs"):
                val = entry.get(field)
                if not isinstance(val, str) or not val.strip() or val.startswith("http"):
                    continue
                clean_path = val.split("?", 1)[0].lstrip("./")
                if clean_path.endswith(".html"):
                    target = REPO_ROOT / clean_path
                    if not target.is_file():
                        missing.append(f"{entry.get('key', entry.get('id'))}:{field}={val}")
                    else:
                        checked_html += 1
                    continue
                if clean_path.endswith(".pdf") or (REPO_ROOT / "wiki-pdfs" / f"{clean_path}.pdf").is_file():
                    candidates = [
                        REPO_ROOT / clean_path,
                        REPO_ROOT / "wiki-pdfs" / (clean_path if clean_path.endswith(".pdf") else f"{clean_path}.pdf"),
                    ]
                    found = next((c for c in candidates if c.is_file()), None)
                    if found is None:
                        missing.append(f"{entry.get('key', entry.get('id'))}:{field}={val}")
                    else:
                        self.assertEqual(found.read_bytes()[:5], b"%PDF-", msg=f"Invalid PDF header: {found}")
                        checked_pdfs += 1
        self.assertGreaterEqual(checked_pdfs, 4, msg=f"Expected >=4 active packet PDFs verified, got {checked_pdfs}")
        self.assertGreaterEqual(checked_html, 2, msg=f"Expected >=2 interactive HTML routes verified, got {checked_html}")
        self.assertEqual(missing, [], msg="Missing local packet targets:\n" + "\n".join(missing))

        for rel in (
            "wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_ES.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_ES.pdf",
            "wiki-pdfs/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_EN.pdf",
            "wiki-pdfs/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_ES.pdf",
            "wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf",
        ):
            pdf = REPO_ROOT / rel
            self.assertTrue(pdf.is_file(), msg=f"Missing per-trade PDF: {rel}")
            self.assertEqual(pdf.read_bytes()[:5], b"%PDF-", msg=f"Invalid PDF header in {rel}")
            self.assertGreater(pdf.stat().st_size, 50_000, msg=f"Per-trade PDF unexpectedly tiny: {rel}")

        for retired in (
            "wiki-pdfs/2026-11-29_U4_Bathroom_Master-Plan_RevR4_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Bathroom_Master-Plan_RevR4_ES.pdf",
            "documents/bathroom/2026-11-29_U4_Bathroom_Master-Plan_RevR4_EN.pdf",
            "documents/bathroom/2026-11-29_U4_Bathroom_Master-Plan_RevR4_ES.pdf",
        ):
            self.assertFalse((REPO_ROOT / retired).exists(), msg=f"Retired lumped Master Plan PDF must be purged: {retired}")

    @staticmethod
    def _collect_public_airlock_violations(compiled_html, repo_root=None, extra_metadata_objs=None):
        b64_re = re.compile(r"data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+")
        td_id_re = re.compile(r"\b6[A-Za-z0-9]{15}\b")
        crew_re = re.compile(
            r"\b(?:John|Ervin|Joel|Alex|Wilma|Serge|Brett|Daltile)\b"
            r"|(?:Джон\w*|Эрвин\w*|Джоэл\w*|Алекс\w*|Вилм\w*|Серж\w*|Бретт\w*)",
            re.UNICODE,
        )
        sched_re = re.compile(
            r"(?:app\.todoist\.com|\bTodoist\b|return oversized|November\s+23|23\s+de\s+noviembre|\bNov\.?\s+23\b|\bNov\.?\s+24\b"
            r"|Installer\s*&\s*Date\s*Open|\bnot\s+assigned\b|\bassigned\s+(?:on\s+|for\s+|to\s+)?(?:November|Nov|December|Dec|\d)(?:\s+\d{1,2})?\b)",
            re.IGNORECASE | re.UNICODE,
        )
        non_display_keys = frozenset({
            "href", "img", "src", "url", "pdf", "pdfEn", "pdfEs",
            "pathEn", "pathEs", "pathRu", "file", "asset", "id",
            "docEn", "docEs", "fileId", "key", "room", "parent", "group",
            "pairId", "schema", "lang", "date", "updatedAt", "todoistBoard",
        })
        violations = []

        def check_text(label, text):
            clean = b64_re.sub("", text or "")
            for hit in crew_re.findall(clean):
                violations.append(f"{label}: crew/vendor name {hit!r}")
            for hit in sched_re.findall(clean):
                violations.append(f"{label}: scheduling/backend prose {hit!r}")
            for hit in td_id_re.findall(clean):
                violations.append(f"{label}: 16-char Todoist ID {hit!r}")

        def walk_display(obj, label):
            if isinstance(obj, dict):
                if obj.get("key") == "agents":
                    return
                for k, v in obj.items():
                    if k in non_display_keys:
                        continue
                    walk_display(v, f"{label}.{k}")
            elif isinstance(obj, list):
                for idx, item in enumerate(obj):
                    walk_display(item, f"{label}[{idx}]")
            elif isinstance(obj, str):
                check_text(label, obj)

        idx_clean = b64_re.sub("", compiled_html)
        for tok in ('"cardsById"', '"assigneeId"', '"todoistTaskIds"', "app.todoist.com"):
            if tok in idx_clean:
                violations.append(f"index.html: leaked backend token {tok}")
        for tid in td_id_re.findall(idx_clean):
            violations.append(f"index.html: leaked 16-char Todoist ID {tid}")

        # 1. Inspect visible static HTML outside <head>, <style>, <script>, hidden #agent-brief, and identity chips
        vis_html = re.sub(r"<!--.*?-->", " ", idx_clean, flags=re.DOTALL)
        vis_html = re.sub(r"<head\b[^>]*>.*?</head>", " ", vis_html, flags=re.DOTALL | re.IGNORECASE)
        vis_html = re.sub(r"<style\b[^>]*>.*?</style>", " ", vis_html, flags=re.DOTALL | re.IGNORECASE)
        vis_html = re.sub(r"<script\b[^>]*>.*?</script>", " ", vis_html, flags=re.DOTALL | re.IGNORECASE)
        vis_html = re.sub(r'<section\s+id="agent-brief"[^>]*>.*?</section>', " ", vis_html, flags=re.DOTALL | re.IGNORECASE)
        vis_html = re.sub(r"<button\b[^>]*\bdata-u4-who=[^>]*>.*?</button>", " ", vis_html, flags=re.DOTALL | re.IGNORECASE)
        vis_text = re.sub(r"<[^>]+>", " ", vis_html)
        check_text("index.html[visible-dom]", vis_text)

        # 2. Extract and inspect embedded public display datasets inside compiled index.html
        for var_name in ("U4_HTML", "PAGES", "DOCS", "UNIFIED_VISUALS", "PACKETS", "U4_TODOIST_MEMORY"):
            m = re.search(rf"(?:const|var)\s+{var_name}\s*=\s*(\{{.*\}}|\[.*\]);", idx_clean)
            if not m:
                violations.append(f"index.html: missing expected embedded dataset {var_name}")
                continue
            raw_json = m.group(1).replace("<\\/script", "</script").replace("<\\!--", "<!--")
            walk_display(json.loads(raw_json), f"index.html[{var_name}]")

        # 2b. Fail-closed scan of all display-producing JS constants & functions in compiled index.html
        required_script_blocks = (
            ("DEFAULT_OPEN_DECISIONS", r"(?:const|var)\s+DEFAULT_OPEN_DECISIONS\s*=\s*\[.*?\n\];"),
            ("UI", r"const\s+UI\s*=\s*\{.*?\n\};"),
            ("decAgendaHTML", r"function\s+decAgendaHTML\s*\([^)]*\)\s*\{.*?\n\}"),
            ("renderSessionNotes", r"function\s+renderSessionNotes\s*\([^)]*\)\s*\{.*?\n\}"),
            ("renderInbox", r"function\s+renderInbox\s*\([^)]*\)\s*\{.*?\n\}"),
            ("drawQueue", r"function\s+drawQueue\s*\([^)]*\)\s*\{.*?\n\}"),
        )
        for blk_name, blk_pat in required_script_blocks:
            m_blk = re.search(blk_pat, idx_clean, flags=re.DOTALL)
            if not m_blk:
                violations.append(f"index.html: missing required script block {blk_name}")
            else:
                check_text(f"index.html[{blk_name}]", m_blk.group(0))

        # 3. Inspect source metadata & page files (including packets.json, documents.json, visuals.json)
        if repo_root is not None:
            packets_path = repo_root / "content" / "packets.json"
            walk_display(json.loads(packets_path.read_text(encoding="utf-8")), "content/packets.json")
            check_text(
                "content/data/project-planning-decisions.js",
                (repo_root / "content" / "data" / "project-planning-decisions.js").read_text(encoding="utf-8"),
            )
            walk_display(
                json.loads((repo_root / "content" / "data" / "todoist-mirror.json").read_text(encoding="utf-8")),
                "content/data/todoist-mirror.json",
            )
            pages_root = repo_root / "content" / "pages"
            for p in sorted(pages_root.rglob("*")):
                if not p.is_file():
                    continue
                rel = str(p.relative_to(repo_root))
                if rel.startswith("content/pages/agents/"):
                    continue
                if p.suffix == ".json":
                    walk_display(json.loads(p.read_text(encoding="utf-8")), rel)
                elif p.suffix in (".md", ".html"):
                    check_text(rel, p.read_text(encoding="utf-8"))

        for label, obj in (extra_metadata_objs or []):
            walk_display(obj, label)

        return violations

    def test_compiled_index_html_has_zero_embedded_todoist_backend_records(self):
        compiled_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
        violations = self._collect_public_airlock_violations(compiled_html, repo_root=REPO_ROOT)
        self.assertEqual(violations, [], msg=f"Public shell/metadata airlock violations: {violations[:10]}")

        for gone in ("wiki-docs/todoist-sync-index.json", "nov18-triage-sync.json"):
            self.assertFalse((REPO_ROOT / gone).exists(), msg=f"Backend Todoist sync dump must not ship in public repo: {gone}")

    def test_public_shell_airlock_rejects_injected_html_and_metadata_leaks(self):
        compiled_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")

        # 1. Exact Codex R8 reproducer: visible crew + scheduling prose injected into compiled HTML must fail
        mut_html_1 = compiled_html.replace("</main>", "<p>Ervin and Joel assigned November 23</p></main>", 1)
        v1 = self._collect_public_airlock_violations(mut_html_1)
        self.assertTrue(any("Ervin" in v for v in v1), msg=f"Expected Ervin violation, got {v1}")
        self.assertTrue(any("Joel" in v for v in v1), msg=f"Expected Joel violation, got {v1}")
        self.assertTrue(any("November 23" in v for v in v1), msg=f"Expected November 23 violation, got {v1}")

        # 2. Wilma crew name injected into compiled HTML must fail
        mut_html_2 = compiled_html.replace("</main>", "<p>Wilma scheduled for trim prep</p></main>", 1)
        v2 = self._collect_public_airlock_violations(mut_html_2)
        self.assertTrue(any("Wilma" in v for v in v2), msg=f"Expected Wilma violation, got {v2}")

        # 3. Embedded PACKETS display string inside compiled index.html must fail
        # (anchor: a current packet note; the earlier bathroom plan packet left packets.json in the 2026-12-09 plans reorg)
        mut_html_3 = compiled_html.replace(
            "How to lay out frames with tape.",
            "The plan given to John.",
            1,
        )
        self.assertNotEqual(mut_html_3, compiled_html, msg="PACKETS mutation anchor not found in index.html")
        v_emb = self._collect_public_airlock_violations(mut_html_3)
        self.assertTrue(any("index.html[PACKETS]" in v and "John" in v for v in v_emb), msg=f"Expected embedded PACKETS leak caught, got {v_emb}")

        # 4. Restored agenda text in decAgendaHTML must fail
        mut_html_agenda = compiled_html.replace(
            "Next-up decisions where field site checks matter",
            "Next-up decisions where John's site knowledge matters",
            1,
        )
        self.assertNotEqual(mut_html_agenda, compiled_html)
        v_ag = self._collect_public_airlock_violations(mut_html_agenda)
        self.assertTrue(
            any("index.html[decAgendaHTML]: crew/vendor name" in v for v in v_ag),
            msg=f"Expected decAgendaHTML crew violation, got {v_ag}",
        )

        # 5. Restored session-note placeholder / Todoist copy in renderSessionNotes must fail
        mut_html_sess = compiled_html.replace(
            'placeholder="e.g. Frame the hall-door infill once electrical rough-in passes"',
            'placeholder="e.g. John: frame the hall-door infill once the panel is here"',
            1,
        )
        self.assertNotEqual(mut_html_sess, compiled_html)
        v_sess = self._collect_public_airlock_violations(mut_html_sess)
        self.assertTrue(
            any("index.html[renderSessionNotes]: crew/vendor name" in v for v in v_sess),
            msg=f"Expected renderSessionNotes crew violation, got {v_sess}",
        )

        # 6. Renaming a required display-producing function must fail closed (never silently skip)
        mut_html_missing = compiled_html.replace("function decAgendaHTML(", "function renamedAgendaFn(", 1)
        self.assertNotEqual(mut_html_missing, compiled_html)
        v_miss = self._collect_public_airlock_violations(mut_html_missing)
        self.assertTrue(
            any("index.html: missing required script block decAgendaHTML" in v for v in v_miss),
            msg=f"Expected fail-closed missing script block violation, got {v_miss}",
        )

        # 7. Source packet / document / visual metadata display leaks must fail while href/img paths pass
        v3 = self._collect_public_airlock_violations(
            compiled_html,
            extra_metadata_objs=[
                ("content/packets.json", [{"key": "bathroom-plan", "noteEn": "The plan given to John."}]),
                ("content/pages/bathroom/documents.json", [{"titleEn": "Historical — Bathroom plan for John · English", "href": "./keep-path.pdf"}]),
                ("content/pages/hallway/visuals.json", {"items": [{"img": "./John-original-landing-photo.jpg", "en": "Joel's photo of the hatch"}]}),
            ],
        )
        self.assertEqual(len(v3), 3, msg=f"Expected all 3 metadata display leaks caught (while ignoring href/img), got {v3}")

    def test_zero_d04_across_repo_electrical_surface(self):
        targets = [
            REPO_ROOT / "plans" / "kitchen-electrical" / "index.html",
            REPO_ROOT / "plans" / "kitchen-electrical" / "kelec-human-guide.js",
            REPO_ROOT / "plans" / "kitchen-electrical" / "kitchen-electrical-renderer.js",
            REPO_ROOT / "plans" / "whole-unit-electrical" / "index.html",
            REPO_ROOT / "plans" / "whole-unit-electrical" / "whole-unit-elec-guide.js",
            REPO_ROOT / "plans" / "bathroom-electrical" / "bathroom-electrical-app.js",
            REPO_ROOT / "plans" / "bathroom-wainscot" / "bathroom-wainscot-app.js",
            REPO_ROOT / "plans" / "bathroom-tile" / "bathroom-tile-app.js",
            REPO_ROOT / "plans" / "kitchen-floor-plan" / "kfp-human-guide.js",
            REPO_ROOT / "plans" / "kitchen-west-ks4" / "ks4-5step-guide.js",
            REPO_ROOT / "plans" / "hvac-layout" / "hvac-human-guide.js",
            REPO_ROOT / "content" / "data" / "whole-unit-electrical-master-data.json",
            REPO_ROOT / "content" / "data" / "kitchen-electrical-plan-data.json",
            REPO_ROOT / "content" / "pages" / "electrical" / "en.md",
            REPO_ROOT / "content" / "pages" / "electrical" / "es.md",
            REPO_ROOT / "content" / "pages" / "electrical" / "ru.md",
            REPO_ROOT / "content" / "pages" / "electrical" / "key-facts.json",
            REPO_ROOT / "content" / "pages" / "electrical" / "documents.json",
            REPO_ROOT / "documents" / "electrical" / "2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html",
            REPO_ROOT / "documents" / "electrical" / "2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html",
        ]
        offenders = []
        for p in targets:
            self.assertTrue(p.is_file(), msg=f"Missing electrical repo target: {p}")
            txt = p.read_text(encoding="utf-8")
            if "D04" in txt:
                offenders.append(str(p.relative_to(REPO_ROOT)))
        self.assertEqual(offenders, [], msg=f"Retired 'D04' label found in repo files: {offenders}")
        dec_txt = (REPO_ROOT / "content" / "data" / "project-planning-decisions.js").read_text(encoding="utf-8")
        self.assertNotIn("Alex", dec_txt, msg="Retired 'Alex' bathroom hold still in project-planning-decisions.js")

    def test_canonical_docs_changelog_and_cited_test_ids_exist(self):
        for rel in (
            "CHANGELOG.md",
            "docs/PRODUCT-FEATURES-AND-CONTRACTS.md",
            "docs/FRONTEND-STYLE-GUIDE.md",
            "docs/BACKEND-ARCHITECTURE.md",
        ):
            p = REPO_ROOT / rel
            self.assertTrue(p.is_file(), msg=f"Missing canonical repo doc: {rel}")
            txt = p.read_text(encoding="utf-8")
            self.assertGreater(len(txt), 1000, msg=f"Doc unexpectedly short: {rel}")
            self.assertIsNone(CURRENCY_PRICE_RE.search(txt), msg=f"Currency ($) leak in {rel}")

        # Enforce 1:1 truth between docs/PRODUCT-FEATURES-AND-CONTRACTS.md and real runnable repo test IDs
        matrix_txt = (REPO_ROOT / "docs" / "PRODUCT-FEATURES-AND-CONTRACTS.md").read_text(encoding="utf-8")
        cited = set(re.findall(r"(test_unit4_[a-z0-9_]+\.py::[A-Za-z0-9_.]+)", matrix_txt))
        self.assertGreaterEqual(len(cited), 6, msg="Expected >=6 explicit repo test IDs in PRODUCT-FEATURES-AND-CONTRACTS.md")
        real_tests = _collect_repo_test_methods()
        nonexistent = sorted(cited - real_tests)
        self.assertEqual(
            nonexistent,
            [],
            msg=f"PRODUCT-FEATURES-AND-CONTRACTS.md cites nonexistent repo test IDs: {nonexistent}",
        )


@unittest.skipUnless(os.environ.get("UNIT4_LIVE_HEALTH") == "1", "Set UNIT4_LIVE_HEALTH=1 to run live endpoint health checks")
class LiveServiceHealthTests(unittest.TestCase):
    """Live HTTP contract verification of GitHub Pages, :8791 Live AI/Gallery, and :8444 Plan Edits (4 tests)."""

    def test_github_pages_core_and_master_pdfs(self):
        for path, ctype in (
            ("/", "text/html"),
            ("/plans/kitchen-electrical/", "text/html"),
            ("/plans/whole-unit-electrical/", "text/html"),
            ("/plans/bathroom-wainscot/", "text/html"),
            ("/plans/bathroom-electrical/", "text/html"),
            ("/plans/bathroom-tile/", "text/html"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_ES.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_ES.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf", "application/pdf"),
            ("/documents/kitchen/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_EN.pdf", "application/pdf"),
            ("/documents/kitchen/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_EN.pdf", "application/pdf"),
            ("/documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.pdf", "application/pdf"),
            ("/documents/attic/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_EN.pdf", "application/pdf"),
            ("/documents/hvac/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_EN.pdf", "application/pdf"),
            ("/documents/laundry/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf", "application/pdf"),
        ):
            status, headers, body = _http_fetch(PAGES_BASE + path)
            self.assertEqual(status, 200, msg=f"{path} returned HTTP {status}")
            self.assertIn(ctype, headers.get("content-type", "").lower(), msg=f"{path} wrong Content-Type")
            self.assertGreater(len(body), 1000, msg=f"{path} unexpectedly tiny ({len(body)} B)")

    def test_live_8791_health_voice_knowledge_and_2bucket_gallery(self):
        status, headers, body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/health")
        self.assertEqual(status, 200)
        h = json.loads(body.decode("utf-8"))
        self.assertIs(h.get("ok"), True, msg=f":8791 /health ok is not boolean True: {h}")

        # Real Chrome 142+ CORS / Private Network Access (PNA) OPTIONS preflight check
        opt_status, opt_headers, _ = _http_fetch(
            f"{LIVE_8791_BASE}/api/unit4/health",
            method="OPTIONS",
            headers={
                "Origin": "https://tisa-a11y.github.io",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Private-Network": "true",
            },
        )
        self.assertIn(opt_status, (200, 204), msg=f":8791 OPTIONS preflight returned {opt_status}")
        self.assertEqual(opt_headers.get("access-control-allow-private-network"), "true")
        self.assertEqual(opt_headers.get("access-control-allow-origin"), "https://tisa-a11y.github.io")

        # Voice token contract check (enforces Origin + 18 tools)
        v_status, _, v_body = _http_fetch(
            f"{LIVE_8791_BASE}/api/unit4/voice-token",
            method="POST",
            headers={
                "Content-Type": "application/json",
                "Origin": "https://tisa-a11y.github.io",
            },
            data=json.dumps({"uiLanguage": "en", "room": "electrical"}).encode("utf-8"),
        )
        self.assertEqual(v_status, 200)
        vdata = json.loads(v_body.decode("utf-8"))
        self.assertIs(vdata.get("ok"), True, msg=f":8791 /voice-token not ok: {vdata}")

        # Knowledge base filter & zero currency check
        k_status, _, k_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/knowledge?query=Bathroom")
        self.assertEqual(k_status, 200)
        ktxt = k_body.decode("utf-8")
        self.assertIsNone(CURRENCY_PRICE_RE.search(ktxt), msg="Currency leak in :8791 /knowledge response")
        kdata = json.loads(ktxt)
        self.assertIs(kdata.get("ok"), True)
        self.assertGreaterEqual(kdata.get("totalMatched", 0), 1, msg="Knowledge query 'Bathroom' returned 0 matches")

        # Strict 2-Bucket Visual Taxonomy Check on Bathroom Gallery (renders=Mockups/Designs vs references=Real Site Photos)
        g_status, _, g_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/gallery?room=bathroom")
        self.assertEqual(g_status, 200)
        g = json.loads(g_body.decode("utf-8"))
        renders = g.get("renders", [])
        references = g.get("references", [])
        self.assertEqual(len(renders), 3, msg=f"Bathroom renders gallery must equal locked 3 owner-endorsed concepts, got {len(renders)}")
        self.assertGreaterEqual(len(references), 5, msg="Bathroom references gallery missing real Unit 4 site photos")
        for r_item in renders:
            fname = str(r_item.get("filename", ""))
            self.assertNotIn("IMG_54", fname, msg=f"Raw camera site photo misplaced in renders[]: {fname}")
            self.assertNotIn("43in-beaded-wa", fname, msg=f"Superseded PVC render still active in renders[]: {fname}")
        for ref_item in references:
            fname = str(ref_item.get("filename", ""))
            self.assertNotIn("RevR3-Locked-3Bay", fname, msg=f"AI design render misplaced in site references[]: {fname}")
            self.assertNotIn("RevR4-", fname, msg=f"AI shop diagram misplaced in site references[]: {fname}")

        # Verify :8791 read-only live plan JSON truth endpoint across single-scope slugs
        for slug in ("bathroom-electrical", "bathroom-tile", "bathroom-wainscot", "kitchen-electrical"):
            pl_status, _, pl_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/plans/{slug}?live_refresh=1")
            self.assertEqual(pl_status, 200, msg=f":8791 /api/unit4/plans/{slug} returned {pl_status}")
            pl_txt = pl_body.decode("utf-8")
            self.assertIsNone(CURRENCY_PRICE_RE.search(pl_txt), msg=f"Currency leak in :8791 /plans/{slug}")
            pl_json = json.loads(pl_txt)
            self.assertIsInstance(pl_json, dict)
            self.assertGreaterEqual(len(pl_json), 2)

        a_status, _, a_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/gallery?room=attic")
        self.assertEqual(a_status, 200, msg="G-1 attic gallery alias failed")
        self.assertIs(json.loads(a_body.decode("utf-8")).get("ok"), True)

        q_status, _, q_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/knowledge?q=wainscot")
        self.assertEqual(q_status, 200)
        self.assertGreaterEqual(json.loads(q_body.decode("utf-8")).get("totalMatched", 0), 1)

        p_status, _, p_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/product-lookup?q=Zephyr&room=kitchen")
        self.assertEqual(p_status, 200)
        self.assertIs(json.loads(p_body.decode("utf-8")).get("ok"), True)

        i_status, _, i_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/intake/health")
        self.assertEqual(i_status, 200)
        self.assertIs(json.loads(i_body.decode("utf-8")).get("ok"), True)

    def test_live_8444_all_12_plans_strict_seed_ready_schema_and_pna(self):
        # Verify Chrome 142+ CORS / PNA preflight on :8444
        opt_status, opt_headers, _ = _http_fetch(
            f"{LIVE_8444_BASE}/api/unit4/plans/health",
            method="OPTIONS",
            headers={
                "Origin": "https://tisa-a11y.github.io",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Private-Network": "true",
            },
        )
        self.assertIn(opt_status, (200, 204), msg=f":8444 OPTIONS preflight returned {opt_status}")
        self.assertEqual(opt_headers.get("access-control-allow-private-network"), "true")
        self.assertEqual(opt_headers.get("access-control-allow-origin"), "https://tisa-a11y.github.io")

        failures = []
        for pid in ALLOWLISTED_8444_PLANS:
            try:
                status, headers, body = _http_fetch(
                    f"{LIVE_8444_BASE}/api/unit4/plans/{pid}/health",
                    headers={"Origin": "https://tisa-a11y.github.io"},
                )
                data = json.loads(body.decode("utf-8"))
                if status != 200 or data.get("ok") is not True or data.get("seed_ready") is not True:
                    failures.append(f"{pid}/health: status={status} body={data}")
                    continue
                if headers.get("access-control-allow-origin") != "https://tisa-a11y.github.io":
                    failures.append(f"{pid}/health missing CORS Allow-Origin header: {headers}")
                p_status, p_headers, p_body = _http_fetch(
                    f"{LIVE_8444_BASE}/api/unit4/plans/{pid}",
                    headers={"Origin": "https://tisa-a11y.github.io"},
                )
                p_txt = p_body.decode("utf-8")
                if CURRENCY_PRICE_RE.search(p_txt):
                    failures.append(f"{pid}: currency leak ($) in payload")
                p_data = json.loads(p_txt)
                if p_status != 200 or not isinstance(p_data, dict) or len(p_data) < 2:
                    failures.append(f"{pid}: empty/invalid payload status={p_status} keys={list(p_data) if isinstance(p_data, dict) else type(p_data)}")
                    continue
                if not (set(p_data.keys()) & EXPECTED_8444_SCHEMA_KEYS):
                    failures.append(f"{pid}: payload missing expected schema keys: {list(p_data.keys())}")
            except Exception as exc:
                failures.append(f"{pid}: {exc}")
        self.assertEqual(failures, [], msg="8444 plan health/payload failures:\n" + "\n".join(failures))

    def test_voice_tools_18_unique_wire_parity_between_server_token_and_client(self):
        status, _, body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/health")
        self.assertEqual(status, 200)
        h = json.loads(body.decode("utf-8"))
        voice_tools = h.get("voiceTools") or []
        unique_tools = set(voice_tools)
        self.assertEqual(len(voice_tools), len(unique_tools), msg=f"Duplicate voiceTools in /health: {voice_tools}")
        self.assertGreaterEqual(len(unique_tools), 18, msg=f"Expected >=18 unique voiceTools, got {len(unique_tools)}")

        # Compare /health.voiceTools against live POST /voice-token setup.tools declarations
        v_status, _, v_body = _http_fetch(
            f"{LIVE_8791_BASE}/api/unit4/voice-token",
            method="POST",
            headers={"Content-Type": "application/json", "Origin": "https://tisa-a11y.github.io"},
            data=json.dumps({"uiLanguage": "en", "room": "bathroom"}).encode("utf-8"),
        )
        self.assertEqual(v_status, 200)
        vdata = json.loads(v_body.decode("utf-8"))
        decls = (((vdata.get("setup") or {}).get("tools") or [{}])[0]).get("functionDeclarations") or []
        token_tool_names = {d.get("name") for d in decls if isinstance(d, dict) and d.get("name")}
        self.assertEqual(unique_tools, token_tool_names, msg=f"/health vs /voice-token tool mismatch: {unique_tools ^ token_tool_names}")

        # Verify every declared tool name appears as an explicit string/property dispatch key in client JS
        widget_js = (REPO_ROOT / "plans" / "vendor" / "u4-live-ai-widget.js").read_text(encoding="utf-8")
        tpl_html = (REPO_ROOT / "src" / "template.html").read_text(encoding="utf-8")
        combined = widget_js + "\n" + tpl_html
        missing = []
        for tool_name in sorted(unique_tools):
            dispatch_pat = re.compile(
                rf"""(?:case\s+['"]{re.escape(tool_name)}['"]|['"]?{re.escape(tool_name)}['"]?\s*:|===\s*['"]{re.escape(tool_name)}['"])"""
            )
            if not dispatch_pat.search(combined):
                missing.append(tool_name)
        self.assertEqual(missing, [], msg=f"Server voiceTools missing client dispatch handlers: {missing}")


@unittest.skipUnless(os.environ.get("UNIT4_SMB_CHECK") == "1", "Set UNIT4_SMB_CHECK=1 to run local SMB & Beads governance checks")
class LocalGovernanceHealthTests(unittest.TestCase):
    """Verify SMB living docs, hardened agent profiles, zero-D04 lock, and live Beads CLI health (3 tests)."""

    def test_canonical_smb_docs(self):
        for rel in (
            "START-HERE.md",
            "STATUS-NOW.md",
            "electrical/SPEC.md",
            "bathroom/SPEC.md",
            "electrical/whole-unit-electrical-master-data.json",
            "work-control/safe_unit4_write.py",
            "work-control/UNIT4-PRODUCT-FEATURES-AND-CONTRACTS.md",
            "work-control/UNIT4-WIKI-CHANGELOG.md",
            "work-control/gateway-inbox/LATEST-INBOUND.md",
        ):
            p = SMB_ROOT / rel
            self.assertTrue(p.is_file(), msg=f"Missing canonical SMB file: {p}")

    def test_canonical_smb_docs_and_live_beads_cli(self):
        self.test_canonical_smb_docs()
        if not BEADS_REPO.is_dir():
            self.skipTest(f"Beads repo absent on this host: {BEADS_REPO}")
        bd_bin = "/opt/homebrew/bin/bd" if Path("/opt/homebrew/bin/bd").is_file() else "bd"
        r = subprocess.run([bd_bin, "list", "--limit", "1"], cwd=BEADS_REPO, capture_output=True, text=True, timeout=15)
        combined_err = f"{r.stdout}\n{r.stderr}".lower()
        if r.returncode != 0 and "openat lock: operation not permitted" in combined_err:
            self.skipTest("Embedded Dolt lock write blocked by read-only sandbox")
        self.assertEqual(r.returncode, 0, msg=f"Beads CLI health check failed:\n{r.stdout}\n{r.stderr}")

    def test_no_legacy_todoist_hold_in_agents(self):
        ag_dir = SMB_ROOT / ".agents" / "agents"
        self.assertTrue(ag_dir.is_dir(), msg=f"Missing agents directory: {ag_dir}")
        md_files = sorted(ag_dir.glob("*.md"))
        self.assertGreaterEqual(len(md_files), 65, msg=f"Expected >=65 agent files, found {len(md_files)}")
        stale = []
        for md in md_files:
            txt = md.read_text(encoding="utf-8")
            if "Preserve the current full Todoist write hold" in txt or "Existing Project Lead session bdfb94bf" in txt:
                stale.append(md.name)
        self.assertEqual(stale, [], msg=f"Stale legacy boundaries found in .agents/agents: {stale}")

    def test_zero_d04_subpanel_label_in_electrical_master_docs(self):
        for rel in (
            "electrical/SPEC.md",
            "electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html",
            "electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html",
        ):
            p = SMB_ROOT / rel
            self.assertTrue(p.is_file(), msg=f"Missing electrical master doc: {rel}")
            txt = p.read_text(encoding="utf-8")
            self.assertNotIn("D04", txt, msg=f"Retired 'D04' label found in {rel} (must use Subpanel / Subpanel / Subtablero)")


if __name__ == "__main__":
    unittest.main()
