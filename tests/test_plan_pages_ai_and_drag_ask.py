"""TDD Regression Suite for AI Helper & Drag-and-Ask Across All Unit 4 Plan Pages (Bead unit4-a8d).

Covers both root causes of Tisa's 2026-12-07 report
('Also, the AI helper is missing from the plan pages, and the drag and ask feature is also missing')
plus all cross-family review verification gates:
  1. Interactive plan pages (#plan:<slug> and plans/<slug>/?standalone=1):
     - Drag-and-Ask trigger must be visible in-viewport (>=36px tall on mobile) on BOTH mobile (390x844,
       is_mobile/has_touch) and desktop (1440x900), never hidden by `body:has(.u4-pin-bar)` + `@media(max-width:560px)`.
     - Both AI Helper and Drag-and-Ask remain visible on screen in `u4-mode-blueprint` ('Layout tools'),
       hiding all chrome under `@media print` and `?print=1` (`html[data-u4-print="1"]`).
     - `U4LiveAi.init(...)` is idempotent across multiple/async calls (exactly 1 `.u4-live-ai-root` standalone, 0 embedded).
     - Dragging/arming a spot on a plan SVG and submitting 'Ask AI' routes the pinned location tag + question text
       into the AI Helper transcript/log (#u4VoiceChatDialog when embedded, #u4LaiDialog when standalone).
  2. Static/generated HTML plan pages (builder-en/es.html, diy-en/es.html, packets/*.html,
     documents/**/*.html, wiki-docs/**/*.html):
     - Every HTML plan page references resolvable on-disk relative paths to `u4-live-ai-widget.{css,js}` and
       `u4-pin-dragger.{css,js}`, mounts both controls in-viewport (>=36px floating pill on mobile), preserves
       horizontal pan/scroll on wide landscape blueprint sheets at 390px, passes the mounted-DOM privacy/jargon
       airlock, and hides 100% of widget chrome under `@media print`.
"""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402


REDIRECT_HTMLS = {
    "plans/attic-hvac/index.html",
    "plans/bathroom-measurements/index.html",
    "plans/kitchen-floor-plan.html",
    "wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_EN.html",
    "wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_ES.html",
    "wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_RU.html",
    "wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_EN.html",
    "wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_ES.html",
    "wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_RU.html",
}

ASSET_REF_RE = re.compile(
    r"""(?:href|src)\s*=\s*["']([^"']*u4-(?:live-ai-widget|pin-dragger)\.(?:css|js)(?:\?[^"']*)?)["']""",
    re.I,
)

ALL_WIDGET_CHROME_SEL = (
    ".u4-live-ai-root, #u4LaiPill, #u4LaiDialog, #u4LaiMiniBar, "
    ".u4-pin-bar, .u4-pin-layer, .u4-pin-page-layer, .u4-pin-dot, .u4-pin-pop, "
    ".u4-pin-ghost, .u4-pin-toast, #u4PinFloatingPill, #u4TopbarPinBtn"
)


class PlanPagesAiAndDragAskTests(unittest.IsolatedAsyncioTestCase):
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

    async def _visible_rect(self, target, selector: str):
        return await target.evaluate(
            """(sel) => {
                const els = Array.from(document.querySelectorAll(sel));
                const vh = window.innerHeight || 844;
                const vw = window.innerWidth || 390;
                for (const el of els) {
                    if (el.hidden || el.closest('[hidden]')) continue;
                    const cs = getComputedStyle(el);
                    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
                    const r = el.getBoundingClientRect();
                    if (r.width >= 24 && r.height >= 24 && r.bottom > 0 && r.top < vh && r.right > 0 && r.left < vw) {
                        return { id: el.id || sel, w: Math.round(r.width), h: Math.round(r.height), top: Math.round(r.top), text: (el.innerText || '').trim() };
                    }
                }
                return null;
            }""",
            selector,
        )

    async def _any_chrome_visible(self, target) -> list[str]:
        return await target.evaluate(
            """(sel) => {
                return Array.from(document.querySelectorAll(sel))
                    .filter(el => {
                        if (el.hidden || el.closest('[hidden]')) return false;
                        const cs = getComputedStyle(el);
                        if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
                        const r = el.getBoundingClientRect();
                        return r.width > 0 && r.height > 0;
                    })
                    .map(el => el.id ? ('#' + el.id) : (el.tagName.toLowerCase() + '.' + el.className));
            }""",
            ALL_WIDGET_CHROME_SEL,
        )

    async def test_interactive_plans_expose_ai_and_drag_ask_on_mobile_desktop_blueprint_and_print(self):
        configs = (
            ("mobile", {"viewport": {"width": 390, "height": 844}, "is_mobile": True, "has_touch": True}),
            ("desktop", {"viewport": {"width": 1440, "height": 900}}),
        )
        for vw_name, ctx_kwargs in configs:
            ctx = await self.browser.new_context(**ctx_kwargs)
            page = await ctx.new_page()
            await gate.setup_network_stubs(page, self.base_url)
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))

            for slug in ("kitchen-electrical", "dining-subpanel", "bathroom-wainscot"):
                with self.subTest(viewport=vw_name, slug=slug):
                    await page.goto(f"{self.base_url}/?lang=en&theme=light#plan:{slug}")
                    await page.wait_for_selector("#u4PlanShell", state="visible", timeout=10000)
                    frame_el = await page.wait_for_selector("#u4PlanFrame", timeout=10000)
                    frame = await frame_el.content_frame()
                    self.assertIsNotNone(frame)
                    await frame.wait_for_load_state("domcontentloaded")
                    await frame.wait_for_selector("#u4hBody .u4h-svg-wrap svg", state="visible", timeout=10000)
                    await frame.wait_for_timeout(200)

                    # Zero duplicate AI roots inside embedded plan iframe
                    embedded_roots = await frame.evaluate("() => document.querySelectorAll('.u4-live-ai-root').length")
                    self.assertEqual(embedded_roots, 0, f"[{vw_name} #plan:{slug}] Embedded iframe must not mount duplicate .u4-live-ai-root")

                    ai_rect = await self._visible_rect(page, "#u4AiFloatingDock")
                    self.assertIsNotNone(ai_rect, f"[{vw_name} #plan:{slug}] Missing visible #u4AiFloatingDock")

                    pin_rect = await self._visible_rect(frame, "#u4TopbarPinBtn, #u4PinFloatingPill")
                    self.assertIsNotNone(
                        pin_rect,
                        f"[{vw_name} #plan:{slug}] Missing visible Drag-and-Ask trigger (#u4TopbarPinBtn / #u4PinFloatingPill) inside plan frame!",
                    )
                    if vw_name == "mobile":
                        self.assertGreaterEqual(
                            pin_rect["h"], 36, f"[mobile #plan:{slug}] Drag-and-Ask trigger must be >=36px tall (got {pin_rect})"
                        )

            # Test Drag-and-Ask -> Ask AI end-to-end flow inside #plan:kitchen-electrical on mobile!
            if vw_name == "mobile":
                await page.goto(f"{self.base_url}/?lang=en&theme=light#plan:kitchen-electrical")
                frame_el = await page.wait_for_selector("#u4PlanFrame", timeout=10000)
                frame = await frame_el.content_frame()
                svg_loc = frame.locator("#u4hBody .u4h-svg-wrap svg").first
                await svg_loc.wait_for(state="visible", timeout=10000)
                await frame.wait_for_timeout(200)

                trig = frame.locator("#u4TopbarPinBtn:visible, #u4PinFloatingPill:visible").first
                await trig.click()
                await svg_loc.scroll_into_view_if_needed()
                svg_box = await svg_loc.bounding_box()
                self.assertIsNotNone(svg_box)
                await page.mouse.click(svg_box["x"] + svg_box["width"] * 0.5, svg_box["y"] + svg_box["height"] * 0.5)
                await frame.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)

                question = "Which corner is 0 inches on this kitchen plan?"
                inp = frame.locator(".u4-pin-pop input[type='text']")
                await inp.fill(question)
                await frame.locator(".u4-pin-pop [data-pin-act='submit']").click()
                await page.wait_for_selector("#u4VoiceChatDialog:not([hidden])", state="visible", timeout=5000)
                await page.wait_for_timeout(250)
                transcript_txt = await page.locator("#u4VoiceChatTranscript").inner_text()
                self.assertIn(question, transcript_txt, "Pinned question did not arrive in parent #u4VoiceChatTranscript!")
                self.assertIn("kitchen-electrical", transcript_txt, "Pinned planId/location tag missing from parent #u4VoiceChatTranscript!")

            # Test standalone + idempotent double-init + blueprint mode ('Layout tools') + ?print=1
            await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&lang=en&theme=light")
            await page.wait_for_selector("#u4hBody .u4h-svg-wrap svg", state="visible", timeout=10000)
            await page.wait_for_timeout(200)

            root_count_after_reinit = await page.evaluate(
                """() => {
                    window.U4LiveAi.init({ planId: 'kitchen-electrical', room: 'kitchen', titleEn: 'Kitchen electrical reinit' });
                    return document.querySelectorAll('.u4-live-ai-root').length;
                }"""
            )
            self.assertEqual(root_count_after_reinit, 1, "Calling U4LiveAi.init twice must remain idempotent (1 root)")

            self.assertIsNotNone(await self._visible_rect(page, "#u4LaiPill"), f"[{vw_name} standalone] Missing #u4LaiPill")
            self.assertIsNotNone(
                await self._visible_rect(page, "#u4TopbarPinBtn, #u4PinFloatingPill"),
                f"[{vw_name} standalone] Missing Drag-and-Ask trigger",
            )

            await page.click("#ke-compare")
            await page.wait_for_timeout(200)
            is_bp = await page.evaluate("() => document.body.classList.contains('u4-mode-blueprint')")
            self.assertTrue(is_bp, "Clicking #ke-compare must activate body.u4-mode-blueprint")
            self.assertIsNotNone(
                await self._visible_rect(page, "#u4LaiPill"),
                f"[{vw_name} blueprint mode] AI Helper vanished in u4-mode-blueprint!",
            )
            self.assertIsNotNone(
                await self._visible_rect(page, "#u4TopbarPinBtn, #u4PinFloatingPill"),
                f"[{vw_name} blueprint mode] Drag-and-Ask vanished in u4-mode-blueprint!",
            )

            # Verify ?print=1 sets html[data-u4-print='1'] and hides 100% of widget chrome
            await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&print=1&lang=en&theme=light")
            await page.wait_for_load_state("domcontentloaded")
            await page.wait_for_timeout(200)
            print_attr = await page.evaluate("() => document.documentElement.getAttribute('data-u4-print')")
            self.assertEqual(print_attr, "1", "?print=1 must set html[data-u4-print='1']")
            self.assertEqual(await self._any_chrome_visible(page), [], "?print=1 leaked visible widget chrome!")

            self.assertEqual(errors, [], f"Runtime errors on {vw_name}: {errors}")
            await ctx.close()

    async def test_all_published_html_plan_pages_mount_ai_helper_and_drag_ask_scroll_and_hide_on_print(self):
        # 1. Static coverage & real on-disk relative path resolution across all tracked HTML plan files
        r = subprocess.run(["git", "ls-files", "*.html"], cwd=ROOT, capture_output=True, text=True, check=True)
        html_files = [
            ln.strip()
            for ln in r.stdout.splitlines()
            if ln.strip()
            and not ln.startswith("content/")
            and ln.strip() not in ("index.html", "src/template.html")
            and ln.strip() not in REDIRECT_HTMLS
        ]
        self.assertGreaterEqual(len(html_files), 60)
        missing_assets = []
        broken_refs = []
        required_basenames = {
            "u4-live-ai-widget.css",
            "u4-live-ai-widget.js",
            "u4-pin-dragger.css",
            "u4-pin-dragger.js",
        }
        for rel in html_files:
            p = ROOT / rel
            txt = p.read_text(encoding="utf-8")
            refs = ASSET_REF_RE.findall(txt)
            seen_names = set()
            for raw_ref in refs:
                clean_ref = raw_ref.split("?", 1)[0].split("#", 1)[0]
                target = (p.parent / clean_ref).resolve()
                seen_names.add(target.name)
                if not target.is_file():
                    broken_refs.append(f"{rel} -> {raw_ref} (missing {target})")
            if not required_basenames.issubset(seen_names):
                missing_assets.append(f"{rel} (has {sorted(seen_names)})")

        self.assertEqual(missing_assets, [], f"HTML plan pages missing required vendor tags: {missing_assets[:12]}")
        self.assertEqual(broken_refs, [], f"HTML plan pages with broken relative vendor paths: {broken_refs[:12]}")

        # 2. Live browser E2E check across Builder, DIY, Packet, Document Sheet & Wiki-Doc pages on mobile touch context
        sample_pages = [
            "/plans/kitchen-electrical/builder-en.html",
            "/plans/kitchen-electrical/diy-en.html",
            "/plans/kitchen-electrical/diy-es.html",
            "/plans/kitchen-electrical/packets/index-en.html",
            "/plans/kitchen-electrical/packets/k-1-en.html",
            "/documents/electrical/packets/index-en.html",
            "/documents/electrical/packets/e-1-en.html",
            "/documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html",
            "/documents/bathroom/Unit4-Bathroom-Wall-Trim-Plan_R3_EN.html",
            "/wiki-docs/2026-11-24_U4_Electrical_Official-Working-Plans_R3_EN.html",
            "/wiki-docs/attic-hatch-r6/Attic-hatch-practical-guide_R6_EN.html",
        ]
        ctx = await self.browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
        )
        page = await ctx.new_page()
        await gate.setup_network_stubs(page, self.base_url)
        errors: list[str] = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        for rel_url in sample_pages:
            with self.subTest(url=rel_url):
                await page.emulate_media(media="screen")
                await page.goto(f"{self.base_url}{rel_url}")
                await page.wait_for_load_state("domcontentloaded")
                await page.wait_for_timeout(220)

                root_cnt = await page.evaluate("() => document.querySelectorAll('.u4-live-ai-root').length")
                self.assertEqual(root_cnt, 1, f"[{rel_url}] Expected exactly 1 .u4-live-ai-root, got {root_cnt}")

                ai_rect = await self._visible_rect(page, "#u4LaiPill")
                pin_rect = await self._visible_rect(page, "#u4TopbarPinBtn, #u4PinFloatingPill")
                self.assertIsNotNone(ai_rect, f"[{rel_url}] Missing visible AI Helper (#u4LaiPill)")
                self.assertIsNotNone(pin_rect, f"[{rel_url}] Missing visible Drag-and-Ask trigger")
                self.assertGreaterEqual(pin_rect["h"], 36, f"[{rel_url}] Mobile Drag-and-Ask pill < 36px tall: {pin_rect}")

                # Mounted-DOM privacy & backend-jargon airlock check
                mounted_text = await page.evaluate("() => document.body.innerText || ''")
                self.assertIsNone(gate.PRICE_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked currency price")
                self.assertIsNone(gate.PRIVATE_ID_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked Private ID")
                self.assertIsNone(gate.BACKEND_JARGON_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked backend jargon")

                # Print media check: zero widget chrome leaks into Chrome PDF output
                await page.emulate_media(media="print")
                self.assertEqual(
                    await self._any_chrome_visible(page),
                    [],
                    f"[{rel_url}] Widget chrome leaked into @media print",
                )

        # 3. Verify wide landscape static blueprint sheet has zero overflow-x clip/hidden and scrolls full overflow width
        await page.emulate_media(media="screen")
        await page.goto(f"{self.base_url}/documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html")
        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_timeout(200)
        horiz = await page.evaluate(
            """() => {
                const htmlOx = getComputedStyle(document.documentElement).overflowX;
                const bodyOx = getComputedStyle(document.body).overflowX;
                const sw = document.documentElement.scrollWidth;
                const iw = window.innerWidth;
                window.scrollTo(sw, 0);
                return { htmlOx, bodyOx, scrollWidth: sw, innerWidth: iw, scrollX: Math.round(window.scrollX) };
            }"""
        )
        self.assertNotIn(horiz["htmlOx"], ("hidden", "clip"), f"Static sheet html overflow-x clipped: {horiz}")
        self.assertNotIn(horiz["bodyOx"], ("hidden", "clip"), f"Static sheet body overflow-x clipped: {horiz}")
        expected_max_x = max(0, horiz["scrollWidth"] - horiz["innerWidth"])
        self.assertAlmostEqual(horiz["scrollX"], expected_max_x, delta=3, msg=f"Horizontal scroll blocked: {horiz}")

        # 4. Interactive Drag-and-Ask -> Ask AI on builder-en.html + print hiding even with open dialog/pin
        await page.goto(f"{self.base_url}/plans/kitchen-electrical/builder-en.html")
        await page.wait_for_timeout(220)
        await page.locator("#u4PinFloatingPill:visible, #u4TopbarPinBtn:visible").first.click()
        svg_target = page.locator("section.sheet svg").first
        await svg_target.scroll_into_view_if_needed()
        target_box = await svg_target.bounding_box()
        self.assertIsNotNone(target_box)
        await page.mouse.click(target_box["x"] + 60, target_box["y"] + 60)
        await page.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)

        # Verify pin dot + popover also hide completely when switching to @media print mid-pin
        await page.emulate_media(media="print")
        self.assertEqual(await self._any_chrome_visible(page), [], "Open pin dot/popover leaked into @media print!")
        await page.emulate_media(media="screen")

        q2 = "What wire size feeds East counter circuit #1?"
        await page.locator(".u4-pin-pop input[type='text']").fill(q2)
        await page.locator(".u4-pin-pop [data-pin-act='submit']").click()
        await page.wait_for_selector("#u4LaiDialog:not([hidden])", state="visible", timeout=5000)
        await page.wait_for_timeout(200)
        log_txt = await page.locator("#u4LaiLog").inner_text()
        self.assertIn(q2, log_txt, "Pinned question text did not arrive in standalone #u4LaiLog!")
        self.assertIn("kitchen-electrical", log_txt, "Pinned planId/location tag missing from standalone #u4LaiLog!")

        # Verify open #u4LaiDialog also hides completely under @media print
        await page.emulate_media(media="print")
        self.assertEqual(await self._any_chrome_visible(page), [], "Open #u4LaiDialog leaked into @media print!")

        self.assertEqual(errors, [], f"Runtime errors on HTML plan pages: {errors}")
        await ctx.close()


if __name__ == "__main__":
    unittest.main()
