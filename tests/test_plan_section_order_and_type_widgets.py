"""Browser verification for Plans & Docs group ordering, newest-first dates, and 3 distinct plan-type widgets (unit4-c4f).

Contracts verified:
  1. Every room page orders collapsible plan groups strictly:
     Interactive Plans -> Guided Plans -> Builder Plans -> Reference.
  2. Plans sort newest first within each group. Room catalogs appear before galleries.
  3. Home links to the current electrical documents and the two relevant room pages.
  4. Interactive, Guided, and Builder plan sections and cards render 3 distinct
     inline vector icons and 3 distinct visual widget color treatments in Light and Dark,
     with EN/ES/RU labels and zero horizontal overflow at 390x844 and 1440x900.
"""

from __future__ import annotations

import functools
import http.server
import socketserver
import threading
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # pragma: no cover
        pass


class _ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


RANK_MAP = {"interactive": 0, "guided": 1, "builder": 2, "reference": 3, "other": 4}


class PlanSectionOrderAndTypeWidgetsTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(_QuietHandler, directory=str(ROOT))
        cls.httpd = _ThreadedTCPServer(("127.0.0.1", 0), handler)
        cls.port = cls.httpd.server_address[1]
        cls.base_url = f"http://127.0.0.1:{cls.port}"
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    async def asyncSetUp(self):
        self.pw = await async_playwright().start()
        exe = gate.find_chromium_executable()
        launch_kwargs = {"headless": True}
        if exe:
            launch_kwargs["executable_path"] = exe
        self.browser = await self.pw.chromium.launch(**launch_kwargs)

    async def asyncTearDown(self):
        await self.browser.close()
        await self.pw.stop()

    async def test_all_rooms_and_home_order_dates_and_three_distinct_widgets(self):
        for vp in ({"width": 390, "height": 844}, {"width": 1440, "height": 900}):
            ctx = await self.browser.new_context(viewport=vp, reduced_motion="reduce")
            page = await ctx.new_page()
            await gate.setup_network_stubs(page, self.base_url)

            # Home exposes only the current electrical routes in each locale.
            for lang in ("en", "es", "ru"):
                await page.goto(f"{self.base_url}/index.html?lang={lang}&theme=light#home", wait_until="domcontentloaded")
                focus = page.locator("#u4-home-focus-week")
                await focus.wait_for(timeout=10000)
                suffix = "ES" if lang == "es" else "EN"
                electrical_parts = "2026-12-10_U4_Kitchen-Electrical_Guided_Part-"
                expected_links = [
                    f"#doc:2026-12-08_U4_Kitchen-Electrical_Guided-Plan_R14_{suffix}",
                    "#kitchen",
                    f"#doc:{electrical_parts}2_Fridge-Wall_{suffix}",
                    f"#doc:{electrical_parts}3_Sink-Wall_{suffix}",
                    f"#doc:{electrical_parts}4_Range-Wall_{suffix}",
                    f"#doc:{electrical_parts}5_Kitchen-Lights_{suffix}",
                    f"#doc:2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_{suffix}",
                    "#electrical",
                ]
                links = await focus.locator("a").evaluate_all("(links) => links.map(a => a.getAttribute('href'))")
                self.assertEqual(expected_links, links)
                self.assertEqual(0, await page.locator("#u4-home-plans-strip").count())
                self.assertFalse(await page.evaluate("document.documentElement.scrollWidth > window.innerWidth"))

                await focus.locator(f'a[href="{expected_links[0]}"]').click()
                await page.locator("#doc .viewer").wait_for(timeout=10000)
                doc = await page.evaluate("window.__u4ActiveDocContext")
                self.assertEqual(expected_links[0].removeprefix("#doc:"), doc["id"])
                self.assertTrue(await page.locator("#doc .u4-direct-pdf-btn").get_attribute("href"))

            # Check room catalogs across EN/ES/RU on Kitchen, Electrical, and Bathroom, and all rooms in EN.
            rooms = await page.evaluate("() => PAGES.filter(p => !['home','roadmap','decisions'].includes(p.key)).map(p => p.key)")
            for rk in rooms:
                langs = ("en", "es", "ru") if rk in ("kitchen", "electrical", "bathroom") else ("en",)
                for lang in langs:
                    for theme in (("light", "dark") if (rk == "kitchen" and lang == "en") else ("light",)):
                        await page.goto(f"{self.base_url}/index.html?lang={lang}&theme={theme}#{rk}", wait_until="domcontentloaded")
                        await page.wait_for_selector("#sec-docs", timeout=10000)
                        await page.wait_for_timeout(80)
                        st = await page.evaluate("""() => {
                            const docs = document.getElementById('sec-docs');
                            const groups = [...docs.querySelectorAll('details.u4-doc-group')];
                            const galleries = [...document.querySelectorAll('#sec-renders, #sec-visuals')];
                            return {
                                overflow: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                                docsBeforeGalleries: galleries.every(g => Boolean(docs.compareDocumentPosition(g) & Node.DOCUMENT_POSITION_FOLLOWING)),
                                groups: groups.map(g => {
                                    const kind = g.getAttribute('data-plan-group-kind') || 'other';
                                    const sum = g.querySelector('summary');
                                    const ico = g.querySelector('.u4-doc-group-ico');
                                    const cards = [...g.querySelectorAll('a.u4-plan-card')];
                                    return {
                                        kind,
                                        heading: (g.querySelector('.u4-doc-group-hd') || {}).innerText || '',
                                        groupIconSvg: ico ? ico.innerHTML.trim() : '',
                                        summaryBorderLeft: sum ? getComputedStyle(sum).borderLeftColor : '',
                                        tileBg: ico ? getComputedStyle(ico).backgroundColor : '',
                                        dates: cards.map(c => {
                                            const dp = c.querySelector('[data-u4-plan-date]');
                                            return dp ? (dp.getAttribute('data-u4-plan-date') || '') : '';
                                        }),
                                        cardKinds: cards.map(c => c.getAttribute('data-plan-kind') || ''),
                                        cardIcons: cards.map(c => (c.querySelector('.u4-plan-type-tile svg') ? 1 : 0)),
                                        cardPills: cards.map(c => ((c.querySelector('.u4-plan-type-pill') || {}).innerText || '').trim()),
                                    };
                                }),
                            };
                        }""")
                        self.assertEqual(0, st["overflow"], f"Overflow on #{rk} ({lang}/{theme} @ {vp['width']}w)")
                        self.assertTrue(st["docsBeforeGalleries"], f"Plans & Docs must precede the galleries on #{rk}")
                        ranks = [RANK_MAP[g["kind"]] for g in st["groups"]]
                        self.assertEqual(ranks, sorted(ranks), f"#{rk} ({lang}) wrong group order: {[g['kind'] for g in st['groups']]}")
                        for g in st["groups"]:
                            non_empty_dates = [d for d in g["dates"] if d]
                            self.assertEqual(
                                len(non_empty_dates), len(g["dates"]),
                                f"#{rk} ({lang}) group {g['kind']} has undated plan(s): {g['dates']}",
                            )
                            self.assertEqual(
                                non_empty_dates,
                                sorted(non_empty_dates, reverse=True),
                                f"#{rk} ({lang}) group {g['kind']} not sorted newest-first: {non_empty_dates}",
                            )
                            self.assertTrue(all(x == 1 for x in g["cardIcons"]))
                            self.assertTrue(all(bool(p) for p in g["cardPills"]))

                        if rk == "kitchen":
                            by_kind = {g["kind"]: g for g in st["groups"]}
                            self.assertEqual(["interactive", "guided", "builder", "reference"], [g["kind"] for g in st["groups"]])
                            # Verify 3 plan types have 3 distinct icons AND 3 distinct tile colors AND 3 distinct border colors
                            three = [by_kind["interactive"], by_kind["guided"], by_kind["builder"]]
                            self.assertEqual(3, len({g["groupIconSvg"] for g in three}), "Expected 3 distinct SVG icons across Interactive/Guided/Builder")
                            self.assertEqual(3, len({g["tileBg"] for g in three}), f"Expected 3 distinct widget tile colors ({theme}): {[g['tileBg'] for g in three]}")
                            self.assertEqual(3, len({g["summaryBorderLeft"] for g in three}), f"Expected 3 distinct left accent borders ({theme})")

            await ctx.close()


if __name__ == "__main__":
    unittest.main()
