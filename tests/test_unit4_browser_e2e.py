"""Headless Playwright Browser E2E Behavioral Suite for Unit 4 Wiki & Plans.

Verifies actual runtime UI behaviors (not just asset HTTP 200):
1. Parent Wiki <-> #u4PlanShell iframe EN | ES | RU and Light | Dark synchronization.
2. u4-zoom-pan real scale transformation (Zoom In > 100% -> Reset 100%).
3. u4-pin-dragger initialization & arm/disarm state without runtime errors.
4. #electrical page + Whole-Unit Interactive Electrical Plan (EN/ES/RU, desktop + mobile,
   zero console/page errors, zero horizontal overflow, zero currency leaks, zero uppercase 'D04').
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402

CURRENCY_RE = re.compile(r"\$\s*\d{1,3}(?:,\d{3})*(?:\.\d{2})|\$\s*\d{2,}")


class Unit4BrowserE2ETests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server, cls.base_url = gate.start_server(ROOT)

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
        errors = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        await self.page.goto(f"{self.base_url}/?lang=ru&theme=dark#plan:kitchen-electrical")
        await self.page.wait_for_selector("#u4PlanShell", state="visible", timeout=10000)

        parent_state = await self.page.evaluate(
            """() => ({
                lang: localStorage.getItem('u4_lang') || document.documentElement.lang,
                theme: localStorage.getItem('u4_theme') || document.documentElement.getAttribute('data-theme'),
                frameSrc: document.getElementById('u4PlanFrame') ? document.getElementById('u4PlanFrame').getAttribute('src') : ''
            })"""
        )
        self.assertEqual(parent_state["lang"], "ru")
        self.assertEqual(parent_state["theme"], "dark")
        self.assertIn("kitchen-electrical", parent_state["frameSrc"])

        frame_el = await self.page.wait_for_selector("#u4PlanFrame", timeout=10000)
        frame = await frame_el.content_frame()
        self.assertIsNotNone(frame, "Expected #u4PlanFrame content_frame()")
        await frame.wait_for_load_state("domcontentloaded")
        await frame.wait_for_timeout(350)

        child_state = await frame.evaluate(
            """() => ({
                lang: document.documentElement.lang || localStorage.getItem('u4_lang') || '',
                theme: document.documentElement.getAttribute('data-theme') || localStorage.getItem('u4_theme') || ''
            })"""
        )
        self.assertEqual(child_state["lang"], "ru", f"Iframe lang did not sync: {child_state}")
        self.assertEqual(child_state["theme"], "dark", f"Iframe theme did not sync: {child_state}")
        self.assertEqual(errors, [], f"Runtime page errors during #u4PlanShell sync: {errors}")

    async def test_zoom_pan_and_pin_dragger_behavior(self):
        errors = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme=light")
        await self.page.wait_for_load_state("networkidle")
        await self.page.wait_for_timeout(300)

        # Verify U4ZoomPan auto-mounted real [ - | 100% | + ] controls AND scales > 1.0 -> resets to 1.0
        zoom_result = await self.page.evaluate(
            """() => {
                const zoomBar = document.querySelector('.u4-zoom-bar');
                if (!window.U4ZoomPan || typeof window.U4ZoomPan.setPrimaryZoom !== 'function') {
                    return { available: false, hasZoomBar: Boolean(zoomBar) };
                }
                window.U4ZoomPan.setPrimaryZoom(1.5);
                const sZoomed = window.U4ZoomPan.getPrimaryZoom();
                window.U4ZoomPan.setPrimaryZoom(1.0);
                const sReset = window.U4ZoomPan.getPrimaryZoom();
                return { available: Boolean(zoomBar), hasZoomBar: Boolean(zoomBar), zoomed: sZoomed, reset: sReset };
            }"""
        )
        self.assertTrue(zoom_result.get("hasZoomBar"), f"Auto-mounted .u4-zoom-bar missing on plan: {zoom_result}")
        self.assertGreater(float(zoom_result["zoomed"]), 1.0, f"Zoom did not increase > 1.0: {zoom_result}")
        self.assertAlmostEqual(float(zoom_result["reset"]), 1.0, places=2)

        # Verify Pin Dragger arms, drops a real pin onto the SVG with normalized 0..100 coords, renders .u4-pin-dot, and clears
        pin_result = await self.page.evaluate(
            """() => {
                const api = window.U4PinDragger;
                const svg = document.querySelector('#u4hBody svg, .u4h-svg-wrap svg, main svg');
                if (!api || typeof api.setArmed !== 'function' || typeof api.dropPinAnywhere !== 'function' || !svg) {
                    return { ok: false, reason: 'missing U4PinDragger API or plan svg' };
                }
                api.clearAll();
                api.setArmed(true, false);
                const armedState = Boolean(api._getState().armed);
                const rect = svg.getBoundingClientRect();
                const dropped = api.dropPinAnywhere(rect.left + rect.width * 0.42, rect.top + rect.height * 0.35, svg);
                const st = api._getState();
                const pin = st.pins && st.pins[0] ? { xPct: st.pins[0].xPct, yPct: st.pins[0].yPct, room: st.pins[0].room } : null;
                const domDotCount = document.querySelectorAll('.u4-pin-dot').length;
                api.clearAll();
                const clearedCount = api._getState().pins.length;
                return { ok: Boolean(dropped && pin), armedState, pin, domDotCount, clearedCount };
            }"""
        )
        self.assertTrue(pin_result.get("ok"), f"Pin dragger behavioral drop failed: {pin_result}")
        self.assertTrue(pin_result.get("armedState"), f"Pin dragger did not arm: {pin_result}")
        self.assertGreaterEqual(pin_result.get("domDotCount", 0), 1, f"Expected .u4-pin-dot rendered in DOM: {pin_result}")
        pin = pin_result["pin"]
        self.assertGreaterEqual(float(pin["xPct"]), 0.0)
        self.assertLessEqual(float(pin["xPct"]), 100.0)
        self.assertGreaterEqual(float(pin["yPct"]), 0.0)
        self.assertLessEqual(float(pin["yPct"]), 100.0)
        self.assertEqual(pin_result.get("clearedCount"), 0)
        self.assertEqual(errors, [], f"Runtime errors during zoom/pin test: {errors}")

    async def test_electrical_page_and_whole_unit_plan_zero_d04_and_responsive(self):
        errors = []
        self.page.on("pageerror", lambda err: errors.append(str(err)))

        # 1. Check #electrical room page on mobile 390x844
        await self.page.set_viewport_size({"width": 390, "height": 844})
        await self.page.goto(f"{self.base_url}/#electrical")
        await self.page.wait_for_selector("#doc", state="visible", timeout=10000)
        await self.page.wait_for_timeout(250)
        elec_text = await self.page.locator("main").inner_text()
        self.assertNotIn("D04", elec_text, "Retired 'D04' label visible on #electrical page")
        self.assertIsNone(CURRENCY_RE.search(elec_text), "Currency ($) leaked on #electrical page")

        # 2. Check Whole-Unit Interactive Electrical Plan across EN/ES/RU & desktop/mobile
        for vp in ({"width": 1440, "height": 900}, {"width": 390, "height": 844}):
            await self.page.set_viewport_size(vp)
            for lang in ("en", "es", "ru"):
                with self.subTest(viewport=vp["width"], lang=lang):
                    errors.clear()
                    await self.page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang={lang}")
                    await self.page.wait_for_load_state("networkidle")
                    await self.page.wait_for_timeout(250)
                    metrics = await self.page.evaluate(
                        """() => ({
                            text: document.body.innerText || '',
                            svgText: Array.from(document.querySelectorAll('svg text')).map(n => n.textContent || '').join(' '),
                            overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                            svgCount: document.querySelectorAll('svg').length
                        })"""
                    )
                    self.assertEqual(errors, [], f"JS runtime errors ({lang}, {vp['width']}w): {errors}")
                    self.assertLessEqual(metrics["overflowPx"], 1, f"Horizontal overflow {metrics['overflowPx']}px at {vp['width']}w ({lang})")
                    self.assertGreaterEqual(metrics["svgCount"], 1, "Expected >=1 rendered SVG on electrical plan")
                    for bath_id in ("BFAN", "BLT", "BSW", "B20-L", "B20-R", "V1", "T1"):
                        self.assertIn(bath_id, metrics["svgText"], f"Missing Bathroom #13 device {bath_id} on SVG map ({lang})")
                    self.assertNotIn("D04", metrics["text"], f"Visible 'D04' label leaked in {lang} UI")
                    self.assertIsNone(CURRENCY_RE.search(metrics["text"]), f"Currency ($) leaked in {lang} UI")


if __name__ == "__main__":
    unittest.main()
