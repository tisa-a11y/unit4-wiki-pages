#!/usr/bin/env python3
"""Checks on the built sheet sets (the static sheets HTML and its PDF). Prints findings; exit 1 if any check fails.

    python3 -B src/tools/check_sheet_sets.py [--json out.json]
"""
import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / 'trim-update' if (ROOT / 'trim-update').is_dir() else ROOT
EN_SETS = [('living-room', 'Unit4-Living-Room-Trim-Plan-Sheets_R3_EN'),
           ('dining-room', 'Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN'),
           ('bedroom', 'Unit4-Bedroom-Trim-Plan-Sheets_R4_EN'),
           ('hallway', 'Unit4-Hallway-Trim-Plan-Sheets_R5_EN')]
ES_SETS = [('living-room', 'Unit4-Living-Room-Trim-Plan-Sheets_R3_ES'),
           ('dining-room', 'Unit4-Dining-Room-Trim-Plan-Sheets_R3_ES'),
           ('bedroom', 'Unit4-Bedroom-Trim-Plan-Sheets_R4_ES'),
           ('hallway', 'Unit4-Hallway-Trim-Plan-Sheets_R5_ES')]
SETS = EN_SETS + ([pair for pair in ES_SETS if (OUT / pair[0] / f'{pair[1]}.html').exists()]
                  if '--require-es' not in sys.argv else ES_SETS)
BANNED = [r'\$\s?\d', r'\bhutch', r'French window', r'empty conduit', r'\bENT\b', r'endorsed', r'\bJohn\b', r'\bErvin\b', r'\bTisa\b', r'Tisa’s', r"Tisa's", r'Todoist',
          r'\bD0[1-4]\b', r'\bL0[1-4]\b', r'wire-free', r'no wire before', r'new feed', r'reused circuit', r'magicplan\.app', r'drive\.google',
          r'\bRUL-[A-Za-z0-9_-]*', r'\bIMG_\d+', r'\b[\w-]+\.(?:json|py|md|html|pdf)\b', r'\b\d+\.\d+\b', r'\bHX-[A-Z0-9]+\b',
          r'57 pages', r'Letter landscape', r'OWNER DEC\b', r'SITE FIT', r'SW\?', r'\bTBD\b', r'R2 model', r'SPEC F1', r'sym\.-?net', r'\bOPEN W\b',
          r'179-3/4', r'179\.75', r'bite-?size', r'DIY\s+(?:guide|teaching)', r'true scale', r'\b1:1\b', r'Magicplan', r'Earlier study',
          r'\badhesive\b', r'\bglued\b', r'\bglue\b', r'WM164', r'circuit\s*#?10\b', r'circuit\s*#?17\b', r'Bath\s*#?13\b']
SRC_BANNED = [r'\bTisa\b', r'TISA_', r'179-3/4', r'179\.75']

JS = r'''
() => {
  const out = [];
  const R = (el) => el.getBoundingClientRect();
  const inside = (r, b, t = 0.8) => r.left >= b.left - t && r.top >= b.top - t && r.right <= b.right + t && r.bottom <= b.bottom + t;
  document.querySelectorAll('.sheet').forEach((sheet, i) => {
    const sid = sheet.dataset.sid, sr = R(sheet), f = [];
    const body = sheet.querySelector('.body');
    const conts = body.classList.contains('elev') ? [body.querySelector('.side'), body.querySelector('.elevfig')] : [body];
    for (const c of conts) for (const b of c.children) if (!inside(R(b), R(c))) f.push('fit: block outside its area: ' + (b.id || b.tagName));
    sheet.querySelectorAll('.box, .card, .src').forEach(bx => {
      if (bx.scrollWidth > bx.clientWidth + 1) f.push('fit: horizontal box overflow in ' + (bx.className || bx.tagName) + ': "' + bx.textContent.trim().slice(0, 60) + '"');
      const br = R(bx);
      bx.querySelectorAll('.row, .note, p, li, code').forEach(ch => {
        const cr = R(ch);
        if (cr.width > 0 && (cr.right > br.right + 1.2 || cr.left < br.left - 1.2))
          f.push('fit: text runs outside box border (' + bx.className + '): "' + ch.textContent.trim().slice(0, 50) + '"');
      });
    });
    const tb = sheet.querySelector('.tb');
    if (!inside(R(tb), sr)) f.push('fit: title block outside the sheet');
    for (const sel of ['.tb-title', '.tb-hold', '.tb-sid'])
      { const e = tb.querySelector(sel); if (e && e.scrollWidth > e.clientWidth + 1) f.push('fit: title block text cut short: ' + sel + ' "' + e.textContent.slice(0, 60) + '"'); }
    for (const cell of tb.children) if (cell.scrollHeight > cell.clientHeight + 1) f.push('fit: title block cell too tall: ' + cell.className);
    let minHtml = 99;
    const walker = document.createTreeWalker(sheet, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const n = walker.currentNode; if (!n.textContent.trim()) continue;
      const pe = n.parentElement; if (pe.closest('svg')) continue;
      const fs = parseFloat(getComputedStyle(pe).fontSize); minHtml = Math.min(minHtml, fs);
      if (fs < 10.66) f.push('lettering: HTML text ' + fs.toFixed(2) + 'px: "' + n.textContent.trim().slice(0, 40) + '"');
    }
    let minSvg = 99, nText = 0;
    sheet.querySelectorAll('svg').forEach(svg => {
      const vb = svg.viewBox.baseVal, r = R(svg); if (!vb || !vb.width) return;
      const k = r.width / vb.width;
      if (!inside(r, sr)) f.push('fit: drawing outside the sheet: ' + svg.id);
      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({t, r: R(t), s: t.textContent, fs: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k}));
      nText += texts.length;
      for (const a of texts) {
        if (!a.s.trim()) continue;
        minSvg = Math.min(minSvg, a.fs);
        if (a.fs < 10.66) f.push('lettering: drawing label ' + a.fs.toFixed(2) + 'px in ' + svg.id + ': "' + a.s.slice(0, 40) + '"');
        if (!inside(a.r, r, 1.5)) f.push('overlap: label runs off its drawing in ' + svg.id + ': "' + a.s.slice(0, 50) + '"');
      }
      for (let x = 0; x < texts.length; x++) for (let y = x + 1; y < texts.length; y++) {
        const a = texts[x], b = texts[y];
        if (!a.s.trim() || !b.s.trim()) continue;
        if (a.s === b.s && Math.abs(a.r.left - b.r.left) < 0.6 && Math.abs(a.r.top - b.r.top) < 0.6) continue;
        const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
        if (w > 2.5 && h > 5.5) f.push('overlap: labels overlap in ' + svg.id + ': "' + a.s.slice(0, 34) + '" / "' + b.s.slice(0, 34) + '" (' + w.toFixed(0) + '×' + h.toFixed(0) + ')');
      }
      const inners = Array.from(svg.querySelectorAll('rect[data-frame-inner]')).map(el => ({id: el.getAttribute('data-frame-inner'), r: R(el)}));
      for (const fr of inners) {
        for (const a of texts) {
          if (!a.s.trim()) continue;
          const cx = (a.r.left + a.r.right) / 2, cy = (a.r.top + a.r.bottom) / 2;
          if (cx > fr.r.left + 1 && cx < fr.r.right - 1 && cy > fr.r.top + 1 && cy < fr.r.bottom - 1) {
            if (!inside(a.r, fr.r, 1.2))
              f.push('frame-fit: label "' + a.s.slice(0, 36) + '" runs past inner border of frame ' + fr.id + ' in ' + svg.id);
          }
        }
      }
    });
    if (sheet.querySelector('img, a[href], script, iframe, object, embed')) f.push('content: picture, link or script present');
    out.push({page: i + 1, sid, title: sheet.dataset.title, minHtml: +minHtml.toFixed(2), minSvg: minSvg === 99 ? null : +minSvg.toFixed(2), labels: nText, findings: f});
  });
  return out;
}
'''


CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))


def pdf_pages(path):
    """Page count and the size of each page in points."""
    data = path.read_bytes()
    pages = len(re.findall(rb'/Type\s*/Page(?![A-Za-z])', data))
    sizes = sorted({(m.group(1).decode(), m.group(2).decode()) for m in re.finditer(rb'/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]', data)})
    return pages, sizes


def _selenium_eval(html_path):
    """Fast headless Chrome DOM evaluation via Selenium WebDriver when available (never hangs in offline Linux containers)."""
    from selenium import webdriver
    from selenium.webdriver.chrome import options as chrome_options
    from selenium.webdriver.chrome import service as chrome_service

    with tempfile.TemporaryDirectory(prefix='trim_chk_') as td:
        xdg_cfg = os.path.join(td, '.config')
        xdg_cache = os.path.join(td, '.cache')
        os.makedirs(os.path.join(xdg_cfg, 'chromium', 'Crash Reports'), exist_ok=True)
        os.makedirs(xdg_cache, exist_ok=True)
        env = {**os.environ, 'HOME': td, 'XDG_CONFIG_HOME': xdg_cfg, 'XDG_CACHE_HOME': xdg_cache, 'CHROME_CONFIG_HOME': xdg_cfg}
        opts = chrome_options.Options()
        for flag in ('--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu',
                     '--disable-software-rasterizer', '--disable-extensions', '--no-first-run',
                     '--no-default-browser-check', '--disable-crash-reporter', '--allow-file-access-from-files',
                     '--window-size=1200,900', f'--user-data-dir={td}', f'--crash-dumps-dir={td}'):
            opts.add_argument(flag)
        drv = webdriver.Chrome(options=opts, service=chrome_service.Service(env=env))
        try:
            drv.get(html_path.resolve().as_uri())
            drv.execute_async_script('const cb = arguments[arguments.length - 1]; document.fonts.ready.then(() => cb(true));')
            return drv.execute_script(f'return ({JS})();')
        finally:
            try:
                drv.quit()
            except Exception:
                pass


def in_chrome(html_path):
    """Run the checks inside headless Chrome; prefers WebDriver if installed, else CLI --dump-dom."""
    try:
        import selenium  # noqa: F401
        return _selenium_eval(html_path)
    except ImportError:
        pass
    if not CHROME:
        raise SystemExit('Google Chrome was not found. Set CHROME=/path/to/chrome.')
    run = ('document.fonts.ready.then(() => { const r = (' + JS + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    text = html_path.read_text().replace('</body></html>', f'<script>{run}</script></body></html>')
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text)
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                              f'--user-data-dir={td}/profile', '--window-size=1200,900', '--virtual-time-budget=8000',
                              '--dump-dom', tmp.as_uri()],
                             check=True, capture_output=True, text=True, timeout=240).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f'Chrome returned no check report for {html_path.name}')
    return json.loads(htmllib.unescape(m.group(1)))


def main():
    report, bad = [], 0
    for folder, stem in SETS:
        html = OUT / folder / f'{stem}.html'
        pdf = html.with_suffix('.pdf')
        text = html.read_text()
        sheets = in_chrome(html)
        static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in text]
        plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
        words = sorted({m.group(0) for pat in BANNED for m in re.finditer(pat, plain, flags=re.I if pat.startswith(r'\badhesive|\bglue') or 'diy' in pat.lower() or 'bite' in pat.lower() else 0)})
        pages, size = (None, None)
        if pdf.exists():
            pages, sizes = pdf_pages(pdf)
            size = sizes[0] if len(sizes) == 1 else tuple(sizes)
        fnd = [(s_['sid'], x) for s_ in sheets for x in s_['findings']]
        setbad = len(fnd) + len(words) + len(static) + (0 if pages in (None, len(sheets)) else 1) + (0 if size in (None, ('792', '612')) else 1)
        bad += setbad
        print(f"{stem}: {len(sheets)} sheets · PDF pages {pages} · page size {size} pt · smallest HTML text "
              f"{min(s_['minHtml'] for s_ in sheets)} px · smallest drawing label {min(s_['minSvg'] for s_ in sheets if s_['minSvg'])} px · "
              f"{sum(s_['labels'] for s_ in sheets)} drawing labels · outside files or script {static or 'none'} · banned words {words or 'none'} · findings {len(fnd)}")
        for sid, x in fnd:
            print(f'   {sid}: {x}')
        report.append(dict(set=stem, sheets=sheets, pdf_pages=pages, pdf_page_size_pt=size, banned_words=words, outside=static))
    src_hits = []
    for pyf in sorted((ROOT / 'src').glob('*.py')):
        py_txt = pyf.read_text()
        for pat in SRC_BANNED:
            for m in re.finditer(pat, py_txt):
                src_hits.append(f'{pyf.name}:{m.group(0)}')
    if src_hits:
        bad += len(src_hits)
        print('SOURCE HYGIENE FAIL:', src_hits)
    type3_hits = []
    for pdf_f in sorted(OUT.glob('*/*_E[NS].pdf')):
        t3_n = len(re.findall(rb'/Subtype\s*/Type3\b', pdf_f.read_bytes()))
        if t3_n:
            type3_hits.append(f'{pdf_f.name}:Type3={t3_n}')
    if type3_hits:
        bad += len(type3_hits)
        print('PDF TYPE3 FONT FAIL (causes blobby PDF.js glyphs):', type3_hits)
    if '--json' in sys.argv:
        pathlib.Path(sys.argv[sys.argv.index('--json') + 1]).write_text(json.dumps(report, indent=1))
    print('CHECKS', 'PASS' if bad == 0 else f'FAIL ({bad})')
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
