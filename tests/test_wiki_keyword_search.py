"""Automated tests for Global Keyword Search (#u4SearchModal) & Search Index (Bead unit4-dzv).

Covers:
  1. Index integrity & privacy airlock on content/data/search-index.json + absence of retired
     wiki-assets/unit4-backend-knowledge.json.
  2. Mobile header fit (<= 62px height, 0px horizontal overflow) at 390x844 and 375x812 across
     EN, ES ("Unidad 4"), and RU, plus desktop .bar height <= 50px.
  3. Opening Search via #mobileSearchBtn, #railSearchBtn (including while #plan:kitchen-electrical
     is open), #desktopSearchBtn, Cmd/Ctrl+K, and guarded '/' (ignored inside #repText & #u4PinInput).
  4. Relevance ranking, smart familyId collapse ("kitchen electrical" collapses parts; "subpanel"
     surfaces Part 1 with restriction), Part 0 preservation, trilingual queries ("wainscot",
     "Zephyr", "campana", "вытяжка", "розетка"), 4 distinct colored plan-type SVG icons + neutral
     wiki icon, and WCAG >= 4.5:1 contrast in Light and Dark mode.
  5. Clicking an Interactive Plan result opens #u4PlanShell (#plan:<slug>) and closes #u4SearchModal;
     Escape closes #u4SearchModal and restores focus to the trigger button.
"""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402


CONTRAST_JS = """() => {
    function parseRgb(str) {
        const m = String(str || '').match(/rgba?\\((\\d+(?:\\.\\d+)?),\\s*(\\d+(?:\\.\\d+)?),\\s*(\\d+(?:\\.\\d+)?)(?:,\\s*([\\d.]+))?\\)/);
        if (!m) return null;
        return [parseFloat(m[1]), parseFloat(m[2]), parseFloat(m[3]), m[4] === undefined ? 1 : parseFloat(m[4])];
    }
    function lum(rgb) {
        const toLin = c => {
            const s = c / 255;
            return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
        };
        return 0.2126 * toLin(rgb[0]) + 0.7152 * toLin(rgb[1]) + 0.0722 * toLin(rgb[2]);
    }
    function ratio(fg, bg) {
        const l1 = lum(fg), l2 = lum(bg);
        return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    }
    const items = [...document.querySelectorAll('#u4SearchResults a.u4-search-item')];
    const out = [];
    for (const a of items) {
        const kind = a.getAttribute('data-search-kind') || '';
        const tile = a.querySelector('.u4-search-kind-tile');
        const badge = a.querySelector('.u4-search-type-badge');
        const mark = a.querySelector('mark.u4-search-mark');
        const svg = tile ? tile.querySelector('svg') : null;
        const tCs = tile ? getComputedStyle(tile) : null;
        const bCs = badge ? getComputedStyle(badge) : null;
        const mCs = mark ? getComputedStyle(mark) : null;
        const tFg = tCs ? parseRgb(tCs.color) : null;
        const tBg = tCs ? parseRgb(tCs.backgroundColor) : null;
        const bFg = bCs ? parseRgb(bCs.color) : null;
        const bBg = bCs ? parseRgb(bCs.backgroundColor) : null;
        const mFg = mCs ? parseRgb(mCs.color) : null;
        const mBg = mCs ? parseRgb(mCs.backgroundColor) : null;
        out.push({
            kind,
            iconAttr: tile ? tile.getAttribute('data-u4-search-icon') : '',
            svgHtml: svg ? svg.outerHTML : '',
            tileBg: tCs ? tCs.backgroundColor : '',
            tileAlpha: tBg ? tBg[3] : 0,
            tileRatio: (tFg && tBg) ? Number(ratio(tFg, tBg).toFixed(2)) : 0,
            badgeRatio: (bFg && bBg) ? Number(ratio(bFg, bBg).toFixed(2)) : 0,
            markRatio: (mFg && mBg) ? Number(ratio(mFg, mBg).toFixed(2)) : null,
            nestedAnchors: a.querySelectorAll('a').length,
        });
    }
    return out;
}"""


class SearchIndexIntegrityTests(unittest.TestCase):
    def test_search_index_schema_airlock_dedup_and_part0(self):
        idx_path = ROOT / "content" / "data" / "search-index.json"
        legacy_path = ROOT / "wiki-assets" / "unit4-backend-knowledge.json"
        self.assertTrue(idx_path.is_file(), "content/data/search-index.json must exist")
        self.assertFalse(legacy_path.exists(), "wiki-assets/unit4-backend-knowledge.json must be retired/removed")

        raw = idx_path.read_text(encoding="utf-8")
        data = json.loads(raw)
        self.assertEqual(data.get("schema"), "unit4-crew-search-index-v1")
        items = data.get("items", [])
        self.assertEqual(data.get("recordCount"), len(items))
        self.assertGreaterEqual(len(items), 150)

        # Zero leaks: currency $, retired D04, Private Drive IDs, raw Todoist IDs
        self.assertIsNone(re.search(r"\$\s*\d", raw), "Currency price ($) leaked into search-index.json")
        self.assertIsNone(re.search(r"\bD04\b", raw), "Retired D04 code leaked into search-index.json")
        self.assertIsNone(re.search(r"1oY222uJ|15sA8i|17YOsBte|todoist\.com/app/task", raw, re.I), "Private/Todoist ID leaked")
        self.assertIsNone(re.search(r'"todoist(?:_?id|Id)"', raw), "Raw todoistId field leaked")

        # All 4 plan kinds + wiki present
        kinds = {it.get("kind") for it in items}
        self.assertTrue({"interactive", "guided", "builder", "reference", "wiki"}.issubset(kinds), f"Missing kinds: {kinds}")

        # Part 0 (partNum === 0) preserved on electrical families
        part0_families = {
            it.get("familyId")
            for it in items
            if it.get("role") == "part" and it.get("partNum") == 0
        }
        self.assertIn("kitchen-electrical-guided", part0_families)
        self.assertIn("kitchen-electrical-builder", part0_families)

        # Cross-room deduplication: Bathroom wainscot carries both bathroom and paint-floors
        bw = [it for it in items if it.get("id") == "plan-route::#plan:bathroom-wainscot"]
        self.assertEqual(len(bw), 1, f"Expected single deduplicated Bathroom wainscot entry, got {len(bw)}")
        self.assertIn("bathroom", bw[0].get("rooms", []))
        self.assertIn("paint-floors", bw[0].get("rooms", []))


class WikiKeywordSearchBrowserTests(unittest.IsolatedAsyncioTestCase):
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

    async def asyncTearDown(self):
        await self.browser.close()
        await self.pw.stop()

    async def test_mobile_and_desktop_header_geometry_and_zero_overflow(self):
        # Mobile 390x844 & 375x812 across EN, ES ("Unidad 4"), RU in Light & Dark
        for vp in ({"width": 390, "height": 844}, {"width": 375, "height": 812}):
            for lang in ("es", "en", "ru"):
                theme = "dark" if (vp["width"] == 390 and lang == "es") else "light"
                with self.subTest(vp=vp["width"], lang=lang, theme=theme):
                    ctx = await self.browser.new_context(viewport=vp, has_touch=True, is_mobile=True, reduced_motion="reduce")
                    page = await ctx.new_page()
                    errors: list[str] = []
                    page.on("pageerror", lambda err: errors.append(str(err)))
                    await gate.setup_network_stubs(page, self.base_url)
                    await page.goto(f"{self.base_url}/index.html?lang={lang}&theme={theme}#home", wait_until="domcontentloaded")
                    await page.wait_for_selector("#mobileSearchBtn", state="visible", timeout=10000)
                    await page.wait_for_timeout(150)

                    metrics = await page.evaluate("""() => {
                        const mob = document.querySelector('.mobile');
                        const sBtn = document.getElementById('mobileSearchBtn');
                        const mBtn = document.getElementById('menuBtn');
                        const mr = mob.getBoundingClientRect();
                        const sr = sBtn.getBoundingClientRect();
                        const br = mBtn.getBoundingClientRect();
                        return {
                            scrollW: document.documentElement.scrollWidth,
                            innerW: window.innerWidth,
                            mobH: Math.round(mr.height),
                            sVisible: sr.width > 0 && sr.height > 0,
                            sH: Math.round(sr.height),
                            sW: Math.round(sr.width),
                            mVisible: br.width > 0 && br.height > 0,
                            mH: Math.round(br.height),
                            mW: Math.round(br.width),
                            mHasSvg: Boolean(mBtn.querySelector('svg')),
                            mAria: mBtn.getAttribute('aria-label') || '',
                            deskHidden: getComputedStyle(document.getElementById('desktopSearchBtn')).display === 'none',
                        };
                    }""")
                    self.assertEqual([], errors)
                    self.assertLessEqual(metrics["scrollW"], metrics["innerW"], f"Horizontal overflow: {metrics}")
                    self.assertLessEqual(metrics["mobH"], 62, f".mobile taller than 62px: {metrics}")
                    self.assertTrue(metrics["sVisible"] and metrics["sH"] >= 36, f"#mobileSearchBtn geometry: {metrics}")
                    self.assertTrue(metrics["mVisible"] and metrics["mH"] >= 36, f"#menuBtn geometry: {metrics}")
                    self.assertTrue(metrics["mHasSvg"], f"#menuBtn lost hamburger SVG on lang={lang}")
                    self.assertTrue(bool(metrics["mAria"]), f"#menuBtn missing aria-label on lang={lang}")
                    self.assertTrue(metrics["deskHidden"], "#desktopSearchBtn must be hidden on mobile")
                    await ctx.close()

        # Desktop 1440x900 .bar height <= 50px
        ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        page = await ctx.new_page()
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(f"{self.base_url}/index.html?lang=en&theme=light#kitchen", wait_until="domcontentloaded")
        await page.wait_for_selector("#desktopSearchBtn", state="visible", timeout=10000)
        bar_h = await page.evaluate("() => Math.round(document.querySelector('main > .bar').getBoundingClientRect().height)")
        self.assertLessEqual(bar_h, 50, f"Desktop main > .bar height exceeded 50px: {bar_h}")
        await ctx.close()

    async def test_triggers_shortcuts_guards_and_plan_shell_navigation(self):
        ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
        page = await ctx.new_page()
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        await gate.setup_network_stubs(page, self.base_url)
        await page.goto(f"{self.base_url}/index.html?lang=en&theme=light#kitchen", wait_until="domcontentloaded")
        await page.wait_for_selector("#desktopSearchBtn", state="visible", timeout=10000)
        await page.wait_for_timeout(300)

        # 1. Trigger via #desktopSearchBtn & Escape restores focus
        await page.click("#desktopSearchBtn")
        await page.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)
        self.assertEqual("u4SearchInput", await page.evaluate("() => document.activeElement.id"))
        await page.keyboard.press("Escape")
        await page.wait_for_selector("#u4SearchModal[hidden]", state="attached", timeout=5000)
        self.assertEqual("desktopSearchBtn", await page.evaluate("() => document.activeElement.id"))

        # 2. Trigger via Ctrl+K / Meta+K toggle
        await page.keyboard.press("Control+k")
        await page.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)
        await page.keyboard.press("Control+k")
        await page.wait_for_selector("#u4SearchModal[hidden]", state="attached", timeout=5000)

        # 3. Guarded '/' shortcut: must NOT open when typing in #repText or #u4PinInput
        await page.evaluate("""() => {
            const f = document.getElementById('field');
            if (f) f.hidden = false;
            const rt = document.getElementById('repText');
            if (rt) rt.focus();
        }""")
        await page.keyboard.type("12/2 wire")
        self.assertTrue(await page.evaluate("() => document.getElementById('u4SearchModal').hidden"))

        # Test synthetic #u4PinInput guard too
        await page.evaluate("""() => {
            let p = document.getElementById('u4PinInput');
            if (!p) {
                p = document.createElement('input');
                p.id = 'u4PinInput';
                document.body.appendChild(p);
            }
            p.focus();
        }""")
        await page.keyboard.type("3/4")
        self.assertTrue(await page.evaluate("() => document.getElementById('u4SearchModal').hidden"))

        # Blur input -> '/' opens Search
        await page.evaluate("() => { if (document.activeElement) document.activeElement.blur(); document.body.focus(); }")
        await page.keyboard.press("/")
        await page.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)

        # 4. Clicking an Interactive Plan result opens #u4PlanShell and closes modal
        await page.fill("#u4SearchInput", "kitchen electrical")
        await page.wait_for_timeout(150)
        first_int = page.locator('#u4SearchResults a.u4-search-item[href="#plan:kitchen-electrical"]').first
        await first_int.wait_for(state="visible", timeout=5000)
        await first_int.click()
        await page.wait_for_selector("#u4PlanShell:not([hidden])", timeout=10000)
        self.assertTrue(await page.evaluate("() => document.getElementById('u4SearchModal').hidden"))
        self.assertEqual("#plan:kitchen-electrical", await page.evaluate("() => location.hash"))

        # 5. Open Search via #railSearchBtn WHILE #plan:kitchen-electrical is open!
        await page.wait_for_selector("#railSearchBtn", state="visible", timeout=5000)
        tag_name = await page.evaluate("() => document.getElementById('railSearchBtn').tagName")
        self.assertEqual("BUTTON", tag_name)
        await page.click("#railSearchBtn")
        await page.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)
        await page.keyboard.press("Escape")
        await page.wait_for_selector("#u4SearchModal[hidden]", state="attached", timeout=5000)
        self.assertEqual([], errors)
        await ctx.close()

        # 6. Mobile #mobileSearchBtn trigger + Escape
        mctx = await self.browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, reduced_motion="reduce")
        mpage = await mctx.new_page()
        await gate.setup_network_stubs(mpage, self.base_url)
        await mpage.goto(f"{self.base_url}/index.html?lang=en&theme=light#home", wait_until="domcontentloaded")
        await mpage.wait_for_selector("#mobileSearchBtn", state="visible", timeout=10000)
        await mpage.tap("#mobileSearchBtn")
        await mpage.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)
        await mpage.click("#u4SearchCloseBtn")
        await mpage.wait_for_selector("#u4SearchModal[hidden]", state="attached", timeout=5000)
        await mctx.close()

    async def test_queries_icons_family_collapse_trilingual_and_wcag_contrast(self):
        for theme in ("light", "dark"):
            with self.subTest(theme=theme):
                ctx = await self.browser.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
                page = await ctx.new_page()
                errors: list[str] = []
                page.on("pageerror", lambda err: errors.append(str(err)))
                await gate.setup_network_stubs(page, self.base_url)
                await page.goto(f"{self.base_url}/index.html?lang=en&theme={theme}#home", wait_until="domcontentloaded")
                await page.wait_for_selector("#desktopSearchBtn", state="visible", timeout=10000)
                await page.wait_for_timeout(850)  # allow idle prefetch of search-index.json
                await page.click("#desktopSearchBtn")
                await page.wait_for_selector("#u4SearchModal:not([hidden])", timeout=5000)

                seen_plan_icons: dict[str, str] = {}

                # A. "wainscot" -> interactive, guided, builder, reference, wiki + WCAG contrast
                await page.fill("#u4SearchInput", "wainscot")
                await page.wait_for_timeout(120)
                audit = await page.evaluate(CONTRAST_JS)
                self.assertGreaterEqual(len(audit), 4, f"Expected >=4 results for wainscot: {audit}")
                for row in audit:
                    self.assertEqual(0, row["nestedAnchors"], "HTML forbids nested <a> tags")
                    if row["kind"] in ("interactive", "guided", "builder", "reference"):
                        self.assertEqual(row["kind"], row["iconAttr"])
                        self.assertGreater(row["tileAlpha"], 0.9, f"Tile must be non-transparent: {row}")
                        self.assertGreaterEqual(row["tileRatio"], 4.5, f"Tile contrast < 4.5 ({theme}): {row}")
                        self.assertGreaterEqual(row["badgeRatio"], 4.5, f"Badge contrast < 4.5 ({theme}): {row}")
                        seen_plan_icons[row["kind"]] = row["svgHtml"]
                    if row["markRatio"] is not None:
                        self.assertGreaterEqual(row["markRatio"], 4.5, f"<mark> contrast < 4.5 ({theme}): {row}")

                # B. "Zephyr" -> reference manual with book icon
                await page.fill("#u4SearchInput", "Zephyr")
                await page.wait_for_timeout(120)
                z_audit = await page.evaluate(CONTRAST_JS)
                z_refs = [r for r in z_audit if r["kind"] == "reference"]
                self.assertGreaterEqual(len(z_refs), 2, f"Expected Zephyr reference manuals: {z_audit}")
                seen_plan_icons["reference"] = z_refs[0]["svgHtml"]
                for r in z_refs:
                    self.assertGreaterEqual(r["tileRatio"], 4.5)
                    self.assertGreaterEqual(r["badgeRatio"], 4.5)

                # All 4 plan-type SVG icons must exist and be distinct from one another
                self.assertEqual({"interactive", "guided", "builder", "reference"}, set(seen_plan_icons.keys()))
                self.assertEqual(4, len(set(seen_plan_icons.values())), "All 4 plan-type icons must have distinct SVGs")

                # C. "kitchen electrical" -> collapses parts under Full Plan
                await page.fill("#u4SearchInput", "kitchen electrical")
                await page.wait_for_timeout(120)
                ke_ids = await page.evaluate(
                    "() => [...document.querySelectorAll('#u4SearchResults a.u4-search-item')].map(a => a.getAttribute('data-search-id'))"
                )
                self.assertIn("plan-route::#plan:kitchen-electrical", ke_ids)
                self.assertIn("family-full::kitchen-electrical-guided", ke_ids)
                self.assertFalse(
                    any(i.startswith("family-part::kitchen-electrical-") for i in ke_ids),
                    f"Parts should collapse under Full Plan for 'kitchen electrical': {ke_ids}",
                )

                # D. "subpanel" -> surfaces Part 1 with restriction (and no unrelated glass-panel noise)
                await page.fill("#u4SearchInput", "subpanel")
                await page.wait_for_timeout(120)
                sub_rows = await page.evaluate(
                    """() => [...document.querySelectorAll('#u4SearchResults a.u4-search-item')].map(a => ({
                        id: a.getAttribute('data-search-id') || '',
                        text: (a.innerText || '').trim(),
                    }))"""
                )
                part1_hits = [r for r in sub_rows if r["id"].startswith("family-part::kitchen-electrical-") and r["id"].endswith("::1")]
                self.assertGreaterEqual(len(part1_hits), 2, f"Expected Guided & Builder Part 1 Dining Subpanel surfaced: {sub_rows[:8]}")
                self.assertTrue(
                    all("electrician" in r["text"].lower() for r in part1_hits),
                    f"Part 1 rows must show electrician-only restriction: {part1_hits}",
                )
                self.assertFalse(
                    any("halo-gw-b-gh" in r["id"] for r in sub_rows),
                    f"Unrelated 2-panel glass tub screen must not match 'subpanel': {sub_rows}",
                )

                # E. Spanish query "campana" -> surfaces hood plans
                await page.fill("#u4SearchInput", "campana")
                await page.wait_for_timeout(120)
                es_ids = await page.evaluate(
                    "() => [...document.querySelectorAll('#u4SearchResults a.u4-search-item')].map(a => a.getAttribute('data-search-id'))"
                )
                self.assertTrue(
                    any("hood" in i or "kitchen-west-ks4" in i for i in es_ids),
                    f"Spanish query 'campana' should surface hood plans: {es_ids}",
                )

                # F. Russian queries "вытяжка" and "розетка"
                for ru_q in ("вытяжка", "розетка"):
                    await page.fill("#u4SearchInput", ru_q)
                    await page.wait_for_timeout(120)
                    ru_cnt = await page.locator("#u4SearchResults a.u4-search-item").count()
                    self.assertGreaterEqual(ru_cnt, 1, f"Russian query '{ru_q}' returned 0 results")

                self.assertEqual([], errors)
                await ctx.close()


if __name__ == "__main__":
    unittest.main()
