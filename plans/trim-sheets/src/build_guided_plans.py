#!/usr/bin/env python3
"""Build the four 1-Wall-Per-Page, True-Scale Room Trim Guided Plans (HTML + PDF).

Each sheet shows ONE single wall of the room on its own spacious Letter Landscape page,
drawn to identical 1:1 architectural scale (1/2" = 1'-0" on Letter Landscape; S = 4.00 SVG
units/inch inside an identical 780 x 548 viewBox across every wall in every room), paired
with a compact North-up room-locator mini-map and 3 short bullet lines — zero jammed
multi-wall grids and zero prose filler pages.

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

from trimdraw import Svg, band_path, inch, spread  # noqa: E402

import re

_GUIDED_ES: dict[str, str] = {
    # Room names
    "Living Room": "Sala",
    "Dining Room": "Comedor",
    "Bedroom": "Recámara",
    "Hallway": "Pasillo",
    "Living": "Sala",
    "Dining": "Comedor",
    # Mini-locator & SVG fixed labels
    "Room map (North up)": "Mapa (Norte arriba)",
    "South wall": "Muro sur",
    "North wall": "Muro norte",
    "West wall": "Muro oeste",
    "East wall": "Muro este",
    "East bay": "Mirador este",
    "East entry": "Entrada este",
    "West pocket-door wall": "Muro oeste puertas corredizas",
    "East pocket-door wall": "Muro este puertas corredizas",
    "South fireplace wall": "Muro sur de chimenea",
    "South buffet wall": "Muro sur de aparador fijo",
    "West Subpanel wall": "Muro oeste de Subtablero",
    "North headboard wall": "Muro norte de cabecera",
    "East entry wall": "Muro este de entrada",
    "North doorway wall": "Muro norte de puertas",
    "South gallery wall": "Muro sur de galería",
    "East bay-window wall (paint only)": "Mirador este (solo pintura)",
    "West entry and closet wall (plain)": "Muro oeste de entrada y clóset (liso)",
    "Closet": "Nicho",
    "niche": "clóset",
    "(plain)": "(liso)",
    "Hallway opening": "Vano a pasillo",
    "Pocket doors": "Puertas corredizas",
    "Bath door": "Puerta baño",
    "Bath": "Baño",
    "Laundry": "Lavado",
    "Dining door": "Puerta comedor",
    "Hallway door": "Puerta pasillo",
    "Hall door": "Puerta pasillo",
    "Entry door": "Puerta entrada",
    "Door": "Puerta",
    "Window pair": "Par de ventanas",
    "Paint only — no added wall frames": "Solo pintura — sin marcos nuevos",
    "White color-drench across bay trim": "Pintura blanca integral en mirador",
    "Dark color-drench across bay trim": "Pintura oscura integral en mirador",
    "Open closet niche": "Nicho de clóset abierto",
    "Plain wall (no frames)": "Muro liso (sin marcos)",
    "Closet ceiling HOLD (attic)": "PAUSA plafón clóset (ático)",
    "OPEN behind bed": "ABIERTO tras cama",
    "Pins-only riser": "Ducto: solo pines",
    "Subpanel": "Subtablero",
    "Wire box HOLD": "PAUSA caja cables",
    # Nav short labels
    "1·South": "1·Sur",
    "2·North": "2·Norte",
    "3·West": "3·Oeste",
    "4·East Bay": "4·Mirador",
    "2·East": "2·Este",
    "3·North": "3·Norte",
    "4·West HOLD": "4·Oeste PAUSA",
    "1·North": "1·Norte",
    "2·South": "2·Sur",
    "3·East Bay": "3·Mirador",
    "4·West Plain": "4·Oeste Liso",
    "1·East Entry": "1·Entrada",
    "2·North Doors": "2·Puertas N",
    "3·South Gallery": "3·Galería S",
    # Orientations
    "Facing South · Left: East, Right: West": "Mirando al Sur · Izq.: Este, Der.: Oeste",
    "Facing North · Left: West, Right: East": "Mirando al Norte · Izq.: Oeste, Der.: Este",
    "Facing West · Left: South, Right: North": "Mirando al Oeste · Izq.: Sur, Der.: Norte",
    "Facing East · Left: North, Right: South": "Mirando al Este · Izq.: Norte, Der.: Sur",
    # Wall titles
    'Wall 1 of 4 · South Fireplace Wall — 170" taped': 'Muro 1 de 4 · Muro Sur de Chimenea — 170" medido',
    'Wall 2 of 4 · North Wall — ~124" clear (tape first)': 'Muro 2 de 4 · Muro Norte — ~124" libres (medir con cinta)',
    'Wall 3 of 4 · West Pocket-Door Wall — ~140" (tape piers)': 'Muro 3 de 4 · Muro Oeste Corredizas — ~140" (medir tramos)',
    'Wall 4 of 4 · East Bay-Window Wall — Paint Only': 'Muro 4 de 4 · Mirador Este — Solo Pintura',
    'Wall 1 of 4 · South Built-In Buffet Wall — 145-11/16" taped': 'Muro 1 de 4 · Muro Sur Aparador Fijo — 145-11/16" medido',
    'Wall 2 of 4 · East Pocket-Door Wall — ~155-3/4" (tape piers)': 'Muro 2 de 4 · Muro Este Corredizas — ~155-3/4" (medir tramos)',
    'Wall 3 of 4 · North Wall — ~97" clear (2 vs 3 bays open)': 'Muro 3 de 4 · Muro Norte — ~97" libres (2 vs 3 tramos abierto)',
    'Wall 4 of 4 · West Window & Dining Subpanel Wall — HOLD': 'Muro 4 de 4 · Muro Oeste Ventana y Subtablero — PAUSA',
    'Wall 1 of 4 · North Headboard Wall — ~122-1/8" + closet niche': 'Muro 1 de 4 · Muro Norte Cabecera — ~122-1/8" + nicho clóset',
    'Wall 2 of 4 · South Wall (Opposite Bed) — ~120-5/8" (tape first)': 'Muro 2 de 4 · Muro Sur (Frente a Cama) — ~120-5/8" (medir antes)',
    'Wall 3 of 4 · East Bay-Window Wall — Paint Only': 'Muro 3 de 4 · Mirador Este — Solo Pintura',
    'Wall 4 of 4 · West Entry & Closet Wall — Plain Wall': 'Muro 4 de 4 · Muro Oeste Entrada y Clóset — Muro Liso',
    'Wall 1 of 3 · East Entry Wall — ~40-9/16"': 'Muro 1 de 3 · Muro Este de Entrada — ~40-9/16"',
    'Wall 2 of 3 · North Doorway Wall — ~145-1/2" (Bath & Laundry)': 'Muro 2 de 3 · Muro Norte de Puertas — ~145-1/2" (Baño y Lavado)',
    'Wall 3 of 3 · South Gallery Wall — ~106-5/16" + Dining Door': 'Muro 3 de 3 · Muro Sur de Galería — ~106-5/16" + Puerta Comedor',
    # Fact keys
    "Heights": "Alturas",
    "This wall": "Este muro",
    "Profile": "Perfil",
    "Scope": "Alcance",
    "Finish": "Acabado",
    "Room total": "Total cuarto",
    "Hold": "Pausa",
    "Subpanel": "Subtablero",
    "Shade": "Tono",
    # Common profile facts
    'Shared store choice: 1-1/4"×3/8" (105671), 1-3/4"×9/16" primed (158485), or 1-3/4"×3/4" (123318) · 30 sticks (8 ft) this room.': 'Elección compartida en tienda: 1-1/4"×3/8" (105671), 1-3/4"×9/16" imprimada (158485) o 1-3/4"×3/4" (123318) · 30 tiras (8 pies) en Sala.',
    'Shared store choice: 105671, 158485, or 123318 · 34 sticks (2-bay North) or 36 sticks (3-bay North).': 'Elección compartida en tienda: 105671, 158485 o 123318 · 34 tiras (Norte 2 tramos) o 36 tiras (Norte 3 tramos).',
    'Shared store choice: 105671, 158485, or 123318 · 22 sticks (with Lower 2) or 20 sticks (without) + 36" chair rail.': 'Elección compartida en tienda: 105671, 158485 o 123318 · 22 tiras (con Inferior 2) o 20 tiras (sin él) + guardasilla a 36".',
    'Shared store choice: 105671, 158485, or 123318 · 8 frame sticks (8 ft) + 2-1/2" gallery chair rail (3×12 ft).': 'Elección compartida en tienda: 105671, 158485 o 123318 · 8 tiras de marco (8 pies) + riel de galería 2-1/2" (3×12 pies).',
    # Fact values — Living Room
    '9-1/2" base · 13-1/2" to 37" lower · 41" to 99-1/2" upper · 103-1/2" rail (all gaps 4", no chair rail).': 'Zoclo 9-1/2" · inf. 13-1/2" a 37" · sup. 41" a 99-1/2" · riel 103-1/2" (claros de 4", sin guardasilla).',
    'Plumb inner stiles 4" off 65" shelf ends · 8" shelf gap open · 2 horizontal outlets in 4" gap.': 'Verticales a plomo a 4" de repisa de 65" · claro de 8" sobre repisa abierto · 2 contactos horizontales en franja de 4".',
    '9-1/2" base · 13-1/2" to 37" lower · 41" to 99-1/2" upper · 103-1/2" upper rail.': 'Zoclo 9-1/2" · inf. 13-1/2" a 37" · sup. 41" a 99-1/2" · riel superior 103-1/2".',
    '0" at hallway casing · 1:2:1 wide centre vs 3 equal bays open · hold 4" off switch · 1 outlet.': '0" en contramarco a pasillo · centro ancho 1:2:1 vs 3 tramos iguales abierto · dejar 4" al apagador · 1 contacto.',
    'Hold 4" plumb off flared top head-casing ears · hatched pocket cavities: 23-ga angled pins only.': 'Dejar 4" a plomo de las puntas del cabezal · zonas achuradas de corredizas: solo pines cal. 23 en ángulo.',
    'No picture-frame moulding on the angled 3-window bay wall.': 'Sin marcos de moldura en el mirador angulado de 3 ventanas.',
    'Retained 9-1/2" baseboard, window casings, and 103-1/2" picture rail get white color-drench paint.': 'Zoclo original de 9-1/2", contramarcos y riel de 103-1/2" llevan pintura blanca monocromática integral.',
    '3 horizontal outlets across room · 30 sticks (8 ft) across the 3 framed walls.': '3 contactos horizontales en el cuarto · 30 tiras (8 pies) en los 3 muros con marcos.',
    # Fact values — Dining Room
    '9-1/2" base · 13-1/2" to 37" lower · 41" to 100" upper · 104" upper rail (all gaps 4", no chair rail).': 'Zoclo 9-1/2" · inf. 13-1/2" a 37" · sup. 41" a 100" · riel 104" (claros de 4", sin guardasilla).',
    'Re-tape side gaps to 76-1/4" mantel & 72" base · 4" plumb off mantel · 8" top gap open · 2 outlets.': 'Rectificar claros a cubierta de 76-1/4" y base de 72" · 4" a plomo de cubierta · claro sup. 8" abierto · 2 contactos.',
    '9-1/2" base · 13-1/2" to 37" lower · 41" to 100" upper · 104" upper rail.': 'Zoclo 9-1/2" · inf. 13-1/2" a 37" · sup. 41" a 100" · riel superior 104".',
    'Unequal North & South piers · 4" plumb off flared top ears · pockets: 23-ga angled pins only.': 'Tramos Norte y Sur desiguales · 4" a plomo de puntas del cabezal · corredizas: solo pines cal. 23 en ángulo.',
    '0" at hallway-door casing · hold 4" off switch · 2 equal bays vs 3 equal bays open · 1 outlet.': '0" en contramarco a pasillo · dejar 4" al apagador · 2 tramos iguales vs 3 tramos iguales abierto · 1 contacto.',
    'HOLD wall frames until former kitchen doorway is framed & plastered flush and base/rail infill.': 'PAUSAR marcos hasta cerrar y enyesar a paño antiguo vano a cocina e instalar relleno de zoclo y riel.',
    'Keep Upper 1 clear around Dining Subpanel door · 23-ga angled pins only over riser · no outlets here.': 'Dejar Superior 1 libre alrededor del Subtablero · solo pines cal. 23 en ángulo sobre ducto · 0 contactos aquí.',
    # Fact values — Bedroom
    '9-1/2" base · 13-1/2" to 31" lower · 36" middle chair rail · 41" to 100" upper (55" over bed) · 104" rail.': 'Zoclo 9-1/2" · inf. 13-1/2" a 31" · guardasilla 36" · sup. 41" a 100" (55" sobre cama) · riel 104".',
    '0" plumb string at closet niche (mitred self-return) · Lower 2 behind bed open · 2 bedside outlets.': '0" a plomo en nicho de clóset (retorno a 45°) · Inferior 2 tras cama abierto · 2 contactos junto a cama.',
    '9-1/2" base · 13-1/2" to 31" lower · 36" middle chair rail · 41" to 100" upper · 104" upper rail.': 'Zoclo 9-1/2" · inf. 13-1/2" a 31" · guardasilla 36" · sup. 41" a 100" · riel superior 104".',
    'Corner-to-corner 36" chair rail · 3 symmetrical bays · scan shared Living wall · reuse base outlet.': 'Guardasilla a 36" de esquina a esquina · 3 tramos simétricos · escanear muro compartido · reusar contacto en zoclo.',
    'No picture frames and no 36" middle chair rail on the angled 3-window bay wall.': 'Sin marcos de moldura ni guardasilla de 36" en el mirador angulado de 3 ventanas.',
    'Retained 9-1/2" baseboard, bay casings, and 104" picture rail get dark color-drench paint.': 'Zoclo original de 9-1/2", contramarcos y riel de 104" llevan pintura oscura monocromática integral.',
    'Confirm dark color-drench shade and sheen on room-light sample boards before topcoat.': 'Confirmar tono oscuro y brillo con muestras en luz real del cuarto antes de aplicar acabado final.',
    'Entry door wall and walk-in closet niche stay plain dark color-drench (no frames, no chair rail).': 'Muro de entrada y nicho de clóset quedan lisos en pintura oscura integral (sin marcos ni guardasilla).',
    'Leave closet ceiling open until attic-hatch framing & fireblocking are signed off.': 'Dejar plafón del clóset abierto hasta aprobar marco de escotilla de ático y cortafuegos.',
    '3 horizontal outlets total · match chair-rail projection (at least 3/4" if 3/4" frame profile chosen).': '3 contactos horizontales en total · igualar saliente de guardasilla (mínimo 3/4" si se elige marco de 3/4").',
    # Fact values — Hallway
    '9-1/2" base · 13-1/2" to 34-1/2" lower panel (21" tall) · 38-1/2" to 41" gallery rail · 104" upper rail.': 'Zoclo 9-1/2" · marco inf. 13-1/2" a 34-1/2" (21" alto) · riel de galería 38-1/2" a 41" · riel sup. 104".',
    'Scribe rail at left corner · 45-deg outside wrap on right · 1 vs 2 outlines open · check entry door swing.': 'Ajustar riel en esquina izq. · vuelta ext. a 45° a la der. · 1 vs 2 contornos abierto · revisar giro de puerta.',
    '9-1/2" base · 13-1/2" to 34-1/2" middle panel · 38-1/2" to 41" gallery rail · upper wall open for art.': 'Zoclo 9-1/2" · marco central 13-1/2" a 34-1/2" · riel de galería 38-1/2" a 41" · parte alta libre para cuadros.',
    'Stop rail 1/4" off door casings with mitred self-returns · 1 middle panel only; end stretches rail only.': 'Detener riel a 1/4" de contramarcos con retornos a 45° · solo 1 marco central; extremos solo con riel.',
    '9-1/2" base · 13-1/2" to 34-1/2" lower panels (21" tall) · 38-1/2" to 41" gallery rail · 104" upper rail.': 'Zoclo 9-1/2" · marcos inf. 13-1/2" a 34-1/2" (21" alto) · riel de galería 38-1/2" a 41" · riel sup. 104".',
    '3 equal lower panels · 1 horizontal outlet · electrician HOLD on open wire box · west pier plain.': '3 marcos inferiores iguales · 1 contacto horizontal · PAUSA eléctrica en caja abierta · tramo oeste liso.',
}

_GUIDED_ES_RE: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"^0 to (\d+) ft scale$"), r"Escala 0 a \1 pies"),
    (re.compile(r"^(.+) wide$"), r"\1 ancho"),
    (re.compile(r"^Mantel (.+)$"), r"Repisa \1"),
    (re.compile(r"^Buffet (.+)$"), r"Aparador \1"),
    (re.compile(r"^top (.+) \(base (.+)\)$"), r"alto \1 (base \2)"),
    (re.compile(r"^top (.+)$"), r"alto \1"),
    (re.compile(r"^Bed headboard \(up to (.+)\)$"), r"Cabecera cama (hasta \1)"),
    (re.compile(r"^verify ~(.+)$"), r"verificar ~\1"),
    (re.compile(r"^bay span ~(.+)$"), r"mirador ~\1"),
    (re.compile(r"^room span ~(.+)$"), r"cuarto ~\1"),
]


def _g_tr(s: str, lang: str) -> str:
    if lang != "es" or not s:
        return s
    if s in _GUIDED_ES:
        return _GUIDED_ES[s]
    for pat, repl in _GUIDED_ES_RE:
        if pat.match(s):
            return pat.sub(repl, s)
    return s


class _GuidedSvg(Svg):
    def __init__(self, w: float, h: float, fid: str, title: str, lang: str = "en") -> None:
        super().__init__(w, h, fid, title)
        self._lang = lang

    def text(self, x: float, y: float, txt: object, **kw) -> None:  # type: ignore[override]
        super().text(x, y, _g_tr(str(txt), self._lang), **kw)

TRIM_ROOT = SRC_DIR.parent
DATA_DIR = SRC_DIR / "data"

# Unified 1:1 architectural scale across every 1-wall sheet in all 4 rooms:
# viewBox is 780 x 548 on every wall page, S = 4.00 SVG units per real inch in BOTH X and Y.
# Printed at 780 CSS px (8.125 in.) wide on Letter Landscape, 12 real inches = 48 CSS px = 0.50 in.
# -> exact 1/2" = 1'-0" architectural scale!
VB_W = 780
VB_H = 554
S = 4.00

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
        f'<pattern id="{p}-pockets" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<rect width="10" height="10" fill="{PAL["holdsoft"]}"/>'
        f'<line x1="0" y1="0" x2="0" y2="10" stroke="{PAL["hold"]}" stroke-width="1.6" opacity="0.55"/></pattern>'
    )


def _scale_bar(g: Svg, x0: float, y: float, feet: int = 5) -> None:
    px = feet * 12.0 * S
    g.line(x0, y, x0 + px, y, stroke=PAL["muted"], sw=1.6)
    for ft in range(feet + 1):
        xx = x0 + ft * 12.0 * S
        th = 5.5 if ft in (0, feet) else 3.5
        g.line(xx, y - th, xx, y + th, stroke=PAL["muted"], sw=1.4)
        g.text(xx, y - 8, f"{ft}'", size=13, fill=PAL["muted"], anchor="middle", weight=700)
    g.text(x0 + px + 10, y + 4.5, f"0 to {feet} ft scale", size=14, fill=PAL["muted"], weight=700)


def draw_true_scale_wall(
    wall: dict,
    datums: dict,
    fid: str,
    *,
    height_ticks: list[float] | None = None,
    lang: str = "en",
) -> str:
    """Render one wall at exact 1:1 scale S=4.00 inside fixed viewBox (780 x 554)."""
    L = float(wall["length"])
    ceil = float(wall.get("ceiling", datums["ceiling"]))
    cl_w = float(wall.get("ctx_left", {}).get("w", 0.0))
    cr_w = float(wall.get("ctx_right", {}).get("w", 0.0))
    total_in = cl_w + L + cr_w

    w_px = total_in * S
    h_px = ceil * S

    # Center wall horizontally inside [left_pad .. VB_W - right_pad]
    left_pad = 68.0
    right_pad = 16.0
    avail_w = VB_W - left_pad - right_pad
    ox = left_pad + max(0.0, (avail_w - w_px) / 2.0)
    oy_top = 12.0

    X = lambda x_in: ox + (cl_w + x_in) * S
    Y = lambda y_in: oy_top + (ceil - y_in) * S

    w_label = _g_tr(str(wall.get("plain_name") or wall.get("sheet", fid)), lang)
    t_suffix = "elevación a escala 1:1" if lang == "es" else "1:1 true-scale elevation"
    g = _GuidedSvg(VB_W, VB_H, fid, f"{w_label} — {t_suffix}", lang=lang)
    _add_patterns(g)

    f_nom = float(datums.get("frame_face_nominal", 1.75))
    base_top = float(wall.get("base_top", datums["base_top"]))
    high_u = float(wall.get("high_under", datums["high_under"]))
    high_face = float(datums.get("high_face_symbol", 2.0))
    default_st = wall.get("frame_status", "locked")

    # Main wall rectangle (data-wall-box / data-total-in / data-ceil-in verified by automated 1:1 scale audit)
    g.rect(
        X(-cl_w),
        Y(ceil),
        w_px,
        h_px,
        fill=PAL["wall"],
        stroke=PAL["ink"],
        sw=1.6,
        extra=f'data-wall-box="1" data-total-in="{total_in:.4f}" data-ceil-in="{ceil:.4f}"',
    )
    g.rect(X(-cl_w), Y(ceil), w_px, max(0.0, (ceil - high_u - high_face) * S), fill=PAL["frieze"])
    g.line(X(-cl_w), Y(ceil), X(L + cr_w), Y(ceil), stroke=PAL["ink"], sw=1.5)

    # Left / right context zones (hallway opening, closet niche)
    for side, key in (("L", "ctx_left"), ("R", "ctx_right")):
        cz = wall.get(key)
        if not cz:
            continue
        x_start = -cl_w if side == "L" else L
        xb = X(0) if side == "L" else X(L)
        if not cz.get("plain"):
            g.rect(X(x_start), Y(ceil), cz["w"] * S, h_px, fill="#eef2f0")
        g.line(xb, Y(ceil) - 4, xb, Y(0) + 4, stroke=PAL["open"], sw=1.5, dash="6 4")
        if cz.get("kind") == "niche":
            cx = X(x_start + cz["w"] / 2)
            g.text(cx, Y(66), "Closet", size=16.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(58), "niche", size=16.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(50), "(plain)", size=15, fill=PAL["muted"], anchor="middle", halo=True)
        elif cz.get("kind") == "opening":
            cx = X(x_start + cz["w"] / 2)
            g.text(cx, Y(54), "Hallway opening", size=16, fill=PAL["muted"], anchor="middle", weight=700, rot=-90, halo=True)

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
        g.rect(X(a), Y(high_u + high_face), (b - a) * S, high_face * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)
    for a, b in solid_base:
        g.rect(X(a), Y(base_top), (b - a) * S, base_top * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)

    # Pocket / no-nail zones (background hatch)
    for z in wall.get("zones", []):
        zy1 = min(z["y1"], ceil)
        g.rect(X(z["x0"]), Y(zy1), (z["x1"] - z["x0"]) * S, (zy1 - z["y0"]) * S,
               fill=f"url(#{fid}-pockets)", stroke=PAL["hold"], sw=1.1, dash="5 3", op=0.52)

    # Doorways & pocket openings
    for o in openings:
        cw = float(o.get("casing", 0))
        h = min(float(o["h"]), ceil)
        kind = o.get("kind", "door")
        ear = float(o.get("head_ear", 0.0))
        if cw and ear:
            htop = min(h + cw + 0.8, ceil)
            g.rect(X(o["x0"] - cw), Y(h), cw * S, h * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)
            g.rect(X(o["x1"]), Y(h), cw * S, h * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)
            g.poly(
                [(X(o["x0"] - cw), Y(h)), (X(o["x1"] + cw), Y(h)),
                 (X(o["x1"] + cw + ear), Y(htop)), (X(o["x0"] - cw - ear), Y(htop))],
                fill=PAL["retfill"], stroke=PAL["ret"], sw=1.2,
            )
            for ex_tip in (o["x0"] - cw - ear, o["x1"] + cw + ear):
                g.line(X(ex_tip), Y(htop), X(ex_tip), Y(9.5), stroke=PAL["open"], sw=1.1, dash="4 3")
        elif cw:
            g.rect(X(o["x0"] - cw), Y(min(h + cw, ceil)), (o["x1"] - o["x0"] + 2 * cw) * S, min(h + cw, ceil) * S,
                   fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)

        ofill = "#edf3f5" if kind == "pocket" else "#f3f6f7"
        g.rect(X(o["x0"]), Y(h), (o["x1"] - o["x0"]) * S, h * S, fill=ofill, stroke=PAL["muted"], sw=1.3)
        if kind == "pocket":
            mid = (o["x0"] + o["x1"]) / 2
            g.line(X(mid), Y(h), X(mid), Y(0), stroke=PAL["muted"], sw=1.1)
            g.text(X(mid), Y(48), "Pocket doors", size=18, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X(mid), Y(39), f'{inch(o["x1"] - o["x0"])} wide', size=16.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
        else:
            tr = o.get("transom")
            if tr:
                tt = min(float(tr["top"]), ceil)
                bar = float(tr.get("bar", 2.0))
                if cw:
                    g.rect(X(o["x0"] - cw), Y(tt + cw), (o["x1"] - o["x0"] + 2 * cw) * S, (tt - h) * S,
                           fill=PAL["retfill"], stroke=PAL["ret"], sw=1.0)
                g.rect(X(o["x0"]), Y(tt), (o["x1"] - o["x0"]) * S, (tt - h - bar) * S,
                       fill="#e6f1f7", stroke=PAL["muted"], sw=1.1, dash="5 3")
            if o.get("hinge"):
                hx = o["x0"] if o["hinge"] == "left" else o["x1"]
                fx = o["x1"] if o["hinge"] == "left" else o["x0"]
                g.poly([(X(fx), Y(h)), (X(hx), Y(h / 2)), (X(fx), Y(0))], stroke=PAL["muted"], sw=1.0, dash="5 3", close=False)
            dname = (
                (o.get("lines") or ["Door"])[0]
                .replace(" Room", "")
                .replace(" closet", "")
                .replace("Bathroom", "Bath")
                .replace("Laundry door", "Laundry")
            )
            cx = X((o["x0"] + o["x1"]) / 2)
            g.text(cx, Y(48), dname, size=16.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(cx, Y(39), inch(o["x1"] - o["x0"]), size=15.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # Windows (Dining West double-hung pair, or East 3-sash bay window)
    for wn in wall.get("windows", []):
        cw = float(wn.get("casing", 0))
        wx0, wx1, head, sill = wn["x0"], wn["x1"], wn["head"], wn["sill"]
        if cw:
            g.rect(X(wx0 - cw), Y(head + cw), (wx1 - wx0 + 2 * cw) * S, (head + cw - sill) * S,
                   fill=PAL["retfill"], stroke=PAL["ret"], sw=1.1)
        g.rect(X(wx0), Y(head), (wx1 - wx0) * S, (head - sill) * S, fill="#e7f2f8", stroke=PAL["muted"], sw=1.3)
        if wn.get("pair"):
            mull = float(wn.get("mullion", 4.0))
            sw_in = (wx1 - wx0 - mull) / 2.0
            my = (sill + head) / 2.0
            for i in range(2):
                sx = wx0 + i * (sw_in + mull)
                g.line(X(sx), Y(my), X(sx + sw_in), Y(my), stroke=PAL["muted"], sw=1.6)
            g.rect(X(wx0 + sw_in), Y(head), mull * S, (head - sill) * S, fill=PAL["retfill"], stroke=PAL["ret"], sw=1.0)
            g.text(X((wx0 + wx1) / 2), Y(63), "Window pair", size=17, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
        elif wn.get("sash_split"):
            my = (sill + head) / 2.0
            g.line(X(wx0), Y(my), X(wx1), Y(my), stroke=PAL["muted"], sw=1.5)

    # Center label on paint-only / plain unframed walls
    if wall.get("unframed_banner"):
        b1, b2 = wall["unframed_banner"]
        cx = X(L / 2.0)
        by = float(wall.get("banner_y", 15.5))
        g.rect(cx - 154, Y(by + 6.5), 308, 46, fill="#ffffff", stroke=PAL["border"], sw=1.2, rx=7)
        g.text(cx, Y(by + 2.2), b1, size=16.5, fill=PAL["ink"], anchor="middle", weight=700)
        if b2:
            g.text(cx, Y(by - 2.3), b2, size=14.5, fill=PAL["muted"], anchor="middle", weight=700)

    # Former doorway infill placeholder (Dining West) or open closet niche (Bedroom West)
    for ph in placeholders:
        px0, px1, py0, py1 = ph["x0"], ph["x1"], ph.get("y0", 0), min(ph["y1"], ceil)
        pfill = ph.get("fill", "none")
        pcol = PAL["open"] if ph.get("tone") == "open" else PAL["hold"]
        g.rect(X(px0), Y(py1), (px1 - px0) * S, (py1 - py0) * S, fill=pfill, stroke=pcol, sw=1.4, dash="6 4")
        if ph.get("new_base"):
            g.rect(X(px0), Y(base_top), (px1 - px0) * S, base_top * S, fill=PAL["framefill"], stroke=PAL["frame"], sw=1.1, dash="5 3")
        if ph.get("new_high"):
            g.rect(X(px0), Y(high_u + high_face), (px1 - px0) * S, high_face * S, fill=PAL["framefill"], stroke=PAL["frame"], sw=1.1, dash="5 3")
        if ph.get("label_lines"):
            pcx = X((px0 + px1) / 2.0)
            ly = float(ph.get("label_y", 58.0))
            for idx, (txt, col) in enumerate(ph["label_lines"]):
                g.text(pcx, Y(ly - idx * 8.0), txt, size=16, fill=col, anchor="middle", weight=700, halo=True)

    # Built-ins (Living fireplace mantel & Dining 3-bay built-in buffet)
    if builtin:
        bx0, bx1, btop = builtin["x0"], builtin["x1"], builtin["top"]
        ovh = builtin.get("overhang", 2.5)
        cap_h = builtin.get("cap", 2.0)
        cx0, cx1 = bx0 + ovh, bx1 - ovh
        cw = cx1 - cx0
        g.rect(X(cx0), Y(btop - cap_h), cw * S, (btop - cap_h) * S, fill="#f7f2e7", stroke=PAL["ret"], sw=1.4)
        g.rect(X(bx0), Y(btop), (bx1 - bx0) * S, cap_h * S, fill=PAL["retfill"], stroke=PAL["ink"], sw=1.5)
        if builtin.get("style") == "fireplace_mantel":
            fb_w, fb_h = 28.0, 24.0
            fb_x0 = (cx0 + cx1 - fb_w) / 2.0
            g.rect(X(fb_x0), Y(fb_h), fb_w * S, fb_h * S, fill="#2e3d44", stroke=PAL["ink"], sw=1.2)
            g.text(X((bx0 + bx1) / 2), Y(36), f'Mantel {inch(bx1 - bx0)}', size=17, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X((bx0 + bx1) / 2), Y(29), f'top {inch(btop)}', size=15.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)
        elif builtin.get("style") == "dining_hutch":
            d1 = cx0 + cw * (16.5 / 72.0)
            d2 = cx1 - cw * (16.5 / 72.0)
            g.line(X(d1), Y(btop - cap_h), X(d1), Y(3.5), stroke=PAL["ret"], sw=1.2)
            g.line(X(d2), Y(btop - cap_h), X(d2), Y(3.5), stroke=PAL["ret"], sw=1.2)
            g.line(X(cx0), Y(3.5), X(cx1), Y(3.5), stroke=PAL["ret"], sw=1.1)
            g.text(X((bx0 + bx1) / 2), Y(34), f'Buffet {inch(bx1 - bx0)}', size=17, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(X((bx0 + bx1) / 2), Y(26), f'top {inch(btop)} (base {inch(cw)})', size=15.5, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # Furniture silhouette (Bedroom 51" headboard)
    for fu in wall.get("furniture", []):
        g.rect(X(fu["x0"]), Y(fu["y1"]), (fu["x1"] - fu["x0"]) * S, (fu["y1"] - fu["y0"]) * S,
               fill="#eef2f4", stroke=PAL["muted"], sw=1.3, dash="4 3", op=0.58)
        g.text(X((fu["x0"] + fu["x1"]) / 2), Y(44), f'Bed headboard (up to {inch(fu["y1"])})',
               size=16, fill=PAL["muted"], anchor="middle", weight=700, halo=True)

    # New middle / gallery chair rails
    for r in wall.get("rails", []):
        for a, b in r.get("segments", [(r["x0"], r["x1"])]):
            g.rect(X(a), Y(r["y1"]), (b - a) * S, (r["y1"] - r["y0"]) * S,
                   fill=PAL["railfill"], stroke=PAL["frame"], sw=1.7)

    # New picture-frame moulding (drawn to exact 1-3/4" scale band_path!)
    deferred_dw_u1 = None
    for fm in wall.get("frames", []):
        st = fm.get("status", default_st)
        is_open = st in ("proposed", "study")
        is_dash = st not in ("locked", "recorded")
        stroke = PAL["open"] if is_open else PAL["frame"]
        fill = PAL["opensoft"] if is_open else PAL["framefill"]
        dash = "6 3.5" if is_dash else None

        fx, fy = X(fm["x0"]), Y(fm["y1"])
        fw, fh = (fm["x1"] - fm["x0"]) * S, (fm["y1"] - fm["y0"]) * S
        if wall.get("zones"):
            g.rect(fx, fy, fw, fh, fill=PAL["wall"], op=0.90)
        g.path(band_path(fx, fy, fw, fh, f_nom * S), fill=fill, rule="evenodd")
        g.rect(fx, fy, fw, fh, stroke=stroke, sw=1.9, dash=dash)
        g.rect(fx + f_nom * S, fy + f_nom * S, fw - 2 * f_nom * S, fh - 2 * f_nom * S, stroke=stroke, sw=1.0, dash=dash)

        if wall.get("id") == "H-E":
            ins = 2.0 * S
            g.rect(fx + ins, fy + ins, fw - 2 * ins, fh - 2 * ins, stroke=PAL["open"], sw=1.3, dash="5 3")

        wd_in = fm["x1"] - fm["x0"]
        ht_in = fm["y1"] - fm["y0"]
        dim_lbl = f"{inch(wd_in)} × {inch(ht_in)}"
        cx = fx + fw / 2.0
        cy = fy + fh / 2.0

        if wall.get("id") == "DW" and fm["id"] == "Upper 1":
            deferred_dw_u1 = (cx, fy, dim_lbl, stroke)
        elif fw >= 175 and fh >= 55:
            if is_open and "Lower 2" in fm["id"]:
                g.text(cx, cy - 4, "OPEN behind bed", size=16.5, fill=stroke, anchor="middle", weight=700, halo=True)
                g.text(cx, cy + 15, dim_lbl, size=17, fill=stroke, anchor="middle", weight=700, halo=True)
            else:
                g.text(cx, cy + 6, dim_lbl, size=18, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
        elif fw >= 102 and fh >= 50:
            g.text(cx, cy - 3, inch(wd_in), size=17, fill=PAL["ink"], anchor="middle", weight=700, halo=True)
            g.text(cx, cy + 15.5, f"× {inch(ht_in)}", size=16, fill=stroke, anchor="middle", weight=700, halo=True)
        elif fh >= 170 and fw >= 60:
            g.text(cx + 5.5, cy, dim_lbl, size=17, fill=PAL["ink"], anchor="middle", weight=700, rot=-90, halo=True)
        elif fw >= 68 and fh >= 50:
            # Narrow lower bays (19" to 23-7/16"): clean white pill so numbers never touch borders
            g.rect(cx - 32, cy - 16, 64, 32, fill="#ffffff", op=0.92, rx=4)
            g.text(cx, cy - 2, inch(wd_in), size=15.5, fill=PAL["ink"], anchor="middle", weight=700)
            g.text(cx, cy + 13, f"× {inch(ht_in)}", size=14.5, fill=stroke, anchor="middle", weight=700)

    # Riser zones & Dining Subpanel cover
    for rz in wall.get("riser_zones", []):
        ry1 = min(rz["y1"], ceil)
        g.rect(X(rz["x0"]), Y(ry1), (rz["x1"] - rz["x0"]) * S, (ry1 - rz["y0"]) * S,
               fill=f"url(#{fid}-pockets)", stroke=PAL["hold"], sw=1.2, dash="4 2.5", op=0.65)
        g.text(X((rz["x0"] + rz["x1"]) / 2), Y(109), "Pins-only riser", size=15.5, fill=PAL["hold"], anchor="middle", weight=700, halo=True)

    if deferred_dw_u1:
        dcx, dfy, dlbl, dcol = deferred_dw_u1
        g.rect(dcx - 62, dfy + 10, 124, 23, fill="#ffffff", stroke=PAL["border"], sw=1.0, rx=4)
        g.text(dcx, dfy + 26.5, dlbl, size=16, fill=dcol, anchor="middle", weight=700)

    for pn in wall.get("panels", []):
        g.rect(X(pn["x0"]), Y(pn["y1"]), (pn["x1"] - pn["x0"]) * S, (pn["y1"] - pn["y0"]) * S,
               fill="#ffffff", stroke=PAL["hold"], sw=1.7)
        g.text(X((pn["x0"] + pn["x1"]) / 2), Y((pn["y0"] + pn["y1"]) / 2) + 5.5, "Subpanel",
               size=15.5, fill=PAL["hold"], anchor="middle", weight=700, halo=True)

    # Horizontal outlets & switches (true 1:1 scale!)
    for d in wall.get("devices", []):
        if d.get("kind") == "switch_approx":
            cy = float(d.get("aff", 48.0))
            g.rect(X(d["x"] - 1.4), Y(cy + 2.25), 2.8 * S, 4.5 * S, fill=PAL["opensoft"], stroke=PAL["open"], sw=1.5, rx=1.6)
            continue
        if d.get("id") == "box" and d.get("hold"):
            zb, zt = d.get("zone", (44.0, 52.0))
            g.rect(X(d["x"] - 2.6), Y(zt), 5.2 * S, (zt - zb) * S, fill=PAL["holdsoft"], stroke=PAL["hold"], sw=1.5, dash="4 2.5", rx=2.5)
            g.text(X(d["x"]), Y(zt) - 7, "Wire box HOLD", size=16, fill=PAL["hold"], anchor="middle", weight=700, halo=True)
            continue
        cy = float(d.get("aff", 5.5 if d.get("in_baseboard") else 11.5))
        g.rect(X(d["x"] - 2.25), Y(cy + 1.4), 4.5 * S, 2.8 * S, fill=PAL["outletfill"], stroke=PAL["outlet"], sw=1.5, rx=1.6)
        g.circle(X(d["x"] - 0.9), Y(cy), 1.5, fill=PAL["outlet"])
        g.circle(X(d["x"] + 0.9), Y(cy), 1.5, fill=PAL["outlet"])

    # Clean left height ticks (floor to upper rail)
    ticks = height_ticks or [9.5, high_u]
    xl = X(-cl_w)
    ys = [Y(h) for h in ticks]
    lys = spread(ys, 16.5)
    for h, yy in zip(ticks, lys):
        g.line(xl - 6, Y(h), xl, Y(h), stroke=PAL["muted"], sw=1.1)
        g.text(xl - 9, yy + 5.2, inch(h), size=15.5, fill=PAL["muted"], anchor="end", weight=700)

    # Clean bottom overall span + 0" start dot
    fx0, fx1 = wall.get("face_span", (0.0, L))
    yb = Y(0) + 16.0
    is_taped = wall.get("length_class") == "taped"
    g.line(X(fx0), yb, X(fx1), yb, stroke=PAL["ink"], sw=1.3, dash=None if is_taped else "7 4")
    for xx in (X(fx0), X(fx1)):
        g.line(xx, yb - 5, xx, yb + 5, stroke=PAL["ink"], sw=1.4)
    if not wall.get("hide_zero_dot"):
        g.circle(X(0), Y(0), 4.2, fill=PAL["open"])

    span_prefix = wall.get("span_prefix", "" if is_taped else "verify ~")
    span_txt = f'{span_prefix}{inch(fx1 - fx0)}'
    g.text(X((fx0 + fx1) / 2), yb + 16.5, span_txt, size=17, fill=PAL["ink"], anchor="middle", weight=700, halo=True)

    # 4 ft graphical scale bar seated cleanly in bottom band
    _scale_bar(g, 18, VB_H - 6, feet=4)

    svg_inner = g.defs() + "".join(g.o)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VB_W} {VB_H}" role="img" '
        f'aria-label="{esc(g.title)}">'
        f'<rect x="0" y="0" width="{VB_W}" height="{VB_H}" fill="#ffffff"/>'
        f"{svg_inner}</svg>"
    )


def draw_mini_locator(
    unit: dict,
    fid: str,
    bbox: tuple[float, float, float, float],
    room_fill: dict[str, str],
    active_edge: tuple[tuple[float, float], tuple[float, float]],
    room_label: tuple[float, float, str],
    active_tag: str,
    *,
    lang: str = "en",
) -> str:
    """Compact North-up room-locator mini-map (220 x 172) highlighting the active wall in bold teal."""
    W, H = 220, 172
    loc_title = f"Mapa norte arriba: {_g_tr(active_tag, lang)}" if lang == "es" else f"North-up locator: {active_tag}"
    g = _GuidedSvg(W, H, fid, loc_title, lang=lang)
    x0, y0, x1, y1 = bbox
    pad_l, pad_t = 10.0, 24.0
    avail_w, avail_h = W - 20.0, H - 34.0
    ppm = min(avail_w / (x1 - x0), avail_h / (y1 - y0))
    pw, ph = (x1 - x0) * ppm, (y1 - y0) * ppm
    ox = pad_l + (avail_w - pw) / 2.0
    oy = pad_t + (avail_h - ph) / 2.0
    PX = lambda x: ox + (x - x0) * ppm
    PY = lambda y: oy + (y - y0) * ppm

    g.text(10, 16, "Room map (North up)", size=12.5, fill=PAL["frame"], weight=700)
    # North badge
    g.circle(W - 18, 13, 9, fill="#ffffff", stroke=PAL["frame"], sw=1.2)
    g.text(W - 18, 17, "N", size=11, fill=PAL["frame"], anchor="middle", weight=700)

    clip = f"{fid}-c"
    g.add(f'<clipPath id="{clip}"><rect x="{ox:.1f}" y="{oy:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="5"/></clipPath>')
    g.rect(ox, oy, pw, ph, fill="#f6faf8", stroke=PAL["border"], sw=1.1, rx=5)
    g.add(f'<g clip-path="url(#{clip})">')
    pts = lambda poly: [(PX(a), PY(b)) for a, b in poly]
    g.poly(pts(unit["floor_union"]), fill="#eef2ef")
    for k, col in room_fill.items():
        g.poly(pts(unit["rooms"][k]["poly"]), fill=col)
    for wm in unit["wall_masses"]:
        g.poly(pts(wm), fill="#4e5a5e", stroke="#4e5a5e", sw=0.4)
    g.add("</g>")

    (ax, ay), (bx, by) = active_edge
    g.line(PX(ax), PY(ay), PX(bx), PY(by), stroke="#ec853a", sw=6.0)
    g.line(PX(ax), PY(ay), PX(bx), PY(by), stroke=PAL["frame"], sw=3.2)

    rx, ry, rtxt = room_label
    g.text(PX(rx), PY(ry), rtxt, size=12.5, fill=PAL["ink"], anchor="middle", weight=700, halo=True)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{esc(g.title)}">'
        f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>'
        + "".join(g.o)
        + "</svg>"
    )


def _make_east_bay_wall(length_in: float, ceil_in: float, high_u: float, paint_note: str) -> dict:
    """True-scale representation of the unframed 3-sash Edwardian East bay-window wall (paint only)."""
    return {
        "id": "BAY-E",
        "plain_name": "East bay-window wall (paint only)",
        "length": length_in,
        "ceiling": ceil_in,
        "base_top": 9.5,
        "high_under": high_u,
        "length_class": "model",
        "span_prefix": "bay span ~",
        "hide_zero_dot": True,
        "windows": [
            {"x0": 18.0, "x1": 40.0, "sill": 24.0, "head": 96.0, "casing": 3.5, "cuts_high": False, "sash_split": True},
            {"x0": 51.0, "x1": 89.0, "sill": 24.0, "head": 96.0, "casing": 3.5, "cuts_high": False, "sash_split": True},
            {"x0": 100.0, "x1": 122.0, "sill": 24.0, "head": 96.0, "casing": 3.5, "cuts_high": False, "sash_split": True},
        ],
        "unframed_banner": ("Paint only — no added wall frames", paint_note),
        "banner_y": 14.5,
    }


def _make_bedroom_west_wall(ceil_in: float, high_u: float) -> dict:
    """True-scale representation of the unframed Bedroom West entry & open closet wall."""
    return {
        "id": "BED-W",
        "plain_name": "West entry and closet wall (plain)",
        "length": 142.0,
        "ceiling": ceil_in,
        "base_top": 9.5,
        "high_under": high_u,
        "length_class": "model",
        "span_prefix": "room span ~",
        "hide_zero_dot": True,
        "openings": [
            {"x0": 16.0, "x1": 48.0, "h": 80.0, "casing": 4.25, "kind": "door", "hinge": "left", "lines": ["Entry door"]},
        ],
        "placeholders": [
            {
                "x0": 72.0,
                "x1": 128.0,
                "y0": 0.0,
                "y1": 98.0,
                "cuts_base": True,
                "fill": "#f6f1e5",
                "tone": "open",
                "label_y": 62.0,
                "label_lines": [
                    ("Open closet niche", PAL["ink"]),
                    ("Plain wall (no frames)", PAL["muted"]),
                    ("Closet ceiling HOLD (attic)", PAL["hold"]),
                ],
            }
        ],
    }


def build_rooms(data: dict[str, dict], lang: str = "en") -> list[dict]:
    ld = data["ld"]
    bd = data["bd"]
    hw = data["hw"]
    unit = data["unit"]
    suf = "ES" if lang == "es" else "EN"
    other_suf = "EN" if lang == "es" else "ES"

    ld_walls = {w["id"]: w for w in ld["walls"]}
    bd_walls = {w["id"]: w for w in bd["walls"]}
    hw_walls = hw["walls"]
    fc = unit["faces"]

    lr_bbox = (1.55, 1.10, 7.55, 5.50)
    dr_bbox = (-1.85, 1.05, 2.85, 5.55)
    bd_bbox = (2.55, -2.50, 7.55, 1.50)
    hw_bbox = (-2.30, -1.35, 3.70, 1.65)

    lr_east_bay = _make_east_bay_wall(140.0, 121.5, 103.5, "White color-drench across bay trim")
    bd_east_bay = _make_east_bay_wall(142.0, 122.0, 104.0, "Dark color-drench across bay trim")
    bd_west_plain = _make_bedroom_west_wall(122.0, 104.0)

    lr_common_profile = "Shared store choice: 1-1/4\"×3/8\" (105671), 1-3/4\"×9/16\" primed (158485), or 1-3/4\"×3/4\" (123318) · 30 sticks (8 ft) this room."
    dr_common_profile = "Shared store choice: 105671, 158485, or 123318 · 34 sticks (2-bay North) or 36 sticks (3-bay North)."
    bd_common_profile = "Shared store choice: 105671, 158485, or 123318 · 22 sticks (with Lower 2) or 20 sticks (without) + 36\" chair rail."
    hw_common_profile = "Shared store choice: 105671, 158485, or 123318 · 8 frame sticks (8 ft) + 2-1/2\" gallery chair rail (3×12 ft)."

    rooms = [
        # 1. LIVING ROOM — 4 pages (1 wall per page, identical 1:1 scale)
        {
            "slug": "living-room",
            "room_name": "Living Room",
            "rev": "R3",
            "stem": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN",
            "pdf_name": "Unit4-Living-Room-Trim-Guided-Plan_R3_EN.pdf",
            "builder_html": "Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html",
            "pages": [
                {
                    "nav_short": "1·South",
                    "wall_title": "Wall 1 of 4 · South Fireplace Wall — 170\" taped",
                    "orientation": "Facing South · Left: East, Right: West",
                    "svg": draw_true_scale_wall(ld_walls["LS"], ld["datums"], "lr-w1",
                                                height_ticks=[9.5, 13.5, 37, 41, 48.25, 56.25, 99.5, 103.5]),
                    "locator": draw_mini_locator(unit, "lr-m1", lr_bbox, {"living": "#e6f2f6"},
                                                 (fc["LS"]["from"], fc["LS"]["to"]), (4.55, 3.30, "Living"), "South wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 99-1/2\" upper · 103-1/2\" rail (all gaps 4\", no chair rail)."),
                        ("This wall", "Plumb inner stiles 4\" off 65\" shelf ends · 8\" shelf gap open · 2 horizontal outlets in 4\" gap."),
                        ("Profile", lr_common_profile),
                    ],
                },
                {
                    "nav_short": "2·North",
                    "wall_title": "Wall 2 of 4 · North Wall — ~124\" clear (tape first)",
                    "orientation": "Facing North · Left: West, Right: East",
                    "svg": draw_true_scale_wall(ld_walls["LN"], ld["datums"], "lr-w2",
                                                height_ticks=[9.5, 13.5, 37, 41, 99.5, 103.5]),
                    "locator": draw_mini_locator(unit, "lr-m2", lr_bbox, {"living": "#e6f2f6"},
                                                 (fc["LN"]["from"], fc["LN"]["to"]), (4.55, 3.30, "Living"), "North wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 99-1/2\" upper · 103-1/2\" upper rail."),
                        ("This wall", "0\" at hallway casing · 1:2:1 wide centre vs 3 equal bays open · hold 4\" off switch · 1 outlet."),
                        ("Profile", lr_common_profile),
                    ],
                },
                {
                    "nav_short": "3·West",
                    "wall_title": "Wall 3 of 4 · West Pocket-Door Wall — ~140\" (tape piers)",
                    "orientation": "Facing West · Left: South, Right: North",
                    "svg": draw_true_scale_wall(ld_walls["LW"], ld["datums"], "lr-w3",
                                                height_ticks=[9.5, 13.5, 37, 41, 80.0625, 99.5, 103.5]),
                    "locator": draw_mini_locator(unit, "lr-m3", lr_bbox, {"living": "#e6f2f6"},
                                                 (fc["LW"]["from"], fc["LW"]["to"]), (4.55, 3.30, "Living"), "West wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 99-1/2\" upper · 103-1/2\" upper rail."),
                        ("This wall", "Hold 4\" plumb off flared top head-casing ears · hatched pocket cavities: 23-ga angled pins only."),
                        ("Profile", lr_common_profile),
                    ],
                },
                {
                    "nav_short": "4·East Bay",
                    "wall_title": "Wall 4 of 4 · East Bay-Window Wall — Paint Only",
                    "orientation": "Facing East · Left: North, Right: South",
                    "svg": draw_true_scale_wall(lr_east_bay, ld["datums"], "lr-w4",
                                                height_ticks=[9.5, 24.0, 96.0, 103.5]),
                    "locator": draw_mini_locator(unit, "lr-m4", lr_bbox, {"living": "#e6f2f6"},
                                                 ((6.75, 1.55), (6.75, 5.10)), (4.55, 3.30, "Living"), "East bay"),
                    "facts": [
                        ("Scope", "No picture-frame moulding on the angled 3-window bay wall."),
                        ("Finish", "Retained 9-1/2\" baseboard, window casings, and 103-1/2\" picture rail get white color-drench paint."),
                        ("Room total", "3 horizontal outlets across room · 30 sticks (8 ft) across the 3 framed walls."),
                    ],
                },
            ],
        },
        # 2. DINING ROOM — 4 pages (1 wall per page, identical 1:1 scale)
        {
            "slug": "dining-room",
            "room_name": "Dining Room",
            "rev": "R3",
            "stem": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN",
            "pdf_name": "Unit4-Dining-Room-Trim-Guided-Plan_R3_EN.pdf",
            "builder_html": "Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html",
            "pages": [
                {
                    "nav_short": "1·South",
                    "wall_title": "Wall 1 of 4 · South Built-In Buffet Wall — 145-11/16\" taped",
                    "orientation": "Facing South · Left: East, Right: West",
                    "svg": draw_true_scale_wall(ld_walls["DS"], ld["datums"], "dr-w1",
                                                height_ticks=[9.5, 13.5, 37, 41, 54.5, 62.5, 100, 104]),
                    "locator": draw_mini_locator(unit, "dr-m1", dr_bbox, {"dining": "#e6f2f6"},
                                                 (fc["DS"]["from"], fc["DS"]["to"]), (0.55, 3.30, "Dining"), "South wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 100\" upper · 104\" upper rail (all gaps 4\", no chair rail)."),
                        ("This wall", "Re-tape side gaps to 76-1/4\" mantel & 72\" base · 4\" plumb off mantel · 8\" top gap open · 2 outlets."),
                        ("Profile", dr_common_profile),
                    ],
                },
                {
                    "nav_short": "2·East",
                    "wall_title": "Wall 2 of 4 · East Pocket-Door Wall — ~155-3/4\" (tape piers)",
                    "orientation": "Facing East · Left: North, Right: South",
                    "svg": draw_true_scale_wall(ld_walls["DE"], ld["datums"], "dr-w2",
                                                height_ticks=[9.5, 13.5, 37, 41, 80.0625, 100, 104]),
                    "locator": draw_mini_locator(unit, "dr-m2", dr_bbox, {"dining": "#e6f2f6"},
                                                 (fc["DE"]["from"], fc["DE"]["to"]), (0.55, 3.30, "Dining"), "East wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 100\" upper · 104\" upper rail."),
                        ("This wall", "Unequal North & South piers · 4\" plumb off flared top ears · pockets: 23-ga angled pins only."),
                        ("Profile", dr_common_profile),
                    ],
                },
                {
                    "nav_short": "3·North",
                    "wall_title": "Wall 3 of 4 · North Wall — ~97\" clear (2 vs 3 bays open)",
                    "orientation": "Facing North · Left: West, Right: East",
                    "svg": draw_true_scale_wall(ld_walls["DN"], ld["datums"], "dr-w3",
                                                height_ticks=[9.5, 13.5, 37, 41, 100, 104]),
                    "locator": draw_mini_locator(unit, "dr-m3", dr_bbox, {"dining": "#e6f2f6"},
                                                 (fc["DN"]["from"], fc["DN"]["to"]), (0.55, 3.30, "Dining"), "North wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 37\" lower · 41\" to 100\" upper · 104\" upper rail."),
                        ("This wall", "0\" at hallway-door casing · hold 4\" off switch · 2 equal bays vs 3 equal bays open · 1 outlet."),
                        ("Profile", dr_common_profile),
                    ],
                },
                {
                    "nav_short": "4·West HOLD",
                    "wall_title": "Wall 4 of 4 · West Window & Dining Subpanel Wall — HOLD",
                    "orientation": "Facing West · Left: South, Right: North",
                    "svg": draw_true_scale_wall(ld_walls["DW"], ld["datums"], "dr-w4",
                                                height_ticks=[9.5, 13.5, 37, 41, 54, 76, 100, 104]),
                    "locator": draw_mini_locator(unit, "dr-m4", dr_bbox, {"dining": "#e6f2f6"},
                                                 (fc["DW"]["from"], fc["DW"]["to"]), (0.55, 3.30, "Dining"), "West wall"),
                    "facts": [
                        ("Hold", "HOLD wall frames until former kitchen doorway is framed & plastered flush and base/rail infill."),
                        ("Subpanel", "Keep Upper 1 clear around Dining Subpanel door · 23-ga angled pins only over riser · no outlets here."),
                        ("Profile", dr_common_profile),
                    ],
                },
            ],
        },
        # 3. BEDROOM — 4 pages (1 wall per page, identical 1:1 scale)
        {
            "slug": "bedroom",
            "room_name": "Bedroom",
            "rev": "R4",
            "stem": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN",
            "pdf_name": "Unit4-Bedroom-Trim-Guided-Plan_R4_EN.pdf",
            "builder_html": "Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html",
            "pages": [
                {
                    "nav_short": "1·North",
                    "wall_title": "Wall 1 of 4 · North Headboard Wall — ~122-1/8\" + closet niche",
                    "orientation": "Facing North · Left: West, Right: East",
                    "svg": draw_true_scale_wall(bd_walls["A"], bd["datums"], "bd-w1",
                                                height_ticks=[9.5, 13.5, 31, 36, 41, 55, 100, 104]),
                    "locator": draw_mini_locator(unit, "bd-m1", bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"},
                                                 (fc["BED-A"]["from"], fc["BED-A"]["to"]), (5.10, -0.55, "Bedroom"), "North wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 31\" lower · 36\" middle chair rail · 41\" to 100\" upper (55\" over bed) · 104\" rail."),
                        ("This wall", "0\" plumb string at closet niche (mitred self-return) · Lower 2 behind bed open · 2 bedside outlets."),
                        ("Profile", bd_common_profile),
                    ],
                },
                {
                    "nav_short": "2·South",
                    "wall_title": "Wall 2 of 4 · South Wall (Opposite Bed) — ~120-5/8\" (tape first)",
                    "orientation": "Facing South · Left: East, Right: West",
                    "svg": draw_true_scale_wall(bd_walls["C"], bd["datums"], "bd-w2",
                                                height_ticks=[9.5, 13.5, 31, 36, 41, 100, 104]),
                    "locator": draw_mini_locator(unit, "bd-m2", bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"},
                                                 (fc["BED-C"]["from"], fc["BED-C"]["to"]), (5.10, -0.55, "Bedroom"), "South wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 31\" lower · 36\" middle chair rail · 41\" to 100\" upper · 104\" upper rail."),
                        ("This wall", "Corner-to-corner 36\" chair rail · 3 symmetrical bays · scan shared Living wall · reuse base outlet."),
                        ("Profile", bd_common_profile),
                    ],
                },
                {
                    "nav_short": "3·East Bay",
                    "wall_title": "Wall 3 of 4 · East Bay-Window Wall — Paint Only",
                    "orientation": "Facing East · Left: North, Right: South",
                    "svg": draw_true_scale_wall(bd_east_bay, bd["datums"], "bd-w3",
                                                height_ticks=[9.5, 24.0, 96.0, 104.0]),
                    "locator": draw_mini_locator(unit, "bd-m3", bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"},
                                                 ((6.80, -1.85), (6.80, 0.95)), (5.10, -0.55, "Bedroom"), "East bay"),
                    "facts": [
                        ("Scope", "No picture frames and no 36\" middle chair rail on the angled 3-window bay wall."),
                        ("Finish", "Retained 9-1/2\" baseboard, bay casings, and 104\" picture rail get dark color-drench paint."),
                        ("Shade", "Confirm dark color-drench shade and sheen on room-light sample boards before topcoat."),
                    ],
                },
                {
                    "nav_short": "4·West Plain",
                    "wall_title": "Wall 4 of 4 · West Entry & Closet Wall — Plain Wall",
                    "orientation": "Facing West · Left: South, Right: North",
                    "svg": draw_true_scale_wall(bd_west_plain, bd["datums"], "bd-w4",
                                                height_ticks=[9.5, 80.0, 98.0, 104.0]),
                    "locator": draw_mini_locator(unit, "bd-m4", bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"},
                                                 ((3.42, 1.35), (3.42, -2.24)), (5.10, -0.55, "Bedroom"), "West wall"),
                    "facts": [
                        ("Scope", "Entry door wall and walk-in closet niche stay plain dark color-drench (no frames, no chair rail)."),
                        ("Hold", "Leave closet ceiling open until attic-hatch framing & fireblocking are signed off."),
                        ("Room total", "3 horizontal outlets total · match chair-rail projection (at least 3/4\" if 3/4\" frame profile chosen)."),
                    ],
                },
            ],
        },
        # 4. HALLWAY — 3 pages (1 wall per page, identical 1:1 scale)
        {
            "slug": "hallway",
            "room_name": "Hallway",
            "rev": "R5",
            "stem": "Unit4-Hallway-Trim-Guided-Plan_R5_EN",
            "pdf_name": "Unit4-Hallway-Trim-Guided-Plan_R5_EN.pdf",
            "builder_html": "Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html",
            "pages": [
                {
                    "nav_short": "1·East Entry",
                    "wall_title": "Wall 1 of 3 · East Entry Wall — ~40-9/16\"",
                    "orientation": "Facing East · Left: North, Right: South",
                    "svg": draw_true_scale_wall(hw_walls["E"], hw["datums"], "hw-w1",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 104]),
                    "locator": draw_mini_locator(unit, "hw-m1", hw_bbox, {"hall": "#e6f2f6"},
                                                 (fc["HALL-E"]["from"], fc["HALL-E"]["to"]), (0.85, 0.25, "Hallway"), "East entry"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 34-1/2\" lower panel (21\" tall) · 38-1/2\" to 41\" gallery rail · 104\" upper rail."),
                        ("This wall", "Scribe rail at left corner · 45-deg outside wrap on right · 1 vs 2 outlines open · check entry door swing."),
                        ("Profile", hw_common_profile),
                    ],
                },
                {
                    "nav_short": "2·North Doors",
                    "wall_title": "Wall 2 of 3 · North Doorway Wall — ~145-1/2\" (Bath & Laundry)",
                    "orientation": "Facing North · Left: West, Right: East",
                    "svg": draw_true_scale_wall(hw_walls["L"], hw["datums"], "hw-w2",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 79.31, 104]),
                    "locator": draw_mini_locator(unit, "hw-m2", hw_bbox, {"hall": "#e6f2f6"},
                                                 (fc["HALL-L"]["from"], fc["HALL-L"]["to"]), (0.85, 0.25, "Hallway"), "North wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 34-1/2\" middle panel · 38-1/2\" to 41\" gallery rail · upper wall open for art."),
                        ("This wall", "Stop rail 1/4\" off door casings with mitred self-returns · 1 middle panel only; end stretches rail only."),
                        ("Profile", hw_common_profile),
                    ],
                },
                {
                    "nav_short": "3·South Gallery",
                    "wall_title": "Wall 3 of 3 · South Gallery Wall — ~106-5/16\" + Dining Door",
                    "orientation": "Facing South · Left: East, Right: West",
                    "svg": draw_true_scale_wall(hw_walls["R"], hw["datums"], "hw-w3",
                                                height_ticks=[9.5, 13.5, 34.5, 41, 79.85, 104]),
                    "locator": draw_mini_locator(unit, "hw-m3", hw_bbox, {"hall": "#e6f2f6"},
                                                 (fc["HALL-R"]["from"], fc["HALL-R"]["to"]), (0.85, 0.25, "Hallway"), "South wall"),
                    "facts": [
                        ("Heights", "9-1/2\" base · 13-1/2\" to 34-1/2\" lower panels (21\" tall) · 38-1/2\" to 41\" gallery rail · 104\" upper rail."),
                        ("This wall", "3 equal lower panels · 1 horizontal outlet · electrician HOLD on open wire box · west pier plain."),
                        ("Profile", hw_common_profile),
                    ],
                },
            ],
        },
    ]
    if lang == "es":
        # Re-build SVGs & strings in single-language Mexican Spanish
        wall_Lookup = {
            ("living-room", 0): (ld_walls["LS"], ld["datums"], [9.5, 13.5, 37, 41, 48.25, 56.25, 99.5, 103.5], lr_bbox, {"living": "#e6f2f6"}, (fc["LS"]["from"], fc["LS"]["to"]), (4.55, 3.30, "Living"), "South wall"),
            ("living-room", 1): (ld_walls["LN"], ld["datums"], [9.5, 13.5, 37, 41, 99.5, 103.5], lr_bbox, {"living": "#e6f2f6"}, (fc["LN"]["from"], fc["LN"]["to"]), (4.55, 3.30, "Living"), "North wall"),
            ("living-room", 2): (ld_walls["LW"], ld["datums"], [9.5, 13.5, 37, 41, 80.0625, 99.5, 103.5], lr_bbox, {"living": "#e6f2f6"}, (fc["LW"]["from"], fc["LW"]["to"]), (4.55, 3.30, "Living"), "West wall"),
            ("living-room", 3): (lr_east_bay, ld["datums"], [9.5, 24.0, 96.0, 103.5], lr_bbox, {"living": "#e6f2f6"}, ((6.75, 1.55), (6.75, 5.10)), (4.55, 3.30, "Living"), "East bay"),
            ("dining-room", 0): (ld_walls["DS"], ld["datums"], [9.5, 13.5, 37, 41, 54.5, 62.5, 100, 104], dr_bbox, {"dining": "#e6f2f6"}, (fc["DS"]["from"], fc["DS"]["to"]), (0.55, 3.30, "Dining"), "South wall"),
            ("dining-room", 1): (ld_walls["DE"], ld["datums"], [9.5, 13.5, 37, 41, 80.0625, 100, 104], dr_bbox, {"dining": "#e6f2f6"}, (fc["DE"]["from"], fc["DE"]["to"]), (0.55, 3.30, "Dining"), "East wall"),
            ("dining-room", 2): (ld_walls["DN"], ld["datums"], [9.5, 13.5, 37, 41, 100, 104], dr_bbox, {"dining": "#e6f2f6"}, (fc["DN"]["from"], fc["DN"]["to"]), (0.55, 3.30, "Dining"), "North wall"),
            ("dining-room", 3): (ld_walls["DW"], ld["datums"], [9.5, 13.5, 37, 41, 54, 76, 100, 104], dr_bbox, {"dining": "#e6f2f6"}, (fc["DW"]["from"], fc["DW"]["to"]), (0.55, 3.30, "Dining"), "West wall"),
            ("bedroom", 0): (bd_walls["A"], bd["datums"], [9.5, 13.5, 31, 36, 41, 55, 100, 104], bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"}, (fc["BED-A"]["from"], fc["BED-A"]["to"]), (5.10, -0.55, "Bedroom"), "North wall"),
            ("bedroom", 1): (bd_walls["C"], bd["datums"], [9.5, 13.5, 31, 36, 41, 100, 104], bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"}, (fc["BED-C"]["from"], fc["BED-C"]["to"]), (5.10, -0.55, "Bedroom"), "South wall"),
            ("bedroom", 2): (bd_east_bay, bd["datums"], [9.5, 24.0, 96.0, 104.0], bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"}, ((6.80, -1.85), (6.80, 0.95)), (5.10, -0.55, "Bedroom"), "East bay"),
            ("bedroom", 3): (bd_west_plain, bd["datums"], [9.5, 80.0, 98.0, 104.0], bd_bbox, {"bedroom": "#e6f2f6", "niche": "#f4efe2"}, ((3.42, 1.35), (3.42, -2.24)), (5.10, -0.55, "Bedroom"), "West wall"),
            ("hallway", 0): (hw_walls["E"], hw["datums"], [9.5, 13.5, 34.5, 41, 104], hw_bbox, {"hall": "#e6f2f6"}, (fc["HALL-E"]["from"], fc["HALL-E"]["to"]), (0.85, 0.25, "Hallway"), "East entry"),
            ("hallway", 1): (hw_walls["L"], hw["datums"], [9.5, 13.5, 34.5, 41, 79.31, 104], hw_bbox, {"hall": "#e6f2f6"}, (fc["HALL-L"]["from"], fc["HALL-L"]["to"]), (0.85, 0.25, "Hallway"), "North wall"),
            ("hallway", 2): (hw_walls["R"], hw["datums"], [9.5, 13.5, 34.5, 41, 79.85, 104], hw_bbox, {"hall": "#e6f2f6"}, (fc["HALL-R"]["from"], fc["HALL-R"]["to"]), (0.85, 0.25, "Hallway"), "South wall"),
        }
        for r in rooms:
            r["room_name"] = _g_tr(r["room_name"], "es")
            r["stem"] = r["stem"].replace("_EN", f"_{suf}")
            r["pdf_name"] = r["pdf_name"].replace("_EN.pdf", f"_{suf}.pdf")
            r["builder_html"] = r["builder_html"].replace("_EN.html", f"_{suf}.html")
            r["alt_lang_html"] = r["stem"].replace(f"_{suf}", f"_{other_suf}") + ".html"
            r["lang"] = "es"
            px = {"living-room": "lr", "dining-room": "dr", "bedroom": "bd", "hallway": "hw"}[r["slug"]]
            for idx, pg in enumerate(r["pages"]):
                w_obj, d_obj, h_ticks, b_box, r_fill, a_edge, r_lbl, a_tag = wall_Lookup[(r["slug"], idx)]
                pg["nav_short"] = _g_tr(pg["nav_short"], "es")
                pg["wall_title"] = _g_tr(pg["wall_title"], "es")
                pg["orientation"] = _g_tr(pg["orientation"], "es")
                pg["svg"] = draw_true_scale_wall(w_obj, d_obj, f"{px}-w{idx+1}", height_ticks=h_ticks, lang="es")
                pg["locator"] = draw_mini_locator(unit, f"{px}-m{idx+1}", b_box, r_fill, a_edge, r_lbl, a_tag, lang="es")
                pg["facts"] = [(_g_tr(k, "es"), _g_tr(v, "es")) for k, v in pg["facts"]]
    else:
        for r in rooms:
            r["alt_lang_html"] = r["stem"].replace("_EN", "_ES") + ".html"
            r["lang"] = "en"
    return rooms


CSS = """
*{box-sizing:border-box}
html{background:#edf2f0;color:#18262d;font:14px/1.38 "Helvetica Neue",Helvetica,Arial,sans-serif;scroll-behavior:smooth}
body{margin:0}
nav.roombar{position:sticky;top:0;z-index:10;background:#102e3d;color:#fff;padding:4px 10px;display:flex;justify-content:center;align-items:center;gap:5px;flex-wrap:wrap}
nav.roombar a{color:inherit;background:transparent;border:0;text-decoration:none;font:700 12.5px/1.15 inherit;border-radius:8px;display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:6px 10px;white-space:nowrap}
nav.roombar a:hover,nav.roombar a[aria-current="page"]{background:#c9f4e9;color:#0d353b}
nav.roombar a.wjump{background:#184053;font-weight:600}
nav.roombar a.wjump:hover{background:#c9f4e9;color:#0d353b}
nav.roombar a.act{border:1px solid #6b9199}
main{max-width:1120px;margin:0 auto;padding:12px 14px 24px;display:flex;flex-direction:column;gap:16px}
section.wall-sheet{background:#fff;border:1px solid #c8d7d3;border-radius:12px;padding:14px 16px;scroll-margin-top:60px}
header.sheet-head{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap;border-bottom:1.5px solid #d5e2df;padding-bottom:6px;margin-bottom:10px}
header.sheet-head h1,header.sheet-head h2{font-size:18px;line-height:1.2;margin:0;color:#102935;letter-spacing:-.01em}
header.sheet-head .orient{font-size:12.8px;color:#355563;font-weight:700}
.sheet-body{display:grid;grid-template-columns:minmax(0,780fr) 220fr;gap:14px;align-items:start}
figure.wall-stage{margin:0;background:#fff;border:1px solid #d5e3df;border-radius:8px;overflow:hidden}
figure.wall-stage svg{display:block;width:100%;height:auto}
aside.wall-side{display:flex;flex-direction:column;gap:10px;min-width:0}
.loc-box{background:#fff;border:1px solid #d5e3df;border-radius:8px;overflow:hidden}
.loc-box svg{display:block;width:100%;height:auto}
dl.fact-box{margin:0;background:#f7faf9;border:1px solid #cfe0dc;border-radius:8px;padding:10px 11px;display:flex;flex-direction:column;gap:7px}
dl.fact-box div{margin:0}
dl.fact-box dt{font-size:11.5px;font-weight:800;text-transform:uppercase;letter-spacing:.03em;color:#125e73;margin:0 0 1px}
dl.fact-box dd{margin:0;font-size:12.5px;line-height:1.34;color:#1c333d}
footer.sheet-foot{margin-top:8px;padding-top:6px;border-top:1px solid #e0ebe8;font-size:11.8px;color:#415c67;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.legend-key{font-weight:700;color:#125e73}
svg text{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}
a:focus-visible{outline:3px solid #ec853a;outline-offset:2px}
@media(prefers-color-scheme:dark){
 html{background:#10171a;color:#e7eff1}
 nav.roombar{background:#0b202b}
 nav.roombar a.wjump{background:#163544}
 section.wall-sheet{background:#172227;border-color:#304751}
 header.sheet-head{border-bottom-color:#2d454f}
 header.sheet-head h1,header.sheet-head h2{color:#f0f6f8}
 header.sheet-head .orient{color:#b9ced7}
 figure.wall-stage,.loc-box{background:#ffffff;border-color:#3a5560}
 dl.fact-box{background:#1d2b32;border-color:#334c57}
 dl.fact-box dt{color:#8ce5da}
 dl.fact-box dd{color:#dce9ee}
 footer.sheet-foot{border-top-color:#2d454f;color:#bfd3dc}
 .legend-key{color:#8ce5da}
}
@media(max-width:760px){
 main{padding:8px 8px 18px;gap:12px}
 section.wall-sheet{padding:10px}
 nav.roombar{gap:4px;padding:4px 6px}
 nav.roombar a{font-size:11.8px;padding:5px 8px}
 header.sheet-head h1,header.sheet-head h2{font-size:15.5px}
 header.sheet-head .orient{font-size:12px}
 .sheet-body{grid-template-columns:1fr;gap:8px}
 aside.wall-side{display:grid;grid-template-columns:128px minmax(0,1fr);gap:8px;align-items:start}
 dl.fact-box{padding:8px 9px;gap:5px}
 dl.fact-box dd{font-size:12px}
 footer.sheet-foot{font-size:11.4px}
}
@page{size:letter landscape;margin:.22in}
@media print{
 *{print-color-adjust:exact;-webkit-print-color-adjust:exact}
 html,body{background:#fff!important;color:#18262d!important;margin:0!important;padding:0!important}
 nav.roombar{display:none!important}
 main{max-width:none!important;margin:0!important;padding:0!important;display:block!important}
 section.wall-sheet{background:#fff!important;border:0!important;border-radius:0!important;padding:0!important;margin:0!important;break-inside:avoid;page-break-inside:avoid;break-after:page;page-break-after:always}
 section.wall-sheet:last-child{break-after:auto!important;page-break-after:auto!important}
 header.sheet-head{flex-wrap:nowrap!important;padding-bottom:5px;margin-bottom:8px;border-bottom:1.4px solid #c8d7d3!important}
 header.sheet-head h1,header.sheet-head h2{font-size:12.4pt!important;white-space:nowrap;color:#102935!important}
 header.sheet-head .orient{font-size:8.9pt!important;color:#355563!important;white-space:nowrap}
 .sheet-body{display:grid!important;grid-template-columns:780px minmax(0,1fr)!important;gap:12px!important;align-items:start!important}
 figure.wall-stage{border:1px solid #d5e3df!important;background:#fff!important;width:780px!important}
 figure.wall-stage svg{width:780px!important;height:554px!important}
 aside.wall-side{display:flex!important;flex-direction:column!important;gap:8px!important}
 .loc-box{border:1px solid #d5e3df!important;background:#fff!important}
 dl.fact-box{background:#f7faf9!important;border:1px solid #cfe0dc!important;padding:8px 10px!important;gap:6px!important}
 dl.fact-box dt{font-size:8pt!important;color:#125e73!important}
 dl.fact-box dd{font-size:8.6pt!important;line-height:1.3!important;color:#1c333d!important}
 footer.sheet-foot{margin-top:7px!important;padding-top:5px!important;font-size:8.2pt!important;border-top:1px solid #d5e2df!important;color:#415c67!important}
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
    lang = room.get("lang", "en")
    is_es = lang == "es"
    nav_btns = []
    for slug, label, href in ROOM_LINKS:
        cur = ' aria-current="page"' if slug == room["slug"] else ""
        lh = href.replace("_EN.html", "_ES.html") if is_es else href
        ll = _g_tr(label, lang)
        nav_btns.append(f'<a href="{esc(lh)}"{cur}>{esc(ll)}</a>')
    for idx, pg in enumerate(room["pages"], start=1):
        nav_btns.append(f'<a class="wjump" href="#wall-{idx}">{esc(pg["nav_short"])}</a>')
    pdf_lbl = f'PDF ({len(room["pages"])}p)'
    bldr_lbl = "Plano de Obra" if is_es else "Builder Plan"
    alt_lbl = "EN" if is_es else "ES"
    nav_btns.append(f'<a class="act" href="{esc(room["pdf_name"])}">{esc(pdf_lbl)}</a>')
    nav_btns.append(f'<a class="act" href="{esc(room["builder_html"])}">{esc(bldr_lbl)}</a>')
    nav_btns.append(f'<a class="act" href="{esc(room["alt_lang_html"])}" hreflang="{"en" if is_es else "es"}">{alt_lbl}</a>')

    sections = []
    total_p = len(room["pages"])
    scale_tag = "Escala exacta 1:1" if is_es else "Exact 1:1 Scale"
    for idx, pg in enumerate(room["pages"], start=1):
        htag = "h1" if idx == 1 else "h2"
        facts_html = "".join(
            f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in pg["facts"]
        )
        if is_es:
            foot_left = (
                f'Guía de Molduras de {esc(room["room_name"])} ({esc(room["rev"])}) · '
                f'Página {idx} de {total_p} (1 muro por página · escala idéntica 1/2" = 1\'-0" en todos los muros)'
            )
            foot_right = "Continuo: medido · Punteado: medir con cinta / abierto · Achurado: solo pines / pausa"
        else:
            foot_left = (
                f'{esc(room["room_name"])} Trim Guided Plan ({esc(room["rev"])}) · '
                f'Page {idx} of {total_p} (1 wall per page · identical 1/2" = 1\'-0" print scale across all walls)'
            )
            foot_right = "Solid: taped · Dashed: tape first / open · Hatched: pins only / hold"
        sections.append(
            f'<section class="wall-sheet" id="wall-{idx}">'
            f'<header class="sheet-head">'
            f'<{htag}>{esc(room["room_name"])} ({esc(room["rev"])}) — {esc(pg["wall_title"])}</{htag}>'
            f'<span class="orient">{esc(pg["orientation"])} · {scale_tag}</span>'
            f'</header>'
            f'<div class="sheet-body">'
            f'<figure class="wall-stage">{pg["svg"]}</figure>'
            f'<aside class="wall-side">'
            f'<div class="loc-box">{pg["locator"]}</div>'
            f'<dl class="fact-box">{facts_html}</dl>'
            f'</aside>'
            f'</div>'
            f'<footer class="sheet-foot">'
            f'<span>{foot_left}</span>'
            f'<span class="legend-key">{foot_right}</span>'
            f'</footer>'
            f'</section>'
        )

    if is_es:
        title_txt = f'Molduras de {room["room_name"]} — Guía Muro por Muro ({room["rev"]} · {total_p} Páginas)'
        nav_aria = "Guías de molduras por cuarto"
    else:
        title_txt = f'{room["room_name"]} Trim — Wall-by-Wall Guided Plan ({room["rev"]} · {total_p} Wall Pages)'
        nav_aria = "Room trim guides"
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{esc(title_txt)}</title><style>{CSS}</style></head><body>'
        f'<nav class="roombar" aria-label="{esc(nav_aria)}">{"".join(nav_btns)}</nav>'
        f'<main>{"".join(sections)}</main></body></html>\n'
    )


def print_pdf(html_path: pathlib.Path, pdf_path: pathlib.Path) -> None:
    if not CHROME:
        raise SystemExit("Google Chrome not found")
    with tempfile.TemporaryDirectory(prefix="trim_1w_pdf_") as td:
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
    ap.add_argument("--en-only", action="store_true", help="Emit English (_EN) only")
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()

    data = load_data()
    langs = ["en"] if args.en_only else ["en", "es"]
    for lg in langs:
        rooms = build_rooms(data, lang=lg)
        if args.room:
            rooms = [r for r in rooms if r["slug"] == args.room]

        for room in rooms:
            out_dir = TRIM_ROOT / room["slug"]
            out_dir.mkdir(parents=True, exist_ok=True)
            hp = out_dir / f'{room["stem"]}.html'
            pp = out_dir / room["pdf_name"]
            hp.write_text(render_html(room), encoding="utf-8")
            msg = f'Wrote {hp.relative_to(TRIM_ROOT)} ({len(room["pages"])} wall pages, 1 wall/page)'
            if args.pdf:
                print_pdf(hp, pp)
                msg += f" + {pp.name}"
            print(msg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
