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

    def test_ks4_live_refresh_applies_changed_measurements_to_rendered_view(self):
        """K-S4 printed guide refresh contract (F-14; PRODUCT-FEATURES-AND-CONTRACTS.md plan-refresh paragraph).

        A refresh applies one whole K-S4 plan-data revision to facts, drawing, teaching text and holds, or
        keeps the last accepted revision and says it is not refreshed. A null fact prints "measure on site"
        and is not rejected. Run-against-wall and hood clearance are recomputed conclusions and print as
        failing when they fail. The hidden ks4-renderer.js not following a refresh is a recorded gap
        (F-14 known limits), so it is not asserted here; its own input validation still is.
        """
        import json as _json
        import os as _os
        import subprocess as _sp
        node_bin = "/opt/homebrew/bin/node" if _os.path.exists("/opt/homebrew/bin/node") else "node"
        harness = r"""
const fs = require('fs');
const els = {};
function makeEl(id) {
  return {
    id, innerHTML: '', textContent: '', hidden: false, value: '68', checked: true, options: [], children: [], style: {}, dataset: {},
    classList: { add(){}, remove(){}, toggle(){}, contains(){ return false; } },
    setAttribute(){}, removeAttribute(){}, getAttribute(){ return null; },
    addEventListener(){}, removeEventListener(){},
    appendChild(){}, replaceChildren(){}, remove(){},
    insertAdjacentHTML(pos, html){ this.injectedHtml = html; },
    getContext(){ return { clearRect(){}, beginPath(){}, moveTo(){}, lineTo(){}, stroke(){} }; },
    querySelector(){ return null; }, querySelectorAll(){ return []; },
    getBoundingClientRect(){ return { width: 380, height: 310 }; }
  };
}
// blueprint-sheet-shell starts hidden in default 5-step guide mode
['u4hTopbar','u4gToolBar','u4gHoldStrip','u4PlanFacts','u4gBody','u4gToast','dragGhost','u4-5step-app','blueprint-sheet-shell','exportPdfBtn','hoodRange','ks4HoodDragHandle','ks4Svg','ks4SvgWrap','ks4-svg','ks4-sketch-canvas'].forEach(id => els[id] = makeEl(id));
els['blueprint-sheet-shell'].hidden = true;
let capturedInit = null;
global.window = {
  location: { search: '?standalone=1&lang=en', hash: '', pathname: '/plans/kitchen-west-ks4/index.html', href: 'http://localhost/plans/kitchen-west-ks4/index.html' },
  localStorage: { getItem(){ return null; }, setItem(){}, removeItem(){} },
  addEventListener(){}, removeEventListener(){}, scrollTo(){},
  fetch: async () => ({ ok: false }),
  U4PlanNav: { init(cfg){ capturedInit = cfg; }, getLang(){ return 'en'; }, getTheme(){ return 'light'; } }
};
global.fetch = global.window.fetch;
global.document = {
  documentElement: makeEl('html'), body: makeEl('body'),
  createElement(tag){ return makeEl(tag); },
  createElementNS(ns, tag){ return makeEl(tag); },
  addEventListener(){}, removeEventListener(){},
  getElementById(id){ if (!els[id]) els[id] = makeEl(id); return els[id]; },
  querySelector(){ return null; }, querySelectorAll(){ return []; }
};
global.navigator = { language: 'en-US' };
global.requestAnimationFrame = () => {};
global.URLSearchParams = URLSearchParams;
eval(fs.readFileSync(__REN__, 'utf8'));
eval(fs.readFileSync(__GUIDE__, 'utf8'));

// The bundled plan data is the base revision; each case overrides only the facts it changes.
const SEED = JSON.parse(fs.readFileSync(__SEED__, 'utf8'));
function rev(baseRev, dims, appliances) {
  const d = JSON.parse(JSON.stringify(SEED));
  Object.entries(dims || {}).forEach(([k, v]) => { d.dimensions[k] = Object.assign({}, d.dimensions[k], { value: v }); });
  Object.entries(appliances || {}).forEach(([a, o]) => Object.assign(d.appliances[a], o));
  return { ok: true, source: 'live-8444', meta: { baseRev }, data: d };
}
// Printed text as the crew reads it (fact values are wrapped in data-u4-fact spans).
const plain = (h) => String(h || '').replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/\s+/g, ' ');
const raw = (h) => String(h || '').replace(/&quot;/g, '"');
// The fact strip lives in its own "Plan measurements" panel (#u4PlanFacts); the hold bar keeps only the hold.
const strip = () => els['u4PlanFacts'].innerHTML || '';
const holdBar = () => els['u4gHoldStrip'].innerHTML || '';
const summary = (h) => plain((String(h).match(/<summary>([\s\S]*?)<\/summary>/) || [])[1]).trim();
const body = () => els['u4gBody'].innerHTML;
function step(id) { window.U4GUIDE.openStep(id); return body(); }
const r = {};

// 1. A valid whole revision (wall 68, ceiling 120, counter 40, hood 70, t = 1/2, run 24 + 30 + 12)
const beforeHtml = body();
r.okRes = capturedInit.onRefresh(rev('rev-test-002', {
  wall_width_in: 68.0, ceiling_height_in: 120.0, counter_height_in: 40.0, hood_bottom_aff_in: 70.0,
  floor_buildup_t_in: 0.5, left_base_cab_in: 24.0, range_opening_in: 30.0, right_base_cab_in: 12.0
}));
const s1 = body(), s2 = step('hood-s1'), s3 = step('hood-s2'), s4 = step('range-gas'), s5 = step('tile-plan');
step('ks4-live');
const okStrip = strip();
const okState = window.U4GUIDE.getState();
r.changed = beforeHtml !== s1;
r.okStripFacts = plain(okStrip).includes('Plan data: rev-test-002') && plain(okStrip).includes('Wall: 68"') && plain(okStrip).includes('Ceiling: 120"') && plain(okStrip).includes('Counter: 40"') && plain(okStrip).includes('Run: 24" + 30" + 12"') && plain(okStrip).includes('Hood bottom: 70" AFF');
r.okStripHolds = (okStrip.match(/data-u4-hold=/g) || []).length === SEED.active_holds.length && !okStrip.includes('data-u4-stale');
r.okPanelPlacement = okStrip.includes('data-u4-facts="kitchen-west-ks4"') && summary(okStrip) === 'Plan measurements and active holds (' + SEED.active_holds.length + ')' && plain(okStrip).includes('Plan data: rev-test-002')
  && !holdBar().includes('data-u4-facts') && !holdBar().includes('data-u4-hold') && plain(holdBar()).includes('MOCKUP & PLANNING ONLY');
r.okRunFits = okStrip.includes('data-u4-derived="run_fit" data-u4-state="fits"') && plain(okStrip).includes('Run fits the wall · 2" scribe');
r.okState = okState.wallWidthIn === 68 && okState.floorT === 0.5 && okState.leftCabIn === 24 && okState.rightCabIn === 12;
r.has68WidthSvg = s1.includes('width="146.2"');
r.hasLeft24Rect = s1.includes('width="51.6"');
r.hasRight12Rect = s1.includes('width="25.8"');
r.hasLeft24Label = raw(s1).includes('>24"<');
r.hasRight12Label = raw(s1).includes('>12"<');
r.hasNoStale18Label = !raw(s1).includes('>18"<');
r.has120CeilAnd39Center = plain(s1).includes('CEILING 120" (120-1/2" subfloor) · CENTER = 39" FROM SOUTH');
r.hasShiftedCenterline = s1.includes('<line x1="200.8" y1=');
r.hasUpperBlock1145To120 = plain(s1).includes('114-1/2"–120" · 1 bay');
r.has40CounterAnd30Clear = plain(s1).includes('40" counter') && plain(s1).includes('30" clear');
r.hasClearancePass = s1.includes('data-u4-derived="hood_clearance" data-u4-state="pass"');
r.hasDynamic70HoodCrewMark = plain(s1).includes('Mark 70" AFF hood base (70-1/2" off bare subfloor with +1/2" floor allowance).') && !plain(s1).includes('67"–68"');
r.has70Hood = raw(s1).includes('>70"<');
r.hasStep2Center39And114 = plain(s2).includes('CENTERLINE = 39"') && plain(s2).includes('114-1/2"–120"');
r.hasStep3Center39And120 = plain(s3).includes('(Center = 39")') && plain(s3).includes('CEILING 120"') && plain(s3).includes('36-3/4"') && plain(s3).includes('41-1/4"') && plain(s3).includes('84"–87" AFF (84-1/2"–87-1/2" subfloor)');
r.hasStep4Edges24And54 = plain(s4).includes('Left edge (24")') && plain(s4).includes('Center (39")') && plain(s4).includes('Right edge (54")') && !plain(s4).includes('Left edge (18")') && !plain(s4).includes('Right edge (48")');
r.hasStep5AreaAnd40Ctr = plain(s5).includes('37.8 sq ft') && plain(s5).includes('68" × 80"') && plain(s5).includes('FLAT 40" COUNTER') && plain(s5).includes('48" AFF (48-1/2" subfloor)') && s5.includes('cy="211.2"') && s5.includes('y1="232"');

// 2. Inputs that are not a whole K-S4 revision are rejected; the last accepted revision stays and says so
r.emptyRes = capturedInit.onRefresh({});
r.nullRes = capturedInit.onRefresh(null);
r.metaOnlyRes = capturedInit.onRefresh({ ok: true, meta: { baseRev: 'rev-meta-only' }, data: { base_rev: 'rev-meta-only' } });
r.emptyDimsRes = capturedInit.onRefresh({ data: { dimensions: {} } });
r.unknownDimRes = capturedInit.onRefresh({ data: { dimensions: { unknown_foo_in: { value: 42 } } } });
r.partialDimsRes = capturedInit.onRefresh({ data: { dimensions: { left_chase_width_in: { value: 8 } } } });
r.nonNumericFactRes = capturedInit.onRefresh(rev('rev-bad-wall', { wall_width_in: 'abc', left_base_cab_in: 30.0 }));
const rejState = window.U4GUIDE.getState();
const rejStrip = strip();
r.rejectKeepsLastAccepted = rejState.wallWidthIn === 68 && rejState.leftCabIn === 24 && rejState.floorT === 0.5;
r.rejectSaysNotRefreshed = rejStrip.includes('data-u4-stale="1"') && plain(rejStrip).includes('Not refreshed:') && plain(rejStrip).includes('showing rev-test-002') && plain(rejStrip).includes('Wall: 68"') && summary(rejStrip) === 'Plan measurements and active holds (' + SEED.active_holds.length + ') · Not refreshed';
r.renEmptyDims = window.U4PLAN.applyLiveData({ dimensions: {} });
r.renUnknownDim = window.U4PLAN.applyLiveData({ dimensions: { unknown_foo_in: { value: 42 } } });
r.renInvalidDim = window.U4PLAN.applyLiveData({ dimensions: { floor_buildup_t_in: { value: null }, wall_width_in: { value: '' } } });

// 3. A null fact is accepted and printed "measure on site", never a default
r.nullFloorRes = capturedInit.onRefresh(rev('rev-null-floor', { floor_buildup_t_in: null }));
const nullStrip = strip();
r.nullFloorPrintsMeasureOnSite = plain(nullStrip).includes('Floor buildup t: measure on site') && nullStrip.includes('data-u4-fact="floor_t" data-u4-unresolved="1"') && window.U4GUIDE.getState().floorUndecided === true;

// 4. A run longer than the wall is accepted and prints as failing
r.overwideRes = capturedInit.onRefresh(rev('rev-overwide', { left_base_cab_in: 30.0, range_opening_in: 30.0, right_base_cab_in: 30.0 }));
const overStrip = strip(), overS1 = body();
r.overwidePrintsFailing = overStrip.includes('data-u4-derived="run_fit" data-u4-state="over"') && plain(overStrip).includes('Run is 23-3/4" longer than the wall: re-plan before ordering') && overS1.includes('data-u4-state="over"') && overS1.includes('status-strip fail');

// 5. Hood clearance outside the maker's 30"–36" limits is accepted and prints as failing
r.lowHoodRes = capturedInit.onRefresh(rev('rev-low-hood', { hood_bottom_aff_in: 64.0 }));
const lowS1 = body();
r.lowHoodPrintsTooLow = lowS1.includes('data-u4-derived="hood_clearance" data-u4-state="low"') && plain(lowS1).includes('TOO LOW · 28" above range');
r.highHoodRes = capturedInit.onRefresh(rev('rev-high-hood', { hood_bottom_aff_in: 74.0 }));
const highS1 = body();
r.highHoodPrintsTooHigh = highS1.includes('data-u4-derived="hood_clearance" data-u4-state="high"') && plain(highS1).includes('TOO HIGH · 38" above range');

// 6. 18"/36"/18" run on 72" wall with the bundled 29-7/8" hood keeps the 30" hood in Step 2 geometry (126px) & label
r.run36Res = capturedInit.onRefresh(rev('rev-run36', { wall_width_in: 72.0, left_base_cab_in: 18.0, range_opening_in: 36.0, right_base_cab_in: 18.0 }));
const s2Run36 = step('hood-s1');
r.run36Keeps30HoodParity = s2Run36.includes('x="127"') && s2Run36.includes('width="126"') && plain(s2Run36).includes('30" hood width') && !plain(s2Run36).includes('36" hood width');

// 7. A 36" hood width updates Step 1, Step 2 (151.2px at 4.2 px/in + '36" hood width') and Step 3
r.hood36Res = capturedInit.onRefresh(rev('rev-hood36', { wall_width_in: 72.0, left_base_cab_in: 18.0, range_opening_in: 36.0, right_base_cab_in: 18.0 }, { hood: { width_in: 36.0 } }));
const s1Hood36 = step('ks4-live'), s2Hood36 = step('hood-s1'), s3Hood36 = step('hood-s2');
step('ks4-live');
r.hood36UpdatesGuideGeometryAndLabels = plain(s1Hood36).includes('ZEPHYR 36"') && s2Hood36.includes('x="114.4"') && s2Hood36.includes('width="151.2"') && plain(s2Hood36).includes('36" hood width') && plain(s3Hood36).includes('ZEPHYR 36" HOOD');

// 8. Another hood model is printed as not reconciled
r.otherModelRes = capturedInit.onRefresh(rev('rev-other-hood', {}, { hood: { model: 'Other Hood X30' } }));
r.otherModelNotReconciled = plain(strip()).includes('the plan data now names Other Hood X30: not reconciled') && summary(strip()) === 'Plan measurements and active holds (' + SEED.active_holds.length + ') · models not reconciled';

// 9. 15/16" fractions (66.9375, 37.9375) never emit 'undefined'
r.frac16Res = capturedInit.onRefresh(rev('rev-frac16', { hood_bottom_aff_in: 66.9375, left_base_cab_in: 18.0, range_opening_in: 30.0, right_base_cab_in: 18.0 }));
const s1Frac = step('ks4-live'), s2Frac = step('hood-s1');
step('ks4-live');
r.frac16CleanNoUndefined = plain(s1Frac).includes('66-15/16"') && plain(s2Frac).includes('37-15/16"') && !s1Frac.includes('undefined') && !s2Frac.includes('undefined') && !strip().includes('undefined');

console.log(JSON.stringify(r));
"""
        harness = (harness
                   .replace("__REN__", _json.dumps(str(ROOT / "plans" / "kitchen-west-ks4" / "ks4-renderer.js")))
                   .replace("__GUIDE__", _json.dumps(str(ROOT / "plans" / "kitchen-west-ks4" / "ks4-5step-guide.js")))
                   .replace("__SEED__", _json.dumps(str(ROOT / "content" / "data" / "kitchen-west-ks4-plan-data.json"))))
        proc = _sp.run([node_bin, "-"], input=harness, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr[-3000:])
        res = _json.loads(proc.stdout.strip().splitlines()[-1])
        for rej_key in ("emptyRes", "nullRes", "metaOnlyRes", "emptyDimsRes", "unknownDimRes", "partialDimsRes", "nonNumericFactRes", "renEmptyDims", "renUnknownDim", "renInvalidDim"):
            self.assertFalse(res[rej_key], f"{rej_key} should be False: {res}")
        for acc_key in ("okRes", "nullFloorRes", "overwideRes", "lowHoodRes", "highHoodRes", "run36Res", "hood36Res", "otherModelRes", "frac16Res"):
            self.assertTrue(res[acc_key], f"{acc_key} should be True: {res}")
        for pos_key in ("changed", "okStripFacts", "okStripHolds", "okPanelPlacement", "okRunFits", "okState",
                        "has68WidthSvg", "hasLeft24Rect", "hasRight12Rect", "hasLeft24Label", "hasRight12Label", "hasNoStale18Label",
                        "has120CeilAnd39Center", "hasShiftedCenterline", "hasUpperBlock1145To120", "has40CounterAnd30Clear", "hasClearancePass",
                        "hasDynamic70HoodCrewMark", "has70Hood", "hasStep2Center39And114", "hasStep3Center39And120", "hasStep4Edges24And54",
                        "hasStep5AreaAnd40Ctr", "rejectKeepsLastAccepted", "rejectSaysNotRefreshed", "nullFloorPrintsMeasureOnSite",
                        "overwidePrintsFailing", "lowHoodPrintsTooLow", "highHoodPrintsTooHigh", "run36Keeps30HoodParity",
                        "hood36UpdatesGuideGeometryAndLabels", "otherModelNotReconciled", "frac16CleanNoUndefined"):
            self.assertTrue(res[pos_key], f"{pos_key} should be True: {res}")

    def test_pre_push_gate_is_pure_delete_push(self):
        import pre_push_gate as ppg
        zero = "0" * 40
        sha_a = "32a8242d8dbfce607867ba1c735f5176e0c2a04c"
        sha_b = "a878e61e2629ef9be9e857a0983b1c0e88865f44"
        # Empty stdin (manual CLI run `python3 tools/pre_push_gate.py`) MUST run all gates (False)
        self.assertFalse(ppg.is_pure_delete_push(""))
        self.assertFalse(ppg.is_pure_delete_push("   \n  "))
        # Normal push MUST run all gates (False)
        self.assertFalse(ppg.is_pure_delete_push(f"refs/heads/main {sha_a} refs/heads/main {sha_b}\n"))
        # Mixed push + delete MUST run all gates (False)
        self.assertFalse(
            ppg.is_pure_delete_push(
                f"(delete) {zero} refs/heads/old-branch {sha_b}\n"
                f"refs/heads/main {sha_a} refs/heads/main {sha_b}\n"
            )
        )
        # Malformed line MUST fail closed and run all gates (False)
        self.assertFalse(ppg.is_pure_delete_push("unexpected-line-without-four-columns\n"))
        # Four-column malformed / non-(delete) / non-refs / all-zero remote_oid / non-hex remote_oid MUST return False (Codex R1 Finding 6)
        self.assertFalse(ppg.is_pure_delete_push(f"nonsense {zero} nonsense nonsense\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"refs/heads/main {zero} refs/heads/main {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} badref {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/old {zero}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/old {'g' * 40}\n"))
        # Invalid remote-ref components (.hidden, intermediate .lock, ..) MUST fail closed -> False (Codex R2 Finding 3)
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/.hidden {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/.hidden/branch {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/x.lock/branch {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/foo..bar {sha_b}\n"))
        self.assertFalse(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/foo.lock {sha_b}\n"))
        # Pure remote ref deletion(s) (`(delete) <40|64 zeros> refs/... <hex_oid>`) skips redundant 90s suite (True)
        self.assertTrue(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/xbp-temp {sha_b}\n"))
        self.assertTrue(ppg.is_pure_delete_push(f"(delete) {zero} refs/heads/v1.0-old {sha_b}\n"))
        self.assertTrue(ppg.is_pure_delete_push(f"(delete) {'0' * 64} refs/heads/xbp-sha256 {'f' * 64}\n"))
        self.assertTrue(
            ppg.is_pure_delete_push(
                f"(delete) {zero} refs/heads/xbp-temp-1 {sha_a}\n"
                f"(delete) {zero} refs/tags/v0-old {sha_b}\n"
            )
        )


if __name__ == "__main__":
    unittest.main()
