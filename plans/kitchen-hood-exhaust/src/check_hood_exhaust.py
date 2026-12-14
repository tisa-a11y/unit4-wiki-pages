#!/usr/bin/env python3
"""Geometry, sheet-fit, SVG label clipping/collision, >=8pt print legibility, and readability checker
for `plans/kitchen-hood-exhaust/`.

Runs:
  1. `tools/check_print_sheets.py` across `builder-en.html` & `guided-en.html` (0 findings).
  2. Playwright headless Chromium sheet-overflow (`scrollHeight <= clientHeight + 2`, `scrollWidth <= clientWidth + 2`),
     SVG `<text>` containment inside parent `<svg>` bounding box, `<text>`-to-`<text>` non-overlap check,
     AND effective rendered print font-size gate (`>= 8.0 pt` / `10.6 px` at 96 dpi across all HTML & SVG text).
"""
from __future__ import annotations

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PLAN_DIR = HERE.parent
REPO_DIR = PLAN_DIR.parent.parent


def main() -> int:
    htmls = [
        PLAN_DIR / "builder-en.html",
        PLAN_DIR / "guided-en.html",
        PLAN_DIR / "builder-es.html",
        PLAN_DIR / "guided-es.html",
    ]
    for p in htmls:
        if not p.is_file():
            print(f"MISSING: {p}", file=sys.stderr)
            return 2

    res = subprocess.run([sys.executable, str(REPO_DIR / "tools" / "check_print_sheets.py"), *[str(p) for p in htmls]])
    if res.returncode != 0:
        return res.returncode

    from playwright.sync_api import sync_playwright

    findings: list[str] = []
    chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chrome_bin if pathlib.Path(chrome_bin).exists() else None)
        page = browser.new_page(viewport={"width": 960, "height": 1280})
        for hp in htmls:
            page.goto(hp.as_uri(), wait_until="load")
            page.emulate_media(media="print")
            issues = page.evaluate(
                """() => {
                  const out = [];
                  const MIN_PT = 8.0;
                  const PX_TO_PT = 72.0 / 96.0;
                  const sheets = [...document.querySelectorAll('section.sheet')];
                  sheets.forEach((sh, si) => {
                    const id = sh.id || ('sheet-' + (si + 1));
                    if (sh.scrollHeight > sh.clientHeight + 2) {
                      out.push(`${id}: vertical overflow scrollHeight=${sh.scrollHeight} > clientHeight=${sh.clientHeight}`);
                    }
                    if (sh.scrollWidth > sh.clientWidth + 2) {
                      out.push(`${id}: horizontal overflow scrollWidth=${sh.scrollWidth} > clientWidth=${sh.clientWidth}`);
                    }

                    // Check HTML text elements >= 8.0pt
                    sh.querySelectorAll('p, li, td, th, span, div, strong, a').forEach(el => {
                      if (el.closest('svg')) return;
                      const directTxt = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join('');
                      if (!directTxt) return;
                      const fsPx = parseFloat(getComputedStyle(el).fontSize || '12');
                      const fsPt = fsPx * PX_TO_PT;
                      if (fsPt < MIN_PT - 0.05) {
                        out.push(`${id} HTML text < 8pt (${fsPt.toFixed(2)}pt): "${directTxt.slice(0, 45)}"`);
                      }
                    });

                    // Check non-breaking fractional dimensions (.nb) never split across lines
                    sh.querySelectorAll('span.nb').forEach(nb => {
                      if (nb.getClientRects().length > 1) {
                        out.push(`${id} split dimension across line break: "${(nb.textContent || '').trim()}"`);
                      }
                    });

                    sh.querySelectorAll('svg').forEach((svg, vi) => {
                      const sb = svg.getBoundingClientRect();
                      const vb = svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width
                        ? svg.viewBox.baseVal.width : sb.width;
                      const scale = sb.width / vb;
                      const texts = [...svg.querySelectorAll('text')].map(t => {
                        const rawFs = parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize || '10');
                        const effPt = rawFs * scale * PX_TO_PT;
                        return {
                          txt: (t.textContent || '').trim(),
                          r: t.getBoundingClientRect(),
                          effPt
                        };
                      }).filter(x => x.txt.length > 0 && x.r.width > 0);
                      texts.forEach(t => {
                        if (t.r.left < sb.left - 1.5 || t.r.right > sb.right + 1.5 ||
                            t.r.top < sb.top - 1.5 || t.r.bottom > sb.bottom + 1.5) {
                          out.push(`${id} svg[${vi}] text clipped: "${t.txt}"`);
                        }
                        if (t.effPt < MIN_PT - 0.05) {
                          out.push(`${id} svg[${vi}] text < 8pt (${t.effPt.toFixed(2)}pt): "${t.txt}"`);
                        }
                      });
                      for (let i = 0; i < texts.length; i++) {
                        for (let j = i + 1; j < texts.length; j++) {
                          const a = texts[i].r, b = texts[j].r;
                          const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
                          const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
                          if (ox > 2.5 && oy > 2.5) {
                            out.push(`${id} svg[${vi}] text overlap (${ox.toFixed(1)}x${oy.toFixed(1)}): "${texts[i].txt}" vs "${texts[j].txt}"`);
                          }
                        }
                      }
                    });
                  });
                  return out;
                }"""
            )
            for msg in issues:
                findings.append(f"{hp.name} :: {msg}")
        browser.close()

    if findings:
        for f in findings:
            print("FAIL:", f, file=sys.stderr)
        print(f"CHECKS FAIL ({len(findings)} geometry/layout/typography findings)", file=sys.stderr)
        return 1

    print("CHECKS PASS (0 print-sheet, overflow, clip, overlap, or <8pt typography findings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
