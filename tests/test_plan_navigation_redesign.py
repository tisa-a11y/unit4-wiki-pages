"""Behavior checks for the shared plan toolbar and current-part chooser."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate


class PlanNavigationRedesignTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server, cls.base_url = gate.start_server(ROOT)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    async def asyncSetUp(self):
        self.playwright = await async_playwright().start()
        exe = gate.find_chromium_executable()
        self.browser = await self.playwright.chromium.launch(**({"executable_path": exe} if exe else {}))

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_chooser_navigation_language_and_keyboard(self):
        page = await self.browser.new_page(viewport={"width": 390, "height": 844})
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme=light")
        summary = page.locator(".u4h-part-summary")
        await summary.wait_for()
        initial = await summary.inner_text()
        await page.locator(".u4h-tab-arrow.is-next").click()
        await page.wait_for_function("!document.querySelector('.u4h-part-summary').textContent.includes('Part 0')")
        self.assertNotEqual(await summary.inner_text(), initial)
        await summary.click()
        tabs = page.locator(".u4h-part-picker [role=tab]")
        selected_label = await tabs.nth(3).inner_text()
        await tabs.nth(3).click()
        await page.wait_for_function("document.querySelector('.u4h-part-picker') && !document.querySelector('.u4h-part-picker').open")
        self.assertIn(selected_label, await summary.inner_text())
        self.assertEqual(await summary.evaluate("el => el === document.activeElement"), True)
        await summary.click()
        await tabs.nth(3).focus()
        for key, index in (("ArrowRight", 4), ("ArrowRight", 5), ("ArrowLeft", 4), ("ArrowLeft", 3)):
            await page.keyboard.press(key)
            await page.wait_for_function(
                """index => {
                    const picker = document.querySelector('.u4h-part-picker[open]');
                    const tab = picker?.querySelectorAll('[role=tab]')[index];
                    return tab === document.activeElement && tab?.getAttribute('aria-selected') === 'true';
                }""",
                arg=index,
            )
        await page.keyboard.press("Enter")
        await page.wait_for_function("document.querySelector('.u4h-part-picker') && !document.querySelector('.u4h-part-picker').open")
        self.assertEqual(await summary.evaluate("el => el === document.activeElement"), True)
        await summary.click()
        await summary.press("Escape")
        self.assertFalse(await page.locator(".u4h-part-picker").evaluate("el => el.open"))
        await page.locator('#u4hLangBtn [data-lang="es"]').click()
        await page.wait_for_function("document.documentElement.lang === 'es'")
        self.assertIn("Elegir parte", await summary.get_attribute("aria-label"))
        before_refresh = await summary.inner_text()
        await page.locator("#u4hRefreshBtn").click()
        await page.wait_for_function("!document.querySelector('#u4hRefreshBtn').disabled")
        self.assertEqual(await summary.inner_text(), before_refresh)
        pdf_href = await page.locator("#u4hPdfBtn").get_attribute("href")
        self.assertIn("g-3-es.pdf", pdf_href)
        self.assertEqual(await page.locator(".u4h-inline-pdf-group").count(), 0)
        self.assertEqual((await page.locator("#u4hPdfBtn").inner_text()).strip(), "")
        self.assertTrue(await page.locator("#u4hPdfBtn").get_attribute("aria-label"))
        await page.close()

    async def test_navigation_surface_and_touch_targets_in_both_themes(self):
        page = await self.browser.new_page(viewport={"width": 390, "height": 844})
        await gate.setup_network_stubs(page, self.base_url)
        for theme in ("light", "dark"):
            with self.subTest(theme=theme):
                await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme={theme}")
                await page.locator("#u4TopbarPinBtn").wait_for()
                metrics = await page.evaluate("""() => {
                    const bar = document.querySelector('#u4hTopbar');
                    const controls = [...bar.querySelectorAll('button, a')];
                    return {
                        title: bar.querySelector('.u4h-plan-title').textContent,
                        height: bar.getBoundingClientRect().height,
                        overflow: document.documentElement.scrollWidth - innerWidth,
                        background: getComputedStyle(bar).backgroundColor,
                        undersized: controls.filter(el => el.getBoundingClientRect().height < 43.5).map(el => el.id || el.textContent),
                    };
                }""")
                self.assertTrue(metrics["title"])
                self.assertLessEqual(metrics["height"], 88)
                self.assertLessEqual(metrics["overflow"], 2)
                self.assertEqual(metrics["undersized"], [])
                self.assertEqual(metrics["background"], "rgb(230, 237, 240)" if theme == "light" else "rgb(32, 51, 63)")
        await page.close()


    async def test_320px_toolbar_keeps_all_controls_inside_the_viewport(self):
        page = await self.browser.new_page(viewport={"width": 320, "height": 720})
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme=light")
        await page.locator("#u4TopbarPinBtn").wait_for()
        metrics = await page.locator("#u4hTopbar").evaluate("""
            bar => {
                const bounds = bar.getBoundingClientRect();
                const controls = [...bar.querySelectorAll('button, a')];
                return {
                    height: bounds.height,
                    overflow: bar.scrollWidth - bar.clientWidth,
                    pageOverflow: document.documentElement.scrollWidth - innerWidth,
                    clipped: controls.filter(control => {
                        const rect = control.getBoundingClientRect();
                        return rect.left < bounds.left || rect.right > Math.min(bounds.right, innerWidth);
                    }).map(control => control.id || control.textContent),
                    undersized: controls.filter(control => {
                        const rect = control.getBoundingClientRect();
                        return rect.width < 43.5 || rect.height < 43.5;
                    }).map(control => control.id || control.textContent),
                    title: bar.querySelector('.u4h-plan-title').textContent,
                };
            }
        """)
        self.assertLessEqual(metrics["height"], 88)
        self.assertEqual(metrics["overflow"], 0)
        self.assertEqual(metrics["pageOverflow"], 0)
        self.assertEqual(metrics["clipped"], [])
        self.assertEqual(metrics["undersized"], [])
        self.assertEqual(metrics["title"], "Kitchen electrical")
        await page.close()


if __name__ == "__main__":
    unittest.main()
