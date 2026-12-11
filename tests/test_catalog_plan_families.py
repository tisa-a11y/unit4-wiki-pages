"""Regression coverage for grouped plan-family entries in room catalogs."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate


class CatalogPlanFamilyTests(unittest.IsolatedAsyncioTestCase):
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
        self.browser = await self.playwright.chromium.launch(**(
            {"executable_path": executable} if executable else {}
        ))

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_full_plan_and_numbered_parts_are_nested_on_both_catalogs(self):
        shots = Path("/tmp/u4-catalog-family")
        shots.mkdir(parents=True, exist_ok=True)
        page = await self.browser.new_page(viewport={"width": 1440, "height": 1000})
        await gate.setup_network_stubs(page, self.base_url)
        for room in ("electrical", "kitchen"):
            await page.goto(f"{self.base_url}/?lang=en&theme=light#{room}")
            await page.locator("#doc").wait_for()
            family = page.locator(
                f'#doc details.u4-doc-group details.u4-plan-family[data-family-id="kitchen-electrical-guided"]'
            )
            await family.wait_for(state="attached")
            self.assertTrue(await family.evaluate("el => el.open"))
            self.assertEqual(await family.locator("summary").inner_text(), "Kitchen electrical")
            parent = family.locator('.u4-plan-card[data-family-role="full"]')
            self.assertEqual(await parent.count(), 1)
            self.assertEqual(await parent.locator(".u4-doc-title").inner_text(), "Kitchen electrical")
            self.assertIn("Full plan", await parent.inner_text())
            parts = family.locator('.u4-plan-card[data-family-role="part"][data-part-number]')
            numbers = await parts.evaluate_all("els => els.map(el => Number(el.dataset.partNumber)).filter(n => n >= 1 && n <= 8)")
            self.assertEqual(sorted(set(numbers)), list(range(1, 9)))
            part_one = family.locator('.u4-plan-card[data-part-number="1"] .u4-doc-title')
            self.assertEqual(await part_one.inner_text(), "1 · Subpanel")
            self.assertNotIn("Dec 10", await family.inner_text())
            self.assertEqual(await page.locator(
                f'#doc .u4-plan-card[data-family-id="kitchen-electrical-guided"][data-family-role="full"]'
            ).count(), 1)
            if room == "electrical":
                await family.scroll_into_view_if_needed()
                await page.screenshot(path=str(shots / "electrical-desktop.png"))
                await page.set_viewport_size({"width": 320, "height": 844})
                await family.scroll_into_view_if_needed()
                await page.screenshot(path=str(shots / "electrical-mobile-320.png"))
                await page.set_viewport_size({"width": 390, "height": 844})
                await family.scroll_into_view_if_needed()
                await page.screenshot(path=str(shots / "electrical-mobile-390.png"))
        await page.set_viewport_size({"width": 1440, "height": 1000})
        await page.goto(f"{self.base_url}/?lang=en&theme=light#living-dining")
        await page.locator("#doc").wait_for()
        self.assertEqual(await page.locator(
            '#doc .u4-plan-card[data-family-id="kitchen-electrical-guided"][data-family-role="part"][data-part-number="1"]'
        ).count(), 1)
        self.assertEqual(await page.locator(
            '#doc details.u4-plan-family[data-family-id="kitchen-electrical-guided"]'
        ).count(), 0, "A catalog showing only the Subpanel part must not render an orphan family group")
        await page.goto(f"{self.base_url}/?lang=en&theme=light#bedroom")
        await page.locator("#doc").wait_for()
        self.assertEqual(await page.locator(
            '#doc a[href="#doc:2026-11-10_U4_Bedroom_R2_Installation-Method_Amendment_EN"]'
        ).count(), 1)
        await page.close()


if __name__ == "__main__":
    unittest.main()
