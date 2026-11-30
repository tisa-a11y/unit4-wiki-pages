#!/usr/bin/env python3
"""Deterministic Static Printable Letter PDF Generator for Unit 4 Interactive Plans.

Renders clean, static, multi-page landscape Letter HTML + PDF reference plans (`_EN.pdf` & `_ES.pdf`)
for the 6 interactive plans that lacked up-to-date dedicated static PDFs in `documents/<room>/`:
  1. dining-subpanel    -> documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_{EN,ES}.pdf
  2. kitchen-west-ks4   -> documents/kitchen/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_{EN,ES}.pdf
  3. kitchen-floor-plan -> documents/kitchen/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_{EN,ES}.pdf
  4. attic-hatch        -> documents/attic/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_{EN,ES}.pdf
  5. hvac-layout        -> documents/hvac/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_{EN,ES}.pdf
  6. murphy-door        -> documents/laundry/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_{EN,ES}.pdf

Captures each tab's live 1:1 programmatic <svg> directly from the plan renderer in headless Chromium
(unwrapped inside .svg-box for 100% full-card vector scaling), pairs it with clean static step/table
specifications + scannable QR stamp, and prints via Google Chrome headless.
"""
from __future__ import annotations

import asyncio
import html
import os
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import usability_gate as gate  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

SMB_ROOT = Path("/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4")
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PLAN_SPECS: List[Dict[str, Any]] = [
    {
        "plan_id": "dining-subpanel",
        "url_path": "/plans/dining-subpanel/",
        "doc_subdir": "electrical",
        "smb_subdir": "electrical",
        "base_name": "2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9",
        "sheet_prefix": "DS",
        "rev_label": "Rev R9.3 · 2026-11-30",
        "title_en": "Unit 4 Dining Subpanel — 20-Space Breaker Schedule & 7 Attic J-Boxes",
        "title_es": "Unidad 4 Subtablero Comedor — Tabla de 20 Espacios y 7 Cajas en Ático",
        "kicker_en": "1231 11th Ave Unit 4 · Electrical Subpanel Reference Plan (Eaton BRP20L125G · 15 Active + 5 Spares)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible del Subtablero Comedor (Eaton BRP20L125G · 15 Activos + 5 Libres)",
    },
    {
        "plan_id": "kitchen-west-ks4",
        "url_path": "/plans/kitchen-west-ks4/",
        "doc_subdir": "kitchen",
        "smb_subdir": "kitchen",
        "base_name": "2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4",
        "sheet_prefix": "KS4",
        "rev_label": "Rev R4 · 2026-11-30",
        "title_en": "Unit 4 Kitchen — West Range & Vent Hood Wall Plan (1:1 Scale)",
        "title_es": "Unidad 4 Cocina — Plano Muro Oeste de Estufa y Campana (Escala 1:1)",
        "kicker_en": "1231 11th Ave Unit 4 · Kitchen West Wall Reference Plan (Viking 30\" Range + Zephyr ZSA-E30AS Hood)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible Muro Oeste Cocina (Estufa Viking 30\" + Campana Zephyr)",
    },
    {
        "plan_id": "kitchen-floor-plan",
        "url_path": "/plans/kitchen-floor-plan/",
        "doc_subdir": "kitchen",
        "smb_subdir": "kitchen",
        "base_name": "2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4",
        "sheet_prefix": "KF",
        "rev_label": "Rev R4 · 2026-11-30",
        "title_en": "Unit 4 Kitchen — Floor Plan, Wall Elevations & Cabinet Schedule",
        "title_es": "Unidad 4 Cocina — Planta, Alzados por Muro y Lista de Gabinetes",
        "kicker_en": "1231 11th Ave Unit 4 · Kitchen Layout & Cabinetry Reference Plan (147\" × 126-1/4\" · 1:1 Scale)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible de Planta y Gabinetes de Cocina (147\" × 126-1/4\")",
    },
    {
        "plan_id": "attic-hatch",
        "url_path": "/plans/attic-hatch/",
        "doc_subdir": "attic",
        "smb_subdir": "attic",
        "base_name": "2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6",
        "sheet_prefix": "AH",
        "rev_label": "Rev R6 · 2026-11-30",
        "title_en": "Unit 4 Attic Access — Door 4 Hatch, 24\" Walkway & 4-Sheet OSB Cut Plan",
        "title_es": "Unidad 4 Acceso Ático — Escotilla Puerta 4, Pasillo 24\" y Corte 4 Hojas OSB",
        "kicker_en": "1231 11th Ave Unit 4 · Attic Hatch & Catwalk Reference Plan (24\" × 36\" Clear · Cut Hold Active)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible Escotilla del Ático y Pasillo (24\" × 36\" Libres)",
    },
    {
        "plan_id": "hvac-layout",
        "url_path": "/plans/hvac-layout/",
        "doc_subdir": "hvac",
        "smb_subdir": "hvac",
        "base_name": "2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5",
        "sheet_prefix": "HV",
        "rev_label": "Rev R5 · 2026-11-30",
        "title_en": "Unit 4 Heating / HVAC — Attic Furnace, Room Ducts & Sidewall Exhaust Plan",
        "title_es": "Unidad 4 Calefacción / HVAC — Calefactor en Ático, Ductos y Salida Lateral",
        "kicker_en": "1231 11th Ave Unit 4 · HVAC Reference Plan (66\" Flat-Roof Attic · Zero Roof Penetrations)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible de Calefacción y Ductos (Cero Cortes en Techo Plano)",
    },
    {
        "plan_id": "murphy-door",
        "url_path": "/plans/murphy-door/",
        "doc_subdir": "laundry",
        "smb_subdir": "laundry",
        "base_name": "2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3",
        "sheet_prefix": "MD",
        "rev_label": "Rev R3 · 2026-11-30",
        "title_en": "Unit 4 Laundry & Hallway B — 5-Panel Murphy Bookcase Door & Vent Plan",
        "title_es": "Unidad 4 Lavandería y Puerta B — Puerta Librero Murphy y Ventilación",
        "kicker_en": "1231 11th Ave Unit 4 · Murphy Bookcase Door Reference Plan (Move LG WashTower In Before Hanging)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible Puerta Librero Murphy (Meter WashTower Antes de Colgar)",
    },
]

EXTRACT_TAB_JS = r"""
() => {
  const root = document.getElementById('u4hBody') || document.getElementById('u4gBody') || document.body;
  const holdEl = document.getElementById('u4hHoldStrip') || document.getElementById('u4gHoldStrip');
  let holdText = holdEl ? holdEl.innerText.replace(/\s+/g, ' ').trim() : '';
  holdText = holdText.replace(/\s*Need (?:ductwork|framing)[^.]*→\s*$/i, '').replace(/\s*¿Necesitas[^?]*\?[^→]*→\s*$/i, '').trim();

  function cleanStaticCopy(s) {
    return String(s || '')
      .replace(/\s+/g, ' ')
      .replace(/[·—\-]\s*(?:Drag|Tap|Click|Arrastra|Toca|Haz clic)\b[^.]*$/i, '')
      .trim();
  }

  // Find primary visible SVG inside content root (excluding tiny icons/QR/zoom buttons)
  let bestSvg = '';
  const svgs = [...root.querySelectorAll('svg')];
  let bestArea = 0;
  for (const s of svgs) {
    if (s.closest('.u4-zoom-bar, .u4h-topbar, .u4h-print-qr-stamp, .u4h-tab-nav-shell, button')) continue;
    const r = s.getBoundingClientRect();
    const vb = s.getAttribute('viewBox') || '';
    let area = r.width * r.height;
    if (area < 400 && vb) {
      const parts = vb.trim().split(/[\s,]+/).map(Number);
      if (parts.length === 4 && parts[2] > 60 && parts[3] > 60) area = parts[2] * parts[3];
    }
    if (area > bestArea) {
      bestArea = area;
      const clone = s.cloneNode(true);
      clone.querySelectorAll('#ks4HoodGrip, #ks4HoodHit, .no-print').forEach(n => n.remove());
      clone.querySelectorAll('text').forEach(tx => {
        const t = (tx.textContent || '').trim();
        if (/^(?:DRAG|ARRASTRAR|Tap any point|Toca un punto|DRAG FURNACE)/i.test(t) || t.indexOf('↕ DRAG') >= 0) {
          tx.remove();
        } else if (t.indexOf('· DRAG ') >= 0) {
          tx.textContent = t.split('· DRAG ')[0].trim();
        } else if (t.indexOf('· ARRASTRA ') >= 0) {
          tx.textContent = t.split('· ARRASTRA ')[0].trim();
        }
      });
      clone.removeAttribute('style');
      clone.removeAttribute('width');
      clone.removeAttribute('height');
      if (!clone.getAttribute('xmlns')) clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
      if (!clone.getAttribute('preserveAspectRatio')) clone.setAttribute('preserveAspectRatio', 'xMidYMid meet');
      bestSvg = clone.outerHTML;
    }
  }

  // Title & subtitle
  const hEl = root.querySelector('.sheet-title, h2.u4h-title, h1.u4h-title, h2, h1');
  const subEl = root.querySelector('.sheet-sub, .u4h-sub, .u4h-datum-strip > span');
  const stepTitle = hEl ? cleanStaticCopy(hEl.innerText) : '';
  const stepSub = subEl ? cleanStaticCopy(subEl.innerText) : '';

  // Structured sections: KPIs, 5-slot crew blocks, checklist items, tables, callouts
  const kpis = [...root.querySelectorAll('.u4h-kpi, .ks4-readout-item, .stat-pill')].slice(0, 4).map(k => ({
    lbl: (k.querySelector('.u4h-kpi-lbl, .stat-lbl') || {}).innerText || '',
    val: (k.querySelector('.u4h-kpi-val, .stat-val') || {}).innerText || '',
    sub: (k.querySelector('.u4h-kpi-sub, .stat-sub') || {}).innerText || ''
  })).filter(x => x.lbl || x.val);

  const slots = [];
  for (const slotName of ['where', 'grab', 'guard', 'check']) {
    const el = root.querySelector(`[data-crew-slot="${slotName}"]`);
    if (el) {
      const c = el.cloneNode(true);
      c.querySelectorAll('button, .u4h-pager-btn').forEach(b => b.remove());
      const kEl = c.querySelector('.u4h-slot-k, strong, .slot-lbl');
      let txt = '';
      if (kEl) {
        const kTxt = kEl.innerText.replace(/\s+/g, ' ').replace(/:$/, '').trim();
        kEl.remove();
        const vTxt = c.innerText.replace(/\s+/g, ' ').trim();
        txt = kTxt && vTxt ? `${kTxt}: ${vTxt}` : (kTxt || vTxt);
      } else {
        txt = c.innerText.replace(/\s+/g, ' ').trim();
      }
      if (txt) slots.push({ kind: slotName, text: txt });
    }
  }

  const actions = [...root.querySelectorAll('.u4h-check-row, label.u4b-check, .step-check-item, .check-row')].slice(0, 10).map(a =>
    a.innerText.replace(/\s+/g, ' ').trim()
  ).filter(Boolean);

  // Extract up to 2 clean data tables (converting inputs/selects to static values)
  const tables = [...root.querySelectorAll('table')].slice(0, 2).map(tbl => {
    const rows = [];
    for (const tr of [...tbl.querySelectorAll('tr')].slice(0, 22)) {
      const cells = [...tr.querySelectorAll('th, td')].map(td => {
        const clone = td.cloneNode(true);
        clone.querySelectorAll('input').forEach(inp => {
          const span = document.createElement('span');
          span.textContent = inp.type === 'checkbox' ? '☐' : (inp.value || inp.placeholder || '—');
          inp.replaceWith(span);
        });
        clone.querySelectorAll('select').forEach(sel => {
          const span = document.createElement('span');
          span.textContent = (sel.options && sel.options[sel.selectedIndex]) ? sel.options[sel.selectedIndex].text : '';
          sel.replaceWith(span);
        });
        clone.querySelectorAll('button').forEach(b => b.remove());
        return {
          tag: td.tagName.toLowerCase(),
          text: clone.innerText.replace(/\s+/g, ' ').trim()
        };
      });
      if (cells.some(c => c.text)) rows.push(cells);
    }
    return rows;
  }).filter(r => r.length > 0);

  // Fallback bullet/callout notes (including KS4 .key-facts li and .calc-row)
  const seenB = new Set();
  const bullets = [...root.querySelectorAll('.key-facts li, .u4h-callout, .u4h-status, .status-strip, .calc-row, .equip-card, .u4h-info-box li, .sheet-card li')]
    .map(el => el.innerText.replace(/\s+/g, ' ').trim())
    .filter(t => {
      if (t.length <= 6 || t.length >= 520 || seenB.has(t)) return false;
      seenB.add(t);
      return true;
    })
    .slice(0, 9);

  const qrSvg = (window.U4PlanNav && typeof window.U4PlanNav.generateQrSvg === 'function')
    ? window.U4PlanNav.generateQrSvg('https://tisa-a11y.github.io/unit4-wiki-pages/#plan:' + window.U4PlanNav.getPlanId(), 40)
    : '';

  return { holdText, bestSvg, stepTitle, stepSub, kpis, slots, actions, tables, bullets, qrSvg };
}
"""

STATIC_SHEET_CSS = """
@page { size: letter landscape; margin: 0.28in; }
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; background: #ffffff; color: #0f172a;
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", "Helvetica Neue", Arial, sans-serif;
  font-size: 8.1pt; line-height: 1.28;
  -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.sheet-page {
  width: 10.44in; height: 7.92in; padding: 0.02in;
  display: flex; flex-direction: column; justify-content: space-between;
  page-break-after: always; break-after: page; overflow: hidden; position: relative;
}
.sheet-page:last-child { page-break-after: auto; break-after: auto; }
.hdr {
  display: flex; justify-content: space-between; align-items: center;
  background: #f1f6f3; border: 1.3px solid #b9cec2; border-radius: 5px;
  padding: 4px 9px; margin-bottom: 4px; flex-shrink: 0; gap: 10px;
}
.hdr-left { flex: 1; min-width: 0; }
.hdr-left .kicker {
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 6.2pt; font-weight: 800; letter-spacing: 0.03em;
  text-transform: uppercase; color: #1e3a2f;
}
.hdr-left h1 { margin: 1.5px 0 0 0; font-size: 10.2pt; line-height: 1.15; color: #0f172a; }
.hdr-right-wrap { display: flex; align-items: center; gap: 7px; flex-shrink: 0; }
.hdr-right {
  text-align: right; font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 6.3pt; color: #334155; line-height: 1.22;
}
.sheet-badge {
  display: inline-block; background: #1f5f7a; color: #ffffff;
  font-weight: 800; font-size: 8.0pt; padding: 1px 7px; border-radius: 4px; margin-bottom: 1.5px;
}
.qr-box {
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  background: #ffffff; border: 1.1px solid #1f5f7a; border-radius: 4px; padding: 1.5px;
  text-decoration: none; flex-shrink: 0;
}
.qr-box svg { width: 38px; height: 38px; display: block; }
.qr-cap {
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 4.5pt; font-weight: 800; color: #1f5f7a; line-height: 1; margin-top: 1px;
}
.hold-bar {
  background: #fffbeb; border: 1.1px solid #e5b869; border-left: 5px solid #b45309;
  border-radius: 4px; padding: 3.5px 8px; font-size: 7.2pt; margin-bottom: 4px; flex-shrink: 0;
}
.main-grid {
  display: grid; grid-template-columns: 1.38fr 1fr; gap: 7px; flex: 1; min-height: 0;
}
.main-grid.full-table {
  grid-template-columns: 1fr;
}
.card {
  border: 1px solid #cbd5e1; border-radius: 5px; background: #fafbfa;
  padding: 5px 7px; display: flex; flex-direction: column; min-height: 0; overflow: hidden;
}
.card h2 {
  margin: 0 0 4px 0; font-size: 8.5pt; color: #1f5f7a;
  border-bottom: 1.1px solid #dce3e8; padding-bottom: 2px; flex-shrink: 0;
}
.svg-box {
  flex: 1; display: flex; align-items: center; justify-content: center;
  background: #ffffff; border: 1px solid #dde3e7; border-radius: 4px;
  padding: 3px; min-height: 0; overflow: hidden;
}
.svg-box > svg { width: 100%; height: 100%; max-height: 6.15in; display: block; }
.kpi-row {
  display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 5px; margin-bottom: 5px; flex-shrink: 0;
}
.kpi-cell {
  background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px; padding: 3px 5px;
}
.kpi-lbl { font-size: 5.8pt; font-weight: 800; text-transform: uppercase; color: #475569; font-family: monospace; }
.kpi-val { font-size: 8.8pt; font-weight: 800; color: #0f172a; }
.kpi-sub { font-size: 6.0pt; color: #64748b; }
.slot-box {
  background: #ffffff; border: 1px solid #cbd5e1; border-left: 3.5px solid #1f5f7a;
  border-radius: 4px; padding: 3.5px 6px; margin-bottom: 4px; font-size: 7.1pt;
}
.slot-box.is-guard { border-left-color: #b91c1c; background: #fef2f2; }
.slot-box.is-where { border-left-color: #15803d; }
.chk-list, .bul-list { margin: 2px 0 4px 0; padding-left: 14px; font-size: 7.1pt; }
.chk-list li, .bul-list li { margin-bottom: 2.5px; line-height: 1.24; }
table { width: 100%; border-collapse: collapse; font-size: 6.7pt; margin-bottom: 4px; }
th, td { border: 1px solid #cbd5e1; padding: 2.3px 4px; text-align: left; vertical-align: top; line-height: 1.2; }
th { background: #e3eef2; font-weight: 800; color: #0f172a; font-size: 6.6pt; }
.ftr {
  display: flex; justify-content: space-between; align-items: center;
  font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace;
  font-size: 6.0pt; color: #475569; border-top: 1px solid #cbd5e1; padding-top: 2.5px; margin-top: 3px; flex-shrink: 0;
}
"""


def esc(s: Any) -> str:
    return html.escape(str(s or ""), quote=True)


def build_static_html(spec: Dict[str, Any], lang: str, pages: List[Dict[str, Any]]) -> str:
    is_es = lang == "es"
    doc_title = spec["title_es"] if is_es else spec["title_en"]
    kicker = spec["kicker_es"] if is_es else spec["kicker_en"]
    live_url = f"https://tisa-a11y.github.io/unit4-wiki-pages/#plan:{spec['plan_id']}"
    total = len(pages)

    sheets_html: List[str] = []
    for idx, p in enumerate(pages, 1):
        code = f"{spec['sheet_prefix']}-{idx:02d}"
        tab_lbl = p["tab_label"]
        st_title = p["stepTitle"] or tab_lbl
        qr_block = ""
        if p.get("qrSvg"):
            qr_block = (
                f'<a class="qr-box" href="{esc(live_url)}">'
                f'{p["qrSvg"]}'
                f'<span class="qr-cap">{"VER EN VIVO" if is_es else "LIVE PLAN"}</span></a>'
            )

        hold_html = ""
        if p.get("holdText"):
            hold_html = f'<div class="hold-bar">{esc(p["holdText"][:340])}</div>'

        # Right-hand specification column
        rhs_parts: List[str] = []
        if p.get("kpis"):
            k_cells = "".join(
                f'<div class="kpi-cell"><div class="kpi-lbl">{esc(k["lbl"])}</div>'
                f'<div class="kpi-val">{esc(k["val"])}</div>'
                f'<div class="kpi-sub">{esc(k["sub"])}</div></div>'
                for k in p["kpis"][:3]
            )
            rhs_parts.append(f'<div class="kpi-row">{k_cells}</div>')

        for sl in p.get("slots", []):
            cls = "slot-box is-guard" if sl["kind"] == "guard" else ("slot-box is-where" if sl["kind"] == "where" else "slot-box")
            rhs_parts.append(f'<div class="{cls}">{esc(sl["text"][:320])}</div>')

        if p.get("actions"):
            hdr_act = "Pasos en Orden Exacto" if is_es else "Step-by-Step Execution Order"
            items = "".join(f"<li>☐ {esc(a[:220])}</li>" for a in p["actions"][:8])
            rhs_parts.append(f'<div><strong>{hdr_act}:</strong><ul class="chk-list">{items}</ul></div>')

        for tbl in p.get("tables", []):
            t_rows = []
            for r in tbl[:18]:
                cells_h = "".join(f'<{c["tag"]}>{esc(c["text"][:110])}</{c["tag"]}>' for c in r)
                t_rows.append(f"<tr>{cells_h}</tr>")
            rhs_parts.append(f"<table>{''.join(t_rows)}</table>")

        if not p.get("actions") and not p.get("tables") and p.get("bullets"):
            items_b = "".join(f"<li>{esc(b[:380])}</li>" for b in p["bullets"][:7])
            rhs_parts.append(f'<ul class="bul-list">{items_b}</ul>')

        has_svg = bool(p.get("bestSvg"))
        if has_svg:
            draw_hdr = f"{tab_lbl} — {'Plano Escala 1:1' if is_es else '1:1 Scale Drawing'}"
            if p.get("stepSub"):
                draw_hdr += f" · {p['stepSub'][:95]}"
            spec_hdr = "Especificaciones, Medidas y Verificación" if is_es else "Specifications, Measurements & Field Checks"
            grid_html = (
                f'<div class="main-grid">'
                f'<div class="card"><h2>{esc(draw_hdr)}</h2><div class="svg-box">{p["bestSvg"]}</div></div>'
                f'<div class="card"><h2>{esc(spec_hdr)}</h2>{"".join(rhs_parts)}</div>'
                f'</div>'
            )
        else:
            spec_hdr = f"{tab_lbl} — {'Tabla y Verificación Completa' if is_es else 'Complete Schedule & Verification'}"
            grid_html = (
                f'<div class="main-grid full-table">'
                f'<div class="card"><h2>{esc(spec_hdr)}</h2>{"".join(rhs_parts)}</div>'
                f'</div>'
            )

        ftr_left = (
            f"1231 11th Ave Unit 4 · {doc_title} · {'Cero precios · Cero nombres/fechas fijas' if is_es else 'Zero prices · Zero hardcoded crew/dates'}"
        )
        ftr_right = f"{'Hoja' if is_es else 'Sheet'} {idx} / {total} · {live_url}"

        sheets_html.append(
            f'<section class="sheet-page">'
            f'<header class="hdr">'
            f'<div class="hdr-left"><div class="kicker">{esc(kicker)}</div>'
            f'<h1>{esc(code)} · {esc(st_title)}</h1></div>'
            f'<div class="hdr-right-wrap"><div class="hdr-right">'
            f'<span class="sheet-badge">{esc(code)} ({idx}/{total})</span><br>'
            f'{esc(spec["rev_label"])} · {lang.upper()}</div>{qr_block}</div>'
            f'</header>'
            f'{hold_html}'
            f'{grid_html}'
            f'<footer class="ftr"><span>{esc(ftr_left)}</span><span>{esc(ftr_right)}</span></footer>'
            f'</section>'
        )

    return (
        f"<!DOCTYPE html>\n<html lang=\"{lang}\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{esc(doc_title)} ({lang.upper()})</title>\n"
        f"<style>{STATIC_SHEET_CSS}</style>\n</head>\n<body>\n"
        + "\n".join(sheets_html)
        + "\n</body>\n</html>\n"
    )


def render_pdf_with_chrome(html_path: Path, pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf-no-header",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    if res.returncode != 0 or not pdf_path.is_file() or pdf_path.stat().st_size < 4096:
        raise RuntimeError(f"Chrome PDF print failed for {html_path}: rc={res.returncode} stderr={res.stderr[:400]}")


def copy_or_inplace(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    data = src.read_bytes()
    if dst.is_file() and not dst.is_symlink():
        ino0 = dst.stat().st_ino
        with open(dst, "r+b") as f:
            f.seek(0)
            f.write(data)
            f.truncate()
        assert dst.stat().st_ino == ino0
    else:
        dst.write_bytes(data)


async def capture_all() -> None:
    server, base_url = gate.start_server(ROOT)
    try:
        async with async_playwright() as pw:
            executable = gate.find_chromium_executable()
            browser = await pw.chromium.launch(**({"executable_path": executable} if executable else {}))
            page = await browser.new_page(viewport={"width": 1440, "height": 960})
            await gate.setup_network_stubs(page, base_url)

            for spec in PLAN_SPECS:
                for lang in ("en", "es"):
                    url = f"{base_url}{spec['url_path']}?standalone=1&lang={lang}&theme=light"
                    await page.goto(url)
                    await page.wait_for_load_state("networkidle")
                    await page.wait_for_timeout(220)

                    # Locate primary tablist buttons
                    tab_count = await page.evaluate(
                        """() => {
                            const tl = document.querySelector('#u4hBody [role="tablist"], #u4gBody [role="tablist"], [role="tablist"]');
                            if (!tl) return 0;
                            return tl.querySelectorAll('button, [role="tab"]').length;
                        }"""
                    )
                    captured_pages: List[Dict[str, Any]] = []
                    count = max(1, int(tab_count))
                    for ti in range(count):
                        tab_lbl = await page.evaluate(
                            """(idx) => {
                                const tl = document.querySelector('#u4hBody [role="tablist"], #u4gBody [role="tablist"], [role="tablist"]');
                                if (!tl) return 'Sheet ' + (idx + 1);
                                const btns = [...tl.querySelectorAll('button, [role="tab"]')];
                                if (!btns[idx]) return 'Sheet ' + (idx + 1);
                                btns[idx].click();
                                return btns[idx].innerText.replace(/\\s+/g, ' ').trim();
                            }""",
                            ti,
                        )
                        await page.wait_for_timeout(160)
                        snap = await page.evaluate(EXTRACT_TAB_JS)
                        snap["tab_label"] = tab_lbl
                        captured_pages.append(snap)

                    lang_up = lang.upper()
                    out_dir = ROOT / "documents" / spec["doc_subdir"]
                    out_dir.mkdir(parents=True, exist_ok=True)
                    html_file = out_dir / f"{spec['base_name']}_{lang_up}.html"
                    pdf_file = out_dir / f"{spec['base_name']}_{lang_up}.pdf"

                    html_str = build_static_html(spec, lang, captured_pages)
                    html_file.write_text(html_str, encoding="utf-8")
                    render_pdf_with_chrome(html_file, pdf_file)

                    # Mirror to wiki-pdfs/ and SMB <room>/
                    copy_or_inplace(pdf_file, ROOT / "wiki-pdfs" / pdf_file.name)
                    if SMB_ROOT.is_dir():
                        copy_or_inplace(pdf_file, SMB_ROOT / spec["smb_subdir"] / pdf_file.name)

                    print(f"[OK] {pdf_file.relative_to(ROOT)} ({len(captured_pages)} pages, {pdf_file.stat().st_size:,} bytes)")

            await browser.close()
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    asyncio.run(capture_all())
