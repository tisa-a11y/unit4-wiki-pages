#!/usr/bin/env python3
"""Build the Unit 4 trim plan figures and HTML pages (static HTML with inline SVG)."""
import re
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from trimdraw import C, fr, inch, elevation, plan, ladder  # noqa: E402
from pagekit import page, fig, nav, legend, ev, write_page  # noqa: E402
import details as D  # noqa: E402

ROOT = HERE.parent
DATA = HERE / 'data'
OUT = ROOT / 'trim-update'
ISSUE = '17 Dec 2026'
STATUS = 'Builder Plan · Verify untaped wall spans on site'
M2IN = 39.37007874

EDIT_NOTES = []


def soft(ok, text):
    if not ok and text not in EDIT_NOTES:
        EDIT_NOTES.append(text)


def SHEETS():
    import trimdraw
    return bool(trimdraw.PRINT)


def load(name):
    return json.loads((DATA / name).read_text())


UNIT = load('unit-plan.json')
MO = UNIT['model_openings']
FACE = {k: v['model_run_in'] for k, v in UNIT['faces'].items()}


def frame_rows(w, wall_name=None, status_note=None):
    """Schedule rows with strictly one measurement per table cell."""
    out = []
    wname = wall_name or w.get('plain_name') or w.get('id', '')
    for fm in w['frames']:
        wd, ht = fm['x1'] - fm['x0'], fm['y1'] - fm['y0']
        st = fm.get('status', '')
        badge = ''
        if st == 'proposed':
            badge = ' ' + ev('prop', 'OPEN' if w.get('id') == 'A' else 'HOLD')
        elif st == 'hold':
            badge = ' ' + ev('hold', 'HOLD')
        cells = [
            f"<td>{wname}</td>",
            f"<td><strong>{fm['id']}</strong>{badge}</td>",
            f"<td class='num'>{inch(fm['x0'])}</td>",
            f"<td class='num'>{inch(fm['x1'])}</td>",
            f"<td class='num'>{inch(fm['y0'])}</td>",
            f"<td class='num'>{inch(fm['y1'])}</td>",
            f"<td class='num'>{inch(wd)}</td>",
            f"<td class='num'>{inch(ht)}</td>",
        ]
        if status_note is not None:
            cells.append(f'<td>{status_note}</td>')
        out.append('<tr>' + ''.join(cells) + '</tr>')
    return ''.join(out)


def evfmt(text):
    def _sub(m):
        kind, word = m.group(1), m.group(2)
        if kind in ('rec', 'inf') and word in (None, '', 'Spec', 'Calc'):
            return ''
        if word in ('Field', 'Photo', 'Scan'):
            word = 'VERIFY'
            kind = 'unk'
        return ev(kind, word) if word else ev(kind)
    return re.sub(r'\{\{(\w+)(?:\|([^}]+))?\}\}\s*', lambda m: (_sub(m) + ' ') if _sub(m) else '', text)


def net_in(w):
    return sum(2 * ((f['x1'] - f['x0']) + (f['y1'] - f['y0'])) for f in w['frames'])


def bedroom_page():
    bd = load('bedroom.json')
    dat = bd['datums']
    A, Cw = bd['walls']

    key = plan(
        UNIT, 'bed-key', (2.35, -2.8, 7.75, 1.8), 96,
        {
            'BED-A': dict(color=C['primary'], label='North headboard wall · frames + rail', label_at=(5.02, -1.93)),
            'BED-C': dict(color=C['primary'], label='South wall · frames + rail', label_at=(4.95, 1.07)),
        },
        'Bedroom key plan', room_fill={'bedroom': '#e8f1f5', 'niche': '#f4eede'},
        labels=[
            dict(at=(5.2, -0.62), text='Bedroom', size=14, weight=700),
            dict(at=(5.2, -0.36), text='2 framed walls · middle chair rail', size=10.67, fill=C['muted']),
            dict(at=(7.05, -0.4), text='East bay wall', size=11.5, weight=700, fill=C['muted'], rot=90),
            dict(at=(6.86, -0.4), text='paint only', size=10.67, fill=C['muted'], rot=90),
            dict(at=(3.62, 0.56), text='West entry wall', size=11.5, weight=700, fill=C['muted'], anchor='start'),
            dict(at=(3.62, 0.76), text='door · plain wall', size=10.67, fill=C['muted'], anchor='start'),
            dict(at=(3.075, -1.3), text='Closet niche', size=10.67, weight=700, fill=C['fg'], rot=-90),
            dict(at=(3.26, -1.3), text='plain · 1 basic rod', size=10.67, fill=C['muted'], rot=-90),
            dict(at=(2.95, 0.55), text='Hallway', size=11, fill=C['muted'], italic=True),
            dict(at=(5.0, 1.66), text='Living Room (beyond south wall)', size=11, fill=C['muted'], italic=True),
        ],
        notes=['Circle marks 0" tape start on each wall.', 'Blue line marks north and south walls taking picture frames and middle chair rail.'],
    )
    elevA = elevation(A, dat, 'bed-a')
    elevC = elevation(Cw, dat, 'bed-c')
    stack = D.stack_strip(
        'bed-stack', 'Bedroom height stack, typical bay',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='Retained base 9-1/2"'),
               dict(y0=13.5, y1=31, kind='frame', label='lower frame 17-1/2"'),
               dict(y0=35, y1=37, kind='rail', label=''),
               dict(y0=41, y1=100, kind='frame', label='upper frame 59"'),
               dict(y0=104, y1=106, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 31, 35, 37, 41, 100, 104],
        from_base=[(13.5, '+4"'), (31, '+21-1/2"'), (35, '+25-1/2" rail bottom'), (36, '+26-1/2" rail centre'),
                   (37, '+27-1/2" rail top'), (41, '+31-1/2"'), (100, '+90-1/2"'), (104, '+94-1/2" confirmed')],
        notes=['Over-bed upper frame on north wall starts at 55" AFF (height 45").'], face_in=1.75)
    rail = D.rail_ends('bed-railends')
    scarf = D.scarf_zones('bed-scarf', [
        dict(name='North wall', length=122.125, frame_x=[(4.5625, 23.5625), (27.5625, 94.5625), (98.5625, 117.5625)],
             prop_zones=[(27.5625, 94.5625, 'behind headboard')]),
        dict(name='South wall', length=120.625, frame_x=[(4.0, 34.8125), (38.8125, 81.8125), (85.8125, 116.625)],
             prop_zones=[(34.8125, 38.8125, '4" gap'), (81.8125, 85.8125, '4" gap')]),
    ])
    corner = D.frame_corner('bed-corner', face_in=1.75)
    outlet = D.outlet_band('bed-outlet', circuit_num='9')
    proj = D.projection_order('bed-proj', with_rail=True)
    leg = legend('bed-legend', outlets=('plate', 'exist', 'patch'))

    body = (
        f'<section id="key-plan">{fig(key, "Bedroom key plan", "fig-bed-key")}{fig(leg, "Legend", "fig-bed-legend")}</section>'
        f'<section id="wall-a">{fig(elevA, "North headboard wall", "fig-bed-a")}</section>'
        f'<section id="wall-c">{fig(elevC, "South wall", "fig-bed-c")}</section>'
        f'<section id="details">{fig(stack, "Stack", "fig-bed-stack")}{fig(proj, "Projection", "fig-bed-proj")}'
        f'{fig(rail, "Rail ends", "fig-bed-railends")}{fig(scarf, "Scarf zones", "fig-bed-scarf")}'
        f'{fig(corner, "Frame corner", "fig-bed-corner")}</section>'
        f'<section id="outlets">{fig(outlet, "Outlet plate", "fig-bed-outlet")}</section>'
    )
    html = page('Unit 4 — Bedroom Trim Builder Plan (R4, EN)',
                f'1231 11th Ave Unit 4 · Bedroom Trim Builder Plan · R4 ({ISSUE})', body)
    dst = OUT / 'bedroom' / 'Unit4-Bedroom-Trim-Plan_R4_EN.html'
    write_page(dst, html)
    return dst


def living_dining_page():
    ld = load('living-dining.json')
    dat = ld['datums']
    W = {w['id']: w for w in ld['walls']}
    n_liv = sum(len(W[k]['frames']) for k in ('LN', 'LW', 'LS'))
    n_din = sum(len(W[k]['frames']) for k in ('DN', 'DS', 'DE', 'DW'))
    lw, de = MO['living_pocket_on_LW'], MO['dining_pocket_on_DE']
    lw_tot, de_tot = FACE['LW'], FACE['DE']
    win = MO['dining_west_window']
    sub_y = win['north_jamb_y'] - (ld['implied_casing_in'] + 23.875) / M2IN
    ls_x_east, ls_x_west = UNIT['faces']['LS']['from'][0], UNIT['faces']['LS']['to'][0]
    fp_x0 = ls_x_east + (ls_x_west - ls_x_east) * (117.5 / 170.0)
    fp_x1 = ls_x_east + (ls_x_west - ls_x_east) * (52.5 / 170.0)
    fp_xm = (ls_x_east + ls_x_west) / 2.0

    def lr_extras(g, PX, PY, k):
        g.rect(PX(fp_x0), PY(4.92), (fp_x1 - fp_x0) * k, 0.22 * k, fill='#ebe7dd', stroke=C['fg'], sw=1.15)
        g.line(PX(fp_xm), PY(4.82), PX(fp_xm), PY(5.22), stroke=C['crimson'], sw=1.15, dash='4 2')

    def dr_extras(g, PX, PY, k):
        g.rect(PX(-1.99), PY(sub_y - 0.194), 0.085 * k, 0.388 * k, fill=C['crimsonsoft'], stroke=C['crimson'], sw=1.4)

    lr_key = plan(
        UNIT, 'lr-key', (1.25, 0.72, 7.75, 5.72), 92,
        {
            'LN': dict(color=C['primary'], label='North wall (verify width)', label_at=(4.85, 1.76), dash='9 4'),
            'LW': dict(color=C['primary'], label='West pocket wall', label_at=(2.70, 3.60), dash='9 4',
                       segments=[(0, lw['south_pier_in'] / lw_tot), ((lw['south_pier_in'] + lw['opening_in']) / lw_tot, 1)]),
            'LS': dict(color=C['primary'], label='South fireplace wall (taped)', label_at=(3.15, 4.82)),
        },
        'Living Room key plan', room_fill={'living': '#e8f1f5'},
        labels=[
            dict(at=(4.95, 2.68), text='Living Room', size=14, weight=700),
            dict(at=(4.95, 2.94), text=f'3 framed walls · {n_liv} frames · no chair rail', size=10.67, fill=C['muted']),
            dict(at=(6.98, 3.28), text='East bay', size=11, weight=700, fill=C['muted'], rot=90),
            dict(at=(6.8, 3.28), text='paint only', size=10.67, fill=C['muted'], rot=90),
            dict(at=(fp_xm, 5.5), text='fireplace mantel · shelf width 65"', size=10.67, fill=C['fg'], italic=True),
            dict(at=(1.62, 2.9), text='Dining Room (beyond west wall)', size=10.67, fill=C['muted'], italic=True, rot=-90),
            dict(at=(5.0, 1.2), text='Bedroom (beyond north wall)', size=11, fill=C['muted'], italic=True),
        ],
        extras=[lr_extras],
        notes=['Circle marks 0" tape start. Solid blue marks taped south fireplace wall.',
               'Dashed blue marks untaped north and west walls; east bay-window wall stays paint only.'],
    )
    fig(lr_key, 'Living Room key plan', 'fig-lr-key')

    dr_key = plan(
        UNIT, 'dr-key', (-2.55, 0.72, 3.25, 5.72), 92,
        {
            'DN': dict(color=C['primary'], label='North wall (verify width)', label_at=(0.52, 1.42), dash='9 4'),
            'DE': dict(color=C['primary'], label='East pocket wall', label_at=(1.18, 3.60), dash='9 4',
                       segments=[(0, de['north_pier_in'] / de_tot), ((de['north_pier_in'] + de['opening_in']) / de_tot, 1)]),
            'DS': dict(color=C['primary'], label='South buffet wall (taped)', label_at=(-0.05, 4.84)),
            'DW': dict(color=C['primary'], label='West Subpanel wall (hold)', label_at=(-0.66, 1.92), dash='9 4'),
        },
        'Dining Room key plan', room_fill={'dining': '#e8f1f5'},
        labels=[
            dict(at=(0.12, 2.38), text='Dining Room', size=14, weight=700),
            dict(at=(0.12, 2.64), text=f'4 framed walls · {n_din} frames · no chair rail', size=10.67, fill=C['muted']),
            dict(at=(-0.05, 4.56), text='built-in 3-bay buffet · mantel width 76-1/4"', size=10.67, fill=C['primary'], italic=True),
            dict(at=(-1.82, sub_y + 0.04), text='Dining Subpanel', size=10.67, weight=700, fill=C['crimson'], anchor='start'),
            dict(at=(2.48, 3.1), text='Living Room (beyond east wall)', size=10.67, fill=C['muted'], italic=True, rot=90),
            dict(at=(0.8, 0.9), text='Hallway', size=11, fill=C['muted'], italic=True),
            dict(at=(-2.3, 2.3), text='Kitchen', size=11, fill=C['muted'], italic=True, rot=-90),
        ],
        extras=[dr_extras],
        notes=['Circle marks 0" tape start. Solid blue marks taped south buffet wall.',
               'Dashed blue marks untaped north, east and west walls (0 outlets on west Subpanel wall).'],
    )
    fig(dr_key, 'Dining Room key plan', 'fig-dr-key')

    stack = D.stack_strip(
        'ld-stack', 'Dining Room height stack, typical bay (104 in. upper rail)',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='Retained base 9-1/2"'),
               dict(y0=13.5, y1=37, kind='frame', status='recorded', label='lower frame 23-1/2"'),
               dict(y0=41, y1=100, kind='frame', status='recorded', label='upper frame 59"'),
               dict(y0=104, y1=106, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 37, 41, 100, 104],
        from_base=[(13.5, '+4"'), (37, '+27-1/2"'), (41, '+31-1/2"'), (100, '+90-1/2"'), (104, '+94-1/2" confirmed')],
        notes=['Open gap between lower and upper tiers: 4" (no middle chair rail).'], face_in=1.75)
    fig(stack, 'Dining height stack', 'fig-ld-stack')

    lr_stack = D.stack_strip(
        'lr-stack', 'Living Room height stack, typical bay (103-1/2 in. upper rail)',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='Retained base 9-1/2"'),
               dict(y0=13.5, y1=37, kind='frame', status='recorded', label='lower frame 23-1/2"'),
               dict(y0=41, y1=99.5, kind='frame', status='recorded', label='upper frame 58-1/2"'),
               dict(y0=103.5, y1=105.5, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 37, 41, 99.5, 103.5],
        from_base=[(13.5, '+4"'), (37, '+27-1/2"'), (41, '+31-1/2"'), (99.5, '+90"'), (103.5, '+94" taped rail')],
        notes=['Taped fireplace-wall rail: 103-1/2" AFF (verify rail height on north and west walls).'], face_in=1.75)
    fig(lr_stack, 'Living height stack', 'fig-lr-stack')

    for k in ('LN', 'LW', 'LS', 'DN', 'DS', 'DE', 'DW'):
        fig(elevation(W[k], dat, f'ld-{k.lower()}'), W[k]['title'], f'fig-ld-{k.lower()}')
    fig(D.frame_corner('ld-corner', face_in=1.75), 'Frame corner', 'fig-ld-corner')
    fig(D.overmantel('ld-overmantel'), 'Overmantel', 'fig-ld-overmantel')
    fig(D.subpanel_bay('ld-subpanel'), 'Dining Subpanel bay', 'fig-ld-subpanel')
    fig(D.pocket_pier('ld-pier'), 'Pocket pier', 'fig-ld-pier')
    fig(D.device_rule('ld-device', circuit_num='9'), 'Living outlet rule', 'fig-ld-device')
    fig(D.device_rule('dr-device', circuit_num='10'), 'Dining outlet rule', 'fig-dr-device')
    fig(D.projection_order('ld-proj', with_rail=False), 'Projection check', 'fig-ld-proj')
    fig(legend('ld-legend', schematic=True, outlets=('plate', 'exist', 'patch')), 'Legend', 'fig-ld-legend')

    html = page('Unit 4 — Living & Dining Trim Builder Plan (R3, EN)',
                f'1231 11th Ave Unit 4 · Living & Dining Trim Builder Plan · R3 ({ISSUE})', '<section id="all"></section>')
    dst = OUT / 'living-dining' / 'Unit4-Living-Dining-Trim-Plan_R3_EN.html'
    write_page(dst, html)
    return dst


def hall_columns():
    base = dict(y0=0, y1=9.5, kind='ret', label='base 9-1/2"')
    high_ld = dict(y0=104, y1=106, kind='ret', label='')
    return [
        dict(title='Dining & Living', sub='no middle chair rail', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=37, kind='frame', label='lower 23-1/2"'),
                    dict(y0=41, y1=100, kind='frame', label='upper 59"'), high_ld],
             marks=[9.5, 13.5, 37, 41, 100, 104]),
        dict(title='Hallway', sub='gallery rail at 41" top', status=('lock', 'DECIDED'),
             bands=[base, dict(y0=13.5, y1=34.5, kind='frame', status='study', label='lower 21"'),
                    dict(y0=38.5, y1=41, kind='rail', status='locked', label=''), high_ld],
             marks=[9.5, 13.5, 34.5, 38.5, 41, 104]),
        dict(title='Bedroom', sub='middle rail at 36" centre', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=31, kind='frame', label='lower 17-1/2"'),
                    dict(y0=35, y1=37, kind='rail', label=''),
                    dict(y0=41, y1=100, kind='frame', label='upper 59"'), high_ld],
             marks=[9.5, 13.5, 31, 35, 37, 41, 100, 104]),
    ]


def hallway_page():
    hd = load('hallway.json')
    dat = hd['datums']
    W = hd['walls']
    mdl = hd['model']
    cor = mdl['corridor_in']

    def hall_dims(g, PX, PY, k):
        x = 1.32
        g.line(PX(x), PY(-0.0426), PX(x), PY(1.0232), stroke=C['fg'], sw=0.9)
        for yy in (-0.0426, 1.0232):
            g.line(PX(x) - 5, PY(yy) + 3.5, PX(x) + 5, PY(yy) - 3.5, stroke=C['fg'], sw=1.1)
        y_r = 1.023 - 0.075
        g.line(PX(-0.768), PY(y_r), PX(-1.623), PY(y_r), stroke=C['primary'], sw=2.2, dash='2.5 2.5')
        g.line(PX(-1.623), PY(y_r), PX(-1.919), PY(y_r), stroke=C['muted'], sw=4.2)
        for jx in (-0.768, -1.623, -1.919):
            g.line(PX(jx), PY(1.023 - 0.14), PX(jx), PY(1.023 + 0.08), stroke=C['fg'], sw=1.2)

    sweeps = D.sweep_extras(dict(hinge=tuple(mdl['bath_hinge_m']), leaf_m=mdl['bath_leaf_in'] / M2IN),
                            dict(jambs=tuple(tuple(p) for p in mdl['murphy_jambs_m']), leaf_m=mdl['murphy_leaf_in'] / M2IN))
    Ltot = 145.5
    key = plan(
        UNIT, 'hall-key', (-2.4, -1.5, 3.8, 1.78), 136,
        {
            'HALL-E': dict(color=C['primary'], label='East entry wall', label_at=(-0.86, -0.6), dash='5 3', size=12.5),
            'HALL-L': dict(color=C['primary'], label='North doorway wall (middle panel + rail)', label_at=(1.55, 0.18), dash='5 3', size=11.5,
                           segments=[(0, 10.9375 / Ltot), (38.9375 / Ltot, 88.4375 / Ltot), (116.875 / Ltot, 1)]),
            'HALL-R': dict(color=C['primary'], label='South gallery wall (3 panels + outlet)', label_at=(0.58, 0.86), dash='5 3', size=11.5),
        },
        'Hallway key plan with door sweeps', room_fill={'hall': '#e8f1f5'},
        labels=[
            dict(at=(-2.12, -0.52), text='Entry door', size=11, weight=700, rot=-90),
            dict(at=(-1.32, -1.22), text='lightwell window', size=10.67, fill=C['muted']),
            dict(at=(0.24, -0.4), text='Bathroom door', size=10.67, weight=700),
            dict(at=(0.24, -0.24), text='hinge west', size=10.67, fill=C['crimson']),
            dict(at=(2.21, -0.4), text='Laundry door', size=10.67, weight=700),
            dict(at=(2.21, -0.24), text='pivot side open', size=10.67, fill=C['open']),
            dict(at=(3.52, 0.55), text='Bedroom door', size=10.67, fill=C['muted'], rot=90),
            dict(at=(2.62, 1.56), text='Living Room opening', size=10.67, fill=C['muted']),
            dict(at=(-1.19, 1.24), text='Dining door: 33-11/16"', size=10.67, weight=700, fill=C['primary']),
            dict(at=(-1.19, 1.40), text='west pier: 11-5/8" plain', size=10.67, fill=C['fg']),
            dict(at=(-2.14, 0.62), text='Kitchen opening', size=10.67, fill=C['muted'], rot=-90),
            dict(at=(1.38, 0.5), text=f'corridor width: {inch(cor)}', size=10.67, anchor='start'),
            dict(at=(-1.15, -0.18), text='entry', size=11, fill=C['muted'], italic=True),
        ],
        extras=[hall_dims, sweeps],
        notes=['Blue dashed lines mark the three trimmed hallway walls (south wall carries 3 panels and 1 outlet).',
               'Red arc marks Bathroom door outward swing; amber dotted arcs mark Laundry bookcase-door sweep options.'],
    )
    fig(key, 'Hallway key plan', 'fig-hall-key')
    fig(legend('hall-legend', study=True, new=True, open_label=True, outlets=('plate',)), 'Legend', 'fig-hall-legend')
    fig(elevation(W['E'], dat, 'hall-e', opts=dict(max_scale=0.95)), 'East entry wall', 'fig-hall-e')
    fig(elevation(W['L'], dat, 'hall-l'), 'North doorway wall', 'fig-hall-l')
    fig(elevation(W['L1'], dat, 'hall-l1'), 'North doorway wall Option 1', 'fig-hall-l1')
    fig(elevation(W['L2'], dat, 'hall-l2'), 'North doorway wall Option 2', 'fig-hall-l2')
    fig(elevation(W['R'], dat, 'hall-r'), 'South gallery wall', 'fig-hall-r')
    fig(D.frame_corner('hall-corner', face_in=1.75), 'Frame corner', 'fig-hall-corner')
    hx = ladder(hall_columns(), 'hall-hx', 'Hallway decided gallery rail aligned with adjacent room bands', top=109,
                scale=3.45, col_w=146, gap=68,
                guides=[dict(h=37, color=C['primary'], sw=1.1, dash='6 3'),
                        dict(h=41, color=C['primary'], sw=1.6, dash='6 3', bold=True)],
                notes=['Hallway gallery rail top sits at 41" AFF to align with upper-frame bottoms in adjacent rooms.',
                       'Upper gallery wall above the 41" rail top stays open for artwork up to the retained upper rail.'])
    fig(hx, 'Hallway bands', 'fig-hall-hx')
    fig(D.hall_rail_ends('hall-ends'), 'Hallway rail ends', 'fig-hall-ends')

    html = page('Unit 4 — Hallway Trim Builder Plan (R5, EN)',
                f'1231 11th Ave Unit 4 · Hallway Trim Builder Plan · R5 ({ISSUE})', '<section id="all"></section>')
    dst = OUT / 'hallway' / 'Unit4-Hallway-Trim-Plan_R5_EN.html'
    write_page(dst, html)
    return dst


def index_page():
    html = page('Unit 4 — Trim Builder Plans', f'1231 11th Ave Unit 4 · Trim Builder Plans ({ISSUE})', '<section id="idx"></section>')
    dst = OUT / 'index.html'
    write_page(dst, html)
    return dst


def main():
    for fn in (bedroom_page, living_dining_page, hallway_page, index_page):
        fn()


if __name__ == '__main__':
    main()
