"""Mobile menu: a tap on a room row toggles its group in place and keeps the menu open (2026-12-10, Tisa).

Only real page links (the group's Overview link and its section links) navigate and close the menu.
Nested rooms (HVAC > Attic Access) show only while their parent group is open. Desktop keeps the
room name as a link.
"""
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate

STATE_JS = """() => ({
    hash: location.hash,
    open: document.getElementById('rail').classList.contains('open'),
    groups: [...document.querySelectorAll('nav.rail .subdocs')].filter(b => !b.hidden && getComputedStyle(b).display !== 'none').map(b => b.dataset.for),
    atticVisible: (() => { const a = document.querySelector('nav.rail a[data-key="attic-access"]'); return Boolean(a && a.offsetParent); })(),
    kitchenExpanded: document.querySelector('nav.rail a[data-key="kitchen"]').getAttribute('aria-expanded'),
})"""


class MobileMenuCategoryToggleTests(unittest.IsolatedAsyncioTestCase):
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
        self.browser = await self.playwright.chromium.launch(**({"executable_path": executable} if executable else {}))

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_mobile_row_tap_toggles_group_and_keeps_menu_open(self):
        for lang, overview in (("en", "Overview"), ("es", "Resumen"), ("ru", "Обзор")):
            with self.subTest(lang=lang):
                ctx = await self.browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, reduced_motion="reduce")
                page = await ctx.new_page()
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                await gate.setup_network_stubs(page, self.base_url)
                await page.goto(f"{self.base_url}/index.html?lang={lang}#home", wait_until="domcontentloaded")
                await page.wait_for_selector("#menuBtn", timeout=10000)
                await page.wait_for_timeout(300)
                await page.tap("#menuBtn")
                await page.wait_for_timeout(200)
                st = await page.evaluate(STATE_JS)
                self.assertTrue(st["open"])
                self.assertFalse(st["atticVisible"], "Attic Access must stay hidden while HVAC is closed")

                for key in ("kitchen", "bathroom", "hvac"):
                    await page.tap(f'nav.rail a.rail-room-link[data-key="{key}"]')
                    await page.wait_for_timeout(150)
                st = await page.evaluate(STATE_JS)
                self.assertEqual("#home", st["hash"], "A room-row tap must not navigate")
                self.assertTrue(st["open"], "A room-row tap must keep the menu open")
                self.assertEqual(["kitchen", "bathroom", "hvac"], [g for g in st["groups"] if g in ("kitchen", "bathroom", "hvac")])
                self.assertEqual("true", st["kitchenExpanded"])
                self.assertTrue(st["atticVisible"], "Attic Access shows once HVAC is open")

                await page.tap('nav.rail a.rail-room-link[data-key="kitchen"]')
                await page.wait_for_timeout(150)
                st = await page.evaluate(STATE_JS)
                self.assertNotIn("kitchen", st["groups"], "A second tap closes the group")
                self.assertTrue(st["open"])

                first = page.locator('nav.rail .subdocs[data-for="bathroom"] a').first
                self.assertEqual(f"· {overview}", (await first.inner_text()).strip())
                self.assertEqual("#bathroom", await first.get_attribute("href"))
                await first.tap()
                await page.wait_for_timeout(400)
                st = await page.evaluate(STATE_JS)
                self.assertEqual("#bathroom", st["hash"], "Overview navigates to the room page")
                self.assertFalse(st["open"], "A page link closes the menu")

                heights = await page.evaluate("() => { document.getElementById('rail').classList.add('open'); return [...document.querySelectorAll('nav.rail .rail-item-row')].filter(r => r.offsetParent).map(r => Math.round(r.getBoundingClientRect().height)); }")
                self.assertTrue(all(h >= 44 for h in heights), f"Room rows must be >= 44px tall: {heights}")
                self.assertEqual([], errors)
                await ctx.close()

    async def test_desktop_room_name_still_navigates_and_overview_is_listed(self):
        ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        page = await ctx.new_page()
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(f"{self.base_url}/index.html?lang=en#home", wait_until="domcontentloaded")
        await page.wait_for_selector("nav#rail", state="visible", timeout=10000)
        await page.click('nav.rail a.rail-room-link[data-key="kitchen"]')
        await page.wait_for_timeout(400)
        st = await page.evaluate(STATE_JS)
        self.assertEqual("#kitchen", st["hash"])
        first = page.locator('nav.rail .subdocs[data-for="kitchen"] a').first
        self.assertTrue(await first.is_visible())
        self.assertEqual("· Overview", (await first.inner_text()).strip())
        await ctx.close()


if __name__ == "__main__":
    unittest.main()
