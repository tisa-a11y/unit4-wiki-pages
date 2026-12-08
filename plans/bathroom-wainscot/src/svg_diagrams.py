#!/usr/bin/env python3
"""Programmatic 1:1 / true-scale SVG diagram builders for Unit 4 Bathroom Wainscot Rev R5.

Reflects Owner Ruling RUL-20261207-40 ("Yes, 9-1/2 pine", zero crown):
  0.00"–0.125" (1/8") shim + #5093 silicone LAST
  0.125"–9.625" (9-1/2") flat primed solid pine baseboard
  9.625"–36.750" (27-1/8") 1x3 primed solid pine vertical stiles
  36.750"–42.250" (5-1/2") 1x6 primed solid pine top rail + #8167 cove
  42.250"–43.000" (3/4" x 1-1/2") primed solid pine cap nose flush w/ 43.00" windowsill
  0 LF ceiling crown · 0 MDF · 0 metal trim · Hallway H1 -> JB-BATH (#13) open-wall gate.
"""
from __future__ import annotations

import html
from typing import Any, Dict, List


def esc(val: Any) -> str:
    return html.escape(str(val if val is not None else ""), quote=True)


def tr(lang: str, en: str, es: str) -> str:
    return es if lang == "es" else en


def scale_bar_svg(x: float, y: float, px_per_in: float, inches: int, lang: str, label_prefix: str = "1:1") -> str:
    seg = 12 if inches >= 24 else (6 if inches >= 12 else 1)
    n = max(1, inches // seg)
    parts: List[str] = []
    title = tr(lang, f"EQUAL SCALE ({label_prefix})", f"ESCALA {label_prefix}")
    parts.append(f'<text x="{x + (inches * px_per_in) / 2:.1f}" y="{y - 5:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a2f">{esc(title)}</text>')
    for i in range(n):
        sx = x + i * seg * px_per_in
        sw = seg * px_per_in
        fill = "#1e3a2f" if i % 2 == 0 else "#ffffff"
        parts.append(f'<rect x="{sx:.1f}" y="{y:.1f}" width="{sw:.1f}" height="6.5" fill="{fill}" stroke="#0f172a" stroke-width="1.0"/>')
    parts.append(f'<text x="{x:.1f}" y="{y + 19:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">0</text>')
    if n >= 2:
        mid_in = (n // 2) * seg
        parts.append(f'<text x="{x + mid_in * px_per_in:.1f}" y="{y + 19:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">{mid_in}"</text>')
    parts.append(f'<text x="{x + n * seg * px_per_in:.1f}" y="{y + 19:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">{n * seg}"</text>')
    return "".join(parts)


def compass_svg(cx: float, cy: float, lang: str) -> str:
    w_lbl = "O" if lang == "es" else "W"
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        '<circle cx="0" cy="0" r="14" fill="#ffffff" stroke="#1e3a2f" stroke-width="1.5"/>'
        '<polygon points="0,-11 4.2,-2 0,-5 -4.2,-2" fill="#1e3a2f"/>'
        '<polygon points="0,11 4.2,2 0,5 -4.2,2" fill="#cbd5e1"/>'
        '<line x1="-11" y1="0" x2="11" y2="0" stroke="#1e3a2f" stroke-width="1.0"/>'
        '<text x="0" y="-18" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a2f">N</text>'
        '<text x="0" y="27" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">S</text>'
        '<text x="19" y="4" text-anchor="start" font-size="11.2" font-weight="700" fill="#475569">E</text>'
        f'<text x="-19" y="4" text-anchor="end" font-size="11.2" font-weight="700" fill="#475569">{w_lbl}</text>'
        '</g>'
    )


def pill_svg(cx: float, cy: float, text: str, bg: str = "#ffffff", stroke: str = "#cbd5e1", fg: str = "#0f172a", fs: float = 11.3, pad_x: float = 10.0) -> str:
    w = max(44.0, len(text) * (fs * 0.56) + pad_x * 2)
    h = fs + 7.0
    return (
        f'<g><rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3.5" fill="{bg}" stroke="{stroke}" stroke-width="1.1"/>'
        f'<text x="{cx:.1f}" y="{cy + fs * 0.34:.1f}" text-anchor="middle" font-size="{fs:.1f}" font-weight="800" fill="{fg}">{esc(text)}</text></g>'
    )


def common_defs(prefix: str) -> str:
    return (
        f'<defs>'
        f'<pattern id="{prefix}_stud" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
        f'<line x1="0" y1="0" x2="0" y2="8" stroke="#b45309" stroke-width="1.4" stroke-opacity="0.45"/></pattern>'
        f'<pattern id="{prefix}_fur" width="6" height="6" patternTransform="rotate(-45)" patternUnits="userSpaceOnUse">'
        f'<line x1="0" y1="0" x2="0" y2="6" stroke="#475569" stroke-width="1.3" stroke-opacity="0.5"/></pattern>'
        f'<pattern id="{prefix}_off" width="7" height="7" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">'
        f'<line x1="0" y1="0" x2="0" y2="7" stroke="#94a3b8" stroke-width="1.3"/></pattern>'
        f'<marker id="{prefix}_arr" viewBox="0 0 8 8" refX="4" refY="4" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
        f'<path d="M 0 1.2 L 7.5 4 L 0 6.8 z" fill="#1e3a2f"/></marker>'
        f'<marker id="{prefix}_arrRed" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
        f'<path d="M 0 1.2 L 7.5 4 L 0 6.8 z" fill="#b91c1c"/></marker>'
        f'</defs>'
    )


# ==============================================================================
# DIAGRAM 1: ROOM KEY PLAN (72-1/8" x 82-1/8", NORTH UP)
# ==============================================================================
def svg_key_plan(data: Dict[str, Any], lang: str, W: int = 540, H: int = 548) -> str:
    S = 3.65
    rw = 72.125 * S
    rh = 82.125 * S
    ox = 140.0
    oy = 56.0

    def bx(xin: float) -> float:
        return ox + xin * S

    def by(yin: float) -> float:
        return oy + yin * S

    p: List[str] = [
        f'<svg id="svg-key-plan" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("kp"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="19" text-anchor="middle" font-size="12.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '1. ROOM KEY PLAN — 72-1/8" × 82-1/8" (NORTH UP · 1:1)', '1. PLANTA LLAVE DEL BAÑO — 72-1/8" × 82-1/8" (NORTE ARRIBA · 1:1)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="36" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Green = 3 Dry 43" Primed Pine Walls (9-1/2" Base · 0 Crown)', 'Verde = 3 Muros Secos Pino 43" (Base 9-1/2" · 0 Cornisa)')) + '</text>',
        f'<rect x="{ox - 12:.1f}" y="{oy - 12:.1f}" width="{rw + 24:.1f}" height="{rh + 24:.1f}" fill="#e2e8f0" stroke="#475569" stroke-width="1.4"/>',
        f'<rect x="{ox:.1f}" y="{oy:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#fcfdfd" stroke="#0f172a" stroke-width="2.0"/>',
        f'<rect x="{ox:.1f}" y="{oy:.1f}" width="{66.0 * S:.1f}" height="{32.0 * S:.1f}" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>',
        f'<rect x="{ox + 13:.1f}" y="{oy + 11:.1f}" width="{66.0 * S - 26:.1f}" height="{32.0 * S - 22:.1f}" rx="6" fill="#ffffff" stroke="#60a5fa" stroke-width="1.2"/>',
        f'<rect x="{bx(66.0):.1f}" y="{oy:.1f}" width="{6.125 * S:.1f}" height="{32.0 * S:.1f}" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.2" stroke-dasharray="4,2"/>',
        f'<text x="{bx(33.0):.1f}" y="{by(14.5):.1f}" text-anchor="middle" font-size="11.4" font-weight="800" fill="#1e3a8a">'
        + esc(tr(lang, 'Kohler K-1821 Tub (66"×32")', 'Tina Kohler K-1821 (66"×32")')) + '</text>',
        f'<text x="{bx(33.0):.1f}" y="{by(22.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#1e40af">'
        + esc(tr(lang, 'Plain Square Apron · 22" AFF', 'Faldón Recto · 22" SNPT')) + '</text>',
        f'<line x1="{ox - 6:.1f}" y1="{by(35.0):.1f}" x2="{ox + 16:.1f}" y2="{by(35.0):.1f}" stroke="#0284c7" stroke-width="2.4"/>',
        f'<line x1="{bx(72.125) - 16:.1f}" y1="{by(35.0):.1f}" x2="{bx(72.125) + 6:.1f}" y2="{by(35.0):.1f}" stroke="#0284c7" stroke-width="2.4"/>',
        f'<rect x="{ox - 12:.1f}" y="{by(5.0):.1f}" width="12" height="{28.0 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>',
        f'<rect x="{ox:.1f}" y="{by(4.0):.1f}" width="5.5" height="{31.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.1"/>',
        f'<rect x="{ox - 12:.1f}" y="{by(44.0):.1f}" width="12" height="{26.0 * S:.1f}" fill="url(#kp_stud)" stroke="#b45309" stroke-width="1.2"/>',
        f'<rect x="{ox:.1f}" y="{by(45.0):.1f}" width="{18.0 * S:.1f}" height="{24.0 * S:.1f}" rx="5" fill="#ffffff" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>',
        f'<rect x="{ox:.1f}" y="{by(49.0):.1f}" width="{3.54 * S:.1f}" height="{15.75 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        f'<rect x="{bx(72.125 - 1.625):.1f}" y="{by(35.0):.1f}" width="{1.625 * S:.1f}" height="{47.125 * S:.1f}" fill="url(#kp_fur)" stroke="#334155" stroke-width="1.3"/>',
        f'<ellipse cx="{bx(59.0):.1f}" cy="{by(58.5):.1f}" rx="{8.5 * S:.1f}" ry="{6.5 * S:.1f}" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>',
        f'<text x="{bx(59.0):.1f}" y="{by(59.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">WC</text>',
        f'<line x1="{ox + 2.5:.1f}" y1="{by(35.0):.1f}" x2="{ox + 2.5:.1f}" y2="{by(80.5):.1f}" stroke="#15803d" stroke-width="5.0"/>',
        f'<line x1="{bx(72.125 - 1.625) - 2.5:.1f}" y1="{by(35.0):.1f}" x2="{bx(72.125 - 1.625) - 2.5:.1f}" y2="{by(82.125) - 2.5:.1f}" stroke="#15803d" stroke-width="5.0"/>',
        f'<line x1="{bx(39.5):.1f}" y1="{by(82.125) - 2.5:.1f}" x2="{bx(72.125 - 1.625) - 2.5:.1f}" y2="{by(82.125) - 2.5:.1f}" stroke="#15803d" stroke-width="5.0"/>',
        f'<rect x="{bx(6.25):.1f}" y="{by(82.125) - 3:.1f}" width="{28.0 * S:.1f}" height="16" fill="#ffffff"/>',
        f'<rect x="{bx(1.0):.1f}" y="{by(82.125) - 4:.1f}" width="{5.25 * S:.1f}" height="4" fill="#fde68a" stroke="#92400e" stroke-width="1.0"/>',
        f'<rect x="{bx(34.25):.1f}" y="{by(82.125) - 4:.1f}" width="{5.25 * S:.1f}" height="4" fill="#fde68a" stroke="#92400e" stroke-width="1.0"/>',
        f'<line x1="{bx(6.25):.1f}" y1="{by(82.125) + 11:.1f}" x2="{bx(6.25):.1f}" y2="{by(82.125 + 28.0) + 11:.1f}" stroke="#92400e" stroke-width="3.0"/>',
        f'<path d="M {bx(6.25):.1f} {by(82.125 + 28.0) + 11:.1f} A {28.0 * S:.1f} {28.0 * S:.1f} 0 0 0 {bx(34.25):.1f} {by(82.125) + 11:.1f}" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5,3"/>',
        f'<rect x="{bx(54.0):.1f}" y="{by(82.125) - 8:.1f}" width="14" height="8" rx="1.5" fill="#1d4ed8"/>',
        f'<rect x="{bx(48.0):.1f}" y="{by(82.125) + 12:.1f}" width="16" height="8" rx="1.5" fill="#eab308" stroke="#713f12" stroke-width="1.2"/>',
        f'<line x1="{bx(32.0):.1f}" y1="{by(57.0):.1f}" x2="{bx(14.0):.1f}" y2="{by(57.0):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(26.0):.1f}" y="{by(54.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a2f">BW-03</text>',
        f'<line x1="{bx(36.0):.1f}" y1="{by(47.0):.1f}" x2="{bx(56.0):.1f}" y2="{by(47.0):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(44.0):.1f}" y="{by(44.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a2f">BW-04</text>',
        f'<line x1="{bx(46.0):.1f}" y1="{by(67.0):.1f}" x2="{bx(46.0):.1f}" y2="{by(78.0):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(46.0):.1f}" y="{by(64.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a2f">BW-05</text>',
        # Left margin callouts (x=124 -> plenty of room to x=0)
        f'<text x="124" y="{by(13.0):.1f}" text-anchor="end" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, '1×6 Pine Win', 'Vent. Pino 1×6')) + '</text>',
        f'<text x="124" y="{by(18.5):.1f}" text-anchor="end" font-size="11.2" font-weight="700" fill="#b91c1c">' + esc(tr(lang, '(0 MDF · 43" Sill)', '(0 MDF · Rep. 43")')) + '</text>',
        f'<text x="124" y="{by(35.0):.1f}" text-anchor="end" font-size="11.2" font-weight="800" fill="#0284c7">' + esc(tr(lang, '35" Tile Stop', 'Tope Azulejo 35"')) + '</text>',
        f'<text x="124" y="{by(54.0):.1f}" text-anchor="end" font-size="11.4" font-weight="800" fill="#15803d">' + esc(tr(lang, 'West ~45-1/2"', 'Oeste ~45-1/2"')) + '</text>',
        f'<text x="124" y="{by(59.5):.1f}" text-anchor="end" font-size="11.2" font-weight="700" fill="#166534">' + esc(tr(lang, '3 Bays + B19', '3 Tableros + B19')) + '</text>',
        f'<text x="124" y="{by(79.0):.1f}" text-anchor="end" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, 'West Tape 0"', 'Cinta 0" Oeste')) + '</text>',
        # Right margin callouts (bx(72.125)+15 = 418 -> 122px to W=540)
        f'<text x="{bx(72.125) + 15:.1f}" y="{by(35.0):.1f}" text-anchor="start" font-size="11.2" font-weight="800" fill="#0284c7">' + esc(tr(lang, 'East 0" (35" Stop)', 'Este 0" (Tope 35")')) + '</text>',
        f'<text x="{bx(72.125) + 15:.1f}" y="{by(51.0):.1f}" text-anchor="start" font-size="11.4" font-weight="800" fill="#15803d">' + esc(tr(lang, 'East ~47-1/8"', 'Este ~47-1/8"')) + '</text>',
        f'<text x="{bx(72.125) + 15:.1f}" y="{by(56.5):.1f}" text-anchor="start" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, '3 Bays on J-01', '3 Tab. + J-01')) + '</text>',
        f'<text x="{bx(72.125) + 15:.1f}" y="{by(62.0):.1f}" text-anchor="start" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '(1-5/8" Furring)', '(Tiras 1-5/8")')) + '</text>',
        f'<text x="{bx(72.125) + 15:.1f}" y="{by(80.0):.1f}" text-anchor="start" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, 'SE Corner = S 0"', 'Esq. SE = Sur 0"')) + '</text>',
        # Bottom callouts (centered inside open door swing & clear of door leaf)
        f'<text x="{bx(21.0):.1f}" y="{by(82.125) + 46:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, '28" Outward Door', 'Puerta 28" Afuera')) + '</text>',
        f'<text x="{bx(21.0):.1f}" y="{by(82.125) + 61:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '(Hinge W / Latch E)', '(Bis. O / Chapa E)')) + '</text>',
        f'<text x="{bx(59.0):.1f}" y="{by(82.125) + 36:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#15803d">' + esc(tr(lang, 'South Pier + BSW', 'Mocheta Sur + BSW')) + '</text>',
        f'<text x="{bx(59.0):.1f}" y="{by(82.125) + 52:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#854d0e">' + esc(tr(lang, 'Hall H1 -> JB-BATH', 'Pasillo H1->JB-BATH')) + '</text>',
        f'<text x="{bx(59.0):.1f}" y="{by(82.125) + 67:.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b91c1c">' + esc(tr(lang, 'WIRE OPEN WALL!', '¡CABLEAR ABIERTO!')) + '</text>',
        scale_bar_svg(210.0, H - 30.0, S, 36, lang, "1:1"),
        compass_svg(W - 44.0, H - 38.0, lang),
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# DIAGRAM 2A: WEST SINK WALL 1:1 FACE-ON ELEVATION (9-1/2" PINE BASE)
# ==============================================================================
def svg_west_elevation(data: Dict[str, Any], lang: str, W: int = 590, H: int = 540) -> str:
    S = 4.55
    ox = 74.0
    oy = 52.0
    top_aff = 88.0

    def wx(xin: float) -> float:
        return ox + xin * S

    def wy(aff: float) -> float:
        return oy + (top_aff - aff) * S

    wdata = data["walls"]["west"]
    p: List[str] = [
        f'<svg id="svg-west-elev" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("we"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '2A. WEST SINK WALL — 1:1 FACE-ON (45-1/2" · 3 BAYS · 9-1/2" PINE)', '2A. MURO OESTE LAVABO — ALZADO 1:1 (45-1/2" · 3 TABLEROS · PINO 9-1/2")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, '← Left 0" = South 1×6 Pine Casing | Facing West (CL = 22-3/4") | North 43" Sill →', '← Izq. 0" = Chambrana 1×6 | Mirando al Oeste (Eje 22-3/4") | Repisa 43" Norte →')) + '</text>',
        f'<rect x="{wx(-5.25):.1f}" y="{wy(82.0):.1f}" width="{5.25 * S:.1f}" height="{82.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>',
        f'<text x="{wx(-2.6):.1f}" y="{wy(56.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e" transform="rotate(-90 {wx(-2.6):.1f} {wy(56.0):.1f})">'
        + esc(tr(lang, '1×6 PINE CASING', 'CHAMBRANA PINO 1×6')) + '</text>',
        f'<rect x="{wx(0):.1f}" y="{wy(top_aff):.1f}" width="{45.5 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(top_aff):.1f}" width="{36.625 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#ecfdf5" stroke="#64748b" stroke-width="1.1"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(43.0):.1f}" width="{36.625 * S:.1f}" height="{43.0 * S:.1f}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>',
        f'<rect x="{wx(45.625):.1f}" y="{wy(43.0):.1f}" width="{2.0 * S:.1f}" height="{43.0 * S:.1f}" fill="#bae6fd" stroke="#0369a1" stroke-width="1.1"/>',
        f'<rect x="{wx(46.5):.1f}" y="{wy(81.0):.1f}" width="{31.0 * S:.1f}" height="{38.0 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>',
        f'<rect x="{wx(51.75):.1f}" y="{wy(76.0):.1f}" width="{20.5 * S:.1f}" height="{33.0 * S:.1f}" fill="#f1f5f9" stroke="#334155" stroke-width="1.4"/>',
        f'<line x1="{wx(51.75):.1f}" y1="{wy(59.5):.1f}" x2="{wx(72.25):.1f}" y2="{wy(59.5):.1f}" stroke="#334155" stroke-width="2.0"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(43.0):.1f}" width="{33.0 * S:.1f}" height="{0.75 * S:.1f}" fill="#d97706" stroke="#78350f" stroke-width="1.3"/>',
        f'<text x="{wx(62.0):.1f}" y="{wy(68.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#78350f">' + esc(tr(lang, 'Frosted Win', 'Ventana')) + '</text>',
        f'<text x="{wx(62.0):.1f}" y="{wy(64.2):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, '1×6 Pine', 'Pino 1×6')) + '</text>',
        f'<text x="{wx(62.0):.1f}" y="{wy(54.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#b91c1c">(0 MDF)</text>',
        f'<text x="{wx(62.0):.1f}" y="{wy(50.2):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '(0 Tile)', '(0 Azulejo)')) + '</text>',
        f'<rect x="{wx(50.125):.1f}" y="{wy(22.0):.1f}" width="{32.0 * S:.1f}" height="{22.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>',
        f'<line x1="{wx(50.125):.1f}" y1="{wy(20.5):.1f}" x2="{wx(82.125):.1f}" y2="{wy(20.5):.1f}" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="{wx(66.1):.1f}" y="{wy(12.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, 'K-1821 Tub (22")', 'Tina K-1821 (22")')) + '</text>',
        f'<text x="{wx(66.1):.1f}" y="{wy(8.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0369a1">' + esc(tr(lang, 'Square Apron', 'Faldón Recto')) + '</text>',
        f'<text x="{wx(64.0):.1f}" y="{wy(32.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">' + esc(tr(lang, '43" Wood Stool', 'Repisa 43"')) + '</text>',
        f'<text x="{wx(64.0):.1f}" y="{wy(28.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0284c7">' + esc(tr(lang, '+ 35" Wet Tile', '+ Azulejo 35"')) + '</text>',
        # LOCKED RUL-20261207-40 43" Primed Solid Pine Stack: 1/8" shim + 9-1/2" base (9-5/8") + 27-1/8" stile (36-3/4") + 5-1/2" rail (42-1/4") + 3/4" cap (43.00")
        f'<rect x="{wx(0):.1f}" y="{wy(0.125):.1f}" width="{45.5 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(9.625):.1f}" width="{45.5 * S:.1f}" height="{9.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(36.75):.1f}" width="{45.5 * S:.1f}" height="{27.125 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(42.25):.1f}" width="{45.5 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{wx(-0.4):.1f}" y="{wy(43.0):.1f}" width="{45.9 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ]
    for st in wdata["stiles"]:
        p.append(f'<rect x="{wx(st["x0"]):.1f}" y="{wy(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{27.125 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    for idx, bay in enumerate(wdata["bays"], start=1):
        bx0, bx1 = bay["x0"], bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 9.625 + 1.0625, 36.75 - 1.0625
        p.append(f'<rect x="{wx(ix0):.1f}" y="{wy(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{wx(bx0):.1f}" y1="{wy(36.75):.1f}" x2="{wx(ix0):.1f}" y2="{wy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx1):.1f}" y1="{wy(36.75):.1f}" x2="{wx(ix1):.1f}" y2="{wy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx0):.1f}" y1="{wy(9.625):.1f}" x2="{wx(ix0):.1f}" y2="{wy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx1):.1f}" y1="{wy(9.625):.1f}" x2="{wx(ix1):.1f}" y2="{wy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = wx((bx0 + bx1) / 2.0)
        p.append(f'<text x="{cx_b:.1f}" y="{wy(27.0):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#14532d">{esc(tr(lang, f"B{idx}", f"T{idx}"))}</text>')
        p.append(f'<text x="{cx_b:.1f}" y="{wy(23.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">{esc(bay["inner_frac"])}</text>')

    p.append(f'<text x="{wx(22.75):.1f}" y="{wy(4.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, '9-1/2" Primed Pine Base on 1/8" Shims', 'Base Pino 9-1/2" sobre Calzas 1/8"')) + '</text>')
    # Ghosted 24" pedestal + drain & copper stubs from IMG_0792
    p.append(f'<ellipse cx="{wx(22.75):.1f}" cy="{wy(31.5):.1f}" rx="{12.0 * S:.1f}" ry="{2.2 * S:.1f}" fill="#ffffff" fill-opacity="0.86" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(f'<circle cx="{wx(22.75):.1f}" cy="{wy(19.0):.1f}" r="5.5" fill="#cbd5e1" stroke="#334155" stroke-width="1.3"/>')
    p.append(f'<circle cx="{wx(20.5):.1f}" cy="{wy(15.0):.1f}" r="3.2" fill="#fed7aa" stroke="#b45309" stroke-width="1.1"/>')
    p.append(f'<circle cx="{wx(25.0):.1f}" cy="{wy(15.0):.1f}" r="3.2" fill="#fed7aa" stroke="#b45309" stroke-width="1.1"/>')
    # CL = 22-3/4" + Surface B19 + B20-R/L + V1
    p.append(f'<line x1="{wx(22.75):.1f}" y1="{wy(85.0):.1f}" x2="{wx(22.75):.1f}" y2="{wy(9.625):.1f}" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="5,3"/>')
    p.append(f'<rect x="{wx(14.875):.1f}" y="{wy(73.62):.1f}" width="{15.75 * S:.1f}" height="{23.62 * S:.1f}" rx="10" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>')
    p.append(f'<rect x="{wx(13.5):.1f}" y="{wy(75.5):.1f}" width="{18.5 * S:.1f}" height="{26.0 * S:.1f}" fill="none" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="3,3"/>')
    p.append(f'<text x="{wx(22.75):.1f}" y="{wy(65.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, 'Surface B19', 'B19 Superf.')) + '</text>')
    p.append(f'<text x="{wx(22.75):.1f}" y="{wy(61.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b91c1c">IMG_0792</text>')
    for sx, lbl in ((7.5, "B20-R"), (38.0, "B20-L")):
        p.append(f'<rect x="{wx(sx - 2.5):.1f}" y="{wy(73.0):.1f}" width="{5.0 * S:.1f}" height="{16.0 * S:.1f}" rx="3" fill="#fef08a" stroke="#a16207" stroke-width="1.3"/>')
        p.append(f'<text x="{wx(sx):.1f}" y="{wy(76.2):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#713f12">{lbl}</text>')
    p.append(f'<rect x="{wx(12.2):.1f}" y="{wy(50.2):.1f}" width="11" height="17" rx="2" fill="#15803d" stroke="#ffffff" stroke-width="1.0"/>')
    p.append(f'<text x="{wx(10.5):.1f}" y="{wy(47.2):.1f}" text-anchor="end" font-size="11.2" font-weight="800" fill="#166534">V1 48"</text>')
    p.append(f'<text x="{wx(22.75):.1f}" y="{wy(84.8):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#0369a1">' + esc(tr(lang, 'CL = 22-3/4" · 0 Crown', 'Eje 22-3/4" · 0 Cornisa')) + '</text>')

    p.append(f'<line x1="{wx(-6.5):.1f}" y1="{wy(0):.1f}" x2="{wx(83.0):.1f}" y2="{wy(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="16" y1="{wy(43.0):.1f}" x2="16" y2="{wy(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#we_arr)" marker-end="url(#we_arr)"/>')
    p.append(f'<text x="32" y="{wy(21.5):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#166534" transform="rotate(-90 32 {wy(21.5):.1f})">' + esc(tr(lang, '43.00" AFF (9-1/2" Pine)', '43.00" SNPT (Pino 9-1/2")')) + '</text>')
    y_dim = wy(0) + 18.0
    p.append(f'<line x1="{wx(0):.1f}" y1="{y_dim:.1f}" x2="{wx(45.5):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#we_arr)" marker-end="url(#we_arr)"/>')
    p.append(pill_svg(wx(22.75), y_dim, tr(lang, '45-1/2" Dry Span (OPEN: ____ in.)', '45-1/2" Tramo Seco (ABIERTO: ____ pulg.)'), "#ecfdf5", "#166534", "#14532d", 11.3))
    p.append(f'<text x="{wx(1.25):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">0–2.5"</text>')
    p.append(f'<text x="{wx(15.56):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">14-5/16–16-13/16"</text>')
    p.append(f'<text x="{wx(29.94):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">28-11/16–31-3/16"</text>')
    p.append(f'<text x="{wx(44.25):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">43–45.5"</text>')
    p.append(scale_bar_svg(wx(56.0), y_dim + 16.0, S, 24, lang, "1:1"))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 2B: EAST TOILET WALL 1:1 FACE-ON ELEVATION (9-1/2" PINE BASE)
# ==============================================================================
def svg_east_elevation(data: Dict[str, Any], lang: str, W: int = 590, H: int = 540) -> str:
    S = 4.55
    ox = 66.0
    oy = 52.0
    top_aff = 88.0

    def ex(room_y: float) -> float:
        return ox + room_y * S

    def ey(aff: float) -> float:
        return oy + (top_aff - aff) * S

    edata = data["walls"]["east"]
    p: List[str] = [
        f'<svg id="svg-east-elev" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ee"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '2B. EAST TOILET WALL — 1:1 FACE-ON (47-1/8" · 9-1/2" PINE OVER J-01)', '2B. MURO ESTE INODORO — ALZADO 1:1 (47-1/8" · PINO 9-1/2" SOBRE J-01)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, '← Left = 35" Bullnose (Dry 0") | Facing East | Right = SE Corner (47-1/8") →', '← Izq. = Bullnose 35" (0" Seco) | Mirando al Este | Der. = Esquina SE (47-1/8") →')) + '</text>',
        f'<rect x="{ex(0):.1f}" y="{ey(top_aff):.1f}" width="{35.0 * S:.1f}" height="{top_aff * S:.1f}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.3"/>',
        f'<rect x="{ex(33.0):.1f}" y="{ey(top_aff):.1f}" width="{2.0 * S:.1f}" height="{top_aff * S:.1f}" fill="#bae6fd" stroke="#0369a1" stroke-width="1.2"/>',
        f'<rect x="{ex(0):.1f}" y="{ey(22.0):.1f}" width="{32.0 * S:.1f}" height="{22.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>',
        f'<circle cx="{ex(14.0):.1f}" cy="{ey(46.0):.1f}" r="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        f'<rect x="{ex(12.8):.1f}" y="{ey(28.0):.1f}" width="10" height="5" rx="2" fill="#fde68a" stroke="#b45309" stroke-width="1.1"/>',
        f'<text x="{ex(16.0):.1f}" y="{ey(68.0):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#0369a1">' + esc(tr(lang, 'AO 0025 3×6 Tile', 'Azulejo AO 0025 3×6')) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(63.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0284c7">' + esc(tr(lang, 'Run C 2"×6" Bullnose', 'Bullnose 2"×6" a 35"')) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(59.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '(Zero Metal Trim)', '(Cero Metal/Schluter)')) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(12.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, 'K-1821 Tub (22")', 'Tina K-1821 (22")')) + '</text>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(top_aff):.1f}" width="{47.0 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>',
        f'<text x="{ex(58.6):.1f}" y="{ey(80.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#334155">' + esc(tr(lang, '1/2" Mold-Guard (0 Crown)', 'Tablaroca 1/2" (0 Cornisa)')) + '</text>',
        f'<text x="{ex(58.6):.1f}" y="{ey(75.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, 'Over J-01 1-5/8" Furring', 'Sobre Tiras J-01 (1-5/8")')) + '</text>',
        f'<text x="{ex(58.6):.1f}" y="{ey(71.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '(12" -> 10" WC Rough-In)', '(Drenaje 12" -> 10" WC)')) + '</text>',
        f'<line x1="{ex(35.06):.1f}" y1="{ey(43.0):.1f}" x2="{ex(35.06):.1f}" y2="{ey(0):.1f}" stroke="#0284c7" stroke-width="2.4"/>',
        # LOCKED 9-1/2" Pine Stack
        f'<rect x="{ex(35.125):.1f}" y="{ey(0.125):.1f}" width="{47.0 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(9.625):.1f}" width="{47.0 * S:.1f}" height="{9.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(36.75):.1f}" width="{47.0 * S:.1f}" height="{27.125 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(42.25):.1f}" width="{47.0 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(43.0):.1f}" width="{47.2 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ]
    for st in edata["stiles"]:
        p.append(f'<rect x="{ex(35.0 + st["x0"]):.1f}" y="{ey(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{27.125 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    for idx, bay in enumerate(edata["bays"], start=1):
        bx0, bx1 = 35.0 + bay["x0"], 35.0 + bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 9.625 + 1.0625, 36.75 - 1.0625
        p.append(f'<rect x="{ex(ix0):.1f}" y="{ey(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{ex(bx0):.1f}" y1="{ey(36.75):.1f}" x2="{ex(ix0):.1f}" y2="{ey(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx1):.1f}" y1="{ey(36.75):.1f}" x2="{ex(ix1):.1f}" y2="{ey(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx0):.1f}" y1="{ey(9.625):.1f}" x2="{ex(ix0):.1f}" y2="{ey(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx1):.1f}" y1="{ey(9.625):.1f}" x2="{ex(ix1):.1f}" y2="{ey(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = ex((bx0 + bx1) / 2.0)
        p.append(f'<text x="{cx_b:.1f}" y="{ey(33.2):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#14532d">{esc(tr(lang, f"B{idx}", f"T{idx}"))}</text>')
        p.append(f'<text x="{cx_b:.1f}" y="{ey(29.8):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">10-1/4"</text>')

    wc_x = 58.5625
    p.append(f'<rect x="{ex(wc_x - 8.0):.1f}" y="{ey(27.5):.1f}" width="{16.0 * S:.1f}" height="{11.5 * S:.1f}" rx="3" fill="#ffffff" fill-opacity="0.45" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(f'<rect x="{ex(wc_x - 6.5):.1f}" y="{ey(16.0):.1f}" width="{13.0 * S:.1f}" height="{16.0 * S:.1f}" rx="4" fill="#ffffff" fill-opacity="0.45" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(f'<text x="{ex(58.5):.1f}" y="{ey(4.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, '9-1/2" Primed Pine Base on 1/8" Shims', 'Base Pino 9-1/2" sobre Calzas 1/8"')) + '</text>')
    p.append(f'<text x="{ex(wc_x):.1f}" y="{ey(59.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#475569">' + esc(tr(lang, '10" WC (Check Parked)', 'WC 10" (En Espera)')) + '</text>')
    t1_x = 73.4375
    p.append(f'<rect x="{ex(t1_x) - 5.5:.1f}" y="{ey(13.0) - 8.5:.1f}" width="11" height="17" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.1"/>')
    p.append(f'<polyline points="{ex(t1_x):.1f},{ey(16.0):.1f} {ex(t1_x):.1f},{ey(45.5):.1f} {ex(62.0):.1f},{ey(49.0):.1f}" fill="none" stroke="#1d4ed8" stroke-width="1.2"/>')
    p.append(pill_svg(ex(62.0), ey(50.0), tr(lang, 'T1 @ 13" (0" Flush Box)', 'T1 @ 13" (Caja a Ras 0")'), "#eff6ff", "#2563eb", "#1e40af", 11.2))

    p.append(f'<rect x="{ex(82.125):.1f}" y="{ey(top_aff):.1f}" width="8" height="{top_aff * S:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>')
    p.append(f'<line x1="{ex(-2.0):.1f}" y1="{ey(0):.1f}" x2="{ex(84.5):.1f}" y2="{ey(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="{W - 28:.1f}" y1="{ey(43.0):.1f}" x2="{W - 28:.1f}" y2="{ey(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#ee_arr)" marker-end="url(#ee_arr)"/>')
    p.append(f'<text x="{W - 14:.1f}" y="{ey(21.5):.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534" transform="rotate(-90 {W - 14:.1f} {ey(21.5):.1f})">' + esc(tr(lang, '43.00" AFF Cap', 'Tapa 43.00" SNPT')) + '</text>')
    y_dim = ey(0) + 18.0
    p.append(f'<line x1="{ex(35.0):.1f}" y1="{y_dim:.1f}" x2="{ex(82.125):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#ee_arr)" marker-end="url(#ee_arr)"/>')
    p.append(pill_svg(ex(58.56), y_dim, tr(lang, '47-1/8" Dry Span (OPEN: ____ in.)', '47-1/8" Tramo Seco (ABIERTO: ____ pulg.)'), "#ecfdf5", "#166534", "#14532d", 11.3))
    p.append(f'<text x="{ex(36.25):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">0–2.5"</text>')
    p.append(f'<text x="{ex(51.125):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">14-7/8–17-3/8"</text>')
    p.append(f'<text x="{ex(66.0):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">29-3/4–32-1/4"</text>')
    p.append(f'<text x="{ex(80.875):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">44-5/8–47-1/8"</text>')
    p.append(scale_bar_svg(ex(2.0), y_dim + 16.0, S, 24, lang, "1:1"))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 2C: SOUTH ENTRY WALL 1:1 FACE-ON ELEVATION (9-1/2" PINE BASE)
# ==============================================================================
def svg_south_elevation(data: Dict[str, Any], lang: str, W: int = 590, H: int = 540) -> str:
    S = 4.65
    ox = 84.0
    oy = 52.0
    top_aff = 88.0

    def sx(xin: float) -> float:
        return ox + xin * S

    def sy(aff: float) -> float:
        return oy + (top_aff - aff) * S

    sdata = data["walls"]["south"]
    p: List[str] = [
        f'<svg id="svg-south-elev" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("se"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '2C. SOUTH ENTRY WALL — 1:1 FACE-ON (9-1/2" PINE BASE + 28" DOOR · 0 CROWN)', '2C. MURO SUR ENTRADA — ALZADO 1:1 (BASE PINO 9-1/2" + PUERTA 28" · 0 CORNISA)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, '← Left 0" = East SE Corner | Facing South | 1×6 Pine Casing + 28" Outward Door →', '← Izq. 0" = Esquina SE | Mirando al Sur | Chambrana Pino 1×6 + Puerta 28" Afuera →')) + '</text>',
        f'<rect x="{sx(0):.1f}" y="{sy(top_aff):.1f}" width="{72.125 * S:.1f}" height="{top_aff * S:.1f}" fill="#f8fafc" stroke="#0f172a" stroke-width="1.6"/>',
        # Left 32-5/8" Drawn 2-Bay Pine Wainscot Pier (9-1/2" Base)
        f'<rect x="{sx(0):.1f}" y="{sy(0.125):.1f}" width="{32.625 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect x="{sx(0):.1f}" y="{sy(9.625):.1f}" width="{32.625 * S:.1f}" height="{9.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{sx(0):.1f}" y="{sy(36.75):.1f}" width="{32.625 * S:.1f}" height="{27.125 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{sx(0):.1f}" y="{sy(42.25):.1f}" width="{32.625 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{sx(-0.3):.1f}" y="{sy(43.0):.1f}" width="{32.925 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ]
    for st in sdata["stiles_drawn"]:
        p.append(f'<rect x="{sx(st["x0"]):.1f}" y="{sy(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{27.125 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    for idx, bay in enumerate(sdata["bays_drawn"], start=1):
        bx0, bx1 = bay["x0"], bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 9.625 + 1.0625, 36.75 - 1.0625
        p.append(f'<rect x="{sx(ix0):.1f}" y="{sy(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{sx(bx0):.1f}" y1="{sy(36.75):.1f}" x2="{sx(ix0):.1f}" y2="{sy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx1):.1f}" y1="{sy(36.75):.1f}" x2="{sx(ix1):.1f}" y2="{sy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx0):.1f}" y1="{sy(9.625):.1f}" x2="{sx(ix0):.1f}" y2="{sy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx1):.1f}" y1="{sy(9.625):.1f}" x2="{sx(ix1):.1f}" y2="{sy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = sx((bx0 + bx1) / 2.0)
        p.append(f'<text x="{cx_b:.1f}" y="{sy(26.5):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#14532d">{esc(tr(lang, f"B{idx}", f"T{idx}"))}</text>')
        p.append(f'<text x="{cx_b:.1f}" y="{sy(22.8):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">10-7/16"</text>')

    p.append(f'<text x="{sx(16.3):.1f}" y="{sy(4.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, '9-1/2" Pine Base', 'Base Pino 9-1/2"')) + '</text>')
    p.append(f'<rect x="{sx(32.625):.1f}" y="{sy(85.25):.1f}" width="{38.5 * S:.1f}" height="{5.25 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(32.625):.1f}" y="{sy(80.0):.1f}" width="{5.25 * S:.1f}" height="{80.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(65.875):.1f}" y="{sy(80.0):.1f}" width="{5.25 * S:.1f}" height="{80.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(37.875):.1f}" y="{sy(80.0):.1f}" width="{28.0 * S:.1f}" height="{80.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>')
    p.append(f'<circle cx="{sx(40.5):.1f}" cy="{sy(36.0):.1f}" r="3.8" fill="#b45309"/>')
    p.append(f'<rect x="{sx(65.2):.1f}" y="{sy(68.0):.1f}" width="4" height="12" fill="#475569"/>')
    p.append(f'<rect x="{sx(65.2):.1f}" y="{sy(16.0):.1f}" width="4" height="12" fill="#475569"/>')
    p.append(f'<text x="{sx(35.25):.1f}" y="{sy(42.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e" transform="rotate(-90 {sx(35.25):.1f} {sy(42.0):.1f})">' + esc(tr(lang, '1×6 SOLID PINE CASING', 'CHAMBRANA PINO 1×6')) + '</text>')
    p.append(f'<text x="{sx(51.875):.1f}" y="{sy(58.0):.1f}" text-anchor="middle" font-size="11.8" font-weight="800" fill="#0f172a">' + esc(tr(lang, '28" × 1-3/8" DOOR', 'PUERTA 28" × 1-3/8"')) + '</text>')
    p.append(f'<text x="{sx(51.875):.1f}" y="{sy(53.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#92400e">' + esc(tr(lang, 'Latch East (Left)', 'Chapa Este (Izq.)')) + '</text>')
    p.append(f'<text x="{sx(51.875):.1f}" y="{sy(48.5):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, 'Hinges West (Right)', 'Bisagras Oeste (Der.)')) + '</text>')
    p.append(f'<text x="{sx(51.875):.1f}" y="{sy(44.0):.1f}" text-anchor="middle" font-size="11.2" font-weight="700" fill="#15803d">' + esc(tr(lang, 'Outward · 1/8" Gap', 'Afuera · Junta 1/8"')) + '</text>')

    p.append(f'<rect x="{sx(16.3125) - 9:.1f}" y="{sy(48.0) - 8:.1f}" width="18" height="16" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(29.0) - 9:.1f}" y="{sy(48.0) - 8:.1f}" width="18" height="16" rx="2" fill="none" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="3,2"/>')
    p.append(pill_svg(sx(16.3), sy(64.0), tr(lang, 'BSW @ 48" (0 Dimmers)', 'BSW @ 48" (0 Atenuad.)'), "#eff6ff", "#2563eb", "#1e40af", 11.2))
    p.append(pill_svg(sx(16.3), sy(73.0), tr(lang, 'IMG_0795: Check Casing!', 'IMG_0795: ¡Ver Marco!'), "#fef2f2", "#dc2626", "#b91c1c", 11.2))

    p.append(f'<line x1="{sx(-2.0):.1f}" y1="{sy(0):.1f}" x2="{sx(74.0):.1f}" y2="{sy(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="20" y1="{sy(43.0):.1f}" x2="20" y2="{sy(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#se_arr)" marker-end="url(#se_arr)"/>')
    p.append(f'<text x="36" y="{sy(21.5):.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#166534" transform="rotate(-90 36 {sy(21.5):.1f})">' + esc(tr(lang, '43.00" AFF', '43.00" SNPT')) + '</text>')

    y_dim = sy(0) + 18.0
    p.append(f'<line x1="{sx(0):.1f}" y1="{y_dim:.1f}" x2="{sx(32.625):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#se_arr)" marker-end="url(#se_arr)"/>')
    p.append(pill_svg(sx(16.31), y_dim, tr(lang, '32-5/8" Pier (OPEN: ____")', 'Mocheta 32-5/8" (____")'), "#fffbeb", "#d97706", "#92400e", 11.2))
    p.append(f'<text x="{sx(1.25):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">0–2.5"</text>')
    p.append(f'<text x="{sx(16.31):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">15-1/16–17-9/16"</text>')
    p.append(f'<text x="{sx(31.375):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">30-1/8–32-5/8"</text>')
    p.append(scale_bar_svg(sx(46.0), y_dim + 16.0, S, 24, lang, "1:1"))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 3: FLOOR-TO-CAP WALL SECTION (0" TO 43.00" AFF · LOCKED 9-1/2" PINE)
# ==============================================================================
def svg_wall_section_43(data: Dict[str, Any], lang: str, W: int = 470, H: int = 530) -> str:
    S = 9.0  # px/in true 1:1 vertical & horizontal layer thickness
    oy = 48.0
    top_aff = 45.0

    def sy(aff: float) -> float:
        return oy + (top_aff - aff) * S

    x_stud = 50.0
    w_stud = 3.5 * S
    x_dw = x_stud + w_stud
    w_dw = 0.5 * S
    x_wd = x_dw + w_dw
    w_wd = 0.75 * S
    w_cap = 1.5 * S

    p: List[str] = [
        f'<svg id="svg-wall-sec" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ws"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.4" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '3. FLOOR-TO-CAP SECTION (0.00" -> 43.00" AFF · 9-1/2" PINE)', '3. CORTE PISO A TAPA (0.00" -> 43.00" SNPT · PINO 9-1/2")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#15803d">'
        + esc(tr(lang, 'LOCKED: 1/8" + 9-1/2" + 27-1/8" + 5-1/2" + 3/4" = 43.00" AFF', 'FIJO: 1/8" + 9-1/2" + 27-1/8" + 5-1/2" + 3/4" = 43.00" SNPT')) + '</text>',
        f'<rect x="{x_stud:.1f}" y="{sy(45.0):.1f}" width="{w_stud:.1f}" height="{45.0 * S:.1f}" fill="url(#ws_stud)" stroke="#b45309" stroke-width="1.3"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(45.0):.1f}" width="{w_dw:.1f}" height="{45.0 * S:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>',
        # 3/4" x 1-1/2" Pine Cap Nose (42.25..43.00" AFF)
        f'<rect x="{x_wd:.1f}" y="{sy(43.0):.1f}" width="{w_cap:.1f}" height="{0.75 * S:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
        # 5-1/2" 1x6 Pine Top Rail (36.75..42.25" AFF) + #8167 Cove
        f'<rect x="{x_wd:.1f}" y="{sy(42.25):.1f}" width="{w_wd:.1f}" height="{5.5 * S:.1f}" fill="#bbf7d0" stroke="#166534" stroke-width="1.3"/>',
        f'<polygon points="{x_wd + w_wd:.1f},{sy(42.25):.1f} {x_wd + w_cap - 1.0:.1f},{sy(42.25):.1f} {x_wd + w_wd:.1f},{sy(41.1875):.1f}" fill="#fde68a" stroke="#b45309" stroke-width="1.1"/>',
        # 27-1/8" 1x3 Pine Stile (9.625..36.75" AFF) + #8167 45-deg Bead
        f'<rect x="{x_wd:.1f}" y="{sy(36.75):.1f}" width="{w_wd:.1f}" height="{27.125 * S:.1f}" fill="#ecfdf5" stroke="#15803d" stroke-width="1.3"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(36.75):.1f}" width="{w_wd:.1f}" height="{1.0625 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.0"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(10.6875):.1f}" width="{w_wd:.1f}" height="{1.0625 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.0"/>',
        # LOCKED 9-1/2" Flat Primed Solid Pine Baseboard (0.125..9.625" AFF)
        f'<rect x="{x_wd:.1f}" y="{sy(9.625):.1f}" width="{w_wd:.1f}" height="{9.5 * S:.1f}" fill="#bbf7d0" stroke="#166534" stroke-width="1.5"/>',
        # 1/8" Composite Shim + #5093 Warm Gray 100% Silicone + Laid 12x24 Tile Floor
        f'<rect x="{x_wd - 1:.1f}" y="{sy(0.125) - 1.5:.1f}" width="{w_wd + 4:.1f}" height="3.2" fill="#f59e0b" stroke="#92400e" stroke-width="0.9"/>',
        f'<rect x="20" y="{sy(0):.1f}" width="122" height="12" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/>',
    ]
    cx_txt = 136.0
    rows = [
        (sy(42.6), 74.0, "#14532d",
         tr(lang, '42-1/4"–43.00": 3/4"×1-1/2" Pine Cap Nose', '42-1/4"–43.00": Nariz Pino 3/4"×1-1/2"'),
         tr(lang, 'Flush 1:1 w/ 43.00" West wood windowsill', 'A ras 1:1 con repisa Oeste de 43.00"')),
        (sy(39.5), 138.0, "#166534",
         tr(lang, '36-3/4"–42-1/4": 5-1/2" (1×6) Pine Rail', '36-3/4"–42-1/4": Riel Pino 1×6 (5-1/2")'),
         tr(lang, '3/4" S4S primed pine + #8167 pine cove', 'Pino sólido 3/4" + moldura pino #8167')),
        (sy(23.5), 208.0, "#0f172a",
         tr(lang, '9-5/8"–36-3/4": 27-1/8" 1×3 Pine Stiles', '9-5/8"–36-3/4": Montantes 1×3 (27-1/8")'),
         tr(lang, '3/4"×2-1/2" pine + #8167 bead (25" sight H)', 'Pino 3/4"×2-1/2" + #8167 (25" alto libre)')),
        (sy(15.0), 278.0, "#334155",
         tr(lang, 'Substrate: 2×4 Stud + 1/2" Mold-Guard', 'Soporte: Poste 2×4 + Tablaroca 1/2"'),
         tr(lang, 'ZERO stud shims · 0 crown · <15% moisture', 'CERO calzas · 0 cornisa · <15% humedad')),
        (sy(5.0), 352.0, "#14532d",
         tr(lang, '1/8"–9-5/8": LOCKED 9-1/2" Pine Baseboard', '1/8"–9-5/8": Base Pino Sólido FIJA 9-1/2"'),
         tr(lang, 'True 9-1/2"×3/4" (NOT 9-1/4" 1×10!) · 2× BIN', '9-1/2"×3/4" real (¡NO 1×10!) · 2× sello')),
        (sy(0.1), 430.0, "#92400e",
         tr(lang, '0"–1/8": Plastic Shim + #5093 Silicone LAST', '0"–1/8": Calza 1/8" + Silicona #5093 FINAL'),
         tr(lang, 'Paint 2× alkyd enamel FIRST, silicone LAST!', '¡2× esmalte PRIMERO, silicona AL FINAL!')),
    ]
    for y_src, y_lbl, col, line1, line2 in rows:
        p.append(f'<polyline points="{x_wd + w_cap + 3:.1f},{y_src:.1f} {cx_txt - 12:.1f},{y_lbl:.1f} {cx_txt - 3:.1f},{y_lbl:.1f}" fill="none" stroke="{col}" stroke-width="1.1"/>')
        p.append(f'<text x="{cx_txt:.1f}" y="{y_lbl + 3:.1f}" font-size="11.3" font-weight="800" fill="{col}">{esc(line1)}</text>')
        p.append(f'<text x="{cx_txt:.1f}" y="{y_lbl + 19:.1f}" font-size="11.2" font-weight="700" fill="#475569">{esc(line2)}</text>')

    p.append(scale_bar_svg(32.0, H - 26.0, S, 12, lang, "1:1"))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 4: ENLARGED TYPICAL BAY & #8167 PINE SIGHT-OPENING DETAIL
# ==============================================================================
def svg_typical_bay_detail(data: Dict[str, Any], lang: str, W: int = 470, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-bay-detail" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("bd"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.6" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '4. TYPICAL BAY & #8167 PINE SIGHT-OPENING MATH', '4. DETALLE DE TABLERO Y PAÑO LIBRE REAL (#8167 PINO)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Sight Opening = Outer Clear Bay − (2 × 1-1/16" = 2-1/8" Actual Face)', 'Paño Libre = Vano Interior − (2 × 1-1/16" = 2-1/8" Ancho Real)')) + '</text>',
        '<rect x="26" y="52" width="418" height="206" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<rect x="40" y="64" width="206" height="38" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        '<rect x="40" y="102" width="56" height="144" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>',
        '<polygon points="96,102 242,102 242,128 122,128" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        '<polygon points="96,102 122,128 122,244 96,244" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>',
        '<line x1="96" y1="102" x2="122" y2="128" stroke="#dc2626" stroke-width="2.0"/>',
        '<circle cx="155" cy="115" r="3.0" fill="#1e3a8a"/><circle cx="215" cy="115" r="3.0" fill="#1e3a8a"/>',
        '<circle cx="109" cy="160" r="3.0" fill="#1e3a8a"/><circle cx="109" cy="215" r="3.0" fill="#1e3a8a"/>',
        f'<text x="143" y="87" text-anchor="middle" font-size="11.5" font-weight="800" fill="#14532d">' + esc(tr(lang, '1×6 Pine Rail (5-1/2")', 'Riel Pino 1×6 (5-1/2")')) + '</text>',
        f'<text x="68" y="178" text-anchor="middle" font-size="11.3" font-weight="800" fill="#14532d" transform="rotate(-90 68 178)">' + esc(tr(lang, '1×3 Pine Stile (2-1/2")', 'Montante Pino (2-1/2")')) + '</text>',
        f'<text x="256" y="84" font-size="11.3" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '45.0° Glued Mitre Joint', 'Inglete Pegado a 45.0°')) + '</text>',
        f'<text x="256" y="104" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, 'Long-pt = Outer Clear Bay', 'Punta larga = Vano interior')) + '</text>',
        f'<text x="256" y="126" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, 'LOCKED #8167 Solid Pine', 'FIJO Pino Sólido #8167')) + '</text>',
        f'<text x="256" y="145" font-size="11.2" font-weight="700" fill="#92400e">' + esc(tr(lang, '1-1/16" Face × 3/4" Proj.', 'Cara 1-1/16" × Proy. 3/4"')) + '</text>',
        f'<text x="256" y="168" font-size="11.2" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, '18ga Type 304/316 SS Brads', 'Clavos Inox 18ga 304/316')) + '</text>',
        f'<text x="256" y="187" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '+ Adhesive & Acrylic Caulk', '+ Adhesivo y Acrílico Pintable')) + '</text>',
        f'<text x="184" y="204" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">' + esc(tr(lang, 'INNER SIGHT', 'PAÑO LIBRE')) + '</text>',
        f'<text x="184" y="222" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '25.00" Exact Height', '25.00" Alto Exacto')) + '</text>',
        '<rect x="26" y="270" width="418" height="246" rx="5" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="235" y="290" text-anchor="middle" font-size="11.6" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, 'EXACT #8167 PINE SIGHT OPENINGS (OUTER − 2-1/8")', 'PAÑOS LIBRES EXACTOS EN PINO #8167 (VANO − 2-1/8")')) + '</text>',
        '<rect x="36" y="300" width="398" height="25" fill="#e8f0ec" stroke="#cbd5e1" stroke-width="1.0"/>',
        f'<text x="44" y="317" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(tr(lang, 'Bay Location', 'Ubicación Tablero')) + '</text>',
        f'<text x="226" y="317" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(tr(lang, 'Outer (Long)', 'Vano (Larga)')) + '</text>',
        f'<text x="336" y="317" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, 'Inner Sight', 'Paño Libre')) + '</text>',
    ]
    trows = [
        (tr(lang, "All Bays Vertical Height", "Altura Vertical (Todos)"), '27-1/8"', '25.00"'),
        (tr(lang, "West Sides (W-B1, W-B3)", "Oeste Lat. (W-B1, W-B3)"), '11-13/16"', '9-11/16" × 25"'),
        (tr(lang, "West Center (W-B2 @ CL)", "Oeste Centro (W-B2)"), '11-7/8"', '9-3/4" × 25"'),
        (tr(lang, "East 3 Bays (E-B1..B3)", "Este 3 Tab. (E-B1..B3)"), '12-3/8"', '10-1/4" × 25"'),
        (tr(lang, "South 2-Bay (32-5/8\")", "Sur 2-Tab (32-5/8\")"), '12-9/16"', '10-7/16" × 25"'),
        (tr(lang, "South Alt B1 (27-1/8\")", "Sur Alt B1 (27-1/8\")"), '22-1/8"', '20.00" × 25"'),
        (tr(lang, "South Alt B2 (27-1/8\")", "Sur Alt B2 (27-1/8\")"), '9-13/16"', '7-11/16" × 25"'),
    ]
    for idx, (c1, c2, c3) in enumerate(trows):
        ry = 325 + idx * 25.5
        bg = "#f8fafc" if idx % 2 == 1 else "#ffffff"
        p.append(f'<rect x="36" y="{ry:.1f}" width="398" height="25.5" fill="{bg}" stroke="#e2e8f0" stroke-width="0.9"/>')
        p.append(f'<text x="44" y="{ry + 17:.1f}" font-size="11.2" font-weight="700" fill="#0f172a">{esc(c1)}</text>')
        p.append(f'<text x="226" y="{ry + 17:.1f}" font-size="11.2" font-weight="700" fill="#334155">{esc(c2)}</text>')
        p.append(f'<text x="336" y="{ry + 17:.1f}" font-size="11.2" font-weight="800" fill="#92400e">{esc(c3)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 5: FOUR CAP-END TERMINATION DETAILS (4-UP MEASURED SVG)
# ==============================================================================
def svg_four_cap_terminations(data: Dict[str, Any], lang: str, W: int = 540, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-cap-terms" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ct"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.6" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '5. FOUR CAP-END TERMINATION DETAILS (43.00" AFF · 3/4" PINE)', '5. CUATRO DETALLES DE REMATE DE TAPA SUPERIOR (43.00" SNPT)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Seal ALL Cut Pine End-Grain With 2 Coats Pigmented Shellac / Oil Primer Before Nailing', 'Sellar TODOS los Cantos de Pino con 2 Manos de Goma Laca / Aceite Antes de Clavar')) + '</text>',
        # (a) Butt into 1x6 solid pine door casing
        '<rect x="16" y="48" width="246" height="226" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="139" y="67" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(a) Butt Into 1×6 Door Casing', '(a) Tope Contra Chambrana 1×6')) + '</text>',
        '<rect x="34" y="82" width="54" height="142" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>',
        '<rect x="88" y="114" width="144" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<polygon points="88,114 102,114 88,130" fill="#4ade80" stroke="#14532d" stroke-width="1.1"/>',
        '<rect x="88" y="130" width="144" height="58" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="88" y="188" width="38" height="36" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>',
        f'<text x="61" y="156" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e" transform="rotate(-90 61 156)">' + esc(tr(lang, '1×6 PINE (5-1/4")', 'PINO 1×6 (5-1/4")')) + '</text>',
        f'<text x="162" y="106" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Clip/Return 3/4" Nose', 'Retornar Vuelo 3/4"')) + '</text>',
        f'<text x="162" y="162" text-anchor="middle" font-size="11.2" font-weight="700" fill="#166534">' + esc(tr(lang, 'Square Butt Tight', 'Tope Recto Ajustado')) + '</text>',
        f'<text x="139" y="246" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, '3/16" jamb reveal · 0 raw end-grain', 'Retiro 3/16" · 0 canto crudo')) + '</text>',
        f'<text x="139" y="263" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, 'Acrylic caulk wood-to-wood', 'Acrílico pintable madera-madera')) + '</text>',
        # (b) Flush junction w/ 43" wood window stool
        '<rect x="278" y="48" width="246" height="226" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="401" y="67" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(b) Flush 43" Window Stool', '(b) Enrase Repisa Ventana 43"')) + '</text>',
        '<rect x="292" y="114" width="112" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<rect x="404" y="114" width="104" height="16" fill="#d97706" stroke="#78350f" stroke-width="1.5"/>',
        '<rect x="414" y="80" width="52" height="34" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>',
        '<rect x="292" y="130" width="112" height="58" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="406" y="130" width="102" height="92" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.3"/>',
        '<line x1="290" y1="114" x2="512" y2="114" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="5,3"/>',
        f'<text x="348" y="106" text-anchor="middle" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '43.00" AFF FLUSH', 'A RAS 43.00" SNPT')) + '</text>',
        f'<text x="456" y="165" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">' + esc(tr(lang, 'Run D Bullnose', 'Bullnose Tramo D')) + '</text>',
        f'<text x="456" y="182" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0284c7">' + esc(tr(lang, '1/8" #5077 Gap', 'Junta 1/8" #5077')) + '</text>',
        f'<text x="401" y="246" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e">' + esc(tr(lang, '1×6 Solid Pine Window Casing', 'Chambrana Ventana Pino 1×6')) + '</text>',
        f'<text x="401" y="263" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b91c1c">' + esc(tr(lang, 'ZERO MDF · ZERO Tile in Casing', 'CERO MDF · CERO Azulejo en Marco')) + '</text>',
        # (c) Stop against 35" wet-wall AO 0025 2"x6" bullnose
        '<rect x="16" y="288" width="246" height="228" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="139" y="307" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(c) 35" Wet Bullnose Stop', '(c) Tope Bullnose Húmedo 35"')) + '</text>',
        '<rect x="32" y="324" width="90" height="140" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>',
        '<rect x="122" y="346" width="12" height="118" fill="#38bdf8" stroke="#0369a1" stroke-width="1.2"/>',
        '<rect x="134" y="346" width="110" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<rect x="134" y="362" width="110" height="54" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="134" y="416" width="42" height="48" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>',
        f'<text x="77" y="388" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">AO 0025</text>',
        f'<text x="77" y="405" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0369a1">2"×6" S4269</text>',
        f'<text x="190" y="338" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0284c7">' + esc(tr(lang, '1/8" Silicone Joint', 'Junta 1/8" Silicona')) + '</text>',
        f'<text x="139" y="486" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, 'Mapesil #5077 Frost LAST', 'Mapesil #5077 Frost AL FINAL')) + '</text>',
        f'<text x="139" y="503" text-anchor="middle" font-size="11.2" font-weight="700" fill="#b91c1c">' + esc(tr(lang, 'Never hard-butt pine to tile!', '¡Nunca pegar pino al azulejo!')) + '</text>',
        # (d) 45-deg mitred self-return
        '<rect x="278" y="288" width="246" height="228" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="401" y="307" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(d) 45° Mitred Self-Return', '(d) Retorno Propio a 45°')) + '</text>',
        '<rect x="304" y="332" width="194" height="20" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>',
        '<polygon points="304,352 442,352 414,380 304,380" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<polygon points="442,352 442,380 414,380" fill="#4ade80" stroke="#14532d" stroke-width="1.4"/>',
        '<line x1="442" y1="352" x2="414" y2="380" stroke="#dc2626" stroke-width="2.0"/>',
        f'<text x="401" y="346" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, 'Top-Down Plan View of Cap End', 'Vista en Planta del Retorno')) + '</text>',
        f'<text x="364" y="370" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Cap Nose (1-1/2")', 'Nariz (1-1/2")')) + '</text>',
        f'<text x="462" y="398" text-anchor="middle" font-size="11.2" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '45° Wedge', 'Cuña 45°')) + '</text>',
        f'<text x="401" y="432" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0f172a">' + esc(tr(lang, 'Glue + 23ga/18ga SS pin return', 'Pegar + fijar cuña inox 23/18ga')) + '</text>',
        f'<text x="401" y="452" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, 'Carries profile cleanly to wall', 'Cierra el perfil limpio al muro')) + '</text>',
        f'<text x="401" y="486" text-anchor="middle" font-size="11.2" font-weight="800" fill="#166534">' + esc(tr(lang, 'Zero exposed end-grain', 'Cero veta transversal expuesta')) + '</text>',
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# DIAGRAM 6: INSIDE SE CORNER IN PLAN VIEW (LOCKED 3/4" SOLID PINE)
# ==============================================================================
def svg_se_corner_plan(data: Dict[str, Any], lang: str, W: int = 445, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-se-corner" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sc"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '6. INSIDE SE CORNER IN PLAN VIEW (3/4" PINE MATH)', '6. ESQUINA INTERIOR SE EN PLANTA (PINO DE 3/4")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Locked Board Thickness T = 3/4" (0.75") Solid Primed Pine', 'Espesor Fijo de Tabla T = 3/4" (0.75") Pino Sólido Imprimado')) + '</text>',
        # Box 1: Wrong unadjusted
        '<rect x="16" y="48" width="413" height="142" rx="5" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.2"/>',
        f'<text x="28" y="67" font-size="11.5" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '✗ WRONG: Two Raw 2-1/2" (1×3) Stiles = Lopsided!', '✗ INCORRECTO: Dos 1×3 de 2-1/2" Sin Ajuste = ¡Desigual!')) + '</text>',
        '<rect x="330" y="76" width="22" height="94" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="150" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="85" width="19.5" height="65" fill="#fecaca" stroke="#b91c1c" stroke-width="1.4"/>',
        '<rect x="245.5" y="130.5" width="65" height="19.5" fill="#fca5a5" stroke="#991b1b" stroke-width="1.4"/>',
        f'<text x="28" y="92" font-size="11.2" font-weight="700" fill="#7f1d1d">' + esc(tr(lang, 'S-S1 covers 3/4" of E-S4:', 'S-S1 tapa 3/4" de E-S4:')) + '</text>',
        f'<text x="28" y="112" font-size="11.3" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '• East visible shrinks to 1-3/4"!', '• Cara Este baja a 1-3/4"!')) + '</text>',
        f'<text x="28" y="131" font-size="11.3" font-weight="800" fill="#7f1d1d">' + esc(tr(lang, '• South visible stays 2-1/2"!', '• Cara Sur queda en 2-1/2"!')) + '</text>',
        f'<text x="28" y="152" font-size="11.2" font-weight="700" fill="#475569">' + esc(tr(lang, '(3/4" visual mismatch at corner)', '(Desfase visual de 3/4" en esquina)')) + '</text>',
        # Box 2: Method A
        '<rect x="16" y="200" width="413" height="156" rx="5" fill="#ecfdf5" stroke="#86efac" stroke-width="1.4"/>',
        f'<text x="28" y="219" font-size="11.5" font-weight="800" fill="#14532d">' + esc(tr(lang, '✓ METHOD A (FULL 2-1/2" BOTH FACES · 0 EXTRA STICKS)', '✓ MÉTODO A (2-1/2" EN AMBOS MUROS · 0 TRAMOS EXTRA)')) + '</text>',
        '<rect x="330" y="232" width="22" height="106" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="318" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="233.5" width="19.5" height="84.5" fill="#86efac" stroke="#15803d" stroke-width="1.5"/>',
        '<rect x="245.5" y="298.5" width="65" height="19.5" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>',
        f'<text x="28" y="244" font-size="11.3" font-weight="800" fill="#166534">' + esc(tr(lang, 'Rip E-S4 = 2-1/2" + 3/4" = 3-1/4" W:', 'Cortar E-S4 = 2-1/2" + 3/4" = 3-1/4":')) + '</text>',
        f'<text x="28" y="266" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(tr(lang, '• Cut 3-1/4" × 27-1/8" pine stile', '• Montante pino 3-1/4" × 27-1/8"')) + '</text>',
        f'<text x="28" y="287" font-size="11.2" font-weight="700" fill="#15803d">' + esc(tr(lang, '• Source: Stick #02 62-3/4" 9-1/2"', '• Fuente: Sobrante 62-3/4" de #02')) + '</text>',
        f'<text x="28" y="307" font-size="11.2" font-weight="700" fill="#15803d">' + esc(tr(lang, '  pine base offcut (or 1×4 pine)!', '  (base pino 9-1/2") o pino 1×4!')) + '</text>',
        f'<text x="28" y="334" font-size="11.3" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Both faces read 2-1/2"!', '¡AMBAS caras = 2-1/2"!')) + '</text>',
        # Box 3: Method B
        '<rect x="16" y="366" width="413" height="150" rx="5" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.3"/>',
        f'<text x="28" y="385" font-size="11.5" font-weight="800" fill="#0369a1">' + esc(tr(lang, '✓ METHOD B (MATCHED 1-3/4" PAIR FROM 1×3 STOCK)', '✓ MÉTODO B (PAR IGUAL DE 1-3/4" CON TABLA 1×3)')) + '</text>',
        '<rect x="330" y="396" width="22" height="96" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="472" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="407" width="19.5" height="65" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>',
        '<rect x="265.0" y="452.5" width="45.5" height="19.5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>',
        f'<text x="28" y="410" font-size="11.2" font-weight="800" fill="#075985">' + esc(tr(lang, 'Keep E-S4 = 2-1/2"; rip S-S1 = 1-3/4":', 'E-S4 = 2-1/2"; rebajar S-S1 = 1-3/4":')) + '</text>',
        f'<text x="28" y="432" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(tr(lang, '• S-S1 = 2-1/2" − 3/4" = 1-3/4"', '• S-S1 = 2-1/2" − 3/4" = 1-3/4"')) + '</text>',
        f'<text x="28" y="453" font-size="11.3" font-weight="800" fill="#0369a1">' + esc(tr(lang, '• BOTH visible faces = 1-3/4"!', '• ¡AMBAS caras visibles = 1-3/4"!')) + '</text>',
        f'<text x="28" y="476" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, 'Scribe S-S1 back-bevel to corner;', 'Plantillar S-S1 al plomo; suma 3/4"')) + '</text>',
        f'<text x="28" y="495" font-size="11.2" font-weight="700" fill="#334155">' + esc(tr(lang, 'adds 3/4" to South clear bay span.', 'al claro de tableros en Mocheta Sur.')) + '</text>',
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# DIAGRAM 7: WOOD-TO-TILE 1/8" SILICONE EXPANSION JOINT SECTION
# ==============================================================================
def svg_wood_to_tile_joint(data: Dict[str, Any], lang: str, W: int = 410, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-tile-joint" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("tj"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.2" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '7. PINE-TO-TILE 1/8" SILICONE JOINT (35" STOP)', '7. JUNTA PINO-AZULEJO DE 1/8" CON SILICONA (35")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'TCNA EJ171 Plan Section · 0 Shims · 0 Metal Trim', 'Corte TCNA EJ171 · 0 Calzas · 0 Metal')) + '</text>',
        '<rect x="20" y="64" width="370" height="54" fill="url(#tj_stud)" stroke="#b45309" stroke-width="1.5"/>',
        f'<text x="205" y="96" text-anchor="middle" font-size="11.5" font-weight="800" fill="#78350f">'
        + esc(tr(lang, '2×4 Wood Stud Plane (ZERO Stud Shims!)', 'Plano de Postes 2×4 (¡CERO Calzas!)')) + '</text>',
        '<rect x="20" y="118" width="174" height="24" fill="#cbd5e1" stroke="#475569" stroke-width="1.3"/>',
        '<rect x="20" y="142" width="176" height="6" fill="#ef4444"/>',
        '<rect x="20" y="148" width="176" height="10" fill="#e2e8f0" stroke="#64748b" stroke-width="1.0"/>',
        '<rect x="20" y="158" width="102" height="20" fill="#bae6fd" stroke="#0284c7" stroke-width="1.4"/>',
        '<path d="M 122,158 L 184,158 Q 196,158 196,170 L 196,178 L 122,178 Z" fill="#7dd3fc" stroke="#0369a1" stroke-width="1.5"/>',
        '<rect x="196" y="118" width="194" height="29" fill="#e2e8f0" stroke="#334155" stroke-width="1.3"/>',
        '<polygon points="196,147 316,147 196,154" fill="#fef08a" stroke="#ca8a04" stroke-width="1.0"/>',
        '<rect x="196" y="154" width="14" height="40" rx="3" fill="#38bdf8" stroke="#0284c7" stroke-width="1.4"/>',
        '<rect x="210" y="151" width="150" height="43" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>',
        '<rect x="210" y="151" width="5" height="43" fill="#f59e0b"/>',
        f'<text x="106" y="134" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e293b">0.42" HardieBacker</text>',
        f'<text x="294" y="136" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e293b">0.50" Mold-Guard</text>',
        f'<text x="92" y="172" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0c4a6e">AO 0025 + S4269</text>',
        f'<text x="288" y="177" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">' + esc(tr(lang, '3/4" Pine Stile', 'Montante Pino 3/4"')) + '</text>',
    ]
    notes = [
        ("#dc2626", "#fef2f2",
         tr(lang, '1. Wet (<35"): 2× RedGard + AO 0025', '1. Húmedo (<35"): 2× RedGard + Bullnose'),
         tr(lang, '0.42" HardieBacker + >=95% mortar + S4269.', 'HardieBacker 0.42" + >=95% mortero + S4269.')),
        ("#ca8a04", "#fefce8",
         tr(lang, '2. Step (0.08"): Easy Sand 45/90 Feather', '2. Escalón (0.08"): Pasta Easy Sand 45/90'),
         tr(lang, 'Feather 10"–12" on Mold-Guard (L5; 0 shims).', 'Desvanecer 10"–12" (Nivel 5; 0 calzas).')),
        ("#d97706", "#fffbeb",
         tr(lang, '3. End-Grain: 2 Coats Shellac/Oil Primer', '3. Canto Pino: 2 Manos Goma Laca/Aceite'),
         tr(lang, 'Seal cut pine BEFORE nailing; 0 wet wood.', 'Sellar cortes ANTES de clavar; 0 MDF.')),
        ("#0284c7", "#f0f9ff",
         tr(lang, '4. 1/8" Gap: #5077 Silicone ONLY LAST', '4. Junta 1/8": Silicona #5077 AL FINAL'),
         tr(lang, 'Paint 2× enamel FIRST; dry grout, then seal!', '2× esmalte PRIMERO; secar boquilla y sellar.')),
    ]
    for idx, (stroke, bg, h1, h2) in enumerate(notes):
        ny = 224 + idx * 72
        p.append(f'<rect x="16" y="{ny}" width="{W - 32}" height="62" rx="4" fill="{bg}" stroke="{stroke}" stroke-width="1.3"/>')
        p.append(f'<text x="26" y="{ny + 23}" font-size="11.3" font-weight="800" fill="#0f172a">{esc(h1)}</text>')
        p.append(f'<text x="26" y="{ny + 44}" font-size="11.2" font-weight="700" fill="#334155">{esc(h2)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 8: PROPORTIONAL 18-STICK x 96" PRIMED PINE CUT-YIELD MAP
# ==============================================================================
def svg_18_stick_cut_map(data: Dict[str, Any], lang: str, W: int = 610, H: int = 548) -> str:
    ox = 136.0
    bar_w_total = float(W) - ox - 74.0
    S = bar_w_total / 96.0
    oy = 54.0
    row_h = 26.2

    p: List[str] = [
        f'<svg id="svg-18-sticks" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sk"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '8. PROPORTIONAL 18-STICK × 96" PRIMED PINE CUT-YIELD MAP', '8. MAPA DE CORTE — 18 TRAMOS × 96" EN PINO SÓLIDO IMPRIMADO')) + '</text>',
        f'<text x="{W / 2:.1f}" y="34" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, '9-1/2" Base · 27-1/8" Stiles · 1/2" End Trim + 1/8" Kerfs + 45° Long-Pt Lengths', 'Base 9-1/2" · Montantes 27-1/8" · Escuadrado 1/2" + Sangrías 1/8" + Punta Larga 45°')) + '</text>',
    ]
    for tick in (0, 24, 48, 72, 96):
        tx = ox + tick * S
        p.append(f'<line x1="{tx:.1f}" y1="{oy - 4:.1f}" x2="{tx:.1f}" y2="{oy + 18 * row_h:.1f}" stroke="#e2e8f0" stroke-width="1.0"/>')
        p.append(f'<text x="{tx:.1f}" y="{oy - 7:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#475569">{tick}"</text>')

    palette = {
        "base": ("#dcfce7", "#15803d", "#14532d"),
        "stile": ("#e0f2fe", "#0369a1", "#0c4a6e"),
        "rail": ("#fef3c7", "#b45309", "#78350f"),
        "bead": ("#fae8ff", "#a21caf", "#701a75"),
        "cove": ("#ccfbf1", "#0f766e", "#134e4a"),
    }
    short_type = {
        "#01": ("9.5\" Base", "Base 9.5\""), "#02": ("9.5\" Base+", "Base 9.5\"+"),
        "#03": ("1×3 Stile", "Mont. 1×3"), "#04": ("1×3 Stile", "Mont. 1×3"),
        "#05": ("1×3 Stile", "Mont. 1×3"), "#06": ("1×3 Stile", "Mont. 1×3"),
        "#07": ("1×6 Rail", "Riel 1×6"), "#08": ("1×6 Rail+", "Riel 1×6+"),
        "#09": ("#8167 W-B1", "#8167 W-B1"), "#10": ("#8167 W-B2", "#8167 W-B2"),
        "#11": ("#8167 W-B3", "#8167 W-B3"), "#12": ("#8167 E-B1", "#8167 E-B1"),
        "#13": ("#8167 E-B2", "#8167 E-B2"), "#14": ("#8167 E-B3", "#8167 E-B3"),
        "#15": ("#8167 S-B1", "#8167 S-B1"), "#16": ("#8167 S-B2*", "#8167 S-B2*"),
        "#17": ("#8167 Cove", "Mold. #8167"), "#18": ("#8167 Cove", "Mold. #8167"),
    }

    for idx, st in enumerate(data["sticks_18_schedule"]):
        ry = oy + idx * row_h + 2.0
        bh = 19.5
        fill, stroke, fg = palette[st["group"]]
        st_lbl = short_type[st["no"]][1 if lang == "es" else 0]
        p.append(f'<text x="8" y="{ry + 14.2:.1f}" font-size="11.3" font-weight="800" fill="#0f172a">{esc(st["no"])}</text>')
        p.append(f'<text x="40" y="{ry + 14.2:.1f}" font-size="11.2" font-weight="700" fill="#334155">{esc(st_lbl)}</text>')
        cur_in = 0.0
        p.append(f'<rect x="{ox:.1f}" y="{ry:.1f}" width="{0.5 * S:.1f}" height="{bh:.1f}" fill="#94a3b8"/>')
        cur_in += 0.5
        for cut in st["cuts"]:
            clen = float(cut["len_in"])
            cx0 = ox + cur_in * S
            cw = clen * S
            is_spare = "SPARE" in cut["label_en"]
            cfill = "#fef9c3" if is_spare else fill
            p.append(f'<rect x="{cx0:.1f}" y="{ry:.1f}" width="{cw:.1f}" height="{bh:.1f}" fill="{cfill}" stroke="{stroke}" stroke-width="1.1"/>')
            if st["group"] == "bead":
                p.append(f'<line x1="{cx0:.1f}" y1="{ry + bh:.1f}" x2="{cx0 + 4:.1f}" y2="{ry:.1f}" stroke="{stroke}" stroke-width="1.0"/>')
                p.append(f'<line x1="{cx0 + cw - 4:.1f}" y1="{ry:.1f}" x2="{cx0 + cw:.1f}" y2="{ry + bh:.1f}" stroke="{stroke}" stroke-width="1.0"/>')
            raw_lbl = cut["label_es" if lang == "es" else "label_en"]
            if cw >= 112:
                short_txt = raw_lbl
            elif cw >= 86:
                short_txt = raw_lbl.replace("27-1/8\"", "27.1\"").replace("REPUESTO #12", "REP.#12").replace("SPARE #12", "SPARE")
            elif cw >= 42:
                short_txt = "12\"" if clen < 13 else f'{int(clen)}"'
            else:
                short_txt = ""
            if short_txt:
                p.append(f'<text x="{cx0 + cw / 2:.1f}" y="{ry + 14.2:.1f}" text-anchor="middle" font-size="11.2" font-weight="800" fill="{fg}">{esc(short_txt)}</text>')
            cur_in += clen + 0.125
        rem_in = max(0.0, 96.0 - cur_in)
        if rem_in > 0.2:
            p.append(f'<rect x="{ox + cur_in * S:.1f}" y="{ry:.1f}" width="{rem_in * S:.1f}" height="{bh:.1f}" fill="url(#sk_off)" stroke="#94a3b8" stroke-width="0.9"/>')
        off_short = st["offcut_frac"].split(" ")[0]
        p.append(f'<text x="{ox + bar_w_total + 7:.1f}" y="{ry + 14.2:.1f}" font-size="11.2" font-weight="800" fill="#475569">+{esc(off_short)}</text>')

    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 9: NUMBERED 6-PANEL STEP-DRAWING STRIP FOR ORDER OF WORK
# ==============================================================================
def svg_order_of_work_strip(data: Dict[str, Any], lang: str, W: int = 966, H: int = 240) -> str:
    p: List[str] = [
        f'<svg id="svg-order-strip" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ow"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="17" text-anchor="middle" font-size="12.4" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '9. ILLUSTRATED 6-STAGE ORDER OF WORK (H1 GATE -> 9-1/2" PINE -> ENAMEL -> SILICONE LAST)', '9. SECUENCIA ILUSTRADA DE 6 ETAPAS (COMPUERTA H1 -> PINO 9-1/2" -> ESMALTE -> SILICONA)')) + '</text>',
    ]
    cards = [
        ("1", "#dc2626", "#fef2f2",
         tr(lang, "1. Open-Wall H1", "1. Compuerta H1"),
         tr(lang, "H1 -> JB-BATH (#13)", "H1 -> JB-BATH (#13)"),
         tr(lang, "YELLOW 12/2 + guard", "12/2 + guarda 1×2"),
         tr(lang, "2×6 + J-01 + 1×6", "2×6 + J-01 + Pino")),
        ("2", "#0284c7", "#f0f9ff",
         tr(lang, "2. Board & 3 Tapes", "2. Forro y 3 Cintas"),
         tr(lang, "1/2\" Mold-Guard", "Mold-Guard 1/2\""),
         tr(lang, "35\" tile · 0 crown", "Tope 35\" · 0 cornisa"),
         tr(lang, "Tape 3 spans: ____\"", "3 claros: ____\"")),
        ("3", "#d97706", "#fffbeb",
         tr(lang, "3. Cut & 2× Seal", "3. Corte y Sello 2×"),
         tr(lang, "Cut 18 pine sticks", "Cortar 18 tramos"),
         tr(lang, "2× shellac/oil on", "2× goma laca en"),
         tr(lang, "cuts BEFORE nailing", "cortes ANTES clavar")),
        ("4", "#15803d", "#f0fdf4",
         tr(lang, "4. 43\" Laser & Base", "4. Láser 43\" y Base"),
         tr(lang, "Laser @ 43\" W sill", "Láser repisa 43\""),
         tr(lang, "9-1/2\" pine base", "Base pino 9-1/2\""),
         tr(lang, "on 1/8\" floor shims", "sobre calzas 1/8\"")),
        ("5", "#1e40af", "#eff6ff",
         tr(lang, "5. Stiles & T1 Box", "5. Montantes y T1"),
         tr(lang, "1×6 rail + 27-1/8\"", "Riel 1×6 + 27-1/8\""),
         tr(lang, "T1 0\" flush box", "Caja T1 0\" a ras"),
         tr(lang, "#8167 + 43\" cap", "#8167 + tapa 43\"")),
        ("6", "#7e22ce", "#faf5ff",
         tr(lang, "6. Enamel -> Sil.", "6. Esmalte -> Sil."),
         tr(lang, "Acrylic wood seams", "Acrílico en madera"),
         tr(lang, "2× enamel FIRST", "2× esmalte PRIMERO"),
         tr(lang, "100% silicone LAST", "Silicona AL FINAL")),
    ]
    cw = 152.0
    gap = 8.4
    x0 = 6.0
    for i, (num, stroke, bg, t1, l1, l2, l3) in enumerate(cards):
        cx = x0 + i * (cw + gap)
        p.append(f'<rect x="{cx:.1f}" y="25" width="{cw:.1f}" height="209" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="43" text-anchor="middle" font-size="11.3" font-weight="800" fill="{stroke}">{esc(t1)}</text>')
        mx, my, mw, mh = cx + 10, 51, cw - 20, 102
        p.append(f'<rect x="{mx:.1f}" y="{my}" width="{mw:.1f}" height="{mh}" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.0"/>')
        if i == 0:
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 8}" width="13" height="86" fill="url(#ow_stud)" stroke="#b45309"/>')
            p.append(f'<rect x="{mx + 32:.1f}" y="{my + 72}" width="20" height="13" fill="#fde047" stroke="#a16207" stroke-width="1.3"/>')
            p.append(f'<line x1="{mx + 42:.1f}" y1="{my + 72}" x2="{mx + 42:.1f}" y2="{my + 20}" stroke="#eab308" stroke-width="3.0"/>')
            p.append(f'<rect x="{mx + 30:.1f}" y="{my + 8}" width="32" height="15" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>')
            p.append(f'<text x="{mx + 68:.1f}" y="{my + 21}" font-size="11.2" font-weight="800" fill="#0f172a">JB-BATH</text>')
            p.append(f'<text x="{mx + 68:.1f}" y="{my + 83}" font-size="11.2" font-weight="800" fill="#854d0e">H1 12/2</text>')
        elif i == 1:
            p.append(f'<rect x="{mx + 10:.1f}" y="{my + 14}" width="52" height="52" fill="#bae6fd" stroke="#0284c7"/>')
            p.append(f'<rect x="{mx + 64:.1f}" y="{my + 14}" width="58" height="52" fill="#f1f5f9" stroke="#475569"/>')
            p.append(f'<line x1="{mx + 14:.1f}" y1="{my + 86}" x2="{mx + 118:.1f}" y2="{my + 86}" stroke="#b91c1c" stroke-width="2.0" marker-start="url(#ow_arrRed)" marker-end="url(#ow_arrRed)"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 45}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">{esc(tr(lang, "0 Shims", "0 Calzas"))}</text>')
        elif i == 2:
            p.append(f'<rect x="{mx + 14:.1f}" y="{my + 36}" width="80" height="26" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
            p.append(f'<rect x="{mx + 90:.1f}" y="{my + 36}" width="7" height="26" fill="#f59e0b"/>')
            p.append(f'<circle cx="{mx + 110:.1f}" cy="{my + 26}" r="12" fill="#e2e8f0" stroke="#475569" stroke-width="1.3" stroke-dasharray="3,2"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 86}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#92400e">{esc(tr(lang, "2× Shellac", "2× Goma Laca"))}</text>')
        elif i == 3:
            p.append(f'<line x1="{mx + 8:.1f}" y1="{my + 22}" x2="{mx + mw - 8:.1f}" y2="{my + 22}" stroke="#dc2626" stroke-width="2.0" stroke-dasharray="5,3"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 17}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#dc2626">43.00"</text>')
            p.append(f'<rect x="{mx + 14:.1f}" y="{my + 54}" width="{mw - 28:.1f}" height="32" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 74}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#14532d">9-1/2"</text>')
            p.append(f'<rect x="{mx + 22:.1f}" y="{my + 86}" width="16" height="5" fill="#f59e0b"/>')
            p.append(f'<rect x="{mx + mw - 38:.1f}" y="{my + 86}" width="16" height="5" fill="#f59e0b"/>')
        elif i == 4:
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 16}" width="{mw - 24:.1f}" height="9" fill="#86efac" stroke="#14532d"/>')
            for bx_i in range(3):
                p.append(f'<rect x="{mx + 18 + bx_i * 34:.1f}" y="{my + 29}" width="26" height="50" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
            p.append(f'<rect x="{mx + 92:.1f}" y="{my + 58}" width="10" height="14" fill="#1d4ed8"/>')
        else:
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 12}" width="{mw - 24:.1f}" height="32" rx="4" fill="#ede9fe" stroke="#7e22ce"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 32}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#6b21a8">{esc(tr(lang, "1st: Enamel", "1°: Esmalte"))}</text>')
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 54}" width="{mw - 24:.1f}" height="32" rx="4" fill="#e0f2fe" stroke="#0284c7"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 74}" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0369a1">{esc(tr(lang, "2nd: Silicone", "2°: Silicona"))}</text>')

        p.append(f'<text x="{cx + cw / 2:.1f}" y="174" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">{esc(l1)}</text>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="193" text-anchor="middle" font-size="11.2" font-weight="700" fill="#334155">{esc(l2)}</text>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="212" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">{esc(l3)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIAGRAM 10: SIDE-BY-SIDE SOUTH ENTRY PIER ALTERNATES (32-5/8" vs 27-1/8")
# ==============================================================================
def svg_south_pier_alternates(data: Dict[str, Any], lang: str, W: int = 510, H: int = 530) -> str:
    S = 4.1
    oy = 78.0
    top_aff = 56.0

    def py(aff: float) -> float:
        return oy + (top_aff - aff) * S

    def draw_pier(ox: float, span_in: float, bays: int, heading: str, sub: str, bsw_x: float, badge_col: str) -> str:
        out: List[str] = []
        pw = span_in * S
        out.append(f'<text x="{ox + pw / 2:.1f}" y="58" text-anchor="middle" font-size="11.4" font-weight="800" fill="{badge_col}">{esc(heading)}</text>')
        out.append(f'<text x="{ox + pw / 2:.1f}" y="73" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">{esc(sub)}</text>')
        out.append(f'<rect x="{ox:.1f}" y="{py(top_aff):.1f}" width="{pw:.1f}" height="{top_aff * S:.1f}" fill="#f8fafc" stroke="#334155" stroke-width="1.3"/>')
        out.append(f'<rect x="{ox + pw:.1f}" y="{py(top_aff):.1f}" width="{3.2 * S:.1f}" height="{top_aff * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.1"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(9.625):.1f}" width="{pw:.1f}" height="{9.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(36.75):.1f}" width="{pw:.1f}" height="{27.125 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.1"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(42.25):.1f}" width="{pw:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(43.0):.1f}" width="{pw:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>')
        stile_w = 2.5
        bay_w = (span_in - (bays + 1) * stile_w) / bays
        for i in range(bays + 1):
            sx0 = ox + i * (stile_w + bay_w) * S
            out.append(f'<rect x="{sx0:.1f}" y="{py(36.75):.1f}" width="{stile_w * S:.1f}" height="{27.125 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.2"/>')
            if i < bays:
                bx0 = sx0 + (stile_w + 1.0625) * S
                bw = max(6.0, (bay_w - 2.125) * S)
                out.append(f'<rect x="{bx0:.1f}" y="{py(35.6875):.1f}" width="{bw:.1f}" height="{25.0 * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.1"/>')
        out.append(f'<rect x="{ox + bsw_x * S - 8:.1f}" y="{py(48.0) - 7:.1f}" width="16" height="14" rx="2" fill="#1d4ed8"/>')
        out.append(f'<line x1="{ox - 4:.1f}" y1="{py(0):.1f}" x2="{ox + pw + 16:.1f}" y2="{py(0):.1f}" stroke="#0f172a" stroke-width="2.0"/>')
        return "".join(out)

    p: List[str] = [
        f'<svg id="svg-south-alts" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sa"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '10. SOUTH PIER ALTERNATES (OPEN PENDING CASING TAPE CHECK)', '10. ALTERNATIVAS MOCHETA SUR (ABIERTO A MEDICIÓN CON CINTA)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, '9-1/2" Pine Base · Record Clear Pier = ____ in.', 'Base Pino 9-1/2" · Anotar Claro Libre = ____ pulg.')) + '</text>',
        draw_pier(16.0, 32.625, 2,
                  tr(lang, 'Drawn: 32-5/8" (2-Bay)', 'Dibujado: 32-5/8" (2-Tab)'),
                  tr(lang, '2 @ 12-9/16" outer', '2 @ 12-9/16" ext.'), 16.3125, "#15803d"),
        draw_pier(192.0, 27.125, 1,
                  tr(lang, 'Alt B1: 27-1/8" (1-Bay)', 'Alt B1: 27-1/8" (1-Tab)'),
                  tr(lang, '1 @ 22-1/8" (Rec.)', '1 @ 22-1/8" (Rec.)'), 22.0, "#b45309"),
        draw_pier(346.0, 27.125, 2,
                  tr(lang, 'Alt B2: 27-1/8" (2-Bay)', 'Alt B2: 27-1/8" (2-Tab)'),
                  tr(lang, '2 @ 9-13/16" narrow', '2 @ 9-13/16" angosto'), 22.0, "#0369a1"),
    ]
    y_box = 328.0
    p.append(f'<rect x="16" y="{y_box:.1f}" width="{W - 32}" height="156" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.3"/>')
    lines = [
        (True, "#92400e", tr(lang, 'FIELD GATE BEFORE CUTTING STICKS #02, #04–#05, #08, #15–#16:', 'COMPUERTA ANTES DE CORTAR TRAMOS #02, #04–#05, #08, #15–#16:')),
        (False, "#0f172a", tr(lang, '1. Set 1×6 pine East door casing first (check BSW plate!).', '1. Instalar chambrana Este 1×6 primero (¡ver placa BSW!).')),
        (False, "#0f172a", tr(lang, '2. Tape Clear Pier (SE corner 0" -> 1×6 casing) = ______ in.', '2. Medir Claro Libre (esquina SE -> chambrana 1×6) = _____".')),
        (False, "#15803d", tr(lang, '• If ~31"–33" clear: Drawn 2-Bay (2 × 12-9/16" / 10-7/16").', '• Si mide ~31"–33": 2 Tableros (2 × 12-9/16" / 10-7/16").')),
        (False, "#b45309", tr(lang, '• If ≈25"–27-1/8" clear (OPEN owner confirm): Alt B1 1-Bay', '• Si mide ≈25"–27-1/8" (confirmar propietaria): Alt B1 1-Tab')),
        (False, "#b45309", tr(lang, '  (22-1/8" outer / 20"×25" sight; 2 stiles — saves 1 stile).', '  (22-1/8" ext. / 20"×25" libre; 2 montantes — mejor vista).')),
    ]
    for idx, (bold, col, txt) in enumerate(lines):
        p.append(f'<text x="26" y="{y_box + 22 + idx * 22:.1f}" font-size="11.2" font-weight="{"800" if bold else "700"}" fill="{col}">{esc(txt)}</text>')
    p.append(scale_bar_svg(195.0, H - 25.0, S, 24, lang, "1:1"))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIY ILLUSTRATED TOOLS BENCH SVG (FOR DIY-02)
# ==============================================================================
def svg_diy_tools(data: Dict[str, Any], lang: str, W: int = 440, H: int = 520) -> str:
    tools = [
        ("#dc2626", tr(lang, "Cross-Line Laser & 4-ft Level", "Nivel Láser y Nivel de 4 Pies"),
         tr(lang, "Projects the 43.00\" sill line across all 3 walls.", "Proyecta la línea de 43.00\" en los 3 muros.")),
        ("#0284c7", tr(lang, "25-ft Tape & Carpenter's Square", "Flexómetro 25 Pies y Escuadra"),
         tr(lang, "Records 3 clear spans (____\") & 45.0° mitres.", "Mide 3 claros reales (____\") y cortes a 45.0°.")),
        ("#d97706", tr(lang, "10\"/12\" Mitre Saw (80-Tooth)", "Ingletadora 10\"/12\" (Disco 80D)"),
         tr(lang, "Fine 1/8\"-kerf blade cuts pine & #8167 beads.", "Disco fino (sangría 1/8\") para pino y #8167.")),
        ("#15803d", tr(lang, "18ga Nailer + 304/316 SS Brads", "Clavadora 18ga + Inox 304/316"),
         tr(lang, "Stainless brads never rust in a humid bath.", "Clavos inox jamás se oxidan ni manchan.")),
        ("#7e22ce", tr(lang, "HEPA Vacuum + Wet Sponge (RRP)", "Aspiradora HEPA + Esponja (RRP)"),
         tr(lang, "Lead-safe dust control on pre-1978 surfaces.", "Control libre de polvo en pintura pre-1978.")),
        ("#0f766e", tr(lang, "Brushes, Mini-Roller & Caulk Gun", "Brochas, Rodillo y Calafateo"),
         tr(lang, "2× shellac -> 2× enamel -> 100% silicone LAST.", "2× goma laca -> 2× esmalte -> silicona FINAL.")),
    ]
    p: List[str] = [
        f'<svg id="svg-diy-tools" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="20" text-anchor="middle" font-size="12.4" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, 'TOOL KIT FOR BATHROOM PINE WAINSCOT', 'HERRAMIENTAS PARA LAMBRÍN DE PINO DEL BAÑO')) + '</text>',
        f'<text x="{W / 2:.1f}" y="37" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Check Every Tool Before Starting Step 1', 'Revisar Cada Herramienta Antes del Paso 1')) + '</text>',
    ]
    for idx, (col, t1, t2) in enumerate(tools):
        ty = 52 + idx * 76
        p.append(f'<rect x="14" y="{ty}" width="{W - 28}" height="66" rx="5" fill="#f8fafc" stroke="{col}" stroke-width="1.4"/>')
        p.append(f'<circle cx="38" cy="{ty + 33}" r="14" fill="{col}"/>')
        p.append(f'<text x="38" y="{ty + 37}" text-anchor="middle" font-size="12.0" font-weight="800" fill="#ffffff">{idx + 1}</text>')
        p.append(f'<text x="62" y="{ty + 26}" font-size="11.4" font-weight="800" fill="#0f172a">{esc(t1)}</text>')
        p.append(f'<text x="62" y="{ty + 46}" font-size="11.2" font-weight="700" fill="#334155">{esc(t2)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# DIY STEP 2 DIAGRAM: ZERO-SHIM DRYWALL FEATHER & 3 PRE-CUT TAPE BLANKS
# ==============================================================================
def svg_diy_step2_feather_and_tapes(data: Dict[str, Any], lang: str, W: int = 536, H: int = 366) -> str:
    p: List[str] = [
        f'<svg id="svg-diy-step2" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("d2"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="19" text-anchor="middle" font-size="12.3" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, 'ZERO-SHIM 35" FEATHER & 3 PRE-CUT TAPE BLANKS', 'DESVANECIDO SIN CALZAS A 35" Y 3 MEDIDAS CON CINTA')) + '</text>',
        # Top box: 0.42" HardieBacker to 0.50" Mold-Guard 10-12" Easy Sand 45/90 feather
        '<rect x="18" y="32" width="500" height="122" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        '<rect x="34" y="46" width="468" height="24" fill="url(#d2_stud)" stroke="#b45309" stroke-width="1.3"/>',
        f'<text x="268" y="62" text-anchor="middle" font-size="11.2" font-weight="800" fill="#78350f">'
        + esc(tr(lang, '2×4 Studs / J-01 Furring — ZERO Shims · ZERO Crown', 'Postes 2×4 / Tiras J-01 — CERO Calzas · CERO Cornisa')) + '</text>',
        '<rect x="34" y="70" width="210" height="20" fill="#bae6fd" stroke="#0284c7" stroke-width="1.3"/>',
        '<rect x="244" y="70" width="258" height="25" fill="#e2e8f0" stroke="#334155" stroke-width="1.3"/>',
        '<polygon points="244,95 390,95 244,102" fill="#fef08a" stroke="#ca8a04" stroke-width="1.1"/>',
        f'<text x="139" y="84" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0c4a6e">0.42" HardieBacker + AO 0025</text>',
        f'<text x="373" y="87" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e293b">0.50" Mold-Guard (#313288)</text>',
        f'<text x="268" y="122" text-anchor="middle" font-size="11.2" font-weight="800" fill="#854d0e">'
        + esc(tr(lang, 'Feather Easy Sand 45/90 10"–12" Wide (L5 · <15% + PVA)', 'Desvanecer Easy Sand 45/90 de 10"–12" (Nivel 5 · PVA)')) + '</text>',
        f'<text x="268" y="142" text-anchor="middle" font-size="11.2" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Set 1×6 Pine Casings & 35" Bullnose FIRST, Then Tape:', 'Instalar PRIMERO Chambranas 1×6 y Bullnose 35", Medir:')) + '</text>',
        # Bottom box: 4 write-in tape blanks
        '<rect x="18" y="166" width="500" height="188" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.4"/>',
        f'<text x="268" y="188" text-anchor="middle" font-size="11.5" font-weight="800" fill="#92400e">'
        + esc(tr(lang, 'WRITE REAL FIELD TAPE NUMBERS BEFORE CUTTING 18 STICKS:', 'ANOTAR MEDIDAS REALES CON CINTA ANTES DE CORTAR:')) + '</text>',
    ]
    blanks = [
        tr(lang, '1. West Clear Span (SW 1×6 casing -> 43" sill): _____ in. (~45-1/2")', '1. Claro Oeste (chambrana SO 1×6 -> repisa 43"): _____ pulg.'),
        tr(lang, '2. East Clear Span (35" bullnose -> SE corner): _____ in. (~47-1/8")', '2. Claro Este (bullnose 35" -> esquina SE): _____ pulg.'),
        tr(lang, '3. South Clear Pier (SE corner -> 1×6 casing): _____ in. (2 vs 1 Bay)', '3. Claro Mocheta Sur (SE -> chambrana 1×6): _____ pulg.'),
        tr(lang, '4. East Door Jamb -> BSW 2-Gang Box Edge: _____ in. (need >=5-3/4")', '4. Jamba Este -> Caja Doble BSW (IMG_0795): _____ pulg.'),
    ]
    for i, btxt in enumerate(blanks):
        by = 216 + i * 34
        p.append(f'<text x="28" y="{by}" font-size="11.2" font-weight="800" fill="#0f172a">{esc(btxt)}</text>')
    p.append('</svg>')
    return "".join(p)

