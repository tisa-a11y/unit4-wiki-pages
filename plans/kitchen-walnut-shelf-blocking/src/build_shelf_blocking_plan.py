#!/usr/bin/env python3
"""Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan (Builder Plan, Rev R1, EN, staged).

Built on the Gemini-authored kitchen wainscot and crown Builder Plan generator
(plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py on branch
feat/kitchen-wainscot-and-crown-20261216, PR 68): its Svg helper, fraction formatter,
title block, mini key plan, sheet CSS, DOM checker and plain-Chrome PDF build are copied
unchanged except where marked. Sheet bodies are in this file below (from sheets.py).
Facts: the 16 Dec shelving write-up, sections 3 to 5; kitchen and electrical records.
"""
from __future__ import annotations

from fractions import Fraction
import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent          # plans/kitchen-walnut-shelf-blocking/src
UNIT_JSON = HERE.parents[1] / 'trim-sheets' / 'src' / 'data' / 'unit-plan.json'   # shared trim-sheets unit plan
UNIT = json.loads(UNIT_JSON.read_text(encoding='utf-8'))

OUT_DIR = HERE.parent

STEM = 'builder-en'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))

FONT = "'DejaVu Sans','IBM Plex Sans',-apple-system,'Helvetica Neue',Arial,sans-serif"
ADDRESS = '1231 11th Ave, Unit 4'
ISSUE_DATE = '16 Dec 2026'

C = dict(
    fg='#1d2326',
    muted='#535e63',
    border='#cfd6d4',
    surface='#f4f5f3',
    paper='#ffffff',
    wall='#fbfbf8',
    frieze='#f1f3ef',
    primary='#1f5f7a',
    newfill='#d6e7ee',
    railfill='#bcd6e0',
    crown='#2b4c65',
    crownfill='#d3e2ec',
    stone='#7a7267',
    stonefill='#e7e2d8',
    tilefill='#f6f3ec',
    cab='#587073',
    cabfill='#cad8d9',
    open='#9a5b06',
    opensoft='#f7ecd9',
    lock='#2f6b3f',
    locksoft='#e4efe6',
    crimson='#a8281c',
    crimsonsoft='#f9e6e4',
    ret='#7b8589',
    retfill='#e6e8e4',
    ctx='#8a9296',
)


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


def fr(x: float) -> str:
    """Inches as mixed fraction to nearest 1/16, zero decimals."""
    neg = x < 0
    x = abs(x)
    n = round(x * 16)
    q = Fraction(n, 16)
    w = q.numerator // q.denominator
    f = q - w
    if f and w:
        s = f'{w}\u2011{f.numerator}/{f.denominator}'
    elif f:
        s = f'{f.numerator}/{f.denominator}'
    else:
        s = f'{w}'
    return ('-' if neg else '') + s


def inch(x: float) -> str:
    return fr(x) + '"'


class Svg:
    """Clean programmatic SVG builder with equal X/Y coordinate support and collision-free labels."""

    def __init__(self, w: float, h: float, fid: str, title: str):
        self.w = w
        self.h = h
        self.fid = fid
        self.title = title
        self.o: list[str] = []

    def defs(self) -> str:
        p = self.fid
        return (
            '<defs>'
            f'<pattern id="{p}-ret" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="7" height="7" fill="{C["retfill"]}"/>'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{C["ret"]}" stroke-width="1.4"/></pattern>'
            f'<pattern id="{p}-hold" width="9" height="9" patternUnits="userSpaceOnUse">'
            f'<rect width="9" height="9" fill="{C["crimsonsoft"]}"/>'
            f'<path d="M0 0L9 9M9 0L0 9" stroke="{C["crimson"]}" stroke-width="0.85" opacity="0.65"/></pattern>'
            f'<pattern id="{p}-cut" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="6" height="6" fill="#dcded9"/>'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["fg"]}" stroke-width="1.1"/></pattern>'
            f'<pattern id="{p}-tile" width="16" height="6" patternUnits="userSpaceOnUse">'
            f'<rect width="16" height="6" fill="{C["tilefill"]}"/>'
            f'<path d="M0 0H16M0 3H16M8 0V3M0 3V6" stroke="#d5cfc3" stroke-width="0.65" fill="none"/></pattern>'
            '</defs>'
        )

    def rect(self, x: float, y: float, w: float, h: float, fill: str = 'none', stroke: str | None = None,
             sw: float = 1.0, dash: str | None = None, rx: float = 0.0, op: float | None = None) -> None:
        a = f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if rx:
            a += f' rx="{rx}"'
        if op is not None:
            a += f' opacity="{op}"'
        self.o.append(a + '/>')

    def line(self, x1: float, y1: float, x2: float, y2: float, stroke: str = C['fg'],
             sw: float = 1.0, dash: str | None = None) -> None:
        a = f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        self.o.append(a + '/>')

    def poly(self, pts: list[tuple[float, float]], fill: str = 'none', stroke: str | None = None,
             sw: float = 1.0, dash: str | None = None, close: bool = True, op: float | None = None) -> None:
        d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + (' Z' if close else '')
        a = f'<path d="{d}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if op is not None:
            a += f' opacity="{op}"'
        self.o.append(a + '/>')

    def circle(self, x: float, y: float, r: float, fill: str = 'none', stroke: str | None = None, sw: float = 1.0) -> None:
        a = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.o.append(a + '/>')

    def text(self, x: float, y: float, s: str, size: float = 13.0, fill: str = C['fg'],
             anchor: str = 'start', weight: int | None = None, italic: bool = False,
             halo: bool = False, rot: float | None = None) -> None:
        a = f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}"'
        if anchor != 'start':
            a += f' text-anchor="{anchor}"'
        if weight:
            a += f' font-weight="{weight}"'
        if italic:
            a += ' font-style="italic"'
        if rot is not None:
            a += f' transform="rotate({rot} {x:.1f} {y:.1f})"'
        if halo:
            a += ' stroke="#ffffff" stroke-width="3.2" paint-order="stroke" stroke-linejoin="round"'
        self.o.append(a + f'>{esc(s)}</text>')

    def hdim(self, x1: float, x2: float, y: float, label: str, size: float = 12.5,
             color: str = C['fg'], below: bool = False, weight: int | None = 700) -> None:
        t = 4.5
        self.line(x1, y, x2, y, stroke=color, sw=1.0)
        for x in (x1, x2):
            self.line(x - t * 0.7, y + t, x + t * 0.7, y - t, stroke=color, sw=1.2)
            self.line(x, y - t - 1, x, y + t + 1, stroke=color, sw=0.7)
        if label:
            yy = y + size + 4 if below else y - 5
            self.text((x1 + x2) / 2, yy, label, size=size, fill=color, anchor='middle', weight=weight, halo=True)

    def vdim(self, x: float, y1: float, y2: float, label: str, size: float = 12.5,
             color: str = C['fg'], side: str = 'right', weight: int | None = 700) -> None:
        t = 4.5
        self.line(x, y1, x, y2, stroke=color, sw=1.0)
        for y in (y1, y2):
            self.line(x - t, y + t * 0.7, x + t, y - t * 0.7, stroke=color, sw=1.2)
            self.line(x - t - 1, y, x + t + 1, y, stroke=color, sw=0.7)
        if label:
            if side == 'right':
                self.text(x + 8, (y1 + y2) / 2 + 4.5, label, size=size, fill=color, anchor='start', weight=weight, halo=True)
            else:
                self.text(x - 8, (y1 + y2) / 2 + 4.5, label, size=size, fill=color, anchor='end', weight=weight, halo=True)

    def render(self) -> str:
        return (
            f'<svg id="{self.fid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
            f'role="img" aria-labelledby="{self.fid}-t" '
            f'style="width:{self.w:.0f}px;height:{self.h:.0f}px;display:block;font-family:{FONT};">'
            f'<title id="{self.fid}-t">{esc(self.title)}</title>'
            + self.defs()
            + f'<rect x="0" y="0" width="{self.w:.0f}" height="{self.h:.0f}" fill="#ffffff"/>'
            + ''.join(self.o)
            + '</svg>'
        )


def badge(kind: str, word: str) -> str:
    return f'<span class="badge {kind}">{esc(word)}</span>'


def arrow_poly(g: Svg, tip_x: float, tip_y: float, dx: float, dy: float, color: str, sz: float = 5.0) -> None:
    """Vector arrowhead so zero Unicode arrow characters appear in visible SVG text."""
    px, py = -dy, dx
    g.poly([
        (tip_x, tip_y),
        (tip_x - dx * sz + px * sz * 0.58, tip_y - dy * sz + py * sz * 0.58),
        (tip_x - dx * sz - px * sz * 0.58, tip_y - dy * sz - py * sz * 0.58),
    ], fill=color)


KIT_FACES = {
    'KN': {'from': (-4.973, 0.259), 'to': (-2.039, 0.259), 'facing': 'N'},
    'KE': {'from': (-2.039, 0.259), 'to': (-2.029, 3.460), 'facing': 'E'},
    'KS': {'from': (-5.763, 3.466), 'to': (-2.029, 3.460), 'facing': 'S'},
    'KW_RNG': {'from': (-4.973, 0.259), 'to': (-4.960, 1.942), 'facing': 'W'},
    'KW_STEP': {'from': (-5.760, 1.948), 'to': (-4.960, 1.942), 'facing': 'N'},
    'KW_NOOK': {'from': (-5.760, 1.948), 'to': (-5.763, 3.466), 'facing': 'W'},
}


def mini_key(sid: str, face_key: str | None = None, rooms: list[str] | None = None) -> str:
    k, x0, y0 = 7.2, -5.85, -2.35
    w, h = 118.0, 58.0
    PX = lambda x: 3 + (x - x0) * k
    PY = lambda y: 3 + (y - y0) * k
    pts = lambda poly: ' '.join(f'{PX(a):.1f},{PY(b):.1f}' for a, b in poly)
    mk_id = 'mk-' + re.sub(r'[^a-z0-9]+', '-', sid.lower()).strip('-')
    o = [
        f'<svg id="{mk_id}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {w:.0f} {h:.0f}" style="width:{w:.0f}px;height:{h:.0f}px;display:block;font-family:{FONT};">',
        f'<polygon points="{pts(UNIT["floor_union"])}" fill="#f1f2ef" stroke="#6b7478" stroke-width="0.7"/>',
    ]
    for r in (rooms or ['kitchen']):
        if r in UNIT.get('rooms', {}):
            o.append(f'<polygon points="{pts(UNIT["rooms"][r]["poly"])}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.8"/>')
    if face_key and face_key in KIT_FACES:
        f = KIT_FACES[face_key]
        (ax, ay), (bx, by) = f['from'], f['to']
        o.append(f'<line x1="{PX(ax):.1f}" y1="{PY(ay):.1f}" x2="{PX(bx):.1f}" y2="{PY(by):.1f}" stroke="#a8281c" stroke-width="2.8" stroke-linecap="round"/>')
        dx, dy = {'N': (0, -1), 'S': (0, 1), 'E': (1, 0), 'W': (-1, 0)}[f['facing']]
        mx, my = (ax + bx) / 2, (ay + by) / 2
        tx, ty, hx, hy = mx - dx * 1.35, my - dy * 1.35, mx - dx * 0.3, my - dy * 0.3
        o.append(f'<line x1="{PX(tx):.1f}" y1="{PY(ty):.1f}" x2="{PX(hx):.1f}" y2="{PY(hy):.1f}" stroke="#a8281c" stroke-width="1.4"/>')
    nx = 109
    o.append(
        f'<line x1="{nx}" y1="50" x2="{nx}" y2="23" stroke="#1d2326" stroke-width="1.2"/>'
        f'<polygon points="{nx},17 {nx - 3.5},24 {nx + 3.5},24" fill="#1d2326"/>'
        f'<text x="{nx}" y="13" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1d2326">N</text></svg>'
    )
    return ''.join(o)


def title_block(sid: str, title: str, sub: str, hold: str, scale_note: str,
                pg: int, total_pg: int, face_key: str | None = None, rooms: list[str] | None = None) -> str:
    return (
        '<div class="tb">'
        f'<div class="tb-cell tb-key">{mini_key(sid, face_key, rooms)}</div>'
        '<div class="tb-cell tb-main">'
        f'<div class="tb-proj small">{esc(ADDRESS)} · Kitchen South Wall</div>'
        f'<div class="tb-title">{esc(title)}</div>'
        f'<div class="tb-sub small">{esc(sub)}</div>'
        '</div>'
        '<div class="tb-cell tb-status">'
        '<div class="tb-st small">Staged Builder Plan · EN · DRAFT</div>'
        '<div class="small">From the subfloor: add about 3/4\u00a0in.</div>'
        f'<div class="tb-hold small">{esc(hold)}</div>'
        '</div>'
        '<div class="tb-cell tb-rev">'
        f'<div class="small"><strong>Rev R1</strong> · {ISSUE_DATE}</div>'
        f'<div class="small">{esc(scale_note)}</div>'
        '<div class="small">Sizes in inches and fractions</div>'
        '</div>'
        '<div class="tb-cell tb-id">'
        f'<div class="tb-sid">{esc(sid)}</div>'
        f'<div class="tb-pg small">{pg} of {total_pg}</div>'
        '</div>'
        '</div>'
    )


# -----------------------------------------------------------------------------
# SVG FIGURES (100% VERIFIED ZERO-CLIP & ZERO-OVERLAP)
# -----------------------------------------------------------------------------


CSS = r"""
:root {
  --fg: #1d2326;
  --muted: #535e63;
  --border: #cfd6d4;
  --primary: #1f5f7a;
  --crown: #2b4c65;
  --surface: #f4f5f3;
  --lock: #2f6b3f;
  --lock-soft: #e4efe6;
  --open: #9a5b06;
  --open-soft: #f7ecd9;
  --crimson: #a8281c;
  --crimson-soft: #f9e6e4;
}
@page {
  size: letter landscape;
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
  color: var(--fg);
  font-family: 'DejaVu Sans', 'IBM Plex Sans', -apple-system, 'Helvetica Neue', Arial, sans-serif;
  font-size: 10.5pt;
  line-height: 1.28;
}
.sheet {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  width: 1056px;
  height: 815px;
  padding: 16px 22px 12px;
  overflow: hidden;
  break-after: page;
  page-break-after: always;
  background: #ffffff;
}
.sheet:last-of-type {
  break-after: auto;
  page-break-after: auto;
}
.body {
  height: 712px;
  overflow: hidden;
}
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  height: 712px;
}
.grid-elev {
  display: grid;
  grid-template-columns: 606px 1fr;
  gap: 12px;
  height: 712px;
}
.grid-elev-range {
  display: grid;
  grid-template-columns: 558px 1fr;
  gap: 12px;
  height: 712px;
}
.grid-elev-east {
  display: grid;
  grid-template-columns: 622px 1fr;
  gap: 12px;
  height: 712px;
}
.grid-elec {
  display: grid;
  grid-template-columns: 488px 1fr;
  gap: 12px;
  height: 712px;
}
.col {
  min-width: 0;
  overflow: hidden;
}
h1 {
  font-size: 15pt;
  font-weight: 800;
  line-height: 1.16;
  margin: 0 0 4px;
  color: var(--primary);
}
h2 {
  font-size: 11.5pt;
  font-weight: 700;
  line-height: 1.2;
  margin: 0 0 5px;
  padding-bottom: 2px;
  border-bottom: 1.5px solid var(--primary);
  color: var(--primary);
}
p {
  font-size: 10pt;
  line-height: 1.25;
  margin: 0 0 5px;
}
ul, ol {
  margin: 0 0 5px;
  padding-left: 17px;
}
li {
  font-size: 10pt;
  line-height: 1.23;
  margin-bottom: 2px;
}
.box {
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  background: var(--surface);
  border-radius: 4px;
  padding: 6px 8px;
  margin-bottom: 6px;
}
.box.lock { border-left-color: var(--lock); background: var(--lock-soft); }
.box.open { border-left-color: var(--open); background: var(--open-soft); }
.box.hold { border-left-color: var(--crimson); background: var(--crimson-soft); }
.box-t {
  font-size: 10pt;
  font-weight: 700;
  margin-bottom: 3px;
}
.note {
  font-size: 10pt;
  line-height: 1.23;
  margin-bottom: 3px;
}
.note:last-child { margin-bottom: 0; }
.badge {
  display: inline-block;
  font-size: 9pt;
  font-weight: 700;
  line-height: 1.05;
  padding: 1px 4px;
  border-radius: 3px;
  border: 1px solid;
  vertical-align: 1px;
  white-space: nowrap;
}
.badge.lock { color: var(--lock); border-color: var(--lock); background: var(--lock-soft); }
.badge.rec { color: var(--fg); border-color: var(--fg); background: #ffffff; }
.badge.prop { color: var(--open); border-color: var(--open); border-style: dashed; background: var(--open-soft); }
.badge.hold { color: var(--crimson); border-color: var(--crimson); background: var(--crimson-soft); }
.small, .caption {
  font-size: 9pt;
  line-height: 1.2;
}
.caption {
  color: var(--muted);
  margin-top: 4px;
}
.svg-wrap {
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 2px;
  background: #ffffff;
  display: inline-block;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0 6px;
}
th, td {
  text-align: left;
  padding: 3px 5px;
  font-size: 10pt;
  line-height: 1.2;
  vertical-align: top;
}
th {
  background: var(--primary);
  color: #ffffff;
  font-weight: 700;
}
td { border-bottom: 1px solid var(--border); }
tbody tr:nth-child(even) { background: var(--surface); }
th.num, td.num {
  text-align: right;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
.tb {
  height: 64px;
  border: 1.5px solid var(--fg);
  display: grid;
  grid-template-columns: 124px 1fr 242px 172px 84px;
  background: #ffffff;
}
.tb-cell {
  padding: 3px 6px;
  border-left: 1px solid var(--fg);
  overflow: hidden;
}
.tb-cell.tb-key {
  border-left: 0;
  padding: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.tb-proj { color: var(--muted); white-space: nowrap; }
.tb-title { font-size: 10.5pt; font-weight: 700; line-height: 1.18; white-space: nowrap; }
.tb-sub { color: var(--fg); white-space: nowrap; }
.tb-st { font-weight: 700; color: var(--primary); }
.tb-hold { font-weight: 700; color: var(--crimson); white-space: nowrap; }
.tb-id { text-align: center; }
.tb-sid { font-size: 12.5pt; font-weight: 800; line-height: 1.2; color: var(--primary); }
.tb-pg { color: var(--muted); }
@media screen {
  body { background: #7d8386; }
  .sheet { margin: 14px auto; box-shadow: 0 1px 8px rgba(0,0,0,.45); }
}
"""



# -----------------------------------------------------------------------------
# KITCHEN SOUTH WALL: WALNUT SHELF BLOCKING & SHELF PLAN (R1, EN) — sheet bodies
# Facts come from the 16 Dec 2026 shelving write-up (sections 3 to 5), the kitchen
# and electrical records and the site photos. Every number lives once in D.
# Number style (readability pass): number, a non-breaking space, then "in.";
# fractions written trade style 68-1/4 in. (Unicode glyphs cannot show 11/16 or 15/16).
# -----------------------------------------------------------------------------

T_BUILDUP = 0.75   # finished floor build-up, estimated, check on site
NB = ' '

D = dict(
    wall=147.0, ceiling=121.5,
    counter=36.0, upstand=40.0,
    bases=[(0.0, 36.0, ['Lazy susan corner base', '36 in. wide']), (36.0, 51.0, ['15 in.', 'base']),
           (51.0, 75.0, ['Dishwasher bay', '24 in. wide']), (75.0, 108.0, ['Sink base', '33 in. wide'])],
    filler=(108.0, 111.5),
    upper=(0.0, 24.0, 54.0, 94.0), crown=(94.0, 97.0, 26.5),
    shelf_x=(26.5, 66.0), shelf_gap=2.5, shelf_bottoms=[54.0, 68.25, 82.5], shelf_t=1.75, shelf_d=11.0,
    # Localized hardware mounting zones ONLY (never full-width horizontal bars):
    lr_x=[(29.0, 36.0), (56.5, 63.5)],
    lr_z=[(46.0, 56.5), (60.25, 70.75), (74.5, 85.0)],
    mid_x=(43.5, 49.0),
    mid_z=[(52.5, 56.5), (66.75, 70.75), (81.0, 85.0)],
    m3_cl=[33.0, 59.0], m3_leg=7.375,
    aksel=(29.25, 63.25),
    win=(72.875, 106.6875), sill=45.9375, head=104.0625, casing_edge=(68.5, 69.5),
    s1=30.0, s2=55.0, s_aff_e=42.0,
    pipe=20.0, pie=(26.0, 59.0),
    door_casing=114.0, door=(116.375, 142.25), door_h=78.625,
)


def IN(x: float) -> str:
    """A measurement: number, non-breaking space, in."""
    return f'{fr(x)}{NB}in.'


def RNG(a: float, b: float, about: bool = False) -> str:
    return f'{IN(a)} to {"about " if about else ""}{IN(b)}'


def sub(x: float) -> str:
    return IN(x + T_BUILDUP)


FLOOR_WORDS = ('Heights are above the finished floor. The floor is bare subfloor now: '
               f'add the floor build-up, about {IN(T_BUILDUP)} (check on site), to measure from the subfloor.')


def svg_south_wall() -> str:
    w, h = 1004, 700
    g = Svg(w, h, 'svg-ksh01', 'South wall elevation, facing south, SE corner at 0 in. on the left')
    s = 4.0
    ox, top = 200, 80
    X = lambda x: ox + x * s
    Y = lambda z: top + (D['ceiling'] - z) * s
    g.rect(X(0), Y(D['ceiling']), D['wall'] * s, D['ceiling'] * s, fill=C['wall'], stroke=C['fg'], sw=2.0)
    # New 4 in. painted perimeter ceiling crown (117-1/2 in. to 121-1/2 in. AFF, locked context)
    g.rect(X(0), Y(D['ceiling']), D['wall'] * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=0.9)
    # pie safe outline (estimated)
    px0, px1 = D['pie']
    for px in (px0, px1):
        g.poly([(X(px), Y(D['counter'])), (X(px), Y(107.5))], stroke=C['open'], sw=1.6, dash='7 4', close=False)
    g.text(X((px0 + px1) / 2), Y(112.5), f'Old pie safe recess, about {RNG(px0, px1)}', size=11.5, fill=C['open'], anchor='middle', weight=700, halo=True)
    g.text(X((px0 + px1) / 2), Y(109.0), 'top end: check on site', size=11.5, fill=C['open'], anchor='middle', halo=True)
    # bases + counter
    for x0, x1, lines in D['bases']:
        g.rect(X(x0), Y(D['counter'] - 1.5), (x1 - x0) * s, (D['counter'] - 1.5) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.0)
        g.text(X((x0 + x1) / 2), Y(18.5), lines[0], size=11.5, anchor='middle', weight=700)
        g.text(X((x0 + x1) / 2), Y(14.5), lines[1], size=11.5, anchor='middle', weight=700 if lines[1] == 'base' else None, fill=C['fg'] if lines[1] == 'base' else C['muted'])
    f0, f1 = D['filler']
    g.rect(X(f0), Y(D['counter'] - 1.5), (f1 - f0) * s, (D['counter'] - 1.5) * s, fill='#ffffff', stroke=C['cab'], sw=1.0, dash='3 2')
    g.rect(X(0), Y(D['counter']), f1 * s, 1.5 * s, fill=C['stonefill'], stroke=C['stone'], sw=1.0)
    g.rect(X(0), Y(D['upstand']), f1 * s, 4.0 * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)
    ux0, ux1, ub, ut = D['upper']
    g.rect(X(ux0), Y(ut), (ux1 - ux0) * s, (ut - ub) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.2)
    g.text(X(12), Y(76), 'SE corner', size=11.5, anchor='middle', weight=700)
    g.text(X(12), Y(72.5), 'upper', size=11.5, anchor='middle', weight=700)
    c0, c1, cx = D['crown']
    g.rect(X(0), Y(c1), cx * s, (c1 - c0) * s, fill=C['crownfill'], stroke=C['crown'], sw=1.0)
    # Subtle dashed outline of ONLY the localized hardware mounting zones behind drywall
    for x0, x1 in D['lr_x']:
        for z0, z1 in D['lr_z']:
            g.rect(X(x0), Y(z1), (x1 - x0) * s, (z1 - z0) * s, fill='none', stroke=C['ret'], sw=1.0, dash='3 2')
    mx0, mx1 = D['mid_x']
    for z0, z1 in D['mid_z']:
        g.rect(X(mx0), Y(z1), (mx1 - mx0) * s, (z1 - z0) * s, fill='none', stroke=C['ret'], sw=1.0, dash='3 2')
    # Window casing frame + South window opening (drawn before shelf labels)
    wx0, wx1 = D['win']
    ce0, _ = D['casing_edge']
    cw = wx0 - ce0
    g.rect(X(ce0), Y(D['head'] + cw), (wx1 - wx0 + 2 * cw) * s, (D['head'] - D['sill'] + 2 * cw) * s, fill='#f7f4ee', stroke=C['open'], sw=1.2, dash='5 3')
    g.rect(X(wx0), Y(D['head']), (wx1 - wx0) * s, (D['head'] - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.4)
    g.text(X((wx0 + wx1) / 2), Y(78), 'South window', size=12, anchor='middle', weight=700)
    g.text(X((wx0 + wx1) / 2), Y(73.5), 'dashed: window casing', size=11.5, anchor='middle', fill=C['open'])
    # Three walnut shelves with visible 2-1/2 in. gaps at BOTH ends
    sx0, sx1 = D['shelf_x']
    for b in D['shelf_bottoms']:
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, D['shelf_t'] * s, fill='#5b3a23', stroke='#3a2414', sw=1.0)
    g.text(X(46.25), Y(89.5), f'2\u20111/2{NB}in. gap each side', size=11.5, fill='#4a2d18', anchor='middle', weight=700, halo=True)
    for xx, nm in ((D['s1'], 'Left outlet'), (D['s2'], 'Right outlet')):
        g.rect(X(xx) - 8, Y(D['s_aff_e']) - 5, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.6)
        g.text(X(xx), Y(D['s_aff_e']) - 9, nm, size=11.5, anchor='middle', weight=700, fill=C['primary'], halo=True)
    g.line(X(D['pipe']), Y(D['counter']), X(D['pipe']), Y(52), stroke=C['crimson'], sw=1.6, dash='2 3')
    d0, d1 = D['door']
    g.rect(X(D['door_casing']), Y(D['door_h'] + 2.5), (d1 + 2.5 - D['door_casing']) * s, (D['door_h'] + 2.5) * s, fill='#ffffff', stroke=C['ctx'], sw=1.0)
    g.rect(X(d0), Y(D['door_h']), (d1 - d0) * s, D['door_h'] * s, fill='#f3f1ec', stroke=C['fg'], sw=1.2)
    g.text(X((d0 + d1) / 2), Y(46), 'Rear door', size=12, anchor='middle', weight=700)
    g.text(X((d0 + d1) / 2), Y(42.5), f'{IN(D["door_h"])} high', size=11.5, anchor='middle', fill=C['muted'])
    g.line(X(0) + 22, 12, X(0) + 4, 12, stroke=C['primary'], sw=1.7)
    arrow_poly(g, X(0) + 2, 12, -1, 0, C['primary'], 5.0)
    g.text(X(0) + 28, 16, f'Left corner: 0{NB}in. (East)', size=12.0, weight=700, fill=C['primary'])
    g.text(X(D['wall']) - 28, 16, 'Toward rear door (West)', size=12.0, weight=700, fill=C['primary'], anchor='end')
    g.line(X(D['wall']) - 22, 12, X(D['wall']) - 4, 12, stroke=C['primary'], sw=1.7)
    arrow_poly(g, X(D['wall']) - 2, 12, 1, 0, C['primary'], 5.0)
    g.text(X(D['wall'] / 2), 16, 'Facing window wall (South)', size=12.0, weight=700, anchor='middle')
    # top chain of widths
    cy = Y(D['ceiling']) - 10
    chain = [0, 24, 26.5, 66.0, 68.5, 72.875, 106.6875, 114.0, 116.375, 142.25, 147.0]
    for a, b in zip(chain, chain[1:]):
        wid = (b - a) * s
        g.hdim(X(a), X(b), cy, IN(b - a) if wid > 60 else '', size=11.5)
    for a, b, r in [(24, 26.5, 1), (66.0, 68.5, 1), (68.5, 72.875, 2), (106.6875, 114.0, 1), (114.0, 116.375, 2)]:
        g.text(X((a + b) / 2), cy - (20 if r == 1 else 34), IN(b - a), size=11.5, anchor='middle', weight=700, halo=True)
    by = Y(0) + 20
    g.text(X(0), by + 2, f'Floor line: 0{NB}in. at the finished floor.', size=11.5, fill=C['muted'])
    g.hdim(X(0), X(D['wall']), by + 22, f'{IN(D["wall"])} south wall, SE corner to SW corner', size=12.5, below=True)
    # key heights, larger and bolder
    lx = ox - 12
    hs = [(D['counter'], f'counter {IN(36)}'), (D['sill'], f'sill {IN(D["sill"])}'), (54.0, f'shelf 1 bottom {IN(54)}'),
          (68.25, f'shelf 2 bottom {IN(68.25)}'), (82.5, f'shelf 3 bottom {IN(82.5)}'), (94.0, f'upper top {IN(94)}'),
          (D['head'], f'window head {IN(D["head"])}'), (D['ceiling'], f'ceiling {IN(D["ceiling"])}')]
    for z, lab in hs:
        g.line(lx - 4, Y(z), ox, Y(z), stroke=C['fg'], sw=0.8)
        g.text(lx - 6, Y(z) + 4.5, lab, size=13, anchor='end', weight=800, halo=True)
    g.line(lx, Y(0), lx, Y(D['ceiling']), stroke=C['fg'], sw=0.8)
    # legend below the drawing
    ly = by + 64
    leg = [
        (0, 'Brown: walnut shelves (2\u20111/2 in. gap at cabinet and window casing)', '#5b3a23'),
        (0, 'Grey dash: localized hardware blocking patches (never full-row)', C['ret']),
        (0, f'Red dots: pipe, about 20{NB}in. from the corner (check on site)', C['crimson']),
        (1, 'Orange dash: old pie safe outline (seal top gap first)', C['open']),
        (1, 'Orange frame: window casing outer edge (measure before cutting shelves)', C['open']),
        (1, 'Blue top band: new 4 in. ceiling crown (117\u20111/2 in. to 121\u20111/2 in. AFF)', C['crown']),
    ]
    rows = {0: 0, 1: 0}
    for col, t, c in leg:
        g.text(X(0) - 190 + col * 470, ly + rows[col] * 17, t, size=11.5, weight=700, fill=c)
        rows[col] += 1
    g.text(X(D['wall']) - 4, by + 2, 'Equal horizontal and vertical scale (about 1/2 in. per ft on paper)', size=11.5, anchor='end', fill=C['muted'])
    return g.render()


def svg_blocking_zoom() -> str:
    w, h = 604, 628
    g = Svg(w, h, 'svg-ksh02', 'Localized hardware blocking zones from 0 in. left corner to window, facing south')
    s = 6.65
    x_lo, x_hi, z_lo, z_hi = 0.0, 78.0, 38.0, 90.0
    ox, top = 16, 68
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda z: top + (z_hi - z) * s
    g.rect(X(x_lo), Y(z_hi), (x_hi - x_lo) * s, (z_hi - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    g.line(X(0), Y(z_hi), X(0), Y(z_lo), stroke=C['open'], sw=2.4)
    g.circle(X(0), Y(z_lo), 4.0, fill=C['open'])
    g.rect(X(x_lo), Y(D['upstand']), (x_hi - x_lo) * s, (D['upstand'] - z_lo) * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)
    # Left corner upper cabinet (0 to 24 in.)
    g.rect(X(0), Y(z_hi), 24 * s, (z_hi - 54) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    for k, t in enumerate(('Left corner', 'upper cab.', f'0 to {IN(24)}')):
        g.text(X(12), Y(74 - 3.0 * k), t, size=11.5, anchor='middle', weight=700)
    # Window casing (68-1/2 to 72-7/8 in.) + South window (72-7/8 to 78 in.)
    ce0 = D['casing_edge'][0]
    wx0 = D['win'][0]
    g.rect(X(ce0), Y(z_hi), (wx0 - ce0) * s, (z_hi - D['sill'] + 1) * s, fill='#f7f4ee', stroke=C['open'], sw=1.2, dash='4 2')
    g.text(X((ce0 + wx0) / 2), Y(73), 'window casing', size=11.5, anchor='middle', fill=C['open'], weight=700, rot=-90)
    g.rect(X(wx0), Y(z_hi), (x_hi - wx0) * s, (z_hi - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.2)
    g.text(X((wx0 + x_hi) / 2), Y(73), 'window', size=11.5, anchor='middle', weight=700, rot=-90)
    # ONLY the localized zones where mounting hardware attaches (never full horizontal rows):
    for x0, x1 in D['lr_x']:
        for z0, z1 in D['lr_z']:
            g.rect(X(x0), Y(z1), (x1 - x0) * s, (z1 - z0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    mx0, mx1 = D['mid_x']
    for z0, z1 in D['mid_z']:
        g.rect(X(mx0), Y(z1), (mx1 - mx0) * s, (z1 - z0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    g.text(X(32.5), Y(z_hi) - 19, 'Left col.', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    g.text(X(32.5), Y(z_hi) - 5, f'{fr(29)}–{IN(36)}', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    g.text(X(46.25), Y(z_hi) - 19, 'Center col.', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    g.text(X(46.25), Y(z_hi) - 5, f'{fr(43.5)}–{IN(49)}', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    g.text(X(60.0), Y(z_hi) - 19, 'Right col.', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    g.text(X(60.0), Y(z_hi) - 5, f'{fr(56.5)}–{IN(63.5)}', size=11.5, anchor='middle', fill=C['primary'], weight=700, halo=True)
    # Three walnut shelves (26-1/2 in. to 66 in.) showing clear 2-1/2 in. gaps at BOTH ends
    sx0, sx1 = D['shelf_x']
    for idx, b in enumerate(D['shelf_bottoms'], start=1):
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, D['shelf_t'] * s, fill='#8a5a36', stroke='#3a2414', sw=1.2, op=0.84)
        g.text(X(46.25), Y(b + D['shelf_t'] + 1.25), f'Shelf {idx} bottom {IN(b)}', size=11.5, anchor='middle', fill='#3a2414', weight=800, halo=True)
    # Explicit 2-1/2 in. gap guides at left (24 to 26-1/2) and right (66 to 68-1/2)
    for gx0, gx1 in ((24.0, sx0), (sx1, ce0)):
        g.line(X(gx0), Y(54.0), X(gx0), Y(z_lo + 6.5), stroke='#5b3a23', sw=0.9, dash='2 2')
        g.line(X(gx1), Y(54.0), X(gx1), Y(z_lo + 6.5), stroke='#5b3a23', sw=0.9, dash='2 2')
    g.text(X(24.0), Y(48.8), f'{IN(2.5)} gap', size=11.5, anchor='end', fill='#5b3a23', weight=700, halo=True)
    g.text(X(67.25), Y(44.0), f'{IN(2.5)} gap', size=11.5, anchor='middle', fill='#5b3a23', weight=700, halo=True)
    for xx, nm in ((D['s1'], 'Left outlet'), (D['s2'], 'Right outlet')):
        g.rect(X(xx) - 1.875 * s, Y(D['s_aff_e']) - 1.125 * s, 3.75 * s, 2.25 * s, fill='#ffffff', stroke=C['primary'], sw=1.6)
        g.text(X(xx), Y(D['s_aff_e']) - 12, nm, size=11.5, anchor='middle', weight=700, fill=C['primary'], halo=True)
    g.line(X(D['pipe']), Y(z_lo), X(D['pipe']), Y(46.5), stroke=C['crimson'], sw=2.0, dash='2 3')
    g.text(X(D['pipe']) - 4, Y(43.8), 'pipe', size=11.5, fill=C['crimson'], anchor='end', weight=700, halo=True)
    g.text(X(2.0), Y(z_lo) - 6, f'0{NB}in. left corner · stone upstand to {IN(40)}', size=11.5, fill=C['open'], weight=700)
    g.hdim(X(sx0), X(sx1), Y(z_lo) + 24, f'Shelves: {RNG(sx0, sx1, about=True)} ({IN(2.5)} gap both ends)', size=12, below=True)
    g.line(X(x_lo) + 20, 14, X(x_lo) + 4, 14, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(x_lo) + 2, 14, -1, 0, C['primary'], 4.8)
    g.text(X(x_lo) + 25, 18, f'Left corner: hook tape at 0{NB}in. (East)', size=11.5, weight=700, fill=C['primary'])
    g.text(X(x_hi) - 24, 18, 'Toward window (West)', size=11.5, weight=700, fill=C['primary'], anchor='end')
    g.line(X(x_hi) - 18, 14, X(x_hi) - 4, 14, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(x_hi) - 2, 14, 1, 0, C['primary'], 4.8)
    rxl = X(x_hi) + 4
    for z in (46.0, 56.5, 60.25, 70.75, 74.5, 85.0):
        g.line(X(x_hi), Y(z), rxl + 2, Y(z), stroke=C['fg'], sw=0.7)
        g.text(rxl + 4, Y(z) + 4.5, IN(z), size=12.5, weight=800)
    g.text(X(x_lo), Y(z_lo) + 66, 'Grey hatch shows ONLY the 3 columns where shelf hardware mounts (no full-row bars).', size=11.5, fill=C['muted'])
    g.text(X(x_lo), Y(z_lo) + 82, 'Add site scrap blocking only where an existing stud does not already cover a patch.', size=11.5, fill=C['muted'])
    return g.render()


def svg_section() -> str:
    w, h = 470, 430
    g = Svg(w, h, 'svg-ksh03', 'Section through Row 1 and Shelf 1, side view')
    s = 17.0
    ox, top = 200, 46
    X = lambda d: ox + d * s          # d = inches from finished wall face into the room (negative = into wall)
    Y = lambda z: top + (61.0 - z) * s
    g.rect(X(-0.5 - 3.5), Y(61), 3.5 * s, (61 - 45) * s, fill='#efe6d6', stroke=C['ctx'], sw=1.0)
    g.text(X(-2.75), Y(46.4), 'stud', size=11.5, anchor='middle', fill=C['muted'])
    b0, b1 = D['lr_z'][0]
    g.rect(X(-2.0), Y(b1), 1.5 * s, (b1 - b0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.4)
    g.rect(X(-0.5), Y(61), 0.5 * s, (61 - 45) * s, fill='#f4f4f2', stroke=C['fg'], sw=1.0)
    sb = D['shelf_bottoms'][0]
    g.rect(X(0), Y(sb + D['shelf_t']), D['shelf_d'] * s, D['shelf_t'] * s, fill='#8a5a36', stroke='#3a2414', sw=1.2)
    g.line(X(0), Y(sb + D['shelf_t'] / 2), X(6.0), Y(sb + D['shelf_t'] / 2), stroke='#222', sw=3.0)
    zz = 55.4
    g.line(X(0), Y(zz), X(-2.5), Y(zz), stroke=C['crimson'], sw=2.2)
    g.rect(X(-2.5) - 2, Y(zz + 0.9), 0.5 * s + 4, 1.8 * s, fill=C['crimsonsoft'], stroke=C['crimson'], sw=0.8, dash='2 2', op=0.85)
    for k, t in enumerate(('wood blocking', '(site scrap)')):
        g.text(X(-4.25) - 8, Y(b1) + 12 + 15 * k, t, size=11.5, anchor='end', weight=700 if k == 0 else None, halo=True)
    for k, t in enumerate(('screw tip:', 'no cable here')):
        g.text(X(-4.25) - 8, Y(b0) - 18 + 15 * k, t, size=11.5, anchor='end', fill=C['crimson'], weight=700, halo=True)
    g.text(X(0.3), Y(60.3), f'1/2{NB}in. drywall', size=11.5, weight=700)
    g.text(X(5.5), Y(sb + D['shelf_t']) - 6, f'walnut shelf, {IN(11)} deep (open)', size=11.5, anchor='middle', weight=700)
    g.text(X(1.6), Y(sb) + 16, 'concealed steel rod shown (open)', size=11.5, weight=700, fill='#222')
    g.hdim(X(0), X(D['shelf_d']), Y(sb) + 44, IN(11), size=12.5)
    g.vdim(X(D['shelf_d']) + 10, Y(sb + D['shelf_t']), Y(sb), IN(1.75), size=12.5, side='right')
    g.vdim(X(-4.25), Y(b1), Y(b0), f'{IN(10.5)} L/R zone', size=12.5, side='left')
    zy = Y(43.9)
    g.line(X(-1.0) - 62, zy - 4, X(-1.0) - 78, zy - 4, stroke=C['muted'], sw=1.4)
    arrow_poly(g, X(-1.0) - 80, zy - 4, -1, 0, C['muted'], 4.5)
    g.text(X(-0.9), zy, 'in the wall', size=11.5, anchor='end', fill=C['muted'])
    g.text(X(0.4), zy, 'room', size=11.5, anchor='start', fill=C['muted'])
    g.line(X(0.4) + 36, zy - 4, X(0.4) + 52, zy - 4, stroke=C['muted'], sw=1.4)
    arrow_poly(g, X(0.4) + 54, zy - 4, 1, 0, C['muted'], 4.5)
    g.text(8, 20, 'Section at Left/Right hardware zone. Equal X/Y scale (about 2 in. per ft).', size=11.5, weight=700)
    return g.render()


def svg_option(kind: str) -> str:
    w, h = 300, 122
    g = Svg(w, h, f'svg-opt-{kind}', {'M1': 'Concealed steel rods', 'M2': 'Aluminium rail', 'M3': 'Brass brackets'}[kind] + ', side view')
    s = 9.0
    ox, top = 96, 12
    X = lambda d: ox + d * s
    Y = lambda z: top + (11.2 - z) * s
    g.rect(X(-0.5), Y(11.2), 0.5 * s, 11.2 * s, fill='#f4f4f2', stroke=C['fg'], sw=1.0)
    g.rect(X(-2.0), Y(10.5), 1.5 * s, 5.2 * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
    th = {'M1': 1.75, 'M2': 1.5, 'M3': 1.375}[kind]
    zb = 7.4
    g.rect(X(0), Y(zb + th), 11 * s, th * s, fill='#8a5a36', stroke='#3a2414', sw=1.0)
    if kind == 'M1':
        g.line(X(0), Y(zb + th / 2), X(6), Y(zb + th / 2), stroke='#222', sw=2.6)
        g.text(X(0.6), Y(zb) + 17, 'steel rods hidden in shelf', size=11.5, anchor='start')
    elif kind == 'M2':
        g.rect(X(0), Y(zb + th / 2 + 0.3), 3.0 * s, 0.6 * s, fill='#b9c1c4', stroke='#555', sw=1)
        g.text(X(0.6), Y(zb) + 17, 'aluminium rail in back slot', size=11.5, anchor='start')
    else:
        g.poly([(X(0), Y(zb)), (X(9.875), Y(zb)), (X(0), Y(zb - D['m3_leg']))], fill='#d8b25a', stroke='#8c6a1e', sw=1.2)
        g.text(X(4.8), Y(zb - 3.6), f'leg {IN(D["m3_leg"])} down', size=11.5, anchor='start', halo=True)
    g.text(X(-2.2), Y(8.0), 'blocking', size=11.5, anchor='end', fill=C['muted'])
    lab = {'M1': RNG(1.75, 2), 'M2': f'{IN(1.25)} or {IN(1.5)}', 'M3': RNG(1.25, 1.5)}[kind]
    g.text(X(0.3), Y(zb + th) - 5, 'shelf ' + lab, size=11.5, weight=700)
    return g.render()


def pie_diagram() -> str:
    w, h = 470, 235
    g = Svg(w, h, 'svg-pie', 'Pie safe top gap seal detail, side view, not to scale')
    g.text(8, 16, 'Top joint close-up (side view, not to scale)', size=11.5, weight=700, fill=C['muted'])
    g.rect(48, 30, 24, 175, fill='#e7ddc9', stroke=C['ctx'], sw=1.0)
    g.text(60, 220, 'back boards', size=11.5, anchor='middle', fill=C['muted'])
    g.poly([(72, 118), (350, 78), (350, 90), (72, 130)], fill='#c9b08a', stroke='#7a6040', sw=1.0)
    g.text(230, 126, 'sloped top board of pie safe', size=11.5, anchor='middle')
    # 1) Foam backer rod pressed into top gap FIRST
    g.circle(80, 120, 7.0, fill='#ffffff', stroke=C['primary'], sw=1.6)
    g.line(83, 112, 132, 46, stroke=C['primary'], sw=1.1)
    g.text(136, 44, '1. Push foam backer rod into uneven top gap first', size=11.5, fill=C['primary'], weight=700)
    # 2) Polyurethane sealant bead over the backer rod
    g.poly([(72, 109), (94, 105), (94, 113), (72, 117)], fill=C['open'], op=0.9)
    g.line(96, 107, 152, 68, stroke=C['open'], sw=1.1)
    g.text(156, 68, '2. Exterior polyurethane sealant bead over it', size=11.5, fill=C['open'], weight=700)
    g.line(72, 182, 360, 182, stroke='#9a8a70', sw=2.6)
    g.text(220, 173, 'pie safe interior', size=11.5, anchor='middle', fill=C['muted'])
    g.text(220, 152, '3. Side vents stay open so moisture can evaporate', size=11.5, anchor='middle', fill=C['lock'], weight=700)
    g.line(150, 214, 134, 214, stroke=C['muted'], sw=1.4)
    arrow_poly(g, 132, 214, -1, 0, C['muted'], 4.5)
    g.text(220, 218, 'outside  |  inside kitchen', size=11.5, fill=C['muted'], anchor='middle')
    g.line(290, 214, 306, 214, stroke=C['muted'], sw=1.4)
    arrow_poly(g, 308, 214, 1, 0, C['muted'], 4.5)
    return g.render()


def photo_html() -> str:
    import base64
    p = HERE.parent / 'assets' / 'pie-safe-top-slit.jpg'
    if not p.exists():
        return '<p class="small">Site photo missing from assets.</p>'
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return f'<img alt="Top of the old pie safe, close-up" style="width:100%;display:block;border:1px solid #cfd6d4" src="data:image/jpeg;base64,{b64}">'


def backer_rod_photo_html() -> str:
    import base64
    p = HERE.parent / 'assets' / 'foam-backer-rod-example.jpg'
    if not p.exists():
        return ''
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return (
        '<div style="border:1px solid #cfd6d4;border-radius:4px;padding:4px;background:#ffffff;text-align:center">'
        f'<img alt="Reference example: flexible grey closed-cell foam backer rod" '
        f'style="width:132px;height:132px;object-fit:contain;display:block;margin:0 auto" src="data:image/jpeg;base64,{b64}">'
        '<div class="small" style="color:#535e63;margin-top:2px"><strong>Example photo:</strong> closed-cell foam backer rod</div>'
        '</div>'
    )


def mount_option_photo_html(kind: str) -> str:
    import base64
    meta = {
        'M1': ('mount-opt1-steel-rods.jpg', 'Real-life example: steel wall bar with round rods entering solid wood shelf',
               'Example photo: concealed steel rod bar & solid wood plank'),
        'M2': ('mount-opt2-aluminum-rail.jpg', 'Real-life example: extruded aluminium rail inside routed back slot with bottom set screw',
               'Example photo: aluminium rail in routed back slot + set screw'),
        'M3': ('mount-opt3-brass-brackets.jpg', 'Real-life example: solid cast brass L-bracket mounted on wall beneath wood shelf',
               'Example photo: exposed solid cast brass under-shelf L-bracket'),
    }[kind]
    p = HERE.parent / 'assets' / meta[0]
    if not p.exists():
        return ''
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return (
        '<div class="opt-photo">'
        f'<img alt="{esc(meta[1])}" src="data:image/jpeg;base64,{b64}">'
        f'<div class="opt-cap">{esc(meta[2])}</div>'
        '</div>'
    )


SHEETS_CSS = """
.grid-elev1 { display:block; height:712px; }
.grid-zoom { display:grid; grid-template-columns:612px 1fr; gap:12px; height:712px; }
.grid-sec { display:grid; grid-template-columns:474px 1fr; gap:12px; height:712px; }
.grid-3 { display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; }
.grid-pie { display:grid; grid-template-columns:470px 1fr; gap:12px; height:712px; }
.box.sugg { border-left-color: var(--open); background:#fffaf0; border-style:dashed; border-left-style:solid; }
.opt { border:1px solid var(--border); border-radius:4px; padding:5px 6px; }
.opt h3 { font-size:10.5pt; margin:0 0 3px; color:var(--primary); }
.opt-photo { border:1px solid var(--border); border-radius:3px; overflow:hidden; margin-bottom:4px; background:#ffffff; }
.opt-photo img { width:100%; height:112px; object-fit:cover; display:block; }
.opt-cap { font-size:8.5pt; line-height:1.15; padding:2px 5px; background:var(--surface); color:var(--muted); border-top:1px solid var(--border); }
td.num, th.num { font-variant-numeric: tabular-nums lining-nums; }
ul.m { margin:2px 0 4px; padding-left:16px; }
ul.m li { font-size:10pt; margin-bottom:1px; }
table.prov td, table.prov th { padding:2px 4px; }
table.compact td, table.compact th { padding:2px 5px; }
table.nw1 td:first-child { white-space:nowrap; }
table.nwl td:last-child { white-space:nowrap; }
"""


def ml(*items: str) -> str:
    """A short list, one measurement per line, label first."""
    return '<ul class="m">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'


def tbl(head: list[str], rows: list[list[str]], num_cols: tuple = (), cls: str = '') -> str:
    th = ''.join(f'<th class="num">{h}</th>' if i in num_cols else f'<th>{h}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td class="num">{c}</td>' if i in num_cols else f'<td>{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    c_attr = f' class="{cls}"' if cls else ''
    return f'<table{c_attr}><tr>{th}</tr>{tr}</table>'


def build_sheets() -> str:
    sheets_meta = [
        ('Sheet 1', 'Walnut shelves: highlights and work order', 'South sink wall · seal pie safe top gap first, then blocking',
         'Seal pie safe top before drywall', 'Overview', None, ['kitchen']),
        ('Sheet 2', 'South wall elevation with shelves', 'Facing window wall · left corner at 0 in., window to right',
         '2-1/2 in. gap at cabinet and casing', 'About 1/2 in. per ft on paper', 'KS', ['kitchen']),
        ('Sheet 3', 'Hardware blocking zones and heights', 'Localized hardware columns only · 0 in. left corner to window',
         'Block hardware zones only', 'About 7/8 in. per ft on paper', 'KS', ['kitchen']),
        ('Sheet 4', 'Section, fastening and clearances', 'Through hardware zone and Shelf 1 · open-wall check',
         'No cable behind blocking', 'About 2 in. per ft on paper', 'KS', ['kitchen']),
        ('Sheet 5', 'Pie safe: seal the top gap first', 'Foam backer rod first, then sealant; side vents open',
         'Seal top gap; side vents stay open', 'Photo and diagram', 'KS', ['kitchen']),
        ('Sheet 6', 'Owner choice: shelf mounting', 'Three open options; localized blocking supports all three',
         'Open until the owner chooses', 'Equal scale (1-1/2 in. per ft)', None, ['kitchen']),
        ('Sheet 7', 'Materials, tolerances and open items', 'Takeoff, rules, and items to measure or decide',
         'Verify site stock and spans', 'Schedule and list', None, ['kitchen']),
    ]
    total_pg = len(sheets_meta)
    B: list[str] = []
    # ---- Sheet 1 ----
    shelf_rows = [['Shelf 1', IN(54), IN(55.75), sub(54), 'plates and bowls'],
                  ['Shelf 2', IN(68.25), IN(70), sub(68.25), 'glasses, mugs, salad plates'],
                  ['Shelf 3', IN(82.5), IN(84.25), sub(82.5), 'serving bowls, pitchers']]
    idx_rows = [[sid, t] for sid, t, *_ in sheets_meta]
    B.append(
        '<div class="grid-2"><div class="col">'
        '<h1>Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan</h1>'
        f'<p class="small">Staged English Builder Plan, Rev R1, {ISSUE_DATE} · Solid American black walnut, matte clear finish.</p>'
        '<div class="box lock"><div class="box-t">Highlights</div>'
        + ml(
            f'<strong>3 shelves:</strong> bottoms settled at {IN(54)}, {IN(68.25)} and {IN(82.5)} AFF; drawn {IN(11)} deep and {IN(1.75)} thick (depth and thickness open with mounting).',
            '<strong>3 open mounting options (owner chooses later):</strong> concealed steel rods, aluminium interlocking rail, or exposed cast brass brackets.',
            f'<strong>{IN(2.5)} gap on either side:</strong> {IN(2.5)} clear from the {IN(24)} SE corner upper cabinet and {IN(2.5)} clear from the window casing.',
            '<strong>Pie safe top gap sealed first:</strong> push foam backer rod into the small top gap and seal against rain before blocking and drywall go in (side vents stay open so moisture can escape).',
        ) + '</div>'
        '<h2>Order of work</h2>'
        '<ol>'
        '<li><strong>Seal the pie safe top gap (Sheet 5):</strong> push flexible closed-cell foam backer rod into the top gap from inside and seal over it; leave the three round left-side vents open for airflow.</li>'
        '<li><strong>Block only the hardware mounting zones (Sheet 3):</strong> use wood scraps on site in the Left, Mid and Right hardware zones where no stud already sits.</li>'
        '<li><strong>Open-wall check (Sheet 4):</strong> write down installed block and stud positions from the SE corner and bare subfloor (tape photo requested, never a hold).</li>'
        f'<li><strong>Close in</strong> with 1/2{NB}in. drywall once rough-in checks are done.</li>'
        f'<li><strong>Shelves last (Sheet 6):</strong> mount after the corner upper + crown, counter + 4{NB}in. stone upstand, and window casing, keeping a {IN(2.5)} gap on both sides.</li>'
        '</ol>'
        '<div class="box hold"><div class="box-t">Holds</div>'
        '<div class="note">Do not install blocking or drywall over the pie safe until its top gap is sealed against rain.</div>'
        '<div class="note">Do not cut walnut to length until the installed window casing edge is measured.</div>'
        '<div class="note">Do not drill for shelf brackets until the owner picks the mounting option.</div></div>'
        '</div><div class="col">'
        '<h2>Shelves at a glance</h2>'
        + tbl(['Shelf', 'Bottom AFF', 'Top AFF', 'Bottom off subfloor', 'Use'], shelf_rows, num_cols=(1, 2, 3), cls='compact nw1') +
        f'<p class="small">Bottom heights settled; subfloor adds about {IN(0.75)} floor build-up (verify). Tops shown for {IN(1.75)} walnut.</p>'
        + tbl(['Shelf item', 'Dimension and status'],
              [['End gaps (settled)', f'{IN(2.5)} from SE corner upper ({IN(24)}) and {IN(2.5)} from window casing'],
               ['Span & length (settled)', f'{IN(26.5)} to about {IN(66)} (about {RNG(39.5, 40)}; cut from installed casing)'],
               ['Depth (OPEN)', f'{IN(11)} drawn ({RNG(10.75, 11.25)} S4S board, or {IN(10)})'],
               ['Thickness (OPEN)', f'{IN(1.75)} drawn ({RNG(1.25, 2)} depending on mounting)']], num_cols=(), cls='compact') +
        '<h2>Key and sheet index</h2>'
        f'<p class="small"><strong>0{NB}in. corner:</strong> left corner when facing the window wall (East / SE corner). <strong>AFF:</strong> above finished floor. <strong>Outlets:</strong> {IN(42)} AFF counter GFCIs.</p>'
        + tbl(['Sheet', 'Contents'], idx_rows, cls='compact nw1') +
        '<p class="small">Outside this plan: sink pendant, outlet wiring, cabinets, ceiling crown and wall paint.</p>'
        '</div></div>'
    )
    # ---- Sheet 2 ----
    B.append(f'<div class="grid-elev1"><div class="svg-wrap">{svg_south_wall()}</div></div>')
    # ---- Sheet 3 ----
    col_rows = [
        ['Left column', RNG(29, 36), 'Outer rod / rail end / left brass bracket'],
        ['Center column', RNG(43.5, 49), 'Center rod / middle rail screws'],
        ['Right column', RNG(56.5, 63.5), 'Outer rod / rail end / right brass bracket'],
    ]
    ht_rows = [
        [f'Shelf 1 ({IN(54)} bottom)', RNG(46, 56.5), RNG(52.5, 56.5)],
        [f'Shelf 2 ({IN(68.25)} bottom)', RNG(60.25, 70.75), RNG(66.75, 70.75)],
        [f'Shelf 3 ({IN(82.5)} bottom)', RNG(74.5, 85.0), RNG(81.0, 85.0)],
    ]
    B.append(
        f'<div class="grid-zoom"><div class="col"><div class="svg-wrap">{svg_blocking_zoom()}</div></div><div class="col">'
        '<h2>1. Three horizontal columns (from 0 in. left corner toward window)</h2>'
        f'<p class="small">Stand facing the window wall, hook <strong>0{NB}in.</strong> in the left corner, and pull right toward the window. These same three columns serve all three shelves:</p>'
        + tbl(['Column', f'From 0{NB}in. left corner', 'Hardware landing here'], col_rows, cls='compact nw1') +
        '<h2>2. Three shelf heights inside those columns</h2>'
        + tbl(['Row', 'Left & Right height (AFF)', 'Center height (AFF)'], ht_rows, cls='compact nw1') +
        f'<p class="small"><strong>Measuring from bare subfloor:</strong> stand your tape on a flooring scrap (about {IN(0.75)} thick) to read AFF heights directly, or add the scrap thickness.</p>'
        '<div class="box lock"><div class="box-t">Localized scraps only — never full-row bars</div>'
        + ml(
            'Use solid wood scraps on site; where an existing stud already sits in a patch, only block the adjacent gap needed.',
            f'Left & Right extend down {IN(8)} below each shelf bottom to catch the {IN(7.375)} brass bracket leg; Center needs {IN(4)} behind the shelf.',
            f'Lowest patch stops at {IN(46)} AFF — clear of the {IN(42)} AFF counter outlets and right of the {IN(20)} pipe.',
        ) + '</div>'
        '</div></div>'
    )
    # ---- Sheet 4 ----
    B.append(
        f'<div class="grid-sec"><div class="col"><div class="svg-wrap">{svg_section()}</div>'
        '<h2>Open-wall check (step 3)</h2>'
        '<table><tr><th>Measure and write down</th><th>Reading</th></tr>'
        '<tr><td>Installed blocking patches: bottom, top & horizontal span</td><td>___ / ___ / ___</td></tr>'
        f'<tr><td>Stud centres, {RNG(26, 66)} from the SE corner</td><td>__________</td></tr>'
        '<tr><td>Left and right counter outlet box centres: distance from corner and height</td><td>____ / ____</td></tr>'
        f'<tr><td>Pipe near {IN(20)}: position and top</td><td>____</td></tr>'
        '<tr><td>Cable routes clear behind hardware blocking patches</td><td>____</td></tr></table>'
        '<p class="small">A straight-on photo with a tape hooked on the bare subfloor is requested (never a hold on close-in).</p>'
        '</div><div class="col">'
        '<h2>Fastening</h2>'
        '<table><tr><th>Piece</th><th>Fastener and placement</th></tr>'
        '<tr><td>Wood blocking</td><td>Site scrap lumber fastened only at the localized hardware zones where no stud already sits.</td></tr>'
        '<tr><td>Concealed steel rods</td><td>At least six #12 x 2-1/2 in. pan or truss-head structural wood screws per bar into studs/blocking.</td></tr>'
        '<tr><td>Aluminium rail</td><td>Fasten into studs and localized blocking per the hardware maker\'s instructions.</td></tr>'
        '<tr><td>Brass brackets</td><td>#10 or #12 solid brass wood screws into the Left and Right blocking zones.</td></tr></table>'
        '<h2>Clearances</h2>'
        '<div class="box hold"><div class="box-t">No cable or pipe behind blocking patches</div>'
        f'<div class="note">A {IN(2.5)} bracket screw reaches behind the block into the stud bay. Keep cables clear behind the Left ({RNG(29, 36)}), Mid ({RNG(43.5, 49)}) and Right ({RNG(56.5, 63.5)}) hardware patches ({RNG(46, 85)} AFF), and coordinate cable routes with the electrician.</div></div>'
        '<div class="note">Horizontal GFCI counter outlet boxes stay below the blocking:</div>'
        + ml(f'Counter outlet height (settled): {IN(42)} AFF (add floor build-up from subfloor)',
             f'Left outlet planned start, from SE corner: about {IN(30)} (set on site, at most {IN(38)})',
             f'Right outlet planned start, from SE corner: about {IN(55)} (set on site, at least {IN(48)})',
             f'Lowest blocking edge: {IN(46)} AFF') +
        f'<div class="note">Pipe at about {IN(20)} from the corner (check on site), clear of the blocking zones.</div>'
        f'<div class="note">Install 1/16{NB}in. steel nail plates wherever a drilled hole edge is within {IN(1.25)} of a stud face (California Electrical Code stud-bore rule).</div>'
        '</div></div>'
    )
    # ---- Sheet 5 ----
    B.append(
        f'<div class="grid-pie"><div class="col">{photo_html()}'
        '<p class="caption">Site photo, not measured. Close-up of the top of the old pie safe, looking up from inside the kitchen: the sloped top board meets the back boards in a tiny, non-uniform gap across the top, with daylight at its left end. Round vents sit on the left side panel.</p>'
        f'<div class="svg-wrap">{pie_diagram()}</div></div><div class="col">'
        '<h2>Seal the pie safe top gap before blocking and drywall</h2>'
        '<div class="box hold"><div class="box-t">Why: stop excess rain at the top; leave vents open so moisture escapes</div>'
        '<div class="note">The exterior is two stories up, so making the old pocket completely moisture-tight cannot be guaranteed. Seal the small top gap from inside to keep rain from adding excess moisture, and <strong>leave the three round left-side vents open</strong> so air circulates and any moisture can evaporate and escape.</div>'
        '<div class="note">Check dark wood near the window base for any water damage before closing.</div></div>'
        '<div class="box lock" style="display:grid;grid-template-columns:1fr 146px;gap:10px;align-items:center">'
        '<div><div class="box-t">Sealing steps (foam backer rod goes in first)</div>'
        '<ol><li>Clean loose paint flakes and dust out of the top gap down to firm wood.</li>'
        '<li><strong>Push flexible closed-cell foam backer rod snug into the non-uniform top gap first</strong> so it conforms across the joint.</li>'
        '<li>Run a continuous bead of exterior polyurethane sealant over the backer rod across the full width.</li></ol>'
        '<div class="note">Do not use canned spray foam alone; no wood filler strip, lid, or flashing tape needed.</div></div>'
        f'{backer_rod_photo_html()}</div>'
        '<h2>Field checks at the pie safe</h2>'
        + ml(f'Pie safe position, from SE corner: about {RNG(26, 59)} (verify outline)',
             'Backer rod diameter sized snug to the small uneven top gap',
             'Dark wood near window base: check moisture and condition before closing') +
        '<div class="note">Helpful check: shine a flashlight into the gap and snap a quick photo before pressing in the backer rod (never a hold).</div>'
        '</div></div>'
    )
    # ---- Sheet 6 ----
    B.append(
        '<div class="body">'
        '<p class="small"><strong>Open: the owner chooses later.</strong> Real-life example photos and side sections for the three open mounting options (none selected yet; localized blocking on Sheet 3 supports all three).</p>'
        '<div class="grid-3">'
        f'<div class="opt"><h3>Option 1: Concealed steel rods (OPEN)</h3>{mount_option_photo_html("M1")}{svg_option("M1")}'
        + ml(f'Steel wall bar: {IN(34)} ({RNG(29.25, 63.25)} from left corner)',
             f'Three hidden rods: {IN(0.5)} dia. by {IN(6)} into shelf',
             f'Shelf thickness: {RNG(1.75, 2)} walnut (can add slim brass front rail)',
             'Load: 80–100 lb/rod (240+ lb/shelf); clear of 42 in. outlets') +
        '</div>'
        f'<div class="opt"><h3>Option 2: Aluminium rail (OPEN)</h3>{mount_option_photo_html("M2")}{svg_option("M2")}'
        + ml(f'Interlocking rail length: {RNG(34, 36)} in routed back dado',
             f'Shelf thickness: {IN(1.5)} or {IN(1.25)} walnut + bottom set screws',
             'Attachment: studs + Left, Center & Right patches',
             'Load: up to 300 lb (confirm bottom vs top height datum)') +
        '</div>'
        f'<div class="opt"><h3>Option 3: Cast brass brackets (OPEN)</h3>{mount_option_photo_html("M3")}{svg_option("M3")}'
        + ml(f'Two exposed cast brass L-brackets/shelf: {IN(9.875)} deep x {IN(7.375)} leg',
             f'Bracket lines from left corner: about {IN(33)} and {IN(59)}',
             f'Shelf thickness: {RNG(1.25, 1.5)} walnut (6 brackets total)',
             f'Outlets: keep {IN(4)}+ from {IN(42)} boxes (shift ~{IN(30)} box or bracket)') +
        '</div>'
        '</div>'
        '<h2>Candidate hardware for the three open options</h2>'
        '<table class="compact"><tr><th>Open option</th><th>Candidate product</th></tr>'
        f'<tr><td>Concealed steel rods</td><td>Shelfology Aksel HD, {IN(34)}, concealed steel floating bracket, SHF160856</td></tr>'
        f'<tr><td>Aluminium rail</td><td>Hovr Classic (for {IN(1.5)} shelf) or Hovr Slim (for {IN(1.25)} shelf), 6063-T6 aluminium bracket system</td></tr>'
        f'<tr><td>Cast brass brackets</td><td>Solid cast aged/antique brass L-bracket, about {IN(9.875)} deep by {IN(7.375)} high (6 total); e.g. House of Antique Hardware or Rejuvenation {IN(10)} solid brass</td></tr></table>'
        '<p class="small">All options mount after drywall, paint, the corner upper with crown, and window casing, laser-levelled at the shelf bottoms on Sheet 1.</p>'
        '</div>'
    )
    # ---- Sheet 7 ----
    items = [
        ('Shelf mounting: concealed steel rods, aluminium rail or cast brass brackets', 'Owner, later', 'Shelves (step 5)'),
        (f'Shelf depth ({IN(11)} drawn, {RNG(10.75, 11.25)} S4S, or {IN(10)}) and thickness', 'Owner, with mounting', 'Shelves (step 5)'),
        (f'Thinner shelves: hold {IN(54)}/{IN(68.25)}/{IN(82.5)} bottom faces (recommended) or top faces', 'Owner, with mounting', 'Shelves (step 5)'),
        ('Pie safe top gap: foam backer rod diameter, window-base moisture check, sealant product pick', 'Crew / site lead', 'Step 1'),
        (f'Floor build-up above bare subfloor, estimated about {IN(0.75)}', 'Crew, measure scrap', 'Step 2'),
        (f'Stud centres ({RNG(26, 66)}) and pipe position/top near {IN(20)} from SE corner', 'Crew, open wall', 'Steps 2–3'),
        (f'Horizontal counter outlet stations at {IN(42)} AFF (starts about {IN(30)} and {IN(55)}; keep {IN(4)} off brass line)', 'Electrician, on site', 'Steps 2–3'),
        (f'Installed window casing outer edge (about {RNG(68.5, 69.5)}, {IN(2.5)} gap to shelf); door casing ({IN(114)} vs {IN(115)})', 'Crew, measure', 'Steps 2 & 5'),
        (f'Base cabinet run context below shelves ({IN(15)} base and {IN(33)} sink base drawn; order pending)', 'Cabinet layout', 'Context only'),
    ]
    mat_rows = [
        ['Pie safe seal', 'Flexible closed-cell foam backer rod (pushed into top gap first) + exterior polyurethane sealant; verify site stock'],
        ['Wood blocking', 'Use solid wood scraps already on site at the localized hardware zones only (nothing to buy)'],
        ['Screws & plates', 'Structural wood screws from site stock; 1/16 in. steel nail plates for bores within 1-1/4 in. of a stud face'],
        ['Close-in board', '1/2 in. gypsum drywall (already delivered on site), screws, tape and joint compound'],
        ['Walnut planks (OPEN)', '3 solid American black walnut planks, matte clear waterborne/hardwax-oil finish; hold purchase for owner picks'],
        ['Brackets (OPEN)', 'Hold purchase until owner selects concealed steel rods, aluminium rail, or cast brass brackets'],
    ]
    B.append(
        '<div class="body"><h2>Open items and field checks</h2>'
        '<table class="compact nwl"><tr><th>#</th><th>Item</th><th>Who settles</th><th>Before</th></tr>'
        + ''.join(f'<tr><td>{i}</td><td>{t}</td><td>{w_}</td><td>{b}</td></tr>' for i, (t, w_, b) in enumerate(items, 1))
        + '</table>'
        '<div class="grid-2" style="height:auto;align-items:start;margin-top:4px">'
        '<div class="col"><h2>Materials takeoff (verify site stock first)</h2>'
        + tbl(['Scope', 'Material and quantity basis'], mat_rows) + '</div>'
        '<div class="col"><h2>Tolerances and code rules</h2>'
        + ml(
            f'Shelf end gaps: {IN(2.5)} clear at both SE corner upper ({IN(24)}) and window casing (never butt {IN(0)} to casing or sill horns)',
            'Pie safe airflow: top gap sealed against rain; three round left-side vents stay open so moisture can evaporate and escape',
            f'Cable bore protection: {IN(0.0625)} steel nail plate within {IN(1.25)} of a stud face (California Electrical Code)',
            f'Counter outlet reach: horizontal GFCI centres at {IN(42)} AFF, every counter point within {IN(24)} (California Electrical Code)',
            f'Shelf level & rod pitch: bottoms laser-level; concealed rods {RNG(0, 0.0625)} upward tilt at front tips',
        ) + '</div></div></div>'
    )

    assert len(B) == len(sheets_meta)
    sections = []
    for idx, ((sid, title, sub_, hold, scale_note, face_key, rooms), body_html) in enumerate(zip(sheets_meta, B), start=1):
        tb_html = title_block(sid, title, sub_, hold, scale_note, idx, total_pg, face_key, rooms)
        sections.append(f'<section class="sheet slide" data-sid="{esc(sid)}" data-title="{esc(title)}">\n{body_html}\n{tb_html}\n</section>')
    doc_title = 'Unit 4 — Kitchen South Wall: Walnut Shelf Blocking and Shelf Plan (Builder Plan, Rev R1, EN, staged)'
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<title>{esc(doc_title)}</title>\n<style>{CSS}{SHEETS_CSS}</style>\n</head>\n'
            '<body data-page-fill="natural">\n<main id="out">\n' + '\n'.join(sections) + '\n</main>\n</body>\n</html>\n')


BANNED = [
    r'\$\s?\d', r'\bhutch', r'French window', r'empty conduit', r'\bENT\b', r'endorsed',
    r'\bJohn\b', r'\bErvin\b', r'\b' + 'Ti' + r'sa\b', r'Todoist',
    r'\bD0[1-4]\b', r'\bL0[1-4]\b', r'wire-free', r'no wire before', r'new feed', r'reused circuit',
    r'magicplan\.app', r'drive\.google', r'\bRUL-[A-Za-z0-9_-]*', r'\bIMG_\d+',
    r'\b[\w-]+\.(?:json|py|md|html|pdf)\b', r'\b\d+\.\d+\b', r'\bHX-[A-Z0-9]+\b',
    r'57 pages', r'Letter landscape', r'OWNER DEC\b', r'SITE FIT', r'SW\?', r'\bTBD\b',
    r'R2 model', r'SPEC F1', r'sym\.-?net', r'\bOPEN W\b',
    r'bite-?size', r'DIY\s+(?:guide|teaching)', r'true scale', r'\b1:1\b', r'Magicplan', r'Earlier study',
    r'\badhesive\b', r'\bglued\b', r'\bglue\b', r'WM164', r'circuit\s*#?10\b', r'circuit\s*#?17\b', r'Bath\s*#?13\b',
    r'\bKSH-\d+\b', r'\bS[12]\b', r'\bwrite-up\b', r'electrical record', r'kitchen record', r'electrical plan', r'to-triage', r'Google Doc',
]

DOM_CHECK_JS = r"""
() => {
  const out = [];
  const R = (el) => el.getBoundingClientRect();
  const inside = (r, b, t = 1.5) => r.left >= b.left - t && r.top >= b.top - t && r.right <= b.right + t && r.bottom <= b.bottom + t;
  document.querySelectorAll('.sheet').forEach((sheet, i) => {
    const sid = sheet.dataset.sid, sr = R(sheet), f = [];
    const body = sheet.firstElementChild;
    if (body.scrollHeight > body.clientHeight + 2) {
      f.push('fit: body vertical overflow (' + body.scrollHeight + ' > ' + body.clientHeight + ')');
    }
    sheet.querySelectorAll('.col').forEach((col, ci) => {
      if (col.scrollHeight > col.clientHeight + 2) {
        f.push('fit: col ' + ci + ' vertical overflow (' + col.scrollHeight + ' > ' + col.clientHeight + ')');
      }
    });
    sheet.querySelectorAll('.box, table').forEach(bx => {
      if (bx.scrollWidth > bx.clientWidth + 2) {
        f.push('fit: horizontal overflow in ' + bx.tagName + ': "' + bx.textContent.trim().slice(0, 50) + '"');
      }
    });
    const tb = sheet.querySelector('.tb');
    if (!inside(R(tb), sr)) f.push('fit: title block outside sheet');
    for (const sel of ['.tb-title', '.tb-hold', '.tb-sid']) {
      const e = tb.querySelector(sel);
      if (e && e.scrollWidth > e.clientWidth + 1) f.push('fit: title block clipped ' + sel + ': ' + e.textContent);
    }
    let minHtml = 99, minSvg = 99, nText = 0;
    const walker = document.createTreeWalker(sheet, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (!n.textContent.trim()) continue;
      const pe = n.parentElement;
      if (pe.closest('svg')) continue;
      const fs = parseFloat(getComputedStyle(pe).fontSize);
      minHtml = Math.min(minHtml, fs);
      if (fs < 10.66) f.push('lettering: HTML text ' + fs.toFixed(2) + 'px');
    }
    sheet.querySelectorAll('svg').forEach(svg => {
      const vb = svg.viewBox.baseVal, r = R(svg);
      if (!vb || !vb.width) return;
      const k = r.width / vb.width;
      if (!inside(r, sr, 2.0)) f.push('fit: svg outside sheet: ' + svg.id);
      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({
        s: t.textContent,
        r: R(t),
        fs: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k
      }));
      nText += texts.length;
      for (const a of texts) {
        if (!a.s.trim()) continue;
        minSvg = Math.min(minSvg, a.fs);
        if (a.fs < 10.66) f.push('lettering: SVG label ' + a.fs.toFixed(2) + 'px in ' + svg.id + ': "' + a.s + '"');
        if (!inside(a.r, r, 2.0)) f.push('clip: SVG label off canvas in ' + svg.id + ': "' + a.s + '"');
      }
      for (let x = 0; x < texts.length; x++) {
        for (let y = x + 1; y < texts.length; y++) {
          const a = texts[x], b = texts[y];
          if (!a.s.trim() || !b.s.trim()) continue;
          const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (w > 2.5 && h > 5.0) {
            f.push('overlap in ' + svg.id + ': "' + a.s + '" / "' + b.s + '" (' + w.toFixed(0) + 'x' + h.toFixed(0) + ')');
          }
        }
      }
    });
    if (sheet.querySelector('img:not([src^="data:"]), a[href], script, iframe')) f.push('content: external tag present');
    out.push({page: i + 1, sid, minHtml: +minHtml.toFixed(2), minSvg: minSvg === 99 ? null : +minSvg.toFixed(2), labels: nText, findings: f});
  });
  return out;
}
"""


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    _t = re.sub(r'<img[^>]*src="data:image/[^"]+"[^>]*>', '', text)  # changed: embedded site photo allowed
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in _t]
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
    words = sorted({m.group(0) for pat in BANNED for m in re.finditer(pat, plain, flags=re.I if 'adhesive' in pat or 'glue' in pat or 'diy' in pat.lower() or 'bite' in pat.lower() else 0)})

    try:
        from selenium import webdriver
        from selenium.webdriver.chrome import options as chrome_options
        from selenium.webdriver.chrome import service as chrome_service
    except ImportError:
        sheets = _chrome_cli_eval(html_path)
    else:
        sheets = _selenium_eval(html_path, webdriver, chrome_options, chrome_service)
    return _report(text, sheets, words, static)


def _chrome_cli_eval(html_path: pathlib.Path):
    """Plain headless Chrome (--dump-dom) when Selenium is not installed, as plans/trim-sheets/src/tools/check_sheet_sets.py does."""
    run = ('document.fonts.ready.then(() => { const r = (' + DOM_CHECK_JS + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    text = html_path.read_text(encoding='utf-8').replace('</body>', f'<script>{run}</script></body>', 1)
    with tempfile.TemporaryDirectory(prefix='kw_chk_') as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text, encoding='utf-8')
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                              f'--user-data-dir={td}/profile', '--window-size=1280,1024', '--virtual-time-budget=8000',
                              '--dump-dom', tmp.as_uri()], check=True, capture_output=True, text=True, timeout=240).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f'Chrome returned no check report for {html_path.name}')
    return json.loads(htmllib.unescape(m.group(1)))


def _selenium_eval(html_path, webdriver, chrome_options, chrome_service):
    with tempfile.TemporaryDirectory(prefix='kw_chk_') as td:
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
        try:
            drv.get(html_path.resolve().as_uri())
            return drv.execute_script(f'return ({DOM_CHECK_JS})();')
        finally:
            try:
                drv.quit()
            except Exception:
                pass


def _report(text, sheets, words, static) -> int:
    fnd = [(s['sid'], x) for s in sheets for x in s['findings']]
    bad = len(fnd) + len(words) + len(static)
    print(
        f"{STEM}: {len(sheets)} sheets · min HTML {min(s['minHtml'] for s in sheets)}px · "
        f"min SVG {min(s['minSvg'] for s in sheets if s['minSvg'])}px · "
        f"{sum(s['labels'] for s in sheets)} SVG labels · external={static or 'none'} · "
        f"banned={words or 'none'} · DOM findings={len(fnd)}"
    )
    for sid, x in fnd:
        print(f"   [{sid}] {x}")
    return bad


def build_pdf(html_path: pathlib.Path) -> pathlib.Path:
    """Plain-Chrome PDF rebuild (plan-producer section 1.3)."""
    pdf = html_path.with_suffix('.pdf')
    with tempfile.TemporaryDirectory(prefix='kw_pdf_') as td:
        subprocess.run([CHROME, '--headless', '--no-pdf-header-footer', f'--user-data-dir={td}',
                        f'--print-to-pdf={pdf}', html_path.resolve().as_uri()],
                       check=True, capture_output=True, timeout=240)
    pages = len(re.findall(rb'/Type\s*/Page(?![A-Za-z])', pdf.read_bytes()))
    print(f"Wrote {pdf} ({pages} pages)")
    return pdf


def main() -> int:
    html_str = build_sheets()
    HTML_OUT.write_text(html_str, encoding='utf-8')
    print(f"Wrote {HTML_OUT} ({len(html_str)} bytes)")
    if '--no-pdf' not in sys.argv:
        build_pdf(HTML_OUT)
    bad = run_checks(HTML_OUT)
    print("SHEET AUDIT:", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
