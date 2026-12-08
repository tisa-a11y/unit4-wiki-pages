"""Drawing helpers for the Unit 4 trim-plan update (stdlib only, static SVG).

Everything here is computed from numbers in src/data/*.json. Equal X and Y
scale in every elevation and plan (scale X == scale Y). Line meaning does not
rely on colour alone:

  RETAINED   hatched grey band, thin outline          (existing trim, stays)
  NEW        solid heavy outline, light fill           (locked design, new trim)
  SCHEMATIC  long-dash outline                         (width waits for field tape)
  STUDY      short-dash amber outline                  (hallway study, not selected)
  HOLD       crimson cross-hatch + text label          (recorded hold / no-screw zone)
  CONTEXT    dotted outline                            (furniture, adjacent rooms)
"""
from fractions import Fraction
import html

FONT = "'DejaVu Sans','IBM Plex Sans',-apple-system,'Helvetica Neue',Arial,sans-serif"

# Sheet (print) mode. The sheet builder sets this before any figure is drawn:
#   scale     SVG units per inch of wall on every elevation. 4.0 with 1 unit = 1 CSS px = 1/96 in. is 1/2 in. = 1 ft (1:24).
#   min_font  smallest lettering in CSS px on the sheet. 10.67 px = 8 pt.
#   show      {figure id: k}: a figure shown at k CSS px per SVG unit (default 1). Its lettering floor becomes min_font / k units,
#             so the smallest text still prints at 8 pt. Elevations are always shown at k = 1 so the stated scale is true.
# None (the default) leaves every figure exactly as the screen pages drew it.
PRINT = None
_FLOOR = [0.0]   # lettering floor of the figure being drawn, in SVG units


def _fs(size):
    return max(size, _FLOOR[0]) if PRINT else size
C = dict(
    fg='#1d2326', muted='#5d686d', border='#d9dedc', surface='#f4f5f3', paper='#fcfdfd',
    wall='#fbfbf8', frieze='#f3f4f1',
    primary='#1f5f7a', newfill='#d6e7ee', railfill='#bcd6e0',
    open='#9a5b06', opensoft='#f7ecd9', lock='#2f6b3f', locksoft='#e4efe6',
    crimson='#a8281c', crimsonsoft='#f9e6e4',
    ret='#7b8589', retfill='#e6e8e4', ctx='#8a9296',
)


def esc(s):
    return html.escape(str(s), quote=False)


def fr(x, approx=True):
    """Inches as a mixed fraction to the nearest 1/16. Marks inexact values with ≈."""
    neg = x < 0
    x = abs(x)
    n = round(x * 16)
    exact = abs(x * 16 - n) < 1e-6
    q = Fraction(n, 16)
    w = q.numerator // q.denominator
    f = q - w
    if f and w:
        s = f'{w}-{f.numerator}/{f.denominator}'
    elif f:
        s = f'{f.numerator}/{f.denominator}'
    else:
        s = f'{w}'
    return ('-' if neg else '') + ('' if exact or not approx else '≈') + s


def inch(x, approx=True):
    return fr(x, approx) + '"'


def est_w(s, size):
    """Rough rendered width of a label in px (used only to choose label placement)."""
    return len(str(s)) * size * 0.56


def spread(ys, gap):
    """Nudge label positions apart so neighbours are at least `gap` px apart (order kept)."""
    idx = sorted(range(len(ys)), key=lambda i: ys[i])
    out = [ys[i] for i in idx]
    for _ in range(200):
        moved = False
        for a in range(len(out) - 1):
            d = out[a + 1] - out[a]
            if d < gap - 1e-6:
                push = (gap - d) / 2
                out[a] -= push
                out[a + 1] += push
                moved = True
        if not moved:
            break
    res = [0.0] * len(ys)
    for k, i in enumerate(idx):
        res[i] = out[k]
    return res


class Svg:
    """Tiny SVG string builder with a per-figure id prefix for patterns."""

    def __init__(self, w, h, fid, title, desc=''):
        self.w, self.h, self.fid = w, h, fid
        self.o = []
        self.title, self.desc = title, desc
        if PRINT:
            _FLOOR[0] = PRINT['min_font'] / PRINT.get('show', {}).get(fid, 1.0)

    # -- primitives ---------------------------------------------------------
    def add(self, s):
        self.o.append(s)

    def rect(self, x, y, w, h, fill='none', stroke=None, sw=1, dash=None, rx=0, op=None, extra=''):
        a = f'<rect x="{x:.2f}" y="{y:.2f}" width="{max(w, 0):.2f}" height="{max(h, 0):.2f}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if rx:
            a += f' rx="{rx}"'
        if op is not None:
            a += f' opacity="{op}"'
        self.o.append(a + (' ' + extra if extra else '') + '/>')

    def line(self, x1, y1, x2, y2, stroke=C['fg'], sw=1, dash=None, cap=None):
        a = f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if cap:
            a += f' stroke-linecap="{cap}"'
        self.o.append(a + '/>')

    def path(self, d, fill='none', stroke=None, sw=1, dash=None, rule=None, op=None, join=None):
        a = f'<path d="{d}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if rule:
            a += f' fill-rule="{rule}"'
        if op is not None:
            a += f' opacity="{op}"'
        if join:
            a += f' stroke-linejoin="{join}"'
        self.o.append(a + '/>')

    def poly(self, pts, fill='none', stroke=None, sw=1, dash=None, close=True, op=None, join='miter'):
        d = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + (' Z' if close else '')
        self.path(d, fill, stroke, sw, dash, op=op, join=join)

    def circle(self, x, y, r, fill='none', stroke=None, sw=1):
        a = f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        self.o.append(a + '/>')

    def text(self, x, y, s, size=12, fill=C['fg'], anchor='start', weight=None, rot=None, italic=False,
             halo=False):
        size = _fs(size)
        a = f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" fill="{fill}"'
        if anchor != 'start':
            a += f' text-anchor="{anchor}"'
        if weight:
            a += f' font-weight="{weight}"'
        if italic:
            a += ' font-style="italic"'
        if rot is not None:
            a += f' transform="rotate({rot} {x:.2f} {y:.2f})"'
        if halo:
            a += f' stroke="{C["paper"]}" stroke-width="3.4" paint-order="stroke" stroke-linejoin="round"'
        self.o.append(a + f'>{esc(s)}</text>')

    def lines(self, x, y, rows, size=11, lead=None, **kw):
        """Several text lines from one anchor. Returns the y after the last line."""
        lead = lead or _fs(size) + 3
        for i, row in enumerate(rows):
            self.text(x, y + i * lead, row, size=size, **kw)
        return y + len(rows) * lead

    def tag(self, x, y, s, kind='prop', size=10.5, anchor='start'):
        """Evidence tag: small outlined label. kind in rec/obs/inf/prop/unk/lock/hold/model."""
        style = {
            'rec': (C['fg'], '#ffffff', None), 'lock': (C['lock'], C['locksoft'], None),
            'model': (C['primary'], '#eef4f7', None), 'obs': (C['muted'], '#ffffff', None),
            'inf': (C['muted'], '#ffffff', '3 2'), 'prop': (C['open'], C['opensoft'], '4 2'),
            'unk': (C['muted'], C['surface'], '1.5 2'), 'hold': (C['crimson'], C['crimsonsoft'], None),
        }[kind]
        size = _fs(size)
        w = len(s) * size * 0.62 + 10
        x0 = x if anchor == 'start' else (x - w if anchor == 'end' else x - w / 2)
        self.rect(x0, y - size - 2.5, w, size + 6.5, fill=style[1], stroke=style[0], sw=0.9, dash=style[2], rx=2.5)
        self.text(x0 + w / 2, y + 0.5, s, size=size, fill=style[0], anchor='middle', weight=700)
        return w

    def note(self, x, y, kind, word, rows, size=10.5, lead=14):
        """Evidence tag followed by one or more text lines. Returns the y for the next note."""
        tw = self.tag(x, y, word, kind=kind, size=10)
        for i, row in enumerate(rows):
            self.text(x + tw + 7, y + i * lead, row, size=size)
        return y + max(1, len(rows)) * lead + 6

    # -- shared defs --------------------------------------------------------
    def defs(self):
        p = self.fid
        return (
            '<defs>'
            f'<pattern id="{p}-ret" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="7" height="7" fill="{C["retfill"]}"/>'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{C["ret"]}" stroke-width="1.5"/></pattern>'
            f'<pattern id="{p}-hold" width="9" height="9" patternUnits="userSpaceOnUse">'
            f'<rect width="9" height="9" fill="{C["crimsonsoft"]}"/>'
            f'<path d="M0 0L9 9M9 0L0 9" stroke="{C["crimson"]}" stroke-width="0.8" opacity="0.6"/></pattern>'
            f'<pattern id="{p}-ctx" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
            f'<rect width="10" height="10" fill="#f0f1ee"/>'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="#c9cdc9" stroke-width="2.2"/></pattern>'
            f'<pattern id="{p}-cut" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="5" height="5" fill="#d7dad6"/>'
            f'<line x1="0" y1="0" x2="0" y2="5" stroke="{C["fg"]}" stroke-width="1.1"/></pattern>'
            '</defs>'
        )

    def render(self, min_width=None, max_scale=1.3):
        """min-width keeps lettering readable on a phone (the figure pans sideways);
        max-width stops small details from blowing up on a wide screen."""
        if min_width is None:
            min_width = round(self.w * 0.9)
        min_width = min(min_width, round(self.w))
        style = (f'width:100%;height:auto;display:block;margin:0 auto;min-width:{min_width}px;'
                 f'max-width:{round(self.w * max_scale)}px;')
        if PRINT:
            # a sheet shows a figure at k CSS px per unit (1 for every elevation), so lettering and the stated scale are true on paper
            k = PRINT.get('show', {}).get(self.fid, 1.0)
            style = f'width:{self.w * k:.1f}px;height:{self.h * k:.1f}px;display:block;' 
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" role="img" '
                f'aria-labelledby="{self.fid}-t" style="{style}font-family:{FONT};">'
                f'<title id="{self.fid}-t">{esc(self.title)}</title>')
        if self.desc:
            head += f'<desc>{esc(self.desc)}</desc>'
        paper = '#ffffff' if PRINT else C['paper']
        return head + self.defs() + f'<rect x="0" y="0" width="{self.w:.0f}" height="{self.h:.0f}" fill="{paper}"/>' \
            + ''.join(self.o) + '</svg>'


# ---------------------------------------------------------------------------
# dimension helpers
# ---------------------------------------------------------------------------
def hdim(g, x1, x2, y, label, size=11.5, color=C['fg'], below=False, tick=4.5, dash=None, weight=None, raise_by=0):
    """Horizontal dimension with slash ticks. Label above the line (or below)."""
    g.line(x1, y, x2, y, stroke=color, sw=0.9, dash=dash)
    for x in (x1, x2):
        g.line(x - tick * 0.7, y + tick, x + tick * 0.7, y - tick, stroke=color, sw=1.1)
        g.line(x, y - tick - 1, x, y + tick + 1, stroke=color, sw=0.6)
    if label:
        g.text((x1 + x2) / 2, y + (size + 3 if below else -4.5 - raise_by), label, size=size, fill=color,
               anchor='middle', weight=weight, halo=True)


def vdim(g, x, y1, y2, label, size=11.5, color=C['fg'], tick=4.5, side='right', weight=None):
    g.line(x, y1, x, y2, stroke=color, sw=0.9)
    for y in (y1, y2):
        g.line(x - tick, y + tick * 0.7, x + tick, y - tick * 0.7, stroke=color, sw=1.1)
        g.line(x - tick - 1, y, x + tick + 1, y, stroke=color, sw=0.6)
    if label:
        if side == 'right':
            g.text(x + 7, (y1 + y2) / 2 + size * 0.36, label, size=size, fill=color, weight=weight)
        else:
            g.text(x - 7, (y1 + y2) / 2 + size * 0.36, label, size=size, fill=color, anchor='end', weight=weight)


def band_path(x, y, w, h, f):
    """Even-odd path of a rectangular moulding band drawn INSIDE the outside bounds."""
    return (f'M{x:.2f} {y:.2f}h{w:.2f}v{h:.2f}h{-w:.2f}Z '
            f'M{x + f:.2f} {y + f:.2f}h{w - 2 * f:.2f}v{h - 2 * f:.2f}h{-(w - 2 * f):.2f}Z')


# ---------------------------------------------------------------------------
# face-on wall elevation
# ---------------------------------------------------------------------------
FRAME_STYLE = {
    # status: (stroke, fill, dash, stroke width)
    'locked': (C['primary'], C['newfill'], None, 1.7),
    'recorded': (C['primary'], C['newfill'], None, 1.7),
    'schematic': (C['primary'], '#eaf2f5', '9 4', 1.5),
    'study': (C['open'], C['opensoft'], '5 3', 1.5),
    'preview': (C['open'], '#fbf4e6', '3 3', 1.3),
    'history': (C['muted'], 'none', '4 3', 1.1),   # a previous edition, kept for reference
    'hold': (C['crimson'], C['crimsonsoft'], '7 3 2 3', 1.5),   # drawn where the plan would put it; not released (owner decision pending)
    'proposed': (C['open'], C['opensoft'], '5 3', 1.5),        # OPEN: drawn to a recommendation the owner has not accepted
}
SOLID = ('locked', 'recorded')


def elevation(wall, datums, fid, scale=None, target_px=700, opts=None):
    """Face-on elevation of one wall. Returns SVG markup.

    wall keys: sheet, title, facing, left_dir, right_dir, length, length_label, length_class, station0,
    ctx_left/ctx_right {w, lines, base_continues}, end_left/end_right {kind, label},
    frames, rails, devices, panels, openings, zones, furniture, bands, notes_on_wall, tags,
    cl, cl_label, show_from_cl, ladder, ladder_notes, ladder_note_pad, pieces, chain_edges,
    frame_status (default for frames and rails), badge, crown, crop_h (draw only the lower wall),
    stack_narrow_labels (a narrow frame gets id / width / height on three lines instead of a rotated label),
    field_hold (a fixed object on the wall that is decided but not measured: drawn as a symbol zone with a measure row; see below),
    subtitle (replaces the standard line under the title, for a wall where one thing is not drawn to scale).
    """
    opts = opts or {}
    L = wall['length']
    cropped = 'crop_h' in wall
    ceil = wall['crop_h'] if cropped else wall.get('ceiling', datums['ceiling'])
    cl_w = wall.get('ctx_left', {}).get('w', 0)
    cr_w = wall.get('ctx_right', {}).get('w', 0)
    total_w = cl_w + L + cr_w
    P = PRINT
    s = P['scale'] if P else (scale or min(6.0, target_px / total_w))
    has_cl = wall.get('cl') is not None
    from_cl = bool(wall.get('show_from_cl')) and has_cl
    ozc = wall.get('outside_zone_callout')
    pad = wall.get('ladder_note_pad', 0)
    ML, MR = 34, 178 + pad
    MT = (122 if from_cl else (98 if has_cl else 80)) + (26 if ozc else 0)
    MB = 162
    Wpx, Hpx = total_w * s, ceil * s
    fx0, fx1 = wall.get('face_span', (0, L))
    len_lbl = (wall.get('length_label_print') if P else None) or wall.get('length_label', inch(L))
    dim_rows = wall.get('dim_rows')
    if P:
        # sheet mode: the title, the status badge and the end notes are printed by the sheet, so the margins are tight
        ML = 16
        MT = (56 if from_cl else (48 if has_cl else 24)) + (28 if ozc else 0)
        MB = 124 + (17 if est_w(len_lbl, 11.5) > (fx1 - fx0) * s - 10 else 0)
        if dim_rows:
            MB = 38 + 34 * (len(dim_rows) - 1) + 34
    # narrow walls: keep room for the title strip and stack the end notes
    narrow_wall = (not P) and (ML + Wpx + MR) < 720
    if narrow_wall:
        MB += 30
    vbw, vbh = (ML + Wpx + MR if P else max(ML + Wpx + MR, 720)), MT + Hpx + MB
    g = Svg(vbw, vbh, fid, f"{wall['sheet']} — {wall['title']}, face-on elevation",
            f"Standing in the room facing {wall['facing']}; left is {wall['left_dir']}, right is {wall['right_dir']}.")
    X = lambda x: ML + (cl_w + x) * s
    Y = lambda h: MT + (ceil - h) * s
    f = datums.get('frame_face_nominal', 1.25)
    base_top, high_u = datums['base_top'], datums['high_under']
    high_face = datums.get('high_face_symbol', 2.0)
    default_status = wall.get('frame_status', 'locked')
    pid = fid

    # sheet title strip (on a printed sheet the title block carries these)
    face_word = {'N': 'NORTH', 'S': 'SOUTH', 'E': 'EAST', 'W': 'WEST'}[wall['facing']]
    if not P:
        g.text(ML, 20, f"{wall['sheet']}  ·  {wall['title']}", size=15, weight=700)
        g.text(ML, 39, wall.get('subtitle') or (f"Face-on, standing in the room facing {face_word}.  Equal X and Y scale.  "
                                                f"Heights AFF; bare subfloor = AFF + t (t not measured)."), size=11.5, fill=C['muted'])
        if wall.get('badge'):
            kind, txt = wall['badge']
            g.tag(vbw - 10, 22, txt, kind=kind, size=11, anchor='end')

    # wall field
    g.rect(X(-cl_w), Y(ceil), Wpx, Hpx, fill=C['wall'], stroke=C['fg'], sw=1.4)
    if not cropped:
        g.rect(X(-cl_w), Y(ceil), Wpx, (ceil - high_u - high_face) * s, fill=C['frieze'])
        g.line(X(-cl_w), Y(ceil), X(L + cr_w), Y(ceil), stroke=C['fg'], sw=1.4)
        if wall.get('crown'):
            g.rect(X(-cl_w), Y(ceil), Wpx, 3.0 * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=0.9)

    # context zones (same wall plane continuing, or the adjacent opening)
    for side, key in (('L', 'ctx_left'), ('R', 'ctx_right')):
        cz = wall.get(key)
        if not cz:
            continue
        x0 = -cl_w if side == 'L' else L
        xb = X(0) if side == 'L' else X(L)
        if cz.get('plain'):
            # the same wall, drawn in full beyond station 0 (for example the window end of Dining west)
            g.line(xb, Y(ceil) - 6, xb, Y(0) + 6, stroke=C['fg'], sw=0.9, dash='7 3 1.5 3')
            continue
        g.rect(X(x0), Y(ceil), cz['w'] * s, Hpx, fill=f'url(#{pid}-ctx)', op=0.75)
        g.line(xb, Y(ceil) - 6, xb, Y(0) + 6, stroke=C['fg'], sw=1.2, dash='7 3 1.5 3')
        cx = X(x0 + cz['w'] / 2)
        rows = cz.get('lines', [])
        if cz['w'] * s >= 150:
            for i, ln in enumerate(rows):
                g.text(cx, Y(min(72, ceil * 0.6)) + i * 15, ln, size=11, fill=C['fg'], anchor='middle',
                       weight=700 if i == 0 else None, halo=True)
        else:
            step = 14.5
            x_first = cx - (len(rows) - 1) * step / 2
            for i, ln in enumerate(rows):
                g.text(x_first + i * step + 4, Y(min(60, ceil * 0.55)), ln, size=11, fill=C['fg'], anchor='middle',
                       weight=700 if i == 0 else None, rot=-90, halo=True)

    # where the retained base and high trim run (they stop at openings)
    openings = wall.get('openings', [])
    x_lo = -cl_w if wall.get('ctx_left', {}).get('base_continues', True) else 0
    x_hi = L + cr_w if wall.get('ctx_right', {}).get('base_continues', True) else L
    solid = []
    cuts = sorted((o['x0'] - o.get('casing', 0), o['x1'] + o.get('casing', 0)) for o in openings
                  if o.get('cuts_base', True))
    # field_hold: a fixed object whose place and size are NOT measured. It is drawn as a symbol on the wall centre, one third
    # of the wall wide. That third is a drawing convention only: no data file holds a position or a size for the object, and
    # nothing on the sheet gives its edges a number. The retained base is drawn up to the symbol, not through it.
    hold = wall.get('field_hold')
    if hold:
        hx0, hx1 = L / 3, 2 * L / 3
        cuts = sorted(cuts + [(hx0, hx1)])
    # A low built-in whose size is not on record: a dashed placeholder outline. The base is drawn up to it, not through it.
    builtin = wall.get('builtin')
    if builtin:
        ovh = builtin.get('overhang', 1.0) if builtin.get('style') in ('dining_hutch', 'fireplace_mantel') else 0.0
        cuts = sorted(cuts + [(builtin['x0'] + ovh, builtin['x1'] - ovh)])
    # Something known to be on the wall whose place and size are not on record (zigzag edges: not an outline to scale from).
    placeholders = wall.get('placeholders', [])
    cuts = sorted(cuts + [(ph['x0'], ph['x1']) for ph in placeholders if ph.get('cuts_base') or ph.get('new_base')])
    cur = x_lo
    for a, b in cuts:
        if a > cur:
            solid.append((cur, a))
        cur = max(cur, b)
    if cur < x_hi:
        solid.append((cur, x_hi))
    hi_ranges = [(x_lo, x_hi)]
    hi_cutters = [o for o in openings if o.get('cuts_high')]
    hi_cutters += [dict(x0=wn['x0'], x1=wn['x1'], casing=wn.get('casing', 0)) for wn in wall.get('windows', []) if wn.get('cuts_high', True)]
    hi_cutters += [dict(x0=ph['x0'], x1=ph['x1']) for ph in placeholders if ph.get('cuts_high') or ph.get('new_high')]
    for o in hi_cutters:
        if True:
            nr = []
            oa, ob = o['x0'] - o.get('casing', 0), o['x1'] + o.get('casing', 0)
            for a, b in hi_ranges:
                if ob <= a or oa >= b:
                    nr.append((a, b))
                else:
                    if oa > a:
                        nr.append((a, oa))
                    if ob < b:
                        nr.append((ob, b))
            hi_ranges = nr
    if not cropped:
        for a, b in hi_ranges:
            g.rect(X(a), Y(high_u + high_face), (b - a) * s, high_face * s, fill=f'url(#{pid}-ret)', stroke=C['ret'],
                   sw=0.9)
            g.line(X(a), Y(high_u), X(b), Y(high_u), stroke=C['fg'], sw=1.1)
    for a, b in solid:
        g.rect(X(a), Y(base_top), (b - a) * s, base_top * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=0.9)
        g.line(X(a), Y(base_top), X(b), Y(base_top), stroke=C['fg'], sw=1.1)

    # openings
    for o in openings:
        cw = o.get('casing', 0)
        h = min(o['h'], ceil)
        kind = o.get('kind', 'door')
        ear = o.get('head_ear', 0.0)
        if cw and ear:
            hmid = min(h + cw * 0.52, ceil)
            htop = min(h + cw + 0.8, ceil)
            # Side casings up to head h, architrave band, plus flared head-cornice ears projecting `ear` past side casings (IMG_0789)
            g.rect(X(o['x0'] - cw), Y(h), cw * s, h * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=1.0)
            g.rect(X(o['x1']), Y(h), cw * s, h * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=1.0)
            g.rect(X(o['x0'] - cw), Y(hmid), (o['x1'] - o['x0'] + 2 * cw) * s, (hmid - h) * s,
                   fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=1.0)
            g.poly([(X(o['x0'] - cw), Y(hmid)), (X(o['x1'] + cw), Y(hmid)),
                    (X(o['x1'] + cw + ear), Y(htop)), (X(o['x0'] - cw - ear), Y(htop))],
                   fill=f'url(#{pid}-ret)', stroke=C['fg'], sw=1.15)
            # Plumb projection datum lines from flared head-ear tips down to bottom 4" reveal dimension ticks [RUL-20261207-26]
            for ex_tip in (o['x0'] - cw - ear, o['x1'] + cw + ear):
                g.line(X(ex_tip), Y(htop), X(ex_tip), Y(0) + 4, stroke=C['open'], sw=0.95, dash='4 3')
        elif cw:
            g.rect(X(o['x0'] - cw), Y(min(h + cw, ceil)), (o['x1'] - o['x0'] + 2 * cw) * s, min(h + cw, ceil) * s,
                   fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=0.9, dash='2 2')
        fill = {'door': '#ffffff', 'pocket': '#eef2f1', 'window': '#eef5f8', 'mantel': '#ebe7dd',
                'opening': '#ffffff'}.get(kind, '#ffffff')
        g.rect(X(o['x0']), Y(h), (o['x1'] - o['x0']) * s, h * s, fill=fill, stroke=C['muted'], sw=1.2,
               dash='6 3' if o.get('provisional') else None)
        if kind == 'pocket':
            mid = (o['x0'] + o['x1']) / 2
            g.line(X(mid), Y(h), X(mid), Y(0), stroke=C['muted'], sw=1)
        tr = o.get('transom')
        if tr:
            # a transom light over the door head: seen in a photo, height not on record, so it is dashed
            tt = min(tr['top'], ceil)
            bar = tr.get('bar', 2.0)
            if cw:
                g.rect(X(o['x0'] - cw), Y(tt + cw), (o['x1'] - o['x0'] + 2 * cw) * s, (tt - h) * s, fill=f'url(#{pid}-ret)',
                       stroke=C['ret'], sw=0.9, dash='2 2')
            g.rect(X(o['x0']), Y(tt), (o['x1'] - o['x0']) * s, (tt - h - bar) * s, fill='#eef5f8', stroke=C['muted'], sw=1.1, dash='5 3')
            for i, ln in enumerate(tr.get('lines', [])):
                g.text(X((o['x0'] + o['x1']) / 2), Y(tt) + 13 + i * 13, ln, size=10.5, fill=C['fg'], anchor='middle',
                       weight=700 if i == 0 else None, halo=True)
        if o.get('hinge'):
            # door-swing convention: the apex of the dashed V points at the hinge side
            hx = o['x0'] if o['hinge'] == 'left' else o['x1']
            fx = o['x1'] if o['hinge'] == 'left' else o['x0']
            g.poly([(X(fx), Y(h)), (X(hx), Y(h / 2)), (X(fx), Y(0))], stroke=C['muted'], sw=0.8, dash='5 4',
                   close=False)
        rows = o.get('lines', [])
        ly = Y(min(h, o.get('label_h', h * 0.62)))
        if rows and o.get('opaque_label_bg'):
            ocx = X((o['x0'] + o['x1']) / 2 + o.get('label_dx', 0))
            ow = max(est_w(ln, _fs(11.5)) for ln in rows) + 10
            g.rect(ocx - ow / 2, ly - 12.5, ow, len(rows) * 15 + 3, fill=fill, rx=2)
        for i, ln in enumerate(rows):
            col = C['crimson'] if ln.isupper() and ('NO ' in ln or 'HOLD' in ln) else C['fg']
            g.text(X((o['x0'] + o['x1']) / 2 + o.get('label_dx', 0)), ly + i * 15, ln, size=11.5, fill=col, anchor='middle',
                   weight=700 if i == 0 else None, halo=True)

    # windows: a sash window with a stool, an apron, wall below it and the baseboard running on under it
    for wn in wall.get('windows', []):
        cw = wn.get('casing', 0)
        wx0, wx1, head, sill = wn['x0'], wn['x1'], wn['head'], wn['sill']
        prov = '5 3' if wn.get('provisional') else None
        g.rect(X(wx0 - cw), Y(head + cw), (wx1 - wx0 + 2 * cw) * s, (head + cw - sill) * s, fill=f'url(#{pid}-ret)', stroke=C['ret'],
               sw=0.9, dash='2 2')
        g.rect(X(wx0), Y(head), (wx1 - wx0) * s, (head - sill) * s, fill='#eef5f8', stroke=C['muted'], sw=1.2, dash=prov)
        nsash = 2 if wn.get('pair') else 1
        mull = wn.get('mullion', 3.0) if nsash == 2 else 0
        sash_w = (wx1 - wx0 - mull) / nsash
        my = sill + (head - sill) / 2
        for i in range(nsash):
            sx = wx0 + i * (sash_w + mull)
            g.rect(X(sx) + 2.5, Y(head) + 2.5, sash_w * s - 5, (head - my) * s - 4, stroke=C['muted'], sw=0.7)
            g.rect(X(sx) + 2.5, Y(my) + 1.5, sash_w * s - 5, (my - sill) * s - 4, stroke=C['muted'], sw=0.7)
            g.line(X(sx), Y(my), X(sx + sash_w), Y(my), stroke=C['muted'], sw=1.8)
        if nsash == 2:
            g.rect(X(wx0 + sash_w), Y(head), mull * s, (head - sill) * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=0.8)
        horn = wn.get('horn', 1.0)
        g.rect(X(wx0 - cw), Y(sill - 1.25), (wx1 - wx0 + 2 * cw) * s, 3.5 * s, fill=f'url(#{pid}-ret)', stroke=C['ret'], sw=0.9, dash=prov)
        g.rect(X(wx0 - cw - horn), Y(sill), (wx1 - wx0 + 2 * cw + 2 * horn) * s, 1.25 * s, fill='#ffffff', stroke=C['fg'], sw=1.1, dash=prov)
        for i, ln in enumerate(wn.get('lines', [])):
            g.text(X((wx0 + wx1) / 2), Y(wn.get('label_h', head - 6)) + i * 14, ln, size=10.5, fill=C['fg'], anchor='middle',
                   weight=700 if i == 0 else None, halo=True)

    # placeholders: zigzag edges mean "it is there; its edges are not on record"
    for ph in placeholders:
        px0, px1, py0, py1 = ph['x0'], ph['x1'], ph.get('y0', 0), min(ph['y1'], ceil)
        if ph.get('style') == 'dashed':
            # planned doorway infill: light muted dashed outline so frames and baseboard read cleanly in foreground
            g.rect(X(px0), Y(py1), (px1 - px0) * s, (py1 - py0) * s, fill='#fdfcf8', stroke='#9aa2a6', sw=0.85, dash='5 4', op=0.62)
            if ph.get('new_base'):
                g.rect(X(px0), Y(base_top), (px1 - px0) * s, base_top * s, fill='#eef4f7', stroke=C['primary'], sw=0.95, dash='5 3', op=0.85)
            if ph.get('new_high'):
                g.rect(X(px0), Y(high_u + high_face), (px1 - px0) * s, high_face * s, fill='#eef4f7', stroke=C['primary'], sw=0.95, dash='5 3', op=0.85)
            continue
        g.rect(X(px0), Y(py1), (px1 - px0) * s, (py1 - py0) * s, fill=f'url(#{pid}-hold)', op=0.3)
        nz = max(8, int((py1 - py0) * s // 13))
        for xx in (px0, px1):
            g.poly([(X(xx) + (3 if i % 2 else -3), Y(py1) + (py1 - py0) * s * i / nz) for i in range(nz + 1)],
                   stroke=C['crimson'], sw=1.2, close=False)
        nt = max(6, int((px1 - px0) * s // 13))
        g.poly([(X(px0) + (px1 - px0) * s * i / nt, Y(py1) + (3 if i % 2 else -3)) for i in range(nt + 1)],
               stroke=C['crimson'], sw=1.2, close=False)

    if builtin:
        bx0, bx1, btop = builtin['x0'], builtin['x1'], builtin['top']
        if builtin.get('style') == 'dining_hutch':
            ovh = builtin.get('overhang', 2.125)
            cap_h = builtin.get('cap', 2.0)
            frieze_h, plinth_h, sh_t = 1.75, 3.5, 1.15
            cx0, cx1 = bx0 + ovh, bx1 - ovh
            cw = cx1 - cx0
            # Taped [RUL-20261207-22]: 72" cabinet base, 15.5" side bays, 32" center bay -> 4 stiles = (72 - 63)/4 = 2.25"
            w_side = builtin.get('side_bay_in', 15.5) * (cw / 72.0)
            w_mid = builtin.get('center_bay_in', 32.0) * (cw / 72.0)
            st_w = (cw - 2 * w_side - w_mid) / 4.0
            # White cabinet carcass, plinth, under-cornice frieze rail, and projecting flat top mantel
            g.rect(X(cx0), Y(btop - cap_h), cw * s, (btop - cap_h) * s, fill='#faf8f3', stroke=C['fg'], sw=1.1)
            g.rect(X(bx0), Y(btop), (bx1 - bx0) * s, cap_h * s, fill='#faf8f3', stroke=C['fg'], sw=1.2)
            iy0, iy1 = plinth_h, btop - cap_h - frieze_h
            ih = iy1 - iy0
            g.line(X(cx0), Y(iy0), X(cx1), Y(iy0), stroke=C['fg'], sw=0.9)
            g.line(X(cx0), Y(iy1), X(cx1), Y(iy1), stroke=C['fg'], sw=0.8)
            lx0, lx1 = cx0 + st_w, cx0 + st_w + w_side
            mx0, mx1 = lx1 + st_w, lx1 + st_w + w_mid
            rx0, rx1 = mx1 + st_w, cx1 - st_w
            y_upper_div = iy1 - ih * 0.34
            y_side_lo = iy0 + (y_upper_div - sh_t - iy0) / 2
            # Left and right 15-1/2" 3-shelf open side bays (dark stained wood interior)
            for sx0, sx1 in ((lx0, lx1), (rx0, rx1)):
                bw = (sx1 - sx0) * s
                g.rect(X(sx0), Y(iy1), bw, ih * s, fill='#d9d0c1', stroke=C['muted'], sw=0.9)
                for sy in (y_upper_div, y_side_lo + sh_t / 2):
                    g.rect(X(sx0), Y(sy), bw, sh_t * s, fill='#faf8f3', stroke=C['fg'], sw=0.85)
            # Center 32" upper open display bay with flanking decorative pilasters/columns
            mw = (mx1 - mx0) * s
            up_h = iy1 - y_upper_div
            g.rect(X(mx0), Y(iy1), mw, up_h * s, fill='#f2efe9', stroke=C['muted'], sw=0.9)
            col_w = 1.6 * (cw / 72.0)
            for col_x in (mx0 + 0.35, mx1 - 0.35 - col_w):
                g.rect(X(col_x), Y(iy1), col_w * s, up_h * s, fill='#faf8f3', stroke=C['fg'], sw=0.75)
            y_low_top = y_upper_div - sh_t
            g.rect(X(mx0), Y(y_upper_div), mw, sh_t * s, fill='#faf8f3', stroke=C['fg'], sw=0.95)
            # Lower center divided down the middle into 2x2 = 4 open white shelf cubbies (per field photo [RUL-20261207-22])
            div_w = 1.25
            m_mid = (mx0 + mx1) / 2
            dx0, dx1 = mx0, m_mid - div_w / 2
            ox0, ox1 = m_mid + div_w / 2, mx1
            y_cub_sh = iy0 + (y_low_top - iy0 + sh_t) / 2
            for qx0, qx1 in ((dx0, dx1), (ox0, ox1)):
                qw = (qx1 - qx0) * s
                g.rect(X(qx0), Y(y_low_top), qw, (y_low_top - iy0) * s, fill='#f2efe9', stroke=C['muted'], sw=0.85)
                g.rect(X(qx0), Y(y_cub_sh), qw, sh_t * s, fill='#faf8f3', stroke=C['fg'], sw=0.85)
            g.rect(X(dx1), Y(y_low_top), div_w * s, (y_low_top - iy0) * s, fill='#faf8f3', stroke=C['fg'], sw=0.85)
            is_ph = builtin.get('placeholder', True)
            g.poly([(X(bx0), Y(btop)), (X(bx1), Y(btop)), (X(bx1), Y(btop - cap_h)), (X(cx1), Y(btop - cap_h)),
                    (X(cx1), Y(0)), (X(cx0), Y(0)), (X(cx0), Y(btop - cap_h)), (X(bx0), Y(btop - cap_h))],
                   fill='none', stroke=C['crimson'] if is_ph else C['fg'],
                   sw=1.45 if is_ph else 1.35, dash='7 3.5' if is_ph else None)
        elif builtin.get('style') == 'fireplace_mantel':
            ovh = builtin.get('overhang', 3.125)
            cap_h = builtin.get('cap', 2.25)
            cx0, cx1 = bx0 + ovh, bx1 - ovh
            cw = cx1 - cx0
            # White painted fireplace surround body (58-3/4") + projecting 65" mantel shelf (3-1/8" overhang each side) at 48-1/4" AFF
            g.rect(X(cx0), Y(btop - cap_h), cw * s, (btop - cap_h) * s, fill='#faf8f3', stroke=C['fg'], sw=1.15)
            g.rect(X(bx0), Y(btop), (bx1 - bx0) * s, cap_h * s, fill='#faf8f3', stroke=C['fg'], sw=1.25)
            # Inner surround breast & firebox opening schematic
            fb_w, fb_h = min(30.0, cw * 0.51), min(25.5, (btop - cap_h) * 0.56)
            fb_x0 = (cx0 + cx1 - fb_w) / 2
            g.rect(X(cx0 + 4.5), Y(btop - cap_h - 4.0), (cw - 9.0) * s, (btop - cap_h - 4.0) * s, fill='none', stroke=C['muted'], sw=0.8)
            g.rect(X(fb_x0), Y(fb_h), fb_w * s, fb_h * s, fill='#e6e2da', stroke=C['muted'], sw=1.0)
            g.poly([(X(bx0), Y(btop)), (X(bx1), Y(btop)), (X(bx1), Y(btop - cap_h)), (X(cx1), Y(btop - cap_h)),
                    (X(cx1), Y(0)), (X(cx0), Y(0)), (X(cx0), Y(btop - cap_h)), (X(bx0), Y(btop - cap_h))],
                   fill='none', stroke=C['fg'], sw=1.35)
        else:
            g.rect(X(bx0), Y(btop), (bx1 - bx0) * s, btop * s, fill='#f0ece2', stroke=C['fg'], sw=1.5, dash='8 4')
            g.line(X(bx0), Y(btop - builtin.get('cap', 2.0)), X(bx1), Y(btop - builtin.get('cap', 2.0)), stroke=C['fg'], sw=0.9, dash='8 4')

    # hold / no-screw zones
    for z in wall.get('zones', []):
        g.rect(X(z['x0']), Y(min(z['y1'], ceil)), (z['x1'] - z['x0']) * s, (min(z['y1'], ceil) - z['y0']) * s,
               fill=f'url(#{pid}-hold)', stroke=C['crimson'], sw=0.95, dash='4 2', op=0.45)

    if hold:
        # hatched from the floor to the underside of the high trim; the side edges are break lines, not edges
        g.rect(X(hx0), Y(high_u), (hx1 - hx0) * s, high_u * s, fill=f'url(#{pid}-hold)', op=0.6)
        nz = max(10, int(high_u * s // 16))
        for xx in (hx0, hx1):
            g.poly([(X(xx) + (3.5 if i % 2 else -3.5), Y(high_u) + high_u * s * i / nz) for i in range(nz + 1)],
                   stroke=C['crimson'], sw=1.3, close=False)

    # context bands inside the wall field (e.g. headboard zone, clear gallery)
    for b in wall.get('bands', []):
        if b.get('outline', True):
            g.rect(X(b['x0']), Y(b['y1']), (b['x1'] - b['x0']) * s, (b['y1'] - b['y0']) * s, fill='none',
                   stroke=C['ctx'], sw=0.9, dash='1.5 3')
        rows = b.get('lines') or ([b['label']] if b.get('label') else [])
        y0b = Y((b['y0'] + b['y1']) / 2) + 4 - (len(rows) - 1) * 7
        bx_lbl = X((b['x0'] + b['x1']) / 2 + b.get('label_dx', 0))
        for i, ln in enumerate(rows):
            g.text(bx_lbl, y0b + i * 14, ln, size=11, fill=C['muted'], anchor='middle',
                   italic=True, halo=True)

    # furniture context (dotted)
    for fu in wall.get('furniture', []):
        g.rect(X(fu['x0']), Y(fu['y1']), (fu['x1'] - fu['x0']) * s, (fu['y1'] - fu['y0']) * s, fill='none',
               stroke=C['ctx'], sw=1.1, dash='2 3')

    # new rails
    for r in wall.get('rails', []):
        st = r.get('status', default_status)
        stroke, fill, dash, sw = FRAME_STYLE[st]
        fill = C['railfill'] if st in SOLID else fill
        for a, b in r.get('segments', [(r['x0'], r['x1'])]):
            g.rect(X(a), Y(r['y1']), (b - a) * s, (r['y1'] - r['y0']) * s, fill=fill, stroke=stroke, sw=sw, dash=dash)
        hh = (r['y1'] - r['y0']) * s
        if r.get('end_left') == 'return':
            x = X(r['x0'])
            g.poly([(x, Y(r['y1'])), (x - hh * 0.9, Y(r['y1'])), (x - hh * 0.9, Y(r['y0'])), (x, Y(r['y0']))],
                   fill='#ffffff', stroke=stroke, sw=1.2, dash='2 2')
            g.line(x, Y(r['y1']), x, Y(r['y0']), stroke=stroke, sw=2.2)
        if r.get('end_right') == 'return':
            x = X(r['x1'])
            g.line(x, Y(r['y1']), x, Y(r['y0']), stroke=stroke, sw=2.2)

    # frames: moulding band drawn inside the outside bounds; labels deferred until after the centreline
    deferred = []
    for fm in wall.get('frames', []) + wall.get('diagram_frames', []):
        st = fm.get('status', default_status)
        stroke, fill, dash, sw = FRAME_STYLE[st]
        x, y = X(fm['x0']), Y(fm['y1'])
        w, h = (fm['x1'] - fm['x0']) * s, (fm['y1'] - fm['y0']) * s
        if wall.get('zones'):
            # Keep frame interior 100% opaque wall colour over pocket-cavity hatching so zero pink hatch sits behind labels
            g.rect(x, y, w, h, fill=C['wall'])
        g.path(band_path(x, y, w, h, f * s), fill=fill, rule='evenodd')
        g.rect(x, y, w, h, stroke=stroke, sw=sw, dash=dash)
        g.rect(x + f * s, y + f * s, w - 2 * f * s, h - 2 * f * s, stroke=stroke, sw=0.7, dash='2 2',
               extra=f'data-frame-inner="{esc(fm["id"])}"')
        if fm.get('nested'):
            ins = fm['nested']
            g.rect(x + ins * s, y + ins * s, w - 2 * ins * s, h - 2 * ins * s, stroke=stroke, sw=1.1, dash=dash)
        ldx = fm.get('label_dx', 0) * s
        w_in = w - 2 * f * s
        if fm.get('label_lines'):
            ll = fm['label_lines']
            lead = fm.get('label_lead', 14.2 if len(ll) >= 5 else 15.0)
            cx, cy0 = x + w / 2 + ldx, y + h / 2 + fm.get('label_dy', 0) * s - (len(ll) - 1) * (lead / 2) + 4
            for i, ln in enumerate(ll):
                deferred.append((cx, cy0 + i * lead, ln, 12 if i == 0 else 10.8, C['fg'] if i == 0 else stroke, 700 if i == 0 else None, None))
        elif fm.get('label', True):
            cx, cy = x + w / 2 + ldx, y + h / 2 + fm.get('label_dy', 0) * s
            wd, ht = fm['x1'] - fm['x0'], fm['y1'] - fm['y0']
            size_txt = fm.get('size_label') or f'{inch(wd)} × {inch(ht)}'
            if w_in >= max(56, est_w(size_txt, 11.5) * 0.96 + 6) and h >= 40:
                deferred.append((cx, cy - 2, fm['id'], 12.5, C['fg'], 700, None))
                deferred.append((cx, cy + 13, size_txt, 11.5, stroke, None, None))
            elif wall.get('stack_narrow_labels') and not fm.get('size_label') and w_in >= max(56, est_w(inch(wd), 11.5) * 0.96 + 6) and h >= 58:
                # narrow frame: id, width and height on three lines instead of a rotated label
                deferred.append((cx, cy - 11, fm['id'], 12.5, C['fg'], 700, None))
                deferred.append((cx, cy + 4, inch(wd), 11.5, stroke, None, None))
                deferred.append((cx, cy + 18, f'× {inch(ht)}', 11.5, stroke, None, None))
            elif h >= 86:
                deferred.append((cx + 4.5, cy, f"{fm['id']}  {size_txt}", 11.5, C['fg'], 700, -90))
            elif w >= est_w(fm['id'], 11) + 6:
                deferred.append((cx, cy + 4, fm['id'], 11, C['fg'], 700, None))

    if hold:
        for i, ln in enumerate(hold.get('lines', [])):
            deferred.append((X((hx0 + hx1) / 2), Y(hold.get('label_h', high_u * 0.62)) + i * 17, ln, 12.5 if i == 0 else 11.5,
                             C['crimson'], 700 if i == 0 else None, None))
    builtin_pill = None
    if builtin:
        blines = builtin.get('lines', [])
        if builtin.get('style') in ('dining_hutch', 'fireplace_mantel') and blines:
            bcx = X((builtin['x0'] + builtin['x1']) / 2 + builtin.get('pill_dx', 0))
            pill_aff = builtin.get('pill_top_aff', 41.5 if builtin.get('style') == 'fireplace_mantel' else 37.2)
            by_top = Y(pill_aff)
            bh_px = 14.0 + 12.6 * (len(blines) - 1) + 4.0
            bw_px = max(est_w(ln, _fs(10.8)) for ln in blines) + 16
            builtin_pill = (bcx - bw_px / 2, by_top, bw_px, bh_px)
            for i, ln in enumerate(blines):
                deferred.append((bcx, by_top + 11.2 + i * 12.6, ln,
                                 10.8 if i == 0 else 10.67, C['fg'] if i == 0 else C['crimson'], 700, None))
        else:
            for i, ln in enumerate(blines):
                deferred.append((X((builtin['x0'] + builtin['x1']) / 2), Y(builtin.get('label_h', builtin['top'] * 0.62)) + i * 15, ln,
                                 12.5 if i == 0 else 11, C['fg'], 700 if i == 0 else None, None))
    for ph in placeholders:
        if ph.get('new_high_label'):
            deferred.append((X((ph['x0'] + ph['x1']) / 2), Y(high_u + high_face) - 4, ph['new_high_label'], 10.67, C['primary'], 700, None))
        if ph.get('new_base_label'):
            deferred.append((X((ph['x0'] + ph['x1']) / 2), Y(base_top / 2) + 4, ph['new_base_label'], 10.67, C['primary'], 700, None))
        for i, ln in enumerate(ph.get('lines', [])):
            deferred.append((X((ph['x0'] + ph['x1']) / 2 + ph.get('label_dx', 0)), Y(ph.get('label_h', ph['y1'] * 0.5)) + i * 14, ln, 11 if i == 0 else 10.67,
                             C['crimson'], 700 if i == 0 else None, None))

    # vertical no-nail riser zones (e.g. Dining Subpanel 53"–121-1/2" AFF riser bay crossing DW-U1 top rail)
    for rz in wall.get('riser_zones', []):
        rz_y0, rz_y1 = rz['y0'], min(rz['y1'], ceil)
        g.rect(X(rz['x0']), Y(rz_y1), (rz['x1'] - rz['x0']) * s, (rz_y1 - rz_y0) * s,
               fill=f'url(#{pid}-hold)', stroke=C['crimson'], sw=0.95, dash='4 2', op=0.38)
        for i, ln in enumerate(rz.get('lines', [])):
            deferred.append((X((rz['x0'] + rz['x1']) / 2), Y(rz.get('label_h', (rz_y0 + rz_y1) / 2)) + i * 12.5,
                             ln, 10.67, C['crimson'], 700 if i == 0 else None, None))

    # panels (e.g. the Dining Subpanel cover): provisional outline, hatched when a hold is recorded
    for pn in wall.get('panels', []):
        g.rect(X(pn['x0']), Y(pn['y1']), (pn['x1'] - pn['x0']) * s, (pn['y1'] - pn['y0']) * s,
               fill=f'url(#{pid}-hold)' if pn.get('hold') else '#ffffff', stroke=C['crimson'] if pn.get('hold') else C['fg'],
               sw=1.2, dash='5 3')
        if pn.get('cl') is not None:
            g.line(X(pn['cl']), Y(pn['y1'] + 5), X(pn['cl']), Y(pn['y0'] - 5), stroke=C['crimson'], sw=0.9,
                   dash='8 3 2 3')
        if pn.get('aff') is not None:
            g.line(X(pn['x0'] - 3), Y(pn['aff']), X(pn['x1'] + 3), Y(pn['aff']), stroke=C['crimson'], sw=0.9,
                   dash='8 3 2 3')
        for i, ln in enumerate(pn.get('lines', [])):
            deferred.append((X((pn['x0'] + pn['x1']) / 2), Y(pn['y1']) - 8 - (len(pn['lines']) - 1 - i) * 13, ln,
                             10.5, C['crimson'] if pn.get('hold') else C['fg'], 700 if i == 0 else None, None))

    # devices (all room receptacles are horizontal-only 4-1/2" x 2-3/4" plates [RUL-20261204-10, -12, RUL-20261207-03])
    for d in wall.get('devices', []):
        if d.get('kind') == 'switch_approx':
            # Approximate unmeasured wall switch / device box (e.g. IMG_0787 on LN, DR-02 Hall switch, H-01/H-02 TBD switches)
            sw_w, sw_h = 2.75, 4.5
            cy_aff = d.get('aff', 48.0)
            col = C['crimson'] if d.get('hold') else C['open']
            fill_c = C['crimsonsoft'] if d.get('hold') else C['opensoft']
            g.rect(X(d['x'] - sw_w / 2), Y(cy_aff + sw_h / 2), sw_w * s, sw_h * s, fill=fill_c, stroke=col, sw=1.2, dash='3 2', rx=1.5)
            g.line(X(d['x']), Y(cy_aff + 0.9), X(d['x']), Y(cy_aff - 0.9), stroke=col, sw=1.3)
            side = -1 if d.get('label_left') else 1
            ll = d.get('label_lines') or [d.get('label', 'SW?')]
            ly0 = Y(d.get('label_h', cy_aff)) + 4 - (len(ll) - 1) * 6.5
            tx = (X(d['x']) if d.get('label_center') else (X(d['x'] + side * sw_w / 2) + side * 5)) + d.get('label_dx', 0) * s
            if d.get('label_dx'):
                g.line(X(d['x'] + side * sw_w / 2), Y(cy_aff), tx - side * 2, Y(cy_aff), stroke=col, sw=0.8)
            anc = None if d.get('label_center') else ('end' if side < 0 else 'start')
            for i, ln in enumerate(ll):
                deferred.append((tx, ly0 + i * 13, ln, 10.67, col, 700 if i == 0 else None, anc))
            continue
        if d.get('status') == 'existing':
            zb, zt = d.get('zone', (3.0, 13.0))
            if zt > 20:
                # switch-height open junction/wire box (e.g. Hallway H-03 44"–52" open wire box), not a room receptacle
                zw = d.get('zw', 5.2)
                is_hold = bool(d.get('hold'))
                col = C['crimson'] if is_hold else C['muted']
                fill_c = C['crimsonsoft'] if is_hold else 'none'
                g.rect(X(d['x'] - zw / 2), Y(zt), zw * s, (zt - zb) * s, fill=fill_c, stroke=col, sw=1.3 if is_hold else 1.2, dash='3 2' if is_hold else '1.5 2.5', rx=3)
                side = -1 if d.get('label_left') else 1
                ll = d.get('label_lines') or [d.get('label') or (d.get('id', '') + '?')]
                zmid = d['label_h'] if 'label_h' in d else (zb + zt) / 2
                ly0 = Y(zmid) + 4 - (len(ll) - 1) * 6.5
                for i, ln in enumerate(ll):
                    deferred.append((X(d['x'] + side * zw / 2) + side * 5, ly0 + i * 13, ln, 10.8, col, 700 if i == 0 else None,
                                     'end' if side < 0 else 'start'))
                continue
            # existing room receptacle: horizontal-only 4.5" x 2.75" dashed plate (in 4" gap or in baseboard as photographed)
            pw, ph = 4.5, 2.75
            cy_aff = d.get('aff', 5.5 if d.get('in_baseboard') else 11.5)
            g.rect(X(d['x'] - pw / 2), Y(cy_aff + ph / 2), pw * s, ph * s, fill='#ffffff', stroke=C['muted'], sw=1.15, dash='3 2', rx=1.5)
            g.circle(X(d['x'] - 0.85), Y(cy_aff), 1.05, fill=C['muted'])
            g.circle(X(d['x'] + 0.85), Y(cy_aff), 1.05, fill=C['muted'])
            if d.get('label_in_gap'):
                # Place label centred in the clear 9.5"–13.5" 4" gap above the baseboard with a short leader down to the baseboard opening
                g.line(X(d['x']), Y(cy_aff + ph / 2), X(d['x']), Y(10.1), stroke=C['muted'], sw=0.85)
                deferred.append((X(d['x'] + d.get('label_dx', 0)), Y(11.5) + 3.6, d.get('label') or (d.get('id', '') + '?'), 10.67, C['muted'], 700,
                                 d.get('label_anchor')))
            elif d.get('label_below_floor'):
                # Leader down into clear white margin below floor line 0" so zero text sits on baseboard hatch
                g.line(X(d['x']), Y(cy_aff - ph / 2), X(d['x']), Y(0) + 4, stroke=C['muted'], sw=0.85)
                deferred.append((X(d['x'] + d.get('label_dx', 0)), Y(0) + 14.5, d.get('label') or (d.get('id', '') + '?'), 10.67, C['muted'], 700,
                                 d.get('label_anchor')))
            else:
                side = -1 if d.get('label_left') else 1
                lh = d.get('label_h', cy_aff)
                deferred.append((X(d['x'] + side * pw / 2) + side * 5, Y(lh) + 4, d.get('label') or (d.get('id', '') + '?'), 11, C['muted'], 700,
                                 'end' if side < 0 else 'start'))
            continue
        pw, ph = (4.5, 2.75) if d.get('orient', 'h') == 'h' else (2.75, 4.5)
        x, y = X(d['x'] - pw / 2), Y(d['aff'] + ph / 2)
        st = d.get('status', 'rec')
        ghost = bool(d.get('ghost'))   # an earlier recorded position that conflicts with the current rule
        if ghost:
            g.rect(x, y, pw * s, ph * s, fill='none', stroke=C['crimson'], sw=1, dash='2.5 2')
        elif st == 'unknown':
            g.rect(x, y, pw * s, ph * s, fill='#ffffff', stroke=C['muted'], sw=1, dash='1.5 2.5', rx=1.5)
            if pw > ph:
                g.circle(X(d['x'] - 0.85), Y(d['aff']), 1.0, fill=C['muted'])
                g.circle(X(d['x'] + 0.85), Y(d['aff']), 1.0, fill=C['muted'])
        else:
            g.rect(x, y, pw * s, ph * s, fill='#ffffff', stroke=C['fg'], sw=1.1, dash=None if st == 'rec' else '2.5 2', rx=1.5)
            if pw > ph:
                g.circle(X(d['x'] - 0.85), Y(d['aff']), 1.15, fill=C['fg'])
                g.circle(X(d['x'] + 0.85), Y(d['aff']), 1.15, fill=C['fg'])
            else:
                g.circle(X(d['x']), Y(d['aff']), 1.3, fill=C['fg'])
        lab = d.get('id', '') + ('?' if st == 'unknown' else '')
        lab_col = C['muted'] if st == 'unknown' else C['fg']
        if d.get('label_in_gap'):
            g.line(X(d['x']), Y(d['aff'] + ph / 2), X(d['x']), Y(10.1), stroke=lab_col, sw=0.85)
            txt_gap = f"{lab} · {d['note']}" if d.get('note') else (d.get('label') or lab)
            col_gap = C['open'] if d.get('note_kind') == 'open' else lab_col
            deferred.append((X(d['x'] + d.get('label_dx', 0)), Y(11.5) + 3.6, txt_gap, 10.67, col_gap, 700,
                             d.get('label_anchor')))
            continue
        if d.get('note'):
            col = C['crimson'] if ghost else (C['open'] if d.get('note_kind') == 'open' else C['muted'])
            if d.get('note_side') == 'left':
                deferred.append((X(d['x'] - pw / 2) - 4, Y(d['aff']) + 3.5, d['note'], 9.5, col, None, 'end'))
            else:
                deferred.append((X(d['x'] + pw / 2) + 4, Y(d['aff']) + 3.5, d['note'], 9.5, col, None, 'start'))
        if not d.get('id'):
            continue
        if d.get('label_side') == 'left':
            deferred.append((X(d['x'] - pw / 2) - 5, Y(d['aff']) + 4, lab, 11.5, lab_col, 700, 'end'))
        elif d.get('label_side'):
            deferred.append((X(d['x'] + pw / 2) + 5, Y(d['aff']) + 4, lab, 11.5, lab_col, 700, 'start'))
        else:
            ly = (y - 4) if d.get('label_above', False) else (Y(d['aff'] - ph / 2) + 12.5)
            deferred.append((X(d['x']), ly, lab, 11.5, lab_col, 700, None))

    # centreline
    if has_cl:
        xcl = X(wall['cl'])
        g.line(xcl, Y(ceil) - 30, xcl, Y(0) + 10, stroke=C['crimson'], sw=1.1, dash='10 3 2 3')
        g.text(xcl, Y(ceil) - ((44 if P else 64) if from_cl else 34), wall.get('cl_label', 'CL'), size=11.5,
               fill=C['crimson'], anchor='middle', weight=700)

    # frame edges measured from the centreline (layout is struck from CL)
    if from_cl:
        edges = sorted({round(v, 4) for fm in wall['frames'] for v in (fm['x0'], fm['x1'])})
        g.text(X(-cl_w), Y(ceil) - (44 if P else 42), 'frame edges, inches from CL', size=10, fill=C['crimson'])
        for k, e in enumerate(edges):
            ty = Y(ceil) - (9 if k % 2 == 0 else 23)
            g.line(X(e), Y(ceil), X(e), ty + 3, stroke=C['crimson'], sw=0.7)
            g.text(X(e), ty, fr(abs(e - wall['cl'])), size=10.5, fill=C['crimson'], anchor='middle', weight=700)

    # deliberate openings / patch areas, when one has been chosen for this wall (none is assumed)
    for pt in wall.get('patches', []):
        g.rect(X(pt['x0']), Y(pt['y1']), (pt['x1'] - pt['x0']) * s, (pt['y1'] - pt['y0']) * s, fill=C['opensoft'],
               stroke=C['open'], sw=1.3, dash='4 3')
        if pt.get('label_in_gap'):
            px_mid = X((pt['x0'] + pt['x1']) / 2)
            lx_pt = X(pt.get('label_x', (pt['x0'] + pt['x1']) / 2))
            g.line(px_mid, Y(pt['y1']), px_mid, Y(10.1), stroke=C['open'], sw=0.9)
            deferred.append((lx_pt, Y(11.5) + 3.6, pt.get('label', 'opening / patch'), 10.67, C['open'], 700, None))
        elif pt.get('label_below_floor'):
            px_mid = X((pt['x0'] + pt['x1']) / 2)
            g.line(px_mid, Y(pt['y0']), px_mid, Y(0) + 4, stroke=C['open'], sw=0.9)
            deferred.append((px_mid, Y(0) + 15.0, pt.get('label', 'opening / patch'), 10.67, C['open'], 700, None))
        else:
            deferred.append((X((pt['x0'] + pt['x1']) / 2), Y(pt['y1']) - 5, pt.get('label', 'opening / patch'), 10, C['open'],
                             700, None))

    # outside pocket-zone callout banner above ceiling line, with leaders into each hatched pocket cavity
    if ozc and wall.get('zones'):
        zcx = X(L / 2)
        zbw = est_w(ozc, _fs(10.67)) + 18
        zby = Y(ceil) - 25
        g.rect(zcx - zbw / 2, zby, zbw, 19, fill=C['crimsonsoft'], stroke=C['crimson'], sw=1.1, rx=3)
        g.text(zcx, zby + 13.3, ozc, size=10.67, fill=C['crimson'], anchor='middle', weight=700)
        fxs = [(fm['x0'], fm['x1']) for fm in wall.get('frames', [])]
        for zi, z in enumerate(wall['zones']):
            # Drop vertical leader into the open hatched strip between frame edge and casing (avoiding frames & labels)
            cand_x = (z['x0'] + z['x1']) / 2
            for fx0_f, fx1_f in fxs:
                if z['x0'] < fx1_f < z['x1'] and (z['x1'] - fx1_f) >= 3.0:
                    cand_x = (fx1_f + z['x1']) / 2
                    break
                if z['x0'] < fx0_f < z['x1'] and (fx0_f - z['x0']) >= 3.0:
                    cand_x = (z['x0'] + fx0_f) / 2
                    break
            tx_z = X(cand_x)
            ty_z = Y(min(z['y1'], ceil) - 3.0)
            sx_z = (zcx - zbw / 2 + 12) if tx_z < zcx else (zcx + zbw / 2 - 12)
            g.poly([(sx_z, zby + 19), (tx_z, zby + 19), (tx_z, ty_z)], stroke=C['crimson'], sw=1.1, close=False)
            g.poly([(tx_z, ty_z + 4), (tx_z - 3.2, ty_z - 2.5), (tx_z + 3.2, ty_z - 2.5)], fill=C['crimson'])

    # labels that must stay readable over layout lines
    if builtin_pill:
        bxp, byp, bwp, bhp = builtin_pill
        g.rect(bxp, byp, bwp, bhp, fill='#ffffff', stroke=C['crimson'], sw=0.85, dash='3 2', rx=3, op=0.98)
    for cb in wall.get('callout_boxes', []):
        cb_lines = cb['lines']
        cb_cx = X(cb['x'])
        cb_top = Y(cb['top_aff'])
        cb_col = C.get(cb.get('kind', 'open'), C['open'])
        cb_bg = {'crimson': '#fff6f5', 'open': '#fffaf0', 'primary': '#f4f9fb'}.get(cb.get('kind', 'open'), '#ffffff')
        cb_w = max(est_w(ln, _fs(10.67)) for ln in cb_lines) + 14
        cb_h = 13.0 * len(cb_lines) + 5.0
        g.rect(cb_cx - cb_w / 2, cb_top, cb_w, cb_h, fill=cb_bg, stroke=cb_col, sw=1.0, dash=cb.get('dash', '4 2'), rx=3, op=0.98)
        for i, ln in enumerate(cb_lines):
            deferred.append((cb_cx, cb_top + 11.0 + i * 12.6, ln, 10.67, cb_col if i == 0 else C['fg'], 700 if i == 0 else None, None))
    for (tx, ty, txt, size, col, weight, rot) in deferred:
        if rot in ('start', 'end'):
            g.text(tx, ty, txt, size=size, fill=col, weight=weight, anchor=rot, halo=True)
        else:
            g.text(tx, ty, txt, size=size, fill=col, anchor='middle', weight=weight, rot=rot, halo=True)
    for fu in wall.get('furniture', []):
        for i, ln in enumerate(fu.get('lines', [])):
            g.text(X(fu.get('label_x', (fu['x0'] + fu['x1']) / 2)), Y(fu.get('label_h', fu['y0'] + 5.2)) + i * 13.5, ln, size=10.5,
                   fill=C['muted'], anchor='middle', italic=True, halo=True)
    for z in wall.get('zones', []):
        for i, ln in enumerate(z.get('lines', [])):
            g.text(X(z.get('label_x', (z['x0'] + z['x1']) / 2)), Y(z.get('label_h', (z['y0'] + z['y1']) / 2)) + i * 14,
                   ln, size=11, fill=C['crimson'], anchor='middle', weight=700, halo=True)
    for nt in wall.get('notes_on_wall', []):
        for i, ln in enumerate(nt['lines']):
            g.text(X(nt['x']), Y(nt['h']) + i * 14, ln, size=nt.get('size', 11), fill=nt.get('fill', C['fg']),
                   anchor=nt.get('anchor', 'middle'), weight=700 if (i == 0 and nt.get('bold', True)) else None,
                   italic=nt.get('italic', False), halo=True)
    for tg in wall.get('tags', []):
        tw = g.tag(X(tg['x']), Y(tg['h']), tg['word'], kind=tg['kind'], size=10, anchor=tg.get('anchor', 'start'))
        if tg.get('text'):
            tx = X(tg['x']) + (tw + 6 if tg.get('anchor', 'start') == 'start' else -tw - 6)
            g.text(tx, Y(tg['h']), tg['text'], size=10.5, anchor=tg.get('anchor', 'start'), halo=True)

    # edge badges
    by = Y(ceil) + (16 if not wall.get('crown') else 16 + 3 * s)
    g.text(X(-cl_w) + 6, by, f"← {wall['left_dir']}", size=12, weight=700, fill=C['primary'], halo=True)
    g.text(X(L + cr_w) - 6, by, f"{wall['right_dir']} →", size=12, weight=700, fill=C['primary'], anchor='end', halo=True)

    # retained labels on the wall
    lab_x = X(L + cr_w) - 8
    if not cropped:
        hi_txt = wall.get('high_label', 'RETAINED high trim · underside 104" · face not recorded')
        g.text(lab_x, Y(high_u + high_face) - 5, hi_txt, size=10.5, fill=C['muted'], anchor='end', halo=True)
    if solid:
        base_clear = list(solid)
        for d in wall.get('devices', []):
            if d.get('kind') == 'switch_approx':
                continue
            if d.get('in_baseboard') or d.get('aff', 99) < base_top:
                da, db = d['x'] - 3.5, d['x'] + 3.5
                nxt = []
                for sa, sb in base_clear:
                    if db <= sa or da >= sb:
                        nxt.append((sa, sb))
                    else:
                        if da > sa:
                            nxt.append((sa, da))
                        if db < sb:
                            nxt.append((db, sb))
                base_clear = nxt
        a, b = max(base_clear or solid, key=lambda ab: ab[1] - ab[0])
        room = (b - a) * s - 10
        for cand in (wall.get('base_label', 'RETAINED baseboard · top 9-1/2"'), 'RETAINED base 9-1/2"', 'RETAINED'):
            if not cand:
                break
            if est_w(cand, _fs(10.5)) <= room:
                g.text(X(b) - 6, Y(base_top / 2) + 4, cand, size=10.5, fill=C['fg'], anchor='end', halo=True)
                break
    for r in wall.get('rails', []):
        if r.get('label'):
            g.text(X(r.get('label_x', r['x1'])) - 8, Y(r['y1']) - 4.5, r['label'], size=10.5,
                   fill=FRAME_STYLE[r.get('status', default_status)][0], anchor='end', weight=700, halo=True)

    # right ladder: AFF heights, then each piece
    xr = X(L + cr_w)
    g.text(xr + 13, Y(ceil) - 8, 'AFF', size=10.5, fill=C['muted'], weight=700)
    notes = wall.get('ladder_notes', {})
    hs = [h for h in wall.get('ladder', []) if h <= ceil]
    lys = spread([Y(h) for h in hs], 12.5)
    for h, yy in zip(hs, lys):
        g.line(xr, Y(h), xr + 5, Y(h), stroke=C['fg'], sw=0.9)
        g.line(xr + 5, Y(h), xr + 10, yy, stroke=C['fg'], sw=0.9)
        lbl = (inch(h) if h else '0"')
        key = str(int(h)) if float(h).is_integer() else str(h)
        lbl = wall.get('ladder_labels', {}).get(key, lbl)
        g.text(xr + 13, yy + 4, lbl, size=11, fill=C['crimson'] if key in wall.get('ladder_labels', {}) else C['fg'],
               weight=700 if key in wall.get('ladder_labels', {}) else None)
        key = str(int(h)) if float(h).is_integer() else str(h)
        if key in notes:
            g.text(xr + 13 + est_w(lbl, 11) + 8, yy + 4, notes[key], size=10, fill=C['muted'])
    g.line(xr, Y(ceil), xr + 9, Y(ceil), stroke=C['muted'], sw=0.9)
    if cropped:
        g.text(xr + 13, Y(ceil) + 4, f'cut at {fr(ceil)}" (wall continues)', size=10, fill=C['muted'])
    else:
        g.text(xr + 13, Y(ceil) + 4, wall.get('ceiling_label') or f'≈{fr(ceil, approx=False)}" ceiling (model)', size=10, fill=C['muted'])
        if wall.get('ceiling_note'):
            g.text(xr + 13, Y(ceil) + 17, wall['ceiling_note'], size=10, fill=C['open'], weight=700)
    pcs = [h for h in wall.get('pieces', []) if h <= ceil]
    xv = xr + 104 + pad
    if pcs:
        g.text(xv - 4, Y(ceil) - 8, 'each piece', size=10.5, fill=C['muted'], weight=700)
    for a, b in zip(pcs, pcs[1:]):
        vdim(g, xv, Y(a), Y(b), inch(b - a), size=11 if (b - a) * s >= 14 else 10, weight=700)
    for vd in wall.get('vdims', []):
        vdim(g, xv, Y(vd['y0']), Y(vd['y1']), vd['label'], size=11, color=C['crimson'], weight=700)

    # bottom: chain, running stations, overall
    y1 = Y(0) + 38
    edges = wall.get('chain_edges')
    if dim_rows:
        # rows of named dimensions, used where a size is a blank to be filled in
        for ri, row in enumerate(dim_rows):
            for sg in row:
                hdim(g, X(sg['x0']), X(sg['x1']), y1 + ri * 34, sg.get('label'), size=sg.get('size', 11), color=C[sg.get('color', 'crimson')],
                     dash=sg.get('dash'), weight=700 if sg.get('bold', True) else None, raise_by=sg.get('raise_by', 0))
    elif hold:
        # no chain and no stations: the three lengths that must be measured, each between two named points
        for a, b, lbl in ((0, hx0, hold['left_measure']), (hx0, hx1, hold['width_measure']), (hx1, L, hold['right_measure'])):
            hdim(g, X(a), X(b), y1, lbl, size=11, color=C['crimson'], dash='6 3', weight=700)
    elif edges:
        for a, b in zip(edges, edges[1:]):
            lbl = inch(b - a)
            seg = (b - a) * s
            narrow = est_w(lbl, 10.5) > seg - 8
            hdim(g, X(a), X(b), y1, lbl, size=10.5 if narrow else 11.5, raise_by=12 if narrow else 0)
        g.text(xr + 34, y1 + 27, '← stations from 0', size=10, fill=C['muted'])
        for i, e in enumerate(edges):
            g.text(X(e), y1 + (21 if i % 2 == 0 else 33), fr(e), size=10, fill=C['muted'], anchor='middle')
    y3 = y1 + 56
    measured = wall.get('length_class') in ('model', 'recorded', 'derived')
    if dim_rows:
        y3 = y1 + (len(dim_rows) - 1) * 34
    elif est_w(len_lbl, 11.5) > (fx1 - fx0) * s - 10:
        # the label is wider than the wall: dimension line alone, label on its own line below
        hdim(g, X(fx0), X(fx1), y3, None, dash=None if measured else '8 4')
        y3 += 17
        g.text(X(fx0), y3, len_lbl, size=11.5, weight=700)
    else:
        hdim(g, X(fx0), X(fx1), y3, len_lbl, size=11.5, weight=700, dash=None if measured else '8 4')
    g.poly([(X(0), y3 + 9), (X(0) + 9, y3 + 15), (X(0), y3 + 21)], fill=C['fg'])
    g.text(X(0) + 13, y3 + 20, (wall.get('station0_print') if P else None) or wall.get('station0', '0'), size=11, weight=700)
    el, er = wall.get('end_left') or {}, wall.get('end_right') or {}
    if P:
        # the sheet prints the end conditions; the drawing carries a graphic scale instead
        el, er = {}, {}
    stack_ends = est_w(el.get('label', ''), 10.5) + est_w(er.get('label', ''), 10.5) + 24 > Wpx
    if el.get('label'):
        g.text(X(-cl_w), y3 + 38, ('left end: ' if stack_ends else '') + el['label'], size=10.5, fill=C['muted'])
    if er.get('label'):
        if stack_ends:
            g.text(X(-cl_w), y3 + 52, 'right end: ' + er['label'], size=10.5, fill=C['muted'])
        else:
            g.text(X(L + cr_w), y3 + 38, er['label'], size=10.5, fill=C['muted'], anchor='end')
    # corner marks at wall ends
    for key, xx in (('end_left', 0), ('end_right', L)):
        e = wall.get(key)
        if e and e.get('kind') == 'inside-corner':
            g.rect(X(xx) - (5 if xx == 0 else 0), Y(ceil), 5, Hpx, fill=f'url(#{pid}-cut)', stroke=C['fg'], sw=0.8)
        if e and e.get('kind') == 'outside-corner':
            g.line(X(xx), Y(ceil), X(xx), Y(0), stroke=C['fg'], sw=2.6)
    if cropped:
        # break line: the wall continues above
        zz = []
        n = max(8, int(Wpx // 26))
        for i in range(n + 1):
            zz.append((X(-cl_w) + Wpx * i / n, Y(ceil) + (3 if i % 2 else -3)))
        g.poly(zz, stroke=C['fg'], sw=1.1, close=False)
    return g.render(min_width=opts.get('min_width', min(820, round(vbw * 0.92))), max_scale=opts.get('max_scale', 1.3))


# ---------------------------------------------------------------------------
# key plan from the preserved Magicplan vector (model geometry)
# ---------------------------------------------------------------------------
def plan(unit, fid, bbox, px_per_m, face_styles, title, room_fill=None, labels=None, extras=None, notes=None,
         compass_at=None, min_width=None, pad=(26, 46, 26, 14)):
    """North-up key plan. bbox = (xmin, ymin, xmax, ymax) in metres (plan-global)."""
    x0, y0, x1, y1 = bbox
    pl, pt, pr, pb = pad
    notes = notes or []
    w = (x1 - x0) * px_per_m + pl + pr
    plan_h = (y1 - y0) * px_per_m
    h = pt + plan_h + 34 + 14 * len(notes) + pb
    g = Svg(w, h, fid, title, 'North is up. Drawn to scale from the floor-plan scan model (model geometry).')
    PX = lambda x: pl + (x - x0) * px_per_m
    PY = lambda y: pt + (y - y0) * px_per_m
    clip = f'{fid}-clip'
    g.add(f'<clipPath id="{clip}"><rect x="{pl}" y="{pt}" width="{(x1 - x0) * px_per_m:.1f}" '
          f'height="{plan_h:.1f}"/></clipPath><g clip-path="url(#{clip})">')
    pts = lambda poly: [(PX(a), PY(b)) for a, b in poly]
    g.poly(pts(unit['floor_union']), fill='#f1f2ef', stroke='none')
    for key, col in (room_fill or {}).items():
        g.poly(pts(unit['rooms'][key]['poly']), fill=col, stroke='none')
    for wm in unit['wall_masses']:
        g.poly(pts(wm), fill='#4a5256', stroke='#4a5256', sw=0.6)
    for ex in (extras or []):
        ex(g, PX, PY, px_per_m)
    g.add('</g>')
    # trim faces
    for code, st in face_styles.items():
        fc = unit['faces'][code]
        (ax, ay), (bx, by) = fc['from'], fc['to']
        dx, dy = bx - ax, by - ay
        ln = (dx * dx + dy * dy) ** 0.5
        nx, ny = dy / ln, -dx / ln   # points out of the room (station 0 is on the viewer's left)
        off = st.get('off', 0.075)
        ox, oy = -nx * off, -ny * off
        for u, v in (st.get('segments') or [(0.0, 1.0)]):
            g.line(PX(ax + dx * u + ox), PY(ay + dy * u + oy), PX(ax + dx * v + ox), PY(ay + dy * v + oy),
                   stroke=st['color'], sw=st.get('sw', 5), dash=st.get('dash'), cap='butt')
        g.circle(PX(ax + ox), PY(ay + oy), 3.6, fill='#ffffff', stroke=st['color'], sw=1.8)
        lx, ly = st.get('label_at', (ax + dx / 2 - nx * 0.42, ay + dy / 2 - ny * 0.42))
        g.text(PX(lx), PY(ly) + 4.5, st.get('label', code), size=st.get('size', 13), weight=700, fill=st['color'],
               anchor=st.get('anchor', 'middle'), halo=True, rot=st.get('rot'))
    for lb in (labels or []):
        g.text(PX(lb['at'][0]), PY(lb['at'][1]), lb['text'], size=lb.get('size', 12), fill=lb.get('fill', C['fg']),
               anchor=lb.get('anchor', 'middle'), weight=lb.get('weight'), italic=lb.get('italic', False),
               halo=lb.get('halo', True), rot=lb.get('rot'))
    # compass
    cx, cy = compass_at or (w - 34, 34)
    g.circle(cx, cy, 15, fill='#ffffff', stroke=C['primary'], sw=1.2)
    g.poly([(cx, cy - 12), (cx - 4.5, cy + 3), (cx, cy - 1), (cx + 4.5, cy + 3)], fill=C['primary'])
    g.text(cx, cy - 19, 'N', size=12.5, weight=700, fill=C['primary'], anchor='middle')
    # scale bar: 5 ft
    sb = 5 * 12 / unit['m_to_in'] * px_per_m
    sx, sy = pl, pt + plan_h + 20
    g.line(sx, sy, sx + sb, sy, stroke=C['fg'], sw=1.4)
    for k in (0, 1):
        g.line(sx + sb * k, sy - 4, sx + sb * k, sy + 4, stroke=C['fg'], sw=1.2)
    g.text(sx + sb + 6, sy + 4, '5 ft · model scale', size=10.5, fill=C['muted'])
    for i, nt in enumerate(notes):
        g.text(pl, sy + 22 + i * 14, nt, size=10.5, fill=C['muted'])
    return g.render(min_width=min_width)


# ---------------------------------------------------------------------------
# datum ladder (height stacks side by side)
# ---------------------------------------------------------------------------
def ladder(columns, fid, title, top=108, scale=4.1, guides=None, col_w=138, gap=64, notes=None, min_width=None):
    """columns: [{title, sub, status, bands:[{y0,y1,kind,label,status}], marks:[h,...]}]"""
    notes = notes or []
    ML, MT, MB = 76, 66, 22 + 14 * len(notes)
    n = len(columns)
    w = ML + n * col_w + (n - 1) * gap + 70
    h = MT + top * scale + MB
    g = Svg(w, h, fid, title)
    Y = lambda v: MT + (top - v) * scale
    for gv in (guides or []):
        # Draw guide across left stub and across each column, pausing across each column's mark-label gutter [x+col_w+1, x+col_w+54]
        g.line(ML - 44, Y(gv['h']), ML + col_w, Y(gv['h']), stroke=gv.get('color', C['border']), sw=gv.get('sw', 1),
               dash=gv.get('dash', '3 3'))
        for ci in range(1, n):
            gx0 = ML + (ci - 1) * (col_w + gap) + col_w + min(54, gap - 4)
            gx1 = ML + ci * (col_w + gap) + col_w
            g.line(gx0, Y(gv['h']), gx1, Y(gv['h']), stroke=gv.get('color', C['border']), sw=gv.get('sw', 1),
                   dash=gv.get('dash', '3 3'))
    gys = spread([Y(gv['h']) for gv in (guides or [])], 12.5)
    for gv, yy in zip(guides or [], gys):
        g.text(ML - 48, yy + 4, fr(gv['h']) + '"', size=11, fill=gv.get('color', C['muted']), anchor='end',
               weight=700 if gv.get('bold') else None)
    for i, col in enumerate(columns):
        x = ML + i * (col_w + gap)
        g.text(x + col_w / 2, 18, col['title'], size=13.5, weight=700, anchor='middle')
        if col.get('sub'):
            g.text(x + col_w / 2, 34, col['sub'], size=10.5, fill=C['muted'], anchor='middle')
        if col.get('status'):
            g.tag(x + col_w / 2, 54, col['status'][1], kind=col['status'][0], size=10, anchor='middle')
        g.rect(x, Y(top), col_w, top * scale, fill=C['wall'], stroke=C['fg'], sw=1.1)
        for b in col['bands']:
            y, hh = Y(b['y1']), (b['y1'] - b['y0']) * scale
            k = b['kind']
            st = FRAME_STYLE[b.get('status', 'locked')]
            if k == 'ret':
                g.rect(x, y, col_w, hh, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
            elif k == 'rail':
                g.rect(x, y, col_w, hh, fill=C['railfill'] if b.get('status', 'locked') in SOLID else st[1],
                       stroke=st[0], sw=st[3], dash=st[2])
            elif k == 'frame':
                fx, fw = x + 14, col_w - 28
                g.path(band_path(fx, y, fw, hh, 1.25 * scale), fill=st[1], rule='evenodd')
                g.rect(fx, y, fw, hh, stroke=st[0], sw=st[3], dash=st[2])
            if b.get('label'):
                g.text(x + col_w / 2, y + hh / 2 + 4, b['label'], size=b.get('size', 10.5), anchor='middle',
                       fill=b.get('fill', C['fg']), weight=b.get('weight'), halo=True)
        ms = col.get('marks', [])
        mys = spread([Y(m) for m in ms], 13.5)
        for m, yy in zip(ms, mys):
            g.line(x + col_w, Y(m), x + col_w + 4, Y(m), stroke=C['fg'], sw=0.9)
            g.line(x + col_w + 4, Y(m), x + col_w + 8, yy, stroke=C['fg'], sw=0.9)
            g.text(x + col_w + 10, yy + 4, fr(m), size=10.5, halo=True)
    for i, nt in enumerate(notes):
        g.text(ML - 44, h - 10 - (len(notes) - 1 - i) * 14, nt, size=10.5, fill=C['muted'])
    return g.render(min_width=min_width)
