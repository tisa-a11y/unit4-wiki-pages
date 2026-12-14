"""Browser checks for the wiki PDF reader, including the published Sink Wall PDF."""
from __future__ import annotations

import asyncio
import sys
import unittest
from pathlib import Path

from playwright.async_api import async_playwright, expect


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate


DOC = "2026-12-10_U4_Kitchen-Electrical_Guided_Part-3_Sink-Wall_EN"
VIEWPORT = "#u4PdfZoomViewport"
FIRST_PAGE = '.u4-pdf-page-box[data-page-number="1"]'
SECOND_PAGE = '.u4-pdf-page-box[data-page-number="2"]'


def mixed_height_pdf():
    """Generate a real two-page fixture with 600 × 800 and 600 × 1400 point pages."""
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 600 800] /Resources <<>> >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 600 1400] /Resources <<>> >>",
    ]
    pdf = bytearray(b"%PDF-1.4\n")
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(len(pdf))
        pdf.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
    xref = len(pdf)
    pdf.extend(b"xref\n0 5\n0000000000 65535 f \n")
    for offset in offsets:
        pdf.extend(f"{offset:010} 00000 n \n".encode())
    pdf.extend(f"trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return bytes(pdf)


class PdfViewerNavigationTests(unittest.IsolatedAsyncioTestCase):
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
        self.browser = await self.playwright.chromium.launch(**(
            {"executable_path": executable} if executable else {}
        ))

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def open_page(self, width, **options):
        page = await self.browser.new_page(
            viewport={"width": width, "height": 900}, ignore_https_errors=True, **options
        )
        await gate.setup_network_stubs(page, self.base_url)
        return page

    def url(self, number=None, lang="en"):
        return f"{self.base_url}/?lang={lang}&theme=light#doc:{DOC}" + (f":p{number}" if number else "")

    async def test_desktop_zoom_navigation_and_resize(self):
        page = await self.open_page(1440)
        await page.goto(self.url(2))
        viewport = page.locator(VIEWPORT)
        page_input = page.locator("#u4PdfPage")
        second = page.locator(SECOND_PAGE)
        canvas = second.locator("canvas[data-rendered-scale]")
        await expect(canvas).to_be_visible(timeout=20000)
        await expect(page_input).to_have_value("2")
        await expect(page.locator("#doc h1")).to_have_text("Part 3 · Sink wall")
        await expect(page.locator("#u4PdfFitWidth")).to_have_attribute("aria-pressed", "true")
        rect = await viewport.bounding_box()
        self.assertGreater(rect["width"], 1050)
        self.assertGreater(rect["height"], 680)
        self.assertAlmostEqual(
            await viewport.evaluate("el => el.clientWidth - el.querySelector('.u4-pdf-page-box').getBoundingClientRect().width"),
            24, delta=2,
        )
        self.assertTrue(await canvas.evaluate("""el => {
            const sample = document.createElement("canvas");
            sample.width = sample.height = 64;
            const ctx = sample.getContext("2d");
            ctx.drawImage(el, 0, 0, 64, 64);
            return ctx.getImageData(0, 0, 64, 64).data.some((value, i) => i % 4 !== 3 && value < 150);
        }"""), "A real PDF drawing should contain nonwhite pixels")

        # A small trackpad gesture zooms gradually and keeps the same spot under the mouse.
        initial_scale = float(await canvas.get_attribute("data-rendered-scale"))
        focal = {"x": rect["x"] + rect["width"] * .44, "y": rect["y"] + 260}
        fractions = """(el, point) => {
            const r = el.getBoundingClientRect();
            return [(point.x - r.left) / r.width, (point.y - r.top) / r.height];
        }"""
        before = await second.evaluate(fractions, focal)
        for _ in range(14):
            await viewport.dispatch_event("wheel", {"deltaY": -4, "ctrlKey": True, "clientX": focal["x"], "clientY": focal["y"]})
        after = await second.evaluate(fractions, focal)
        for start, end in zip(before, after):
            self.assertAlmostEqual(start, end, delta=.008)
        await page.wait_for_function(
            "value => +document.querySelector('.u4-pdf-page-box[data-page-number=\"2\"] canvas')?.dataset.renderedScale > value",
            arg=initial_scale * 1.1,
        )
        self.assertLess(float(await canvas.get_attribute("data-rendered-scale")), initial_scale * 1.4)
        zoomed = page.locator("#u4PdfToolbar [data-u4-zoom-reset]")
        zoom_text = await zoomed.inner_text()
        self.assertGreater(await viewport.evaluate("el => el.scrollWidth - el.clientWidth"), 100)

        # Pin coordinates stay tied to the sheet after zooming.
        await page.locator("#u4PdfPinBtn").click()
        await expect(page.locator("#u4PdfPinBtn")).to_have_attribute("aria-pressed", "true")
        pin = await second.evaluate("""el => {
            const r = el.getBoundingClientRect();
            const { documentId, pageNumber, xPct, yPct } = resolvePinDropTarget(r.left + .38*r.width, r.top + .24*r.height);
            return { documentId, pageNumber, xPct, yPct };
        }""")
        self.assertEqual(pin, {"documentId": DOC, "pageNumber": 2, "xPct": 38, "yPct": 24})
        await page.locator("#u4PdfPinBtn").click()

        # A drag pans the zoomed drawing. Plain wheel scrolls the viewer without zooming.
        old_left, old_top = await viewport.evaluate("el => [el.scrollLeft, el.scrollTop]")
        await page.mouse.move(focal["x"], focal["y"])
        await page.mouse.down()
        await page.mouse.move(focal["x"] - 55, focal["y"] - 45, steps=5)
        await page.mouse.up()
        self.assertGreater(await viewport.evaluate("el => el.scrollLeft"), old_left + 40)
        self.assertGreater(await viewport.evaluate("el => el.scrollTop"), old_top + 30)
        old_top = await viewport.evaluate("el => el.scrollTop")
        await page.mouse.wheel(0, 65)
        await page.wait_for_function("top => document.querySelector('#u4PdfZoomViewport').scrollTop > top", arg=old_top)
        await expect(zoomed).to_have_text(zoom_text)

        await page.set_viewport_size({"width": 1150, "height": 780})
        await expect(page_input).to_have_value("2")
        await expect(zoomed).to_have_text(zoom_text)
        await page.locator("#u4PdfFitPage").click()
        await expect(page_input).to_have_value("2")
        await expect(page.locator("#u4PdfFitPage")).to_have_attribute("aria-pressed", "true")
        self.assertLess((await second.bounding_box())["height"],
                        (await viewport.bounding_box())["height"])
        self.assertLessEqual(await viewport.evaluate("el => el.scrollWidth - el.clientWidth"), 1)

        await page_input.fill("4")
        await page_input.press("Enter")
        await expect(page.locator("#u4PdfNext")).to_be_disabled()
        await expect(page.locator("#u4PdfPageHint")).to_have_text("Page 4 / 4")
        await viewport.press("ArrowLeft")
        await expect(page_input).to_have_value("3")
        await page.locator("#u4PdfPrev").click()
        await expect(page_input).to_have_value("2")
        await page.locator("#u4PdfNext").click()
        await expect(page_input).to_have_value("3")
        await zoomed.click()
        await expect(page.locator("#u4PdfFitWidth")).to_have_attribute("aria-pressed", "true")
        await expect(page_input).to_have_value("3")
        await page.close()

    async def test_mobile_width_and_zoom_while_pdf_canvas_loads(self):
        page = await self.open_page(390, has_touch=True, is_mobile=True)
        await page.goto(f"{self.base_url}/?lang=es&theme=light#home")
        # Delay only completion of PDF.js rasterization; the PDF and canvas data are real.
        await page.evaluate("""() => {
            const load = loadPdfLib;
            window.resumePdfPaint = null;
            const hold = new Promise(resolve => { window.resumePdfPaint = resolve; });
            loadPdfLib = async () => {
                const lib = await load();
                return {
                    getDocument(options) {
                        const job = lib.getDocument(options);
                        return {
                            destroy: () => job.destroy(),
                            promise: job.promise.then(pdf => ({
                                numPages: pdf.numPages,
                                getPage: async number => {
                                    const sheet = await pdf.getPage(number);
                                    const render = sheet.render.bind(sheet);
                                    sheet.render = args => {
                                        const task = render(args);
                                        return {
                                            cancel: () => task.cancel(),
                                            promise: task.promise.then(() => hold)
                                        };
                                    };
                                    return sheet;
                                }
                            }))
                        };
                    }
                };
            };
        }""")
        await page.goto(self.url(1, "es"))
        viewport = page.locator(VIEWPORT)
        zoom_in = page.locator("#u4PdfToolbar [data-u4-zoom-in]")
        await expect(zoom_in).to_be_enabled(timeout=20000)
        page_one = page.locator(FIRST_PAGE)
        await expect(page_one.locator("canvas[data-rendered-scale]")).to_have_count(0)
        await expect(page.locator("#u4PdfFitWidth")).to_have_attribute("aria-label", "Ajustar ancho")
        print_link = page.get_by_role("link", name="Imprimir", exact=True)
        await expect(print_link).to_have_attribute("href", "./plans/kitchen-electrical/packets/g-3-en.pdf")
        self.assertEqual((await print_link.inner_text()).strip(), "")
        for width in (390, 320):
            await page.set_viewport_size({"width": width, "height": 780})
            await page.wait_for_function("""() => {
                const v = document.querySelector('#u4PdfZoomViewport');
                const sheet = v.querySelector('.u4-pdf-page-box');
                return Math.abs(v.clientWidth - sheet.getBoundingClientRect().width - 24) < 2;
            }""")
            metrics = await page.evaluate("""() => ({
                overflow: document.documentElement.scrollWidth - innerWidth,
                small: [...document.querySelectorAll('#u4PdfToolbar button, #u4PdfToolbar input, #u4PdfToolbar a')].filter(
                    el => el.getBoundingClientRect().width < 43.5 || el.getBoundingClientRect().height < 43.5
                ).map(el => el.id || el.textContent)
            })""")
            self.assertLessEqual(metrics["overflow"], 1)
            self.assertEqual(metrics["small"], [])
        before = (await page_one.bounding_box())["width"]
        await zoom_in.click()
        expected = (await page_one.bounding_box())["width"]
        self.assertAlmostEqual(expected / before, 1.25, delta=.03)
        await page.evaluate("window.resumePdfPaint()")
        await expect(page_one.locator("canvas[data-rendered-scale]")).to_be_visible()
        self.assertAlmostEqual((await page_one.bounding_box())["width"], expected, delta=1)
        self.assertLessEqual(await page.evaluate("document.documentElement.scrollWidth - innerWidth"), 1)
        await page.locator("#u4PdfFitWidth").click()
        self.assertLessEqual(await viewport.evaluate("el => el.scrollWidth - el.clientWidth"), 1)
        await page.close()

    async def test_fit_page_refits_mixed_page_heights_after_ordinary_scroll(self):
        page = await self.open_page(1440)
        await page.route("**/g-3-en.pdf", lambda route: route.fulfill(
            content_type="application/pdf", body=mixed_height_pdf(),
        ))
        await page.goto(self.url())
        first = page.locator(FIRST_PAGE)
        second = page.locator(SECOND_PAGE)
        await expect(first.locator("canvas[data-rendered-scale]")).to_be_visible(timeout=20000)
        viewport = page.locator(VIEWPORT)
        fit = page.locator("#u4PdfFitPage")
        await fit.click()
        first_height = (await first.bounding_box())["height"]
        self.assertGreater((await second.bounding_box())["height"], (await viewport.bounding_box())["height"])

        await viewport.hover()
        await page.mouse.wheel(0, round(first_height + 45))
        await expect(page.locator("#u4PdfPage")).to_have_value("2")
        await expect(fit).to_have_attribute("aria-pressed", "true")
        second_box = await second.bounding_box()
        viewport_box = await viewport.bounding_box()
        self.assertLess(second_box["height"], viewport_box["height"])
        self.assertGreater(second_box["y"], viewport_box["y"])
        self.assertLess(second_box["y"] + second_box["height"], viewport_box["y"] + viewport_box["height"])

        await page.mouse.wheel(0, -900)
        await expect(page.locator("#u4PdfPage")).to_have_value("1")
        self.assertAlmostEqual((await first.bounding_box())["height"], first_height, delta=1)
        await page.close()

    async def test_native_pdf_fallback_disarms_pin_and_keeps_print(self):
        page = await self.open_page(1440)
        allow_failure = asyncio.Event()

        async def fail_pdf_worker_library(route):
            await allow_failure.wait()
            await route.abort()

        await page.route("https://cdnjs.cloudflare.com/ajax/libs/pdf.js/**", fail_pdf_worker_library)
        try:
            await page.goto(self.url(4), wait_until="domcontentloaded")
            pin = page.locator("#u4PdfPinBtn")
            await pin.click()
            await expect(pin).to_have_attribute("aria-pressed", "true")
            allow_failure.set()
            await expect(page.locator(".is-pdf .vframe iframe")).to_have_attribute(
                "src", "./plans/kitchen-electrical/packets/g-3-en.pdf#page=4",
            )
            await expect(pin).to_be_hidden()
            await expect(page.locator("#u4PinDragPill")).to_be_hidden()
            await expect(page.locator("#u4PinArmBanner")).to_be_hidden()
            await expect(page.locator("#u4PdfFitPage")).to_be_hidden()
            await expect(page.get_by_role("link", name="Print", exact=True)).to_be_visible()
            self.assertFalse(await page.evaluate("window.__u4PinArmed"))
        finally:
            allow_failure.set()
            await page.close()


if __name__ == "__main__":
    unittest.main()
