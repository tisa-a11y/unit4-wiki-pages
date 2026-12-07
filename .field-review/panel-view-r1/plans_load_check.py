"""Loads the two interactive plans over local HTTP and reports whether their plan data loaded and the panel schedule shows.
Run from the repo root:  python3 .field-review/panel-view-r1/plans_load_check.py"""
import json, re
from pathlib import Path
from threading import Thread
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
h = ThreadingHTTPServer(('127.0.0.1', 0), Quiet); Thread(target=h.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:' + str(h.server_port)
D = Path('.field-review/panel-view-r1'); out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    for plan in ('whole-unit-electrical', 'dining-subpanel'):
        for vp, tag in (({'width': 1280, 'height': 900}, 'desktop'), ({'width': 390, 'height': 844}, 'phone')):
            p = b.new_page(viewport=vp); errs = []; reqs = []; blocked = []
            # only this worktree is served: calls to the live plan API on other local ports are refused, so the plan falls back to the repo data file
            p.route('**/*', lambda r: r.continue_() if r.request.url.startswith(base) else (blocked.append(r.request.url.split('?')[0]), r.abort())[1])
            p.on('console', lambda m: errs.append(m.text[:200]) if m.type == 'error' else None)
            p.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:200]))
            p.on('response', lambda r: reqs.append((r.status, r.url.replace(base, ''))) if ('.json' in r.url or 'Master-Sheets' in r.url or '/api/' in r.url) else None)
            p.goto(f'{base}/plans/{plan}/index.html?standalone=1&lang=en')
            try: p.wait_for_function("(window.U4AcceptedInput||[]).some(x=>/master-data/.test(x.file||'')) || performance.getEntriesByType('resource').some(e=>/whole-unit-electrical-master-data\\.json/.test(e.name))", timeout=20000)   # the plan tries two local API ports first, then the repo data file
            except Exception as ex: errs.append('plan data not accepted within 20 s')
            p.wait_for_timeout(800)
            txt = p.evaluate('document.body.innerText')
            r = {'accepted_input': p.evaluate('(window.U4AcceptedInput||[]).slice(-1)'), 'errors': [e for e in errs if 'ERR_FAILED' not in e and 'ERR_CONNECTION_REFUSED' not in e], 'blocked_outside_calls': sorted(set(blocked)), 'data_requests': sorted(set(reqs)),
                 'count_sentence_seen': bool(re.search(r'16 circuits', txt)), 'old_count_seen': bool(re.search(r'1[457] (active )?circuits', txt)),
                 'stale_tokens': sorted(set(re.findall(r'SMOKE-LT|D004|\bC[01]\d\b|cable fished directly', txt))),
                 'has_dining_room_receptacles': 'Dining room receptacles' in txt, 'has_smoke_alarms_only': 'Smoke and CO alarms only' in txt}
            r['master_detail'] = p.evaluate("""()=>{const b=document.querySelector('.master-detail-body');
              return b?{spaces:b.querySelectorAll('[data-panel-space]').length,rows:b.querySelectorAll('tr[data-panel-row]').length,details:[...b.querySelectorAll('details.panel-directory>summary')].map(x=>x.textContent),steps:b.querySelectorAll('.pv-steps li').length,
                raceway:(b.querySelector('.pv-race')||{}).textContent||'', find:!!b.querySelector('.panel-find select')}:'no master-detail-body'}""")
            p.screenshot(path=str(D / f'plan-{plan}-{tag}.png')); out[f'{plan} {tag}'] = r; p.close()
    b.close()
h.shutdown(); print(json.dumps(out, indent=1))
