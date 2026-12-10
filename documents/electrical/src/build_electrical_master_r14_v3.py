#!/usr/bin/env python3
"""Rev R14 (v3 post-3-role-review) Builder Master Sheet Set for 1231 11th Ave Unit 4 Electrical (EN).

Closes every Blocking and Non-blocking finding from:
- Role 1 (Records & Airlock Gate Review)
- Role 2 (Electrical Build, OEM Manual & SF/CA Code Review)
- Role 3 (Human-First Reader & Builder Usability Review)
"""
from __future__ import annotations

import html
import pathlib

OUT_HTML = pathlib.Path(
    "artifacts/file_generation/ttl=63d/output/2026-12-10_U4_Electrical_Master-Sheets_RevR14_EN.html"
)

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
# E-01: TRUE ARCHITECTURAL WHOLE-UNIT ELECTRICAL FLOOR PLAN (Zero Line-Over-Text)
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

    g: list[str] = [svg_open(W, H, "Unit 4 architectural electrical floor plan at equal horizontal and vertical scale, North up")]
    lbl: list[str] = []
    g.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # 1. Architectural Room Shells (equal horizontal and vertical scale)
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

    # 2. Architectural Landmarks
    g.append(f'<rect x="{X(35):.1f}" y="{Y(210):.1f}" width="{112*s:.1f}" height="{24*s:.1f}" fill="#e2ece8" stroke="{LINE}"/>')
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
    # Attic Hatch, 24" OSB Walkway, Attic Furnace overhead outline (shifted inside Dining attic clear of West wall)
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

    # 3. Stage 2 Later Attic Spine
    g.append(f'<polyline points="{pts([(285, 142), (156, 142), (156, 218)])}" fill="none" stroke="{AMBER}" stroke-width="2.4" stroke-dasharray="6 4" marker-end="url(#arrAmb)"/>')
    g.append(f'<polyline points="{pts([(264, 34), (264, 142)])}" fill="none" stroke="{AMBER}" stroke-width="1.9" stroke-dasharray="5 3"/>')
    g.append(f'<polyline points="{pts([(297, 78), (297, 142)])}" fill="none" stroke="{AMBER}" stroke-width="1.9" stroke-dasharray="5 3"/>')

    # 4. BOX-TO-BOX DAISY CHAINS routed around clear interior label zones
    # Circuit 11A (Bedroom): JB-COMMON (285,142) -> B3 (395,134) -> B1 (352,3) -> B2 (424,3)
    g.append(f'<polyline points="{pts([(291, 140), (291, 126), (395, 126), (395, 132)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(389, 132), (389, 102), (358, 102), (358, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(364, 7), (364, 18), (424, 18), (424, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuit 11B (Living): JB-COMMON -> LN-1 (412,144) -> LS-W (344,295) -> LS-E (453,295) (routed on west side so east-center stays 100% open!)
    g.append(f'<polyline points="{pts([(291, 146), (291, 158), (412, 158), (412, 148)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(406, 148), (406, 172), (336, 172), (336, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(348, 293), (348, 270), (453, 270), (453, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuit 12A (Dining): JB-COMMON -> O-1 (252,144) -> O-2 (172,295) -> O-3 (270,295) (routed down X=190 clear of attic furnace & Dining label!)
    g.append(f'<polyline points="{pts([(279, 146), (279, 158), (252, 158), (252, 148)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(246, 148), (246, 172), (188, 172), (188, 272), (170, 272), (170, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(176, 293), (176, 276), (270, 276), (270, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    # Circuit 12B (Hallway H1)
    g.append(f'<polyline points="{pts([(279, 138), (279, 126), (236, 126), (236, 135)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')

    # Circuit 13 Bathroom & Circuit 14 Laundry (routed along perimeter so room centers stay clear!)
    g.append(f'<polyline points="{pts([(258, 34), (212, 34), (212, 46)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(270, 34), (276, 34), (276, 73)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(264, 40), (264, 83)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(297, 72), (312, 72), (312, 22)])}" fill="none" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#arrTeal)"/>')

    # Stage 1 Kitchen Runs (overhead 2B,6,7 routed along North half Y=146 so Kitchen center Y=175..200 is completely clear!)
    g.append(f'<polyline points="{pts([(144, 214), (138, 214), (138, 224), (144, 224)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 210), (138, 210), (138, 156), (144, 156)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 220), (135, 220), (135, 231), (71, 231)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(144, 202), (132, 202), (132, 140), (36, 140)])}" fill="none" stroke="{TEAL}" stroke-width="2.1" stroke-dasharray="6 3" marker-end="url(#arrTeal)"/>')

    # 5. Physical Device Symbols
    for kx, ky, hz in [(145, 224, False), (145, 189, False), (145, 156, False), (117, 232, True), (92, 232, True), (71, 232, True), (33, 165, False), (33, 117, False), (33, 124, False)]:
        g.append(outlet_sym(X(kx), Y(ky), TEAL, hz))

    # Stage 2 Breaker 11 outlets (labels placed strictly outside walls/wires!)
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

    # Stage 2 Breaker 12 outlets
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

    # Dining Subpanel & 5 Attic Metal Box Markers
    g.append(f'<rect x="{X(144):.1f}" y="{Y(203):.1f}" width="7" height="24" fill="{RUST}" stroke="#ffffff" stroke-width="1.2"/>')
    for jx, jy in [(156, 194), (156, 222), (285, 142), (264, 34), (297, 75)]:
        g.append(jbox_sym(X(jx), Y(jy), 11.5))

    # Clean Leader Lines in Open Space (drawn BEFORE labels!)
    g.append(f'<line x1="{X(143):.1f}" y1="{Y(222):.1f}" x2="{X(108):.1f}" y2="{Y(254):.1f}" stroke="{RUST}" stroke-width="1.3"/>')
    g.append(f'<line x1="{X(152):.1f}" y1="{Y(225):.1f}" x2="{X(116):.1f}" y2="{Y(274):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(154):.1f}" y1="{Y(256):.1f}" x2="{X(122):.1f}" y2="{Y(293):.1f}" stroke="{METAL_LINE}" stroke-width="1.1" stroke-dasharray="2 2"/>')
    g.append(f'<line x1="{X(285):.1f}" y1="{Y(136):.1f}" x2="{X(298):.1f}" y2="{Y(112):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(258):.1f}" y1="{Y(31):.1f}" x2="{X(202):.1f}" y2="{Y(18):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(297):.1f}" y1="{Y(69):.1f}" x2="{X(297):.1f}" y2="{Y(-4):.1f}" stroke="{AMBER}" stroke-width="1.2" stroke-dasharray="2 2"/>')

    # Top Label Layer — Every label inside wide-open whitespace!
    lbl.append(txt(X(110), Y(49), "Landing", fs=11.5, fw=650, fill=MUTED))
    lbl.append(txt(X(110), Y(101), "24×36 Hatch (hold)", fs=10.8, fw=750, fill=RUST))
    lbl.append(txt(X(78), Y(178), "Kitchen", fs=13.5, fw=800, fill=TEAL_DARK))
    lbl.append(txt(X(78), Y(193), "Stage 1 (#1–#8)", fs=11, fw=700, fill=TEAL_DARK))
    lbl.append(txt(X(236), Y(66), "Bath #13", fs=11.5, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(50), "Laundry", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(62), "(#14)", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(182), Y(114), "Hallway", fs=12, fw=700))

    # Bedroom text centered inside [366..466], completely clear of X(358) wire and X(474) East wall!
    lbl.append(txt(X(416), Y(52), "Bedroom", fs=13.5, fw=800))
    lbl.append(txt(X(416), Y(67), "Leg 11A: B3 to B1, B2", fs=10.8, fw=700, fill=BLUE_RUN))

    # Dining text centered inside [196..286], completely clear of X(188) wire and X(293) pocket wall!
    lbl.append(txt(X(241), Y(206), "Dining room", fs=13.5, fw=800))
    lbl.append(txt(X(241), Y(221), "Leg 12A: O-1 to O-2, O-3", fs=10.6, fw=700, fill=PURPLE_RUN))

    # Living text centered inside [354..496], completely clear of X(336) wire and X(508) bay wall!
    lbl.append(txt(X(424), Y(210), "Living room", fs=13.5, fw=800))
    lbl.append(txt(X(424), Y(225), "Leg 11B: LN-1 to LS-W, LS-E", fs=10.8, fw=700, fill=BLUE_RUN))

    # Open SW Courtyard Callouts (below Kitchen South wall, 100% open space!)
    lbl.append(txt(X(104), Y(257), "Dining Subpanel", fs=11.5, fw=800, fill=RUST, anchor="end"))
    lbl.append(txt(X(112), Y(277), "Boxes A–D & Light (#8)", fs=10.8, fw=750, fill=AMBER, anchor="end"))
    lbl.append(txt(X(118), Y(296), "Attic furnace above (#9)", fs=10.5, fw=650, fill=MUTED, anchor="end"))

    # Attic J-Box Callouts
    lbl.append(txt(X(300), Y(111), "Box JB-COMMON", fs=10.8, fw=800, fill=AMBER, anchor="start"))
    lbl.append(txt(X(199), Y(18), "Box JB-BATH", fs=10.8, fw=800, fill=AMBER, anchor="end"))
    lbl.append(txt(X(297), Y(-8), "Box JB-LAUNDRY", fs=10.5, fw=800, fill=AMBER))

    g.append('<g id="plan-labels">')
    g.extend(lbl)
    g.append("</g>")

    # 6. Right-Side Legend & How-to-Read Box [584..772]
    g.append(f'<rect x="584" y="12" width="188" height="366" rx="4" fill="{PAPER}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<polygon points="756,20 750,36 762,36" fill="{INK}"/>')
    g.append(txt(756, 49, "N", fs=12, fw=800, halo=False))
    g.append(txt(596, 31, "Circuit & symbol key", fs=12.8, fw=800, anchor="start", halo=False))
    g.append(txt(596, 46, "Equal X & Y scale", fs=10.8, fw=600, fill=MUTED, anchor="start", halo=False))

    leg_lines = [
        (70, TEAL, "", "arrTeal", "Stage 1 kitchen (1–8)"),
        (92, BLUE_RUN, "", "arrBlue", "Brk 11 attic hops (6)"),
        (114, PURPLE_RUN, "", "arrPurp", "Brk 12 attic hops (4)"),
        (136, TEAL, "", "arrTeal", "Brk 13 Bath & 14 Laun."),
        (158, AMBER, "5 3", "arrAmb", "Stage 2 later spine"),
    ]
    for ly, col, dsh, mk, ltxt in leg_lines:
        da = f' stroke-dasharray="{dsh}"' if dsh else ""
        g.append(f'<line x1="596" y1="{ly-4}" x2="626" y2="{ly-4}" stroke="{col}" stroke-width="2.4"{da} marker-end="url(#{mk})"/>')
        g.append(txt(633, ly, ltxt, fs=11.2, fw=650, anchor="start", halo=False))

    g.append(outlet_sym(606, 178, BLUE_RUN, True))
    g.append(txt(622, 182, "Wall outlet (horiz.)", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(jbox_sym(606, 199, 11))
    g.append(txt(622, 203, "Metal attic J-box", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="214" width="12" height="12" fill="{RUST}"/>')
    g.append(txt(622, 224, "Dining Subpanel", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="235" width="12" height="12" fill="url(#noBoxHatch)" stroke="{RUST}"/>')
    g.append(txt(622, 245, "Pocket-door no-box", fs=11.2, fw=650, anchor="start", halo=False))
    g.append(txt(596, 265, "Box IDs: B: Bed · L: Living", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(596, 279, "O: Dining · H: Hallway", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))

    g.append(f'<line x1="596" y1="290" x2="760" y2="290" stroke="{LINE}"/>')
    g.append(txt(596, 306, "How room hops run:", fs=11.8, fw=800, anchor="start", halo=False))
    g.append(txt(596, 321, "Closed plaster walls have", fs=10.8, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 335, "no horizontal trenches.", fs=10.8, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 349, "Each arrow rises into the", fs=10.8, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 363, "attic, crosses joists, and", fs=10.8, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 376, "drops to the next box.", fs=10.8, fw=650, fill=INK, anchor="start", halo=False))

    # Bottom Scale & Summary Strip [18..772, y=388..434]
    g.append(f'<rect x="18" y="388" width="754" height="46" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    g.append(f'<line x1="32" y1="414" x2="{32+120*s:.1f}" y2="414" stroke="{INK}" stroke-width="2.4"/>')
    for ft_tick in (0, 5, 10):
        tx = 32 + ft_tick * 12 * s
        g.append(f'<line x1="{tx:.1f}" y1="408" x2="{tx:.1f}" y2="420" stroke="{INK}" stroke-width="1.8"/>')
        g.append(txt(tx, 403, f"{ft_tick} ft", fs=10.8, fw=700, halo=False))
    g.append(txt(180, 407, "Stage 1 active now: Kitchen 1 to 7 + kitchen lights on 8 landed at Dining Subpanel (65″ AFF).", fs=11.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(180, 424, "Stage 2 capped now: 11 & 12 at JB-COMMON, 13 at JB-BATH, 14 at JB-LAUNDRY; 4 conduits empty.", fs=11.4, fw=650, fill=INK, anchor="start", halo=False))

    g.append("</svg>")
    return "".join(g)


# ---------------------------------------------------------------------------
# E-02: DINING SUBPANEL PHYSICAL LAYOUT & ABOVE-PANEL CONDUIT ROW
# ---------------------------------------------------------------------------
def svg_e02_panel_and_conduits() -> str:
    W, H = 780, 366
    o = [svg_open(W, H, "Measured Dining Subpanel front elevation with knockout offsets and above-panel metal conduit box row")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # Left Card [10..428]: Subpanel Front Elevation & Knockouts
    o.append(f'<rect x="10" y="10" width="418" height="346" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 29, "Dining Subpanel front (Facing West: South left, North right)", fs=12.4, fw=800, anchor="start", halo=False))

    o.append(f'<rect x="128" y="46" width="12" height="276" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="316" y="46" width="12" height="276" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(txt(122, 320, "South stud", fs=11.2, fw=700, fill=WOOD_LINE, anchor="end"))
    o.append(txt(334, 320, "North stud", fs=11.2, fw=700, fill=WOOD_LINE, anchor="start"))

    o.append(f'<rect x="142" y="102" width="172" height="192" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="2.2"/>')
    o.append(f'<line x1="228" y1="112" x2="228" y2="284" stroke="{METAL_LINE}" stroke-width="1.2"/>')

    # South side Conduit A (clear of left AFF tick labels!)
    o.append(f'<path d="M142 124 H116 V56" fill="none" stroke="{AMBER}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M142 124 H116 V56" fill="none" stroke="{AMBER_SOFT}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(txt(116, 48, "A 1″", fs=11.8, fw=800, fill=AMBER))

    for hy, hlab, lx2 in [
        (102, "76″ AFF top", 108),
        (134, "72 1/2″ AFF brk", 142),
        (198, "65″ AFF center", 142),
        (294, "54″ AFF bot.", 142),
    ]:
        o.append(f'<line x1="103" y1="{hy}" x2="{lx2}" y2="{hy}" stroke="{MUTED}" stroke-dasharray="2 2"/>')
        o.append(txt(100, hy + 4, hlab, fs=10.6, fw=650, fill=MUTED, anchor="end", halo=False))
    o.append(txt(22, 344, "(AFF off Dining wood floor)", fs=10.3, fw=600, fill=MUTED, anchor="start", halo=False))

    # Top exits south-to-north: 9,10 (1" S) -> C (2 5/8" S) -> B (center) -> 8 (2 1/2" N) -> D (1 1/4" N) -> 2B,6,7 (1" N)
    o.append(f'<line x1="153" y1="102" x2="153" y2="68" stroke="{METAL_LINE}" stroke-width="2.4" stroke-dasharray="4 2"/>')
    o.append(txt(153, 61, "9,10", fs=11.2, fw=750, fill=MUTED))
    o.append(f'<rect x="171" y="56" width="12" height="46" fill="{PAPER}" stroke="{INK}" stroke-width="1.7"/>')
    o.append(txt(177, 48, "C 1 1/4″", fs=11.2, fw=750))
    o.append(f'<rect x="222" y="56" width="12" height="46" fill="{PAPER}" stroke="{TEAL_DARK}" stroke-width="1.9"/>')
    o.append(txt(228, 48, "B 1 1/4″", fs=11.2, fw=800, fill=TEAL_DARK))
    o.append(f'<line x1="270" y1="102" x2="270" y2="66" stroke="{TEAL}" stroke-width="2.6"/>')
    o.append(txt(267, 60, "8", fs=11.8, fw=800, fill=TEAL, anchor="end"))
    o.append(f'<rect x="285" y="56" width="10" height="46" fill="{PAPER}" stroke="{INK}" stroke-width="1.7"/>')
    o.append(txt(290, 48, "D 1″", fs=11.2, fw=750))
    o.append(f'<rect x="299" y="95" width="11" height="7" fill="{TEAL}"/>')
    for bx in (301, 304.5, 308):
        o.append(f'<line x1="{bx}" y1="95" x2="{bx}" y2="64" stroke="{TEAL}" stroke-width="2"/>')
    o.append(txt(334, 66, "Bundle 2B,6,7", fs=11.2, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(334, 80, "(1″ from N)", fs=10.8, fw=600, fill=MUTED, anchor="start"))

    # North side 80A feeder (hold)
    o.append(f'<path d="M314 128 H348" fill="none" stroke="{RUST}" stroke-width="5.5" stroke-dasharray="4 3"/>')
    o.append(txt(334, 146, "80 A feeder", fs=11.8, fw=800, fill=RUST, anchor="start"))
    o.append(txt(334, 160, "#4 Cu (on hold)", fs=10.8, fw=650, fill=MUTED, anchor="start"))
    o.append(txt(334, 188, "14 5/16″ W", fs=11.2, fw=700, anchor="start"))
    o.append(txt(334, 203, "21 1/8″ H", fs=11.2, fw=700, anchor="start"))
    o.append(txt(334, 218, "3 13/16″ D", fs=11.2, fw=700, anchor="start"))

    # 20 breaker slots
    for idx in range(10):
        ry = 112 + idx * 17
        lnum, rnum = idx * 2 + 1, idx * 2 + 2
        for col_x, num in [(151, lnum), (233, rnum)]:
            if num <= 8:
                bf, bs = PAPER, TEAL
            elif num <= 10:
                bf, bs = "#ecefed", METAL_LINE
            elif num <= 14:
                bf, bs = AMBER_SOFT, AMBER
            else:
                bf, bs = "#f4f6f5", GREY
            da = ' stroke-dasharray="3 2"' if num >= 15 else ""
            o.append(f'<rect x="{col_x}" y="{ry}" width="70" height="14" rx="1.5" fill="{bf}" stroke="{bs}" stroke-width="1.3"{da}/>')
            o.append(txt(col_x + 35, ry + 11, str(num), fs=11.2, fw=750, halo=False))

    for bx, blab in [(168, "1"), (198, "2A"), (228, "3"), (258, "4"), (288, "5")]:
        o.append(f'<line x1="{bx}" y1="294" x2="{bx}" y2="322" stroke="{TEAL}" stroke-width="2.6"/>')
        o.append(txt(bx, 338, blab, fs=12, fw=800, fill=TEAL_DARK))

    # Right Card [438..770]: Above-Panel Attic Backer Board & 5 Metal Boxes
    o.append(f'<rect x="438" y="10" width="332" height="346" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(450, 29, "Attic backer board directly above panel", fs=12.6, fw=800, anchor="start", halo=False))

    o.append(f'<rect x="452" y="44" width="304" height="10" fill="#d9c6a0" stroke="{WOOD_LINE}"/>')
    o.append(txt(604, 67, "At least 1 1/2″ below roof deck (no roof screws)", fs=11.2, fw=700, fill=RUST, halo=False))
    o.append(f'<rect x="452" y="78" width="304" height="122" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    o.append(f'<rect x="452" y="214" width="304" height="15" fill="#dfc99f" stroke="{WOOD_LINE}" stroke-width="1.3"/>')

    # Panel top stub below top plate (x=518..672) — leaves x=678..756 100% clear for two-line Top plate label!
    o.append(f'<rect x="518" y="250" width="154" height="42" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.7"/>')
    o.append(txt(595, 275, "Dining Subpanel top", fs=11.8, fw=750, halo=False))

    # Conduits & 5 Metal Boxes (Circuit 8 at x=636 south of Conduit D at x=654, matching left knockout order!)
    o.append(f'<path d="M518 270 H480 V182" fill="none" stroke="{AMBER}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M518 270 H480 V182" fill="none" stroke="{AMBER_SOFT}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<rect x="456" y="134" width="48" height="48" rx="2" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2"/>')
    o.append(txt(480, 156, "Box A", fs=11.8, fw=800, fill=AMBER, halo=False))
    o.append(txt(480, 171, "+ring", fs=10.8, fw=700, fill=AMBER, halo=False))

    o.append(f'<rect x="544" y="146" width="11" height="104" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="520" y="86" width="60" height="60" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(550, 115, "Box C", fs=11.8, fw=800, halo=False))
    o.append(txt(550, 131, "6×6×4", fs=10.8, fw=650, halo=False))

    o.append(f'<rect x="594" y="188" width="11" height="62" fill="{PAPER}" stroke="{TEAL_DARK}" stroke-width="1.5"/>')
    o.append(f'<rect x="570" y="128" width="60" height="60" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}" stroke-width="1.8"/>')
    o.append(txt(600, 156, "Box B", fs=11.8, fw=800, fill=TEAL_DARK, halo=False))
    o.append(txt(600, 172, "6×6×4", fs=10.8, fw=650, fill=TEAL_DARK, halo=False))

    # Circuit 8 exits at x=636 (2 1/2" from N) and steps above Conduit D into Light box 8 at north end
    o.append(f'<polyline points="636,250 636,195 720,195 720,182" fill="none" stroke="{TEAL}" stroke-width="2.5"/>')
    # Conduit D exits at x=654 (1 1/4" from N, north of 8) straight into Box D
    o.append(f'<rect x="652" y="182" width="9" height="68" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="636" y="134" width="46" height="48" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(659, 162, "Box D", fs=11.8, fw=800, halo=False))

    o.append(f'<rect x="694" y="134" width="48" height="48" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="2"/>')
    o.append(txt(718, 155, "Light", fs=11.8, fw=800, fill=TEAL_DARK, halo=False))
    o.append(txt(718, 171, "box 8", fs=11.2, fw=750, fill=TEAL_DARK, halo=False))

    # Clean two-line top-plate label at x=686..756 (100% right of x=661 Conduit D!)
    o.append(txt(756, 241, "Top plate", fs=10.6, fw=750, fill=WOOD_LINE, anchor="end", halo=False))
    o.append(txt(756, 254, "(fire caulk)", fs=10.4, fw=650, fill=WOOD_LINE, anchor="end", halo=False))

    o.append(txt(452, 312, "Box A: 11–14 THHN later (71 1/2 cu in)", fs=11.5, fw=700, fill=AMBER, anchor="start", halo=False))
    o.append(txt(452, 328, "Box B: future 240 V range · C & D: empty spares", fs=11.5, fw=650, anchor="start", halo=False))
    o.append(txt(452, 344, "Light box: 4-11/16″ metal (6× 14/2 in Stage 2)", fs=11.5, fw=650, fill=TEAL_DARK, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-03 MINI DIAGRAM: Circuit 2 Split & Eaton BRN Pigtail-Neutral Termination
# ---------------------------------------------------------------------------
def svg_e03_split_strip() -> str:
    W, H = 780, 102
    o = [svg_open(W, H, "Circuit 2 in-panel pigtail split and Eaton BRN coiled neutral pigtail termination")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="8" y="8" width="380" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(18, 25, "Circuit 2 split inside panel (no attic kitchen box)", fs=12, fw=800, anchor="start", halo=False))
    o.append(f'<rect x="18" y="37" width="62" height="26" rx="3" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(txt(49, 54, "Brk 2", fs=11.2, fw=800, fill=TEAL_DARK, halo=False))
    o.append(f'<rect x="96" y="37" width="84" height="26" rx="3" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.8"/>')
    o.append(txt(138, 54, "Wago 221-413", fs=10.8, fw=800, fill=AMBER, halo=False))
    o.append(f'<line x1="80" y1="50" x2="96" y2="50" stroke="{RUST}" stroke-width="2.6"/>')
    o.append(f'<polyline points="180,44 202,44" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="180,57 202,57" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(txt(208, 47, "2B top bundle (w/ 6, 7) to W1, W2", fs=10.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(208, 62, "2A bottom (30″ row) to S1, S2", fs=10.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(18, 84, "One #12 pigtail on lug; neutrals join in 2nd Wago 221-413 to Load-N.", fs=10.2, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append(f'<rect x="398" y="8" width="374" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(410, 25, "Neutral isolation & Eaton BRN pigtail wiring", fs=12, fw=800, anchor="start", halo=False))
    o.append(txt(410, 42, "• Green bonding screw REMOVED (neutrals isolated from enclosure).", fs=10.8, fw=650, anchor="start", halo=False))
    o.append(txt(410, 57, "• BRN breakers have a coiled white pigtail: land pigtail on isolated", fs=10.8, fw=650, anchor="start", halo=False))
    o.append(txt(418, 71, "neutral bar, and branch white wire on breaker Load-N screw.", fs=10.8, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(410, 86, "• (Only BRP model breakers clip directly onto the PON neutral rail.)", fs=10.3, fw=600, fill=MUTED, anchor="start", halo=False))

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

    o.append(txt(ox, 15, "North end (126 1/4″)", fs=11.8, fw=750, fill=MUTED, anchor="start"))
    o.append(txt(ox + ww, 15, "SE corner (Tape 0″)", fs=11.8, fw=800, anchor="end"))
    o.append(txt(16, 15, "AFF", fs=10.8, fw=800, fill=MUTED, anchor="start"))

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

    # Subpanel Backside Red No-Screw Zone (13..27.5" N, 53..77" AFF) + Steel Plate Riser Zone (77..121.5" AFF)
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(77):.1f}" width="{14.5*s:.1f}" height="{24*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.8"/>')
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(121.5):.1f}" width="{14.5*s:.1f}" height="{44.5*s:.1f}" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 2"/>')

    # Shaded allowed field-placement zones:
    # E1: 4"–12" N (strictly south/right of 13"–27 1/2" N subpanel bay & vertical cable drops!)
    # E2: 32"–52" N (within 24" of 56" N fridge counter edge per CEC 210.52(C)(1)!)
    # REF: 68"–79" N x 9"–15" AFF
    o.append(f'<rect x="{EX(12):.1f}" y="{Y(48):.1f}" width="{8*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(52):.1f}" y="{Y(48):.1f}" width="{20*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(79):.1f}" y="{Y(15):.1f}" width="{11*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')

    # Orthogonal Wire Runs (drops stay inside 18"–24" N panel bay; E1 label placed right of drop at EX(6), zero crossings!)
    o.append(f'<polyline points="{EX(21):.1f},{Y(53):.1f} {EX(21):.1f},{Y(30):.1f} {EX(0):.1f},{Y(30):.1f}" fill="none" stroke="{GREY}" stroke-width="1.7" stroke-dasharray="4 3"/>')
    o.append(f'<polyline points="{EX(18.5):.1f},{Y(53):.1f} {EX(18.5):.1f},{Y(34):.1f} {EX(8):.1f},{Y(34):.1f} {EX(8):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.3"/>')
    o.append(f'<polyline points="{EX(18.5):.1f},{Y(34):.1f} {EX(45):.1f},{Y(34):.1f} {EX(45):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.3"/>')
    o.append(f'<polyline points="{EX(24):.1f},{Y(53):.1f} {EX(24):.1f},{Y(24):.1f} {EX(76):.1f},{Y(24):.1f} {EX(76):.1f},{Y(12):.1f}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.3"/>')

    o.append(outlet_sym(EX(8), Y(44), TEAL, True))
    o.append(outlet_sym(EX(45), Y(44), TEAL, True))
    o.append(outlet_sym(EX(76), Y(12), BLUE_RUN, False))

    # Top labels layer — E1 (#1) anchored cleanly to the right wall edge, completely clear of EX(18.5) vertical cable!
    o.append(txt(EX(1.5), Y(52), "E1 (#1)", fs=11.5, fw=800, fill=TEAL_DARK, anchor="end"))
    o.append(txt(EX(44), Y(52), "E2 (#1)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(EX(72), Y(11), "REF (#3)", fs=11.5, fw=800, fill=BLUE_RUN, anchor="start"))

    # Left Vertical Height Axis (AFF)
    for h_val in (0, 12, 24, 34, 44, 53, 77, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        o.append(txt(ox - 10, hy + 4, h_str, fs=10.8, fw=700, anchor="end", halo=False))

    # Bottom Horizontal Tape-Station Dimension Bar (includes both 13" and 27 1/2" panel bay edges!)
    ay = fy + 18
    o.append(f'<line x1="{ox:.1f}" y1="{ay}" x2="{ox+ww:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_val, st_str, dy_s, tk_l in [
        (0, "0″", 15, 4),
        (8, "8″", 26, 13),
        (13, "13″", 15, 4),
        (27.5, "27 1/2″", 15, 4),
        (45, "45″", 15, 4),
        (56, "56″", 15, 4),
        (76, "76″", 15, 4),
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
    o.append(txt(453, 128, "(53 3/4″–77 3/4″ subfloor) — NO screws or boxes", fs=11.5, fw=750, fill=RUST, anchor="start", halo=False))

    o.append(f'<rect x="428" y="142" width="17" height="13" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-dasharray="3 2"/>')
    o.append(txt(453, 153, "Amber zone (77″–121 1/2″ AFF): 1/16″ steel", fs=11.6, fw=650, anchor="start", halo=False))
    o.append(txt(453, 168, "plates on stud faces behind upper cabinet rail", fs=11.6, fw=650, anchor="start", halo=False))

    o.append(f'<line x1="428" y1="184" x2="756" y2="184" stroke="{LINE}"/>')
    notes = [
        ("Circuit 1 (Yellow 12/2, 20 A AFCI):", TEAL_DARK, 750),
        ("• Level bore at 34″ AFF (34 3/4″ subfloor).", INK, 600),
        ("• E1 target 8″ N (4″–12″ N range, clear of 13″ panel bay):", INK, 600),
        ("  covers SE corner + first 16″ onto South wall.", INK, 600),
        ("• E2 target 45″ N (32″–52″ N range, within 24″ of 56″ end).", INK, 600),
        ("• Both horizontal 20 A GFCI outlets wired on LINE only.", INK, 650),
        ("Circuit 3 (Yellow 12/2, 20 A Dual-Function breaker):", BLUE_RUN, 750),
        ("• Level bore at 24″ AFF (24 3/4″ subfloor), drops to 12″ AFF", INK, 600),
        ("  at 76″ N (68″–79″ N near north/left fridge edge).", INK, 600),
        ("• Regular flush 1-gang plastic box (Haier 2″ rear air gap).", INK, 600),
    ]
    ny = 202
    for ntxt, ncol, nfw in notes:
        o.append(txt(428, ny, ntxt, fs=11.3, fw=nfw, fill=ncol, anchor="start", halo=False))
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

    o.append(txt(16, 15, "AFF", fs=10.8, fw=800, fill=MUTED, anchor="start"))
    o.append(txt(ox, 15, "SE corner (Tape 0″)", fs=11.8, fw=800, anchor="start"))
    o.append(txt(ox + ww, 15, "SW corner (147″)", fs=11.8, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{ox:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    # Old pie-safe cover wall with new blocking (26..59" W, 36..84" AFF)
    o.append(f'<rect x="{SX(26):.1f}" y="{Y(84):.1f}" width="{33*s:.1f}" height="{48*s:.1f}" fill="#fbf4e2" stroke="{WOOD_LINE}" stroke-dasharray="4 2"/>')
    o.append(txt(SX(42.5), Y(75), "Pie-safe blocking", fs=10.8, fw=700, fill=WOOD_LINE))

    # Window & Rear Door
    o.append(f'<rect x="{SX(68):.1f}" y="{Y(86):.1f}" width="{38*s:.1f}" height="{40*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.5"/>')
    o.append(txt(SX(87), Y(66), "Window (46″ sill)", fs=11.5, fw=700, fill="#355861"))
    o.append(f'<rect x="{SX(114):.1f}" y="{Y(84):.1f}" width="{30*s:.1f}" height="{84*s:.1f}" fill="#e6eff1" stroke="#5b7c85" stroke-dasharray="5 3"/>')
    o.append(txt(SX(129), Y(48), "Rear door", fs=11.5, fw=700, fill="#3b5b63"))
    o.append(txt(SX(129), Y(40), "+ casing", fs=11, fw=650, fill="#3b5b63"))

    # Base cabinets
    o.append(f'<rect x="{SX(0):.1f}" y="{Y(36):.1f}" width="{111*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b" stroke-width="1.4"/>')
    for cdiv in (24, 48, 72, 102):
        o.append(f'<line x1="{SX(cdiv):.1f}" y1="{Y(36):.1f}" x2="{SX(cdiv):.1f}" y2="{Y(0):.1f}" stroke="#75928b" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(36):.1f}" x2="{SX(111):.1f}" y2="{Y(36):.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(txt(SX(60), Y(18), "DW bay", fs=11.2, fw=700, fill=MUTED))
    o.append(txt(SX(87), Y(5.5), "Sink ctr 87″", fs=11, fw=750, fill=TEAL_DARK))

    o.append(f'<rect x="{SX(0):.1f}" y="{Y(96):.1f}" width="{16*s:.1f}" height="{42*s:.1f}" fill="none" stroke="#75928b" stroke-dasharray="4 2"/>')

    # Unmeasured insulated pipe obstacle (~20" W — VERIFY IN FIELD keep-out band 17"–23" W)
    o.append(f'<rect x="{SX(17):.1f}" y="{Y(121.5):.1f}" width="{6*s:.1f}" height="{121.5*s:.1f}" fill="{RUST_SOFT}" opacity="0.55"/>')
    o.append(f'<line x1="{SX(20):.1f}" y1="{Y(121.5):.1f}" x2="{SX(20):.1f}" y2="{Y(0):.1f}" stroke="{RUST}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    o.append(txt(SX(24), Y(108), "Pipe ~20″ (VERIFY IN FIELD)", fs=10.6, fw=750, fill=RUST, anchor="start"))

    # Shaded allowed zones
    o.append(f'<rect x="{SX(26):.1f}" y="{Y(48):.1f}" width="{12*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(48):.1f}" y="{Y(48):.1f}" width="{14*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(74):.1f}" y="{Y(20):.1f}" width="{24*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')

    # Shared 30" AFF Drilled Row around SE corner
    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(30):.1f}" x2="{SX(76):.1f}" y2="{Y(30):.1f}" stroke="{TEAL}" stroke-width="3"/>')
    o.append(f'<line x1="{SX(30):.1f}" y1="{Y(30):.1f}" x2="{SX(30):.1f}" y2="{Y(44):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(55):.1f}" y1="{Y(30):.1f}" x2="{SX(55):.1f}" y2="{Y(44):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(76):.1f}" y1="{Y(30):.1f}" x2="{SX(76):.1f}" y2="{Y(15):.1f}" stroke="{BLUE_RUN}" stroke-width="2.4"/>')

    o.append(outlet_sym(SX(30), Y(44), TEAL, True))
    o.append(outlet_sym(SX(55), Y(44), TEAL, True))
    o.append(f'<rect x="{SX(76)-8:.1f}" y="{Y(15)-4:.1f}" width="16" height="8" rx="1.5" fill="{BLUE_RUN}" stroke="#fff" stroke-width="1.2"/>')

    o.append(txt(SX(31), Y(51.5), "S1 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(SX(55.5), Y(51.5), "S2 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    # 2-gang label anchored cleanly right of SX(76) inside [79..101] sink bay so zero vertical lines touch it!
    o.append(txt(SX(79), Y(24.5), "2-gang (#4, #5)", fs=10.8, fw=800, fill=BLUE_RUN, anchor="start"))

    # Left Vertical Height Axis (AFF) — clean 10px separation between 46" and 44"
    for h_val in (0, 15, 30, 36, 44, 46, 86, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        dy = -1 if h_val == 46 else (8 if h_val == 44 else 4)
        o.append(txt(ox - 10, hy + dy, h_str, fs=10.6, fw=700, anchor="end", halo=False))

    # Bottom Horizontal Tape-Station Dimension Bar + Axis Caption
    ay = fy + 18
    o.append(f'<line x1="{ox:.1f}" y1="{ay}" x2="{ox+ww:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_val, st_str in [(0, "0″"), (20, "20″"), (30, "30″"), (55, "55″"), (72, "72″"), (87, "87″"), (102, "102″"), (114, "114″"), (147, "147″")]:
        sx = SX(st_val)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + 16, st_str, fs=10.5, fw=700, halo=False))
    o.append(txt(ox + ww / 2, ay + 34, "Inches West from SE corner (Tape 0″) · Green: allowed field range", fs=10.8, fw=650, fill=MUTED, halo=False))

    # Right Side [462..770]: SE Corner Drilling & Sink-Wall Constraints Card
    o.append(f'<rect x="462" y="18" width="308" height="360" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(476, 40, "SE corner 30″ row & sink constraints", fs=13, fw=800, anchor="start", halo=False))
    cnotes = [
        ("Only 3 cables cross the SE corner:", TEAL_DARK, 750),
        ("• Circuit 2 Cable A (Yellow 12/2)", INK, 650),
        ("• Circuit 4 Dishwasher (Yellow 12/2)", INK, 650),
        ("• Circuit 5 Disposal (White 14/2)", INK, 650),
        ("  (East-wall Circuits 1 & 3 stay on East wall.)", MUTED, 600),
        ("SE corner-post bore rules:", RUST, 750),
        ("1. Identify all pipes first; treat unknown as gas.", INK, 600),
        ("2. Bore level at 30″ AFF (30 3/4″ subfloor) from", INK, 600),
        ("   both faces; never cut corner bracing or siding.", INK, 600),
        ("3. Add 1/16″ steel plates + fire caulk at blocks.", INK, 600),
        ("4. Stop for owner ruling if corner cannot bore.", INK, 650),
        ("Why S1, S2 & under-sink 2-gang sit here:", TEAL_DARK, 750),
        ("• E1 covers corner + 16″ onto South wall.", INK, 600),
        ("• S1 at ~30″ W (26″–38″, keep 3″ off ~20″ pipe),", INK, 600),
        ("  S2 at ~55″ W (48″–62″, within 48″ of S1);", INK, 600),
        ("  46″ window sill + door casing fill west end.", INK, 600),
        ("• Under-sink 2-gang at 76″ W × 15″ AFF (15 3/4″", INK, 600),
        ("  subfloor), clear of 48″–72″ DW bay; own neutrals.", INK, 650),
    ]
    ny = 62
    for ntxt, ncol, nfw in cnotes:
        o.append(txt(476, ny, ntxt, fs=11.4, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 16.0

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-06: MEASURED WEST RANGE WALL ELEVATION (2B, 6, 7) & KITCHEN LIGHTING PLAN (8)
# ---------------------------------------------------------------------------
def svg_e06_kitchen_west_lights() -> str:
    W, H = 780, 362
    s = 2.24
    wx0, fy = 86.0, 314.0
    ww = 66.25 * s  # 148.4 px -> x=[86..234.4]; Y(121.5) = 314 - 272.2 = 41.8!

    def WX(n_from_step: float) -> float:
        return wx0 + n_from_step * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Kitchen West range wall measured elevation and Circuit 8 kitchen lighting plan at equal scale")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(20, 17, "West range wall (Facing West, equal scale)", fs=12.6, fw=800, anchor="start"))
    o.append(txt(34, 33, "AFF", fs=10.5, fw=800, fill=MUTED, anchor="start"))
    o.append(txt(wx0, 33, "S step (Tape 0″)", fs=10.8, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(wx0 + ww + 6, 33, "NW (66 1/4″)", fs=10.8, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{wx0:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    # Left base (0..18" gas shutoff keep-out!), Viking 30" range (18..48"), Right base (48..66.25")
    o.append(f'<rect x="{WX(0):.1f}" y="{Y(36):.1f}" width="{18*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3"/>')
    o.append(txt(WX(9), Y(16), "Gas", fs=10.2, fw=800, fill=RUST))
    o.append(txt(WX(9), Y(7), "zone", fs=10.0, fw=750, fill=RUST))
    o.append(f'<rect x="{WX(18):.1f}" y="{Y(36):.1f}" width="{30*s:.1f}" height="{36*s:.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    # Viking label placed at WX(28) completely left of WX(41) dashed EMT drop!
    o.append(txt(WX(28.5), Y(23), "Viking", fs=10.8, fw=750, fill=METAL_LINE))
    o.append(txt(WX(28.5), Y(13), "30″", fs=10.8, fw=750, fill=METAL_LINE))
    o.append(f'<rect x="{WX(48):.1f}" y="{Y(36):.1f}" width="{18.25*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b"/>')

    # Zephyr Savona hood canopy + chimney
    o.append(f'<polygon points="{WX(18):.1f},{Y(66):.1f} {WX(48):.1f},{Y(66):.1f} {WX(37.3):.1f},{Y(74):.1f} {WX(28.7):.1f},{Y(74):.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(f'<rect x="{WX(28.7):.1f}" y="{Y(121.5):.1f}" width="{8.625*s:.1f}" height="{47.5*s:.1f}" fill="#eef3f2" stroke="{METAL_LINE}" stroke-dasharray="4 2"/>')

    # Shaded allowed zones
    o.append(f'<rect x="{WX(4):.1f}" y="{Y(48):.1f}" width="{10*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{WX(52):.1f}" y="{Y(48):.1f}" width="{10*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{WX(50):.1f}" y="{Y(20):.1f}" width="{14*s:.1f}" height="{8*s:.1f}" fill="{MINT_ZONE}" stroke="{BLUE_RUN}"/>')

    # Attic bundle drops
    o.append(f'<polyline points="{WX(9):.1f},{Y(121.5):.1f} {WX(9):.1f},{Y(44):.1f} {WX(57):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{WX(33):.1f}" y1="{Y(121.5):.1f}" x2="{WX(33):.1f}" y2="{Y(84.5):.1f}" stroke="{PURPLE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(56):.1f}" y1="{Y(121.5):.1f}" x2="{WX(56):.1f}" y2="{Y(16):.1f}" stroke="{BLUE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(41):.1f}" y1="{Y(121.5):.1f}" x2="{WX(41):.1f}" y2="{Y(14):.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="4 2"/>')

    o.append(outlet_sym(WX(9), Y(44), TEAL, True))
    o.append(outlet_sym(WX(57), Y(44), TEAL, True))
    o.append(outlet_sym(WX(33), Y(84.5), PURPLE_RUN, False))
    o.append(outlet_sym(WX(56), Y(16), BLUE_RUN, True))
    o.append(jbox_sym(WX(41), Y(14), 10))

    # Individual W1 & W2 box tags clear of vertical drops
    o.append(txt(WX(14.5), Y(51), "W1", fs=10.6, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(WX(51.5), Y(51), "W2", fs=10.6, fw=800, fill=TEAL_DARK, anchor="end"))

    # Left AFF Height Axis
    for hv in (0, 16, 36, 44, 66, 84.5, 121.5):
        hy = Y(hv)
        o.append(f'<line x1="{wx0-6:.1f}" y1="{hy:.1f}" x2="{wx0:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        hs = "121 1/2″" if hv == 121.5 else ("84 1/2″" if hv == 84.5 else f"{int(hv)}″")
        o.append(txt(wx0 - 9, hy + 4, hs, fs=10.5, fw=700, anchor="end", halo=False))

    # Right leaders for West wall boxes
    wx1 = wx0 + ww
    for by_v, rtxt, rcol in [
        (84.5, "HD-1 (#7) 83″–86″ AFF", PURPLE_RUN),
        (54, "W1 (9″) & W2 (57″) #2B", TEAL_DARK),
        (32, "1″ EMT + 4-11/16″ box (B)", AMBER),
        (16, "RG-1 (#6) right base 12″–20″", BLUE_RUN),
    ]:
        o.append(txt(wx1 + 9, Y(by_v) + 4, rtxt, fs=11.3, fw=750, fill=rcol, anchor="start"))

    # Bottom station bar + caption
    ay = fy + 15
    o.append(f'<line x1="{wx0:.1f}" y1="{ay}" x2="{wx1:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_v, st_s in [(0, "0″"), (18, "18″"), (33, "33″"), (48, "48″"), (66.25, "66 1/4″")]:
        sx = WX(st_v)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + 14, st_s, fs=10.3, fw=700, halo=False))
    o.append(txt(wx0 + ww / 2 + 34, ay + 30, "Inches North from South step corner (Tape 0″)", fs=10.6, fw=650, fill=MUTED, halo=False))

    # Right Card [430..770]: Circuit 8 Kitchen Lighting Plan (zero wire-through-label collisions!)
    o.append(f'<rect x="430" y="10" width="340" height="342" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(444, 29, "Circuit 8 kitchen lighting pass (North up)", fs=12.6, fw=800, anchor="start", halo=False))

    ks = 1.88
    kx0, ky0 = 456.0, 62.0

    def KX(x_in: float) -> float:
        return kx0 + x_in * ks

    def KY(y_in: float) -> float:
        return ky0 + (y_in - 108.0) * ks

    def kpts(poly: list[tuple[float, float]]) -> str:
        return " ".join(f"{KX(px):.1f},{KY(py):.1f}" for px, py in poly)

    kpoly = [(31.5, 108), (147, 108), (147, 234), (0, 234), (0, 174), (31.5, 174)]
    o.append(f'<polygon points="{kpts(kpoly)}" fill="#f8fbf9" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="{KX(35):.1f}" y="{KY(210):.1f}" width="{112*ks:.1f}" height="{24*ks:.1f}" fill="#e6efec" stroke="{LINE}"/>')
    o.append(f'<rect x="{KX(145):.1f}" y="{KY(114):.1f}" width="{5*ks:.1f}" height="{24*ks:.1f}" fill="{PAPER}"/>')

    o.append(f'<rect x="{KX(144):.1f}" y="{KY(206):.1f}" width="6" height="18" fill="{RUST}"/>')
    o.append(jbox_sym(KX(147), KY(188), 11.5))
    o.append(outlet_sym(KX(141), KY(108), TEAL, True))

    o.append(f'<polyline points="{kpts([(147, 206), (147, 188), (141, 188), (141, 111)])}" fill="none" stroke="{TEAL}" stroke-width="2.3" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="{kpts([(137, 111), (137, 124), (82, 124), (82, 159)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" stroke-dasharray="5 3" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="{kpts([(133, 111), (133, 134), (48, 134), (48, 221), (51, 221)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" stroke-dasharray="5 3" marker-end="url(#arrPurp)"/>')

    o.append(f'<circle cx="{KX(82):.1f}" cy="{KY(167):.1f}" r="8.5" fill="{PAPER}" stroke="{BLUE_RUN}" stroke-width="2.3"/>')
    o.append(f'<circle cx="{KX(56):.1f}" cy="{KY(221):.1f}" r="7.5" fill="{AMBER_SOFT}" stroke="{PURPLE_RUN}" stroke-width="2.3"/>')

    # Labels placed strictly right of KX(56) and KX(82) wires — zero intersections!
    o.append(txt(KX(143), ky0 - 9, "SW-ENTRY: 2 plain dimmers (6″ West of NE corner)", fs=10.8, fw=750, fill=TEAL_DARK, anchor="end"))
    o.append(txt(KX(92), KY(184), "Main light (Dimmer 1)", fs=10.6, fw=750, fill=BLUE_RUN))
    o.append(txt(KX(64), KY(224), "1 sink pendant (Dimmer 2)", fs=11, fw=750, fill=PURPLE_RUN, anchor="start"))
    o.append(txt(KX(137), KY(192), "Attic light box", fs=10.8, fw=750, fill=AMBER, anchor="end"))
    o.append(txt(444, 322, "Pendant: 87″ W of SE, 13″ from S wall, 68″ shade bottom.", fs=11.1, fw=650, anchor="start", halo=False))
    o.append(txt(444, 338, "Main ceiling fixture & dimmer models not chosen yet (OPEN).", fs=11.0, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-07: STAGE 2 BREAKER 11 — ZOOMED PLAN (WITH DOORS, CLOSET & ZERO COLLISIONS)
# ---------------------------------------------------------------------------
def svg_e07_breaker11_plan_and_band() -> str:
    W, H = 780, 336
    o = [svg_open(W, H, "Breaker 11 Living Room and Bedroom zoomed plan with doors, closet, box-to-box attic hops, and 4-inch trim-band detail")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # Left Card [10..484]: Centered Equal-Scale Plan of Bedroom + Living Room + JB-COMMON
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

    # Real Door Openings (Bedroom door, Hall-Living doorway, Dining-Living pocket opening)
    for dx0, dy0, dw, dh in [
        (349, 102, 6, 26),
        (312, 139, 30, 6),
        (291, 206, 6, 38),
    ]:
        o.append(f'<rect x="{X(dx0):.1f}" y="{Y(dy0):.1f}" width="{dw*s:.1f}" height="{dh*s:.1f}" fill="{PAPER}"/>')

    # Fireplace, Closet & Pocket-door no-box cavity
    o.append(f'<rect x="{X(382):.1f}" y="{Y(281):.1f}" width="{34*s:.1f}" height="{16.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}"/>')

    # Leg 11A (Bedroom): JB-COMMON (285,142) -> B3 (395,134) -> B1 (356,3) -> B2 (424,3)
    o.append(f'<polyline points="{pts([(291, 139), (291, 124), (395, 124), (395, 131)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="{pts([(387, 131), (387, 94), (356, 94), (356, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="{pts([(364, 7), (364, 22), (424, 22), (424, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')

    # Leg 11B (Living): JB-COMMON -> LN-1 (412,144 = ~70" E of Hall doorway 342!) -> LS-W (340,295) -> LS-E (453,295)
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

    # Top Label Layer — Every label placed clear of every vertical/horizontal line!
    o.append(txt(X(326.7), Y(46), "Closet", fs=8.8, fw=700, fill=WOOD_LINE, halo=False))
    o.append(txt(X(283), Y(106), "Hall", fs=10.2, fw=650, fill=MUTED))
    o.append(txt(X(399), Y(275), "Fireplace", fs=10.5, fw=700, fill=WOOD_LINE))
    o.append(txt(X(282), Y(262), "No-box", fs=10.5, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(282), Y(274), "pocket", fs=10.5, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(274), Y(146), "Box JB-COMMON", fs=10.8, fw=800, fill=AMBER, anchor="end"))

    # Hop labels placed strictly beside/away from wires
    o.append(txt(X(340), Y(119), "Hop 1 (24 ft)", fs=10.5, fw=750, fill=BLUE_RUN))
    o.append(txt(X(366), Y(66), "Hop 2 (31 ft)", fs=10.5, fw=750, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(394), Y(35), "Hop 3 (24 ft)", fs=10.5, fw=750, fill=BLUE_RUN))

    o.append(txt(X(348), Y(175), "Hop 1 (27 ft)", fs=10.5, fw=750, fill=TEAL_DARK))
    o.append(txt(X(350), Y(214), "Hop 2 (39 ft)", fs=10.5, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(402), Y(251), "Hop 3 (28 ft)", fs=10.5, fw=750, fill=TEAL_DARK))

    # Outlet labels placed outside room boundaries or in clear corners
    o.append(txt(X(404), Y(126), "B3 (reused)", fs=11, fw=800, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(356), Y(-7), "B1", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(424), Y(-7), "B2", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(422), Y(157), "LN-1", fs=11.5, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(340), Y(312), "LS-W", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(X(453), Y(312), "LS-E", fs=11.5, fw=800, fill=TEAL_DARK))

    # Right Card Top [494..770]: Up-and-Over Attic Section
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

    # Right Card Bottom [494..770]: Equal-scale 4" Trim-Band Fit + Explicit Existing-Baseboard Datum!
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
# E-08: STAGE 2 BREAKER 12 — ZOOMED DINING & HALLWAY PLAN (WITH DOORS & ZERO COLLISIONS)
# ---------------------------------------------------------------------------
def svg_e08_breaker12_plan() -> str:
    W, H = 780, 316
    o = [svg_open(W, H, "Breaker 12 Dining Room and Hallway zoomed plan with doors and box-to-box attic hops at equal scale")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # Left Card [10..440]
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

    # Polygons
    o.append(f'<polygon points="{pts([(207, 54), (279, 54), (279, 88), (207, 88)])}" fill="#eef7f3" stroke="{GREY}" stroke-width="1.4"/>')
    o.append(f'<polygon points="{pts([(147, 58), (207, 58), (207, 88), (306, 88), (306, 142), (147, 142)])}" fill="#f9fbfa" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<polygon points="{pts([(147, 142), (293.7, 142), (293.7, 297.75), (147, 297.75)])}" fill="{PAPER}" stroke="{INK}" stroke-width="2.1"/>')

    # Real Door Openings (Bath door X=224..250 on Y=88; Hall-Dining doorway X=202..232 on Y=142; Pocket opening X=293.7, Y=206..244)
    for dx0, dy0, dw, dh in [
        (224, 85, 26, 6),
        (202, 139, 30, 6),
        (291, 206, 6, 38),
    ]:
        o.append(f'<rect x="{X(dx0):.1f}" y="{Y(dy0):.1f}" width="{dw*s:.1f}" height="{dh*s:.1f}" fill="{PAPER}"/>')
    # Door jamb tick marks so Bath door and Dining North doorway stand out visually!
    for jx, jy1, jy2 in [(224, 84, 92), (250, 84, 92), (202, 138, 146), (232, 138, 146)]:
        o.append(f'<line x1="{X(jx):.1f}" y1="{Y(jy1):.1f}" x2="{X(jx):.1f}" y2="{Y(jy2):.1f}" stroke="{INK}" stroke-width="1.5"/>')

    # Built-in hutch on Dining South
    o.append(f'<rect x="{X(190):.1f}" y="{Y(279):.1f}" width="{62*s:.1f}" height="{18.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.4"/>')
    o.append(f'<rect x="{X(144):.1f}" y="{Y(203):.1f}" width="7" height="24" fill="{RUST}"/>')
    o.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}"/>')

    # Leg 12A (Dining): JB-COMMON (285,142) -> O-1 (262,145 = east pier of Dining North wall!) -> O-2 (172,295) -> O-3 (272,295)
    o.append(f'<polyline points="{pts([(282, 147), (282, 162), (262, 162), (262, 149)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')
    o.append(f'<polyline points="{pts([(255, 149), (255, 186), (170, 186), (170, 290)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')
    o.append(f'<polyline points="{pts([(178, 293), (178, 260), (272, 260), (272, 290)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.3" marker-end="url(#arrPurp)"/>')

    # Leg 12B (Hallway H1 across from Bath door X=237)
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

    # Top Label Layer — Zero line-over-text intersections!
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

    # Right Card [450..770]: Key Trade Rules for Breaker 12 & Closed Plaster Walls (present-state only!)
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
        ("5. Trim-band datum & JB-COMMON capping:", INK, 750),
        ("   Center 2″ above existing 9 1/2″ baseboard (no +t);", INK, 600),
        ("   cap each lead w/ Wago 221-412 (tag 11A/B, 12A/B).", INK, 600),
    ]
    ny = 51
    for ntxt, ncol, nfw in b12_notes:
        o.append(txt(464, ny, ntxt, fs=11.5, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 14.8

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-09: MEASURED BATHROOM (#13, WITH 0"-96" TUB ZONE & PLAN LOCATOR) & LAUNDRY (#14)
# ---------------------------------------------------------------------------
def svg_e09_bath_and_laundry_measured() -> str:
    W, H = 780, 260
    s = 1.72
    fy = 208.0

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Measured Bathroom West wall, East wall T1 options, Bathroom ceiling/switch plan locator, and Laundry Closet elevation")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # --- Panel 1: Bathroom West Vanity Wall (Facing West: South 0" left, North 88" right) ---
    bx0 = 50.0
    bw = 88.0 * s  # 161.9 px -> x=[50..211.9]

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

    # Prohibited 36" Tub Zone (20..56" N, 0" FLOOR TO 96" FRAME TOP per 2025 CEC 406.9(C))
    o.append(f'<rect x="{BX(20):.1f}" y="{Y(96):.1f}" width="{36*s:.1f}" height="{96*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3" stroke-dasharray="4 2"/>')
    o.append(txt(BX(38), Y(86), "36″ tub zone", fs=10.2, fw=750, fill=RUST))

    # Safe zone south of 20" N (6..13" N x 46..50" AFF, target 10" N, 48" AFF)
    o.append(f'<rect x="{BX(6):.1f}" y="{Y(50):.1f}" width="{7*s:.1f}" height="{4*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.2"/>')
    o.append(outlet_sym(BX(9.5), Y(48), TEAL, True))

    # B19 Arched Medicine Cabinet
    o.append(f'<rect x="{BX(14.88):.1f}" y="{Y(73.62):.1f}" width="{15.75*s:.1f}" height="{23.62*s:.1f}" rx="12" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}" stroke-width="1.5"/>')
    o.append(txt(BX(22.75), Y(59), "B19", fs=10.5, fw=800, fill=TEAL_DARK, halo=False))

    for st_s, slb in [(7.5, "B20-R"), (38.0, "B20-L")]:
        o.append(f'<circle cx="{BX(st_s):.1f}" cy="{Y(65):.1f}" r="4.5" fill="{TEAL}" stroke="#fff" stroke-width="1.1"/>')
        o.append(txt(BX(st_s), Y(72.5), slb, fs=9.8, fw=800, fill=TEAL_DARK))

    # Separated V1 safe vs old 24 1/2" clash labels (zero touching!)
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

    # --- Panel 2 Top [230..552, y=24..148]: East Wall Toilet T1 Options ---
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

    # --- Panel 2 Bottom [230..552, y=154..268]: Bathroom Plan Locator ---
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

    # --- Panel 3 [568..770]: Laundry Closet East Back Wall (#14, Facing East) ---
    lx0 = 596.0
    lw = 36.25 * s  # 66.7 px -> x=[596..662.7]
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
# E-10: ATTIC GUARD STRIPS, HALLWAY OPTIONS A/B & STAGE 2 LATER CONDUIT-A HOOKUP
# ---------------------------------------------------------------------------
def svg_e10_attic_hall_and_conduit_a() -> str:
    W, H = 780, 294
    o = [svg_open(W, H, "Attic 1x2 wood cable guard strips, Hallway Options A and B, and Stage 2 later Conduit A THHN hookup")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    # Top-Left [10..376, y=10..138]: 1x2 Wood Guard Strips Cross-Section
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

    # Top-Right [386..770, y=10..138]: Hallway Lighting Options A & B (64px wide Light box so text fits cleanly inside!)
    o.append(f'<rect x="386" y="10" width="384" height="128" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(398, 27, "Circuit 8 Hallway lights: both options drawn (OPEN)", fs=12.4, fw=800, anchor="start", halo=False))
    # Option A row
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

    # Option B row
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

    # Bottom Full-Width Strip [10..770, y=146..286]: Stage 2 Later Conduit A Hookup Schematic
    o.append(f'<rect x="10" y="146" width="760" height="140" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 164, "Stage 2 later completion (once Stage 1 is complete and kitchen walls are closed)", fs=12.6, fw=800, anchor="start", halo=False))

    for cy_b, cnm in [(182, "JB-COMMON (11, 12)"), (216, "JB-BATH (13)"), (250, "JB-LAUNDRY (14)")]:
        o.append(f'<rect x="24" y="{cy_b}" width="164" height="25" rx="3" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.6"/>')
        o.append(txt(106, cy_b + 17, cnm, fs=11.6, fw=750, fill=TEAL_DARK, halo=False))
        o.append(f'<line x1="188" y1="{cy_b+12.5}" x2="274" y2="{cy_b+12.5}" stroke="{AMBER}" stroke-width="2.3" stroke-dasharray="5 3" marker-end="url(#arrAmb)"/>')

    o.append(txt(230, 178, "Later 12/2", fs=10.8, fw=750, fill=AMBER))
    o.append(f'<rect x="278" y="178" width="212" height="98" rx="4" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2"/>')
    o.append(txt(384, 198, "JB-CONDUIT-A (71 1/2 cu in)", fs=12.6, fw=800, fill=AMBER, halo=False))
    o.append(txt(384, 216, "4-11/16″ × 2-1/8″ + 1 1/2″ ring", fs=11.5, fw=700, halo=False))
    o.append(txt(384, 234, "8× Wago 221-412 (Romex to THHN)", fs=11.2, fw=650, fill=MUTED, halo=False))
    o.append(txt(384, 252, "2× Wago 221-415 · Fill: 41 1/16", fs=11.2, fw=700, fill=AMBER, halo=False))

    o.append(f'<line x1="490" y1="226" x2="574" y2="226" stroke="{INK}" stroke-width="10"/>')
    o.append(f'<line x1="490" y1="226" x2="574" y2="226" stroke="{PAPER}" stroke-width="6"/>')
    o.append(txt(532, 212, "Conduit A (1″)", fs=11.5, fw=800))
    o.append(txt(532, 246, "9× #12 THHN", fs=11, fw=700, fill=MUTED))

    o.append(f'<rect x="576" y="178" width="180" height="98" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(666, 199, "Dining Subpanel", fs=12.6, fw=800, halo=False))
    o.append(txt(666, 217, "4 hots (2 blk, 2 red)", fs=11.5, fw=650, halo=False))
    o.append(txt(666, 234, "4 whites + 1 green #12", fs=11.5, fw=650, halo=False))
    o.append(txt(666, 254, "Land on Brk 11 to 14", fs=11.8, fw=800, fill=AMBER, halo=False))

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
  font-size: 10.5pt;
  line-height: 1.25;
  color: var(--ink);
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
@media screen {
  html, body { background: #e5eae6; }
  main { max-width: 960px; margin: 0 auto; padding: 18px 14px 36px; }
  .sheet {
    background: var(--paper);
    border-top: 4px solid var(--teal);
    padding: 20px 24px 14px;
    margin-bottom: 22px;
    box-shadow: 0 3px 12px rgba(21, 47, 38, 0.08);
    border-radius: 2px;
  }
}
@media print {
  .sheet {
    background: var(--paper);
    border-top: 3px solid var(--teal);
    padding: 5px 0 0;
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
  font-size: 9.5pt;
  font-weight: 700;
  color: var(--muted);
}
.sheet-badge {
  background: var(--teal);
  color: #ffffff;
  padding: 1px 7px;
  border-radius: 3px;
  font-size: 9.5pt;
  font-weight: 750;
}
h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 16.2pt;
  font-weight: 600;
  line-height: 1.13;
  letter-spacing: -0.015em;
  margin: 3px 0 2px;
  color: var(--ink);
}
h2 {
  font-size: 10.6pt;
  font-weight: 750;
  line-height: 1.18;
  margin: 4px 0 2px;
  color: var(--teal-dark);
}
p { margin: 2.5px 0; }
.intro {
  font-size: 9.9pt;
  color: var(--muted);
  margin: 0 0 4px;
}
figure {
  margin: 3px 0 5px;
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
figcaption {
  font-size: 9.5pt;
  color: var(--muted);
  margin-top: 2px;
  line-height: 1.22;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 3px 0;
  font-size: 9.9pt;
  line-height: 1.18;
}
th, td {
  text-align: left;
  padding: 2.2px 4.5px;
  vertical-align: top;
  border-bottom: 1px solid var(--line);
}
.dir-table {
  table-layout: fixed;
  font-size: 9.1pt;
  line-height: 1.11;
}
.dir-table th, .dir-table td {
  padding: 1.3px 3.5px;
}
.compact-table {
  font-size: 9.4pt;
  line-height: 1.13;
}
.compact-table th, .compact-table td {
  padding: 1.5px 3.5px;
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
  gap: 10px;
  align-items: start;
}
@media (max-width: 640px) {
  .two { grid-template-columns: 1fr; }
  .sheet { padding: 14px 10px; }
}
.callout {
  padding: 4px 8px;
  margin: 4px 0;
  border-radius: 4px;
  border-left: 4px solid var(--teal);
  background: var(--soft);
  font-size: 9.8pt;
  line-height: 1.2;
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
  margin: 2px 0 3px;
  padding-left: 17px;
}
li { margin-bottom: 1.8px; }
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
  font-size: 8.9pt;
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
  font-size: 8.9pt;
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
  margin-top: 5px;
  padding-top: 3px;
  font-size: 9.5pt;
  color: var(--muted);
}
"""


def sheet_wrap(code: str, idx: int, total: int, title: str, intro: str, body: str) -> str:
    return f"""<section class="sheet canvas-page" id="{esc(code)}">
  <div class="kicker">
    <span>1231 11th Ave · Unit 4 Electrical · Builder Plan</span>
    <span><span class="sheet-badge">{esc(code)}</span> &nbsp; Rev R14 · Issued 10 Dec 2026</span>
  </div>
  <h1>{esc(title)}</h1>
  <p class="intro">{intro}</p>
  {body}
  <footer>
    <span>Unit 4 Electrical · Builder Plan · Rev R14</span>
    <span>Sheet {esc(code)} · Page {idx} of {total}</span>
  </footer>
</section>"""


def build_html() -> str:
    total = 12
    sheets: list[str] = []

    # ---------------- E-01: Whole-Unit Architectural Plan & Sheet Index ----------------
    b1 = f"""
    <figure>
      {svg_e01_unit_plan()}
      <figcaption>Architectural floor plan from above (North up, equal horizontal and vertical scale). Every room arrow traces a physical cable hop from one box up into the attic, across the joists, and down into the next box — never a mid-air splice or horizontal trench in closed plaster.</figcaption>
    </figure>
    <div class="two">
      <div class="callout hold">
        <strong>Active holds &amp; bare-subfloor datum (+t):</strong>
        <ul>
          <li><strong>Feeder &amp; side notches (Hold):</strong> 80 A feeder (#4 Cu in 1″ EMT) north-side panel notch and wall closure stay on hold pending PG&amp;E/breaker check. Coil labelled Stage 1 cables beside the bay; never enter through the panel back.</li>
          <li><strong>Stage 2 separation:</strong> Leave circuits 11 to 14 disconnected from the panel and all four EMT conduits empty now.</li>
          <li><strong>Door 4 hatch (Hold) &amp; floor datum:</strong> Mark out 24″ × 36″ hatch only (no joist cut yet). Add finish build-up <strong>+t (~3/4″)</strong> off bare subfloor in Kitchen and Laundry; Bathroom reads off laid tile and closed-plaster trim bands read off existing 9 1/2″ baseboard.</li>
        </ul>
      </div>
      <div>
        <table>
          <thead><tr><th>Sheet</th><th>Scope in this Builder set</th><th>Circuits</th></tr></thead>
          <tbody>
            <tr><td><strong>E-02, E-03</strong></td><td>Dining Subpanel knockouts, 4 conduits &amp; 1–20 directory</td><td>1 to 20</td></tr>
            <tr><td><strong>E-04, E-05</strong></td><td>Stage 1 Kitchen East fridge wall &amp; South sink wall</td><td>1, 2A, 3, 4, 5</td></tr>
            <tr><td><strong>E-06</strong></td><td>Stage 1 Kitchen West range wall &amp; kitchen lights</td><td>2B, 6, 7, 8</td></tr>
            <tr><td><strong>E-07, E-08</strong></td><td>Stage 2 room daisy chains &amp; 4″ horizontal trim band</td><td>11, 12</td></tr>
            <tr><td><strong>E-09, E-10</strong></td><td>Stage 2 Bath, Laundry, room lights, attic boxes &amp; THHN</td><td>13, 14, 8</td></tr>
            <tr><td><strong>E-11, E-12</strong></td><td>Open owner options, OEM manuals, takeoff &amp; checklist</td><td>All</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-01", 1, total,
        "E-01 · Whole-unit electrical floor plan, stages and sheet index",
        "Twelve-sheet Builder reference for Stage 1 kitchen rough-in, the 20-space Dining Subpanel, four above-panel EMT conduits, bonded metal attic boxes, and Stage 2 room circuits.",
        b1,
    ))

    # ---------------- E-02: Dining Subpanel Front Map, Knockouts & Conduit Boxes ----------------
    rows_e02 = [
        ("Bottom (5 knockouts)", "Circuits 1, 2A, 3, 4, 5", "Five 1/2″ knockouts with listed plastic snap-in NM connectors into open stud bay", "5 NM"),
        ("Top, north edge (1″ from N)", "Bundle: 2B, 6, 7", "Beside north stud; one 3/4″ connector listed for three NM-B cables (or two adjacent)", "1 NM"),
        ("Top, north-outer (1 1/4″ from N)", "Conduit D (1″ EMT)", "Empty spare straight up to JB-CONDUIT-D (4-11/16″ metal, 42 cu in), insulated throat + pull string", "1 EMT"),
        ("Top, north-inner (2 1/2″ from N)", "Circuit 8 lights", "1/2″–3/4″ knockout routing past Box D into Kitchen Light Box (4-11/16″ metal, 42 cu in) at north end", "1 NM"),
        ("Top, center (7 1/8″)", "Conduit B (1 1/4″ EMT)", "Empty straight run to JB-CONDUIT-B (6×6×4 metal, 144 cu in) for future 240 V range", "1 EMT"),
        ("Top, south-ctr (2 5/8″ from S)", "Conduit C (1 1/4″ EMT)", "Empty spare to JB-CONDUIT-C (6×6×4 metal, 144 cu in, set higher to clear Box B)", "1 EMT"),
        ("Top, south edge (1″ from S)", "Circuits 9 and 10", "Two 1/2″–3/4″ knockouts beside south stud reserved for HVAC contractor", "HVAC"),
        ("South side (2 5/8″ down)", "Conduit A (1″ EMT)", "1 1/4″–1″ reducing washers, centered 1 3/8″ hole in south stud, 90° up to JB-CONDUIT-A", "1 EMT"),
        ("North side", "80 A main feeder", "80 A (#4 AWG Cu hots/neutral, #8 EGC in 1″ EMT); side notch on hold", "Hold"),
    ]
    tr_e02 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(w)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(d)}</td><td class='nowrap'>{esc(n)}</td></tr>"
        for w, c, d, n in rows_e02
    )
    b2 = f"""
    <figure>
      {svg_e02_panel_and_conduits()}
      <figcaption>Eaton BRP20L125G (125 A main-lug loadcenter, cover BRPX2A20L1F, scaled from Eaton CA08100002E p. 33 — tape-check physical knockouts before boring top plate). Keep 30″ W × 36″ D × 78″ H clear working space in front (SFEC 110.26(A)); top handle ~72 1/2″ AFF (under 79″ limit, CEC 240.24(A)).</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Panel face &amp; offset</th><th>Assigned run</th><th>Connector, stud/plate bore &amp; destination metal box</th><th>Qty</th></tr>
      </thead>
      <tbody>{tr_e02}</tbody>
    </table>
    <div class="callout">
      <strong>Top-plate strapping, fire caulk &amp; 3-cable bundle check:</strong>
      <p>Bore 1 3/4″ top-plate holes for 1 1/4″ EMT (add steel strap across plate face) and 1 3/8″ holes for 1″ EMT; seal every top-plate hole with fire caulk. Top bundle (2B Yellow 12/2 + 6 &amp; 7 White 14/2 totals 6 current-carrying wires at 80%, CEC 334.80) keeps #12 at 24 A (covers 20 A) and #14 at 20 A (covers 15 A).</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-02", 2, total,
        "E-02 · Dining Subpanel knockouts and four above-panel conduits",
        "Measured front layout from the Dining Room (Left: South, Right: North) and the row of five bonded metal boxes on a backer board directly above the subpanel.",
        b2,
    ))

    # ---------------- E-03: Complete 1-20 Breaker Directory (Fits 1 Page Exact!) ----------------
    rows_e03 = [
        ("1", "Counter #1", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Bottom", status_pill("s1", "Stage 1"), "Kitchen east counter: E1 (8″ N) then E2 (45″ N), horiz. 20 A GFCI on LINE"),
        ("2", "Counter #2", "20 A AFCI (BRN120AFCS)", wire_pill("y", "12/2 ×2 Yel."), "2A bot / 2B top", status_pill("s1", "Stage 1"), "Splits in panel (Wago 221-413): 2A south S1, S2 & 2B west W1, W2 (LINE GFCIs)"),
        ("3", "Refrigerator", "20 A Dual-Func. (BRN120A1CS)", wire_pill("y", "Yellow 12/2"), "Bottom", status_pill("s1", "Stage 1"), "Haier QJS15HYRFS: flush 1-gang box at 12″ AFF near north edge (76″ N)"),
        ("4", "Dishwasher", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Yellow 12/2"), "Bot (30″ row)", status_pill("op", "OPEN"), "24″ dishwasher (model not chosen): left under-sink 20 A GFCI on LINE, own neutral"),
        ("5", "Disposal", "15 A AFCI (BRN115AFCS)", wire_pill("w", "White 14/2"), "Bot (30″ row)", status_pill("op", "OPEN"), "Right under-sink 15 A GFCI on LINE (Opt. A air button; Opt. B none)"),
        ("6", "Gas range", "15 A AFCI or Dual-Func. (OPEN)", wire_pill("w", "White 14/2"), "Top N bundle", status_pill("op", "OPEN"), "Viking VGCC5304BSS: outlet inside right base cabinet (no rear range box)"),
        ("7", "Range hood", "15 A AFCI + handle lock", wire_pill("w", "White 14/2"), "Top N bundle", status_pill("s1", "Stage 1"), "Zephyr Savona ZSA-E30AS: hardwired in hood box at 83″–86″ AFF"),
        ("8", "Unit lights", "15 A AFCI (BRN115AFCS)", wire_pill("w", "White 14/2"), "Top N (2 1/2″)", status_pill("s1", "Stg 1 / 2"), "Kitchen main + 1 sink pendant now; Dining, Living, Bed, Hall join light box later"),
        ("9", "Attic furnace", "Per nameplate (HVAC)", wire_pill("g", "HVAC scope"), "Top S (1″)", status_pill("hv", "HVAC"), "Carrier/Bryant 45,000 BTU furnace & disconnect by HVAC contractor"),
        ("10", "Attic outlet", "OPEN: HVAC or crew", wire_pill("g", "OPEN owner"), "Top S (1″)", status_pill("op", "OPEN"), "120 V GFCI service outlet within 25 ft of furnace; attic light by HVAC"),
        ("11", "Rooms A", "20 A AFCI (BRN120AFCS)", wire_pill("t", "#12 THHN later"), "South side A", status_pill("s2", "Stage 2"), "Living (LN-1, LS-W, LS-E) + Bedroom (B3, B1, B2) horiz., capped at JB-COMMON"),
        ("12", "Rooms B", "20 A AFCI (BRN120AFCS)", wire_pill("t", "#12 THHN later"), "South side A", status_pill("s2", "Stage 2"), "Dining (O-1, O-2, O-3; clear West panel wall) + Hall H1, capped at JB-COMMON"),
        ("13", "Bathroom", "20 A thermal-mag (BR120)", wire_pill("t", "#12 THHN later"), "South side A", status_pill("s2", "Stage 2"), "Bathroom outlets, lights & fan (see Sheet E-09), capped at JB-BATH"),
        ("14", "Laundry", "20 A Dual-Func. (BRN120A1CS)", wire_pill("t", "#12 THHN later"), "South side A", status_pill("s2", "Stage 2"), "LG WKG101HVA WashTower 20 A duplex at 18″ AFF back wall, JB-LAUNDRY"),
        ("15, 17", "Spare pair L", "Open 2-pole pair (left)", wire_pill("g", "Conduit B/C/D"), "Top EMT", status_pill("hv", "Spare"), "Left-bank 240 V pair (future 240 V range via Conduit B after 80 A load check)"),
        ("16, 18", "Spare pair R", "Open 2-pole pair (right)", wire_pill("g", "Conduit B/C/D"), "Top EMT", status_pill("hv", "Spare"), "Right-bank 240 V pair grouped at bottom of bus"),
        ("19, 20", "Spares bot.", "Two open single spaces", wire_pill("g", "Conduit B/C/D"), "Top EMT", status_pill("hv", "Spare"), "Bottom spaces (6 open spares 15–20; smoke/CO & low-voltage take no spaces)"),
    ]
    tr_e03 = "".join(
        f"<tr><td class='nowrap'><strong>{sp}</strong></td><td>{esc(nm)}</td>"
        f"<td>{esc(brk)}</td><td>{cab}</td><td>{esc(ex)}</td><td>{st}</td><td>{esc(sv)}</td></tr>"
        for sp, nm, brk, cab, ex, st, sv in rows_e03
    )
    b3 = f"""
    <table class="dir-table">
      <colgroup>
        <col style="width: 6.4%">
        <col style="width: 11.1%">
        <col style="width: 18.7%">
        <col style="width: 13.8%">
        <col style="width: 8.8%">
        <col style="width: 7.7%">
        <col style="width: 33.5%">
      </colgroup>
      <thead>
        <tr><th>Sp.</th><th>Circuit</th><th>Eaton Type BR breaker</th><th>Wire</th><th>Exit</th><th>Stage</th><th>Devices served &amp; protection notes</th></tr>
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
        "Gap-free 1 to 20 schedule: 1 to 8 Stage 1 kitchen & lights, 9 and 10 HVAC, 11 to 14 Stage 2 rooms (via Conduit A THHN later), and 15 to 20 open spares.",
        b3,
    ))

    # ---------------- E-04: Kitchen East Fridge Wall ----------------
    rows_e04 = [
        ("E1", "1 · Counter #1", "8″ N of SE (4″–12″ N range)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic (22 cu in)", "20 A GFCI (GFTR2) on LINE; clears 13″ panel bay, covers corner + 16″ South"),
        ("E2", "1 · Counter #1", "45″ N of SE (32″–52″ N range)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic (22 cu in)", "20 A GFCI on LINE; within 24″ of 56″ N fridge counter edge"),
        ("REF", "3 · Refrigerator", "76″ N of SE (68″–79″ N range)", "12″ AFF (12 3/4″ subfloor)", "Flush 1-gang plastic (not recessed)", "Plain 20 A tamper-resistant outlet; Dual-Function breaker BRN120A1CS"),
    ]
    tr_e04 = "".join(
        f"<tr><td><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e04
    )
    b4 = f"""
    <figure>
      {svg_e04_kitchen_east_full()}
      <figcaption>Kitchen East wall from inside the kitchen, facing east (equal X and Y scale). Measure counter heights from the 36″ counter top (target 8″ above counter at 44″ AFF, allowed 42″–48″ AFF, CEC 210.52(C) limit 20″ above counter).</figcaption>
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
        "E-04 · Stage 1 Kitchen: East fridge wall (Circuits 1 & 3)",
        "Circuits 1 and 3 exit the subpanel bottom and bore level behind the base cabinets (at 34″ and 24″ AFF), keeping 13″–27 1/2″ N × 53″–77″ AFF completely screw-free.",
        b4,
    ))

    # ---------------- E-05: Kitchen South Sink Wall ----------------
    rows_e05 = [
        ("S1", "2A · Counter #2", "30″ W of SE (26″–38″ W max)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic on blocking", "20 A GFCI on LINE; verify ~20″ W insulated pipe & keep 3″ clear"),
        ("S2", "2A · Counter #2", "55″ W of SE (48″–62″ W range)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic on blocking", "20 A GFCI on LINE; within 48″ of S1, clear of window trim"),
        ("DW / GD", "4 & 5 · Sink base", "76″ W of SE (74″–98″ W range)", "15″ AFF (15 3/4″ subfloor; 14″–20″ AFF)", "Deep 2-gang plastic (34 cu in)", "Left: 20 A GFCI (#4 DW); Right: 15 A GFCI (#5 GD); separate neutrals"),
    ]
    tr_e05 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e05
    )
    b5 = f"""
    <figure>
      {svg_e05_kitchen_south_full()}
      <figcaption>Kitchen South sink wall facing south (equal X and Y scale). One 30″ AFF (30 3/4″ subfloor) bored row carries 2A, 4, and 5 around the SE corner. Under the sink, join only the bare grounds of 4 and 5 in one Wago 221-415; hots and neutrals stay separate.</figcaption>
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
        "E-05 · Stage 1 Kitchen: South sink wall & SE corner row (2A, 4 & 5)",
        "Circuit 2 Cable A, Dishwasher 4, and Disposal 5 share the 30″ drilled row through the SE corner; S1 and S2 mount horizontally on new pie-safe blocking.",
        b5,
    ))

    # ---------------- E-06: Kitchen West Range Wall & Lights ----------------
    rows_e06 = [
        ("W1", "2B · Counter #2", "9″ N of S step (4″–14″ N)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic + 1″ tile depth", "20 A GFCI on LINE; drops from bundle, cuts level to W2"),
        ("W2", "2B · Counter #2", "57″ N of S step (52″–62″ N)", "44″ AFF (44 3/4″ subfloor)", "Horiz. 1-gang plastic + 1″ tile depth", "20 A GFCI on LINE; right counter bay beside range"),
        ("RG-1", "6 · Gas range", "56″ N of S step (50″–64″ N)", "16″ AFF (16 3/4″ subfloor; 12″–20″ AFF)", "1-gang plastic on right cabinet back", "Viking VGCC5304BSS 4 ft cord plugs in right base (OPEN A/B prot.)"),
        ("Fut. 240 V", "Conduit B path", "41″ N (clear of 0″–18″ gas bay)", "14″ AFF (14 3/4″ subfloor; 12″–18″ AFF)", "1″ EMT to 4-11/16″ metal box (42 cu in)", "Pull string + blank cover; future stranded THHN via JB-CONDUIT-B"),
        ("HD-1", "7 · Range hood", "33″ ± 2 1/4″ N of S step", "83″–86″ AFF (83 3/4″–86 3/4″ subfloor)", "Existing flush 1-gang set 1″ proud", "Zephyr Savona ZSA-E30AS hardwired + BRLWCS breaker lock"),
        ("SW-ENTRY", "8 · Lights", "6″ West of NE corner", "48″ AFF (48 3/4″ subfloor)", "Deep 2-gang plastic (22 of 34 cu in)", "Two plain dimmers (OPEN); Wago 1× 221-413, 2× 221-415, 2× 221-412"),
        ("KIT-MAIN / PEND", "8 · Lights", "Center & 87″ W × 13″ out", "Ceiling / 68″ AFF shade", "Two 24 cu in ceiling boxes", "Dimmer 1: main light (model not chosen); Dimmer 2: 1 sink pendant"),
    ]
    tr_e06 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e06
    )
    b6 = f"""
    <figure>
      {svg_e06_kitchen_west_lights()}
      <figcaption>Left: West range wall measured North from South step corner (1/2″ drywall meeting 1/2″ HardieBacker 500 behind the 30″ Viking range with no stud shims; left base 0″–18″ N holds gas shutoff, right base holds range outlet). Right: Circuit 8 kitchen lighting pass.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Box</th><th>Circuit</th><th>Station &amp; field window</th><th>Center height (+3/4″ subfloor)</th><th>Box specification</th><th>Appliance / fixture &amp; protection notes</th></tr>
      </thead>
      <tbody>{tr_e06}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-06", 6, total,
        "E-06 · Stage 1 Kitchen: West range wall & kitchen lights (2B, 6, 7 & 8)",
        "The unbroken north-edge attic bundle (2B, 6, 7) drops down the West range wall; Circuit 8 runs as its own lighting pass from the attic light box above the panel.",
        b6,
    ))

    # ---------------- E-07: Stage 2 Breaker 11 (Living & Bedroom) ----------------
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
      <figcaption>Breaker 11 (20 A AFCI BRN120AFCS, Yellow 12/2 Cu NM-B): two attic daisy-chain legs (Bedroom 79 ft, Living 94 ft) capped with Wago 221-412 inside JB-COMMON now. Every new outlet is horizontal in a 20+ cu in plastic old-work box centered 2″ above the existing baseboard top.</figcaption>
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
        "E-07 · Stage 2 Breaker 11: Living Room & Bedroom daisy chains",
        "Six horizontal 20 A tamper-resistant outlets on two box-to-box attic legs from JB-COMMON — each hop rises through the top plate, crosses the joists, and drops down the next bay.",
        b7,
    ))

    # ---------------- E-08: Stage 2 Breaker 12 (Dining & Hallway H1) ----------------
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
      <figcaption>Breaker 12 (20 A AFCI BRN120AFCS, Yellow 12/2 Cu NM-B): Dining leg (O-1 to O-2 to O-3, ~74 ft) and Hallway leg (H1, ~19 ft), both capped with Wago 221-412 inside JB-COMMON during Stage 1.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>ID</th><th>Leg &amp; hop</th><th>Room &amp; wall</th><th>Start station &amp; field window</th><th>Height (existing floor)</th><th>Placement &amp; partition notes</th></tr>
      </thead>
      <tbody>{tr_e08}</tbody>
    </table>
    <div class="callout">
      <strong>Closed lath-and-plaster fishing &amp; unused old openings:</strong>
      <p>Drop a weighted string from a pilot hole in the attic top plate to check for mid-wall blocking; use either attic drill-down (fire-caulking every top-plate hole) or a neat local plaster cutout with patch. Mark unused old outlet holes <strong>patch over</strong> once verified dead.</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-08", 8, total,
        "E-08 · Stage 2 Breaker 12: Dining Room & Hallway H1 daisy chains",
        "Four horizontal 20 A tamper-resistant outlets on two legs from JB-COMMON (three in the Dining Room with the West subpanel wall kept clear, plus Hallway H1 opposite the Bathroom door).",
        b8,
    ))

    # ---------------- E-09: Stage 2 Bathroom (#13) & Laundry (#14) ----------------
    rows_e09 = [
        ("V1", "13 · Home run 1 (18 ft)", "Bath West wall", "10″ N target (6″–13″ N safe zone)", "48″ AFF", "1-gang plastic (22 cu in)", "20 A slim GFCI (GFTR2); feeds BFAN on LOAD (clears 20″–56″ tub zone & B19)"),
        ("BFAN", "13 · From V1 LOAD (14 ft)", "Bath NW ceiling", "12 1/2″ E of W, 15″ S of N", "121 1/2″", "Integral fan j-box", "Panasonic WhisperSense FV-0511VQC1 (motion + humidity)"),
        ("T1", "13 · Home run 2 (22 ft)", "Bath East wall", "73 7/16″ S of tub (68″–78″ S)", "13″ A / 14″ B", "1-gang plastic (2 7/8″ build)", "20 A slim GFCI on LINE (bidet; leg roughed in); Opt. A horiz. / B vert. OPEN"),
        ("BSW", "13 · Home run 3 (16 ft)", "South East pier", "16 5/16″ W of SE (12″–20″ W)", "48″ AFF", "Deep 2-gang plastic (32 cu in)", "Gang 1: Lutron MS-VPS2H (white lead to neutral); Gang 2: B20 switch"),
        ("BLT", "13 · From BSW G1 (16 ft)", "Bath ceiling", "36 1/16″ E of W, 45″ S of N", "121 1/2″", "Southwire MSBFAN (24 cu in)", "Main ceiling fixture (model not chosen yet), switched by MS-VPS2H"),
        ("B20-R / L", "13 · From BSW G2 (26 ft)", "Bath West wall", "7 1/2″ N (R) & 38″ N (L)", "65″ AFF", "Two 4″ round plastic (1 1/2″+ deep)", "AllModern Evelien sconces (R/L facing mirror, 18+ cu in), 4× GE T10 LEDs"),
        ("LAUN", "14 · To JB-LAUNDRY", "Laundry East back", "18 1/8″ S ctr (14″–22″ S)", "18″ AFF (+3/4″)", "Roughed-in 1-gang (stays)", "Plain 20 A tamper-resistant duplex for LG WKG101HVA; BRN120A1CS"),
    ]
    tr_e09 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(d)}</strong></td><td>{esc(c)}</td><td>{esc(w)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for d, c, w, s, h, bx, n in rows_e09
    )
    b9 = f"""
    <figure>
      {svg_e09_bath_and_laundry_measured()}
      <figcaption>Measured interior elevations and Bathroom locator at equal X and Y scale. Circuit 13 (20 A BR120, AFCI-exempt bathroom branch per CEC 210.12(B)) totals 112 ft Yellow 12/2 now across 3 home runs capped in JB-BATH, plus 32 ft later to JB-CONDUIT-A.</figcaption>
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
        "E-09 · Stage 2 Breakers 13 & 14: Bathroom and Laundry elevations",
        "Measured Bathroom West vanity wall (0″–96″ prohibited 36″ tub zone and safe 6″–13″ N V1 zone), East Toilet T1 options, Bath plan locator, and 18″ AFF Laundry outlet.",
        b9,
    ))

    # ---------------- E-10: Attic Metal Boxes, Guard Strips, Room Lights & Conduit A ----------------
    rows_e10 = [
        ("JB-CONDUIT-A", "Above panel (side A)", "4-11/16″×2-1/8″ + 1 1/2″ ring", "71 1/2", "41 1/16", "Empty now; later 4× 12/2 to 8× #12 THHN + #12 EGC", "8× Wago 221-412, 2× 221-415 + #12 jumper"),
        ("JB-CONDUIT-B", "Above panel (ctr B)", "6″×6″×4″ screw-cover metal", "144", "0 (17 1/2)", "Empty w/ pull string; future 240 V range THHN (CEC 314.28 if #4+)", "Pull string (empty spare)"),
        ("JB-CONDUIT-C", "Above panel (S C)", "6″×6″×4″ screw-cover metal", "144", "0", "Empty spare on backer board (mounted higher to clear Box B)", "Pull string (empty spare)"),
        ("JB-CONDUIT-D", "Above panel (N D)", "4-11/16″×2-1/8″ metal", "42", "0", "Empty spare on backer board w/ insulated throat & pull string", "Pull string (empty spare)"),
        ("Kitchen Light Box", "Above panel, N end", "4-11/16″×2-1/8″ metal", "42", "29", "Stage 1: feed + entry 2-gang; Stage 2: +4 room 14/2 feeds", "6× Wago 221-415 (2 bridged/bus)"),
        ("JB-COMMON", "Attic spine (11, 12)", "4-11/16″×2-1/8″ metal", "42", "32 5/8", "4× 12/2 room legs capped now; +2× 12/2 to Box A later", "8× Wago 221-412 now; 4× 221-413 + 2× 221-415"),
        ("JB-BATH", "Above Bath (13)", "4-11/16″×2-1/8″ metal", "42", "22 1/2", "3× 12/2 bath legs (V1, T1, BSW) now; +1× 12/2 later", "6× Wago 221-412 now; 3× 221-415"),
        ("JB-LAUNDRY", "Above Laundry (14)", "4″×2-1/8″ metal (stock)", "30 1/4", "13 1/2", "1× 12/2 WashTower leg capped now; +1× 12/2 later", "2× Wago 221-412 now; 2× 221-412 + 1× 221-413"),
    ]
    tr_e10 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td>{esc(l)}</td><td>{esc(sz)}</td><td class='num'>{esc(cp)}</td><td class='num'><strong>{esc(fl)}</strong></td><td>{esc(cb)}</td><td>{esc(wg)}</td></tr>"
        for b, l, sz, cp, fl, cb, wg in rows_e10
    )
    b10 = f"""
    <figure>
      {svg_e10_attic_hall_and_conduit_a()}
      <figcaption>All eight attic junction boxes are bonded metal (#10-32 green ground screw + pigtail, CEC 314.29 reachable). Eight current-carrying #12 THHN conductors in Conduit A at 70% derating give 21 A (covers 20 A).</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Metal attic box</th><th>Location</th><th>Size</th><th>Cap. (cu in)</th><th>Fill (cu in)</th><th>Cables (CEC 314.16(B), over 4 EGC +1/4)</th><th>Wago 221 lever connectors</th></tr>
      </thead>
      <tbody>{tr_e10}</tbody>
    </table>
    <p><strong>Stage 2 room-light 14/2 re-feeds (Circuit 8):</strong> Dining (~43 ft), Living (~58 ft), Bedroom (~44 ft), and Hallway (~45 ft 14/2 + 36 ft White 14/3 for Opt. A, or ~48 ft 14/2 for Opt. B); neutral at every switch (CEC 404.2(C)), coiled at Kitchen Light Box now.</p>
    """
    sheets.append(sheet_wrap(
        "E-10", 10, total,
        "E-10 · Attic metal box fills, guard strips, room lights & Conduit A",
        "CEC 314.16 volume math for all eight metal boxes, 1×2 wood cable guard strips (CEC 334.23 / 300.4(E)), Hallway switch Options A and B, and later THHN hookup.",
        b10,
    ))

    # ---------------- E-11: Open Owner Choices & Complete Direct OEM Manual Directory ----------------
    open_rows = [
        ("1 · Disposal (Brk 5)", "Opt. A: air button + Badger disposal (1 1/4″ hole); Opt. B: none", "14/2 & right under-sink 15 A GFCI now", "Option A"),
        ("2 · Range protection (6)", "Opt. A: 15 A GFCI in right base + AFCI brk; Opt. B: TR + Dual-Func.", "Right-base box (50″–64″ N) & 14/2 now", "Option A (Viking)"),
        ("3 · Kitchen lights (8)", "2 plain dimmers + main light & 1 pendant (models not chosen yet)", "Entry 34 cu in 2-gang & ceiling boxes now", "Plain sliders; 9″ shade"),
        ("4 · Dishwasher (Brk 4)", "24″ finished-front dishwasher (model not chosen yet)", "20 A 12/2 & left under-sink GFCI now", "Confirm pre-hookup"),
        ("5 · Kitchen N & step walls", "Add outlet on North / Step walls (on 1 or 2), or fixed-cabinet rule", "Settle rule w/ electrician pre-drywall", "Electrician check"),
        ("6 · Attic outlet (Brk 10)", "Opt. A: HVAC contractor installs; Opt. B: our crew runs 12/2 GFCI", "Space 10 & S-top knockout reserved", "Option A (HVAC)"),
        ("7 · Room switches & Hall (8)", "Room dimmers vs switches; Hall Opt. A (2 switches, 14/3) vs B (1)", "Neutral at all switches; 14/3 if Opt. A", "Dimmers; Hall Opt. A"),
        ("8 · Bath T1 & V1 (Brk 13)", "T1 (leg roughed in) Opt. A horiz. 13″ vs B vert. 14″; shift V1 to 6″–13″ N", "Confirm V1 move & T1 box pre-drywall", "T1 Opt. A; V1 at 10″ N"),
        ("9 · Closet low-volt. & hall", "Bedroom closet low-voltage cable; old hallway switch-height box", "Coil low-volt. spare to attic; hold box", "Coil spare; hold box"),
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
            "Hood (#7) & Disp. (#5)",
            "Zephyr Savona ZSA-E30AS & InSinkErator Badger + STS",
            "415 W hardwire 83″–86″ (#7); air button Opt. A",
            f"{mlink('Zephyr-ZSA-E30AS-Installation-Manual.pdf', 'Zephyr PDF')} · {mlink('InSinkErator-Badger-Disposal-Installation-Manual.pdf', 'Badger')} · {mlink('InSinkErator-SinkTop-Air-Switch-STS-Installation-Manual.pdf', 'STS PDF')}",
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
    <h2>Open owner choices (both options carried in full; shared rough-in proceeds now)</h2>
    <table class="compact-table">
      <thead><tr><th>Open item</th><th>Viable options in this set</th><th>Built now either way</th><th>Recommended</th></tr></thead>
      <tbody>{tr_open}</tbody>
    </table>
    <h2>OEM appliance &amp; device manual directory (Dishwasher, Kitchen main &amp; Bath BLT models not chosen yet)</h2>
    <table class="compact-table">
      <thead><tr><th>Role / circuit</th><th>Exact make &amp; model</th><th>Key electrical requirement</th><th>Project library PDFs</th></tr></thead>
      <tbody>{tr_man}</tbody>
    </table>
    <p><strong>Old-panel retirement:</strong> Retire all existing old-panel circuits except the existing <strong>laundry-closet light circuit</strong> (trace before disconnecting live feeds). Two 10-year Kidde P3010CU alarms (one on existing alarm wire, one battery) and the bedroom-closet low-voltage cable take no subpanel spaces.</p>
    """
    sheets.append(sheet_wrap(
        "E-11", 11, total,
        "E-11 · Open owner choices and OEM appliance manual directory",
        "Every open decision carries both options so rough-in never stalls; every named appliance, fixture, breaker, and box links directly to its verified manual PDF.",
        b11,
    ))

    # ---------------- E-12: Whole-Unit Takeoff & Pre-Close Checklist ----------------
    takeoff = [
        ("Yellow 12/2 Cu NM-B", "Stage 1 kitchen (1, 2A, 2B, 3, 4) + Stage 2 rooms (11, 12, 13, 14 + later Box A links)", "~215 ft Stg 1 + ~440 ft Stg 2"),
        ("White 14/2 & 14/3 NM-B", "Kitchen (5, 6, 7, 8: ~165 ft) + Stage 2 room lights (~190 ft 14/2) + Hall Opt. A (36 ft 14/3)", "~355 ft 14/2 · 36 ft 14/3"),
        ("#12 THHN (Stage 2 later)", "Conduit A pulls from JB-CONDUIT-A to panel: 4 hots (2 blk, 2 red), 4 whites, 1 green", "9 × 10 ft stranded/solid Cu"),
        ("EMT conduits & fittings", "3× 10 ft of 1″ EMT (Conduits A, D + future range wall drop), 2× 10 ft of 1 1/4″ EMT (B, C), 1″ 90° elbow, couplings, insulated connectors, straps, 1 1/4″–1″ reducing washers, pull strings", "5 EMT sticks + fitting kit"),
        ("Bonded metal boxes", "2× 6×6×4 screw-cover (B, C); 6× 4-11/16″×2-1/8″ + covers (A, D, Light, Common, Bath + future range wall box); 1× 1 1/2″ ring (A); 1× 4″×2-1/8″ (stock, Laundry); ground screws; backer board", "8 attic + 1 wall metal + ring"),
        ("Plastic wall/ceiling boxes", "20–22+ cu in 1-gang boxes for feed-throughs & slim GFCIs (Southwire MSB1G 18 1/2 cu in on 1-cable ends only), 3× deep 2-gang (32–34 cu in), 2× 4″ round plastic sconce (1 1/2″+ deep), MSBFAN 24 cu in ceiling boxes, snap-in connectors", "~23× 1-gang · 3× 2-gang · 9× round"),
        ("Eaton BR pigtail breakers", "BRP20L125G on site; 5–6× BRN120AFCS, 3–4× BRN115AFCS, 2–3× BRN120A1CS/115A1CS (coiled white pigtails to neutral bar), 1× BR120 (#13), 1× BRLWCS handle lock (#7)", "12–13 owner breakers + lock"),
        ("Devices, Wagos & guards", "9–10× 20 A GFTR2, 1–2× 15 A GFTR1, 12× 20 A TR, 0–1× 15 A TR (#6 Opt. B), MS-VPS2H, plain switches/dimmers, 2× Kidde P3010CU; Wago ~34× 221-412, 10× 221-413, 18× 221-415; 1/16″ steel plates, fire caulk, 1×2 wood strips", "Verify onsite stock first"),
    ]
    tr_to = "".join(
        f"<tr><td class='nowrap'><strong>{esc(k)}</strong></td><td>{esc(d)}</td><td class='nowrap'><strong>{esc(q)}</strong></td></tr>"
        for k, d, q in takeoff
    )
    b12 = f"""
    <h2>Consolidated rough-in materials takeoff (check stock on site before ordering)</h2>
    <table class="compact-table">
      <thead><tr><th>Category</th><th>Specification &amp; circuit allocation</th><th>Planned quantity</th></tr></thead>
      <tbody>{tr_to}</tbody>
    </table>
    <div class="two">
      <div class="callout">
        <strong>Pre-close check — Stage 1 &amp; open walls:</strong>
        <ul>
          <li>Subfloor build-up <strong>+t (~3/4″)</strong> confirmed on Kitchen &amp; Laundry boxes; Bathroom read off laid tile.</li>
          <li>East <strong>13″–27 1/2″ N × 53″–77″ AFF</strong> screw-free; E1 in 4″–12″ N; 1/16″ steel plates above 77″.</li>
          <li>Conduits <strong>A, B, C, D</strong> in bonded metal boxes w/ pull strings, empty now; top plate fire-caulked.</li>
          <li>BRN coiled white pigtails on isolated neutral bar; under-sink 4 &amp; 5 neutrals separate; range box in right base.</li>
        </ul>
      </div>
      <div class="callout">
        <strong>Pre-close check — Stage 2, attic &amp; records:</strong>
        <ul>
          <li>Stage 2 conductors (11–14 &amp; room lights) capped w/ Wago 221-412 in metal attic boxes; nothing for 11–14 in panel now.</li>
          <li>1×2 wood guard strips screwed to joists only within 6 ft of hatch, walkway, and boxes.</li>
          <li>Bath V1 in 6″–13″ N safe zone clear of 36″ tub zone &amp; mirror cabinet (B19); MS-VPS2H neutral at BSW; closet low-voltage routed before drywall.</li>
          <li>18″ panel tails, 8″ box tails, both ends tagged; record open-wall tape measurements (photos requested).</li>
        </ul>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-12", 12, total,
        "E-12 · Whole-unit materials takeoff and pre-close checklist",
        "Consolidated rough-in quantities across Stages 1 and 2 (verify onsite inventory before purchasing) and open-wall verification gates before drywall.",
        b12,
    ))

    body_html = "\n".join(sheets)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Unit 4 Electrical · Builder Plan (Rev R14 · EN)</title>
  <style>{CSS}</style>
</head>
<body data-page-fill="natural">
  <main class="document-flow">
    {body_html}
  </main>
</body>
</html>
"""


def main() -> None:
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(), encoding="utf-8")
    print(f"Wrote {OUT_HTML} ({OUT_HTML.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
