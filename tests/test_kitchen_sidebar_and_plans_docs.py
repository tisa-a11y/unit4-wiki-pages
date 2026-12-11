"""TDD Regression Suite for Kitchen Option 1 Consolidation & Plans & Docs Rename (Bead unit4-br4).

Covers Tisa's 2026-12-09 directives:
  1. Rename 'Documents' -> 'Plans & Docs' (EN) / 'Planos y docs' (ES) / 'Планы и документы' (RU)
     across nav#rail and room page headings (#sec-docs h2), place '· Plans & Docs' first in each
     room's subsection list when the room has active plans/docs, and remove the 3rd-level truncated
     nested sidebar file dropdown (.rail-subdocs-group / .rail-doc-list).
  2. Consolidate Kitchen into ONE unified 'Kitchen' sidebar entry (matching Bathroom and every other
     room): retire the two November wall subpages ('kitchen-oven-range' and 'kitchen-sink-north')
     from active pages and sidebar trees while preserving #kitchen-oven-range and #kitchen-sink-north
     (plus wall section hashes) as seamless redirect aliases to #kitchen.
  3. Consolidate current Kitchen Builder Plans, Guided Plans, Interactive Plans (including West Range
     & Hood Wall interactive plan), and Reference manuals (Zephyr install manual & spec sheet) into
     Kitchen -> Plans & Docs, and retire the 4 outdated Nov 19-20 hood test-hang mock-hookup sheets
     plus stale pre-R14 circuit/date wording on #kitchen.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402


class KitchenSidebarAndPlansDocsTests(unittest.IsolatedAsyncioTestCase):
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

    def test_static_site_and_kitchen_docs_consolidation(self):
        site = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
        self.assertNotIn("kitchen-oven-range", site["pages"])
        self.assertNotIn("kitchen-sink-north", site["pages"])
        self.assertIn("kitchen", site["pages"])

        self.assertFalse((ROOT / "content" / "pages" / "kitchen-oven-range").exists())
        self.assertFalse((ROOT / "content" / "pages" / "kitchen-sink-north").exists())

        kdocs = json.loads((ROOT / "content" / "pages" / "kitchen" / "documents.json").read_text(encoding="utf-8"))
        ids = {d["id"] for d in kdocs}
        # Current plans and Zephyr reference manuals consolidated in Kitchen
        for expected_id in (
            "2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_EN",
            "2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_EN",
            "2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_EN",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_Builder_EN",
            "2026-12-08_U4_Kitchen-Electrical_Guided-Plan_R14_EN",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_EN",
            "2026-11-20_Kitchen-Floor-Plan-Interactive_EN",
            "2026-11-20_Kitchen-Vent-Hood-Wall-Interactive_EN",
            "interactive-kitchen-electrical",
            "1QH6N_nnFVBHvfaEZiU0ZP1pyJDXAeNz3",
            "1D2YflscPC7hJGxr-AptP887Gci1LZLKO",
        ):
            self.assertIn(expected_id, ids, f"Missing expected Kitchen plan/doc {expected_id}")

        # Shared Kitchen <-> Electrical plans must appear in BOTH kitchen/documents.json AND electrical/documents.json
        edocs = json.loads((ROOT / "content" / "pages" / "electrical" / "documents.json").read_text(encoding="utf-8"))
        eids = {d["id"] for d in edocs}
        shared_kitchen_electrical_ids = (
            "2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_EN",
            "2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_ES",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_Builder_EN",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_Builder_ES",
            "2026-12-08_U4_Kitchen-Electrical_Guided-Plan_R14_EN",
            "2026-12-08_U4_Kitchen-Electrical_Guided-Plan_R14_ES",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_EN",
            "2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_ES",
            "interactive-kitchen-electrical",
        )
        for shared_id in shared_kitchen_electrical_ids:
            self.assertIn(shared_id, ids, f"Shared plan {shared_id} missing from Kitchen")
            self.assertIn(shared_id, eids, f"Shared plan {shared_id} missing from Electrical")

        # Shared Bathroom <-> Electrical plans also appear in BOTH bathroom/documents.json AND electrical/documents.json
        bdocs = json.loads((ROOT / "content" / "pages" / "bathroom" / "documents.json").read_text(encoding="utf-8"))
        bids = {d["id"] for d in bdocs}
        for bath_elec_id in (
            "2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN",
            "2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES",
            "interactive-bathroom-electrical",
        ):
            self.assertIn(bath_elec_id, bids, f"Shared plan {bath_elec_id} missing from Bathroom")
            self.assertIn(bath_elec_id, eids, f"Shared plan {bath_elec_id} missing from Electrical")

        # Outdated Nov 19-20 mock-hookup test-hang sheets & retired R9 Google Doc retired from both Kitchen & Electrical
        for retired_id in (
            "176xbLAm3cIv9tTgyc3rgV5OvIoBHNptH",
            "10fBNXdW8v-4muqaQbOsJnDdd-cRGje2s",
            "1vdNvEEgbYIcpW1sSR9RFnN14a6qPr0pt",
            "1spkThejSoSOimEmja3awwpx2rFHX-E2c",
            "1_qHAwalUzUoMT8XYsI4G1rhGS8GgwCPT",
            "1vLIzKTSKNEAV507kTZjNaqAe2sz-pW2O",
            "2026-11-20_U4_kitchen_zephyr-savona-mock-hookup_04-hood-electrical_R2_EN",
            "2026-11-20_U4_kitchen_zephyr-savona-mock-hookup_04-hood-electrical_R2_ES",
            "176us6L2O7Pr82kI_zuXNnYetME4RIPl_kJyCFNuNLVs",
        ):
            self.assertNotIn(retired_id, ids, f"Outdated sheet {retired_id} must be retired from Kitchen")
            self.assertNotIn(retired_id, eids, f"Outdated sheet {retired_id} must be retired from Electrical")

        packets = json.loads((ROOT / "content" / "packets.json").read_text(encoding="utf-8"))
        pkt_keys = {p["key"] for p in packets}
        for retired_pkt in ("hood-test-hang", "hood-wall-blocking", "hood-vent-duct", "hood-dry-hang-wiring"):
            self.assertNotIn(retired_pkt, pkt_keys)
        for p in packets:
            self.assertNotIn(p.get("room"), ("kitchen-oven-range", "kitchen-sink-north"))

    async def test_kitchen_sidebar_unified_and_plans_docs_renamed_without_nested_dropdown(self):
        ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900})
        page = await ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        try:
            expected_labels = {
                "en": "Plans & Docs",
                "es": "Planos y docs",
                "ru": "Планы и документы",
            }
            for lang, expected_lbl in expected_labels.items():
                await page.goto(f"{self.base_url}/?lang={lang}#kitchen")
                await page.wait_for_selector("nav#rail", state="visible", timeout=10000)
                await page.wait_for_timeout(180)
                state = await page.evaluate(
                    """() => {
                        const rail = document.getElementById('rail');
                        const kSub = rail.querySelector('.subdocs[data-for="kitchen"]');
                        const subLinks = kSub ? [...kSub.querySelectorAll('a.subsec-link')].map(a => ({
                            sec: a.dataset.sec,
                            text: (a.textContent || '').trim(),
                            href: a.getAttribute('href') || ''
                        })) : [];
                        return {
                            hasOvenSubpageInRail: Boolean(rail.querySelector('a[data-key="kitchen-oven-range"]')),
                            hasSinkSubpageInRail: Boolean(rail.querySelector('a[data-key="kitchen-sink-north"]')),
                            nestedDocDropdowns: rail.querySelectorAll('.rail-subdocs-group, .rail-doc-list, .rail-doc-link').length,
                            kitchenSubLinks: subLinks,
                            docsHeading: (document.querySelector('#sec-docs h2') || {}).textContent || '',
                            hasRetiredSubpageDir: Boolean(document.querySelector('#doc #sec-subpages')),
                            hasRetiredSubnavTabs: Boolean(document.querySelector('#doc .u4-subnav-bar')),
                            docGroupHeadings: [...document.querySelectorAll('#sec-docs .u4-doc-group-hd')].map(el => el.textContent.trim()),
                        };
                    }"""
                )
                self.assertFalse(state["hasOvenSubpageInRail"], f"[{lang}] Oven subpage must be retired from sidebar: {state}")
                self.assertFalse(state["hasSinkSubpageInRail"], f"[{lang}] Sink subpage must be retired from sidebar: {state}")
                self.assertEqual(state["nestedDocDropdowns"], 0, f"[{lang}] 3rd-level sidebar file dropdowns must be removed: {state}")
                self.assertGreaterEqual(len(state["kitchenSubLinks"]), 5, f"[{lang}] Expected Kitchen subsections: {state}")
                # 2026-12-10 (Tisa): every open group starts with an Overview link to the room page itself;
                # Plans & Docs is the first section after it.
                self.assertEqual(state["kitchenSubLinks"][0]["href"], "#kitchen", f"[{lang}] Overview link to the room must open the group: {state}")
                self.assertIsNone(state["kitchenSubLinks"][0]["sec"], f"[{lang}] Overview link is not a section link: {state}")
                self.assertEqual(state["kitchenSubLinks"][1]["sec"], "sec-docs", f"[{lang}] Plans & Docs must be the first section under room: {state}")
                self.assertEqual(state["kitchenSubLinks"][1]["text"], f"· {expected_lbl}", f"[{lang}] Unexpected sidebar label: {state}")
                self.assertTrue(
                    state["docsHeading"].startswith(f"{expected_lbl} ("),
                    f"[{lang}] Expected #sec-docs h2 to start with '{expected_lbl} (', got {state['docsHeading']!r}",
                )
                self.assertFalse(state["hasRetiredSubpageDir"], f"[{lang}] Kitchen page must not render retired subpage directory")
                self.assertFalse(state["hasRetiredSubnavTabs"], f"[{lang}] Kitchen page must not render retired subroom tab bar")
                self.assertEqual(len(state["docGroupHeadings"]), 4, f"[{lang}] Expected 4 collapsible groups (Builder, Guided, Interactive, Reference): {state}")

            # Legacy hash aliases (#kitchen-oven-range, #kitchen-sink-north, #kitchen-oven-range/sec-docs) resolve seamlessly to Kitchen
            for legacy_hash in ("#kitchen-oven-range", "#kitchen-sink-north", "#kitchen-oven-range/sec-docs"):
                await page.goto(f"{self.base_url}/?lang=en{legacy_hash}")
                await page.wait_for_timeout(160)
                resolved = await page.evaluate(
                    """() => ({
                        h1: (document.querySelector('#doc h1') || {}).textContent || '',
                        activeRailKey: (document.querySelector('nav#rail a[aria-current="page"]') || {}).dataset?.key || '',
                    })"""
                )
                self.assertEqual(resolved["h1"].strip(), "Kitchen", f"Legacy hash {legacy_hash} did not resolve to Kitchen: {resolved}")
                self.assertEqual(resolved["activeRailKey"], "kitchen", f"Legacy hash {legacy_hash} did not highlight Kitchen in rail: {resolved}")

            # Clicking Back to Kitchen from kitchen-west-ks4 targets #kitchen
            await page.goto(f"{self.base_url}/plans/kitchen-west-ks4/?standalone=1&lang=en")
            await page.wait_for_selector("#u4hBackLink", state="visible", timeout=10000)
            back_href = await page.get_attribute("#u4hBackLink", "href")
            self.assertIn("#kitchen", back_href or "")
            self.assertNotIn("kitchen-oven-range", back_href or "")

            # Single-room sidebar accordion: visiting #bathroom then #bedroom collapses prior rooms
            await page.goto(f"{self.base_url}/?lang=en#bathroom")
            await page.wait_for_timeout(120)
            await page.goto(f"{self.base_url}/?lang=en#bedroom")
            await page.wait_for_timeout(120)
            open_subdocs = await page.evaluate(
                """() => [...document.querySelectorAll('nav#rail .subdocs:not([hidden])')].map(el => el.dataset.for)"""
            )
            self.assertEqual(open_subdocs, ["bedroom"], f"Only active room should stay auto-expanded: {open_subdocs}")

            # #doc:<id> Back button & AI roomKey:
            # (a) Shared plan opened from #electrical returns to #electrical (not first-room #kitchen)
            await page.goto(f"{self.base_url}/?lang=en#electrical")
            await page.wait_for_timeout(120)
            await page.goto(f"{self.base_url}/?lang=en#doc:2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_EN")
            await page.wait_for_selector("#doc .viewer", state="visible", timeout=10000)
            elec_doc_view = await page.evaluate(
                """() => ({
                    vbarBackHref: (document.querySelector('#doc .viewer .vbar a.btn') || {}).getAttribute('href') || '',
                    directPdfBtns: document.querySelectorAll('#doc .viewer a.u4-direct-pdf-btn[data-direct-pdf="1"]').length,
                    hintText: (document.querySelector('#doc .viewer p.hint') || {}).textContent || '',
                    aiRoomKey: (window.__u4ActiveDocContext || {}).roomKey || '',
                })"""
            )
            self.assertEqual(elec_doc_view["vbarBackHref"], "#electrical", f"Shared plan from #electrical must return to #electrical: {elec_doc_view}")
            self.assertEqual(elec_doc_view["aiRoomKey"], "electrical", f"Shared plan from #electrical must set roomKey='electrical': {elec_doc_view}")
            self.assertEqual(elec_doc_view["directPdfBtns"], 1, f"Expected 1 direct PDF button in #doc viewer, got {elec_doc_view}")
            self.assertNotIn("plans/kitchen-electrical/", elec_doc_view["hintText"], f"Raw file path must not show in hint: {elec_doc_view}")

            # (b) Direct URL after visiting unrelated #hvac (with cleared sessionStorage Previews) falls back to #kitchen (never stale #hvac)
            await page.evaluate("() => { try { sessionStorage.removeItem('u4_pdf_previews_v1'); } catch (e) {} }")
            await page.goto(f"{self.base_url}/?lang=en#hvac")
            await page.reload()
            await page.wait_for_timeout(120)
            await page.goto(f"{self.base_url}/?lang=en#doc:2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_EN")
            await page.wait_for_selector("#doc .viewer", state="visible", timeout=10000)
            hvac_doc_view = await page.evaluate(
                """() => ({
                    vbarBackHref: (document.querySelector('#doc .viewer .vbar a.btn') || {}).getAttribute('href') || '',
                    aiRoomKey: (window.__u4ActiveDocContext || {}).roomKey || '',
                })"""
            )
            self.assertEqual(hvac_doc_view["vbarBackHref"], "#kitchen", f"Direct open from unrelated #hvac must resolve to #kitchen: {hvac_doc_view}")
            self.assertEqual(hvac_doc_view["aiRoomKey"], "kitchen", f"Direct open from unrelated #hvac must set roomKey='kitchen': {hvac_doc_view}")

            # (c) Shared Murphy R3 opened from #hallway returns to #hallway (not first-room #laundry)
            await page.goto(f"{self.base_url}/?lang=en#hallway")
            await page.wait_for_timeout(120)
            await page.goto(f"{self.base_url}/?lang=en#doc:2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_EN")
            await page.wait_for_selector("#doc .viewer", state="visible", timeout=10000)
            hw_doc_view = await page.evaluate(
                """() => ({
                    vbarBackHref: (document.querySelector('#doc .viewer .vbar a.btn') || {}).getAttribute('href') || '',
                    aiRoomKey: (window.__u4ActiveDocContext || {}).roomKey || '',
                })"""
            )
            self.assertEqual(hw_doc_view["vbarBackHref"], "#hallway", f"Shared Murphy R3 from #hallway must return to #hallway: {hw_doc_view}")
            self.assertEqual(hw_doc_view["aiRoomKey"], "hallway", f"Shared Murphy R3 from #hallway must set roomKey='hallway': {hw_doc_view}")

            # Living & Dining and Hallway now render reconciled Plans & Docs and R14 circuit numbers
            for rkey in ("living-dining", "hallway", "bedroom"):
                await page.goto(f"{self.base_url}/?lang=en#{rkey}")
                await page.wait_for_selector("#sec-docs h2", state="visible", timeout=10000)
                rtxt = await page.inner_text("#doc")
                self.assertIn("Plans & Docs (", rtxt)
                self.assertNotIn("Living #10", rtxt)
                self.assertNotIn("empty conduit only", rtxt)

            self.assertEqual(errors, [], f"Unexpected page errors: {errors}")
        finally:
            await ctx.close()

    async def test_top_previews_bar_removed_across_viewports(self):
        for rel in ("src/template.html", "index.html"):
            src = (ROOT / rel).read_text(encoding="utf-8")
            for removed_token in (
                "u4PreviewTabs",
                "u4-preview-tabs",
                "u4-ptab",
                "previewTabsHtml",
                "previewTabsLbl",
                "PREVIEW_QUEUE",
                "addToPreviews",
                "u4-room-prev-strip",
                "rail-prev-row",
            ):
                self.assertFalse(removed_token in src, f"{removed_token} must be removed from {rel}")

        for vp_name, vp in (("desktop", {"width": 1440, "height": 900}), ("mobile", {"width": 390, "height": 844})):
            ctx = await self.browser.new_context(viewport=vp)
            page = await ctx.new_page()
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            try:
                await page.goto(f"{self.base_url}/?lang=en#kitchen")
                await page.wait_for_timeout(100)
                await page.goto(f"{self.base_url}/?lang=en#doc:2026-12-08_U4_Kitchen-Electrical_Builder-Plan_R14_EN")
                await page.wait_for_selector("#doc .viewer", state="visible", timeout=10000)
                await page.goto(f"{self.base_url}/?lang=en#doc:2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_EN")
                await page.wait_for_selector("#doc .viewer", state="visible", timeout=10000)
                state = await page.evaluate(
                    """() => ({
                        topPreviewBars: document.querySelectorAll('#u4PreviewTabs, .u4-preview-tabs, .u4-ptab').length,
                        railPreviewRows: document.querySelectorAll('nav#rail .rail-prev-row, nav#rail .rail-prev-head').length,
                        viewerBack: Boolean(document.querySelector('#doc .viewer .vbar a')),
                        directPdfText: (document.querySelector('#doc .viewer a.u4-direct-pdf-btn') || {}).innerText || '',
                        directPdfLabel: document.querySelector('#doc .viewer a.u4-direct-pdf-btn')?.getAttribute('aria-label'),
                        directPdfIcon: Boolean(document.querySelector('#doc .viewer a.u4-direct-pdf-btn svg')),
                    })"""
                )
                self.assertEqual(state["topPreviewBars"], 0, f"[{vp_name}] Top Previews bar must be removed: {state}")
                self.assertEqual(state["railPreviewRows"], 0, f"[{vp_name}] Open Previews must be retired from sidebar: {state}")
                self.assertTrue(state["viewerBack"], f"[{vp_name}] Viewer must retain its back link: {state}")
                self.assertEqual(state["directPdfText"].strip(), "", f"[{vp_name}] Print button must be icon-only: {state}")
                self.assertEqual(state["directPdfLabel"], "Print")
                self.assertTrue(state["directPdfIcon"])
                self.assertEqual(errors, [], f"[{vp_name}] Unexpected page errors: {errors}")
            finally:
                await ctx.close()


if __name__ == "__main__":
    unittest.main()
