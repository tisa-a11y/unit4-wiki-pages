#!/usr/bin/env python3
"""Kitchen South Wall: Walnut Shelves and Wood Blocking — Guided Plan (Rev R1, EN, staged).

Reuses the single geometry dictionary D, Svg builder, fraction helpers, mini key plan,
embedded pie-safe photo, and plain-Chrome PDF builder from build_shelf_blocking_plan.py
so zero measurements can drift between the Builder Plan and the Guided Plan.

Drafted directly against plan-producer r36 (references/plan-type-specs.md §2 "Guided Plan"
and "What all three plans share") and unit4-plan-producer r17:
  - Plain words only ("above the finished floor", never "AFF"; "southeast corner", never "SE";
    "left counter outlet box", never "S1"; zero sheet/part/record codes).
  - Parts in the binding walkthrough order:
      Start Here (finished design, where to measure from, field checks and open choices)
      Part 1 · Seal the pie safe top slit (Steps 1 to 4)
      Part 2 · Install the wood blocking (Steps 5 to 9)
      Part 3 · Open-wall check (Steps 10 to 13)
      Part 4 · Close in (Steps 14 to 16)
      Part 5 · Shelves last (Steps 17 to 19)
      Shopping List · Supplies by part and candidate mounting hardware
  - Every step walked through on its own card (Do, Tape readings one per line/cell with from/to,
    With what, Watch out, Check).
  - Mobile-first 390x844 layout (Part 0 <= 1.5 screens, Parts 1-5 <= 2.5 screens, Shopping <= 1.5 screens)
    + clean 1-to-1 Letter portrait print sheets rebuilt via plain headless Google Chrome.
"""
from __future__ import annotations

import base64
import html as htmllib
import json
import pathlib
import re
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_shelf_blocking_plan as bp  # noqa: E402

C = bp.C
D = bp.D
FONT = bp.FONT
ADDRESS = bp.ADDRESS
ISSUE_DATE = bp.ISSUE_DATE
NB = bp.NB
NBH = '\u2011'
T_BUILDUP = bp.T_BUILDUP
UNIT = bp.UNIT
KIT_FACES = bp.KIT_FACES
CHROME = bp.CHROME
OUT_DIR = bp.OUT_DIR

STEM = 'guided-en'
HTML_OUT = OUT_DIR / f'{STEM}.html'
REPO_ROOT = HERE.parents[2]


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


def fr(x: float) -> str:
    return bp.fr(x)


def TIN(x: float) -> str:
    return f'{fr(x)}{NB}in.'


def TRNG(a: float, b: float, about_b: bool = False) -> str:
    return f'{TIN(a)} to {"about " if about_b else ""}{TIN(b)}'


def HIN(x: float) -> str:
    s = fr(x).replace('-', NBH)
    return f'<span class="nb">{s}{NB}in.</span>'


def HRNG(a: float, b: float, about_a: bool = False, about_b: bool = False) -> str:
    pa = 'about ' if about_a else ''
    pb = 'about ' if about_b else ''
    return f'{pa}{HIN(a)} to {pb}{HIN(b)}'


def HSUB(x: float) -> str:
    return HIN(x + T_BUILDUP)


def arrow_poly(g: bp.Svg, tip_x: float, tip_y: float, dx: float, dy: float, color: str, sz: float = 5.0) -> None:
    """Draw a vector polygon arrowhead so zero Unicode arrow glyphs appear in text."""
    px, py = -dy, dx
    g.poly([
        (tip_x, tip_y),
        (tip_x - dx * sz + px * sz * 0.58, tip_y - dy * sz + py * sz * 0.58),
        (tip_x - dx * sz - px * sz * 0.58, tip_y - dy * sz - py * sz * 0.58),
    ], fill=color)


def guided_mini_key(uid: str, face_key: str = 'KS') -> str:
    """Compact unit key map highlighting the kitchen and the south wall (no codes, >=10.8px mobile N)."""
    k, x0, y0 = 6.6, -5.85, -2.35
    w, h = 108.0, 54.0
    PX = lambda x: 3 + (x - x0) * k
    PY = lambda y: 3 + (y - y0) * k
    pts = lambda poly: ' '.join(f'{PX(a):.1f},{PY(b):.1f}' for a, b in poly)
    o = [
        f'<svg id="gmk-{uid}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="Kitchen floor map showing the south wall" '
        f'style="width:{w:.0f}px;height:{h:.0f}px;display:block;font-family:{FONT};">',
        f'<polygon points="{pts(UNIT["floor_union"])}" fill="#f1f2ef" stroke="#6b7478" stroke-width="0.7"/>',
    ]
    if 'kitchen' in UNIT.get('rooms', {}):
        o.append(f'<polygon points="{pts(UNIT["rooms"]["kitchen"]["poly"])}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.8"/>')
    if face_key in KIT_FACES:
        f = KIT_FACES[face_key]
        (ax, ay), (bx, by) = f['from'], f['to']
        o.append(f'<line x1="{PX(ax):.1f}" y1="{PY(ay):.1f}" x2="{PX(bx):.1f}" y2="{PY(by):.1f}" stroke="#a8281c" stroke-width="2.8" stroke-linecap="round"/>')
        mx, my = (ax + bx) / 2, (ay + by) / 2
        tx, ty, hx, hy = mx, my - 1.30, mx, my - 0.32
        o.append(f'<line x1="{PX(tx):.1f}" y1="{PY(ty):.1f}" x2="{PX(hx):.1f}" y2="{PY(hy):.1f}" stroke="#a8281c" stroke-width="1.3"/>')
    nx = 98
    o.append(
        f'<line x1="{nx}" y1="49" x2="{nx}" y2="23" stroke="#1d2326" stroke-width="1.2"/>'
        f'<polygon points="{nx},17 {nx - 3.3},24 {nx + 3.3},24" fill="#1d2326"/>'
        f'<text x="{nx}" y="14" font-size="14.2" font-weight="700" text-anchor="middle" fill="#1d2326">N</text></svg>'
    )
    return ''.join(o)


# -----------------------------------------------------------------------------
# GUIDED PLAN DRAWINGS
# Full-width SVGs use viewBox width 440 (font-size >= 13.5 => >= 10.6px on 390px
# phone without zoom AND >= 12pt on Letter print).
# Side-by-side step SVGs use viewBox width 272 (font-size >= 11.4 => >= 8.2pt on
# Letter print AND >= 13.5px on 390px phone).
# -----------------------------------------------------------------------------

def svg_intro_design() -> str:
    """Opening elevation of the finished south wall + hidden blocking + where 0 in. starts."""
    w, h = 440, 274
    g = bp.Svg(w, h, 'svg-g-intro', 'Finished south wall design showing three walnut shelves, hidden blocking, corner cabinet, window, and southeast corner start point')
    s = 1.88
    ox, top = 136, 26
    X = lambda x: ox + x * s
    Y = lambda z: top + (D['ceiling'] - z) * s

    # Direction cue at top
    g.line(ox + 20, 12, ox + 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, ox + 2, 12, -1, 0, C['primary'], 4.5)
    g.text(ox + 24, 16, f'East: tape 0{NB}in.', size=13.6, weight=700, fill=C['primary'])

    g.text(X(D['wall']) - 22, 16, 'West', size=13.6, weight=700, fill=C['primary'], anchor='end')
    g.line(X(D['wall']) - 18, 12, X(D['wall']) - 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(D['wall']) - 2, 12, 1, 0, C['primary'], 4.5)

    # Wall outline
    g.rect(X(0), Y(D['ceiling']), D['wall'] * s, D['ceiling'] * s, fill=C['wall'], stroke=C['fg'], sw=1.4)

    # Old pie safe recess dashed behind drywall
    px0, px1 = D['pie']
    g.rect(X(px0), Y(103), (px1 - px0) * s, (103 - D['counter']) * s, fill='none', stroke=C['open'], sw=1.1, dash='4 3')
    g.text(X((px0 + px1) / 2), Y(110), 'Pie safe behind wall', size=13.5, fill=C['open'], anchor='middle', weight=700, halo=True)

    # Base cabinets + counter + 4 in. stone lip
    for x0, x1, _ in D['bases']:
        g.rect(X(x0), Y(D['counter'] - 1.5), (x1 - x0) * s, (D['counter'] - 1.5) * s, fill=C['cabfill'], stroke=C['cab'], sw=0.8)
    f0, f1 = D['filler']
    g.rect(X(f0), Y(D['counter'] - 1.5), (f1 - f0) * s, (D['counter'] - 1.5) * s, fill='#ffffff', stroke=C['cab'], sw=0.8, dash='3 2')
    g.rect(X(0), Y(D['counter']), f1 * s, 1.5 * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)
    g.rect(X(0), Y(D['upstand']), f1 * s, 4.0 * s, fill=C['stonefill'], stroke=C['stone'], sw=0.7)
    g.text(X(55), Y(16), 'Bases & dishwasher', size=13.5, anchor='middle', weight=700, fill=C['fg'], halo=True)

    # Corner wall cabinet + crown
    ux0, ux1, ub, ut = D['upper']
    g.rect(X(ux0), Y(ut), (ux1 - ux0) * s, (ut - ub) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.0)
    c0, c1, cx = D['crown']
    g.rect(X(0), Y(c1), cx * s, (c1 - c0) * s, fill=C['crownfill'], stroke=C['crown'], sw=0.8)
    g.text(X(12), Y(76), 'Cab.', size=13.5, anchor='middle', weight=700, halo=True)

    # Hidden 2x6 blocking rows
    rx0, rx1 = D['rows_x']
    for b0, b1 in D['rows']:
        g.rect(X(rx0), Y(b1), (rx1 - rx0) * s, (b1 - b0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['ret'], sw=0.8, dash='3 2')

    # Three dark walnut open shelves
    sx0, sx1 = D['shelf_x']
    for b in D['shelf_bottoms']:
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, max(D['shelf_t'] * s, 3.8), fill='#5b3a23', stroke='#3a2414', sw=0.8)
    g.text(X(48.5), Y(88), 'Walnut shelves', size=13.2, fill='#4a2d18', anchor='middle', weight=800, halo=True)

    # Window + casing edge
    wx0, wx1 = D['win']
    g.rect(X(wx0), Y(D['head']), (wx1 - wx0) * s, (D['head'] - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.1)
    g.text(X((wx0 + wx1) / 2), Y(74), 'Window', size=13.5, anchor='middle', weight=700)
    ce0, _ = D['casing_edge']
    g.rect(X(ce0), Y(D['head'] + 2), (wx0 - ce0) * s, (D['head'] + 2 - D['sill'] + 1) * s, fill='none', stroke=C['open'], sw=1.0, dash='4 2')

    # Rear door
    d0, d1 = D['door']
    g.rect(X(d0), Y(D['door_h']), (d1 - d0) * s, D['door_h'] * s, fill='#f3f1ec', stroke=C['fg'], sw=1.0)
    g.text(X((d0 + d1) / 2), Y(38), 'Door', size=13.5, anchor='middle', weight=700)

    # Left height axis (plenty of room inside ox=136)
    lx = ox - 5
    g.line(lx, Y(0), lx, Y(D['ceiling']), stroke=C['fg'], sw=0.8)
    for z, lab in [
        (D['counter'], f'Counter {TIN(36)}'),
        (54.0, f'Shelf 1 {TIN(54)}'),
        (68.25, f'Shelf 2 {TIN(68.25)}'),
        (82.5, f'Shelf 3 {TIN(82.5)}'),
        (D['ceiling'], f'Ceiling {TIN(121.5)}'),
    ]:
        g.line(lx - 4, Y(z), ox, Y(z), stroke=C['fg'], sw=0.8)
        g.text(lx - 6, Y(z) + 4.5, lab, size=13.5, anchor='end', weight=700, halo=True)

    by = Y(0) + 17
    g.hdim(X(0), X(D['wall']), by, f'South wall: {TIN(D["wall"])} wide', size=13.6, below=False)
    return g.render()


def svg_pie_slit_side() -> str:
    """Part 1 side-view diagram of the pie safe top slit, open side vents, and tight cover wall."""
    w, h = 440, 198
    g = bp.Svg(w, h, 'svg-g-pie', 'Side view of the old pie safe top slit, open round side vents, and new tight cover wall')
    g.text(10, 17, 'Side view through pie safe (not to scale)', size=13.8, weight=700, fill=C['primary'])

    # Back boards
    g.rect(24, 28, 20, 138, fill='#e7ddc9', stroke=C['ctx'], sw=1.1)
    g.text(46, 184, 'Back boards', size=13.5, anchor='middle', fill=C['muted'], weight=700)

    # Sloped top board
    g.poly([(44, 100), (242, 58), (242, 68), (44, 110)], fill='#c9b08a', stroke='#7a6040', sw=1.1)
    g.text(154, 103, 'Sloped top board', size=13.5, anchor='middle', weight=700)

    # Backer rod + polyurethane sealant bead
    g.circle(51, 103, 5.5, fill='#ffffff', stroke=C['open'], sw=1.4)
    g.poly([(44, 94), (62, 90), (62, 98), (44, 102)], fill=C['open'], op=0.9)
    g.line(64, 90, 104, 44, stroke=C['open'], sw=1.2)
    g.text(108, 41, 'Top slit: rod + sealant', size=13.8, fill=C['open'], weight=800)
    g.text(108, 57, f'(strip if over {TIN(0.5)})', size=13.5, fill=C['open'], weight=700)

    # Open side vents
    g.circle(72, 136, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.circle(90, 136, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.circle(108, 136, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.text(120, 141, 'Side vents open', size=13.5, fill=C['lock'], weight=800)
    g.line(44, 158, 242, 158, stroke='#9a8a70', sw=2.3)

    # New tight cover wall cleanly separated at x >= 256
    g.rect(256, 28, 12, 138, fill='#f4f5f3', stroke=C['fg'], sw=1.3)
    g.text(276, 84, 'New cover wall:', size=13.8, weight=800, fill=C['fg'])
    g.text(276, 102, 'build air-tight', size=13.5, fill=C['fg'], weight=700)
    g.text(276, 120, 'in Part 4', size=13.5, fill=C['fg'])
    g.text(276, 184, 'Kitchen side', size=13.5, fill=C['primary'], weight=700)
    return g.render()


def photo_pie_safe_html() -> str:
    p = HERE.parent / 'assets' / 'pie-safe-top-slit.jpg'
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return (
        '<figure class="photo-fig">'
        f'<img alt="Whole upright close-up photo looking up inside the top of the old pie safe on the south wall" '
        f'src="data:image/jpeg;base64,{b64}">'
        '<figcaption>Stand in the kitchen left of the window and look up inside the pie safe: '
        'the sloped top board meets the back boards in a thin full-width slit (daylight at left). '
        'Round left-side vents stay open.</figcaption>'
        '</figure>'
    )


def svg_blocking_part2() -> str:
    """Part 2 lead drawing: shelf zone from 14 in. to 76 in. showing 3 rows, brass lines, outlets, and pipe."""
    w, h = 440, 246
    g = bp.Svg(w, h, 'svg-g-part2', 'South wall blocking zone from 14 in. to 76 in. from the southeast corner')
    s = 3.7
    x_lo, x_hi, z_lo, z_hi = 14.0, 76.0, 38.0, 89.0
    ox, top = 46, 48
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda z: top + (z_hi - z) * s

    g.line(ox + 18, 12, ox + 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, ox + 2, 12, -1, 0, C['primary'], 4.5)
    g.text(ox + 23, 16, f'East (view starts at {TIN(14)})', size=13.5, weight=700, fill=C['primary'])
    g.text(w - 30, 16, 'West', size=13.5, weight=700, fill=C['primary'], anchor='end')
    g.line(w - 26, 12, w - 12, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, w - 10, 12, 1, 0, C['primary'], 4.5)

    g.rect(X(x_lo), Y(z_hi), (x_hi - x_lo) * s, (z_hi - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    g.rect(X(x_lo), Y(D['upstand']), (x_hi - x_lo) * s, (D['upstand'] - z_lo) * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)

    g.rect(X(x_lo), Y(z_hi), (24 - x_lo) * s, (z_hi - 54) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.0)
    g.text(X(19), Y(73), 'Cab.', size=13.5, anchor='middle', weight=700, halo=True)
    g.rect(X(D['win'][0]), Y(z_hi), (x_hi - D['win'][0]) * s, (z_hi - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.0)

    rx0, rx1 = D['rows_x']
    for i, ((b0, b1), c) in enumerate(zip(D['rows'], D['row_c']), start=1):
        g.rect(X(rx0), Y(b1), (rx1 - rx0) * s, (b1 - b0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.2)
        g.text(X(47), Y(c) + 4.5, f'Row {i}: {TIN(c)}', size=13.6, anchor='middle', weight=800, halo=True)

    for cl in D['m3_cl']:
        g.rect(X(cl - 2.75), Y(86.0), 5.5 * s, (86.0 - 46.0) * s, fill='none', stroke=C['open'], sw=1.5, dash='4 3')

    # Pipe near 20 in. + outlet boxes near 30 in. and 55 in.
    g.line(X(D['pipe']), Y(z_lo), X(D['pipe']), Y(51), stroke=C['crimson'], sw=2.0, dash='3 3')
    g.text(X(D['pipe']) - 4, Y(47), 'Pipe', size=13.5, fill=C['crimson'], anchor='end', weight=700, halo=True)

    for xx, nm in ((D['s1'], 'Left box'), (D['s2'], 'Right box')):
        g.rect(X(xx) - 8, Y(D['s_aff_e']) - 5, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.5)
        g.text(X(xx), Y(D['s_aff_e']) - 8, nm, size=13.5, anchor='middle', weight=700, fill=C['primary'], halo=True)

    g.hdim(X(rx0), X(rx1), Y(z_hi) - 4, f'Blocking: {TRNG(24, 70)}', size=13.5)

    # Right height ticks (cleanly separated so zero overlap at s=3.85)
    rxl = X(x_hi) + 5
    for z, dy in [(86.0, 2), (80.5, 8), (71.75, 2), (66.25, 8), (57.5, 2), (52.0, 8), (46.0, 5)]:
        g.line(X(x_hi), Y(z), rxl + 4, Y(z), stroke=C['fg'], sw=0.8)
        g.text(rxl + 7, Y(z) + dy, TIN(z), size=13.5, weight=700)
    return g.render()


def svg_stud_flush() -> str:
    """Step 7 top-down detail (viewBox width 272 => >=8.2pt print AND >=13.5px mobile)."""
    w, h = 272, 106
    g = bp.Svg(w, h, 'svg-g-flush', 'Top view looking down at one stud bay with 2x6 block aligned flush to the kitchen face')
    g.text(8, 13, 'Top view of one stud bay', size=11.5, weight=700, fill=C['primary'])

    g.rect(14, 20, 30, 46, fill='#e6d5b8', stroke='#6e573b', sw=1.2)
    g.rect(228, 20, 30, 46, fill='#e6d5b8', stroke='#6e573b', sw=1.2)
    g.text(29, 38, 'Stud', size=11.4, anchor='middle', weight=700)
    g.text(243, 38, 'Stud', size=11.4, anchor='middle', weight=700)

    g.rect(44, 44, 184, 22, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    g.text(136, 59, f'2x6 flat ({TIN(1.5)} deep)', size=11.4, anchor='middle', weight=800, halo=True)

    g.line(8, 55, 54, 58, stroke=C['crimson'], sw=2.1)
    g.line(264, 55, 218, 58, stroke=C['crimson'], sw=2.1)
    g.text(136, 34, f'#10 x 3{NB}in. screws', size=11.4, fill=C['crimson'], anchor='middle', weight=700)

    g.line(10, 68, 262, 68, stroke=C['lock'], sw=2.2)
    g.text(136, 82, 'Align flush at kitchen face', size=11.5, fill=C['lock'], anchor='middle', weight=800)

    g.rect(14, 87, 244, 6, fill='#f4f5f3', stroke=C['muted'], sw=0.9, dash='4 2')
    g.text(136, 103, f'Future {TIN(0.5)} drywall lies flat', size=11.4, fill=C['muted'], anchor='middle', weight=700)
    return g.render()


def svg_screw_nocable() -> str:
    """Step 9 side section (viewBox width 272 => >=8.2pt print AND >=13.5px mobile)."""
    w, h = 272, 114
    g = bp.Svg(w, h, 'svg-g-nocable', 'Side section showing 2-1/2 in. bracket screw tip reaching 1/2 in. behind the 2x6 block')
    g.text(8, 13, 'Side view: screw tip clearance', size=11.5, weight=700, fill=C['primary'])

    s = 7.4
    ox, top = 128, 19
    X = lambda d: ox + d * s
    Y = lambda z: top + (59.5 - z) * s

    g.rect(X(-4.0), Y(59.0), 3.5 * s, 10.5 * s, fill='#efe6d6', stroke=C['ctx'], sw=1.0)
    g.rect(X(-2.0), Y(57.5), 1.5 * s, 5.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    g.rect(X(-0.5), Y(59.0), 0.5 * s, 10.5 * s, fill='#f4f5f3', stroke=C['fg'], sw=1.0)
    g.rect(X(0), Y(55.75), 11.0 * s, 1.75 * s, fill='#8a5a36', stroke='#3a2414', sw=1.0)
    g.line(X(0), Y(54.875), X(6.0), Y(54.875), stroke='#222222', sw=2.3)

    zz = 56.3
    g.line(X(0), Y(zz), X(-2.5), Y(zz), stroke=C['crimson'], sw=2.1)
    g.rect(X(-2.7), Y(57.5), 0.7 * s, 5.5 * s, fill=C['crimsonsoft'], stroke=C['crimson'], sw=0.8, dash='2 2', op=0.9)

    g.text(X(-4.2), 34, '2x6 block', size=11.4, anchor='end', weight=700)
    g.text(X(-4.2), 59, f'Tip {TIN(0.5)} past:', size=11.4, anchor='end', fill=C['crimson'], weight=800)
    g.text(X(-4.2), 73, 'no wires here', size=11.4, anchor='end', fill=C['crimson'], weight=700)

    g.text(X(0.4), 29, f'{TIN(0.5)} drywall', size=11.4, weight=700)
    g.text(X(5.5), Y(55.75) - 4, f'Shelf ({TIN(11)})', size=11.4, anchor='middle', weight=700)
    g.text(136, 109, '1/16 in. nail plates on stud holes', size=11.4, fill=C['fg'], anchor='middle', weight=700)
    return g.render()


def svg_open_wall_check() -> str:
    """Part 3 diagram showing the two tape zero hooks (southeast corner + bare subfloor)."""
    w, h = 440, 178
    g = bp.Svg(w, h, 'svg-g-part3', 'Open-wall tape measurement diagram from the southeast corner and bare wood subfloor')
    g.text(10, 16, 'Two tape hooks before drywall covers framing', size=13.8, weight=700, fill=C['primary'])

    wx, wy, ww, wh = 86, 26, 330, 118
    g.rect(wx, wy, ww, wh, fill=C['wall'], stroke=C['fg'], sw=1.3)

    for sx in (124, 170, 218, 266, 314, 364):
        g.rect(sx - 3.5, wy, 7, wh, fill='#efe6d6', stroke='#b8a58a', sw=0.7)

    for ry, lab in [(38, 'Row 3 top & bottom'), (68, 'Row 2 top & bottom'), (98, 'Row 1 top & bottom')]:
        g.rect(134, ry, 220, 15, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
        g.text(244, ry + 12, lab, size=13.5, anchor='middle', weight=800, halo=True)

    g.line(116, 102, 116, 144, stroke=C['crimson'], sw=2.0, dash='3 3')
    g.rect(160, 124, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.4)
    g.rect(288, 124, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.4)
    g.text(232, 134, 'Outlets', size=13.5, fill=C['primary'], anchor='middle', weight=700, halo=True)

    g.line(wx, 156, wx + 250, 156, stroke=C['open'], sw=2.2)
    arrow_poly(g, wx + 254, 156, 1, 0, C['open'], 5.0)
    g.circle(wx, 156, 4.0, fill=C['open'])
    g.text(wx + 8, 171, f'Hook 1: southeast corner (0{NB}in.)', size=13.6, fill=C['open'], weight=800)

    g.line(68, wy + wh, 68, wy + 16, stroke=C['lock'], sw=2.2)
    arrow_poly(g, 68, wy + 12, 0, -1, C['lock'], 5.0)
    g.circle(68, wy + wh, 4.0, fill=C['lock'])
    g.text(61, 78, 'Hook 2:', size=13.4, fill=C['lock'], anchor='end', weight=800)
    g.text(61, 95, 'subfloor', size=13.4, fill=C['lock'], anchor='end', weight=800)
    return g.render()


def svg_close_in() -> str:
    """Part 4 diagram: 1/2 in. drywall hung tight over cover wall with sealed perimeter joints."""
    w, h = 440, 164
    g = bp.Svg(w, h, 'svg-g-part4', 'Side section showing tight 1/2 in. drywall air barrier over the vented pie safe')
    g.text(10, 16, 'Cover wall air barrier over vented pie safe', size=13.8, weight=700, fill=C['primary'])

    g.rect(16, 26, 132, 122, fill='#f7f2e7', stroke=C['ctx'], sw=1.1)
    g.text(82, 48, 'Old pie safe', size=13.6, anchor='middle', weight=700)
    g.text(82, 70, 'Top slit: sealed', size=13.5, anchor='middle', fill=C['open'], weight=700)
    g.text(82, 92, 'Side vents: OPEN', size=13.5, anchor='middle', fill=C['lock'], weight=800)
    g.text(82, 114, '(outside air)', size=13.5, anchor='middle', fill=C['muted'])

    g.rect(148, 26, 40, 122, fill='#efe6d6', stroke='#8c785c', sw=1.1)
    g.rect(164, 56, 24, 46, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.2)
    g.text(168, 140, 'Studs', size=13.5, anchor='middle', weight=700)

    g.rect(188, 26, 12, 122, fill='#e6f1e8', stroke=C['lock'], sw=1.6)
    g.circle(194, 28, 4.5, fill=C['lock'])
    g.circle(194, 146, 4.5, fill=C['lock'])

    g.text(212, 52, f'{TIN(0.5)} drywall (no shims)', size=13.8, weight=800, fill=C['fg'])
    g.text(212, 75, 'Tape & seal all edges tight', size=13.6, weight=700, fill=C['lock'])
    g.text(212, 97, 'so outside air stays out', size=13.5, fill=C['fg'])
    g.text(212, 115, 'of the kitchen', size=13.5, fill=C['fg'])
    g.text(212, 140, 'Kitchen face (prime & paint)', size=13.5, fill=C['primary'], weight=700)
    return g.render()


def svg_three_mountings() -> str:
    """Part 5 side-by-side equal-scale view of the three open mounting options (viewBox 440)."""
    w, h = 440, 164
    g = bp.Svg(w, h, 'svg-g-part5', 'Equal-scale side views of the three open shelf-mounting choices')
    g.text(8, 15, 'Three open mounting choices (equal scale)', size=13.6, weight=700, fill=C['primary'])

    panels = [
        (6, '1. Steel rods', TRNG(1.75, 2), 1.75, 'rods'),
        (150, '2. Aluminum rail', f'{TIN(1.25)} or {TIN(1.5)}', 1.5, 'rail'),
        (294, '3. Brass brackets', f'Leg {TIN(7.375)} down', 1.375, 'brass'),
    ]
    s = 6.5
    for px, title, sub_t, th, kind in panels:
        g.rect(px, 22, 140, 136, fill='#fbfcfb', stroke=C['border'], sw=1.0, rx=5)
        g.text(px + 7, 37, title, size=13.2, weight=800, fill=C['fg'])
        g.text(px + 7, 52, sub_t, size=13.0, fill=C['muted'])
        ox = px + 36
        Y = lambda z: 60 + (10.5 - z) * s
        X = lambda d: ox + d * s
        g.rect(X(-2.0), Y(10.0), 1.5 * s, 5.5 * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
        g.rect(X(-0.5), Y(10.5), 0.5 * s, 11.0 * s, fill='#f4f5f3', stroke=C['fg'], sw=1.0)
        zb = 6.8
        g.rect(X(0), Y(zb + th), 11.0 * s, th * s, fill='#8a5a36', stroke='#3a2414', sw=1.0)
        if kind == 'rods':
            g.line(X(0), Y(zb + th / 2), X(6.0), Y(zb + th / 2), stroke='#1d2326', sw=2.2)
            g.text(px + 70, 151, 'Recommended', size=13.2, anchor='middle', fill=C['lock'], weight=700)
        elif kind == 'rail':
            g.rect(X(0), Y(zb + th / 2 + 0.35), 2.8 * s, 0.7 * s, fill='#b9c1c4', stroke='#555555', sw=1.0)
            g.text(px + 70, 151, 'Back slot', size=13.2, anchor='middle', weight=700)
        else:
            g.poly([(X(0), Y(zb)), (X(9.875), Y(zb)), (X(0), Y(zb - D['m3_leg']))], fill='#d8b25a', stroke='#8c6a1e', sw=1.0)
            g.text(px + 82, 151, 'Open choice', size=13.2, anchor='middle', weight=700)
    return g.render()


# -----------------------------------------------------------------------------
# HTML HELPERS & STYLES
# -----------------------------------------------------------------------------

GUIDED_CSS = f"""
:root {{
  --fg: #1d2326;
  --muted: #535e63;
  --border: #cfd6d4;
  --primary: #1f5f7a;
  --surface: #f4f6f5;
  --lock: #2f6b3f;
  --lock-soft: #e6f1e8;
  --open: #9a5b06;
  --open-soft: #fbf1df;
  --crimson: #a8281c;
  --crimson-soft: #fae9e7;
}}
@page {{
  size: letter portrait;
  margin: 0;
}}
*, *::before, *::after {{
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}}
html, body {{
  margin: 0;
  padding: 0;
  background: #ffffff;
  color: var(--fg);
  font-family: {FONT};
  font-size: 9.8pt;
  line-height: 1.28;
}}
.nb {{ white-space: nowrap; }}
.part-group {{ display: block; margin: 0; padding: 0; }}
.sheet {{
  width: 816px;
  height: 1055px;
  padding: 15px 20px 12px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
  break-after: page;
  page-break-after: always;
  background: #ffffff;
}}
.part-group:last-of-type .sheet:last-of-type {{
  break-after: auto;
  page-break-after: auto;
}}
.sheet-main {{
  flex: 1;
  min-height: 0;
  overflow: hidden;
}}
.hdr {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  border-bottom: 2px solid var(--primary);
  padding-bottom: 5px;
  margin-bottom: 7px;
}}
.hdr-text {{ flex: 1; min-width: 0; }}
.kicker {{
  font-size: 8.8pt;
  font-weight: 800;
  color: var(--primary);
}}
.hdr h1 {{
  font-size: 13.6pt;
  font-weight: 800;
  line-height: 1.15;
  margin: 1px 0 2px;
  color: var(--fg);
}}
.hdr-sub {{
  font-size: 8.9pt;
  color: var(--muted);
  margin: 0;
}}
.hdr-key {{
  flex-shrink: 0;
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 2px;
  background: #ffffff;
}}
.svg-box {{
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 3px;
  background: #ffffff;
  margin-bottom: 6px;
}}
.svg-box svg {{
  width: 100% !important;
  height: auto !important;
  display: block;
}}
.svg-box.lead-svg svg {{
  max-width: 610px;
  margin: 0 auto;
}}
.svg-box.part5-svg svg {{
  max-width: 510px;
  margin: 0 auto;
}}
.two-col {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 9px;
  margin-bottom: 6px;
}}
.pie-top {{
  display: grid;
  grid-template-columns: 270px 1fr;
  gap: 9px;
  margin-bottom: 6px;
  align-items: start;
}}
.photo-fig {{
  margin: 0;
  border: 1px solid var(--border);
  border-radius: 6px;
  overflow: hidden;
  background: #ffffff;
}}
.photo-fig img {{
  width: 100%;
  height: auto;
  display: block;
}}
.photo-fig figcaption {{
  font-size: 8.5pt;
  line-height: 1.22;
  padding: 4px 6px;
  color: var(--fg);
  background: var(--surface);
  border-top: 1px solid var(--border);
}}
.panel {{
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  background: var(--surface);
  border-radius: 5px;
  padding: 5px 8px;
  margin-bottom: 6px;
}}
.panel.hold {{ border-left-color: var(--crimson); background: var(--crimson-soft); }}
.panel.open {{ border-left-color: var(--open); background: var(--open-soft); }}
.panel.lock {{ border-left-color: var(--lock); background: var(--lock-soft); }}
.panel h2 {{
  font-size: 9.8pt;
  font-weight: 800;
  margin: 0 0 3px;
  color: var(--fg);
}}
.panel ul, .panel ol {{
  margin: 0;
  padding-left: 16px;
}}
.panel li {{
  font-size: 8.9pt;
  line-height: 1.22;
  margin-bottom: 2px;
}}
.step-card {{
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 5px 8px;
  margin-bottom: 5px;
  background: #ffffff;
}}
.step-card.with-fig {{
  display: grid;
  grid-template-columns: 274px 1fr;
  gap: 9px;
  align-items: start;
}}
.step-card.with-fig .svg-box {{ margin-bottom: 0; }}
.step-top {{
  display: flex;
  align-items: baseline;
  gap: 6px;
  margin-bottom: 3px;
}}
.step-num {{
  background: var(--primary);
  color: #ffffff;
  font-weight: 800;
  font-size: 8.5pt;
  padding: 1px 7px;
  border-radius: 999px;
  white-space: nowrap;
  flex-shrink: 0;
}}
.step-card h2 {{
  font-size: 10.1pt;
  font-weight: 800;
  line-height: 1.18;
  margin: 0;
  color: var(--fg);
}}
.step-line {{
  margin: 0 0 3px;
  font-size: 9.0pt;
  line-height: 1.23;
}}
ul.m {{
  margin: 2px 0 4px;
  padding: 3px 6px 3px 19px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 4px;
}}
ul.m li {{
  font-size: 8.8pt;
  line-height: 1.22;
  margin-bottom: 1.5px;
  font-variant-numeric: tabular-nums;
}}
table.band-tbl {{
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0 4px;
}}
table.band-tbl th, table.band-tbl td {{
  text-align: left;
  padding: 2.5px 5px;
  font-size: 8.7pt;
  line-height: 1.2;
  border: 1px solid var(--border);
  font-variant-numeric: tabular-nums;
}}
table.band-tbl td:first-child {{
  white-space: nowrap;
  font-weight: 700;
}}
table.band-tbl th {{
  background: var(--surface);
  font-weight: 700;
}}
.tip-line {{
  background: var(--open-soft);
  border-left: 3px solid var(--open);
  border-radius: 3px;
  padding: 2.5px 6px;
  font-size: 8.7pt;
  line-height: 1.21;
  margin-bottom: 3px;
}}
.chk-line {{
  background: var(--lock-soft);
  border-left: 3px solid var(--lock);
  border-radius: 3px;
  padding: 2.5px 6px;
  font-size: 8.7pt;
  line-height: 1.21;
}}
table.shop {{
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0 6px;
}}
table.shop th, table.shop td {{
  text-align: left;
  padding: 4px 6px;
  font-size: 8.9pt;
  line-height: 1.22;
  vertical-align: top;
  border-bottom: 1px solid var(--border);
}}
table.shop th {{
  background: var(--primary);
  color: #ffffff;
  font-weight: 700;
}}
.ftr {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  border-top: 1.2px solid var(--fg);
  padding-top: 4px;
  font-size: 8.5pt;
  color: var(--muted);
}}
.ftr span:last-child {{
  white-space: nowrap;
  flex-shrink: 0;
}}
.ftr strong {{ color: var(--fg); }}

@media screen and (min-width: 860px) {{
  body {{ background: #7d8386; padding: 12px 0; }}
  .sheet {{ margin: 0 auto 14px; box-shadow: 0 1px 8px rgba(0, 0, 0, 0.42); }}
}}

@media screen and (max-width: 859px) {{
  html, body {{ background: #eef2f1; font-size: 13px; line-height: 1.26; }}
  .part-group {{
    max-width: 540px;
    margin: 0 auto 10px;
    padding: 0 5px;
  }}
  .sheet {{
    width: 100%;
    height: auto;
    overflow: visible;
    padding: 8px 9px;
    border: 1px solid var(--border);
    border-radius: 10px;
    margin-bottom: 0;
  }}
  .part-group .sheet.cont {{
    border-top: 0;
    border-top-left-radius: 0;
    border-top-right-radius: 0;
    padding-top: 2px;
  }}
  .part-group .sheet.has-cont {{
    border-bottom: 0;
    border-bottom-left-radius: 0;
    border-bottom-right-radius: 0;
    padding-bottom: 2px;
  }}
  .part-group .sheet.cont .hdr,
  .part-group .sheet.has-cont .ftr {{
    display: none;
  }}
  .sheet-main {{ overflow: visible; }}
  .hdr {{ padding-bottom: 3px; margin-bottom: 5px; }}
  .kicker {{ font-size: 11px; }}
  .hdr h1 {{ font-size: 15.5px; }}
  .hdr-sub {{ font-size: 11.5px; }}
  .hdr-key svg {{ width: 84px !important; height: 42px !important; }}
  .two-col, .pie-top, .step-card.with-fig {{
    grid-template-columns: 1fr;
    gap: 4px;
  }}
  .svg-box {{ padding: 2px; margin-bottom: 4px; }}
  .panel {{ padding: 4px 6px; margin-bottom: 4px; }}
  .panel h2 {{ font-size: 12.6px; margin-bottom: 2px; }}
  .panel li {{ font-size: 11.9px; line-height: 1.23; margin-bottom: 1.5px; }}
  .step-card {{ padding: 5px 7px; margin-bottom: 4px; }}
  .step-num {{ font-size: 10.8px; padding: 1px 6px; }}
  .step-card h2 {{ font-size: 13.3px; }}
  .step-line {{ font-size: 12.1px; line-height: 1.24; margin-bottom: 2px; }}
  ul.m {{ padding: 2.5px 5px 2.5px 16px; margin: 2px 0 2.5px; }}
  ul.m li {{ font-size: 11.9px; line-height: 1.22; margin-bottom: 1px; }}
  table.band-tbl th, table.band-tbl td {{ font-size: 11.6px; padding: 2px 4px; }}
  .tip-line, .chk-line {{ font-size: 11.7px; line-height: 1.22; padding: 2.5px 5px; margin-bottom: 2px; }}
  .photo-fig figcaption {{ font-size: 11.4px; line-height: 1.21; padding: 3px 5px; }}
  table.shop th, table.shop td {{ font-size: 11.6px; padding: 3.5px 4px; }}
  .ftr {{ font-size: 10.8px; padding-top: 3px; margin-top: 3px; }}
}}
"""


def step_card(num: str, title: str, do_html: str, meas: list[str], with_what: str,
              watch_out: str | None, check_html: str, fig_svg: str | None = None,
              extra_html: str = '') -> str:
    m_html = ('<ul class="m">' + ''.join(f'<li>{m}</li>' for m in meas) + '</ul>') if meas else ''
    tip_html = f'<div class="tip-line"><strong>Watch out:</strong> {watch_out}</div>' if watch_out else ''
    body = (
        f'<div class="step-top"><span class="step-num">{esc(num)}</span><h2>{title}</h2></div>'
        f'<p class="step-line"><strong>Do:</strong> {do_html}</p>'
        f'{m_html}{extra_html}'
        f'<p class="step-line"><strong>With what:</strong> {with_what}</p>'
        f'{tip_html}'
        f'<div class="chk-line"><strong>Check:</strong> {check_html}</div>'
    )
    if fig_svg:
        return f'<article class="step-card with-fig"><div class="svg-box">{fig_svg}</div><div>{body}</div></article>'
    return f'<article class="step-card">{body}</article>'


def sheet_wrap(sid: str, kicker: str, title: str, sub: str, body: str, pg: int, total_pg: int,
               extra_cls: str = '') -> str:
    uid = re.sub(r'[^a-z0-9]+', '-', sid.lower()).strip('-')
    cls = ('sheet ' + extra_cls).strip()
    return (
        f'<section class="{cls}" data-sid="{esc(sid)}" data-title="{esc(title)}">'
        '<div class="sheet-main">'
        '<div class="hdr">'
        f'<div class="hdr-text"><div class="kicker">{esc(kicker)}</div>'
        f'<h1>{title}</h1><p class="hdr-sub">{sub}</p></div>'
        f'<div class="hdr-key">{guided_mini_key(uid, "KS")}</div>'
        '</div>'
        f'{body}'
        '</div>'
        '<div class="ftr">'
        f'<span><strong>{esc(ADDRESS)}</strong> · Kitchen South Wall · Staged Guided Plan R1 ({esc(ISSUE_DATE)})</span>'
        f'<span><strong>Page {pg} of {total_pg}</strong></span>'
        '</div>'
        '</section>'
    )


def build_guided_html() -> str:
    total_pg = 8

    # ---- PART 0 (Page 1): Start Here ----
    p0_body = (
        f'<div class="svg-box lead-svg">{svg_intro_design()}</div>'
        '<div class="two-col">'
        '<div class="panel">'
        '<h2>How the five parts fit together</h2>'
        '<ol>'
        '<li><strong>Part 1 · Seal the pie safe top slit:</strong> seal the rain slit inside the old cupboard; leave its three round left-side vents open.</li>'
        '<li><strong>Part 2 · Install the blocking:</strong> screw three flat <span class="nb">2x6</span> bands flush between studs so any shelf hardware works.</li>'
        '<li><strong>Part 3 · Open-wall check:</strong> write down block, stud, outlet, and pipe readings before drywall hides framing.</li>'
        f'<li><strong>Part 4 · Close in:</strong> hang and tape {HIN(0.5)} drywall air-tight over the cover wall.</li>'
        f'<li><strong>Part 5 · Shelves last:</strong> mount three {HIN(11)} deep walnut shelves after cabinets, counter, stone lip, window trim, paint, and the owner\'s mounting choice.</li>'
        '</ol>'
        '</div>'
        '<div class="panel">'
        '<h2>Where to measure from</h2>'
        '<ul>'
        f'<li><strong>Left to right:</strong> stand facing the south wall (with the window) and hook <span class="nb">0{NB}in.</span> in the southeast corner on your left.</li>'
        f'<li><strong>Heights:</strong> above the finished floor. From bare subfloor, add floor build-up of about {HIN(0.75)} (measure a flooring scrap on site).</li>'
        '<li><strong>Existing trim:</strong> walls and ceiling were demoed to framing; no old wall moulding remains.</li>'
        '</ul>'
        '</div>'
        '</div>'
        '<div class="two-col">'
        '<div class="panel open">'
        '<h2>Decisions and checks on site</h2>'
        '<ul>'
        f'<li><strong>Measure on site:</strong> floor build-up (about {HIN(0.75)}), cleaned slit width, stud centers, pipe near {HIN(20)}, outlets near {HIN(30)} and {HIN(55)}, and window trim outer edge ({HRNG(68.5, 69.5, about_a=True)}).</li>'
        f'<li><strong>Open owner choices:</strong> shelf mounting (steel rods, aluminum rail, or brass brackets); suggested brass-bracket vertical backing; left shelf end ({HIN(2.5)} gap vs. tight to corner cabinet); outlet height ({HIN(42)} vs. {HIN(44)}).</li>'
        '</ul>'
        '</div>'
        '<div class="panel hold">'
        '<h2>Three holds to keep</h2>'
        '<ul>'
        '<li>Do not close the wall over the pie safe until its top slit is sealed from inside.</li>'
        '<li>Do not cut walnut shelves until the installed window trim edge is measured.</li>'
        '<li>Do not drill for shelf brackets until the owner picks the mounting option.</li>'
        '</ul>'
        '</div>'
        '</div>'
    )
    part0 = (
        '<div class="part-group" id="part-0" data-part="Part 0 · Start Here" data-target-screens="1.5" data-target-controls="6" data-target-words="450">'
        + sheet_wrap('Part 0', 'Start Here · Kitchen south wall, with the window',
                     'Three dark walnut shelves and hidden wood blocking',
                     f'Shelves span {HIN(26.5)} to about {HIN(66)} from the southeast corner; bottoms at {HIN(54)}, {HIN(68.25)}, and {HIN(82.5)} above the finished floor.',
                     p0_body, 1, total_pg)
        + '</div>'
    )

    # ---- PART 1 (Page 2): Seal the pie safe top slit (Steps 1 to 4) ----
    p1_body = (
        f'<div class="pie-top">{photo_pie_safe_html()}<div class="svg-box">{svg_pie_slit_side()}</div></div>'
        + step_card(
            'Step 1', 'Inspect the old pie safe from inside and shine a light in the top slit',
            'Look inside the recessed cupboard left of the south window, check for any damp or dark wood near the window base, and shine a flashlight into the thin top slit where the sloped top board meets the back boards (take a quick photo if a camera is handy; helpful record, never a hold).',
            [f'<strong>Old pie safe span, from the southeast corner:</strong> {HRNG(26, 59, about_a=True)} (check outline and top on site)'],
            'Flashlight, tape measure, pencil.',
            'Work strictly from inside the kitchen; never open or seal from outside.',
            'Top slit and the three round vents on the left side panel are located.',
        )
        + step_card(
            'Step 2', 'Mist and hand-scrape loose paint along the top joint',
            'Mist the peeling paint along the top slit with water and scrape loose flakes off by hand down to firm wood, cleaning up chips with a HEPA vacuum.',
            [f'<strong>Cleaned slit width to measure on site:</strong> check whether wider than about {HIN(0.5)}'],
            'Water spray bottle, hand scraper, respirator, drop cloth, HEPA vacuum.',
            'Treat old paint as lead: mist wet and scrape by hand, and never dry-sand or power-grind.',
            'Joint faces are firm, clean, and dry, and paint chips are vacuumed up.',
        )
        + step_card(
            'Step 3', f'Fit a wood strip if wider than {HIN(0.5)}, then press in foam backer rod',
            f'From your slit measurement: if {HIN(0.5)} or narrower, press in foam backer rod; if wider than about {HIN(0.5)}, fit a snug wood strip first, then press closed-cell foam backer rod along the full width.',
            [f'<strong>Wood-strip threshold across cleaned slit:</strong> about {HIN(0.5)}'],
            'Closed-cell foam backer rod, blunt tucking tool, slim wood strip if needed.',
            'Never use canned spray foam alone as the seal, and add no lid or flashing tape.',
            'Foam backer rod sits snug end to end with no daylight showing through.',
        )
        + step_card(
            'Step 4', 'Tool a full-width polyurethane sealant bead and leave side vents open',
            'Run a continuous bead of polyurethane sealant over the backer rod across the full slit width and tool it tight against both wood faces. Leave the three round left-side vents open.',
            [],
            'Caulking gun, exterior-grade polyurethane sealant, tooling stick.',
            'Never cover the three round left-side vents; they let the cavity breathe while the tight cover wall in Part 4 seals the kitchen.',
            'Sealant bonds across the entire top slit with no gaps, and all three round side vents stay open.',
        )
    )
    part1 = (
        '<div class="part-group" id="part-1" data-part="Part 1 · Seal the pie safe top slit" data-target-screens="2.5" data-target-controls="10" data-target-words="600">'
        + sheet_wrap('Part 1', 'Part 1 of 5 · Before closing the recess',
                     'Seal the pie safe top slit',
                     'Complete Steps 1 to 4 from inside the kitchen before framing or drywall covers the recess.',
                     p1_body, 2, total_pg)
        + '</div>'
    )

    # ---- PART 2 (Pages 3 and 4): Install the wood blocking (Steps 5 to 9) ----
    band_tbl = (
        '<table class="band-tbl">'
        '<tr><th>Row</th><th>Center (finished floor)</th><th>Band (finished floor)</th><th>Band (off bare subfloor)</th></tr>'
        f'<tr><td>Row 1</td><td>{HIN(54.75)}</td><td>{HRNG(52, 57.5)}</td><td>{HRNG(52.75, 58.25)}</td></tr>'
        f'<tr><td>Row 2</td><td>{HIN(69)}</td><td>{HRNG(66.25, 71.75)}</td><td>{HRNG(67, 72.5)}</td></tr>'
        f'<tr><td>Row 3</td><td>{HIN(83.25)}</td><td>{HRNG(80.5, 86)}</td><td>{HRNG(81.25, 86.75)}</td></tr>'
        '</table>'
    )
    p2a_body = (
        f'<div class="svg-box lead-svg">{svg_blocking_part2()}</div>'
        + step_card(
            'Step 5', 'Measure floor build-up and check studs, pipe, and outlets',
            'Measure a flooring scrap to confirm build-up above bare subfloor. Check that cover-wall studs over the pie safe are solid top and bottom, and check the pipe and counter outlet boxes.',
            [
                f'<strong>Floor build-up:</strong> about {HIN(0.75)} above bare subfloor (measure scrap)',
                f'<strong>Pipe, from southeast corner:</strong> about {HIN(20)} (check position and top)',
                f'<strong>Outlets, from southeast corner:</strong> about {HIN(30)} and {HIN(55)}',
                f'<strong>Outlet height, above finished floor:</strong> {HIN(42)} or {HIN(44)} (confirm)',
            ],
            'Tape measure, flooring scrap, pencil.',
            f'Confirm whether row centers are taken from finished floor or bare subfloor; the {HIN(5.5)} band covers each shelf either way.',
            f'Build-up is noted, studs are solid, and outlet boxes sit below {HIN(46)}',
        )
        + step_card(
            'Step 6', 'Mark the three horizontal blocking rows across the studs',
            f'Hook <span class="nb">0{NB}in.</span> in the southeast corner to mark the span one bay past each shelf end, then hook on bare subfloor and level three bands across the studs.',
            [f'<strong>Span, from southeast corner:</strong> {HRNG(24, 70)}'],
            'Tape measure, level or laser, pencil.',
            f'Start at {HIN(24)} to clear the insulated pipe near {HIN(20)}',
            f'Three level bands run {HIN(24)} to {HIN(70)} and end on studs.',
            extra_html=band_tbl,
        )
    )
    p2b_body = (
        step_card(
            'Step 7', 'Cut and screw 2x6 blocks flat and flush with stud faces',
            'Cut <span class="nb">2x6</span> blocks snug to each bay along Rows 1 to 3, lay flat with wide face to the kitchen, and screw into studs at both ends.',
            [
                f'<strong>Depth into wall (2x6 flat):</strong> {HIN(1.5)}',
                f'<strong>Height on wall (2x6 flat):</strong> {HIN(5.5)}',
            ],
            f'<span class="nb">2x6</span> lumber, saw, driver, <span class="nb">#10 x 3{NB}in.</span> wood screws (2 per end suggested), straightedge.',
            'Align flush to the kitchen face of deeper old rough-sawn studs, leaving any gap behind.',
            'Straightedge across studs and blocks sits tight and flush.',
            fig_svg=svg_stud_flush(),
        )
        + step_card(
            'Step 8', 'Add vertical backing at brass-bracket lines if confirmed',
            'Ask the owner or site lead whether to add suggested <span class="nb">2x</span> blocks under and between rows at the two brass-bracket lines now.',
            [
                f'<strong>Bracket lines, from southeast corner:</strong> about {HIN(33)} and {HIN(59)}',
                f'<strong>Solid wood height, above finished floor:</strong> {HRNG(46, 86)}',
                f'<strong>Brass bracket lower leg drop:</strong> {HIN(7.375)}',
            ],
            f'<span class="nb">2x6</span> or <span class="nb">2x4</span> blocks, saw, <span class="nb">#10 x 3{NB}in.</span> structural wood screws.',
            f'Shelf 2 and 3 legs reach {HIN(60.875)} and {HIN(75.125)}; stop wood at {HIN(46)} above outlets.',
            f'If approved, flush wood runs {HIN(46)} to {HIN(86)} along both lines.',
        )
        + step_card(
            'Step 9', 'Clear cables behind blocks and add steel nail plates',
            'Confirm with the electrician that no cable or pipe sits behind any block, and hammer steel nail plates over shallow stud holes.',
            [
                f'<strong>No-cable height, above finished floor:</strong> {HRNG(46, 86)}',
                f'<strong>No-cable span, from southeast corner:</strong> {HRNG(24, 70)}',
                f'<strong>Nail-plate threshold from stud face:</strong> within {HIN(1.25)}',
            ],
            f'{HIN(0.0625)} steel nail plates, hammer, flashlight.',
            f'A {HIN(2.5)} bracket screw passes {HIN(0.5)} drywall and {HIN(1.5)} wood, poking {HIN(0.5)} behind the block.',
            'Bays behind blocks are clear of wires, and shallow stud holes have nail plates.',
            fig_svg=svg_screw_nocable(),
        )
    )
    part2 = (
        '<div class="part-group" id="part-2" data-part="Part 2 · Install the wood blocking" data-target-screens="2.5" data-target-controls="10" data-target-words="850">'
        + sheet_wrap('Part 2A', 'Part 2 of 5 · Open framing on the south wall (1 of 2)',
                     'Install the wood blocking: check and mark rows',
                     f'Row centers sit at {HIN(54.75)}, {HIN(69)}, and {HIN(83.25)} above the finished floor ({HSUB(54.75)}, {HSUB(69)}, and {HSUB(83.25)} off bare subfloor).',
                     p2a_body, 3, total_pg, extra_cls='has-cont')
        + sheet_wrap('Part 2B', 'Part 2 of 5 · Open framing on the south wall (2 of 2)',
                     'Install the wood blocking: fasten blocks and protect cables',
                     'Set every block flush with the kitchen face of the studs and keep the screw zone clear of wires.',
                     p2b_body, 4, total_pg, extra_cls='cont')
        + '</div>'
    )

    # ---- PART 3 (Page 5): Open-wall check (Steps 10 to 13) ----
    p3_body = (
        f'<div class="svg-box lead-svg">{svg_open_wall_check()}</div>'
        + step_card(
            'Step 10', 'Measure and write down bottom and top of all three blocking rows',
            'Hook your tape on the bare wood subfloor and write down the installed bottom and top reading of Row 1, Row 2, and Row 3 so brackets hit solid wood after drywall.',
            [
                f'<strong>Target Row 1, up from bare subfloor:</strong> {HRNG(52.75, 58.25)}',
                f'<strong>Target Row 2, up from bare subfloor:</strong> {HRNG(67, 72.5)}',
                f'<strong>Target Row 3, up from bare subfloor:</strong> {HRNG(81.25, 86.75)}',
            ],
            'Tape measure, job notepad, dark marker.',
            None,
            'Bottom and top subfloor heights for all three installed rows are written down.',
        )
        + step_card(
            'Step 11', 'Measure and write down every stud center across the shelf area',
            f'Hook your tape at <span class="nb">0{NB}in.</span> in the southeast corner and write down the center distance of every stud across the cover wall and old wall.',
            [f'<strong>Stud-recording span, from the southeast corner:</strong> {HRNG(20, 76)}'],
            'Tape measure, job notepad.',
            None,
            f'Every stud center from {HIN(20)} to {HIN(76)} is recorded, plus whether brass-bracket backing was added near {HIN(33)} and {HIN(59)}',
        )
        + step_card(
            'Step 12', 'Measure and write down both outlet boxes, the pipe, and cable paths',
            'Write down the distance from the southeast corner and height up from bare subfloor for both counter outlet boxes, the corner pipe, and nearby cables.',
            [
                f'<strong>Corner pipe check spot, from southeast corner:</strong> near {HIN(20)}',
                f'<strong>Cable-route check span, from southeast corner:</strong> {HRNG(24, 70)}',
            ],
            'Tape measure, job notepad.',
            None,
            'Both outlet box centers, pipe position and top height, and clear cable bays are written down.',
        )
        + step_card(
            'Step 13', 'Snap a straight-on open-wall photo with a tape on the subfloor',
            'If a camera is handy, hook a tape measure on the bare subfloor across the three blocking rows and take one straight-on photo showing blocks, studs, outlet boxes, and tape numbers (helpful record, never a hold).',
            [],
            'Tape measure, phone or camera.',
            None,
            'Written open-wall numbers from Steps 10 to 12 are saved with the job notes before drywall begins.',
        )
    )
    part3 = (
        '<div class="part-group" id="part-3" data-part="Part 3 · Open-wall check" data-target-screens="2.5" data-target-controls="10" data-target-words="500">'
        + sheet_wrap('Part 3', 'Part 3 of 5 · Before hanging drywall',
                     'Open-wall check',
                     'Record the exact built positions while framing is still open and easy to read.',
                     p3_body, 5, total_pg)
        + '</div>'
    )

    # ---- PART 4 (Page 6): Close in (Steps 14 to 16) ----
    p4_body = (
        f'<div class="svg-box lead-svg">{svg_close_in()}</div>'
        + step_card(
            'Step 14', 'Confirm pre-drywall holds are met before lifting board',
            'Walk the south wall and confirm that the pie safe top slit is sealed with its three round side vents open (Part 1), blocking and steel nail plates are installed (Part 2), open-wall notes are saved (Part 3), and sink-wall electrical rough-in is complete.',
            [],
            'Saved open-wall notes from Part 3, flashlight.',
            'Stop if the pie safe top slit is unsealed or any wire sits behind a block; fix it while framing is open.',
            'All four pre-drywall items are verified complete.',
        )
        + step_card(
            'Step 15', f'Hang {HIN(0.5)} drywall flat and tight across the cover wall',
            f'Hang {HIN(0.5)} drywall sheets flat against the studs and flush <span class="nb">2x6</span> blocking over the covered pie safe, cutting neat openings around both counter outlet boxes and the south window.',
            [f'<strong>Drywall board thickness:</strong> {HIN(0.5)}'],
            f'{HIN(0.5)} drywall sheets, drywall screws, screw gun, cutout saw, T-square.',
            'Use no stud shims and leave no perimeter gaps; because the pie safe side vents stay open, this cover wall keeps outside air out of the kitchen.',
            'Drywall pulls flat against studs and blocking with no rock, and outlet box faces sit flush.',
        )
        + step_card(
            'Step 16', 'Tape, mud, and seal all seams and edges air-tight, then paint',
            'Tape and finish every flat seam, inside corner, and perimeter joint across the south wall so no air leaks through from the vented pie safe behind it, then prime and paint.',
            [f'<strong>Shelf wall zone to check flat, from southeast corner:</strong> {HRNG(24, 70)}'],
            'Joint tape, joint compound, taping knives, vacuum sander, straightedge, primer and paint.',
            None,
            'Finished wall over the shelf zone is flat, smooth, sealed tight at every edge, and painted.',
        )
    )
    part4 = (
        '<div class="part-group" id="part-4" data-part="Part 4 · Close in" data-target-screens="2.5" data-target-controls="10" data-target-words="450">'
        + sheet_wrap('Part 4', 'Part 4 of 5 · Drywall and air barrier',
                     'Close in the south wall',
                     'Build the cover wall air-tight because the old pie safe side vents remain open behind it.',
                     p4_body, 6, total_pg)
        + '</div>'
    )

    # ---- PART 5 (Page 7): Shelves last (Steps 17 to 19) ----
    p5_body = (
        '<div class="panel hold"><h2>Wait for finishes and the owner\'s mounting choice</h2>'
        '<ul><li>Mount shelves only after the corner wall cabinet and its crown, counter and <span class="nb">4\u00a0in.</span> stone backsplash lip, south window trim, wall paint, and the owner\'s mounting choice are in place.</li></ul></div>'
        f'<div class="svg-box part5-svg">{svg_three_mountings()}</div>'
        + step_card(
            'Step 17', 'Measure the installed window trim edge and cut the walnut shelves',
            f'Hook your tape in the southeast corner and measure to the outer left edge of the installed window trim (and check window head trim height, estimated {HRNG(96, 100, about_a=True)} above finished floor). Cut the three walnut blanks to leave matching end gaps unless the owner chooses scribing tight to the corner cabinet.',
            [
                f'<strong>Window trim outer left edge, from southeast corner:</strong> {HRNG(68.5, 69.5, about_a=True)} (measure trim)',
                f'<strong>Gap at left and right shelf ends:</strong> {HIN(2.5)}',
                f'<strong>Planned shelf span, from southeast corner:</strong> {HRNG(26.5, 66, about_b=True)}',
                f'<strong>Planned shelf length:</strong> about {HIN(39.5)}',
                f'<strong>Planned shelf depth from wall:</strong> {HIN(11)} (confirm with owner)',
            ],
            'Tape measure, fine-tooth saw, dark walnut shelf blanks.',
            'Never cut walnut from the drawing before the real window trim is installed.',
            f'Dry-held shelf blank leaves equal {HIN(2.5)} gaps at the corner cabinet and window trim.',
        )
        + step_card(
            'Step 18', 'Laser-level the three shelf bottom lines above the finished floor',
            'Measure up from the finished floor and project level lines for the three shelf bottoms across the painted wall.',
            [
                f'<strong>Shelf 1 bottom, above finished floor:</strong> {HIN(54)} (matches corner cabinet bottom)',
                f'<strong>Shelf 2 bottom, above finished floor:</strong> {HIN(68.25)}',
                f'<strong>Shelf 3 bottom, above finished floor:</strong> {HIN(82.5)}',
            ],
            'Laser level, tape measure, painter\'s tape for light marks.',
            f'Drawn tops ({HIN(55.75)}, {HIN(70)}, {HIN(84.25)}) assume {HIN(1.75)} walnut; for thinner shelves, confirm with the owner whether bottom or top faces stay at drawn heights.',
            f'Shelf 1 bottom meets the corner cabinet bottom at {HIN(54)}, and all three lines are level.',
        )
        + step_card(
            'Step 19', 'Fasten the chosen hardware into the blocking and mount shelves',
            'Using your Part 3 open-wall notes, drive bracket or rail screws through drywall straight into the <span class="nb">2x6</span> blocking rows, then slide on and level all three shelves.',
            [
                f'<strong>Concealed steel bar span, from southeast corner:</strong> {HRNG(29.25, 63.25)}',
                f'<strong>Aluminum wall rail cut length:</strong> {HRNG(34, 36)}',
                f'<strong>Brass bracket lines, from southeast corner:</strong> about {HIN(33)} and {HIN(59)}',
                f'<strong>Minimum brass bracket clearance to outlet box:</strong> {HIN(4)}',
            ],
            'Drill, pilot bits, driver, level, chosen brackets and structural wood screws.',
            f'With brass brackets, the left outlet near {HIN(30)} sits {HIN(3)} from the {HIN(33)} line; shift one or the other to keep {HIN(4)} clearance.',
            'Every screw bites solid wood blocking, shelves sit level both ways, and end gaps match.',
        )
    )
    part5 = (
        '<div class="part-group" id="part-5" data-part="Part 5 · Shelves last" data-target-screens="2.5" data-target-controls="10" data-target-words="650">'
        + sheet_wrap('Part 5', 'Part 5 of 5 · Final trim stage',
                     'Shelves last',
                     'Wait until cabinets, counter, stone lip, window trim, paint, and the owner\'s mounting pick are ready.',
                     p5_body, 7, total_pg)
        + '</div>'
    )

    # ---- SHOPPING LIST (Page 8): Dedicated shopping & hardware page ----
    shop_body = (
        '<div class="panel">'
        '<h2>Measure on site before buying quantities</h2>'
        '<ul>'
        '<li>Check what is already on site first (lumber, screws, backer rod, sealant, nail plates, drywall).</li>'
        f'<li>Measure the cleaned pie-safe slit width (Part 1) and stud bays from {HIN(24)} to {HIN(70)} (Part 2) before buying extra stock.</li>'
        '<li>Wait for the owner\'s mounting pick before ordering shelf brackets or milling final walnut thickness.</li>'
        '</ul>'
        '</div>'
        '<table class="shop">'
        '<tr><th>Part</th><th>Item</th><th>Specification</th></tr>'
        f'<tr><td>Part 1 · Pie safe</td><td>Closed-cell foam backer rod</td><td>Sized snug to cleaned top slit; add wood strip first if slit exceeds about {HIN(0.5)}</td></tr>'
        '<tr><td>Part 1 · Pie safe</td><td>Polyurethane sealant</td><td>Exterior-grade polyurethane cartridge for wood joint (never spray foam alone)</td></tr>'
        '<tr><td>Part 1 · Pie safe</td><td>Lead-safe prep kit</td><td>Water spray bottle, hand scraper, respirator, drop cloth, HEPA vacuum</td></tr>'
        f'<tr><td>Part 2 · Blocking</td><td><span class="nb">2x6</span> framing lumber</td><td>Kiln-dried framing stock ({HIN(1.5)} by {HIN(5.5)}), three rows across {HRNG(24, 70)} plus vertical backing if approved</td></tr>'
        f'<tr><td>Part 2 · Blocking</td><td>Structural wood screws</td><td><span class="nb">#10 x 3{NB}in.</span> structural wood screws (2 per block end suggested)</td></tr>'
        f'<tr><td>Part 2 · Blocking</td><td>Steel nail plates</td><td>{HIN(0.0625)} steel nail plates wherever a drilled stud hole sits within {HIN(1.25)} of stud face</td></tr>'
        f'<tr><td>Part 4 · Close in</td><td>Drywall and finish</td><td>{HIN(0.5)} drywall sheets, screws, joint tape, compound, primer, and paint</td></tr>'
        f'<tr><td>Part 5 · Shelves</td><td>Dark walnut blanks (3)</td><td>About {HIN(39.5)} long (cut to window trim) by {HIN(11)} deep; {HRNG(1.75, 2)} thick for steel rods, or {HRNG(1.25, 1.5)} thick for rail or brass</td></tr>'
        '</table>'
        '<div class="panel open">'
        '<h2>Candidate shelf-mounting hardware (open — owner picks one option later)</h2>'
        '</div>'
        '<table class="shop">'
        '<tr><th>Mounting option</th><th>Candidate product and fasteners</th></tr>'
        f'<tr><td><strong>1. Concealed steel rods</strong><br>(recommended)</td><td>Shelfology Aksel HD, {HIN(34)} concealed steel floating bracket, item SHF160856 (three {HIN(0.5)} by {HIN(6)} rods), three total; at least six <span class="nb">#12 x 2‑1/2{NB}in.</span> pan or truss-head structural wood screws per bar into blocking.</td></tr>'
        f'<tr><td><strong>2. Aluminum rail</strong></td><td>Hovr Classic ({HIN(1.5)} shelf) or Hovr Slim ({HIN(1.25)} shelf) interlocking aluminum bracket system, three sets cut to {HRNG(34, 36)} in routed back slot; fasten per maker\'s instructions.</td></tr>'
        f'<tr><td><strong>3. Cast brass brackets</strong></td><td>Solid cast brass L-brackets, about {HIN(9.875)} deep by {HIN(7.375)} high, six total (two per shelf); such as House of Antique Hardware classic cast brass or Rejuvenation {HIN(10)} solid brass, with <span class="nb">#10</span> or <span class="nb">#12</span> brass wood screws.</td></tr>'
        '</table>'
    )
    shop = (
        '<div class="part-group" id="part-shop" data-part="Shopping List · Supplies and candidate hardware" data-target-screens="1.5" data-target-controls="6" data-target-words="500">'
        + sheet_wrap('Shopping List', 'Shopping list · Supplies and candidate hardware',
                     'Supplies by part and candidate shelf hardware',
                     'Product numbers appear only on this shopping page; wait for the owner\'s mounting pick before ordering brackets.',
                     shop_body, 8, total_pg)
        + '</div>'
    )

    doc_title = 'Unit 4 — Kitchen South Wall: Walnut Shelves and Wood Blocking (Guided Plan, Rev R1, EN, staged)'
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(doc_title)}</title>\n<style>{GUIDED_CSS}</style>\n</head>\n'
        '<body>\n<main id="guided-out">\n'
        + '\n'.join([part0, part1, part2, part3, part4, part5, shop])
        + '\n</main>\n</body>\n</html>\n'
    )


GUIDED_BANNED = bp.BANNED + [
    r'\bAFF\b',
    r'\bO\.?C\.?\b',
    r'\btyp\.?\b',
    r'\bSE\b',
    r'\bSW\b',
    r'\bNE\b',
    r'\bNW\b',
    r'\bM[123]\b',
    r'\bWDC\d+\b',
    r'\bSB\d+\b',
    r'\bLS\d+\b',
    r'\bB15\b',
    r'Sheet\s+\d',
    r'->|<-|→|←|↔|⇒|=>',
    r'>=|<=|≥|≤',
    r'!',
    r'\b(?:permit|inspection)\b',
]


def run_guided_checks(html_path: pathlib.Path, save_audit_path: pathlib.Path | None = None) -> int:
    text = html_path.read_text(encoding='utf-8')
    _t = re.sub(r'<img[^>]*src="data:image/[^"]+"[^>]*>', '', text)
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in _t]

    step_only_html = text.split('<div class="part-group" id="part-shop"')[0]
    step_plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', ' ', step_only_html, flags=re.S))
    sku_on_steps = re.findall(r'\b(?:SHF\d+|Shelfology|Aksel|Hovr|Rejuvenation|Antique Hardware)\b', step_plain, flags=re.I)

    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
    words = sorted({m.group(0) for pat in GUIDED_BANNED for m in re.finditer(pat, plain)})

    multi_meas: list[str] = []
    for ul in re.findall(r'<ul class="m">(.*?)</ul>', text, flags=re.S):
        for li in re.findall(r'<li>(.*?)</li>', ul, flags=re.S):
            li_txt = htmllib.unescape(re.sub(r'<[^>]+>', '', li)).replace(NB, ' ').replace(NBH, '-')
            val_part = li_txt.split(':', 1)[-1]
            hits = re.findall(r'\d+(?:-\d+/\d+|/\d+)?\s*in\.', val_part)
            if len(hits) > 2 or (len(hits) == 2 and ' to ' not in val_part and ' or ' not in val_part and ' and ' not in val_part):
                multi_meas.append(li_txt)

    cps = subprocess.run([sys.executable, str(REPO_ROOT / 'tools' / 'check_print_sheets.py'), str(html_path)],
                         capture_output=True, text=True)
    cps_bad = 0 if cps.returncode == 0 else 1
    print(cps.stdout.strip())

    pw_py = pathlib.Path('/Users/tisavo/Code/unit4-wiki-pages/.venv/bin/python3')
    if not pw_py.exists():
        pw_py = pathlib.Path(sys.executable)

    audit_code = r"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

html_path = pathlib.Path(sys.argv[1])
chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=chrome_bin if pathlib.Path(chrome_bin).exists() else None)

    p_print = browser.new_page(viewport={"width": 1024, "height": 1200})
    p_print.goto(html_path.as_uri(), wait_until="load")
    p_print.emulate_media(media="print")
    print_res = p_print.evaluate('''() => {
      const PX_TO_PT = 72.0 / 96.0;
      const out = [];
      document.querySelectorAll('section.sheet').forEach((sh, idx) => {
        const sid = sh.dataset.sid || ('Page-' + (idx + 1));
        const f = [];
        const sr = sh.getBoundingClientRect();
        const sm = sh.querySelector('.sheet-main');
        if (sh.scrollHeight > sh.clientHeight + 2) {
          f.push(`vertical overflow (${sh.scrollHeight} > ${sh.clientHeight})`);
        }
        if (sm && sm.scrollHeight > sm.clientHeight + 1) {
          f.push(`sheet-main vertical overflow (${sm.scrollHeight} > ${sm.clientHeight})`);
        }
        if (sh.scrollWidth > sh.clientWidth + 2) {
          f.push(`horizontal overflow (${sh.scrollWidth} > ${sh.clientWidth})`);
        }
        let minHtmlPt = 99, minSvgPt = 99, labels = 0;
        const w = document.createTreeWalker(sh, NodeFilter.SHOW_TEXT);
        while (w.nextNode()) {
          const n = w.currentNode;
          if (!n.textContent.trim()) continue;
          const pe = n.parentElement;
          if (pe.closest('svg')) continue;
          const pt = parseFloat(getComputedStyle(pe).fontSize) * PX_TO_PT;
          minHtmlPt = Math.min(minHtmlPt, pt);
          if (pt < 7.95) f.push(`HTML text < 8pt (${pt.toFixed(2)}pt): "${n.textContent.trim().slice(0, 40)}"`);
        }
        sh.querySelectorAll('span.nb').forEach(nb => {
          if (nb.getClientRects().length > 1) f.push(`split .nb in print: "${nb.textContent.trim()}"`);
        });
        sh.querySelectorAll('svg').forEach(svg => {
          const sb = svg.getBoundingClientRect();
          const vb = svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width ? svg.viewBox.baseVal.width : sb.width;
          const k = sb.width / vb;
          if (sb.left < sr.left - 2 || sb.right > sr.right + 2 || sb.bottom > sr.bottom + 2) {
            f.push(`svg outside sheet: ${svg.id}`);
          }
          const ts = [...svg.querySelectorAll('text')].map(t => ({
            s: (t.textContent || '').trim(),
            r: t.getBoundingClientRect(),
            pt: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k * PX_TO_PT
          })).filter(x => x.s.length > 0);
          labels += ts.length;
          ts.forEach(a => {
            minSvgPt = Math.min(minSvgPt, a.pt);
            if (a.pt < 7.95) f.push(`SVG label < 8pt (${a.pt.toFixed(2)}pt) in ${svg.id}: "${a.s}"`);
            if (a.r.left < sb.left - 2 || a.r.right > sb.right + 2 || a.r.top < sb.top - 2 || a.r.bottom > sb.bottom + 2) {
              f.push(`SVG label clipped in ${svg.id}: "${a.s}"`);
            }
          });
          for (let i = 0; i < ts.length; i++) {
            for (let j = i + 1; j < ts.length; j++) {
              const a = ts[i].r, b = ts[j].r;
              const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
              const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
              if (ox > 2.5 && oy > 3.5) {
                f.push(`SVG overlap in ${svg.id}: "${ts[i].s}" / "${ts[j].s}"`);
              }
            }
          }
        });
        out.push({page: idx + 1, sid, minHtmlPt: +minHtmlPt.toFixed(2), minSvgPt: minSvgPt === 99 ? null : +minSvgPt.toFixed(2), labels, findings: f});
      });
      return out;
    }''')

    p_mob = browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    p_mob.goto(html_path.as_uri(), wait_until="load")
    mob_res = p_mob.evaluate('''() => {
      const horizOverflow = document.documentElement.scrollWidth > window.innerWidth;
      const parts = [];
      document.querySelectorAll('.part-group').forEach(pg => {
        const r = pg.getBoundingClientRect();
        const screens = +(r.height / 844.0).toFixed(2);
        const targetScreens = parseFloat(pg.dataset.targetScreens || '2.5');
        const controls = pg.querySelectorAll('a, button, input, select, summary').length;
        const targetControls = parseInt(pg.dataset.targetControls || '10', 10);
        const words = (pg.innerText || '').trim().split(/\\s+/).filter(Boolean).length;
        const targetWords = parseInt(pg.dataset.targetWords || '700', 10);
        const f = [];
        if (screens > targetScreens) f.push(`over screen target (${screens} > ${targetScreens})`);
        if (controls > targetControls) f.push(`over control target (${controls} > ${targetControls})`);
        if (words > targetWords) f.push(`over word target (${words} > ${targetWords})`);
        pg.querySelectorAll('span.nb').forEach(nb => {
          if (nb.getClientRects().length > 1) f.push(`split .nb on mobile: "${nb.textContent.trim()}"`);
        });
        let minMobSvgPx = 99;
        pg.querySelectorAll('svg').forEach(svg => {
          const sb = svg.getBoundingClientRect();
          if (!sb.width) return;
          const vb = svg.viewBox && svg.viewBox.baseVal && svg.viewBox.baseVal.width ? svg.viewBox.baseVal.width : sb.width;
          const k = sb.width / vb;
          svg.querySelectorAll('text').forEach(t => {
            if (!t.textContent.trim()) return;
            const px = parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k;
            minMobSvgPx = Math.min(minMobSvgPx, px);
            if (px < 10.2) f.push(`mobile SVG text too small (${px.toFixed(2)}px) in ${svg.id}: "${t.textContent.trim()}"`);
          });
        });
        parts.push({
          id: pg.id,
          part: pg.dataset.part,
          heightPx: Math.round(r.height),
          screens,
          targetScreens,
          controls,
          targetControls,
          words,
          targetWords,
          minMobSvgPx: minMobSvgPx === 99 ? null : +minMobSvgPx.toFixed(2),
          findings: f
        });
      });
      return {scrollWidth: document.documentElement.scrollWidth, innerWidth: window.innerWidth, horizOverflow, parts};
    }''')
    browser.close()

print(json.dumps({"print": print_res, "mobile": mob_res}))
"""
    with tempfile.NamedTemporaryFile('w', suffix='.py', delete=False) as tf:
        tf.write(audit_code)
        tf_path = pathlib.Path(tf.name)
    try:
        ar = subprocess.run([str(pw_py), str(tf_path), str(html_path)], check=True, capture_output=True, text=True)
    finally:
        tf_path.unlink(missing_ok=True)

    data = json.loads(ar.stdout)
    if save_audit_path:
        save_audit_path.write_text(json.dumps(data, indent=2), encoding='utf-8')
    p_sheets = data['print']
    mob = data['mobile']

    p_fnd = [(s['sid'], x) for s in p_sheets for x in s['findings']]
    m_fnd = [(p['id'], x) for p in mob['parts'] for x in p['findings']]
    if mob['horizOverflow']:
        m_fnd.append(('viewport', f"scrollWidth={mob['scrollWidth']} > innerWidth={mob['innerWidth']}"))

    print(
        f"{STEM} PRINT: {len(p_sheets)} sheets · min HTML {min(s['minHtmlPt'] for s in p_sheets)}pt · "
        f"min SVG {min(s['minSvgPt'] for s in p_sheets if s['minSvgPt'])}pt · "
        f"external={static or 'none'} · banned={words or 'none'} · step_skus={sku_on_steps or 'none'} · "
        f"multi_meas={multi_meas or 'none'} · print_findings={len(p_fnd)}"
    )
    for sid, x in p_fnd:
        print(f"   [PRINT {sid}] {x}")

    print(f"{STEM} MOBILE 390x844: scrollWidth={mob['scrollWidth']}/{mob['innerWidth']} · mobile_findings={len(m_fnd)}")
    for p in mob['parts']:
        verdict = 'PASS' if not p['findings'] else 'FAIL'
        print(
            f"   [{verdict}] {p['part']}: {p['screens']}/{p['targetScreens']} screens ({p['heightPx']}px) · "
            f"{p['controls']}/{p['targetControls']} controls · {p['words']}/{p['targetWords']} words · "
            f"minSVG={p['minMobSvgPx']}px"
        )
        for x in p['findings']:
            print(f"      -> {x}")

    return len(static) + len(words) + len(sku_on_steps) + len(multi_meas) + cps_bad + len(p_fnd) + len(m_fnd)


def main() -> int:
    html_str = build_guided_html()
    HTML_OUT.write_text(html_str, encoding='utf-8')
    print(f"Wrote {HTML_OUT} ({len(html_str)} bytes)")
    if '--no-pdf' not in sys.argv:
        bp.build_pdf(HTML_OUT)
    save_json = pathlib.Path(sys.argv[sys.argv.index('--save-audit') + 1]) if '--save-audit' in sys.argv else None
    bad = run_guided_checks(HTML_OUT, save_audit_path=save_json)
    print("GUIDED AUDIT:", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
