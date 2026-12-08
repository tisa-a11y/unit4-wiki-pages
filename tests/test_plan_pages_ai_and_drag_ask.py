"""TDD Regression Suite for Live Voice Priority, Plan Q&A, & Drag-to-Triage Across Unit 4 Plan Pages
(Beads unit4-a8d + unit4-dd2).

Covers Tisa's 2026-12-07 reports and steering:
  1. Interactive plan pages (#plan:<slug> and plans/<slug>/?standalone=1):
     - Drag/Pin control is visible in-viewport (>=36px tall on mobile) on BOTH mobile (390x844,
       is_mobile/has_touch) and desktop (1440x900), including in `u4-mode-blueprint` ('Layout tools'),
       while hiding 100% of widget chrome under `@media print` and `?print=1` (`html[data-u4-print="1"]`).
     - Default pin popover tab/intent is `intent === "fix"` (Field Note / Correction -> sends straight to
       `to-triage/` via `POST /api/unit4/wiki-intake`), while switching to the secondary `Ask AI` tab
       (`[data-pin-intent="ask"]`) routes the pinned location tag + question into the AI Helper.
     - Live Voice is prioritized: starting Live Voice from `#plan:<slug>` passes `planId` in
       `POST /api/unit4/voice-token`; `U4WikiClientBridge.execute("read_active_document")` extracts the
       embedded `#u4PlanFrame` visible step + SVG `<text>` callouts; and typed prompts when Live Voice is
       off call `POST /api/unit4/specialist-support` and render the synthesized specialist answer.
  2. Static/generated HTML plan pages (builder-en/es.html, diy-en/es.html, packets/*.html,
     documents/**/*.html, wiki-docs/**/*.html):
     - Every HTML plan page references resolvable on-disk relative paths to `u4-live-ai-widget.{css,js}` and
       `u4-pin-dragger.{css,js}`, mounts both controls in-viewport (>=36px floating pill on mobile), preserves
       horizontal pan/scroll on wide landscape blueprint sheets at 390px, passes the mounted-DOM privacy/jargon
       airlock, and hides 100% of widget chrome under `@media print`.
     - Live Voice on static plan/packet sheets advertises and executes `capture_screen_snapshot` (SVG-to-Canvas
       JPEG rasterizer), extracts the currently scrolled in-viewport `<section>` sheet + `<svg><text>` callouts
       on `read_active_document`, passes `planId` to `POST /api/unit4/voice-token`, and routes typed fallback
       questions to `POST /api/unit4/specialist-support`.
"""
from __future__ import annotations

import json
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

    async def _install_ai_and_intake_stubs(self, page, intake_calls: list[dict], voice_tok_calls: list[dict], spec_calls: list[dict]):
        await gate.setup_network_stubs(page, self.base_url, intake_capture=intake_calls)

        async def handle_ai_routes(route):
            req = route.request
            url = req.url
            if "/api/unit4/voice-token" in url:
                try:
                    voice_tok_calls.append(json.loads(req.post_data or "{}"))
                except Exception:
                    voice_tok_calls.append({})
                await route.fulfill(
                    status=503,
                    content_type="application/json",
                    headers={"Access-Control-Allow-Origin": "*"},
                    body=json.dumps({"ok": False, "error": "stubbed_voice_token_captured"}),
                )
                return
            if "/api/unit4/specialist-support" in url:
                try:
                    body = json.loads(req.post_data or "{}")
                except Exception:
                    body = {}
                spec_calls.append(body)
                await route.fulfill(
                    status=200,
                    content_type="application/json",
                    headers={"Access-Control-Allow-Origin": "*"},
                    body=json.dumps({
                        "ok": True,
                        "model": "ollama/gemma4:26b",
                        "planId": body.get("planId", ""),
                        "room": body.get("room", ""),
                        "answer": f"Synthesized Specialist Answer [{body.get('planId') or 'general'}]: Hook 0 in at inside SE corner; #1 East and #2 North use YELLOW 12/2 into Dining Subpanel.",
                    }),
                )
                return
            await route.fallback()

        await page.route("**/api/unit4/**", handle_ai_routes)

    async def test_interactive_plans_expose_live_voice_default_triage_pin_and_specialist_qa(self):
        configs = (
            ("mobile", {"viewport": {"width": 390, "height": 844}, "is_mobile": True, "has_touch": True}),
            ("desktop", {"viewport": {"width": 1440, "height": 900}}),
        )
        for vw_name, ctx_kwargs in configs:
            ctx = await self.browser.new_context(**ctx_kwargs)
            page = await ctx.new_page()
            intake_calls: list[dict] = []
            voice_tok_calls: list[dict] = []
            spec_calls: list[dict] = []
            await self._install_ai_and_intake_stubs(page, intake_calls, voice_tok_calls, spec_calls)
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

                    embedded_roots = await frame.evaluate("() => document.querySelectorAll('.u4-live-ai-root').length")
                    self.assertEqual(embedded_roots, 0, f"[{vw_name} #plan:{slug}] Embedded iframe must not mount duplicate .u4-live-ai-root")

                    ai_rect = await self._visible_rect(page, "#u4AiFloatingDock")
                    self.assertIsNotNone(ai_rect, f"[{vw_name} #plan:{slug}] Missing visible #u4AiFloatingDock")

                    pin_rect = await self._visible_rect(frame, "#u4TopbarPinBtn, #u4PinFloatingPill")
                    self.assertIsNotNone(pin_rect, f"[{vw_name} #plan:{slug}] Missing visible Pin/Note trigger inside plan frame!")
                    if vw_name == "mobile":
                        self.assertGreaterEqual(pin_rect["h"], 36, f"[mobile #plan:{slug}] Pin trigger must be >=36px tall (got {pin_rect})")

            if vw_name == "mobile":
                await page.goto(f"{self.base_url}/?lang=en&theme=light#plan:kitchen-electrical")
                frame_el = await page.wait_for_selector("#u4PlanFrame", timeout=10000)
                frame = await frame_el.content_frame()
                svg_loc = frame.locator("#u4hBody .u4h-svg-wrap svg").first
                await svg_loc.wait_for(state="visible", timeout=10000)
                await frame.wait_for_timeout(220)

                # 1. Default Drag-and-Comment intent MUST be 'fix' -> sends note/correction directly to to-triage/!
                intake_calls.clear()
                trig = frame.locator("#u4TopbarPinBtn:visible, #u4PinFloatingPill:visible").first
                await trig.click()
                await svg_loc.scroll_into_view_if_needed()
                svg_box = await svg_loc.bounding_box()
                self.assertIsNotNone(svg_box)
                await page.mouse.click(svg_box["x"] + svg_box["width"] * 0.5, svg_box["y"] + svg_box["height"] * 0.5)
                await frame.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)

                default_intent = await frame.evaluate(
                    "() => document.querySelector('.u4-pin-pop .u4-pin-int-btn.is-active')?.getAttribute('data-pin-intent')"
                )
                self.assertEqual(
                    default_intent,
                    "fix",
                    "Drag-and-Comment popover MUST default to intent='fix' (sending field notes/corrections to triage)!",
                )
                first_tab_intent = await frame.evaluate(
                    "() => document.querySelector('.u4-pin-pop .u4-pin-int-btn')?.getAttribute('data-pin-intent')"
                )
                self.assertEqual(first_tab_intent, "fix", "Field Note / Correction tab must be first in pin popover!")

                triage_note = "Field check: E2 outlet center taped at 45-1/2 in N of SE corner"
                await frame.locator(".u4-pin-pop input[type='text']").fill(triage_note)
                await frame.locator(".u4-pin-pop [data-pin-act='submit']").click()
                await frame.wait_for_timeout(250)
                self.assertEqual(len(intake_calls), 1, f"Default pin submit did not POST to /api/unit4/wiki-intake: {intake_calls}")
                self.assertEqual(intake_calls[0].get("commandSource"), "wiki_pin_correction")
                self.assertEqual(intake_calls[0].get("document_id"), "kitchen-electrical")
                self.assertIn(triage_note, intake_calls[0].get("text", ""))

                # 2. Secondary 'Ask AI' tab routes pinned question to parent AI Helper, and submitting calls specialist-support
                spec_calls.clear()
                await trig.click()
                await page.mouse.click(svg_box["x"] + svg_box["width"] * 0.4, svg_box["y"] + svg_box["height"] * 0.4)
                await frame.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)
                await frame.locator(".u4-pin-pop [data-pin-intent='ask']").click()
                question = "Which corner is 0 inches on this kitchen plan?"
                await frame.locator(".u4-pin-pop input[type='text']").fill(question)
                await frame.locator(".u4-pin-pop [data-pin-act='submit']").click()
                await page.wait_for_selector("#u4VoiceChatDialog:not([hidden])", state="visible", timeout=5000)
                await page.wait_for_timeout(200)

                # Live Voice primary CTA must be visible at top of dialog
                self.assertIsNotNone(await self._visible_rect(page, "#waVoiceMicPill"), "Live Voice primary button #waVoiceMicPill must be visible!")

                # Submit typed prompt while Live Voice is off -> must call /api/unit4/specialist-support with planId + visible SVG/frame context!
                await page.locator("#u4VdAskForm button[type='submit']").click()
                await page.wait_for_timeout(300)
                self.assertGreaterEqual(len(spec_calls), 1, "Typed question in #u4VoiceChatDialog must call /api/unit4/specialist-support!")
                self.assertEqual(spec_calls[-1].get("planId"), "kitchen-electrical")
                transcript_txt = await page.locator("#u4VoiceChatTranscript").inner_text()
                self.assertIn("Synthesized Specialist Answer [kitchen-electrical]", transcript_txt)

                # 3. Verify Live Voice read_active_document reads embedded #u4PlanFrame DOM + SVG callouts AND voice-token sends planId!
                read_doc = await page.evaluate("() => window.U4WikiClientBridge.execute('read_active_document', {})")
                self.assertTrue(read_doc.get("ok"))
                self.assertIn(
                    "Visible plan sheet & drawing callouts on screen:",
                    read_doc.get("context", ""),
                    f"read_active_document did not extract embedded #u4PlanFrame text: {read_doc.get('context', '')[:400]}",
                )
                self.assertIn(
                    "Drawing callouts:",
                    read_doc.get("context", ""),
                    f"read_active_document missed embedded iframe SVG <text> callouts: {read_doc.get('context', '')[:600]}",
                )

                voice_tok_calls.clear()
                await page.evaluate(
                    """async () => {
                        navigator.mediaDevices.getUserMedia = async () => ({ getTracks: () => [{ stop(){} }], getAudioTracks: () => [] });
                        await window.U4GeminiLiveAssistant.start({ __allowSyntheticTest: true });
                    }"""
                )
                await page.wait_for_timeout(200)
                self.assertGreaterEqual(len(voice_tok_calls), 1, "Starting Live Voice did not POST to /api/unit4/voice-token!")
                self.assertEqual(voice_tok_calls[-1].get("planId"), "kitchen-electrical", f"Live Voice /voice-token omitted active planId: {voice_tok_calls[-1]}")

            # Test standalone + idempotent double-init + part switch + ?print=1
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
                f"[{vw_name} standalone] Missing Pin/Note trigger",
            )

            # R14 Interactive Plan: no blueprint workspace on this page (the Builder Plan is its own edition);
            # the AI helper and Pin/Note stay on screen when the crew moves to another part.
            await page.click('#u4hBody [role=tablist] button[data-step="range"]')
            await page.wait_for_timeout(200)
            self.assertIsNotNone(await self._visible_rect(page, "#u4LaiPill"), f"[{vw_name} part 4] AI Helper vanished!")
            self.assertIsNotNone(
                await self._visible_rect(page, "#u4TopbarPinBtn, #u4PinFloatingPill"),
                f"[{vw_name} part 4] Pin/Note vanished!",
            )

            await page.goto(f"{self.base_url}/plans/kitchen-electrical/?standalone=1&print=1&lang=en&theme=light")
            await page.wait_for_load_state("domcontentloaded")
            await page.wait_for_timeout(200)
            print_attr = await page.evaluate("() => document.documentElement.getAttribute('data-u4-print')")
            self.assertEqual(print_attr, "1", "?print=1 must set html[data-u4-print='1']")
            self.assertEqual(await self._any_chrome_visible(page), [], "?print=1 leaked visible widget chrome!")

            self.assertEqual(errors, [], f"Runtime errors on {vw_name}: {errors}")
            await ctx.close()

    async def test_static_html_plan_sheets_live_voice_vision_viewport_reading_triage_pin_and_specialist_qa(self):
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
        intake_calls: list[dict] = []
        voice_tok_calls: list[dict] = []
        spec_calls: list[dict] = []
        await self._install_ai_and_intake_stubs(page, intake_calls, voice_tok_calls, spec_calls)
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
                self.assertIsNotNone(pin_rect, f"[{rel_url}] Missing visible Pin/Note trigger")
                self.assertGreaterEqual(pin_rect["h"], 36, f"[{rel_url}] Mobile Pin pill < 36px tall: {pin_rect}")

                mounted_text = await page.evaluate("() => document.body.innerText || ''")
                self.assertIsNone(gate.PRICE_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked currency price")
                self.assertIsNone(gate.PRIVATE_ID_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked Private ID")
                self.assertIsNone(gate.BACKEND_JARGON_RE.search(mounted_text), f"[{rel_url}] Mounted DOM leaked backend jargon")

                await page.emulate_media(media="print")
                self.assertEqual(await self._any_chrome_visible(page), [], f"[{rel_url}] Widget chrome leaked into @media print")

        # Verify wide landscape static blueprint sheet scrolls full overflow width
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

        # Verify Live Voice capabilities on static multi-sheet packet k-1-en.html when scrolled to #wall-west:
        #   (a) capture_screen_snapshot enabled & produces JPEG canvas snapshot of visible SVG
        #   (b) read_active_document captures scrolled #wall-west sheet + SVG <text> callouts (not truncated at 2000 chars of cover!)
        #   (c) Live Voice /voice-token sends planId="kitchen-electrical"
        #   (d) Default pin drop submits to /api/unit4/wiki-intake (to-triage/), and Ask AI tab calls /api/unit4/specialist-support!
        await page.goto(f"{self.base_url}/plans/kitchen-electrical/packets/k-1-en.html")
        await page.wait_for_timeout(250)
        await page.locator("#wall-west").scroll_into_view_if_needed()
        await page.wait_for_timeout(150)

        live_caps = await page.evaluate(
            """async () => {
                const caps = window.U4LiveAi.getCapabilities ? window.U4LiveAi.getCapabilities() : [];
                const docOut = window.U4LiveAi.readActiveDocument ? window.U4LiveAi.readActiveDocument() : null;
                const snapOut = window.U4LiveAi.captureSnapshot ? await window.U4LiveAi.captureSnapshot({}) : null;
                return {
                    caps,
                    docOut,
                    snapOk: Boolean(snapOut && snapOut.base64 && snapOut.base64.length > 500),
                    snapW: snapOut ? snapOut.width : 0,
                    snapH: snapOut ? snapOut.height : 0,
                };
            }"""
        )
        self.assertIn("capture_screen_snapshot", live_caps["caps"], f"Static packet page must enable Live Voice capture_screen_snapshot: {live_caps}")
        self.assertTrue(live_caps["snapOk"], f"Static packet SVG snapshot rasterizer failed: {live_caps}")
        self.assertGreaterEqual(live_caps["snapW"], 320)
        self.assertIsNotNone(live_caps["docOut"])
        screen_txt = (live_caps["docOut"] or {}).get("screenText", "")
        self.assertIn("West · range", screen_txt, f"read_active_document missed scrolled #wall-west sheet: {screen_txt[:400]}")
        self.assertIn("HD · #8", screen_txt, f"read_active_document missed SVG <text> callout 'HD · #8': {screen_txt[:600]}")

        # Verify default pin -> triage AND secondary Ask AI tab -> specialist-support on static packet page!
        intake_calls.clear()
        spec_calls.clear()
        await page.locator("#u4PinFloatingPill:visible, #u4TopbarPinBtn:visible").first.click()
        west_svg = page.locator("#wall-west svg").first
        await west_svg.scroll_into_view_if_needed()
        wbox = await west_svg.bounding_box()
        self.assertIsNotNone(wbox)
        await page.mouse.click(wbox["x"] + 60, wbox["y"] + 60)
        await page.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)

        # Print media hides open pin popover
        await page.emulate_media(media="print")
        self.assertEqual(await self._any_chrome_visible(page), [], "Open pin dot/popover leaked into @media print!")
        await page.emulate_media(media="screen")

        # Default submit goes to to-triage/
        await page.locator(".u4-pin-pop input[type='text']").fill("Hood duct centerline taped at 33-1/4 in N")
        await page.locator(".u4-pin-pop [data-pin-act='submit']").click()
        await page.wait_for_timeout(250)
        self.assertEqual(len(intake_calls), 1, "Static sheet default pin submit must POST to /api/unit4/wiki-intake!")
        self.assertEqual(intake_calls[0].get("document_id"), "kitchen-electrical")

        # Ask AI tab opens #u4LaiDialog (with prominent Voice button) and calls /api/unit4/specialist-support when Voice is off
        await page.locator("#u4PinFloatingPill:visible, #u4TopbarPinBtn:visible").first.click()
        await page.mouse.click(wbox["x"] + 70, wbox["y"] + 70)
        await page.wait_for_selector(".u4-pin-pop", state="visible", timeout=5000)
        await page.locator(".u4-pin-pop [data-pin-intent='ask']").click()
        q2 = "What height does the hood supply box go on West range wall?"
        await page.locator(".u4-pin-pop input[type='text']").fill(q2)
        await page.locator(".u4-pin-pop [data-pin-act='submit']").click()
        await page.wait_for_selector("#u4LaiDialog:not([hidden])", state="visible", timeout=5000)
        await page.wait_for_timeout(300)

        self.assertIsNotNone(await self._visible_rect(page, "#u4LaiVoiceBtn"), "Prominent Live Voice button #u4LaiVoiceBtn missing in #u4LaiDialog!")
        self.assertGreaterEqual(len(spec_calls), 1, "Ask AI on static sheet must call /api/unit4/specialist-support when Live Voice is off!")
        self.assertEqual(spec_calls[-1].get("planId"), "kitchen-electrical")
        self.assertIn("West · range", spec_calls[-1].get("contextSummary", ""), "Specialist call missing visible sheet contextSummary!")
        log_txt = await page.locator("#u4LaiLog").inner_text()
        self.assertIn("Synthesized Specialist Answer [kitchen-electrical]", log_txt)

        # Clicking #u4LaiVoiceBtn sends active planId in POST /api/unit4/voice-token!
        voice_tok_calls.clear()
        await page.evaluate(
            """() => {
                navigator.mediaDevices.getUserMedia = async () => ({ getTracks: () => [{ stop(){} }], getAudioTracks: () => [] });
            }"""
        )
        await page.locator("#u4LaiVoiceBtn").click()
        await page.wait_for_timeout(200)
        self.assertGreaterEqual(len(voice_tok_calls), 1, "Clicking #u4LaiVoiceBtn did not POST to /api/unit4/voice-token!")
        self.assertEqual(voice_tok_calls[-1].get("planId"), "kitchen-electrical")

        await page.emulate_media(media="print")
        self.assertEqual(await self._any_chrome_visible(page), [], "Open #u4LaiDialog leaked into @media print!")

        self.assertEqual(errors, [], f"Runtime errors on HTML plan pages: {errors}")
        await ctx.close()


if __name__ == "__main__":
    unittest.main()
