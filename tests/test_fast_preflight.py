import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_interactive_plan_completeness as cipc
import fast_preflight as fp


class FastPreflightGuardTests(unittest.TestCase):
    def test_garbled_scrub_regex_catches_goodhart_prose(self):
        for bad in (
            "completed scheduled date per scheduled date day debrief & crew Speer Todoist completion",
            "Tub leak-tested by Tisa and crew Speer",
            "ANTES de que assigned installercoloquen azulejo 3x6",
            "count cartons before assigned installerstart tile phase",
            "moved from scheduled date to **scheduled window**",
        ):
            self.assertIsNotNone(cipc.GARBLED_SCRUB_RE.search(bad), bad)

    def test_clean_human_prose_passes_garbled_scrub_regex(self):
        for clean in (
            "Finish bathroom window sill and casing framing before adjacent board (completed in field debrief).",
            "ANTES de colocar azulejo 3x6 en zonas humedas.",
            "Count cartons before assigned installer starts tile phase.",
        ):
            self.assertIsNone(cipc.GARBLED_SCRUB_RE.search(clean), clean)

    def test_broken_markdown_brief_link_detected(self):
        bad_md = "- **General:** Review of [builder brief](https://drive.google.com/fi\n"
        self.assertEqual(len(fp.check_markdown_brief_links(bad_md)), 1)
        cutoff_md = "- **General:** **Briefs reviewed; release not verified.** This is a review of the\n"
        self.assertEqual(len(fp.check_markdown_brief_links(cutoff_md)), 1)
        good_md = "- **General:** Review of [builder brief](https://drive.google.com/file/d/abc/view)\n"
        self.assertEqual(fp.check_markdown_brief_links(good_md), [])


if __name__ == "__main__":
    unittest.main()
