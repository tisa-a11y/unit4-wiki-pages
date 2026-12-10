#!/usr/bin/env python3
"""Whole-unit electrical R13 (rooms outside the kitchen): writes the Guided Plan and the Builder Plan.

Edit the facts and words in this file, then run from the repo root:
    python3 plans/whole-unit-electrical/src/build_r13.py
    (then rebuild each PDF with plain Chrome; see ../SAVE-POINT.md)

Writes plans/whole-unit-electrical/diy-en.html (Guided Plan) and builder-en.html (Builder Plan).
Both are static, self-contained HTML (inline CSS and SVG, no script). The CSS lives beside this file
(guided.css, builder.css), taken from the Kitchen Electrical R14.1 editions so the two plans look alike.
Facts come from the electrical SPEC (schedule 8 and 11 to 14, Stage 2 runs, attic boxes, the ten room
outlets) and CURRENT-DECISIONS; modeled X/Y positions come from the room survey and are not measurements.
Python 3.9+ standard library only.
"""
from __future__ import annotations

import html
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent
REV = "R13"
ISSUE = "Issued for review · 9 Dec 2026"
ADDRESS = "1231 11th Avenue · Unit 4"

TEAL = "#0c6862"
LATER = "#8a5a1c"
GREY = "#9fb3ae"
INK = "#173b36"
CEIL = 121.5  # ceiling height above the finished floor, inches


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def fr(x: float, den: int = 16) -> str:
    """Inches as a tape reads them: 14 1/16, 4 3/4, 13."""
    f = Fraction(x).limit_denominator(den)
    whole = int(f)
    rest = f - whole
    if rest == 0:
        return f"{whole}"
    if whole == 0:
        return f"{rest.numerator}/{rest.denominator}"
    return f"{whole} {rest.numerator}/{rest.denominator}"


def inch(x: float) -> str:
    return fr(x) + "″"


# ---------------------------------------------------------------------------------------------
# Facts. Plan coordinates in inches, north up: x grows east, y grows south (room survey model).
# ---------------------------------------------------------------------------------------------
ROOMS = {
    "kitchen": ("Kitchen", [(31.5, 108), (147, 108), (147, 234), (0, 234), (0, 174), (31.5, 174)], (74, 180)),
    "landing": ("Stair landing", [(72, 38), (147, 38), (147, 108), (72, 108)], (110, 52)),
    "bath": ("Bathroom", [(207, 0), (279.125, 0), (279.125, 88), (207, 88)], (239, 72)),
    "laundry": ("Laundry", [(279.125, 5.4), (315.4, 5.4), (315.4, 88), (279.125, 88)], (297, 34)),
    "bedroom": ("Bedroom", [(315.4, 0), (437.525, 0), (474, 34), (474, 96), (437.525, 136), (352, 136), (352, 88), (315.4, 88)], (434, 108)),
    "closet": ("Closet", [(315.4, 0), (338.025, 0), (338.025, 82.3125), (315.4, 82.3125)], (326.7, 40)),
    "hall": ("Hallway", [(147, 58), (207, 58), (207, 88), (352.4, 88), (352.4, 142), (147, 142)], (178, 132)),
    "dining": ("Dining room", [(147, 142), (293.7, 142), (293.7, 297.75), (147, 297.75)], (220, 252)),
    "living": ("Living room", [(293.7, 142), (473.4, 142), (508, 178), (508, 258), (473.4, 297.75), (293.7, 297.75)], (400, 252)),
}
PANEL = (147.0, 213.75)
LIGHT_BOX = (152.0, 200.0)
CONDUIT_A_BOX = (152.0, 226.0)
HATCH = (112.0, 74.0)
WALKWAY = [(112, 74), (174, 74), (174, 228.5)]
SPINE = [(160, 142), (293.7, 142)]

# Attic ceiling boxes: modeled spots; each is set on site along the spine.
BOXES = {
    "JB-COMMON": dict(xy=(285.0, 142.0), size="4-11/16″ square, 2-1/8″ deep", vol=42.0, fill=32.625, circuits="11 and 12",
                       cables="six 12/2: 11 Bedroom, 11 Living, 12 Dining, 12 Hall; later one 11 and one 12 to JB-CONDUIT-A"),
    "JB-BATH": dict(xy=(262.0, 30.0), size="4-11/16″ square, 2-1/8″ deep", vol=42.0, fill=22.5, circuits="13",
                     cables="four 12/2: the vanity outlet, the toilet outlet, the switch box; later one to JB-CONDUIT-A"),
    "JB-LAUNDRY": dict(xy=(297.0, 70.0), size="4″ square, 2-1/8″ deep, owner’s stock", vol=30.25, fill=13.5, circuits="14",
                        cables="two 12/2: the WashTower outlet; later one to JB-CONDUIT-A"),
}

# Room outlets. (id, circuit, room, wall words, x, y, label dx, dy, anchor)
OUTLETS = [
    ("B3", 11, "bedroom", "Bedroom south wall", 395.0, 136.0),
    ("B1", 11, "bedroom", "Bedroom north wall", 352.1, 0.0),
    ("B2", 11, "bedroom", "Bedroom north wall", 423.5, 0.0),
    ("LN-1", 11, "living", "Living room north wall", 421.0, 142.0),
    ("LS-W", 11, "living", "Living room south wall, west of the fireplace", 344.0, 297.75),
    ("LS-E", 11, "living", "Living room south wall, east of the fireplace", 453.0, 297.75),
    ("O-1", 12, "dining", "Dining room north wall", 220.35, 142.0),
    ("O-2", 12, "dining", "Dining room south wall, west of the hutch", 172.0, 297.75),
    ("O-3", 12, "dining", "Dining room south wall, east of the hutch", 270.0, 297.75),
    ("H1", 12, "hall", "Hallway wall facing the bathroom door", 244.0, 142.0),
]
OUT = {o[0]: o for o in OUTLETS}
LEGS = {
    11: [("11 Bedroom", ["B3", "B1", "B2"]), ("11 Living", ["LN-1", "LS-W", "LS-E"])],
    12: [("12 Dining", ["O-1", "O-2", "O-3"]), ("12 Hall", ["H1"])],
}

# Bathroom devices (circuit 13). West wall from the SW door casing (N); east wall & ceiling from the north tub back wall (S); south wall from SE/SW.
BATH = [
    ("V1", "Vanity outlet (GFCI)", "West wall", 207.0, 56.0, 48.0, "24 1/2″ north of the SW door casing"),
    ("B20-L", "Sconce, tub side", "West wall", 207.0, 42.5, 65.0, "38″ north of the SW door casing"),
    ("B20-R", "Sconce, door side", "West wall", 207.0, 73.0, 65.0, "7 1/2″ north of the SW door casing"),
    ("T1", "Toilet outlet (GFCI)", "East wall", 279.125, 73.4375, 13.0, "73 7/16″ south of the tub back wall"),
    ("BSW", "Two-gang switch box", "South wall, east of the door", 262.8125, 82.125, 48.0, "16 5/16″ west of SE (55 13/16″ east of SW)"),
    ("BLT", "Ceiling light", "Ceiling", 243.0625, 45.0, CEIL, "36 1/16″ east of the west wall, 45″ south of the tub back wall"),
    ("BFAN", "Exhaust fan", "Ceiling", 219.5, 15.0, CEIL, "12 1/2″ east of the west wall, 15″ south of the tub back wall"),
]
WORD = {"BSW": " switches", "BLT": " light", "BFAN": " fan"}
LAUN = (315.4, 16.0)  # the WashTower outlet: east wall, back (north) end of the closet, 18″ up

# Room lights (circuit 8): existing light and switch spots, each re-fed.
LIGHTS = [
    ("Dining", (220.0, 220.0), [(200.0, 142.0)]),
    ("Living", (396.0, 220.0), [(327.0, 142.0)]),
    ("Bedroom", (396.0, 68.0), [(360.0, 136.0)]),
    ("Hallway", (205.0, 115.0), [(152.0, 96.0), (348.0, 120.0)]),
]
LIGHTS_2 = (315.0, 115.0)  # the second hallway light
HALL_S1, HALL_S2, HALL_L1 = (152.0, 96.0), (348.0, 120.0), (205.0, 115.0)

# Circuit 13 now: the itemized runs of Bathroom electrical R6 (BE-01 to BE-04), one value for both plans.
BATH_RUNS = [("JB-BATH to V1", 18), ("V1 to the fan", 14), ("T1 up to JB-BATH", 22), ("JB-BATH to BSW", 16),
             ("BSW to the ceiling light", 16), ("BSW to B20-R, then B20-L", 26)]
L13 = sum(n for _, n in BATH_RUNS)  # 112 ft


def manhattan(a, b) -> float:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def feet(inches: float) -> int:
    return int(math.ceil(inches * 1.1 / 12.0))


def drop(h: float) -> float:
    """Cable from a wall box up through the top plate into the attic."""
    return CEIL - h + 8


def light_runs():
    """Plan lengths in feet for breaker 8: per room, the feed (light box above the panel to the first switch)
    and the room cable (switch box up to the light); hallway option A adds 14/3 between the two switches."""
    out = {}
    for name, lxy, sws in LIGHTS:
        feed = feet(manhattan(LIGHT_BOX, sws[0]) + drop(48) + 18)
        if name != "Hallway":
            room = feet(drop(48) + manhattan(sws[0], lxy) + 12)
            out[name] = dict(feed=feed, room=room, w143=0)
        else:
            s2_l2 = feet(drop(48) + manhattan(HALL_S2, LIGHTS_2) + 12)
            l2_l1 = feet(manhattan(LIGHTS_2, HALL_L1) + 24)
            s1_l1 = feet(drop(48) + manhattan(HALL_S1, HALL_L1) + 12)
            w143 = feet(drop(48) + manhattan(HALL_S1, HALL_S2) + drop(48))
            out[name] = dict(feed=feed, room=s2_l2 + l2_l1, w143=w143, roomB=s1_l1 + l2_l1)
    return out


def leg_lengths(box_xy, ids, h=11.5):
    """Hop lengths in feet along a daisy chain that goes up and over through the attic."""
    out = []
    prev, prev_h = box_xy, None
    for i in ids:
        xy = OUT[i][4:6]
        run = manhattan(prev, xy) + drop(h) + (18 if prev_h is None else drop(prev_h))
        out.append(feet(run))
        prev, prev_h = xy, h
    return out


# ---------------------------------------------------------------------------------------------
# Drawing helpers (programmatic, equal X/Y scale)
# ---------------------------------------------------------------------------------------------
class View:
    def __init__(self, x0, y0, x1, y1, W=360, pad=14, top=0):
        self.x0, self.y0, self.x1, self.y1, self.W, self.pad, self.top = x0, y0, x1, y1, W, pad, top
        self.s = (W - 2 * pad) / (x1 - x0)
        self.H = (y1 - y0) * self.s + 2 * pad + top

    def X(self, x):
        return round(self.pad + (x - self.x0) * self.s, 2)

    def Y(self, y):
        return round(self.top + self.pad + (y - self.y0) * self.s, 2)

    def pts(self, poly):
        return " ".join(f"{self.X(x)},{self.Y(y)}" for x, y in poly)


def svg_open(W, H, label):
    return (f'<svg role="img" aria-label="{esc(label)}" viewBox="0 0 {W:g} {round(H, 1):g}" '
            f'xmlns="http://www.w3.org/2000/svg"><title>{esc(label)}</title>')


def t(x, y, s, cls="lab", anchor="middle", extra=""):
    return f'<text class="{cls}" x="{round(x, 1)}" y="{round(y, 1)}" text-anchor="{anchor}"{extra}>{esc(s)}</text>'


def north(v, x=None, y=None, fs=None):
    x = v.W - 22 if x is None else x
    y = 8 if y is None else y
    st = f' style="font-size:{fs}px"' if fs else ""
    return (f'<path d="M{x} {y + 20} L{x + 6} {y + 4} L{x + 12} {y + 20} Z" fill="{INK}"/>'
            + t(x + 6, y + 34 + (fs - 14 if fs else 0), "N", "lab-b", extra=st))


def plan(v: View, *, focus=(), label_rooms=(), outlets=(), out_labels=True, legs=(), boxes=(), later=(),
         lights=False, light_runs=False, panel=True, attic=False, guard=False, fs=None, label="", room_fs=None,
         kitchen_note=True, ids_offset=None, bath=False, laundry=False):
    """A plan view of the unit (north up) cropped to v, with the asked-for layers."""
    fs = fs or (14 if v.W <= 400 else 12)
    rfs = room_fs or fs
    ids_offset = ids_offset or {}
    o = [svg_open(v.W, v.H, label)]
    o.append(f'<defs><clipPath id="cp{id(v)}"><rect x="0" y="0" width="{v.W}" height="{round(v.H, 1)}"/></clipPath>'
             f'<pattern id="kh{id(v)}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<rect width="7" height="7" fill="#eef1ee"/><line x1="0" y1="0" x2="0" y2="7" stroke="#d3dcd8" stroke-width="3"/></pattern></defs>')
    o.append(f'<g clip-path="url(#cp{id(v)})">')
    for key, (name, poly, anc) in ROOMS.items():
        if key in ("kitchen", "landing"):
            fill, stroke, sw = f"url(#kh{id(v)})", GREY, 1.2
        elif key in focus or not focus:
            fill, stroke, sw = "#fffefa", "#1d4945", 2.0
        else:
            fill, stroke, sw = "#f1f4f1", GREY, 1.2
        o.append(f'<polygon points="{v.pts(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    for key in label_rooms:
        name, poly, anc = ROOMS[key]
        if key == "laundry":
            X, Y = v.X(anc[0]) + 4, v.Y(anc[1])
            o.append(t(X, Y, name, "ctx", extra=f' style="font-size:{rfs}px" transform="rotate(-90 {X} {Y})"'))
        else:
            ax, rf = (anc[0] + 4, rfs - 1.5) if key == "bath" and rfs >= 18 else (anc[0], rfs)
            o.append(t(v.X(ax), v.Y(anc[1]), name, "ctx", extra=f' style="font-size:{rf}px"'))
    if kitchen_note and v.x0 < 140:
        o.append(t(v.X(74), v.Y(196), "Kitchen R14.2", "ctx", extra=f' style="font-size:{rfs - 1}px"'))
    if panel and v.x0 < PANEL[0] < v.x1 and v.y0 < PANEL[1] < v.y1:
        px, py = v.X(PANEL[0]), v.Y(PANEL[1])
        o.append(f'<rect x="{px - 1}" y="{py - 7}" width="7" height="14" fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"/>')
        if v.x0 > 100:
            o.append(t(px + 10, py + 5, "Panel", "lab", "start", f' style="font-size:{fs}px"'))
        else:
            o.append(t(px - 6, py + 5, "Panel", "lab", "end", f' style="font-size:{fs}px"'))
    if attic:
        hx, hy = v.X(HATCH[0]), v.Y(HATCH[1])
        if guard:
            r = 72 * v.s
            o.append(f'<circle cx="{hx}" cy="{hy}" r="{round(r, 1)}" fill="#fff2e7" fill-opacity=".55" stroke="#ae4e29" stroke-dasharray="5 4"/>')
        o.append(f'<polyline points="{v.pts(WALKWAY)}" fill="none" stroke="#b9a37c" stroke-width="{max(6, 30 * v.s * 0.5):.1f}" stroke-linecap="square" opacity=".55"/>')
        o.append(f'<rect x="{round(hx - 12 * v.s, 1)}" y="{round(hy - 18 * v.s, 1)}" width="{round(24 * v.s, 1)}" height="{round(36 * v.s, 1)}" fill="#fff" stroke="{INK}" stroke-width="1.6"/>')
        o.append(f'<polyline points="{v.pts(SPINE)}" fill="none" stroke="{LATER}" stroke-width="2" stroke-dasharray="2 4"/>')
    for name, ids in legs:
        circ = int(name.split()[0])
        bx = BOXES["JB-COMMON"]["xy"]
        pts = [bx] + [OUT[i][4:6] for i in ids]
        orth = [pts[0]]
        for q in pts[1:]:
            pp = orth[-1]
            if pp[0] != q[0] and pp[1] != q[1]:
                if abs(q[1] - pp[1]) > abs(q[0] - pp[0]):
                    lts = [lx for _, lx, _ in LIGHTS] + [LIGHTS_2]
                    lo, hi = sorted((pp[1], q[1]))
                    xl = pp[0]
                    if any(abs(L[0] - xl) < 10 and lo - 8 < L[1] < hi + 8 for L in lts):
                        xl = pp[0] + 14
                        orth.append((xl, pp[1]))
                    my = (pp[1] + q[1]) / 2
                    for dy in (0, 18, -18, 30):
                        if not any(abs(L[1] - (my + dy)) < 10 and min(xl, q[0]) - 8 < L[0] < max(xl, q[0]) + 8 for L in lts):
                            my += dy
                            break
                    orth += [(xl, my), (q[0], my)]
                else:
                    mx = (pp[0] + q[0]) / 2
                    orth += [(mx, pp[1]), (mx, q[1])]
            orth.append(q)
        pts = orth
        o.append(f'<polyline points="{v.pts(pts)}" fill="none" stroke="{TEAL}" stroke-width="2.4" stroke-linejoin="round" stroke-dasharray="9 4" opacity=".9"/>')
    for a, b in later:
        o.append(f'<polyline points="{v.pts([a, (a[0], b[1]) if False else (b[0], a[1]), b])}" fill="none" stroke="{LATER}" stroke-width="2.2" stroke-dasharray="7 5"/>')
    if lights:
        if fs >= 18 and v.W >= 600:
            sbox, sfs = 20, 18
        elif fs >= 13:
            sbox, sfs = 12, 11
        else:
            sbox, sfs = 10, 9
        for name, lxy, sws in LIGHTS:
            for sw in sws:
                if light_runs:
                    o.append(f'<polyline points="{v.pts([sw, (sw[0], lxy[1]), lxy])}" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="1 0"/>')
                sx, sy = v.X(sw[0]), v.Y(sw[1])
                o.append(f'<rect x="{sx - sbox / 2}" y="{sy - sbox / 2}" width="{sbox}" height="{sbox}" fill="#fff" stroke="{TEAL}" stroke-width="2"/>')
                o.append(t(sx, sy + round(sfs * 0.38, 1), "S", "num-dk", extra=f' style="font-size:{sfs}px"'))
            for xy in [lxy] + ([LIGHTS_2] if name == "Hallway" else []):
                o.append(f'<circle cx="{v.X(xy[0])}" cy="{v.Y(xy[1])}" r="7" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
    for oid in outlets:
        _, c, _, _, x, y = OUT[oid]
        X, Y = v.X(x), v.Y(y)
        o.append(f'<rect x="{X - 5}" y="{Y - 5}" width="10" height="10" fill="{TEAL}" stroke="#fff" stroke-width="1"/>')
        if out_labels:
            dx, dy, anc = ids_offset.get(oid, (0, 18 if y < 100 and oid in ("B1", "B2") else (-10 if y > 200 else 20), "middle"))
            o.append(t(X + dx, Y + dy, oid, "lab-b", anc, f' style="font-size:{fs}px"'))
    if bath:
        for did, _, wall, x, y, h, _ in BATH:
            X, Y = v.X(x), v.Y(y)
            if wall == "Ceiling":
                o.append(f'<circle cx="{X}" cy="{Y}" r="6" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
            else:
                o.append(f'<rect x="{X - 4.5}" y="{Y - 4.5}" width="9" height="9" fill="{TEAL}" stroke="#fff" stroke-width="1"/>')
    if laundry:
        X, Y = v.X(LAUN[0]), v.Y(LAUN[1])
        o.append(f'<rect x="{X - 5}" y="{Y - 5}" width="10" height="10" fill="{TEAL}" stroke="#fff" stroke-width="1"/>')
    for b in boxes:
        x, y = BOXES[b]["xy"] if b in BOXES else (LIGHT_BOX if b == "light" else CONDUIT_A_BOX)
        X, Y = v.X(x), v.Y(y)
        o.append(f'<rect x="{X - 7}" y="{Y - 7}" width="14" height="14" fill="#fff4e0" stroke="{LATER}" stroke-width="2" stroke-dasharray="3 2"/>')
    o.append("</g>")
    return o


def close_plan(o, v, extra=()):
    o.extend(extra)
    o.append("</svg>")
    return "".join(o)


def mini_panel(lit, caption):
    o = [svg_open(360, 264, "Dining Subpanel from the dining room: this part’s breakers lit, the rest grey")]
    o.append('<rect x="134" y="30" width="92" height="202" rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>')
    for n in range(1, 21):
        col = 0 if n % 2 else 1
        row = (n - 1) // 2
        x = 140 + col * 42
        y = 36 + row * 19
        on = n in lit
        fill = TEAL if on else "#eef1ee"
        stroke = TEAL if on else "#c3d0cc"
        tf = "#fff" if on else "#8fa19d"
        o.append(f'<rect x="{x}" y="{y}" width="38" height="15" rx="2" fill="{fill}" stroke="{stroke}"/>')
        o.append(f'<text x="{x + 19}" y="{y + 13.2}" text-anchor="middle" style="font-size:15px;font-weight:800;fill:{tf};stroke:none">{n}</text>')
    o.append(t(180, 20, "Dining Subpanel", "lab-b"))
    o.append(t(180, 254, "seen from the dining room", "ctx"))
    o.append("</svg>")
    return f'<figure class="panel-fig">{"".join(o)}<figcaption>{esc(caption)}</figcaption></figure>'


def chain_svg(box, legs, W=360, fs=14, label="Run picture", home=False):
    """Run picture: the attic across the top, each box below on its wall. Every cable is its own line,
    drawn square: up out of one box, across the attic, down into the next (a daisy chain), or, with
    home=True, one cable from each box straight to the attic box. No line joins another mid-air."""
    n = sum(len(ids) for _, ids in legs)
    a0, a1 = 10, 96
    floor = 262
    H = floor + 30
    o = [svg_open(W, H, label)]
    o.append(f'<rect x="2" y="{a0}" width="{W - 4}" height="{a1 - a0}" fill="#f7f1e4" stroke="#d9c9a4"/>')
    o.append(t(8, a0 + 18, "Attic", "ctx", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<line x1="2" y1="{a1}" x2="{W - 2}" y2="{a1}" stroke="{INK}" stroke-width="2"/>')
    o.append(t(8, a1 + 18, "ceiling", "ctx", "start", f' style="font-size:{fs - 2}px"'))
    bx, by = 26, 56
    o.append(f'<rect x="{bx - 13}" y="{by - 13}" width="26" height="26" fill="#fff4e0" stroke="{LATER}" stroke-width="2"/>')
    o.append(t(bx - 12, by + 30, box, "lab-b", "start", f' style="font-size:{fs - 1}px;fill:{LATER}"'))
    o.append(f'<line x1="2" y1="{floor}" x2="{W - 2}" y2="{floor}" stroke="{INK}" stroke-width="2"/>')
    o.append(t(8, floor + 18, "floor", "ctx", "start", f' style="font-size:{fs - 2}px"'))
    gap = (W - 104) / max(n, 1)
    yb = floor - 46
    k = 0
    cab = f'fill="none" stroke="{TEAL}" stroke-width="2.4" stroke-linejoin="round"'
    for L, (name, ids) in enumerate(legs):
        xs = []
        for j, i in enumerate(ids):
            x = 94 + gap * (k + 0.5)
            if home:
                fy = 64 - j * 9
                o.append(f'<polyline points="{bx + 13},{fy} {x},{fy} {x},{yb}" {cab}/>')
            elif j == 0:
                fy = 64 - L * 14
                o.append(f'<polyline points="{bx + 13},{fy} {x - 4},{fy} {x - 4},{yb}" {cab}/>')
            else:
                o.append(f'<polyline points="{xs[-1] + 4},{yb} {xs[-1] + 4},80 {x - 4},80 {x - 4},{yb}" {cab}/>')
            o.append(f'<rect x="{x - 13}" y="{yb}" width="26" height="15" rx="2" fill="{TEAL}"/>')
            o.append(t(x, yb + 34, i, "lab-b", extra=f' style="font-size:{fs}px"'))
            xs.append(x)
            k += 1
        mid = (xs[0] + xs[-1]) / 2
        o.append(f'<line x1="{xs[0] - 12}" y1="{floor + 8}" x2="{xs[-1] + 12}" y2="{floor + 8}" stroke="{TEAL}" stroke-width="1.4"/>')
        o.append(t(mid, floor + 24, name, "lab", extra=f' style="font-size:{fs - 1}px;fill:{TEAL}"'))
    o.append("</svg>")
    return "".join(o)

def band_svg(W=360, close=False):
    """Face-on wall at equal scale: baseboard, the 4″ band, a horizontal outlet plate centred in it.
    close=True draws the fit check: the 4 1/2″ by 2 3/4″ plate with 5/8″ clear above and below."""
    k = 9.0 if not close else 16.0
    top_in = 20.0 if not close else 15.5
    bot_in = 0.0 if not close else 7.5
    H = (top_in - bot_in) * k + 44
    o = [svg_open(W, H, "Outlet plate in the band above the baseboard, face-on" + (", fit check" if close else ""))]
    fy = 14 + (top_in - bot_in) * k

    def Y(h):
        return fy - (h - bot_in) * k

    if not close:
        o.append(f'<line x1="0" y1="{fy}" x2="{W}" y2="{fy}" stroke="{INK}" stroke-width="2.4"/>')
        o.append(t(W - 6, fy + 18, "finished floor", "ctx", "end"))
    o.append(f'<rect x="0" y="{Y(9.5)}" width="{W}" height="{fy - Y(9.5)}" fill="#e8dcc4" stroke="#9c8357"/>')
    o.append(t(8, Y(9.5) + 22, "baseboard", "ctx", "start"))
    o.append(f'<rect x="0" y="{Y(top_in)}" width="{W}" height="{Y(13.5) - Y(top_in)}" fill="#eef1ee" stroke="#9fb3ae" stroke-dasharray="5 3"/>')
    o.append(t(8, Y(13.5) - 8, "lower frames go here later", "ctx", "start"))
    cx = 120 if not close else 150
    w, h = 4.5 * k, 2.75 * k
    cy = Y(11.5)
    o.append(f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="{TEAL}" stroke-width="2.4"/>')
    for dx in (-0.25, 0.25):
        o.append(f'<rect x="{cx + dx * w - 0.7 * k}" y="{cy - 0.55 * k}" width="{1.4 * k}" height="{1.1 * k}" rx="3" fill="#dfe9e2" stroke="{TEAL}"/>')
    ax = cx + w / 2 + 30
    o.append(f'<line x1="{ax}" y1="{Y(9.5)}" x2="{ax}" y2="{Y(13.5)}" stroke="{INK}" stroke-width="1.6"/>')
    for yy in (Y(9.5), Y(13.5)):
        o.append(f'<line x1="{ax - 6}" y1="{yy}" x2="{ax + 6}" y2="{yy}" stroke="{INK}" stroke-width="1.6"/>')
    o.append(t(ax + 10, Y(11.5) + 6, "4″ band", "lab-b", "start"))
    bx = cx - w / 2 - 22
    o.append(f'<line x1="{bx}" y1="{Y(9.5)}" x2="{bx}" y2="{cy}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(f'<line x1="{bx - 6}" y1="{cy}" x2="{bx + 6}" y2="{cy}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(t(bx - 6, (Y(9.5) + cy) / 2 + 6, "2″", "lab-b", "end"))
    if close:
        for yy, lab in ((Y(13.5), "5/8″ clear"), (Y(9.5), "5/8″ clear")):
            o.append(t(cx + w / 2 + 70, yy + (14 if yy == Y(13.5) else -6), lab, "lab", "start"))
    o.append("</svg>")
    return "".join(o)

def attic_box_svg(W=360, fs=14):
    """Section through the attic: roof deck, joists, insulation, a ceiling box on framing, cables in."""
    H = 250
    o = [svg_open(W, H, "Attic ceiling box, side section")]
    o.append(f'<rect x="0" y="10" width="{W}" height="12" fill="#d9c9a4" stroke="#8c7444"/>')
    o.append(t(W / 2 - 50, 40, "roof deck: no screws into it", "warn", extra=f' style="font-size:{fs}px"'))
    o.append(f'<rect x="0" y="206" width="{W}" height="10" fill="#e7ece8" stroke="#9fb3ae"/>')
    o.append(t(W - 8, 236, "ceiling below", "ctx", "end", f' style="font-size:{fs - 1}px"'))
    o.append(f'<rect x="0" y="168" width="{W}" height="38" fill="#fbf3d6" stroke="#d8c58a" stroke-dasharray="4 3"/>')
    o.append(t(10, 192, "insulation", "ctx", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<rect x="150" y="70" width="22" height="136" fill="#e9d6b0" stroke="#8c7444"/>')
    o.append(t(161, 64, "framing", "ctx", extra=f' style="font-size:{fs - 1}px"'))
    o.append(f'<rect x="172" y="104" width="54" height="40" rx="2" fill="#dfe5e3" stroke="{INK}" stroke-width="2.2"/>')
    o.append(t(199, 129, "box", "lab-b", extra=f' style="font-size:{fs}px"'))
    o.append(f'<line x1="240" y1="22" x2="240" y2="104" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 3"/>')
    o.append(t(246, 70, "1 1/2″ or more", "lab", "start", f' style="font-size:{fs}px"'))
    o.append(f'<path d="M226 136 C 262 140, 292 156, 330 160" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    o.append(f'<path d="M226 128 C 270 126, 300 140, 350 144" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    o.append(t(300, 124, "cables in", "lab", extra=f' style="font-size:{fs}px"'))
    o.append(t(84, 118, "above the", "lab", extra=f' style="font-size:{fs}px"'))
    o.append(t(84, 136, "insulation,", "lab", extra=f' style="font-size:{fs}px"'))
    o.append(t(84, 154, "in reach", "lab", extra=f' style="font-size:{fs}px"'))
    o.append("</svg>")
    return "".join(o)


def guard_svg(W=360, fs=14):
    H = 200
    o = [svg_open(W, H, "Guard strips beside cables on the joist tops, end view")]
    for i, x in enumerate((30, 190)):
        for j in range(2):
            jx = x + j * 90
            o.append(f'<rect x="{jx}" y="96" width="22" height="80" fill="#e9d6b0" stroke="#8c7444"/>')
        cap = "one cable: strips flat" if i == 0 else "cables cross: on edge"
        o.append(t(x + 56, 194, cap, "lab", extra=f' style="font-size:{fs - 1}px"'))
        mid = x + 11
        if i == 0:
            o.append(f'<rect x="{mid - 22}" y="86" width="16" height="10" fill="#cfe0d8" stroke="#3d6b5e"/>')
            o.append(f'<rect x="{mid + 6}" y="86" width="16" height="10" fill="#cfe0d8" stroke="#3d6b5e"/>')
            o.append(f'<ellipse cx="{mid}" cy="90" rx="5" ry="4" fill="{TEAL}"/>')
        else:
            o.append(f'<rect x="{mid - 18}" y="76" width="9" height="20" fill="#cfe0d8" stroke="#3d6b5e"/>')
            o.append(f'<rect x="{mid + 9}" y="76" width="9" height="20" fill="#cfe0d8" stroke="#3d6b5e"/>')
            o.append(f'<ellipse cx="{mid}" cy="90" rx="5" ry="4" fill="{TEAL}"/>')
            o.append(f'<ellipse cx="{mid}" cy="82" rx="5" ry="4" fill="{TEAL}"/>')
    o.append(t(W / 2, 30, "Strips both sides of the cable,", "lab", extra=f' style="font-size:{fs}px"'))
    o.append(t(W / 2, 50, "screwed into the joists only", "lab-b", extra=f' style="font-size:{fs}px"'))
    o.append("</svg>")
    return "".join(o)


def wall_svg(title, length, items, W=360, show_h=84, fs=13, left="", right="", label="", context=()):
    """Face-on wall from inside the room, equal scale. items: (id, x from the LEFT end, height, w, h).
    context: (x0, x1, h0, h1, text) shapes such as the tub or the door."""
    pad, top = 16, 24
    s = (W - 2 * pad) / length
    H = show_h * s + top + 30
    o = [svg_open(W, H, label or title)]
    fy = top + show_h * s

    def X(st):
        return pad + st * s

    def Y(h):
        return fy - h * s

    o.append(f'<rect x="{pad}" y="{top}" width="{W - 2 * pad}" height="{show_h * s}" fill="#fffefa" stroke="#1d4945" stroke-width="2"/>')
    for x0, x1, h0, h1, txt in context:
        o.append(f'<rect x="{X(x0)}" y="{Y(h1)}" width="{(x1 - x0) * s}" height="{(h1 - h0) * s}" fill="#eef1ee" stroke="#9fb3ae"/>')
        o.append(t((X(x0) + X(x1)) / 2, (Y(h1) + Y(h0)) / 2 + 5, txt, "ctx", extra=f' style="font-size:{fs}px"'))
    o.append(f'<line x1="{pad - 8}" y1="{fy}" x2="{W - pad + 8}" y2="{fy}" stroke="{INK}" stroke-width="2.4"/>')
    o.append(t(pad, fy + 18, left, "ctx", "start", f' style="font-size:{fs}px"'))
    o.append(t(W - pad, fy + 18, right, "ctx", "end", f' style="font-size:{fs}px"'))
    for iid, st, h, w, hh in items:
        cx, cy = X(st), Y(h)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{fy}" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3 3"/>')
        o.append(f'<rect x="{round(cx - w * s / 2, 1)}" y="{round(cy - hh * s / 2, 1)}" width="{round(w * s, 1)}" height="{round(hh * s, 1)}" rx="2" fill="{TEAL}" stroke="{TEAL}" stroke-width="2"/>')
        lab = f"{iid} · {inch(h)}"
        half = len(lab) * fs * 0.3
        if cx - half < pad + 4:
            o.append(t(pad + 4, cy - hh * s / 2 - 6, lab, "lab-b", "start", f' style="font-size:{fs}px"'))
        elif cx + half > W - pad - 4:
            o.append(t(W - pad - 4, cy - hh * s / 2 - 6, lab, "lab-b", "end", f' style="font-size:{fs}px"'))
        else:
            o.append(t(cx, cy - hh * s / 2 - 6, lab, "lab-b", extra=f' style="font-size:{fs}px"'))
    o.append(t(W / 2, 16, title, "lab", extra=f' style="font-size:{fs}px"'))
    o.append("</svg>")
    return "".join(o)

def t1_svg(W=360, fs=13):
    """T1 close-up, face-on, equal scale: the lower wainscot bead line and the two plate options."""
    lo, hi, span = 7.0, 17.0, 10.0  # heights shown, inches; width of each panel, inches
    pw = (W - 30) / 2
    s_ = (pw - 20) / span
    top = 40
    H = top + (hi - lo) * s_ + 34
    o = [svg_open(W, H, "Toilet outlet plate, the two ways, face-on")]
    for k, (name, cx_h, pw_in, ph_in, clr) in enumerate([("A · on its side", 13.0, 4.5, 2.75, "15/16″"), ("B · standing up", 14.0, 2.75, 4.5, "1 1/16″")]):
        x0 = 10 + k * (pw + 10)
        Y = lambda h: top + (hi - h) * s_
        o.append(f'<rect x="{x0}" y="{top}" width="{pw}" height="{(hi - lo) * s_}" fill="#fffefa" stroke="#9fb3ae"/>')
        o.append(t(x0 + pw / 2, 26, name, "lab-b", extra=f' style="font-size:{fs + 1}px"'))
        yb = Y(10.6875)
        o.append(f'<line x1="{x0}" y1="{yb}" x2="{x0 + pw}" y2="{yb}" stroke="#8c7444" stroke-width="3"/>')
        o.append(t(x0 + 6, yb + 18, "bead 10 11/16″", "ctx", "start", f' style="font-size:{fs}px"'))
        cx = x0 + pw - 12 - pw_in * s_ / 2
        o.append(f'<rect x="{cx - pw_in * s_ / 2}" y="{Y(cx_h) - ph_in * s_ / 2}" width="{pw_in * s_}" height="{ph_in * s_}" rx="3" fill="#fff" stroke="{TEAL}" stroke-width="2.4"/>')
        o.append(f'<circle cx="{cx}" cy="{Y(cx_h)}" r="3" fill="{TEAL}"/>')
        o.append(t(x0 + 6, top + 18, f"centre {inch(cx_h)} up", "lab", "start", f' style="font-size:{fs}px"'))
        o.append(t(x0 + pw / 2, Y(lo) + 22, f"{clr} clear of the bead", "lab", extra=f' style="font-size:{fs}px"'))
    o.append("</svg>")
    return "".join(o)


def light_pattern_svg(W=360, fs=14):
    """Section: light box above the panel, attic run, switch box on the wall, cable back up to the light."""
    H = 270
    o = [svg_open(W, H, "Room light pattern, side section")]
    o.append(f'<rect x="4" y="18" width="{W - 8}" height="56" fill="#f7f1e4" stroke="#d9c9a4"/>')
    o.append(t(10, 36, "Attic", "ctx", "start", f' style="font-size:{fs}px"'))
    o.append(f'<line x1="4" y1="74" x2="{W - 4}" y2="74" stroke="{INK}" stroke-width="2.2"/>')
    o.append(f'<line x1="4" y1="250" x2="{W - 4}" y2="250" stroke="{INK}" stroke-width="2.2"/>')
    o.append(f'<line x1="200" y1="74" x2="200" y2="250" stroke="#9fb3ae" stroke-width="7"/>')
    o.append(t(208, 244, "wall", "ctx", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<rect x="26" y="40" width="26" height="22" fill="#fff4e0" stroke="{LATER}" stroke-width="2"/>')
    o.append(t(10, 98, "light box", "lab", "start", f' style="font-size:{fs - 1}px"'))
    o.append(t(10, 114, "above the panel", "lab", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<polyline points="52,50 186,50" fill="none" stroke="{LATER}" stroke-width="2.4" stroke-dasharray="7 5"/>')
    o.append(t(118, 44, "later", "lab", extra=f' style="font-size:{fs - 1}px;fill:{LATER}"'))
    o.append(f'<polyline points="186,50 194,50 194,170" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(f'<rect x="186" y="170" width="16" height="22" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(t(176, 186, "switch", "lab-b", "end", f' style="font-size:{fs}px"'))
    o.append(t(176, 204, "48″ up", "lab", "end", f' style="font-size:{fs}px"'))
    o.append(f'<polyline points="202,176 210,176 210,58 300,58 300,74" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(f'<circle cx="300" cy="84" r="10" fill="#fff" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(t(300, 116, "ceiling light", "lab-b", extra=f' style="font-size:{fs}px"'))
    o.append(t(300, 134, "(the old spot)", "lab", extra=f' style="font-size:{fs - 1}px"'))
    o.append("</svg>")
    return "".join(o)


def hall_svg(W=360, fs=14, opt="A"):
    """Hallway lights, schematic side section: option A two switches (14/3 between them through the attic), B one switch."""
    H = 236
    o = [svg_open(W, H, f"Hallway lights, option {opt}, side section")]
    o.append(f'<rect x="4" y="14" width="{W - 8}" height="62" fill="#f7f1e4" stroke="#d9c9a4"/>')
    o.append(t(10, 32, "Attic", "ctx", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<line x1="4" y1="76" x2="{W - 4}" y2="76" stroke="{INK}" stroke-width="2.2"/>')
    o.append(f'<line x1="4" y1="226" x2="{W - 4}" y2="226" stroke="{INK}" stroke-width="2.2"/>')
    for x in (34, W - 34):
        o.append(f'<line x1="{x}" y1="76" x2="{x}" y2="226" stroke="#9fb3ae" stroke-width="7"/>')
    l1, l2 = 130, 236
    for x, n in ((l1, "light 1"), (l2, "light 2")):
        o.append(f'<circle cx="{x}" cy="86" r="9" fill="#fff" stroke="{TEAL}" stroke-width="2.4"/>')
        o.append(t(x, 116, n, "lab-b", extra=f' style="font-size:{fs}px"'))
    o.append(f'<polyline points="{l1 + 9},50 {l2 - 9},50" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(f'<polyline points="{l1},77 {l1},50 {l1 + 9},50" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(f'<polyline points="{l2 - 9},50 {l2},50 {l2},77" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    # feed from the light box, down to switch 1 (west end)
    o.append(f'<polyline points="10,58 44,58 44,166" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(t(12, 70, "feed", "lab", "start", f' style="font-size:{fs - 1}px"'))
    o.append(f'<rect x="36" y="166" width="16" height="22" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
    lx = 82 if opt == "A" else 58
    o.append(t(lx, 182, "switch 1", "lab-b", "start", f' style="font-size:{fs}px"'))
    o.append(t(lx, 200, "48″ up", "lab", "start", f' style="font-size:{fs - 1}px"'))
    if opt == "A":
        o.append(f'<polyline points="52,172 72,172 72,40 {W - 38},40 {W - 38},166" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="9 4"/>')
        o.append(t((W) / 2, 32, "White 14/3, between the switches", "lab", extra=f' style="font-size:{fs - 1}px"'))
        o.append(f'<rect x="{W - 52}" y="166" width="16" height="22" fill="#fff" stroke="{TEAL}" stroke-width="2.2"/>')
        o.append(t(W - 58, 182, "switch 2", "lab-b", "end", f' style="font-size:{fs}px"'))
        o.append(f'<polyline points="{W - 48},166 {W - 48},62 {l2 + 12},62 {l2},77" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    else:
        o.append(f'<polyline points="44,166 44,62 {l1 - 12},62 {l1},77" fill="none" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------------------------
# Guided Plan
# ---------------------------------------------------------------------------------------------
G_FOOT = "Whole-unit electrical · Guided Plan"
B_FOOT = "Whole-unit electrical · Builder Plan"


class Sheets:
    def __init__(self, foot, cls="sheet"):
        self.foot, self.cls, self.items = foot, cls, []

    def add(self, sid, body, extra_cls=""):
        n = len(self.items) + 1
        cls = (self.cls + " " + extra_cls).strip()
        self.items.append(
            f'<section class="{cls}" id="{sid}"><div class="kicker"><span>{ADDRESS}</span><span>{ISSUE}</span></div>'
            f'{body}<footer><span>{self.foot}</span><span>Rev {REV} · Sheet {n}</span></footer></section>')


def fig(svg, cue="", cap=""):
    c = f'<p class="fig-cue">{esc(cue)}</p>' if cue else ""
    p = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f"<figure>{c}{svg}{p}</figure>"


def opener(part, title, cue, notes, lit, cap):
    ns = "".join(f'<p class="note-line">{n}</p>' for n in notes)
    return (f'<div class="opener" id="part{part}"><div class="words"><p class="part-name">Whole-unit electrical · Guided Plan · Part {part}</p>'
            f'<h1>{esc(title)}</h1><p class="cue">{cue}</p>{ns}</div>{mini_panel(lit, cap)}</div>')


def action(n, aid, title, paras, figure=""):
    ps = "".join(f"<p>{p}</p>" for p in paras)
    return (f'<div class="action" id="{aid}"><div class="words"><h2><span class="n">{n}</span>{esc(title)}</h2>{ps}</div>{figure}</div>')


def call(title, rows, aid):
    """A field decision card: Your call on site."""
    body = "".join(f'<p><b>{esc(k)}</b> {v}</p>' for k, v in rows)
    return (f'<div class="action call" id="{aid}"><div class="words"><p class="call-tag">Your call on site</p>'
            f'<h2>{esc(title)}</h2>{body}</div></div>')


def wire(color):
    if color == "yellow":
        lbl = "Yellow 12/2"
    elif color == "white3":
        lbl = "White 14/3"
    else:
        lbl = "White 14/2"
    cls = "yellow" if color == "yellow" else "white"
    return f'<span class="u4-wire-pill wire-{cls}">{lbl}</span>'


def guided() -> str:
    S = Sheets(G_FOOT)
    Y12 = wire("yellow")
    W14 = wire("white")
    W143 = wire("white3")

    # ---- Part 0
    v = View(100, -8, 514, 306, W=600, pad=12)
    o = plan(v, label_rooms=("bath", "laundry", "bedroom", "hall", "dining", "living"), kitchen_note=False,
             outlets=[x[0] for x in OUTLETS], out_labels=False, boxes=("JB-COMMON", "JB-BATH", "JB-LAUNDRY", "light"),
             bath=True, laundry=True, lights=True, label="Whole unit from above, north up: every room box in this plan", room_fs=19, fs=19)
    floor_fig = close_plan(o, v, [north(v, x=v.W - 34, y=v.H - 72, fs=19),
                                  t(v.X(285) - 6, v.Y(142) + 26, "JB-COMMON", "lab", "end", f' style="font-size:18px;fill:{LATER}"'),
                                  t(v.X(262) - 11, v.Y(30) + 6, "JB-BATH", "lab", "end", f' style="font-size:18px;fill:{LATER}"'),
                                  t(v.X(152) + 12, v.Y(200) + 6, "light box", "lab", "start", f' style="font-size:18px;fill:{LATER}"'),
                                  t(v.X(278), v.Y(108), "JB-LAUNDRY", "lab", "middle", f' style="font-size:18px;fill:{LATER}"')])
    S.add("g-part0", opener(
        0, "Rooms electrical: what you will build",
        "Every room outside the kitchen gets new wiring now, up to a box in the attic.",
        ["Every height in this plan is above the finished floor. Floor not down yet? Mark the finished-floor line on the wall first and measure up from that mark.",
         "The kitchen and the Dining Subpanel are in Kitchen electrical R14.2, Part 1."],
        {8, 11, 12, 13, 14}, "This plan: breakers 8 and 11 to 14.")
        + '<div class="action wideact" id="p0-a1"><div class="words"><h2><span class="n">1</span>See the whole job first.</h2>'
        "<p>Each room run goes up into the attic and stops in its own box there, the ends capped and labelled. <b>Nothing connects to the panel now.</b> That hookup comes later and is not on these pages.</p></div>"
        + fig(floor_fig, "From above, north up.", "Teal squares: outlets and switches (S). Circles: ceiling lights. Dashed squares: attic boxes (JB).") + "</div>")

    S.add("g-part0b", '<div class="endpage" id="p0-list"><p class="part-name">Whole-unit electrical · Guided Plan · Part 0</p>'
          "<h1>The parts, in order</h1>"
          '<table class="stack parts"><thead><tr><th>Part</th><th>What</th><th>Breaker</th></tr></thead><tbody>'
          '<tr><th scope="row">1</th><td data-label="What"><a href="#g-part1">Living room and bedroom outlets, six</a></td><td data-label="Breaker">11</td></tr>'
          '<tr><th scope="row">2</th><td data-label="What"><a href="#g-part2">Dining room outlets, three, and the hallway outlet</a></td><td data-label="Breaker">12</td></tr>'
          '<tr><th scope="row">3</th><td data-label="What"><a href="#g-part3">Bathroom: outlets, switches, lights, fan</a></td><td data-label="Breaker">13</td></tr>'
          '<tr><th scope="row">4</th><td data-label="What"><a href="#g-part4">Laundry closet: the WashTower outlet</a></td><td data-label="Breaker">14</td></tr>'
          '<tr><th scope="row">5</th><td data-label="What"><a href="#g-part5">Room lights and their switches</a></td><td data-label="Breaker">8</td></tr>'
          '<tr><th scope="row">6</th><td data-label="What"><a href="#g-part6">The attic boxes and guard strips</a></td><td data-label="Breaker">11 to 14</td></tr>'
          '<tr><th scope="row">7</th><td data-label="What"><a href="#g-part7">Check before the walls and ceilings close</a></td><td data-label="Breaker">all</td></tr>'
          "</tbody></table>"
          "<h2>Your calls on site</h2><ul>"
          "<li>Each room outlet’s spot on its wall (Parts 1, 2).</li>"
          "<li>How to reach each wall box: from the attic, or a small opening (Parts 1, 2, 5).</li>"
          "<li>Where each attic box sits along the cable line (Part 6).</li>"
          "</ul><h2>Still open with the owner</h2><ul>"
          "<li>Part 5: the switch type and the hallway switches. Same boxes and cables either way; the hallway is drawn both ways.</li>"
          "<li>Part 3: how the toilet outlet plate sits; both ways shown. Full list: last page.</li>"
          "</ul><h2>Cable colours</h2>"
          f"<p>{Y12} outlets and the bathroom (11 to 14). {W14} room lights (8). {W143} hallway switches (8).</p>"
          "</div>")

    S.add("g-part0c", '<div class="endpage" id="p0-pieces"><p class="part-name">Whole-unit electrical · Guided Plan · Part 0</p>'
          "<h1>The two pieces you will repeat</h1>"
          "<h2>A room outlet</h2><p>Lying on its side, in the 4″ band just above the baseboard. Its centre sits 2″ above the baseboard top. One exception: B3 in the bedroom goes in its old baseboard opening.</p>"
          + fig(band_svg(), "Face-on, standing in the room.")
          + "<h2>An attic box</h2><p>Metal, on the framing, above the insulation, 1 1/2″ or more below the roof deck. The room cables come in, capped and labelled, and wait.</p>"
          + fig(attic_box_svg(), "Side view, in the attic.")
          + "</div>")

    # ---- Part 1: circuit 11
    v1 = View(272, -12, 514, 306, W=360, pad=12)
    o = plan(v1, focus=("bedroom", "living", "closet"), label_rooms=("bedroom", "living"),
             outlets=["B1", "B2", "B3", "LN-1", "LS-W", "LS-E"], boxes=("JB-COMMON",), legs=LEGS[11],
             ids_offset={"B1": (8, 22, "start"), "B2": (0, 24, "middle"), "B3": (-10, -10, "end"), "LN-1": (10, 22, "start"),
                         "LS-W": (-10, -14, "end"), "LS-E": (0, -14, "middle")},
             label="Living room and bedroom from above: the six outlets", fs=14, room_fs=14)
    fpx = v1.X(398.5)
    p1fig = close_plan(o, v1, [
        f'<rect x="{fpx - 31.5 * v1.s / 2}" y="{v1.Y(297.75) - 10}" width="{31.5 * v1.s}" height="10" fill="#e3d5c3" stroke="#8c7444"/>',
        t(fpx, v1.Y(297.75) - 16, "fireplace", "ctx"),
        t(v1.X(296), v1.Y(142) + 22, "JB-COMMON", "lab", "start", ' style="font-size:13px;fill:#8a5a1c"'),
        north(v1, x=v1.W - 28, y=8)])
    S.add("g-part1", opener(
        1, "Living room and bedroom outlets",
        "Six outlets on breaker 11: three in the living room, three in the bedroom.",
        ["Two runs, both ending at JB-COMMON in the attic.", "Every outlet lies on its side in the band above the baseboard."],
        {11}, "Part 1: breaker 11.")
        + action(1, "p1-a1", "Find the six spots.", [
            "<b>Bedroom north wall</b> (behind the bed): B1 and B2, one each side of the bed.",
            "<b>Bedroom south wall</b>: B3, in the old baseboard opening.",
            "<b>Living room</b>: LS-W and LS-E, one each side of the fireplace; LN-1 on the north wall.",
            "Mark each spot with tape. The exact place along the wall is your call (next card).",
        ], fig(p1fig, "From above, north up.", "Dashed teal: the two runs of breaker 11, up and over through the attic.")))

    S.add("g-part1-call", call("Where each outlet goes along its wall", [
        ("Check first:", "the studs, and anything in the bay: pipes, blocking, old cable."),
        ("Range:", "along its stretch of wall, in the band 2″ above the baseboard top."),
        ("Start at:", "B1 14 1/16″ east of the closet opening and B2 14 1/16″ short of the east end of the wall (108 1/16″ from the closet opening), so they mirror; B3 in the old opening; LS-W and LS-E in the middle of the clear wall each side of the fireplace; LN-1 mid-wall, about 70″ east of the hallway casing."),
        ("Limits:", "a clear stud bay; nothing in the dining and living wall (pocket doors inside); LN-1 and B3 sit on two faces of one wall, so keep them in different bays."),
        ("What sets them:", "the studs, the pocket doors, the owner’s three outlets per room."),
        ("Who settles:", "the crew, inside the limits; outside them, the owner. Write each spot in Part 7."),
    ], "p1-call1")
        + call("How to reach each box", [
            ("Options:", "from the attic, down through the top of the wall; or a small opening in the wall, patched after."),
            ("How to pick:", "drop a weighted string from the attic through the top of the wall. It reaches the box: go from the attic. It stops on a block: open the wall at the block."),
            ("What it changes:", "an opening needs a patch before paint. A block you bore through gets fire caulk."),
            ("Who settles:", "the crew, spot by spot. Note it in Part 7."),
        ], "p1-call2"))

    S.add("g-part1-boxes", action(2, "p1-a2", "Set the six boxes.", [
        "<b>Bring</b>: six old-work plastic boxes, 20 cu in or more, a level, a 4 1/2″ by 2 3/4″ cover plate to test the fit.",
        "<b>Measure from</b>: the baseboard top. Centre each box 2″ above it, lying on its side.",
        "<b>B3</b>: test the old wires dead, take out the old box, and set a new 20 cu in box on its side in the same baseboard opening.",
        "<b>Check</b>: the test plate clears the baseboard and the line 4″ above it, and sits level.",
        "<b>Watch out</b>: an old hole you do not use is marked “patch over”.",
    ], fig(band_svg(close=True), "Close up, face-on: the plate test.")))

    S.add("g-part1-pull", action(3, "p1-a3", "Pull the cable.", [
        f"<b>Bring</b>: {Y12}, about {sum(leg_lengths(BOXES['JB-COMMON']['xy'], LEGS[11][0][1]))} ft for the bedroom run and about {sum(leg_lengths(BOXES['JB-COMMON']['xy'], LEGS[11][1][1]))} ft for the living room run; fire caulk.",
        "<b>Bedroom run</b>: JB-COMMON, B3, B1, B2. <b>Living room run</b>: JB-COMMON, LN-1, LS-W, LS-E. Each hop goes up into the attic and down to the next box.",
        "At the JB-COMMON spot leave 18″ of cable, ends taped. Label them “11 Bedroom” and “11 Living”. Seal every hole drilled through a top plate into the attic with fire caulk. No more than three cables through one hole.",
        "<b>Check</b>: two cables in every box except the last one of each run, which has one.",
    ], fig(chain_svg("JB-COMMON", LEGS[11], label="Run picture, breaker 11"), "The two runs, as if the wall were cut open.")))

    # ---- Part 2: circuit 12
    v2 = View(140, 50, 300, 306, W=360, pad=12)
    o = plan(v2, focus=("dining", "hall"), label_rooms=("dining", "hall"), outlets=["O-1", "O-2", "O-3", "H1"],
             boxes=("JB-COMMON",), bath=False, legs=LEGS[12],
             ids_offset={"O-1": (-8, 24, "end"), "H1": (4, -12, "start"), "O-2": (-8, -12, "end"), "O-3": (0, -14, "middle")},
             label="Dining room and hallway from above: the four outlets", fs=14, room_fs=14)
    hx0, hx1 = v2.X(190), v2.X(252)
    p2fig = close_plan(o, v2, [
        f'<rect x="{hx0}" y="{v2.Y(297.75) - 12}" width="{hx1 - hx0}" height="12" fill="#e3d5c3" stroke="#8c7444"/>',
        t((hx0 + hx1) / 2, v2.Y(297.75) - 18, "hutch", "ctx"),
        f'<rect x="{v2.X(226)}" y="{v2.Y(88) - 2}" width="{28 * v2.s}" height="4" fill="#fff" stroke="{INK}"/>',
        t(v2.X(240), v2.Y(88) - 8, "bathroom door", "ctx"),
        t(v2.X(285) - 10, v2.Y(142) + 24, "JB-COMMON", "lab", "end", ' style="font-size:13px;fill:#8a5a1c"'),
        t(v2.X(150), v2.Y(180), "panel wall:", "ctx", "start", ' style="font-size:13px"'),
        t(v2.X(150), v2.Y(180) + 16, "no outlets", "ctx", "start", ' style="font-size:13px"'),
        north(v2, x=v2.W - 28, y=8)])
    S.add("g-part2", opener(
        2, "Dining room and hallway outlets",
        "Four outlets on breaker 12: three in the dining room, one in the hallway.",
        ["Two runs, both ending at JB-COMMON in the attic.", "No outlet on the panel wall."], {12}, "Part 2: breaker 12.")
        + action(1, "p2-a1", "Find the four spots.", [
            "<b>Dining north wall</b>: O-1.",
            "<b>Dining south wall</b>: O-2 west of the hutch and O-3 east of it.",
            "<b>Hallway</b>: H1, on the wall that faces the bathroom door. The old hallway baseboard stays; H1 sits in the band above it.",
        ], fig(p2fig, "From above, north up.", "O-1 and H1 are on the two faces of the same wall.")))

    S.add("g-part2-call", call("Where each outlet goes along its wall", [
        ("Check first:", "the studs and the bay, as in Part 1."),
        ("Range:", "along the stretch of wall named for it, in the band 2″ above the baseboard top."),
        ("Start at:", "O-1 in the middle of the dining north wall, about 73 3/8″ from the NW corner (the panel wall); O-2 and O-3 in the middle of the clear wall each side of the hutch; H1 straight across from the middle of the bathroom door."),
        ("Limits:", "a clear stud bay; O-1 and H1 at least one stud bay apart; nothing on the panel wall; nothing in the pocket-door wall."),
        ("What sets them:", "the studs, the hutch, the panel wall kept clear, the bathroom door across the hall."),
        ("Who settles:", "the crew, inside these limits; outside them, the owner. Reach each box the same way as Part 1."),
    ], "p2-call1")
        + action(2, "p2-a2", "Set the four boxes.", [
            "<b>Bring</b>: four old-work plastic boxes, 20 cu in or more.",
            "<b>Measure from</b>: the baseboard top; centre 2″ above it, lying on its side.",
            "<b>Watch out</b>: leave the old box at switch height on that hallway wall as found. Never plaster over it while wires are inside.",
            "<b>Check</b>: the test plate clears both the baseboard and the line 4″ above it.",
        ]))

    S.add("g-part2-pull", action(3, "p2-a3", "Pull the cable.", [
        f"<b>Bring</b>: {Y12}, about {sum(leg_lengths(BOXES['JB-COMMON']['xy'], LEGS[12][0][1]))} ft for the dining run and about {sum(leg_lengths(BOXES['JB-COMMON']['xy'], LEGS[12][1][1]))} ft for the hallway run; fire caulk.",
        "<b>Dining run</b>: JB-COMMON, O-1, O-2, O-3. <b>Hallway run</b>: JB-COMMON to H1, on its own.",
        "Leave 18″ at the JB-COMMON spot, ends taped, labelled “12 Dining” and “12 Hall”. Seal top-plate holes in the attic with fire caulk, three cables at most per hole.",
        "<b>Check</b>: four cables now wait at the JB-COMMON spot: two for 11, two for 12.",
    ], fig(chain_svg("JB-COMMON", LEGS[12], label="Run picture, breaker 12"), "The two runs, as if the wall were cut open.")))

    # ---- Part 3: bathroom
    vb = View(200, -8, 286, 96, W=360, pad=14)
    o = plan(vb, focus=("bath",), label_rooms=(), bath=True, boxes=("JB-BATH",), label="Bathroom from above: every device", fs=14)
    labs = {"V1": (12, 5, "start"), "B20-L": (12, 5, "start"), "B20-R": (12, 5, "start"), "T1": (-12, 5, "end"),
            "BSW": (-10, 5, "end"), "BLT": (0, 24, "middle"), "BFAN": (12, 5, "start")}
    extra = []
    for did, *_r in BATH:
        x, y = _r[2], _r[3]
        dx, dy, anc = labs[did]
        extra.append(t(vb.X(x) + dx, vb.Y(y) + dy, did + WORD.get(did, ""), "lab-b", anc))
    extra.append(t(vb.X(262), vb.Y(30) + 24, "JB-BATH (attic)", "lab", extra=' style="font-size:13px;fill:#8a5a1c"'))
    extra.append(t(vb.X(243), vb.Y(-2), "tub", "ctx"))
    extra.append(f'<rect x="{vb.X(207)}" y="{vb.Y(0)}" width="{72.125 * vb.s}" height="{33 * vb.s}" fill="none" stroke="#9fb3ae" stroke-dasharray="4 3"/>')
    bfig = close_plan(o, vb, extra)
    S.add("g-part3", opener(
        3, "Bathroom", "Breaker 13 feeds the bathroom only.",
        ["Walls and ceiling are open.", "Floor tile not down yet? Mark the finished floor height on the wall first and measure up from that mark."],
        {13}, "Part 3: breaker 13.")
        + action(1, "p3-a1", "Know the seven devices.", [
            "<b>V1</b> vanity outlet and <b>T1</b> toilet outlet: each its own GFCI outlet.",
            "<b>BSW</b>: two switches in one box by the door: one for the ceiling light <b>BLT</b> (it turns off when the room is empty), one for the two sconces <b>B20-L</b> and <b>B20-R</b>.",
            "<b>BFAN</b>: the fan over the tub, fed from V1, so it runs whatever the switches do.",
            "Manuals: <a href='../../documents/manuals/Leviton-GFTR2-GFTR1-Installation-Instructions.pdf'>GFCI outlet</a> · <a href='../../documents/manuals/Lutron-MS-OPS2-MS-VPS2-Vacancy-Switch-Spec-Sheet.pdf'>switch</a> · <a href='../../documents/manuals/Panasonic-FV-0511VQC1-Installation-Manual.pdf'>fan</a> · <a href='../../documents/manuals/AllModern-W009505111-Evelien-Sconce-Spec-Reference.pdf'>sconce</a>.",
        ], fig(bfig, "From above, north up. The tub is at the top.", "Squares: wall devices. Circles: ceiling.")))

    tub = (0, 33, 0, 22, "tub")
    west = wall_svg("West wall, from inside: tub on your right", 82.125,
                    [("B20-R", 1.625 + 7.5, 65, 5, 5), ("V1", 1.625 + 24.5, 48, 2.5, 4), ("B20-L", 1.625 + 38.0, 65, 5, 5)],
                    left="SW door casing", right="tub back wall", label="Bathroom west wall, face-on from inside", show_h=74,
                    context=[(0, 1.625, 0, 74, ""), (82.125 - 33, 82.125, 0, 22, "tub")])
    east = wall_svg("East wall, from inside: tub on your left", 82.125, [("T1", 73.4375, 13, 2.5, 4)],
                    left="tub back wall", right="south", label="Bathroom east wall, face-on from inside", show_h=30,
                    context=[tub])
    south = wall_svg("South wall, from inside: the door is to the right", 72.125, [("BSW", 16.3125, 48, 4, 4)],
                     left="east corner", right="SW corner", label="Bathroom south wall, face-on from inside", show_h=60,
                     context=[(37.875, 65.875, 0, 60, "door")])
    S.add("g-part3-west", action(2, "p3-a2", "West wall: the vanity outlet and the sconces.", [
        "<b>Measure from</b>: the SW door casing edge (on your left, facing the wall); heights from the finished floor.",
        "<b>V1</b> at 48″ up, 24 1/2″ north of the SW door casing.",
        "<b>Sconces</b> at 65″ up: B20-R 7 1/2″ (on your left, nearer the door) and B20-L 38″ (on your right, nearer the tub) from the SW door casing.",
        "<b>Bring</b>: a deep 1-gang box for V1, 22 cu in or more, with a 1/2″ ring; two fixture boxes, 15 1/2 cu in or more, for the sconces.",
        "<b>Watch out</b>: the medicine cabinet hangs on the wall face between the sconces. Do not cut a stud for any box.",
        "<b>Check</b>: each box flush with where the finished wall face will be.",
    ], fig(west, "Facing the west wall, from inside the room.")))
    S.add("g-part3-es", action(3, "p3-a3", "East and south walls: the toilet outlet and the switches.", [
        "<b>T1</b> is already in, 73 7/16″ from the tub back wall. Its face sits flush with the finished wall: 1 5/8″ furring, then 1/2″ board.",
        "<b>Mark</b> the wainscot bead line, 10 11/16″ up. Standing up at 13″ the plate clears it by 1/16″: too tight. Two ways fit (close-up). Ask the owner which before you move the box; same cable.",
        "<b>BSW</b>: south wall, 48″ up, 16 5/16″ west of the east corner: a deep two-gang box, 32 cu in or more.",
        "<b>Check</b>: the switch box clears the door casing.",
    ], fig(east, "Facing the east wall.") + fig(t1_svg(), "T1 close-up: the two ways the plate fits.") + fig(south, "Facing the south wall.")))

    S.add("g-part3-pull", action(4, "p3-a4", "Pull the cable.", [
        f"<b>Bring</b>: {Y12} for every bathroom run, about {L13} ft in all; fire caulk.",
        "<b>Up to JB-BATH</b>: one cable each from V1, T1 and BSW. Leave 18″, ends taped, labelled “13 V1”, “13 T1 bidet”, “13 switch”. Seal each top-plate hole with fire caulk.",
        "<b>In the room</b>: V1 to the fan; BSW to the ceiling light; BSW to the door-side sconce (B20-R), then on to the tub-side sconce (B20-L).",
        "<b>Check</b>: the ceiling boxes are set before the ceiling closes: the light on its 24 cu in box, the fan in its own housing.",
    ], fig(chain_svg("JB-BATH", [("13", ["V1", "T1", "BSW"])], label="Run picture, breaker 13", home=True), "The three cables to the attic box.")))

    # ---- Part 4: laundry
    vl = View(236, -6, 358, 96, W=360, pad=12)
    o = plan(vl, focus=("laundry",), label_rooms=(), laundry=True, boxes=("JB-LAUNDRY",), label="Laundry closet from above", fs=14)
    lfig = close_plan(o, vl, [
        t(vl.X(297.3), vl.Y(LAUN[1]) + 28, "WashTower", "lab-b", "middle", ' style="font-size:14px"'),
        t(vl.X(297.3), vl.Y(LAUN[1]) + 45, "outlet, 18″", "lab-b", "middle", ' style="font-size:14px"'),
        t(vl.X(297), vl.Y(70) + 26, "JB-LAUNDRY", "lab", extra=' style="font-size:13px;fill:#8a5a1c"'),
        t(vl.X(297), vl.Y(5.4) + 22, "back", "ctx"),
        t(vl.X(297), vl.Y(94), "door", "ctx")])
    S.add("g-part4", opener(
        4, "Laundry closet", "Breaker 14 feeds the WashTower outlet only.",
        ["The WashTower is an LG WKG101HVA (<a href=\"../../documents/manuals/LG-WKG101HVA-Installation-Manual.pdf\">manual</a>). Its outlet is already in: 18″ up, at the back of the closet, on the east wall. A plain outlet; the breaker does the protecting.", "The closet light stays on its old circuit. Leave it alone."],
        {14}, "Part 4: breaker 14.")
        + action(1, "p4-a1", "Pull the cable up.", [
            f"<b>Bring</b>: {Y12}, about {feet(manhattan(LAUN, BOXES['JB-LAUNDRY']['xy']) + drop(18) + 18)} ft; fire caulk.",
            "From the outlet box straight up to the JB-LAUNDRY spot. Leave 18″, ends taped, labelled “14 Laundry”. Seal the top-plate hole with fire caulk.",
            "<b>Check</b>: the outlet box is still 18″ up and the closet light wiring is untouched.",
        ], fig(lfig, "From above, north up.", "The closet’s back wall is at the top.")))

    # ---- Part 5: room lights
    vr = View(140, -6, 514, 306, W=360, pad=10)
    o = plan(vr, focus=("dining", "living", "bedroom", "hall"), label_rooms=("dining", "living", "bedroom", "hall"),
             lights=True, light_runs=True, boxes=("light",), label="Room lights and switches from above", fs=13, room_fs=13)
    rfig = close_plan(o, vr, [
        t(vr.X(152) + 2, vr.Y(200) - 12, "light box", "lab", "start", ' style="font-size:13px;fill:#8a5a1c"')])
    S.add("g-part5", opener(
        5, "Room lights", "Breaker 8 feeds every light outside the bathroom and the laundry closet.",
        ["Still open with the owner: the switch type, and one or two hallway switches. The boxes and cables below suit every switch type.", "Lights and switches stay at their old spots."],
        {8}, "Part 5: breaker 8.")
        + action(1, "p5-a1", "Find the old spots.", [
            "<b>Dining, living room, bedroom</b>: one ceiling light in the middle of the room and one switch by the door.",
            "<b>Hallway</b>: two ceiling lights; a switch at each end now (step 3 shows both ways).",
            "Each room gets new cable from the attic to its switch box and from the switch box back up to its light.",
        ], fig(rfig, "From above, north up.", "Circles: ceiling lights. Squares marked S: switches.")))

    LR = light_runs()
    S.add("g-part5-run", action(2, "p5-a2", "Wire one room at a time.", [
        f"<b>Bring</b>: {W14}: dining about {LR['Dining']['feed'] + LR['Dining']['room']} ft, living room {LR['Living']['feed'] + LR['Living']['room']}, bedroom {LR['Bedroom']['feed'] + LR['Bedroom']['room']}; an old-work plastic switch box, 20 cu in or more, for each switch; fire caulk.",
        "At each old switch: test the old wires dead, take out the old box, set the new box in the same opening at 48″.",
        "Down from the attic to the switch box; from the switch box back up and across to the light. Reach each box as in Part 1. Seal top-plate holes with fire caulk.",
        "Run each room’s feed through the attic to the light box above the panel. Leave it coiled beside the box, capped, labelled “8 Dining” and so on. It joins the light box later.",
        "<b>Watch out</b>: leave the old switch-height box on the hallway wall facing the bathroom as found. Never plaster over it while wires are inside.",
    ], fig(light_pattern_svg(), "Side view, one room.")))

    H = LR["Hallway"]
    S.add("g-part5-hall", action(3, "p5-a3", "Hallway: two ways.", [
        f"<b>Both ways</b>: the feed from the light box down to the switch by the front door, about {H['feed']} ft; light 1 to light 2 through the attic.",
        f"<b>A, a switch at each end</b> (as now): {W143} from switch 1 up, across the attic and down to switch 2, about {H['w143']} ft; {W14} from switch 2 up to light 2, then light 1, about {H['room']} ft.",
        f"<b>B, one switch</b>: {W14} from switch 1 up to light 1, then light 2, about {H['roomB']} ft. No second switch box.",
        "<b>Check</b>: every switch box has a white wire in it.",
    ], fig(hall_svg(opt="A"), "Option A, side view.") + fig(hall_svg(opt="B"), "Option B, side view.")))

    # ---- Part 6: attic boxes
    va = View(60, -6, 340, 250, W=360, pad=10)
    o = plan(va, focus=(), label_rooms=(), attic=True, guard=True, boxes=("JB-COMMON", "JB-BATH", "JB-LAUNDRY", "light", "conduitA"),
             label="Attic plan: the hatch, the walkway, the cable line and the boxes", fs=13, kitchen_note=False, panel=False)
    afig = close_plan(o, va, [
        t(va.X(112), va.Y(56) - 8, "hatch", "lab-b"),
        t(va.X(285) - 4, va.Y(142) + 22, "JB-COMMON", "lab", "end", ' style="font-size:13px"'),
        t(va.X(152) + 12, va.Y(200), "light box", "lab", "start", ' style="font-size:13px"'),
        t(va.X(243), va.Y(30) - 12, "JB-BATH", "lab", "middle", ' style="font-size:13px"'),
        t(va.X(226), va.Y(142) - 8, "cable line", "ctx", extra=' style="font-size:13px"'),
        t(va.X(297), va.Y(104), "JB-LAUNDRY", "lab", "middle", ' style="font-size:13px"'),
        t(va.X(152) + 12, va.Y(228), "JB-CONDUIT-A", "lab", "start", ' style="font-size:13px"'),
        t(va.X(188), va.Y(110), "walkway", "ctx", "start", ' style="font-size:13px"'),
        north(va, x=va.W - 26, y=va.H - 52)])
    S.add("g-part6", opener(
        6, "The attic boxes", "Three metal boxes take the room cables. They stay capped.",
        ["The light box and the conduit box (JB-CONDUIT-A) above the panel are already in from the kitchen work.", "Go up through the hatch outside the front door."],
        {11, 12, 13, 14}, "Part 6: the boxes for 11 to 14.")
        + action(1, "p6-a1", "Find the cable line and the box spots.", [
            "The cable line runs above the wall between the hallway and the dining room.",
            "<b>JB-COMMON</b>: on that line, near its east end. <b>JB-BATH</b>: above the bathroom. <b>JB-LAUNDRY</b>: above the laundry closet.",
            "Each box spot is your call (next card).",
        ], fig(afig, "From above, north up.", "Shaded circle: 6 ft around the hatch.")))

    S.add("g-part6-call", call("Where each attic box sits", [
        ("Range:", "JB-COMMON anywhere on the cable line; JB-BATH and JB-LAUNDRY anywhere above their room."),
        ("Start at:", "the dashed squares on the attic plan."),
        ("Check first:", "where the joists run and how deep the insulation is at each spot."),
        ("Limits:", "on framing, above the insulation; its top 1 1/2″ or more below the roof deck; no screw into the roof deck; someone can reach it and open its cover later without cutting a ceiling."),
        ("What sets them:", "every box must stay reachable, the flat roof above (a screw in the deck can leak) and the box maker’s mounting."),
        ("Who settles:", "the crew. Mark each spot and note it in Part 7."),
    ], "p6-call1")
        + action(2, "p6-a2", "Set the boxes and bring the cables in.", [
            "<b>Bring</b>: two metal boxes 4-11/16″ square, 2-1/8″ deep (JB-COMMON, JB-BATH); one 4″ square, 2-1/8″ deep metal box from the owner’s stock (JB-LAUNDRY); covers, cable clamps, 2-port lever connectors to cap the wires, labels.",
            "Screw each box to the framing. Bring each waiting cable in through a clamp. Cap every wire on its own.",
            "<b>Check</b>: every ground joined together and to the box’s green screw; cover on; the cover label lists every cable inside.",
        ]))

    S.add("g-part6-guard", action(3, "p6-a3", "Put down the guard strips.", [
        "<b>Bring</b>: 1×2 strips, screws.",
        "<b>Where</b>: anywhere a cable crosses the joist tops within 6 ft of the hatch, the walkway, a box or the open bedroom-closet ceiling.",
        "<b>How</b>: one strip each side of the cable. One cable: strips lying flat. Where cables cross: strips on edge, as tall as the stack.",
        "<b>Check</b>: screws into the joists only, never into the roof deck or a cable.",
    ], fig(guard_svg(), "End view of two joists.")))

    # ---- Part 7: checks
    S.add("g-part7", '<div class="endpage" id="p7-check"><p class="part-name">Whole-unit electrical · Guided Plan · Part 7</p>'
          "<h1>Check before the walls and ceilings close</h1>"
          "<p>Walk every room with this page. Tick each line.</p>"
          "<h2>Each outlet (ten)</h2><ul class='ticks'>"
          "<li>☐ On its side, centred 2″ above the baseboard top (B3: in its old baseboard opening); the test plate clears.</li>"
          "<li>☐ The spot written on the wall and here: B1 ___ B2 ___ B3 ___ LN-1 ___ LS-W ___ LS-E ___ O-1 ___ O-2 ___ O-3 ___ H1 ___ (inches from the start point named in Parts 1 and 2).</li>"
          "<li>☐ How you reached it (attic or opening), and every opening marked for a patch.</li>"
          "<li>☐ Old holes not used are marked “patch over”.</li></ul>"
          "<h2>Bathroom and laundry</h2><ul class='ticks'>"
          "<li>☐ All seven bathroom devices at their heights; the fan housing and the light’s 24 cu in ceiling box in.</li>"
          "<li>☐ The WashTower outlet still at 18″; the closet light untouched.</li></ul>"
          "<h2>Lights</h2><ul class='ticks'>"
          "<li>☐ Every room light and switch box in; a white wire in every switch box; each room’s feed coiled at the light box above the panel, labelled.</li></ul>"
          "<h2>Attic</h2><ul class='ticks'>"
          "<li>☐ JB-COMMON holds four labelled cables, JB-BATH three, JB-LAUNDRY one, all capped, covers on.</li>"
          "<li>☐ Guard strips in place; no screws in the roof deck; top-plate holes sealed with fire caulk.</li>"
          "<li>☐ The bedroom closet ceiling stays open: the low-voltage cable is coiled at its left side and up into the attic.</li>"
          "<li>☐ Nothing is connected to the panel.</li></ul>"
          "<h2>Photos (requested)</h2><p>A photo of every open wall and ceiling with a tape in the shot, before it closes.</p>"
          "</div>")

    S.add("g-owner", '<div class="endpage" id="owner-list"><p class="part-name">Whole-unit electrical · Guided Plan · End</p>'
          "<h1>Ask the owner</h1><p>Still open. Build what every option shares; ask before the step each one changes.</p>"
          "<h2>Before Part 5: room lights</h2><ul>"
          "<li><b>Switch in each room</b>: a plain dimmer, or a switch that turns the light off when the room is empty. Suggested: plain dimmers in the dining room, living room and bedroom; plain switches in the hallway.</li>"
          "<li><b>Hallway</b>: a switch at each end, or one. Suggested: one at each end, as now.</li>"
          "<li><b>Light fittings</b> in each room. Every option uses the same box at the old spot. Nothing here waits on them.</li></ul>"
          "<h2>Hallway</h2><ul>"
          "<li><b>The old box at switch height</b> on the wall facing the bathroom: keep it for a switch, or patch over. Suggested: leave it as found until the hallway switches are decided. Never patch over it until every wire in it is proven dead and pulled out.</li></ul>"
          "<h2>Bathroom</h2><ul>"
          "<li><b>The toilet outlet plate</b> (Part 3): on its side at 13″, or standing up at 14″. Both clear the wainscot bead. Suggested: on its side, like the room outlets.</li></ul>"
          "<h2>Bedroom closet</h2><ul>"
          "<li><b>The low-voltage cable</b> coiled in the closet: what it will serve. Suggested: a labelled spare for now. The ceiling stays open after it is in, until the new hallway hatch is in and the furnace no longer needs the opening.</li></ul>""<h2>Not on these pages</h2><ul>""<li><b>Breaker 10</b> (attic service outlet): HVAC contractor or this crew. Suggested: HVAC contractor.</li>""<li><b>A fourth outlet</b> in a room: only if the electrician says a wall needs one.</li></ul>"
          "</div>")
    return page("Whole-unit electrical · Guided Plan", (HERE / "guided.css").read_text() + GUIDED_EXTRA_CSS, S,
                '<nav class="editionbar" aria-label="Editions"><a href="diy-en.pdf">PDF</a> · <a href="builder-en.html">Builder Plan</a> · <a href="../kitchen-electrical/diy-en.html">Kitchen electrical R14.2</a></nav>', pdf="diy-en.pdf")


GUIDED_EXTRA_CSS = """
.endpage ul.ticks{list-style:none;padding-left:0}
.call{background:#fff8ec;border-top:3px solid #a8701f}
.call .call-tag{margin:0 0 2px;font-size:13px;font-weight:750;letter-spacing:.04em;color:#8a5a1c}
.call h2{font-size:20px}
.call p{margin:5px 0}
@media print{.call{display:block;break-inside:avoid;padding-top:8px}.call .call-tag{font-size:9pt}.call h2{font-size:13.5pt}.call p{font-size:10.5pt;margin:2px 0}
.endpage figure svg{max-height:3.1in;width:auto;margin:0 auto}
.action.wideact{display:block}.action.wideact figure{margin-top:6px}.action.wideact figure svg{max-height:5.4in}}
"""


def page(title, css, S: Sheets, bar, pdf=""):
    bar = bar.replace("</nav>", ' · <button type="button" onclick="u4PrintPart()">Print this part</button></nav>')
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{esc(title)}</title><style>{css}{PRINT_CSS}</style><body data-pdf=\"{pdf}\">{bar}<main>{''.join(S.items)}</main>{PRINT_JS}</body></html>\n")


PRINT_CSS = '.editionbar a,.editionbar button{min-height:44px;display:inline-flex;align-items:center;padding:0 8px}.editionbar button{font:inherit;border:1px solid #9bb3ae;border-radius:6px;background:#fff;color:inherit;cursor:pointer}.u4-wholeplan{display:none}@media print{#p0-a1 svg{max-height:4.2in;width:auto;max-width:100%;display:block;margin:0 auto}.u4-noprint{display:none!important}.u4-wholeplan{display:block;font-size:10pt;margin:0 0 6px}}'
PRINT_JS = "<script>\n/* Print follows the screen: the print button, and Cmd+P once you have scrolled into a part, print only that part, with a line pointing to the whole plan PDF. At the top of the page (and in the plain-Chrome PDF build) the whole plan prints. */\n(function(){\n function key(id){var m=/^g-(part\\d+|owner)/.exec(id);return m?m[1]:id;}\n function current(){var y=window.scrollY+120,cur=null;document.querySelectorAll('main>section').forEach(function(e){if(e.offsetTop<=y)cur=e;});return cur;}\n function scope(force){\n  if(!force&&window.scrollY<40)return;\n  var cur=current();if(!cur)return;var k=key(cur.id),first=null;\n  document.querySelectorAll('main>section').forEach(function(e){if(key(e.id)!==k)e.classList.add('u4-noprint');else if(!first)first=e;});\n  if(first){var d=document.createElement('p');d.className='u4-wholeplan';d.textContent='This part only. Whole plan: '+document.body.dataset.pdf;first.insertBefore(d,first.firstChild);}\n }\n function clear(){document.querySelectorAll('.u4-noprint').forEach(function(e){e.classList.remove('u4-noprint');});document.querySelectorAll('.u4-wholeplan').forEach(function(e){e.remove();});}\n window.addEventListener('beforeprint',function(){scope(false);});\n window.addEventListener('afterprint',clear);\n window.u4PrintPart=function(){clear();scope(true);window.print();setTimeout(clear,500);};\n})();\n</script>"


# ---------------------------------------------------------------------------------------------
# Builder Plan
# ---------------------------------------------------------------------------------------------
def table(head, rows, cls=""):
    h = "".join(f"<th>{esc(x)}</th>" for x in head)
    body = []
    for r in rows:
        cells = [f'<th scope="row">{r[0]}</th>'] + [f"<td>{c}</td>" for c in r[1:]]
        body.append("<tr>" + "".join(cells) + "</tr>")
    c = f' class="{cls}"' if cls else ""
    return f"<table{c}><thead><tr>{h}</tr></thead><tbody>{''.join(body)}</tbody></table>"


def bsheet(S, sid, title, intro, body):
    S.add(sid, f"<h1>{esc(title)}</h1><p class=\"intro\">{intro}</p>{body}", "go")


def builder() -> str:
    S = Sheets(B_FOOT)
    Y12 = wire("yellow")
    W14 = wire("white")

    # B1: Part 0
    v = View(-6, -14, 514, 306, W=720, pad=14)
    o = plan(v, label_rooms=("bath", "laundry", "bedroom", "hall", "dining", "living", "landing"),
             outlets=[x[0] for x in OUTLETS], legs=LEGS[11] + LEGS[12],
             boxes=("JB-COMMON", "JB-BATH", "JB-LAUNDRY", "light", "conduitA"), bath=True, laundry=True, lights=True,
             later=[(BOXES["JB-COMMON"]["xy"], CONDUIT_A_BOX), (BOXES["JB-BATH"]["xy"], (BOXES["JB-BATH"]["xy"][0], 142)),
                    (BOXES["JB-LAUNDRY"]["xy"], (BOXES["JB-LAUNDRY"]["xy"][0], 142))],
             attic=False, fs=11, room_fs=12, label="Whole unit from above, north up: room devices, attic boxes and runs",
             ids_offset={"B1": (8, 20, "start"), "B2": (0, 20, "middle"), "B3": (-8, -9, "end"), "LN-1": (10, 18, "start"),
                         "LS-W": (-8, -10, "end"), "LS-E": (0, -10, "middle"), "O-1": (-10, 18, "end"), "H1": (6, -8, "start"),
                         "O-2": (-8, -10, "end"), "O-3": (0, -10, "middle")})
    tags = [
        t(v.X(285) + 10, v.Y(142) + 22, "JB-COMMON (attic)", "tag", "start", f' style="fill:{LATER}"'),
        t(v.X(250), v.Y(14), "JB-BATH", "tag", "middle", f' style="fill:{LATER}"'),
        t(v.X(250), v.Y(14) + 11, "(attic)", "tag", "middle", f' style="fill:{LATER}"'),
        t(v.X(258), v.Y(104), "JB-LAUNDRY", "tag", "end", f' style="fill:{LATER}"'),
        t(v.X(258), v.Y(104) + 12, "(attic)", "tag", "end", f' style="fill:{LATER}"'),
        t(v.X(152) + 10, v.Y(194), "light box", "tag", "start", f' style="fill:{LATER}"'),
        t(v.X(152) + 10, v.Y(194) + 12, "(R14.2)", "tag", "start", f' style="fill:{LATER}"'),
        t(v.X(147) - 8, v.Y(236), "JB-CONDUIT-A", "tag", "end", f' style="fill:{LATER}"'),
        t(v.X(147) - 8, v.Y(236) + 12, "(R14.2)", "tag", "end", f' style="fill:{LATER}"'),
        north(v, x=v.W - 30, y=v.H - 56),
    ]
    p0 = close_plan(o, v, tags)
    bsheet(S, "b-part0", "Part 0 · Start here",
           "Rooms outside the kitchen: breakers 8 and 11 to 14, Stage 2. Every room run goes now to its own attic ceiling box, capped and labelled; nothing for 11 to 14 connects to the Dining Subpanel now. The kitchen, the Dining Subpanel layout, the four conduits and the box row above the panel are in Kitchen electrical R14.2, Part 1 (not redrawn here). Heights are above the finished floor; where only the subfloor is down, add the finish build-up (about 3/4″, confirm) and mark the finished-floor line first. No work here cuts the stair-landing ceiling (that cut stays on hold) or opens a new hole in the wall to the landing: the hallway switch by the front door reuses its old opening.",
           f'<figure class="fig-full fp12">{p0}<figcaption>Teal: breaker 11 and 12 runs now (up and over through the attic, drawn in plan). Dashed brown: later, Romex from the ceiling boxes to JB-CONDUIT-A along the cable line above the hallway and dining wall. Squares: outlets and switches; circles: ceiling lights; dashed squares: attic boxes. Modeled positions from the room survey; outlet stations and attic box spots are set on site. Equal horizontal and vertical scale.</figcaption></figure>'
           + table(["Part", "Work", "Breaker", "Sheet"], [
               ("0", "Start here; schedule", "8, 11 to 14", "1, 2"),
               ("1", "Living room 3 and bedroom 3 outlets", "11", "3"),
               ("2", "Dining room 3 outlets and the hallway outlet", "12", "4"),
               ("3", "Bathroom devices", "13", "5"),
               ("4", "Laundry closet WashTower outlet", "14", "6"),
               ("5", "Room lights", "8", "6"),
               ("6", "Attic ceiling boxes and guard strips", "11 to 14", "7"),
               ("7", "Before close-in; takeoff", "all", "8"),
               ("8", "Later hookup (Builder only)", "11 to 14, 8", "9"),
               ("", "Open decisions", "", "10"),
           ]))

    # B2: schedule
    rows = [
        ("8", "LT · lights", "15 A · AFCI BRN115AFCS (kitchen breaker)", f"{W14}", "All lights but the bathroom and the laundry closet. Kitchen lights now (R14.2, Part 5); dining, living, bedroom and hallway lights wired now, each room’s feed coiled at the light box above the panel; they join 8 there later, no conduit."),
        ("11", "ROOMS-A", "20 A · AFCI BRN120AFCS", f"{Y12}", "Living room 3 (LS-W, LS-E, LN-1) and bedroom 3 (B1, B2, B3), daisy-chained in two legs; capped in JB-COMMON now."),
        ("12", "ROOMS-B", "20 A · AFCI BRN120AFCS", f"{Y12}", "Dining room 3 (O-1, O-2, O-3) and the hallway outlet H1, on the wall opposite the bathroom; the panel wall stays clear of outlets; capped in JB-COMMON now."),
        ("13", "BATH", "20 A · BR120, GFCI outlets at the wall", f"{Y12}", "Bathroom devices only: V1, T1, BSW, B20-L, B20-R, BLT, BFAN; capped in JB-BATH now."),
        ("14", "LAUN", "20 A · AFCI/GFCI dual function BRN120A1CS", f"{Y12}", "LG WKG101HVA WashTower (<a href='../../documents/manuals/LG-WKG101HVA-Builder-Spec-Sheet.pdf'>builder spec sheet</a>, <a href='../../documents/manuals/LG-WKG101HVA-Installation-Manual.pdf'>install manual</a>) (gas): washer 120 V 10 A and dryer 120 V 15 A, two 3-prong cords, outlet within 60″ (LG builder spec sheet). Plain 20 A TR duplex, roughed in at 18″, back of the closet, east wall; no GFCI outlet behind the unit: the breaker gives the GFCI protection and its reset is at the panel. Capped in JB-LAUNDRY now."),
    ]
    bsheet(S, "b-schedule", "Part 0 · Schedule for this plan",
           "The Dining Subpanel (Eaton BRP20L125G, <a href='../../documents/manuals/Eaton-BRP20L125G-Spec-Sheet.pdf'>spec sheet</a>, 20 spaces, box centre 65″ above the floor, Dining west wall) and spaces 1 to 7, 9, 10 and 15 to 20 are in Kitchen electrical R14.2, Part 1. This sheet carries the five circuits this plan wires.",
           table(["Space", "Name", "Breaker", "Cable", "Serves; now"], rows)
           + '<div class="two even"><div><h2>Stage 2: now and later</h2><ul>'
             "<li><b>Now</b>: Romex from each room up to its circuit’s own metal attic ceiling box (JB-COMMON for 11 and 12, JB-BATH, JB-LAUNDRY), conductors capped one by one, each cable labelled; covers on. Nothing for 11 to 14 lands in the panel; all four conduits stay empty.</li>"
             "<li><b>Later</b> (Part 8): Romex from each ceiling box to JB-CONDUIT-A above the panel, spliced there to #12 THHN with one green #12 ground, down conduit A (1″ EMT, out the south side of the panel) to the breakers.</li>"
             "<li>Old circuits retire, except the existing laundry-closet light circuit and the existing smoke-alarm wiring (two alarms, no breaker space).</li>"
             "</ul></div><div><h2>Code basis (2025 CEC, NEC 2023 base)</h2><ul>"
             "<li>AFCI: 210.12(B) dwelling units (2023 numbering; (A) is the means of protection) for 11, 12 and 14 (living, dining, bedroom, hallway, laundry areas); 13 bathroom is outside it. Extended or modified circuits: 210.12(E).</li>"
             "<li>GFCI: 210.8(A)(1) bathroom, at V1 and T1 (LINE only; BFAN on V1 LOAD); 210.8(A) laundry areas, by the dual-function breaker on 14 (reset readily accessible at the panel). Receptacles outside the tub zone: 406.9(C).</li>"
             "<li>20 A bathroom circuit: 210.11(C)(3); laundry: 210.11(C)(2), 210.52(F).</li>"
             "<li>Tamper-resistant outlets: 406.12. Outlet spacing: 210.52(A) rooms, 210.52(D) bathroom basin (V1), 210.52(H) hallway (H1); the electrician confirms each room’s wall spacing with the owner’s three outlets per room.</li>"
             "<li>Neutral at every switch box: 404.2(C). Lutron MS-VPS2H: neutral present, so the green sleeve comes off and its white lead goes to neutral (Lutron spec submittal 369666; 404.22).</li>"
             "<li>Lighting controls: Title 24 Part 6 §160.5(a) (multifamily dwelling units; §150.0(k) is single-family): habitable-room lights on a dimmer or a vacancy sensor; bathroom and laundry at least one light on a vacancy sensor.</li>"
             "</ul></div></div>")

    # B3: Part 1
    def out_rows(ids, starts):
        rows = []
        for i in ids:
            _, c, room, wall, x, y = OUT[i]
            rows.append((i, wall, starts[i], "Horizontal; centre 2″ above the baseboard top" if i != "B3" else "Horizontal; the existing baseboard opening, as found",
                         "Old-work plastic, 20 cu in or more" if i != "B3" else "New old-work plastic, 20 cu in or more, in the old opening",
                         "Attic drill-down or local opening with patch" if i != "B3" else "Fish new 12/2 into the reused spot"))
        return rows

    starts11 = {"B3": "The existing baseboard opening (tape it)", "B1": "14 1/16″ east of the closet-niche opening (Wall A, 122 1/8″)",
                "B2": "14 1/16″ short of the east end of Wall A (108 1/16″ from the niche opening)",
                "LN-1": "Middle of the north wall, about 70″ east of the hallway casing; not in B3’s stud bay", "LS-W": "Middle of the clear wall west of the fireplace (wall 170″ taped)",
                "LS-E": "Middle of the clear wall east of the fireplace"}
    v1 = View(272, -14, 514, 306, W=520, pad=12)
    o = plan(v1, focus=("bedroom", "living", "closet"), label_rooms=("bedroom", "living"), outlets=["B1", "B2", "B3", "LN-1", "LS-W", "LS-E"],
             legs=LEGS[11], boxes=("JB-COMMON",), fs=12, label="Breaker 11 from above",
             ids_offset={"B1": (8, 22, "start"), "B2": (0, 22, "middle"), "B3": (-10, -9, "end"), "LN-1": (12, 20, "start"),
                         "LS-W": (-10, -10, "end"), "LS-E": (0, -10, "middle")})
    fpx = v1.X(398.5)
    f11 = close_plan(o, v1, [f'<rect x="{fpx - 31.5 * v1.s / 2}" y="{v1.Y(297.75) - 9}" width="{31.5 * v1.s}" height="9" fill="#e3d5c3" stroke="#8c7444"/>',
                             t(fpx, v1.Y(297.75) - 14, "fireplace", "tag"),
                             t(v1.X(296), v1.Y(142) + 22, "JB-COMMON", "tag", "start", f' style="fill:{LATER}"'),
                             north(v1, x=v1.W - 28, y=8)])
    l11 = [leg_lengths(BOXES["JB-COMMON"]["xy"], ids) for _, ids in LEGS[11]]
    bsheet(S, "b-part1", "Part 1 · Breaker 11: living room and bedroom",
           f"Six outlets, two legs, both capped in JB-COMMON. Bedroom leg JB-COMMON, B3, B1, B2 (hops about {', '.join(str(x) for x in l11[0])} ft); living leg JB-COMMON, LN-1, LS-W, LS-E (hops about {', '.join(str(x) for x in l11[1])} ft). Each hop goes up through the top plate, across the attic and down; no cable runs horizontally inside a closed wall.",
           f'<div class="two"><figure class="fp18">{f11}<figcaption>Modeled positions; stations OPEN, taped on site. Equal horizontal and vertical scale.</figcaption></figure><figure>{chain_svg("JB-COMMON", LEGS[11], W=360, fs=14, label="Breaker 11 run picture")}<figcaption>Run picture: daisy chain through the attic.</figcaption></figure></div>'
           + table(["Outlet", "Wall", "Station start (OPEN ____″)", "Height and orientation", "Box", "Access"], out_rows(["B3", "B1", "B2", "LN-1", "LS-W", "LS-E"], starts11))
           + '<p class="legend">Walls are lath and plaster, closed; no conduit in any wall; no box in the 33″ pocket-door cavities of the dining and living wall. Access is chosen per location; neither method is preferred. Reuse an existing opening where it suits; unused old openings are marked “patch over”. Cover plate checked at 4 1/2″ by 2 3/4″ horizontal: 5/8″ clear above and below in the 4″ band. B1 and B2 mirror about the middle of Wall A. B3: the old box comes out once its wires test dead. Top plates: listed fire caulk, three cables at most per hole (Part 6). Access: a weighted string from a top-plate pilot hole; where it stops, open at the block.</p>')

    starts12 = {"O-1": "Middle of the dining north wall, about 73 3/8″ from the NW corner; one stud bay or more from H1",
                "O-2": "Middle of the clear pier west of the hutch", "O-3": "Middle of the clear pier east of the hutch",
                "H1": "Hallway wall opposite the bathroom, straight across from the door centre; original hallway baseboard kept"}
    v2 = View(140, 50, 300, 306, W=420, pad=12)
    o = plan(v2, focus=("dining", "hall"), label_rooms=("dining", "hall"), outlets=["O-1", "O-2", "O-3", "H1"], legs=LEGS[12],
             boxes=("JB-COMMON",), fs=12, label="Breaker 12 from above",
             ids_offset={"O-1": (-8, 22, "end"), "H1": (6, -8, "start"), "O-2": (-8, -10, "end"), "O-3": (0, -10, "middle")})
    hx0, hx1 = v2.X(190), v2.X(252)
    f12 = close_plan(o, v2, [f'<rect x="{hx0}" y="{v2.Y(297.75) - 10}" width="{hx1 - hx0}" height="10" fill="#e3d5c3" stroke="#8c7444"/>',
                             t((hx0 + hx1) / 2, v2.Y(297.75) - 15, "hutch", "tag"),
                             t(v2.X(285) - 8, v2.Y(142) + 22, "JB-COMMON", "tag", "end", f' style="fill:{LATER}"'),
                             north(v2, x=v2.W - 28, y=8)])
    l12 = [leg_lengths(BOXES["JB-COMMON"]["xy"], ids) for _, ids in LEGS[12]]
    bsheet(S, "b-part2", "Part 2 · Breaker 12: dining room and hallway",
           f"Four outlets, two legs, both capped in JB-COMMON. Dining leg JB-COMMON, O-1, O-2, O-3 (hops about {', '.join(str(x) for x in l12[0])} ft); hallway leg JB-COMMON, H1 (about {l12[1][0]} ft). The Dining Subpanel wall stays clear of outlets (the owner’s rule). Top plates: fire caulk and cables per hole as Part 1.",
           f'<div class="two"><figure class="fp19">{f12}<figcaption>O-1 and H1 sit on the two faces of the same wall: keep them in different stud bays.</figcaption></figure><figure>{chain_svg("JB-COMMON", LEGS[12], W=360, fs=14, label="Breaker 12 run picture")}<figcaption>Run picture.</figcaption></figure></div>'
           + table(["Outlet", "Wall", "Station start (OPEN ____″)", "Height and orientation", "Box", "Access"], out_rows(["O-1", "O-2", "O-3", "H1"], starts12))
           + '<p class="legend">H1 moved from the bathroom wall to the wall opposite; the bathroom plan (R6) no longer carries it. The existing box at switch height on this hallway wall is on hold (open decision 5): it is never covered while any conductor in it is live or unproven (314.29).</p>')

    # B5: Part 3 bathroom
    vb = View(200, -8, 286, 96, W=380, pad=14)
    o = plan(vb, focus=("bath",), bath=True, boxes=("JB-BATH",), fs=12, label="Bathroom from above")
    labs = {"V1": (10, 4, "start"), "B20-L": (10, 4, "start"), "B20-R": (10, 4, "start"), "T1": (-10, 4, "end"),
            "BSW": (-9, 4, "end"), "BLT": (0, 20, "middle"), "BFAN": (10, 4, "start")}
    ex = [t(vb.X(x) + labs[d][0], vb.Y(y) + labs[d][1], d + WORD.get(d, ""), "label", labs[d][2]) for d, _, _, x, y, _, _ in BATH]
    ex.append(t(vb.X(262), vb.Y(30) + 20, "JB-BATH (attic)", "tag", extra=f' style="fill:{LATER}"'))
    fb = close_plan(o, vb, ex)
    brows = [(d, name, wall, st, inch(h) if h != CEIL else "ceiling") for d, name, wall, x, y, h, st in BATH]
    bsheet(S, "b-part3", "Part 3 · Breaker 13: bathroom",
           "Bathroom devices only; walls and ceiling open. Three cables up to JB-BATH (V1, T1, BSW), capped. In the room: V1 LOAD to BFAN (fan stays on GFCI protection whatever the switches do); BSW gang 1 Lutron MS-VPS2H vacancy switch to BLT; BSW gang 2 Decora switch to B20-R, then B20-L. All runs yellow 12/2. Full device detail: Bathroom electrical plan R6, sheets BE-01 to BE-04.",
           f'<div class="two"><figure class="fp14">{fb}<figcaption>Origins: SW door casing on the west wall (stations north), north tub back wall on the east wall and ceiling (stations south), SE and SW corners on the south wall.</figcaption></figure><div>'
           + table(["Device", "What", "Wall", "Station", "Height"], brows)
           + "<ul><li>V1, T1: 20 A self-test TR GFCI outlets (Leviton GFTR2-W, <a href='../../documents/manuals/Leviton-GFTR2-Slim-GFCI-Spec-Sheet.pdf'>spec</a>, <a href='../../documents/manuals/Leviton-GFTR2-GFTR1-Installation-Instructions.pdf'>instructions</a>), LINE only. Boxes: V1 and T1 deep 1-gang, 22 cu in or more (V1 with a 1/2″ ring); BSW deep 2-gang, 32 cu in or more; all plastic. T1 already roughed in: face flush with 1 5/8″ furring plus 1/2″ board. T1 plate OPEN (decision 4): vertical at 13″ clears the 10 11/16″ bead by 1/16″; A horizontal at 13″ (15/16″ clear) or B vertical at 14″ (1 1/16″).</li><li>Facing the west wall: B20-R on your left (door side), B20-L on your right (tub side), the bathroom plan’s names.</li><li>BLT on a 24 cu in ceiling fixture box (Southwire MSBFAN, <a href='../../documents/manuals/Southwire-MSBFAN-Fan-Fixture-Box-Spec-Sheet.pdf'>spec</a>); BLT fixture model not chosen yet. B20 sconces AllModern W009505111 (<a href='../../documents/manuals/AllModern-W009505111-Evelien-Sconce-Spec-Reference.pdf'>spec</a>) on plastic fixture boxes of 15 1/2 cu in or more; BSW gang 1 Lutron MS-VPS2H (<a href='../../documents/manuals/Lutron-MS-OPS2-MS-VPS2-Vacancy-Switch-Spec-Sheet.pdf'>spec</a>): green sleeve off, white lead to the neutral connector.</li><li>BFAN Panasonic FV-0511VQC1 (<a href='../../documents/manuals/Panasonic-FV-0511VQC1-Installation-Manual.pdf'>install manual</a>), over the tub, on V1 LOAD.</li><li>Heights from the finished tile floor; mark it on the wall before the tile is down. Fire caulk at the V1, T1 and BSW top-plate holes.</li></ul></div></div>")

    # B6: Part 4 + Part 5
    LR = light_runs()
    lpats = []
    for name, lxy, sws in LIGHTS:
        r = LR[name]
        if name != "Hallway":
            lpats.append((name, "1", "Old ceiling spot, middle of the room", f"feed about {r['feed']} ft; switch to light about {r['room']} ft"))
        else:
            lpats.append((name, "A: 2 (as now); B: 1", "Two old ceiling spots", f"feed to switch 1 about {r['feed']} ft. A: 14/3 switch 1 to switch 2 via the attic about {r['w143']} ft, 14/2 switch 2 to light 2 to light 1 about {r['room']} ft. B: 14/2 switch 1 to light 1 to light 2 about {r['roomB']} ft"))
    bsheet(S, "b-part4-5", "Parts 4 and 5 · Breaker 14 laundry; breaker 8 room lights",
           "Part 4: the LG WKG101HVA WashTower (<a href='../../documents/manuals/LG-WKG101HVA-Builder-Spec-Sheet.pdf'>builder spec sheet</a>) duplex is already roughed in at 18″, all the way at the back of the closet on the east wall; one yellow 12/2 up to JB-LAUNDRY, capped. The laundry-closet light stays on its existing circuit, untouched. The WashTower nameplate is checked against breaker 14 and the outlet at delivery (the electrician; the LG builder spec sheet already gives washer 10 A and dryer 15 A at 120 V). Fire caulk the top-plate hole.",
           '<h2>Part 5 · Room lights on breaker 8</h2><div class="two"><div>'
           "<p>Every light but the bathroom and the laundry closet is on 8. Kitchen lights are live in Stage 1 (R14.2, Part 5); the dining, living, bedroom and hallway lights are re-fed now at their old spots and join 8 at the light box above the panel later, no conduit. Recommended pattern (the kitchen’s): attic, down to the switch box, back up to the light; one feed per room through the attic to the light box, coiled beside it, capped, labelled.</p>"
           + table(["Room", "Switches", "Light", "Feed, plan length"], lpats)
           + "<p class=\"legend\">White 14/2 on a 15 A circuit. Hallway A: the feed lands in switch 1, 14/3 (two travellers and the neutral) goes up, across the attic and down to switch 2, and 14/2 leaves switch 2 for the lights, so both boxes carry a neutral (404.2(C)); a vacancy sensor there needs a multi-location model (MS-VPS5M with a companion), not the single-pole MS-VPS2H. Switch boxes: old-work plastic, 20 cu in or more, in the old openings; the old boxes come out once their wires test dead (switch 1 in A: 14/2 + 14/3, five #14 at 2, yoke 4, ground 2: 16). Fire caulk every top-plate hole. Light box above the panel: 4-11/16″ square, 2-1/8″ deep (42 cu in); with the about four room feeds 12 #14 at 2 cu in, 3 for six grounds, 2 for clamps: 29 of 42 cu in (R14.2). Switch type, hallway switching and fittings are open (decision 1).</p>"
           f"</div><figure>{light_pattern_svg(W=360, fs=14)}<figcaption>One room, side section.</figcaption></figure></div>")

    # B7: Part 6 attic
    va = View(60, -6, 340, 250, W=620, pad=12)
    o = plan(va, attic=True, guard=True, boxes=("JB-COMMON", "JB-BATH", "JB-LAUNDRY", "light", "conduitA"), fs=11, kitchen_note=False,
             panel=False, label="Attic plan: hatch, walkway, cable line, boxes",
             later=[(BOXES["JB-COMMON"]["xy"], CONDUIT_A_BOX), (BOXES["JB-BATH"]["xy"], (BOXES["JB-BATH"]["xy"][0], 142)),
                    (BOXES["JB-LAUNDRY"]["xy"], (BOXES["JB-LAUNDRY"]["xy"][0], 142))])
    fa = close_plan(o, va, [t(va.X(112), va.Y(56) - 8, "hatch 24″ by 36″", "label"),
                            t(va.X(285) - 6, va.Y(142) + 22, "JB-COMMON", "label", "end"),
                            t(va.X(152) + 12, va.Y(200), "light box", "label", "start"),
                            t(va.X(243), va.Y(30) - 12, "JB-BATH", "label", "middle"),
                            t(va.X(226), va.Y(142) - 8, "cable line (spine)", "small"),
                            t(va.X(297), va.Y(104), "JB-LAUNDRY", "label", "middle"),
                            t(va.X(152) + 12, va.Y(230), "JB-CONDUIT-A", "label", "start"),
                            t(va.X(180), va.Y(110), "walkway to the furnace", "small", "start"),
                            north(va, x=va.W - 28, y=va.H - 54)])
    box_rows = []
    for b, d in BOXES.items():
        box_rows.append((b, d["size"], d["circuits"], d["cables"], f"{fr(d['fill'], 8)} of {fr(d['vol'], 8)}"))
    bsheet(S, "b-part6", "Part 6 · Attic ceiling boxes and guard strips",
           "Each room circuit’s own metal ceiling box, set now, along the cable line above the hallway and dining wall (spots set on site; modeled spots shown). Every box metal, bonded (ground pigtail to the green screw, joined with the cable grounds), cables through clamps or NM connectors, labelled cover, above the insulation and reachable without cutting a ceiling (314.29), mounted on framing 1 1/2″ or more below the roof deck, never screwed into the roof deck (flat roof).",
           f'<figure class="fig-mid fp15">{fa}<figcaption>Shaded: 6 ft around the hatch. Dashed brown: later Romex to JB-CONDUIT-A. Attic clear height 66″.</figcaption></figure>'
           + table(["Box", "Metal box", "Circuits", "Cables (planned, recount on site)", "Fill, cu in"], box_rows)
           + '<p class="legend">Fill by 314.16: #12 at 2 1/4 cu in per conductor, cable clamps count once, grounds one allowance for up to four and a quarter more for each past four. JB-COMMON: 12 conductors 27, grounds 3 3/8, clamps 2 1/4: 32 5/8. JB-BATH: 8 conductors 18, grounds 2 1/4, clamps 2 1/4: 22 1/2. JB-LAUNDRY: 4 conductors 9, grounds 2 1/4, clamps 2 1/4: 13 1/2. A box that ends up with more cables goes up a size. Guard strips (334.23, by 320.23(A)): 1×2 on both sides of any cable across joist tops within 6 ft of the hatch, the walkway or a box approach; flat (3/4″) for one cable, on edge (1 1/2″) where cables cross; screwed into joists only. Listed fire caulk (firestop sealant) at every top-plate hole into the attic, whatever the wall access, three cables at most per hole. JB-LAUNDRY: 4″ square by 2-1/8″ is 30.3 cu in in Table 314.16(A), printed 30 1/4 (rounded down). Capping now: Wago 221-412 lever connectors (<a href="../../documents/manuals/Wago-221-Series-Datasheet.pdf">datasheet</a>), one per conductor; no twist-on caps. Support 334.30; bored holes 300.4.</p>')

    # B8: Part 7 + takeoff
    l11 = sum(sum(x) for x in [leg_lengths(BOXES["JB-COMMON"]["xy"], ids) for _, ids in LEGS[11]])
    l12 = sum(sum(x) for x in [leg_lengths(BOXES["JB-COMMON"]["xy"], ids) for _, ids in LEGS[12]])
    l14 = feet(manhattan(LAUN, BOXES["JB-LAUNDRY"]["xy"]) + drop(18) + 18)
    l13 = L13
    later_runs = {b: feet(manhattan(BOXES[b]["xy"], CONDUIT_A_BOX) + 36) for b in BOXES}
    yellow_now = l11 + l12 + l13 + l14
    LR8 = light_runs()
    w14_now = sum(r["feed"] + r["room"] for r in LR8.values())
    take = [
        ("11", Y12, "JB-COMMON to the bedroom and living outlets", f"about {l11} ft"),
        ("12", Y12, "JB-COMMON to the dining outlets and H1", f"about {l12} ft"),
        ("13", Y12, "Bathroom R6 runs: " + ", ".join(f"{a} {n}" for a, n in BATH_RUNS), f"about {l13} ft"),
        ("14", Y12, "JB-LAUNDRY to the WashTower outlet", f"about {l14} ft"),
        ("Total, now", "", "Yellow 12/2", f"about {yellow_now} ft; with 15% waste {math.ceil(yellow_now * 1.15)} ft"),
        ("8", W14, "Four rooms, switches, lights and feeds (hallway option A)", f"about {w14_now} ft; with 15% waste {math.ceil(w14_now * 1.15)} ft. White 14/3 between the hallway switches about {LR8['Hallway']['w143']} ft"),
        ("Later", Y12, "Ceiling boxes to JB-CONDUIT-A: JB-COMMON 2 runs, JB-BATH 1, JB-LAUNDRY 1",
         f"about {2 * later_runs['JB-COMMON'] + later_runs['JB-BATH'] + later_runs['JB-LAUNDRY']} ft"),
    ]
    parts = [
        ("Outlet boxes", "10 old-work plastic, 20 cu in or more (B3 too, in its old opening)"),
        ("Outlets", "10 TR duplex, 20 A circuit; 2 bathroom 20 A self-test TR GFCI (V1, T1); laundry: the plain TR duplex already in"),
        ("Bathroom", "V1 and T1 deep 1-gang plastic, 22 cu in or more (T1 already in); deep 2-gang plastic, 32 cu in or more (BSW); 1/2″ rings for V1 and BSW; Lutron MS-VPS2H; Decora switch; 24 cu in ceiling fixture box; 2 plastic sconce boxes"),
        ("Switch boxes", "5 old-work plastic, 20 cu in or more (dining, living, bedroom, hallway 2; 4 with hallway B)"),
        ("Attic boxes", "2 metal 4-11/16″ square by 2-1/8″ with covers; 1 metal 4″ square from the owner’s stock; clamps or NM connectors; ground pigtails"),
        ("Capping now", "221-412, one per conductor end (hot and neutral): 8 cables in the attic boxes and the 4 light feeds, 24"),
        ("Guard strips", "1×2, count on site; screws for joists; fire caulk for top-plate holes"),
        ("Later, breakers", "2 BRN120AFCS (11, 12), 1 BR120 (13), 1 BRN120A1CS (14)"),
        ("Later, conduit A", "#12 THHN: 2 black, 2 red, 4 white, 1 green, about 10 ft each; marker tape 11 to 14 for each hot and neutral pair"),
        ("Later, lever connectors", "JB-COMMON 4× 221-413, 2× 221-415; JB-BATH 3× 221-415; JB-LAUNDRY 2× 221-412, 1× 221-413; JB-CONDUIT-A 8× 221-412, 2× 221-415; light box 3× 221-415 added; bare #12 and #14 for jumpers"),
    ]
    bsheet(S, "b-part7", "Part 7 · Before close-in; takeoff",
           "Close-in check (trade copy). Every room box horizontal and centred in its band, or B3 in its reused opening; each station written in; access method per outlet noted; openings marked for patch; JB-COMMON 4 cables, JB-BATH 3, JB-LAUNDRY 1, every conductor capped, each cable labelled, covers on and labelled; bathroom boxes at governed heights with the fan housing and the 24 cu in light box set; laundry outlet at 18″ and the closet light untouched; each room light feed coiled at the light box above the panel; guard strips placed; top-plate holes fire-caulked; nothing connected to the panel; bedroom closet ceiling left open (low-voltage cable coiled at its left side and up into the attic; the ceiling closes only once the permanent 24″ by 36″ hallway hatch is in and the furnace no longer needs the opening, bedroom SPEC); requested photos of every open wall and ceiling with a tape in the shot.",
           table(["Circuit", "Cable", "From and to", "Plan length"], take)
           + '<p class="legend">Plan lengths come from the modeled drawing plus drops to each box and 10% for routing; check each against a pull string before cutting.</p>'
           + table(["Part", "Count"], parts, "parts"))

    # B9: Part 8 later hookup
    bsheet(S, "b-part8", "Part 8 · Later hookup (Builder only)",
           "Later, once Stage 1 is complete and the walls are closed. This part is not on the Guided Plan.",
           '<div class="two"><div><h2>Ceiling boxes to the panel</h2><ol>'
           "<li>One Romex per circuit from each ceiling box along the cable line to JB-CONDUIT-A above the panel: 11 and 12 from JB-COMMON, 13 from JB-BATH, 14 from JB-LAUNDRY.</li>"
           "<li>In JB-COMMON each circuit has three cables (two room legs and the run to JB-CONDUIT-A): per circuit one 221-413 for the three hots and one 221-413 for the three neutrals, the two circuits kept apart. Seven grounds (six cables and the box pigtail): two 221-415 joined by a short bare #12 jumper (eight free ports). In JB-BATH: four cables, one 221-415 each for hots, neutrals and grounds (four and the pigtail). In JB-LAUNDRY: two 221-412 (hots, neutrals), one 221-413 (two grounds and the pigtail). Jumpers that stay inside a box add no fill.</li>"
           "<li>In JB-CONDUIT-A (4-11/16″ square, 2-1/8″ deep, 1 1/2″ ring, 71 1/2 cu in): each Romex spliced to #12 THHN, one 221-412 per hot and per neutral (eight); one green #12 ground pulled with them; six grounds (four cables, the green, the box pigtail) on two 221-415 joined by a short bare #12 jumper. Mark each hot and neutral pair 11 to 14 at both ends of the conduit and group them in the panel (200.4(B)). Fill: 4 Romex in and 4 THHN pairs, 16 conductors at 2 1/4: 36; five grounds 2 13/16; clamps 2 1/4: 41 1/16 of 71 1/2.</li>"
           "<li>Down conduit A (1″ EMT, out the south side of the panel, bent up past the south stud) to the breakers: 11 and 12 BRN120AFCS, 13 BR120, 14 BRN120A1CS.</li>"
           "<li>Eight current-carrying #12 THHN in one conduit: 70% adjustment (310.15(C)(1)) on the 90 °C 30 A rating, 21 A, at least the 20 A breakers (240.4(D)).</li>"
           "</ol></div><div><h2>Room lights to breaker 8</h2><ol>"
           "<li>Each room feed coiled at the light box enters it through a clamp. Six cables then meet there (the feed in, the run to the entry switches, four room feeds): six hots, six neutrals, seven grounds with the pigtail. One 5-port connector holds five, so add a second 221-415 to each group, joined to the first by a short #14 jumper (eight free ports each).</li>"
           "<li>Fill: feed in, run to the entry switches and four room feeds, 12 #14 at 2: 24; six grounds 3; clamps 2: 29 of 42 cu in. The electrician confirms the count.</li>"
           "<li>No conduit for the lights.</li></ol>"
           "<h2>Then</h2><ul><li>Label spaces 11 to 14 in the panel; test every AFCI and GFCI; confirm each room outlet and light.</li>"
           "<li>Breaker 14: the electrician checks the WashTower nameplates (washer 10 A, dryer 15 A at 120 V, LG builder spec sheet) against the breaker and the outlet at delivery.</li></ul></div></div>")

    # B10: open decisions
    dec = [
        ("1 · Room lights", "Dining, living, bedroom, hallway: switch type, hallway switching, fittings. Old circuits retire; the old light and switch spots in these four rooms are re-fed on 8.",
         "Per room: plain dimmer, or vacancy switch. Hallway: two switches (3-way) or one. Fittings per room.",
         "Plain dimmers in dining, living and bedroom (no hub, no sensor, like the kitchen); plain switches at both hallway ends, as now (a vacancy switch there needs a two-location model). Every option uses the same boxes and cables, so the rough-in goes ahead.", "Owner"),
        ("2 · Breaker 10", "Attic service outlet.", "HVAC contractor, or our crew.", "HVAC contractor, as the schedule and the HVAC spec now have it (with the attic light).", "Owner"),
        ("3 · Bedroom closet low-voltage cable", "Coiled at the left side of the closet, up into the attic; the closet ceiling stays open after it is in, until the permanent hallway hatch is in and the furnace no longer needs the opening (bedroom SPEC).", "What it serves and where it ends.", "Coil and route it now as a labelled spare; decide its end with the hallway and bedroom lights.", "Owner"),
        ("4 · Toilet outlet plate (T1)", "Bathroom east wall, the box already roughed in, 73 7/16″ from the tub back wall; vertical at 13″ clears the 10 11/16″ lower bead by 1/16″.", "A: horizontal, centre 13″ (15/16″ clear). B: vertical, centre 14″ (1 1/16″ clear). Same cable.", "A, matching the horizontal room outlets.", "Owner"),
        ("5 · Old switch-height box, hallway", "On the hallway wall facing the bathroom.", "Reuse as a hallway switch spot; patch over, only after every conductor in it is disconnected, tested dead and pulled out (314.29).", "Leave it as found until decision 1 is made.", "Owner"),
        ("6 · Outlet spacing", "Three outlets per room (owner).", "Three per room as drawn; a fourth only if a wall needs it.", "Three per room; the electrician confirms the spacing.", "Electrician, then owner"),
    ]
    field = [
        ("Room outlet stations (10)", "Along each named wall in the 4″ band", "Clear stud bay; not in a pocket-door wall; O-1 and H1, LN-1 and B3 in different bays; nothing on the panel wall", "Sheet 3 and 4 starts", "Crew"),
        ("Access per wall box", "Outlets and room-light switches: from the attic down, or a local opening with patch (at the block where one stops the string)", "A weighted string dropped from a top-plate pilot hole; every top-plate hole fire-caulked either way", "Attic where the drop is clear", "Crew"),
        ("Attic box spots", "Along the cable line; above the room", "Reachable without cutting a ceiling; above insulation; 1 1/2″ below the deck; no roof screws", "Modeled spots", "Crew"),
    ]
    bsheet(S, "b-open", "Open decisions",
           "Owner decisions still open, each with its options and one recommendation; none holds up the rough-in. Field decisions are left to the site, inside the limits given.",
           table(["Decision", "What and where", "Options", "Recommended", "Who"], dec)
           + "<h2>Field decisions</h2>"
           + table(["Decision", "Range", "Limits", "Start at", "Who"], field))

    return page("Whole-unit electrical · Builder Plan", (HERE / "builder.css").read_text() + BUILDER_EXTRA_CSS, S,
                '<nav class="editionbar" aria-label="Editions"><a href="builder-en.pdf">PDF</a> · <a href="diy-en.html">Guided Plan</a> · <a href="../kitchen-electrical/builder-en.html">Kitchen electrical R14.2</a></nav>', pdf="builder-en.pdf")


BUILDER_EXTRA_CSS = """
.fp12 svg text{font-size:12px!important}.fp14 svg text{font-size:14px!important}.fp15 svg text{font-size:15px!important}
.fp18 svg text{font-size:18px!important}.fp19 svg text{font-size:19px!important}
.sheet .fig-full svg{max-height:none}
.sheet.go svg text:not(.num-dk):not(.num-in){paint-order:stroke;stroke:#fffefa;stroke-width:2.6px;stroke-linejoin:round}
@media print{.sheet.go .two figure svg{max-height:3.6in}}
@media print{.sheet.go figure.fig-full{max-width:7.4in;margin:4px auto}.sheet.go figure.fig-mid{max-width:5.2in;margin:4px auto}}
"""


def main():
    (PLAN / "diy-en.html").write_text(guided(), encoding="utf-8")
    (PLAN / "builder-en.html").write_text(builder(), encoding="utf-8")
    print("wrote", PLAN / "diy-en.html", PLAN / "builder-en.html")


if __name__ == "__main__":
    main()
