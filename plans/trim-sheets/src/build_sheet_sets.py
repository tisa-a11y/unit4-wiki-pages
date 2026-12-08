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
.blk.h{margin:2px 0 6px}
.blk.h h3{font-size:13.5px;line-height:1.25;margin:0;border-bottom:1.5px solid var(--fg);padding-bottom:4px}
.blk.h .sub{margin:5px 0 0;line-height:1.35;color:var(--muted)}
.cap{margin-top:4px;font-size:11px}
h1{font-size:21px;line-height:1.15;margin:0 0 4px}
p{margin:0 0 5px}
ul,ol{margin:0;padding-left:17px}
li{margin:0 0 3px}
.lead{font-size:12.5px}
.note,.box,.card{padding-left:0;overflow-wrap:break-word}
.box .row,.note .row,.row{color:var(--muted);white-space:normal;overflow-wrap:break-word}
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
                    + ('<p><strong>Wall widths taped: 0 of ' + str(plan.n_walls) + '.</strong> Horizontal wall widths come from the October scan model or an earlier '
                       'drawing (vertical baseboard/rail datums are stated separately on each sheet).' if not plan.n_taped else
                       f'<p><strong>Wall widths taped: {plan.n_taped} of {plan.n_walls}.</strong> Each wall sheet states its horizontal width source '
                       '(scan model or note on untaped walls) separately from the vertical baseboard and rail datums.')
                    + ' A blank ( ____ ) is a number to write in from a tape.</p>'
                    f'<p>{ev("lock", "LOCKED")} / {ev("lock", "DECIDED")} ruled or delegated by the owner, with its ledger row. '
                    f'{ev("rec")} recorded in the project spec or electrical record. '
                    f'{ev("model", "SCAN")} from the October scan model, not taped. '
                    f'{ev("obs", "OBS")} seen in a photo or earlier drawing: verify on site. '
                    f'{ev("prop", "OPEN")} / {ev("prop", "STUDY")} a recommendation, working value or design study option not yet accepted, drawn dashed. '
                    f'{ev("hold")} nothing is cut or fixed there yet. {ev("unk", "WRITE IN")} a number the drawing still needs.</p></div>')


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


CIRCUIT_LOCK = ('No old-panel circuit is kept (only exceptions: laundry-closet light & smoke-detector wiring [RUL-20261207-09]): '
                'TWO shared room circuits daisy-chain room outlets from the attic spine and junction boxes '
                '(outlets do NOT each get an individual home run; unused existing plaster holes: “patch over”).')
CIRCUIT_SPLIT_REC = (f'<div class="note">{ev("rec")} Electrical record circuit split: shared room circuit <strong>#10</strong> serves Living &amp; Bedroom; '
                     'shared room circuit <strong>#17</strong> serves Dining. Standard horizontal 1-gang plate measures 4-1/2 × 2-3/4 in. '
                     '(5/8 in. clear top &amp; bottom in the 4 in. gap; exact plate style/height selection OPEN).</div>')
OUTLET_LOCK = ('Outlets: horizontal-only orientation (zero vertical receptacles) — '
               'centred in the 4 in. gap above the baseboard, or using a suitable existing opening.')
T1 = '57 pages across four individual-room PDFs (Living Room 17, Dining Room 18, Bedroom 12, Hallway 10) [RUL-20261207-23], Letter landscape, one wall per sheet, every elevation at 1/2 in. = 1 ft.'
T6 = ('when a taped wall differs from the drawn size, hold every 4 in. gap and let the frames absorb the difference (upper frames take vertical differences). '
      'A frame under 12 in. wide becomes plain wall; split threshold (over ~60 in. vs. 48 in. review threshold) stays OPEN, with named single-frame exceptions '
      'LN-U2/LN-L2 (54 in.), LS-U2 (≈65 in., matching shelf [RUL-20261207-30]), DS-U2 (≈76-1/4 in., matching buffet top [RUL-20261207-30]), and Bedroom H-B/H-E (67 in. headboard bay).')
T9 = ('one ready-made frame moulding for Living, Dining and Bedroom: try Ornamental Mouldings 589 in poplar first, 1-1/4 by 3/8 in. Hold a cut '
      'end against the original casing; it passes if it stands lower than the casing edge. If not, try House of Fara 719 the same way.')
COLOR_LOCK = 'Color-drenched white across walls, mouldings, baseboards, casings, rails and ceilings (exact white shade and sheen ladder open for owner).'
DATUM_LOCK = 'Confirmed vertical field datums: baseboard top 9-1/2 in., floor to underside of upper rail 104 in., clear wall space 94-1/2 in.'
T10 = ('exact white shade and sheen ladder for the white color-drench (flat ceiling, washable matte walls, satin enamel on woodwork and doors '
       'recommended after room-light sample boards).')
CONT_NOTE = 'A sheet whose notes or details do not fit at readable size continues on a lettered sheet (for example LR-03a).'


# ------------------------------------------------------------------------------------------------------------------
# 3. The four individual-room sets
# ------------------------------------------------------------------------------------------------------------------
def living_room():
    p = Plan('lr', 'Living Room trim plan', 'R2', 'Unit4-Living-Room-Trim-Plan-Sheets_R2_EN', 'living-room', ['living'],
             'elevations 1/2 in. = 1 ft')
    W = LDW
    p.set_walls([W[k] for k in ('LN', 'LW', 'LS')])
    n_sized = sum(len(W[k]['frames']) for k in ('LN', 'LW', 'LS'))
    cover = [
        p.blk(f'<h1>Living Room trim plan</h1><p class="lead">Picture-frame moulding in two tiers on three framed walls (LN, LS, LW), with no chair rail; '
              f'East bay wall paint only (0 frames, 0 outlets). Separate individual-room set [RUL-20261207-23], Revision R2, draft of {DRAFT}, for owner review. No concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Wall widths taped in this room', 'Every frame size is from the scan model or an earlier drawing.')
              + ' Baseboard top 9-1/2 in. confirmed; Living upper rail is 104 in. spec, pending re-tape (103-1/2 in. on fireplace photo).</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Separate individual-room trim plans for Living Room, Dining Room, Hallway and Bedroom.', 'RUL-20261207-10, RUL-20261207-23')
              + locked_line('Option A: no middle chair rail in the Living Room (0 LF chair rail); ready-made stock, zero milling.', 'RUL-20261202-01, RUL-20261202-04, RUL-20261207-17')
              + locked_line('Living south fireplace wall: taped 170 in. governs (old scan figure retired) [RUL-20261207-29]; 3 upper & 2 lower stacked frames (one ≈44-1/2 in. frame each side per row spaced 4 in. off 65 in. shelf ends, plus LS-U2 locked at ≈65 in. shelf width with 4 in. side gaps), all labelled “hold 4 in, cut to fit on site”.', 'RUL-20261207-26, RUL-20261207-27, RUL-20261207-29, RUL-20261207-30')
              + locked_line('THREE Living Room outlets total (2 on South flanking fireplace + 1 on opposite North wall; 0 in East bay), horizontal-only on one of the two shared room circuits.', 'RUL-20261207-03, RUL-20261207-33, RUL-20261207-37')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37')
              + locked_line('Confirmed baseboard top datum: 9-1/2 in. AFF (Living upper rail 104 in. spec pending re-tape below).', 'RUL-20261207-21')
              + locked_line(COLOR_LOCK + ' Static paged PDF with no concept pictures.', 'RUL-20261206-07, RUL-20261207-06, RUL-20261207-13')
              + '</div>', 'lk'),
        p.blk('<div class="box"><div class="box-t">From the room spec &amp; electrical record (not separate ledger rows)</div>'
              f'<div class="note">{ev("rec")} Lower frames 13-1/2 to 37 in., upper frames 41 to 100 in. (≈59 in. at 104 in. spec rail, pending re-tape); '
              'keep original baseboard, casings and upper rail and run new lines parallel to them as they sit; tape-fit four separate pieces per frame on the wall. '
              'Electrical record assigns shared room circuit <strong>#10</strong> to Living &amp; Bedroom (and <strong>#17</strong> to Dining); standard horizontal plate is 4-1/2 × 2-3/4 in. '
              'Whether code wall-spacing rules require more than 3 Living Room outlets is for the electrician.</div></div>'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">The owner accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line('Living north (LN) bay layout: 27 / 54 / 27 in. (1 : 2 : 1, drawn) versus three equal frames per row; plus re-taping LN (124 in. note vs ≈127-13/16 in. scan; IMG_0787 switch clash with LN-U1; L-N1 station) and LW (140 in. schematic; IMG_0789 flared head-casing ears).', 'Sheets LR-02 and LR-04.')
              + open_line('Living upper-rail height is 104 in. spec, pending re-tape (103-1/2 in. on fireplace tape photo -> ≈58-1/2 in. side uppers & ≈43-1/4 in. LS-U2); ≈8 in. clear object gap above the 48-1/4 in. shelf (LS-U2 bottom 56-1/4 in.) is a working value open for owner [RUL-20261207-28].', 'All Living sheets.')
              + open_line(T6, 'Every wall sheet, once taped.')
              + open_line(T9 + ' Also select plate style (confirming standard 2-3/4 in. plate height so oversized plates do not reduce 5/8 in. clearances) and ' + T10, 'Sheets LR-05 and LR-06.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">Wall names in the Living Room</div><p>LN: Living north (shared with Bedroom, Hall opening at west end; 1 outlet L-N1). '
              'LS: Living south (taped 170 in. fireplace wall; 2 outlets L-S1, L-S2). LW: Living west (pocket-door wall to Dining; 0 outlets). East bay window wall: paint only (0 frames, 0 outlets).</p></div>'),
        index_block(p, 17),
        p.brk('Key plan'),
        p.fig('fig-lr-key', f'<strong>Living Room key plan.</strong> North is up, drawn from the scan model. Three Living Room walls take frames ({n_sized} frames and 3 outlets total [RUL-20261207-33]): '
              'LS (solid blue: taped 170 in. governs [RUL-20261207-29], with 65 in. fireplace mantel centred at 85 in.), and LN &amp; LW (dashed blue: widths not yet taped). '
              'East bay wall is paint only (0 frames, 0 outlets). Living rail is 104 in. spec, pending re-tape (103-1/2 in. on fireplace photo).'),
    ]
    p.sheet('LR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('LR-01', 'Heights and the typical frame', [
        p.fig('fig-lr-stack', '<strong>Typical bay.</strong> 9-1/2 + 4 + 23-1/2 + 4 + ≈59 + 4 = 104 in. spec, pending re-tape (103-1/2 in. on fireplace photo -> ≈58-1/2 in. uppers). Baseboard top 9-1/2 in. confirmed [RUL-20261207-21].'),
        p.fig('fig-ld-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original casing and baseboard stand off the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size (split threshold OPEN)</div>' + open_line(T6) + '</div>'),
        p.fig('fig-ld-corner', '<strong>Typical frame corner</strong> (left) and the tape-fit order for one frame (right). The same in every room.'),
    ], cont=['Typical frame corner and tape-fit order'])
    p.wall_sheet('LR-02', 'Living north (LN): 27/54/27 vs. 3 equal frames (OPEN)', 'fig-ld-ln', W['LN'], 'LN', hold='Re-tape width, switch & L-N1')
    lr_exc_box = p.blk(
        '<div class="box open"><div class="box-t">Exceptions to the 4 in. block on Living south (two only)</div>'
        f'<div class="note">{ev("prop", "OPEN")} <strong>1. Above mantel shelf:</strong> ≈8 in. clear for objects (48-1/4 to 56-1/4 in. AFF; working value open for owner [RUL-20261207-28]).</div>'
        f'<div class="note">{ev("lock", "LOCKED")} <strong>2. Beside fireplace body below shelf:</strong> ≈7-1/8 in. clear to 58-3/4 in. body so side stiles hold 4 in. plumb off the 65 in. shelf ends [RUL-20261207-26]. All other gaps use the 4 in. block.</div></div>'
    )
    p.wall_sheet('LR-03', 'Living south (LS): fireplace wall (170 in. taped)', 'fig-ld-ls', W['LS'], 'LS', hold='Hold 4 in, cut to fit · re-tape rail',
                 extra=[lr_exc_box,
                        p.fig('fig-ld-overmantel', '<strong>Fireplace shelf-end 4 in. plumb rule &amp; LS-U2 overmantel [RUL-20261207-26..30].</strong> '
                              'Space 4 in. from the 65 in. shelf ends (≈7-1/8 in. off the 58-3/4 in. body); LS-U2 matches the 65 in. shelf width (≈65 by ≈43-3/4 in. at 56-1/4–100 in. AFF, 4 in. to side frames, ≈8 in. object gap OPEN). Rail: 104 in. spec, pending re-tape (103-1/2 in.).')],
                 cont=['Living south (LS): exceptions and overmantel detail', 'Living south (LS): overmantel detail'])
    p.wall_sheet('LR-04', 'Living west (LW): pocket-door wall', 'fig-ld-lw', W['LW'], 'LW',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket piers.</strong> Why these piers are adhesive first: a pin that is too long reaches '
                              'the sliding door. Hold 4 in. plumb off the widest flared head-casing ear (IMG_0789).')],
                 cont=['Living west (LW): pocket pier detail'])
    lr_cards = [
        p.blk('<div class="card"><div class="card-h">L-N1 — Living north (1 north outlet only)</div>'
              '<p><span class="k">For:</span> Sofa, console table and vacuum [RUL-20261207-33].</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#10</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("obs", "OBS")} Existing north-wall hole(s): <strong>seen in photo, verify</strong> (use a suitable existing opening [RUL-20261204-12], or cut a new opening in the 4 in. gap). {ev("rec")} Standard horizontal 4-1/2 × 2-3/4 in. plate (plate style OPEN). {ev("unk", "OPEN")} Reconcile 106-1/2 in. from Hall casing (2 Nov design) vs. 127 in. from Living NW corner (electrical data) vs. existing hole: ____. Unused existing plaster hole: <strong>patch over</strong>.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">L-S1 — Living south, east of fireplace</div>'
              '<p><span class="k">For:</span> Lamps, media and seating [RUL-20261207-33].</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#10</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("obs", "OBS")} Existing east-flank opening: <strong>seen in photo, verify</strong> (use existing opening if suitable, or cut new opening in 4 in. gap; 2 Nov design called east flank L3, electrical data called east L4). {ev("unk", "OPEN")} Horizontal plate; tape from east corner: ____.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">L-S2 — Living south, west of fireplace</div>'
              '<p><span class="k">For:</span> Lamps, media and seating [RUL-20261207-33]. (East bay L5 and second north outlet dropped; 0 outlets on LW pocket wall.)</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#10</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("obs", "OBS")} Existing west-flank opening: <strong>seen in photo, verify</strong> (use existing opening if suitable, or cut new opening in 4 in. gap; 2 Nov design called west flank L4, electrical data called west L3). {ev("unk", "OPEN")} Horizontal plate; tape from east corner: ____. <em>Whether code wall-spacing rules require &gt;3 Living outlets is for the electrician.</em></p></div>', 'c'),
    ]
    p.sheet('LR-05', 'Outlets: horizontal plate rule & rough-in', [
        p.fig('fig-ld-device', '<strong>Plate position (horizontal-only).</strong> Left: new opening — horizontal plate (standard 4-1/2 by 2-3/4 in., 5/8 in. clear top/bottom; plate style OPEN) centred in the 4 in. gap. Right: existing opening (seen in photo, verify; unused holes: patch over).'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37') + CIRCUIT_SPLIT_REC + '</div>', 'wide'),
        p.fig('fig-ld-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first (attic drill-down or local opening with flush patch).'),
        p.brk('Outlets: Living Room cards (L-N1, L-S1, L-S2)'),
        p.h('Three ruled Living Room outlets (L-N1, L-S1, L-S2)', 'Living Room has 3 outlets total [RUL-20261207-33]: 2 flanking the fireplace (L-S1, L-S2) and 1 on North (L-N1), on one of the two shared room circuits (REC: #10). East bay has 0 outlets. Whether spacing rules require >3 is for the electrician.'),
    ] + lr_cards, cont=['Outlets: lath-and-plaster rough-in access', 'Outlets: Living Room cards (L-N1, L-S1, L-S2)'])
    klass = {'LN': 'unverified 2 Nov note (dashed)', 'LW': 'unverified schematic (dashed)', 'LS': 'taped 170" · hold 4 in, cut to fit'}
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">Bottom → top</th>'
            '<th class="num">Outside W × H</th><th>Width basis</th></tr></thead>')
    body = ''.join(B.frame_rows(W[k], klass[k]) for k in ('LN', 'LW', 'LS'))
    wrows = ''.join(
        f'<tr><td><strong>{k}</strong></td><td class="num">{inch(W[k]["length"])}</td><td>{W[k]["source_line"]}</td>'
        + (f'<td>retired — taped 170" governs [RUL-29]</td>' if k == 'LS' else f'<td class="num">{inch(B.FACE[k])}</td>')
        + f'<td class="{"num" if W[k].get("taped") else "blank"}">{W[k].get("taped") or "____"}</td></tr>'
        for k in ('LN', 'LW', 'LS')
    )
    short = ''.join(f"<tr><td><strong>{s['name']}</strong></td><td>{s['size']}</td><td>{s['material']}</td><td>{s['check']}</td></tr>" for s in LD['shortlist'])
    lr_method = [
        f'<li>{ev("rec")} Mark each wall’s centreline. Pencil outside frame lines with a 4 in. spacer block parallel to the 9-1/2 in. baseboard and upper rail (104 in. spec, pending re-tape on Living walls). Outline in painter’s tape before cutting.</li>',
        f'<li>{ev("rec")} Four separate mitred pieces per frame, dry-fit on the wall, mitres glued, then adhesive and brads suited to lath and plaster (room spec method). Every LS fireplace-wall frame is “hold 4 in, cut to fit on site” [RUL-20261207-26].</li>',
        f'<li>{ev("hold")} <strong>Pocket piers (LW):</strong> no screws, no electrical boxes. Hold 4 in. plumb off widest flared head-casing ear (IMG_0789); use adhesive + shallow 5/8–3/4 in. pins shorter than plaster + lath, rolling doors before &amp; after.</li>',
        f'<li>{ev("rec")} Keep switches (including IMG_0787 on LN) and plates outside frames (4 in. clear where practical; never notch moulding). Patch unused existing outlet holes flush before priming.</li>',
        f'<li>{ev("rec")} Pre-1978 paint: use lead-safe containment, HEPA and wet methods whenever disturbing painted woodwork or plaster. Prime raw sticks on all faces/ends; hold topcoat until white color-drench samples are approved.</li>',
    ]
    p.sheet('LR-06', 'Living Room frame schedule', [
        p.blk(f'<p><strong>{n_sized} frames across the three framed Living Room walls (LN, LW, LS).</strong> '
              'Wall LS uses the 7 Dec taped 170 in. width (old scan figure retired [RUL-20261207-29]; LS-U2 ≈65 × ≈43-3/4 in. [RUL-20261207-30]); LN and LW are dashed unverified until taped. Living rail: 104 in. spec, pending re-tape (103-1/2 in. on fireplace photo). No order quantity is released.</p>', 'wide'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.h('Living Room wall widths and tape list', 'Taped 170 in. governs LS; LN and LW require full-wall and casing re-tape before cutting.'),
        p.blk('<table><thead><tr><th>Wall</th><th class="num">Drawn</th><th>Where the sizes come from</th><th>Scan status</th>'
              f'<th>Taped</th></tr></thead><tbody>{wrows}</tbody></table>', 'wide'),
        p.h('Stock shortlist and Living Room method'),
        p.blk(f'<table><thead><tr><th>Candidate</th><th>Recorded size</th><th>Material</th><th>Counter check</th></tr></thead><tbody>{short}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">Purchase stays with the owner.</div></div>'),
        p.blk('<ul>' + ''.join(lr_method) + '</ul>', 'wide'),
    ], cont=['Wall widths, stock shortlist and Living Room method', 'Living Room method, holds and lead-safe work'])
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
              'measurements [RUL-20261207-22, -28, -30] and 3 ruled outlets (O-1..O-3) [RUL-20261207-34, -37], for owner review. No concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Wall widths taped in this room', 'Every frame size is from the scan model.')
              + ' Vertical datums 9-1/2 in. baseboard &amp; 104 in. rail underside (94-1/2 in. clear) confirmed [RUL-20261207-21].</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Separate individual-room trim plans for Living Room, Dining Room, Hallway and Bedroom; Option A no chair rail (0 LF); ready-made stock, zero milling.', 'RUL-20261202-01, RUL-20261202-04, RUL-20261207-10, RUL-20261207-17, RUL-20261207-23')
              + locked_line('Dining south 3-bay built-in buffet field-taped: 145-11/16 in. wall tape, 76-1/4 in. top mantel (72 in. base + 2-1/8 in. overhangs) × 54-1/2 in. high (120 in. ceiling); an original upper top piece appears not to have existed. Over-buffet DS-U2 locked at ≈76-1/4 in. mantel width (4 in. to side frames); all 5 frames hold 4 in. plumb off mantel ends, “hold 4 in, cut to fit on site”.', 'RUL-20261204-22, RUL-20261206-16, RUL-20261207-22, RUL-20261207-26, RUL-20261207-28, RUL-20261207-30')
              + locked_line('THREE Dining Room outlets total (O-1 on North; O-2 & O-3 flanking South buffet; ZERO outlets on Dining Subpanel wall DW), horizontal-only on one of the two shared room circuits.', 'RUL-20261207-03, RUL-20261207-15, RUL-20261207-34, RUL-20261207-37')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK + ' Static paged PDF with no concept pictures.', 'RUL-20261206-07, RUL-20261207-06, RUL-20261207-13')
              + '</div>', 'lk'),
        p.blk('<div class="box"><div class="box-t">From the room spec &amp; electrical record (not separate ledger rows)</div>'
              f'<div class="note">{ev("rec")} Lower frames 13-1/2 to 37 in., upper frames 41 to 100 in. (59 in. tall); keep original baseboard, casings and upper rail and run new '
              'lines parallel to them as they sit; tape-fit four separate pieces per frame on the wall. Electrical record assigns shared room circuit <strong>#17</strong> to Dining '
              '(and <strong>#10</strong> to Living &amp; Bedroom); standard horizontal plate is 4-1/2 × 2-3/4 in. Whether code wall-spacing rules require >3 Dining outlets is for the electrician.</div></div>'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">The owner accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line('Dining north (DN) frame count across ≈97 in. modeled cased run: two equal 42-1/2 in. bays per row (drawn) versus three frames per row; plus wall switch clash east of Hall casing.', 'Sheet DR-02.')
              + open_line('re-tape Dining south (DS) side-gap endpoints [RUL-20261207-25] (35-3/16 L & 34-9/16 R drawn to 76-1/4 in. mantel ends -> ≈27-3/16 & ≈26-9/16 in. flanks; ≈25-1/16 & ≈24-7/16 in. if to 72 in. base); ≈8 in. clear object gap above 54-1/2 in. buffet top (DS-U2 bottom 62-1/2 in.) is a working value open for owner [RUL-20261207-28].', 'Sheet DR-04.')
              + open_line('taped stations for North outlet O-1 (recommended REC at 71-3/4 in. DN-L2 centre; ≈68-7/16 in. alternate) and South flank outlets O-2, O-3; unused existing holes patched over.', 'Sheets DR-02, DR-04 and DR-06.')
              + open_line(T6, 'Walls DN, DE and DW once taped.')
              + open_line('draw old Kitchen doorway on Dining west (DW) dashed with infill/subpanel hold; ' + T9 + ' Also plate style selection and ' + T10, 'Sheets DR-05 and DR-07.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">Wall &amp; outlet names in the Dining Room</div><p>Walls: DN (north, Hall door), DE (east, pocket-door wall to Living), '
              'DS (south, taped 3-bay built-in buffet), DW (west, window + flush 20-space Dining Subpanel; 0 outlets). Outlets: O-1 (north), O-2 (south east flank), O-3 (south west flank).</p></div>'),
        index_block(p, 18),
        p.brk('Key plan'),
        p.fig('fig-dr-key', '<strong>Dining Room key plan.</strong> North is up. Four Dining Room walls take frames: DN (1 outlet O-1), DE (0 outlets), DS (taped 76-1/4 by 54-1/2 in. '
              '3-bay built-in buffet; DS-U2 ≈76-1/4 in. locked; 2 outlets O-2, O-3) and DW (Dining Subpanel wall, 0 outlets).'),
    ]
    p.sheet('DR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('DR-01', 'Heights and the typical frame', [
        p.fig('fig-ld-stack', '<strong>Typical bay.</strong> 9-1/2 + 4 + 23-1/2 + 4 + 59 + 4 = 104. Baseboard top (9-1/2 in.) and upper-rail '
              'underside (104 in., giving 94-1/2 in. clear wall space) are owner-confirmed field datums [RUL-20261207-21].'),
        p.fig('fig-ld-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original casing and baseboard stand off '
              'the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size (split threshold OPEN)</div>' + open_line(T6) + '</div>'),
        p.fig('fig-ld-corner', '<strong>Typical frame corner</strong> (left) and the tape-fit order for one frame (right). The same in every room.'),
    ], cont=['Typical frame corner and tape-fit order'])
    p.wall_sheet('DR-02', 'Dining north (DN): 2 bays vs. 3 frames (OPEN), O-1', 'fig-ld-dn', W['DN'], 'DN', hold='Tape width, switch & O-1')
    p.wall_sheet('DR-03', 'Dining east (DE): pocket-door wall', 'fig-ld-de', W['DE'], 'DE',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket piers.</strong> Hold 4 in. plumb off widest flared head-casing ear (IMG_0789); use adhesive + shallow pins shorter than plaster + lath.')],
                 cont=['Dining east (DE): pocket pier detail'])
    ds = W['DS']
    entry = ''.join(
        f'<tr><td><strong>{m["n"]}</strong></td><td>{m["name"]}</td><td>{m["span"]}</td>'
        + (f'<td class="num"><strong>{m["val"]}</strong></td>' if m.get("val") else '<td class="blank">____</td>')
        + '</tr>'
        for m in ds['entry_list']
    )
    dr_exc_box = p.blk(
        '<div class="box open"><div class="box-t">Exceptions to the 4 in. block on Dining south (two only)</div>'
        f'<div class="note">{ev("prop", "OPEN")} <strong>1. Above buffet top:</strong> ≈8 in. clear for objects (54-1/2 to 62-1/2 in. AFF; working value open for owner [RUL-20261207-28]).</div>'
        f'<div class="note">{ev("lock", "LOCKED")} <strong>2. Beside cabinet base below mantel:</strong> ≈6-1/8 in. clear to 72 in. base so side stiles hold 4 in. plumb off the 76-1/4 in. mantel ends [RUL-20261207-26]. All other gaps use the 4 in. block.</div></div>'
    )
    p.wall_sheet('DR-04', 'Dining south (DS): 3-bay built-in buffet (taped)', 'fig-ld-ds', ds, 'DS', hold='Re-tape side-gap edges [RUL-25]',
                 extra=[dr_exc_box,
                        p.h('Field-taped dimensions & remaining write-ins [RUL-20261207-22, -28, -30]', 'Taped numbers are printed; gap-edge confirmation, baseboard stops and O-2/O-3 stations remain blanks.'),
                        p.blk('<table><thead><tr><th>Name</th><th>What it is</th><th>From where to where</th><th class="num">Value</th></tr></thead>'
                              f'<tbody>{entry}</tbody></table>', 'wide'),
                        p.h('How the taped numbers size the 5 frames (DS-U2 locked; flank gap edge to re-tape)', 'All 5 frames labelled “hold 4 in, cut to fit on site”.'),
                        p.blk('<ol>'
                              '<li><strong>Side flanks (working assumption to re-tape [RUL-20261207-25]):</strong> Left 35-3/16 − 8 = <strong>≈27-3/16 in.</strong> (DS-L1, DS-U1); Right 34-9/16 − 8 = <strong>≈26-9/16 in.</strong> (DS-L3, DS-U3), holding 4 in. plumb off the 76-1/4 in. mantel ends and ≈6-1/8 in. off the 72 in. base (sum 146 in., within 5/16 in. of 145-11/16 in. tape; ≈25-1/16 &amp; ≈24-7/16 in. if gaps ran to base).</li>'
                              '<li><strong>Over-buffet frame (DS-U2 — LOCKED width [RUL-20261207-30]):</strong> Matches 76-1/4 in. buffet top = <strong>≈76-1/4 in. wide</strong> (4 in. horizontal gap to DS-U1 &amp; DS-U3); bottom at 54-1/2 + 8 = <strong>62-1/2 in.</strong> to <strong>100 in.</strong> (<strong>≈37-1/2 in. high</strong>; ≈8 in. object gap working value OPEN [RUL-20261207-28]; an original top piece appears not to have existed).</li>'
                              '<li><strong>Re-tape before cutting [RUL-20261207-25]:</strong> Re-measure left &amp; right gaps to BOTH 76-1/4 in. mantel ends AND 72 in. cabinet sides, plus 72 in. body and full wall at one height.</li>'
                              '</ol>')],
                 cont=['Dining south (DS): taped sizes and sizing rule'])
    p.wall_sheet('DR-05', 'Dining west (DW): window and Subpanel wall', 'fig-ld-dw', W['DW'], 'DW', hold='Doorway & Subpanel on hold',
                 extra=[p.fig('fig-ld-subpanel', '<strong>Dining Subpanel bay (DW-U1 on HOLD).</strong> Cover reads inside unbroken frame DW-U1 after doorway infill closes. Zero outlets on this wall [RUL-20261207-15].')],
                 cont=['Dining west (DW): notes and Subpanel detail', 'Dining west (DW): Subpanel detail'])
    dr_cards = [
        p.blk('<div class="card"><div class="card-h">O-1 — Dining north (1 north outlet only)</div>'
              '<p><span class="k">For:</span> Sideboard, serving and vacuum across the ≈97 in. (≈8 ft 1 in.) clear cased run [RUL-20261207-34].</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#17</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("rec")} Recommended station: <strong>71-3/4 in.</strong> (centred under DN-L2, drawn); alternate: <strong>≈68-7/16 in.</strong> from casing edge (converted from 118 in. east of Dining NW corner). {ev("obs", "OBS")} Existing north-wall hole(s): <strong>seen in photo, verify</strong>. {ev("unk", "OPEN")} Exact station to tape: ____ (standard 4-1/2 × 2-3/4 in. horizontal plate; plate style OPEN). Unused existing plaster hole: <strong>patch over</strong>.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">O-2 — Dining south, east of built-in buffet</div>'
              '<p><span class="k">For:</span> Buffet appliances, serving and lamp [RUL-20261207-34].</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#17</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("obs", "OBS")} Any existing east-flank opening: <strong>seen in photo, verify</strong> (use existing opening if suitable, or cut new opening in 4 in. gap clear of 72 in. buffet base). {ev("unk", "OPEN")} Horizontal plate; tape from SE corner: ____.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">O-3 — Dining south, west of built-in buffet</div>'
              '<p><span class="k">For:</span> Buffet appliances, serving and lamp [RUL-20261207-34]. (ZERO outlets on Dining Subpanel wall DW [RUL-20261207-15]; 0 on DE pocket wall.)</p>'
              f'<p><span class="k">Circuit:</span> {ev("lock", "LOCKED")} new 12/2 cable daisy-chained on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]). {ev("rec")} Electrical record assigns circuit <strong>#17</strong>.</p>'
              f'<p><span class="k">Opening &amp; station:</span> {ev("obs", "OBS")} Any existing west-flank opening: <strong>seen in photo, verify</strong> (use existing opening if suitable, or cut new opening in 4 in. gap clear of 72 in. buffet base). {ev("unk", "OPEN")} Horizontal plate; tape from SW corner: ____. <em>Whether code wall-spacing rules require &gt;3 Dining outlets is for the electrician.</em></p></div>', 'c'),
    ]
    p.sheet('DR-06', 'Outlets: horizontal plate rule & rough-in', [
        p.fig('fig-dr-device', '<strong>Plate position (horizontal-only).</strong> Left: new opening — horizontal plate (standard 4-1/2 by 2-3/4 in., 5/8 in. clear top/bottom; plate style OPEN) centred in the 4 in. gap. Right: existing opening (seen in photo, verify; unused holes: patch over).'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line('Zero outlets on the Dining Subpanel wall (DW) [RUL-20261207-15].', 'RUL-20261207-15')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37') + CIRCUIT_SPLIT_REC + '</div>', 'wide'),
        p.fig('fig-ld-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first (attic drill-down or local opening with flush patch).'),
        p.brk('Outlets: Dining Room cards (O-1, O-2, O-3)'),
        p.h('Three ruled Dining Room outlets (O-1..O-3)', 'Dining Room has 3 outlets total [RUL-20261207-34]: O-1 on North, O-2 & O-3 flanking South buffet, on one of the two shared room circuits (REC: #17), and 0 on DW / DE. Whether spacing rules require >3 is for the electrician.'),
    ] + dr_cards, cont=['Outlets: lath-and-plaster rough-in access', 'Outlets: Dining Room cards (O-1, O-2, O-3)'])
    klass = {'DN': 'scan model (97" exact · 2 vs 3 OPEN)', 'DE': 'scan model (IMG_0789 ear)', 'DS': 'taped buffet · re-tape side gaps', 'DW': 'scan model (doorway hold)'}
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">Bottom → top</th>'
            '<th class="num">Outside W × H</th><th>Width basis</th></tr></thead>')
    body = ''.join(B.frame_rows(W[k], klass[k]) for k in ('DN', 'DE', 'DS', 'DW'))
    wrows = ''.join(
        f'<tr><td><strong>{k}</strong></td><td class="num">{"146\" working sum" if k == "DS" else inch(W[k]["length"])}</td>'
        f'<td>{"Field-taped 145-11/16 in. full wall governs DS [RUL-20261207-22] (~1 in. shorter than the ≈146-5/8 in. traced scan face / 146-11/16 in. SPEC model baseline, superseded on DS); frames drawn on 146 in. mantel-end working sum (35-3/16 + 76-1/4 + 34-9/16 = 146 in., 5/16 in. over tape [RUL-20261207-25]) pending side-gap endpoint re-tape." if k == "DS" else W[k]["source_line"]}</td>'
        + (f'<td>≈146-5/8" scan (superseded by 145-11/16" tape)</td>' if k == 'DS' else f'<td class="num">{inch(B.FACE[k])}</td>')
        + f'<td class="{"num" if W[k].get("taped") else "blank"}">{W[k].get("taped") or "____"}</td></tr>'
        for k in ('DN', 'DS', 'DE', 'DW')
    )
    short = ''.join(f"<tr><td><strong>{s['name']}</strong></td><td>{s['size']}</td><td>{s['material']}</td><td>{s['check']}</td></tr>" for s in LD['shortlist'])
    dr_method = [
        f'<li>{ev("rec")} Mark each wall’s centreline. Pencil outside frame lines with a 4 in. spacer block parallel to the confirmed 9-1/2 in. baseboard and 104 in. upper rail [RUL-20261207-21]. Outline in painter’s tape before cutting.</li>',
        f'<li>{ev("rec")} Four separate mitred pieces per frame, dry-fit on the wall, mitres glued, then adhesive and brads suited to lath and plaster (room spec method). All 5 DS buffet-wall frames are “hold 4 in, cut to fit on site” [RUL-20261207-26].</li>',
        f'<li>{ev("hold")} <strong>Dining south (DS, taped 76-1/4 × 54-1/2 in. buffet):</strong> re-tape left &amp; right side gaps to BOTH mantel ends and 72 in. base before cutting [RUL-20261207-25]; hold salvaged baseboard piece until its origin is traced.</li>',
        f'<li>{ev("hold")} <strong>Pocket piers (DE):</strong> no screws, no electrical boxes; hold 4 in. plumb off widest flared head-casing ear (IMG_0789), use adhesive + shallow 5/8–3/4 in. pins, and roll doors before &amp; after.</li>',
        f'<li>{ev("hold")} <strong>Dining Subpanel wall (DW):</strong> side-entry notch and old Kitchen doorway infill stay on hold until service/breaker details clear; fit DW-U1 and DW-L1 only after closure. Zero outlets on DW [RUL-20261207-15].</li>',
        f'<li>{ev("rec")} Keep switches (including DN switch east of Hall casing) outside frames; patch unused existing outlet holes flush; follow pre-1978 lead-safe HEPA/wet rules and hold topcoat until white color-drench samples are approved.</li>',
    ]
    p.sheet('DR-07', 'Dining Room frame schedule', [
        p.blk(f'<p><strong>{n_sized} frames across the four Dining Room walls (DN, DE, DS, DW).</strong> '
              'Wall DS reflects the taped 76-1/4 × 54-1/2 in. 3-bay built-in buffet (DS-U2 locked at ≈76-1/4 × ≈37-1/2 in. [RUL-20261207-30]; flanks pending side-gap edge re-tape [RUL-20261207-25]); DW doorway frames wait on infill closure. No quantity is released.</p>', 'wide'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.h('Dining Room wall widths and tape list', 'Wall DS buffet is field-taped (re-tape side-gap endpoints); walls DN, DE and DW await field tape.'),
        p.blk('<table><thead><tr><th>Wall</th><th class="num">Drawn</th><th>Where the sizes come from</th><th class="num">Scan model run</th>'
              f'<th>Taped</th></tr></thead><tbody>{wrows}</tbody></table>', 'wide'),
        p.h('Stock shortlist and Dining Room method'),
        p.blk(f'<table><thead><tr><th>Candidate</th><th>Recorded size</th><th>Material</th><th>Counter check</th></tr></thead><tbody>{short}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">Purchase stays with the owner.</div></div>'),
        p.blk('<ul>' + ''.join(dr_method) + '</ul>', 'wide'),
    ], cont=['Wall widths, stock shortlist and Dining Room method', 'Dining Room method, holds and lead-safe work'])
    return p


def bedroom():
    p = Plan('br', 'Bedroom trim plan', 'R3', 'Unit4-Bedroom-Trim-Plan-Sheets_R3_EN', 'bedroom', ['bedroom'], 'elevations 1/2 in. = 1 ft')
    A, Cw = BEDW['A'], BEDW['C']
    p.set_walls([A, Cw])
    cover = [
        p.blk(f'<h1>Bedroom trim plan</h1><p class="lead">Picture-frame moulding with a 2 in. middle chair rail on Walls A and C (3 ruled outlets: B1, B2 bedside + B3 opposite bed). Revision R3, '
              f'draft of {DRAFT}, for owner review. This is the plan alone: no concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> '
              + p.measured('Wall widths taped in this room', 'Horizontal wall widths come from the October scan model.')
              + ' Vertical datums 9-1/2 in. baseboard &amp; 104 in. rail underside (94-1/2 in. clear) confirmed [RUL-20261207-21].</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked: printed as accepted</div>'
              + locked_line('Option B with a 2 in. middle chair rail in the Bedroom; ready-made stock, zero milling.', 'RUL-20261202-01, RUL-20261202-04')
              + locked_line('THREE Bedroom outlets total (B1 & B2 new openings beside bed on North Wall A + B3 opposite bed on South Wall C using the 1 existing Bedroom outlet opening [RUL-20261207-41]; 0 centreline, 0 bay/closet), horizontal-only taking new 12/2 cable on one of the two shared room circuits.', 'RUL-20261207-03, RUL-20261207-35, RUL-20261207-37, RUL-20261207-41')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK + ' Static paged PDF with no concept pictures.', 'RUL-20261206-07, RUL-20261207-06, RUL-20261207-13')
              + '</div>', 'lk'),
        p.blk('<div class="box"><div class="box-t">From the room spec &amp; electrical record (not separate ledger rows)</div>'
              f'<div class="note">{ev("rec")} Frames and 2 in. chair rail (35–37 in. AFF) on Walls A and C only (upper frames 41–100 in. = 59 in.; Wall C chain 4 + 30-13/16 + 4 + 43 + 4 + 30-13/16 + 4 = 120-5/8 in.); '
              'follow retained baseboard and upper rail as they sit; tape-fit four pieces per frame on the wall. Electrical record assigns shared room circuit <strong>#10</strong> to Bedroom &amp; Living (and <strong>#17</strong> to Dining); '
              f'standard horizontal plate is 4-1/2 × 2-3/4 in. {ev("obs", "OBS")} Wall C baseboard hole (~5 in. AFF): seen in photo, verify. Whether code wall-spacing rules require >3 Bedroom outlets is for the electrician.</div></div>'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">The owner accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line('whether to install or omit lower centre frame H-E (67 × 17-1/2 in., drawn dashed) behind the bed on Wall A, and exact taped horizontal stations for outlets B1, B2 and B3 (____).', 'Sheets BR-02, BR-03 and BR-04.')
              + open_line(T6, 'Sheets BR-02 and BR-03, once taped.')
              + open_line(T9 + ' Also plate style selection and ' + T10, 'Sheet BR-04.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-bed-legend', 'Line styles, outlet symbols and evidence tags used on the sheets.'),
        p.blk('<div class="box"><div class="box-t">How to stand</div><p>Stand at the bay windows facing the door. Wall A is on your right, '
              'Wall C on your left. Each wall is drawn as you see it standing in the room facing it.</p></div>'),
        index_block(p, 14),
        p.brk('Key plan'),
        p.fig('fig-bed-key', '<strong>Key plan.</strong> North is up; outline from the scan model. Wall A is the north (headboard) wall (2 bedside outlets B1, B2); its '
              'layout starts at the closet-niche opening line. Wall C is the south wall shared with Living (1 opposite-wall outlet B3). Walls B (bay) and D (entry/closet) take no new trim and no outlets.'),
    ]
    p.sheet('BR-00', 'Cover: status, locked decisions, open items', cover)
    p.sheet('BR-01', 'Heights and details', [
        p.fig('fig-bed-stack', '<strong>Typical bay.</strong> Right: heights above the floor and each piece. Left: the same marks measured up '
              'from the confirmed 9-1/2 in. baseboard top to the confirmed 104 in. upper rail (94-1/2 in. wall space [RUL-20261207-21]). 9-1/2 + 4 + 17-1/2 + 4 + 2 + 4 + 59 + 4 = 104.'),
        p.fig('fig-bed-proj', '<strong>At the trim counter.</strong> What to hold together. How far the original trim stands off the wall is not on record.'),
        p.blk('<div class="box open"><div class="box-t">When a taped wall is not the drawn size (split threshold OPEN)</div>' + open_line(T6) + '</div>'),
        p.fig('fig-bed-railends', '<strong>Rail ends in plan.</strong> Left: Wall A at the niche opening line. Right: the three inside-corner ends.'),
        p.fig('fig-bed-scarf', '<strong>Rail lengths.</strong> Both rail runs exceed 8 ft stock. One 12 ft length per wall avoids a joint; if scarfed, place lap inside a dashed “4 in. gap” reveal zone between frames.'),
        p.blk(note('{{rec}} B3 now names the opposite-wall outlet (older papers used B3 for the dropped centre-line outlet).'), 'wide'),
        p.brk('Typical frame corner and tape-fit order'),
        p.fig('fig-bed-corner', '<strong>Typical frame corner</strong> (left). Schedule sizes are outside long point to outside long point. '
              'Right: the tape-fit order for one frame.'),
    ], cont=['Rail ends and rail lengths', 'Typical frame corner and tape-fit order', 'Details, continued'])
    p.wall_sheet('BR-02', 'Wall A: north, headboard wall (B1, B2 bedside)', 'fig-bed-a', A, 'BED-A', cont=['Wall A: notes'])
    p.wall_sheet('BR-03', 'Wall C: south, shared with Living (B3 opposite bed)', 'fig-bed-c', Cw, 'BED-C', cont=['Wall C: notes'])
    head = ('<thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">From centre line</th>'
            '<th class="num">Bottom → top</th><th class="num">Outside W × H</th></tr></thead>')
    body = B.frame_rows(A, cl=True) + B.frame_rows(Cw, cl=True)
    n = len(A['frames']) + len(Cw['frames'])
    p.sheet('BR-04', 'Outlets: horizontal plate rule & rough-in', [
        p.fig('fig-bed-outlet', '<strong>Plate position (horizontal-only).</strong> All room receptacles use a horizontal plate (standard 4-1/2 by 2-3/4 in.; plate style OPEN) — '
              'centred in the 4 in. gap above the baseboard (B1, B2), or using the 1 existing Bedroom opening [RUL-20261207-41] (B3 baseboard hole seen in photo, verify) taking new 12/2 cable on shared room circuit (REC: #10). Moulding is never notched.'),
        p.blk('<div class="box lock">' + locked_line(OUTLET_LOCK, 'RUL-20261204-10, RUL-20261204-12, RUL-20261207-03')
              + locked_line('1 Bedroom spot (B3 on Wall C) uses an existing opening [RUL-20261207-41], taking new 12/2 cable on the shared room circuit (exact horizontal station OPEN: ____).', 'RUL-20261207-35, RUL-20261207-41')
              + locked_line(CIRCUIT_LOCK, 'RUL-20261207-32, RUL-20261207-37') + CIRCUIT_SPLIT_REC + '</div>', 'wide'),
        p.fig('fig-bed-access', '<strong>Rough-in and the trim.</strong> The outlet and its bay are located first (attic drill-down or local opening with flush patch).'),
        p.brk('Outlets: Bedroom cards (B1, B2, B3)'),
        p.h('Three ruled Bedroom outlets (B1, B2, B3)', 'Bedroom has 3 outlets total [RUL-20261207-35, -41]: 2 new bedside openings on Wall A (B1, B2) and 1 existing opening opposite on Wall C (B3, seen in photo, verify), on one of the two shared room circuits (REC: #10). Centreline & bay/closet outlets dropped; unused holes: patch over.'),
    ] + outlet_cards(p, 'Bedroom') + [
        p.brk('Frame schedule'),
        p.h('Frame schedule', f'{n} frames on two walls (Wall C holds 4 in. end margins: 4 + 30-13/16 + 4 + 43 + 4 + 30-13/16 + 4 = 120-5/8 in.; Wall A H-E behind bed OPEN). From scan model; tape before cutting. No quantity is released.'),
        p.blk(f'<table>{head}<tbody>{body}</tbody></table>', 'wide'),
        p.blk('<div class="box open">' + open_line(T9) + '<div class="note">Purchase stays with the owner.</div></div>'),
    ], cont=['Outlets: lath-and-plaster rough-in access', 'Outlets: Bedroom cards (B1, B2, B3)', 'Frame schedule', 'Frame schedule, continued'])
    return p


def hallway():
    p = Plan('h', 'Hallway trim plan (three faces)', 'R4', 'Unit4_Hallway_Three-Wall_Design-Review-Sheets_R4_EN', 'hallway', ['hall'],
             'elevations 1/2 in. = 1 ft')
    W = HALLW
    p.set_walls([W['E'], W['L'], W['R']])
    recorded = re.search(r'<div class="callout[^"]*">\s*<div class="callout-title">What is recorded</div>(.*?)</div>', page_of('Hallway'), flags=re.S).group(1)
    names = re.search(r'<div class="callout[^"]*">\s*<div class="callout-title">Names</div>(.*?)</div>', page_of('Hallway'), flags=re.S).group(1)
    T4_OPEN = ('Face L frames-on-piers: (1) L-P2 only (recommended), (2) L-P3 only, or (3) both L-P2 & L-P3 (unframed pier is rail only, never called plain since L-P3 ≈18-5/8 in. > 12 in.); '
               'Face E single vs. double outline; narrow end piers L-P1 & Face R west pier.')
    elec_flags = (
        f'<div class="note">{ev("rec", "ELECTRICIAN")} <strong>Neutral flags on H1:</strong> '
        '(a) <code>CEC 210.52(H)</code> requires a hallway ≥10 ft receptacle (if Bath #13 is refused under <code>210.11(C)(3)</code>, re-feed H1 from a room circuit, never drop); '
        '(b) <code>AFCI</code> check (<code>210.12(A)</code>); (c) Bath GFCI <code>LINE</code> vs. <code>LOAD</code> side.</div>'
    )
    cover = [
        p.blk(f'<h1>Hallway trim plan</h1><p class="lead">Three hallway faces with decided 2-1/2 in. gallery rail at 38-1/2–41 in. AFF (HX-41, 21 in. lower frames 13-1/2–34-1/2 in., empty gallery 41–104 in. [RUL-20261207-42, -43]) and 1 ruled outlet H1 on open Bathroom wall (Face L, Bath #13). Rev R4, {DRAFT}, '
              'owner review. No concept pictures.</p>'
              '<p><strong>Not a cut, order or install release.</strong> Rail height decided; pier/outline choices &amp; taped spans open. '
              + p.measured('Wall faces taped in this room', 'Horizontal face widths come from the October scan model.')
              + ' Datums 9-1/2 in. base &amp; 104 in. rail confirmed [RUL-20261207-21].</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Locked &amp; decided: printed as accepted</div>'
              + locked_line('Buy ready-made stock; no in-house milling: “we will buy, no milling”.', 'RUL-20261202-04')
              + locked_line('Hallway gallery rail decided (owner delegated, designer recommendation): 2-1/2 in. rail at 38-1/2–41 in. AFF (HX-41, rail top on shared 41 in. upper-frame line), 21 in. lower frames 13-1/2–34-1/2 in. AFF, empty gallery 41–104 in. (retiring 39-1/2–42 R3 study, HX-B & HX-37).', 'RUL-20261207-41, RUL-20261207-42, RUL-20261207-43')
              + locked_line('ONE Hallway outlet (H1, vacuum & nightlight), horizontal in 4 in. band on open Bathroom wall (Face L), fed from Bathroom circuit (REC: #13; 0 old-panel circuits kept). SEQUENCING: rough in H1 box & 12/2 BEFORE Bathroom wall closes.', 'RUL-20261207-03, RUL-20261207-32, RUL-20261207-36, RUL-20261207-37, RUL-20261207-38')
              + locked_line(DATUM_LOCK, 'RUL-20261207-21')
              + locked_line(COLOR_LOCK + ' Static paged PDF, no concept pictures.', 'RUL-20261206-07, RUL-20261207-06, RUL-20261207-13')
              + '</div>', 'lk'),
        p.blk(f'<div class="box"><div class="box-t">What is on record &amp; electrician flags</div>{recorded}{elec_flags}</div>'),
        p.blk('<div class="box open"><div class="box-t">Open items: each is drawn to its recommendation and marked OPEN</div><p class="who">The owner accepts or changes each one. Nothing is cut, ordered or installed from an open item.</p>'
              + open_line(T1 + ' ' + CONT_NOTE, 'All sheets.')
              + open_line(T4_OPEN, 'Sheets H-01, H-02, H-02a and H-03.')
              + open_line('exact pier & taped station for H1 on Face L before Bath wall closes; Face R switch-height wire box (≈3–7 in. above 41 in. rail) on HOLD for electrician.', 'Sheets H-02 and H-03.')
              + open_line(T6 + ' Also ' + T9 + ' And ' + T10, 'All faces, once taped.') + '</div>', 'op'),
        p.brk('How to read these sheets; sheet list'),
        how_to_read(p),
        p.fig('fig-hall-legend', 'Line styles, outlet symbols and evidence tags.'),
        p.blk(f'<div class="box"><div class="box-t">Names</div>{names}</div>'),
        index_block(p, 12),
        p.brk('Key plan'),
        p.fig('fig-hall-key', '<strong>Key plan.</strong> North is up, from the scan model. E (≈40-9/16 in.) is seen from Door 4. L (145-1/2 in. exact segment sum) carries the Bath and '
              'Laundry doors and Hallway outlet H1 (on Bath circuit #13, before Bath wall closes). R spans 151-5/8 in. total: ≈106-5/16 in. dashed blank run to Dining-door east jamb + 33-11/16 in. Dining door + ≈11-5/8 in. west pier to P5.'),
    ]
    p.sheet('H-00', 'Cover: status, locked decisions, open items', cover)
    p.wall_sheet('H-01', 'Face E: entry face (≈32-9/16 × 21 in. provisional)', 'fig-hall-e', W['E'], 'HALL-E', hold='Rail 38-1/2–41 · outline OPEN',
                 extra=[p.fig('fig-hall-ends', '<strong>Rail ends.</strong> How the decided 2-1/2 in. rail (38-1/2–41 in.) could end at a retained casing, and how it could turn or stop '
                              'at the projecting corner P0. Each depends on measured casing edges and the chosen profile.')],
                 cont=['Face E: rail ends and corners'])
    cmp_t = re.findall(r'<table.*?</table>', section('Hallway', 'face-l'), flags=re.S)[0]
    cmp_t = re.sub(r'<table[^>]*>', '<table>', cmp_t)
    p.wall_sheet('H-02', 'Face L: doorway wall (L-P2 / L-P3 / both OPEN) & H1', 'fig-hall-l', W['L'], 'HALL-L', hold='H1 before Bath wall closes',
                 extra=[p.fig('fig-hall-l2', '<strong>Option 2 (L-P3 only; Option 3 frames both L-P2 &amp; L-P3).</strong> Frame on east pier L-P3 (≈18-5/8 × 21 in. after 2 in. symbol; ≈20-5/8 × 21 in. pre-casing) with L-P2 unframed (rail only). H1 remains on open Bath wall.'),
                        p.h('Three OPEN Face-L choices compared (at decided 21 in. frame height)'),
                        p.blk(cmp_t, 'wide')],
                 cont=['Face L: three OPEN pier choices compared'])
    p.wall_sheet('H-03', 'Face R: long south wall (zero outlets; wire box HOLD)', 'fig-hall-r', W['R'], 'HALL-R', hold='Wire box HOLD · 0 outlets', cont=['Face R: notes'])
    hall_takeoff_tbl = (
        '<table><thead><tr><th>Open Face-L Choice (at 21 in. H, 13-1/2–34-1/2 in. AFF)</th><th class="num">2-1/2 in. Rail (38-1/2–41 in.)</th>'
        '<th class="num">1-1/4 in. Frames (Single E-1, after 2 in. sym.)</th><th class="num">1-1/4 in. Frames (Double E-1: sym. / pre-casing)</th>'
        '<th class="num">8-ft Frame Sticks (Single E-1, kerf solver)</th></tr></thead><tbody>'
        '<tr><td><strong>Option 1 (REC, OPEN): L-P2 only</strong> (5 frames; L-P3 rail only)</td><td class="num">19.66 LF gross (18.83 LF sym.)</td>'
        '<td class="num"><strong>43.90 LF</strong></td><td class="num">51.49 LF / 52.66 LF</td><td class="num">7 sticks (provisional)</td></tr>'
        '<tr><td><strong>Option 2 (OPEN): L-P3 only</strong> (5 frames; L-P2 rail only)</td><td class="num">19.66 LF gross (18.83 LF sym.)</td>'
        '<td class="num"><strong>40.75 LF</strong></td><td class="num">48.35 LF / 49.18 LF</td><td class="num">6 sticks (provisional)</td></tr>'
        '<tr><td><strong>Option 3 (OPEN): Both L-P2 &amp; L-P3</strong> (6 frames)</td><td class="num">19.66 LF gross (18.83 LF sym.)</td>'
        '<td class="num"><strong>50.50 LF</strong></td><td class="num">58.10 LF / 59.61 LF</td><td class="num">7 sticks (provisional)</td></tr>'
        '</tbody></table>'
    )
    p.sheet('H-04', 'Decided 38-1/2–41 in. gallery rail (HX-41) & takeoff', [
        p.fig('fig-hall-hx', '<strong>Decided Hallway gallery band (HX-41) aligned with neighbouring doorways [RUL-20261207-42, -43].</strong> '
              'Hallway 2-1/2 in. chair rail sits at 38-1/2–41 in. AFF so its top meets the shared 41 in. upper-frame line of Living/Dining and Bedroom; lower frames run 13-1/2–34-1/2 in. (21 in. tall), leaving a clear 63 in. upper gallery (41–104 in.).'),
        p.blk('<div class="box lock">'
              + locked_line('Hallway chair rail decided (owner delegated, designer recommendation): 2-1/2 in. rail at 38-1/2 to 41 in. AFF (HX-41), lower frames 13-1/2 to 34-1/2 in. AFF (21 in. tall), empty upper gallery above 41 in. Superseded: R3 39-1/2–42 in. study, HX-B and HX-37.', 'RUL-20261207-41, RUL-20261207-42, RUL-20261207-43')
              + f'<div class="note">{ev("rec")} Never pool the Hallway’s <strong>2-1/2 in.</strong> chair rail (19.66 LF gross / 18.83 LF symbol-net) with the Bedroom’s <strong>2 in.</strong> chair rail (20.23 LF). Hold stick orders until finished casing-to-casing spans are taped and open pier/outline/profile choices lock.</div></div>'),
        p.brk('HX-41 provisional moulding takeoff'),
        p.h('Updated Hallway HX-41 moulding takeoff (21 in. lower frames; hold orders until taped)', 'Model-proxy linear feet across the three OPEN Face-L pier choices and single vs. double E-1 outline (+7.60 LF inner outline).'),
        p.blk(hall_takeoff_tbl, 'wide'),
        p.blk('<div class="box open">' + open_line(T4_OPEN, 'Sheets H-01, H-02, H-02a and H-03.')
              + open_line(T9 + ' Purchase stays with the owner.', 'All faces, once taped.') + '</div>'),
    ], cont=['HX-41 provisional moulding takeoff'])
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
