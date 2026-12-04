"""Scope of the crew/date rule in check_interactive_plan_completeness.

Root R2 context-fidelity contract (928e9d79) and Home PR11 code review R1, F1: the rule is bound to schema and
surface roles. Recorded facts, negative crew decisions, measurement sources and issue stamps stay; an authored
assignment or schedule is flagged wherever it sits in an assignment field or an authored action record, including
after an "Updated plan:" prefix. Plan text outside those roles is reported as not machine-classified.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_interactive_plan_completeness as cipc

FACT = "Drywall delivered Tuesday, Dec 1; Ervin & Joel are NOT doing bathroom tile."


def _seed_report(extra):
    seed = {"base_rev": "rev-test", "active_holds": ["Close no walls until rough-in checks are recorded."],
            "site_state": {"active_holds": [FACT]}, "status_sync": {"note": "Reported Tue, Dec 1 by Ervin."}}
    seed.update(extra)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "x-plan-data.json"
        p.write_text(json.dumps(seed), encoding="utf-8")
        return cipc.validate_plan_bundle(seed_json=p, forbid_crew_and_dates=True)


def _crew_date(errors):
    return [e for e in errors if "crew name" in e or "shift date" in e or "weekday" in e]


def _plan_errors(text, label="plan.html"):
    errs = []
    cipc._scan_text_hygiene(text, "", label, errs, forbid_crew_and_dates=True, is_plan_dir_file=True)
    return _crew_date(errs)


class SeedCrewDateScopeTests(unittest.TestCase):
    def test_recorded_fact_negative_decision_and_measurement_source_stay(self):
        rep = _seed_report({
            "active_holds": [FACT],
            "measurements": [{"value_in": 82, "source": {"who": "Ervin", "date": "Tue, Dec 1"}}],
            "room_model": {"decisions": {"sink": {"date": "2026-11-24", "note": FACT}}},
        })
        self.assertEqual([], _crew_date(rep["errors"]))

    def test_authored_action_text_is_flagged_with_and_without_updated_prefix(self):
        for text in ("Ervin hangs board Tuesday, Dec 1", "Updated plan: Ervin hangs board Tuesday, Dec 1"):
            errs = _crew_date(_seed_report({"cold_start_playbook": {"steps": [{"text": text}]}})["errors"])
            self.assertTrue(any("cold_start_playbook.steps[0].text" in e and "Ervin" in e for e in errs), (text, errs))
            self.assertTrue(any("cold_start_playbook.steps[0].text" in e and "Tuesday, Dec 1" in e for e in errs), (text, errs))

    def test_explicit_owner_and_scheduled_date_are_flagged(self):
        errs = _crew_date(_seed_report({"cold_start_playbook": {"steps": [
            {"owner": "Ervin", "actions": ["Hang board"]}, {"scheduled_date": "2026-12-01", "actions": ["Tile"]}]}})["errors"])
        self.assertTrue(any("steps[0].owner" in e and "Ervin" in e for e in errs), errs)
        self.assertTrue(any("steps[1].scheduled_date" in e and "2026-12-01" in e for e in errs), errs)

    def test_fact_in_step_guard_or_hold_stays_while_instruction_is_checked(self):
        rep = _seed_report({"cold_start_playbook": {"steps": [
            {"actions": ["Measure wall."], "guard": FACT, "active_holds": [FACT], "check": FACT}]},
            "steps_8_phase": [{"steps_en": ["Hang board"], "active_blocker": FACT}]})
        self.assertEqual([], _crew_date(rep["errors"]))
        errs = _crew_date(_seed_report({"cold_start_playbook": {"steps": [
            {"actions": ["Ervin hangs board Tuesday, Dec 1."], "guard": FACT}]}})["errors"])
        self.assertTrue(any("steps[0].actions[0]" in e and "Ervin" in e for e in errs), errs)
        self.assertFalse(any(".guard" in e for e in errs), errs)

    def test_action_record_provenance_stays(self):
        rep = _seed_report({"steps_8_phase": [{"steps_en": ["Hang board"], "source": {"who": "Ervin", "date": "Tue, Dec 1"}}]})
        self.assertEqual([], _crew_date(rep["errors"]))

    def test_report_states_bounded_coverage(self):
        self.assertTrue(any("seed JSON" in c and "not machine-classified" in c for c in _seed_report({})["coverage"]))


class PlanFileCrewDateScopeTests(unittest.TestCase):
    def test_recorded_fact_outside_action_roles_is_not_treated_as_assignment(self):
        self.assertEqual([], _plan_errors(f"const note = \"{FACT}\"; // Issued Tue, Dec 1 · Rev R4", label="plan.js"))

    def test_crew_slot_schedule_flagged_with_and_without_updated_prefix(self):
        for text in ("Hang drywall Tue, Dec 1 after lunch", "Updated plan: Hang drywall Tue, Dec 1 after lunch"):
            errs = _plan_errors(f'<li data-crew-slot="actions">{text}</li>')
            self.assertTrue(any("shift date 'Tue, Dec 1'" in e for e in errs), (text, errs))

    def test_fact_in_guard_slot_stays(self):
        self.assertEqual([], _plan_errors(f'<div data-crew-slot="guard">{FACT}</div>'))

    def test_nested_actions_slot_is_read_to_its_matching_close(self):
        errs = _plan_errors('<div data-crew-slot="actions"><div>Measure wall.</div>'
                            '<div>Ervin hangs board Tuesday, Dec 1.</div></div>'
                            '<div data-crew-slot="guard"><div>x</div><p>' + FACT + '</p></div>')
        self.assertTrue(any("crew name 'Ervin'" in e for e in errs), errs)
        self.assertTrue(any("shift date 'Tuesday, Dec 1'" in e for e in errs), errs)
        self.assertEqual(3, len(errs), errs)  # crew, date, weekday from the actions slot only

    def test_explicit_assignment_and_schedule_properties_flagged(self):
        errs = _plan_errors('const step = { owner: "Ervin", scheduled_date: "2026-12-01" };', label="plan.js")
        self.assertTrue(any("crew name 'Ervin'" in e for e in errs), errs)
        self.assertTrue(any("'2026-12-01'" in e for e in errs), errs)

    def test_plan_report_states_bounded_coverage(self):
        with tempfile.TemporaryDirectory() as d:
            rep = cipc.validate_plan_bundle(plan_dir=Path(d), forbid_crew_and_dates=True)
        self.assertTrue(any("not machine-classified" in c for c in rep["coverage"]), rep["coverage"])


if __name__ == "__main__":
    unittest.main()
