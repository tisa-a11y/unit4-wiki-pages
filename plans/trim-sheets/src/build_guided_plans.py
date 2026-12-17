#!/usr/bin/env python3
"""Build the four 1-page, true-to-scale wall-by-wall Room Trim Guided Plans (HTML + PDF).

Each room's Guided Plan is ONE single page showing the full room wall by wall at
identical 1:1 architectural scale (scale_x == scale_y == S across every wall in the
room), computed directly from plans/trim-sheets/src/data/{living-dining,bedroom,
hallway,unit-plan}.json with minimal text and zero clutter.

Usage:
    python3 -B plans/trim-sheets/src/build_guided_plans.py [--room SLUG] [--pdf]
"""
from __future__ import annotations

import argparse
import html
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

SRC_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SRC_DIR))

from trimdraw import Svg, band_path, fr, inch  # noqa: E402

TRIM_ROOT = SRC_DIR.parent
DATA_DIR = SRC_DIR / "data"

# Unified 1:1 scale across every wall card in every room:
# Every wall card uses an identical viewBox (532 x 362) and S = 2.45 SVG units per inch
# in BOTH X and Y, so 1 inch horizontal == 1 inch vertical == identical pixels on every
# wall on Desktop, Letter Landscape PDF, and 390x844 Mobile.
VB_W = 532
VB_H = 362
S = 2.45

PAL = dict(
    ink="#18262d",
    muted="#556870",
    wall="#fbfcfa",
    frieze="#f2f5f3",
    ret="#7b6b52",
    retfill="#eadcc3",
    frame="#125e73",
    framefill="#d9ecf2",
    railfill="#bfe2ec",
    open="#a35808",
    opensoft="#fdf1df",
    hold="#a8281c",
    holdsoft="#fae6e4",
    border="#c9d8d4",
    outlet="#145680",
    outletfill="#e4f1fa",
)

CHROME = (
    os.environ.get("CHROME")
    or next(
        (
            c
            for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
            + [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chromium-browser", "chrome")]
            if c and pathlib.Path(c).exists()
        ),
        "",
    )
)


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


def load_data() -> dict[str, dict]:
    return {
        "ld": json.loads((DATA_DIR / "living-dining.json").read_text(encoding="utf-8")),
        "bd": json.loads((DATA_DIR / "bedroom.json").read_text(encoding="utf-8")),
        "hw": json.loads((DATA_DIR / "hallway.json").read_text(encoding="utf-8")),
        "unit": json.loads((DATA_DIR / "unit-plan.json").read_text(encoding="utf-8")),
    }


def _add_patterns(g: Svg) -> None:
    p = g.fid
    g.add(
        f'<pattern id="{p}-pockets" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<rect width="8" height="8" fill="{PAL["holdsoft"]}"/>'
        f'<line x1="0" y1="0" x2="0" y2="8" stroke="{PAL["hold"]}" stroke-width="1.4" opacity="0.55"/></pattern>'
    )


def _scale_bar(g: Svg, x0: float, y: float, feet: int = 5) -> None:
    px = feet * 12.0 * S
    g.line(x0, y, x0 + px, y, stroke=PAL["muted"], sw=1.4)
    for ft in range(feet + 1):
        xx = x0 + ft * 12.0 * S
        th = 4.5 if ft in (0, feet) else 2.8
        g.line(xx, y - th, xx, y + th, stroke=PAL["muted"], sw=1.2)
    g.text(x0 + px + 6, y + 4, f"0 to {feet} ft scale", size=11.5, fill=PAL["muted"], weight=700)


def draw_true_scale_wall(
    wall: dict,
    datums: dict,
    fid: str,
    *,
    height_ticks: list[float] | None = None,
    extra_fn=None,
) -> str:
    """Render one wall at exact 1:1 scale S inside fixed viewBox (VB_W x VB_H)."""
    L = float(wall["length"])
    ceil = float(wall.get("ceiling", datums["ceiling"]))
    cl_w = float(wall.get("ctx_left", {}).get("w", 0.0))
    cr_w = float(wall.get("ctx_right", {}).get("w", 0.0))
    total_in = cl_w + L + cr_w

    w_px = total_in * S
    h_px = ceil * S

    # Center wall horizontally (leaving a clean 42px left margin for height ticks)
    left_pad = 42.0
    avail_w = VB_W - left_pad - 12.0
    ox = left_pad + max(0.0, (avail_w - w_px) / 2.0)
    oy_top = 9.0

    X = lambda x_in: ox + (cl_w + x_in) * S
    Y = lambda y_in: oy_top + (ceil - y_in) * S

    g = Svg(VB_W, VB_H, fid, f"{wall.get('plain_name') or wall['sheet']} — 1:1 true-scale elevation")
    _add_patterns(g)

    f_nom = float(datums.get("frame_face_nominal", 1.75))
    base_top = float(wall.get("base_top", datums["base_top"]))
    high_u = float(wall.get("high_under", datums["high_under"]))
    high_face = float(datums.get("high_face_symbol", 2.0))
    default_st = wall.get("frame_status", "locked")

    # Main wall rectangle (data-wall-in / data-ceil-in used by automated 1:1 scale audit)
    g.rect(
        X(-cl_w),
        Y(ceil),
        w_px,
        h_px,
        fill=PAL["wall"],
        stroke=PAL["ink"],
        sw=1.4,
        extra=f'data-wall-box="1" data-total-in="{total_in:.4f}" data-ceil-in="{ceil:.4f}"',
    )
    g.rect(X(-cl_w), Y(ceil), w_px, max(0.0, (ceil - high_u - high_face) * S), fill=PAL["frieze"])
    g.line(X(-cl_w), Y(ceil), X(L + cr_w), Y(ceil), stroke=PAL["ink"], sw=1.3)

    # Left / right context zones (hallway opening, closet niche, window wall extension)
    for side, key in (("L", "ctx_left"), ("R", "ctx_right")):
        cz = wall.get(key)
        if not cz:
            continue
        x_start = -cl_w if side == "L" else L
        xb = X(0) if side == "L" else X(L)
        if not cz.get("plain"):
            g.rect(X(x_start), Y(ceil), cz["w"] * S, h_px, fill="#eef2f0")
        g.line(xb, Y(ceil) - 4, xb, Y(0) + 4, stroke=PAL["open"], sw=1.3, dash="5 3")
        if cz.get("kind") == "niche":
            cx = X(x_start + cz["w"] / 2)
            g.text(cx, Y(64), "Closet", size=12.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(57), "niche", size=12.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(50), "(plain)", size=11.5, fill=PAL["muted"], anchor="middle", halo=True)
        elif cz.get("kind") == "opening":
            cx = X(x_start + cz["w"] / 2)
            g.text(cx, Y(52), "Hall opening", size=12, fill=PAL["muted"], anchor="middle", weight=700, rot=-90, halo=True)

    # Retained baseboard & upper picture rail (cut around openings/built-ins)
    openings = wall.get("openings", [])
    placeholders = wall.get("placeholders", [])
    builtin = wall.get("builtin")
    x_lo = -cl_w if wall.get("ctx_left", {}).get("base_continues", True) else 0.0
    x_hi = L + cr_w if wall.get("ctx_right", {}).get("base_continues", True) else L

    cuts = sorted((o["x0"] - o.get("casing", 0), o["x1"] + o.get("casing", 0)) for o in openings if o.get("cuts_base", True))
    if builtin:
        ovh = builtin.get("overhang", 1.0) if builtin.get("style") in ("dining_hutch", "fireplace_mantel") else 0.0
        cuts = sorted(cuts + [(builtin["x0"] + ovh, builtin["x1"] - ovh)])
    cuts = sorted(cuts + [(ph["x0"], ph["x1"]) for ph in placeholders if ph.get("cuts_base") or ph.get("new_base")])

    solid_base = []
    cur = x_lo
    for a, b in cuts:
        if a > cur:
            solid_base.append((cur, a))
        cur = max(cur, b)
    if cur < x_hi:
        solid_base.append((cur, x_hi))

    hi_ranges = [(x_lo, x_hi)]
    hi_cutters = [dict(x0=wn["x0"], x1=wn["x1"], casing=wn.get("casing", 0)) for wn in wall.get("windows", []) if wn.get("cuts_high", True)]
    hi_cutters += [dict(x0=ph["x0"], x1=ph["x1"], casing=0) for ph in placeholders if ph.get("cuts_high") or ph.get("new_high")]
    for o in hi_cutters:
        nr = []
        oa, ob = o["x0"] - o.get("casing", 0), o["x1"] + o.get("casing", 0)
        for a, b in hi_ranges:
            if ob <= a or oa >= b:
                nr.append((a, b))
            else:
                if oa > a:
                    nr.append((a, oa))
                if ob < b:
                    nr.append((ob, b))
        hi_ranges = nr

    for a, b in hi_ranges:
        g.rect(X(a), Y(high_u + high_face), (b - a) * S, high_face * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)
    for a, b in solid_base:
        g.rect(X(a), Y(base_top), (b - a) * S, base_top * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)

    # Pocket / no-nail zones (background hatch)
    for z in wall.get("zones", []):
        zy1 = min(z["y1"], ceil)
        g.rect(X(z["x0"]), Y(zy1), (z["x1"] - z["x0"]) * S, (zy1 - z["y0"]) * S,
               fill=f"url(#{fid}-pockets)", stroke=PAL["hold"], sw=0.9, dash="4 2", op=0.5)

    # Doorways & pocket openings
    for o in openings:
        cw = float(o.get("casing", 0))
        h = min(float(o["h"]), ceil)
        kind = o.get("kind", "door")
        ear = float(o.get("head_ear", 0.0))
        if cw and ear:
            hmid = min(h + cw * 0.52, ceil)
            htop = min(h + cw + 0.8, ceil)
            g.rect(X(o["x0"] - cw), Y(h), cw * S, h * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)
            g.rect(X(o["x1"]), Y(h), cw * S, h * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)
            g.poly(
                [(X(o["x0"] - cw), Y(h)), (X(o["x1"] + cw), Y(h)),
                 (X(o["x1"] + cw + ear), Y(htop)), (X(o["x0"] - cw - ear), Y(htop))],
                fill=PAL["retfill"], stroke=PAL["ret"], sw=1.0,
            )
            for ex_tip in (o["x0"] - cw - ear, o["x1"] + cw + ear):
                g.line(X(ex_tip), Y(htop), X(ex_tip), Y(9.5), stroke=PAL["open"], sw=0.9, dash="3 3")
        elif cw:
            g.rect(X(o["x0"] - cw), Y(min(h + cw, ceil)), (o["x1"] - o["x0"] + 2 * cw) * S, min(h + cw, ceil) * S,
                   fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)

        ofill = "#edf3f5" if kind == "pocket" else "#f3f6f7"
        g.rect(X(o["x0"]), Y(h), (o["x1"] - o["x0"]) * S, h * S, fill=ofill, stroke=PAL["muted"], sw=1.1)
        if kind == "pocket":
            mid = (o["x0"] + o["x1"]) / 2
            g.line(X(mid), Y(h), X(mid), Y(0), stroke=PAL["muted"], sw=1.0)
            g.text(X(mid), Y(46), "Pocket doors", size=13, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X(mid), Y(38), f'{inch(o["x1"] - o["x0"])} wide', size=12, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
        else:
            tr = o.get("transom")
            if tr:
                tt = min(float(tr["top"]), ceil)
                bar = float(tr.get("bar", 2.0))
                if cw:
                    g.rect(X(o["x0"] - cw), Y(tt + cw), (o["x1"] - o["x0"] + 2 * cw) * S, (tt - h) * S,
                           fill=PAL["retfill"], stroke=PAL["ret"], sw=0.8)
                g.rect(X(o["x0"]), Y(tt), (o["x1"] - o["x0"]) * S, (tt - h - bar) * S,
                       fill="#e6f1f7", stroke=PAL["muted"], sw=0.9, dash="4 2")
            if o.get("hinge"):
                hx = o["x0"] if o["hinge"] == "left" else o["x1"]
                fx = o["x1"] if o["hinge"] == "left" else o["x0"]
                g.poly([(X(fx), Y(h)), (X(hx), Y(h / 2)), (X(fx), Y(0))], stroke=PAL["muted"], sw=0.8, dash="4 3", close=False)
            dname = (
                (o.get("lines") or ["Door"])[0]
                .replace(" Room", "")
                .replace(" closet", "")
                .replace("Bathroom", "Bath")
                .replace("Laundry door", "Laundry")
            )
            cx = X((o["x0"] + o["x1"]) / 2)
            g.text(cx, Y(46), dname, size=11.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(38), inch(o["x1"] - o["x0"]), size=11, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # Windows (Dining West double-hung pair)
    for wn in wall.get("windows", []):
        cw = float(wn.get("casing", 0))
        wx0, wx1, head, sill = wn["x0"], wn["x1"], wn["head"], wn["sill"]
        g.rect(X(wx0 - cw), Y(head + cw), (wx1 - wx0 + 2 * cw) * S, (head + cw - sill) * S,
               fill=PAL["retfill"], stroke=PAL["ret"], sw=0.9)
        g.rect(X(wx0), Y(head), (wx1 - wx0) * S, (head - sill) * S, fill="#e7f2f8", stroke=PAL["muted"], sw=1.1)
        if wn.get("pair"):
            mull = float(wn.get("mullion", 4.0))
            sw_in = (wx1 - wx0 - mull) / 2.0
            my = (sill + head) / 2.0
            for i in range(2):
                sx = wx0 + i * (sw_in + mull)
                g.line(X(sx), Y(my), X(sx + sw_in), Y(my), stroke=PAL["muted"], sw=1.4)
            g.rect(X(wx0 + sw_in), Y(head), mull * S, (head - sill) * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.8)
        g.text(X((wx0 + wx1) / 2), Y(62), "Window pair", size=12.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)

    # Former doorway infill placeholder (Dining West)
    for ph in placeholders:
        px0, px1, py0, py1 = ph["x0"], ph["x1"], ph.get("y0", 0), min(ph["y1"], ceil)
        g.rect(X(px0), Y(py1), (px1 - px0) * S, (py1 - py0) * S, fill="none", stroke=PAL["hold"], sw=1.1, dash="5 3")
        if ph.get("new_base"):
            g.rect(X(px0), Y(base_top), (px1 - px0) * S, base_top * S, fill=PAL["framefill"], stroke=PAL["frame"], sw=0.9, dash="4 2")
        if ph.get("new_high"):
            g.rect(X(px0), Y(high_u + high_face), (px1 - px0) * S, high_face * S, fill=PAL["framefill"], stroke=PAL["frame"], sw=0.9, dash="4 2")

    # Built-ins (Living fireplace mantel & Dining 3-bay built-in buffet)
    if builtin:
        bx0, bx1, btop = builtin["x0"], builtin["x1"], builtin["top"]
        ovh = builtin.get("overhang", 2.5)
        cap_h = builtin.get("cap", 2.0)
        cx0, cx1 = bx0 + ovh, bx1 - ovh
        cw = cx1 - cx0
        g.rect(X(cx0), Y(btop - cap_h), cw * S, (btop - cap_h) * S, fill="#f7f2e7", stroke=PAL["ret"], sw=1.2)
        g.rect(X(bx0), Y(btop), (bx1 - bx0) * S, cap_h * S, fill=PAL["retfill"], stroke=PAL["ink"], sw=1.3)
        if builtin.get("style") == "fireplace_mantel":
            fb_w, fb_h = 28.0, 24.0
            fb_x0 = (cx0 + cx1 - fb_w) / 2.0
            g.rect(X(fb_x0), Y(fb_h), fb_w * S, fb_h * S, fill="#2e3d44", stroke=PAL["ink"], sw=1.0)
            g.text(X((bx0 + bx1) / 2), Y(35), f'Mantel {inch(bx1 - bx0)}', size=12.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X((bx0 + bx1) / 2), Y(28), f'top {inch(btop)}', size=11.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
        elif builtin.get("style") == "dining_hutch":
            d1 = cx0 + cw * (16.5 / 72.0)
            d2 = cx1 - cw * (16.5 / 72.0)
            g.line(X(d1), Y(btop - cap_h), X(d1), Y(3.5), stroke=PAL["ret"], sw=1.0)
            g.line(X(d2), Y(btop - cap_h), X(d2), Y(3.5), stroke=PAL["ret"], sw=1.0)
            g.line(X(cx0), Y(3.5), X(cx1), Y(3.5), stroke=PAL["ret"], sw=0.9)
            g.text(X((bx0 + bx1) / 2), Y(33), f'Buffet {inch(bx1 - bx0)}', size=12.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X((bx0 + bx1) / 2), Y(25), f'top {inch(btop)} (base {inch(cw)})', size=11.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # Furniture silhouette (Bedroom 51" headboard)
    for fu in wall.get("furniture", []):
        g.rect(X(fu["x0"]), Y(fu["y1"]), (fu["x1"] - fu["x0"]) * S, (fu["y1"] - fu["y0"]) * S,
               fill="#eef2f4", stroke=PAL["muted"], sw=1.1, dash="3 3", op=0.55)
        g.text(X((fu["x0"] + fu["x1"]) / 2), Y(44), f'Bed headboard (up to {inch(fu["y1"])})',
               size=11.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # New middle / gallery chair rails
    for r in wall.get("rails", []):
        for a, b in r.get("segments", [(r["x0"], r["x1"])]):
            g.rect(X(a), Y(r["y1"]), (b - a) * S, (r["y1"] - r["y0"]) * S,
                   fill=PAL["railfill"], stroke=PAL["frame"], sw=1.5)

    # New picture-frame moulding (drawn to exact 1-3/4" scale band_path!)
    deferred_dw_u1 = None
    for fm in wall.get("frames", []):
        st = fm.get("status", default_st)
        is_open = st in ("proposed", "study")
        is_dash = st not in ("locked", "recorded")
        stroke = PAL["open"] if is_open else PAL["frame"]
        fill = PAL["opensoft"] if is_open else PAL["framefill"]
        dash = "5 3" if is_dash else None

        fx, fy = X(fm["x0"]), Y(fm["y1"])
        fw, fh = (fm["x1"] - fm["x0"]) * S, (fm["y1"] - fm["y0"]) * S
        if wall.get("zones"):
            g.rect(fx, fy, fw, fh, fill=PAL["wall"], op=0.88)
        g.path(band_path(fx, fy, fw, fh, f_nom * S), fill=fill, rule="evenodd")
        g.rect(fx, fy, fw, fh, stroke=stroke, sw=1.6, dash=dash)
        g.rect(fx + f_nom * S, fy + f_nom * S, fw - 2 * f_nom * S, fh - 2 * f_nom * S, stroke=stroke, sw=0.8, dash=dash)

        # Optional double inner outline preview on Hallway East entry panel
        if wall.get("id") == "H-E":
            ins = 2.0 * S
            g.rect(fx + ins, fy + ins, fw - 2 * ins, fh - 2 * ins, stroke=PAL["open"], sw=1.1, dash="4 3")

        wd_in = fm["x1"] - fm["x0"]
        ht_in = fm["y1"] - fm["y0"]
        dim_lbl = f"{inch(wd_in)} × {inch(ht_in)}"
        cx = fx + fw / 2.0
        cy = fy + fh / 2.0
        # Clean, single-purpose dimension label inside each frame
        if wall.get("id") == "DW" and fm["id"] == "Upper 1":
            deferred_dw_u1 = (cx, fy, dim_lbl, stroke)
        elif fw >= 116 and fh >= 36:
            if is_open and "Lower 2" in fm["id"]:
                g.text(cx, cy - 3, "OPEN behind bed", size=11.5, fill=stroke, anchor="middle", weight=700, halo=True)
                g.text(cx, cy + 10, dim_lbl, size=11.5, fill=stroke, anchor="middle", weight=700, halo=True)
            else:
                g.text(cx, cy + 4, dim_lbl, size=12, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
        elif fw >= 68 and fh >= 34:
            g.text(cx, cy - 2, inch(wd_in), size=11.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(cx, cy + 10.5, f"× {inch(ht_in)}", size=11, fill=stroke, anchor="middle", weight=700, halo=True)
        elif fh >= 110 and fw >= 38:
            g.text(cx + 4, cy, dim_lbl, size=11.5, fill=PAL["ink"], anchor="middle", weight=700, rot=-90, halo=True)
        elif fw >= 44 and fh >= 34:
            sz1 = 10.0 if fw < 52 else 10.4
            sz2 = 9.6 if fw < 52 else 10.0
            g.text(cx, cy - 2, inch(wd_in), size=sz1, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(cx, cy + 9.5, f"× {inch(ht_in)}", size=sz2, fill=stroke, anchor="middle", weight=700, halo=True)

    # Riser zones & Dining Subpanel cover (on top of Upper 1 fill)
    for rz in wall.get("riser_zones", []):
        ry1 = min(rz["y1"], ceil)
        g.rect(X(rz["x0"]), Y(ry1), (rz["x1"] - rz["x0"]) * S, (ry1 - rz["y0"]) * S,
               fill=f"url(#{fid}-pockets)", stroke=PAL["hold"], sw=1.0, dash="3 2", op=0.65)
        g.text(X((rz["x0"] + rz["x1"]) / 2), Y(108), "Pins-only riser", size=11, fill=PAL["hold"], anchor="middle", weight=700, halo=True)

    if deferred_dw_u1:
        dcx, dfy, dlbl, dcol = deferred_dw_u1
        g.rect(dcx - 42, dfy + 7, 84, 15.5, fill="#ffffff", stroke=PAL["border"], sw=0.8, rx=3)
        g.text(dcx, dfy + 18.5, dlbl, size=11, fill=dcol, anchor="middle", weight=700)

    for pn in wall.get("panels", []):
        g.rect(X(pn["x0"]), Y(pn["y1"]), (pn["x1"] - pn["x0"]) * S, (pn["y1"] - pn["y0"]) * S,
               fill="#ffffff", stroke=PAL["hold"], sw=1.4)
        g.text(X((pn["x0"] + pn["x1"]) / 2), Y((pn["y0"] + pn["y1"]) / 2) + 4, "Subpanel",
               size=11, fill=PAL["hold"], anchor="middle", weight=700, halo=True)

    # Horizontal outlets & switches (true scale!)
    for d in wall.get("devices", []):
        if d.get("kind") == "switch_approx":
            cy = float(d.get("aff", 48.0))
            g.rect(X(d["x"] - 1.4), Y(cy + 2.25), 2.8 * S, 4.5 * S, fill=PAL["opensoft"], stroke=PAL["open"], sw=1.3, rx=1.2)
            continue
        if d.get("id") == "box" and d.get("hold"):
            zb, zt = d.get("zone", (44.0, 52.0))
            g.rect(X(d["x"] - 2.6), Y(zt), 5.2 * S, (zt - zb) * S, fill=PAL["holdsoft"], stroke=PAL["hold"], sw=1.3, dash="3 2", rx=2)
            g.text(X(d["x"]), Y(zt) - 5, "Wire box HOLD", size=11.5, fill=PAL["hold"], anchor="middle", weight=700, halo=True)
            continue
        cy = float(d.get("aff", 5.5 if d.get("in_baseboard") else 11.5))
        g.rect(X(d["x"] - 2.25), Y(cy + 1.4), 4.5 * S, 2.8 * S, fill=PAL["outletfill"], stroke=PAL["outlet"], sw=1.3, rx=1.2)
        g.circle(X(d["x"] - 0.9), Y(cy), 1.1, fill=PAL["outlet"])
        g.circle(X(d["x"] + 0.9), Y(cy), 1.1, fill=PAL["outlet"])

    # Clean left height ticks (floor to upper rail)
    ticks = height_ticks or [9.5, 13.5, 37.0, 41.0, high_u]
    xl = X(-cl_w)
    ys = [Y(h) for h in ticks]
    # Nudge close height labels slightly so 35/37 or 38.5/41 or 99.5/103.5 never touch
    from trimdraw import spread
    lys = spread(ys, 12.0)
    for h, yy in zip(ticks, lys):
        g.line(xl - 4, Y(h), xl, Y(h), stroke=PAL["muted"], sw=0.9)
        g.text(xl - 6, yy + 3.8, inch(h), size=11, fill=PAL["muted"], anchor="end", weight=700)

    # Clean bottom overall span + 0" start dot
    fx0, fx1 = wall.get("face_span", (0.0, L))
    yb = Y(0) + 14.0
    is_taped = wall.get("length_class") == "taped"
    g.line(X(fx0), yb, X(fx1), yb, stroke=PAL["ink"], sw=1.1, dash=None if is_taped else "6 3")
    for xx in (X(fx0), X(fx1)):
        g.line(xx, yb - 4, xx, yb + 4, stroke=PAL["ink"], sw=1.2)
    g.circle(X(0), Y(0), 3.4, fill=PAL["open"])

    span_prefix = "" if is_taped else "verify ~"
    span_txt = f'{span_prefix}{inch(fx1 - fx0)}'
    g.text(X((fx0 + fx1) / 2), yb + 12.5, span_txt, size=12, fill=PAL["ink"], anchor="middle", weight=700, halo=True)

    # 4 ft graphical scale bar seated cleanly in dedicated bottom band below span_txt
    _scale_bar(g, 12, VB_H - 9, feet=4)

    if extra_fn:
        extra_fn(g, X, Y)

    svg_inner = g.defs() + "".join(g.o)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VB_W} {VB_H}" role="img" '
        f'aria-label="{esc(g.title)}">'
        f'<rect x="0" y="0" width="{VB_W}" height="{VB_H}" fill="#ffffff"/>'
        f"{svg_inner}</svg>"
    )


def draw_room_floorplan_card(
    unit: dict,
    fid: str,
    bbox: tuple[float, float, float, float],
    px_per_m: float,
    room_fill: dict[str, str],
    face_styles: dict[str, dict],
    labels: list[dict],
    key_lines: list[tuple[str, str]],
) -> str:
    """Quadrant 4 card: true-scale North-up room floor plan on left + concise key facts on right."""
    g = Svg(VB_W, VB_H, fid, "North-up room floor plan to scale and room summary")
    x0, y0, x1, y1 = bbox
    pl, pt = 14.0, 22.0
    plan_w = (x1 - x0) * px_per_m
    plan_h = (y1 - y0) * px_per_m
    PX = lambda x: pl + (x - x0) * px_per_m
    PY = lambda y: pt + (y - y0) * px_per_m

    clip = f"{fid}-clip"
    g.add(f'<clipPath id="{clip}"><rect x="{pl:.1f}" y="{pt:.1f}" width="{plan_w:.1f}" height="{plan_h:.1f}" rx="6"/></clipPath>')
    g.rect(pl, pt, plan_w, plan_h, fill="#f7faf9", stroke=PAL["border"], sw=1.2, rx=6)
    g.add(f'<g clip-path="url(#{clip})">')
    pts = lambda poly: [(PX(a), PY(b)) for a, b in poly]
    g.poly(pts(unit["floor_union"]), fill="#eef2ef")
    for k, col in room_fill.items():
        g.poly(pts(unit["rooms"][k]["poly"]), fill=col)
    for wm in unit["wall_masses"]:
        g.poly(pts(wm), fill="#4a5559", stroke="#4a5559", sw=0.5)
    g.add("</g>")

    for code, st in face_styles.items():
        fc = unit["faces"][code]
        (ax, ay), (bx, by) = fc["from"], fc["to"]
        dx, dy = bx - ax, by - ay
        ln = (dx * dx + dy * dy) ** 0.5
        nx, ny = dy / ln, -dx / ln
        off = st.get("off", 0.08)
        ox, oy = -nx * off, -ny * off
        for u, v in st.get("segments", [(0.0, 1.0)]):
            g.line(PX(ax + dx * u + ox), PY(ay + dy * u + oy), PX(ax + dx * v + ox), PY(ay + dy * v + oy),
                   stroke=st["color"], sw=st.get("sw", 4.5), dash=st.get("dash"))
        g.circle(PX(ax + ox), PY(ay + oy), 3.2, fill="#ffffff", stroke=st["color"], sw=1.6)

    for lb in labels:
        g.text(PX(lb["at"][0]), PY(lb["at"][1]), lb["text"], size=lb.get("size", 12),
               fill=lb.get("fill", PAL["ink"]), anchor=lb.get("anchor", "middle"),
               weight=lb.get("weight", 700), rot=lb.get("rot"), halo=True)

    # North arrow + 5 ft floor-plan scale bar
    cx, cy = pl + plan_w - 20, pt + 22
    g.circle(cx, cy, 12, fill="#ffffff", stroke=PAL["frame"], sw=1.2)
    g.poly([(cx, cy - 9), (cx - 3.8, cy + 3), (cx, cy), (cx + 3.8, cy + 3)], fill=PAL["frame"])
    g.text(cx, cy - 15, "N", size=11, fill=PAL["frame"], anchor="middle", weight=700)

    sb = (5 * 12 / unit["m_to_in"]) * px_per_m
    sy = pt + plan_h + 15
    g.line(pl + 4, sy, pl + 4 + sb, sy, stroke=PAL["muted"], sw=1.4)
    g.line(pl + 4, sy - 3.5, pl + 4, sy + 3.5, stroke=PAL["muted"], sw=1.2)
    g.line(pl + 4 + sb, sy - 3.5, pl + 4 + sb, sy + 3.5, stroke=PAL["muted"], sw=1.2)
    g.text(pl + 10 + sb, sy + 4, "5 ft plan scale · dot: 0\" start", size=11, fill=PAL["muted"], weight=700)

    # Right column inside Quadrant 4: crisp key summary lines
    rx = pl + plan_w + 14
    rw = VB_W - rx - 10
    box_h = VB_H - pt - 12
    g.rect(rx, pt, rw, box_h, fill="#f6faf8", stroke=PAL["border"], sw=1.2, rx=7)
    yy = pt + 19
    for head_txt, body_txt in key_lines:
        g.text(rx + 10, yy, head_txt, size=12, fill=PAL["frame"], weight=700)
        yy += 14.5
        for ln in body_txt.split("\n"):
            g.text(rx + 10, yy, ln, size=11.3, fill=PAL["ink"])
            yy += 13.8
        yy += 5.5

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VB_W} {VB_H}" role="img" '
        f'aria-label="{esc(g.title)}">'
        f'<rect x="0" y="0" width="{VB_W}" height="{VB_H}" fill="#ffffff"/>'
        + "".join(g.o) + "</svg>"
    )


def build_rooms(data: dict[str, dict]) -> list[dict]:
    ld = data["ld"]
    bd = data["bd"]
    hw = data["hw"]
    unit = data["unit"]

    ld_walls = {w["id"]: w for w in ld["walls"]}
    bd_walls = {w["id"]: w for w in bd["walls"]}
    hw_walls = hw["walls"]
    mo = unit["model_openings"]
    face_in = {k: v["model_run_in"] for k, v in unit["faces"].items()}

    # 1. LIVING ROOM (1 Page: South fireplace, North wall, West pocket doors, + Floor Plan / East Bay)
    lw_op = mo["living_pocket_on_LW"]
    lw_tot = face_in["LW"]
    lr_map = draw_room_floorplan_card(
        unit,
        "lr-map",
        (1.45, 1.05, 7.55, 5.55),
        43.0,
        {"living": "#e6f2f6"},
        {
            "LS": dict(color=PAL["frame"], sw=5),
            "LN": dict(color=PAL["frame"], sw=4.5, dash="6 3"),
            "LW": dict(
                color=PAL["frame"],
                sw=4.5,
                dash="6 3",
                segments=[(0, lw_op["south_pier_in"] / lw_tot), ((lw_op["south_pier_in"] + lw_op["opening_in"]) / lw_tot, 1)],
            ),
        },
        [
            dict(at=(4.55, 3.35), text="Living Room", size=13),
            dict(at=(4.55, 4.65), text="South fireplace", size=11.5, fill=PAL["frame"]),
            dict(at=(4.65, 2.05), text="North wall", size=11.5, fill=PAL["frame"]),
            dict(at=(2.48, 3.35), text="West doors", size=11.5, fill=PAL["frame"], rot=-90),
            dict(at=(6.85, 3.35), text="East bay · paint only", size=11.5, fill=PAL["muted"], rot=90),
        ],
        [
            ("East bay-window wall", "Paint only (no wall frames)"),
            ("Heights from floor", "Base 9-1/2\" · Lower 13-1/2\" to 37\"\nUpper 41\" to 99-1/2\" · Rail 103-1/2\"\nAll gaps 4\" (no middle chair rail)"),
            ("Open choices", "1. Shared store frame profile\n2. 8\" gap above mantel shelf\n3. North 1:2:1 vs 3 equal bays"),
            ("8-ft sticks (this room)", "30 sticks (96 across all 4 rooms)\n105671 · 158485 · 123318"),
        ],
    )

    # Dining North inset mini-map drawn cleanly in the open right side of DN's 532x344 canvas!
    de_op = mo["dining_pocket_on_DE"]
    de_tot = face_in["DE"]

    def dn_minimap(g: Svg, X, Y) -> None:
        # DN wall occupies x=42..365; draw a clean North-up Dining Room mini-plan in x=382..520, y=18..185
        bx, by, bw, bh = 384.0, 16.0, 138.0, 152.0
        g.rect(bx, by, bw, bh, fill="#f7faf9", stroke=PAL["border"], sw=1.1, rx=6)
        g.text(bx + bw / 2, by + 15, "Dining Room (N up)", size=11, fill=PAL["frame"], anchor="middle", weight=700)
        rx, ry, rw, rh = bx + 24, by + 28, 90.0, 96.0
        g.rect(rx, ry, rw, rh, fill="#e6f2f6", stroke=PAL["muted"], sw=1.1)
        g.line(rx + 14, ry, rx + rw, ry, stroke=PAL["frame"], sw=3.5, dash="5 2")
        g.line(rx, ry + rh, rx + rw, ry + rh, stroke=PAL["frame"], sw=4.0)
        g.line(rx + rw, ry, rx + rw, ry + 32, stroke=PAL["frame"], sw=3.5, dash="5 2")
        g.line(rx + rw, ry + 68, rx + rw, ry + rh, stroke=PAL["frame"], sw=3.5, dash="5 2")
        g.line(rx, ry, rx, ry + 58, stroke=PAL["hold"], sw=3.5, dash="4 2")
        g.text(rx + rw / 2, ry + 13, "North", size=10.5, fill=PAL["frame"], anchor="middle", weight=700)
        g.text(rx + rw / 2, ry + rh - 6, "South buffet", size=10.5, fill=PAL["frame"], anchor="middle", weight=700)
        g.text(rx + rw - 6, ry + 52, "East", size=10.5, fill=PAL["frame"], anchor="end", weight=700)
        g.text(rx + 6, ry + 34, "West", size=10.5, fill=PAL["hold"], anchor="start", weight=700)
        g.text(rx + 6, ry + 66, "window", size=10, fill=PAL["muted"], anchor="start")
        g.text(bx + bw / 2, by + 142, "All 4 walls framed", size=10.5, fill=PAL["muted"], anchor="middle", weight=700)

    # 3. BEDROOM (1 Page: North headboard, South wall, + Floor Plan showing East bay & West entry/closet)
    bd_map = draw_room_floorplan_card(
        unit,
        "bd-map",
        (2.55, -2.55, 7.55, 1.55),
        52.0,
        {"bedroom": "#e6f2f6", "niche": "#f4efe2"},
        {
            "BED-A": dict(color=PAL["frame"], sw=4.8, dash="6 3"),
            "BED-C": dict(color=PAL["frame"], sw=4.8, dash="6 3"),
        },
        [
            dict(at=(5.15, -0.55), text="Bedroom", size=13),
            dict(at=(5.15, -1.65), text="North headboard wall", size=11.5, fill=PAL["frame"]),
            dict(at=(5.10, 0.82), text="South wall", size=11.5, fill=PAL["frame"]),
            dict(at=(6.90, -0.45), text="East bay · paint only", size=11.5, fill=PAL["muted"], rot=90),
            dict(at=(3.70, 0.25), text="West wall · plain", size=11, fill=PAL["muted"], anchor="start"),
            dict(at=(3.12, -1.25), text="Closet · plain", size=10.5, fill=PAL["muted"], rot=-90),
        ],
        [
            ("East & West walls", "East bay: paint only (no frames)\nWest entry & closet: plain wall\n(closet ceiling open for attic)"),
            ("Heights from floor", "Base 9-1/2\" · Lower 13-1/2\" to 31\"\nMiddle chair rail: 36\" centre\nUpper 41\" to 100\" (55\" over bed)"),
            ("Open choices & sticks", "1. Shared frame profile (22 or 20\n   sticks: 105671 / 158485 / 123318)\n2. Lower 2 behind bed + dark shade\n3. 36\" chair rail (3×12 ft or 4×8 ft)"),
        ],
    )

    # 4. HALLWAY (1 Page: East entry, North doorway, South gallery, + Corridor Plan)
    Ltot = 145.5
    hw_map = draw_room_floorplan_card(
        unit,
        "hw-map",
        (-2.35, -1.42, 3.75, 1.68),
        44.0,
        {"hall": "#e6f2f6"},
        {
            "HALL-E": dict(color=PAL["frame"], sw=4.8),
            "HALL-L": dict(
                color=PAL["frame"],
                sw=4.8,
                segments=[(0, 10.9375 / Ltot), (38.9375 / Ltot, 88.4375 / Ltot), (116.875 / Ltot, 1)],
            ),
            "HALL-R": dict(color=PAL["frame"], sw=4.8, dash="6 3"),
        },
        [
            dict(at=(-1.42, -0.45), text="East entry", size=11, fill=PAL["frame"]),
            dict(at=(1.25, 0.34), text="North doors", size=11, fill=PAL["frame"]),
            dict(at=(0.55, 0.82), text="South gallery (3 panels)", size=11, fill=PAL["frame"]),
            dict(at=(0.25, -0.48), text="Bath", size=10.5, fill=PAL["muted"]),
            dict(at=(2.20, -0.48), text="Laundry", size=10.5, fill=PAL["muted"]),
            dict(at=(-0.95, 1.34), text="Dining door", size=10.5, fill=PAL["muted"]),
        ],
        [
            ("Heights from floor", "Base 9-1/2\" · Lower panels 13-1/2\"\nto 34-1/2\" (21\" tall)\n2-1/2\" gallery rail: 38-1/2\" to 41\"\nUpper wall open for art to 104\" rail"),
            ("Rail & door rules", "Wrap west outside corner at 45 deg;\nstop 1/4\" off door casings with\nmitred self-returns; check swings"),
            ("Open choices & sticks", "1. Entry 1 vs 2 outlines; wire HOLD\n2. 8 frame sticks (105671 / 158485 /\n   123318) + gallery rail (3×12 ft)"),
        ],
    )

    # Shift DN slightly left in its 532px box so the Dining mini-map sits beside it with generous room
    dn_wall = dict(ld_walls["DN"])
    dn_wall_svg = _draw_dn_with_inset(dn_wall, ld["datums"], dn_minimap)

    return [
        {
            "slug": "living-room",
            "room_name": "Living Room",
            "rev": "R3",
            "stem": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN",
            "pdf_name": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf",
            "builder_html": "Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html",
            "subtitle": "All walls drawn to identical 1:1 scale · Two-tier picture frames · No chair rail · White color-drench",
            "cells": [
                {
                    "title": "1 · South Fireplace Wall — 170\" taped",
                    "tag": "Facing South (Left: East, Right: West)",
                    "svg": draw_true_scale_wall(ld_walls["LS"], ld["datums"], "lr-s",
                                                height_ticks=[9.5, 13.5, 37, 41, 48.25, 56.25, 99.5, 103.5]),
                    "note": "4\" plumb off 65\" shelf ends · 8\" shelf gap open · 2 horizontal outlets in 4\" gap",
                },
                {
                    "title": "2 · North Wall — ~124\" clear (tape first)",
                    "tag": "Facing North (Left: West, Right: East)",
                    "svg": draw_true_scale_wall(ld_walls["LN"], ld["datums"], "lr-n",
                                                height_ticks=[9.5, 13.5, 37, 41, 99.5, 103.5]),
                    "note": "0\" at hallway casing · 1:2:1 wide centre vs 3 equal bays open · hold 4\" off switch · 1 outlet",
                },
                {
                    "title": "3 · West Pocket-Door Wall — ~140\" (tape piers)",
                    "tag": "Facing West (Left: South, Right: North)",
                    "svg": draw_true_scale_wall(ld_walls["LW"], ld["datums"], "lr-w",
                                                height_ticks=[9.5, 13.5, 37, 41, 80.0625, 99.5, 103.5]),
                    "note": "4\" plumb off flared top head-casing ears · hatched pocket cavities: 23-ga angled pins only",
                },
                {
                    "title": "4 · Room Map, East Bay (Paint Only) & Key Specs",
                    "tag": "North-up floor plan to scale",
                    "svg": lr_map,
                    "note": "East bay window stays paint only · 3 horizontal outlets total · 1 shared store profile across all 4 rooms",
                },
            ],
            "footer_summary": "Heights from finished floor: 9-1/2\" base · 13-1/2\" to 37\" lower frames · 41\" to 99-1/2\" (or 100\") upper frames · 103-1/2\" (or 104\") upper rail · All gaps 4\" · Shared store profile open: 1-1/4\"×3/8\" (105671), 1-3/4\"×9/16\" primed (158485), or 1-3/4\"×3/4\" (123318) — 30 sticks (8 ft) this room.",
        },
        {
            "slug": "dining-room",
            "room_name": "Dining Room",
            "rev": "R3",
            "stem": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN",
            "pdf_name": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf",
            "builder_html": "Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html",
            "subtitle": "All 4 walls drawn to identical 1:1 scale · Two-tier picture frames · No chair rail · White color-drench",
            "cells": [
                {
                    "title": "1 · South Built-In Buffet Wall — 145-11/16\" taped",
                    "tag": "Facing South (Left: East, Right: West)",
                    "svg": draw_true_scale_wall(ld_walls["DS"], ld["datums"], "dr-s",
                                                height_ticks=[9.5, 13.5, 37, 41, 54.5, 62.5, 100, 104]),
                    "note": "Re-tape side gaps to 76-1/4\" mantel & 72\" base · 4\" plumb off mantel · 2 horizontal outlets",
                },
                {
                    "title": "2 · East Pocket-Door Wall — ~155-3/4\" (tape piers)",
                    "tag": "Facing East (Left: North, Right: South)",
                    "svg": draw_true_scale_wall(ld_walls["DE"], ld["datums"], "dr-e",
                                                height_ticks=[9.5, 13.5, 37, 41, 80.0625, 100, 104]),
                    "note": "Unequal North & South piers · 4\" plumb off flared top ears · pockets: 23-ga angled pins only",
                },
                {
                    "title": "3 · North Wall — ~97\" clear (2 vs 3 bays open)",
                    "tag": "Facing North (Left: West, Right: East)",
                    "svg": dn_wall_svg,
                    "note": "0\" at hallway-door casing · hold 4\" off switch · 2 equal bays vs 3 equal bays · 1 horizontal outlet",
                },
                {
                    "title": "4 · West Window & Dining Subpanel Wall — HOLD",
                    "tag": "Facing West (Left: South, Right: North)",
                    "svg": draw_true_scale_wall(ld_walls["DW"], ld["datums"], "dr-w",
                                                height_ticks=[9.5, 13.5, 37, 41, 54, 76, 100, 104]),
                    "note": "HOLD until doorway closes flush · fit base/rail · 23-ga pins only over panel riser · no outlets here",
                },
            ],
            "footer_summary": "Heights from finished floor: 9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 100\" upper · 104\" upper rail · All gaps 4\" · Shared store profile open: 1-1/4\"×3/8\" (105671), 1-3/4\"×9/16\" primed (158485), or 1-3/4\"×3/4\" (123318) — 34 sticks (2-bay North) or 36 sticks (3-bay North) + doorway infill trim.",
        },
        {
            "slug": "bedroom",
            "room_name": "Bedroom",
            "rev": "R4",
            "stem": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN",
            "pdf_name": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf",
            "builder_html": "Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html",
            "subtitle": "All walls drawn to identical 1:1 scale · Two-tier frames WITH 36\" middle chair rail · Dark color-drench",
            "cells": [
                {
                    "title": "1 · North Headboard Wall — ~122-1/8\"",
                    "tag": "Facing North (Left: West, Right: East)",
                    "svg": draw_true_scale_wall(bd_walls["A"], bd["datums"], "bd-n",
                                                height_ticks=[9.5, 13.5, 31, 36, 41, 55, 100, 104]),
                    "note": "0\" plumb string at closet niche (self-return) · Upper 2 clears 51\" headboard · Lower 2 open · 2 outlets",
                },
                {
                    "title": "2 · South Wall (Opposite Bed) — ~120-5/8\"",
                    "tag": "Facing South (Left: East, Right: West)",
                    "svg": draw_true_scale_wall(bd_walls["C"], bd["datums"], "bd-s",
                                                height_ticks=[9.5, 13.5, 31, 36, 41, 100, 104]),
                    "note": "Corner-to-corner 36\" chair rail · 3 symmetrical bays · scan shared wall · reuse horizontal base outlet",
                },
                {
                    "title": "3 · East Bay (Paint Only) & West Entry/Closet (Plain)",
                    "tag": "Unframed walls at same 1:1 scale",
                    "svg": _draw_bedroom_unframed_pair(bd["datums"]),
                    "note": "East bay window takes dark color-drench paint only · West entry & closet niche stay plain (ceiling open)",
                },
                {
                    "title": "4 · Room Map & Key Specs",
                    "tag": "North-up floor plan to scale",
                    "svg": bd_map,
                    "note": "3 horizontal outlets total · match chair-rail projection (at least 3/4\" if 3/4\" frame profile is chosen)",
                },
            ],
            "footer_summary": "Heights from floor: 9-1/2\" base · 13-1/2\" to 31\" lower · 36\" chair rail · 41\" to 100\" upper (55\" over bed) · 104\" upper rail · Shared profile open: 105671 / 158485 / 123318 — 22 or 20 sticks + chair rail (3×12 ft or 4×8 ft).",
        },
        {
            "slug": "hallway",
            "room_name": "Hallway",
            "rev": "R5",
            "stem": "Unit4-Hallway-Trim-Guided-Plan_R5_EN",
            "pdf_name": "Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf",
            "builder_html": "Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html",
            "subtitle": "All 3 walls drawn to identical 1:1 scale · 41\" gallery chair rail & 21\" lower panels · White color-drench",
            "cells": [
                {
                    "title": "1 · East Entry Wall — ~40-9/16\"",
                    "tag": "Facing East (Left: North, Right: South)",
                    "svg": draw_true_scale_wall(hw_walls["E"], hw["datums"], "hw-e",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 104]),
                    "note": "Scribe left corner · 45-deg outside wrap on right · 1 vs 2 outlines open · check entry door swing",
                },
                {
                    "title": "2 · North Doorway Wall — ~145-1/2\"",
                    "tag": "Facing North (Left: West, Right: East)",
                    "svg": draw_true_scale_wall(hw_walls["L"], hw["datums"], "hw-n",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 79.31, 104]),
                    "note": "Stop rail 1/4\" off door casings (self-returns) · 1 middle panel only; end stretches rail only",
                },
                {
                    "title": "3 · South Gallery Wall — ~106-5/16\" + Dining door",
                    "tag": "Facing South (Left: East, Right: West)",
                    "svg": draw_true_scale_wall(hw_walls["R"], hw["datums"], "hw-s",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 79.85, 104]),
                    "note": "3 equal lower panels · 1 horizontal outlet · electrician HOLD on open wire box · west pier plain",
                },
                {
                    "title": "4 · Corridor Map, Door Swings & Key Specs",
                    "tag": "North-up floor plan to scale",
                    "svg": hw_map,
                    "note": "41\" rail top aligns with upper-frame bottoms in adjacent rooms · upper wall stays open for art",
                },
            ],
            "footer_summary": "Heights from finished floor: 9-1/2\" base · 13-1/2\" to 34-1/2\" lower panels (21\" tall) · 38-1/2\" to 41\" gallery chair rail (2-1/2\" face) · 104\" upper rail (no crown) · Shared store profile open: 105671 / 158485 / 123318 — 8 frame sticks (8 ft) + gallery rail (3×12 ft or 4×8 ft).",
        },
    ]


def _draw_dn_with_inset(wall: dict, datums: dict, inset_fn) -> str:
    """Draw Dining North at exact 1:1 scale S on the left side of VB_W so the Dining mini-map sits cleanly on the right."""
    L = float(wall["length"])
    ceil = float(wall.get("ceiling", datums["ceiling"]))
    cl_w = float(wall.get("ctx_left", {}).get("w", 0.0))
    total_in = cl_w + L
    w_px = total_in * S
    h_px = ceil * S
    ox = 44.0
    oy_top = 9.0
    X = lambda x_in: ox + (cl_w + x_in) * S
    Y = lambda y_in: oy_top + (ceil - y_in) * S

    # Reuse draw_true_scale_wall by temporarily shifting its centering via cr_w padding, or draw directly:
    padded = dict(wall)
    padded["ctx_right"] = {"w": 62.0, "plain": True, "base_continues": False}
    raw_svg = draw_true_scale_wall(padded, datums, "dr-n", height_ticks=[9.5, 13.5, 37, 41, 100, 104], extra_fn=inset_fn)
    # Mask the dummy right padding off the main wall box so only the real 111 in. wall outline shows!
    real_right = 42.0 + max(0.0, (VB_W - 54.0 - (total_in + 62.0) * S) / 2.0) + w_px
    mask = (
        f'<rect x="{real_right + 0.8:.2f}" y="{oy_top - 2:.1f}" width="{62.0 * S + 4:.1f}" height="{h_px + 6:.1f}" fill="#ffffff"/>'
        f'<line x1="{real_right:.2f}" y1="{oy_top:.2f}" x2="{real_right:.2f}" y2="{oy_top + h_px:.2f}" stroke="{PAL["ink"]}" stroke-width="1.4"/>'
    )
    # Insert mask right before the mini-map rect
    idx = raw_svg.find('<rect x="384.00" y="16.00"')
    if idx != -1:
        raw_svg = raw_svg[:idx] + mask + raw_svg[idx:]
    # Fix data-total-in attribute to real 111 in. and narrow wall rect width for exact scale audit
    raw_svg = raw_svg.replace(f'width="{(total_in + 62.0) * S:.2f}" height="{h_px:.2f}" fill="{PAL["wall"]}"',
                              f'width="{w_px:.2f}" height="{h_px:.2f}" fill="{PAL["wall"]}"')
    raw_svg = raw_svg.replace(f'data-total-in="{total_in + 62.0:.4f}"', f'data-total-in="{total_in:.4f}"')
    return raw_svg


def _draw_bedroom_unframed_pair(datums: dict) -> str:
    """Draw Bedroom's two unframed walls (East bay paint-only & West entry/closet plain) at exact 1:1 scale S."""
    g = Svg(VB_W, VB_H, "bd-plain", "Bedroom East bay window wall (paint only) and West entry and closet wall (plain) at 1:1 scale")
    ceil = float(datums["ceiling"])
    base_top = float(datums["base_top"])
    high_u = float(datums["high_under"])
    oy_top = 9.0
    Y = lambda y_in: oy_top + (ceil - y_in) * S
    h_px = ceil * S

    # Left mini-elevation: East bay window wall (~92" bay span shown at 1:1 scale S)
    x1 = 44.0
    w1_in = 92.0
    g.rect(x1, Y(ceil), w1_in * S, h_px, fill=PAL["wall"], stroke=PAL["ink"], sw=1.3,
           extra=f'data-wall-box="1" data-total-in="{w1_in:.4f}" data-ceil-in="{ceil:.4f}"')
    g.rect(x1, Y(high_u + 2), w1_in * S, 2 * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.8)
    g.rect(x1, Y(base_top), w1_in * S, base_top * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.8)
    for wx_off, ww_in in ((10, 18), (34, 24), (64, 18)):
        g.rect(x1 + wx_off * S, Y(96), ww_in * S, 72 * S, fill="#e7f2f8", stroke=PAL["muted"], sw=1.0)
        g.line(x1 + wx_off * S, Y(60), x1 + (wx_off + ww_in) * S, Y(60), stroke=PAL["muted"], sw=1.2)
    g.text(x1 + w1_in * S / 2, Y(112), "East bay wall", size=12, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
    g.text(x1 + w1_in * S / 2, Y(15), "Paint only (no frames)", size=11.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # Right mini-elevation: West entry & closet wall (~92" span shown at 1:1 scale S)
    x2 = x1 + w1_in * S + 20.0
    w2_in = 92.0
    g.rect(x2, Y(ceil), w2_in * S, h_px, fill=PAL["wall"], stroke=PAL["ink"], sw=1.3,
           extra=f'data-wall-box="1" data-total-in="{w2_in:.4f}" data-ceil-in="{ceil:.4f}"')
    g.rect(x2, Y(high_u + 2), w2_in * S, 2 * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=0.8)
    # Entry door on left, open closet niche on right
    g.rect(x2 + 8 * S, Y(80), 30 * S, 80 * S, fill="#f3f6f7", stroke=PAL["muted"], sw=1.0)
    g.text(x2 + 23 * S, Y(46), "Entry", size=11.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
    g.text(x2 + 23 * S, Y(38), "door", size=11.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
    g.rect(x2 + 48 * S, Y(96), 36 * S, 96 * S, fill="#f4efe2", stroke=PAL["open"], sw=1.0, dash="4 3")
    g.text(x2 + 66 * S, Y(60), "Closet", size=11.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
    g.text(x2 + 66 * S, Y(51), "plain wall", size=11, fill=PAL["muted"], anchor="middle", halo=True)
    g.text(x2 + 66 * S, Y(42), "ceiling HOLD", size=10.5, fill=PAL["hold"], anchor="middle", weight=700, halo=True)
    g.text(x2 + w2_in * S / 2, Y(112), "West entry & closet", size=12, fill=PAL["ink"], anchor="middle", weight=700, halo=True)

    for h in (9.5, 104.0):
        g.line(x1 - 4, Y(h), x1, Y(h), stroke=PAL["muted"], sw=0.9)
        g.text(x1 - 6, Y(h) + 4, inch(h), size=11, fill=PAL["muted"], anchor="end", weight=700)
    _scale_bar(g, 12, VB_H - 9, feet=4)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VB_W} {VB_H}" role="img" '
        f'aria-label="{esc(g.title)}">'
        f'<rect x="0" y="0" width="{VB_W}" height="{VB_H}" fill="#ffffff"/>'
        + "".join(g.o) + "</svg>"
    )


CSS = """
*{box-sizing:border-box}
html{background:#edf2f0;color:#18262d;font:14px/1.35 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
body{margin:0}
nav.roombar{position:sticky;top:0;z-index:10;background:#102e3d;color:#fff;padding:4px 10px;display:flex;justify-content:center;align-items:center;gap:6px;flex-wrap:wrap}
nav.roombar a,nav.roombar button{color:inherit;background:transparent;border:0;text-decoration:none;font:700 13px/1.15 inherit;border-radius:8px;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:6px 11px;cursor:pointer;white-space:nowrap}
nav.roombar a:hover,nav.roombar button:hover,nav.roombar a[aria-current="page"]{background:#c9f4e9;color:#0d353b}
nav.roombar .act{border:1px solid #6b9199}
main{max-width:1160px;margin:0 auto;padding:10px 12px 18px}
section.sheet{background:#fff;border:1px solid #c8d7d3;border-radius:12px;padding:12px 14px}
header.sheet-head{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap;border-bottom:1.5px solid #d5e2df;padding-bottom:6px;margin-bottom:8px}
header.sheet-head h1{font-size:20px;line-height:1.15;margin:0;color:#102935;letter-spacing:-.015em}
header.sheet-head .sub{font-size:12.8px;color:#355563;font-weight:600}
.wall-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}
article.wall-card{background:#f9fbfa;border:1px solid #cfe0dc;border-radius:9px;padding:6px 8px;display:flex;flex-direction:column;gap:3px;min-width:0}
.wall-top{display:flex;justify-content:space-between;align-items:baseline;gap:6px;flex-wrap:wrap}
.wall-top h2{font-size:13.6px;line-height:1.2;margin:0;color:#0d3b49}
.wall-top span{font-size:11.8px;color:#516b76;font-weight:600}
figure.wall-fig{margin:0;background:#fff;border:1px solid #d5e3df;border-radius:6px;overflow:hidden}
figure.wall-fig svg{display:block;width:100%;height:auto}
svg text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
p.wall-note{margin:0;font-size:12px;line-height:1.28;color:#244350}
footer.sheet-foot{margin-top:8px;padding-top:6px;border-top:1px solid #d5e2df;font-size:12px;line-height:1.32;color:#23414d;display:flex;justify-content:space-between;gap:12px;align-items:baseline;flex-wrap:wrap}
.legend-key{white-space:nowrap;font-weight:700;color:#125e73}
a:focus-visible,button:focus-visible{outline:3px solid #ec853a;outline-offset:2px}
@media(prefers-color-scheme:dark){
 html{background:#10171a;color:#e7eff1}
 nav.roombar{background:#0b202b}
 section.sheet{background:#172227;border-color:#304751}
 header.sheet-head{border-bottom-color:#2d454f}
 header.sheet-head h1{color:#f0f6f8}
 header.sheet-head .sub{color:#b9ced7}
 article.wall-card{background:#1c2930;border-color:#324a54}
 .wall-top h2{color:#9be7dd}
 .wall-top span{color:#b3c8d1}
 figure.wall-fig{background:#ffffff;border-color:#3a5560}
 p.wall-note{color:#d5e4e9}
 footer.sheet-foot{border-top-color:#2d454f;color:#cde0e7}
 .legend-key{color:#8ce5da}
}
@media(max-width:760px){
 main{padding:6px 8px 14px}
 section.sheet{padding:10px}
 nav.roombar{justify-content:center;flex-wrap:wrap;gap:4px;padding:4px 6px}
 nav.roombar a,nav.roombar button{font-size:12px;padding:5px 8px}
 header.sheet-head h1{font-size:17.5px}
 header.sheet-head .sub{font-size:12px}
 .wall-grid{grid-template-columns:1fr;gap:8px}
 .wall-top h2{font-size:13.5px}
 p.wall-note{font-size:12px}
 footer.sheet-foot{font-size:11.8px}
 .legend-key{white-space:normal}
}
@page{size:letter landscape;margin:.18in}
@media print{
 *{print-color-adjust:exact;-webkit-print-color-adjust:exact}
 html,body,main{background:#fff!important;color:#18262d!important;margin:0!important;padding:0!important;max-width:none!important}
 nav.roombar{display:none!important}
 section.sheet{background:#fff!important;border:0!important;border-radius:0!important;padding:0!important;margin:0!important;break-inside:avoid;page-break-inside:avoid}
 header.sheet-head{flex-wrap:nowrap!important;padding-bottom:3px;margin-bottom:4px;border-bottom:1.2px solid #c8d7d3!important}
 header.sheet-head h1{font-size:12.2pt;white-space:nowrap;color:#102935!important}
 header.sheet-head .sub{font-size:8.1pt;text-align:right;color:#355563!important}
 .wall-grid{grid-template-columns:1fr 1fr!important;gap:5px!important}
 article.wall-card{background:#f9fbfa!important;border:1px solid #cfe0dc!important;padding:3px 6px!important;gap:2px!important;break-inside:avoid}
 .wall-top{flex-wrap:nowrap!important}
 .wall-top h2{font-size:8.6pt;white-space:nowrap;color:#0d3b49!important}
 .wall-top span{font-size:7.3pt;white-space:nowrap;color:#516b76!important}
 figure.wall-fig{border:1px solid #d5e3df!important;background:#fff!important}
 figure.wall-fig svg{width:440px!important;max-width:100%!important;height:auto!important;margin:0 auto!important}
 p.wall-note{font-size:7.6pt;line-height:1.18;color:#244350!important}
 footer.sheet-foot{margin-top:4px;padding-top:3px;font-size:7.5pt;line-height:1.2;border-top:1px solid #c8d7d3!important;color:#23414d!important}
 .legend-key{color:#125e73!important}
}
""".strip()

ROOM_LINKS = [
    ("living-room", "Living", "../living-room/Unit4-Living-Room-Trim-Guided-Plan_R3_EN.html"),
    ("dining-room", "Dining", "../dining-room/Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.html"),
    ("bedroom", "Bedroom", "../bedroom/Unit4-Bedroom-Trim-Guided-Plan_R4_EN.html"),
    ("hallway", "Hallway", "../hallway/Unit4-Hallway-Trim-Guided-Plan_R5_EN.html"),
]


def render_html(room: dict) -> str:
    nav_btns = []
    for slug, label, href in ROOM_LINKS:
        cur = ' aria-current="page"' if slug == room["slug"] else ""
        nav_btns.append(f'<a href="{esc(href)}"{cur}>{esc(label)}</a>')
    nav_btns.append('<button type="button" class="act" onclick="window.print()">Print 1-Page</button>')
    nav_btns.append(f'<a class="act" href="{esc(room["pdf_name"])}">PDF</a>')
    nav_btns.append(f'<a class="act" href="{esc(room["builder_html"])}">Builder Plan</a>')

    cards = []
    for c in room["cells"]:
        cards.append(
            f'<article class="wall-card">'
            f'<div class="wall-top"><h2>{esc(c["title"])}</h2><span>{esc(c["tag"])}</span></div>'
            f'<figure class="wall-fig">{c["svg"]}</figure>'
            f'<p class="wall-note">{esc(c["note"])}</p>'
            f'</article>'
        )

    title_txt = f'{room["room_name"]} Trim — 1-Page Wall-by-Wall Room Guide ({room["rev"]})'
    return (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{esc(title_txt)}</title><style>{CSS}</style></head><body>'
        f'<nav class="roombar" aria-label="Room trim guides">{"".join(nav_btns)}</nav>'
        f'<main><section class="sheet" id="part-1">'
        f'<header class="sheet-head"><h1>{esc(title_txt)}</h1>'
        f'<span class="sub">{esc(room["subtitle"])}</span></header>'
        f'<div class="wall-grid">{"".join(cards)}</div>'
        f'<footer class="sheet-foot"><span>{esc(room["footer_summary"])}</span>'
        f'<span class="legend-key">Solid: taped · Dashed: tape first / open · Hatched: pins only / hold</span></footer>'
        f'</section></main></body></html>\n'
    )


def print_pdf(html_path: pathlib.Path, pdf_path: pathlib.Path) -> None:
    if not CHROME:
        raise SystemExit("Google Chrome not found")
    with tempfile.TemporaryDirectory(prefix="trim_1p_pdf_") as td:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--user-data-dir={td}",
                f"--print-to-pdf={pdf_path}",
                html_path.resolve().as_uri(),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--room", choices=["living-room", "dining-room", "bedroom", "hallway"], default=None)
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()

    data = load_data()
    rooms = build_rooms(data)
    if args.room:
        rooms = [r for r in rooms if r["slug"] == args.room]

    for room in rooms:
        out_dir = TRIM_ROOT / room["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        hp = out_dir / f'{room["stem"]}.html'
        pp = out_dir / room["pdf_name"]
        hp.write_text(render_html(room), encoding="utf-8")
        msg = f'Wrote {hp.relative_to(TRIM_ROOT)} (1-page wall-by-wall)'
        if args.pdf:
            print_pdf(hp, pp)
            msg += f" + {pp.name}"
        print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
