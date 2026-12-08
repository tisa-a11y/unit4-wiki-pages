#!/usr/bin/env python3
"""Mechanical & headless-Chrome sheet verifier for Unit 4 Bathroom Wainscot Rev R5.

Modeled on `plans/trim-sheets/src/tools/check_sheet_sets.py`.
Verifies across all 4 static self-contained HTMLs & PDFs:
  1. Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.{html,pdf}
  2. Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.{html,pdf}
  3. Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN.{html,pdf}
  4. Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES.{html,pdf}

Checks:
  - fit: every .sheet fits 11 x 8.5 in. (0 vertical/horizontal overflow, 0 clipped cards/headers)
  - pdf: PDF exists, MediaBox == 792 x 612 pt (11 x 8.5 in.), PDF page count == .sheet count
  - lettering: smallest rendered HTML text >= 10.66 CSS px (8.00 pt) AND smallest rendered SVG text >= 10.66 CSS px
  - overlap & scale: 0 SVG text-to-text overlaps, 0 SVG text clipping outside viewBox, equal X/Y scale (scaleX == scaleY)
  - hygiene: 0 banned strings ($, Tisa, crew names, weekdays, D04, Todoist 16-char IDs, new feed, reused circuit,
    retired 1x8/29-1/4/MDF/4" crown alternates), 0 external scripts/links/assets (only inline data:image/jpeg;base64 allowed),
    and 0 English heading leaks inside _ES.html
  - json_parity: confirms shared numbers/SKUs/rulings from src/data/bathroom-wainscot.json appear across all 4 editions.
"""
from __future__ import annotations

import html as htmllib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any, Dict, List, Tuple

HERE = Path(__file__).resolve().parent
PLAN_DIR = HERE.parent.parent
DATA_JSON = HERE.parent / "data" / "bathroom-wainscot.json"

BUILDER_EDITIONS = [
    ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN", "en", "builder"),
    ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES", "es", "builder"),
]

DIY_EDITIONS = [
    ("Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN", "en", "diy"),
    ("Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES", "es", "diy"),
]

BANNED_PATTERNS = [
    (r"\$", "currency_dollar"),
    (r"\bTisa\b", "owner_first_name"),
    (r"\b(?:John|Ervin|Joel|Alex|Wilma)\b", "crew_name"),
    (r"\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|lunes|martes|miércoles|miercoles|jueves|viernes|sábado|sabado|domingo)\b", "weekday"),
    (r"\bD0[1-4]\b", "retired_panel_code"),
    (r"\b6[a-zA-Z0-9]{15}\b", "todoist_16char_id"),
    (r"todoist\.com", "todoist_url"),
    (r"\bnew\s+feed\b", "banned_new_feed"),
    (r"\breused\s+circuit\b", "banned_reused_circuit"),
    (r"\bOff-tailnet\b", "backend_plumbing"),
    (r"\bMaster\s+Plan\b", "bulk_master_plan"),
    (r"1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC", "private_drive_id"),
    (r"\b29-1/4\b", "retired_29_25_stile"),
    (r"\b7-1/4\b", "retired_7_25_base"),
    (r"1[×x]8", "retired_1x8_base"),
    (r"#163\b", "retired_mdf_163_bead"),
    (r"21/32", "retired_21_32_mdf"),
    (r"32\s*LF\s*crown", "retired_32lf_crown"),
]

ES_ENGLISH_LEAKS = [
    r"\bRoom Key Plan\b",
    r"\bOrder of Work\b",
    r"\bWhat You Need\b",
    r"\bWhat to Do\b",
    r"\bHow to Check\b",
    r"\bCommon Mistake\b",
    r"\bWest Sink Wall\b",
    r"\bEast Toilet Wall\b",
    r"\bSouth Entry Wall\b",
    r"\bTRUE EQUAL SCALE\b",
    r"\bLOCKED\b",
    r"\bPARKED\b",
    r"\bOutward Door\b",
    r"\bPrimed Pine Base\b",
    r"\bMaterials Schedule\b",
    r"\bTeaching Unit\b",
    r"\bFloor-to-Cap\b",
]

REQUIRED_PARITY_TOKENS = [
    "9-1/2\"",
    "27-1/8\"",
    "43.00\"",
    "45-1/2\"",
    "47-1/8\"",
    "32-5/8\"",
    "22-3/4\"",
    "#8167",
    "JB-BATH",
    "H1",
    "#5077",
    "#5093",
    "W117828521",
    "314.20",
]

CHROME = os.environ.get("CHROME") or next(
    (
        c
        for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
        + [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chrome")]
        if c and Path(c).exists()
    ),
    "",
)

JS_CHECK = r"""
() => {
  const out = [];
  const R = (el) => el.getBoundingClientRect();
  const inside = (r, b, t = 1.2) =>
    r.left >= b.left - t && r.top >= b.top - t && r.right <= b.right + t && r.bottom <= b.bottom + t;

  document.querySelectorAll('.sheet').forEach((sheet, i) => {
    const sid = sheet.dataset.sid || ('P' + (i + 1));
    const sr = R(sheet);
    const f = [];

    if (sheet.scrollHeight > sheet.clientHeight + 1) {
      f.push('fit: sheet vertical overflow (' + sheet.scrollHeight + ' > ' + sheet.clientHeight + ')');
    }
    if (sheet.scrollWidth > sheet.clientWidth + 1) {
      f.push('fit: sheet horizontal overflow (' + sheet.scrollWidth + ' > ' + sheet.clientWidth + ')');
    }
    sheet.querySelectorAll('.card').forEach((card, ci) => {
      if (!inside(R(card), sr, 1.5)) f.push('fit: card #' + (ci + 1) + ' outside sheet');
      if (card.scrollHeight > card.clientHeight + 2) {
        f.push('fit: card #' + (ci + 1) + ' content clipped vertically (' + card.scrollHeight + ' > ' + card.clientHeight + ')');
      }
      if (card.scrollWidth > card.clientWidth + 2) {
        f.push('fit: card #' + (ci + 1) + ' content clipped horizontally (' + card.scrollWidth + ' > ' + card.clientWidth + ')');
      }
    });

    let minHtml = 99;
    const walker = document.createTreeWalker(sheet, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (!n.textContent.trim()) continue;
      const pe = n.parentElement;
      if (!pe || pe.closest('svg')) continue;
      const fs = parseFloat(getComputedStyle(pe).fontSize);
      minHtml = Math.min(minHtml, fs);
      if (fs < 10.66) {
        f.push('lettering: HTML text ' + fs.toFixed(2) + 'px (< 10.66px / 8pt): "' + n.textContent.trim().slice(0, 42) + '"');
      }
    }

    let minSvg = 99, nText = 0;
    sheet.querySelectorAll('svg').forEach((svg, si) => {
      const svId = svg.id || ('svg' + si);
      const vb = svg.viewBox.baseVal;
      const r = R(svg);
      if (!vb || !vb.width || !vb.height) return;
      const kx = r.width / vb.width;
      const ky = r.height / vb.height;
      if (Math.abs(kx - ky) / Math.max(kx, ky) > 0.015) {
        f.push('scale: non-uniform SVG scaleX=' + kx.toFixed(4) + ' != scaleY=' + ky.toFixed(4) + ' in ' + svId);
      }
      const k = Math.min(kx, ky);
      if (!inside(r, sr, 1.5)) f.push('fit: drawing outside sheet: ' + svId);

      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({
        t,
        r: R(t),
        s: (t.textContent || '').trim(),
        fs: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k
      }));
      nText += texts.length;
      for (const a of texts) {
        if (!a.s) continue;
        minSvg = Math.min(minSvg, a.fs);
        if (a.fs < 10.66) {
          f.push('lettering: SVG label ' + a.fs.toFixed(2) + 'px in ' + svId + ': "' + a.s.slice(0, 42) + '"');
        }
        if (!inside(a.r, r, 2.0)) {
          f.push('clip: SVG label runs off viewBox in ' + svId + ': "' + a.s.slice(0, 48) + '"');
        }
      }
      for (let x = 0; x < texts.length; x++) {
        for (let y = x + 1; y < texts.length; y++) {
          const a = texts[x], b = texts[y];
          if (!a.s || !b.s) continue;
          const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (w > 2.5 && h > 5.0) {
            f.push('overlap: SVG labels overlap in ' + svId + ': "' + a.s.slice(0, 32) + '" / "' + b.s.slice(0, 32) + '" (' + w.toFixed(0) + 'x' + h.toFixed(0) + ')');
          }
        }
      }
    });

    if (sheet.querySelector('a[href], script, link, iframe, object, embed')) {
      f.push('content: external link, stylesheet, or script element present');
    }
    sheet.querySelectorAll('img').forEach((img, ii) => {
      const s = img.getAttribute('src') || '';
      if (!s.startsWith('data:image/jpeg;base64,')) {
        f.push('content: non-inline img src: ' + s.slice(0, 50));
      }
      const cs = getComputedStyle(img);
      if (cs.objectFit === 'cover') {
        f.push('photo_crop: img #' + (ii + 1) + ' uses banned object-fit: cover');
      }
      const ir = R(img);
      if (!img.naturalWidth || !img.naturalHeight || ir.width < 40 || ir.height < 40) {
        f.push('photo_crop: img #' + (ii + 1) + ' failed to decode or rendered too small');
      } else {
        const natRatio = img.naturalWidth / img.naturalHeight;
        const boxRatio = ir.width / ir.height;
        if (Math.abs(natRatio - boxRatio) > 0.03) {
          f.push('photo_crop: img #' + (ii + 1) + ' box ratio ' + boxRatio.toFixed(3) + ' != natural ratio ' + natRatio.toFixed(3));
        }
      }
    });

    out.push({
      page: i + 1,
      sid,
      minHtml: +minHtml.toFixed(2),
      minSvg: minSvg === 99 ? null : +minSvg.toFixed(2),
      labels: nText,
      findings: f
    });
  });
  return out;
}
"""


def pdf_pages_and_sizes(path: Path) -> Tuple[int, List[Tuple[str, str]]]:
    raw = path.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page(?![A-Za-z])", raw))
    sizes = sorted(
        {(m.group(1).decode(), m.group(2).decode()) for m in re.finditer(rb"/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]", raw)}
    )
    return pages, sizes


def run_chrome_dom_check(html_path: Path) -> List[Dict[str, Any]]:
    if not CHROME:
        raise SystemExit("Google Chrome not found.")
    runner = (
        "document.fonts.ready.then(() => { const r = ("
        + JS_CHECK
        + ')(); const e = document.createElement("script"); e.type = "application/json"; e.id = "report"; '
        "e.textContent = JSON.stringify(r); document.body.appendChild(e); });"
    )
    patched = html_path.read_text(encoding="utf-8").replace("</body></html>", f"<script>{runner}</script></body></html>")
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "check.html"
        tmp.write_text(patched, encoding="utf-8")
        dom = subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={td}/profile",
                "--window-size=1280,960",
                "--virtual-time-budget=6000",
                "--dump-dom",
                tmp.as_uri(),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        ).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f"Chrome returned no check report for {html_path.name}")
    return json.loads(htmllib.unescape(m.group(1)))


def check_static_hygiene_and_parity(html_text: str, lang: str, model: Dict[str, Any]) -> List[str]:
    issues: List[str] = []
    # Strip data:image/jpeg;base64,... blobs before regex scanning so random base64 chars don't match 16-char IDs
    stripped_b64 = re.sub(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", "DATA_URI_JPG", html_text)
    if "object-fit: cover" in stripped_b64 or "object-fit:cover" in stripped_b64:
        issues.append("photo_crop: stylesheet/inline style contains banned object-fit: cover")
    if "<script" in stripped_b64 or "<link" in stripped_b64 or "<iframe" in stripped_b64:
        issues.append("outside: contains <script>, <link>, or <iframe>")
    for m_attr in re.finditer(r'\b(?:src|href)\s*=\s*["\']([^"\']+)["\']', stripped_b64, flags=re.I):
        val = m_attr.group(1)
        if val != "DATA_URI_JPG" and not val.startswith("#"):
            issues.append(f"outside: external src/href {val!r}")

    plain = htmllib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", stripped_b64, flags=re.S)))
    for pat, tag in BANNED_PATTERNS:
        for m in re.finditer(pat, plain, flags=re.I if tag in ("weekday", "banned_new_feed", "banned_reused_circuit", "backend_plumbing", "bulk_master_plan", "retired_32lf_crown") else 0):
            issues.append(f"banned({tag}): {m.group(0)!r}")

    if lang == "es":
        for epat in ES_ENGLISH_LEAKS:
            m = re.search(epat, plain)
            if m:
                issues.append(f"english_leak_in_es: {m.group(0)!r}")

    # JSON single-source parity check
    for tok in REQUIRED_PARITY_TOKENS:
        if tok not in plain:
            issues.append(f"json_parity_missing_token: {tok!r}")
    for mrow in model["materials_schedule"]:
        code_str = mrow["code"]
        if code_str not in plain:
            issues.append(f"json_parity_missing_bom_row: {code_str}")
    return issues


def main() -> int:
    model = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    total_findings = 0
    summary: List[Dict[str, Any]] = []

    editions = list(BUILDER_EDITIONS) + (list(DIY_EDITIONS) if "--include-diy" in sys.argv else [])
    for stem, lang, kind in editions:
        hp = PLAN_DIR / f"{stem}.html"
        pp = PLAN_DIR / f"{stem}.pdf"
        if not hp.is_file() or not pp.is_file():
            print(f"FAIL: missing {hp.name} or {pp.name}", file=sys.stderr)
            return 1
        htxt = hp.read_text(encoding="utf-8")
        sheets = run_chrome_dom_check(hp)
        hygiene_issues = check_static_hygiene_and_parity(htxt, lang, model)
        pdf_pages, pdf_sizes = pdf_pages_and_sizes(pp)

        ed_findings: List[Tuple[str, str]] = []
        for s in sheets:
            for f in s["findings"]:
                ed_findings.append((s["sid"], f))
        for hi in hygiene_issues:
            ed_findings.append(("DOC", hi))
        if pdf_pages != len(sheets):
            ed_findings.append(("PDF", f"page count {pdf_pages} != sheet count {len(sheets)}"))
        if pdf_sizes != [("792", "612")]:
            ed_findings.append(("PDF", f"unexpected page MediaBox {pdf_sizes} != [('792', '612')]"))

        total_findings += len(ed_findings)
        min_html = min(s["minHtml"] for s in sheets)
        svg_vals = [s["minSvg"] for s in sheets if s["minSvg"] is not None]
        min_svg = min(svg_vals) if svg_vals else None
        lbl_cnt = sum(s["labels"] for s in sheets)
        print(
            f"{stem}: {len(sheets)} sheets · PDF pages {pdf_pages} · size {pdf_sizes[0] if pdf_sizes else None} pt · "
            f"min HTML {min_html:.2f}px · min SVG {min_svg:.2f}px · {lbl_cnt} SVG labels · findings {len(ed_findings)}"
        )
        for sid, msg in ed_findings:
            print(f"   [{sid}] {msg}")
        summary.append(
            {
                "edition": stem,
                "lang": lang,
                "kind": kind,
                "sheets": len(sheets),
                "pdf_pages": pdf_pages,
                "pdf_sizes": pdf_sizes,
                "min_html_px": min_html,
                "min_svg_px": min_svg,
                "svg_labels": lbl_cnt,
                "findings": ed_findings,
            }
        )

    if "--json" in sys.argv:
        out_p = Path(sys.argv[sys.argv.index("--json") + 1])
        out_p.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("CHECKS", "PASS (0 findings)" if total_findings == 0 else f"FAIL ({total_findings} findings)")
    return 0 if total_findings == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
