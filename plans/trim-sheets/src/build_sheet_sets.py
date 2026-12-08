#!/usr/bin/env python3
"""Paged sheet sets for the Unit 4 trim plans: the owner's review copy.

Letter landscape, one sheet per page, a title block on every sheet, every elevation at 1/2 in. = 1 ft,
lettering 8 pt or more, no pictures. The drawings come from the data and drawing code in this folder
(src/data/*.json, trimdraw.py, details.py, build_trim_update.py), drawn in sheet mode.

    python3 -B src/build_sheet_sets.py            # the three sheets HTML files. Plain Python, nothing to install.
    python3 -B src/build_sheet_sets.py --pdf      # the same, then print each to PDF with Google Chrome
    python3 -B src/build_sheet_sets.py --refit    # first let Chrome re-decide which block goes on which sheet

Each sheets HTML file is static: no script, no outside file, every drawing inline. It is the exact input of its PDF.
Which block sits on which sheet is kept in src/data/sheet-layout.json. --refit rewrites that file by trying each block
in Chrome and keeping it on a sheet only if it fits there; without --refit the stored layout is used as it is.
"""
import hashlib
import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

import trimdraw as T  # noqa: E402

COLW = 496                      # one of two columns on a sheet, CSS px
BODY_W, BODY_H = 1008, 702      # drawing area of a sheet, CSS px (1 px = 1/96 in.)
# figures a little wider than one column are shown slightly smaller; their lettering floor rises to keep 8 pt on paper
SHOW = {'bed-legend': 0.94, 'ld-legend': 0.94, 'hall-legend': 0.94, 'bed-outlet': 0.91}
T.PRINT = dict(scale=4.0, min_font=10.67, scale_label='1/2 in. = 1 ft', show=SHOW)

import pagekit  # noqa: E402
import build_trim_update as B  # noqa: E402
from pagekit import ev  # noqa: E402
from trimdraw import C, inch  # noqa: E402

DRAFT = '7 Dec 2026'
ADDRESS = '1231 11th Ave, Unit 4'
FACE_WORD = {'N': 'NORTH', 'S': 'SOUTH', 'E': 'EAST', 'W': 'WEST'}
CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))
WARN = []      # things an editor should look at; printed at the end of every run
LAYOUT_FILE = SRC / 'data' / 'sheet-layout.json'
# The sheets are written to one folder per room, beside src/. (The author's own working folder keeps them one level down, in trim-update/.)
OUT = ROOT / 'trim-update' if (ROOT / 'trim-update').is_dir() else ROOT

# ------------------------------------------------------------------------------------------------------------------
# 1. Draw every figure once, in sheet mode, through the page functions (nothing is written to disk by them here)
# ------------------------------------------------------------------------------------------------------------------
CAP, PAGES = {}, {}
_fig = pagekit.fig


def _capture(svg, caption, fid, *a, **k):
    CAP[fid] = (svg, caption)
    return _fig(svg, caption, fid, *a, **k)


B.fig = _capture
B.write_page = lambda dst, html: PAGES.__setitem__(pathlib.Path(str(dst)).name, html) or (str(dst), len(html), 0)
B.bedroom_page()
B.living_dining_page()
B.hallway_page()
B.index_page()

LD, BED, HALL = B.load('living-dining.json'), B.load('bedroom.json'), B.load('hallway.json')
LDW = {w['id']: w for w in LD['walls']}
BEDW = {w['id']: w for w in BED['walls']}
HALLW = HALL['walls']
UNIT = B.UNIT


def disp(svg):
    m = re.search(r'style="width:([\d.]+)px;height:([\d.]+)px', svg)
    return float(m.group(1)), float(m.group(2))


def page_of(part):
    return next(v for k, v in PAGES.items() if part in k)


def section(part, sid):
    h = page_of(part)
    i = h.index(f'<section id="{sid}"')
    return re.sub(r'<svg.*?</svg>', '', h[i:h.index('</section>', i)], flags=re.S)


def rows_of(table_html):
    body = table_html.split('</thead>')[-1]
    return [re.findall(r'<td(?: data-label="([^"]*)")?[^>]*>(.*?)</td>', r, flags=re.S) for r in re.findall(r'<tr[^>]*>(.*?)</tr>', body, flags=re.S)]


# ------------------------------------------------------------------------------------------------------------------
# 2. Small drawings and text pieces used on every sheet
# ------------------------------------------------------------------------------------------------------------------
def mini_key(face=None, room=None):
    """Key plan for the title block: north up, the room tinted, the wall on this sheet in red with the direction of view."""
    k, x0, y0 = 7.6, -5.763, -2.26
    w, h = 13.263 * k + 20, 7.365 * k + 4
    PX = lambda x: 2 + (x - x0) * k
    PY = lambda y: 2 + (y - y0) * k
    pts = lambda poly: ' '.join(f'{PX(a):.1f},{PY(b):.1f}' for a, b in poly)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" '
         f'aria-label="Key plan, north up" style="display:block">',
         f'<polygon points="{pts(UNIT["floor_union"])}" fill="#f1f2ef" stroke="#6b7478" stroke-width="0.7"/>']
    rooms = [room] if isinstance(room, str) else (room or [])
    for r in rooms:
        o.append(f'<polygon points="{pts(UNIT["rooms"][r]["poly"])}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.7"/>')
    if face:
        f = UNIT['faces'][face]
        (ax, ay), (bx, by) = f['from'], f['to']
        if face == 'DW':        # this sheet draws the whole west wall, window end included
            ay = 5.098
        o.append(f'<line x1="{PX(ax):.1f}" y1="{PY(ay):.1f}" x2="{PX(bx):.1f}" y2="{PY(by):.1f}" stroke="#a8281c" stroke-width="3" stroke-linecap="round"/>')
        dx, dy = {'N': (0, -1), 'S': (0, 1), 'E': (1, 0), 'W': (-1, 0)}[f['facing']]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        tx, ty, hx, hy = mx - dx * 1.75, my - dy * 1.75, mx - dx * 0.42, my - dy * 0.42
        o.append(f'<line x1="{PX(tx):.1f}" y1="{PY(ty):.1f}" x2="{PX(hx):.1f}" y2="{PY(hy):.1f}" stroke="#a8281c" stroke-width="1.4"/>')
        px, py = -dy, dx
        tip = (PX(hx), PY(hy))
        b1 = (PX(hx - dx * 0.55 + px * 0.32), PY(hy - dy * 0.55 + py * 0.32))
        b2 = (PX(hx - dx * 0.55 - px * 0.32), PY(hy - dy * 0.55 - py * 0.32))
        o.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {b1[0]:.1f},{b1[1]:.1f} {b2[0]:.1f},{b2[1]:.1f}" fill="#a8281c"/>')
    nx = w - 9
    o.append(f'<line x1="{nx}" y1="{h - 8}" x2="{nx}" y2="20" stroke="#1d2326" stroke-width="1.1"/>'
             f'<polygon points="{nx},13 {nx - 3.5},21 {nx + 3.5},21" fill="#1d2326"/>'
             f'<text x="{nx}" y="10.5" font-size="10.67" font-weight="700" text-anchor="middle" fill="#1d2326" '
             f'font-family="{T.FONT}">N</text></svg>')
    return ''.join(o)


def note(text):
    return f'<div class="note">{B.evfmt(text)}</div>'


def open_line(text, where=''):
    w = f' <span class="where">{where}</span>' if where else ''
    return f'<div class="note">{ev("prop", "OPEN")} Recommended: {text} Not yet accepted.{w}</div>'


def locked_line(text, row):
    return f'<div class="note">{ev("lock", "LOCKED")} {text} <span class="row">[{row}]</span></div>'


def check_wall(plan_name, w):
    """Cheap checks on one wall's numbers after an edit. They only warn; the sheets are still written."""
    say = lambda t: WARN.append(f"{plan_name}, wall {w.get('id', '?')}: {t}")
    L = w.get('length', 0)
    for f in w.get('frames', []):
        if not (-0.01 <= f['x0'] < f['x1'] <= L + 0.01):
            say(f"frame {f['id']} runs from {f['x0']} to {f['x1']}, outside the wall (0 to {L})")
        if not f['y0'] < f['y1']:
            say(f"frame {f['id']} has its bottom ({f['y0']}) above its top ({f['y1']})")
    ce = w.get('chain_edges')
    if ce:
        if ce != sorted(ce) or abs(ce[0]) > 0.01 or abs(ce[-1] - L) > 0.01:
            say(f'"chain_edges" (the dimension row under the drawing) should rise from 0 to the wall length {L}; it is {ce[0]} to {ce[-1]}')
    if w.get('taped') and 'not a tape' in w.get('source_line', ''):
        say('it is marked "taped" but its "source_line" still says "not a tape"; rewrite that line')


class Plan:
    def __init__(self, code, name, rev, stem, folder, rooms, scale_note):
        self.code, self.name, self.rev, self.stem, self.folder, self.rooms = code, name, rev, stem, folder, rooms
        self.scale_note = scale_note
        self.blocks, self.specs = {}, []
        self.n_taped, self.n_walls = 0, 0

    def set_walls(self, walls):
        """The walls this set counts as taped or not. A wall is taped when its data has a non-empty "taped" text."""
        self.n_taped, self.n_walls = sum(1 for w in walls if w.get('taped')), len(walls)
        for w in walls:
            check_wall(self.name, w)

    def measured(self, what, all_scan):
        tail = all_scan if not self.n_taped else 'Each wall sheet says where its sizes come from.'
        return f'{what}: {self.n_taped} of {self.n_walls}. {tail}'

    def blk(self, inner, cls='txt'):
        bid = f'{self.code}-b{len(self.blocks) + 1}'
        self.blocks[bid] = f'<div class="blk {cls}" id="{bid}">{inner}</div>'
        return bid

    def brk(self, title):
        """Start a new sheet here; the new sheet takes this title."""
        bid = f'{self.code}-b{len(self.blocks) + 1}'
        self.blocks[bid] = f'<div class="blk brk" id="{bid}" data-title="{title}"></div>'
        return bid

    def h(self, text, sub=''):
        return self.blk(f'<h3>{text}</h3>' + (f'<p class="sub">{sub}</p>' if sub else ''), 'h')

    def fig(self, fid, caption=None):
        svg, cap = CAP[fid]
        w, _ = disp(svg)
        cap = cap if caption is None else caption
        return self.blk(f'<div class="figwrap" style="width:{w:.1f}px">{svg}</div><div class="cap">{cap}</div>',
                        'fig wide' if w > COLW else 'fig')

    def notes(self, items):
        return [self.blk(note(t), 'n') for t in items]

    def sheet(self, sid, title, blocks, elev=None, wall=None, face=None, hold='', scale=None, cont=None):
        self.specs.append(dict(id=sid, title=title, blocks=[b for b in blocks if b], elev=elev, cont=cont or [],
                               tb=self.title_block(wall, face, hold, scale),
                               tb_cont=self.title_block(wall, face, hold, 'Notes and details: sizes as written', bar=False)))

    def title_block(self, wall, face, hold, scale, bar=True):
        if wall:
            sub = (f"Facing {FACE_WORD[wall['facing']]} · {wall['left_dir']} on your left, {wall['right_dir']} on your right · "
                   f"widths from {wall['station0']}")
        else:
            sub = 'Each wall is drawn as you see it, standing in the room and facing it.'
        draw_bar, bar = bar, ''
        if wall and draw_bar:
            # a bar scale that is true at 100%: 4 CSS px per inch of wall, so one foot is 48 px
            bar = ('<svg xmlns="http://www.w3.org/2000/svg" width="118" height="20" viewBox="0 0 118 20" style="display:block;margin-top:1px">'
                   '<rect x="2" y="3" width="48" height="4" fill="#1d2326"/><rect x="50" y="3" width="48" height="4" fill="#fff" stroke="#1d2326" stroke-width="1"/>'
                   + ''.join(f'<line x1="{2 + 48 * i}" y1="1" x2="{2 + 48 * i}" y2="9" stroke="#1d2326" stroke-width="1"/>'
                             f'<text x="{2 + 48 * i}" y="19" font-size="10.67" text-anchor="{"start" if i == 0 else "middle"}" fill="#1d2326" '
                             f'font-family="{T.FONT}">{i}{" ft" if i == 2 else ""}</text>' for i in range(3)) + '</svg>')
        scale = scale or ('Scale 1/2 in. = 1 ft at 100%' if wall else 'Details: sizes as written')
        return (f'<div class="tb"><div class="tb-key">{mini_key(face, self.rooms)}</div>'
                f'<div class="tb-main"><div class="tb-proj">{ADDRESS} · {self.name}</div><div class="tb-title">§TITLE§</div>'
                f'<div class="tb-sub">{sub}</div></div>'
                f'<div class="tb-status"><div class="tb-st">DRAFT FOR OWNER REVIEW</div><div>Not a cut, order or install release.</div>'
                f'<div class="tb-hold">{hold}</div></div>'
                f'<div class="tb-rev"><div><strong>REV {self.rev}</strong> · draft of {DRAFT} · EN</div><div>{scale}</div>'
                + (bar or ('<div>Sizes: scan model, not a tape</div>' if not self.n_taped else '<div>Sizes: see each wall sheet</div>'))
                + '</div>'
                f'<div class="tb-id"><div class="tb-sid">§SID§</div><div class="tb-pg">§PG§</div></div></div>')

    def wall_sheet(self, sid, title, fid, wall, face, extra=None, cont=None, hold='', scale=None):
        """One wall: the elevation at 1/2 in. = 1 ft, with how to read it and its notes beside it."""
        ess = (f'<div class="src"><span class="lbl">SIZES</span> {wall["source_line"]}</div>'
               f'<p><strong>Widths</strong> run from {wall["station0"]} to {wall["runs_to"]}. <strong>Heights</strong> are above the '
               f'finished floor. Inches. A blank ( ____ ) is a number to write in from a tape.</p>')
        blocks = [self.blk(ess, 'ess')] + self.notes(wall.get('sheet_notes', [])) + (extra or [])
        self.sheet(sid, title, blocks, elev=CAP[fid][0], wall=wall, face=face, hold=hold, scale=scale, cont=cont)


CSS = '''
:root{--fg:#1d2326;--muted:#5d686d;--border:#d9dedc;--primary:#1f5f7a;--surface:#f4f5f3;--lock:#2f6b3f;--lock-soft:#e4efe6;
--open:#9a5b06;--open-soft:#f7ecd9;--crimson:#a8281c;--crimson-soft:#f9e6e4}
@page{size:11in 8.5in;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0;background:#fff;color:var(--fg);
font-family:'IBM Plex Sans','DejaVu Sans','Helvetica Neue',Arial,sans-serif;font-size:11.5px;line-height:1.33}
.sheet{width:1056px;height:815px;padding:20px 24px 0;overflow:hidden;break-after:page;page-break-after:always;position:relative;background:#fff}
.sheet:last-of-type{break-after:auto;page-break-after:auto}
.body{height:702px;overflow:hidden}
.body.flow{column-count:2;column-gap:16px;column-fill:auto}
.body.elev{display:grid;column-gap:14px}
.elevfig,.side{height:702px;overflow:hidden;min-width:0;min-height:0}
.blk{break-inside:avoid;margin:0 0 9px}
.blk.wide{column-span:all}
.blk.fig .figwrap{margin:0 auto;max-width:100%}
.blk.h{margin:2px 0 5px}
.blk.h h3{font-size:13.5px;margin:0;border-bottom:1.5px solid var(--fg);padding-bottom:2px}
.blk.h .sub{margin:3px 0 0;color:var(--muted)}
.cap{margin-top:4px;font-size:11px}
h1{font-size:21px;line-height:1.15;margin:0 0 4px}
p{margin:0 0 5px}
ul,ol{margin:0;padding-left:17px}
li{margin:0 0 3px}
.lead{font-size:12.5px}
.note{padding-left:0}
.note .row,.row{color:var(--muted);white-space:nowrap}
.where{color:var(--muted)}
.src{border:1.4px solid var(--fg);padding:5px 7px;margin:0 0 7px;font-weight:600}
.src .lbl{display:inline-block;background:var(--fg);color:#fff;font-size:10.67px;font-weight:700;padding:1px 5px;margin-right:3px;letter-spacing:.04em}
.ev{display:inline-block;font-size:10.67px;font-weight:700;line-height:1;padding:1.5px 4px;border-radius:3px;border:1px solid;
vertical-align:1px;white-space:nowrap;letter-spacing:.02em}
.ev.rec{color:var(--fg);border-color:var(--fg);background:#fff}
.ev.lock{color:var(--lock);border-color:var(--lock);background:var(--lock-soft)}
.ev.model{color:var(--primary);border-color:var(--primary);background:#eef4f7}
.ev.obs{color:var(--muted);border-color:var(--muted);background:#fff}
.ev.inf{color:var(--muted);border-color:var(--muted);border-style:dashed;background:#fff}
.ev.prop{color:var(--open);border-color:var(--open);border-style:dashed;background:var(--open-soft)}
.ev.unk{color:var(--muted);border-color:var(--muted);border-style:dotted;background:var(--surface)}
.ev.hold{color:var(--crimson);border-color:var(--crimson);background:var(--crimson-soft)}
table{width:100%;border-collapse:collapse}
th,td{text-align:left;padding:3px 6px;font-size:11px;line-height:1.3;vertical-align:top}
th{background:var(--primary);color:#fff;font-weight:700}
td{border-bottom:1px solid var(--border)}
td.num,th.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
td.blank{white-space:nowrap;font-weight:700;color:var(--crimson)}
tbody tr:nth-child(even){background:var(--surface)}
.card{border:1px solid var(--fg);border-radius:4px;padding:5px 8px}
.card .card-h{font-weight:700;font-size:13px;margin-bottom:2px}
.card p{margin:0 0 3px}
.card .k{font-weight:700;color:var(--muted)}
.box{border:1px solid var(--border);border-left:4px solid var(--muted);background:var(--surface);padding:6px 9px}
.box.lock{border-left-color:var(--lock);background:var(--lock-soft)}
.box.open{border-left-color:var(--open);background:var(--open-soft)}
.box .box-t{font-weight:700;font-size:12.5px;margin-bottom:3px}
.box .note{margin-bottom:4px}
.tb{height:68px;margin-top:6px;border:1.5px solid var(--fg);display:grid;grid-template-columns:128px 1fr 206px 208px 84px;
font-size:11px;line-height:1.25}
.tb>div{padding:4px 7px;border-left:1px solid var(--fg);overflow:hidden}
.tb>div.tb-key{border-left:0;padding:2px 3px;display:flex;align-items:center;justify-content:center}
.tb-proj{color:var(--muted)}
.tb-title{font-size:14px;font-weight:700;line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tb-sub{line-height:1.2}
.tb-st{font-weight:700;color:var(--crimson)}
.tb-hold{font-weight:700;color:var(--crimson);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tb-id{text-align:center}
.tb-sid{font-size:17px;font-weight:700;line-height:1.25;white-space:nowrap}
.tb-pg{color:var(--muted)}
@media screen{body{background:#7d8386}.sheet{margin:14px auto;box-shadow:0 1px 8px rgba(0,0,0,.45)}.sheet,.body,.elevfig,.side{overflow:visible}}
'''

PAGINATE = r'''
() => {
  const specs = JSON.parse(document.getElementById('specs').textContent);
  const out = document.getElementById('out');
  const report = [];
  const inside = (el, box) => {
    const r = el.getBoundingClientRect();
    return r.right <= box.right + 0.6 && r.bottom <= box.bottom + 0.6 && r.left >= box.left - 0.6 && r.top >= box.top - 0.6;
  };
  const fits = (cont) => {
    const box = cont.getBoundingClientRect();
    return Array.from(cont.querySelectorAll('.blk, .blk .figwrap, .blk table')).every(b => inside(b, box)) && Array.from(cont.querySelectorAll('.blk svg')).every(b => inside(b, box));
  };
  for (const spec of specs) {
    const queue = spec.blocks.map(id => document.getElementById(id));
    let part = 0, guard = 0, auto = 0, base = spec.title, forced = null;
    while ((part === 0 || queue.length) && guard++ < 14) {
      const sheet = document.createElement('div');
      sheet.className = 'sheet';
      const sid = spec.id + (part === 0 ? '' : String.fromCharCode(96 + part));
      let title = base;
      if (forced) { title = forced; base = forced; forced = null; }
      else if (part > 0) { title = spec.cont[auto] || (base + ', continued'); auto++; }
      sheet.dataset.sid = sid; sheet.dataset.title = title;
      const body = document.createElement('div');
      let cont = body, usable = true;
      if (spec.elev && part === 0) {
        body.className = 'body elev';
        const f = document.createElement('div'); f.className = 'elevfig'; f.innerHTML = spec.elev;
        const side = document.createElement('div'); side.className = 'side';
        body.appendChild(f); body.appendChild(side);
        const w = parseFloat(f.querySelector('svg').style.width);
        body.style.gridTemplateColumns = w + 'px 1fr';
        cont = side;
      } else {
        body.className = 'body flow';
      }
      sheet.appendChild(body);
      sheet.insertAdjacentHTML('beforeend', spec.tb.replace('§SID§', sid).replace('§TITLE§', title));
      out.appendChild(sheet);
      if (cont !== body && cont.clientWidth < 150) usable = false;
      let placed = [];
      while (usable && queue.length) {
        const b = queue[0];
        if (b.classList.contains('brk')) {
          if (placed.length === 0 && part > 0 && !(spec.elev && part === 1 && false)) { forced = null; }
          queue.shift(); forced = b.dataset.title; b.remove(); break;
        }
        cont.appendChild(b);
        if (!fits(cont)) { cont.removeChild(b); break; }
        queue.shift(); placed.push(b);
      }
      // a heading is never left alone at the foot of a sheet
      while (placed.length && queue.length && placed[placed.length - 1].classList.contains('h')) {
        const b = placed.pop(); cont.removeChild(b); queue.unshift(b);
      }
      if (usable && placed.length === 0 && queue.length && !forced) {
        if (cont === body) { const b = queue.shift(); cont.appendChild(b); sheet.dataset.overflow = b.id; }
      }
      if (placed.length === 0 && forced && !(spec.elev && part === 0)) { sheet.remove(); part--; }
      if (sheet.isConnected) report.push({spec: spec.id, sid, title, ids: Array.from(cont.querySelectorAll(':scope > .blk')).map(b => b.id), blocks: placed.length, overflow: sheet.dataset.overflow || ''});
      part++;
    }
    if (queue.length) report.push({spec: spec.id, sid: spec.id, title: 'UNPLACED', ids: [], blocks: queue.length, overflow: 'unplaced'});
  }
  const sheets = Array.from(out.querySelectorAll('.sheet'));
  const idx = document.getElementById('index-body');
  sheets.forEach((s, i) => {
    s.querySelector('.tb-pg').textContent = (i + 1) + ' of ' + sheets.length;
    if (idx) idx.insertAdjacentHTML('beforeend', '<tr><td><strong>' + s.dataset.sid + '</strong></td><td>' + s.dataset.title + '</td><td class="num">' + (i + 1) + '</td></tr>');
  });
  if (idx) {
    const cover = idx.closest('.sheet'), cont = idx.closest('.body');
    idx.closest('.blk').style.minHeight = '';
    if (!fits(cont)) { cover.dataset.overflow = 'index'; report.push({spec: '', sid: cover.dataset.sid, title: 'INDEX DOES NOT FIT', ids: [], blocks: 0, overflow: 'index'}); }
  }
  document.getElementById('src').remove();
  document.getElementById('specs').remove();
  return report;
}
'''


def index_block(plan, rows_reserved):
    return plan.blk('<h3 class="idx-h">Sheets in this set</h3><table class="index"><thead><tr><th>Sheet</th><th>Title</th>'
                    '<th class="num">Page</th></tr></thead><tbody id="index-body"></tbody></table>', 'idx" style="min-height:'
                    + str(26 + rows_reserved * 21) + 'px')


def how_to_read(plan):
    return plan.blk('<div class="box"><div class="box-t">How to read these sheets</div>'
                    '<p>Each wall has its own sheet, drawn face on at 1/2 in. = 1 ft. The small plan in the corner of every sheet shows '
                    'which wall it is in red, with an arrow for the way you are looking. North is up.</p>'
                    + ('<p><strong>No wall in this set has been taped.</strong> Every size comes from the October scan model or an earlier '
                       'drawing, and each wall sheet says which.' if not plan.n_taped else
                       f'<p><strong>{plan.n_taped} of {plan.n_walls} walls in this set are taped.</strong> Each wall sheet says where its sizes '
                       'come from; the others are from the October scan model or an earlier drawing.')
                    + ' A blank ( ____ ) is a number to write in from a tape.</p>'
                    f'<p>{ev("lock", "LOCKED")} decided by Tisa, with its ledger row. {ev("prop", "OPEN")} a recommendation that is '
                    f'not yet accepted, drawn dashed. {ev("hold")} nothing is cut or fixed there yet. {ev("unk", "WRITE IN")} a number '
                    'the drawing still needs.</p></div>')


def outlet_cards(plan, part, intro=None):
    out = []
    tb = re.findall(r'<table.*?</table>', section(part, 'outlets'), flags=re.S)[0]
    for r in rows_of(tb):
        cells = [(k, v.strip()) for k, v in r]
        head = re.sub(r'<[^>]+>', '', cells[0][1])
        if head.startswith('Pocket piers'):
            continue    # said once in the heading above the cards
        body = ''.join(f'<p><span class="k">{k}:</span> {v}</p>' for k, v in cells[1:] if v and v != '—')
        out.append(plan.blk(f'<div class="card"><div class="card-h">{head}</div>{body}</div>', 'c'))
    return out


FISH_LOCK = ('New room outlets are old-work boxes with Romex fished from the attic: “for the new circuits we will just fish the wire”. '
             'Access is by attic drill-down or a local opening with a patch. Nothing here says when wire is pulled.')
OUTLET_LOCK = ('Outlets: horizontal-only orientation (4-1/2 by 2-3/4 in. horizontal plate, zero vertical receptacles) — '
               'reuse an existing opening where suitable, or cut a new one “horizontal and centered in the 4" space margin '
               'between the baseboard and start of the trim”.')
T1 = '25 numbered sheets in four individual-room PDFs (Living Room 7, Dining Room 8, Bedroom 5, Hallway 5) [RUL-20261207-23], Letter landscape, one wall per sheet, every elevation at 1/2 in. = 1 ft.'
T6 = ('when a taped wall is not the drawn size, hold every 4 in. gap and let the frames change. Frames on one wall stay equal and share the '
      'difference; upper frames take any height difference. A frame under 12 in. wide becomes plain wall; one over about 60 in. splits in two.')
T9 = ('one ready-made frame moulding for Living, Dining and Bedroom: try Ornamental Mouldings 589 in poplar first, 1-1/4 by 3/8 in. Hold a cut '
      'end against the original casing; it passes if it stands lower than the casing edge. If not, try House of Fara 719 the same way.')
COLOR_LOCK = 'Color-drenched white across walls, mouldings, baseboards, casings, rails and ceilings: “Firm decision that it’ll be color drenched white, just not sure which color yet.”'
DATUM_LOCK = 'Confirmed field heights: baseboard 9-1/2 in., floor to underside of upper rail 104 in., clear wall space 94-1/2 in.'
T10 = ('exact white shade and sheen ladder for the white color-drench (flat ceiling, washable matte walls, satin enamel on woodwork and doors '
       'recommended after room-light sample boards).')
CONT_NOTE = 'A sheet whose notes or details do not fit at readable size continues on a lettered sheet (for example LD-03a).'


# ------------------------------------------------------------------------------------------------------------------
# 3. The three sets
# ------------------------------------------------------------------------------------------------------------------
def living_room():
    p = Plan('lr', 'Living Room trim plan', 'R2', 'Unit4-Living-Room-Trim-Plan-Sheets_R2_EN', 'living-room', ['living'],
             'elevations 1/2 in. = 1 ft')
    W = LDW
    p.set_walls([W[k] for k in ('LN', 'LW', 'LS')])
    n_sized = sum(len(W[k]['frames']) for k in ('LN', 'LW', 'LS'))
    cover = [
        p.blk(f'<h1>Living Room trim plan</h1><p class="lead">Picture-frame moulding in two tiers on three framed walls (LN, LS, LW), with no chair rail; '
              f'East bay wall paint only. Separate individual-room set [RUL-20261207-23], Revision R2, draft of {DRAFT}, for Tisa’s review. No concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Measured walls in this room', 'Every frame size is from the October scan model or an earlier drawing, not a tape.')
              + '</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Separate individual-room trim plans for Living Room, Dining Room, Hallway and Bedroom: “two separate rooms”.', 'RUL-20261207-10, RUL-20261207-23')
              + locked_line('Option A: no middle chair rail in the Living Room (0 LF chair rail).', 'RUL-20261202-01, RUL-20261207-17')
              + locked_line('Living south fireplace wall (170 in. taped wall, 65 by 48-1/4 in. shelf, 58-3/4 in. body): 3 upper & 2 lower stacked frames (one ≈44-1/2 in. frame per side in each row, 4 in. off shelf ends for plumb stiles, zero notching, plus LS-U2 ≈52 by ≈42 in. at 58–100 in.), centred on fireplace and labelled “hold 4 in, cut to fit on site” (superseding T5 on this wall).', 'RUL-20261207-26, RUL-20261207-27')
              + locked_line('Buy ready-made stock; no in-house milling: “we will buy, no milling”.', 'RUL-20261202-04')
              + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line(FISH_LOCK, 'RUL-20261206-21')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK, 'RUL-20261207-06, RUL-20261207-13')
              + locked_line('The trim plan is the plan alone, with no concept pictures, issued as a static paged PDF.', 'RUL-20261206-14, RUL-20261206-07')
              + f'<div class="note">{ev("rec")} From the room spec, not the ledger: lower frames 13-1/2 to 37 in., upper frames 41 to 100 in. (59 in. tall, keeping 4 in. reveal below 104 in. upper rail under T6); keep the original baseboard, casings and upper rail and run new '
                'lines parallel to them as they sit; tape-fit four separate pieces per frame on the wall.</div></div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line(T6, 'Every wall sheet, once real numbers arrive.')
              + open_line('re-tape Living Room floor-to-upper-rail height: 104 in. SPEC datum (94-1/2 in. clear) [RUL-20261207-21] vs. 103-1/2 in. (94 in. clear) on the Living South fireplace tape photo [RUL-20261207-26, -27].', 'Sheet LR-03.')
              + open_line('the Living east bay wall is paint only, with no frames.', 'Key plan, sheet LR-00b.')
              + open_line(T9, 'Sheet LR-06.')
              + open_line(T10, 'No sheet depends on it.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">Wall names in the Living Room</div><p>LN: Living north (shared with Bedroom, Hall opening at west end). '
              'LS: Living south (fireplace wall). LW: Living west (Living side of the double pocket-door wall to Dining). East bay window wall: paint only.</p></div>'),
        index_block(p, 16),
        p.brk('Key plan'),
        p.fig('fig-lr-key', f'<strong>Living Room key plan.</strong> North is up, drawn from the scan model. Three Living Room walls take frames: LN, LS and LW '
              f'({n_sized} frames total). A small circle marks station 0 of each wall. '
              + ev('prop', 'OPEN') + ' Recommended: the east bay wall is paint only, with no frames. Not yet accepted.'),
    ]
    p.sheet('LR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('LR-01', 'Heights and the typical frame', [
        p.fig('fig-ld-stack', '<strong>Typical bay.</strong> 9-1/2 + 4 + 23-1/2 + 4 + 59 + 4 = 104. Baseboard top (9-1/2 in.) and upper-rail '
              'underside (104 in., giving 94-1/2 in. clear wall space) are owner-confirmed field datums [RUL-20261207-21]; 59 in. uppers follow T6.'),
        p.fig('fig-ld-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original casing and baseboard stand off '
              'the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size</div>' + open_line(T6) + '</div>'),
        p.fig('fig-ld-corner', '<strong>Typical frame corner</strong> (left) and the tape-fit order for one frame (right). The same in every room.'),
    ], cont=['Typical frame corner and tape-fit order'])
    p.wall_sheet('LR-02', 'Living north (LN)', 'fig-ld-ln', W['LN'], 'LN')
    p.wall_sheet('LR-03', 'Living south (LS): fireplace wall (taped)', 'fig-ld-ls', W['LS'], 'LS', hold='Hold 4 in, cut to fit · re-tape rail',
                 extra=[p.fig('fig-ld-overmantel', '<strong>Fireplace shelf-end 4 in. plumb rule &amp; LS-U2 overmantel [RUL-20261207-26, -27].</strong> '
                              'Space 4 in. from the 65 in. shelf ends so upper &amp; lower side frames share one plumb inner edge (zero notching); '
                              'LS-U2 stays ≈52 by ≈42 in. (58–100 in. AFF), centred on the fireplace. Hold 4 in, cut to fit on site.')],
                 cont=['Living south (LS): notes and overmantel detail', 'Living south (LS): overmantel detail'])
    p.wall_sheet('LR-04', 'Living west (LW): pocket-door wall', 'fig-ld-lw', W['LW'], 'LW',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket piers.</strong> Why these piers are adhesive first: a pin that is too long reaches '
                              'the sliding door. This applies if the pocket doors are still there.')],
                 cont=['Living west (LW): pocket pier detail'])
    lr_cards = [c for c in outlet_cards(p, 'Living') if any(tag in p.blocks[c] for tag in ('>L2<', '>L5<'))]
    lr_cards.append(p.blk(
        '<div class="card"><div class="card-h">L1, L3, L4</div>'
        f'<p><span class="k">Where:</span> L1 on LN, L3 and L4 on LS flanking the fireplace. Each dashed horizontal plate marks the bay, not a measured spot.</p>'
        f'<p><span class="k">Circuit:</span> {ev("rec")} existing outlets on old circuits to be retired; locations to be re-fed on #10 (design target, not installed; re-feed route open).</p>'
        f'<p><span class="k">Plate:</span> {ev("lock", "LOCKED")} Horizontal-only orientation [RUL-20261207-03]; reuse the opening horizontally where suitable, or move to the 4 in. band [RUL-20261204-10, -12]. {ev("unk", "NOT CHOSEN")} Station and height not measured.</p>'
        '</div>', 'c'))
    p.sheet('LR-05', 'Outlets: plate position', [
        p.fig('fig-ld-device', '<strong>Plate position (horizontal-only).</strong> Left: a new or relocated opening, horizontal 4-1/2 by 2-3/4 in. plate '
              'centred between the baseboard top as it sits and the bottom edge of the lower frame. Middle: an existing opening reused with a horizontal '
              'plate; its station and height are not measured. Right: how the Dec 2 plan drew room outlets vertically at 18 in.; that was for the '
              'laundry-closet receptacle only, so it is struck out.'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line(FISH_LOCK, 'RUL-20261206-21') + '</div>'),
        p.fig('fig-ld-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first. The faint outlines show which '
              'trim sits in front of the bay. Where a local opening is used, its patch is a line under the trim; the plate does not move.'),
        p.h('Outlets in the Living Room', 'One card per Living Room outlet (circuit #10). Positions are from the 2 Nov design and electrical data; none is measured on the wall. '
            'No box goes in a pocket cavity on wall LW (L6 must stay outside the ~33 in. pocket keep-out zone).'),
    ] + lr_cards, cont=['Outlets: rough-in access', 'Outlets: Living Room cards'])
    klass = {'LN': '2 Nov note', 'LW': 'schematic', 'LS': 'taped · hold 4 in, cut to fit'}
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">Bottom → top</th>'
            '<th class="num">Outside W × H</th><th>Width from</th></tr></thead>')
    body = ''.join(B.frame_rows(W[k], klass[k]) for k in ('LN', 'LW', 'LS'))
    wrows = ''.join(f'<tr><td><strong>{k}</strong></td><td class="num">{inch(W[k]["length"])}</td><td>{W[k]["source_line"]}</td>'
                    f'<td class="num">{inch(B.FACE[k])}</td><td class="{"num" if W[k].get("taped") else "blank"}">{W[k].get("taped") or "____"}</td></tr>'
                    for k in ('LN', 'LW', 'LS'))
    short = ''.join(f"<tr><td><strong>{s['name']}</strong></td><td>{s['size']}</td><td>{s['material']}</td><td>{s['check']}</td></tr>" for s in LD['shortlist'])
    method = re.findall(r'<li>.*?</li>', section('Living', 'method'), flags=re.S)
    p.sheet('LR-06', 'Living Room frame schedule', [
        p.blk(f'<p><strong>{n_sized} frames are sized in this draft across the three framed Living Room walls (LN, LW, LS).</strong> '
              'Sizes are outside edge to outside edge. Wall LS uses the 7 Dec fireplace tape numbers (approximate: “hold 4 in, cut to fit on site” [RUL-20261207-26, -27]); LN and LW await field tape. No quantity is released.</p>', 'wide'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.h('Living Room wall widths and tape list', 'One line per framed Living Room wall: drawn width, source, scan run, and tape blank.'),
        p.blk('<table><thead><tr><th>Wall</th><th class="num">Drawn</th><th>Where the sizes come from</th><th class="num">Scan model run</th>'
              f'<th>Taped</th></tr></thead><tbody>{wrows}</tbody></table>', 'wide'),
        p.h('Stock: a recorded shortlist, not a selection'),
        p.blk(f'<table><thead><tr><th>Candidate</th><th>Recorded size</th><th>Material</th><th>Counter check</th></tr></thead><tbody>{short}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">The purchase stays Tisa’s. Sizes are as recorded from the makers’ '
              'listings, not measured.</div></div>'),
        p.h('Method, holds and lead-safe work'),
        p.blk('<ul>' + ''.join(method) + '</ul>'),
    ], cont=['Wall widths and stock shortlist', 'Method, holds and lead-safe work'])
    return p


def dining_room():
    p = Plan('dr', 'Dining Room trim plan', 'R2', 'Unit4-Dining-Room-Trim-Plan-Sheets_R2_EN', 'dining-room', ['dining'],
             'elevations 1/2 in. = 1 ft')
    W = LDW
    p.set_walls([W[k] for k in ('DN', 'DE', 'DS', 'DW')])
    n_sized = sum(len(W[k]['frames']) for k in ('DN', 'DE', 'DS', 'DW'))
    cover = [
        p.blk(f'<h1>Dining Room trim plan</h1><p class="lead">Picture-frame moulding in two tiers on four walls (DN, DE, DS, DW), with no chair rail. '
              f'Separate individual-room set [RUL-20261207-23], Revision R2, draft of {DRAFT}, incorporating field-taped Dining south 3-bay built-in buffet '
              'measurements [RUL-20261207-22], for Tisa’s review. No concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Measured walls in this room', 'Every frame size is from the October scan model, not a tape.')
              + '</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Separate individual-room trim plans for Living Room, Dining Room, Hallway and Bedroom: “two separate rooms”.', 'RUL-20261207-10, RUL-20261207-23')
              + locked_line('Option A: no middle chair rail in the Dining Room (0 LF chair rail).', 'RUL-20261202-01, RUL-20261207-17')
              + locked_line('Dining south 3-bay built-in buffet field-taped: 145-11/16 in. full-wall tape, 76-1/4 in. mantel (72 in. base + 2-1/8 in. overhangs) by 54-1/2 in. high (49-1/2 in. to 104 in. rail; 65-1/2 in. to 120 in. ceiling), and 32 in. center & 15-1/2 in. side bays.', 'RUL-20261204-22, RUL-20261206-16, RUL-20261207-22')
              + locked_line('Buy ready-made stock; no in-house milling: “we will buy, no milling”.', 'RUL-20261202-04')
              + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line('No outlet on the Dining Subpanel wall (Dining west): “there doesn’t need to be an outlet on the wall where the the subpanel is”.', 'RUL-20261207-15')
              + locked_line(FISH_LOCK, 'RUL-20261206-21')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK, 'RUL-20261207-06, RUL-20261207-13')
              + locked_line('The trim plan is the plan alone, with no concept pictures, issued as a static paged PDF.', 'RUL-20261206-14, RUL-20261206-07')
              + f'<div class="note">{ev("rec")} From the room spec, not the ledger: lower frames 13-1/2 to 37 in., upper frames 41 to 100 in. (59 in. tall, keeping 4 in. reveal below 104 in. upper rail under T6); keep the original baseboard, casings and upper rail and run new '
                'lines parallel to them as they sit; tape-fit four separate pieces per frame on the wall.</div></div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line('Dining south (DS) 5 frames around the taped 76-1/4 by 54-1/2 in. buffet (T2) + mandatory gap-endpoint re-tape [RUL-20261207-25]: drawn on mantel-end working assumption (35-3/16 + 76-1/4 + 34-9/16 = 146 in.) -> East 27-3/16 in., West 26-9/16 in. (25-1/16 & 24-7/16 in. if cabinet-side), and over-buffet 68-1/4 by 37-1/2 in. Re-tape gaps to both edges, 72 in. base & full wall before cutting.', 'Sheet DR-04.')
              + open_line('put the buffet’s original top piece back if it is found (T3); do not buy a new one. The frame above starts 8 in. above the highest fixed top.', 'Sheet DR-04.')
              + open_line('keep 1 horizontal outlet on Dining north (DN) at D2 and blank retiring D1 (Tisa Dec 7 check “too many?” on D1 + D2 [RUL-20261207-05]): D2 covers the ~11-ft unbroken wall line under the 6-ft spacing rule with 1 outlet.', 'Sheet DR-02.')
              + open_line(T6, 'Walls DN, DE and DW once taped.')
              + open_line('draw the old Kitchen doorway on Dining west (DW) as a dashed opening, infill planned and closure on hold; trim across it is dashed new work after closure.', 'Sheet DR-05.')
              + open_line(T9, 'Sheet DR-07.')
              + open_line(T10, 'No sheet depends on it.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">Wall names in the Dining Room</div><p>DN: Dining north (Hall doorway at west end). DE: Dining east '
              '(Dining side of the double pocket-door wall to Living). DS: Dining south (field-taped 3-bay built-in buffet). DW: Dining west (window and flush 20-space Dining Subpanel; zero outlets).</p></div>'),
        index_block(p, 18),
        p.brk('Key plan'),
        p.fig('fig-dr-key', '<strong>Dining Room key plan.</strong> North is up. Four Dining Room walls take frames: DN, DE, DS (taped 76-1/4 by 54-1/2 in. '
              '3-bay built-in buffet) and DW (Dining Subpanel wall, zero outlets). A small circle marks station 0 of each wall.'),
    ]
    p.sheet('DR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('DR-01', 'Heights and the typical frame', [
        p.fig('fig-ld-stack', '<strong>Typical bay.</strong> 9-1/2 + 4 + 23-1/2 + 4 + 59 + 4 = 104. Baseboard top (9-1/2 in.) and upper-rail '
              'underside (104 in., giving 94-1/2 in. clear wall space) are owner-confirmed field datums [RUL-20261207-21]; 59 in. uppers follow T6.'),
        p.fig('fig-ld-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original casing and baseboard stand off '
              'the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size</div>' + open_line(T6) + '</div>'),
        p.fig('fig-ld-corner', '<strong>Typical frame corner</strong> (left) and the tape-fit order for one frame (right). The same in every room.'),
    ], cont=['Typical frame corner and tape-fit order'])
    p.wall_sheet('DR-02', 'Dining north (DN)', 'fig-ld-dn', W['DN'], 'DN')
    p.wall_sheet('DR-03', 'Dining east (DE): pocket-door wall', 'fig-ld-de', W['DE'], 'DE',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket piers.</strong> Why these piers are adhesive first: a pin that is too long reaches '
                              'the sliding door inside the cavity.')],
                 cont=['Dining east (DE): notes and pocket pier detail'])
    ds = W['DS']
    entry = ''.join(
        f'<tr><td><strong>{m["n"]}</strong></td><td>{m["name"]}</td><td>{m["span"]}</td>'
        + (f'<td class="num"><strong>{m["val"]}</strong></td>' if m.get("val") else '<td class="blank">____</td>')
        + '</tr>'
        for m in ds['entry_list']
    )
    p.wall_sheet('DR-04', 'Dining south (DS): 3-bay built-in buffet (taped)', 'fig-ld-ds', ds, 'DS', hold='OPEN · frame layout T2',
                 extra=[p.h('Field-taped dimensions & remaining write-ins [RUL-20261207-22]', 'Taped numbers are printed; baseboard stops and outlet stations remain blanks.'),
                        p.blk('<table><thead><tr><th>Name</th><th>What it is</th><th>From where to where</th><th class="num">Value</th></tr></thead>'
                              f'<tbody>{entry}</tbody></table>', 'wide'),
                        p.h('How the taped numbers size the recommended frames (T2)', 'Drawn dashed/orange as OPEN until Tisa accepts T2.'),
                        p.blk('<ol>'
                              '<li><strong>Working assumption drawn [RUL-20261207-25] (gaps to 76-1/4 in. mantel ends):</strong> Left 35-3/16 − 8 = <strong>27-3/16 in.</strong> (DS-L1, DS-U1); Right 34-9/16 − 8 = <strong>26-9/16 in.</strong> (DS-L3, DS-U3), keeping 4 in. at the mantel and 6-1/8 in. at the 72 in. base (sum 146 in., within 5/16 in. of 145-11/16 in. full-wall tape).</li>'
                              '<li><strong>Over-buffet frame (DS-U2):</strong> 76-1/4 in. mantel minus 8 in. = <strong>68-1/4 in. wide</strong>; bottom at 54-1/2 + 8 = <strong>62-1/2 in.</strong> up to 104 − 4 = <strong>100 in.</strong> (<strong>37-1/2 in. high</strong>; unaffected by side-gap endpoint).</li>'
                              '<li><strong>Flagged to re-tape before cutting [RUL-20261207-25]:</strong> Re-measure left &amp; right gaps to BOTH the 76-1/4 in. mantel ends AND the 72 in. cabinet sides (if 35-3/16 &amp; 34-9/16 were to cabinet sides, flanks become 25-1/16 &amp; 24-7/16 in. and sum is 141-3/4 in.), plus 72 in. cabinet body width and full wall at one height.</li>'
                              '</ol>')],
                 cont=['Dining south (DS): taped sizes and T2 rule'])
    p.wall_sheet('DR-05', 'Dining west (DW): window and Subpanel wall', 'fig-ld-dw', W['DW'], 'DW', hold='Doorway closure on hold',
                 extra=[p.fig('fig-ld-subpanel', '<strong>Dining Subpanel bay.</strong> The cover should read as a picture hung inside an unbroken '
                              'frame. Zero outlets on this wall [RUL-20261207-15]. This frame is new work after the doorway infill hold clears.')],
                 cont=['Dining west (DW): notes and Subpanel detail', 'Dining west (DW): Subpanel detail'])
    dr_cards = [c for c in outlet_cards(p, 'Living') if any(tag in p.blocks[c] for tag in ('>D2<', '>D3<'))]
    dr_cards.append(p.blk(
        '<div class="card"><div class="card-h">D1, D4 (and zero outlets on DW)</div>'
        f'<p><span class="k">Where:</span> D1 on DN (flagged “too many?” with D2 [RUL-20261207-05]), D4 on DS beside the 72 in. buffet base (37-5/16 in. east &amp; 36-11/16 in. west base flanks under mantel-end assumption [RUL-20261207-25]; station N6 open). Zero outlets on DW (Dining Subpanel wall) [RUL-20261207-15].</p>'
        f'<p><span class="k">Circuit:</span> {ev("rec")} existing outlets on old circuits to be retired; Dining Room outlets land on circuit #17 [RUL-20261206-21] (re-feed route open).</p>'
        f'<p><span class="k">Plate:</span> {ev("lock", "LOCKED")} Horizontal-only orientation [RUL-20261207-03]; reuse suitable existing opening horizontally or place in 4 in. band [RUL-20261204-10, -12].</p>'
        '</div>', 'c'))
    p.sheet('DR-06', 'Outlets: plate position', [
        p.fig('fig-ld-device', '<strong>Plate position (horizontal-only).</strong> Left: a new or relocated opening, horizontal 4-1/2 by 2-3/4 in. plate '
              'centred between the baseboard top as it sits and the bottom edge of the lower frame. Middle: an existing opening reused with a horizontal '
              'plate. Right: struck-out vertical 18 in. rule (laundry closet only).'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line('No outlet on the Dining Subpanel wall (DW) [RUL-20261207-15].', 'RUL-20261207-15')
              + locked_line(FISH_LOCK, 'RUL-20261206-21') + '</div>'),
        p.fig('fig-ld-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first. The faint outlines show which '
              'trim sits in front of the bay. Where a local opening is used, its patch is a line under the trim; the plate does not move.'),
        p.h('Outlets in the Dining Room', 'One card per Dining Room outlet (circuit #17). No box goes in a pocket cavity on wall DE, and there is '
            'zero outlet on the Dining Subpanel wall (DW) [RUL-20261207-15].'),
    ] + dr_cards, cont=['Outlets: rough-in access', 'Outlets: Dining Room cards'])
    klass = {'DN': 'scan model', 'DE': 'scan model', 'DS': 'assumed mantel gap · hold 4 in, cut to fit', 'DW': 'scan model'}
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">Bottom → top</th>'
            '<th class="num">Outside W × H</th><th>Width from</th></tr></thead>')
    body = ''.join(B.frame_rows(W[k], klass[k]) for k in ('DN', 'DE', 'DS', 'DW'))
    wrows = ''.join(f'<tr><td><strong>{k}</strong></td><td class="num">{inch(W[k]["length"])}</td><td>{W[k]["source_line"]}</td>'
                    f'<td class="num">{inch(B.FACE[k])}</td><td class="{"num" if W[k].get("taped") else "blank"}">{W[k].get("taped") or "____"}</td></tr>'
                    for k in ('DN', 'DS', 'DE', 'DW'))
    short = ''.join(f"<tr><td><strong>{s['name']}</strong></td><td>{s['size']}</td><td>{s['material']}</td><td>{s['check']}</td></tr>" for s in LD['shortlist'])
    method = re.findall(r'<li>.*?</li>', section('Living', 'method'), flags=re.S)
    p.sheet('DR-07', 'Dining Room frame schedule', [
        p.blk(f'<p><strong>{n_sized} frames are shown across the four Dining Room walls (DN, DE, DS, DW).</strong> '
              'Wall DS frames use the 7 Dec field-taped buffet numbers and remain dashed OPEN (T2); dashed frames on DW across the old Kitchen doorway '
              'wait on doorway closure. Walls DN, DE and DW are from the scan model. No quantity is released.</p>', 'wide'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.h('Dining Room wall widths and tape list', 'Wall DS is field-taped [RUL-20261207-22]; walls DN, DE and DW await tape verification.'),
        p.blk('<table><thead><tr><th>Wall</th><th class="num">Drawn</th><th>Where the sizes come from</th><th class="num">Scan model run</th>'
              f'<th>Taped</th></tr></thead><tbody>{wrows}</tbody></table>', 'wide'),
        p.h('Stock: a recorded shortlist, not a selection'),
        p.blk(f'<table><thead><tr><th>Candidate</th><th>Recorded size</th><th>Material</th><th>Counter check</th></tr></thead><tbody>{short}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">The purchase stays Tisa’s. Sizes are as recorded from the makers’ '
              'listings, not measured.</div></div>'),
        p.h('Method, holds and lead-safe work'),
        p.blk('<ul>' + ''.join(method) + '</ul>'),
    ], cont=['Wall widths and stock shortlist', 'Method, holds and lead-safe work'])
    return p

def bedroom():
    p = Plan('br', 'Bedroom trim plan', 'R3', 'Unit4-Bedroom-Trim-Plan-Sheets_R3_EN', 'bedroom', ['bedroom'], 'elevations 1/2 in. = 1 ft')
    A, Cw = BEDW['A'], BEDW['C']
    p.set_walls([A, Cw])
    cover = [
        p.blk(f'<h1>Bedroom trim plan</h1><p class="lead">Picture-frame moulding with a 2 in. middle chair rail on Walls A and C. Revision R3, '
              f'draft of {DRAFT}, for Tisa’s review. This is the plan alone: no concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Measured walls in this room', 'Every frame size is from the October scan model, not a tape.') + '</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Option B with a 2 in. middle chair rail in the Bedroom.', 'RUL-20261202-01')
              + locked_line('Buy ready-made stock; no in-house milling: “we will buy, no milling”.', 'RUL-20261202-04')
              + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line(FISH_LOCK, 'RUL-20261206-21')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK, 'RUL-20261207-06, RUL-20261207-13')
              + locked_line('The trim plan is the plan alone, with no concept pictures, issued as a static paged PDF.', 'RUL-20261206-14, RUL-20261206-07')
              + f'<div class="note">{ev("rec")} From the room spec, not the ledger: frames and rail on Walls A and C only (upper frames 41 to 100 in. = 59 in. keeping 4 in. reveal below 104 in. upper rail under T6); follow the retained baseboard and upper rail as they sit; '
                'tape-fit the four pieces of each frame on the wall; rail 35 to 37 in. above the floor.</div></div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line(T6, 'Sheets BR-02 and BR-03, once real numbers arrive.')
              + open_line(T9, 'Sheet BR-04.')
              + open_line(T10, 'No sheet depends on it.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-bed-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">How to stand</div><p>Stand at the bay windows facing the door. Wall A is on your right, '
              'Wall C on your left. Each wall is drawn as you see it standing in the room facing it.</p></div>'),
        index_block(p, 16),
        p.brk('Key plan'),
        p.fig('fig-bed-key', '<strong>Key plan.</strong> North is up; outline from the scan model. Wall A is the north (headboard) wall; its '
              'layout starts at the closet-niche opening line, not inside the niche. Wall C is the south wall shared with the Living room; '
              'its layout starts at the bay corner. Walls B (bay) and D (entry) take no new trim.'),
    ]
    p.sheet('BR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('BR-01', 'Heights and details', [
        p.fig('fig-bed-stack', '<strong>Typical bay.</strong> Right: heights above the floor and each piece. Left: the same marks measured up '
              'from the confirmed 9-1/2 in. baseboard top to the confirmed 104 in. upper rail (94-1/2 in. wall space [RUL-20261207-21]). 9-1/2 + 4 + 17-1/2 + 4 + 2 + 4 + 59 + 4 = 104.'),
        p.fig('fig-bed-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original trim stands off the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size</div>' + open_line(T6) + '</div>'),
        p.fig('fig-bed-railends', '<strong>Rail ends in plan.</strong> Left: Wall A at the niche opening line. Right: the three inside-corner ends.'),
        p.fig('fig-bed-scarf', '<strong>Rail lengths.</strong> Both rail runs are longer than 8 ft stock. A single 12 ft length per wall avoids a joint.'),
        p.fig('fig-bed-corner', '<strong>Typical frame corner</strong> (left). Schedule sizes are outside long point to outside long point. '
              'Right: the tape-fit order for one frame.'),
    ], cont=['Rail ends and rail lengths', 'Typical frame corner and tape-fit order', 'Details, continued'])
    p.wall_sheet('BR-02', 'Wall A: north, headboard wall', 'fig-bed-a', A, 'BED-A', cont=['Wall A: notes'])
    p.wall_sheet('BR-03', 'Wall C: south, shared with the Living room', 'fig-bed-c', Cw, 'BED-C', cont=['Wall C: notes'])
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">From centre line</th>'
            '<th class="num">Bottom → top</th><th class="num">Outside W × H</th></tr></thead>')
    body = B.frame_rows(A, cl=True) + B.frame_rows(Cw, cl=True)
    n = len(A['frames']) + len(Cw['frames'])
    p.sheet('BR-04', 'Outlets: plate position', [
        p.fig('fig-bed-outlet', '<strong>Plate position (horizontal-only).</strong> All room receptacles use a horizontal 4-1/2 by 2-3/4 in. plate — '
              'centred in the 4 in. gap between the baseboard top as it sits and the bottom edge of the lower frame, or reusing an existing baseboard '
              'opening. Moulding is never notched around a plate.'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03') + locked_line(FISH_LOCK, 'RUL-20261206-21') + '</div>'),
        p.fig('fig-bed-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first. The faint outlines show which '
              'trim sits in front of the bay. Where a local opening is used, its patch is a line under the trim; the plate does not move.'),
        p.h('Outlets in this room', 'One card per outlet. Positions are from the Nov 8 packet and the electrical data; none is measured on the wall.'),
    ] + outlet_cards(p, 'Bedroom') + [
        p.h('Frame schedule', f'{n} frames on two walls. Outside edge to outside edge. From the scan model; none is a tape number. No quantity is released.'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">The purchase stays Tisa’s.</div></div>'),
    ], cont=['Outlets: rough-in access', 'Outlets: one card per outlet', 'Frame schedule', 'Frame schedule, continued'])
    return p


def hallway():
    p = Plan('h', 'Hallway trim plan (three faces)', 'R4', 'Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN', 'hallway', ['hall'],
             'elevations 1/2 in. = 1 ft')
    W = HALLW
    p.set_walls([W['E'], W['L'], W['R']])
    recorded = re.search(r'<div class="callout[^"]*">\s*<div class="callout-title">What is recorded</div>(.*?)</div>', page_of('Hallway'), flags=re.S).group(1)
    names = re.search(r'<div class="callout[^"]*">\s*<div class="callout-title">Names</div>(.*?)</div>', page_of('Hallway'), flags=re.S).group(1)
    T4 = ('rail from 39-1/2 to 42 in.; lower panels from 13-1/2 to 35-1/2 in.; one frame on the wide pier between the Bath and Laundry doors, '
          'the other piers rail only; a single outline at the entry.')
    cover = [
        p.blk(f'<h1>Hallway trim plan</h1><p class="lead">Three faces of the hallway, drawn to one recommended scheme. Revision R4, draft of {DRAFT}, '
              'for Tisa’s review. This is the plan alone: no concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> The scheme is recommended, not accepted. '
              + p.measured('Measured faces', 'Every size is from the October scan model, not a tape.') + '</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Buy ready-made stock; no in-house milling: “we will buy, no milling”.', 'RUL-20261202-04')
              + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line(FISH_LOCK, 'RUL-20261206-21')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK, 'RUL-20261207-06, RUL-20261207-13')
              + locked_line('The trim plan is the plan alone, with no concept pictures, issued as a static paged PDF.', 'RUL-20261206-14, RUL-20261206-07')
              + '</div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">Tisa accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line(T4 + ' Honest limit: the rail sits 1 in. above the Living room’s upper-frame line.', 'Sheets H-01, H-02 and H-03.')
              + open_line(T6, 'Every face, once real numbers arrive.')
              + open_line(T10, 'No sheet depends on it.') + '</div>', 'op'),
        p.blk(f'<div class="box"><div class="box-t">What is on record</div>{recorded}</div>'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-hall-legend', 'Line styles, the outlet symbol and evidence tags.'),
        p.blk(f'<div class="box"><div class="box-t">Names</div>{names}</div>'),
        index_block(p, 14),
        p.brk('Key plan'),
        p.fig('fig-hall-key', '<strong>Key plan.</strong> North is up, from the scan model. E is seen first from Door 4. L carries the Bath and '
              'Laundry doors. R is the long blank wall with the Dining door at its west end. Door sweeps are drawn because any projecting '
              'trim has to clear them.'),
    ]
    p.sheet('H-00', 'Cover: status, locked decisions, open items', cover)
    p.wall_sheet('H-01', 'Face E: entry face', 'fig-hall-e', W['E'], 'HALL-E', hold='OPEN · recommended scheme',
                 extra=[p.fig('fig-hall-ends', '<strong>Rail ends.</strong> How a rail could end at a retained casing, and how it could turn or stop '
                              'at the projecting corner P0. Each depends on measured casing edges and the chosen profile.')],
                 cont=['Face E: rail ends and corners'])
    cmp_t = re.findall(r'<table.*?</table>', section('Hallway', 'face-l'), flags=re.S)[0]
    cmp_t = re.sub(r'<table[^>]*>', '<table>', cmp_t).replace('Reading 1 — frame on L-P2', 'Recommended: frame on L-P2').replace(
        'Reading 2 — frame on L-P3', 'The other reading: frame on L-P3')
    p.wall_sheet('H-02', 'Face L: doorway wall, north side', 'fig-hall-l', W['L'], 'HALL-L', hold='OPEN · recommended scheme',
                 extra=[p.fig('fig-hall-l2', '<strong>The other reading, not recommended.</strong> The frame on the narrow pier after the Laundry '
                              'door (L-P3) and the wide pier plain. Lower wall only, same scale.'),
                        p.h('The two readings compared'),
                        p.blk(cmp_t, 'wide')],
                 cont=['Face L: the other reading; the two compared', 'Face L: the two readings compared'])
    p.wall_sheet('H-03', 'Face R: long wall, south side', 'fig-hall-r', W['R'], 'HALL-R', hold='OPEN · recommended scheme', cont=['Face R: notes'])
    p.sheet('H-04', 'Rail height study', [
        p.fig('fig-hall-hx', '<strong>Rail height.</strong> Left: the 42 in. study, which the recommended scheme uses. The other three are '
              'comparisons with the rooms seen through the hallway’s doorways: rail top on 37, rail top on 41, and the Bedroom’s 35 to 37 band.'),
        p.blk('<div class="box open">' + open_line(T4 + ' Honest limit: the rail sits 1 in. above the Living room’s upper-frame line.') + '</div>'),
        p.fig('fig-idx-ladder', '<strong>Seen through the doorways.</strong> One typical bay from each plan at the same scale. The Bedroom and '
              'Living and Dining heights are locked and share their main lines. The hallway rail height is part of the open scheme.'),
    ], cont=['Rail height: the three plans side by side'])
    return p


# ------------------------------------------------------------------------------------------------------------------
# 4. Layout (which block on which sheet), the static HTML, and the PDF
# ------------------------------------------------------------------------------------------------------------------
def chrome(*args, timeout=240):
    if not CHROME:
        raise SystemExit('Google Chrome was not found. Set CHROME=/path/to/chrome, or open the sheets HTML in Chrome and use Print, Save as PDF.')
    with tempfile.TemporaryDirectory() as prof:
        return subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={prof}', *args],
                              check=True, capture_output=True, text=True, timeout=timeout)


def head(plan):
    title = f'Unit 4 — {plan.name} — sheets — {plan.rev} draft of {DRAFT} (EN)'
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1056">'
            f'<title>{title}</title><style>{CSS}</style></head><body>')


def refit(plan):
    """Ask Chrome which block fits on which sheet. Needs Google Chrome only. Returns the layout for this plan."""
    run = ('document.fonts.ready.then(() => { const r = (' + PAGINATE + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    src = (head(plan) + '<div id="out"></div>' + f'<div id="src" style="width:{BODY_W}px">' + ''.join(plan.blocks.values()) + '</div>'
           '<script type="application/json" id="specs">' + json.dumps(plan.specs).replace('</', '<\\/') + '</script>'
           f'<script>{run}</script></body></html>')
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td) / 'fit.html'
        tmp.write_text(src)
        dom = chrome('--virtual-time-budget=8000', '--dump-dom', tmp.as_uri()).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit('Chrome did not return a fit report for ' + plan.name)
    report = json.loads(htmllib.unescape(m.group(1)))
    layout, bad = {}, []
    for r in report:
        if r['overflow']:
            bad.append(r)
        if r['title'] in ('UNPLACED', 'INDEX DOES NOT FIT'):
            continue
        spec = next(sp for sp in plan.specs if sp['id'] == r['spec'])
        order = [b for b in spec['blocks'] if 'class="blk brk"' not in plan.blocks[b]]
        layout.setdefault(r['spec'], []).append(dict(sid=r['sid'], title=r['title'], blocks=[order.index(b) for b in r['ids']]))
    return layout, bad


def emit(plan, layout):
    """The static sheets HTML, from the stored layout. Plain Python."""
    sheets, warn = [], []
    for spec in plan.specs:
        order = [b for b in spec['blocks'] if 'class="blk brk"' not in plan.blocks[b]]
        parts = layout.get(spec['id']) or [dict(sid=spec['id'], title=spec['title'], blocks=list(range(len(order))))]
        if spec['id'] not in layout:
            warn.append(f"{spec['id']}: not in sheet-layout.json; everything put on one sheet")
        used, mine = set(), []
        for part in parts:
            idx = [i for i in part['blocks'] if i < len(order)]
            used.update(idx)
            mine.append([part['sid'], part['title'], spec, [order[i] for i in idx]])
        extra = [i for i in range(len(order)) if i not in used]
        if extra:
            mine[-1][3].extend(order[i] for i in extra)
            warn.append(f"{mine[-1][0]}: {len(extra)} block(s) not in sheet-layout.json were added at its end; look at that sheet, or run --refit")
        sheets.extend(mine)
    rows = ''.join(f'<tr><td><strong>{sid}</strong></td><td>{htmllib.escape(title)}</td><td class="num">{n}</td></tr>'
                   for n, (sid, title, _, _) in enumerate(sheets, 1))
    out = [head(plan), '<div id="out">']
    for n, (sid, title, spec, ids) in enumerate(sheets, 1):
        blocks = '\n'.join(plan.blocks[b] for b in ids)
        blocks = re.sub(r'(<div class="blk idx") style="min-height:\d+px"', r'\1', blocks).replace(
            '<tbody id="index-body"></tbody>', f'<tbody id="index-body">{rows}</tbody>')
        if spec['elev'] and sid == spec['id']:
            w = disp(spec['elev'])[0]
            body = (f'<div class="body elev" style="grid-template-columns: {w:g}px 1fr;"><div class="elevfig">{spec["elev"]}</div>'
                    f'<div class="side">{blocks}</div></div>')
        else:
            body = f'<div class="body flow">{blocks}</div>'
        tb = (spec['tb'] if sid == spec['id'] else spec['tb_cont']).replace('§SID§', sid).replace('§TITLE§', htmllib.escape(title)).replace('§PG§', f'{n} of {len(sheets)}')
        out.append(f'\n<!-- SHEET {sid} · page {n} of {len(sheets)} · {title.replace("--", "—")} -->')
        out.append(f'<div class="sheet" data-sid="{sid}" data-title="{htmllib.escape(title)}">\n{body}\n{tb}\n</div>')
    out.append('</div></body></html>\n')
    return '\n'.join(out), [(sid, title) for sid, title, _, _ in sheets], warn


def main():
    plans = [fn() for fn in (living_room, dining_room, bedroom, hallway)]
    layout = json.loads(LAYOUT_FILE.read_text()) if LAYOUT_FILE.exists() else {}
    bad = []
    if '--refit' in sys.argv or (not layout and CHROME):
        layout = {}
        for p in plans:
            layout[p.code], b = refit(p)
            bad += [(p.name, x['sid'], x['overflow']) for x in b]
        LAYOUT_FILE.write_text(json.dumps(layout, indent=1, ensure_ascii=False) + '\n')
        print(f'layout re-decided in Chrome and written to {LAYOUT_FILE.relative_to(ROOT)}')
    sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
    for p in plans:
        text, sheets, warn = emit(p, layout.get(p.code, {}))
        out_dir = OUT / p.folder
        out_dir.mkdir(parents=True, exist_ok=True)
        html_path, pdf_path = out_dir / f'{p.stem}.html', out_dir / f'{p.stem}.pdf'
        html_path.write_text(text)
        for sid, title in sheets:
            print(f'  {sid:8s} {title}')
        WARN.extend(f'{p.name}: {w}' for w in warn)
        line = f'{p.name}: {len(sheets)} sheets · {html_path.relative_to(ROOT)} {sha(html_path)[:12]}'
        if '--pdf' in sys.argv:
            chrome('--no-pdf-header-footer', f'--print-to-pdf={pdf_path}', html_path.as_uri())
            line += f' · {pdf_path.relative_to(ROOT)} {sha(pdf_path)[:12]}'
        print(line)
    for w in WARN + B.EDIT_NOTES:
        print('WARNING', w)
    if bad:
        print('NOT CLEAN: something does not fit on its sheet:', bad)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
