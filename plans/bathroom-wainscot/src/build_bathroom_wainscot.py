#!/usr/bin/env python3
"""Single-source HTML & PDF builder for Unit 4 Bathroom Wainscot Rev R6 (Stage 1: Base Builder Plan EN & ES).

Usage:
    python3 plans/bathroom-wainscot/src/build_bathroom_wainscot.py [--no-pdf]

Reads ONLY:
    plans/bathroom-wainscot/src/data/bathroom-wainscot.json
    plans/bathroom-wainscot/src/data/bathroom-photos-b64.json

Outputs (100% self-contained static HTML with inline SVG & base64 data-URI site photos; zero scripts or outside files):
    plans/bathroom-wainscot/builder-en.html (& .pdf)
    plans/bathroom-wainscot/guided-en.html (& .pdf)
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
    total = 11
    kicker = tr(
        lang,
        '1231 11TH AVENUE · UNIT 4 BATHROOM · 43" PRIMED PINE WAINSCOT (7-1/4" BASE) · BUILDER PLAN REV R7',
        '1231 11TH AVENUE · BAÑO UNIDAD 4 · LAMBRÍN DE PINO DE 43" (BASE 7-1/4") · PLAN CONSTRUCTIVO REV R6',
    )
    ftr_l = tr(
        lang,
        "1231 11th Ave Unit 4 Bathroom · Builder Plan Rev R7 (2026-12-16) · Staged Draft",
        "1231 11th Ave Baño Unidad 4 · Plan Constructivo Rev R6 (2026-12-08) · Borrador",
    )
    ftr_r = tr(
        lang,
        '7-1/4" Primed Pine Base & 43" Wainscot',
        'Base de Pino de 7-1/4" y Lambrín de 43"',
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
        f'      <h2>{htxt(tr(lang, "Owner Decisions: Locked & Open Field Checks", "Decisiones de Propietaria: Fijos, en Espera y Puntos Abiertos"))}</h2>'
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
            tr(lang, 'BW-01 — Room Key Plan, Terms & Locked 7-1/4" Pine & Open Decisions', 'BW-01 — Planta Llave, Términos y Decisiones Fijas de Pino 7-1/4" vs. en Espera y Abiertas'),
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
        (tr(lang, "West Baseboard", "Base Oeste"), tr(lang, '0" – 45-3/8" (7-1/4" pine on 1/8" shims)', '0" – 45-3/8" (pino 7-1/4" sobre calzas 1/8")'), "1"),
        (tr(lang, "Stile 1 (Left)", "Montante 1 (Izq.)"), tr(lang, '0" – 2-1/2" (29-3/8" tall, nails to stud)', '0" – 2-1/2" (alto 29-3/8", clavado a poste)'), "3"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '2-1/2" – 14-1/4" (11-3/4" bay · 9-5/8" × 27-1/4" sight)', '2-1/2" – 14-1/4" (vano 11-3/4" · 9-5/8"×27-1/4" libre)'), "11"),
        (tr(lang, "Stile 2", "Montante 2"), tr(lang, '14-1/4" – 16-3/4" (nail 2-1/2" 15-ga SS into stud; no glue)', '14-1/4" – 16-3/4" (clavar 2-1/2" a riel y base)'), "3"),
        (tr(lang, "Bay 2 (Center)", "Panel 2 (Centro)"), tr(lang, '16-3/4" – 28-5/8" (11-7/8" bay · 9-3/4"×27-1/4" sight)', '16-3/4" – 28-5/8" (vano 11-7/8" · 9-3/4"×27-1/4" libre)'), "12"),
        (tr(lang, "Stile 3", "Montante 3"), tr(lang, '28-5/8" – 31-1/8" (nail 2-1/2" 15-ga SS into stud; no glue)', '28-5/8" – 31-1/8" (clavar 2-1/2" a riel y base)'), "3"),
        (tr(lang, "Bay 3 (Right)", "Panel 3 (Der.)"), tr(lang, '31-1/8" – 42-7/8" (11-3/4" bay · 9-5/8" × 27-1/4" sight)', '31-1/8" – 42-7/8" (vano 11-3/4" · 9-5/8"×27-1/4" libre)'), "13"),
        (tr(lang, "Stile 4 (At Tile)", "Montante 4 (Azulejo)"), tr(lang, '42-7/8" – 45-3/8" (plus 1/8" Frost silicone to 45-1/2")', '42-7/8" – 45-3/8" (más 1/8" silicona Frost a 45-1/2")'), "4"),
        (tr(lang, "Rail / Cap / Under-Cap", "Riel / Nariz / Moldura"), tr(lang, '0" – 45-3/8" (43" AFF / 44-3/4" subfloor)', '0" – 45-3/8" (43" SNPT / 44-3/4" subpiso)'), tr(lang, "7, 9, BW-10", "7, 9, BW-10")),
    ]
    w_tbl = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(a)}</strong></td><td class="num">{htxt(b)}</td><td class="num nowrap">{htxt(c)}</td></tr>'
        for a, b, c in w_rows
    )
    bw03_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_west_elevation(data, lang, 590, 540)}</div>'
        f'    <div class="note-box nb-open"><strong>{htxt(tr(lang, "SINK PAD:", "CALZA:"))}</strong> {htxt(data["pedestal_spacer"]["short_en"])} <strong>{htxt(tr(lang, "SILL:", "REPISA:"))}</strong> {htxt(data["sill_short_en"])}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-row">'
        f'        <div class="photo-card"><img src="{photos["img_0792"]["data_uri"]}" alt="West sink wall photo"/><div class="photo-cap">{htxt(tr(lang, "Standing at doorway facing West (Dec 4): Sink stubs below; masked cabinet & sconces above", "Desde la puerta mirando al Oeste (4 dic): Tubos abajo; gabinete cubierto y luces arriba"))}</div></div>'
        f'        <div class="photo-card"><img src="{photos["img_0793"]["data_uri"]}" alt="West window and tub photo"/><div class="photo-cap">{htxt(tr(lang, "Standing at doorway facing NW (Dec 4): window sill (bottom at 43\"), wet membrane & 22\" tub", "Desde la puerta mirando al NO (4 dic): Repisa de 43\", membrana roja y tina de 22\""))}</div></div>'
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
            f'<div class="ok-bar"><strong>{htxt(tr(lang, "WEST MEASUREMENT BOUNDARY & WINDOW CASING:", "LÍMITE DE MEDICIÓN OESTE Y SELLADO DE VENTANA:"))}</strong> '
            f'{htxt(tr(lang, "Measured clear from the 3/4\" projecting face of the perpendicular South 1×6 (5-1/2\") door casing (0\") to the West 35\" shower tile bullnose edge (~45-1/2\", deducting 1/8\" Frost silicone joint to give 45-3/8\" wood). Window casing is reused; seal any fresh cut on the casing or the sill (bottom at 43\") before install.", "Medido libre desde la cara saliente de 3/4\" de la chambrana perpendicular Sur 1×6 (0\") hasta el bullnose Oeste a 35\" (~45-1/2\", restando 1/8\" de silicona Frost para dar 45-3/8\" de madera). Cortar y pre-sellar las 6 caras de chambrana 5-1/2\" y repisa 43\" con 2 manos antes de instalar."))}</div>',
        )
    )

    # ---- BW-04: East Toilet Wall Elevation (Assumed ~47-1/8" Span) + Uncropped East Wall Photo ----
    e_rows = [
        (tr(lang, "Tile Joint", "Junta Azulejo"), tr(lang, '0" – 1/8" (Frost 100% silicone movement joint)', '0" – 1/8" (junta de movimiento silicona Frost)'), "—"),
        (tr(lang, "East Baseboard", "Base Este"), tr(lang, '1/8" – 47-1/8" (47" wood · 7-1/4" pine on 1/8" shims)', '1/8" – 47-1/8" (47" madera · pino 7-1/4" y calzas)'), "1"),
        (tr(lang, "Stile 1 (At Tile)", "Montante 1 (Azulejo)"), tr(lang, '1/8" – 2-5/8" (29-3/8" tall, nails to stud)', '1/8" – 2-5/8" (alto 29-3/8", clavado a tiras Este)'), "5"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×27-1/4" sight)', '2-5/8" – 14-11/16" (12-1/16" · 9-15/16"×27-1/4" libre)'), "14"),
        (tr(lang, "Stile 2", "Montante 2"), tr(lang, '14-11/16" – 17-3/16" (nail 2-1/2" 15-ga SS into stud; no glue)', '14-11/16" – 17-3/16" (clavar 2-1/2" a riel y base)'), "5"),
        (tr(lang, "Bay 2 (Toilet)", "Panel 2 (Inodoro)"), tr(lang, '17-3/16" – 29-5/16" (12-1/8" · 10"×27-1/4" sight)', '17-3/16" – 29-5/16" (12-1/8" · 10"×27-1/4" libre)'), "15"),
        (tr(lang, "Stile 3", "Montante 3"), tr(lang, '29-5/16" – 31-13/16" (nail 2-1/2" 15-ga SS into stud; no glue)', '29-5/16" – 31-13/16" (clavar 2-1/2" a riel y base)'), "6"),
        (tr(lang, "Bay 3 (Right)", "Panel 3 (Der.)"), tr(lang, '31-13/16" – 43-7/8" (12-1/16" · toilet GFCI ~38-7/16")', '31-13/16" – 43-7/8" (12-1/16" · GFCI a ~38-7/16")'), "16"),
        (tr(lang, "Stile 4 (Corner)", "Montante 4 (Esquina)"), tr(lang, '43-7/8" – 47-1/8" (3-1/4" corner stile)', '43-7/8" – 47-1/8" (montante esquina 3-1/4")'), "2"),
        (tr(lang, "Rail / Cap / Under-Cap", "Riel / Nariz / Moldura"), tr(lang, 'Rail & cap 47" (to 47-1/8") · under-cap per BW-10', 'Riel y nariz 47" (a 47-1/8") · moldura 46-1/4" (a 46-3/8")'), tr(lang, "7, 9, BW-10", "7, 9, BW-10")),
    ]
    e_tbl = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(a)}</strong></td><td class="num">{htxt(b)}</td><td class="num nowrap">{htxt(c)}</td></tr>'
        for a, b, c in e_rows
    )
    bw04_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:604px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:546px;">{svgd.svg_east_elevation(data, lang, 590, 540)}</div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "TOILET GFCI (CENTER 15-1/2\" AFF · HORIZONTAL OR VERTICAL OPEN):", "ALTURA Y ORIENTACIÓN GFCI INODORO (ABIERTO — ESPEC. 13\" SNPT):"))}</strong> '
        f'{htxt(tr(lang, "Center at 15-1/2\" AFF in Bay 3 (~38-7/16\" from the 35\" tile, over 36\" from the tub rim) with a flush box extender (CEC 314.20). Horizontal plate: bottom 14-1/8\", 5-11/16\" above the 8-7/16\" bead top. Vertical plate: bottom 13-1/4\", 4-13/16\" above the bead. East = ____ in.", "Centro a 15-1/2\" SNPT en Panel 3 con extensor a ras. Este = ____ pulg."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        '    <div>'
        '      <div class="photo-feature">'
        f'        <img src="{photos["img_0794"]["data_uri"]}" alt="East toilet wall photo"/>'
        '        <div class="photo-feature-notes">'
        f'          <div class="pf-title">{htxt(tr(lang, "Standing at West wall facing East (Dec 4):", "Desde el muro Oeste mirando al Este (4 dic):"))}</div>'
        '          <ul>'
        f'            <li>{htxt(tr(lang, "Left (pink membrane): Wet shower zone stopping at 35\" seam.", "Izquierda (membrana rosa): Zona húmeda hasta la junta de 35\"."))}</li>'
        f'            <li>{htxt(tr(lang, "Right (green drywall): ~47-1/8\" East dry wall, closed flat with the shower board.", "Derecha (tablaroca verde): Muro seco Este (~47-1/8\") sobre tiras 1-5/8\"."))}</li>'
        f'            <li>{htxt(tr(lang, "Lower right: toilet zone (pull and reset) & toilet GFCI cutout.", "Abajo derecha: Zona de inodoro en espera y recorte GFCI abierto."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{htxt(tr(lang, "East Tape Stations (Assumed ~47-1/8\" Span — Verify)", "Estaciones Muro Este (Claro Asumido ~47-1/8\" — Verificar)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:27%;">{htxt(tr(lang, "Piece", "Pieza"))}</th><th>{htxt(tr(lang, "From 35\" Tile Edge (0\")", "Desde Azulejo a 35\" (0\")"))}</th><th style="width:16%;">{htxt(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{e_tbl}</tbody></table>'
        '    </div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-04", 4, total, kicker,
            tr(lang, 'BW-04 — East Toilet Wall Face-On Elevation (Drawn on Assumed ~47-1/8" Span — Verify)', 'BW-04 — Alzado Frontal Muro Este Inodoro (Sobre Claro Asumido ~47-1/8" y Tiras de 1-5/8" — Verificar)'),
            tr(lang, "East Wall · Equal Scale", "Muro Este · Escala Igual"),
            bw04_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{htxt(tr(lang, "EAST WALL (CLOSED FLAT), 2-1/2\" STAINLESS NAILS & CORNER:", "ENGROSADO ESTE DE 1-5/8\" (TORNILLOS #9 × 3\"), CLAVOS INOX DE 2-1/2\" Y ESQUINA:"))}</strong> '
            f'{htxt(tr(lang, "Shower board and drywall are already mudded into one flat plane (no furring step). Nail stiles into studs with 2-1/2\" stainless nails. Check toilet tank clearance before reset.", "Tiras de madera de 1-5/8\" (tornillos #9 × 3\" en cada poste 2×4) + tablaroca 1/2\" dejan 9-7/8\" del drenaje a tablaroca y 9-1/8\" al pino 3/4\" (tanque de 16-1/2\" EN ESPERA). Clavar inox 2-1/2\" calibre 15 o 16 a las tiras (agarre 1-1/4\"). Montante esquina Este mide 3-1/4\" del Tramo 2."))}</div>',
        )
    )

    # ---- BW-05: South Entry Wall Elevation (Assumed ~32-5/8" Pier) + Uncropped South Wall Photo ----
    s_rows = [
        (tr(lang, "East Overlap", "Espesor Este"), tr(lang, '0" – 3/4" (occupied by 3/4" East base, corner stile & rail)', '0" – 3/4" (ocupado por espesor Este de 3/4")'), "—"),
        (tr(lang, "South Baseboard", "Base Sur"), tr(lang, '3/4" – 32-5/8" (31-7/8" wood · 7-1/4" pine on 1/8" shims)', '3/4" – 32-5/8" (31-7/8" madera · pino 7-1/4" y calzas)'), "2"),
        (tr(lang, "Stile 1 (Corner)", "Montante 1 (Esquina)"), tr(lang, '3/4" – 3-1/4" (2-1/2" visible face, butts East stile)', '3/4" – 3-1/4" (cara visible 2-1/2", topa montante Este)'), "4"),
        (tr(lang, "Bay 1 (Left)", "Panel 1 (Izq.)"), tr(lang, '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×27-1/4" sight)', '3-1/4" – 15-7/16" (12-3/16" · 10-1/16"×27-1/4" libre)'), "17"),
        (tr(lang, "Stile 2 (2-Bay)", "Montante 2 (2 Paneles)"), tr(lang, '15-7/16" – 17-15/16" (center stile when clear wood 28"+)', '15-7/16" – 17-15/16" (montante central si claro es 28"+)'), "4"),
        (tr(lang, "Bay 2 (2-Bay)", "Panel 2 (2 Paneles)"), tr(lang, '17-15/16" – 30-1/8" (12-3/16" · 10-1/16"×27-1/4" sight)', '17-15/16" – 30-1/8" (12-3/16" · 10-1/16"×27-1/4" libre)'), "18"),
        (tr(lang, "Stile 3 (Casing)", "Montante 3 (Marco)"), tr(lang, '30-1/8" – 32-5/8" (butts 5-1/2" pine door casing)', '30-1/8" – 32-5/8" (topa chambrana 5-1/2" de puerta)'), "5"),
        (tr(lang, "Rail / Cap / Under-Cap", "Riel / Nariz / Moldura"), tr(lang, 'Rail 31-7/8" · 1×2 cap 31-1/8" · under-cap per BW-10', 'Riel 31-7/8" · nariz 31-1/8" (desde 1-1/2") · moldura 31-7/8"'), tr(lang, "8, 10, BW-10", "8, 10, BW-10")),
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
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "SWITCH PLATE MARGIN (AT LEAST 6-7/16\") & HALLWAY OUTLET:", "MARGEN DE PLACA (MÍNIMO 6-7/16\") Y CONTACTO DE PASILLO:"))}</strong> '
        f'{htxt(tr(lang, "Tape bare East jamb to 2-gang bath switch box = ____ in.: keep at least 6-7/16\" (6-3/16\" tight minimum = 5-1/2\" casing + 3/16\" reveal + 1/2\" plate overhang, plus 1/4\" margin). Tape hallway horizontal baseboard outlet = ____ in. (clear of bath switch cavity).", "Medir jamba Este al borde de caja del apagador doble = ____ pulg.: dejar al menos 6-7/16\" (6-3/16\" mínimo estricto = 5-1/2\" marco + 3/16\" retiro + 1/2\" vuelo de placa, más 1/4\" margen). Medir contacto en rodapié de pasillo = ____ pulg."))}</div>'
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
        f'            <li>{htxt(tr(lang, "Hallway side of pier: Horizontal outlet mounts in the hallway base.", "Lado pasillo: Contacto horizontal va en rodapié 9-1/2\" del pasillo."))}</li>'
        '          </ul>'
        '        </div>'
        '      </div>'
        f'      <h2>{htxt(tr(lang, "South Pier Stations (Assumed ~32-5/8\" Bare / ~31-7/8\" Clear)", "Estaciones Mocheta Sur (~32-5/8\" Esquina / ~31-7/8\" Libre)"))}</h2>'
        f'      <table class="compact-tbl"><thead><tr><th style="width:28%;">{htxt(tr(lang, "Piece", "Pieza"))}</th><th>{htxt(tr(lang, "From Bare SE Drywall Corner (0\")", "Desde Esquina SE en Tablaroca (0\")"))}</th><th style="width:16%;">{htxt(tr(lang, "Stick", "Tramo"))}</th></tr></thead><tbody>{s_tbl}</tbody></table>'
        '    </div>'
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
            f'{htxt(tr(lang, "Set the East corner stile and the East door casing first, then tape the clear wood span: 28\" or wider = 2 bays (drawn at ~31-7/8\"); under 28\" = 1 bay (Sheet BW-06).", "Instalar primero montante Este de esquina (3/4\") y chambrana Este de 5-1/2\", y medir la madera libre (= esquina SE menos 3/4\"): 28\" o más libres usa 2 Paneles (dibujado en ~31-7/8\"); menos de 28\" libres queda ABIERTO entre Opción 1 Panel (recomendada) y Opción 2 Angostos (Hoja BW-06)."))}</div>',
        )
    )

    # ---- BW-06: South Pier Alternates + Inside SE Corner Plan View ----
    bw06_body = (
        '<div class="body-row">'
        f'  <div class="card" style="width:524px; flex-shrink:0; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_south_pier_alternates(data, lang, 510, 530)}</div>'
        f'    <div class="note-box nb-ok">{htxt(tr(lang, "ONE RULE: clear wood 28\" or wider = 2 bays; under 28\" = 1 bay (bay = clear − 5\").", "UNA REGLA: 28\" o más = 2 paneles; menos de 28\" = 1 panel."))}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div class="svg-wrap" style="height:540px;">{svgd.svg_se_corner_plan(data, lang, 445, 530)}</div>'
        f'    <div class="note-box nb-ok">{htxt(tr(lang, "RECOMMENDED (OPTION A): Cut the 3-1/4\" × 29-3/8\" East corner stile from the Stick 2 base offcut so both East and South corner stiles show a full 2-1/2\" face.", "RECOMENDADO (OPCIÓN A): Cortar montante Este de esquina de 3-1/4\" × 27-1/8\" del sobrante del Tramo 2 para que ambas caras visibles midan 2-1/2\"."))}</div>'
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
        f'    <div class="note-box nb-warn">{htxt(tr(lang, "FASTENING (NO ADHESIVE, NO GLUE): base and stiles nailed with 2-1/2\" 15-ga stainless finish nails into studs; rail pinned; 2\" stainless nails at 12\" O.C. on the cap; 1-1/2\" 18-ga stainless brads on beads and under-cap moulding.", "PROGRAMA DE CLAVADO: Inox 2-1/2\" cal. 15 o 16 en base, riel y montantes; inox 2\" cada 12\" en nariz; clavillos inox 1-1/2\" cal. 18 en junquillos y moldura."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-07", 7, total, kicker,
            tr(lang, 'BW-07 — Floor-to-Cap 43" Section (7-1/4" Pine Base & Stainless Fastening) & Sight-Opening Detail', 'BW-07 — Corte de Piso a Tapa 43" (Base Pino 7-1/4" y Clavado Inoxidable) y Detalle de Paño Libre'),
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
        f'    <div class="note-box nb-warn">{htxt(tr(lang, "FINISHING ORDER: fill nail holes, let dry, sand, spot-prime, then 2 coats of enamel (shade and sheen OPEN). Pull the floor shims and run the silicone joints last.", "ORDEN DE ACABADO: Resanar clavos, lijar, sellar y aplicar acrílico en madera primero, dar 2 manos de esmalte alquídico, curar, retirar calzas y aplicar silicona 100% al final."))}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-08", 8, total, kicker,
            tr(lang, 'BW-08 — Four Cap-End Terminations & Item 3: Wainscot Meets the 35" Tile Edges (Same Flat-Wall Joint West & East)', 'BW-08 — Cuatro Remates de Tapa Superior y Junta de Movimiento Pino-Azulejo de 1/8" a 35"'),
            tr(lang, "Terminations & Tile Joint", "Remates y Junta Húmeda"),
            bw08_body, ftr_l, ftr_r,
        )
    )

    # ---- BW-09: Proportional 18-Stick x 96" Cut-Yield Map + Kerf-Verified Table ----
    def _fr(x):
        from fractions import Fraction
        q = Fraction(x).limit_denominator(16); w = int(q); r = q - w
        return f'{w}-{r.numerator}/{r.denominator}"' if (w and r) else (f'{w}"' if not r else f'{r.numerator}/{r.denominator}"')
    def _cuts(st):
        from collections import Counter
        lab = [tr(lang, c["label_en"], c["label_es"]) for c in st["cuts"]]
        if st["group"] == "bead":
            cnt = Counter(_fr(c["len_in"]) for c in st["cuts"])
            return " + ".join(f"{n} × {k}" for k, n in cnt.items())
        if st["group"] == "stile":
            return f'3 × {_fr(st["cuts"][0]["len_in"])}'
        return " + ".join(lab)
    sk_rows = [
        (st["no"], tr(lang, st["type_en"], st["type_es"]),
         _cuts(st), st["offcut_frac"])
        for st in data["sticks_18_schedule"]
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
        f'        <li><strong>{htxt(tr(lang, "Corner Stile & Caps:", "Esquina y Tapas:"))}</strong> {htxt(tr(lang, "Stick 2 base offcut gives the 3-1/4\" × 29-3/8\" East corner stile. Caps are 1×2 boards laid flat (Sticks 9–10), no ripping.", "Sobrante Tramo 2 (63-1/2\"×9-1/2\") da montante esquina Este (3-1/4\"×27-1/8\") y nariz Este (47\"×1-1/2\"). Sobrante Tramo 8 (63-1/2\"×5-1/2\") se corta a lo largo en dos tiras de 1-1/2\": nariz Oeste 45-3/8\" (Tira 1) y nariz Sur 31-1/8\" (Tira 2)."))}</li>'
        f'        <li><strong>{htxt(tr(lang, "Under-Cap Boards (OPEN, BW-10):", "Moldura bajo tapa:"))}</strong> {htxt(tr(lang, "Not in these 18 sticks; OPEN choice. A uses the owned cove; B1, B2, C1 add 2 boards; C2 adds 2 boards of 8167 and 1×3 caps.", ""))}</li>'
        '      </ul>'
        '    </div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "HOLD CUTTING UNTIL 3 TAPES PASS:", "PAUSA DE CORTE HASTA 3 MEDIDAS EN OBRA:"))}</strong> '
        f'{htxt(tr(lang, "Adjust cuts to the taped clear spans; seal every fresh cut end before nailing.", "Ajustar cortes a los 3 claros medidos; aplicar 2 manos de goma laca o aceite en cada corte nuevo antes de clavar."))}</div>'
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

    # ---------- BW-10: under-cap moulding options (OPEN) ----------
    uco = data["under_cap_options"]
    uc_rows = "".join(
        f'<tr><td class="nowrap"><strong>{htxt(o["name_en"])}</strong></td><td>{htxt(o["profile_en"])}</td>'
        f'<td>{htxt(o["lip_en"])}</td><td>{htxt(o["buy_en"])}</td></tr>'
        for o in uco["options"]
    )
    bw10_body = (
        '<div class="card" style="width:100%;">'
        f'  <div class="svg-wrap" style="height:436px;">{svgd.svg_under_cap_options(data, lang, 1000, 430)}</div>'
        '</div>'
        '<div class="body-row" style="margin-top:8px;">'
        '  <div class="card" style="flex:1.4;">'
        f'    <table class="compact-tbl"><thead><tr><th style="width:20%;">{htxt(tr(lang, "Option", "Opción"))}</th><th>{htxt(tr(lang, "Profile (solid wood, 0 MDF)", "Perfil"))}</th><th style="width:20%;">{htxt(tr(lang, "Lip under the cap", "Vuelo"))}</th><th style="width:30%;">{htxt(tr(lang, "Boards to buy", "Comprar"))}</th></tr></thead><tbody>{uc_rows}</tbody></table>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div><h2>{htxt(tr(lang, "Cut Map (B1, B2, C1, C2)", "Mapa de Corte"))}</h2><ul class="tight">' + "".join(f'<li>{htxt(x)}</li>' for x in uco["cut_map_en"]) + '</ul></div>'
        f'    <div class="note-box nb-warn"><strong>{htxt(tr(lang, "FASTENING:", "FIJACIÓN:"))}</strong> {htxt(uco["fasten_en"])}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-10", 10, total, kicker,
            tr(lang, 'BW-10 — Under-Cap Moulding Options (OPEN Owner Choice): Profiles, Lip & Boards to Buy', 'BW-10 — Opciones de Moldura Bajo la Tapa (ABIERTO)'),
            tr(lang, "Under-Cap Options · Equal Scale", "Opciones · Escala Igual"),
            bw10_body, ftr_l, ftr_r,
            f'<div class="gate-bar"><strong>{htxt(tr(lang, "OPEN — DO NOT BUY OR CUT UNDER-CAP MOULDING YET:", "ABIERTO:"))}</strong> {htxt(tr(lang, "The owner picks A, B1, B2, C1 or C2. The cap top stays at 43\" in every option; nothing else on the wall changes.", "La propietaria elige."))}</div>',
        )
    )

    # ---------- BW-11: East toilet wall tile-to-wainscot transition mock-up ----------
    et_notes = [
        ("1", tr(lang, '2×6 bullnose (kept) runs the full height of the 35" edge, floor to 93-1/4".', 'Bullnose 2×6 a toda altura.')),
        ("2", tr(lang, 'Below 43": end stile stops 1/8" off the bullnose; pine sits about 3/8" proud of the tile; Frost silicone tooled flat at tile depth (BW-08, 8B).', 'Bajo 43": montante a 1/8".')),
        ("3", tr(lang, 'At 43": the cap and under-cap moulding end in a 45° mitered self-return, 1/8" short of the bullnose. No cap runs onto the tile.', 'A 43": retorno a 45°.')),
        ("4", tr(lang, 'Above 43": the bullnose ends on painted drywall. Paint the wall first, then a small Frost silicone bead (section below).', 'Sobre 43": bullnose contra muro pintado.')),
        ("5", tr(lang, '2×2 corner piece at the top outer tip (93-1/4").', 'Esquina 2×2 arriba.')),
        ("6", tr(lang, 'Toilet sits in front of Bay 2. Pull it for the wainscot; before reset, check the tank clears the finished pine and bead.', 'Inodoro frente al panel 2.')),
        ("7", tr(lang, 'Toilet outlet centered at 15-1/2" in Bay 3 (plate direction OPEN).', 'Contacto a 15-1/2" en panel 3.')),
    ]
    et_list = "".join(f'<li><strong>{n}</strong> {htxt(x)}</li>' for n, x in et_notes)
    bw11_body = (
        '<div class="body-row">'
        '  <div class="card" style="width:654px; flex-shrink:0;">'
        f'    <div class="svg-wrap" style="height:566px;">{svgd.svg_east_transition_mockup(data, lang, 640, 560)}</div>'
        '  </div>'
        '  <div class="card" style="flex:1; justify-content:space-between;">'
        f'    <div><h2>{htxt(tr(lang, "What happens at each numbered point", "Puntos numerados"))}</h2><ul class="tight">{et_list}</ul></div>'
        f'    <div class="svg-wrap" style="height:214px;">{svgd.svg_east_transition_section(data, lang, 300, 210)}</div>'
        '  </div>'
        '</div>'
    )
    sheets.append(
        sheet_wrap(
            "BW-11", 11, total, kicker,
            tr(lang, 'BW-11 — East Toilet Wall: Where the Tile Meets the Board & Batten (Mock-Up)', 'BW-11 — Muro Este: Azulejo y Lambrín (Maqueta)'),
            tr(lang, "East Transition · Equal Scale", "Transición Este · Escala Igual"),
            bw11_body, ftr_l, ftr_r,
            f'<div class="ok-bar"><strong>{htxt(tr(lang, "FOR THE TILE EDGE:", "PARA EL BORDE DEL AZULEJO:"))}</strong> {htxt(tr(lang, "Tile stops at 35\" from the North wall, from the floor to 93-1/4\", with the 2×6 bullnose on that edge. The wainscot starts 1/8\" past it and stops at 43\". Above 43\" the bullnose meets painted wall.", "Azulejo a 35\"."))}</div>',
        )
    )

    doc_title = data["titles"]["builder"][lang]
    return f'<!DOCTYPE html>\n<html lang="{lang}">\n<head><meta charset="utf-8"><title>{esc(doc_title)}</title><style>{CSS}</style></head>\n<body>\n' + "".join(sheets) + "</body></html>\n"



def build_guided_html(data: Dict[str, Any], lang: str = "en") -> str:
    """Guided edition: design intro + exploded stack + room locator, then Parts 1-5 (one wall per part)."""
    W = data["walls"]
    total = 8
    kicker = '1231 11TH AVENUE · UNIT 4 BATHROOM · 43" PINE WAINSCOT · GUIDED PLAN REV R7'
    ftr_l = "1231 11th Ave Unit 4 Bathroom · Guided Plan Rev R7 (2026-12-16) · Staged Draft"
    ftr_r = "43\" Pine Wainscot · English"

    def ul(items):
        return '<ul class="tight">' + "".join(f"<li>{htxt(i)}</li>" for i in items) + "</ul>"

    def fit(svg, h_px):
        m = re.search(r'width="(\d+(?:\.\d+)?)" height="(\d+(?:\.\d+)?)"', svg)
        w0, h0 = float(m.group(1)), float(m.group(2))
        return svg[:m.start()] + f'width="{w0 * h_px / h0:.0f}" height="{h_px:.0f}"' + svg[m.end():]

    def part(sid, idx, title, sub, svgs, steps, tools, mats, note=""):
        cards = "".join(f'<div class="card" style="flex:0 0 auto; padding:4px;"><div class="svg-wrap">{s}</div></div>' for s in svgs)
        cols = (
            f'<div class="card" style="flex:2;"><h2>Steps</h2>{ul(steps)}</div>'
            f'<div class="card" style="flex:1;"><h2>Tools</h2>{ul(tools)}</div>'
            f'<div class="card" style="flex:1;"><h2>Materials for this part</h2>{ul(mats)}'
            + (f'<div class="note-box nb-open">{htxt(note)}</div>' if note else "")
            + '</div>'
        )
        body = (f'<div class="body-col"><div class="body-row" style="flex:0 0 auto; justify-content:center;">{cards}</div>'
                f'<div class="body-row" style="flex:1;">{cols}</div></div>')
        return sheet_wrap(sid, idx, total, kicker, title, sub, body, ftr_l, ftr_r)

    sheets: List[str] = []
    intro = (
        '<div class="body-row">'
        f'<div class="card" style="flex:0 0 auto;"><div class="svg-wrap">{svgd.svg_exploded_stack(data, lang, 400, 540)}</div></div>'
        f'<div class="card" style="flex:0 0 auto;"><div class="svg-wrap">{re.sub(r'width="530" height="548"', 'width="420" height="434"', svgd.svg_key_plan(data, lang, 530, 548), count=1)}</div></div>'
        '<div class="card" style="flex:1;"><h2>The design</h2>'
        + ul([
            'Painted pine panel wainscot, 43" high, on the three dry walls: West (sink), East (toilet) and the South pier by the door.',
            'The cap is a flat 1×2 ledge with its top at 43", tucked under the window sill (the sill\'s bottom is at 43").',
            'Each wall has tall bays framed by 1×3 stiles, with a mitered pine bead inside every bay.',
            'Tile stops 35" out from the North back wall on both sides; the wainscot meets it with a 1/8" silicone joint (Item 3).',
            'No adhesive and no glue anywhere: nails only, into studs.',
        ])
        + '<h2>How to use this guide</h2>'
        + ul(['Do Parts 1–5 in order.', 'Each part shows the drawing first, then short steps.', 'Measure on site before cutting; the cut list is on the Builder Plan.'])
        + '</div></div>'
    )
    sheets.append(sheet_wrap("G-00", 1, total, kicker, "Start Here — The Design, the 6 Layers & Where Each Wall Is", "Design Intro", intro, ftr_l, ftr_r))
    tools_base = ["Tape measure & pencil", "Mitre saw", "Level & laser", "15-ga finish nailer", "Stud finder", "Dust control (HEPA vacuum)"]
    sheets.append(part("G-01", 2, "Part 1 — Before You Cut: Edges, Tapes & the Base on All Three Walls", "Part 1 of 5",
        [fit(svgd.svg_wall_section_43(data, lang, 470, 530), 470), fit(svgd.svg_exploded_stack(data, lang, 400, 540), 470)],
        ["Wait until the window sill (bottom at 43\"), the door casing and the 35\" tile edges are in.",
         f'Tape the three clear spans: West (~45-1/2\"), East (~47-1/8\"), South clear wood. Write them here: West ____ in. · East ____ in. · South ____ in.',
         "Set 1/8\" shims on the floor along each wall.",
         "Cut the 1×8 base to the taped spans. Seal every fresh cut end.",
         "Nail the base into studs with 2-1/2\" 15-ga stainless finish nails. No adhesive.",
         "Check: top of base = 7-3/8\" above the finished floor."],
        tools_base, ["1×8 primed pine base (2 boards)", "1/8\" floor shims", "2-1/2\" 15-ga stainless finish nails", "Wood sealer for cut ends"]))
    sheets.append(part("G-02", 3, "Part 2 — West Wall (Sink Wall)", "Part 2 of 5",
        [fit(svgd.svg_west_elevation(data, lang), 452), fit(svgd.svg_wood_to_tile_joint(data, lang, 410, 530), 452)],
        ["Stile 4 (North, at the tile) stops 1/8\" short of the bullnose; the pine sits about 3/8\" proud of the tile (detail 8A).",
         "Nail 4 stiles, 29-3/8\" long, into studs at the marks on the drawing. Pin the 1×6 rail on top (36-3/4\" to 42-1/4\").",
         "Sink pad: hidden 3/4\" pine pad in Bay 2, primed all 6 sides, nailed to the sink blocking flush with Stiles 2 and 3, behind the hanger bolts (stops the bolts cracking the porcelain).",
         "Before mounting the sink: no back lip above 36-3/4\"; faucet spout no higher than about 41-1/2\".",
         "Sill: its left end overhangs ~1\" past the tile line. If its bottom reads 42-7/8\", trim 1/8\" off all stiles. If a new sill sits above 43\", keep the cap at 43\" with a 45° return.",
         "Keep the vanity outlet clear: horizontal, below the 50\" mirror cabinet."],
        tools_base, ["1×3 stiles (4)", "1×6 top rail, 45-3/8\"", "3/4\" pine pad (from an offcut)", "Stainless finish nails"],
        "Cap top at 43\" tucks under the window sill; never raise it to the sill top."))
    sheets.append(part("G-03", 4, "Part 3 — East Wall (Toilet Wall)", "Part 3 of 5",
        [svgd.svg_east_elevation(data, lang), svgd.svg_wood_to_tile_joint(data, lang, 410, 530)],
        ["Pull the toilet for now; reset it after the East wainscot is done.",
         "The East wall is already closed flat with the shower board: no furring step.",
         "Nail stiles with 2-1/2\" 15-ga stainless finish nails into studs.",
         "At the tile: same joint as the West (detail 8B): stile 1/8\" off the bullnose, pine about 3/8\" proud.",
         "Toilet outlet: centered at 15-1/2\" in Bay 3 (horizontal or vertical: open).",
         "Run the East cap all the way to the corner."],
        tools_base, ["1×3 stiles (3) + corner stile", "1×6 top rail, 47\"", "Stainless finish nails", "Flush box extender (toilet outlet)"],
        "Check tank clearance to the finished pine before resetting the toilet."))
    sheets.append(part("G-03B", 5, "Part 3 (continued) — Where the East Tile Meets the Wainscot", "Part 3 of 5",
        [fit(svgd.svg_east_transition_mockup(data, lang, 640, 560), 470), svgd.svg_east_transition_section(data, lang, 300, 210)],
        ["(1) The 2×6 bullnose runs the full height of the 35\" edge, floor to 93-1/4\".",
         "(2) Below 43\": end stile 1/8\" off the bullnose; pine about 3/8\" proud; Frost silicone flat at the tile face.",
         "(3) At 43\": cap and under-cap moulding end in a 45° return, 1/8\" short of the bullnose.",
         "(4) Above 43\": the bullnose ends on painted wall. Paint first, then a small Frost silicone bead.",
         "(5) 2×2 corner piece at the top outer tip. (6)(7) Toilet in front of Bay 2; outlet in Bay 3."],
        ["Caulk gun", "Painter's tape", "Sanding block"], ["Frost 100% silicone", "Wall paint (shade OPEN)"],
        "For the tile edge: tile stops at 35\" from the North wall, floor to 93-1/4\"."))
    sheets.append(part("G-04", 6, "Part 4 — South Pier & the Southeast Corner", "Part 4 of 5",
        [svgd.svg_south_elevation(data, lang), svgd.svg_se_corner_plan(data, lang, 445, 530)],
        ["Set the 3-1/4\" East corner stile first so the South face shows 2-1/2\".",
         "Tape the South clear wood: 28\" or wider = 2 bays; under 28\" = 1 bay.",
         "Nail 3 stiles (2-bay) or 2 stiles (1-bay) into studs.",
         "Pin the 1×6 South rail.",
         "South cap butts the East cap: cut it 31-1/8\"."],
        tools_base, ["1×3 stiles (3)", "1×6 top rail, 31-7/8\"", "Stainless finish nails"]))
    sheets.append(part("G-05", 7, "Part 5 — Beads, Cap, Under-Cap, Paint & Silicone", "Part 5 of 5",
        [svgd.svg_typical_bay_detail(data, lang, 470, 530), svgd.svg_four_cap_terminations(data, lang, 540, 530)],
        ["Miter a pine bead frame for every bay; pin with 1-1/2\" 18-ga stainless brads.",
         "Lay the 1×2 cap flat at 43\"; nail with 2\" stainless at 12\" O.C.",
         "Under-cap moulding: wait for the owner's pick (next page). The cap top stays at 43\" either way.",
         "Fill nail holes, let dry, sand, spot-prime, then 2 coats of enamel.",
         "Pull the floor shims. Silicone last: Warm Gray at the floor, Frost at the tile."],
        ["Mitre saw", "18-ga brad nailer", "Coping saw", "Sanding block", "Brushes & roller", "Caulk gun"],
        ["Pine bead (8 boards)", "1×2 cap (2 boards)", "Under-cap moulding (OPEN)", "Filler, primer, enamel", "Warm Gray & Frost silicone"],
        "OPEN — paint shade and sheen."))
    uco = data["under_cap_options"]
    sheets.append(part("G-05B", 8, "Part 5 (continued) — Under-Cap Moulding: Owner's Choice (OPEN)", "Part 5 of 5",
        [svgd.svg_under_cap_options(data, lang, 1000, 430)],
        ["Don't buy or cut under-cap moulding until the owner picks A, B1, B2, C1 or C2."] + uco["cut_map_en"][:2] + [uco["fasten_en"]],
        ["Mitre saw", "18-ga brad nailer", "Coping saw (Option A)"],
        [o["name_en"] + ": " + o["buy_en"] for o in uco["options"]],
        "OPEN — owner's choice. Cap top stays at 43\"."))
    title = data["titles"]["guided"]["en"]
    return f'<!DOCTYPE html>\n<html lang="en">\n<head><meta charset="utf-8"><title>{esc(title)}</title><style>{CSS}</style></head>\n<body>\n' + "".join(sheets) + "</body></html>\n"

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
        # English first (Tisa 2026-12-14): no Spanish edition until she approves.
        ("builder-en.html", build_builder_html(data, photos, "en")),
        ("guided-en.html", build_guided_html(data, "en")),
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
