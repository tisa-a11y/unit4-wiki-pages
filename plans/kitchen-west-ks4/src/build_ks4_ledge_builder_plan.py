#!/usr/bin/env python3
"""Kitchen West Range Wall: Stone Ledge Configuration, Blocking & Cloe Tile Builder Plan (Rev R1, EN, staged).

Task: unit4-u7h (continuing existing plans/kitchen-west-ks4 after closed task unit4-d34.4)
Branch: kitchen-west-range-wall-ledge-and-blocking
Started from:
  - Existing plans/kitchen-west-ks4/ on main (index.html, ks4-renderer.js, ks4-5step-guide.js, ks4-styles.css,
    ks4-5step-guide.css, README.md, assets/P03-IMG_5152.jpeg) and kitchen/kitchen-west-ks4-plan-data.json
  - West Range Wall sheet (KW-06) and Before-the-Backer-Goes-On hold in
    plans/trim-sheets/kitchen/src/build_kitchen_whole_unit_wainscot_plan.py on origin/feat/kitchen-wainscot-and-crown-20261216 (PR 68)
  - Owner configuration update of 2026-12-17 (kitchen/SPEC.md §4/§5, continuity/CURRENT-DECISIONS.md §B,
    04 Reviews/2026-12-17_Oversight_Range-Wall-Ledge_Online-Clearance-Search_R1.md)
  - Primary manuals verified on file: manuals/Viking-VGCC5304BSS-Installation-Manual.pdf (F20543H EN, pp. 4, 8, 10, 11, 13, 18, 20)
    and manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf (AUG06.0301) / Spec-Sheet.pdf (may08.0101)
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

HERE = pathlib.Path(__file__).resolve().parent                     # plans/kitchen-west-ks4/src
UNIT_JSON = HERE.parents[1] / 'trim-sheets' / 'src' / 'data' / 'unit-plan.json'
UNIT = json.loads(UNIT_JSON.read_text(encoding='utf-8'))

OUT_DIR = HERE.parent                                              # plans/kitchen-west-ks4
STEM = 'builder-en'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (
    os.environ.get('CHROME')
    or next(
        (
            c
            for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
            if c and pathlib.Path(c).exists()
        ),
        '',
    )
)

FONT = "'DejaVu Sans','IBM Plex Sans',-apple-system,'Helvetica Neue',Arial,sans-serif"
ADDRESS = '1231 11th Ave, Unit 4'
ISSUE_DATE = '17 Dec 2026'
NB = '\u00a0'

C = dict(
    fg='#1d2326',
    muted='#535e63',
    border='#cfd6d4',
    surface='#f4f5f3',
    paper='#ffffff',
    wall='#fbfbf8',
    primary='#1f5f7a',
    newfill='#d6e7ee',
    crown='#2b4c65',
    crownfill='#d3e2ec',
    stone='#6f665a',
    stonefill='#e7e2d8',
    capfill='#d5cec0',
    tilefill='#f6f3ec',
    cab='#587073',
    cabfill='#cad8d9',
    open='#9a5b06',
    opensoft='#f7ecd9',
    lock='#2f6b3f',
    locksoft='#e4efe6',
    crimson='#a8281c',
    crimsonsoft='#f9e6e4',
    ctx='#8a9296',
    wood='#efe6d6',
    woodstroke='#8c6d46',
    steel='#2c3539',
    yellowwire='#b58500',
)

# -----------------------------------------------------------------------------
# SINGLE GOVERNING DIMENSION DICTIONARY (inches)
# -----------------------------------------------------------------------------
T_BUILDUP = 0.75  # estimated finished floor build-up above bare subfloor (check on site)

D = dict(
    wall_w=66.25,
    ceiling_h=121.5,
    crown_bot=117.5,
    crown_h=4.0,
    crown_run=28.3125,       # 28-5/16 in. each side of 8-5/8 in. shroud + 1/2 in. service gap
    shroud_gap_each=0.5,
    shroud_crown_gap=9.625,  # 8-5/8 + 1/2 + 1/2 = 9-5/8 in.
    left_cab_w=18.0,
    range_x0=18.0,
    range_x1=48.0,
    range_w=30.0,
    range_net_w=29.875,
    island_trim_h=1.0,
    side_trim_above_ctr=0.375,
    island_trim_top=37.375,  # 36 + 3/8 + 1 = 37-3/8 in. AFF (LOCKED low 1 in. island trim, no backguard)
    backer_low_x0=15.0,      # Floor-up 1/2 in. cement backer behind 30 in. range + 3 in. overlap left
    backer_low_x1=51.0,      # Floor-up 1/2 in. cement backer behind 30 in. range + 3 in. overlap right
    right_cab_w=18.0,
    right_scribe_w=0.25,
    right_side_w=18.25,
    counter_h=36.0,
    counter_d=25.5,
    # Case A (Proposal of Record — NOT LOCKED):
    riser_bot=36.0,
    riser_top_a=43.75,
    riser_h_a=7.75,
    riser_thk=0.75,          # 2 cm nominal
    cap_bot_a=43.75,
    cap_top_a=45.0,
    cap_thk=1.25,            # 3 cm nominal
    cap_proj=3.5,            # total projection from backer face
    cap_lip=2.75,            # clear usable lip in front of 3/4 in. riser
    cleat_aff_a=43.75,
    cleat_thk=0.25,
    cleat_tongue=2.5,
    cleats_layout1=[13.0, 33.125, 55.0],
    cleats_layout2=[4.5, 14.5, 52.0, 62.0],
    block_bot_a=40.25,       # Case A standard bays: 40-1/4 in. AFF
    block_bot_w1_a=41.0,     # Case A left outlet bay: 41 in. AFF to clear 39-1/2 in. horizontal box
    block_ctr_a=43.0,
    block_top_a=45.75,
    block_h=5.5,             # 2x6 actual width
    block_thk=1.5,           # 2x6 flat thickness
    stud_d=3.5,
    rear_cavity_d=2.0,
    backer_nom=0.5,
    backer_act=0.4375,       # ~7/16 in. trade fraction for 0.42 in. HardieBacker 500
    w1_x=9.0,
    w1_aff_a=39.5,           # Case A proposed outlet center
    plate_w=4.6875,          # Lutron Claro CW-1-BI real horizontal width: 4-11/16 in.
    plate_h=2.9375,          # Lutron Claro CW-1-BI real horizontal height: 2-15/16 in.
    plate_half_h=1.5,        # ~1-1/2 in. (1-15/32 in.) above box center
    w2n_from_studs=5.75,
    w2n_min_studs=5.5,
    w2n_max_studs=6.5,
    w2n_min_stone=4.125,
    w2n_max_stone=5.125,
    w2n_aim_stone=4.375,
    w2n_block_top_a=38.375,
    corner_post_max=4.5,
    w2n_reach_aim=22.625,
    w2n_reach_max=23.5,
    rg_x0=50.0,
    rg_x1=64.0,
    rg_y0=12.0,
    rg_y1=20.0,
    antitip_from_right=22.25,
    antitip_x=25.75,
    hood_cl=33.125,
    hood_w=29.875,
    hood_d=19.4375,
    hood_canopy_h=10.75,
    hood_bot_min=66.0,
    hood_bot_max=72.0,
    hood_bot_draw=67.5,
    hood_brkt_above=9.5625,
    shroud_w=8.625,
    shroud_d=7.5,
    hd_box_x=33.125,
    hd_box_y0=83.0,
    hd_box_y1=86.0,
    hood_blk_lo=(68.0, 86.0),
    hood_blk_hi=(104.0, 121.5),
    tile_h_a=72.5,           # Case A continuous: 45 to 117-1/2 in. AFF
    tile_w_nom=8.0,
    tile_h_nom=2.5,
    tile_joint=0.0625,
    tile_pitch=2.5625,       # 2-9/16 in. per course
    tile_full_courses_a=28,  # 28 * 2-9/16 = 71-3/4 in.
    tile_top_cut_a=0.75,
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


def IN(x: float) -> str:
    return f'{fr(x)}{NB}in.'


def sub(x: float) -> str:
    return IN(x + T_BUILDUP)


def RNG(a: float, b: float) -> str:
    return f'{IN(a)} to {IN(b)}'


def ml(*items: str) -> str:
    return '<ul class="m">' + ''.join(f'<li>{t}</li>' for t in items) + '</ul>'


class Svg:
    """Programmatic SVG builder with equal X/Y scale helpers and collision-free labels."""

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
            f'<pattern id="{p}-blk" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="7" height="7" fill="#f3e6cf"/>'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{C["woodstroke"]}" stroke-width="1.4"/></pattern>'
            f'<pattern id="{p}-cut" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="6" height="6" fill="#dcded9"/>'
            f'<line x1="0" y1="0" x2="0" y2="6" stroke="{C["fg"]}" stroke-width="1.1"/></pattern>'
            f'<pattern id="{p}-hold" width="9" height="9" patternUnits="userSpaceOnUse">'
            f'<rect width="9" height="9" fill="{C["crimsonsoft"]}"/>'
            f'<path d="M0 0L9 9M9 0L0 9" stroke="{C["crimson"]}" stroke-width="0.85" opacity="0.65"/></pattern>'
            f'<pattern id="{p}-tile" width="24" height="8" patternUnits="userSpaceOnUse">'
            f'<rect width="24" height="8" fill="{C["tilefill"]}"/>'
            f'<path d="M0 0H24M0 4H24M12 0V4M0 4V8" stroke="#d5cfc3" stroke-width="0.7" fill="none"/></pattern>'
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

    def text(self, x: float, y: float, s: str, size: float = 11.5, fill: str = C['fg'],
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

    def hdim(self, x1: float, x2: float, y: float, label: str, size: float = 11.5,
             color: str = C['fg'], below: bool = False, weight: int | None = 700) -> None:
        t = 4.0
        self.line(x1, y, x2, y, stroke=color, sw=1.0)
        for x in (x1, x2):
            self.line(x - t * 0.7, y + t, x + t * 0.7, y - t, stroke=color, sw=1.2)
            self.line(x, y - t - 1, x, y + t + 1, stroke=color, sw=0.7)
        if label:
            yy = y + size + 4 if below else y - 5
            self.text((x1 + x2) / 2, yy, label, size=size, fill=color, anchor='middle', weight=weight, halo=True)

    def vdim(self, x: float, y1: float, y2: float, label: str, size: float = 11.5,
             color: str = C['fg'], side: str = 'right', weight: int | None = 700) -> None:
        t = 4.0
        self.line(x, y1, x, y2, stroke=color, sw=1.0)
        for y in (y1, y2):
            self.line(x - t, y + t * 0.7, x + t, y - t * 0.7, stroke=color, sw=1.2)
            self.line(x - t - 1, y, x + t + 1, y, stroke=color, sw=0.7)
        if label:
            if side == 'right':
                self.text(x + 7, (y1 + y2) / 2 + 4.2, label, size=size, fill=color, anchor='start', weight=weight, halo=True)
            else:
                self.text(x - 7, (y1 + y2) / 2 + 4.2, label, size=size, fill=color, anchor='end', weight=weight, halo=True)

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
    'KW_RNG': {'from': (-4.973, 0.259), 'to': (-4.960, 1.942), 'facing': 'W'},
}


def mini_key(sid: str, face_key: str | None = 'KW_RNG') -> str:
    k, x0, y0 = 7.2, -5.85, -2.35
    w, h = 118.0, 58.0
    PX = lambda x: 3 + (x - x0) * k
    PY = lambda y: 3 + (y - y0) * k
    pts = lambda poly: ' '.join(f'{PX(a):.1f},{PY(b):.1f}' for a, b in poly)
    mk_id = 'mk-' + re.sub(r'[^a-z0-9]+', '-', sid.lower()).strip('-')
    kit_poly = [(-4.973, 0.259), (-2.039, 0.259), (-2.029, 3.460), (-5.763, 3.466), (-5.760, 1.948), (-4.960, 1.942)]
    o = [
        f'<svg id="{mk_id}" xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {w:.0f} {h:.0f}" style="width:{w:.0f}px;height:{h:.0f}px;display:block;font-family:{FONT};">',
        f'<polygon points="{pts(UNIT["floor_union"])}" fill="#f1f2ef" stroke="#6b7478" stroke-width="0.7"/>',
        f'<polygon points="{pts(kit_poly)}" fill="#cfe2ea" stroke="#1f5f7a" stroke-width="0.8"/>',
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
        f'<text x="{nx}" y="13" font-size="12.0" font-weight="700" text-anchor="middle" fill="#1d2326">N</text></svg>'
    )
    return ''.join(o)


def title_block(sid: str, title: str, sub_txt: str, hold: str, scale_note: str,
                pg: int, total_pg: int, face_key: str | None = 'KW_RNG') -> str:
    return (
        '<div class="tb">'
        f'<div class="tb-cell tb-key">{mini_key(sid, face_key)}</div>'
        '<div class="tb-cell tb-main">'
        f'<div class="tb-proj small">{esc(ADDRESS)} · Kitchen West Range Wall</div>'
        f'<div class="tb-title">{esc(title)}</div>'
        f'<div class="tb-sub small">{esc(sub_txt)}</div>'
        '</div>'
        '<div class="tb-cell tb-status">'
        '<div class="tb-st small">Configuration Draft · EN · OPEN</div>'
        f'<div class="small">Off subfloor: add about {IN(T_BUILDUP)}</div>'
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
# SVG FIGURES (100% EQUAL HORIZONTAL & VERTICAL SCALE)
# -----------------------------------------------------------------------------

def _draw_elev_common(g: Svg, ox: float, oy: float, s: float, continuous: bool) -> None:
    """Shared equal-scale West Range Wall drawing helper for Layout 1 (continuous) vs. Layout 2 (two side pieces)."""
    L, H = D['wall_w'], D['ceiling_h']
    X = lambda x: ox + x * s
    Y = lambda y: oy + (H - y) * s

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.5)
    # Tile field starts at 45 in. over stone ledge, or runs down behind range (36 in.) in Layout 2!
    if continuous:
        g.rect(X(0), Y(H), L * s, (H - D['cap_top_a']) * s, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.0)
    else:
        g.rect(X(0), Y(H), L * s, (H - D['counter_h']) * s, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.0)

    hcl = D['hood_cl']
    sh_w = D['shroud_w']
    hb = D['hood_bot_draw']
    g.rect(X(hcl - sh_w / 2), Y(H), sh_w * s, (H - (hb + D['hood_canopy_h'])) * s,
           fill='#e3e7e9', stroke=C['fg'], sw=1.4)
    g.rect(X(hcl - sh_w / 2), Y(H), sh_w * s, 10.0 * s,
           fill=C['opensoft'], stroke=C['open'], sw=1.3, dash='4 2')
    g.poly([
        (X(hcl - D['hood_w'] / 2), Y(hb)),
        (X(hcl + D['hood_w'] / 2), Y(hb)),
        (X(hcl + D['hood_w'] / 2), Y(hb + 3.25)),
        (X(hcl + sh_w / 2), Y(hb + D['hood_canopy_h'])),
        (X(hcl - sh_w / 2), Y(hb + D['hood_canopy_h'])),
        (X(hcl - D['hood_w'] / 2), Y(hb + 3.25)),
    ], fill='#d5dce0', stroke=C['fg'], sw=1.5)
    g.text(X(hcl), Y(70.8), '30 in. hood', size=11.5, weight=700, anchor='middle', halo=True)
    g.rect(X(hcl - 1.0), Y(86.0), 2.0 * s, 3.0 * s, fill='#ffffff', stroke=C['crimson'], sw=1.2, dash='3 2')

    c_left_end = hcl - sh_w / 2 - D['shroud_gap_each']
    c_right_start = hcl + sh_w / 2 + D['shroud_gap_each']
    g.rect(X(0), Y(H), c_left_end * s, D['crown_h'] * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.rect(X(c_right_start), Y(H), (L - c_right_start) * s, D['crown_h'] * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.line(X(c_left_end - 1.5), Y(H), X(c_left_end - 1.5), Y(D['crown_bot']), stroke=C['crown'], sw=1.1)
    g.line(X(c_right_start + 1.5), Y(H), X(c_right_start + 1.5), Y(D['crown_bot']), stroke=C['crown'], sw=1.1)

    g.line(X(0), Y(D['crown_bot']), X(0), Y(D['cap_top_a']), stroke=C['open'], sw=3.0)

    if continuous:
        g.rect(X(0), Y(D['riser_top_a']), L * s, D['riser_h_a'] * s, fill=C['stonefill'], stroke=C['open'], sw=1.6, dash='5 2')
        g.rect(X(0), Y(D['cap_top_a']), L * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['open'], sw=1.8)
        g.text(X(39.5), Y(39.3), 'Continuous stone (PROPOSED)', size=11.5, weight=700, fill=C['open'], anchor='middle', halo=True)
    else:
        # Two flanking side pieces only: 0..18 in. and 48..66.25 in.; Cloe tile runs down to 1 in. island trim behind range
        for x_s, w_s in ((0.0, 18.0), (48.0, 18.25)):
            g.rect(X(x_s), Y(D['riser_top_a']), w_s * s, D['riser_h_a'] * s, fill=C['stonefill'], stroke=C['open'], sw=1.6, dash='5 2')
            g.rect(X(x_s), Y(D['cap_top_a']), w_s * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['open'], sw=1.8)
        g.text(X(33.0), Y(40.8), 'Cloe tile to 1 in. trim', size=11.5, weight=700, fill=C['primary'], anchor='middle', halo=True)

    # Single left counter outlet in left stone riser (PROPOSED 39-1/2 in. Case A)
    g.rect(X(D['w1_x'] - D['plate_w'] / 2), Y(D['w1_aff_a'] + D['plate_h'] / 2),
           D['plate_w'] * s, D['plate_h'] * s, fill='#f7f3e8', stroke=C['open'], sw=1.7, rx=2)

    # Base cabinets & 30 in. Viking gas range with LOCKED low 1 in. island trim (no backguard)
    g.rect(X(0), Y(34.75), 18.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.3)
    g.rect(X(0), Y(36.0), 18.0 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.3)
    g.rect(X(18.0), Y(36.375), 30.0 * s, 36.375 * s, fill='#dfe4e6', stroke=C['fg'], sw=1.5)
    g.rect(X(18.0), Y(37.375), 30.0 * s, 1.0 * s, fill='#bac2c6', stroke=C['fg'], sw=1.2)
    g.rect(X(48.0), Y(34.75), 18.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.3)
    g.rect(X(66.0), Y(34.75), 0.25 * s, 34.75 * s, fill='#ffffff', stroke=C['cab'], sw=0.9)
    g.rect(X(48.0), Y(36.0), 18.25 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.3)
    g.rect(X(56.0 - 1.375), Y(16.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.2, dash='3 2')

    g.text(X(9.0), Y(19.0), '18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(33.0), Y(19.0), '30 in. gas range', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(57.0), Y(22.0), '18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(57.0), Y(8.0), 'Range GFCI', size=11.5, fill=C['primary'], anchor='middle', halo=True)

    g.hdim(X(0), X(18.0), Y(0) + 20, IN(18), size=11.5)
    g.hdim(X(18.0), X(48.0), Y(0) + 20, IN(30), size=11.5)
    g.hdim(X(48.0), X(66.25), Y(0) + 20, IN(18.25), size=11.5)


def svg_both_ledge_layouts() -> str:
    """Sheet 2: Full-width comparison of Layout 1 (Continuous Ledge) vs. Layout 2 (Two Side Ledges) at equal scale s = 3.24 px/in."""
    w, h = 1004.0, 512.0
    g = Svg(w, h, 'svg-s2-layouts', 'Comparison of Layout 1 continuous 66-1/4 in. stone ledge vs. Layout 2 two flanking side ledges at equal scale')
    s = 3.24
    L, H = D['wall_w'], D['ceiling_h']

    # Left drawing: Layout 1 (Continuous)
    ox1, oy = 116.0, 44.0
    g.text(ox1 + L * s / 2, 18, 'Layout 1 (PROPOSED): Continuous 66-1/4 in. Ledge', size=12.5, weight=700, fill=C['open'], anchor='middle')
    g.text(ox1 + L * s / 2, 34, 'Facing west · South step 0 in. left, North 66-1/4 in. right', size=11.5, fill=C['muted'], anchor='middle')
    _draw_elev_common(g, ox1, oy, s, continuous=True)

    Y = lambda y: oy + (H - y) * s
    # Left height callouts on Layout 1
    g.line(ox1 - 8, Y(121.5), ox1, Y(121.5), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 11, Y(121.5) + 4, f'Ceiling {IN(121.5)}', size=11.5, weight=700, anchor='end')
    g.line(ox1 - 8, Y(117.5), ox1, Y(117.5), stroke=C['crown'], sw=1.0)
    g.text(ox1 - 11, Y(117.5) + 8, f'Crown {IN(117.5)}', size=11.5, fill=C['crown'], anchor='end')
    g.line(ox1 - 8, Y(67.5), ox1, Y(67.5), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 11, Y(67.5) + 4, f'Hood {RNG(66, 72)}', size=11.5, anchor='end')
    g.line(ox1 - 8, Y(45.0), ox1, Y(45.0), stroke=C['open'], sw=1.1)
    g.text(ox1 - 11, Y(45.0) - 2, f'Case A {IN(45)}', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.line(ox1 - 8, Y(39.5), ox1 + 6, Y(39.5), stroke=C['open'], sw=1.0)
    g.text(ox1 - 11, Y(39.5) + 4, f'Case A {IN(39.5)}', size=11.5, fill=C['open'], anchor='end')
    g.line(ox1 - 8, Y(36.0), ox1, Y(36.0), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 11, Y(36.0) + 10, f'Counter {IN(36)}', size=11.5, weight=700, anchor='end')

    g.text(ox1 + L * s / 2, Y(98.0), 'Cloe Creme 2-1/2 by 8 tile', size=11.5, weight=700, fill=C['stone'], anchor='middle', halo=True)
    g.hdim(ox1, ox1 + L * s, Y(0) + 44, f'{IN(66.25)} continuous ledge & blocking', size=11.5, color=C['open'])

    g.line(486, 12, 486, 498, stroke=C['border'], sw=1.2)

    # Right drawing: Layout 2 (Two Side Pieces)
    ox2 = 540.0
    g.text(ox2 + L * s / 2, 18, 'Layout 2 (PROPOSED): Two Flanking Side Ledges Only', size=12.5, weight=700, fill=C['primary'], anchor='middle')
    g.text(ox2 + L * s / 2, 34, '18 in. left + 18-1/4 in. right · stops at 30 in. range edges', size=11.5, fill=C['muted'], anchor='middle')
    _draw_elev_common(g, ox2, oy, s, continuous=False)

    xr2 = ox2 + L * s + 8
    g.line(ox2 + L * s, Y(111.5), xr2, Y(111.5), stroke=C['crown'], sw=1.0)
    g.text(xr2 + 4, Y(111.5) + 4, f'Crown {IN(28.3125)} ea.', size=11.5, weight=700, fill=C['crown'])
    g.line(ox2 + L * s, Y(84.5), xr2, Y(84.5), stroke=C['crimson'], sw=1.0)
    g.text(xr2 + 4, Y(84.5) + 4, f'Hood box {RNG(83, 86)}', size=11.5, fill=C['crimson'])
    g.line(ox2 + L * s, Y(37.375), xr2, Y(37.375), stroke=C['lock'], sw=1.1)
    g.text(xr2 + 4, Y(37.375) - 6, f'1 in. trim {IN(37.375)}', size=11.5, weight=700, fill=C['lock'])
    g.text(xr2 + 4, Y(37.375) + 8, '(LOCKED low trim)', size=11.5, fill=C['lock'])
    g.line(ox2 + L * s, Y(28.0), xr2, Y(28.0), stroke=C['fg'], sw=1.0)
    g.text(xr2 + 4, Y(28.0) + 4, f'Counter {IN(36)}', size=11.5, weight=700)

    g.hdim(ox2, ox2 + 18.0 * s, Y(0) + 44, 'Left ledge', size=11.5, color=C['primary'])
    g.hdim(ox2 + 48.0 * s, ox2 + 66.25 * s, Y(0) + 44, 'Right ledge', size=11.5, color=C['primary'])

    # Equal-scale 5 ft bar placed cleanly below Layout 1 with generous vertical clearance
    bar_x, bar_y = 116.0, 505.0
    ft5_px = 60.0 * s
    g.rect(bar_x, bar_y - 5, ft5_px, 5, fill=C['fg'])
    for ft in range(1, 5):
        g.line(bar_x + ft * 12 * s, bar_y - 5, bar_x + ft * 12 * s, bar_y, stroke='#ffffff', sw=1.2)
    g.text(bar_x + ft5_px + 8, bar_y - 1, '5 ft scale bar (equal X and Y)', size=11.5, fill=C['muted'])
    return g.render()


def svg_height_cases_and_framing() -> str:
    """Sheet 3: Draws THE RULE — Case A (39-1/2 in. proposal) vs. Case B (existing box turned horizontal + raised blocking),
    plus open-wall framing comparison for Layout 1 (3 cleats, full blocking) vs. Layout 2 (4 cleats, side blocking only)."""
    w, h = 558.0, 684.0
    g = Svg(w, h, 'svg-s3-cases', 'Height rule Case A vs. Case B and open-wall framing comparison at equal scale')

    # --- TOP HALF: CASE A vs. CASE B SIDE-BY-SIDE AT EQUAL SCALE (s = 13.0 px/in) ---
    g.text(14, 18, '1. Height Rule: Horizontal Box Tucked Under Ledge (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 34, 'Ledge sits just above cover plate; 2x6 blocking sits about 2 in. above box',
           size=11.5, fill=C['muted'])

    s = 13.0
    z_hi, z_lo = 52.5, 35.0
    oy = 54.0
    Y = lambda z: oy + (z_hi - z) * s

    # Case A column (left, x = 58..248)
    ax0 = 76.0
    g.text(ax0 + 52, 50, 'Case A: Lowered Box (39-1/2 in.)', size=11.5, weight=700, fill=C['open'], anchor='middle')
    g.rect(ax0, Y(52.0), 104, (52.0 - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    # 2x6 blocking 41.0 to 45.75 in. in outlet bay (40.25 dashed for other bays)
    g.rect(ax0 + 6, Y(45.75), 92, (45.75 - 41.0) * s, fill=f'url(#{g.fid}-blk)', stroke=C['open'], sw=1.4, dash='4 2')
    # Cap ledge 43.75 to 45.0 + steel cleat at 43.75
    g.rect(ax0, Y(45.0), 104, 1.25 * s, fill=C['capfill'], stroke=C['fg'], sw=1.6)
    g.line(ax0, Y(43.75), ax0 + 104, Y(43.75), stroke=C['steel'], sw=2.2)
    # Horizontal plate centered at 39.5 in. (4-11/16 x 2-15/16)
    g.rect(ax0 + 52 - (D['plate_w'] * s) / 2, Y(39.5 + D['plate_h'] / 2),
           D['plate_w'] * s, D['plate_h'] * s, fill='#f7f3e8', stroke=C['open'], sw=1.8, rx=2)
    g.rect(ax0, Y(36.0), 104, 1.0 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.3)

    for z_v, lbl in ((45.75, '45-3/4 in. blk'), (43.75, '43-3/4 in. cleat'), (41.0, '41 in. blk bot.'), (39.5, '39-1/2 in. box'), (36.0, '36 in. counter')):
        g.line(ax0 - 5, Y(z_v), ax0, Y(z_v), stroke=C['fg'], sw=0.9)
    g.text(ax0 + 108, Y(45.75) + 3, '45-3/4 in. top', size=11.5, fill=C['woodstroke'])
    g.text(ax0 + 108, Y(43.75) + 4, '43-3/4 in. cap bot.', size=11.5, weight=700)
    g.text(ax0 + 108, Y(41.0) + 5, '41 in. plate/blk', size=11.5, fill=C['open'])
    g.text(ax0 + 108, Y(39.5) + 6, '39-1/2 in. center', size=11.5, weight=700, fill=C['open'])
    g.text(ax0 + 108, Y(36.0) + 4, '36 in. counter', size=11.5)

    g.line(282, 42, 282, 286, stroke=C['border'], sw=1.1)

    # Case B column (right, x = 300..544) — drawn around representative H (e.g. 44 in. example, labelled as H!)
    bx0 = 300.0
    H_ex = 44.0
    g.text(bx0 + 52, 50, 'Case B: Existing Box Turned Horiz.', size=11.5, weight=700, fill=C['primary'], anchor='middle')
    g.rect(bx0, Y(52.0), 104, (52.0 - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
    # 2x6 blocking from H + 2 in. (46.0) to H + 7-1/2 in. (51.5)
    g.rect(bx0 + 6, Y(H_ex + 7.5), 92, 5.5 * s, fill=f'url(#{g.fid}-blk)', stroke=C['primary'], sw=1.4, dash='4 2')
    # Tucked cap ledge: underside H + 2 in. (46.0) to H + 3-1/4 in. (47.25)
    g.rect(bx0, Y(H_ex + 3.25), 104, 1.25 * s, fill=C['capfill'], stroke=C['primary'], sw=1.6)
    g.line(bx0, Y(H_ex + 2.0), bx0 + 104, Y(H_ex + 2.0), stroke=C['steel'], sw=2.2)
    # Horizontal plate centered at H_ex
    g.rect(bx0 + 52 - (D['plate_w'] * s) / 2, Y(H_ex + D['plate_h'] / 2),
           D['plate_w'] * s, D['plate_h'] * s, fill='#f7f3e8', stroke=C['primary'], sw=1.8, rx=2)
    g.rect(bx0, Y(36.0), 104, 1.0 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.3)

    g.text(bx0 + 108, Y(H_ex + 7.5) + 4, 'Block top (+7-1/2 in.)', size=11.5, fill=C['woodstroke'])
    g.text(bx0 + 108, Y(H_ex + 3.25) + 3, 'Cap top (+3-1/4 in.)', size=11.5, fill=C['primary'])
    g.text(bx0 + 108, Y(H_ex + 2.0) + 5, 'Block & cleat (+2 in.)', size=11.5, weight=700, fill=C['primary'])
    g.text(bx0 + 108, Y(H_ex + 0.4) + 5, 'Plate top (+1-1/2 in.)', size=11.5, fill=C['muted'])
    g.text(bx0 + 108, Y(H_ex - 1.2) + 5, 'Taped box center', size=11.5, weight=700, fill=C['crimson'])
    g.text(bx0 + 108, Y(36.0) + 4, '36 in. counter', size=11.5)

    # --- BOTTOM HALF: OPEN-STUD WEST WALL FRAMING & ROUGH-IN (s2 = 2.65 px/in, equal X and Y scale) ---
    g.line(14, 296, 544, 296, stroke=C['border'], sw=1.2)
    g.text(14, 316, '2. Open-Stud West Wall Framing & Cleat Map Before Backer (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])

    s2 = 2.6
    L, H = D['wall_w'], D['ceiling_h']
    ox2, oy2 = 178.0, 326.0
    X2 = lambda x: ox2 + x * s2
    Y2 = lambda y: oy2 + (H - y) * s2

    g.rect(X2(0), Y2(H), L * s2, H * s2, fill='#fcfaf5', stroke=C['fg'], sw=1.4)
    for sx in (0.75, 16.0, 27.5, 38.75, 50.5, 65.5):
        g.rect(X2(sx - 0.75), Y2(H - 1.5), 1.5 * s2, (H - 3.0) * s2, fill=C['wood'], stroke='#cbb799', sw=0.8)

    # Crown blocking + hood 2x6 blocking + hood box + 6 in. ceiling duct hole
    g.rect(X2(24.0), Y2(H + 1.5), 18.0 * s2, 1.5 * s2, fill=f'url(#{g.fid}-blk)', stroke=C['crown'], sw=1.3)
    for y0, y1 in (D['hood_blk_lo'], D['hood_blk_hi']):
        g.rect(X2(16.75), Y2(y1), 10.0 * s2, (y1 - y0) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.2)
        g.rect(X2(39.5), Y2(y1), 10.25 * s2, (y1 - y0) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.2)
    g.circle(X2(D['hood_cl']), Y2(114.0), 3.0 * s2, fill='#eef3f5', stroke=C['primary'], sw=1.3)
    g.rect(X2(D['hd_box_x'] - 1.0), Y2(86.0), 2.0 * s2, 3.0 * s2, fill='#ffffff', stroke=C['crimson'], sw=1.4)

    # Side ledge 2x6 blocking (0..18 and 48..66.25 — needed in BOTH Layout 1 & Layout 2)
    g.rect(X2(1.5), Y2(45.75), 16.5 * s2, (45.75 - 41.0) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['primary'], sw=1.5)
    g.rect(X2(48.0), Y2(45.75), 16.75 * s2, (45.75 - 40.25) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['primary'], sw=1.5)
    # Center range-bay 2x6 blocking (18..48 — dashed orange: ONLY installed if Layout 1 continuous is chosen!)
    g.rect(X2(18.0), Y2(45.75), 30.0 * s2, (45.75 - 40.25) * s2, fill=C['opensoft'], stroke=C['open'], sw=1.6, dash='4 2')

    # Cleat markers + cables + 1 in. EMT + range outlet + gas + anti-tip
    for cx in D['cleats_layout1']:
        g.circle(X2(cx), Y2(43.75), 3.0, fill=C['steel'])
    # Orthogonal cables routed so NO cable crosses the 2x6 ledge blocking band:
    # YELLOW 12/2 drops in leftmost step corner margin clear of blocking, enters left side of horizontal box,
    # and runs level BELOW the 2x6 blocking band round the NW corner to the North-wall outlet!
    g.poly([(X2(0.6), Y2(120.0)), (X2(0.6), Y2(39.5)), (X2(7.0), Y2(39.5))],
           stroke=C['yellowwire'], sw=1.9, dash='4 2', close=False)
    g.poly([(X2(11.0), Y2(39.5)), (X2(66.25), Y2(39.5))],
           stroke=C['yellowwire'], sw=1.9, dash='4 2', close=False)
    # WHITE 14/2 drops at NW corner stud margin outside cleat zone into right-cabinet range box
    g.poly([(X2(64.8), Y2(120.0)), (X2(64.8), Y2(16.0)), (X2(57.4), Y2(16.0))],
           stroke=C['primary'], sw=1.8, dash='3 2', close=False)
    g.line(X2(43.5), Y2(120.0), X2(43.5), Y2(12.0), stroke='#4a5559', sw=2.3)
    g.rect(X2(43.5 - 2.3), Y2(12.0 + 2.3), 4.6 * s2, 4.6 * s2, fill='#e4e8ea', stroke='#2c3539', sw=1.4)
    g.rect(X2(9.0 - 2.0), Y2(39.5 + 1.125), 4.0 * s2, 2.25 * s2, fill='#ffffff', stroke=C['open'], sw=1.7)
    g.rect(X2(56.0 - 1.375), Y2(16.0 + 2.25), 2.75 * s2, 4.5 * s2, fill='#ffffff', stroke=C['primary'], sw=1.5)
    g.circle(X2(12.0), Y2(11.0), 3.8, fill=C['opensoft'], stroke=C['open'], sw=1.4)
    g.rect(X2(D['antitip_x'] - 2.0), Y2(4.0), 4.0 * s2, 4.0 * s2, fill='none', stroke=C['crimson'], sw=1.3, dash='3 2')

    lx = ox2 - 8
    g.text(lx, Y2(113.0), '2x4 crown & hood 2x6', size=11.5, weight=700, anchor='end')
    g.text(lx, Y2(106.5), '68 to 86 & 104 to 121-1/2', size=11.5, fill=C['muted'], anchor='end')
    g.text(lx, Y2(55.0), 'Side 2x6 blocks:', size=11.5, weight=700, fill=C['primary'], anchor='end')
    g.text(lx, Y2(48.5), 'both layouts (OPEN ht)', size=11.5, fill=C['primary'], anchor='end')
    g.text(lx, Y2(38.0), 'Left horiz. box (9 in.)', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.text(lx, Y2(15.0), 'Left gas + 25-3/4 anti-tip', size=11.5, fill=C['crimson'], anchor='end')

    rx = X2(L) + 8
    g.text(rx, Y2(113.0), '8 to 10 in. duct bay', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y2(85.0), 'Hood box 83 to 86 in.', size=11.5, weight=700, fill=C['crimson'])
    g.text(rx, Y2(55.0), 'Center 18 to 48 in. block:', size=11.5, weight=700, fill=C['open'])
    g.text(rx, Y2(48.5), 'Layout 1 ONLY (omit L2)', size=11.5, fill=C['open'])
    g.text(rx, Y2(38.0), 'YELLOW 12/2 to North', size=11.5, weight=700, fill='#8a6500')
    g.text(rx, Y2(21.0), 'Range GFCI 12 to 20 in.', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y2(8.0), 'Empty 1 in. EMT + box', size=11.5, weight=700)

    g.hdim(X2(0), X2(L), Y2(0) + 18, f'{IN(66.25)} open-stud wall', size=11.5)
    g.text(X2(L / 2), Y2(0) + 35, 'Ledge blocking height NOT final until Case A or Case B is chosen',
           size=11.5, fill=C['open'], weight=700, anchor='middle')
    return g.render()


def svg_nw_corner_sheet() -> str:
    """Sheet 4: Dedicated large equal-scale NW corner plan slice (s = 11 px/in) + North corner framing elevation (s = 11 px/in)."""
    w, h = 532.0, 684.0
    g = Svg(w, h, 'svg-s4-nwcorner', 'NW corner plan slice and North wall framing elevation for relocated counter outlet')

    s = 11.0
    ox, oy = 84.0, 108.0
    g.text(14, 20, '1. Top-Down Plan Slice Above Right Counter (Equal Scale)', size=12.0, weight=700, fill=C['lock'])
    g.text(14, 36, 'Shows bare West stud datum, stone build-out, and 22-5/8 in. counter reach', size=11.5, fill=C['muted'])

    g.rect(ox - 3.5 * s, oy - 3.5 * s, 3.5 * s, 22.5 * s, fill=f'url(#{g.fid}-cut)', stroke=C['fg'], sw=1.1)
    g.rect(ox, oy + 0.5 * s, 0.5 * s, 18.5 * s, fill='#d5d8d6', stroke=C['fg'], sw=1.0)
    stone_x = ox + 1.375 * s
    g.rect(ox + 0.5 * s, oy + 0.5 * s, 0.875 * s, 18.5 * s, fill=C['stonefill'], stroke=C['stone'], sw=1.4)
    g.line(ox + 4.0 * s, oy + 0.5 * s, ox + 4.0 * s, oy + 19.0 * s, stroke=C['stone'], sw=1.2, dash='5 3')

    g.rect(ox, oy - 3.5 * s, 3.5 * s, 3.5 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.4)
    g.rect(ox + 3.5 * s, oy - 1.5 * s, 10.5 * s, 1.5 * s, fill=f'url(#{g.fid}-blk)', stroke=C['lock'], sw=1.5)
    g.rect(ox + 14.0 * s, oy - 3.5 * s, 1.5 * s, 3.5 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.3)
    g.rect(ox + 0.5 * s, oy, 27.5 * s, 0.5 * s, fill='#eceee9', stroke=C['fg'], sw=1.2)

    g.rect(stone_x, oy + 0.5 * s, (25.5 - 1.375) * s, 18.25 * s, fill='#faf9f5', stroke=C['cab'], sw=1.4)
    g.rect(stone_x, oy + 18.75 * s, 25.0 * s, 2.2 * s, fill='#dfe4e6', stroke=C['fg'], sw=1.3)
    g.text(ox + 14.0 * s, oy + 20.2 * s, 'Gas range edge (18-1/4 in. south of corner)', size=11.5, weight=700, anchor='middle')

    bx = ox + D['w2n_from_studs'] * s
    g.rect(bx - 2.0 * s, oy - 2.0 * s, 4.0 * s, 2.0 * s, fill='#ffffff', stroke=C['lock'], sw=1.8)
    g.rect(bx - 2.34 * s, oy + 0.5 * s, 4.68 * s, 0.35 * s, fill='#f7f3e8', stroke=C['lock'], sw=2.0)

    g.poly([(ox - 2.0 * s, oy + 17.5 * s), (ox - 2.0 * s, oy - 2.4 * s), (bx, oy - 2.4 * s), (bx, oy - 2.0 * s)],
           stroke=C['yellowwire'], sw=2.2, dash='5 2', close=False)

    g.line(ox + 1.75 * s, oy - 3.5 * s, ox + 1.0 * s, 54, stroke=C['woodstroke'], sw=1.0)
    g.text(ox - 2.5 * s, 51, 'Corner post (4-1/2 in. max)', size=11.5, weight=700, fill=C['woodstroke'])

    g.line(ox + 9.5 * s, oy - 1.5 * s, ox + 12.0 * s, 54, stroke=C['lock'], sw=1.0)
    g.text(ox + 12.3 * s, 51, 'New 2x horizontal block', size=11.5, weight=700, fill=C['lock'])

    g.hdim(ox, bx, oy + 4.0 * s, '', size=11.5, color=C['lock'])
    g.text(bx + 10, oy + 4.3 * s, f'From bare West studs: {IN(5.75)}', size=11.5, weight=700, fill=C['lock'], halo=True)

    g.hdim(stone_x, bx, oy + 7.2 * s, '', size=11.5, color=C['stone'])
    g.text(bx + 10, oy + 7.5 * s, f'From stone face: {IN(4.375)}', size=11.5, weight=700, fill=C['stone'], halo=True)

    g.hdim(ox, ox + 25.5 * s, oy + 11.2 * s, f'Counter depth from bare studs: {IN(25.5)}', size=11.5, color=C['primary'])
    g.vdim(ox + 26.2 * s, oy + 0.5 * s, oy + 18.75 * s, IN(18.25), size=11.5, side='right')

    g.line(14, 366, 518, 366, stroke=C['border'], sw=1.2)
    g.text(14, 388, '2. Facing-North Open-Stud Corner View (Case A 39-1/2 in. Shown, Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])

    s2 = 11.0
    nx0 = 66.0
    z_top = 47.0
    ny0 = 414.0
    NX = lambda x: nx0 + x * s2
    NY = lambda z: ny0 + (z_top - z) * s2

    g.rect(NX(0), NY(47.0), 3.5 * s2, (47.0 - 33.0) * s2, fill=C['wood'], stroke=C['woodstroke'], sw=1.3)
    g.rect(NX(14.0), NY(47.0), 1.5 * s2, (47.0 - 33.0) * s2, fill=C['wood'], stroke=C['woodstroke'], sw=1.3)
    g.rect(NX(3.5), NY(38.375), 10.5 * s2, 1.5 * s2, fill=f'url(#{g.fid}-blk)', stroke=C['lock'], sw=1.6)

    g.rect(NX(0), NY(43.75), 1.375 * s2, 7.75 * s2, fill=C['stonefill'], stroke=C['open'], sw=1.3, dash='4 2')
    g.rect(NX(0), NY(45.0), 4.0 * s2, 1.25 * s2, fill=C['capfill'], stroke=C['open'], sw=1.6)
    g.rect(NX(0), NY(36.0), 17.0 * s2, 1.25 * s2, fill='#dcd6ca', stroke=C['fg'], sw=1.4)

    g.rect(NX(5.75 - 2.34), NY(39.5 + 1.47), 4.68 * s2, 2.94 * s2,
           fill='none', stroke=C['open'], sw=1.4, dash='4 2', rx=2)
    g.rect(NX(5.75 - 1.875), NY(39.5 + 1.125), 3.75 * s2, 2.25 * s2,
           fill='#ffffff', stroke=C['lock'], sw=1.9)

    g.hdim(NX(0), NX(5.75), NY(33.0) + 20, IN(5.75), size=11.5, below=True, color=C['lock'])

    rx2 = 270.0
    elev_notes = [
        (f'• Horizontal station: {IN(5.75)} east of', True, C['lock']),
        ('  bare West studs (LOCKED move).', False, C['fg']),
        (f'• Case A height: {IN(39.5)} AFF (PROPOSED;', True, C['open']),
        ('  match West outlet if Case B chosen).', False, C['open']),
        (f'• New 2x block top: {IN(1.125)} below', False, C['fg']),
        ('  chosen box center (38-3/8 in. in Case A).', False, C['muted']),
        ('• Fasten box to new 2x block only —', True, C['crimson']),
        ('  never to the corner post.', False, C['crimson']),
        ('• No stone cutout on right West counter.', False, C['fg']),
    ]
    for idx, (nt, bld, col) in enumerate(elev_notes):
        g.text(rx2, 428 + idx * 22, nt, size=11.5, weight=700 if bld else None, fill=col)
    return g.render()


def svg_riser_ledge_section() -> str:
    """Sheet 5: Equal-scale (s = 22 px/in) vertical cross-section + equal-scale (s = 12 px/in) tucked horizontal outlet detail."""
    w, h = 532.0, 692.0
    g = Svg(w, h, 'svg-s5-section', 'Vertical cross-section through heatproof stone riser, rodded cap ledge and steel L-cleat')

    s = 21.0
    ox = 212.0
    z_hi, z_lo = 46.2, 35.0
    top = 60.0
    X = lambda d: ox + d * s
    Y = lambda z: top + (z_hi - z) * s

    g.text(14, 20, '1. Vertical Section Through Riser, Cap & Cleat (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 36, 'Case A heights shown (PROPOSED); section profile holds at any chosen height', size=11.5, fill=C['open'])

    g.rect(X(-3.5), Y(z_hi), 3.5 * s, (z_hi - z_lo) * s, fill='#f8f3e8', stroke=C['ctx'], sw=1.1)
    g.rect(X(-1.5), Y(D['block_top_a']), 1.5 * s, (D['block_top_a'] - D['block_bot_a']) * s,
           fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.6)
    g.line(X(-1.5), Y(D['block_bot_w1_a']), X(0), Y(D['block_bot_w1_a']), stroke=C['crimson'], sw=1.4, dash='4 2')

    g.circle(X(-2.45), Y(38.2), 0.35 * s, fill='#fff6cc', stroke=C['yellowwire'], sw=1.5)
    g.circle(X(-2.5), Y(42.5), 0.58 * s, fill='#e4e8ea', stroke='#2c3539', sw=1.4)
    g.rect(X(-0.08), Y(37.6), 0.08 * s, 1.4 * s, fill=C['crimson'])

    bkr = 0.5
    g.rect(X(0), Y(z_hi), bkr * s, (z_hi - 45.75) * s, fill='#d8dcd9', stroke=C['fg'], sw=1.2)
    g.rect(X(0.25), Y(45.75), 0.25 * s, (45.75 - 43.75) * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(X(0), Y(43.75), bkr * s, (43.75 - z_lo) * s, fill='#d8dcd9', stroke=C['fg'], sw=1.2)

    g.poly([
        (X(0), Y(45.75)),
        (X(0.25), Y(45.75)),
        (X(0.25), Y(43.75)),
        (X(bkr + D['cleat_tongue']), Y(43.75)),
        (X(bkr + D['cleat_tongue']), Y(43.5)),
        (X(0), Y(43.5)),
    ], fill=C['steel'], stroke='#000000', sw=1.2)

    g.line(X(0.25), Y(44.8), X(-1.25), Y(44.8), stroke=C['crimson'], sw=2.4)
    g.rect(X(bkr), Y(36.0), 4.0 * s, (36.0 - z_lo) * s, fill=C['stonefill'], stroke=C['fg'], sw=1.4)

    g.poly([
        (X(bkr), Y(43.5)),
        (X(bkr + D['riser_thk']), Y(43.5)),
        (X(bkr + D['riser_thk']), Y(36.0)),
        (X(bkr), Y(36.0)),
    ], fill=C['stonefill'], stroke=C['stone'], sw=1.6)

    g.rect(X(bkr), Y(45.0), D['cap_proj'] * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['fg'], sw=1.8)
    g.rect(X(bkr + 1.4), Y(44.15), 1.3 * s, 0.25 * s, fill='#555e63', stroke='#1d2326', sw=0.9)
    g.rect(X(bkr + 0.08), Y(z_hi), 0.35 * s, (z_hi - 45.125) * s, fill=C['tilefill'], stroke=C['stone'], sw=1.3)

    lx = X(-3.5) - 10
    g.line(X(-1.25), Y(44.8), lx + 4, Y(45.5), stroke=C['crimson'], sw=1.0)
    g.text(lx, Y(45.7), '1-1/2 in. screw', size=11.5, weight=700, fill=C['crimson'], anchor='end')
    g.text(lx, Y(44.9), 'stops in block', size=11.5, fill=C['crimson'], anchor='end')

    g.line(X(-2.5), Y(42.5), lx + 4, Y(43.0), stroke='#2c3539', sw=1.0)
    g.text(lx, Y(43.2), '2 in. rear gap:', size=11.5, weight=700, anchor='end')
    g.text(lx, Y(42.4), '1 in. EMT clear', size=11.5, fill=C['muted'], anchor='end')

    g.line(X(-1.5), Y(40.6), lx + 4, Y(40.6), stroke=C['woodstroke'], sw=1.0)
    g.text(lx, Y(40.9), '2x6 flat block', size=11.5, weight=700, fill=C['woodstroke'], anchor='end')
    g.text(lx, Y(40.1), '(no cable across)', size=11.5, fill=C['crimson'], anchor='end')

    g.line(X(-2.45), Y(38.2), lx + 4, Y(38.4), stroke=C['yellowwire'], sw=1.0)
    g.text(lx, Y(38.6), 'Feed box from', size=11.5, weight=700, fill='#8a6500', anchor='end')
    g.text(lx, Y(37.8), 'side or below', size=11.5, fill='#8a6500', anchor='end')

    g.hdim(X(bkr), X(bkr + D['cap_proj']), Y(z_hi) - 6, f'{IN(3.5)} proj. (OPEN)', size=11.5, color=C['open'])
    g.hdim(X(bkr + D['riser_thk']), X(bkr + D['cap_proj']), Y(43.75) + 18, f'{IN(2.75)} lip', size=11.5, below=True, color=C['open'])

    rx = X(bkr + D['cap_proj']) + 16
    g.line(X(bkr + 0.43), Y(46.0), rx - 4, Y(46.1), stroke=C['stone'], sw=1.0)
    g.text(rx, Y(46.2), 'Cloe tile + 1/8 in. silicone', size=11.5, weight=700, fill=C['stone'])

    g.line(X(bkr + D['cap_proj']), Y(44.4), rx - 4, Y(44.6), stroke=C['fg'], sw=1.0)
    g.text(rx, Y(44.7), f'{IN(1.25)} rodded stone cap', size=11.5, weight=700)
    g.text(rx, Y(43.9), '(Height & depth OPEN)', size=11.5, fill=C['open'])

    g.line(X(bkr + D['cleat_tongue']), Y(43.62), rx - 4, Y(42.2), stroke=C['steel'], sw=1.1)
    g.text(rx, Y(42.3), f'{IN(0.25)} steel cleat ({IN(2.5)} leg)', size=11.5, weight=700)
    g.text(rx, Y(41.45), 'High-temp 100% silicone', size=11.5, fill=C['lock'], weight=700)

    g.line(X(bkr + D['riser_thk']), Y(39.6), rx - 4, Y(39.6), stroke=C['stone'], sw=1.0)
    g.text(rx, Y(39.8), f'{IN(0.75)} stone riser (height OPEN)', size=11.5, weight=700, fill=C['open'])
    g.text(rx, Y(39.0), '1/2 in. backer: floor-up at range', size=11.5, fill=C['lock'], weight=700)

    g.line(X(bkr + 2.5), Y(36.0), rx - 4, Y(36.3), stroke=C['fg'], sw=1.0)
    g.text(rx, Y(36.4), f'{IN(36.0)} AFF counter line', size=11.5, weight=700)

    g.line(14, 362, 518, 362, stroke=C['border'], sw=1.2)
    g.text(14, 384, '2. Horizontal Box Tucked Under Ledge Lip (Equal Scale)',
           size=12.0, weight=700, fill=C['open'])

    s2 = 12.0
    fx0 = 36.0
    z2_hi = 45.8
    fy0 = 414.0
    FX = lambda x: fx0 + x * s2
    FY = lambda z: fy0 + (z2_hi - z) * s2

    span_w = 18.0
    g.rect(FX(0), FY(45.0), span_w * s2, 1.25 * s2, fill=C['capfill'], stroke=C['open'], sw=1.6)
    g.rect(FX(0), FY(43.75), span_w * s2, 7.75 * s2, fill=C['stonefill'], stroke=C['open'], sw=1.4, dash='4 2')
    g.rect(FX(0), FY(36.0), span_w * s2, 1.25 * s2, fill='#dcd6ca', stroke=C['fg'], sw=1.4)
    g.rect(FX(1.5), FY(45.75), 14.5 * s2, (45.75 - 41.0) * s2,
           fill='none', stroke=C['crimson'], sw=1.3, dash='4 3')

    g.rect(FX(9.0 - D['plate_w'] / 2), FY(39.5 + D['plate_h'] / 2),
           D['plate_w'] * s2, D['plate_h'] * s2, fill='#f7f3e8', stroke=C['open'], sw=1.8, rx=2)
    g.rect(FX(9.0 - 1.3), FY(39.5 + 0.65), 2.6 * s2, 1.3 * s2, fill='#ffffff', stroke=C['fg'], sw=1.0)

    g.hdim(FX(0), FX(9.0), FY(34.75) + 20, f'{IN(9)} from step', size=11.5, below=True, color=C['lock'])
    g.hdim(FX(0), FX(18.0), FY(34.75) + 46, f'{IN(18)} left base cabinet', size=11.5, below=True)

    rx2 = 272.0
    face_notes = [
        (f'• Horizontal station: {IN(9)} from step', True, C['lock']),
        ('• Orientation: horizontal (tucked in', True, C['lock']),
        ('  shadow beneath 2-3/4 in. ledge lip).', False, C['fg']),
        (f'• Screwless plate: {IN(4.6875)} by {IN(2.9375)}', False, C['fg']),
        ('• Case A center: 39-1/2 in. AFF (OPEN;', True, C['open']),
        ('  gives 2 in. above counter, 2-3/4 in. below).', False, C['open']),
        ('• Case B: turn existing box horizontal;', False, C['primary']),
        ('  set cap underside just above plate top.', False, C['primary']),
        ('• Ring flush (1/4 in. max setback).', False, C['fg']),
    ]
    for idx, (nt, bld, col) in enumerate(face_notes):
        g.text(rx2, 424 + idx * 22, nt, size=11.5, weight=700 if bld else None, fill=col)
    return g.render()


def svg_wall_board_map() -> str:
    """Sheet 6: Equal-scale face-on Wall Board Map (floor-up 1/2 in. cement backer behind range + 3 in. overlap each side,
    full width above 36 in. counter, 1/2 in. drywall behind outer base cabinets) + horizontal section below 36 in."""
    w, h = 532.0, 684.0
    g = Svg(w, h, 'svg-s6-boardmap', 'West wall board map showing floor-up cement backer behind range and drywall behind base cabinets')

    # --- PANEL 1 (TOP): FACE-ON WALL BOARD ELEVATION (s = 2.85 px/in, equal X & Y scale) ---
    g.text(14, 20, '1. Face-On Wall Board Elevation (LOCKED, Equal Scale)',
           size=12.0, weight=700, fill=C['lock'])
    g.text(14, 36, '1/2 in. cement backer runs from floor up behind range + ~3 in. each side',
           size=11.5, fill=C['muted'])

    s = 2.85
    L, H = D['wall_w'], D['ceiling_h']
    ox, oy = 172.0, 52.0
    X = lambda x: ox + x * s
    Y = lambda y: oy + (H - y) * s

    # Outer wall boundary
    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.5)

    # 1/2 in. Drywall zones below 36 in. behind outer portions of left & right base cabinets (0..15 and 51..66.25)
    bx0, bx1 = D['backer_low_x0'], D['backer_low_x1']
    g.rect(X(0), Y(36.0), bx0 * s, 36.0 * s, fill='#eef3f6', stroke=C['primary'], sw=1.4)
    g.rect(X(bx1), Y(36.0), (L - bx1) * s, 36.0 * s, fill='#eef3f6', stroke=C['primary'], sw=1.4)

    # T-shaped continuous 1/2 in. Cement Backer zone: full 66-1/4 in. from 36 in. counter up to 117-1/2 in. crown line
    # (and to 121-1/2 in. inside 9-5/8 in. shroud gap), plus 15..51 in. from floor (0..36 in.)
    hcl = D['hood_cl']
    cg_half = D['shroud_crown_gap'] / 2
    g.rect(X(0), Y(H), L * s, (H - D['crown_bot']) * s, fill='#eef3f6', stroke=C['crown'], sw=1.1)
    g.poly([
        (X(hcl - cg_half), Y(H)),
        (X(hcl + cg_half), Y(H)),
        (X(hcl + cg_half), Y(D['crown_bot'])),
        (X(L), Y(D['crown_bot'])),
        (X(L), Y(36.0)),
        (X(bx1), Y(36.0)),
        (X(bx1), Y(0)),
        (X(bx0), Y(0)),
        (X(bx0), Y(36.0)),
        (X(0), Y(36.0)),
        (X(0), Y(D['crown_bot'])),
        (X(hcl - cg_half), Y(D['crown_bot'])),
    ], fill='#dfe8e1', stroke=C['lock'], sw=1.9)

    # Dashed cabinet & range outlines so crew sees the 3 in. overlap behind each 18 in. base cabinet
    g.line(X(18.0), Y(36.0), X(18.0), Y(0), stroke=C['fg'], sw=1.2, dash='4 3')
    g.line(X(48.0), Y(36.0), X(48.0), Y(0), stroke=C['fg'], sw=1.2, dash='4 3')
    g.line(X(0), Y(36.0), X(L), Y(36.0), stroke=C['fg'], sw=1.1, dash='5 3')
    # Locked 1 in. island trim line at 37-3/8 in. AFF
    g.rect(X(18.0), Y(37.375), 30.0 * s, 1.0 * s, fill='#bac2c6', stroke=C['fg'], sw=1.1)

    # Board cutouts: ceiling 6 in. duct, hood box, left horizontal counter box, empty EMT box, right-cabinet GFCI, left gas
    g.circle(X(D['hood_cl']), Y(114.0), 3.0 * s, fill='#ffffff', stroke=C['primary'], sw=1.3)
    g.rect(X(D['hd_box_x'] - 1.0), Y(86.0), 2.0 * s, 3.0 * s, fill='#ffffff', stroke=C['crimson'], sw=1.3)
    g.rect(X(9.0 - 2.0), Y(39.5 + 1.125), 4.0 * s, 2.25 * s, fill='#ffffff', stroke=C['open'], sw=1.6)
    g.rect(X(43.5 - 2.3), Y(12.0 + 2.3), 4.6 * s, 4.6 * s, fill='#ffffff', stroke=C['steel'], sw=1.3)
    g.rect(X(56.0 - 1.375), Y(16.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.3)
    g.circle(X(12.0), Y(11.0), 3.4, fill='#ffffff', stroke=C['open'], sw=1.3)

    # Internal zone labels
    g.text(X(33.125), Y(98.0), '1/2 in. Cement Backer', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(90.5), '(full width 36 to 117-1/2 in.)', size=11.5, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(24.0), 'Floor-up backer', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(17.5), '(30 in. + ~3 in. ea.)', size=11.5, fill=C['lock'], anchor='middle', halo=True)

    # Left & right margin callouts (zero overlap)
    lx = ox - 10
    g.line(ox - 6, Y(121.5), ox, Y(121.5), stroke=C['fg'], sw=1.0)
    g.text(lx, Y(121.5) + 4, f'Ceiling {IN(121.5)}', size=11.5, weight=700, anchor='end')
    g.line(ox - 6, Y(39.5), ox + 7 * s, Y(39.5), stroke=C['open'], sw=1.0)
    g.text(lx, Y(42.0), 'Left horiz. cutout', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.line(ox - 6, Y(36.0), ox, Y(36.0), stroke=C['fg'], sw=1.0)
    g.text(lx, Y(34.0), f'Counter {IN(36)}', size=11.5, weight=700, anchor='end')
    g.text(lx, Y(18.0), '1/2 in. drywall', size=11.5, weight=700, fill=C['primary'], anchor='end')
    g.text(lx, Y(11.5), 'behind left base', size=11.5, fill=C['primary'], anchor='end')

    rx = X(L) + 10
    g.text(rx, Y(85.0), 'Hood box cutout', size=11.5, weight=700, fill=C['crimson'])
    g.text(rx, Y(38.0), '1 in. island trim', size=11.5, weight=700, fill=C['lock'])
    g.text(rx, Y(31.5), '(LOCKED, 0 in. gap)', size=11.5, fill=C['lock'])
    g.text(rx, Y(18.0), '1/2 in. drywall', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y(11.5), 'behind right base', size=11.5, fill=C['primary'])

    # Bottom horizontal dimensions
    g.hdim(X(0), X(bx0), Y(0) + 18, IN(15), size=11.5, color=C['primary'])
    g.hdim(X(bx0), X(bx1), Y(0) + 18, f'{IN(36)} backer', size=11.5, color=C['lock'])
    g.hdim(X(bx1), X(L), Y(0) + 18, IN(15.25), size=11.5, color=C['primary'])

    # --- PANEL 2 (BOTTOM): TOP-DOWN HORIZONTAL CUT BELOW 36 IN. COUNTER (s2 = 6.2 px/in, equal X & Y scale) ---
    g.line(14, 434, 518, 434, stroke=C['border'], sw=1.2)
    g.text(14, 456, '2. Top-Down Plan Section Below 36 in. Counter (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 472, 'Seams hide ~3 in. behind left & right base cabinets; direct to studs',
           size=11.5, fill=C['muted'])

    s2 = 6.2
    ox2, oy2 = 60.0, 502.0
    # Plan orientation: North (66-1/4 in.) on right, South step (0 in.) on left, West studs at top, room below
    X2 = lambda x: ox2 + x * s2
    Y2 = lambda d: oy2 + d * s2

    # 3-1/2 in. stud bay across 66-1/4 in.
    g.rect(X2(0), Y2(0), L * s2, 3.5 * s2, fill='#f8f3e8', stroke=C['ctx'], sw=1.1)
    for sx in (0.75, 15.0, 27.5, 38.75, 51.0, 65.5):
        g.rect(X2(sx - 0.75), Y2(0), 1.5 * s2, 3.5 * s2, fill=C['wood'], stroke=C['woodstroke'], sw=1.0)

    # Board layer (y = 3.5 to 4.0 in.): left drywall (0..15), center cement backer (15..51), right drywall (51..66.25)
    g.rect(X2(0), Y2(3.5), bx0 * s2, 0.5 * s2, fill='#eef3f6', stroke=C['primary'], sw=1.4)
    g.rect(X2(bx0), Y2(3.5), (bx1 - bx0) * s2, 0.5 * s2, fill='#dfe8e1', stroke=C['lock'], sw=1.8)
    g.rect(X2(bx1), Y2(3.5), (L - bx1) * s2, 0.5 * s2, fill='#eef3f6', stroke=C['primary'], sw=1.4)

    # Left 18 in. base cabinet, 30 in. Viking gas range at 0 in. rear gap, Right 18-1/4 in. base cabinet (clipped depth to 14 in.)
    cab_show_d = 13.5
    g.rect(X2(0), Y2(4.0), 18.0 * s2, cab_show_d * s2, fill=C['cabfill'], stroke=C['cab'], sw=1.3)
    g.rect(X2(18.0), Y2(4.0), 30.0 * s2, cab_show_d * s2, fill='#dfe4e6', stroke=C['fg'], sw=1.5)
    g.rect(X2(48.0), Y2(4.0), 18.25 * s2, cab_show_d * s2, fill=C['cabfill'], stroke=C['cab'], sw=1.3)

    g.text(X2(9.0), Y2(9.2), 'Left 18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(9.0), Y2(11.8), '(drywall behind)', size=11.5, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(33.0), Y2(8.8), '30 in. gas range (0 in. gap)', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(33.0), Y2(11.6), '1/2 in. backer (+3 in. ea.)', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X2(57.1), Y2(9.2), 'Right 18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(57.1), Y2(11.8), '(drywall behind)', size=11.5, fill=C['primary'], anchor='middle', halo=True)

    g.hdim(X2(15.0), X2(18.0), Y2(17.5) + 18, '3 in. lap', size=11.5, color=C['lock'])
    g.hdim(X2(18.0), X2(48.0), Y2(17.5) + 18, f'{IN(30)} range bay', size=11.5)
    g.hdim(X2(48.0), X2(51.0), Y2(17.5) + 18, '3 in. lap', size=11.5, color=C['lock'])
    return g.render()


def svg_tile_courses_and_crown() -> str:
    """Sheet 7 top: Tile course pitch, centered running bond, and 4 in. MDF crown 45 deg returns at 8-5/8 in. shroud."""
    w, h = 548.0, 382.0
    g = Svg(w, h, 'svg-s7-tilecrown', 'Tile course layout and 4 in. MDF crown returns at 8-5/8 in. hood shroud')

    g.text(14, 18, '1. Cloe Tile Courses & 4 in. MDF Crown Returns (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])

    s = 7.2
    ox, oy = 24.0, 52.0
    x0_dom = 19.125
    z_top = 122.0
    dom_w = 28.0
    X = lambda x: ox + (x - x0_dom) * s
    Y = lambda z: oy + (z_top - z) * s

    g.rect(X(x0_dom), Y(122.0), dom_w * s, 0.5 * s, fill='#dce6ec', stroke=C['primary'], sw=1.2)
    g.rect(X(x0_dom), Y(121.5), dom_w * s, (121.5 - 108.5) * s, fill=C['tilefill'], stroke=C['stone'], sw=1.0)
    for c_idx in range(25, 30):
        cz = 45.0 + c_idx * D['tile_pitch']
        if 108.5 <= cz <= 121.5:
            g.line(X(x0_dom), Y(cz), X(x0_dom + dom_w), Y(cz), stroke='#c5beb0', sw=0.9)
            off = 4.0 if (c_idx % 2) else 0.0
            for jx in range(16, 52, 8):
                vx = jx + off + 1.125
                if x0_dom < vx < x0_dom + dom_w and cz + D['tile_pitch'] <= 121.5:
                    g.line(X(vx), Y(min(121.5, cz + D['tile_pitch'])), X(vx), Y(cz), stroke='#c5beb0', sw=0.8)

    hcl = D['hood_cl']
    sh_w = D['shroud_w']
    g.rect(X(hcl - sh_w / 2), Y(121.5), sh_w * s, (121.5 - 108.5) * s,
           fill='#dfe5e8', stroke=C['fg'], sw=1.6, op=0.88)
    g.text(X(hcl), Y(114.0), IN(sh_w), size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(hcl), Y(111.5), 'shroud', size=11.5, anchor='middle', halo=True)

    cl_end = hcl - sh_w / 2 - 0.5
    cr_start = hcl + sh_w / 2 + 0.5
    g.rect(X(x0_dom), Y(121.5), (cl_end - x0_dom) * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.rect(X(cr_start), Y(121.5), (x0_dom + dom_w - cr_start) * s, 4.0 * s, fill=C['crownfill'], stroke=C['crown'], sw=1.7)
    g.line(X(cl_end - 1.2), Y(121.5), X(cl_end - 1.2), Y(117.5), stroke=C['crown'], sw=1.2)
    g.line(X(cr_start + 1.2), Y(121.5), X(cr_start + 1.2), Y(117.5), stroke=C['crown'], sw=1.2)
    g.hdim(X(cl_end), X(cr_start), Y(122.0) - 8, f'{IN(9.625)} crown gap', size=11.5, color=C['crown'])

    oy2 = 222.0
    z2_top = 53.0
    Y2 = lambda z: oy2 + (z2_top - z) * s
    g.rect(X(x0_dom), Y2(53.0), dom_w * s, (53.0 - 45.125) * s, fill=C['tilefill'], stroke=C['stone'], sw=1.0)
    for c_idx in range(1, 4):
        cz = 45.125 + c_idx * D['tile_pitch']
        if cz <= 53.0:
            g.line(X(x0_dom), Y2(cz), X(x0_dom + dom_w), Y2(cz), stroke='#c5beb0', sw=0.9)
    for c_idx in range(0, 3):
        cz0 = 45.125 + c_idx * D['tile_pitch']
        cz1 = min(53.0, cz0 + D['tile_pitch'])
        off = 4.0 if (c_idx % 2) else 0.0
        for jx in range(16, 52, 8):
            vx = jx + off + 1.125
            if x0_dom < vx < x0_dom + dom_w:
                g.line(X(vx), Y2(cz1), X(vx), Y2(cz0), stroke='#c5beb0', sw=0.8)

    g.rect(X(x0_dom), Y2(45.0), dom_w * s, 1.25 * s, fill=C['capfill'], stroke=C['open'], sw=1.7)
    g.text(X(hcl), Y2(41.8), 'Stone cap top + 1/8 in. silicone', size=11.5, weight=700, anchor='middle')

    g.line(246, 36, 246, 344, stroke=C['border'], sw=1.1)

    rx = 258.0
    lines = [
        ('Course Math (Case A Proposal Shown):', True, C['primary']),
        (f'• Tile: Cloe Creme {IN(2.5)} by {IN(8)} (LOCKED)', True, C['lock']),
        (f'• Grout joint: {IN(0.0625)} ({IN(2.5625)} pitch)', False, C['fg']),
        (f'• Case A field (45 to 117-1/2 in.): {IN(72.5)}', False, C['open']),
        (f'• Case A courses: 28 full ({IN(71.75)}) +', False, C['open']),
        (f'  about {IN(0.75)} top cut under crown.', False, C['open']),
        ('• Layout 2 behind range: adds 3 to 4', False, C['primary']),
        ('  lower courses down to range trim.', False, C['primary']),
        ('• Case B raised ledge: reduces course', False, C['muted']),
        ('  count above the raised cap top.', False, C['muted']),
        (f'• Inside {IN(9.625)} shroud gap: tile runs', False, C['fg']),
        (f'  full height to {IN(121.5)} ceiling.', False, C['fg']),
        ('• Seal cut MDF crown: 2 coats shellac.', True, C['open']),
    ]
    for idx, (txt, bld, col) in enumerate(lines):
        g.text(rx, 50 + idx * 22.5, txt, size=11.5, weight=700 if bld else None, fill=col)

    g.text(14, 366, 'Dry-stack 10 tiles with spacers on site once final ledge height is chosen.',
           size=11.5, fill=C['muted'])
    return g.render()


def svg_tile_corners() -> str:
    """Sheet 7 bottom: Enlarged equal-scale (s = 20 px/in) horizontal corner details (Left OPEN, Right Locked)."""
    w, h = 548.0, 302.0
    g = Svg(w, h, 'svg-s7-corners', 'Enlarged plan details of South outside step corner and North inside corner')
    s = 20.0

    g.line(316, 12, 316, 290, stroke=C['border'], sw=1.2)

    g.text(14, 20, '2A. Left Outside Step Corner (0 in. — OPEN)', size=12.0, weight=700, fill=C['open'])
    g.text(14, 36, 'Ceramic or wood only — never metal trim', size=11.5, fill=C['muted'])

    ox1, oy1 = 56.0, 86.0
    g.text(14, 58, 'Option 1 (Recommended): 1/2 by 8 Ceramic Jolly', size=11.5, weight=700, fill=C['lock'])
    g.rect(ox1, oy1, 3.5 * s, 2.2 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.2)
    g.rect(ox1 - 0.5 * s, oy1, 0.5 * s, 2.2 * s, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(ox1, oy1 - 0.5 * s, 3.5 * s, 0.5 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(ox1 + 0.5 * s, oy1 - 0.88 * s, 3.0 * s, 0.38 * s, fill=C['tilefill'], stroke=C['stone'], sw=1.4)
    g.rect(ox1, oy1 - 0.88 * s, 0.5 * s, 0.38 * s, fill=C['locksoft'], stroke=C['lock'], sw=1.8)
    g.text(ox1 + 4.0 * s, oy1 - 0.3 * s, '1/2 by 8 Jolly trim', size=11.5, weight=700, fill=C['lock'])
    g.text(ox1 + 4.0 * s, oy1 + 0.55 * s, '(12 pieces to order)', size=11.5, fill=C['muted'])
    g.text(ox1 + 4.0 * s, oy1 + 1.4 * s, 'Step return drywall', size=11.5, fill=C['muted'])

    ox2, oy2 = 56.0, 216.0
    g.text(14, 188, 'Option 2: Painted Solid-Wood Corner Trim', size=11.5, weight=700, fill=C['open'])
    g.rect(ox2, oy2, 3.5 * s, 2.2 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.2)
    g.rect(ox2 - 0.5 * s, oy2, 0.5 * s, 2.2 * s, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(ox2, oy2 - 0.5 * s, 3.5 * s, 0.5 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(ox2 + 0.75 * s, oy2 - 0.88 * s, 2.75 * s, 0.38 * s, fill=C['tilefill'], stroke=C['stone'], sw=1.4)
    g.rect(ox2 - 0.5 * s, oy2 - 0.95 * s, 1.18 * s, 0.95 * s, fill=C['opensoft'], stroke=C['open'], sw=1.7)
    g.text(ox2 + 4.0 * s, oy2 - 0.3 * s, 'Painted solid wood', size=11.5, weight=700, fill=C['open'])
    g.text(ox2 + 4.0 * s, oy2 + 0.55 * s, '+ 1/8 in. silicone seam', size=11.5, fill=C['muted'])

    g.text(328, 20, '2B. Right Inside Corner (66-1/4 in.)', size=12.0, weight=700, fill=C['lock'])
    g.text(328, 36, 'Locked: 100% silicone joint only', size=11.5, fill=C['muted'])

    nx, ny = 374.0, 124.0
    g.rect(nx - 1.5 * s, ny - 2.6 * s, 7.2 * s, 1.5 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.1)
    g.rect(nx + 0.5 * s, ny - 1.1 * s, 5.2 * s, 0.5 * s, fill='#eceee9', stroke=C['fg'], sw=1.2)
    g.rect(nx - 1.5 * s, ny - 1.1 * s, 1.5 * s, 5.2 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.1)
    g.rect(nx, ny - 1.1 * s, 0.5 * s, 5.2 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.2)
    g.rect(nx + 0.5 * s, ny - 0.45 * s, 0.38 * s, 4.55 * s, fill=C['tilefill'], stroke=C['stone'], sw=1.4)
    g.circle(nx + 0.69 * s, ny - 0.53 * s, 3.8, fill=C['lock'], stroke='#ffffff', sw=0.8)

    g.line(nx + 0.85 * s, ny - 0.53 * s, nx + 1.8 * s, ny + 0.4 * s, stroke=C['lock'], sw=1.2)
    g.text(nx + 1.9 * s, ny + 0.55 * s, '1/8 in. silicone', size=11.5, weight=700, fill=C['lock'])
    g.text(nx + 1.9 * s, ny + 1.35 * s, 'movement joint', size=11.5, weight=700, fill=C['lock'])
    g.text(nx + 1.9 * s, ny + 2.2 * s, '(never cement', size=11.5, fill=C['muted'])
    g.text(nx + 1.9 * s, ny + 2.95 * s, 'grout in corner)', size=11.5, fill=C['muted'])
    g.text(nx + 1.9 * s, ny - 1.35 * s, 'North drywall', size=11.5, fill=C['muted'])
    return g.render()


# -----------------------------------------------------------------------------
# STYLESHEET & 8-SHEET HTML ASSEMBLY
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
  font-size: 9.8pt;
  line-height: 1.24;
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
.grid-s3 {
  display: grid;
  grid-template-columns: 566px 1fr;
  gap: 12px;
  height: 712px;
}
.grid-s4 {
  display: grid;
  grid-template-columns: 540px 1fr;
  gap: 12px;
  height: 712px;
}
.grid-s7 {
  display: grid;
  grid-template-columns: 556px 1fr;
  gap: 12px;
  height: 712px;
}
.col {
  min-width: 0;
  overflow: hidden;
}
h1 {
  font-size: 13.8pt;
  font-weight: 800;
  line-height: 1.15;
  margin: 0 0 4px;
  color: var(--primary);
}
h2 {
  font-size: 10.6pt;
  font-weight: 700;
  line-height: 1.18;
  margin: 4px 0 4px;
  padding-bottom: 2px;
  border-bottom: 1.5px solid var(--primary);
  color: var(--primary);
}
h2:first-child { margin-top: 0; }
p {
  font-size: 9.3pt;
  line-height: 1.22;
  margin: 0 0 4px;
}
ul, ol {
  margin: 0 0 5px;
  padding-left: 17px;
}
li {
  font-size: 9.2pt;
  line-height: 1.2;
  margin-bottom: 2px;
}
ul.m {
  margin: 2px 0 4px;
  padding-left: 16px;
}
ul.m li {
  font-size: 9.1pt;
  margin-bottom: 1px;
}
.box {
  border: 1px solid var(--border);
  border-left: 4px solid var(--primary);
  background: var(--surface);
  border-radius: 4px;
  padding: 5px 8px;
  margin-bottom: 5px;
}
.box.lock { border-left-color: var(--lock); background: var(--lock-soft); }
.box.open { border-left-color: var(--open); background: var(--open-soft); }
.box.hold { border-left-color: var(--crimson); background: var(--crimson-soft); }
.box-t {
  font-size: 9.5pt;
  font-weight: 700;
  margin-bottom: 2px;
}
.note {
  font-size: 9.1pt;
  line-height: 1.19;
  margin-bottom: 2px;
}
.note:last-child { margin-bottom: 0; }
.badge {
  display: inline-block;
  font-size: 8.5pt;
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
  font-size: 8.7pt;
  line-height: 1.17;
}
.caption {
  color: var(--muted);
  margin-top: 3px;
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
  margin: 2px 0 5px;
}
th, td {
  text-align: left;
  padding: 2.2px 5px;
  font-size: 9pt;
  line-height: 1.16;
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
  font-variant-numeric: tabular-nums lining-nums;
}
.tb {
  height: 64px;
  border: 1.5px solid var(--fg);
  display: grid;
  grid-template-columns: 124px 1fr 236px 174px 82px;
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
.tb-title { font-size: 10.2pt; font-weight: 700; line-height: 1.18; white-space: nowrap; }
.tb-sub { color: var(--fg); white-space: nowrap; }
.tb-st { font-weight: 700; color: var(--open); }
.tb-hold { font-weight: 700; color: var(--crimson); white-space: nowrap; }
.tb-id { text-align: center; }
.tb-sid { font-size: 12pt; font-weight: 800; line-height: 1.2; color: var(--primary); }
.tb-pg { color: var(--muted); }
@media screen {
  body { background: #7d8386; }
  .sheet { margin: 14px auto; box-shadow: 0 1px 8px rgba(0,0,0,.45); }
}
"""


def tbl(head: list[str], rows: list[list[str]], num_cols: tuple[int, ...] = ()) -> str:
    th = ''.join(f'<th class="num">{h}</th>' if i in num_cols else f'<th>{h}</th>' for i, h in enumerate(head))
    tr = ''.join(
        '<tr>' + ''.join(f'<td class="num">{c}</td>' if i in num_cols else f'<td>{c}</td>' for i, c in enumerate(r)) + '</tr>'
        for r in rows
    )
    return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def build_sheets() -> str:
    sheets_meta = [
        ('Sheet 1', 'Range wall ledge: options, work order & key',
         'Configuration phase · ledge height, depth & layout OPEN',
         'Blocking height NOT final yet', 'Overview and key', 'KW_RNG'),
        ('Sheet 2', 'Elevations: continuous vs. two side ledges',
         'Facing west · Layout 1 full width vs. Layout 2 side pieces',
         'Both layouts PROPOSED / OPEN', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 3', 'Height rule (Case A vs. B) & wall framing',
         'Horizontal box tucked under ledge + field blocking math',
         'Measure present box height first', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 4', 'NW corner: North-wall counter outlet',
         'Right counter outlet moved off stone into North drywall',
         '5-3/4 in. from bare West studs', 'Equal X and Y scale', 'KN'),
        ('Sheet 5', 'Section: stone riser, cap ledge & L-cleat',
         '2 cm riser, 3 cm rodded cap, 1/4 in. cleat & tucked box',
         'Height, depth & slab OPEN', 'Shop detail, equal scale', 'KW_RNG'),
        ('Sheet 6', 'Board map: floor-up backer & base drywall',
         '1/2 in. backer floor-up behind range + 3 in. each side (LOCKED)',
         'Direct to studs · 1 in. trim', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 7', 'Tile field, crown returns & corner details',
         'Cloe Creme 2-1/2 by 8 (LOCKED) · 4 in. MDF ceiling crown',
         'Left step corner trim OPEN', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 8', 'Materials, open choices & tape checklist',
         'Quantities by layout · open items · open-wall tape blanks',
         'Fill tape blanks on site', 'Schedule and checklist', 'KW_RNG'),
    ]
    total_pg = len(sheets_meta)
    B: list[str] = []

    # ---- SHEET 1: CONFIGURATION OVERVIEW, WORK ORDER, HOLDS & KEY ----
    status_rows = [
        ['Ledge layout (continuous vs. two side pieces)', 'PROPOSED / OPEN (Sheet 2)'],
        ['Ledge, riser & 2x6 blocking heights', 'PROPOSED / OPEN — Case A vs. Case B (Sheet 3)'],
        ['Ledge depth (3-1/2 in. projection / 2-3/4 in. lip)', 'PROPOSED / OPEN design dimension (Sheet 5)'],
        ['Left counter outlet height (39-1/2 in. vs. present)', 'PROPOSED / OPEN — horizontal either way (Sheet 3)'],
        ['Exact heatproof stone or sintered slab', 'OPEN — never resin-bound quartz (Sheet 5)'],
        ['Left outside South step corner tile trim', 'OPEN — Ceramic Jolly or painted wood (Sheet 7)'],
        ['Floor-up 1/2 in. backer behind range + 1 in. trim', 'LOCKED — drywall stays at outer base cabs (Sheet 6)'],
        ['Range-wall tile: Cloe Creme 2-1/2 by 8 ceramic', 'LOCKED (check leftover cartons first)'],
        ['4 in. painted MDF ceiling crown (117-1/2 to 121-1/2 in.)', 'LOCKED (45° returns 1/2 in. off shroud)'],
        ['Right counter outlet moved to North 1/2 in. drywall', 'LOCKED station (5-3/4 in. from bare West studs)'],
        ['Right-cabinet range GFCI + empty 1 in. EMT raceway', 'LOCKED (Sheet 3)'],
    ]
    idx_rows = [[sid, t] for sid, t, *_ in sheets_meta]

    B.append(
        '<div class="grid-2"><div class="col">'
        '<h1>Kitchen West Range Wall: Stone Ledge &amp; Blocking</h1>'
        f'<p>Configuration Builder Plan, Rev R1, {ISSUE_DATE}. The West range wall ledge is in configuration: '
        'ledge height, ledge depth, blocking height, outlet lowering, and continuous versus two-side layout are <strong>PROPOSED and OPEN</strong>, not final.</p>'
        '<div class="box open"><div class="box-t">Governing Rule While Ledge Design Is Open</div>'
        '<div class="note">• <strong>Horizontal boxes tucked in shadow:</strong> Counter outlet boxes on this wall sit horizontal so they tuck beneath the projecting stone ledge lip (without a tall backsplash, high vertical outlets sit too high).</div>'
        '<div class="note">• <strong>Ledge &amp; blocking follow the box:</strong> The ledge underside sits just above the cover plate, and the 2x6 blocking sits about 2 in. above wherever the receptacle lands (Case A vs. Case B on Sheet 3).</div>'
        '</div>'
        '<h2>Order of work (6 stages)</h2>'
        '<ol>'
        '<li><strong>Measure &amp; choose ledge design.</strong> Tape the present West outlet box height off bare subfloor (Sheet 8) so the owner selects Case A (lowered to 39-1/2 in.) or Case B (present height turned horizontal), ledge depth, and Layout 1 (continuous) or Layout 2 (two side pieces).</li>'
        '<li><strong>Open-wall electrical &amp; conduit.</strong> Set the horizontal West box (fed from side or below), relocate the right counter outlet onto North-wall blocking (Sheet 4), set the right-cabinet range GFCI, run the empty 1 in. EMT conduit, and verify the hood box.</li>'
        '<li><strong>Blocking &amp; steel cleats before backer.</strong> Plane studs flat. Install the 2x6 ledge blocking at the confirmed height (all bays for Layout 1; side bays only for Layout 2), hood blocking, ceiling crown blocking, nail plates, and steel L-cleats.</li>'
        '<li><strong>Open-wall tape check &amp; board (Sheet 6).</strong> Hang 1/2 in. cement backer from the floor all the way up behind the 30 in. range plus ~3 in. each side and across the whole wall from 36 in. up to the 117-1/2 in. crown line; keep 1/2 in. drywall behind outer base cabinets (no shims).</li>'
        '<li><strong>Cabinets, counters &amp; heatproof stone ledge.</strong> Set base cabinets, counters, gas range with low 1 in. island trim, stone riser, and rodded cap ledge on the riser and steel cleats with high-temperature 100% silicone.</li>'
        '<li><strong>Tile, crown &amp; trim-out.</strong> Dismount removable hood canopy and shroud; set Cloe tile; hang the two MDF crown runs; seal joints with 100% silicone; re-hang hood and trim devices.</li>'
        '</ol>'
        '<div class="box hold"><div class="box-t">Active Close-In Hold</div>'
        '<div class="note">Close no wall until rough-in, open-wall tape checks, roof-vent verification, and the East subpanel hold are cleared. Do not set final ledge blocking height before Case A vs. Case B is chosen.</div>'
        '</div>'
        '</div><div class="col">'
        '<h2>Configuration status: proposed/open vs. locked</h2>'
        + tbl(['Item', 'Current Status'], status_rows)
        + '<h2>Key and plain names</h2>'
        f'<div class="note"><strong>Facing west:</strong> tape origin 0{NB}in. is at the South outside step corner on the left; {IN(66.25)} is at the North inside corner on the right.</div>'
        f'<div class="note"><strong>AFF:</strong> above the finished floor. Add the floor build-up (about {IN(0.75)}, check on site) when measuring from bare subfloor.</div>'
        '<div class="note"><strong>Plain outlet names:</strong> <em>Left counter outlet</em> is the single West stone cutout; <em>North-wall counter outlet</em> sits around the NW corner in drywall; <em>Range cord outlet</em> sits inside the right base cabinet; <em>Hood hardwire box</em> sits inside the hood shroud.</div>'
        + tbl(['Sheet', 'Contents'], idx_rows)
        + '</div></div>'
    )

    # ---- SHEET 2: PROPOSED ELEVATIONS — CONTINUOUS VS. TWO SIDE PIECES ----
    comp_rows = [
        ['Stone riser & rodded cap ledge',
         f'One continuous {IN(66.25)} riser + cap across both base cabinets and range (depth {IN(3.5)} PROPOSED / OPEN)',
         f'Two side pieces only: {IN(18.0)} left + {IN(18.25)} right stopping at range edges (depth {IN(3.5)} PROPOSED / OPEN)'],
        ['Behind the wall (before 1/2 in. backer)',
         f'2x6 wood blocking across all {IN(66.25)} + 3 concealed steel L-cleats',
         '2x6 wood blocking in left & right side bays ONLY (none behind range) + 4 steel L-cleats (2 per side)'],
        ['Wall board behind 30 in. gas range',
         '1/2 in. cement backer runs from floor all the way up behind range + ~3 in. each side (LOCKED, Sheet 6)',
         '1/2 in. cement backer runs from floor all the way up behind range + ~3 in. each side (LOCKED, Sheet 6)'],
        ['Cloe Creme tile behind 30 in. range',
         'Starts on top of continuous stone cap ledge (45 in. AFF in Case A)',
         'Runs down behind range to the locked low 1 in. island trim (37-3/8 in. AFF)'],
        ['Outlets on counter run',
         'Single horizontal outlet in left stone riser; right outlet on North drywall (Sheet 4)',
         'Single horizontal outlet in left stone riser; right outlet on North drywall (Sheet 4)'],
    ]
    B.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_both_ledge_layouts()}</div>'
        + tbl(['Feature', 'Layout 1 (PROPOSED): Continuous Full-Width Ledge', 'Layout 2 (PROPOSED): Two Flanking Side Ledges'], comp_rows)
        + '</div>'
    )

    # ---- SHEET 3: HEIGHT RULE (CASE A VS. CASE B) & OPEN-WALL FRAMING ----
    case_rows = [
        ['West box center AFF', f'{IN(39.5)} (PROPOSED)', 'Tape present box'],
        ['Box center off subfloor', sub(39.5), 'Taped ____ in.'],
        ['Screwless plate top', IN(41.0), 'Center + 1-1/2 in.'],
        ['2x6 block bottom', f'{IN(41.0)} ({IN(40.25)} other)', 'Center + 2 in.'],
        ['2x6 block top (+5-1/2 in.)', IN(45.75), 'Center + 7-1/2 in.'],
        ['Cleat & cap underside', IN(43.75), 'Center + 2 to 4-1/4 in.'],
        ['Stone cap top (+1-1/4 in.)', IN(45.0), 'Underside + 1-1/4 in.'],
    ]
    fixed_rough_rows = [
        ['Upper hood 2x6 block', RNG(104.0, 121.5), sub(104.0)],
        ['Hood box (14/2, 1 in. proud)', RNG(83.0, 86.0), sub(83.0)],
        ['Lower hood 2x6 block', RNG(68.0, 86.0), sub(68.0)],
        ['Ceiling 2x4 crown block', IN(121.5), sub(121.5)],
        ['Right-cab range GFCI (14/2)', RNG(12.0, 20.0), sub(12.0)],
        ['Empty 1 in. EMT box', f'About {IN(12.0)}', f'About {sub(12.0)}'],
    ]
    B.append(
        f'<div class="grid-s3"><div class="col"><div class="svg-wrap">{svg_height_cases_and_framing()}</div></div>'
        '<div class="col">'
        '<h2>Height Rule: Case A vs. Case B (OPEN)</h2>'
        + tbl(['Step', 'Case A (Proposal)', 'Case B (Present Box)'], case_rows)
        + '<div class="box open"><div class="box-t">Present Height Not on File — Do Not Lock Blocking</div>'
        '<div class="note">• Tape present box first. <em>Case B example (44 in. AFF center):</em> plate top 45-1/2 in., 2x6 block 46 to 51-1/2 in., tucked cap 46 to 47-1/4 in. AFF.</div>'
        '<div class="note">• Layout 1: 3 cleats (13, 33-1/8, 55 in.). Layout 2: 4 cleats (2 per side).</div>'
        '</div>'
        '<h2>Fixed Rough-In Heights (Bottom Off Subfloor)</h2>'
        + tbl(['Rough-In Item', 'AFF', 'Subfloor'], fixed_rough_rows, num_cols=(1, 2))
        + '<div class="box hold"><div class="box-t">Side/Bottom Box Feed &amp; Screw Guard</div>'
        '<div class="note"><strong>Feed left box from side or below</strong> so no cable crosses the 2x6 blocking band. Keep bores 1-1/4 in. back (CEC 300.4) with 1/16 in. nail plates; cleat screws #12 by 1-1/2 in. max; backer screws 1-1/4 in.</div>'
        '</div></div></div>'
    )

    # ---- SHEET 4: NW CORNER RELOCATION (NORTH-WALL COUNTER OUTLET) ----
    nw_rows = [
        ['Target center east of bare West-wall stud face', IN(5.75)],
        ['Allowed window east of bare West-wall stud face', RNG(5.5, 6.5)],
        ['Resulting center east of finished West stone face', RNG(4.125, 5.125)],
        ['Maximum corner-post east face from bare West studs', IN(4.5)],
        ['Proposed center height AFF / subfloor (Case A)', f'{IN(39.5)} / {sub(39.5)}'],
        ['New 2x horizontal block top below chosen box center', IN(1.125)],
        ['West stone build-out (backer + bed + 3/4 in. riser)', f'About {IN(1.375)}'],
        ['Right counter wall-line run along West wall', IN(18.25)],
        ['Wall-line reach around corner at 5-3/4 in. target', IN(22.625)],
        ['Maximum allowed wall-line reach (CEC 210.52 limit 24 in.)', IN(23.5)],
    ]
    B.append(
        f'<div class="grid-s4"><div class="col"><div class="svg-wrap">{svg_nw_corner_sheet()}</div></div>'
        '<div class="col">'
        '<h2>North-Wall Counter Outlet Placement</h2>'
        + tbl(['Measurement (label & datum)', 'Value'], nw_rows, num_cols=(1,))
        + '<div class="box lock"><div class="box-t">Why This Outlet Moves Off the West Stone</div>'
        '<p>Relocating the right counter outlet around the NW corner into North-wall 1/2 in. drywall eliminates any stone cutout over the right 18-1/4 in. counter (in both Layout 1 and Layout 2) while keeping wall-line reach within 24 in. (CEC 210.52).</p>'
        '</div>'
        '<div class="box hold"><div class="box-t">Rough-In Rules &amp; Stop Condition</div>'
        + ml(
            '<strong>Measure from bare West studs:</strong> never measure 6 in. from finished stone',
            f'<strong>Stop condition:</strong> if corner post reaches past {IN(4.5)}, stop and ask',
            '<strong>Mounting:</strong> fasten horizontal box to new 2x blocking, never corner post',
            '<strong>Height coordination:</strong> Case A sets center at 39-1/2 in. AFF (match West height)',
            '<strong>Cable run:</strong> YELLOW 12/2 (20 A) level from left counter outlet',
            f'<strong>Corner bores:</strong> centered in studs at least {IN(1.25)} back + nail plates',
        )
        + '</div></div></div>'
    )

    # ---- SHEET 5: SECTION THROUGH STONE RISER, CAP LEDGE & CLEAT ----
    sec_rows = [
        ['Cement backer board nominal / actual thickness', f'{IN(0.5)} / {IN(0.4375)}'],
        ['Concealed steel L-cleat thickness', IN(0.25)],
        ['Proposed steel L-cleat horizontal tongue (OPEN w/ depth)', IN(2.5)],
        ['Heatproof stone riser thickness (2 cm nominal)', IN(0.75)],
        ['Proposed Case A riser height (36 to 43-3/4 in., OPEN)', IN(7.75)],
        ['Heatproof stone cap thickness (3 cm, rodded)', IN(1.25)],
        ['Proposed cap total projection from backer (OPEN)', IN(3.5)],
        ['Proposed clear usable lip in front of riser (OPEN)', IN(2.75)],
        ['Silicone movement joint at counter & tile Course 1', IN(0.125)],
        ['Screwless plate size (horizontal Biscuit plate)', f'{IN(4.6875)} by {IN(2.9375)}'],
        ['Case A stone reveal above counter / below cap', f'{IN(2.0)} / {IN(2.75)}'],
    ]
    B.append(
        f'<div class="grid-s4"><div class="col"><div class="svg-wrap">{svg_riser_ledge_section()}</div></div>'
        '<div class="col">'
        '<h2>Stone Riser, Cap Ledge &amp; Cleat Section</h2>'
        + tbl(['Section dimension', 'Size'], sec_rows, num_cols=(1,))
        + '<div class="box open"><div class="box-t">Ledge Height, Depth &amp; Heatproof Slab (OPEN Design)</div>'
        '<div class="note">• <strong>100% heatproof slab only:</strong> Natural quartzite, granite, soapstone, honed marble, honed limestone, or sintered porcelain. Never resin-bound engineered quartz behind the gas range.</div>'
        '<div class="note">• <strong>Height, depth &amp; span open:</strong> Cap projection (3-1/2 in. proposed; cleat leg ~1 in. shorter), height (Case A vs. Case B), and span (66-1/4 in. continuous vs. two side pieces) are open design choices.</div>'
        '</div>'
        '<div class="box lock"><div class="box-t">Bearing, Backer &amp; Flush Device Rules</div>'
        + ml(
            '<strong>Dual bearing:</strong> 3 cm rodded cap bears on 2 cm riser + steel L-cleats',
            '<strong>Bonding:</strong> high-temperature 100% silicone + screws (no wood adhesive)',
            '<strong>Backer board:</strong> floor-up behind range + ~3 in. each side; direct to studs (Sheet 6)',
            '<strong>Cleat notch:</strong> notch backer over 1/4 in. vertical cleat legs',
            f'<strong>Flush mud ring:</strong> set within {IN(0.25)} max of stone face (CEC 314.20)',
            f'<strong>Range trim:</strong> low {IN(1)} island trim LOCKED (side trim {IN(0.375)} above counter)',
        )
        + '</div></div></div>'
    )

    # ---- SHEET 6: WALL BOARD MAP — FLOOR-UP CEMENT BACKER BEHIND RANGE & DRYWALL AT BASE CABINETS ----
    board_rows = [
        ['Upper wall (counter to crown)', f'{IN(0)} to {IN(66.25)}', f'{IN(36)} to {IN(117.5)}',
         '1/2 in. HardieBacker 500 across full 66-1/4 in. width (to 121-1/2 in. at shroud)'],
        ['Lower center (range + ~3 in. ea.)', f'About {IN(15)} to {IN(51)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. HardieBacker 500 from floor all the way up'],
        ['Lower left (behind left base)', f'{IN(0)} to about {IN(15)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. gypsum drywall below counter behind base cabinet'],
        ['Lower right (behind right base)', f'About {IN(51)} to {IN(66.25)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. gypsum drywall below counter behind base cabinet'],
        ['Crown band & North wall', '4 in. crown band + North wall', f'To {IN(121.5)}',
         '1/2 in. gypsum drywall (North wall carries relocated outlet)'],
        ['Kitchen ceiling (new board)', 'Full perimeter', IN(121.5),
         '1/2 in. gypsum drywall over 2x4 crown blocking'],
    ]
    B.append(
        f'<div class="grid-s4"><div class="col"><div class="svg-wrap">{svg_wall_board_map()}</div></div>'
        '<div class="col">'
        '<h2>Wall Board Map &amp; Seam Schedule (LOCKED)</h2>'
        + tbl(['Wall Zone', 'Horizontal Span', 'Height AFF', 'Board Material'], board_rows)
        + '<div class="box lock"><div class="box-t">Floor-Up Cement Backer Behind Range (LOCKED)</div>'
        '<div class="note">• <strong>Full-height range backing:</strong> 1/2 in. cement backer board runs from the floor all the way up behind the 30 in. gas range opening (18 to 48 in.) plus about 3 in. overlap behind each adjacent base cabinet (about 15 to 51 in.), and spans the whole 66-1/4 in. wall above the 36 in. counter line up to the 117-1/2 in. crown line.</div>'
        '<div class="note">• <strong>Drywall behind base cabinets:</strong> 1/2 in. drywall stays below the 36 in. counter line behind the outer portions of the left and right 18 in. base cabinets.</div>'
        '<div class="note">• <strong>Low 1 in. island trim LOCKED:</strong> The Viking VGCC5304BSS installs flush with its low 1 in. island trim ONLY (top of island trim at 37-3/8 in. AFF).</div>'
        '</div>'
        '<div class="box"><div class="box-t">Fastening, Seams &amp; Cutout Rules</div>'
        + ml(
            '<strong>Direct to studs (no shims):</strong> screw 1/2 in. backer (7/16 in. actual) &amp; 1/2 in. drywall direct to studs; feather ~1/16 in. seam',
            '<strong>Solid seam backing:</strong> land vertical lower backer-to-drywall seams (~15 &amp; ~51 in.) on a stud behind each base cabinet, or add flat 2x4 blocking',
            '<strong>Backer joints &amp; screws:</strong> 1-1/4 in. corrosion-resistant backer screws at 8 in. spacing; embed alkali-resistant fiberglass mesh tape in polymer-modified thinset',
            '<strong>Cutouts before hanging:</strong> verify horizontal left box, hood box, empty 1 in. EMT box, right-cabinet range GFCI, and left-cabinet gas stub',
        )
        + '</div></div></div>'
    )

    # ---- SHEET 7: TILE FIELD, CROWN RETURNS & CORNER DETAILS ----
    tile_rows = [
        ['Range-wall tile (LOCKED selection)', f'Bedrosians Cloe Creme {IN(2.5)} by {IN(8.0)} glossy'],
        ['Tile field width (South step to North corner)', IN(66.25)],
        ['Case A field height below crown (45 to 117-1/2 in.)', f'{IN(72.5)} (PROPOSED)'],
        ['Layout 2 extra tile band behind 30 in. range', 'Adds 1-7/8 sq ft (30 by 9 in. band)'],
        ['Case A net area / gross area with 15% waste', '33-3/8 / 38-3/8 sq ft (4 boxes max)'],
        ['Grout joint width / vertical course pitch', f'{IN(0.0625)} / {IN(2.5625)}'],
        ['Case A courses (45 to 117-1/2 in. AFF)', f'28 full ({IN(71.75)}) + about {IN(0.75)} cut'],
        ['Left & right 4 in. MDF crown net lengths (LOCKED)', f'2 runs of {IN(28.3125)}'],
        ['Crown return clearance each side of 8-5/8 in. shroud', IN(0.5)],
        ['Inside & perimeter movement joints (100% silicone)', IN(0.125)],
    ]
    B.append(
        f'<div class="grid-s7"><div class="col">'
        f'<div class="svg-wrap" style="margin-bottom:6px">{svg_tile_courses_and_crown()}</div>'
        f'<div class="svg-wrap">{svg_tile_corners()}</div>'
        '</div><div class="col">'
        '<h2>Tile Field &amp; Crown Return Schedule</h2>'
        + tbl(['Item', 'Specification'], tile_rows, num_cols=(1,))
        + '<h2>Setting, Grout, Removable Hood &amp; Corner Rules</h2>'
        + ml(
            '<strong>Leftover cartons first:</strong> count owner leftover Cloe boxes before ordering',
            '<strong>Dry stack pull:</strong> stack 10 tiles with spacers once ledge height is set',
            '<strong>Centered running bond:</strong> center on wall so corner cuts exceed 4 in.',
            '<strong>Mortar &amp; grout:</strong> white polymer-modified thinset; fine glaze-safe grout',
            '<strong>Removable hood:</strong> dismount canopy &amp; shroud, tile flat, then re-hang',
            '<strong>Right inside corner (66-1/4 in.):</strong> color-matched 100% silicone only',
            '<strong>MDF crown protection:</strong> 2 coats shellac primer on all cut MDF faces',
        )
        + '<div class="box open"><div class="box-t">Left Outside Step Corner (0 in. — OPEN Choice)</div>'
        '<div class="note">Owner chooses between matching Cloe Creme 1/2 by 8 Gloss Ceramic Jolly trim (12 pieces, sold individually) or painted solid-wood corner trim. Solid ceramic or wood only — never metal trim.</div>'
        '</div></div></div>'
    )

    # ---- SHEET 8: MATERIALS SCHEDULE, OPEN CHOICES & FIELD TAPE CHECKLIST ----
    mat_rows = [
        ['2x6 & 2x4 solid-wood blocking', 'Kiln-dried 2x6 (ledge + hood) & 2x4 (crown + North box), #10 by 3 in. screws',
         '3 pcs 8-ft 2x6 (2 pcs if Layout 2) + 1 pc 2x4'],
        ['Concealed steel L-cleats', '1/4 in. steel L-cleats (2-1/2 in. tongue) + #12 by 1-1/2 in. max wood screws',
         '3 cleats (Layout 1) OR 4 cleats (Layout 2)'],
        ['Electrical boxes, GFCIs & EMT', 'Plastic 1-gang boxes, ~1-1/4 in. ring, two 20 A Biscuit TR GFCIs + Lutron CW-1-BI, one 15 A range GFCI, empty 1 in. EMT + 4-11/16 in. box & nail plates',
         '3 GFCIs, 2 plates, 1 ring; measure EMT run'],
        ['Cement backer & drywall', '1/2 in. HardieBacker 500 (floor-up behind range + ~3 in. ea. & full width above 36 in.) + 1/2 in. drywall at outer base cabs',
         '5 sheets backer + 1 sheet drywall (check site stock)'],
        ['Heatproof stone riser & cap (OPEN)', 'Natural stone or sintered slab: 3/4 in. (2 cm) riser + 1-1/4 in. (3 cm) rodded cap (3-1/2 in. depth OPEN) + high-temp 100% silicone',
         'Layout 1: 1 set 66-1/4 in. | Layout 2: 18 in. + 18-1/4 in.'],
        ['Range-wall tile & setting', 'Bedrosians Cloe Creme 2-1/2 by 8 (DECCLOCRE28G, 10-5/8 sq ft/box), white thinset, glaze-safe grout, 100% silicone',
         '4 boxes max (count owner leftovers first)'],
        ['Left step corner trim (OPEN)', 'Cloe Creme 1/2 by 8 Gloss Jolly (DECCLOCREJOLG) OR primed solid-wood corner trim',
         '12 pcs Jolly OR 1 pc 8-ft wood'],
        ['4 in. MDF crown & appliances', '4 in. primed MDF crown (#115505) + shellac; Viking VGCC5304BSS (1 in. island trim LOCKED) + Zephyr ZSA-E30AS hood',
         '2 runs 28-5/16 in.; hood upper extension OPEN'],
    ]
    open_rows = [
        ['1', 'Ledge layout: continuous 66-1/4 in. vs. two side pieces (18 in. + 18-1/4 in.)',
         'OPEN: Layout 1 gives one unbroken 66-1/4 in. shelf across cabinets and range; Layout 2 frames the 30 in. range with two flanking side ledges and full-height Cloe tile behind the range.'],
        ['2', 'Box & ledge height: Case A (39-1/2 in. box, 43-3/4 to 45 in. cap) vs. Case B (existing box turned horizontal)',
         'OPEN: Tape present West box height first; Case A gives the lowest tucked outlet, while Case B keeps the present box height turned horizontal and sets blocking about 2 in. above it.'],
        ['3', 'Ledge depth: 3-1/2 in. total projection (2-3/4 in. clear usable lip) vs. alternate design projection',
         'OPEN: Proposed at 3-1/2 in. total projection (2-1/2 in. steel L-cleat leg); open design dimension — confirm depth before ordering steel L-cleats and templating stone.'],
        ['4', 'Exact heatproof natural stone or sintered porcelain slab',
         'RECOMMENDED: Match main kitchen natural stone or sintered countertop slab (never resin-bound quartz).'],
        ['5', 'Left South step corner trim (Jolly vs. wood), hood upper cover & panel spare conduits',
         'RECOMMENDED: Cloe 1/2 by 8 Jolly (DECCLOCREJOLG) at step corner; tape hung hood height before ordering stainless extension; confirm 1 vs. 2 panel spares.'],
    ]
    tape_rows = [
        ['1', 'Present West outlet box center(s): from South step / off bare subfloor', 'Not on file', '____ / ____ in.'],
        ['2', 'Finished floor build-up thickness off bare subfloor', f'About {IN(0.75)}', '____ in.'],
        ['3', 'West range wall total width & stud centers from South step 0 in.', IN(66.25), '____ in.'],
        ['4', 'Finished ceiling height AFF after new 1/2 in. ceiling drywall', IN(121.5), '____ in.'],
        ['5', 'North-wall outlet center from bare West studs (5-1/2 to 6-1/2 in.) & post (4-1/2 in. max)', IN(5.75), '____ in.'],
        ['6', 'Chosen 2x6 ledge blocking & steel cleat heights off bare subfloor', 'Case A or B', '____ in.'],
        ['7', 'Installed hood bottom AFF, shroud centerline & hardwire box proudness', f'{IN(67.5)} / {IN(33.125)}', '____ in.'],
        ['8', 'Empty 1 in. EMT box clear of blocking, left gas valve & 25-3/4 in. anti-tip', 'Clear', '________'],
    ]
    B.append(
        '<div class="grid-2"><div class="col">'
        '<h2>Materials, Cut List &amp; Appliance Schedule</h2>'
        + tbl(['Category', 'Material / Model Specification', 'Quantity'], mat_rows)
        + '<div class="box"><div class="box-t">Stock &amp; Ordering Rules</div>'
        '<div class="note">• Check on-site lumber, cement board, electrical boxes, and leftover Cloe tile cartons before ordering.</div>'
        '<div class="note">• Feed the horizontal West outlet box from the side or below so no cable crosses the 2x6 blocking band.</div>'
        '<div class="note">• Template stone riser and cap ledge after base cabinets, counters, and backer board are installed.</div>'
        '</div>'
        '</div><div class="col">'
        '<h2>Open Owner Choices</h2>'
        + tbl(['#', 'Open Item', 'Options & Guidance'], open_rows)
        + '<h2>Pre-Close-In On-Site Tape Checklist</h2>'
        + tbl(['#', 'Field Measurement / Check', 'Plan', 'Taped'], tape_rows, num_cols=(2, 3))
        + '<p class="small">A straight-on photo of the open wall with a tape hooked on the bare subfloor is requested for the record.</p>'
        '</div></div>'
    )

    assert len(B) == len(sheets_meta)
    sections: list[str] = []
    for idx, ((sid, title, sub_txt, hold, scale_note, face_key), body_html) in enumerate(zip(sheets_meta, B), start=1):
        tb_html = title_block(sid, title, sub_txt, hold, scale_note, idx, total_pg, face_key)
        sections.append(
            f'<section class="sheet slide" data-sid="{esc(sid)}" data-title="{esc(title)}">\n'
            f'{body_html}\n'
            f'{tb_html}\n'
            '</section>'
        )

    doc_title = 'Unit 4 — Kitchen West Range Wall: Stone Ledge Configuration & Blocking Builder Plan (Rev R1, EN, staged)'
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f'<title>{esc(doc_title)}</title>\n<style>{CSS}</style>\n</head>\n'
        '<body data-page-fill="natural">\n<main id="out">\n'
        + '\n'.join(sections)
        + '\n</main>\n</body>\n</html>\n'
    )


BANNED = [
    r'\$\s?\d', r'\bJohn\b', r'\bErvin\b', r'\bJoel\b', r'\bAlex\b', r'\bWilma\b',
    r'\b' + 'Ti' + r'sa\b', r'Todoist', r'\bD0[1-4]\b', r'\bL0[1-4]\b',
    r'magicplan', r'drive\.google', r'\bRUL-[A-Za-z0-9_-]*', r'\bIMG_\d+',
    r'\b[\w-]+\.(?:json|py|md|html|pdf)\b', r'(?<!CEC )(?<!CBC )(?<!NEC )(?<!Z)(?<![\w.])\d+\.\d+(?![\w.])',
    r'\bTBD\b', r'\b1:1\b', r'\bglue\b', r'\bglued\b',
    r'\bpermit\b', r'\binspection\b', r'\binspector\b',
    r'\bauthority\b', r'\bjurisdiction\b', r'\bapproval\b', r'\bapprovals\b',
    r'\bK-S4\b', r'\bW1\b', r'\bW2-N\b', r'\bHD-1\b', r'\bRG-1\b', r'\bB18\b', r'\bC-6[LR]\b',
    r'room spec', r'kitchen record', r'electrical record', r'to-triage', r'Google Doc',
    r'\bin\.[ \t]+[NSEWDH]\b',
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


def _chrome_cli_eval(html_path: pathlib.Path):
    run = (
        'document.fonts.ready.then(() => { const r = (' + DOM_CHECK_JS + ')(); '
        'const e = document.createElement("script"); e.type = "application/json"; e.id = "report"; '
        'e.textContent = JSON.stringify(r); document.body.appendChild(e); });'
    )
    text = html_path.read_text(encoding='utf-8').replace('</body>', f'<script>{run}</script></body>', 1)
    with tempfile.TemporaryDirectory(prefix='ks4_chk_') as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text, encoding='utf-8')
        dom = subprocess.run(
            [
                CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                f'--user-data-dir={td}/profile', '--window-size=1280,1024', '--virtual-time-budget=8000',
                '--dump-dom', tmp.as_uri(),
            ],
            check=True, capture_output=True, text=True, timeout=240,
        ).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f'Chrome returned no check report for {html_path.name}')
    return json.loads(htmllib.unescape(m.group(1)))


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'href=', 'src=') if t in text]
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<!--.*?-->', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S), flags=re.S))
    words = sorted({
        m.group(0)
        for pat in BANNED
        for m in re.finditer(pat, plain, flags=re.I if any(k in pat for k in ('permit', 'inspection', 'inspector', 'magicplan', 'glue', 'spec', 'record', 'triage')) else 0)
    })
    sheets = _chrome_cli_eval(html_path)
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
    for w_hit in words:
        print(f"   [banned] {w_hit!r}")
    return bad


def build_pdf(html_path: pathlib.Path) -> pathlib.Path:
    """Plain-Chrome PDF rebuild (plan-producer §1.3)."""
    pdf = html_path.with_suffix('.pdf')
    with tempfile.TemporaryDirectory(prefix='ks4_pdf_') as td:
        subprocess.run(
            [
                CHROME, '--headless', '--no-pdf-header-footer', f'--user-data-dir={td}',
                f'--print-to-pdf={pdf}', html_path.resolve().as_uri(),
            ],
            check=True, capture_output=True, timeout=240,
        )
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
    print('SHEET AUDIT:', 'PASS' if bad == 0 else f'FAIL ({bad})')
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
