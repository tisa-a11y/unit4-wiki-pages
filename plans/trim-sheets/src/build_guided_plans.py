#!/usr/bin/env python3
"""Build the four simplified English Room Trim Guided Plans (HTML + plain-Chrome PDF).

Reads room dimensions and wall definitions from plans/trim-sheets/src/data/*.json so
every measurement matches the reissued Room Trim Builder Plans while following the
Guided Plan specification:
  - Part 1 introduces the finished design, names its parts, maps where to start in
    crew work order, and lists field decisions up front.
  - Parts 2..N-1 walk one wall per part in build order, led by a clear mobile-first
    drawing, applicable hold, numbered step-by-step cards, mistake guard, and pass check.
  - Final Part covers lead-safe paint prep, finish coats, and the single room shopping
    list (the only page where store item numbers appear).
  - Plain words only: trade terms written out ("above the finished floor", "apart"),
    fractional inches only, zero project codes, zero prices, zero crew names or dates.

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
TRIM_ROOT = SRC_DIR.parent
DATA_DIR = SRC_DIR / "data"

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


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def load_room_json() -> dict[str, dict]:
    return {
        "living-dining": json.loads((DATA_DIR / "living-dining.json").read_text(encoding="utf-8")),
        "bedroom": json.loads((DATA_DIR / "bedroom.json").read_text(encoding="utf-8")),
        "hallway": json.loads((DATA_DIR / "hallway.json").read_text(encoding="utf-8")),
    }


# ---------------------------------------------------------------------------
# Programmatic SVG builders (viewBox 0 0 660 300 -> crisp >= 9px labels on 390px phone)
# ---------------------------------------------------------------------------

def _svg_open(label: str, h: int = 300) -> str:
    return (
        f'<svg viewBox="0 0 660 {h}" role="img" aria-label="{esc(label)}">'
        '<defs>'
        '<pattern id="holdHatch" width="10" height="10" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
        '<rect width="10" height="10" fill="#fff2e0"/>'
        '<line x1="0" y1="0" x2="0" y2="10" stroke="#d47a2a" stroke-width="2.4"/>'
        '</pattern>'
        '</defs>'
    )


def _pill(x: float, y: float, text: str, bg: str = "#ffffff", fg: str = "#133240",
          border: str = "#b7ccc6", fs: int = 17, pad_x: int = 9, anchor: str = "middle") -> str:
    w = max(44.0, len(text) * (fs * 0.60) + pad_x * 2)
    h = fs + 10
    rx = x - w / 2 if anchor == "middle" else (x if anchor == "start" else x - w)
    return (
        f'<rect x="{rx:.1f}" y="{y - h + 5:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" '
        f'fill="{bg}" stroke="{border}" stroke-width="1.5"/>'
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" fill="{fg}" text-anchor="{anchor}">{esc(text)}</text>'
    )


def _frame_rect(x: float, y: float, w: float, h: float, dashed: bool = False,
                label: str = "", sub: str = "", double_inner: bool = False) -> str:
    dash = ' stroke-dasharray="7 5"' if dashed else ""
    fill = "#eef8f5" if not dashed else "#f7fbf9"
    parts = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="1.5" '
        f'fill="{fill}" stroke="#0b6b61" stroke-width="2.6"{dash}/>'
    ]
    if w > 16 and h > 16:
        parts.append(
            f'<rect data-inner="1" x="{x + 4.5:.1f}" y="{y + 4.5:.1f}" width="{w - 9:.1f}" height="{h - 9:.1f}" '
            f'fill="none" stroke="#5da89e" stroke-width="1.3"{dash}/>'
        )
    if double_inner and w > 30 and h > 30:
        parts.append(
            f'<rect x="{x + 8.5:.1f}" y="{y + 7.5:.1f}" width="{w - 17:.1f}" height="{h - 15:.1f}" '
            f'fill="none" stroke="#b85b14" stroke-width="1.8" stroke-dasharray="5 4"/>'
        )
    cx = x + w / 2
    cy = y + h / 2
    if label:
        fs = 17 if w >= 120 else 16
        ly = cy - 3 if sub else cy + 5
        parts.append(
            f'<text x="{cx:.1f}" y="{ly:.1f}" font-size="{fs}" fill="#0d4a43" text-anchor="middle">{esc(label)}</text>'
        )
    if sub:
        parts.append(
            f'<text x="{cx:.1f}" y="{cy + 15:.1f}" font-size="15.5" fill="#295461" text-anchor="middle">{esc(sub)}</text>'
        )
    return "".join(parts)


def _outlet_icon(x: float, y: float) -> str:
    return (
        f'<rect x="{x - 10:.1f}" y="{y - 5.5:.1f}" width="20" height="11" rx="2.5" '
        'fill="#e4f1fa" stroke="#145680" stroke-width="2"/>'
        f'<circle cx="{x - 4:.1f}" cy="{y:.1f}" r="1.8" fill="#145680"/>'
        f'<circle cx="{x + 4:.1f}" cy="{y:.1f}" r="1.8" fill="#145680"/>'
    )


def _compass_header(facing: str, left_dir: str, right_dir: str, span_note: str) -> str:
    return (
        '<rect x="10" y="6" width="640" height="28" rx="7" fill="#e6f3f0" stroke="#bad6cf" stroke-width="1.2"/>'
        f'<text x="20" y="25" font-size="16.5" fill="#0b4f47">Facing {esc(facing)} · Left: {esc(left_dir)} · Right: {esc(right_dir)}</text>'
        f'<text x="640" y="25" font-size="16" fill="#7c3b14" text-anchor="end">{esc(span_note)}</text>'
    )


def _origin_pin(x: float, y_top: float, y_bot: float, label: str = "0 in. start") -> str:
    return (
        f'<line x1="{x:.1f}" y1="{y_top:.1f}" x2="{x:.1f}" y2="{y_bot:.1f}" stroke="#c2511a" stroke-width="2.4" stroke-dasharray="5 3"/>'
        f'<circle cx="{x:.1f}" cy="{y_bot:.1f}" r="4.5" fill="#c2511a"/>'
        + _pill(x + 4, y_top + 13, label, bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=16, anchor="start")
    )


def svg_room_map_and_tiers(room_kind: str) -> str:
    """Part 1 opening drawing: left side shows finished wall bands; right side shows room start map."""
    s = [_svg_open(f"{room_kind} finished trim design and wall order map", 296)]
    # Left panel x=10..330 (width 320)
    s.append('<rect x="10" y="10" width="318" height="276" rx="10" fill="#f7fbf9" stroke="#c5dad4" stroke-width="1.5"/>')
    s.append('<text x="22" y="33" font-size="17.5" fill="#0b4f47">Finished wall parts (above floor)</text>')
    wx, ww = 24, 146
    rail_lbl = "103-1/2 to 104 in." if room_kind == "living" else "104 in. upper rail"
    s.append(f'<rect x="{wx}" y="50" width="{ww}" height="10" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
    s.append(f'<text x="178" y="59" font-size="16" fill="#4f3d23">{esc(rail_lbl)}</text>')
    s.append(f'<rect x="{wx}" y="232" width="{ww}" height="22" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
    s.append('<text x="178" y="247" font-size="16" fill="#4f3d23">9-1/2 in. base</text>')
    s.append(f'<line x1="{wx - 6}" y1="254" x2="314" y2="254" stroke="#234352" stroke-width="2.2"/>')
    s.append('<text x="178" y="272" font-size="16" fill="#234352">0 in. floor</text>')

    if room_kind in ("living", "dining"):
        s.append(_frame_rect(wx + 12, 68, ww - 24, 92, label="Upper frame", sub="41 to 100 in."))
        s.append('<text x="178" y="174" font-size="16" fill="#8c3d19">4 in. gap (no rail)</text>')
        s.append(_frame_rect(wx + 12, 180, ww - 24, 44, label="Lower frame", sub="13-1/2 to 37"))
    elif room_kind == "bedroom":
        s.append(_frame_rect(wx + 12, 68, ww - 24, 86, label="Upper frame", sub="41 to 100 in."))
        s.append(f'<rect x="{wx}" y="164" width="{ww}" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append('<text x="178" y="174" font-size="16" fill="#095e55">36 in. chair rail</text>')
        s.append(_frame_rect(wx + 12, 184, ww - 24, 40, label="Lower frame", sub="13-1/2 to 31"))
    else:
        s.append(f'<rect x="{wx + 10}" y="72" width="{ww - 20}" height="74" rx="6" fill="#eef6f4" stroke="#8eb8af" stroke-dasharray="5 4"/>')
        s.append(f'<text x="{wx + ww / 2:.1f}" y="105" font-size="16.5" fill="#27545c" text-anchor="middle">Open wall</text>')
        s.append(f'<text x="{wx + ww / 2:.1f}" y="125" font-size="16" fill="#27545c" text-anchor="middle">for art</text>')
        s.append(f'<rect x="{wx}" y="156" width="{ww}" height="11" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append('<text x="178" y="166" font-size="16" fill="#095e55">41 in. rail top</text>')
        s.append(_frame_rect(wx + 12, 177, ww - 24, 46, label="Lower panel", sub="21 in. tall"))

    # Right panel x=338..650 (width 312)
    s.append('<rect x="338" y="10" width="312" height="276" rx="10" fill="#f7fbf9" stroke="#c5dad4" stroke-width="1.5"/>')
    s.append('<text x="350" y="33" font-size="17.5" fill="#0b4f47">Where to start (North up)</text>')
    rx, ry, rw, rh = 384, 68, 220, 168
    s.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="4" fill="#ffffff" stroke="#8aa8a1" stroke-width="2"/>')

    def badge(cx: float, cy: float, n: str, hold: bool = False) -> None:
        fill = "#b8580e" if hold else "#0c6e62"
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="13.5" fill="{fill}"/>')
        s.append(f'<text x="{cx:.1f}" y="{cy + 5.5:.1f}" font-size="17" fill="#ffffff" text-anchor="middle">{esc(n)}</text>')

    if room_kind == "living":
        s.append(f'<line x1="{rx + 18}" y1="{ry}" x2="{rx + rw - 10}" y2="{ry}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + 10}" y1="{ry + rh}" x2="{rx + rw - 10}" y2="{ry + rh}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx}" y1="{ry + 16}" x2="{rx}" y2="{ry + rh - 16}" stroke="#0c6e62" stroke-width="6"/>')
        badge(rx + rw / 2, ry + rh - 22, "1")
        s.append(f'<text x="{rx + rw / 2:.1f}" y="{ry + rh + 24:.1f}" font-size="17" fill="#0b4f47" text-anchor="middle">1 South fireplace</text>')
        badge(rx + rw / 2, ry + 22, "2")
        s.append(f'<text x="{rx + rw / 2:.1f}" y="{ry + 52:.1f}" font-size="16.5" fill="#163949" text-anchor="middle">2 North wall</text>')
        badge(rx + 22, ry + rh / 2 - 14, "3")
        s.append(f'<text x="{rx + 42:.1f}" y="{ry + rh / 2 - 8:.1f}" font-size="16.5" fill="#0b4f47">3 West doors</text>')
        s.append(f'<text x="{rx + rw - 10:.1f}" y="{ry + rh / 2 + 22:.1f}" font-size="16" fill="#647c85" text-anchor="end">East bay: paint</text>')
    elif room_kind == "dining":
        s.append(f'<line x1="{rx + 16}" y1="{ry}" x2="{rx + rw - 12}" y2="{ry}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + 12}" y1="{ry + rh}" x2="{rx + rw - 12}" y2="{ry + rh}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + rw}" y1="{ry + 16}" x2="{rx + rw}" y2="{ry + rh - 16}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx}" y1="{ry + 16}" x2="{rx}" y2="{ry + rh - 44}" stroke="#b8580e" stroke-width="6" stroke-dasharray="7 4"/>')
        badge(rx + rw / 2, ry + rh - 22, "1")
        s.append(f'<text x="{rx + rw / 2:.1f}" y="{ry + rh + 24:.1f}" font-size="17" fill="#0b4f47" text-anchor="middle">1 South buffet</text>')
        badge(rx + rw / 2, ry + 22, "2")
        s.append(f'<text x="{rx + rw / 2:.1f}" y="{ry + 52:.1f}" font-size="16.5" fill="#163949" text-anchor="middle">2 North wall</text>')
        badge(rx + rw - 22, ry + rh / 2 - 14, "3")
        s.append(f'<text x="{rx + rw - 42:.1f}" y="{ry + rh / 2 - 8:.1f}" font-size="16.5" fill="#0b4f47" text-anchor="end">3 East doors</text>')
        badge(rx + 22, ry + rh / 2 + 18, "4", hold=True)
        s.append(f'<text x="{rx + 42:.1f}" y="{ry + rh / 2 + 24:.1f}" font-size="16" fill="#8c3d19">4 West (HOLD)</text>')
    elif room_kind == "bedroom":
        s.append(f'<line x1="{rx + 40}" y1="{ry}" x2="{rx + rw - 10}" y2="{ry}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + 10}" y1="{ry + rh}" x2="{rx + rw - 10}" y2="{ry + rh}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<rect x="{rx}" y="{ry}" width="38" height="44" fill="#fff2e0" stroke="#c46a16" stroke-dasharray="4 3"/>')
        badge(rx + rw / 2 + 14, ry + 22, "1")
        s.append(f'<text x="{rx + rw / 2 + 14:.1f}" y="{ry + 52:.1f}" font-size="16.5" fill="#163949" text-anchor="middle">1 North headboard</text>')
        badge(rx + rw / 2, ry + rh - 22, "2")
        s.append(f'<text x="{rx + rw / 2:.1f}" y="{ry + rh + 24:.1f}" font-size="17" fill="#0b4f47" text-anchor="middle">2 South wall</text>')
        s.append(f'<text x="{rx + 10:.1f}" y="{ry + rh / 2 + 10:.1f}" font-size="16" fill="#647c85">West: plain</text>')
        s.append(f'<text x="{rx + rw - 10:.1f}" y="{ry + rh / 2 + 32:.1f}" font-size="16" fill="#647c85" text-anchor="end">East bay: paint</text>')
    else:
        hy, hh = 98, 102
        s.append(f'<rect x="{rx}" y="{hy}" width="{rw}" height="{hh}" rx="4" fill="#ffffff" stroke="#8aa8a1" stroke-width="2"/>')
        s.append(f'<line x1="{rx}" y1="{hy + 8}" x2="{rx}" y2="{hy + hh - 8}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + 8}" y1="{hy}" x2="{rx + rw - 8}" y2="{hy}" stroke="#0c6e62" stroke-width="6"/>')
        s.append(f'<line x1="{rx + 46}" y1="{hy + hh}" x2="{rx + rw - 8}" y2="{hy + hh}" stroke="#0c6e62" stroke-width="6"/>')
        badge(rx + 22, hy + hh / 2, "1")
        s.append(f'<text x="{rx + 42:.1f}" y="{hy + hh / 2 + 6:.1f}" font-size="16.5" fill="#0b4f47">1 East entry</text>')
        badge(rx + rw / 2 - 28, hy - 18, "2")
        s.append(f'<text x="{rx + rw / 2 - 8:.1f}" y="{hy - 12:.1f}" font-size="17" fill="#0b4f47">2 North doors</text>')
        badge(rx + rw / 2 - 34, hy + hh + 20, "3")
        s.append(f'<text x="{rx + rw / 2 - 14:.1f}" y="{hy + hh + 26:.1f}" font-size="17" fill="#0b4f47">3 South gallery</text>')

    s.append("</svg>")
    return "".join(s)


def svg_south_builtin_wall(kind: str) -> str:
    """Living South fireplace wall ('fireplace') or Dining South built-in buffet wall ('buffet')."""
    is_fp = kind == "fireplace"
    lbl = (
        "Living Room South fireplace wall: 170 inches wide, 65 inch mantel shelf at 48-1/4 inches high"
        if is_fp
        else "Dining Room South buffet wall: 145-11/16 inches wide, 76-1/4 inch buffet mantel at 54-1/2 inches high"
    )
    s = [_svg_open(lbl, 304)]
    s.append(_compass_header("South", "East", "West",
                             "170 in. taped wall" if is_fp else "145-11/16 in. taped wall"))
    wx, ww, y_rail, y_base, y_flr = 44, 572, 68, 236, 256
    s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
    s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<line x1="{wx - 12}" y1="{y_flr}" x2="{wx + ww + 12}" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
    s.append(_origin_pin(wx, 40, y_flr, "0 in. East corner"))

    if is_fp:
        # Left frames 58..208 (w=150), Overmantel 222..438 (w=216), Right frames 452..602 (w=150)
        s.append(_frame_rect(58, 78, 150, 94, dashed=False, label="Left upper", sub="44-1/2 x 58-1/2 in."))
        s.append(_frame_rect(58, 182, 150, 44, dashed=False, label="Left lower", sub="23-1/2 in. tall"))
        s.append(_frame_rect(452, 78, 150, 94, dashed=False, label="Right upper", sub="44-1/2 x 58-1/2 in."))
        s.append(_frame_rect(452, 182, 150, 44, dashed=False, label="Right lower", sub="23-1/2 in. tall"))
        s.append(_frame_rect(222, 78, 216, 66, dashed=False, label="Overmantel · 65 in.", sub="8 in. gap check"))
        s.append('<rect x="222" y="160" width="216" height="11" rx="2" fill="#dfc7a0" stroke="#6c5636" stroke-width="2"/>')
        s.append('<rect x="236" y="171" width="188" height="85" fill="#efe3cc" stroke="#6c5636" stroke-width="1.8"/>')
        s.append('<rect x="284" y="206" width="92" height="50" rx="3" fill="#2b3d46"/>')
        s.append(_pill(330, 194, "65 in. shelf · 48-1/4 in.", bg="#fff8ec", fg="#5a3918", border="#d6b88d", fs=15.5))
        s.append('<line x1="222" y1="76" x2="222" y2="234" stroke="#c2511a" stroke-width="1.6" stroke-dasharray="4 3"/>')
        s.append('<line x1="438" y1="76" x2="438" y2="234" stroke="#c2511a" stroke-width="1.6" stroke-dasharray="4 3"/>')
        s.append(_outlet_icon(133, 231))
        s.append(_outlet_icon(527, 231))
        s.append(_pill(330, 284, "4 in. plumb off 65 in. shelf ends · 2 horizontal flank outlets", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))
    else:
        # Left frames 58..178 (w=120), Over-buffet 192..468 (w=276), Right frames 482..602 (w=120)
        s.append(_frame_rect(58, 78, 120, 94, dashed=True, label="Left upper", sub="Re-tape gap"))
        s.append(_frame_rect(58, 182, 120, 44, dashed=True, label="Left lower", sub="23-1/2 in."))
        s.append(_frame_rect(482, 78, 120, 94, dashed=True, label="Right upper", sub="Re-tape gap"))
        s.append(_frame_rect(482, 182, 120, 44, dashed=True, label="Right lower", sub="23-1/2 in."))
        s.append(_frame_rect(192, 78, 276, 56, dashed=False, label="Over-buffet · 76-1/4 in.", sub="62-1/2 to 100 in."))
        s.append('<rect x="192" y="148" width="276" height="10" rx="2" fill="#dfc7a0" stroke="#6c5636" stroke-width="2"/>')
        s.append('<rect x="204" y="158" width="252" height="98" fill="#efe3cc" stroke="#6c5636" stroke-width="1.8"/>')
        s.append('<line x1="268" y1="158" x2="268" y2="256" stroke="#8a704c" stroke-width="1.6"/>')
        s.append('<line x1="392" y1="158" x2="392" y2="256" stroke="#8a704c" stroke-width="1.6"/>')
        s.append(_pill(330, 186, "76-1/4 in. buffet mantel", bg="#fff8ec", fg="#5a3918", border="#d6b88d", fs=16))
        s.append(_pill(330, 214, "54-1/2 in. high · 72 in. base", bg="#fff8ec", fg="#5a3918", border="#d6b88d", fs=16))
        s.append('<line x1="192" y1="76" x2="192" y2="234" stroke="#c2511a" stroke-width="1.6" stroke-dasharray="4 3"/>')
        s.append('<line x1="468" y1="76" x2="468" y2="234" stroke="#c2511a" stroke-width="1.6" stroke-dasharray="4 3"/>')
        s.append(_outlet_icon(118, 231))
        s.append(_outlet_icon(542, 231))
        s.append(_pill(330, 284, "Re-tape side gaps to mantel & base · 4 in. plumb off mantel", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=16.5))

    s.append("</svg>")
    return "".join(s)


def svg_north_wall(kind: str) -> str:
    """Living North ('living') or Dining North ('dining') wall elevation."""
    is_liv = kind == "living"
    lbl = (
        "Living Room North wall: tape width from hallway casing 0 in. to east bay corner"
        if is_liv
        else "Dining Room North wall: tape width from hallway door casing 0 in. to north-east corner"
    )
    s = [_svg_open(lbl, 304)]
    s.append(_compass_header("North", "West", "East",
                             "Tape ~124 in. span" if is_liv else "Tape ~97 in. span"))
    y_rail, y_base, y_flr = 68, 236, 256
    s.append(f'<rect x="24" y="82" width="66" height="{y_flr - 82}" fill="#eef3f5" stroke="#8a9fa8" stroke-width="1.6"/>')
    s.append(f'<rect x="90" y="74" width="10" height="{y_flr - 74}" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
    s.append('<text x="57" y="164" font-size="16.5" fill="#3b5663" text-anchor="middle">Hall</text>')
    s.append('<text x="57" y="184" font-size="16.5" fill="#3b5663" text-anchor="middle">door</text>')

    wx, ww = 100, 524
    s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
    s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<line x1="16" y1="{y_flr}" x2="638" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
    s.append(_origin_pin(wx, 40, y_flr, "0 in. outer casing edge"))

    # Wall switch near left casing
    s.append('<rect x="112" y="142" width="13" height="20" rx="2" fill="#fff1de" stroke="#c2511a" stroke-width="2"/>')

    if is_liv:
        # 1:2:1 drawn dashed: Left 126..244 (118), Mid 258..476 (218), Right 490..608 (118)
        s.append(_frame_rect(126, 78, 118, 94, dashed=True, label="Upper 1", sub="4 in. off switch"))
        s.append(_frame_rect(258, 78, 218, 94, dashed=True, label="Upper 2 · wide bay", sub="or 3 equal bays (OPEN)"))
        s.append(_frame_rect(490, 78, 118, 94, dashed=True, label="Upper 3", sub="41 to 99-1/2"))
        s.append(_frame_rect(126, 182, 118, 44, dashed=True, label="Lower 1", sub="13-1/2 to 37"))
        s.append(_frame_rect(258, 182, 218, 44, dashed=True, label="Lower 2", sub="23-1/2 in. tall"))
        s.append(_frame_rect(490, 182, 118, 44, dashed=True, label="Lower 3", sub="4 in. margin"))
        s.append(_outlet_icon(549, 231))
        s.append('<rect x="160" y="240" width="22" height="10" fill="#fff1de" stroke="#b8580e" stroke-dasharray="3 2"/>')
        s.append(_pill(345, 284, "Tape full width first · clear switch by 4 in. · 1 horizontal outlet", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))
    else:
        # 2 equal bays drawn dashed: Left 126..360 (234), Right 374..608 (234)
        s.append(_frame_rect(126, 78, 234, 94, dashed=True, label="Upper 1 · clear switch", sub="2 bays vs 3 bays (OPEN)"))
        s.append(_frame_rect(374, 78, 234, 94, dashed=True, label="Upper 2", sub="41 to 100 in."))
        s.append(_frame_rect(126, 182, 234, 44, dashed=True, label="Lower 1", sub="13-1/2 to 37 in."))
        s.append(_frame_rect(374, 182, 234, 44, dashed=True, label="Lower 2", sub="4 in. margins"))
        s.append(_outlet_icon(491, 231))
        s.append('<rect x="180" y="240" width="22" height="10" fill="#fff1de" stroke="#b8580e" stroke-dasharray="3 2"/>')
        s.append(_pill(345, 284, "Tape clear run · keep 4 in. off switch · 1 horizontal North outlet", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))

    s.append("</svg>")
    return "".join(s)


def svg_pocket_wall(kind: str) -> str:
    """Living West ('living') or Dining East ('dining') pocket-door wall elevation."""
    is_liv = kind == "living"
    facing = "West" if is_liv else "East"
    left_d = "South" if is_liv else "North"
    right_d = "North" if is_liv else "South"
    s = [_svg_open(f"{facing} pocket-door wall with angled 23-gauge pin zones", 304)]
    s.append(_compass_header(facing, left_d, right_d, "Tape both piers & ear tips"))

    wx, ww, y_rail, y_base, y_flr = 40, 580, 68, 236, 256
    s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
    s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<line x1="26" y1="{y_flr}" x2="634" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')

    p_left_w = 158 if is_liv else 184
    p_right_w = 158 if is_liv else 132
    open_x = wx + p_left_w + 16
    open_w = ww - p_left_w - p_right_w - 32
    s.append(f'<rect x="{wx + 4}" y="98" width="{p_left_w + 4}" height="{y_base - 98}" fill="url(#holdHatch)" stroke="#d47a2a" stroke-width="1.4" stroke-dasharray="5 3"/>')
    s.append(f'<rect x="{open_x + open_w + 8}" y="98" width="{p_right_w + 4}" height="{y_base - 98}" fill="url(#holdHatch)" stroke="#d47a2a" stroke-width="1.4" stroke-dasharray="5 3"/>')

    s.append(f'<rect x="{open_x - 10}" y="110" width="{open_w + 20}" height="{y_flr - 110}" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
    s.append(f'<rect x="{open_x - 18}" y="100" width="{open_w + 36}" height="11" rx="2" fill="#dfc7a0" stroke="#6c5636" stroke-width="2"/>')
    s.append(f'<rect x="{open_x}" y="118" width="{open_w}" height="{y_flr - 118}" fill="#eef4f6" stroke="#7d96a1" stroke-width="1.6"/>')
    s.append(f'<line x1="{open_x + open_w / 2:.1f}" y1="118" x2="{open_x + open_w / 2:.1f}" y2="{y_flr}" stroke="#7d96a1" stroke-width="2"/>')
    s.append(_pill(open_x + open_w / 2, 172, "Pocket doors", bg="#ffffff", fg="#163949", border="#b4cac4", fs=17))
    s.append(_pill(open_x + open_w / 2, 198, "66-5/8 in. wide", bg="#ffffff", fg="#163949", border="#b4cac4", fs=16))

    ear_l = open_x - 18
    ear_r = open_x + open_w + 18
    s.append(f'<line x1="{ear_l}" y1="76" x2="{ear_l}" y2="234" stroke="#c2511a" stroke-width="1.8" stroke-dasharray="4 3"/>')
    s.append(f'<line x1="{ear_r}" y1="76" x2="{ear_r}" y2="234" stroke="#c2511a" stroke-width="1.8" stroke-dasharray="4 3"/>')

    fl_w = ear_l - 12 - (wx + 12)
    fr_x = ear_r + 12
    fr_w = (wx + ww - 12) - fr_x
    s.append(_frame_rect(wx + 12, 78, fl_w, 94, dashed=True, label="Upper 1", sub="23-ga pins"))
    s.append(_frame_rect(wx + 12, 182, fl_w, 44, dashed=True, label="Lower 1", sub="4 in. off ear"))
    s.append(_frame_rect(fr_x, 78, fr_w, 94, dashed=True, label="Upper 2", sub="23-ga pins"))
    s.append(_frame_rect(fr_x, 182, fr_w, 44, dashed=True, label="Lower 2", sub="4 in. off ear"))

    s.append(_origin_pin(wx, 40, y_flr, f"0 in. {left_d} corner"))
    s.append(_pill(330, 284, "Hatched pocket cavities: 23-ga angled pins only · roll doors after", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=16.5))
    s.append("</svg>")
    return "".join(s)


def svg_dining_west_subpanel() -> str:
    """Dining West window and Dining Subpanel wall (HOLD until doorway infill closes)."""
    s = [_svg_open("Dining Room West window and Dining Subpanel wall on HOLD until doorway closes", 304)]
    s.append(_compass_header("West", "South", "North", "HOLD · close doorway first"))
    y_rail, y_base, y_flr = 68, 236, 256
    s.append(f'<rect x="24" y="{y_rail - 8}" width="604" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<rect x="24" y="{y_rail}" width="604" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
    s.append(f'<rect x="24" y="{y_base}" width="604" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
    s.append(f'<line x1="16" y1="{y_flr}" x2="640" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')

    s.append('<rect x="44" y="78" width="150" height="122" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
    s.append('<rect x="54" y="86" width="60" height="104" fill="#e6f2f8" stroke="#6b8ea3" stroke-width="1.5"/>')
    s.append('<rect x="124" y="86" width="60" height="104" fill="#e6f2f8" stroke="#6b8ea3" stroke-width="1.5"/>')
    s.append(_pill(119, 218, "Window pair stays", bg="#ffffff", fg="#355563", border="#c3d4cf", fs=15.5))

    s.append(_origin_pin(194, 40, y_flr, "0 in. north casing edge"))

    s.append('<rect x="228" y="106" width="136" height="150" fill="none" stroke="#c2511a" stroke-width="2" stroke-dasharray="6 4"/>')
    s.append('<rect x="260" y="68" width="76" height="64" fill="url(#holdHatch)" stroke="#c2511a" stroke-width="1.8"/>')
    s.append(_frame_rect(210, 78, 196, 94, dashed=True, label="", sub=""))
    s.append('<rect x="260" y="132" width="76" height="36" rx="2" fill="#dfe7ec" stroke="#314b59" stroke-width="2.2"/>')
    s.append(_pill(308, 98, "Pins-only riser", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=15.5))
    s.append(_pill(308, 155, "Dining Subpanel", bg="#ffffff", fg="#163949", border="#7f9aa8", fs=15.5))
    s.append(_frame_rect(210, 182, 196, 44, dashed=True, label="Lower 1 (HOLD)", sub="Fit base & rail first"))

    s.append(_frame_rect(420, 78, 194, 94, dashed=True, label="Upper 2", sub="41 to 100 in."))
    s.append(_frame_rect(420, 182, 194, 44, dashed=True, label="Lower 2", sub="13-1/2 to 37 in."))

    s.append(_pill(330, 284, "Close doorway flush first · 23-ga pins only above panel · no outlets", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=16.5))
    s.append("</svg>")
    return "".join(s)


def svg_bedroom_wall(kind: str) -> str:
    """Bedroom North headboard wall ('north') or South wall ('south') with 36 in. middle chair rail."""
    is_n = kind == "north"
    s = [_svg_open(f"Bedroom {'North headboard' if is_n else 'South'} wall with 36 inch middle chair rail", 304)]
    if is_n:
        s.append(_compass_header("North", "West", "East", "Plumb string = 0 in."))
        y_rail, y_chair, y_base, y_flr = 68, 171, 236, 256
        s.append(f'<rect x="24" y="{y_rail}" width="102" height="{y_base - y_rail}" fill="#f1f4f5" stroke="#9eb0b8" stroke-width="1.5"/>')
        s.append(f'<rect x="24" y="{y_base}" width="604" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<rect x="24" y="{y_rail - 8}" width="604" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append('<text x="75" y="132" font-size="16.5" fill="#46606c" text-anchor="middle">Closet</text>')
        s.append('<text x="75" y="152" font-size="16.5" fill="#46606c" text-anchor="middle">niche</text>')
        s.append('<text x="75" y="174" font-size="15.5" fill="#8c3d19" text-anchor="middle">(plain)</text>')

        wx, ww = 126, 502
        s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
        s.append(f'<line x1="16" y1="{y_flr}" x2="640" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
        s.append(f'<rect x="{wx}" y="{y_chair}" width="{ww}" height="9" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append(_origin_pin(wx, 40, y_flr, "0 in. niche line (self-return)"))

        # Side bays w=100, Centre bed bay w=260
        s.append(_frame_rect(140, 78, 100, 86, dashed=True, label="Upper 1", sub="41 to 100"))
        s.append(_frame_rect(254, 78, 246, 70, dashed=True, label="Upper 2 (over bed)", sub="55 to 100 in. · 67 in."))
        s.append(_frame_rect(514, 78, 100, 86, dashed=True, label="Upper 3", sub="41 to 100"))

        s.append('<rect x="268" y="156" width="218" height="80" rx="6" fill="#e9eff2" fill-opacity="0.7" stroke="#6c8794" stroke-width="1.6" stroke-dasharray="5 3"/>')
        s.append(_frame_rect(140, 187, 100, 42, dashed=True, label="Lower 1", sub=""))
        s.append(_frame_rect(254, 187, 246, 42, dashed=True, label="Lower 2 (OPEN)", sub="Keep or skip"))
        s.append(_frame_rect(514, 187, 100, 42, dashed=True, label="Lower 3", sub=""))
        s.append(_outlet_icon(190, 231))
        s.append(_outlet_icon(564, 231))
        s.append(_pill(330, 284, "36 in. chair rail · 4 in. clear above 51 in. headboard · 2 bedside outlets", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))
    else:
        s.append(_compass_header("South", "East", "West", "Tape ~120-5/8 in. span"))
        wx, ww, y_rail, y_chair, y_base, y_flr = 44, 572, 68, 171, 236, 256
        s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
        s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<line x1="28" y1="{y_flr}" x2="632" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
        s.append(f'<rect x="{wx}" y="{y_chair}" width="{ww}" height="9" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append(_origin_pin(wx, 40, y_flr, "0 in. East bay corner"))

        s.append(_frame_rect(60, 78, 158, 86, dashed=True, label="Upper 1", sub="41 to 100 in."))
        s.append(_frame_rect(232, 78, 196, 86, dashed=True, label="Upper 2", sub="Symmetrical 3 bays"))
        s.append(_frame_rect(442, 78, 158, 86, dashed=True, label="Upper 3", sub="41 to 100 in."))
        s.append(_frame_rect(60, 187, 158, 42, dashed=True, label="Lower 1", sub="13-1/2 to 31"))
        s.append(_frame_rect(232, 187, 196, 42, dashed=True, label="Lower 2", sub="17-1/2 in. tall"))
        s.append(_frame_rect(442, 187, 158, 42, dashed=True, label="Lower 3", sub="13-1/2 to 31"))
        s.append(_outlet_icon(520, 245))
        s.append(_pill(330, 284, "Corner-to-corner 36 in. chair rail · reuse horizontal baseboard outlet", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))

    s.append("</svg>")
    return "".join(s)


def svg_hallway_wall(kind: str) -> str:
    """Hallway East entry ('east'), North doorway ('north'), or South gallery ('south') wall."""
    s = [_svg_open(f"Hallway {kind} wall elevation with 41 inch gallery rail and 21 inch lower panels", 304)]
    y_rail, y_gal, y_base, y_flr = 68, 166, 236, 256
    if kind == "east":
        s.append(_compass_header("East", "North", "South", "Tape ~40-9/16 in. width"))
        wx, ww = 150, 360
        s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
        s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<line x1="110" y1="{y_flr}" x2="550" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
        s.append(f'<rect x="{wx}" y="{y_gal}" width="{ww + 6}" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2.2"/>')
        s.append(_origin_pin(wx, 40, y_flr, "0 in. inside corner (scribe)"))
        s.append('<rect x="172" y="136" width="14" height="20" rx="2" fill="#eef6fc" stroke="#145680" stroke-width="1.8"/>')
        s.append(_pill(340, 112, "Open upper wall for art", bg="#f3f9f7", fg="#1c4a52", border="#bdd8d1", fs=17))
        s.append(_pill(510, 154, "45-deg wrap", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=15.5, anchor="end"))
        s.append(_frame_rect(178, 180, 304, 50, dashed=False, double_inner=True,
                             label="Entry panel · 21 in. tall", sub="1 vs 2 outlines (OPEN)"))
        s.append(_pill(330, 284, "2-1/2 in. gallery rail (top 41 in.) · check entry door swing", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))
    elif kind == "north":
        s.append(_compass_header("North", "West", "East", "Tape 3 door stretches"))
        wx, ww = 34, 592
        s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
        s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<line x1="20" y1="{y_flr}" x2="640" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
        s.append(_origin_pin(wx, 40, y_flr, "0 in. outside wrap"))

        for dx, dw, dl1, dl2 in [(86, 120, "Bathroom door", "28 in. swings out"), (406, 122, "Laundry door", "bookcase sweep")]:
            s.append(f'<rect x="{dx - 8}" y="104" width="{dw + 16}" height="{y_flr - 104}" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
            s.append(f'<rect x="{dx}" y="112" width="{dw}" height="{y_flr - 112}" fill="#eef4f6" stroke="#7d96a1" stroke-width="1.5"/>')
            s.append(_pill(dx + dw / 2, 150, dl1, bg="#ffffff", fg="#163949", border="#b4cac4", fs=16))
            s.append(_pill(dx + dw / 2, 177, dl2, bg="#ffffff", fg="#355563", border="#c6d6d1", fs=15.5))

        s.append(f'<rect x="{wx}" y="{y_gal}" width="40" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append(f'<rect x="218" y="{y_gal}" width="176" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append(f'<rect x="540" y="{y_gal}" width="86" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append(_frame_rect(232, 184, 148, 44, dashed=False, label="Middle panel", sub="21 in. tall"))
        s.append('<text x="56" y="208" font-size="15.5" fill="#7c3b14" text-anchor="middle">Rail</text>')
        s.append('<text x="56" y="226" font-size="15.5" fill="#7c3b14" text-anchor="middle">only</text>')
        s.append('<text x="583" y="208" font-size="15.5" fill="#7c3b14" text-anchor="middle">Rail</text>')
        s.append('<text x="583" y="226" font-size="15.5" fill="#7c3b14" text-anchor="middle">only</text>')
        s.append(_pill(330, 284, "Stop rail 1/4 in. off casings (self-return) · 1 panel in middle only", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))
    else:
        s.append(_compass_header("South", "East", "West", "Divide span into 3 panels"))
        wx, ww = 34, 592
        s.append(f'<rect x="{wx}" y="{y_rail - 8}" width="{ww}" height="8" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<rect x="{wx}" y="{y_rail}" width="{ww}" height="{y_base - y_rail}" fill="#fcfdfb" stroke="#9ab5ae" stroke-width="1.4"/>')
        s.append(f'<rect x="{wx}" y="{y_base}" width="{ww}" height="20" fill="#ead9bc" stroke="#6c5636" stroke-width="1.6"/>')
        s.append(f'<line x1="20" y1="{y_flr}" x2="640" y2="{y_flr}" stroke="#1d3b49" stroke-width="2.2"/>')
        s.append(_origin_pin(wx, 40, y_flr, "0 in. East corner (self-return)"))

        s.append(f'<rect x="{wx}" y="{y_gal}" width="414" height="10" fill="#c7ece4" stroke="#095e55" stroke-width="2"/>')
        s.append('<rect x="330" y="132" width="20" height="20" rx="3" fill="#fff1de" stroke="#c2511a" stroke-width="2.2"/>')
        s.append(_pill(320, 118, "HOLD: open wire box (electrician)", bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=15.5))

        s.append(_frame_rect(50, 184, 118, 44, dashed=True, label="Panel 1", sub="Equal width"))
        s.append(_frame_rect(182, 184, 118, 44, dashed=True, label="Panel 2", sub="21 in. tall"))
        s.append(_frame_rect(314, 184, 118, 44, dashed=True, label="Panel 3", sub="Equal width"))
        s.append(_outlet_icon(241, 231))

        s.append(f'<rect x="454" y="80" width="122" height="{y_flr - 80}" fill="#ead9bc" stroke="#6c5636" stroke-width="1.8"/>')
        s.append('<rect x="462" y="86" width="106" height="20" fill="#e6f2f8" stroke="#6b8ea3" stroke-width="1.4"/>')
        s.append(f'<rect x="462" y="112" width="106" height="{y_flr - 112}" fill="#eef4f6" stroke="#7d96a1" stroke-width="1.5"/>')
        s.append(_pill(515, 160, "Dining door", bg="#ffffff", fg="#163949", border="#b4cac4", fs=15.5))
        s.append('<text x="602" y="180" font-size="15.5" fill="#5c747e" text-anchor="middle">Plain</text>')
        s.append('<text x="602" y="198" font-size="15.5" fill="#5c747e" text-anchor="middle">pier</text>')
        s.append(_pill(330, 284, "3 equal panels · 1 horizontal outlet · leave west pier plain", bg="#eef7f4", fg="#0b4f47", border="#b8d6cf", fs=16.5))

    s.append("</svg>")
    return "".join(s)


def svg_profile_candidates(room_kind: str) -> str:
    """Final Part diagram: 3 open store hardwood moulding candidates + fastening rule."""
    s = [_svg_open("Three open store hardwood frame profiles and nail vs angled pin fastening", 226)]
    s.append('<rect x="10" y="8" width="640" height="210" rx="10" fill="#f7fbf9" stroke="#c5dad4" stroke-width="1.5"/>')
    s.append('<text x="24" y="32" font-size="17.5" fill="#0b4f47">Shared store pick for all 4 rooms (owner chooses 1 hardwood profile)</text>')

    cards = [
        (22, "Choice A · Slim", "1-1/4 in. wide", "3/8 in. · raw wood", "18-ga brads: 1-1/2 in.", 22, 12),
        (232, "Choice B · Primed", "1-3/4 in. wide", "9/16 in. · primed", "18-ga brads: 1-3/4 in.", 32, 18),
        (442, "Choice C · Deep", "1-3/4 in. wide", "3/4 in. · raw wood", "18-ga brads: 2 in.", 32, 24),
    ]
    for cx, title, w_txt, t_txt, nail_txt, pw, pt in cards:
        s.append(f'<rect x="{cx}" y="45" width="196" height="128" rx="8" fill="#ffffff" stroke="#bfd5cf" stroke-width="1.5"/>')
        s.append(f'<text x="{cx + 12}" y="68" font-size="17" fill="#0b4f47">{esc(title)}</text>')
        s.append(f'<rect x="{cx + 12}" y="80" width="10" height="44" fill="#e5ecea" stroke="#7d959c"/>')
        s.append(f'<rect x="{cx + 22}" y="{102 - pw / 2:.1f}" width="{pt}" height="{pw}" rx="3" fill="#cfece5" stroke="#0b6b61" stroke-width="2.2"/>')
        s.append(f'<text x="{cx + 56}" y="97" font-size="16" fill="#163949">{esc(w_txt)}</text>')
        s.append(f'<text x="{cx + 56}" y="118" font-size="15.5" fill="#355563">{esc(t_txt)}</text>')
        s.append(f'<text x="{cx + 12}" y="154" font-size="15.5" fill="#7c3b14">{esc(nail_txt)}</text>')

    extra = (
        "Pocket cavities & subpanel riser: 23-ga opposing angled pins only"
        if room_kind in ("living", "dining")
        else ("Pair 3/4 in. thick middle chair rail if 3/4 in. frame is picked" if room_kind == "bedroom"
              else "Pair 2-1/2 in. gallery rail (9/16 to 3/4 in. thick) with frame pick")
    )
    s.append(_pill(330, 200, extra, bg="#fff1e3", fg="#7c310c", border="#e0a97c", fs=16.5))
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------------------
# Room Guided Plan Definitions (100% Spec-Aligned, Plain English, Lean Mobile Copy)
# ---------------------------------------------------------------------------

def build_room_specs(raw: dict[str, dict]) -> list[dict]:
    ld = raw["living-dining"]
    bd = raw["bedroom"]
    hw = raw["hallway"]
    assert ld["revision"] == "R3" and bd["revision"] == "R4" and hw["revision"] == "R5"

    return [
        {
            "slug": "living-room",
            "room_name": "Living Room",
            "rev": "R3",
            "stem": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN",
            "builder_html": "Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html",
            "pdf_name": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf",
            "parts": [
                {
                    "nav_short": "1 Start",
                    "nav_wide": "1 · Design & Start",
                    "kicker": "Living Room Trim · Guided Plan · Part 1 of 5",
                    "badge": "No middle chair rail · White color-drench",
                    "title": "Finished design & where to start",
                    "lead": "Two rows of painted picture-frame moulding sit between the existing 9-1/2 in. baseboard and upper picture rail, holding 4 in. gaps all around.",
                    "svg": svg_room_map_and_tiers("living"),
                    "cards": [
                        ("Finished parts on framed walls",
                         "Keep the 9-1/2 in. baseboard and upper picture rail (103-1/2 in. to 104 in. above the finished floor). Lower frames run 13-1/2 in. to 37 in. up; upper frames start at 41 in. and stop 4 in. below the rail."),
                        ("Work order around the room",
                         "Build 1 South fireplace wall first (already taped at 170 in.), move to 2 North wall, then finish 3 West pocket-door wall. Leave the East bay window plain for paint."),
                        ("Tape-fit with a 4 in. wood spacer block",
                         "Cut one 4 in. wood block first. Rest it on the baseboard and under the upper rail so every frame follows the existing plaster trim smoothly."),
                        ("Field decisions before cutting",
                         "Owner picks one shared store profile (Part 5). Confirm the 8 in. gap above the fireplace shelf, choose wide-middle (1 : 2 : 1) vs 3 equal bays on North while clearing the switch by 4 in., and test white paint samples."),
                    ],
                    "check": "Ready check: 4 in. spacer cut, pocket doors roll freely, horizontal outlets marked, and store profile chosen.",
                },
                {
                    "nav_short": "2 South",
                    "nav_wide": "2 · Fireplace Wall",
                    "kicker": "Living Room Trim · Guided Plan · Part 2 of 5",
                    "badge": "Start here · 170 in. taped wall",
                    "title": "South fireplace wall",
                    "lead": "Facing the fireplace: 0 in. is the left East bay corner and 170 in. is the right corner at the pocket-door wall.",
                    "svg": svg_south_builtin_wall("fireplace"),
                    "hold": "Re-tape floor-to-rail height (103-1/2 in. taped here vs 104 in. room height) and confirm the 8 in. gap above the 48-1/4 in. mantel shelf before cutting.",
                    "steps": [
                        ("Drop plumb lines 4 in. off the 65 in. mantel shelf ends",
                         "Measure 4 in. past each end of the 65 in. top shelf and snap plumb lines floor to rail so upper and lower side frames align cleanly (7-1/8 in. clear of the narrower fireplace body)."),
                        ("Check horizontal flank outlets & 4 in. corner margins",
                         "Mark 4 in. in from both room corners (each side bay is about 44-1/2 in. wide). Confirm East and West horizontal outlet plates sit inside the 4 in. band above the baseboard."),
                        ("Tape-fit & nail the four side frames",
                         "Cut 45-degree mitres to your marks: lower frames 13-1/2 in. to 37 in. above the finished floor (23-1/2 in. tall); upper frames 41 in. to 4 in. below the rail (58-1/2 in. tall at 103-1/2 in. rail). Tape-test, then brad-nail every 12 in. to 16 in."),
                        ("Fit the 65 in. Overmantel frame",
                         "Align outer vertical edges flush with the 65 in. mantel shelf ends, from 56-1/4 in. to 99-1/2 in. above the floor (43-1/4 in. tall). Tape-test level and pin tight."),
                    ],
                    "guard": "Watch out: never measure 4 in. off the narrower fireplace body — the upper frame will hit the 65 in. top shelf overhang.",
                    "check": "Pass check: 4 in. spacer fits at corners, baseboard, rail, and shelf ends; side frames line up plumb; mitres sit tight.",
                },
                {
                    "nav_short": "3 North",
                    "nav_wide": "3 · North Wall",
                    "kicker": "Living Room Trim · Guided Plan · Part 3 of 5",
                    "badge": "Tape full width & switch edge first",
                    "title": "North wall (hallway opening to bay)",
                    "lead": "Facing North: hook 0 in. on the outer right edge of the hallway casing and tape to the East bay corner (about 124 in. working span).",
                    "svg": svg_north_wall("living"),
                    "hold": "Confirm wide-middle (1 : 2 : 1) vs 3 equal bays before cutting, and hold Upper 1 at least 4 in. clear of the wall switch plate.",
                    "steps": [
                        ("Tape clear wall width & switch edge from 0 in.",
                         "Measure from the hallway outer casing edge (0 in.) to the East bay corner, then measure from 0 in. to the right edge of the wall switch at about 48 in. above the finished floor."),
                        ("Mark bay widths for the chosen layout",
                         "Subtract 16 in. (four 4 in. gaps) from taped width. For 1 : 2 : 1, give middle bay half and each side bay one quarter; for 3 equal bays, divide by three. Narrow or shift Upper 1 right to clear the switch by 4 in."),
                        ("Confirm horizontal North outlet & patch old hole",
                         "Verify the single horizontal North outlet sits centred in the 4 in. band above the baseboard (or verified existing spot) and patch the unused low hole flush."),
                        ("Tape-fit & nail all six frames",
                         "Mark lower frames (13-1/2 in. to 37 in. up) and upper frames (41 in. to 4 in. below the rail) with your 4 in. spacer block. Cut 45-degree mitres to your marks, tape-test, and nail."),
                    ],
                    "guard": "Watch out: never notch moulding around the switch plate, and never cut from the 124 in. estimate before taping.",
                    "check": "Pass check: at least 4 in. clear flat wall past the switch plate, vertical gaps plumb at 4 in., and old hole patched smooth.",
                },
                {
                    "nav_short": "4 West",
                    "nav_wide": "4 · Pocket-Door Wall",
                    "kicker": "Living Room Trim · Guided Plan · Part 4 of 5",
                    "badge": "HOLD: 23-ga angled pins only over pockets",
                    "title": "West pocket-door wall (to Dining Room)",
                    "lead": "Facing the pocket doors: 0 in. is the left South-west corner. Hollow pocket cavities sit behind both piers up to 88 in. above the finished floor.",
                    "svg": svg_pocket_wall("living"),
                    "hold": "Drive NO screws, brads, or finish nails into pocket cavities (9-1/2 in. to 88 in. high). Use only 23-gauge headless pins in opposing 30-degree angled pairs.",
                    "steps": [
                        ("Roll doors & plumb 4 in. off top head-casing ears",
                         "Slide both pocket doors full open and shut first. Drop plumb lines from each flared top head-casing ear tip, then mark 4 in. outward toward each corner for inner frame edges."),
                        ("Tape both pier widths separately",
                         "Mark 4 in. in from both inside corners and measure each pier width to your ear-clearance plumb line. Mark 13-1/2 in. to 37 in. lower and 41 in. to 4 in. below the rail."),
                        ("Pin with opposing angled 23-gauge headless pins",
                         "Dry-fit with painter's tape. Over pocket cavities, pin every 6 in. to 8 in. apart using opposing 30-degree angled 23-gauge headless pins sized to stop inside plaster and wood lath."),
                        ("Roll both pocket doors immediately",
                         "Right after pinning each pier, roll both doors all the way into and out of their pockets to confirm no pin tip touches a door slab."),
                    ],
                    "guard": "Watch out: measuring 4 in. off the side casing instead of the wider flared top ear pushes the upper frame under the ear overhang.",
                    "check": "Pass check: both pocket doors glide full-travel without rubbing, upper and lower stiles align plumb, and reveals hold 4 in.",
                },
                {
                    "nav_short": "5 Shop",
                    "nav_wide": "5 · Paint & Shopping",
                    "kicker": "Living Room Trim · Guided Plan · Part 5 of 5",
                    "badge": "Store profile open · 30 sticks this room",
                    "title": "Paint prep & shopping list",
                    "lead": "Wet-prep old trim for lead safety, fill and caulk seams clean, color-drench in the approved white shade, and pull from the shared four-room hardwood order.",
                    "svg": svg_profile_candidates("living"),
                    "steps": [
                        ("Wet-prep retained trim & patch plaster",
                         "Lay poly drop cloths, mist old painted baseboards, casings, and rails wet before scraping loose paint (never dry-sand old paint), and HEPA-vacuum."),
                        ("Fill pin holes, sand mitres & caulk seams",
                         "Fill holes and corner mitres flush with wood filler, sand corners smooth once dry, and tool a thin paintable caulk bead along plaster edges."),
                        ("Prime bare wood & apply white color-drench",
                         "Spot-prime raw wood and patches with stain-blocking primer. Once owner confirms the room-light white sample, paint walls, frames, trim, and the East bay window."),
                    ],
                    "table_title": "Shopping list · Living Room (30 sticks of 8 ft; 96 pooled across all 4 rooms)",
                    "table_rows": [
                        ("Choice A (open pick)", "About 1-1/4 in. x 3/8 in. raw hardwood · Lowe's item 105671", "30 sticks (8 ft)"),
                        ("Choice B (open pick)", "1-3/4 in. x 9/16 in. primed hardwood · Lowe's item 158485", "30 sticks (8 ft)"),
                        ("Choice C (open pick)", "1-3/4 in. x 3/4 in. raw hardwood · Lowe's item 123318", "30 sticks (8 ft)"),
                        ("Fasteners (match choice)", "18-ga brads on solid walls (1-1/2 in. A, 1-3/4 in. B, 2 in. C) + 23-ga pins on pocket walls (1 in. to 1-1/4 in. angled)", "1 box each"),
                        ("Prep supplies", "Painter's tape, wood filler, paintable caulk, stain-blocking primer, poly sheeting, damp wipes, 4 in. spacer block", "On site / restock"),
                    ],
                    "check": "Final check: flush mitres, smooth caulk lines on wavy plaster, pocket doors rolling clear, and uniform white sheen.",
                },
            ],
        },
        {
            "slug": "dining-room",
            "room_name": "Dining Room",
            "rev": "R3",
            "stem": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN",
            "builder_html": "Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html",
            "pdf_name": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf",
            "parts": [
                {
                    "nav_short": "1 Start",
                    "nav_wide": "1 · Design & Start",
                    "kicker": "Dining Room Trim · Guided Plan · Part 1 of 6",
                    "badge": "No middle chair rail · Shared profile with Living",
                    "title": "Finished design & where to start",
                    "lead": "Two tiers of painted picture-frame moulding match the Living Room heights (13-1/2 in. to 37 in. lower, 41 in. to 100 in. upper) between the 9-1/2 in. baseboard and 104 in. upper rail.",
                    "svg": svg_room_map_and_tiers("dining"),
                    "cards": [
                        ("Finished parts & shared profile",
                         "Uses the same store-chosen hardwood profile and white color-drench finish as the Living Room, holding 4 in. gaps above the 9-1/2 in. baseboard and below the 104 in. rail (above the finished floor)."),
                        ("Work order around the room",
                         "Start on 1 South buffet wall (taped at 145-11/16 in.), move to 2 North wall, then 3 East pocket-door wall. Keep 4 West Subpanel wall on HOLD until the former Kitchen doorway closes flush."),
                        ("Horizontal outlets & plain Subpanel wall",
                         "Three horizontal outlets sit in the 4 in. band above the baseboard (two flanking the South buffet, one on North). Install no outlets on the West Dining Subpanel wall."),
                        ("Field decisions & holds before cutting",
                         "Owner picks one shared store profile (Part 6). Re-tape South side gaps to both the 76-1/4 in. buffet mantel and 72 in. base, pick 2 vs 3 equal bays on North clearing the switch, and wait for West doorway drywall."),
                    ],
                    "check": "Ready check: 4 in. spacer cut, pocket doors tested, West doorway hold noted, and shared store profile chosen.",
                },
                {
                    "nav_short": "2 South",
                    "nav_wide": "2 · Buffet Wall",
                    "kicker": "Dining Room Trim · Guided Plan · Part 2 of 6",
                    "badge": "145-11/16 in. taped wall · Re-tape side gaps",
                    "title": "South built-in buffet wall",
                    "lead": "Facing the permanent 3-bay built-in buffet: 0 in. is the left South-east corner and 145-11/16 in. is the right corner at the Subpanel wall.",
                    "svg": svg_south_builtin_wall("buffet"),
                    "hold": "Re-tape both side gaps from corners to the 76-1/4 in. mantel ends AND 72 in. cabinet sides, and confirm the 8 in. gap above the 54-1/2 in. mantel top.",
                    "steps": [
                        ("Re-tape side gaps & plumb 4 in. off mantel ends",
                         "Measure corners to the 76-1/4 in. mantel ends and snap plumb lines 4 in. outside each mantel end. Subtract 8 in. from each side space for frame width (if under 12 in., leave flanks plain and check first)."),
                        ("Confirm horizontal East & West flank outlets",
                         "Verify both horizontal flank outlet plates sit cleanly in the 4 in. band above the 9-1/2 in. baseboard, clear of the 13-1/2 in. lower frame edge."),
                        ("Tape-fit & nail the four side flank frames",
                         "Mark lower frames 13-1/2 in. to 37 in. above the finished floor and upper frames 41 in. to 100 in. up. Cut 45-degree mitres to your taped marks, tape-test, and brad-nail."),
                        ("Fit the 76-1/4 in. Over-buffet frame",
                         "Align outer vertical edges flush with the 76-1/4 in. buffet mantel ends, from 62-1/2 in. to 100 in. above the floor (37-1/2 in. tall, 8 in. above the 54-1/2 in. mantel)."),
                    ],
                    "guard": "Watch out: never measure side frames off the 72 in. cabinet base — upper stiles will hit the wider 76-1/4 in. mantel overhang.",
                    "check": "Pass check: Over-buffet aligns with 76-1/4 in. mantel ends, flank stiles sit plumb 4 in. outside mantel ends, and outlets sit level.",
                },
                {
                    "nav_short": "3 North",
                    "nav_wide": "3 · North Wall",
                    "kicker": "Dining Room Trim · Guided Plan · Part 3 of 6",
                    "badge": "HOLD 4 in. off switch · 2 vs 3 bays open",
                    "title": "North wall (hallway door to corner)",
                    "lead": "Facing North: hook 0 in. on the outer right edge of the hallway-door casing and tape clear to the North-east corner (about 97 in. working span).",
                    "svg": svg_north_wall("dining"),
                    "hold": "Tape the wall switch edge just right of the door casing first (keep Upper 1 at least 4 in. clear), and confirm 2 equal bays vs 3 equal bays.",
                    "steps": [
                        ("Tape clear wall span & switch edge from 0 in.",
                         "Measure from the outer edge of the hallway-door casing (0 in.) to the North-east corner, and measure 0 in. to the right edge of the wall switch plate."),
                        ("Divide taped width for 2 bays or 3 bays",
                         "For 2 equal bays (drawn), subtract 12 in. and divide by 2. For 3 equal bays, subtract 16 in. and divide by 3. Shift or narrow Upper 1 right if needed to hold 4 in. clear of the switch."),
                        ("Verify horizontal North outlet & patch old hole",
                         "Confirm the single horizontal North outlet sits centred in the 4 in. band above the baseboard (or verified existing spot) and patch the unused low hole smooth."),
                        ("Tape-fit & nail upper and lower frames",
                         "Mark lower frames (13-1/2 in. to 37 in. above the finished floor) and upper frames (41 in. to 100 in. up) with your 4 in. spacer, cut 45-degree mitres, tape-test, and nail."),
                    ],
                    "guard": "Watch out: never notch Upper 1 around the switch plate, and never cut before taping actual hallway-door casing width.",
                    "check": "Pass check: full 4 in. flat clearance past the switch, equal bay widths across the wall, and unused hole patched flush.",
                },
                {
                    "nav_short": "4 East",
                    "nav_wide": "4 · Pocket-Door Wall",
                    "kicker": "Dining Room Trim · Guided Plan · Part 4 of 6",
                    "badge": "HOLD: 23-ga angled pins only over pockets",
                    "title": "East pocket-door wall (to Living Room)",
                    "lead": "Facing the pocket doors: 0 in. is the left North-east corner. The North and South piers are unequal widths — tape each pier separately.",
                    "svg": svg_pocket_wall("dining"),
                    "hold": "Drive NO screws, brads, or finish nails into pocket cavities (9-1/2 in. to 88 in. above the finished floor). Fasten with opposing 30-degree angled 23-gauge headless pins only.",
                    "steps": [
                        ("Roll doors & plumb 4 in. off top ear tips",
                         "Slide both pocket doors full open and closed first. Drop plumb lines from each flared top head-casing ear tip, then mark 4 in. outward toward each corner."),
                        ("Tape North pier and South pier separately",
                         "Mark 4 in. in from both corners and measure each pier width on its own (North pier is wider than South pier). Mark 13-1/2 in. to 37 in. lower and 41 in. to 100 in. upper."),
                        ("Fasten over pockets with angled 23-gauge pins",
                         "Dry-fit with painter's tape, then pin every 6 in. to 8 in. apart using opposing 30-degree angled 23-gauge headless pins stopping inside plaster and wood lath."),
                        ("Roll-test both pocket doors immediately",
                         "Slide both pocket doors fully into and out of their pockets right after pinning each frame to confirm clear travel."),
                    ],
                    "guard": "Watch out: never cut both piers the same width, and never measure 4 in. off the side casing instead of the flared top ear.",
                    "check": "Pass check: both pocket doors roll full-travel without rubbing, plumb 4 in. ear margin top-to-bottom, and tight mitres.",
                },
                {
                    "nav_short": "5 West",
                    "nav_wide": "5 · Subpanel Wall",
                    "kicker": "Dining Room Trim · Guided Plan · Part 5 of 6",
                    "badge": "HOLD until doorway closes · Pins only over riser",
                    "title": "West window & Dining Subpanel wall",
                    "lead": "Facing West: keep the window pair on the left as-is. Hook 0 in. on the north edge of the window casing once the former Kitchen doorway closes flush.",
                    "svg": svg_dining_west_subpanel(),
                    "hold": "HOLD until the former Kitchen doorway infill is framed and drywalled flush, and use ONLY 23-gauge angled pins across the cable riser bay above the Dining Subpanel.",
                    "steps": [
                        ("Fit infill baseboard & upper rail after drywall",
                         "Check the salvaged South-wall baseboard piece first before cutting new 9-1/2 in. primed pine baseboard across the closed doorway, and fit matched 104 in. upper rail."),
                        ("Tape span from window casing (0 in.) & panel cover",
                         "Measure north window casing edge (0 in.) to North-west corner (about 91-1/2 in.) and measure the Dining Subpanel cover (about 54 in. to 76 in. above the finished floor) so Upper 1 clears it cleanly."),
                        ("Tape-fit Lower 1, Lower 2 & Upper 2 (no outlets)",
                         "Leave window stool, apron, and south baseboard untouched, and install no outlets on this wall. Nail Lower 1, Lower 2 (13-1/2 in. to 37 in.) and Upper 2 (41 in. to 100 in.)."),
                        ("Pin Upper 1 over cable riser with 23-gauge pins ONLY",
                         "Keep Upper 1 unbroken around the Dining Subpanel cover. From the panel top (76 in.) to ceiling, fasten ONLY with opposing angled 23-gauge headless pins — never nails or screws."),
                    ],
                    "guard": "Watch out: never drive brads, finish nails, or screws above the Dining Subpanel where feeder and branch cables run up.",
                    "check": "Pass check: infill trim aligns flush, Dining Subpanel door opens 90 degrees clear, and cable riser zone has pins only.",
                },
                {
                    "nav_short": "6 Shop",
                    "nav_wide": "6 · Paint & Shopping",
                    "kicker": "Dining Room Trim · Guided Plan · Part 6 of 6",
                    "badge": "Store profile open · 34 or 36 sticks",
                    "title": "Paint prep & shopping list",
                    "lead": "Wet-prep retained trim, fill and caulk seams smooth, color-drench in the shared white finish, and pull from the pooled four-room hardwood order.",
                    "svg": svg_profile_candidates("dining"),
                    "steps": [
                        ("Lead-safe wet prep on retained trim",
                         "Lay poly sheeting, mist painted baseboards, casings, buffet trim, and upper rails wet before scraping loose paint, and HEPA-vacuum."),
                        ("Fill pin holes, sand mitres & caulk seams",
                         "Fill holes and mitres flush, sand smooth once dry, and tool a thin paintable caulk bead along plaster and doorway drywall edges."),
                        ("Prime bare wood & apply white color-drench",
                         "Prime raw wood and new doorway drywall with stain-blocking primer, then paint walls and trim in the approved white shade matching Living Room."),
                    ],
                    "table_title": "Shopping list · Dining Room (34 sticks for 2-bay North, 36 for 3-bay; 96 pooled all 4 rooms)",
                    "table_rows": [
                        ("Choice A (open pick)", "About 1-1/4 in. x 3/8 in. raw hardwood · Lowe's item 105671", "34 or 36 sticks (8 ft)"),
                        ("Choice B (open pick)", "1-3/4 in. x 9/16 in. primed hardwood · Lowe's item 158485", "34 or 36 sticks (8 ft)"),
                        ("Choice C (open pick)", "1-3/4 in. x 3/4 in. raw hardwood · Lowe's item 123318", "34 or 36 sticks (8 ft)"),
                        ("Doorway infill trim", "Check salvaged South baseboard piece first; else 1 stick (8 ft) 9-1/2 in. primed pine base + 1 stick matched upper rail", "Verify salvage"),
                        ("Fasteners & prep", "18-ga brads (solid walls), 23-ga pins (pocket & subpanel riser), tape, filler, caulk, primer, 4 in. spacer", "1 set"),
                    ],
                    "check": "Final check: doorway infill blends cleanly, pocket doors and Subpanel door swing clear, and white sheen reads uniform.",
                },
            ],
        },
        {
            "slug": "bedroom",
            "room_name": "Bedroom",
            "rev": "R4",
            "stem": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN",
            "builder_html": "Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html",
            "pdf_name": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf",
            "parts": [
                {
                    "nav_short": "1 Start",
                    "nav_wide": "1 · Design & Start",
                    "kicker": "Bedroom Trim · Guided Plan · Part 1 of 4",
                    "badge": "36 in. middle chair rail · Dark color-drench",
                    "title": "Finished design & where to start",
                    "lead": "Only the North headboard wall and South wall get two-tier picture frames split by a middle chair rail centred 36 in. above the finished floor, painted dark.",
                    "svg": svg_room_map_and_tiers("bedroom"),
                    "cards": [
                        ("Finished parts on the two framed walls",
                         "Keep the 9-1/2 in. baseboard and 104 in. upper rail. Add a 2 in. middle chair rail centred 36 in. above the finished floor (35 in. to 37 in.). Lower frames run 13-1/2 in. to 31 in.; upper frames run 41 in. to 100 in. (55 in. to 100 in. over bed)."),
                        ("Where to frame & what stays plain",
                         "Build 1 North headboard wall first, then 2 South wall. Leave East bay window paint-only, and keep West entry wall and closet niche plain (closet ceiling stays open for temporary attic access)."),
                        ("Three horizontal outlets",
                         "Two horizontal bedside outlets sit in the 4 in. band above the baseboard on North; South reuses its existing baseboard opening horizontally."),
                        ("Field decisions before cutting",
                         "Owner picks shared store frame profile plus chair-rail stock (Part 4), chooses whether to keep or skip Lower 2 behind the bed, and approves the dark paint sample in room light."),
                    ],
                    "check": "Ready check: plumb string ready for closet-niche line, closet ceiling hold noted, and chair-rail thickness matched to frame choice.",
                },
                {
                    "nav_short": "2 North",
                    "nav_wide": "2 · Headboard Wall",
                    "kicker": "Bedroom Trim · Guided Plan · Part 2 of 4",
                    "badge": "0 in. plumb string at niche · Lower 2 open",
                    "title": "North headboard wall",
                    "lead": "Facing North: hang a plumb string from the West entry wall face to mark 0 in. at the closet-niche line, and tape right to the East bay corner (about 122-1/8 in.).",
                    "svg": svg_bedroom_wall("north"),
                    "hold": "Keep the closet niche plain drywall (ceiling open for temporary attic access), and check whether owner wants Lower 2 installed behind the bed before cutting it.",
                    "steps": [
                        ("Drop plumb string for 0 in. & tape to bay corner",
                         "Hang a plumb string flush with the West entry wall face to mark 0 in. at the closet opening, then tape full length to the East bay corner and mark the centreline."),
                        ("Fit middle chair rail at 36 in. with left self-return",
                         "Install the middle chair rail centred 36 in. above the finished floor from 0 in. to the East bay corner. Finish 0 in. with a neat 45-degree mitred self-return; scribe the bay corner."),
                        ("Check bedside outlets & fit left/right side bays",
                         "Verify West and East horizontal bedside outlets sit centred in the 4 in. band above the baseboard. Fit Lower 1 and Lower 3 (13-1/2 in. to 31 in.) and Upper 1 and Upper 3 (41 in. to 100 in.)."),
                        ("Fit Upper 2 over bed (55 to 100 in.) & check Lower 2",
                         "Centre the 67 in. wide Upper 2 frame from 55 in. to 100 in. above the floor (4 in. clear above a 51 in. headboard). Add Lower 2 (67 in. x 17-1/2 in.) only if selected."),
                    ],
                    "guard": "Watch out: never run trim into the closet niche, and never drop Upper 2 below 55 in. where a headboard sits.",
                    "check": "Pass check: chair rail self-returns cleanly at 0 in. line, Upper 2 holds 55 in. bottom height, and bedside plates clear trim.",
                },
                {
                    "nav_short": "3 South",
                    "nav_wide": "3 · South Wall",
                    "kicker": "Bedroom Trim · Guided Plan · Part 3 of 4",
                    "badge": "Shared Living wall · Scan before nailing",
                    "title": "South wall (opposite bed)",
                    "lead": "Facing South: hook 0 in. at the left East bay corner and measure corner-to-corner to the right West entry corner (about 120-5/8 in. working span).",
                    "svg": svg_bedroom_wall("south"),
                    "hold": "This wall backs the Living Room North wall — scan for studs, cables, and pipes before driving brads.",
                    "steps": [
                        ("Tape corner-to-corner width & scan shared wall",
                         "Measure clear length from East bay corner (0 in.) to West entry corner, mark the wall centreline, and scan framing bays before nailing."),
                        ("Confirm reused horizontal South baseboard outlet",
                         "Verify the existing right-side baseboard receptacle opening sits horizontally and patch any unused plaster holes smooth."),
                        ("Scribe & fasten 36 in. middle chair rail corner-to-corner",
                         "Set the middle chair rail centred 36 in. above the finished floor (parallel to retained trim), scribing both ends snug into the inside corners."),
                        ("Divide into 3 symmetrical bays & fit six frames",
                         "Hold 4 in. margins at corners and between bays, then tape-fit and nail Lower 1 to Lower 3 (13-1/2 in. to 31 in.) and Upper 1 to Upper 3 (41 in. to 100 in.)."),
                    ],
                    "guard": "Watch out: check local floor-to-rail height and chair-rail gap with your 4 in. spacer block before cutting vertical pieces.",
                    "check": "Pass check: continuous chair rail scribed tight at both corners, 3 symmetrical bays with 4 in. gaps, and baseboard outlet clear.",
                },
                {
                    "nav_short": "4 Shop",
                    "nav_wide": "4 · Paint & Shopping",
                    "kicker": "Bedroom Trim · Guided Plan · Part 4 of 4",
                    "badge": "Dark color-drench · 22 or 20 sticks",
                    "title": "Dark paint prep & shopping list",
                    "lead": "Tool filler and caulk extra flat (dark paint shows ridges), color-drench walls and trim in the approved dark shade, and match chair-rail depth to the frame pick.",
                    "svg": svg_profile_candidates("bedroom"),
                    "steps": [
                        ("Wet-prep old trim & keep closet ceiling open",
                         "Lay poly sheeting, mist retained baseboards, casings, and rails wet before scraping, HEPA-vacuum, and leave the closet ceiling open while attic hold applies."),
                        ("Sand mitres flat & tool caulk thin for dark paint",
                         "Sand filled mitres completely flush and wipe paintable caulk beads tight along plaster seams so dark side-lit walls show no ridges."),
                        ("Tinted primer & dark color-drench coats",
                         "Prime raw wood and patches with grey-tinted primer, confirm owner's room-light dark sample board, and paint walls, frames, chair rail, trim, and East bay window."),
                    ],
                    "table_title": "Shopping list · Bedroom (22 sticks with behind-bed frame, 20 without; 96 pooled all 4 rooms)",
                    "table_rows": [
                        ("Choice A (open pick)", "About 1-1/4 in. x 3/8 in. raw hardwood · Lowe's item 105671", "22 or 20 sticks (8 ft)"),
                        ("Choice B (open pick)", "1-3/4 in. x 9/16 in. primed hardwood · Lowe's item 158485", "22 or 20 sticks (8 ft)"),
                        ("Choice C (open pick)", "1-3/4 in. x 3/4 in. raw hardwood · Lowe's item 123318", "22 or 20 sticks (8 ft)"),
                        ("Middle chair rail (36 in.)", "Nominal 2 in. hardwood chair rail (at least 3/4 in. thick if Choice C is picked so frames sit flush or recessed)", "3 (12 ft) or 4 (8 ft)"),
                        ("Fasteners & dark prep", "18-ga brads (1-1/2 in. to 2 in.), 23-ga pins for mitres/self-return, tinted primer, filler, caulk, 4 in. spacer", "1 set"),
                    ],
                    "check": "Final check: chair rail meets or exceeds frame thickness, dark finish reads even with smooth caulk seams, and closet ceiling stays open.",
                },
            ],
        },
        {
            "slug": "hallway",
            "room_name": "Hallway",
            "rev": "R5",
            "stem": "Unit4-Hallway-Trim-Guided-Plan_R5_EN",
            "builder_html": "Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html",
            "pdf_name": "Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf",
            "parts": [
                {
                    "nav_short": "1 Start",
                    "nav_wide": "1 · Design & Start",
                    "kicker": "Hallway Trim · Guided Plan · Part 1 of 5",
                    "badge": "41 in. gallery rail · Open upper art wall",
                    "title": "Finished design & where to start",
                    "lead": "A 2-1/2 in. gallery chair rail sits at 41 in. top height above the finished floor over 21 in. lower panels, keeping the upper wall open for art.",
                    "svg": svg_room_map_and_tiers("hallway"),
                    "cards": [
                        ("Finished parts on Hallway walls",
                         "Keep original 9-1/2 in. baseboard, door casings, and 104 in. upper rail (no crown). Gallery rail runs 38-1/2 in. to 41 in. above the finished floor; lower panels run 13-1/2 in. to 34-1/2 in. up."),
                        ("Work order down the corridor",
                         "Start at 1 East entry wall (scribing left corner and wrapping right outside corner at 45 degrees), move along 2 North doorway wall, then finish 3 South gallery wall."),
                        ("Door swing & 1/4 in. self-return rule",
                         "Stop the gallery rail 1/4 in. clear of every door casing with a mitred self-return, and test entry door, outward 28 in. Bathroom door, and Laundry bookcase door swings first."),
                        ("Field decisions & electrician hold",
                         "Owner picks shared store frame profile plus 2-1/2 in. gallery rail stock (Part 5), picks 1 vs 2 outlines on East entry panel, and electrician clears the South open wire box before patching."),
                    ],
                    "check": "Ready check: 4 in. spacer cut, all hall doors swung open to verify clearances, and South wire box flagged for electrician.",
                },
                {
                    "nav_short": "2 East",
                    "nav_wide": "2 · East Entry Wall",
                    "kicker": "Hallway Trim · Guided Plan · Part 2 of 5",
                    "badge": "45-deg outside wrap · 1 vs 2 outlines open",
                    "title": "East entry wall (facing unit door)",
                    "lead": "Facing East at the entry: 0 in. is the left lightwell inside corner and about 40-9/16 in. is the right outside corner turning down the hall.",
                    "svg": svg_hallway_wall("east"),
                    "hold": "Swing the unit entry door open first to check clearance, and confirm single outline (recommended) vs double inner outline before cutting an inner ring.",
                    "steps": [
                        ("Tape corner-to-corner width & test entry door swing",
                         "Measure left inside corner (0 in.) to right outside corner, note switch or intercom above 41 in., and swing the entry door full open against the wall."),
                        ("Scribe gallery rail on left & wrap right corner at 45 deg",
                         "Set the 2-1/2 in. gallery rail from 38-1/2 in. to 41 in. above the finished floor. Scribe the left end tight and cut a 45-degree outside mitre on the right corner."),
                        ("Tape-fit the 21 in. tall lower Entry panel",
                         "Hold 4 in. above the baseboard (13-1/2 in. bottom), 4 in. below the rail (34-1/2 in. top), and 4 in. in from both corners. Cut 45-degree mitres, tape-test, and brad-nail."),
                        ("Keep single outline or add 2 in. inner ring if chosen",
                         "Stop at one outline matching all other rooms unless owner chooses the double-outline option (second ring 2 in. inside outer edge; keep upper wall open for art)."),
                    ],
                    "guard": "Watch out: cut the outside corner slightly long and dry-fit with the North rail piece first so the 45-degree wrap closes tight.",
                    "check": "Pass check: entry door opens clear of rail, right outside mitre wraps flush at 41 in. top, and upper art wall stays open.",
                },
                {
                    "nav_short": "3 North",
                    "nav_wide": "3 · North Doorway Wall",
                    "kicker": "Hallway Trim · Guided Plan · Part 3 of 5",
                    "badge": "1 middle panel only · End stretches rail only",
                    "title": "North doorway wall (Bath & Laundry doors)",
                    "lead": "Facing North: 0 in. is the left west outside corner wrapping from the Entry wall, running past the Bathroom and Laundry doors to the Bedroom corner.",
                    "svg": svg_hallway_wall("north"),
                    "hold": "Swing the 28 in. outward-opening Bathroom door and the Laundry bookcase door through full travel before pinning rail returns or lower trim.",
                    "steps": [
                        ("Tape all three stretches & test both door swings",
                         "Measure actual corner-to-casing and casing-to-casing spans across west, middle, and east stretches. Check Bathroom door stop and Laundry bookcase sweep clearances."),
                        ("Wrap west rail & stop 1/4 in. before Bath casing",
                         "Mate the 45-degree outside corner mitre at 41 in. above the finished floor and stop 1/4 in. clear of the Bathroom west casing with a tiny 45-degree mitred self-return."),
                        ("Fit middle & east gallery rail stretches at 41 in. top",
                         "Run the middle and east stretches at 41 in. top, stopping 1/4 in. clear of every door casing with mitred self-returns and scribing into the Bedroom corner."),
                        ("Frame 1 lower panel on the middle stretch ONLY",
                         "On the wide middle stretch between doors, tape-fit one lower panel (13-1/2 in. to 34-1/2 in. up, 4 in. off both casings). Leave narrow west and east stretches rail only."),
                    ],
                    "guard": "Watch out: never butt square-cut rail ends hard into door casings — stop 1/4 in. shy and pin a tiny mitred self-return.",
                    "check": "Pass check: all three rail stretches sit level at 41 in. top, both doors swing clear, and only the middle stretch has a lower panel.",
                },
                {
                    "nav_short": "4 South",
                    "nav_wide": "4 · South Gallery Wall",
                    "kicker": "Hallway Trim · Guided Plan · Part 4 of 5",
                    "badge": "HOLD: open wire box · 3 equal lower panels",
                    "title": "South gallery wall (three panels & outlet)",
                    "lead": "Facing South: hook 0 in. at the left east outside corner (Living return stays plain) and tape right to the Dining door casing (about 106-5/16 in.).",
                    "svg": svg_hallway_wall("south"),
                    "hold": "HOLD: do NOT patch over the switch-height open wire box above the rail until the electrician confirms it is inactive and clears it for patching.",
                    "steps": [
                        ("Check electrician HOLD & horizontal Hallway outlet",
                         "Wait for electrician clearance before patching the high open wire box flush. Confirm the horizontal Hallway outlet opposite Bathroom sits centred in the 4 in. band above the baseboard."),
                        ("Tape clear span from 0 in. corner to Dining casing",
                         "Measure from the east outside corner (0 in.) to the outer left edge of the Dining door casing. Leave both the Living return and the short west pier past Dining plain."),
                        ("Fit gallery rail at 41 in. top with self-returns both ends",
                         "Run the 2-1/2 in. gallery rail (38-1/2 in. to 41 in. above the finished floor) from 0 in. to 1/4 in. short of the Dining casing, with mitred self-returns at BOTH ends."),
                        ("Divide taped span equally into Panel 1, Panel 2 & Panel 3",
                         "Subtract 16 in. (four 4 in. gaps) from your taped span and divide by 3 for equal widths. Tape-fit and nail all three lower panels from 13-1/2 in. to 34-1/2 in. up."),
                    ],
                    "guard": "Watch out: never wrap the South rail around into the Living Room return, and never add trim west of the Dining door.",
                    "check": "Pass check: Panels 1, 2, and 3 measure identical widths with 4 in. gaps, horizontal outlet clears Panel 2, and upper wall stays open.",
                },
                {
                    "nav_short": "5 Shop",
                    "nav_wide": "5 · Paint & Shopping",
                    "kicker": "Hallway Trim · Guided Plan · Part 5 of 5",
                    "badge": "White color-drench · 8 frame sticks + rail",
                    "title": "Paint prep & shopping list",
                    "lead": "Wet-prep retained doors and trim, crisp up the outside mitre and casing self-returns, paint in the shared white palette, and match gallery rail depth to the frame pick.",
                    "svg": svg_profile_candidates("hallway"),
                    "steps": [
                        ("Lead-safe wet prep & flush plaster patching",
                         "Lay poly sheeting, mist retained baseboards, casings, and upper rails wet before scraping, patch electrician-cleared holes smooth, and HEPA-vacuum."),
                        ("Sand outside wrap & self-returns crisp, then caulk",
                         "Cross-pin and sand the west outside corner mitre and all door-casing self-returns crisp, fill holes, and tool a thin paintable caulk bead along plaster seams."),
                        ("Prime bare wood & apply white color-drench",
                         "Spot-prime raw wood and patches with stain-blocking primer, then paint walls, panels, gallery rail, baseboards, and upper rail in the approved white shade."),
                    ],
                    "table_title": "Shopping list · Hallway (8 sticks covers 1 or 2 entry outlines; 96 pooled all 4 rooms)",
                    "table_rows": [
                        ("Choice A (open pick)", "About 1-1/4 in. x 3/8 in. raw hardwood · Lowe's item 105671", "8 sticks (8 ft)"),
                        ("Choice B (open pick)", "1-3/4 in. x 9/16 in. primed hardwood · Lowe's item 158485", "8 sticks (8 ft)"),
                        ("Choice C (open pick)", "1-3/4 in. x 3/4 in. raw hardwood · Lowe's item 123318", "8 sticks (8 ft)"),
                        ("Gallery rail (41 in. top)", "2-1/2 in. hardwood chair rail (9/16 in. to 3/4 in. thick matched to frame choice so panels never sit proud)", "3 (12 ft) or 4 (8 ft)"),
                        ("Fasteners & prep", "18-ga brads (1-1/2 in. to 2 in.), 23-ga pin nailer for mitred self-returns, filler, caulk, primer, 4 in. spacer", "1 set"),
                    ],
                    "check": "Final check: 41 in. rail top aligns with adjacent rooms, all self-returns sit clean 1/4 in. off casings, and doors swing freely.",
                },
            ],
        },
    ]


# ---------------------------------------------------------------------------
# HTML + CSS Renderer (390x844 Mobile Single-Part Focus + 1-Page-Per-Part Print)
# ---------------------------------------------------------------------------

CSS = """
*{box-sizing:border-box}
html{scroll-padding-top:64px;background:#edf3f1;color:#142d39;font:16px/1.44 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
body{margin:0}
a{color:#08665c;text-underline-offset:3px}
nav.partbar{position:sticky;top:0;z-index:10;background:#102e3d;color:#fff;padding:4px 8px;display:flex;justify-content:center;align-items:center;gap:4px;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch}
nav.partbar a{color:inherit;text-decoration:none;line-height:1.15;font-weight:700;font-size:13.5px;border-radius:8px;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:6px 9px;white-space:nowrap}
nav.partbar a:hover,nav.partbar a[aria-current="location"]{background:#c9f4e9;color:#0d353b}
nav.partbar a.all-btn{border:1px solid #6b9199}
main{max-width:960px;margin:0 auto;padding:14px 14px 26px}
section.sheet{background:#fff;border:1px solid #cbdad6;padding:20px 22px;border-radius:14px;margin:0 0 18px}
body[data-view="single"] section.sheet:not(.is-active){display:none}
header.part-head{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;color:#0e675d;font-size:13px;font-weight:750;letter-spacing:.04em;text-transform:uppercase}
header.part-head em{font-style:normal;font-size:12.5px;font-weight:700;letter-spacing:0;text-transform:none;color:#7a3815;background:#fff1de;padding:3px 9px;border-radius:999px}
h1{font-size:clamp(22px,3vw,29px);line-height:1.14;letter-spacing:-.02em;margin:6px 0 5px;color:#102935}
p.lead{font-size:15.5px;line-height:1.38;margin:0 0 10px;color:#325260}
figure.hero-svg{margin:0 0 11px;background:#ffffff;border:1px solid #c6d8d3;border-radius:11px;padding:6px;overflow:hidden}
figure.hero-svg svg{display:block;width:100%;height:auto}
svg text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;font-weight:700}
.hold-bar{background:#fff4e2;border:1px solid #e7c288;border-left:5px solid #c46216;border-radius:9px;padding:8px 11px;font-size:14.5px;line-height:1.36;color:#572c0c;margin:0 0 11px}
.hold-bar strong{color:#442006}
.grid-cards{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 10px}
.step-box{background:#f8fbfa;border:1px solid #cfe0dc;border-radius:10px;padding:10px 12px;display:flex;flex-direction:column;gap:4px}
.step-top{display:flex;align-items:center;gap:8px}
.step-num{display:inline-flex;align-items:center;justify-content:center;background:#0c6e62;color:#fff;font-size:12.5px;font-weight:800;padding:2px 9px;border-radius:999px;white-space:nowrap}
.step-box h2{font-size:16px;line-height:1.22;margin:0;color:#102935}
.step-box p{font-size:14.6px;line-height:1.38;margin:0;color:#21404e}
.guard-bar{background:#fff6e8;border-left:4px solid #c25b16;border-radius:8px;padding:7px 11px;font-size:14.3px;line-height:1.35;color:#592d0d;margin:0 0 8px}
.check-bar{background:#eaf7f3;border:1px solid #bce0d6;border-left:4px solid #0b6b61;border-radius:8px;padding:8px 11px;font-size:14.4px;line-height:1.36;color:#123e3a;margin:0}
.shop-wrap{margin:0 0 10px}
.shop-wrap h2{font-size:15.5px;margin:0 0 6px;color:#0b4f47}
table.shop-tbl{width:100%;border-collapse:collapse;font-size:14px}
table.shop-tbl th,table.shop-tbl td{border-bottom:1px solid #cfe0dc;padding:6px 7px;text-align:left;vertical-align:top}
table.shop-tbl th{background:#e7f4f0;color:#0b4d45;font-weight:750;font-size:13.2px}
table.shop-tbl td.qty{font-weight:750;color:#0a5c53;white-space:nowrap}
footer.part-foot{margin-top:11px;padding-top:8px;border-top:1px solid #d0dfdb;display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;font-size:13.8px;color:#3d5c69}
.foot-actions{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.btn-act{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:6px 11px;border-radius:8px;border:1px solid #b5ceca;background:#f4faf8;color:#0d4942;font:700 13.8px/1.15 inherit;text-decoration:none;cursor:pointer;white-space:nowrap}
.btn-act.primary{background:#0c6e62;border-color:#0c6e62;color:#fff}
.btn-act:hover{filter:brightness(0.96)}
a:focus-visible,button:focus-visible{outline:3px solid #ec853a;outline-offset:2px}
.mini{display:none}
@media(prefers-color-scheme:dark){
 html{background:#10171a;color:#e7eff1}
 a{color:#7cd8cd}
 nav.partbar{background:#0b202b;color:#f1f6f5}
 nav.partbar a:hover,nav.partbar a[aria-current="location"]{background:#7cd8cd;color:#0b202b}
 section.sheet{background:#172227;border-color:#304751}
 header.part-head{color:#7cd8cd}
 header.part-head em{background:#3c2515;color:#ffd6ae}
 h1{color:#f1f7f9}
 p.lead{color:#bed1d9}
 figure.hero-svg{background:#ffffff;border-color:#38535e}
 .hold-bar{background:#382413;border-color:#744e27;border-left-color:#f09641;color:#ffe6c8}
 .hold-bar strong{color:#fff4e4}
 .step-box{background:#1c292f;border-color:#324a54}
 .step-num{background:#7cd8cd;color:#0b242a}
 .step-box h2{color:#f0f6f8}
 .step-box p{color:#d7e5ea}
 .guard-bar{background:#362313;border-left-color:#ee8d40;color:#ffe3c4}
 .check-bar{background:#152f31;border-color:#2c5659;border-left-color:#7cd8cd;color:#dcf3ee}
 .shop-wrap h2{color:#8ce5da}
 table.shop-tbl th{background:#173539;color:#92e6db;border-bottom-color:#2e555d}
 table.shop-tbl td{border-bottom-color:#2c434d;color:#dce8ec}
 table.shop-tbl td.qty{color:#8ce5da}
 footer.part-foot{border-top-color:#304751;color:#adc2cb}
 .btn-act{background:#1e2e35;border-color:#3e5b66;color:#9de8de}
 .btn-act.primary{background:#7cd8cd;border-color:#7cd8cd;color:#0b242a}
}
@media(max-width:740px){
 html{font-size:15.5px;scroll-padding-top:56px}
 main{padding:6px 8px 16px}
 section.sheet{padding:12px 12px 11px;border-radius:11px;margin-bottom:12px}
 nav.partbar{gap:2px;padding:3px 4px;justify-content:flex-start}
 nav.partbar a{font-size:11.8px;padding:5px 6px;min-width:44px}
 .mini{display:inline}
 .wide{display:none}
 header.part-head{font-size:11.8px}
 header.part-head em{font-size:11.8px;padding:2px 8px}
 h1{font-size:21px;margin:4px 0}
 p.lead{font-size:14.4px;margin-bottom:8px}
 figure.hero-svg{padding:4px;margin-bottom:9px}
 .hold-bar{font-size:13.8px;padding:7px 9px;margin-bottom:9px}
 .grid-cards{grid-template-columns:1fr;gap:8px;margin-bottom:9px}
 .step-box{padding:9px 10px}
 .step-box h2{font-size:15.2px}
 .step-box p{font-size:14.2px;line-height:1.36}
 .guard-bar,.check-bar{font-size:13.8px;padding:7px 9px}
 table.shop-tbl{font-size:13px}
 table.shop-tbl th,table.shop-tbl td{padding:5px 5px}
 table.shop-tbl td.qty{white-space:normal}
 footer.part-foot{font-size:12.8px;margin-top:9px;padding-top:7px}
 .btn-act{font-size:13px;padding:5px 9px}
}
@page{size:letter portrait;margin:.32in}
@media print{
 *{print-color-adjust:exact;-webkit-print-color-adjust:exact}
 html,body,main{background:#fff!important;color:#142d39!important;margin:0!important;padding:0!important;max-width:none!important;font:9.5pt/1.28 Arial,sans-serif}
 nav.partbar,.screen-only{display:none!important}
 body[data-view="all"] section.sheet{display:block!important;background:#fff!important;border:0!important;padding:0!important;margin:0!important;border-radius:0!important;break-after:page;page-break-after:always}
 body[data-view="all"] section.sheet:last-child{break-after:auto;page-break-after:auto}
 body[data-view="single"] section.sheet.is-active{display:block!important;background:#fff!important;border:0!important;padding:0!important;margin:0!important;border-radius:0!important;break-after:auto;page-break-after:auto}
 body[data-view="single"] section.sheet:not(.is-active){display:none!important}
 header.part-head{color:#0e675d!important;font-size:8.4pt}
 header.part-head em{background:#fff1de!important;color:#7a3815!important;font-size:8.2pt;padding:2px 7px}
 h1{font-size:15.5pt;margin:3px 0 3px;color:#102935!important}
 p.lead{font-size:9.3pt;margin:0 0 6px;color:#325260!important}
 figure.hero-svg{margin:0 0 7px;padding:4px;border:1px solid #c6d8d3!important;background:#fff!important;break-inside:avoid}
 figure.hero-svg svg{max-height:2.45in;width:100%;margin:0 auto}
 .hold-bar{background:#fff4e2!important;border:1px solid #e7c288!important;border-left:4px solid #c46216!important;color:#572c0c!important;padding:5px 8px;font-size:8.7pt;margin:0 0 7px;break-inside:avoid}
 .grid-cards{grid-template-columns:1fr 1fr!important;gap:7px;margin:0 0 7px}
 .step-box{background:#f8fbfa!important;border:1px solid #cfe0dc!important;padding:6.5px 8px;border-radius:7px;break-inside:avoid}
 .step-num{background:#0c6e62!important;color:#fff!important;font-size:8pt;padding:1.5px 7px}
 .step-box h2{font-size:9.8pt;color:#102935!important}
 .step-box p{font-size:8.7pt;line-height:1.26;color:#21404e!important}
 .guard-bar{background:#fff6e8!important;border-left:3.5px solid #c25b16!important;color:#592d0d!important;padding:5px 8px;font-size:8.6pt;margin:0 0 6px;break-inside:avoid}
 .check-bar{background:#eaf7f3!important;border:1px solid #bce0d6!important;border-left:3.5px solid #0b6b61!important;color:#123e3a!important;padding:5px 8px;font-size:8.6pt;break-inside:avoid}
 .shop-wrap{margin:0 0 6px;break-inside:avoid}
 .shop-wrap h2{font-size:9.4pt;margin:0 0 3px;color:#0b4f47!important}
 table.shop-tbl{font-size:8.3pt}
 table.shop-tbl th,table.shop-tbl td{padding:3.5px 5px;border-bottom:1px solid #cfe0dc!important;color:#142d39!important}
 table.shop-tbl th{background:#e7f4f0!important;color:#0b4d45!important;font-size:8.2pt}
 footer.part-foot{margin-top:6px;padding-top:4px;font-size:8.2pt;border-top:1px solid #cbd9d5!important;color:#3d5c69!important}
}
""".strip()

JS = """
(function(){
 const sheets=[...document.querySelectorAll('section.sheet')];
 const navLinks=[...document.querySelectorAll('nav.partbar a[data-part]')];
 const allLink=document.querySelector('nav.partbar a[data-all]');
 function syncView(){
  const h=(location.hash||'').replace(/^#/,'');
  const hit=sheets.find(s=>s.id===h);
  if(h==='all'){
   document.body.dataset.view='all';
   sheets.forEach(s=>s.classList.remove('is-active'));
   navLinks.forEach(a=>a.removeAttribute('aria-current'));
   if(allLink)allLink.setAttribute('aria-current','location');
   return;
  }
  if(hit){
   document.body.dataset.view='single';
   sheets.forEach(s=>s.classList.toggle('is-active',s===hit));
   navLinks.forEach(a=>a.getAttribute('data-part')===hit.id?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
   if(allLink)allLink.removeAttribute('aria-current');
   window.scrollTo(0,0);
   return;
  }
  if(window.innerWidth<=740){
   document.body.dataset.view='single';
   sheets.forEach((s,idx)=>s.classList.toggle('is-active',idx===0));
   navLinks.forEach((a,idx)=>idx===0?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
   if(allLink)allLink.removeAttribute('aria-current');
  }else{
   document.body.dataset.view='all';
   sheets.forEach(s=>s.classList.remove('is-active'));
   navLinks.forEach(a=>a.removeAttribute('aria-current'));
   if(allLink)allLink.setAttribute('aria-current','location');
  }
 }
 document.querySelectorAll('[data-print-part]').forEach(btn=>{
  btn.addEventListener('click',function(){
   const pid=btn.getAttribute('data-print-part');
   const prevView=document.body.dataset.view;
   const target=document.getElementById(pid);
   if(target){
    document.body.dataset.view='single';
    sheets.forEach(s=>s.classList.toggle('is-active',s===target));
    window.print();
    if(prevView==='all'&&location.hash!=='#'+pid){syncView();}
   }else{
    window.print();
   }
  });
 });
 addEventListener('hashchange',syncView);
 addEventListener('DOMContentLoaded',syncView);
 syncView();
})();
""".strip()


def render_room_html(spec: dict) -> str:
    parts = spec["parts"]
    total = len(parts)
    nav_items = []
    for idx, p in enumerate(parts, start=1):
        pid = f"part-{idx}"
        nav_items.append(
            f'<a data-part="{pid}" href="#{pid}" aria-label="Part {idx}: {esc(p["title"])}">'
            f'<span class="wide">{esc(p["nav_wide"])}</span>'
            f'<span class="mini">{esc(p["nav_short"])}</span></a>'
        )
    nav_items.append('<a class="all-btn" data-all="1" href="#all" aria-label="Show all parts"><span class="wide">All Parts</span><span class="mini">All</span></a>')

    sections = []
    for idx, p in enumerate(parts, start=1):
        pid = f"part-{idx}"
        active_cls = " is-active" if idx == 1 else ""
        hold_html = ""
        if p.get("hold"):
            hold_html = f'<div class="hold-bar"><strong>Before you cut:</strong> {esc(p["hold"])}</div>'

        cards_html = []
        if p.get("cards"):
            for c_idx, (c_title, c_body) in enumerate(p["cards"], start=1):
                cards_html.append(
                    f'<article class="step-box"><div class="step-top">'
                    f'<span class="step-num">Key {c_idx}</span><h2>{esc(c_title)}</h2></div>'
                    f'<p>{esc(c_body)}</p></article>'
                )
        elif p.get("steps"):
            for s_idx, (s_title, s_body) in enumerate(p["steps"], start=1):
                cards_html.append(
                    f'<article class="step-box"><div class="step-top">'
                    f'<span class="step-num">Step {s_idx}</span><h2>{esc(s_title)}</h2></div>'
                    f'<p>{esc(s_body)}</p></article>'
                )

        shop_html = ""
        if p.get("table_rows"):
            rows = "".join(
                f'<tr><td><strong>{esc(r[0])}</strong></td><td>{esc(r[1])}</td><td class="qty">{esc(r[2])}</td></tr>'
                for r in p["table_rows"]
            )
            shop_html = (
                f'<div class="shop-wrap"><h2>{esc(p["table_title"])}</h2>'
                '<table class="shop-tbl"><thead><tr><th>Item</th><th>What to pick or bring</th><th>Quantity</th></tr></thead>'
                f'<tbody>{rows}</tbody></table></div>'
            )

        guard_html = f'<div class="guard-bar"><strong>Mistake to avoid:</strong> {esc(p["guard"].replace("Watch out: ", ""))}</div>' if p.get("guard") else ""
        check_html = f'<div class="check-bar"><strong>{esc(p["check"].split(":", 1)[0])}:</strong> {esc(p["check"].split(":", 1)[1].strip())}</div>'

        next_btn = (
            f'<a class="btn-act primary screen-only" href="#part-{idx + 1}">Next: Part {idx + 1} ›</a>'
            if idx < total
            else '<a class="btn-act screen-only" href="#part-1">Back to Part 1</a>'
        )
        foot_html = (
            f'<footer class="part-foot">'
            f'<span>{esc(spec["room_name"])} Trim · Guided Plan {esc(spec["rev"])} · Part {idx} of {total}</span>'
            f'<div class="foot-actions screen-only">'
            f'<button type="button" class="btn-act" data-print-part="{pid}">Print part</button>'
            f'<a class="btn-act" href="{esc(spec["pdf_name"])}">Full PDF</a>'
            f'<a class="btn-act" href="{esc(spec["builder_html"])}">Builder Plan</a>'
            f'{next_btn}'
            f'</div></footer>'
        )

        sections.append(
            f'<section class="sheet{active_cls}" id="{pid}">'
            f'<header class="part-head"><span>{esc(p["kicker"])}</span><em>{esc(p["badge"])}</em></header>'
            f'<h1>{esc(p["title"])}</h1>'
            f'<p class="lead">{esc(p["lead"])}</p>'
            f'<figure class="hero-svg">{p["svg"]}</figure>'
            f'{hold_html}'
            f'<div class="grid-cards">{"".join(cards_html)}</div>'
            f'{shop_html}'
            f'{guard_html}'
            f'{check_html}'
            f'{foot_html}'
            f'</section>'
        )

    title_str = f'{spec["room_name"]} Trim · Guided Plan · {spec["rev"]}'
    return (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{esc(title_str)}</title><style>{CSS}</style></head>'
        f'<body data-view="all"><nav class="partbar" aria-label="Guided Plan parts">{"".join(nav_items)}</nav>'
        f'<main>{"".join(sections)}</main><script>{JS}</script></body></html>\n'
    )


def print_pdf(html_path: pathlib.Path, pdf_path: pathlib.Path) -> None:
    if not CHROME:
        raise SystemExit("Google Chrome not found; set CHROME=/path/to/chrome")
    with tempfile.TemporaryDirectory(prefix="trim_guided_pdf_") as td:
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
    ap.add_argument("--pdf", action="store_true", help="Rebuild PDFs via plain headless Google Chrome")
    args = ap.parse_args()

    raw = load_room_json()
    specs = build_room_specs(raw)
    if args.room:
        specs = [s for s in specs if s["slug"] == args.room]

    for spec in specs:
        out_dir = TRIM_ROOT / spec["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        html_path = out_dir / f'{spec["stem"]}.html'
        pdf_path = out_dir / spec["pdf_name"]
        html_path.write_text(render_room_html(spec), encoding="utf-8")
        msg = f'Wrote {html_path.relative_to(TRIM_ROOT)} ({len(spec["parts"])} parts)'
        if args.pdf:
            print_pdf(html_path, pdf_path)
            msg += f" + {pdf_path.name}"
        print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
