#!/usr/bin/env python3
"""Single-source HTML & PDF builder for Unit 4 Bathroom Wainscot Rev R5 (Stage 1: Base Builder Plan EN & ES).

Usage:
    python3 plans/bathroom-wainscot/src/build_bathroom_wainscot.py [--no-pdf]

Reads ONLY:
    plans/bathroom-wainscot/src/data/bathroom-wainscot.json
    plans/bathroom-wainscot/src/data/bathroom-photos-b64.json

Outputs (100% self-contained static HTML with inline SVG & base64 data-URI site photos; zero scripts or outside files):
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html (& .pdf)
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html (& .pdf)
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent
PLAN_DIR = HERE.parent
DATA_JSON = HERE / "data" / "bathroom-wainscot.json"
PHOTOS_JSON = HERE / "data" / "bathroom-photos-b64.json"

sys.path.insert(0, str(HERE))
import svg_diagrams as svgd  # noqa: E402
from svg_diagrams import esc, tr  # noqa: E402

CHROME = os.environ.get("CHROME") or next(
    (
        c
        for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
        + [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chrome")]
        if c and Path(c).exists()
    ),
    "",
)

NBH = "\u2011"


def htxt(val: Any) -> str:
    """Format human text with non-breaking hyphens inside fractions and hyphenated measurements."""
    s = str(val if val is not None else "")
    s = re.sub(r"(\d)-(\d)", rf"\1{NBH}\2", s)
    s = re.sub(r"(\d)-(ft|oz|gang|bay|Bay|Narrow|Panel|Paneles|Angostos|Stage|Stick)", rf"\1{NBH}\2", s)
    s = re.sub(r"\b(15|16|18)-gauge\b", rf"\1{NBH}gauge", s)
    return esc(s)


CSS = """
@page { size: letter landscape; margin: 0.28in; }
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; background: #ffffff; color: #0f172a;
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
  font-size: 8.4pt; line-height: 1.22; font-variant-numeric: tabular-nums;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.sheet {
  width: 998px; height: 754px; padding: 2px 4px;
  display: flex; flex-direction: column; justify-content: space-between;
  page-break-after: always; break-after: page; overflow: hidden; position: relative;
  background: #ffffff;
}
.sheet:last-child { page-break-after: auto; break-after: auto; }
.hdr {
  display: flex; justify-content: space-between; align-items: center;
  background: #f1f6f3; border: 1.4px solid #b9cec2; border-radius: 5px;
  padding: 4px 10px; margin-bottom: 4px; flex-shrink: 0; gap: 10px;
}
.hdr-left { flex: 1; min-width: 0; }
.kicker {
  font-size: 8.1pt; font-weight: 800; letter-spacing: 0.02em; color: #1e3a2f;
}
.hdr-left h1 { margin: 1px 0 0 0; font-size: 10.2pt; line-height: 1.15; color: #0f172a; }
.hdr-right {
  text-align: right; font-size: 8.1pt; font-weight: 600; color: #334155; line-height: 1.18; flex-shrink: 0;
}
.sheet-badge {
  display: inline-block; background: #1e3a2f; color: #ffffff;
  font-weight: 800; font-size: 8.4pt; padding: 1px 8px; border-radius: 4px; margin-bottom: 1px;
}
.gate-bar {
  background: #fffbeb; border: 1.2px solid #e5b869; border-left: 5px solid #b45309;
  border-radius: 4px; padding: 3px 8px; font-size: 8.1pt; line-height: 1.17; margin-bottom: 4px; flex-shrink: 0;
}
.ok-bar {
  background: #ecfdf5; border: 1.2px solid #86efac; border-left: 5px solid #15803d;
  border-radius: 4px; padding: 3px 8px; font-size: 8.1pt; line-height: 1.17; margin-bottom: 4px; flex-shrink: 0;
}
.key-bar {
  background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #1e3a2f;
  border-radius: 4px; padding: 3px 6px; font-size: 8.05pt; line-height: 1.16; margin-bottom: 4px; flex-shrink: 0;
}
.body-row { display: flex; gap: 8px; flex: 1; min-height: 0; overflow: hidden; }
.body-col { display: flex; flex-direction: column; gap: 6px; flex: 1; min-height: 0; overflow: hidden; }
.card {
  border: 1.1px solid #cbd5e1; border-radius: 5px; background: #fafbfa;
  padding: 5px 7px; display: flex; flex-direction: column; min-height: 0; overflow: hidden;
}
.card h2 {
  margin: 0 0 3px 0; font-size: 8.85pt; color: #1e3a2f;
  border-bottom: 1.2px solid #dce3e8; padding-bottom: 2px; flex-shrink: 0;
}
.svg-wrap {
  display: flex; align-items: center; justify-content: center;
  background: #ffffff; border: 1px solid #dde3e7; border-radius: 4px;
  overflow: hidden; flex-shrink: 0;
}
.photo-row { display: flex; gap: 6px; flex-shrink: 0; margin-bottom: 4px; align-items: stretch; }
.photo-card {
  flex: 1; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px;
  padding: 4px; display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
}
.photo-card img {
  width: auto; max-width: 100%; height: 176px; object-fit: contain;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-cap { font-size: 8.05pt; color: #1e293b; font-weight: 700; margin-top: 3px; text-align: center; line-height: 1.13; }
.photo-feature {
  display: flex; gap: 7px; align-items: center; background: #ffffff;
  border: 1px solid #cbd5e1; border-radius: 4px; padding: 4px 6px; margin-bottom: 4px; flex-shrink: 0;
}
.photo-feature img {
  width: auto; height: 184px; object-fit: contain; flex-shrink: 0;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-feature-notes { flex: 1; min-width: 0; font-size: 8.05pt; line-height: 1.16; color: #1e293b; }
.photo-feature-notes .pf-title { font-weight: 800; color: #1e3a2f; margin-bottom: 2px; font-size: 8.2pt; }
.photo-feature-notes ul { margin: 0 0 0 14px; padding: 0; }
.photo-feature-notes li { margin-bottom: 2.5px; }
table.compact-tbl th, table.compact-tbl td { padding: 1.5px 4px; line-height: 1.14; font-size: 8.05pt; }
table { width: 100%; border-collapse: collapse; font-size: 8.15pt; }
th, td { border: 1px solid #cbd5e1; padding: 2.2px 4.5px; text-align: left; vertical-align: top; line-height: 1.16; }
th { background: #e8f0ec; font-weight: 800; color: #0f172a; font-size: 8.15pt; }
.num { font-variant-numeric: tabular-nums; }
.nowrap { white-space: nowrap; }
.pill {
  display: inline-block; padding: 0.5px 5px; border-radius: 3px; white-space: nowrap;
  font-weight: 800; font-size: 8.05pt;
}
.p-lock { background: #dcfce7; color: #14532d; border: 1px solid #86efac; }
.p-park { background: #e2e8f0; color: #1e293b; border: 1px solid #94a3b8; }
.p-open { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
.p-info { background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; font-weight: 700; }
ul.tight, ol.tight { margin: 2px 0 0 17px; padding: 0; font-size: 8.1pt; line-height: 1.18; }
ul.tight li, ol.tight li { margin-bottom: 2px; }
.note-box {
  border-radius: 4px; padding: 3.5px 6px; font-size: 8.05pt; line-height: 1.16; margin-top: 3px; flex-shrink: 0;
}
.nb-warn { background: #fef2f2; border: 1px solid #fecaca; border-left: 4px solid #dc2626; color: #7f1d1d; }
.nb-ok { background: #f0fdf4; border: 1px solid #bbf7d0; border-left: 4px solid #15803d; color: #14532d; }
.nb-open { background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #d97706; color: #78350f; }
.ftr {
  display: flex; justify-content: space-between; gap: 10px; white-space: nowrap;
  font-size: 8.05pt; font-weight: 600; color: #475569; border-top: 1px solid #cbd5e1;
  padding-top: 2px; margin-top: 3px; flex-shrink: 0;
}
"""


def sheet_wrap(sid: str, idx: int, total: int, kicker: str, title: str, right_sub: str, body_html: str, ftr_l: str, ftr_r: str, banner_html: str = "") -> str:
    return (
        f'<section class="sheet" data-sid="{esc(sid)}" data-title="{htxt(title)}">'
        f'<div class="hdr">'
        f'  <div class="hdr-left"><div class="kicker">{htxt(kicker)}</div><h1>{htxt(title)}</h1></div>'
        f'  <div class="hdr-right"><div class="sheet-badge">{esc(sid)} ({idx}/{total})</div><div>{htxt(right_sub)}</div></div>'
        f'</div>'
        f'{banner_html}'
        f'{body_html}'
        f'<div class="ftr"><span>{htxt(ftr_l)}</span><span>{htxt(ftr_r)}</span></div>'
        f'</section>\n'
    )


def build_builder_html(data: Dict[str, Any], photos: Dict[str, Any], lang: str) -> str:
    total = 9
    kicker = tr(
        lang,
        '1231 11TH AVENUE · UNIT 4 BATHROOM · 43" PRIMED PINE WAINSCOT (9-1/2" BASE) · BUILDER PLAN REV R5',
        '1231 11TH AVENUE · BAÑO UNIDAD 4 · LAMBRÍN DE PINO DE 43" (BASE 9-1/2") · PLAN CONSTRUCTIVO REV R5',
    )
    ftr_l = tr(
        lang,
        "1231 11th Ave Unit 4 Bathroom · Builder Plan Rev R5 (2026-12-08) · Staged Draft",
        "1231 11th Ave Baño Unidad 4 · Plan Constructivo Rev R5 (2026-12-08) · Borrador",
    )
    ftr_r = tr(
        lang,
        '9-1/2" Primed Solid Pine Base & 43" Wainscot',
        'Base de Pino Sólido de 9-1/2" y Lambrín de 43"',
    )
    sheets: List[str] = []

    # ---- BW-01: Room Key Plan + Open-Wall Hold Pointer + Terms + Locked/Parked/Open ----
    h1_ptr = data["open_wall_gate_h1"]["pointer_" + lang]
    tag_key = data["tag_key"][lang]

    def badge_html(kind: str) -> str:
        if kind == "locked":
            return f'<span class="pill p-lock">{esc(tr(lang, "LOCKED", "FIJO"))}</span>'
        if kind == "parked":
            return f'<span class="pill p-park">{esc(tr(lang, "PARKED", "EN ESPERA"))}</span>'
        return f'<span class="pill p-open">{esc(tr(lang, "OPEN", "ABIERTO"))}</span>'

    dec_rows = "".join(
        f'<tr><td style="width:15%;">{badge_html(r["badge_kind"])}</td>'
        f'<td><strong>{htxt(r["item_" + lang])}</strong> — {htxt(r["detail_" + lang])}</td></tr>'
        for r in data["decisions"]
    )
    bw01_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:544px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:550px;">{svgd.svg_key_plan(data, lang, 530, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <div class="key-bar">{htxt(tag_key)}</div>'
        f'      <h2>{htxt(tr(lang, "Owner Decisions: Locked, Parked & Open Field Checks", "Decisiones de Propietaria: Fijos, en Espera y Puntos Abiertos"))}</h2>'
        f'      <table class="compact-tbl"><tbody>{dec_rows}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-open"><strong>{htxt(tr(lang, "PRE-CUT FIELD WRITE-IN:", "REGISTRO EN OBRA ANTES DE CORTAR:"))}</strong> '
        f'{htxt(tr(lang, "West = ____ in. · East = ____ in. · South Clear Wood = ____ in. · Jamb to Bath Switch = ____ in. (at least 6-7/16\") · Hallway Outlet = ____ in.", "Oeste = ____ pulg. · Este = ____ pulg. · Madera Libre Sur = ____ pulg. · Jamba a Apagador = ____ pulg. (mínimo 6-7/16\") · Contacto Pasillo = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-01", 1, total, kicker,
            tr(lang, 'BW-01 — Room Key Plan, Terms & Locked 9-1/2" Pine vs. Parked and Open Decisions', 'BW-01 — Planta Llave, Términos y Decisiones Fijas de Pino 9-1/2" vs. en Espera y Abiertas'),
            tr(lang, "Staged Draft · Equal Scale", "Borrador · Escala Igual"),
            bw01_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{htxt(h1_ptr)}</strong></div>',
        )
    )

    # ---- BW-02: 7-Stage Chronological Order-of-Work Strip + 9-Item Materials Schedule ----
    bom_rows = "".join(
        f'<tr><td class="num nowrap"><strong>{htxt(m["code"])}</strong></td>'
        f'<td><strong>{htxt(m["item_" + lang])}</strong></td>'
        f'<td>{htxt(m["sku_" + lang])}</td>'
        f'<td class="num">{htxt(m["qty_" + lang])}</td>'
        f'<td><span class="pill p-info">{htxt(m["unit_" + lang])}</span></td></tr>'
        for m in data["materials_schedule"]
    )
    bw02_body = (
        '<div class="body-col">'
        f'  <div class="card" style="padding:4px 6px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:238px;">{svgd.svg_order_of_work_strip(data, lang, 966, 236)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1;">'
        f'    <h2>{htxt(tr(lang, "Primed Solid Pine Wainscot, Window/Door & Coatings Schedule — Verify On-Site Stock & Store Item Numbers After Plan Approval", "Programa de Materiales en Pino Sólido, Ventana/Puerta y Pintura — Verificar Existencia y Códigos Tras Aprobar el Plan"))}</h2>'
        '    <table class="compact-tbl"><thead><tr>'
        f'      <th style="width:4%;">#</th><th style="width:35%;">{htxt(tr(lang, "Material / Scope", "Material / Alcance"))}</th>'
        f'      <th style="width:30%;">{htxt(tr(lang, "Specification", "Especificación"))}</th>'
        f'      <th style="width:17%;">{htxt(tr(lang, "Quantity", "Cantidad"))}</th>'
        f'      <th style="width:14%;">{htxt(tr(lang, "Pack (Pending Approval)", "Unidad (Tras Aprobar)"))}</th>'
        f'    </tr></thead><tbody>{bom_rows}</tbody></table>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-02", 2, total, kicker,
            tr(lang, "BW-02 — Chronological 7-Stage Order of Work & Primed Solid Pine Materials Schedule", "BW-02 — Secuencia Cronológica de 7 Etapas y Programa de Materiales en Pino Sólido"),
            tr(lang, "7-Stage Sequence & Schedule", "Secuencia de 7 Etapas"),
            bw02_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-03: West Sink Wall Elevation (Assumed ~45-1/2" Span) + Uncropped West Wall Photos ----
    w_rows = [
        (tr(lang, "West Baseboard", "Base Oeste"), tr(lang, '0" – 45-3/8" (9-1/2" pine on 1/8" shims)', '0" – 45-3/8" (pino 9-1/2" sobre calzas 1/8")'), "1"),
        (tr(lang, "Stile 1 (Left)", "Montante 1 (Izq.)"), tr(lang, '0" – 2-1/2" (27-1/8" tall, nails to stud)', '0" – 2-1/2" (alto 27-1/8", clavado a poste)'), "3"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '2-1/2" – 14-1/4" (11-3/4" bay · 9-5/8"×25" sight)', '2-1/2" – 14-1/4" (vano 11-3/4" · 9-5/8"×25" libre)'), "9"),
        (tr(lang, "Stile 2", "Montante 2"), tr(lang, '14-1/4" – 16-3/4" (toe-nail 2-1/2" SS to rail & base)', '14-1/4" – 16-3/4" (clavar 2-1/2" a riel y base)'), "3"),
        (tr(lang, "Bay 2 (Center)", "Panel 2 (Centro)"), tr(lang, '16-3/4" – 28-5/8" (11-7/8" bay · 9-3/4"×25" sight)', '16-3/4" – 28-5/8" (vano 11-7/8" · 9-3/4"×25" libre)'), "10"),
        (tr(lang, "Stile 3", "Montante 3"), tr(lang, '28-5/8" – 31-1/8" (toe-nail 2-1/2" SS to rail & base)', '28-5/8" – 31-1/8" (clavar 2-1/2" a riel y base)'), "3"),
        (tr(lang, "Bay 3 (Right)", "Panel 3 (Der.)"), tr(lang, '31-1/8" – 42-7/8" (11-3/4" bay · 9-5/8"×25" sight)', '31-1/8" – 42-7/8" (vano 11-3/4" · 9-5/8"×25" libre)'), "11"),
        (tr(lang, "Stile 4 (At Tile)", "Montante 4 (Azulejo)"), tr(lang, '42-7/8" – 45-3/8" (plus 1/8" Frost silicone to 45-1/2")', '42-7/8" – 45-3/8" (más 1/8" silicona Frost a 45-1/2")'), "4"),
        (tr(lang, "Rail / Cap / Cove", "Riel / Nariz / Moldura"), tr(lang, '0" – 45-3/8" (43" AFF / 44-3/4" subfloor)', '0" – 45-3/8" (43" SNPT / 44-3/4" subpiso)'), "7, 8, 17"),
    ]
    w_tbl = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(a)}</strong></td><td class="num">{htxt(b)}</td><td class="num nowrap">{htxt(c)}</td></tr>'
        for a, b, c in w_rows
    )
    bw03_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_west_elevation(data, lang, 590, 540)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-row">'
        f'        <div class="photo-card"><img src="{photos["img_0792"]["data_uri"]}" alt="West sink wall photo"/><div class="photo-cap">{htxt(tr(lang, "Standing at doorway facing West (Dec 4): Sink stubs below; masked cabinet & sconces above", "Desde la puerta mirando al Oeste (4 dic): Tubos abajo; gabinete cubierto y luces arriba"))}</div></div>'
        f'        <div class="photo-card"><img src="{photos["img_0793"]["data_uri"]}" alt="West window and tub photo"/><div class="photo-cap">{htxt(tr(lang, "Standing at doorway facing NW (Dec 4): 43\" window stool, wet membrane & 22\" tub", "Desde la puerta mirando al NO (4 dic): Repisa de 43\", membrana roja y tina de 22\""))}</div></div>'
        '      </div>'
        f'      <h2>{htxt(tr(lang, "West Tape Stations (Assumed ~45-1/2\" Span — Verify)", "Estaciones Muro Oeste (Claro Asumido ~45-1/2\" — Verificar)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:27%;">{htxt(tr(lang, "Piece", "Pieza"))}</th><th>{htxt(tr(lang, "From 3/4\" South Casing Face (0\")", "Desde Cara 3/4\" Chambrana Sur (0\")"))}</th><th style="width:16%;">{htxt(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{w_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "FIELD CHECKS BEFORE DRYWALL FINISH & CUTTING:", "REVISIONES EN OBRA ANTES DE PASTA Y CORTE:"))}</strong> '
        f'{htxt(tr(lang, "Confirm recessed box in Dec 4 photo is removed for surface mirror cabinet (wood center 22-11/16\"); verify horizontal vanity GFCI (48\" AFF, plate top 49-3/8\" clearing 50\" mirror by 5/8\", x OPEN) & sconces per Electrical Plan; tape West clear span = ____ in.", "Confirmar retiro de caja empotrada (foto 4 dic) para botiquín superficial (centro madera 22-11/16\"); verificar contacto horizontal GFCI lavabo (48\" SNPT, tope placa 49-3/8\" libre 5/8\" bajo espejo 50\", posición ABIERTA) y luces con Plan Eléctrico; claro Oeste = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-03", 3, total, kicker,
            tr(lang, 'BW-03 — West Sink Wall Face-On Elevation (Drawn on Assumed ~45-1/2" Span — Verify in Field)', 'BW-03 — Alzado Frontal Muro Oeste Lavabo (Dibujado sobre Claro Asumido ~45-1/2" — Verificar en Obra)'),
            tr(lang, "West Wall · Equal Scale", "Muro Oeste · Escala Igual"),
            bw03_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{htxt(tr(lang, "WEST MEASUREMENT BOUNDARY & WINDOW SEALING:", "LÍMITE DE MEDICIÓN OESTE Y SELLADO DE VENTANA:"))}</strong> '
            f'{htxt(tr(lang, "Measured clear from the 3/4\" projecting face of the perpendicular South 1×6 (5-1/2\") door casing (0\") to the West 35\" shower tile bullnose edge (~45-1/2\", deducting 1/8\" Frost silicone joint to give 45-3/8\" wood). Cut and seal all 6 sides of 5-1/2\" pine window casing and 43\" wood stool twice before install.", "Medido libre desde la cara saliente de 3/4\" de la chambrana perpendicular Sur 1×6 (0\") hasta el bullnose Oeste a 35\" (~45-1/2\", restando 1/8\" de silicona Frost para dar 45-3/8\" de madera). Cortar y pre-sellar las 6 caras de chambrana 5-1/2\" y repisa 43\" con 2 manos antes de instalar."))}</div>',
        )
    )

    # ---- BW-04: East Toilet Wall Elevation (Assumed ~47-1/8" Span) + Uncropped East Wall Photo ----
    e_rows = [
        (tr(lang, "Tile Joint", "Junta Azulejo"), tr(lang, '0" – 1/8" (Frost 100% silicone movement joint)', '0" – 1/8" (junta de movimiento silicona Frost)'), "—"),
        (tr(lang, "East Baseboard", "Base Este"), tr(lang, '1/8" – 47-1/8" (47" wood · 9-1/2" pine on 1/8" shims)', '1/8" – 47-1/8" (47" madera · pino 9-1/2" y calzas)'), "1"),
        (tr(lang, "Stile 1 (At Tile)", "Montante 1 (Azulejo)"), tr(lang, '1/8" – 2-5/8" (27-1/8" tall, nails to East furring)', '1/8" – 2-5/8" (alto 27-1/8", clavado a tiras Este)'), "5"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×25" sight)', '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×25" libre)'), "12"),
        (tr(lang, "Stile 2", "Montante 2"), tr(lang, '14-11/16" – 17-3/16" (toe-nail 2-1/2" SS to rail & base)', '14-11/16" – 17-3/16" (clavar 2-1/2" a riel y base)'), "5"),
        (tr(lang, "Bay 2 (Toilet)", "Panel 2 (Inodoro)"), tr(lang, '17-3/16" – 29-5/16" (12-1/8" · 10"×25" sight)', '17-3/16" – 29-5/16" (12-1/8" · 10"×25" libre)'), "13"),
        (tr(lang, "Stile 3", "Montante 3"), tr(lang, '29-5/16" – 31-13/16" (toe-nail 2-1/2" SS to rail & base)', '29-5/16" – 31-13/16" (clavar 2-1/2" a riel y base)'), "6"),
        (tr(lang, "Bay 3 (Right)", "Panel 3 (Der.)"), tr(lang, '31-13/16" – 43-7/8" (12-1/16" · toilet GFCI ~38-7/16")', '31-13/16" – 43-7/8" (12-1/16" · GFCI a ~38-7/16")'), "14"),
        (tr(lang, "Stile 4 (Corner)", "Montante 4 (Esquina)"), tr(lang, '43-7/8" – 47-1/8" (3-1/4" Option A: 2-1/2" + 3/4")', '43-7/8" – 47-1/8" (3-1/4" Opción A: 2-1/2" + 3/4")'), "2"),
        (tr(lang, "Rail / Cap / Cove", "Riel / Nariz / Moldura"), tr(lang, 'Rail & cap 47" (to 47-1/8") · cove 46-1/4" (to 46-3/8")', 'Riel y nariz 47" (a 47-1/8") · moldura 46-1/4" (a 46-3/8")'), "7, 2, 17"),
    ]
    e_tbl = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(a)}</strong></td><td class="num">{htxt(b)}</td><td class="num nowrap">{htxt(c)}</td></tr>'
        for a, b, c in e_rows
    )
    bw04_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_east_elevation(data, lang, 590, 540)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-feature">'
        f'        <img src="{photos["img_0794"]["data_uri"]}" alt="East toilet wall photo"/>'
        '        <div class="photo-feature-notes">'
        f'          <div class="pf-title">{htxt(tr(lang, "Standing at West wall facing East (Dec 4):", "Desde el muro Oeste mirando al Este (4 dic):"))}</div>'
        '          <ul>'
        f'            <li>{htxt(tr(lang, "Left (pink membrane): Wet shower zone stopping at 35\" seam.", "Izquierda (membrana rosa): Zona húmeda hasta la junta de 35\"."))}</li>'
        f'            <li>{htxt(tr(lang, "Right (green drywall): ~47-1/8\" East dry wall over 1-5/8\" furring.", "Derecha (tablaroca verde): Muro seco Este (~47-1/8\") sobre tiras 1-5/8\"."))}</li>'
        f'            <li>{htxt(tr(lang, "Lower right: Parked toilet zone & open toilet GFCI cutout.", "Abajo derecha: Zona de inodoro en espera y recorte GFCI abierto."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{htxt(tr(lang, "East Tape Stations (Assumed ~47-1/8\" Span — Verify)", "Estaciones Muro Este (Claro Asumido ~47-1/8\" — Verificar)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:27%;">{htxt(tr(lang, "Piece", "Pieza"))}</th><th>{htxt(tr(lang, "From 35\" Tile Edge (0\")", "Desde Azulejo a 35\" (0\")"))}</th><th style="width:16%;">{htxt(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{e_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "TOILET GFCI HEIGHT & ORIENTATION (OPEN — SPEC LISTS 13\" AFF):", "ALTURA Y ORIENTACIÓN GFCI INODORO (ABIERTO — ESPEC. 13\" SNPT):"))}</strong> '
        f'{htxt(tr(lang, "Recommended: mount horizontal at 15-1/2\" AFF center in Bay 3 (~38-7/16\" from 35\" tile, over 36\" from tub rim; plate bottom at 14-1/8\" clears 10-11/16\" bead by 3-7/16\"), or horizontal at existing 13\" AFF spec height (plate bottom at 11-5/8\", clearing bead by 15/16\") with flush box extender (CEC 314.20). East = ____ in.", "Recomendado: montar horizontal a 15-1/2\" SNPT en Panel 3 (~38-7/16\" desde 35\", a más de 36\" de la tina; base de placa a 14-1/8\" libra por 3-7/16\" el junquillo de 10-11/16\"), o horizontal en los 13\" SNPT actuales (base de placa a 11-5/8\", libre 15/16\") con extensor a ras (CEC 314.20). Este = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-04", 4, total, kicker,
            tr(lang, 'BW-04 — East Toilet Wall Face-On Elevation (Drawn on Assumed ~47-1/8" Span Over 1-5/8" Furring — Verify)', 'BW-04 — Alzado Frontal Muro Este Inodoro (Sobre Claro Asumido ~47-1/8" y Tiras de 1-5/8" — Verificar)'),
            tr(lang, "East Wall · Equal Scale", "Muro Este · Escala Igual"),
            bw04_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{htxt(tr(lang, "EAST 1-5/8\" FURRING (#9 × 3\" SCREWS), 2-1/2\" STAINLESS NAILS & CORNER:", "ENGROSADO ESTE DE 1-5/8\" (TORNILLOS #9 × 3\"), CLAVOS INOX DE 2-1/2\" Y ESQUINA:"))}</strong> '
            f'{htxt(tr(lang, "1-5/8\" solid-wood furring (#9 × 3\" structural screws into every 2×4 stud) + 1/2\" drywall leaves 9-7/8\" drain center to drywall and 9-1/8\" to 3/4\" pine (16-1/2\" tank clearance PARKED). Drive 2-1/2\" 15- or 16-gauge stainless nails into the screwed furring (1-1/4\" bite). East corner stile is 3-1/4\" from Stick 2.", "Tiras de madera de 1-5/8\" (tornillos #9 × 3\" en cada poste 2×4) + tablaroca 1/2\" dejan 9-7/8\" del drenaje a tablaroca y 9-1/8\" al pino 3/4\" (tanque de 16-1/2\" EN ESPERA). Clavar inox 2-1/2\" calibre 15 o 16 a las tiras (agarre 1-1/4\"). Montante esquina Este mide 3-1/4\" del Tramo 2."))}</div>',
        )
    )

    # ---- BW-05: South Entry Wall Elevation (Assumed ~32-5/8" Pier) + Uncropped South Wall Photo ----
    s_rows = [
        (tr(lang, "East Overlap", "Espesor Este"), tr(lang, '0" – 3/4" (occupied by 3/4" East base, corner stile & rail)', '0" – 3/4" (ocupado por espesor Este de 3/4")'), "—"),
        (tr(lang, "South Baseboard", "Base Sur"), tr(lang, '3/4" – 32-5/8" (31-7/8" wood · 9-1/2" pine on 1/8" shims)', '3/4" – 32-5/8" (31-7/8" madera · pino 9-1/2" y calzas)'), "2"),
        (tr(lang, "Stile 1 (Corner)", "Montante 1 (Esquina)"), tr(lang, '3/4" – 3-1/4" (2-1/2" visible face, butts East stile)', '3/4" – 3-1/4" (cara visible 2-1/2", topa montante Este)'), "4"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×25" sight)', '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×25" libre)'), "15"),
        (tr(lang, "Stile 2 (2-Bay)", "Montante 2 (2 Paneles)"), tr(lang, '15-7/16" – 17-15/16" (center stile when clear wood 28"+)', '15-7/16" – 17-15/16" (montante central si claro es 28"+)'), "4"),
        (tr(lang, "Bay 2 (2-Bay)", "Panel 2 (2 Paneles)"), tr(lang, '17-15/16" – 30-1/8" (12-3/16" · 10-1/16"×25" sight)', '17-15/16" – 30-1/8" (12-3/16" · 10-1/16"×25" libre)'), "16"),
        (tr(lang, "Stile 3 (Casing)", "Montante 3 (Marco)"), tr(lang, '30-1/8" – 32-5/8" (butts 5-1/2" pine door casing)', '30-1/8" – 32-5/8" (topa chambrana 5-1/2" de puerta)'), "5"),
        (tr(lang, "Rail / Cap / Cove", "Riel / Nariz / Moldura"), tr(lang, 'Rail 31-7/8" · cap 31-1/8" (from 1-1/2") · coped cove 31-7/8"', 'Riel 31-7/8" · nariz 31-1/8" (desde 1-1/2") · moldura 31-7/8"'), "8, 8, 18"),
        (tr(lang, "28\" Outward Door", "Puerta 28\" Afuera"), tr(lang, '28" × 1-3/8" outward (West hinges, East latch, 5-1/2" casing)', '28" × 1-3/8" afuera (bisagras Oeste, chapa Este, marco 5-1/2")'), tr(lang, "Verify", "Verificar")),
    ]
    s_tbl = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(a)}</strong></td><td class="num">{htxt(b)}</td><td class="num nowrap">{htxt(c)}</td></tr>'
        for a, b, c in s_rows
    )
    bw05_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_south_elevation(data, lang, 590, 540)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-feature">'
        f'        <img src="{photos["img_0795"]["data_uri"]}" alt="South entry wall photo"/>'
        '        <div class="photo-feature-notes">'
        f'          <div class="pf-title">{htxt(tr(lang, "Standing inside facing South doorway (Dec 4):", "Desde el interior mirando al Sur y puerta (4 dic):"))}</div>'
        '          <ul>'
        f'            <li>{htxt(tr(lang, "Right opening: Bare 28\" outward door jamb before 5-1/2\" pine casing.", "Derecha: Marco de puerta 28\" hacia afuera antes de chambrana 5-1/2\"."))}</li>'
        f'            <li>{htxt(tr(lang, "Center-left at 48\": 2-gang bath switch box near bare East jamb.", "Centro-izquierda a 48\": Apagador doble cerca de jamba Este."))}</li>'
        f'            <li>{htxt(tr(lang, "Hallway side of pier: Horizontal outlet mounts in 9-1/2\" hallway base.", "Lado pasillo: Contacto horizontal va en rodapié 9-1/2\" del pasillo."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{htxt(tr(lang, "South Pier Stations (Assumed ~32-5/8\" Bare / ~31-7/8\" Clear)", "Estaciones Mocheta Sur (~32-5/8\" Esquina / ~31-7/8\" Libre)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:28%;">{htxt(tr(lang, "Piece", "Pieza"))}</th><th>{htxt(tr(lang, "From Bare SE Drywall Corner (0\")", "Desde Esquina SE en Tablaroca (0\")"))}</th><th style="width:16%;">{htxt(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{s_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "SWITCH PLATE MARGIN (AT LEAST 6-7/16\") & HALLWAY OUTLET:", "MARGEN DE PLACA (MÍNIMO 6-7/16\") Y CONTACTO DE PASILLO:"))}</strong> '
        f'{htxt(tr(lang, "Tape bare East jamb to 2-gang bath switch box = ____ in.: keep at least 6-7/16\" (6-3/16\" tight minimum = 5-1/2\" casing + 3/16\" reveal + 1/2\" plate overhang, plus 1/4\" margin). Tape hallway horizontal baseboard outlet = ____ in. (clear of bath switch cavity).", "Medir jamba Este al borde de caja del apagador doble = ____ pulg.: dejar al menos 6-7/16\" (6-3/16\" mínimo estricto = 5-1/2\" marco + 3/16\" retiro + 1/2\" vuelo de placa, más 1/4\" margen). Medir contacto en rodapié de pasillo = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-05", 5, total, kicker,
            tr(lang, 'BW-05 — South Entry Wall Face-On Elevation (Drawn on Assumed ~32-5/8" Pier + 28" Door — Verify)', 'BW-05 — Alzado Frontal Muro Sur de Entrada (Sobre Mocheta Asumida ~32-5/8" + Puerta 28" — Verificar)'),
            tr(lang, "South Wall · Equal Scale", "Muro Sur · Escala Igual"),
            bw05_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{htxt(tr(lang, "CLOSED SOUTH CLEAR-SPAN RULE (ONE DATUM = CLEAR WOOD SPAN):", "REGLA CERRADA DE CLARO EN MOCHETA SUR (UN SOLO DATO = MADERA LIBRE):"))}</strong> '
            f'{htxt(tr(lang, "Set 3/4\" East corner stile and 5-1/2\" (1×6) East door casing first, then tape clear wood span (= bare SE corner minus 3/4\"): 28\" or wider clear wood uses 2-Bay Layout (drawn at ~31-7/8\" clear); under 28\" clear wood is OPEN between Option 1-Bay (recommended) and Option 2-Narrow (Sheet BW-06).", "Instalar primero montante Este de esquina (3/4\") y chambrana Este de 5-1/2\", y medir la madera libre (= esquina SE menos 3/4\"): 28\" o más libres usa 2 Paneles (dibujado en ~31-7/8\"); menos de 28\" libres queda ABIERTO entre Opción 1 Panel (recomendada) y Opción 2 Angostos (Hoja BW-06)."))}</div>',
        )
    )

    # ---- BW-06: South Pier Alternates + Inside SE Corner Plan View ----
    bw06_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:524px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_south_pier_alternates(data, lang, 510, 530)}</div>'
        f'    <div class="note-box nb-open">{htxt(tr(lang, "OPEN OWNER CHOICE IF CLEAR WOOD MEASURES UNDER 28\": Confirm Option 1-Bay (recommended: clear − 5\", saves 1 stile) vs. Option 2-Narrow ((clear − 7-1/2\") ÷ 2, portrait rhythm).", "DECISIÓN ABIERTA SI EL CLARO MIDE MENOS DE 28\": Confirmar Opción 1 Panel (recomendada: claro − 5\", ahorra 1 montante) vs. Opción 2 Angostos ((claro − 7-1/2\") ÷ 2, ritmo vertical)."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_se_corner_plan(data, lang, 445, 530)}</div>'
        f'    <div class="note-box nb-ok">{htxt(tr(lang, "RECOMMENDED (OPTION A): Rip 3-1/4\" × 27-1/8\" East corner stile from Stick 2 offcut so both East and South corner stiles show a full 2-1/2\" face.", "RECOMENDADO (OPCIÓN A): Cortar montante Este de esquina de 3-1/4\" × 27-1/8\" del sobrante del Tramo 2 para que ambas caras visibles midan 2-1/2\"."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-06", 6, total, kicker,
            tr(lang, 'BW-06 — South Pier 28" Clear-Wood Rule & Inside Southeast Corner 3/4" Overlap Closure', 'BW-06 — Regla de 28" en Mocheta Sur y Cierre de Esquina Interior Sureste en Pino de 3/4"'),
            tr(lang, "Alternates & Corner Closure", "Alternativas y Esquina SE"),
            bw06_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-07: Floor-to-Cap Wall Section + Enlarged Typical Bay Detail ----
    bw07_body = (
        '<div class="body-row">'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:536px;">{svgd.svg_wall_section_43(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-ok">{htxt(tr(lang, "DUAL HEIGHT DATUM (+1-3/4\" BUILD-UP DATUM, VERIFY): 0\" AFF = laid floor tile; 43\" cap AFF = 44-3/4\" above bare subfloor; 22\" tub rim AFF = 23-3/4\" subfloor.", "DOBLE REFERENCIA DE ALTURA (+1-3/4\" DE PISO, VERIFICAR): 0\" SNPT = loseta instalada; tapa 43\" SNPT = 44-3/4\" sobre subpiso; tina 22\" SNPT = 23-3/4\" subpiso."))}</div>'
        '  </div>'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:536px;">{svgd.svg_typical_bay_detail(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-warn">{htxt(tr(lang, "FASTENING SCHEDULE: 2-1/2\" 15- or 16-gauge SS nails on base, rail & stile toe-nails; 2\" SS nails at 12\" O.C. on cap; 1-1/2\" 18-gauge SS brads on beads & cove.", "PROGRAMA DE CLAVADO: Inox 2-1/2\" cal. 15 o 16 en base, riel y montantes; inox 2\" cada 12\" en nariz; clavillos inox 1-1/2\" cal. 18 en junquillos y moldura."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-07", 7, total, kicker,
            tr(lang, 'BW-07 — Floor-to-Cap 43" Section (9-1/2" Pine Base & Stainless Fastening) & Sight-Opening Detail', 'BW-07 — Corte de Piso a Tapa 43" (Base Pino 9-1/2" y Clavado Inoxidable) y Detalle de Paño Libre'),
            tr(lang, "Wall Section & Bay Math", "Corte de Muro y Paño Libre"),
            bw07_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-08: Four Cap-End Terminations + Wood-to-Tile 1/8" Silicone Joint ----
    bw08_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:556px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:538px;">{svgd.svg_four_cap_terminations(data, lang, 540, 530)}</div>'
        f'    <div class="note-box nb-ok">{htxt(tr(lang, "TOLERANCES & LEAD-SAFE PREP: 3/16\" uniform jamb reveal · 1/8\" door slab gap · EPA RRP wet/HEPA dust control on pre-1978 painted surfaces.", "TOLERANCIAS Y REGLA EPA RRP: Retiro uniforme 3/16\" en marcos · holgura 1/8\" en puerta · control húmedo/HEPA EPA RRP en pintura pre-1978."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:538px;">{svgd.svg_wood_to_tile_joint(data, lang, 410, 530)}</div>'
        f'    <div class="note-box nb-warn">{htxt(tr(lang, "FINISHING ORDER: Fill nail holes, sand flush, spot-prime & caulk wood seams first, apply 2 coats alkyd trim enamel, cure, pull floor shims, and apply 100% silicone last.", "ORDEN DE ACABADO: Resanar clavos, lijar, sellar y aplicar acrílico en madera primero, dar 2 manos de esmalte alquídico, curar, retirar calzas y aplicar silicona 100% al final."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-08", 8, total, kicker,
            tr(lang, 'BW-08 — Four Cap-End Termination Details & 35" Pine-to-Tile 1/8" Silicone Movement Joint', 'BW-08 — Cuatro Remates de Tapa Superior y Junta de Movimiento Pino-Azulejo de 1/8" a 35"'),
            tr(lang, "Terminations & Tile Joint", "Remates y Junta Húmeda"),
            bw08_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-09: Proportional 18-Stick x 96" Cut-Yield Map + Kerf-Verified Table ----
    sk_rows = [
        ("1", tr(lang, '9-1/2"×96" Pine Base', 'Base Pino 9-1/2"×96"'), tr(lang, '47" East + 45-3/8" West', '47" Este + 45-3/8" Oeste'), '2-7/8"'),
        ("2", tr(lang, '9-1/2"×96" Base + Rips', 'Base 9-1/2" + Tiras'), tr(lang, '31-7/8" South + corner & East cap', '31-7/8" Sur + esquina y nariz Este'), '63-1/2"'),
        ("3–5", tr(lang, '3× 1×3×96" Stiles', '3× Montantes 1×3×96"'), tr(lang, '9 × 27-1/8" (3 per stick)', '9 × 27-1/8" (3 por tramo)'), tr(lang, '13-3/4" each', '13-3/4" c/u')),
        ("6", tr(lang, '1× 1×3×96" Stiles', '1× Montantes 1×3×96"'), tr(lang, '27-1/8" East Stile 3 + 2 Spares', '27-1/8" Montante E 3 + 2 Repuestos'), '13-3/4"'),
        ("7", tr(lang, '1×6×96" Top Rail', 'Riel Pino 1×6×96"'), tr(lang, '47" East + 45-3/8" West', '47" Este + 45-3/8" Oeste'), '2-7/8"'),
        ("8", tr(lang, '1×6×96" Rail + Caps', 'Riel 1×6 + 2 Tiras Nariz'), tr(lang, '31-7/8" South + 45-3/8" W & 31-1/8" S caps', '31-7/8" Sur + narices O 45-3/8" y S 31-1/8"'), '63-1/2"'),
        ("9, 11", tr(lang, '2× West Side Beads', '2× Junquillos Oeste Lat.'), tr(lang, 'Each: 2×27-1/8" + 2×11-3/4"', 'Cada uno: 2×27-1/8" + 2×11-3/4"'), tr(lang, '17-1/4" each', '17-1/4" c/u')),
        ("10", tr(lang, '1× West Center Bead', '1× Junquillo Oeste Centro'), '2×27-1/8" + 2×11-7/8"', '17"'),
        ("12, 14", tr(lang, '2× East Side Beads', '2× Junquillos Este Lat.'), tr(lang, 'Each: 2×27-1/8" + 2×12-1/16"', 'Cada uno: 2×27-1/8" + 2×12-1/16"'), tr(lang, '16-5/8" each', '16-5/8" c/u')),
        ("13", tr(lang, '1× East Center Bead', '1× Junquillo Este Centro'), '2×27-1/8" + 2×12-1/8"', '16-1/2"'),
        ("15–16", tr(lang, '2× South Bay Beads', '2× Junquillos Sur'), tr(lang, '2-Bay: 2×27-1/8" + 2×12-3/16"', '2 Paneles: 2×27-1/8" + 2×12-3/16"'), tr(lang, '16-3/8" each', '16-3/8" c/u')),
        ("17", tr(lang, '1× Pine Under-Cap Cove', '1× Moldura Bajo Tapa'), tr(lang, '46-1/4" East + 45-3/8" West', '46-1/4" Este + 45-3/8" Oeste'), '3-5/8"'),
        ("18", tr(lang, '1× Pine Under-Cap Cove', '1× Moldura Bajo Tapa'), tr(lang, '32-5/8" blank (coped to 31-7/8" South)', '32-5/8" corte (copada a 31-7/8" Sur)'), '62-3/4"'),
    ]
    sk_tbl = "".join(
        f'<tr><td class="num nowrap"><strong>{htxt(a)}</strong></td><td>{htxt(b)}</td><td class="num">{htxt(c)}</td><td class="num nowrap">{htxt(d)}</td></tr>'
        for a, b, c, d in sk_rows
    )
    bw09_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:622px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:554px;">{svgd.svg_18_stick_cut_map(data, lang, 610, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <h2>{htxt(tr(lang, "18-Stick Saw Summary (Assumed Spans — Recompute From Tapes)", "Resumen de 18 Tramos de 96\" (Ajustar a Medidas con Cinta)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:13%;">{htxt(tr(lang, "Stick", "Tramo"))}</th><th style="width:30%;">{htxt(tr(lang, "Profile", "Perfil"))}</th><th>{htxt(tr(lang, "Cuts", "Cortes"))}</th><th style="width:18%;">{htxt(tr(lang, "Offcut", "Sobra"))}</th></tr></thead><tbody>{sk_tbl}</tbody></table>'
        '      <ul class="tight" style="margin-top:4px;">'
        f'        <li><strong>{htxt(tr(lang, "1/2\" Reference Trim + 1/8\" Kerf:", "Escuadrado 1/2\" + Sangría 1/8\":"))}</strong> {htxt(tr(lang, "Square-trim 1/2\" off the factory reference end first (95-1/2\" usable per 96\" stick).", "Escuadrar primero 1/2\" en la punta de referencia de fábrica (95-1/2\" útiles por tramo)."))}</li>'
        f'        <li><strong>{htxt(tr(lang, "Corner & Two-Strip Cap Rips:", "Esquina y Dos Tiras de Nariz:"))}</strong> {htxt(tr(lang, "Stick 2 (63-1/2\" × 9-1/2\" offcut) rips 3-1/4\" × 27-1/8\" East corner stile + 47\" × 1-1/2\" East cap. Stick 8 (63-1/2\" × 5-1/2\" offcut) rips lengthwise into two 1-1/2\" strips: 45-3/8\" West cap (Strip 1) + 31-1/8\" South cap (Strip 2).", "Sobrante Tramo 2 (63-1/2\"×9-1/2\") da montante esquina Este (3-1/4\"×27-1/8\") y nariz Este (47\"×1-1/2\"). Sobrante Tramo 8 (63-1/2\"×5-1/2\") se corta a lo largo en dos tiras de 1-1/2\": nariz Oeste 45-3/8\" (Tira 1) y nariz Sur 31-1/8\" (Tira 2)."))}</li>'
        '      </ul>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "HOLD CUTTING UNTIL 3 TAPES PASS:", "PAUSA DE CORTE HASTA 3 MEDIDAS EN OBRA:"))}</strong> '
        f'{htxt(tr(lang, "Adjust cuts to taped clear spans; brush 2 coats shellac or oil sealer on every fresh cut end before nailing.", "Ajustar cortes a los 3 claros medidos; aplicar 2 manos de goma laca o aceite en cada corte nuevo antes de clavar."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-09", 9, total, kicker,
            tr(lang, 'BW-09 — At the Mitre Saw: Proportional 18-Stick × 96" Primed Solid Pine Cut-Yield Map', 'BW-09 — En la Ingletadora: Mapa Proporcional de 18 Tramos × 96" en Pino Sólido Imprimado'),
            tr(lang, "18-Stick Saw Map", "Mapa de 18 Tramos"),
            bw09_body, ftr_l, ftr_r,
        )
    )

    doc_title = data["titles"]["builder"][lang]
    return f'<!DOCTYPE html>\n<html lang="{lang}">\n<head><meta charset="utf-8"><title>{esc(doc_title)}</title><style>{CSS}</style></head>\n<body>\n' + "".join(sheets) + "</body></html>\n"


def print_pdf(html_path: Path, pdf_path: Path) -> None:
    if not CHROME:
        raise SystemExit("Google Chrome not found.")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                "--no-pdf-header-footer",
                f"--user-data-dir={td}/profile",
                f"--print-to-pdf={pdf_path}",
                html_path.as_uri(),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        )


def main() -> int:
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    photos = json.loads(PHOTOS_JSON.read_text(encoding="utf-8"))
    want_pdf = "--no-pdf" not in sys.argv

    targets = [
        ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html", build_builder_html(data, photos, "en")),
        ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html", build_builder_html(data, photos, "es")),
    ]
    for fname, content in targets:
        hp = PLAN_DIR / fname
        hp.write_text(content, encoding="utf-8")
        print(f"Wrote {hp.name} ({hp.stat().st_size:,} bytes)")
        if want_pdf:
            pp = hp.with_suffix(".pdf")
            print_pdf(hp, pp)
            print(f"Printed {pp.name} ({pp.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
