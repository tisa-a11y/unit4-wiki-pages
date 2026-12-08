#!/usr/bin/env python3
"""Single-source HTML & PDF builder for Unit 4 Bathroom Wainscot Rev R5 (Builder Plan + DIY Guide, EN & ES).

Usage:
    python3 plans/bathroom-wainscot/src/build_bathroom_wainscot.py [--pdf]

Reads ONLY:
    plans/bathroom-wainscot/src/data/bathroom-wainscot.json
    plans/bathroom-wainscot/src/data/bathroom-photos-b64.json

Outputs (100% self-contained static HTML with inline SVG & base64 data-URI site photos):
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html (& .pdf)
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html (& .pdf)
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN.html (& .pdf)
    plans/bathroom-wainscot/Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES.html (& .pdf)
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
  font-size: 8.5pt; line-height: 1.24;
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
  font-size: 8.2pt; font-weight: 800; letter-spacing: 0.02em; color: #1e3a2f;
}
.hdr-left h1 { margin: 1px 0 0 0; font-size: 10.6pt; line-height: 1.15; color: #0f172a; }
.hdr-right {
  text-align: right; font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 8.2pt; color: #334155; line-height: 1.2; flex-shrink: 0;
}
.sheet-badge {
  display: inline-block; background: #1e3a2f; color: #ffffff;
  font-weight: 800; font-size: 8.5pt; padding: 1px 8px; border-radius: 4px; margin-bottom: 1px;
}
.gate-bar {
  background: #fffbeb; border: 1.2px solid #e5b869; border-left: 5px solid #b45309;
  border-radius: 4px; padding: 3px 8px; font-size: 8.2pt; line-height: 1.2; margin-bottom: 4px; flex-shrink: 0;
}
.ok-bar {
  background: #ecfdf5; border: 1.2px solid #86efac; border-left: 5px solid #15803d;
  border-radius: 4px; padding: 3px 8px; font-size: 8.2pt; line-height: 1.2; margin-bottom: 4px; flex-shrink: 0;
}
.body-row { display: flex; gap: 8px; flex: 1; min-height: 0; overflow: hidden; }
.body-col { display: flex; flex-direction: column; gap: 6px; flex: 1; min-height: 0; overflow: hidden; }
.card {
  border: 1.1px solid #cbd5e1; border-radius: 5px; background: #fafbfa;
  padding: 5px 7px; display: flex; flex-direction: column; min-height: 0; overflow: hidden;
}
.card h2 {
  margin: 0 0 3px 0; font-size: 9.0pt; color: #1e3a2f;
  border-bottom: 1.2px solid #dce3e8; padding-bottom: 2px; flex-shrink: 0;
}
.card h3 { margin: 3px 0 2px 0; font-size: 8.5pt; color: #0f172a; flex-shrink: 0; }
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
  width: auto; max-width: 100%; height: 192px; object-fit: contain;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-cap { font-size: 8.05pt; color: #1e293b; font-weight: 700; margin-top: 3px; text-align: center; line-height: 1.14; }
.photo-feature {
  display: flex; gap: 7px; align-items: center; background: #ffffff;
  border: 1px solid #cbd5e1; border-radius: 4px; padding: 4px 6px; margin-bottom: 4px; flex-shrink: 0;
}
.photo-feature img {
  width: auto; height: 212px; object-fit: contain; flex-shrink: 0;
  border-radius: 3px; border: 1px solid #e2e8f0; display: block; background: #f8fafc;
}
.photo-feature-notes { flex: 1; min-width: 0; font-size: 8.1pt; line-height: 1.18; color: #1e293b; }
.photo-feature-notes .pf-title { font-weight: 800; color: #1e3a2f; margin-bottom: 3px; font-size: 8.3pt; }
.photo-feature-notes ul { margin: 0 0 0 14px; padding: 0; }
.photo-feature-notes li { margin-bottom: 3px; }
table.compact-tbl th, table.compact-tbl td { padding: 1.6px 4px; line-height: 1.13; font-size: 8.05pt; }
table { width: 100%; border-collapse: collapse; font-size: 8.2pt; }
th, td { border: 1px solid #cbd5e1; padding: 2.5px 4.5px; text-align: left; vertical-align: top; line-height: 1.18; }
th { background: #e8f0ec; font-weight: 800; color: #0f172a; font-size: 8.2pt; }
.mono { font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace; font-size: 8.2pt; }
.pill {
  display: inline-block; padding: 0.5px 5px; border-radius: 3px; white-space: nowrap;
  font-weight: 800; font-size: 8.1pt; font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
}
.p-lock { background: #dcfce7; color: #14532d; border: 1px solid #86efac; }
.p-open { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
.p-hold { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
.p-info { background: #e0f2fe; color: #075985; border: 1px solid #7dd3fc; }
ul.tight, ol.tight { margin: 2px 0 0 17px; padding: 0; font-size: 8.25pt; line-height: 1.22; }
ul.tight li, ol.tight li { margin-bottom: 2.5px; }
.note-box {
  border-radius: 4px; padding: 4px 6px; font-size: 8.2pt; line-height: 1.2; margin-top: 3px; flex-shrink: 0;
}
.nb-warn { background: #fef2f2; border: 1px solid #fecaca; border-left: 4px solid #dc2626; color: #7f1d1d; }
.nb-ok { background: #f0fdf4; border: 1px solid #bbf7d0; border-left: 4px solid #15803d; color: #14532d; }
.nb-open { background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid #d97706; color: #78350f; }
.ftr {
  display: flex; justify-content: space-between; gap: 10px;
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 8.1pt; color: #475569; border-top: 1px solid #cbd5e1;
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


# ==============================================================================
# BUILDER PLAN (BW-01 .. BW-09, 9 SHEETS)
# ==============================================================================
def build_builder_html(data: Dict[str, Any], photos: Dict[str, Any], lang: str) -> str:
    total = 9
    kicker = tr(
        lang,
        '1231 11TH AVENUE · UNIT 4 BATHROOM · 43" PRIMED PINE WAINSCOT (9-1/2" BASE · 0 CROWN) · REV R5',
        '1231 11TH AVENUE · BAÑO UNIDAD 4 · LAMBRÍN PINO 43" (BASE 9-1/2" · 0 CORNISA) · REV R5',
    )
    ftr_l = tr(
        lang,
        "1231 11th Ave Unit 4 Bathroom · Builder Plan Rev R5 (2026-12-07) · Staged for Owner Review · Source: bathroom-wainscot.json",
        "1231 11th Ave Baño Unidad 4 · Plan Constructivo Rev R5 (2026-12-07) · En Revisión de Propietaria · Fuente: bathroom-wainscot.json",
    )
    ftr_r = tr(
        lang,
        '9-1/2" Primed Pine Base · 27-1/8" Stiles · #8167 Pine Bead · 0 LF Crown · 0 MDF · Zero Pricing',
        'Base Pino 9-1/2" · Montantes 27-1/8" · Junquillo Pino #8167 · 0 Cornisa · 0 MDF · Cero Precios',
    )
    sheets: List[str] = []

    # ---- BW-01: Room Key Plan + H1 Open-Wall Gate + Locked vs OPEN Decisions ----
    h1_txt = data["open_wall_gate_h1"]["banner_es" if lang == "es" else "banner_en"]
    lock_rows = "".join(
        f'<tr><td><span class="pill p-lock">{esc(tr(lang, "LOCKED", "FIJO"))}</span></td>'
        f'<td><strong>{esc(r["item_" + lang])}</strong> — {esc(r["detail_" + lang])}</td></tr>'
        for r in data["locked_decisions"]
    )
    open_rows = "".join(
        f'<tr><td><span class="pill p-open">{esc(tr(lang, "OPEN", "ABIERTO"))}</span></td>'
        f'<td><strong>{esc(r["item_" + lang])}</strong> — {esc(r["drawn_" + lang])}</td></tr>'
        for r in data["open_decisions"]
    )
    bw01_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:554px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:552px;">{svgd.svg_key_plan(data, lang, 540, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <h2>{esc(tr(lang, "Locked Rulings (RUL-20261207-31, -36, -38, -40) vs. OPEN Items", "Definiciones Fijas (RUL-20261207-31..-40) vs. Puntos ABIERTOS"))}</h2>'
        f'      <table><tbody>{lock_rows}{open_rows}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-open"><strong>{esc(tr(lang, "PRE-CUT WRITE-IN GATE:", "REGISTRO ANTES DE CORTAR:"))}</strong> '
        f'{esc(tr(lang, "West = ____ in. · East = ____ in. · South Pier = ____ in. · Jamb-to-BSW = ____ in.", "Oeste = ____ pulg. · Este = ____ pulg. · Mocheta Sur = ____ pulg. · Jamba-BSW = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-01", 1, total, kicker,
            tr(lang, 'BW-01 — Room Key Plan, Hallway H1 Open-Wall Gate & Locked 9-1/2" Pine vs. OPEN Rulings', 'BW-01 — Planta Llave, Compuerta H1 en Muro Abierto y Definiciones Pino 9-1/2" vs. ABIERTOS'),
            tr(lang, "Staged Draft · 1:1 Key Plan", "Borrador · Planta 1:1"),
            bw01_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{esc(h1_txt)}</strong></div>',
        )
    )

    # ---- BW-02: 6-Stage Order-of-Work Strip (SVG #9) + Complete 9-Item Unpriced Materials BOM ----
    bom_rows = "".join(
        f'<tr><td class="mono"><strong>{esc(m["code"])}</strong></td>'
        f'<td><strong>{esc(m["item_" + lang])}</strong></td>'
        f'<td class="mono">{esc(m["sku_" + lang])}</td>'
        f'<td class="mono">{esc(m["qty_" + lang])}</td>'
        f'<td><span class="pill p-info">{esc(m["status_" + lang])}</span></td></tr>'
        for m in data["materials_schedule"]
    )
    bw02_body = (
        '<div class="body-col">'
        f'  <div class="card" style="padding:4px 6px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:244px;">{svgd.svg_order_of_work_strip(data, lang, 966, 240)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1;">'
        f'    <h2>{esc(tr(lang, "Unpriced Primed Solid Pine Wainscot, Window/Door & Coatings Schedule (Zero MDF · Zero Crown)", "Programa de Materiales sin Precios — Lambrín de Pino Sólido, Puerta/Ventana y Pintura (0 MDF · 0 Cornisa)"))}</h2>'
        '    <table><thead><tr>'
        f'      <th style="width:4%;">#</th><th style="width:39%;">{esc(tr(lang, "Material / Scope", "Material / Alcance"))}</th>'
        f'      <th style="width:27%;">{esc(tr(lang, "Exact Specification / SKU", "Especificación / Modelo"))}</th>'
        f'      <th style="width:15%;">{esc(tr(lang, "Quantity", "Cantidad"))}</th>'
        f'      <th style="width:15%;">{esc(tr(lang, "Gate / Status", "Estado"))}</th>'
        f'    </tr></thead><tbody>{bom_rows}</tbody></table>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-02", 2, total, kicker,
            tr(lang, "BW-02 — Illustrated 6-Stage Order of Work & Unpriced Primed Solid Pine Materials Schedule", "BW-02 — Secuencia Ilustrada de 6 Etapas y Lista de Materiales en Pino Sólido"),
            tr(lang, "Sequence & Takeoff", "Secuencia y Materiales"),
            bw02_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-03: West Sink Wall 1:1 Elevation (SVG #2A) + Embedded Full Uncropped Upright IMG_0792 & IMG_0793 ----
    w_rows = [
        ("W-Base", tr(lang, '0" -> 45-1/2" (9-1/2" pine + 1/8" shim)', '0" -> 45-1/2" (pino 9-1/2" + calza 1/8")'), "#01"),
        ("W-S1", '0" – 2-1/2" (27-1/8" H)', "#03"),
        ("W-B1", tr(lang, '2-1/2" – 14-5/16" (9-11/16"×25" sight)', '2-1/2" – 14-5/16" (9-11/16"×25" libre)'), "#09"),
        ("W-S2", tr(lang, '14-5/16" – 16-13/16" (under B19 L)', '14-5/16" – 16-13/16" (bajo B19 izq.)'), "#03"),
        ("W-B2", tr(lang, '16-13/16" – 28-11/16" (CL = 22-3/4")', '16-13/16" – 28-11/16" (Eje = 22-3/4")'), "#10"),
        ("W-S3", tr(lang, '28-11/16" – 31-3/16" (under B19 R)', '28-11/16" – 31-3/16" (bajo B19 der.)'), "#03"),
        ("W-B3", tr(lang, '31-3/16" – 43" (9-11/16"×25" sight)', '31-3/16" – 43" (9-11/16"×25" libre)'), "#11"),
        ("W-S4", tr(lang, '43" – 45-1/2" (1/8" #5077 tile gap)', '43" – 45-1/2" (junta 1/8" #5077)'), "#04"),
        ("Rail+Cap", tr(lang, '0" -> 45-1/2" (36-3/4"–43.00" AFF)', '0" -> 45-1/2" (36-3/4"–43.00" SNPT)'), "#07,#17"),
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
        f'        <div class="photo-card"><img src="{photos["img_0792"]["data_uri"]}" alt="IMG_0792"/><div class="photo-cap">{esc(tr(lang, "IMG_0792 (Full Wall): Sink pipes below; masked box & B20s above", "IMG_0792 (Completa): Tubos abajo; caja cubierta y B20 arriba"))}</div></div>'
        f'        <div class="photo-card"><img src="{photos["img_0793"]["data_uri"]}" alt="IMG_0793"/><div class="photo-cap">{esc(tr(lang, "IMG_0793 (Full Wall): 43\" window sill, RedGard & K-1821 tub", "IMG_0793 (Completa): Repisa 43\", RedGard y tina K-1821"))}</div></div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "West Wall Left-to-Right Tape Stations", "Estaciones de Cinta Izq. a Der. (Oeste)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "Station (from SW Casing 0\")", "Medida desde Chambrana 0\""))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{w_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "IMG_0792 CHECK & WRITE-IN:", "VERIFICAR IMG_0792 Y MEDIDA:"))}</strong> '
        f'{esc(tr(lang, "Confirm recessed box in IMG_0792 is removed for surface B19 & check B20-L/R spacing before mud. West Span = ____ in.", "Confirmar retiro de caja empotrada en IMG_0792 para B19 superficial y simetría B20-L/R. Claro Oeste = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-03", 3, total, kicker,
            tr(lang, 'BW-03 — West Sink Wall 1:1 Face-On Elevation (45-1/2" · 3 Bays · CL = 22-3/4" · 9-1/2" Pine)', 'BW-03 — Alzado Frontal 1:1 Muro Oeste Lavabo (45-1/2" · 3 Tableros · Eje 22-3/4" · Pino 9-1/2")'),
            tr(lang, "West Wall · 1:1 Face-On", "Muro Oeste · 1:1 Frontal"),
            bw03_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{esc(tr(lang, "WEST SYMMETRY & BOUNDARY (clear_between_casings):", "SIMETRÍA Y LÍMITE OESTE (clear_between_casings):"))}</strong> '
            f'{esc(tr(lang, "0\" South 1×6 pine door casing -> 45-1/2\" North 43.00\" wood stool / 35\" Run D bullnose. Surface B19 (15.75\" W) edges align over W-S2 & W-S3!", "0\" chambrana Sur 1×6 -> 45-1/2\" repisa Norte 43.00\" / bullnose 35\". ¡Bordes de B19 (15.75\") alinean sobre W-S2 y W-S3!"))}</div>',
        )
    )

    # ---- BW-04: East Toilet Wall 1:1 Elevation (SVG #2B) + Embedded Full Uncropped Upright IMG_0794 ----
    e_rows = [
        ("E-Base", tr(lang, '0" -> 47-1/8" (y=35"–82-1/8" · 9-1/2" pine)', '0" -> 47-1/8" (y=35"–82-1/8" · pino 9-1/2")'), "#01"),
        ("E-S1", tr(lang, '0" – 2-1/2" (y=35"–37-1/2" + 1/8" gap)', '0" – 2-1/2" (y=35"–37-1/2" + junta 1/8")'), "#05"),
        ("E-B1", tr(lang, '2-1/2" – 14-7/8" (10-1/4"×25" sight)', '2-1/2" – 14-7/8" (10-1/4"×25" libre)'), "#12"),
        ("E-S2", '14-7/8" – 17-3/8" (y=49-7/8"–52-3/8")', "#05"),
        ("E-B2", tr(lang, '17-3/8" – 29-3/4" (WC @ y=58-9/16")', '17-3/8" – 29-3/4" (WC @ y=58-9/16")'), "#13"),
        ("E-S3", '29-3/4" – 32-1/4" (y=64-3/4"–67-1/4")', "#06"),
        ("E-B3", tr(lang, '32-1/4" – 44-5/8" (T1 @ 13" · 0" Flush!)', '32-1/4" – 44-5/8" (T1 @ 13" · ¡0" a Ras!)'), "#14"),
        ("E-S4", tr(lang, '44-5/8" – 47-1/8" (3-1/4" Method A SE)', '44-5/8" – 47-1/8" (3-1/4" Método A SE)'), "#06/#02"),
        ("Rail+Cap", tr(lang, '0" -> 47-1/8" (36-3/4"–43.00" AFF)', '0" -> 47-1/8" (36-3/4"–43.00" SNPT)'), "#07,#17"),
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
        f'        <img src="{photos["img_0794"]["data_uri"]}" alt="IMG_0794"/>'
        '        <div class="photo-feature-notes">'
        f'          <div class="pf-title">{esc(tr(lang, "IMG_0794 (Uncropped East Wall):", "IMG_0794 (Muro Este Completo):"))}</div>'
        '          <ul>'
        f'            <li>{esc(tr(lang, "Left (pink RedGard): North/East tub wet zone stopping at 35\" seam.", "Izq. (RedGard): Zona húmeda de tina que termina a 35\"."))}</li>'
        f'            <li>{esc(tr(lang, "Right (green board): 47-1/8\" East dry wall over J-01 1-5/8\" furring.", "Der. (panel verde): Muro seco Este 47-1/8\" con tiras J-01."))}</li>'
        f'            <li>{esc(tr(lang, "Lower wall: K-1821 tub apron left; WC & T1 GFCI zone right.", "Abajo: Faldón tina K-1821 izq.; zona WC y contacto T1 der."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "East Dual-Datum Stile Tape Stations", "Estaciones Doble Referencia (Muro Este)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "From 35\" Stop (Room y)", "Desde Tope 35\" (y Sala)"))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{e_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "CEC 314.20 FLUSH T1 & PARKED WC:", "CAJA T1 A RAS (CEC 314.20) E INODORO:"))}</strong> '
        f'{esc(tr(lang, "Set T1 (13\" AFF, >36\" from tub) 0\" FLUSH w/ listed extender; check plate clears 10-11/16\" lower bead. Toilet check parked (Dec 7). East Span = ____ in.", "Caja T1 (13\" SNPT) 0\" A RAS con extensor; librar junquillo inferior (10-11/16\"). Revisión de WC en espera (7 dic). Claro Este = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-04", 4, total, kicker,
            tr(lang, 'BW-04 — East Toilet Wall 1:1 Face-On Elevation (47-1/8" Dry Over J-01 1-5/8" Furring)', 'BW-04 — Alzado Frontal 1:1 Muro Este Inodoro (47-1/8" Seco Sobre Engrosado J-01 de 1-5/8")'),
            tr(lang, "East Wall · 1:1 Face-On", "Muro Este · 1:1 Frontal"),
            bw04_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{esc(tr(lang, "EAST FURRING & TILE JOINT (to_casing_edge):", "ENGROSADO J-01 Y JUNTA DE AZULEJO (to_casing_edge):"))}</strong> '
            f'{esc(tr(lang, "J-01 1-5/8\" furring converts 12\" bare drain to 10\" finished rough-in. Hold 1/8\" gap at 35\" Run C AO 0025 bullnose for #5077 Frost 100% silicone LAST.", "Tiras J-01 de 1-5/8\" convierten drenaje de 12\" a 10\". Dejar junta de 1/8\" en bullnose 35\" para silicona 100% #5077 Frost AL FINAL."))}</div>',
        )
    )

    # ---- BW-05: South Entry Wall 1:1 Elevation (SVG #2C) + Embedded Full Uncropped Upright IMG_0795 ----
    s_rows = [
        ("S-Base", tr(lang, '0" -> 32-5/8" (or ____" · 9-1/2" pine)', '0" -> 32-5/8" (o ____" · pino 9-1/2")'), "#02"),
        ("S-S1", tr(lang, '0" – 2-1/2" (butts E-S4 at SE corner)', '0" – 2-1/2" (topa E-S4 en esquina SE)'), "#04"),
        ("S-B1", tr(lang, '2-1/2" – 15-1/16" (10-7/16"×25" sight)', '2-1/2" – 15-1/16" (10-7/16"×25" libre)'), "#15"),
        ("S-S2", tr(lang, '15-1/16" – 17-9/16" (omit if 1-Bay)', '15-1/16" – 17-9/16" (omitir en 1-Tab)'), "#04"),
        ("S-B2*", tr(lang, '17-9/16" – 30-1/8" (or 22-1/8" 1-Bay)', '17-9/16" – 30-1/8" (o 22-1/8" 1-Tab)'), "#16"),
        ("S-S3", tr(lang, '30-1/8" – 32-5/8" (butts 1×6 casing)', '30-1/8" – 32-5/8" (topa chambrana 1×6)'), "#05"),
        ("Rail+Cap", tr(lang, '0" -> 1×6 casing (clip 3/4" overhang)', '0" -> chambrana 1×6 (recortar vuelo 3/4")'), "#08,#18"),
        ("Door", tr(lang, '28"×1-3/8" outward (W hinge, E latch)', 'Puerta 28"×1-3/8" afuera (bis. O, chapa E)'), tr(lang, "On Site", "En Obra")),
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
        f'        <img src="{photos["img_0795"]["data_uri"]}" alt="IMG_0795"/>'
        '        <div class="photo-feature-notes">'
        f'          <div class="pf-title">{esc(tr(lang, "IMG_0795 (Uncropped Entry Wall):", "IMG_0795 (Muro Sur Completo):"))}</div>'
        '          <ul>'
        f'            <li>{esc(tr(lang, "Right opening: Bare 28\" outward-swing door frame before 1×6 pine casing.", "Der.: Marco de puerta 28\" hacia afuera antes de chambrana 1×6."))}</li>'
        f'            <li>{esc(tr(lang, "Center-left @ 48\": BSW 2-gang switch box close to East jamb — check casing!", "Centro-izq. 48\": Caja doble BSW cerca de jamba Este — ¡medir!"))}</li>'
        f'            <li>{esc(tr(lang, "Left pier & floor: South pier receiving 9-1/2\" pine base & 43\" cap.", "Izq. y piso: Mocheta Sur para base pino 9-1/2\" y tapa 43\"."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{esc(tr(lang, "South Entry Pier Schedule (See BW-06 Alternates)", "Programa Mocheta Sur (Ver Alternativas BW-06)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th>{esc(tr(lang, "Piece", "Pieza"))}</th><th>{esc(tr(lang, "Station (from SE Corner 0\")", "Medida desde Esquina SE 0\""))}</th><th>{esc(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{s_tbl}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "IMG_0795 BSW CASING CHECK:", "REVISIÓN BSW VS CHAMBRANA (IMG_0795):"))}</strong> '
        f'{esc(tr(lang, "In IMG_0795, BSW 2-gang sits close to bare East jamb! Tape Jamb-to-BSW = ____ in. (need >=5-3/4\" for 5-1/4\" casing + 3/16\" reveal). Clear Pier = ____ in.", "¡En IMG_0795 la caja doble BSW está cerca de la jamba Este! Medir Jamba-BSW = ____ pulg. (req. >=5-3/4\"). Claro Mocheta = ____ pulg."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-05", 5, total, kicker,
            tr(lang, 'BW-05 — South Entry Wall 1:1 Face-On Elevation (East Pier + 28" Outward Door · 0 Crown)', 'BW-05 — Alzado Frontal 1:1 Muro Sur de Entrada (Mocheta Este + Puerta 28" · 0 Cornisa)'),
            tr(lang, "South Wall · 1:1 Face-On", "Muro Sur · 1:1 Frontal"),
            bw05_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{esc(tr(lang, "OPEN SOUTH PIER CLEAR-SPAN GATE (to_outer_casing):", "COMPUERTA ABIERTA DE CLARO EN MOCHETA SUR (to_outer_casing):"))}</strong> '
            f'{esc(tr(lang, "Verify whether 32-5/8\" is already clear of 1×6 door casing (2 bays) or bare jamb-to-corner leaving ≈25\"–27-1/8\" clear (1 bay — see Sheet BW-06).", "Verificar si 32-5/8\" ya descuenta la chambrana 1×6 (2 tableros) o si al colocarla quedan ≈25\"–27-1/8\" libres (1 tablero — ver Hoja BW-06)."))}</div>',
        )
    )

    # ---- BW-06: South Pier Alternates (SVG #10) + Inside SE Corner Plan View (SVG #6) ----
    bw06_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:524px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_south_pier_alternates(data, lang, 510, 530)}</div>'
        f'    <div class="note-box nb-open">{esc(tr(lang, "OPEN OWNER CHECK: Confirm 2-Bay vs. 1-Bay once Clear Pier (____ in.) is taped after 1×6 casing.", "CONFIRMAR CON PROPIETARIA: Elegir 2 vs. 1 tablero al medir el claro real (____ pulg.) tras chambrana 1×6."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_se_corner_plan(data, lang, 445, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "RECOMMENDED: Method A rips 3-1/4\" × 27-1/8\" E-S4 from Stick #02 offcut -> full 2-1/2\" on BOTH walls!", "RECOMENDADO: Método A saca E-S4 de 3-1/4\" × 27-1/8\" del sobrante #02 -> ¡2-1/2\" visibles en AMBOS muros!"))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-06", 6, total, kicker,
            tr(lang, 'BW-06 — South Pier Side-by-Side Alternates (32-5/8" vs. 27-1/8") & Inside SE Corner Plan Math', 'BW-06 — Alternativas de Mocheta Sur (32-5/8" vs. 27-1/8") y Esquina Interior SE en Planta'),
            tr(lang, "Alternates & Corner Math", "Alternativas y Esquina SE"),
            bw06_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-07: Floor-to-Cap Wall Section (SVG #3) + Enlarged Typical Bay Detail (SVG #4) ----
    bw07_body = (
        '<div class="body-row">'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_wall_section_43(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "DATUM NOTE: 0.00\" AFF = laid 12×24 floor tile (K-1821 rim = 22\" AFF / 23-3/4\" above bare subfloor).", "REFERENCIA: 0.00\" SNPT = loseta 12×24 instalada (borde tina K-1821 = 22\" SNPT / 23-3/4\" sobre subpiso)."))}</div>'
        '  </div>'
        f'  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_typical_bay_detail(data, lang, 470, 530)}</div>'
        f'    <div class="note-box nb-warn">{esc(tr(lang, "STOCK CHECK: Buy true 9-1/2\"×3/4\" primed pine base (or rip 1×12 pine) — nominal 1×10 is only 9-1/4\"!", "COMPRA: Usar base pino de 9-1/2\"×3/4\" reales (o hilo de 1×12) — ¡la tabla nominal 1×10 mide solo 9-1/4\"!"))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-07", 7, total, kicker,
            tr(lang, 'BW-07 — Floor-to-Cap 43.00" Section (Locked 9-1/2" Pine Base) & #8167 Bay Sight-Opening Detail', 'BW-07 — Corte Piso a Tapa 43.00" (Base Pino Fija 9-1/2") y Detalle de Paño Libre (#8167)'),
            tr(lang, "1:1 Sections & Moulding", "Cortes 1:1 y Moldura"),
            bw07_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-08: Four Cap-End Terminations (SVG #5) + Wood-to-Tile 1/8" Silicone Joint (SVG #7) ----
    bw08_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:556px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_four_cap_terminations(data, lang, 540, 530)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "FINISH TOLERANCES: 3/16\" uniform jamb reveal · 1/8\" door slab gap · EPA RRP wet/HEPA prep on old paint.", "TOLERANCIAS: Retiro uniforme 3/16\" en marcos · holgura 1/8\" en puerta · regla EPA RRP húmeda/HEPA."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_wood_to_tile_joint(data, lang, 410, 530)}</div>'
        f'    <div class="note-box nb-warn">{esc(tr(lang, "COATINGS CHEMISTRY: NEVER put 100% silicone under paint! Acrylic caulk -> 2x enamel -> silicone LAST.", "QUÍMICA DE PINTURA: ¡JAMÁS aplicar silicona 100% bajo pintura! Acrílico -> 2x esmalte -> silicona AL FINAL."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-08", 8, total, kicker,
            tr(lang, 'BW-08 — Four Cap-End Termination Details & 35" Pine-to-Tile 1/8" Silicone Expansion Joint', 'BW-08 — Cuatro Remates de Tapa Superior y Junta Pino-Azulejo de 1/8" con Silicona (35")'),
            tr(lang, "Terminations & Tile Joint", "Remates y Junta Húmeda"),
            bw08_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-09: Proportional 18-Stick x 96" Cut-Yield Map (SVG #8) + Kerf-Verified Table ----
    sk_rows = [
        ("#01", tr(lang, "9-1/2\"×96\" Pine Base", "Base Pino 9-1/2\"×96\""), '47-1/8" E + 45-1/2" O' if lang == "es" else '47-1/8" E + 45-1/2" W', '2-5/8"'),
        ("#02", tr(lang, "9-1/2\"×96\" Base+Rips", "Base Pino 9-1/2\"+Nariz"), tr(lang, '32-5/8" S + cap/SE rips', '32-5/8" S + nariz/SE'), '62-3/4"'),
        ("#03–#05", tr(lang, "3× 1×3×96\" Stiles", "3× Montantes 1×3×96\""), tr(lang, '9 × 27-1/8" (3/stick)', '9 × 27-1/8" (3/tramo)'), tr(lang, '13-3/4" ea', '13-3/4" c/u')),
        ("#06", tr(lang, "1× 1×3×96\" Stiles", "1× Montantes 1×3×96\""), tr(lang, '2 × 27-1/8" + SPARE #12', '2 × 27-1/8" + REP. #12'), '13-3/4"'),
        ("#07", tr(lang, "1×6×96\" Top Rail", "Riel Pino 1×6×96\""), '47-1/8" E + 45-1/2" O' if lang == "es" else '47-1/8" E + 45-1/2" W', '2-5/8"'),
        ("#08", tr(lang, "1×6×96\" Rail+Cap", "Riel Pino 1×6+Nariz"), tr(lang, '32-5/8" S + 1-1/2" cap rip', '32-5/8" S + nariz 1-1/2"'), '62-3/4"'),
        ("#09–#11", tr(lang, "3× #8167 W Beads", "3× Junquillos #8167 O"), tr(lang, 'Per stick: 2×27-1/8" + 2×~11-7/8"', 'Por tramo: 2×27-1/8" + 2×~11-7/8"'), tr(lang, '~17" ea', '~17" c/u')),
        ("#12–#14", tr(lang, "3× #8167 E Beads", "3× Junquillos #8167 E"), tr(lang, 'Per stick: 2×27-1/8" + 2×12-3/8"', 'Por tramo: 2×27-1/8" + 2×12-3/8"'), tr(lang, '16" ea', '16" c/u')),
        ("#15–#16", tr(lang, "2× #8167 S Beads*", "2× Junquillos #8167 S*"), tr(lang, '2-Bay: 2×27-1/8"+2×12-9/16" (or 1-Bay)', '2-Tab: 2×27-1/8"+2×12-9/16" (o 1-Tab)'), tr(lang, '15-5/8" ea', '15-5/8" c/u')),
        ("#17–#18", tr(lang, "2× #8167 Cap Cove", "2× Moldura #8167 Tapa"), '47-1/8" E + 45-1/2" / 32-5/8" S', '2-5/8"/62-3/4"'),
    ]
    sk_tbl = "".join(
        f'<tr><td class="mono"><strong>{esc(a)}</strong></td><td>{esc(b)}</td><td class="mono">{esc(c)}</td><td class="mono">{esc(d)}</td></tr>'
        for a, b, c, d in sk_rows
    )
    bw09_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:624px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:554px;">{svgd.svg_18_stick_cut_map(data, lang, 610, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <h2>{esc(tr(lang, "Solver-Verified 18-Stick Saw Summary", "Resumen Verificado de 18 Tramos (96\")"))}</h2>'
        f'      <table><thead><tr><th>{esc(tr(lang, "Stick", "Tramo"))}</th><th>{esc(tr(lang, "Stock", "Perfil"))}</th><th>{esc(tr(lang, "Cuts", "Cortes"))}</th><th>{esc(tr(lang, "Offcut", "Sobra"))}</th></tr></thead><tbody>{sk_tbl}</tbody></table>'
        '      <ul class="tight" style="margin-top:6px;">'
        f'        <li><strong>{esc(tr(lang, "1/2\" Squaring + 1/8\" Kerf:", "Escuadrado 1/2\" + Sangría 1/8\":"))}</strong> {esc(tr(lang, "Trim 1/2\" off factory end first; never divide total LF by 8.", "Cortar 1/2\" de fábrica primero; nunca dividir pies entre 8."))}</li>'
        f'        <li><strong>{esc(tr(lang, "Cap Nose From Offcuts:", "Nariz de Sobrantes:"))}</strong> {esc(tr(lang, "Rip 3/4\"×1-1/2\" cap noses from #02 & #08 62-3/4\" offcuts so #07–#08 stay full 5-1/2\" rails!", "Sacar tiras de nariz 3/4\"×1-1/2\" de sobrantes 62-3/4\" (#02 y #08) conservando rieles 5-1/2\"!"))}</li>'
        '      </ul>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{esc(tr(lang, "HOLD CUTTING UNTIL 3 TAPES PASS:", "PAUSA DE CORTE HASTA 3 MEDIDAS:"))}</strong> '
        f'{esc(tr(lang, "Adjust cuts 1:1 to taped clear spans; brush 2 coats shellac/oil on ALL cut ends BEFORE nailing!", "Ajustar cortes 1:1 a los 3 claros medidos; aplicar 2 manos goma laca/aceite ANTES de clavar."))}</div>'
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


# ==============================================================================
# DIY TEACHING GUIDE (DIY-01 .. DIY-10, 10 SHEETS — GRADE 6-8 READING LEVEL)
# ==============================================================================
def build_diy_html(data: Dict[str, Any], photos: Dict[str, Any], lang: str) -> str:
    total = 10
    kicker = tr(
        lang,
        '1231 11TH AVENUE · UNIT 4 BATHROOM · STEP-BY-STEP DIY TEACHING GUIDE (9-1/2" PINE · 0 CROWN) · REV R5',
        '1231 11TH AVENUE · BAÑO UNIDAD 4 · GUÍA PASO A PASO DE LAMBRÍN DE PINO (BASE 9-1/2" · 0 CORNISA) · REV R5',
    )
    ftr_l = tr(
        lang,
        "1231 11th Ave Unit 4 Bathroom · DIY Teaching Guide Rev R5 (2026-12-07) · Staged for Owner Review · Source: bathroom-wainscot.json",
        "1231 11th Ave Baño Unidad 4 · Guía Práctica Paso a Paso Rev R5 (2026-12-07) · En Revisión · Fuente: bathroom-wainscot.json",
    )
    ftr_r = tr(
        lang,
        'Plain-Language Guide · 9-1/2" Primed Pine · 27-1/8" Stiles · 0 Crown · Zero Pricing',
        'Lenguaje Claro · Pino Sólido 9-1/2" · Montantes 27-1/8" · 0 Cornisa · Cero Precios',
    )
    sheets: List[str] = []

    # ---- DIY-01: Walk-In 1->2->3 Overview, Plain-Language Glossary & Room Map ----
    gloss_rows = "".join(
        f'<tr><td style="padding:1.8px 4px;"><strong>{esc(g["term_" + lang])}</strong></td><td style="padding:1.8px 4px;">{esc(g["def_" + lang])}</td></tr>'
        for g in data["glossary"]
    )
    open_summary = "".join(
        f'<li><strong>{esc(o["id"])}:</strong> {esc(o["item_" + lang])}</li>'
        for o in data["open_decisions"]
    )
    diy01_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:556px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:552px;">{svgd.svg_key_plan(data, lang, 540, 548)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        f'      <h2>{esc(tr(lang, "Walk-In: Where to Start (1 -> 2 -> 3)", "Al Entrar: Por Dónde Empezar (1 -> 2 -> 3)"))}</h2>'
        '      <ol class="tight">'
        f'        <li><strong>{esc(tr(lang, "Before Closing Wall:", "Antes de Cerrar Muro:"))}</strong> {esc(tr(lang, "Wire Hallway H1 in YELLOW 12/2 up to JB-BATH (#13), set 2×6 blocks, J-01 furring & 1×6 pine window casing.", "Cablear contacto H1 en AMARILLO 12/2 hacia JB-BATH (#13), bloqueos 2×6, tiras J-01 y ventana en pino 1×6."))}</li>'
        f'        <li><strong>{esc(tr(lang, "Tape 3 Spans First:", "Medir 3 Claros Primero:"))}</strong> {esc(tr(lang, "Finish 1/2\" Mold-Guard (0 shims, 0 crown) & 35\" tile stops, then record West, East & South clear spans (____ in.).", "Terminar Mold-Guard 1/2\" (0 calzas, 0 cornisa) y topes a 35\"; anotar claros Oeste, Este y Sur (____ pulg.)."))}</li>'
        f'        <li><strong>{esc(tr(lang, "Seal -> Paint -> Silicone:", "Sellar -> Pintar -> Silicona:"))}</strong> {esc(tr(lang, "9-1/2\" pine base on 1/8\" shims + 27-1/8\" stiles to 43.00\" sill; paint enamel FIRST, 100% silicone LAST.", "Base pino 9-1/2\" sobre calzas 1/8\" + montantes 27-1/8\" a 43.00\"; esmalte PRIMERO, silicona 100% AL FINAL."))}</li>'
        '      </ol>'
        f'      <h2 style="margin-top:4px;">{esc(tr(lang, "Plain-Language Trade Words", "Glosario Sencillo de Carpintería"))}</h2>'
        f'      <table><tbody>{gloss_rows}</tbody></table>'
        '    </div>'
        f'    <div class="note-box nb-open"><strong>{esc(tr(lang, "OPEN ITEMS (Toilet Check Parked Dec 7):", "PUNTOS ABIERTOS (WC en Espera 7 Dic):"))}</strong><ul class="tight">{open_summary}</ul></div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "DIY-01", 1, total, kicker,
            tr(lang, 'DIY-01 — Walk-In Start Card, Plain-Language Trade Glossary & Room Map (9-1/2" Pine · 0 Crown)', 'DIY-01 — Tarjeta de Inicio, Glosario Sencillo y Mapa del Baño (Pino 9-1/2" · 0 Cornisa)'),
            tr(lang, "Start Here & Glossary", "Inicio y Glosario"),
            diy01_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{esc(data["open_wall_gate_h1"]["banner_" + lang])}</strong></div>',
        )
    )

    # ---- DIY-02: Illustrated Tool Kit + Complete 9-Item Unpriced Materials Table ----
    bom_rows = "".join(
        f'<tr><td class="mono"><strong>{esc(m["code"])}</strong></td>'
        f'<td><strong>{esc(m["item_" + lang])}</strong></td>'
        f'<td class="mono">{esc(m["sku_" + lang])}</td>'
        f'<td class="mono">{esc(m["qty_" + lang])}</td>'
        f'<td><span class="pill p-lock">{esc(m["status_" + lang])}</span></td></tr>'
        for m in data["materials_schedule"]
    )
    diy02_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:444px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:526px;">{svgd.svg_diy_tools(data, lang, 428, 520)}</div>'
        f'    <div class="note-box nb-ok">{esc(tr(lang, "SAFETY: Wear eye/ear protection & N95/HEPA dust control. Toilet check is parked (RUL-20261207-31).", "SEGURIDAD: Usar lentes, protección auditiva y aspiradora HEPA. Revisión de WC en espera (7 dic)."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1;">'
        f'    <h2>{esc(tr(lang, "Complete Unpriced Materials Checklist (Matches Builder Plan 1:1)", "Lista Completa de Materiales sin Precios (Idéntica 1:1 al Plan Constructivo)"))}</h2>'
        '    <table><thead><tr>'
        f'      <th style="width:4%;">#</th><th style="width:36%;">{esc(tr(lang, "Material", "Material"))}</th>'
        f'      <th style="width:28%;">{esc(tr(lang, "Spec / SKU", "Especificación"))}</th>'
        f'      <th style="width:16%;">{esc(tr(lang, "Qty", "Cant."))}</th><th style="width:16%;">{esc(tr(lang, "Status", "Estado"))}</th>'
        f'    </tr></thead><tbody>{bom_rows}</tbody></table>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "DIY-02", 2, total, kicker,
            tr(lang, "DIY-02 — Tools You Need & Complete Unpriced Primed Solid Pine Materials List", "DIY-02 — Herramientas Necesarias y Lista Completa de Materiales en Pino Sólido"),
            tr(lang, "Tools & Materials", "Herramientas y Materiales"),
            diy02_body, ftr_l, ftr_r,
        )
    )

    # ---- Helper for DIY-03 .. DIY-10 Bite-Size 1-Task-Per-Sheet Teaching Pages ----
    step_visuals = [
        # Step 1 (DIY-03): Room Key Plan + Open-Wall H1 Gate
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_key_plan(data, lang, 540, 544)}</div>',
        # Step 2 (DIY-04): Drywall-to-Tile Section + Write-In Blanks & IMG_0792/0795 Photos
        lambda: (
            '<div class="photo-row">'
            f'<div class="photo-card"><img src="{photos["img_0792"]["data_uri"]}" alt="IMG_0792"/><div class="photo-cap">{esc(tr(lang, "IMG_0792: Check Recessed Box Removed", "IMG_0792: Confirmar Retiro Caja Empotrada"))}</div></div>'
            f'<div class="photo-card"><img src="{photos["img_0795"]["data_uri"]}" alt="IMG_0795"/><div class="photo-cap">{esc(tr(lang, "IMG_0795: Check BSW vs 1×6 Casing", "IMG_0795: Verificar BSW vs Chambrana 1×6"))}</div></div>'
            '</div>'
            f'<div class="svg-wrap" style="height:372px;">{svgd.svg_diy_step2_feather_and_tapes(data, lang, 536, 366)}</div>'
        ),
        # Step 3 (DIY-05): 18-Stick Cut Map
        lambda: f'<div class="svg-wrap" style="height:548px;">{svgd.svg_18_stick_cut_map(data, lang, 556, 544)}</div>',
        # Step 4 (DIY-06): Floor-to-Cap 43.00" Section (9-1/2" Pine Base)
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_wall_section_43(data, lang, 480, 536)}</div>',
        # Step 5 (DIY-07): West Elevation (with East station summary & T1 flush rule)
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_west_elevation(data, lang, 560, 538)}</div>',
        # Step 6 (DIY-08): South Pier Alternates (32-5/8" vs 27-1/8")
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_south_pier_alternates(data, lang, 516, 536)}</div>',
        # Step 7 (DIY-09): Four Cap-End Terminations (plus #8167 25" sight height)
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_four_cap_terminations(data, lang, 540, 536)}</div>',
        # Step 8 (DIY-10): Pine-to-Tile 1/8" Silicone Joint & Coatings Chemistry
        lambda: f'<div class="svg-wrap" style="height:546px;">{svgd.svg_wood_to_tile_joint(data, lang, 410, 530)}</div>',
    ]
    left_widths = [558, 554, 574, 496, 578, 534, 558, 430]

    for idx_s, step in enumerate(data["diy_steps"]):
        sid = step["id"]
        page_no = idx_s + 3
        lw = left_widths[idx_s]
        need_items = "".join(f"<li>{esc(x)}</li>" for x in step["need_" + lang])
        todo_items = "".join(f"<li>{esc(x)}</li>" for x in step["todo_" + lang])
        s_body = (
            '<div class="body-row">'
            f'  <div class="card" style="width:{lw}px; flex-shrink:0; justify-content:space-between;">'
            f'    {step_visuals[idx_s]()}'
            '  </div>'
            '  <div class="card" style="flex:1; justify-content:space-between;">'
            '    <div>'
            f'      <h2>{esc(tr(lang, "1. What You Need for This Step", "1. Qué Necesitas para Este Paso"))}</h2>'
            f'      <ul class="tight">{need_items}</ul>'
            f'      <h2 style="margin-top:5px;">{esc(tr(lang, "2. What to Do (Step by Step)", "2. Qué Hacer (Paso a Paso)"))}</h2>'
            f'      <ol class="tight">{todo_items}</ol>'
            '    </div>'
            '    <div>'
            f'      <div class="note-box nb-ok"><strong>{esc(tr(lang, "✓ HOW TO CHECK:", "✓ CÓMO VERIFICAR:"))}</strong> {esc(step["check_" + lang])}</div>'
            f'      <div class="note-box nb-warn"><strong>{esc(tr(lang, "⚠ COMMON MISTAKE TO AVOID:", "⚠ ERROR COMÚN A EVITAR:"))}</strong> {esc(step["mistake_" + lang])}</div>'
            '    </div>'
            '  </div>'
            '</div>'
        )
        sheets.append(
            sheet_wrap(
                sid, page_no, total, kicker,
                f'{sid} — {step["title_" + lang]}',
                tr(lang, f'Teaching Unit {step["step_no"]} of 8', f'Unidad Práctica {step["step_no"]} de 8'),
                s_body, ftr_l, ftr_r,
            )
        )

    doc_title = data["titles"]["diy"][lang]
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
    include_diy = "--include-diy" in sys.argv

    # Stage 1 (2026-12-07 22:42 PT owner sequencing order): build & clear Base Builder Plan first;
    # Stage 2 DIY Guide redesign runs only after Base Builder Plan clears Opus & publishes.
    targets = [
        ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN.html", build_builder_html(data, photos, "en")),
        ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES.html", build_builder_html(data, photos, "es")),
    ]
    if include_diy:
        targets.extend(
            [
                ("Unit4-Bathroom-Wainscot-DIY-Guide_R5_EN.html", build_diy_html(data, photos, "en")),
                ("Unit4-Bathroom-Wainscot-DIY-Guide_R5_ES.html", build_diy_html(data, photos, "es")),
            ]
        )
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
