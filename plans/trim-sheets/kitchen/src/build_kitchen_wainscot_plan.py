#!/usr/bin/env python3
"""Generates the Unit 4 Kitchen 3-Part Easy-Install Wainscot & Waterproof PVC Ceiling Crown Builder Plan (EN).

Scoped 100% to the Kitchen per owner direction (17 Dec 2026):
  - 3-Part Easy-Install Lowe's System (SF Lowe's #3095):
    * Part 1 (Ornate Edwardian Trim): Waterproof white cellular PVC 11/16 in. x 1-1/8 in. base cap (#209629) flush under 1x2 cap + 5/16 in. x 3/4 in. sculpted PVC cove-bead (#999424) snipped with handheld 45-deg miter snips (#5300902) inside all 6 boxes.
    * Part 2 (Lightweight Ceiling Crown): Waterproof white cellular PVC 3-5/8 in. x 12-ft crown (#443055, 6 sticks) on new 1/2 in. ceiling drywall.
    * Part 3 (No-Rip Flat Boards): Off-the-shelf 1x10 (9-1/4 in.) primed pine baseboard (#6841438, no table-saw ripping, water-resistant at mop level) + primed MDF S4S 1x3 battens (#5949, 22-1/2 in.), 1x4 top rail & corner (#6093), and 1x2 flat cap (#5733).
  - Verified area behind & beside Haier QJS15HYRFS refrigerator (East 54 in. to 96-1/2 in. north): no 36 in. wainscot; continuous 42-1/2 in. run of 9-1/4 in. x 3/4 in. baseboard inside Haier's 2 in. rear condenser air clearance.
  - Enlarged joinery details showing how new flat 3/4 in. boards and 1-1/2 in. proud cap meet reused original sculpted Edwardian doorway casings.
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
UNIT_JSON = HERE.parents[1] / 'src' / 'data' / 'unit-plan.json'
UNIT = json.loads(UNIT_JSON.read_text(encoding='utf-8'))
PHOTOS_JSON = HERE / 'data' / 'moulding-photos-b64.json'
PHOTOS = json.loads(PHOTOS_JSON.read_text(encoding='utf-8'))

OUT_DIR = HERE.parent                                   # plans/trim-sheets/kitchen/
STEM = 'Unit4-Kitchen-Wainscot-and-Crown-Builder-Plan_EN'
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
    surface='#f5f6f4',
    paper='#ffffff',
    wall='#fbfbf8',
    primary='#1f5f7a',
    newfill='#d6e7ee',
    railfill='#bcd6e0',
    crown='#2b4c65',
    crownfill='#d3e2ec',
    stone='#7a7267',
    stonefill='#e7e2d8',
    cab='#587073',
    cabfill='#cad8d9',
    open='#9a5b06',
    opensoft='#f7ecd9',
    lock='#2f6b3f',
    locksoft='#e4efe6',
    crimson='#a8281c',
    crimsonsoft='#f9e6e4',
    ret='#6f6252',
    retfill='#ece6dc',
    base='#4f646f',
    basefill='#dde6ea',
    ctx='#8a9296',
)


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


def fr(x: float) -> str:
    """Inches as mixed fraction to nearest 1/16, no decimals."""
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
    """Programmatic SVG builder with equal X/Y scale support and collision-free labels."""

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
            f'<pattern id="{p}-edw" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="7" height="7" fill="{C["retfill"]}"/>'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{C["ret"]}" stroke-width="1.3"/></pattern>'
            f'<pattern id="{p}-hold" width="9" height="9" patternUnits="userSpaceOnUse">'
            f'<rect width="9" height="9" fill="{C["crimsonsoft"]}"/>'
            f'<path d="M0 0L9 9M9 0L0 9" stroke="{C["crimson"]}" stroke-width="0.85" opacity="0.65"/></pattern>'
            f'<pattern id="{p}-cut" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="6" height="6" fill="#dcded9"/>'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["fg"]}" stroke-width="1.1"/></pattern>'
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

    def text(self, x: float, y: float, s: str, size: float = 12.5, fill: str = C['fg'],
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


def mini_key(pg: int, face_key: str | None = None) -> str:
    """Kitchen-focused location key showing Kitchen inside Unit 4 footprint and active wall arrow."""
    k, x0, y0 = 7.2, -5.85, -2.35
    w, h = 118.0, 58.0
    PX = lambda x: 3 + (x - x0) * k
    PY = lambda y: 3 + (y - y0) * k
    pts = lambda poly: ' '.join(f'{PX(a):.1f},{PY(b):.1f}' for a, b in poly)
    o = [
        f'<svg id="mk-s{pg}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {w:.0f} {h:.0f}" style="width:{w:.0f}px;height:{h:.0f}px;display:block;font-family:{FONT};">',
        f'<polygon points="{pts(UNIT["floor_union"])}" fill="#f1f2ef" stroke="#8a9296" stroke-width="0.6"/>',
        *([f'<polygon points="{pts(UNIT["rooms"][rk]["poly"])}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.9"/>' for rk in ("kitchen", "Kitchen") if rk in UNIT.get("rooms", {})] or [f'<polygon points="{pts([(-4.973, 0.259), (-2.039, 0.259), (-2.029, 3.460), (-5.763, 3.466), (-5.760, 1.948), (-4.960, 1.942)])}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.9"/>']),
    ]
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


def title_block(pg: int, total_pg: int, title: str, sub: str, hold: str,
                scale_note: str, face_key: str | None = None) -> str:
    sid = f'Sheet {pg}'
    return (
        '<div class="tb">'
        f'<div class="tb-cell tb-key">{mini_key(pg, face_key)}</div>'
        '<div class="tb-cell tb-main">'
        f'<div class="tb-proj small">{esc(ADDRESS)} · Kitchen Wainscot &amp; Crown Plan</div>'
        f'<div class="tb-title">{esc(title)}</div>'
        f'<div class="tb-sub small">{esc(sub)}</div>'
        '</div>'
        '<div class="tb-cell tb-status">'
        '<div class="tb-st small">Staged Builder Plan · English</div>'
        '<div class="small">Subfloor: add ~3/4" floor buildup</div>'
        f'<div class="tb-hold small">{esc(hold)}</div>'
        '</div>'
        '<div class="tb-cell tb-rev">'
        '<div class="small"><strong>Kitchen Only</strong></div>'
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
# SVG FIGURES (KITCHEN-ONLY, CODE-FREE, EQUAL SCALE WHERE APPLICABLE)
# -----------------------------------------------------------------------------

def svg_kitchen_floor_plan() -> str:
    w, h = 600, 512
    g = Svg(w, h, 'svg-s2-floor', 'Kitchen floor plan showing 3 wainscot sections, fridge baseboard, reused Edwardian casings, and 6 ceiling crown runs')
    s = 2.38
    ox, oy = 98, 72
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

    # North Arrow
    g.line(566, 62, 566, 26, stroke=C['fg'], sw=1.5)
    g.poly([(566, 17), (561, 28), (571, 28)], fill=C['fg'])
    g.text(566, 13, 'N', size=12.5, weight=700, anchor='middle')

    # Range wall cabinets, range & hood shroud
    g.rect(X(31.5), Y(0), 25.5 * s, 18.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(31.5), Y(18.0), 27.0 * s, 30.0 * s, fill='#e4e7e8', stroke=C['fg'], sw=1.3)
    g.rect(X(31.5), Y(48.0), 25.5 * s, 18.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(31.5), Y(33.125 - 4.3125), 7.5 * s, 8.625 * s, fill='#ffffff', stroke=C['fg'], sw=1.5)
    g.line(X(39.0), Y(33.0), X(56.0), Y(28.0), stroke=C['fg'], sw=1.0)
    g.text(X(57.5), Y(28.5), '8-5/8" hood shroud', size=11.6, weight=700, fill=C['fg'], halo=True)
    g.text(X(57.5), Y(34.5), '(1/2" crown gap)', size=11.4, fill=C['muted'], halo=True)

    # East Haier fridge, East & South base cabinets
    g.rect(X(147 - 27.5), Y(44.25), 27.5 * s, 28.0 * s, fill='#e4e7e8', stroke=C['fg'], sw=1.2)
    g.rect(X(147 - 25.5), Y(72.25), 25.5 * s, 54.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.rect(X(39.0), Y(126.25 - 25.5), 108.0 * s, 25.5 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)

    # Door openings + Reused original Edwardian casings (highlighted in warm bronze)
    # 1. Southwest rear door (25-7/8" opening on South wall near SW corner)
    g.rect(X(4.5), Y(126.25 - 3), 25.875 * s, 6, fill='#ffffff', stroke=C['fg'], sw=1.3)
    g.rect(X(0.5), Y(126.25 - 4), 4.0 * s, 8, fill=C['retfill'], stroke=C['ret'], sw=1.6)
    g.rect(X(30.375), Y(126.25 - 4), 4.0 * s, 8, fill=C['retfill'], stroke=C['ret'], sw=1.6)

    # 2. Northeast hallway opening (29-1/2" opening on East wall, 96-1/2" to 126" north of SE)
    g.rect(X(147 - 3), Y(0.25), 6, 29.5 * s, fill='#ffffff', stroke=C['fg'], sw=1.3)
    g.rect(X(147 - 4), Y(29.75), 8, 4.0 * s, fill=C['retfill'], stroke=C['ret'], sw=1.6)

    # Dining Subpanel ceiling-only nailing zone (13" to 27-1/2" north of SE corner)
    g.rect(X(147 - 5.5), Y(98.75), 9.5, 14.5 * s, fill=f'url(#{g.fid}-hold)', stroke=C['crimson'], sw=1.4)

    # 6 Ceiling Crown Runs (dashed navy line inside perimeter)
    g.line(X(35.5), Y(4), X(143), Y(4), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(143), Y(4), X(143), Y(122.25), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(4), Y(122.25), X(143), Y(122.25), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(4), Y(70.5), X(4), Y(122.25), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(4), Y(70.5), X(35.5), Y(70.5), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(35.5), Y(4), X(35.5), Y(28.3), stroke=C['crown'], sw=2.3, dash='6 3')
    g.line(X(35.5), Y(38.0), X(35.5), Y(70.5), stroke=C['crown'], sw=2.3, dash='6 3')

    # ONLY 3 Open-Wall 36" Wainscot Sections (bold green lines)
    g.line(X(57.125), Y(0), X(147.0), Y(0), stroke=C['lock'], sw=5.5)
    g.line(X(0.0), Y(66.5), X(31.5), Y(66.5), stroke=C['lock'], sw=5.5)
    g.line(X(0.0), Y(66.5), X(0.0), Y(125.25), stroke=C['lock'], sw=5.5)

    # Continuous 9-1/2" Baseboard ONLY across East Fridge Bay + 14-1/2" Pier (54" to 96-1/2" north = 42-1/2")
    g.line(X(147.0), Y(29.75), X(147.0), Y(72.25), stroke=C['primary'], sw=4.5)

    # Sink pendant P1 (91-1/2" west of east wall, 13" north of south wall)
    g.circle(X(147 - 91.5), Y(126.25 - 13), 5.2, fill='#fff9db', stroke=C['open'], sw=1.5)
    g.line(X(147 - 91.5), Y(126.25 - 15.5), X(64), Y(95), stroke=C['open'], sw=0.9)
    g.text(X(64), Y(93.0), 'Sink pendant (91-1/2" west)', size=11.4, fill=C['muted'], anchor='middle', halo=True)

    # Clean labels inside room
    g.text(X(102), Y(12.5), '1. North wainscot (89-7/8", 3 bays)', size=12.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(45), Y(44), '30" Range', size=11.8, weight=700, anchor='middle', halo=True)
    g.text(X(16.5), Y(76.5), '2. Step', size=12.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(16.5), Y(83.0), '(31-1/2")', size=11.5, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(22.0), Y(97.5), '3. West nook', size=12.0, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(22.0), Y(104.0), '(59-3/4", 2 bays)', size=11.5, fill=C['lock'], anchor='middle', halo=True)

    g.text(X(133.2), Y(56.5), 'Haier', size=11.8, weight=700, anchor='middle', halo=True)
    g.text(X(133.2), Y(62.5), 'Fridge', size=11.8, weight=700, anchor='middle', halo=True)

    g.line(X(117), Y(40.5), X(145.5), Y(40.5), stroke=C['primary'], sw=1.1)
    g.text(X(115.5), Y(39.5), '9-1/4" base only', size=11.8, weight=700, fill=C['primary'], anchor='end', halo=True)
    g.text(X(115.5), Y(45.8), '(42-1/2" fridge+pier)', size=11.4, fill=C['primary'], anchor='end', halo=True)

    g.line(X(114), Y(81.5), X(142.0), Y(103), stroke=C['crimson'], sw=1.1)
    g.text(X(112.5), Y(81.0), 'Subpanel strip', size=11.8, weight=700, fill=C['crimson'], anchor='end', halo=True)
    g.text(X(112.5), Y(87.2), '(ceiling nails only)', size=11.4, fill=C['crimson'], anchor='end', halo=True)

    # Reused Edwardian casing pointers
    g.line(X(143.5), Y(31.5), X(134.0), Y(20.5), stroke=C['ret'], sw=1.1)
    g.text(X(133.0), Y(20.5), 'Reused hall casing', size=11.4, weight=700, fill=C['ret'], anchor='end', halo=True)

    g.line(X(32.0), Y(123.5), X(45.0), Y(114.0), stroke=C['ret'], sw=1.1)
    g.text(X(46.5), Y(114.5), 'Reused door casing', size=11.4, weight=700, fill=C['ret'], halo=True)

    g.circle(X(147), Y(126.25), 5.2, fill=C['crimson'])
    g.text(X(147) + 8, Y(126.25) + 15, 'Southeast tape 0"', size=12.0, weight=700, fill=C['crimson'], anchor='end')

    # Clean exterior wall dimensions
    g.hdim(X(31.5), X(147.0), Y(-17), '115-1/2" North wall (Sheet 5)', size=12.5)
    g.hdim(X(0.0), X(147.0), Y(144), '147" South sink & rear-door wall (PVC ceiling crown)', size=12.5, below=True)
    g.vdim(X(159), Y(0), Y(126.25), '126-1/4" East', size=12.5, side='right')
    g.vdim(X(-13), Y(66.5), Y(126.25), '59-3/4"', size=12.5, side='left')
    g.vdim(X(20), Y(0), Y(66.5), '66-1/4"', size=12.5, side='left')

    # Legend bar at bottom
    ly1, ly2 = 472, 495
    g.line(16, ly1, 48, ly1, stroke=C['lock'], sw=5.5)
    g.text(55, ly1 + 4, '36" 3-part wainscot (3 open walls)', size=12.0, weight=700, fill=C['lock'])
    g.line(348, ly1, 378, ly1, stroke=C['primary'], sw=4.5)
    g.text(385, ly1 + 4, '9-1/4" 1×10 base only (fridge & pier)', size=12.0, weight=700, fill=C['primary'])

    g.line(16, ly2, 48, ly2, stroke=C['crown'], sw=2.4, dash='6 3')
    g.text(55, ly2 + 4, '3-5/8" white PVC ceiling crown (6 walls)', size=12.0, weight=700, fill=C['crown'])
    g.rect(334, ly2 - 5, 20, 10, fill=C['retfill'], stroke=C['ret'], sw=1.5)
    g.text(360, ly2 + 4, 'Reused Edwardian door casings', size=11.8, weight=700, fill=C['ret'])
    return g.render()


def svg_vertical_sections() -> str:
    w, h = 980, 502
    g = Svg(w, h, 'svg-s3-sections', 'Kitchen 36 in. primed MDF board-and-batten wainscot and 4 in. primed MDF ceiling crown sections')

    # Panel 1 (Left): Full-Height 121-1/2" AFF Kitchen Wall Bay
    s1 = 3.30
    ox, oy = 66, 52
    top = 121.5
    Y1 = lambda v: oy + (top - v) * s1
    bw = 34 * s1
    g.text(18, 24, '1. Full-Height Kitchen Bay (121-1/2" AFF)', size=13.5, weight=700, fill=C['primary'])
    g.rect(ox, Y1(top), bw, top * s1, fill=C['wall'], stroke=C['fg'], sw=1.4)
    g.rect(ox, Y1(121.5), bw, 2.625 * s1, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.text(ox + bw / 2, Y1(121.5) - 6, '3-5/8" White PVC Crown', size=12.5, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.text(ox + bw / 2, Y1(78), '82-7/8" clear', size=12.5, weight=700, anchor='middle')
    g.text(ox + bw / 2, Y1(78) + 16, 'painted drywall', size=12.5, fill=C['muted'], anchor='middle')

    g.rect(ox - 3, Y1(36.0), bw + 6, 0.75 * s1, fill=C['crownfill'], stroke=C['crown'], sw=1.5)
    g.rect(ox, Y1(35.25), bw, 3.5 * s1, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    # Part 1 Ornate PVC Trim: under-cap 1-1/8" PVC base cap + 45°-mitered 3/4" PVC cove-bead frame
    g.rect(ox - 2.5, Y1(35.25), bw + 5, 1.125 * s1, fill=C['opensoft'], stroke=C['open'], sw=1.3)
    g.rect(ox, Y1(31.75), 2.5 * s1, 22.5 * s1, fill=C['newfill'], stroke=C['primary'], sw=1.4)
    g.rect(ox + bw - 2.5 * s1, Y1(31.75), 2.5 * s1, 22.5 * s1, fill=C['newfill'], stroke=C['primary'], sw=1.4)
    cb_x = ox + 2.5 * s1
    cb_w = bw - 5.0 * s1
    cb_y = Y1(31.75)
    cb_h = 22.5 * s1
    cb_t = 0.75 * s1
    g.rect(cb_x, cb_y, cb_w, cb_h, fill='none', stroke=C['open'], sw=1.1)
    g.rect(cb_x + cb_t, cb_y + cb_t, cb_w - 2 * cb_t, cb_h - 2 * cb_t, fill='none', stroke=C['open'], sw=1.3)
    g.line(cb_x, cb_y, cb_x + cb_t, cb_y + cb_t, stroke=C['open'], sw=1.0)
    g.line(cb_x + cb_w, cb_y, cb_x + cb_w - cb_t, cb_y + cb_t, stroke=C['open'], sw=1.0)
    g.line(cb_x, cb_y + cb_h, cb_x + cb_t, cb_y + cb_h - cb_t, stroke=C['open'], sw=1.0)
    g.line(cb_x + cb_w, cb_y + cb_h, cb_x + cb_w - cb_t, cb_y + cb_h - cb_t, stroke=C['open'], sw=1.0)
    g.text(ox + bw / 2, Y1(24.2), '22-1/2" bay', size=12.0, weight=700, fill=C['primary'], anchor='middle')
    g.text(ox + bw / 2, Y1(19.2), '(PVC cove-bead', size=11.2, fill=C['open'], anchor='middle')
    g.text(ox + bw / 2, Y1(14.8), 'snip-fit frame)', size=11.2, fill=C['open'], anchor='middle')
    g.rect(ox, Y1(9.25), bw, 9.25 * s1, fill=C['basefill'], stroke=C['base'], sw=1.3)
    g.text(ox + bw / 2, Y1(4.6) + 4, '9-1/4" 1×10 pine base', size=11.6, weight=700, anchor='middle', halo=True)

    xr = ox + bw
    marks = [
        (121.5, '121-1/2" AFF new ceiling drywall'),
        (118.875, '118-7/8" AFF PVC crown bottom (~2-5/8" drop)'),
        (48.0, '~48" AFF entry switch (approx., not set)'),
        (36.0, '36" AFF cap & counter top (LOCKED)'),
        (31.75, '31-3/4" AFF top rail bottom'),
        (9.25, '9-1/4" AFF 1×10 pine baseboard top'),
        (0.0, '0" AFF (add ~3/4" off bare subfloor)'),
    ]
    for m, lbl in marks:
        yy = Y1(m)
        g.line(xr, yy, xr + 10, yy, stroke=C['fg'], sw=1.0)
        if m == 48.0:
            g.line(ox, yy, ox + bw, yy, stroke=C['open'], sw=1.0, dash='4 3')
        if m == 118.875:
            g.text(xr + 14, yy + 13, lbl, size=12.0)
        elif m == 31.75:
            g.text(xr + 14, yy + 14, lbl, size=12.2, fill=C['primary'])
        else:
            g.text(xr + 14, yy + 4, lbl, size=12.2, weight=700 if m in (121.5, 36.0) else None)

    # Panel 2 (Top Right): Enlarged 36" 3-Part Easy-Install Stack
    g.line(434, 14, 434, 488, stroke=C['border'], sw=1.2)
    g.text(452, 24, '2. 36" 3-Part Easy-Install Stack (Lowe’s #3095)', size=13.5, weight=700, fill=C['primary'])
    g.text(452, 41, 'Amber: snip-fit waterproof white PVC ornate trim · Blue: flat boards', size=11.8, fill=C['open'])
    sx = 490
    s2 = 5.8
    Y2 = lambda v: 58 + (38.0 - v) * s2
    g.rect(sx - 24, Y2(38.0), 16, 38.0 * s2, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(sx - 8, Y2(38.0), 8, 38.0 * s2, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(sx, Y2(9.25), 8, 9.25 * s2, fill=C['basefill'], stroke=C['base'], sw=1.3)
    g.rect(sx, Y2(31.75), 8, 22.5 * s2, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(sx, Y2(35.25), 8, 3.5 * s2, fill=C['railfill'], stroke=C['primary'], sw=1.6)
    g.rect(sx, Y2(36.0), 16, 0.75 * s2, fill=C['crownfill'], stroke=C['crown'], sw=1.8)
    # Part 1A: 11/16" x 1-1/8" Royal White PVC base cap (#209629) tucked flush under 3/4" lip of 1x2 flat cap
    g.poly([(sx + 8, Y2(35.25)), (sx + 15.3, Y2(35.25)), (sx + 15.0, Y2(34.8)),
            (sx + 11.2, Y2(34.35)), (sx + 8, Y2(34.125))],
           fill=C['opensoft'], stroke=C['open'], sw=1.6)
    # Part 1B: 5/16" x 3/4" Royal White PVC cove-bead (#999424) inside 22-1/2" box
    g.poly([(sx, Y2(31.75)), (sx + 4.4, Y2(31.75)), (sx + 3.4, Y2(31.3)), (sx, Y2(31.0))],
           fill=C['opensoft'], stroke=C['open'], sw=1.4)
    g.poly([(sx, Y2(9.25)), (sx + 4.4, Y2(9.25)), (sx + 3.4, Y2(9.7)), (sx, Y2(10.0))],
           fill=C['opensoft'], stroke=C['open'], sw=1.4)
    g.circle(sx + 8, Y2(0.0), 2.8, fill=C['open'])

    g.line(sx + 16, Y2(35.7), sx + 38, Y2(36.9), stroke=C['crown'], sw=1.1)
    g.text(sx + 42, Y2(36.9) + 4, '1×2 primed MDF cap (#5733) flush w/ 36" counter', size=12.0, weight=700, fill=C['crown'])

    g.line(sx + 15, Y2(34.7), sx + 38, Y2(32.5), stroke=C['open'], sw=1.2)
    g.text(sx + 42, Y2(32.5) + 4, 'PVC base cap 11/16"×1-1/8" (#209629) flush under lip', size=11.8, weight=700, fill=C['open'])

    g.line(sx + 8, Y2(32.8), sx + 38, Y2(28.0), stroke=C['primary'], sw=1.1)
    g.text(sx + 42, Y2(28.0) + 4, '1×4 primed MDF rail (#6093): two 15-ga nails/stud', size=11.8, weight=700, fill=C['primary'])

    g.line(sx + 4.4, Y2(31.3), sx + 38, Y2(23.5), stroke=C['open'], sw=1.1)
    g.text(sx + 42, Y2(23.5) + 4, 'PVC cove-bead 5/16"×3/4" (#999424): 45° miter snips', size=11.8, weight=700, fill=C['open'])

    g.line(sx + 8, Y2(18.0), sx + 38, Y2(18.0), stroke=C['primary'], sw=1.1)
    g.text(sx + 42, Y2(18.0) + 4, '1×3 primed MDF battens (#5949, 22-1/2" tall)', size=11.8, weight=700, fill=C['primary'])

    g.line(sx + 8, Y2(5.4), sx + 38, Y2(6.5), stroke=C['base'], sw=1.1)
    g.text(sx + 42, Y2(6.5) + 4, '1×10 primed pine base (#6841438, 9-1/4" stock width)', size=11.8, weight=700)
    g.text(sx + 42, Y2(6.5) + 19, 'Solid wood at floor + elastomeric caulk joint (#553856)', size=11.5, weight=700, fill=C['open'])

    # Panel 3 (Bottom Right): 3-5/8" Waterproof White PVC Ceiling Crown on New 1/2" Ceiling Drywall
    g.rect(452, 298, 514, 190, fill='#fafbfa', stroke=C['border'], sw=1.2, rx=5)
    g.text(466, 320, '3. 3-5/8" Waterproof White PVC Crown (#443055, 12-ft)', size=13.5, weight=700, fill=C['crown'])
    cx0, cy0 = 490, 342
    g.rect(cx0, cy0, 122, 16, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(cx0 + 12, cy0 + 16, 110, 8, fill='#dce6ec', stroke=C['primary'], sw=1.1)
    g.rect(cx0, cy0 + 16, 12, 110, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(cx0 + 12, cy0 + 24, 8, 102, fill='#eceee9', stroke=C['fg'], sw=1.0)
    g.poly([(cx0 + 20, cy0 + 24), (cx0 + 76, cy0 + 24), (cx0 + 76, cy0 + 34),
            (cx0 + 52, cy0 + 52), (cx0 + 34, cy0 + 78), (cx0 + 20, cy0 + 96)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.8)
    g.line(cx0 + 68, cy0 + 32, cx0 + 58, cy0 + 6, stroke=C['crimson'], sw=1.6)
    g.line(cx0 + 27, cy0 + 88, cx0 + 5, cy0 + 78, stroke=C['crimson'], sw=1.6)
    g.vdim(cx0 + 84, cy0 + 24, cy0 + 96, '~2-5/8"', size=12.0, color=C['crown'], side='right')

    g.text(640, 346, 'Before hanging new 1/2" ceiling drywall:', size=12.2, weight=700, fill=C['lock'])
    g.text(640, 364, '• Add 2×4 flat blocking flush with joist bottoms', size=12.0)
    g.text(640, 380, '  along parallel walls and both hood returns.', size=12.0)
    g.text(640, 399, '• Light 12-ft PVC: 1-person hang, 15-ga 2-1/2" nails.', size=12.0)
    g.text(640, 419, '• Over East 13"–27-1/2" north (Dining Subpanel):', size=12.0, weight=700, fill=C['crimson'])
    g.text(640, 435, '  nail upward into ceiling blocking ONLY.', size=12.0, fill=C['crimson'])
    g.text(640, 455, '• Waterproof cellular PVC: steam-proof near hood.', size=12.0, weight=700, fill=C['open'])
    return g.render()


def svg_north_wall() -> str:
    s = 4.0
    L, H = 115.5, 121.5
    ML, MT = 46, 46
    w, h = 602, 650
    g = Svg(w, h, 'svg-s4-north', 'North wall face-on elevation at 1/2 in. per 1 ft showing 89-7/8 in. 3-bay wainscot and 115-1/2 in. ceiling crown')
    X = lambda x: ML + x * s
    Y = lambda y: MT + (H - y) * s

    g.text(ML, 20, 'West end (0", northwest range corner)', size=12.2, weight=700, fill=C['primary'])
    g.text(X(L), 20, 'East end (115-1/2", northeast corner)', size=12.2, weight=700, fill=C['primary'], anchor='end')

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X(0), Y(121.5), L * s, 2.625 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X(L / 2), Y(114.5), '3-5/8" White PVC Ceiling Crown (115-1/2" unbroken 12-ft stick)',
           size=12.3, weight=700, fill=C['crown'], anchor='middle', halo=True)

    # Range-right 18" base cabinet (24" deep carcass + 1-1/2" counter overhang = 25-1/2" counter)
    g.rect(X(0), Y(34.75), 24.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(0), Y(36.0), 25.5 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.5)
    g.text(X(12.0), Y(24.0), 'Range-right', size=12.0, weight=700, anchor='middle', halo=True)
    g.text(X(12.0), Y(19.0), '18" base', size=12.0, weight=700, anchor='middle', halo=True)
    g.text(X(12.0), Y(13.8), '(25-1/2" counter)', size=11.5, fill=C['muted'], anchor='middle', halo=True)

    # Baseboard runs to 24" cabinet side (91-1/2"); rail and cap start 1/8" off 25-1/2" counter nose (89-7/8")
    g.rect(X(24.0), Y(9.25), 91.5 * s, 9.25 * s, fill=C['basefill'], stroke=C['base'], sw=1.3)
    g.rect(X(25.625), Y(35.25), 89.875 * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X(25.625), Y(35.25), 89.875 * s, 1.125 * s, fill=C['opensoft'], stroke=C['open'], sw=1.3)
    g.rect(X(25.625), Y(36.0), 89.875 * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)

    bays = [26.625, 26.625, 26.625]
    cur = 25.625
    for idx in range(4):
        g.rect(X(cur), Y(31.75), 2.5 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
        if idx < 3:
            bw_in = bays[idx]
            bx0 = X(cur + 2.5)
            by0 = Y(31.75)
            bwp = bw_in * s
            bhp = 22.5 * s
            ct = 0.75 * s
            g.rect(bx0 + ct, by0 + ct, bwp - 2 * ct, bhp - 2 * ct, fill='none', stroke=C['open'], sw=1.25)
            g.line(bx0, by0, bx0 + ct, by0 + ct, stroke=C['open'], sw=0.9)
            g.line(bx0 + bwp, by0, bx0 + bwp - ct, by0 + ct, stroke=C['open'], sw=0.9)
            g.line(bx0, by0 + bhp, bx0 + ct, by0 + bhp - ct, stroke=C['open'], sw=0.9)
            g.line(bx0 + bwp, by0 + bhp, bx0 + bwp - ct, by0 + bhp - ct, stroke=C['open'], sw=0.9)
            cx = cur + 2.5 + bw_in / 2
            y1, y2, y3 = (28.3, 25.2, 22.1) if idx == 1 else (27.6, 24.3, 21.0)
            g.text(X(cx), Y(y1), f'North bay {idx + 1}', size=12.0, weight=700, fill=C['primary'], anchor='middle', halo=True)
            g.text(X(cx), Y(y2), f'{inch(bw_in)} wide', size=11.6, fill=C['fg'], anchor='middle', halo=True)
            g.text(X(cx), Y(y3), '22-1/2" tall', size=11.3, fill=C['muted'], anchor='middle', halo=True)
            cur += 2.5 + bw_in

    # Low wall outlet (approximate spot, not set)
    pw, ph = 4.5, 2.75
    nlx = 70.5
    g.rect(X(nlx - pw / 2), Y(13.5 + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.text(X(nlx), Y(18.6), 'Low wall outlet', size=11.2, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X(nlx), Y(15.7), '(approx., not set)', size=11.0, fill=C['open'], anchor='middle', halo=True)

    # Entry 2-gang dimmer switch box (approximate spot, not set — dashed outline)
    swx = 109.5
    g.rect(X(swx - 2.25), Y(48.0 + 2.25), 4.5 * s, 4.5 * s, fill=C['opensoft'], stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.line(X(swx - 2.25), Y(48.0), X(93), Y(66), stroke=C['open'], sw=1.0)
    g.text(X(92), Y(68), 'Entry dimmer switch (approx., not set)', size=12.2, weight=700, fill=C['open'], anchor='end', halo=True)
    g.text(X(92), Y(68) + 16, 'near northeast corner · above 36" cap', size=11.8, fill=C['muted'], anchor='end', halo=True)

    # Clean upper-wall callout showing open painted drywall + PVC ornate trim
    g.text(X(58), Y(88), 'Open painted 1/2" drywall above 36" cap', size=12.5, fill=C['muted'], italic=True, anchor='middle')
    g.line(X(56), Y(34.6), X(56), Y(42.5), stroke=C['open'], sw=1.1)
    g.text(X(56), Y(48.2), 'Amber: PVC base cap (#209629) flush under cap', size=11.5, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X(56), Y(44.2), '& 45° PVC box cove-bead (#999424)', size=11.5, weight=700, fill=C['open'], anchor='middle', halo=True)

    y_d1 = Y(0) + 24
    y_d2 = Y(0) + 50
    g.hdim(X(0), X(25.5), y_d1, '25-1/2" counter', size=12.2)
    g.hdim(X(25.625), X(115.5), y_d1, '89-7/8" wainscot (1/8" caulk joint at counter)', size=12.2, color=C['primary'])
    g.hdim(X(0), X(115.5), y_d2, '115-1/2" total North wall (wall-to-wall; field tape ____)', size=12.2)

    xr = X(L) + 8
    for aff, lbl in ((121.5, '121-1/2"'), (118.875, '118-7/8"'), (48.0, '~48"'), (36.0, '36"'), (9.25, '9-1/4"'), (0.0, '0"')):
        g.line(X(L), Y(aff), xr, Y(aff), stroke=C['fg'], sw=1.0)
        yy = Y(aff) + (12 if aff == 118.875 else 4)
        g.text(xr + 4, yy, lbl, size=12.2, weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_step_and_nook() -> str:
    s = 4.0
    H = 121.5
    MT = 46
    w, h = 602, 650
    g = Svg(w, h, 'svg-s5-step-nook', 'Step Return and West Rear-Door Nook face-on elevations at 1/2 in. per 1 ft')
    Y = lambda y: MT + (H - y) * s

    # Left Elevation: Step Return (31-1/2", Facing North)
    ox1 = 22
    L1 = 31.5
    X1 = lambda x: ox1 + x * s
    g.text(ox1, 18, '2. Step Return (31-1/2")', size=13.0, weight=700, fill=C['primary'])
    g.text(ox1, 34, 'Left: nook corner · Right: range', size=12.0, fill=C['muted'])

    g.rect(X1(0), Y(H), L1 * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X1(0), Y(121.5), L1 * s, 2.625 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X1(L1 / 2), Y(111), '3-5/8" PVC Crown', size=12.0, weight=700, fill=C['crown'], anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(111) + 15, 'wraps outside', size=11.8, fill=C['crown'], anchor='middle')
    g.text(X1(L1 / 2), Y(111) + 30, '90° corner', size=11.8, fill=C['crown'], anchor='middle')

    g.rect(X1(0), Y(9.25), L1 * s, 9.25 * s, fill=C['basefill'], stroke=C['base'], sw=1.3)
    g.rect(X1(0), Y(35.25), L1 * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X1(0), Y(35.25), (L1 + 0.68) * s, 1.125 * s, fill=C['opensoft'], stroke=C['open'], sw=1.3)
    g.rect(X1(0), Y(36.0), (L1 + 0.75) * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(X1(0), Y(31.75), 0.75 * s, 22.5 * s, fill=C['ctx'], stroke=C['fg'], sw=1.0)
    g.rect(X1(0.75), Y(31.75), 2.5 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X1(L1 - 2.5), Y(31.75), 2.5 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X1(4.0), Y(31.0), 24.25 * s, 21.0 * s, fill='none', stroke=C['open'], sw=1.25)
    g.text(X1(L1 / 2), Y(26.2), 'Step bay', size=12.2, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(21.2), '25-3/4" wide', size=12.0, anchor='middle', halo=True)
    g.text(X1(L1 / 2), Y(16.4), '22-1/2" tall', size=11.5, fill=C['muted'], anchor='middle', halo=True)

    g.hdim(X1(0), X1(L1), Y(0) + 24, '31-1/2" Step', size=12.2, color=C['primary'])
    g.text(X1(L1 / 2), Y(0) + 46, 'Right end: 45° return', size=11.8, fill=C['muted'], anchor='middle')
    g.text(X1(L1 / 2), Y(0) + 60, 'at left 18" cabinet', size=11.8, fill=C['muted'], anchor='middle')

    # Right Elevation: West Rear-Door Nook (59-3/4", Facing West)
    ox2 = 248
    L2 = 59.75
    X2 = lambda x: ox2 + x * s
    g.text(ox2, 18, '3. West Rear-Door Nook (59-3/4")', size=13.0, weight=700, fill=C['primary'])
    g.text(ox2, 34, 'Left: south rear-door corner · Right: step corner', size=12.0, fill=C['muted'])

    g.rect(X2(0), Y(H), L2 * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X2(0), Y(121.5), L2 * s, 2.625 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X2(L2 / 2), Y(114.5), '3-5/8" White PVC Ceiling Crown (59-3/4")', size=12.0, weight=700, fill=C['crown'], anchor='middle', halo=True)

    # Reused South-wall Edwardian rear-door casing projection (~1" side profile at 0" left edge)
    g.rect(X2(0), Y(82.5), 1.0 * s, 82.5 * s, fill=f'url(#{g.fid}-edw)', stroke=C['ret'], sw=1.4)
    g.line(X2(1.0), Y(94.0), X2(7.0), Y(99.0), stroke=C['ret'], sw=1.1)
    g.text(X2(8.0), Y(100.5), 'Reused Edwardian door casing', size=11.8, weight=700, fill=C['ret'], halo=True)
    g.text(X2(8.0), Y(95.5), '(scribe batten; 45° cap return)', size=11.5, fill=C['ret'], halo=True)

    # Inward rear door swing envelope
    g.rect(X2(1.0), Y(78.625), 25.875 * s, 78.625 * s, fill='none', stroke=C['open'], sw=1.3, dash='5 3')
    g.text(X2(14.0), Y(65), 'Inward rear door', size=12.0, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(14.0), Y(65) + 15, 'opens toward', size=11.8, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(14.0), Y(65) + 30, 'this wall', size=11.8, fill=C['open'], anchor='middle', halo=True)

    # Base, rail, cap (cap self-returns 1/8" north of South casing) & battens
    g.rect(X2(1.0), Y(9.25), (L2 - 1.0) * s, 9.25 * s, fill=C['basefill'], stroke=C['base'], sw=1.3)
    g.rect(X2(1.0), Y(35.25), (L2 - 1.0) * s, 3.5 * s, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(1.125), Y(35.25), (L2 - 1.125) * s, 1.125 * s, fill=C['opensoft'], stroke=C['open'], sw=1.3)
    g.rect(X2(1.125), Y(36.0), (L2 - 1.125) * s, 0.75 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(X2(1.0), Y(31.75), 2.5 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(28.5), Y(31.75), 2.5 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(L2 - 3.5), Y(31.75), 2.75 * s, 22.5 * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(X2(L2 - 0.75), Y(31.75), 0.75 * s, 22.5 * s, fill=C['ctx'], stroke=C['fg'], sw=1.0)
    g.rect(X2(4.25), Y(31.0), 23.5 * s, 21.0 * s, fill='none', stroke=C['open'], sw=1.25)
    g.rect(X2(31.75), Y(31.0), 23.75 * s, 21.0 * s, fill='none', stroke=C['open'], sw=1.25)

    for cx in (16.0, 43.75):
        g.text(X2(cx), Y(28.6), 'Equal nook bay', size=11.8, weight=700, fill=C['primary'], anchor='middle', halo=True)
        g.text(X2(cx), Y(25.1), '(~25-1/8" clear)', size=11.4, fill=C['fg'], anchor='middle', halo=True)

    g.text(X2(44.0), Y(68), '2 equal bays;', size=12.2, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(44.0), Y(68) + 15, 'full 1×4 corner batten', size=11.8, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(44.0), Y(68) + 30, '(or rip 3-1/4") at step', size=11.8, fill=C['primary'], anchor='middle', halo=True)

    # Low wall outlet (approximate spot, not set)
    g.rect(X2(44.0 - 2.25), Y(13.5 + 1.375), 4.5 * s, 2.75 * s, fill='#ffffff', stroke=C['open'], sw=1.6, dash='3 2', rx=2)
    g.text(X2(43.75), Y(19.2), 'Low wall outlet', size=11.0, weight=700, fill=C['open'], anchor='middle', halo=True)
    g.text(X2(43.75), Y(16.2), '(approx., not set)', size=10.9, fill=C['open'], anchor='middle', halo=True)

    g.hdim(X2(0), X2(L2), Y(0) + 24, '59-3/4" Nook wall (deduct reused door casing)', size=12.2, color=C['primary'])

    xr = X2(L2) + 8
    for aff, lbl in ((121.5, '121-1/2"'), (118.875, '118-7/8"'), (78.625, '78-5/8"'), (36.0, '36"'), (9.25, '9-1/4"'), (0.0, '0"')):
        g.line(X2(L2), Y(aff), xr, Y(aff), stroke=C['fg'], sw=1.0)
        yy = Y(aff) + (12 if aff == 118.875 else 4)
        g.text(xr + 4, yy, lbl, size=12.2, weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_east_wall() -> str:
    s = 4.0
    L, H = 126.25, 121.5
    ML, MT = 24, 46
    w, h = 610, 650
    g = Svg(w, h, 'svg-s6-east', 'East wall face-on elevation at 1/2 in. per 1 ft showing continuous 9-1/2 in. baseboard behind fridge and pier, reused Edwardian casing, and Dining Subpanel zone')
    X = lambda x: ML + x * s
    Y = lambda y: MT + (H - y) * s

    g.text(ML, 18, 'North end (northeast corner)', size=12.2, weight=700, fill=C['primary'])
    g.text(X(L), 18, 'South end (southeast corner, tape 0")', size=12.2, weight=700, fill=C['primary'], anchor='end')

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.6)
    g.rect(X(0), Y(121.5), L * s, 2.625 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.text(X(48), Y(115.0), '3-5/8" White PVC Crown (126-1/4" 12-ft stick)',
           size=11.8, weight=700, fill=C['crown'], anchor='middle', halo=True)

    # Hallway opening (29-1/2" x 79", 96-1/2" to 126" north of SE) + Reused original Edwardian casing (~4" wide on pier side)
    g.rect(X(0.25), Y(83.0), 33.5 * s, 83.0 * s, fill=f'url(#{g.fid}-edw)', stroke=C['ret'], sw=1.4)
    g.rect(X(0.25), Y(79.0), 29.5 * s, 79.0 * s, fill='#ffffff', stroke=C['fg'], sw=1.4)
    g.text(X(15.0), Y(49), 'Hallway Opening', size=12.2, weight=700, anchor='middle')
    g.text(X(15.0), Y(44), '29-1/2" × 79"', size=11.8, fill=C['muted'], anchor='middle')
    g.text(X(17.0), Y(97), 'Reused Edwardian', size=11.8, weight=700, fill=C['ret'], anchor='middle', halo=True)
    g.text(X(17.0), Y(92), 'doorway casing', size=11.8, fill=C['ret'], anchor='middle', halo=True)

    # CONTINUOUS 9-1/4" x 3/4" 1x10 pine baseboard across BOTH the 14-1/2" pier AND the 28" refrigerator bay
    g.rect(X(33.75), Y(9.25), (72.25 - 33.75) * s, 9.25 * s, fill=C['basefill'], stroke=C['primary'], sw=1.5)

    g.text(X(39.0), Y(54), '14-1/2" pier:', size=11.8, weight=700, fill=C['primary'], anchor='middle', rot=-90, halo=True)
    g.text(X(42.5), Y(54), 'baseboard only', size=11.5, fill=C['muted'], anchor='middle', rot=-90, halo=True)

    # 28" Haier QJS15HYRFS refrigerator outline (semi-transparent so continuous 9-1/4" baseboard behind it reads clearly)
    g.rect(X(44.25), Y(69.875), 28.0 * s, 69.875 * s, fill='#e3e7e9', stroke=C['fg'], sw=1.5, op=0.72)
    g.rect(X(44.25), Y(9.25), 28.0 * s, 9.25 * s, fill='none', stroke=C['primary'], sw=1.6, dash='5 3')
    g.text(X(58.25), Y(53), '28" Fridge Bay', size=11.8, weight=700, anchor='middle', halo=True)
    g.text(X(58.25), Y(48), 'QJS15HYRFS', size=11.2, weight=700, fill=C['primary'], anchor='middle', halo=True)
    g.text(X(58.25), Y(43), '(2" rear air gap)', size=11.5, fill=C['fg'], anchor='middle', halo=True)
    g.text(X(58.25), Y(35), 'No 36" wainscot;', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(58.25), Y(30), '3/4" base runs', size=11.5, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(58.25), Y(25), 'behind fridge', size=11.5, fill=C['lock'], anchor='middle', halo=True)

    # Flush 12" AFF refrigerator outlet (~78" north of SE -> x = 48.25)
    g.rect(X(48.25 - 1.375), Y(12.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['open'], sw=1.4, dash='3 2')
    g.line(X(49.7), Y(13.2), X(55.5), Y(17.0), stroke=C['open'], sw=1.0)
    g.text(X(56.2), Y(17.2), '12" outlet', size=11.2, weight=700, fill=C['open'], halo=True)

    # Dining Subpanel ceiling-only nailing zone (13" to 27-1/2" north of SE -> x = 98.75 to 113.25)
    g.rect(X(98.75), Y(121.5), 14.5 * s, 68.5 * s, fill=f'url(#{g.fid}-hold)', stroke=C['crimson'], sw=1.6, dash='5 3')

    # East base cabinets (54"), 4" stone upstand (36" to 40"), horizontal counter outlets (42"), uppers (54" to 97")
    g.rect(X(72.25), Y(36.0), 18.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(90.25), Y(36.0), 36.0 * s, 36.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(X(72.25), Y(40.0), 54.0 * s, 4.0 * s, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    g.text(X(81.25), Y(22), '18" Base', size=12.0, weight=700, anchor='middle', halo=True)
    g.text(X(108.25), Y(22), '36" Corner Base', size=12.0, weight=700, anchor='middle', halo=True)

    for ex in (81.25, 116.25):
        g.rect(X(ex - 2.25), Y(42.0 + 1.375), 4.5 * s, 2.75 * s, fill='#f7f3e8', stroke=C['fg'], sw=1.4, rx=2)
    g.text(X(99.25), Y(47.2), '42" outlets (above 40" upstand)', size=11.2, fill=C['muted'], anchor='middle', halo=True)

    g.rect(X(72.25), Y(94.0), 30.0 * s, 40.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.5, op=0.85)
    g.rect(X(102.25), Y(94.0), 24.0 * s, 40.0 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.5, op=0.85)
    g.rect(X(72.25), Y(97.0), 54.0 * s, 3.0 * s, fill='#9bb2b5', stroke=C['cab'], sw=1.5)
    g.text(X(87.0), Y(76), '30" Upper', size=12.2, weight=700, anchor='middle', halo=True)
    g.text(X(114.25), Y(79), '24" Corner', size=11.8, weight=700, anchor='middle', halo=True)
    g.text(X(114.25), Y(74), 'Upper', size=11.8, weight=700, anchor='middle', halo=True)

    g.text(X(97.0), Y(111.5), 'Dining Subpanel zone (13"–27-1/2" north):', size=11.8, weight=700, fill=C['crimson'], anchor='end', halo=True)
    g.text(X(97.0), Y(106.5), 'nail crown upward into ceiling blocking ONLY', size=11.5, fill=C['crimson'], anchor='end', halo=True)

    g.hdim(X(0.25), X(29.75), Y(0) + 24, '29-1/2" hall', size=12.0)
    g.hdim(X(29.75), X(72.25), Y(0) + 24, '42-1/2" continuous base', size=11.8, color=C['primary'])
    g.hdim(X(72.25), X(126.25), Y(0) + 24, '54" East cabinets', size=12.0)
    g.hdim(X(0), X(126.25), Y(0) + 50, '126-1/4" East wall (southeast tape 0" at right)', size=12.2)

    xr = X(L) + 6
    for aff, lbl in ((121.5, '121-1/2"'), (118.875, '118-7/8"'), (97.0, '97"'), (53.0, '53"'), (36.0, '36"'), (9.25, '9-1/4"'), (0.0, '0"')):
        g.line(X(L), Y(aff), xr, Y(aff), stroke=C['crimson'] if aff == 53.0 else C['fg'], sw=1.0)
        yy = Y(aff) + (12 if aff == 118.875 else 4)
        g.text(xr + 3, yy, lbl, size=11.8, fill=C['crimson'] if aff == 53.0 else C['fg'], weight=700 if aff in (121.5, 36.0) else None)
    return g.render()


def svg_joinery_details() -> str:
    w, h = 980, 598
    g = Svg(w, h, 'svg-s7-details', 'Enlarged joinery details 1 to 4 covering reused original Edwardian door casings, countertop butt, and hood crown self-returns')
    g.line(490, 12, 490, 586, stroke=C['border'], sw=1.2)
    g.line(12, 299, 968, 299, stroke=C['border'], sw=1.2)

    # DETAIL 1 (Top Left): Same-Wall Meeting at Reused Edwardian Doorway Casing (East Hallway Opening)
    g.text(18, 24, 'Detail 1 · Meeting Reused Edwardian Casing on Same Wall', size=13.0, weight=700, fill=C['ret'])
    g.text(18, 41, 'Top-down slice at East Hallway opening (9-1/4" × 3/4" 1×10 pine base)', size=12.0, fill=C['muted'])

    # Case A: Prouder Edwardian plinth / backband (7/8" to 1-1/8" thick) -> Square-butt
    ax, ay = 22, 70
    g.text(ax, ay - 8, 'Case A: Edwardian plinth or backband is thicker (7/8"–1-1/8")', size=12.0, weight=700, fill=C['lock'])
    g.rect(ax, ay, 430, 13, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.0)
    g.rect(ax, ay + 13, 430, 6, fill='#eceee9', stroke=C['fg'], sw=1.0)
    g.poly([(ax + 16, ay + 19), (ax + 122, ay + 19), (ax + 122, ay + 45),
            (ax + 102, ay + 45), (ax + 96, ay + 39), (ax + 34, ay + 39), (ax + 16, ay + 43)],
           fill=C['retfill'], stroke=C['ret'], sw=1.6)
    g.text(ax + 69, ay + 34, 'Reused plinth', size=11.4, weight=700, fill=C['ret'], anchor='middle')
    g.rect(ax + 122, ay + 19, 294, 17, fill=C['basefill'], stroke=C['primary'], sw=1.6)
    g.text(ax + 269, ay + 32, '3/4" 1×10 pine base (square-butt)', size=11.5, weight=700, fill=C['primary'], anchor='middle')
    g.text(ax + 128, ay + 55, 'Clean 1/8"–3/8" step-back reveal against thicker plinth edge', size=11.5, fill=C['fg'])

    # Case B: Moulded Edwardian casing outer edge is thinner or flush (5/8" to 3/4") -> Back-chamfer / 45° return
    bx, by = 22, 156
    g.text(bx, by - 8, 'Case B: Moulded casing edge is flush or thinner (5/8"–3/4")', size=12.0, weight=700, fill=C['open'])
    g.rect(bx, by, 430, 13, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.0)
    g.rect(bx, by + 13, 430, 6, fill='#eceee9', stroke=C['fg'], sw=1.0)
    g.poly([(bx + 16, by + 19), (bx + 122, by + 19), (bx + 122, by + 31),
            (bx + 100, by + 38), (bx + 38, by + 38), (bx + 16, by + 33)],
           fill=C['retfill'], stroke=C['ret'], sw=1.6)
    g.text(bx + 69, by + 33, 'Moulded casing', size=11.2, weight=700, fill=C['ret'], anchor='middle')
    g.poly([(bx + 122, by + 19), (bx + 416, by + 19), (bx + 416, by + 36),
            (bx + 132, by + 36), (bx + 122, by + 29)],
           fill=C['basefill'], stroke=C['primary'], sw=1.6)
    g.text(bx + 272, by + 32, '3/4" 1×10 pine base (45° eased chamfer)', size=11.5, weight=700, fill=C['primary'], anchor='middle')

    g.text(18, 240, '• Check reused casing thickness on site before cutting baseboard.', size=12.0)
    g.text(18, 258, '• Eased 45° chamfer prevents a square board corner sticking past', size=12.0)
    g.text(18, 274, '  a sculpted Edwardian edge. Prime fresh wood cut ends before nailing.', size=12.0, weight=700, fill=C['open'])

    # DETAIL 2 (Top Right): Inside-Corner Meeting at Reused Edwardian Doorway Casing (Southwest Rear Door / West Nook)
    g.text(506, 24, 'Detail 2 · Inside Corner at Reused Southwest Door Casing', size=13.0, weight=700, fill=C['ret'])
    g.text(506, 41, 'Top-down corner plan at 0" South end of West Rear-Door Nook', size=12.0, fill=C['muted'])

    cx, cy = 532, 72
    # West Nook framing + drywall (vertical on left) and South wall framing + drywall (horizontal on bottom)
    g.rect(cx, cy, 16, 134, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.0)
    g.rect(cx + 16, cy, 7, 127, fill='#eceee9', stroke=C['fg'], sw=1.0)
    g.rect(cx, cy + 127, 256, 16, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.0)
    g.rect(cx + 23, cy + 120, 233, 7, fill='#eceee9', stroke=C['fg'], sw=1.0)

    # Reused South-wall Edwardian rear-door casing sitting on South drywall (projects ~18px north into Nook)
    g.poly([(cx + 23, cy + 102), (cx + 122, cy + 102), (cx + 122, cy + 120), (cx + 23, cy + 120)],
           fill=C['retfill'], stroke=C['ret'], sw=1.7)
    g.text(cx + 132, cy + 114, 'Reused South rear-door Edwardian casing', size=11.8, weight=700, fill=C['ret'])

    # First 1x3 vertical batten on West Nook scribed cleanly against face of reused South casing
    g.rect(cx + 23, cy + 44, 14, 58, fill=C['newfill'], stroke=C['primary'], sw=1.6)
    g.line(cx + 37, cy + 84, cx + 104, cy + 84, stroke=C['primary'], sw=1.1)
    g.text(cx + 110, cy + 87, '1×3 batten & base scribed to casing face', size=11.8, weight=700, fill=C['primary'])

    # 1-1/2" proud 1x2 wainscot cap with 45° mitered self-return stopping 1/8" north of casing face
    g.poly([(cx + 23, cy + 12), (cx + 51, cy + 12), (cx + 51, cy + 72), (cx + 23, cy + 100)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.line(cx + 51, cy + 42, cx + 104, cy + 42, stroke=C['crown'], sw=1.1)
    g.text(cx + 110, cy + 40, '1-1/2" proud cap: 45° mitered self-return', size=11.8, weight=700, fill=C['crown'])
    g.text(cx + 110, cy + 56, 'stops 1/8" shy of Edwardian casing face', size=11.5, fill=C['crown'])

    g.text(506, 236, '• Confirm reused South rear-door casing is set first, then tape clear Nook span.', size=11.8)
    g.text(506, 253, '• Never square-butt a 1-1/2" proud cap into historic casing: a 45° returned', size=11.8)
    g.text(506, 269, '  end closes the cap (and any under-cap base cap) cleanly off the door.', size=11.8, weight=700, fill=C['lock'])

    # DETAIL 3 (Bottom Left): Wainscot Cap Flush with 36" Countertop & Snip-Fit PVC Edwardian Trim
    g.text(18, 324, 'Detail 3 · Cap Flush at Counter + Snip-Fit White PVC Base Cap & Cove', size=13.0, weight=700, fill=C['primary'])
    g.text(18, 341, 'North wall elevation at 25-1/2" counter nose (amber: waterproof white PVC)', size=11.8, fill=C['muted'])
    kx, ky = 38, 382
    g.rect(kx, ky + 16, 146, 118, fill=C['cabfill'], stroke=C['cab'], sw=1.4)
    g.rect(kx, ky, 162, 16, fill=C['stonefill'], stroke=C['fg'], sw=1.6)
    g.text(kx + 76, ky + 64, 'Range-right 18" base', size=12.0, weight=700, anchor='middle')
    g.text(kx + 76, ky + 82, 'Installed counter: 36" AFF', size=11.8, anchor='middle')
    wx0 = kx + 166
    g.rect(wx0, ky, 220, 10, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(wx0, ky + 10, 220, 42, fill=C['railfill'], stroke=C['primary'], sw=1.5)
    g.rect(wx0, ky + 10, 220, 15, fill=C['opensoft'], stroke=C['open'], sw=1.3)
    g.rect(wx0, ky + 52, 32, 82, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.rect(wx0 + 32, ky + 52, 188, 10, fill=C['opensoft'], stroke=C['open'], sw=1.25)
    g.rect(wx0 + 32, ky + 62, 10, 72, fill=C['opensoft'], stroke=C['open'], sw=1.25)
    g.line(wx0 + 32, ky + 52, wx0 + 42, ky + 62, stroke=C['open'], sw=1.1)
    g.text(wx0 + 114, ky + 22, 'PVC base cap #209629 under cap', size=11.3, weight=700, fill=C['open'], anchor='middle')
    g.text(wx0 + 114, ky + 43, '1×4 Top Rail (31-3/4"–35-1/4")', size=11.8, weight=700, fill=C['primary'], anchor='middle')
    g.text(wx0 + 132, ky + 92, '45° PVC cove-bead #999424', size=11.5, weight=700, fill=C['open'], anchor='middle')
    g.text(wx0 + 132, ky + 108, '(snip to fit w/ miter snips)', size=11.5, fill=C['muted'], anchor='middle')
    g.line(kx, ky, wx0 + 224, ky, stroke=C['crimson'], sw=1.2, dash='6 3')
    g.text(wx0 + 108, ky - 8, 'Continuous laser line flush with installed counter', size=12.0, weight=700, fill=C['crimson'], anchor='middle')
    g.text(18, 536, '• Leave 1/8" flexible caulk joint where 1×2 cap & PVC base cap meet counter.', size=11.8)
    g.text(18, 553, '• 1×10 pine baseboard runs under counter overhang to butt 24" cabinet side.', size=11.8)
    g.text(18, 570, '• At Step outside corner (range side), wrap rail, cap & PVC base cap at 45°.', size=11.8)

    # DETAIL 4 (Bottom Right): 3-5/8" White PVC Ceiling Crown 45° Self-Returns at 8-5/8" Range-Hood Shroud
    g.text(506, 324, 'Detail 4 · White PVC Crown 45° Self-Returns at 8-5/8" Hood Shroud', size=13.0, weight=700, fill=C['crown'])
    g.text(506, 341, 'Top-down ceiling plan on West range wall (1/2" service clearance each side)', size=12.0, fill=C['muted'])
    hx, hy = 524, 382
    g.rect(hx, hy, 408, 18, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(hx, hy + 18, 408, 7, fill='#eceee9', stroke=C['stone'], sw=1.1)
    sw_px, sd_px = 88.0, 72.0
    sx0 = hx + 204 - sw_px / 2
    g.rect(sx0, hy + 25, sw_px, sd_px, fill='#dfe5e8', stroke=C['fg'], sw=1.8)
    g.text(hx + 204, hy + 52, '8-5/8" wide', size=12.0, weight=700, anchor='middle')
    g.text(hx + 204, hy + 67, '× 7-1/2" deep', size=11.5, anchor='middle')
    g.text(hx + 204, hy + 82, 'Hood shroud', size=11.8, fill=C['muted'], anchor='middle')
    cp = 31.0
    lx1 = sx0 - 7.0
    rx0 = sx0 + sw_px + 7.0
    g.poly([(hx, hy + 25), (lx1, hy + 25), (lx1 - cp, hy + 25 + cp), (hx, hy + 25 + cp)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.poly([(lx1, hy + 25), (lx1, hy + 25 + cp), (lx1 - cp, hy + 25 + cp)],
           fill='#ffffff', stroke=C['crown'], sw=1.5)
    g.poly([(rx0, hy + 25), (hx + 408, hy + 25), (hx + 408, hy + 25 + cp), (rx0 + cp, hy + 25 + cp)],
           fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.poly([(rx0, hy + 25), (rx0 + cp, hy + 25 + cp), (rx0, hy + 25 + cp)],
           fill='#ffffff', stroke=C['crown'], sw=1.5)
    g.text(hx + 66, hy + 45, 'Left crown (28-5/16")', size=12.0, weight=700, fill=C['crown'], anchor='middle')
    g.text(hx + 342, hy + 45, 'Right crown (28-5/16")', size=12.0, weight=700, fill=C['crown'], anchor='middle')

    g.text(506, 534, '• Stop both PVC crown runs 1/2" clear of the 8-5/8" hood shroud.', size=12.0)
    g.text(506, 551, '• Waterproof cellular PVC (#443055) resists cooking steam right out', size=12.0, weight=700, fill=C['open'])
    g.text(506, 567, '  of the box (skip shellac; pre-drill or pin 45° return tips cleanly).', size=12.0)
    g.text(506, 584, '• Cope inside room corners; 45° outside miter at Step corner.', size=12.0)
    return g.render()


def svg_stick_cut_maps() -> str:
    w, h = 980, 356
    g = Svg(w, h, 'svg-s8-sticks', 'Kerf-aware stick cut maps for 6 x 12-ft PVC ceiling crown, 12 x 8-ft flat boards, and 11 x 8-ft PVC Edwardian trim')

    g.text(14, 19, 'A. Part 2: 3-5/8" White PVC Ceiling Crown (#443055) — 6 × 12-ft (144") sticks (1 scarf on 147" South wall)', size=12.5, weight=700, fill=C['crown'])
    s12 = 2.60
    ox1 = 74
    crown_sticks = [
        ('Stick 1', [(118.0, 'North wall 118"')], '25-1/2" left (cut 1 hood return tip)'),
        ('Stick 2', [(128.0, 'East wall 128"')], '15-1/2" left (cut 2nd hood return tip)'),
        ('Stick 3', [(62.0, 'West nook 62"'), (37.0, 'Step 37"'), (37.0, 'Range L 37"')], '7-1/2" left'),
        ('Stick 4', [(108.0, 'South Part A 108" (45° scarf)'), (34.0, 'Range R 34"')], '1-1/2" left'),
        ('Stick 5', [(43.0, 'South Part B 43"')], '100-1/2" left'),
        ('Stick 6', [], '144" full 12-ft spare stick'),
    ]
    for i, (sname, cuts, rem_txt) in enumerate(crown_sticks):
        yy = 27 + i * 24
        g.text(14, yy + 14, sname, size=11.6, weight=700)
        g.rect(ox1, yy, 144 * s12, 18, fill='#f1f3f2', stroke=C['border'], sw=1.1)
        cur = 0.0
        for clen, clbl in cuts:
            g.rect(ox1 + cur * s12, yy, clen * s12 - 1.5, 18, fill=C['crownfill'], stroke=C['crown'], sw=1.3)
            fs_c = 11.0 if clen < 45 else 11.6
            g.text(ox1 + (cur + clen / 2) * s12, yy + 13.5, clbl, size=fs_c, weight=700, fill=C['crown'], anchor='middle')
            cur += clen + 0.125
        if not cuts:
            g.text(ox1 + 72 * s12, yy + 13.5, rem_txt, size=11.5, fill=C['muted'], italic=True, anchor='middle')
        else:
            g.text(ox1 + 144 * s12 + 10, yy + 13.5, rem_txt, size=11.5, fill=C['muted'])

    g.text(14, 189, 'B. Part 3 Flat Boards (12 × 8-ft) + Part 1 Snip-Fit White PVC Ornate Trim (11 × 8-ft) — Skip Table-Saw Ripping', size=12.5, weight=700, fill=C['primary'])
    s8 = 1.62
    st4 = [(22.5, ''), (22.5, ''), (22.5, ''), (22.5, '')]
    mdf_rows = [
        ('1×3 Battens #5949 (3)', [st4, st4, []], '4 × 22-1/2" pcs', 'Sticks 1 & 2: 8 battens. Stick 3: full spare'),
        ('1×4 Top Rail #6093 (3)', [[(89.875, 'North 89-7/8"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')], [(22.5, '')]], '', 'Stick 3: 22-1/2" Nook corner batten'),
        ('1×2 Flat Cap #5733 (3)', [[(89.875, 'North 89-7/8"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')], []], '', 'Stick 3: 45° return tips + spare'),
        ('1×10 Pine Base #6841438 (3)', [[(91.5, 'North 91-1/2"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')], [(43.0, 'East 43"')]], '', 'Stock 9-1/4" width (fridge+pier 43")'),
        ('PVC Base Cap #209629 (3)', [[(89.875, 'North 89-7/8"')], [(60.5, 'Nook 60-1/2"'), (33.0, 'Step 33"')], []], '', 'Snip w/ 45° miter snips; flush under cap'),
        ('PVC Cove-Bead #999424 (8)', [[(80.0, '3 North horiz.')], [(80.0, '3 North horiz.')], [(90.0, '4 × 22-1/2" vert.')]], '', 'Sticks 1–7: 24 pcs (6 boxes). Stick 8: spare'),
    ]
    for i, (rname, sticks, span_lbl, note_txt) in enumerate(mdf_rows):
        yy = 198 + i * 26
        is_pvc = 'PVC' in rname
        g.text(14, yy + 14, rname, size=11.4, weight=700, fill=C['open'] if is_pvc else C['fg'])
        for k, cuts in enumerate(sticks):
            bx = 186 + k * (96 * s8 + 8)
            g.rect(bx, yy, 96 * s8, 18, fill='#f1f3f2', stroke=C['border'], sw=1.1)
            cur = 0.0
            for clen, clbl in cuts:
                fillc = C['opensoft'] if is_pvc else (C['basefill'] if 'Base' in rname else C['newfill'])
                strkc = C['open'] if is_pvc else (C['base'] if 'Base' in rname else C['primary'])
                g.rect(bx + cur * s8, yy, clen * s8 - 1.2, 18, fill=fillc, stroke=strkc, sw=1.3)
                if clbl:
                    fs_b = 10.9 if clen < 45 else 11.3
                    g.text(bx + (cur + clen / 2) * s8, yy + 13.5, clbl, size=fs_b, weight=700, fill=strkc, anchor='middle')
                cur += clen + 0.125
            if not cuts:
                g.text(bx + 48 * s8, yy + 13.5, 'Spare 8-ft', size=11.2, fill=C['muted'], italic=True, anchor='middle')
            elif span_lbl:
                g.rect(bx + 45 * s8 - 46, yy + 2.5, 92, 13, fill='#ffffff', rx=2, op=0.88)
                g.text(bx + 45 * s8, yy + 13.0, span_lbl, size=11.2, weight=700, fill=C['primary'], anchor='middle')
            elif i == 1 and k == 2:
                g.text(bx + 26 * s8, yy + 13.5, '22-1/2" corner', size=11.0, weight=700, fill=C['primary'])
        g.text(186 + 3 * (96 * s8 + 8) + 2, yy + 13.5, note_txt, size=11.3, fill=C['open'] if is_pvc else C['fg'])
    return g.render()


CSS = r"""
:root {
  --fg: #1d2326;
  --muted: #535e63;
  --border: #cfd6d4;
  --primary: #1f5f7a;
  --crown: #2b4c65;
  --surface: #f5f6f4;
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
  line-height: 1.32;
}
.sheet {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  width: 1056px;
  height: 815px;
  padding: 18px 24px 12px;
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
  height: 708px;
  overflow: hidden;
}
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
  height: 708px;
}
.grid-elev {
  display: grid;
  grid-template-columns: 608px 1fr;
  gap: 16px;
  height: 708px;
}
.grid-elev-east {
  display: grid;
  grid-template-columns: 616px 1fr;
  gap: 14px;
  height: 708px;
}
.col {
  min-width: 0;
  overflow: hidden;
}
h1 {
  font-size: 15.5pt;
  font-weight: 800;
  line-height: 1.18;
  margin: 0 0 6px;
  color: var(--primary);
}
h2 {
  font-size: 12pt;
  font-weight: 700;
  line-height: 1.22;
  margin: 0 0 7px;
  padding-bottom: 3px;
  border-bottom: 1.5px solid var(--primary);
  color: var(--primary);
}
p {
  font-size: 10pt;
  line-height: 1.3;
  margin: 0 0 7px;
}
ul, ol {
  margin: 0 0 7px;
  padding-left: 19px;
}
li {
  font-size: 10pt;
  line-height: 1.28;
  margin-bottom: 4px;
}
.box {
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  background: var(--surface);
  border-radius: 5px;
  padding: 8px 10px;
  margin-bottom: 9px;
}
.box.lock { border-left-color: var(--lock); background: var(--lock-soft); }
.box.open { border-left-color: var(--open); background: var(--open-soft); }
.box.hold { border-left-color: var(--crimson); background: var(--crimson-soft); }
.box-t {
  font-size: 10.5pt;
  font-weight: 700;
  margin-bottom: 4px;
}
.note {
  font-size: 10pt;
  line-height: 1.28;
  margin-bottom: 5px;
}
.note:last-child { margin-bottom: 0; }
.badge {
  display: inline-block;
  font-size: 9pt;
  font-weight: 700;
  line-height: 1.05;
  padding: 2px 5px;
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
  line-height: 1.24;
}
.caption {
  color: var(--muted);
  margin-top: 6px;
}
.svg-wrap {
  border: 1px solid var(--border);
  border-radius: 5px;
  padding: 2px;
  background: #ffffff;
  display: inline-block;
}
.photo-grid-6 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px 11px;
  margin-top: 5px;
}
.photo-card {
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 6px 8px;
  background: #fbfcfa;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.photo-frame {
  width: 100%;
  height: 138px;
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: 4px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 3px;
}
.photo-frame img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
}
.photo-meta h3 {
  font-size: 9.8pt;
  font-weight: 700;
  color: var(--primary);
  margin: 0 0 2px;
  line-height: 1.18;
}
.photo-meta p {
  font-size: 8.9pt;
  line-height: 1.24;
  margin: 0;
  color: var(--fg);
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 4px 0 9px;
}
th, td {
  text-align: left;
  padding: 5px 7px;
  font-size: 10pt;
  line-height: 1.25;
  vertical-align: top;
}
table.compact-tbl { margin: 3px 0 6px; }
table.compact-tbl th, table.compact-tbl td {
  padding: 3.5px 6px;
  font-size: 9.3pt;
  line-height: 1.2;
}
ol.compact-list { margin: 0; padding-left: 18px; }
ol.compact-list li {
  font-size: 9.4pt;
  line-height: 1.22;
  margin-bottom: 2.5px;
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
  grid-template-columns: 124px 1fr 246px 176px 86px;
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
.tb-sid { font-size: 12pt; font-weight: 800; line-height: 1.22; color: var(--primary); white-space: nowrap; }
.tb-pg { color: var(--muted); }
@media screen {
  body { background: #7d8386; }
  .sheet { margin: 14px auto; box-shadow: 0 1px 8px rgba(0,0,0,.45); }
}
"""


def build_sheets() -> str:
    sheets_meta = [
        ('Overview, 3-Part Lowe’s System & Sheet Index',
         '3 open wainscot walls · fridge baseboard · 6 PVC crown runs',
         'Pre-drywall crown blocking check', 'Overview and index', None),
        ('Real-Life Moulding Profiles & 3-Part System',
         'Waterproof PVC ornate trim & crown + S4S flat boards',
         'Real-life style reference photos', 'Whole uncropped photos', None),
        ('Kitchen Floor & Ceiling Crown Plan',
         'Southeast 0 in. origin · 3 wainscot walls · 6 crown runs',
         'New 1/2 in. ceiling drywall', 'Equal X and Y scale', None),
        ('Vertical Sections: 3-Part Wainscot & PVC Crown',
         '36 in. 3-part wainscot + 3-5/8 in. white PVC crown',
         'Confirm ~3/4 in. floor buildup', 'Enlarged cross-sections', None),
        ('Open Wall 1: North Wall (89-7/8" Wainscot)',
         'Facing North · Left: West corner · Right: Northeast corner',
         'Set cap flush to countertop', '1/2 in. per 1 ft at 100% print', 'KN'),
        ('Open Walls 2 & 3: Step (31-1/2") & West Nook',
         'Facing North on Step · Facing West on Nook · Equal scale',
         'Check reused rear-door casing', '1/2 in. per 1 ft at 100% print', 'KW_NOOK'),
        ('East Refrigerator Wall & South/West Crown',
         'Facing East · 9-1/4" fridge base · Dining Subpanel zone',
         'Subpanel zone 13–27-1/2 in. north', '1/2 in. per 1 ft at 100% print', 'KE'),
        ('Details 1 to 4: Reused Edwardian Casings & Hood',
         'Reused door casings, countertop nose & 8-5/8 in. shroud',
         'Snip PVC w/ 45° miter snips', 'Shop details: sizes as written', None),
        ('Stick Cut Maps, Fasteners & Sealing Rules',
         '6 × 12-ft PVC crown + 12 × 8-ft boards + 11 × 8-ft PVC',
         'Mechanical fasteners only', 'Cut bars by stick', None),
        ('SF Lowe’s #3095 Takeoff, Checklist & Sequence',
         'Verified Lowe’s Item #s, 10 tape checks & 7-step order',
         'Fill ____ tape blanks before cuts', 'Lowe’s #3095 takeoff', None),
    ]
    total_pg = len(sheets_meta)

    idx_rows = ''.join(
        f'<tr><td><strong>Sheet {i}</strong></td><td>{esc(t)}</td></tr>'
        for i, (t, *_rest) in enumerate(sheets_meta, start=1)
    )

    bodies: list[str] = []

    # --- SHEET 1: OVERVIEW, 3-PART EASY-INSTALL LOWE'S SYSTEM & SHEET INDEX ---
    bodies.append(
        '<div class="grid-2">'
        '<div class="col">'
        '<h1>Kitchen 3-Part Easy-Install Wainscot &amp; PVC Crown Plan</h1>'
        '<p>Kitchen-only Builder Plan using verified <strong>SF Lowe’s #3095</strong> stock across the <strong>3 open-wall wainscot sections</strong>, <strong>fridge baseboard</strong>, <strong>6 ceiling crown runs</strong>, and <strong>reused Edwardian doorway casings</strong>.</p>'
        '<div class="box lock"><div class="box-t">Locked Scope &amp; 3-Part Easy-Install Lowe’s System</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>Only 3 Open Walls Get 36" Wainscot:</strong> cap meets the installed counter flush (36" AFF target) on the <strong>North wall (89-7/8")</strong>, <strong>Step return (31-1/2")</strong>, and <strong>West nook (59-3/4", 2 equal bays)</strong>.</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>Fridge &amp; Pier Baseboard Only (Sheet 7):</strong> Haier QJS15HYRFS requires a 2" rear air gap — put <strong>no 36" wainscot</strong> behind the fridge or 14-1/2" pier; run <strong>9-1/4" × 3/4" 1×10 pine baseboard (42-1/2")</strong> continuously inside the air gap.</div>'
        f'<div class="note">{badge("lock", "PART 1 · PVC")} <strong>Snip-Fit White PVC Ornate Edwardian Trim:</strong> <strong>11/16"×1-1/8" PVC base cap (#209629, 3 sticks)</strong> flush under the 1×2 cap + <strong>5/16"×3/4" PVC cove-bead (#999424, 8 sticks)</strong> cut at the wall with handheld <strong>45° miter snips (#5300902)</strong>. Waterproof PVC needs skip-shellac prep.</div>'
        f'<div class="note">{badge("lock", "PART 2 · PVC")} <strong>Lightweight 12-ft White PVC Crown (#443055, 6 sticks):</strong> 3-5/8" waterproof cellular PVC crown hangs 1-person overhead and resists range cooking steam without shellac.</div>'
        f'<div class="note">{badge("lock", "PART 3 · S4S")} <strong>Off-the-Shelf Flat Boards (Skip Table-Saw Ripping):</strong> stock <strong>1×10 (9-1/4") primed pine base (#6841438, 3 sticks)</strong> resists mop water + primed MDF S4S <strong>1×3 battens (#5949, 22-1/2")</strong>, <strong>1×4 rail/corner (#6093)</strong>, and <strong>1×2 cap (#5733)</strong>.</div>'
        '</div>'
        '</div>'
        '<div class="col">'
        '<div class="box hold"><div class="box-t">Pre-Drywall Holds, Casings &amp; Measurement Rules</div>'
        f'<div class="note">{badge("hold", "HOLD")} <strong>Open-Ceiling Crown Blocking &amp; Dining Subpanel Zone:</strong> install flat 2×4 crown blocking between parallel joists before hanging 1/2" ceiling drywall. Over East <strong>13" to 27-1/2" north</strong> (Dining Subpanel), nail crown upward into ceiling blocking only.</div>'
        f'<div class="note">{badge("lock", "LOCKED")} <strong>Reused Original Edwardian Door Casings:</strong> all new Kitchen trim meets reused sculpted Edwardian casings at the Southwest rear door and Northeast hallway opening (Details 1 &amp; 2 on Sheet 8).</div>'
        f'<div class="note">{badge("prop", "OPEN")} <strong>Heights &amp; Approximate Device Spots:</strong> heights marked <strong>AFF</strong> add ~3/4" floor buildup off bare subfloor. Low outlets and the entry dimmer switch are <strong>approximate (not set)</strong> — check boxes on site so battens stay clear.</div>'
        '<div class="note"><strong>Separate Range Wall Scope:</strong> West range-wall tile and stone ledge live in their separate range wall plan (on hold); this plan covers the two 28-5/16" ceiling crown runs flanking the 8-5/8" hood shroud.</div>'
        '</div>'
        '<h2>Sheets in This Kitchen Set</h2>'
        f'<table><thead><tr><th style="width:20%">Sheet</th><th>Contents</th></tr></thead><tbody>{idx_rows}</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 2: REAL-LIFE MOULDING PROFILES & FINISHED LOOK ---
    p_bb = PHOTOS['finished_board_and_batten']
    p_edw = PHOTOS['ornate_edwardian_cove_boxes']
    p_bc = PHOTOS['primed_basecap_cove_bead']
    p_s4s = PHOTOS['primed_mdf_s4s_board']
    p_crn = PHOTOS['primed_mdf_4in_crown']
    p_ret = PHOTOS['installed_crown_return']
    bodies.append(
        '<div class="body">'
        '<h2>Real-Life Moulding Profiles &amp; 3-Part Easy-Install Lowe’s System</h2>'
        '<p style="margin:0 0 4px">Real photographs showing the flat board framework, <strong>snip-fit waterproof white PVC Edwardian base cap &amp; box cove-bead</strong>, and <strong>white PVC Colonial ceiling crown</strong> (style and profile reference photos, not Unit 4 camera photos).</p>'
        '<div class="photo-grid-6">'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_bb["data_uri"]}" alt="Finished half-wall board-and-batten wainscot with flat ledge cap"></div>'
        '<div class="photo-meta"><h3>1. Flat Board Framework (Part 3)</h3>'
        '<p>Stock <strong>9-1/4" 1×10 pine base (#6841438)</strong>, vertical <strong>1×3 MDF battens (#5949)</strong>, <strong>1×4 rail (#6093)</strong>, and <strong>1×2 flat cap (#5733)</strong> flush w/ counter.</p></div></div>'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_edw["data_uri"]}" alt="Close-up of white wainscoting with 45-degree mitered cove-bead trim inside the boxes"></div>'
        '<div class="photo-meta"><h3>2. Snip-Fit PVC Box Cove (Part 1B)</h3>'
        '<p><strong>Royal 5/16"×3/4" White PVC Cove-Bead (#999424):</strong> snips at 45° right at the wall with handheld miter snips (#5300902) inside all 6 boxes.</p></div></div>'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_bc["data_uri"]}" alt="White Edwardian PVC base-cap and cove-bead moulding profile"></div>'
        '<div class="photo-meta"><h3>3. Flush PVC Base Cap (Part 1A)</h3>'
        '<p><strong>Royal 11/16"×1-1/8" White PVC Base Cap (#209629):</strong> nails onto the 1×4 rail face 1/16" shy/flush under the 3/4" overhang of the 1×2 cap.</p></div></div>'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_s4s["data_uri"]}" alt="Factory-primed white square-edge S4S board stock"></div>'
        '<div class="photo-meta"><h3>4. Off-the-Shelf S4S Flat Boards</h3>'
        '<p>Skip table-saw ripping: <strong>1×10 pine base</strong> comes 9-1/4" wide off the rack; brush shellac only on quick crosscut ends of 1×2, 1×3 &amp; 1×4 MDF.</p></div></div>'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_crn["data_uri"]}" alt="White Colonial ceiling crown moulding and cross-section profile"></div>'
        '<div class="photo-meta"><h3>5. 12-ft White PVC Crown (Part 2)</h3>'
        '<p><strong>Royal 3-5/8"×12-ft White PVC Crown (#443055):</strong> feather-light 1-person overhead hang across all 6 walls; waterproof near cooking steam.</p></div></div>'
        '<div class="photo-card">'
        f'<div class="photo-frame"><img src="{p_ret["data_uri"]}" alt="Installed white Colonial ceiling crown showing a 45-degree mitered self-return end and coped inside corner"></div>'
        '<div class="photo-meta"><h3>6. Installed Crown: 45° Return &amp; Cope</h3>'
        '<p>Finished white crown showing a <strong>45° mitered self-return end</strong> (used <strong>1/2" clear on both sides of the 8-5/8" hood shroud</strong>) and coped corner.</p></div></div>'
        '</div>'
        '<div class="box lock" style="margin-top:7px"><div class="box-t">' + f'{badge("lock", "EASY-INSTALL")} ' + 'Why This 3-Part Lowe’s System Cuts Labor &amp; Material Prep in Half</div>'
        '<p style="margin:0"><strong>1) Skip table-saw ripping:</strong> stock 1×10 primed pine (#6841438) is already 9-1/4" tall and mop-proof at floor level. <strong>2) Snip ornate trim by hand:</strong> white cellular PVC base cap (#209629) and box cove-bead (#999424) cut cleanly with handheld 45° miter snips. <strong>3) Skip shellac on all PVC:</strong> crown, base cap, and cove-bead are solid waterproof PVC.</p></div>'
        '</div>'
    )

    # --- SHEET 3: KITCHEN FLOOR & CEILING CROWN PLAN ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_kitchen_floor_plan()}</div></div>'
        '<div class="col">'
        '<h2>Kitchen Wall-by-Wall Trim &amp; Crown Summary</h2>'
        '<table><thead><tr><th style="width:22%">Wall</th><th style="width:28%">Wainscot / Base</th><th>3-5/8" PVC Ceiling Crown &amp; Fit Notes</th></tr></thead><tbody>'
        '<tr><td><strong>1. North wall</strong><br>(115-1/2")</td><td>36" wainscot<br><strong>89-7/8"</strong> (3 bays)</td><td><strong>115-1/2"</strong> unbroken 12-ft stick (coped). Base runs 91-1/2" to 24" cabinet; cap butts counter nose.</td></tr>'
        '<tr><td><strong>2. Step return</strong><br>(31-1/2")</td><td>36" wainscot<br><strong>31-1/2"</strong> (1 bay)</td><td><strong>31-1/2"</strong> crown wrapping 90° outside corner. Rail, cap, PVC base cap &amp; base end in 45° range return.</td></tr>'
        '<tr><td><strong>3. West nook</strong><br>(59-3/4")</td><td>36" wainscot<br><strong>59-3/4"</strong> (2 bays)</td><td><strong>59-3/4"</strong> crown (coped). Scribe batten &amp; 45° self-return cap at reused Southwest door casing.</td></tr>'
        '<tr><td><strong>East wall</strong><br>(126-1/4")</td><td>9-1/4" base only<br><strong>42-1/2"</strong> (fridge+pier)</td><td><strong>126-1/4"</strong> unbroken 12-ft stick. Ceiling-only nails over Dining Subpanel (13"–27-1/2" north).</td></tr>'
        '<tr><td><strong>South wall</strong><br>(147")</td><td>Cabinets &amp; door<br>(no wainscot)</td><td><strong>147"</strong> PVC crown (1 clean 45° scarf over ceiling blocking); 14-13/16" clear above 104-1/16" window head.</td></tr>'
        '<tr><td><strong>West range</strong><br>(66-1/4")</td><td>Range &amp; two bases<br>(no wainscot)</td><td><strong>Two 28-5/16"</strong> waterproof PVC crown runs ending in 45° self-returns 1/2" off 8-5/8" hood shroud.</td></tr>'
        '</tbody></table>'
        '<div class="box lock"><div class="box-t">Pre-Drywall Open-Joist Ceiling Crown Blocking</div>'
        '<p>Before hanging new 1/2" ceiling drywall on the demoed Kitchen ceiling, install flat <strong>2×4 wood blocking</strong> flush with joist bottoms along walls parallel to joists, over the East Dining Subpanel strip (13"–27-1/2" north), and at both hood-shroud crown return points (24"–42" north of step).</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 4: VERTICAL SECTIONS ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_vertical_sections()}</div>'
        '<div class="grid-2" style="height:auto;margin-top:8px">'
        f'<div class="box lock" style="margin:0"><div class="box-t">{badge("lock", "LOCKED")} 36" Counter-Flush 3-Part Stack</div>'
        '<p><strong>9-1/4"</strong> stock 1×10 primed pine base (#6841438) + <strong>22-1/2"</strong> 1×3 MDF battens (#5949) + <strong>3-1/2"</strong> 1×4 MDF rail (#6093) + <strong>3/4"×1-1/2"</strong> 1×2 MDF cap (#5733), stacking to <strong>36" AFF</strong>. Tuck <strong>11/16"×1-1/8" PVC base cap (#209629)</strong> flush under the cap lip and snip <strong>5/16"×3/4" PVC cove-bead (#999424)</strong> inside all 6 boxes.</p></div>'
        '<div class="box open" style="margin:0"><div class="box-t">Fast Edge Prep &amp; Ceiling Crown Drop</div>'
        '<p>Waterproof cellular PVC crown (#443055), base cap (#209629), and cove-bead (#999424) need <strong>skip-shellac prep</strong> — just wipe clean and paint. Brush <strong>2 coats shellac primer</strong> only on the quick crosscut ends of the 1×2, 1×3, and 1×4 MDF boards, and caulk the pine baseboard-to-floor joint (#553856).</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 5: OPEN WALL 1 — NORTH WALL ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_north_wall()}</div></div>'
        '<div class="col">'
        '<h2>Open Wall 1: North Wall (89-7/8" Wainscot)</h2>'
        '<div class="box lock"><div class="box-t">3 Equal Bays Flush With Countertop</div>'
        '<p style="margin:0">Cap meets the 25-1/2" counter nose flush (<strong>1/8" caulk joint</strong>). Range counter outlets stay on the West wall, leaving North drywall clean.</p>'
        '</div>'
        '<table class="compact-tbl"><thead><tr><th>Part</th><th class="num">Measurement</th><th>Placement &amp; Lowe’s #3095 Rule</th></tr></thead><tbody>'
        '<tr><td><strong>1×10 Pine Base</strong></td><td class="num">91-1/2" long<br>0"–9-1/4" AFF</td><td>Stock 9-1/4" (#6841438); runs under counter overhang to 24" cabinet side.</td></tr>'
        '<tr><td><strong>Four Battens</strong></td><td class="num">25-5/8", 54-3/4",<br>83-7/8", 113" east</td><td>1×3 (2-1/2" × 22-1/2") primed MDF (#5949); west edges from NW corner.</td></tr>'
        '<tr><td><strong>Three Bays</strong></td><td class="num">26-5/8" wide<br>22-1/2" tall</td><td>Smooth Level 5 painted bays; absorb small tape variance in Bay 2.</td></tr>'
        '<tr><td><strong>PVC Ornate Trim</strong></td><td class="num">89-7/8" base cap<br>+ 3 box frames</td><td>#209629 PVC base cap flush under 1×2 cap + #999424 45°-snipped cove-bead.</td></tr>'
        '<tr><td><strong>Low Outlet</strong></td><td class="num">Approx. spot<br>(not set)</td><td><strong>Approximate, not set:</strong> low outlet (~13-1/2" AFF); check box clears battens &amp; PVC cove.</td></tr>'
        '<tr><td><strong>Entry Switch</strong></td><td class="num">Approx. spot<br>(not set)</td><td><strong>Approximate, not set:</strong> 2-gang dimmers near NE corner (~48" AFF), above 36" cap.</td></tr>'
        '<tr><td><strong>PVC Crown</strong></td><td class="num">115-1/2" span<br>118-7/8"–121-1/2"</td><td>Unbroken 12-ft stick of 3-5/8" white PVC crown (#443055, coped).</td></tr>'
        '</tbody></table>'
        '<div class="box open"><div class="box-t">Field Tape Check Before Cutting</div>'
        '<p style="margin:0">Once counter is set, tape counter depth (____ in.) and remaining clear North wall (____ in.), then divide into 3 equal bays.</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 6: OPEN WALLS 2 & 3 — STEP RETURN & WEST REAR-DOOR NOOK ---
    bodies.append(
        '<div class="grid-elev">'
        f'<div class="col"><div class="svg-wrap">{svg_step_and_nook()}</div></div>'
        '<div class="col">'
        '<h2>Open Walls 2 &amp; 3: Step Return &amp; West Nook</h2>'
        '<table class="compact-tbl"><thead><tr><th>Element</th><th class="num">Measurement</th><th>Layout &amp; Joinery Rule</th></tr></thead><tbody>'
        '<tr><td><strong>Step Return Bay</strong></td><td class="num">25-3/4" wide<br>22-1/2" tall</td><td>Nook wainscot runs into inside corner (3/4" thick); Step butts its face so Step matches Nook bays.</td></tr>'
        '<tr><td><strong>Step Outside End</strong></td><td class="num">45° return<br>at 31-1/2" east</td><td>End rail, cap, PVC base cap, and 1×10 pine base in a 45° return flush at left 18" range cabinet.</td></tr>'
        '<tr><td><strong>West Nook Bays</strong></td><td class="num">2 equal bays<br>22-1/2" tall</td><td>Two equal bays (~25-1/8" to 25-3/4" clear after deducting reused South door casing) + center batten.</td></tr>'
        '<tr><td><strong>Corner Batten</strong></td><td class="num">3-1/2" stock<br>22-1/2" tall</td><td>Cut 22-1/2" from 1×4 Stick 3 (#6093); install full 3-1/2" width (shows 2-3/4") or rip 1/4" to 3-1/4".</td></tr>'
        '<tr><td><strong>Reused SW Casing</strong></td><td class="num">0" south end<br>(Detail 2, Sheet 8)</td><td>Scribe south batten &amp; 1×10 base to reused rear-door casing; 45° return cap &amp; PVC base cap 1/8" shy.</td></tr>'
        '<tr><td><strong>Nook Low Outlet</strong></td><td class="num">Approx. spot<br>(not set)</td><td><strong>Approximate, not set:</strong> Nook outlet (~13-1/2" AFF); verify box clears center batten &amp; PVC cove.</td></tr>'
        '<tr><td><strong>PVC Ornate Trim</strong></td><td class="num">Under-cap &amp;<br>3 box frames</td><td>#209629 PVC base cap wraps 45° returns under cap; snip #999424 PVC cove-bead inside all 3 boxes.</td></tr>'
        '</tbody></table>'
        '<div class="box" style="padding:6px 9px;margin-bottom:0"><div class="box-t">Rear-Door Swing &amp; Casing Check</div>'
        '<p style="margin:0;font-size:9.4pt">Confirm reused Southwest Edwardian door casing is installed before cutting Nook rails. Test inward 25-7/8" × 78-5/8" rear door swing and knob clearance against the 1-1/2" cap (add a hinge-pin stop if needed).</p></div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 7: EAST REFRIGERATOR WALL & SOUTH / WEST CROWN ---
    bodies.append(
        '<div class="grid-elev-east">'
        f'<div class="col"><div class="svg-wrap">{svg_east_wall()}</div></div>'
        '<div class="col">'
        '<h2>East Fridge Zone &amp; Subpanel Crown Rule</h2>'
        '<div class="box lock"><div class="box-t">' + f'{badge("lock", "LOCKED")} ' + 'Fridge &amp; Pier: 9-1/4" 1×10 Pine Base Only</div>'
        '<p style="margin:0"><strong>Haier QJS15HYRFS manual (pp. 8, 20)</strong> requires a <strong>2" rear air gap</strong>:<br>'
        '• <strong>No 36" wainscot (54"–96-1/2" north):</strong> a 1-1/2" cap at 36" AFF would choke rear airflow or push the fridge forward, and the 14-1/2" pier leaves only ~10" next to the reused Hallway casing.<br>'
        '• <strong>Continuous 3/4" × 9-1/4" pine base (#6841438, 42-1/2"):</strong> fits inside the 2" air gap (1-1/4" air space left) and resists fridge/mop moisture.</p></div>'
        '<div class="box hold"><div class="box-t">Dining Subpanel Zone (13"–27-1/2" North)</div>'
        '<p style="margin:0">Risers run to ceiling behind 1/2" drywall. Across <strong>13"–27-1/2" north of SE corner</strong>, nail crown <strong>upward into ceiling blocking ONLY</strong>.</p></div>'
        '<table><thead><tr><th>Zone</th><th class="num">Span</th><th>Trim &amp; Clearance Rule</th></tr></thead><tbody>'
        '<tr><td><strong>Fridge Box</strong></td><td class="num">~78" north<br>12" AFF</td><td>Confirm 12" AFF off finished floor so plate clears 9-1/4" base.</td></tr>'
        '<tr><td><strong>East Uppers</strong></td><td class="num">0"–54" north<br>54"–97" AFF</td><td>Leaves 21-7/8" drywall below 118-7/8" East PVC crown.</td></tr>'
        '<tr><td><strong>South Crown</strong></td><td class="num">147" wall<br>118-7/8"–121-1/2"</td><td>1 clean 45° scarf over blocking; clears 104-1/16" window by 14-13/16".</td></tr>'
        '<tr><td><strong>Range Crown</strong></td><td class="num">2 × 28-5/16"<br>118-7/8"–121-1/2"</td><td>Waterproof PVC 45° self-returns 1/2" off 8-5/8" hood shroud (Sheet 8).</td></tr>'
        '</tbody></table>'
        '</div>'
        '</div>'
    )

    # --- SHEET 8: ENLARGED JOINERY & REUSED EDWARDIAN CASING DETAILS ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_joinery_details()}</div>'
        '<div class="caption"><strong>Enlarged Shop Details 1 to 4.</strong> Reused original sculpted Edwardian doorway casings govern doorway transitions (Details 1 &amp; 2): square-butt flat 3/4" boards only against a thicker plinth/backband, ease with a 45° chamfer against a thinner moulded casing edge, and always end a 1-1/2" proud cap in a 45° mitered self-return.</div>'
        '</div>'
    )

    # --- SHEET 9: STICK CUT MAPS, FASTENERS & SEALING ---
    bodies.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_stick_cut_maps()}</div>'
        '<div class="grid-2" style="height:auto;margin-top:4px">'
        '<div class="col">'
        '<h2>Mechanical Fastening Schedule</h2>'
        '<table class="compact-tbl"><thead><tr><th style="width:31%">Trim Part</th><th>Fasteners (Mechanical Only)</th></tr></thead><tbody>'
        '<tr><td><strong>Ceiling Blocking</strong></td><td>Flat 2×4 blocks flush w/ joist bottoms (parallel walls, Subpanel strip, hood returns); two 3" screws/end.</td></tr>'
        '<tr><td><strong>3-5/8" PVC Crown</strong></td><td>15-ga or 16-ga 2-1/2" finish nails at 16" spacing (ceiling blocking ONLY over East 13"–27-1/2" north).</td></tr>'
        '<tr><td><strong>1×4 Rail &amp; Pine Base</strong></td><td>Two 15-ga or 16-ga 2-1/2" finish nails (#126079 / #9330880) into every wall stud clear of cable zones.</td></tr>'
        '<tr><td><strong>1×2 Cap &amp; Battens</strong></td><td>Cap: 18-ga 2" brads (#140461) down into rail every 10" + 2-1/2" at studs. Battens: 18-ga 2" brads top/bottom.</td></tr>'
        '<tr><td><strong>PVC Ornate Trim</strong></td><td>#209629 PVC base cap: 18-ga 1-1/2"–2" brads + 23-ga pins. #999424 PVC cove-bead: 23-ga 1-1/4" pins (#9287128).</td></tr>'
        '</tbody></table>'
        '</div>'
        '<div class="col">'
        '<h2>3-Part Easy-Install Cutting &amp; Sealing Prep</h2>'
        '<div class="box lock" style="margin-bottom:0;padding:6px 9px"><div class="box-t">Waterproof PVC + Off-the-Shelf 1×10 Pine Base Cuts Prep Time</div>'
        '<p style="margin:0;font-size:9.3pt">• <strong>Part 1 &amp; 2 Cellular PVC (#443055 crown, #209629 base cap, #999424 cove-bead):</strong> 100% waterproof — <strong>skip shellac sealing</strong>. Snip #209629 &amp; #999424 right at the wall using handheld <strong>45° miter snips (#5300902)</strong>; wipe clean and paint with trim enamel.<br>'
        '• <strong>Part 3 Flat Boards:</strong> stock <strong>1×10 primed pine base (#6841438)</strong> needs skip-rip installation (prime crosscut ends only). Brush <strong>2 coats shellac primer</strong> onto the quick crosscut ends of 1×2 (#5733), 1×3 (#5949), and 1×4 (#6093) MDF boards.<br>'
        '• Caulk floor joint &amp; 1/8" counter joint with paintable elastomeric caulk (<strong>#553856</strong>).</p></div>'
        '</div>'
        '</div>'
        '</div>'
    )

    # --- SHEET 10: SF LOWE'S #3095 BULK QUOTE TAKEOFF, CHECKLIST & SEQUENCE ---
    bodies.append(
        '<div class="grid-2">'
        '<div class="col">'
        '<h2 style="margin-bottom:4px">SF Lowe’s #3095 Bulk Quote &amp; Store Takeoff (29 Sticks)</h2>'
        '<table class="compact-tbl" style="margin:2px 0 5px"><thead><tr><th>3-Part Item</th><th>Lowe’s Item # &amp; Model (Alt)</th><th class="num">Net</th><th class="num">Order</th></tr></thead><tbody>'
        '<tr style="background:#fbf2e1"><td><strong>1A. PVC Base Cap</strong></td><td><strong>#209629</strong> · 02450 · 11/16"×1-1/8" PVC (alt 8167)</td><td class="num">15\'-3"</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr style="background:#fbf2e1"><td><strong>1B. PVC Cove-Bead</strong></td><td><strong>#999424</strong> · 5073276 · 5/16"×3/4" PVC (alt #1125349)</td><td class="num">48\'-6"</td><td class="num"><strong>8 × 8-ft</strong></td></tr>'
        '<tr><td><strong>2. PVC Crown</strong></td><td><strong>#443055</strong> · 02435 · 3-5/8" White PVC (alt #165767)</td><td class="num">45\'-6"</td><td class="num"><strong>6 × 12-ft</strong></td></tr>'
        '<tr><td><strong>3A. 1×10 Pine Base</strong></td><td><strong>#6841438</strong> · FJPMD1X10 8 · 9-1/4" Pine (alt #2280064)</td><td class="num">18\'-10"</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>3B. 1×3 Battens</strong></td><td><strong>#5949</strong> · MDFP1X3OU08 · Primed MDF (pine #1320683)</td><td class="num">15\'-0"</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>3C. 1×4 Top Rail</strong></td><td><strong>#6093</strong> · MDFP1X4OU08 · Primed MDF (pine #333346)</td><td class="num">17\'-0"</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>3D. 1×2 Flat Cap</strong></td><td><strong>#5733</strong> · L5262128 · Primed MDF (alt #240599 / #811231)</td><td class="num">15\'-3"</td><td class="num"><strong>3 × 8-ft</strong></td></tr>'
        '<tr><td><strong>45° Snips + Caulk</strong></td><td><strong>#5300902</strong> Kobalt Snips · <strong>#553856</strong> Dynaflex 230 (10-oz)</td><td class="num">Tool +<br>caulk</td><td class="num"><strong>1 tool</strong><br><strong>2 tubes</strong></td></tr>'
        '</tbody></table>'
        '<h2 style="margin-bottom:4px">7-Step Easy-Install Sequence</h2>'
        '<ol class="compact-list">'
        '<li>Before 1/2" ceiling drywall, screw flat 2×4 crown blocking (parallel walls, Subpanel, hood).</li>'
        '<li>Hang, tape &amp; prime 1/2" drywall (Level 5 in wainscot bays); set cabinets, counters &amp; floor.</li>'
        '<li>Hang 6 × 12-ft white PVC crown (#443055; 45° returns 1/2" off hood; ceiling nails over Subpanel).</li>'
        '<li>Fit stock 9-1/4" 1×10 pine base (#6841438) on North, Step, Nook &amp; 42-1/2" East fridge+pier.</li>'
        '<li>Laser off counter; crosscut 1×3/1×4/1×2 MDF, brush 2 coats shellac on cut ends, and nail up.</li>'
        '<li>Snip #209629 PVC base cap &amp; #999424 PVC box cove-bead at 45° with miter snips and pin in.</li>'
        '<li>Caulk counter &amp; floor joints (#553856), fill nail holes, sand 220-grit, and paint 2 enamel coats.</li>'
        '</ol>'
        '</div>'
        '<div class="col">'
        '<h2>Pre-Cut Field Tape Checklist (Fill ____ First)</h2>'
        '<table><thead><tr><th>#</th><th>Kitchen Field Check</th><th class="num">Plan</th><th class="num">Taped</th></tr></thead><tbody>'
        '<tr><td><strong>1</strong></td><td>2×4 ceiling crown blocking installed before ceiling drywall</td><td class="num">Yes</td><td class="num">____</td></tr>'
        '<tr><td><strong>2</strong></td><td>Finished ceiling height after new 1/2" drywall</td><td class="num">121-1/2"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>3</strong></td><td>Confirmed finished floor buildup thickness</td><td class="num">~3/4"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>4</strong></td><td>Installed countertop top above finished floor</td><td class="num">36"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>5</strong></td><td>Reused East hallway Edwardian casing width &amp; edge thickness</td><td class="num">Measure</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>6</strong></td><td>Reused Southwest rear-door Edwardian casing projection into Nook</td><td class="num">~3/4"–1"</td><td class="num">____ "</td></tr>'
        '<tr><td><strong>7</strong></td><td>North wall total width &amp; installed range-right counter depth</td><td class="num">115-1/2"<br>25-1/2"</td><td class="num">____ "<br>____ "</td></tr>'
        '<tr><td><strong>8</strong></td><td>Step return width &amp; clear West nook width to reused door casing</td><td class="num">31-1/2"<br>~58-3/4"</td><td class="num">____ "<br>____ "</td></tr>'
        '<tr><td><strong>9</strong></td><td>Actual low-outlet &amp; entry-switch box spots (approx., not set)</td><td class="num">Check clear<br>of battens</td><td class="num">____<br>____ "</td></tr>'
        '<tr><td><strong>10</strong></td><td>East Subpanel ceiling-only zone marked (13"–27-1/2" north) &amp; hood width</td><td class="num">Marked<br>8-5/8"</td><td class="num">____<br>____ "</td></tr>'
        '</tbody></table>'
        '<p class="small" style="margin:2px 0 0"><strong>Fasteners (check Dec 16 SF Lowe’s #3095 boxes first):</strong> 18-ga 2" brads <strong>#140461</strong> · 23-ga pins <strong>#9287128 / #688852</strong> · 2-1/2" finish nails <strong>#126079 (16-ga)</strong> or <strong>#9330880 (15-ga)</strong>. Standalone 1-page Pro-Desk takeoff sheet also printed separately.</p>'
        '</div>'
        '</div>'
    )

    assert len(bodies) == len(sheets_meta)
    sections: list[str] = []
    for idx, ((title, sub, hold, scale_note, face_key), body_html) in enumerate(zip(sheets_meta, bodies), start=1):
        sid = f'Sheet {idx}'
        tb_html = title_block(idx, total_pg, title, sub, hold, scale_note, face_key)
        sections.append(
            f'<section class="sheet slide" data-sid="{esc(sid)}" data-title="{esc(title)}">\n'
            f'{body_html}\n'
            f'{tb_html}\n'
            '</section>'
        )

    doc_title = 'Unit 4 — Kitchen 3-Part Easy-Install Wainscot & Waterproof PVC Ceiling Crown Builder Plan (English)'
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
    r'\badhesive\b', r'\bglued\b', r'WM164', r'circuit\s*#?10\b', r'circuit\s*#?17\b', r'Bath\s*#?13\b',
    # Enforce zero cryptic codes, zero whole-unit leaks, and zero permit wording:
    r'\bKW-\d+\b', r'\bKD-[1-9]\b', r'\bC-[1-6][LR]?\b', r'\bG[1-5][AB]?\b', r'\bGroup\s+[1-5]\b',
    r'\bWhole-Unit\b', r'\bW2-N\b', r'\bN-LOW\b', r'\bW-NOOK\b', r'\bSW-ENTRY\b', r'\bREF-1\b', r'\bHD-1\b',
    r'\bpermit\b', r'\binspection\b', r'\binspector\b',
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
    for (const sel of ['.tb-proj', '.tb-title', '.tb-sub', '.tb-hold', '.tb-sid']) {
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
    if (sheet.querySelector('img:not([src^="data:image/jpeg;base64,"]), a[href], script, iframe')) f.push('content: external tag present');
    sheet.querySelectorAll('img').forEach((im, ii) => {
      if (!im.complete || im.naturalWidth === 0) f.push('img ' + ii + ' failed to decode');
      if (getComputedStyle(im).objectFit !== 'contain') f.push('img ' + ii + ' not object-fit:contain');
    });
    out.push({page: i + 1, sid, minHtml: +minHtml.toFixed(2), minSvg: minSvg === 99 ? null : +minSvg.toFixed(2), labels: nText, findings: f});
  });
  return out;
}
"""


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    scrubbed_imgs = re.sub(r'<img\b[^>]*\bsrc="data:image/jpeg;base64,[A-Za-z0-9+/=]+"[^>]*>', '', text)
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in scrubbed_imgs]
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
    words = sorted({m.group(0) for pat in BANNED for m in re.finditer(pat, plain, flags=re.I if 'adhesive' in pat or 'permit' in pat or 'inspection' in pat or 'inspector' in pat or 'diy' in pat.lower() or 'bite' in pat.lower() else 0)})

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
