#!/usr/bin/env python3
"""Generates the 1-Page Printable SF Lowe's #3095 Pro-Desk Bulk Quote & Store Takeoff Sheet (EN)
for the Unit 4 Kitchen 3-Part Easy-Install Wainscot & Waterproof PVC Ceiling Crown package.

Designed to print cleanly on 1 standard Letter page (8.5 x 11 in.) to hand directly to the
SF Lowe's #3095 Pro Desk (491 Bayshore Blvd, San Francisco, CA 94124) or paste into a Lowe's
Pro Bulk Quote order. Zero $ prices in HTML/PDF (100% compliant with Unit 4 airlock & check_print_sheets.py).
"""
from __future__ import annotations

import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent          # plans/trim-sheets/kitchen/src
OUT_DIR = HERE.parent                                   # plans/trim-sheets/kitchen/
PHOTOS_JSON = HERE / 'data' / 'moulding-photos-b64.json'
PHOTOS = json.loads(PHOTOS_JSON.read_text(encoding='utf-8'))

STEM = 'Unit4-Kitchen-Wainscot-and-Crown-Lowes-Takeoff_EN'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


CSS = r"""
@page {
  size: letter portrait;
  margin: 0;
}
*, *::before, *::after {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
html, body {
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: #162329;
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
  font-size: 9.4pt;
  line-height: 1.24;
}
.sheet {
  width: 816px;
  height: 1054px;
  padding: 12px 18px 10px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: #ffffff;
}
.hdr {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  border-bottom: 2px solid #004990;
  padding-bottom: 5px;
  margin-bottom: 5px;
}
.hdr-kicker {
  font-size: 8.3pt;
  font-weight: 700;
  color: #004990;
  letter-spacing: .01em;
}
h1 {
  font-size: 14.5pt;
  font-weight: 800;
  margin: 1px 0 2px;
  color: #111c22;
  line-height: 1.12;
}
.sub {
  font-size: 8.6pt;
  color: #48565d;
  margin: 0;
}
.tot-badge {
  background: #004990;
  color: #ffffff;
  border-radius: 6px;
  padding: 5px 10px;
  text-align: right;
  white-space: nowrap;
}
.tot-badge .big {
  font-size: 13pt;
  font-weight: 800;
  line-height: 1.1;
}
.tot-badge .sm {
  font-size: 8.1pt;
  opacity: .92;
}
.how {
  background: #f2f6fa;
  border: 1px solid #bfd3e6;
  border-left: 4px solid #004990;
  border-radius: 5px;
  padding: 4px 8px;
  font-size: 8.5pt;
  line-height: 1.2;
  margin-bottom: 5px;
}
table.tk {
  width: 100%;
  border-collapse: collapse;
  border: 1px solid #c7d1d6;
}
table.tk th, table.tk td {
  padding: 2px 4.5px;
  text-align: left;
  vertical-align: middle;
  border-bottom: 1px solid #d7dfe2;
  font-size: 8.3pt;
  line-height: 1.15;
}
table.tk th {
  background: #eef2f4;
  color: #26363e;
  font-weight: 700;
  font-size: 8.2pt;
}
tr.grp-row td {
  color: #ffffff;
  font-size: 8.5pt;
  font-weight: 700;
  padding: 2.5px 6px;
  border-bottom: 1px solid #183a52;
}
tr.grp-row.pvc td { background: #7c4706; }
tr.grp-row.crn td { background: #1e4b68; }
tr.grp-row.s4s td { background: #1f5f46; }
tr.grp-row.acc td { background: #3b464c; }
td.ph {
  width: 46px;
  padding: 2px 3px !important;
}
.thumb {
  width: 40px;
  height: 36px;
  border: 1px solid #cfd8dc;
  border-radius: 3px;
  background: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5px;
}
.thumb img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
}
.sku {
  font-size: 10.4pt;
  font-weight: 800;
  color: #004990;
  white-space: nowrap;
}
.mdl {
  font-size: 8pt;
  color: #4c5a61;
  font-weight: 600;
}
.pname {
  font-weight: 700;
  color: #142026;
}
.alt {
  font-size: 8pt;
  color: #536168;
}
.qty-col {
  width: 82px;
  text-align: right !important;
  white-space: nowrap;
}
.qty-big {
  font-size: 10pt;
  font-weight: 800;
  color: #111c22;
}
.net {
  font-size: 7.9pt;
  color: #526067;
}
.quote-col {
  width: 112px;
  font-size: 8pt !important;
  white-space: nowrap;
}
.wbox {
  display: inline-block;
  width: 30px;
  height: 11px;
  border-bottom: 1.1px solid #222;
}
.ftr {
  border-top: 1.2px solid #c7d1d6;
  padding-top: 5px;
  display: flex;
  justify-content: space-between;
  font-size: 8.4pt;
  color: #4c5a61;
}
@media screen {
  body { background: #7d8386; }
  .sheet { margin: 14px auto; box-shadow: 0 1px 8px rgba(0,0,0,.45); }
}
"""


def row_html(photo_key: str, role: str, item_no: str, model_no: str, desc: str,
             alt_line: str, qty_str: str, net_str: str) -> str:
    uri = PHOTOS[photo_key]['data_uri']
    return (
        '<tr>'
        f'<td class="ph"><div class="thumb"><img src="{uri}" alt="{esc(role)}"></div></td>'
        f'<td style="width:116px"><strong>{esc(role)}</strong></td>'
        f'<td style="width:118px"><div class="sku">Item #{esc(item_no)}</div>'
        f'<div class="mdl">Model {esc(model_no)}</div></td>'
        f'<td><div class="pname">{esc(desc)}</div>'
        f'<div class="alt">{esc(alt_line)}</div></td>'
        f'<td class="qty-col"><div class="qty-big">{esc(qty_str)}</div>'
        f'<div class="net">{esc(net_str)}</div></td>'
        '<td class="quote-col">Shelf <span class="wbox"></span><br>Order <span class="wbox"></span></td>'
        '</tr>'
    )


def build_html() -> str:
    part1_rows = ''.join([
        row_html(
            'primed_basecap_cove_bead',
            '1A. Under-Cap Base Cap',
            '209629', '02450',
            'Royal Building Products 11/16" × 1-1/8" × 8-ft Colonial White PVC Base Cap',
            'Flush under 1×2 cap lip · Pine alt: Reliabilt 8167 (3/4"×1-1/16"×8-ft)',
            '3 × 8-ft', '15 ft 3 in net',
        ),
        row_html(
            'ornate_edwardian_cove_boxes',
            '1B. Box Cove-Bead Trim',
            '999424', '5073276',
            'Royal Building Products 5/16" × 3/4" × 8-ft Sculpted White PVC Cove-Bead',
            'Snips at 45° inside 6 boxes (24 pcs) · PVC cove alt: Item #1125349',
            '8 × 8-ft', '48 ft 6 in net',
        ),
    ])

    part2_rows = row_html(
        'primed_mdf_4in_crown',
        '2. Ceiling Crown (6 Walls)',
        '443055', '02435',
        'Royal Building Products 9/16" × 3-5/8" × 12-ft White Cellular PVC Crown',
        'Light 1-person hang, steam-proof · Alts: #165767 (12-ft MDF) or #229867 (4×16-ft pine)',
        '6 × 12-ft', '45 ft 6 in net',
    )

    part3_rows = ''.join([
        row_html(
            'finished_board_and_batten',
            '3A. 9-1/4" Floor Baseboard',
            '6841438', 'FJPMD1X10 8',
            'Reliabilt 1-in × 10-in × 8-ft (3/4" × 9-1/4") Primed S4S Pine Board',
            'Stock 9-1/4" width skips ripping & resists mop water · Alts: #2280064 or #333370',
            '3 × 8-ft', '18 ft 10 in net',
        ),
        row_html(
            'primed_mdf_s4s_board',
            '3B. Vertical 1×3 Battens',
            '5949', 'MDFP1X3OU08',
            'Reliabilt 1-in × 3-in × 8-ft (2-1/2" wide) Primed S4S MDF Board',
            'Eight 22-1/2" battens + 1 spare stick · Primed pine S4S alt: Item #1320683',
            '3 × 8-ft', '15 ft 0 in net',
        ),
        row_html(
            'primed_mdf_s4s_board',
            '3C. 1×4 Top Rail + Corner',
            '6093', 'MDFP1X4OU08',
            'Reliabilt 1-in × 4-in × 8-ft (3-1/2" wide) Primed S4S MDF Board',
            'North + Nook + Step rails + Nook corner batten · Primed pine alt: Item #333346',
            '3 × 8-ft', '17 ft 0 in net',
        ),
        row_html(
            'primed_mdf_s4s_board',
            '3D. 1×2 Flat Ledge Cap',
            '5733', 'L5262128',
            'Reliabilt 1-in × 2-in × 8-ft (1-1/2" wide) Primed S4S MDF Board',
            'Flush w/ 36" counter · Alts: Item #240599 (MDF) or primed pine Item #811231',
            '3 × 8-ft', '15 ft 3 in net',
        ),
    ])

    acc_rows = (
        '<tr>'
        '<td colspan="2"><strong>4A. 45° Miter Snips</strong></td>'
        '<td><div class="sku">Item #5300902</div><div class="mdl">Model 54361</div></td>'
        '<td><div class="pname">Kobalt Stainless Steel Miter Snips (built-in 45° to 90° anvil stops)</div>'
        '<div class="alt">Snips #209629 &amp; #999424 white PVC right at the wall · Store alt: Craftsman Item #2496263</div></td>'
        '<td class="qty-col"><div class="qty-big">1 tool</div><div class="net">If needed</div></td>'
        '<td class="quote-col">Shelf <span class="wbox"></span><br>Order <span class="wbox"></span></td>'
        '</tr>'
        '<tr>'
        '<td colspan="2"><strong>4B. Elastomeric Caulk</strong></td>'
        '<td><div class="sku">Item #553856</div><div class="mdl">Model 18300</div></td>'
        '<td><div class="pname">DAP Dynaflex 230 White Paintable Elastomeric Sealant (10-oz cartridge)</div>'
        '<div class="alt">For baseboard-to-floor mop joint, 1/8" stone-counter joint, and PVC cove-bead seams</div></td>'
        '<td class="qty-col"><div class="qty-big">2 tubes</div><div class="net">10-oz white</div></td>'
        '<td class="quote-col">Shelf <span class="wbox"></span><br>Order <span class="wbox"></span></td>'
        '</tr>'
        '<tr>'
        '<td colspan="2"><strong>4C. Nails Check</strong></td>'
        '<td><div class="sku">#140461 · #9287128</div><div class="mdl">#126079 / #9330880</div></td>'
        '<td><div class="pname">18-ga 2" brads (#140461) · 23-ga 1-1/4" pins (#9287128 / #688852) · 2-1/2" finish nails</div>'
        '<div class="alt">Check Dec 16 whole-unit nail boxes first; match 2-1/2" nails to 16-ga (#126079) or 15-ga (#9330880)</div></td>'
        '<td class="qty-col"><div class="qty-big">Check stock</div><div class="net">1 box if short</div></td>'
        '<td class="quote-col">Shelf <span class="wbox"></span><br>Order <span class="wbox"></span></td>'
        '</tr>'
    )

    thead = (
        '<thead><tr>'
        '<th>Photo</th><th>Kitchen Role</th><th>Lowe’s Item &amp; Model</th>'
        '<th>Exact Product Description &amp; Store Alternates</th>'
        '<th style="text-align:right">Order Qty</th><th>Pro Desk</th>'
        '</tr></thead>'
    )

    def grp(cls: str, left: str, right: str) -> str:
        return (
            f'<tr class="grp-row {cls}"><td colspan="4">{esc(left)}</td>'
            f'<td colspan="2" style="text-align:right">{esc(right)}</td></tr>'
        )

    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<title>Unit 4 Kitchen Wainscot &amp; Crown — SF Lowe’s #3095 Bulk Quote &amp; Store Takeoff Sheet</title>\n'
        f'<style>{CSS}</style>\n</head>\n<body>\n'
        '<section class="sheet" data-sid="Takeoff 1">\n'
        '<div>\n'
        '<div class="hdr">'
        '<div>'
        '<div class="hdr-kicker">1231 11th Ave, Unit 4 · SF Lowe’s #3095 (491 Bayshore Blvd, San Francisco, CA 94124)</div>'
        '<h1>Kitchen Wainscot &amp; Ceiling Crown — Lowe’s Bulk Quote Takeoff</h1>'
        '<p class="sub">3-Part Easy-Install Kitchen Package: Snip-Fit White Cellular PVC Ornate Trim + 12-ft White PVC Crown + Stock Flat S4S Boards</p>'
        '</div>'
        '<div class="tot-badge"><div class="big">29 Sticks Total</div><div class="sm">6 × 12-ft + 23 × 8-ft</div></div>'
        '</div>\n'
        '<div class="how"><strong>Pro Desk &amp; Bulk Quote Instructions:</strong> Key each primary <strong>Lowe’s Item #</strong> below into the Pro quote (pulling shelf stock first and ordering any balance for pickup). If a primary SKU is short at Store #3095, substitute the listed 1-for-1 alternate in the same row without mixing two profiles on the same wall.</div>\n'
        f'<table class="tk">{thead}<tbody>'
        + grp('pvc', 'Part 1 · Ornate Edwardian Detail Trim — Waterproof White Cellular PVC (Snip w/ 45° Miter Snips)', '11 × 8-ft Sticks')
        + part1_rows
        + grp('crn', 'Part 2 · Lightweight Waterproof Ceiling Crown Moulding — White Cellular PVC (All 6 Kitchen Walls)', '6 × 12-ft Sticks')
        + part2_rows
        + grp('s4s', 'Part 3 · Off-the-Shelf Square-Edge Flat Structural Boards (Stock 9-1/4" Pine Base + Primed MDF S4S)', '12 × 8-ft Sticks')
        + part3_rows
        + grp('acc', 'Part 4 · Handheld 45° PVC Miter Snips, Elastomeric Trim Caulk & Fastener Check', 'Tools & Supplies')
        + acc_rows
        + '</tbody></table>\n'
        '</div>\n'
        '<div class="ftr">'
        '<span>Unit 4 Kitchen Trim Only (excludes Living, Dining, Bedroom, Hallway &amp; Bathroom packages) · Waste &amp; spare sticks included</span>'
        '<span>Page 1 of 1 · Print at 100% Letter</span>'
        '</div>\n'
        '</section>\n</body>\n</html>\n'
    )


DOM_CHECK_JS = r"""
() => {
  const s = document.querySelector('.sheet');
  const f = [];
  if (s.scrollHeight > s.clientHeight + 2) {
    f.push('vertical overflow: ' + s.scrollHeight + ' > ' + s.clientHeight);
  }
  if (s.scrollWidth > s.clientWidth + 2) {
    f.push('horizontal overflow: ' + s.scrollWidth + ' > ' + s.clientWidth);
  }
  s.querySelectorAll('img').forEach((im, ii) => {
    if (!im.complete || im.naturalWidth === 0) f.push('img ' + ii + ' decode fail');
    if (getComputedStyle(im).objectFit !== 'contain') f.push('img ' + ii + ' not contain');
  });
  return {scrollHeight: s.scrollHeight, clientHeight: s.clientHeight, findings: f};
}
"""


def build_pdf(html_path: pathlib.Path) -> pathlib.Path:
    pdf = html_path.with_suffix('.pdf')
    with tempfile.TemporaryDirectory(prefix='kw_lto_') as td:
        subprocess.run([CHROME, '--headless', '--no-pdf-header-footer', f'--user-data-dir={td}',
                        f'--print-to-pdf={pdf}', html_path.resolve().as_uri()],
                       check=True, capture_output=True, timeout=120)
    pages = len(re.findall(rb'/Type\s*/Page(?![A-Za-z])', pdf.read_bytes()))
    print(f"Wrote {pdf} ({pages} pages)")
    if pages != 1:
        raise SystemExit(f"Expected 1 printed PDF page, got {pages}")
    return pdf


def run_checks(html_path: pathlib.Path) -> int:
    run = ('document.fonts.ready.then(() => { const r = (' + DOM_CHECK_JS + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    text = html_path.read_text(encoding='utf-8')
    if '$' in text:
        print("FAIL: $ character found in takeoff HTML")
        return 1
    with tempfile.TemporaryDirectory(prefix='kw_ltc_') as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text.replace('</body>', f'<script>{run}</script></body>', 1), encoding='utf-8')
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                              f'--user-data-dir={td}/profile', '--window-size=1024,1200', '--virtual-time-budget=5000',
                              '--dump-dom', tmp.as_uri()], check=True, capture_output=True, text=True, timeout=120).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    rep = json.loads(htmllib.unescape(m.group(1)))
    print(f"{STEM}: scrollHeight={rep['scrollHeight']}/{rep['clientHeight']}px · findings={len(rep['findings'])}")
    for x in rep['findings']:
        print("  FAIL:", x)
    return len(rep['findings'])


def main() -> int:
    html_str = build_html()
    HTML_OUT.write_text(html_str, encoding='utf-8')
    print(f"Wrote {HTML_OUT} ({len(html_str)} bytes)")
    build_pdf(HTML_OUT)
    bad = run_checks(HTML_OUT)
    print("LOWES TAKEOFF AUDIT:", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
