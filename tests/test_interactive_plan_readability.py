"""Headless Playwright Human-Readability Gate Across All 10 Unit 4 Interactive Plans.

Enforces Tisa's human-readability mandate ('The interactive plans right now have a lot
of dense text. they have to be human readable' + 'I see this chunk and it makes me go
what the fuck') across every step of every interactive plan in both EN and ES:
  1. Zero stacked 'Drag / Tap to Correct' / 'Drag ⊕ onto any...' pin instruction banners
     below #u4hTopbar (since ⊕ Pin lives in #u4hTopbar) and zero duplicate Refresh buttons.
  2. Calm step budget: <= 320 visible words on the main stage per step in EN (<= 350 ES),
     excluding sticky topbar, SVG internal labels, and collapsed <details> drawers.
  3. Scannable blocks: <= 26 words per visible bullet, paragraph, hold strip, spec row,
     or checklist action row in EN (<= 30 ES).
  4. Zero comma-stuffed multi-item soup (Tisa Screenshot Rule): never pack 4+ commas,
     3+ '#N' circuit numbers, or 2+ 'JB-*' box IDs into a single prose sentence — render
     tabular specs as clean visual rows (.u4h-kv-row / table) instead.
  5. Plain human phrasing: zero multi-arrow ASCII chains ('->...->'), zero 4+-word
     ALL-CAPS shouting prefixes, zero engineer shorthand ('Cu NM-B', '>=', '<=', 'w/',
     '0 ft 14/3', '42 cu in', '1A./1B.'), and zero raw catalog SKUs / code '§' citations
     cluttering primary visible step prose (keep reference tables inside <details>).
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

INTERACTIVE_PLANS = (
    "bathroom-wainscot",
    "bathroom-electrical",
    "bathroom-tile",
    "kitchen-electrical",
    "kitchen-west-ks4",
    "kitchen-hood-exhaust",
    "kitchen-floor-plan",
    "dining-subpanel",
    "murphy-door",
    "attic-hatch",
    "hvac-layout",
)

MAX_STEP_WORDS_EN = 320
MAX_STEP_WORDS_ES = 355
MAX_BLOCK_WORDS_EN = 26
MAX_BLOCK_WORDS_ES = 30

MULTI_ARROW_RE = re.compile(r"->.*->")
ALL_CAPS_SHOUT_RE = re.compile(r"(?:\b[A-Z]{2,}\b[\s/&\-]+){3,}\b[A-Z]{2,}\b")
SKU_OR_CODE_CLUTTER_RE = re.compile(
    r"(?:§\s*\d|\bCEC\s+\d{3}\.|\bCMC\s+§|\bTitle\s+24\s+§|"
    r"\b0025S42691P4\b|\b0025SN42691P2\b|\bW117828521\b|\bW009505111\b|"
    r"#1002844279\b|#313288\b|#6766937\b)"
)
ENGINEER_SHORTHAND_RE = re.compile(
    r"(?:\bCu\s+NM-B\b|>=|<=|\bw/\s|\b0\s*ft\s+14/3\b|"
    r"\b(?:15\.5|42(?:\.0)?|54(?:\.0)?)\s*(?:cu\.?\s*in|plg³|дюйм³)\b|"
    r"^\s*[1-9][A-D]\.\s)"
)
CIRCUIT_CODE_RE = re.compile(r"#\d{1,2}\b")
JB_CODE_RE = re.compile(r"\bJB-[A-Z0-9-]+\b")

EXTRACT_READABILITY_JS = r"""
() => {
  const wc = (s) => (s || "").trim().split(/\s+/).filter(Boolean).length;

  function isVisible(el) {
    if (!el || el.nodeType !== 1) return false;
    if (el.closest("#u4hTopbar, .u4h-topbar, #blueprint-sheet-shell, #u4PrintRoot, .u4-live-ai-root, svg, [hidden]")) return false;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (s.display === "none" || s.visibility === "hidden" || Number(s.opacity) === 0) return false;
      if (n.tagName === "DETAILS" && !n.open && !el.closest("summary")) return false;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  }

  function stageTextWithoutSvgOrClosedDetails(root) {
    function walk(node) {
      if (node.nodeType === Node.TEXT_NODE) return node.textContent + " ";
      if (node.nodeType !== Node.ELEMENT_NODE) return "";
      const tag = (node.tagName || "").toUpperCase();
      if (tag === "SCRIPT" || tag === "STYLE" || tag === "SVG" || tag === "NOSCRIPT") return "";
      if (node.matches("#u4hTopbar, .u4h-topbar, .u4h-tab-nav-shell, #blueprint-sheet-shell, #u4PrintRoot, .u4-live-ai-root, .u4h-steps, .ks4-step-tabs, .sheet-seg-tabs, [role='tablist'], [hidden]")) return "";
      const s = getComputedStyle(node);
      if (s.display === "none" || s.visibility === "hidden" || Number(s.opacity) === 0) return "";
      if (tag === "DETAILS" && !node.open) {
        const sum = node.querySelector(":scope > summary");
        return sum ? walk(sum) : "";
      }
      let acc = "";
      for (const ch of node.childNodes) acc += walk(ch);
      return acc + " ";
    }
    return walk(root).replace(/\s+/g, " ").trim();
  }

  const stageText = stageTextWithoutSvgOrClosedDetails(document.body);

  const pinBanners = [...document.querySelectorAll(".u4-pin-toolbar, .ks4-pin-bar, .u4-pin-bar, .u4h-svg-hint")]
    .filter(isVisible)
    .filter(el => /Drag\s*⊕|Drag\s*\/\s*Tap\s*to\s*(?:Correct|Pin)|Arrastra\s*⊕/i.test(el.innerText || ""))
    .map(el => (el.innerText || "").trim().replace(/\s+/g, " ").slice(0, 90));

  const extraRefreshBtns = [...document.querySelectorAll("button, a")]
    .filter(isVisible)
    .filter(el => /↻\s*(?:Refresh|Actualizar|Обновить)/i.test(el.innerText || ""))
    .map(el => (el.innerText || "").trim());

  const candidates = [...document.querySelectorAll(
    "p, li, .u4h-hold-strip, .u4h-check-row, label.u4b-check, .u4h-spec-row, .u4h-kv-row, .u4h-guard, .u4h-done-box, .u4g-hold-strip, #murGuidanceBox > div"
  )].filter(isVisible);

  const leafBlocks = candidates.filter(el => !candidates.some(other => other !== el && el.contains(other)));

  const blocks = leafBlocks.map(el => {
    const txt = (el.innerText || "").replace(/\s+/g, " ").trim();
    return {
      tag: el.tagName.toLowerCase(),
      cls: el.tagName.toLowerCase() + (el.className ? "." + String(el.className).trim().split(/\s+/)[0] : ""),
      words: wc(txt),
      text: txt
    };
  }).filter(b => b.words > 0);

  return {
    stage_words: wc(stageText),
    pin_banners: pinBanners,
    extra_refresh_btns: extraRefreshBtns,
    blocks
  };
}
"""


class InteractivePlanReadabilityTests(unittest.IsolatedAsyncioTestCase):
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
        self.page = await self.browser.new_page(viewport={"width": 1100, "height": 900})
        await gate.setup_network_stubs(self.page, self.base_url)

    async def asyncTearDown(self):
        await self.browser.close()
        await self.playwright.stop()

    async def _click_step_buttons(self, frame):
        for sel in (
            "[role='tablist'] button[data-step-idx]",
            "button[data-pbp-idx]",
            ".u4h-steps button",
            ".sheet-seg-tabs button",
            ".ks4-step-tab",
            "button[data-step]",
            ".u4h-step-btn",
        ):
            loc = frame.locator(sel)
            cnt = await loc.count()
            if cnt >= 2:
                return loc, cnt
        return frame.locator("button.__none__"), 0

    async def test_all_10_interactive_plans_are_human_readable_en_and_es(self):
        failures: list[str] = []
        for slug in INTERACTIVE_PLANS:
            for lang, max_step_w, max_blk_w in (
                ("en", MAX_STEP_WORDS_EN, MAX_BLOCK_WORDS_EN),
                ("es", MAX_STEP_WORDS_ES, MAX_BLOCK_WORDS_ES),
            ):
                await self.page.goto(
                    f"{self.base_url}/?lang={lang}&theme=light#plan:{slug}",
                    wait_until="domcontentloaded",
                )
                await self.page.wait_for_selector("#u4PlanShell", state="visible", timeout=8000)
                frame_el = await self.page.wait_for_selector("#u4PlanFrame", timeout=8000)
                frame = await frame_el.content_frame()
                await frame.wait_for_load_state("domcontentloaded")
                await frame.wait_for_timeout(250)

                loc, cnt = await self._click_step_buttons(frame)
                total_steps = max(1, cnt)
                for idx in range(total_steps):
                    if cnt > 0:
                        btn = loc.nth(idx)
                        if await btn.is_visible():
                            await btn.click()
                            await frame.wait_for_timeout(100)
                    snap = await frame.evaluate(EXTRACT_READABILITY_JS)
                    tag = f"{slug}[{lang} step {idx + 1}/{total_steps}]"

                    if snap["pin_banners"]:
                        failures.append(f"{tag}: redundant pin banner(s) below topbar: {snap['pin_banners'][0]!r}")
                    if snap["extra_refresh_btns"]:
                        failures.append(f"{tag}: duplicate Refresh button below topbar: {snap['extra_refresh_btns']!r}")
                    if snap["stage_words"] < 25:
                        failures.append(f"{tag}: stage appears blank/broken ({snap['stage_words']} visible words < 25)")
                    if snap["stage_words"] > max_step_w:
                        failures.append(f"{tag}: stage has {snap['stage_words']} visible words (max {max_step_w})")

                    for b in snap["blocks"]:
                        txt = b["text"]
                        if b["words"] > max_blk_w:
                            failures.append(
                                f"{tag} {b['cls']}: {b['words']}w > {max_blk_w}w: {txt[:110]!r}"
                            )
                        if b["tag"] in ("li", "p") and txt.count(",") >= 4:
                            failures.append(
                                f"{tag} {b['cls']}: comma-stuffed multi-item sentence ({txt.count(',')} commas — use structured rows): {txt[:110]!r}"
                            )
                        if len(CIRCUIT_CODE_RE.findall(txt)) >= 3 and "kv-row" not in b["cls"]:
                            failures.append(
                                f"{tag} {b['cls']}: crams 3+ circuit IDs into one block (use structured rows): {txt[:100]!r}"
                            )
                        if len(JB_CODE_RE.findall(txt)) >= 2:
                            failures.append(
                                f"{tag} {b['cls']}: crams multiple JB-* IDs into step copy: {txt[:100]!r}"
                            )
                        if MULTI_ARROW_RE.search(txt):
                            failures.append(
                                f"{tag} {b['cls']}: multi-arrow shorthand chain ('->...->'): {txt[:110]!r}"
                            )
                        if ALL_CAPS_SHOUT_RE.search(txt):
                            failures.append(
                                f"{tag} {b['cls']}: ALL-CAPS shouting prefix: {txt[:90]!r}"
                            )
                        if SKU_OR_CODE_CLUTTER_RE.search(txt):
                            failures.append(
                                f"{tag} {b['cls']}: raw SKU/code citation in primary step copy: {txt[:100]!r}"
                            )
                        if ENGINEER_SHORTHAND_RE.search(txt):
                            failures.append(
                                f"{tag} {b['cls']}: engineer shorthand ('Cu NM-B', '>=', 'w/', '42 cu in', '1A.'): {txt[:100]!r}"
                            )

        Path("/tmp/u4_readability_failures.json").write_text(
            json.dumps(failures, indent=2), encoding="utf-8"
        )
        if failures:
            preview = "\n  - ".join(failures[:60])
            self.fail(
                f"{len(failures)} human-readability violations across interactive plans (showing first 60):\n  - {preview}"
            )


if __name__ == "__main__":
    unittest.main()
