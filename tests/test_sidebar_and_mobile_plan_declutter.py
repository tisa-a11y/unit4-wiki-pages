"""TDD Regression Suite for Side-Panel Removal, Plan Top Declutter & Swipe Navigation (Bead unit4-f9t).

Covers Tisa's 2026-12-09 directives ([RUL-20261209-01, -02, -03]):
  1. Remove Interactive Plans from the side panel (`nav#rail` on desktop & mobile `☰ Menu`, and standalone
     `#u4hStandaloneRail` drawer), while keeping `#u4-home-plans-strip` on `#home`, room-page plan links, and
     `<select id="jump">` intact.
  2. Remove other-plans switchers (`.u4h-seg-switch` and `All Plans ▾` `#u4hAllPlansBtn`) from `.u4h-topbar`
     while keeping `(← <Room>, EN/ES/RU, ☀/☾, ↻, ⊕ Note / Pin, Print PDF, ☰ Menu)`.
  3. Move active hold banners (`#u4hHoldStrip`, `#u4gHoldStrip`), update banners (`#keUpdateLine`), datum
     strips (`.u4h-datum-strip`), and measurement drawers (`#u4PlanFacts`, `#u4-working-drawings`) below the
     active plan step so zero holds/updates/notes clutter the top above the usable `<svg>` drawing, placing
     every plan's primary `<svg>` high on a `390x844` phone (`firstSvgTop <= 310px` across all 10 plans).
  4. Horizontal touch swipe navigation (`swipe left -> Next step`, `swipe right -> Previous step`) across
     interactive plans from any scroll depth, automatically resetting scroll to the top of the new step while
     ignoring swipes on sliders, inputs, armed pins, and zoomed-in drawings.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402


ALL_10_PLAN_SLUGS = (
    "bathroom-electrical",
    "bathroom-tile",
    "bathroom-wainscot",
    "kitchen-electrical",
    "kitchen-west-ks4",
    "kitchen-hood-exhaust",
    "kitchen-floor-plan",
    "dining-subpanel",
    "attic-hatch",
    "hvac-layout",
    "murphy-door",
)

DISPATCH_SWIPE_JS = """([selector, x0, y0, x1, y1]) => {
    const target = document.querySelector(selector) || document.body;
    const mkTouch = (x, y) => new Touch({
        identifier: 1,
        target,
        clientX: x,
        clientY: y,
        pageX: x + window.scrollX,
        pageY: y + window.scrollY,
        screenX: x,
        screenY: y,
    });
    const t0 = mkTouch(x0, y0);
    const tm = mkTouch((x0 + x1) / 2, (y0 + y1) / 2);
    const t1 = mkTouch(x1, y1);
    target.dispatchEvent(new TouchEvent('touchstart', { bubbles: true, cancelable: true, touches: [t0], targetTouches: [t0], changedTouches: [t0] }));
    target.dispatchEvent(new TouchEvent('touchmove', { bubbles: true, cancelable: true, touches: [tm], targetTouches: [tm], changedTouches: [tm] }));
    target.dispatchEvent(new TouchEvent('touchend', { bubbles: true, cancelable: true, touches: [], targetTouches: [], changedTouches: [t1] }));
}"""


class SidebarAndMobilePlanDeclutterTests(unittest.IsolatedAsyncioTestCase):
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
        self.browser = await self.playwright.chromium.launch(
            **({"executable_path": exe} if exe else {})
        )

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_side_panel_excludes_interactive_plans_and_topbar_removes_other_plan_switchers(self):
        ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        try:
            for route in ("#home", "#kitchen", "#bathroom", "#electrical"):
                await page.goto(f"{self.base_url}/?lang=en{route}")
                await page.wait_for_selector("nav#rail", state="visible", timeout=10000)
                await page.wait_for_timeout(180)
                rail_audit = await page.evaluate(
                    """() => {
                        const rail = document.getElementById('rail');
                        return {
                            hasPlansGrp: Boolean(document.getElementById('u4-rail-plans-grp')),
                            railPlanLinks: [...rail.querySelectorAll('a[href*="#plan:"], .u4-rail-plan-link, .u4-rail-pdf-btn, .rail-doc-link.is-interactive')].map(
                                el => (el.getAttribute('href') || el.textContent || '').trim()
                            ),
                            roomLinksCount: rail.querySelectorAll('a.room-main-link, a[href="#home"], a[href="#kitchen"], a[href="#bathroom"]').length,
                            jumpPlansCount: document.querySelectorAll('#jump #u4-jump-plans-grp option').length,
                        };
                    }"""
                )
                self.assertFalse(rail_audit["hasPlansGrp"], f"[{route}] #u4-rail-plans-grp must be removed: {rail_audit}")
                self.assertEqual(rail_audit["railPlanLinks"], [], f"[{route}] nav#rail leaked interactive plan rows: {rail_audit}")
                self.assertGreaterEqual(rail_audit["roomLinksCount"], 3)
                self.assertEqual(rail_audit["jumpPlansCount"], len(ALL_10_PLAN_SLUGS))

            for lang in ("es", "ru", "en"):
                await page.goto(f"{self.base_url}/?lang={lang}#kitchen")
                await page.wait_for_selector("nav#rail", state="visible", timeout=10000)
                await page.wait_for_timeout(150)
                reinjected = await page.evaluate(
                    """() => ({
                        hasPlansGrp: Boolean(document.getElementById('u4-rail-plans-grp')),
                        railInteractiveCount: document.querySelectorAll('#rail a[href*="#plan:"], #rail .u4-rail-plan-link, #rail .rail-doc-link.is-interactive').length,
                        mainInteractiveCount: document.querySelectorAll('main a[href*="#plan:"], main [data-plan-slug]').length,
                    })"""
                )
                self.assertFalse(reinjected["hasPlansGrp"])
                self.assertEqual(reinjected["railInteractiveCount"], 0)
                self.assertGreaterEqual(reinjected["mainInteractiveCount"], 1)

            await page.goto(f"{self.base_url}/?lang=en#home")
            await page.wait_for_selector("#u4-home-plans-strip", state="visible", timeout=10000)
            home_strip = await page.evaluate(
                """() => ({
                    planCards: document.querySelectorAll('#u4-home-plans-strip a.u4-home-plan-chip').length,
                    pdfBtns: document.querySelectorAll('#u4-home-plans-strip a.u4-home-plan-pdf[data-direct-pdf="1"]').length,
                })"""
            )
            self.assertEqual(home_strip["planCards"], len(ALL_10_PLAN_SLUGS))
            self.assertEqual(home_strip["pdfBtns"], len(ALL_10_PLAN_SLUGS))

            # Standalone plan drawer excludes Interactive Plans AND topbar excludes .u4h-seg-switch & #u4hAllPlansBtn
            await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en")
            await page.wait_for_selector("#u4hSidebarBtn", state="visible", timeout=10000)
            topbar_check = await page.evaluate(
                """() => ({
                    otherPlanSwitchers: document.querySelectorAll('#u4hTopbar .u4h-seg-switch, #u4hAllPlansBtn, #u4hAllPlansPop').length,
                    keptControls: ['#u4hBackLink', '#u4hSidebarBtn', '#u4hLangBtn', '#u4hThemeBtn', '#u4hRefreshBtn', '#u4TopbarPinBtn', '#u4hPdfBtn']
                        .filter(sel => {
                            const el = document.querySelector(sel);
                            return el && el.offsetWidth > 0 && el.offsetHeight > 0;
                        }).length,
                })"""
            )
            self.assertEqual(topbar_check["otherPlanSwitchers"], 0, f"Other-plans switchers must be gone: {topbar_check}")
            self.assertEqual(topbar_check["keptControls"], 7, f"All 7 retained topbar controls must stay visible: {topbar_check}")

            await page.click("#u4hSidebarBtn")
            await page.wait_for_selector("#u4hStandaloneRail.is-open", state="visible", timeout=5000)
            standalone_rail = await page.evaluate(
                """() => {
                    const rail = document.getElementById('u4hStandaloneRail');
                    return {
                        groups: [...rail.querySelectorAll('.u4h-grail-grp')].map(g => g.textContent.trim()),
                        planLinks: [...rail.querySelectorAll('a[href*="/plans/"], a[href*="plans/"], a[href*="#plan:"]')].map(a => a.getAttribute('href')),
                        wikiRoomLinks: rail.querySelectorAll('a.u4h-grail-link').length,
                    };
                }"""
            )
            self.assertEqual(standalone_rail["planLinks"], [])
            self.assertNotIn("Interactive Plans", standalone_rail["groups"])
            self.assertGreaterEqual(standalone_rail["wikiRoomLinks"], 8)
            self.assertEqual(errors, [], f"Unexpected page errors: {errors}")
        finally:
            await ctx.close()

    async def test_mobile_top_decluttered_holds_moved_below_and_svg_near_top_across_all_10_plans(self):
        ctx = await self.browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
        )
        page = await ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        try:
            cases = [(slug, "en") for slug in ALL_10_PLAN_SLUGS] + [
                ("kitchen-electrical", "es"),
                ("kitchen-floor-plan", "es"),
                ("attic-hatch", "es"),
                ("hvac-layout", "es"),
                ("murphy-door", "es"),
            ]
            for slug, lang in cases:
                with self.subTest(plan=slug, lang=lang):
                    errors.clear()
                    await page.goto(f"{self.base_url}/plans/{slug}/?lang={lang}&embed=1")
                    await page.wait_for_selector("#u4hTopbar", state="visible", timeout=10000)
                    await page.wait_for_selector("#u4hBody svg, #u4gBody svg", state="visible", timeout=10000)
                    await page.wait_for_timeout(200)

                    metrics = await page.evaluate(
                        """() => {
                            const tb = document.getElementById('u4hTopbar');
                            const tbRect = tb.getBoundingClientRect();
                            const tbPos = getComputedStyle(tb).position;
                            const sb = document.getElementById('u4hSidebarBtn');
                            const sbRect = sb ? sb.getBoundingClientRect() : null;
                            const sbText = sb ? (sb.innerText || '').trim() : '';
                            const smallBtns = [...tb.querySelectorAll('button, a.u4h-nav-link, a.u4h-mini-btn')]
                                .filter(el => {
                                    const s = getComputedStyle(el);
                                    const r = el.getBoundingClientRect();
                                    return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0;
                                })
                                .filter(el => el.getBoundingClientRect().height < 35.5)
                                .map(el => ({ id: el.id || el.className, h: Math.round(el.getBoundingClientRect().height * 10) / 10 }));
                            const svgs = [...document.querySelectorAll('#u4hBody svg, #u4gBody svg')]
                                .map(s => s.getBoundingClientRect())
                                .filter(r => r.width > 120 && r.height > 60);
                            const firstSvg = svgs[0] || null;
                            const notesAboveSvg = ['#u4hHoldStrip', '#u4gHoldStrip', '#keUpdateLine', '#u4PlanFacts', '.u4h-datum-strip']
                                .filter(sel => {
                                    const el = document.querySelector(sel);
                                    if (!el || !firstSvg) return false;
                                    const cs = getComputedStyle(el);
                                    const r = el.getBoundingClientRect();
                                    if (cs.display === 'none' || cs.visibility === 'hidden' || r.height < 1) return false;
                                    return r.top < firstSvg.top;
                                });
                            const otherSwitchers = document.querySelectorAll('#u4hTopbar .u4h-seg-switch, #u4hAllPlansBtn').length;
                            return {
                                topbarH: Math.round(tbRect.height),
                                topbarPos: tbPos,
                                sbLeft: sbRect ? Math.round(sbRect.left) : -1,
                                sbTop: sbRect ? Math.round(sbRect.top) : -1,
                                sbText,
                                smallBtns,
                                notesAboveSvg,
                                otherSwitchers,
                                overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
                                firstSvgTop: firstSvg ? Math.round(firstSvg.top) : null,
                            };
                        }"""
                    )

                    self.assertEqual(metrics["otherSwitchers"], 0, f"[{slug} {lang}] Other-plan switchers leaked: {metrics}")
                    self.assertEqual(metrics["notesAboveSvg"], [], f"[{slug} {lang}] Hold/update/facts notes still above SVG: {metrics}")
                    self.assertLessEqual(metrics["topbarH"], 88, f"[{slug} {lang}] Mobile #u4hTopbar too tall: {metrics}")
                    self.assertNotIn(metrics["topbarPos"], ("sticky", "fixed"))
                    self.assertGreaterEqual(metrics["sbLeft"], 240)
                    self.assertLessEqual(metrics["sbTop"], 50)
                    self.assertGreaterEqual(len(metrics["sbText"]), 4)
                    self.assertEqual(metrics["smallBtns"], [])
                    self.assertLessEqual(metrics["overflowPx"], 2)
                    self.assertIsNotNone(metrics["firstSvgTop"])
                    self.assertLessEqual(
                        metrics["firstSvgTop"],
                        310,
                        f"[{slug} {lang}] Primary plan SVG pushed too far down ({metrics['firstSvgTop']}px > 310px): {metrics}",
                    )
                    self.assertEqual(errors, [], f"[{slug} {lang}] Page errors: {errors}")

            # Verify @media print hides the mobile sticky floating pin pill
            await page.emulate_media(media="print")
            pin_print_disp = await page.evaluate(
                "() => { const el = document.getElementById('u4PinFloatingPill'); return el ? getComputedStyle(el).display : 'none'; }"
            )
            self.assertEqual(pin_print_disp, "none")
            await page.emulate_media(media="screen")
        finally:
            await ctx.close()

    async def test_horizontal_touch_swipe_navigates_plan_steps_and_resets_scroll(self):
        ctx = await self.browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
        )
        page = await ctx.new_page()
        await gate.setup_network_stubs(page, self.base_url)
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        try:
            for slug in ("kitchen-hood-exhaust", "kitchen-electrical", "kitchen-floor-plan", "bathroom-tile", "attic-hatch", "murphy-door"):
                with self.subTest(plan=slug):
                    await page.goto(f"{self.base_url}/plans/{slug}/?standalone=1&lang=en")
                    await page.wait_for_selector(".u4h-tab-nav-shell [role='tablist'] .u4h-clickable-tab", state="visible", timeout=10000)
                    await page.wait_for_timeout(160)

                    active0 = await page.evaluate(
                        "() => [...document.querySelectorAll('.u4h-tab-nav-shell [role=\"tablist\"] .u4h-clickable-tab')].findIndex(b => b.getAttribute('aria-selected') === 'true')"
                    )
                    self.assertEqual(active0, 0)

                    # Scroll halfway down the page so the user is far below the top tabs, then swipe LEFT -> advances to Step 2 and resets scroll!
                    await page.evaluate("() => window.scrollTo(0, 260)")
                    await page.wait_for_timeout(60)
                    await page.evaluate(DISPATCH_SWIPE_JS, ["#u4hBody", 320, 420, 80, 425])
                    await page.wait_for_timeout(120)

                    after_left = await page.evaluate(
                        """() => ({
                            idx: [...document.querySelectorAll('.u4h-tab-nav-shell [role="tablist"] .u4h-clickable-tab')].findIndex(b => b.getAttribute('aria-selected') === 'true'),
                            scrollY: Math.round(window.scrollY),
                        })"""
                    )
                    self.assertEqual(after_left["idx"], 1, f"[{slug}] Swipe left did not advance to step index 1: {after_left}")
                    self.assertLessEqual(after_left["scrollY"], 12, f"[{slug}] Swipe left did not reset scroll to top: {after_left}")

                    # Swipe RIGHT -> returns to Step 1!
                    await page.evaluate(DISPATCH_SWIPE_JS, ["#u4hBody", 80, 420, 320, 425])
                    await page.wait_for_timeout(120)
                    after_right_idx = await page.evaluate(
                        "() => [...document.querySelectorAll('.u4h-tab-nav-shell [role=\"tablist\"] .u4h-clickable-tab')].findIndex(b => b.getAttribute('aria-selected') === 'true')"
                    )
                    self.assertEqual(after_right_idx, 0, f"[{slug}] Swipe right did not return to step index 0")

            # Non-interference guard: swiping horizontally inside a zoomed-in drawing (>1x) must pan, NOT flip steps
            await page.goto(f"{self.base_url}/plans/kitchen-floor-plan/?standalone=1&lang=en")
            await page.wait_for_selector(".u4-zoom-viewport", state="visible", timeout=10000)
            await page.evaluate("() => window.U4ZoomPan && window.U4ZoomPan.setPrimaryZoom && window.U4ZoomPan.setPrimaryZoom(1.8)")
            await page.wait_for_timeout(80)
            await page.evaluate(DISPATCH_SWIPE_JS, [".u4-zoom-viewport", 320, 300, 80, 305])
            await page.wait_for_timeout(100)
            idx_while_zoomed = await page.evaluate(
                "() => [...document.querySelectorAll('.u4h-tab-nav-shell [role=\"tablist\"] .u4h-clickable-tab')].findIndex(b => b.getAttribute('aria-selected') === 'true')"
            )
            self.assertEqual(idx_while_zoomed, 0, "Swiping inside a zoomed-in SVG viewport must not flip steps!")
            self.assertEqual(errors, [], f"Unexpected errors during swipe tests: {errors}")
        finally:
            await ctx.close()


if __name__ == "__main__":
    unittest.main()
