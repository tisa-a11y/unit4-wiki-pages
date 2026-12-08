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

CSS = """
@page { size: letter landscape; margin: 0.28in; }
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; background: #ffffff; color: #0f172a;
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
  font-size: 8.4pt; line-height: 1.22;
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
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 8.1pt; font-weight: 800; letter-spacing: 0.02em; color: #1e3a2f;
}
.hdr-left h1 { margin: 1px 0 0 0; font-size: 10.3pt; line-height: 1.15; color: #0f172a; }
.hdr-right {
  text-align: right; font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 8.1pt; color: #334155; line-height: 1.18; flex-shrink: 0;
}
.sheet-badge {
  display: inline-block; background: #1e3a2f; color: #ffffff;
  font-weight: 800; font-size: 8.4pt; padding: 1px 8px; border-radius: 4px; margin-bottom: 1px;
}
.gate-bar {
  background: #fffbeb; border: 1.2px solid #e5b869; border-left: 5px solid #b45309;
  border-radius: 4px; padding: 3px 8px; font-size: 8.15pt; line-height: 1.18; margin-bottom: 4px; flex-shrink: 0;
}
.ok-bar {
  background: #ecfdf5; border: 1.2px solid #86efac; border-left: 5px solid #15803d;
  border-radius: 4px; padding: 3px 8px; font-size: 8.15pt; line-height: 1.18; margin-bottom: 4px; flex-shrink: 0;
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
  margin: 0 0 3px 0; font-size: 8.9pt; color: #1e3a2f;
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
  width: auto; max-width: 100%; height: 184px; object-fit: contain;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-cap { font-size: 8.05pt; color: #1e293b; font-weight: 700; margin-top: 3px; text-align: center; line-height: 1.13; }
.photo-feature {
  display: flex; gap: 7px; align-items: center; background: #ffffff;
  border: 1px solid #cbd5e1; border-radius: 4px; padding: 4px 6px; margin-bottom: 4px; flex-shrink: 0;
}
.photo-feature img {
  width: auto; height: 200px; object-fit: contain; flex-shrink: 0;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-feature-notes { flex: 1; min-width: 0; font-size: 8.05pt; line-height: 1.16; color: #1e293b; }
.photo-feature-notes .pf-title { font-weight: 800; color: #1e3a2f; margin-bottom: 2px; font-size: 8.2pt; }
.photo-feature-notes ul { margin: 0 0 0 14px; padding: 0; }
.photo-feature-notes li { margin-bottom: 2.5px; }
table.compact-tbl th, table.compact-tbl td { padding: 1.5px 4px; line-height: 1.13; font-size: 8.05pt; }
table { width: 100%; border-collapse: collapse; font-size: 8.15pt; }
th, td { border: 1px solid #cbd5e1; padding: 2.2px 4.5px; text-align: left; vertical-align: top; line-height: 1.16; }
th { background: #e8f0ec; font-weight: 800; color: #0f172a; font-size: 8.15pt; }
.mono { font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace; font-size: 8.1pt; }
.pill {
  display: inline-block; padding: 0.5px 5px; border-radius: 3px; white-space: nowrap;
  font-weight: 800; font-size: 8.05pt; font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
}
.p-lock { background: #dcfce7; color: #14532d; border: 1px solid #86efac; }
.p-park { background: #e2e8f0; color: #1e293b; border: 1px solid #94a3b8; }
.p-open { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
.p-info { background: #e0f2fe; color: #075985; border: 1px solid #7dd3fc; }
ul.tight, ol.tight { margin: 2px 0 0 17px; padding: 0; font-size: 8.15pt; line-height: 1.19; }
ul.tight li, ol.tight li { margin-bottom: 2px; }
.note-box {
  border-radius: 4px; padding: 3.5px 6px; font-size: 8.1pt; line-height: 1.17; margin-top: 3px; flex-shrink: 0;
}
.nb-warn { background: #fef2f2; border: 1px solid #fecaca; border-left: 4px solid #dc2626; color: #7f1d1d; }
.nb-ok { background: #f0fdf4; border: 1px solid #bbf7d0; border-left: 4px solid #15803d; color: #14532d; }
.nb-open { background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #d97706; color: #78350f; }
.ftr {
  display: flex; justify-content: space-between; gap: 10px;
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 8.05pt; color: #475569; border-top: 1px solid #cbd5e1;
  padding-top: 2px; margin-top: 3px; flex-shrink: 0;
}
"""


def sheet_wrap(sid: str, idx: int, total: int, kicker: str, title: str, right_sub: str, body_html: str, ftr_l: str, ftr_r: str, banner_html: str = "") -> str:
    return (
        f'<section class="sheet" data-sid="{esc(sid)}" data-title="{esc(title)}">'
        f'<div class="hdr">'
        f'  <div class="hdr-left"><div class="kicker">{esc(kicker)}</div><h1>{esc(title)}</h1></div>'
        f'  <div class="hdr-right"><div class="sheet-badge">{esc(sid)} ({idx}/{total})</div><div>{esc(right_sub)}</div></div>'
        f'</div>'
        f'{banner_html}'
        f'{body_html}'
        f'<div class="ftr"><span>{esc(ftr_l)}</span><span>{esc(ftr_r)}</span></div>'
        f'</section>\n'
    )


def build_builder_html(data: Dict[str, Any], photos: Dict[str, Any], lang: str) -> str:
    total = 9
    kicker = tr(
        lang,
        '1231 11TH AVENUE · UNIT 4 BATHROOM · 43" PRIMED PINE WAINSCOT (9-1/2" BASE) · BUILDER PLAN REV R5',
        '1231 11TH AVENUE · BAÑO UNIDAD 4 · LAMBRÍN PINO 43" (BASE 9-1/2") · PLAN CONSTRUCTIVO REV R5',
    )
    ftr_l = tr(
        lang,
        "1231 11th Ave Unit 4 Bathroom · Builder Plan Rev R5 (2026-12-07) · Staged Draft",
        "1231 11th Ave Baño Unidad 4 · Plan Constructivo Rev R5 (2026-12-07) · Borrador",
    )
    ftr_r = tr(
        lang,
        '9-1/2" Pine Base · 27-1/8" Stiles · #8167 Pine Bead · No Crown · Zero MDF',
        'Base Pino 9-1/2" · Montantes 27-1/8" · Pino #8167 · Sin Cornisa · Cero MDF',
    )
    sheets: List[str] = []

    # ---- BW-01: Room Key Plan + 1-Line Open-Wall Hold Pointer + Tag Key + Locked/Parked/Open ----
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
        f'<td><strong>{esc(r["item_" + lang])}</strong> — {esc(r["detail_" + lang])}</td></tr>'
        for r in data["decisions"]
    )
    bw01_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:544px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:552px;">{svgd.svg_key_plan(data, lang, 530, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <div class="key-bar">{esc(tag_key)}</div>'
        f'      <h2>{esc(tr(lang, "Owner Decisions: Locked, Parked & Open Field Checks", "Decisiones de Propietaria: Fijos, en Espera y Puntos Abiertos"))}</h2>'
        f'      <table class="compact-tbl"><tbody>{dec_rows}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-open"><strong>{esc(tr(lang, "PRE-CUT FIELD WRITE-IN:", "REGISTRO EN OBRA ANTES DE CORTAR:"))}</strong> '
        f'{esc(tr(lang, "West = ____ in. · East = ____ in. · South = ____ in. · Jamb-to-BSW Box = ____ in. (need >= 6-3/16\") · Hall H1 = ____ in.", "Oeste = ____ pulg. · Este = ____ pulg. · Sur = ____ pulg. · Jamba a Caja BSW = ____ pulg. (req. >= 6-3/16\") · H1 Pasillo = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-01", 1, total, kicker,
            tr(lang, 'BW-01 — Room Key Plan, Tag Key & Locked 9-1/2" Pine vs. Parked / Open Decisions', 'BW-01 — Planta Llave, Clave de Etiquetas y Decisiones Fijas Pino 9-1/2" vs. Abiertas'),
            tr(lang, "Staged Draft · Equal Scale", "Borrador · Escala Igual"),
            bw01_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{esc(h1_ptr)}</strong></div>',
        )
    )

    # ---- BW-02: 7-Stage Chronological Order-of-Work Strip + Unpriced 9-Item Materials Schedule ----
    bom_rows = "".join(
        f'<tr><td class="mono"><strong>{esc(m["code"])}</strong></td>'
        f'<td><strong>{esc(m["item_" + lang])}</strong></td>'
        f'<td>{esc(m["sku_" + lang])}</td>'
        f'<td class="mono">{esc(m["qty_" + lang])}</td>'
        f'<td><span class="pill p-open">{esc(m["status_" + lang])}</span></td></tr>'
        for m in data["materials_schedule"]
    )
    bw02_body = (
        '<div class="body-col">'
        f'  <div class="card" style="padding:4px 6px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:238px;">{svgd.svg_order_of_work_strip(data, lang, 966, 236)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1;">'
        f'    <h2>{esc(tr(lang, "Unpriced Primed Solid Pine Wainscot, Window/Door & Coatings Schedule (Stock & Item # Checked After Plan Approval)", "Programa de Materiales sin Precios — Lambrín de Pino Sólido, Ventana/Puerta y Pintura (Verificar Tras Aprobar Plan)"))}</h2>'
        '    <table class="compact-tbl"><thead><tr>'
        f'      <th style="width:4%;">#</th><th style="width:36%;">{esc(tr(lang, "Material / Scope", "Material / Alcance"))}</th>'
        f'      <th style="width:27%;">{esc(tr(lang, "Specification", "Especificación"))}</th>'
        f'      <th style="width:16%;">{esc(tr(lang, "Quantity", "Cantidad"))}</th>'
        f'      <th style="width:17%;">{esc(tr(lang, "Stock / Item Gate", "Estado de Compra"))}</th>'
        f'    </tr></thead><tbody>{bom_rows}</tbody></table>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-02", 2, total, kicker,
            tr(lang, "BW-02 — Chronological 7-Stage Order of Work & Unpriced Primed Solid Pine Materials Schedule", "BW-02 — Secuencia Cronológica de 7 Etapas y Lista de Materiales en Pino Sólido sin Precios"),
            tr(lang, "7-Stage Sequence & Takeoff", "Secuencia de 7 Etapas"),
            bw02_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-03: West Sink Wall Elevation (Assumed ~45-1/2" Span) + Uncropped West Wall Photos ----
    w_rows = [
        (tr(lang, "W-Base", "Base-O"), tr(lang, '0" – 45-3/8" (9-1/2" pine on 1/8" shims)', '0" – 45-3/8" (pino 9-1/2" sobre calzas 1/8")'), "#01"),
        ("W-S1", '0" – 2-1/2" (27-1/8" H)', "#03"),
        ("B1", tr(lang, '2-1/2" – 14-1/4" (11-3/4" bay · 9-5/8"×25" sight)', '2-1/2" – 14-1/4" (vano 11-3/4" · 9-5/8"×25" libre)'), "#09"),
        ("W-S2", tr(lang, '14-1/4" – 16-3/4" (under B19 left edge)', '14-1/4" – 16-3/4" (bajo borde izq. de B19)'), "#03"),
        ("B2", tr(lang, '16-3/4" – 28-5/8" (11-7/8" bay · 9-3/4"×25" sight)', '16-3/4" – 28-5/8" (vano 11-7/8" · 9-3/4"×25" libre)'), "#10"),
        ("W-S3", tr(lang, '28-5/8" – 31-1/8" (under B19 right edge)', '28-5/8" – 31-1/8" (bajo borde der. de B19)'), "#03"),
        ("B3", tr(lang, '31-1/8" – 42-7/8" (11-3/4" bay · 9-5/8"×25" sight)', '31-1/8" – 42-7/8" (vano 11-3/4" · 9-5/8"×25" libre)'), "#11"),
        ("W-S4", tr(lang, '42-7/8" – 45-3/8" (+ 1/8" #5077 joint to 45-1/2")', '42-7/8" – 45-3/8" (+ junta 1/8" #5077 a 45-1/2")'), "#04"),
        (tr(lang, "Rail+Cap", "Riel+Tapa"), tr(lang, '0" – 45-3/8" (36-3/4"–43" AFF / 44-3/4" subfloor)', '0" – 45-3/8" (36-3/4"–43" SNPT / 44-3/4" subpiso)'), "#07,#17"),
    ]
    w_tbl = "".join(f'<tr><td><strong>{esc(a)}</strong></td><td class="mono">{esc(b)}</td><td class="mono">{esc(c)}</td></tr>' for a, b, c in w_rows)
    bw03_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_west_elevation(data, lang, 590, 540)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-row">'
        f'        <div class="photo-card"><img src="{photos["img_0792"]["data_uri"]}" alt="West sink wall photo"/><div class="photo-cap">{esc(tr(lang, "Standing at doorway facing West (Dec 4): Sink stubs below; masked cabinet & sconces above", "Desde la puerta mirando al Oeste (4 dic): Tubos abajo; gabinete cubierto y luces arriba"))}</div></div>'
        f'        <div class="photo-card"><img src="{photos["img_0793"]["data_uri"]}" alt="West window and tub photo"/><div class="photo-cap">{esc(tr(lang, "Standing at doorway facing NW (Dec 4): 43\" window stool, wet membrane & 22\" tub", "Desde la puerta mirando al NO (4 dic): Repisa 43\", membrana roja y tina de 22\""))}</div></div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "West Tape Stations (Assumed ~45-1/2\" Span — Verify)", "Estaciones Muro Oeste (Claro Asumido ~45-1/2\" — Verificar)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "From 3/4\" South Casing Face (0\")", "Desde Cara 3/4\" Chambrana Sur (0\")"))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{w_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "FIELD CHECKS BEFORE DRYWALL FINISH & CUTTING:", "REVISIONES EN OBRA ANTES DE PASTA Y CORTE:"))}</strong> '
        f'{esc(tr(lang, "Confirm recessed box in Dec 4 photo is removed for surface B19; verify V1 & B20-L/R stations per Electrical Plan; tape clear span from 3/4\" South door-casing face to 35\" tile stop = ____ in. (settles ~45-1/2\" vs 47-1/8\" key-plan run).", "Confirmar retiro de caja empotrada (foto 4 dic) para B19 superficial; verificar V1 y B20-L/R con Plan Eléctrico; medir claro desde cara 3/4\" de chambrana Sur al tope de azulejo 35\" = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-03", 3, total, kicker,
            tr(lang, 'BW-03 — West Sink Wall Face-On Elevation (Drawn on Assumed ~45-1/2" Span — Verify in Field)', 'BW-03 — Alzado Frontal Muro Oeste Lavabo (Dibujado sobre Claro Asumido ~45-1/2" — Verificar en Obra)'),
            tr(lang, "West Wall · Equal Scale", "Muro Oeste · Escala Igual"),
            bw03_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{esc(tr(lang, "WEST MEASUREMENT BOUNDARY & WINDOW SEALING:", "LÍMITE DE MEDICIÓN OESTE Y SELLADO DE VENTANA:"))}</strong> '
            f'{esc(tr(lang, "Measured clear from the 3/4\" projecting face of the perpendicular South 1×6 (5-1/2\") door casing (0\") to the West 35\" shower tile bullnose edge (~45-1/2\", deducting 1/8\" silicone joint -> 45-3/8\" wood). Seal all faces, backs & cut ends of 5-1/2\" pine window casing and 43\" wood stool twice before install.", "Medido libre desde el canto saliente de 3/4\" de la chambrana perpendicular Sur 1×6 (0\") hasta el bullnose Oeste a 35\" (~45-1/2\", restando 1/8\" de silicona -> 45-3/8\" madera). Pre-sellar todas las caras, reversos y cantos de chambrana 5-1/2\" y repisa 43\" con 2 manos antes de instalar."))}</div>',
        )
    )

    # ---- BW-04: East Toilet Wall Elevation (Assumed ~47-1/8" Span) + Uncropped East Wall Photo ----
    e_rows = [
        (tr(lang, "Joint", "Junta"), tr(lang, '0" – 1/8" (y=35"–35-1/8" · #5077 Frost silicone)', '0" – 1/8" (y=35"–35-1/8" · silicona #5077 Frost)'), "—"),
        (tr(lang, "E-Base", "Base-E"), tr(lang, '1/8" – 47-1/8" (47" wood · 9-1/2" pine on shims)', '1/8" – 47-1/8" (47" madera · pino 9-1/2" + calzas)'), "#01"),
        ("E-S1", '1/8" – 2-5/8" (y=35-1/8"–37-5/8")', "#05"),
        ("B1", tr(lang, '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×25" sight)', '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×25" libre)'), "#12"),
        ("E-S2", '14-11/16" – 17-3/16" (y=49-11/16"–52-3/16")', "#05"),
        ("B2", tr(lang, '17-3/16" – 29-5/16" (12-1/8" WC · 10"×25" sight)', '17-3/16" – 29-5/16" (12-1/8" WC · 10"×25" libre)'), "#13"),
        ("E-S3", '29-5/16" – 31-13/16" (y=64-5/16"–66-13/16")', "#06"),
        ("B3", tr(lang, '31-13/16" – 43-7/8" (12-1/16" · T1 @ 15-1/2" AFF)', '31-13/16" – 43-7/8" (12-1/16" · T1 a 15-1/2" SNPT)'), "#14"),
        ("E-S4", tr(lang, '43-7/8" – 47-1/8" (3-1/4" Option A: 2-1/2" + 3/4")', '43-7/8" – 47-1/8" (3-1/4" Opción A: 2-1/2" + 3/4")'), "#02"),
        (tr(lang, "Rail+Cap", "Riel+Tapa"), tr(lang, '1/8" – 47-1/8" (47" wood · 43" AFF / 44-3/4" sub.)', '1/8" – 47-1/8" (47" madera · 43" SNPT / 44-3/4" sub.)'), "#07,#17"),
    ]
    e_tbl = "".join(f'<tr><td><strong>{esc(a)}</strong></td><td class="mono">{esc(b)}</td><td class="mono">{esc(c)}</td></tr>' for a, b, c in e_rows)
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
        f'          <div class="pf-title">{esc(tr(lang, "Standing at West wall facing East (Dec 4):", "Desde el muro Oeste mirando al Este (4 dic):"))}</div>'
        '          <ul>'
        f'            <li>{esc(tr(lang, "Left (pink membrane): Wet shower zone stopping at 35\" seam.", "Izq. (membrana rosa): Zona húmeda que termina en la junta de 35\"."))}</li>'
        f'            <li>{esc(tr(lang, "Right (green drywall): ~47-1/8\" East dry wall over 1-5/8\" furring.", "Der. (tablaroca verde): Muro seco Este (~47-1/8\") sobre tiras 1-5/8\"."))}</li>'
        f'            <li>{esc(tr(lang, "Lower right: Parked toilet zone & open T1 GFCI cutout.", "Abajo der.: Zona de inodoro en espera y recorte abierto para T1."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "East Tape Stations (Assumed ~47-1/8\" Span — Verify)", "Estaciones Muro Este (Claro Asumido ~47-1/8\" — Verificar)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "From 35\" Tile Edge (Room y)", "Desde Tope 35\" (y del Cuarto)"))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{e_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "T1 COVER-PLATE CLEARANCE & FLUSH BOX (OPEN / VERIFY):", "HOLGURA DE PLACA T1 Y CAJA A RAS (ABIERTO / VERIFICAR):"))}</strong> '
        f'{esc(tr(lang, "Set T1 (> 36\" horizontally from tub rim) at 15-1/2\" AFF center (or horizontal in panel) so a 4-1/2\" plate bottom at 13-1/4\" clears the 10-11/16\" lower bead by 2-9/16\" (older 13\" height assumed a 7-1/4\" base). Use listed flush box extender (CEC 314.20). East Span = ____ in.", "Ubicar T1 (a más de 36\" horizontales del borde de la tina) a 15-1/2\" SNPT al centro (o horizontal en el paño) para que la placa de 4-1/2\" libre por 2-9/16\" el junquillo inferior de 10-11/16\" (la cota previa de 13\" asumía base de 7-1/4\"). Usar extensor a ras (CEC 314.20). Claro Este = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-04", 4, total, kicker,
            tr(lang, 'BW-04 — East Toilet Wall Face-On Elevation (Drawn on Assumed ~47-1/8" Span Over 1-5/8" Furring — Verify)', 'BW-04 — Alzado Frontal Muro Este Inodoro (Sobre Claro Asumido ~47-1/8" y Tiras de 1-5/8" — Verificar)'),
            tr(lang, "East Wall · Equal Scale", "Muro Este · Escala Igual"),
            bw04_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{esc(tr(lang, "EAST 1-5/8\" FURRING, 3-1/2\" STAINLESS NAILS & SE CORNER:", "ENGROSADO ESTE DE 1-5/8\", CLAVOS INOX DE 3-1/2\" Y ESQUINA SE:"))}</strong> '
            f'{esc(tr(lang, "1-5/8\" furring converts 12\" bare drain to 10\" finished toilet rough-in (toilet pull/reset on HOLD). Drive 3-1/2\" 15/16 ga stainless finish nails through furring into 2×4 studs. E-S4 (3-1/4\" from #02 offcut) leaves 2-1/2\" visible on East and 3/4\" behind South S-S1.", "El engrosado de 1-5/8\" convierte el drenaje de 12\" a 10\" terminado (retiro de WC en ESPERA). Usar clavos inox cal. 15/16 de 3-1/2\" pasando el engrosado hasta los postes 2×4. E-S4 (3-1/4\" del sobrante #02) deja 2-1/2\" visibles al Este y 3/4\" tras S-S1."))}</div>',
        )
    )

    # ---- BW-05: South Entry Wall Elevation (Assumed ~32-5/8" Pier) + Uncropped South Wall Photo ----
    s_rows = [
        (tr(lang, "E-Edge", "Canto-E"), tr(lang, '0" – 3/4" (occupied by East E-Base / E-S4 / E-Rail)', '0" – 3/4" (ocupado por espesor Este E-Base / E-S4 / Riel)'), "—"),
        (tr(lang, "S-Base", "Base-S"), tr(lang, '3/4" – 32-5/8" (31-7/8" wood · 9-1/2" pine on shims)', '3/4" – 32-5/8" (31-7/8" madera · pino 9-1/2" + calzas)'), "#02"),
        ("S-S1", tr(lang, '3/4" – 3-1/4" (2-1/2" visible face, butts E-S4)', '3/4" – 3-1/4" (cara visible 2-1/2", topa E-S4)'), "#04"),
        ("B1", tr(lang, '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×25" sight)', '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×25" libre)'), "#15"),
        ("S-S2*", tr(lang, '15-7/16" – 17-15/16" (omit in 1-bay alternate)', '15-7/16" – 17-15/16" (omitir en alternativa 1-tab)'), "#04"),
        ("B2*", tr(lang, '17-15/16" – 30-1/8" (or 21-3/8" single bay)', '17-15/16" – 30-1/8" (o 21-3/8" en 1 tablero)'), "#16"),
        ("S-S3", tr(lang, '30-1/8" – 32-5/8" (butts 5-1/2" pine door casing)', '30-1/8" – 32-5/8" (topa chambrana 5-1/2" de puerta)'), "#05"),
        (tr(lang, "Rail+Cap", "Riel+Tapa"), tr(lang, '3/4" – 32-5/8" (31-7/8" rail · 32-5/8" coped cove)', '3/4" – 32-5/8" (riel 31-7/8" · moldura copada 32-5/8")'), "#08,#18"),
        (tr(lang, "Door", "Puerta"), tr(lang, '28" × 1-3/8" outward (W hinges, E latch, 5-1/2" casing)', '28" × 1-3/8" afuera (bis. O, chapa E, marco 5-1/2")'), tr(lang, "Verify", "Verif.")),
    ]
    s_tbl = "".join(f'<tr><td><strong>{esc(a)}</strong></td><td class="mono">{esc(b)}</td><td class="mono">{esc(c)}</td></tr>' for a, b, c in s_rows)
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
        f'          <div class="pf-title">{esc(tr(lang, "Standing inside facing South doorway (Dec 4):", "Desde el interior mirando al Sur / puerta (4 dic):"))}</div>'
        '          <ul>'
        f'            <li>{esc(tr(lang, "Right opening: Bare 28\" outward door jamb before 5-1/2\" pine casing.", "Der.: Marco de puerta 28\" hacia afuera antes de chambrana 5-1/2\"."))}</li>'
        f'            <li>{esc(tr(lang, "Center-left @ 48\": BSW 2-gang switch box close to bare East jamb.", "Centro-izq. 48\": Caja doble BSW cerca de la jamba Este sin marco."))}</li>'
        f'            <li>{esc(tr(lang, "Hallway side of pier: Horizontal H1 mounts in 9-1/2\" hallway base.", "Lado pasillo: Contacto horizontal H1 va en rodapié 9-1/2\" del pasillo."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "South Pier Stations (Assumed ~32-5/8\" — See BW-06)", "Estaciones Mocheta Sur (Asumido ~32-5/8\" — Ver BW-06)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "From Bare SE Drywall Corner (0\")", "Desde Esquina SE en Tablaroca (0\")"))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{s_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "BSW PLATE OVERHANG (>= 6-3/16\") & HALLWAY H1 CHECK:", "VUELO DE PLACA BSW (>= 6-3/16\") Y CONTACTO H1 PASILLO:"))}</strong> '
        f'{esc(tr(lang, "Tape bare East jamb to BSW box edge = ____ in. Need >= 6-3/16\" (5-1/2\" 1×6 casing + 3/16\" jamb reveal + 1/2\" 2-gang switch-plate overhang past box edge). Also tape Hallway H1 horizontal baseboard station = ____ in. (clear of BSW).", "Medir jamba Este sin marco al borde de caja BSW = ____ pulg. Se requiere >= 6-3/16\" (5-1/2\" de chambrana 1×6 + 3/16\" de retiro en jamba + 1/2\" que sobresale la placa doble más allá de la caja). Medir H1 en pasillo = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-05", 5, total, kicker,
            tr(lang, 'BW-05 — South Entry Wall Face-On Elevation (Drawn on Assumed ~32-5/8" Pier + 28" Door — Verify)', 'BW-05 — Alzado Frontal Muro Sur de Entrada (Sobre Mocheta Asumida ~32-5/8" + Puerta 28" — Verificar)'),
            tr(lang, "South Wall · Equal Scale", "Muro Sur · Escala Igual"),
            bw05_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{esc(tr(lang, "OPEN SOUTH PIER CLEAR-SPAN GATE (MEASURED TO OUTSIDE OF 5-1/2\" DOOR CASING):", "COMPUERTA ABIERTA DE CLARO EN MOCHETA SUR (MEDIDO AL EXTERIOR DE CHAMBRANA 5-1/2\"):"))}</strong> '
            f'{esc(tr(lang, "Set East corner stile E-S4 (3/4\" thick) and 5-1/2\" (1×6) East door casing first, then tape clear wood span between them: ~31-7/8\" gives 2 bays; ~24-1/2\"–26-3/8\" gives 1 bay (see Sheet BW-06).", "Instalar primero montante Este E-S4 (3/4\" espesor) y chambrana Este de 5-1/2\" (1×6), y medir el claro libre entre ambos: ~31-7/8\" da 2 tableros; ~24-1/2\"–26-3/8\" da 1 tablero (ver Hoja BW-06)."))}</div>',
        )
    )

    # ---- BW-06: South Pier Alternates + Inside SE Corner Plan View ----
    bw06_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:524px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_south_pier_alternates(data, lang, 510, 530)}</div>'
        f'    <div class="note-box nb-open">{esc(tr(lang, "OPEN OWNER CHECK: Confirm 2-Bay vs. 1-Bay once clear South wood span (____ in.) is taped between E-S4 and 5-1/2\" door casing.", "CONFIRMAR CON PROPIETARIA: Elegir 2 vs. 1 tablero al medir el claro real (____ pulg.) entre E-S4 y chambrana 5-1/2\"."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_se_corner_plan(data, lang, 445, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "RECOMMENDED (OPTION A): Rip 3-1/4\" × 27-1/8\" E-S4 from Stick #02 offcut so both East and South corner stiles show a full 2-1/2\" face.", "RECOMENDADO (OPCIÓN A): Cortar E-S4 de 3-1/4\" × 27-1/8\" del sobrante #02 para que ambas caras visibles en esquina midan 2-1/2\"."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-06", 6, total, kicker,
            tr(lang, 'BW-06 — South Pier Alternates (~32-5/8" vs. ~27-1/8") & Inside SE Corner 3/4" Overlap Closure', 'BW-06 — Alternativas de Mocheta Sur (~32-5/8" vs. ~27-1/8") y Cierre de Esquina Interior SE en Pino 3/4"'),
            tr(lang, "Alternates & Corner Closure", "Alternativas y Esquina SE"),
            bw06_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-07: Floor-to-Cap Wall Section + Enlarged Typical Bay Detail ----
    bw07_body = (
        '<div class="body-row">'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:536px;">{svgd.svg_wall_section_43(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "DUAL DATUM (AFF vs. SUBFLOOR +1-3/4\" REF, VERIFY): 0\" AFF = laid floor tile; 43\" cap AFF = 44-3/4\" subfloor; 22\" tub rim AFF = 23-3/4\" subfloor.", "DOBLE NIVEL (SNPT vs. SUBPISO +1-3/4\" REF, VERIFICAR): 0\" SNPT = loseta instalada; tapa 43\" SNPT = 44-3/4\" subpiso; tina 22\" SNPT = 23-3/4\" subpiso."))}</div>'
        '  </div>'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:536px;">{svgd.svg_typical_bay_detail(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-warn">{esc(tr(lang, "STOCK & FASTENER RULE: Buy true 9-1/2\" × 3/4\" pine base (not 9-1/4\" 1×10). Nail base/rail/stiles into studs with 15/16 ga SS nails (no glue needed).", "COMPRA Y CLAVADO: Usar base pino 9-1/2\" × 3/4\" real (no 1×10 de 9-1/4\"). Clavar base/riel/montantes a postes con inox 15/16 ga (sin adhesivo obligatorio)."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-07", 7, total, kicker,
            tr(lang, 'BW-07 — Floor-to-Cap 43" Section (9-1/2" Pine Base & Stud Fastening) & #8167 Sight-Opening Detail', 'BW-07 — Corte Piso a Tapa 43" (Base Pino 9-1/2" y Clavado a Postes) y Detalle de Paño Libre (#8167)'),
            tr(lang, "Wall Section & Bay Math", "Corte de Muro y Moldura"),
            bw07_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-08: Four Cap-End Terminations + Wood-to-Tile 1/8" Silicone Joint ----
    bw08_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:556px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:538px;">{svgd.svg_four_cap_terminations(data, lang, 540, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "TOLERANCES & LEAD-SAFE PREP: 3/16\" uniform jamb reveal · 1/8\" door slab gap · EPA RRP wet/HEPA dust control on pre-1978 painted surfaces.", "TOLERANCIAS Y REGLA RRP: Retiro uniforme 3/16\" en marcos · holgura 1/8\" en puerta · control húmedo/HEPA EPA RRP en pintura pre-1978."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:538px;">{svgd.svg_wood_to_tile_joint(data, lang, 410, 530)}</div>'
        f'    <div class="note-box nb-warn">{esc(tr(lang, "COATINGS CHEMISTRY: Never apply 100% silicone under paint. Paintable acrylic caulk -> 2 coats alkyd enamel -> 100% silicone last.", "QUÍMICA DE PINTURA: Nunca aplicar silicona 100% bajo pintura. Acrílico pintable -> 2 manos esmalte alquídico -> silicona 100% al final."))}</div>'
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
        ("#01", tr(lang, '9-1/2"×96" Pine Base', 'Base Pino 9-1/2"×96"'), '47" E + 45-3/8" O' if lang == "es" else '47" E + 45-3/8" W', '2-7/8"'),
        ("#02", tr(lang, '9-1/2"×96" Base+Rips', 'Base Pino 9-1/2"+Tiras'), tr(lang, '31-7/8" S + 3-1/4" E-S4 + E cap', '31-7/8" S + E-S4 3-1/4" + nariz E'), '63-1/2"'),
        ("#03–#05", tr(lang, '3× 1×3×96" Stiles', '3× Montantes 1×3×96"'), tr(lang, '9 × 27-1/8" (3 per stick)', '9 × 27-1/8" (3 por tramo)'), tr(lang, '13-3/4" ea', '13-3/4" c/u')),
        ("#06", tr(lang, '1× 1×3×96" Stiles', '1× Montantes 1×3×96"'), tr(lang, '1 × 27-1/8" (E-S3) + 2 Spares', '1 × 27-1/8" (E-S3) + 2 Repuestos'), '13-3/4"'),
        ("#07", tr(lang, '1×6×96" Top Rail', 'Riel Pino 1×6×96"'), '47" E + 45-3/8" O' if lang == "es" else '47" E + 45-3/8" W', '2-7/8"'),
        ("#08", tr(lang, '1×6×96" Rail+Caps', 'Riel Pino 1×6+Narices'), tr(lang, '31-7/8" S + W & S 1-1/2" caps', '31-7/8" S + narices O y S 1-1/2"'), '63-1/2"'),
        ("#09,#11", tr(lang, '2× #8167 W Side Beads', '2× #8167 Lat. Oeste'), tr(lang, 'Each: 2×27-1/8" + 2×11-3/4"', 'Cada uno: 2×27-1/8" + 2×11-3/4"'), tr(lang, '17-1/4" ea', '17-1/4" c/u')),
        ("#10", tr(lang, '1× #8167 W Ctr Bead', '1× #8167 Centro Oeste'), '2×27-1/8" + 2×11-7/8"', '17"'),
        ("#12,#14", tr(lang, '2× #8167 E Side Beads', '2× #8167 Lat. Este'), tr(lang, 'Each: 2×27-1/8" + 2×12-1/16"', 'Cada uno: 2×27-1/8" + 2×12-1/16"'), tr(lang, '16-5/8" ea', '16-5/8" c/u')),
        ("#13", tr(lang, '1× #8167 E Ctr Bead', '1× #8167 Centro Este'), '2×27-1/8" + 2×12-1/8"', '16-1/2"'),
        ("#15–#16", tr(lang, '2× #8167 S Beads*', '2× #8167 Sur*'), tr(lang, '2-Bay: 2×27-1/8" + 2×12-3/16"', '2-Tab: 2×27-1/8" + 2×12-3/16"'), tr(lang, '16-3/8" ea', '16-3/8" c/u')),
        ("#17–#18", tr(lang, '2× #8167 Cap Cove', '2× #8167 Bajo Tapa'), '47" E + 45-3/8" / 32-5/8" S', '2-7/8"/62-3/4"'),
    ]
    sk_tbl = "".join(
        f'<tr><td class="mono"><strong>{esc(a)}</strong></td><td>{esc(b)}</td><td class="mono">{esc(c)}</td><td class="mono">{esc(d)}</td></tr>'
        for a, b, c, d in sk_rows
    )
    bw09_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:622px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:554px;">{svgd.svg_18_stick_cut_map(data, lang, 610, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <h2>{esc(tr(lang, "18-Stick Saw Summary (Assumed Spans — Recompute From Tapes)", "Resumen de 18 Tramos de 96\" (Ajustar a Medidas con Cinta)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Stick", "Tramo"))}</th><th>{esc(tr(lang, "Stock", "Perfil"))}</th><th>{esc(tr(lang, "Cuts", "Cortes"))}</th><th>{esc(tr(lang, "Offcut", "Sobra"))}</th></tr></thead><tbody>{sk_tbl}</tbody></table>'
        '      <ul class="tight" style="margin-top:5px;">'
        f'        <li><strong>{esc(tr(lang, "1/2\" End Trim + 1/8\" Kerf:", "Escuadrado 1/2\" + Sangría 1/8\":"))}</strong> {esc(tr(lang, "Square-trim 1/2\" off each factory end first; never divide total linear feet by 8.", "Cortar 1/2\" de fábrica primero; nunca dividir pies lineales entre 8."))}</li>'
        f'        <li><strong>{esc(tr(lang, "Option A Corner & Cap Rips:", "Opción A y Tiras de Nariz:"))}</strong> {esc(tr(lang, "Stick #02 63-1/2\" offcut rips 3-1/4\" × 27-1/8\" E-S4 + 47\" E cap; Stick #08 63-1/2\" offcut rips 45-3/8\" W + 31-7/8\" S caps.", "Sobrante 63-1/2\" de #02 da E-S4 (3-1/4\"×27-1/8\") y nariz E (47\"); sobrante de #08 da narices O (45-3/8\") y S (31-7/8\")."))}</li>'
        '      </ul>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "HOLD CUTTING UNTIL 3 TAPES PASS:", "PAUSA DE CORTE HASTA 3 MEDIDAS EN OBRA:"))}</strong> '
        f'{esc(tr(lang, "Adjust cuts to taped clear spans; brush 2 coats shellac/oil sealer on all fresh cut ends before nailing.", "Ajustar cortes a los 3 claros medidos; aplicar 2 manos de goma laca o aceite en todo corte nuevo antes de clavar."))}</div>'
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
