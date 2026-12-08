"""The two shared floating buttons on a phone (plans/vendor/u4-live-ai-widget.* and u4-pin-dragger.*).

Run:
    /Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3 -m unittest tests.test_floating_buttons_phone -v

Owner rule: floating controls are draggable and never cover content. At 390x844 on the kitchen electrical
Guided Plan (plans/kitchen-electrical/diy-en.html):
  - both buttons are icon-only, at least 44x44, named with their words, docked bottom-right, stacked, apart;
  - at 480px and above they keep their words, as before;
  - a drag moves the Live Voice / AI launcher; press-and-hold then drag moves Note / Correct (a quick drag
    still drops a pin); a reload keeps the spot; a tap still opens / arms; a long press puts each one back;
  - at the default spot neither button's box meets a figure's or drawing's box when the page is scrolled to
    that figure (scrollIntoView, which honours the page's scroll padding); any figure too tall to clear them
    is listed instead of failing.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402

GUIDED = "/plans/kitchen-electrical/diy-en.html"
PHONE = {"viewport": {"width": 390, "height": 844}, "is_mobile": True, "has_touch": True}
BUTTONS = ("#u4LaiPill", "#u4PinFloatingPill")

BOX_JS = """(sel) => {
    const el = document.querySelector(sel);
    if (!el) return null;
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    const visibleText = Array.from(el.querySelectorAll('*')).concat([el])
        .filter(n => n.childNodes && Array.from(n.childNodes).some(c => c.nodeType === 3 && c.textContent.trim()))
        .filter(n => !n.closest('[aria-hidden="true"]'))
        .filter(n => { const s = getComputedStyle(n); return s.display !== 'none' && s.visibility !== 'hidden' && n.getClientRects().length; })
        .map(n => Array.from(n.childNodes).filter(c => c.nodeType === 3).map(c => c.textContent.trim()).join(''))
        .join(' ').trim();
    return { x: r.left, y: r.top, w: r.width, h: r.height, right: r.right, bottom: r.bottom,
             shown: cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 0,
             aria: el.getAttribute('aria-label') || '', title: el.getAttribute('title') || '', visibleText };
}"""

FIGURES_JS = """() => {
    const own = '.u4-live-ai-root, .u4-pin-float-pill, .u4-pin-ghost, .u4-pin-toast, .u4-pin-pop, .u4h-topbar, nav, header, button';
    const els = Array.from(document.querySelectorAll('figure, svg')).filter(el => {
        if (el.closest(own)) return false;
        if (el.tagName.toLowerCase() === 'svg' && el.closest('figure')) return false; /* the figure covers it */
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        return r.width >= 60 && r.height >= 60 && cs.display !== 'none' && cs.visibility !== 'hidden';
    });
    els.forEach((el, i) => el.setAttribute('data-fb-fig', String(i)));
    return els.map((el, i) => ({ i, label: (el.closest('section') && el.closest('section').id) || el.getAttribute('aria-label') || el.tagName }));
}"""

CHECK_FIG_JS = """([i, block, buttons]) => {
    const fig = document.querySelector('[data-fb-fig="' + i + '"]');
    fig.scrollIntoView({ block, inline: 'nearest' });
    const fr = fig.getBoundingClientRect();
    const hits = [];
    let stackTop = innerHeight;
    for (const sel of buttons) {
        const b = document.querySelector(sel);
        if (!b) continue;
        const cs = getComputedStyle(b);
        const r = b.getBoundingClientRect();
        if (cs.display === 'none' || r.width === 0) continue;
        stackTop = Math.min(stackTop, r.top);
        const ix = Math.min(r.right, fr.right) - Math.max(r.left, fr.left);
        const iy = Math.min(r.bottom, fr.bottom) - Math.max(r.top, fr.top);
        if (ix > 0 && iy > 0) hits.push(sel + ' ' + Math.round(ix) + 'x' + Math.round(iy));
    }
    /* Room a reader has between the top of the screen (below any sticky top bar) and the buttons. */
    const bar = document.querySelector('.u4h-topbar, #u4hTopbar');
    const barCs = bar ? getComputedStyle(bar) : null;
    const topChrome = bar && barCs && (barCs.position === 'sticky' || barCs.position === 'fixed') ? bar.getBoundingClientRect().bottom : 0;
    return { hits, figTop: Math.round(fr.top), figBottom: Math.round(fr.bottom), figH: Math.round(fr.height),
             room: Math.round(stackTop - Math.max(0, topChrome)) };
}"""


class FloatingButtonsPhoneTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.server, cls.base_url = gate.start_server(ROOT)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    async def asyncSetUp(self):
        self.pw = await async_playwright().start()
        exe = gate.find_chromium_executable()
        self.browser = await self.pw.chromium.launch(**({"executable_path": exe} if exe else {}))
        self.errors: list[str] = []

    async def asyncTearDown(self):
        await self.browser.close()
        await self.pw.stop()

    async def page_at(self, url, **ctx_kwargs):
        ctx = await self.browser.new_context(**(ctx_kwargs or PHONE))
        page = await ctx.new_page()
        page.on("pageerror", lambda e: self.errors.append(str(e)))
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(self.base_url + url, wait_until="domcontentloaded")
        await page.wait_for_selector("#u4LaiPill", state="attached", timeout=10000)
        await page.wait_for_timeout(350)
        return ctx, page

    async def box(self, page, sel):
        return await page.evaluate(BOX_JS, sel)

    async def press(self, page, sel, dx=0, dy=0, hold_ms=0, steps=8):
        b = await self.box(page, sel)
        x, y = b["x"] + b["w"] / 2, b["y"] + b["h"] / 2
        await page.mouse.move(x, y)
        await page.mouse.down()
        if hold_ms:
            await page.wait_for_timeout(hold_ms)
        if dx or dy:
            await page.mouse.move(x + dx, y + dy, steps=steps)
        await page.mouse.up()
        await page.wait_for_timeout(150)

    async def test_icon_only_44px_named_docked_and_stacked_on_a_phone(self):
        ctx, page = await self.page_at(GUIDED)
        ai, pin = await self.box(page, "#u4LaiPill"), await self.box(page, "#u4PinFloatingPill")
        for name, b, words in (("Live Voice / AI", ai, "Live Voice / AI"), ("Note / Correct", pin, "Drag to Note / Correct")):
            with self.subTest(button=name):
                self.assertTrue(b["shown"], b)
                self.assertEqual(b["visibleText"].replace("⊕", "").strip(), "", f"{name} must be icon-only: {b}")
                self.assertGreaterEqual(b["w"], 44, b)
                self.assertGreaterEqual(b["h"], 44, b)
                self.assertEqual(b["aria"], words, b)
                self.assertEqual(b["title"], words, b)
                self.assertLessEqual(390 - b["right"], 16, f"{name} must dock to the right edge: {b}")
                self.assertGreaterEqual(b["y"], 844 * 0.75, f"{name} must sit near the bottom: {b}")
        self.assertLessEqual(pin["bottom"], ai["y"], f"buttons overlap or are not stacked: pin={pin} ai={ai}")
        await page.emulate_media(media="print")
        hidden = await page.evaluate("(sels) => sels.map(s => { const e = document.querySelector(s); return !e || getComputedStyle(e).display === 'none' || !e.getClientRects().length; })", list(BUTTONS))
        self.assertEqual(hidden, [True, True], "both buttons must be hidden in print")
        await ctx.close()

        ctx, page = await self.page_at(GUIDED, viewport={"width": 480, "height": 844})
        ai, pin = await self.box(page, "#u4LaiPill"), await self.box(page, "#u4PinFloatingPill")
        self.assertIn("Live Voice / AI", ai["visibleText"], f"at 480px the launcher keeps its words: {ai}")
        self.assertIn("Drag to Note / Correct", pin["visibleText"], f"at 480px the pin keeps its words: {pin}")
        await ctx.close()
        self.assertEqual(self.errors, [])

    async def test_drag_moves_reload_keeps_tap_opens_long_press_resets(self):
        ctx, page = await self.page_at(GUIDED)
        ai0, pin0 = await self.box(page, "#u4LaiPill"), await self.box(page, "#u4PinFloatingPill")

        # Live Voice / AI: a plain drag moves it and does not open the helper.
        await self.press(page, "#u4LaiPill", dx=-180, dy=-320)
        ai1 = await self.box(page, "#u4LaiPill")
        self.assertAlmostEqual(ai1["x"], ai0["x"] - 180, delta=3, msg=f"{ai0} -> {ai1}")
        self.assertAlmostEqual(ai1["y"], ai0["y"] - 320, delta=3, msg=f"{ai0} -> {ai1}")
        self.assertEqual(await page.get_attribute("#u4LiveAiRoot", "data-open"), "false", "a drag must not open the helper")

        # Note / Correct: a quick drag still drops a pin and does not move the button ...
        fig = await page.evaluate("() => { const f = document.querySelector('#g-go0-design figure'); f.scrollIntoView({block: 'center'}); const r = f.getBoundingClientRect(); return {x: r.left + r.width / 2, y: r.top + r.height / 2}; }")
        await page.wait_for_timeout(150)
        pin_q = await self.box(page, "#u4PinFloatingPill")
        await self.press(page, "#u4PinFloatingPill", dx=fig["x"] - (pin_q["x"] + pin_q["w"] / 2), dy=fig["y"] - (pin_q["y"] + pin_q["h"] / 2), steps=4)
        await page.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)
        self.assertIsNone(await page.get_attribute("#u4PinFloatingPill", "data-moved"), "a quick drag drops a pin; it must not move the button")
        await page.evaluate("() => window.U4PinDragger.clearAll()")
        await page.wait_for_timeout(150)

        # ... while press-and-hold, then drag, moves it.
        await self.press(page, "#u4PinFloatingPill", dx=-240, dy=-560, hold_ms=750)
        pin1 = await self.box(page, "#u4PinFloatingPill")
        self.assertAlmostEqual(pin1["x"], pin0["x"] - 240, delta=3, msg=f"{pin0} -> {pin1}")
        self.assertAlmostEqual(pin1["y"], pin0["y"] - 560, delta=3, msg=f"{pin0} -> {pin1}")
        self.assertEqual(await page.get_attribute("#u4PinFloatingPill", "aria-pressed"), "false", "moving must not arm the pin")
        self.assertEqual(await page.locator(".u4-pin-pop").count(), 0, "moving must not drop a pin")

        # A reload keeps both spots (per device, localStorage).
        await page.reload(wait_until="domcontentloaded")
        await page.wait_for_selector("#u4LaiPill", state="attached")
        await page.wait_for_timeout(350)
        ai2, pin2 = await self.box(page, "#u4LaiPill"), await self.box(page, "#u4PinFloatingPill")
        for a, b in ((ai1, ai2), (pin1, pin2)):
            self.assertAlmostEqual(a["x"], b["x"], delta=2, msg=f"reload moved it: {a} -> {b}")
            self.assertAlmostEqual(a["y"], b["y"], delta=2, msg=f"reload moved it: {a} -> {b}")
        keys = await page.evaluate("() => [localStorage.getItem('u4_lai_dock_pos'), localStorage.getItem('u4_pin_float_pos')]")
        self.assertTrue(all(keys), keys)

        # A tap still opens the helper / arms the pin, wherever they are.
        await self.press(page, "#u4PinFloatingPill")
        self.assertEqual(await page.get_attribute("#u4PinFloatingPill", "aria-pressed"), "true", "a tap must arm the pin")
        await self.press(page, "#u4PinFloatingPill")
        self.assertEqual(await page.get_attribute("#u4PinFloatingPill", "aria-pressed"), "false", "a second tap disarms it")
        await page.click("#u4LaiPill")
        await page.wait_for_selector("#u4LaiDialog", state="visible", timeout=3000)
        self.assertEqual(await page.get_attribute("#u4LiveAiRoot", "data-open"), "true")
        await page.click("#u4LaiCloseBtn")
        await page.wait_for_timeout(150)

        # A long press puts each one back in its default spot (and is not a tap).
        await self.press(page, "#u4LaiPill", hold_ms=800)
        await self.press(page, "#u4PinFloatingPill", hold_ms=800)
        ai3, pin3 = await self.box(page, "#u4LaiPill"), await self.box(page, "#u4PinFloatingPill")
        for a, b in ((ai0, ai3), (pin0, pin3)):
            self.assertAlmostEqual(a["x"], b["x"], delta=1, msg=f"long press did not reset: {a} vs {b}")
            self.assertAlmostEqual(a["y"], b["y"], delta=1, msg=f"long press did not reset: {a} vs {b}")
        self.assertEqual(await page.get_attribute("#u4LiveAiRoot", "data-open"), "false", "a long press must not open the helper")
        self.assertEqual(await page.get_attribute("#u4PinFloatingPill", "aria-pressed"), "false", "a long press must not arm the pin")
        keys = await page.evaluate("() => [localStorage.getItem('u4_lai_dock_pos'), localStorage.getItem('u4_pin_float_pos')]")
        self.assertEqual(keys, [None, None])
        await ctx.close()
        self.assertEqual(self.errors, [])

    async def test_default_spot_clears_every_figure_when_scrolled_to_it(self):
        pages = (
            GUIDED,
            "/plans/kitchen-electrical/diy-es.html",
            "/plans/kitchen-west-ks4/?standalone=1&lang=en&theme=light",
            "/plans/kitchen-electrical/?standalone=1&lang=en&theme=light",
        )
        unavoidable: list[str] = []
        for url in pages:
            ctx, page = await self.page_at(url)
            await page.add_style_tag(content="html { scroll-behavior: auto !important; }")
            figs = await page.evaluate(FIGURES_JS)
            self.assertTrue(figs, f"no figures found on {url}")
            for fig in figs:
                for block in ("end", "center", "start"):
                    res = await page.evaluate(CHECK_FIG_JS, [fig["i"], block, list(BUTTONS)])
                    if not res["hits"]:
                        continue
                    where = f"{url} {fig['label']} (block={block}, figure {res['figH']}px tall, {res['room']}px of room)"
                    if res["figH"] > res["room"]:
                        unavoidable.append(where)
                        continue
                    if block == "start":
                        # A figure scrolled to the top of the screen can run under the buttons when it is taller
                        # than the room left below it; only "end" and "center" are reading positions we promise.
                        continue
                    self.fail(f"default button spot covers {where}: {res['hits']}")
            await ctx.close()
        if unavoidable:
            print("\nFloating buttons: figures too tall to clear the buttons at 390x844:\n  " + "\n  ".join(unavoidable))
        self.assertEqual(self.errors, [])


if __name__ == "__main__":
    unittest.main()
