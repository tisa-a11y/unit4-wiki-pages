"""TDD Regression Suite for Tooling Slice 1 (Bead unit4-6uy).

Acceptance requirements (Tisa 2026-12-09):
  1. tools/fast_preflight.py: fast changed-page editorial check (checklist verbs, backend clutter,
     EN/ES/RU parity); a changed checklist verb fails fast_preflight in under 3 s.
  2. tools/usability_gate.py: --only-pages <slugs> with baselines scoped to those pages;
     --only-pages kitchen finishes in under 30 s.
  3. tools/pre_push_gate.py: short-lived pass receipt keyed on the exact tree so git push doesn't
     re-run a tree that just passed; any 1-byte change to the tree invalidates it.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import fast_preflight as fp  # noqa: E402
import pre_push_gate as ppg  # noqa: E402
import usability_gate as ug  # noqa: E402


def _find_playwright_python() -> str:
    candidates = [
        str(ROOT / ".venv" / "bin" / "python3"),
        os.path.expanduser("~/Code/unit4-wiki-pages/.venv/bin/python3"),
        sys.executable,
    ]
    for cand in candidates:
        if os.path.isfile(cand):
            probe = subprocess.run([cand, "-c", "import playwright"], capture_output=True)
            if probe.returncode == 0:
                return cand
    return sys.executable


class Slice1WikiToolingTests(unittest.TestCase):
    def _make_page_tree_fixture(self) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="u4-slice1-fp-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        (tmp / "content" / "pages").mkdir(parents=True)
        shutil.copy2(ROOT / "content" / "site.json", tmp / "content" / "site.json")
        for slug in ("kitchen", "decisions", "home", "hvac"):
            src_dir = ROOT / "content" / "pages" / slug
            if src_dir.is_dir():
                shutil.copytree(src_dir, tmp / "content" / "pages" / slug)
        return tmp

    def test_existing_clean_pages_pass_editorial_preflight(self):
        t0 = time.monotonic()
        issues = fp.check_changed_pages_editorial(str(ROOT), check_all_if_clean=True)
        elapsed = time.monotonic() - t0
        self.assertEqual(issues, [], f"Clean repo pages must pass editorial preflight: {issues}")
        self.assertLess(elapsed, 1.5, f"13-page static editorial check should be fast, took {elapsed:.2f}s")

    def test_changed_checklist_verb_fails_fast_preflight_under_3s(self):
        tmp = self._make_page_tree_fixture()
        ck_path = tmp / "content" / "pages" / "kitchen" / "checklist.json"
        ck_data = json.loads(ck_path.read_text(encoding="utf-8"))
        # Replace verb-bearing step with a noun-only phrase lacking any action/completion verb
        ck_data["steps"][0]["en"] = "East dining wall near the 147 inch refrigerator alcove"
        ck_path.write_text(json.dumps(ck_data, indent=2), encoding="utf-8")

        t0 = time.monotonic()
        proc = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "fast_preflight.py"), "--root", str(tmp), "--pages", "kitchen"],
            capture_output=True,
            text=True,
        )
        elapsed = time.monotonic() - t0
        self.assertNotEqual(proc.returncode, 0, f"Bad checklist verb must fail fast_preflight: {proc.stdout} {proc.stderr}")
        self.assertLess(elapsed, 3.0, f"Bad checklist verb must fail in <3s, took {elapsed:.2f}s")
        self.assertIn("verb", (proc.stderr + proc.stdout).lower())

    def test_backend_clutter_and_trilingual_parity_fail_fast_preflight(self):
        # 1. Backend clutter on non-decisions page fails
        tmp1 = self._make_page_tree_fixture()
        md_path = tmp1 / "content" / "pages" / "kitchen" / "en.md"
        md_path.write_text(md_path.read_text(encoding="utf-8") + "\n\nCollect Brett's cabinet quote on app.todoist.com.\n", encoding="utf-8")
        issues_clutter = fp.check_changed_pages_editorial(str(tmp1), pages=["kitchen"])
        self.assertTrue(any("clutter" in x.lower() for x in issues_clutter), issues_clutter)

        # Decisions page remains exempt from BACKEND_CLUTTER_RE (matches Gate 13)
        dec_md = tmp1 / "content" / "pages" / "decisions" / "en.md"
        if dec_md.is_file():
            dec_md.write_text(dec_md.read_text(encoding="utf-8") + "\n\nNot assigned yet on Todoist board.\n", encoding="utf-8")
            dec_es = tmp1 / "content" / "pages" / "decisions" / "es.md"
            dec_es.write_text(dec_es.read_text(encoding="utf-8") + "\n\nNo asignado todavía.\n", encoding="utf-8")
            issues_dec = fp.check_changed_pages_editorial(str(tmp1), pages=["decisions"])
            self.assertEqual(issues_dec, [], issues_dec)

        # 2. EN/ES/RU parity breaks fail (missing RU Cyrillic in checklist, missing vRu in key-facts, heading mismatch)
        tmp2 = self._make_page_tree_fixture()
        ck_p = tmp2 / "content" / "pages" / "kitchen" / "checklist.json"
        ck = json.loads(ck_p.read_text(encoding="utf-8"))
        ck["steps"][0]["ru"] = "Untranslated Latin text without Cyrillic"
        ck_p.write_text(json.dumps(ck, indent=2), encoding="utf-8")

        kf_p = tmp2 / "content" / "pages" / "kitchen" / "key-facts.json"
        kf = json.loads(kf_p.read_text(encoding="utf-8"))
        kf[0]["vRu"] = ""
        kf_p.write_text(json.dumps(kf, indent=2), encoding="utf-8")

        en_p = tmp2 / "content" / "pages" / "kitchen" / "en.md"
        en_p.write_text(en_p.read_text(encoding="utf-8") + "\n\n## Extra Unmatched English Heading\nDetails.\n", encoding="utf-8")

        issues_parity = fp.check_changed_pages_editorial(str(tmp2), pages=["kitchen"])
        joined = "\n".join(issues_parity).lower()
        self.assertIn("cyrillic", joined)
        self.assertIn("vru", joined)
        self.assertIn("heading", joined)

    def test_wall_and_trim_plans_require_room_and_walls_floors_dual_listing(self):
        tmp = Path(tempfile.mkdtemp(prefix="u4-slice1-dual-trim-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        (tmp / "content" / "pages").mkdir(parents=True)
        shutil.copy2(ROOT / "content" / "site.json", tmp / "content" / "site.json")
        for slug in ("bathroom", "bedroom", "living-dining", "hallway", "kitchen", "laundry", "paint-floors"):
            shutil.copytree(ROOT / "content" / "pages" / slug, tmp / "content" / "pages" / slug)

        # Clean baseline passes dual-listing check
        self.assertEqual(fp.check_wall_trim_dual_listing(str(tmp / "content" / "pages")), [])

        # Case 1: Adding a Bedroom trim plan ONLY to Walls & Floors (paint-floors) fails naming bedroom
        pf_path = tmp / "content" / "pages" / "paint-floors" / "documents.json"
        pf_docs = json.loads(pf_path.read_text(encoding="utf-8"))
        bed_trim_entry = {
            "id": "trim-sheets-bedroom-r3-en",
            "title": "Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf",
            "titleEn": "Bedroom Wall & Trim Plan Sheets (Rev R3 · 12 Pages) · English",
            "titleEs": "Plan de Muros y Molduras de Recámara (Rev R3 · 12 Hojas) · inglés",
            "titleRu": "План стен и молдингов спальни (Rev R3 · 12 стр.) · английский",
            "path": "plans/trim-sheets/bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R3_EN.pdf",
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "pin": True,
        }
        pf_docs.append(bed_trim_entry)
        pf_path.write_text(json.dumps(pf_docs, indent=2), encoding="utf-8")

        issues_missing_room = fp.check_changed_pages_editorial(str(tmp), pages=["paint-floors"])
        self.assertTrue(
            any("trim-sheets-bedroom-r3-en" in x and "content/pages/bedroom/documents.json" in x for x in issues_missing_room),
            issues_missing_room,
        )

        # Case 2: Adding it to bedroom/documents.json satisfies both sides -> 0 issues
        bed_path = tmp / "content" / "pages" / "bedroom" / "documents.json"
        bed_docs = json.loads(bed_path.read_text(encoding="utf-8"))
        bed_docs.append(bed_trim_entry)
        bed_path.write_text(json.dumps(bed_docs, indent=2), encoding="utf-8")
        self.assertEqual(fp.check_changed_pages_editorial(str(tmp), pages=["bedroom", "paint-floors"]), [])

        # Case 3: Removing Bathroom wall-trim plan from Walls & Floors while leaving it in Bathroom fails naming paint-floors
        pf_docs_no_bath = [d for d in json.loads(pf_path.read_text(encoding="utf-8")) if d.get("id") != "bathroom-wall-trim-plan-r3-en"]
        pf_path.write_text(json.dumps(pf_docs_no_bath, indent=2), encoding="utf-8")
        issues_missing_wf = fp.check_changed_pages_editorial(str(tmp), pages=["bathroom"])
        self.assertTrue(
            any("bathroom-wall-trim-plan-r3-en" in x and "paint-floors/documents.json" in x for x in issues_missing_wf),
            issues_missing_wf,
        )

    def test_usability_gate_only_pages_scoping_and_unknown_slug_rejection(self):
        # Unknown slug must fail closed
        with self.assertRaises(ValueError):
            ug.resolve_only_pages_scope(["nonexistent-slug"], ROOT)

        scope_k = ug.resolve_only_pages_scope(["kitchen"], ROOT)
        self.assertEqual(scope_k["wiki_keys"], ["kitchen"])
        self.assertEqual(scope_k["plan_ids"], [])
        self.assertEqual([t[0] for t in scope_k["baseline_targets"]], ["kitchen"])

        scope_mix = ug.resolve_only_pages_scope(["kitchen, bathroom-tile"], ROOT)
        self.assertEqual(scope_mix["wiki_keys"], ["kitchen"])
        self.assertEqual(scope_mix["plan_ids"], ["bathroom-tile"])
        self.assertEqual([t[0] for t in scope_mix["baseline_targets"]], ["kitchen", "bathroom-tile"])

    def test_usability_gate_only_pages_kitchen_finishes_under_30s(self):
        py = _find_playwright_python()
        with tempfile.TemporaryDirectory(prefix="u4-ug-only-kitchen-") as tmpd:
            rep = os.path.join(tmpd, "report.html")
            t0 = time.monotonic()
            proc = subprocess.run(
                [py, str(ROOT / "tools" / "usability_gate.py"), "--only-pages", "kitchen", "--report", rep, "--json"],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
            )
            elapsed = time.monotonic() - t0
            self.assertEqual(proc.returncode, 0, f"usability_gate --only-pages kitchen failed:\n{proc.stdout}\n{proc.stderr}")
            self.assertLess(elapsed, 30.0, f"--only-pages kitchen must finish in <30s, took {elapsed:.2f}s")
            data = json.loads(proc.stdout)
            self.assertEqual(data["overall"], "PASS")
            self.assertEqual(data["passed"], 13)
            self.assertEqual(data.get("only_pages"), ["kitchen"])
            rep_txt = Path(rep).read_text(encoding="utf-8")
            self.assertIn("kitchen-desktop-en-light", rep_txt)
            self.assertNotIn("bathroom-tile-desktop-en-light", rep_txt)
            self.assertNotIn("kitchen-electrical-desktop-en-light", rep_txt)

    def test_pre_push_gate_tree_receipt_skips_duplicate_and_1byte_invalidates(self):
        tmp = Path(tempfile.mkdtemp(prefix="u4-ppg-receipt-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))
        subprocess.run(["git", "init", "-q"], cwd=str(tmp), check=True)
        subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=str(tmp), check=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=str(tmp), check=True)

        f1 = tmp / "tracked.txt"
        f1.write_bytes(b"hello world\n")
        (tmp / ".gitignore").write_text("ignored.tmp\n", encoding="utf-8")
        subprocess.run(["git", "add", ".gitignore", "tracked.txt"], cwd=str(tmp), check=True)
        subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=str(tmp), check=True)

        d0 = ppg.compute_exact_tree_digest(str(tmp))
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d0))

        # Write pass receipt -> working tree stays clean (stored in .git/) and unchanged tree matches!
        rec_path = ppg.write_pass_receipt(str(tmp), d0, ttl_seconds=600)
        self.assertTrue(os.path.isfile(rec_path))
        st_clean = subprocess.run(["git", "status", "--porcelain"], cwd=str(tmp), capture_output=True, text=True, check=True)
        self.assertEqual(st_clean.stdout.strip(), "", "Pass receipt must live in .git/ and not dirty working tree")

        d_same = ppg.compute_exact_tree_digest(str(tmp))
        self.assertEqual(d0, d_same)
        valid = ppg.load_valid_pass_receipt(str(tmp), d_same)
        self.assertIsNotNone(valid)

        # Ignored file should NOT invalidate git tree digest
        (tmp / "ignored.tmp").write_bytes(b"x")
        self.assertEqual(ppg.compute_exact_tree_digest(str(tmp)), d0)

        # 1-byte change to tracked unstaged file MUST invalidate the receipt!
        f1.write_bytes(b"hello world!\n")  # +1 byte ('!')
        d_1byte_unstaged = ppg.compute_exact_tree_digest(str(tmp))
        self.assertNotEqual(d_1byte_unstaged, d0)
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d_1byte_unstaged))

        # Restore exact bytes -> digest matches d0 again
        f1.write_bytes(b"hello world\n")
        self.assertEqual(ppg.compute_exact_tree_digest(str(tmp)), d0)
        self.assertIsNotNone(ppg.load_valid_pass_receipt(str(tmp), d0))

        # 1-byte untracked non-ignored file MUST invalidate the receipt!
        u1 = tmp / "untracked.txt"
        u1.write_bytes(b"a")
        d_untracked = ppg.compute_exact_tree_digest(str(tmp))
        self.assertNotEqual(d_untracked, d0)
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d_untracked))
        u1.unlink()

        # 1-byte staged change committed as new HEAD MUST invalidate the old receipt!
        f1.write_bytes(b"hello world.\n")  # 1 byte changed ('\n' vs '.\n')
        subprocess.run(["git", "add", "tracked.txt"], cwd=str(tmp), check=True)
        d_staged = ppg.compute_exact_tree_digest(str(tmp))
        self.assertNotEqual(d_staged, d0)
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d_staged))

        # Expired receipt MUST be rejected
        ppg.write_pass_receipt(str(tmp), d_staged, ttl_seconds=600, now_epoch=time.time() - 601)
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d_staged))

        # Tier-aware pass receipt: Tier 1 receipt records tier=1 and cannot satisfy Tier 3 min_tier
        ppg.write_pass_receipt(str(tmp), d_staged, ttl_seconds=600, tier=1)
        rec_t1 = ppg.load_valid_pass_receipt(str(tmp), d_staged, min_tier=1)
        self.assertIsNotNone(rec_t1)
        self.assertEqual(rec_t1["tier"], 1)
        self.assertIsNone(ppg.load_valid_pass_receipt(str(tmp), d_staged, min_tier=3))

    def test_classify_push_impact_three_tiers_and_fail_closed(self):
        # Tier 1: copy, markdown, docs, manuals metadata, rebuilt index.html -> skips Playwright
        t1 = ppg.classify_push_impact([
            "content/pages/home/en.md",
            "content/pages/home/es.md",
            "content/pages/home/ru.md",
            "index.html",
            "CHANGELOG.md",
            "docs/BACKEND-ARCHITECTURE.md",
            "documents/manuals/UNIT4-OEM-MANUALS-INDEX.json",
            "content/data/unit4-oem-manuals-index.json",
        ])
        self.assertEqual(t1["tier"], 1)
        self.assertEqual(t1["only_pages"], [])
        self.assertEqual(t1["plan_dirs"], [])
        self.assertFalse(t1["run_js_check"])
        self.assertFalse(t1["run_playbooks"])

        # Tier 2: scoped plan + room seed + wiki room copy -> scoped --only-pages
        t2 = ppg.classify_push_impact([
            "plans/murphy-door/index.html",
            "content/data/murphy-door-plan-data.json",
            "content/pages/laundry/en.md",
        ])
        self.assertEqual(t2["tier"], 2)
        self.assertEqual(t2["only_pages"], ["laundry", "murphy-door"])
        self.assertEqual(t2["plan_dirs"], ["plans/murphy-door"])
        self.assertFalse(t2["run_js_check"])
        self.assertFalse(t2["run_playbooks"])
        # Verify every Tier 2 only_pages slug is accepted by usability_gate.resolve_only_pages_scope
        scope_t2 = ug.resolve_only_pages_scope(t2["only_pages"], ROOT)
        self.assertEqual(scope_t2["wiki_keys"], ["laundry"])
        self.assertEqual(scope_t2["plan_ids"], ["murphy-door"])

        # Tier 2 with plan JS file enables JS syntax check
        t2_js = ppg.classify_push_impact([
            "plans/murphy-door/murphy-door-guide.js",
            "content/data/laundry-plan-data.json",
        ])
        self.assertEqual(t2_js["tier"], 2)
        self.assertTrue(t2_js["run_js_check"])

        # Every DATA_SEED_TO_PAGES target must remain valid for usability_gate --only-pages
        for seed_name, slugs in ppg.DATA_SEED_TO_PAGES.items():
            resolved = ug.resolve_only_pages_scope(list(slugs), ROOT)
            self.assertTrue(resolved["active"], seed_name)

        # Tier 3 fail-closed cases
        for case_files in (
            ["src/template.html"],
            ["tools/pre_push_gate.py"],
            ["plans/vendor/u4-plan-nav.js"],
            ["plans/kitchen-hood-exhaust/index.html"],
            ["wiki-images/kitchen-hero.jpg"],
            ["content/packets.json"],
            ["content/data/pdf-files.json"],
            ["content/data/unknown-seed.json"],
            [],
            None,
        ):
            t3 = ppg.classify_push_impact(case_files)
            self.assertEqual(t3["tier"], 3, f"Expected Tier 3 fail-closed for {case_files!r}, got {t3!r}")
            self.assertTrue(t3["run_js_check"])
            self.assertTrue(t3["run_playbooks"])

        # Explicit force_full overrides Tier 1 to Tier 3
        t3_forced = ppg.classify_push_impact(["CHANGELOG.md"], force_full=True)
        self.assertEqual(t3_forced["tier"], 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
