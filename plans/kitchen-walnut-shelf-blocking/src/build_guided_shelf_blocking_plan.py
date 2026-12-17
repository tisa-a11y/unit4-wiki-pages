#!/usr/bin/env python3
"""Kitchen South Wall: Walnut Shelves and Hardware Blocking — Guided Plan (Rev R1, EN, staged).

Reuses the single geometry dictionary D, Svg builder, fraction helpers, mini key plan,
embedded pie-safe photo, and plain-Chrome PDF builder from build_shelf_blocking_plan.py
so zero measurements can drift between the Builder Plan and the Guided Plan.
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
    """Compact unit key map highlighting the kitchen and the south wall (no codes)."""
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
# -----------------------------------------------------------------------------

def svg_intro_design() -> str:
    """Opening elevation of the finished south wall showing clear 2-1/2 in. gaps and localized blocking."""
    w, h = 440, 274
    g = bp.Svg(w, h, 'svg-g-intro', 'Finished south wall design showing three walnut shelves with 2-1/2 in. gaps at both cabinet and window trim')
    s = 1.88
    ox, top = 136, 26
    X = lambda x: ox + x * s
    Y = lambda z: top + (D['ceiling'] - z) * s

    g.line(ox + 20, 12, ox + 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, ox + 2, 12, -1, 0, C['primary'], 4.5)
    g.text(ox + 24, 16, f'Left corner (0{NB}in.)', size=13.4, weight=700, fill=C['primary'])

    g.text(X(D['wall']) - 22, 16, 'Back door', size=13.4, weight=700, fill=C['primary'], anchor='end')
    g.line(X(D['wall']) - 18, 12, X(D['wall']) - 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(D['wall']) - 2, 12, 1, 0, C['primary'], 4.5)

    g.rect(X(0), Y(D['ceiling']), D['wall'] * s, D['ceiling'] * s, fill=C['wall'], stroke=C['fg'], sw=1.4)
    g.rect(X(0), Y(D['ceiling']), D['wall'] * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=0.8)

    px0, px1 = D['pie']
    g.rect(X(px0), Y(103), (px1 - px0) * s, (103 - D['counter']) * s, fill='none', stroke=C['open'], sw=1.1, dash='4 3')
    g.text(X((px0 + px1) / 2), Y(109), 'Pie safe behind wall', size=13.5, fill=C['open'], anchor='middle', weight=700, halo=True)

    for x0, x1, _ in D['bases']:
        g.rect(X(x0), Y(D['counter'] - 1.5), (x1 - x0) * s, (D['counter'] - 1.5) * s, fill=C['cabfill'], stroke=C['cab'], sw=0.8)
    f0, f1 = D['filler']
    g.rect(X(f0), Y(D['counter'] - 1.5), (f1 - f0) * s, (D['counter'] - 1.5) * s, fill='#ffffff', stroke=C['cab'], sw=0.8, dash='3 2')
    g.rect(X(0), Y(D['counter']), f1 * s, 1.5 * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)
    g.rect(X(0), Y(D['upstand']), f1 * s, 4.0 * s, fill=C['stonefill'], stroke=C['stone'], sw=0.7)
    g.text(X(55), Y(16), 'Bases & dishwasher', size=13.5, anchor='middle', weight=700, fill=C['fg'], halo=True)

    ux0, ux1, ub, ut = D['upper']
    g.rect(X(ux0), Y(ut), (ux1 - ux0) * s, (ut - ub) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.0)
    c0, c1, cx = D['crown']
    g.rect(X(0), Y(c1), cx * s, (c1 - c0) * s, fill=C['crownfill'], stroke=C['crown'], sw=0.8)
    g.text(X(12), Y(74), 'Cab.', size=13.5, anchor='middle', weight=700, halo=True)

    # Subtle dashed localized hardware patches ONLY (never full-row bars)
    for x0, x1 in D['lr_x']:
        for z0, z1 in D['lr_z']:
            g.rect(X(x0), Y(z1), (x1 - x0) * s, (z1 - z0) * s, fill='none', stroke=C['ret'], sw=0.9, dash='2 2')
    mx0, mx1 = D['mid_x']
    for z0, z1 in D['mid_z']:
        g.rect(X(mx0), Y(z1), (mx1 - mx0) * s, (z1 - z0) * s, fill='none', stroke=C['ret'], sw=0.9, dash='2 2')

    # Window trim frame + Window (drawn before shelves so zero overlap)
    wx0, wx1 = D['win']
    ce0, _ = D['casing_edge']
    cw = wx0 - ce0
    g.rect(X(ce0), Y(D['head'] + cw), (wx1 - wx0 + 2 * cw) * s, (D['head'] - D['sill'] + 2 * cw) * s, fill='#f7f4ee', stroke=C['open'], sw=1.0, dash='4 2')
    g.rect(X(wx0), Y(D['head']), (wx1 - wx0) * s, (D['head'] - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.1)
    g.text(X((wx0 + wx1) / 2), Y(74), 'Window', size=13.5, anchor='middle', weight=700)

    # Three walnut open shelves with clear 2-1/2 in. gaps on both sides
    sx0, sx1 = D['shelf_x']
    for b in D['shelf_bottoms']:
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, max(D['shelf_t'] * s, 3.8), fill='#5b3a23', stroke='#3a2414', sw=0.8)
    g.text(X(46.25), Y(89), 'Shelves', size=13.4, fill='#4a2d18', anchor='middle', weight=800, halo=True)

    d0, d1 = D['door']
    g.rect(X(d0), Y(D['door_h']), (d1 - d0) * s, D['door_h'] * s, fill='#f3f1ec', stroke=C['fg'], sw=1.0)
    g.text(X((d0 + d1) / 2), Y(38), 'Door', size=13.5, anchor='middle', weight=700)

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
    g.hdim(X(0), X(D['wall']), by, f'Window wall: {TIN(D["wall"])} wide (facing wall)', size=13.4, below=False)
    return g.render()


def svg_pie_slit_side() -> str:
    """Part 1 close-up diagram of ONLY the pie safe top gap (foam backer rod first, then sealant; vents open)."""
    w, h = 440, 188
    g = bp.Svg(w, h, 'svg-g-pie', 'Side view of the pie safe top gap showing foam backer rod pushed in first, polyurethane sealant over it, and side vents left open')
    g.text(10, 17, 'Top joint close-up (side view, not to scale)', size=13.8, weight=700, fill=C['primary'])

    g.rect(28, 28, 22, 132, fill='#e7ddc9', stroke=C['ctx'], sw=1.1)
    g.text(54, 177, 'Back boards', size=13.5, anchor='middle', fill=C['muted'], weight=700)

    g.poly([(50, 108), (355, 74), (355, 85), (50, 119)], fill='#c9b08a', stroke='#7a6040', sw=1.1)
    g.text(225, 119, 'Sloped top board of pie safe', size=13.5, anchor='middle', weight=700)

    # 1) Foam backer rod first
    g.circle(58, 110, 6.5, fill='#ffffff', stroke=C['primary'], sw=1.6)
    g.line(62, 103, 108, 42, stroke=C['primary'], sw=1.2)
    g.text(114, 41, '1. Push foam backer rod in first', size=13.6, fill=C['primary'], weight=800)

    # 2) Polyurethane sealant over it
    g.poly([(50, 99), (70, 95), (70, 103), (50, 107)], fill=C['open'], op=0.9)
    g.line(72, 97, 128, 63, stroke=C['open'], sw=1.2)
    g.text(134, 64, '2. Polyurethane sealant over rod', size=13.6, fill=C['open'], weight=800)

    # 3) Open side vents
    g.circle(84, 140, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.circle(102, 140, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.circle(120, 140, 6, fill='#e6f1e8', stroke=C['lock'], sw=1.5)
    g.text(134, 145, '3. Side vents stay open for airflow', size=13.5, fill=C['lock'], weight=800)
    g.line(50, 158, 370, 158, stroke='#9a8a70', sw=2.3)
    return g.render()


def photo_pie_safe_html() -> str:
    p = HERE.parent / 'assets' / 'pie-safe-top-slit.jpg'
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return (
        '<figure class="photo-fig">'
        f'<img alt="Whole upright close-up photo looking up inside the top of the old pie safe on the south wall" '
        f'src="data:image/jpeg;base64,{b64}">'
        '<figcaption>Stand in the kitchen left of the window and look up inside the pie safe: '
        'the sloped top board meets the back boards in a tiny, uneven top gap (daylight at left). '
        'Round left-side vents stay open so moisture can evaporate.</figcaption>'
        '</figure>'
    )


def photo_backer_rod_html() -> str:
    p = HERE.parent / 'assets' / 'foam-backer-rod-example.jpg'
    b64 = base64.b64encode(p.read_bytes()).decode('ascii')
    return (
        '<figure class="photo-fig ref-rod">'
        f'<img alt="Example photo of flexible grey closed-cell foam backer rod" '
        f'src="data:image/jpeg;base64,{b64}">'
        '<figcaption><strong>Example photo:</strong> flexible grey closed-cell foam backer rod (compresses into uneven gaps).</figcaption>'
        '</figure>'
    )


def photo_mounting_options_html() -> str:
    opts = [
        ('Option 1: Concealed steel rods', 'mount-opt1-steel-rods.jpg',
         'Real-life example photo of concealed steel wall bar with round rods sliding into solid wood shelf',
         f'Steel wall bar with 3 round rods hidden inside a {HIN(1.75)} to {HIN(2)} walnut plank (clean floating look).'),
        ('Option 2: Aluminum rail', 'mount-opt2-aluminum-rail.jpg',
         'Real-life example photo of extruded aluminum rail inside routed back slot with bottom set screw',
         f'Interlocking aluminum rail recessed into a routed back slot ({HIN(1.25)} or {HIN(1.5)} walnut) with bottom set screws.'),
        ('Option 3: Cast brass brackets', 'mount-opt3-brass-brackets.jpg',
         'Real-life example photo of solid cast brass under-shelf L-bracket mounted on wall',
         f'Two exposed solid cast brass L-brackets per shelf ({HIN(7.375)} leg down wall; {HIN(1.25)} to {HIN(1.5)} walnut).'),
    ]
    cards = []
    for title, fn, alt, cap in opts:
        b64 = base64.b64encode((HERE.parent / 'assets' / fn).read_bytes()).decode('ascii')
        cards.append(
            '<figure class="photo-fig mount-card">'
            f'<div class="mount-hdr">{title}</div>'
            f'<img alt="{esc(alt)}" src="data:image/jpeg;base64,{b64}">'
            f'<figcaption>{cap}</figcaption>'
            '</figure>'
        )
    return '<div class="mount-grid">' + ''.join(cards) + '</div>'


def svg_blocking_part2() -> str:
    """Part 2 lead drawing: starts at 0 in. left corner through window, showing 2-1/2 in. gaps and 3 localized columns."""
    w, h = 440, 298
    g = bp.Svg(w, h, 'svg-g-part2', 'Window wall from 0 in. left corner to 76 in. showing 2-1/2 in. end gaps and 3 localized hardware columns')
    s = 4.55
    x_lo, x_hi, z_lo, z_hi = 0.0, 76.0, 38.0, 88.0
    ox, top = 14, 42
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda z: top + (z_hi - z) * s

    g.line(ox + 18, 12, ox + 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, ox + 2, 12, -1, 0, C['primary'], 4.5)
    g.text(ox + 23, 16, f'Left corner (0{NB}in.)', size=13.2, weight=700, fill=C['primary'])
    g.text(X(x_hi) - 24, 16, 'Toward window', size=13.2, weight=700, fill=C['primary'], anchor='end')
    g.line(X(x_hi) - 20, 12, X(x_hi) - 6, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(x_hi) - 4, 12, 1, 0, C['primary'], 4.5)

    # Short, crisp column labels cleanly separated above the wall
    g.text(X(32.5), 35, 'Left', size=13.2, anchor='middle', fill=C['primary'], weight=800)
    g.text(X(46.25), 35, 'Center', size=13.2, anchor='middle', fill=C['primary'], weight=800)
    g.text(X(60.0), 35, 'Right', size=13.2, anchor='middle', fill=C['primary'], weight=800)

    g.rect(X(x_lo), Y(z_hi), (x_hi - x_lo) * s, (z_hi - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    g.line(X(0), Y(z_hi), X(0), Y(z_lo), stroke=C['open'], sw=2.4)
    g.circle(X(0), Y(z_lo), 3.8, fill=C['open'])
    g.rect(X(x_lo), Y(D['upstand']), (x_hi - x_lo) * s, (D['upstand'] - z_lo) * s, fill=C['stonefill'], stroke=C['stone'], sw=0.8)

    # Left corner upper cabinet (0 to 24 in.)
    g.rect(X(0), Y(z_hi), 24 * s, (z_hi - 54) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.0)
    g.text(X(12), Y(74), 'Corner', size=13.2, anchor='middle', weight=700, halo=True)
    g.text(X(12), Y(67.5), 'cabinet', size=13.2, anchor='middle', weight=700, halo=True)

    # Window trim (68-1/2 to 72-7/8 in.) + Window (72-7/8 to 76 in.)
    ce0 = D['casing_edge'][0]
    wx0 = D['win'][0]
    g.rect(X(ce0), Y(z_hi), (wx0 - ce0) * s, (z_hi - D['sill'] + 1) * s, fill='#f7f4ee', stroke=C['open'], sw=1.2, dash='4 2')
    g.text(X((ce0 + wx0) / 2) + 4, Y(70), 'Trim', size=13.0, anchor='middle', fill=C['open'], weight=800, rot=-90)
    g.rect(X(wx0), Y(z_hi), (x_hi - wx0) * s, (z_hi - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.0)

    # ONLY the localized hardware mounting patches (never full-width bars!)
    for x0, x1 in D['lr_x']:
        for z0, z1 in D['lr_z']:
            g.rect(X(x0), Y(z1), (x1 - x0) * s, (z1 - z0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)
    mx0, mx1 = D['mid_x']
    for z0, z1 in D['mid_z']:
        g.rect(X(mx0), Y(z1), (mx1 - mx0) * s, (z1 - z0) * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.3)

    # Three walnut shelves (26-1/2 to 66 in.) showing clear 2-1/2 in. gaps on BOTH sides
    sx0, sx1 = D['shelf_x']
    for idx, b in enumerate(D['shelf_bottoms'], start=1):
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, D['shelf_t'] * s, fill='#8a5a36', stroke='#3a2414', sw=1.1, op=0.86)
        g.text(X(46.25), Y(b + D['shelf_t'] + 1.8), f'Shelf {idx}: {TIN(b)}', size=13.0, anchor='middle', fill='#3a2414', weight=800, halo=True)

    # Gap tick guides at 24..26.5 and 66..68.5
    for gx0, gx1 in ((24.0, sx0), (sx1, ce0)):
        g.line(X(gx0), Y(54.0), X(gx0), Y(46.5), stroke='#5b3a23', sw=0.9, dash='2 2')
        g.line(X(gx1), Y(54.0), X(gx1), Y(46.5), stroke='#5b3a23', sw=0.9, dash='2 2')

    # Pipe near 20 in. + outlet boxes at 42 in.
    g.line(X(D['pipe']), Y(z_lo), X(D['pipe']), Y(51), stroke=C['crimson'], sw=2.0, dash='3 3')
    g.text(X(D['pipe']) - 3, Y(48), 'Pipe', size=13.0, fill=C['crimson'], anchor='end', weight=700, halo=True)

    for xx, nm in ((D['s1'], 'Left box'), (D['s2'], 'Right box')):
        g.rect(X(xx) - 7, Y(D['s_aff_e']) - 4.5, 14, 9, fill='#ffffff', stroke=C['primary'], sw=1.5)
        g.text(X(xx), Y(D['s_aff_e']) - 7, nm, size=13.0, anchor='middle', weight=700, fill=C['primary'], halo=True)

    # Right height ticks
    rxl = X(x_hi) + 4
    for z, dy in [(85.0, 4), (74.5, 5), (70.75, 5), (60.25, 5), (56.5, 5), (46.0, 5)]:
        g.line(X(x_hi), Y(z), rxl + 3, Y(z), stroke=C['fg'], sw=0.8)
        g.text(rxl + 6, Y(z) + dy, TIN(z), size=13.0, weight=700)

    g.text(X(0) + 4, Y(z_lo) + 22, f'0{NB}in. left corner', size=13.2, fill=C['open'], weight=800)
    g.hdim(X(sx0), X(sx1), Y(z_lo) + 10, f'Shelves: {TRNG(26.5, 66, about_b=True)}', size=13.2, below=True)
    return g.render()


def svg_screw_nocable() -> str:
    """Side section showing bracket screw tip behind blocking patch."""
    w, h = 272, 114
    g = bp.Svg(w, h, 'svg-g-nocable', 'Side section showing bracket screw tip reaching behind blocking patch')
    g.text(8, 13, 'Side view: keep wires clear', size=11.5, weight=700, fill=C['primary'])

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

    g.text(X(-4.2), 34, 'Wood block', size=11.4, anchor='end', weight=700)
    g.text(X(-4.2), 59, 'Screw tip:', size=11.4, anchor='end', fill=C['crimson'], weight=800)
    g.text(X(-4.2), 73, 'no wires here', size=11.4, anchor='end', fill=C['crimson'], weight=700)

    g.text(X(0.4), 29, f'{TIN(0.5)} drywall', size=11.4, weight=700)
    g.text(X(5.5), Y(55.75) - 4, f'Shelf ({TIN(11)})', size=11.4, anchor='middle', weight=700)
    g.text(136, 109, '1/16 in. nail plates on shallow holes', size=11.4, fill=C['fg'], anchor='middle', weight=700)
    return g.render()


def svg_open_wall_check() -> str:
    """Part 3 diagram showing the two tape zero hooks + localized patches."""
    w, h = 440, 178
    g = bp.Svg(w, h, 'svg-g-part3', 'Open-wall tape measurement diagram from the southeast corner and bare wood subfloor')
    g.text(10, 16, 'Two tape hooks before drywall closes the wall', size=13.8, weight=700, fill=C['primary'])

    wx, wy, ww, wh = 86, 26, 330, 118
    g.rect(wx, wy, ww, wh, fill=C['wall'], stroke=C['fg'], sw=1.3)

    for sx in (124, 170, 218, 266, 314, 364):
        g.rect(sx - 3.5, wy, 7, wh, fill='#efe6d6', stroke='#b8a58a', sw=0.7)

    for ry in (36, 66, 96):
        g.rect(144, ry, 42, 18, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
        g.rect(226, ry, 34, 13, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
        g.rect(300, ry, 42, 18, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=1.0)
    g.text(244, 58, 'Record installed block & stud spots', size=13.5, anchor='middle', weight=800, halo=True)

    g.line(116, 102, 116, 144, stroke=C['crimson'], sw=2.0, dash='3 3')
    g.rect(160, 124, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.4)
    g.rect(288, 124, 16, 10, fill='#ffffff', stroke=C['primary'], sw=1.4)
    g.text(232, 134, 'Outlets', size=13.5, fill=C['primary'], anchor='middle', weight=700, halo=True)

    g.line(wx, 156, wx + 250, 156, stroke=C['open'], sw=2.2)
    arrow_poly(g, wx + 254, 156, 1, 0, C['open'], 5.0)
    g.circle(wx, 156, 4.0, fill=C['open'])
    g.text(wx + 8, 171, f'Hook 1: left corner (0{NB}in., pull toward window)', size=13.4, fill=C['open'], weight=800)

    g.line(68, wy + wh, 68, wy + 16, stroke=C['lock'], sw=2.2)
    arrow_poly(g, 68, wy + 12, 0, -1, C['lock'], 5.0)
    g.circle(68, wy + wh, 4.0, fill=C['lock'])
    g.text(61, 78, 'Hook 2:', size=13.4, fill=C['lock'], anchor='end', weight=800)
    g.text(61, 95, 'subfloor', size=13.4, fill=C['lock'], anchor='end', weight=800)
    return g.render()


def svg_cut_and_level() -> str:
    """Part 4 elevation for measuring installed window trim, 2-1/2 in. end gaps, and laser-leveling the 3 shelf bottoms."""
    w, h = 440, 252
    g = bp.Svg(w, h, 'svg-g-part4', 'Finished window wall showing 0 in. left corner, 24 in. corner cabinet, 2-1/2 in. gaps, installed window trim, and 3 shelf laser lines')
    s = 4.25
    x_lo, x_hi, z_lo, z_hi = 0.0, 76.0, 44.0, 88.0
    ox, top = 14, 34
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda z: top + (z_hi - z) * s

    g.line(ox + 18, 12, ox + 4, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, ox + 2, 12, -1, 0, C['primary'], 4.5)
    g.text(ox + 23, 16, f'Left corner (0{NB}in.)', size=13.4, weight=700, fill=C['primary'])
    g.text(X(x_hi) - 24, 16, 'Toward window', size=13.4, weight=700, fill=C['primary'], anchor='end')
    g.line(X(x_hi) - 20, 12, X(x_hi) - 6, 12, stroke=C['primary'], sw=1.6)
    arrow_poly(g, X(x_hi) - 4, 12, 1, 0, C['primary'], 4.5)

    g.rect(X(x_lo), Y(z_hi), (x_hi - x_lo) * s, (z_hi - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    g.line(X(0), Y(z_hi), X(0), Y(z_lo), stroke=C['open'], sw=2.4)
    g.circle(X(0), Y(z_lo), 3.8, fill=C['open'])

    # Installed corner upper cabinet (0 to 24 in.)
    g.rect(X(0), Y(z_hi), 24 * s, (z_hi - 54) * s, fill=C['cabfill'], stroke=C['cab'], sw=1.1)
    g.text(X(12), Y(73), 'Corner', size=13.4, anchor='middle', weight=700, halo=True)
    g.text(X(12), Y(66.5), 'cabinet', size=13.4, anchor='middle', weight=700, halo=True)
    g.text(X(12), Y(60), f'0–{TIN(24)}', size=13.2, anchor='middle', fill=C['muted'], weight=700, halo=True)

    # Installed window trim (68-1/2 to 72-7/8 in.) + Window (72-7/8 to 76 in.)
    ce0 = D['casing_edge'][0]
    wx0 = D['win'][0]
    g.rect(X(ce0), Y(z_hi), (wx0 - ce0) * s, (z_hi - D['sill'] + 1) * s, fill='#f7f4ee', stroke=C['open'], sw=1.2)
    g.text(X((ce0 + wx0) / 2) + 4, Y(70), 'Trim', size=13.2, anchor='middle', fill=C['open'], weight=800, rot=-90)
    g.rect(X(wx0), Y(z_hi), (x_hi - wx0) * s, (z_hi - D['sill']) * s, fill='#eef5f8', stroke=C['fg'], sw=1.0)

    # Three laser-level lines + walnut planks
    sx0, sx1 = D['shelf_x']
    for idx, b in enumerate(D['shelf_bottoms'], start=1):
        g.line(X(24), Y(b), X(ce0), Y(b), stroke=C['lock'], sw=1.4, dash='4 3')
        g.rect(X(sx0), Y(b + D['shelf_t']), (sx1 - sx0) * s, D['shelf_t'] * s, fill='#8a5a36', stroke='#3a2414', sw=1.1)
        g.text(X(46.25), Y(b + D['shelf_t'] + 1.8), f'Shelf {idx} bottom: {TIN(b)}', size=13.2, anchor='middle', fill='#3a2414', weight=800, halo=True)
        g.line(X(x_hi), Y(b), X(x_hi) + 6, Y(b), stroke=C['lock'], sw=1.0)
        g.text(X(x_hi) + 9, Y(b) + 4.5, TIN(b), size=13.2, fill=C['lock'], weight=800)

    # Clear 2-1/2 in. gap ticks on both ends
    for gx0, gx1 in ((24.0, sx0), (sx1, ce0)):
        g.line(X(gx0), Y(54.0), X(gx0), Y(z_lo + 1.0), stroke='#5b3a23', sw=1.0, dash='2 2')
        g.line(X(gx1), Y(54.0), X(gx1), Y(z_lo + 1.0), stroke='#5b3a23', sw=1.0, dash='2 2')
    g.text(X(24.0) - 3, Y(47.5), f'{TIN(2.5)} gap', size=13.2, anchor='end', fill='#5b3a23', weight=800, halo=True)
    g.text(X(66.0) - 3, Y(47.5), f'{TIN(2.5)} gap', size=13.2, anchor='end', fill='#5b3a23', weight=800, halo=True)

    g.text(X(0) + 4, Y(z_lo) + 18, f'0{NB}in. left corner', size=13.2, fill=C['open'], weight=800)
    g.hdim(X(sx0), X(sx1), Y(z_lo) + 9, f'Cut length: {fr(39.5)} to {TIN(40)}', size=13.2, below=True)
    return g.render()


def svg_three_mountings_side() -> str:
    """Part 5 (Step 14) compact side-section comparison of the 3 mounting options."""
    w, h = 440, 86
    g = bp.Svg(w, h, 'svg-g-part5', 'Side-view comparison of Option 1 hidden steel rods, Option 2 aluminum rail in back slot, and Option 3 cast brass bracket')
    panels = [
        (4, 'Option 1: hidden rod', 1.75, 'rods'),
        (150, 'Option 2: back slot', 1.5, 'rail'),
        (296, 'Option 3: brass leg', 1.375, 'brass'),
    ]
    s = 4.6
    for px, title, th, kind in panels:
        g.rect(px, 4, 140, 78, fill='#fbfcfb', stroke=C['border'], sw=1.0, rx=5)
        g.text(px + 8, 19, title, size=13.2, weight=800, fill=C['primary'])
        ox = px + 34
        Y = lambda z: 26 + (9.5 - z) * s
        X = lambda d: ox + d * s
        g.rect(X(-2.0), Y(9.2), 1.5 * s, 5.2 * s, fill=f'url(#{g.fid}-ret)', stroke=C['fg'], sw=0.9)
        g.rect(X(-0.5), Y(9.5), 0.5 * s, 10.5 * s, fill='#f4f5f3', stroke=C['fg'], sw=0.9)
        zb = 6.6
        g.rect(X(0), Y(zb + th), 11.0 * s, th * s, fill='#8a5a36', stroke='#3a2414', sw=0.9)
        if kind == 'rods':
            g.line(X(0), Y(zb + th / 2), X(6.0), Y(zb + th / 2), stroke='#1d2326', sw=2.1)
        elif kind == 'rail':
            g.rect(X(0), Y(zb + th / 2 + 0.35), 2.8 * s, 0.7 * s, fill='#b9c1c4', stroke='#555555', sw=0.9)
        else:
            g.poly([(X(0), Y(zb)), (X(9.875), Y(zb)), (X(0), Y(zb - D['m3_leg']))], fill='#d8b25a', stroke='#8c6a1e', sw=0.9)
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
  max-width: 590px;
  margin: 0 auto;
}}
.svg-box.part2-svg svg {{
  max-width: 446px;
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
.photo-fig.ref-rod img {{
  max-height: 112px;
  width: auto;
  max-width: 100%;
  margin: 2px auto;
  object-fit: contain;
}}
.step-card.with-photo {{
  display: grid;
  grid-template-columns: 168px 1fr;
  gap: 9px;
  align-items: center;
}}
.mount-grid {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 8px;
  margin-bottom: 6px;
}}
.mount-card img {{
  height: 102px;
  width: 100%;
  object-fit: cover;
}}
.mount-hdr {{
  font-size: 8.8pt;
  font-weight: 800;
  color: var(--primary);
  background: var(--surface);
  padding: 3px 6px;
  border-bottom: 1px solid var(--border);
}}
.step-card.one-line {{
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 5px 8px;
}}
.sum-list {{
  margin: 2px 0 0;
  padding-left: 17px;
}}
.sum-list li {{
  font-size: 9.0pt;
  line-height: 1.23;
  margin-bottom: 1.5px;
}}
.ht-split {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 7px;
  margin: 3px 0 4px;
}}
.ht-box {{
  border: 1px solid var(--border);
  border-radius: 5px;
  background: var(--surface);
  padding: 4px 7px;
}}
.ht-box-t {{
  font-size: 8.7pt;
  font-weight: 800;
  color: var(--primary);
  margin-bottom: 2px;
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
  .sheet-main {{ overflow: visible; }}
  .hdr {{ padding-bottom: 3px; margin-bottom: 5px; }}
  .kicker {{ font-size: 11px; }}
  .hdr h1 {{ font-size: 15.5px; }}
  .hdr-sub {{ font-size: 11.5px; }}
  .hdr-key svg {{ width: 84px !important; height: 42px !important; }}
  .two-col, .pie-top, .step-card.with-fig, .step-card.with-photo, .mount-grid, .ht-split {{
    grid-template-columns: 1fr;
    gap: 4px;
  }}
  .mount-card img {{ height: 124px; }}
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


def step_card(num: str, title: str, do_html: str, meas: list[str], with_what: str | None,
              watch_out: str | None, check_html: str, fig_svg: str | None = None,
              extra_html: str = '', photo_html_box: str | None = None) -> str:
    m_html = ('<ul class="m">' + ''.join(f'<li>{m}</li>' for m in meas) + '</ul>') if meas else ''
    w_html = f'<p class="step-line"><strong>With what:</strong> {with_what}</p>' if with_what else ''
    tip_html = f'<div class="tip-line"><strong>Watch out:</strong> {watch_out}</div>' if watch_out else ''
    body = (
        f'<div class="step-top"><span class="step-num">{esc(num)}</span><h2>{title}</h2></div>'
        f'<p class="step-line"><strong>Do:</strong> {do_html}</p>'
        f'{m_html}{extra_html}'
        f'{w_html}'
        f'{tip_html}'
        f'<div class="chk-line"><strong>Check:</strong> {check_html}</div>'
    )
    if fig_svg:
        return f'<article class="step-card with-fig"><div class="svg-box">{fig_svg}</div><div>{body}</div></article>'
    if photo_html_box:
        return f'<article class="step-card with-photo">{photo_html_box}<div>{body}</div></article>'
    return f'<article class="step-card">{body}</article>'


def step_summary_card(num: str, title: str, bullets: list[str]) -> str:
    b_html = '<ul class="sum-list">' + ''.join(f'<li>{b}</li>' for b in bullets) + '</ul>'
    return (
        '<article class="step-card">'
        f'<div class="step-top"><span class="step-num">{esc(num)}</span><h2>{title}</h2></div>'
        f'{b_html}'
        '</article>'
    )


def step_oneline_card(num: str, text_html: str) -> str:
    return (
        '<article class="step-card one-line">'
        f'<span class="step-num">{esc(num)}</span>'
        f'<span class="step-line" style="margin:0">{text_html}</span>'
        '</article>'
    )


def sheet_wrap(sid: str, kicker: str, title: str, sub: str, body: str, pg: int, total_pg: int) -> str:
    uid = re.sub(r'[^a-z0-9]+', '-', sid.lower()).strip('-')
    return (
        f'<section class="sheet" data-sid="{esc(sid)}" data-title="{esc(title)}">'
        '<div class="sheet-main">'
        '<div class="hdr">'
        f'<div class="hdr-text"><div class="kicker">{esc(kicker)}</div>'
        f'<h1>{title}</h1><p class="hdr-sub">{sub}</p></div>'
        f'<div class="hdr-key">{guided_mini_key(uid, "KS")}</div>'
        '</div>'
        f'{body}'
        '</div>'
        '<div class="ftr">'
        f'<span><strong>{esc(ADDRESS)}</strong> · Kitchen South Wall · Guided Plan R1 ({esc(ISSUE_DATE)})</span>'
        f'<span><strong>Page {pg} of {total_pg}</strong></span>'
        '</div>'
        '</section>'
    )


def build_guided_html() -> str:
    total_pg = 7

    # ---- PART 0 (Page 1): Start Here ----
    p0_body = (
        f'<div class="svg-box lead-svg">{svg_intro_design()}</div>'
        '<div class="panel lock">'
        '<h2>Highlights</h2>'
        '<ul>'
        f'<li><strong>3 walnut shelves:</strong> bottoms at {HIN(54)}, {HIN(68.25)}, and {HIN(82.5)} above the finished floor; drawn {HIN(11)} deep and {HIN(1.75)} thick (depth and thickness open with mounting).</li>'
        '<li><strong>3 mounting options (open owner decision):</strong> concealed steel rods, aluminum interlocking rail, or exposed cast brass brackets.</li>'
        f'<li><strong>{HIN(2.5)} gap on either side:</strong> {HIN(2.5)} clear from the {HIN(24)} corner upper cabinet and {HIN(2.5)} clear from the window trim.</li>'
        '<li><strong>Seal the pie safe top gap first:</strong> push flexible foam backer rod into the small top gap and seal against rain before blocking and drywall go in (leave side vents open so moisture can escape).</li>'
        '</ul>'
        '</div>'
        '<div class="two-col">'
        '<div class="panel">'
        '<h2>Where to measure from</h2>'
        '<ul>'
        f'<li><strong>Left to right:</strong> stand inside the kitchen facing the window wall (the south wall). Hook <span class="nb">0{NB}in.</span> in the <strong>left corner</strong> (where the corner cabinet goes) and pull right toward the window.</li>'
        f'<li><strong>Up from the floor:</strong> heights are above the finished floor. On bare subfloor, stand a flooring scrap (about {HIN(0.75)} thick) under your tape to read finished-floor heights directly.</li>'
        f'<li><strong>Counter outlets:</strong> horizontal ground-fault outlets at {HIN(42)} above the finished floor (around {HIN(30)} and {HIN(55)} from the left corner).</li>'
        '</ul>'
        '</div>'
        '<div class="panel hold">'
        '<h2>Three holds to keep</h2>'
        '<ul>'
        '<li>Do not add blocking or drywall over the pie safe until its top gap is sealed from inside.</li>'
        '<li>Do not cut walnut planks until the installed window trim edge is measured.</li>'
        '<li>Do not drill for shelf brackets until the owner picks the mounting option.</li>'
        '</ul>'
        '</div>'
        '</div>'
    )
    part0 = (
        '<div class="part-group" id="part-0" data-part="Part 0 · Start Here" data-target-screens="1.5" data-target-controls="6" data-target-words="450">'
        + sheet_wrap('Part 0', 'Start Here · Kitchen south wall, with the window',
                     'Three walnut shelves and localized hardware blocking',
                     f'Solid American black walnut (matte clear finish); {HIN(2.5)} gap at both the corner cabinet and the window trim.',
                     p0_body, 1, total_pg)
        + '</div>'
    )

    # ---- PART 1 (Page 2): Seal the pie safe top gap (Steps 1 to 3) ----
    p1_body = (
        f'<div class="pie-top">{photo_pie_safe_html()}<div class="svg-box">{svg_pie_slit_side()}</div></div>'
        + step_card(
            'Step 1', 'Check the pie safe from inside and clean out the small top gap',
            'Look inside the old pie safe left of the window, check dark wood near the window base for any water damage, and clean loose paint flakes and dust out of the thin top gap down to firm wood.',
            [f'<strong>Old pie safe position, from left corner:</strong> {HRNG(26, 59, about_a=True)} (check outline on site)'],
            'Flashlight, scraper or sander with dust extractor.',
            'Work from inside the kitchen only; the exterior is two stories up.',
            'Top gap faces are clean and dry, and the three round left-side vents are clear.',
        )
        + step_card(
            'Step 2', 'Push flexible closed-cell foam backer rod into the top gap first',
            'Press flexible closed-cell foam backer rod snug into the tiny, uneven top gap across its full width so it conforms to the joint before sealing.',
            [],
            'Closed-cell foam backer rod sized snug to the gap, blunt tucking tool.',
            'Never use canned spray foam alone; no rigid wood filler strip, lid, or flashing tape.',
            'Foam backer rod sits snug end to end across the top gap.',
            photo_html_box=photo_backer_rod_html(),
        )
        + step_card(
            'Step 3', 'Seal over the backer rod and leave the side vents open',
            'Run a continuous bead of exterior polyurethane sealant over the backer rod across the full top gap to keep rain from adding excess moisture. Leave the three round left-side vents open.',
            [],
            'Caulking gun, exterior-grade polyurethane sealant.',
            'Keep the three round left-side vents open so air circulates and any moisture can evaporate and escape.',
            'Top gap is sealed end to end, and all three round left-side vents remain open.',
        )
    )
    part1 = (
        '<div class="part-group" id="part-1" data-part="Part 1 · Seal the pie safe top gap" data-target-screens="2.5" data-target-controls="10" data-target-words="600">'
        + sheet_wrap('Part 1', 'Part 1 of 5 · Before blocking and drywall',
                     'Seal the pie safe top gap',
                     'Push foam backer rod into the top gap first and seal against rain; leave side vents open so moisture escapes.',
                     p1_body, 2, total_pg)
        + '</div>'
    )

    # ---- PART 2 (Page 3): Block only the hardware mounting zones (Steps 4 to 6) ----
    ht_split_html = (
        '<div class="ht-split">'
        '<div class="ht-box"><div class="ht-box-t">Left &amp; Right columns</div>'
        '<ul class="m">'
        f'<li><strong>Shelf 1 (bottom):</strong> {HRNG(46, 56.5)} high</li>'
        f'<li><strong>Shelf 2 (middle):</strong> {HRNG(60.25, 70.75)} high</li>'
        f'<li><strong>Shelf 3 (top):</strong> {HRNG(74.5, 85)} high</li>'
        '</ul></div>'
        '<div class="ht-box"><div class="ht-box-t">Center column</div>'
        '<ul class="m">'
        f'<li><strong>Shelf 1 (bottom):</strong> {HRNG(52.5, 56.5)} high</li>'
        f'<li><strong>Shelf 2 (middle):</strong> {HRNG(66.75, 70.75)} high</li>'
        f'<li><strong>Shelf 3 (top):</strong> {HRNG(81, 85)} high</li>'
        '</ul></div>'
        '</div>'
    )
    p2_body = (
        f'<div class="svg-box part2-svg">{svg_blocking_part2()}</div>'
        + step_card(
            'Step 4', 'Pull from the left corner toward the window and mark 3 vertical columns',
            f'Stand facing the window wall, hook <span class="nb">0{NB}in.</span> in the left corner, and mark three vertical columns on the studs toward the window (these same three columns serve all three shelves):',
            [
                f'<strong>Left column, from left corner:</strong> {HRNG(29, 36)}',
                f'<strong>Center column, from left corner:</strong> {HRNG(43.5, 49)}',
                f'<strong>Right column, from left corner:</strong> {HRNG(56.5, 63.5)}',
            ],
            'Tape measure, level or laser, pencil.',
            None,
            'Left, Center, and Right vertical columns are marked between the corner cabinet area and the window.',
        )
        + step_card(
            'Step 5', 'Stand your tape on a flooring scrap and mark the 3 shelf heights',
            f'Lay a flooring scrap (about {HIN(0.75)} thick) on the bare subfloor and stand your tape on top of it so you read finished-floor heights directly. Mark only inside your 3 columns (never across the whole wall):',
            [],
            'Flooring scrap, tape measure, level, pencil.',
            f'Lowest blocking stops at {HIN(46)} high — clear above the {HIN(42)} counter outlets and right of the pipe near {HIN(20)}',
            'Nine localized hardware boxes (3 Left, 3 Center, 3 Right) are marked on the framing.',
            extra_html=ht_split_html,
        )
        + step_card(
            'Step 6', 'Fasten site wood scraps where boxes lack a stud and protect wires',
            'Use solid wood scraps on site to fill only the stud gaps inside your marked boxes, confirm no wire sits behind any block, and add steel nail plates over shallow drilled stud holes.',
            [f'<strong>Nail-plate threshold from stud face:</strong> within {HIN(1.25)}'],
            f'Solid wood scraps on site, screws, {HIN(0.0625)} steel nail plates.',
            f'Where a stud already sits inside a box, only block the gap beside it. A {HIN(2.5)} bracket screw reaches behind the block.',
            'Every marked box has solid wood, spaces behind blocks are clear of wires, and shallow holes have nail plates.',
            fig_svg=svg_screw_nocable(),
        )
    )
    part2 = (
        '<div class="part-group" id="part-2" data-part="Part 2 · Block the hardware zones" data-target-screens="2.5" data-target-controls="10" data-target-words="700">'
        + sheet_wrap('Part 2', 'Part 2 of 5 · Open framing on the south wall',
                     'Block only the hardware mounting zones',
                     'Use wood scraps on site in the Left, Center, and Right hardware zones only — never across the whole row.',
                     p2_body, 3, total_pg)
        + '</div>'
    )

    # ---- PART 3 (Page 4): Open-wall check and close-in (Steps 7 to 11) ----
    p3_body = (
        f'<div class="svg-box lead-svg">{svg_open_wall_check()}</div>'
        + step_card(
            'Step 7', 'Write down the installed blocking patch positions',
            f'Hook your tape at <span class="nb">0{NB}in.</span> in the left corner (pulling toward the window) and on the bare subfloor, and write down the span and top/bottom heights of each installed blocking patch.',
            [],
            'Tape measure, job notepad, dark marker.',
            None,
            'Installed heights and spans of all blocking patches are written down.',
        )
        + step_card(
            'Step 8', 'Write down stud centers, outlet boxes, and the left-side pipe',
            f'Hook at <span class="nb">0{NB}in.</span> in the left corner and write down every stud center across the shelf area, both {HIN(42)} counter outlet box positions, and the pipe near {HIN(20)}',
            [f'<strong>Stud-recording span, from left corner:</strong> {HRNG(26, 66)}'],
            'Tape measure, job notepad.',
            None,
            'Stud centers, both counter outlet boxes, pipe, and clear wire paths are recorded.',
        )
        + step_card(
            'Step 9', 'Snap a quick open-wall tape photo if a camera is handy',
            'Hook a tape measure on the bare subfloor across the blocking patches and snap one straight-on photo showing blocks, studs, outlet boxes, and tape numbers (helpful record, never a hold).',
            [],
            'Tape measure, phone or camera.',
            None,
            'Open-wall measurements from Steps 7 and 8 are saved before drywall goes up.',
        )
        + step_summary_card(
            'Step 10', 'Pre-drywall check',
            [
                'Pie safe top gap sealed with foam backer rod and sealant; three round left-side vents still open.',
                'Left, Center, and Right hardware boxes blocked; open-wall notes saved.',
                'Spaces behind blocks clear of wires, shallow stud holes plated, and sink-wall electrical ready.',
            ],
        )
        + step_oneline_card('Step 11', f'<strong>Close {HIN(0.5)} drywall.</strong>')
    )
    part3 = (
        '<div class="part-group" id="part-3" data-part="Part 3 · Open-wall check and close-in" data-target-screens="2.5" data-target-controls="10" data-target-words="500">'
        + sheet_wrap('Part 3', 'Part 3 of 5 · Open-wall check and close-in',
                     'Open-wall check and close-in',
                     f'Record installed block and stud positions while framing is open, verify the three checkpoints, and close {HIN(0.5)} drywall.',
                     p3_body, 4, total_pg)
        + '</div>'
    )

    # ---- PART 4 (Page 5): Mount shelves — measure, cut, and level (Steps 12 to 13) ----
    p4_body = (
        '<div class="panel hold"><h2>Wait for finishes and the owner\'s mounting choice</h2>'
        f'<ul><li>Mount shelves only after the corner upper cabinet and crown, counter and {HIN(4)} stone backsplash lip, window trim, wall paint, and the owner\'s mounting choice are in place.</li></ul></div>'
        f'<div class="svg-box lead-svg">{svg_cut_and_level()}</div>'
        + step_card(
            'Step 12', f'Measure installed window trim and cut walnut for {HIN(2.5)} gaps on both sides',
            f'Hook <span class="nb">0{NB}in.</span> in the left corner, measure right to the outer left edge of the installed window trim, and cut the three walnut planks to leave {HIN(2.5)} clear at both the corner cabinet and the window trim.',
            [
                f'<strong>Window trim outer left edge, from left corner:</strong> {HRNG(68.5, 69.5, about_a=True)} (measure trim)',
                f'<strong>Shelf span, from left corner ({HIN(2.5)} gap each side):</strong> {HRNG(26.5, 66, about_b=True)}',
                f'<strong>Walnut plank cut length:</strong> {HRNG(39.5, 40, about_a=True)}',
            ],
            'Tape measure, fine-tooth saw, solid American black walnut planks (matte clear finish).',
            'Never cut planks before window trim is installed, and never butt planks tight to window trim or sill horns.',
            f'Dry-held plank leaves {HIN(2.5)} clear at both the corner upper cabinet and the window trim.',
        )
        + step_card(
            'Step 13', 'Laser-level the three shelf bottom lines above the finished floor',
            'Measure up from the finished floor and project level lines for the three shelf bottoms across the painted wall.',
            [
                f'<strong>Shelf 1 bottom, above finished floor:</strong> {HIN(54)} (matches corner cabinet bottom)',
                f'<strong>Shelf 2 bottom, above finished floor:</strong> {HIN(68.25)}',
                f'<strong>Shelf 3 bottom, above finished floor:</strong> {HIN(82.5)}',
            ],
            'Laser level, tape measure, painter\'s tape.',
            f'For thinner shelves ({HIN(1.25)} or {HIN(1.5)}), confirm with the owner whether bottom or top faces hold.',
            f'Shelf 1 bottom aligns with the {HIN(54)} corner cabinet bottom, and all three lines are level.',
        )
    )
    part4 = (
        '<div class="part-group" id="part-4" data-part="Part 4 · Mount shelves: measure, cut, and level" data-target-screens="2.5" data-target-controls="10" data-target-words="500">'
        + sheet_wrap('Part 4', 'Part 4 of 5 · Mount shelves',
                     'Mount shelves: measure, cut, and level',
                     f'Keep a {HIN(2.5)} gap at both the corner cabinet and the window trim, and project level lines for all three shelves.',
                     p4_body, 5, total_pg)
        + '</div>'
    )

    # ---- PART 5 (Page 6): Mount shelves — Step 14 hardware options and install ----
    p5_body = (
        '<div class="panel open"><h2>Open decision: the owner chooses one of these three mounting options</h2>'
        '<ul><li>All three options attach into your Part 2 Left, Center, and Right blocking patches. Follow only the instructions below for the option the owner picks.</li></ul></div>'
        + photo_mounting_options_html()
        + f'<div class="svg-box part5-svg">{svg_three_mountings_side()}</div>'
        + step_card(
            'Step 14 · Option 1', 'Concealed steel rods',
            f'Using your Part 3 open-wall notes, center each {HIN(34)} steel bar on your laser line, drive structural wood screws into studs and Left, Center, and Right blocking (rod tips level to {HIN(0.0625)} up), drill the three {HIN(0.5)} by {HIN(6)} back holes in the walnut plank, and slide it flush to the wall.',
            [f'<strong>Steel bar span, from left corner:</strong> {HRNG(29.25, 63.25)}'],
            None,
            None,
            f'All screws bite solid wood, plank pushes tight to wall with no rock, and {HIN(2.5)} end gaps match.',
        )
        + step_card(
            'Step 14 · Option 2', 'Aluminum interlocking rail',
            'Route the back slot along each walnut plank and screw the shelf channel inside it. Cut the aluminum wall rail, screw it level into studs and Left, Center, and Right blocking on your laser line, hang the shelf onto the wall rail, and tighten the bottom set screws from underneath.',
            [f'<strong>Aluminum wall rail cut length:</strong> {HRNG(34, 36)}'],
            None,
            None,
            f'Interlocking rails seat flush to wall, bottom set screws lock snug, and {HIN(2.5)} end gaps match.',
        )
        + step_card(
            'Step 14 · Option 3', 'Cast brass brackets',
            f'Mark two plumb bracket lines per shelf at least {HIN(4)} clear of the {HIN(42)} counter outlet boxes, pre-drill and drive solid brass wood screws through the {HIN(7.375)} wall legs into your Left and Right blocking patches, set the walnut plank with {HIN(2.5)} end gaps, and fasten up into the plank.',
            [f'<strong>Brass bracket lines, from left corner:</strong> about {HIN(33)} and {HIN(59)}'],
            None,
            f'If the left outlet sits near {HIN(30)}, shift the bracket or box to keep {HIN(4)} clearance.',
            f'Both brass legs sit plumb, all brass screws bite solid wood, and {HIN(2.5)} end gaps match.',
        )
    )
    part5 = (
        '<div class="part-group" id="part-5" data-part="Part 5 · Mount shelves: Step 14 hardware options" data-target-screens="2.5" data-target-controls="10" data-target-words="650">'
        + sheet_wrap('Part 5', 'Part 5 of 5 · Mount shelves · Step 14',
                     'Mount shelves: Step 14 hardware options',
                     'Three options under consideration — follow the instructions for whichever option the owner chooses.',
                     p5_body, 6, total_pg)
        + '</div>'
    )

    # ---- SHOPPING LIST (Page 7): Dedicated shopping & hardware page ----
    shop_body = (
        '<div class="panel">'
        '<h2>Check site stock first</h2>'
        '<ul>'
        '<li>Use solid wood scraps and screws already on site for the hardware blocking patches — nothing to buy for blocking lumber.</li>'
        '<li>Check site stock for backer rod, exterior polyurethane sealant, and steel nail plates before buying.</li>'
        '<li>Walnut planks and mounting brackets are an open owner decision — hold purchases until the mounting option, depth, and thickness are chosen.</li>'
        '</ul>'
        '</div>'
        '<table class="shop">'
        '<tr><th>Part</th><th>Item</th><th>Specification</th></tr>'
        '<tr><td>Part 1 · Pie safe</td><td>Closed-cell foam backer rod</td><td>Flexible foam backer rod pushed snug into the small, uneven top gap first</td></tr>'
        '<tr><td>Part 1 · Pie safe</td><td>Polyurethane sealant</td><td>Exterior-grade polyurethane cartridge run over the backer rod (never spray foam alone)</td></tr>'
        '<tr><td>Part 2 · Blocking</td><td>Wood blocking</td><td>Use solid wood scraps already on site at Left, Center, and Right hardware zones (nothing to buy)</td></tr>'
        f'<tr><td>Part 2 · Blocking</td><td>Screws &amp; steel nail plates</td><td>Structural wood screws from site stock; {HIN(0.0625)} steel nail plates for stud holes within {HIN(1.25)} of face</td></tr>'
        f'<tr><td>Part 3 · Close in</td><td>Drywall and finish</td><td>{HIN(0.5)} drywall sheets (on site), screws, joint tape, compound, primer, and paint</td></tr>'
        f'<tr><td>Part 4 · Mount shelves</td><td>Walnut planks (3)</td><td>Solid American black walnut, matte clear waterborne or hardwax-oil finish; about {HRNG(39.5, 40)} long ({HIN(2.5)} gap each side); depth ({HIN(11)} drawn) and thickness ({HRNG(1.25, 2)}) follow mounting choice</td></tr>'
        '</table>'
        '<div class="panel open">'
        '<h2>Candidate shelf-mounting hardware (open decision — owner chooses one option)</h2>'
        '</div>'
        '<table class="shop">'
        '<tr><th>Option</th><th>Candidate product and fasteners</th></tr>'
        f'<tr><td><strong>1. Concealed steel rods</strong></td><td>Shelfology Aksel HD, {HIN(34)} concealed steel floating bracket, item SHF160856 (three {HIN(0.5)} by {HIN(6)} rods), three total; at least six <span class="nb">#12 x 2\u20111/2{NB}in.</span> pan or truss-head structural wood screws per bar into studs and blocking.</td></tr>'
        f'<tr><td><strong>2. Aluminum rail</strong></td><td>Hovr Classic ({HIN(1.5)} shelf) or Hovr Slim ({HIN(1.25)} shelf) interlocking aluminum bracket system, three sets cut to {HRNG(34, 36)} in routed back slot; fasten per maker\'s instructions.</td></tr>'
        f'<tr><td><strong>3. Cast brass brackets</strong></td><td>Solid cast aged/antique brass L-brackets, about {HIN(9.875)} deep by {HIN(7.375)} high, six total (two per shelf); such as House of Antique Hardware or Rejuvenation {HIN(10)} solid brass, with <span class="nb">#10</span> or <span class="nb">#12</span> brass wood screws.</td></tr>'
        '</table>'
    )
    shop = (
        '<div class="part-group" id="part-shop" data-part="Shopping List · Supplies and candidate hardware" data-target-screens="1.5" data-target-controls="6" data-target-words="500">'
        + sheet_wrap('Shopping List', 'Shopping list · Supplies and candidate hardware',
                     'Supplies by part and candidate shelf hardware',
                     'Product numbers appear only on this shopping page; wait for the owner\'s mounting pick before ordering brackets.',
                     shop_body, 7, total_pg)
        + '</div>'
    )

    doc_title = 'Unit 4 — Kitchen South Wall: Walnut Shelves and Hardware Blocking (Guided Plan, Rev R1, EN)'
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
    bad = run_guided_checks(HTML_OUT, save_json)
    print('GUIDED PLAN AUDIT:', 'PASS' if bad == 0 else f'FAIL ({bad})')
    return 1 if bad else 0


if __name__ == '__main__':
    raise SystemExit(main())
