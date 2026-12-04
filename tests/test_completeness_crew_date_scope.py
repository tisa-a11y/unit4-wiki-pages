"""Scope of the crew/date rule in check_interactive_plan_completeness (root R2 context fidelity, 928e9d79).

Source-attributed facts (a recorded date, a negative crew decision), holds and issue/provenance stamps stay;
a crew name or shift date the plan authors as an assignment or schedule is flagged.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_interactive_plan_completeness as cipc


def _seed(extra):
    base = {
        "base_rev": "rev-test",
        "active_holds": ["Close no walls until rough-in checks are recorded."],
        "site_state": {"active_holds": ["Drywall delivered Tue, Dec 1; Ervin & Joel are NOT doing bathroom tile."]},
        "status_sync": {"note": "Reported Tue, Dec 1 by John."},
    }
    base.update(extra)
    return base


def _errors(seed):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "x-plan-data.json"
        p.write_text(json.dumps(seed), encoding="utf-8")
        rep = cipc.validate_plan_bundle(seed_json=p, forbid_crew_and_dates=True)
    return [e for e in rep["errors"] if "crew name" in e or "shift date" in e]


class CrewDateScopeTests(unittest.TestCase):
    def test_attributed_dates_negative_decisions_and_derived_copies_stay(self):
        seed = _seed({"active_holds": [
            "Bathroom tile installer open; Ervin & Joel are NOT doing bathroom tile (Tisa & John).",
            "Delivery of the 43-sheet order verified (Tisa, Dec 4; delivered Tue, Dec 1).",
        ]})
        self.assertEqual([], _errors(seed))

    def test_authored_assignment_and_schedule_fields_are_flagged(self):
        seed = _seed({"cold_start_playbook": {"steps": [{"owner": "Ervin", "text": "Hang board"},
                                                         {"scheduled_date": "Tue, Dec 1", "text": "Tile"}]}})
        errs = _errors(seed)
        self.assertTrue(any("owner" in e and "Ervin" in e for e in errs), errs)
        self.assertTrue(any("scheduled_date" in e for e in errs), errs)

    def test_plan_file_issue_stamp_passes_but_authored_shift_date_fails(self):
        stamp = []
        cipc._scan_text_hygiene("Issued Tue, Dec 1 · Rev R4", "", "plan.js", stamp,
                                forbid_crew_and_dates=True, is_plan_dir_file=True)
        self.assertFalse(any("shift date" in e or "weekday" in e for e in stamp), stamp)
        authored = []
        cipc._scan_text_hygiene("Hang drywall Tue, Dec 1 after lunch", "", "plan.js", authored,
                                forbid_crew_and_dates=True, is_plan_dir_file=True)
        self.assertTrue(any("shift date" in e for e in authored), authored)


if __name__ == "__main__":
    unittest.main()
