#!/usr/bin/env python3
"""Rev R14 (v3 lockstep Spanish edition) Builder Master Sheet Set for 1231 11th Ave Unit 4 Electrical (ES).

100% single-language Mexican construction Spanish counterpart to build_electrical_master_r14_v3.py
(`7536e067cee4d8c3`), preserving identical SVG geometry, rulers, fractions, box fills, and 22 OEM manual links.
"""
from __future__ import annotations

import html
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT_HTML = REPO_ROOT / "documents" / "electrical" / "2026-12-10_U4_Electrical_Master-Sheets_RevR14_ES.html"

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
# E-01: PLANTA ARQUITECTÓNICA ELÉCTRICA DE TODA LA UNIDAD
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

    g: list[str] = [svg_open(W, H, "Planta eléctrica arquitectónica de la Unidad 4 a escala horizontal y vertical igual, Norte arriba")]
    lbl: list[str] = []
    g.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    rooms = [
        ([(72, 38), (147, 38), (147, 108), (72, 108)], "#f1f3f2", GREY, 1.4, "4 2"),  # Descanso
        ([(31.5, 108), (147, 108), (147, 234), (0, 234), (0, 174), (31.5, 174)], "#eef7f4", INK, 2.2, ""),  # Cocina
        ([(207, 0), (279.125, 0), (279.125, 88), (207, 88)], "#f4faf7", INK, 2.2, ""),  # Baño
        ([(279.125, 5.4), (315.4, 5.4), (315.4, 88), (279.125, 88)], "#f6f5fa", INK, 2.2, ""),  # Lavandería
        ([(315.4, 0), (437.525, 0), (474, 34), (474, 96), (437.525, 136), (352, 136), (352, 88), (315.4, 88)], PAPER, INK, 2.2, ""),  # Recámara
        ([(315.4, 0), (338.025, 0), (338.025, 82.3125), (315.4, 82.3125)], "#fbf6ea", WOOD_LINE, 1.4, "3 2"),  # Clóset
        ([(147, 58), (207, 58), (207, 88), (352.4, 88), (352.4, 142), (147, 142)], "#f9fbfa", INK, 2.0, ""),  # Pasillo
        ([(147, 142), (293.7, 142), (293.7, 297.75), (147, 297.75)], PAPER, INK, 2.2, ""),  # Comedor
        ([(293.7, 142), (473.4, 142), (508, 178), (508, 258), (473.4, 297.75), (293.7, 297.75)], PAPER, INK, 2.2, ""),  # Sala
    ]
    for poly, fill, stroke, sw, dash in rooms:
        da = f' stroke-dasharray="{dash}"' if dash else ""
        g.append(f'<polygon points="{pts(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    g.append(f'<rect x="{X(35):.1f}" y="{Y(210):.1f}" width="{112*s:.1f}" height="{24*s:.1f}" fill="#e2ece8" stroke="{LINE}"/>')
    g.append(f'<rect x="{X(123):.1f}" y="{Y(150):.1f}" width="{24*s:.1f}" height="{84*s:.1f}" fill="#e2ece8" stroke="{LINE}"/>')
    g.append(f'<rect x="{X(121):.1f}" y="{Y(148):.1f}" width="{26*s:.1f}" height="{30*s:.1f}" fill="#d5e0dc" stroke="{METAL_LINE}"/>')
    g.append(f'<rect x="{X(31.5):.1f}" y="{Y(126):.1f}" width="{25*s:.1f}" height="{30*s:.1f}" fill="#d5e0dc" stroke="{METAL_LINE}"/>')
    # Vitrina Sur Comedor
    g.append(f'<rect x="{X(192):.1f}" y="{Y(279):.1f}" width="{60*s:.1f}" height="{18.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    lbl.append(txt(X(222), Y(291), "Vitrina", fs=10.5, fw=700, fill=WOOD_LINE, halo=False))
    # Chimenea Sur Sala
    g.append(f'<rect x="{X(382):.1f}" y="{Y(281):.1f}" width="{34*s:.1f}" height="{16.75*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    lbl.append(txt(X(399), Y(292), "Chim.", fs=10.2, fw=700, fill=WOOD_LINE, halo=False))
    # Cavidad puerta corrediza sin cajas
    g.append(f'<rect x="{X(289.5):.1f}" y="{Y(246):.1f}" width="{8*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.2"/>')
    # Tina Norte Baño
    g.append(f'<rect x="{X(207):.1f}" y="{Y(0):.1f}" width="{72.1*s:.1f}" height="{28*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.2"/>')
    lbl.append(txt(X(243), Y(18), "Tina", fs=10.5, fw=650, fill="#355861", halo=False))
    # Torre de lavado
    g.append(f'<rect x="{X(284):.1f}" y="{Y(8):.1f}" width="{27*s:.1f}" height="{28*s:.1f}" fill="#e4e7ee" stroke="{METAL_LINE}" stroke-dasharray="3 2"/>')
    # Escotilla, pasillo OSB 24" y calefactor en ático
    g.append(f'<polyline points="{pts([(112, 74), (168, 74), (168, 232)])}" fill="none" stroke="#cdb688" stroke-width="8" stroke-linecap="square" opacity="0.4"/>')
    g.append(f'<rect x="{X(100):.1f}" y="{Y(56):.1f}" width="{24*s:.1f}" height="{36*s:.1f}" fill="{RUST_SOFT}" stroke="{RUST}" stroke-width="1.6" stroke-dasharray="4 2"/>')
    g.append(f'<rect x="{X(154):.1f}" y="{Y(242):.1f}" width="{28*s:.1f}" height="{26*s:.1f}" fill="#ece9f2" stroke="{METAL_LINE}" stroke-width="1.2" stroke-dasharray="3 2"/>')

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

    # Troncal Etapa 2 en ático
    g.append(f'<polyline points="{pts([(285, 142), (156, 142), (156, 218)])}" fill="none" stroke="{AMBER}" stroke-width="2.4" stroke-dasharray="6 4" marker-end="url(#arrAmb)"/>')
    g.append(f'<polyline points="{pts([(264, 34), (264, 142)])}" fill="none" stroke="{AMBER}" stroke-width="1.9" stroke-dasharray="5 3"/>')
    g.append(f'<polyline points="{pts([(297, 78), (297, 142)])}" fill="none" stroke="{AMBER}" stroke-width="1.9" stroke-dasharray="5 3"/>')

    # Circuito 11A (Recámara)
    g.append(f'<polyline points="{pts([(291, 140), (291, 126), (395, 126), (395, 132)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(389, 132), (389, 102), (358, 102), (358, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(364, 7), (364, 18), (424, 18), (424, 9)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuito 11B (Sala)
    g.append(f'<polyline points="{pts([(291, 146), (291, 158), (412, 158), (412, 148)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(406, 148), (406, 172), (336, 172), (336, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')
    g.append(f'<polyline points="{pts([(348, 293), (348, 270), (453, 270), (453, 291)])}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.0" marker-end="url(#arrBlue)"/>')

    # Circuito 12A (Comedor)
    g.append(f'<polyline points="{pts([(279, 146), (279, 158), (252, 158), (252, 148)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(246, 148), (246, 172), (188, 172), (188, 272), (170, 272), (170, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    g.append(f'<polyline points="{pts([(176, 293), (176, 276), (270, 276), (270, 291)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')
    # Circuito 12B (Pasillo H1)
    g.append(f'<polyline points="{pts([(279, 138), (279, 126), (236, 126), (236, 135)])}" fill="none" stroke="{PURPLE_RUN}" stroke-width="2.0" marker-end="url(#arrPurp)"/>')

    # Circuito 13 Baño y 14 Lavandería
    g.append(f'<polyline points="{pts([(258, 34), (212, 34), (212, 46)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(270, 34), (276, 34), (276, 73)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(264, 40), (264, 83)])}" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(297, 72), (312, 72), (312, 22)])}" fill="none" stroke="{TEAL}" stroke-width="1.9" marker-end="url(#arrTeal)"/>')

    # Etapa 1 Cocina
    g.append(f'<polyline points="{pts([(144, 214), (138, 214), (138, 224), (144, 224)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 210), (138, 210), (138, 156), (144, 156)])}" fill="none" stroke="{TEAL}" stroke-width="2.1"/>')
    g.append(f'<polyline points="{pts([(144, 220), (135, 220), (135, 231), (71, 231)])}" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    g.append(f'<polyline points="{pts([(144, 202), (132, 202), (132, 140), (36, 140)])}" fill="none" stroke="{TEAL}" stroke-width="2.1" stroke-dasharray="6 3" marker-end="url(#arrTeal)"/>')

    for kx, ky, hz in [(145, 224, False), (145, 189, False), (145, 156, False), (117, 232, True), (92, 232, True), (71, 232, True), (33, 165, False), (33, 117, False), (33, 124, False)]:
        g.append(outlet_sym(X(kx), Y(ky), TEAL, hz))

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

    g.append(f'<rect x="{X(144):.1f}" y="{Y(203):.1f}" width="7" height="24" fill="{RUST}" stroke="#ffffff" stroke-width="1.2"/>')
    for jx, jy in [(156, 194), (156, 222), (285, 142), (264, 34), (297, 75)]:
        g.append(jbox_sym(X(jx), Y(jy), 11.5))

    g.append(f'<line x1="{X(143):.1f}" y1="{Y(222):.1f}" x2="{X(108):.1f}" y2="{Y(254):.1f}" stroke="{RUST}" stroke-width="1.3"/>')
    g.append(f'<line x1="{X(152):.1f}" y1="{Y(225):.1f}" x2="{X(116):.1f}" y2="{Y(274):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(154):.1f}" y1="{Y(256):.1f}" x2="{X(122):.1f}" y2="{Y(293):.1f}" stroke="{METAL_LINE}" stroke-width="1.1" stroke-dasharray="2 2"/>')
    g.append(f'<line x1="{X(285):.1f}" y1="{Y(136):.1f}" x2="{X(298):.1f}" y2="{Y(112):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(258):.1f}" y1="{Y(31):.1f}" x2="{X(202):.1f}" y2="{Y(18):.1f}" stroke="{AMBER}" stroke-width="1.2"/>')
    g.append(f'<line x1="{X(297):.1f}" y1="{Y(69):.1f}" x2="{X(297):.1f}" y2="{Y(-4):.1f}" stroke="{AMBER}" stroke-width="1.2" stroke-dasharray="2 2"/>')

    lbl.append(txt(X(110), Y(49), "Descanso", fs=11.5, fw=650, fill=MUTED))
    lbl.append(txt(X(110), Y(101), "Escotilla 24×36 (pausa)", fs=10.5, fw=750, fill=RUST))
    lbl.append(txt(X(78), Y(178), "Cocina", fs=13.5, fw=800, fill=TEAL_DARK))
    lbl.append(txt(X(78), Y(193), "Etapa 1 (#1–#8)", fs=11, fw=700, fill=TEAL_DARK))
    lbl.append(txt(X(236), Y(66), "Baño #13", fs=11.5, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(50), "Lavand.", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(296), Y(62), "(#14)", fs=10.2, fw=750, fill=TEAL_DARK))
    lbl.append(txt(X(182), Y(114), "Pasillo", fs=12, fw=700))

    lbl.append(txt(X(416), Y(52), "Recámara", fs=13.5, fw=800))
    lbl.append(txt(X(416), Y(67), "Ramal 11A: B3 a B1, B2", fs=10.6, fw=700, fill=BLUE_RUN))

    lbl.append(txt(X(241), Y(206), "Comedor", fs=13.5, fw=800))
    lbl.append(txt(X(241), Y(221), "Ramal 12A: O-1 a O-2, O-3", fs=10.4, fw=700, fill=PURPLE_RUN))

    lbl.append(txt(X(424), Y(210), "Sala", fs=13.5, fw=800))
    lbl.append(txt(X(424), Y(225), "Ramal 11B: LN-1 a LS-W, LS-E", fs=10.6, fw=700, fill=BLUE_RUN))

    lbl.append(txt(X(104), Y(257), "Subtablero Comedor", fs=11.0, fw=800, fill=RUST, anchor="end"))
    lbl.append(txt(X(112), Y(277), "Cajas A–D y Luz (#8)", fs=10.6, fw=750, fill=AMBER, anchor="end"))
    lbl.append(txt(X(118), Y(296), "Calefactor arriba (#9)", fs=10.4, fw=650, fill=MUTED, anchor="end"))

    lbl.append(txt(X(300), Y(111), "Caja JB-COMMON", fs=10.6, fw=800, fill=AMBER, anchor="start"))
    lbl.append(txt(X(199), Y(18), "Caja JB-BATH", fs=10.6, fw=800, fill=AMBER, anchor="end"))
    lbl.append(txt(X(297), Y(-8), "Caja JB-LAUNDRY", fs=10.4, fw=800, fill=AMBER))

    g.append('<g id="plan-labels">')
    g.extend(lbl)
    g.append("</g>")

    g.append(f'<rect x="584" y="12" width="188" height="366" rx="4" fill="{PAPER}" stroke="{LINE}" stroke-width="1.4"/>')
    g.append(f'<polygon points="756,20 750,36 762,36" fill="{INK}"/>')
    g.append(txt(756, 49, "N", fs=12, fw=800, halo=False))
    g.append(txt(596, 31, "Clave de circuitos", fs=12.6, fw=800, anchor="start", halo=False))
    g.append(txt(596, 46, "Escala X e Y igual", fs=10.8, fw=600, fill=MUTED, anchor="start", halo=False))

    leg_lines = [
        (70, TEAL, "", "arrTeal", "Etapa 1 cocina (1–8)"),
        (92, BLUE_RUN, "", "arrBlue", "Pastilla 11 saltos (6)"),
        (114, PURPLE_RUN, "", "arrPurp", "Pastilla 12 saltos (4)"),
        (136, TEAL, "", "arrTeal", "Past. 13 Baño y 14 Lav."),
        (158, AMBER, "5 3", "arrAmb", "Troncal Etapa 2 desp."),
    ]
    for ly, col, dsh, mk, ltxt in leg_lines:
        da = f' stroke-dasharray="{dsh}"' if dsh else ""
        g.append(f'<line x1="596" y1="{ly-4}" x2="626" y2="{ly-4}" stroke="{col}" stroke-width="2.4"{da} marker-end="url(#{mk})"/>')
        g.append(txt(633, ly, ltxt, fs=11.0, fw=650, anchor="start", halo=False))

    g.append(outlet_sym(606, 178, BLUE_RUN, True))
    g.append(txt(622, 182, "Contacto horiz.", fs=11.0, fw=650, anchor="start", halo=False))
    g.append(jbox_sym(606, 199, 11))
    g.append(txt(622, 203, "Caja metálica ático", fs=11.0, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="214" width="12" height="12" fill="{RUST}"/>')
    g.append(txt(622, 224, "Subtablero Comedor", fs=11.0, fw=650, anchor="start", halo=False))
    g.append(f'<rect x="600" y="235" width="12" height="12" fill="url(#noBoxHatch)" stroke="{RUST}"/>')
    g.append(txt(622, 245, "Puerta corrediza s/caja", fs=10.8, fw=650, anchor="start", halo=False))
    g.append(txt(596, 265, "IDs: B: Recám. · L: Sala", fs=10.5, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(596, 279, "O: Comedor · H: Pasillo", fs=10.5, fw=700, fill=TEAL_DARK, anchor="start", halo=False))

    g.append(f'<line x1="596" y1="290" x2="760" y2="290" stroke="{LINE}"/>')
    g.append(txt(596, 306, "Cómo saltan los ramales:", fs=11.4, fw=800, anchor="start", halo=False))
    g.append(txt(596, 321, "En muros de yeso cerrado", fs=10.6, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 335, "no se ranura horizontal.", fs=10.6, fw=600, fill=MUTED, anchor="start", halo=False))
    g.append(txt(596, 349, "Cada tramo sube al ático,", fs=10.6, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 363, "cruza las vigas y baja", fs=10.6, fw=650, fill=INK, anchor="start", halo=False))
    g.append(txt(596, 376, "a la siguiente caja.", fs=10.6, fw=650, fill=INK, anchor="start", halo=False))

    g.append(f'<rect x="18" y="388" width="754" height="46" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    g.append(f'<line x1="32" y1="414" x2="{32+120*s:.1f}" y2="414" stroke="{INK}" stroke-width="2.4"/>')
    for ft_tick in (0, 5, 10):
        tx = 32 + ft_tick * 12 * s
        g.append(f'<line x1="{tx:.1f}" y1="408" x2="{tx:.1f}" y2="420" stroke="{INK}" stroke-width="1.8"/>')
        g.append(txt(tx, 403, f"{ft_tick} pies", fs=10.4, fw=700, halo=False))
    g.append(txt(196, 407, "Etapa 1 activa ahora: Cocina 1 a 7 + luces de cocina en 8 en Subtablero Comedor (65″ NPT).", fs=10.7, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    g.append(txt(196, 424, "Etapa 2 tapada ahora: 11 y 12 en JB-COMMON, 13 en JB-BATH, 14 en JB-LAUNDRY; 4 tubos vacíos.", fs=10.7, fw=650, fill=INK, anchor="start", halo=False))

    g.append("</svg>")
    return "".join(g)


# ---------------------------------------------------------------------------
# E-02: DISPOSICIÓN FÍSICA DEL SUBTABLERO COMEDOR Y FILA DE TUBOS ARRIBA
# ---------------------------------------------------------------------------
def svg_e02_panel_and_conduits() -> str:
    W, H = 780, 366
    o = [svg_open(W, H, "Alzado frontal medido del Subtablero Comedor con salidas y fila superior de cajas metálicas")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="418" height="346" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 29, "Frente Subtablero Comedor (Viendo al Oeste: Sur izq., Norte der.)", fs=11.8, fw=800, anchor="start", halo=False))

    o.append(f'<rect x="128" y="46" width="12" height="276" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="316" y="46" width="12" height="276" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(txt(122, 320, "Poste sur", fs=11.2, fw=700, fill=WOOD_LINE, anchor="end"))
    o.append(txt(334, 320, "Poste norte", fs=11.2, fw=700, fill=WOOD_LINE, anchor="start"))

    o.append(f'<rect x="142" y="102" width="172" height="192" rx="3" fill="{METAL}" stroke="{INK}" stroke-width="2.2"/>')
    o.append(f'<line x1="228" y1="112" x2="228" y2="284" stroke="{METAL_LINE}" stroke-width="1.2"/>')

    o.append(f'<path d="M142 124 H116 V56" fill="none" stroke="{AMBER}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M142 124 H116 V56" fill="none" stroke="{AMBER_SOFT}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(txt(116, 48, "A 1″", fs=11.8, fw=800, fill=AMBER))

    for hy, hlab, lx2 in [
        (102, "76″ sup.", 108),
        (134, "72 1/2″ past.", 142),
        (198, "65″ centro", 142),
        (294, "54″ inf.", 142),
    ]:
        o.append(f'<line x1="103" y1="{hy}" x2="{lx2}" y2="{hy}" stroke="{MUTED}" stroke-dasharray="2 2"/>')
        o.append(txt(100, hy + 4, hlab, fs=10.3, fw=650, fill=MUTED, anchor="end", halo=False))
    o.append(txt(20, 345, "(NPT: piso Comedor)", fs=10.0, fw=600, fill=MUTED, anchor="start", halo=False))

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
    o.append(txt(334, 66, "Atado 2B,6,7", fs=11.0, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(334, 80, "(1″ del N)", fs=10.6, fw=600, fill=MUTED, anchor="start"))

    o.append(f'<path d="M314 128 H348" fill="none" stroke="{RUST}" stroke-width="5.5" stroke-dasharray="4 3"/>')
    o.append(txt(334, 146, "Alim. 80 A", fs=11.6, fw=800, fill=RUST, anchor="start"))
    o.append(txt(334, 160, "#4 Cu (pausa)", fs=10.6, fw=650, fill=MUTED, anchor="start"))
    o.append(txt(334, 188, "14 5/16″ A", fs=11.2, fw=700, anchor="start"))
    o.append(txt(334, 203, "21 1/8″ Al", fs=11.2, fw=700, anchor="start"))
    o.append(txt(334, 218, "3 13/16″ F", fs=11.2, fw=700, anchor="start"))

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

    o.append(f'<rect x="438" y="10" width="332" height="346" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(450, 29, "Tablero de respaldo en ático sobre subtablero", fs=12.0, fw=800, anchor="start", halo=False))

    o.append(f'<rect x="452" y="44" width="304" height="10" fill="#d9c6a0" stroke="{WOOD_LINE}"/>')
    o.append(txt(604, 67, "Mín. 1 1/2″ bajo cubierta (sin tornillos al techo)", fs=11.0, fw=700, fill=RUST, halo=False))
    o.append(f'<rect x="452" y="78" width="304" height="122" fill="{WOOD}" stroke="{WOOD_LINE}" stroke-width="1.3"/>')
    o.append(f'<rect x="452" y="214" width="304" height="15" fill="#dfc99f" stroke="{WOOD_LINE}" stroke-width="1.3"/>')

    o.append(f'<rect x="518" y="250" width="154" height="42" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.7"/>')
    o.append(txt(595, 275, "Tope Subtablero Comedor", fs=11.2, fw=750, halo=False))

    o.append(f'<path d="M518 270 H480 V182" fill="none" stroke="{AMBER}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M518 270 H480 V182" fill="none" stroke="{AMBER_SOFT}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<rect x="456" y="134" width="48" height="48" rx="2" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2"/>')
    o.append(txt(480, 156, "Caja A", fs=11.4, fw=800, fill=AMBER, halo=False))
    o.append(txt(480, 171, "+ext.", fs=10.6, fw=700, fill=AMBER, halo=False))

    o.append(f'<rect x="544" y="146" width="11" height="104" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="520" y="86" width="60" height="60" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(550, 115, "Caja C", fs=11.6, fw=800, halo=False))
    o.append(txt(550, 131, "6×6×4", fs=10.8, fw=650, halo=False))

    o.append(f'<rect x="594" y="188" width="11" height="62" fill="{PAPER}" stroke="{TEAL_DARK}" stroke-width="1.5"/>')
    o.append(f'<rect x="570" y="128" width="60" height="60" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}" stroke-width="1.8"/>')
    o.append(txt(600, 156, "Caja B", fs=11.6, fw=800, fill=TEAL_DARK, halo=False))
    o.append(txt(600, 172, "6×6×4", fs=10.8, fw=650, fill=TEAL_DARK, halo=False))

    o.append(f'<polyline points="636,250 636,195 720,195 720,182" fill="none" stroke="{TEAL}" stroke-width="2.5"/>')
    o.append(f'<rect x="652" y="182" width="9" height="68" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<rect x="636" y="134" width="46" height="48" rx="2" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(659, 162, "Caja D", fs=11.4, fw=800, halo=False))

    o.append(f'<rect x="694" y="134" width="48" height="48" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="2"/>')
    o.append(txt(718, 155, "Caja", fs=11.4, fw=800, fill=TEAL_DARK, halo=False))
    o.append(txt(718, 171, "luz 8", fs=11.2, fw=750, fill=TEAL_DARK, halo=False))

    o.append(txt(756, 241, "Solera sup.", fs=10.4, fw=750, fill=WOOD_LINE, anchor="end", halo=False))
    o.append(txt(756, 254, "(sello ígneo)", fs=10.2, fw=650, fill=WOOD_LINE, anchor="end", halo=False))

    o.append(txt(452, 312, "Caja A: 11–14 THHN después (71 1/2 pulg³)", fs=11.2, fw=700, fill=AMBER, anchor="start", halo=False))
    o.append(txt(452, 328, "Caja B: estufa 240 V futura · C y D: reservas", fs=11.2, fw=650, anchor="start", halo=False))
    o.append(txt(452, 344, "Caja luz: 4-11/16″ metal (6× 14/2 en Etapa 2)", fs=11.2, fw=650, fill=TEAL_DARK, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-03 MINI DIAGRAMA: División Circuito 2 y Neutro en Espiral Eaton BRN
# ---------------------------------------------------------------------------
def svg_e03_split_strip() -> str:
    W, H = 780, 102
    o = [svg_open(W, H, "División interna del Circuito 2 y conexión de neutro en espiral Eaton BRN")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="8" y="8" width="380" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(18, 25, "División Circuito 2 dentro del subtablero (sin caja en ático)", fs=11.5, fw=800, anchor="start", halo=False))
    o.append(f'<rect x="18" y="37" width="62" height="26" rx="3" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(txt(49, 54, "Past. 2", fs=11.2, fw=800, fill=TEAL_DARK, halo=False))
    o.append(f'<rect x="96" y="37" width="84" height="26" rx="3" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.8"/>')
    o.append(txt(138, 54, "Wago 221-413", fs=10.8, fw=800, fill=AMBER, halo=False))
    o.append(f'<line x1="80" y1="50" x2="96" y2="50" stroke="{RUST}" stroke-width="2.6"/>')
    o.append(f'<polyline points="180,44 202,44" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(f'<polyline points="180,57 202,57" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#arrTeal)"/>')
    o.append(txt(208, 47, "2B arriba (con 6, 7) a W1, W2", fs=10.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(208, 62, "2A abajo (fila 30″) a S1, S2", fs=10.4, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(18, 84, "Una cola #12 al borne; neutros en 2º Wago 221-413 al tornillo Load-N.", fs=10.0, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append(f'<rect x="398" y="8" width="374" height="86" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(410, 25, "Aislamiento de neutro y cola blanca Eaton BRN", fs=11.6, fw=800, anchor="start", halo=False))
    o.append(txt(410, 42, "• Tornillo verde de unión RETIRADO (neutros aislados del gabinete).", fs=10.2, fw=650, anchor="start", halo=False))
    o.append(txt(410, 57, "• Pastillas BRN traen cola blanca en espiral: conecte cola a barra", fs=10.2, fw=650, anchor="start", halo=False))
    o.append(txt(418, 71, "aislada de neutros y blanco del circuito al tornillo Load-N.", fs=10.2, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(410, 86, "• (Solo los modelos BRP enganchan directo al riel neutro PON.)", fs=10.0, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-04: ALZADO MEDIDO — MURO ESTE DE COCINA / REFRIGERADOR (1 Y 3)
# ---------------------------------------------------------------------------
def svg_e04_kitchen_east_full() -> str:
    W, H = 780, 404
    s = 2.58
    ox, fy = 66.0, 334.0
    ww = 126.25 * s

    def EX(n_from_se: float) -> float:
        return ox + (126.25 - n_from_se) * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Alzado medido completo del muro Este del refrigerador viendo al Este a escala horizontal y vertical igual")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(ox, 15, "Extremo Norte (126 1/4″)", fs=11.4, fw=750, fill=MUTED, anchor="start"))
    o.append(txt(ox + ww, 15, "Esquina SE (Cinta 0″)", fs=11.4, fw=800, anchor="end"))
    o.append(txt(16, 15, "NPT", fs=10.8, fw=800, fill=MUTED, anchor="start"))

    o.append(f'<rect x="{ox:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    o.append(f'<rect x="{EX(126.25):.1f}" y="{Y(84):.1f}" width="{36.25*s:.1f}" height="{84*s:.1f}" fill="#e6eff1" stroke="#5b7c85" stroke-dasharray="5 3"/>')
    o.append(txt(EX(108), Y(46), "Vano al", fs=11.5, fw=700, fill="#3b5b63"))
    o.append(txt(EX(108), Y(39), "pasillo", fs=11.5, fw=700, fill="#3b5b63"))

    o.append(f'<rect x="{EX(86):.1f}" y="{Y(70):.1f}" width="{30*s:.1f}" height="{70*s:.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(txt(EX(71), Y(50), "Refrig. Haier", fs=11.4, fw=750, fill=METAL_LINE))
    o.append(txt(EX(71), Y(43), "27 9/16″ A", fs=10.6, fw=650, fill=METAL_LINE))

    o.append(f'<rect x="{EX(56):.1f}" y="{Y(36):.1f}" width="{56*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b" stroke-width="1.4"/>')
    o.append(f'<line x1="{EX(36):.1f}" y1="{Y(36):.1f}" x2="{EX(36):.1f}" y2="{Y(0):.1f}" stroke="#75928b" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{EX(56):.1f}" y1="{Y(36):.1f}" x2="{EX(0):.1f}" y2="{Y(36):.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(f'<rect x="{EX(54):.1f}" y="{Y(96):.1f}" width="{54*s:.1f}" height="{42*s:.1f}" fill="none" stroke="#75928b" stroke-width="1.3" stroke-dasharray="5 3"/>')
    o.append(txt(EX(43), Y(88), "Alacenas", fs=11.0, fw=650, fill=MUTED))

    o.append(f'<rect x="{EX(84):.1f}" y="{Y(34):.1f}" width="{84*s:.1f}" height="{10*s:.1f}" fill="{TAN_BAND}" opacity="0.72"/>')

    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(77):.1f}" width="{14.5*s:.1f}" height="{24*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.8"/>')
    o.append(f'<rect x="{EX(27.5):.1f}" y="{Y(121.5):.1f}" width="{14.5*s:.1f}" height="{44.5*s:.1f}" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="1.5" stroke-dasharray="4 2"/>')

    o.append(f'<rect x="{EX(12):.1f}" y="{Y(48):.1f}" width="{8*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(52):.1f}" y="{Y(48):.1f}" width="{20*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')
    o.append(f'<rect x="{EX(79):.1f}" y="{Y(15):.1f}" width="{11*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.1"/>')

    o.append(f'<polyline points="{EX(21):.1f},{Y(53):.1f} {EX(21):.1f},{Y(30):.1f} {EX(0):.1f},{Y(30):.1f}" fill="none" stroke="{GREY}" stroke-width="1.7" stroke-dasharray="4 3"/>')
    o.append(f'<polyline points="{EX(18.5):.1f},{Y(53):.1f} {EX(18.5):.1f},{Y(34):.1f} {EX(8):.1f},{Y(34):.1f} {EX(8):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.3"/>')
    o.append(f'<polyline points="{EX(18.5):.1f},{Y(34):.1f} {EX(45):.1f},{Y(34):.1f} {EX(45):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.3"/>')
    o.append(f'<polyline points="{EX(24):.1f},{Y(53):.1f} {EX(24):.1f},{Y(24):.1f} {EX(76):.1f},{Y(24):.1f} {EX(76):.1f},{Y(12):.1f}" fill="none" stroke="{BLUE_RUN}" stroke-width="2.3"/>')

    o.append(outlet_sym(EX(8), Y(44), TEAL, True))
    o.append(outlet_sym(EX(45), Y(44), TEAL, True))
    o.append(outlet_sym(EX(76), Y(12), BLUE_RUN, False))

    o.append(txt(EX(1.5), Y(52), "E1 (#1)", fs=11.5, fw=800, fill=TEAL_DARK, anchor="end"))
    o.append(txt(EX(44), Y(52), "E2 (#1)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(EX(72), Y(11), "REF (#3)", fs=11.5, fw=800, fill=BLUE_RUN, anchor="start"))

    for h_val in (0, 12, 24, 34, 44, 53, 77, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        o.append(txt(ox - 10, hy + 4, h_str, fs=10.8, fw=700, anchor="end", halo=False))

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
    o.append(txt(ox + ww / 2, ay + 40, "Pulgadas al Norte desde esquina SE (Cinta 0″) · sume +3/4″ sobre contrapiso", fs=10.6, fw=650, fill=MUTED, halo=False))

    o.append(f'<rect x="414" y="18" width="356" height="368" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(428, 39, "Cómo leer y trazar el muro Este", fs=13.0, fw=800, anchor="start", halo=False))

    legend_items = [
        (MINT_ZONE, TEAL, "Recuadro verde: margen permitido de ajuste en obra"),
        (TAN_BAND, WOOD_LINE, "Franja crema: 24″–34″ NPT (24 3/4″–34 3/4″ contrap.)"),
        ("url(#noBoxHatch)", RUST, "Achurado rojo: 13″–27 1/2″ N × 53″–77″ NPT"),
    ]
    for idx, (bf, bs, ltxt) in enumerate(legend_items):
        ly = 59 + idx * 27
        o.append(f'<rect x="428" y="{ly-11}" width="17" height="13" fill="{bf}" stroke="{bs}" stroke-width="1.4"/>')
        o.append(txt(453, ly, ltxt, fs=11.1, fw=650, anchor="start", halo=False))
    o.append(txt(453, 128, "(53 3/4″–77 3/4″ contrapiso) — Sin tornillos ni cajas", fs=11.1, fw=750, fill=RUST, anchor="start", halo=False))

    o.append(f'<rect x="428" y="142" width="17" height="13" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-dasharray="3 2"/>')
    o.append(txt(453, 153, "Zona ámbar (77″–121 1/2″ NPT): placas de acero", fs=11.2, fw=650, anchor="start", halo=False))
    o.append(txt(453, 168, "de 1/16″ en postes detrás del riel de alacenas", fs=11.2, fw=650, anchor="start", halo=False))

    o.append(f'<line x1="428" y1="184" x2="756" y2="184" stroke="{LINE}"/>')
    notes = [
        ("Circuito 1 (Amarillo 12/2, 20 A AFCI):", TEAL_DARK, 750),
        ("• Barreno a nivel a 34″ NPT (34 3/4″ contrapiso).", INK, 600),
        ("• E1 inicio 8″ N (rango 4″–12″ N, libre de bahía 13″):", INK, 600),
        ("  cubre esquina SE + primeras 16″ hacia muro Sur.", INK, 600),
        ("• E2 inicio 45″ N (rango 32″–52″ N, a máx. 24″ de 56″).", INK, 600),
        ("• Ambos contactos GFCI 20 A horiz. conectados solo en LINE.", INK, 650),
        ("Circuito 3 (Amarillo 12/2, pastilla doble función 20 A):", BLUE_RUN, 750),
        ("• Barreno a nivel a 24″ NPT (24 3/4″ contrapiso), baja a 12″", INK, 600),
        ("  en 76″ N (68″–79″ N junto al borde norte del refrig.).", INK, 600),
        ("• Caja plástica 1-gang al paño (2″ de aire trasero Haier).", INK, 600),
    ]
    ny = 202
    for ntxt, ncol, nfw in notes:
        o.append(txt(428, ny, ntxt, fs=11.0, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 15.8

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-05: ALZADO MEDIDO — MURO SUR DE COCINA / TARJA (2A, 4, 5)
# ---------------------------------------------------------------------------
def svg_e05_kitchen_south_full() -> str:
    W, H = 780, 396
    s = 2.58
    ox, fy = 64.0, 336.0
    ww = 147.0 * s

    def SX(w_from_se: float) -> float:
        return ox + w_from_se * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Alzado medido completo del muro Sur de la tarja viendo al Sur a escala horizontal y vertical igual")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(16, 15, "NPT", fs=10.8, fw=800, fill=MUTED, anchor="start"))
    o.append(txt(ox, 15, "Esquina SE (Cinta 0″)", fs=11.4, fw=800, anchor="start"))
    o.append(txt(ox + ww, 15, "Esquina SO (147″)", fs=11.4, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{ox:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    o.append(f'<rect x="{SX(26):.1f}" y="{Y(84):.1f}" width="{33*s:.1f}" height="{48*s:.1f}" fill="#fbf4e2" stroke="{WOOD_LINE}" stroke-dasharray="4 2"/>')
    o.append(txt(SX(42.5), Y(75), "Refuerzo alacena", fs=10.6, fw=700, fill=WOOD_LINE))

    o.append(f'<rect x="{SX(68):.1f}" y="{Y(86):.1f}" width="{38*s:.1f}" height="{40*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.5"/>')
    o.append(txt(SX(87), Y(66), "Ventana (repisa 46″)", fs=11.0, fw=700, fill="#355861"))
    o.append(f'<rect x="{SX(114):.1f}" y="{Y(84):.1f}" width="{30*s:.1f}" height="{84*s:.1f}" fill="#e6eff1" stroke="#5b7c85" stroke-dasharray="5 3"/>')
    o.append(txt(SX(129), Y(48), "Puerta tras.", fs=11.0, fw=700, fill="#3b5b63"))
    o.append(txt(SX(129), Y(40), "+ marco", fs=10.8, fw=650, fill="#3b5b63"))

    o.append(f'<rect x="{SX(0):.1f}" y="{Y(36):.1f}" width="{111*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b" stroke-width="1.4"/>')
    for cdiv in (24, 48, 72, 102):
        o.append(f'<line x1="{SX(cdiv):.1f}" y1="{Y(36):.1f}" x2="{SX(cdiv):.1f}" y2="{Y(0):.1f}" stroke="#75928b" stroke-dasharray="3 2"/>')
    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(36):.1f}" x2="{SX(111):.1f}" y2="{Y(36):.1f}" stroke="{INK}" stroke-width="2"/>')
    o.append(txt(SX(60), Y(18), "Lavavaj.", fs=11.0, fw=700, fill=MUTED))
    o.append(txt(SX(87), Y(5.5), "Centro tarja 87″", fs=10.6, fw=750, fill=TEAL_DARK))

    o.append(f'<rect x="{SX(0):.1f}" y="{Y(96):.1f}" width="{16*s:.1f}" height="{42*s:.1f}" fill="none" stroke="#75928b" stroke-dasharray="4 2"/>')

    o.append(f'<rect x="{SX(17):.1f}" y="{Y(121.5):.1f}" width="{6*s:.1f}" height="{121.5*s:.1f}" fill="{RUST_SOFT}" opacity="0.55"/>')
    o.append(f'<line x1="{SX(20):.1f}" y1="{Y(121.5):.1f}" x2="{SX(20):.1f}" y2="{Y(0):.1f}" stroke="{RUST}" stroke-width="1.8" stroke-dasharray="4 3"/>')
    o.append(txt(SX(24), Y(108), "Tubo ~20″ (Verificar en obra)", fs=10.4, fw=750, fill=RUST, anchor="start"))

    o.append(f'<rect x="{SX(26):.1f}" y="{Y(48):.1f}" width="{12*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(48):.1f}" y="{Y(48):.1f}" width="{14*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{SX(74):.1f}" y="{Y(20):.1f}" width="{24*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')

    o.append(f'<line x1="{SX(0):.1f}" y1="{Y(30):.1f}" x2="{SX(76):.1f}" y2="{Y(30):.1f}" stroke="{TEAL}" stroke-width="3"/>')
    o.append(f'<line x1="{SX(30):.1f}" y1="{Y(30):.1f}" x2="{SX(30):.1f}" y2="{Y(44):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(55):.1f}" y1="{Y(30):.1f}" x2="{SX(55):.1f}" y2="{Y(44):.1f}" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{SX(76):.1f}" y1="{Y(30):.1f}" x2="{SX(76):.1f}" y2="{Y(15):.1f}" stroke="{BLUE_RUN}" stroke-width="2.4"/>')

    o.append(outlet_sym(SX(30), Y(44), TEAL, True))
    o.append(outlet_sym(SX(55), Y(44), TEAL, True))
    o.append(f'<rect x="{SX(76)-8:.1f}" y="{Y(15)-4:.1f}" width="16" height="8" rx="1.5" fill="{BLUE_RUN}" stroke="#fff" stroke-width="1.2"/>')

    o.append(txt(SX(31), Y(51.5), "S1 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(SX(55.5), Y(51.5), "S2 (#2A)", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(SX(79), Y(24.5), "2-gang (#4, #5)", fs=10.8, fw=800, fill=BLUE_RUN, anchor="start"))

    for h_val in (0, 15, 30, 36, 44, 46, 86, 121.5):
        hy = Y(h_val)
        o.append(f'<line x1="{ox-7:.1f}" y1="{hy:.1f}" x2="{ox:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        h_str = "121 1/2″" if h_val == 121.5 else f"{int(h_val)}″"
        dy = -1 if h_val == 46 else (8 if h_val == 44 else 4)
        o.append(txt(ox - 10, hy + dy, h_str, fs=10.6, fw=700, anchor="end", halo=False))

    ay = fy + 18
    o.append(f'<line x1="{ox:.1f}" y1="{ay}" x2="{ox+ww:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_val, st_str in [(0, "0″"), (20, "20″"), (30, "30″"), (55, "55″"), (72, "72″"), (87, "87″"), (102, "102″"), (114, "114″"), (147, "147″")]:
        sx = SX(st_val)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + 16, st_str, fs=10.5, fw=700, halo=False))
    o.append(txt(ox + ww / 2, ay + 34, "Pulgadas al Oeste desde esquina SE (Cinta 0″) · Verde: rango en obra", fs=10.5, fw=650, fill=MUTED, halo=False))

    o.append(f'<rect x="462" y="18" width="308" height="360" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(476, 40, "Fila 30″ en esquina SE y límites de tarja", fs=12.4, fw=800, anchor="start", halo=False))
    cnotes = [
        ("Solo 3 cables cruzan la esquina SE:", TEAL_DARK, 750),
        ("• Circuito 2 Cable A (Amarillo 12/2)", INK, 650),
        ("• Circuito 4 Lavavajillas (Amarillo 12/2)", INK, 650),
        ("• Circuito 5 Triturador (Blanco 14/2)", INK, 650),
        ("  (Circuitos 1 y 3 quedan en el muro Este.)", MUTED, 600),
        ("Reglas de barreno en postes de esquina SE:", RUST, 750),
        ("1. Identifique todo tubo antes; si duda, es gas.", INK, 600),
        ("2. Barrene a nivel a 30″ NPT (30 3/4″ contrapiso)", INK, 600),
        ("   por ambas caras; no corte riostras ni fachada.", INK, 600),
        ("3. Placas de acero 1/16″ + sello ígneo en topes.", INK, 600),
        ("4. Si la esquina no permite paso, avise a dueña.", INK, 650),
        ("Ubicación de S1, S2 y caja 2-gang bajo tarja:", TEAL_DARK, 750),
        ("• E1 cubre la esquina + 16″ hacia el muro Sur.", INK, 600),
        ("• S1 a ~30″ O (26″–38″, a 3″ del tubo ~20″),", INK, 600),
        ("  S2 a ~55″ O (48″–62″, a máx. 48″ de S1);", INK, 600),
        ("  repisa 46″ y marco de puerta ocupan el oeste.", INK, 600),
        ("• Caja 2-gang a 76″ O × 15″ NPT (15 3/4″ contrap.),", INK, 600),
        ("  fuera de bahía 48″–72″; neutros separados.", INK, 650),
    ]
    ny = 62
    for ntxt, ncol, nfw in cnotes:
        o.append(txt(476, ny, ntxt, fs=11.0, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 16.0

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-06: ALZADO MEDIDO MURO OESTE DE ESTUFA (2B, 6, 7) Y PLANTA LUCES (8)
# ---------------------------------------------------------------------------
def svg_e06_kitchen_west_lights() -> str:
    W, H = 780, 362
    s = 2.24
    wx0, fy = 86.0, 314.0
    ww = 66.25 * s

    def WX(n_from_step: float) -> float:
        return wx0 + n_from_step * s

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Alzado medido del muro Oeste de estufa y planta de luces de cocina Circuito 8 a escala igual")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(txt(20, 17, "Muro Oeste de estufa (Viendo al Oeste, escala igual)", fs=12.0, fw=800, anchor="start"))
    o.append(txt(34, 33, "NPT", fs=10.5, fw=800, fill=MUTED, anchor="start"))
    o.append(txt(wx0, 33, "Escalón S (0″)", fs=10.6, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(wx0 + ww + 6, 33, "NO (66 1/4″)", fs=10.6, fw=750, fill=MUTED, anchor="end"))

    o.append(f'<rect x="{wx0:.1f}" y="{Y(121.5):.1f}" width="{ww:.1f}" height="{121.5*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')

    o.append(f'<rect x="{WX(0):.1f}" y="{Y(36):.1f}" width="{18*s:.1f}" height="{36*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3"/>')
    o.append(txt(WX(9), Y(16), "Zona", fs=10.2, fw=800, fill=RUST))
    o.append(txt(WX(9), Y(7), "gas", fs=10.0, fw=750, fill=RUST))
    o.append(f'<rect x="{WX(18):.1f}" y="{Y(36):.1f}" width="{30*s:.1f}" height="{36*s:.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(txt(WX(28.5), Y(23), "Viking", fs=10.8, fw=750, fill=METAL_LINE))
    o.append(txt(WX(28.5), Y(13), "30″", fs=10.8, fw=750, fill=METAL_LINE))
    o.append(f'<rect x="{WX(48):.1f}" y="{Y(36):.1f}" width="{18.25*s:.1f}" height="{36*s:.1f}" fill="#eaf1ed" stroke="#75928b"/>')

    o.append(f'<polygon points="{WX(18):.1f},{Y(66):.1f} {WX(48):.1f},{Y(66):.1f} {WX(37.3):.1f},{Y(74):.1f} {WX(28.7):.1f},{Y(74):.1f}" fill="#dce6e3" stroke="{METAL_LINE}" stroke-width="1.5"/>')
    o.append(f'<rect x="{WX(28.7):.1f}" y="{Y(121.5):.1f}" width="{8.625*s:.1f}" height="{47.5*s:.1f}" fill="#eef3f2" stroke="{METAL_LINE}" stroke-dasharray="4 2"/>')

    o.append(f'<rect x="{WX(4):.1f}" y="{Y(48):.1f}" width="{10*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{WX(52):.1f}" y="{Y(48):.1f}" width="{10*s:.1f}" height="{6*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}"/>')
    o.append(f'<rect x="{WX(50):.1f}" y="{Y(20):.1f}" width="{14*s:.1f}" height="{8*s:.1f}" fill="{MINT_ZONE}" stroke="{BLUE_RUN}"/>')

    o.append(f'<polyline points="{WX(9):.1f},{Y(121.5):.1f} {WX(9):.1f},{Y(44):.1f} {WX(57):.1f},{Y(44):.1f}" fill="none" stroke="{TEAL}" stroke-width="2.4"/>')
    o.append(f'<line x1="{WX(33):.1f}" y1="{Y(121.5):.1f}" x2="{WX(33):.1f}" y2="{Y(84.5):.1f}" stroke="{PURPLE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(56):.1f}" y1="{Y(121.5):.1f}" x2="{WX(56):.1f}" y2="{Y(16):.1f}" stroke="{BLUE_RUN}" stroke-width="2.2"/>')
    o.append(f'<line x1="{WX(41):.1f}" y1="{Y(121.5):.1f}" x2="{WX(41):.1f}" y2="{Y(14):.1f}" stroke="{AMBER}" stroke-width="2.2" stroke-dasharray="4 2"/>')

    o.append(outlet_sym(WX(9), Y(44), TEAL, True))
    o.append(outlet_sym(WX(57), Y(44), TEAL, True))
    o.append(outlet_sym(WX(33), Y(84.5), PURPLE_RUN, False))
    o.append(outlet_sym(WX(56), Y(16), BLUE_RUN, True))
    o.append(jbox_sym(WX(41), Y(14), 10))

    o.append(txt(WX(14.5), Y(51), "W1", fs=10.6, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(WX(51.5), Y(51), "W2", fs=10.6, fw=800, fill=TEAL_DARK, anchor="end"))

    for hv in (0, 16, 36, 44, 66, 84.5, 121.5):
        hy = Y(hv)
        o.append(f'<line x1="{wx0-6:.1f}" y1="{hy:.1f}" x2="{wx0:.1f}" y2="{hy:.1f}" stroke="{INK}" stroke-width="1.3"/>')
        hs = "121 1/2″" if hv == 121.5 else ("84 1/2″" if hv == 84.5 else f"{int(hv)}″")
        o.append(txt(wx0 - 9, hy + 4, hs, fs=10.5, fw=700, anchor="end", halo=False))

    wx1 = wx0 + ww
    for by_v, rtxt, rcol in [
        (84.5, "HD-1 (#7) 83″–86″ NPT", PURPLE_RUN),
        (54, "W1 (9″) y W2 (57″) #2B", TEAL_DARK),
        (32, "EMT 1″ + caja 4-11/16″ (B)", AMBER),
        (16, "RG-1 (#6) gab. der. 12″–20″", BLUE_RUN),
    ]:
        o.append(txt(wx1 + 9, Y(by_v) + 4, rtxt, fs=11.0, fw=750, fill=rcol, anchor="start"))

    ay = fy + 15
    o.append(f'<line x1="{wx0:.1f}" y1="{ay}" x2="{wx1:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.5"/>')
    for st_v, st_s in [(0, "0″"), (18, "18″"), (33, "33″"), (48, "48″"), (66.25, "66 1/4″")]:
        sx = WX(st_v)
        o.append(f'<line x1="{sx:.1f}" y1="{ay-4}" x2="{sx:.1f}" y2="{ay+4}" stroke="{INK}" stroke-width="1.3"/>')
        o.append(txt(sx, ay + 14, st_s, fs=10.3, fw=700, halo=False))
    o.append(txt(wx0 + ww / 2 + 34, ay + 30, "Pulgadas al Norte desde escalón Sur (Cinta 0″)", fs=10.4, fw=650, fill=MUTED, halo=False))

    o.append(f'<rect x="430" y="10" width="340" height="342" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(444, 29, "Circuito 8 luces de cocina (Norte arriba)", fs=12.4, fw=800, anchor="start", halo=False))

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

    o.append(txt(KX(143), ky0 - 9, "SW-ENTRY: 2 atenuadores simples (6″ O de esq. NE)", fs=10.3, fw=750, fill=TEAL_DARK, anchor="end"))
    o.append(txt(KX(92), KY(184), "Luz central (Aten. 1)", fs=10.5, fw=750, fill=BLUE_RUN))
    o.append(txt(KX(64), KY(224), "1 colgante tarja (Aten. 2)", fs=10.6, fw=750, fill=PURPLE_RUN, anchor="start"))
    o.append(txt(KX(137), KY(192), "Caja luz ático", fs=10.6, fw=750, fill=AMBER, anchor="end"))
    o.append(txt(444, 322, "Colgante: 87″ O de SE, 13″ del muro S, pantalla 68″ NPT.", fs=10.7, fw=650, anchor="start", halo=False))
    o.append(txt(444, 338, "Luminaria central y atenuadores aún sin elegir (ABIERTO).", fs=10.6, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-07: ETAPA 2 PASTILLA 11 — PLANTA AMPLIADA SALA Y RECÁMARA
# ---------------------------------------------------------------------------
def svg_e07_breaker11_plan_and_band() -> str:
    W, H = 780, 336
    o = [svg_open(W, H, "Planta ampliada Pastilla 11 Sala y Recámara con puertas, clóset, saltos por ático y franja de 4 pulgadas")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="474" height="316" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Pastilla 11 cadenas caja a caja por ático (Norte arriba, escala igual)", fs=12.0, fw=800, anchor="start", halo=False))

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

    o.append(txt(X(326.7), Y(46), "Clóset", fs=8.8, fw=700, fill=WOOD_LINE, halo=False))
    o.append(txt(X(283), Y(106), "Pasillo", fs=9.8, fw=650, fill=MUTED))
    o.append(txt(X(399), Y(275), "Chimenea", fs=10.5, fw=700, fill=WOOD_LINE))
    o.append(txt(X(282), Y(262), "Corrediza", fs=10.2, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(282), Y(274), "sin caja", fs=10.2, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(274), Y(146), "Caja JB-COMMON", fs=10.4, fw=800, fill=AMBER, anchor="end"))

    o.append(txt(X(340), Y(119), "Salto 1 (24 p)", fs=10.3, fw=750, fill=BLUE_RUN))
    o.append(txt(X(366), Y(66), "Salto 2 (31 p)", fs=10.3, fw=750, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(394), Y(35), "Salto 3 (24 p)", fs=10.3, fw=750, fill=BLUE_RUN))

    o.append(txt(X(348), Y(175), "Salto 1 (27 p)", fs=10.3, fw=750, fill=TEAL_DARK))
    o.append(txt(X(350), Y(214), "Salto 2 (39 p)", fs=10.3, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(402), Y(251), "Salto 3 (28 p)", fs=10.3, fw=750, fill=TEAL_DARK))

    o.append(txt(X(404), Y(126), "B3 (reuso)", fs=10.8, fw=800, fill=BLUE_RUN, anchor="start"))
    o.append(txt(X(356), Y(-7), "B1", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(424), Y(-7), "B2", fs=11.5, fw=800, fill=BLUE_RUN))
    o.append(txt(X(422), Y(157), "LN-1", fs=11.5, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(X(340), Y(312), "LS-W", fs=11.5, fw=800, fill=TEAL_DARK))
    o.append(txt(X(453), Y(312), "LS-E", fs=11.5, fw=800, fill=TEAL_DARK))

    o.append(f'<rect x="494" y="10" width="276" height="138" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(506, 27, "Corte lateral: salto por el ático", fs=12.0, fw=800, anchor="start", halo=False))
    o.append(txt(508, 42, "Vigas de ático (sello ígneo en cada barreno)", fs=10.4, fw=650, fill=WOOD_LINE, anchor="start", halo=False))
    o.append(f'<rect x="508" y="48" width="248" height="23" fill="#f7f1e4" stroke="#d9c9a4"/>')
    o.append(f'<line x1="508" y1="125" x2="756" y2="125" stroke="{INK}" stroke-width="2"/>')
    o.append(jbox_sym(532, 60, 12))
    o.append(f'<polyline points="539,60 596,60 596,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="603,109 603,55 666,55 666,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    o.append(f'<polyline points="673,109 673,55 732,55 732,109" fill="none" stroke="{BLUE_RUN}" stroke-width="2.2" marker-end="url(#arrBlue)"/>')
    for bx_s, bl_s in [(599, "Caja 1"), (669, "Caja 2"), (732, "Caja 3")]:
        o.append(outlet_sym(bx_s, 112, BLUE_RUN, True))
        o.append(txt(bx_s, 139, bl_s, fs=10.8, fw=750, halo=False))

    o.append(f'<rect x="494" y="156" width="276" height="170" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(506, 173, "Ajuste en franja de 4″ (escala igual)", fs=12.0, fw=800, anchor="start", halo=False))
    k = 12.2
    by0 = 184.0

    def BY(aff: float) -> float:
        return by0 + (15.5 - aff) * k

    o.append(f'<rect x="506" y="{BY(15.5):.1f}" width="140" height="{2.0*k:.1f}" fill="#eef3f0" stroke="{GREY}" stroke-dasharray="4 2"/>')
    o.append(txt(512, BY(14.2), "Base marco 13 1/2″", fs=10.4, fw=650, fill=MUTED, anchor="start", halo=False))
    o.append(f'<rect x="506" y="{BY(9.5):.1f}" width="140" height="{2.6*k:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(txt(512, BY(8.0), "Tope zoclo 9 1/2″", fs=10.4, fw=700, fill=WOOD_LINE, anchor="start", halo=False))

    cx, cy = 576.0, BY(11.5)
    pw, ph = 4.5 * k, 2.75 * k
    o.append(f'<rect x="{cx-pw/2:.1f}" y="{cy-ph/2:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="2.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2.1"/>')
    o.append(txt(654, BY(13.1), "5/8″ libre", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(654, BY(11.5), "Franja 4″ (~11 1/2″)", fs=10.4, fw=750, anchor="start", halo=False))
    o.append(txt(654, BY(9.9), "5/8″ libre", fs=10.6, fw=700, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(506, 316, "Mida 2″ arriba del zoclo actual (sin +t).", fs=10.3, fw=750, fill=RUST, anchor="start", halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-08: ETAPA 2 PASTILLA 12 — PLANTA AMPLIADA COMEDOR Y PASILLO H1
# ---------------------------------------------------------------------------
def svg_e08_breaker12_plan() -> str:
    W, H = 780, 316
    o = [svg_open(W, H, "Planta ampliada Pastilla 12 Comedor y Pasillo con puertas y saltos por ático a escala igual")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="430" height="296" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Pastilla 12 saltos caja a caja por ático (Norte arriba, escala igual)", fs=11.8, fw=800, anchor="start", halo=False))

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

    o.append(txt(X(243), Y(71), "Baño (#13)", fs=10.5, fw=650, fill=MUTED, halo=False))
    o.append(txt(X(237), Y(98), "Puerta baño", fs=9.6, fw=650, fill=MUTED))
    o.append(txt(X(221), Y(292), "Vitrina", fs=10.4, fw=700, fill=WOOD_LINE, halo=False))
    o.append(txt(X(138), Y(211), "Subtablero Comedor", fs=10.5, fw=750, fill=RUST, anchor="end"))
    o.append(txt(X(138), Y(225), "(muro O sin contactos)", fs=10.0, fw=650, fill=RUST, anchor="end"))
    o.append(txt(X(306), Y(108), "Caja JB-COMMON", fs=10.3, fw=800, fill=AMBER, anchor="start"))

    o.append(txt(X(244), Y(115), "Pasillo (19 p)", fs=10.0, fw=750, fill=BLUE_RUN))
    o.append(txt(X(282), Y(175), "Salto 1", fs=9.6, fw=750, fill=PURPLE_RUN, anchor="middle"))
    o.append(txt(X(206), Y(180), "Salto 2 (31 p)", fs=10.1, fw=750, fill=PURPLE_RUN))
    o.append(txt(X(225), Y(253), "Salto 3 (25 p)", fs=10.3, fw=750, fill=PURPLE_RUN))

    o.append(txt(X(229), Y(131), "H1", fs=11.5, fw=800, fill=BLUE_RUN, anchor="end"))
    o.append(txt(X(262), Y(158), "O-1", fs=11.2, fw=800, fill=PURPLE_RUN, anchor="end"))
    o.append(txt(X(172), Y(312), "O-2", fs=11.5, fw=800, fill=PURPLE_RUN))
    o.append(txt(X(272), Y(312), "O-3", fs=11.5, fw=800, fill=PURPLE_RUN))

    o.append(f'<rect x="450" y="10" width="320" height="296" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(464, 29, "Reglas Pastilla 12 y muros de yeso cerrado", fs=12.2, fw=800, anchor="start", halo=False))
    b12_notes = [
        ("1. Bahías distintas para O-1 y H1:", PURPLE_RUN, 750),
        ("   O-1 (mocheta Norte Comedor) y H1 (Pasillo frente", INK, 600),
        ("   a Baño) comparten muro por caras opuestas —", INK, 600),
        ("   sepárelos al menos una bahía entre postes.", INK, 650),
        ("2. Muro Oeste del Subtablero sin contactos:", RUST, 750),
        ("   No instale contactos en el muro Oeste del", INK, 600),
        ("   Subtablero; deje libre la bahía de subidas.", INK, 600),
        ("3. La vitrina fija define O-2 y O-3:", TEAL_DARK, 750),
        ("   Mida desde los bordes reales de la vitrina", INK, 600),
        ("   Sur del Comedor para centrar cada placa", INK, 600),
        ("   horizontal dentro de su paño de moldura.", INK, 600),
        ("4. Caja alta antigua del Pasillo (ABIERTO):", AMBER, 750),
        ("   No resane ninguna caja existente hasta probar", INK, 600),
        ("   cables muertos y retirarlos de la caja.", INK, 650),
        ("5. Referencia de franja y tapas en JB-COMMON:", INK, 750),
        ("   Centre 2″ sobre zoclo actual de 9 1/2″ (sin +t);", INK, 600),
        ("   tape cada punta con Wago 221-412 (11A/B, 12A/B).", INK, 600),
    ]
    ny = 51
    for ntxt, ncol, nfw in b12_notes:
        o.append(txt(464, ny, ntxt, fs=11.0, fw=nfw, fill=ncol, anchor="start", halo=False))
        ny += 14.8

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-09: BAÑO MEDIDO (#13, ZONA DE TINA 0"-96" Y LOCALIZADOR) Y LAVANDERÍA (#14)
# ---------------------------------------------------------------------------
def svg_e09_bath_and_laundry_measured() -> str:
    W, H = 780, 260
    s = 1.72
    fy = 208.0

    def Y(aff: float) -> float:
        return fy - aff * s

    o = [svg_open(W, H, "Alzado medido muro Oeste del Baño, opciones T1 muro Este, localizador del Baño y alzado de Lavandería")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    bx0 = 50.0
    bw = 88.0 * s

    def BX(n_from_sw: float) -> float:
        return bx0 + n_from_sw * s

    o.append(txt(14, 16, "Muro Oeste Baño (Viendo al Oeste)", fs=11.4, fw=800, anchor="start"))
    o.append(txt(bx0, 32, "S (Cinta 0″)", fs=9.6, fw=750, fill=TEAL_DARK, anchor="start"))
    o.append(txt(bx0 + bw, 32, "N (88″)", fs=9.6, fw=700, fill=MUTED, anchor="end"))
    o.append(f'<rect x="{bx0:.1f}" y="{Y(96):.1f}" width="{bw:.1f}" height="{96*s:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2.0"/>')

    o.append(f'<rect x="{BX(0):.1f}" y="{Y(43):.1f}" width="{56*s:.1f}" height="{43*s:.1f}" fill="#f6efe0" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{BX(0):.1f}" y="{Y(9.5):.1f}" width="{56*s:.1f}" height="{9.5*s:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="{BX(56):.1f}" y="{Y(21):.1f}" width="{32*s:.1f}" height="{21*s:.1f}" fill="#dfeef2" stroke="#567881" stroke-width="1.4"/>')
    o.append(txt(BX(72), Y(8), "Tina", fs=11, fw=750, fill="#355861", halo=False))

    o.append(f'<rect x="{BX(20):.1f}" y="{Y(96):.1f}" width="{36*s:.1f}" height="{96*s:.1f}" fill="url(#noBoxHatch)" stroke="{RUST}" stroke-width="1.3" stroke-dasharray="4 2"/>')
    o.append(txt(BX(38), Y(86), "Zona tina 36″", fs=10.0, fw=750, fill=RUST))

    o.append(f'<rect x="{BX(6):.1f}" y="{Y(50):.1f}" width="{7*s:.1f}" height="{4*s:.1f}" fill="{MINT_ZONE}" stroke="{TEAL}" stroke-width="1.2"/>')
    o.append(outlet_sym(BX(9.5), Y(48), TEAL, True))

    o.append(f'<rect x="{BX(14.88):.1f}" y="{Y(73.62):.1f}" width="{15.75*s:.1f}" height="{23.62*s:.1f}" rx="12" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}" stroke-width="1.5"/>')
    o.append(txt(BX(22.75), Y(59), "B19", fs=10.5, fw=800, fill=TEAL_DARK, halo=False))

    for st_s, slb in [(7.5, "B20-R"), (38.0, "B20-L")]:
        o.append(f'<circle cx="{BX(st_s):.1f}" cy="{Y(65):.1f}" r="4.5" fill="{TEAL}" stroke="#fff" stroke-width="1.1"/>')
        o.append(txt(BX(st_s), Y(72.5), slb, fs=9.8, fw=800, fill=TEAL_DARK))

    o.append(txt(BX(1.5), Y(35), "V1 segura", fs=9.5, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(BX(24.5), Y(44.6), "×", fs=12.5, fw=800, fill=RUST, halo=False))
    o.append(txt(BX(54), Y(26), "× prev. 24 1/2″", fs=9.3, fw=750, fill=RUST, anchor="end"))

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
    o.append(txt(bx0 + bw / 2 - 6, ay + 33, "Pulg. al N desde marco SO (0″ es loseta)", fs=9.0, fw=650, fill=MUTED, halo=False))

    o.append(txt(230, 16, "Muro Este T1 y localizador techo/apagador", fs=11.4, fw=800, anchor="start"))
    o.append(f'<rect x="230" y="24" width="322" height="118" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(240, 38, "Viendo al Este (tina N 0″ izq.): T1 a 73 7/16″ S (68″–78″ S)", fs=9.7, fw=750, fill=MUTED, anchor="start", halo=False))

    k2 = 7.2
    ty0 = 115.0

    def TY(aff: float) -> float:
        return ty0 - (aff - 8.0) * k2

    for ox_c, otitle, cx_p, cy_i, pw_i, ph_i in [
        (244, "Opc. A: 13″ horiz. (15/16″ lib.)", 306, 13.0, 4.5, 2.75),
        (404, "Opc. B: 14″ vert. (1 1/16″ lib.)", 466, 14.0, 2.75, 4.5),
    ]:
        o.append(txt(ox_c, 52, otitle, fs=9.5, fw=800, fill=TEAL_DARK, anchor="start", halo=False))
        o.append(f'<rect x="{ox_c+12}" y="{TY(10.6875):.1f}" width="96" height="{(10.6875-8.0)*k2:.1f}" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
        o.append(f'<rect x="{cx_p - pw_i*k2/2:.1f}" y="{TY(cy_i + ph_i/2):.1f}" width="{pw_i*k2:.1f}" height="{ph_i*k2:.1f}" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.8"/>')
    o.append(txt(240, 128, "Bocel 10 11/16″ · espesor 2 7/8″ (tira 1 5/8″ + 1/2″ + pino 3/4″)", fs=9.4, fw=650, fill=INK, anchor="start", halo=False))
    o.append(txt(240, 139, "Ramal ya tendido en muro; confirme fondo de caja y Opc. A/B.", fs=9.3, fw=600, fill=MUTED, anchor="start", halo=False))

    o.append(f'<rect x="230" y="146" width="322" height="108" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(240, 160, "Localizador en planta del Baño (Norte arriba, escala igual)", fs=10.3, fw=800, anchor="start", halo=False))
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
    o.append(txt(328, 179, "• BFAN: 12 1/2″ E × 15″ S (de V1 LOAD)", fs=9.7, fw=650, anchor="start", halo=False))
    o.append(txt(328, 194, "• BLT: 36 1/16″ E × 45″ S (sin elegir)", fs=9.7, fw=650, anchor="start", halo=False))
    o.append(txt(328, 209, "• BSW: 16 5/16″ O de SE, 48″ NPT (2-gang)", fs=9.7, fw=750, fill=BLUE_RUN, anchor="start", halo=False))
    o.append(txt(328, 224, "• V1: 10″ N en Oeste · T1: 73 7/16″ S en Este", fs=9.7, fw=650, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(txt(328, 239, "• Puerta en muro Sur (17″–43″ E de SO)", fs=9.5, fw=600, fill=MUTED, anchor="start", halo=False))

    lx0 = 596.0
    lw = 36.25 * s
    o.append(txt(568, 16, "Lavandería Este (Viendo al Este)", fs=11.2, fw=800, anchor="start"))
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
    o.append(txt(lx1 + 8, Y(19), "18″ NPT (+t)", fs=10.2, fw=800, fill=TEAL_DARK, anchor="start"))
    o.append(txt(lx1 + 8, Y(11), "(18 3/4″ contrap.)", fs=9.3, fw=650, fill=MUTED, anchor="start"))
    o.append(txt(lx1 + 8, Y(38), "LG WKG101HVA", fs=10.2, fw=750, anchor="start"))
    o.append(txt(lx1 + 8, Y(50), "27″ × 74 3/8″", fs=9.6, fw=600, fill=MUTED, anchor="start"))
    o.append(txt(lx1 + 8, Y(75), "A JB-LAUNDRY", fs=10.2, fw=750, fill=AMBER, anchor="start"))

    o.append(f'<line x1="{lx0:.1f}" y1="{ay}" x2="{lx1:.1f}" y2="{ay}" stroke="{INK}" stroke-width="1.4"/>')
    for lsv, lss, ldy, ltk in [(0, "0″", 12, 4), (18.125, "18 1/8″", 22, 11), (36.25, "36 1/4″", 12, 4)]:
        lsx = lx0 + lsv * s
        o.append(f'<line x1="{lsx:.1f}" y1="{ay-4}" x2="{lsx:.1f}" y2="{ay+ltk}" stroke="{INK}" stroke-width="1.2"/>')
        o.append(txt(lsx, ay + ldy, lss, fs=9.5, fw=700, halo=False))
    o.append(txt((lx0 + lx1) / 2 + 22, ay + 34, "Rango 14″–22″ S (ya instalado)", fs=9.3, fw=650, fill=MUTED, halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# E-10: TIRAS GUARDACABLES 1×2, OPCIONES DE PASILLO Y CONEXIÓN TUBO A
# ---------------------------------------------------------------------------
def svg_e10_attic_hall_and_conduit_a() -> str:
    W, H = 780, 294
    o = [svg_open(W, H, "Tiras guardacables de madera 1x2 en ático, Opciones A y B del Pasillo y conexión THHN por Tubo A en Etapa 2")]
    o.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f4f7f5" rx="4"/>')

    o.append(f'<rect x="10" y="10" width="366" height="128" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 28, "Tiras de madera 1×2 en ático (a 6 pies de escotilla)", fs=11.8, fw=800, anchor="start", halo=False))
    o.append(f'<rect x="24" y="36" width="338" height="8" fill="#d9c6a0" stroke="{WOOD_LINE}"/>')
    o.append(txt(193, 56, "Cubierta plana: atornille solo a vigas (nunca al techo)", fs=10.8, fw=750, fill=RUST, halo=False))

    for jx in (38, 124, 218, 308):
        o.append(f'<rect x="{jx}" y="88" width="18" height="30" fill="{WOOD}" stroke="{WOOD_LINE}"/>')
    o.append(f'<rect x="58" y="80" width="16" height="8" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<rect x="88" y="80" width="16" height="8" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<circle cx="81" cy="84" r="4" fill="{TEAL}"/>')
    o.append(txt(90, 130, "1 cable: 1×2 plana (3/4″)", fs=10.8, fw=750, halo=False))

    o.append(f'<rect x="240" y="70" width="9" height="18" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<rect x="268" y="70" width="9" height="18" fill="#cfe0d8" stroke="{TEAL_DARK}"/>')
    o.append(f'<circle cx="258" cy="84" r="4" fill="{TEAL}"/>')
    o.append(f'<circle cx="258" cy="75" r="4" fill="{AMBER}"/>')
    o.append(txt(272, 130, "Cruces: de canto (1 1/2″)", fs=10.8, fw=750, halo=False))

    o.append(f'<rect x="386" y="10" width="384" height="128" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(398, 27, "Circuito 8 luces Pasillo: ambas opciones (ABIERTO)", fs=11.8, fw=800, anchor="start", halo=False))
    o.append(txt(398, 45, "Opc. A (rec.): 2 apagadores + 36 p Blanco 14/3 + neutro", fs=10.5, fw=750, fill=TEAL_DARK, anchor="start", halo=False))
    o.append(f'<rect x="398" y="52" width="64" height="20" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}"/>')
    o.append(txt(430, 66, "Caja luz", fs=10.4, fw=750, halo=False))
    for sx, slb in [(524, "Apag 1"), (610, "Apag 2")]:
        o.append(f'<rect x="{sx-23}" y="52" width="46" height="20" rx="2" fill="{TEAL_SOFT}" stroke="{TEAL_DARK}"/>')
        o.append(txt(sx, 66, slb, fs=10.2, fw=750, halo=False))
    for sx, slb in [(684, "Luz 2"), (738, "Luz 1")]:
        o.append(f'<circle cx="{sx}" cy="62" r="7.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2"/>')
        o.append(txt(sx, 81, slb, fs=10.3, fw=700, halo=False))
    o.append(f'<line x1="462" y1="62" x2="501" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="547" y1="62" x2="587" y2="62" stroke="{RUST}" stroke-width="2.6"/>')
    o.append(f'<line x1="633" y1="62" x2="676" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="692" y1="62" x2="730" y2="62" stroke="{TEAL}" stroke-width="2.2"/>')

    o.append(txt(398, 97, "Opc. B: 1 apagador junto a Puerta 4 (14/2, ~48 pies)", fs=10.5, fw=700, anchor="start", halo=False))
    o.append(f'<rect x="398" y="103" width="64" height="20" rx="2" fill="#f3f6f5" stroke="{INK}"/>')
    o.append(txt(430, 117, "Caja luz", fs=10.4, fw=750, halo=False))
    o.append(f'<rect x="501" y="103" width="46" height="20" rx="2" fill="#f3f6f5" stroke="{INK}"/>')
    o.append(txt(524, 117, "Apag 1", fs=10.2, fw=750, halo=False))
    for sx, slb in [(626, "Luz 1"), (710, "Luz 2")]:
        o.append(f'<circle cx="{sx}" cy="113" r="7.5" fill="{PAPER}" stroke="{TEAL}" stroke-width="2"/>')
        o.append(txt(sx, 132, slb, fs=10.3, fw=700, halo=False))
    o.append(f'<line x1="462" y1="113" x2="501" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="547" y1="113" x2="618" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')
    o.append(f'<line x1="634" y1="113" x2="702" y2="113" stroke="{TEAL}" stroke-width="2.2"/>')

    o.append(f'<rect x="10" y="146" width="760" height="140" rx="4" fill="{PAPER}" stroke="{LINE}"/>')
    o.append(txt(22, 164, "Conexión posterior Etapa 2 (al concluir Etapa 1 y cerrar muros de cocina)", fs=12.2, fw=800, anchor="start", halo=False))

    for cy_b, cnm in [(182, "JB-COMMON (11, 12)"), (216, "JB-BATH (13)"), (250, "JB-LAUNDRY (14)")]:
        o.append(f'<rect x="24" y="{cy_b}" width="164" height="25" rx="3" fill="{TEAL_SOFT}" stroke="{TEAL}" stroke-width="1.6"/>')
        o.append(txt(106, cy_b + 17, cnm, fs=11.6, fw=750, fill=TEAL_DARK, halo=False))
        o.append(f'<line x1="188" y1="{cy_b+12.5}" x2="274" y2="{cy_b+12.5}" stroke="{AMBER}" stroke-width="2.3" stroke-dasharray="5 3" marker-end="url(#arrAmb)"/>')

    o.append(txt(230, 178, "12/2 desp.", fs=10.6, fw=750, fill=AMBER))
    o.append(f'<rect x="278" y="178" width="212" height="98" rx="4" fill="{AMBER_SOFT}" stroke="{AMBER}" stroke-width="2"/>')
    o.append(txt(384, 198, "JB-CONDUIT-A (71 1/2 pulg³)", fs=12.0, fw=800, fill=AMBER, halo=False))
    o.append(txt(384, 216, "4-11/16″ × 2-1/8″ + ext. 1 1/2″", fs=11.2, fw=700, halo=False))
    o.append(txt(384, 234, "8× Wago 221-412 (Romex a THHN)", fs=10.8, fw=650, fill=MUTED, halo=False))
    o.append(txt(384, 252, "2× Wago 221-415 · Vol.: 41 1/16", fs=11.0, fw=700, fill=AMBER, halo=False))

    o.append(f'<line x1="490" y1="226" x2="574" y2="226" stroke="{INK}" stroke-width="10"/>')
    o.append(f'<line x1="490" y1="226" x2="574" y2="226" stroke="{PAPER}" stroke-width="6"/>')
    o.append(txt(532, 212, "Tubo A (1″)", fs=11.5, fw=800))
    o.append(txt(532, 246, "9× #12 THHN", fs=11, fw=700, fill=MUTED))

    o.append(f'<rect x="576" y="178" width="180" height="98" rx="4" fill="{METAL}" stroke="{INK}" stroke-width="1.8"/>')
    o.append(txt(666, 199, "Subtablero Comedor", fs=12.0, fw=800, halo=False))
    o.append(txt(666, 217, "4 fases (2 neg., 2 roj.)", fs=11.0, fw=650, halo=False))
    o.append(txt(666, 234, "4 blancos + 1 verde #12", fs=11.0, fw=650, halo=False))
    o.append(txt(666, 254, "A pastillas 11 a 14", fs=11.4, fw=800, fill=AMBER, halo=False))

    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------------------
# CSS Y ENSAMBLAJE HTML (12 Láminas Carta Verticales = 12 Páginas Exactas)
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
  font-size: 10.3pt;
  line-height: 1.23;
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
  font-size: 9.4pt;
  font-weight: 700;
  color: var(--muted);
}
.sheet-badge {
  background: var(--teal);
  color: #ffffff;
  padding: 1px 7px;
  border-radius: 3px;
  font-size: 9.4pt;
  font-weight: 750;
}
h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 15.6pt;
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
  font-size: 9.3pt;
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
  font-size: 8.9pt;
  line-height: 1.1;
}
.dir-table th, .dir-table td {
  padding: 1.2px 3.2px;
}
.compact-table {
  font-size: 9.2pt;
  line-height: 1.12;
}
.compact-table th, .compact-table td {
  padding: 1.4px 3.2px;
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
  margin: 3.5px 0;
  border-radius: 4px;
  border-left: 4px solid var(--teal);
  background: var(--soft);
  font-size: 9.5pt;
  line-height: 1.18;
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
li { margin-bottom: 1.6px; }
a {
  color: var(--teal-dark);
  text-decoration: underline;
  text-underline-offset: 2px;
}
.wire-pill {
  display: inline-block;
  padding: 0 4px;
  border-radius: 7px;
  border: 1px solid #6b684d;
  font-weight: 700;
  font-size: 8.7pt;
  white-space: nowrap;
  color: #192624;
}
.pill-y { background: #f6d84a; }
.pill-w { background: #ffffff; border-color: #55706b; }
.pill-t { background: #e2eff2; border-color: #466a73; }
.pill-g { background: #ecefed; border-color: #7c8f8b; color: #425451; }
.st-pill {
  display: inline-block;
  padding: 0 4px;
  border-radius: 3px;
  font-weight: 750;
  font-size: 8.7pt;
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
  font-size: 9.3pt;
  color: var(--muted);
}
"""


def sheet_wrap(code: str, idx: int, total: int, title: str, intro: str, body: str) -> str:
    return f"""<section class="sheet canvas-page" id="{esc(code)}">
  <div class="kicker">
    <span>1231 11th Ave · Unidad 4 Eléctrico · Plan de Obra</span>
    <span><span class="sheet-badge">{esc(code)}</span> &nbsp; Rev R14 · Emitido 10 dic 2026</span>
  </div>
  <h1>{esc(title)}</h1>
  <p class="intro">{intro}</p>
  {body}
  <footer>
    <span>Unidad 4 Eléctrico · Plan de Obra · Rev R14</span>
    <span>Lámina {esc(code)} · Página {idx} de {total}</span>
  </footer>
</section>"""


def build_html() -> str:
    total = 12
    sheets: list[str] = []

    # ---------------- E-01: Planta Eléctrica de Toda la Unidad e Índice ----------------
    b1 = f"""
    <figure>
      {svg_e01_unit_plan()}
      <figcaption>Planta arquitectónica vista desde arriba (Norte arriba, escala horizontal y vertical igual). Cada flecha en los cuartos traza un salto físico de cable desde una caja hacia el ático, cruzando las vigas y bajando a la siguiente caja — nunca empalmes sueltos ni ranuras horizontales en yeso cerrado.</figcaption>
    </figure>
    <div class="two">
      <div class="callout hold">
        <strong>Pausas activas y nivel sobre contrapiso (+t):</strong>
        <ul>
          <li><strong>Alimentador y muescas laterales (Pausa):</strong> El alimentador de 80 A (#4 Cu en EMT 1″), muescas del lado norte y cierre del muro siguen en pausa por revisión de PG&amp;E y pastilla principal. Enrolle cables rotulados de Etapa 1 junto a la bahía; nunca entre por detrás del gabinete.</li>
          <li><strong>Separación Etapa 2:</strong> Deje los circuitos 11 a 14 desconectados del subtablero y los cuatro tubos EMT vacíos ahora.</li>
          <li><strong>Escotilla Puerta 4 (Pausa) y nivel:</strong> Solo trace el vano de 24″ × 36″ (sin cortar vigas). Sume espesor de piso <strong>+t (~3/4″)</strong> sobre contrapiso en Cocina y Lavandería; Baño mide sobre loseta y cuartos de yeso cerrado miden sobre el zoclo actual de 9 1/2″.</li>
        </ul>
      </div>
      <div>
        <table>
          <thead><tr><th>Lámina</th><th>Alcance en este juego de obra</th><th>Circuitos</th></tr></thead>
          <tbody>
            <tr><td><strong>E-02, E-03</strong></td><td>Salidas del Subtablero Comedor, 4 tubos y directorio 1–20</td><td>1 a 20</td></tr>
            <tr><td><strong>E-04, E-05</strong></td><td>Etapa 1 Cocina: muro Este refrig. y muro Sur tarja</td><td>1, 2A, 3, 4, 5</td></tr>
            <tr><td><strong>E-06</strong></td><td>Etapa 1 Cocina: muro Oeste estufa y luces de cocina</td><td>2B, 6, 7, 8</td></tr>
            <tr><td><strong>E-07, E-08</strong></td><td>Etapa 2 cadenas de cuartos y franja horiz. de 4″</td><td>11, 12</td></tr>
            <tr><td><strong>E-09, E-10</strong></td><td>Etapa 2 Baño, Lavandería, luces, cajas ático y THHN</td><td>13, 14, 8</td></tr>
            <tr><td><strong>E-11, E-12</strong></td><td>Opciones abiertas, manuales OEM, materiales y cierre</td><td>Todos</td></tr>
          </tbody>
        </table>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-01", 1, total,
        "E-01 · Planta eléctrica general, etapas e índice de láminas",
        "Referencia de obra de doce láminas para Etapa 1 de cocina, el Subtablero Comedor de 20 espacios, cuatro tubos EMT superiores, cajas metálicas aterrizadas en ático y circuitos Etapa 2.",
        b1,
    ))

    # ---------------- E-02: Frente del Subtablero, Salidas y Cajas de Tubos ----------------
    rows_e02 = [
        ("Fondo (5 salidas)", "Circuitos 1, 2A, 3, 4, 5", "Cinco salidas de 1/2″ con conectores plásticos NM a presión hacia bahía abierta", "5 NM"),
        ("Tope, borde norte (1″ del N)", "Atado: 2B, 6, 7", "Junto al poste norte; un conector 3/4″ listado para tres cables NM-B (o dos juntos)", "1 NM"),
        ("Tope, norte ext. (1 1/4″ del N)", "Tubo D (EMT 1″)", "Reserva vacía recta a JB-CONDUIT-D (4-11/16″ metal, 42 pulg³), garganta aislada + guía", "1 EMT"),
        ("Tope, norte int. (2 1/2″ del N)", "Circuito 8 luces", "Salida 1/2″–3/4″ pasando Caja D hacia Caja de Luz Cocina (4-11/16″ metal, 42 pulg³)", "1 NM"),
        ("Tope, centro (7 1/8″)", "Tubo B (EMT 1 1/4″)", "Tramo recto vacío a JB-CONDUIT-B (6×6×4 metal, 144 pulg³) para estufa 240 V futura", "1 EMT"),
        ("Tope, centro-sur (2 5/8″ del S)", "Tubo C (EMT 1 1/4″)", "Reserva vacía a JB-CONDUIT-C (6×6×4 metal, 144 pulg³, montada más alta sobre Caja B)", "1 EMT"),
        ("Tope, borde sur (1″ del S)", "Circuitos 9 y 10", "Dos salidas 1/2″–3/4″ junto al poste sur reservadas para contratista de calefacción", "Clima"),
        ("Costado sur (2 5/8″ abajo)", "Tubo A (EMT 1″)", "Roldanas reductoras 1 1/4″–1″, barreno 1 3/8″ al centro del poste sur, codo 90° a Caja A", "1 EMT"),
        ("Costado norte", "Alimentador 80 A", "80 A (#4 AWG Cu fases/neutro, #8 tierra en EMT 1″); muesca lateral en pausa", "Pausa"),
    ]
    tr_e02 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(w)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(d)}</td><td class='nowrap'>{esc(n)}</td></tr>"
        for w, c, d, n in rows_e02
    )
    b2 = f"""
    <figure>
      {svg_e02_panel_and_conduits()}
      <figcaption>Eaton BRP20L125G (centro de carga 125 A a zapatas, frente BRPX2A20L1F, escalado de Eaton CA08100002E pág. 33 — verifique salidas físicas con cinta antes de barrenar solera). Deje espacio libre frontal de 30″ A × 36″ F × 78″ Al (SFEC 110.26(A)); palanca superior ~72 1/2″ NPT (bajo límite de 79″, CEC 240.24(A)).</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Cara y distancia</th><th>Tramo asignado</th><th>Conector, barreno en poste/solera y caja metálica destino</th><th>Cant.</th></tr>
      </thead>
      <tbody>{tr_e02}</tbody>
    </table>
    <div class="callout">
      <strong>Fleje en solera superior, sello ígneo y ajuste por agrupamiento de 3 cables:</strong>
      <p>Barrene 1 3/4″ en solera para EMT 1 1/4″ (coloque fleje de acero al frente) y 1 3/8″ para EMT 1″; selle todo paso en solera con sellador cortafuego. El atado superior (2B Amarillo 12/2 + 6 y 7 Blanco 14/2 suma 6 conductores activos al 80%, CEC 334.80) deja #12 en 24 A (cubre 20 A) y #14 en 20 A (cubre 15 A).</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-02", 2, total,
        "E-02 · Salidas del Subtablero Comedor y cuatro tubos superiores",
        "Disposición frontal medida desde el Comedor (Izquierda: Sur, Derecha: Norte) y fila de cinco cajas metálicas aterrizadas sobre respaldo encima del subtablero.",
        b2,
    ))

    # ---------------- E-03: Directorio Completo de Pastillas 1-20 ----------------
    rows_e03 = [
        ("1", "Cubierta #1", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Amarillo 12/2"), "Fondo", status_pill("s1", "Etapa 1"), "Cubierta este cocina: E1 (8″ N) y E2 (45″ N), GFCI 20 A horiz. solo LINE"),
        ("2", "Cubierta #2", "20 A AFCI (BRN120AFCS)", wire_pill("y", "12/2 ×2 Amar."), "2A inf / 2B sup", status_pill("s1", "Etapa 1"), "Se divide en tablero (Wago 221-413): 2A sur S1, S2 y 2B oeste W1, W2 (LINE)"),
        ("3", "Refrigerador", "20 A Doble func. (BRN120A1CS)", wire_pill("y", "Amarillo 12/2"), "Fondo", status_pill("s1", "Etapa 1"), "Haier QJS15HYRFS: caja 1-gang al paño a 12″ NPT borde norte (76″ N)"),
        ("4", "Lavavajillas", "20 A AFCI (BRN120AFCS)", wire_pill("y", "Amarillo 12/2"), "Fondo (30″)", status_pill("op", "ABIERTO"), "Lavavajillas 24″ (modelo sin elegir): GFCI 20 A izq. bajo tarja LINE, neutro propio"),
        ("5", "Triturador", "15 A AFCI (BRN115AFCS)", wire_pill("w", "Blanco 14/2"), "Fondo (30″)", status_pill("op", "ABIERTO"), "GFCI 15 A der. bajo tarja LINE (Opc. A botón de aire; Opc. B ninguno)"),
        ("6", "Estufa de gas", "15 A AFCI o Doble func. (ABIERTO)", wire_pill("w", "Blanco 14/2"), "Tope N atado", status_pill("op", "ABIERTO"), "Viking VGCC5304BSS: contacto dentro de gabinete der. (sin caja detrás)"),
        ("7", "Campana", "15 A AFCI + seguro palanca", wire_pill("w", "Blanco 14/2"), "Tope N atado", status_pill("s1", "Etapa 1"), "Zephyr Savona ZSA-E30AS: conexión directa en caja a 83″–86″ NPT"),
        ("8", "Luces unidad", "15 A AFCI (BRN115AFCS)", wire_pill("w", "Blanco 14/2"), "Tope N (2 1/2″)", status_pill("s1", "Etp 1 / 2"), "Luz central cocina + 1 colgante ahora; Comedor, Sala, Rec., Pasillo después"),
        ("9", "Calefactor", "Según placa (Clima)", wire_pill("g", "Alcance clima"), "Tope S (1″)", status_pill("hv", "Clima"), "Calefactor Carrier/Bryant 45,000 BTU y desconectador por contratista"),
        ("10", "Contacto ático", "ABIERTO: clima o cuadrilla", wire_pill("g", "ABIERTO dueña"), "Tope S (1″)", status_pill("op", "ABIERTO"), "Contacto servicio GFCI 120 V a máx. 25 pies del calefactor; luz por clima"),
        ("11", "Cuartos A", "20 A AFCI (BRN120AFCS)", wire_pill("t", "#12 THHN desp."), "Costado sur A", status_pill("s2", "Etapa 2"), "Sala (LN-1, LS-W, LS-E) + Recámara (B3, B1, B2) horiz., tapados en JB-COMMON"),
        ("12", "Cuartos B", "20 A AFCI (BRN120AFCS)", wire_pill("t", "#12 THHN desp."), "Costado sur A", status_pill("s2", "Etapa 2"), "Comedor (O-1, O-2, O-3; muro O libre) + Pasillo H1, tapados en JB-COMMON"),
        ("13", "Baño", "20 A termomag. (BR120)", wire_pill("t", "#12 THHN desp."), "Costado sur A", status_pill("s2", "Etapa 2"), "Contactos, luces y extractor del Baño (ver E-09), tapados en JB-BATH"),
        ("14", "Lavandería", "20 A Doble func. (BRN120A1CS)", wire_pill("t", "#12 THHN desp."), "Costado sur A", status_pill("s2", "Etapa 2"), "Contacto dúplex 20 A LG WKG101HVA a 18″ NPT muro fondo, JB-LAUNDRY"),
        ("15, 17", "Reserva par I", "Par bipolar libre (izq.)", wire_pill("g", "Tubo B/C/D"), "EMT sup.", status_pill("hv", "Reserva"), "Par 240 V izq. (estufa 240 V futura por Tubo B tras cálculo de 80 A)"),
        ("16, 18", "Reserva par D", "Par bipolar libre (der.)", wire_pill("g", "Tubo B/C/D"), "EMT sup.", status_pill("hv", "Reserva"), "Par 240 V der. agrupado al fondo de las barras"),
        ("19, 20", "Reservas inf.", "Dos espacios libres al fondo", wire_pill("g", "Tubo B/C/D"), "EMT sup.", status_pill("hv", "Reserva"), "6 reservas libres 15–20; detectores humo/CO y bajo voltaje usan 0 espacios"),
    ]
    tr_e03 = "".join(
        f"<tr><td class='nowrap'><strong>{sp}</strong></td><td>{esc(nm)}</td>"
        f"<td>{esc(brk)}</td><td>{cab}</td><td>{esc(ex)}</td><td>{st}</td><td>{esc(sv)}</td></tr>"
        for sp, nm, brk, cab, ex, st, sv in rows_e03
    )
    b3 = f"""
    <table class="dir-table">
      <colgroup>
        <col style="width: 6.2%">
        <col style="width: 10.8%">
        <col style="width: 18.0%">
        <col style="width: 14.8%">
        <col style="width: 9.2%">
        <col style="width: 8.8%">
        <col style="width: 32.2%">
      </colgroup>
      <thead>
        <tr><th>Esp.</th><th>Circuito</th><th>Pastilla Eaton Tipo BR</th><th>Cable</th><th>Salida</th><th>Etapa</th><th>Equipos alimentados y notas de protección</th></tr>
      </thead>
      <tbody>{tr_e03}</tbody>
    </table>
    <figure>
      {svg_e03_split_strip()}
    </figure>
    """
    sheets.append(sheet_wrap(
        "E-03", 3, total,
        "E-03 · Directorio completo 1 a 20 del Subtablero Comedor",
        "Horario continuo 1 a 20 sin huecos: 1 a 8 Etapa 1 cocina y luces, 9 y 10 calefacción, 11 a 14 Etapa 2 cuartos (por Tubo A en THHN después) y 15 a 20 reservas libres.",
        b3,
    ))

    # ---------------- E-04: Cocina Muro Este Refrigerador ----------------
    rows_e04 = [
        ("E1", "1 · Cubierta #1", "8″ N de SE (rango 4″–12″ N)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. (22 pulg³)", "GFCI 20 A (GFTR2) en LINE; libra bahía 13″, cubre esquina + 16″ Sur"),
        ("E2", "1 · Cubierta #1", "45″ N de SE (rango 32″–52″ N)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. (22 pulg³)", "GFCI 20 A en LINE; a máx. 24″ del borde 56″ N junto al refrig."),
        ("REF", "3 · Refrigerador", "76″ N de SE (rango 68″–79″ N)", "12″ NPT (12 3/4″ contrap.)", "1-gang plástica al paño (no sumida)", "Contacto 20 A TR sencillo; pastilla doble función BRN120A1CS"),
    ]
    tr_e04 = "".join(
        f"<tr><td><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e04
    )
    b4 = f"""
    <figure>
      {svg_e04_kitchen_east_full()}
      <figcaption>Muro Este de la cocina visto desde adentro hacia el Este (escala X e Y igual). Mida alturas sobre cubierta de 36″ (centro sugerido 8″ sobre cubierta a 44″ NPT, rango 42″–48″ NPT, límite CEC 210.52(C) 20″ sobre cubierta).</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Caja</th><th>Circuito</th><th>Posición inicial y rango</th><th>Altura centro (+t)</th><th>Tipo de caja</th><th>Accesorio y notas de cableado</th></tr>
      </thead>
      <tbody>{tr_e04}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-04", 4, total,
        "E-04 · Etapa 1 Cocina: muro Este del refrigerador (Circuitos 1 y 3)",
        "Los circuitos 1 y 3 salen por debajo del subtablero y corren a nivel detrás de los gabinetes bajos (a 34″ y 24″ NPT), dejando 13″–27 1/2″ N × 53″–77″ NPT libre de tornillos.",
        b4,
    ))

    # ---------------- E-05: Cocina Muro Sur Tarja ----------------
    rows_e05 = [
        ("S1", "2A · Cubierta #2", "30″ O de SE (rango 26″–38″ O)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. en refuerzo", "GFCI 20 A en LINE; verifique tubo aislado ~20″ O y libre 3″"),
        ("S2", "2A · Cubierta #2", "55″ O de SE (rango 48″–62″ O)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. en refuerzo", "GFCI 20 A en LINE; a máx. 48″ de S1, libre de marco ventana"),
        ("DW / GD", "4 y 5 · Bajo tarja", "76″ O de SE (rango 74″–98″ O)", "15″ NPT (15 3/4″ contr.; 14″–20″)", "2-gang plástica prof. (34 pulg³)", "Izq.: GFCI 20 A (#4 DW); Der.: GFCI 15 A (#5 GD); neutros separados"),
    ]
    tr_e05 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e05
    )
    b5 = f"""
    <figure>
      {svg_e05_kitchen_south_full()}
      <figcaption>Muro Sur de la tarja viendo al Sur (escala X e Y igual). Una sola fila barrenada a 30″ NPT (30 3/4″ contrapiso) lleva 2A, 4 y 5 por la esquina SE. Bajo la tarja una únicamente las tierras desnudas de 4 y 5 en un Wago 221-415; fases y neutros separados.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>Caja</th><th>Circuito</th><th>Posición inicial y rango</th><th>Altura centro (+t)</th><th>Tipo de caja</th><th>Accesorio y notas de cableado</th></tr>
      </thead>
      <tbody>{tr_e05}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-05", 5, total,
        "E-05 · Etapa 1 Cocina: muro Sur de tarja y esquina SE (2A, 4 y 5)",
        "El Circuito 2 Cable A, Lavavajillas 4 y Triturador 5 comparten la fila barrenada a 30″ por la esquina SE; S1 y S2 van horizontales sobre el nuevo refuerzo del antiguo nicho.",
        b5,
    ))

    # ---------------- E-06: Cocina Muro Oeste Estufa y Luces ----------------
    rows_e06 = [
        ("W1", "2B · Cubierta #2", "9″ N del escalón S (4″–14″ N)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. + 1″ azulejo", "GFCI 20 A en LINE; baja del atado y cruza a nivel hacia W2"),
        ("W2", "2B · Cubierta #2", "57″ N del escalón S (52″–62″ N)", "44″ NPT (44 3/4″ contrap.)", "1-gang plástica horiz. + 1″ azulejo", "GFCI 20 A en LINE; cubierta derecha junto a estufa"),
        ("RG-1", "6 · Estufa gas", "56″ N del escalón S (50″–64″ N)", "16″ NPT (16 3/4″ contr.; 12″–20″)", "1-gang plástica fondo gab. der.", "Clavija 4 pies Viking VGCC5304BSS en gab. der. (prot. A/B ABIERTA)"),
        ("Est. 240 V", "Ruta Tubo B", "41″ N (fuera de zona gas 0″–18″)", "14″ NPT (14 3/4″ contr.; 12″–18″)", "EMT 1″ a caja metal 4-11/16″ (42 p³)", "Guía + tapa ciega; THHN trenzado futuro desde JB-CONDUIT-B"),
        ("HD-1", "7 · Campana", "33″ ± 2 1/4″ N del escalón S", "83″–86″ NPT (83 3/4″–86 3/4″)", "1-gang existente 1″ saliente", "Zephyr Savona ZSA-E30AS conexión directa + seguro BRLWCS"),
        ("SW-ENTRY", "8 · Luces", "6″ Oeste de esquina NE", "48″ NPT (48 3/4″ contrap.)", "2-gang plástica prof. (22 de 34 p³)", "Dos atenuadores simples (ABIERTO); Wago 1× 221-413, 2× 415, 2× 412"),
        ("KIT-MAIN / PEND", "8 · Luces", "Centro y 87″ O × 13″ afuera", "Plafón / pantalla 68″ NPT", "Dos cajas techo 24 pulg³", "Aten. 1: luz central (sin elegir); Aten. 2: 1 colgante tarja"),
    ]
    tr_e06 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td class='nowrap'>{esc(c)}</td><td>{esc(s)}</td><td>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for b, c, s, h, bx, n in rows_e06
    )
    b6 = f"""
    <figure>
      {svg_e06_kitchen_west_lights()}
      <figcaption>Izquierda: muro Oeste de estufa medido al Norte desde el escalón Sur (tablaroca 1/2″ junto a HardieBacker 500 de 1/2″ detrás de la estufa Viking 30″ sin calzas; gabinete izq. 0″–18″ N aloja llave de gas, gabinete der. aloja contacto de estufa). Derecha: Circuito 8 luces de cocina.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Caja</th><th>Circuito</th><th>Posición y margen en obra</th><th>Altura centro (+3/4″ contrap.)</th><th>Especificación de caja</th><th>Equipo / luminaria y notas de protección</th></tr>
      </thead>
      <tbody>{tr_e06}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-06", 6, total,
        "E-06 · Etapa 1 Cocina: muro Oeste de estufa y luces (2B, 6, 7 y 8)",
        "El atado continuo del borde norte (2B, 6, 7) cruza el ático y baja por el muro Oeste; el Circuito 8 corre como pasada independiente desde la caja de luz sobre el subtablero.",
        b6,
    ))

    # ---------------- E-07: Etapa 2 Pastilla 11 (Sala y Recámara) ----------------
    rows_e07 = [
        ("B3", "11A · Salto 1 (24 p)", "Recámara muro Sur", "Abertura actual en zoclo (medir)", "Sitio actual, horiz.", "Cambie caja vieja por plástica remodelación 20+ pulg³ sin tensión"),
        ("B1", "11A · Salto 2 (31 p)", "Recámara cabecera Norte", "Inicio 14 1/16″ E de clóset (10″–28″ E)", "Franja 4″ (~11 1/2″ piso)", "Buró oeste; centre 2″ sobre zoclo actual de 9 1/2″ (5/8″ libre)"),
        ("B2", "11A · Salto 3 (24 p)", "Recámara cabecera Norte", "Inicio 14 1/16″ O de NE (10″–28″ O)", "Franja 4″ (~11 1/2″ piso)", "Buró este; simétrico a B1 en muro cabecera de 122 1/8″"),
        ("LN-1", "11B · Salto 1 (27 p)", "Sala muro Norte", "Inicio ~70″ E de puerta (58″–84″ E)", "Franja 4″ (~11 1/2″ piso)", "Desfase mín. 1 bahía respecto a B3; libre de corrediza 33″"),
        ("LS-W", "11B · Salto 2 (39 p)", "Sala muro Sur (170″ med.)", "Centro paño O (24″–76″ E de SO)", "Franja 4″ (~11 1/2″ piso)", "Al oeste de chimenea; bajada desde ático con sello ígneo o cala"),
        ("LS-E", "11B · Salto 3 (28 p)", "Sala muro Sur (170″ med.)", "Centro paño E (12″–48″ E de chim.)", "Franja 4″ (~11 1/2″ piso)", "Al este de chimenea; fin de ramal Sala (bahía Este sin contactos)"),
    ]
    tr_e07 = "".join(
        f"<tr><td><strong>{esc(i)}</strong></td><td class='nowrap'>{esc(hp)}</td><td class='nowrap'>{esc(w)}</td><td>{esc(st)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(n)}</td></tr>"
        for i, hp, w, st, h, n in rows_e07
    )
    b7 = f"""
    <figure>
      {svg_e07_breaker11_plan_and_band()}
      <figcaption>Pastilla 11 (20 A AFCI BRN120AFCS, Amarillo 12/2 Cu NM-B): dos cadenas por ático (Recámara 79 pies, Sala 94 pies) tapadas con Wago 221-412 en JB-COMMON ahora. Todo contacto nuevo va horizontal en caja plástica de remodelación de 20+ pulg³ centrado 2″ sobre el zoclo existente.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>ID</th><th>Ramal y salto</th><th>Cuarto y muro</th><th>Posición inicial y margen</th><th>Altura (piso actual)</th><th>Caja, holgura de moldura y pesca</th></tr>
      </thead>
      <tbody>{tr_e07}</tbody>
    </table>
    """
    sheets.append(sheet_wrap(
        "E-07", 7, total,
        "E-07 · Etapa 2 Pastilla 11: cadenas en Sala y Recámara",
        "Seis contactos horizontales 20 A TR en dos ramales caja a caja desde JB-COMMON — cada salto sube por la solera superior, cruza las vigas y baja por la siguiente bahía.",
        b7,
    ))

    # ---------------- E-08: Etapa 2 Pastilla 12 (Comedor y Pasillo H1) ----------------
    rows_e08 = [
        ("O-1", "12A · Salto 1 (18 p)", "Comedor muro Norte", "Inicio ~73 3/8″ E de NO (62″–86″ E)", "Franja 4″ (~11 1/2″ piso)", "Al este del vano al Pasillo; desfase mín. 1 bahía respecto a H1"),
        ("O-2", "12A · Salto 2 (31 p)", "Comedor muro Sur", "Centro paño O (12″–34″ E de SO)", "Franja 4″ (~11 1/2″ piso)", "Al oeste de la vitrina; mida borde real antes de calar"),
        ("O-3", "12A · Salto 3 (25 p)", "Comedor muro Sur", "Centro paño E (12″–30″ E de vitrina)", "Franja 4″ (~11 1/2″ piso)", "Al este de la vitrina; libre de cavidad corrediza de 33″"),
        ("H1", "12B · Ramal pasillo (19 p)", "Pasillo frente a Baño", "Frente a puerta Baño (~78″–96″ E)", "Franja 4″ sobre zoclo", "Muro del Pasillo opuesto al Baño; conserva zoclo de 9 1/2″"),
    ]
    tr_e08 = "".join(
        f"<tr><td><strong>{esc(i)}</strong></td><td class='nowrap'>{esc(hp)}</td><td class='nowrap'>{esc(w)}</td><td>{esc(st)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(n)}</td></tr>"
        for i, hp, w, st, h, n in rows_e08
    )
    b8 = f"""
    <figure>
      {svg_e08_breaker12_plan()}
      <figcaption>Pastilla 12 (20 A AFCI BRN120AFCS, Amarillo 12/2 Cu NM-B): ramal Comedor (O-1 a O-2 a O-3, ~74 pies) y ramal Pasillo (H1, ~19 pies), ambos tapados con Wago 221-412 dentro de JB-COMMON durante la Etapa 1.</figcaption>
    </figure>
    <table>
      <thead>
        <tr><th>ID</th><th>Ramal y salto</th><th>Cuarto y muro</th><th>Posición inicial y margen</th><th>Altura (piso actual)</th><th>Ubicación y notas de tabique</th></tr>
      </thead>
      <tbody>{tr_e08}</tbody>
    </table>
    <div class="callout">
      <strong>Pesca en muros de listón y yeso cerrado y aberturas antiguas:</strong>
      <p>Baje plomada por un barreno guía en la solera superior desde el ático para detectar cortafuegos intermedios; use bajada desde el ático (sellando con pasta cortafuego cada barreno en solera) o cala limpia local con resane. Marque las aberturas viejas sin uso para <strong>resanar</strong> tras comprobarlas muertas.</p>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-08", 8, total,
        "E-08 · Etapa 2 Pastilla 12: cadenas en Comedor y Pasillo H1",
        "Cuatro contactos horizontales 20 A TR en dos ramales desde JB-COMMON (tres en Comedor dejando libre el muro Oeste del subtablero, más H1 en Pasillo frente al Baño).",
        b8,
    ))

    # ---------------- E-09: Etapa 2 Baño (#13) y Lavandería (#14) ----------------
    rows_e09 = [
        ("V1", "13 · Aliment. 1 (18 p)", "Baño muro Oeste", "10″ N meta (zona segura 6″–13″ N)", "48″ NPT", "1-gang plástica (22 pulg³)", "GFCI esbelto 20 A (GFTR2); alimenta BFAN en LOAD (libra tina y B19)"),
        ("BFAN", "13 · De V1 LOAD (14 p)", "Baño plafón NO", "12 1/2″ E de O, 15″ S de N", "121 1/2″", "Caja integrada extractor", "Panasonic WhisperSense FV-0511VQC1 (movimiento + humedad)"),
        ("T1", "13 · Aliment. 2 (22 p)", "Baño muro Este", "73 7/16″ S de tina (68″–78″ S)", "13″ A / 14″ B", "1-gang plástica (esp. 2 7/8″)", "GFCI esbelto 20 A en LINE (bidet; ramal tendido); Opc. A/B ABIERTA"),
        ("BSW", "13 · Aliment. 3 (16 p)", "Mocheta Sur-Este", "16 5/16″ O de SE (12″–20″ O)", "48″ NPT", "2-gang plástica prof. (32 p³)", "Esp. 1: Lutron MS-VPS2H (hilo blanco a neutro); Esp. 2: apag. B20"),
        ("BLT", "13 · De BSW G1 (16 p)", "Baño plafón", "36 1/16″ E de O, 45″ S de N", "121 1/2″", "Southwire MSBFAN (24 p³)", "Luminaria central (modelo sin elegir), controlada por MS-VPS2H"),
        ("B20-R / L", "13 · De BSW G2 (26 p)", "Baño muro Oeste", "7 1/2″ N (R) y 38″ N (L)", "65″ NPT", "Dos redondas 4″ plást. (1 1/2″+)", "Arbotantes AllModern Evelien (18+ pulg³), 4 focos LED GE T10"),
        ("LAUN", "14 · A JB-LAUNDRY", "Lavandería Este", "18 1/8″ S centro (14″–22″ S)", "18″ NPT (+3/4″)", "1-gang ya instalada", "Contacto dúplex 20 A TR para LG WKG101HVA; pastilla BRN120A1CS"),
    ]
    tr_e09 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(d)}</strong></td><td>{esc(c)}</td><td>{esc(w)}</td><td>{esc(s)}</td><td class='nowrap'>{esc(h)}</td><td>{esc(bx)}</td><td>{esc(n)}</td></tr>"
        for d, c, w, s, h, bx, n in rows_e09
    )
    b9 = f"""
    <figure>
      {svg_e09_bath_and_laundry_measured()}
      <figcaption>Alzados interiores medidos y localizador del Baño a escala X e Y igual. El Circuito 13 (20 A BR120, rama exclusiva de baño exenta de AFCI según CEC 210.12(B)) suma 112 pies de Amarillo 12/2 ahora en 3 llegadas tapadas en JB-BATH, más 32 pies después a JB-CONDUIT-A.</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>ID</th><th>Tramo y largo</th><th>Ubicación</th><th>Posición y margen</th><th>Altura</th><th>Caja</th><th>Equipo, manual y notas de conexión</th></tr>
      </thead>
      <tbody>{tr_e09}</tbody>
    </table>
    <div class="callout hold">
      <strong>Verificación obligatoria en muro Oeste antes de cerrar — zona de tina V1 (CEC 406.9(C)):</strong> La zona prohibida de 36″ de la tina (20″–56″ N) baja hasta 0″ NPT del piso, y el botiquín B19 ocupa 14 7/8″–30 5/8″ N (base a 50″ NPT) sobre el remate de lambrín a 43″. Confirme el cambio de V1 desde la marca previa de 24 1/2″ N a la zona verde segura en <strong>6″–13″ N (meta 10″ N) × 48″ NPT</strong> (mín. 2 3/4″ libres sobre el lambrín de 43″).
    </div>
    """
    sheets.append(sheet_wrap(
        "E-09", 9, total,
        "E-09 · Etapa 2 Pastillas 13 y 14: alzados de Baño y Lavandería",
        "Muro Oeste del Baño medido (zona prohibida de tina 0″–96″ y zona segura V1 6″–13″ N), opciones T1 en muro Este, localizador en planta y contacto de Lavandería a 18″ NPT.",
        b9,
    ))

    # ---------------- E-10: Cajas Metálicas en Ático, Guardacables, Luces y Tubo A ----------------
    rows_e10 = [
        ("JB-CONDUIT-A", "Sobre tablero (lado A)", "4-11/16″×2-1/8″ + ext. 1 1/2″", "71 1/2", "41 1/16", "Vacía ahora; después 4× 12/2 a 8× #12 THHN + #12 tierra", "8× Wago 221-412, 2× 221-415 + puente #12"),
        ("JB-CONDUIT-B", "Sobre tablero (centro B)", "6″×6″×4″ metal tapa tornillo", "144", "0 (17 1/2)", "Vacía con guía; THHN estufa 240 V futura (CEC 314.28 si #4+)", "Guía de jalado (reserva vacía)"),
        ("JB-CONDUIT-C", "Sobre tablero (sur C)", "6″×6″×4″ metal tapa tornillo", "144", "0", "Reserva vacía en respaldo (montada más alta para librar Caja B)", "Guía de jalado (reserva vacía)"),
        ("JB-CONDUIT-D", "Sobre tablero (norte D)", "4-11/16″×2-1/8″ metal", "42", "0", "Reserva vacía en respaldo con garganta aislada y guía", "Guía de jalado (reserva vacía)"),
        ("Caja Luz Cocina", "Sobre tablero, ext. N", "4-11/16″×2-1/8″ metal", "42", "29", "Etapa 1: alim. + 2-gang entrada; Etapa 2: +4 alim. 14/2 cuartos", "6× Wago 221-415 (2 puenteados/barra)"),
        ("JB-COMMON", "Troncal ático (11, 12)", "4-11/16″×2-1/8″ metal", "42", "32 5/8", "4× 12/2 ramales tapados ahora; +2× 12/2 a Caja A después", "8× Wago 221-412 ahora; 4× 413 + 2× 415"),
        ("JB-BATH", "Sobre Baño (13)", "4-11/16″×2-1/8″ metal", "42", "22 1/2", "3× 12/2 Baño (V1, T1, BSW) ahora; +1× 12/2 después", "6× Wago 221-412 ahora; 3× 221-415"),
        ("JB-LAUNDRY", "Sobre Lavandería (14)", "4″×2-1/8″ metal (en sitio)", "30 1/4", "13 1/2", "1× 12/2 WashTower tapado ahora; +1× 12/2 después", "2× Wago 221-412 ahora; 2× 412 + 1× 413"),
    ]
    tr_e10 = "".join(
        f"<tr><td class='nowrap'><strong>{esc(b)}</strong></td><td>{esc(l)}</td><td>{esc(sz)}</td><td class='num'>{esc(cp)}</td><td class='num'><strong>{esc(fl)}</strong></td><td>{esc(cb)}</td><td>{esc(wg)}</td></tr>"
        for b, l, sz, cp, fl, cb, wg in rows_e10
    )
    b10 = f"""
    <figure>
      {svg_e10_attic_hall_and_conduit_a()}
      <figcaption>Las ocho cajas de registro en ático son metálicas y aterrizadas (tornillo verde #10-32 + cola, accesibles según CEC 314.29). Ocho conductores activos #12 THHN en el Tubo A al 70% quedan en 21 A (cubren 20 A).</figcaption>
    </figure>
    <table class="compact-table">
      <thead>
        <tr><th>Caja metálica</th><th>Ubicación</th><th>Medida</th><th>Cap. (pulg³)</th><th>Uso (pulg³)</th><th>Conductores (CEC 314.16(B), más de 4 tierras +1/4)</th><th>Conectores Wago 221</th></tr>
      </thead>
      <tbody>{tr_e10}</tbody>
    </table>
    <p><strong>Re-alimentación 14/2 de luces de cuartos Etapa 2 (Circuito 8):</strong> Comedor (~43 pies), Sala (~58 pies), Recámara (~44 pies) y Pasillo (~45 pies 14/2 + 36 pies Blanco 14/3 en Opc. A, o ~48 pies 14/2 en Opc. B); neutro en cada apagador (CEC 404.2(C)), enrollados en Caja de Luz Cocina ahora.</p>
    """
    sheets.append(sheet_wrap(
        "E-10", 10, total,
        "E-10 · Volumen de cajas en ático, guardacables, luces y Tubo A",
        "Cálculo de volumen CEC 314.16 para las ocho cajas metálicas, tiras de madera 1×2 (CEC 334.23 / 300.4(E)), Opciones A y B de apagadores en Pasillo y conexión THHN.",
        b10,
    ))

    # ---------------- E-11: Decisiones Abiertas y Directorio Directo de Manuales OEM ----------------
    open_rows = [
        ("1 · Triturador (Past. 5)", "Opc. A: botón aire + Badger (barreno 1 1/4″); Opc. B: sin triturador", "14/2 y GFCI 15 A der. bajo tarja ahora", "Opción A"),
        ("2 · Protección estufa (6)", "Opc. A: GFCI 15 A en gab. der. + AFCI; Opc. B: TR + Doble func.", "Caja gab. der. (50″–64″ N) y 14/2 ahora", "Opción A (Viking)"),
        ("3 · Luces cocina (8)", "2 atenuadores simples + luz central y 1 colgante (sin elegir)", "Caja 2-gang 34 p³ y cajas techo ahora", "Deslizantes; pantalla 9″"),
        ("4 · Lavavajillas (Past. 4)", "Lavavajillas 24″ frente terminado (modelo sin elegir)", "12/2 20 A y GFCI izq. bajo tarja ahora", "Confirmar antes conex."),
        ("5 · Muros N y escalón", "Contacto adicional en muro Norte / Escalón (1 o 2) o regla gab.", "Definir con electricista antes de cerrar", "Revisión electricista"),
        ("6 · Contacto ático (10)", "Opc. A: instala contratista clima; Opc. B: cuadrilla corre 12/2 GFCI", "Espacio 10 y salida tope S reservados", "Opción A (clima)"),
        ("7 · Apag. cuartos y Pas. (8)", "Atenuadores vs apagadores; Pasillo Opc. A (2 apag., 14/3) vs B (1)", "Neutro en cajas; 14/3 si es Opc. A", "Atenuadores; Pas. Opc. A"),
        ("8 · Baño T1 y V1 (Past. 13)", "T1 (ya tendido) Opc. A horiz. 13″ vs B vert. 14″; mover V1 a 6″–13″ N", "Confirmar V1 y caja T1 antes de cerrar", "T1 Opc. A; V1 a 10″ N"),
        ("9 · Bajo volt. clóset y pas.", "Cable bajo voltaje en clóset Recámara; caja alta antigua Pasillo", "Dejar punta rotulada al ático; retener caja", "Punta ático; retener"),
    ]
    tr_open = "".join(
        f"<tr><td class='nowrap'><strong>{esc(i)}</strong></td><td>{esc(op)}</td><td>{esc(sh)}</td><td class='nowrap'>{esc(rc)}</td></tr>"
        for i, op, sh, rc in open_rows
    )
    manuals = [
        (
            "Subtablero y seguro",
            "Eaton BRP20L125G (BRPX2A20L1F) y BRLWCS",
            "125 A 20 espacios zapatas; seguro palanca #7",
            f"{mlink('Eaton-BRP20L125G-Spec-Sheet.pdf', 'PDF Tablero')} · {mlink('Eaton-BRP20L125G-and-BRLWCS-OEM-Spec-Reference.pdf', 'PDF Seguro')}",
        ),
        (
            "Pastillas derivadas",
            "Eaton BRN120AFCS, BRN115AFCS, BRN120A1CS, BR120",
            "Cola blanca BRN a barra neutra; BR120 en #13",
            mlink("Eaton-Type-BR-AFCI-DF-Breaker-Spec-Sheet.pdf", "PDF Pastillas"),
        ),
        (
            "GFCI muro y Wago",
            "Leviton Slim GFTR2 / GFTR1 y Wago 221-412/413/415",
            "GFCI solo LINE (V1 LOAD a BFAN); palancas 20 A",
            f"{mlink('Leviton-GFTR2-Slim-GFCI-Spec-Sheet.pdf', 'PDF GFTR2')} · {mlink('Leviton-GFTR2-GFTR1-Installation-Instructions.pdf', 'Instal.')} · {mlink('Wago-221-Series-Datasheet.pdf', 'PDF Wago')}",
        ),
        (
            "Refrig. (#3) y Estufa (#6)",
            "Haier QJS15HYRFS, Viking VGCC5304BSS, HardieBacker 500",
            "Caja al paño 12″ (#3); cordón 4 p gab. der. (#6)",
            f"{mlink('Haier-QJS15HYRFS-Installation-Manual.pdf', 'PDF Haier')} · {mlink('Viking-VGCC5304BSS-Installation-Manual.pdf', 'PDF Viking')} · {mlink('HardieBacker-500-Installation-Guide.pdf', 'Placa')}",
        ),
        (
            "Campana (#7) y Trit. (#5)",
            "Zephyr Savona ZSA-E30AS e InSinkErator Badger + STS",
            "415 W directo 83″–86″ (#7); botón aire Opc. A",
            f"{mlink('Zephyr-ZSA-E30AS-Installation-Manual.pdf', 'PDF Zephyr')} · {mlink('InSinkErator-Badger-Disposal-Installation-Manual.pdf', 'Badger')} · {mlink('InSinkErator-SinkTop-Air-Switch-STS-Installation-Manual.pdf', 'PDF STS')}",
        ),
        (
            "Baño (#13) y botiquín",
            "Panasonic FV-0511VQC1, Lutron MS-VPS2H, Evelien W009505111, GE T10, Ebern B19",
            "Extractor en V1 LOAD; blanco MS-VPS2H a neutro; B19 50″",
            f"{mlink('Panasonic-FV-0511VQC1-Installation-Instructions.pdf', 'Extractor')} · {mlink('Lutron-MS-OPS2-MS-VPS2-Vacancy-Switch-Spec-Sheet.pdf', 'Lutron')} · {mlink('AllModern-W009505111-Evelien-Sconce-Spec-Reference.pdf', 'Arbot.')} · {mlink('GE-Relax-HD-T10-E26-LED-Bulb-Spec-Reference.pdf', 'Foco')} · {mlink('Ebern-W117828521-Medicine-Cabinet-Spec-Reference.pdf', 'B19')}",
        ),
        (
            "Lavand., cajas y clima",
            "LG WKG101HVA, Southwire MSB1G y MSBFAN, Kidde P3010CU, Carrier (#9)",
            "Dos clavijas 120 V en dúplex 18″; alarmas 10 años",
            f"{mlink('LG-WKG101HVA-Builder-Spec-Sheet.pdf', 'PDF LG')} · {mlink('Southwire-MSB1G-Adjustable-Box-Spec-Sheet.pdf', 'MSB1G')} · {mlink('Southwire-MSBFAN-Fan-Fixture-Box-Spec-Sheet.pdf', 'MSBFAN')} · {mlink('Kidde-P3010CU-10Yr-Sealed-Smoke-CO-User-Guide.pdf', 'Kidde')} · {mlink('Carrier-II810SA-05-Installation-Manual.pdf', 'Calef.')}",
        ),
    ]
    tr_man = "".join(
        f"<tr><td class='nowrap'><strong>{esc(r)}</strong></td><td>{esc(m)}</td><td>{esc(req)}</td><td>{links}</td></tr>"
        for r, m, req, links in manuals
    )
    b11 = f"""
    <h2>Decisiones abiertas de la dueña (ambas opciones documentadas; la obra común avanza ahora)</h2>
    <table class="compact-table">
      <thead><tr><th>Punto abierto</th><th>Opciones viables en este juego</th><th>Se instala ahora igual</th><th>Recomendación</th></tr></thead>
      <tbody>{tr_open}</tbody>
    </table>
    <h2>Directorio de manuales OEM (Lavavajillas, luz central Cocina y BLT Baño aún sin elegir)</h2>
    <table class="compact-table">
      <thead><tr><th>Función / circuito</th><th>Marca y modelo exactos</th><th>Requisito eléctrico clave</th><th>PDFs en biblioteca</th></tr></thead>
      <tbody>{tr_man}</tbody>
    </table>
    <p><strong>Retiro de circuitos del tablero viejo:</strong> Se retiran todos los circuitos del tablero existente excepto la <strong>luz actual del clóset de lavandería</strong> (rastrear antes de desconectar líneas vivas). Dos detectores Kidde P3010CU sellados de 10 años (uno en cableado existente y uno de batería) y el cable de bajo voltaje del clóset ocupan 0 espacios en el subtablero.</p>
    """
    sheets.append(sheet_wrap(
        "E-11", 11, total,
        "E-11 · Decisiones abiertas de la dueña y directorio de manuales OEM",
        "Cada decisión abierta incluye ambas opciones para no frenar el tendido; cada equipo, luminaria, pastilla y caja enlaza directo a su manual PDF verificado.",
        b11,
    ))

    # ---------------- E-12: Cuantificación de Materiales y Lista Previa al Cierre ----------------
    takeoff = [
        ("Amarillo 12/2 Cu NM-B", "Etapa 1 cocina (1, 2A, 2B, 3, 4) + Etapa 2 cuartos (11, 12, 13, 14 + tramos a Caja A)", "~215 p Etp 1 + ~440 p Etp 2"),
        ("Blanco 14/2 y 14/3 NM-B", "Cocina (5, 6, 7, 8: ~165 p) + luces cuartos Etapa 2 (~190 p 14/2) + Pas. Opc. A (36 p 14/3)", "~355 p 14/2 · 36 p 14/3"),
        ("#12 THHN (Etapa 2 desp.)", "Jalado por Tubo A de JB-CONDUIT-A al subtablero: 4 fases (2 neg., 2 roj.), 4 blancos, 1 verde", "9 × 10 pies Cu"),
        ("Tubos EMT y herrajes", "3× 10 pies EMT 1″ (Tubos A, D + bajada estufa futura), 2× 10 pies EMT 1 1/4″ (B, C), codo 90° 1″, coples, conectores aislados, abrazaderas, roldanas reductoras 1 1/4″–1″, guías", "5 tramos EMT + herrajes"),
        ("Cajas metálicas aterriz.", "2× 6×6×4 tapa tornillo (B, C); 6× 4-11/16″×2-1/8″ + tapas (A, D, Luz, Common, Baño + estufa futura); 1× ext. 1 1/2″ (A); 1× 4″×2-1/8″ (en sitio, Lavand.); tornillos verdes; respaldo", "8 ático + 1 muro + ext."),
        ("Cajas plásticas muro/techo", "Cajas 1-gang 20–22+ pulg³ para paso y GFCI (Southwire MSB1G 18 1/2 pulg³ solo en fin de línea), 3× 2-gang prof. (32–34 p³), 2× redondas 4″ plást. arbotantes (1 1/2″+), MSBFAN 24 p³, conectores", "~23× 1-g · 3× 2-g · 9× red."),
        ("Pastillas Eaton BR", "BRP20L125G en sitio; 5–6× BRN120AFCS, 3–4× BRN115AFCS, 2–3× BRN120A1CS/115A1CS (colas blancas a barra neutra), 1× BR120 (#13), 1× seguro palanca BRLWCS (#7)", "12–13 pastillas + seguro"),
        ("Accesorios, Wagos y prot.", "9–10× GFTR2 20 A, 1–2× GFTR1 15 A, 12× TR 20 A, 0–1× TR 15 A (#6 Opc. B), MS-VPS2H, apagadores/atenuadores, 2× Kidde P3010CU; Wago ~34× 412, 10× 413, 18× 415; placas 1/16″, sello ígneo, tiras 1×2", "Revisar existencia en obra"),
    ]
    tr_to = "".join(
        f"<tr><td class='nowrap'><strong>{esc(k)}</strong></td><td>{esc(d)}</td><td class='nowrap'><strong>{esc(q)}</strong></td></tr>"
        for k, d, q in takeoff
    )
    b12 = f"""
    <h2>Cuantificación consolidada de materiales (verifique existencia en sitio antes de pedir)</h2>
    <table class="compact-table">
      <thead><tr><th>Categoría</th><th>Especificación y asignación por circuito</th><th>Cantidad prevista</th></tr></thead>
      <tbody>{tr_to}</tbody>
    </table>
    <div class="two">
      <div class="callout">
        <strong>Revisión antes de cerrar — Etapa 1 y muros abiertos:</strong>
        <ul>
          <li>Espesor de piso <strong>+t (~3/4″)</strong> sumado en cajas de Cocina y Lavandería; Baño medido sobre loseta.</li>
          <li>Muro Este <strong>13″–27 1/2″ N × 53″–77″ NPT</strong> sin tornillos; E1 en 4″–12″ N; placas de acero 1/16″ arriba de 77″.</li>
          <li>Tubos <strong>A, B, C, D</strong> en cajas metálicas aterrizadas con guías, vacíos ahora; solera con sello cortafuego.</li>
          <li>Colas blancas BRN en barra neutra aislada; neutros 4 y 5 separados bajo tarja; contacto estufa en gabinete der.</li>
        </ul>
      </div>
      <div class="callout">
        <strong>Revisión antes de cerrar — Etapa 2, ático y registros:</strong>
        <ul>
          <li>Puntas Etapa 2 (11–14 y luces cuartos) tapadas con Wago 221-412 en cajas metálicas; nada de 11–14 en tablero ahora.</li>
          <li>Tiras de madera 1×2 atornilladas solo a vigas dentro de 6 pies de escotilla, pasillo y cajas.</li>
          <li>Baño V1 en zona segura 6″–13″ N fuera de zona de tina 36″ y botiquín (B19); neutro MS-VPS2H en BSW; cable bajo voltaje de clóset tendido antes de cerrar.</li>
          <li>Colas de 18″ en tablero y 8″ en cajas, rotuladas en ambos extremos; anote medidas con cinta a muro abierto (fotos solicitadas).</li>
        </ul>
      </div>
    </div>
    """
    sheets.append(sheet_wrap(
        "E-12", 12, total,
        "E-12 · Cuantificación de materiales y lista previa al cierre",
        "Cantidades consolidadas de obra negra para Etapas 1 y 2 (verifique inventario en sitio antes de comprar) y verificaciones a muro abierto antes de colocar tablaroca.",
        b12,
    ))

    body_html = "\n".join(sheets)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Unidad 4 Eléctrico · Plan de Obra (Rev R14 · ES)</title>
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
