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
        import json as _json
        import os as _os
        import subprocess as _sp
        node_bin = "/opt/homebrew/bin/node" if _os.path.exists("/opt/homebrew/bin/node") else "node"
        ks4_ren_path = str(ROOT / "plans" / "kitchen-west-ks4" / "ks4-renderer.js")
        ks4_guide_path = str(ROOT / "plans" / "kitchen-west-ks4" / "ks4-5step-guide.js")
        harness = f"""
const fs = require('fs');
const els = {{}};
function makeEl(id) {{
  return {{
    id, innerHTML: '', textContent: '', hidden: false, value: '68', checked: true, options: [], children: [], style: {{}}, dataset: {{}},
    classList: {{ add(){{}}, remove(){{}}, toggle(){{}}, contains(){{ return false; }} }},
    setAttribute(){{}}, removeAttribute(){{}}, getAttribute(){{ return null; }},
    addEventListener(){{}}, removeEventListener(){{}},
    appendChild(){{}}, replaceChildren(){{}},
    getContext(){{ return {{ clearRect(){{}}, beginPath(){{}}, moveTo(){{}}, lineTo(){{}}, stroke(){{}} }}; }},
    querySelector(){{ return null; }}, querySelectorAll(){{ return []; }},
    getBoundingClientRect(){{ return {{ width: 380, height: 310 }}; }}
  }};
}}
// blueprint-sheet-shell starts hidden in default 5-step guide mode
['u4hTopbar','u4gToolBar','u4gHoldStrip','u4gBody','u4gToast','dragGhost','u4-5step-app','blueprint-sheet-shell','exportPdfBtn','hoodRange','ks4HoodDragHandle','ks4Svg','ks4SvgWrap','ks4-svg','ks4-sketch-canvas'].forEach(id => els[id] = makeEl(id));
els['blueprint-sheet-shell'].hidden = true;
let capturedInit = null;
global.window = {{
  location: {{ search: '?standalone=1&lang=en', hash: '', pathname: '/plans/kitchen-west-ks4/index.html', href: 'http://localhost/plans/kitchen-west-ks4/index.html' }},
  localStorage: {{ getItem(){{ return null; }}, setItem(){{}}, removeItem(){{}} }},
  addEventListener(){{}}, removeEventListener(){{}}, scrollTo(){{}},
  fetch: async () => ({{ ok: false }}),
  U4PlanNav: {{ init(cfg){{ capturedInit = cfg; }}, getLang(){{ return 'en'; }}, getTheme(){{ return 'light'; }} }}
}};
global.fetch = global.window.fetch;
global.document = {{
  documentElement: makeEl('html'), body: makeEl('body'),
  createElement(tag){{ return makeEl(tag); }},
  createElementNS(ns, tag){{ return makeEl(tag); }},
  addEventListener(){{}}, removeEventListener(){{}},
  getElementById(id){{ if (!els[id]) els[id] = makeEl(id); return els[id]; }},
  querySelector(){{ return null; }}, querySelectorAll(){{ return []; }}
}};
global.navigator = {{ language: 'en-US' }};
global.requestAnimationFrame = () => {{}};
global.URLSearchParams = URLSearchParams;
eval(fs.readFileSync({_json.dumps(ks4_ren_path)}, 'utf8'));
eval(fs.readFileSync({_json.dumps(ks4_guide_path)}, 'utf8'));

// 1. Rejection cases across BOTH U4PLAN (renderer) and U4GUIDE / onRefresh (guide)
const emptyRes = capturedInit.onRefresh({{}});
const nullRes = capturedInit.onRefresh(null);
const metaOnlyRes = capturedInit.onRefresh({{ ok: true, meta: {{ baseRev: 'rev-meta-only' }}, data: {{ base_rev: 'rev-meta-only' }} }});
const emptyDimsRes = capturedInit.onRefresh({{ data: {{ dimensions: {{}} }} }});
const unknownDimRes = capturedInit.onRefresh({{ data: {{ dimensions: {{ unknown_foo_in: {{ value: 42 }} }} }} }});
const bpOnlyHiddenRes = capturedInit.onRefresh({{ data: {{ dimensions: {{ left_chase_width_in: {{ value: 8 }} }} }} }});
const overwideHiddenRes = capturedInit.onRefresh({{ data: {{ dimensions: {{ left_base_cab_in: {{ value: 30 }}, range_opening_in: {{ value: 30 }}, right_base_cab_in: {{ value: 30 }} }} }} }});
const afterOverwideGuideLeft = window.U4GUIDE.getState().leftCabIn;
const afterOverwideRenLeft = window.U4PLAN.getState().dimensions.left_base_cab_in.value;
els['blueprint-sheet-shell'].hidden = false;
const overwideVisibleRes = capturedInit.onRefresh({{ data: {{ dimensions: {{ left_base_cab_in: {{ value: 30 }}, range_opening_in: {{ value: 30 }}, right_base_cab_in: {{ value: 30 }} }} }} }});
els['blueprint-sheet-shell'].hidden = true;
const renEmptyDims = window.U4PLAN.applyLiveData({{ dimensions: {{}} }});
const renUnknownDim = window.U4PLAN.applyLiveData({{ dimensions: {{ unknown_foo_in: {{ value: 42 }} }} }});
const renInvalidDim = window.U4PLAN.applyLiveData({{ dimensions: {{ floor_buildup_t_in: {{ value: null }}, wall_width_in: {{ value: '' }} }} }});

// 2. Valid update (sets floorT = 0.5, left=24, range=30, right=12, wall=68, ceil=120, hood=70)
const beforeHtml = els['u4gBody'].innerHTML;
const okRes = capturedInit.onRefresh({{
  ok: true,
  source: 'live-8444',
  meta: {{ baseRev: 'rev-test-002' }},
  data: {{
    dimensions: {{
      wall_width_in: {{ value: 68.0, measure_boundary: 'wall_to_wall' }},
      ceiling_height_in: {{ value: 120.0, measure_boundary: 'aff' }},
      counter_height_in: {{ value: 40.0, measure_boundary: 'aff' }},
      hood_bottom_aff_in: {{ value: 70.0, measure_boundary: 'aff' }},
      floor_buildup_t_in: {{ value: 0.5, measure_boundary: 'subfloor' }},
      left_base_cab_in: {{ value: 24.0, measure_boundary: 'wall_to_wall' }},
      range_opening_in: {{ value: 30.0, measure_boundary: 'clear_between_casings' }},
      right_base_cab_in: {{ value: 12.0, measure_boundary: 'wall_to_wall' }}
    }}
  }}
}});
const afterHtml = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('hood-s1');
const s2Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('hood-s2');
const s3Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('range-gas');
const s4Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('tile-plan');
const s5Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('ks4-live');

// 3. Subsequent null/empty floor_buildup_t_in MUST be rejected and preserve floorT=0.5 (never erase to 0!)
const nullFloorRes = capturedInit.onRefresh({{
  data: {{ dimensions: {{ floor_buildup_t_in: {{ value: null }} }} }}
}});
const afterNullState = window.U4GUIDE.getState();
const renState = window.U4PLAN.getState();

// 4. 18"/36"/18" run on 72" wall WITHOUT hood_width_in keeps 30" hood in both Step 2 geometry (126px) & label ('30" hood width')
const run36Res = capturedInit.onRefresh({{
  data: {{
    dimensions: {{
      wall_width_in: {{ value: 72.0 }},
      left_base_cab_in: {{ value: 18.0 }},
      range_opening_in: {{ value: 36.0 }},
      right_base_cab_in: {{ value: 18.0 }}
    }}
  }}
}});
window.U4GUIDE.openStep('hood-s1');
const s2Run36Html = els['u4gBody'].innerHTML;

// 5. Explicit 36" hood_width_in updates Step 1, Step 2 (151.2px at 4.2 px/in + '36" hood width'), Step 3, & ks4-renderer
const hood36Res = capturedInit.onRefresh({{
  data: {{
    dimensions: {{ hood_width_in: {{ value: 36.0 }} }}
  }}
}});
window.U4GUIDE.openStep('ks4-live');
const s1Hood36Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('hood-s1');
const s2Hood36Html = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('hood-s2');
const s3Hood36Html = els['u4gBody'].innerHTML;
const renAfterHood36 = window.U4PLAN.getState();
window.U4PLAN.setView('coupled');
const coupledHood36Svg = els['ks4-svg'].innerHTML;
window.U4PLAN.setView('elevation');

// 6. Oversized hood (> wall width) is rejected & 15/16" fractions (66.9375, 37.9375) never emit 'undefined'
const overHoodRes = capturedInit.onRefresh({{
  data: {{ dimensions: {{ hood_width_in: {{ value: 78.0 }} }} }}
}});
const frac16Res = capturedInit.onRefresh({{
  data: {{ dimensions: {{ hood_bottom_aff_in: {{ value: 66.9375 }}, left_base_cab_in: {{ value: 18.0 }}, range_opening_in: {{ value: 30.0 }}, right_base_cab_in: {{ value: 18.0 }} }} }}
}});
window.U4GUIDE.openStep('ks4-live');
const s1FracHtml = els['u4gBody'].innerHTML;
window.U4GUIDE.openStep('hood-s1');
const s2FracHtml = els['u4gBody'].innerHTML;

console.log(JSON.stringify({{
  emptyRes, nullRes, metaOnlyRes, emptyDimsRes, unknownDimRes, bpOnlyHiddenRes, overwideHiddenRes, overwideVisibleRes, afterOverwideGuideLeft, afterOverwideRenLeft,
  renEmptyDims, renUnknownDim, renInvalidDim,
  okRes, nullFloorRes, run36Res, hood36Res, overHoodRes, frac16Res,
  preservedFloorT: afterNullState.floorT,
  preservedUndecided: afterNullState.floorUndecided,
  renWallW: renState.dimensions.wall_width_in.value,
  renFloorT: renState.dimensions.floor_buildup_t_in.value,
  renHoodWidthAfter36: renAfterHood36.appliances.hood.width_in,
  changed: beforeHtml !== afterHtml,
  has68WidthSvg: afterHtml.includes('width="146.2"'),
  hasLeft24Rect: afterHtml.includes('width="51.6"'),
  hasRight12Rect: afterHtml.includes('width="25.8"'),
  hasLeft24Label: afterHtml.includes('>24"<'),
  hasRight12Label: afterHtml.includes('>12"<'),
  hasNoStale18Label: !afterHtml.includes('>18"<'),
  has120CeilAnd39Center: afterHtml.includes('CEILING 120" (120-1/2" subfloor) · CENTER = 39" FROM SOUTH'),
  hasShiftedCenterline: afterHtml.includes('<line x1="200.8" y1='),
  hasUpperBlock1145To120: afterHtml.includes('114-1/2"–120" · 1 bay'),
  has40CounterAnd30Clear: afterHtml.includes('40" counter') && afterHtml.includes('30" clear'),
  hasDynamic70HoodCrewMark: afterHtml.includes('Mark 70" AFF hood base (70-1/2" off bare subfloor with +1/2" floor allowance).') && !afterHtml.includes('67"–68"'),
  hasStep2Center39And114: s2Html.includes('CENTERLINE = 39"') && s2Html.includes('114-1/2"–120"'),
  hasStep3Center39And120: s3Html.includes('(Center = 39")') && s3Html.includes('KITCHEN CEILING (120")') && s3Html.includes('36-3/4"') && s3Html.includes('41-1/4"') && s3Html.includes('84"–87" AFF (84-1/2"–87-1/2" subfloor)'),
  hasStep4Edges24And54: s4Html.includes('Left edge (24")') && s4Html.includes('Center (39")') && s4Html.includes('Right edge (54")') && !s4Html.includes('Left edge (18")') && !s4Html.includes('Right edge (48")'),
  hasStep5AreaAnd40Ctr: s5Html.includes('37.8 sq ft') && s5Html.includes('68" × 80"') && s5Html.includes('FLAT 40" COUNTER') && s5Html.includes('48" AFF (48-1/2" subfloor)') && s5Html.includes('cy="211.2"') && s5Html.includes('y1="232"'),
  has70Hood: afterHtml.includes('>70"<'),
  run36Keeps30HoodParity: s2Run36Html.includes('x="127"') && s2Run36Html.includes('width="126"') && s2Run36Html.includes('30" hood width') && !s2Run36Html.includes('36" hood width'),
  hood36UpdatesAllGeometryAndLabels: s1Hood36Html.includes('ZEPHYR 36"') && s2Hood36Html.includes('x="114.4"') && s2Hood36Html.includes('width="151.2"') && s2Hood36Html.includes('36" hood width') && s3Hood36Html.includes('ZEPHYR 36" HOOD') && coupledHood36Svg.includes('height="95.40"'),
  frac16CleanNoUndefined: s1FracHtml.includes('66-15/16"') && s2FracHtml.includes('37-15/16"') && !s1FracHtml.includes('undefined') && !s2FracHtml.includes('undefined')
}}));
"""
        proc = _sp.run([node_bin, "-"], input=harness, capture_output=True, text=True, check=True)
        res = _json.loads(proc.stdout.strip().splitlines()[-1])
        for rej_key in ("emptyRes", "nullRes", "metaOnlyRes", "emptyDimsRes", "unknownDimRes", "bpOnlyHiddenRes", "overwideHiddenRes", "overwideVisibleRes", "renEmptyDims", "renUnknownDim", "renInvalidDim", "nullFloorRes", "overHoodRes"):
            self.assertFalse(res[rej_key], f"{rej_key} should be False: {res}")
        self.assertTrue(res["okRes"], res)
        self.assertTrue(res["run36Res"], res)
        self.assertTrue(res["hood36Res"], res)
        self.assertTrue(res["frac16Res"], res)
        self.assertEqual(res["afterOverwideGuideLeft"], 18, res)
        self.assertEqual(res["afterOverwideRenLeft"], 18, res)
        self.assertEqual(res["preservedFloorT"], 0.5, res)
        self.assertFalse(res["preservedUndecided"], res)
        self.assertEqual(res["renWallW"], 68.0, res)
        self.assertEqual(res["renFloorT"], 0.5, res)
        self.assertEqual(res["renHoodWidthAfter36"], 36.0, res)
        for pos_key in ("changed", "has68WidthSvg", "hasLeft24Rect", "hasRight12Rect", "hasLeft24Label", "hasRight12Label", "hasNoStale18Label", "has120CeilAnd39Center", "hasShiftedCenterline", "hasUpperBlock1145To120", "has40CounterAnd30Clear", "hasDynamic70HoodCrewMark", "hasStep2Center39And114", "hasStep3Center39And120", "hasStep4Edges24And54", "hasStep5AreaAnd40Ctr", "has70Hood", "run36Keeps30HoodParity", "hood36UpdatesAllGeometryAndLabels", "frac16CleanNoUndefined"):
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
