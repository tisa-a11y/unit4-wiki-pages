"""Regression coverage for the repaired real tile plan and image audit.

These tests run the shipped page, including its SVG and print renderers. They do
not reproduce the coordinate calculations or depend on the editorial thresholds.
"""
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import usability_gate as gate


class WikiRepairDOMTests(unittest.IsolatedAsyncioTestCase):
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
            **({'executable_path': executable} if executable else {}))
        self.page = await self.browser.new_page(
            viewport={'width': 390, 'height': 844})
        await gate.setup_network_stubs(self.page, self.base_url)

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def test_bathroom_all_steps_both_languages_render_and_print(self):
        errors = []
        self.page.on('pageerror', lambda error: errors.append(str(error)))
        for language in ('en', 'es'):
            await self.page.emulate_media(media='screen')
            await self.page.goto(self.base_url + '/plans/bathroom-tile/?standalone=1&lang=' + language)
            await self.page.locator('.u4h-part-summary').wait_for(timeout=10000)
            self.assertEqual(5, await self.page.locator('#u4hBody [role="tablist"] [data-step-idx]').count())
            for step_idx in range(5):
                with self.subTest(language=language, step_idx=step_idx):
                    errors.clear()
                    await self.page.locator('.u4h-part-summary').click()
                    await self.page.locator(f'#u4hBody [role="tablist"] [data-step-idx="{step_idx}"]').click()
                    await self.page.wait_for_timeout(120)
                    self.assertEqual([], errors, 'Runtime errors in real tile plan')
                    body = await self.page.locator('#u4hBody').inner_text()
                    self.assertGreater(len(body.strip()), 100)
                    self.assertNotRegex(body, r'\b(?:undefined|NaN|Infinity)\b')
                    self.assertGreater(await self.page.locator('#u4hBody svg').count(), 0)
                    geometry_errors = await self.page.evaluate(r'''() => {
                        const errors = [];
                        const attrs = new Set(['x','y','x1','y1','x2','y2',
                            'cx','cy','r','rx','ry','width','height',
                            'viewBox','points','d','transform']);
                        for (const el of document.querySelectorAll('#u4hBody svg, #u4hBody svg *')) {
                            for (const attr of el.attributes) {
                                if (!attrs.has(attr.name)) continue;
                                const value = attr.value;
                                if (/NaN|undefined|Infinity/.test(value)) {
                                    errors.push(el.tagName + ' ' + attr.name + '=' + value);
                                }
                            }
                        }
                        return errors;
                    }''')
                    self.assertEqual([], geometry_errors, 'Invalid SVG coordinates')
            pdf_href = await self.page.locator('#u4hPdfBtn').get_attribute('href')
            self.assertIn('_ES.pdf' if language == 'es' else '_EN.pdf', pdf_href or '')

    async def test_room_navigation_keeps_holds_and_clears_previous_details(self):
        await self.page.goto(self.base_url + '/?lang=en#hvac')
        await self.page.wait_for_function("document.querySelector('#sec-concept')")
        room_text = await self.page.locator('#doc').inner_text()
        self.assertIn('Quiet central gas forced-air heating', room_text)
        self.assertIn('zero roof cuts', room_text)
        self.assertEqual(4, await self.page.locator('#sec-facts .u4-fact-card').count())
        details_html = await self.page.locator('#roomTechnical #sec-details').inner_html()
        self.assertIn('Hold ceiling cuts', details_html)
        self.assertIn('side-entry notches', details_html)
        self.assertEqual(0, await self.page.locator('#sec-checklist').count())
        self.assertEqual(1, await self.page.locator('#sec-details').count())
        self.assertEqual(1, await self.page.locator('nav#rail').count())
        await self.page.wait_for_function("document.querySelector('#u4AiFloatingDock')")
        self.assertEqual('static', await self.page.locator('#u4AiFloatingDock').evaluate(
            '(el) => getComputedStyle(el).position'))
        self.assertEqual(1, await self.page.locator('#u4AiFloatingDock').count())
        await self.page.evaluate("location.hash = 'decisions'")
        await self.page.wait_for_function("document.querySelector('#doc h1')?.textContent === 'Project Planning'")
        self.assertEqual(0, await self.page.locator('#roomTechnical > *').count(),
                         'Previous room details must not remain on the decisions page')
        await self.page.evaluate("location.hash = 'electrical'")
        await self.page.wait_for_function("document.querySelector('#sec-facts')")
        self.assertEqual(1, await self.page.locator('#sec-details').count())
        self.assertEqual(1, await self.page.locator('nav#rail').count())
        self.assertEqual(1, await self.page.locator('#u4AiFloatingDock').count())

    async def test_relocated_details_keep_links_zoom_images_and_pin_targets(self):
        await self.page.goto(self.base_url + '/?lang=en#electrical')
        await self.page.wait_for_function("document.querySelector('#sec-concept')")
        # Supply deterministic room content through the real show()/crewRoom() path.
        # This edits only in-memory test state, never source files or connected data.
        fixture = '# Electrical\n\n## Concept\nCheck the electrical wall before closing it.\n\n## Fixture technical reference\n\n[Fixture attic plan](./plans/attic-hatch/)\n\n<p id="fixture-pin-text">Verify the service platform reference before cutting.</p>\n\n<img id="fixture-detail-image" src="./wiki-images/favicon-32.png" alt="Fixture detail photograph" width="64" height="64">\n\n<svg id="fixture-detail-svg" width="160" height="100" viewBox="0 0 160 100"><rect x="10" y="10" width="140" height="80" fill="green" /></svg>'
        await self.page.evaluate("md => { live.electrical = {md, at: Date.now()}; show('electrical'); }", fixture)
        details = self.page.locator('#roomTechnical #sec-details')
        self.assertEqual(1, await details.count())
        await details.locator(':scope > summary').click()
        link = details.get_by_role('link', name='Fixture attic plan')
        self.assertTrue((await link.get_attribute('href')).startswith('#plan:attic-hatch'))
        self.assertEqual('./plans/attic-hatch/', await link.get_attribute('data-u4-plan-base'))
        self.assertEqual(1, await details.locator('.u4-zoom-inline #fixture-detail-svg').count())
        zoom = details.locator('.u4-zoom-inline').filter(has=self.page.locator('#fixture-detail-svg'))
        scale_before = await zoom.locator('.u4-zoom-inline-view').evaluate('(el) => el.__u4ZoomCtrl.getScale()')
        await zoom.locator('[data-u4-zoom-in]').click()
        self.assertGreater(await zoom.locator('.u4-zoom-inline-view').evaluate('(el) => el.__u4ZoomCtrl.getScale()'), scale_before)
        self.assertTrue(await details.get_attribute('data-u4-pin-anchor'))
        anchors = await self.page.locator('[data-u4-pin-anchor]').evaluate_all(
            '(elements) => elements.map(el => el.dataset.u4PinAnchor)')
        self.assertEqual(len(anchors), len(set(anchors)), 'Pin anchors must be unique across both surfaces')
        text = details.locator('#fixture-pin-text')
        await text.scroll_into_view_if_needed()
        target = await text.evaluate("""el => {
            const r=el.getBoundingClientRect();
            const result=resolvePinDropTarget(r.left+r.width/2, r.top+r.height/2);
            return result && {kind:result.surfaceKind, room:result.roomKey, anchor:result.anchorId};
        }""")
        self.assertIsNotNone(target, 'A detail paragraph must remain a pin drop target')
        self.assertEqual('room', target['kind'])
        self.assertEqual('electrical', target['room'])
        self.assertEqual(await details.get_attribute('data-u4-pin-anchor'), target['anchor'])
        image = details.locator('#fixture-detail-image')
        await image.click()
        self.assertTrue(await self.page.locator('#u4GalLightbox').is_visible())
        self.assertEqual('Fixture detail photograph', await self.page.locator('#u4LbTitle').inner_text())

    async def test_image_audit_skips_hidden_lazy_but_reports_visible_broken(self):
        valid = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='30' height='30'%3E%3Crect width='30' height='30' fill='green'/%3E%3C/svg%3E"
        await self.page.set_content('''
            <div hidden><img id="hidden-lazy" loading="lazy" width="30" height="30"
                alt="Hidden valid photograph" src="''' + valid + '''"></div>
            <details><summary>Reference photos</summary><img id="closed-lazy"
                loading="lazy" width="30" height="30" alt="Collapsed valid photograph"
                src="''' + valid + '''"></details>
            <img id="visible-lazy" loading="lazy" width="30" height="30"
                alt="Visible valid photograph" src="''' + valid + '''">
        ''')
        self.assertEqual([], await self.page.evaluate(gate.JS_IMAGE_INTEGRITY))
        self.assertEqual('lazy', await self.page.locator('#hidden-lazy').get_attribute('loading'))
        self.assertEqual('lazy', await self.page.locator('#closed-lazy').get_attribute('loading'))
        self.assertGreater(await self.page.locator('#visible-lazy').evaluate(
            '(img) => img.naturalWidth'), 0)
        await self.page.evaluate('''() => {
            const broken = document.createElement('img');
            broken.src = 'data:image/png;base64,bm90LWFuLWltYWdl';
            broken.alt = 'Visible broken photograph';
            broken.width = broken.height = 30;
            document.body.append(broken);
        }''')
        issues = await self.page.evaluate(gate.JS_IMAGE_INTEGRITY)
        self.assertEqual(1, len(issues), issues)
        self.assertIn('Broken image (naturalWidth=0)', issues[0])
        self.assertIn('Visible broken photograph', issues[0])


if __name__ == '__main__':
    unittest.main()
