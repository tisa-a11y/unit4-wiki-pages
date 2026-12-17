"""Profile, intersection and termination details for the Unit 4 trim Builder Plans.

Each function returns one SVG string. Dimensions are computed from the same
numbers as the elevations, with plain-English craft notes (brads and pins only,
no construction adhesive, clean trade separation).
"""
from trimdraw import Svg, C, fr, inch, hdim, vdim, band_path, spread, FRAME_STYLE, SOLID


def stack_strip(fid, title, bands, marks_aff, from_base=None, top=110, scale=4.3, width_in=34, notes=None, face_in=1.25):
    """Vertical strip of one typical bay at equal horizontal and vertical scale."""
    notes = notes or []
    ML, MT, MB = (162 if from_base else 30), 42, 18 + 14 * len(notes)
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
            g.path(band_path(fx, y, fw, hh, face_in * scale), fill=st[1], rule='evenodd')
            g.rect(fx, y, fw, hh, stroke=st[0], sw=st[3], dash=st[2])
            g.rect(fx + face_in * scale, y + face_in * scale, fw - 2 * face_in * scale, hh - 2 * face_in * scale, stroke=st[0], sw=0.7,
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


def rail_ends(fid):
    """Bedroom rail ends in plan: mitred self-return at the niche line; butt and scribe at inside corners."""
    w, h = 880, 318
    g = Svg(w, h, fid, 'Bedroom rail ends in plan',
            'Looking down at rail height.')
    s = 15.0
    p = 0.5625
    wall_t = 2.2 * s

    # BR-1: niche opening line
    ox, oy = 24, 104
    g.text(ox, 22, 'BR-1  Wall A, west end at the closet-niche opening line', size=13, weight=700)
    g.text(ox, 39, 'Plan view, looking down at 36" rail centreline. Station 0.', size=11, fill=C['muted'])
    g.rect(ox, oy - wall_t, 380, wall_t, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.text(ox + 6, oy - wall_t - 15, 'north wall continues flush into closet niche', size=10.5, fill=C['muted'])
    x0 = ox + 160
    g.poly([(x0, oy), (ox + 380, oy), (ox + 380, oy + p * s), (x0 + p * s, oy + p * s)], fill=C['railfill'],
           stroke=C['primary'], sw=1.6)
    g.poly([(x0, oy), (x0 + p * s, oy + p * s), (x0, oy + p * s)], fill='#ffffff', stroke=C['primary'], sw=1.6)
    g.line(x0, oy - wall_t - 8, x0, oy + 86, stroke=C['fg'], sw=1.1, dash='8 3 2 3')
    g.text(x0 - 10, oy + 30, 'Niche side', size=10.5, fill=C['muted'], anchor='end', weight=700)
    g.text(x0 - 10, oy + 44, 'plain wall, no rail', size=10.5, fill=C['muted'], anchor='end')
    g.text(x0 - 10, oy + 58, 'baseboard continues', size=10.5, fill=C['muted'], anchor='end')
    g.text(ox + 380, oy + p * s + 16, 'New chair rail (eastward)', size=11, fill=C['primary'], anchor='end', weight=700)
    g.line(x0 + p * s * 0.5, oy + p * s * 0.75, x0 + 46, oy + 40, stroke=C['fg'], sw=0.8)
    g.lines(x0 + 50, oy + 44, ['mitred self-return:', '45° cut on rail + matching return', 'pinned back to plaster'],
            size=11)
    g.text(x0 + 6, oy + 100, 'Station 0 at niche opening line', size=11, weight=700)
    g.text(x0 + 6, oy + 114, '(plumb string from Wall D face)', size=10.5, fill=C['muted'])
    vdim(g, ox + 394, oy, oy + p * s, 'proj.', size=10.67, color=C['open'])
    y = oy + 142
    y = g.note(ox, y, 'rec', 'Spec', ['Rail stops at the niche opening line with a mitred self-return.'])
    y = g.note(ox, y, 'rec', 'Spec', ['Outer tip of return sits on Station 0; seal cut end and pin with 23-ga pins.'])
    g.note(ox, y + 4, 'unk', 'Field', ['Check bought stick projection (9/16" on 1-3/4" rail).'])

    # BR-2: inside corner
    bx = 478
    cx = 770
    g.text(bx, 22, 'BR-2  Rail at an inside corner (three ends)', size=13, weight=700)
    g.text(bx, 39, 'Wall A east · Wall C east · Wall C west (entry corner).', size=11, fill=C['muted'])
    g.rect(bx, oy - wall_t, cx + wall_t - bx, wall_t, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.rect(cx, oy - wall_t, wall_t, 150, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.2)
    g.rect(bx, oy, cx - bx, p * s, fill=C['railfill'], stroke=C['primary'], sw=1.6)
    g.line(cx, oy, cx, oy + p * s, stroke=C['primary'], sw=2.6)
    g.text(bx + 6, oy + p * s + 16, 'New chair rail', size=11, fill=C['primary'], weight=700)
    g.line(cx - 3, oy + p * s / 2, cx - 58, oy + 44, stroke=C['fg'], sw=0.8)
    g.text(cx - 62, oy + 48, 'square cut, scribed tight', size=11, anchor='end')
    g.text(cx - 62, oy + 62, 'to adjoining plaster', size=11, anchor='end')
    g.text(cx - 10, oy + 104, 'adjoining wall: plain', size=10.5, fill=C['muted'], anchor='end')
    y = oy + 142
    y = g.note(bx, y, 'rec', 'Spec', ['Walls B and D carry no chair rail and no frames.'])
    y = g.note(bx, y, 'rec', 'Spec', ['Square cut and scribe tight; seal cut ends first.'])
    g.note(bx, y, 'unk', 'Field', ['Check casings within 1" of corners at 35" to 37".'])
    return g.render()


def scarf_zones(fid, walls):
    """Rail stock: one 12 ft length per wall avoids a joint; stud-nailed scarf zone if 8 ft stock is used."""
    s = 4.2
    ML = 70
    w = ML + 126 * s + 60
    row_h = 94
    h = 36 + row_h * len(walls) + 78
    g = Svg(w, h, fid, 'Bedroom rail: stock length and stud-nailed scarf zones')
    g.text(12, 20, 'BR-3  Chair rail length against 8 ft and 12 ft stock', size=13, weight=700)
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
    yb = g.note(12, yb, 'rec', 'Spec', ['Two 12 ft sticks cover Walls A and C in single unbroken lengths (20-3/8 LF net).',
                                        'If using 8 ft sticks (3 sticks net, 4 with spare), each wall takes one scarf joint.'])
    g.note(12, yb, 'rec', 'Spec', ['Scarf rule for 8 ft stock: 45° bevel lap over a located stud inside a dashed 4" gap zone,',
                                   'seal both cut faces, and drive two 15-ga or 16-ga 2-1/2" finish nails through lap into stud.'])
    return g.render()


def frame_corner(fid, face_in=1.25, locked_lines=None):
    """Typical frame corner (long point, sight opening, tape line) and the tape-fit order."""
    w, h = 880, 332
    g = Svg(w, h, fid, 'Typical frame corner and tape-fit order')
    s = 30.0
    f = face_in

    # PF-1 (left region)
    g.text(16, 22, 'PF-1  Typical frame corner (every frame)', size=13, weight=700)
    ox, oy = 150, 88
    g.rect(ox - 0.9 * s, oy - 0.9 * s, 5.6 * s + 0.9 * s, 0.9 * s, fill='#dbe9f6', stroke='#7aa3cf', sw=0.8, dash='3 2')
    g.rect(ox - 0.9 * s, oy, 0.9 * s, 4.4 * s, fill='#dbe9f6', stroke='#7aa3cf', sw=0.8, dash='3 2')
    g.text(ox - 0.45 * s + 4, oy + 3.4 * s, 'tape', size=10, fill='#3f6a9a', anchor='middle', rot=-90)
    g.text(ox + 3.4 * s, oy - 0.9 * s + 17, 'painter’s tape outside line', size=10, fill='#3f6a9a', anchor='middle')
    g.poly([(ox, oy), (ox + 5.6 * s, oy), (ox + 5.6 * s, oy + f * s), (ox + f * s, oy + f * s)], fill=C['newfill'],
           stroke=C['primary'], sw=1.6)
    g.poly([(ox, oy), (ox + f * s, oy + f * s), (ox + f * s, oy + 4.4 * s), (ox, oy + 4.4 * s)], fill=C['newfill'],
           stroke=C['primary'], sw=1.6)
    g.line(ox, oy, ox + f * s, oy + f * s, stroke=C['primary'], sw=1.4)
    g.circle(ox, oy, 3.4, fill=C['crimson'])
    g.line(ox - 3, oy - 3, ox - 26, oy - 30, stroke=C['fg'], sw=0.8)
    g.lines(ox - 30, oy - 46, ['outside long point'], size=11, anchor='end', weight=700)
    g.lines(ox - 30, oy - 32, ['(pencil line and', 'schedule size)'], size=10.5, anchor='end')
    vdim(g, ox + 5.6 * s + 14, oy, oy + f * s, inch(f), size=10.67, color=C['primary'], weight=700)
    tx, ty = ox + f * s + 14, oy + f * s + 22
    g.text(tx, ty, 'Sight opening: outside minus twice face', size=11, weight=700)
    g.lines(tx, ty + 17, locked_lines or ['1-1/4" nominal face width', '(confirm bought hardwood stick)'], size=10.67,
            fill=C['primary'])
    g.lines(tx, ty + 51, ['profile high edge faces outward', 'moulding sits inside the pencil line'], size=10.5,
            fill=C['muted'])
    y = 262
    y = g.note(16, y, 'rec', 'Spec', ['Schedule sizes are outside long point to outside long point.'])
    g.note(16, y, 'rec', 'Spec', ['Seal freshly cut 45° mitre ends before pinning and nailing on wall.'])

    # PF-2 (right region)
    rx = 462
    g.line(446, 12, 446, h - 12, stroke=C['border'], sw=1)
    g.text(rx, 22, 'PF-2  Tape-fit order on the wall', size=13, weight=700)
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
    g.lines(bx + W + 20, by + 14, ['1  bottom piece on the pencil line', '2  left and right sides square to it',
                                   '3  top piece cut slightly long,', '    trimmed to close both mitres',
                                   '4  check equal diagonals and 4" block,', '    then brad into studs and pin lath'],
            size=11, lead=17)
    y = 204
    y = g.note(rx, y, 'lock', 'LOCKED', ['Dry-fit four separate pieces per frame on the wall in', 'painter’s tape; never preassemble on a bench jig.'])
    y = g.note(rx, y, 'rec', 'Spec', ['18-ga 2" brads at studs; 23-ga angled pin pairs every 6" to 8"', 'into wood lath between studs.'])
    g.note(rx, y, 'rec', 'Spec', ['Recut any open mitre so wood meets tight before caulking.'])
    return g.render()


def outlet_band(fid, base_top=9.5, frame_bottom=13.5, circuit_num='11'):
    """Outlet plate centred in the finished 4 in. gap above the baseboard."""
    s = 20.0
    w, h = 540, 412
    g = Svg(w, h, fid, 'Outlet plate, horizontal-only and centred in the 4 in. gap above the baseboard')
    g.text(12, 22, 'DV-1  Outlet plate: horizontal in the 4" gap above baseboard', size=13, weight=700)
    ox = 118
    aff = (base_top + frame_bottom) / 2
    Y = lambda v: 46 + (15.6 - v) * s
    g.rect(ox, Y(15.6), 300, (15.6 - 7.8) * s, fill=C['wall'], stroke=C['border'], sw=1)
    g.rect(ox, Y(base_top), 300, (base_top - 7.8) * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.line(ox, Y(base_top), ox + 300, Y(base_top), stroke=C['fg'], sw=1.2)
    g.rect(ox + 14, Y(15.6), 272, (15.6 - frame_bottom) * s, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    g.text(ox + 150, Y(14.55) + 4, 'lower frame bottom edge at 13-1/2"', size=10, anchor='middle',
           fill=C['primary'])
    pw, ph = 4.5, 2.75
    px = ox + 150 - pw * s / 2
    g.rect(px, Y(aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.3, rx=2)
    g.line(ox - 6, Y(aff), ox + 306, Y(aff), stroke=C['crimson'], sw=1, dash='10 3 2 3')
    g.circle(ox + 150 - 0.85 * s, Y(aff), 2.0, fill=C['fg'])
    g.circle(ox + 150 + 0.85 * s, Y(aff), 2.0, fill=C['fg'])
    g.text(px - 8, Y(aff) - 7, 'horizontal plate', size=9.5, anchor='end')
    g.text(px - 8, Y(aff) + 15, '4-1/2" × 2-3/4"', size=9.5, anchor='end')
    vdim(g, ox - 16, Y(aff), Y(frame_bottom), '2"', size=11, side='left', weight=700)
    vdim(g, ox - 16, Y(base_top), Y(aff), '2"', size=11, side='left', weight=700)
    vdim(g, px + pw * s + 22, Y(aff + ph / 2), Y(frame_bottom), '5/8"', size=10.5, color=C['open'])
    vdim(g, px + pw * s + 22, Y(base_top), Y(aff - ph / 2), '5/8"', size=10.5, color=C['open'])
    g.text(ox + 306, Y(aff) - 5, 'plate centre', size=9.5, fill=C['crimson'], anchor='end')
    g.text(ox + 6, Y(8.55), 'Retained baseboard top as it sits', size=10, fill=C['fg'], halo=True)
    y = 226
    y = g.note(12, y, 'lock', 'LOCKED', ['Horizontal plates only on trimmed walls, centred in the 4"',
                                         'gap above the baseboard (never notch moulding).'], lead=13)
    y = g.note(12, y, 'rec', 'Spec', ['Standard 1-gang plate is 4-1/2" × 2-3/4", leaving 5/8" clear',
                                      'above and below inside the 4" gap.'], lead=13)
    y = g.note(12, y, 'prop', 'OPEN', ['Confirm exact plate style before cutting boxes so oversized',
                                       'plates do not crowd the 5/8" reveal.'], lead=13)
    y = g.note(12, y, 'rec', 'Spec', [f'Shared Room Circuit {circuit_num} (see Whole-Unit Electrical Plan',
                                      'Rev R14 for wiring and breaker details).'], lead=13)
    g.note(12, y, 'lock', 'LOCKED', ['Wall C spot B3 uses the existing baseboard opening;',
                                     'unused old plaster holes get patched flush before priming.'], lead=13)
    return g.render()


def projection_order(fid, with_rail=True, locked_ld=False):
    """Diagrammatic section (not to scale): projection order check against retained casing."""
    w, h = 480, 262
    g = Svg(w, h, fid, 'Projection order check against existing casings (diagram, not to scale)')
    g.text(12, 22, 'RT-1  Projection check against casings (diagram, not to scale)', size=13, weight=700)
    wx = 86
    g.rect(wx - 22, 40, 22, 170, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1.1)
    g.text(wx - 28, 126, 'wall', size=10.5, fill=C['muted'], anchor='end')
    frame_item = (('New 1-3/4" frame moulding', 84, 14, 24, 'new', '3/4" locked (OML43-8FTWHW)')
                  if locked_ld else
                  ('New 1-1/4" frame moulding', 84, 12, 12, 'new', '3/8" or 11/32" candidate'))
    items = [('Retained upper rail', 48, 16, 30, 'ret', 'measure on wall'),
             frame_item,
             ('New middle chair rail' if with_rail else None, 116, 16, 22, 'new', '9/16" to 5/8" candidate'),
             ('Retained door casing edge', 150, 22, 30, 'ret', 'measure on wall'),
             ('Retained 9-1/2" baseboard', 186, 24, 34, 'ret', 'measure on wall')]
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
        y = g.note(12, y, 'rec', 'Spec', ['Hold cut sample against casing: frame sits shallower than rail and casing.'], lead=13)
    elif locked_ld:
        y = g.note(12, y, 'lock', 'LOCKED', ['4" margin keeps 3/4" frames clear of casings and base.'], lead=13)
    else:
        y = g.note(12, y, 'rec', 'Spec', ['Hold cut sample against casing: 3/8" frame sits shallower than casing edge.'], lead=13)
    g.note(12, y - 2, 'unk', 'Field', ['Check existing casing and baseboard top thickness on each wall.'], lead=13)
    return g.render()


def device_rule(fid, circuit_num='11'):
    """Living/Dining outlets: horizontal-only plate in 4 in. gap or kept existing opening."""
    s = 8.2
    w, h = 740, 520
    g = Svg(w, h, fid, 'Outlets: horizontal plate in the 4 in. gap or suitable existing opening')
    g.text(12, 22, 'DV-2  Outlets: horizontal plate in 4" gap, or suitable existing opening', size=13, weight=700)
    top, bot = 40.0, 2.0
    f = 1.75
    Y = lambda v: 64 + (top - v) * s
    panels = (('new', 'New opening in 4" gap', 'horizontal 4-1/2" × 2-3/4" plate', 160),
              ('reuse', 'Kept existing opening', 'horizontal plate; patch unused holes', 450))
    for kind, t1, t2, ox in panels:
        g.text(ox + 100, 42, t1, size=11.5, weight=700, anchor='middle', fill=C['fg'])
        g.text(ox + 100, 56, t2, size=10.5, anchor='middle', fill=C['fg'])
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
            g.text(cx, Y(22.5), 'keep plates outside frames', size=10, anchor='middle', fill=C['muted'], italic=True, halo=True)
            marks = [(9.5, 'base top, as it sits'), (11.5, '+2" plate centre'), (13.5, '+4" trim starts')]
            mys = spread([Y(m) for m, _ in marks], 13)
            for (m, lbl), yy in zip(marks, mys):
                g.line(ox - 6, Y(m), ox, Y(m), stroke=C['fg'], sw=0.9)
                g.line(ox - 6, Y(m), ox - 11, yy, stroke=C['fg'], sw=0.9)
                g.text(ox - 14, yy + 4, lbl, size=10.5, anchor='end', weight=700 if 'centre' in lbl else None)
        else:
            pw, ph, aff = 4.5, 2.75, 5.75
            g.rect(cx - pw * s / 2, Y(aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.15, dash='3 2', rx=1.5)
            g.circle(cx - 0.85 * s, Y(aff), 1.5, fill=C['muted'])
            g.circle(cx + 0.85 * s, Y(aff), 1.5, fill=C['muted'])
            g.text(cx + pw * s / 2 + 8, Y(aff) + 4, '?', size=13, weight=700, fill=C['muted'], halo=True)
            g.text(cx, Y(22.5), 'keep plates outside frames', size=10.67, anchor='middle', fill=C['muted'], italic=True, halo=True)
            g.text(cx, Y(11.5) + 4, 'verify existing spot; patch unused holes', size=10.67, anchor='middle', fill=C['fg'], halo=True)
    y = Y(bot) + 26
    y = g.note(12, y, 'lock', 'LOCKED', ['All room receptacles use horizontal plates only: centred in the 4" gap above',
                                         'the baseboard, or at a verified existing opening (patch unused holes flush).'])
    y = g.note(12, y, 'rec', 'Spec', [f'Standard plate is 4-1/2" × 2-3/4" (5/8" clear top and bottom in 4" gap).',
                                      f'Electrician sets boxes on shared Room Circuit {circuit_num} before trim layout.'])
    g.note(12, y, 'rec', 'Spec', ['For circuit routing, cables and breakers, see Whole-Unit Electrical Plan Rev R14.'])
    return g.render()


def overmantel(fid, m0=52.5, m1=117.5, shelf=48.25):
    """Living south overmantel & plumb flank rule under Living Room 103-1/2 in. rail datum (LS-U2 65 x 43-1/4)."""
    s = 3.5
    ovh = 3.125
    x_lo, x_hi, top = 36.0, 134.0, 108.0
    ox, oy = 46, 74
    w, h = 880, oy + top * s + 24
    g = Svg(w, h, fid, 'Living south overmantel and 4 in. shelf-end reveal rule')
    g.text(12, 22, 'MT-1  Fireplace shelf-end 4" plumb rule and LS-U2 overmantel', size=13, weight=700)
    g.text(12, 39, 'Part elevation, equal horizontal and vertical scale: 65" shelf (3-1/8" overhang past 58-3/4" body) at 48-1/4" AFF.', size=11,
           fill=C['muted'])
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda v: oy + (top - v) * s
    Wp = (x_hi - x_lo) * s
    g.rect(X(x_lo), Y(top), Wp, top * s, fill=C['wall'], stroke=C['fg'], sw=1.2)
    g.rect(X(x_lo), Y(105.5), Wp, 2 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    bx0, bx1 = m0 + ovh, m1 - ovh
    for a, b in ((x_lo, bx0), (bx1, x_hi)):
        g.rect(X(a), Y(9.5), (b - a) * s, 9.5 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.rect(X(bx0), Y(shelf - 2.25), (bx1 - bx0) * s, (shelf - 2.25) * s, fill='#faf8f3', stroke=C['fg'], sw=1.15)
    g.rect(X(m0), Y(shelf), (m1 - m0) * s, 2.25 * s, fill='#faf8f3', stroke=C['fg'], sw=1.25)
    cl = (m0 + m1) / 2
    st = FRAME_STYLE['locked']
    f = 1.75
    a, b = m0, m1
    yb, yt = 56.25, 99.5
    g.path(band_path(X(a), Y(yt), (b - a) * s, (yt - yb) * s, f * s), fill=st[1], rule='evenodd')
    g.rect(X(a), Y(yt), (b - a) * s, (yt - yb) * s, stroke=st[0], sw=st[3])
    for (fa, fb) in ((x_lo, m0 - 4), (m1 + 4, x_hi)):
        for (y0, y1) in ((41, 99.5), (13.5, 37)):
            g.rect(X(fa), Y(y1), (fb - fa) * s, (y1 - y0) * s, fill=st[1], stroke=st[0], sw=st[3])
    g.text(X((x_lo + m0 - 4) / 2), Y(70), 'flank', size=10.67, anchor='middle', fill=C['primary'], rot=-90)
    g.text(X((m1 + 4 + x_hi) / 2), Y(70), 'flank', size=10.67, anchor='middle', fill=C['primary'], rot=-90)
    g.line(X(cl), Y(top) - 8, X(cl), Y(0) + 8, stroke=C['crimson'], sw=1.1, dash='10 3 2 3')
    g.text(X(cl), Y(top) - 13, 'fireplace centreline 85"', size=10.67, fill=C['crimson'], anchor='middle', weight=700)
    mp_x = X(cl + 1.2)
    mp_w = 112
    g.rect(mp_x, Y(41), mp_w, 40, fill='#ffffff', stroke=C['border'], sw=0.8, rx=3, op=0.97)
    g.lines(mp_x + mp_w / 2, Y(41) + 12, ['65" shelf at 48-1/4"', '58-3/4" body below', '3-1/8" overhangs'], size=10.67, anchor='middle',
            lead=12.5, halo=True)
    g.lines(X(cl + 15.8), Y((yb + yt) / 2) - 19, ['LS-U2', '65" × 43-1/4"', '8" shelf gap (open)', 'hold 4", cut to fit'], size=10.67, anchor='middle',
            lead=13.0, weight=700, halo=True)
    hdim(g, X(m0 - 4), X(m0), Y(74), '4"', size=10.67, color=C['open'])
    hdim(g, X(m1), X(m1 + 4), Y(74), '4"', size=10.67, color=C['open'])
    hdim(g, X(m0 - 4), X(bx0), Y(15), '7-1/8"', size=10.67, color=C['open'], raise_by=4)
    hdim(g, X(bx1), X(m1 + 4), Y(15), '7-1/8"', size=10.67, color=C['open'], raise_by=4)
    vdim(g, X(cl - 24), Y(shelf), Y(yb), '8" (open)', size=10.67, color=C['open'])
    vdim(g, X(cl + 18), Y(yt), Y(103.5), '4"', size=10.67, color=C['open'])
    xr = X(x_hi)
    marks = [0, 9.5, 13.5, 37, 41, shelf, yb, 99.5, 103.5]
    mys = spread([Y(m) for m in marks], 13.0)
    for m, yy in zip(marks, mys):
        g.line(xr, Y(m), xr + 5, Y(m), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(m), xr + 10, yy, stroke=C['fg'], sw=0.9)
        extra = '  shelf' if m == shelf else ('  LS-U2' if m == yb else '')
        g.text(xr + 13, yy + 4, (inch(m) if m else '0"') + extra, size=10.67)
    nx = xr + 98
    y = 86
    y = g.note(nx, y, 'lock', 'LOCKED', ['Space 4" from furthest-projecting 65" shelf', 'end so upper and lower stiles stay plumb', '(7-1/8" off 58-3/4" body). Never notch.'])
    y = g.note(nx, y, 'lock', 'LOCKED', ['LS-U2 width matches 65" shelf (4" to side', 'frames); 3 upper, 2 lower frames total.'])
    y = g.note(nx, y, 'lock', 'LOCKED', ['Living Room rail underside is 103-1/2" AFF', '(94" clear above 9-1/2" base; 99-1/2" top).'])
    y = g.note(nx, y, 'prop', 'OPEN', ['8" clear above 48-1/4" shelf for objects', '(56-1/4" to 99-1/2" AFF = 43-1/4" H):', 'working height open to adjust on site.'])
    g.note(nx, y, 'rec', 'Spec', ['Hold 4" spacer off shelf ends and cut each', 'piece to fit on site.'])
    return g.render()


def subpanel_bay(fid):
    """Subpanel inside upper frame DW-U1: recorded position, clearances, pins-only riser bay."""
    s = 4.5
    x_lo, x_hi, y_lo, y_hi = -3.0, 50.0, 36.0, 106.0
    ox, oy = 66, 56
    w, h = 800, oy + (y_hi - y_lo) * s + 30
    g = Svg(w, h, fid, 'Subpanel inside frame DW-U1')
    g.text(12, 22, 'EL-1  Subpanel inside frame DW-U1 (pins-only riser bay)', size=13, weight=700)
    g.text(12, 39, 'Part elevation, equal horizontal and vertical scale, facing west. Station 0 at window casing edge.', size=11, fill=C['muted'])
    X = lambda x: ox + (x - x_lo) * s
    Y = lambda v: oy + (y_hi - v) * s
    g.rect(X(x_lo), Y(y_hi), (x_hi - x_lo) * s, (y_hi - y_lo) * s, fill=C['wall'], stroke=C['border'], sw=1)
    g.rect(X(x_lo), Y(106), (x_hi - x_lo) * s, 2 * s, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
    g.line(X(0), Y(y_hi) - 6, X(0), Y(y_lo) + 6, stroke=C['fg'], sw=1.1, dash='7 3 1.5 3')
    g.text(X(0) - 7, Y(42), '0"', size=10.67, anchor='end', weight=700)
    f = 1.75
    a, b, yb, yt = 4.0, 43.75, 41.0, 100.0
    st = FRAME_STYLE['proposed']
    g.path(band_path(X(a), Y(yt), (b - a) * s, (yt - yb) * s, f * s), fill=st[1], rule='evenodd')
    g.rect(X(a), Y(yt), (b - a) * s, (yt - yb) * s, stroke=st[0], sw=st[3], dash=st[2])
    g.rect(X(a + f), Y(yt - f), (b - a - 2 * f) * s, (yt - yb - 2 * f) * s, stroke=st[0], sw=0.7, dash='2 2')
    g.text(X(a), Y(yt) - 5, 'DW-U1  39-3/4" × 59"', size=11, weight=700, halo=True)
    c0, c1, cb, ct = 23.875 - 7.625, 23.875 + 7.625, 54.0, 76.0
    g.rect(X(c0), Y(106), (c1 - c0) * s, (106 - ct) * s, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=0.95, dash='4 2', op=0.38)
    g.lines(X(23.875) - 10, Y(94), ['no-nail riser bay', '(53" to 121-1/2")'], size=10.67, anchor='middle', fill=C['crimson'], weight=700, halo=True, lead=12.5)
    g.rect(X(c0), Y(ct), (c1 - c0) * s, (ct - cb) * s, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=1.2, dash='5 3')
    g.line(X(23.875), Y(ct + 4), X(23.875), Y(cb - 4), stroke=C['crimson'], sw=0.9, dash='8 3 2 3')
    g.line(X(c0 - 2.5), Y(65), X(c1 + 2.5), Y(65), stroke=C['crimson'], sw=0.9, dash='8 3 2 3')
    g.lines(X(23.875), Y(66.5), ['Subpanel', 'cover'], size=10.5, anchor='middle', weight=700, halo=True)
    vdim(g, X(23.875) + 22, Y(cb), Y(yb + f), '11-1/4"', size=10.5, color=C['open'], weight=700)
    vdim(g, X(23.875) + 22, Y(yt - f), Y(ct), '22-1/4"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(a + f), X(c0), Y(58), 'about 10-1/2"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(c1), X(b - f), Y(58), 'about 10-1/2"', size=10.5, color=C['open'], weight=700)
    hdim(g, X(0), X(23.875), Y(y_lo) + 16, '23-7/8" to panel centre', size=10.5)
    xr = X(x_hi)
    marks = [41, 54, 65, 76, 100, 104]
    for m, yy in zip(marks, spread([Y(m) for m in marks], 12.5)):
        g.line(xr, Y(m), xr + 5, Y(m), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(m), xr + 10, yy, stroke=C['fg'], sw=0.9)
        g.text(xr + 13, yy + 4, inch(m), size=10.5, weight=700 if m == 65 else None)
    nx = xr + 62
    y = 66
    y = g.note(nx, y, 'rec', 'Spec', ['Subpanel centre 23-7/8" from window casing', 'edge at 65" AFF. Cover 54" to 76" AFF.',
                                      '0 outlets on this wall.'])
    y = g.note(nx, y, 'inf', 'Calc', ['Clear inside 1-3/4" frame: 11-1/4" below,', '22-1/4" above, about 10-1/2" each side.'])
    y = g.note(nx, y, 'unk', 'Field', ['Measure installed Subpanel cover width', 'and projection once doorway closes.'])
    y = g.note(nx, y, 'hold', 'HOLD', ['No-nail riser bay (53" to 121-1/2" AFF):', 'fasten DW-U1 top rail with 23-ga angled', 'headless pins only (no brads or screws).'])
    g.note(nx, y, 'rec', 'Spec', ['Fit DW-U1 and DW-L1 after doorway infill', 'closes; keep DW-U1 unbroken around cover.'])
    return g.render()


def pocket_pier(fid):
    """Pocket-door pier in horizontal section (diagram): 23-gauge angled pins only."""
    w, h = 880, 258
    g = Svg(w, h, fid, 'Pocket-door pier in section (diagram, not to scale)')
    g.text(12, 22, 'PK-1  Pocket-door pier in plan section (diagram, not to scale)', size=13, weight=700)
    x0, x1 = 40, 400
    g.rect(x0, 48, x1 - x0, 24, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.text(x0, 43, 'far side of wall: plaster on wood lath', size=10, fill=C['muted'])
    g.rect(x0, 72, x1 - x0, 44, fill='#eef2f1', stroke=C['fg'], sw=1)
    g.rect(x0 + 50, 83, x1 - x0 - 70, 22, fill='#d9cdb8', stroke=C['muted'], sw=1)
    g.text((x0 + x1) / 2 + 15, 98, 'sliding pocket-door leaf inside cavity', size=10.5, anchor='middle')
    g.rect(x0, 116, x1 - x0, 28, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.rect(170, 144, 76, 15, fill=C['newfill'], stroke=C['primary'], sw=1.5)
    # Opposing angled 23-ga pins stopping inside lath
    g.line(196, 163, 206, 125, stroke=C['fg'], sw=1.4)
    g.line(220, 163, 210, 125, stroke=C['fg'], sw=1.4)
    g.text(256, 156, 'New 1-3/4" frame piece', size=10.5, fill=C['primary'], weight=700)
    g.line(201, 134, 128, 176, stroke=C['fg'], sw=0.7)
    g.text(40, 190, '23-ga opposing angled pins stop inside lath', size=10.5)
    vdim(g, x1 + 16, 116, 144, 'wall', size=10.67, color=C['open'], weight=700)
    vdim(g, x1 + 16, 144, 159, 'trim', size=10.67, color=C['open'], weight=700)
    g.text(40, 214, 'Room side', size=10.5, fill=C['muted'], weight=700)
    nx = 500
    y = 58
    y = g.note(nx, y, 'hold', 'HOLD', ['No screws, no brads and no electrical boxes', 'anywhere over pocket-door cavities.'])
    y = g.note(nx, y, 'rec', 'Spec', ['Fasten with 23-ga headless pins only, driven in', 'opposing angled pairs every 6" to 8".'])
    y = g.note(nx, y, 'rec', 'Spec', ['Pin length at most trim plus plaster and lath', 'minus 1/8"; test on a scrap stack first.'])
    g.note(nx, y, 'rec', 'Spec', ['Roll both pocket doors open and shut before', 'and after pinning each pier.'])
    return g.render()


def hall_rail_ends(fid):
    """Hallway 2-1/2 in. gallery rail: decided terminations at casings, projecting corners and inside corners."""
    w, h = 880, 310
    g = Svg(w, h, fid, 'Hallway 2-1/2 in. gallery rail terminations in plan')
    st = FRAME_STYLE['locked']
    pw = 278

    g.text(12, 22, 'H-D1  Hallway 2-1/2" gallery rail terminations (plan view at 38-1/2" to 41" AFF)', size=13, weight=700)
    g.text(12, 39, 'Consistent termination set across Bath door A, Laundry door B, Dining door, projecting corners P0 and P4, and inside corners P7 and P1.', size=11,
           fill=C['muted'])

    # Panel 1: Mitred self-return 1/4" clear of retained door casing (and at P4)
    px, py = 18, 66
    g.text(px, py - 6, '1. At retained door casings (and corner P4)', size=11.5, weight=700)
    g.rect(px, py + 6, 250, 24, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.rect(px + 174, py + 30, 34, 16, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=1)
    g.rect(px + 208, py + 6, 42, 24, fill='#ffffff', stroke=C['muted'], sw=1, dash='4 3')
    g.text(px + 229, py + 22, 'door', size=9.5, anchor='middle', fill=C['muted'])
    g.text(px + 191, py + 60, 'retained casing', size=9.5, anchor='middle', fill=C['muted'])
    g.poly([(px + 18, py + 30), (px + 166, py + 30), (px + 154, py + 42), (px + 18, py + 42)], fill=C['railfill'],
           stroke=st[0], sw=st[3])
    g.poly([(px + 166, py + 30), (px + 166, py + 42), (px + 154, py + 42)], fill='#ffffff', stroke=st[0], sw=1.4)
    g.lines(px, py + 84, ['Mitred 45° self-return back to plaster,', 'stopped 1/4" clear of casing edge', '(and at projecting east corner P4).'], size=10.5)

    # Panel 2: Outside corner P0 wrap (45° mitre wrap from Face E onto L-P1)
    px2 = 18 + pw + 12
    g.text(px2, py - 6, '2. Outside corner P0 (Face E to Face L)', size=11.5, weight=700)
    g.rect(px2 + 86, py + 6, 160, 56, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    cxp, cyp = px2 + 86, py + 62
    g.rect(px2 + 192, cyp, 30, 14, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=1)
    g.text(px2 + 207, cyp + 27, 'bath casing', size=9.5, anchor='middle', fill=C['muted'])
    g.text(px2 + 72, py + 22, 'Face E', size=10.5, weight=700, fill=C['primary'], anchor='end')
    g.text(px2 + 138, cyp + 27, 'L-P1', size=10.5, weight=700, fill=C['primary'], anchor='middle')
    g.poly([(cxp, py + 6), (cxp, cyp), (cxp - 11, cyp + 11), (cxp - 11, py + 6)], fill=C['railfill'], stroke=st[0], sw=st[3])
    g.poly([(cxp, cyp), (px2 + 184, cyp), (px2 + 173, cyp + 11), (cxp - 11, cyp + 11)], fill=C['railfill'], stroke=st[0], sw=st[3])
    g.poly([(px2 + 184, cyp), (px2 + 184, cyp + 11), (px2 + 173, cyp + 11)], fill='#ffffff', stroke=st[0], sw=1.3)
    g.line(cxp, cyp, cxp - 11, cyp + 11, stroke=st[0], sw=1.4)
    g.circle(cxp, cyp, 2.8, fill=C['fg'])
    g.text(cxp - 16, cyp + 14, 'P0', size=10, anchor='end', weight=700)
    g.lines(px2, py + 112, ['45° outside mitre wrap around P0 onto', 'L-P1, ending in a self-return 1/4" clear', 'of Bath door A casing.'], size=10.5)

    # Panel 3: Inside corners P7 and P1 (square cut and scribe)
    px3 = 18 + 2 * (pw + 12)
    g.text(px3, py - 6, '3. Inside corners P7 and P1', size=11.5, weight=700)
    g.rect(px3 + 20, py + 6, 210, 24, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.rect(px3 + 206, py + 6, 24, 82, fill=f'url(#{fid}-cut)', stroke=C['fg'], sw=1)
    g.rect(px3 + 20, py + 30, 186, 12, fill=C['railfill'], stroke=st[0], sw=st[3])
    g.line(px3 + 206, py + 30, px3 + 206, py + 42, stroke=st[0], sw=2.4)
    g.text(px3 + 196, py + 68, 'adjoining wall: no rail', size=9.5, fill=C['muted'], anchor='end')
    g.lines(px3, py + 112, ['Square cut, scribed tight to adjoining', 'wall plaster (lightwell wall at P7 and', 'Bedroom-door wall at P1).'], size=10.5)

    y = 248
    y = g.note(12, y, 'rec', 'Spec', ['Fasten rail with two 15-ga or 16-ga 2-1/2" finish nails at every stud; pin small return pieces with 23-ga pins.'])
    g.note(12, y, 'unk', 'Field', ['Verify Bath A outward door swing and stop so the P0 wrap and L-P1 rail clear the opened door leaf.'])
    return g.render()


def sweep_extras(bath, murphy, color_bath=C['crimson'], color_open=C['open']):
    """Draws hallway door sweeps on the Hallway key plan."""
    def draw(g, PX, PY, k):
        hx, hy = bath['hinge']
        r = bath['leaf_m']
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
