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

Captures each tab's true-proportion <svg> from the plan renderer in headless Chromium, pairs it with the
complete step/table content (S1: paginated, never truncated) and a QR link to the live plan, and prints it.

P4 S2: rendering is offline from a declared input (repo content/data at the recorded commit, or --snapshot);
each pair gets <base_name>.manifest.json; issued copies change only when every requested pair is complete.
See docs/BACKEND-ARCHITECTURE.md §7 Layer 3 for the caller contract.
"""
from __future__ import annotations

import asyncio
import html
import json
import math
import os
import re
from pathlib import Path
import shutil
import subprocess
import urllib.parse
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
        "title_en": "Unit 4 Subpanel — 20-Space Breaker Schedule & 7 Attic J-Boxes",
        "title_es": "Unidad 4 Subtablero — Tabla de 20 Espacios y 7 Cajas en Ático",
        "kicker_en": "1231 11th Ave Unit 4 · Electrical Subpanel Reference Plan (Eaton BRP20L125G)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible del Subtablero (Eaton BRP20L125G)",
    },
    {
        "plan_id": "kitchen-west-ks4",
        "url_path": "/plans/kitchen-west-ks4/",
        "doc_subdir": "kitchen",
        "smb_subdir": "kitchen",
        "base_name": "2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4",
        "sheet_prefix": "KS4",
        "hold_lines": True,
        # crew Letter print: every needed printed text at least 8 pt (root decision; K-S4 review R1 F3)
        "min_text_pt": 8.0,
        "rev_label": "Rev R4 · 2026-11-30",
        "title_en": "Unit 4 Kitchen — West Range & Vent Hood Wall Plan (true proportion)",
        "title_es": "Unidad 4 Cocina — Plano Muro Oeste de Estufa y Campana (proporción real)",
        "kicker_en": "1231 11th Ave Unit 4 · Kitchen West Wall Reference Plan (Viking 30\" Range + Zephyr ZSA-E30AS Hood)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible Muro Oeste Cocina (Estufa Viking 30\" + Campana Zephyr)",
        "fact_bindings": {
            "file": "kitchen-west-ks4-plan-data.json",
            "derive": "ks4",
            "facts": [
                {"id": "wall_w", "path": "dimensions.wall_width_in.value"},
                {"id": "ceil_h", "path": "dimensions.ceiling_height_in.value"},
                {"id": "counter_h", "path": "dimensions.counter_height_in.value"},
                {"id": "floor_t", "path": "dimensions.floor_buildup_t_in.value"},
                {"id": "hood_aff", "path": "dimensions.hood_bottom_aff_in.value"},
                {"id": "left_cab", "path": "dimensions.left_base_cab_in.value"},
                {"id": "range_open", "path": "dimensions.range_opening_in.value"},
                {"id": "right_cab", "path": "dimensions.right_base_cab_in.value"},
                {"id": "low_min", "path": "dimensions.lower_blocking_min_aff_in.value"},
                {"id": "low_max", "path": "dimensions.lower_blocking_max_aff_in.value"},
                {"id": "up_min", "path": "dimensions.upper_blocking_min_aff_in.value"},
                {"id": "left_chase", "path": "dimensions.left_chase_width_in.value"},
                {"id": "clr_min", "path": "appliances.range.clearance_min_in"},
                {"id": "clr_max", "path": "appliances.range.clearance_max_in"},
                {"id": "box_min", "path": "appliances.hood.electrical_box.aff_min_in"},
                {"id": "box_max", "path": "appliances.hood.electrical_box.aff_max_in"},
                {"id": "chim_w", "path": "appliances.hood.chimney_width_in"},
                {"id": "chim_d", "path": "appliances.hood.chimney_depth_in"},
                {"id": "duct_d", "path": "appliances.hood.duct_diameter_in"},
                {"id": "line_b", "path": "appliances.hood.line_b_offset_above_a_in"},
            ],
            # names, not measurements: they decide whether the model-specific sheets are reconciled
            "text_facts": [
                {"id": "hood_model", "path": "appliances.hood.model"},
                {"id": "range_model", "path": "appliances.range.model"},
            ],
            "computed_facts": {"tile_h": ["ceil_h", "counter_h"]},
            "derived": ["run_fit", "hood_clearance", "lower_band", "upper_band", "box_band", "hood_model", "range_model", "tile_area"],
            # the bracket/chimney/duct/box sheets and the Viking gas limits were drawn for these
            "model_basis": {"hood_model": "Zephyr Savona ZSA-E30AS", "chim_w": 8.625, "chim_d": 7.5, "duct_d": 6, "line_b": 9.5625,
                            "range_model": "Viking VGCC5304BSS"},
            "holds_path": "active_holds",
            "geometry": [
                {"what": "elevation: wall width / ceiling height", "num": ["ks4-wall", "width"], "den": ["ks4-wall", "height"], "facts": ["wall_w", "ceil_h"]},
                {"what": "elevation: left base / wall width", "num": ["ks4-base-left", "width"], "den": ["ks4-wall", "width"], "facts": ["left_cab", "wall_w"]},
                {"what": "elevation: range opening / wall width", "num": ["ks4-range", "width"], "den": ["ks4-wall", "width"], "facts": ["range_open", "wall_w"]},
                {"what": "elevation: right base / wall width", "num": ["ks4-base-right", "width"], "den": ["ks4-wall", "width"], "facts": ["right_cab", "wall_w"]},
                {"what": "elevation: counter / ceiling height", "num": ["ks4-base-left", "height"], "den": ["ks4-wall", "height"], "facts": ["counter_h", "ceil_h"]},
                {"what": "elevation: hood bottom / ceiling height", "num": ["ks4-hood-aff", "height"], "den": ["ks4-wall", "height"], "facts": ["hood_aff", "ceil_h"]},
                {"what": "chimney cutaway: width / depth", "num": ["ks4-casing", "width"], "den": ["ks4-casing", "height"], "facts": ["chim_w", "chim_d"]},
                {"what": "tile wall: width / tiled height", "num": ["ks4-tile-wall", "width"], "den": ["ks4-tile-wall", "height"], "facts": ["wall_w", "tile_h"]},
            ],
            # a changed value must not leave its built-in literal printed anywhere on the sheets
            "baseline_literals": [
                {"fact": "wall_w", "baseline": 66.25, "text": '66-1/4"'},
                {"fact": "ceil_h", "baseline": 121.5, "text": '121-1/2"'},
                {"fact": "hood_aff", "baseline": 66.9375, "text": '66-15/16"'},
            ],
        },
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
        "title_en": "Unit 4 Attic Access — Door 4 Hatch, Walkway & OSB Cut Plan",
        "title_es": "Unidad 4 Acceso Ático — Escotilla Puerta 4, Pasillo y Corte de Hojas OSB",
        "kicker_en": "1231 11th Ave Unit 4 · Attic Hatch & Catwalk Reference Plan (dimensions from the plan data printed on each sheet)",
        "kicker_es": "1231 11th Ave Unidad 4 · Plano Imprimible Escotilla del Ático y Pasillo (medidas de los datos del plano en cada hoja)",
        # P4 S3: the printed guide binds these input facts; acceptance observes the printed slots and drawing.
        # the attic map is wide and its notes column short: give the drawing the width so callouts stay legible
        "diagram_ratio": 2.3,
        # crew Letter print: every needed printed text at least 8 pt (root composition decision, review R2)
        "min_text_pt": 8.0,
        "fact_bindings": {
            "file": "attic-hatch-plan-data.json",
            "facts": [
                {"id": "hatch_w", "path": "dimensions.finished_clear_width_in.value"},
                {"id": "hatch_l", "path": "dimensions.finished_clear_length_in.value"},
                {"id": "walk_w", "path": "dimensions.walkway_min_width_in.value"},
                {"id": "platform", "path": "dimensions.service_platform_in.value"},
                {"id": "attic_h", "path": "dimensions.attic_height_in.value"},
                {"id": "joist_b", "path": "dimensions.joist_bay_width_b_in.value"},
                {"id": "kit_w", "path": "dimensions.proposed_wood_kit_cut_width_in.value"},
                {"id": "kit_l", "path": "dimensions.proposed_wood_kit_cut_length_in.value"},
                {"id": "fur_w", "path": "equipment_basis.furnace.width_in"},
                {"id": "fur_d", "path": "equipment_basis.furnace.depth_in"},
                {"id": "fur_h", "path": "equipment_basis.furnace.height_in"},
            ],
            # values the guide computes from the facts above (established relationships only)
            "computed_facts": {"fur_margin_w": ["hatch_w", "fur_w"], "fur_margin_l": ["hatch_l", "fur_d"]},
            # printed conclusions; expected states are recomputed here from the input (attic_derived_states)
            "derived": ["kit_state", "bay_decision", "furnace_pass", "walkway_limit", "fire_gate"],
            # the ceiling fire-rating gate is read from the plan data, not assumed by the guide
            "fire_gate_path": "enclosure_rules.fire_rating_gate",
            # explicit supported statuses (the same table as the guide); any other value is a hold
            "fire_gate_status": {"CLEARED_UNRATED_1906_LANDING_CEILING": "non_rated"},
            # the R6 wood kit was proposed for this clear opening; any other pairing is "not reconciled"
            "kit_basis": {"hatch_w": 24, "hatch_l": 36, "kit_w": 27.5, "kit_l": 39.5},
            "holds_path": "active_holds",
            # drawing: ratios are scale-free, so a proportional drawing is checked without claiming actual size
            "geometry": [
                {"what": "hatch clear opening W/L", "num": ["hatch-clear", "width"], "den": ["hatch-clear", "height"], "facts": ["hatch_w", "hatch_l"]},
                {"what": "walkway band width / hatch width", "num": ["walkway-band", "stroke-width"], "den": ["hatch-clear", "width"], "facts": ["walk_w", "hatch_w"]},
                {"what": "platform side / hatch width", "num": ["platform", "width"], "den": ["hatch-clear", "width"], "facts": ["platform", "hatch_w"]},
                {"what": "framing: clear opening W/L", "num": ["frame-opening", "height"], "den": ["frame-opening", "width"], "facts": ["hatch_w", "hatch_l"]},
                {"what": "framing: kit W/L", "num": ["frame-kit", "height"], "den": ["frame-kit", "width"], "facts": ["kit_w", "kit_l"]},
                {"what": "framing: furnace W/D", "num": ["frame-furnace", "height"], "den": ["frame-furnace", "width"], "facts": ["fur_w", "fur_d"]},
                {"what": "framing: opening length / kit length", "num": ["frame-opening", "width"], "den": ["frame-kit", "width"], "facts": ["hatch_l", "kit_l"]},
                {"what": "framing: furnace depth / opening length", "num": ["frame-furnace", "width"], "den": ["frame-opening", "width"], "facts": ["fur_d", "hatch_l"]},
            ],
            # the walkway route's endpoints depend on these; any unknown makes the route verdict unresolved
            "route_inputs": ["hatch_w", "platform", "fur_d"],
            # a changed value must not leave its built-in pair printed anywhere on the sheet
            "baseline_pairs": [
                {"facts": ["hatch_w", "hatch_l"], "baseline": [24, 36]},
                {"facts": ["platform", "platform"], "baseline": [30, 30]},
            ],
        },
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

OBSERVE_FACTS_JS = r"""
() => {
  // What the printed view actually shows for each bound fact (text slots, hold slots, drawing attributes).
  // The "Plan measurements" panel (#u4PlanFacts) carries the fact strip on screen; print reads it open.
  const factPanel = document.getElementById('u4PlanFacts');
  if (factPanel) factPanel.open = true;
  const scope = [factPanel, document.getElementById('u4hHoldStrip'), document.getElementById('u4hBody'), document.getElementById('u4gHoldStrip'), document.getElementById('u4gBody')].filter(Boolean);
  const all = sel => scope.flatMap(r => [...r.querySelectorAll(sel)]);
  const txt = el => (el.textContent || '').replace(/\s+/g, ' ').trim();
  const geom = {};
  for (const el of all('[data-u4-geom]')) {
    const k = el.getAttribute('data-u4-geom');
    if (!geom[k]) geom[k] = { width: el.getAttribute('width'), height: el.getAttribute('height'), 'stroke-width': el.getAttribute('stroke-width'), unresolved: el.getAttribute('data-u4-unresolved') === '1' };
  }
  return {
    slots: all('[data-u4-fact]').map(el => ({ fact: el.getAttribute('data-u4-fact'), text: txt(el), unresolved: el.getAttribute('data-u4-unresolved') === '1' })),
    holds: all('[data-u4-hold]').map(el => ({ id: el.getAttribute('data-u4-hold'), text: txt(el) })),
    derived: all('[data-u4-derived]').map(el => ({ id: el.getAttribute('data-u4-derived'), state: el.getAttribute('data-u4-state'), value: el.getAttribute('data-u4-value'), text: txt(el) })),
    stale: all('[data-u4-stale]').map(txt),
    geom,
  };
}
"""

EXTRACT_TAB_JS = r"""
() => {
  const root = document.getElementById('u4hBody') || document.getElementById('u4gBody') || document.body;
  const holdEl = document.getElementById('u4hHoldStrip') || document.getElementById('u4gHoldStrip');
  // The fact strip sits in its own "Plan measurements" panel on screen; the printed hold bar still leads with it.
  const factPanel = document.getElementById('u4PlanFacts');
  if (factPanel) factPanel.open = true;
  const factStrip = factPanel ? factPanel.querySelector('.u4h-fact-strip') : null;

  function isVisible(el) {
    if (!el || el.hidden || el.hasAttribute('hidden') || el.closest('[hidden], details:not([open])')) return false;
    const cs = window.getComputedStyle(el);
    return cs && cs.display !== 'none' && cs.visibility !== 'hidden';
  }

  function spacedText(node) {
    if (!node) return '';
    const c = node.cloneNode(true);
    c.querySelectorAll('button, .u4h-pager-btn, [hidden], script, style, .u4-live-only').forEach(b => b.remove());   // .u4-print-only stays (its text is the paper wording)
    c.querySelectorAll('div, p, li, h1, h2, h3, h4, tr, td, th, .u4h-kv-key, .u4h-kv-val, .u4h-cut-pill, .u4h-item-name, .u4h-item-meta, .u4h-item-note').forEach(b => {
      b.appendChild(document.createTextNode(' '));
    });
    return (c.textContent || '').replace(/\s+/g, ' ').trim();
  }

  let holdText = [factStrip ? spacedText(factStrip) : '', holdEl ? spacedText(holdEl) : ''].filter(Boolean).join(' ');
  // One readable line per fact-strip row (plan data, each hold, notes), keeping only text, bold and http(s) links.
  function safeHtml(node) {
    let out = '';
    node.childNodes.forEach(n => {
      if (n.nodeType === 3) { out += n.textContent.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); return; }
      if (n.nodeType !== 1 || n.matches('button, [hidden], script, style')) return;
      const inner = safeHtml(n);
      const href = n.tagName === 'A' ? (n.getAttribute('href') || '') : '';
      if (/^https?:\/\//i.test(href)) out += '<a href="' + href.replace(/"/g, '&quot;') + '">' + inner + '</a>';
      else if (/^(STRONG|B)$/.test(n.tagName)) out += '<strong>' + inner + '</strong>';
      else out += inner;
    });
    return out;
  }
  const holdLines = (factStrip || holdEl) ? [...(factStrip ? factStrip.querySelectorAll(':scope > div') : holdEl.querySelectorAll('.u4h-fact-strip > div'))].filter(isVisible)
    .map(d => safeHtml(d).replace(/\s+/g, ' ').trim()).filter(Boolean) : [];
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
      clone.querySelectorAll('.u4-print-only').forEach(n => { n.style.display = ''; if (!n.getAttribute('style')) n.removeAttribute('style'); });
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

  // An action authored as a title plus an explanation keeps that boundary ("title\nexplanation").
  const actions = [...root.querySelectorAll('.u4h-check-row, label.u4b-check, .step-check-item, .check-row')]
    .filter(isVisible)
    .map(a => {
      const t = a.querySelector('.u4h-check-title'), d = a.querySelector('.u4h-check-desc');
      return t && d ? (spacedText(t) + '\n' + spacedText(d)).trim() : spacedText(a);
    })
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

  // Authored key/value reference rows outside the crew slots (e.g. K-S4 key-facts: pressure test, anti-tip, box
  // proud for tile) print as a two-column table under their own title, in authored order (K-S4 review R1 F2).
  const kvGroups = new Map();
  for (const r of [...root.querySelectorAll('.u4h-kv-row')].filter(isVisible)) {
    if (r.closest('[data-crew-slot]')) continue;
    const group = r.closest('.key-facts, .u4h-info-box') || r.parentElement;
    const titleEl = group ? group.querySelector('.u4h-info-title') : null;
    const k = spacedText(r.querySelector('.u4h-kv-key'));
    const v = spacedText(r.querySelector('.u4h-kv-val'));
    const pill = spacedText(r.querySelector('.u4h-cut-pill'));
    if (!k && !v) continue;
    if (!kvGroups.has(group)) kvGroups.set(group, { title: titleEl ? spacedText(titleEl) : '', rows: [] });
    kvGroups.get(group).rows.push([{ tag: 'td', text: k }, { tag: 'td', text: pill ? `${v} [${pill}]` : v }]);
  }
  for (const g of kvGroups.values()) {
    tables.push([[{ tag: 'th', text: g.title || (isEsDoc ? 'Referencia' : 'Reference') }, { tag: 'th', text: isEsDoc ? 'Detalle' : 'Detail' }], ...g.rows]);
  }

  // Fallback bullet/callout notes (strictly visible elements only — never hidden error banners!)
  const seenB = new Set();
  const bullets = [...root.querySelectorAll('.key-facts li, .u4h-callout, .u4h-status, .status-strip, .calc-row, .equip-card, .u4h-info-box li, .u4h-info-list li, .u4h-photo-cap, .sheet-card li')]
    .filter(isVisible)
    .map(el => spacedText(el))
    .filter(t => {
      if (!t.trim() || seenB.has(t)) return false;
      seenB.add(t);
      return true;
    });
  // Keep a note unless it only repeats text printed elsewhere on the sheet.
  const norm = x => String(x || '').toLowerCase().replace(/[\s·•☐]+/g, ' ').trim();
  const printed = [holdText, ...slots.map(x => x.text), ...actions, ...kpis.map(k => [k.lbl, k.val, k.sub].join(' ')),
    ...tables.flat().flat().map(c => c.text)].map(norm).filter(x => x.length > 6);
  // Omit a note only when its whole text is already printed on this sheet; any note
  // with content of its own is kept complete, however short.
  const notes = bullets.filter(b => {
    const nb = norm(b);
    return nb.length > 0 && !printed.some(p => p.indexOf(nb) >= 0);
  });

  const qrSvg = (window.U4PlanNav && typeof window.U4PlanNav.generateQrSvg === 'function')
    ? window.U4PlanNav.generateQrSvg('https://tisa-a11y.github.io/unit4-wiki-pages/#plan:' + window.U4PlanNav.getPlanId(), 40)
    : '';

  return { holdText, holdLines, bestSvg, stepTitle, stepSub, kpis, slots, actions, tables, bullets: notes, qrSvg };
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
.hold-bar.hold-lines .hold-line { margin: 0.5px 0; }
.hold-bar a { color: inherit; text-decoration: underline; }
.main-grid {
  display: grid; grid-template-columns: 1.38fr 1fr; gap: 7px; flex: 1; min-height: 0;
}
.pg-action-body { display: block; margin: 1px 0 2px 12px; color: #334155; }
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
# P4 S3: an optional per-plan minimum printed text size. CSS raises the sheet's HTML text; the script measures
# each drawing's fitted scale on the printed page (pt per viewBox unit) and raises any SVG label that would print
# smaller. Geometry and content are untouched.
def min_text_css(pt: float) -> str:
    sel = (".hdr-left .kicker, .hdr-right, .qr-cap, .hold-bar, .kpi-lbl, .kpi-sub, .slot-box, .chk-list, .bul-list, "
           "table, th, td, .ftr, .pg-action-body")
    return f"\n{sel} {{ font-size: {pt:.1f}pt !important; }}\n"


MIN_TEXT_JS = r"""
(function () {
  var min = parseFloat(document.body.getAttribute('data-min-text-pt') || '0');
  if (!min) return;
  var raised = 0, smallest = null;
  Array.prototype.forEach.call(document.querySelectorAll('.svg-box > svg'), function (svg) {
    var vb = svg.viewBox && svg.viewBox.baseVal;
    if (!vb || !vb.width || !vb.height) return;
    var r = svg.getBoundingClientRect();
    var ptPerUnit = Math.min(r.width / vb.width, r.height / vb.height) * 0.75;   /* CSS px -> pt */
    Array.prototype.forEach.call(svg.querySelectorAll('text, tspan'), function (t) {
      var fs = parseFloat(t.getAttribute('font-size'));
      if (!fs) return;
      if (fs * ptPerUnit < min) {
        var v = (min / ptPerUnit).toFixed(2);
        if (parseFloat(v) * ptPerUnit < min) v = (Math.ceil((min / ptPerUnit) * 100) / 100).toFixed(2);   /* never round below the floor */
        t.setAttribute('font-size', v); raised++;
      }
      var eff = parseFloat(t.getAttribute('font-size')) * ptPerUnit;
      if (smallest === null || eff < smallest) smallest = eff;
    });
  });
  window.__u4MinText = { min: min, raised: raised, smallestSvgPt: smallest };
})();
"""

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


def fmt_action(a: str) -> str:
    """One printed action: a bold title over its explanation when the guide authored both."""
    title, _, body = a.partition("\n")
    if body.strip():
        return f'<li class="pg-item">☐ <strong>{esc(title)}</strong><br><span class="pg-action-body">{esc(body)}</span></li>'
    return f'<li class="pg-item">☐ {esc(a)}</li>'


def build_static_html(spec: Dict[str, Any], lang: str, pages: List[Dict[str, Any]], source_note: str = "") -> str:
    min_pt = float(spec.get("min_text_pt") or 0)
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
        if spec.get("hold_lines") and p.get("holdLines"):
            # holdLines come from the page's own sanitizer: escaped text, <strong> and http(s) links only.
            hold_html = '<div class="hold-bar hold-lines">' + "".join(f'<div class="hold-line">{h}</div>' for h in p["holdLines"]) + "</div>"
        elif p.get("holdText"):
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
            items = "".join(fmt_action(a) for a in p["actions"])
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
            ratio = spec.get("diagram_ratio")
            grid_style = f' style="grid-template-columns: {float(ratio):.2f}fr 1fr"' if ratio else ""
            grid_html = (
                f'<div class="main-grid"{grid_style}>'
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
            source_note or f"1231 11th Ave Unit 4 · {doc_title}"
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

    vendor_rel = os.path.relpath(ROOT / "plans" / "vendor", ROOT / "documents" / spec["doc_subdir"]).replace("\\", "/")
    return (
        f"<!DOCTYPE html>\n<html lang=\"{lang}\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{esc(doc_title)} ({lang.upper()})</title>\n"
        f"<style>{STATIC_SHEET_CSS}{min_text_css(min_pt) if min_pt else ''}</style>\n"
        f"<link rel=\"stylesheet\" href=\"{vendor_rel}/u4-live-ai-widget.css\">\n"
        f"<link rel=\"stylesheet\" href=\"{vendor_rel}/u4-pin-dragger.css\">\n</head>\n"
        f"<body data-cont-word=\"{'continuación' if is_es else 'continued'}\"{f' data-min-text-pt=\"{min_pt:.1f}\"' if min_pt else ''}>\n"
        + "\n".join(sheets_html)
        + (f"\n<script>{MIN_TEXT_JS}</script>" if min_pt else "")
        + f"\n<script>{PAGINATE_JS}</script>\n"
        + f"<script src=\"{vendor_rel}/u4-live-ai-widget.js\"></script>\n"
        + f"<script src=\"{vendor_rel}/u4-pin-dragger.js\"></script>\n</body>\n</html>\n"
    )


async def render_pdf_with_browser(browser: Any, html_path: Path, pdf_path: Path, expected_items: int = -1) -> Dict[str, Any]:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    pdf_page = await browser.new_page()
    try:
        await pdf_page.emulate_media(media="print")
        await pdf_page.goto(html_path.resolve().as_uri() + "?print=1", wait_until="load")
        await pdf_page.wait_for_function("window.__u4Paginated === true", timeout=20000)
        report = await pdf_page.evaluate("window.__u4PaginationReport")
        report["min_text"] = await pdf_page.evaluate("window.__u4MinText || null")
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


def issued_roots() -> List[Path]:
    return [(ROOT / "documents").resolve(), (ROOT / "wiki-pdfs").resolve()]


def _within(path: Path, roots: List[Path]) -> bool:
    return any(path == r or r in path.parents for r in roots)


def check_stage_outputs(stage: Path, specs: List[Dict[str, Any]]) -> None:
    """Before rendering: every staged output path (after resolving directory and file symlinks) must stay
    out of the issued trees, so a preview or stage can never write documents/ or wiki-pdfs/."""
    roots = issued_roots()
    for spec in specs:
        d = stage / spec["doc_subdir"]
        names = [f"{spec['base_name']}_{L}.{ext}" for L in ("EN", "ES") for ext in ("html", "pdf")] + [f"{spec['base_name']}.manifest.json"]
        for n in names:
            target = (d / n).resolve()
            if _within(target, roots):
                raise SystemExit(f"staged output {d / n} resolves into the issued tree ({target}); refusing to render")


def check_issue_destinations(writes: List[tuple]) -> None:
    """Before publishing: each destination must be a regular path inside documents/ or wiki-pdfs/ after
    resolution; a symlinked file or directory that points elsewhere is refused."""
    roots = issued_roots()
    for dst, _ in writes:
        if dst.is_symlink():
            raise RuntimeError(f"issued destination {dst} is a symlink; refusing to publish")
        if not _within(dst.resolve(), roots):
            raise RuntimeError(f"issued destination {dst} resolves outside documents/ and wiki-pdfs/ ({dst.resolve()})")


def publish_with_rollback(writes: List[tuple]) -> None:
    """Write (destination, bytes) in order, in place, reading each back. On any failure, restore every
    destination whose bytes changed (or remove it if it did not exist) and raise, naming any restore that failed."""
    originals = {dst: (dst.read_bytes() if dst.is_file() else None) for dst, _ in writes}
    try:
        for dst, data in writes:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst.is_file() and not dst.is_symlink():
                with open(dst, "r+b") as f:
                    f.seek(0)
                    f.write(data)
                    f.truncate()
            else:
                dst.write_bytes(data)
            if dst.read_bytes() != data:
                raise IOError(f"readback mismatch after writing {dst}")
    except BaseException as exc:
        unresolved: List[str] = []
        for dst, b0 in originals.items():
            try:
                now = dst.read_bytes() if dst.is_file() else None
                if now == b0:
                    continue
                if b0 is None:
                    dst.unlink()
                else:
                    with open(dst, "r+b") as f:
                        f.seek(0)
                        f.write(b0)
                        f.truncate()
                    if dst.read_bytes() != b0:
                        unresolved.append(str(dst))
            except Exception as rexc:
                unresolved.append(f"{dst} ({rexc})")
        tail = f"; RESTORE FAILED for {unresolved}" if unresolved else "; every changed file was restored"
        raise RuntimeError(f"write failed ({exc}){tail}") from exc


# ── Declared input, offline rendering and the per-pair manifest (P4 S2) ──────────────────
# The plans read their factual seed from content/data/*.json and only use the live backend
# when its health check says tailnet_verified. Print rendering is offline by design: every
# /api/unit4/ call gets an honest "offline" 503 (never a mock success), so the page renders
# exactly the declared input. That input is either the repo files at the recorded commit or an
# explicit --snapshot file; the manifest records which bytes each page actually fetched.

MANIFEST_SCHEMA = "unit4-plan-pdf-pair/1"
SNAPSHOT_SCHEMA = "unit4-plan-input-snapshot/1"


def sha256_bytes(b: bytes) -> str:
    import hashlib
    return hashlib.sha256(b).hexdigest()


def _git(*args: str) -> str:
    try:
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ""


def repo_identity() -> Dict[str, Any]:
    dirty = _git("status", "--porcelain", "--", "plans", "content/data", "src", "tools/generate_static_plan_pdfs.py")
    return {"git_commit": _git("rev-parse", "HEAD"), "uncommitted_render_sources": bool(dirty)}


def load_snapshot(path: str) -> Dict[str, Any]:
    """An explicit, frozen plan input. Shape:
    {"schema": "unit4-plan-input-snapshot/1", "snapshot_id": str, "as_of": ISO time, "source": str,
     "files": {"<content/data file name>.json": <JSON object>, ...}}
    Each file replaces the repo's content/data file of the same name for this render only."""
    raw = Path(path).read_bytes()
    snap = json.loads(raw)
    problems = []
    if snap.get("schema") != SNAPSHOT_SCHEMA:
        problems.append(f"schema must be {SNAPSHOT_SCHEMA!r}")
    for k in ("snapshot_id", "as_of", "source"):
        if not str(snap.get(k) or "").strip():
            problems.append(f"missing {k}")
    files = snap.get("files")
    if not isinstance(files, dict) or not files:
        problems.append("files must be a non-empty object")
    else:
        for name, body in files.items():
            if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*\.json", name) or not isinstance(body, dict):
                problems.append(f"bad file entry {name!r}")
    if problems:
        raise SystemExit(f"--snapshot {path}: " + "; ".join(problems))
    snap["_sha256"] = sha256_bytes(raw)
    snap["_bytes"] = {n: (json.dumps(b, ensure_ascii=False, indent=2) + "\n").encode("utf-8") for n, b in files.items()}
    return snap


async def setup_declared_input_routes(page: Any, base_url: str, snapshot: Dict[str, Any] | None, served: List[Dict[str, Any]]) -> None:
    data_prefix = f"{base_url}/content/data/"

    async def handle_route(route: Any) -> None:
        url = route.request.url
        if "/api/unit4/" in url:
            await route.fulfill(status=503, content_type="application/json",
                                body=json.dumps({"ok": False, "offline": True, "reason": "static print render uses its declared input; no live backend"}))
            return
        if url.startswith(data_prefix):
            name = url[len(data_prefix):].split("?", 1)[0]
            if snapshot and name in snapshot["_bytes"]:
                body = snapshot["_bytes"][name]
                served.append({"file": f"content/data/{name}", "source": "snapshot", "sha256": sha256_bytes(body), "body": body})
                await route.fulfill(status=200, content_type="application/json", body=body)
                return
            disk = ROOT / "content" / "data" / name
            if disk.is_file():
                body = disk.read_bytes()  # one read: these exact bytes are hashed, checked and served
                served.append({"file": f"content/data/{name}", "source": "repo", "sha256": sha256_bytes(body), "body": body})
                await route.fulfill(status=200, content_type="application/json", body=body)
                return
            await route.continue_()
            return
        if url.startswith(base_url) or url.startswith("data:") or url.startswith("blob:") or "cdnjs.cloudflare.com" in url:
            await route.continue_()
            return
        await route.abort()

    await page.route("**/*", handle_route)


def bilingual_gaps(o: Any, path: str = "$") -> List[str]:
    """English text in the input with no Spanish counterpart (x_en/x_es, xEn/xEs, {en, es}). The renderer would
    otherwise keep an older Spanish string or fall back silently, so the pair cannot be issued as bilingual."""
    out: List[str] = []
    if isinstance(o, dict):
        def present(v: Any) -> bool:
            return isinstance(v, str) and bool(v.strip())
        for k, v in o.items():
            if present(v):
                for a, b in (("_en", "_es"), ("En", "Es")):
                    if k.endswith(a) and not present(o.get(k[: -len(a)] + b)):
                        out.append(f"{path}.{k[: -len(a)] + b}")
        if present(o.get("en")) and not present(o.get("es")):
            out.append(f"{path}.es")
        for k, v in o.items():
            out += bilingual_gaps(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += bilingual_gaps(v, f"{path}[{i}]")
    return out


def input_acceptance_problems(served: List[Dict[str, Any]], accepted: List[Dict[str, Any]]) -> List[str]:
    """A fetched input counts only when the component whose content is printed (the guide in #u4hBody) reports
    it applied that file at that revision (window.U4AcceptedInput, component "printed-guide", set after the
    component's own validation), and its text is bilingual. A hidden plan renderer accepting the input is recorded
    but is not enough: the printed view would still show its own built-in content."""
    problems: List[str] = []
    if not served:
        return ["no declared input was read; the page shows only its embedded baseline"]
    for x in {x["file"]: x for x in served}.values():
        name = x["file"].split("/")[-1]
        try:
            data = json.loads(x["body"])
        except Exception:
            problems.append(f"{name}: not valid JSON")
            continue
        rev = str((data.get("base_rev") or data.get("revision") or "") if isinstance(data, dict) else "")
        hits = [a for a in accepted if a.get("file") == name and str(a.get("base_rev")) == rev]
        if not any(a.get("component") == "printed-guide" for a in hits):
            if hits:
                problems.append(f"{name} (revision {rev}) was applied only by the hidden plan renderer, not by the printed guide, so this pair is preview only")
            else:
                problems.append(f"{name} (revision {rev or 'none'}) was not accepted by the renderer; it kept another source")
        gaps = bilingual_gaps(data)
        if gaps:
            problems.append(f"{name}: {len(gaps)} English text(s) without Spanish, e.g. {', '.join(gaps[:3])}")
    return problems


INCH_RE = re.compile(r'([+\-−]?)(\d+(?:\.\d+)?)(?:-(\d+)/(\d+))?\s*"')


FRACTION_RE = re.compile(r'^\s*([-−]?)(\d+)/(\d+)\s*"')


def parse_inches(text: str) -> float | None:
    f = FRACTION_RE.match(text or "")   # a bare fraction such as 3/4"
    if f:
        v = int(f.group(2)) / int(f.group(3))
        return -v if f.group(1) else v
    m = INCH_RE.search(text or "")
    if not m:
        return None
    v = float(m.group(2))
    if m.group(3):
        v += int(m.group(3)) / int(m.group(4))
    return -v if m.group(1) in ("-", "−") else v


def attic_derived_states(e: Dict[str, Any], basis: Dict[str, float]) -> Dict[str, str]:
    """The attic guide's printed conclusions, recomputed from the input with the same declared relationships:
    kit reconciled only for its R6 clear opening; joist bay gate B vs kit width (equal fits, wider backing,
    narrower header) from the measured B only; furnace passes when width and depth fit the clear opening."""
    def near(a: Any, b: Any) -> bool:
        return a is not None and b is not None and abs(float(a) - float(b)) < 1 / 32
    hw, hl, kw, kl = e.get("hatch_w"), e.get("hatch_l"), e.get("kit_w"), e.get("kit_l")
    if None in (hw, hl, kw, kl):
        kit = "unresolved"
    elif kw <= hw or kl <= hl:
        kit = "short"
    else:
        kit = "reconciled" if all(near(e.get(k), basis[k]) for k in ("hatch_w", "hatch_l", "kit_w", "kit_l")) else "not-reconciled"
    b = e.get("joist_b")
    if b is None or kw is None or kit != "reconciled":
        bay = "unresolved"
    else:
        bay = "fits" if near(b, kw) else ("backing" if b > kw else "header")
    fw, fd = e.get("fur_w"), e.get("fur_d")
    mw = None if None in (hw, fw) else hw - fw
    ml = None if None in (hl, fd) else hl - fd
    fur = "fail" if (mw is not None and mw <= 0) or (ml is not None and ml <= 0) else ("unresolved" if None in (mw, ml) else "pass")
    return {"kit_state": kit, "bay_decision": bay, "furnace_pass": fur}


def ks4_derived_states(e: Dict[str, Any], basis: Dict[str, Any]) -> Dict[str, str]:
    """The K-S4 guide's printed conclusions, recomputed from the input with the same relationships: run vs wall
    (scribe >= 0 fits); hood bottom minus counter inside the range maker's clearance; the lower 2x10 centred on
    Line B (bottom >= 70", 9-1/4" tall) inside the lower band; the 2x6 under the ceiling above the upper band
    start; the 1-gang box (3" above the canopy, 3" tall) inside the box band; models reconciled with the drawings."""
    def near(a: Any, b: Any) -> bool:
        return a is not None and b is not None and abs(float(a) - float(b)) < 1 / 32
    g = e.get
    run = [g("left_cab"), g("range_open"), g("right_cab")]
    run_fit = "unresolved" if g("wall_w") is None or None in run else ("fits" if g("wall_w") - sum(run) >= -1e-9 else "over")
    hood = g("hood_aff")
    if None in (hood, g("counter_h"), g("clr_min"), g("clr_max")):
        clear = "unresolved"
    else:
        c = round(hood - g("counter_h"), 4)
        clear = "low" if c < g("clr_min") else ("high" if c > g("clr_max") else "pass")
    if None in (hood, g("line_b"), g("low_min"), g("low_max")):
        low = "unresolved"
    else:
        bot = max(70.0, math.floor((hood + g("line_b") - 4.5) * 4 + 0.5) / 4)
        low = "within" if bot >= g("low_min") and bot + 9.25 <= g("low_max") else "outside"
    up = "unresolved" if None in (g("ceil_h"), g("up_min")) else ("within" if g("ceil_h") - 5.5 >= g("up_min") else "outside")
    if None in (hood, g("box_min"), g("box_max")):
        box = "unresolved"
    else:
        lo = max(g("box_min"), math.ceil(hood + 10.75 + 3))
        box = "within" if lo + 3 <= g("box_max") else "outside"
    hood_model = "reconciled" if g("hood_model") == basis.get("hood_model") and all(near(g(k), basis.get(k)) for k in ("chim_w", "chim_d", "duct_d", "line_b")) else "not-reconciled"
    range_model = "reconciled" if g("range_model") == basis.get("range_model") else "not-reconciled"
    area = "unresolved" if None in (g("wall_w"), g("ceil_h"), g("counter_h")) else "known"
    return {"run_fit": run_fit, "hood_clearance": clear, "lower_band": low, "upper_band": up, "box_band": box,
            "hood_model": hood_model, "range_model": range_model, "tile_area": area}


def json_path(data: Any, path: str) -> tuple:
    cur = data
    for k in path.split("."):
        if not isinstance(cur, dict) or k not in cur:
            return (False, None)
        cur = cur[k]
    return (True, cur)


def printed_text(html_text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", html_text)))


MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def is_todoist_card_link(label: str, url: str) -> bool:
    """Same rule as the guide: a todoist.com task link whose label is that task's own ID."""
    u = urllib.parse.urlsplit(url)
    host = (u.hostname or "").lower()
    if not (host == "todoist.com" or host.endswith(".todoist.com")):
        return False
    seg = [x for x in u.path.split("/") if x]
    if len(seg) >= 2 and seg[-2] == "task":
        tid = seg[-1].split("-")[-1]
    elif u.path.lower().endswith("/showtask"):
        tid = (urllib.parse.parse_qs(u.query).get("id") or [""])[0]
    else:
        tid = ""
    return bool(tid) and label == tid


def printed_hold_text(src: str, lang: str) -> str:
    """The words a hold prints as: the guide shows Markdown links as their labels (a Todoist task link labelled
    with its own ID as "Todoist card"), drops ** and backticks, and keeps every other word. The input text is not changed."""
    def lab(m: "re.Match[str]") -> str:
        label = m.group(1).replace("`", "").strip()
        if is_todoist_card_link(label, m.group(2)):
            return "tarjeta de Todoist" if lang == "es" else "Todoist card"
        return label
    t = MD_LINK_RE.sub(lab, src).replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", t).strip()


def fact_binding_problems(spec: Dict[str, Any], served: List[Dict[str, Any]], pages: List[Dict[str, Any]],
                          lang: str, static_html: str) -> tuple:
    """S3 acceptance for a plan whose printed guide binds input facts. It reads what the printed view shows
    (data-u4-fact slots, hold slots, drawing attributes, the final sheet text) and compares it with the input
    bytes this run served. The guide's own acceptance record is not evidence of visible application."""
    fb = spec.get("fact_bindings")
    if not fb:
        return [], {}
    src = next((x for x in served if x["file"].endswith("/" + fb["file"])), None)
    if src is None:
        return [f"{fb['file']} was not read, so no printed fact can be checked"], {}
    data = json.loads(src["body"])
    problems: List[str] = []
    expected: Dict[str, Any] = {}
    for f in fb["facts"]:
        ok, v = json_path(data, f["path"])
        if not ok or not (v is None or isinstance(v, (int, float))):
            problems.append(f"input {f['path']} missing or not a number")
            continue
        expected[f["id"]] = v
    for f in fb.get("text_facts", []):
        ok, v = json_path(data, f["path"])
        if not ok or not (v is None or isinstance(v, str)):
            problems.append(f"input {f['path']} missing or not a name")
            continue
        expected[f["id"]] = v.strip() if isinstance(v, str) else None
    text_ids = {f["id"] for f in fb.get("text_facts", [])}
    for cid, (a, b) in (fb.get("computed_facts") or {}).items():
        if a in expected and b in expected:
            expected[cid] = None if expected[a] is None or expected[b] is None else float(expected[a]) - float(expected[b])
    obs_slots = [s for p in pages for s in (p.get("facts_observed") or {}).get("slots", [])]
    obs_derived = [d for p in pages for d in (p.get("facts_observed") or {}).get("derived", [])]
    obs_holds = [h for p in pages for h in (p.get("facts_observed") or {}).get("holds", [])]
    stale = [t for p in pages for t in (p.get("facts_observed") or {}).get("stale", [])]
    geoms = [(p.get("facts_observed") or {}).get("geom", {}) for p in pages]
    summary: Dict[str, Any] = {"input": fb["file"], "facts": {}, "holds": {}, "geometry": {}}
    if stale:
        problems.append(f"printed view says it was not refreshed: {stale[0]}")
    for fid, v in expected.items():
        if fid in text_ids or fid in (fb.get("computed_facts") or {}):
            continue
        slots = [s for s in obs_slots if s["fact"] == fid]
        bad = []
        for s in slots:
            if v is None:
                if not s["unresolved"]:
                    bad.append(s["text"])
            else:
                got = parse_inches(s["text"])
                if s["unresolved"] or got is None or abs(got - float(v)) > 1 / 32:
                    bad.append(s["text"])
        summary["facts"][fid] = {"input": v, "printed_slots": len(slots), "mismatched": bad[:3]}
        if not slots:
            problems.append(f"fact {fid}: no printed slot shows it")
        elif bad:
            problems.append(f"fact {fid}: input {v} but printed {bad[0]!r}")
    rev = str(data.get("base_rev") or data.get("revision") or "")
    rev_slots = [s["text"] for s in obs_slots if s["fact"] == "rev"]
    if not rev_slots or any(t != rev for t in rev_slots):
        problems.append(f"printed data revision {rev_slots[:1]} does not equal the input revision {rev!r}")
    raw_holds = data.get(fb["holds_path"]) if fb.get("holds_path") else []
    if fb.get("holds_path") and not isinstance(raw_holds, list):
        problems.append(f"input {fb['holds_path']} missing or not a list (a missing hold list is not 'no holds')")
        raw_holds = []
    holds = [h for h in raw_holds if isinstance(h, dict) and "HOLD" in str(h.get("status", ""))]
    holds += [{"id": f"hold-{i + 1}", "en": h, "es": h} for i, h in enumerate(raw_holds) if isinstance(h, str)]
    for h in holds:
        src = str(h.get("es") if lang == "es" else h.get("en") or "").strip()
        summary.setdefault("hold_links", {})[str(h.get("id"))] = [{"label": a, "url": u} for a, u in MD_LINK_RE.findall(src)]
        want = printed_hold_text(src, lang)
        seen = [o for o in obs_holds if o["id"] == str(h.get("id"))]
        summary["holds"][str(h.get("id"))] = bool(seen)
        if not seen or not any(want and want in o["text"] for o in seen):
            problems.append(f"active hold {h.get('id')} is not printed with its {lang.upper()} input text")
    if fb.get("derived"):
        want_states = (ks4_derived_states(expected, fb.get("model_basis") or {}) if fb.get("derive") == "ks4"
                       else attic_derived_states(expected, fb.get("kit_basis") or {}))
        summary["derived"] = {}
        if "fire_gate" in fb["derived"]:
            _, g = json_path(data, fb.get("fire_gate_path", ""))
            want_states["fire_gate"] = (fb.get("fire_gate_status") or {}).get(str(g or "").strip(), "hold")
        if "walkway_limit" in fb["derived"]:
            want_states["walkway_limit"] = "unresolved" if any(expected.get(k) is None for k in fb.get("route_inputs", [])) else "known"
        for did in fb["derived"]:
            seen = [d for d in obs_derived if d["id"] == did]
            if did == "walkway_limit" and want_states[did] == "known":
                # inputs known: each printed verdict must agree with its own printed length (20 ft limit)
                bad = []
                for d in seen:
                    try:
                        v = float(d.get("value"))
                    except (TypeError, ValueError):
                        bad.append(d)
                        continue
                    if d["state"] != ("within" if v <= 20.0 else "over"):
                        bad.append(d)
                summary["derived"][did] = {"input_state": "known", "printed_states": sorted({d["state"] for d in seen})}
                if not seen:
                    problems.append("conclusion walkway_limit: not printed")
                elif bad:
                    problems.append(f"conclusion walkway_limit: printed {bad[0]['state']!r} disagrees with its length {bad[0].get('value')}")
                continue
            got = sorted({d["state"] for d in seen})
            summary["derived"][did] = {"input_state": want_states.get(did), "printed_states": got}
            if not seen:
                problems.append(f"conclusion {did}: not printed")
            elif got != [want_states.get(did)]:
                problems.append(f"conclusion {did}: input gives {want_states.get(did)!r} but the sheet prints {got}")
    for g in fb.get("geometry", []):
        first = next((x for x in geoms if g["num"][0] in x and g["den"][0] in x), None)
        a, b = (expected.get(g["facts"][0]), expected.get(g["facts"][1]))
        if first is None:
            problems.append(f"drawing check '{g['what']}': the printed drawing has no {g['num'][0]}/{g['den'][0]} element")
            continue
        try:
            got = float(first[g["num"][0]][g["num"][1]]) / float(first[g["den"][0]][g["den"][1]])
        except (TypeError, ValueError, ZeroDivisionError):
            problems.append(f"drawing check '{g['what']}': unreadable attributes")
            continue
        if a is None or b is None:
            if not (first[g["num"][0]].get("unresolved") or first[g["den"][0]].get("unresolved")):
                problems.append(f"drawing check '{g['what']}': input unresolved but the drawing is not marked unresolved")
            summary["geometry"][g["what"]] = {"printed_ratio": round(got, 4), "input_ratio": None}
            continue
        want = float(a) / float(b)
        summary["geometry"][g["what"]] = {"printed_ratio": round(got, 4), "input_ratio": round(want, 4)}
        if abs(got - want) > 0.02 * want:
            problems.append(f"drawing check '{g['what']}': printed ratio {got:.3f}, input {want:.3f}")
    text = printed_text(static_html)
    for bp in fb.get("baseline_pairs", []):
        vals = [expected.get(f) for f in bp["facts"]]
        if None in vals or [float(x) for x in vals] == [float(x) for x in bp["baseline"]]:
            continue
        w, l = bp["baseline"]
        if re.search(rf'(?<![\d./-]){w}"\s*[×x]\s*{l}"', text):
            problems.append(f"the sheet still prints the built-in {w}\" × {l}\" although the input says {vals[0]} × {vals[1]}")
    for bl in fb.get("baseline_literals", []):
        v = expected.get(bl["fact"])
        if v is not None and abs(float(v) - float(bl["baseline"])) > 1 / 32 and bl["text"] in text:
            problems.append(f"the sheet still prints the built-in {bl['text']} although the input {bl['fact']} is {v}")
    return problems, summary


def renderer_identity(spec: Dict[str, Any]) -> Dict[str, str]:
    """Full hashes of everything that shapes this pair besides its data: the plan's own renderer files, the
    shared plan vendor scripts and this producer (its print template). Reuse of an issued pair must match these."""
    d = ROOT / spec["url_path"].strip("/")
    files = [f for f in sorted(d.glob("*")) if f.is_file() and f.suffix in (".html", ".js", ".css")]
    files += [f for f in sorted((ROOT / "plans" / "vendor").glob("*")) if f.is_file() and f.suffix in (".js", ".css")]
    files.append(Path(__file__).resolve())
    return {str(f.relative_to(ROOT)): sha256_bytes(f.read_bytes()) for f in files}


def source_note(lang: str, rendered_rev: Any, input_decl: Dict[str, Any]) -> str:
    """Printed on every sheet: which data revision this is and that it is an offline print, not a live view."""
    es = lang == "es"
    rev = f"{'Datos' if es else 'Data'} {rendered_rev}" if rendered_rev else ""
    if input_decl["kind"] == "snapshot":
        src = f"{'instantánea' if es else 'snapshot'} {input_decl['snapshot_id']} ({'al' if es else 'as of'} {input_decl['as_of'][:10]})"
    else:
        src = f"{'fuente del wiki' if es else 'wiki source'} {input_decl['git_commit'][:7]}"
    offline = "impreso sin conexión; ver el plano en vivo para cambios" if es else "printed offline; check the live plan for later changes"
    return " · ".join(x for x in (rev, src, offline) if x)


async def render_plan_pair(browser: Any, page: Any, base_url: str, spec: Dict[str, Any], stage: Path,
                           input_decl: Dict[str, Any], served: List[Dict[str, Any]]) -> Dict[str, Any]:
    entry: Dict[str, Any] = {"plan_id": spec["plan_id"], "base_name": spec["base_name"], "doc_subdir": spec["doc_subdir"],
                             "issue_label": spec["rev_label"],
                             "scope": "builder reference print: every tab and wall sheet of the plan, EN and ES editions",
                             "render_generation": renderer_identity(spec), "languages": {}, "problems": []}
    for lang in ("en", "es"):
        lang_up = lang.upper()
        rec: Dict[str, Any] = {}
        entry["languages"][lang] = rec
        try:
            served.clear()
            url = f"{base_url}{spec['url_path']}?u4_shell=1&embed=1&standalone=1&lang={lang}&theme=light"
            await page.goto(url)
            await page.wait_for_load_state("networkidle")
            await page.wait_for_timeout(240)
            rec["inputs_consumed"] = sorted({(x["file"], x["source"], x["sha256"]) for x in served})
            rec["inputs_consumed"] = [dict(zip(("file", "source", "sha256"), t)) for t in rec["inputs_consumed"]]
            rec["rendered_revision"] = await page.evaluate("() => { const b = document.getElementById('rev-badge'); return b ? b.innerText.trim() : null; }")
            accepted = await page.evaluate("() => window.U4AcceptedInput || []")
            rec["inputs_accepted"] = accepted
            rec["input_problems"] = input_acceptance_problems(served, accepted)
            captured_pages = await capture_plan_pages(page)
            out_dir = stage / spec["doc_subdir"]
            out_dir.mkdir(parents=True, exist_ok=True)
            html_file = out_dir / f"{spec['base_name']}_{lang_up}.html"
            pdf_file = out_dir / f"{spec['base_name']}_{lang_up}.pdf"
            note = source_note(lang, rec["rendered_revision"], input_decl)
            if rec["input_problems"]:
                note = ("VISTA PREVIA, no emitido · " if lang == "es" else "PREVIEW, not issued · ") + note
            draft = build_static_html(spec, lang, captured_pages, note)
            fact_probs, rec["printed_fact_check"] = fact_binding_problems(spec, served, captured_pages, lang, draft)
            if fact_probs:
                rec["input_problems"] = rec["input_problems"] + fact_probs
                if not note.startswith(("PREVIEW", "VISTA")):
                    note = ("VISTA PREVIA, no emitido · " if lang == "es" else "PREVIEW, not issued · ") + note
                draft = build_static_html(spec, lang, captured_pages, note)
            html_file.write_text(draft, encoding="utf-8")
            expected = expected_item_count(captured_pages)
            report = await render_pdf_with_browser(browser, html_file, pdf_file, expected)
            rec.update({
                "html": str(html_file.relative_to(stage)), "html_sha256": sha256_bytes(html_file.read_bytes()),
                "pdf": str(pdf_file.relative_to(stage)), "pdf_sha256": sha256_bytes(pdf_file.read_bytes()), "pdf_bytes": pdf_file.stat().st_size,
                "steps": len(captured_pages), "sheets": report["sheets"], "continuation_sheets": report["continuations"],
                "selected_items": expected, "printed_items": report["itemsAfter"],
                "min_text": report.get("min_text"),
                "item_check_scope": "selected page content preserved in print (S1); not proof of bilingual or factual completeness",
            })
            print(f"[OK] {spec['plan_id']} {lang_up}: {len(captured_pages)} steps -> {report['sheets']} sheets, "
                  f"{report['itemsAfter']}/{expected} items, {pdf_file.stat().st_size:,} bytes")
        except Exception as exc:  # one failed language never yields a half-issued pair
            entry["problems"].append(f"{lang_up}: {exc}")
            print(f"[FAIL] {spec['plan_id']} {lang_up}: {exc}")
    for lang_key, rec in entry["languages"].items():
        for prob in rec.get("input_problems", []):
            entry["problems"].append(f"{lang_key.upper()}: {prob}")
    en_in = entry["languages"]["en"].get("inputs_consumed")
    es_in = entry["languages"]["es"].get("inputs_consumed")
    if en_in is not None and es_in is not None and en_in != es_in:
        entry["problems"].append("EN and ES pages consumed different input bytes")
    entry["status"] = "complete" if not entry["problems"] else "incomplete"
    return entry


async def capture_plan_pages(page: Any) -> List[Dict[str, Any]]:
    """Walk every primary tab (and every wall sub-tab) of the loaded plan and extract its printable content."""
    tab_count = await page.evaluate(
        """() => {
            const tl = document.querySelector('#u4hBody [role="tablist"], #u4gBody [role="tablist"], [role="tablist"]');
            if (!tl) return 0;
            return tl.querySelectorAll('button, [role="tab"]').length;
        }"""
    )
    captured_pages: List[Dict[str, Any]] = []
    for ti in range(max(1, int(tab_count))):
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
        # Select the full ("All") schedule on multi-wall cabinet lists, then one page per wall.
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
                snap["facts_observed"] = await page.evaluate(OBSERVE_FACTS_JS)
                snap["tab_label"] = f"{tab_lbl} ({w_lbl})" if w_lbl else tab_lbl
                snap["stepTitle"] = w_lbl or snap["stepTitle"]
                captured_pages.append(snap)
        else:
            await page.wait_for_timeout(80)
            snap = await page.evaluate(EXTRACT_TAB_JS)
            snap["facts_observed"] = await page.evaluate(OBSERVE_FACTS_JS)
            snap["tab_label"] = tab_lbl
            captured_pages.append(snap)
    return captured_pages


def parse_args(argv: List[str]) -> Any:
    import argparse
    ap = argparse.ArgumentParser(description="Render complete EN/ES static plan PDFs from a declared input.")
    ap.add_argument("--only", default="", help="comma-separated plan_ids (default: all)")
    ap.add_argument("--out-dir", default="", help="preview/staging: write the pair(s) and manifests here; no issued file is touched")
    ap.add_argument("--snapshot", default="", help=f"explicit frozen input ({SNAPSHOT_SCHEMA}); default: repo content/data at HEAD")
    ap.add_argument("--sync-smb", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.sync_smb:
        raise SystemExit("--sync-smb is retired: this tool no longer writes Unit 4 project folders. Stage with --out-dir and "
                         "publish project copies through unit4_pipeline.py's validated publication step (docs/BACKEND-ARCHITECTURE.md, P4 S2).")
    return a


async def capture_all(argv: List[str] | None = None) -> int:
    """Stage every requested pair, write one manifest per pair, then (issue mode only) replace the
    documents/ and wiki-pdfs/ copies — and only when every requested pair is complete."""
    import tempfile
    args = parse_args(sys.argv[1:] if argv is None else argv)
    only = {x for x in args.only.split(",") if x}
    unknown = only - {s["plan_id"] for s in PLAN_SPECS}
    if unknown:
        raise SystemExit(f"--only: unknown plan_id(s) {sorted(unknown)}; known: {[s['plan_id'] for s in PLAN_SPECS]}")
    snapshot = load_snapshot(args.snapshot) if args.snapshot else None
    preview_dir = Path(args.out_dir).resolve() if args.out_dir else None
    if preview_dir:
        for issued in (ROOT / "documents", ROOT / "wiki-pdfs"):
            issued_r = issued.resolve()
            if preview_dir == issued_r or issued_r in preview_dir.parents:
                raise SystemExit(f"--out-dir {preview_dir} is inside the issued tree {issued_r}; stage previews elsewhere")
    stage = preview_dir or Path(tempfile.mkdtemp(prefix="u4-plan-pdf-stage-"))
    ident = repo_identity()
    input_decl: Dict[str, Any] = (
        {"kind": "snapshot", "snapshot_id": snapshot["snapshot_id"], "snapshot_sha256": snapshot["_sha256"],
         "as_of": snapshot["as_of"], "source": snapshot["source"], "files": sorted(snapshot["files"])}
        if snapshot else {"kind": "repo", "git_commit": ident["git_commit"], "uncommitted_render_sources": ident["uncommitted_render_sources"]}
    )
    check_stage_outputs(stage, [s_ for s_ in PLAN_SPECS if not only or s_["plan_id"] in only])
    served: List[Dict[str, Any]] = []
    entries: List[Dict[str, Any]] = []
    server, base_url = gate.start_server(ROOT)
    try:
        async with async_playwright() as pw:
            executable = gate.find_chromium_executable()
            browser = await pw.chromium.launch(**({"executable_path": executable} if executable else {}))
            page = await browser.new_page(viewport={"width": 1440, "height": 960})
            await setup_declared_input_routes(page, base_url, snapshot, served)
            for spec in PLAN_SPECS:
                if only and spec["plan_id"] not in only:
                    continue
                entries.append(await render_plan_pair(browser, page, base_url, spec, stage, input_decl, served))
            await browser.close()
    finally:
        server.shutdown()
        server.server_close()

    if snapshot:
        used = {i["file"].split("/")[-1] for e in entries for l in e["languages"].values() for i in l.get("inputs_consumed", []) if i["source"] == "snapshot"}
        for e in entries:
            if not any(i["source"] == "snapshot" for l in e["languages"].values() for i in l.get("inputs_consumed", [])):
                e["problems"].append("declared snapshot was not consumed by this plan (it reads no snapshot file)")
                e["status"] = "incomplete"
        for n in sorted(set(snapshot["files"]) - used):
            print(f"[WARN] snapshot file {n} was not read by any rendered plan")

    all_complete = bool(entries) and all(e["status"] == "complete" for e in entries)
    generated_at = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(timespec="seconds")

    def manifest_bytes(e: Dict[str, Any], issue_state: str, note: str = "") -> bytes:
        body = {k: v for k, v in e.items() if not k.startswith("_")}
        for rec in body.get("languages", {}).values():
            rec.pop("input_problems", None)
        m = {"schema": MANIFEST_SCHEMA, "generated_at": generated_at, "generator": {"path": "tools/generate_static_plan_pdfs.py", **ident},
             "input": input_decl, "offline_render": True, "live_freshness": "not claimed; rendered from the declared input only",
             "issue_state": issue_state, **({"issue_note": note} if note else {}), **body}
        return (json.dumps(m, indent=1, ensure_ascii=False) + "\n").encode("utf-8")

    def write_stage_manifests(state: str, note: str = "") -> None:
        for e in entries:
            mpath = stage / e["doc_subdir"] / f"{e['base_name']}.manifest.json"
            mpath.parent.mkdir(parents=True, exist_ok=True)
            mpath.write_bytes(manifest_bytes(e, state, note))

    if preview_dir:
        write_stage_manifests("preview")
        print(f"[PREVIEW] {len(entries)} pair(s) staged in {stage}; {'all complete' if all_complete else 'INCOMPLETE — see manifests'}")
        return 0 if all_complete else 3
    if not all_complete:
        write_stage_manifests("not_issued", "incomplete pair(s); issued files unchanged")
        print(f"[NOT ISSUED] incomplete pair(s); issued documents/ and wiki-pdfs/ files left unchanged. Staged output: {stage}")
        return 3

    # Publication: the whole requested set, with preimages kept, each write read back, and every changed file
    # restored on any failure. Sequential writes, not atomic visibility. The issued manifests are written last.
    writes: List[tuple] = []
    for e in entries:
        for l in e["languages"].values():
            for key in ("html", "pdf"):
                writes.append((ROOT / "documents" / l[key], (stage / l[key]).read_bytes()))
            writes.append((ROOT / "wiki-pdfs" / Path(l["pdf"]).name, (stage / l["pdf"]).read_bytes()))
    for e in entries:
        writes.append((ROOT / "documents" / e["doc_subdir"] / f"{e['base_name']}.manifest.json", manifest_bytes(e, "issued")))
    try:
        check_issue_destinations(writes)
        publish_with_rollback(writes)
    except RuntimeError as exc:
        write_stage_manifests("not_issued", f"publication failed: {exc}")
        print(f"[NOT ISSUED] {exc}. Staged output kept: {stage}")
        return 4
    shutil.rmtree(stage, ignore_errors=True)
    print(f"[ISSUED] {len(entries)} complete pair(s) to documents/ and wiki-pdfs/ (publish by PR).")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(capture_all()))
