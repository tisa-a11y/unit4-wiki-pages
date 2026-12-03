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
        ks4_path = str(ROOT / "plans" / "kitchen-west-ks4" / "ks4-5step-guide.js")
        harness = f"""
const fs = require('fs');
const els = {{}};
function makeEl(id) {{
  return {{
    id, innerHTML: '', textContent: '', hidden: false, value: '68', style: {{}}, dataset: {{}},
    classList: {{ add(){{}}, remove(){{}}, toggle(){{}}, contains(){{ return false; }} }},
    setAttribute(){{}}, removeAttribute(){{}}, addEventListener(){{}}, removeEventListener(){{}},
    querySelector(){{ return null; }}, querySelectorAll(){{ return []; }}, getBoundingClientRect(){{ return {{ width: 380, height: 310 }}; }}
  }};
}}
['u4hTopbar','u4gToolBar','u4gHoldStrip','u4gBody','u4gToast','dragGhost','u4-5step-app','blueprint-sheet-shell','exportPdfBtn','hoodRange','ks4HoodDragHandle','ks4Svg','ks4SvgWrap'].forEach(id => els[id] = makeEl(id));
let capturedInit = null;
global.window = {{
  location: {{ search: '?standalone=1&lang=en', hash: '', pathname: '/plans/kitchen-west-ks4/index.html', href: 'http://localhost/plans/kitchen-west-ks4/index.html' }},
  localStorage: {{ getItem(){{ return null; }}, setItem(){{}} }},
  addEventListener(){{}}, removeEventListener(){{}}, scrollTo(){{}},
  U4PlanNav: {{ init(cfg){{ capturedInit = cfg; }}, getLang(){{ return 'en'; }}, getTheme(){{ return 'light'; }} }}
}};
global.document = {{
  documentElement: makeEl('html'), body: makeEl('body'),
  getElementById(id){{ if (!els[id]) els[id] = makeEl(id); return els[id]; }},
  querySelector(){{ return null; }}, querySelectorAll(){{ return []; }}
}};
global.navigator = {{ language: 'en-US' }};
global.URLSearchParams = URLSearchParams;
eval(fs.readFileSync({_json.dumps(ks4_path)}, 'utf8'));
const beforeHtml = els['u4gBody'].innerHTML;
const emptyRes = capturedInit.onRefresh({{}});
const nullRes = capturedInit.onRefresh(null);
const okRes = capturedInit.onRefresh({{
  ok: true,
  source: 'live-8444',
  meta: {{ baseRev: 'rev-test-002' }},
  data: {{
    dimensions: {{
      wall_width_in: {{ value: 68.0, measure_boundary: 'wall_to_wall' }},
      ceiling_height_in: {{ value: 120.0, measure_boundary: 'aff' }},
      hood_bottom_aff_in: {{ value: 70.0, measure_boundary: 'aff' }},
      floor_buildup_t_in: {{ value: 0.5, measure_boundary: 'subfloor' }}
    }}
  }}
}});
const afterHtml = els['u4gBody'].innerHTML;
console.log(JSON.stringify({{
  emptyRes, nullRes, okRes,
  changed: beforeHtml !== afterHtml,
  has68WidthSvg: afterHtml.includes('width="146.2"'),
  has68Label: afterHtml.includes('(68")'),
  has120Ceil: afterHtml.includes('CEILING 120" (120-1/2" subfloor)'),
  has70Hood: afterHtml.includes('>70"<')
}}));
"""
        proc = _sp.run([node_bin, "-"], input=harness, capture_output=True, text=True, check=True)
        res = _json.loads(proc.stdout.strip().splitlines()[-1])
        self.assertFalse(res["emptyRes"])
        self.assertFalse(res["nullRes"])
        self.assertTrue(res["okRes"])
        self.assertTrue(res["changed"])
        self.assertTrue(res["has68WidthSvg"], res)
        self.assertTrue(res["has68Label"], res)
        self.assertTrue(res["has120Ceil"], res)
        self.assertTrue(res["has70Hood"], res)


if __name__ == "__main__":
    unittest.main()
