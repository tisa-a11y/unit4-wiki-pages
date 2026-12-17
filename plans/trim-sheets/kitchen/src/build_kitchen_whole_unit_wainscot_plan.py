#!/usr/bin/env python3
"""Generates the Unit 4 Kitchen Wainscoting, 4-in. MDF Ceiling Crown & Whole-Unit 5-Group Wainscoting Builder Plan (Rev R1, EN).

Incorporates:
  1. Right counter GFCI (W2-N) relocated off West range HardieBacker/stone onto North wall 1/2 in. drywall (6 in. E, 39-1/2 in. AFF).
  2. Demoed Kitchen ceiling receiving new 1/2 in. drywall (pre-drywall 2x4 crown nailer blocking between parallel joists + post-drywall 121-1/2 in. AFF check).
  3. 4 in. painted perimeter MDF ceiling crown + 36 in. zero-rip solid-pine Shaker batten wainscot + Whole-Unit 5-Group Wainscoting Plan.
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

HERE = pathlib.Path(__file__).resolve().parent          # plans/trim-sheets/kitchen/src
UNIT_JSON = HERE.parents[1] / 'src' / 'data' / 'unit-plan.json'   # shared trim-sheets unit plan
UNIT = json.loads(UNIT_JSON.read_text(encoding='utf-8'))

OUT_DIR = HERE.parent                                     # plans/trim-sheets/kitchen/

STEM = 'Unit4-Kitchen-and-Whole-Unit-Wainscot-Crown-Plan-Sheets_R1_EN'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))

FONT = "'DejaVu Sans','IBM Plex Sans',-apple-system,'Helvetica Neue',Arial,sans-serif"
ADDRESS = '1231 11th Ave, Unit 4'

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
        s = f'{w}-{f.numerator}/{f.denominator}'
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
    o = [
        f'<svg id="mk-{sid}" xmlns="http://www.w3.org/2000/svg" '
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
        f'<div class="tb-proj small">{esc(ADDRESS)} · Kitchen &amp; Whole-Unit Trim Plan</div>'
        f'<div class="tb-title">{esc(title)}</div>'
        f'<div class="tb-sub small">{esc(sub)}</div>'
        '</div>'
        '<div class="tb-cell tb-status">'
        '<div class="tb-st small">Staged Builder Plan · English</div>'
        '<div class="small">Subfloor: add ~3/4" floor buildup</div>'
        f'<div class="tb-hold small">{esc(hold)}</div>'
        '</div>'
        '<div class="tb-cell tb-rev">'
        '<div class="small"><strong>Builder Plan</strong></div>'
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

def svg_whole_unit_5groups() -> str:
    w, h = 596, 366
    g = Svg(w, h, 'svg-kw01-unit', 'Whole-unit 5-group wainscoting and crown plan')
    k, x0, y0 = 40.5, -5.92, -2.42
    PX = lambda x: 18 + (x - x0) * k
    PY = lambda y: 28 + (y - y0) * k

    def poly_pts(pts_m: list[list[float]]) -> list[tuple[float, float]]:
        return [(PX(a), PY(b)) for a, b in pts_m]

    g.poly(poly_pts(UNIT['floor_union']), fill='#f7f8f6', stroke=C['fg'], sw=1.4)

    room_styles = [
        ('kitchen', '#d3e5ec', C['primary']),
        ('dining', '#e4efe6', C['lock']),
        ('living', '#e4efe6', C['lock']),
        ('hallway', '#eef4f7', C['primary']),
        ('bedroom', '#eae6f2', '#52437a'),
        ('bathroom', '#f7ecd9', C['open']),
    ]
    for rname, fill, stroke in room_styles:
        if rname in UNIT['rooms']:
            g.poly(poly_pts(UNIT['rooms'][rname]['poly']), fill=fill, stroke=stroke, sw=1.5)

    for fk in ('KN', 'KW_STEP', 'KW_NOOK'):
        (ax, ay), (bx, by) = KIT_FACES[fk]['from'], KIT_FACES[fk]['to']
        g.line(PX(ax), PY(ay), PX(bx), PY(by), stroke=C['primary'], sw=4.2)

    g.text(PX(-3.55), PY(1.55), 'G5: KITCHEN', size=13.0, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(PX(-3.55), PY(1.94), '36" wainscot', size=12.5, fill=C['fg'], anchor='middle', halo=True)
    g.text(PX(-3.55), PY(2.32), '+ 4" crown', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)

    g.text(PX(0.05), PY(2.90), 'G1B: DINING', size=13.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(PX(0.05), PY(3.28), 'Frames · no chair rail', size=12.5, fill=C['fg'], anchor='middle', halo=True)

    g.text(PX(4.30), PY(3.10), 'G1A: LIVING', size=13.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(PX(4.30), PY(3.48), 'Frames · no chair rail', size=12.5, fill=C['fg'], anchor='middle', halo=True)

    g.text(PX(1.45), PY(0.55), 'G3: HALLWAY', size=12.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(PX(1.45), PY(0.92), '41" rail + 5 frames', size=12.5, fill=C['fg'], anchor='middle', halo=True)

    g.text(PX(5.35), PY(-0.55), 'G2: BEDROOM', size=12.5, weight=700, fill='#52437a', anchor='middle', halo=True)
    g.text(PX(5.35), PY(-0.18), '2" rail (35"–37") + 2 tiers', size=12.0, fill=C['fg'], anchor='middle', halo=True)

    g.line(PX(1.15), PY(-1.35), PX(2.15), PY(-2.40), stroke=C['open'], sw=1.2)
    g.text(PX(2.20), PY(-2.44), 'G4: BATH · 43" pine wainscot', size=12.5, weight=700, fill=C['open'], anchor='start', halo=True)

    tx, ty = PX(-1.98), PY(0.64)
    g.circle(tx, ty, 8.0, fill='none', stroke=C['crimson'], sw=2.0)
    g.line(tx - 6, ty - 6, tx - 22, ty - 56, stroke=C['crimson'], sw=1.2)
    g.text(14, 24, '29-1/2" Hall opening break (Detail 4 on KW-08)', size=12.5, weight=700, fill=C['crimson'], halo=True)

    g.line(568, 74, 568, 36, stroke=C['fg'], sw=1.6)
    g.poly([(568, 26), (562, 38), (574, 38)], fill=C['fg'])
    g.text(568, 20, 'N', size=13.0, weight=700, anchor='middle')

    bar_x, bar_y = 22, 348
    ft5_px = (60.0 / 39.37007874) * k
    g.rect(bar_x, bar_y - 6, ft5_px, 6, fill=C['fg'])
    g.text(bar_x + ft5_px + 10, bar_y - 1, '5 ft scale bar (equal X and Y scale)', size=12.5, fill=C['muted'])
    return g.render()


def svg_kitchen_key_and_rcp() -> str:
    w, h = 596, 488
    g = Svg(w, h, 'svg-kw02-rcp', 'Kitchen floor plan and 4 in. ceiling crown reflected plan over new ceiling drywall')
    s = 2.28
    ox, oy = 96, 78
    X = lambda x_from_wnook: ox + x_from_wnook * s
    Y = lambda y_from_north: oy + y_from_north * s

    pts = [
        (X(31.5), Y(0)),
        (X(147.0), Y(0)),
        (X(147.0), Y(126.25)),
        (X(0.0), Y(126.25)),
        (X(0.0), Y(66.5)),
        (X(31.5), Y(66.5)),
    ]
    g.poly(pts, fill=C['wall'], stroke=C['fg'], sw=2.2)

    g.rect(X(31.5), Y(0), 25.5 * s, 18.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(31.5), Y(18.0), 27.0 * s, 30.0 * s, fill='#e4e7e8', stroke=C['fg'], sw=1.3)
    g.rect(X(31.5), Y(48.0), 25.5 * s, 18.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(31.5), Y(33.125 - 4.3125), 7.5 * s, 8.625 * s, fill='#ffffff', stroke=C['fg'], sw=1.5)
    g.line(X(39.0), Y(31.0), X(59.5), Y(25.5), stroke=C['fg'], sw=1.0)
    g.text(X(60.5), Y(27.0), 'Hood shroud (8-5/8" × 7-1/2")', size=12.5, fill=C['fg'], halo=True)

    g.rect(X(147 - 28), Y(44.25), 28 * s, 28 * s, fill='#e4e7e8', stroke=C['fg'], sw=1.2)
    g.rect(X(147 - 25.5), Y(72.25), 25.5 * s, 54.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(39.0), Y(126.25 - 25.5), 108.0 * s, 25.5 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(4.75), Y(126.25 - 3), 25.875 * s, 6, fill='#ffffff', stroke=C['open'], sw=1.4)
    g.rect(X(147 - 3), Y(0.25), 6, 29.5 * s, fill='#ffffff', stroke=C['open'], sw=1.4)
    g.rect(X(147 - 6), Y(98.75), 10, 14.5 * s, fill=f'url(#{g.fid}-hold)', stroke=C['crimson'], sw=1.4)

    g.line(X(31.5 + 4), Y(4), X(143), Y(4), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(143), Y(4), X(143), Y(122.25), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(4), Y(122.25), X(143), Y(122.25), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(4), Y(70.5), X(4), Y(122.25), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(4), Y(70.5), X(35.5), Y(70.5), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(35.5), Y(4), X(35.5), Y(28.3), stroke=C['crown'], sw=2.2, dash='6 3')
    g.line(X(35.5), Y(38.0), X(35.5), Y(70.5), stroke=C['crown'], sw=2.2, dash='6 3')

    g.line(X(57.0), Y(0), X(147.0), Y(0), stroke=C['lock'], sw=5.0)
    g.line(X(0.0), Y(66.5), X(31.5), Y(66.5), stroke=C['lock'], sw=5.0)
    g.line(X(0.0), Y(66.5), X(0.0), Y(126.25), stroke=C['lock'], sw=5.0)

    g.circle(X(31.5 + 5.75), Y(0), 5.0, fill='#ffffff', stroke=C['lock'], sw=2.2)
    g.text(X(31.5 + 5.75), Y(-7), 'W2-N on North drywall (5-3/4" east of bare studs)', size=12.5, weight=700, fill=C['lock'], halo=True)

    g.circle(X(31.5), Y(57.5), 4.8, fill='#ffffff', stroke=C['open'], sw=2.0)
    g.line(X(31.5) + 5, Y(57.5), X(56.0), Y(69.5), stroke=C['open'], sw=1.0)
    g.text(X(57.5), Y(72.0), 'W1 (9" north, proposed)', size=12.0, weight=700, fill=C['open'], halo=True)

    # Sink pendant P1 per electrical/SPEC.md circuit 8 (16 Dec): 91-1/2" west of east wall, 13" north of south wall.
    # The main ceiling light is cancelled there; the five recessed lights are a draft with positions not fixed, so not drawn here.
    g.circle(X(147 - 91.5), Y(126.25 - 13), 5.5, fill='#fff9db', stroke=C['open'], sw=1.5)
    g.text(X(64), Y(97.5), 'Sink pendant (91-1/2" west, 13" north)', size=12.5, fill=C['fg'], anchor='middle', halo=True)

    g.text(X(100), Y(18), 'North wainscot 89-7/8" + C-1', size=12.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(47), Y(38), 'Viking 30"', size=12.5, weight=700, halo=True)
    g.text(X(6), Y(82), 'Step 31-1/2"', size=12.5, weight=700, fill=C['lock'], halo=True)
    g.text(X(6), Y(108), 'Nook', size=12.5, weight=700, fill=C['lock'], halo=True)
    g.text(X(132), Y(59), 'Fridge', size=12.5, weight=700, anchor='middle', halo=True)
    g.line(X(116.5), Y(87), X(141.5), Y(103), stroke=C['crimson'], sw=1.0)
    g.text(X(116), Y(88), 'Subpanel strip', size=12.5, weight=700, fill=C['crimson'], anchor='end', halo=True)

    g.circle(X(147), Y(126.25), 5.5, fill=C['crimson'])
    g.text(X(147) + 8, Y(126.25) + 16, 'Southeast tape 0"', size=12.5, weight=700, fill=C['crimson'], anchor='end')

    g.hdim(X(31.5), X(147.0), Y(-21), '115-1/2" North wall (see KW-04)', size=12.5)
    g.hdim(X(0.0), X(147.0), Y(146), '147" South sink & rear-door wall (crown C-3)', size=12.5, below=True)
    g.vdim(X(160), Y(0), Y(126.25), '126-1/4" East', size=12.5, side='right')
    g.vdim(X(-14), Y(66.5), Y(126.25), '59-3/4"', size=12.5, side='left')
    g.vdim(X(20), Y(0), Y(66.5), '66-1/4"', size=12.5, side='left')

    ly = 466
    g.line(18, ly, 50, ly, stroke=C['lock'], sw=5.0)
    g.text(58, ly + 4, '36" board-and-batten (3 runs)', size=12.5, weight=700)
    g.line(252, ly, 280, ly, stroke=C['crown'], sw=2.4, dash='6 3')
    g.text(286, ly + 4, '4" MDF crown on ceiling drywall (6 runs)', size=12.5, weight=700, fill=C['crown'])
    return g.render()


def svg_vertical_stacks() -> str:
    w, h = 980, 526
    g = Svg(w, h, 'svg-kw03-stacks', 'Kitchen 36 in. board-and-batten wainscot and 4 in. MDF ceiling crown on new ceiling drywall')

    s1 = 3.45
    ox, oy = 74, 52
    top = 121.5
    Y1 = lambda v: oy + (top - v) * s1
    bw = 34 * s1
    g.text(18, 24, '1. Full-Height Kitchen Bay (121-1/2" AFF)', size=13.5, weight=700)
    g.rect(ox, Y1(top), bw, top * s1, fill=C['wall'], stroke=C['fg'], sw=1.4)
    g.rect(ox, Y1(121.5), bw, 4.0 * s1, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.text(ox + bw / 2, Y1(121.5) - 6, '4" MDF Crown', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.text(ox + bw / 2, Y1(78), '81-1/2" clear', size=12.5, weight=700, anchor='middle')
    g.text(ox + bw / 2, Y1(78) + 16, 'painted drywall', size=12.5, fill=C['muted'], anchor='middle')
    g.rect(ox - 3, Y1(36.0), bw + 6, 0.75 * s1, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(ox, Y1(35.25), bw, 3.5 * s1, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(ox, Y1(31.75), 2.5 * s1, 22.25 * s1, fill=C['newfill'], stroke=C['primary'], sw=1.4)
    g.rect(ox + bw - 2.5 * s1, Y1(31.75), 2.5 * s1, 22.25 * s1, fill=C['newfill'], stroke=C['primary'], sw=1.4)
    g.text(ox + bw / 2, Y1(21), '22-1/4" bay', size=12.5, weight=700, fill=C['primary'], anchor='middle')
    g.rect(ox, Y1(9.5), bw, 9.5 * s1, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.2)
    g.text(ox + bw / 2, Y1(4.75) + 4, '9-1/2" base', size=12.5, weight=700, anchor='middle', halo=True)

    xr = ox + bw
    marks = [
        (121.5, '121-1/2" AFF new ceiling drywall'),
        (117.5, '117-1/2" AFF crown bottom'),
        (48.0, '48" AFF entry switch center'),
        (36.0, '36" AFF cap & counter top (LOCKED)'),
        (31.75, '31-3/4" AFF rail bottom'),
        (9.5, '9-1/2" AFF base top'),
        (0.0, '0" AFF (add ~3/4" floor buildup)'),
    ]
    for m, lbl in marks:
        yy = Y1(m)
        g.line(xr, yy, xr + 10, yy, stroke=C['fg'], sw=1.0)
        if m == 48.0:
            g.line(ox, yy, ox + bw, yy, stroke=C['open'], sw=1.0, dash='4 3')
        if m == 117.5:
            g.text(xr + 14, yy + 12, lbl, size=12.5)
        elif m == 31.75:
            g.text(xr + 14, yy + 14, lbl, size=12.5, fill=C['primary'])
        else:
            g.text(xr + 14, yy + 4, lbl, size=12.5, weight=700 if m in (121.5, 36.0) else None)

    # Panel 2 (Top Right): KS-1 36" Zero-Rip Shaker Stack (compact scale 6.2 px = 1 in. so it fits cleanly above KS-2!)
    g.line(434, 14, 434, 512, stroke=C['border'], sw=1.2)
    g.text(452, 24, '2. 36" Board-and-Batten Section (Recommended Makeup)', size=13.5, weight=700)
    g.text(452, 42, '3/4" pine + 1-1/2" cap gives a 3/4" lip; rip only the base and 1 corner batten', size=12.5, fill=C['muted'])
    sx = 492
    s2 = 6.2
    Y2 = lambda v: 58 + (38.0 - v) * s2
    g.rect(sx - 24, Y2(38.0), 16, 38.0 * s2, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(sx - 8, Y2(38.0), 8, 38.0 * s2, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(sx, Y2(9.5), 8, 9.5 * s2, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    g.rect(sx, Y2(31.75), 8, 22.25 * s2, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(sx, Y2(35.25), 8, 3.5 * s2, fill=C['railfill'], stroke=C['primary'], sw=1.6)
    g.rect(sx, Y2(36.0), 16, 0.75 * s2, fill=C['crownfill'], stroke=C['crown'], sw=1.8)

    g.line(sx + 16, Y2(35.6), sx + 38, Y2(36.6), stroke=C['crown'], sw=1.1)
    g.text(sx + 42, Y2(36.6) + 4, '1×2 cap (3/4" × 1-1/2"): 3/4" lip at 36" AFF', size=12.5, weight=700, fill=C['crown'])

    g.line(sx + 8, Y2(33.2), sx + 38, Y2(31.5), stroke=C['primary'], sw=1.1)
    g.text(sx + 42, Y2(31.5) + 4, '1×4 top rail (3-1/2" tall): two 15-ga nails/stud', size=12.5, weight=700, fill=C['primary'])

    g.line(sx + 8, Y2(20.5), sx + 38, Y2(20.5), stroke=C['primary'], sw=1.1)
    g.text(sx + 42, Y2(20.5) + 4, '1×3 vertical battens (22-1/4" tall by 2-1/2" wide)', size=12.5, weight=700, fill=C['primary'])
    g.text(sx + 42, Y2(20.5) + 20, '18-ga 2" brads + 23-ga pins (1-3/8" max), opposing angles', size=12.5, fill=C['muted'])

    g.line(sx + 8, Y2(4.75), sx + 38, Y2(4.75), stroke=C['fg'], sw=1.1)
    g.text(sx + 42, Y2(4.75) + 4, '9-1/2" baseboard (new 1×12 pine, ripped)', size=12.5, weight=700)

    # Panel 3 (Bottom Right): KS-2 4" Primed MDF Ceiling Crown on NEW 1/2" Ceiling Drywall + 2x4 Blocking!
    g.rect(452, 314, 514, 198, fill='#fafbfa', stroke=C['border'], sw=1.2, rx=5)
    g.text(466, 336, '3. 4" Primed MDF Crown on New 1/2" Ceiling Drywall', size=13.5, weight=700, fill=C['crown'])
    cx0, cy0 = 492, 360
    # Ceiling joist / 2x4 pre-drywall crown block + NEW 1/2" ceiling drywall + wall top plate + wall drywall
    g.rect(cx0, cy0, 122, 16, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(cx0 + 12, cy0 + 16, 110, 8, fill='#dce6ec', stroke=C['primary'], sw=1.1)  # New 1/2" ceiling drywall!
    g.rect(cx0, cy0 + 16, 12, 114, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(cx0 + 12, cy0 + 24, 8, 106, fill='#eceee9', stroke=C['fg'], sw=1.0)
    g.poly([(cx0 + 20, cy0 + 24), (cx0 + 80, cy0 + 24), (cx0 + 80, cy0 + 34),
            (cx0 + 54, cy0 + 54), (cx0 + 34, cy0 + 82), (cx0 + 20, cy0 + 100)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.8)
    g.line(cx0 + 72, cy0 + 32, cx0 + 62, cy0 + 6, stroke=C['crimson'], sw=1.6)
    g.line(cx0 + 27, cy0 + 92, cx0 + 5, cy0 + 82, stroke=C['crimson'], sw=1.6)
    g.vdim(cx0 + 88, cy0 + 24, cy0 + 100, '4"', size=12.5, color=C['crown'], side='right')

    g.text(640, 362, 'Demoed ceiling gets new 1/2" drywall:', size=12.5, weight=700, fill=C['lock'])
    g.text(640, 380, '• Add 2×4 flat blocking between parallel', size=12.5)
    g.text(640, 396, '  ceiling joists before hanging drywall.', size=12.5, weight=700)
    g.text(640, 414, '• Primed MDF approved (117-1/2"–121-1/2").', size=12.5)
    g.text(640, 432, '• 15-ga 2-1/2" nails into joists & top plate.', size=12.5)
    g.text(640, 452, '• East 13"–27-1/2" north (Subpanel strip):', size=12.5, weight=700, fill=C['crimson'])
    g.text(640, 468, '  nail upward into ceiling blocking ONLY.', size=12.5, fill=C['crimson'])
    g.text(640, 488, '• Shellac-seal cut MDF ends over range.', size=12.5, weight=700, fill=C['open'])
    return g.render()


def svg_north_wall() -> str:
    s = 4.0
    L, H = 115.5, 121.5
    ML, MT = 52, 46
    w, h = 602, 656
    g = Svg(w, h, 'svg-kw04-north', 'North Entry Wall face-on elevation at 1/2 in. per 1 ft')
    X = lambda x: ML + x * s
    Y = lambda y: MT + (H - y) * s

    g.text(ML, 20, 'West end (0", NW range corner)', size=12.5, weight=700, fill=C['primary'])
    g.text(X(L), 20, 'East end (115-1/2", NE hall corner)', size=12.5, weight=700, fill=C['primary'], anchor='end')

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X(0), Y(121.5), L * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X(L / 2), Y(119.5) + 4, 'C-1: 4" Primed MDF Crown on New Ceiling Drywall (115-1/2")',
           size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)

    g.rect(X(0), Y(34.75), 24.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(0), Y(36.0), 25.5 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.5)
    g.rect(X(0), Y(43.75), 0.875 * s, 7.75 * s, fill=C['stonefill'], stroke=C['open'], sw=1.1, dash='3 2')
    g.rect(X(0), Y(45.0), 3.5 * s, 1.25 * s, fill=C['stonefill'], stroke=C['crimson'], sw=1.2, dash='3 2')
    g.text(X(12.0), Y(24.0), 'Range-right', size=12.0, weight=700, anchor='middle', halo=True)
    g.text(X(12.0), Y(19.0), '18" base', size=12.0, weight=700, anchor='middle', halo=True)
    g.text(X(12.0), Y(13.8), '25-1/2" counter', size=11.5, anchor='middle', halo=True)

    pw, ph = 4.5, 2.75
    wx = 6.0
    g.rect(X(wx - pw / 2), Y(39.5 + ph / 2), pw * s, ph * s, fill='#f7f3e8', stroke=C['lock'], sw=2.0, rx=2)
    g.circle(X(wx - 0.9), Y(39.5), 1.6, fill=C['lock'])
    g.circle(X(wx + 0.9), Y(39.5), 1.6, fill=C['lock'])
    g.line(X(wx + pw / 2), Y(39.5), X(14), Y(56), stroke=C['lock'], sw=1.2)
    g.text(X(15), Y(58), 'W2-N (in North drywall)', size=12.5, weight=700, fill=C['lock'], halo=True)
    g.text(X(15), Y(58) + 16, '5-3/4" east of bare west studs · 39-1/2" AFF', size=12.5, fill=C['fg'], halo=True)

    g.rect(X(25.5), Y(9.5), 90.0 * s, 9.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.2)
    g.rect(X(25.625), Y(35.25), 89.875 * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X(25.625), Y(36.0), 89.875 * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)

    bays = [26.625, 26.625, 26.625]
    cur = 25.625
    for idx in range(4):
        g.rect(X(cur), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
        if idx < 3:
            bw_in = bays[idx]
            cx = cur + 2.5 + bw_in / 2
            if idx == 1:
                y1, y2, y3 = 28.7, 25.6, 22.5
            else:
                y1, y2, y3 = 28.2, 24.8, 21.4
            g.text(X(cx), Y(y1), f'North bay {idx + 1}', size=12.0, weight=700, fill=C['primary'], anchor='middle', halo=True)
            g.text(X(cx), Y(y2), f'{inch(bw_in)} wide', size=11.5, fill=C['fg'], anchor='middle', halo=True)
            g.text(X(cx), Y(y3), '22-1/4" tall', size=11.5, fill=C['muted'], anchor='middle', halo=True)
            cur += 2.5 + bw_in

    nlx = 70.5625
    g.rect(X(nlx - pw / 2), Y(13.5 + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.text(X(nlx), Y(18.8), 'N-LOW (required,', size=11.2, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X(nlx), Y(16.0), 'proposed spot)', size=11.2, fill=C['open'], anchor='middle', halo=True)

    swx = 109.5
    g.rect(X(swx - 2.25), Y(48.0 + 2.25), 4.5 * s, 4.5 * s, fill=C['opensoft'], stroke=C['fg'], sw=1.5, rx=2)
    g.line(X(swx - 2.25), Y(48.0), X(95), Y(68), stroke=C['fg'], sw=1.0)
    g.text(X(94), Y(70), 'SW-ENTRY 2-gang dimmers', size=12.5, weight=700, anchor='end', halo=True)
    g.text(X(94), Y(70) + 16, '6" west of northeast corner · 48" AFF', size=12.5, fill=C['muted'], anchor='end', halo=True)

    y_d1 = Y(0) + 24
    y_d2 = Y(0) + 52
    g.hdim(X(0), X(25.5), y_d1, '25-1/2" counter', size=12.5)
    g.hdim(X(25.625), X(115.5), y_d1, '89-7/8" wainscot (1/8" caulk joint at counter)', size=12.5, color=C['primary'])
    g.hdim(X(0), X(115.5), y_d2, '115-1/2" total North wall (wall-to-wall; field tape ____)', size=12.5)

    xr = X(L) + 8
    for aff, lbl in ((121.5, '121-1/2"'), (117.5, '117-1/2"'), (48.0, '48"'), (36.0, '36"'), (9.5, '9-1/2"'), (0.0, '0"')):
        g.line(X(L), Y(aff), xr, Y(aff), stroke=C['fg'], sw=1.0)
        yy = Y(aff) + (10 if aff == 117.5 else 4)
        g.text(xr + 4, yy, lbl, size=12.5, weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_step_and_nook() -> str:
    s = 4.0
    H = 121.5
    MT = 46
    w, h = 602, 656
    g = Svg(w, h, 'svg-kw05-step-nook', 'Step Return Wall and West Rear-Door Nook Wall elevations')
    Y = lambda y: MT + (H - y) * s

    ox1 = 26
    L1 = 31.5
    X1 = lambda x: ox1 + x * s
    g.text(ox1, 18, 'Step Return (31-1/2")', size=13.0, weight=700, fill=C['primary'])
    g.text(ox1, 34, 'Left: nook inside · Right: range', size=12.5, fill=C['muted'])

    g.rect(X1(0), Y(H), L1 * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X1(0), Y(121.5), L1 * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X1(L1 / 2), Y(111), 'C-5 Crown', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(111) + 16, 'wraps the outside', size=12.5, fill=C['crown'], anchor='middle')
    g.text(X1(L1 / 2), Y(111) + 32, 'corner (90°)', size=12.5, fill=C['crown'], anchor='middle')

    g.rect(X1(0), Y(9.5), L1 * s, 9.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.2)
    g.rect(X1(0), Y(35.25), L1 * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X1(0), Y(36.0), (L1 + 0.75) * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(X1(0), Y(31.75), 0.75 * s, 22.25 * s, fill=C['ctx'], stroke=C['fg'], sw=1.0)
    g.rect(X1(0.75), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X1(L1 - 2.5), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.text(X1(L1 / 2), Y(26.0), 'Step bay', size=12.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(21.0), '25-3/4" wide', size=12.5, anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(16.2), '22-1/4" tall', size=12.5, fill=C['muted'], anchor='middle', halo=True)

    g.hdim(X1(0), X1(L1), Y(0) + 26, '31-1/2" Step', size=12.5, color=C['primary'])
    g.text(X1(L1 / 2), Y(0) + 50, 'Right end: 45°', size=12.5, fill=C['muted'], anchor='middle')
    g.text(X1(L1 / 2), Y(0) + 65, 'mitered return', size=12.5, fill=C['muted'], anchor='middle')

    ox2 = 252
    L2 = 59.75
    X2 = lambda x: ox2 + x * s
    g.text(ox2, 18, 'West Rear-Door Nook (59-3/4")', size=13.0, weight=700, fill=C['primary'])
    g.text(ox2, 34, 'Left: south (0" SW) · Right: north (59-3/4")', size=12.5, fill=C['muted'])

    g.rect(X2(0), Y(H), L2 * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X2(0), Y(121.5), L2 * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X2(L2 / 2), Y(119.5) + 4, 'C-4: 4" MDF Crown (59-3/4")', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)

    g.rect(X2(0), Y(78.625), 25.875 * s, 78.625 * s, fill='none', stroke=C['open'], sw=1.3, dash='5 3')
    g.text(X2(12.9), Y(66), 'Rear door', size=12.5, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(12.9), Y(66) + 16, 'opens against', size=12.5, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(12.9), Y(66) + 32, 'this wall', size=12.5, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(43), Y(100), 'Painted wall', size=12.5, fill=C['muted'], italic=True, anchor='middle')

    g.rect(X2(0), Y(9.5), L2 * s, 9.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.2)
    g.rect(X2(0), Y(35.25), L2 * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(0), Y(36.0), L2 * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(X2(0), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(L2 - 3.25), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(L2 - 0.75), Y(31.75), 0.75 * s, 22.25 * s, fill=C['ctx'], stroke=C['fg'], sw=1.0)
    g.rect(X2(28.25), Y(31.75), 2.5 * s, 22.25 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)

    for cx in (15.375, 43.625):
        g.text(X2(cx), Y(28.6), '25-3/4" bay', size=12.0, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(43), Y(70), '2 equal bays;', size=12.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(43), Y(70) + 16, '3-1/4" corner batten', size=12.5, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(43), Y(70) + 32, 'at the step corner', size=12.5, fill=C['primary'], anchor='middle', halo=True)

    g.rect(X2(44.0 - 2.25), Y(13.5 + 1.375), 4.5 * s, 2.75 * s, fill='#ffffff', stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.text(X2(43.625), Y(23.8), 'W-NOOK (13-1/2")', size=11.2, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(43.625), Y(20.0), 'required, proposed', size=11.2, fill=C['open'], anchor='middle', halo=True)

    g.hdim(X2(0), X2(L2), Y(0) + 26, '59-3/4" Nook (tape SW casing)', size=12.5, color=C['primary'])

    xr = X2(L2) + 8
    for aff, lbl in ((121.5, '121-1/2"'), (117.5, '117-1/2"'), (78.625, '78-5/8"'), (36.0, '36"'), (9.5, '9-1/2"'), (0.0, '0"')):
        g.line(X2(L2), Y(aff), xr, Y(aff), stroke=C['fg'], sw=1.0)
        yy = Y(aff) + (10 if aff == 117.5 else 4)
        g.text(xr + 4, yy, lbl, size=12.5, weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_west_range_wall() -> str:
    w, h = 598, 700
    g = Svg(w, h, 'svg-kw06-range', 'West Range Wall framing and elevation (1/2 in. per 1 ft) plus equal-scale stone ledge section (ON HOLD, pending owner)')

    # --- PANEL 1 (LEFT, x = 0..340): Wall & Concealed Framing Elevation at 1/2 in. per 1 ft (4.0 px/in) ---
    s = 4.0
    L, H = 66.25, 121.5
    ML, MT = 22, 52
    X = lambda x: ML + x * s
    Y = lambda y: MT + (H - y) * s

    g.text(12, 18, '1. Wall & Framing Elevation (1/2" per 1 ft)', size=12.5, weight=700, fill=C['primary'])
    g.text(12, 34, 'Left: south step (0") · Right: north (66-1/4")', size=12.0, fill=C['muted'])

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.5)
    g.rect(X(0), Y(117.5), L * s, 72.5 * s, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.1)

    hcl = 33.125
    sh_w = 8.625
    c_left_end = hcl - sh_w / 2 - 0.5
    c_right_start = hcl + sh_w / 2 + 0.5

    # Open 4" x 9-5/8" gap between crown self-returns (confirm whether tile continues above 117-1/2")
    g.rect(X(c_left_end), Y(121.5), (c_right_start - c_left_end) * s, 4.0 * s,
           fill=C['opensoft'], stroke=C['open'], sw=1.1, dash='3 2')

    # Concealed hood wood blocking: 68" to 86" AFF and upper backing 104" to 121-1/2" AFF flanking clear center duct bay
    for bx0, bw_in in ((15.0, 13.0), (38.25, 13.0)):
        g.rect(X(bx0), Y(86.0), bw_in * s, 18.0 * s, fill='#f3e1c0', stroke=C['open'], sw=1.2, dash='4 2', op=0.65)
        g.rect(X(bx0), Y(117.5), bw_in * s, 13.5 * s, fill='#f3e1c0', stroke=C['open'], sw=1.1, dash='4 2', op=0.55)

    # Shroud and Zephyr Savona ZSA-E30AS hood (bottom at 67" planning value; 67" to 68" target, VERIFY IN FIELD)
    g.rect(X(hcl - sh_w / 2), Y(121.5), sh_w * s, 40.0 * s, fill='#e3e7e9', stroke=C['fg'], sw=1.5)
    g.poly([(X(hcl - 14.9375), Y(67.0)), (X(hcl + 14.9375), Y(67.0)),
            (X(hcl + 14.9375), Y(70.5)), (X(hcl + sh_w / 2), Y(81.5)), (X(hcl - sh_w / 2), Y(81.5)),
            (X(hcl - 14.9375), Y(70.5))],
           fill='#d5dce0', stroke=C['fg'], sw=1.5, op=0.88)
    g.text(X(hcl), Y(72.3), 'Zephyr Savona', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(hcl), Y(67.9), 'ZSA-E30AS (30")', size=11.2, weight=700, anchor='middle', halo=True)
    g.rect(X(35.25 - 1.0), Y(86.0), 2.0 * s, 3.0 * s, fill='#ffffff', stroke=C['crimson'], sw=1.3, dash='3 2')
    g.line(X(36.25), Y(84.5), X(51.5), Y(90.0), stroke=C['crimson'], sw=1.0)
    g.text(X(52.0), Y(91.0), 'HD-1', size=11.5, weight=700, fill=C['crimson'], halo=True)

    # 4" MDF Crown C-6L and C-6R
    g.rect(X(0), Y(121.5), c_left_end * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.rect(X(c_right_start), Y(121.5), (L - c_right_start) * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.line(X(c_left_end - 1.5), Y(121.5), X(c_left_end - 1.5), Y(117.5), stroke=C['crown'], sw=1.2)
    g.line(X(c_right_start + 1.5), Y(121.5), X(c_right_start + 1.5), Y(117.5), stroke=C['crown'], sw=1.2)
    g.text(X(14.0), Y(111.5), 'C-6L: 28-5/16"', size=11.5, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.text(X(52.2), Y(111.5), 'C-6R: 28-5/16"', size=11.5, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.line(X(hcl + sh_w / 2), Y(100.5), X(42.5), Y(100.5), stroke=C['fg'], sw=0.9)
    g.text(X(43.2), Y(101.8), '8-5/8" shroud', size=11.2, weight=700, anchor='start', halo=True)

    g.text(X(13.5), Y(56.5), 'Cloé Crème', size=12.0, weight=700, fill=C['stone'], anchor='middle', halo=True)
    g.text(X(13.5), Y(51.8), '2-1/2" × 8"', size=11.5, fill=C['stone'], anchor='middle', halo=True)

    # Proposed stone riser (36" to 43-3/4"), concealed 2x6 blocking band, 3 steel cleats, and proposed stone cap (43-3/4" to 45")
    g.rect(X(0), Y(43.75), L * s, 7.75 * s, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    # Concealed 2x6 blocking band (41" to 45-3/4" in W1 bay 0..16"; 40-1/4" to 45-3/4" across 16..66-1/4")
    g.rect(X(0), Y(45.75), 16.0 * s, 4.75 * s, fill='#f7ecd9', stroke=C['open'], sw=1.4, dash='4 2', op=0.65)
    g.rect(X(16.0), Y(45.75), (L - 16.0) * s, 5.5 * s, fill='#f7ecd9', stroke=C['open'], sw=1.4, dash='4 2', op=0.65)
    # Proposed 1-1/4" stone cap ledge (43-3/4" to 45")
    g.rect(X(0), Y(45.0), L * s, 1.25 * s, fill='#d6cfc2', stroke=C['open'], sw=1.6, dash='5 2')
    # Three 1/4" steel L-cleats at 43-3/4" AFF (clear of W1 at 9")
    for cx_in in (14.5, 33.125, 54.5):
        g.rect(X(cx_in - 2.0), Y(45.25), 4.0 * s, 1.5 * s, fill=C['crimson'], stroke='#ffffff', sw=0.8)

    # Proposed W1 horizontal GFCI at 9" north, 39-1/2" AFF
    g.rect(X(9.0 - 2.25), Y(39.5 + 1.375), 4.5 * s, 2.75 * s, fill='#f7f3e8', stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.circle(X(9.0 - 0.9), Y(39.5), 1.3, fill=C['open'])
    g.circle(X(9.0 + 0.9), Y(39.5), 1.3, fill=C['open'])
    g.rect(X(29.0), Y(59.2), 35.5 * s, 10.5 * s, fill='#fff5f5', stroke=C['crimson'], sw=1.5, rx=3)
    g.line(X(46.5), Y(48.7), X(46.5), Y(45.2), stroke=C['crimson'], sw=1.2)
    g.text(X(46.75), Y(55.0), 'Stone Ledge: ON HOLD', size=11.2, weight=700, fill=C['crimson'], anchor='middle')
    g.text(X(46.75), Y(50.6), 'Pending owner', size=11.0, weight=700, fill=C['crimson'], anchor='middle')

    # Base cabinets & substrate below 36" AFF:
    # 1/2" cement backer runs from floor (0") up behind the 30" range + ~3" each side (15" to 51" north);
    # 1/2" drywall stays behind the outer portions of the two 18" base cabinets (0..15" and 51..66-1/4").
    g.rect(X(0), Y(36.0), 18.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(48.0), Y(36.0), 18.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(66.0), Y(36.0), 0.25 * s, 36.0 * s, fill=C['opensoft'], stroke=C['open'], sw=1.0)
    # Full-height 1/2" cement backer zone from 0" AFF up behind 30" range + 3" overlap each side (15" to 51" north)
    g.rect(X(15.0), Y(36.0), 36.0 * s, 36.0 * s, fill='#dce5e2', stroke=C['lock'], sw=1.6, dash='5 2', op=0.85)
    # 30" Viking range outline over the floor-to-ceiling backer zone
    g.rect(X(18.0), Y(36.0), 30.0 * s, 36.0 * s, fill='#dfe4e6', stroke=C['fg'], sw=1.6, op=0.68)
    g.rect(X(18.0), Y(37.0), 30.0 * s, 1.0 * s, fill='#bac2c6', stroke=C['fg'], sw=1.2)
    g.rect(X(53.0 - 1.375), Y(16.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.3, dash='3 2')

    g.text(X(7.5), Y(24.5), 'Left 18"', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(7.5), Y(19.5), 'base', size=11.2, anchor='middle', halo=True)
    g.text(X(7.5), Y(14.0), '(drywall)', size=11.0, fill=C['muted'], anchor='middle', halo=True)
    g.text(X(33.0), Y(29.8), '30" Viking Range', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(33.0), Y(25.0), 'VGCC5304BSS', size=11.2, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X(33.0), Y(20.4), '(1" island trim)', size=11.0, fill=C['muted'], anchor='middle', halo=True)
    g.text(X(33.0), Y(12.6), '1/2" backer to floor', size=11.2, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.0), Y(8.0), '(30" + ~3" sides)', size=11.0, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(57.2), Y(30.0), 'Right 18"', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(57.2), Y(25.4), 'base', size=11.2, anchor='middle', halo=True)
    g.text(X(57.2), Y(20.8), '(drywall)', size=11.0, fill=C['muted'], anchor='middle', halo=True)
    g.text(X(57.2), Y(7.8), 'RG box', size=11.0, weight=700, fill=C['primary'], anchor='middle', halo=True)

    xr = X(L) + 4
    for aff, lbl, colr in (
        (121.5, '121-1/2"', C['fg']),
        (117.5, '117-1/2"', C['fg']),
        (86.0, '86"', C['open']),
        (67.0, '67"*', C['fg']),
        (39.5, '39-1/2"*', C['open']),
        (36.0, '36"', C['fg']),
        (0.0, '0"', C['fg']),
    ):
        g.line(X(L), Y(aff), xr, Y(aff), stroke=colr, sw=1.0)
        if aff == 117.5:
            yy = Y(aff) + 10
        elif aff == 39.5:
            yy = Y(aff) - 1
        elif aff == 36.0:
            yy = Y(aff) + 7
        else:
            yy = Y(aff) + 4
        g.text(xr + 2, yy, lbl, size=11.0, fill=colr, weight=700 if aff in (121.5, 36.0) else None)

    g.hdim(X(0), X(18), Y(0) + 22, '18"', size=12.0)
    g.hdim(X(18), X(48), Y(0) + 22, '30" Viking', size=12.0)
    g.hdim(X(48), X(66.0), Y(0) + 22, '18"', size=12.0)
    g.hdim(X(0), X(66.25), Y(0) + 46, '66-1/4" wall (66" bases + 1/4" gap)', size=12.0)

    # Framing & symbol legend below Panel 1 (y = 594..694)
    g.rect(12, 594, 326, 100, fill='#fafbfa', stroke=C['border'], sw=1.0, rx=4)
    g.rect(20, 603, 18, 9, fill='#dce5e2', stroke=C['lock'], sw=1.3, dash='3 2')
    g.text(44, 611, '1/2" backer from floor up (range + ~3" each side)', size=11.0, weight=700, fill=C['lock'])
    g.rect(20, 620, 18, 9, fill='#f7ecd9', stroke=C['open'], sw=1.3, dash='3 2')
    g.text(44, 628, '2×6 ledge blocking (ON HOLD, pending owner)', size=11.0, fill=C['crimson'])
    g.rect(20, 637, 18, 7, fill=C['crimson'])
    g.text(44, 644, 'Three 1/4" steel L-cleats (ON HOLD, pending owner)', size=11.0, fill=C['crimson'])
    g.rect(20, 652, 18, 9, fill='#f3e1c0', stroke=C['open'], sw=1.2, dash='3 2')
    g.text(44, 660, 'Hood wood blocking: 68"–86" & 104"–121-1/2" AFF', size=11.0, fill=C['fg'])
    g.text(20, 675, '*67" hood: VERIFY IN FIELD (67"–68" target); W1 proposed.', size=11.0, fill=C['muted'])
    g.text(20, 689, 'Stone ledge: ON HOLD, pending owner (no ledge height set).', size=11.0, weight=700, fill=C['crimson'])

    # --- DIVIDER ---
    g.line(346, 12, 346, 690, stroke=C['border'], sw=1.2)

    # --- PANEL 2 (RIGHT, x = 352..596): Equal-Scale Cross-Section Through Proposed Stone Riser & Cap Ledge ---
    g.text(356, 18, '2. Ledge Section — ON HOLD', size=12.5, weight=700, fill=C['crimson'])
    g.text(356, 34, 'Pending owner (no ledge height set)', size=11.5, weight=700, fill=C['crimson'])

    s2 = 13.5   # 13.5 px per 1 in. in BOTH X and Y (true 1:1 aspect ratio)
    x_sf = 408.0   # 0" = front face of wood stud & 2x6 blocking
    y_top_aff = 48.0
    YS = lambda aff: 74.0 + (y_top_aff - aff) * s2
    XS = lambda dx: x_sf + dx * s2

    # 3-1/2" wood stud (-3.5" to 0", 34.75" to 48.0" AFF)
    g.rect(XS(-3.5), YS(48.0), 3.5 * s2, 13.25 * s2, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    # 2x6 horizontal ledge blocking (-1.5" to 0", 41.0" to 45.75" AFF in W1 bay)
    g.rect(XS(-1.5), YS(45.75), 1.5 * s2, 4.75 * s2, fill='#f3e1c0', stroke=C['open'], sw=1.6)
    g.line(XS(-1.5), YS(45.75), XS(0), YS(41.0), stroke=C['open'], sw=0.9)
    g.line(XS(0), YS(45.75), XS(-1.5), YS(41.0), stroke=C['open'], sw=0.9)
    # Cable bore >= 1-1/4" behind stud face (-2.1", 43.0" AFF) + 1/16" steel nail plate on stud face
    g.circle(XS(-2.1), YS(43.0), 4.2, fill='#fff9db', stroke=C['crimson'], sw=1.3)
    g.rect(XS(-0.08), YS(42.5), 2.2, 1.5 * s2, fill=C['crimson'])

    # Horizontal W1 box (-2.5" to 0") + ~1-1/4" mud ring (0" to +1.25") + screwless plate at 39-1/2" AFF
    g.rect(XS(-2.4), YS(40.6), 2.4 * s2, 2.2 * s2, fill='#ffffff', stroke=C['primary'], sw=1.3, dash='3 2')
    g.rect(XS(0.0), YS(40.4), 1.25 * s2, 1.8 * s2, fill='#eef4f7', stroke=C['primary'], sw=1.3)
    g.rect(XS(1.25), YS(40.875), 0.20 * s2, 2.75 * s2, fill='#f7f3e8', stroke=C['open'], sw=1.5)

    # 1/2" cement backer board (0" to +0.5"), notched around cleat vertical leg (43.75" to 45.5") and W1 ring;
    # Behind the 30" range (+ a few inches each side), 1/2" cement backer continues down to 0" floor (drywall behind 18" bases).
    g.rect(XS(0.0), YS(48.0), 0.5 * s2, 2.5 * s2, fill='#d5d8d6', stroke=C['fg'], sw=1.1)
    g.rect(XS(0.0), YS(43.75), 0.5 * s2, 3.35 * s2, fill='#d5d8d6', stroke=C['fg'], sw=1.1)
    g.rect(XS(0.0), YS(38.6), 0.5 * s2, 3.85 * s2, fill='#dce5e2', stroke=C['lock'], sw=1.2)
    # 1-1/4" cement-board screw stopping inside 1-1/2" blocking
    g.line(XS(0.5), YS(42.2), XS(-0.75), YS(42.2), stroke=C['fg'], sw=1.4)

    # 1/4" steel L-cleat: vertical leg on blocking (43.75" to 45.5") + #12 x 1-1/2" max screw + 2-1/2" horizontal tongue
    g.rect(XS(0.0), YS(45.5), 0.25 * s2, 1.75 * s2, fill=C['crimson'])
    g.rect(XS(0.0), YS(43.75), 2.75 * s2, 0.25 * s2, fill=C['crimson'])   # 2-1/2" tongue past 1/4" vertical leg
    g.line(XS(0.25), YS(44.8), XS(-1.25), YS(44.8), stroke=C['crimson'], sw=1.7)

    # Cloe Creme tile above 45" AFF (+0.5" to +0.95", 45.0" to 48.0" AFF)
    g.rect(XS(0.5), YS(48.0), 0.45 * s2, 3.0 * s2, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.1)

    # 3/4" (2 cm) heatproof stone riser (+0.5" to +1.25", 36.0" to 43.75" AFF, interrupted by W1 ring)
    g.rect(XS(0.55), YS(43.75), 0.70 * s2, 3.35 * s2, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    g.rect(XS(0.55), YS(38.6), 0.70 * s2, 2.6 * s2, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    # 100% high-temperature silicone bed line (amber/teal highlight at joints)
    g.line(XS(0.52), YS(43.75), XS(0.52), YS(40.4), stroke=C['primary'], sw=1.4, dash='2 2')
    g.line(XS(0.55), YS(43.75), XS(3.0), YS(43.75), stroke=C['primary'], sw=1.5, dash='2 2')

    # 1-1/4" (3 cm) heatproof stone cap ledge (+0.5" to +4.0" = 3-1/2" projection from backer; 43.75" to 45.0" AFF)
    g.rect(XS(0.5), YS(45.0), 3.5 * s2, 1.25 * s2, fill='#d6cfc2', stroke=C['fg'], sw=1.6)
    # Rodded underside (fiberglass or stainless steel rod slot in cap underside)
    g.line(XS(0.9), YS(44.05), XS(3.6), YS(44.05), stroke=C['fg'], sw=1.8, dash='4 2')

    # 36" Countertop (+0.5" to +5.0", 34.75" to 36.0" AFF)
    g.rect(XS(0.5), YS(36.0), 4.5 * s2, 1.25 * s2, fill=C['stonefill'], stroke=C['fg'], sw=1.5)

    # Section dimensions (equal scale)
    g.hdim(XS(0.5), XS(4.0), YS(48.0) - 10, '3-1/2" cap', size=11.5)
    g.hdim(XS(1.25), XS(4.0), YS(42.2), '', size=11.5, below=True, color=C['primary'])
    g.text(XS(2.85), YS(42.2) + 15, '2-3/4" lip', size=11.2, weight=700, fill=C['primary'], anchor='middle', halo=True)

    # Clean right-side leaders on Section (x = 482..594, well spaced vertically >= 18px apart!)
    g.line(XS(0.95), YS(46.8), 482, YS(46.8), stroke=C['stone'], sw=0.9)
    g.text(485, YS(46.8) + 4, 'Cloé tile (to 117-1/2")', size=11.2, fill=C['fg'])

    g.line(XS(4.0), YS(44.4), 482, YS(44.4), stroke=C['fg'], sw=0.9)
    g.text(485, YS(44.4) + 4, '1-1/4" cap (rodded)', size=11.2, weight=700)

    g.line(XS(1.25), YS(41.2), 482, YS(39.8) - 16, stroke=C['stone'], sw=0.9)
    g.text(485, YS(39.8) - 12, '3/4" stone riser', size=11.2, fill=C['fg'])

    g.line(XS(1.45), YS(39.5), 482, YS(39.5) + 6, stroke=C['open'], sw=0.9)
    g.text(485, YS(39.5) + 10, 'W1 at 39-1/2" (prop.)', size=11.2, weight=700, fill=C['open'])

    g.text(485, YS(35.5) + 2, '36" counter (backer', size=11.0, weight=700)
    g.text(485, YS(35.5) + 16, 'to floor at range)', size=11.0, fill=C['lock'])

    # Structured section specification callouts below drawing (y = 282..694, x = 356..592)
    sy = 290
    g.rect(354, sy - 10, 238, 412, fill='#fafbfa', stroke=C['border'], sw=1.0, rx=4)
    sec_lines = [
        ('Stone ledge: ON HOLD (pending owner):', True, C['crimson']),
        ('• Ledge plan is ON HOLD pending owner;', True, C['crimson']),
        ('  no ledge height is set on this sheet.', False, C['fg']),
        ('• Hold ledge blocking, cleats & stone', False, C['fg']),
        ('  cuts until owner lifts this hold', False, C['fg']),
        ('  (blocking ~2" above outlet when set).', False, C['muted']),
        ('Section parts (ledge ON HOLD):', True, C['primary']),
        ('• 1/2" cement backer runs from floor', True, C['lock']),
        ('  up behind 30" range (+ a few in.', False, C['lock']),
        ('  each side); drywall behind bases.', False, C['fg']),
        ('• 2×6 blocking (ON HOLD): two 3"', False, C['fg']),
        ('  screws/stud; cables 1-1/4"+ back', False, C['muted']),
        ('  with 1/16" steel nail plates.', False, C['muted']),
        ('• Notch backer at cleats; 1-1/4" screws.', False, C['fg']),
        ('• Three 1/4" steel L-cleats (ON HOLD):', False, C['fg']),
        ('  2-1/2" tongue; #12 × 1-1/2" max.', True, C['crimson']),
        ('• 3/4" (2 cm) stone riser + 1-1/4"', False, C['fg']),
        ('  (3 cm) cap (3-1/2" deep = 2-3/4"', True, C['primary']),
        ('  usable lip; rodded underside).', False, C['fg']),
        ('• Cap bears on riser and cleats;', True, C['fg']),
        ('  bed in 100% high-temp silicone.', True, C['primary']),
    ]
    for idx, (txt, bold, colr) in enumerate(sec_lines):
        g.text(362, sy + 6 + idx * 18.4, txt, size=11.0, weight=700 if bold else None, fill=colr)

    return g.render()


def svg_east_wall() -> str:
    s = 4.0
    L, H = 126.25, 121.5
    ML, MT = 28, 46
    w, h = 612, 656
    g = Svg(w, h, 'svg-kw07-east', 'East Wall face-on elevation at 1/2 in. per 1 ft')
    X = lambda x: ML + x * s
    Y = lambda y: MT + (H - y) * s

    g.text(ML, 18, 'North end (NE hallway corner)', size=12.5, weight=700, fill=C['primary'])
    g.text(X(L), 18, 'South end (SE corner, tape 0")', size=12.5, weight=700, fill=C['primary'], anchor='end')

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X(0), Y(121.5), L * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X(56), Y(119.5) + 4, 'C-2: 4" MDF Crown on New Ceiling Drywall (126-1/4")', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)

    g.rect(X(0.25), Y(82.5), 33.0 * s, 82.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.1)
    g.rect(X(0.25), Y(79.0), 29.5 * s, 79.0 * s, fill='#ffffff', stroke=C['fg'], sw=1.4)
    g.text(X(15.0), Y(48), 'Hall Opening', size=12.5, weight=700, anchor='middle')
    g.text(X(15.0), Y(43), '29-1/2" × 79"', size=12.5, fill=C['muted'], anchor='middle')
    g.text(X(15.0), Y(98), '38-1/2" drywall', size=12.5, fill=C['muted'], anchor='middle')

    g.rect(X(29.75), Y(9.5), 14.5 * s, 9.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=1.2)
    g.text(X(36.0), Y(58), '14-1/2" pier', size=12.5, weight=700, fill=C['primary'], anchor='middle', rot=-90, halo=True)
    g.text(X(40.5), Y(58), 'Base only', size=12.5, fill=C['muted'], anchor='middle', rot=-90, halo=True)

    g.rect(X(44.25), Y(69.875), 28.0 * s, 69.875 * s, fill='#e3e7e9', stroke=C['fg'], sw=1.5)
    g.text(X(58.25), Y(46), '28" Haier Fridge', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(58.25), Y(40), 'QJS15HYRFS', size=12.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X(58.25), Y(34), '69-7/8" tall', size=12.5, fill=C['muted'], anchor='middle', halo=True)
    g.rect(X(48.25 - 1.375), Y(12.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.3, dash='3 2')
    g.text(X(52.0), Y(12.0) + 4, 'REF-1 at 12"', size=12.5, fill=C['primary'], halo=True)

    g.rect(X(98.75), Y(121.5), 14.5 * s, 68.5 * s, fill=f'url(#{g.fid}-hold)', stroke=C['crimson'], sw=1.6, dash='5 3')

    g.rect(X(72.25), Y(36.0), 18.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(90.25), Y(36.0), 36.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(72.25), Y(40.0), 54.0 * s, 4.0 * s, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    g.text(X(81.25), Y(20), '18"', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(81.25), Y(20) + 16, 'Drawers', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(108.25), Y(20), '36" Corner Base', size=12.5, weight=700, anchor='middle', halo=True)

    for ex, elbl in ((81.25, 'E2'), (116.25, 'E1')):
        g.rect(X(ex - 2.25), Y(42.0 + 1.375), 4.5 * s, 2.75 * s, fill='#f7f3e8', stroke=C['fg'], sw=1.5, rx=2)
        g.text(X(ex), Y(46.8), f'{elbl} @ 42"', size=12.5, weight=700, anchor='middle', halo=True)

    g.rect(X(72.25), Y(94.0), 30.0 * s, 40.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.5, op=0.85)
    g.rect(X(102.25), Y(94.0), 24.0 * s, 40.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.5, op=0.85)
    g.rect(X(72.25), Y(97.0), 54.0 * s, 3.0 * s, fill='#9bb2b5', stroke=C['cab'], sw=1.5)
    g.text(X(86.0), Y(76), '30" Upper', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(119.75), Y(82), '24"', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(119.75), Y(82) + 16, 'Corner', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(119.75), Y(82) + 32, 'Upper', size=12.5, weight=700, anchor='middle', halo=True)
    g.text(X(97.5), Y(112), 'Subpanel red zone (hatched)', size=12.5, weight=700, fill=C['crimson'], anchor='end', halo=True)
    g.text(X(97.5), Y(112) + 16, '20-1/2" drywall above uppers', size=12.5, fill=C['crimson'], anchor='end', halo=True)

    g.hdim(X(0), X(0.25), Y(0) + 24, '', size=12.5)
    g.hdim(X(0.25), X(29.75), Y(0) + 24, '29-1/2" opening', size=12.5)
    g.text(X(0) + 2, Y(0) + 44, '+ 1/4" NE stub', size=12.5, fill=C['muted'])
    g.hdim(X(29.75), X(44.25), Y(0) + 24, '14-1/2"', size=12.5)
    g.hdim(X(44.25), X(72.25), Y(0) + 24, '28" Fridge', size=12.5)
    g.hdim(X(72.25), X(126.25), Y(0) + 24, '54" East Cabinets', size=12.5)
    g.hdim(X(0), X(126.25), Y(0) + 52, '126-1/4" East Wall (SE Tape 0" right; field check 125")', size=12.5)

    xr = X(L) + 6
    for aff, lbl in ((121.5, '121-1/2"'), (117.5, '117-1/2"'), (97.0, '97"'), (54.0, '54" upper'), (53.0, '53" panel'), (40.0, '40"'), (36.0, '36"'), (0.0, '0"')):
        g.line(X(L), Y(aff), xr, Y(aff), stroke=C['crimson'] if aff == 53.0 else C['fg'], sw=1.0)
        if aff == 117.5:
            yy = Y(aff) + 10
        elif aff == 54.0:
            yy = Y(aff) - 3
        elif aff == 53.0:
            yy = Y(aff) + 11
        else:
            yy = Y(aff) + 4
        g.text(xr + 3, yy, lbl, size=12.0, fill=C['crimson'] if aff == 53.0 else C['fg'], weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_joinery_details() -> str:
    w, h = 980, 610
    g = Svg(w, h, 'svg-kw08-details', 'Enlarged joinery and electrical coordination details KD-1 through KD-4')
    g.line(490, 12, 490, 598, stroke=C['border'], sw=1.2)
    g.line(12, 305, 968, 305, stroke=C['border'], sw=1.2)

    # KD-1 (Top Left, max x <= 474)
    g.text(18, 25, 'Detail 1 (KD-1)  Northwest Corner Plan: W2-N on North Drywall', size=13.0, weight=700, fill=C['lock'])
    g.text(18, 42, 'Top-down slice at 39-1/2" AFF (W1 height proposed; no right stone cut)', size=12.5, fill=C['muted'])
    ox, oy = 46, 94
    s = 6.2
    g.text(ox, oy - 28, 'North 1/2" drywall (cut W2-N box here)', size=12.5, weight=700, fill=C['lock'])
    g.rect(ox - 16, oy - 20, 194, 14, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(ox, oy - 6, 178, 6, fill='#eceee9', stroke=C['fg'], sw=1.2)
    g.rect(ox - 0.5 * s - 16, oy - 20, 16, 162, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(ox - 0.5 * s, oy, 0.5 * s, 142, fill='#d5d8d6', stroke=C['fg'], sw=1.1)
    g.rect(ox, oy, 0.875 * s, 142, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    g.line(ox + 3.5 * s, oy, ox + 3.5 * s, oy + 142, stroke=C['stone'], sw=1.2, dash='5 3')
    g.rect(ox + 0.875 * s, oy, 24.125 * s, 18.0 * s, fill='#faf9f5', stroke=C['cab'], sw=1.3)
    g.rect(ox + 0.875 * s, oy + 18.0 * s, 25.0 * s, 32, fill='#dfe4e6', stroke=C['fg'], sw=1.3)
    g.text(ox + 82, oy + 18.0 * s + 14, '30" Viking range edge', size=11.5, weight=700, anchor='middle')
    g.text(ox + 82, oy + 18.0 * s + 27, '(18" base + 1/4" wall gap)', size=11.0, fill=C['muted'], anchor='middle')

    bx = ox - 0.5 * s + 5.75 * s
    g.rect(bx - 2.25 * s, oy - 18, 4.5 * s, 12, fill='#ffffff', stroke=C['lock'], sw=1.6)
    g.rect(bx - 2.25 * s, oy, 4.5 * s, 3.5, fill='#f7f3e8', stroke=C['lock'], sw=2.0)
    g.hdim(ox - 0.5 * s, bx, oy + 30, '', size=12.0, color=C['lock'])
    g.text(bx + 6, oy + 44, '5-3/4" east of studs', size=11.5, weight=700, fill=C['lock'], halo=True)
    g.hdim(bx, ox - 0.5 * s + 25.5 * s, oy + 30, '19-3/4" to nose', size=12.0, color=C['primary'])
    g.hdim(ox + 0.875 * s, bx, oy + 55, '', size=12.0, color=C['stone'])
    g.text(bx + 6, oy + 61, '4-3/8" from stone', size=11.5, weight=700, fill=C['stone'], halo=True)
    g.text(ox + 80, oy + 85, 'Range-right 18" base', size=11.5, fill=C['muted'], anchor='middle')
    g.text(ox + 80, oy + 99, 'counter (25-1/2" deep)', size=11.2, fill=C['muted'], anchor='middle')
    rx_txt = ox + 212
    g.text(rx_txt, oy + 2, 'W2-N center (east of', size=12.0, weight=700)
    g.text(rx_txt, oy + 18, 'bare west studs):', size=12.0, weight=700)
    g.text(rx_txt, oy + 36, '5-3/4" (5-1/2" to 6-1/2")', size=12.0, fill=C['lock'])
    g.text(rx_txt, oy + 54, 'East of stone face:', size=12.0)
    g.text(rx_txt, oy + 70, '4-1/8" to 5-1/8"', size=12.0)
    g.text(rx_txt, oy + 88, 'Reach to counter end:', size=12.0)
    g.text(rx_txt, oy + 104, '23-1/2" or less', size=12.0)
    g.text(rx_txt, oy + 122, 'Box on new 2× blocking,', size=12.0)
    g.text(rx_txt, oy + 138, 'not on the corner post', size=12.0)
    g.text(18, oy + 174, 'From bare studs: 1/2" backer, 7/8" stone and bed,', size=12.0, fill=C['muted'])
    g.text(18, oy + 191, '4-3/8" to W2-N and 19-3/4" to nose: 25-1/2" in all.', size=12.0, fill=C['muted'])

    # KD-2 (Top Right, x from 506 to <= 964)
    g.text(506, 25, 'Detail 2 (KD-2)  4" MDF Crown 45° Returns at 8-5/8" Shroud', size=13.0, weight=700, fill=C['crown'])
    g.text(506, 42, 'Plan at 121-1/2" new ceiling drywall (1/2" service gap)', size=12.5, fill=C['muted'])
    hx, hy = 520, 88
    g.rect(hx, hy, 412, 18, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(hx, hy + 18, 412, 7, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.1)
    sw_px, sd_px = 86.0, 74.0
    sx0 = hx + 206 - sw_px / 2
    g.rect(sx0, hy + 25, sw_px, sd_px, fill='#dfe5e8', stroke=C['fg'], sw=1.8)
    g.text(hx + 206, hy + 52, '8-5/8" wide', size=12.0, weight=700, anchor='middle')
    g.text(hx + 206, hy + 68, 'by 7-1/2" deep', size=11.5, anchor='middle')
    g.text(hx + 206, hy + 84, 'Shroud', size=12.0, fill=C['muted'], anchor='middle')
    cp = 31.0
    lx1 = sx0 - 6.0
    rx0 = sx0 + sw_px + 6.0
    g.poly([(hx, hy + 25), (lx1, hy + 25), (lx1 - cp, hy + 25 + cp), (hx, hy + 25 + cp)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.poly([(lx1, hy + 25), (lx1, hy + 25 + cp), (lx1 - cp, hy + 25 + cp)],
           fill='#ffffff', stroke=C['crown'], sw=1.5)
    g.poly([(rx0, hy + 25), (hx + 412, hy + 25), (hx + 412, hy + 25 + cp), (rx0 + cp, hy + 25 + cp)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.poly([(rx0, hy + 25), (rx0 + cp, hy + 25 + cp), (rx0, hy + 25 + cp)],
           fill='#ffffff', stroke=C['crown'], sw=1.5)
    g.text(hx + 66, hy + 45, 'C-6L (28-5/16")', size=12.5, weight=700, fill=C['crown'], anchor='middle')
    g.text(hx + 346, hy + 45, 'C-6R (28-5/16")', size=12.5, weight=700, fill=C['crown'], anchor='middle')
    g.text(508, 226, '• Leave 1/2" gap each side so shroud slides off.', size=12.5)
    g.text(508, 246, '• Seal MDF returns and back bevels: 2 coats shellac.', size=12.5, weight=700, fill=C['open'])
    g.text(508, 264, '  Pre-drill within 1-1/2" of the return tips.', size=12.5)
    g.text(508, 284, '• Cloé tile runs up to 117-1/2" behind shroud; confirm top 4" in gap.', size=12.0)

    # KD-3 (Bottom Left, max x <= 474)
    g.text(18, 328, 'Detail 3 (KD-3)  Wainscot Cap Butt at 25-1/2" Counter Nose', size=13.0, weight=700, fill=C['primary'])
    g.text(18, 345, '1×2 flat cap meets installed stone counter dead-level', size=12.5, fill=C['muted'])
    kx, ky = 42, 384
    g.rect(kx, ky + 16, 146, 126, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(kx, ky, 160, 16, fill=C['stonefill'], stroke=C['fg'], sw=1.6)
    g.text(kx + 76, ky + 66, 'Range-right 18" base', size=12.0, weight=700, anchor='middle')
    g.text(kx + 76, ky + 84, 'Counter top: 36" AFF', size=12.0, anchor='middle')
    wx0 = kx + 163
    g.rect(wx0, ky, 214, 10, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(wx0, ky + 10, 214, 42, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(wx0, ky + 52, 32, 90, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.text(wx0 + 110, ky + 35, '1×4 Rail (31-3/4"–35-1/4")', size=12.5, weight=700, fill=C['primary'], anchor='middle')
    g.text(wx0 + 122, ky + 96, 'North bay 1 drywall', size=12.5, fill=C['muted'], anchor='middle')
    g.line(kx, ky, wx0 + 220, ky, stroke=C['crimson'], sw=1.2, dash='6 3')
    g.text(wx0 + 105, ky - 8, 'Continuous 36" AFF laser line', size=12.5, weight=700, fill=C['crimson'], anchor='middle')
    g.text(18, 550, '• Set laser to installed countertop (36" target).', size=12.5)
    g.text(18, 570, '• 1/8" flexible caulk joint at stone counter lip.', size=12.5)
    g.text(18, 590, '• Step outside corner (115-1/2" west of east wall): 45° return.', size=12.5)

    # KD-4 (Bottom Right, x from 506 to <= 964)
    g.text(506, 328, 'Detail 4 (KD-4)  Kitchen 36" vs. Hallway 41" Casing Break', size=13.0, weight=700, fill=C['primary'])
    g.text(506, 345, 'Plan at northeast corner (schematic, not to scale)', size=12.5, fill=C['muted'])
    # Plan view (looking down) at the NE corner: North wall runs left to right; the East wall turns down;
    # the hall opening is in the East wall. Schematic, not to scale.
    tx, ty = 540, 388
    g.rect(tx, ty, 300, 14, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(tx + 286, ty, 14, 150, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(tx, ty + 14, 282, 6, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.text(tx + 140, ty + 38, 'Kitchen North wall: wainscot (cap at countertop)', size=12.5, fill=C['primary'], anchor='middle')
    g.text(tx + 272, ty + 58, 'stops at northeast inside corner', size=12.5, fill=C['primary'], anchor='end')
    g.rect(tx + 280, ty + 70, 26, 62, fill='#ffffff', stroke=C['fg'], sw=1.4)
    g.rect(tx + 280, ty + 64, 26, 6, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
    g.rect(tx + 280, ty + 132, 26, 6, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
    g.text(tx + 270, ty + 104, 'Hall opening', size=12.5, weight=700, anchor='end')
    g.text(tx + 270, ty + 120, '(East wall; casing)', size=12.5, fill=C['muted'], anchor='end')
    g.text(tx + 316, ty + 104, 'Hallway:', size=12.5, weight=700, fill=C['lock'])
    g.text(tx + 316, ty + 120, '41" rail', size=12.5, fill=C['lock'])
    g.text(508, 546, '• Kitchen wainscot stops at northeast inside corner.', size=12.5)
    g.text(508, 564, '• Hallway 41" rail returns 1/4" off Hall casing.', size=12.5)
    g.text(508, 582, '• Kitchen 4" MDF crown stays inside Kitchen.', size=12.5)
    g.text(508, 600, '• Cap stands 1-1/2" proud: self-return at thinner casing.', size=12.5)
    return g.render()


def svg_electrical_clearances() -> str:
    w, h = 480, 582
    g = Svg(w, h, 'svg-kw09-elec', 'Kitchen horizontal electrical plate clearances against stone, tile and wainscot')
    g.text(14, 15, 'Clearance diagrams (schematic, not to scale)', size=12.0, italic=True, fill=C['muted'])

    zones = [
        (36, '1. West W1 (Proposed) & North W2-N (39-1/2" AFF)',
         '36" counter · West stone ledge ON HOLD · screwless plate',
         [('36" Counter top', 0, 18, C['stonefill']), ('39-1/2" Horizontal GFCI', 32, 26, '#f7f3e8'),
          ('West Stone Ledge (ON HOLD)', 52, 14, '#d6cfc2')],
         '2-1/8" above counter · ledge ON HOLD'),
        (174, '2. East E1/E2 & South S1/S2 (42" AFF)',
         '40" stone upstand (4" tall) · screwless plate',
         [('36"–40" Stone Upstand', 0, 26, C['stonefill']),
          ('42" Horizontal GFCI', 34, 26, '#f7f3e8')],
         '5/8" clear painted reveal above 40" upstand'),
        (312, '3. North SW-ENTRY Dimmers (48" AFF)',
         '6" west of northeast corner · Circuit 8 plain dimmers',
         [('35-1/4"–36" 1×2 Cap', 0, 12, C['crownfill']),
          ('48" 2-Gang Dimmer Plate', 44, 34, C['opensoft'])],
         '9-3/4" clear drywall above 36" cap'),
        (450, '4. Required Low Outlets, Proposed Spots (13-1/2" AFF)',
         'N-LOW & W-NOOK centered in drywall bays between battens',
         [('0"–9-1/2" Baseboard', 0, 22, C['retfill']),
          ('13-1/2" Horizontal GFCI (proposed)', 38, 26, '#ffffff')],
         '2-5/8" above base · 10"+ off battens'),
    ]
    for y0, title, sub, bars, foot in zones:
        g.rect(10, y0 - 10, 460, 122, fill='#fafbfa', stroke=C['border'], sw=1.1, rx=5)
        g.text(22, y0 + 8, title, size=13.0, weight=700, fill=C['primary'])
        g.text(22, y0 + 25, sub, size=12.5, fill=C['muted'])
        bx = 24
        for _blbl, dy, bh, bfill in bars:
            yy = y0 + 94 - dy - bh * 0.65
            g.rect(bx, yy, 108, max(10, bh * 0.62), fill=bfill, stroke=C['fg'], sw=1.2, rx=1.5)
        g.text(146, y0 + 54, bars[1][0], size=12.5, weight=700)
        g.text(146, y0 + 73, bars[0][0], size=12.5, fill=C['muted'])
        g.text(146, y0 + 95, foot, size=12.5, weight=700, fill=C['lock'])
    return g.render()


def svg_stick_packing() -> str:
    w, h = 980, 344
    g = Svg(w, h, 'svg-kw10-sticks', 'Kerf-aware stick packing maps for Kitchen 4 in. MDF crown and 36 in. pine wainscot')

    g.text(14, 22, 'A. 4" Primed MDF Ceiling Crown — 4 × 16-ft sticks, each wall in one piece', size=13.0, weight=700, fill=C['crown'])
    s16 = 2.0
    ox1 = 76
    crown_sticks = [
        ('Stick 1', [(148.0, 'C-3 South 148"'), (37.0, 'C-5 Step 37"')], '6-1/4" rem.'),
        ('Stick 2', [(128.0, 'C-2 East 128"'), (62.0, 'C-4 Nook 62"')], '1-1/4" rem.'),
        ('Stick 3', [(118.0, 'C-1 North 118"'), (37.0, 'C-6L 37"'), (34.0, 'C-6R 34"')], '2-1/4" rem.; cut the 2 hood return tips from Stick 4'),
        ('Stick 4', [], '191-1/2" spare, covers a recut (or 6 × 12-ft, 1 South scarf)'),
    ]
    for i, (sname, cuts, rem_txt) in enumerate(crown_sticks):
        yy = 38 + i * 33
        g.text(14, yy + 15, sname, size=12.5, weight=700)
        g.rect(ox1, yy, 192 * s16, 21, fill='#f1f3f2', stroke=C['border'], sw=1.1)
        cur = 0.0
        for clen, clbl in cuts:
            g.rect(ox1 + cur * s16, yy, clen * s16 - 1.5, 21, fill=C['crownfill'], stroke=C['crown'], sw=1.3)
            fs_c = 11.2 if clen < 45 else 12.5
            g.text(ox1 + (cur + clen / 2) * s16, yy + 15, clbl, size=fs_c, weight=700, fill=C['crown'], anchor='middle')
            cur += clen + 0.125
        if not cuts:
            g.text(ox1 + 96 * s16, yy + 15, rem_txt, size=12.5, fill=C['muted'], italic=True, anchor='middle')
        else:
            g.text(ox1 + 192 * s16 + 10, yy + 15, rem_txt, size=12.5, fill=C['muted'])

    g.text(14, 192, 'B. 36" Solid-Pine Board-and-Batten (Recommended Stack) — order 12 × 8-ft sticks (rip only base & 1 corner batten)', size=13.0, weight=700, fill=C['primary'])
    s8 = 1.95
    st4 = [(22.25, ''), (22.25, ''), (22.25, ''), (22.25, '')]
    pine_rows = [
        ('1×3 Battens', [st4, st4], '', 'Each: 4 × 22-1/4" (8 battens). Stick 3: spare'),
        ('1×4 Top Rail', [[(89.875, 'North 89-7/8"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')]], '', 'Stick 3: corner batten 22-1/4", rip to 3-1/4"'),
        ('1×2 Flat Cap', [[(89.875, 'North 89-7/8"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')]], '', 'Stick 3: spare'),
        ('1×12 Base (new)', [[(89.875, 'North, fit to 18" base')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')]], '', 'Rip to 9-1/2". Stick 3: fridge pier 15"'),
    ]
    for i, (rname, sticks, inner, note_txt) in enumerate(pine_rows):
        yy = 208 + i * 33
        g.text(14, yy + 15, rname, size=12.5, weight=700)
        for k, cuts in enumerate(sticks):
            bx = 198 + k * (96 * s8 + 16)
            g.rect(bx, yy, 96 * s8, 21, fill='#f1f3f2', stroke=C['border'], sw=1.1)
            cur = 0.0
            for clen, clbl in cuts:
                fillc = C['retfill'] if 'Base' in rname else C['newfill']
                strkc = C['ret'] if 'Base' in rname else C['primary']
                g.rect(bx + cur * s8, yy, clen * s8 - 1.5, 21, fill=fillc, stroke=strkc, sw=1.3)
                if clbl:
                    g.text(bx + (cur + clen / 2) * s8, yy + 15, clbl, size=12.5, weight=700, fill=strkc, anchor='middle')
                cur += clen + 0.125
            if inner:
                g.text(bx + 48 * s8, yy + 15, inner, size=12.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
        g.text(198 + 2 * (96 * s8 + 16) + 4, yy + 15, note_txt, size=12.5, fill=C['fg'])
    return g.render()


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
  grid-template-columns: 604px 1fr;
  gap: 10px;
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
  grid-template-columns: 124px 1fr 246px 176px 76px;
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


def build_sheets() -> str:
    # Keep title <= 44 chars and hold <= 33 chars so .tb never truncates!
    sheets_meta = [
        ('KW-00', 'Cover: Kitchen trim locks, open items & index',
         'Group 5 Kitchen wainscot & crown + Groups 1 to 4 index',
         'Pre-drywall crown blocking check', 'Overview and index', None, ['kitchen']),
        ('KW-01', 'Whole-unit 5-group wainscot & crown map',
         'All five independent Unit 4 trim groups on one floor plan',
         'Keep rooms independent on site', 'Equal X and Y scale', None,
         ['kitchen', 'dining', 'living', 'hallway', 'bedroom', 'bathroom']),
        ('KW-02', 'Kitchen floor & 4 in. ceiling crown plan',
         'Southeast (0 in., 0 in.) origin · 3 wainscot runs · 6 crown runs',
         'New 1/2 in. ceiling drywall', 'Equal X and Y scale', None, ['kitchen']),
        ('KW-03', 'Vertical stacks: 36 in. wainscot & 4 in. crown',
         'Pine board and batten + MDF crown on new ceiling drywall',
         'Confirm floor buildup before cuts', 'Sections 2 and 3 enlarged', None, ['kitchen']),
        ('KW-04', 'North wall: wainscot & drywall outlet W2-N',
         'Facing North · Left: West corner, Right: East hall corner',
         'W2-N 5-3/4 in. east of bare studs', '1/2 in. per 1 ft at 100% print', 'KN', ['kitchen']),
        ('KW-05', 'Step return (31-1/2") & West nook (59-3/4")',
         'Facing North on Step · Facing West on Nook · Equal scale',
         'Tape southwest door casing edge', '1/2 in. per 1 ft at 100% print', 'KW_NOOK', ['kitchen']),
        ('KW-06', 'West range wall: crown, tile & stone ledge (ON HOLD)',
         'Facing West · Left: South step, Right: North corner',
         'Stone ledge ON HOLD, pending owner', 'Equal X and Y scale', 'KW_RNG', ['kitchen']),
        ('KW-07', 'East wall (126-1/4") & South crown checks',
         'Facing East · Left: North corner, Right: Southeast 0 in.',
         'Subpanel zone 13–27-1/2 in. north', '1/2 in. per 1 ft at 100% print', 'KE', ['kitchen']),
        ('KW-08', 'Details 1 to 4: corner, hood, counter & hall',
         'Northwest drywall GFCI, hood returns, counter nose & hall break',
         'Shellac-seal cut MDF over range', 'Shop details: sizes as written', None, ['kitchen']),
        ('KW-09', 'Electrical device clearances & trim schedule',
         'Horizontal plates vs. stone ledge, 4 in. upstand & battens',
         'Electrician sets boxes; trim avoids them', 'Schedule: sizes as written', None, ['kitchen']),
        ('KW-10', 'Kitchen stick maps, fasteners & work order',
         '16-ft MDF crown + 8-ft pine wainscot + pre-drywall step',
         'Mechanical fasteners only', 'Cut bars by stick', None, ['kitchen']),
        ('KW-11', 'Whole-unit 5-group rollup & field checklist',
         'Groups 1 to 5 stick totals (Lowe’s #3095 items)',
         'Fill ____ tape blanks first', 'Takeoff: sizes as written', None,
         ['kitchen', 'dining', 'living', 'hallway', 'bedroom', 'bathroom']),
    ]
    total_pg = len(sheets_meta)

    idx_rows = ''.join(
        f'<tr><td><strong>{sid}</strong></td><td>{esc(t)}</td><td class="num">{i + 1}</td></tr>'
        for i, (sid, t, *_rest) in enumerate(sheets_meta)
    )

    bodies: list[str] = []

    # --- SHEET 1: KW-00 COVER ---
    bodies.append(
        '<div class="grid-2">'
        '<div class="col">'
        '<h1>Kitchen Wainscot, 4" MDF Crown &amp; Whole-Unit Trim Plan</h1>'
        '<p>Staged English Builder Plan for <strong>Group 5 (Kitchen board-and-batten wainscot &amp; 4" MDF ceiling crown)</strong>, with the whole-unit trim groups on KW-01 and KW-11.</p>'
        '<div class="box lock"><div class="box-t">Locked Decisions &amp; Recommended Wainscot Stack</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>Wainscot Top Meets Finished Countertop:</strong> the wainscot cap top meets the installed countertop flush (36" AFF target; set it from the installed counter on site) across the North wall (89-7/8", with a 1/8" caulk joint at the counter), Step return (31-1/2") and West Nook (59-3/4"). East 14-1/2" fridge pier gets the 9-1/2" base only.</div>'
        f'<div class="note">{badge("rec", "RECOMMENDED")} <strong>Board-and-Batten Makeup:</strong> new 9-1/2" base (ripped from 1×12 pine) + 22-1/4" vertical 1×3 pine battens + 3-1/2" (1×4) top rail + 3/4" × 1-1/2" (1×2) flat cap (KW-03).</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>West Nook, 2 Equal Bays:</strong> two 25-3/4" bays with one center batten and a 3-1/4" corner batten at the step corner (KW-05).</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>All Kitchen Trim Is New:</strong> Kitchen walls and ceiling were fully demoed, so there is no existing moulding to keep. Base, battens, rail, cap and crown are all new.</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>New 1/2" Ceiling Drywall + 4" MDF Crown:</strong> add 2×4 crown blocking between parallel joists before hanging ceiling drywall. Wrap 4" primed MDF crown (117-1/2" to 121-1/2" AFF) with 45° self-returns 1/2" off the 8-5/8" hood shroud.</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>Cloé Tile, Range Backer &amp; Counter Outlets:</strong> Bedrosians Cloé Crème 2-1/2" × 8" tile on the West range wall; 1/2" cement backer runs from the floor up behind the 30" Viking range (+ a few inches each side; drywall stays behind base cabinets; low 1" island trim stands); all six counter GFCIs horizontal; East and South GFCIs at 42" AFF; right range-side GFCI (W2-N) in North 1/2" drywall.</div>'
        '</div>'
        '</div>'
        '<div class="col">'
        '<div class="box open"><div class="box-t">Proposals, Open Items &amp; Active Holds</div>'
        f'<div class="note">{badge("hold", "ON HOLD")} <strong>West Range Stone Ledge (Pending Owner):</strong> the West range wall stone ledge (height, depth, layout, 2×6 ledge blocking, and cleats) is <strong>ON HOLD, pending the owner</strong> (KW-06; west range wall plan, draft pull request 73). Box W1 at 39-1/2" AFF is proposed.</div>'
        f'<div class="note">{badge("hold", "HOLD")} <strong>Pre-Close-In &amp; Subpanel Strip:</strong> add ceiling crown blocking and record open-wall tape checks before drywall (KW-10 Step 1). Over East 13" to 27-1/2" north of the southeast corner (Dining Subpanel strip), nail East crown C-2 upward into ceiling blocking only.</div>'
        f'<div class="note">{badge("prop", "OPEN")} <strong>Field &amp; Owner Items:</strong> confirm finished floor buildup (about 3/4") and finished ceiling height (121-1/2" AFF); Living and Dining frame profile (picked at store); range-wall left tile edge; exact heatproof stone; whether KW-01 and KW-11 stay in this set or move to their own plan.</div>'
        '<div class="note"><strong>Key.</strong> AFF: above the finished floor. Crown runs: C-1 North, C-2 East, C-3 South, C-4 West nook, C-5 Step, C-6L and C-6R on the range wall left and right of the hood. W1 and W2-N: West and North counter GFCIs. E1, E2 and S1, S2: East and South counter GFCIs. N-LOW and W-NOOK: required low wall outlets (proposed positions). SW-ENTRY: entry 2-gang dimmers. HD-1: hood hardwire box. RG: range outlet in right 18" base. REF-1: fridge outlet.</div>'
        '</div>'
        '<h2>Sheets in This Builder Plan Set</h2>'
        f'<table><thead><tr><th style="width:14%">Sheet</th><th>Title</th><th class="num" style="width:10%">Pg</th></tr></thead><tbody>{idx_rows}</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 2: KW-01 WHOLE-UNIT 5-GROUP MAP ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_whole_unit_5groups()}</div>'
        '<div class="caption"><strong>Unit 4 Five-Group Trim Key Plan.</strong> Each room group keeps its own governed datum and profile so trades build one room at a time without doorway height clashes.</div>'
        '<div class="box" style="margin-top:6px"><div class="box-t">Doorway Casing Sightline Separation Rule (Detail 4 on KW-08)</div>'
        '<p>Door casings form clean architectural breaks: Hallway’s 41" gallery chair rail self-returns 1/4" off the Hallway casing, while Kitchen’s 36" board-and-batten wainscot stops at the northeast inside corner and Kitchen’s 4" MDF crown stays inside the Kitchen ceiling.</p>'
        '</div></div>'
        '<div class="col">'
        '<h2>Whole-Unit Five-Group Architecture</h2>'
        f'<div class="note">{badge("prop", "OPEN")} <strong>Owner choice:</strong> this sheet and KW-11 may stay in the kitchen set or move to a plan of their own.</div>'
        '<table><thead><tr><th style="width:28%">Group</th><th>Governing Trim &amp; Crown Spec</th></tr></thead><tbody>'
        '<tr><td><strong>G1: Living &amp; Dining</strong></td>'
        '<td>Frame profile <strong>OPEN</strong> (owner choice at store); 2 tiers, no chair rail; retained 9-1/2" base to confirmed <strong>104" upper rail</strong>; white color-drench; 6 horizontal outlets (circuits 11 &amp; 12).</td></tr>'
        '<tr><td><strong>G2: Bedroom</strong></td>'
        '<td>Frame profile <strong>OPEN</strong> (store pick; 1-1/4" planned); 2-tier frames on North &amp; South walls + <strong>2" chair rail (35" to 37" AFF)</strong>; retained 9-1/2" base and 104" upper rail; dark color-drench; 3 horizontal outlets (circuit 11).</td></tr>'
        '<tr><td><strong>G3: Hallway</strong></td>'
        '<td>Frame profile <strong>OPEN</strong>; retained 9-1/2" base + <strong>5 lower 21" frames</strong> (13-1/2" to 34-1/2" AFF; North wall: middle pier only) + 2-1/2" gallery rail at <strong>38-1/2" to 41" AFF</strong>; 104" upper rail stays; white color-drench; 1 horizontal outlet (circuit 12).</td></tr>'
        '<tr><td><strong>G4: Bathroom</strong></td>'
        '<td>Purchased <strong>43" AFF solid-pine</strong> stack: 1/8" shim + 1×8 base + 29-3/8" 1×3 stiles + 1×6 rail + 1×2 cap under 43" West sill + panel bead; under-cap moulding <strong>OPEN</strong> (decided at install); 3/4" sink spacer.</td></tr>'
        '<tr><td><strong>G5: Kitchen</strong> (<em>this plan</em>)</td>'
        '<td><strong>Pine board-and-batten wainscot, top at finished countertop height</strong> (36" target; recommended makeup: new 9-1/2" base + 22-1/4" 1×3 battens + 1×4 rail + 1×2 cap) on 3 walls + <strong>4" primed MDF crown</strong> on new 1/2" ceiling drywall; W2-N on North drywall.</td></tr>'
        '</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 3: KW-02 KITCHEN FLOOR & REFLECTED CEILING PLAN ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_kitchen_key_and_rcp()}</div></div>'
        '<div class="col">'
        '<h2>Kitchen Wainscot (3 Runs) &amp; MDF Crown (6 Runs)</h2>'
        '<table><thead><tr><th style="width:17%">Wall</th><th style="width:26%">Span</th><th>Wainscot &amp; Crown Scope</th></tr></thead><tbody>'
        '<tr><td><strong>North wall</strong></td><td>Wainscot: 89-7/8"<br>Crown C-1: 115-1/2"</td><td>3 bays from 25-1/2" counter (1/8" caulk joint) to northeast corner; W2-N in drywall 5-3/4" east of bare west studs; C-1 coped.</td></tr>'
        '<tr><td><strong>Step wall</strong></td><td>Wainscot: 31-1/2"<br>Crown C-5: 31-1/2"</td><td>1 bay; rail and cap end in a 45° mitered return at the range corner; C-5 wraps that outside corner onto C-6L.</td></tr>'
        '<tr><td><strong>West nook</strong></td><td>Wainscot: 59-3/4"<br>Crown C-4: 59-3/4"</td><td>2 equal bays; 3-1/4" corner batten at step; self-return cap if prouder than southwest door casing; C-4 coped.</td></tr>'
        '<tr><td><strong>West range</strong></td><td>No wainscot<br>C-6L/R: 2 × 28-5/16"</td><td>Stone ledge <strong>ON HOLD</strong> (pending owner, see KW-06) + Cloé tile + proposed W1 (9" north); C-6L and C-6R 45° self-returns 1/2" off hood shroud.</td></tr>'
        '<tr><td><strong>East wall</strong></td><td>Base: 14-1/2"<br>Crown C-2: 126-1/4"</td><td>Base only on fridge pier; nail C-2 into ceiling blocking only across 13" to 27-1/2" north of southeast corner.</td></tr>'
        '<tr><td><strong>South wall</strong></td><td>No wainscot<br>Crown C-3: 147"</td><td>Cabinets + rear door; C-3 clears 104-1/16" window head by 13-7/16".</td></tr>'
        '</tbody></table>'
        '<div class="box lock"><div class="box-t">Pre-Drywall Open-Ceiling Crown Prep</div>'
        '<p>Because the Kitchen ceiling was demoed to open joists and gets new 1/2" drywall:<br>'
        '• Add <strong>2×4 flat blocking</strong> flush with joist bottoms along walls parallel to joists (and over East 13" to 27-1/2" north of southeast corner) before hanging ceiling drywall.<br>'
        '• Add blocking at both hood return points on the range wall (24" to 42" north of step) whatever the joist direction.<br>• Sink pendant (91-1/2" west of east wall, 13" north of south wall, 5" canopy) clears crown projection by about 7".</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 4: KW-03 VERTICAL STACKS ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_vertical_stacks()}</div>'
        '<div class="grid-2" style="height:auto;margin-top:6px">'
        f'<div class="box lock" style="margin:0"><div class="box-t">{badge("lock", "LOCKED")} Top at Counter · {badge("rec", "RECOMMENDED")} Stack: 9-1/2" + 22-1/4" + 3-1/2" + 3/4" = 36"</div>'
        '<p>Standard surfaced 1×3 (2-1/2"), 1×4 (3-1/2"), and 1×2 (3/4" × 1-1/2") pine boards stack to <strong>36" AFF</strong>. Only two parts are ripped: the new base (1×12 to 9-1/2") and the nook corner batten (1×4 to 3-1/4"). Bays: smooth Level 5 drywall. If installed counter or base differs, cut batten length to counter height minus 3/4" cap minus 3-1/2" rail minus base height so the cap meets the counter flush.</p></div>'
        '<div class="box open" style="margin:0"><div class="box-t">New Ceiling Drywall + Primed MDF Crown Rules</div>'
        '<p>Hang and tape new 1/2" ceiling drywall first, then verify finished ceiling AFF before snapping the 4" crown baseline. Shellac-seal all cut MDF ends and back bevels (2 coats over the West range). Pre-drill within 1-1/2" of the short return tips.</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 5: KW-04 NORTH ENTRY WALL & W2-N DRYWALL OUTLET ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_north_wall()}</div></div>'
        '<div class="col">'
        '<h2>North Wall: Wainscot &amp; Drywall Outlet W2-N</h2>'
        '<div class="box lock"><div class="box-t">Wainscot Meets the Countertop</div>'
        '<p>Cap top meets the installed range-right 18" base counter flush (1/8" flexible caulk joint). W2-N sits in drywall above the counter; keep trim nails clear.</p>'
        '</div>'
        '<table><thead><tr><th>Item</th><th class="num">Position</th><th>Specification</th></tr></thead><tbody>'
        '<tr><td><strong>W2-N</strong></td><td class="num"><strong>5-3/4" east</strong><br>(5-1/2"–6-1/2" max)<br><strong>39-1/2" AFF</strong></td><td>Horizontal Biscuit GFCI in 1/2" drywall on new 2× blocking (not corner post), east of bare west studs; 4-1/8"–5-1/8" east of stone face. Counter reach: 23-1/2" or less.</td></tr>'
        '<tr><td><strong>Battens 1–4</strong></td><td class="num">25-5/8", 54-3/4",<br>83-7/8", 113" east</td><td>Four 1×3 (2-1/2" × 22-1/4") pine battens (west edges from NW). Rail and cap 89-7/8"; base fits to 18" cabinet side.</td></tr>'
        '<tr><td><strong>North bays 1–3</strong></td><td class="num">26-5/8" wide<br>9-1/2"–31-3/4"</td><td>Three clear bays; take any field measurement difference in middle bay 2.</td></tr>'
        '<tr><td><strong>N-LOW</strong></td><td class="num"><strong>70-9/16" east</strong><br><strong>13-1/2" AFF</strong></td><td><strong>Required outlet, proposed position</strong> (North bay 2 center): 20A horizontal GFCI on a kitchen circuit; electrician sets box and circuit.</td></tr>'
        '<tr><td><strong>SW-ENTRY</strong></td><td class="num">6" west of NE<br>48" AFF</td><td>2-gang box, 2 plain dimmers (circuit 8); 9-3/4" clear above cap.</td></tr>'
        '<tr><td><strong>Crown C-1</strong></td><td class="num">115-1/2" span<br>117-1/2"–121-1/2"</td><td>Unbroken 4" MDF stick over new ceiling drywall; coped ends.</td></tr>'
        '</tbody></table>'
        '<div class="box open"><div class="box-t">North Wall Field Tape Checks</div>'
        '<p>Tape total width (____ in.), counter depth (____ in.), and NW corner stud edge before cutting W2-N. Corner post face over 4-1/2" east of bare west studs: stop and ask.</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 6: KW-05 STEP RETURN & WEST NOOK ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_step_and_nook()}</div></div>'
        '<div class="col">'
        '<h2>Step Return (31-1/2") &amp; West Nook (59-3/4")</h2>'
        '<table><thead><tr><th>Element</th><th class="num">Size / Pos</th><th>Layout &amp; Fit Rule</th></tr></thead><tbody>'
        '<tr><td><strong>Step Bay</strong></td><td class="num">25-3/4" wide<br>22-1/4" tall</td><td>Nook wainscot runs through inside corner; step butts its 3/4" face (31-1/2" minus 3/4" minus two 2-1/2" battens leaves 25-3/4").</td></tr>'
        '<tr><td><strong>Step End</strong></td><td class="num">45° return</td><td>Rail and cap end in a 45° mitered return at the range outside corner, flush to the left 18" base side.</td></tr>'
        '<tr><td><strong>Crown C-5</strong></td><td class="num">31-1/2" + miter<br>117-1/2"–121-1/2"</td><td>Cope at inside nook corner; 45° outside miter onto West range crown C-6L.</td></tr>'
        '<tr><td><strong>Nook, 2 Bays</strong></td><td class="num">2 × 25-3/4" wide<br>22-1/4" tall</td><td>Battens from SW corner: 0"–2-1/2" north and center 28-1/4"–30-3/4" north. Self-return cap if prouder than SW door casing.</td></tr>'
        '<tr><td><strong>Corner Batten</strong></td><td class="num">3-1/4" wide<br>22-1/4" tall</td><td>Rip from 1×4; nook side tight in step corner, 56-1/2"–59-3/4" north of SW. Step batten butts its face so both show 2-1/2".</td></tr>'
        '<tr><td><strong>W-NOOK</strong></td><td class="num">44" north<br>13-1/2" AFF</td><td><strong>Required outlet, proposed position</strong> (north nook bay, clear of battens): 20A horizontal GFCI; electrician sets box and circuit.</td></tr>'
        '</tbody></table>'
        '<div class="box"><div class="box-t">Rear-Door Swing &amp; Former Chase Check</div>'
        '<p>Check 25-7/8" × 78-5/8" inward door leaf and knob against 1-1/2" cap (add hinge-pin stop if needed). Tape SW corner to hinge (____ in.) and former chase patch on Step wall (____ in.).</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 7: KW-06 WEST RANGE WALL ---
    bodies.append(
        '<div class="grid-elev-range">'
        f'<div class="col"><div class="svg-wrap">{svg_west_range_wall()}</div></div>'
        '<div class="col">'
        '<h2>West Range Wall (66-1/4") — Stone Ledge ON HOLD</h2>'
        '<div class="box hold"><div class="box-t">' + f'{badge("hold", "ON HOLD")} ' + 'Stone Ledge Plan — Pending Owner</div>'
        '<p class="small">The West range wall stone ledge (height, depth, layout, 2×6 ledge blocking, and steel cleats) is <strong>ON HOLD, pending the owner</strong>. Print and use no ledge height; hold ledge blocking, cleats, and stone cuts until the owner lifts this hold (west range wall plan: draft PR 73).</p></div>'
        '<div class="box lock"><div class="box-t">' + f'{badge("lock", "LOCKED")} ' + 'Floor-Up Range Backer &amp; 1" Island Trim</div>'
        '<p class="small">Behind the 30" range (+ a few in. each side), <strong>1/2" cement backer runs from the floor up</strong>; 1/2" drywall stays behind the 18" bases. Low <strong>1" island trim</strong> stands.</p></div>'
        '<table><thead><tr><th>Item</th><th class="num">Pos / AFF</th><th>Specification</th></tr></thead><tbody>'
        '<tr><td><strong>Appliances</strong></td><td class="num">18"+30"+18"<br>+1/4" gap</td><td class="small"><strong>Viking VGCC5304BSS</strong> 30" range (1" trim; manual F20543H on file) &amp; <strong>Zephyr ZSA-E30AS</strong> 30" hood (67" plan / 67"–68" target, VERIFY IN FIELD; manual on file).</td></tr>'
        '<tr><td><strong>Stone Ledge</strong><br>(ON HOLD)</td><td class="num">66-1/4" span<br><strong>ON HOLD</strong></td><td class="small"><strong>ON HOLD, pending owner</strong> (no ledge height set). Section parts: 3/4" riser + 1-1/4" × 3-1/2" rodded cap (2-3/4" lip, 3 cleats, 100% high-temp silicone; natural/sintered stone; slab, depth &amp; layout open).</td></tr>'
        '<tr><td><strong>W1 &amp; RG</strong></td><td class="num">W1: 9" north<br>39-1/2" (prop.)</td><td class="small">W1: horizontal Biscuit GFCI (~1-1/4" ring; right GFCI is W2-N on North drywall). RG: box in right 18" base (50"–64" north, 12"–20" AFF, circuit 6).</td></tr>'
        '<tr><td><strong>Tile &amp;<br>HD-1</strong></td><td class="num">To 117-1/2"<br>HD-1: 83"–86"</td><td class="small">Cloé Crème 2-1/2" × 8" up to 117-1/2" crown behind hood/shroud (confirm top 4" in gap); left edge Cloé Jolly or painted wood (OPEN). HD-1 in shroud (circuit 7); hood blocking 68"–86" &amp; 104"–121-1/2".</td></tr>'
        '<tr><td><strong>C-6L &amp;<br>C-6R</strong></td><td class="num">2 × 28-5/16"<br>117-1/2"–121-1/2"</td><td class="small">4" MDF crown; 45° self-returns 1/2" off 8-5/8" shroud; 2 coats shellac on cuts.</td></tr>'
        '</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 8: KW-07 EAST WALL & SOUTH CROWN ---
    bodies.append(
        '<div class="grid-elev-east">'
        f'<div class="col"><div class="svg-wrap">{svg_east_wall()}</div></div>'
        '<div class="col">'
        '<h2>East Wall (126-1/4") &amp; South Crown</h2>'
        '<div class="box hold"><div class="box-t">Red No-Screw Zone (East 13" to 27-1/2" north)</div>'
        '<p>Dining Subpanel tub sits 1/8" to 5/8" behind drywall (53" to 77" AFF) with steel-plated risers to 121-1/2" AFF. Across <strong>13" to 27-1/2" north of the southeast corner</strong>, nail East crown C-2 <strong>upward into ceiling blocking only</strong> (no lower wall nails).</p></div>'
        '<table><thead><tr><th>Zone</th><th class="num">Position</th><th>Trim, Appliance &amp; Crown Rule</th></tr></thead><tbody>'
        '<tr><td><strong>Fridge Pier</strong></td><td class="num">82"–96-1/2" north<br>14-1/2" wide</td><td><strong>9-1/2" baseboard only</strong> so refrigerator doors open past 90°.</td></tr>'
        '<tr><td><strong>Fridge &amp; REF-1</strong></td><td class="num">54"–82" north<br>REF-1: 12" AFF</td><td><strong>Haier QJS15HYRFS</strong> counter-depth (27-9/16" wide in 28" bay; manual in project manuals). Flush outlet REF-1 (~78" north, circuit 3).</td></tr>'
        '<tr><td><strong>E1 &amp; E2</strong></td><td class="num">~10" &amp; ~45" north<br><strong>42" AFF</strong></td><td>Horizontal Biscuit GFCIs (circuit 1), 2" above 40" upstand (5/8" clear painted reveal; below 53" Subpanel zone).</td></tr>'
        '<tr><td><strong>East Uppers</strong></td><td class="num">0"–54" north<br>54"–94" AFF</td><td>Upper boxes start at <strong>54" AFF</strong> (above 53" Subpanel line) + 3" cabinet crown (~97" AFF), leaving ~20-1/2" drywall under 117-1/2" crown C-2.</td></tr>'
        '<tr><td><strong>South Window</strong></td><td class="num">72-7/8"–106-11/16"<br>west · 104-1/16"</td><td>Window head at 104-1/16" AFF leaves <strong>13-7/16" clear drywall</strong> below 117-1/2" South crown C-3.</td></tr>'
        '<tr><td><strong>S1 &amp; S2</strong></td><td class="num">~30" &amp; ~55" west<br><strong>42" AFF</strong></td><td>Horizontal Biscuit GFCIs (circuit 2, cable A) above 40" upstand, below 54" walnut shelf.</td></tr>'
        '</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 9: KW-08 ENLARGED JOINERY DETAILS ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_joinery_details()}</div>'
        '<div class="caption"><strong>Enlarged Construction Details 1 to 4 (KD-1 to KD-4).</strong> Cope all inside 90° crown and baseboard corners; miter outside corners 45° at the range-step corner (115-1/2" west of east wall) and 8-5/8" hood shroud returns, sealing all cut MDF faces with shellac primer before nailing into new ceiling drywall and backing.</div>'
        '</div>'
    )

    # --- SHEET 10: KW-09 ELECTRICAL CLEARANCE SCHEDULE ---
    bodies.append(
        '<div class="grid-elec">'
        f'<div class="col"><div class="svg-wrap">{svg_electrical_clearances()}</div></div>'
        '<div class="col">'
        '<h2>Kitchen Trim-Adjacent Electrical Schedule</h2>'
        '<p>Boxes, cables and circuits are set by the electrician from the <strong>kitchen electrical plan</strong>. This sheet shows where trim meets them.</p>'
        '<table><thead><tr><th>Device</th><th>Location</th><th class="num">AFF</th><th>Substrate &amp; Trim Clearance</th></tr></thead><tbody>'
        '<tr><td><strong>W1</strong> (2, cable B)</td><td>West, 9" north of step</td><td class="num">39-1/2"<br>(prop.)</td><td><strong>Proposed (ledge ON HOLD):</strong> horizontal GFCI; West stone ledge is ON HOLD, pending owner; Biscuit plate (draft PR 73).</td></tr>'
        '<tr><td><strong>W2-N</strong> (2, cable B)</td><td><strong>North, 5-3/4" east of bare studs</strong> (5-1/2"–6-1/2"; 2× block)</td><td class="num"><strong>39-1/2"</strong></td><td><strong>In 1/2" drywall</strong> above range-right 18" base counter. Biscuit screwless plate.</td></tr>'
        '<tr><td><strong>E1, E2</strong> (circuit 1)</td><td>East, ~10" &amp; ~45" north of SE</td><td class="num">42"</td><td>1/2" drywall, <strong>5/8" clear painted reveal</strong> above 40" upstand (below 53" Subpanel zone).</td></tr>'
        '<tr><td><strong>S1, S2</strong> (2, cable A)</td><td>South, ~30" &amp; ~55" west of SE</td><td class="num">42"</td><td>5/8" reveal above 40" upstand, over covered South recess (top rain gap sealed; side vents open).</td></tr>'
        '<tr><td><strong>SW-ENTRY</strong> (8)</td><td>North, 6" west of NE corner</td><td class="num">48"</td><td>2-gang box, 2 plain dimmers; 9-3/4" clear above 36" cap.</td></tr>'
        '<tr><td><strong>N-LOW</strong></td><td>North, 70-9/16" east of NW</td><td class="num">13-1/2"</td><td><strong>Required outlet, proposed position:</strong> 20A horizontal GFCI in North bay 2; electrician sets box/circuit.</td></tr>'
        '<tr><td><strong>W-NOOK</strong></td><td>Nook, 44" north of SW</td><td class="num">13-1/2"</td><td><strong>Required outlet, proposed position:</strong> 20A horizontal GFCI in north nook bay; electrician sets box/circuit.</td></tr>'
        '</tbody></table>'
        '<div class="box hold"><div class="box-t">Cable Zones: Keep Trim Nails Clear</div>'
        '<p>Circuit 2 (cable B) runs from W1 around the NW corner to W2-N, and circuit 6 runs in the range wall. Both stay at least 1-1/4" behind stud faces, with 1/16" steel nail plates marking closer bores. Keep trim nails out of that band (routing on kitchen electrical plan).</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 11: KW-10 STICK PACKING, FASTENERS & ORDER OF WORK ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_stick_packing()}</div>'
        '<div class="grid-2" style="height:auto;margin-top:5px">'
        '<div class="col">'
        '<h2>Fastening &amp; Sealing (Mechanical Trim Fasteners)</h2>'
        '<table><thead><tr><th style="width:30%">Part</th><th>Fasteners &amp; Sealing</th></tr></thead><tbody>'
        '<tr><td><strong>Pre-Drywall Blocking</strong></td><td>2×4 flat blocks flush with joist bottoms along parallel walls, East 13"–27-1/2" north, and both hood returns; two 3" screws per end.</td></tr>'
        '<tr><td><strong>West Ledge &amp; Cleats (ON HOLD)</strong></td><td><strong>ON HOLD, pending owner:</strong> 2×6 blocking (~2" above outlet once hold is lifted): two 3" screws/stud. Three 1/4" steel cleats (2-1/2" tongue): #12 × 1-1/2" max screws. Backer: 1-1/4" screws (notch at cleat legs). Bed stone in <strong>100% high-temperature silicone</strong>.</td></tr>'
        '<tr><td><strong>4" MDF Crown</strong></td><td>15-ga 2-1/2" nails into joists, blocking and top plate, 16" on center (ceiling only over Subpanel). Pre-drill return tips; 2 coats shellac on cut MDF.</td></tr>'
        '<tr><td><strong>Base, Rail, Cap &amp; Battens</strong></td><td>Rail and base: two 15-ga 2-1/2" nails/stud. Cap: 18-ga 2" brads into rail every 8"–12" + 15-ga 2-1/2" at studs. Battens: 18-ga 2" brads + 23-ga pins (1-3/8" max), angled.</td></tr>'
        '</tbody></table>'
        '</div>'
        '<div class="col">'
        '<h2>Site Order of Work (8 Steps)</h2>'
        '<ol>'
        '<li>Open framing: electrician finishes rough-in per kitchen electrical plan (including required low outlets); add crown blocking (West ledge blocking/cleats ON HOLD, pending owner); record tape checks; clear close-in hold (South recess top gap sealed with side vents open, South shelf blocking, Subpanel side entry, SE cabinet tape check).</li>'
        '<li>Hang, tape, and prime new 1/2" ceiling and wall drywall (wainscot bays Level 5), plus West 1/2" cement backer above counter and from the floor up behind the 30" range (+ a few in. each side; drywall behind 18" bases); re-tape ceiling AFF.</li>'
        '<li>Set base cabinets and counters (West stone ledge ON HOLD, pending owner); tile range wall below crown.</li>'
        '<li>Pre-prime pine backs, ends and ripped base edge; shellac-seal cut MDF crown.</li>'
        '<li>Verify hood height &amp; shroud (KW-06); snap crown baseline from scrap at spring angle; hang crown (coped inside corners, 1/2"-clear hood returns); finish top tile course.</li>'
        '<li>After finished floor is down, fit new base: North (to 18" base), Step, Nook, pier.</li>'
        '<li>Laser installed counter; set cap flush to it; nail rail, cap, and battens.</li>'
        '<li>Fill, caulk (1/8" flexible joint at counter), HEPA-sand, and enamel paint.</li>'
        '</ol>'
        '</div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 12: KW-11 WHOLE-UNIT 5-GROUP ROLLUP & FIELD CHECKLIST ---
    bodies.append(
        '<div class="grid-2">'
        '<div class="col">'
        '<h2>Whole-Unit 5-Group Takeoff Rollup</h2>'
        f'<div class="note">{badge("prop", "OPEN")} <strong>Owner choice:</strong> this rollup and KW-01 may stay in the kitchen set or move to a plan of their own.</div>'
        '<p>Stick counts allow for saw kerf (95-1/2" usable per 8-ft stick, 1/8" kerf). Item numbers are SF Lowe’s #3095.</p>'
        '<table><thead><tr><th style="width:22%">Group &amp; Part</th><th style="width:30%">Profile / Item #</th><th class="num" style="width:26%">Net Length</th><th class="num" style="width:22%">Order</th></tr></thead><tbody>'
        '<tr><td><strong>G1: Living+Dining</strong></td><td>Frame profile <strong>OPEN</strong></td><td class="num">416 ft 6 in</td><td class="num"><strong>64 to 66 × 8-ft</strong>*</td></tr>'
        '<tr><td><strong>G1: Base infill</strong></td><td>1×12 pine <strong>#333370</strong></td><td class="num">4 ft</td><td class="num"><strong>1 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G2: Bedroom</strong></td><td>Frame profile <strong>OPEN</strong><br>2" chair rail (35"–37")</td><td class="num">Frames: 144 ft<br>Rail: 20 ft 4-1/2 in</td><td class="num"><strong>20–22 × 8-ft</strong>*<br><strong>4 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G3: Hallway</strong></td><td>Frame profile <strong>OPEN</strong><br>5 lower 21" frames<br>2-1/2" rail #27215 (38-1/2"–41")</td><td class="num">Frames: 43 ft 10-1/2 in<br>Rail: 19 ft 7-1/2 in</td><td class="num"><strong>8 × 8-ft</strong><br><strong>4 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G4: Bathroom</strong></td><td>43" pine (on hand);<br>under-cap <strong>OPEN</strong></td><td class="num">10 ft 3 in<br>(if chosen)</td><td class="num"><strong>0 or 2 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G5: Kit. Crown</strong></td><td>4" primed MDF #115505</td><td class="num">45 ft 6 in</td><td class="num"><strong>4 × 16-ft</strong>**</td></tr>'
        '<tr><td><strong>G5: Kit. Battens</strong></td><td>1×3 pine <strong>#1320683</strong></td><td class="num">14 ft 10 in (8 pcs)</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G5: Kit. Rail</strong></td><td>1×4 pine <strong>#333365</strong></td><td class="num">15 ft 1-1/8 in + corner</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G5: Kit. Cap</strong></td><td>1×2 pine <strong>#1320682</strong></td><td class="num">15 ft 1-1/8 in</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>G5: Kit. Base</strong></td><td>1×12 pine <strong>#333370</strong></td><td class="num">16 ft 3-5/8 in + fit</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '</tbody></table>'
        '<p class="small">*G1 takes 66 if Dining North wall is 3 bays; G2 takes 20 if no frame sits behind bed. Groups 1 to 3 frames: 96 sticks (92 with 2-bay Dining North and no frame behind bed). **Or 6 × 12-ft sticks (1 South scarf). North base fits to 18" base cabinet side on site.</p>'
        '</div>'
        '<div class="col">'
        '<h2>Pre-Cut Field Tape Checklist (Fill ____ First)</h2>'
        '<table><thead><tr><th>#</th><th>Field Check</th><th class="num">Plan</th><th class="num">Taped</th></tr></thead><tbody>'
        '<tr><td><strong>1</strong></td><td>Ceiling crown blocking installed (West ledge blocking &amp; cleats ON HOLD, pending owner)</td><td class="num">Yes</td><td class="num">____</td></tr>'
        '<tr><td><strong>2</strong></td><td>Finished ceiling AFF after new 1/2" drywall</td><td class="num">121-1/2"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>3</strong></td><td>Confirmed finished floor buildup thickness</td><td class="num">~3/4"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>4</strong></td><td>Installed 18" base countertop top off bare subfloor</td><td class="num">~36-3/4"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>5</strong></td><td>North wall total width &amp; right counter depth</td><td class="num">Wall: 115-1/2"<br>Counter: 25-1/2"</td><td class="num">____ "<br>____ "</td></tr>'
        '<tr><td><strong>6</strong></td><td>W2-N from bare west studs (5-1/2"–6-1/2"); from stone face 4-1/8"–5-1/8"; counter reach 23-1/2" max</td><td class="num">5-3/4" east</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>7</strong></td><td>Step return width &amp; former duct chase patch</td><td class="num">31-1/2"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>8</strong></td><td>West nook width &amp; southwest door casing projection</td><td class="num">59-3/4"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>9</strong></td><td>West range width, shroud center, hood bottom (67"–68" target) &amp; upper shroud</td><td class="num">Wall: 66-1/4"<br>Center: 33-1/8"</td><td class="num">____ "<br>____ "</td></tr>'
        '<tr><td><strong>10</strong></td><td>East wall width, 14-1/2" pier &amp; Subpanel mark</td><td class="num">126-1/4"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>11</strong></td><td>South wall width &amp; window-head-to-ceiling gap</td><td class="num">Wall: 147"<br>Gap: 13-7/16"</td><td class="num">____ "<br>____ "</td></tr>'
        '<tr><td><strong>12</strong></td><td>New 9-1/2" base top after finished floor: North, Step, Nook and pier</td><td class="num">9-1/2"</td><td class="num">____ "</td></tr>'
        '</tbody></table>'
        '</div>'
        '</div>'
    )

    assert len(bodies) == len(sheets_meta)
    sections: list[str] = []
    for idx, ((sid, title, sub, hold, scale_note, face_key, rooms), body_html) in enumerate(zip(sheets_meta, bodies), start=1):
        tb_html = title_block(sid, title, sub, hold, scale_note, idx, total_pg, face_key, rooms)
        sections.append(
            f'<section class="sheet slide" data-sid="{esc(sid)}" data-title="{esc(title)}">\n'
            f'{body_html}\n'
            f'{tb_html}\n'
            '</section>'
        )

    doc_title = 'Unit 4 — Kitchen Wainscot, 4 in. MDF Ceiling Crown & Whole-Unit Wainscoting Builder Plan (English)'
    return (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        f'<title>{esc(doc_title)}</title>\n'
        f'<style>{CSS}</style>\n'
        '</head>\n'
        '<body data-page-fill="natural">\n'
        '<main id="out">\n'
        + '\n'.join(sections)
        + '\n</main>\n</body>\n</html>\n'
    )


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
    if (sheet.querySelector('img, a[href], script, iframe')) f.push('content: external tag present');
    out.push({page: i + 1, sid, minHtml: +minHtml.toFixed(2), minSvg: minSvg === 99 ? null : +minSvg.toFixed(2), labels: nText, findings: f});
  });
  return out;
}
"""


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in text]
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
