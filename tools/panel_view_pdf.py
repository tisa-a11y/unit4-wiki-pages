#!/usr/bin/env python3
"""Rebuild the electrical PDFs from their HTML sources. Needs only Python 3 and Google Chrome.

    python3 tools/panel_view_pdf.py            rebuild every PDF listed in TARGETS, in place
    python3 tools/panel_view_pdf.py --count    print the page count of each PDF on disk, change nothing
    python3 tools/panel_view_pdf.py --out DIR  write the PDFs into DIR instead (to compare before replacing)

Each HTML is the source; the PDF is derived. Each HTML is self-contained (drawings are inline SVG, no file is loaded
from anywhere else), so the same result comes from opening the HTML in Chrome, Print, Save as PDF, with
"Headers and footers" off and "Background graphics" on. Paper size and margins are set inside each HTML (@page).

The same thing by hand, for one file:
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer \
        --print-to-pdf=OUT.pdf documents/electrical/FILE.html
"""
import os, re, shutil, subprocess, sys, tempfile, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME_CANDIDATES = [
    os.environ.get('CHROME', ''),
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser',
]
# HTML source -> every place its PDF is kept, and the number of pages it must have.
TARGETS = []
for lang in ('EN', 'ES'):
    TARGETS += [
        (f'documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{lang}.html',
         [f'wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_{lang}.pdf'], 16),
        (f'documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{lang}.html',
         [f'wiki-pdfs/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{lang}.pdf',
          f'documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{lang}.pdf'], 7),
        (f'documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{lang}.html',
         [f'wiki-pdfs/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{lang}.pdf',
          f'documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_{lang}.pdf'], 5),
    ]


def chrome():
    for c in CHROME_CANDIDATES:
        if c and (Path(c).exists() or shutil.which(c)):
            return c
    sys.exit('Google Chrome was not found. Set CHROME=/path/to/chrome, or print each HTML from a browser by hand.')


def pages(pdf):
    """Page count without any PDF library: count the page objects."""
    return len(re.findall(rb'/Type\s*/Page(?![s\w])', Path(pdf).read_bytes()))


def main(argv):
    if '--count' in argv:
        bad = 0
        for src, outs, want in TARGETS:
            for o in outs:
                p = ROOT / o
                n = pages(p) if p.exists() else 0
                bad += n != want
                print(f'{n:>3} pages (expected {want})  {hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.exists() else "missing":<12}  {o}')
        return 1 if bad else 0
    out_dir = Path(argv[argv.index('--out') + 1]).resolve() if '--out' in argv else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)
    exe, bad = chrome(), 0
    for src, outs, want in TARGETS:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / 'out.pdf'
            subprocess.run([exe, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--user-data-dir={td}/profile',
                            f'--print-to-pdf={tmp}', (ROOT / src).as_uri()],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
            n = pages(tmp)
            bad += n != want
            for o in ([str(out_dir / Path(outs[0]).name)] if out_dir else [str(ROOT / x) for x in outs]):
                shutil.copyfile(tmp, o)
                print(f'{n:>3} pages (expected {want})  {o}')
    if bad:
        print('PAGE COUNT WRONG: a sheet has grown past one page. Shorten the text on that sheet, then run this again.')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
