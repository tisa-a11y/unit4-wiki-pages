#!/usr/bin/env python3
"""Programmatic equal-scale SVG diagram builders for Unit 4 Bathroom Wainscot Rev R6.

All drawings use equal horizontal and vertical scale with each figure's plotted print ratio
and graphic scale bar, human-readable fractions (no decimals), face-on wall orientation,
and plain human labels (no code operators, raw internal tags, or negative filler).
"""
from __future__ import annotations

import html
from typing import Any, Dict, List


def esc(val: Any) -> str:
    return html.escape(str(val if val is not None else ""), quote=True)


def tr(lang: str, en: str, es: str) -> str:
    return es if lang == "es" else en


def scale_bar_svg(x: float, y: float, px_per_in: float, inches: int, lang: str, ratio_txt: str) -> str:
    seg = 12 if inches >= 24 else (6 if inches >= 12 else 1)
    n = max(1, inches // seg)
    parts: List[str] = []
    line1 = tr(lang, "Equal horizontal & vertical scale", "Escala horizontal y vertical igual")
    line2 = tr(lang, f"Print ratio {ratio_txt}", f"Proporción impresa {ratio_txt}")
    cx = x + (inches * px_per_in) / 2.0
    parts.append(
        f'<text x="{cx:.1f}" y="{y - 16:.1f}" text-anchor="middle" '
        f'font-size="10.9" font-weight="800" fill="#1e3a2f">{esc(line1)}</text>'
    )
    parts.append(
        f'<text x="{cx:.1f}" y="{y - 4:.1f}" text-anchor="middle" '
        f'font-size="10.9" font-weight="700" fill="#334155">{esc(line2)}</text>'
    )
    for i in range(n):
        sx = x + i * seg * px_per_in
        sw = seg * px_per_in
        fill = "#1e3a2f" if i % 2 == 0 else "#ffffff"
        parts.append(
            f'<rect x="{sx:.1f}" y="{y:.1f}" width="{sw:.1f}" height="6.5" '
            f'fill="{fill}" stroke="#0f172a" stroke-width="1.0"/>'
        )
    parts.append(f'<text x="{x:.1f}" y="{y + 18:.1f}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#334155">0"</text>')
    if n >= 2:
        mid_in = (n // 2) * seg
        parts.append(
            f'<text x="{x + mid_in * px_per_in:.1f}" y="{y + 18:.1f}" text-anchor="middle" '
            f'font-size="11.0" font-weight="700" fill="#334155">{mid_in}"</text>'
        )
    parts.append(
        f'<text x="{x + n * seg * px_per_in:.1f}" y="{y + 18:.1f}" text-anchor="middle" '
        f'font-size="11.0" font-weight="700" fill="#334155">{n * seg}"</text>'
    )
    return "".join(parts)


def compass_svg(cx: float, cy: float, lang: str) -> str:
    w_lbl = "O" if lang == "es" else "W"
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f})">'
        '<circle cx="0" cy="0" r="13.5" fill="#ffffff" stroke="#1e3a2f" stroke-width="1.5"/>'
        '<polygon points="0,-10.5 4.0,-2 0,-5 -4.0,-2" fill="#1e3a2f"/>'
        '<polygon points="0,10.5 4.0,2 0,5 -4.0,2" fill="#cbd5e1"/>'
        '<line x1="-10.5" y1="0" x2="10.5" y2="0" stroke="#1e3a2f" stroke-width="1.0"/>'
        '<text x="0" y="-17" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a2f">N</text>'
        '<text x="0" y="26" text-anchor="middle" font-size="11.0" font-weight="700" fill="#475569">S</text>'
        '<text x="18" y="4" text-anchor="start" font-size="11.0" font-weight="700" fill="#475569">E</text>'
        f'<text x="-18" y="4" text-anchor="end" font-size="11.0" font-weight="700" fill="#475569">{w_lbl}</text>'
        '</g>'
    )


def pill_svg(
    cx: float,
    cy: float,
    text: str,
    bg: str = "#ffffff",
    stroke: str = "#cbd5e1",
    fg: str = "#0f172a",
    fs: float = 11.0,
    pad_x: float = 8.5,
    rect_id: str = "",
) -> str:
    w = max(44.0, len(text) * (fs * 0.555) + pad_x * 2)
    h = fs + 7.0
    rid_attr = f' id="{esc(rect_id)}"' if rect_id else ""
    fit_attr = f' data-fit-rect="{esc(rect_id)}"' if rect_id else ""
    return (
        f'<g><rect{rid_attr} x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
        f'rx="3.5" fill="{bg}" stroke="{stroke}" stroke-width="1.1"/>'
        f'<text{fit_attr} x="{cx:.1f}" y="{cy + fs * 0.34:.1f}" text-anchor="middle" '
        f'font-size="{fs:.1f}" font-weight="800" fill="{fg}">{esc(text)}</text></g>'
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
# FIGURE 1 (BW-01): ROOM KEY PLAN (72-1/8" x 82-1/8", NORTH UP)
# ==============================================================================
def svg_key_plan(data: Dict[str, Any], lang: str, W: int = 530, H: int = 548) -> str:
    S = 3.55
    rw = 72.125 * S
    rh = 82.125 * S
    ox = 148.0
    oy = 56.0

    def bx(xin: float) -> float:
        return ox + xin * S

    def by(yin: float) -> float:
        return oy + yin * S

    p: List[str] = [
        f'<svg id="svg-key-plan" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("kp"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="19" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '1. ROOM KEY PLAN — 72-1/8" × 82-1/8" (NORTH UP · VERIFY SPANS)', '1. PLANTA LLAVE DEL BAÑO — 72-1/8" × 82-1/8" (NORTE ARRIBA · VERIFICAR CLAROS)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="36" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Green = Three Dry 43" Primed Solid Pine Walls (7-1/4" Baseboard)', 'Verde = Tres Muros Secos en Pino Sólido de 43" (Rodapié de 7-1/4")')) + '</text>',
        f'<rect x="{ox - 12:.1f}" y="{oy - 12:.1f}" width="{rw + 24:.1f}" height="{rh + 24:.1f}" fill="#e2e8f0" stroke="#475569" stroke-width="1.4"/>',
        f'<rect x="{ox:.1f}" y="{oy:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="#fcfdfd" stroke="#0f172a" stroke-width="2.0"/>',
        f'<rect x="{ox:.1f}" y="{oy:.1f}" width="{66.0 * S:.1f}" height="{32.0 * S:.1f}" fill="#eff6ff" stroke="#2563eb" stroke-width="1.6"/>',
        f'<rect x="{ox + 13:.1f}" y="{oy + 11:.1f}" width="{66.0 * S - 26:.1f}" height="{32.0 * S - 22:.1f}" rx="6" fill="#ffffff" stroke="#60a5fa" stroke-width="1.2"/>',
        f'<rect x="{bx(66.0):.1f}" y="{oy:.1f}" width="{6.125 * S:.1f}" height="{32.0 * S:.1f}" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.2" stroke-dasharray="4,2"/>',
        f'<text x="{bx(33.0):.1f}" y="{by(14.5):.1f}" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a8a">'
        + esc(tr(lang, '66" × 32" Alcove Tub', 'Tina de 66" × 32"')) + '</text>',
        f'<text x="{bx(33.0):.1f}" y="{by(22.5):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#1e40af">'
        + esc(tr(lang, 'Square Apron · 22" AFF', 'Faldón Recto · 22" SNPT')) + '</text>',
        f'<line x1="{ox - 6:.1f}" y1="{by(35.0):.1f}" x2="{ox + 16:.1f}" y2="{by(35.0):.1f}" stroke="#0284c7" stroke-width="2.4"/>',
        f'<line x1="{bx(72.125) - 16:.1f}" y1="{by(35.0):.1f}" x2="{bx(72.125) + 6:.1f}" y2="{by(35.0):.1f}" stroke="#0284c7" stroke-width="2.4"/>',
        f'<rect x="{ox - 12:.1f}" y="{by(5.0):.1f}" width="12" height="{28.0 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>',
        f'<rect x="{ox:.1f}" y="{by(4.0):.1f}" width="5.5" height="{31.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.1"/>',
        f'<rect x="{ox:.1f}" y="{by(45.0):.1f}" width="{18.0 * S:.1f}" height="{24.0 * S:.1f}" rx="5" fill="#ffffff" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>',
        f'<rect x="{ox:.1f}" y="{by(49.0):.1f}" width="{3.54 * S:.1f}" height="{15.75 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        f'<rect x="{bx(72.125 - 1.625):.1f}" y="{by(35.0):.1f}" width="{1.625 * S:.1f}" height="{47.125 * S:.1f}" fill="url(#kp_fur)" stroke="#334155" stroke-width="1.3"/>',
        f'<ellipse cx="{bx(58.5):.1f}" cy="{by(58.5):.1f}" rx="{9.0 * S:.1f}" ry="{6.8 * S:.1f}" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>',
        f'<text x="{bx(58.5):.1f}" y="{by(59.8):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, "Toilet", "Inodoro")) + '</text>',
        f'<line x1="{ox + 2.5:.1f}" y1="{by(35.0):.1f}" x2="{ox + 2.5:.1f}" y2="{by(80.5):.1f}" stroke="#15803d" stroke-width="5.0"/>',
        f'<line x1="{bx(72.125 - 1.625) - 2.5:.1f}" y1="{by(35.0):.1f}" x2="{bx(72.125 - 1.625) - 2.5:.1f}" y2="{by(82.125) - 2.5:.1f}" stroke="#15803d" stroke-width="5.0"/>',
        f'<line x1="{bx(39.5):.1f}" y1="{by(82.125) - 2.5:.1f}" x2="{bx(72.125 - 1.625) - 2.5:.1f}" y2="{by(82.125) - 2.5:.1f}" stroke="#15803d" stroke-width="5.0"/>',
        # Door opening, casings, outward door leaf & swing arc
        f'<rect x="{bx(6.25):.1f}" y="{by(82.125) - 3:.1f}" width="{28.0 * S:.1f}" height="16" fill="#ffffff"/>',
        f'<rect x="{bx(0.75):.1f}" y="{by(82.125) - 4:.1f}" width="{5.5 * S:.1f}" height="4" fill="#fde68a" stroke="#92400e" stroke-width="1.0"/>',
        f'<rect x="{bx(34.25):.1f}" y="{by(82.125) - 4:.1f}" width="{5.5 * S:.1f}" height="4" fill="#fde68a" stroke="#92400e" stroke-width="1.0"/>',
        f'<line x1="{bx(6.25):.1f}" y1="{by(82.125) + 11:.1f}" x2="{bx(6.25):.1f}" y2="{by(82.125 + 28.0) + 11:.1f}" stroke="#92400e" stroke-width="3.0"/>',
        f'<path d="M {bx(6.25):.1f} {by(82.125 + 28.0) + 11:.1f} A {28.0 * S:.1f} {28.0 * S:.1f} 0 0 0 {bx(34.25):.1f} {by(82.125) + 11:.1f}" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="5,3"/>',
        # Bath switch (blue) & Hallway baseboard outlet (yellow)
        f'<rect x="{bx(51.0):.1f}" y="{by(82.125) - 8:.1f}" width="14" height="8" rx="1.5" fill="#1d4ed8"/>',
        f'<rect x="{bx(48.0):.1f}" y="{by(82.125) + 12:.1f}" width="16" height="8" rx="1.5" fill="#eab308" stroke="#713f12" stroke-width="1.2"/>',
        # Sheet pointers
        f'<line x1="{bx(32.0):.1f}" y1="{by(57.0):.1f}" x2="{bx(14.0):.1f}" y2="{by(57.0):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(26.0):.1f}" y="{by(54.0):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#1e3a2f">BW-03</text>',
        f'<line x1="{bx(36.0):.1f}" y1="{by(45.5):.1f}" x2="{bx(56.0):.1f}" y2="{by(45.5):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(44.0):.1f}" y="{by(42.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#1e3a2f">BW-04</text>',
        f'<line x1="{bx(45.0):.1f}" y1="{by(67.0):.1f}" x2="{bx(45.0):.1f}" y2="{by(78.0):.1f}" stroke="#1e3a2f" stroke-width="1.6" marker-end="url(#kp_arr)"/>',
        f'<text x="{bx(45.0):.1f}" y="{by(64.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#1e3a2f">BW-05</text>',
        # Left margin callouts (all plain words)
        f'<text x="134" y="{by(13.0):.1f}" text-anchor="end" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, '5-1/2" Pine Window', 'Ventana Pino 5-1/2"')) + '</text>',
        f'<text x="134" y="{by(18.5):.1f}" text-anchor="end" font-size="10.8" font-weight="700" fill="#b45309">' + esc(tr(lang, '(Pre-Seal · 43" Stool)', '(Pre-Sellar · Repisa 43")')) + '</text>',
        f'<text x="134" y="{by(35.0):.1f}" text-anchor="end" font-size="10.9" font-weight="800" fill="#0284c7">' + esc(tr(lang, '35" Tile Bullnose', 'Bullnose a 35"')) + '</text>',
        f'<text x="134" y="{by(53.0):.1f}" text-anchor="end" font-size="11.0" font-weight="800" fill="#15803d">' + esc(tr(lang, 'West ~45-1/2"', 'Oeste ~45-1/2"')) + '</text>',
        f'<text x="134" y="{by(58.5):.1f}" text-anchor="end" font-size="10.8" font-weight="700" fill="#166534">' + esc(tr(lang, '(Assumed · Verify)', '(Asumido · Verificar)')) + '</text>',
        f'<text x="134" y="{by(79.0):.1f}" text-anchor="end" font-size="10.9" font-weight="800" fill="#b91c1c">' + esc(tr(lang, 'West Tape 0"', 'Cinta 0" Oeste')) + '</text>',
        # Door label cleanly LEFT of vertical door leaf & swing arc (0 overlap)
        f'<line data-leader="1" x1="140" y1="{by(98.0):.1f}" x2="{bx(6.25) - 3.0:.1f}" y2="{by(98.0):.1f}" stroke="#92400e" stroke-width="1.2"/>',
        f'<text x="136" y="{by(95.5):.1f}" text-anchor="end" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, '28" Outward Door', 'Puerta 28" Afuera')) + '</text>',
        f'<text x="136" y="{by(101.0):.1f}" text-anchor="end" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, 'West Hinges, East Latch', 'Bisagras O, Chapa E')) + '</text>',
        # Right margin callouts
        f'<text x="{bx(72.125) + 14:.1f}" y="{by(35.0):.1f}" text-anchor="start" font-size="10.8" font-weight="800" fill="#0284c7">' + esc(tr(lang, 'East 0" (35" Tile)', 'Este 0" (Azulejo 35")')) + '</text>',
        f'<text x="{bx(72.125) + 14:.1f}" y="{by(50.5):.1f}" text-anchor="start" font-size="10.9" font-weight="800" fill="#15803d">' + esc(tr(lang, 'East ~47-1/8"', 'Este ~47-1/8"')) + '</text>',
        f'<text x="{bx(72.125) + 14:.1f}" y="{by(56.0):.1f}" text-anchor="start" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, '3 Bays on 1-5/8"', '3 Paneles en 1-5/8"')) + '</text>',
        f'<text x="{bx(72.125) + 14:.1f}" y="{by(61.5):.1f}" text-anchor="start" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, 'East Furring', 'Engrosado Este')) + '</text>',
        f'<text x="{bx(72.125) + 14:.1f}" y="{by(80.0):.1f}" text-anchor="start" font-size="10.8" font-weight="800" fill="#b91c1c">' + esc(tr(lang, 'SE Corner = South 0"', 'Esquina SE = Sur 0"')) + '</text>',
        # Bottom right callouts (well clear of swing arc ending at bx(34.25))
        f'<text x="{bx(56.0):.1f}" y="{by(82.125) + 34:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#15803d">' + esc(tr(lang, 'South Pier & Bath Switch', 'Mocheta Sur y Apagador')) + '</text>',
        f'<text x="{bx(56.0):.1f}" y="{by(82.125) + 49:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#854d0e">' + esc(tr(lang, 'Hall Baseboard Outlet', 'Contacto Base Pasillo')) + '</text>',
        f'<text x="{bx(56.0):.1f}" y="{by(82.125) + 64:.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#b91c1c">' + esc(tr(lang, '(Rough In Open Wall)', '(Cablear Muro Abierto)')) + '</text>',
        scale_bar_svg(212.0, H - 27.0, S, 36, lang, '~7/16" = 1\'-0"'),
        compass_svg(W - 36.0, H - 35.0, lang),
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# FIGURE 2 (BW-02): ILLUSTRATED 7-STAGE CHRONOLOGICAL ORDER OF WORK
# ==============================================================================
def svg_order_of_work_strip(data: Dict[str, Any], lang: str, W: int = 966, H: int = 236) -> str:
    p: List[str] = [
        f'<svg id="svg-order-strip" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ow"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="17" text-anchor="middle" font-size="12.0" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, "2. ILLUSTRATED 7-STAGE CHRONOLOGICAL ORDER OF WORK", "2. SECUENCIA CRONOLÓGICA ILUSTRADA DE 7 ETAPAS DE TRABAJO")) + '</text>',
    ]
    cards = [
        ("1", "#dc2626", "#fef2f2",
         tr(lang, "1. Open-Wall Prep", "1. Muro Abierto"),
         tr(lang, "Hall outlet in base", "Contacto en pasillo"),
         tr(lang, "1-5/8\" furring (#9×3\")", "Tiras 1-5/8\" (#9×3\")"),
         tr(lang, "1/2\" drywall & skim", "Tablaroca 1/2\" y pasta")),
        ("2", "#b45309", "#fffbeb",
         tr(lang, "2. Cut & Seal Trim", "2. Cortar y Sellar"),
         tr(lang, "Cut 43\" stool & casings", "Cortar repisa y marcos"),
         tr(lang, "2 coats shellac or oil", "2 manos goma laca"),
         tr(lang, "on all faces & cut ends", "en las 6 caras y cantos")),
        ("3", "#0369a1", "#f0f9ff",
         tr(lang, "3. Casings & Tile", "3. Marcos y Azulejo"),
         tr(lang, "Set 43\" wood stool", "Fijar repisa de 43\""),
         tr(lang, "5-1/2\" pine casings", "Chambranas de 5-1/2\""),
         tr(lang, "& 35\" tile bullnose", "y bullnose a 35\"")),
        ("4", "#0f766e", "#f0fdfa",
         tr(lang, "4. Tape 3 Spans", "4. Medir 3 Claros"),
         tr(lang, "Tape West, East, South", "Medir Oeste, Este, Sur"),
         tr(lang, "Recompute bay widths", "Recalcular paneles"),
         tr(lang, "(Toilet check: PARKED)", "(Inodoro: EN ESPERA)")),
        ("5", "#d97706", "#fefce8",
         tr(lang, "5. Cut & Seal Ends", "5. Cortar y Sellar"),
         tr(lang, "Cut 18 pine sticks", "Cortar 18 tramos"),
         tr(lang, "2 coats shellac or oil", "2 manos goma laca"),
         tr(lang, "on every fresh cut", "en cada corte nuevo")),
        ("6", "#15803d", "#f0fdf4",
         tr(lang, "6. Paint & Nail", "6. Pintar y Clavar"),
         tr(lang, "Paint panel drywall", "Pintar paños de muro"),
         tr(lang, "2-1/2\" stainless nails", "Clavos inox de 2-1/2\""),
         tr(lang, "1-1/2\" brads on beads", "Clavillos 1-1/2\" moldura")),
        ("7", "#7e22ce", "#faf5ff",
         tr(lang, "7. Fill, Enamel, Seal", "7. Resanar y Esmalte"),
         tr(lang, "Fill, sand, spot-prime", "Resanar, lijar, sellar"),
         tr(lang, "Caulk, 2 coats enamel", "Acrílico y 2 esmaltes"),
         tr(lang, "Pull shims, silicone", "Sacar calzas, silicona")),
    ]
    cw = 130.0
    gap = 6.6
    x0 = 8.0
    for i, (_num, stroke, bg, t1, l1, l2, l3) in enumerate(cards):
        cx = x0 + i * (cw + gap)
        p.append(f'<rect x="{cx:.1f}" y="25" width="{cw:.1f}" height="205" rx="6" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="42" text-anchor="middle" font-size="10.9" font-weight="800" fill="{stroke}">{esc(t1)}</text>')
        mx, my, mw, mh = cx + 8, 49, cw - 16, 94
        p.append(f'<rect x="{mx:.1f}" y="{my}" width="{mw:.1f}" height="{mh}" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.0"/>')
        if i == 0:
            p.append(f'<rect x="{mx + 10:.1f}" y="{my + 8}" width="12" height="78" fill="url(#ow_stud)" stroke="#b45309"/>')
            p.append(f'<rect x="{mx + 28:.1f}" y="{my + 66}" width="18" height="12" fill="#fde047" stroke="#a16207" stroke-width="1.3"/>')
            p.append(f'<line x1="{mx + 37:.1f}" y1="{my + 66}" x2="{mx + 37:.1f}" y2="{my + 20}" stroke="#eab308" stroke-width="2.8"/>')
            p.append(f'<rect x="{mx + 26:.1f}" y="{my + 8}" width="28" height="14" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>')
            p.append(f'<text x="{mx + 58:.1f}" y="{my + 20}" font-size="10.8" font-weight="800" fill="#0f172a">' + esc(tr(lang, "Attic", "Ático")) + '</text>')
            p.append(f'<text x="{mx + 52:.1f}" y="{my + 76}" font-size="10.8" font-weight="800" fill="#854d0e">12/2</text>')
        elif i == 1:
            p.append(f'<rect x="{mx + 14:.1f}" y="{my + 24}" width="{mw - 28:.1f}" height="26" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>')
            p.append(f'<rect x="{mx + 14:.1f}" y="{my + 24}" width="{mw - 28:.1f}" height="26" fill="none" stroke="#f59e0b" stroke-width="3.0" stroke-dasharray="4,2"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 76}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, "All 6 Sides", "6 Caras")) + '</text>')
        elif i == 2:
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 12}" width="22" height="70" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>')
            p.append(f'<rect x="{mx + mw - 36:.1f}" y="{my + 12}" width="24" height="70" fill="#bae6fd" stroke="#0284c7" stroke-width="1.3"/>')
            p.append(f'<line x1="{mx + 34:.1f}" y1="{my + 44}" x2="{mx + mw - 36:.1f}" y2="{my + 44}" stroke="#d97706" stroke-width="3.0"/>')
        elif i == 3:
            p.append(f'<line x1="{mx + 12:.1f}" y1="{my + 36}" x2="{mx + mw - 12:.1f}" y2="{my + 36}" stroke="#b91c1c" stroke-width="2.0" marker-start="url(#ow_arrRed)" marker-end="url(#ow_arrRed)"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 27}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0f172a">' + esc(tr(lang, "____ in.", "____ pulg.")) + '</text>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 72}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0f766e">' + esc(tr(lang, "3 Clear Spans", "3 Claros")) + '</text>')
        elif i == 4:
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 34}" width="66" height="24" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
            p.append(f'<rect x="{mx + 74:.1f}" y="{my + 34}" width="6" height="24" fill="#f59e0b"/>')
            p.append(f'<circle cx="{mx + 92:.1f}" cy="{my + 24}" r="11" fill="#e2e8f0" stroke="#475569" stroke-width="1.3" stroke-dasharray="3,2"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 80}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, "2× Sealer", "2× Sellador")) + '</text>')
        elif i == 5:
            p.append(f'<line x1="{mx + 8:.1f}" y1="{my + 16}" x2="{mx + mw - 8:.1f}" y2="{my + 16}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="4,2"/>')
            for bx_i in range(3):
                p.append(f'<rect x="{mx + 14 + bx_i * 30:.1f}" y="{my + 24}" width="22" height="42" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
            p.append(f'<rect x="{mx + 12:.1f}" y="{my + 68}" width="{mw - 24:.1f}" height="16" fill="#d1fae5" stroke="#166534"/>')
        else:
            p.append(f'<rect x="{mx + 8:.1f}" y="{my + 12}" width="{mw - 16:.1f}" height="30" rx="4" fill="#ede9fe" stroke="#7e22ce"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 31}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#6b21a8">' + esc(tr(lang, "1. Fill & Enamel", "1. Resane/Esmalte")) + '</text>')
            p.append(f'<rect x="{mx + 8:.1f}" y="{my + 52}" width="{mw - 16:.1f}" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7"/>')
            p.append(f'<text x="{mx + mw / 2:.1f}" y="{my + 71}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0369a1">' + esc(tr(lang, "2. Silicone Last", "2. Silicona Final")) + '</text>')

        p.append(f'<text x="{cx + cw / 2:.1f}" y="166" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0f172a">{esc(l1)}</text>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="185" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">{esc(l2)}</text>')
        p.append(f'<text x="{cx + cw / 2:.1f}" y="204" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">{esc(l3)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 3A (BW-03): WEST SINK WALL FACE-ON ELEVATION (ASSUMED ~45-1/2" SPAN)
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
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '3A. WEST SINK WALL — FACE-ON (DRAWN ON ASSUMED ~45-1/2" SPAN — VERIFY)', '3A. MURO OESTE LAVABO — FRONTAL (SOBRE CLARO ASUMIDO ~45-1/2" — VERIFICAR)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Left 0" = 3/4" Face of South 1×6 Door Casing | Facing West (Wood CL = 22-11/16") | North 43" Stool', 'Izq. 0" = Cara 3/4" Chambrana Sur 1×6 | Mirando al Oeste (Eje Madera = 22-11/16") | Repisa 43" Norte')) + '</text>',
        # Perpendicular South wall section (-4.75" to -0.75") + projecting 3/4" edge of South 1x6 door casing (-0.75" to 0")
        f'<rect x="{wx(-4.75):.1f}" y="{wy(top_aff):.1f}" width="{4.0 * S:.1f}" height="{top_aff * S:.1f}" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>',
        f'<rect x="{wx(-0.75):.1f}" y="{wy(82.0):.1f}" width="{0.75 * S:.1f}" height="{82.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>',
        f'<text x="{wx(-2.75):.1f}" y="{wy(68.5):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e" transform="rotate(-90 {wx(-2.75):.1f} {wy(68.5):.1f})">'
        + esc(tr(lang, '3/4" SOUTH CASING EDGE', 'CANTO 3/4" CHAMBRANA SUR')) + '</text>',
        # Upper dry wall + dashed 16" O.C. studs
        f'<rect x="{wx(0):.1f}" y="{wy(top_aff):.1f}" width="{45.5 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>',
    ]
    for stud_x in (11.0, 27.0, 43.0):
        p.append(f'<line x1="{wx(stud_x):.1f}" y1="{wy(86.0):.1f}" x2="{wx(stud_x):.1f}" y2="{wy(0.5):.1f}" stroke="#cbd5e1" stroke-width="1.0" stroke-dasharray="3,3"/>')

    p.extend([
        # Wet North half of West wall (45-1/2" to 82-1/8")
        f'<rect x="{wx(45.5):.1f}" y="{wy(top_aff):.1f}" width="{36.625 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#ecfdf5" stroke="#64748b" stroke-width="1.1"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(43.0):.1f}" width="{36.625 * S:.1f}" height="{43.0 * S:.1f}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(43.0):.1f}" width="{2.0 * S:.1f}" height="{43.0 * S:.1f}" fill="#bae6fd" stroke="#0369a1" stroke-width="1.1"/>',
        # 1/8" Frost silicone joint at 45-3/8" to 45-1/2"
        f'<rect x="{wx(45.375):.1f}" y="{wy(43.0):.1f}" width="{0.125 * S + 1.4:.1f}" height="{43.0 * S:.1f}" fill="#38bdf8"/>',
        # Frosted window with 1x6 (5-1/2") pre-sealed solid pine casing & 43" wood stool
        f'<rect x="{wx(46.5):.1f}" y="{wy(81.0):.1f}" width="{31.5 * S:.1f}" height="{38.0 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>',
        f'<rect id="we_win_glass" x="{wx(52.0):.1f}" y="{wy(75.5):.1f}" width="{20.5 * S:.1f}" height="{32.5 * S:.1f}" fill="#f1f5f9" stroke="#334155" stroke-width="1.4"/>',
        f'<line x1="{wx(52.0):.1f}" y1="{wy(59.5):.1f}" x2="{wx(72.5):.1f}" y2="{wy(59.5):.1f}" stroke="#334155" stroke-width="2.0"/>',
        f'<rect x="{wx(45.5):.1f}" y="{wy(43.0):.1f}" width="{33.5 * S:.1f}" height="{0.75 * S:.1f}" fill="#d97706" stroke="#78350f" stroke-width="1.3"/>',
        f'<text data-fit-rect="we_win_glass" x="{wx(62.25):.1f}" y="{wy(69.5):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#78350f">' + esc(tr(lang, "Frosted", "Ventana")) + '</text>',
        f'<text data-fit-rect="we_win_glass" x="{wx(62.25):.1f}" y="{wy(65.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#78350f">' + esc(tr(lang, "Window", "Esmerilada")) + '</text>',
        f'<text data-fit-rect="we_win_glass" x="{wx(62.25):.1f}" y="{wy(54.2):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e">' + esc(tr(lang, '5-1/2" Pine', 'Pino 5-1/2"')) + '</text>',
        f'<text data-fit-rect="we_win_glass" x="{wx(62.25):.1f}" y="{wy(49.8):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#b45309">' + esc(tr(lang, "Pre-Seal 6 Sides", "Pre-Sellar")) + '</text>',
        f'<rect x="{wx(50.125):.1f}" y="{wy(22.0):.1f}" width="{32.0 * S:.1f}" height="{22.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>',
        f'<line x1="{wx(50.125):.1f}" y1="{wy(20.5):.1f}" x2="{wx(82.125):.1f}" y2="{wy(20.5):.1f}" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="{wx(66.1):.1f}" y="{wy(12.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, '32" Tub End (22")', 'Tina 32" (22")')) + '</text>',
        f'<text x="{wx(66.1):.1f}" y="{wy(8.5):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#0369a1">' + esc(tr(lang, "Square Apron", "Faldón Recto")) + '</text>',
        f'<text x="{wx(64.0):.1f}" y="{wy(32.5):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">' + esc(tr(lang, '43" Wood Stool', 'Repisa de 43"')) + '</text>',
        f'<text x="{wx(64.0):.1f}" y="{wy(28.5):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#0284c7">' + esc(tr(lang, '& 35" Tile Bullnose', 'y Bullnose a 35"')) + '</text>',
        # 43" Primed Solid Pine Stack spanning 0" to 45-3/8" (leaving 1/8" Frost silicone joint at 45-3/8" to 45-1/2")
        f'<rect x="{wx(0):.1f}" y="{wy(0.125):.1f}" width="{45.375 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect id="we_base_rect" x="{wx(0):.1f}" y="{wy(7.375):.1f}" width="{45.375 * S:.1f}" height="{7.25 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(36.75):.1f}" width="{45.375 * S:.1f}" height="{29.375 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(42.25):.1f}" width="{45.375 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{wx(0):.1f}" y="{wy(43.0):.1f}" width="{45.375 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ])
    for st in wdata["stiles"]:
        p.append(f'<rect x="{wx(st["x0"]):.1f}" y="{wy(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{29.375 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    for idx, bay in enumerate(wdata["bays"], start=1):
        bx0, bx1 = bay["x0"], bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 7.375 + 1.0625, 36.75 - 1.0625
        sid_r = f"we_sight_{idx}"
        p.append(f'<rect id="{sid_r}" x="{wx(ix0):.1f}" y="{wy(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{wx(bx0):.1f}" y1="{wy(36.75):.1f}" x2="{wx(ix0):.1f}" y2="{wy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx1):.1f}" y1="{wy(36.75):.1f}" x2="{wx(ix1):.1f}" y2="{wy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx0):.1f}" y1="{wy(7.375):.1f}" x2="{wx(ix0):.1f}" y2="{wy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{wx(bx1):.1f}" y1="{wy(7.375):.1f}" x2="{wx(ix1):.1f}" y2="{wy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = wx((bx0 + bx1) / 2.0)
        bay_lbl = tr(lang, f"Bay {idx}", f"Panel {idx}")
        p.append(f'<text data-fit-rect="{sid_r}" x="{cx_b:.1f}" y="{wy(24.6):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#14532d">{esc(bay_lbl)}</text>')

    p.append(
        f'<text data-fit-rect="we_base_rect" x="{wx(22.6875):.1f}" y="{wy(4.5):.1f}" text-anchor="middle" '
        f'font-size="10.9" font-weight="800" fill="#14532d">'
        + esc(tr(lang, '7-1/4" Pine Base (1/8" Shims)', 'Base Pino 7-1/4" (Calzas 1/8")')) + '</text>'
    )
    # Ghosted 24" pedestal + drain & copper stubs (positioned cleanly clear of Bay 2 label at 24.6")
    p.append(f'<ellipse cx="{wx(22.6875):.1f}" cy="{wy(32.2):.1f}" rx="{12.0 * S:.1f}" ry="{2.0 * S:.1f}" fill="#ffffff" fill-opacity="0.86" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(f'<circle cx="{wx(22.6875):.1f}" cy="{wy(18.5):.1f}" r="5.0" fill="#cbd5e1" stroke="#334155" stroke-width="1.3"/>')
    p.append(f'<circle cx="{wx(20.4):.1f}" cy="{wy(14.8):.1f}" r="2.9" fill="#fed7aa" stroke="#b45309" stroke-width="1.1"/>')
    p.append(f'<circle cx="{wx(25.0):.1f}" cy="{wy(14.8):.1f}" r="2.9" fill="#fed7aa" stroke="#b45309" stroke-width="1.1"/>')
    # True Wood Centerline = 22-11/16" stopping at 43" cap (never crossing Bay 2!)
    p.append(f'<line x1="{wx(22.6875):.1f}" y1="{wy(82.5):.1f}" x2="{wx(22.6875):.1f}" y2="{wy(43.0):.1f}" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="5,3"/>')
    p.append(f'<rect id="we_b19_rect" x="{wx(14.8125):.1f}" y="{wy(73.625):.1f}" width="{15.75 * S:.1f}" height="{23.625 * S:.1f}" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>')
    p.append(f'<rect x="{wx(13.5):.1f}" y="{wy(75.2):.1f}" width="{18.375 * S:.1f}" height="{25.6 * S:.1f}" fill="none" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="3,3"/>')
    p.append(f'<text data-fit-rect="we_b19_rect" x="{wx(22.6875):.1f}" y="{wy(63.8):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e">' + esc(tr(lang, "Surface", "Botiquín")) + '</text>')
    p.append(f'<text data-fit-rect="we_b19_rect" x="{wx(22.6875):.1f}" y="{wy(59.4):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e">' + esc(tr(lang, "Mirror", "Superf.")) + '</text>')
    p.append(f'<text x="{wx(22.6875):.1f}" y="{wy(84.4):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">' + esc(tr(lang, 'Wood CL = 22-11/16" (Verify Photo Box)', 'Eje 22-11/16" (Verificar Caja Foto)')) + '</text>')

    for sx, lbl_en, lbl_es in ((7.5, "Left", "Izq."), (38.0, "Right", "Der.")):
        p.append(f'<rect x="{wx(sx - 2.5):.1f}" y="{wy(73.0):.1f}" width="{5.0 * S:.1f}" height="{16.0 * S:.1f}" rx="3" fill="#fef08a" stroke="#a16207" stroke-width="1.3"/>')
        p.append(f'<text x="{wx(sx):.1f}" y="{wy(75.5):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#713f12">' + esc(tr(lang, lbl_en, lbl_es)) + '</text>')
    # Horizontal Vanity GFCI outlet at 48" AFF (4.5" wide x 2.75" tall -> plate top at 49-3/8", clearing 50" mirror bottom by 5/8")
    p.append(f'<rect x="{wx(8.5 - 2.25):.1f}" y="{wy(49.375):.1f}" width="{4.5 * S:.1f}" height="{2.75 * S:.1f}" rx="2" fill="#15803d" stroke="#ffffff" stroke-width="1.0"/>')
    p.append(f'<text x="{wx(7.3):.1f}" y="{wy(52.2):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#166534">' + esc(tr(lang, 'Vanity 48" (OPEN)', 'Lavabo 48" (ABIERTO)')) + '</text>')

    p.append(f'<line x1="{wx(-5.0):.1f}" y1="{wy(0):.1f}" x2="{wx(83.0):.1f}" y2="{wy(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="16" y1="{wy(43.0):.1f}" x2="16" y2="{wy(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#we_arr)" marker-end="url(#we_arr)"/>')
    p.append(f'<text x="31" y="{wy(21.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#166534" transform="rotate(-90 31 {wy(21.5):.1f})">' + esc(tr(lang, '43" AFF (7-1/4" Pine)', '43" SNPT (Pino 7-1/4")')) + '</text>')
    y_dim = wy(0) + 18.0
    p.append(f'<line x1="{wx(0):.1f}" y1="{y_dim:.1f}" x2="{wx(45.5):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#we_arr)" marker-end="url(#we_arr)"/>')
    p.append(pill_svg(wx(22.75), y_dim, tr(lang, '~45-1/2" (45-3/8" + 1/8" · OPEN)', '~45-1/2" (45-3/8" + 1/8" · ABIERTO)'), "#ecfdf5", "#166534", "#14532d", 10.8))
    p.append(f'<text x="{wx(1.25):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">0"–2-1/2"</text>')
    p.append(f'<text x="{wx(15.5):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">14-1/4"–16-3/4"</text>')
    p.append(f'<text x="{wx(29.875):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">28-5/8"–31-1/8"</text>')
    p.append(f'<text x="{wx(44.125):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">42-7/8"–45-3/8"</text>')
    p.append(scale_bar_svg(wx(60.0), y_dim + 24.0, S, 24, lang, '~9/16" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 3B (BW-04): EAST TOILET WALL FACE-ON ELEVATION (ASSUMED ~47-1/8" SPAN)
# ==============================================================================
def svg_east_elevation(data: Dict[str, Any], lang: str, W: int = 590, H: int = 540) -> str:
    S = 4.55
    ox = 66.0
    oy = 52.0
    top_aff = 88.0

    def ex(pos_in: float) -> float:
        return ox + pos_in * S

    def ey(aff: float) -> float:
        return oy + (top_aff - aff) * S

    edata = data["walls"]["east"]
    p: List[str] = [
        f'<svg id="svg-east-elev" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ee"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '3B. EAST TOILET WALL — FACE-ON (DRAWN ON ASSUMED ~47-1/8" SPAN — VERIFY)', '3B. MURO ESTE INODORO — FRONTAL (SOBRE CLARO ASUMIDO ~47-1/8" — VERIFICAR)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Left 0" = 35" Tile Bullnose (1/8" Joint) | Facing East | Southeast Corner (47-1/8")', 'Izq. 0" = Bullnose a 35" (Junta 1/8") | Mirando al Este | Esquina Sureste (47-1/8")')) + '</text>',
        f'<rect x="{ex(0):.1f}" y="{ey(top_aff):.1f}" width="{35.0 * S:.1f}" height="{top_aff * S:.1f}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.3"/>',
        f'<rect x="{ex(33.0):.1f}" y="{ey(top_aff):.1f}" width="{2.0 * S:.1f}" height="{top_aff * S:.1f}" fill="#bae6fd" stroke="#0369a1" stroke-width="1.2"/>',
        f'<rect x="{ex(0):.1f}" y="{ey(22.0):.1f}" width="{32.0 * S:.1f}" height="{22.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>',
        # Shower valve & tub spout — both cleanly labeled
        f'<circle cx="{ex(10.5):.1f}" cy="{ey(46.0):.1f}" r="7.5" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        f'<text x="{ex(21.5):.1f}" y="{ey(45.2):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#78350f">' + esc(tr(lang, "Valve", "Válvula")) + '</text>',
        f'<rect x="{ex(8.5):.1f}" y="{ey(28.0):.1f}" width="10" height="5" rx="2" fill="#fde68a" stroke="#b45309" stroke-width="1.1"/>',
        f'<text x="{ex(21.5):.1f}" y="{ey(26.8):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#78350f">' + esc(tr(lang, "Tub Spout", "Salida Tina")) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(68.0):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0369a1">' + esc(tr(lang, "3×6 Shower Tile", "Azulejo Ducha 3×6")) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(63.2):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#0284c7">' + esc(tr(lang, '2"×6" Bullnose at 35"', 'Bullnose 2"×6" a 35"')) + '</text>',
        f'<text x="{ex(16.0):.1f}" y="{ey(12.0):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, '32" Tub End (22")', 'Tina 32" (22")')) + '</text>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(top_aff):.1f}" width="{47.0 * S:.1f}" height="{(top_aff - 43.0) * S:.1f}" fill="#f8fafc" stroke="#64748b" stroke-width="1.2"/>',
    ]
    for stud_y in (46.0, 62.0, 78.0):
        p.append(f'<line x1="{ex(stud_y):.1f}" y1="{ey(86.0):.1f}" x2="{ex(stud_y):.1f}" y2="{ey(0.5):.1f}" stroke="#cbd5e1" stroke-width="1.0" stroke-dasharray="3,3"/>')

    p.extend([
        f'<text x="{ex(58.6):.1f}" y="{ey(81.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#334155">' + esc(tr(lang, '1/2" Drywall on 1-5/8" Furring', 'Tablaroca 1/2" en Tiras de 1-5/8"')) + '</text>',
        f'<text x="{ex(58.6):.1f}" y="{ey(76.2):.1f}" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, '(#9×3" Screws · 2-1/2" SS Nails)', '(Tornillos #9×3" · Clavos Inox 2-1/2")')) + '</text>',
        # 1/8" Frost silicone joint at 35" to 35-1/8"
        f'<rect x="{ex(35.0):.1f}" y="{ey(43.0):.1f}" width="{0.125 * S + 1.4:.1f}" height="{43.0 * S:.1f}" fill="#38bdf8"/>',
        # 47" wood stack (1/8" to 47-1/8"; under-cap cove stops at 46-3/8" South rail face)
        f'<rect x="{ex(35.125):.1f}" y="{ey(0.125):.1f}" width="{47.0 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect id="ee_base_rect" x="{ex(35.125):.1f}" y="{ey(7.375):.1f}" width="{47.0 * S:.1f}" height="{7.25 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(36.75):.1f}" width="{47.0 * S:.1f}" height="{29.375 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(42.25):.1f}" width="{47.0 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{ex(35.125):.1f}" y="{ey(43.0):.1f}" width="{47.0 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ])
    for st in edata["stiles"]:
        p.append(f'<rect x="{ex(35.0 + st["x0"]):.1f}" y="{ey(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{29.375 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    # Dashed 3/4" overlap line on East corner stile (46-3/8" to 47-1/8" covered by South corner stile)
    p.append(f'<line x1="{ex(35.0 + 46.375):.1f}" y1="{ey(43.0):.1f}" x2="{ex(35.0 + 46.375):.1f}" y2="{ey(0):.1f}" stroke="#15803d" stroke-width="1.1" stroke-dasharray="3,2"/>')

    for idx, bay in enumerate(edata["bays"], start=1):
        bx0, bx1 = 35.0 + bay["x0"], 35.0 + bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 7.375 + 1.0625, 36.75 - 1.0625
        sid_r = f"ee_sight_{idx}"
        p.append(f'<rect id="{sid_r}" x="{ex(ix0):.1f}" y="{ey(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{ex(bx0):.1f}" y1="{ey(36.75):.1f}" x2="{ex(ix0):.1f}" y2="{ey(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx1):.1f}" y1="{ey(36.75):.1f}" x2="{ex(ix1):.1f}" y2="{ey(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx0):.1f}" y1="{ey(7.375):.1f}" x2="{ex(ix0):.1f}" y2="{ey(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{ex(bx1):.1f}" y1="{ey(7.375):.1f}" x2="{ex(ix1):.1f}" y2="{ey(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = ex((bx0 + bx1) / 2.0)
        bay_lbl = tr(lang, f"Bay {idx}", f"Panel {idx}")
        p.append(f'<text data-fit-rect="{sid_r}" x="{cx_b:.1f}" y="{ey(31.2):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#14532d">{esc(bay_lbl)}</text>')

    # Ghosted parked toilet tank & bowl rim stopping above base text so zero lines cross base label
    wc_x = 58.25
    p.append(f'<rect x="{ex(wc_x - 8.25):.1f}" y="{ey(28.0):.1f}" width="{16.5 * S:.1f}" height="{11.0 * S:.1f}" rx="3" fill="#ffffff" fill-opacity="0.55" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(f'<rect x="{ex(wc_x - 6.5):.1f}" y="{ey(17.0):.1f}" width="{13.0 * S:.1f}" height="{6.8 * S:.1f}" rx="4" fill="#ffffff" fill-opacity="0.55" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4,2"/>')
    p.append(
        f'<text data-fit-rect="ee_base_rect" x="{ex(58.625):.1f}" y="{ey(4.5):.1f}" text-anchor="middle" '
        f'font-size="10.9" font-weight="800" fill="#14532d">'
        + esc(tr(lang, '7-1/4" Pine Base (1/8" Shims)', 'Base Pino 7-1/4" (Calzas 1/8")')) + '</text>'
    )
    p.append(f'<text x="{ex(58.6):.1f}" y="{ey(65.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#475569">' + esc(tr(lang, "Parked Toilet (9-1/8\" to Pine)", "Inodoro en Espera (9-1/8\" al Pino)")) + '</text>')
    # Horizontal Toilet GFCI outlet in Bay 3 (centered 15-1/2" AFF; horizontal vs vertical OPEN)
    t1_x = 35.0 + 38.4375
    p.append(f'<rect x="{ex(t1_x) - 10.2:.1f}" y="{ey(15.5) - 6.2:.1f}" width="20.4" height="12.5" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.1"/>')
    p.append(
        f'<polyline data-leader="1" points="{ex(t1_x) + 10.8:.1f},{ey(15.5):.1f} {ex(77.5):.1f},{ey(15.5):.1f} '
        f'{ex(77.5):.1f},{ey(48.0):.1f} {ex(61.5):.1f},{ey(49.2):.1f}" fill="none" stroke="#1d4ed8" stroke-width="1.2"/>'
    )
    p.append(pill_svg(ex(59.5), ey(52.2), tr(lang, 'Toilet GFCI at 15-1/2" (horizontal or vertical OPEN)', 'GFCI Inodoro a 15-1/2" (ABIERTO)'), "#eff6ff", "#2563eb", "#1e40af", 10.7))

    p.append(f'<rect x="{ex(82.125):.1f}" y="{ey(top_aff):.1f}" width="8" height="{top_aff * S:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>')
    p.append(f'<line x1="{ex(-2.0):.1f}" y1="{ey(0):.1f}" x2="{ex(84.5):.1f}" y2="{ey(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="{W - 28:.1f}" y1="{ey(43.0):.1f}" x2="{W - 28:.1f}" y2="{ey(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#ee_arr)" marker-end="url(#ee_arr)"/>')
    p.append(f'<text x="{W - 14:.1f}" y="{ey(21.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#166534" transform="rotate(-90 {W - 14:.1f} {ey(21.5):.1f})">' + esc(tr(lang, '43" AFF Cap', 'Tapa 43" SNPT')) + '</text>')
    y_dim = ey(0) + 18.0
    p.append(f'<line x1="{ex(35.0):.1f}" y1="{y_dim:.1f}" x2="{ex(82.125):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#ee_arr)" marker-end="url(#ee_arr)"/>')
    p.append(pill_svg(ex(58.56), y_dim, tr(lang, '~47-1/8" (1/8" + 47" · OPEN)', '~47-1/8" (1/8" + 47" · ABIERTO)'), "#ecfdf5", "#166534", "#14532d", 10.8))
    p.append(f'<text x="{ex(38.2):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">1/8"–2-5/8"</text>')
    p.append(f'<text x="{ex(50.9):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">14-11/16"–17-3/16"</text>')
    p.append(f'<text x="{ex(65.5):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">29-5/16"–31-13/16"</text>')
    p.append(f'<text x="{ex(79.5):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">43-7/8"–47-1/8"</text>')
    p.append(scale_bar_svg(ex(-0.5), y_dim + 24.0, S, 24, lang, '~9/16" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 3C (BW-05): SOUTH ENTRY WALL FACE-ON ELEVATION (ASSUMED ~32-5/8" PIER)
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
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '3C. SOUTH ENTRY WALL — FACE-ON (ASSUMED ~32-5/8" PIER + 28" DOOR — VERIFY)', '3C. MURO SUR ENTRADA — FRONTAL (MOCHETA ~32-5/8" + PUERTA 28" — VERIFICAR)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Left 0" = Bare SE Corner (0"–3/4" East Pine) | Facing South | 5-1/2" Casing + 28" Door', 'Izq. 0" = Esquina SE (0"–3/4" Pino Este) | Mirando al Sur | Chambrana 5-1/2" + Puerta 28"')) + '</text>',
        f'<rect x="{sx(0):.1f}" y="{sy(top_aff):.1f}" width="{72.125 * S:.1f}" height="{top_aff * S:.1f}" fill="#f8fafc" stroke="#0f172a" stroke-width="1.6"/>',
        f'<line x1="{sx(16.0):.1f}" y1="{sy(86.0):.1f}" x2="{sx(16.0):.1f}" y2="{sy(0.5):.1f}" stroke="#cbd5e1" stroke-width="1.0" stroke-dasharray="3,3"/>',
        # 0" to 3/4" occupied by East wall 3/4" pine (East Base, East Corner Stile, East Rail)
        f'<rect x="{sx(0):.1f}" y="{sy(42.25):.1f}" width="{0.75 * S:.1f}" height="{42.25 * S:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.2"/>',
        # South wood stack: 31-7/8" base & rail (3/4" to 32-5/8"), 1-1/2" East cap nose + 31-1/8" South cap
        f'<rect x="{sx(0.75):.1f}" y="{sy(0.125):.1f}" width="{31.875 * S:.1f}" height="{0.125 * S + 1.2:.1f}" fill="#f59e0b"/>',
        f'<rect id="se_base_rect" x="{sx(0.75):.1f}" y="{sy(7.375):.1f}" width="{31.875 * S:.1f}" height="{7.25 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        f'<rect x="{sx(0.75):.1f}" y="{sy(36.75):.1f}" width="{31.875 * S:.1f}" height="{29.375 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.2"/>',
        f'<rect x="{sx(0.75):.1f}" y="{sy(42.25):.1f}" width="{31.875 * S:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>',
        f'<rect x="{sx(0):.1f}" y="{sy(43.0):.1f}" width="{1.5 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#4ade80" stroke="#14532d" stroke-width="1.4"/>',
        f'<rect x="{sx(1.5):.1f}" y="{sy(43.0):.1f}" width="{31.125 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
    ]
    for st in sdata["stiles_drawn"]:
        p.append(f'<rect x="{sx(st["x0"]):.1f}" y="{sy(36.75):.1f}" width="{(st["x1"] - st["x0"]) * S:.1f}" height="{29.375 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>')
    for idx, bay in enumerate(sdata["bays_drawn"], start=1):
        bx0, bx1 = bay["x0"], bay["x1"]
        ix0, ix1 = bx0 + 1.0625, bx1 - 1.0625
        iy0, iy1 = 7.375 + 1.0625, 36.75 - 1.0625
        sid_r = f"se_sight_{idx}"
        p.append(f'<rect id="{sid_r}" x="{sx(ix0):.1f}" y="{sy(iy1):.1f}" width="{(ix1 - ix0) * S:.1f}" height="{(iy1 - iy0) * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.2"/>')
        p.append(f'<line x1="{sx(bx0):.1f}" y1="{sy(36.75):.1f}" x2="{sx(ix0):.1f}" y2="{sy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx1):.1f}" y1="{sy(36.75):.1f}" x2="{sx(ix1):.1f}" y2="{sy(iy1):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx0):.1f}" y1="{sy(7.375):.1f}" x2="{sx(ix0):.1f}" y2="{sy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        p.append(f'<line x1="{sx(bx1):.1f}" y1="{sy(7.375):.1f}" x2="{sx(ix1):.1f}" y2="{sy(iy0):.1f}" stroke="#15803d" stroke-width="1.0"/>')
        cx_b = sx((bx0 + bx1) / 2.0)
        bay_lbl = tr(lang, f"Bay {idx}", f"Panel {idx}")
        p.append(f'<text data-fit-rect="{sid_r}" x="{cx_b:.1f}" y="{sy(24.5):.1f}" text-anchor="middle" font-size="10.8" font-weight="800" fill="#14532d">{esc(bay_lbl)}</text>')

    # Dashed Hallway horizontal baseboard outlet on opposite (hallway) side of South wall, WITH explicit leader
    h1_rx = sx(2.2)
    h1_ry = sy(8.2)
    p.append(f'<rect x="{h1_rx:.1f}" y="{h1_ry:.1f}" width="18" height="9" rx="1.5" fill="#fef08a" fill-opacity="0.85" stroke="#a16207" stroke-width="1.3" stroke-dasharray="3,2"/>')
    p.append(
        f'<polyline data-leader="1" points="{sx(1.9):.1f},{sy(79.2):.1f} {sx(1.9):.1f},{sy(9.0):.1f}" '
        f'fill="none" stroke="#a16207" stroke-width="1.2" stroke-dasharray="3,2"/>'
    )
    p.append(
        f'<text data-fit-rect="se_base_rect" x="{sx(18.5):.1f}" y="{sy(2.8):.1f}" text-anchor="middle" '
        f'font-size="10.8" font-weight="800" fill="#14532d">'
        + esc(tr(lang, '7-1/4" Pine Base', 'Base Pino 7-1/4"')) + '</text>'
    )
    # 5-1/2" (1x6) East casing (32.625..38.125) + 28" door (38.125..66.125) + 5-1/2" West casing (66.125..71.625)
    p.append(f'<rect x="{sx(32.625):.1f}" y="{sy(85.5):.1f}" width="{39.0 * S:.1f}" height="{5.5 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(32.625):.1f}" y="{sy(80.0):.1f}" width="{5.5 * S:.1f}" height="{80.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(66.125):.1f}" y="{sy(80.0):.1f}" width="{5.5 * S:.1f}" height="{80.0 * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>')
    p.append(f'<rect x="{sx(38.125):.1f}" y="{sy(80.0):.1f}" width="{28.0 * S:.1f}" height="{80.0 * S:.1f}" fill="#ffffff" stroke="#0f172a" stroke-width="1.6"/>')
    p.append(f'<circle cx="{sx(40.8):.1f}" cy="{sy(36.0):.1f}" r="3.8" fill="#b45309"/>')
    p.append(f'<text x="{sx(43.2):.1f}" y="{sy(35.3):.1f}" text-anchor="start" font-size="10.8" font-weight="700" fill="#92400e">' + esc(tr(lang, "Knob", "Chapa")) + '</text>')
    p.append(f'<rect x="{sx(65.4):.1f}" y="{sy(68.0):.1f}" width="4" height="12" fill="#475569"/>')
    p.append(f'<rect x="{sx(65.4):.1f}" y="{sy(16.0):.1f}" width="4" height="12" fill="#475569"/>')
    p.append(f'<text x="{sx(35.375):.1f}" y="{sy(42.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#92400e" transform="rotate(-90 {sx(35.375):.1f} {sy(42.0):.1f})">' + esc(tr(lang, '5-1/2" (1×6) PINE CASING', 'CHAMBRANA PINO 1×6 (5-1/2")')) + '</text>')
    p.append(f'<text x="{sx(52.125):.1f}" y="{sy(58.0):.1f}" text-anchor="middle" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(tr(lang, '28" × 1-3/8" DOOR', 'PUERTA 28" × 1-3/8"')) + '</text>')
    p.append(f'<text x="{sx(52.125):.1f}" y="{sy(53.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#92400e">' + esc(tr(lang, "Latch East (Left)", "Chapa Este (Izq.)")) + '</text>')
    p.append(f'<text x="{sx(52.125):.1f}" y="{sy(48.5):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">' + esc(tr(lang, "Hinges West (Right)", "Bisagras Oeste (Der.)")) + '</text>')
    p.append(f'<text x="{sx(52.125):.1f}" y="{sy(44.0):.1f}" text-anchor="middle" font-size="10.9" font-weight="700" fill="#15803d">' + esc(tr(lang, 'Outward · 1/8" Gap', 'Afuera · Holgura 1/8"')) + '</text>')

    # ONE 2-gang bath switch box (no duplicate unlabelled red box)
    p.append(f'<rect x="{sx(24.5) - 9:.1f}" y="{sy(48.0) - 8:.1f}" width="18" height="16" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.2"/>')
    p.append(pill_svg(sx(16.6), sy(62.5), tr(lang, '2-Gang Bath Switch at 48"', 'Apagador Doble a 48" SNPT'), "#eff6ff", "#2563eb", "#1e40af", 10.8))
    p.append(pill_svg(sx(16.6), sy(71.8), tr(lang, 'At Least 6-7/16" Jamb to Box', 'Mínimo 6-7/16" Jamba a Caja'), "#fef2f2", "#dc2626", "#b91c1c", 10.8))
    p.append(pill_svg(sx(16.6), sy(81.2), tr(lang, 'Hall Outlet in Base (OPEN: ____")', 'Contacto Pasillo (ABIERTO: ____")'), "#fefce8", "#ca8a04", "#854d0e", 10.7))

    p.append(f'<line x1="{sx(-2.0):.1f}" y1="{sy(0):.1f}" x2="{sx(74.0):.1f}" y2="{sy(0):.1f}" stroke="#0f172a" stroke-width="2.4"/>')
    p.append(f'<line x1="20" y1="{sy(43.0):.1f}" x2="20" y2="{sy(0):.1f}" stroke="#1e3a2f" stroke-width="1.3" marker-start="url(#se_arr)" marker-end="url(#se_arr)"/>')
    p.append(f'<text x="36" y="{sy(21.5):.1f}" text-anchor="middle" font-size="11.0" font-weight="800" fill="#166534" transform="rotate(-90 36 {sy(21.5):.1f})">' + esc(tr(lang, '43" AFF', '43" SNPT')) + '</text>')

    y_dim = sy(0) + 18.0
    p.append(f'<line x1="{sx(0):.1f}" y1="{y_dim:.1f}" x2="{sx(32.625):.1f}" y2="{y_dim:.1f}" stroke="#1e3a2f" stroke-width="1.4" marker-start="url(#se_arr)" marker-end="url(#se_arr)"/>')
    p.append(pill_svg(sx(16.31), y_dim, tr(lang, '~32-5/8" (~31-7/8" Wood · OPEN)', '~32-5/8" (~31-7/8" Madera · ABIERTO)'), "#fffbeb", "#d97706", "#92400e", 10.8))
    p.append(f'<text x="{sx(2.0):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">3/4"–3-1/4"</text>')
    p.append(f'<text x="{sx(16.6875):.1f}" y="{y_dim + 39:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">15-7/16"–17-15/16"</text>')
    p.append(f'<text x="{sx(31.375):.1f}" y="{y_dim + 23:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">30-1/8"–32-5/8"</text>')
    p.append(scale_bar_svg(sx(50.0), y_dim + 26.0, S, 24, lang, '~9/16" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 4 (BW-06 LEFT): SIDE-BY-SIDE SOUTH ENTRY PIER ALTERNATES
# ==============================================================================
def svg_south_pier_alternates(data: Dict[str, Any], lang: str, W: int = 510, H: int = 530) -> str:
    S = 4.1
    oy = 78.0
    top_aff = 56.0

    def py(aff: float) -> float:
        return oy + (top_aff - aff) * S

    def draw_pier(ox: float, rough_in: float, bays: int, heading: str, sub: str, badge_col: str) -> str:
        out: List[str] = []
        pw = rough_in * S
        wood_in = rough_in - 0.75
        bsw_x = rough_in - 7.5
        out.append(f'<text x="{ox + pw / 2:.1f}" y="58" text-anchor="middle" font-size="10.9" font-weight="800" fill="{badge_col}">{esc(heading)}</text>')
        out.append(f'<text x="{ox + pw / 2:.1f}" y="73" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">{esc(sub)}</text>')
        out.append(f'<rect x="{ox:.1f}" y="{py(top_aff):.1f}" width="{pw:.1f}" height="{top_aff * S:.1f}" fill="#f8fafc" stroke="#334155" stroke-width="1.3"/>')
        out.append(f'<rect x="{ox + pw:.1f}" y="{py(top_aff):.1f}" width="{3.2 * S:.1f}" height="{top_aff * S:.1f}" fill="#fde68a" stroke="#92400e" stroke-width="1.1"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(42.25):.1f}" width="{0.75 * S:.1f}" height="{42.25 * S:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.0"/>')
        wx0 = ox + 0.75 * S
        ww = wood_in * S
        out.append(f'<rect x="{wx0:.1f}" y="{py(7.375):.1f}" width="{ww:.1f}" height="{7.25 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.4"/>')
        out.append(f'<rect x="{wx0:.1f}" y="{py(36.75):.1f}" width="{ww:.1f}" height="{29.375 * S:.1f}" fill="#ffffff" stroke="#166534" stroke-width="1.1"/>')
        out.append(f'<rect x="{wx0:.1f}" y="{py(42.25):.1f}" width="{ww:.1f}" height="{5.5 * S:.1f}" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>')
        out.append(f'<rect x="{ox:.1f}" y="{py(43.0):.1f}" width="{1.5 * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#4ade80" stroke="#14532d" stroke-width="1.2"/>')
        out.append(f'<rect x="{ox + 1.5 * S:.1f}" y="{py(43.0):.1f}" width="{(rough_in - 1.5) * S:.1f}" height="{0.75 * S + 0.8:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>')
        stile_w = 2.5
        bay_w = (wood_in - (bays + 1) * stile_w) / bays
        for i in range(bays + 1):
            sx0 = wx0 + i * (stile_w + bay_w) * S
            out.append(f'<rect x="{sx0:.1f}" y="{py(36.75):.1f}" width="{stile_w * S:.1f}" height="{29.375 * S:.1f}" fill="#bbf7d0" stroke="#15803d" stroke-width="1.2"/>')
            if i < bays:
                bx0 = sx0 + (stile_w + 1.0625) * S
                bw = max(6.0, (bay_w - 2.125) * S)
                out.append(f'<rect x="{bx0:.1f}" y="{py(35.6875):.1f}" width="{bw:.1f}" height="{27.25 * S:.1f}" fill="#f8fafc" stroke="#15803d" stroke-width="1.1"/>')
        out.append(f'<rect x="{ox + bsw_x * S - 8:.1f}" y="{py(48.0) - 7:.1f}" width="16" height="14" rx="2" fill="#1d4ed8"/>')
        out.append(f'<line x1="{ox - 4:.1f}" y1="{py(0):.1f}" x2="{ox + pw + 16:.1f}" y2="{py(0):.1f}" stroke="#0f172a" stroke-width="2.0"/>')
        return "".join(out)

    p: List[str] = [
        f'<svg id="svg-south-alts" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sa"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, "4. SOUTH PIER ALTERNATES (OPEN PENDING CLEAR-SPAN TAPE)", "4. ALTERNATIVAS DE MOCHETA SUR (ABIERTO A MEDICIÓN)")) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Clear Wood = 3/4" East Corner Stile Face to 5-1/2" Door Casing = ____ in.', 'Madera Libre = Cara 3/4" Montante Este a Chambrana 5-1/2" = ____ pulg.')) + '</text>',
        draw_pier(16.0, 32.625, 2,
                  tr(lang, '28"+ Clear: 2-Bay', '28"+ Libre: 2 Paneles'),
                  tr(lang, '~31-7/8" clear (2 @ 12-3/16")', '~31-7/8" libre (2 de 12-3/16")'), "#15803d"),
        draw_pier(192.0, 27.125, 1,
                  tr(lang, 'Option 1-Bay (< 28")', 'Opción 1 Panel (< 28")'),
                  tr(lang, '~26-3/8" clear (21-3/8" · Rec.)', '~26-3/8" libre (21-3/8" · Rec.)'), "#b45309"),
        draw_pier(346.0, 27.125, 2,
                  tr(lang, 'Option 2-Narrow (< 28")', 'Opción 2 Angostos (< 28")'),
                  tr(lang, '~26-3/8" clear (2 @ 9-7/16")', '~26-3/8" libre (2 de 9-7/16")'), "#0369a1"),
    ]
    y_box = 322.0
    p.append(f'<rect x="16" y="{y_box:.1f}" width="{W - 32}" height="148" rx="5" fill="#fffbeb" stroke="#d97706" stroke-width="1.3"/>')
    lines = [
        (True, "#92400e", tr(lang, "CLOSED SOUTH DECISION RULE (ONE DATUM = CLEAR WOOD SPAN):", "REGLA DE DECISIÓN SUR (UN SOLO DATO = MADERA LIBRE):")),
        (False, "#0f172a", tr(lang, "1. Set 3/4\" East corner stile & 5-1/2\" door casing; tape clear wood = ____ in.", "1. Fijar montante Este (3/4\") y chambrana (5-1/2\"); medir claro = ____ pulg.")),
        (False, "#15803d", tr(lang, "• 28\" or wider clear wood: build 2-Bay Layout, bay = (clear − 7-1/2\") ÷ 2", "• 28\" o más libres: armar 2 Paneles, cada vano = (claro − 7-1/2\") ÷ 2")),
        (False, "#15803d", tr(lang, "  (at ~31-7/8\" clear / ~32-5/8\" bare: 12-3/16\" bays, 10-1/16\" × 25\" sight).", "  (en ~31-7/8\" libres / ~32-5/8\" esquina: vanos 12-3/16\", libre 10-1/16\"×25\").")),
        (False, "#b45309", tr(lang, "• Under 28\" clear wood (OPEN owner choice): Option 1-Bay (Recommended:", "• Menos de 28\" libres (decisión ABIERTA): Opción 1 Panel (Recomendada:")),
        (False, "#b45309", tr(lang, "  clear − 5\", saves 1 stile) or Option 2-Narrow ((clear − 7-1/2\") ÷ 2).", "  claro − 5\", ahorra 1 montante) u Opción 2 Angostos ((claro − 7-1/2\") ÷ 2).")),
    ]
    for idx, (bold, col, txt) in enumerate(lines):
        p.append(f'<text x="25" y="{y_box + 20 + idx * 21.0:.1f}" font-size="10.8" font-weight="{"800" if bold else "700"}" fill="{col}">{esc(txt)}</text>')
    p.append(scale_bar_svg(206.0, H - 22.0, S, 24, lang, '~1/2" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 5 (BW-06 RIGHT): INSIDE SE CORNER IN PLAN VIEW (3/4" SOLID PINE)
# ==============================================================================
def svg_se_corner_plan(data: Dict[str, Any], lang: str, W: int = 445, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-se-corner" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sc"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '5. INSIDE SOUTHEAST CORNER IN PLAN VIEW (3/4" PINE)', '5. ESQUINA INTERIOR SURESTE EN PLANTA (PINO 3/4")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Schematic Plan · Board Thickness = 3/4" Solid Primed Pine', 'Planta Esquemática · Espesor de Tabla = 3/4" Pino Sólido')) + '</text>',
        # Box 1: Wrong unadjusted
        '<rect x="16" y="48" width="413" height="142" rx="5" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.2"/>',
        f'<text x="28" y="67" font-size="11.1" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '✗ WRONG: Two Unadjusted 2-1/2" (1×3) Corner Stiles', '✗ INCORRECTO: Dos Montantes 1×3 (2-1/2") Sin Ajuste')) + '</text>',
        '<g transform="translate(22,0)"><rect x="330" y="76" width="22" height="94" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="150" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="85" width="19.5" height="65" fill="#fecaca" stroke="#b91c1c" stroke-width="1.4"/>',
        '<rect x="245.5" y="130.5" width="65" height="19.5" fill="#fca5a5" stroke="#991b1b" stroke-width="1.4"/></g>',
        f'<text x="28" y="92" font-size="10.9" font-weight="700" fill="#7f1d1d">' + esc(tr(lang, 'South stile covers 3/4" of East stile:', 'Montante Sur tapa 3/4" del Este:')) + '</text>',
        f'<text x="28" y="112" font-size="11.0" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '• East visible shrinks to 1-3/4"', '• Cara Este baja a 1-3/4"')) + '</text>',
        f'<text x="28" y="131" font-size="11.0" font-weight="800" fill="#7f1d1d">' + esc(tr(lang, '• South visible stays 2-1/2"', '• Cara Sur queda en 2-1/2"')) + '</text>',
        f'<text x="28" y="152" font-size="10.9" font-weight="700" fill="#475569">' + esc(tr(lang, '(3/4" visual mismatch at corner)', '(Desfase visual de 3/4" en esquina)')) + '</text>',
        # Box 2: Option A (Recommended & Drawn)
        '<rect x="16" y="200" width="413" height="156" rx="5" fill="#ecfdf5" stroke="#86efac" stroke-width="1.4"/>',
        f'<text x="28" y="219" font-size="11.1" font-weight="800" fill="#14532d">' + esc(tr(lang, '✓ OPTION A (RECOMMENDED — 2-1/2" BOTH FACES)', '✓ OPCIÓN A (RECOMENDADA — 2-1/2" AMBOS MUROS)')) + '</text>',
        '<g transform="translate(22,0)"><rect x="330" y="232" width="22" height="106" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="318" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="233.5" width="19.5" height="84.5" fill="#86efac" stroke="#15803d" stroke-width="1.5"/>',
        '<rect x="245.5" y="298.5" width="65" height="19.5" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/></g>',
        f'<text x="28" y="244" font-size="11.0" font-weight="800" fill="#166534">' + esc(tr(lang, 'Rip East stile = 2-1/2" + 3/4" = 3-1/4":', 'Cortar montante Este = 3-1/4":')) + '</text>',
        f'<text x="28" y="265" font-size="10.9" font-weight="800" fill="#0f172a">' + esc(tr(lang, '• East stile: 43-7/8"–47-1/8" (2-1/2" visible)', '• Este: 43-7/8"–47-1/8" (2-1/2" visible)')) + '</text>',
        f'<text x="28" y="286" font-size="10.9" font-weight="700" fill="#15803d">' + esc(tr(lang, '• South stile: 3/4"–3-1/4" (butts East face)', '• Sur: 3/4"–3-1/4" (topa cara Este)')) + '</text>',
        f'<text x="28" y="307" font-size="10.9" font-weight="700" fill="#15803d">' + esc(tr(lang, '• Cut from the Stick 2 base offcut', '• Sale del sobrante 63-1/2" del Tramo 2')) + '</text>',
        f'<text x="28" y="334" font-size="11.0" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Both corner faces read 2-1/2"', 'Ambas caras visibles miden 2-1/2"')) + '</text>',
        # Box 3: Option B
        '<rect x="16" y="366" width="413" height="150" rx="5" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="1.3"/>',
        f'<text x="28" y="385" font-size="11.1" font-weight="800" fill="#0369a1">' + esc(tr(lang, '✓ OPTION B (MATCHED 1-3/4" PAIR FROM 1×3 STOCK)', '✓ OPCIÓN B (PAR IGUAL DE 1-3/4" CON TABLA 1×3)')) + '</text>',
        '<g transform="translate(22,0)"><rect x="330" y="396" width="22" height="96" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="236" y="472" width="116" height="20" fill="#cbd5e1" stroke="#475569"/>',
        '<rect x="310.5" y="407" width="19.5" height="65" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>',
        '<rect x="265.0" y="452.5" width="45.5" height="19.5" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/></g>',
        f'<text x="28" y="410" font-size="10.9" font-weight="800" fill="#075985">' + esc(tr(lang, 'Keep East = 2-1/2"; rip South = 1-3/4":', 'Este = 2-1/2"; rebajar Sur = 1-3/4":')) + '</text>',
        f'<text x="28" y="432" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(tr(lang, '• South stile = 2-1/2" − 3/4" = 1-3/4"', '• Montante Sur = 2-1/2" − 3/4" = 1-3/4"')) + '</text>',
        f'<text x="28" y="453" font-size="11.0" font-weight="800" fill="#0369a1">' + esc(tr(lang, '• Both visible faces = 1-3/4"', '• Ambas caras visibles = 1-3/4"')) + '</text>',
        f'<text x="28" y="476" font-size="10.9" font-weight="700" fill="#334155">' + esc(tr(lang, 'Scribe South stile back-bevel to corner;', 'Ajustar montante Sur con bisel posterior')) + '</text>',
        f'<text x="28" y="495" font-size="10.9" font-weight="700" fill="#334155">' + esc(tr(lang, 'adds 3/4" to East and South bay spans.', 'a esquina; suma 3/4" al claro Este y Sur.')) + '</text>',
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# FIGURE 6 (BW-07 LEFT): FLOOR-TO-CAP WALL SECTION (0" TO 43" AFF · 7-1/4" PINE)
# ==============================================================================
def svg_wall_section_43(data: Dict[str, Any], lang: str, W: int = 470, H: int = 530) -> str:
    S = 9.0
    oy = 48.0
    top_aff = 45.0

    def sy(aff: float) -> float:
        return oy + (top_aff - aff) * S

    x_stud = 44.0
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
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '6. FLOOR-TO-CAP SECTION (0" TO 43" AFF · 7-1/4" PINE)', '6. CORTE DE PISO A TAPA (0" A 43" SNPT · PINO 9-1/2")')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.9" font-weight="700" fill="#15803d">'
        + esc(tr(lang, 'Stack: 1/8" + 7-1/4" + 29-3/8" + 5-1/2" + 3/4" = 43" AFF', 'Suma: 1/8" + 7-1/4" + 29-3/8" + 5-1/2" + 3/4" = 43" SNPT')) + '</text>',
        # Closed drywall over 2x4 stud (or #9x3"-screwed 1-5/8" East furring)
        f'<rect x="{x_stud:.1f}" y="{sy(45.0):.1f}" width="{w_stud:.1f}" height="{45.0 * S:.1f}" fill="url(#ws_stud)" stroke="#b45309" stroke-width="1.3"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(45.0):.1f}" width="{w_dw:.1f}" height="{45.0 * S:.1f}" fill="#e2e8f0" stroke="#334155" stroke-width="1.2"/>',
        f'<rect x="{x_wd:.1f}" y="{sy(43.0):.1f}" width="{w_cap:.1f}" height="{0.75 * S:.1f}" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>',
        f'<rect x="{x_wd:.1f}" y="{sy(42.25):.1f}" width="{w_wd:.1f}" height="{5.5 * S:.1f}" fill="#bbf7d0" stroke="#166534" stroke-width="1.3"/>',
        f'<polygon points="{x_wd + w_wd:.1f},{sy(42.25):.1f} {x_wd + w_cap - 1.0:.1f},{sy(42.25):.1f} {x_wd + w_wd:.1f},{sy(41.1875):.1f}" fill="#fde68a" stroke="#b45309" stroke-width="1.1"/>',
        f'<rect x="{x_wd:.1f}" y="{sy(36.75):.1f}" width="{w_wd:.1f}" height="{29.375 * S:.1f}" fill="#ecfdf5" stroke="#15803d" stroke-width="1.3"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(36.75):.1f}" width="{w_wd:.1f}" height="{1.0625 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.0"/>',
        f'<rect x="{x_dw:.1f}" y="{sy(10.6875):.1f}" width="{w_wd:.1f}" height="{1.0625 * S:.1f}" fill="#fef3c7" stroke="#b45309" stroke-width="1.0"/>',
        f'<rect x="{x_wd:.1f}" y="{sy(7.375):.1f}" width="{w_wd:.1f}" height="{7.25 * S:.1f}" fill="#bbf7d0" stroke="#166534" stroke-width="1.5"/>',
        # Fastener lines: 2" vertical nail cap-to-rail, 2-1/2" rail & base nails into stud/furring, angled 2-1/2" stile toe-nails into rail & base
        f'<line x1="{x_wd + 3.4:.1f}" y1="{sy(43.0):.1f}" x2="{x_wd + 3.4:.1f}" y2="{sy(41.0):.1f}" stroke="#1e3a8a" stroke-width="1.7"/>',
        f'<line x1="{x_wd + w_wd + 1:.1f}" y1="{sy(39.5):.1f}" x2="{x_stud + 11:.1f}" y2="{sy(39.5):.1f}" stroke="#1e3a8a" stroke-width="1.8"/>',
        f'<line x1="{x_wd + w_wd + 1:.1f}" y1="{sy(5.5):.1f}" x2="{x_stud + 11:.1f}" y2="{sy(5.5):.1f}" stroke="#1e3a8a" stroke-width="1.8"/>',
        f'<line x1="{x_wd + w_wd:.1f}" y1="{sy(35.3):.1f}" x2="{x_wd + 1.5:.1f}" y2="{sy(37.9):.1f}" stroke="#1d4ed8" stroke-width="1.6"/>',
        f'<line x1="{x_wd + w_wd:.1f}" y1="{sy(11.1):.1f}" x2="{x_wd + 1.5:.1f}" y2="{sy(8.5):.1f}" stroke="#1d4ed8" stroke-width="1.6"/>',
        f'<rect x="{x_wd - 1:.1f}" y="{sy(0.125) - 1.5:.1f}" width="{w_wd + 4:.1f}" height="3.2" fill="#f59e0b" stroke="#92400e" stroke-width="0.9"/>',
        f'<rect x="18" y="{sy(0):.1f}" width="116" height="12" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/>',
    ]
    cx_txt = 128.0
    rows = [
        (sy(42.6), 74.0, "#14532d",
         tr(lang, '42-1/4"–43": 3/4" × 1-1/2" Pine Cap', '42-1/4"–43": Nariz Pino 3/4" × 1-1/2"'),
         tr(lang, '2" stainless nails at 12" O.C. into rail edge', 'Clavos inox 2" cada 12" al canto del riel')),
        (sy(39.5), 138.0, "#166534",
         tr(lang, '36-3/4"–42-1/4": 5-1/2" (1×6) Pine Rail', '36-3/4"–42-1/4": Riel Pino 1×6 (5-1/2")'),
         tr(lang, '2-1/2" 15- or 16-gauge SS nails + pine cove', 'Clavos inox 2-1/2" cal. 15 o 16 + moldura')),
        (sy(23.5), 208.0, "#0f172a",
         tr(lang, '7-3/8"–36-3/4": 29-3/8" 1×3 Pine Stiles', '7-3/8"–36-3/4": Montantes 1×3 (29-3/8")'),
         tr(lang, 'Nail 2-1/2" 15-ga SS into studs; no glue (27-1/4" sight)', 'Clavar 2-1/2" en ángulo a riel y base (27-1/4" libre)')),
        (sy(15.0), 278.0, "#334155",
         tr(lang, 'Wall: 1/2" Drywall on 2×4 Studs / Furring', 'Muro: Tablaroca 1/2" en Postes / Tiras'),
         tr(lang, 'East 1-5/8" furring uses #9 × 3" screws', 'Tiras Este 1-5/8" con tornillos #9 × 3"')),
        (sy(5.0), 352.0, "#14532d",
         tr(lang, '1/8"–7-3/8": Full 7-1/4" Pine Baseboard', '1/8"–7-3/8": Rodapié Real Pino 7-1/4"'),
         tr(lang, '2-1/2" SS nails (1-1/4" bite) · seal ends 2×', 'Clavos inox 2-1/2" (agarre 1-1/4") · sellar 2×')),
        (sy(0.1), 426.0, "#92400e",
         tr(lang, '0"–1/8": Shim + Warm Gray Silicone Last', '0"–1/8": Calza + Silicona Warm Gray Final'),
         tr(lang, 'Fill, sand, caulk & 2 coats enamel first', 'Resanar, lijar, acrílico y 2 esmaltes antes')),
    ]
    for y_src, y_lbl, col, line1, line2 in rows:
        p.append(f'<polyline points="{x_wd + w_cap + 3:.1f},{y_src:.1f} {cx_txt - 11:.1f},{y_lbl:.1f} {cx_txt - 3:.1f},{y_lbl:.1f}" fill="none" stroke="{col}" stroke-width="1.1"/>')
        p.append(f'<text x="{cx_txt:.1f}" y="{y_lbl + 3:.1f}" font-size="10.9" font-weight="800" fill="{col}">{esc(line1)}</text>')
        p.append(f'<text x="{cx_txt:.1f}" y="{y_lbl + 19:.1f}" font-size="10.8" font-weight="700" fill="#475569">{esc(line2)}</text>')

    p.append(scale_bar_svg(128.0, H - 25.0, S, 12, lang, '~1-1/8" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 7 (BW-07 RIGHT): ENLARGED TYPICAL BAY & PINE BEAD SIGHT-OPENING DETAIL
# ==============================================================================
def svg_typical_bay_detail(data: Dict[str, Any], lang: str, W: int = 470, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-bay-detail" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("bd"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, "7. TYPICAL BAY & PINE BEAD SIGHT-OPENING MATH", "7. DETALLE DE PANEL Y CÁLCULO DE PAÑO LIBRE")) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Schematic Corner · Sight Opening = Outer Bay − (2 × 1-1/16" = 2-1/8")', 'Esquema · Paño Libre = Vano Exterior − (2 × 1-1/16" = 2-1/8")')) + '</text>',
        '<rect x="24" y="48" width="422" height="196" rx="5" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<rect x="38" y="60" width="198" height="36" fill="#d1fae5" stroke="#166534" stroke-width="1.5"/>',
        '<rect x="38" y="96" width="54" height="136" fill="#bbf7d0" stroke="#15803d" stroke-width="1.5"/>',
        '<polygon points="92,96 234,96 234,121 117,121" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>',
        '<polygon points="92,96 117,121 117,232 92,232" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>',
        '<line x1="92" y1="96" x2="117" y2="121" stroke="#dc2626" stroke-width="2.0"/>',
        '<circle cx="150" cy="109" r="2.8" fill="#1e3a8a"/><circle cx="208" cy="109" r="2.8" fill="#1e3a8a"/>',
        '<circle cx="105" cy="154" r="2.8" fill="#1e3a8a"/><circle cx="105" cy="206" r="2.8" fill="#1e3a8a"/>',
        f'<text x="137" y="82" text-anchor="middle" font-size="11.0" font-weight="800" fill="#14532d">' + esc(tr(lang, '1×6 Pine Rail (5-1/2")', 'Riel Pino 1×6 (5-1/2")')) + '</text>',
        f'<text x="65" y="168" text-anchor="middle" font-size="10.9" font-weight="800" fill="#14532d" transform="rotate(-90 65 168)">' + esc(tr(lang, '1×3 Pine Stile (2-1/2")', 'Montante Pino (2-1/2")')) + '</text>',
        f'<text x="244" y="78" font-size="10.9" font-weight="800" fill="#b91c1c">' + esc(tr(lang, "45° Mitre Joint (Brad-Nailed)", "Junta a 45° (Con Clavillos)")) + '</text>',
        f'<text x="244" y="98" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, "Long-point = Outer Clear Bay", "Punta larga = Vano entre tablas")) + '</text>',
        f'<text x="244" y="120" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, "Solid Pine Panel Bead", "Junquillo de Pino Sólido")) + '</text>',
        f'<text x="244" y="139" font-size="10.8" font-weight="700" fill="#92400e">' + esc(tr(lang, '1-1/16" Face × 3/4" Projection', 'Cara 1-1/16" × Proyección 3/4"')) + '</text>',
        f'<text x="244" y="162" font-size="10.8" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, '1-1/2" 18-Gauge SS Brads', 'Clavillos Inox 1-1/2" Cal. 18')) + '</text>',
        f'<text x="244" y="181" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, "Angle into solid pine frame", "En ángulo al marco de pino")) + '</text>',
        f'<text x="178" y="196" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(tr(lang, "INNER SIGHT", "PAÑO LIBRE")) + '</text>',
        f'<text x="178" y="214" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">' + esc(tr(lang, '27-1/4" Exact Height', '27-1/4" Alto Exacto')) + '</text>',
        '<rect x="24" y="254" width="422" height="262" rx="5" fill="#ffffff" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="235" y="273" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, "ASSUMED SIGHT OPENINGS (RECOMPUTE FROM TAPES)", "PAÑOS LIBRES ASUMIDOS (AJUSTAR A MEDIDAS EN OBRA)")) + '</text>',
        '<rect x="34" y="281" width="402" height="23" fill="#e8f0ec" stroke="#cbd5e1" stroke-width="1.0"/>',
        f'<text x="42" y="297" font-size="10.9" font-weight="800" fill="#0f172a">' + esc(tr(lang, "Bay Location", "Ubicación del Panel")) + '</text>',
        f'<text x="234" y="297" font-size="10.9" font-weight="800" fill="#0f172a">' + esc(tr(lang, "Outer (Long)", "Vano (Larga)")) + '</text>',
        f'<text x="336" y="297" font-size="10.9" font-weight="800" fill="#92400e">' + esc(tr(lang, "Inner Sight", "Paño Libre")) + '</text>',
    ]
    trows = [
        (tr(lang, "All Bays Vertical Height", "Altura Vertical (Todos)"), '29-3/8"', '27-1/4"'),
        (tr(lang, "West Side Bays 1 & 3", "Oeste Laterales (Paneles 1 y 3)"), '11-3/4"', '9-5/8" × 27-1/4"'),
        (tr(lang, "West Center Bay 2", "Oeste Central (Panel 2)"), '11-7/8"', '9-3/4" × 27-1/4"'),
        (tr(lang, "East Side Bays 1 & 3", "Este Laterales (Paneles 1 y 3)"), '12-1/16"', '9-15/16" × 27-1/4"'),
        (tr(lang, "East Center Bay 2 (Toilet)", "Este Central (Panel 2 Inodoro)"), '12-1/8"', '10" × 27-1/4"'),
        (tr(lang, "South 2-Bay (28\"+ clear)", "Sur 2 Paneles (28\"+ libre)"), '12-3/16"', '10-1/16" × 27-1/4"'),
        (tr(lang, "South Option 1-Bay (< 28\")", "Sur Opción 1 Panel (< 28\")"), '21-3/8"', '19-1/4" × 27-1/4"'),
        (tr(lang, "South Option 2-Narrow (< 28\")", "Sur Opción 2 Angostos (< 28\")"), '9-7/16"', '7-5/16" × 27-1/4"'),
    ]
    for idx, (c1, c2, c3) in enumerate(trows):
        ry = 304 + idx * 25.5
        bg = "#f8fafc" if idx % 2 == 1 else "#ffffff"
        p.append(f'<rect x="34" y="{ry:.1f}" width="402" height="25.5" fill="{bg}" stroke="#e2e8f0" stroke-width="0.9"/>')
        p.append(f'<text x="42" y="{ry + 17:.1f}" font-size="10.8" font-weight="700" fill="#0f172a">{esc(c1)}</text>')
        p.append(f'<text x="234" y="{ry + 17:.1f}" font-size="10.8" font-weight="700" fill="#334155">{esc(c2)}</text>')
        p.append(f'<text x="336" y="{ry + 17:.1f}" font-size="10.8" font-weight="800" fill="#92400e">{esc(c3)}</text>')
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 8 (BW-08 LEFT): FOUR CAP-END TERMINATION DETAILS
# ==============================================================================
def svg_four_cap_terminations(data: Dict[str, Any], lang: str, W: int = 540, H: int = 530) -> str:
    p: List[str] = [
        f'<svg id="svg-cap-terms" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("ct"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="12.0" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '8. FOUR CAP-END TERMINATION DETAILS (43" AFF · 3/4" PINE)', '8. CUATRO DETALLES DE REMATE DE TAPA SUPERIOR (43" SNPT)')) + '</text>',
        f'<text x="{W / 2:.1f}" y="35" text-anchor="middle" font-size="10.9" font-weight="700" fill="#475569">'
        + esc(tr(lang, "Schematic Details · Brush 2 Coats Shellac or Oil Sealer on Every Cut End", "Detalles Esquemáticos · Sellar Todo Canto Cortado con 2 Manos de Goma Laca")) + '</text>',
        # (a) Butt into 1x6 (5-1/2") solid pine door casing
        '<rect x="16" y="48" width="246" height="226" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="139" y="67" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(a) Butt Into 5-1/2" Door Casing', '(a) Tope Contra Chambrana 5-1/2"')) + '</text>',
        '<rect x="34" y="82" width="54" height="142" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>',
        '<rect x="88" y="114" width="144" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<polygon points="88,114 102,114 88,130" fill="#4ade80" stroke="#14532d" stroke-width="1.1"/>',
        '<rect x="88" y="130" width="144" height="58" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="88" y="188" width="38" height="36" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>',
        f'<text x="61" y="156" text-anchor="middle" font-size="10.9" font-weight="800" fill="#92400e" transform="rotate(-90 61 156)">' + esc(tr(lang, '1×6 PINE (5-1/2")', 'PINO 1×6 (5-1/2")')) + '</text>',
        f'<text x="162" y="106" text-anchor="middle" font-size="10.9" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Return 3/4" Nose & Cove', 'Retornar Vuelo de 3/4"')) + '</text>',
        f'<text x="162" y="162" text-anchor="middle" font-size="10.9" font-weight="700" fill="#166534">' + esc(tr(lang, "Square Butt Rail & Base", "Tope Recto Riel y Base")) + '</text>',
        f'<text x="139" y="246" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, '3/16" jamb reveal · 45° return on cove', 'Retiro 3/16" · retorno 45° en moldura')) + '</text>',
        f'<text x="139" y="263" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, "Acrylic caulk at wood-to-wood seam", "Acrílico pintable en unión de madera")) + '</text>',
        # (b) Flush junction w/ 43" wood window stool
        '<rect x="278" y="48" width="246" height="226" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="401" y="67" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(b) Flush 43" Window Stool', '(b) Enrase con Repisa de 43"')) + '</text>',
        '<rect x="292" y="114" width="110" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<rect x="406" y="114" width="102" height="16" fill="#d97706" stroke="#78350f" stroke-width="1.5"/>',
        '<rect x="414" y="80" width="52" height="34" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>',
        '<rect x="292" y="130" width="110" height="58" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="406" y="130" width="102" height="92" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.3"/>',
        '<line x1="290" y1="114" x2="512" y2="114" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="5,3"/>',
        f'<text x="348" y="106" text-anchor="middle" font-size="10.9" font-weight="800" fill="#b91c1c">' + esc(tr(lang, '43" TOP PLANE', 'NIVEL 43" SNPT')) + '</text>',
        f'<text x="457" y="165" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0369a1">' + esc(tr(lang, '35" Tile Bullnose', 'Bullnose a 35"')) + '</text>',
        f'<text x="457" y="182" text-anchor="middle" font-size="10.8" font-weight="700" fill="#0284c7">' + esc(tr(lang, '1/8" Frost Silicone', '1/8" Silicona Frost')) + '</text>',
        f'<text x="401" y="246" text-anchor="middle" font-size="10.8" font-weight="800" fill="#92400e">' + esc(tr(lang, "Pre-Seal All 6 Stool & Casing Sides", "Pre-Sellar las 6 Caras de Repisa/Marco")) + '</text>',
        f'<text x="401" y="263" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, 'Tile stops at outer edge of 5-1/2" casing', 'Azulejo termina al exterior del marco')) + '</text>',
        # (c) Stop against 35" wet-wall 2"x6" bullnose
        '<rect x="16" y="288" width="246" height="228" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="139" y="307" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, '(c) 35" Shower Bullnose Stop', '(c) Tope en Bullnose Ducha 35"')) + '</text>',
        '<rect x="32" y="324" width="90" height="140" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>',
        '<rect x="122" y="346" width="12" height="118" fill="#38bdf8" stroke="#0369a1" stroke-width="1.2"/>',
        '<rect x="134" y="346" width="110" height="16" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<rect x="134" y="362" width="110" height="54" fill="#d1fae5" stroke="#166534" stroke-width="1.3"/>',
        '<rect x="134" y="416" width="42" height="48" fill="#bbf7d0" stroke="#15803d" stroke-width="1.3"/>',
        f'<text x="77" y="388" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0369a1">' + esc(tr(lang, "3×6 Wall Tile", "Azulejo 3×6")) + '</text>',
        f'<text x="77" y="405" text-anchor="middle" font-size="10.9" font-weight="700" fill="#0369a1">' + esc(tr(lang, '2"×6" Bullnose', 'Bullnose 2"×6"')) + '</text>',
        f'<text x="190" y="338" text-anchor="middle" font-size="10.9" font-weight="800" fill="#0284c7">' + esc(tr(lang, '1/8" Silicone Joint', 'Junta 1/8" Silicona')) + '</text>',
        f'<text x="139" y="486" text-anchor="middle" font-size="10.9" font-weight="800" fill="#1e3a8a">' + esc(tr(lang, "Frost Silicone Applied Last", "Silicona Frost Aplicada al Final")) + '</text>',
        f'<text x="139" y="503" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, 'Hold pine 1/8" back from bullnose', 'Dejar holgura de 1/8" al bullnose')) + '</text>',
        # (d) 45-deg mitred self-return
        '<rect x="278" y="288" width="246" height="228" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2"/>',
        f'<text x="401" y="307" text-anchor="middle" font-size="11.1" font-weight="800" fill="#1e3a2f">' + esc(tr(lang, "(d) 45° Mitred Self-Return", "(d) Retorno Propio a 45°")) + '</text>',
        '<rect x="304" y="332" width="194" height="20" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>',
        '<polygon points="304,352 442,352 414,380 304,380" fill="#86efac" stroke="#14532d" stroke-width="1.4"/>',
        '<polygon points="442,352 442,380 414,380" fill="#4ade80" stroke="#14532d" stroke-width="1.4"/>',
        '<line x1="442" y1="352" x2="414" y2="380" stroke="#dc2626" stroke-width="2.0"/>',
        f'<text x="401" y="346" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(tr(lang, "Top-Down Plan View of Return", "Vista en Planta del Retorno")) + '</text>',
        f'<text x="364" y="370" text-anchor="middle" font-size="10.9" font-weight="800" fill="#14532d">' + esc(tr(lang, 'Cap Nose (1-1/2")', 'Nariz (1-1/2")')) + '</text>',
        f'<text x="462" y="398" text-anchor="middle" font-size="10.9" font-weight="800" fill="#b91c1c">' + esc(tr(lang, "45° Wedge", "Cuña 45°")) + '</text>',
        f'<text x="401" y="432" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0f172a">' + esc(tr(lang, "18-gauge stainless brad return", "Retorno con clavillo inox calibre 18")) + '</text>',
        f'<text x="401" y="452" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, "East cap & cove at 35\" tile stop;", "Nariz y moldura Este en azulejo 35\";")) + '</text>',
        f'<text x="401" y="470" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">' + esc(tr(lang, "South & West cove at door casing", "moldura Sur y Oeste en chambrana")) + '</text>',
        f'<text x="401" y="498" text-anchor="middle" font-size="10.8" font-weight="800" fill="#166534">' + esc(tr(lang, "Covers end grain cleanly to wall", "Cierra la veta transversal al muro")) + '</text>',
        '</svg>',
    ]
    return "".join(p)


# ==============================================================================
# FIGURE 9 (BW-08 RIGHT): PINE-TO-TILE 1/8" SILICONE JOINT SECTION
# ==============================================================================
def svg_wood_to_tile_joint(data: Dict[str, Any], lang: str, W: int = 410, H: int = 530) -> str:
    """Item 3 — 8A West under-sill merge and 8B East furring merge (Options A/B). Plan view, true proportion."""
    s = 15.0  # px per inch, same both axes
    TILE, BULL, DW, PINE, FUR, SIL = "#bae6fd", "#7dd3fc", "#e2e8f0", "#bbf7d0", "#fde68a", "#f1f5f9"

    def rect(ox, oy, x0, y0, x1, y1, fill, stroke="#334155", sw=1.1, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        return (f'<rect x="{ox + min(x0, x1) * s:.1f}" y="{oy + min(y0, y1) * s:.1f}" width="{abs(x1 - x0) * s:.1f}" '
                f'height="{abs(y1 - y0) * s:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def lbl(x, y, txt, anchor="middle", col="#0f172a", fs=10.6, w="800"):
        return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}" font-weight="{w}" fill="{col}">{esc(txt)}</text>'

    def framing(ox, oy, x0, x1):
        return rect(ox, oy, x0, -1.2, x1, 0, "url(#tj_stud)", "#b45309", 1.2)

    p: List[str] = [
        f'<svg id="svg-tile-joint" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("tj"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        lbl(W / 2, 17, tr(lang, 'ITEM 3 — WAINSCOT MEETS THE 35" TILE EDGE', 'PUNTO 3 — LAMBRÍN CONTRA AZULEJO A 35"'), fs=11.6),
        lbl(W / 2, 32, tr(lang, 'Looking down (plan) · tile left, wainscot right · equal scale', 'Vista en planta · azulejo izq., lambrín der. · escala igual'), col="#475569", w="700"),
    ]
    # ---------- 8A WEST: flush plane under the 43" sill ----------
    ox, oy = 150.0, 90.0
    p.append(lbl(16, 50, tr(lang, '8A WEST (under the 43" sill)', '8A OESTE (bajo repisa 43")'), "start", "#1e3a2f", 11.0))
    p.append(framing(ox, oy, -8.4, 15.0))
    p.append(rect(ox, oy, -8.4, 0, 0, 0.75, DW, "#64748b"))            # backer + membrane
    p.append(rect(ox, oy, -8.4, 0.75, -2.0, 1.25, TILE, "#0284c7"))     # field tile
    p.append(f'<path d="M {ox - 2.0 * s:.1f},{oy + 0.75 * s:.1f} L {ox - 0.25 * s:.1f},{oy + 0.75 * s:.1f} '
             f'Q {ox:.1f},{oy + 0.75 * s:.1f} {ox:.1f},{oy + 1.0 * s:.1f} L {ox:.1f},{oy + 1.25 * s:.1f} '
             f'L {ox - 2.0 * s:.1f},{oy + 1.25 * s:.1f} Z" fill="{BULL}" stroke="#0369a1" stroke-width="1.3"/>')
    p.append(rect(ox, oy, 0, 0.5, 0.125, 1.25, SIL, "#0284c7", 1.0))    # 1/8 Frost joint
    p.append(rect(ox, oy, 0.125, 0, 15.0, 0.5, DW, "#64748b"))          # drywall
    p.append(rect(ox, oy, 0.125, 0.5, 2.625, 1.25, PINE, "#15803d", 1.4))  # north stile
    p.append(rect(ox, oy, 0.125, 0.5, 15.0, 2.0, "none", "#7c3aed", 1.3, "5 3"))  # cap above
    p.append(rect(ox, oy, -8.4, 1.25, 0.0, 3.6, "none", "#a16207", 1.3, "2 3"))   # sill above
    p.append(lbl(ox - 4.5 * s, oy - 22, tr(lang, 'Tile (wet)', 'Azulejo'), col="#0c4a6e"))
    p.append(lbl(ox + 8.0 * s, oy - 22, tr(lang, 'Wainscot (dry)', 'Lambrín'), col="#14532d"))
    p.append(lbl(ox - 4.0 * s, oy + 3.6 * s + 18, tr(lang, '2×6 bullnose', 'Bullnose 2×6'), col="#0369a1"))
    p.append(lbl(ox - 4.4 * s, oy + 2.7 * s, tr(lang, '43" sill above', 'Repisa 43"'), col="#a16207", fs=10.6, w="700"))
    p.append(lbl(ox + 3.6 * s, oy + 3.6 * s + 18, tr(lang, '3/4" stile', 'Montante 3/4"'), col="#15803d"))
    p.append(lbl(ox + 9.6 * s, oy + 2.0 * s + 16, tr(lang, '1×2 cap above (dashed)', 'Tapa 1×2 arriba'), col="#6d28d9", w="700"))
    p.append(f'<line x1="{ox + 0.06 * s:.1f}" y1="{oy + 1.3 * s:.1f}" x2="{ox + 0.06 * s:.1f}" y2="{oy + 1.3 * s + 56:.1f}" stroke="#0284c7" stroke-width="1.1"/>')
    p.append(lbl(ox + 0.06 * s, oy + 1.3 * s + 68, tr(lang, '1/8" Frost silicone', 'Silicona Frost 1/8"'), col="#0284c7"))
    p.append(lbl(16, 196, tr(lang, '• Flush faces: stile stops 1/8" south of the bullnose.', '• Caras a ras: montante a 1/8" del bullnose.'), "start", "#334155", 10.6, "700"))
    p.append(lbl(16, 211, tr(lang, '• The 1×2 cap and the 43" sill read as one line.', '• Tapa 1×2 y repisa 43" en una línea.'), "start", "#334155", 10.6, "700"))
    # ---------- 8B EAST: Options A and B ----------
    p.append(f'<line x1="12" y1="220" x2="{W - 12}" y2="220" stroke="#cbd5e1" stroke-width="1.2"/>')
    p.append(lbl(16, 238, tr(lang, '8B EAST (shower tile to toilet-wall furring) · OPEN', '8B ESTE (azulejo a tiras del inodoro) · ABIERTO'), "start", "#1e3a2f", 11.0))
    for k, (ox, title, proud) in enumerate(((112.0, tr(lang, 'Option A: furring stays ~2" proud', 'Opción A: tiras ~2" salientes'), True),
                                             (312.0, tr(lang, 'Option B: build flush', 'Opción B: a ras'), False))):
        oy = 284.0
        p.append(lbl(ox, 258, title, col="#7c2d12" if proud else "#075985", fs=10.6))
        p.append(framing(ox, oy, -5.0, 5.4))
        p.append(rect(ox, oy, -5.0, 0, 0, 0.5, DW, "#64748b"))
        p.append(rect(ox, oy, -5.0, 0.5, -2.0, 0.875, TILE, "#0284c7"))
        p.append(rect(ox, oy, -2.0, 0.5, 0, 0.875, BULL, "#0369a1", 1.3))
        fur = 1.625 if proud else 0.0
        if proud:
            p.append(rect(ox, oy, 0.125, 0, 5.4, fur, FUR, "#a16207"))
        face = fur + 0.5 + 0.75 if proud else 0.875
        dw1 = fur + 0.5 if proud else 0.125
        p.append(rect(ox, oy, 0.125, fur, 5.4, dw1, DW, "#64748b"))
        if proud:
            p.append(rect(ox, oy, 0.125, 0.875, 0.875, face, PINE, "#15803d", 1.4))      # end-cap return
            p.append(rect(ox, oy, 0.875, dw1, 5.4, face, PINE, "#15803d", 1.4))           # stile
            p.append(rect(ox, oy, 0.0, 0.5, 0.125, 0.875, SIL, "#0284c7", 1.0))
            p.append(f'<path d="M {ox + 0.125 * s:.1f},{oy + 0.875 * s:.1f} L {ox + 0.125 * s:.1f},{oy + (face + 0.75) * s:.1f} L {ox + 5.4 * s:.1f},{oy + (face + 0.75) * s:.1f}" fill="none" stroke="#7c3aed" stroke-width="1.3" stroke-dasharray="5 3"/>')
            notes = [tr(lang, 'Full-height pine end-cap,', 'Remate de pino completo,'), tr(lang, 'primed all 6 sides, 1/8" off', 'imprimado 6 caras, a 1/8"'),
                     tr(lang, 'the bullnose + Frost silicone;', 'del bullnose + silicona Frost;'), tr(lang, 'mitered 1×2 cap return.', 'tapa 1×2 con retorno a inglete.')]
        else:
            p.append(rect(ox, oy, 0.125, 0.125, 2.625, face, PINE, "#15803d", 1.4))
            p.append(rect(ox, oy, 2.625, 0.125, 5.4, face, DW, "#64748b"))
            p.append(rect(ox, oy, 0.0, 0.5, 0.125, 0.875, SIL, "#0284c7", 1.0))
            p.append(f'<path d="M {ox + 0.125 * s:.1f},{oy + 0.125 * s:.1f} L {ox + 0.125 * s:.1f},{oy + (face + 0.75) * s:.1f} L {ox + 5.4 * s:.1f},{oy + (face + 0.75) * s:.1f}" fill="none" stroke="#7c3aed" stroke-width="1.3" stroke-dasharray="5 3"/>')
            notes = [tr(lang, 'Pine face flush with the tile;', 'Pino a ras del azulejo;'), tr(lang, '1/8" Frost silicone joint;', 'junta Frost 1/8";'),
                     tr(lang, '1×2 cap mitered back to', 'tapa 1×2 con inglete'), tr(lang, 'the wall (self-return).', 'de regreso al muro.')]
        cx = ox - 0.0
        for i, n in enumerate(notes):
            p.append(lbl(cx, 362 + i * 16, n, col="#334155", fs=10.6, w="700"))
    p.append(lbl(16, 442, tr(lang, 'Key:', 'Clave:'), "start", "#0f172a", 10.6))
    key = [(TILE, tr(lang, 'tile', 'azulejo')), (PINE, tr(lang, 'pine', 'pino')), (FUR, tr(lang, '1-5/8" furring', 'tiras 1-5/8"')), (DW, tr(lang, 'drywall / backer', 'tablaroca'))]
    for i, (c, n) in enumerate(key):
        x = 52 + (i % 2) * 170
        yk = 433 + (i // 2) * 18
        p.append(f'<rect x="{x}" y="{yk}" width="12" height="12" fill="{c}" stroke="#334155" stroke-width="1"/>')
        p.append(lbl(x + 16, yk + 10, n, "start", "#334155", 10.6, "700"))
    p.append(lbl(16, 478, tr(lang, 'Dashed purple = 1×2 cap at 43" seen from above.', 'Morado punteado = tapa 1×2 a 43".'), "start", "#6d28d9", 10.6, "700"))
    p.append(scale_bar_svg(160.0, 508.0, s, 6, lang, '~1-1/4" = 1"'))
    p.append('</svg>')
    return "".join(p)


# ==============================================================================
# FIGURE 10 (BW-09): PROPORTIONAL 18-STICK x 96" PRIMED PINE CUT-YIELD MAP
# ==============================================================================
def svg_18_stick_cut_map(data: Dict[str, Any], lang: str, W: int = 610, H: int = 548) -> str:
    ox = 118.0
    bar_w_total = float(W) - ox - 64.0
    S = bar_w_total / 96.0
    oy = 54.0
    row_h = 26.2

    p: List[str] = [
        f'<svg id="svg-18-sticks" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        common_defs("sk"),
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.9" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, '10. PROPORTIONAL 18-STICK × 96" PRIMED PINE CUT-YIELD MAP', '10. MAPA PROPORCIONAL DE CORTE — 18 TRAMOS × 96" EN PINO')) + '</text>',
        f'<text x="{W / 2:.1f}" y="34" text-anchor="middle" font-size="10.8" font-weight="700" fill="#475569">'
        + esc(tr(lang, 'Horizontal Scale (~9/16" = 1\'-0") · 1/2" Reference End Trim + 1/8" Kerfs + 45° Long-Point', 'Escala Horizontal (~9/16" = 1\'-0") · Escuadrado 1/2" en Punta + Sangrías 1/8" + Punta Larga')) + '</text>',
    ]
    for tick in (0, 24, 48, 72, 96):
        tx = ox + tick * S
        p.append(f'<line x1="{tx:.1f}" y1="{oy - 4:.1f}" x2="{tx:.1f}" y2="{oy + 18 * row_h:.1f}" stroke="#e2e8f0" stroke-width="1.0"/>')
        p.append(f'<text x="{tx:.1f}" y="{oy - 7:.1f}" text-anchor="middle" font-size="10.9" font-weight="800" fill="#475569">{tick}"</text>')

    palette = {
        "base": ("#dcfce7", "#15803d", "#14532d"),
        "stile": ("#e0f2fe", "#0369a1", "#0c4a6e"),
        "rail": ("#fef3c7", "#b45309", "#78350f"),
        "bead": ("#fae8ff", "#a21caf", "#701a75"),
        "cove": ("#ccfbf1", "#0f766e", "#134e4a"),
        "cap": ("#ede9fe", "#6d28d9", "#4c1d95"),
    }
    short_type = {
        "1": ('7-1/4" Base', 'Base 7-1/4"'),
        "2": ('7-1/4" Base+', 'Base 7-1/4"+'),
        "3": ("1×3 Stile", "Montante 1×3"),
        "4": ("1×3 Stile", "Montante 1×3"),
        "5": ("1×3 Stile", "Montante 1×3"),
        "6": ("1×3 Stile", "Montante 1×3"),
        "7": ("1×6 Rail", "Riel 1×6"),
        "8": ("1×6 Rail+", "Riel 1×6+"),
        "9": ("West Bay 1", "Panel O 1"),
        "10": ("West Bay 2", "Panel O 2"),
        "11": ("West Bay 3", "Panel O 3"),
        "12": ("East Bay 1", "Panel E 1"),
        "13": ("East Bay 2", "Panel E 2"),
        "14": ("East Bay 3", "Panel E 3"),
        "15": ("South Bay 1", "Panel S 1"),
        "16": ("South Bay 2", "Panel S 2"),
        "17": ("Pine Cove", "Moldura Tapa"),
        "18": ("Pine Cove", "Moldura Tapa"),
    }

    for idx, st in enumerate(data["sticks_18_schedule"]):
        ry = oy + idx * row_h + 2.0
        bh = 19.5
        fill, stroke, fg = palette[st["group"]]
        st_lbl = tr(lang, st["type_en"], st["type_es"]).replace(" Pine", "").replace(" Bead", "")[:13]
        p.append(f'<text x="6" y="{ry + 14.2:.1f}" font-size="10.8" font-weight="800" fill="#0f172a">{esc(st["no"])}</text>')
        p.append(f'<text x="26" y="{ry + 14.2:.1f}" font-size="10.8" font-weight="700" fill="#334155">{esc(st_lbl)}</text>')
        cur_in = 0.0
        p.append(f'<rect x="{ox:.1f}" y="{ry:.1f}" width="{0.5 * S:.1f}" height="{bh:.1f}" fill="#94a3b8"/>')
        cur_in += 0.5
        for c_i, cut in enumerate(st["cuts"]):
            clen = float(cut["len_in"])
            cx0 = ox + cur_in * S
            cw = clen * S
            is_spare = ("Spare" in cut["label_en"]) or ("Repuesto" in cut["label_es"])
            cfill = "#fef9c3" if is_spare else fill
            rid = f"sk_{idx}_{c_i}"
            p.append(f'<rect id="{rid}" x="{cx0:.1f}" y="{ry:.1f}" width="{cw:.1f}" height="{bh:.1f}" fill="{cfill}" stroke="{stroke}" stroke-width="1.1"/>')
            if st["group"] == "bead":
                p.append(f'<line x1="{cx0:.1f}" y1="{ry + bh:.1f}" x2="{cx0 + 3.5:.1f}" y2="{ry:.1f}" stroke="{stroke}" stroke-width="0.9"/>')
                p.append(f'<line x1="{cx0 + cw - 3.5:.1f}" y1="{ry:.1f}" x2="{cx0 + cw:.1f}" y2="{ry + bh:.1f}" stroke="{stroke}" stroke-width="0.9"/>')
            raw_lbl = cut["label_es" if lang == "es" else "label_en"]
            p.append(f'<text data-fit-rect="{rid}" x="{cx0 + cw / 2:.1f}" y="{ry + 14.0:.1f}" text-anchor="middle" font-size="10.7" font-weight="800" fill="{fg}">{esc(raw_lbl)}</text>')
            cur_in += clen + 0.125
        rem_in = max(0.0, 96.0 - cur_in)
        if rem_in > 0.2:
            p.append(f'<rect x="{ox + cur_in * S:.1f}" y="{ry:.1f}" width="{rem_in * S:.1f}" height="{bh:.1f}" fill="url(#sk_off)" stroke="#94a3b8" stroke-width="0.9"/>')
        off_short = st["offcut_frac"]
        p.append(f'<text x="{ox + bar_w_total + 5:.1f}" y="{ry + 14.2:.1f}" font-size="10.8" font-weight="800" fill="#475569">+{esc(off_short)}</text>')

    p.append('</svg>')
    return "".join(p)

# ==============================================================================
# GUIDED G-00: EXPLODED 6-LAYER STACK (FLOOR TO 43"), TRUE PROPORTION
# ==============================================================================
def svg_exploded_stack(data: Dict[str, Any], lang: str, W: int = 430, H: int = 540) -> str:
    vs = data["room_geometry"]["vertical_stack"]
    s = 9.4
    base_y = H - 46.0
    layers = [
        (0.0, vs["shim_in"], "#e2e8f0", tr(lang, '1/8" floor shim (silicone gap)', 'Calza 1/8"')),
        (vs["shim_in"], vs["base_top_aff_in"], "#bbf7d0", tr(lang, '1×8 base, 1/8"–7-3/8"', 'Base 1×8')),
        (vs["base_top_aff_in"], vs["stile_top_aff_in"], "#e0f2fe", tr(lang, '1×3 stiles 29-3/8", to 36-3/4"', 'Montantes 1×3')),
        (vs["stile_top_aff_in"], vs["top_rail_top_aff_in"], "#fef3c7", tr(lang, '1×6 top rail, to 42-1/4"', 'Riel 1×6')),
        (vs["top_rail_top_aff_in"], vs["cap_top_aff_in"], "#ede9fe", tr(lang, '1×2 flat cap ledge, to 43"', 'Tapa 1×2')),
    ]
    p: List[str] = [
        f'<svg id="svg-exploded-stack" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">',
        f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
        f'<text x="{W / 2:.1f}" y="18" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1e3a2f">'
        + esc(tr(lang, "THE 6 LAYERS, FLOOR TO 43\"", "LAS 6 CAPAS, PISO A 43\"")) + '</text>',
    ]
    gap = 9.0
    x0, w = 24.0, 110.0
    for i, (a, b, col, name) in enumerate(layers):
        y1 = base_y - b * s - i * gap
        h = max((b - a) * s, 3.0)
        p.append(f'<rect x="{x0:.1f}" y="{y1:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{col}" stroke="#334155" stroke-width="1.2"/>')
        ly = y1 + h / 2 + 4 if h > 30 else (y1 + 5 if i == 0 else y1 + h / 2 + 4)
        if i == 4:
            ly = y1 - 6
        p.append(f'<text x="{x0 + w + 14:.1f}" y="{ly:.1f}" font-size="10.8" font-weight="800" fill="#0f172a">{esc(name)}</text>')
    # bead + cove callouts (layer 6)
    yb = base_y - (vs["stile_top_aff_in"] - 1.0625) * s - 2 * gap
    bh = (vs["stile_top_aff_in"] - vs["base_top_aff_in"] - 2.125) * s
    p.append(f'<rect x="{x0 + 22:.1f}" y="{yb:.1f}" width="{w - 44:.1f}" height="{bh:.1f}" fill="none" stroke="#a21caf" stroke-width="2.2"/>')
    p.append(f'<text x="{x0 + w + 14:.1f}" y="{yb + bh * 0.75:.1f}" font-size="10.8" font-weight="800" fill="#701a75">{esc(tr(lang, "+ mitered pine bead in each bay", "+ junquillo a inglete"))}</text>')
    yc = base_y - vs["top_rail_top_aff_in"] * s - 3 * gap
    p.append(f'<text x="{x0 + w + 14:.1f}" y="{yc + 52:.1f}" font-size="10.8" font-weight="800" fill="#134e4a">{esc(tr(lang, "+ owned cove under the cap", "+ moldura propia bajo tapa"))}</text>')
    _cl = data.get("stack_closure_en", "").replace(" AFF", "").split(" + 29-3/8")
    p.append(f'<text x="{x0:.1f}" y="{H - 24:.1f}" font-size="10.8" font-weight="700" fill="#334155">{esc(_cl[0] + " +")}</text>')
    if len(_cl) > 1:
        p.append(f'<text x="{x0:.1f}" y="{H - 10:.1f}" font-size="10.8" font-weight="700" fill="#334155">{esc("29-3/8" + _cl[1])}</text>')
    p.append(scale_bar_svg(255.0, 205.0, s, 12, lang, '~7/8" = 1\'-0"'))
    p.append('</svg>')
    return "".join(p)
