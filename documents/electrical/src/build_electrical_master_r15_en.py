#!/usr/bin/env python3
"""Rev R15 Single-Pass Builder Master Sheet Set for 1231 11th Ave Unit 4 Electrical (EN).

Built directly from the last published master source:
  - documents/electrical/src/build_electrical_master_r14_v3.py
  - documents/electrical/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html
  - plans/kitchen-electrical/goes.js (reusing the Part 1 one-pass Dining Subpanel views:
    panelRomexSvg, panelBackSvg, atticRow, panelFront, romexConnectorTable, conduitBoxTable)
  - plans/whole-unit-electrical/builder-en.html

Sheets E-07, E-08, and E-09 keep their exact R14 drawings, updating only the one-pass splice
callouts and revision line. Writes both:
  1. documents/electrical/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.html
  2. plans/whole-unit-electrical/builder-en.html
so the master Builder Plan and the plan-folder Builder HTML share one source and never drift.
"""
from __future__ import annotations

import html
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT_MASTER_HTML = REPO_ROOT / "documents/electrical/2026-12-16_U4_Electrical_Master-Sheets_RevR15_EN.html"
OUT_PLAN_BUILDER_HTML = REPO_ROOT / "plans/whole-unit-electrical/builder-en.html"

MANUAL_BASE = "https://tisa-a11y.github.io/unit4-wiki-pages/documents/manuals/"

TEAL = "#0f6a62"
TEAL_DARK = "#0a4c46"
TEAL_SOFT = "#e6f3f0"
MINT_ZONE = "#cceadf"
BLUE_RUN = "#1b5c87"
PURPLE_RUN = "#6b3fa0"
INK = "#162a28"
MUTED = "#4a5f5d"
LINE = "#b5c8c4"
PAPER = "#fffefa"
AMBER = "#945d14"
AMBER_SOFT = "#fdf5e2"
TAN_BAND = "#f4e8c9"
RUST = "#a63620"
RUST_SOFT = "#fdece8"
WOOD = "#eadbc0"
WOOD_LINE = "#967a4b"
METAL = "#dfe6e4"
METAL_LINE = "#465b58"
GREY = "#90a4a0"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def mlink(pdf_name: str, label: str) -> str:
    return f'<a href="{esc(MANUAL_BASE + pdf_name)}">{esc(label)}</a>'


def svg_open(w: int, h: int, title: str, defs: str = "") -> str:
    base_defs = f"""<defs>
      <marker id="arrTeal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
        <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{TEAL}"/>
      </marker>
      <marker id="arrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
        <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{BLUE_RUN}"/>
      </marker>
      <marker id="arrPurp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
        <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{PURPLE_RUN}"/>
      </marker>
      <marker id="arrAmb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
        <path d="M 0 1.2 L 9.5 5 L 0 8.8 z" fill="{AMBER}"/>
      </marker>
      <pattern id="noBoxHatch" width="7" height="7" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
        <rect width="7" height="7" fill="{RUST_SOFT}"/>
        <line x1="0" y1="0" x2="0" y2="7" stroke="{RUST}" stroke-width="1.4" opacity="0.55"/>
      </pattern>
      {defs}
    </defs>"""
    return (
        f'<svg role="img" aria-label="{esc(title)}" viewBox="0 0 {w} {h}" '
        f'xmlns="http://www.w3.org/2000/svg"><title>{esc(title)}</title>{base_defs}'
    )


def txt(
    x: float,
    y: float,
    s: str,
    *,
    fs: float = 12.0,
    fw: int = 650,
    fill: str = INK,
    anchor: str = "middle",
    halo: bool = True,
    halo_col: str = PAPER,
) -> str:
    stroke = (
        f' paint-order="stroke" stroke="{halo_col}" stroke-width="4.2" stroke-linejoin="round"'
        if halo
        else ""
    )
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" '
        f'font-size="{fs:g}" font-weight="{fw}" fill="{fill}"{stroke}>{esc(s)}</text>'
    )


def outlet_sym(x: float, y: float, col: str = TEAL, horiz: bool = True) -> str:
    w, h = (11, 7) if horiz else (7, 11)
    return f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h}" rx="1.5" fill="{col}" stroke="#ffffff" stroke-width="1.2"/>'


def jbox_sym(x: float, y: float, sz: float = 12.5) -> str:
    return f'<rect x="{x-sz/2:.1f}" y="{y-sz/2:.1f}" width="{sz}" height="{sz}" rx="1.5" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2.1"/>'


def wire_pill(kind: str, label: str) -> str:
    cls = "pill-y" if kind == "y" else ("pill-w" if kind == "w" else ("pill-t" if kind == "t" else "pill-g"))
    return f'<span class="wire-pill {cls}">{esc(label)}</span>'


def status_pill(kind: str, label: str) -> str:
    return f'<span class="st-pill st-{kind}">{esc(label)}</span>'


# ---------------------------------------------------------------------------
# E-01: ARCHITECTURAL WHOLE-UNIT ELECTRICAL FLOOR PLAN (Rev R15 One Pass)
# ---------------------------------------------------------------------------
def svg_e01_unit_plan() -> str:
    W, H = 780, 444
    s = 1.08
    ox, oy = 20.0, 28.0

    def X(x_in: float) -> float:
        return ox + x_in * s

    def Y(y_in: float) -> float:
        return oy + y_in * s

    def pts(poly: list[tuple[float, float]]) -> str:
        return " ".join(f"{X(px):.1f},{Y(py):.1f}" for px, py in poly)

    g: list[str] = [svg_open(W, H, "Unit 4 architectural electrical floor plan at equal horizontal and vertical scale, North up, one-pass wiring")]
    lbl: list[str] = []
    g.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # 1. Architectural Room Shells (equal horizontal and vertical scale, preserved from R14)
    rooms = [
        ([(72, 38), (147, 38), (147, 108), (72, 108)], "#f1f3f2", GREY, 1.4, "4 2"),  # Landing
        ([(31.5, 108), (147, 108), (147, 234), (0, 234), (0, 174), (31.5, 174)], "#eef7f4", INK, 2.2, ""),  # Kitchen
        ([(207, 0), (279.125, 0), (279.125, 88), (207, 88)], "#f4faf7", INK, 2.2, ""),  # Bath
        ([(279.125, 5.4), (315.4, 5.4), (315.4, 88), (279.125, 88)], "#f6f5fa", INK, 2.2, ""),  # Laundry
        ([(315.4, 0), (437.525, 0), (474, 34), (474, 96), (437.525, 136), (352, 136), (352, 88), (315.4, 88)], PAPER, INK, 2.2, ""),  # Bedroom
        ([(315.4, 0), (338.025, 0), (338.025, 82.3125), (315.4, 82.3125)], "#fbf6ea", WOOD_LINE, 1.4, "3 2"),  # Closet
        ([(147, 58), (207, 58), (207, 88), (352.4, 88), (352.4, 142), (147, 142)], "#f9fbfa", INK, 2.0, ""),  # Hallway
        ([(147, 142), (293.7, 142), (293.7, 297.75), (147, 297.75)], PAPER, INK, 2.2, ""),  # Dining
        ([(293.7, 142), (473.4, 142), (508, 178), (508, 258), (473.4, 297.75), (293.7, 297.75)], PAPER, INK, 2.2, ""),  # Living
    ]
    for poly, fill, stroke, sw, dash in rooms:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        g.append(f'<polygon points="{pts(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    # 2. Architectural Landmarks (updated South 33" sink base 75"-108" W & W2-N on North return)
    g.append(f'<rect x="{X(39):.1f}" y="{Y(210):.1f}" width="{108*s:.1f}" height="{24*s:.1f}" fill="#e2ece8" stroke="{LINE}"/>')
    g.append(f'<rect x="{X(123):.1f}" y="{Y(150):.1f}" width="{24*s:.1f}" height="{84*s:.1f}" fill="#e2ece8" stroke="{LINE}"/>')
    g.append(f'<rect x="{X(121):.1f}" y="{Y(148):.1f}" width="{26*s:.1f}" height="{30*s:.1f}" fill="#d5e0dc" stroke="{METAL_LINE}"/>')
    g.append(f'<rect x="{X(31.5):.1f}" y="{Y(126):.1f}" width="{25*s:.1f}" height="{30*s:.1f}" fill="#d5e0dc" stroke="{METAL_LINE}"/>')
    # Dining South Built-in Hutch
    g.append(f'<rect x="{X(192):.1f}" y="{Y(279):.1f}" width="{60*s:.1f}" height="{18.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    lbl.append(txt(X(222), Y(291), "Hutch", fs=10.5, fw=700, fill=WOOD_LINE, halo=False))
    # Living South Fireplace
    g.append(f'<rect x="{X(382):.1f}" y="{Y(281):.1f}" width="{34*s:.1f}" height="{16.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    lbl.append(txt(X(399), Y(292), "Firepl.", fs=10.2, fw=700, fill=WOOD_LINE, halo=False))
    # Pocket-door No-Box Cavity
    g.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.2"/>')
    # Bathroom North Tub
    g.append(f'<rect x="{X(207):.1f}" y="{Y(0):.1f}" width="{72.1*s:.1f}" height="{28*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.2"/>')
    lbl.append(txt(X(243), Y(18), "Tub", fs=10.5, fw=650, fill="#355861", halo=False))
    # Laundry WashTower
    g.append(f'<rect x="{X(284):.1f}" y="{Y(8):.1f}" width="{27*s:.1f}" height="{28*s:.1f}" fill="#e4e7ee" stroke="{METAL_LINE}" stroke-dasharray="3 2"/>')
    # Attic Hatch, 24" OSB Walkway, Attic Furnace overhead outline
    g.append(f'<polyline points="{pts([(112, 74), (168, 74), (168, 232)])}" fill="none" stroke="#cdb688" stroke-width="8" stroke-linecap="square" opacity="0.4"/>')
    g.append(f'<rect x="{X(100):.1f}" y="{Y(56):.1f}" width="{24*s:.1f}" height="{36*s:.1f}" fill="{RUST_SOFT}" stroke="{RUST}" stroke-width="1.6" stroke-dasharray="4 2"/>')
    g.append(f'<rect x="{X(154):.1f}" y="{Y(242):.1f}" width="{28*s:.1f}" height="{26*s:.1f}" fill="#ece9f2" stroke="{METAL_LINE}" stroke-width="1.2" stroke-dasharray="3 2"/>')

    # Door openings
    for dx0, dy0, dw, dh in [
        (145, 114, 5, 24),
        (145, 66, 5, 22),
        (224, 86, 26, 5),
        (284, 86, 26, 5),
        (349, 102, 6, 26),
        (206, 140, 30, 5),
        (312, 140, 30, 5),
        (291, 206, 6, 38),
    ]:
        g.append(f'<rect x="{X(dx0):.1f}" y="{Y(dy0):.1f}" width="{dw*s:.1f}" height="{dh*s:.1f}" fill="{PAPER}"/>')

    # 3. ONE-PASS LIVE NM-B HOME RUNS along planned attic spine (4x 12/2 straight into Spaces 11-14 via 2 top-plate holes)
    g.append(f'<polyline points="{pts([(285, 142), (156, 142), (156, 206), (149, 206)])}" fill="none" stroke="{AMBER}" stroke-width="2.6" marker-end="url(#arrAmb)"/>')
    g.append(f'<polyline points="{pts([(264, 34), (264, 142)])}" fill="none" stroke="{AMBER}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(297, 78), (297, 142)])}" fill="none" stroke="{AMBER}" stroke-width="2.1"/>')

    # Centered Room Ceiling Lights & Switch Feeds joining Circuit 8 Kitchen Light Box live now (dashed teal)
    g.append(f'<polyline points="{pts([(156, 194), (174, 114)])}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    g.append(f'<polyline points="{pts([(156, 194), (222, 184)])}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    g.append(f'<polyline points="{pts([(222, 184), (398, 184)])}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    g.append(f'<polyline points="{pts([(222, 184), (398, 84)])}" fill="none" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    for lcx, lcy in [(174, 100), (241, 184), (398, 184), (398, 84)]:
        g.append(f'<circle cx="{X(lcx):.1f}" cy="{Y(lcy):.1f}" r="4.3" fill="{PAPER}" stroke="{TEAL_DARK}" stroke-width="1.7"/>')

    # South-side 80A feeder entering Dining Subpanel south knockout (Y=227)
    g.append(f'<polyline points="{pts([(147, 248), (147, 227)])}" fill="none" stroke="{RUST}" stroke-width="3.2" marker-end="url(#arrAmb)"/>')

    # 4. BOX-TO-BOX DAISY CHAINS routed around clear interior label zones
    # Circuit 11A (Bedroom): JB-COMMON (285,142) -> B3 (395,134) -> B1 (358,3) -> B2 (424,3)
    g.append(f'<polyline points="{pts([(291, 140), (291, 126), (395, 126), (395, 132)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(389, 132), (389, 102), (358, 102), (358, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(364, 7), (364, 18), (424, 18), (424, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuit 11B (Living): JB-COMMON -> LN-1 (412,144) -> LS-W (340,295) -> LS-E (453,295)
    g.append(f'<polyline points="{pts([(291, 146), (291, 158), (412, 158), (412, 148)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(406, 148), (406, 172), (336, 172), (336, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(348, 293), (348, 270), (453, 270), (453, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuit 12A (Dining): JB-COMMON -> O-1 (252,144) -> O-2 (172,295) -> O-3 (270,295)
    g.append(f'<polyline points="{pts([(279, 146), (279, 158), (252, 158), (252, 148)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(246, 148), (246, 172), (188, 172), (188, 272), (170, 272), (170, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(176, 293), (176, 276), (270, 276), (270, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    # Circuit 12B (Hallway H1)
    g.append(f'<polyline points="{pts([(279, 138), (279, 126), (236, 126), (236, 135)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')

    # Circuit 13 Bathroom & Circuit 14 Laundry
    g.append(f'<polyline points="{pts([(258, 34), (212, 34), (212, 46)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(270, 34), (276, 34), (276, 73)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(264, 40), (264, 83)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(297, 72), (312, 72), (312, 22)])}" fill="none" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#arrTeal)"/>')

    # Kitchen Runs (#1, #3 from lower north side; 2A, #4, #5 from lower south side to 79" W; 2B, #6, #7 overhead to W1 & W2-N)
    g.append(f'<polyline points="{pts([(144, 210), (138, 210), (138, 224), (144, 224)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 208), (138, 208), (138, 156), (144, 156)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 220), (135, 220), (135, 231), (68, 231)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(144, 202), (132, 202), (132, 140), (36, 140)])}" fill="none" stroke="{TEAL}" stroke-width="2.1" stroke-dasharray="6 3" marker-end="url(#arrTeal)"/>')

    # 5. Physical Device Symbols (W2-N placed at North return X=37.25, Y=110; DW/GD at 79" W -> X=68)
    for kx, ky, hz in [
        (145, 224, False),
        (145, 189, False),
        (145, 156, False),
        (117, 232, True),
        (92, 232, True),
        (68, 232, True),
        (33, 165, False),
        (37.3, 110, True),
        (33, 122, False),
    ]:
        g.append(outlet_sym(X(kx), Y(ky), TEAL, hz))

    # Breaker 11 outlets
    b11_pts = [
        ("B3", 395, 134, 14, -7, "start"),
        ("B1", 358, 3, 0, -9, "middle"),
        ("B2", 424, 3, 0, -9, "middle"),
        ("LN-1", 412, 144, 12, 16, "start"),
        ("LS-W", 340, 295, 0, 17, "middle"),
        ("LS-E", 453, 295, 0, 17, "middle"),
    ]
    for oid, ox_i, oy_i, dx, dy, anc in b11_pts:
        g.append(outlet_sym(X(ox_i), Y(oy_i), BLUE_RUN, True))
        lbl.append(txt(X(ox_i) + dx, Y(oy_i) + dy, oid, fs=11, fw=800, fill=BLUE_RUN, anchor=anc))

    # Breaker 12 outlets
    b12_pts = [
        ("O-1", 252, 144, 10, 16, "start"),
        ("O-2", 172, 295, 0, 17, "middle"),
        ("O-3", 270, 295, 0, 17, "middle"),
        ("H1", 236, 139, -10, -8, "end"),
    ]
    for oid, ox_i, oy_i, dx, dy, anc in b12_pts:
        g.append(outlet_sym(X(ox_i), Y(oy_i), PURPLE_RUN, True))
        lbl.append(txt(X(ox_i) + dx, Y(oy_i) + dy, oid, fs=11, fw=800, fill=PURPLE_RUN, anchor=anc))

    for bx_i, by_i in [(210, 48), (277, 73), (264, 86)]:
        g.append(outlet_sym(X(bx_i), Y(by_i), TEAL, False))
    g.append(f'<circle cx="{X(243):.1f}" cy="{Y(46):.1f}" r="4.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.8"/>')
    g.append(f'<circle cx="{X(220):.1f}" cy="{Y(14):.1f}" r="4" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.8"/>')
    g.append(outlet_sym(X(313), Y(18), TEAL, False))

    # Dining Subpanel & 5 (or 6 w/ C) Attic Metal Box Markers
    g.append(f'<rect x="{X(144):.1f}" y="{Y(203):.1f}" width="7" height="24" fill="{RUST}" stroke="#ffffff" stroke-width="1.2"/>')
    for jx, jy in [(156, 194), (156, 218), (285, 142), (264, 34), (297, 75)]:
        g.append(jbox_sym(X(jx), Y(jy), 11.5))

    # Clean Leader Lines in Open Space
    g.append(f'<line x1="{X(143):.1f}" y1="{Y(225):.1f}" x2="{X(122):.1f}" y2="{Y(254):.1f}" stroke="{RUST}" stroke-width="1.3"/>')
    g.append(f'<line x1="{X(152):.1f}" y1="{Y(221):.1f}" x2="{X(126):.1f}" y2="{Y(274):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(154):.1f}" y1="{Y(256):.1f}" x2="{X(128):.1f}" y2="{Y(293):.1f}" stroke="{METAL_LINE}" stroke-width="1.1" stroke-dasharray="2 2"/>')
    g.append(f'<line x1="{X(285):.1f}" y1="{Y(136):.1f}" x2="{X(298):.1f}" y2="{Y(112):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(258):.1f}" y1="{Y(31):.1f}" x2="{X(202):.1f}" y2="{Y(18):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(297):.1f}" y1="{Y(69):.1f}" x2="{X(297):.1f}" y2="{Y(-4):.1f}" stroke="{AMBER}" stroke-width="1.2" stroke-dasharray="2 2"/>')

    # Top Label Layer
    lbl.append(txt(X(110), Y(49), "Landing", fs=11.5, fw=650, fill=MUTED))
    lbl.append(txt(X(110), Y(101), "24×36 Hatch (hold)", fs=10.8, fw=750, fill=RUST))
    lbl.append(txt(X(78), Y(178), "Kitchen", fs=13.5, fw=800, fill=TEAL_DARK))
    lbl.append(txt(X(78), Y(193), "One pass (#1–#8)", fs=11, fw=700, fill=TEAL_DARK))
    lbl.append(txt(X(236), Y(66), "Bath #13", fs=11.5, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(50), "Laundry", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(62), "(#14)", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(198), Y(114), "Hallway", fs=12, fw=700))

    lbl.append(txt(X(416), Y(52), "Bedroom", fs=13.5, fw=800))
    lbl.append(txt(X(416), Y(67), "Leg 11A: B3 to B1, B2", fs=10.8, fw=700, fill=BLUE_RUN))

    lbl.append(txt(X(241), Y(206), "Dining room", fs=13.5, fw=800))
    lbl.append(txt(X(241), Y(221), "Leg 12A: O-1 to O-2, O-3", fs=10.6, fw=700, fill=PURPLE_RUN))

    lbl.append(txt(X(424), Y(210), "Living room", fs=13.5, fw=800))
    lbl.append(txt(X(424), Y(225), "Leg 11B: LN-1 to LS-W, LS-E", fs=10.8, fw=700, fill=BLUE_RUN))

    # Open SW Courtyard Callouts (shifted inward so left edge stays 20px+ inside x=0)
    lbl.append(txt(X(120), Y(257), "Dining Subpanel (80 A S.)", fs=10.8, fw=800, fill=RUST, anchor="end"))
    lbl.append(txt(X(124), Y(277), "Light Box & Box B (+C)", fs=10.6, fw=750, fill=AMBER, anchor="end"))
    lbl.append(txt(X(126), Y(296), "Attic furnace above (#9)", fs=10.4, fw=650, fill=MUTED, anchor="end"))

    # Attic J-Box Callouts
    lbl.append(txt(X(300), Y(111), "Box JB-COMMON", fs=10.8, fw=800, fill=AMBER, anchor="start"))
    lbl.append(txt(X(199), Y(18), "Box JB-BATH", fs=10.8, fw=800, fill=AMBER, anchor="end"))
    lbl.append(txt(X(297), Y(-8), "Box JB-LAUNDRY", fs=10.5, fw=800, fill=AMBER))

    g.append('<g id="plan-labels">')
    g.extend(lbl)
    g.append("</g>")

    # 6. Right-Side Legend & How-to-Read Box [584..772]
    g.append(f'<rect x="584" y="10" width="188" height="372" rx="4" fill="{PAPER}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<polygon points="756,20 750,36 762,36" fill="{INK}"/>')
    g.append(txt(756, 49, "N", fs=12, fw=800, halo=False))
    g.append(txt(596, 31, "Circuit & symbol key", fs=12.8, fw=800, anchor="start", halo=False))
    g.append(txt(596, 46, "Equal X & Y scale", fs=10.8, fw=600, fill=MUTED, anchor="start", halo=False))

    leg_lines = [
        (70, TEAL, "", "arrTeal", "Kitchen 1–8 & lights"),
        (92, BLUE_RUN, "", "arrBlue", "Brk 11 attic hops (6)"),
        (114, PURPLE_RUN, "", "arrPurp", "Brk 12 attic hops (4)"),
        (136, TEAL, "4 3", "arrTeal", "Room lights (#8 live)"),
        (158, AMBER, "", "arrAmb", "11–14 12/2 home runs"),
    ]
    for ly, col, dsh, mk, ltxt in leg_lines:
        da = f' stroke-dasharray="{dsh}"' if dsh else ""
        g.append(f'<line x1="596" y1="{ly-4}" x2="626" y2="{ly-4}" stroke="{col}" stroke-width="2.4"{da} marker-end="url(#{mk})"/>')
        g.append(txt(633, ly, ltxt, fs=11.0, fw=650, anchor="start", halo=False))

    g.append(outlet_sym(606, 178, BLUE_RUN, True))
    g.append(txt(622, 182, "Wall outlet (horiz.)", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(jbox_sym(606, 199, 11))
    g.append(txt(622, 203, "Metal attic J-box (5/6)", fs=11.0, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="214" width="12" height="12" fill="{RUST}"/>')
    g.append(txt(622, 224, "Dining Subpanel", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="235" width="12" height="12" fill="url(#noBoxHatch)" stroke="{RUST}"/>')
    g.append(txt(622, 245, "Pocket-door no-box", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(txt(596, 265, "Box IDs: B: Bed · L: Living", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(596, 279, "O: Dining · H: Hallway", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))

    g.append(f'<line x1="596" y1="290" x2="760" y2="290" stroke="{LINE}"/>')
    g.append(txt(596, 306, "Shared attic spine rule:", fs=11.6, fw=800, anchor="start", halo=False))
    g.append(txt(596, 321, "Attic spine above Hall/Dining", fs=10.6, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 335, "is a shared physical pathway,", fs=10.6, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 349, "never a shared circuit or", fs=10.6, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 363, "neutral: 11–14 each pull", fs=10.6, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 376, "their own 12/2 to panel now.", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))

    # Bottom Scale & Summary Strip [18..772, y=388..434]
    g.append(f'<rect x="18" y="388" width="754" height="46" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    g.append(f'<line x1="32" y1="414" x2="{32+120*s:.1f}" y2="414" stroke="{INK}" stroke-width="2.4"/>')
    for ft_tick in (0, 5, 10):
        tx = 32 + ft_tick * 12 * s
        g.append(f'<line x1="{tx:.1f}" y1="408" x2="{tx:.1f}" y2="420" stroke="{INK}" stroke-width="1.8"/>')
        g.append(txt(tx, 403, f"{ft_tick} ft", fs=10.8, fw=700, halo=False))
    g.append(txt(180, 407, "One pass active now: Kitchen 1 to 8 + rooms 11 to 14 + room lights on 8 wired and landed in NM-B.", fs=11.2, fw=750, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(180, 424, "80 A feeder enters south-side KO (1″ EMT); 1 or 2 top 1 1/4″ EMT spares (B, and C if run; A & D retired).", fs=11.1, fw=650, fill=INK, anchor="start", halo=False))

    g.append("</svg>")
    return "".join(g)


# ---------------------------------------------------------------------------
# E-02: REUSED ONE-PASS DINING SUBPANEL VIEWS FROM plans/kitchen-electrical/goes.js
#       (panelRomexSvg + panelBackSvg + atticRow — identical geometry & exits)
# ---------------------------------------------------------------------------
def svg_ke_panel_romex_front() -> str:
    """Exact port of plans/kitchen-electrical/goes.js panelRomexSvg() (480x384)."""
    return """<svg role="img" aria-label="Front of Dining Subpanel from dining room: South left (80 A feeder high, 2A/4/5 lower), North right (3 and 1 lower), top spare conduits C (if 2nd spare) and B plus HVAC, 8 Lights, 11 to 14 and 2B/6/7, existing bottom cables stay; Conduits A and D not installed." viewBox="0 0 480 384" xmlns="http://www.w3.org/2000/svg"><title>Front of Dining Subpanel from dining room</title><g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">
  <text class="ke-label" x="240" y="14" text-anchor="middle">Front · from dining room (65″ AFF center)</text>
  <text class="ke-tiny" x="240" y="27" text-anchor="middle">(from the kitchen: north is left)</text>
  <rect x="148" y="116" width="184" height="10" fill="#e8d9b5" stroke="#7a5a2a"/>
  <rect x="174" y="126" width="132" height="178" fill="#f6efe0" stroke="#cbb88a" stroke-dasharray="3 2"/>
  <rect x="162" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>
  <rect x="306" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>
  <rect x="178" y="148" width="124" height="150" rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>
  <text class="ke-tag" x="240" y="176" text-anchor="middle">Dining Subpanel</text>
  <text class="ke-tiny" x="240" y="194" text-anchor="middle">Doorframe studs</text>
  <text class="ke-tiny" x="240" y="207" text-anchor="middle">(not structural)</text>
  <text class="ke-tiny" x="240" y="226" text-anchor="middle">Recessed blocking</text>
  <text class="ke-tiny" x="240" y="239" text-anchor="middle">holds panel</text>
  <text class="ke-tiny" x="240" y="260" text-anchor="middle">No rear entry</text>
  <text class="ke-tag" x="8" y="139" text-anchor="start">South (left)</text>
  <text class="ke-tag" x="472" y="139" text-anchor="end">North (right)</text>
  <path d="M8 176 L178 176" fill="none" stroke="#35524d" stroke-width="9" stroke-linejoin="round"/>
  <path d="M8 176 L178 176" fill="none" stroke="#f9fbfa" stroke-width="5.5" stroke-linejoin="round"/>
  <rect x="174" y="170" width="6" height="12" fill="#35524d"/>
  <text class="ke-tag" x="8" y="163" text-anchor="start" fill="#9f482b">80 A feeder · 1″ EMT</text>
  <text class="ke-tiny" x="8" y="192" text-anchor="start">South KO, 1 3/8″ bore</text>
  <path d="M178 228 L146 228" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="176" y="224" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="140" y="232" text-anchor="end">2A · Sink</text>
  <path d="M178 252 L146 252" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="176" y="248" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="140" y="256" text-anchor="end">4 · Dishwasher</text>
  <path d="M178 276 L146 276" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="176" y="272" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="140" y="280" text-anchor="end">5 · Disposal</text>
  <path d="M302 232 L334 232" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="300" y="228" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="340" y="236" text-anchor="start">3 · Fridge</text>
  <path d="M302 264 L334 264" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="300" y="260" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="340" y="268" text-anchor="start">1 · East counters</text>
  <path d="M185 148 L185 101" fill="none" stroke="#98a8a4" stroke-width="2" stroke-dasharray="6 4"/>
  <path d="M189 148 L189 101" fill="none" stroke="#98a8a4" stroke-width="2" stroke-dasharray="6 4"/>
  <text class="ke-tiny" x="178" y="105" text-anchor="end">HVAC</text>
  <path d="M204 148 L204 78" fill="none" stroke="#536b66" stroke-width="4.4" stroke-dasharray="5 3" stroke-linejoin="round"/><rect x="200" y="144" width="8" height="5" fill="#35524d"/>
  <path d="M204 78 L192 78" fill="none" stroke="#536b66" stroke-width="1.2"/><text class="ke-tiny" x="188" y="82" text-anchor="end">C · 1 1/4″ EMT · OPEN 2nd</text>
  <path d="M236 148 L236 44" fill="none" stroke="#536b66" stroke-width="4.4" stroke-dasharray="5 3" stroke-linejoin="round"/><rect x="232" y="144" width="8" height="5" fill="#35524d"/>
  <path d="M236 44 L224 44" fill="none" stroke="#536b66" stroke-width="1.2"/><text class="ke-tiny" x="220" y="48" text-anchor="end">B · 1 1/4″ EMT · future range</text>
  <path d="M256 148 L256 62" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M256 62 L268 62" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="272" y="66" text-anchor="start">8 · Lights</text>
  <path d="M268 148 L268 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M271 148 L271 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M277 148 L277 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M280 148 L280 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M281 82 L286 82" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="290" y="86" text-anchor="start">11–14 · 4 cables, 2 holes</text>
  <path d="M288 148 L288 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M292 148 L292 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M296 148 L296 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <text class="ke-tiny" x="304" y="105" text-anchor="start">2B · 6 · 7</text>
  <path d="M198 298 L198 322" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="195" y="295" width="6" height="5" fill="#35524d"/>
  <path d="M220 298 L220 322" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="217" y="295" width="6" height="5" fill="#35524d"/>
  <text class="ke-tiny" x="188" y="320" text-anchor="end">Existing bottom cables stay</text>
  <text class="ke-tiny" x="188" y="333" text-anchor="end">(own listed connectors)</text>
  <text class="ke-tag" x="240" y="358" text-anchor="middle">Conduits A and D: not installed</text>
  <text class="ke-tiny" x="240" y="372" text-anchor="middle">OPEN: 1 or 2 spare conduits (B alone, or B and C)</text>
</g></svg>"""


def svg_ke_panel_back() -> str:
    """Exact port of plans/kitchen-electrical/goes.js panelBackSvg() (480x384)."""
    return """<svg role="img" aria-label="Back of Dining Subpanel seen from the kitchen: North on the left (3 and 1 lower), South on the right (80 A feeder high, 2A/4/5 lower), mirrored top: 2B/6/7, 11 to 14, 8 Lights, spare conduits B and C and HVAC; Conduits A and D not installed." viewBox="0 0 480 384" xmlns="http://www.w3.org/2000/svg"><title>Back of Dining Subpanel seen from the kitchen</title><g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">
  <text class="ke-label" x="240" y="14" text-anchor="middle">Back · seen from kitchen</text>
  <text class="ke-tiny" x="240" y="27" text-anchor="middle">(from the kitchen: north is left)</text>
  <rect x="148" y="116" width="184" height="10" fill="#e8d9b5" stroke="#7a5a2a"/>
  <rect x="174" y="126" width="132" height="178" fill="#f6efe0" stroke="#cbb88a" stroke-dasharray="3 2"/>
  <rect x="162" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>
  <rect x="306" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>
  <rect x="178" y="148" width="124" height="150" rx="4" fill="#f3e3d8" stroke="#9f482b" stroke-width="2"/>
  <text class="ke-tag" x="240" y="168" text-anchor="middle">Subpanel back</text>
  <text class="ke-tiny" x="240" y="183" text-anchor="middle">Doorframe studs</text>
  <text class="ke-tiny" x="240" y="196" text-anchor="middle">(not structural)</text>
  <text class="ke-tiny" x="240" y="213" text-anchor="middle">Recessed blocking:</text>
  <text class="ke-tiny" x="240" y="226" text-anchor="middle">1 1/4″+ behind</text>
  <text class="ke-tiny" x="240" y="239" text-anchor="middle">stud faces (never</text>
  <text class="ke-tiny" x="240" y="252" text-anchor="middle">on stud face);</text>
  <text class="ke-tiny" x="240" y="265" text-anchor="middle">plate if closer</text>
  <text class="ke-tiny" x="240" y="285" text-anchor="middle">No rear KO</text>
  <text class="ke-tag" x="8" y="139" text-anchor="start">North (left)</text>
  <text class="ke-tag" x="472" y="139" text-anchor="end">South (right)</text>
  <path d="M472 176 L302 176" fill="none" stroke="#35524d" stroke-width="9" stroke-linejoin="round"/>
  <path d="M472 176 L302 176" fill="none" stroke="#f9fbfa" stroke-width="5.5" stroke-linejoin="round"/>
  <rect x="300" y="170" width="6" height="12" fill="#35524d"/>
  <text class="ke-tag" x="472" y="163" text-anchor="end" fill="#9f482b">80 A feeder · 1″ EMT</text>
  <text class="ke-tiny" x="472" y="192" text-anchor="end">South KO, 1 3/8″ bore</text>
  <path d="M178 232 L146 232" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="176" y="228" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="140" y="236" text-anchor="end">3 · Fridge</text>
  <path d="M178 264 L146 264" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="176" y="260" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="140" y="268" text-anchor="end">1 · East counters</text>
  <path d="M302 228 L334 228" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="300" y="224" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="340" y="232" text-anchor="start">2A · Sink</text>
  <path d="M302 252 L334 252" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="300" y="248" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="340" y="256" text-anchor="start">4 · Dishwasher</text>
  <path d="M302 276 L334 276" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="300" y="272" width="4" height="8" fill="#35524d"/><text class="ke-tag" x="340" y="280" text-anchor="start">5 · Disposal</text>
  <path d="M184 148 L184 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M188 148 L188 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M192 148 L192 101" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <text class="ke-tiny" x="176" y="105" text-anchor="end">2B · 6 · 7</text>
  <path d="M200 148 L200 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M203 148 L203 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M209 148 L209 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M212 148 L212 82" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M199 82 L194 82" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="190" y="86" text-anchor="end">11–14 · 4 cables, 2 holes</text>
  <path d="M224 148 L224 62" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M224 62 L212 62" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="208" y="66" text-anchor="end">8 · Lights</text>
  <path d="M244 148 L244 44" fill="none" stroke="#536b66" stroke-width="4.4" stroke-dasharray="5 3" stroke-linejoin="round"/><rect x="240" y="144" width="8" height="5" fill="#35524d"/>
  <path d="M244 44 L256 44" fill="none" stroke="#536b66" stroke-width="1.2"/><text class="ke-tiny" x="260" y="48" text-anchor="start">B · 1 1/4″ EMT · future range</text>
  <path d="M276 148 L276 78" fill="none" stroke="#536b66" stroke-width="4.4" stroke-dasharray="5 3" stroke-linejoin="round"/><rect x="272" y="144" width="8" height="5" fill="#35524d"/>
  <path d="M276 78 L288 78" fill="none" stroke="#536b66" stroke-width="1.2"/><text class="ke-tiny" x="292" y="82" text-anchor="start">C · 1 1/4″ EMT · OPEN 2nd</text>
  <path d="M291 148 L291 101" fill="none" stroke="#98a8a4" stroke-width="2" stroke-dasharray="6 4"/>
  <path d="M295 148 L295 101" fill="none" stroke="#98a8a4" stroke-width="2" stroke-dasharray="6 4"/>
  <text class="ke-tiny" x="302" y="105" text-anchor="start">HVAC</text>
  <path d="M260 298 L260 322" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="257" y="295" width="6" height="5" fill="#35524d"/>
  <path d="M282 298 L282 322" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="279" y="295" width="6" height="5" fill="#35524d"/>
  <text class="ke-tiny" x="292" y="320" text-anchor="start">Existing bottom cables stay</text>
  <text class="ke-tiny" x="292" y="333" text-anchor="start">(own listed connectors)</text>
  <text class="ke-tag" x="240" y="358" text-anchor="middle">Conduits A and D: not installed</text>
  <text class="ke-tiny" x="240" y="372" text-anchor="middle">OPEN: 1 or 2 spare conduits (B alone, or B and C)</text>
</g></svg>"""


def svg_ke_attic_row() -> str:
    """Exact port of plans/kitchen-electrical/goes.js atticRow() (560x358)."""
    return """<svg role="img" aria-label="Subpanel from the dining room: 80 A feeder enters the South (left) side; spare conduits B (future range) and C (OPEN 2nd) and light cable 8 leave the top; circuits 11 to 14 leave the top north half as four cables, two per top-plate hole; Conduits A and D are not installed." viewBox="0 0 560 358" xmlns="http://www.w3.org/2000/svg"><title>Attic backer board and top-plate holes above Dining Subpanel</title><g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">
  <rect x="12" y="23" width="536" height="110" fill="#efe4c8" stroke="#b59a63"/>
  <rect x="12" y="151" width="536" height="12" fill="#e8d9b5" stroke="#7a5a2a"/>
  <rect x="196" y="185" width="166" height="62" rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>
  <path d="M12 213 L196 213" fill="none" stroke="#35524d" stroke-width="10" stroke-linejoin="round"/>
  <path d="M12 213 L196 213" fill="none" stroke="#f9fbfa" stroke-width="7" stroke-linejoin="round"/>
  <text class="ke-tiny" x="12" y="200" text-anchor="start" fill="#9f482b">80 A feeder · 1″ EMT</text>
  <text class="ke-tiny" x="12" y="230" text-anchor="start">South KO, 1 3/8″ bore</text>
  <path d="M216 185 L216 120" fill="none" stroke="#35524d" stroke-width="11" stroke-linejoin="round"/>
  <path d="M216 185 L216 120" fill="none" stroke="#f9fbfa" stroke-width="8" stroke-linejoin="round"/>
  <path d="M266 185 L266 64" fill="none" stroke="#35524d" stroke-width="11" stroke-linejoin="round"/>
  <path d="M266 185 L266 64" fill="none" stroke="#f9fbfa" stroke-width="8" stroke-linejoin="round"/>
  <path d="M336 185 L336 40" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M340 185 L340 40" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M348 185 L348 40" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M352 185 L352 40" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M304 185 L304 119" fill="none" stroke="#15766a" stroke-width="2.4"/>
  <path d="M220 247 L220 270" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="217" y="244" width="6" height="5" fill="#35524d"/>
  <path d="M242 247 L242 270" fill="none" stroke="#15766a" stroke-width="2.4"/><rect x="239" y="244" width="6" height="5" fill="#35524d"/>
  <text class="ke-tiny" x="208" y="266" text-anchor="end">Existing bottom cables stay</text>
  <text class="ke-tiny" x="208" y="280" text-anchor="end">(own listed connectors)</text>
  <rect x="196" y="88" width="40" height="32" rx="3" fill="#fff7df" stroke="#35524d" stroke-width="1.6" stroke-dasharray="4 3"/><text class="ke-label" x="216" y="109" text-anchor="middle">C</text>
  <rect x="246" y="32" width="40" height="32" rx="3" fill="#fff7df" stroke="#35524d" stroke-width="1.6" stroke-dasharray="4 3"/><text class="ke-label" x="266" y="53" text-anchor="middle">B</text>
  <rect x="286" y="88" width="36" height="31" rx="3" fill="#fff7df" stroke="#35524d" stroke-width="1.6" stroke-dasharray="4 3"/><text class="ke-label" x="304" y="108.5" text-anchor="middle">Lt</text>
  <path d="M246 48 L236 48" fill="none" stroke="#35524d" stroke-width="1.2"/><text class="ke-tiny" x="232" y="52" text-anchor="end">B · 1 1/4″ EMT · future range</text>
  <path d="M196 104 L186 104" fill="none" stroke="#35524d" stroke-width="1.2"/><text class="ke-tiny" x="182" y="108" text-anchor="end">C · 1 1/4″ EMT · OPEN 2nd</text>
  <path d="M356 48 L366 48" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="370" y="52" text-anchor="start">11–14 · 4 × 12/2</text><text class="ke-tiny" x="370" y="66" text-anchor="start">2 per hole, to</text><text class="ke-tiny" x="370" y="80" text-anchor="start">their attic boxes</text>
  <path d="M322 104 L332 104" fill="none" stroke="#15766a" stroke-width="1.2"/><text class="ke-tiny" x="370" y="108" text-anchor="start">Lt: 4 room lights</text><text class="ke-tiny" x="370" y="122" text-anchor="start">spliced live now</text>
  <text class="ke-tag" x="280" y="302" text-anchor="middle">Conduits A and D: not installed</text>
  <text class="ke-tiny" x="280" y="317" text-anchor="middle">OPEN: 1 or 2 spare conduits (B alone, or B and C)</text>
  <text class="ke-label" x="280" y="15" text-anchor="middle">Attic backer board · from dining room (1 1/2″+ below roof deck)</text>
  <text class="ke-small" x="20" y="147" text-anchor="start">Top plate (fire caulk)</text>
  <text class="ke-label" x="279" y="221" text-anchor="middle">Dining Subpanel</text>
  <text class="ke-label" x="16" y="338" text-anchor="start">South · left</text>
  <text class="ke-label" x="544" y="338" text-anchor="end">North · right</text>
  <text class="ke-tiny" x="280" y="351" text-anchor="middle">(from the kitchen: north is left)</text>
</g></svg>"""


# ---------------------------------------------------------------------------
# E-03 MINI DIAGRAM: Circuit 2 Split & Eaton BRN Pigtail-Neutral Termination
# ---------------------------------------------------------------------------
def svg_e03_split_strip() -> str:
    W, H = 780, 102
    o = [svg_open(W, H, "Circuit 2 in-panel pigtail split and Eaton BRN coiled neutral pigtail termination")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="8" y="8" width="380" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(18, 25, "Circuit 2 split inside panel (no south/west kitchen attic box)", fs=11.3, fw=800, anchor="start", halo=False))
    o.append(f'<rect x="18" y="37" width="58" height="26" rx="3" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(txt(47, 54, "Brk 2", fs=11.0, fw=800, fill=TEAL_DARK, halo=False))
    o.append(f'<rect x="90" y="37" width="80" height="26" rx="3" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.8"/>')
    o.append(txt(130, 54, "Wago 221-413", fs=10.4, fw=800, fill=AMBER, halo=False))
    o.append(f'<line x1="76" y1="50" x2="90" y2="50" stroke="{RUST}" stroke-width="2.6"/>')
    o.append(f'<polyline points="170,44 190,44" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="170,57 190,57" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(txt(195, 47, "2B top bundle (w/ 6, 7) to W1, W2-N", fs=9.9, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(195, 62, "2A lower south KO (30″) to S1, S2", fs=9.9, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(18, 84, "One #12 pigtail on lug; neutrals join in 2nd Wago 221-413 to Load-N.", fs=10.0, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append(f'<rect x="398" y="8" width="374" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(410, 25, "Neutral isolation & Eaton BRN pigtail wiring", fs=11.6, fw=800, anchor="start", halo=False))
    o.append(txt(410, 42, "• Remove green bonding screw (isolate neutral bar from box).", fs=10.4, fw=650, anchor="start", halo=False))
    o.append(txt(410, 57, "• BRN breakers have a coiled white pigtail: land pigtail on isolated", fs=10.4, fw=650, anchor="start", halo=False))
    o.append(txt(418, 71, "neutral bar (1 white wire/hole), branch white on breaker Load-N.", fs=10.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(410, 86, "• Bond separate ground bar to steel tub; torque lugs to door chart.", fs=10.2, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-04: FULL-WIDTH MEASURED ELEVATION — KITCHEN EAST FRIDGE WALL (1 & 3)
# ---------------------------------------------------------------------------
def svg_e04_kitchen_east_full() -> str:
    W, H = 780, 404
    s = 2.58
    ox, fy = 66.0, 334.0
    ww = 126.25 * s  # 325.7 px

    def EX(n_from_se: float) -> float:
        return ox + (126.25 - n_from_se) * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Kitchen East fridge wall full measured elevation facing east at equal horizontal and vertical scale")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(ox, 13, "North end (126 1/4″)", fs=11.6, fw=750, fill=MUTED, anchor="start"))
    o.append(txt(ox + ww, 13, "SE corner (Tape 0″)", fs=11.6, fw=800, anchor="end"))
    o.append(txt(ox - 10, 11, "AFF", fs=10.5, fw=800, fill=MUTED, anchor="end", halo=False))

    o.append(f'<rect x="{ox:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    # Hallway opening (90..126.25" N, 0..84" H)
    o.append(f'<rect x="{EX(126.25):.1f}" y="{Y(84):.1f}" width="{36.25*s:.1f}" height="{84*s:.1f}" fill="#e6eff1" stroke="#5b7c85" stroke-dasharray="5 3"/>')
    o.append(txt(EX(108), Y(46), "Hallway", fs=11.8, fw=700, fill="#3b5b63"))
    o.append(txt(EX(108), Y(39), "opening", fs=11.8, fw=700, fill="#3b5b63"))

    # Fridge bay (56..86" N, 0..70" H)
    o.append(f'<rect x="{EX(86):.1f}" y="{Y(70):.1f}" width="{30*s:.1f}" height="{70*s:.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(txt(EX(71), Y(50), "Haier Fridge", fs=11.8, fw=750, fill=METAL_LINE))
    o.append(txt(EX(71), Y(43), "27 9/16″ W", fs=10.8, fw=650, fill=METAL_LINE))

    # Base cabinets & Upper cabinets
    o.append(f'<rect x="{EX(56):.1f}" y="{Y(36):.1f}" width="{56*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b" stroke-width="1.4"/>')
    o.append(f'<line x1="{EX(36):.1f}" y1="{Y(36):.1f}" x2="{EX(36):.1f}" y2="{Y(0):.1f}" stroke="#75928b" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{EX(56):.1f}" y1="{Y(36):.1f}" x2="{EX(0):.1f}" y2="{Y(36):.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="{EX(54):.1f}" y="{Y(96):.1f}" width="{54*s:.1f}" height="{42*s:.1f}" fill="none" stroke="#75928b" stroke-width="1.3" stroke-dasharray="5 3"/>')
    o.append(txt(EX(43), Y(88), "Uppers", fs=11.2, fw=650, fill=MUTED))

    # Tan 24"-34" level drill band behind base cabinets
    o.append(f'<rect x="{EX(84):.1f}" y="{Y(34):.1f}" width="{84*s:.1f}" height="{10*s:.1f}" fill="{TAN_BAND}" opacity="0.72"/>')

    # Subpanel Backside Red No-Screw Zone (13..27.5" N, 53..77" AFF) + Steel Plate Riser Zone (77..121.5" AFF) + 2x4 ceiling crown blocking
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(77):.1f}" width="{14.5*s:.1f}" height="{24*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.8"/>')
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(121.5):.1f}" width="{14.5*s:.1f}" height="{44.5*s:.1f}" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 2"/>')
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(121.5):.1f}" width="{14.5*s:.1f}" height="{4*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.4"/>')

    # Shaded allowed field-placement zones (E1 & E2 lowered to 42" AFF center!)
    o.append(f'<rect x="{EX(12):.1f}" y="{Y(45):.1f}" width="{8*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(52):.1f}" y="{Y(45):.1f}" width="{22*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(79):.1f}" y="{Y(15):.1f}" width="{11*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')

    # Orthogonal Wire Runs: #1 and #3 exit lower NORTH (left in kitchen view, EX(28.5)); 2A/4/5 exit lower SOUTH (EX(12.5)) to 30" row
    o.append(f'<polyline points="{EX(13):.1f},{Y(58):.1f} {EX(11.5):.1f},{Y(58):.1f} {EX(11.5):.1f},{Y(30):.1f} {EX(0):.1f},{Y(30):.1f}" fill="none" stroke="{GREY}" stroke-width="1.7" stroke-dasharray="4 3"/>')
    o.append(f'<polyline points="{EX(27.5):.1f},{Y(58):.1f} {EX(29.5):.1f},{Y(58):.1f} {EX(29.5):.1f},{Y(34):.1f} {EX(10):.1f},{Y(34):.1f} {EX(10):.1f},{Y(42):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.3"/>')
    o.append(f'<polyline points="{EX(10):.1f},{Y(42):.1f} {EX(45):.1f},{Y(42):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.1" stroke-dasharray="5 2"/>')
    o.append(f'<polyline points="{EX(27.5):.1f},{Y(62):.1f} {EX(31.5):.1f},{Y(62):.1f} {EX(31.5):.1f},{Y(24):.1f} {EX(78):.1f},{Y(24):.1f} {EX(78):.1f},{Y(12):.1f}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.3"/>')

    o.append(outlet_sym(EX(10), Y(42), TEAL, True))
    o.append(outlet_sym(EX(45), Y(42), TEAL, True))
    o.append(outlet_sym(EX(78), Y(12), BLUE_RUN, False))

    o.append(txt(EX(9.5), Y(48.5), "E1 (#1)", fs=11.2, fw=800, fill=TEAL_DARK))
    o.append(txt(EX(44), Y(48.5), "E2 (#1)", fs=11.2, fw=800, fill=TEAL_DARK))
    o.append(txt(EX(74), Y(11), "Ref (#3)", fs=11.5, fw=800, fill=BLUE_RUN, anchor="start"))

    # Left Vertical Height Axis (AFF — 42" counter height!)
    for h_val in (0, 12, 24, 34, 42, 53, 77, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        o.append(txt(ox - 10, hy + 4, h_str, fs=10.8, fw=700, anchor="end", halo=False))

    # Bottom Horizontal Tape-Station Dimension Bar
    ay = fy + 18
    o.append(f'<line x1="{ox:.1f}" y1="{ay}" x2="{ox+ww:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_val, st_str, dy_s, tk_l in [
        (0, "0″", 15, 4),
        (10, "10″", 26, 13),
        (13, "13″", 15, 4),
        (27.5, "27 1/2″", 15, 4),
        (45, "45″", 15, 4),
        (56, "56″", 15, 4),
        (78, "78″", 15, 4),
        (90, "90″", 15, 4),
        (126.25, "126 1/4″", 15, 4),
    ]:
        sx = EX(st_val)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+tk_l}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + dy_s, st_str, fs=10.3, fw=700, halo=False))
    o.append(txt(ox + ww / 2, ay + 40, "Inches North from SE corner (Tape 0″) · add +3/4″ off bare subfloor", fs=11, fw=650, fill=MUTED, halo=False))

    # Right Side [414..770]: Clear Trade Cutaway & Field-Range Guide
    o.append(f'<rect x="414" y="18" width="356" height="368" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(428, 39, "How to read & mark the East wall", fs=13.2, fw=800, anchor="start", halo=False))

    legend_items = [
        (MINT_ZONE, TEAL, "Green box: allowed field adjustment window"),
        (TAN_BAND, WOOD_LINE, "Tan band: 24″–34″ AFF (24 3/4″–34 3/4″ subfloor)"),
        ("url(#noBoxHatch)", RUST, "Red hatch: 13″–27 1/2″ N × 53″–77″ AFF"),
    ]
    for idx, (bf, bs, ltxt) in enumerate(legend_items):
        ly = 59 + idx * 27
        o.append(f'<rect x="428" y="{ly-11}" width="17" height="13" fill="{bf}" stroke="{bs}" stroke-width="1.4"/>')
        o.append(txt(453, ly, ltxt, fs=11.6, fw=650, anchor="start", halo=False))
    o.append(txt(453, 128, "(53 3/4″–77 3/4″ subfloor) — no screws or boxes", fs=11.5, fw=750, fill=RUST, anchor="start", halo=False))

    o.append(f'<rect x="428" y="142" width="17" height="13" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-dasharray="3 2"/>')
    o.append(txt(453, 153, "Amber zone (77″–121 1/2″ AFF): 1/16″ steel plates", fs=11.4, fw=650, anchor="start", halo=False))
    o.append(txt(453, 168, "+ flat 2×4 ceiling crown blocking (13″–27 1/2″ N)", fs=11.4, fw=700, fill=WOOD_LINE, anchor="start", halo=False))

    o.append(f'<line x1="428" y1="184" x2="756" y2="184" stroke="{LINE}"/>')
    notes = [
        ("Circuit 1 (Yellow 12/2, 20 A AFCI, lower N side KO):", TEAL_DARK, 750),
        ("• Drops outside panel bay to 34″ AFF (34 3/4″ subfloor).", INK, 600),
        ("• E1 start 10″ N (4″–12″ N clear of 13″ panel bay), 42″ AFF", INK, 600),
        ("  (6″ above 36″ counter, 2″ above 40″ stone upstand).", INK, 600),
        ("• E2 start 45″ N (30″–52″ N, within 24″ of 56″ fridge edge).", INK, 600),
        ("• Both horizontal 20 A GFCI outlets wired on LINE only.", INK, 650),
        ("Circuit 3 (Yellow 12/2, 20 A Dual-Func., lower N KO):", BLUE_RUN, 750),
        ("• Level bore at 24″ AFF (24 3/4″ subfloor), drops to 12″ AFF", INK, 600),
        ("  at 78″ N (68″–79″ N near north/left fridge edge).", INK, 600),
        ("• Regular flush 1-gang plastic box (Haier 2″ rear air gap).", INK, 600),
    ]
    ny = 202
    for ntxt, ncol, nfw in notes:
        o.append(txt(428, ny, ntxt, fs=11.2, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 15.8

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-05: FULL-WIDTH MEASURED ELEVATION — KITCHEN SOUTH SINK WALL (2A, 4, 5)
# ---------------------------------------------------------------------------
def svg_e05_kitchen_south_full() -> str:
    W, H = 780, 396
    s = 2.58
    ox, fy = 64.0, 336.0
    ww = 147.0 * s  # 379.3 px

    def SX(w_from_se: float) -> float:
        return ox + w_from_se * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Kitchen South sink wall full measured elevation facing south at equal horizontal and vertical scale")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(ox - 10, 11, "AFF", fs=10.5, fw=800, fill=MUTED, anchor="end", halo=False))
    o.append(txt(ox, 13, "SE corner (Tape 0″)", fs=11.6, fw=800, anchor="start"))
    o.append(txt(ox + ww, 13, "SW corner (147″)", fs=11.6, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{ox:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    # Old pie-safe cover wall with new 2x4 blocking (26..59" W, 36..84" AFF)
    o.append(f'<rect x="{SX(26):.1f}" y="{Y(84):.1f}" width="{33*s:.1f}" height="{48*s:.1f}" fill="#fbf4e2" stroke="{WOOD_LINE}" stroke-dasharray="4 2"/>')
    o.append(txt(SX(42.5), Y(77), "2×4 cover-wall", fs=10.3, fw=700, fill=WOOD_LINE))
    o.append(txt(SX(42.5), Y(70), "blocking", fs=10.3, fw=700, fill=WOOD_LINE))

    # Window & Rear Door
    o.append(f'<rect x="{SX(73):.1f}" y="{Y(86):.1f}" width="{34*s:.1f}" height="{40*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.5"/>')
    o.append(txt(SX(90), Y(66), "Window (46″ sill)", fs=11.3, fw=700, fill="#355861"))
    o.append(f'<rect x="{SX(116):.1f}" y="{Y(84):.1f}" width="{28*s:.1f}" height="{84*s:.1f}" fill="#e6eff1" stroke="#5b7c85" stroke-dasharray="5 3"/>')
    o.append(txt(SX(130), Y(48), "Rear door", fs=11.3, fw=700, fill="#3b5b63"))
    o.append(txt(SX(130), Y(40), "+ casing", fs=10.8, fw=650, fill="#3b5b63"))

    # Base cabinets per 16 Dec cabinet order: 0-36 corner, 36-51 15" base, 51-75 24" DW, 75-108 33" sink base (+2-3.5" filler)
    o.append(f'<rect x="{SX(0):.1f}" y="{Y(36):.1f}" width="{111*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b" stroke-width="1.4"/>')
    for cdiv in (36, 51, 75, 108):
        o.append(f'<line x1="{SX(cdiv):.1f}" y1="{Y(36):.1f}" x2="{SX(cdiv):.1f}" y2="{Y(0):.1f}" stroke="#75928b" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(36):.1f}" x2="{SX(111):.1f}" y2="{Y(36):.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(txt(SX(43.5), Y(5.5), "15″", fs=10.2, fw=650, fill=MUTED))
    o.append(txt(SX(63), Y(18), "DW bay", fs=11.0, fw=700, fill=MUTED))
    o.append(txt(SX(91.5), Y(5.5), "Sink ctr 91 1/2″", fs=10.8, fw=750, fill=TEAL_DARK))

    o.append(f'<rect x="{SX(0):.1f}" y="{Y(96):.1f}" width="{16*s:.1f}" height="{42*s:.1f}" fill="none" stroke="#75928b" stroke-dasharray="4 2"/>')

    # Unmeasured insulated pipe obstacle (~20" W — VERIFY IN FIELD)
    o.append(f'<rect x="{SX(17):.1f}" y="{Y(121.5):.1f}" width="{6*s:.1f}" height="{121.5*s:.1f}" fill="{RUST_SOFT}" opacity="0.55"/>')
    o.append(f'<line x1="{SX(20):.1f}" y1="{Y(121.5):.1f}" x2="{SX(20):.1f}" y2="{Y(0):.1f}" stroke="{RUST}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    o.append(txt(SX(24), Y(108), "Pipe ~20″ (VERIFY IN FIELD)", fs=10.6, fw=750, fill=RUST, anchor="start"))

    # Shaded allowed zones (42" AFF counter outlets; 78 1/2"-80" W x 14"-20" AFF under-sink 2-gang)
    o.append(f'<rect x="{SX(27):.1f}" y="{Y(45):.1f}" width="{11*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(48):.1f}" y="{Y(45):.1f}" width="{10*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(78.5):.1f}" y="{Y(20):.1f}" width="{4*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')

    # Shared 30" AFF Drilled Row around SE corner to 79" W under-sink 2-gang
    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(30):.1f}" x2="{SX(79):.1f}" y2="{Y(30):.1f}" stroke="{TEAL}" stroke-width="3"/>')
    o.append(f'<line x1="{SX(30):.1f}" y1="{Y(30):.1f}" x2="{SX(30):.1f}" y2="{Y(42):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(55):.1f}" y1="{Y(30):.1f}" x2="{SX(55):.1f}" y2="{Y(42):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(79):.1f}" y1="{Y(30):.1f}" x2="{SX(79):.1f}" y2="{Y(15):.1f}" stroke="{BLUE_RUN}" stroke-width="2.4"/>')

    o.append(outlet_sym(SX(30), Y(42), TEAL, True))
    o.append(outlet_sym(SX(55), Y(42), TEAL, True))
    o.append(f'<rect x="{SX(79)-8:.1f}" y="{Y(15)-4:.1f}" width="16" height="8" rx="1.5" fill="{BLUE_RUN}" stroke="#fff" stroke-width="1.2"/>')

    o.append(txt(SX(31), Y(49.5), "S1 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(SX(55.5), Y(49.5), "S2 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(SX(83), Y(26.5), "2-gang 79″", fs=10.3, fw=800, fill=BLUE_RUN, anchor="start"))
    o.append(txt(SX(83), Y(19.5), "(#4, #5)", fs=10.1, fw=750, fill=BLUE_RUN, anchor="start"))

    # Left Vertical Height Axis (AFF — 42" counter height & 46" sill)
    for h_val in (0, 15, 30, 36, 42, 46, 86, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        dy = -2 if h_val == 46 else (7 if h_val == 42 else 4)
        o.append(txt(ox - 10, hy + dy, h_str, fs=10.5, fw=700, anchor="end", halo=False))

    # Bottom Horizontal Tape-Station Dimension Bar
    ay = fy + 18
    o.append(f'<line x1="{ox:.1f}" y1="{ay}" x2="{ox+ww:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_val, st_str, dy_s in [
        (0, "0″", 16),
        (20, "20″", 16),
        (36, "36″", 16),
        (51, "51″", 16),
        (75, "75″", 16),
        (91.5, "91 1/2″", 16),
        (108, "108″", 16),
        (147, "147″", 16),
    ]:
        sx = SX(st_val)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + dy_s, st_str, fs=10.1, fw=700, halo=False))
    o.append(txt(ox + ww / 2, ay + 34, "Inches West from SE corner (Tape 0″) · 33″ sink base 75″–108″ W", fs=10.8, fw=650, fill=MUTED, halo=False))

    # Right Side [462..770]: SE Corner Drilling & Sink-Wall Constraints Card
    o.append(f'<rect x="462" y="18" width="308" height="360" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(476, 40, "SE corner 30″ row & sink constraints", fs=13, fw=800, anchor="start", halo=False))
    cnotes = [
        ("Three cables exit lower south KO (30″ row):", TEAL_DARK, 750),
        ("• Circuit 2 Cable A (Yellow 12/2, LINE GFCIs)", INK, 650),
        ("• Circuit 4 Dishwasher (Yellow 12/2, left GFCI)", INK, 650),
        ("• Circuit 5 Future disposal (White 14/2, right GFCI)", INK, 650),
        ("  (No disposal or air switch installed; outlet active.)", MUTED, 600),
        ("Cover-wall cavity (26″–59″) & SE corner rules:", RUST, 750),
        ("1. Identify ~20″ pipe first; treat unknown as gas.", INK, 600),
        ("2. Staple 2A, 4, 5 to back of new 2×4 studs off flues;", INK, 600),
        ("   bore solid studs level at 30″ w/ 1/16″ nail plates.", INK, 600),
        ("3. Fire-caulk top/bottom fireblocks; never cut bracing.", INK, 600),
        ("Why S1, S2 & 79″ W under-sink 2-gang sit here:", TEAL_DARK, 750),
        ("• S1 ~30″ W (27″–38″) & S2 ~55″ W (48″–58″) at", INK, 600),
        ("  42″ AFF (42 3/4″ subfloor) cover 0″–75″ counter.", INK, 600),
        ("• Cabinet run: 0″–36″ corner, 36″–51″ 15″ base,", INK, 600),
        ("  51″–75″ DW (no boxes), 75″–108″ 33″ sink base.", INK, 600),
        ("• Set 2-gang at 78 1/2″–80″ W (aim 79″) × 15″ AFF;", INK, 650),
        ("  check any box near 76″ W so plate clears 75″ side.", RUST, 700),
    ]
    ny = 62
    for ntxt, ncol, nfw in cnotes:
        o.append(txt(476, ny, ntxt, fs=11.1, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 16.0

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-06: MEASURED WEST RANGE WALL (39 1/2" W1 + 2x6 LEDGE + W2-N) & DRAFT 5-CAN + P1 LIGHTS
# ---------------------------------------------------------------------------
def svg_e06_kitchen_west_lights() -> str:
    W, H = 780, 366
    s = 2.18
    wx0, fy = 66.0, 314.0
    ww = 66.25 * s  # 144.4 px -> x=[66..210.4]

    def WX(n_from_step: float) -> float:
        return wx0 + n_from_step * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Kitchen West range wall with 9-inch stone ledge blocking, North-return W2-N inset, and draft 5-can plus P1 kitchen lighting plan")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(16, 17, "West range wall & North-return W2-N (equal scale)", fs=12.4, fw=800, anchor="start"))
    o.append(txt(wx0 - 8, 33, "AFF", fs=10.0, fw=800, fill=MUTED, anchor="end", halo=False))
    o.append(txt(wx0, 33, "S step (0″)", fs=10.2, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(wx0 + ww + 4, 33, "NW (66 1/4″)", fs=10.2, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{wx0:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    # Left base (0..18" gas shutoff keep-out), Viking 30" range (18..48"), Right base (48..66.25")
    o.append(f'<rect x="{WX(0):.1f}" y="{Y(36):.1f}" width="{18*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3"/>')
    o.append(txt(WX(9), Y(16), "Gas", fs=10.0, fw=800, fill=RUST))
    o.append(txt(WX(9), Y(7), "zone", fs=9.8, fw=750, fill=RUST))
    o.append(f'<rect x="{WX(18):.1f}" y="{Y(36):.1f}" width="{30*s:.1f}" height="{36*s:.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(txt(WX(28.5), Y(23), "Viking", fs=10.5, fw=750, fill=METAL_LINE))
    o.append(txt(WX(28.5), Y(13), "30″", fs=10.5, fw=750, fill=METAL_LINE))
    o.append(f'<rect x="{WX(48):.1f}" y="{Y(36):.1f}" width="{18.25*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b"/>')

    # 2x6 stone-ledge blocking (40 1/4" to 45 3/4" AFF; 41" in W1 bay) & cleats at 43 3/4"
    o.append(f'<rect x="{WX(0):.1f}" y="{Y(45.75):.1f}" width="{ww:.1f}" height="{5.5*s:.1f}" fill="#efe1c4" stroke="{WOOD_LINE}" stroke-width="1.1" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{WX(0):.1f}" y1="{Y(43.75):.1f}" x2="{WX(66.25):.1f}" y2="{Y(43.75):.1f}" stroke="{WOOD_LINE}" stroke-width="1.1" stroke-dasharray="4 2"/>')

    # Zephyr Savona hood canopy + chimney
    o.append(f'<polygon points="{WX(18):.1f},{Y(67.5):.1f} {WX(48):.1f},{Y(67.5):.1f} {WX(37.3):.1f},{Y(75):.1f} {WX(28.7):.1f},{Y(75):.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(f'<rect x="{WX(28.7):.1f}" y="{Y(121.5):.1f}" width="{8.625*s:.1f}" height="{46.5*s:.1f}" fill="#eef3f2" stroke="{METAL_LINE}" stroke-dasharray="4 2"/>')

    # Allowed zones: W1 at 39 1/2" AFF (4"-14" N), RG-1 in right base (50"-64" N x 12"-20" AFF)
    o.append(f'<rect x="{WX(4):.1f}" y="{Y(41):.1f}" width="{10*s:.1f}" height="{3*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{WX(50):.1f}" y="{Y(20):.1f}" width="{14*s:.1f}" height="{8*s:.1f}" fill="{MINT_ZONE}" stroke="{BLUE_RUN}"/>')

    # Attic bundle drops: 2B into W1 (39 1/2") then level round NW corner to W2-N!
    o.append(f'<polyline points="{WX(9):.1f},{Y(121.5):.1f} {WX(9):.1f},{Y(39.5):.1f} {WX(66.25):.1f},{Y(39.5):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.4" marker-end="url(#arrTeal)"/>')
    o.append(f'<line x1="{WX(33):.1f}" y1="{Y(121.5):.1f}" x2="{WX(33):.1f}" y2="{Y(84.5):.1f}" stroke="{PURPLE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(56):.1f}" y1="{Y(121.5):.1f}" x2="{WX(56):.1f}" y2="{Y(14):.1f}" stroke="{BLUE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(42):.1f}" y1="{Y(121.5):.1f}" x2="{WX(42):.1f}" y2="{Y(8):.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="4 2"/>')

    o.append(outlet_sym(WX(9), Y(39.5), TEAL, True))
    o.append(outlet_sym(WX(33), Y(84.5), PURPLE_RUN, False))
    o.append(outlet_sym(WX(56), Y(14), BLUE_RUN, True))
    o.append(jbox_sym(WX(42), Y(8), 9.5))

    o.append(txt(WX(14.5), Y(51), "W1 (39 1/2″)", fs=10.2, fw=800, fill=TEAL_DARK, anchor="start"))

    # Left AFF Height Axis
    for hv in (0, 14, 36, 39.5, 45.75, 67.5, 84.5, 121.5):
        hy = Y(hv)
        o.append(f'<line x1="{wx0-6:.1f}" y1="{hy:.1f}" x2="{wx0:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        lbl_map = {39.5: "39 1/2″", 45.75: "45 3/4″", 67.5: "67 1/2″", 84.5: "84 1/2″", 121.5: "121 1/2″"}
        hs = lbl_map.get(hv, f"{int(hv)}″")
        dy = 9 if hv == 36 else (0 if hv == 39.5 else (-2 if hv == 45.75 else 4))
        o.append(txt(wx0 - 8, hy + dy, hs, fs=9.6, fw=700, anchor="end", halo=False))

    # Bottom station bar for West wall
    wx1 = wx0 + ww
    ay = fy + 15
    o.append(f'<line x1="{wx0:.1f}" y1="{ay}" x2="{wx1:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_v, st_s in [(0, "0″"), (18, "18″"), (33, "33″"), (48, "48″"), (66.25, "66 1/4″")]:
        sx = WX(st_v)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + 14, st_s, fs=9.9, fw=700, halo=False))
    o.append(txt(wx0 + ww / 2, ay + 30, "Inches North from S step (0″)", fs=10.2, fw=650, fill=MUTED, halo=False))

    # Middle Inset Card [236..420]: North-Return W2-N Detail (reused from plans/kitchen-electrical northReturnElev!)
    o.append(f'<rect x="236" y="42" width="184" height="310" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(246, 59, "North return: W2-N (Facing N)", fs=11.0, fw=800, fill=TEAL_DARK, anchor="start", halo=False))
    # Mini North-return elevation at equal scale (k=4.6 px/in, 0..24" E of bare west studs, 30..48" AFF)
    nk = 4.8
    nx0, nfy = 266.0, 178.0

    def NX(e_in: float) -> float:
        return nx0 + e_in * nk

    def NY(aff: float) -> float:
        return nfy - (aff - 28.0) * nk

    o.append(f'<rect x="{NX(0):.1f}" y="{NY(48):.1f}" width="{24*nk:.1f}" height="{20*nk:.1f}" fill="#fbfcfa" stroke="{INK}" stroke-width="1.5"/>')
    # Corner post dashed (0..3.5" E), stone finish build-up (0..1.375" E), counter top 36"
    o.append(f'<rect x="{NX(0):.1f}" y="{NY(48):.1f}" width="{3.5*nk:.1f}" height="{20*nk:.1f}" fill="none" stroke="{WOOD_LINE}" stroke-dasharray="3 2"/>')
    o.append(f'<rect x="{NX(0):.1f}" y="{NY(48):.1f}" width="{1.375*nk:.1f}" height="{12*nk:.1f}" fill="#e6e0d4" stroke="#8a7b62"/>')
    o.append(f'<rect x="{NX(1.375):.1f}" y="{NY(36):.1f}" width="{(24-1.375)*nk:.1f}" height="{8*nk:.1f}" fill="#eaf1ed" stroke="#75928b"/>')
    # New 2x blocking below W2-N (top at ~38 3/8" AFF)
    o.append(f'<rect x="{NX(3.5):.1f}" y="{NY(38.375):.1f}" width="{12*nk:.1f}" height="{1.5*nk:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    # Cable B level round corner at 39 1/2" into W2-N at 5 3/4" E of bare west studs
    o.append(f'<line x1="{NX(0)-10:.1f}" y1="{NY(39.5):.1f}" x2="{NX(5.75):.1f}" y2="{NY(39.5):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(outlet_sym(NX(5.75), NY(39.5), TEAL, True))
    o.append(txt(NX(9.2), NY(39.5) + 3, "W2-N (5 3/4″ E)", fs=9.8, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(NX(0), NY(48) - 5, "0″ bare studs", fs=9.2, fw=750, anchor="start", halo=False))

    wn_notes = [
        ("• W2 moved off West tile to North", INK, 650),
        ("  1/2″ drywall: 5 3/4″ E of bare", TEAL_DARK, 750),
        ("  west studs (5 1/2″–6 1/2″ E max;", INK, 650),
        ("  4 1/8″–5 1/8″ E of stone face).", INK, 600),
        ("• Center 39 1/2″ AFF (+3/4″ subfl.)", TEAL_DARK, 750),
        ("  on new 2× blocking (top ~38 3/8″),", INK, 600),
        ("  never on corner post (stop & ask", RUST, 700),
        ("  if post east face exceeds 4 1/2″).", RUST, 700),
        ("• Reach (CEC 210.52(C)): 18 1/4″ +", INK, 600),
        ("  4 3/8″ gives ~22 5/8″ (23 1/2″", INK, 650),
        ("  max, under 24″ code limit).", INK, 650),
        ("• West 2×6 ledge blocking 40 1/4″", WOOD_LINE, 700),
        ("  to 45 3/4″ (41″ in W1 bay), cleats", INK, 600),
        ("  43 3/4″; cables 1 1/4″+ behind.", INK, 600),
    ]
    wny = 196
    for ntxt, ncol, nfw in wn_notes:
        o.append(txt(244, wny, ntxt, fs=9.6, fw=nfw, fill=ncol, anchor="start", halo=False))
        wny += 11.2

    # Right Card [430..770]: Circuit 8 DRAFT 5-Can Recessed + P1 Sink Pendant Plan (North up)
    o.append(f'<rect x="430" y="10" width="340" height="342" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(442, 28, "Circuit 8 lights: Draft 5× 4″ cans + P1 (after cabinets)", fs=11.6, fw=800, anchor="start", halo=False))

    ks = 1.82
    kx0, ky0 = 458.0, 56.0

    def KX(x_in: float) -> float:
        return kx0 + x_in * ks

    def KY(y_in: float) -> float:
        return ky0 + (y_in - 108.0) * ks

    def kpts(poly: list[tuple[float, float]]) -> str:
        return " ".join(f"{KX(px):.1f},{KY(py):.1f}" for px, py in poly)

    kpoly = [(31.5, 108), (147, 108), (147, 234), (0, 234), (0, 174), (31.5, 174)]
    o.append(f'<polygon points="{kpts(kpoly)}" fill="#f8fbf9" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="{KX(39):.1f}" y="{KY(210):.1f}" width="{108*ks:.1f}" height="{24*ks:.1f}" fill="#e6efec" stroke="{LINE}"/>')
    o.append(f'<rect x="{KX(145):.1f}" y="{KY(114):.1f}" width="{5*ks:.1f}" height="{24*ks:.1f}" fill="{PAPER}"/>')

    o.append(f'<rect x="{KX(144):.1f}" y="{KY(206):.1f}" width="6" height="18" fill="{RUST}"/>')
    o.append(jbox_sym(KX(147), KY(188), 11.0))
    o.append(outlet_sym(KX(141), KY(108), TEAL, True))

    # Draft spots (SE inside corner = (147, 234) -> x = 147 - W, y = 234 - N):
    # R1 (85.5W, 93N)->(61.5,141), R2 (30W, 93N)->(117,141), R3 (30W, 36N)->(117,198),
    # R4 (85.5W, 36N)->(61.5,198), R5 (130W, 36N)->(17,198), P1 (91.5W, 13N)->(55.5,221)
    o.append(f'<polyline points="{kpts([(147, 206), (147, 188), (141, 188), (141, 111)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    # Dimmer 1 chain: SW-ENTRY -> R2 -> R3 and R2 -> R1 -> R4 -> R5
    o.append(f'<polyline points="{kpts([(138, 111), (117, 141), (117, 198)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    o.append(f'<polyline points="{kpts([(117, 141), (61.5, 141), (61.5, 198), (17, 198)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    # Dimmer 2 leg: SW-ENTRY -> P1 (91 1/2" W, 13" N)
    o.append(f'<polyline points="{kpts([(133, 111), (55.5, 124), (55.5, 221)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="1.9" stroke-dasharray="4 3"/>')

    for cid, cx_i, cy_i, dx_l, dy_l in [
        ("R1", 61.5, 141, 0, -9),
        ("R2", 117.0, 141, 11, -5),
        ("R3", 117.0, 198, 12, 4),
        ("R4", 61.5, 198, 12, -4),
        ("R5", 17.0, 198, 0, -9),
    ]:
        o.append(f'<circle cx="{KX(cx_i):.1f}" cy="{KY(cy_i):.1f}" r="5.5" fill="{PAPER}" stroke="{BLUE_RUN}" stroke-width="2" stroke-dasharray="3 2"/>')
        o.append(txt(KX(cx_i) + dx_l, KY(cy_i) + dy_l, cid, fs=9.8, fw=800, fill=BLUE_RUN))

    o.append(f'<circle cx="{KX(55.5):.1f}" cy="{KY(221):.1f}" r="6.8" fill="{AMBER_SOFT}" stroke="{PURPLE_RUN}" stroke-width="2.2"/>')
    o.append(txt(KX(55.5) + 10, KY(221) + 4, "P1 (91 1/2″ W)", fs=10.0, fw=800, fill=PURPLE_RUN, anchor="start"))

    o.append(txt(KX(143), ky0 - 8, "SW-ENTRY: 2 plain dimmers (6″ W of NE, 48″ AFF)", fs=10.2, fw=750, fill=TEAL_DARK, anchor="end"))
    o.append(txt(KX(138), KY(183), "Kitchen Light Box", fs=9.8, fw=750, fill=AMBER, anchor="end"))
    o.append(txt(442, 304, "Draft spots (not fixed): drill no ceiling holes until cabinets", fs=9.9, fw=750, fill=RUST, anchor="start", halo=False))
    o.append(txt(442, 319, "install. Only SW-ENTRY & its 3 cables rough in pre-drywall.", fs=9.8, fw=650, fill=INK, anchor="start", halo=False))
    o.append(txt(442, 334, "Light Box splices feed + SW-ENTRY + 4 room feeds live now.", fs=9.8, fw=700, fill=TEAL_DARK, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-07: BREAKER 11 — UNCHANGED DRAWING FROM R14 (build_electrical_master_r14_v3.py)
# ---------------------------------------------------------------------------
def svg_e07_breaker11_plan_and_band() -> str:
    W, H = 780, 336
    o = [svg_open(W, H, "Breaker 11 Living Room and Bedroom zoomed plan with doors, closet, box-to-box attic hops, and 4-inch trim-band detail")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="474" height="316" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Breaker 11 box-to-box attic daisy chains (North up, equal scale)", fs=12.6, fw=800, anchor="start", halo=False))

    s = 0.85
    ox, oy = 128.0 - 270 * s, 46.0

    def X(xi: float) -> float:
        return ox + xi * s

    def Y(yi: float) -> float:
        return oy + yi * s

    def pts(p: list[tuple[float, float]]) -> str:
        return " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in p)

    o.append(f'<polygon points="{pts([(270, 88), (352.4, 88), (352.4, 142), (270, 142)])}" fill="#f5f7f6" stroke="{GREY}" stroke-width="1.4"/>')
    o.append(f'<polygon points="{pts([(270, 142), (293.7, 142), (293.7, 297.75), (270, 297.75)])}" fill="#f5f7f6" stroke="{GREY}" stroke-width="1.4"/>')
    o.append(f'<polygon points="{pts([(315.4, 0), (437.525, 0), (474, 34), (474, 96), (437.525, 136), (352, 136), (352, 88), (315.4, 88)])}" fill="{PAPER}" stroke="{INK}" stroke-width="2.1"/>')
    o.append(f'<polygon points="{pts([(315.4, 0), (338.025, 0), (338.025, 82.3125), (315.4, 82.3125)])}" fill="#fbf6ea" stroke="{WOOD_LINE}" stroke-dasharray="3 2"/>')
    o.append(f'<polygon points="{pts([(293.7, 142), (473.4, 142), (508, 178), (508, 258), (473.4, 297.75), (293.7, 297.75)])}" fill="{PAPER}" stroke="{INK}" stroke-width="2.1"/>')

    for dx0, dy0, dw, dh in [
        (349, 102, 6, 26),
        (312, 139, 30, 6),
        (291, 206, 6, 38),
    ]:
        o.append(f'<rect x="{X(dx0):.1f}" y="{Y(dy0):.1f}" width="{dw*s:.1f}" height="{dh*s:.1f}" fill="{PAPER}"/>')

    o.append(f'<rect x="{X(382):.1f}" y="{Y(281):.1f}" width="{34*s:.1f}" height="{16.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}"/>')

    o.append(f'<polyline points="{pts([(291, 139), (291, 124), (395, 124), (395, 131)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="{pts([(387, 131), (387, 94), (356, 94), (356, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="{pts([(364, 7), (364, 22), (424, 22), (424, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')

    o.append(f'<polyline points="{pts([(291, 146), (291, 162), (412, 162), (412, 149)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="{pts([(404, 149), (404, 196), (340, 196), (340, 290)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="{pts([(349, 293), (349, 258), (453, 258), (453, 290)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')

    o.append(jbox_sym(X(285), Y(142), 13))

    for xi, yi, col in [
        (395, 134, BLUE_RUN),
        (356, 3, BLUE_RUN),
        (424, 3, BLUE_RUN),
        (412, 144, TEAL),
        (340, 295, TEAL),
        (453, 295, TEAL),
    ]:
        o.append(outlet_sym(X(xi), Y(yi), col, True))

    o.append(txt(X(326.7), Y(46), "Closet", fs=8.8, fw=700, fill=WOOD_LINE, halo=False))
    o.append(txt(X(283), Y(106), "Hall", fs=10.2, fw=650, fill=MUTED))
    o.append(txt(X(399), Y(275), "Fireplace", fs=10.5, fw=700, fill=WOOD_LINE))
    o.append(txt(X(282), Y(262), "No-box", fs=10.5, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(282), Y(274), "pocket", fs=10.5, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(274), Y(146), "Box JB-COMMON", fs=10.8, fw=800, fill=AMBER, anchor="end"))

    o.append(txt(X(340), Y(119), "Hop 1 (24 ft)", fs=10.5, fw=750, fill=BLUE_RUN))
    o.append(txt(X(366), Y(66), "Hop 2 (31 ft)", fs=10.5, fw=750, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(394), Y(35), "Hop 3 (24 ft)", fs=10.5, fw=750, fill=BLUE_RUN))

    o.append(txt(X(348), Y(175), "Hop 1 (27 ft)", fs=10.5, fw=750, fill=TEAL_DARK))
    o.append(txt(X(350), Y(214), "Hop 2 (39 ft)", fs=10.5, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(402), Y(251), "Hop 3 (28 ft)", fs=10.5, fw=750, fill=TEAL_DARK))

    o.append(txt(X(404), Y(126), "B3 (reused)", fs=11, fw=800, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(356), Y(-7), "B1", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(424), Y(-7), "B2", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(422), Y(157), "LN-1", fs=11.5, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(340), Y(312), "LS-W", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(X(453), Y(312), "LS-E", fs=11.5, fw=800, fill=TEAL_DARK))

    o.append(f'<rect x="494" y="10" width="276" height="138" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(506, 27, "Side section: why runs hop via attic", fs=12.4, fw=800, anchor="start", halo=False))
    o.append(txt(508, 42, "Attic joists (fire-caulk every top-plate hole)", fs=10.8, fw=650, fill=WOOD_LINE, anchor="start", halo=False))
    o.append(f'<rect x="508" y="48" width="248" height="23" fill="#f7f1e4" stroke="#d9c9a4"/>')
    o.append(f'<line x1="508" y1="125" x2="756" y2="125" stroke="{INK}" stroke-width="2"/>')
    o.append(jbox_sym(532, 60, 12))
    o.append(f'<polyline points="539,60 596,60 596,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="603,109 603,55 666,55 666,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="673,109 673,55 732,55 732,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    for bx_s, bl_s in [(599, "Box 1"), (669, "Box 2"), (732, "Box 3")]:
        o.append(outlet_sym(bx_s, 112, BLUE_RUN, True))
        o.append(txt(bx_s, 139, bl_s, fs=11, fw=750, halo=False))

    o.append(f'<rect x="494" y="156" width="276" height="170" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(506, 173, "4″ trim-band fit (equal scale)", fs=12.4, fw=800, anchor="start", halo=False))
    k = 12.2
    by0 = 184.0

    def BY(aff: float) -> float:
        return by0 + (15.5 - aff) * k

    o.append(f'<rect x="506" y="{BY(15.5):.1f}" width="140" height="{2.0*k:.1f}" fill="#eef3f0" stroke="{GREY}" stroke-dasharray="4 2"/>')
    o.append(txt(512, BY(14.2), "Frame bot. 13 1/2″", fs=10.6, fw=650, fill=MUTED, anchor="start", halo=False))
    o.append(f'<rect x="506" y="{BY(9.5):.1f}" width="140" height="{2.6*k:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(txt(512, BY(8.0), "Baseboard top 9 1/2″", fs=10.6, fw=700, fill=WOOD_LINE, anchor="start", halo=False))

    cx, cy = 576.0, BY(11.5)
    pw, ph = 4.5 * k, 2.75 * k
    o.append(f'<rect x="{cx-pw/2:.1f}" y="{cy-ph/2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="2.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2.1"/>')
    o.append(txt(654, BY(13.1), "5/8″ clear", fs=10.8, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(654, BY(11.5), "4″ band (~11 1/2″)", fs=10.8, fw=750, anchor="start", halo=False))
    o.append(txt(654, BY(9.9), "5/8″ clear", fs=10.8, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(506, 316, "Measure 2″ up from existing base top (no +t).", fs=10.5, fw=750, fill=RUST, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-08: BREAKER 12 — UNCHANGED DRAWING FROM R14 (only Note 5 updated from capped to live splice)
# ---------------------------------------------------------------------------
def svg_e08_breaker12_plan() -> str:
    W, H = 780, 316
    o = [svg_open(W, H, "Breaker 12 Dining Room and Hallway zoomed plan with doors and box-to-box attic hops at equal scale")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="430" height="296" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Breaker 12 box-to-box attic runs (North up, equal scale)", fs=12.6, fw=800, anchor="start", halo=False))

    s = 0.94
    ox, oy = 128.0 - 138 * s, 44.0 - 52 * s

    def X(xi: float) -> float:
        return ox + xi * s

    def Y(yi: float) -> float:
        return oy + yi * s

    def pts(p: list[tuple[float, float]]) -> str:
        return " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in p)

    o.append(f'<polygon points="{pts([(207, 54), (279, 54), (279, 88), (207, 88)])}" fill="#eef7f3" stroke="{GREY}" stroke-width="1.4"/>')
    o.append(f'<polygon points="{pts([(147, 58), (207, 58), (207, 88), (306, 88), (306, 142), (147, 142)])}" fill="#f9fbfa" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<polygon points="{pts([(147, 142), (293.7, 142), (293.7, 297.75), (147, 297.75)])}" fill="{PAPER}" stroke="{INK}" stroke-width="2.1"/>')

    for dx0, dy0, dw, dh in [
        (224, 85, 26, 6),
        (202, 139, 30, 6),
        (291, 206, 6, 38),
    ]:
        o.append(f'<rect x="{X(dx0):.1f}" y="{Y(dy0):.1f}" width="{dw*s:.1f}" height="{dh*s:.1f}" fill="{PAPER}"/>')
    for jx, jy1, jy2 in [(224, 84, 92), (250, 84, 92), (202, 138, 146), (232, 138, 146)]:
        o.append(f'<line x1="{X(jx):.1f}" y1="{Y(jy1):.1f}" x2="{X(jx):.1f}" y2="{Y(jy2):.1f}" stroke="{INK}" stroke-width="1.5"/>')

    o.append(f'<rect x="{X(190):.1f}" y="{Y(279):.1f}" width="{62*s:.1f}" height="{18.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.4"/>')
    o.append(f'<rect x="{X(144):.1f}" y="{Y(203):.1f}" width="7" height="24" fill="{RUST}"/>')
    o.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}"/>')

    o.append(f'<polyline points="{pts([(282, 147), (282, 162), (262, 162), (262, 149)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')
    o.append(f'<polyline points="{pts([(255, 149), (255, 186), (170, 186), (170, 290)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')
    o.append(f'<polyline points="{pts([(178, 293), (178, 260), (272, 260), (272, 290)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')
    o.append(f'<polyline points="{pts([(280, 137), (280, 122), (237, 122), (237, 135)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.3" marker-end="url(#arrBlue)"/>')

    o.append(jbox_sym(X(285), Y(142), 13))
    o.append(f'<line x1="{X(289):.1f}" y1="{Y(135):.1f}" x2="{X(302):.1f}" y2="{Y(112):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')

    for xi, yi, col in [
        (262, 145, PURPLE_RUN),
        (172, 295, PURPLE_RUN),
        (272, 295, PURPLE_RUN),
        (237, 139, BLUE_RUN),
    ]:
        o.append(outlet_sym(X(xi), Y(yi), col, True))

    o.append(txt(X(243), Y(71), "Bath (#13)", fs=10.5, fw=650, fill=MUTED, halo=False))
    o.append(txt(X(237), Y(98), "Bath door", fs=9.8, fw=650, fill=MUTED))
    o.append(txt(X(221), Y(292), "Built-in hutch", fs=10.5, fw=700, fill=WOOD_LINE, halo=False))
    o.append(txt(X(138), Y(211), "Dining Subpanel", fs=11, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(138), Y(225), "(no West outlets)", fs=10.5, fw=650, fill=RUST, anchor="end"))
    o.append(txt(X(304), Y(110), "Box JB-COMMON", fs=10.8, fw=800, fill=AMBER, anchor="start"))

    o.append(txt(X(258), Y(115), "Hall leg (19 ft)", fs=10.5, fw=750, fill=BLUE_RUN))
    o.append(txt(X(282), Y(175), "Hop 1", fs=9.8, fw=750, fill=PURPLE_RUN, anchor="middle"))
    o.append(txt(X(206), Y(180), "Hop 2 (31 ft)", fs=10.3, fw=750, fill=PURPLE_RUN))
    o.append(txt(X(225), Y(253), "Hop 3 (25 ft)", fs=10.5, fw=750, fill=PURPLE_RUN))

    o.append(txt(X(229), Y(131), "H1", fs=11.5, fw=800, fill=BLUE_RUN, anchor="end"))
    o.append(txt(X(262), Y(158), "O-1", fs=11.2, fw=800, fill=PURPLE_RUN, anchor="end"))
    o.append(txt(X(172), Y(312), "O-2", fs=11.5, fw=800, fill=PURPLE_RUN))
    o.append(txt(X(272), Y(312), "O-3", fs=11.5, fw=800, fill=PURPLE_RUN))

    o.append(f'<rect x="450" y="10" width="320" height="296" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(464, 29, "Breaker 12 & closed-plaster craft rules", fs=12.8, fw=800, anchor="start", halo=False))
    b12_notes = [
        ("1. Separate stud bays for O-1 and H1:", PURPLE_RUN, 750),
        ("   O-1 (Dining North pier) and H1 (Hall facing Bath)", INK, 600),
        ("   sit on opposite faces of the same partition —", INK, 600),
        ("   keep them at least one stud bay apart.", INK, 650),
        ("2. Dining Subpanel West wall stays outlet-free:", RUST, 750),
        ("   Place no receptacles on the Dining West subpanel", INK, 600),
        ("   wall; keep panel stud bay clear for risers.", INK, 600),
        ("3. Hutch piers set O-2 and O-3:", TEAL_DARK, 750),
        ("   Measure from the real edges of the built-in", INK, 600),
        ("   Dining South hutch so each horizontal plate", INK, 600),
        ("   centers inside its clear picture-frame bay.", INK, 600),
        ("4. Existing Hallway switch-height box (OPEN):", AMBER, 750),
        ("   Do not plaster over any existing box until its", INK, 600),
        ("   conductors test dead and are pulled back.", INK, 650),
        ("5. Trim-band datum & JB-COMMON live splice:", INK, 750),
        ("   Center 2″ above existing 9 1/2″ baseboard (no +t);", INK, 600),
        ("   splice 12A+12B on Wago 221-413 to Space 12 now.", TEAL_DARK, 700),
    ]
    ny = 51
    for ntxt, ncol, nfw in b12_notes:
        o.append(txt(464, ny, ntxt, fs=11.4, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 14.8

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-09: BATHROOM (#13) & LAUNDRY (#14) — EXACT UNCHANGED DRAWING FROM R14
# ---------------------------------------------------------------------------
def svg_e09_bath_and_laundry_measured() -> str:
    W, H = 780, 260
    s = 1.72
    fy = 208.0

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Measured Bathroom West wall, East wall T1 options, Bathroom ceiling/switch plan locator, and Laundry Closet elevation")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    bx0 = 50.0
    bw = 88.0 * s

    def BX(n_from_sw: float) -> float:
        return bx0 + n_from_sw * s

    o.append(txt(14, 16, "Bath West wall (Facing West)", fs=11.8, fw=800, anchor="start"))
    o.append(txt(bx0, 32, "S (Tape 0″)", fs=9.8, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(bx0 + bw, 32, "N (88″)", fs=9.8, fw=700, fill=MUTED, anchor="end"))
    o.append(f'<rect x="{bx0:.1f}" y="{Y(96):.1f}" width="{bw:.1f}" height="{96*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.0"/>')

    o.append(f'<rect x="{BX(0):.1f}" y="{Y(43):.1f}" width="{56*s:.1f}" height="{43*s:.1f}" fill="#f6efe0" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{BX(0):.1f}" y="{Y(9.5):.1f}" width="{56*s:.1f}" height="{9.5*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{BX(56):.1f}" y="{Y(21):.1f}" width="{32*s:.1f}" height="{21*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.4"/>')
    o.append(txt(BX(72), Y(8), "Tub", fs=11, fw=750, fill="#355861", halo=False))

    o.append(f'<rect x="{BX(20):.1f}" y="{Y(96):.1f}" width="{36*s:.1f}" height="{96*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3" stroke-dasharray="4 2"/>')
    o.append(txt(BX(38), Y(86), "36″ tub zone", fs=10.2, fw=750, fill=RUST))

    o.append(f'<rect x="{BX(6):.1f}" y="{Y(50):.1f}" width="{7*s:.1f}" height="{4*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.2"/>')
    o.append(outlet_sym(BX(9.5), Y(48), TEAL, True))

    o.append(f'<rect x="{BX(14.88):.1f}" y="{Y(73.62):.1f}" width="{15.75*s:.1f}" height="{23.62*s:.1f}" rx="12" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}" stroke-width="1.5"/>')
    o.append(txt(BX(22.75), Y(59), "B19", fs=10.5, fw=800, fill=TEAL_DARK, halo=False))

    for st_s, slb in [(7.5, "B20-R"), (38.0, "B20-L")]:
        o.append(f'<circle cx="{BX(st_s):.1f}" cy="{Y(65):.1f}" r="4.5" fill="{TEAL}" stroke="#fff" stroke-width="1.1"/>')
        o.append(txt(BX(st_s), Y(72.5), slb, fs=9.8, fw=800, fill=TEAL_DARK))

    o.append(txt(BX(1.5), Y(35), "V1 safe", fs=9.8, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(BX(24.5), Y(46.5), "×", fs=12.5, fw=800, fill=RUST, halo=False))
    o.append(txt(BX(54), Y(26), "× old 24 1/2″", fs=9.5, fw=750, fill=RUST, anchor="end"))

    for hv in (0, 9.5, 21, 43, 48, 65, 96):
        hy = Y(hv)
        o.append(f'<line x1="{bx0-5:.1f}" y1="{hy:.1f}" x2="{bx0:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        hs = "9 1/2″" if hv == 9.5 else f"{int(hv)}″"
        dy = -1 if hv == 48 else (7 if hv == 43 else 4)
        o.append(txt(bx0 - 7, hy + dy, hs, fs=9.6, fw=700, anchor="end", halo=False))

    ay = fy + 14
    o.append(f'<line x1="{bx0:.1f}" y1="{ay}" x2="{bx0+bw:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.4"/>')
    for sv, ss, dx_s, dy_s, tk_len in [
        (0, "0″", -2, 12, 4),
        (7.5, "7 1/2″", 1, 22, 11),
        (20, "20″", 3, 12, 4),
        (38, "38″", 0, 12, 4),
        (56, "56″", 0, 12, 4),
        (88, "88″", 0, 12, 4),
    ]:
        sx = BX(sv)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+tk_len}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(txt(sx + dx_s, ay + dy_s, ss, fs=9.5, fw=700, halo=False))
    o.append(txt(bx0 + bw / 2, ay + 33, "Inches North from SW casing (0″ AFF is tile)", fs=9.4, fw=650, fill=MUTED, halo=False))

    o.append(txt(230, 16, "Bath East T1 & Bath ceiling/switch locator", fs=11.8, fw=800, anchor="start"))
    o.append(f'<rect x="230" y="24" width="322" height="118" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(240, 38, "Facing East (N tub wall 0″ left): T1 at 73 7/16″ S (68″–78″ S)", fs=9.9, fw=750, fill=MUTED, anchor="start", halo=False))

    k2 = 7.2
    ty0 = 115.0

    def TY(aff: float) -> float:
        return ty0 - (aff - 8.0) * k2

    for ox_c, otitle, cx_p, cy_i, pw_i, ph_i in [
        (244, "Opt. A: 13″ horiz. (15/16″ clr)", 306, 13.0, 4.5, 2.75),
        (404, "Opt. B: 14″ vert. (1 1/16″ clr)", 466, 14.0, 2.75, 4.5),
    ]:
        o.append(txt(ox_c, 52, otitle, fs=9.8, fw=800, fill=TEAL_DARK, anchor="start", halo=False))
        o.append(f'<rect x="{ox_c+12}" y="{TY(10.6875):.1f}" width="96" height="{(10.6875-8.0)*k2:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
        o.append(f'<rect x="{cx_p - pw_i*k2/2:.1f}" y="{TY(cy_i + ph_i/2):.1f}" width="{pw_i*k2:.1f}" height="{ph_i*k2:.1f}" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(txt(240, 128, "10 11/16″ bead · 2 7/8″ build-up (1 5/8″ fur + 1/2″ bd + 3/4″ pine)", fs=9.7, fw=650, fill=INK, anchor="start", halo=False))
    o.append(txt(240, 139, "Rough-in leg already in wall; confirm box depth & Opt. A/B on site.", fs=9.5, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append(f'<rect x="230" y="146" width="322" height="108" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(240, 160, "Bath plan locator (North up, equal scale)", fs=10.6, fw=800, anchor="start", halo=False))
    ps = 0.90
    px0, py0 = 246.0, 167.0
    o.append(f'<rect x="{px0:.1f}" y="{py0:.1f}" width="{72.125*ps:.1f}" height="{88*ps:.1f}" fill="#f8fbf9" stroke="{INK}" stroke-width="1.7"/>')
    o.append(f'<rect x="{px0:.1f}" y="{py0:.1f}" width="{72.125*ps:.1f}" height="{30*ps:.1f}" fill="#dfeef2" stroke="#567881"/>')
    o.append(f'<rect x="{px0+17*ps:.1f}" y="{py0+86*ps:.1f}" width="{26*ps:.1f}" height="4" fill="{PAPER}"/>')
    o.append(outlet_sym(px0 + 2, py0 + 78 * ps, TEAL, False))
    o.append(outlet_sym(px0 + 70 * ps, py0 + 73.4 * ps, TEAL, False))
    o.append(outlet_sym(px0 + 55.8 * ps, py0 + 86 * ps, BLUE_RUN, True))
    o.append(f'<circle cx="{px0+12.5*ps:.1f}" cy="{py0+15*ps:.1f}" r="4" fill="{PAPER}" stroke="{TEAL_DARK}" stroke-width="1.7"/>')
    o.append(f'<circle cx="{px0+36.1*ps:.1f}" cy="{py0+45*ps:.1f}" r="4.5" fill="{AMBER_SOFT}" stroke="{BLUE_RUN}" stroke-width="1.7"/>')
    o.append(txt(328, 179, "• BFAN: 12 1/2″ E × 15″ S (from V1 LOAD)", fs=9.9, fw=650, anchor="start", halo=False))
    o.append(txt(328, 194, "• BLT: 36 1/16″ E × 45″ S (fixture not chosen)", fs=9.9, fw=650, anchor="start", halo=False))
    o.append(txt(328, 209, "• BSW: 16 5/16″ W of SE, 48″ AFF (2-gang)", fs=9.9, fw=750, fill=BLUE_RUN, anchor="start", halo=False))
    o.append(txt(328, 224, "• V1: 10″ N on West · T1: 73 7/16″ S on East", fs=9.9, fw=650, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(328, 239, "• Door on South wall (17″–43″ E of SW)", fs=9.7, fw=600, fill=MUTED, anchor="start", halo=False))

    lx0 = 596.0
    lw = 36.25 * s
    o.append(txt(568, 16, "Laundry East wall (Facing East)", fs=11.8, fw=800, anchor="start"))
    o.append(txt(lx0 - 2, 32, "0″ N", fs=9.6, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(lx0 + lw + 12, 32, "36 1/4″ S", fs=9.6, fw=700, fill=MUTED, anchor="end"))
    o.append(f'<rect x="{lx0:.1f}" y="{Y(96):.1f}" width="{lw:.1f}" height="{96*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.0"/>')
    o.append(f'<rect x="{lx0+4.6*s:.1f}" y="{Y(74.375):.1f}" width="{27*s:.1f}" height="{74.375*s:.1f}" fill="#e6e9ef" stroke="{METAL_LINE}" stroke-dasharray="4 2"/>')
    o.append(f'<rect x="{lx0+14*s:.1f}" y="{Y(21):.1f}" width="{8.25*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<line x1="{lx0+18.125*s:.1f}" y1="{Y(96):.1f}" x2="{lx0+18.125*s:.1f}" y2="{Y(18):.1f}" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(outlet_sym(lx0 + 18.125 * s, Y(18), TEAL, False))

    for lhv, lhs in [(0, "0″"), (18, "18″"), (96, "96″")]:
        lhy = Y(lhv)
        o.append(f'<line x1="{lx0-5:.1f}" y1="{lhy:.1f}" x2="{lx0:.1f}" y2="{lhy:.1f}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(txt(lx0 - 7, lhy + 4, lhs, fs=9.6, fw=700, anchor="end", halo=False))

    lx1 = lx0 + lw
    o.append(txt(lx1 + 8, Y(19), "18″ AFF (+t)", fs=10.4, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(lx1 + 8, Y(11), "(18 3/4″ subfl.)", fs=9.5, fw=650, fill=MUTED, anchor="start"))
    o.append(txt(lx1 + 8, Y(38), "LG WKG101HVA", fs=10.4, fw=750, anchor="start"))
    o.append(txt(lx1 + 8, Y(50), "27″ × 74 3/8″", fs=9.8, fw=600, fill=MUTED, anchor="start"))
    o.append(txt(lx1 + 8, Y(75), "To JB-LAUNDRY", fs=10.4, fw=750, fill=AMBER, anchor="start"))

    o.append(f'<line x1="{lx0:.1f}" y1="{ay}" x2="{lx1:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.4"/>')
    for lsv, lss, ldy, ltk in [(0, "0″", 12, 4), (18.125, "18 1/8″", 22, 11), (36.25, "36 1/4″", 12, 4)]:
        lsx = lx0 + lsv * s
        o.append(f'<line x1="{lsx:.1f}" y1="{ay-4}" x2="{lsx:.1f}" y2="{ay+ltk}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(txt(lsx, ay + ldy, lss, fs=9.5, fw=700, halo=False))
    o.append(txt((lx0 + lx1) / 2 + 22, ay + 34, "14″–22″ S field range (roughed in)", fs=9.5, fw=650, fill=MUTED, halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-10: ATTIC 1x2 GUARD STRIPS, HALLWAY OPTIONS A/B & ONE-PASS DIRECT NM-B HOME RUNS
#       (Top two panels unchanged from R14; bottom strip redrawn to Rev R15 one pass)
# ---------------------------------------------------------------------------
def svg_e10_attic_hall_and_one_pass() -> str:
    W, H = 780, 294
    o = [svg_open(W, H, "Attic 1x2 wood cable guard strips, Hallway Options A and B, and Rev R15 one-pass direct NM-B home runs and splices")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # Top-Left [10..376, y=10..138]: 1x2 Wood Guard Strips Cross-Section (exact from R14)
    o.append(f'<rect x="10" y="10" width="366" height="128" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Attic 1×2 wood guard strips (within 6 ft of hatch/walk)", fs=12.4, fw=800, anchor="start", halo=False))
    o.append(f'<rect x="24" y="36" width="338" height="8" fill="#d9c6a0" stroke="{WOOD_LINE}"/>')
    o.append(txt(193, 56, "Flat roof deck: screw into joists only (no roof screws)", fs=11.2, fw=750, fill=RUST, halo=False))

    for jx in (38, 124, 218, 308):
        o.append(f'<rect x="{jx}" y="88" width="18" height="30" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="58" y="80" width="16" height="8" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<rect x="88" y="80" width="16" height="8" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<circle cx="81" cy="84" r="4" fill="{TEAL}"/>')
    o.append(txt(90, 130, "1 cable: 1×2 flat (3/4″)", fs=11.2, fw=750, halo=False))

    o.append(f'<rect x="240" y="70" width="9" height="18" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<rect x="268" y="70" width="9" height="18" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<circle cx="258" cy="84" r="4" fill="{TEAL}"/>')
    o.append(f'<circle cx="258" cy="75" r="4" fill="{AMBER}"/>')
    o.append(txt(272, 130, "Crossings: on edge (1 1/2″)", fs=11.2, fw=750, halo=False))

    # Top-Right [386..770, y=10..138]: Hallway Lighting Options A & B (exact from R14)
    o.append(f'<rect x="386" y="10" width="384" height="128" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(398, 27, "Circuit 8 Hallway lights: both options drawn (OPEN)", fs=12.4, fw=800, anchor="start", halo=False))
    o.append(txt(398, 45, "Opt. A (rec.): 2 switches + 36 ft White 14/3 + neutral at both", fs=11.0, fw=750, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(f'<rect x="398" y="52" width="64" height="20" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}"/>')
    o.append(txt(430, 66, "Light box", fs=10.4, fw=750, halo=False))
    for sx, slb in [(524, "Sw 1"), (610, "Sw 2")]:
        o.append(f'<rect x="{sx-23}" y="52" width="46" height="20" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}"/>')
        o.append(txt(sx, 66, slb, fs=10.5, fw=750, halo=False))
    for sx, slb in [(684, "Lt 2"), (738, "Lt 1")]:
        o.append(f'<circle cx="{sx}" cy="62" r="7.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2"/>')
        o.append(txt(sx, 81, slb, fs=10.5, fw=700, halo=False))
    o.append(f'<line x1="462" y1="62" x2="501" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="547" y1="62" x2="587" y2="62" stroke="{RUST}" stroke-width="2.6"/>')
    o.append(f'<line x1="633" y1="62" x2="676" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="692" y1="62" x2="730" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')

    o.append(txt(398, 97, "Opt. B: 1 switch by Front Door 4 (White 14/2 only, ~48 ft)", fs=11.0, fw=700, anchor="start", halo=False))
    o.append(f'<rect x="398" y="103" width="64" height="20" rx="2" fill="#f3f6f5" stroke="{INK}"/>')
    o.append(txt(430, 117, "Light box", fs=10.4, fw=750, halo=False))
    o.append(f'<rect x="501" y="103" width="46" height="20" rx="2" fill="#f3f6f5" stroke="{INK}"/>')
    o.append(txt(524, 117, "Sw 1", fs=10.5, fw=750, halo=False))
    for sx, slb in [(626, "Lt 1"), (710, "Lt 2")]:
        o.append(f'<circle cx="{sx}" cy="113" r="7.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2"/>')
        o.append(txt(sx, 132, slb, fs=10.5, fw=700, halo=False))
    o.append(f'<line x1="462" y1="113" x2="501" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="547" y1="113" x2="618" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="634" y1="113" x2="702" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')

    # Bottom Full-Width Strip [10..770, y=146..286]: Rev R15 One-Pass Direct NM-B Home Runs & Room-Light Splices
    o.append(f'<rect x="10" y="146" width="760" height="140" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 164, "One-pass live splices & direct NM-B home runs (Conduits A & D and THHN transition retired)", fs=12.4, fw=800, anchor="start", halo=False))

    for cy_b, cnm, htxt in [
        (176, "JB-COMMON (32 5/8 / 42)", "2× 12/2 (#11, #12)"),
        (206, "JB-BATH (22 1/2 / 42)", "1× 12/2 (#13)"),
        (236, "JB-LAUNDRY (13 1/2 / 30 1/4)", "1× 12/2 (#14)"),
        (264, "Light Box (29 / 42 cu in)", "1× 14/2 (#8 + 4 rms)"),
    ]:
        col_b = TEAL if "Light" in cnm else AMBER
        bg_b = TEAL_SOFT if "Light" in cnm else AMBER_SOFT
        mk_b = "arrTeal" if "Light" in cnm else "arrAmb"
        o.append(f'<rect x="24" y="{cy_b}" width="196" height="20" rx="3" fill="{bg_b}" stroke="{col_b}" stroke-width="1.5"/>')
        o.append(txt(122, cy_b + 14, cnm, fs=10.4, fw=750, fill=INK, halo=False))
        o.append(f'<line x1="220" y1="{cy_b+10}" x2="354" y2="{cy_b+10}" stroke="{col_b}" stroke-width="2.2" marker-end="url(#{mk_b})"/>')
        o.append(txt(287, cy_b + 7, htxt, fs=9.8, fw=750, fill=col_b))

    # Top-Plate & Clamps Gate Box [358..556]
    o.append(f'<rect x="358" y="176" width="198" height="104" rx="4" fill="#fbf4e2" stroke="{WOOD_LINE}" stroke-width="1.6"/>')
    o.append(txt(457, 194, "North-half top plate & clamps", fs=11.4, fw=800, fill=WOOD_LINE, halo=False))
    o.append(txt(457, 211, "• 11–14: 2 fire-caulked holes", fs=10.5, fw=700, halo=False))
    o.append(txt(457, 226, "  (2 cables/hole, 2× 2-cable clamps)", fs=10.1, fw=650, fill=MUTED, halo=False))
    o.append(txt(457, 243, "• #8 Light: own 3/4″ hole + clamp", fs=10.4, fw=700, fill=TEAL_DARK, halo=False))
    o.append(txt(457, 260, "• 2B, 6, 7: N edge 1″ hole + clamp", fs=10.4, fw=700, fill=TEAL_DARK, halo=False))
    o.append(txt(457, 274, "• Center: 1 1/4″ EMT B (+C OPEN)", fs=10.1, fw=650, fill=INK, halo=False))

    o.append(f'<line x1="556" y1="228" x2="584" y2="228" stroke="{TEAL_DARK}" stroke-width="2.6" marker-end="url(#arrTeal)"/>')

    # Dining Subpanel Box [588..758]
    o.append(f'<rect x="588" y="176" width="170" height="104" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(673, 195, "Dining Subpanel", fs=12.0, fw=800, halo=False))
    o.append(txt(673, 212, "Land 1–8 & 11–14 now", fs=10.8, fw=750, fill=TEAL_DARK, halo=False))
    o.append(txt(673, 228, "South KO: 80 A feeder", fs=10.6, fw=750, fill=RUST, halo=False))
    o.append(txt(673, 244, "(3× #4 + #8 Cu, 1″ EMT)", fs=10.0, fw=650, fill=MUTED, halo=False))
    o.append(txt(673, 260, "Main-lug-only (80 A brk", fs=10.0, fw=650, halo=False))
    o.append(txt(673, 274, "downstairs; 15–20 spare)", fs=10.0, fw=650, halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# CSS & HTML ASSEMBLY (12 Portrait Letter Sheets = 12 Exact Pages)
# ---------------------------------------------------------------------------
CSS = """
:root {
  --ink: #162a28;
  --muted: #4a5f5d;
  --teal: #0f6a62;
  --teal-dark: #0a4c46;
  --line: #b5c8c4;
  --paper: #fffefa;
  --soft: #eef5f2;
  --amber: #945d14;
  --amber-soft: #fdf5e2;
  --rust: #a63620;
  --rust-soft: #fdece8;
  color-scheme: light;
}
*, *::before, *::after { box-sizing: border-box; }
@page {
  size: letter;
  margin: 0.28in 0.38in;
  background: var(--paper);
}
html, body {
  margin: 0;
  padding: 0;
  background: transparent;
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  font-size: 10.4pt;
  line-height: 1.24;
  color: var(--ink);
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
@media screen {
  html, body { background: #e5eae6; }
  main { max-width: 960px; margin: 0 auto; padding: 14px 14px 36px; }
  .editionbar {
    max-width: 960px;
    margin: 0 auto;
    padding: 10px 16px 0;
    display: flex;
    gap: 14px;
    flex-wrap: wrap;
    font-size: 10.5pt;
    font-weight: 650;
  }
  .sheet {
    background: var(--paper);
    border-top: 4px solid var(--teal);
    padding: 18px 22px 12px;
    margin-bottom: 20px;
    box-shadow: 0 3px 12px rgba(21, 47, 38, 0.08);
    border-radius: 2px;
  }
}
@media print {
  .editionbar { display: none !important; }
  .sheet {
    background: var(--paper);
    border-top: 3px solid var(--teal);
    padding: 4px 0 0;
    margin: 0;
    break-inside: avoid;
    page-break-inside: avoid;
  }
  .sheet + .sheet {
    break-before: page;
    page-break-before: always;
  }
}
.kicker {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 10px;
  font-size: 9.3pt;
  font-weight: 700;
  color: var(--muted);
}
.sheet-badge {
  background: var(--teal);
  color: #ffffff;
  padding: 1px 7px;
  border-radius: 3px;
  font-size: 9.3pt;
  font-weight: 750;
}
h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 15.8pt;
  font-weight: 600;
  line-height: 1.12;
  letter-spacing: -0.015em;
  margin: 3px 0 2px;
  color: var(--ink);
}
h2 {
  font-size: 10.4pt;
  font-weight: 750;
  line-height: 1.16;
  margin: 4px 0 2px;
  color: var(--teal-dark);
}
p { margin: 2px 0; }
.intro {
  font-size: 9.7pt;
  color: var(--muted);
  margin: 0 0 4px;
}
figure {
  margin: 3px 0 4px;
  background: #f4f7f5;
  border: 1px solid var(--line);
  border-radius: 5px;
  padding: 4px 5px;
}
figure svg {
  display: block;
  width: 100%;
  height: auto;
}
.ke-pair {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  align-items: start;
  margin-bottom: 4px;
}
.ke-pair figure {
  margin: 0;
  padding: 3px 5px;
}
.ke-pair figure svg {
  max-height: 2.24in;
  width: auto;
  max-width: 100%;
  margin: 0 auto;
}
.ke-label { font-size: 14.2px; font-weight: 700; }
.ke-small, .ke-tag { font-size: 13px; font-weight: 650; }
.ke-tiny { font-size: 12px; font-weight: 600; }
figcaption {
  font-size: 9.2pt;
  color: var(--muted);
  margin-top: 2px;
  line-height: 1.2;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0;
  font-size: 9.6pt;
  line-height: 1.16;
}
th, td {
  text-align: left;
  padding: 2px 4px;
  vertical-align: top;
  border-bottom: 1px solid var(--line);
}
.dir-table {
  table-layout: fixed;
  font-size: 9.0pt;
  line-height: 1.1;
}
.dir-table th, .dir-table td {
  padding: 1.3px 3.4px;
}
.compact-table {
  font-size: 9.2pt;
  line-height: 1.13;
}
.compact-table th, .compact-table td {
  padding: 1.5px 3.4px;
}
thead th {
  background: #e6efec;
  color: var(--ink);
  font-weight: 750;
  border-bottom: 1.5px solid var(--teal);
}
tbody tr:nth-child(even) { background: #f8fbf9; }
.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.nowrap { white-space: nowrap; }
.two {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 9px;
  align-items: start;
}
@media (max-width: 640px) {
  .two, .ke-pair { grid-template-columns: 1fr; }
  .sheet { padding: 14px 10px; }
}
.callout {
  padding: 3.5px 8px;
  margin: 3.5px 0;
  border-radius: 4px;
  border-left: 4px solid var(--teal);
  background: var(--soft);
  font-size: 9.5pt;
  line-height: 1.19;
}
.callout.hold {
  background: var(--rust-soft);
  border-left-color: var(--rust);
}
.callout.open {
  background: var(--amber-soft);
  border-left-color: var(--amber);
}
ul, ol {
  margin: 2px 0 2.5px;
  padding-left: 16px;
}
li { margin-bottom: 1.5px; }
a {
  color: var(--teal-dark);
  text-decoration: underline;
  text-underline-offset: 2px;
}
.wire-pill {
  display: inline-block;
  padding: 0 4.5px;
  border-radius: 7px;
  border: 1px solid #6b684d;
  font-weight: 700;
  font-size: 8.8pt;
  white-space: nowrap;
  color: #192624;
}
.pill-y { background: #f6d84a; }
.pill-w { background: #ffffff; border-color: #55706b; }
.pill-t { background: #e2eff2; border-color: #466a73; }
.pill-g { background: #ecefed; border-color: #7c8f8b; color: #425451; }
.st-pill {
  display: inline-block;
  padding: 0 4.5px;
  border-radius: 3px;
  font-weight: 750;
  font-size: 8.8pt;
  white-space: nowrap;
}
.st-s1 { background: #dff0ea; color: #0b534b; }
.st-s2 { background: #faeacc; color: #78490d; }
.st-hv { background: #e8eceb; color: #3c4f4c; }
.st-op { background: #fde6cf; color: #8c3b14; }
footer {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  border-top: 1px solid var(--line);
  margin-top: 4px;
  padding-top: 3px;
  font-size: 9.2pt;
  color: var(--muted);
}
"""


def sheet_wrap(code: str, idx: int, total: int, title: str, intro: str, body: str) -> str:
    return f"""<section class="sheet canvas-page" id="{esc(code)}">
  <div class="kicker">
    <span>1231 11th Ave · Unit 4 Electrical · Builder Plan</span>
    <span><span class="sheet-badge">{esc(code)}</span> &nbsp; Rev R15 · Issued 16 Dec 2026</span>
  </div>
  <h1>{esc(title)}</h1>
  <p class="intro">{intro}</p>
  {body}
  <footer>
    <span>Unit 4 Electrical · Builder Plan · Rev R15 (One Pass)</span>
    <span>Sheet {esc(code)} · Page {idx} of {total}</span>
  </footer>
</section>"""


def build_html(*, vendor_prefix: str, edition_nav: str = "") -> str:
    total = 12
    sheets: list[str] = []

    # ---------------- E-01: Whole-Unit Architectural Plan & Sheet Index ----------------
    b1 = f"""
    <figure>
      {svg_e01_unit_plan()}
      <figcaption>Architectural floor plan from above (North up, equal horizontal and vertical scale). Every active branch circuit (1 to 8 and 11 to 14, plus all four non-kitchen room-light feeds joining Circuit 8 in the Kitchen Light Box) is pulled, spliced, and landed in NM-B cable in one pass before walls close.</figcaption>
    </figure>
    <div class="two">
      <div class="callout hold">
        <strong>One-pass wall closure, south-side feeder &amp; floor datum (+t):</strong>
        <ul>
          <li><strong>South-side 80 A feeder &amp; Dining collar:</strong> 80 A feeder (3× #4 + 1× #8 Cu in 1″ EMT, insulating bushing) enters the <strong>south-side knockout</strong> via a centered 1 3/8″ bore in the 13″ N stud (no north feeder/conduit; no rear entry). All walls close after open-wall tape measurements and photos except the <strong>Dining-side subpanel stud-bay collar</strong> until the licensed electrician lands the feeder and sets 1 or 2 top spares.</li>
          <li><strong>Door 4 hatch (Hold) &amp; floor datum:</strong> Mark out 24″ × 36″ hatch only (no joist cut yet). Add finish build-up <strong>+t (~3/4″)</strong> off bare subfloor in Kitchen and Laundry; Bathroom reads off laid tile and closed-plaster trim bands read 2″ above existing 9 1/2″ baseboard.</li>
        </ul>
      </div>
      <div>
        <table>
          <thead><tr><th>Sheet</th><th>Scope in this Rev R15 Builder set</th><th>Circuits</th></tr></thead>
          <tbody>
            <tr><td><strong>E-02, E-03</strong></td><td>Dining Subpanel knockouts, back view, 1–2 spares &amp; 1–20 directory</td><td>1 to 20</td></tr>
            <tr><td><strong>E-04, E-05</strong></td><td>Kitchen East fridge wall (42″ AFF) &amp; South 33″ sink run</td><td>1, 2A, 3, 4, 5</td></tr>
            <tr><td><strong>E-06</strong></td><td>Kitchen West stone-ledge wall, W2-N &amp; draft 5-can + P1 lights</td><td>2B, 6, 7, 8</td></tr>
            <tr><td><strong>E-07, E-08</strong></td><td>Room daisy chains &amp; 4″ horizontal trim band (one pass)</td><td>11, 12</td></tr>
            <tr><td><strong>E-09, E-10</strong></td><td>Bath, Laundry, 5 (or 6) metal attic boxes, room lights &amp; roles</td><td>13, 14, 8</td></tr>
            <tr><td><strong>E-11, E-12</strong></td><td>Open owner choices, OEM manuals, one-pass takeoff &amp; checks</td><td>All</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-01", 1, total,
        "E-01 · Whole-unit electrical floor plan, one-pass scope and sheet index",
        "Twelve-sheet Rev R15 Builder reference: Stage 1/Stage 2 split, Conduits A and D, and THHN transition splices are retired; spaces 1 to 8 and 11 to 14 wire and land in one pass.",
        b1,
    ))

    # ---------------- E-02: Dining Subpanel Front, Back & Above-Panel Row (Reused from kitchen-electrical) ----------------
    rows_e02 = [
        ("Lower north side", "Circuits 1 & 3 (Kitchen East)", "Right from Dining, left from Kitchen: two listed NM connectors & separate stud holes (34″ & 24″ AFF)", "2 NM"),
        ("Lower south side", "Circuits 2A, 4, 5 (30″ row)", "Left from Dining, right from Kitchen: three listed NM connectors spaced 2″+ vertically; 1/16″ nail plates", "3 NM"),
        ("South side (2 5/8″ down)", "80 A main feeder (1″ EMT)", "3× #4 + 1× #8 Cu through centered 1 3/8″ bore in 13″ N south stud, plastic insulating bushing (never north)", "1 EMT"),
        ("Top, north edge (1″ from N)", "Range bundle: 2B, 6, 7", "3-cable listed snap-on connector into one fire-caulked 1″ top-plate hole (unbroken across attic)", "1 NM"),
        ("Top, north half (1″–4″ N)", "Circuits 11, 12, 13, 14", "Four Yellow 12/2 home runs in two listed 2-cable NM clamps & two fire-caulked top-plate holes (2/hole)", "2 NM"),
        ("Top, north-inner (~2 1/2″ N)", "Circuit 8 unit lights", "White 14/2 in listed connector via 3/4″ hole straight to Kitchen Light Box (4-11/16″ metal, 42 cu in)", "1 NM"),
        ("Top, center (7 1/8″)", "Conduit B (1 1/4″ EMT)", "Primary empty spare to JB-CONDUIT-B (6×6×4″ metal, 144 cu in, pull string) for future 240 V range", "1 EMT"),
        ("Top, south-ctr (2 5/8″ S)", "Conduit C (1 1/4″ EMT, OPEN)", "Second empty spare to JB-CONDUIT-C (6×6×4″ metal, 144 cu in); seal KO if only 1 spare run (A & D retired)", "0 or 1"),
        ("Top S (1″) & Bottom KOs", "9 & 10 HVAC · Bottom cables", "Top south reserved for HVAC contractor (filler plates now); existing bottom cables stay in listed clamps", "HVAC / as run"),
    ]
    tr_e02 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(w)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(d)}</td><td class='nowrap'>{esc(n)}</td></tr>"
        for w, c, d, n in rows_e02
    )
    b2 = f"""
    <div class="ke-pair">
      <figure>
        {svg_ke_panel_romex_front()}
        <figcaption>Front from Dining (South left, North right).</figcaption>
      </figure>
      <figure>
        {svg_ke_panel_back()}
        <figcaption>Back from Kitchen (North left, South right).</figcaption>
      </figure>
    </div>
    <div class="ke-pair">
      <figure>
        {svg_ke_attic_row()}
        <figcaption>Above-panel backer board &amp; top plate (from Dining).</figcaption>
      </figure>
      <div class="callout" style="margin: 0">
        <strong>Main-lug Eaton BRP20L125G (14 5/16″ × 21 1/8″ × 3 13/16″, cover BRPX2A20L1F, 65″ AFF center):</strong>
        <ul>
          <li><strong>Working space:</strong> 30″ W × 36″ D × 78″ H clear (CEC 110.26(A)); top handle ~72 1/2″ AFF (under 79″ limit, CEC 240.24(A)).</li>
          <li><strong>Protection:</strong> No local main breaker; protected by accessible 80 A feeder breaker downstairs.</li>
          <li><strong>Framing &amp; trim:</strong> Bore 1 3/4″ top-plate holes for 1 1/4″ EMT w/ steel strap + fire caulk; cables on recessed blocking sit 1 1/4″+ behind stud faces (never on a stud face); keep OML43 moulding clear of cover (90°+ swing, uncaulked).</li>
        </ul>
      </div>
    </div>
    <table class="compact-table">
      <thead>
        <tr><th>Panel face &amp; offset</th><th>Assigned run</th><th>Connector, non-structural doorframe stud / plate bore &amp; destination</th><th>Qty</th></tr>
      </thead>
      <tbody>{tr_e02}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-02", 2, total,
        "E-02 · Dining Subpanel knockouts, back view and above-panel boxes",
        "Unified one-pass panel views (shared with Kitchen Electrical Part 1): south-side 80 A feeder, side/top NM-B exits, 1 or 2 top 1 1/4″ EMT spares (B, and C if run), and Conduits A & D retired.",
        b2,
    ))

    # ---------------- E-03: Complete 1-20 Breaker Directory (Fits 1 Page Exact!) ----------------
    rows_e03 = [
        ("1", "Counter #1", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Lower N side", status_pill("s1", "One pass"), "Kitchen east counter: E1 (10″ N) then E2 (45″ N) at 42″ AFF, horiz. GFCI on LINE"),
        ("2", "Counter #2", "20 A AFCI (BRN120AFCS)", wire_pill("y", "12/2 ×2 Yel."), "2A S / 2B top", status_pill("s1", "One pass"), "Splits in panel (Wago 221-413): 2A south S1, S2 (42″) & 2B west W1, north W2-N (39 1/2″)"),
        ("3", "Refrigerator", "20 A Dual-Func. (BRN120A1CS)", wire_pill("y", "Yellow 12/2"), "Lower N side", status_pill("s1", "One pass"), "Haier QJS15HYRFS: flush 1-gang plastic box at 12″ AFF near north edge (78″ N)"),
        ("4", "Dishwasher", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Lower S (30″)", status_pill("op", "OPEN"), "24″ dishwasher (51″–75″ W, model OPEN): left under-sink 20 A GFCI at 79″ W, LINE only"),
        ("5", "Disposal out.", "15 A AFCI (BRN115AFCS)", wire_pill("w", "White 14/2"), "Lower S (30″)", status_pill("s1", "One pass"), "Unswitched right under-sink 15 A GFCI on LINE for tenant future disposal (none installed)"),
        ("6", "Gas range", "15 A AFCI or GFCI brk (OPEN)", wire_pill("w", "White 14/2"), "Top N bundle", status_pill("op", "OPEN"), "Viking VGCC5304BSS: 4 ft cord plugs in right base (50″–64″ N; AFCI+GFCI rec. or GFCI brk)"),
        ("7", "Range hood", "15 A AFCI + handle lock", wire_pill("w", "White 14/2"), "Top N bundle", status_pill("s1", "One pass"), "Zephyr Savona ZSA-E30AS: hardwired in existing hood box at 83″–86″ AFF + BRLWCS lock"),
        ("8", "Unit lights", "15 A AFCI (BRN115AFCS)", wire_pill("w", "White 14/2"), "Top N (2 1/2″)", status_pill("s1", "One pass"), "Kitchen Light Box: SW-ENTRY (draft 5× 4″ cans + P1) + Dining, Living, Bed, Hall spliced live now"),
        ("9", "Attic furnace", "Per nameplate (HVAC)", wire_pill("g", "HVAC scope"), "Top S (1″)", status_pill("hv", "HVAC"), "Carrier/Bryant attic furnace & service disconnect by HVAC contractor (filler plate until hookup)"),
        ("10", "Attic outlet", "OPEN: HVAC or crew", wire_pill("g", "OPEN owner"), "Top S (1″)", status_pill("op", "OPEN"), "120 V GFCI service outlet within 25 ft of furnace; attic utility light by contractors"),
        ("11", "Rooms A", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Top N (2 holes)", status_pill("s1", "One pass"), "Living (LN-1, LS-W, LS-E) + Bedroom (B3, B1, B2) horiz., spliced in JB-COMMON to Space 11 now"),
        ("12", "Rooms B", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Top N (2 holes)", status_pill("s1", "One pass"), "Dining (O-1, O-2, O-3; no West panel-wall outlets) + Hall H1, spliced in JB-COMMON to Space 12 now"),
        ("13", "Bathroom", "20 A thermal-mag (BR120)", wire_pill("y", "Yellow 12/2"), "Top N (2 holes)", status_pill("s1", "One pass"), "Bathroom devices only (V1, T1 wall GFCIs, BSW, sconces, BLT, BFAN), JB-BATH to Space 13 now"),
        ("14", "Laundry", "20 A Dual-Func. (BRN120A1CS)", wire_pill("y", "Yellow 12/2"), "Top N (2 holes)", status_pill("s1", "One pass"), "LG WKG101HVA WashTower 20 A duplex at 18″ AFF back wall, JB-LAUNDRY (or unbroken) to Space 14"),
        ("15, 17", "Spare pair L", "Open 2-pole pair (left)", wire_pill("g", "Conduit B / C"), "Top EMT", status_pill("hv", "Spare"), "Left-bank 240 V pair (future 240 V range via 1 1/4″ Conduit B after 80 A feeder load check)"),
        ("16, 18", "Spare pair R", "Open 2-pole pair (right)", wire_pill("g", "Conduit B / C"), "Top EMT", status_pill("hv", "Spare"), "Right-bank 240 V pair grouped at bottom of bus (filler plates installed)"),
        ("19, 20", "Spares bot.", "Two open single spaces", wire_pill("g", "Conduit B / C"), "Top EMT", status_pill("hv", "Spare"), "Bottom spaces (6 open spares 15–20; smoke/CO alarms & closet low-voltage take 0 spaces)"),
    ]
    tr_e03 = "".join(
        f"<tr><td class='nowrap'><strong>{sp}</strong></td><td>{esc(nm)}</td>"
        f"<td>{esc(brk)}</td><td>{cab}</td><td class='nowrap'>{esc(ex)}</td><td>{st}</td><td>{esc(sv)}</td></tr>"
        for sp, nm, brk, cab, ex, st, sv in rows_e03
    )
    b3 = f"""
    <table class="dir-table">
      <colgroup>
        <col style="width: 5.8%">
        <col style="width: 10.6%">
        <col style="width: 18.6%">
        <col style="width: 12.6%">
        <col style="width: 11.4%">
        <col style="width: 8.6%">
        <col style="width: 32.4%">
      </colgroup>
      <thead>
        <tr><th>Sp.</th><th>Circuit</th><th>Eaton Type BR breaker</th><th>Wire</th><th>Panel exit</th><th>Pass</th><th>Devices served &amp; protection notes</th></tr>
      </thead>
      <tbody>{tr_e03}</tbody>
    </table>
    <figure>
      {svg_e03_split_strip()}
    </figure>
    """
    sheets.append(sheet_wrap(
        "E-03", 3, total,
        "E-03 · Complete 1 to 20 Dining Subpanel breaker directory",
        "Gap-free 1 to 20 single-pass schedule: 1 to 8 kitchen & unit lights, 9 and 10 HVAC contractor, 11 to 14 rooms landed directly in Yellow 12/2 now, and 15 to 20 open spares.",
        b3,
    ))

    # ---------------- E-04: Kitchen East Fridge Wall ----------------
    rows_e04 = [
        ("E1", "1 · Counter #1", "10″ N of SE (4″–12″ N clear of panel)", "42″ AFF (42 3/4″ subfloor)", "Horiz. 1-gang plastic (22 cu in)", "20 A GFCI (GFTR2) on LINE; clears 13″ panel bay, covers SE corner + 14″ South"),
        ("E2", "1 · Counter #1", "45″ N of SE (30″–52″ N range)", "42″ AFF (42 3/4″ subfloor)", "Horiz. 1-gang plastic (22 cu in)", "20 A GFCI on LINE; level 42″ leg from E1, within 24″ of 56″ N fridge edge"),
        ("REF", "3 · Refrigerator", "78″ N of SE (68″–79″ N range)", "12″ AFF (12 3/4″ subfloor)", "Flush 1-gang plastic (not recessed)", "Plain 20 A tamper-resistant outlet; Dual-Function breaker BRN120A1CS"),
    ]
    tr_e04 = "".join(
        f"<tr><td><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e04
    )
    b4 = f"""
    <figure>
      {svg_e04_kitchen_east_full()}
      <figcaption>Kitchen East wall from inside the kitchen, facing east (equal X and Y scale). East and South counter receptacles sit at 42″ AFF (6″ above the 36″ counter, 2″ above the 40″ stone upstand; CEC 210.52(C) max 20″ above counter). Add flat 2×4 ceiling crown blocking across 13″–27 1/2″ N before ceiling drywall.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Box</th><th>Circuit</th><th>Start station &amp; field range</th><th>Center height (+t)</th><th>Box type</th><th>Device &amp; wiring notes</th></tr>
      </thead>
      <tbody>{tr_e04}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-04", 4, total,
        "E-04 · Kitchen East fridge wall (Circuits 1 & 3, 42″ counter height)",
        "Circuits 1 and 3 leave the lower north side of the Dining Subpanel in separate listed connectors, keeping 13″–27 1/2″ N × 53″–77″ AFF screw-free.",
        b4,
    ))

    # ---------------- E-05: Kitchen South Sink Wall ----------------
    rows_e05 = [
        ("S1", "2A · Counter #2", "30″ W of SE (27″–38″ W range)", "42″ AFF (42 3/4″ subfloor)", "Horiz. 1-gang plastic on blocking", "20 A GFCI on LINE; verify ~20″ W pipe first & keep E1+S1 under 48″ around SE"),
        ("S2", "2A · Counter #2", "55″ W of SE (48″–58″ W range)", "42″ AFF (42 3/4″ subfloor)", "Horiz. 1-gang plastic on blocking", "20 A GFCI on LINE; covers counter to 75″ W sink base (end filler under 12″)"),
        ("DW / GD", "4 & 5 · Sink base", "79″ W aim (78 1/2″–80″ W window)", "15″ AFF (15 3/4″ subfloor; 14″–20″)", "Deep 2-gang plastic (32+ cu in)", "Left: 20 A GFCI (#4 DW); Right: unswitched 15 A GFCI (#5 future disp.); separate N"),
    ]
    tr_e05 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e05
    )
    b5 = f"""
    <figure>
      {svg_e05_kitchen_south_full()}
      <figcaption>Kitchen South sink wall facing south (equal X and Y scale). Lower south-side panel exits 2A, 4, and 5 share the 30″ AFF route around the SE corner. Set the under-sink 2-gang from the 33″ sink base (75″–108″ W, sink center 91 1/2″ W) at 78 1/2″–80″ W so its cover plate clears the 75″ cabinet side; join bare grounds only.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Box</th><th>Circuit</th><th>Start station &amp; field range</th><th>Center height (+t)</th><th>Box type</th><th>Device &amp; wiring notes</th></tr>
      </thead>
      <tbody>{tr_e05}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-05", 5, total,
        "E-05 · Kitchen South sink wall & SE corner 30″ row (2A, 4 & 5)",
        "Updated for 42″ AFF counter outlets, the 33″ sink base layout (sink center 91 1/2″ W, 2-gang at 78 1/2″–80″ W), and active unswitched Circuit 5 future-disposal GFCI.",
        b5,
    ))

    # ---------------- E-06: Kitchen West Range Wall, W2-N & Draft 5-Can + P1 Lights ----------------
    rows_e06 = [
        ("W1", "2B · Counter #2", "9″ N of S step (4″–14″ N)", "39 1/2″ AFF (40 1/4″ subfl.)", "1-gang adjustable box / tile ring", "20 A horiz. GFCI on LINE flush in 9″ stone riser; 2×6 blocking starts at 41″ here"),
        ("W2-N", "2B · North return", "5 3/4″ E of bare W studs (5 1/2″–6 1/2″)", "39 1/2″ AFF (40 1/4″ subfl.)", "Horiz. 1-gang plastic on 2× block", "Flush in North 1/2″ drywall (never on corner post); tape reach under 23 1/2″ pre-close"),
        ("RG-1", "6 · Gas range", "56″ N of S step (50″–64″ N)", "12″–20″ AFF (+3/4″ subfl.)", "1-gang plastic on right base back", "Viking VGCC5304BSS 4 ft cord plugs in right base (prot. OPEN: AFCI+GFCI rec. or GFCI brk)"),
        ("Fut. 240 V", "Conduit B path", "42″ N (clear of 0″–18″ gas bay)", "6″–18″ AFF (+3/4″ subfl.)", "Empty 1″ EMT to 4-11/16″ metal box", "Pull string + blank cover; future stranded THHN via JB-CONDUIT-B (no wire now)"),
        ("HD-1", "7 · Range hood", "33″ ± 2 1/4″ N of S step", "83″–86″ AFF (+3/4″ subfl.)", "Existing flush 1-gang set 1″ proud", "Zephyr Savona ZSA-E30AS hardwired inside chimney + BRLWCS breaker lock"),
        ("SW-ENTRY", "8 · Lights (now)", "6″ W of NE corner, North wall", "48″ AFF (48 3/4″ subfl.)", "Deep 2-gang plastic (22 / 34 cu in)", "Install box + 3× 14/2 cables before North wall closes; two plain dimmers (model OPEN)"),
        ("R1–R5 & P1", "8 · Lights (draft)", "R1–R5 cans; P1 at 91 1/2″ W × 13″ N", "Ceiling / 68″ shade (after cabs)", "5× 4″ IC JA8 cans + braced metal P1", "Draft spots — drill ceiling holes AFTER cabinets install (R2: 4″ metal splice box if 3-cable)"),
    ]
    tr_e06 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e06
    )
    b6 = f"""
    <figure>
      {svg_e06_kitchen_west_lights()}
      <figcaption>Left &amp; Center: West range wall (1/2″ drywall meeting 1/2″ HardieBacker 500 behind range, 2×6 stone-ledge blocking 40 1/4″–45 3/4″ AFF with cleats at 43 3/4″, cables 1 1/4″+ behind stud faces) and W2-N moved onto North drywall. Right: Circuit 8 draft 5-downlight (R1: 85 1/2 W, 93 N; R2: 30 W, 93 N; R3: 30 W, 36 N; R4: 85 1/2 W, 36 N [22″+ off P1]; R5: 130 W, 36 N) + P1 (91 1/2 W, 13 N) plan.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Box</th><th>Circuit</th><th>Station &amp; field window</th><th>Center height (+t)</th><th>Box specification</th><th>Appliance / fixture &amp; protection notes</th></tr>
      </thead>
      <tbody>{tr_e06}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-06", 6, total,
        "E-06 · Kitchen West stone-ledge wall, North W2-N & draft lights (2B, 6, 7 & 8)",
        "Unbroken north-edge attic bundle (2B, 6, 7) with 39 1/2″ AFF W1 & W2-N; Circuit 8 roughs in SW-ENTRY now and sets ceiling holes after cabinets are installed.",
        b6,
    ))

    # ---------------- E-07: Breaker 11 (Living & Bedroom — One Pass) ----------------
    rows_e07 = [
        ("B3", "11A · Hop 1 (24 ft)", "Bedroom South wall", "Existing baseboard spot (tape)", "Existing spot, horiz.", "Replace old box w/ 20+ cu in old-work plastic once old wire dead"),
        ("B1", "11A · Hop 2 (31 ft)", "Bedroom North headboard", "Start 14 1/16″ E of closet (10″–28″ E)", "4″ band (~11 1/2″ off floor)", "West bedside; center 2″ above existing 9 1/2″ base (5/8″ clear)"),
        ("B2", "11A · Hop 3 (24 ft)", "Bedroom North headboard", "Start 14 1/16″ W of NE (10″–28″ W)", "4″ band (~11 1/2″ off floor)", "East bedside; mirrors B1 across 122 1/8″ headboard wall"),
        ("LN-1", "11B · Hop 1 (27 ft)", "Living North wall", "Start ~70″ E of hall door (58″–84″ E)", "4″ band (~11 1/2″ off floor)", "Offset at least 1 stud bay from B3; clear of 33″ pocket cavity"),
        ("LS-W", "11B · Hop 2 (39 ft)", "Living South (170″ taped)", "West pier ctr (24″–76″ E of SW)", "4″ band (~11 1/2″ off floor)", "West of fireplace; attic drill-down w/ fire caulk or local patch"),
        ("LS-E", "11B · Hop 3 (28 ft)", "Living South (170″ taped)", "East pier ctr (12″–48″ E of firepl.)", "4″ band (~11 1/2″ off floor)", "East of fireplace; end of Living leg (East bay stays clear)"),
    ]
    tr_e07 = "".join(
        f"<tr><td><strong>{esc(i)}</strong></td><td class='nowrap'>{esc(hp)}</td><td class='nowrap'>{esc(w)}</td><td>{esc(st)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(n)}</td></tr>"
        for i, hp, w, st, h, n in rows_e07
    )
    b7 = f"""
    <figure>
      {svg_e07_breaker11_plan_and_band()}
      <figcaption>Breaker 11 (20 A AFCI BRN120AFCS, Yellow 12/2 Cu NM-B, one pass): Bedroom leg 11A (79 ft) and Living leg 11B (94 ft) splice live now on Wago 221-413 inside JB-COMMON to the Space 11 Yellow 12/2 home run straight into the Dining Subpanel.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>ID</th><th>Leg &amp; hop</th><th>Room &amp; wall</th><th>Start station &amp; field window</th><th>Height (existing floor)</th><th>Box, trim clearance &amp; fishing notes</th></tr>
      </thead>
      <tbody>{tr_e07}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-07", 7, total,
        "E-07 · Breaker 11 (one pass): Living Room & Bedroom daisy chains",
        "Six horizontal 20 A tamper-resistant outlets on two box-to-box attic legs from JB-COMMON, spliced through to Space 11 in the same pass.",
        b7,
    ))

    # ---------------- E-08: Breaker 12 (Dining & Hallway H1 — One Pass) ----------------
    rows_e08 = [
        ("O-1", "12A · Hop 1 (18 ft)", "Dining North wall", "Start ~73 3/8″ E of NW (62″–86″ E pier)", "4″ band (~11 1/2″ off floor)", "East of Hall-Dining doorway; keep at least 1 stud bay offset from H1"),
        ("O-2", "12A · Hop 2 (31 ft)", "Dining South wall", "West pier ctr (12″–34″ E of SW corner)", "4″ band (~11 1/2″ off floor)", "West of built-in hutch; tape real hutch edge before cutting"),
        ("O-3", "12A · Hop 3 (25 ft)", "Dining South wall", "East pier ctr (12″–30″ E of hutch)", "4″ band (~11 1/2″ off floor)", "East of built-in hutch; clear of 33″ pocket-door cavity"),
        ("H1", "12B · Hall leg (19 ft)", "Hallway facing Bath", "Across from Bath door (~78″–96″ E of Kit.)", "4″ band above existing base", "Hallway wall opposite Bath door; original 9 1/2″ baseboard kept"),
    ]
    tr_e08 = "".join(
        f"<tr><td><strong>{esc(i)}</strong></td><td class='nowrap'>{esc(hp)}</td><td class='nowrap'>{esc(w)}</td><td>{esc(st)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(n)}</td></tr>"
        for i, hp, w, st, h, n in rows_e08
    )
    b8 = f"""
    <figure>
      {svg_e08_breaker12_plan()}
      <figcaption>Breaker 12 (20 A AFCI BRN120AFCS, Yellow 12/2 Cu NM-B, one pass): Dining leg 12A (O-1 to O-2 to O-3, ~74 ft) and Hallway leg 12B (H1, ~19 ft) splice live now on Wago 221-413 inside JB-COMMON to the Space 12 Yellow 12/2 home run straight into the Dining Subpanel.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>ID</th><th>Leg &amp; hop</th><th>Room &amp; wall</th><th>Start station &amp; field window</th><th>Height (existing floor)</th><th>Placement &amp; partition notes</th></tr>
      </thead>
      <tbody>{tr_e08}</tbody>
    </table>
    <div class="callout">
      <strong>Closed lath-and-plaster fishing &amp; unused old openings:</strong>
      <p>Locate the room endpoint and matching attic bay first; use either attic drill-down (fire-caulking every top-plate hole) or a controlled local plaster opening with patch (chosen per location). Mark unused old openings <strong>patch over</strong> once verified dead.</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-08", 8, total,
        "E-08 · Breaker 12 (one pass): Dining Room & Hallway H1 daisy chains",
        "Four horizontal 20 A tamper-resistant outlets on two legs from JB-COMMON (three in Dining with West subpanel wall kept clear, plus Hallway H1), landed on Space 12 now.",
        b8,
    ))

    # ---------------- E-09: Bathroom (#13) & Laundry (#14) — One Pass ----------------
    rows_e09 = [
        ("V1", "13 · Branch 1 (18 ft)", "Bath West wall", "10″ N target (6″–13″ N safe zone)", "48″ AFF", "1-gang plastic (22 cu in)", "20 A slim GFCI (GFTR2); feeds BFAN on LOAD (clears 20″–56″ tub zone & B19)"),
        ("BFAN", "13 · From V1 LOAD (14 ft)", "Bath NW ceiling", "12 1/2″ E of W, 15″ S of N", "121 1/2″", "Integral fan j-box", "Panasonic WhisperSense FV-0511VQC1 (motion + humidity)"),
        ("T1", "13 · Branch 2 (22 ft)", "Bath East wall", "73 7/16″ S of tub (68″–78″ S)", "13″ A / 14″ B", "1-gang plastic (2 7/8″ build)", "20 A slim GFCI on LINE (bidet; leg roughed in); Opt. A horiz. / B vert. OPEN"),
        ("BSW", "13 · Branch 3 (16 ft)", "South East pier", "16 5/16″ W of SE (12″–20″ W)", "48″ AFF", "Deep 2-gang plastic (32 cu in)", "Gang 1: Lutron MS-VPS2H (white lead to neutral); Gang 2: B20 switch"),
        ("BLT", "13 · From BSW G1 (16 ft)", "Bath ceiling", "36 1/16″ E of W, 45″ S of N", "121 1/2″", "Southwire MSBFAN (24 cu in)", "Main ceiling fixture (model not chosen yet), switched by MS-VPS2H"),
        ("B20-R / L", "13 · From BSW G2 (26 ft)", "Bath West wall", "7 1/2″ N (R) & 38″ N (L)", "65″ AFF", "Two 4″ round plastic (1 1/2″+ deep)", "AllModern Evelien sconces (R/L facing mirror, 18+ cu in), 4× GE T10 LEDs"),
        ("LAUN", "14 · To Space 14 now", "Laundry East back", "18 1/8″ S ctr (14″–22″ S)", "18″ AFF (+3/4″)", "Roughed-in 1-gang (stays)", "Plain 20 A TR duplex for LG WKG101HVA; JB-LAUNDRY (or unbroken) to BRN120A1CS"),
    ]
    tr_e09 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(d)}</strong></td><td>{esc(c)}</td><td>{esc(w)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for d, c, w, s, h, bx, n in rows_e09
    )
    b9 = f"""
    <figure>
      {svg_e09_bath_and_laundry_measured()}
      <figcaption>Measured interior elevations and Bathroom locator at equal X and Y scale. Circuit 13 (20 A BR120, AFCI-exempt bathroom branch per CEC 210.12(B), ~112 ft in-room Yellow 12/2) splices live in JB-BATH on Wago 221-415 to the Space 13 home run (measure run); Circuit 14 (18″ AFF WashTower only) splices in JB-LAUNDRY or runs unbroken to Space 14 now.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>ID</th><th>Run &amp; length</th><th>Location</th><th>Station &amp; window</th><th>Height</th><th>Box</th><th>Device, manual &amp; wiring notes</th></tr>
      </thead>
      <tbody>{tr_e09}</tbody>
    </table>
    <div class="callout hold">
      <strong>Mandatory West-wall check before drywall — V1 tub zone (CEC 406.9(C)):</strong> The prohibited 36″ bathtub zone (20″–56″ N) extends down to 0″ AFF floor, and mirror cabinet B19 spans 14 7/8″–30 5/8″ N (50″ AFF bottom) above the 43″ wainscot cap. Confirm shifting V1 from the old 24 1/2″ N mark into the green safe zone at <strong>6″–13″ N (10″ N target) × 48″ AFF</strong> (at least 2 3/4″ clear above the 43″ wainscot cap).
    </div>
    """
    sheets.append(sheet_wrap(
        "E-09", 9, total,
        "E-09 · Breakers 13 & 14 (one pass): Bathroom and Laundry elevations",
        "Measured Bathroom West vanity wall (0″–96″ prohibited 36″ tub zone and safe 6″–13″ N V1 zone), East Toilet T1 options, Bath plan locator, and 18″ AFF Laundry outlet.",
        b9,
    ))

    # ---------------- E-10: Attic Metal Boxes (5, or 6 w/ C), Guard Strips, Room Lights & Who Does What ----------------
    rows_e10 = [
        ("JB-CONDUIT-B", "Above panel (top ctr B)", "6″×6″×4″ screw-cover metal", "144", "0 (17 1/2)", "Empty now (future 3× #6 + 1× #10 range: 3×5 + 2 1/2; resize CEC 314.28 if #4+)", "Pull string, blank cover"),
        ("JB-CONDUIT-C (OPEN)", "Above panel (2 5/8″ S)", "6″×6″×4″ screw-cover metal", "144", "0", "Installed if 2 top spares are run (OPEN: 1 or 2 spares; seal KO if 1 spare)", "Pull string, blank cover"),
        ("Kitchen Light Box", "Above panel, N end (#8)", "4-11/16″×2-1/8″ metal", "42", "29", "6× 14/2 spliced live now: 12×2 (24) + 6 EGC [1 1/2×2] (3) + clamp (2)", "6× Wago 221-415 (2 bridged/bus)"),
        ("JB-COMMON", "Attic spine (11 & 12)", "4-11/16″×2-1/8″ metal", "42", "32 5/8", "6× 12/2 live now (4 legs + 2 home runs): 12×2 1/4 (27) + 6 EGC (3 3/8) + clamp (2 1/4)", "4× 221-413 + 2× 221-415 + jumper"),
        ("JB-BATH", "Above Bath (#13)", "4-11/16″×2-1/8″ metal", "42", "22 1/2", "4× 12/2 live now (V1, T1, BSW + Space 13 run): 8×2 1/4 (18) + 4 EGC (2 1/4) + clamp (2 1/4)", "3× Wago 221-415"),
        ("JB-LAUNDRY", "Above Laundry (#14)", "4″×2-1/8″ metal (stock)", "30 1/4", "13 1/2", "2× 12/2 live now (18″ leg + Space 14 run, or unbroken): 4×2 1/4 (9) + EGC (2 1/4) + clamp (2 1/4)", "2× 221-412 + 1× 221-413"),
    ]
    tr_e10 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td>{esc(l)}</td><td>{esc(sz)}</td><td class='num'>{esc(cp)}</td><td class='num'><strong>{esc(fl)}</strong></td><td>{esc(cb)}</td><td>{esc(wg)}</td></tr>"
        for b, l, sz, cp, fl, cb, wg in rows_e10
    )
    b10 = f"""
    <figure>
      {svg_e10_attic_hall_and_one_pass()}
      <figcaption>Eight attic boxes become five (or six if Conduit C is run); JB-CONDUIT-A and JB-CONDUIT-D are retired. Every attic box is bonded metal (#10-32 green ground screw + pigtail, CEC 314.29 reachable, 1 1/2″+ below roof deck). Room-light 14/2 feeds (Dining ~43 ft, Living ~58 ft, Bedroom ~44 ft, Hallway ~45 ft + 36 ft 14/3 Opt. A or ~48 ft Opt. B; neutral at every switch, CEC 404.2(C)) splice live in Kitchen Light Box now.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Metal attic box</th><th>Location</th><th>Size</th><th>Cap.</th><th>Fill (cu in)</th><th>CEC 314.16(B) arithmetic (#14: 2, #12: 2 1/4, over 4 EGC +1/4)</th><th>Connectors / pull string</th></tr>
      </thead>
      <tbody>{tr_e10}</tbody>
    </table>
    <div class="callout">
      <strong>Who does what (one pass):</strong>
      <p><strong>Licensed electrician:</strong> verify meter-bank demand, upgrade Unit 4 main from 40 A to 100 A and replace worn tenant mains as existing service conductors allow, verify 100 A bus/conductors feeding the 80 A 2-pole subpanel breaker, blank retired old-panel circuits keeping only the traced laundry-closet light, verify water/gas bonding, run 1″ EMT 80 A south-side feeder, set panel flush at 65″ AFF (floating neutral, bonded ground bar), and land/torque breakers 1–8, 11–14 + source/fault-current/1–20 labels. <strong>Crew (greenlit now) / electrician:</strong> pull &amp; tag all 12/2 and 14/2 runs (18″ panel tails, 8″ box tails), splice attic boxes &amp; drop 11–14 via two north-half fire-caulked holes, confirm who sets top spare B (+C if run), capture open-wall tape photos.</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-10", 10, total,
        "E-10 · Five (or six) attic metal boxes, guard strips, room lights & roles",
        "Complete CEC 314.16(B) box-fill arithmetic, 1×2 wood guard strips (CEC 334.23 / CEC 320.23(A)), Hallway switch Options A and B, and the licensed-electrician vs. crew split.",
        b10,
    ))

    # ---------------- E-11: Open Owner Choices & Complete Direct OEM Manual Directory ----------------
    open_rows = [
        ("1 · Top spare conduits", "Run 1 spare (Conduit B 1 1/4″ center) vs 2 spares (B + Conduit C 2 5/8″ S)", "Conduit B & JB-CONDUIT-B set; seal C KO if 1", "Two 1 1/4″ spares (B & C)"),
        ("2 · Range protection (6)", "Opt. A: 15 A GFCI in right base + AFCI brk; Opt. B: TR outlet + GFCI/DF brk", "Right-base box (50″–64″ N) & 14/2 now", "Opt. A (per Viking manual)"),
        ("3 · Dishwasher (Brk 4)", "24″ finished-front dishwasher (51″–75″ W; model not chosen yet)", "20 A 12/2 & left under-sink GFCI at 79″ W", "Confirm model pre-hookup"),
        ("4 · Kitchen lights (8)", "2 plain dimmers + draft 5× 4″ cans (R1–R5) & P1 pendant (91 1/2″ W, models OPEN)", "SW-ENTRY + 3 cables pre-drywall; holes after cabs", "Plain sliders; 9″ shade"),
        ("5 · Kitchen N & step walls", "Low/counter outlet on North / Step walls (on 1 or 2), or fixed-cabinet rule", "Settle spacing rule w/ electrician pre-drywall", "Electrician check pre-close"),
        ("6 · Attic outlet (Brk 10)", "Opt. A: HVAC contractor installs; Opt. B: our crew runs 12/2 GFCI", "Space 10 & S-top KO reserved (attic lt HVAC)", "Option A (HVAC contractor)"),
        ("7 · Room switches & Hall (8)", "Room dimmers vs switches; Hall Opt. A (2 switches, 14/3) vs B (1); old re-feeds", "Neutral at switches; trace kept laundry light", "Dimmers; Hall Opt. A"),
        ("8 · Bath T1, V1 & BLT (13)", "T1 Opt. A horiz. 13″ vs B vert. 14″; shift V1 to 6″–13″ N; BLT fixture OPEN", "Confirm V1 move & T1 box depth pre-drywall", "T1 Opt. A; V1 at 10″ N"),
        ("9 · Closet low-volt. & runs", "Bedroom closet low-voltage cable; unmeasured 11–14 home runs & 1×2 strips", "Route low-volt. to attic; measure real runs", "Coil spare; measure runs"),
    ]
    tr_open = "".join(
        f"<tr><td class='nowrap'><strong>{esc(i)}</strong></td><td>{esc(op)}</td><td>{esc(sh)}</td><td class='nowrap'>{esc(rc)}</td></tr>"
        for i, op, sh, rc in open_rows
    )
    manuals = [
        (
            "Subpanel & lock-off",
            "Eaton BRP20L125G (BRPX2A20L1F) & BRLWCS",
            "125 A 20-space main-lug; #7 handle lock",
            f"{mlink('Eaton-BRP20L125G-Spec-Sheet.pdf', 'Panel PDF')} · {mlink('Eaton-BRP20L125G-and-BRLWCS-OEM-Spec-Reference.pdf', 'Lock PDF')}",
        ),
        (
            "Branch breakers",
            "Eaton BRN120AFCS, BRN115AFCS, BRN120A1CS, BR120",
            "BRN coiled white pigtail to neutral bar; BR120 on #13",
            mlink("Eaton-Type-BR-AFCI-DF-Breaker-Spec-Sheet.pdf", "Breakers PDF"),
        ),
        (
            "Wall GFCI & Wago",
            "Leviton Slim GFTR2 / GFTR1 & Wago 221-412/413/415",
            "LINE-only GFCIs (V1 LOAD feeds BFAN); 20 A levers",
            f"{mlink('Leviton-GFTR2-Slim-GFCI-Spec-Sheet.pdf', 'GFTR2 PDF')} · {mlink('Leviton-GFTR2-GFTR1-Installation-Instructions.pdf', 'Install')} · {mlink('Wago-221-Series-Datasheet.pdf', 'Wago PDF')}",
        ),
        (
            "Fridge (#3) & Range (#6)",
            "Haier QJS15HYRFS, Viking VGCC5304BSS, HardieBacker 500",
            "12″ flush box (#3); 4 ft cord in right base (#6)",
            f"{mlink('Haier-QJS15HYRFS-Installation-Manual.pdf', 'Haier PDF')} · {mlink('Viking-VGCC5304BSS-Installation-Manual.pdf', 'Viking PDF')} · {mlink('HardieBacker-500-Installation-Guide.pdf', 'Board')}",
        ),
        (
            "Hood (#7) & Disp. ref (#5)",
            "Zephyr Savona ZSA-E30AS & tenant disposal ref.",
            "415 W hardwire 83″–86″ (#7); #5 unswitched 15 A GFCI",
            f"{mlink('Zephyr-ZSA-E30AS-Installation-Manual.pdf', 'Zephyr PDF')} · {mlink('InSinkErator-Badger-Disposal-Installation-Manual.pdf', 'Disp. Ref')} · {mlink('InSinkErator-SinkTop-Air-Switch-STS-Installation-Manual.pdf', 'Air Ref')}",
        ),
        (
            "Bath (#13) & mirror",
            "Panasonic FV-0511VQC1, Lutron MS-VPS2H, Evelien W009505111, GE T10, Ebern B19",
            "Fan on V1 LOAD; MS-VPS2H white to N; B19 50″ AFF bot.",
            f"{mlink('Panasonic-FV-0511VQC1-Installation-Instructions.pdf', 'Fan')} · {mlink('Lutron-MS-OPS2-MS-VPS2-Vacancy-Switch-Spec-Sheet.pdf', 'Lutron')} · {mlink('AllModern-W009505111-Evelien-Sconce-Spec-Reference.pdf', 'Sconce')} · {mlink('GE-Relax-HD-T10-E26-LED-Bulb-Spec-Reference.pdf', 'Bulb')} · {mlink('Ebern-W117828521-Medicine-Cabinet-Spec-Reference.pdf', 'B19')}",
        ),
        (
            "Laundry, boxes & HVAC",
            "LG WKG101HVA, Southwire MSB1G & MSBFAN, Kidde P3010CU, Carrier (#9)",
            "Two 120 V plugs on 18″ duplex; 10-yr sealed alarms",
            f"{mlink('LG-WKG101HVA-Builder-Spec-Sheet.pdf', 'LG PDF')} · {mlink('Southwire-MSB1G-Adjustable-Box-Spec-Sheet.pdf', 'MSB1G')} · {mlink('Southwire-MSBFAN-Fan-Fixture-Box-Spec-Sheet.pdf', 'MSBFAN')} · {mlink('Kidde-P3010CU-10Yr-Sealed-Smoke-CO-User-Guide.pdf', 'Kidde')} · {mlink('Carrier-II810SA-05-Installation-Manual.pdf', 'Furnace')}",
        ),
    ]
    tr_man = "".join(
        f"<tr><td class='nowrap'><strong>{esc(r)}</strong></td><td>{esc(m)}</td><td>{esc(req)}</td><td>{links}</td></tr>"
        for r, m, req, links in manuals
    )
    b11 = f"""
    <h2>Open owner choices (printed as OPEN with one recommendation; Disposal settled — no disposal installed)</h2>
    <table class="compact-table">
      <thead><tr><th>Open item</th><th>Viable options in this set</th><th>Built now either way</th><th>Recommended</th></tr></thead>
      <tbody>{tr_open}</tbody>
    </table>
    <h2>OEM appliance &amp; device manual directory (Dishwasher, Kitchen lights &amp; Bath BLT models not chosen yet)</h2>
    <table class="compact-table">
      <thead><tr><th>Role / circuit</th><th>Exact make &amp; model</th><th>Key electrical requirement</th><th>Project library PDFs</th></tr></thead>
      <tbody>{tr_man}</tbody>
    </table>
    <p><strong>Old-panel retirement direction:</strong> Retire and blank all old-panel circuits except the existing <strong>laundry-closet light circuit</strong> (physical trace &amp; breaker label unverified; do not disconnect until traced; re-feed mapping of formerly reused outlets/lights unresolved). Two 10-year Kidde P3010CU alarms and the bedroom-closet low-voltage cable take 0 subpanel spaces.</p>
    """
    sheets.append(sheet_wrap(
        "E-11", 11, total,
        "E-11 · Open owner choices and OEM appliance manual directory",
        "Every open decision stays printed as OPEN with its recommendation; every named appliance, fixture, breaker, and box links directly to its verified manual PDF.",
        b11,
    ))

    # ---------------- E-12: Whole-Unit One-Pass Takeoff & Pre-Close Checklist ----------------
    takeoff = [
        ("Yellow 12/2 Cu NM-B", "Kitchen (1, 2A, 2B, 3, 4: ~107 ft; 124 ft w/ 15% waste) + Room legs (11: ~173 ft, 12: ~93 ft, 13: ~112 ft) + 4 home runs 11–14 to panel", "~502 ft + measure 11–14 runs"),
        ("White 14/2 & 14/3 NM-B", "Kitchen (5, 6, 7 + SW-ENTRY: ~100 ft; 115 ft w/ waste; cans/P1 after cabs) + Room lights (~190 ft 14/2) + Hall Opt. A (36 ft 14/3)", "~305 ft+ 14/2 · 36 ft 14/3"),
        ("80 A feeder (electrician)", "3× #4 AWG Cu + 1× #8 AWG Cu ground in 1″ EMT into south-side KO via centered 1 3/8″ south-stud bore, plastic insulating bushing", "Electrician south-side run"),
        ("Spare EMT & fittings", "1 or 2× 10 ft of 1 1/4″ EMT (Conduit B, and C if run) + 1× 10 ft of 1″ EMT (future range wall drop), insulated connectors, steel plate strap, pull strings (A, D & #12 THHN retired)", "2 or 3 EMT sticks + fittings"),
        ("Bonded metal boxes", "1 or 2× 6×6×4″ screw-cover (B, and C if run); 4× 4-11/16″×2-1/8″ + covers (Light, Common, Bath + future range wall box); 1× 4″×2-1/8″ (stock, Laundry); ground screws; backer", "5 or 6 attic + 1 wall metal"),
        ("Plastic wall/ceiling boxes", "20–22+ cu in 1-gang boxes (1 adjustable/stone ring at W1; MSB1G 18 1/2 cu in on 1-cable ends only), 3× deep 2-gang (32–34 cu in), 2× 4″ round sconce (1 1/2″+ deep), 5× 4″ IC JA8 cans + metal P1 box", "Verify onsite stock first"),
        ("Eaton BR pigtail breakers", "BRP20L125G on site; 5× BRN120AFCS (1, 2, 4, 11, 12), 3–4× BRN115AFCS (5, 7, 8, +6 Opt. A), 2–3× BRN120A1CS/115A1CS (3, 14, +6 Opt. B), 1× BR120 (13), 1× BRLWCS (#7), filler plates", "12 owner breakers + lock"),
        ("Devices, Wagos & framing", "8–9× 20 A GFTR2, 1–2× 15 A GFTR1, 12× 20 A TR, MS-VPS2H, plain switches/dimmers, 2× Kidde P3010CU; Wago 221-412/413/415; 1/16″ nail plates, fire caulk, 2×6 ledge & 2×4 crown blocking, 1×2 wood guard strips", "Measure runs / verify stock"),
    ]
    tr_to = "".join(
        f"<tr><td class='nowrap'><strong>{esc(k)}</strong></td><td>{esc(d)}</td><td class='nowrap'><strong>{esc(q)}</strong></td></tr>"
        for k, d, q in takeoff
    )
    b12 = f"""
    <h2>Consolidated one-pass materials takeoff (Conduits A &amp; D and #12 THHN transition retired; check onsite stock first)</h2>
    <table class="compact-table">
      <thead><tr><th>Category</th><th>Specification &amp; one-pass circuit allocation</th><th>Planned quantity</th></tr></thead>
      <tbody>{tr_to}</tbody>
    </table>
    <div class="two">
      <div class="callout">
        <strong>Pre-close check — Kitchen, blocking &amp; subpanel bay:</strong>
        <ul>
          <li>Subfloor build-up <strong>+t (~3/4″)</strong> confirmed; E1/E2/S1/S2 at <strong>42″ AFF</strong>; W1 &amp; W2-N (5 3/4″ E of bare W studs, taped reach under 23 1/2″) at <strong>39 1/2″ AFF</strong>; under-sink 2-gang at <strong>78 1/2″–80″ W</strong>.</li>
          <li>East <strong>13″–27 1/2″ N × 53″–77″ AFF</strong> screw-free; flat 2×4 crown blocking (13″–27 1/2″ N) &amp; West 2×6 stone-ledge blocking (40 1/4″–45 3/4″, 41″ at W1) set; cables 1 1/4″+ behind stud faces.</li>
          <li>SW-ENTRY + 3 cables roughed in; <strong>no kitchen ceiling light holes</strong> until cabinets are in. Keep Dining subpanel stud-bay collar open for south-side feeder &amp; top spares.</li>
        </ul>
      </div>
      <div class="callout">
        <strong>Pre-close check — Rooms 11–14, attic &amp; panel landing:</strong>
        <ul>
          <li>All 11–14 home runs spliced live in JB-COMMON, JB-BATH, JB-LAUNDRY and dropped via two north-half fire-caulked holes (2/hole); 4 room lights spliced live in Kitchen Light Box.</li>
          <li>BRN coiled white pigtails on isolated neutral bar (1 white wire/hole, green bond screw out); separate ground bar bonded; under-sink 4 &amp; 5 neutrals separate.</li>
          <li>1×2 wood guard strips screwed to joists only within 6 ft of hatch/walkway; Bath V1 in 6″–13″ N safe zone; 18″ panel tails, 8″ box tails, open-wall tape photos captured.</li>
        </ul>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-12", 12, total,
        "E-12 · Whole-unit one-pass materials takeoff and pre-close checklist",
        "Consolidated single-pass rough-in quantities (unmeasured runs marked measure runs / verify stock) and open-wall verification gates before drywall.",
        b12,
    ))

    body_html = "\n".join(sheets)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Unit 4 Electrical · Builder Plan (Rev R15 · EN)</title>
  <style>{CSS}</style>
  <link rel="stylesheet" href="{esc(vendor_prefix)}/u4-live-ai-widget.css">
  <link rel="stylesheet" href="{esc(vendor_prefix)}/u4-pin-dragger.css">
</head>
<body data-page-fill="natural">
  {edition_nav}
  <main class="document-flow">
    {body_html}
  </main>
  <script src="{esc(vendor_prefix)}/u4-live-ai-widget.js"></script>
  <script src="{esc(vendor_prefix)}/u4-pin-dragger.js"></script>
</body>
</html>
"""


def main() -> None:
    OUT_MASTER_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_MASTER_HTML.write_text(build_html(vendor_prefix="../../plans/vendor"), encoding="utf-8")
    print(f"Wrote {OUT_MASTER_HTML} ({OUT_MASTER_HTML.stat().st_size} bytes)")

    nav = (
        '<nav class="editionbar" aria-label="Editions">'
        '<a href="builder-en.pdf">Printable PDF (EN)</a> · '
        '<a href="builder-es.html">Español</a> · '
        '<a href="index.html?lang=en">Interactive Guide</a>'
        '</nav>'
    )
    OUT_PLAN_BUILDER_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_PLAN_BUILDER_HTML.write_text(build_html(vendor_prefix="../vendor", edition_nav=nav), encoding="utf-8")
    print(f"Wrote {OUT_PLAN_BUILDER_HTML} ({OUT_PLAN_BUILDER_HTML.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
