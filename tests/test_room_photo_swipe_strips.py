"""Regression and usability checks for mobile room-page photo swipe strips."""
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate


class RoomPhotoSwipeStripsTests(unittest.IsolatedAsyncioTestCase):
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

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_mobile_swipe_strips_shared_component_and_independence(self):
        for lang, theme in (("en", "light"), ("es", "dark"), ("ru", "light")):
            with self.subTest(lang=lang, theme=theme):
                ctx = await self.browser.new_context(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
                page = await ctx.new_page()
                errors = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                await gate.setup_network_stubs(page, self.base_url)

                await page.goto(f"{self.base_url}/index.html?lang={lang}&theme={theme}#kitchen", wait_until="domcontentloaded")
                await page.wait_for_selector("#sec-renders [data-u4-strip]", timeout=10000)
                await page.wait_for_selector("#sec-visuals [data-u4-strip]", timeout=10000)
                await page.wait_for_timeout(200)

                state = await page.evaluate("""() => {
                    const readStrip = secId => {
                        const sec = document.querySelector(secId);
                        const strip = sec.querySelector('[data-u4-strip]');
                        const track = sec.querySelector('[data-u4-strip-track]');
                        const cards = Array.from(sec.querySelectorAll('.u4-gal-card'));
                        const prev = sec.querySelector('[data-u4-strip-step="-1"]');
                        const next = sec.querySelector('[data-u4-strip-step="1"]');
                        const pos = sec.querySelector('[data-u4-strip-pos]');
                        const cs = getComputedStyle(track);
                        const tr = track.getBoundingClientRect();
                        const c0 = cards[0].getBoundingClientRect();
                        const pr = prev.getBoundingClientRect();
                        const nr = next.getBoundingClientRect();
                        return {
                            heading: sec.querySelector('h2').innerText.trim(),
                            stripRole: strip.getAttribute('role'),
                            roleDesc: strip.getAttribute('aria-roledescription'),
                            total: cards.length,
                            posText: pos.innerText.trim(),
                            posAria: pos.getAttribute('aria-label') || '',
                            display: cs.display,
                            snapType: cs.scrollSnapType,
                            trackWidth: Math.round(tr.width),
                            card0Width: Math.round(c0.width),
                            prevBox: { w: Math.round(pr.width), h: Math.round(pr.height), disabled: prev.disabled, aria: prev.getAttribute('aria-label') },
                            nextBox: { w: Math.round(nr.width), h: Math.round(nr.height), disabled: next.disabled, aria: next.getAttribute('aria-label') },
                            alt0: cards[0].querySelector('img').getAttribute('alt') || '',
                            cap0: cards[0].querySelector('.u4-gal-cap').innerText.trim(),
                        };
                    };
                    return {
                        overflow: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                        renders: readStrip('#sec-renders'),
                        visuals: readStrip('#sec-visuals'),
                    };
                }""")

                self.assertEqual([], errors, f"Console/page errors on #kitchen ({lang}/{theme}): {errors}")
                self.assertEqual(0, state["overflow"], f"Horizontal overflow at 390px ({lang}/{theme})")

                for sec_name in ("renders", "visuals"):
                    s = state[sec_name]
                    self.assertEqual("region", s["stripRole"])
                    self.assertTrue(s["roleDesc"])
                    self.assertGreaterEqual(s["total"], 2)
                    self.assertEqual(f"1 / {s['total']}", s["posText"])
                    self.assertIn(str(s["total"]), s["posAria"])
                    self.assertEqual("flex", s["display"])
                    self.assertIn("x", s["snapType"])
                    self.assertIn("mandatory", s["snapType"])
                    self.assertLessEqual(abs(s["trackWidth"] - s["card0Width"]), 2)
                    self.assertGreaterEqual(s["prevBox"]["w"], 44)
                    self.assertGreaterEqual(s["prevBox"]["h"], 44)
                    self.assertGreaterEqual(s["nextBox"]["w"], 44)
                    self.assertGreaterEqual(s["nextBox"]["h"], 44)
                    self.assertTrue(s["prevBox"]["disabled"])
                    self.assertFalse(s["nextBox"]["disabled"])
                    self.assertTrue(s["prevBox"]["aria"])
                    self.assertTrue(s["nextBox"]["aria"])
                    self.assertTrue(s["alt0"])
                    self.assertTrue(s["cap0"])

                self.assertNotEqual(state["renders"]["heading"], state["visuals"]["heading"])

                # Step #sec-renders forward by button click; #sec-visuals must stay at 1 / M
                await page.locator('#sec-renders [data-u4-strip-step="1"]').click()
                await page.wait_for_timeout(150)
                self.assertEqual(f"2 / {state['renders']['total']}", (await page.locator("#sec-renders [data-u4-strip-pos]").inner_text()).strip())
                self.assertEqual(f"1 / {state['visuals']['total']}", (await page.locator("#sec-visuals [data-u4-strip-pos]").inner_text()).strip())

                # Keyboard ArrowRight / ArrowLeft on #sec-visuals track
                await page.locator("#sec-visuals [data-u4-strip-track]").focus()
                await page.keyboard.press("ArrowRight")
                await page.wait_for_timeout(150)
                self.assertEqual(f"2 / {state['visuals']['total']}", (await page.locator("#sec-visuals [data-u4-strip-pos]").inner_text()).strip())
                await page.keyboard.press("ArrowLeft")
                await page.wait_for_timeout(150)
                self.assertEqual(f"1 / {state['visuals']['total']}", (await page.locator("#sec-visuals [data-u4-strip-pos]").inner_text()).strip())

                # Tap active slide #2 in #sec-renders -> opens zoom/pan lightbox on index 2 / N
                await page.locator('#sec-renders [data-u4-gal-idx="1"]').click()
                await page.wait_for_selector("#u4GalLightbox:not([hidden])", timeout=5000)
                kicker = (await page.locator("#u4LbKicker").inner_text()).strip()
                self.assertIn(f"2 / {state['renders']['total']}", kicker)
                await page.locator('#u4GalLightbox [data-u4-zoom-in]').click()
                self.assertEqual("125%", (await page.locator('#u4GalLightbox [data-u4-zoom-reset]').inner_text()).strip())
                await page.locator("#u4LbClose").click()

                await ctx.close()

    async def test_desktop_keeps_grid_and_all_rooms_plans_reachability(self):
        # 1. Desktop grid check
        dctx = await self.browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        dpage = await dctx.new_page()
        await gate.setup_network_stubs(dpage, self.base_url)
        await dpage.goto(f"{self.base_url}/index.html?lang=en&theme=light#kitchen", wait_until="domcontentloaded")
        await dpage.wait_for_selector("#sec-renders [data-u4-strip-track]", timeout=10000)
        desktop_state = await dpage.evaluate("""() => {
            const track = document.querySelector('#sec-renders [data-u4-strip-track]');
            const nav = document.querySelector('#sec-renders [data-u4-strip-nav]');
            const cards = Array.from(document.querySelectorAll('#sec-renders .u4-gal-card'));
            return {
                display: getComputedStyle(track).display,
                navDisplay: getComputedStyle(nav).display,
                card0Y: Math.round(cards[0].getBoundingClientRect().top),
                card1Y: Math.round(cards[1].getBoundingClientRect().top),
            };
        }""")
        self.assertEqual("grid", desktop_state["display"])
        self.assertEqual("none", desktop_state["navDisplay"])
        self.assertEqual(desktop_state["card0Y"], desktop_state["card1Y"], "Desktop cards should sit side-by-side in a grid row")
        await dctx.close()

        # 2. Mobile 390x844 Plans & Docs reachability + 0 overflow across all room pages
        mctx = await self.browser.new_context(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
        mpage = await mctx.new_page()
        await gate.setup_network_stubs(mpage, self.base_url)
        await mpage.goto(f"{self.base_url}/index.html?lang=en&theme=light#home", wait_until="domcontentloaded")
        rooms = await mpage.evaluate("() => PAGES.filter(p => p.key !== 'home' && p.key !== 'roadmap' && p.key !== 'decisions').map(p => p.key)")
        for rk in rooms:
            await mpage.goto(f"{self.base_url}/index.html?lang=en&theme=light#{rk}", wait_until="domcontentloaded")
            await mpage.wait_for_selector("#sec-docs", timeout=10000)
            await mpage.wait_for_timeout(120)
            metrics = await mpage.evaluate("""() => {
                const docs = document.querySelector('#sec-docs');
                const docsTop = Math.round(docs.getBoundingClientRect().top + window.scrollY);
                const imgs = Array.from(document.querySelectorAll('.u4-lead-pic img, .u4-photo-strip .u4-gal-card img'));
                const cropped = imgs.filter(im => {
                    const cs = getComputedStyle(im);
                    if (cs.objectFit === 'cover') return true;
                    if (!im.complete || !im.naturalWidth || !im.naturalHeight) return false;
                    const r = im.getBoundingClientRect();
                    if (!r.width || !r.height) return false;
                    return Math.abs((r.width / r.height) / (im.naturalWidth / im.naturalHeight) - 1) > 0.03;
                }).map(im => im.getAttribute('src'));
                const leadImg = document.querySelector('.u4-lead-pic img');
                const stripImg = document.querySelector('.u4-photo-strip .u4-gal-card img');
                const leadRect = leadImg ? leadImg.getBoundingClientRect() : null;
                const stripRect = stripImg ? stripImg.getBoundingClientRect() : null;
                return {
                    docsTop,
                    cropped,
                    railDocsLink: Boolean(document.querySelector('nav.rail a.subsec-link[data-sec="sec-docs"]')),
                    overflow: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                    leadSrc: leadImg ? (leadImg.getAttribute('src') || '') : '',
                    leadW: leadRect ? leadRect.width : 0,
                    leadH: leadRect ? leadRect.height : 0,
                    stripH: stripRect ? stripRect.height : 0,
                    stripFit: stripImg ? getComputedStyle(stripImg).objectFit : '',
                };
            }""")
            self.assertEqual(0, metrics["overflow"], f"Overflow on #{rk} at 390px")
            # 2026-12-10 (Tisa): photos show whole at their natural aspect ratio on mobile; the 16beb1f pixel budget
            # (Plans & Docs within 1.15 screens via 124-138px cropped images) is retired. Plans & Docs stays one tap away in the menu.
            self.assertEqual([], metrics["cropped"], f"#{rk} images must not be cropped or squashed at 390px")
            self.assertTrue(metrics["railDocsLink"], f"#{rk} Plans & Docs must stay one tap away in the menu")
            if metrics["stripH"] > 0:
                self.assertEqual("contain", metrics["stripFit"], f"#{rk} mobile swipe strip image must not crop portrait renders/diagrams")
            if rk == "bathroom":
                self.assertIn("2026-11-26_Unit4-Bathroom-RevR3-Locked-3Bay-Doorway-Reference-Render.jpg", metrics["leadSrc"])
                ratio = metrics["leadH"] / max(1.0, metrics["leadW"])
                self.assertGreater(ratio, 1.25, f"Bathroom portrait lead photo was cropped ({metrics['leadW']}x{metrics['leadH']})")
        await mctx.close()


if __name__ == "__main__":
    unittest.main()
