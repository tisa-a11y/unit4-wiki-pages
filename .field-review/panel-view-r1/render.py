"""Panel view phase 1 render: PDFs and PNG previews derived from the HTML masters.
Same print route as .field-review/branch-r5/render.py (Playwright + installed Chrome, 1152 px viewport, print media,
prefer_css_page_size, print_background). Run from the repo root:  python3 .field-review/panel-view-r1/render.py [fit|final]"""
import sys, json, hashlib, shutil
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
mode = sys.argv[1] if len(sys.argv) > 1 else 'fit'
D = Path('.field-review/panel-view-r1')
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
h = ThreadingHTTPServer(('127.0.0.1', 0), Quiet); Thread(target=h.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:' + str(h.server_port)
FIT = """els=>els.map((e,i)=>{const r=e.getBoundingClientRect();let over=[];e.querySelectorAll('td,th,li,p,h1,h2,footer,svg').forEach(c=>{const q=c.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom+0.6||q.right>r.right+0.6))over.push(c.tagName+':'+(c.textContent||'').trim().slice(0,30))});
return {i:i+1,id:e.id,fits:e.scrollHeight<=e.clientHeight+1&&over.length===0,sh:e.scrollHeight,ch:e.clientHeight,over:over.slice(0,4)}})"""
SMALL = """()=>{let m=99,t='';document.querySelectorAll('.pv-sheet svg text').forEach(x=>{const r=x.getBoundingClientRect();const f=parseFloat(x.getAttribute('font-size'))*(x.ownerSVGElement.getBoundingClientRect().width/x.ownerSVGElement.viewBox.baseVal.width);if(f<m){m=f;t=x.textContent}});return {min_svg_font_css_px:+m.toFixed(2),min_svg_font_pt:+(m*0.75).toFixed(2),text:t}}"""
FONTS = """els=>els.map((e,i)=>{let m=99,t='',n=0,tot=0;const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);while(w.nextNode()){const x=w.currentNode;const s=(x.textContent||'').trim();if(!s)continue;const p=x.parentElement;if(!p||p.closest('title,desc,style,script,defs'))continue;const r=p.getBoundingClientRect();if(!r.width||!r.height)continue;let f=parseFloat(getComputedStyle(p).fontSize);const sv=p.closest('svg');if(sv&&sv.viewBox&&sv.viewBox.baseVal&&sv.viewBox.baseVal.width){f=f*(sv.getBoundingClientRect().width/sv.viewBox.baseVal.width)}const pt=f*0.75;tot++;if(pt<7.95)n++;if(pt<m){m=pt;t=s.slice(0,40)}}return {i:i+1,id:e.id,min_pt:+m.toFixed(2),below_8pt:n,texts:tot,sample:t}})"""
DOCS = [('documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_%s.html', 'section.sheet', ['wiki-pdfs'], 'ALL'),
        ('documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_%s.html', 'section.sheet-page', ['wiki-pdfs', 'documents/electrical'], 'ALL'),
        ('documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_%s.html', 'section', ['wiki-pdfs', 'documents/kitchen'], [])]
NOID = {0: 'E-01', 1: 'E-02'}   # the first two master sheets carry no id
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    for tpl, sel, outs, shots in DOCS:
        for lang in ['EN', 'ES']:
            f = Path(tpl % lang)
            p = b.new_page(viewport={'width': 1152, 'height': 900}); p.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
            p.goto(base + '/' + str(f)); p.emulate_media(media='print')
            fit = p.locator(sel).evaluate_all(FIT)
            r = dict(sheets=len(fit), not_fit=[x for x in fit if not x['fits']], small=p.evaluate(SMALL), fonts=p.locator(sel).evaluate_all(FONTS))
            names = [x['id'] or NOID.get(k, f'sheet{k + 1:02d}') for k, x in enumerate(fit)] if shots == 'ALL' else []
            if mode == 'final':
                first = Path(outs[0]) / f.with_suffix('.pdf').name
                p.pdf(path=str(first), prefer_css_page_size=True, print_background=True)
                for o in outs[1:]: shutil.copyfile(first, Path(o) / first.name)
                r['pdf'] = [str(Path(o) / first.name) for o in outs]; r['pdf_sha256'] = hashlib.sha256(first.read_bytes()).hexdigest()
                p.close()
                p = b.new_page(viewport={'width': 1152, 'height': 900}, device_scale_factor=2); p.route('**/*', lambda r_: r_.continue_() if r_.request.url.startswith(base) else r_.abort())
                p.goto(base + '/' + str(f)); r['png'] = {}
                for k, sid in enumerate(names):
                    path = D / f'{sid}-{lang}.png'; p.locator(sel).nth(k).screenshot(path=str(path)); r['png'][sid] = str(path)
                first_panel = [n for n in names if n in ('E-02A', 'DS-01')]
                if first_panel and lang == 'EN':   # phone view of the first panel sheet
                    ph = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); ph.route('**/*', lambda r_: r_.continue_() if r_.request.url.startswith(base) else r_.abort())
                    ph.goto(base + '/' + str(f)); path = D / f'{first_panel[0]}-{lang}-phone.png'; ph.locator(f'#{first_panel[0]}').screenshot(path=str(path)); ph.screenshot(path=str(D / f'{first_panel[0]}-{lang}-phone-first-screen.png')); r['png'][first_panel[0] + '-phone'] = str(path)
                    r['phone'] = ph.evaluate(SMALL); ph.close()
            p.close(); res[f.name] = r
    b.close()
h.shutdown(); (D / f'render-{mode}.json').write_text(json.dumps(res, indent=1, ensure_ascii=False) + '\n')
for k, r in res.items():
    print(k[:44], 'sheets', r['sheets'], 'not_fit', [(x['i'], x['id'], x['sh'], x['ch'], x['over']) for x in r['not_fit']], r['small'])
    print('   fonts below 8 pt:', [(x['i'], x['id'], x['min_pt'], x['below_8pt'], x['texts']) for x in r['fonts'] if x['below_8pt']])
    if mode == 'final': print('  pdf', r['pdf_sha256'][:16], r['pdf'], 'phone', r.get('phone'))
