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

Captures each tab's live true-proportion programmatic <svg> directly from the plan renderer in headless Chromium
(unwrapped inside .svg-box for 100% full-card vector scaling), pairs it with clean static step/table
specifications + scannable QR stamp, and prints via Google Chrome headless.
"""
from __future__ import annotations

import asyncio
import html
import os
import re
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
        "title_en": "Unit 4 Kitchen — West Range & Vent Hood Wall Plan (true proportion)",
        "title_es": "Unidad 4 Cocina — Plano Muro Oeste de Estufa y Campana (proporción real)",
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
        "kicker_en": "1231 11th Ave Unit 4 · Kitchen Layout & Cabinetry Reference Plan (147\" × 126-1/4\" · true proportion)",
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

  function isVisible(el) {
    if (!el || el.hidden || el.hasAttribute('hidden') || el.closest('[hidden], details:not([open])')) return false;
    const cs = window.getComputedStyle(el);
    return cs && cs.display !== 'none' && cs.visibility !== 'hidden';
  }

  function spacedText(node) {
    if (!node) return '';
    const c = node.cloneNode(true);
    c.querySelectorAll('button, .u4h-pager-btn, [hidden], script, style').forEach(b => b.remove());
    c.querySelectorAll('div, p, li, h1, h2, h3, h4, tr, td, th, .u4h-kv-key, .u4h-kv-val, .u4h-cut-pill, .u4h-item-name, .u4h-item-meta, .u4h-item-note').forEach(b => {
      b.appendChild(document.createTextNode(' '));
    });
    return (c.textContent || '').replace(/\s+/g, ' ').trim();
  }

  let holdText = holdEl ? spacedText(holdEl) : '';
  holdText = holdText.replace(/\s*(?:Need (?:ductwork|framing)|1\. Hatch|2\. Furnace)[^.]*→\s*$/i, '').replace(/\s*(?:¿Necesitas|1\. Escotilla|2\. Calefactor)[^→]*→\s*$/i, '').trim();

  function cleanStaticCopy(s) {
    return String(s || '')
      .replace(/\s+/g, ' ')
      .replace(/[·—\-]\s*(?:Drag|Tap|Click|Arrastra|Toca|Haz clic)\b[^.]*$/i, '')
      .trim();
  }

  // Open any closed breaker-schedule details so DS-02 captures the 20-space table cleanly
  root.querySelectorAll('details').forEach(d => {
    if (d.querySelector('table.u4b-table')) d.open = true;
  });

  // Find primary visible SVG inside content root (excluding tiny icons/QR/zoom buttons)
  let bestSvg = '';
  const svgs = [...root.querySelectorAll('svg')];
  let bestArea = 0;
  for (const s of svgs) {
    if (s.closest('.u4-zoom-bar, .u4h-topbar, .u4h-print-qr-stamp, .u4h-tab-nav-shell, button, details:not([open])')) continue;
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
      clone.querySelectorAll('#ks4HoodGrip, #ks4HoodHit, .no-print, .mur-svg-pill').forEach(n => n.remove());
      clone.querySelectorAll('text').forEach(tx => {
        const t = (tx.textContent || '').trim();
        if (/^(?:DRAG|ARRASTRAR|Tap any point|Toca un punto|DRAG FURNACE)/i.test(t) || t.indexOf('↕ DRAG') >= 0) {
          tx.remove();
        } else if (t.indexOf('· DRAG') >= 0) {
          tx.textContent = t.split('· DRAG')[0].trim();
        } else if (t.indexOf('· MOVER') >= 0) {
          tx.textContent = t.split('· MOVER')[0].trim();
        } else if (t.indexOf('· ARRASTRA') >= 0) {
          tx.textContent = t.split('· ARRASTRA')[0].trim();
        }
      });
      // P4 S1: the sheet is fitted, so labels must not claim a print scale.
      const fixScale = (t0, up) => t0
          .replace(/ESCALA\s*1:1/gi, up ? 'PROPORCIÓN REAL' : 'proporción real')
          .replace(/(TRUE\s+)?1:1\s*SCALE/gi, up ? 'TRUE PROPORTION' : 'true proportion')
          .replace(/TRUE\s+1:1/gi, up ? 'TRUE PROPORTION' : 'true proportion')
          .replace(/\(\s*1:1\s*\)/g, up ? '(TRUE PROPORTION)' : '(true proportion)')
          .replace(/1:1/g, up ? 'PROPORTIONAL' : 'proportional');
      [clone, ...clone.querySelectorAll('*')].forEach(el => {
        ['aria-label', 'title'].forEach(a => {
          const v = el.getAttribute && el.getAttribute(a);
          if (v && v.indexOf('1:1') >= 0) el.setAttribute(a, fixScale(v, v === v.toUpperCase()));
        });
      });
      clone.querySelectorAll('title, desc').forEach(tx => {
        const v = tx.textContent || '';
        if (v.indexOf('1:1') >= 0) tx.textContent = fixScale(v, v === v.toUpperCase());
      });
      clone.querySelectorAll('text, tspan').forEach(tx => {
        if (tx.children && tx.children.length) return;
        const t0 = tx.textContent || '';
        if (t0.indexOf('1:1') < 0) return;
        const up = t0 === t0.toUpperCase();
        let t1 = t0
          .replace(/ESCALA\s*1:1/gi, up ? 'PROPORCIÓN REAL' : 'proporción real')
          .replace(/(TRUE\s+)?1:1\s*SCALE/gi, up ? 'TRUE PROPORTION' : 'true proportion')
          .replace(/TRUE\s+1:1/gi, up ? 'TRUE PROPORTION' : 'true proportion')
          .replace(/\(\s*1:1\s*\)/g, up ? '(TRUE PROPORTION)' : '(true proportion)')
          .replace(/1:1/g, up ? 'PROPORTIONAL' : 'proportional');
        tx.textContent = t1;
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
  const hEl = root.querySelector('.sheet-title, h2.u4h-title, h1.u4h-title, .u4h-title, h2, h1');
  const subEl = root.querySelector('.sheet-sub, .u4h-sub, .u4h-datum-strip > span');
  const stepTitle = hEl ? cleanStaticCopy(spacedText(hEl)) : '';
  const stepSub = subEl ? cleanStaticCopy(spacedText(subEl)) : '';

  const isEsDoc = (document.documentElement.lang || '').toLowerCase().indexOf('es') === 0;

  // Structured sections: KPIs (skip interactive 0/9 form counters when printable field table exists)
  const hasFieldGrid = root.querySelectorAll('.u4h-input-grid .u4h-field').length >= 6;
  const kpis = hasFieldGrid ? [] : [...root.querySelectorAll('.u4h-kpi, .ks4-readout-item, .stat-pill')].filter(isVisible).map(k => ({
    lbl: spacedText(k.querySelector('.u4h-kpi-lbl, .stat-lbl')),
    val: spacedText(k.querySelector('.u4h-kpi-val, .stat-val')),
    sub: spacedText(k.querySelector('.u4h-kpi-sub, .stat-sub'))
  })).filter(x => x.lbl || x.val);

  const slots = [];
  for (const slotName of ['where', 'grab', 'guard', 'check']) {
    const el = root.querySelector(`[data-crew-slot="${slotName}"]`);
    if (el && isVisible(el)) {
      const c = el.cloneNode(true);
      c.querySelectorAll('button, .u4h-pager-btn, [hidden]').forEach(b => b.remove());
      const kEl = c.querySelector('.u4h-slot-k, .u4h-info-title, strong, .slot-lbl');
      let txt = '';
      if (kEl) {
        const kTxt = spacedText(kEl).replace(/:$/, '').trim();
        kEl.remove();
        const kvRows = [...c.querySelectorAll('.u4h-kv-row')];
        let vTxt = '';
        if (kvRows.length > 0) {
          vTxt = kvRows.map(r => {
            const rk = spacedText(r.querySelector('.u4h-kv-key'));
            const rv = spacedText(r.querySelector('.u4h-kv-val'));
            return rk && rv ? `${rk}: ${rv}` : (rk || rv);
          }).filter(Boolean).join(' · ');
        } else {
          vTxt = spacedText(c);
        }
        txt = kTxt && vTxt ? `${kTxt}: ${vTxt}` : (kTxt || vTxt);
      } else {
        txt = spacedText(c);
      }
      if (txt) slots.push({ kind: slotName, text: txt });
    }
  }

  const actions = [...root.querySelectorAll('.u4h-check-row, label.u4b-check, .step-check-item, .check-row')]
    .filter(isVisible)
    .map(a => spacedText(a))
    .filter(Boolean);

  // Extract every visible data table and every row (P4 S1: paginate, never cap)
  const tables = [...root.querySelectorAll('table')].filter(isVisible).map(tbl => {
    const rows = [];
    for (const tr of [...tbl.querySelectorAll('tr')]) {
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
          text: spacedText(clone)
        };
      });
      if (cells.some(c => c.text)) rows.push(cells);
    }
    return rows;
  }).filter(r => r.length > 0);

  // Convert .u4h-item-list > .u4h-item-card (KF-03 Cabinet Schedule & KF-04 Site Checks) into structured table
  if (tables.length === 0) {
    const itemCards = [...root.querySelectorAll('.u4h-item-list > .u4h-item-card')].filter(isVisible);
    if (itemCards.length >= 2) {
      const hasMeta = itemCards.some(ic => ic.querySelector('.u4h-item-meta'));
      const hdr = hasMeta
        ? [
            { tag: 'th', text: isEsDoc ? 'Gabinete / Equipo' : 'Cabinet / Appliance' },
            { tag: 'th', text: isEsDoc ? 'Muro y Estación (desde 0")' : 'Wall & Station (from 0")' },
            { tag: 'th', text: isEsDoc ? 'Notas de Campo' : 'Field Notes' },
            { tag: 'th', text: isEsDoc ? 'Estado' : 'Status' }
          ]
        : [
            { tag: 'th', text: isEsDoc ? 'Verificación en Sitio' : 'On-Site Tape-Measure Check' },
            { tag: 'th', text: isEsDoc ? 'Instrucción y Criterio de Aprobación' : 'Tape Path & Hold Requirement' }
          ];
      const cardRows = [hdr];
      for (const ic of itemCards) {
        const nm = spacedText(ic.querySelector('.u4h-item-name'));
        const mt = spacedText(ic.querySelector('.u4h-item-meta'));
        const nt = spacedText(ic.querySelector('.u4h-item-note'));
        const bd = spacedText(ic.querySelector('.u4h-badge'));
        if (hasMeta) {
          cardRows.push([
            { tag: 'td', text: nm },
            { tag: 'td', text: mt },
            { tag: 'td', text: nt },
            { tag: 'td', text: bd || '—' }
          ]);
        } else {
          cardRows.push([
            { tag: 'td', text: '☐ ' + nm },
            { tag: 'td', text: nt }
          ]);
        }
      }
      tables.push(cardRows);
    }
  }

  // Convert .u4h-input-grid > .u4h-field (MD-01 9-point Doorway B worksheet) into clean printable write-in table
  if (tables.length === 0 && hasFieldGrid) {
    const fields = [...root.querySelectorAll('.u4h-input-grid .u4h-field')].filter(isVisible);
    const fRows = [[
      { tag: 'th', text: isEsDoc ? 'Punto de Medición (Puerta B)' : 'Doorway B Measurement Point' },
      { tag: 'th', text: isEsDoc ? 'Referencia' : 'Nominal Ref.' },
      { tag: 'th', text: isEsDoc ? 'Lectura en Obra (1/16")' : 'Field Reading (to 1/16")' }
    ]];
    for (const f of fields) {
      const lbl = spacedText(f.querySelector('label'));
      const inp = f.querySelector('input');
      const ph = inp ? (inp.getAttribute('placeholder') || '') : '';
      fRows.push([
        { tag: 'td', text: lbl },
        { tag: 'td', text: ph },
        { tag: 'td', text: '____________ "' }
      ]);
    }
    tables.push(fRows);
  }

  // Fallback bullet/callout notes (strictly visible elements only — never hidden error banners!)
  const seenB = new Set();
  const bullets = [...root.querySelectorAll('.key-facts li, .u4h-callout, .u4h-status, .status-strip, .calc-row, .equip-card, .u4h-info-box li, .u4h-info-list li, .u4h-photo-cap, .sheet-card li')]
    .filter(isVisible)
    .map(el => spacedText(el))
    .filter(t => {
      if (t.length <= 6 || seenB.has(t)) return false;
      seenB.add(t);
      return true;
    });
  // Keep a note unless it only repeats text printed elsewhere on the sheet.
  const norm = x => String(x || '').toLowerCase().replace(/[\s·•☐]+/g, ' ').trim();
  const printed = [holdText, ...slots.map(x => x.text), ...actions, ...kpis.map(k => [k.lbl, k.val, k.sub].join(' ')),
    ...tables.flat().flat().map(c => c.text)].map(norm).filter(x => x.length > 6);
  const notes = bullets.filter(b => {
    const nb = norm(b);
    if (printed.some(p => p.indexOf(nb) >= 0)) return false;
    let rest = nb;
    printed.forEach(p => { if (p.length > 12 && rest.indexOf(p) >= 0) rest = rest.split(p).join(' '); });
    return rest.replace(/[^a-z0-9áéíóúñ]+/gi, '').length >= 20;
  });

  const qrSvg = (window.U4PlanNav && typeof window.U4PlanNav.generateQrSvg === 'function')
    ? window.U4PlanNav.generateQrSvg('https://tisa-a11y.github.io/unit4-wiki-pages/#plan:' + window.U4PlanNav.getPlanId(), 40)
    : '';

  return { holdText, bestSvg, stepTitle, stepSub, kpis, slots, actions, tables, bullets: notes, qrSvg };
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


# P4 S1 (I3/T3): complete selected content is paginated, never truncated. Runs in the
# print browser after layout: overflowing spec-card content (whole blocks, list items or
# table rows, repeating the table head) moves to continuation sheets that repeat the
# header and hold bar; sheets are then renumbered. window.__u4PaginationReport lets the
# caller refuse a PDF if a single unsplittable block still overflows or an item is lost.
PAGINATE_JS = r"""
(function () {
  var uid = 0;
  function over(card) { return card.scrollHeight > card.clientHeight + 1; }
  function content(card) { return Array.prototype.filter.call(card.children, function (c) { return c.tagName !== 'H2'; }); }
  function countItems() { return document.querySelectorAll('.pg-row, .pg-item, .pg-block').length; }
  Array.prototype.forEach.call(document.querySelectorAll('.card.spec > *'), function (el) { el.dataset.uid = 'u' + (uid++); });
  var before = countItems(), overflow = [], conts = 0;
  var contWord = document.body.getAttribute('data-cont-word') || 'continued';
  function makeCont(sheet) {
    var cont = document.createElement('section');
    cont.className = 'sheet-page is-cont';
    var hdr = sheet.querySelector('.hdr').cloneNode(true);
    var h1 = hdr.querySelector('h1');
    if (h1 && h1.textContent.indexOf('(' + contWord + ')') < 0) h1.textContent += ' (' + contWord + ')';
    cont.appendChild(hdr);
    var hold = sheet.querySelector('.hold-bar');
    if (hold) cont.appendChild(hold.cloneNode(true));
    var grid = document.createElement('div'); grid.className = 'main-grid full-table';
    var spec = sheet.querySelector('.card.spec');
    var card = document.createElement('div'); card.className = 'card spec';
    card.setAttribute('data-cont-title', spec.getAttribute('data-cont-title') || '');
    var h2 = document.createElement('h2'); h2.textContent = (spec.getAttribute('data-cont-title') || '') + ' (' + contWord + ')';
    card.appendChild(h2); grid.appendChild(card); cont.appendChild(grid);
    cont.appendChild(sheet.querySelector('.ftr').cloneNode(true));
    sheet.parentNode.insertBefore(cont, sheet.nextSibling);
    conts++;
    return card;
  }
  function firstContent(card) { return content(card)[0] || null; }
  function moveOne(spec, card) {
    var units = content(spec);
    var u = units[units.length - 1];
    if (!u) return false;
    var head = firstContent(card);
    if (u.tagName === 'TABLE' && u.querySelectorAll('tr.pg-row').length > 1) {
      var rows = u.querySelectorAll('tr.pg-row'), r = rows[rows.length - 1];
      var t = (head && head.dataset.uid === u.dataset.uid) ? head : null;
      if (!t) {
        t = document.createElement('table'); t.className = u.className; t.dataset.uid = u.dataset.uid;
        var hr = u.querySelector('tr.pg-head'); if (hr) t.appendChild(hr.cloneNode(true));
        card.insertBefore(t, head);
      }
      var hr2 = t.querySelector('tr.pg-head');
      t.insertBefore(r, hr2 ? hr2.nextSibling : t.firstChild);
      return true;
    }
    if (u.classList.contains('pg-list') && u.querySelectorAll('li.pg-item').length > 1) {
      var items = u.querySelectorAll('li.pg-item'), li = items[items.length - 1];
      var w = (head && head.dataset.uid === u.dataset.uid) ? head : null;
      if (!w) {
        w = u.cloneNode(true); w.dataset.uid = u.dataset.uid;
        Array.prototype.forEach.call(w.querySelectorAll('li'), function (x) { x.remove(); });
        var st = w.querySelector('strong'); if (st) st.textContent = st.textContent.replace(/:$/, '') + ' (' + contWord + '):';
        card.insertBefore(w, head);
      }
      var ul = w.querySelector('ul'); ul.insertBefore(li, ul.firstChild);
      return true;
    }
    if (units.length > 1) { card.insertBefore(u, head); return true; }
    return false;
  }
  var sheets = Array.prototype.slice.call(document.querySelectorAll('.sheet-page'));
  for (var i = 0; i < sheets.length; i++) {
    var sheet = sheets[i];
    var spec = sheet.querySelector('.card.spec');
    while (spec && over(spec)) {
      var card = makeCont(sheet), moved = false;
      while (over(spec) && moveOne(spec, card)) moved = true;
      if (over(spec)) overflow.push((sheet.querySelector('h1') || {}).textContent || ('sheet ' + i));
      if (!moved) break;
      sheet = card.closest('.sheet-page'); spec = card;
    }
  }
  var all = document.querySelectorAll('.sheet-page'), n = all.length;
  Array.prototype.forEach.call(all, function (sh, k) {
    var b = sh.querySelector('.sheet-badge'); if (b) b.textContent = (b.getAttribute('data-code') || '') + ' (' + (k + 1) + '/' + n + ')';
    var f = sh.querySelector('.ftr-right'); if (f) f.textContent = f.getAttribute('data-sheet-word') + ' ' + (k + 1) + ' / ' + n + ' · ' + f.getAttribute('data-live-url');
  });
  window.__u4PaginationReport = { sheets: n, continuations: conts, itemsBefore: before, itemsAfter: countItems(), overflow: overflow };
  window.__u4Paginated = true;
})();
"""


def expected_item_count(pages: List[Dict[str, Any]]) -> int:
    """Items build_static_html prints for these pages (rows, actions, slots, KPI row, bullets)."""
    n = 0
    for p in pages:
        n += 1 if p.get("kpis") else 0
        n += len(p.get("slots", []))
        n += len(p.get("actions", []))
        for t in p.get("tables", []):
            n += sum(1 for ri, r in enumerate(t) if not (ri == 0 and all(c["tag"] == "th" for c in r)))
        n += len(p.get("bullets", []))
    return n


def no_scale_claim(txt: Any) -> str:
    """The printed sheet is fitted to the page, so printed text never claims a print scale."""
    t = str(txt or "")
    if "1:1" not in t:
        return t
    up = t == t.upper()
    t = re.sub(r"(?i)escala\s*1:1", "PROPORCIÓN REAL" if up else "proporción real", t)
    t = re.sub(r"(?i)(true\s+)?1:1\s*scale", "TRUE PROPORTION" if up else "true proportion", t)
    t = re.sub(r"(?i)true\s+1:1", "TRUE PROPORTION" if up else "true proportion", t)
    t = re.sub(r"\(\s*1:1\s*\)", "(TRUE PROPORTION)" if up else "(true proportion)", t)
    return t.replace("1:1", "PROPORTIONAL" if up else "proportional")


def esc(s: Any) -> str:
    return html.escape(no_scale_claim(s), quote=True)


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
            hold_html = f'<div class="hold-bar">{esc(p["holdText"])}</div>'

        # Right-hand specification column. Everything selected is printed; the in-page
        # paginator (PAGINATE_JS) moves overflow to continuation sheets instead of clipping.
        has_svg = bool(p.get("bestSvg"))
        rhs_parts: List[str] = []
        if p.get("kpis"):
            k_cells = "".join(
                f'<div class="kpi-cell"><div class="kpi-lbl">{esc(k["lbl"])}</div>'
                f'<div class="kpi-val">{esc(k["val"])}</div>'
                f'<div class="kpi-sub">{esc(k["sub"])}</div></div>'
                for k in p["kpis"]
            )
            rhs_parts.append(f'<div class="kpi-row pg-block">{k_cells}</div>')

        for sl in p.get("slots", []):
            cls = "slot-box is-guard" if sl["kind"] == "guard" else ("slot-box is-where" if sl["kind"] == "where" else "slot-box")
            rhs_parts.append(f'<div class="{cls} pg-block">{esc(sl["text"])}</div>')

        if p.get("actions"):
            hdr_act = "Pasos en Orden Exacto" if is_es else "Step-by-Step Execution Order"
            items = "".join(f'<li class="pg-item">☐ {esc(a)}</li>' for a in p["actions"])
            rhs_parts.append(f'<div class="pg-list"><strong>{hdr_act}:</strong><ul class="chk-list">{items}</ul></div>')

        for tbl in p.get("tables", []):
            t_rows = []
            for ri, r in enumerate(tbl):
                cells_h = "".join(f'<{c["tag"]}>{esc(c["text"])}</{c["tag"]}>' for c in r)
                is_head = ri == 0 and all(c["tag"] == "th" for c in r)
                t_rows.append(f'<tr class="{"pg-head" if is_head else "pg-row"}">{cells_h}</tr>')
            rhs_parts.append(f"<table class=\"pg-table\">{''.join(t_rows)}</table>")

        if p.get("bullets"):
            hdr_n = "Notas" if is_es else "Notes"
            items_b = "".join(f'<li class="pg-item">{esc(b)}</li>' for b in p["bullets"])
            rhs_parts.append(f'<div class="pg-list"><strong>{hdr_n}:</strong><ul class="bul-list">{items_b}</ul></div>')
        if has_svg:
            draw_hdr = f"{tab_lbl} — {'Dibujo en proporción real, ajustado a la hoja (no a escala de impresión)' if is_es else 'Drawing in true proportion, fitted to the sheet (not to print scale)'}"
            if p.get("stepSub"):
                draw_hdr += f" · {p['stepSub']}"
            spec_hdr = "Especificaciones, Medidas y Verificación" if is_es else "Specifications, Measurements & Field Checks"
            grid_html = (
                f'<div class="main-grid">'
                f'<div class="card"><h2>{esc(draw_hdr)}</h2><div class="svg-box">{p["bestSvg"]}</div></div>'
                f'<div class="card spec" data-cont-title="{esc(spec_hdr)}"><h2>{esc(spec_hdr)}</h2>{"".join(rhs_parts)}</div>'
                f'</div>'
            )
        else:
            spec_hdr = f"{tab_lbl} — {'Tabla y Verificación Completa' if is_es else 'Complete Schedule & Verification'}"
            grid_html = (
                f'<div class="main-grid full-table">'
                f'<div class="card spec" data-cont-title="{esc(spec_hdr)}"><h2>{esc(spec_hdr)}</h2>{"".join(rhs_parts)}</div>'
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
            f'<span class="sheet-badge" data-code="{esc(code)}">{esc(code)} ({idx}/{total})</span><br>'
            f'{esc(spec["rev_label"])} · {lang.upper()}</div>{qr_block}</div>'
            f'</header>'
            f'{hold_html}'
            f'{grid_html}'
            f'<footer class="ftr"><span>{esc(ftr_left)}</span><span class="ftr-right" data-sheet-word="{"Hoja" if is_es else "Sheet"}" data-live-url="{esc(live_url)}">{esc(ftr_right)}</span></footer>'
            f'</section>'
        )

    return (
        f"<!DOCTYPE html>\n<html lang=\"{lang}\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{esc(doc_title)} ({lang.upper()})</title>\n"
        f"<style>{STATIC_SHEET_CSS}</style>\n</head>\n<body data-cont-word=\"{'continuación' if is_es else 'continued'}\">\n"
        + "\n".join(sheets_html)
        + f"\n<script>{PAGINATE_JS}</script>\n</body>\n</html>\n"
    )


async def render_pdf_with_browser(browser: Any, html_path: Path, pdf_path: Path, expected_items: int = -1) -> Dict[str, Any]:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    pdf_page = await browser.new_page()
    try:
        await pdf_page.emulate_media(media="print")
        await pdf_page.goto(html_path.resolve().as_uri(), wait_until="load")
        await pdf_page.wait_for_function("window.__u4Paginated === true", timeout=20000)
        report = await pdf_page.evaluate("window.__u4PaginationReport")
        if report["overflow"]:
            raise RuntimeError(f"{html_path.name}: content still overflows after pagination on {report['overflow']}")
        if report["itemsAfter"] != report["itemsBefore"] or (expected_items >= 0 and report["itemsBefore"] != expected_items):
            raise RuntimeError(f"{html_path.name}: printed items {report['itemsBefore']}->{report['itemsAfter']} != selected {expected_items}")
        await pdf_page.pdf(
            path=str(pdf_path),
            landscape=True,
            format="Letter",
            print_background=True,
            margin={"top": "0.28in", "right": "0.28in", "bottom": "0.28in", "left": "0.28in"},
        )
    finally:
        await pdf_page.close()
    if not pdf_path.is_file() or pdf_path.stat().st_size < 4096:
        raise RuntimeError(f"Playwright PDF print failed for {html_path}")
    return report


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


def _arg_value(flag: str) -> str:
    if flag in sys.argv:
        i = sys.argv.index(flag)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return ""


async def capture_all() -> None:
    # --only <plan_id>[,<plan_id>] limits the run; --out-dir <dir> writes a preview set there
    # and skips the wiki-pdfs/ and SMB mirrors (no published file is touched).
    only = {x for x in _arg_value("--only").split(",") if x}
    preview_dir = Path(_arg_value("--out-dir")).resolve() if _arg_value("--out-dir") else None
    server, base_url = gate.start_server(ROOT)
    try:
        async with async_playwright() as pw:
            executable = gate.find_chromium_executable()
            browser = await pw.chromium.launch(**({"executable_path": executable} if executable else {}))
            page = await browser.new_page(viewport={"width": 1440, "height": 960})
            await gate.setup_network_stubs(page, base_url)

            for spec in PLAN_SPECS:
                if only and spec["plan_id"] not in only:
                    continue
                for lang in ("en", "es"):
                    url = f"{base_url}{spec['url_path']}?u4_shell=1&embed=1&standalone=1&lang={lang}&theme=light"
                    await page.goto(url)
                    await page.wait_for_load_state("networkidle")
                    await page.wait_for_timeout(240)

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
                        # Ensure full schedule ("All") is selected on multi-wall cabinet lists, and expand per-wall subtabs (1-Wall-Per-Page)
                        wall_btns_count = await page.evaluate(
                            """() => {
                                const allBtn = document.querySelector('[data-list-wall="All"]');
                                if (allBtn) allBtn.click();
                                return document.querySelectorAll('[data-wall]').length;
                            }"""
                        )
                        if wall_btns_count >= 2:
                            for wi in range(wall_btns_count):
                                w_lbl = await page.evaluate(
                                    """(wIdx) => {
                                        const wBtns = [...document.querySelectorAll('[data-wall]')];
                                        if (!wBtns[wIdx]) return '';
                                        wBtns[wIdx].click();
                                        return wBtns[wIdx].innerText.replace(/\\s+/g, ' ').trim();
                                    }""",
                                    wi,
                                )
                                await page.wait_for_timeout(120)
                                snap = await page.evaluate(EXTRACT_TAB_JS)
                                snap["tab_label"] = f"{tab_lbl} ({w_lbl})" if w_lbl else tab_lbl
                                snap["stepTitle"] = w_lbl or snap["stepTitle"]
                                captured_pages.append(snap)
                        else:
                            await page.wait_for_timeout(80)
                            snap = await page.evaluate(EXTRACT_TAB_JS)
                            snap["tab_label"] = tab_lbl
                            captured_pages.append(snap)

                    lang_up = lang.upper()
                    out_dir = (preview_dir / spec["doc_subdir"]) if preview_dir else (ROOT / "documents" / spec["doc_subdir"])
                    out_dir.mkdir(parents=True, exist_ok=True)
                    html_file = out_dir / f"{spec['base_name']}_{lang_up}.html"
                    pdf_file = out_dir / f"{spec['base_name']}_{lang_up}.pdf"

                    html_str = build_static_html(spec, lang, captured_pages)
                    html_file.write_text(html_str, encoding="utf-8")
                    report = await render_pdf_with_browser(browser, html_file, pdf_file, expected_item_count(captured_pages))

                    # Mirror to wiki-pdfs/ (and SMB <room>/ only when --sync-smb is explicitly passed)
                    if not preview_dir:
                        copy_or_inplace(pdf_file, ROOT / "wiki-pdfs" / pdf_file.name)
                    if not preview_dir and "--sync-smb" in sys.argv and SMB_ROOT.is_dir():
                        copy_or_inplace(pdf_file, SMB_ROOT / spec["smb_subdir"] / pdf_file.name)

                    print(f"[OK] {pdf_file} ({len(captured_pages)} steps -> {report['sheets']} sheets, {report['continuations']} continuation, {report['itemsAfter']} items, {pdf_file.stat().st_size:,} bytes)")

            await browser.close()
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    asyncio.run(capture_all())
