"""Profile, intersection and termination details for the trim-plan update.

Each function returns one SVG string. Dimensions are computed from the same
numbers as the elevations. Every note carries its evidence meaning:
REC recorded · OBS observed · INF inferred · PROP proposed · UNK unknown.
"""
from trimdraw import Svg, C, fr, inch, hdim, vdim, band_path, spread, FRAME_STYLE, SOLID


# ---------------------------------------------------------------------------
# shared: height stack of one typical bay
# ---------------------------------------------------------------------------
def stack_strip(fid, title, bands, marks_aff, from_base=None, top=110, scale=4.3, width_in=34, notes=None):
    """True-scale vertical strip of one typical bay with the AFF ladder and, optionally,
    the same marks measured up from the retained base top as it sits."""
    notes = notes or []
    ML, MT, MB = (156 if from_base else 30), 42, 18 + 14 * len(notes)
    w = ML + width_in * scale + 158
    h = MT + top * scale + MB
    g = Svg(w, h, fid, title)
    X0 = ML
    Wp = width_in * scale
    Y = lambda v: MT + (top - v) * scale
    g.rect(X0, Y(top), Wp, top * scale, fill=C['wall'], stroke=C['fg'], sw=1.2)
    for b in bands:
        y, hh = Y(b['y1']), (b['y1'] - b['y0']) * scale
        k = b['kind']
        st = FRAME_STYLE[b.get('status', 'locked')]
        if k == 'ret':
            g.rect(X0, y, Wp, hh, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
        elif k == 'rail':
            g.rect(X0, y, Wp, hh, fill=C['railfill'] if b.get('status', 'locked') in SOLID else st[1],
                   stroke=st[0], sw=st[3], dash=st[2])
        elif k == 'frame':
            fx, fw = X0 + 4 * scale, Wp - 8 * scale
            g.path(band_path(fx, y, fw, hh, 1.25 * scale), fill=st[1], rule='evenodd')
            g.rect(fx, y, fw, hh, stroke=st[0], sw=st[3], dash=st[2])
            g.rect(fx + 1.25 * scale, y + 1.25 * scale, fw - 2.5 * scale, hh - 2.5 * scale, stroke=st[0], sw=0.7,
                   dash='2 2')
        if b.get('label'):
            g.text(X0 + Wp / 2, y + hh / 2 + 4, b['label'], size=b.get('size', 10.5), anchor='middle',
                   fill=b.get('fill', C['fg']), weight=b.get('weight'), italic=b.get('italic', False), halo=True)
    xr = X0 + Wp
    g.text(xr + 14, Y(top) - 10, 'AFF', size=10.5, fill=C['muted'], weight=700)
    ys = spread([Y(m) for m in marks_aff], 12.5)
    for m, yy in zip(marks_aff, ys):
        g.line(xr, Y(m), xr + 5, Y(m), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(m), xr + 11, yy, stroke=C['fg'], sw=0.9)
        g.text(xr + 14, yy + 4, inch(m) if m else '0"', size=11)
    seq = sorted(marks_aff)
    xv = xr + 82
    g.text(xv - 4, Y(top) - 10, 'each', size=10.5, fill=C['muted'], weight=700)
    for a, b in zip(seq, seq[1:]):
        vdim(g, xv, Y(a), Y(b), inch(b - a), size=10.5 if (b - a) * scale >= 13 else 9.5, weight=700)
    if from_base:
        g.lines(X0 - 12, Y(top) - 21, ['up from baseboard top,', 'as it sits'], size=10.5, fill=C['primary'], weight=700,
                anchor='end', lead=11.5)
        lys = spread([Y(m) for m, _ in from_base], 13.5)
        for (m, lbl), yy in zip(from_base, lys):
            g.line(X0 - 5, Y(m), X0, Y(m), stroke=C['primary'], sw=1)
            g.line(X0 - 5, Y(m), X0 - 20, yy, stroke=C['primary'], sw=0.9)
            g.text(X0 - 23, yy + 4, lbl, size=11, fill=C['primary'], anchor='end')
    for i, nt in enumerate(notes):
        g.text(12, h - 8 - (len(notes) - 1 - i) * 14, nt, size=10.5, fill=C['muted'])
    return g.render()


# ---------------------------------------------------------------------------
# bedroom rail
# ---------------------------------------------------------------------------
def rail_ends(fid):
    """Bedroom rail ends in plan: mitred self-return at the niche line; butt and scribe at an inside corner."""
    w, h = 880, 318
    g = Svg(w, h, fid, 'Bedroom rail ends in plan',
            'Looking down. Rail projection p is not known until the rail is bought.')
    s = 15.0    # px per inch, both ways
    p = 0.75    # projection drawn as a symbol
    wall_t = 2.2 * s

    # BR-1: niche opening line ------------------------------------------------
    ox, oy = 24, 104
    g.text(ox, 22, 'BR-1  Wall A, west end at the niche opening line', size=13, weight=700)
    g.text(ox, 39, 'Plan, looking down at rail height. Station 0.', size=11, fill=C['muted'])
    g.rect(ox, oy - wall_t, 380, wall_t, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.text(ox + 6, oy - wall_t - 15, 'north wall: same plane continues into the niche', size=10.5, fill=C['muted'])
    x0 = ox + 160
    g.poly([(x0, oy), (ox + 380, oy), (ox + 380, oy + p * s), (x0 + p * s, oy + p * s)], fill=C['railfill'],
           stroke=C['primary'], sw=1.6)
    g.poly([(x0, oy), (x0 + p * s, oy + p * s), (x0, oy + p * s)], fill='#ffffff', stroke=C['primary'], sw=1.6)
    g.line(x0, oy - wall_t - 8, x0, oy + 86, stroke=C['fg'], sw=1.1, dash='8 3 2 3')
    g.text(x0 - 10, oy + 30, 'NICHE SIDE', size=10.5, fill=C['muted'], anchor='end', weight=700)
    g.text(x0 - 10, oy + 44, 'no rail · no frames', size=10.5, fill=C['muted'], anchor='end')
    g.text(x0 - 10, oy + 58, 'baseboard continues', size=10.5, fill=C['muted'], anchor='end')
    g.text(ox + 380, oy + p * s + 16, 'NEW 2" rail →', size=11, fill=C['primary'], anchor='end', weight=700)
    g.line(x0 + p * s * 0.5, oy + p * s * 0.75, x0 + 46, oy + 40, stroke=C['fg'], sw=0.8)
    g.lines(x0 + 50, oy + 44, ['mitred self-return:', '45° on the run + a return piece', 'of the same profile, back to the wall'],
            size=11)
    g.text(x0 + 6, oy + 100, 'station 0 = niche opening line', size=11, weight=700)
    g.text(x0 + 6, oy + 114, '(string pulled from the Wall D face)', size=10.5, fill=C['muted'])
    vdim(g, ox + 394, oy, oy + p * s, 'proj.', size=10.67, color=C['open'])
    y = oy + 142
    y = g.note(ox, y, 'rec', 'REC', ['Room spec: the rail “stops at the niche boundary… with a neat return”.'])
    y = g.note(ox, y, 'prop', 'PROP', ['Outer face of the return on station 0; cut from the same stick.'])
    g.note(ox, y, 'unk', 'UNK', ['Rail projection off the wall is unknown until bought (drawn 3/4").'])

    # BR-2: inside corner -----------------------------------------------------
    bx = 478
    cx = 770
    g.text(bx, 22, 'BR-2  Rail at an inside corner (three ends)', size=13, weight=700)
    g.text(bx, 39, 'Wall A east · Wall C east · Wall C west (entry corner).', size=11, fill=C['muted'])
    g.rect(bx, oy - wall_t, cx + wall_t - bx, wall_t, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.rect(cx, oy - wall_t, wall_t, 150, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.rect(bx, oy, cx - bx, p * s, fill=C['railfill'], stroke=C['primary'], sw=1.6)
    g.line(cx, oy, cx, oy + p * s, stroke=C['primary'], sw=2.6)
    g.text(bx + 6, oy + p * s + 16, 'NEW 2" rail', size=11, fill=C['primary'], weight=700)
    g.line(cx - 3, oy + p * s / 2, cx - 58, oy + 44, stroke=C['fg'], sw=0.8)
    g.text(cx - 62, oy + 48, 'square cut, scribed tight', size=11, anchor='end')
    g.text(cx - 62, oy + 62, 'to the adjoining plaster', size=11, anchor='end')
    g.text(cx - 10, oy + 104, 'adjoining wall: no rail', size=10.5, fill=C['muted'], anchor='end')
    y = oy + 142
    y = g.note(bx, y, 'rec', 'REC', ['Walls B and D carry no rail and no frames.'])
    y = g.note(bx, y, 'prop', 'PROP', ['Butt and scribe. Cope only where two rails meet; none do.'])
    g.note(bx, y, 'unk', 'UNK', ['Any casing within about 1" of a corner at 35–37.'])
    return g.render()


def scarf_zones(fid, walls):
    """Rail stock: one 12 ft length per wall preferred; where a scarf may sit if 8 ft stock is used."""
    s = 4.2
    ML = 70
    w = ML + 126 * s + 60
    row_h = 94
    h = 36 + row_h * len(walls) + 78
    g = Svg(w, h, fid, 'Bedroom rail: stock length and scarf zones')
    g.text(12, 20, 'BR-3  Rail length against stock', size=13, weight=700)
    for i, wl in enumerate(walls):
        y = 60 + i * row_h
        L = wl['length']
        X = lambda v: ML + v * s
        g.text(12, y + 4, f"Wall {wl['id']}", size=12, weight=700)
        for a, b in wl['frame_x']:
            g.rect(X(a), y - 20, (b - a) * s, 40, fill='#f1f6f8', stroke=C['border'], sw=0.8)
        lo, hi = L - 96, 96
        g.rect(X(0), y - 5, lo * s, 10, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=0.7)
        g.rect(X(hi), y - 5, (L - hi) * s, 10, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=0.7)
        g.rect(X(0), y - 4, L * s, 8, fill='none', stroke=C['primary'], sw=1.6)
        g.rect(X(lo), y - 4, (hi - lo) * s, 8, fill=C['railfill'], stroke=C['primary'], sw=1.6)
        for a, b, lbl in wl['prop_zones']:
            g.rect(X(a), y - 11, (b - a) * s, 22, fill='none', stroke=C['open'], sw=1.2, dash='4 2')
            g.text(X((a + b) / 2), y - 15, lbl, size=10, fill=C['open'], anchor='middle', weight=700)
        hdim(g, X(0), X(L), y + 36, f'{inch(L)} run', size=11, weight=700)
        g.text(X(lo), y + 21, f'{fr(lo)}', size=10, anchor='middle', fill=C['crimson'])
        g.text(X(hi), y + 21, '96', size=10, anchor='middle', fill=C['crimson'])
        g.text(X(0) - 4, y + 21, '0', size=10, anchor='end', fill=C['muted'])
    yb = 36 + row_h * len(walls) + 6
    yb = g.note(12, yb, 'rec', 'REC', ['One 12 ft length per wall is the preferred buy (two 12 ft sticks cover Walls A & C).',
                                       'Both runs are longer than 8 ft stock.'])
    g.note(12, yb, 'prop', 'PROP', ['If scarfed: 45° glued lap over a located stud inside a dashed zone (“4\" gap” = the 4" horizontal',
                                    'reveal between Wall C frames, stations 34-13/16–38-13/16 & 81-13/16–85-13/16). Hatched ends cannot hold a 96" joint.'])
    return g.render()


# ---------------------------------------------------------------------------
# shared: frame corner and tape-fit order
# ---------------------------------------------------------------------------
def frame_corner(fid):
    """Typical frame corner (long point, sight opening, tape line) and the tape-fit order."""
    w, h = 880, 332
    g = Svg(w, h, fid, 'Typical frame corner and tape-fit order')
    s = 30.0
    f = 1.25

    # PF-1 (left region, x 0-440) ---------------------------------------------
    g.text(16, 22, 'PF-1  Typical frame corner (every frame)', size=13, weight=700)
    ox, oy = 150, 88
    g.rect(ox - 0.9 * s, oy - 0.9 * s, 5.6 * s + 0.9 * s, 0.9 * s, fill='#dbe9f6', stroke='#7aa3cf', sw=0.8, dash='3 2')
    g.rect(ox - 0.9 * s, oy, 0.9 * s, 4.4 * s, fill='#dbe9f6', stroke='#7aa3cf', sw=0.8, dash='3 2')
    g.text(ox - 0.45 * s + 4, oy + 3.4 * s, 'tape', size=10, fill='#3f6a9a', anchor='middle', rot=-90)
    g.text(ox + 3.4 * s, oy - 0.9 * s + 17, 'tape: outside the line', size=10, fill='#3f6a9a', anchor='middle')
    g.poly([(ox, oy), (ox + 5.6 * s, oy), (ox + 5.6 * s, oy + f * s), (ox + f * s, oy + f * s)], fill=C['newfill'],
           stroke=C['primary'], sw=1.6)
    g.poly([(ox, oy), (ox + f * s, oy + f * s), (ox + f * s, oy + 4.4 * s), (ox, oy + 4.4 * s)], fill=C['newfill'],
           stroke=C['primary'], sw=1.6)
    g.line(ox, oy, ox + f * s, oy + f * s, stroke=C['primary'], sw=1.4)
    g.circle(ox, oy, 3.4, fill=C['crimson'])
    g.line(ox - 3, oy - 3, ox - 26, oy - 30, stroke=C['fg'], sw=0.8)
    g.lines(ox - 30, oy - 46, ['outside long point'], size=11, anchor='end', weight=700)
    g.lines(ox - 30, oy - 32, ['= pencil line', '= schedule size'], size=10.5, anchor='end')
    vdim(g, ox + 5.6 * s + 14, oy, oy + f * s, 'face', size=10.67, color=C['open'], weight=700)
    tx, ty = ox + f * s + 14, oy + f * s + 26
    g.text(tx, ty, 'sight opening = outside minus 2 × face', size=11, weight=700)
    g.lines(tx, ty + 17, ['face width: measure the bought stick', '(1-1/4" on the recorded shortlist)'], size=10.67,
            fill=C['open'])
    g.lines(tx, ty + 51, ['same profile edge outward on all four', 'moulding sits INSIDE the pencil line'], size=10.5,
            fill=C['muted'])
    y = 262
    y = g.note(16, y, 'rec', 'REC', ['Schedule sizes are outside long point to long point.'])
    g.note(16, y, 'rec', 'REC', ['Tape goes outside the pencil line; mitres at 45°, glued.'])

    # PF-2 (right region, x 460-880) --------------------------------------------
    rx = 462
    g.line(446, 12, 446, h - 12, stroke=C['border'], sw=1)
    g.text(rx, 22, 'PF-2  Tape-fit order, one frame', size=13, weight=700)
    bx, by, W, H, t = rx + 8, 50, 170, 120, 13
    g.path(band_path(bx, by, W, H, t), fill=C['newfill'], rule='evenodd')
    g.rect(bx, by, W, H, stroke=C['primary'], sw=1.5)
    g.rect(bx + t, by + t, W - 2 * t, H - 2 * t, stroke=C['primary'], sw=0.8)
    for (x1, y1, x2, y2) in ((bx, by, bx + t, by + t), (bx + W, by, bx + W - t, by + t),
                             (bx, by + H, bx + t, by + H - t), (bx + W, by + H, bx + W - t, by + H - t)):
        g.line(x1, y1, x2, y2, stroke=C['primary'], sw=1)
    for n, (x, yy) in zip('1223', ((bx + W / 2, by + H - t / 2), (bx + t / 2, by + H / 2), (bx + W - t / 2, by + H / 2),
                                   (bx + W / 2, by + t / 2))):
        g.circle(x, yy, 9, fill='#ffffff', stroke=C['fg'], sw=1)
        g.text(x, yy + 4, n, size=11.5, weight=700, anchor='middle')
    g.lines(bx + W + 20, by + 14, ['1  bottom piece, on the line', '2  two sides, square to it',
                                   '3  top piece, cut a hair long,', '    trimmed to close both mitres',
                                   'then: mitres closed, diagonals', 'equal, 4" reveals at the spacer'],
            size=11, lead=17)
    y = 204
    y = g.note(rx, y, 'rec', 'REC', ['Pencil the rectangle. Dry-fit four separate pieces on the', 'wall with painter’s tape. Check, then fix each piece.'])
    y = g.note(rx, y, 'prop', 'PROP', ['The 1 → 2 → 3 order and the diagonal check are', 'suggested practice, not a recorded rule.'])
    g.note(rx, y, 'rec', 'REC', ['No bench jig, no preassembled frames (Nov 10).', 'Recut an open mitre; filler does not fix it.'])
    return g.render()


def outlet_band(fid, base_top=9.5, frame_bottom=13.5):
    """Outlet plate centred in the finished 4 in. gap above the baseboard (owner, Dec 4 & Dec 7)."""
    s = 20.0
    w, h = 540, 412
    g = Svg(w, h, fid, 'Outlet plate, horizontal-only and centred in the 4 in. gap above the baseboard')
    g.text(12, 22, 'DV-1  Outlet plate: horizontal-only, centred in the 4" gap', size=13, weight=700)
    ox = 118
    aff = (base_top + frame_bottom) / 2
    Y = lambda v: 46 + (15.6 - v) * s
    g.rect(ox, Y(15.6), 300, (15.6 - 7.8) * s, fill=C['wall'], stroke=C['border'], sw=1)
    g.rect(ox, Y(base_top), 300, (base_top - 7.8) * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.line(ox, Y(base_top), ox + 300, Y(base_top), stroke=C['fg'], sw=1.2)
    g.rect(ox + 14, Y(15.6), 272, (15.6 - frame_bottom) * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.text(ox + 150, Y(14.55) + 4, 'lower frame: its bottom edge is the start of the trim', size=10, anchor='middle',
           fill=C['primary'])
    pw, ph = 4.5, 2.75
    px = ox + 150 - pw * s / 2
    g.rect(px, Y(aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.3, rx=2)
    g.line(ox - 6, Y(aff), ox + 306, Y(aff), stroke=C['crimson'], sw=1, dash='10 3 2 3')
    g.circle(ox + 150 - 0.85 * s, Y(aff), 2.0, fill=C['fg'])
    g.circle(ox + 150 + 0.85 * s, Y(aff), 2.0, fill=C['fg'])
    g.text(px - 8, Y(aff) - 7, 'horizontal plate', size=9.5, anchor='end')
    g.text(px - 8, Y(aff) + 15, '4-1/2 × 2-3/4', size=9.5, anchor='end')
    vdim(g, ox - 16, Y(aff), Y(frame_bottom), '2"', size=11, side='left', weight=700)
    vdim(g, ox - 16, Y(base_top), Y(aff), '2"', size=11, side='left', weight=700)
    vdim(g, px + pw * s + 22, Y(aff + ph / 2), Y(frame_bottom), '5/8"', size=10.5, color=C['open'])
    vdim(g, px + pw * s + 22, Y(base_top), Y(aff - ph / 2), '5/8"', size=10.5, color=C['open'])
    g.text(ox + 306, Y(aff) - 5, 'plate centre', size=9.5, fill=C['crimson'], anchor='end')
    g.text(ox + 6, Y(8.55), 'RETAINED baseboard: top as it sits', size=10, fill=C['fg'], halo=True)
    y = 226
    y = g.note(12, y, 'lock', 'LOCKED', ['Owner direction: horizontal-only orientation (zero vertical receptacles),',
                                         'centred in the 4" gap above the baseboard.'], lead=13)
    y = g.note(12, y, 'rec', 'REC', ['Set half-way between the baseboard top as it sits and',
                                     'the frame’s bottom edge. Standard plate 4-1/2" × 2-3/4".'], lead=13)
    y = g.note(12, y, 'prop', 'OPEN', ['Standard plate leaves 5/8" clear top & bottom in 4" gap;',
                                       'exact plate style/height OPEN (confirm before trim).'], lead=13)
    y = g.note(12, y, 'rec', 'REC', ['Electrical record assigns shared room circuit #10.',
                                     'The 4" gap is never resized.'], lead=13)
    g.note(12, y, 'lock', 'LOCKED', ['One Bedroom spot uses an existing baseboard opening;',
                                     'new 12/2 on shared circuit; unused holes: patch over.'], lead=13)
    return g.render()


def projection_order(fid, with_rail=True):
    """Diagrammatic section (not to scale): projection order to check at the trim counter."""
    w, h = 480, 262
    g = Svg(w, h, fid, 'Projection order to check at the trim counter (diagram, not to scale)')
    g.text(12, 22, 'RT-1  Projection order (diagram, not to scale)', size=13, weight=700)
    wx = 86
    g.rect(wx - 22, 40, 22, 170, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.1)
    g.text(wx - 28, 126, 'wall', size=10.5, fill=C['muted'], anchor='end')
    items = [('RETAINED high trim', 48, 16, 30, 'ret', 'projection not recorded'),
             ('NEW frame moulding', 84, 12, 12, 'new', 'frame projection'),
             ('NEW 2" rail' if with_rail else None, 116, 16, 22, 'new', 'rail projection'),
             ('RETAINED door casing edge', 150, 22, 30, 'ret', 'edge thickness not recorded'),
             ('RETAINED baseboard', 186, 24, 34, 'ret', 'baseboard top & projection not recorded')]
    for name, y, hh, proj, kind, note in items:
        if not name:
            continue
        if kind == 'ret':
            g.rect(wx, y, proj, hh, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9, dash='2 2')
        else:
            g.rect(wx, y, proj, hh, fill=C['newfill'], stroke=C['primary'], sw=1.4)
        g.text(wx + 46, y + hh / 2 + 1, name, size=11, weight=700 if kind == 'new' else None)
        g.text(wx + 46, y + hh / 2 + 14, note, size=10.67, fill=C['open'] if kind == 'new' else C['muted'])
    y = 232
    if with_rail:
        y = g.note(12, y, 'prop', 'PROP', ['Check samples: frame shallower than rail, rail shallower than casing.'], lead=13)
    else:
        y = g.note(12, y, 'prop', 'PROP', ['Check samples: frame shallower than casing edge and baseboard top.'], lead=13)
    g.note(12, y - 2, 'unk', 'UNK', ['Every retained projection: measure on the wall.'], lead=13)
    return g.render()


# ---------------------------------------------------------------------------
# Living / Dining
# ---------------------------------------------------------------------------
def device_rule(fid, show_r1=True):
    """Living/Dining outlets: horizontal-only orientation (owner, Dec 4 & Dec 7), optionally alongside the superseded R1 figure."""
    s = 8.2
    w, h = (900 if show_r1 else 740), 536
    g = Svg(w, h, fid, 'Outlets: horizontal-only plate in the 4 in. gap or existing opening on room circuit')
    g.text(12, 22, 'DV-2  Outlets: horizontal-only — new opening in 4" gap, or existing opening on room circuit', size=13, weight=700)
    top, bot = 40.0, 2.0
    f = 1.25
    Y = lambda v: 64 + (top - v) * s
    panels = (('new', 'New opening, on room circuit', 'horizontal-only, centred in 4" gap', 160),
              ('reuse', 'Existing opening, on room circuit', 'horizontal plate; unused: patch over', 450)) if not show_r1 else (
              ('new', 'New opening, on room circuit', 'horizontal-only, centred in gap', 150),
              ('reuse', 'Existing opening, on room circuit', 'horizontal plate; unused: patch over', 420),
              ('r1', 'R1 drawing (superseded)', '18" AFF vertical inside frame', 690))
    for kind, t1, t2, ox in panels:
        col = C['crimson'] if kind == 'r1' else C['fg']
        g.text(ox + 100, 42, t1, size=11.5, weight=700, anchor='middle', fill=col)
        g.text(ox + 100, 56, t2, size=10.5, anchor='middle', fill=col)
        g.rect(ox, Y(top), 200, (top - bot) * s, fill=C['wall'], stroke=C['border'], sw=1)
        g.rect(ox, Y(9.5), 200, (9.5 - bot) * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
        g.line(ox, Y(9.5), ox + 200, Y(9.5), stroke=C['fg'], sw=1.1)
        fx, fw = ox + 16, 168
        y1, hh = Y(37), 23.5 * s
        g.path(band_path(fx, y1, fw, hh, f * s), fill=C['newfill'], rule='evenodd')
        g.rect(fx, y1, fw, hh, stroke=C['primary'], sw=1.6)
        g.rect(fx + f * s, y1 + f * s, fw - 2 * f * s, hh - 2 * f * s, stroke=C['primary'], sw=0.7, dash='2 2')
        g.text(ox + 100, Y(31), 'lower frame', size=10.5, anchor='middle', fill=C['primary'], halo=True)
        cx = ox + 100
        if kind == 'new':
            pw, ph, aff = 4.5, 2.75, 11.5
            g.rect(cx - pw * s / 2, Y(aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.2, rx=1.5)
            g.line(ox + 6, Y(aff), ox + 194, Y(aff), stroke=C['crimson'], sw=0.9, dash='10 3 2 3')
            g.circle(cx - 0.85 * s, Y(aff), 1.6, fill=C['fg'])
            g.circle(cx + 0.85 * s, Y(aff), 1.6, fill=C['fg'])
            g.text(cx, Y(22.5), 'no plate inside the frame', size=10, anchor='middle', fill=C['muted'], italic=True, halo=True)
            marks = [(9.5, 'base top, as it sits'), (11.5, '+2" plate centre'), (13.5, '+4" trim starts')]
            mys = spread([Y(m) for m, _ in marks], 13)
            for (m, lbl), yy in zip(marks, mys):
                g.line(ox - 6, Y(m), ox, Y(m), stroke=C['fg'], sw=0.9)
                g.line(ox - 6, Y(m), ox - 11, yy, stroke=C['fg'], sw=0.9)
                g.text(ox - 14, yy + 4, lbl, size=10.5, anchor='end', weight=700 if 'centre' in lbl else None)
        elif kind == 'reuse':
            # Horizontal-only 4.5" x 2.75" dashed faceplate (zero vertical towers; kept spot reuses opening; unused holes patched)
            pw, ph, aff = 4.5, 2.75, 5.75
            g.rect(cx - pw * s / 2, Y(aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.15, dash='3 2', rx=1.5)
            g.circle(cx - 0.85 * s, Y(aff), 1.5, fill=C['muted'])
            g.circle(cx + 0.85 * s, Y(aff), 1.5, fill=C['muted'])
            g.text(cx + pw * s / 2 + 8, Y(aff) + 4, '?', size=13, weight=700, fill=C['muted'], halo=True)
            g.text(cx, Y(22.5), 'no plate inside the frame', size=10.67, anchor='middle', fill=C['muted'], italic=True, halo=True)
            g.text(cx, Y(11.5) + 4, 'kept spot: verify position (unused holes: patch)', size=10.67, anchor='middle', fill=C['fg'], halo=True)
        else:
            pw, ph, aff = 2.75, 4.5, 18.0
            g.rect(cx - pw * s / 2, Y(aff + ph / 2), pw * s, ph * s, fill='none', stroke=C['crimson'], sw=1.1, dash='2.5 2')
            cx0, cx1 = cx - pw * s / 2 - 7, cx + pw * s / 2 + 7
            g.line(cx0, Y(aff + ph / 2) - 7, cx1, Y(aff - ph / 2) + 7, stroke=C['crimson'], sw=1.6)
            g.line(cx0, Y(aff - ph / 2) + 7, cx1, Y(aff + ph / 2) - 7, stroke=C['crimson'], sw=1.6)
            g.tag(cx, Y(26.5), 'NOT USED IN THESE ROOMS', kind='hold', size=9.5, anchor='middle')
    y = Y(bot) + 26
    y = g.note(12, y, 'lock', 'LOCKED', ['Owner direction: all room receptacles on trimmed walls are horizontal-only (zero vertical):',
                                         'centred in the 4" gap above the baseboard, or at a kept existing opening (unused old holes: patch flush).'])
    y = g.note(12, y, 'lock', 'LOCKED', ['No old-panel circuit is kept: TWO shared room circuits daisy-chain',
                                         'outlets from the attic spine & junction boxes (not individual home runs per outlet).'])
    y = g.note(12, y, 'rec', 'REC', ['Electrical record split: circuit #10 Living & Bedroom; #17 Dining. Standard horizontal plate',
                                     'is 4-1/2" × 2-3/4" (5/8" clear top/bottom in 4" gap; plate style/height selection OPEN).'])
    g.note(12, y, 'lock', 'LOCKED', ['18" AFF vertical was for the laundry-closet receptacle only — never used in these rooms.'])
    return g.render()


def access_interface(fid, bands, top_frame_label='upper frame'):
    """Outlet rough-in in a lath-and-plaster wall: the two planned methods, and what is marked per outlet.

    A typical diagram of one stud bay. It routes no particular outlet and promises nothing about a cavity.
    bands = the room's trim stack, as for stack_strip (kinds: ret, frame, rail).
    """
    sv = 2.9                       # px per inch, vertical only
    top_v = 147.0
    ceil = 121.5
    oy = 62
    w, h = 940, oy + top_v * sv + 22
    g = Svg(w, h, fid, 'Outlet rough-in in a lath-and-plaster wall: the two planned methods',
            'Diagram of one stud bay. Heights to scale, widths not. Typical only.')
    g.text(12, 22, 'AC-1  Outlet rough-in in a lath-and-plaster wall: the two planned methods', size=13, weight=700)
    g.text(12, 39, 'One stud bay, as a diagram. Heights to scale, widths not. Typical only: this drawing routes no outlet.',
           size=11, fill=C['muted'])
    Y = lambda v: oy + (top_v - v) * sv
    # column 1: the wall face with its trim
    ax, aw = 34, 112
    g.text(ax + aw / 2, Y(top_v) + 12, 'wall face', size=10.5, anchor='middle', weight=700)
    g.rect(ax, Y(ceil), aw, ceil * sv, fill=C['wall'], stroke=C['fg'], sw=1.1)
    # column 2: the same bay behind the plaster
    bx, bw = 190, 138
    g.text(bx + bw / 2, Y(top_v) + 12, 'same bay, behind the plaster', size=10.5, anchor='middle', weight=700)
    g.rect(bx, Y(ceil), bw, ceil * sv, fill=f'url(#{fid}-ctx)', stroke=C['fg'], sw=1.1, op=0.9)
    for sx in (bx, bx + bw - 8):
        g.rect(sx, Y(ceil), 8, ceil * sv, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=0.8)
    g.rect(bx - 8, Y(ceil + 3.2), bw + 16, 3.2 * sv, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=0.9)
    g.text(bx + bw + 14, Y(ceil + 1.6) + 4, 'top plate', size=10, fill=C['muted'])
    g.text(bx + bw / 2, Y(ceil + 15.5), 'ATTIC', size=11, anchor='middle', weight=700, fill=C['muted'])
    g.text(bx + 14, Y(4) , 'stud', size=9.5, fill=C['muted'], rot=-90)
    for b in bands:
        y, hh = Y(b['y1']), (b['y1'] - b['y0']) * sv
        st = FRAME_STYLE[b.get('status', 'locked')]
        if b['kind'] == 'ret':
            g.rect(ax, y, aw, hh, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
        elif b['kind'] == 'rail':
            g.rect(ax, y, aw, hh, fill=C['railfill'], stroke=st[0], sw=1.4)
            g.line(bx + 8, y + hh / 2, bx + bw - 8, y + hh / 2, stroke='#9fb9c4', sw=hh, dash='6 5')
        elif b['kind'] == 'frame':
            g.path(band_path(ax + 12, y, aw - 24, hh, 1.25 * sv), fill=st[1], rule='evenodd')
            g.rect(ax + 12, y, aw - 24, hh, stroke=st[0], sw=1.4, dash=st[2])
            g.rect(bx + 18, y, bw - 36, hh, stroke='#9fb9c4', sw=1, dash='6 5')
        if b.get('label'):
            g.text(ax + aw / 2, y + hh / 2 + 4, b['label'], size=9.5, anchor='middle', halo=True)
    cx = bx + bw / 2
    g.text(cx + 5, Y(ceil - 13), 'trim outline', size=9, fill='#6f8f9c', anchor='start', halo=True)
    # (1) entry through the top plate only
    g.line(cx, Y(ceil + 3.2) - 3, cx, Y(ceil) + 3, stroke=C['fg'], sw=4)
    # (2) fish line in the cavity: a line, not a bored hole; broken where an obstruction may be
    g.line(cx, Y(ceil) + 5, cx, Y(84), stroke=C['primary'], sw=1.4, dash='3 4')
    g.line(cx, Y(72), cx, Y(13.2), stroke=C['primary'], sw=1.4, dash='3 4')
    # unknown blocking / fire-stop, unknown old wiring
    g.line(bx + 8, Y(78), bx + bw - 8, Y(78), stroke=C['crimson'], sw=3, dash='7 5')
    g.text(cx, Y(78) - 6, '?', size=14, weight=700, fill=C['crimson'], anchor='middle', halo=True)
    for xo in (24, 30):
        g.line(bx + xo, Y(108), bx + xo, Y(56), stroke=C['crimson'], sw=1, dash='2 3')
    g.text(bx + 38, Y(96), '?', size=13, weight=700, fill=C['crimson'], halo=True)
    # (3) outlet opening in the gap above the baseboard
    g.rect(cx - 15, Y(12.875), 30, 2.75 * sv, fill='#ffffff', stroke=C['fg'], sw=1.3)
    # (4) controlled selective opening: place and size not set here
    g.rect(cx + 12, Y(60), 34, 30, fill=C['opensoft'], stroke=C['open'], sw=1.3, dash='4 3')
    g.text(cx + 29, Y(60) + 20, '?', size=13, weight=700, fill=C['open'], anchor='middle')
    g.text(cx + 6, Y(ceil + 8.0) + 4, 'same bay?', size=10.67, fill=C['crimson'], weight=700, halo=True)
    for n, (tx, ty) in zip('1234', ((cx - 30, Y(11.5)), (cx - 14, Y(ceil + 8.0)), (cx + 16, Y(100)), (cx + 60, Y(60) + 15))):
        g.circle(tx, ty, 8.5, fill='#ffffff', stroke=C['fg'], sw=1.1)
        g.text(tx, ty + 4, n, size=11, weight=700, anchor='middle')
    # numbered key
    kx = 404
    ky = 84
    rows = [('1', ['Room side first. Horizontal-only plate (standard 4-1/2" × 2-3/4"): use a', 'suitable existing opening, or cut a new one in the 4" gap.']),
            ('2', ['Then find the same stud bay from above, by a checked reference or', 'inspection. Attic access alone does not locate the outlet.']),
            ('3', ['Only then choose the method. Attic drill-down: entry through the top', 'plate and a fish line down the cavity. A line, not a bored hole.']),
            ('4', ['Or a controlled local opening with a flush patch. Its place and', 'size are chosen per outlet; shown here only as a symbol.'])]
    for n, lines in rows:
        g.circle(kx + 9, ky - 4, 8.5, fill='#ffffff', stroke=C['fg'], sw=1.1)
        g.text(kx + 9, ky, n, size=11, weight=700, anchor='middle')
        for i, ln in enumerate(lines):
            g.text(kx + 26, ky + i * 14, ln, size=10.5)
        ky += len(lines) * 14 + 9
    g.line(kx + 2, ky - 2, kx + 22, ky - 2, stroke=C['crimson'], sw=3, dash='7 5')
    g.text(kx + 30, ky + 2, 'blocking or fire-stop: may be there; height not known', size=10.5)
    ky += 18
    g.line(kx + 8, ky - 8, kx + 8, ky + 4, stroke=C['crimson'], sw=1, dash='2 3')
    g.line(kx + 14, ky - 8, kx + 14, ky + 4, stroke=C['crimson'], sw=1, dash='2 3')
    g.text(kx + 30, ky + 2, 'old knob-and-tube wiring: may be in the bay; not mapped', size=10.5)
    ky += 24
    ky = g.note(kx, ky, 'lock', 'LOCKED', ['Owner direction: horizontal-only orientation (zero vertical; standard 4-1/2" × 2-3/4")',
                                           'centred in the 4" gap or at a kept existing opening.'])
    ky = g.note(kx, ky, 'rec', 'REC', ['Walls are lath and plaster; obstructions in the cavities are',
                                               'expected. Both methods are ordinary planned ones and neither',
                                               'is the default: the choice follows once the outlet and its bay are',
                                               'located. No bay is promised clear; no opening is ruled out.'])
    ky = g.note(kx, ky, 'rec', 'REC', ['The method used is marked at each outlet, here and in the electrical',
                                       'record. Where it is not evidenced, it stays not chosen.'])
    ky = g.note(kx, ky, 'rec', 'REC', ['Outlet openings: the existing receptacle cut-out attachment is',
                                       'accepted (owner). Other accessories are looked up separately.'])
    g.note(kx, ky, 'prop', 'PROP', ['Mark every opening and patch on this sheet before frames are taped.',
                                    'A patch must be flush and primed where a moulding crosses it.'])
    return g.render()


def overmantel(fid, m0=52.5, m1=117.5, shelf=48.25):
    """Living south overmantel & plumb flank rule [RUL-20261207-26..30]: 65 in. shelf, 58-3/4 in. body, 48-1/4 in. shelf top, LS-U2 65x43-3/4."""
    s = 3.5
    ovh = 3.125
    x_lo, x_hi, top = 36.0, 134.0, 108.0
    ox, oy = 46, 74
    w, h = 880, oy + top * s + 24
    g = Svg(w, h, fid, 'Living south overmantel and 4 in. shelf-end reveal rule')
    g.text(12, 22, 'MT-1  Fireplace shelf-end 4" plumb rule & LS-U2 overmantel', size=13, weight=700)
    g.text(12, 39, 'Part elevation, equal horizontal and vertical scale: 65" shelf (3-1/8" overhang past 58-3/4" body) at 48-1/4" AFF.', size=11,
           fill=C['muted'])
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda v: oy + (top - v) * s
    Wp = (x_hi - x_lo) * s
    g.rect(X(x_lo), Y(top), Wp, top * s, fill=C['wall'], stroke=C['fg'], sw=1.2)
    g.rect(X(x_lo), Y(106), Wp, 2 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    bx0, bx1 = m0 + ovh, m1 - ovh
    for a, b in ((x_lo, bx0), (bx1, x_hi)):
        g.rect(X(a), Y(9.5), (b - a) * s, 9.5 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.rect(X(bx0), Y(shelf - 2.25), (bx1 - bx0) * s, (shelf - 2.25) * s, fill='#faf8f3', stroke=C['fg'], sw=1.15)
    g.rect(X(m0), Y(shelf), (m1 - m0) * s, 2.25 * s, fill='#faf8f3', stroke=C['fg'], sw=1.25)
    cl = (m0 + m1) / 2
    st = FRAME_STYLE['locked']
    f = 1.25
    a, b = m0, m1
    yb, yt = 56.25, 100.0
    g.path(band_path(X(a), Y(yt), (b - a) * s, (yt - yb) * s, f * s), fill=st[1], rule='evenodd')
    g.rect(X(a), Y(yt), (b - a) * s, (yt - yb) * s, stroke=st[0], sw=st[3])
    for (fa, fb) in ((x_lo, m0 - 4), (m1 + 4, x_hi)):
        for (y0, y1) in ((41, 100), (13.5, 37)):
            g.rect(X(fa), Y(y1), (fb - fa) * s, (y1 - y0) * s, fill=st[1], stroke=st[0], sw=st[3])
    g.text(X((x_lo + m0 - 4) / 2), Y(70), 'flank', size=10.67, anchor='middle', fill=C['primary'], rot=-90)
    g.text(X((m1 + 4 + x_hi) / 2), Y(70), 'flank', size=10.67, anchor='middle', fill=C['primary'], rot=-90)
    g.line(X(cl), Y(top) - 8, X(cl), Y(0) + 8, stroke=C['crimson'], sw=1.1, dash='10 3 2 3')
    g.text(X(cl), Y(top) - 13, 'fireplace CL 85"', size=10.67, fill=C['crimson'], anchor='middle', weight=700)
    # Mantel label pill offset >1.0" right of CL and raised well clear of Y(16) 7-1/8" dims (Item 5)
    mp_x = X(cl + 1.2)
    mp_w = 110
    g.rect(mp_x, Y(41), mp_w, 40, fill='#ffffff', stroke=C['border'], sw=0.8, rx=3, op=0.97)
    g.lines(mp_x + mp_w / 2, Y(41) + 12, ['65" SHELF @ 48-1/4"', '58-3/4" body (calc.)', '3-1/8" overhangs'], size=10.67, anchor='middle',
            lead=12.5, halo=True)
    # LS-U2 label shifted into right half of 65" opening (>1.5" clear of CL 85" and inside 116.25" inner edge)
    g.lines(X(cl + 15.8), Y((yb + yt) / 2) - 19, ['LS-U2', '≈65" × ≈43-3/4"', '≈8" gap (open)', 'hold 4", cut to fit'], size=10.67, anchor='middle',
            lead=13.0, weight=700, halo=True)
    hdim(g, X(m0 - 4), X(m0), Y(74), '4"', size=10.67, color=C['open'])
    hdim(g, X(m1), X(m1 + 4), Y(74), '4"', size=10.67, color=C['open'])
    hdim(g, X(m0 - 4), X(bx0), Y(15), '7-1/8"', size=10.67, color=C['open'], raise_by=4)
    hdim(g, X(bx1), X(m1 + 4), Y(15), '7-1/8"', size=10.67, color=C['open'], raise_by=4)
    vdim(g, X(cl - 24), Y(shelf), Y(yb), '≈8" (open)', size=10.67, color=C['open'])
    vdim(g, X(cl + 18), Y(yt), Y(104), '4"', size=10.67, color=C['open'])
    xr = X(x_hi)
    marks = [0, 9.5, 13.5, 37, 41, shelf, yb, 100, 104]
    mys = spread([Y(m) for m in marks], 13.0)
    for m, yy in zip(marks, mys):
        g.line(xr, Y(m), xr + 5, Y(m), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(m), xr + 10, yy, stroke=C['fg'], sw=0.9)
        extra = '  shelf' if m == shelf else ('  LS-U2' if m == yb else '')
        g.text(xr + 13, yy + 4, (inch(m) if m else '0"') + extra, size=10.67)
    nx = xr + 98
    y = 86
    y = g.note(nx, y, 'lock', 'LOCKED', ['Space 4" from furthest-projecting 65" shelf', 'end so upper & lower stiles stay plumb', '(≈7-1/8" off 58-3/4" body). Zero notching.'])
    y = g.note(nx, y, 'lock', 'LOCKED', ['LS-U2 width matches 65" shelf (4" to side', 'frames); 3 upper, 2 lower frames total.'])
    y = g.note(nx, y, 'prop', 'OPEN', ['≈8" clear above 48-1/4" shelf for objects', '(56-1/4"–100" AFF, ≈43-3/4" H): working', 'value open for owner.'])
    y = g.note(nx, y, 'rec', 'REC', ['Cut to fit on site: every frame holds 4"', 'from the shelf end; sizes are approximate.'])
    g.note(nx, y, 'prop', 'OPEN', ['Re-tape Living rail: 104" room spec versus', '103-1/2" read on fireplace tape photo.'])
    return g.render()


def subpanel_bay(fid):
    """Dining Subpanel inside upper frame DW-U1: recorded position, clearances, hold."""
    s = 4.5
    x_lo, x_hi, y_lo, y_hi = -3.0, 50.0, 36.0, 106.0
    ox, oy = 66, 56
    w, h = 800, oy + (y_hi - y_lo) * s + 30
    g = Svg(w, h, fid, 'Dining Subpanel inside frame DW-U1')
    g.text(12, 22, 'EL-1  Dining Subpanel inside frame DW-U1', size=13, weight=700)
    g.text(12, 39, 'Part elevation, equal horizontal and vertical scale, facing west. Station 0 = window casing edge.', size=11, fill=C['muted'])
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda v: oy + (y_hi - v) * s
    g.rect(X(x_lo), Y(y_hi), (x_hi - x_lo) * s, (y_hi - y_lo) * s, fill=C['wall'], stroke=C['border'], sw=1)
    g.rect(X(x_lo), Y(106), (x_hi - x_lo) * s, 2 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.line(X(0), Y(y_hi) - 6, X(0), Y(y_lo) + 6, stroke=C['fg'], sw=1.1, dash='7 3 1.5 3')
    g.text(X(0) - 4, Y(y_lo) + 16, '0', size=10.5, anchor='end')
    f = 1.25
    a, b, yb, yt = 4.0, 43.75, 41.0, 100.0
    st = FRAME_STYLE['proposed']     # same line style as DW-U1 on the wall sheet: open until the wall is closed
    g.path(band_path(X(a), Y(yt), (b - a) * s, (yt - yb) * s, f * s), fill=st[1], rule='evenodd')
    g.rect(X(a), Y(yt), (b - a) * s, (yt - yb) * s, stroke=st[0], sw=st[3], dash=st[2])
    g.rect(X(a + f), Y(yt - f), (b - a - 2 * f) * s, (yt - yb - 2 * f) * s, stroke=st[0], sw=0.7, dash='2 2')
    g.text(X(a), Y(yt) - 5, 'DW-U1  39-3/4" × 59"', size=11, weight=700, halo=True)
    c0, c1, cb, ct = 23.875 - 7.64, 23.875 + 7.64, 54.0, 76.0
    g.rect(X(c0), Y(106), (c1 - c0) * s, (106 - ct) * s, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=0.95, dash='4 2', op=0.38)
    g.lines(X(23.875) - 10, Y(94), ['no-nail riser bay', '(53"–121-1/2")'], size=10.67, anchor='middle', fill=C['crimson'], weight=700, halo=True, lead=12.5)
    g.rect(X(c0), Y(ct), (c1 - c0) * s, (ct - cb) * s, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=1.2, dash='5 3')
    g.line(X(23.875), Y(ct + 4), X(23.875), Y(cb - 4), stroke=C['crimson'], sw=0.9, dash='8 3 2 3')
    g.line(X(c0 - 2.5), Y(65), X(c1 + 2.5), Y(65), stroke=C['crimson'], sw=0.9, dash='8 3 2 3')
    g.lines(X(23.875), Y(66.5), ['Dining', 'Subpanel', 'cover'], size=10.5, anchor='middle', weight=700, halo=True)
    vdim(g, X(23.875) + 22, Y(cb), Y(yb + f), '11-3/4"', size=10.5, color=C['open'], weight=700)
    vdim(g, X(23.875) + 22, Y(yt - f), Y(ct), '22-3/4"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(a + f), X(c0), Y(58), '≈11"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(c1), X(b - f), Y(58), '≈11"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(0), X(23.875), Y(y_lo) + 16, '23-7/8" to panel CL', size=10.5)
    xr = X(x_hi)
    marks = [41, 54, 65, 76, 100, 104]
    for m, yy in zip(marks, spread([Y(m) for m in marks], 12.5)):
        g.line(xr, Y(m), xr + 5, Y(m), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(m), xr + 10, yy, stroke=C['fg'], sw=0.9)
        g.text(xr + 13, yy + 4, inch(m), size=10.5, weight=700 if m == 65 else None)
    nx = xr + 62
    y = 66
    y = g.note(nx, y, 'rec', 'REC', ['Panel centre 23-7/8" from the window casing', 'edge and 65" AFF. Cover 54"–76".',
                                     'Zero outlets on this wall.'])
    y = g.note(nx, y, 'inf', 'INF', ['Clear to the frame’s inside edge with a', '1-1/4" face: 11-3/4" below, 22-3/4" above,',
                                     'about 11" each side.'])
    y = g.note(nx, y, 'unk', 'UNK', ['Real cover size and mount. The 15-5/16" width', 'drawn is a placeholder, so side clearances', 'are not confirmed.'])
    y = g.note(nx, y, 'hold', 'HOLD', ['No-nail riser bay (53"–121-1/2" AFF above', 'panel): use adhesive + shallow pins only', 'where DW-U1 top rail crosses this bay.'])
    g.note(nx, y, 'prop', 'PROP', ['Fit DW-U1 and DW-L1 after doorway infill closes;', 'keep frame unbroken around cover.'])
    return g.render()


def pocket_pier(fid):
    """Pocket-door pier in horizontal section (diagram): why the fixing is adhesive plus short pins."""
    w, h = 880, 258
    g = Svg(w, h, fid, 'Pocket-door pier in section (diagram, not to scale)')
    g.text(12, 22, 'PK-1  Pocket-door pier, cut through in plan (diagram, not to scale)', size=13, weight=700)
    x0, x1 = 40, 400
    g.rect(x0, 48, x1 - x0, 24, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.text(x0, 43, 'far side of the wall: plaster on lath', size=10, fill=C['muted'])
    g.rect(x0, 72, x1 - x0, 44, fill='#eef2f1', stroke=C['fg'], sw=1)
    g.rect(x0 + 50, 83, x1 - x0 - 70, 22, fill='#d9cdb8', stroke=C['muted'], sw=1)
    g.text((x0 + x1) / 2 + 15, 98, 'sliding door leaf inside the pocket', size=10.5, anchor='middle')
    g.rect(x0, 116, x1 - x0, 28, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.rect(170, 144, 76, 15, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.line(170, 144, 246, 144, stroke=C['open'], sw=3)
    g.line(208, 166, 208, 124, stroke=C['fg'], sw=1.4)
    g.poly([(208, 121), (204.5, 129), (211.5, 129)], fill=C['fg'])
    g.text(256, 156, 'NEW frame piece', size=10.5, fill=C['primary'], weight=700)
    g.line(205, 132, 128, 176, stroke=C['fg'], sw=0.7)
    g.text(40, 190, 'pin stops inside the lath', size=10.5)
    g.line(232, 145, 300, 178, stroke=C['open'], sw=0.7)
    g.text(256, 191, 'adhesive carries the piece', size=10.5, fill=C['open'])
    vdim(g, x1 + 16, 116, 144, 'wall', size=10.67, color=C['open'], weight=700)
    vdim(g, x1 + 16, 144, 159, 'trim', size=10.67, color=C['open'], weight=700)
    g.text(40, 214, 'ROOM SIDE', size=10.5, fill=C['muted'], weight=700)
    nx = 500
    y = 58
    y = g.note(nx, y, 'rec', 'REC', ['No screws and no boxes in the pocket cavities', '(pocket-cavity outlets omitted).'])
    y = g.note(nx, y, 'rec', 'REC', ['Panel adhesive plus shallow 5/8"–3/4" pin brads,', 'checked shorter than the plaster and lath.',
                                     'Roll both doors before and after each pier.'])
    y = g.note(nx, y, 'prop', 'PROP', ['Check: pin length ≤ trim + wall thickness − 1/8".', 'Prove it on a scrap stack before the first pin.'])
    g.note(nx, y, 'unk', 'UNK', ['Plaster + lath thickness; bought stick thickness;', 'pier, cavity and opening widths.'])
    return g.render()


# ---------------------------------------------------------------------------
# Hallway study
# ---------------------------------------------------------------------------
def hall_rail_ends(fid):
    """Hallway study rail: end conditions drawn as alternatives. None is selected."""
    w, h = 880, 420
    g = Svg(w, h, fid, 'Hallway study rail: end conditions, alternatives only')
    st = FRAME_STYLE['study']
    pw = 280

    def casing_panel(px, py, mode):
        g.rect(px, py, 250, 24, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
        g.rect(px + 170, py + 24, 34, 16, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=1)
        g.rect(px + 204, py, 46, 24, fill='#ffffff', stroke=C['muted'], sw=1, dash='4 3')
        g.text(px + 227, py + 16, 'door', size=9.5, anchor='middle', fill=C['muted'])
        g.text(px + 187, py + 54, 'casing', size=9.5, anchor='middle', fill=C['muted'])
        if mode == 'a':
            g.rect(px + 20, py + 24, 150, 10, fill=st[1], stroke=st[0], sw=st[3], dash=st[2])
            g.line(px + 170, py + 24, px + 170, py + 34, stroke=st[0], sw=2.4)
        elif mode == 'b':
            g.poly([(px + 20, py + 24), (px + 152, py + 24), (px + 142, py + 34), (px + 20, py + 34)], fill=st[1],
                   stroke=st[0], sw=st[3], dash=st[2])
            g.poly([(px + 152, py + 24), (px + 152, py + 34), (px + 142, py + 34)], fill='#ffffff', stroke=st[0], sw=1.2)
        else:
            g.rect(px + 20, py + 24, 122, 10, fill=st[1], stroke=st[0], sw=st[3], dash=st[2], rx=2)

    g.text(12, 22, 'H-D1  Rail end at a retained door casing: three ways, none selected', size=13, weight=700)
    g.text(12, 39, 'Plan, looking down at rail height. Applies at Bath A, Laundry B and the Dining door.', size=11,
           fill=C['muted'])
    caps = [('a', ['(a) Square butt into the casing side.', 'Works only if the casing edge stands', 'prouder than the rail.']),
            ('b', ['(b) Mitred self-return, stopped clear', 'of the casing by a fixed reveal.']),
            ('c', ['(c) Rail stops short with a square,', 'eased end. Weakest of the three.'])]
    for i, (mode, rows) in enumerate(caps):
        px = 18 + i * (pw + 10)
        casing_panel(px, 58, mode)
        g.lines(px, 134, rows, size=10.5)

    def corner_panel(px, py, mode):
        # wall mass upper right; E face runs up from P0, L face runs right from P0
        g.rect(px + 96, py, 154, 62, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
        cxp, cyp = px + 96, py + 62
        g.rect(px + 196, cyp, 30, 14, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=1)
        g.text(px + 211, cyp + 27, 'bath casing', size=9.5, anchor='middle', fill=C['muted'])
        g.text(px + 84, py + 14, 'E', size=12, weight=700, fill=C['open'], anchor='end')
        g.text(px + 150, cyp + 27, 'L-P1', size=10.5, weight=700, fill=C['open'], anchor='middle')
        g.circle(cxp, cyp, 2.8, fill=C['fg'])
        g.text(cxp - 14, cyp + 14, 'P0', size=10, anchor='end')
        if mode == 'a':
            g.poly([(cxp, py), (cxp, cyp), (cxp - 10, cyp + 10), (cxp - 10, py)], fill=st[1], stroke=st[0], sw=st[3],
                   dash=st[2])
            g.poly([(cxp, cyp), (px + 196, cyp), (px + 196, cyp + 10), (cxp - 10, cyp + 10)], fill=st[1], stroke=st[0],
                   sw=st[3], dash=st[2])
            g.line(cxp, cyp, cxp - 10, cyp + 10, stroke=st[0], sw=1.4)
        elif mode == 'b':
            g.poly([(cxp, py), (cxp, cyp), (cxp - 10, cyp - 10), (cxp - 10, py)], fill=st[1], stroke=st[0], sw=st[3],
                   dash=st[2])
            g.poly([(cxp, cyp), (cxp - 10, cyp), (cxp - 10, cyp - 10)], fill='#ffffff', stroke=st[0], sw=1.2)
        else:
            g.rect(cxp - 10, py, 10, 62 - 2, fill=st[1], stroke=st[0], sw=st[3], dash=st[2])
            g.rect(cxp, cyp, 100, 10, fill=st[1], stroke=st[0], sw=st[3], dash=st[2])
            g.rect(cxp - 13, cyp - 3, 16, 16, fill='#ffffff', stroke=st[0], sw=1.6)

    yb = 204
    g.text(12, yb, 'H-D2  Outside corner P0, where face E meets face L: three ways, none selected', size=13, weight=700)
    g.text(12, yb + 17, 'Plan. P0 is a projecting corner on the way in from Door 4. L-P1 is only ≈10-15/16" before the bath casing.',
           size=11, fill=C['muted'])
    caps2 = [('a', ['(a) Wrap: outside mitre at P0. A short', 'piece dies into the bath casing.']),
             ('b', ['(b) E rail self-returns at P0.', 'L-P1 stays plain.']),
             ('c', ['(c) Corner block at P0. Adds a new', 'element to the room.'])]
    for i, (mode, rows) in enumerate(caps2):
        px = 18 + i * (pw + 10)
        corner_panel(px, yb + 36, mode)
        g.lines(px, yb + 150, rows, size=10.5)
    y = yb + 192
    g.note(12, y, 'unk', 'UNK', ['Casing face, edge thickness and back band at each opening; rail profile and projection; whether the corner is square or eased.'])
    return g.render()


def sweep_extras(bath, murphy, color_bath=C['crimson'], color_open=C['open']):
    """Returns a plan() extras callback that draws the hallway door sweeps (model geometry).

    bath   = dict(hinge=(x, y), leaf_m, closed_dir=+1 or -1)   recorded: hinged on the west jamb, swings into the hall
    murphy = dict(jambs=((x, y), (x, y)), leaf_m)              pivot side not recorded: both sweeps drawn
    """
    def draw(g, PX, PY, k):
        hx, hy = bath['hinge']
        r = bath['leaf_m']
        # closed -> 90 deg (solid), 90 -> 180 deg (dashed: stop not recorded)
        g.path(f"M{PX(hx + r):.2f} {PY(hy):.2f} A{r * k:.2f} {r * k:.2f} 0 0 1 {PX(hx):.2f} {PY(hy + r):.2f}",
               stroke=color_bath, sw=1.5)
        g.path(f"M{PX(hx):.2f} {PY(hy + r):.2f} A{r * k:.2f} {r * k:.2f} 0 0 1 {PX(hx - r):.2f} {PY(hy):.2f}",
               stroke=color_bath, sw=1.2, dash='5 4')
        g.line(PX(hx), PY(hy), PX(hx), PY(hy + r), stroke=color_bath, sw=3)
        g.circle(PX(hx), PY(hy), 3.2, fill=color_bath)
        (ax, ay), (bx, by) = murphy['jambs']
        rm = murphy['leaf_m']
        g.path(f"M{PX(bx):.2f} {PY(ay):.2f} A{rm * k:.2f} {rm * k:.2f} 0 0 1 {PX(ax):.2f} {PY(ay + rm):.2f}",
               stroke=color_open, sw=1.2, dash='3 3')
        g.path(f"M{PX(ax):.2f} {PY(ay):.2f} A{rm * k:.2f} {rm * k:.2f} 0 0 0 {PX(bx):.2f} {PY(by + rm):.2f}",
               stroke=color_open, sw=1.2, dash='3 3')
    return draw
