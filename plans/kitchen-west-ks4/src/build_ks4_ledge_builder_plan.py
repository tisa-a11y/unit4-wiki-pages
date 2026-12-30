#!/usr/bin/env python3
"""Kitchen West Range Wall: Stone Ledge Options Over Outlets, Blocking, Backer & Cloe Tile Builder Plan (EN, staged).

Task: unit4-u7h (UPDATE of existing plans/kitchen-west-ks4 after closed task unit4-d34.4)
Scope applied: 2026-12-17 00:57 PT (03 Audits/2026-12-16_Root_Kitchen-West-Range-Wall-Ledge-and-Blocking_Handoff-to-Antigravity.md)
Shared data source: plans/kitchen-west-ks4/ks4-wall-spec.json (shared 1:1 with the on-screen interactive plan)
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
OUT_DIR = HERE.parent                                              # plans/kitchen-west-ks4
SPEC_JSON = OUT_DIR / 'ks4-wall-spec.json'
SPEC = json.loads(SPEC_JSON.read_text(encoding='utf-8'))

UNIT_JSON = HERE.parents[1] / 'trim-sheets' / 'src' / 'data' / 'unit-plan.json'
UNIT = json.loads(UNIT_JSON.read_text(encoding='utf-8'))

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
# SHARED DIMENSION DICTIONARY LOADED FROM ks4-wall-spec.json
# -----------------------------------------------------------------------------
T_BUILDUP = float(SPEC['floor_buildup_est_in'])

D = dict(
    wall_w=float(SPEC['wall_width_in']),
    ceiling_h=float(SPEC['ceiling_height_in']),
    crown_bot=float(SPEC['crown']['bottom_aff_in']),
    crown_h=float(SPEC['crown']['height_in']),
    crown_run=float(SPEC['crown']['net_run_each_side_in']),
    shroud_gap_each=float(SPEC['crown']['shroud_clear_each_side_in']),
    shroud_crown_gap=float(SPEC['crown']['shroud_crown_gap_in']),
    left_cab_w=float(SPEC['left_base_cab_in']),
    range_x0=float(SPEC['range_x0_in']),
    range_x1=float(SPEC['range_x1_in']),
    range_w=float(SPEC['range_opening_in']),
    island_trim_h=float(SPEC['range']['island_trim_h_in']),
    side_trim_above_ctr=float(SPEC['range']['side_trim_above_counter_in']),
    island_trim_top=float(SPEC['range']['island_trim_top_aff_in']),
    backer_low_x0=float(SPEC['backer_board']['lower_range_strip_x0_in']),
    backer_low_x1=float(SPEC['backer_board']['lower_range_strip_x1_in']),
    right_cab_w=float(SPEC['right_base_cab_in']),
    right_scribe_w=float(SPEC['right_scribe_in']),
    right_side_w=float(SPEC['right_side_span_in']),
    counter_h=float(SPEC['counter_height_in']),
    riser_thk=float(SPEC['stone_and_ledge']['riser_thk_in']),
    cap_thk=float(SPEC['stone_and_ledge']['cap_thk_in']),
    cleat_thk=float(SPEC['stone_and_ledge']['cleat_thk_in']),
    block_h=float(SPEC['stone_and_ledge']['blocking_h_in']),
    block_thk=float(SPEC['stone_and_ledge']['blocking_thk_in']),
    backer_nom=float(SPEC['backer_board']['thickness_nom_in']),
    backer_act=float(SPEC['backer_board']['thickness_actual_trade_in']),
    cleats_f1=list(SPEC['stone_and_ledge']['form_1_high_single']['cleat_x_in']),
    cleats_f2=list(SPEC['stone_and_ledge']['form_2_two_sides']['cleat_x_in']),
    cleats_f3=list(SPEC['stone_and_ledge']['form_3_continuous_over_outlets']['cleat_x_in']),
    plate_w=float(SPEC['counter_outlets']['plate_horiz_w_in']),
    plate_h=float(SPEC['counter_outlets']['plate_horiz_h_in']),
    plate_half_h=float(SPEC['counter_outlets']['plate_half_h_horiz_in']),
    rec_abv_lo=float(SPEC['stone_and_ledge']['recommended_height_above_counter_in'][0]),
    rec_abv_hi=float(SPEC['stone_and_ledge']['recommended_height_above_counter_in'][1]),
    rec_aff_lo=float(SPEC['stone_and_ledge']['recommended_height_aff_with_36in_counter_in'][0]),
    rec_aff_hi=float(SPEC['stone_and_ledge']['recommended_height_aff_with_36in_counter_in'][1]),
    # Schematic drawing coordinates ONLY (labelled strictly with owner's recommended range or write-in blanks "____ in."):
    _draw_box_l_x=9.0,
    _draw_box_r_x=57.0,
    _draw_box_z=41.5,
    _draw_f2_cap_bot=43.5,
    _draw_f2_cap_top=44.75,
    _draw_f2_blk_top=48.0,
    _draw_f1_cap_bot=49.5,
    _draw_f1_cap_top=50.75,
    _draw_f1_blk_top=55.5,
    _draw_proj=3.5,
    _draw_cleat_leg=2.5,
    rg_x0=float(SPEC['range']['range_cord_outlet']['x0_in']),
    rg_x1=float(SPEC['range']['range_cord_outlet']['x1_in']),
    rg_y0=float(SPEC['range']['range_cord_outlet']['y0_in']),
    rg_y1=float(SPEC['range']['range_cord_outlet']['y1_in']),
    antitip_x=float(SPEC['range']['antitip_from_south_in']),
    hood_cl=float(SPEC['hood']['centerline_from_south_in']),
    hood_w=float(SPEC['hood']['width_in']),
    hood_canopy_h=float(SPEC['hood']['canopy_h_in']),
    hood_bot_min=float(SPEC['hood']['allowed_bottom_min_aff_in']),
    hood_bot_max=float(SPEC['hood']['allowed_bottom_max_aff_in']),
    hood_target_min=float(SPEC['hood']['mockup_target_min_aff_in']),
    hood_target_max=float(SPEC['hood']['mockup_target_max_aff_in']),
    hood_bot_draw=float(SPEC['hood']['draw_bottom_aff_in']),
    shroud_w=float(SPEC['hood']['shroud_w_in']),
    hd_box_x=float(SPEC['hood']['centerline_from_south_in']),
    hd_box_y0=float(SPEC['hood']['hardwire_box_aff_in'][0]),
    hd_box_y1=float(SPEC['hood']['hardwire_box_aff_in'][1]),
    hood_blk_lo=tuple(SPEC['hood']['lower_blocking_aff_in']),
    hood_blk_hi=tuple(SPEC['hood']['upper_blocking_aff_in']),
    tile_w_nom=float(SPEC['tile']['nom_w_in']),
    tile_h_nom=float(SPEC['tile']['nom_h_in']),
    tile_joint=float(SPEC['tile']['grout_joint_in']),
    tile_pitch=float(SPEC['tile']['course_pitch_in']),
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


HOOD_BAND_TXT = f'{RNG(D["hood_bot_min"], D["hood_bot_max"])} (target {RNG(D["hood_target_min"], D["hood_target_max"])})'
REC_RANGE_TXT = (
    f'{RNG(D["rec_abv_lo"], D["rec_abv_hi"])} above counter '
    f'({RNG(D["rec_aff_lo"], D["rec_aff_hi"])} AFF w/ {IN(36)} counter; measure from actual counter)'
)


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


KIT_FACES = {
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
    """Zero dates and zero revision stamps per scope rule."""
    return (
        '<div class="tb">'
        f'<div class="tb-cell tb-key">{mini_key(sid, face_key)}</div>'
        '<div class="tb-cell tb-main">'
        f'<div class="tb-proj small">{esc(ADDRESS)} · Kitchen West Range Wall</div>'
        f'<div class="tb-title">{esc(title)}</div>'
        f'<div class="tb-sub small">{esc(sub_txt)}</div>'
        '</div>'
        '<div class="tb-cell tb-status">'
        '<div class="tb-st small">Builder Plan · EN · OPEN</div>'
        f'<div class="small">Off subfloor: add about {IN(T_BUILDUP)}</div>'
        f'<div class="tb-hold small">{esc(hold)}</div>'
        '</div>'
        '<div class="tb-cell tb-rev">'
        '<div class="small"><strong>Builder Plan (EN)</strong></div>'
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

def _draw_elev_common(g: Svg, ox: float, oy: float, s: float, form_num: int) -> None:
    """Shared equal-scale West Range Wall elevation helper for:
    form_num=1 (High Single 66-1/4 in. Ledge),
    form_num=2 (Two Side Ledges Over Outlets),
    form_num=3 (Continuous 66-1/4 in. Ledge Right Above Current Outlets)."""
    L, H = D['wall_w'], D['ceiling_h']
    X = lambda x: ox + x * s
    Y = lambda y: oy + (H - y) * s

    bz = D['_draw_box_z']
    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.5)
    g.rect(X(0), Y(H), L * s, (H - D['counter_h']) * s, fill=f'url(#{g.fid}-tile)', stroke=C['stone'], sw=1.0)

    hcl = D['hood_cl']
    sh_w = D['shroud_w']
    hb = D['hood_bot_draw']
    g.rect(X(hcl - sh_w / 2), Y(H), sh_w * s, (H - (hb + D['hood_canopy_h'])) * s,
           fill='#e3e7e9', stroke=C['fg'], sw=1.3)
    g.rect(X(hcl - sh_w / 2), Y(H), sh_w * s, 10.0 * s,
           fill=C['opensoft'], stroke=C['open'], sw=1.2, dash='4 2')
    g.poly([
        (X(hcl - D['hood_w'] / 2), Y(hb)),
        (X(hcl + D['hood_w'] / 2), Y(hb)),
        (X(hcl + D['hood_w'] / 2), Y(hb + 3.25)),
        (X(hcl + sh_w / 2), Y(hb + D['hood_canopy_h'])),
        (X(hcl - sh_w / 2), Y(hb + D['hood_canopy_h'])),
        (X(hcl - D['hood_w'] / 2), Y(hb + 3.25)),
    ], fill='#d5dce0', stroke=C['fg'], sw=1.4)
    g.text(X(hcl), Y(70.5), '30 in. hood', size=11.5, weight=700, anchor='middle', halo=True)
    g.rect(X(hcl - 1.0), Y(86.0), 2.0 * s, 3.0 * s, fill='#ffffff', stroke=C['crimson'], sw=1.2, dash='3 2')

    c_left_end = hcl - sh_w / 2 - D['shroud_gap_each']
    c_right_start = hcl + sh_w / 2 + D['shroud_gap_each']
    g.rect(X(0), Y(H), c_left_end * s, D['crown_h'] * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.rect(X(c_right_start), Y(H), (L - c_right_start) * s, D['crown_h'] * s, fill=C['crownfill'], stroke=C['crown'], sw=1.6)
    g.line(X(c_left_end - 1.5), Y(H), X(c_left_end - 1.5), Y(D['crown_bot']), stroke=C['crown'], sw=1.0)
    g.line(X(c_right_start + 1.5), Y(H), X(c_right_start + 1.5), Y(D['crown_bot']), stroke=C['crown'], sw=1.0)

    if form_num == 1:
        cap_bot, cap_top = D['_draw_f1_cap_bot'], D['_draw_f1_cap_top']
        # Highlight owner's recommended range: 47 to 52 in. AFF (11 to 16 in. above 36 in. counter)
        g.rect(X(0), Y(D['rec_aff_hi']), L * s, (D['rec_aff_hi'] - D['rec_aff_lo']) * s,
               fill=C['opensoft'], stroke=C['open'], sw=1.0, dash='3 2', op=0.55)
        g.line(X(0), Y(D['crown_bot']), X(0), Y(36.0), stroke=C['open'], sw=2.6)
        g.rect(X(0), Y(cap_bot), L * s, (cap_bot - 36.0) * s, fill=C['stonefill'], stroke=C['open'], sw=1.3, dash='5 3', op=0.65)
        g.rect(X(0), Y(cap_top), L * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['open'], sw=1.9)
        g.text(X(33.125), Y(45.2), 'Riser/tile OPEN', size=11.5, weight=700, fill=C['open'], anchor='middle', halo=True)
    elif form_num == 2:
        cap_bot, cap_top = D['_draw_f2_cap_bot'], D['_draw_f2_cap_top']
        g.line(X(0), Y(D['crown_bot']), X(0), Y(cap_top), stroke=C['open'], sw=2.6)
        for x_s, w_s in ((0.0, 18.0), (48.0, 18.25)):
            g.rect(X(x_s), Y(cap_bot), w_s * s, (cap_bot - 36.0) * s, fill=C['stonefill'], stroke=C['primary'], sw=1.5, dash='5 2')
            g.rect(X(x_s), Y(cap_top), w_s * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['primary'], sw=1.9)
        g.text(X(33.125), Y(41.2), 'Tile to 1 in. trim', size=11.5, weight=700, fill=C['primary'], anchor='middle', halo=True)
    else:
        cap_bot, cap_top = D['_draw_f2_cap_bot'], D['_draw_f2_cap_top']
        g.line(X(0), Y(D['crown_bot']), X(0), Y(36.0), stroke=C['open'], sw=2.6)
        g.rect(X(0), Y(cap_bot), L * s, (cap_bot - 36.0) * s, fill=C['stonefill'], stroke=C['lock'], sw=1.4, dash='5 3', op=0.68)
        g.rect(X(0), Y(cap_top), L * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['lock'], sw=1.9)
        g.text(X(33.125), Y(48.8), 'Riser/tile OPEN', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)

    # TWO existing counter outlet boxes drawn HORIZONTAL (owner's preference, to confirm; not lowered)
    for bx_x in (D['_draw_box_l_x'], D['_draw_box_r_x']):
        g.rect(X(bx_x - D['plate_w'] / 2), Y(bz + D['plate_h'] / 2),
               D['plate_w'] * s, D['plate_h'] * s, fill='#f7f3e8', stroke=C['open'], sw=1.6, rx=1.6)

    # Base cabinets (18 in. left + 30 in. range + 18 in. right + 1/4 in. North corner scribe)
    g.rect(X(0), Y(34.75), 18.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.2)
    g.rect(X(0), Y(36.0), 18.0 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.2)
    g.rect(X(18.0), Y(36.375), 30.0 * s, 36.375 * s, fill='#dfe4e6', stroke=C['fg'], sw=1.4)
    g.rect(X(18.0), Y(37.375), 30.0 * s, 1.0 * s, fill='#bac2c6', stroke=C['fg'], sw=1.2)
    g.rect(X(48.0), Y(34.75), 18.0 * s, 34.75 * s, fill=C['cabfill'], stroke=C['cab'], sw=1.2)
    g.rect(X(66.0), Y(34.75), 0.25 * s, 34.75 * s, fill='#ffffff', stroke=C['cab'], sw=0.9)
    g.rect(X(48.0), Y(36.0), 18.25 * s, 1.25 * s, fill=C['stonefill'], stroke=C['fg'], sw=1.2)
    g.rect(X(56.0 - 1.375), Y(16.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.2, dash='3 2')

    g.text(X(33.0), Y(20.0), '30 in. range', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X(33.125), Y(98.5), 'Cloe 2-1/2 by 8', size=11.5, weight=700, fill=C['stone'], anchor='middle', halo=True)

    g.hdim(X(0), X(18.0), Y(0) + 18, IN(18), size=11.5)
    g.hdim(X(18.0), X(48.0), Y(0) + 18, IN(30), size=11.5)
    g.hdim(X(48.0), X(66.25), Y(0) + 18, '18+1/4', size=11.5)


def svg_both_ledge_forms() -> str:
    """Sheet 2: Side-by-side comparison of all THREE spec forms (each stamped OPTION, zero recommendation) at equal scale s = 2.58 px/in."""
    w, h = 1004.0, 444.0
    g = Svg(w, h, 'svg-s2-forms', 'Side-by-side comparison of Form 1 high single ledge, Form 2 two side ledges over outlets, and Form 3 continuous ledge over current outlets')
    s = 2.58
    L, H = D['wall_w'], D['ceiling_h']
    bz = D['_draw_box_z']
    f1_top = D['_draw_f1_cap_top']
    f2_top = D['_draw_f2_cap_top']

    ox1, ox2, ox3, oy = 144.0, 382.0, 620.0, 46.0
    Y = lambda y: oy + (H - y) * s

    # Form 1 — OPTION: High Single Ledge
    g.text(ox1 + L * s / 2, 17, 'FORM 1 — OPTION: High Single', size=11.8, weight=700, fill=C['open'], anchor='middle')
    g.text(ox1 + L * s / 2, 33, '11 to 16 in. above ctr (47 to 52 AFF)', size=11.5, fill=C['muted'], anchor='middle')
    _draw_elev_common(g, ox1, oy, s, form_num=1)
    g.hdim(ox1, ox1 + L * s, Y(0) + 40, f'{IN(66.25)} high ledge', size=11.5, color=C['open'])

    g.line(348, 10, 348, 412, stroke=C['border'], sw=1.1)

    # Form 2 — OPTION: Two Side Pieces Directly Over Outlets
    g.text(ox2 + L * s / 2, 17, 'FORM 2 — OPTION: Two Side Pieces', size=11.8, weight=700, fill=C['primary'], anchor='middle')
    g.text(ox2 + L * s / 2, 33, '18 in. + 18-1/4 in. over outlets', size=11.5, fill=C['muted'], anchor='middle')
    _draw_elev_common(g, ox2, oy, s, form_num=2)
    g.hdim(ox2, ox2 + 18.0 * s, Y(0) + 40, 'Left', size=11.5, color=C['primary'])
    g.hdim(ox2 + 48.0 * s, ox2 + 66.25 * s, Y(0) + 40, 'Right', size=11.5, color=C['primary'])

    g.line(586, 10, 586, 412, stroke=C['border'], sw=1.1)

    # Form 3 — OPTION: Continuous Ledge Right Above Current Outlets
    g.text(ox3 + L * s / 2, 17, 'FORM 3 — OPTION: Continuous Low', size=11.8, weight=700, fill=C['lock'], anchor='middle')
    g.text(ox3 + L * s / 2, 33, '66-1/4 in. right over current outlets', size=11.5, fill=C['muted'], anchor='middle')
    _draw_elev_common(g, ox3, oy, s, form_num=3)
    g.hdim(ox3, ox3 + L * s, Y(0) + 40, f'{IN(66.25)} over outlets', size=11.5, color=C['lock'])

    # Shared Left Vertical Datums
    g.line(ox1 - 7, Y(121.5), ox1, Y(121.5), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 10, Y(121.5) + 3, f'Ceiling {IN(121.5)}', size=11.5, weight=700, anchor='end')
    g.line(ox1 - 7, Y(117.5), ox1, Y(117.5), stroke=C['crown'], sw=1.0)
    g.text(ox1 - 10, Y(117.5) + 10, f'Crown {IN(117.5)}', size=11.5, fill=C['crown'], anchor='end')
    g.line(ox1 - 7, Y(67.5), ox1, Y(67.5), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 10, Y(71.5), 'Hood 66 to 72 in.', size=11.5, anchor='end')
    g.text(ox1 - 10, Y(65.5), '(target 67 to 68 in.)', size=11.5, fill=C['muted'], anchor='end')
    g.line(ox1 - 7, Y(f1_top), ox1, Y(f1_top), stroke=C['open'], sw=1.2)
    g.text(ox1 - 10, Y(f1_top) - 3, '47 to 52 in. AFF', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.text(ox1 - 10, Y(f1_top) + 10, '(write-in ____ in.)', size=11.5, fill=C['open'], anchor='end')
    g.line(ox1 - 7, Y(bz), ox1 + 5, Y(bz), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 10, Y(bz) + 5, 'Boxes: ____ in.', size=11.5, fill=C['fg'], anchor='end')
    g.line(ox1 - 7, Y(36.0), ox1, Y(36.0), stroke=C['fg'], sw=1.0)
    g.text(ox1 - 10, Y(36.0) + 14, f'Counter {IN(36)}', size=11.5, weight=700, anchor='end')

    # Shared Right Vertical Datums
    xr = ox3 + L * s + 7
    g.line(ox3 + L * s, Y(111.5), xr, Y(111.5), stroke=C['crown'], sw=1.0)
    g.text(xr + 4, Y(111.5) + 4, f'Crown {IN(28.3125)} ea.', size=11.5, weight=700, fill=C['crown'])
    g.line(ox3 + L * s, Y(84.5), xr, Y(84.5), stroke=C['crimson'], sw=1.0)
    g.text(xr + 4, Y(84.5) + 4, f'Hood box {RNG(83, 86)}', size=11.5, fill=C['crimson'])
    g.line(ox3 + L * s, Y(f2_top), xr, Y(f2_top), stroke=C['lock'], sw=1.1)
    g.text(xr + 4, Y(f2_top) - 4, 'Forms 2 & 3: ____ in.', size=11.5, weight=700, fill=C['lock'])
    g.text(xr + 4, Y(f2_top) + 10, '(clears current plates)', size=11.5, fill=C['muted'])
    g.line(ox3 + L * s, Y(37.375), xr, Y(37.375), stroke=C['lock'], sw=1.1)
    g.text(xr + 4, Y(37.375) + 6, f'1 in. trim {IN(37.375)}', size=11.5, weight=700, fill=C['lock'])
    g.line(ox3 + L * s, Y(16.0), xr, Y(16.0), stroke=C['primary'], sw=1.0)
    g.text(xr + 4, Y(16.0) + 4, 'Right-cab range GFCI', size=11.5, fill=C['primary'])

    bar_x, bar_y = 144.0, 437.0
    ft5_px = 60.0 * s
    g.rect(bar_x, bar_y - 5, ft5_px, 5, fill=C['fg'])
    for ft in range(1, 5):
        g.line(bar_x + ft * 12 * s, bar_y - 5, bar_x + ft * 12 * s, bar_y, stroke='#ffffff', sw=1.2)
    g.text(bar_x + ft5_px + 8, bar_y - 1, '5 ft scale bar (equal X and Y · 18 in. right cab + 1/4 in. North scribe)', size=11.5, fill=C['muted'])
    return g.render()


def svg_forms_blocking_and_framing() -> str:
    """Sheet 3: Top draws Form 1 (High Single), Form 2 (Two Side Bays Over Outlets), and Form 3 (Continuous Over Current Outlets) blocking rules.
    Bottom draws Open-Stud West Wall Framing & Cable Routing before board."""
    w, h = 558.0, 684.0
    g = Svg(w, h, 'svg-s3-framing', 'Form 1, Form 2, and Form 3 blocking rules and open-stud West wall framing map at equal scale')

    # --- TOP HALF: FORM 1 vs. FORM 2 vs. FORM 3 BLOCKING RULES AT EQUAL SCALE (s = 11.2 px/in) ---
    g.text(14, 18, '1. Blocking & Ledge Rules: Forms 1, 2 & 3 (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 34, 'Boxes stay where found (horiz. to confirm); feed side or below',
           size=11.5, fill=C['muted'])

    s = 11.2
    z_hi, z_lo = 56.5, 38.0
    oy = 56.0
    YZ = lambda z: oy + (z_hi - z) * s

    cols = [
        (16.0, 'Form 1 (OPTION)', C['open'], True, 'Full 2x6 high', '47 to 52 AFF', 'Write-in ____'),
        (202.0, 'Form 2 (OPTION)', C['primary'], False, 'Sides ONLY +2', 'Over plates', '0 range block'),
        (388.0, 'Form 3 (OPTION)', C['lock'], False, 'Full 66-1/4 +2', 'Over plates', 'Boxes NOT low'),
    ]
    for cx, ctitle, ccol, is_high, l1, l2, l3 in cols:
        g.text(cx + 78, 50, ctitle, size=11.5, weight=700, fill=ccol, anchor='middle')
        g.rect(cx, YZ(56.0), 68, (56.0 - z_lo) * s, fill=C['wall'], stroke=C['border'], sw=1.0)
        blk_top = 52.5 if is_high else 49.0
        cap_top = 50.5 if is_high else 44.75
        cap_bot = 49.25 if is_high else 43.5
        g.rect(cx + 4, YZ(blk_top), 60, 5.5 * s, fill=f'url(#{g.fid}-blk)', stroke=ccol, sw=1.4, dash='4 2')
        g.rect(cx, YZ(cap_top), 68, 1.25 * s, fill=C['capfill'], stroke=ccol, sw=1.7)
        g.line(cx, YZ(cap_bot), cx + 68, YZ(cap_bot), stroke=C['steel'], sw=2.1)
        pw = D['plate_w'] * s
        ph = D['plate_h'] * s
        g.rect(cx + 34 - pw / 2, YZ(41.5 + D['plate_h'] / 2), pw, ph,
               fill='#f7f3e8', stroke=C['open'], sw=1.6, rx=2)
        g.line(cx + 34, YZ(38.2), cx + 34, YZ(41.5 - D['plate_h'] / 2), stroke=C['yellowwire'], sw=2.0, dash='4 2')

        tx = cx + 72
        g.text(tx, YZ(53.0) + 4, l1, size=11.5, weight=700, fill=ccol)
        g.text(tx, YZ(49.2) + 4, '____ in.', size=11.5, fill=C['woodstroke'])
        g.text(tx, YZ(45.4) + 4, l2, size=11.5, weight=700, fill=ccol)
        g.text(tx, YZ(41.6) + 4, 'Box: ____', size=11.5, weight=700)
        g.text(tx, YZ(38.6) + 4, l3, size=11.5, fill=C['muted'])

    g.line(192, 42, 192, 274, stroke=C['border'], sw=1.0)
    g.line(378, 42, 378, 274, stroke=C['border'], sw=1.0)

    # --- BOTTOM HALF: OPEN-STUD WEST WALL FRAMING & ROUGH-IN (s2 = 2.6 px/in, equal X and Y scale) ---
    g.line(14, 286, 544, 286, stroke=C['border'], sw=1.2)
    g.text(14, 306, '2. Open-Stud West Wall Framing & Cable Routing (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])

    s2 = 2.6
    L, H = D['wall_w'], D['ceiling_h']
    ox2, oy2 = 178.0, 322.0
    X2 = lambda x: ox2 + x * s2
    Y2 = lambda y: oy2 + (H - y) * s2

    bz = D['_draw_box_z']
    g.rect(X2(0), Y2(H), L * s2, H * s2, fill='#fcfaf5', stroke=C['fg'], sw=1.4)
    for sx in (0.75, 16.0, 27.5, 38.75, 50.5, 65.5):
        g.rect(X2(sx - 0.75), Y2(H - 1.5), 1.5 * s2, (H - 3.0) * s2, fill=C['wood'], stroke='#cbb799', sw=0.8)

    g.rect(X2(24.0), Y2(H + 1.5), 18.0 * s2, 1.5 * s2, fill=f'url(#{g.fid}-blk)', stroke=C['crown'], sw=1.3)
    for y0, y1 in (D['hood_blk_lo'], D['hood_blk_hi']):
        g.rect(X2(16.75), Y2(y1), 10.0 * s2, (y1 - y0) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.2)
        g.rect(X2(39.5), Y2(y1), 10.25 * s2, (y1 - y0) * s2, fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.2)
    g.circle(X2(D['hood_cl']), Y2(114.0), 3.0 * s2, fill='#eef3f5', stroke=C['primary'], sw=1.3)
    g.rect(X2(D['hd_box_x'] - 1.0), Y2(86.0), 2.0 * s2, 3.0 * s2, fill='#ffffff', stroke=C['crimson'], sw=1.4)

    # Form 1 continuous high 2x6 blocking (dashed orange band across full 66-1/4 in.)
    g.rect(X2(1.5), Y2(D['_draw_f1_blk_top']), 63.25 * s2, D['block_h'] * s2,
           fill=C['opensoft'], stroke=C['open'], sw=1.5, dash='4 2')
    # Form 2 side-bay 2x6 blocking (~2 in. above outlets) + Form 3 center bridge across range bay
    g.rect(X2(1.5), Y2(D['_draw_f2_blk_top']), 16.5 * s2, D['block_h'] * s2,
           fill=f'url(#{g.fid}-blk)', stroke=C['primary'], sw=1.5)
    g.rect(X2(18.0), Y2(D['_draw_f2_blk_top']), 30.0 * s2, D['block_h'] * s2,
           fill=C['locksoft'], stroke=C['lock'], sw=1.5, dash='4 2')
    g.rect(X2(48.0), Y2(D['_draw_f2_blk_top']), 16.75 * s2, D['block_h'] * s2,
           fill=f'url(#{g.fid}-blk)', stroke=C['primary'], sw=1.5)

    # Cables routed from side/below so NO cable crosses ANY blocking band
    g.poly([(X2(0.6), Y2(120.0)), (X2(0.6), Y2(bz - 3.2)), (X2(9.0), Y2(bz - 3.2)), (X2(9.0), Y2(bz - 1.2))],
           stroke=C['yellowwire'], sw=1.9, dash='4 2', close=False)
    g.poly([(X2(9.0), Y2(bz - 3.2)), (X2(57.0), Y2(bz - 3.2)), (X2(57.0), Y2(bz - 1.2))],
           stroke=C['yellowwire'], sw=1.9, dash='4 2', close=False)
    g.poly([(X2(64.8), Y2(120.0)), (X2(64.8), Y2(16.0)), (X2(57.4), Y2(16.0))],
           stroke=C['primary'], sw=1.8, dash='3 2', close=False)
    g.line(X2(43.5), Y2(120.0), X2(43.5), Y2(12.0), stroke='#4a5559', sw=2.3)
    g.rect(X2(43.5 - 2.3), Y2(12.0 + 2.3), 4.6 * s2, 4.6 * s2, fill='#e4e8ea', stroke='#2c3539', sw=1.4)

    for bx_x in (D['_draw_box_l_x'], D['_draw_box_r_x']):
        g.rect(X2(bx_x - 1.875), Y2(bz + 1.125), 3.75 * s2, 2.25 * s2, fill='#ffffff', stroke=C['open'], sw=1.7)
    g.rect(X2(56.0 - 1.375), Y2(16.0 + 2.25), 2.75 * s2, 4.5 * s2, fill='#ffffff', stroke=C['primary'], sw=1.5)
    g.circle(X2(12.0), Y2(11.0), 3.8, fill=C['opensoft'], stroke=C['open'], sw=1.4)
    g.rect(X2(D['antitip_x'] - 2.0), Y2(4.0), 4.0 * s2, 4.0 * s2, fill='none', stroke=C['crimson'], sw=1.3, dash='3 2')

    lx = ox2 - 8
    g.text(lx, Y2(113.0), '2x4 crown & hood 2x6', size=11.5, weight=700, anchor='end')
    g.text(lx, Y2(106.5), '68 to 86 & 104 to 121-1/2', size=11.5, fill=C['muted'], anchor='end')
    g.text(lx, Y2(61.5), 'Form 1 high 2x6 (OPT):', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.text(lx, Y2(55.0), 'full 66-1/4 in. ____ in.', size=11.5, fill=C['open'], anchor='end')
    g.text(lx, Y2(46.0), 'Form 2 side 2x6 (OPT)', size=11.5, weight=700, fill=C['primary'], anchor='end')
    g.text(lx, Y2(39.0), 'Left horiz. box: ____ in.', size=11.5, weight=700, fill=C['fg'], anchor='end')
    g.text(lx, Y2(15.0), 'Left gas + 25-3/4 anti-tip', size=11.5, fill=C['crimson'], anchor='end')

    rx = X2(L) + 8
    g.text(rx, Y2(113.0), '8 to 10 in. duct bay', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y2(85.0), 'Hood box 83 to 86 in.', size=11.5, weight=700, fill=C['crimson'])
    g.text(rx, Y2(55.0), 'Form 3 center 2x6 (OPT):', size=11.5, weight=700, fill=C['lock'])
    g.text(rx, Y2(48.5), 'bridges full 66-1/4 in.', size=11.5, fill=C['lock'])
    g.text(rx, Y2(39.0), 'Right horiz. box: ____ in.', size=11.5, weight=700, fill=C['fg'])
    g.text(rx, Y2(21.0), 'Range GFCI 12 to 20 in.', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y2(8.0), 'Empty 1 in. EMT + box', size=11.5, weight=700)

    g.hdim(X2(0), X2(L), Y2(0) + 18, f'{IN(66.25)} open-stud wall', size=11.5)
    g.text(X2(L / 2), Y2(0) + 35, 'Blocking height NOT final — pick form & tape both boxes before board',
           size=11.5, fill=C['crimson'], weight=700, anchor='middle')
    return g.render()


def svg_riser_ledge_section() -> str:
    """Sheet 4: Universal equal-scale shop section holding at ANY chosen height & depth (depth write-in OPEN),
    plus equal-scale horizontal counter outlet detail (owner's preference, to confirm)."""
    w, h = 532.0, 692.0
    g = Svg(w, h, 'svg-s4-section', 'Universal vertical cross-section through rodded stone cap, steel L-cleat, stone riser or tile, and horizontal outlet')

    s = 18.8
    ox = 210.0
    r_hi, r_lo = 6.2, -5.4
    top = 72.0
    X = lambda d: ox + d * s
    Y = lambda r: top + (r_hi - r) * s

    g.text(14, 20, '1. Universal Section Through Cap, Cleat & Wall (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 36, 'Holds at any chosen height & depth; projection is a field write-in', size=11.5, fill=C['open'])

    g.rect(X(-3.5), Y(r_hi), 3.5 * s, (r_hi - r_lo) * s, fill='#f8f3e8', stroke=C['ctx'], sw=1.1)
    g.rect(X(-1.5), Y(6.0), 1.5 * s, 5.5 * s, fill=f'url(#{g.fid}-blk)', stroke=C['woodstroke'], sw=1.6)

    g.circle(X(-2.45), Y(-3.7), 0.35 * s, fill='#fff6cc', stroke=C['yellowwire'], sw=1.5)
    g.circle(X(-2.5), Y(2.8), 0.58 * s, fill='#e4e8ea', stroke='#2c3539', sw=1.4)
    g.rect(X(-0.08), Y(-4.3), 0.08 * s, 1.3 * s, fill=C['crimson'])

    bkr = 0.5
    g.rect(X(0), Y(r_hi), bkr * s, (r_hi - 2.375) * s, fill='#d8dcd9', stroke=C['fg'], sw=1.2)
    g.rect(X(0.25), Y(2.375), 0.25 * s, 2.0 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(X(0), Y(0.375), bkr * s, (0.375 - r_lo) * s, fill='#d8dcd9', stroke=C['fg'], sw=1.2)

    g.poly([
        (X(0), Y(2.375)),
        (X(0.25), Y(2.375)),
        (X(0.25), Y(0.375)),
        (X(bkr + D['_draw_cleat_leg']), Y(0.375)),
        (X(bkr + D['_draw_cleat_leg']), Y(0.125)),
        (X(0), Y(0.125)),
    ], fill=C['steel'], stroke='#000000', sw=1.2)
    g.line(X(0.25), Y(1.45), X(-1.25), Y(1.45), stroke=C['crimson'], sw=2.4)

    # Lower finish below cleat: 3/4 in. stone riser (Form 2, or Form 1 w/ riser; or tile under floating Form 1)
    g.rect(X(bkr), Y(0.125), D['riser_thk'] * s, (0.125 - r_lo) * s, fill=C['stonefill'], stroke=C['stone'], sw=1.6)
    g.rect(X(-2.0), Y(-0.35), 2.0 * s, 2.4 * s, fill='#ffffff', stroke=C['fg'], sw=1.4)
    g.rect(X(0.0), Y(-0.35), (bkr + D['riser_thk']) * s, 2.4 * s, fill='#eef3f6', stroke=C['primary'], sw=1.3)
    g.rect(X(bkr + D['riser_thk']), Y(0.0), 0.16 * s, 3.0 * s, fill='#f7f3e8', stroke=C['open'], sw=1.6)

    g.rect(X(bkr), Y(1.625), D['_draw_proj'] * s, D['cap_thk'] * s, fill=C['capfill'], stroke=C['fg'], sw=1.8)
    g.rect(X(bkr + 1.4), Y(0.75), 1.3 * s, 0.25 * s, fill='#555e63', stroke='#1d2326', sw=0.9)
    g.rect(X(bkr + 0.08), Y(r_hi), 0.35 * s, (r_hi - 1.75) * s, fill=C['tilefill'], stroke=C['stone'], sw=1.3)

    lx = X(-3.5) - 10
    g.line(X(-1.5), Y(4.6), lx + 4, Y(4.6), stroke=C['woodstroke'], sw=1.0)
    g.text(lx, Y(4.9), '2x6 wood block', size=11.5, weight=700, fill=C['woodstroke'], anchor='end')
    g.text(lx, Y(4.05), '____ to ____ in.', size=11.5, fill=C['open'], anchor='end')

    g.line(X(-2.5), Y(2.8), lx + 4, Y(2.7), stroke='#2c3539', sw=1.0)
    g.text(lx, Y(2.85), '2 in. rear gap:', size=11.5, weight=700, anchor='end')
    g.text(lx, Y(2.0), '1 in. EMT clear', size=11.5, fill=C['muted'], anchor='end')

    g.line(X(-1.25), Y(1.45), lx + 4, Y(0.75), stroke=C['crimson'], sw=1.0)
    g.text(lx, Y(0.9), '1-1/2 in. max screw', size=11.5, weight=700, fill=C['crimson'], anchor='end')

    g.line(X(-2.0), Y(-1.4), lx + 4, Y(-1.4), stroke=C['fg'], sw=1.0)
    g.text(lx, Y(-1.2), 'Horiz. box center', size=11.5, weight=700, anchor='end')
    g.text(lx, Y(-2.05), 'Tape: ____ in.', size=11.5, fill=C['crimson'], anchor='end')

    g.line(X(-2.45), Y(-3.7), lx + 4, Y(-3.7), stroke=C['yellowwire'], sw=1.0)
    g.text(lx, Y(-3.55), 'Feed side or below', size=11.5, weight=700, fill='#8a6500', anchor='end')
    g.text(lx, Y(-4.4), '(no cable on block)', size=11.5, fill='#8a6500', anchor='end')

    # Depth printed strictly as an OPEN write-in!
    g.hdim(X(bkr), X(bkr + D['_draw_proj']), Y(r_hi) - 10, 'Depth: ____ in. (OPEN)', size=11.5, color=C['open'])
    g.hdim(X(bkr + D['riser_thk']), X(bkr + D['_draw_proj']), Y(1.625) - 16, 'Lip: ____', size=11.5, color=C['open'])

    rx = X(bkr + D['_draw_proj']) + 16
    g.line(X(bkr + 0.43), Y(4.4), rx - 4, Y(4.6), stroke=C['stone'], sw=1.0)
    g.text(rx, Y(4.7), 'Cloe tile + 1/8 in. silicone', size=11.5, weight=700, fill=C['stone'])

    g.line(X(bkr + D['_draw_proj']), Y(1.2), rx - 4, Y(2.5), stroke=C['fg'], sw=1.0)
    g.text(rx, Y(2.7), f'{IN(1.25)} rodded cap: ____ in.', size=11.5, weight=700)
    g.text(rx, Y(1.85), 'High-temp 100% silicone', size=11.5, fill=C['lock'], weight=700)

    g.line(X(bkr + D['_draw_cleat_leg']), Y(0.32), rx - 4, Y(0.32), stroke=C['steel'], sw=1.1)
    g.text(rx, Y(0.5), f'{IN(0.25)} steel L-cleat: ____ in.', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y(-0.35), '(Leg ~1 in. shy of depth)', size=11.5, fill=C['muted'])

    g.line(X(bkr + D['riser_thk'] + 0.16), Y(-2.2), rx - 4, Y(-2.1), stroke=C['fg'], sw=1.0)
    g.text(rx, Y(-1.95), 'Cover plate: ____ in. top', size=11.5, weight=700)
    g.text(rx, Y(-2.8), 'Flush depth ring (CEC 314.20)', size=11.5, fill=C['muted'])

    g.line(X(bkr + D['riser_thk']), Y(-4.1), rx - 4, Y(-4.1), stroke=C['stone'], sw=1.0)
    g.text(rx, Y(-3.95), f'{IN(0.75)} riser (or tile if high)', size=11.5, weight=700, fill=C['open'])
    g.text(rx, Y(-4.8), '1/2 in. backer: floor-up at range', size=11.5, fill=C['lock'], weight=700)

    # --- BOTTOM HALF: FACE-ON HORIZONTAL COUNTER OUTLET DETAIL ---
    g.line(14, 362, 518, 362, stroke=C['border'], sw=1.2)
    g.text(14, 384, '2. Horizontal Counter Outlets (Owner Preference, to Confirm)',
           size=12.0, weight=700, fill=C['open'])

    s2 = 11.5
    fx0 = 28.0
    z2_hi = 46.2
    fy0 = 412.0
    FX = lambda x: fx0 + x * s2
    FY = lambda z: fy0 + (z2_hi - z) * s2

    span_w = 18.0
    g.rect(FX(0), FY(44.75), span_w * s2, 1.25 * s2, fill=C['capfill'], stroke=C['open'], sw=1.6)
    g.rect(FX(0), FY(43.5), span_w * s2, 7.5 * s2, fill=C['stonefill'], stroke=C['open'], sw=1.4, dash='4 2')
    g.rect(FX(0), FY(36.0), span_w * s2, 1.25 * s2, fill='#dcd6ca', stroke=C['fg'], sw=1.4)

    g.rect(FX(9.0 - D['plate_w'] / 2), FY(41.5 + D['plate_h'] / 2),
           D['plate_w'] * s2, D['plate_h'] * s2, fill='#f7f3e8', stroke=C['open'], sw=1.8, rx=2)
    g.rect(FX(9.0 - 1.3), FY(41.5 + 0.65), 2.6 * s2, 1.3 * s2, fill='#ffffff', stroke=C['fg'], sw=1.0)

    g.hdim(FX(0), FX(9.0), FY(34.75) + 20, 'Step: ____ in.', size=11.5, below=True, color=C['crimson'])
    g.hdim(FX(0), FX(18.0), FY(34.75) + 46, f'{IN(18)} side counter bay', size=11.5, below=True)

    rx2 = 250.0
    face_notes = [
        ('• Both counter boxes stay on West wall', True, C['lock']),
        ('  (1 over left counter, 1 over right).', False, C['fg']),
        ('• Horizontal: owner preference, to confirm', True, C['open']),
        (f'  (plate {IN(4.6875)} wide by {IN(2.9375)} tall;', False, C['fg']),
        ('  plate top: box center + 1-1/2 in.).', False, C['fg']),
        ('• Write in on site for EACH box:', True, C['crimson']),
        ('  distance from South step ____ in.', False, C['crimson']),
        ('  box center ____ in. · plate top ____ in.', False, C['crimson']),
        ('• Forms 2 & 3 clear current plate tops.', False, C['primary']),
    ]
    for idx, (nt, bld, col) in enumerate(face_notes):
        g.text(rx2, 422 + idx * 22, nt, size=11.5, weight=700 if bld else None, fill=col)
    return g.render()


def svg_wall_board_map() -> str:
    """Sheet 5: Equal-scale face-on Wall Board Map (SETTLED floor-up 1/2 in. cement backer behind range + ~3 in. each side,
    full width 36 to 117-1/2 in. crown line, 1/2 in. drywall below counter behind base cabinets) + horizontal section below 36 in."""
    w, h = 532.0, 684.0
    g = Svg(w, h, 'svg-s5-boardmap', 'West wall board map showing floor-up cement backer behind range and drywall behind base cabinets')

    g.text(14, 20, '1. Face-On Wall Board Elevation (SETTLED, Equal Scale)',
           size=12.0, weight=700, fill=C['lock'])
    g.text(14, 36, '1/2 in. cement backer runs from floor up behind range + ~3 in. each side',
           size=11.5, fill=C['muted'])

    s = 2.85
    L, H = D['wall_w'], D['ceiling_h']
    ox, oy = 172.0, 52.0
    X = lambda x: ox + x * s
    Y = lambda y: oy + (H - y) * s

    g.rect(X(0), Y(H), L * s, H * s, fill=C['wall'], stroke=C['fg'], sw=1.5)

    bx0, bx1 = D['backer_low_x0'], D['backer_low_x1']
    g.rect(X(0), Y(36.0), bx0 * s, 36.0 * s, fill='#eef3f6', stroke=C['primary'], sw=1.4)
    g.rect(X(bx1), Y(36.0), (L - bx1) * s, 36.0 * s, fill='#eef3f6', stroke=C['primary'], sw=1.4)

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

    g.line(X(18.0), Y(36.0), X(18.0), Y(0), stroke=C['fg'], sw=1.2, dash='4 3')
    g.line(X(48.0), Y(36.0), X(48.0), Y(0), stroke=C['fg'], sw=1.2, dash='4 3')
    g.line(X(0), Y(36.0), X(L), Y(36.0), stroke=C['fg'], sw=1.1, dash='5 3')
    g.rect(X(18.0), Y(37.375), 30.0 * s, 1.0 * s, fill='#bac2c6', stroke=C['fg'], sw=1.1)

    bz = D['_draw_box_z']
    g.circle(X(D['hood_cl']), Y(114.0), 3.0 * s, fill='#ffffff', stroke=C['primary'], sw=1.3)
    g.rect(X(D['hd_box_x'] - 1.0), Y(86.0), 2.0 * s, 3.0 * s, fill='#ffffff', stroke=C['crimson'], sw=1.3)
    for bx_x in (D['_draw_box_l_x'], D['_draw_box_r_x']):
        g.rect(X(bx_x - 1.875), Y(bz + 1.125), 3.75 * s, 2.25 * s, fill='#ffffff', stroke=C['open'], sw=1.5)
    g.rect(X(43.5 - 2.3), Y(12.0 + 2.3), 4.6 * s, 4.6 * s, fill='#ffffff', stroke=C['steel'], sw=1.3)
    g.rect(X(56.0 - 1.375), Y(16.0 + 2.25), 2.75 * s, 4.5 * s, fill='#ffffff', stroke=C['primary'], sw=1.3)
    g.circle(X(12.0), Y(11.0), 3.4, fill='#ffffff', stroke=C['open'], sw=1.3)

    g.text(X(33.125), Y(98.0), '1/2 in. Cement Backer', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(90.5), '(full width 36 to 117-1/2 in.)', size=11.5, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(24.0), 'Floor-up backer', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X(33.125), Y(17.5), '(30 in. + ~3 in. ea.)', size=11.5, fill=C['lock'], anchor='middle', halo=True)

    lx = ox - 10
    g.line(ox - 6, Y(121.5), ox, Y(121.5), stroke=C['fg'], sw=1.0)
    g.text(lx, Y(121.5) + 4, f'Ceiling {IN(121.5)}', size=11.5, weight=700, anchor='end')
    g.line(ox - 6, Y(bz), ox + 7 * s, Y(bz), stroke=C['open'], sw=1.0)
    g.text(lx, Y(42.5), 'Left box cutout', size=11.5, weight=700, fill=C['open'], anchor='end')
    g.line(ox - 6, Y(36.0), ox, Y(36.0), stroke=C['fg'], sw=1.0)
    g.text(lx, Y(34.0), f'Counter {IN(36)}', size=11.5, weight=700, anchor='end')
    g.text(lx, Y(18.0), '1/2 in. drywall', size=11.5, weight=700, fill=C['primary'], anchor='end')
    g.text(lx, Y(11.5), 'behind left base', size=11.5, fill=C['primary'], anchor='end')

    rx = X(L) + 10
    g.text(rx, Y(85.0), 'Hood box cutout', size=11.5, weight=700, fill=C['crimson'])
    g.text(rx, Y(42.5), 'Right box cutout', size=11.5, weight=700, fill=C['open'])
    g.text(rx, Y(34.5), '1 in. island trim', size=11.5, weight=700, fill=C['lock'])
    g.text(rx, Y(18.0), '1/2 in. drywall', size=11.5, weight=700, fill=C['primary'])
    g.text(rx, Y(11.5), 'behind right base', size=11.5, fill=C['primary'])

    g.hdim(X(0), X(bx0), Y(0) + 18, IN(15), size=11.5, color=C['primary'])
    g.hdim(X(bx0), X(bx1), Y(0) + 18, f'{IN(36)} backer', size=11.5, color=C['lock'])
    g.hdim(X(bx1), X(L), Y(0) + 18, IN(15.25), size=11.5, color=C['primary'])

    g.line(14, 434, 518, 434, stroke=C['border'], sw=1.2)
    g.text(14, 456, '2. Top-Down Plan Section Below 36 in. Counter (Equal Scale)',
           size=12.0, weight=700, fill=C['primary'])
    g.text(14, 472, 'Seams hide ~3 in. behind left & right base cabinets; direct to studs',
           size=11.5, fill=C['muted'])

    s2 = 6.2
    ox2, oy2 = 60.0, 502.0
    X2 = lambda x: ox2 + x * s2
    Y2 = lambda d: oy2 + d * s2

    g.rect(X2(0), Y2(0), L * s2, 3.5 * s2, fill='#f8f3e8', stroke=C['ctx'], sw=1.1)
    for sx in (0.75, 15.0, 27.5, 38.75, 51.0, 65.5):
        g.rect(X2(sx - 0.75), Y2(0), 1.5 * s2, 3.5 * s2, fill=C['wood'], stroke=C['woodstroke'], sw=1.0)

    g.rect(X2(0), Y2(3.5), bx0 * s2, 0.5 * s2, fill='#eef3f6', stroke=C['primary'], sw=1.4)
    g.rect(X2(bx0), Y2(3.5), (bx1 - bx0) * s2, 0.5 * s2, fill='#dfe8e1', stroke=C['lock'], sw=1.8)
    g.rect(X2(bx1), Y2(3.5), (L - bx1) * s2, 0.5 * s2, fill='#eef3f6', stroke=C['primary'], sw=1.4)

    cab_show_d = 13.5
    g.rect(X2(0), Y2(4.0), 18.0 * s2, cab_show_d * s2, fill=C['cabfill'], stroke=C['cab'], sw=1.3)
    g.rect(X2(18.0), Y2(4.0), 30.0 * s2, cab_show_d * s2, fill='#dfe4e6', stroke=C['fg'], sw=1.5)
    g.rect(X2(48.0), Y2(4.0), 18.0 * s2, cab_show_d * s2, fill=C['cabfill'], stroke=C['cab'], sw=1.3)
    g.rect(X2(66.0), Y2(4.0), 0.25 * s2, cab_show_d * s2, fill='#ffffff', stroke=C['cab'], sw=0.9)

    g.text(X2(9.0), Y2(9.2), 'Left 18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(9.0), Y2(11.8), '(drywall behind)', size=11.5, fill=C['primary'], anchor='middle', halo=True)
    g.text(X2(33.0), Y2(8.8), '30 in. gas range (1 in. trim)', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(33.0), Y2(11.6), '1/2 in. backer (+3 in. ea.)', size=11.5, weight=700, fill=C['lock'], anchor='middle', halo=True)
    g.text(X2(57.0), Y2(9.2), 'Right 18 in. base', size=11.5, weight=700, anchor='middle', halo=True)
    g.text(X2(57.0), Y2(11.8), '(+1/4 in. scribe)', size=11.5, fill=C['primary'], anchor='middle', halo=True)

    g.hdim(X2(15.0), X2(18.0), Y2(17.5) + 18, '3 in. lap', size=11.5, color=C['lock'])
    g.hdim(X2(18.0), X2(48.0), Y2(17.5) + 18, f'{IN(30)} range bay', size=11.5)
    g.hdim(X2(48.0), X2(51.0), Y2(17.5) + 18, '3 in. lap', size=11.5, color=C['lock'])
    return g.render()


def svg_tile_courses_and_crown() -> str:
    """Sheet 6 top: Tile course pitch, centered running bond, and 4 in. painted crown returns at 8-5/8 in. shroud."""
    w, h = 548.0, 382.0
    g = Svg(w, h, 'svg-s6-tilecrown', 'Tile course layout and 4 in. painted crown returns at 8-5/8 in. hood shroud')

    g.text(14, 18, '1. Cloe Tile Courses & 4 in. Painted Crown Returns (Equal Scale)',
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
    for c_idx in range(5):
        cz = 109.5 + c_idx * D['tile_pitch']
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
    r2_top = 8.0
    Y2 = lambda r: oy2 + (r2_top - r) * s
    g.rect(X(x0_dom), Y2(8.0), dom_w * s, (8.0 - 0.125) * s, fill=C['tilefill'], stroke=C['stone'], sw=1.0)
    for c_idx in range(1, 4):
        cr = 0.125 + c_idx * D['tile_pitch']
        if cr <= 8.0:
            g.line(X(x0_dom), Y2(cr), X(x0_dom + dom_w), Y2(cr), stroke='#c5beb0', sw=0.9)
    for c_idx in range(0, 3):
        cr0 = 0.125 + c_idx * D['tile_pitch']
        cr1 = min(8.0, cr0 + D['tile_pitch'])
        off = 4.0 if (c_idx % 2) else 0.0
        for jx in range(16, 52, 8):
            vx = jx + off + 1.125
            if x0_dom < vx < x0_dom + dom_w:
                g.line(X(vx), Y2(cr1), X(vx), Y2(cr0), stroke='#c5beb0', sw=0.8)

    g.rect(X(x0_dom), Y2(0.0), dom_w * s, 1.25 * s, fill=C['capfill'], stroke=C['open'], sw=1.7)
    g.text(X(hcl), Y2(-3.2), 'Cap top (____ in.) + 1/8 in. silicone', size=11.5, weight=700, anchor='middle')

    g.line(246, 36, 246, 344, stroke=C['border'], sw=1.1)

    rx = 258.0
    lines = [
        ('Course Arithmetic (From Taped Cap Top):', True, C['primary']),
        (f'• Tile: Cloe Creme {IN(2.5)} by {IN(8)} (SETTLED)', True, C['lock']),
        (f'• Grout joint: {IN(0.0625)} ({IN(2.5625)} pitch)', False, C['fg']),
        (f'• Top of tile field: {IN(117.5)} crown bot.', True, C['crown']),
        ('• Field height: 117-1/2 in. minus', False, C['open']),
        ('  measured cap top (____ in.) gives ____ in.', False, C['open']),
        ('• Courses: Field height divided by', False, C['fg']),
        ('  2-9/16 in. pitch gives ____ courses.', False, C['fg']),
        ('• Form 2 behind range: Cloe tile runs', False, C['primary']),
        ('  down to 37-3/8 in. low island trim.', False, C['primary']),
        (f'• Inside {IN(9.625)} shroud gap: tile runs', False, C['fg']),
        (f'  full height to {IN(121.5)} ceiling.', False, C['fg']),
        ('• Seal cut crown faces: 2 coats shellac.', True, C['open']),
    ]
    for idx, (txt, bld, col) in enumerate(lines):
        g.text(rx, 50 + idx * 22.5, txt, size=11.5, weight=700 if bld else None, fill=col)

    g.text(14, 366, 'Dry-stack 10 tiles with spacers on site once stone cap top is set.',
           size=11.5, fill=C['muted'])
    return g.render()


def svg_tile_corners() -> str:
    """Sheet 6 bottom: Enlarged equal-scale (s = 20 px/in) horizontal corner details (Left OPEN with zero recommendation, Right SETTLED)."""
    w, h = 548.0, 302.0
    g = Svg(w, h, 'svg-s6-corners', 'Enlarged plan details of South outside step corner and North inside corner')
    s = 20.0

    g.line(316, 12, 316, 290, stroke=C['border'], sw=1.2)

    g.text(14, 20, '2A. Left Outside Step Corner (0 in. — OPEN)', size=12.0, weight=700, fill=C['open'])
    g.text(14, 36, 'Ceramic or wood only — no metal trim anywhere', size=11.5, fill=C['muted'])

    ox1, oy1 = 56.0, 86.0
    g.text(14, 58, 'OPTION: 1/2 by 8 Ceramic Tile Edge Piece (Jolly)', size=11.5, weight=700, fill=C['open'])
    g.rect(ox1, oy1, 3.5 * s, 2.2 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.2)
    g.rect(ox1 - 0.5 * s, oy1, 0.5 * s, 2.2 * s, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(ox1, oy1 - 0.5 * s, 3.5 * s, 0.5 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(ox1 + 0.5 * s, oy1 - 0.88 * s, 3.0 * s, 0.38 * s, fill=C['tilefill'], stroke=C['stone'], sw=1.4)
    g.rect(ox1, oy1 - 0.88 * s, 0.5 * s, 0.38 * s, fill=C['opensoft'], stroke=C['open'], sw=1.8)
    g.text(ox1 + 4.0 * s, oy1 - 0.3 * s, '1/2 by 8 Jolly piece', size=11.5, weight=700, fill=C['open'])
    g.text(ox1 + 4.0 * s, oy1 + 0.55 * s, '(12 pieces to order)', size=11.5, fill=C['muted'])
    g.text(ox1 + 4.0 * s, oy1 + 1.4 * s, 'Step return drywall', size=11.5, fill=C['muted'])

    ox2, oy2 = 56.0, 216.0
    g.text(14, 188, 'OPTION: Painted Solid-Wood Corner Trim', size=11.5, weight=700, fill=C['open'])
    g.rect(ox2, oy2, 3.5 * s, 2.2 * s, fill=C['wood'], stroke=C['woodstroke'], sw=1.2)
    g.rect(ox2 - 0.5 * s, oy2, 0.5 * s, 2.2 * s, fill='#eceee9', stroke=C['fg'], sw=1.1)
    g.rect(ox2, oy2 - 0.5 * s, 3.5 * s, 0.5 * s, fill='#d8dcd9', stroke=C['fg'], sw=1.1)
    g.rect(ox2 + 0.75 * s, oy2 - 0.88 * s, 2.75 * s, 0.38 * s, fill=C['tilefill'], stroke=C['stone'], sw=1.4)
    g.rect(ox2 - 0.5 * s, oy2 - 0.95 * s, 1.18 * s, 0.95 * s, fill=C['opensoft'], stroke=C['open'], sw=1.7)
    g.text(ox2 + 4.0 * s, oy2 - 0.3 * s, 'Painted solid wood', size=11.5, weight=700, fill=C['open'])
    g.text(ox2 + 4.0 * s, oy2 + 0.55 * s, '+ 1/8 in. silicone seam', size=11.5, fill=C['muted'])

    g.text(328, 20, '2B. Right Inside Corner (66-1/4 in.)', size=12.0, weight=700, fill=C['lock'])
    g.text(328, 36, 'Settled: 100% silicone joint only', size=11.5, fill=C['muted'])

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
# STYLESHEET & 7-SHEET HTML ASSEMBLY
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
.grid-s6 {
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
  font-size: 13.6pt;
  font-weight: 800;
  line-height: 1.15;
  margin: 0 0 4px;
  color: var(--primary);
}
h2 {
  font-size: 10.5pt;
  font-weight: 700;
  line-height: 1.18;
  margin: 4px 0 4px;
  padding-bottom: 2px;
  border-bottom: 1.5px solid var(--primary);
  color: var(--primary);
}
h2:first-child { margin-top: 0; }
p {
  font-size: 9.2pt;
  line-height: 1.21;
  margin: 0 0 4px;
}
ul, ol {
  margin: 0 0 5px;
  padding-left: 17px;
}
li {
  font-size: 9.1pt;
  line-height: 1.19;
  margin-bottom: 2px;
}
ul.m {
  margin: 2px 0 4px;
  padding-left: 16px;
}
ul.m li {
  font-size: 9pt;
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
  font-size: 9.4pt;
  font-weight: 700;
  margin-bottom: 2px;
}
.note {
  font-size: 9pt;
  line-height: 1.18;
  margin-bottom: 2px;
}
.note:last-child { margin-bottom: 0; }
.small, .caption {
  font-size: 8.7pt;
  line-height: 1.17;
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
  padding: 2.1px 5px;
  font-size: 8.95pt;
  line-height: 1.15;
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
        ('Sheet 1', 'Range wall ledge: 3 options, work order & key',
         'Form 1 high single · Form 2 two sides · Form 3 continuous over outlets',
         'Pick form & tape boxes first', 'Overview and key', 'KW_RNG'),
        ('Sheet 2', 'Ledge options: Forms 1, 2 & 3 side by side',
         'Facing west · all three stamped OPTION · no assumed box or ledge height',
         'Form, height & depth OPEN', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 3', 'Framing & blocking map before wall board',
         'Blocking relative to chosen ledge form + horizontal outlet feed',
         'Blocking height NOT final yet', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 4', 'Section: stone cap, steel L-cleat & outlets',
         'Holds at any chosen height & depth · horizontal boxes to confirm',
         'Depth & slab OPEN', 'Shop detail, equal scale', 'KW_RNG'),
        ('Sheet 5', 'Board map: floor-up backer & base drywall',
         '1/2 in. backer floor-up behind range + ~3 in. each side (SETTLED)',
         'Direct to studs · 1 in. trim', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 6', 'Tile field, crown returns & corner details',
         'Cloe Creme 2-1/2 by 8 (SETTLED) · 4 in. painted ceiling crown',
         'Left step corner trim OPEN', 'Equal X and Y scale', 'KW_RNG'),
        ('Sheet 7', 'Materials, open choices & tape checklist',
         'Quantities by form · all open owner choices · box write-in blanks',
         'Fill write-in blanks on site', 'Schedule and checklist', 'KW_RNG'),
    ]
    total_pg = len(sheets_meta)
    B: list[str] = []

    # ---- SHEET 1: OVERVIEW, THREE LEDGE FORMS, WORK ORDER, STATUS & KEY ----
    status_rows = [
        ['Ledge form (Forms 1, 2 or 3)', 'OPEN — all 3 drawn as OPTION (Sheet 2)'],
        ['Owner recommended ledge height range', f'{REC_RANGE_TXT}; exact height write-in'],
        ['Under single ledge (Form 1 or Form 3)', 'OPEN — stone riser from counter OR floating on tile'],
        ['Ledge depth (all three forms)', 'OPEN write-in (Sheet 4)'],
        ['Two West counter boxes (stay where found)', 'Write in on site; horizontal: owner preference, to confirm'],
        ['Exact heatproof natural or sintered stone', 'OPEN — never resin-bound quartz (Sheet 4)'],
        ['Left outside South step corner tile edge', 'OPEN — tile edge piece or painted wood (Sheet 6)'],
        ['Wall board: 1/2 in. floor-up backer + base drywall', 'SETTLED — direct to studs (Sheet 5)'],
        ['Range: Viking VGCC5304BSS w/ low 1 in. island trim', 'SETTLED — range GFCI in right base + 1 in. EMT'],
        ['Cloe Creme 2-1/2 by 8 tile & 4 in. painted crown', 'SETTLED — tile to 117-1/2 in.; crown 117-1/2 to 121-1/2 in.'],
        ['Hood height band & mock-up target', f'SETTLED — {HOOD_BAND_TXT}'],
    ]
    idx_rows = [[sid, t] for sid, t, *_ in sheets_meta]

    B.append(
        '<div class="grid-2"><div class="col">'
        '<h1>Kitchen West Range Wall: Stone Ledge &amp; Blocking</h1>'
        '<p>Builder Plan (English) for the 66-1/4 in. West range wall (18 in. left base + 30 in. gas range + 18 in. right base + 1/4 in. North scribe). '
        'Both counter outlet boxes stay about where they are (not lowered; horizontal: owner&rsquo;s preference, to confirm) with write-in blanks.</p>'
        '<div class="box open"><div class="box-t">Three Open Ledge Options &amp; Owner&rsquo;s Recommended Range (Sheet 2)</div>'
        '<div class="note">• <strong>Form 1 (OPTION):</strong> Single 66-1/4 in. ledge set <strong>high</strong>. Owner&rsquo;s recommended range: <strong>11 to 16 in. above counter (47 to 52 in. AFF w/ 36 in. counter; measure from actual counter; exact height write-in)</strong>.</div>'
        '<div class="note">• <strong>Form 2 (OPTION):</strong> Two side pieces (18 in. + 18-1/4 in.), each directly over its outlet clearing the wall plate; nothing behind range.</div>'
        '<div class="note">• <strong>Form 3 (OPTION):</strong> Continuous 66-1/4 in. ledge right above where the current outlets are, clearing the wall plates (boxes not lowered).</div>'
        '</div>'
        '<h2>Order of work (6 steps)</h2>'
        '<ol>'
        '<li><strong>Tape boxes &amp; pick ledge form.</strong> Record each existing box distance from the South step, center height, and plate top on Sheet 7; owner picks Form 1, 2 or 3 and ledge depth.</li>'
        '<li><strong>Open-wall electrical &amp; conduit.</strong> Turn boxes horizontal (owner&rsquo;s preference, to confirm), feed from side or below (0 cable across blocking), set right-base range GFCI, and run empty 1 in. EMT.</li>'
        '<li><strong>Blocking &amp; steel cleats.</strong> Plane studs flat. Install 2x6 blocking for the chosen form (Sheet 3), hood blocking, ceiling crown blocking, nail plates, and concealed 1/4 in. steel L-cleats.</li>'
        '<li><strong>Wall board (Sheet 5).</strong> Hang 1/2 in. cement backer from the floor up behind the 30 in. range + ~3 in. each side and across the whole wall from 36 in. to 117-1/2 in.; 1/2 in. drywall below 36 in. behind base cabinets.</li>'
        '<li><strong>Cabinets, counters &amp; heatproof stone.</strong> Set base cabinets, counters, gas range (low 1 in. island trim), and heatproof stone ledge/riser on cleats with high-temperature 100% silicone.</li>'
        '<li><strong>Tile, crown &amp; trim-out.</strong> Dismount hood canopy and shroud; set Cloe tile up to 117-1/2 in. (and to ceiling in shroud gap); hang 4 in. crown; seal joints with 100% silicone; re-hang hood.</li>'
        '</ol>'
        '<div class="box hold"><div class="box-t">Active Wall Close-In Hold</div>'
        '<div class="note">Do not close this wall with board until the owner picks Form 1, 2 or 3, both box positions are taped, roof-vent checks finish, and the Dining Subpanel hold clears.</div>'
        '</div>'
        '</div><div class="col">'
        '<h2>Scope summary: open choices vs. settled work</h2>'
        + tbl(['Item', 'Current Status'], status_rows)
        + '<h2>Key and plain names</h2>'
        f'<div class="note"><strong>Facing west:</strong> 0{NB}in. is at the South outside step corner on the left; {IN(66.25)} is at the North inside corner on the right. Hood band: {HOOD_BAND_TXT}.</div>'
        f'<div class="note"><strong>AFF:</strong> above finished floor. Add floor build-up (about {IN(0.75)}, check on site) from bare subfloor.</div>'
        + tbl(['Sheet', 'Contents'], idx_rows)
        + '</div></div>'
    )

    # ---- SHEET 2: ALL THREE LEDGE FORMS SIDE BY SIDE (STAMPED OPTION, ZERO RECOMMENDATION) ----
    comp_rows = [
        ['Ledge span & height',
         f'Single {IN(66.25)} high ledge — owner\u2019s recommended range: {REC_RANGE_TXT}; exact ____ in.',
         f'Two side pieces ({IN(18.0)} + {IN(18.25)}) directly over outlets — clears plate top (____ in.)',
         f'Continuous {IN(66.25)} ledge right above current outlets — clears plate tops (____ in., boxes not lowered)'],
        ['Depth of ledge',
         'OPEN write-in: ____ in.',
         'OPEN write-in: ____ in.',
         'OPEN write-in: ____ in.'],
        ['Wall finish below ledge',
         'OPEN: heatproof stone riser from counter OR Cloe tile (floating)',
         'Stone risers over side counters; Cloe tile down to 1 in. range trim (37-3/8 in.)',
         'OPEN: heatproof stone riser from counter OR Cloe tile (floating)'],
        ['2x6 blocking & steel cleats',
         f'Continuous {IN(66.25)} 2x6 band at high ledge (____ to ____ in.) + 3 cleats',
         '2x6 in left & right side bays ONLY (~2 in. above boxes, ____ to ____ in.) + 4 cleats',
         f'Continuous {IN(66.25)} 2x6 band just above boxes (~2 in. above, ____ to ____ in.) + 3 cleats'],
        ['Two West counter boxes',
         'Stay where found (write in); horizontal: owner preference, to confirm',
         'Stay where found (write in); horizontal: owner preference, to confirm',
         'Stay where found (not lowered, write in); horizontal: owner preference, to confirm'],
    ]
    B.append(
        '<div class="body">'
        f'<div class="svg-wrap">{svg_both_ledge_forms()}</div>'
        + tbl(['Feature', 'FORM 1 — OPTION: High Single', 'FORM 2 — OPTION: Two Side Pieces', 'FORM 3 — OPTION: Continuous Over Outlets'], comp_rows)
        + '</div>'
    )

    # ---- SHEET 3: FRAMING & BLOCKING MAP BEFORE BOARD ----
    rule_rows = [
        ['Left & right box positions', 'Stay where found (horiz. to confirm)', 'L: ___/___/___ · R: ___/___/___'],
        ['Horizontal plate top rule', 'Box center + 1-1/2 in. (2-15/16 in. plate)', 'Higher plate: ____ in.'],
        ['Form 1 (OPTION) high 2x6', 'Continuous 66-1/4 in. relative to high ledge', '____ in. to ____ in.'],
        ['Form 1 (OPTION) high cap', 'Owner recommended range: 11 to 16 in. above ctr (47 to 52 AFF)', 'Exact: ____ in.'],
        ['Form 2 (OPTION) side 2x6', 'Side bays ONLY, ~2 in. above receptacles', '____ in. to ____ in.'],
        ['Form 3 (OPTION) full 2x6', 'Continuous 66-1/4 in. ~2 in. above boxes', '____ in. to ____ in.'],
        ['Forms 2 & 3 cap & cleats', 'Underside clears plate top; boxes NOT lowered', 'Bot. ___ · Top ___ in.'],
    ]
    fixed_rough_rows = [
        ['Upper hood 2x6 block', RNG(104.0, 121.5), sub(104.0)],
        ['Hood box (14/2, 1 in. proud)', RNG(83.0, 86.0), sub(83.0)],
        ['Lower hood 2x6 block', RNG(68.0, 86.0), sub(68.0)],
        ['Hood allowed / mock-up target', HOOD_BAND_TXT, f'{sub(67.0)} to {sub(68.0)}'],
        ['Ceiling 2x4 crown block', IN(121.5), sub(121.5)],
        ['Right-cab range GFCI + 1 in. EMT', RNG(12.0, 20.0), sub(12.0)],
    ]
    B.append(
        f'<div class="grid-s3"><div class="col"><div class="svg-wrap">{svg_forms_blocking_and_framing()}</div></div>'
        '<div class="col">'
        '<div class="box hold"><div class="box-t">Hold Before Closing Wall With Board</div>'
        '<div class="note"><strong>The ledge blocking height is not final; this wall is not closed with board until the owner has picked the form and the box positions are taped.</strong></div>'
        '</div>'
        '<h2>Blocking Arithmetic: Forms 1, 2 &amp; 3</h2>'
        + tbl(['Step / Option', 'Rule', 'Site Write-In'], rule_rows)
        + '<h2>Settled Rough-In Heights (Bottom Off Subfloor)</h2>'
        + tbl(['Rough-In Item', 'AFF', 'Subfloor'], fixed_rough_rows)
        + '<div class="box open"><div class="box-t">Cable Feed &amp; Fastener Guard</div>'
        '<div class="note"><strong>Feed each box from the side or from below</strong> so no cable crosses a blocking band. Keep bores 1-1/4 in. back (CEC 300.4) with 1/16 in. nail plates; cleat screws #12 by 1-1/2 in. max; backer screws 1-1/4 in.</div>'
        '</div></div></div>'
    )

    # ---- SHEET 4: UNIVERSAL SECTION THROUGH STONE CAP, CLEAT, RISER/TILE & OUTLETS ----
    sec_rows = [
        ['Cement backer board thickness', f'{IN(0.5)} nom. ({IN(0.4375)} actual, direct to studs)'],
        ['Concealed steel L-cleat thickness', IN(0.25)],
        ['Steel L-cleat horizontal bearing tongue', 'Depth minus about 1 in.: ____ in. (OPEN)'],
        ['Heatproof stone cap thickness (3 cm, rodded)', IN(1.25)],
        ['Ledge total projection from backer face', 'OPEN write-in: ____ in.'],
        ['Clear usable lip in front of lower face', 'OPEN write-in: ____ in.'],
        ['Heatproof stone riser thickness (where used)', f'{IN(0.75)} (2 cm nominal)'],
        ['Under single ledge (Form 1 or Form 3)', 'OPEN: 3/4 in. stone riser OR Cloe tile (floating)'],
        ['Silicone movement joint at counter & tile', IN(0.125)],
        ['Horizontal screwless plate (owner pref., to confirm)', f'{IN(4.6875)} wide by {IN(2.9375)} tall'],
    ]
    B.append(
        f'<div class="grid-s4"><div class="col"><div class="svg-wrap">{svg_riser_ledge_section()}</div></div>'
        '<div class="col">'
        '<h2>Universal Stone Ledge, Cleat &amp; Outlet Section</h2>'
        + tbl(['Section item', 'Size / Write-In Rule'], sec_rows)
        + '<div class="box open"><div class="box-t">Open Depth, Slab &amp; Under-Ledge Choices</div>'
        '<div class="note">• <strong>Heatproof stone only (SETTLED rule, exact stone OPEN):</strong> Natural quartzite, granite, soapstone, honed marble, honed limestone, or sintered slab. Never resin-bound quartz on this wall.</div>'
        '<div class="note">• <strong>Ledge depth is OPEN:</strong> Write in chosen projection before ordering cleats and stone. <em>(Earlier proposal: 3-1/2 in. projection / 2-3/4 in. clear lip.)</em></div>'
        '<div class="note">• <strong>Horizontal outlets:</strong> Drawn horizontal (owner&rsquo;s preference, to confirm); both boxes stay on this wall.</div>'
        '</div>'
        '<div class="box lock"><div class="box-t">Settled Bearing, Bonding &amp; Flush Ring Rules</div>'
        + ml(
            '<strong>Concealed steel cleats:</strong> 1/4 in. steel L-cleats screwed into 2x6 blocking (#12 by 1-1/2 in. max)',
            '<strong>Bonding:</strong> high-temperature 100% silicone + mechanical cleats (no wood adhesive)',
            '<strong>Cleat notch:</strong> notch 1/2 in. cement backer cleanly over 1/4 in. vertical cleat legs',
            f'<strong>Flush depth rings:</strong> set box rings flush within {IN(0.25)} max of finished stone/tile face (CEC 314.20)',
            f'<strong>Range &amp; hood:</strong> low {IN(1)} island trim ({IN(37.375)} top); hood {HOOD_BAND_TXT}',
        )
        + '</div></div></div>'
    )

    # ---- SHEET 5: WALL BOARD MAP — FLOOR-UP CEMENT BACKER BEHIND RANGE & DRYWALL AT BASE CABINETS ----
    board_rows = [
        ['Upper wall (counter to crown)', f'{IN(0)} to {IN(66.25)}', f'{IN(36)} to {IN(117.5)}',
         '1/2 in. HardieBacker 500 across full 66-1/4 in. width (to 121-1/2 in. at shroud)'],
        ['Lower center (range + ~3 in. ea.)', f'About {IN(15)} to {IN(51)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. HardieBacker 500 from floor all the way up'],
        ['Lower left (behind left base)', f'{IN(0)} to about {IN(15)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. gypsum drywall below counter behind base cabinet'],
        ['Lower right (behind right base)', f'About {IN(51)} to {IN(66.25)}', f'{IN(0)} to {IN(36)}',
         '1/2 in. gypsum drywall below counter behind base cabinet'],
        ['Crown band (behind 4 in. crown)', f'{IN(0)} to {IN(66.25)} (outside shroud)', f'{IN(117.5)} to {IN(121.5)}',
         '1/2 in. board flush behind 4 in. painted crown'],
        ['Kitchen ceiling (new board)', 'Full perimeter', IN(121.5),
         '1/2 in. gypsum drywall over 2x4 crown blocking'],
    ]
    B.append(
        f'<div class="grid-s4"><div class="col"><div class="svg-wrap">{svg_wall_board_map()}</div></div>'
        '<div class="col">'
        '<h2>Wall Board Map &amp; Seam Schedule (SETTLED)</h2>'
        + tbl(['Wall Zone', 'Horizontal Span', 'Height AFF', 'Board Material'], board_rows)
        + '<div class="box lock"><div class="box-t">Floor-Up Cement Backer Behind Range (SETTLED)</div>'
        '<div class="note">• <strong>Full-height range backing:</strong> 1/2 in. cement backer board runs from the floor all the way up behind the 30 in. range opening (18 to 48 in.) plus about 3 in. each side (about 15 to 51 in.), and across the whole 66-1/4 in. wall from the 36 in. counter line up to the 117-1/2 in. crown line.</div>'
        '<div class="note">• <strong>Drywall behind base cabinets:</strong> 1/2 in. drywall stays below the 36 in. counter line behind the two 18 in. base cabinets.</div>'
        '<div class="note">• <strong>Direct to studs &amp; low trim:</strong> Screw board directly to studs without shims. Viking VGCC5304BSS uses its low 1 in. island trim (37-3/8 in. AFF); hood sits at ' + HOOD_BAND_TXT + '.</div>'
        '</div>'
        '<div class="box"><div class="box-t">Fastening, Seams &amp; Cutout Rules</div>'
        + ml(
            '<strong>Direct to studs (no shims):</strong> screw 1/2 in. backer (7/16 in. actual) &amp; 1/2 in. drywall direct to studs; feather ~1/16 in. seam',
            '<strong>Solid seam backing:</strong> land vertical lower backer-to-drywall seams (~15 &amp; ~51 in.) on a stud behind each base cabinet, or add flat 2x4 blocking',
            '<strong>Backer joints &amp; screws:</strong> 1-1/4 in. corrosion-resistant backer screws at 8 in. spacing; alkali-resistant fiberglass mesh tape in thinset',
            '<strong>Cutouts before hanging:</strong> tape &amp; cut openings for both West counter boxes, hood box, empty 1 in. EMT box, right-cabinet range GFCI, and left-cabinet gas stub',
        )
        + '</div></div></div>'
    )

    # ---- SHEET 6: TILE FIELD, CROWN RETURNS & CORNER DETAILS ----
    tile_rows = [
        ['Range-wall tile (SETTLED)', f'Bedrosians Cloe Creme {IN(2.5)} by {IN(8.0)} glossy'],
        ['Tile field width (South step to North corner)', IN(66.25)],
        ['Top of tile field (underside of 4 in. crown)', f'{IN(117.5)} ({IN(121.5)} inside shroud gap)'],
        ['Tile height above stone cap ledge', '117-1/2 in. minus cap top (____ in.): ____ in.'],
        ['Lower tile extent by form', 'Forms 1 & 3 floating: to counter/trim | Form 2: to 37-3/8 in. range trim'],
        ['Carton coverage (10-5/8 sq ft, 76 pcs per box)', '4 to 5 boxes max (count owner leftovers first)'],
        ['Grout joint width & vertical course pitch', f'{IN(0.0625)} joint ({IN(2.5625)} pitch)'],
        ['4 in. painted crown net runs (SETTLED)', f'2 pieces of {IN(28.3125)} ({IN(117.5)} to {IN(121.5)})'],
        ['Crown return clearance off 8-5/8 in. shroud', f'{IN(0.5)} clear each side ({IN(9.625)} gap)'],
        ['Right inside corner & movement joints', f'{IN(0.125)} color-matched 100% silicone only'],
    ]
    B.append(
        f'<div class="grid-s6"><div class="col">'
        f'<div class="svg-wrap" style="margin-bottom:6px">{svg_tile_courses_and_crown()}</div>'
        f'<div class="svg-wrap">{svg_tile_corners()}</div>'
        '</div><div class="col">'
        '<h2>Tile Field &amp; Crown Return Schedule</h2>'
        + tbl(['Item', 'Specification'], tile_rows)
        + '<h2>Setting, Grout, Hood Band &amp; Corner Rules</h2>'
        + ml(
            '<strong>Leftover cartons first:</strong> count owner leftover Cloe boxes before ordering',
            '<strong>Dry stack pull:</strong> stack 10 tiles with spacers once stone cap height is set',
            '<strong>Centered running bond:</strong> center on wall so corner cuts exceed 4 in.',
            '<strong>Mortar &amp; grout:</strong> white polymer-modified thinset; fine glaze-safe grout',
            f'<strong>Removable hood ({HOOD_BAND_TXT}):</strong> dismount canopy &amp; shroud, tile flat, then re-hang',
            '<strong>Right inside corner (66-1/4 in.):</strong> color-matched 100% silicone joint only',
            '<strong>Painted crown protection:</strong> 2 coats shellac primer on all cut crown faces',
        )
        + '<div class="box open"><div class="box-t">Left Outside Step Corner (0 in. — OPEN Owner Choice)</div>'
        '<div class="note">Owner chooses between a matching Cloe Creme 1/2 by 8 Gloss Ceramic Jolly tile edge piece (DECCLOCREJOLG, 12 pieces) or painted solid-wood corner trim. No metal trim anywhere.</div>'
        '</div></div></div>'
    )

    # ---- SHEET 7: MATERIALS SCHEDULE, ALL 7 OPEN CHOICES & WRITE-IN TAPE CHECKLIST ----
    mat_rows = [
        ['2x6 & 2x4 wood blocking', 'Kiln-dried 2x6 (ledge + hood) & 2x4 (ceiling crown), #10 by 3 in. screws',
         'Forms 1 & 3: 3 pcs 8-ft 2x6 | Form 2: 2 pcs 8-ft 2x6 (+ 1 pc 2x4)'],
        ['Concealed steel L-cleats', '1/4 in. steel L-cleats (leg sized ~1 in. shy of chosen depth) + #12 by 1-1/2 in. max screws',
         'Forms 1 & 3: 3 cleats | Form 2: 4 cleats (2 per side)'],
        ['Devices, depth rings & EMT', 'Two depth rings on existing West boxes (horizontal to confirm), two 20 A Biscuit TR GFCIs + Lutron CW-1-BI, one 15 A right-base range GFCI, empty 1 in. EMT + metal box & nail plates',
         '3 GFCIs, 2 plates, 2 rings; measure EMT run'],
        ['Cement backer & drywall', '1/2 in. HardieBacker 500 (floor-up behind range + ~3 in. ea. & full width 36 to 117-1/2 in.) + 1/2 in. drywall below 36 in. at base cabs',
         '5 sheets backer + 1 sheet drywall (check site stock)'],
        ['Heatproof stone (OPEN)', 'Heatproof natural stone or sintered slab: 1-1/4 in. (3 cm) rodded cap (depth OPEN) + 3/4 in. (2 cm) riser where used + high-temp 100% silicone',
         'Form 1: 66-1/4 in. high | Form 2: 18 + 18-1/4 in. | Form 3: 66-1/4 in. over boxes'],
        ['Range-wall tile & setting', 'Bedrosians Cloe Creme 2-1/2 by 8 (DECCLOCRE28G, 10-5/8 sq ft/box), white thinset, glaze-safe grout, 100% silicone',
         '4 to 5 boxes max (count owner leftovers first)'],
        ['Left step tile edge (OPEN)', 'Cloe Creme 1/2 by 8 Gloss Jolly (DECCLOCREJOLG) OR painted solid-wood corner trim (no metal)',
         '12 pcs Jolly OR 1 pc 8-ft wood'],
        ['4 in. crown & appliances', f'4 in. painted crown + shellac; Viking VGCC5304BSS (1 in. trim) + Zephyr ZSA-E30AS ({HOOD_BAND_TXT})',
         '2 crown pieces 28-5/16 in.; hood upper extension OPEN'],
    ]
    open_rows = [
        ['1', 'Which ledge form', 'OPEN: Form 1 (66-1/4 in. high), Form 2 (two sides over outlets), OR Form 3 (66-1/4 in. continuous right over current outlets).'],
        ['2', 'Height of high single ledge', f'OPEN (Form 1): Owner\u2019s recommended range is {REC_RANGE_TXT}; exact height ____ in.'],
        ['3', 'Depth of the ledge', 'OPEN (all three forms): Write in total projection before ordering cleats & stone.'],
        ['4', 'Under single ledge', 'OPEN (Form 1 or Form 3): Heatproof stone riser from counter OR Cloe tile with floating ledge.'],
        ['5', 'Exact heatproof stone', 'OPEN: Heatproof natural stone or sintered slab only (never resin-bound quartz).'],
        ['6', 'Left South step tile edge', 'OPEN: Cloe Creme 1/2 by 8 ceramic tile edge piece (Jolly) OR painted solid-wood trim.'],
        ['7', 'Horizontal outlet boxes', 'OPEN (to confirm): Horizontal is owner preference, to confirm on site.'],
    ]
    tape_rows = [
        ['1', 'Left counter box: from step, center & plate top', 'Write in', 'Step ___ · Ctr ___ · Top ___ in.'],
        ['2', 'Right counter box: from step, center & plate top', 'Write in', 'Step ___ · Ctr ___ · Top ___ in.'],
        ['3', 'Chosen form (1, 2 or 3), depth & cap underside/top', 'Owner pick', 'Form ___ · Depth ___ · Top ___ in.'],
        ['4', '2x6 ledge blocking bottom & top for chosen form', 'From form', '____ in. to ____ in.'],
        ['5', 'Finished floor build-up thickness off bare subfloor', f'About {IN(0.75)}', '____ in.'],
        ['6', 'West range wall width & ceiling height AFF', f'{IN(66.25)} · {IN(121.5)}', 'Width ___ · Ceil ___ in.'],
        ['7', f'Hood bottom AFF: {HOOD_BAND_TXT}', 'Tape hung', '____ in.'],
        ['8', 'Boxes fed side/below (0 on block) & EMT clear of gas', 'Clear', '________'],
    ]
    B.append(
        '<div class="grid-2"><div class="col">'
        '<h2>Materials, Cut List &amp; Appliance Schedule</h2>'
        + tbl(['Category', 'Material / Model Specification', 'Quantity'], mat_rows)
        + '<div class="box"><div class="box-t">Stock &amp; Pre-Close-In Rules</div>'
        '<div class="note">• Check on-site lumber, cement board, boxes, and leftover Cloe tile cartons before ordering.</div>'
        '<div class="note">• Feed both West counter boxes from the side or below so no cable crosses a blocking band.</div>'
        '<div class="note">• Do not close wall with board until owner picks Form 1, 2 or 3 and both box positions are taped.</div>'
        '</div>'
        '</div><div class="col">'
        '<h2>Open Owner Choices (All 7 Open Items)</h2>'
        + tbl(['#', 'Open Choice', 'Options (No Recommendation Printed)'], open_rows)
        + '<h2>On-Site Write-In Tape Checklist</h2>'
        + tbl(['#', 'Field Measurement / Check', 'Basis', 'Taped'], tape_rows, num_cols=(2, 3))
        + '</div></div>'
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

    doc_title = 'Unit 4 — Kitchen West Range Wall: Stone Ledge Options, Blocking, Backer & Cloe Tile Builder Plan (EN, staged)'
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
    r'\bK-S4\b', r'\bW1\b', r'\bW2-N\b', r'\bW2\b', r'\bHD-1\b', r'\bRG-1\b', r'\bB18\b', r'\bC-6[LR]\b',
    r'room spec', r'kitchen record', r'electrical record', r'to-triage', r'Google Doc',
    r'\bin\.[ \t]+[NSEWDH]\b',
    # Removed items from scope_version 2026-12-17 00:57 PT + 01:14 PT update:
    r'\b39-1/2\b', r'\b43-3/4\b', r'\b45-3/4\b', r'\b40-1/4\b', r'\b44\b', r'\b45\b', r'\b54\b',
    r'Case A', r'Case B', r'Preview A', r'North-wall counter', r'\b5-3/4\b',
    r'backguard', r'combust', r'flammab', r'rear clearance',
    r'East subpanel', r'Stage\s*[12]',
    r'(?<!owner\x27s )(?<!owner\u2019s )(?<!Owner )\brecommended\b(?!\s+(?:range|ledge))',
    r'\b202\d\b', r'\bRev\b', r'\bR[0-9]+\b',
    r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b',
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
    ci_keys = ('permit', 'inspection', 'inspector', 'magicplan', 'glue', 'spec', 'record', 'triage', 'backguard', 'combust', 'flammab', 'recommended', 'subpanel', 'stage')
    words = sorted({
        m.group(0)
        for pat in BANNED
        for m in re.finditer(pat, plain, flags=re.I if any(k in pat.lower() for k in ci_keys) else 0)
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
