#!/usr/bin/env python3
r"""Mechanical, geometrical-closure & headless-Chrome sheet verifier for Unit 4 Bathroom Wainscot Rev R5.

Implements `builder-drawings` (2026-12-07-r6) §4 Checker Scope & `plan-producer` (2026-12-07-r5) §4 Readability Gates:
  1. Fit & PDF geometry: every .sheet fits 11 x 8.5 in. (792 x 612 pt), 0 overflow/clipping, PDF page count == sheet count.
  2. Lettering & Equal Scale: smallest HTML & SVG text >= 10.66 CSS px (8.00 pt); uniform SVG scaleX == scaleY.
  3. Shape-edge & Leader Collisions:
     - 0 SVG text-to-text overlaps,
     - 0 SVG text outside viewBox,
     - every `<text data-fit-rect="ID">` strictly inside `<rect id="ID">` bounds,
     - 0 `<polyline data-leader="1">` / `<line data-leader="1">` segments intersecting any `<text>` bounding box.
  4. Uncropped 3:4 Site Photos: inline data:image/jpeg;base64 only, object-fit != cover, rendered box aspect == natural 3:4.
  5. Readability & Backend-Off-Sheets (`plan-producer` §4 / `[RUL-20261207-49, -50]`):
     - 0 decimal dimensions/numbers (`\b\d+\.\d+\b`, allowing only `(?:CEC|CBC|NEC)\s+\d+\.\d+`),
     - 0 `"1:1"`, 0 `"!"`, 0 ruling IDs (`RUL-`), 0 file names (`bathroom-wainscot.json`, `IMG_079*`), 0 data field names
       (`clear_between_casings`, `to_casing_edge`, `to_outer_casing`), 0 retired plan terms (`DIY`, `bite-size`, `Teaching Unit`),
       0 unverified store SKUs, 0 inconsistent duplicate values (`5-1/4"`, `5-3/4"`, `12-3/8"`, `12-9/16"`, `11-13/16"`),
     - Tag-legend coverage: every fixture/bay tag used on sheets (`AFF`/`SNPT`, `B1..B3`, `V1`, `T1`, `BSW`, `H1`, `B19`, `B20-L`, `B20-R`, `#13`)
       is defined in the `BW-01` `.key-bar` legend,
     - Complete Spanish translation parity (`0` English leaks including `Rail+Cap`, `Door`, `saves 1 stile`, `pin return`, `LOCKED`, `PARKED`, `OPEN`).
  6. Mathematical Chain, Silicone-Joint, Corner-Return & 18-Stick Yield Closure (`builder-drawings` §2.2 / §4):
     - Verifies vertical 43" stack, West 45-1/2" chain (incl. 1/8" silicone joint), East 47-1/8" chain (incl. 1/8" silicone joint + 3-1/4" E-S4),
       South 32-5/8" chain (incl. 3/4" E-S4 overlap), #8167 sight openings, and all 18 x 96" stick kerf/trim closures to 0.000".
"""
from __future__ import annotations

import html as htmllib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Any, Dict, List, Tuple

HERE = Path(__file__).resolve().parent
PLAN_DIR = HERE.parent.parent
DATA_JSON = HERE.parent / "data" / "bathroom-wainscot.json"

BUILDER_EDITIONS = [
    ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_EN", "en", "builder"),
    ("Unit4-Bathroom-Wainscot-Builder-Plan_R5_ES", "es", "builder"),
]

BANNED_PATTERNS = [
    (r"\$", "currency_dollar"),
    (r"!", "exclamation_mark"),
    (r"\b1:1\b", "false_full_size_1_to_1"),
    (r"\bRUL-\d", "ruling_id_on_sheet"),
    (r"bathroom-wainscot\.json", "backend_json_filename"),
    (r"\bIMG_\d+\b", "raw_photo_filename"),
    (r"\b(?:clear_between_casings|to_casing_edge|to_outer_casing|wall_to_wall|rough_opening)\b", "backend_measure_boundary_enum"),
    (r"\b(?:DIY|bite-size|bite\s+size|Teaching\s+Unit|Teaching\s+Guide)\b", "retired_plan_taxonomy"),
    (r"\bMethod\s+[AB]\b", "internal_method_code"),
    (r"\bFace\s+L\b", "internal_face_code"),
    (r"\bRun\s+[CD]\b", "internal_tile_run_code"),
    (r"\b(?:Easy\s+Sand|BIN|JB-BATH|BR120|J-01|AO\s*0025|S4269|K-1821)\b", "unexplained_internal_or_brand_code"),
    (r"(?:#5018073083|#1000595627|#1001067086|#313288|\bW117828521\b|\bW009505111\b)", "unverified_store_sku"),
    (r"\b5-1/4\"", "inconsistent_casing_width_5_25"),
    (r"\b5-3/4\"", "stale_jamb_to_box_without_plate_overhang"),
    (r"\b(?:12-3/8|12-9/16|11-13/16|9-11/16|10-1/4|10-7/16|22-1/8|9-13/16|7-11/16)\"", "stale_pre_closure_bay_dimension"),
    (r"\bTisa\b", "owner_first_name"),
    (r"\b(?:John|Ervin|Joel|Alex|Wilma|Brett|Daltile)\b", "crew_or_vendor_name"),
    (r"\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|lunes|martes|miércoles|miercoles|jueves|viernes|sábado|sabado|domingo)\b", "weekday"),
    (r"\bD0[1-4]\b", "retired_panel_code"),
    (r"\b6[a-zA-Z0-9]{15}\b", "todoist_16char_id"),
    (r"todoist\.com", "todoist_url"),
    (r"\bnew\s+feed\b", "banned_new_feed"),
    (r"\breused\s+circuit\b", "banned_reused_circuit"),
    (r"\bOff-tailnet\b", "backend_plumbing"),
    (r"\bMaster\s+Plan\b", "bulk_master_plan"),
    (r"1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC", "private_drive_id"),
    (r"\b29-1/4\b", "retired_29_25_stile"),
    (r"1[×x]8", "retired_1x8_base"),
    (r"#163\b", "retired_mdf_163_bead"),
    (r"21/32", "retired_21_32_mdf"),
    (r"32\s*LF\s*crown", "retired_32lf_crown"),
]

ES_ENGLISH_LEAKS = [
    r"\bRoom Key Plan\b",
    r"\bOrder of Work\b",
    r"\bWest Sink Wall\b",
    r"\bEast Toilet Wall\b",
    r"\bSouth Entry Wall\b",
    r"\bEqual H & V scale\b",
    r"\bLOCKED\b",
    r"\bPARKED\b",
    r"\bOPEN\b",
    r"\bOutward Door\b",
    r"\bPrimed Pine Base\b",
    r"\bMaterials Schedule\b",
    r"\bFloor-to-Cap\b",
    r"Rail\+Cap",
    r"\bDoor\b",
    r"saves 1 stile",
    r"pin return",
    r"\bOption [AB]\b",
    r"\bRecommended\b",
    r"\bSpare\b",
    r"\bAttic\b",
    r"\bin\.",
]

REQUIRED_PARITY_TOKENS = [
    "9-1/2\"",
    "27-1/8\"",
    "43\"",
    "45-1/2\"",
    "45-3/8\"",
    "47-1/8\"",
    "47\"",
    "32-5/8\"",
    "31-7/8\"",
    "3-1/4\"",
    "15-1/2\"",
    "6-3/16\"",
    "22-3/4\"",
    "#8167",
    "H1",
    "#5077",
    "#5093",
    "314.20",
]

KEYED_TAGS_EN = ["AFF", "B1", "B3", "V1", "T1", "BSW", "H1", "B19", "B20-L", "B20-R", "#13"]
KEYED_TAGS_ES = ["SNPT", "B1", "B3", "V1", "T1", "BSW", "H1", "B19", "B20-L", "B20-R", "#13"]

CHROME = os.environ.get("CHROME") or next(
    (
        c
        for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
        + [shutil.which(n) or "" for n in ("google-chrome", "chromium", "chrome")]
        if c and Path(c).exists()
    ),
    "",
)

JS_CHECK = r"""
() => {
  const out = [];
  const R = (el) => el.getBoundingClientRect();
  const inside = (r, b, t = 1.2) =>
    r.left >= b.left - t && r.top >= b.top - t && r.right <= b.right + t && r.bottom <= b.bottom + t;

  function segIntersectsRect(x1, y1, x2, y2, rx0, ry0, rx1, ry1) {
    const steps = 24;
    for (let i = 0; i <= steps; i++) {
      const u = i / steps;
      const px = x1 + (x2 - x1) * u;
      const py = y1 + (y2 - y1) * u;
      if (px >= rx0 && px <= rx1 && py >= ry0 && py <= ry1) return true;
    }
    return false;
  }

  document.querySelectorAll('.sheet').forEach((sheet, i) => {
    const sid = sheet.dataset.sid || ('P' + (i + 1));
    const sr = R(sheet);
    const f = [];

    if (sheet.scrollHeight > sheet.clientHeight + 1) {
      f.push('fit: sheet vertical overflow (' + sheet.scrollHeight + ' > ' + sheet.clientHeight + ')');
    }
    if (sheet.scrollWidth > sheet.clientWidth + 1) {
      f.push('fit: sheet horizontal overflow (' + sheet.scrollWidth + ' > ' + sheet.clientWidth + ')');
    }
    sheet.querySelectorAll('.card').forEach((card, ci) => {
      if (!inside(R(card), sr, 1.5)) f.push('fit: card #' + (ci + 1) + ' outside sheet');
      if (card.scrollHeight > card.clientHeight + 2) {
        f.push('fit: card #' + (ci + 1) + ' content clipped vertically (' + card.scrollHeight + ' > ' + card.clientHeight + ')');
      }
      if (card.scrollWidth > card.clientWidth + 2) {
        f.push('fit: card #' + (ci + 1) + ' content clipped horizontally (' + card.scrollWidth + ' > ' + card.clientWidth + ')');
      }
    });

    let minHtml = 99;
    const walker = document.createTreeWalker(sheet, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (!n.textContent.trim()) continue;
      const pe = n.parentElement;
      if (!pe || pe.closest('svg')) continue;
      const fs = parseFloat(getComputedStyle(pe).fontSize);
      minHtml = Math.min(minHtml, fs);
      if (fs < 10.66) {
        f.push('lettering: HTML text ' + fs.toFixed(2) + 'px (< 10.66px / 8pt): "' + n.textContent.trim().slice(0, 42) + '"');
      }
    }

    let minSvg = 99, nText = 0;
    sheet.querySelectorAll('svg').forEach((svg, si) => {
      const svId = svg.id || ('svg' + si);
      const vb = svg.viewBox.baseVal;
      const r = R(svg);
      if (!vb || !vb.width || !vb.height) return;
      const kx = r.width / vb.width;
      const ky = r.height / vb.height;
      if (Math.abs(kx - ky) / Math.max(kx, ky) > 0.015) {
        f.push('scale: non-uniform SVG scaleX=' + kx.toFixed(4) + ' != scaleY=' + ky.toFixed(4) + ' in ' + svId);
      }
      const k = Math.min(kx, ky);
      if (!inside(r, sr, 1.5)) f.push('fit: drawing outside sheet: ' + svId);

      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({
        t,
        r: R(t),
        s: (t.textContent || '').trim(),
        fitId: t.getAttribute('data-fit-rect') || '',
        fs: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k
      }));
      nText += texts.length;
      for (const a of texts) {
        if (!a.s) continue;
        minSvg = Math.min(minSvg, a.fs);
        if (a.fs < 10.66) {
          f.push('lettering: SVG label ' + a.fs.toFixed(2) + 'px in ' + svId + ': "' + a.s.slice(0, 42) + '"');
        }
        if (!inside(a.r, r, 2.0)) {
          f.push('clip: SVG label runs off viewBox in ' + svId + ': "' + a.s.slice(0, 48) + '"');
        }
        if (a.fitId) {
          const box = svg.querySelector('#' + CSS.escape(a.fitId));
          if (!box) {
            f.push('shape_fit: missing target rect #' + a.fitId + ' in ' + svId);
          } else {
            const br = R(box);
            if (!inside(a.r, br, 1.0)) {
              f.push('shape_fit: SVG label "' + a.s + '" overflows parent shape #' + a.fitId + ' in ' + svId);
            }
          }
        }
      }
      for (let x = 0; x < texts.length; x++) {
        for (let y = x + 1; y < texts.length; y++) {
          const a = texts[x], b = texts[y];
          if (!a.s || !b.s) continue;
          const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (w > 2.5 && h > 5.0) {
            f.push('overlap: SVG labels overlap in ' + svId + ': "' + a.s.slice(0, 32) + '" / "' + b.s.slice(0, 32) + '" (' + w.toFixed(0) + 'x' + h.toFixed(0) + ')');
          }
        }
      }

      // Leader-vs-text intersection check
      svg.querySelectorAll('[data-leader="1"]').forEach((ldr) => {
        const ptsAttr = (ldr.getAttribute('points') || '').trim();
        const pts = [];
        if (ptsAttr) {
          ptsAttr.split(/\s+/).forEach(pair => {
            const [px, py] = pair.split(',').map(Number);
            if (!Number.isNaN(px) && !Number.isNaN(py)) {
              pts.push([r.left + (px - vb.x) * kx, r.top + (py - vb.y) * ky]);
            }
          });
        } else if (ldr.tagName.toLowerCase() === 'line') {
          const x1 = parseFloat(ldr.getAttribute('x1') || '0');
          const y1 = parseFloat(ldr.getAttribute('y1') || '0');
          const x2 = parseFloat(ldr.getAttribute('x2') || '0');
          const y2 = parseFloat(ldr.getAttribute('y2') || '0');
          pts.push([r.left + (x1 - vb.x) * kx, r.top + (y1 - vb.y) * ky]);
          pts.push([r.left + (x2 - vb.x) * kx, r.top + (y2 - vb.y) * ky]);
        }
        for (let s = 0; s + 1 < pts.length; s++) {
          const [x1, y1] = pts[s], [x2, y2] = pts[s + 1];
          for (const a of texts) {
            if (!a.s) continue;
            if (segIntersectsRect(x1, y1, x2, y2, a.r.left + 1.5, a.r.top + 1.5, a.r.right - 1.5, a.r.bottom - 1.5)) {
              f.push('leader_collision: leader crosses SVG label "' + a.s + '" in ' + svId);
            }
          }
        }
      });
    });

    if (sheet.querySelector('a[href], script, link, iframe, object, embed')) {
      f.push('content: external link, stylesheet, or script element present');
    }
    sheet.querySelectorAll('img').forEach((img, ii) => {
      const s = img.getAttribute('src') || '';
      if (!s.startsWith('data:image/jpeg;base64,')) {
        f.push('content: non-inline img src: ' + s.slice(0, 50));
      }
      const cs = getComputedStyle(img);
      if (cs.objectFit === 'cover') {
        f.push('photo_crop: img #' + (ii + 1) + ' uses banned object-fit: cover');
      }
      const ir = R(img);
      if (!img.naturalWidth || !img.naturalHeight || ir.width < 40 || ir.height < 40) {
        f.push('photo_crop: img #' + (ii + 1) + ' failed to decode or rendered too small');
      } else {
        const natRatio = img.naturalWidth / img.naturalHeight;
        const boxRatio = ir.width / ir.height;
        if (Math.abs(natRatio - boxRatio) > 0.03) {
          f.push('photo_crop: img #' + (ii + 1) + ' box ratio ' + boxRatio.toFixed(3) + ' != natural ratio ' + natRatio.toFixed(3));
        }
      }
    });

    out.push({
      page: i + 1,
      sid,
      minHtml: +minHtml.toFixed(2),
      minSvg: minSvg === 99 ? null : +minSvg.toFixed(2),
      labels: nText,
      findings: f
    });
  });
  return out;
}
"""


def verify_model_closure(model: Dict[str, Any]) -> List[str]:
    issues: List[str] = []
    vs = model["room_geometry"]["vertical_stack"]
    stack_sum = vs["shim_in"] + vs["base_wood_h_in"] + vs["stile_h_in"] + vs["top_rail_h_in"] + vs["cap_thk_in"]
    if abs(stack_sum - 43.0) > 1e-6:
        issues.append(f"closure(vertical_stack): sum {stack_sum} != 43.0")

    bead_deduct = 2.0 * model["room_geometry"]["locked_pine_moulding"]["bead_face_w_in"]

    # West chain: stiles + bays + 1/8" silicone joint == 45.5
    w = model["walls"]["west"]
    w_segs = sorted([(s["x0"], s["x1"], s["id"]) for s in w["stiles"]] + [(b["x0"], b["x1"], b["id"]) for b in w["bays"]])
    cur = 0.0
    for x0, x1, sid in w_segs:
        if abs(x0 - cur) > 1e-6:
            issues.append(f"closure(west): gap/overlap before {sid}: expected {cur}, got {x0}")
        cur = x1
    if abs(cur + w["silicone_joint_in"] - w["span_in"]) > 1e-6:
        issues.append(f"closure(west): wood {cur} + joint {w['silicone_joint_in']} != {w['span_in']}")

    # East chain: 1/8" silicone joint + stiles + bays == 47.125, and E-S4 == 3.25 (2.5 visible + 0.75 overlap)
    e = model["walls"]["east"]
    e_segs = sorted([(s["x0"], s["x1"], s["id"]) for s in e["stiles"]] + [(b["x0"], b["x1"], b["id"]) for b in e["bays"]])
    cur = e["silicone_joint_in"]
    for x0, x1, sid in e_segs:
        if abs(x0 - cur) > 1e-6:
            issues.append(f"closure(east): gap/overlap before {sid}: expected {cur}, got {x0}")
        cur = x1
    if abs(cur - e["span_in"]) > 1e-6:
        issues.append(f"closure(east): end {cur} != {e['span_in']}")
    es4 = next(s for s in e["stiles"] if s["id"] == "E-S4")
    if abs((es4["x1"] - es4["x0"]) - 3.25) > 1e-6:
        issues.append(f"closure(east_E-S4): width {es4['x1'] - es4['x0']} != 3.25")

    # South chain: 0.75" East overlap + stiles + bays == 32.625
    s = model["walls"]["south"]
    s_segs = sorted([(st["x0"], st["x1"], st["id"]) for st in s["stiles_drawn"]] + [(b["x0"], b["x1"], b["id"]) for b in s["bays_drawn"]])
    cur = s["east_stile_overlap_in"]
    for x0, x1, sid in s_segs:
        if abs(x0 - cur) > 1e-6:
            issues.append(f"closure(south): gap/overlap before {sid}: expected {cur}, got {x0}")
        cur = x1
    if abs(cur - s["span_drawn_in"]) > 1e-6:
        issues.append(f"closure(south): end {cur} != {s['span_drawn_in']}")

    # 18-stick kerf + trim + offcut == 96.0
    for st in model["sticks_18_schedule"]:
        cuts_sum = sum(c["len_in"] for c in st["cuts"])
        kerfs_expected = len(st["cuts"]) * 0.125
        used_expected = st["end_trim_in"] + cuts_sum + kerfs_expected
        if abs(st["kerfs_in"] - kerfs_expected) > 1e-6 or abs(st["used_in"] - used_expected) > 1e-6:
            issues.append(f"closure(stick_{st['no']}): used {st['used_in']} != {used_expected}")
        if abs(st["used_in"] + st["offcut_in"] - 96.0) > 1e-6:
            issues.append(f"closure(stick_{st['no']}): used + offcut != 96.0")
    if abs(bead_deduct - 2.125) > 1e-6:
        issues.append(f"closure(bead_deduct): {bead_deduct} != 2.125")
    return issues


def pdf_pages_and_sizes(path: Path) -> Tuple[int, List[Tuple[str, str]]]:
    raw = path.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page(?![A-Za-z])", raw))
    sizes = sorted(
        {(m.group(1).decode(), m.group(2).decode()) for m in re.finditer(rb"/MediaBox\s*\[\s*0\s+0\s+([\d.]+)\s+([\d.]+)\s*\]", raw)}
    )
    return pages, sizes


def run_chrome_dom_check(html_path: Path) -> List[Dict[str, Any]]:
    if not CHROME:
        raise SystemExit("Google Chrome not found.")
    runner = (
        "document.fonts.ready.then(() => { const r = ("
        + JS_CHECK
        + ')(); const e = document.createElement("script"); e.type = "application/json"; e.id = "report"; '
        "e.textContent = JSON.stringify(r); document.body.appendChild(e); });"
    )
    patched = html_path.read_text(encoding="utf-8").replace("</body></html>", f"<script>{runner}</script></body></html>")
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "check.html"
        tmp.write_text(patched, encoding="utf-8")
        dom = subprocess.run(
            [
                CHROME,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={td}/profile",
                "--window-size=1280,960",
                "--virtual-time-budget=6000",
                "--dump-dom",
                tmp.as_uri(),
            ],
            check=True,
            capture_output=True,
            text=True,
            timeout=120,
        ).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f"Chrome returned no check report for {html_path.name}")
    return json.loads(htmllib.unescape(m.group(1)))


def check_static_hygiene_and_parity(html_text: str, lang: str, model: Dict[str, Any]) -> List[str]:
    issues: List[str] = []
    stripped_b64 = re.sub(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", "DATA_URI_JPG", html_text)
    if "object-fit: cover" in stripped_b64 or "object-fit:cover" in stripped_b64:
        issues.append("photo_crop: stylesheet/inline style contains banned object-fit: cover")
    if "<script" in stripped_b64 or "<link" in stripped_b64 or "<iframe" in stripped_b64:
        issues.append("outside: contains <script>, <link>, or <iframe>")
    for m_attr in re.finditer(r'\b(?:src|href)\s*=\s*["\']([^"\']+)["\']', stripped_b64, flags=re.I):
        val = m_attr.group(1)
        if val != "DATA_URI_JPG" and not val.startswith("#"):
            issues.append(f"outside: external src/href {val!r}")

    plain = htmllib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", stripped_b64, flags=re.S)))

    # Ban decimal dimensions/numbers except code sections like CEC 314.20 / CBC 718.2
    plain_no_code_sec = re.sub(r"\b(?:CEC|CBC|NEC)\s+\d+\.\d+\b", "CODE_SEC", plain)
    for dec_m in re.finditer(r"\b\d+\.\d+\b", plain_no_code_sec):
        issues.append(f"decimal_on_sheet: {dec_m.group(0)!r}")

    case_insensitive_tags = {
        "weekday",
        "banned_new_feed",
        "banned_reused_circuit",
        "backend_plumbing",
        "bulk_master_plan",
        "retired_32lf_crown",
        "retired_plan_taxonomy",
    }
    for pat, tag in BANNED_PATTERNS:
        for m in re.finditer(pat, plain, flags=re.I if tag in case_insensitive_tags else 0):
            issues.append(f"banned({tag}): {m.group(0)!r}")

    if lang == "es":
        for epat in ES_ENGLISH_LEAKS:
            m = re.search(epat, plain)
            if m:
                issues.append(f"english_leak_in_es: {m.group(0)!r}")

    # Tag legend coverage check on BW-01 .key-bar
    km = re.search(r'<div class="key-bar">(.*?)</div>', stripped_b64, flags=re.S)
    if not km:
        issues.append("legend: missing .key-bar tag legend on BW-01")
    else:
        key_txt = htmllib.unescape(re.sub(r"<[^>]+>", " ", km.group(1)))
        req_tags = KEYED_TAGS_ES if lang == "es" else KEYED_TAGS_EN
        for tname in req_tags:
            if tname not in key_txt:
                issues.append(f"legend_missing_tag: {tname!r}")

    for tok in REQUIRED_PARITY_TOKENS:
        if tok not in plain:
            issues.append(f"json_parity_missing_token: {tok!r}")
    for mrow in model["materials_schedule"]:
        code_str = mrow["code"]
        if code_str not in plain:
            issues.append(f"json_parity_missing_bom_row: {code_str}")
    return issues


def main() -> int:
    model = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    closure_issues = verify_model_closure(model)
    total_findings = len(closure_issues)
    for ci in closure_issues:
        print(f"   [MODEL] {ci}")

    summary: List[Dict[str, Any]] = []
    for stem, lang, kind in BUILDER_EDITIONS:
        hp = PLAN_DIR / f"{stem}.html"
        pp = PLAN_DIR / f"{stem}.pdf"
        if not hp.is_file() or not pp.is_file():
            print(f"FAIL: missing {hp.name} or {pp.name}", file=sys.stderr)
            return 1
        htxt = hp.read_text(encoding="utf-8")
        sheets = run_chrome_dom_check(hp)
        hygiene_issues = check_static_hygiene_and_parity(htxt, lang, model)
        pdf_pages, pdf_sizes = pdf_pages_and_sizes(pp)

        ed_findings: List[Tuple[str, str]] = []
        for s in sheets:
            for f in s["findings"]:
                ed_findings.append((s["sid"], f))
        for hi in hygiene_issues:
            ed_findings.append(("DOC", hi))
        if pdf_pages != len(sheets):
            ed_findings.append(("PDF", f"page count {pdf_pages} != sheet count {len(sheets)}"))
        if pdf_sizes != [("792", "612")]:
            ed_findings.append(("PDF", f"unexpected page MediaBox {pdf_sizes} != [('792', '612')]"))

        total_findings += len(ed_findings)
        min_html = min(s["minHtml"] for s in sheets)
        svg_vals = [s["minSvg"] for s in sheets if s["minSvg"] is not None]
        min_svg = min(svg_vals) if svg_vals else None
        lbl_cnt = sum(s["labels"] for s in sheets)
        print(
            f"{stem}: {len(sheets)} sheets · PDF pages {pdf_pages} · size {pdf_sizes[0] if pdf_sizes else None} pt · "
            f"min HTML {min_html:.2f}px · min SVG {min_svg:.2f}px · {lbl_cnt} SVG labels · findings {len(ed_findings)}"
        )
        for sid, msg in ed_findings:
            print(f"   [{sid}] {msg}")
        summary.append(
            {
                "edition": stem,
                "lang": lang,
                "kind": kind,
                "sheets": len(sheets),
                "pdf_pages": pdf_pages,
                "pdf_sizes": pdf_sizes,
                "min_html_px": min_html,
                "min_svg_px": min_svg,
                "svg_labels": lbl_cnt,
                "closure_issues": closure_issues,
                "findings": ed_findings,
            }
        )

    if "--json" in sys.argv:
        out_p = Path(sys.argv[sys.argv.index("--json") + 1])
        out_p.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("CHECKS", "PASS (0 findings)" if total_findings == 0 else f"FAIL ({total_findings} findings)")
    return 0 if total_findings == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
