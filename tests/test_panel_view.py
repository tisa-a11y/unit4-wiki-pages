"""Tests for tools/panel_view.py: the one panel schedule and every view drawn from it.

Run from the repo root:  python3 -m pytest tests/test_panel_view.py -q
Without pytest:          python3 tests/test_panel_view.py
"""
import importlib.util, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('panel_view', ROOT / 'tools' / 'panel_view.py')
pv = importlib.util.module_from_spec(spec); spec.loader.exec_module(pv)
DATA = json.loads((ROOT / 'content' / 'data' / 'whole-unit-electrical-master-data.json').read_text(encoding='utf-8'))
ROWS = DATA['subpanel_schedule_20_spaces']


def test_schedule_has_twenty_spaces_fourteen_circuits_six_spares():
    assert [r['space'] for r in ROWS] == list(range(1, 21))
    spares = [r['space'] for r in ROWS if r['status'] == 'SPARE']
    assert spares == [3, 11, 12, 18, 19, 20]
    assert len(ROWS) - len(spares) == 14


def test_rows_10_and_17_are_settled_on_the_owner_row():
    for n in (10, 17):
        row = ROWS[n - 1]
        assert row['status'] == 'SETTLED'
        assert 'RUL-20261206-21' in json.dumps(row)


def test_check_passes_on_the_committed_tree():
    r = subprocess.run([sys.executable, 'tools/panel_view.py', 'check'], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
    assert 'PANEL VIEW CHECK: PASS' in r.stdout


def test_stale_patterns_catch_superseded_claims():
    bad_anywhere = ['#12 SMOKE-LT', 'circuit C07 lands here', 'cable fished directly', '#18 Living room outlets',
                    '17 Dining and 18 Living outlets', 'proposed #17', '#17 Dining (proposed)', 'Two circuits recommended']
    for text in bad_anywhere:
        assert any(re.search(p, text) for p, _ in pv.STALE_ANYWHERE), text
    bad_in_plans = ['D004', 'blue ENT', 'empty ENT', 'recommended, not yet accepted', 'one circuit or two',
                    'Under-Cabinet LEDs', '3-gang', 'three switched cables', '#14 Laundry 20A duplex at 38" AFF',
                    '#3 West kitchen counter', '#12 Smoke and CO alarms', 'JB-SMOKE-LT']
    for text in bad_in_plans:
        assert any(re.search(p, text) for p, _ in pv.STALE_IN_PLANS), text


def test_accepted_wording_is_not_flagged():
    ok = ['No under-cabinet lighting [RUL-20261206-25]', 'Space 17 · settled', 'Spares 3, 11, 12, 18, 19, 20: no cable',
          '#14 WashTower duplex at 18" AFF all the way in the back [RUL-20261207-08]']
    for text in ok:
        cleaned = pv.NEG_OK.sub('', text)
        assert not any(re.search(p, cleaned) for p, _ in pv.STALE_ANYWHERE + pv.STALE_IN_PLANS), text


if __name__ == '__main__':
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith('test_') and callable(fn):
            try:
                fn(); print('ok  ', name)
            except AssertionError as e:
                fails += 1; print('FAIL', name, str(e)[:300])
    sys.exit(1 if fails else 0)
