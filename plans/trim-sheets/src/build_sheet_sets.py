#!/usr/bin/env python3
"""Paged Builder Plan sheet sets for the four Unit 4 trim rooms:
Living Room (R3), Dining Room (R3), Bedroom (R4), and Hallway (R5).

Letter landscape, one sheet per page, title block on every sheet, every elevation at 1/2 in. = 1 ft,
lettering 8 pt or larger, static HTML with inline SVG (no scripts or external assets).

    python3 -B src/build_sheet_sets.py --refit --pdf
"""
import base64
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
import time

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))

import trimdraw as T  # noqa: E402

COLW = 496
BODY_W, BODY_H = 1008, 702
SHOW = {'bed-legend': 0.94, 'ld-legend': 0.94, 'hall-legend': 0.94, 'bed-outlet': 0.91}
T.PRINT = dict(scale=4.0, min_font=10.67, scale_label='1/2 in. per 1 ft', show=SHOW)

import pagekit  # noqa: E402
import build_trim_update as B  # noqa: E402
from pagekit import ev  # noqa: E402
from trimdraw import inch  # noqa: E402

ISSUE_DATE = '17 Dec 2026'
ADDRESS = '1231 11th Ave, Unit 4'
FACE_WORD = {'N': 'north', 'S': 'south', 'E': 'east', 'W': 'west'}
CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))
WARN = []
LAYOUT_FILE = SRC / 'data' / 'sheet-layout.json'
OUT = ROOT / 'trim-update' if (ROOT / 'trim-update').is_dir() else ROOT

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


def mini_key(face=None, room=None):
    """Key plan for the title block: north up, the room tinted, the wall on this sheet in red with view direction."""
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
        if face == 'DW':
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
    return f'<div class="note">{ev("prop", "OPEN")} {text}{w}</div>'


def locked_line(text):
    return f'<div class="note">{ev("lock", "LOCKED")} {text}</div>'


def decided_line(text):
    return f'<div class="note">{ev("lock", "DECIDED")} {text}</div>'


def check_wall(plan_name, w):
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
            say(f'"chain_edges" should rise from 0 to wall length {L}; it is {ce[0]} to {ce[-1]}')


class Plan:
    def __init__(self, code, name, rev, stem, folder, rooms):
        self.code, self.name, self.rev, self.stem, self.folder, self.rooms = code, name, rev, stem, folder, rooms
        self.blocks, self.specs = {}, []
        self.n_taped, self.n_walls = 0, 0

    def set_walls(self, walls):
        self.n_taped, self.n_walls = sum(1 for w in walls if w.get('taped')), len(walls)
        for w in walls:
            check_wall(self.name, w)

    def blk(self, inner, cls='txt'):
        bid = f'{self.code}-b{len(self.blocks) + 1}'
        self.blocks[bid] = f'<div class="blk {cls}" id="{bid}">{inner}</div>'
        return bid

    def brk(self, title):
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
                               tb_cont=self.title_block(wall, face, hold, 'Details and schedules: sizes as written', bar=False)))

    def title_block(self, wall, face, hold, scale, bar=True):
        if wall:
            ld = wall['left_dir'].capitalize()
            rd = wall['right_dir'].capitalize()
            sub = f"Facing {FACE_WORD[wall['facing']]} · Left: {ld}, Right: {rd}"
        else:
            sub = 'Walls drawn face on, standing inside the room.'
        draw_bar, bar = bar, ''
        if wall and draw_bar:
            bar = ('<svg xmlns="http://www.w3.org/2000/svg" width="132" height="23" viewBox="0 0 132 23" style="display:block;margin-top:1px">'
                   '<rect x="8" y="3" width="48" height="4" fill="#1d2326"/><rect x="56" y="3" width="48" height="4" fill="#fff" stroke="#1d2326" stroke-width="1"/>'
                   + ''.join(f'<line x1="{8 + 48 * i}" y1="1" x2="{8 + 48 * i}" y2="9" stroke="#1d2326" stroke-width="1"/>'
                             f'<text x="{8 + 48 * i}" y="18.5" font-size="10.67" text-anchor="middle" fill="#1d2326" '
                             f'font-family="{T.FONT}">{i}{" ft" if i == 2 else ""}</text>' for i in range(3)) + '</svg>')
        scale = scale or ('Scale 1/2 in. per 1 ft at 100% print' if wall else 'Details and tables: sizes as written')
        return (f'<div class="tb"><div class="tb-key">{mini_key(face, self.rooms)}</div>'
                f'<div class="tb-main"><div class="tb-proj">{ADDRESS} · {self.name} · Builder Plan</div><div class="tb-title">§TITLE§</div>'
                f'<div class="tb-sub">{sub}</div></div>'
                f'<div class="tb-status"><div class="tb-st">Builder Plan · Field-tape check</div><div>Tape untaped spans before cutting sticks.</div>'
                f'<div class="tb-hold">{hold}</div></div>'
                f'<div class="tb-rev"><div><strong>Rev {self.rev}</strong> · {ISSUE_DATE} · EN</div><div>{scale}</div>'
                + (bar or ('<div>Widths: tape untaped walls on site</div>' if not self.n_taped else f'<div>Taped walls: {self.n_taped} of {self.n_walls}</div>'))
                + '</div>'
                f'<div class="tb-id"><div class="tb-sid">§SID§</div><div class="tb-pg">§PG§</div></div></div>')

    def wall_sheet(self, sid, title, fid, wall, face, extra=None, cont=None, hold='', scale=None):
        wname = wall.get('plain_name') or wall.get('sheet') or wall.get('id', 'Wall')
        ess = (f'<div class="src"><span class="lbl">Basis</span> {wall["source_line"]}</div>'
               f'<p><strong>{wname} widths</strong> measure from {wall["station0"]} to {wall["runs_to"]}. '
               f'<strong>Heights</strong> measure in inches AFF.</p>')
        blanks_blk = []
        if wall.get('field_blanks'):
            rows = ''.join(f'<tr><td>{lbl}</td><td class="blank num">{val}</td></tr>' for lbl, val in wall['field_blanks'])
            blanks_blk = [self.blk('<table><thead><tr><th>Field measurement to tape (from datum)</th>'
                                   '<th class="num">Site reading</th></tr></thead>'
                                   f'<tbody>{rows}</tbody></table>', 'blanks')]
        blocks = [self.blk(ess, 'ess')] + self.notes(wall.get('sheet_notes', [])) + blanks_blk + (extra or [])
        self.sheet(sid, title, blocks, elev=CAP[fid][0], wall=wall, face=face, hold=hold, scale=scale, cont=cont)


CSS = '''
:root{--fg:#1d2326;--muted:#5d686d;--border:#d9dedc;--primary:#1f5f7a;--surface:#f4f5f3;--lock:#2f6b3f;--lock-soft:#e4efe6;
--open:#9a5b06;--open-soft:#f7ecd9;--crimson:#a8281c;--crimson-soft:#f9e6e4}
@page{size:11in 8.5in;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html,body{margin:0;padding:0;background:#fff;color:var(--fg);
font-family:'IBM Plex Sans','DejaVu Sans','Helvetica Neue',Arial,sans-serif;font-size:11.5px;line-height:1.33}
.sheet{display:block;width:1056px;height:815px;padding:20px 24px 0;overflow:hidden;break-after:page;page-break-after:always;position:relative;background:#fff}
.sheet:last-of-type{break-after:auto;page-break-after:auto}
.body{height:702px;overflow:hidden}
.body.flow{column-count:2;column-gap:16px;column-fill:auto}
.body.elev{display:grid;column-gap:14px}
.elevfig,.side{height:702px;overflow:hidden;min-width:0;min-height:0}
.blk{break-inside:avoid;margin:0 0 8px}
.blk.wide{column-span:all}
.blk.fig .figwrap{margin:0 auto;max-width:100%}
.blk.h{margin:2px 0 5px}
.blk.h h3{font-size:13.5px;line-height:1.25;margin:0;border-bottom:1.5px solid var(--fg);padding-bottom:3px}
.blk.h .sub{margin:4px 0 0;line-height:1.33;color:var(--muted)}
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
th,td{text-align:left;padding:3px 6px;font-size:11px;line-height:1.28;vertical-align:top}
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
.tb-st{font-weight:700;color:var(--primary)}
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
      const sheet = document.createElement('section');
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
          if (placed.length === 0 && part > 0) { forced = null; }
          queue.shift(); forced = b.dataset.title; b.remove(); break;
        }
        cont.appendChild(b);
        if (!fits(cont)) { cont.removeChild(b); break; }
        queue.shift(); placed.push(b);
      }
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


def how_to_read(plan, room_note):
    return plan.blk('<div class="box"><div class="box-t">How to read this Builder Plan</div>'
                    '<p>Each wall is drawn face on standing inside the room at equal horizontal and vertical scale '
                    '(1/2 in. per 1 ft when printed at 100%). The key plan in the bottom-left title block marks the active wall '
                    'in red with a viewing arrow; north is up.</p>'
                    f'<p>{room_note} Enter every site measurement blank ( ____ ) from a steel tape before cutting sticks.</p>'
                    f'<p>{ev("lock", "LOCKED")} / {ev("lock", "DECIDED")} settled decision · '
                    f'{ev("prop", "OPEN")} open choice (owner or site) · '
                    f'{ev("hold", "HOLD")} active prerequisite or fastener hold · '
                    f'{ev("unk", "VERIFY")} verify on site with steel tape.</p></div>')


def schedule_head(with_status=True):
    st_col = '<th>Field status</th>' if with_status else ''
    return ('<thead><tr><th>Wall</th><th>Frame</th>'
            '<th class="num">Left edge (from 0")</th><th class="num">Right edge (from 0")</th>'
            '<th class="num">Bottom (AFF)</th><th class="num">Top (AFF)</th>'
            f'<th class="num">Outside width</th><th class="num">Outside height</th>{st_col}</tr></thead>')


def vertical_heights_table(rows):
    body = ''.join(f'<tr><td><strong>{lbl}</strong></td><td>{datum}</td><td class="num"><strong>{val}</strong></td></tr>'
                   for lbl, datum, val in rows)
    return ('<table><thead><tr><th>Vertical feature (bottom to top)</th><th>Measured from</th>'
            f'<th class="num">Dimension</th></tr></thead><tbody>{body}</tbody></table>')


def profile_candidates_table(room_key):
    """One small table per room comparing all profile-dependent numbers across the 3 open store candidates."""
    rows = [
        ('Moulding face width (outer edge to inner edge)', 'About 1-1/4"', '1-3/4"', '1-3/4"'),
        ('Wall projection (thickness off plaster face)', '3/8"', '9/16"', '3/4"'),
        ('Clear margin from casings, baseboards and rails', '4"', '4"', '4"'),
        ('Projection step against typical 3/4" door casing', '3/8" shallower', '3/16" shallower', 'Flush with 3/4" casing'),
    ]
    if room_key == 'bedroom':
        rows.append(('Projection step against 9/16" middle chair rail', '3/16" shallower', 'Flush with 9/16" rail',
                     '3/16" proud (use 3/4" rail)'))
    elif room_key == 'hallway':
        rows.append(('Projection step against 5/8" gallery chair rail', '1/4" shallower', '1/16" shallower', '1/8" proud of 5/8" rail'))
    rows.append(('Inside sight-opening deduction from outside size', 'Minus 2-1/2"', 'Minus 3-1/2"', 'Minus 3-1/2"'))
    if room_key == 'living':
        rows += [
            ('Standard lower frame clear inside height (from 23-1/2" outside)', '21"', '20"', '20"'),
            ('Standard upper frame clear inside height (from 58-1/2" outside)', '56"', '55"', '55"'),
            ('Overmantel clear inside width (from 65" outside)', '62-1/2"', '61-1/2"', '61-1/2"'),
            ('Overmantel clear inside height (from 43-1/4" outside)', '40-3/4"', '39-3/4"', '39-3/4"'),
            ('Living Room 8-ft stick order (28 sticks net packed)', '30 sticks', '30 sticks', '30 sticks'),
        ]
    elif room_key == 'dining':
        rows += [
            ('Standard lower frame clear inside height (from 23-1/2" outside)', '21"', '20"', '20"'),
            ('Standard upper frame clear inside height (from 59" outside)', '56-1/2"', '55-1/2"', '55-1/2"'),
            ('Over-buffet clear inside width (from 76-1/4" outside)', '73-3/4"', '72-3/4"', '72-3/4"'),
            ('Over-buffet clear inside height (from 37-1/2" outside)', '35"', '34"', '34"'),
            ('Subpanel clear margin below cover (cover bottom to inner rail)', '11-3/4"', '11-1/4"', '11-1/4"'),
            ('Subpanel clear margin above cover (cover top to inner rail)', '22-3/4"', '22-1/4"', '22-1/4"'),
            ('Subpanel clear margin each side of cover', 'About 11"', 'About 10-1/2"', 'About 10-1/2"'),
            ('Dining Room 8-ft stick order, 2-bay north wall (32 packed)', '34 sticks', '34 sticks', '34 sticks'),
            ('Dining Room 8-ft stick order, 3-bay north wall (34 packed)', '36 sticks', '36 sticks', '36 sticks'),
        ]
    elif room_key == 'bedroom':
        rows += [
            ('Standard lower frame clear inside height (from 17-1/2" outside)', '15"', '14"', '14"'),
            ('Standard upper frame clear inside height (from 59" outside)', '56-1/2"', '55-1/2"', '55-1/2"'),
            ('Headboard side-bay clear inside width (from 19" outside)', '16-1/2"', '15-1/2"', '15-1/2"'),
            ('Over-bed frame clear inside width (from 67" outside)', '64-1/2"', '63-1/2"', '63-1/2"'),
            ('Over-bed frame clear inside height (from 45" outside)', '42-1/2"', '41-1/2"', '41-1/2"'),
            ('Bedroom 8-ft stick order, with frame behind bed (20 packed)', '22 sticks', '22 sticks', '22 sticks'),
            ('Bedroom 8-ft stick order, without frame behind bed (18 packed)', '20 sticks', '20 sticks', '20 sticks'),
        ]
    elif room_key == 'hallway':
        rows += [
            ('Lower panel clear inside height (from 21" outside)', '18-1/2"', '17-1/2"', '17-1/2"'),
            ('North middle panel clear inside width (from 37-1/2" outside)', '35"', '34"', '34"'),
            ('South gallery panel clear inside width (from 29-7/16" outside)', '26-15/16"', '25-15/16"', '25-15/16"'),
            ('Entry panel double-outline flat gap (if inner frame sits 2" in)', '3/4"', '1/4"', '1/4"'),
            ('Hallway 8-ft stick order (7 sticks net packed, 1 or 2 outlines)', '8 sticks', '8 sticks', '8 sticks'),
        ]
    rows += [
        ('All four rooms shared 8-ft stick order (full option set)', '96 sticks', '96 sticks', '96 sticks'),
        ('Assumed plaster & wood-lath thickness (confirm at box opening)', '1" plaster & lath', '1" plaster & lath', '1" plaster & lath'),
        ('Finish nail into located studs (minimum 3/4" wood bite)', '2-1/8" 18-ga brad', '2-1/2" 16-ga nail', '2-1/2" 16-ga nail'),
        ('Max 23-ga angled pin (trim + 1" wall minus 1/8"; test scrap)', '1-1/4" (6"–8" O.C.)', '1-7/16" (use 1-3/8" pin)', '1-5/8" (use 1-1/2", 4"–6" O.C.)'),
        ('Dry-room wood priming before finish paint', 'Prime bare faces & cut ends', 'Pre-primed; seal cut ends',
         'Prime bare faces & cut ends'),
    ]
    body = ''.join(f'<tr><td><strong>{lbl}</strong></td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for lbl, a, b, c in rows)
    return (
        '<table><thead><tr><th style="width:37%">Profile-dependent item</th>'
        '<th>Candidate A — Unfinished slim hardwood (Lowe’s item 105671)</th>'
        '<th>Candidate B — Factory-primed wide hardwood (Lowe’s item 158485, drawn)</th>'
        '<th>Candidate C — Unfinished thick hardwood (Lowe’s item 123318, drawn)</th>'
        f'</tr></thead><tbody>{body}</tbody></table>'
    )


def fastening_table(include_rail=False, include_pocket=False, include_infill=False, include_subpanel=False):
    rows = [
        ('Picture-frame moulding on plaster walls (3/8" thick candidate)',
         'Assumes 1 in. plaster and wood lath (confirm at an outlet or patch opening): drive 2-1/8 in. 18-ga finish brads into located studs (3/4 in. wood bite), cross-pin outside mitre corners from both directions, and drive 23-ga angled headless pin pairs at 6 in. to 8 in. O.C. into wood lath between studs.'),
        ('Picture-frame moulding on plaster walls (9/16" or 3/4" thick candidate)',
         'Assumes 1 in. plaster and wood lath: drive 2-1/2 in. 16-ga finish nails into located studs (15/16 in. or 3/4 in. wood bite), cross-pin outside mitre corners from both directions, and drive 23-ga angled headless pin pairs into wood lath between studs.'),
    ]
    if include_pocket:
        zone_lbl = 'Pocket-door piers and Dining Subpanel riser bay' if include_subpanel else 'Pocket-door piers (pins-only cavities)'
        rows.append((zone_lbl,
                     'Drive 23-ga headless pins only in opposing angled pairs (6 in. to 8 in. O.C. for 3/8 in. or 9/16 in. trim; 4 in. to 6 in. O.C. for 3/4 in. trim); maximum pin length is moulding thickness plus 1 in. plaster and lath minus 1/8 in. (1-1/4 in., 1-3/8 in. stock, or 1-1/2 in. stock; test scrap stack; no brads or screws).'))
    if include_rail:
        rows.append(('Middle or gallery chair rail',
                     'Drive two 2-1/2 in. 16-ga finish nails into every marked stud; nail 45° bevel scarf joints directly through the lap into a located stud; pin mitred self-returns with 23-ga pins.'))
    if include_infill:
        rows.append(('Closed doorway infill baseboard (9-1/2" pine)',
                     'Drive 2-1/2 in. 15-ga finish nails (one low into bottom plate, one high into each stud), checking the salvaged south-wall baseboard piece first.'))
    rows.append(('Dry-room priming and end-grain sealing',
                 'In these dry rooms, prime exposed bare hardwood faces and seal every freshly cut mitre or scribed end as it is cut (or spray-prime installed moulding and walls together before finish coats).'))
    body = ''.join(f'<tr><td><strong>{a}</strong></td><td>{b}</td></tr>' for a, b in rows)
    return f'<table><thead><tr><th style="width:34%">Element</th><th>Fasteners and wood sealing</th></tr></thead><tbody>{body}</tbody></table>'


def order_of_work_list(color_word, has_infill=False):
    infill_step = ('Close the held former Kitchen doorway on the west wall and fit the infill baseboard and upper rail before laying out frames there.'
                   if has_infill else
                   'Confirm all retained baseboards, door casings and upper picture rails are sound before marking reveals.')
    steps = [
        'Set up pre-1978 lead-safe containment, HEPA vacuuming and wet-scrape controls before disturbing painted woodwork or plaster.',
        'Electrician locates stud bays, sets horizontal 1-gang receptacle boxes, and clears any open wire-box holds.',
        'Patch unused old plaster holes flush and prime cured patches before layout crosses them.',
        'Tape full wall widths, casing projections, switch edges and local floor-to-rail heights; enter site readings into the sheet tables.',
        infill_step,
        'Confirm the owner’s single store-picked frame profile across all four rooms; prime bare hardwood faces so sticks dry flat.',
        'Strike wall centrelines and mark outside frame lines with a 4 in. spacer block parallel to the retained baseboard and upper rail as they sit (if out of parallel, stop and ask owner).',
        'Outline frames in painter’s tape on the wall; cut four mitred pieces per frame (1 bottom, 2 sides, 3 top), seal cut ends, dry-fit in tape, check equal diagonals, and fasten.',
        'Set nail heads slightly below the wood surface, fill fastener holes, caulk trim-to-plaster seams cleanly, and sand flush under HEPA dust control.',
        f'Apply monochrome {color_word} color-drench finish coats across walls, trim and ceiling after room-light sample boards are approved.',
    ]
    return '<ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol>'


def ld_combined_takeoff_table():
    return (
        '<table><thead><tr><th>Shared-profile scope (applies to any of the 3 candidates)</th><th class="num">Frames</th>'
        '<th class="num">Cut pieces</th><th class="num">Net length</th><th class="num">With 15% waste</th>'
        '<th class="num">Packed 8-ft</th><th class="num">Order 8-ft</th></tr></thead><tbody>'
        '<tr><td><strong>Living Room</strong> (North, West, South walls; no chair rail)</td><td class="num">15</td>'
        '<td class="num">60</td><td class="num">194-1/2 LF</td><td class="num">223-3/4 LF</td><td class="num">28</td><td class="num"><strong>30</strong></td></tr>'
        '<tr><td><strong>Dining Room — 2-bay North wall</strong> (drawn; no chair rail)</td><td class="num">17</td>'
        '<td class="num">68</td><td class="num">222 LF</td><td class="num">255-1/4 LF</td><td class="num">32</td><td class="num"><strong>34</strong></td></tr>'
        '<tr><td><strong>Dining Room — 3-bay North wall</strong> (open option)</td><td class="num">19</td>'
        '<td class="num">76</td><td class="num">234-3/8 LF</td><td class="num">269-1/2 LF</td><td class="num">34</td><td class="num"><strong>36</strong></td></tr>'
        '<tr><td><strong>Living + Dining pooled cuts (2-bay Dining North)</strong></td><td class="num"><strong>32</strong></td>'
        '<td class="num"><strong>128</strong></td><td class="num"><strong>416-1/2 LF</strong></td><td class="num"><strong>479 LF</strong></td>'
        '<td class="num"><strong>59</strong></td><td class="num"><strong>64</strong></td></tr>'
        '<tr><td><strong>Living + Dining pooled cuts (3-bay Dining North)</strong></td><td class="num"><strong>34</strong></td>'
        '<td class="num"><strong>136</strong></td><td class="num"><strong>429 LF</strong></td><td class="num"><strong>493-1/4 LF</strong></td>'
        '<td class="num"><strong>60</strong></td><td class="num"><strong>66</strong></td></tr>'
        '<tr><td><strong>All 4 rooms shared store pick (Living, Dining, Bedroom, Hallway)</strong></td><td class="num"><strong>51</strong></td>'
        '<td class="num"><strong>204</strong></td><td class="num"><strong>616-7/8 LF</strong></td><td class="num"><strong>709-3/8 LF</strong></td>'
        '<td class="num"><strong>87</strong></td><td class="num"><strong>96</strong></td></tr>'
        '</tbody></table>'
    )


# ------------------------------------------------------------------------------------------------------------------
# 1. LIVING ROOM (Rev R3)
# ------------------------------------------------------------------------------------------------------------------
def living_room():
    p = Plan('lr', 'Living Room trim', 'R3', 'Unit4-Living-Room-Trim-Plan-Sheets_R3_EN', 'living-room', ['living'])
    W = LDW
    p.set_walls([W[k] for k in ('LN', 'LW', 'LS')])
    n_sized = sum(len(W[k]['frames']) for k in ('LN', 'LW', 'LS'))
    cover = [
        p.blk(f'<h1>Living Room trim — Builder Plan</h1>'
              f'<p class="lead">Two tiers of painted picture-frame wall moulding on three walls (North wall, West pocket-door wall, '
              f'South fireplace wall) with no middle chair rail; the East bay-window wall stays paint only (0 frames, 0 outlets). '
              f'Individual-room Builder Plan, Revision R3, {ISSUE_DATE}.</p>'
              '<p><strong>Open frame profile (one store choice for all four rooms):</strong> The owner selects one shared hardwood '
              'picture-frame profile at the store for Living Room, Dining Room, Bedroom and Hallway from three 8-ft candidates '
              '(Sheet LR-06a). Drawings use the 1-3/4 in. candidate face width; frame outside positions and outside sizes do not change.</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Settled decisions for the Living Room</div>'
              + locked_line('No middle chair rail in the Living Room or Dining Room; two tiers of picture-frame moulding sit between the retained baseboard and retained upper picture rail, holding a 4 in. clear reveal at all trim edges and between tiers.')
              + locked_line('South fireplace wall takes 3 upper frames and 2 lower frames spaced 4 in. plumb off the mantel top-shelf ends, with the Overmantel matching the mantel top-shelf width; cut each piece to fit on site.')
              + locked_line('Retained baseboards, door and window casings, and upper picture rail stay; fasten new moulding with finish nails or brads into studs and 23-ga angled headless pins into wood lath (pins only over pocket-door cavities).')
              + locked_line('Three horizontal-only receptacles (North outlet, East flank outlet, West flank outlet; 0 in East bay, 0 on West pocket-door wall) on shared Room Circuit 9.')
              + locked_line('Monochrome white color-drench finish across walls, mouldings, baseboards, casings, upper picture rail, fireplace mantel and ceiling.')
              + '</div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open owner selections and site checks</div>'
              + open_line('Picture-frame moulding profile: owner chooses one shared profile for all four rooms at the store from the three hardwood candidates compared on Sheet LR-06a.')
              + open_line('North wall bay layout (1 : 2 : 1 centre-wide layout as drawn versus three equal bays per tier), plus taping full wall width, wall switch edge, and North outlet centre.', 'Sheet LR-02.')
              + open_line('West pocket-door pier clear widths to widest flared head-casing ear tips, plus re-taping floor-to-rail height (103-1/2 in. fireplace-wall tape versus 104 in. unit datum) across all walls.', 'Sheets LR-01 to LR-04.')
              + open_line('Working clearance above mantel shelf (drawn at 8 in.), receptacle cover-plate style, and white color-drench shade and sheen sample boards.', 'Sheets LR-03, LR-05, LR-06.')
              + '</div>', 'op'),
        p.brk('How to read this plan; sheet list'),
        how_to_read(p, 'The South fireplace wall width is field-taped; the North and West walls await horizontal tape before cutting.'),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and status tags used across this set.'),
        p.blk('<div class="box"><div class="box-t">Walls in the Living Room</div>'
              '<p><strong>North wall:</strong> Shared with Bedroom, with hallway opening at west end and 1 horizontal outlet. '
              '<strong>South fireplace wall:</strong> Taped fireplace and mantel wall with 2 horizontal flank outlets. '
              '<strong>West pocket-door wall:</strong> Sliding pocket doors to Dining Room (0 outlets, pins only over cavities). '
              '<strong>East bay-window wall:</strong> Paint only (0 frames, 0 outlets).</p></div>'),
        index_block(p, 15),
        p.brk('Living Room key plan'),
        p.fig('fig-lr-key', f'<strong>Living Room key plan.</strong> North is up. Three walls take picture frames ({n_sized} frames and 3 outlets total): '
              'South fireplace wall (solid blue, taped), and North wall and West pocket-door wall (dashed blue, verify widths before cutting). East bay stays paint only.'),
    ]
    p.sheet('LR-00', 'Cover: settled rules & open choices', cover)
    lr_heights = vertical_heights_table([
        ('Retained baseboard top edge', 'Finished floor (0" AFF)', '9-1/2" AFF'),
        ('Horizontal outlet centreline', 'Midway in lower 4" reveal', '11-1/2" AFF'),
        ('Lower frame bottom outside edge', '4" above baseboard top', '13-1/2" AFF'),
        ('Lower frame top outside edge', 'Finished floor (0" AFF)', '37" AFF'),
        ('Lower frame outside height', 'Bottom edge to top edge', '23-1/2"'),
        ('Open reveal between lower and upper tiers', 'Lower top to upper bottom', '4"'),
        ('Upper frame bottom outside edge (standard bay)', '4" above lower frame top', '41" AFF'),
        ('Mantel top shelf (South fireplace wall)', 'Finished floor (0" AFF)', '48-1/4" AFF'),
        ('Overmantel bottom outside edge (8" open gap)', 'Finished floor (0" AFF)', '56-1/4" AFF'),
        ('Overmantel outside height', 'Bottom edge to top edge', '43-1/4"'),
        ('Upper frame top outside edge (drawn datum)', '4" below 103-1/2" rail', '99-1/2" AFF'),
        ('Standard upper frame outside height', 'Bottom edge to top edge', '58-1/2"'),
        ('Retained upper-rail underside (taped on South wall)', 'Re-tape vs 104" unit datum', '103-1/2" AFF'),
    ])
    p.sheet('LR-01', 'Vertical heights, margins & corners', [
        p.fig('fig-lr-stack', '<strong>Living Room typical vertical bay.</strong> Drawn at equal horizontal and vertical scale with 1-3/4 in. candidate moulding width and no middle chair rail.'),
        p.fig('fig-ld-proj', '<strong>Margin and projection check.</strong> Picture frames stand 4 in. clear of casings, baseboards and upper rail.'),
        p.h('Living Room vertical height schedule (one measurement per row)'),
        p.blk(lr_heights),
        p.blk('<div class="box"><div class="box-t">Adjusting frame sizes when taped spans differ</div>'
              '<p>Hold every 4 in. reveal parallel to the retained baseboard and upper rail as they sit, and let frame sizes absorb small field differences. '
              'If a pier frames out narrower than 12 in., leave it plain wall. If local rail height measures 104 in. AFF, upper frames grow by 1/2 in. to hold the 4 in. top reveal.</p></div>'),
        p.fig('fig-ld-corner', '<strong>Typical mitred frame corner</strong> (left, drawn at 1-3/4 in. candidate width) and <strong>wall tape-fit sequence</strong> (right).'),
    ], cont=['Frame corner & tape-fit sequence'])
    ln_opt_tbl = p.blk(
        '<table><thead><tr><th>North wall bay option (OPEN)</th><th class="num">Upper/Lower 1 width</th>'
        '<th class="num">Upper/Lower 2 width</th><th class="num">Upper/Lower 3 width</th></tr></thead><tbody>'
        '<tr><td><strong>1 : 2 : 1 centre-wide layout (drawn, recommended)</strong></td><td class="num">27"</td>'
        '<td class="num">54"</td><td class="num">27"</td></tr>'
        '<tr><td><strong>Three equal bays per tier</strong></td><td class="num">36"</td>'
        '<td class="num">36"</td><td class="num">36"</td></tr></tbody></table>'
    )
    p.wall_sheet('LR-02', 'North wall: bay options & switch check', 'fig-ld-ln', W['LN'], 'LN',
                 extra=[ln_opt_tbl], hold='Tape width, switch & outlet')
    lr_exc_box = p.blk(
        '<div class="box open"><div class="box-t">Two spacing rules on the South fireplace wall</div>'
        f'<div class="note">{ev("prop", "OPEN")} <strong>1. Above mantel top shelf:</strong> Hold 8 in. clear working gap above the shelf for objects (open to adjust on site before cutting Overmantel).</div>'
        f'<div class="note">{ev("lock", "LOCKED")} <strong>2. Beside fireplace body:</strong> Side stiles sit 7-1/8 in. clear of the lower fireplace body so they hold 4 in. plumb off the wider top-shelf ends.</div></div>'
    )
    p.wall_sheet('LR-03', 'South fireplace wall & overmantel', 'fig-ld-ls', W['LS'], 'LS', hold='Hold 4 in., cut to fit',
                 extra=[lr_exc_box,
                        p.fig('fig-ld-overmantel', '<strong>Fireplace shelf-end plumb rule and Overmantel.</strong> '
                              'Flanking frames hold 4 in. plumb off the mantel shelf ends; Overmantel matches the top-shelf width.')],
                 cont=['South fireplace wall: rules & field checks', 'South fireplace wall: overmantel detail'])
    p.wall_sheet('LR-04', 'West pocket-door wall & pier section', 'fig-ld-lw', W['LW'], 'LW', hold='Pins only over pockets',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket-door pier plan section.</strong> Fasten with 23-ga opposing angled headless pins only; roll both pocket doors open and shut before and after pinning.')],
                 cont=['West pocket-door wall: pier detail'])
    lr_cards = [
        p.blk('<div class="card"><div class="card-h">North outlet — North wall (1 receptacle)</div>'
              '<p><span class="k">Serves:</span> Sofa, console table and vacuum.</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap above baseboard (or verified existing opening; patch unused hole flush).</p>'
              '<p><span class="k">Field tape:</span> Outer edge of hallway casing (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">East flank outlet — South wall, east of fireplace</div>'
              '<p><span class="k">Serves:</span> Lamps, media and seating.</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate at verified flank opening or centred in the 4 in. gap above baseboard.</p>'
              '<p><span class="k">Field tape:</span> East bay-return corner (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">West flank outlet — South wall, west of fireplace</div>'
              '<p><span class="k">Serves:</span> Lamps, media and seating (0 outlets in East bay; 0 on West pocket-door wall).</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate at verified flank opening or centred in the 4 in. gap above baseboard.</p>'
              '<p><span class="k">Field tape:</span> South-west corner to outlet centre: ____ in.</p></div>', 'c'),
    ]
    p.sheet('LR-05', 'Living Room receptacles (Circuit 9)', [
        p.fig('fig-ld-device', '<strong>Horizontal cover-plate clearance.</strong> Standard 4-1/2 in. × 2-3/4 in. horizontal 1-gang cover plate leaves 5/8 in. clear reveal top and bottom inside the 4 in. gap.'),
        p.blk('<div class="box"><div class="box-t">Electrical coordination</div>'
              '<p>The Living Room has 3 horizontal receptacles (North outlet, East flank outlet, West flank outlet) fed on shared Room Circuit 9 (daisy-chained with Bedroom). '
              'For circuit routing, cable protection, attic junction boxes and plaster rough-in methods, see the <strong>Whole-Unit Electrical Plan</strong>.</p></div>', 'wide'),
        p.brk('Living Room receptacle locations'),
        p.h('Living Room receptacle schedule (Circuit 9)'),
    ] + lr_cards, cont=['Living Room receptacle locations'])
    status_map = {'LN': 'Verify width & switch', 'LW': 'Verify head-casing ears', 'LS': 'Taped wall — cut to fit'}
    body = ''.join(B.frame_rows(W[k], W[k]['plain_name'], status_map[k]) for k in ('LN', 'LW', 'LS'))
    p.sheet('LR-06', 'Frame schedule & stick takeoff', [
        p.blk(f'<p><strong>{n_sized} frames across the Living Room (North wall, West pocket-door wall, South fireplace wall; no middle chair rail).</strong> '
              'Outside frame positions and outside sizes below stay unchanged across all three open moulding candidates.</p>', 'wide'),
        p.blk(f'<table>{schedule_head(True)}<tbody>{body}</tbody></table>', 'wide'),
        p.h('8-ft stick takeoff (kerf-aware: 95-1/2 in. usable per stick, 1/8 in. kerf)',
            'Stick counts are identical across all three 8-ft candidates because outside mitre long points govern piece length.'),
        p.blk(ld_combined_takeoff_table(), 'wide'),
        p.brk('Open profile candidates (store choice)'),
        p.h('Open picture-frame moulding candidates — owner chooses one at store for all four rooms',
            'Drawings use the 1-3/4 in. candidate face width. Every number that changes with profile width or thickness is compared below.'),
        p.blk(profile_candidates_table('living'), 'wide'),
        p.brk('Fastening schedule & site order of work'),
        p.h('Fastening and dry-room wood-sealing schedule'),
        p.blk(fastening_table(include_rail=False, include_pocket=True, include_infill=False, include_subpanel=False), 'wide'),
        p.h('Site order of work (10 steps)'),
        p.blk(order_of_work_list('white', has_infill=False), 'wide'),
    ], cont=['Open profile candidates', 'Fastening & site order of work'])
    return p


# ------------------------------------------------------------------------------------------------------------------
# 2. DINING ROOM (Rev R3)
# ------------------------------------------------------------------------------------------------------------------
def dining_room():
    p = Plan('dr', 'Dining Room trim', 'R3', 'Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN', 'dining-room', ['dining'])
    W = LDW
    p.set_walls([W[k] for k in ('DN', 'DE', 'DS', 'DW')])
    n_sized = sum(len(W[k]['frames']) for k in ('DN', 'DE', 'DS', 'DW'))
    cover = [
        p.blk(f'<h1>Dining Room trim — Builder Plan</h1>'
              f'<p class="lead">Two tiers of painted picture-frame wall moulding on four walls (North wall, East pocket-door wall, '
              f'South buffet wall, West window and Dining Subpanel wall) with no middle chair rail. '
              f'Individual-room Builder Plan, Revision R3, {ISSUE_DATE}.</p>'
              '<p><strong>Open frame profile (one store choice for all four rooms):</strong> The owner selects one shared hardwood '
              'picture-frame profile at the store for Dining Room, Living Room, Bedroom and Hallway from three 8-ft candidates '
              '(Sheet DR-07a). Drawings use the 1-3/4 in. candidate face width; frame outside positions and outside sizes do not change.</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Settled decisions for the Dining Room</div>'
              + locked_line('No middle chair rail in the Dining Room or Living Room; two tiers of picture-frame moulding sit between the retained baseboard and retained upper picture rail, holding a 4 in. clear reveal at all trim edges and between tiers.')
              + locked_line('South buffet wall permanent 3-bay built-in buffet: Over-buffet frame matches the buffet top-mantel width, and flanking upper and lower stiles hold 4 in. plumb off the mantel ends.')
              + locked_line('Retained baseboards, casings and upper picture rail stay; once the former Kitchen doorway on the West wall closes, fit primed pine baseboard infill (check salvaged south-wall piece first) and matched upper-rail infill before framing.')
              + locked_line('Three horizontal-only receptacles (North outlet, East flank outlet, West flank outlet; 0 outlets on West Dining Subpanel wall or East pocket-door wall) on shared Room Circuit 10.')
              + locked_line('Monochrome white color-drench finish across walls, mouldings, baseboards, casings, upper picture rail, built-in buffet and ceiling.')
              + '</div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open owner selections, site checks and active holds</div>'
              + open_line('Picture-frame moulding profile: owner chooses one shared profile for all four rooms at the store from the three hardwood candidates compared on Sheet DR-07a.')
              + open_line('North wall bay count (two equal bays per tier as drawn versus three equal bays per tier), plus taping full clear width, wall switch edge east of hallway casing, and North outlet centre.', 'Sheet DR-02.')
              + open_line('South buffet wall side-gap check: re-tape east and west gaps from corners to both the mantel ends and cabinet base sides before cutting flank frames; confirm working clearance above buffet top (drawn at 8 in.).', 'Sheet DR-04.')
              + open_line('West Dining Subpanel wall HOLD: wait until former Kitchen doorway closes flush and cover is measured; fasten across the no-nail riser bay above the panel with 23-ga angled headless pins only. Confirm cover-plate style and white paint samples.', 'Sheets DR-05 to DR-07.')
              + '</div>', 'op'),
        p.brk('How to read this plan; sheet list'),
        how_to_read(p, 'The South buffet wall width is field-taped; the North, East and West walls await horizontal tape before cutting.'),
        p.fig('fig-ld-legend', 'Line styles, outlet symbols and status tags used across this set.'),
        p.blk('<div class="box"><div class="box-t">Walls in the Dining Room</div>'
              '<p><strong>North wall:</strong> Hallway door and transom at west end, with 1 horizontal outlet. '
              '<strong>East pocket-door wall:</strong> Sliding pocket doors to Living Room (0 outlets, pins only over cavities). '
              '<strong>South buffet wall:</strong> Taped wall with permanent 3-bay built-in buffet and 2 horizontal flank outlets. '
              '<strong>West Subpanel wall:</strong> Window pair, Dining Subpanel and held doorway infill (0 outlets).</p></div>'),
        index_block(p, 18),
        p.brk('Dining Room key plan'),
        p.fig('fig-dr-key', '<strong>Dining Room key plan.</strong> North is up. Four walls take picture frames: South buffet wall (solid blue, taped), and North wall, East pocket-door wall and West Dining Subpanel wall (dashed blue; 0 outlets on West wall).'),
    ]
    p.sheet('DR-00', 'Cover: settled rules & open choices', cover)
    dr_heights = vertical_heights_table([
        ('Retained baseboard top edge', 'Finished floor (0" AFF)', '9-1/2" AFF'),
        ('Horizontal outlet centreline', 'Midway in lower 4" reveal', '11-1/2" AFF'),
        ('Lower frame bottom outside edge', '4" above baseboard top', '13-1/2" AFF'),
        ('Lower frame top outside edge', 'Finished floor (0" AFF)', '37" AFF'),
        ('Lower frame outside height', 'Bottom edge to top edge', '23-1/2"'),
        ('Open reveal between lower and upper tiers', 'Lower top to upper bottom', '4"'),
        ('Upper frame bottom outside edge (standard bay)', '4" above lower frame top', '41" AFF'),
        ('Built-in buffet mantel top (South wall)', 'Finished floor (0" AFF)', '54-1/2" AFF'),
        ('Over-buffet bottom outside edge (8" open gap)', 'Finished floor (0" AFF)', '62-1/2" AFF'),
        ('Over-buffet outside height', 'Bottom edge to top edge', '37-1/2"'),
        ('Dining Subpanel centreline (West wall)', 'Finished floor (0" AFF)', '65" AFF'),
        ('Upper frame top outside edge', '4" below 104" upper rail', '100" AFF'),
        ('Standard upper frame outside height', 'Bottom edge to top edge', '59"'),
        ('Retained upper-rail underside (confirmed)', 'Finished floor (0" AFF)', '104" AFF'),
    ])
    p.sheet('DR-01', 'Vertical heights, margins & corners', [
        p.fig('fig-ld-stack', '<strong>Dining Room typical vertical bay.</strong> Drawn at equal horizontal and vertical scale with 1-3/4 in. candidate moulding width and no middle chair rail.'),
        p.fig('fig-ld-proj', '<strong>Margin and projection check.</strong> Picture frames stand 4 in. clear of casings, baseboards and upper rail.'),
        p.h('Dining Room vertical height schedule (one measurement per row)'),
        p.blk(dr_heights),
        p.blk('<div class="box"><div class="box-t">Adjusting frame sizes when taped spans differ</div>'
              '<p>Hold every 4 in. reveal parallel to the retained baseboard and confirmed 104 in. upper picture rail as they sit, and let frame sizes absorb small field differences. '
              'Any pier framing out narrower than 12 in. stays plain wall.</p></div>'),
        p.fig('fig-ld-corner', '<strong>Typical mitred frame corner</strong> (left, drawn at 1-3/4 in. candidate width) and <strong>wall tape-fit sequence</strong> (right).'),
    ], cont=['Frame corner & tape-fit sequence'])
    dn_opt_tbl = p.blk(
        '<table><thead><tr><th>North wall bay option (OPEN)</th><th class="num">Bays per tier</th>'
        '<th class="num">Each frame outside width</th><th class="num">Dining stick order</th></tr></thead><tbody>'
        '<tr><td><strong>Two equal bays per tier (drawn)</strong></td><td class="num">2</td>'
        '<td class="num">42-1/2"</td><td class="num">34 sticks</td></tr>'
        '<tr><td><strong>Three equal bays per tier</strong></td><td class="num">3</td>'
        '<td class="num">27"</td><td class="num">36 sticks</td></tr></tbody></table>'
    )
    p.wall_sheet('DR-02', 'North wall: 2 vs 3 bays & outlet', 'fig-ld-dn', W['DN'], 'DN',
                 extra=[dn_opt_tbl], hold='Tape width, switch & outlet',
                 cont=['North wall: bay options'])
    p.wall_sheet('DR-03', 'East pocket-door wall & pier section', 'fig-ld-de', W['DE'], 'DE', hold='Pins only over pockets',
                 extra=[p.fig('fig-ld-pier', '<strong>Pocket-door pier plan section.</strong> Fasten with 23-ga opposing angled headless pins only; roll both pocket doors open and shut before and after pinning.')],
                 cont=['East pocket-door wall: pier detail'])
    ds = W['DS']
    entry = ''.join(
        f'<tr><td><strong>{m["n"]}</strong></td><td>{m["name"]}</td><td>{m["span"]}</td>'
        + (f'<td class="num"><strong>{m["val"]}</strong></td>' if '____' not in m.get('val', '') and m.get('val') else f'<td class="blank num">{m.get("val") or "____"}</td>')
        + '</tr>'
        for m in ds['entry_list']
    )
    dr_exc_box = p.blk(
        '<div class="box open"><div class="box-t">Two spacing rules on the South buffet wall</div>'
        f'<div class="note">{ev("prop", "OPEN")} <strong>1. Above buffet mantel top:</strong> Hold 8 in. clear working gap above the mantel for objects (open to adjust on site before cutting Over-buffet).</div>'
        f'<div class="note">{ev("lock", "LOCKED")} <strong>2. Beside cabinet base:</strong> Side stiles sit 6-1/8 in. clear of the cabinet base so they hold 4 in. plumb off the wider top-mantel ends.</div></div>'
    )
    p.wall_sheet('DR-04', 'South buffet wall: 3-bay built-in buffet', 'fig-ld-ds', ds, 'DS', hold='Re-tape mantel side gaps',
                 extra=[dr_exc_box,
                        p.h('Field-taped dimensions and pre-cut verification table (one measurement per row)'),
                        p.blk('<table><thead><tr><th>#</th><th>Measurement item</th><th>Measured from and to</th><th class="num">Dimension</th></tr></thead>'
                              f'<tbody>{entry}</tbody></table>', 'wide')],
                 cont=['South buffet wall: verification table'])
    p.wall_sheet('DR-05', 'West window & Dining Subpanel wall', 'fig-ld-dw', W['DW'], 'DW', hold='Doorway & Subpanel hold',
                 extra=[p.fig('fig-ld-subpanel', '<strong>Dining Subpanel bay (Upper 1 on HOLD).</strong> Keep Upper 1 unbroken around the Subpanel cover once doorway closes; use 23-ga angled headless pins only across the riser bay above the panel.')],
                 cont=['West wall: Dining Subpanel bay detail'])
    dr_cards = [
        p.blk('<div class="card"><div class="card-h">North outlet — North wall (1 receptacle)</div>'
              '<p><span class="k">Serves:</span> Sideboard, serving and vacuum across the clear north wall.</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 10; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap above baseboard (recommended under Lower 2 centre; patch unused hole flush).</p>'
              '<p><span class="k">Field tape:</span> Outer edge of hallway-door casing (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">East flank outlet — South wall, east of buffet</div>'
              '<p><span class="k">Serves:</span> Buffet serving and lamp.</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 10; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate clear of the built-in buffet base.</p>'
              '<p><span class="k">Field tape:</span> South-east corner (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">West flank outlet — South wall, west of buffet</div>'
              '<p><span class="k">Serves:</span> Buffet serving and lamp (0 outlets on West Dining Subpanel wall or East pocket-door wall).</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 10; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate clear of the built-in buffet base.</p>'
              '<p><span class="k">Field tape:</span> South-west corner to outlet centre: ____ in.</p></div>', 'c'),
    ]
    p.sheet('DR-06', 'Dining Room receptacles (Circuit 10)', [
        p.fig('fig-dr-device', '<strong>Horizontal cover-plate clearance.</strong> Standard 4-1/2 in. × 2-3/4 in. horizontal 1-gang cover plate centred in the 4 in. gap above the retained baseboard.'),
        p.blk('<div class="box"><div class="box-t">Electrical coordination</div>'
              '<p>The Dining Room is wired as an ordinary room with 3 horizontal receptacles (North outlet, East flank outlet, West flank outlet; 0 on the Dining Subpanel wall) fed on shared Room Circuit 10 (daisy-chained with the Hallway outlet). '
              'For Dining Subpanel breaker landing, circuit routing and plaster rough-in methods, see the <strong>Whole-Unit Electrical Plan</strong>.</p></div>', 'wide'),
        p.brk('Dining Room receptacle locations'),
        p.h('Dining Room receptacle schedule (Circuit 10)'),
    ] + dr_cards, cont=['Dining Room receptacle locations'])
    status_map = {
        'DN': 'Verify width · 2 vs 3 bays',
        'DE': 'Verify head-casing ears',
        'DS': 'Taped wall — verify gaps',
        'DW': 'HOLD until doorway closes',
    }
    body = ''.join(B.frame_rows(W[k], W[k]['plain_name'], status_map[k]) for k in ('DN', 'DE', 'DS', 'DW'))
    p.sheet('DR-07', 'Frame schedule & stick takeoff', [
        p.blk(f'<p><strong>{n_sized} frames drawn across the Dining Room (19 frames if North wall uses 3 bays; no middle chair rail).</strong> '
              'Once the held former Kitchen doorway on the West wall closes, also fit 1 stick of 9-1/2 in. primed pine baseboard (if salvaged piece is not used) and 1 stick of matched upper picture rail.</p>', 'wide'),
        p.blk(f'<table>{schedule_head(True)}<tbody>{body}</tbody></table>', 'wide'),
        p.h('8-ft stick takeoff (kerf-aware: 95-1/2 in. usable per stick, 1/8 in. kerf)',
            'Stick counts are identical across all three 8-ft candidates because outside mitre long points govern piece length.'),
        p.blk(ld_combined_takeoff_table(), 'wide'),
        p.brk('Open profile candidates (store choice)'),
        p.h('Open picture-frame moulding candidates — owner chooses one at store for all four rooms',
            'Drawings use the 1-3/4 in. candidate face width. Every number that changes with profile width or thickness (including Dining Subpanel clear margins) is compared below.'),
        p.blk(profile_candidates_table('dining'), 'wide'),
        p.brk('Fastening schedule & site order of work'),
        p.h('Fastening and dry-room wood-sealing schedule'),
        p.blk(fastening_table(include_rail=False, include_pocket=True, include_infill=True, include_subpanel=True), 'wide'),
        p.h('Site order of work (10 steps)'),
        p.blk(order_of_work_list('white', has_infill=True), 'wide'),
    ], cont=['Open profile candidates', 'Fastening & site order of work'])
    return p


# ------------------------------------------------------------------------------------------------------------------
# 3. BEDROOM (Rev R4)
# ------------------------------------------------------------------------------------------------------------------
def bedroom():
    p = Plan('br', 'Bedroom trim', 'R4', 'Unit4-Bedroom-Trim-Plan-Sheets_R4_EN', 'bedroom', ['bedroom'])
    A, Cw = BEDW['A'], BEDW['C']
    p.set_walls([A, Cw])
    n = len(A['frames']) + len(Cw['frames'])
    cover = [
        p.blk(f'<h1>Bedroom trim — Builder Plan</h1>'
              f'<p class="lead">Two tiers of picture-frame wall moulding separated by a middle chair rail (centred at 36 in. AFF) '
              f'on the North headboard wall and South wall, finished in a monochrome dark color-drench. '
              f'Individual-room Builder Plan, Revision R4, {ISSUE_DATE}.</p>'
              '<p><strong>Open frame profile (one store choice for all four rooms):</strong> Picture-frame moulding shares the single '
              'hardwood profile chosen by the owner at the store across Living Room, Dining Room, Bedroom and Hallway from three 8-ft '
              'candidates (Sheet BR-05a). Drawings use the 1-3/4 in. candidate face width; Bedroom additionally carries its separate '
              'middle chair rail centred at 36 in. AFF.</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Settled decisions for the Bedroom</div>'
              + locked_line('Middle chair rail plus two tiers of picture-frame moulding on the North headboard wall and South wall only; the East bay-window wall and West entry and closet wall take no new moulding (closet niche stays plain drywall with one basic rod).')
              + locked_line('North headboard wall layout starts at the closet-niche opening line (plumb string from west wall face); keep the open closet ceiling untouched until all temporary attic access prerequisites clear.')
              + locked_line('Retained baseboards, door and window casings, and confirmed 104 in. upper picture rail stay; fasten new trim with finish nails, brads and 23-ga angled headless pins.')
              + locked_line('Three horizontal-only receptacles (West bedside and East bedside new openings in the 4 in. gap on the North wall; South baseboard outlet reusing the existing baseboard opening on the South wall) on shared Room Circuit 9.')
              + locked_line('Monochrome dark color-drench finish across Bedroom walls, mouldings, middle chair rail, baseboards, casings, upper picture rail and ceiling.')
              + '</div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open owner selections and site checks</div>'
              + open_line('Picture-frame moulding profile (shared across all four rooms) and Bedroom middle chair-rail profile: owner chooses at store from the hardwood candidates and rail stock options compared on Sheet BR-05a.')
              + open_line('Lower 2 behind the bed on the North headboard wall (drawn dashed): install the lower centre frame behind the mattress or leave that bay plain wall.', 'Sheet BR-02.')
              + open_line('Tape full horizontal lengths of the North headboard wall (from closet-niche opening line to bay corner) and South wall (bay corner to entry corner), plus exact outlet centres.', 'Sheets BR-02 to BR-04.')
              + open_line('Receptacle cover-plate style, and dark color-drench shade and sheen sample boards in room light.', 'Sheets BR-04, BR-05.')
              + '</div>', 'op'),
        p.brk('How to read this plan; sheet list'),
        how_to_read(p, 'Vertical datums are owner-confirmed; horizontal lengths of the North and South walls await steel tape before cutting.'),
        p.fig('fig-bed-legend', 'Line styles, outlet symbols and status tags used across this set.'),
        p.blk('<div class="box"><div class="box-t">Walls in the Bedroom</div>'
              '<p>Standing at the east bay windows facing the entry door, the <strong>North headboard wall</strong> is on your right (starts at the closet-niche opening line; 2 bedside outlets) and the <strong>South wall</strong> shared with the Living Room is on your left (1 reused baseboard outlet). '
              'The <strong>East bay-window wall</strong> and <strong>West entry and closet wall</strong> stay plain.</p></div>'),
        index_block(p, 13),
        p.brk('Bedroom key plan'),
        p.fig('fig-bed-key', '<strong>Bedroom key plan.</strong> North is up. North headboard wall starts at the closet-niche opening line; South wall runs corner to corner. East bay and West entry/closet walls take no new moulding.'),
    ]
    p.sheet('BR-00', 'Cover: settled rules & open choices', cover)
    br_heights = vertical_heights_table([
        ('Retained baseboard top edge (confirmed)', 'Finished floor (0" AFF)', '9-1/2" AFF'),
        ('Horizontal bedside outlet centreline', 'Midway in lower 4" reveal', '11-1/2" AFF'),
        ('Lower frame bottom outside edge', '4" above baseboard top', '13-1/2" AFF'),
        ('Lower frame top outside edge', '4" below nominal chair rail', '31" AFF'),
        ('Lower frame outside height', 'Bottom edge to top edge', '17-1/2"'),
        ('Middle chair-rail centreline', 'Finished floor (0" AFF)', '36" AFF'),
        ('Nominal 2" middle chair-rail bottom edge', 'Finished floor (0" AFF)', '35" AFF'),
        ('Nominal 2" middle chair-rail top edge', 'Finished floor (0" AFF)', '37" AFF'),
        ('Upper frame bottom outside edge (side & south bays)', '4" above nominal chair rail', '41" AFF'),
        ('Upper 2 (over-bed) bottom outside edge', 'Above headboard zone', '55" AFF'),
        ('Upper 2 (over-bed) outside height', 'Bottom edge to top edge', '45"'),
        ('Upper frame top outside edge', '4" below 104" upper rail', '100" AFF'),
        ('Standard upper frame outside height', 'Bottom edge to top edge', '59"'),
        ('Retained upper-rail underside (confirmed)', 'Finished floor (0" AFF)', '104" AFF'),
    ])
    p.sheet('BR-01', 'Heights, rail ends & frame corners', [
        p.fig('fig-bed-stack', '<strong>Bedroom typical vertical bay.</strong> Drawn at equal horizontal and vertical scale with 1-3/4 in. candidate frame width and middle chair rail centred at 36 in. AFF.'),
        p.fig('fig-bed-proj', '<strong>Margin and projection check.</strong> Frames hold 4 in. clear of casings, baseboards and chair rail.'),
        p.h('Bedroom vertical height schedule (one measurement per row)'),
        p.blk(br_heights),
        p.fig('fig-bed-railends', '<strong>Chair rail terminations in plan.</strong> Left: mitred self-return at North wall closet-niche opening line. Right: square cut scribed tight at inside corners.'),
        p.fig('fig-bed-scarf', '<strong>Chair rail stock length and scarf zones.</strong> Two 12-ft sticks avoid joints; 8-ft sticks use a 45° stud-nailed bevel scarf inside a dashed zone.'),
        p.fig('fig-bed-corner', '<strong>Typical mitred frame corner</strong> (left, drawn at 1-3/4 in. candidate width) and <strong>wall tape-fit sequence</strong> (right).'),
    ], cont=['Chair rail ends & stock lengths', 'Frame corner & tape-fit sequence'])
    p.wall_sheet('BR-02', 'North headboard wall: frames & rail', 'fig-bed-a', A, 'BED-A', hold='Tape length & bedside outlets')
    p.wall_sheet('BR-03', 'South wall: opposite bed', 'fig-bed-c', Cw, 'BED-C', hold='Tape length & outlet spot')
    br_cards = [
        p.blk('<div class="card"><div class="card-h">West bedside outlet — North headboard wall</div>'
              '<p><span class="k">Serves:</span> West bedside lamp and charger (centred under Lower 1).</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; new 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap above baseboard.</p>'
              '<p><span class="k">Field tape:</span> Closet-niche opening line (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">East bedside outlet — North headboard wall</div>'
              '<p><span class="k">Serves:</span> East bedside lamp and charger (centred under Lower 3).</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; new 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap above baseboard.</p>'
              '<p><span class="k">Field tape:</span> Closet-niche opening line (0 in.) to outlet centre: ____ in.</p></div>', 'c'),
        p.blk('<div class="card"><div class="card-h">South baseboard outlet — South wall opposite bed</div>'
              '<p><span class="k">Serves:</span> Dresser, mirror, TV and vacuum (0 centreline, bay or closet outlets).</p>'
              '<p><span class="k">Circuit &amp; plate:</span> Shared Room Circuit 9; 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate reusing the existing baseboard opening (patch unused holes flush).</p>'
              '<p><span class="k">Field tape:</span> West entry corner to outlet centre: ____ in.</p></div>', 'c'),
    ]
    p.sheet('BR-04', 'Bedroom receptacles (Circuit 9)', [
        p.fig('fig-bed-outlet', '<strong>Horizontal cover-plate clearance.</strong> Standard 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap (bedside outlets), or reusing the existing baseboard spot on the South wall.'),
        p.blk('<div class="box"><div class="box-t">Electrical &amp; attic-access coordination</div>'
              '<p>The Bedroom has 3 horizontal receptacles (West bedside, East bedside, South baseboard outlet) fed on shared Room Circuit 9 (daisy-chained with Living Room). '
              'Keep the open closet ceiling untouched until low-voltage switch wire coiling, the permanent outside-landing hatch, and furnace passage checks clear. See the <strong>Whole-Unit Electrical Plan</strong>.</p></div>'),
        p.h('Bedroom receptacle schedule (Circuit 9)'),
    ] + br_cards, cont=['Bedroom receptacle locations'])

    body = (B.frame_rows(A, A['plain_name'], 'Verify wall length') + B.frame_rows(Cw, Cw['plain_name'], 'Verify wall length'))
    rail_tbl = (
        '<table><thead><tr><th>Wall</th><th>Element</th><th class="num">Start (from 0")</th><th class="num">End (from 0")</th>'
        '<th class="num">Centreline (AFF)</th><th class="num">Run length</th><th>End terminations</th></tr></thead><tbody>'
        '<tr><td>North headboard wall</td><td><strong>Middle chair rail</strong></td><td class="num">0"</td><td class="num">122-1/8"</td>'
        '<td class="num">36" AFF</td><td class="num">122-1/8"</td><td>Mitred self-return at niche line; butt &amp; scribe at bay corner</td></tr>'
        '<tr><td>South wall</td><td><strong>Middle chair rail</strong></td><td class="num">0"</td><td class="num">120-5/8"</td>'
        '<td class="num">36" AFF</td><td class="num">120-5/8"</td><td>Square cut &amp; scribe tight at both inside corners</td></tr>'
        '</tbody></table>'
    )
    br_takeoff = (
        '<table><thead><tr><th>Bedroom trim scope</th><th class="num">Frames / runs</th><th class="num">Cut pieces</th>'
        '<th class="num">Net length</th><th class="num">With 15% waste</th><th class="num">Packed sticks</th>'
        '<th class="num">Order sticks</th></tr></thead><tbody>'
        '<tr><td><strong>Picture-frame moulding — with Lower 2 behind bed</strong> (8-ft sticks)</td><td class="num">12</td><td class="num">48</td>'
        '<td class="num">144 LF</td><td class="num">165-5/8 LF</td><td class="num">20</td><td class="num"><strong>22</strong></td></tr>'
        '<tr><td><strong>Picture-frame moulding — without Lower 2 behind bed</strong> (8-ft sticks)</td><td class="num">11</td><td class="num">44</td>'
        '<td class="num">130 LF</td><td class="num">149-1/2 LF</td><td class="num">18</td><td class="num"><strong>20</strong></td></tr>'
        '<tr><td><strong>Middle chair rail — using 8-ft sticks</strong> (1 stud scarf per wall)</td><td class="num">2</td><td class="num">4</td>'
        '<td class="num">20-3/8 LF</td><td class="num">23-3/8 LF</td><td class="num">3</td><td class="num"><strong>4</strong></td></tr>'
        '<tr><td><strong>Middle chair rail — using 12-ft sticks</strong> (unbroken runs)</td><td class="num">2</td><td class="num">2</td>'
        '<td class="num">20-3/8 LF</td><td class="num">23-3/8 LF</td><td class="num">2</td><td class="num"><strong>3</strong></td></tr>'
        '</tbody></table>'
    )
    p.sheet('BR-05', 'Frame schedule & stick takeoff', [
        p.blk(f'<p><strong>{n} picture frames and 2 middle chair-rail runs on the North headboard wall and South wall (dark color-drench; tape walls before cutting).</strong></p>', 'wide'),
        p.blk(f'<table>{schedule_head(True)}<tbody>{body}</tbody></table>', 'wide'),
        p.h('Middle chair-rail schedule (separate from picture-frame moulding; never pool with Hallway gallery rail)'),
        p.blk(rail_tbl, 'wide'),
        p.h('Bedroom stick takeoff (kerf-aware: 95-1/2 in. usable per 8-ft stick, 1/8 in. kerf)'),
        p.blk(br_takeoff, 'wide'),
        p.brk('Open profile candidates (store choice)'),
        p.h('Open picture-frame moulding candidates — owner chooses one at store for all four rooms',
            'Drawings use the 1-3/4 in. candidate face width. Note: if the 3/4 in. thick frame candidate (item 123318) is picked, pair it with a 3/4 in. thick chair rail so frames do not stand proud of the rail.'),
        p.blk(profile_candidates_table('bedroom'), 'wide'),
        p.brk('Fastening schedule & site order of work'),
        p.h('Fastening and dry-room wood-sealing schedule'),
        p.blk(fastening_table(include_rail=True, include_pocket=False, include_infill=False), 'wide'),
        p.h('Site order of work (10 steps)'),
        p.blk(order_of_work_list('dark', has_infill=False), 'wide'),
    ], cont=['Open profile candidates', 'Fastening & site order of work'])
    return p


# ------------------------------------------------------------------------------------------------------------------
# 4. HALLWAY (Rev R5)
# ------------------------------------------------------------------------------------------------------------------
def hallway():
    p = Plan('h', 'Hallway trim', 'R5', 'Unit4-Hallway-Trim-Plan-Sheets_R5_EN', 'hallway', ['hall'])
    W = HALLW
    p.set_walls([W['E'], W['L'], W['R']])
    cover = [
        p.blk(f'<h1>Hallway trim — Builder Plan</h1>'
              f'<p class="lead">Three trimmed hallway walls (East entry wall, North doorway wall, South gallery wall) with a '
              f'decided gallery chair rail, five lower picture-frame panels, '
              f'an open upper gallery wall for artwork, and 1 horizontal receptacle on the South gallery wall opposite the Bathroom. '
              f'Individual-room Builder Plan, Revision R5, {ISSUE_DATE}.</p>'
              '<p><strong>Open frame profile (one store choice for all four rooms):</strong> Hallway lower panels share the single '
              'hardwood picture-frame profile chosen by the owner at the store across Living Room, Dining Room, Bedroom and Hallway '
              'from three 8-ft candidates (Sheet H-04c). Drawings use the 1-3/4 in. candidate face width; Hallway additionally carries '
              'its separate 2-1/2 in. gallery chair rail.</p>', 'lead'),
        p.blk('<div class="box lock"><div class="box-t">Settled and decided rules for the Hallway</div>'
              + decided_line('Hallway gallery chair rail sits with its top at 41 in. AFF (aligning with the upper-frame bottom across Living, Dining and Bedroom), above one tier of lower panels and a clear upper gallery wall.')
              + locked_line('North doorway wall framing: 1 lower panel on the wide middle stretch between the Bathroom door and Laundry closet door; the narrower west and east end stretches carry the gallery chair rail only.')
              + locked_line('Retained baseboards, door casings and confirmed 104 in. upper picture rail stay across all three walls (no ceiling crown exists in the Hallway).')
              + locked_line('Gallery rail terminations: mitred 45° self-return stopped 1/4 in. clear of retained door casings (and at the east outside corner by Living Room), 45° outside mitre wrap around the west outside corner, and square butt-and-scribe at inside corners.')
              + locked_line('One Hallway receptacle sits on the South gallery wall opposite the Bathroom, horizontal in the 4 in. gap above the retained baseboard (or verified existing spot) on shared Room Circuit 10.')
              + locked_line('Monochrome white color-drench finish across Hallway walls, lower panels, gallery rail, baseboards, casings, upper picture rail and ceiling.')
              + '</div>', 'lk'),
        p.blk('<div class="box open"><div class="box-t">Open owner selections and site checks</div>'
              + open_line('Picture-frame moulding profile (shared across all four rooms) and 2-1/2 in. gallery chair-rail profile: owner chooses at store (compared on Sheet H-04c).')
              + open_line('East entry wall panel outline: single picture-frame outline matching all other rooms (recommended) versus adding a second inner outline 2 in. inside the outer edge (uses the same 8-stick Hallway order).', 'Sheet H-01.')
              + open_line('Tape clear corner-to-casing and casing-to-casing spans on all three walls; verify Bathroom outward-swing door stop and Laundry bookcase-door sweep clearance; confirm Hallway outlet spot.', 'Sheets H-01 to H-03.')
              + open_line('Electrician confirms inactive status of the switch-height open wire box on the South gallery wall before flush plaster patching; confirm cover-plate style and white paint samples.', 'Sheets H-03, H-04.')
              + '</div>', 'op'),
        p.brk('How to read this plan; sheet list'),
        how_to_read(p, 'Vertical band heights are settled; horizontal clear spans between corners and door casings await steel tape before cutting.'),
        p.fig('fig-hall-legend', 'Line styles, outlet symbol and status tags used across this set.'),
        p.blk('<div class="box"><div class="box-t">Walls in the Hallway</div>'
              '<p><strong>East entry wall:</strong> Facing the unit entry door (1 lower panel). '
              '<strong>North doorway wall:</strong> Bathroom outward-swing door, wide middle stretch (1 lower panel), and Laundry bookcase door (0 outlets). '
              '<strong>South gallery wall:</strong> Long wall opposite the Bathroom with 3 equal lower panels, 1 horizontal outlet on Room Circuit 10, and the Dining Room door at the west end.</p></div>'),
        index_block(p, 13),
        p.brk('Hallway key plan'),
        p.fig('fig-hall-key', '<strong>Hallway key plan.</strong> North is up. East entry wall faces the entry door (1 panel); North doorway wall frames the middle stretch between Bathroom and Laundry doors; South gallery wall carries 3 equal lower panels and 1 horizontal receptacle.'),
    ]
    p.sheet('H-00', 'Cover: settled rules & open choices', cover)
    p.wall_sheet('H-01', 'East entry wall & rail terminations', 'fig-hall-e', W['E'], 'HALL-E', hold='Tape width & outline choice',
                 extra=[p.fig('fig-hall-ends', '<strong>Decided 2-1/2 in. gallery rail terminations.</strong> 1: Mitred self-return 1/4 in. clear of door casings and east outside corner. 2: 45° outside mitre wrap at west outside corner. 3: Square butt-and-scribe at inside corners.'),
                        p.fig('fig-hall-corner', '<strong>Typical mitred frame corner</strong> (left, drawn at 1-3/4 in. candidate width) and <strong>wall tape-fit sequence</strong> (right).')],
                 cont=['Hallway rail ends & frame corner'])
    p.wall_sheet('H-02', 'North doorway wall: middle panel & rail', 'fig-hall-l', W['L'], 'HALL-L', hold='Tape piers & door sweeps')
    p.wall_sheet('H-03', 'South gallery wall: 3 panels & outlet', 'fig-hall-r', W['R'], 'HALL-R', hold='Outlet & wire-box HOLD')

    hall_heights = vertical_heights_table([
        ('Retained baseboard top edge (confirmed)', 'Finished floor (0" AFF)', '9-1/2" AFF'),
        ('Horizontal outlet centreline (South gallery wall)', 'Midway in lower 4" reveal', '11-1/2" AFF'),
        ('Lower panel bottom outside edge', '4" above baseboard top', '13-1/2" AFF'),
        ('Lower panel top outside edge', '4" below gallery rail', '34-1/2" AFF'),
        ('Lower panel outside height', 'Bottom edge to top edge', '21"'),
        ('Decided 2-1/2" gallery chair-rail bottom edge', 'Finished floor (0" AFF)', '38-1/2" AFF'),
        ('Decided 2-1/2" gallery chair-rail top edge', 'Aligns with adjacent upper frames', '41" AFF'),
        ('Open upper gallery wall height (for artwork)', '41" rail top to 104" upper rail', '63"'),
        ('Retained upper-rail underside (confirmed)', 'Finished floor (0" AFF)', '104" AFF'),
    ])
    hall_body = (
        B.frame_rows(W['E'], W['E']['plain_name'], 'Verify width · 1 vs 2 outlines')
        + B.frame_rows(W['L'], W['L']['plain_name'], 'Verify clear span between casings')
        + B.frame_rows(W['R'], W['R']['plain_name'], 'Verify clear span to Dining casing')
    )
    hall_takeoff_tbl = (
        '<table><thead><tr><th>Hallway trim scope</th><th class="num">Panels / runs</th><th class="num">Cut pieces</th>'
        '<th class="num">Net length</th><th class="num">With 15% waste</th><th class="num">Packed sticks</th>'
        '<th class="num">Order sticks</th></tr></thead><tbody>'
        '<tr><td><strong>Lower panels — 5-panel single-outline layout</strong> (8-ft sticks)</td><td class="num">5</td><td class="num">20</td>'
        '<td class="num">43-7/8 LF</td><td class="num">50-1/2 LF</td><td class="num">7</td><td class="num"><strong>8</strong></td></tr>'
        '<tr><td><strong>East entry wall inner double-outline add-on (OPEN)</strong> (8-ft sticks)</td><td class="num">1</td><td class="num">4</td>'
        '<td class="num">7-5/8 LF</td><td class="num">8-3/4 LF</td><td class="num">0 added</td><td class="num"><strong>0 added (same 8)</strong></td></tr>'
        '<tr><td><strong>2-1/2" gallery chair rail — using 8-ft sticks</strong> (1 stud scarf on South)</td><td class="num">5</td><td class="num">6</td>'
        '<td class="num">19-3/4 LF</td><td class="num">22-5/8 LF</td><td class="num">3</td><td class="num"><strong>4</strong></td></tr>'
        '<tr><td><strong>2-1/2" gallery chair rail — using 12-ft sticks</strong> (unbroken runs)</td><td class="num">5</td><td class="num">5</td>'
        '<td class="num">19-3/4 LF</td><td class="num">22-5/8 LF</td><td class="num">2</td><td class="num"><strong>3</strong></td></tr>'
        '</tbody></table>'
    )
    p.sheet('H-04', 'Gallery rail alignment across rooms', [
        p.fig('fig-hall-hx', '<strong>Hallway gallery rail aligned with neighbouring rooms.</strong> '
              'The 41 in. gallery rail top aligns directly with the 41 in. upper-frame bottom seen through Living, Dining and Bedroom doorways.'),
        p.h('Hallway vertical height schedule (one measurement per row)'),
        p.blk(hall_heights),
        p.blk('<div class="box"><div class="box-t">Electrical coordination (South gallery wall)</div>'
              '<p>The Hallway receptacle uses a standard 4-1/2 in. × 2-3/4 in. horizontal 1-gang plate centred in the 4 in. gap above the retained baseboard (leaving 5/8 in. clear top and bottom) on the South gallery wall opposite the Bathroom, fed on shared Room Circuit 10 (daisy-chained with Dining Room). '
              'For circuit routing, open wire-box hold clearance and rough-in methods, see the <strong>Whole-Unit Electrical Plan</strong>.</p></div>'),
        p.brk('Hallway panel schedule & stick takeoff'),
        p.h('Hallway lower panel schedule (working widths before field tape)'),
        p.blk(f'<table>{schedule_head(True)}<tbody>{hall_body}</tbody></table>', 'wide'),
        p.h('Hallway stick takeoff (kerf-aware: 95-1/2 in. usable per 8-ft stick, 1/8 in. kerf; never pool 2-1/2 in. gallery rail with Bedroom rail)'),
        p.blk(hall_takeoff_tbl, 'wide'),
        p.brk('Open profile candidates (store choice)'),
        p.h('Open picture-frame moulding candidates — owner chooses one at store for all four rooms',
            'Drawings use the 1-3/4 in. candidate face width. Hallway additionally uses a separate solid hardwood gallery chair rail (see vertical height and takeoff tables above).'),
        p.blk(profile_candidates_table('hallway'), 'wide'),
        p.brk('Fastening schedule & site order of work'),
        p.h('Fastening and dry-room wood-sealing schedule'),
        p.blk(fastening_table(include_rail=True, include_pocket=False, include_infill=False), 'wide'),
        p.h('Site order of work (10 steps)'),
        p.blk(order_of_work_list('white', has_infill=False), 'wide'),
    ], cont=['Vertical heights & electrical coordination', 'Hallway panel schedule & stick takeoff', 'Open profile candidates', 'Fastening & site order of work'])
    return p


# ------------------------------------------------------------------------------------------------------------------
# 5. Layout refit, static HTML emission, and PDF printing (Selenium WebDriver + CDP fast path or plain Chrome CLI)
# ------------------------------------------------------------------------------------------------------------------
_DRV_CTX = None


def _get_driver():
    global _DRV_CTX
    if _DRV_CTX is not None:
        return _DRV_CTX[0]
    from selenium import webdriver
    from selenium.webdriver.chrome import options as chrome_options
    from selenium.webdriver.chrome import service as chrome_service

    td = tempfile.mkdtemp(prefix='trim_build_chr_')
    xdg_cfg = os.path.join(td, '.config')
    xdg_cache = os.path.join(td, '.cache')
    os.makedirs(os.path.join(xdg_cfg, 'chromium', 'Crash Reports'), exist_ok=True)
    os.makedirs(xdg_cache, exist_ok=True)
    env = {**os.environ, 'HOME': td, 'XDG_CONFIG_HOME': xdg_cfg, 'XDG_CACHE_HOME': xdg_cache, 'CHROME_CONFIG_HOME': xdg_cfg}
    opts = chrome_options.Options()
    for flag in ('--headless=new', '--no-sandbox', '--disable-dev-shm-usage', '--disable-gpu',
                 '--disable-software-rasterizer', '--disable-extensions', '--no-first-run',
                 '--no-default-browser-check', '--disable-crash-reporter', '--allow-file-access-from-files',
                 '--window-size=1280,1024', f'--user-data-dir={td}', f'--crash-dumps-dir={td}'):
        opts.add_argument(flag)
    drv = webdriver.Chrome(options=opts, service=chrome_service.Service(env=env))
    _DRV_CTX = (drv, td)
    return drv


def _close_driver():
    global _DRV_CTX
    if _DRV_CTX is not None:
        drv, td = _DRV_CTX
        _DRV_CTX = None
        try:
            drv.quit()
        except Exception:
            pass
        shutil.rmtree(td, ignore_errors=True)


def chrome_cli(*args, timeout=240):
    if not CHROME:
        raise SystemExit('Google Chrome was not found. Set CHROME=/path/to/chrome.')
    with tempfile.TemporaryDirectory() as prof:
        return subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                               f'--user-data-dir={prof}', *args],
                              check=True, capture_output=True, text=True, timeout=timeout)


def head(plan):
    is_es = getattr(plan, 'lang', 'en') == 'es'
    if is_es:
        import es_translate as ET
        title = f'Unidad 4 — {plan.name} — Plano de Obra — Rev {plan.rev} ({ET.ISSUE_DATE_ES}, ES)'
        lang = 'es'
    else:
        title = f'Unit 4 — {plan.name} — Builder Plan — Rev {plan.rev} ({ISSUE_DATE}, EN)'
        lang = 'en'
    return (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=1056">'
            f'<title>{title}</title><style>{CSS}</style></head><body>')


def refit(plan):
    src = (head(plan) + '<div id="out"></div>' + f'<div id="src" style="width:{BODY_W}px">' + ''.join(plan.blocks.values()) + '</div>'
           '<script type="application/json" id="specs">' + json.dumps(plan.specs).replace('</', '<\\/') + '</script>'
           '</body></html>')
    try:
        import selenium  # noqa: F401
        drv = _get_driver()
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td) / 'fit.html'
            tmp.write_text(src)
            drv.get(tmp.resolve().as_uri())
            drv.execute_async_script('const cb = arguments[arguments.length - 1]; document.fonts.ready.then(() => cb(true));')
            report = drv.execute_script(f'return ({PAGINATE})();')
    except ImportError:
        run = ('document.fonts.ready.then(() => { const r = (' + PAGINATE + ')(); const e = document.createElement("script"); '
               'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
        src_cli = src.replace('</body></html>', f'<script>{run}</script></body></html>')
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td) / 'fit.html'
            tmp.write_text(src_cli)
            dom = chrome_cli('--virtual-time-budget=8000', '--dump-dom', tmp.as_uri()).stdout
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


def print_pdf(html_path, pdf_path):
    try:
        import selenium  # noqa: F401
    except ImportError:
        chrome_cli('--no-pdf-header-footer', f'--print-to-pdf={pdf_path}', html_path.as_uri())
        return
    last_err = None
    for attempt in range(3):
        try:
            if attempt > 0:
                _close_driver()
                time.sleep(0.5)
            drv = _get_driver()
            drv.get(html_path.resolve().as_uri())
            drv.execute_async_script('const cb = arguments[arguments.length - 1]; document.fonts.ready.then(() => cb(true));')
            time.sleep(0.4)
            res = drv.execute_cdp_cmd('Page.printToPDF', {
                'landscape': False,
                'displayHeaderFooter': False,
                'printBackground': True,
                'preferCSSPageSize': True,
                'marginTop': 0, 'marginBottom': 0, 'marginLeft': 0, 'marginRight': 0,
            })
            pdf_path.write_bytes(base64.b64decode(res['data']))
            return
        except Exception as err:
            last_err = err
    raise last_err


def emit(plan, layout):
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
            warn.append(f"{mine[-1][0]}: {len(extra)} block(s) not in sheet-layout.json were added at its end; run --refit")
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
        is_es = getattr(plan, 'lang', 'en') == 'es'
        pg_str = f'{n} de {len(sheets)}' if is_es else f'{n} of {len(sheets)}'
        tb = ((spec['tb'] if sid == spec['id'] else spec['tb_cont'])
              .replace('§SID§', sid)
              .replace('§TITLE§', htmllib.escape(title))
              .replace('§PG_ES§', pg_str)
              .replace('§PG§', pg_str))
        cmt_lbl = f'HOJA {sid} · página {n} de {len(sheets)}' if is_es else f'SHEET {sid} · page {n} of {len(sheets)}'
        out.append(f'\n<!-- {cmt_lbl} · {title.replace("--", "—")} -->')
        out.append(f'<section class="sheet" data-sid="{sid}" data-title="{htmllib.escape(title)}">\n{body}\n{tb}\n</section>')
    out.append('</div></body></html>\n')
    return '\n'.join(out), [(sid, title) for sid, title, _, _ in sheets], warn


def main():
    try:
        only_arg = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else None
        en_plans = [fn() for fn in (living_room, dining_room, bedroom, hallway)]
        if only_arg:
            en_plans = [p for p in en_plans if p.folder == only_arg or p.code == only_arg]
        if '--en-only' in sys.argv:
            plans = en_plans
        else:
            import es_translate as ET
            es_plans = [ET.make_spanish_plan(p) for p in en_plans]
            plans = en_plans if '--es-only' not in sys.argv else []
            if '--en-only' not in sys.argv:
                plans = (en_plans + es_plans) if '--es-only' not in sys.argv else es_plans
        layout = json.loads(LAYOUT_FILE.read_text()) if LAYOUT_FILE.exists() else {}
        bad = []
        if '--refit' in sys.argv or (not layout and CHROME):
            if '--es-only' not in sys.argv and '--en-only' not in sys.argv and not only_arg:
                layout = {}
            for p in plans:
                if getattr(p, 'lang', 'en') == 'es':
                    import es_translate as ET
                    base_code = p.code[:-3]
                    if base_code in layout:
                        layout[p.code] = ET.translate_layout(layout[base_code])
                    else:
                        layout[p.code], b = refit(p)
                        bad += [(p.name, x['sid'], x['overflow']) for x in b]
                else:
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
                print_pdf(html_path, pdf_path)
                line += f' · {pdf_path.relative_to(ROOT)} {sha(pdf_path)[:12]}'
            print(line)
        for w in WARN + B.EDIT_NOTES:
            print('WARNING', w)
        if bad:
            print('NOT CLEAN: something does not fit on its sheet:', bad)
            return 1
        return 0
    finally:
        _close_driver()


if __name__ == '__main__':
    sys.exit(main())
