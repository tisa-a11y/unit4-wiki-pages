"""Kitchen electrical R14 Interactive Plan (plans/kitchen-electrical/index.html).

Run:
    /Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3 -m unittest tests.test_kitchen_electrical_interactive -v

Two layers:
  1. Node, no browser: the live checks (checks.js) and the control numbers (`ctl` on each goes.js FIELD row)
     against the printed row words and the plan snapshot.
  2. Playwright: nothing is preselected; the drag handle and the slider stay in sync; the counter check flags
     outlets more than 48″ apart and a box more than 20″ above the counter; every part, in English and Spanish,
     carries no device id, no internal "go" wording, no prices, no owner or crew name, no wiring how-to.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KE = ROOT / "plans" / "kitchen-electrical"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))

from test_kitchen_electrical_public_airlock import CREW_RE, GO_JARGON_RE  # noqa: E402


def node(script: str):
    out = subprocess.run(["node", "-e", script], cwd=KE, capture_output=True, text=True, timeout=60)
    if out.returncode:
        raise AssertionError(out.stderr)
    return json.loads(out.stdout)


LOAD = "const G=require('./goes.js'),C=require('./checks.js');"


class InteractiveChecksNodeTests(unittest.TestCase):
    def test_every_field_row_has_controls_and_spanish(self):
        res = node(LOAD + "console.log(JSON.stringify({f:G.FIELD.filter(r=>!r.ctl||!r.es||!r.es.what).map(r=>r.what),o:G.OWNER.filter(r=>!r.es).map(r=>r.what)}))")
        self.assertEqual(res, {"f": [], "o": []})

    def test_ctl_numbers_are_printed_in_the_row_words(self):
        """Each control number appears in its row's printed words, as a tape reads it (fractions, never decimals)."""
        res = node(LOAD + r"""
const keys=['min','max','start','hmin','hmax','hstart','start1','start2','clear','strip','codeMax','at','up','block'];
const miss=[];
for(const r of G.FIELD){const c=r.ctl;if(!c)continue;const words=[r.range,r.start,r.governs].join(' ');
  const parts=c.boxes?c.boxes:[c];
  for(const p of parts)for(const k of keys)if(!(c.kind==='holes'&&k==='max')&&Number.isFinite(p[k])&&words.indexOf(C.inch(p[k]))<0)miss.push(r.what+' '+k+' '+C.inch(p[k]));
  if(c.kind==='holes'&&!/four/.test(r.range))miss.push(r.what+' max four');}
console.log(JSON.stringify(miss));""")
        self.assertEqual(res, [])

    def test_ctl_starts_match_the_plan_snapshot(self):
        html = (KE / "index.html").read_text(encoding="utf-8")
        snap = json.loads(re.search(r'<script id="ke-issued" type="application/json">(.*?)</script>', html, re.S).group(1))
        dev = {d["id"]: d for d in snap["kitchen_devices"]}
        res = node(LOAD + "const o={};for(const r of G.FIELD){const c=r.ctl;if(!c)continue;if(c.kind==='same')continue;for(const p of (c.boxes||[c]))if(p.id)o[p.id]=p;}console.log(JSON.stringify(o));")
        for bid in ("E1", "E2", "REF-1", "S1", "S2", "DW-GD", "W1", "W2", "RG-CAB"):
            self.assertEqual(res[bid]["start"], dev[bid]["station_in"], bid)
        for bid in ("REF-1", "DW-GD", "RG-CAB"):
            self.assertEqual(res[bid]["hstart"], dev[bid]["aff_in"], bid)
        self.assertNotIn("RG-1", dev)  # no outlet behind the range (2026-12-09): the range plugs in inside the right base
        self.assertNotIn("RG-1", res)
        self.assertEqual(snap["room_geometry_in"]["counter_height_aff"] + res["counterH"]["start"], dev["E1"]["aff_in"])

    def test_limits_and_reasons(self):
        res = node(LOAD + r"""
const c=id=>G.FIELD.map(r=>r.ctl).find(x=>x&&x.id===id);
const out={};
out.startsPass=['E1','E2','S1','S2','row','cutB'].every(id=>C.range(c(id),c(id).start).ok);
out.low=C.reason('en',C.range(c('E1'),2));
out.corner=C.aroundCorner(18,38);
out.cornerOk=C.aroundCorner(10,30).ok;
out.five=C.hole(5,4);
out.high=C.reason('en',C.counterHeight(c('counterH'),21));
out.spread=C.coverage({from:-54,to:72},[{name:'East 1',at:-4},{name:'East 2',at:-53},{name:'South 1',at:30},{name:'South 2',at:55}]);
out.spreadText=C.reason('en',{code:'spread',v:out.spread.v});
out.gap=C.coverage({from:0,to:18},[{name:'West 1',at:-20}]);
out.studPlate=C.studHole(3.5,1,1).code;out.studWide=C.studHole(3.5,1.5,1).code;
out.es=C.reason('es',C.counterHeight(c('counterH'),21));
console.log(JSON.stringify(out));""")
        self.assertTrue(res["startsPass"])
        self.assertIn("below the range 4″ to 18″", res["low"])
        self.assertFalse(res["corner"]["ok"])
        self.assertTrue(res["cornerOk"])
        self.assertFalse(res["five"]["ok"])
        self.assertEqual(res["high"], "Code: no box more than 20″ above the counter.")
        self.assertFalse(res["spread"]["ok"])
        self.assertIn("East 1 and East 2 are 49″ apart; 48″ is the most", res["spreadText"])
        self.assertFalse(res["gap"]["ok"])
        self.assertEqual((res["studPlate"], res["studWide"]), ("plate", "holeWide"))
        self.assertIn("20″", res["es"])

    def test_inches_print_as_fractions(self):
        res = node(LOAD + "console.log(JSON.stringify([C.inch(0.5625),C.inch(4.9375),C.inch(27.5),C.inch(44),C.inch(0.75)]))")
        self.assertEqual(res, ["9/16″", "4 15/16″", "27 1/2″", "44″", "3/4″"])

    def test_every_part_links_an_existing_guided_page(self):
        js = (KE / "interactive.js").read_text(encoding="utf-8")
        guided_en = (KE / "diy-en.html").read_text(encoding="utf-8")
        guided_es = (KE / "diy-es.html").read_text(encoding="utf-8")
        en_ids = set(re.findall(r'<section class="sheet[^"]*" id="(g-[\w-]+)"', guided_en))
        es_ids = set(re.findall(r'<section class="sheet[^"]*" id="(g-[\w-]+)"', guided_es))
        self.assertEqual(en_ids, es_ids, "diy-en.html and diy-es.html sheet IDs must match")
        self.assertGreaterEqual(len(en_ids), 21)

        links = re.findall(r"\{id:'(\w+)',link:'(g-[\w-]+)'", js)
        self.assertEqual([p for p, _ in links], ["start", "panel", "fridge", "south", "range", "lights", "close", "devices", "decisions"])
        for _, gid in links:
            self.assertIn(gid, en_ids)
            self.assertIn(gid, es_ids)

        # Every Guided sheet ID referenced anywhere in interactive.js must exist in both diy-en.html and diy-es.html.
        js_ids = set(re.findall(r"\bg-go\d+-[a-z0-9-]+\b", js))
        missing_en = sorted(js_ids - en_ids)
        missing_es = sorted(js_ids - es_ids)
        self.assertEqual(missing_en, [], f"interactive.js references Guided IDs missing from diy-en.html: {missing_en}")
        self.assertEqual(missing_es, [], f"interactive.js references Guided IDs missing from diy-es.html: {missing_es}")

        # Every R14.2 Guided sheet must be declared reachable from its Part in interactive.js PARTS.sheets.
        part_sheets = set()
        for m in re.finditer(r"sheets:\[([^\]]+)\]", js):
            part_sheets.update(re.findall(r"'(g-[\w-]+)'", m.group(1)))
        unreachable = sorted(en_ids - part_sheets)
        self.assertEqual(unreachable, [], f"Guided sheets unreachable from Interactive PARTS: {unreachable}")

        # Embedded #ke-guided JSON must hold every R14.2 Guided sheet for both EN and ES.
        html = (KE / "index.html").read_text(encoding="utf-8")
        slot = json.loads(re.search(r'<script id="ke-guided" type="application/json">(.*?)</script>', html, re.S).group(1))
        for lang in ("en", "es"):
            slot_ids = {k for k in slot[lang] if k.startswith("g-")}
            self.assertEqual(slot_ids, en_ids, f"#ke-guided[{lang}] sheet IDs mismatch")


# Words that must never show on the Interactive page, in any part or language.
DEVICE_ID_RE = re.compile(r"\b(?:E1|E2|REF-1|S1|S2|DW-GD|GD-AIR-OR-SW|W1|W2|RG-CAB|RG-1|HD-1|SW-ENTRY|L1-MAIN)\b")
BANNED_RE = re.compile(
    r"RUL-|\$|\bTisa\b|reset outlet|arc-fault|\bJB-|\bD04\b|how to splice|\bstrip (?:the|each|back|off)\b|\btwist|"
    r"\b\d+\.\d+\s*(?:″|\"|in\b)|\b(?:hub|pairing|sensor|remote)\b",
    re.IGNORECASE,
)


class InteractivePlanBrowserTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        import usability_gate as gate
        cls.gate = gate
        cls.server, cls.base_url = gate.start_server(ROOT)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    async def asyncSetUp(self):
        from playwright.async_api import async_playwright
        self.pw = await async_playwright().start()
        exe = self.gate.find_chromium_executable()
        self.browser = await self.pw.chromium.launch(**({"executable_path": exe} if exe else {}))
        self.page = await self.browser.new_page(viewport={"width": 390, "height": 844})
        await self.gate.setup_network_stubs(self.page, self.base_url)
        self.errors = []
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))

    async def asyncTearDown(self):
        await self.browser.close()
        await self.pw.stop()

    async def open(self, step, lang="en"):
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang={lang}&step={step}", wait_until="networkidle")
        await self.page.wait_for_selector("#u4hBody article.ke-job")

    async def test_parts_in_the_owner_order(self):
        await self.open("start")
        names = await self.page.evaluate("() => [...document.querySelectorAll('#u4hBody [role=tablist] button[data-step-idx]')].map(b => b.textContent)")
        goes = node(LOAD + "console.log(JSON.stringify(G.GOES.map(g=>g[0]+' · '+g[1])))")
        self.assertEqual(len(names), 9)
        for i, (name, g) in enumerate(zip(names, goes)):
            self.assertTrue(name.startswith("Part " + g), (i, name, g))
        self.assertIn("Kitchen lights", names[5])
        self.assertNotIn("coming next", names[5])
        self.assertEqual(self.errors, [])

    async def test_nothing_is_preselected(self):
        for step in ("start", "panel", "fridge", "south", "range", "close", "devices", "decisions"):
            await self.open(step)
            subs = await self.page.evaluate("() => [...document.querySelectorAll('[data-wtab]')].map(b => b.dataset.wtab)") or [None]
            for sub in subs:
                if sub:
                    await self.page.click(f'[data-wtab="{sub}"]')
                state = await self.page.evaluate("""() => {
                    const b = document.querySelector('#u4hBody');
                    return {
                      pressed: [...b.querySelectorAll('.ke-opt[aria-pressed="true"], .ke-chip[aria-pressed="true"], .ke-spacebtn[aria-pressed="true"]')].length,
                      checked: [...b.querySelectorAll('input[type=checkbox]:checked, input[type=radio]:checked')].length,
                      typed: [...b.querySelectorAll('input[type=number], input[type=text]')].filter(i => i.value !== '').length,
                      set: [...b.querySelectorAll('[data-slider][data-set="1"], .ke-slider.is-set')].length,
                      handles: [...b.querySelectorAll('.ke-handle')].filter(h => h.dataset.value !== '').length,
                      sheets: b.querySelectorAll('[data-sheet], [data-spacecard]').length
                    };
                }""")
                self.assertEqual(state, {"pressed": 0, "checked": 0, "typed": 0, "set": 0, "handles": 0, "sheets": 0}, f"{step} {sub}")
        self.assertEqual(self.errors, [])

    async def test_drag_and_slider_stay_in_sync(self):
        await self.open("fridge")
        handle = self.page.locator('.ke-handle[data-key="E1"]')
        await handle.scroll_into_view_if_needed()
        box = await handle.bounding_box()
        cx, cy = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
        # East wall is face on with the SE corner on the right: dragging left moves East 1 north, away from the corner.
        await self.page.mouse.move(cx, cy)
        await self.page.mouse.down()
        await self.page.mouse.move(cx - 12, cy, steps=4)
        await self.page.mouse.up()
        after = await self.page.evaluate("""() => ({
            handle: Number(document.querySelector('.ke-handle[data-key="E1"]').dataset.value),
            slider: Number(document.querySelector('input.ke-range[data-key="E1"]').value),
            number: Number(document.querySelector('input.ke-num-in[data-key="E1"]').value),
            set: document.querySelector('[data-slider="E1"]').dataset.set
        })""")
        self.assertEqual(after["set"], "1")
        self.assertGreater(after["handle"], 10)
        self.assertEqual(after["handle"], after["slider"])
        self.assertEqual(after["handle"], after["number"])
        # Now the slider: the handle follows it.
        x_before = await self.page.evaluate("() => document.querySelector('.ke-handle[data-key=\"E1\"]').getAttribute('transform')")
        await self.page.evaluate("""() => { const s = document.querySelector('input.ke-range[data-key="E1"]'); s.value = '6'; s.dispatchEvent(new Event('input', {bubbles: true})); }""")
        res = await self.page.evaluate("""() => ({
            handle: Number(document.querySelector('.ke-handle[data-key="E1"]').dataset.value),
            number: Number(document.querySelector('input.ke-num-in[data-key="E1"]').value),
            transform: document.querySelector('.ke-handle[data-key="E1"]').getAttribute('transform'),
            out: document.querySelector('[data-out="E1"]').textContent
        })""")
        self.assertEqual((res["handle"], res["number"]), (6, 6))
        self.assertNotEqual(res["transform"], x_before)
        self.assertIn("6″ from the SE corner", res["out"])
        self.assertEqual(self.errors, [])

    async def set_number(self, key, value):
        await self.page.fill(f'input.ke-num-in[data-key="{key}"]', str(value))

    async def test_gap_check_flags_outlets_more_than_48_apart(self):
        await self.open("fridge")
        await self.set_number("E1", 4)
        await self.set_number("E2", 53)
        lines = await self.page.evaluate("() => [...document.querySelectorAll('[data-counter-check] .ke-line.is-bad')].map(l => l.textContent)")
        self.assertTrue(any("East 1 and East 2 are 49″ apart; 48″ is the most" in t for t in lines), lines)
        await self.set_number("E2", 45)
        lines = await self.page.evaluate("() => [...document.querySelectorAll('[data-counter-check] .ke-line.is-bad')].map(l => l.textContent)")
        self.assertFalse(any("apart" in t for t in lines), lines)

    async def test_gap_check_flags_a_box_over_20_above_the_counter(self):
        # The six counter outlets share one height, set once on Part 0 (2026-12-09 audit); Part 2's counter check uses it.
        await self.open("start")
        await self.set_number("counterH", 21)
        status = await self.page.evaluate("() => document.querySelector('[data-status=\"counterH\"]').textContent")
        self.assertIn("Code: no box more than 20″ above the counter.", status)
        for _ in range(2):
            await self.page.click("#u4hBody .ke-next")
        await self.page.wait_for_selector("[data-counter-check]")
        check = await self.page.evaluate("() => [...document.querySelectorAll('[data-counter-check] .ke-line.is-bad')].map(l => l.textContent).join(' | ')")
        self.assertIn("Code: no box more than 20″ above the counter.", check)

    async def test_corner_stop_card_and_owner_choice_stay_unselected_until_tapped(self):
        # Part 3 is one scroll with the corner question first; open owner choices are one linked line, never buttons.
        await self.open("south")
        first = await self.page.evaluate("() => document.querySelector('#u4hBody .ke-part [data-choice]').dataset.choice")
        self.assertEqual(first, "corner")
        await self.page.click('[data-choice="corner"][data-val="no"]')
        hold = await self.page.evaluate("() => (document.querySelector('.ke-hold') || {}).textContent || ''")
        self.assertIn("Stop and tell the owner", hold)
        res = await self.page.evaluate("""() => ({
            pressed: document.querySelectorAll('.ke-owner-opt[aria-pressed="true"], .ke-decide [aria-pressed="true"]').length,
            open: [...document.querySelectorAll('.ke-decide a')].map(a => a.textContent)
        })""")
        self.assertEqual(res["pressed"], 0)
        self.assertEqual(res["open"], ["Disposal", "Dishwasher model"])

    async def test_screen_text_has_no_ids_jargon_or_how_to(self):
        failures = []
        for lang in ("en", "es"):
            for step in ("start", "panel", "fridge", "south", "range", "lights", "close", "devices", "decisions"):
                await self.open(step, lang)
                subs = await self.page.evaluate("() => [...document.querySelectorAll('[data-wtab]')].map(b => b.dataset.wtab)") or [None]
                for sub in subs:
                    if sub:
                        await self.page.click(f'[data-wtab="{sub}"]')
                    # Collapsed sections fill in when opened: open every one (twice, for any that appear inside).
                    for _ in range(2):
                        await self.page.evaluate("() => document.querySelectorAll('#u4hBody details').forEach(d => { d.open = true; })")
                        await self.page.wait_for_timeout(60)
                    text = await self.page.evaluate("() => document.querySelector('#u4hBody').textContent + ' ' + document.querySelector('#u4hHoldStrip').textContent")
                    where = f"{lang} {step} {sub}"
                    # The plain-dimmer rule is printed as a negation ("No hub, no remote, no pairing, no sensor";
                    # "Sin hub, sin control remoto, sin emparejar, sin sensor"): that line is allowed, any other mention is not.
                    text = re.sub(r"\b(?:no|sin)\s+(?:control\s+)?(?:hub|remote|remoto|pairing|emparejar|sensor)\b", " ", text, flags=re.IGNORECASE)
                    for rx in (DEVICE_ID_RE, BANNED_RE, GO_JARGON_RE, CREW_RE):
                        hits = sorted({m.group(0) for m in rx.finditer(text)})
                        if hits:
                            failures.append(f"{where}: {hits}")
                    if lang == "es" and re.search(r"\bPart \d", text):
                        failures.append(f"{where}: English 'Part N' on the Spanish page")
        self.assertEqual(failures, [])
        self.assertEqual(self.errors, [])

    async def test_every_guided_sheet_reachable_from_interactive_dom(self):
        en_ids = set(re.findall(r'<section class="sheet[^"]*" id="(g-[\w-]+)"', (KE / "diy-en.html").read_text(encoding="utf-8")))
        for lang in ("en", "es"):
            found = set()
            for step in ("start", "panel", "fridge", "south", "range", "lights", "close", "devices", "decisions"):
                await self.open(step, lang)
                hrefs = await self.page.evaluate(
                    "() => [...document.querySelectorAll('#u4hBody a[href]')].map(a => a.getAttribute('href'))"
                )
                for h in hrefs:
                    m = re.match(rf"^diy-{lang}\.html#(g-[\w-]+)$", h or "")
                    if m:
                        found.add(m.group(1))
            self.assertEqual(sorted(en_ids - found), [], f"{lang}: unreachable Guided sheets in DOM")
            self.assertEqual(sorted(found - en_ids), [], f"{lang}: dead Guided sheet links in DOM")
        self.assertEqual(self.errors, [])

    def test_banned_patterns_fail_closed(self):
        for bad in ("Box E1 at 10″", "see RUL-20261208", "$40", "the reset outlet", "12.5″ up", "a hub dimmer", "Go 3 · South"):
            self.assertTrue(DEVICE_ID_RE.search(bad) or BANNED_RE.search(bad) or GO_JARGON_RE.search(bad), bad)
        for ok in ("East 1 at 10″", "Part 3 · South wall", "4 15/16″ up", "never Romex"):
            self.assertFalse(DEVICE_ID_RE.search(ok) or BANNED_RE.search(ok) or GO_JARGON_RE.search(ok), ok)


if __name__ == "__main__":
    unittest.main()
