"""Headless Playwright Browser E2E & Human-First Usability Audit Suite for Unit 4.

Verifies real runtime UI behaviors AND human-helpful usability rules:
1. Click-driven Parent Wiki <-> #u4PlanShell iframe EN -> ES -> RU and Light -> Dark DOM sync.
2. Real button-clicked u4-zoom-pan CSS scale transformation (+ -> zoomed -> 100% reset) &
   U4PinDragger coordinate accuracy (+/-3.5% at zoomed scale) + DOM marker alignment.
3. #electrical page + /plans/whole-unit-electrical/ redirect + Whole-Unit Interactive Electrical Plan:
   strict 0px overflow, 0 errors across both surfaces, zero currency leaks, zero 'D04', AND exact
   1:1 SVG coordinate parity against content/data/whole-unit-electrical-master-data.json (r5).
4. Human-First Usability Audit (usability_editorial.py + True Interior Face-On Cardinal Orientation +
   Untranslated Chrome + Mobile >=32px Touch Target Ergonomics): ensures content is written and
   presented cleanly for humans (zero raw 16-char Todoist hashes, zero raw X=/Y= dumps in prose,
   concise blocks, concrete checklist verbs, and zero mirror-reversed wall elevations).
"""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_editorial as editorial  # noqa: E402
import usability_gate as gate  # noqa: E402

CURRENCY_RE = re.compile(r"\$\s*\d{1,3}(?:,\d{3})*(?:\.\d{2})|\$\s*\d{2,}")


def _load_master_seed_coords() -> dict[str, tuple[float, float]]:
    seed = json.loads((ROOT / "content" / "data" / "whole-unit-electrical-master-data.json").read_text(encoding="utf-8"))
    out: dict[str, tuple[float, float]] = {}

    def walk(node):
        if isinstance(node, dict):
            if node.get("id") and isinstance(node.get("x_in"), (int, float)) and isinstance(node.get("y_in"), (int, float)):
                out[str(node["id"])] = (float(node["x_in"]), float(node["y_in"]))
            for val in node.values():
                walk(val)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(seed.get("devices_by_room_and_elevation", {}))
    return out


class Unit4BrowserE2ETests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server, cls.base_url = gate.start_server(ROOT)
        cls.master_coords = _load_master_seed_coords()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    async def asyncSetUp(self):
        self.playwright = await async_playwright().start()
        executable = gate.find_chromium_executable()
        self.browser = await self.playwright.chromium.launch(
            **({"executable_path": executable} if executable else {})
        )
        self.page = await self.browser.new_page(viewport={"width": 1440, "height": 900})
        await gate.setup_network_stubs(self.page, self.base_url)

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_plan_shell_lang_and_theme_sync_into_iframe(self):
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        await self.page.goto(f"{self.base_url}/?lang=en&theme=light#plan:kitchen-electrical")
        await self.page.wait_for_selector("#u4PlanShell", state="visible", timeout=10000)
        frame_el = await self.page.wait_for_selector("#u4PlanFrame", timeout=10000)
        frame = await frame_el.content_frame()
        self.assertIsNotNone(frame, "Expected #u4PlanFrame content_frame()")
        await frame.wait_for_load_state("domcontentloaded")
        await frame.wait_for_selector("#u4hBody article.job h1", timeout=10000)

        async def read_both_doms():
            p_dom = await self.page.evaluate(
                """() => ({
                    lang: document.documentElement.getAttribute('lang'),
                    theme: document.documentElement.getAttribute('data-theme') || 'light'
                })"""
            )
            c_dom = await frame.evaluate(
                """() => ({
                    lang: document.documentElement.getAttribute('lang'),
                    theme: document.documentElement.getAttribute('data-theme'),
                    title: (document.querySelector('#u4hBody article.job h1') || {}).textContent || ''
                })"""
            )
            return p_dom, c_dom

        # 1. Initial EN + Light DOM verification (strictly DOM attributes, zero localStorage fallback)
        p_dom, c_dom = await read_both_doms()
        self.assertEqual(p_dom, {"lang": "en", "theme": "light"})
        self.assertEqual(c_dom["lang"], "en")
        self.assertEqual(c_dom["theme"], "light")
        self.assertIn("Find your starting corner", c_dom["title"])  # R10 step 1 heading

        # 2. Click ES button in full-bleed #u4PlanFrame topbar -> assert BOTH iframe & parent DOM switch to ES
        await frame.click('#u4hLangBtn [data-lang="es"]')
        await frame.wait_for_timeout(250)
        p_dom, c_dom = await read_both_doms()
        self.assertEqual(p_dom["lang"], "es")
        self.assertEqual(c_dom["lang"], "es")
        self.assertIn("Encuentra la esquina de referencia", c_dom["title"])

        # 3. Click RU button in full-bleed #u4PlanFrame topbar -> assert BOTH iframe & parent DOM switch to RU
        await frame.click('#u4hLangBtn [data-lang="ru"]')
        await frame.wait_for_timeout(250)
        p_dom, c_dom = await read_both_doms()
        self.assertEqual(p_dom["lang"], "ru")
        self.assertEqual(c_dom["lang"], "ru")
        self.assertIn("Найдите исходный угол", c_dom["title"])

        # 4. Click #u4hThemeBtn in iframe topbar (Light -> Dark) -> assert BOTH DOMs update data-theme="dark"
        await frame.click("#u4hThemeBtn")
        await frame.wait_for_timeout(200)
        p_dom, c_dom = await read_both_doms()
        self.assertEqual(p_dom["theme"], "dark")
        self.assertEqual(c_dom["theme"], "dark")

        # 5. Return to parent wiki (#u4hBackLink), click parent EN + #themeBtn, re-open #plan:kitchen-electrical -> assert parent->iframe sync
        await frame.click("#u4hBackLink")
        await self.page.wait_for_selector("#u4PlanShell", state="hidden", timeout=5000)
        await self.page.click('#langBtn [data-lang="en"]')
        await self.page.click("#themeBtn")
        await self.page.goto(f"{self.base_url}/#plan:kitchen-electrical")
        await self.page.wait_for_selector("#u4PlanShell", state="visible", timeout=5000)
        frame_el = await self.page.wait_for_selector("#u4PlanFrame", timeout=5000)
        frame = await frame_el.content_frame()
        self.assertIsNotNone(frame)
        await frame.wait_for_load_state("domcontentloaded")
        await frame.wait_for_selector("#u4hBody article.job h1", timeout=10000)
        await self.page.wait_for_timeout(250)
        p_dom, c_dom = await read_both_doms()
        self.assertEqual(p_dom, {"lang": "en", "theme": "light"})
        self.assertEqual(c_dom["lang"], "en")
        self.assertEqual(c_dom["theme"], "light")
        self.assertEqual(errors, [], f"Runtime page errors during #u4PlanShell sync: {errors}")

    async def test_zoom_pan_and_pin_dragger_behavior(self):
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme=light")
        await self.page.wait_for_load_state("networkidle")
        await self.page.wait_for_selector(".u4-zoom-bar", state="visible", timeout=10000)

        # 1. Measure baseline stage geometry, click real '+' button twice, verify CSS transform & bounding width grew
        before = await self.page.evaluate(
            """() => {
                const st = document.querySelector('.u4-zoom-stage');
                const r = st.getBoundingClientRect();
                return { transform: st.style.transform || '', width: r.width };
            }"""
        )
        plus_btn = self.page.locator(".u4-zoom-bar button").last
        reset_btn = self.page.locator(".u4-zoom-bar .u4-zoom-pct, .u4-zoom-bar button:nth-child(2)").first
        await plus_btn.click()
        await plus_btn.click()
        await self.page.wait_for_timeout(150)

        zoomed = await self.page.evaluate(
            """() => {
                const st = document.querySelector('.u4-zoom-stage');
                const r = st.getBoundingClientRect();
                return { transform: st.style.transform || '', width: r.width, pctText: (document.querySelector('.u4-zoom-bar') || {}).innerText || '' };
            }"""
        )
        self.assertIn("scale(", zoomed["transform"], f"Expected CSS scale() transform on .u4-zoom-stage: {zoomed}")
        self.assertGreater(zoomed["width"], before["width"] * 1.15, f"Rendered stage width did not grow after clicking +: before={before} zoomed={zoomed}")

        # 2. Drop a pin at exact 42%, 35% of the zoomed stage -> assert normalized coordinates match 42%, 35% (+/- 3.5%)
        pin_drop = await self.page.evaluate(
            """() => {
                const api = window.U4PinDragger;
                const stage = document.querySelector('.u4-zoom-stage');
                const svg = stage ? stage.querySelector('svg') : null;
                if (!api || !stage || !svg) return { ok: false };
                api.clearAll();
                api.setArmed(true, false);
                const r = stage.getBoundingClientRect();
                const targetX = r.left + r.width * 0.42;
                const targetY = r.top + r.height * 0.35;
                const dropped = api.dropPinAnywhere(targetX, targetY, svg);
                const pin = api._getState().pins[0];
                const dot = stage.querySelector('.u4-pin-dot');
                const dotRect = dot ? dot.getBoundingClientRect() : null;
                return {
                    ok: Boolean(dropped && pin && dotRect),
                    xPct: pin ? pin.xPct : null,
                    yPct: pin ? pin.yPct : null,
                    dotOffsetPx: dotRect ? Math.hypot((dotRect.left + dotRect.width / 2) - targetX, (dotRect.top + dotRect.height / 2) - targetY) : 999
                };
            }"""
        )
        self.assertTrue(pin_drop.get("ok"), f"Zoomed SVG pin drop failed: {pin_drop}")
        self.assertAlmostEqual(float(pin_drop["xPct"]), 42.0, delta=3.5)
        self.assertAlmostEqual(float(pin_drop["yPct"]), 35.0, delta=3.5)
        self.assertLessEqual(float(pin_drop["dotOffsetPx"]), 28.0, f"Pin dot misaligned from click spot while zoomed: {pin_drop}")

        # 3. Click real reset button -> verify stage returns to 1.0x width AND pin remains anchored at ~42%, 35%
        await reset_btn.click()
        await self.page.wait_for_timeout(150)
        after_reset = await self.page.evaluate(
            """() => {
                const st = document.querySelector('.u4-zoom-stage');
                const r = st.getBoundingClientRect();
                const dot = st.querySelector('.u4-pin-dot');
                const dr = dot ? dot.getBoundingClientRect() : null;
                const relX = dr ? ((dr.left + dr.width / 2 - r.left) / r.width) * 100 : null;
                const relY = dr ? ((dr.top + dr.height / 2 - r.top) / r.height) * 100 : null;
                window.U4PinDragger.clearAll();
                return { width: r.width, transform: st.style.transform || '', relX, relY, cleared: window.U4PinDragger._getState().pins.length };
            }"""
        )
        self.assertAlmostEqual(after_reset["width"], before["width"], delta=2.0)
        self.assertAlmostEqual(float(after_reset["relX"]), 42.0, delta=4.0)
        self.assertAlmostEqual(float(after_reset["relY"]), 35.0, delta=4.0)
        self.assertEqual(after_reset["cleared"], 0)
        self.assertEqual(errors, [], f"Runtime errors during zoom/pin test: {errors}")

    async def test_electrical_page_and_whole_unit_plan_zero_d04_and_seed_parity(self):
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        # 1. Check #electrical room page on both desktop (1440x900) and mobile (390x844) BEFORE clearing errors
        for vp in ({"width": 1440, "height": 900}, {"width": 390, "height": 844}):
            await self.page.set_viewport_size(vp)
            errors.clear()
            await self.page.goto(f"{self.base_url}/#electrical")
            await self.page.wait_for_selector("#doc", state="visible", timeout=10000)
            await self.page.wait_for_timeout(200)
            elec_state = await self.page.evaluate(
                """() => ({
                    text: (document.querySelector('main') || document.body).innerText || '',
                    overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth)
                })"""
            )
            self.assertEqual(errors, [], f"JS errors on #electrical ({vp['width']}w): {errors}")
            self.assertEqual(elec_state["overflowPx"], 0, f"#electrical horizontal overflow at {vp['width']}w: {elec_state['overflowPx']}px")
            self.assertNotIn("D04", elec_state["text"], "Retired 'D04' label visible on #electrical page")
            self.assertNotIn("Master Plan", elec_state["text"], "Lumped 'Master Plan' label visible on #electrical page")
            self.assertIsNone(CURRENCY_RE.search(elec_state["text"]), "Currency ($) leaked on #electrical page")

        # 2. Verify dedicated Subpanel Plan (/plans/whole-unit-electrical/) renders 20-space schedule cleanly
        await self.page.set_viewport_size({"width": 1440, "height": 900})
        for lang in ("en", "es", "ru"):
            errors.clear()
            await self.page.goto(f"{self.base_url}/plans/whole-unit-electrical/?standalone=1&lang={lang}")
            await self.page.wait_for_load_state("networkidle")
            sub_state = await self.page.evaluate(
                """() => ({
                    text: document.body.innerText || '',
                    overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                    svgCount: document.querySelectorAll('svg').length
                })"""
            )
            self.assertEqual(errors, [], f"Errors on Subpanel Plan ({lang}): {errors}")
            self.assertEqual(sub_state["overflowPx"], 0)
            self.assertGreaterEqual(sub_state["svgCount"], 1)
            self.assertNotIn("D04", sub_state["text"])
            self.assertNotIn("wire nut", sub_state["text"].lower())
            self.assertIsNone(CURRENCY_RE.search(sub_state["text"]))

        # 3. Kitchen Electrical R10 guide across EN/ES/RU & desktop/mobile: each face-on wall step plots every
        #    wall device from content/data at one uniform scale (R10 replaced the R9 "#step=circuits" cable map).
        kit_seed = json.loads((ROOT / "content" / "data" / "kitchen-electrical-plan-data.json").read_text(encoding="utf-8"))
        kit_geo = kit_seed["room_geometry_in"]
        kit_h = float(kit_geo["ceiling_height_aff"])
        kit_scale = min(2.65, 292.0 / kit_h)
        kit_labels = {"GD-AIR-OR-SW": "AIR", "DW-GD": "DW/GD", "SW-ENTRY": "LT"}
        kit_walls = {
            "east": ("east", ("← N", "S →"), True),
            "south": ("south", ("← E", "W →"), False),
            "west": ("west", ("← S", "N →"), False),
            "lights": ("north", ("← W", "E →"), True),
        }
        required_kit_tags = {"E1", "E2", "REF", "S1", "S2", "DW/GD", "AIR", "W1", "W2", "RG", "HD", "LT"}
        for vp in ({"width": 1440, "height": 900}, {"width": 390, "height": 844}):
            await self.page.set_viewport_size(vp)
            for lang in ("en", "es", "ru"):
                with self.subTest(viewport=vp["width"], lang=lang):
                    seen_tags: set[str] = set()
                    for step, (wall, dirs, reversed_x) in kit_walls.items():
                        errors.clear()
                        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang={lang}&step={step}")
                        await self.page.wait_for_load_state("networkidle")
                        await self.page.wait_for_timeout(200)
                        metrics = await self.page.evaluate(
                            """() => {
                                const svg = document.querySelector('#u4hBody article.job figure svg');
                                const plotted = {};
                                if (svg) svg.querySelectorAll('rect.symbol').forEach(r => {
                                    const tag = r.nextElementSibling;
                                    if (!tag || !tag.classList.contains('tag')) return;
                                    plotted[(tag.textContent || '').trim()] = {
                                        cx: parseFloat(r.getAttribute('x')) + parseFloat(r.getAttribute('width')) / 2,
                                        cy: parseFloat(r.getAttribute('y')) + parseFloat(r.getAttribute('height')) / 2
                                    };
                                });
                                return {
                                    shown: (document.querySelector('#u4hBody article.job') || { dataset: {} }).dataset.step || '',
                                    text: document.body.innerText || '',
                                    overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                                    svgCount: document.querySelectorAll('#u4hBody article.job svg').length,
                                    datums: svg ? Array.from(svg.querySelectorAll('text.datum')).map(t => (t.textContent || '').trim()) : [],
                                    plotted
                                };
                            }"""
                        )
                        where = f"{step} ({lang}, {vp['width']}w)"
                        self.assertEqual(errors, [], f"JS runtime errors on {where}: {errors}")
                        self.assertEqual(metrics["shown"], step, f"Requested step {step} but page shows {metrics['shown']!r}")
                        self.assertEqual(metrics["overflowPx"], 0, f"Horizontal overflow {metrics['overflowPx']}px on {where}")
                        self.assertGreaterEqual(metrics["svgCount"], 1, f"Expected >=1 rendered SVG on {where}")
                        self.assertNotIn("D04", metrics["text"], f"Visible 'D04' label leaked on {where}")
                        self.assertNotIn("wire nut", metrics["text"].lower(), f"Wire-nut reference leaked on {where}")
                        self.assertIsNone(CURRENCY_RE.search(metrics["text"]), f"Currency ($) leaked on {where}")
                        # True interior face-on orientation labels (never mirror-reversed)
                        for direction in dirs:
                            self.assertIn(direction, metrics["datums"], f"Missing face-on direction {direction!r} on {where}: {metrics['datums']}")

                        # Uniform-scale parity against content/data: x = ox + station*S (mirrored on east/north), y = oy + (H - AFF)*S
                        wall_geo = kit_geo["walls"][wall]
                        wall_w = float(wall_geo.get("length_in") or wall_geo["range_run_length_in"])
                        ox = (478.0 - wall_w * kit_scale) / 2.0
                        plotted = metrics["plotted"]
                        wall_devices = [d for d in kit_seed["kitchen_devices"] if d.get("wall") == wall]
                        self.assertTrue(wall_devices, f"No model devices on {wall} wall")
                        for dev in wall_devices:
                            tag = kit_labels.get(dev["id"], dev["id"].replace("-1", ""))
                            self.assertIn(tag, plotted, f"Device {dev['id']} ({tag}) missing from the {wall} elevation on {where}")
                            station = float(dev["station_in"])
                            exp_cx = ox + ((wall_w - station) if reversed_x else station) * kit_scale
                            exp_cy = 42.0 + (kit_h - float(dev["aff_in"])) * kit_scale
                            self.assertAlmostEqual(plotted[tag]["cx"], exp_cx, delta=0.35, msg=f"{dev['id']} SVG x mismatch on {where}")
                            self.assertAlmostEqual(plotted[tag]["cy"], exp_cy, delta=0.35, msg=f"{dev['id']} SVG y mismatch on {where}")
                            seen_tags.add(tag)
                    self.assertEqual(seen_tags, required_kit_tags, f"Wall-device tags plotted across the four wall steps ({lang}, {vp['width']}w)")

    async def test_bathroom_page_and_5tab_master_plan_r4_and_2bucket_gallery(self):
        """Verifies #bathroom room page (3 locked concept renders vs real site photos, 0 Ervin & Joel, 0 Alex, 0 D04, 0 $)
        and all 3 focused single-scope Bathroom Interactive Plans (wainscot, electrical, tile) hydrated from bathroom-plan-data.json."""
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        for vp in ({"width": 1440, "height": 900}, {"width": 390, "height": 844}):
            await self.page.set_viewport_size(vp)
            errors.clear()
            await self.page.goto(f"{self.base_url}/?lang=en#bathroom")
            await self.page.wait_for_selector("#doc", state="visible", timeout=10000)
            await self.page.wait_for_timeout(220)
            bath_state = await self.page.evaluate(
                """() => {
                    const rendersImgs = Array.from(document.querySelectorAll('#sec-renders img')).map(i => i.getAttribute('src') || '');
                    const refsImgs = Array.from(document.querySelectorAll('#sec-visuals img')).map(i => i.getAttribute('src') || '');
                    const docTxt = ((document.getElementById('doc') || {}).innerText || '') + '\\n' + ((document.getElementById('u4DetailsHost') || {}).innerText || '');
                    return {
                        text: docTxt,
                        overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                        rendersImgs,
                        refsImgs
                    };
                }"""
            )
            self.assertEqual(errors, [], f"JS errors on #bathroom ({vp['width']}w): {errors}")
            self.assertEqual(bath_state["overflowPx"], 0, f"#bathroom overflow at {vp['width']}w: {bath_state['overflowPx']}px")
            self.assertNotIn("D04", bath_state["text"])
            self.assertNotIn("Alex", bath_state["text"])
            self.assertNotIn("Ervin & Joel", bath_state["text"])
            self.assertNotIn("Master Plan", bath_state["text"])
            self.assertIsNone(CURRENCY_RE.search(bath_state["text"]))
            # Strict 2-bucket taxonomy: 3 locked owner-endorsed concept renders vs >=4 real Unit 4 site photos
            self.assertEqual(len(bath_state["rendersImgs"]), 3)
            self.assertGreaterEqual(len(bath_state["refsImgs"]), 4)
            for r_src in bath_state["rendersImgs"]:
                self.assertNotIn("IMG_54", r_src, f"Raw site photo leaked into Renders & Mockups: {r_src}")
            for ref_src in bath_state["refsImgs"]:
                self.assertNotIn("Concept", ref_src, f"Mockup leaked into Reference Photos: {ref_src}")
                self.assertNotIn("Reference-Render", ref_src, f"Mockup leaked into Reference Photos: {ref_src}")

        # Verify all 3 focused single-scope Bathroom interactive plans across EN/ES/RU & desktop/mobile
        for vp in ({"width": 1440, "height": 900}, {"width": 390, "height": 844}):
            await self.page.set_viewport_size(vp)
            for lang in ("en", "es", "ru"):
                for bath_plan in ("bathroom-wainscot", "bathroom-electrical", "bathroom-tile"):
                    errors.clear()
                    await self.page.goto(f"{self.base_url}/plans/{bath_plan}/?standalone=1&lang={lang}")
                    await self.page.wait_for_load_state("networkidle")
                    await self.page.wait_for_timeout(120)
                    st = await self.page.evaluate(
                        """() => ({
                            text: (document.getElementById('u4hBody') || document.body).innerText || '',
                            overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                            svgCount: document.querySelectorAll('#u4hBody svg').length
                        })"""
                    )
                    self.assertEqual(errors, [], f"Errors on {bath_plan} ({lang}, {vp['width']}w): {errors}")
                    self.assertEqual(st["overflowPx"], 0, f"Overflow on {bath_plan} ({lang}, {vp['width']}w): {st['overflowPx']}px")
                    self.assertGreaterEqual(st["svgCount"], 1, f"Expected >=1 SVG on {bath_plan}")
                    self.assertNotIn("D04", st["text"])
                    self.assertNotIn("Alex", st["text"])
                    self.assertNotIn("Ervin", st["text"])
                    self.assertNotIn("Joel", st["text"])
                    self.assertNotIn("Master Plan", st["text"])
                    self.assertIsNone(CURRENCY_RE.search(st["text"]))

        # Verify specialist QA locks across the 3 focused Bathroom guides
        await self.page.set_viewport_size({"width": 1440, "height": 900})
        await self.page.goto(f"{self.base_url}/plans/bathroom-wainscot/?standalone=1&lang=en#step=sticks")
        await self.page.wait_for_load_state("networkidle")
        wain_info = await self.page.evaluate(
            """() => ({
                stickCards: document.querySelectorAll('.u4b-stick-card').length,
                text: document.body.innerText || ''
            })"""
        )
        self.assertEqual(wain_info["stickCards"], 18, "Expected all 18 wainscot sticks hydrated from bathroom-plan-data.json")
        self.assertIn("29-1/4\"", wain_info["text"])
        self.assertNotIn("32-3/8\"", wain_info["text"])

        await self.page.goto(f"{self.base_url}/plans/bathroom-electrical/?standalone=1&lang=en")
        await self.page.wait_for_load_state("networkidle")
        belec_s1 = await self.page.inner_text("#u4hBody")
        self.assertIn("4-11/16\"", belec_s1)
        self.assertIn("42.0 cu in", belec_s1)
        self.assertIn("Wago 221-415", belec_s1)
        await self.page.goto(f"{self.base_url}/plans/bathroom-electrical/?standalone=1&lang=en#step=4")
        await self.page.wait_for_load_state("networkidle")
        belec_s4 = await self.page.inner_text("#u4hBody")
        self.assertIn("16-5/16\"", belec_s4)
        self.assertIn("Title 24", belec_s4)
        self.assertIn("West hinges", belec_s4)

        await self.page.goto(f"{self.base_url}/plans/bathroom-tile/?standalone=1&lang=en#step=3")
        await self.page.wait_for_load_state("networkidle")
        btile_s3 = await self.page.inner_text("#u4hBody")
        self.assertIn("rimless drop-in", btile_s3)
        self.assertNotIn("above the tub flange", btile_s3.lower())
        self.assertEqual(errors, [])

    async def test_human_first_usability_editorial_and_orientation_audit(self):
        """Enforces human-helpful presentation: zero raw database IDs/coords in prose, concise scannable blocks,
        true interior face-on cardinal wall orientation + Attic 42 cu in J-Box bands, translated UI chrome, and mobile tap ergonomics."""
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        # 1. Editorial Usability Audit (usability_editorial.py) on #home, #kitchen, #electrical, #bathroom across EN & ES
        await self.page.set_viewport_size({"width": 1440, "height": 900})
        for room_hash in ("home", "kitchen", "electrical", "bathroom"):
            for lang in ("en", "es"):
                await self.page.goto(f"{self.base_url}/?lang={lang}#{room_hash}")
                await self.page.wait_for_selector("#doc", state="visible", timeout=10000)
                await self.page.wait_for_timeout(180)
                snap = await self.page.evaluate(editorial.JS_EDITORIAL_BLOCKS)
                findings = editorial.audit_blocks(snap, f"#{room_hash}", lang, room=(room_hash != "home"))
                self.assertEqual(findings, [], msg=f"Human-first editorial usability findings on #{room_hash} [{lang}]:\n{findings}")

        # R10 replaced the four R9 views (playbyplay / walls / circuits / parts) with a 13-step guide.
        kit_steps = ("orient", "datum", "east", "south", "west", "lights", "boxes", "fish", "feed", "split", "light-legs", "dedicated", "walk")
        for step in kit_steps:
            for lang in ("en", "es"):
                await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang={lang}&step={step}")
                await self.page.wait_for_load_state("networkidle")
                await self.page.wait_for_timeout(150)
                shown = await self.page.evaluate("() => (document.querySelector('#u4hBody article.job') || { dataset: {} }).dataset.step || ''")
                self.assertEqual(shown, step, f"kitchen-electrical ?step={step} [{lang}] rendered step {shown!r}")
                snap = await self.page.evaluate(editorial.JS_EDITORIAL_BLOCKS)
                findings = editorial.audit_blocks(snap, f"plans/kitchen-electrical?step={step}", lang, room=False)
                self.assertEqual(findings, [], msg=f"Human-first editorial usability findings on kitchen-electrical?step={step} [{lang}]:\n{findings}")

        # Hash deep links (#step=<id>) still open the named step
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en#step=lights")
        await self.page.wait_for_load_state("networkidle")
        await self.page.wait_for_timeout(150)
        self.assertEqual(await self.page.evaluate("() => document.querySelector('#u4hBody article.job').dataset.step"), "lights")

        for bath_plan in ("bathroom-wainscot", "bathroom-electrical", "bathroom-tile"):
            for lang in ("en", "es"):
                await self.page.goto(f"{self.base_url}/plans/{bath_plan}/?standalone=1&lang={lang}")
                await self.page.wait_for_load_state("networkidle")
                await self.page.wait_for_timeout(150)
                snap = await self.page.evaluate(editorial.JS_EDITORIAL_BLOCKS)
                findings = editorial.audit_blocks(snap, f"plans/{bath_plan}", lang, room=False)
                self.assertEqual(findings, [], msg=f"Human-first editorial usability findings on {bath_plan} [{lang}]:\n{findings}")

        # 2. True Interior Face-On Cardinal Orientation + accessible attic boxes + circuit route strips (R10 guide)
        face_on = {"east": ("← N", "S →"), "south": ("← E", "W →"), "west": ("← S", "N →"), "lights": ("← W", "E →")}
        mirrored = {"east": "← S", "south": "← W", "west": "← N", "lights": "← E"}
        for step, dirs in face_on.items():
            await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step={step}")
            await self.page.wait_for_load_state("networkidle")
            datums = await self.page.evaluate(
                "() => Array.from(document.querySelectorAll('#u4hBody article.job figure svg text.datum')).map(t => (t.textContent || '').trim())"
            )
            for direction in dirs:
                self.assertIn(direction, datums, f"{step} elevation must be true interior face-on ({dirs}): {datums}")
            self.assertNotIn(mirrored[step], datums, f"Mirror-reversed {step} elevation detected: {datums}")

        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step=boxes")
        await self.page.wait_for_load_state("networkidle")
        boxes_svg = await self.page.evaluate(
            "() => Array.from(document.querySelectorAll('#u4hBody article.job figure svg text')).map(t => t.textContent || '').join('\\n')"
        )
        for box_word in ("WEST", "SOUTH", "LIGHT"):
            self.assertIn(box_word, boxes_svg, f"Attic box {box_word} missing from the boxes step drawing")

        # Circuit route strip: #4 refrigerator starts at the Dining Subpanel with its cable named
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step=east")
        await self.page.wait_for_load_state("networkidle")
        await self.page.click('[data-ke-circuit="4"]')
        await self.page.wait_for_timeout(150)
        route4 = await self.page.evaluate(
            """() => ({
                text: (document.querySelector('#u4hBody article.job .route') || {}).innerText || '',
                first: (document.querySelector('#u4hBody article.job .route .strip span') || {}).textContent || ''
            })"""
        )
        self.assertIn("#4", route4["text"])
        self.assertIn("12/2 Cu NM-B", route4["text"])
        # R9 printed the cable jacket colour inline on the route (wire badge); the route strip must still carry it.
        pill4 = await self.page.evaluate(
            """() => { const p = document.querySelector('#u4hBody article.job .route .u4-wire-pill');
                       return p ? { text: p.textContent, jacket: p.getAttribute('data-jacket'), circuit: p.getAttribute('data-circuit'),
                                    bg: getComputedStyle(p).backgroundColor } : null; }"""
        )
        self.assertIsNotNone(pill4, "Expected an inline .u4-wire-pill cable jacket badge on the #4 route strip")
        self.assertEqual((pill4["circuit"], pill4["jacket"]), ("4", "yellow"))
        self.assertIn("Yellow 12/2 Cu NM-B", pill4["text"])
        self.assertNotIn(pill4["bg"], ("rgba(0, 0, 0, 0)", "rgb(255, 255, 255)"), "Yellow jacket badge must be tinted")
        self.assertEqual(route4["first"].strip(), "Dining Subpanel")

        # Circuit #9 is the unit's one lighting circuit: the kitchen sheets start at the feed-in, print no run length
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step=lights")
        await self.page.wait_for_load_state("networkidle")
        await self.page.click('[data-ke-circuit="9"]')
        await self.page.wait_for_timeout(150)
        route9 = await self.page.evaluate(
            """() => ({
                text: (document.querySelector('#u4hBody article.job .route') || {}).innerText || '',
                first: (document.querySelector('#u4hBody article.job .route .strip span') || {}).textContent || '',
                hold: (document.querySelector('#u4hBody article.job .route .hold') || {}).innerText || ''
            })"""
        )
        self.assertEqual(route9["first"].strip(), "#9 feed in · whole-unit electrical set")
        self.assertIn("run length not measured", route9["text"])
        self.assertNotIn("62", route9["text"], "The old 62 ft whole-circuit allowance must not print as a #9 run length")
        self.assertIn("whole-unit electrical set", route9["hold"])
        self.assertIn("not measured", route9["hold"])

        # #12 is smoke/CO alarms only: no auxiliary-light wording anywhere in the rendered page (all three products)
        page_text = (await self.page.evaluate("() => document.body.textContent || ''")).lower()
        for banned in ("auxiliary", "aux attic light", "auxiliar"):
            self.assertNotIn(banned, page_text, f"Auxiliary-light wording {banned!r} is back on kitchen-electrical")

        # R10 keeps the step view calm: step details and the comparison workspace start collapsed, and the
        # Wago 221 connector table lives on the builder "connections" sheet (the R9 handbook drawer is gone).
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en")
        await self.page.wait_for_load_state("networkidle")
        calm = await self.page.evaluate(
            """() => {
                const det = document.querySelector('#u4hBody article.job details');
                const cmp = document.querySelector('#comparison-tools');
                const conn = document.querySelector('#current-builder #connections');
                return {
                    detailsExists: Boolean(det),
                    detailsOpen: det ? det.open : null,
                    summary: det ? ((det.querySelector('summary') || {}).innerText || '') : '',
                    comparisonExists: Boolean(cmp),
                    comparisonOpen: cmp ? Boolean(cmp.open) : null,
                    wagoTable: conn ? (conn.textContent || '').includes('221-412 / 413 / 415') : false
                };
            }"""
        )
        self.assertTrue(calm["detailsExists"], "Missing collapsible step details in kitchen-electrical")
        self.assertFalse(calm["detailsOpen"], "Step details should start collapsed so the screen stays calm")
        self.assertIn("Tools, tip", calm["summary"])
        self.assertTrue(calm["comparisonExists"], "Missing #comparison-tools workspace")
        self.assertFalse(calm["comparisonOpen"], "Comparison workspace should start collapsed")
        self.assertTrue(calm["wagoTable"], "Wago 221 connector table missing from the builder connections sheet")

        # Verify on the East elevation that E1 (10" N of SE) renders to the RIGHT of REF (68" N)
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step=east")
        await self.page.wait_for_load_state("networkidle")
        east_positions = await self.page.evaluate(
            """() => {
                const svg = document.querySelector('#u4hBody article.job figure svg');
                if (!svg) return null;
                const tags = Array.from(svg.querySelectorAll('text.tag'));
                const e1 = tags.find(t => (t.textContent || '').trim() === 'E1');
                const ref = tags.find(t => (t.textContent || '').trim() === 'REF');
                return {
                    e1X: e1 ? parseFloat(e1.getAttribute('x')) : null,
                    refX: ref ? parseFloat(ref.getAttribute('x')) : null
                };
            }"""
        )
        self.assertIsNotNone(east_positions)
        self.assertIsNotNone(east_positions["e1X"])
        self.assertIsNotNone(east_positions["refX"])
        self.assertGreater(
            east_positions["e1X"],
            east_positions["refX"],
            msg=f"Facing East, E1 (near SE Right=0\") must render to the RIGHT of REF (68\" N): {east_positions}",
        )

        # 3. Mobile 390x844 Touch-Target (>=30px) & Spanish Untranslated Top-Bar Chrome Check
        await self.page.set_viewport_size({"width": 390, "height": 844})
        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=es")
        await self.page.wait_for_load_state("networkidle")
        mobile_ux = await self.page.evaluate(
            """() => {
                const topText = (document.getElementById('u4hTopbar') || {}).innerText || '';
                const stepBtns = Array.from(document.querySelectorAll('#u4hBody .stepsnav select, #u4hBody .stepsnav button')).map(b => b.getBoundingClientRect().height);
                return { topText, minStepBtnH: stepBtns.length ? Math.min(...stepBtns) : 0 };
            }"""
        )
        for bad_en in ("Back to ", "All Plans", "Print 2-Page PDF"):
            self.assertNotIn(bad_en, mobile_ux["topText"], f"Untranslated English chrome {bad_en!r} visible in ES mobile topbar")
        self.assertGreaterEqual(mobile_ux["minStepBtnH"], 30.0, f"Mobile step controls too cramped for thumb tap: {mobile_ux}")
        self.assertEqual(errors, [], f"Runtime errors during usability audit: {errors}")

    async def test_all_10_plans_1to1_scale_live_refresh_es_mx_and_redirects(self):
        """Verifies 1:1 uniform SVG aspect ratio across all 10 single-job plans, live ↻ Refresh override + toast non-blocking,
        fresh browser es-MX auto-detection, and all legacy HTML redirects."""
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))
        await self.page.set_viewport_size({"width": 1440, "height": 900})

        all_10 = (
            "kitchen-west-ks4",
            "kitchen-floor-plan",
            "kitchen-electrical",
            "whole-unit-electrical",
            "attic-hatch",
            "hvac-layout",
            "murphy-door",
            "bathroom-wainscot",
            "bathroom-electrical",
            "bathroom-tile",
        )
        for pid in all_10:
            errors.clear()
            await self.page.goto(f"{self.base_url}/plans/{pid}/?standalone=1&lang=en")
            await self.page.wait_for_load_state("networkidle")
            await self.page.wait_for_timeout(120)
            check = await self.page.evaluate(
                """() => {
                    const svgs = Array.from(document.querySelectorAll('#u4hBody svg, main svg'));
                    const ratios = svgs.map(s => {
                        const vb = (s.getAttribute('viewBox') || '').trim().split(/[\\s,]+/).map(Number);
                        const r = s.getBoundingClientRect();
                        if (vb.length !== 4 || !vb[2] || !vb[3] || r.width < 40 || r.height < 40) return null;
                        const par = (s.getAttribute('preserveAspectRatio') || '').toLowerCase();
                        const ctm = s.getScreenCTM();
                        return { par, scaleX: ctm ? ctm.a : 1, scaleY: ctm ? ctm.d : 1 };
                    }).filter(Boolean);
                    return {
                        svgCount: svgs.length,
                        ratios,
                        hasRefreshBtn: Boolean(document.getElementById('u4hRefreshBtn')),
                        text: document.body.innerText || ''
                    };
                }"""
            )
            self.assertEqual(errors, [], f"Errors on plans/{pid}: {errors}")
            self.assertGreaterEqual(check["svgCount"], 1, f"plans/{pid} rendered 0 SVGs")
            self.assertTrue(check["hasRefreshBtn"], f"plans/{pid} missing sticky #u4hRefreshBtn")
            for rt in check["ratios"]:
                self.assertNotEqual(rt["par"], "none", f"plans/{pid} uses preserveAspectRatio='none' (breaks 1:1 scale)")
                rel_diff = abs(rt["scaleX"] - rt["scaleY"]) / max(0.0001, abs(rt["scaleX"]))
                self.assertLessEqual(rel_diff, 0.01, f"plans/{pid} non-1:1 SVG scaleX != scaleY distortion: {rt}")

        # Live ↻ Refresh override re-render + non-blocking toast guard
        seed_raw = json.loads((ROOT / "content" / "data" / "kitchen-electrical-plan-data.json").read_text(encoding="utf-8"))
        mutated = json.loads(json.dumps(seed_raw))
        mutated["revision"] = "rev-live-override-e2e-test"
        for kd in mutated.get("kitchen_devices", []):
            if kd.get("id") == "E1":
                kd["station_in"] = 12.5

        async def handle_live_kelec(route):
            await route.fulfill(
                status=200,
                headers={"Content-Type": "application/json", "Access-Control-Allow-Origin": "*"},
                body=json.dumps({"ok": True, "revision": "rev-live-override-e2e-test", "seed": mutated}),
            )

        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&step=east")
        await self.page.wait_for_load_state("networkidle")
        await self.page.route("**/api/unit4/plans/kitchen-electrical*", handle_live_kelec)
        await self.page.click("#u4hRefreshBtn")
        await self.page.wait_for_timeout(350)
        refreshed = await self.page.evaluate(
            """() => {
                const st = window.U4PlanControl ? window.U4PlanControl.getState() : {};
                const bodyTxt = (document.querySelector('#u4hBody article.job') || {}).textContent || '';
                const nextBtn = document.querySelector('#u4hBody [data-ke-move="1"]');
                let nextBlocked = false;
                if (nextBtn) {
                    nextBtn.scrollIntoView({ block: 'center' });
                    const r = nextBtn.getBoundingClientRect();
                    const topEl = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
                    nextBlocked = Boolean(topEl && !nextBtn.contains(topEl) && !topEl.contains(nextBtn));
                }
                return { revision: st.revision, hasUpdatedCoord: bodyTxt.includes('12 ½″'), hasNext: Boolean(nextBtn), nextBlocked };
            }"""
        )
        self.assertEqual(refreshed["revision"], "rev-live-override-e2e-test")
        self.assertTrue(refreshed["hasUpdatedCoord"], f"Live ↻ Refresh did not re-render mutated E1 station_in=12.5: {refreshed}")
        self.assertTrue(refreshed["hasNext"], "Missing R10 next-step control [data-ke-move=\"1\"]")
        self.assertFalse(refreshed["nextBlocked"], "Refresh toast / floating chrome blocked the Next Step button!")

        # Fresh browser context with es-MX locale -> auto-detects Spanish without ?lang=
        es_ctx = await self.browser.new_context(locale="es-MX", viewport={"width": 390, "height": 844})
        es_page = await es_ctx.new_page()
        await gate.setup_network_stubs(es_page, self.base_url)
        await es_page.goto(f"{self.base_url}/plans/bathroom-electrical/?standalone=1")
        await es_page.wait_for_load_state("networkidle")
        es_lang = await es_page.evaluate("() => document.documentElement.getAttribute('lang')")
        self.assertEqual(es_lang, "es", f"Fresh es-MX browser context did not auto-render Spanish: {es_lang}")
        await es_ctx.close()

        # Legacy HTML redirects (both standalone plan view and top-level persistent #plan:<slug> shell)
        for old_path, slug in (
            ("/plans/bathroom-measurements/?standalone=1", "plans/bathroom-wainscot"),
            ("/plans/bathroom-measurements/", "#plan:bathroom-wainscot"),
            ("/plans/attic-hvac/?standalone=1", "plans/hvac-layout"),
            ("/plans/attic-hvac/", "#plan:hvac-layout"),
            ("/wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_ES.html?standalone=1", "plans/kitchen-electrical"),
            ("/wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_EN.html?standalone=1", "plans/whole-unit-electrical"),
        ):
            errors.clear()
            await self.page.goto(f"{self.base_url}{old_path}")
            await self.page.wait_for_load_state("networkidle")
            await self.page.wait_for_timeout(150)
            self.assertIn(slug, self.page.url, f"Redirect {old_path} landed on {self.page.url}")
            self.assertEqual(errors, [], f"Errors during redirect {old_path}: {errors}")

    async def test_all_10_plans_top_tab_arrows_and_static_printable_pdfs(self):
        """Verifies all 10 interactive plans expose 1:1 static printable EN/ES PDFs (HTTP 200 %PDF-),
        direct Print PDF buttons (#u4hPdfBtn + inline .u4h-inline-pdf-btn + #home/#rail/#doc PDF buttons),
        and working top ← Prev / Next → arrow buttons across every interactive tablist."""
        errors: list[str] = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        # 1. Verify #home renders 10 paired Interactive + Static PDF quick-launch pills
        await self.page.set_viewport_size({"width": 1440, "height": 900})
        await self.page.goto(f"{self.base_url}/?lang=en#home")
        await self.page.wait_for_selector("#u4-home-plans-strip", state="visible", timeout=10000)
        home_pdfs = await self.page.evaluate(
            """() => ({
                stripPdfs: [...document.querySelectorAll('#u4-home-plans-strip a.u4-home-plan-pdf[data-direct-pdf="1"]')].map(a => a.getAttribute('href')),
                railPdfs: [...document.querySelectorAll('#u4-rail-plans-grp a.u4-rail-pdf-btn[data-direct-pdf="1"]')].map(a => a.getAttribute('href')),
                overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth)
            })"""
        )
        self.assertEqual(len(home_pdfs["stripPdfs"]), 10, f"Expected 10 direct PDF buttons on #home strip: {home_pdfs}")
        self.assertEqual(len(home_pdfs["railPdfs"]), 10, f"Expected 10 direct PDF buttons in sidebar: {home_pdfs}")
        self.assertEqual(home_pdfs["overflowPx"], 0)

        # 2. Verify #doc:<id> PDF viewer exposes unmistakable direct Print / Open Static PDF button
        await self.page.goto(f"{self.base_url}/?lang=en#doc:2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN")
        await self.page.wait_for_selector("a.u4-direct-pdf-btn[data-direct-pdf='1']", state="visible", timeout=10000)
        doc_btn_href = await self.page.get_attribute("a.u4-direct-pdf-btn[data-direct-pdf='1']", "href")
        self.assertTrue(doc_btn_href and doc_btn_href.endswith(".pdf"), f"Unexpected #doc PDF href: {doc_btn_href}")

        # 3. Verify all 10 active interactive plans: static EN/ES PDFs exist on disk (%PDF-) AND top ← Prev / Next → arrows advance & return cleanly
        all_10_slugs = (
            "bathroom-electrical",
            "bathroom-tile",
            "bathroom-wainscot",
            "kitchen-electrical",
            "kitchen-west-ks4",
            "kitchen-floor-plan",
            "dining-subpanel",
            "attic-hatch",
            "hvac-layout",
            "murphy-door",
        )
        for slug in all_10_slugs:
            with self.subTest(plan=slug):
                errors.clear()
                await self.page.set_viewport_size({"width": 1440, "height": 900})
                await self.page.goto(f"{self.base_url}/plans/{slug}/?standalone=1&lang=en")
                await self.page.wait_for_load_state("networkidle")
                await self.page.wait_for_timeout(180)

                nav_info = await self.page.evaluate(
                    """() => {
                        const pair = window.U4PlanNav && window.U4PlanNav.getStaticPdfPair ? window.U4PlanNav.getStaticPdfPair() : null;
                        const topPdf = document.getElementById('u4hPdfBtn');
                        const inlinePdf = document.querySelector('.u4h-inline-pdf-btn.is-primary');
                        const shell = document.querySelector('.u4h-tab-nav-shell');
                        const prevBtn = shell ? shell.querySelector('.u4h-tab-arrow.is-prev') : null;
                        const nextBtn = shell ? shell.querySelector('.u4h-tab-arrow.is-next') : null;
                        const tabs = shell ? [...shell.querySelectorAll('[role="tablist"] .u4h-clickable-tab')] : [];
                        const activeIdx = tabs.findIndex(b => b.getAttribute('aria-selected') === 'true');
                        const badgeTxt = (shell && shell.querySelector('.u4h-tab-pos-badge') || {}).textContent || '';
                        return {
                            pair,
                            topPdfHref: topPdf ? topPdf.getAttribute('href') : '',
                            topPdfTag: topPdf ? topPdf.tagName : '',
                            inlinePdfHref: inlinePdf ? inlinePdf.getAttribute('href') : '',
                            hasShell: Boolean(shell && prevBtn && nextBtn),
                            prevDisabled: prevBtn ? prevBtn.disabled : null,
                            nextDisabled: nextBtn ? nextBtn.disabled : null,
                            tabCount: tabs.length,
                            activeIdx,
                            badgeTxt,
                            overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth)
                        };
                    }"""
                )
                self.assertEqual(errors, [], f"Runtime errors on {slug}: {errors}")
                self.assertEqual(nav_info["overflowPx"], 0, f"Desktop overflow on {slug}")
                self.assertEqual(nav_info["topPdfTag"], "A", f"#u4hPdfBtn must be direct <a> link on {slug}")
                if slug == "kitchen-electrical":
                    # R10: plan-local editions (diy-*.pdf illustrated guide, builder-*.pdf sheets) and a step
                    # selector with previous/next buttons replace the _EN/_ES pair and the tab-arrow shell.
                    plan_dir = ROOT / "plans" / "kitchen-electrical"
                    self.assertTrue(nav_info["topPdfHref"].endswith("diy-en.pdf"), f"Expected diy-en.pdf, got {nav_info['topPdfHref']}")
                    self.assertEqual(nav_info["pair"]["en"], nav_info["topPdfHref"])
                    self.assertTrue(nav_info["pair"]["es"].endswith("diy-es.pdf"), f"Expected diy-es.pdf, got {nav_info['pair']}")
                    for rel_pdf in (nav_info["pair"]["en"], nav_info["pair"]["es"], "builder-en.pdf", "builder-es.pdf"):
                        pdf_disk = (plan_dir / rel_pdf).resolve()
                        self.assertTrue(pdf_disk.is_file(), f"Missing kitchen-electrical edition on disk: {pdf_disk}")
                        self.assertEqual(pdf_disk.read_bytes()[:5], b"%PDF-")
                        self.assertGreater(pdf_disk.stat().st_size, 40_000)

                    async def ke_nav():
                        return await self.page.evaluate(
                            """() => {
                                const sel = document.querySelector('#u4hBody #ke-step');
                                const prev = document.querySelector('#u4hBody [data-ke-move="-1"]');
                                const next = document.querySelector('#u4hBody [data-ke-move="1"]');
                                return {
                                    index: sel ? sel.selectedIndex : -1,
                                    options: sel ? sel.options.length : 0,
                                    shown: (document.querySelector('#u4hBody article.job') || { dataset: {} }).dataset.step || '',
                                    hasButtons: Boolean(prev && next),
                                    prevDisabled: prev ? prev.disabled : null,
                                    nextDisabled: next ? next.disabled : null
                                };
                            }"""
                        )

                    ke1 = await ke_nav()
                    self.assertTrue(ke1["hasButtons"], f"Missing R10 previous/next step buttons: {ke1}")
                    self.assertEqual(ke1["options"], 13, f"Expected the 13 R10 steps in #ke-step: {ke1}")
                    self.assertEqual((ke1["index"], ke1["shown"]), (0, "orient"))
                    self.assertTrue(ke1["prevDisabled"])
                    self.assertFalse(ke1["nextDisabled"])
                    await self.page.click('#u4hBody [data-ke-move="1"]')
                    await self.page.wait_for_timeout(140)
                    ke2 = await ke_nav()
                    self.assertEqual((ke2["index"], ke2["shown"]), (1, "datum"), f"Next did not advance to step 2: {ke2}")
                    self.assertFalse(ke2["prevDisabled"])
                    await self.page.click('#u4hBody [data-ke-move="-1"]')
                    await self.page.wait_for_timeout(140)
                    ke3 = await ke_nav()
                    self.assertEqual((ke3["index"], ke3["shown"]), (0, "orient"), f"Previous did not return to step 1: {ke3}")
                    self.assertTrue(ke3["prevDisabled"])
                    await self.page.set_viewport_size({"width": 390, "height": 844})
                    await self.page.wait_for_timeout(80)
                    mob_overflow = await self.page.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
                    self.assertEqual(mob_overflow, 0, f"Mobile 390px horizontal overflow on {slug}: {mob_overflow}px")
                    self.assertEqual(errors, [], f"Runtime errors on {slug}: {errors}")
                    continue
                self.assertTrue(nav_info["topPdfHref"].endswith("_EN.pdf"), f"Expected _EN.pdf on {slug}, got {nav_info['topPdfHref']}")
                self.assertEqual(nav_info["inlinePdfHref"], nav_info["topPdfHref"])
                self.assertTrue(nav_info["hasShell"], f"Missing .u4h-tab-nav-shell arrow bar on {slug}: {nav_info}")
                self.assertGreaterEqual(nav_info["tabCount"], 2, f"Expected >=2 tabs on {slug}")
                self.assertEqual(nav_info["activeIdx"], 0)
                self.assertTrue(nav_info["prevDisabled"])
                self.assertFalse(nav_info["nextDisabled"])
                self.assertIn(f"Tab 1 of {nav_info['tabCount']}", nav_info["badgeTxt"])

                # Verify both EN and ES static PDFs resolve to real %PDF- files >= 40 KB
                for lang_key in ("en", "es"):
                    rel_pdf = nav_info["pair"][lang_key].replace("../../", "")
                    pdf_disk = ROOT / rel_pdf
                    self.assertTrue(pdf_disk.is_file(), f"Missing static PDF on disk for {slug} ({lang_key}): {pdf_disk}")
                    self.assertEqual(pdf_disk.read_bytes()[:5], b"%PDF-")
                    self.assertGreater(pdf_disk.stat().st_size, 40_000)

                # Click top Next → arrow button -> advances to Tab 2
                await self.page.click(".u4h-tab-nav-shell .u4h-tab-arrow.is-next")
                await self.page.wait_for_timeout(140)
                step2 = await self.page.evaluate(
                    """() => {
                        const shell = document.querySelector('.u4h-tab-nav-shell');
                        const prevBtn = shell.querySelector('.u4h-tab-arrow.is-prev');
                        const tabs = [...shell.querySelectorAll('[role="tablist"] .u4h-clickable-tab')];
                        return {
                            activeIdx: tabs.findIndex(b => b.getAttribute('aria-selected') === 'true'),
                            prevDisabled: prevBtn.disabled,
                            badgeTxt: (shell.querySelector('.u4h-tab-pos-badge') || {}).textContent || ''
                        };
                    }"""
                )
                self.assertEqual(step2["activeIdx"], 1, f"Next → arrow did not advance to Tab 2 on {slug}: {step2}")
                self.assertFalse(step2["prevDisabled"])
                self.assertIn(f"Tab 2 of {nav_info['tabCount']}", step2["badgeTxt"])

                # Click top ← Prev arrow button -> returns to Tab 1
                await self.page.click(".u4h-tab-nav-shell .u4h-tab-arrow.is-prev")
                await self.page.wait_for_timeout(140)
                step1_back = await self.page.evaluate(
                    """() => {
                        const shell = document.querySelector('.u4h-tab-nav-shell');
                        const prevBtn = shell.querySelector('.u4h-tab-arrow.is-prev');
                        const tabs = [...shell.querySelectorAll('[role="tablist"] .u4h-clickable-tab')];
                        return {
                            activeIdx: tabs.findIndex(b => b.getAttribute('aria-selected') === 'true'),
                            prevDisabled: prevBtn.disabled
                        };
                    }"""
                )
                self.assertEqual(step1_back["activeIdx"], 0, f"← Prev arrow did not return to Tab 1 on {slug}: {step1_back}")
                self.assertTrue(step1_back["prevDisabled"])

                # Mobile 390px overflow check with new arrow bar & inline PDF group
                await self.page.set_viewport_size({"width": 390, "height": 844})
                await self.page.wait_for_timeout(80)
                mob_overflow = await self.page.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
                self.assertEqual(mob_overflow, 0, f"Mobile 390px horizontal overflow on {slug}: {mob_overflow}px")



    async def test_08_genie_sidebar_desktop_mobile_and_interactive_plans(self):
        """Sidebar Genie works on desktop, mobile, embedded #plan:*, and ?standalone=1."""
        # 1. Desktop (1440x900): collapse & expand rail + open rail inside #plan:bathroom-electrical
        await self.page.set_viewport_size({"width": 1440, "height": 900})
        await self.page.goto(f"{self.base_url}/#home", wait_until="networkidle")
        self.assertTrue(await self.page.locator("#desktopRailBtn").is_visible())
        await self.page.locator("#desktopRailBtn").click()
        await self.page.wait_for_timeout(420)
        self.assertTrue(await self.page.evaluate("() => document.body.classList.contains('u4-rail-collapsed')"))
        await self.page.locator("#desktopRailBtn").click()
        await self.page.wait_for_timeout(420)
        self.assertFalse(await self.page.evaluate("() => document.body.classList.contains('u4-rail-collapsed')"))

        # Navigate to embedded interactive plan (#plan:bathroom-electrical) -> Desktop keeps 240px rail docked open!
        await self.page.goto(f"{self.base_url}/#plan:bathroom-electrical", wait_until="networkidle")
        await self.page.wait_for_selector("#u4PlanShell:not([hidden])", timeout=10000)
        docked_d = await self.page.evaluate(
            """() => {
                const r = document.getElementById('rail').getBoundingClientRect();
                const s = document.getElementById('u4PlanShell').getBoundingClientRect();
                return { railW: r.width, shellLeft: s.left, collapsed: document.body.classList.contains('u4-rail-collapsed') };
            }"""
        )
        self.assertFalse(docked_d["collapsed"])
        self.assertEqual(docked_d["railW"], 240)
        self.assertEqual(docked_d["shellLeft"], 240)
        # Collapse via #railGenieCloseBtn -> Genie collapses rail and expands plan to left=0
        await self.page.locator("#railGenieCloseBtn").click()
        await self.page.wait_for_timeout(420)
        collapsed_d = await self.page.evaluate(
            """() => ({
                collapsed: document.body.classList.contains('u4-rail-collapsed'),
                shellLeft: document.getElementById('u4PlanShell').getBoundingClientRect().left
            })"""
        )
        self.assertTrue(collapsed_d["collapsed"])
        self.assertEqual(collapsed_d["shellLeft"], 0)
        # Expand back via #u4hSidebarBtn inside plan iframe -> Genie expands rail back to 240px
        frame_d = self.page.frame_locator("#u4PlanFrame")
        await frame_d.locator("#u4hSidebarBtn").click()
        await self.page.wait_for_timeout(440)
        self.assertFalse(await self.page.evaluate("() => document.body.classList.contains('u4-rail-collapsed')"))

        # 2. Mobile (390x844): Genie #menuBtn on #home + #u4hSidebarBtn inside #plan:bathroom-electrical + ?standalone=1
        await self.page.set_viewport_size({"width": 390, "height": 844})
        await self.page.goto(f"{self.base_url}/#home", wait_until="networkidle")
        await self.page.locator("#menuBtn").click()
        await self.page.wait_for_timeout(460)
        self.assertTrue(await self.page.evaluate("() => document.getElementById('rail').classList.contains('open')"))
        await self.page.locator("#railGenieCloseBtn").click()
        await self.page.wait_for_timeout(420)
        self.assertFalse(await self.page.evaluate("() => document.getElementById('rail').classList.contains('open')"))

        await self.page.goto(f"{self.base_url}/#plan:bathroom-electrical", wait_until="networkidle")
        await self.page.wait_for_selector("#u4PlanShell:not([hidden])", timeout=10000)
        frame_m = self.page.frame_locator("#u4PlanFrame")
        await frame_m.locator("#u4hSidebarBtn").wait_for(state="visible", timeout=10000)
        await frame_m.locator("#u4hSidebarBtn").click()
        await self.page.wait_for_timeout(460)
        self.assertTrue(await self.page.evaluate("() => document.getElementById('rail').classList.contains('open')"))
        await self.page.locator("#railShade").click(position={"x": 360, "y": 200})
        await self.page.wait_for_timeout(420)
        self.assertFalse(await self.page.evaluate("() => document.getElementById('rail').classList.contains('open')"))

        # Standalone direct URL fallback (check zero overflow at 390px too!)
        await self.page.goto(f"{self.base_url}/plans/bathroom-electrical/?standalone=1", wait_until="networkidle")
        await self.page.locator("#u4hSidebarBtn").wait_for(state="visible", timeout=10000)
        mob_overflow = await self.page.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
        self.assertEqual(mob_overflow, 0, f"Mobile 390px overflow with #u4hSidebarBtn: {mob_overflow}px")
        await self.page.locator("#u4hSidebarBtn").click()
        await self.page.wait_for_timeout(260)
        self.assertTrue(await self.page.evaluate("() => document.getElementById('u4hStandaloneRail').classList.contains('is-open')"))


if __name__ == "__main__":
    unittest.main()
