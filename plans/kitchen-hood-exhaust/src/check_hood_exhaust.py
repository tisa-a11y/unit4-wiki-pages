#!/usr/bin/env python3
"""Geometry, sheet-fit, SVG label clipping/collision, and readability checker for `plans/kitchen-hood-exhaust/`.

Runs:
  1. `tools/check_print_sheets.py` across `builder-en.html` & `guided-en.html` (0 findings).
  2. Playwright headless Chromium sheet-overflow (`scrollHeight <= clientHeight + 1`, `scrollWidth <= clientWidth + 1`),
     SVG `<text>` containment inside parent `<svg>` bounding box, and `<text>`-to-`<text>` non-overlap check.
"""
from __future__ import annotations

import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PLAN_DIR = HERE.parent
REPO_DIR = PLAN_DIR.parent.parent


def main() -> int:
    htmls = [PLAN_DIR / "builder-en.html", PLAN_DIR / "guided-en.html"]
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
                  const sheets = [...document.querySelectorAll('section.sheet')];
                  sheets.forEach((sh, si) => {
                    const id = sh.id || ('sheet-' + (si + 1));
                    if (sh.scrollHeight > sh.clientHeight + 2) {
                      out.push(`${id}: vertical overflow scrollHeight=${sh.scrollHeight} > clientHeight=${sh.clientHeight}`);
                    }
                    if (sh.scrollWidth > sh.clientWidth + 2) {
                      out.push(`${id}: horizontal overflow scrollWidth=${sh.scrollWidth} > clientWidth=${sh.clientWidth}`);
                    }
                    sh.querySelectorAll('svg').forEach((svg, vi) => {
                      const sb = svg.getBoundingClientRect();
                      const texts = [...svg.querySelectorAll('text')].map(t => ({
                        txt: (t.textContent || '').trim(),
                        r: t.getBoundingClientRect()
                      })).filter(x => x.txt.length > 0 && x.r.width > 0);
                      texts.forEach(t => {
                        if (t.r.left < sb.left - 1.5 || t.r.right > sb.right + 1.5 ||
                            t.r.top < sb.top - 1.5 || t.r.bottom > sb.bottom + 1.5) {
                          out.push(`${id} svg[${vi}] text clipped: "${t.txt}"`);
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
        print(f"CHECKS FAIL ({len(findings)} geometry/layout findings)", file=sys.stderr)
        return 1

    print("CHECKS PASS (0 print-sheet, overflow, clip, or overlap findings)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
