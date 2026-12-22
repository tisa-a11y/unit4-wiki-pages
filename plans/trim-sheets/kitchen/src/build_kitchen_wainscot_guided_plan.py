#!/usr/bin/env python3
"""Generates the Unit 4 Kitchen 3-Part Easy-Install Wainscot & Waterproof PVC Ceiling Crown Guided Plan (EN).

Every part is led by a dominant, true equal-scale (scaleX === scaleY) FULL-WALL or FULL-ROOM rendering
(0 in. floor to 121-1/2 in. ceiling across all 6 Kitchen walls), followed by 3 visual step-by-step cards:
  - Page 1 (Part 0 · Start Here): Full-height 121-1/2 in. 3-Part Kitchen bay rendering + Equal-scale Kitchen room plan.
  - Page 2 (Part 1 · Prep & Seal): Full-room equal-scale Reflected Ceiling & 2x4 Blocking Plan + 3 easy-prep steps.
  - Page 3 (Part 2 · Ceiling Crown): Full-height West Range Wall (66-1/4 in.) & South Window Wall (147 in.) PVC crown renderings + 3 crown steps.
  - Page 4 (Part 3 · Baseboard & Fridge): Full-height East Refrigerator Wall (126-1/4 in.) 9-1/4 in. stock pine base rendering + 3 baseboard/casing steps.
  - Page 5 (Part 4 · North Wall): Full-height North Wall (115-1/2 in., 3-bay wainscot + snip-fit PVC ornate trim) rendering + 3 North-wall steps.
  - Page 6 (Part 5 · Step & West Nook): Full-height Step Return (31-1/2 in.) & West Rear-Door Nook (59-3/4 in.) renderings + 3 finish steps.
"""
from __future__ import annotations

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
OUT_DIR = HERE.parent                                   # plans/trim-sheets/kitchen/
PHOTOS_JSON = HERE / 'data' / 'moulding-photos-b64.json'
PHOTOS = json.loads(PHOTOS_JSON.read_text(encoding='utf-8'))
STEM = 'Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))

C = dict(
    ink='#162a33',
    muted='#4a616b',
    line='#cbd8d5',
    wall='#fbfbf7',
    bay='#f3f6f4',
    primary='#1b5e73',
    newfill='#d3e6ee',
    railfill='#b7d5e2',
    crown='#274a63',
    crownfill='#cfe0ec',
    shadow='#9ab3bf',
    base='#48606b',
    basefill='#dae5e9',
    lock='#24693d',
    locksoft='#e5f2e9',
    open='#965607',
    opensoft='#fbf0dc',
    crimson='#a5271b',
    crimsonsoft='#fae7e5',
    edw='#6d5e4d',
    edwfill='#ece3d5',
    cab='#526b6e',
    cabfill='#c5d5d6',
    stone='#7a7267',
    stonefill='#e6e0d4',
    wood='#b8864b',
    woodsoft='#edd5b1',
    walnut='#6e492d',
)


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


def svg_box(vb_w: int, vb_h: int, fid: str, label: str, inner: str, bg: str = '#f7faf9') -> str:
    return (
        f'<svg id="{fid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb_w} {vb_h}" '
        f'role="img" aria-label="{esc(label)}">'
        f'<defs>'
        f'<pattern id="{fid}-hold" width="9" height="9" patternUnits="userSpaceOnUse">'
        f'<rect width="9" height="9" fill="{C["crimsonsoft"]}"/>'
        f'<path d="M0 0L9 9M9 0L0 9" stroke="{C["crimson"]}" stroke-width="0.9" opacity="0.65"/></pattern>'
        f'<pattern id="{fid}-edw" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<rect width="7" height="7" fill="{C["edwfill"]}"/>'
        f'<line x1="0" y1="0" x2="0" y2="7" stroke="{C["edw"]}" stroke-width="1.3" opacity="0.55"/></pattern>'
        f'<pattern id="{fid}-tile" width="14" height="6" patternUnits="userSpaceOnUse">'
        f'<rect width="14" height="6" fill="#f5f2ea"/>'
        f'<path d="M0 0H14M0 3H14M7 0V3M0 3V6" stroke="#d5cfc2" stroke-width="0.7" fill="none"/></pattern>'
        f'</defs>'
        f'<rect width="{vb_w}" height="{vb_h}" fill="{bg}" rx="6"/>'
        f'{inner}</svg>'
    )


def hdim_svg(x1: float, x2: float, y: float, text: str, col: str = C['ink'], fs: float = 15.0, below: bool = False) -> str:
    t = 4.5
    ty = y + fs + 3 if below else y - 5
    return (
        f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="1.3"/>'
        f'<line x1="{x1 - 3:.1f}" y1="{y + t:.1f}" x2="{x1 + 3:.1f}" y2="{y - t:.1f}" stroke="{col}" stroke-width="1.5"/>'
        f'<line x1="{x2 - 3:.1f}" y1="{y + t:.1f}" x2="{x2 + 3:.1f}" y2="{y - t:.1f}" stroke="{col}" stroke-width="1.5"/>'
        f'<text x="{(x1 + x2) / 2:.1f}" y="{ty:.1f}" font-size="{fs}" fill="{col}" text-anchor="middle" '
        f'stroke="#f7faf9" stroke-width="3" paint-order="stroke">{esc(text)}</text>'
    )


def scale_bar_svg(x: float, y: float, px_per_in: float) -> str:
    w24 = 24.0 * px_per_in
    w12 = 12.0 * px_per_in
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w12:.1f}" height="6" fill="{C["primary"]}" stroke="{C["ink"]}" stroke-width="1"/>'
        f'<rect x="{x + w12:.1f}" y="{y:.1f}" width="{w12:.1f}" height="6" fill="#ffffff" stroke="{C["ink"]}" stroke-width="1"/>'
        f'<text x="{x:.1f}" y="{y + 19:.1f}" font-size="13" fill="{C["muted"]}">0" to 2 ft (equal scale)</text>'
    )


# -----------------------------------------------------------------------------
# FULL-WALL & FULL-ROOM HERO RENDERINGS (1 PER PART)
# -----------------------------------------------------------------------------

def hero_p0_overview() -> str:
    """Part 0 Hero (760x268): Left = Full-height 121-1/2 in. finished bay rendering; Right = Equal-scale Kitchen walk-in map."""
    s = 1.82
    oy = 32
    top = 121.5
    Y = lambda aff: oy + (top - aff) * s
    ox = 44
    bw = 44 * s

    sm = 1.44
    mx, my = 436, 40
    XM = lambda x: mx + x * sm
    YM = lambda y: my + y * sm

    body = f"""
    <text x="20" y="21" font-size="15" fill="{C['primary']}">A. 3-Part Finished Stack (0" to 121-1/2")</text>
    <rect x="{ox}" y="{Y(121.5):.1f}" width="{bw:.1f}" height="{121.5 * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.6"/>
    <rect x="{ox}" y="{Y(121.5):.1f}" width="{bw:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <line x1="{ox}" y1="{Y(118.875) + 1.5:.1f}" x2="{ox + bw:.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>

    <rect x="{ox - 3}" y="{Y(36.0):.1f}" width="{bw + 6:.1f}" height="{0.75 * s + 1.5:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.5"/>
    <rect x="{ox - 2}" y="{Y(35.25):.1f}" width="{bw + 4:.1f}" height="{1.125 * s:.1f}" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="{ox}" y="{Y(35.25):.1f}" width="{bw:.1f}" height="{3.5 * s:.1f}" fill="none" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="{ox}" y="{Y(34.125):.1f}" width="{bw:.1f}" height="{2.375 * s:.1f}" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.2"/>
    <rect x="{ox}" y="{Y(31.75):.1f}" width="{bw:.1f}" height="{22.5 * s:.1f}" fill="{C['bay']}" stroke="{C['primary']}" stroke-width="1"/>
    <rect x="{ox}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="{ox + bw - 2.5 * s:.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="{ox + 3.3 * s:.1f}" y="{Y(30.95):.1f}" width="{bw - 6.6 * s:.1f}" height="{20.9 * s:.1f}" fill="none" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="{ox}" y="{Y(9.25):.1f}" width="{bw:.1f}" height="{9.25 * s:.1f}" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <line x1="{ox - 12}" y1="{Y(0):.1f}" x2="{ox + bw + 14:.1f}" y2="{Y(0):.1f}" stroke="{C['ink']}" stroke-width="2.2"/>

    <line x1="{ox + bw + 4:.1f}" y1="{Y(120.2):.1f}" x2="146" y2="{Y(120.2):.1f}" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="150" y="{Y(120.2) + 5:.1f}" font-size="13.8" fill="{C['crown']}">3-5/8" white PVC crown (12-ft)</text>

    <text x="{ox + bw / 2:.1f}" y="{Y(78):.1f}" font-size="13.5" fill="{C['muted']}" text-anchor="middle">Painted</text>
    <text x="{ox + bw / 2:.1f}" y="{Y(69):.1f}" font-size="13.5" fill="{C['muted']}" text-anchor="middle">wall</text>

    <line x1="{ox + bw + 4:.1f}" y1="{Y(36.0):.1f}" x2="146" y2="{Y(50):.1f}" stroke="{C['lock']}" stroke-width="1.2"/>
    <text x="150" y="{Y(50) + 4:.1f}" font-size="13.8" fill="{C['lock']}">1×2 MDF cap flush w/ 36" counter</text>

    <line x1="{ox + bw + 2:.1f}" y1="{Y(34.7):.1f}" x2="146" y2="{Y(37):.1f}" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="150" y="{Y(37) + 4:.1f}" font-size="13.5" fill="{C['open']}">White PVC base cap flush under lip</text>

    <line x1="{ox + bw - 3.3 * s:.1f}" y1="{Y(26.0):.1f}" x2="146" y2="{Y(24):.1f}" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="150" y="{Y(24) + 4:.1f}" font-size="13.5" fill="{C['open']}">Snip-fit PVC cove-bead in 6 boxes</text>

    <line x1="{ox + bw + 4:.1f}" y1="{Y(16.0):.1f}" x2="146" y2="{Y(13):.1f}" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="150" y="{Y(13) + 4:.1f}" font-size="13.5" fill="{C['primary']}">1×4 rail + 22-1/2" 1×3 MDF battens</text>

    <line x1="{ox + bw + 4:.1f}" y1="{Y(4.6):.1f}" x2="146" y2="{Y(2):.1f}" stroke="{C['base']}" stroke-width="1.2"/>
    <text x="150" y="{Y(2) + 4:.1f}" font-size="13.5" fill="{C['ink']}">9-1/4" stock 1×10 pine baseboard</text>

    <line x1="392" y1="12" x2="392" y2="256" stroke="{C['line']}" stroke-width="1.4"/>

    <text x="410" y="21" font-size="15.5" fill="{C['primary']}">B. Kitchen Walk-In Map (Parts 1 to 5)</text>
    <polygon points="{XM(31.5):.1f},{YM(0):.1f} {XM(147):.1f},{YM(0):.1f} {XM(147):.1f},{YM(126.25):.1f} {XM(0):.1f},{YM(126.25):.1f} {XM(0):.1f},{YM(66.5):.1f} {XM(31.5):.1f},{YM(66.5):.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="2"/>
    <rect x="{XM(31.5):.1f}" y="{YM(0):.1f}" width="{25.5 * sm:.1f}" height="{18 * sm:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="{XM(31.5):.1f}" y="{YM(18):.1f}" width="{27 * sm:.1f}" height="{30 * sm:.1f}" fill="#e3e7e8" stroke="{C['ink']}" stroke-width="1.1"/>
    <rect x="{XM(31.5):.1f}" y="{YM(48):.1f}" width="{25.5 * sm:.1f}" height="{18 * sm:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="{XM(119.5):.1f}" y="{YM(44.25):.1f}" width="{27.5 * sm:.1f}" height="{28 * sm:.1f}" fill="#e3e7e8" stroke="{C['ink']}" stroke-width="1.1"/>
    <rect x="{XM(121.5):.1f}" y="{YM(72.25):.1f}" width="{25.5 * sm:.1f}" height="{54 * sm:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="{XM(39):.1f}" y="{YM(100.75):.1f}" width="{108 * sm:.1f}" height="{25.5 * sm:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>

    <line x1="{XM(57.1):.1f}" y1="{YM(0):.1f}" x2="{XM(147):.1f}" y2="{YM(0):.1f}" stroke="{C['lock']}" stroke-width="5.5"/>
    <line x1="{XM(0):.1f}" y1="{YM(66.5):.1f}" x2="{XM(31.5):.1f}" y2="{YM(66.5):.1f}" stroke="{C['lock']}" stroke-width="5.5"/>
    <line x1="{XM(0):.1f}" y1="{YM(66.5):.1f}" x2="{XM(0):.1f}" y2="{YM(125):.1f}" stroke="{C['lock']}" stroke-width="5.5"/>
    <line x1="{XM(147):.1f}" y1="{YM(29.75):.1f}" x2="{XM(147):.1f}" y2="{YM(72.25):.1f}" stroke="{C['primary']}" stroke-width="5"/>

    <rect x="{XM(143):.1f}" y="{YM(29.75):.1f}" width="8" height="8" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="{XM(1):.1f}" y="{YM(122):.1f}" width="9" height="8" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="{XM(143):.1f}" y="{YM(98.75):.1f}" width="8" height="{14.5 * sm:.1f}" fill="url(#g0-hero-hold)" stroke="{C['crimson']}" stroke-width="1.4"/>

    <text x="{XM(98):.1f}" y="{YM(16):.1f}" font-size="13" fill="{C['lock']}" text-anchor="middle" stroke="{C['wall']}" stroke-width="3.2" paint-order="stroke">Part 4: North (3 bays)</text>
    <text x="{XM(8):.1f}" y="{YM(92):.1f}" font-size="13" fill="{C['lock']}" stroke="{C['wall']}" stroke-width="3.2" paint-order="stroke">Part 5: Nook</text>
    <text x="{XM(90):.1f}" y="{YM(54):.1f}" font-size="13" fill="{C['primary']}" text-anchor="middle" stroke="{C['wall']}" stroke-width="3.2" paint-order="stroke">Part 3: Fridge base</text>
    <text x="{XM(90):.1f}" y="{YM(76):.1f}" font-size="13" fill="{C['crown']}" text-anchor="middle" stroke="{C['wall']}" stroke-width="3.2" paint-order="stroke">Part 2: PVC crown</text>

    <line x1="726" y1="80" x2="726" y2="48" stroke="{C['ink']}" stroke-width="1.8"/>
    <polygon points="726,38 720,50 732,50" fill="{C['ink']}"/>
    <text x="726" y="34" font-size="14.5" text-anchor="middle">N</text>

    <line x1="414" y1="246" x2="442" y2="246" stroke="{C['lock']}" stroke-width="5.5"/>
    <text x="448" y="251" font-size="13.5" fill="{C['lock']}">3 open wainscot walls</text>
    <line x1="604" y1="246" x2="630" y2="246" stroke="{C['primary']}" stroke-width="5"/>
    <text x="636" y="251" font-size="13.5" fill="{C['primary']}">Fridge base only</text>
    """
    return svg_box(760, 268, 'g0-hero', 'Full-height Kitchen trim cutaway and equal-scale Kitchen room walk-in map.', body)


def hero_p1_ceiling_plan() -> str:
    """Part 1 Hero (760x304): Full-room equal-scale Reflected Ceiling & 2x4 Blocking Plan + Board Rip Overview."""
    s = 1.76
    ox, oy = 46, 44
    X = lambda x: ox + x * s
    Y = lambda y: oy + y * s

    body = f"""
    <text x="20" y="23" font-size="15.5" fill="{C['primary']}">Full Kitchen Reflected Ceiling Plan — Where 2×4 Crown Blocking Goes Before Drywall</text>
    <polygon points="{X(31.5):.1f},{Y(0):.1f} {X(147):.1f},{Y(0):.1f} {X(147):.1f},{Y(126.25):.1f} {X(0):.1f},{Y(126.25):.1f} {X(0):.1f},{Y(66.5):.1f} {X(31.5):.1f},{Y(66.5):.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="2.2"/>

    <!-- Perimeter 2x4 crown blocking highlight bands -->
    <rect x="{X(31.5):.1f}" y="{Y(0):.1f}" width="{115.5 * s:.1f}" height="9" fill="{C['woodsoft']}" stroke="#8a5e24" stroke-width="1.3"/>
    <rect x="{X(0):.1f}" y="{Y(126.25) - 9:.1f}" width="{147 * s:.1f}" height="9" fill="{C['woodsoft']}" stroke="#8a5e24" stroke-width="1.3"/>
    <rect x="{X(147) - 9:.1f}" y="{Y(0):.1f}" width="9" height="{126.25 * s:.1f}" fill="{C['woodsoft']}" stroke="#8a5e24" stroke-width="1.3"/>
    <rect x="{X(0):.1f}" y="{Y(66.5):.1f}" width="9" height="{59.75 * s:.1f}" fill="{C['woodsoft']}" stroke="#8a5e24" stroke-width="1.3"/>
    <rect x="{X(31.5):.1f}" y="{Y(20):.1f}" width="11" height="{26 * s:.1f}" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.6"/>

    <!-- Hood shroud & Dining Subpanel ceiling-only strip -->
    <rect x="{X(31.5):.1f}" y="{Y(28.8):.1f}" width="{7.5 * s:.1f}" height="{8.625 * s:.1f}" fill="#dfe6e9" stroke="{C['ink']}" stroke-width="1.6"/>
    <rect x="{X(147) - 11:.1f}" y="{Y(98.75):.1f}" width="11" height="{14.5 * s:.1f}" fill="url(#g1-hero-hold)" stroke="{C['crimson']}" stroke-width="1.8"/>

    <!-- 6 dashed ceiling crown runs -->
    <line x1="{X(37):.1f}" y1="{Y(5):.1f}" x2="{X(141):.1f}" y2="{Y(5):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(141):.1f}" y1="{Y(5):.1f}" x2="{X(141):.1f}" y2="{Y(121):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(5):.1f}" y1="{Y(121):.1f}" x2="{X(141):.1f}" y2="{Y(121):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(5):.1f}" y1="{Y(71):.1f}" x2="{X(5):.1f}" y2="{Y(121):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(5):.1f}" y1="{Y(71):.1f}" x2="{X(37):.1f}" y2="{Y(71):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(37):.1f}" y1="{Y(5):.1f}" x2="{X(37):.1f}" y2="{Y(27.5):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>
    <line x1="{X(37):.1f}" y1="{Y(38.5):.1f}" x2="{X(37):.1f}" y2="{Y(71):.1f}" stroke="{C['crown']}" stroke-width="2.2" stroke-dasharray="6 3"/>

    <text x="{X(90):.1f}" y="{Y(17):.1f}" font-size="13.5" fill="{C['crown']}" text-anchor="middle">North crown: 115-1/2"</text>
    <text x="{X(74):.1f}" y="{Y(114):.1f}" font-size="13.5" fill="{C['crown']}" text-anchor="middle">South crown: 147" (1 scarf)</text>
    <text x="{X(136):.1f}" y="{Y(58):.1f}" font-size="13.5" fill="{C['crown']}" text-anchor="end">East: 126-1/4"</text>
    <text x="{X(10):.1f}" y="{Y(97):.1f}" font-size="13" fill="{C['crown']}">Nook: 59-3/4"</text>
    <text x="{X(15):.1f}" y="{Y(58):.1f}" font-size="13" fill="{C['crown']}" text-anchor="middle" stroke="#f7faf9" stroke-width="3" paint-order="stroke">Step: 31-1/2"</text>

    <line x1="{X(42):.1f}" y1="{Y(33):.1f}" x2="{X(54):.1f}" y2="{Y(33):.1f}" stroke="{C['open']}" stroke-width="1.3"/>
    <text x="{X(57):.1f}" y="{Y(37):.1f}" font-size="13" fill="{C['open']}">Hood return blocks</text>

    <line x1="{X(136):.1f}" y1="{Y(105):.1f}" x2="{X(120):.1f}" y2="{Y(91):.1f}" stroke="{C['crimson']}" stroke-width="1.3"/>
    <text x="{X(118):.1f}" y="{Y(89):.1f}" font-size="13" fill="{C['crimson']}" text-anchor="end">Subpanel (13"–27-1/2")</text>

    <!-- Right Legend & Stick Summary Box -->
    <rect x="382" y="44" width="358" height="240" rx="6" fill="#ffffff" stroke="{C['line']}" stroke-width="1.4"/>
    <text x="398" y="66" font-size="14.6" fill="{C['primary']}">3-Part Lowe’s System (29 Sticks Total)</text>
    <text x="398" y="89" font-size="13.2" fill="{C['open']}">• Part 1: 11 × 8-ft white PVC ornate trim</text>
    <text x="412" y="106" font-size="12.7" font-weight="500" fill="{C['muted']}">3 base cap + 8 box cove-bead (45° miter snips)</text>
    <text x="398" y="128" font-size="13.2" fill="{C['crown']}">• Part 2: 6 × 12-ft white PVC ceiling crown</text>
    <text x="412" y="145" font-size="12.7" font-weight="500" fill="{C['muted']}">Waterproof 3-5/8" crown (1 scarf on 147" South)</text>

    <text x="398" y="168" font-size="13.2" fill="{C['primary']}">• Part 3: 12 × 8-ft off-the-shelf S4S boards</text>
    <text x="412" y="185" font-size="12.7" font-weight="500" fill="{C['ink']}">3 × 1×10 pine base (9-1/4" stock, skip ripping)</text>
    <text x="412" y="201" font-size="12.7" font-weight="500" fill="{C['ink']}">3 × 1×3 · 3 × 1×4 · 3 × 1×2 primed MDF boards</text>

    <text x="398" y="219" font-size="12.7" fill="{C['lock']}">• Waterproof PVC skips shellac; seal MDF cut ends</text>

    <rect x="398" y="229" width="16" height="9" fill="{C['woodsoft']}" stroke="#8a5e24" stroke-width="1.3"/>
    <text x="420" y="238" font-size="12.8" fill="#684312">Flat 2×4 crown blocking before ceiling drywall</text>
    {scale_bar_svg(398, 253, s)}
    """
    return svg_box(760, 304, 'g1-hero', 'Full Kitchen reflected ceiling plan showing 2x4 crown blocking zones and 16-stick Kitchen trim summary.', body)


def hero_p2_crown_walls() -> str:
    """Part 2 Hero (760x366): Full-height equal-scale renderings of West Range Wall (66-1/4 in.) AND South Sink/Window Wall (147 in.)."""
    s = 2.35
    MT = 40
    H = 121.5
    Y = lambda aff: MT + (H - aff) * s

    # Left Wall: West Range Wall (66.25" wide -> 155.7px)
    ox1 = 22
    L1 = 66.25
    X1 = lambda x: ox1 + x * s

    # Right Wall: South Sink & Window Wall (147" wide -> 345.5px; Facing South: Left = SE 0", Right = SW 147")
    ox2 = 342
    L2 = 147.0
    X2 = lambda x: ox2 + x * s

    hcl = 33.125
    sh = 8.625
    cl_end = hcl - sh / 2 - 0.5
    cr_start = hcl + sh / 2 + 0.5

    body = f"""
    <!-- WEST RANGE WALL FULL RENDERING -->
    <text x="{ox1}" y="20" font-size="15" fill="{C['primary']}">West Range Wall (66-1/4" · Facing West)</text>
    <text x="{ox1}" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Left: Step corner · Right: North corner</text>
    <rect x="{X1(0):.1f}" y="{Y(H):.1f}" width="{L1 * s:.1f}" height="{H * s:.1f}" fill="url(#g2-hero-tile)" stroke="{C['ink']}" stroke-width="1.7"/>

    <!-- Range wall 2 crown runs + 8-5/8" hood cover -->
    <rect x="{X1(0):.1f}" y="{Y(121.5):.1f}" width="{cl_end * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <rect x="{X1(cr_start):.1f}" y="{Y(121.5):.1f}" width="{(L1 - cr_start) * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <rect x="{X1(hcl - sh / 2):.1f}" y="{Y(121.5):.1f}" width="{sh * s:.1f}" height="{40 * s:.1f}" fill="#dfe5e8" stroke="{C['ink']}" stroke-width="1.5"/>
    <polygon points="{X1(hcl - 15):.1f},{Y(67):.1f} {X1(hcl + 15):.1f},{Y(67):.1f} {X1(hcl + 15):.1f},{Y(70.5):.1f} {X1(hcl + sh / 2):.1f},{Y(81.5):.1f} {X1(hcl - sh / 2):.1f},{Y(81.5):.1f} {X1(hcl - 15):.1f},{Y(70.5):.1f}" fill="#cfd8dc" stroke="{C['ink']}" stroke-width="1.5"/>

    <!-- Range wall base cabinets & 30" Viking range -->
    <rect x="{X1(0):.1f}" y="{Y(36):.1f}" width="{18 * s:.1f}" height="{36 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="{X1(18):.1f}" y="{Y(36):.1f}" width="{30 * s:.1f}" height="{36 * s:.1f}" fill="#dfe4e6" stroke="{C['ink']}" stroke-width="1.5"/>
    <rect x="{X1(48):.1f}" y="{Y(36):.1f}" width="{18.25 * s:.1f}" height="{36 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <text x="{X1(33):.1f}" y="{Y(18):.1f}" font-size="13.5" text-anchor="middle">30" Range</text>

    <line x1="{X1(cr_start + 8):.1f}" y1="{Y(119):.1f}" x2="{X1(70):.1f}" y2="{Y(110):.1f}" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="{X1(72):.1f}" y="{Y(112):.1f}" font-size="13.5" fill="{C['crown']}">Two 28-5/16" runs</text>
    <text x="{X1(72):.1f}" y="{Y(104):.1f}" font-size="13" font-weight="500" fill="{C['crown']}">45° returns, 1/2" off</text>
    <text x="{X1(72):.1f}" y="{Y(96):.1f}" font-size="13" font-weight="500" fill="{C['crown']}">8-5/8" hood cover</text>

    {hdim_svg(X1(0), X1(L1), Y(0) + 20, '66-1/4" West range wall', C['ink'], 14.0)}

    <!-- SOUTH SINK & WINDOW WALL FULL RENDERING -->
    <text x="{ox2}" y="20" font-size="15" fill="{C['primary']}">South Sink &amp; Window Wall (147" · Facing South)</text>
    <text x="{ox2}" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Left: Southeast 0" corner · Right: Southwest rear door</text>
    <rect x="{X2(0):.1f}" y="{Y(H):.1f}" width="{L2 * s:.1f}" height="{H * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.7"/>

    <!-- 147" white PVC ceiling crown (1 scarf joint over ceiling blocking) -->
    <rect x="{X2(0):.1f}" y="{Y(121.5):.1f}" width="{L2 * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="{X2(0):.1f}" y1="{Y(118.875) + 1.5:.1f}" x2="{X2(L2):.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>
    <text x="{X2(73.5):.1f}" y="{Y(111):.1f}" font-size="13" fill="{C['crown']}" text-anchor="middle">147" white PVC crown (14-13/16" above window)</text>

    <!-- SE Corner Upper (0..24", 54..97") + 3 Walnut Shelves (26.5..66", 54 / 68.25 / 82.5") -->
    <rect x="{X2(0):.1f}" y="{Y(94):.1f}" width="{24 * s:.1f}" height="{40 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="{X2(0):.1f}" y="{Y(97):.1f}" width="{25.5 * s:.1f}" height="{3 * s:.1f}" fill="#9eb4b7" stroke="{C['cab']}" stroke-width="1.3"/>
    <rect x="{X2(26.5):.1f}" y="{Y(55.75):.1f}" width="{39.5 * s:.1f}" height="{1.75 * s:.1f}" fill="{C['walnut']}"/>
    <rect x="{X2(26.5):.1f}" y="{Y(70.0):.1f}" width="{39.5 * s:.1f}" height="{1.75 * s:.1f}" fill="{C['walnut']}"/>
    <rect x="{X2(26.5):.1f}" y="{Y(84.25):.1f}" width="{39.5 * s:.1f}" height="{1.75 * s:.1f}" fill="{C['walnut']}"/>
    <text x="{X2(46):.1f}" y="{Y(89):.1f}" font-size="12.5" font-weight="500" fill="{C['walnut']}" text-anchor="middle">Walnut shelves</text>

    <!-- Kitchen Window (72-7/8" to 106-11/16" west, sill ~46", head 104-1/16") -->
    <rect x="{X2(69.5):.1f}" y="{Y(104.06):.1f}" width="{40.5 * s:.1f}" height="{58 * s:.1f}" fill="url(#g2-hero-edw)" stroke="{C['edw']}" stroke-width="1.4"/>
    <rect x="{X2(73):.1f}" y="{Y(100.5):.1f}" width="{33.5 * s:.1f}" height="{51 * s:.1f}" fill="#eef5f8" stroke="{C['ink']}" stroke-width="1.3"/>
    <line x1="{X2(73):.1f}" y1="{Y(75):.1f}" x2="{X2(106.5):.1f}" y2="{Y(75):.1f}" stroke="{C['ink']}" stroke-width="1.4"/>
    <text x="{X2(90):.1f}" y="{Y(84):.1f}" font-size="13" fill="{C['ink']}" text-anchor="middle">Window</text>

    <!-- South Sink Run Cabinets (0..111" west: 36" corner + 15" base + 24" DW + 33" sink base + filler) & 4" upstand -->
    <rect x="{X2(0):.1f}" y="{Y(36):.1f}" width="{111 * s:.1f}" height="{36 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <line x1="{X2(36):.1f}" y1="{Y(36):.1f}" x2="{X2(36):.1f}" y2="{Y(0):.1f}" stroke="{C['cab']}" stroke-width="1.1"/>
    <line x1="{X2(51):.1f}" y1="{Y(36):.1f}" x2="{X2(51):.1f}" y2="{Y(0):.1f}" stroke="{C['cab']}" stroke-width="1.1"/>
    <line x1="{X2(75):.1f}" y1="{Y(36):.1f}" x2="{X2(75):.1f}" y2="{Y(0):.1f}" stroke="{C['cab']}" stroke-width="1.1"/>
    <line x1="{X2(108):.1f}" y1="{Y(36):.1f}" x2="{X2(108):.1f}" y2="{Y(0):.1f}" stroke="{C['cab']}" stroke-width="1.1"/>
    <rect x="{X2(0):.1f}" y="{Y(40):.1f}" width="{111 * s:.1f}" height="{4 * s:.1f}" fill="{C['stonefill']}" stroke="{C['stone']}" stroke-width="1.2"/>
    <text x="{X2(55):.1f}" y="{Y(18):.1f}" font-size="13.5" text-anchor="middle">South Sink Cabinets (no wainscot)</text>

    <!-- Southwest Rear Door (25-7/8" x 78-5/8") + Reused Original Edwardian Doorway Casing -->
    <rect x="{X2(114):.1f}" y="{Y(82.5):.1f}" width="{32.5 * s:.1f}" height="{82.5 * s:.1f}" fill="url(#g2-hero-edw)" stroke="{C['edw']}" stroke-width="1.5"/>
    <rect x="{X2(117.5):.1f}" y="{Y(78.6):.1f}" width="{25.875 * s:.1f}" height="{78.6 * s:.1f}" fill="#ffffff" stroke="{C['ink']}" stroke-width="1.4"/>
    <text x="{X2(130.5):.1f}" y="{Y(44):.1f}" font-size="13" text-anchor="middle">Rear</text>
    <text x="{X2(130.5):.1f}" y="{Y(37):.1f}" font-size="13" text-anchor="middle">Door</text>

    {hdim_svg(X2(0), X2(L2), Y(0) + 20, '147" South sink & rear-door wall', C['ink'], 14.0)}

    <!-- Height ticks on right -->
    <text x="{X2(L2) + 6:.1f}" y="{Y(121.5) + 4:.1f}" font-size="13" fill="{C['ink']}">121-1/2"</text>
    <text x="{X2(L2) + 6:.1f}" y="{Y(104) + 5:.1f}" font-size="13" fill="{C['muted']}">104"</text>
    <text x="{X2(L2) + 6:.1f}" y="{Y(36) + 4:.1f}" font-size="13" fill="{C['ink']}">36"</text>
    <text x="{X2(L2) + 6:.1f}" y="{Y(0) + 4:.1f}" font-size="13" fill="{C['ink']}">0"</text>
    {scale_bar_svg(192, Y(24), s)}
    """
    return svg_box(760, 362, 'g2-hero', 'Full-height equal-scale renderings of the 66-1/4 inch West Range Wall and 147 inch South Window Wall ceiling crown runs.', body)


def hero_p3_east_wall() -> str:
    """Part 3 Hero (760x366): Full-height equal-scale rendering of the ENTIRE East Refrigerator Wall (126-1/4 in. x 121-1/2 in.)."""
    s = 2.42
    MT = 40
    L, H = 126.25, 121.5
    ox = 222
    X = lambda x: ox + x * s
    Y = lambda y: MT + (H - y) * s

    body = f"""
    <text x="24" y="20" font-size="15.5" fill="{C['primary']}">Full East Wall Rendering (126-1/4" Wide × 121-1/2" Tall · Facing East)</text>
    <text x="24" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Left: Northeast Hallway corner · Right: Southeast 0" corner</text>

    <rect x="{X(0):.1f}" y="{Y(H):.1f}" width="{L * s:.1f}" height="{H * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.8"/>
    <rect x="{X(0):.1f}" y="{Y(121.5):.1f}" width="{L * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="{X(0):.1f}" y1="{Y(118.875) + 1.5:.1f}" x2="{X(L):.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>

    <!-- Northeast Hallway Opening (29-1/2" x 79") + Reused Original Edwardian Doorway Casing -->
    <rect x="{X(0.25):.1f}" y="{Y(83):.1f}" width="{33.5 * s:.1f}" height="{83 * s:.1f}" fill="url(#g3-hero-edw)" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="{X(0.25):.1f}" y="{Y(79):.1f}" width="{29.5 * s:.1f}" height="{79 * s:.1f}" fill="#ffffff" stroke="{C['ink']}" stroke-width="1.5"/>
    <text x="{X(15):.1f}" y="{Y(46):.1f}" font-size="13" text-anchor="middle">Hallway</text>
    <text x="{X(15):.1f}" y="{Y(39):.1f}" font-size="12.5" font-weight="500" fill="{C['muted']}" text-anchor="middle">29-1/2"</text>

    <!-- Continuous 9-1/4" x 3/4" 1x10 pine baseboard across 14-1/2" pier AND 28" Haier fridge bay -->
    <rect x="{X(33.75):.1f}" y="{Y(9.25):.1f}" width="{(72.25 - 33.75) * s:.1f}" height="{9.25 * s:.1f}" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.7"/>

    <!-- 28" Haier QJS15HYRFS Refrigerator (semi-transparent showing continuous 9-1/4" baseboard behind it) -->
    <rect x="{X(44.25):.1f}" y="{Y(69.875):.1f}" width="{28 * s:.1f}" height="{69.875 * s:.1f}" fill="#dfe5e8" stroke="{C['ink']}" stroke-width="1.6" opacity="0.74"/>
    <rect x="{X(44.25):.1f}" y="{Y(9.25):.1f}" width="{28 * s:.1f}" height="{9.25 * s:.1f}" fill="none" stroke="{C['primary']}" stroke-width="1.8" stroke-dasharray="5 3"/>
    <rect x="{X(47.2):.1f}" y="{Y(14.2):.1f}" width="7" height="10" fill="#ffffff" stroke="{C['open']}" stroke-width="1.4" stroke-dasharray="3 2"/>
    <text x="{X(58.25):.1f}" y="{Y(50):.1f}" font-size="13.5" text-anchor="middle">28" Haier</text>
    <text x="{X(58.25):.1f}" y="{Y(43):.1f}" font-size="13.5" text-anchor="middle">Fridge</text>
    <text x="{X(58.25):.1f}" y="{Y(28):.1f}" font-size="12.5" fill="{C['lock']}" text-anchor="middle">Base only</text>

    <!-- Dining Subpanel Red Zone (13" to 27-1/2" north of SE) -->
    <rect x="{X(98.75):.1f}" y="{Y(121.5):.1f}" width="{14.5 * s:.1f}" height="{68.5 * s:.1f}" fill="url(#g3-hero-hold)" stroke="{C['crimson']}" stroke-width="1.6" stroke-dasharray="5 3"/>

    <!-- East Base Cabinets (54"), 4" Stone Upstand, Counter Outlets & Uppers (54" to 97") -->
    <rect x="{X(72.25):.1f}" y="{Y(36):.1f}" width="{18 * s:.1f}" height="{36 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="{X(90.25):.1f}" y="{Y(36):.1f}" width="{36 * s:.1f}" height="{36 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="{X(72.25):.1f}" y="{Y(40):.1f}" width="{54 * s:.1f}" height="{4 * s:.1f}" fill="{C['stonefill']}" stroke="{C['stone']}" stroke-width="1.3"/>
    <rect x="{X(72.25):.1f}" y="{Y(94):.1f}" width="{30 * s:.1f}" height="{40 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4" opacity="0.88"/>
    <rect x="{X(102.25):.1f}" y="{Y(94):.1f}" width="{24 * s:.1f}" height="{40 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4" opacity="0.88"/>
    <rect x="{X(72.25):.1f}" y="{Y(97):.1f}" width="{54 * s:.1f}" height="{3 * s:.1f}" fill="#9eb4b7" stroke="{C['cab']}" stroke-width="1.4"/>
    <text x="{X(100):.1f}" y="{Y(18):.1f}" font-size="13.5" text-anchor="middle" stroke="{C['cabfill']}" stroke-width="3.2" paint-order="stroke">54" Cabinets</text>
    <text x="{X(99):.1f}" y="{Y(74):.1f}" font-size="13.5" text-anchor="middle">East Uppers</text>

    <!-- Left Margin Callouts -->
    <line x1="{X(32):.1f}" y1="{Y(66):.1f}" x2="204" y2="{Y(78):.1f}" stroke="{C['edw']}" stroke-width="1.3"/>
    <text x="200" y="{Y(80):.1f}" font-size="14" fill="{C['edw']}" text-anchor="end">Reused Edwardian</text>
    <text x="200" y="{Y(73):.1f}" font-size="14" fill="{C['edw']}" text-anchor="end">hallway casing</text>

    <line x1="{X(40):.1f}" y1="{Y(5):.1f}" x2="204" y2="{Y(26):.1f}" stroke="{C['primary']}" stroke-width="1.3"/>
    <text x="200" y="{Y(31):.1f}" font-size="14" fill="{C['primary']}" text-anchor="end">Continuous 9-1/4" base</text>
    <text x="200" y="{Y(24):.1f}" font-size="13.5" font-weight="500" fill="{C['primary']}" text-anchor="end">(1×10 pine, fridge + pier;</text>
    <text x="200" y="{Y(17):.1f}" font-size="13.5" font-weight="500" fill="{C['lock']}" text-anchor="end">no 36" wainscot here)</text>

    <!-- Right Margin Callouts -->
    <line x1="{X(113):.1f}" y1="{Y(112):.1f}" x2="554" y2="{Y(112):.1f}" stroke="{C['crimson']}" stroke-width="1.3"/>
    <text x="558" y="{Y(114):.1f}" font-size="14" fill="{C['crimson']}">Dining Subpanel strip</text>
    <text x="558" y="{Y(106):.1f}" font-size="13.5" font-weight="500" fill="{C['crimson']}">(13"–27-1/2" north:</text>
    <text x="558" y="{Y(98):.1f}" font-size="13.5" fill="{C['crimson']}">ceiling nails ONLY)</text>

    <text x="558" y="{Y(56):.1f}" font-size="14" fill="{C['lock']}">2" rear fridge air gap:</text>
    <text x="558" y="{Y(48):.1f}" font-size="13.5" font-weight="500" fill="{C['ink']}">3/4" base fits inside</text>
    <text x="558" y="{Y(40):.1f}" font-size="13.5" font-weight="500" fill="{C['ink']}">without pushing out</text>

    {scale_bar_svg(558, Y(14), s)}
    {hdim_svg(X(29.75), X(72.25), Y(0) + 18, '42-1/2" base', C['primary'], 13.5)}
    {hdim_svg(X(72.25), X(126.25), Y(0) + 18, '54" cabinets', C['ink'], 13.5)}
    {hdim_svg(X(0), X(L), Y(0) + 36, '126-1/4" total East wall (Southeast 0" at right)', C['ink'], 14.0)}
    """
    return svg_box(760, 376, 'g3-hero', 'Full-height equal-scale rendering of the 126-1/4 inch East Refrigerator Wall.', body)


def hero_p4_north_wall() -> str:
    """Part 4 Hero (760x376): Full-height equal-scale rendering of Open Wall 1 — North Wall (115-1/2 in. x 121-1/2 in.)."""
    s = 2.42
    MT = 40
    L, H = 115.5, 121.5
    ox = 232
    X = lambda x: ox + x * s
    Y = lambda y: MT + (H - y) * s

    bays_html = []
    cur = 25.625
    for idx in range(4):
        bays_html.append(f'<rect x="{X(cur):.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C["newfill"]}" stroke="{C["primary"]}" stroke-width="1.5"/>')
        if idx < 3:
            bx0 = X(cur + 2.5 + 0.75)
            by0 = Y(31.0)
            bays_html.append(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{25.125 * s:.1f}" height="{21.0 * s:.1f}" fill="none" stroke="{C["open"]}" stroke-width="1.25"/>')
            cx = cur + 2.5 + 26.625 / 2
            bays_html.append(f'<text x="{X(cx):.1f}" y="{Y(23.5):.1f}" font-size="13" fill="{C["primary"]}" text-anchor="middle">Bay {idx + 1}</text>')
            bays_html.append(f'<text x="{X(cx):.1f}" y="{Y(17):.1f}" font-size="12.5" font-weight="500" fill="{C["ink"]}" text-anchor="middle">26-5/8"</text>')
            cur += 2.5 + 26.625

    body = f"""
    <text x="24" y="20" font-size="15.5" fill="{C['primary']}">Full North Wall Rendering (115-1/2" Wide × 121-1/2" Tall · Facing North)</text>
    <text x="24" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Left: West range corner (0") · Right: Northeast hallway corner (115-1/2")</text>

    <rect x="{X(0):.1f}" y="{Y(H):.1f}" width="{L * s:.1f}" height="{H * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.8"/>
    <rect x="{X(0):.1f}" y="{Y(121.5):.1f}" width="{L * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="{X(0):.1f}" y1="{Y(118.875) + 1.5:.1f}" x2="{X(L):.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>

    <!-- Range-right 18" base cabinet (24" carcass + 25-1/2" stone counter) -->
    <rect x="{X(0):.1f}" y="{Y(34.75):.1f}" width="{24 * s:.1f}" height="{34.75 * s:.1f}" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.5"/>
    <rect x="{X(0):.1f}" y="{Y(36):.1f}" width="{25.5 * s:.1f}" height="{1.25 * s:.1f}" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.6"/>
    <text x="{X(12):.1f}" y="{Y(21):.1f}" font-size="13" text-anchor="middle">24" Base</text>

    <!-- 3-Bay 3-Part Wainscot (89-7/8" cap/rail; 91-1/2" 1x10 pine baseboard to cabinet side) -->
    <rect x="{X(25.625):.1f}" y="{Y(31.75):.1f}" width="{89.875 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['bay']}"/>
    <rect x="{X(24):.1f}" y="{Y(9.25):.1f}" width="{91.5 * s:.1f}" height="{9.25 * s:.1f}" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <rect x="{X(25.625):.1f}" y="{Y(35.25):.1f}" width="{89.875 * s:.1f}" height="{3.5 * s:.1f}" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X(25.625):.1f}" y="{Y(35.25):.1f}" width="{89.875 * s:.1f}" height="{1.125 * s:.1f}" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="{X(25.625):.1f}" y="{Y(36):.1f}" width="{89.875 * s:.1f}" height="{0.75 * s + 1.2:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <line x1="{X(25.625):.1f}" y1="{Y(35.25) + 1.5:.1f}" x2="{X(L):.1f}" y2="{Y(35.25) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>
    {''.join(bays_html)}

    <!-- Approximate / Not-Set Low Outlet & Entry Dimmer Switch (dashed) -->
    <rect x="{X(68.25):.1f}" y="{Y(14.9):.1f}" width="{4.5 * s:.1f}" height="{2.8 * s:.1f}" rx="1.5" fill="#ffffff" stroke="{C['open']}" stroke-width="1.6" stroke-dasharray="3 2"/>
    <rect x="{X(107.25):.1f}" y="{Y(50.25):.1f}" width="{4.5 * s:.1f}" height="{4.5 * s:.1f}" rx="1.5" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.6" stroke-dasharray="3 2"/>

    <text x="{X(58):.1f}" y="{Y(82):.1f}" font-size="14" font-weight="500" fill="{C['muted']}" text-anchor="middle">82-7/8" smooth painted upper wall</text>

    <!-- Left Margin Callouts -->
    <line x1="{X(25.5):.1f}" y1="{Y(36):.1f}" x2="214" y2="{Y(58):.1f}" stroke="{C['lock']}" stroke-width="1.3"/>
    <text x="210" y="{Y(60):.1f}" font-size="13.8" fill="{C['lock']}" text-anchor="end">Cap flush w/ counter</text>
    <text x="210" y="{Y(53):.1f}" font-size="13.2" font-weight="500" fill="{C['lock']}" text-anchor="end">(1/8" caulk gap at nose)</text>

    <line x1="{X(28.5):.1f}" y1="{Y(31.2):.1f}" x2="214" y2="{Y(35):.1f}" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="210" y="{Y(37):.1f}" font-size="13.5" fill="{C['open']}" text-anchor="end">White PVC base cap</text>
    <text x="210" y="{Y(30):.1f}" font-size="13.2" font-weight="500" fill="{C['open']}" text-anchor="end">&amp; 45° snip cove-bead</text>

    <line x1="{X(24):.1f}" y1="{Y(5):.1f}" x2="214" y2="{Y(12):.1f}" stroke="{C['primary']}" stroke-width="1.3"/>
    <text x="210" y="{Y(16):.1f}" font-size="13.8" fill="{C['primary']}" text-anchor="end">91-1/2" 1×10 pine base</text>
    <text x="210" y="{Y(9):.1f}" font-size="13.2" font-weight="500" fill="{C['muted']}" text-anchor="end">butts 24" cabinet side</text>

    <!-- Right Margin Callouts -->
    <line x1="{X(L):.1f}" y1="{Y(120.2):.1f}" x2="532" y2="{Y(120.2):.1f}" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="536" y="{Y(120.2) + 4:.1f}" font-size="14" fill="{C['crown']}">115-1/2" PVC crown</text>

    <line x1="{X(111.75):.1f}" y1="{Y(48):.1f}" x2="532" y2="{Y(56):.1f}" stroke="{C['open']}" stroke-width="1.3"/>
    <text x="536" y="{Y(58):.1f}" font-size="14" fill="{C['open']}">Entry dimmer switch</text>
    <text x="536" y="{Y(50):.1f}" font-size="13.5" font-weight="500" fill="{C['open']}">(approx., not set)</text>

    <polyline points="{X(72.75):.1f},{Y(12.2):.1f} {X(118):.1f},{Y(12.2):.1f} 532,{Y(28):.1f}" fill="none" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="536" y="{Y(31):.1f}" font-size="14" fill="{C['open']}">Low wall outlet</text>
    <text x="536" y="{Y(23):.1f}" font-size="13.5" font-weight="500" fill="{C['open']}">(approx., not set)</text>

    {scale_bar_svg(536, Y(6), s)}
    {hdim_svg(X(0), X(25.5), Y(0) + 18, '25-1/2"', C['ink'], 13.5)}
    {hdim_svg(X(25.625), X(L), Y(0) + 18, '89-7/8" wainscot (3 equal bays)', C['primary'], 13.5)}
    {hdim_svg(X(0), X(L), Y(0) + 36, '115-1/2" total North wall (wall-to-wall)', C['ink'], 14.0)}
    """
    return svg_box(760, 376, 'g4-hero', 'Full-height equal-scale rendering of the 115-1/2 inch North Wall with 3-bay board-and-batten wainscot and 4 inch ceiling crown.', body)


def hero_p5_step_and_nook() -> str:
    """Part 5 Hero (760x376): Full-height equal-scale renderings of BOTH Open Wall 2 (Step 31-1/2 in.) AND Open Wall 3 (West Nook 59-3/4 in.)."""
    s = 2.42
    MT = 40
    H = 121.5
    Y = lambda aff: MT + (H - aff) * s

    # Left Wall: Step Return (31.5" wide -> 76.2px)
    ox1 = 140
    L1 = 31.5
    X1 = lambda x: ox1 + x * s

    # Right Wall: West Rear-Door Nook (59.75" wide -> 144.6px)
    ox2 = 348
    L2 = 59.75
    X2 = lambda x: ox2 + x * s

    body = f"""
    <!-- OPEN WALL 2: FULL STEP RETURN -->
    <text x="{ox1 - 24}" y="20" font-size="15" fill="{C['primary']}">Step Return (31-1/2")</text>
    <text x="{ox1 - 24}" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Facing North</text>
    <rect x="{X1(0):.1f}" y="{Y(H):.1f}" width="{L1 * s:.1f}" height="{H * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.8"/>
    <rect x="{X1(0):.1f}" y="{Y(121.5):.1f}" width="{L1 * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="{X1(0):.1f}" y1="{Y(118.875) + 1.5:.1f}" x2="{X1(L1):.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>

    <rect x="{X1(0):.1f}" y="{Y(31.75):.1f}" width="{L1 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['bay']}"/>
    <rect x="{X1(0):.1f}" y="{Y(9.25):.1f}" width="{L1 * s:.1f}" height="{9.25 * s:.1f}" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <rect x="{X1(0):.1f}" y="{Y(35.25):.1f}" width="{L1 * s:.1f}" height="{3.5 * s:.1f}" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X1(0):.1f}" y="{Y(35.25):.1f}" width="{(L1 + 0.68) * s:.1f}" height="{1.125 * s:.1f}" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="{X1(0):.1f}" y="{Y(36):.1f}" width="{(L1 + 0.75) * s:.1f}" height="{0.75 * s + 1.2:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <rect x="{X1(0.75):.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X1(L1 - 2.5):.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X1(4.0):.1f}" y="{Y(31.0):.1f}" width="{24.25 * s:.1f}" height="{21.0 * s:.1f}" fill="none" stroke="{C['open']}" stroke-width="1.25"/>
    <text x="{X1(L1 / 2):.1f}" y="{Y(22):.1f}" font-size="13" fill="{C['primary']}" text-anchor="middle">1 Bay</text>
    <text x="{X1(L1 / 2):.1f}" y="{Y(15):.1f}" font-size="12.5" font-weight="500" fill="{C['ink']}" text-anchor="middle">25-3/4"</text>

    <line x1="{X1(L1):.1f}" y1="{Y(35.5):.1f}" x2="128" y2="{Y(46):.1f}" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="124" y="{Y(50):.1f}" font-size="13.5" fill="{C['primary']}" text-anchor="end">45° return at</text>
    <text x="124" y="{Y(43):.1f}" font-size="13.5" fill="{C['primary']}" text-anchor="end">range cabinet</text>

    {hdim_svg(X1(0), X1(L1), Y(0) + 18, '31-1/2" Step', C['primary'], 13.5)}

    <!-- OPEN WALL 3: FULL WEST REAR-DOOR NOOK -->
    <text x="{ox2}" y="20" font-size="15.5" fill="{C['primary']}">West Rear-Door Nook (59-3/4" · Facing West)</text>
    <text x="{ox2}" y="35" font-size="13" font-weight="500" fill="{C['muted']}">Left: Reused South door casing · Right: Step corner</text>
    <rect x="{X2(0):.1f}" y="{Y(H):.1f}" width="{L2 * s:.1f}" height="{H * s:.1f}" fill="{C['wall']}" stroke="{C['ink']}" stroke-width="1.8"/>
    <rect x="{X2(0):.1f}" y="{Y(121.5):.1f}" width="{L2 * s:.1f}" height="{2.625 * s:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="{X2(0):.1f}" y1="{Y(118.875) + 1.5:.1f}" x2="{X2(L2):.1f}" y2="{Y(118.875) + 1.5:.1f}" stroke="{C['shadow']}" stroke-width="1.8"/>

    <!-- Reused South-wall Edwardian rear-door casing at 0" left + inward door swing -->
    <rect x="{X2(0):.1f}" y="{Y(82.5):.1f}" width="{1.1 * s:.1f}" height="{82.5 * s:.1f}" fill="url(#g5-hero-edw)" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="{X2(1.1):.1f}" y="{Y(78.6):.1f}" width="{25.875 * s:.1f}" height="{78.6 * s:.1f}" fill="none" stroke="{C['open']}" stroke-width="1.4" stroke-dasharray="5 3"/>
    <text x="{X2(14):.1f}" y="{Y(64):.1f}" font-size="13" fill="{C['open']}" text-anchor="middle">Inward</text>
    <text x="{X2(14):.1f}" y="{Y(57):.1f}" font-size="13" fill="{C['open']}" text-anchor="middle">door</text>

    <!-- 2 Equal Nook Bays + Full 1x4 Corner Batten -->
    <rect x="{X2(1.1):.1f}" y="{Y(31.75):.1f}" width="{(L2 - 1.1) * s:.1f}" height="{22.5 * s:.1f}" fill="{C['bay']}"/>
    <rect x="{X2(1.1):.1f}" y="{Y(9.25):.1f}" width="{(L2 - 1.1) * s:.1f}" height="{9.25 * s:.1f}" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <rect x="{X2(1.1):.1f}" y="{Y(35.25):.1f}" width="{(L2 - 1.1) * s:.1f}" height="{3.5 * s:.1f}" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X2(1.25):.1f}" y="{Y(35.25):.1f}" width="{(L2 - 1.25) * s:.1f}" height="{1.125 * s:.1f}" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="{X2(1.25):.1f}" y="{Y(36):.1f}" width="{(L2 - 1.25) * s:.1f}" height="{0.75 * s + 1.2:.1f}" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <rect x="{X2(1.1):.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X2(28.5):.1f}" y="{Y(31.75):.1f}" width="{2.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X2(L2 - 3.5):.1f}" y="{Y(31.75):.1f}" width="{3.5 * s:.1f}" height="{22.5 * s:.1f}" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="{X2(4.35):.1f}" y="{Y(31.0):.1f}" width="{23.4 * s:.1f}" height="{21.0 * s:.1f}" fill="none" stroke="{C['open']}" stroke-width="1.25"/>
    <rect x="{X2(31.75):.1f}" y="{Y(31.0):.1f}" width="{23.75 * s:.1f}" height="{21.0 * s:.1f}" fill="none" stroke="{C['open']}" stroke-width="1.25"/>
    <text x="{X2(16):.1f}" y="{Y(22):.1f}" font-size="13" fill="{C['primary']}" text-anchor="middle">Bay 1</text>
    <text x="{X2(43.5):.1f}" y="{Y(22):.1f}" font-size="13" fill="{C['primary']}" text-anchor="middle">Bay 2</text>

    <!-- Approximate / Not-Set Nook Low Wall Outlet -->
    <rect x="{X2(41.5):.1f}" y="{Y(14.9):.1f}" width="{4.5 * s:.1f}" height="{2.8 * s:.1f}" rx="1.5" fill="#ffffff" stroke="{C['open']}" stroke-width="1.6" stroke-dasharray="3 2"/>

    <!-- Right & Middle Callouts -->
    <line x1="{X2(1.1):.1f}" y1="{Y(80):.1f}" x2="334" y2="{Y(88):.1f}" stroke="{C['edw']}" stroke-width="1.2"/>
    <text x="330" y="{Y(92):.1f}" font-size="13.5" fill="{C['edw']}" text-anchor="end">Reused door</text>
    <text x="330" y="{Y(85):.1f}" font-size="13.5" fill="{C['edw']}" text-anchor="end">casing (45°</text>
    <text x="330" y="{Y(78):.1f}" font-size="13.5" fill="{C['edw']}" text-anchor="end">cap return)</text>

    <line x1="{X2(L2):.1f}" y1="{Y(26):.1f}" x2="510" y2="{Y(48):.1f}" stroke="{C['primary']}" stroke-width="1.3"/>
    <text x="514" y="{Y(52):.1f}" font-size="14" fill="{C['primary']}">1×4 corner batten</text>
    <text x="514" y="{Y(44):.1f}" font-size="13.5" font-weight="500" fill="{C['muted']}">(full 3-1/2" or rip 3-1/4")</text>

    <line x1="{X2(46):.1f}" y1="{Y(13.5):.1f}" x2="510" y2="{Y(24):.1f}" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="514" y="{Y(28):.1f}" font-size="14" fill="{C['open']}">Low outlet (approx.,</text>
    <text x="514" y="{Y(20):.1f}" font-size="13.5" font-weight="500" fill="{C['open']}">not set — keep clear)</text>

    {scale_bar_svg(514, Y(76), s)}
    {hdim_svg(X2(0), X2(L2), Y(0) + 18, '59-3/4" West nook (2 equal bays)', C['primary'], 13.5)}
    """
    return svg_box(760, 366, 'g5-hero', 'Full-height equal-scale renderings of the 31-1/2 inch Step Return and 59-3/4 inch West Rear-Door Nook walls.', body)


# -----------------------------------------------------------------------------
# COMPACT CLOSE-UP STEP DIAGRAMS (300 x 136, 1 PER STEP CARD)
# -----------------------------------------------------------------------------

def fig_p1_s1() -> str:
    return svg_box(300, 134, 'g1-s1', 'Flat 2x4 crown blocking between joists.', f"""
    <rect x="20" y="24" width="24" height="92" fill="{C['wood']}" stroke="#7c5622" stroke-width="1.4"/>
    <rect x="256" y="24" width="24" height="92" fill="{C['wood']}" stroke="#7c5622" stroke-width="1.4"/>
    <rect x="44" y="50" width="212" height="26" fill="{C['woodsoft']}" stroke="#7c5622" stroke-width="1.7"/>
    <circle cx="32" cy="58" r="2.8" fill="{C['ink']}"/><circle cx="32" cy="68" r="2.8" fill="{C['ink']}"/>
    <circle cx="268" cy="58" r="2.8" fill="{C['ink']}"/><circle cx="268" cy="68" r="2.8" fill="{C['ink']}"/>
    <text x="150" y="68" font-size="14.5" fill="#684312" text-anchor="middle">Flat 2×4 block</text>
    <text x="150" y="102" font-size="13.5" fill="{C['muted']}" text-anchor="middle">Flush with joist bottoms</text>
    """)


def fig_p1_s2() -> str:
    return svg_box(300, 134, 'g1-s2', 'Off-the-shelf 9-1/4 inch 1x10 pine baseboard and handheld 45 degree miter snips for white PVC trim.', f"""
    <rect x="18" y="16" width="264" height="38" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.4"/>
    <text x="150" y="34" font-size="14" text-anchor="middle">1×10 Pine Base: 9-1/4"</text>
    <text x="150" y="49" font-size="12.5" font-weight="500" fill="{C['lock']}" text-anchor="middle">(stock width · skip ripping)</text>
    <rect x="18" y="72" width="160" height="34" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.5"/>
    <line x1="158" y1="72" x2="178" y2="106" stroke="{C['crimson']}" stroke-width="2.2"/>
    <text x="90" y="94" font-size="13.5" fill="{C['open']}" text-anchor="middle">White PVC trim</text>
    <text x="234" y="88" font-size="13.5" fill="{C['open']}" text-anchor="middle">45° miter</text>
    <text x="234" y="104" font-size="13.5" fill="{C['open']}" text-anchor="middle">snips</text>
    """)


def fig_p1_s3() -> str:
    return svg_box(300, 134, 'g1-s3', 'Sealing crosscut ends of 1x2, 1x3, and 1x4 MDF boards; waterproof PVC skips shellac.', f"""
    <rect x="28" y="26" width="170" height="50" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="192" y="26" width="7" height="50" fill="#f3c677" stroke="{C['open']}" stroke-width="1.3"/>
    <rect x="218" y="38" width="36" height="13" rx="3" fill="{C['primary']}"/>
    <rect x="200" y="40" width="18" height="9" fill="#d9a45b"/>
    <text x="110" y="56" font-size="14" text-anchor="middle">1×2 / 1×3 / 1×4 MDF</text>
    <text x="150" y="100" font-size="13.5" fill="{C['open']}" text-anchor="middle">2 coats shellac on MDF cut ends</text>
    <text x="150" y="118" font-size="13" fill="{C['lock']}" text-anchor="middle">(waterproof PVC skips shellac)</text>
    """)


def fig_p2_s1() -> str:
    return svg_box(300, 134, 'g2-s1', 'Snapping ~2-5/8 inch PVC ceiling crown chalk baseline.', f"""
    <rect x="28" y="16" width="244" height="12" fill="#dce6ec" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="28" y="28" width="12" height="90" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <polygon points="40,28 92,28 92,37 70,54 54,76 40,88" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="40" y1="88" x2="268" y2="88" stroke="{C['crimson']}" stroke-width="1.8" stroke-dasharray="6 4"/>
    <text x="176" y="64" font-size="14" fill="{C['crown']}" text-anchor="middle">~2-5/8" PVC drop</text>
    <text x="164" y="116" font-size="13.5" fill="{C['crimson']}" text-anchor="middle">Snap chalk line all around</text>
    """)


def fig_p2_s2() -> str:
    return svg_box(300, 134, 'g2-s2', 'Ceiling-only nailing over East Dining Subpanel strip.', f"""
    <rect x="22" y="16" width="256" height="16" fill="{C['woodsoft']}" stroke="#7c5622" stroke-width="1.3"/>
    <rect x="22" y="32" width="24" height="88" fill="{C['crimsonsoft']}" stroke="{C['crimson']}" stroke-width="1.4"/>
    <polygon points="46,32 106,32 106,41 80,62 60,86 46,100" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <line x1="88" y1="44" x2="78" y2="18" stroke="{C['lock']}" stroke-width="2.4"/>
    <text x="196" y="54" font-size="14" fill="{C['lock']}" text-anchor="middle">Nail UP into block</text>
    <text x="196" y="88" font-size="14" fill="{C['crimson']}" text-anchor="middle">Subpanel: NO wall</text>
    <text x="196" y="106" font-size="14" fill="{C['crimson']}" text-anchor="middle">nails (13"–27-1/2")</text>
    """)


def fig_p2_s3() -> str:
    return svg_box(300, 134, 'g2-s3', '45 degree crown returned ends 1/2 inch clear of 8-5/8 inch hood cover.', f"""
    <rect x="16" y="16" width="268" height="14" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="114" y="30" width="72" height="50" fill="#dfe6e9" stroke="{C['ink']}" stroke-width="1.7"/>
    <text x="150" y="59" font-size="13.5" text-anchor="middle">8-5/8"</text>
    <polygon points="16,30 105,30 81,54 16,54" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <polygon points="105,30 105,54 81,54" fill="#ffffff" stroke="{C['crown']}" stroke-width="1.4"/>
    <polygon points="195,30 284,30 284,54 219,54" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <polygon points="195,30 219,54 195,54" fill="#ffffff" stroke="{C['crown']}" stroke-width="1.4"/>
    <text x="150" y="108" font-size="14" fill="{C['crown']}" text-anchor="middle">45° returns · 1/2" gap each side</text>
    """)


def fig_p3_s1() -> str:
    return svg_box(300, 134, 'g3-s1', 'Side view of 3/4 inch baseboard inside Haier 2 inch rear cooling air gap.', f"""
    <rect x="22" y="14" width="16" height="104" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="38" y="76" width="14" height="42" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <rect x="72" y="18" width="80" height="100" rx="4" fill="#dfe5e8" stroke="{C['ink']}" stroke-width="1.6"/>
    <line x1="16" y1="118" x2="284" y2="118" stroke="{C['ink']}" stroke-width="2"/>
    <text x="112" y="68" font-size="14" text-anchor="middle">Fridge</text>
    <text x="222" y="46" font-size="14" fill="{C['lock']}" text-anchor="middle">2" rear air gap</text>
    <text x="222" y="88" font-size="14" fill="{C['primary']}" text-anchor="middle">3/4" base fits</text>
    <text x="222" y="106" font-size="13.5" fill="{C['primary']}" text-anchor="middle">inside gap</text>
    """)


def fig_p3_s2() -> str:
    return svg_box(300, 134, 'g3-s2', 'Square-butt into thicker plinth versus 45 degree bevel into thinner casing.', f"""
    <text x="16" y="20" font-size="13.5" fill="{C['lock']}">A. Thicker plinth: square-butt</text>
    <polygon points="20,28 96,28 96,50 20,50" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.5"/>
    <rect x="96" y="28" width="184" height="14" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <text x="16" y="82" font-size="13.5" fill="{C['open']}">B. Thinner casing: 45° bevel</text>
    <polygon points="20,90 96,90 96,101 20,105" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.5"/>
    <polygon points="96,90 280,90 280,106 106,106 96,99" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    """)


def fig_p3_s3() -> str:
    return svg_box(300, 134, 'g3-s3', 'North baseboard tucking under counter overhang to butt 24 inch cabinet side.', f"""
    <rect x="20" y="28" width="80" height="88" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="20" y="18" width="96" height="10" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.5"/>
    <rect x="100" y="76" width="180" height="40" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <line x1="14" y1="116" x2="286" y2="116" stroke="{C['ink']}" stroke-width="2"/>
    <text x="60" y="74" font-size="13.5" text-anchor="middle">24" base</text>
    <text x="190" y="101" font-size="14" fill="{C['primary']}" text-anchor="middle">Base butts cabinet</text>
    """)


def fig_p4_s1() -> str:
    return svg_box(300, 134, 'g4-s1', 'Laser line off installed countertop setting vertical batten cut length.', f"""
    <rect x="18" y="34" width="70" height="84" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="18" y="24" width="82" height="10" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.5"/>
    <line x1="18" y1="24" x2="284" y2="24" stroke="{C['crimson']}" stroke-width="2" stroke-dasharray="6 3"/>
    <rect x="104" y="24" width="174" height="24" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="104" y="48" width="20" height="44" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="88" y="92" width="190" height="26" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.3"/>
    <text x="204" y="74" font-size="14" fill="{C['lock']}" text-anchor="middle">Cut battens to laser</text>
    """)


def fig_p4_s2() -> str:
    return svg_box(300, 134, 'g4-s2', 'Nailing top rail, flat cap, and add-on flush base cap 1/8 inch off stone counter nose.', f"""
    <rect x="18" y="38" width="76" height="16" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.5"/>
    <rect x="100" y="38" width="182" height="11" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.5"/>
    <rect x="100" y="49" width="182" height="36" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="100" y="49" width="182" height="13" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.3" stroke-dasharray="4 2"/>
    <text x="191" y="79" font-size="13.5" fill="{C['primary']}" text-anchor="middle">89-7/8" rail &amp; cap</text>
    <text x="150" y="24" font-size="13.5" fill="{C['crimson']}" text-anchor="middle">1/8" caulk gap at counter</text>
    <text x="150" y="112" font-size="13.2" fill="{C['open']}" text-anchor="middle">White PVC base cap flush under cap</text>
    """)


def fig_p4_s3() -> str:
    return svg_box(300, 134, 'g4-s3', 'Three equal 26-5/8 inch North bays with add-on 45 degree cove-bead frames clearing dashed outlet.', f"""
    <rect x="18" y="24" width="264" height="20" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="18" y="94" width="264" height="20" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.3"/>
    <rect x="18" y="44" width="12" height="50" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="102" y="44" width="12" height="50" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="186" y="44" width="12" height="50" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="270" y="44" width="12" height="50" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.3"/>
    <rect x="33" y="47" width="66" height="44" fill="none" stroke="{C['open']}" stroke-width="1.2" stroke-dasharray="3 2"/>
    <rect x="117" y="47" width="66" height="44" fill="none" stroke="{C['open']}" stroke-width="1.2" stroke-dasharray="3 2"/>
    <rect x="201" y="47" width="66" height="44" fill="none" stroke="{C['open']}" stroke-width="1.2" stroke-dasharray="3 2"/>
    <rect x="138" y="72" width="24" height="14" fill="#ffffff" stroke="{C['open']}" stroke-width="1.5" stroke-dasharray="3 2"/>
    <text x="66" y="73" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>
    <text x="150" y="63" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>
    <text x="234" y="73" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>
    """)


def fig_p5_s1() -> str:
    return svg_box(300, 134, 'g5-s1', '45 degree cap self-return 1/8 inch shy of reused Southwest Edwardian door casing.', f"""
    <rect x="20" y="14" width="14" height="96" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="20" y="100" width="210" height="14" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="34" y="86" width="96" height="14" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="34" y="42" width="13" height="44" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <polygon points="34,16 58,16 58,64 34,84" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <text x="174" y="42" font-size="14" fill="{C['crown']}" text-anchor="middle">45° cap return</text>
    <text x="174" y="60" font-size="13.5" fill="{C['crown']}" text-anchor="middle">1/8" shy of casing</text>
    <text x="196" y="96" font-size="13.5" fill="{C['edw']}" text-anchor="middle">Reused casing</text>
    """)


def fig_p5_s2() -> str:
    return svg_box(300, 134, 'g5-s2', 'Full 1x4 inside-corner batten (or ripped 3-1/4 inch) at Step corner.', f"""
    <rect x="20" y="18" width="14" height="94" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="20" y="18" width="244" height="14" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="34" y="32" width="14" height="58" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <rect x="48" y="32" width="50" height="14" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <text x="174" y="54" font-size="14" fill="{C['primary']}" text-anchor="middle">1×4 corner batten</text>
    <text x="174" y="74" font-size="13.5" fill="{C['lock']}" text-anchor="middle">Full 3-1/2" (skip rip)</text>
    <text x="174" y="102" font-size="13.5" fill="{C['muted']}" text-anchor="middle">45° return at range end</text>
    """)


def fig_p5_s3() -> str:
    return svg_box(300, 134, 'g5-s3', 'Elastomeric caulk bead along bottom baseboard-to-floor joint.', f"""
    <rect x="28" y="16" width="16" height="96" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.1"/>
    <rect x="44" y="50" width="16" height="62" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <line x1="18" y1="112" x2="282" y2="112" stroke="{C['ink']}" stroke-width="2"/>
    <circle cx="44" cy="50" r="4" fill="{C['primary']}"/><circle cx="60" cy="111" r="4.5" fill="{C['open']}"/>
    <text x="178" y="48" font-size="14" fill="{C['primary']}" text-anchor="middle">Caulk top &amp; counter</text>
    <text x="178" y="88" font-size="14" fill="{C['open']}" text-anchor="middle">Elastomeric floor caulk</text>
    <text x="178" y="106" font-size="13.5" fill="{C['muted']}" text-anchor="middle">+ 2 coats trim enamel</text>
    """)


# -----------------------------------------------------------------------------
# CSS & HTML ASSEMBLY (FULL-WALL HERO TOP + 3-COLUMN STEP STRIP + 390x844 MOBILE)
# -----------------------------------------------------------------------------

CSS = r"""
* { box-sizing: border-box; }
html {
  scroll-padding-top: 64px;
  background: #edf2f0;
  color: #162a33;
  font: 16px/1.42 -apple-system, BlinkMacSystemFont, "Segoe UI", "IBM Plex Sans", Arial, sans-serif;
}
body { margin: 0; }
a { color: #165a70; text-underline-offset: 3px; }
.nb { white-space: nowrap; }
nav {
  position: sticky;
  top: 0;
  z-index: 5;
  background: #122d3a;
  color: #ffffff;
  padding: 5px 8px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 4px;
  flex-wrap: wrap;
}
nav a {
  color: inherit;
  text-decoration: none;
  line-height: 1.15;
  font-weight: 650;
  font-size: 13.5px;
  border-radius: 7px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  min-width: 44px;
  padding: 6px 9px;
  white-space: nowrap;
}
nav a:hover { background: #cdeee7; color: #10353b; }
main { max-width: 1060px; margin: 0 auto; padding: 16px 14px 28px; }
section.sheet {
  background: #ffffff;
  border: 1px solid #cad8d5;
  padding: clamp(16px, 2.4vw, 24px);
  border-radius: 14px;
  margin: 0 0 22px;
}
header, footer {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  align-items: center;
  flex-wrap: wrap;
}
header {
  color: #165a70;
  font-size: 13px;
  font-weight: 750;
  letter-spacing: .04em;
  text-transform: uppercase;
}
header em {
  font-size: 12.5px;
  font-weight: 650;
  letter-spacing: 0;
  text-transform: none;
  color: #824412;
  background: #fdf1dc;
  padding: 4px 10px;
  border-radius: 999px;
  font-style: normal;
}
h1 {
  font-size: clamp(21px, 2.8vw, 27px);
  line-height: 1.15;
  letter-spacing: -.02em;
  margin: 6px 0 5px;
  color: #102833;
}
.where {
  font-size: 14.8px;
  line-height: 1.35;
  margin: 0 0 8px;
  color: #36535f;
}
.kit-strip {
  background: #ebf5f7;
  border: 1px solid #bfd7de;
  border-left: 4px solid #1b5e73;
  border-radius: 8px;
  padding: 8px 11px;
  font-size: 14.2px;
  line-height: 1.33;
  margin: 0 0 11px;
}
.hero-wall {
  margin: 0 0 12px;
  border: 1.5px solid #b8cbc7;
  border-radius: 11px;
  overflow: hidden;
  background: #f7faf9;
}
.hero-wall svg {
  display: block;
  width: 100%;
  height: auto;
}
.photo-strip {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 7px;
  margin: 0 0 9px;
}
.photo-item {
  background: #f8fbfa;
  border: 1px solid #c8d8d4;
  border-radius: 8px;
  padding: 5px 6px;
  display: flex;
  flex-direction: column;
  gap: 3px;
}
.photo-thumb {
  height: 88px;
  background: #ffffff;
  border: 1px solid #d5e2df;
  border-radius: 5px;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2px;
}
.photo-thumb img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  display: block;
}
.photo-cap {
  font-size: 12.6px;
  line-height: 1.24;
  color: #16323d;
}
.photo-cap strong {
  display: block;
  color: #165a70;
  margin-bottom: 1px;
}
.walk-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8px;
  margin: 0 0 11px;
}
.walk-pill {
  background: #f4f8f7;
  border: 1px solid #cad8d5;
  border-radius: 9px;
  padding: 7px 9px;
  font-size: 13.5px;
  line-height: 1.28;
}
.walk-pill strong { display: block; color: #165a70; margin-bottom: 2px; }
.decisions-box {
  background: #fcf4e4;
  border: 1px solid #e5cb96;
  border-left: 5px solid #965607;
  border-radius: 10px;
  padding: 10px 13px;
}
.decisions-box h2 {
  font-size: 16px;
  margin: 0 0 6px;
  color: #693b04;
}
.decisions-box ul {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.decisions-box li {
  font-size: 14.5px;
  line-height: 1.34;
  color: #2b2114;
}
.steps {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  align-items: stretch;
}
.step-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
  background: #f9fcfb;
  border: 1px solid #d0dedb;
  border-radius: 11px;
  padding: 10px 11px;
}
.step-visual {
  margin: 0;
  border-radius: 7px;
  overflow: hidden;
  border: 1px solid #cbd8d5;
  background: #f7faf9;
}
.step-visual svg { display: block; width: 100%; height: auto; }
.step-body { display: flex; flex-direction: column; gap: 5px; min-width: 0; flex: 1; }
.step-head { display: flex; align-items: center; gap: 7px; flex-wrap: wrap; }
.step-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: #1b5e73;
  color: #ffffff;
  font-size: 12.5px;
  font-weight: 750;
  padding: 2.5px 9px;
  border-radius: 999px;
  white-space: nowrap;
}
.step-card h2 {
  font-size: 16px;
  line-height: 1.22;
  margin: 0;
  color: #102833;
}
.step-card p {
  margin: 0;
  font-size: 14.2px;
  line-height: 1.36;
  color: #1e3b47;
}
.watch {
  background: #fae9e7;
  border-left: 4px solid #a5271b;
  padding: 5px 8px;
  border-radius: 6px;
  font-size: 13.3px !important;
  color: #5c160f !important;
  margin-top: auto !important;
}
.check-line {
  background: #e6f3ea;
  border-left: 4px solid #24693d;
  padding: 5px 8px;
  border-radius: 6px;
  font-size: 13.3px !important;
  color: #164427 !important;
  margin-top: auto !important;
}
svg text {
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", Arial, sans-serif;
  font-weight: 700;
  fill: #162a33;
}
footer {
  margin-top: 10px;
  font-size: 13.5px;
  border-top: 1px solid #d1dfdc;
  padding-top: 7px;
  color: #415c66;
}
footer a {
  font-weight: 650;
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 4px 8px;
}
.mini { display: none; }

@media (max-width: 780px) {
  html { font-size: 15.5px; scroll-padding-top: 56px; }
  main { padding: 8px 8px 18px; }
  section.sheet { padding: 11px; border-radius: 11px; margin-bottom: 14px; }
  nav { gap: 3px; padding: 4px; }
  nav a { font-size: 12px; padding: 5px 6px; min-width: 44px; min-height: 44px; }
  .mini { display: inline; }
  .wide { display: none; }
  h1 { font-size: 19.5px; margin: 4px 0 3px; }
  .where { font-size: 13.5px; margin-bottom: 6px; }
  .kit-strip { font-size: 13px; padding: 6px 8px; margin-bottom: 8px; }
  .hero-wall { margin-bottom: 6px; }
  .photo-strip { grid-template-columns: repeat(3, 1fr); gap: 4px; margin-bottom: 6px; }
  .photo-item { padding: 3px 4px; gap: 2px; }
  .photo-thumb { height: 54px; padding: 2px; }
  .photo-cap { font-size: 10.7px; line-height: 1.15; }
  .walk-grid { grid-template-columns: 1fr 1fr; gap: 4px; margin-bottom: 5px; }
  .walk-pill { padding: 5px 7px; font-size: 12.3px; }
  .decisions-box { padding: 7px 9px; }
  .decisions-box h2 { font-size: 14px; margin-bottom: 3px; }
  .decisions-box li { font-size: 12.8px; line-height: 1.28; }
  .steps { grid-template-columns: 1fr; gap: 8px; }
  .step-card { padding: 8px 9px; gap: 6px; }
  .step-visual svg { max-height: 126px; }
  .step-card h2 { font-size: 15.5px; }
  .step-card p { font-size: 13.8px; line-height: 1.32; }
  .watch, .check-line { font-size: 12.8px !important; padding: 4px 7px; }
  footer { margin-top: 7px; padding-top: 5px; font-size: 12.3px; }
}

@page { size: letter portrait; margin: .30in; }
@media print {
  * { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  html, body, main { background: #ffffff; color: #162a33; margin: 0; padding: 0; font: 9.5pt/1.28 Arial, sans-serif; }
  nav, .screen { display: none !important; }
  section.sheet { background: #ffffff; border: 0; padding: 0; margin: 0; break-after: page; border-radius: 0; }
  section.sheet:last-child { break-after: auto; }
  header { font-size: 8.3pt; }
  header em { font-size: 8pt; padding: 2px 8px; }
  h1 { font-size: 15.5pt; margin: 3px 0 3px; }
  .where { font-size: 9pt; margin: 0 0 5px; }
  .kit-strip { font-size: 8.6pt; padding: 5px 8px; margin: 0 0 7px; break-inside: avoid; }
  .hero-wall { margin: 0 0 6px; border-width: 1.2px; break-inside: avoid; }
  .photo-strip { grid-template-columns: repeat(3, 1fr); gap: 5px; margin: 0 0 6px; break-inside: avoid; }
  .photo-item { padding: 4px 5px; gap: 2px; }
  .photo-thumb { height: 70px; padding: 2px; }
  .photo-cap { font-size: 7.8pt; line-height: 1.16; }
  .walk-grid { grid-template-columns: repeat(5, 1fr); gap: 5px; margin: 0 0 6px; }
  .walk-pill { font-size: 8.3pt; padding: 5px 6px; }
  .decisions-box { padding: 7px 10px; break-inside: avoid; }
  .decisions-box h2 { font-size: 9.8pt; margin-bottom: 4px; }
  .decisions-box li { font-size: 8.7pt; line-height: 1.26; }
  .steps { grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .step-card { padding: 7px 8px; gap: 5px; border-radius: 8px; break-inside: avoid; }
  .step-badge { font-size: 8pt; padding: 1.5px 7px; }
  .step-card h2 { font-size: 9.8pt; line-height: 1.18; }
  .step-card p { font-size: 8.6pt; line-height: 1.26; }
  .watch, .check-line { font-size: 8.2pt !important; padding: 4px 6px; }
  footer { margin-top: 7px; padding-top: 4px; font-size: 8.2pt; }
}
"""


def step_card(num: int, title: str, svg_html: str, body_html: str) -> str:
    return (
        '<article class="step-card">'
        f'<figure class="step-visual">{svg_html}</figure>'
        '<div class="step-body">'
        f'<div class="step-head"><span class="step-badge">Step {num}</span><h2>{esc(title)}</h2></div>'
        f'{body_html}'
        '</div></article>'
    )


def build_guided_html() -> str:
    nav = (
        '<nav aria-label="Guided plan parts">'
        '<a href="#part-0"><span class="wide">Start Here</span><span class="mini">Start</span></a>'
        '<a href="#part-1"><span class="wide">1 · Prep &amp; Seal</span><span class="mini">1·Prep</span></a>'
        '<a href="#part-2"><span class="wide">2 · Crown</span><span class="mini">2·Crown</span></a>'
        '<a href="#part-3"><span class="wide">3 · East Wall</span><span class="mini">3·East</span></a>'
        '<a href="#part-4"><span class="wide">4 · North Wall</span><span class="mini">4·North</span></a>'
        '<a href="#part-5"><span class="wide">5 · Step &amp; Nook</span><span class="mini">5·Nook</span></a>'
        '</nav>'
    )

    pages: list[str] = []

    # --- PART 0: DESIGN INTRO, FULL BAY RENDERING, REAL-LIFE PHOTOS, WALK-IN MAP & FIELD CHOICES ---
    p_bb = PHOTOS['finished_board_and_batten']
    p_edw = PHOTOS['ornate_edwardian_cove_boxes']
    p_bc = PHOTOS['primed_basecap_cove_bead']
    p_s4s = PHOTOS['primed_mdf_s4s_board']
    p_crn = PHOTOS['primed_mdf_4in_crown']
    p_ret = PHOTOS['installed_crown_return']
    pages.append(
        '<section class="sheet" id="part-0" data-part="Part 0 · Start Here">'
        '<header>Kitchen Guided Plan · Page 1 of 6 <em>3-Part Lowe’s System · Easy Install</em></header>'
        '<h1>What We Are Building &amp; Where to Start</h1>'
        '<p class="where">Three open walls get <strong>3-part wainscot flush with the counter</strong>, the fridge wall gets <strong>9-1/4" 1×10 pine base only</strong>, and all six walls get <strong>white PVC ceiling crown</strong>.</p>'
        f'<figure class="hero-wall">{hero_p0_overview()}</figure>'
        '<div class="photo-strip" aria-label="Real-life moulding profiles and finished look">'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_bb["data_uri"]}" alt="Finished half-wall board-and-batten wainscot with flat ledge cap"></div>'
        '<div class="photo-cap"><strong>1. Flat Board Frame</strong>1×10 base, 1×3, 1×4 &amp; 1×2 cap</div></div>'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_edw["data_uri"]}" alt="Finished white wainscoting with 45-degree mitered cove-bead trim inside the boxes"></div>'
        '<div class="photo-cap"><strong>2. Snip-Fit PVC Boxes</strong>45° white PVC cove inside boxes</div></div>'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_bc["data_uri"]}" alt="White Edwardian PVC base-cap and cove-bead moulding profile"></div>'
        '<div class="photo-cap"><strong>3. PVC Base-Cap &amp; Cove</strong>Snips by hand; waterproof PVC</div></div>'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_s4s["data_uri"]}" alt="Factory-primed white square-edge S4S board"></div>'
        '<div class="photo-cap"><strong>4. Stock S4S Boards</strong>9-1/4" pine base + MDF boards</div></div>'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_crn["data_uri"]}" alt="White PVC Colonial ceiling crown profile"></div>'
        '<div class="photo-cap"><strong>5. 12-ft White PVC Crown</strong>Light 3-5/8" waterproof crown</div></div>'
        '<div class="photo-item">'
        f'<div class="photo-thumb"><img src="{p_ret["data_uri"]}" alt="Installed white ceiling crown 45-degree return and inside corner"></div>'
        '<div class="photo-cap"><strong>6. Crown 45° Return</strong>1/2" off hood &amp; coped corner</div></div>'
        '</div>'
        '<div class="walk-grid">'
        '<div class="walk-pill"><strong>1 · Prep &amp; Seal</strong>2×4 blocks, snips &amp; MDF ends</div>'
        '<div class="walk-pill"><strong>2 · PVC Crown</strong>Light 12-ft crown (6 walls)</div>'
        '<div class="walk-pill"><strong>3 · East Wall</strong>9-1/4" pine base &amp; casings</div>'
        '<div class="walk-pill"><strong>4 · North Wall</strong>Counter match + 3 PVC boxes</div>'
        '<div class="walk-pill"><strong>5 · Step &amp; Nook</strong>2 nook bays, step &amp; caulk</div>'
        '</div>'
        '<div class="decisions-box"><h2>3-Part Easy-Install Rules Before Cutting</h2><ul>'
        '<li><strong>3-Part Lowe’s System:</strong> stock <strong>9-1/4" 1×10 pine base</strong> skips ripping; <strong>11/16"×1-1/8" white PVC base cap</strong> tucks flush under the 1×2 cap and <strong>5/16"×3/4" white PVC cove-bead</strong> snips at 45° with miter snips inside all 6 boxes (see Lowe’s Takeoff Sheet).</li>'
        '<li><strong>Meet reused Edwardian casings:</strong> square-butt 3/4" base into a thicker plinth (7/8"+) or cut a 45° bevel into a thinner edge; end the 1-1/2" cap &amp; PVC base cap in a 45° return 1/8" shy.</li>'
        '<li><strong>Check approximate boxes:</strong> low outlets and the entry switch are not set — check boxes so battens and PVC cove clear plates.</li>'
        '</ul></div>'
        '<footer><span>1231 11th Ave, Unit 4 · Kitchen Trim Guided Plan · Page 1 of 6</span><a class="screen" href="#part-1">Next · Part 1 Prep &amp; Seal ›</a></footer>'
        '</section>'
    )

    # --- PART 1: FULL REFLECTED CEILING PLAN + BLOCKING & FAST PREP ---
    p1_steps = ''.join([
        step_card(
            1, 'Add 2×4 crown blocking', fig_p1_s1(),
            '<p>Screw flat <strong>2×4 blocks</strong> flush with joist bottoms along parallel walls, East <strong>13"–27-1/2" north</strong> (Subpanel), and both hood returns.</p>'
            '<p class="check-line"><strong>Check:</strong> Solid backing everywhere ceiling crown lands; drywall bays smooth.</p>'
        ),
        step_card(
            2, 'Stock 1×10 base & miter snips', fig_p1_s2(),
            '<p>Stock <strong>1×10 primed pine baseboard comes 9-1/4" tall off the rack</strong> (skip table-saw ripping). Set handheld <strong>45° miter snips</strong> to 45° for all white PVC ornate trim.</p>'
        ),
        step_card(
            3, 'Seal only MDF crosscut ends', fig_p1_s3(),
            '<p>Waterproof white PVC crown, base cap, and cove-bead <strong>skip shellac</strong>. Brush <strong>two coats of shellac primer</strong> only onto the quick crosscut ends of 1×2, 1×3, and 1×4 MDF boards.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-1" data-part="Part 1 · Ceiling Plan &amp; Prep">'
        '<header>Part 1 of 5 · Page 2 of 6 <em>Full Ceiling Blocking Map &amp; Easy Prep</em></header>'
        '<h1>Add Crown Blocking &amp; Prep 3-Part Stock</h1>'
        '<p class="where"><strong>Where:</strong> Open ceiling joists before 1/2" ceiling drywall, then quick crosscuts once drywall, cabinets, counters, and flooring are in.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 2×4 blocks &amp; 3" screws · miter saw &amp; handheld 45° miter snips · 6 × 12-ft PVC crown + 12 × 8-ft flat boards + 11 × 8-ft PVC trim · shellac primer.</div>'
        f'<figure class="hero-wall">{hero_p1_ceiling_plan()}</figure>'
        f'<div class="steps">{p1_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 2 of 6</span><a class="screen" href="#part-2">Next · Part 2 Ceiling Crown ›</a></footer>'
        '</section>'
    )

    # --- PART 2: FULL WEST RANGE & SOUTH WINDOW WALL RENDERINGS + WHITE PVC CEILING CROWN ---
    p2_steps = ''.join([
        step_card(
            1, 'Snap PVC drop & cut 12-ft sticks', fig_p2_s1(),
            '<p>Hold a <strong>3-5/8" white PVC crown scrap</strong> at its natural ceiling angle (~2-5/8" wall drop) and snap a chalk line. Stick 1: North; Stick 2: East; Stick 3: Nook + Step + Range Left; Sticks 4 &amp; 5: South (1 scarf) + Range Right.</p>'
        ),
        step_card(
            2, 'Cope corners & guard Subpanel', fig_p2_s2(),
            '<p>Cope inside 90° corners, miter 45° at the Step outside corner, and nail every 16" with 2-1/2" finish nails (12-ft PVC hangs easily solo).</p>'
            '<p class="watch"><strong>Watch out (East 13"–27-1/2" north):</strong> Nail <strong>upward into ceiling blocking ONLY</strong>.</p>'
        ),
        step_card(
            3, '45° returns 1/2" off hood cover', fig_p2_s3(),
            '<p>End both 28-5/16" West range runs <strong>1/2" shy of the 8-5/8" metal hood cover</strong> with 45° returned ends. Waterproof cellular PVC resists cooking steam right out of the box.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-2" data-part="Part 2 · Ceiling Crown Walls">'
        '<header>Part 2 of 5 · Page 3 of 6 <em>Full West Range &amp; South Window Walls</em></header>'
        '<h1>Hang the 3-5/8" White PVC Ceiling Crown (All 6 Walls)</h1>'
        '<p class="where"><strong>Where:</strong> Around all six Kitchen walls after new 1/2" ceiling drywall is primed — clears South window head by 14-13/16" and stops 1/2" off the hood cover.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 6 × 12-ft sticks of 3-5/8" white cellular PVC crown · miter &amp; coping saws · chalk line · 15-gauge or 16-gauge nailer (2-1/2" finish nails).</div>'
        f'<figure class="hero-wall">{hero_p2_crown_walls()}</figure>'
        f'<div class="steps">{p2_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 3 of 6</span><a class="screen" href="#part-3">Next · Part 3 East Fridge Wall ›</a></footer>'
        '</section>'
    )

    # --- PART 3: FULL EAST REFRIGERATOR WALL RENDERING + 9-1/4" PINE BASEBOARD & REUSED CASINGS ---
    p3_steps = ''.join([
        step_card(
            1, 'Run pine base behind fridge', fig_p3_s1(),
            '<p>Put <strong>no 36" wainscot</strong> behind the fridge or pier. Run stock <strong>9-1/4" 1×10 primed pine base</strong> from the 18" cabinet side to the Hallway casing (~38-1/2" net, Stick 3) inside the 2" rear air gap.</p>'
            '<p class="check-line"><strong>Check:</strong> Confirm ~12" fridge outlet (approx.) clears the 9-1/4" pine base.</p>'
        ),
        step_card(
            2, 'Meet reused Hallway casing', fig_p3_s2(),
            '<p>Measure historic casing edge: <strong>square-butt</strong> 3/4" pine base if the plinth is thicker (7/8"+), or cut a <strong>45° eased bevel</strong> (prime fresh wood end) if thinner (5/8"–3/4").</p>'
        ),
        step_card(
            3, 'Fit North, Nook & Step base', fig_p3_s3(),
            '<p>Slide North 1×10 pine base (~91-1/2", Stick 1) under overhang to 24" cabinet side. Scribe Nook base (~59", Stick 2) to South door casing; butt Step base (31-1/2") with a 45° range return.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-3" data-part="Part 3 · Full East Fridge Wall">'
        '<header>Part 3 of 5 · Page 4 of 6 <em>Full East Refrigerator Wall Rendering</em></header>'
        '<h1>East Fridge Wall 9-1/4" Pine Baseboard &amp; Door Casings</h1>'
        '<p class="where"><strong>Where:</strong> Facing East (Hallway opening on your left, 54" cabinets and Southeast 0" corner on your right), then along the floor on North, Nook, and Step.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 3 × 8-ft stock 1×10 (9-1/4") primed pine baseboard sticks · tape &amp; level · miter saw &amp; block plane · 2-1/2" finish nailer · wood primer.</div>'
        f'<figure class="hero-wall">{hero_p3_east_wall()}</figure>'
        f'<div class="steps">{p3_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 4 of 6</span><a class="screen" href="#part-4">Next · Part 4 Full North Wall ›</a></footer>'
        '</section>'
    )

    # --- PART 4: FULL NORTH WALL RENDERING + 3-BAY WAINSCOT ---
    p4_steps = ''.join([
        step_card(
            1, 'Laser counter & cut battens', fig_p4_s1(),
            '<p>Shine a laser off the installed counter (36" target). Measure from <strong>9-1/4" pine base</strong> to laser, subtract <strong>3/4" cap and 3-1/2" rail</strong>, and cut 1×3 MDF battens (<strong>22-1/2" target</strong>; seal cut ends).</p>'
        ),
        step_card(
            2, 'Nail rail, cap & PVC base cap', fig_p4_s2(),
            '<p>Cut 1×4 rail and 1×2 cap from <strong>1/8" right of the 25-1/2" counter nose</strong> to corner (89-7/8"). Nail rail and cap, then pin <strong>11/16"×1-1/8" white PVC base cap</strong> flush under the 1×2 cap lip.</p>'
        ),
        step_card(
            3, '3 bays + snip-fit PVC cove', fig_p4_s3(),
            '<p>Set end battens 1/8" off counter and in corner; divide into <strong>3 equal bays</strong> (~26-5/8"). Snip <strong>5/16"×3/4" white PVC cove-bead at 45° with handheld miter snips</strong> and pin inside all 3 boxes (23-ga 1-1/4" pins).</p>'
            '<p class="check-line"><strong>Check:</strong> Verify actual low outlet spot (approx., not set) clears battens &amp; PVC cove.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-4" data-part="Part 4 · Full North Wall">'
        '<header>Part 4 of 5 · Page 5 of 6 <em>Open Wall 1 · Full North Wall Rendering</em></header>'
        '<h1>Build the North Wall 3-Bay Wainscot (89-7/8")</h1>'
        '<p class="where"><strong>Where:</strong> Facing North — the 25-1/2" range-right counter is on your <strong>left (0")</strong> and the northeast hallway corner is on your <strong>right (115-1/2")</strong>.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> Laser &amp; 4-ft level · 1×4 rail &amp; 1×2 cap (Stick 1) · four 1×3 battens · white PVC base cap &amp; box cove-bead · handheld 45° miter snips · 15/16-ga, 18-ga &amp; 23-ga nailers.</div>'
        f'<figure class="hero-wall">{hero_p4_north_wall()}</figure>'
        f'<div class="steps">{p4_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 5 of 6</span><a class="screen" href="#part-5">Next · Part 5 Step &amp; West Nook ›</a></footer>'
        '</section>'
    )

    # --- PART 5: FULL STEP RETURN & WEST NOOK RENDERINGS + FINISH ---
    p5_steps = ''.join([
        step_card(
            1, '45° cap return at South casing', fig_p5_s1(),
            '<p>Confirm reused South door casing is set, then tape clear Nook span (~58-3/4"). End the <strong>1-1/2" cap and white PVC base cap in a 45° return 1/8" shy of the casing</strong>; test door swing.</p>'
        ),
        step_card(
            2, 'Corner, Nook & Step PVC boxes', fig_p5_s2(),
            '<p>Scribe south batten to casing, set <strong>full 1×4 corner batten</strong> (or rip 3-1/4"), and center one Nook batten. Butt Step trim (25-3/4" bay, <strong>45° range return</strong>); snip &amp; pin <strong>45° white PVC cove-bead</strong> inside all 3 boxes.</p>'
        ),
        step_card(
            3, 'Caulk floor joint & apply enamel', fig_p5_s3(),
            '<p>Fill nail holes, run a <strong>1/8" flexible bead</strong> at the counter, and seal the <strong>pine baseboard-to-floor joint with elastomeric paintable caulk</strong>; sand 220-grit and paint 2 enamel coats across boards &amp; PVC.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-5" data-part="Part 5 · Full Step &amp; West Nook">'
        '<header>Part 5 of 5 · Page 6 of 6 <em>Open Walls 2 &amp; 3 · Full Wall Renderings</em></header>'
        '<h1>Build the Step Return &amp; West Nook, Then Caulk &amp; Paint</h1>'
        '<p class="where"><strong>Where:</strong> Facing North at the 31-1/2" Step return, and facing West in the 59-3/4" rear-door nook (reused South door casing on your left, Step corner on your right).</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 1×4 rail &amp; 1×2 cap (Stick 2) · 1×4 corner batten · four 1×3 battens · white PVC base cap &amp; cove-bead · 45° miter snips · elastomeric caulk &amp; trim enamel.</div>'
        f'<figure class="hero-wall">{hero_p5_step_and_nook()}</figure>'
        f'<div class="steps">{p5_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 6 of 6</span><a class="screen" href="#part-0">Back to Start ↑</a></footer>'
        '</section>'
    )

    doc_title = 'Unit 4 — Kitchen 3-Part Easy-Install Wainscot & White PVC Ceiling Crown Guided Plan (English)'
    return (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(doc_title)}</title>\n'
        f'<style>{CSS}</style>\n'
        '</head>\n'
        '<body>\n'
        f'{nav}\n'
        '<main>\n'
        + '\n'.join(pages)
        + '\n</main>\n</body>\n</html>\n'
    )


BANNED = [
    r'\$\s?\d', r'\bJohn\b', r'\bErvin\b', r'\b' + 'Ti' + r'sa\b', r'Todoist',
    r'\bD0[1-4]\b', r'\bL0[1-4]\b', r'\bRUL-[A-Za-z0-9_-]*', r'\bIMG_\d+',
    r'\b[\w-]+\.(?:json|py|md|html|pdf)\b', r'\b\d+\.\d+\b',
    r'\bKW-\d+\b', r'\bKD-[1-9]\b', r'\bC-[1-6][LR]?\b', r'\bG[1-5][AB]?\b', r'\bGroup\s+[1-5]\b',
    r'\bWhole-Unit\b', r'\bW2-N\b', r'\bN-LOW\b', r'\bW-NOOK\b', r'\bSW-ENTRY\b', r'\bREF-1\b', r'\bHD-1\b',
    r'\bAFF\b', r'\bO\.C\.\b', r'\bCEC\b', r'\bCBC\b', r'\bNEC\b', r'#\d{5,}',
    r'\bpermit\b', r'\binspection\b', r'\binspector\b', r'\badhesive\b',
]

AUDIT_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const docOverflow = document.documentElement.scrollWidth > vw + 1;
  const navTapFails = [];
  document.querySelectorAll('nav a').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width > 0 && (r.height < 43.5 || r.width < 43.5)) {
      navTapFails.push(a.textContent.trim() + ':' + r.width.toFixed(1) + 'x' + r.height.toFixed(1));
    }
  });
  const parts = [];
  document.querySelectorAll('section.sheet').forEach((sec, idx) => {
    const sr = sec.getBoundingClientRect();
    const screens = +(sr.height / vh).toFixed(2);
    const proseWords = Array.from(sec.querySelectorAll('h1, h2, p, li, .walk-pill, .photo-cap'))
      .map(e => e.innerText.trim()).join(' ').split(/\s+/).filter(Boolean).length;
    const imgFails = [];
    sec.querySelectorAll('img').forEach((im, ii) => {
      if (!im.complete || im.naturalWidth === 0) imgFails.push('img ' + ii + ' failed to decode');
      if (getComputedStyle(im).objectFit !== 'contain') imgFails.push('img ' + ii + ' not object-fit:contain');
    });
    const controls = Array.from(sec.querySelectorAll('a, button, input, select, summary'))
      .filter(el => getComputedStyle(el).display !== 'none' && el.getBoundingClientRect().width > 0);
    const tapFails = [];
    controls.forEach(c => {
      const r = c.getBoundingClientRect();
      if (r.height < 43.5 || r.width < 43.5) {
        tapFails.push(c.textContent.trim() + ':' + r.width.toFixed(1) + 'x' + r.height.toFixed(1));
      }
    });
    const svgFails = [];
    let minSvgPx = 99;
    sec.querySelectorAll('svg').forEach(svg => {
      const r = svg.getBoundingClientRect();
      const vb = svg.viewBox.baseVal;
      if (!vb || !vb.width || !r.width) return;
      const k = r.width / vb.width;
      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({
        s: t.textContent.trim(),
        r: t.getBoundingClientRect(),
        px: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k
      })).filter(x => x.s);
      for (const a of texts) {
        minSvgPx = Math.min(minSvgPx, a.px);
        if (a.px < (vw <= 600 ? 5.6 : 11.0)) {
          svgFails.push('small(' + a.px.toFixed(1) + 'px) in ' + svg.id + ': "' + a.s + '"');
        }
        if (a.r.left < r.left - 2 || a.r.right > r.right + 2 || a.r.top < r.top - 2 || a.r.bottom > r.bottom + 2) {
          svgFails.push('clip in ' + svg.id + ': "' + a.s + '"');
        }
      }
      for (let i = 0; i < texts.length; i++) {
        for (let j = i + 1; j < texts.length; j++) {
          const a = texts[i], b = texts[j];
          const ow = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const oh = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (ow > 2.5 && oh > 4.0) {
            svgFails.push('overlap in ' + svg.id + ': "' + a.s + '" / "' + b.s + '"');
          }
        }
      }
    });
    parts.push({
      idx,
      id: sec.id,
      heightPx: Math.round(sr.height),
      screens,
      words: proseWords,
      controls: controls.length,
      minSvgPx: minSvgPx === 99 ? null : +minSvgPx.toFixed(2),
      tapFails,
      svgFails,
      imgFails,
    });
  });
  return {vw, vh, docOverflow, navTapFails, parts};
}
"""


def eval_viewport(html_path: pathlib.Path, w: int, h: int) -> dict:
    run = ('document.fonts.ready.then(() => { const r = (' + AUDIT_JS + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    text = html_path.read_text(encoding='utf-8').replace('</body>', f'<script>{run}</script></body>', 1)
    with tempfile.TemporaryDirectory(prefix='kwg_chk_') as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text, encoding='utf-8')
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                              f'--user-data-dir={td}/profile', f'--window-size={w},{h}', '--virtual-time-budget=6000',
                              '--dump-dom', tmp.as_uri()], check=True, capture_output=True, text=True, timeout=180).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f'Chrome returned no report at {w}x{h}')
    return json.loads(htmllib.unescape(m.group(1)))


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    scrubbed_imgs = re.sub(r'<img\b[^>]*\bsrc="data:image/jpeg;base64,[A-Za-z0-9+/=]+"[^>]*>', '', text)
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'src=') if t in scrubbed_imgs]
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
    words = sorted({m.group(0) for pat in BANNED for m in re.finditer(pat, plain, flags=re.I if pat in (r'\bpermit\b', r'\binspection\b', r'\binspector\b', r'\badhesive\b') else 0)})

    mob = eval_viewport(html_path, 390, 844)
    dsk = eval_viewport(html_path, 1100, 844)

    fails: list[str] = []
    if static:
        fails.append(f'external tags: {static}')
    if words:
        fails.append(f'banned words: {words}')
    if mob['docOverflow']:
        fails.append('390x844 horizontal overflow')
    if dsk['docOverflow']:
        fails.append('1100x844 horizontal overflow')
    if mob['navTapFails']:
        fails.append(f"390x844 nav tap <44px: {mob['navTapFails']}")

    for p in mob['parts']:
        lim_scr = 1.50 if p['idx'] == 0 else 2.50
        lim_ctl = 6 if p['idx'] == 0 else 10
        lim_wrd = 250 if p['idx'] == 0 else 300
        if p['screens'] > lim_scr:
            fails.append(f"390x844 {p['id']} screens {p['screens']} > {lim_scr} ({p['heightPx']}px)")
        if p['controls'] > lim_ctl:
            fails.append(f"390x844 {p['id']} controls {p['controls']} > {lim_ctl}")
        if p['words'] > lim_wrd:
            fails.append(f"390x844 {p['id']} words {p['words']} > {lim_wrd}")
        if p['tapFails']:
            fails.append(f"390x844 {p['id']} tap <44px: {p['tapFails']}")
        for sf in p['svgFails']:
            fails.append(f"390x844 {p['id']} {sf}")
        for imf in p.get('imgFails', []):
            fails.append(f"390x844 {p['id']} {imf}")

    for p in dsk['parts']:
        for sf in p['svgFails']:
            fails.append(f"1100x844 {p['id']} {sf}")

    print(f"{STEM}: {len(mob['parts'])} parts · external={static or 'none'} · banned={words or 'none'} · findings={len(fails)}")
    for p in mob['parts']:
        lim_scr = 1.50 if p['idx'] == 0 else 2.50
        print(f"  [390x844 {p['id']}] {p['screens']:.2f}/{lim_scr:.2f} screens ({p['heightPx']}px) · {p['words']} prose words · {p['controls']} controls")
    for f in fails:
        print(f"  FAIL: {f}")
    return len(fails)


def build_pdf(html_path: pathlib.Path) -> pathlib.Path:
    pdf = html_path.with_suffix('.pdf')
    with tempfile.TemporaryDirectory(prefix='kwg_pdf_') as td:
        subprocess.run([CHROME, '--headless', '--no-pdf-header-footer', f'--user-data-dir={td}',
                        f'--print-to-pdf={pdf}', html_path.resolve().as_uri()],
                       check=True, capture_output=True, timeout=180)
    pages = len(re.findall(rb'/Type\s*/Page(?![A-Za-z])', pdf.read_bytes()))
    print(f"Wrote {pdf} ({pages} pages)")
    if pages != 6:
        raise SystemExit(f"Expected 6 printed PDF pages (1 per part), got {pages}")
    return pdf


def main() -> int:
    html_str = build_guided_html()
    HTML_OUT.write_text(html_str, encoding='utf-8')
    print(f"Wrote {HTML_OUT} ({len(html_str)} bytes)")
    if '--no-pdf' not in sys.argv:
        build_pdf(HTML_OUT)
    bad = run_checks(HTML_OUT)
    print("GUIDED AUDIT:", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
