"""Automated Feature Health & Frontend-Backend Contract Test Suite for Unit 4.

Run offline (CI/local repo contracts — stdlib only):
    python3 -m unittest tests/test_unit4_feature_health.py -v

Run full live health verification (GitHub Pages + :8791 + :8444 + SMB/Beads):
    UNIT4_LIVE_HEALTH=1 UNIT4_SMB_CHECK=1 python3 -m unittest tests/test_unit4_feature_health.py -v
"""

from __future__ import annotations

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
SMB_ROOT = Path("/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4")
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
    "attic-hatch",
    "hvac-layout",
    "murphy-door",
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


def _http_fetch(url, method="GET", headers=None, data=None, timeout=12):
    hdrs = {"User-Agent": "unit4-feature-health/2.0"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return resp.status, {k.lower(): v for k, v in resp.headers.items()}, resp.read()


class OfflineRepoContractTests(unittest.TestCase):
    """Offline Frontend <-> Backend contract & zero-leak tests (stdlib-only, CI-safe)."""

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
            "u4_lang",
            "u4_theme",
            "genieIn",
            "genieOut",
            "repForm",
            "u4VoiceMinBar",
            "u4VoiceChatDialog",
            "u4CameraModal",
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

    def test_all_8_interactive_plans_exist_and_zero_currency_leaks(self):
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
                if not isinstance(val, str) or not val.strip():
                    continue
                if val.startswith("http"):
                    continue
                # Strip query string for local ./plans/... HTML routes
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

        # Explicitly verify latest Bathroom Rev R3 and Electrical Master Rev R9 PDFs
        for rel in (
            "wiki-pdfs/bathroom-wall-trim-plan-r3-en.pdf",
            "wiki-pdfs/bathroom-wall-trim-plan-r3-es.pdf",
            "wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf",
            "wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf",
        ):
            pdf = REPO_ROOT / rel
            self.assertTrue(pdf.is_file(), msg=f"Missing master PDF: {rel}")
            self.assertEqual(pdf.read_bytes()[:5], b"%PDF-", msg=f"Invalid PDF header in {rel}")
            self.assertGreater(pdf.stat().st_size, 100_000, msg=f"Master PDF unexpectedly tiny: {rel}")

    def test_zero_d04_across_repo_electrical_surface(self):
        targets = [
            REPO_ROOT / "plans" / "kitchen-electrical" / "index.html",
            REPO_ROOT / "plans" / "kitchen-electrical" / "kelec-human-guide.js",
            REPO_ROOT / "plans" / "kitchen-electrical" / "kitchen-electrical-renderer.js",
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

    def test_canonical_docs_and_changelog_present_and_clean(self):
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


@unittest.skipUnless(os.environ.get("UNIT4_LIVE_HEALTH") == "1", "Set UNIT4_LIVE_HEALTH=1 to run live endpoint health checks")
class LiveServiceHealthTests(unittest.TestCase):
    """Live HTTP contract verification of GitHub Pages, :8791 Live AI/Gallery, and :8444 Plan Edits."""

    def test_github_pages_core_and_master_pdfs(self):
        for path, ctype in (
            ("/", "text/html"),
            ("/plans/kitchen-electrical/", "text/html"),
            ("/wiki-pdfs/bathroom-wall-trim-plan-r3-en.pdf", "application/pdf"),
            ("/wiki-pdfs/bathroom-wall-trim-plan-r3-es.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf", "application/pdf"),
            ("/wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf", "application/pdf"),
        ):
            status, headers, body = _http_fetch(PAGES_BASE + path)
            self.assertEqual(status, 200, msg=f"{path} returned HTTP {status}")
            self.assertIn(ctype, headers.get("content-type", "").lower(), msg=f"{path} wrong Content-Type")
            self.assertGreater(len(body), 1000, msg=f"{path} unexpectedly tiny ({len(body)} B)")

    def test_live_8791_health_voice_knowledge_and_gallery(self):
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

        # Voice token contract check (enforces Origin: https://tisa-a11y.github.io + 18 tools)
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

        # Bathroom dual gallery live check + G-1 attic room alias
        g_status, _, g_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/gallery?room=bathroom")
        self.assertEqual(g_status, 200)
        g = json.loads(g_body.decode("utf-8"))
        self.assertGreaterEqual(len(g.get("renders", [])), 4, msg="Bathroom renders gallery missing Rev R3 images")
        self.assertGreaterEqual(len(g.get("references", [])), 5, msg="Bathroom references gallery incomplete")

        a_status, _, a_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/gallery?room=attic")
        self.assertEqual(a_status, 200, msg="G-1 attic gallery alias failed")
        self.assertIs(json.loads(a_body.decode("utf-8")).get("ok"), True)

        # G-3 ?q= alias, GET /product-lookup, and /intake/health
        q_status, _, q_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/knowledge?q=wainscot")
        self.assertEqual(q_status, 200)
        self.assertGreaterEqual(json.loads(q_body.decode("utf-8")).get("totalMatched", 0), 1)

        p_status, _, p_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/product-lookup?q=Zephyr&room=kitchen")
        self.assertEqual(p_status, 200)
        self.assertIs(json.loads(p_body.decode("utf-8")).get("ok"), True)

        i_status, _, i_body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/intake/health")
        self.assertEqual(i_status, 200)
        self.assertIs(json.loads(i_body.decode("utf-8")).get("ok"), True)

    def test_live_8444_all_12_plans_strict_seed_ready_and_payloads(self):
        failures = []
        for pid in ALLOWLISTED_8444_PLANS:
            try:
                status, headers, body = _http_fetch(f"{LIVE_8444_BASE}/api/unit4/plans/{pid}/health")
                data = json.loads(body.decode("utf-8"))
                if status != 200 or data.get("ok") is not True or data.get("seed_ready") is not True:
                    failures.append(f"{pid}/health: status={status} body={data}")
                    continue
                p_status, _, p_body = _http_fetch(f"{LIVE_8444_BASE}/api/unit4/plans/{pid}")
                p_txt = p_body.decode("utf-8")
                if CURRENCY_PRICE_RE.search(p_txt):
                    failures.append(f"{pid}: currency leak ($) in payload")
                p_data = json.loads(p_txt)
                if p_status != 200 or not isinstance(p_data, dict):
                    failures.append(f"{pid}: payload status={p_status}")
            except Exception as exc:
                failures.append(f"{pid}: {exc}")
        self.assertEqual(failures, [], msg="8444 plan health/payload failures:\n" + "\n".join(failures))

    def test_voice_tools_18_wire_parity_between_server_and_client(self):
        status, _, body = _http_fetch(f"{LIVE_8791_BASE}/api/unit4/health")
        self.assertEqual(status, 200)
        h = json.loads(body.decode("utf-8"))
        voice_tools = h.get("voiceTools") or []
        self.assertGreaterEqual(len(voice_tools), 18, msg=f"Expected >=18 voiceTools, got {len(voice_tools)}")
        widget_js = (REPO_ROOT / "plans" / "vendor" / "u4-live-ai-widget.js").read_text(encoding="utf-8")
        tpl_html = (REPO_ROOT / "src" / "template.html").read_text(encoding="utf-8")
        missing = [t for t in voice_tools if (t not in widget_js and t not in tpl_html)]
        self.assertEqual(missing, [], msg=f"Server voiceTools missing client handlers: {missing}")


@unittest.skipUnless(os.environ.get("UNIT4_SMB_CHECK") == "1", "Set UNIT4_SMB_CHECK=1 to run local SMB & Beads governance checks")
class LocalGovernanceHealthTests(unittest.TestCase):
    """Verify SMB living docs, hardened agent profiles, zero-D04 lock, and live Beads CLI health."""

    def test_canonical_smb_docs_and_live_beads_cli(self):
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
        r = subprocess.run(["bd", "list", "--limit", "1"], cwd=BEADS_REPO, capture_output=True, text=True, timeout=15)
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
            self.assertNotIn("D04", txt, msg=f"Retired 'D04' label found in {rel} (must use Dining Subpanel / Subpanel / Subtablero)")


if __name__ == "__main__":
    unittest.main()
