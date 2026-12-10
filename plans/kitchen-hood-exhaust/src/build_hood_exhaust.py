#!/usr/bin/env python3
"""Deterministic R10 HTML + SVG Builder Plan & Dedicated Guided Plan entrypoint
for Unit 4 Kitchen Hood Exhaust & Flat-Roof Penetration (`plans/kitchen-hood-exhaust/`).

Reads `src/hood-exhaust-data.json` and emits:
  - `../builder-en.html` (6 Letter sheets: HE-01..HE-06 covering BOTH Roof Options A & B, Ceiling-Box Options A & B, and Makeup-Air Paths A & B)
  - `../guided-en.html`  (10 Letter sheets via `guided_crew_edition.py`: Part 0..Part 8 with dedicated Part 4A & Part 4B sheets)
"""
from __future__ import annotations

import html
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
PLAN_DIR = HERE.parent
DATA_PATH = HERE / "hood-exhaust-data.json"

_SKIP_SPLIT_RE = re.compile(r"(<style[\s\S]*?</style>|<svg[\s\S]*?</svg>|<[^>]+>)")
_FRAC_DIM_RE = re.compile(r"(~?\d+-\d+/\d+(?:&quot;|\")?|~?\d+/\d+(?:&quot;|\")|\b\d+-ft\b)")


def nowrap_fractions(doc_html: str) -> str:
    """Wrap compound fractional inch/foot dimensions in <span class="nb"> outside <svg>/<style>/tags."""
    parts = _SKIP_SPLIT_RE.split(doc_html)
    for i in range(0, len(parts), 2):
        if parts[i]:
            parts[i] = _FRAC_DIM_RE.sub(r'<span class="nb">\1</span>', parts[i])
    return "".join(parts)


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


SHARED_CSS = """
@page {
  size: letter portrait;
  margin: 0.34in;
}
* { box-sizing: border-box; }
.nb { white-space: nowrap; }
html, body {
  margin: 0;
  padding: 0;
  background: #e9ecea;
  color: #152220;
  font-family: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  font-size: 8.9pt;
  line-height: 1.28;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
@media print {
  html, body { background: #ffffff; }
  .no-print { display: none !important; }
  section.sheet {
    margin: 0 !important;
    box-shadow: none !important;
    border: 1.2pt solid #1c3d38 !important;
    height: 10.26in !important;
    max-height: 10.26in !important;
    overflow: hidden !important;
    break-after: page;
    page-break-after: always;
  }
  section.sheet:last-of-type {
    break-after: auto;
    page-break-after: auto;
  }
}
.screen-bar {
  max-width: 8.5in;
  margin: 12px auto 0;
  padding: 8px 14px;
  background: #143b35;
  color: #f6f9f8;
  border-radius: 6px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 9.2pt;
}
.screen-bar a {
  color: #bfe8df;
  text-decoration: underline;
  margin-left: 12px;
}
section.sheet {
  width: 7.82in;
  height: 10.26in;
  max-height: 10.26in;
  margin: 14px auto;
  padding: 0.13in 0.18in;
  background: #ffffff;
  border: 1.2pt solid #1c3d38;
  box-shadow: 0 3px 12px rgba(0,0,0,0.10);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}
.tblock {
  border-bottom: 1.5pt solid #143b35;
  padding-bottom: 4px;
  margin-bottom: 5px;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
}
.tblock-kicker {
  font-size: 8.2pt;
  color: #3f5854;
  font-weight: 600;
  letter-spacing: 0.01em;
}
.tblock-title {
  font-size: 11.4pt;
  font-weight: 800;
  color: #102e29;
  margin: 1px 0 0;
  line-height: 1.15;
}
.tblock-sub {
  font-size: 8.2pt;
  color: #354c48;
  margin-top: 2px;
}
.tblock-meta {
  text-align: right;
  min-width: 1.92in;
  flex-shrink: 0;
}
.sheet-pill {
  display: inline-block;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.5pt;
  padding: 2px 8px;
  border-radius: 4px;
}
.meta-rev {
  font-size: 8.1pt;
  color: #3f5854;
  margin-top: 2px;
}
.status-pill {
  display: inline-block;
  margin-top: 2px;
  background: #fdf2dc;
  color: #7c4708;
  border: 1px solid #d9a45b;
  font-weight: 700;
  font-size: 8.1pt;
  padding: 1px 6px;
  border-radius: 3px;
}
.hold-strip {
  background: #fff7e8;
  border: 1pt solid #d59b43;
  border-left: 4pt solid #b86b11;
  border-radius: 4px;
  padding: 3.5px 7px;
  margin-bottom: 4px;
  font-size: 8.05pt;
  color: #3b280c;
}
.hold-strip strong { color: #7a4206; }
.terms-bar {
  background: #f1f6f5;
  border: 0.8pt solid #c4d5d1;
  border-radius: 4px;
  padding: 3px 6px;
  margin-top: 4px;
  font-size: 8.1pt;
  color: #26423d;
  line-height: 1.25;
}
.grid-2 {
  display: grid;
  grid-template-columns: 1.12fr 1.08fr;
  gap: 8px;
  align-items: start;
}
.grid-equal {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  align-items: start;
}
.card {
  border: 1pt solid #c8d5d2;
  border-radius: 5px;
  padding: 4px 7px;
  background: #fbfdfc;
  margin-bottom: 4px;
}
.card h3 {
  margin: 0 0 2px;
  font-size: 8.9pt;
  font-weight: 800;
  color: #143b35;
}
.card p {
  margin: 0 0 3px;
  font-size: 8.05pt;
}
.card p:last-child { margin-bottom: 0; }
.svg-frame {
  border: 1pt solid #b8c9c5;
  border-radius: 5px;
  background: #ffffff;
  padding: 3px 4px;
}
.svg-frame svg {
  display: block;
}
.svg-cap {
  font-size: 8.1pt;
  color: #3f5854;
  margin-top: 2px;
  display: flex;
  justify-content: space-between;
  gap: 8px;
}
table.sched {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.05pt;
  table-layout: fixed;
  word-wrap: break-word;
}
table.sched th {
  background: #143b35;
  color: #ffffff;
  text-align: left;
  padding: 2.5px 5px;
  font-weight: 700;
  font-size: 8.1pt;
}
table.sched td {
  border-bottom: 0.75pt solid #d3dfdc;
  padding: 2px 5px;
  vertical-align: top;
  font-size: 8.05pt;
}
#he-03 table.sched td,
#he-04 table.sched td,
#he-05 table.sched td {
  padding: 1.2px 4px;
  line-height: 1.13;
}
#he-04 .card {
  padding: 3px 6px;
}
#he-03 .spec-sub,
#he-04 .spec-sub {
  line-height: 1.12;
}
#he-03 ul.step-list li,
#he-04 ul.step-list li,
#he-05 ul.step-list li,
#he-06 ol.step-list li,
#he-06 ul.step-list li {
  margin-bottom: 1.5px;
  line-height: 1.18;
}
table.sched tr:nth-child(even) td {
  background: #f5f9f8;
}
.spec-sub {
  color: #425a56;
  font-size: 8.0pt;
}
.qty-badge {
  display: inline-block;
  background: #e3f3ef;
  color: #0d4a40;
  border: 0.8pt solid #7ab5aa;
  font-weight: 800;
  font-size: 8.05pt;
  padding: 1px 5px;
  border-radius: 3px;
  white-space: normal;
  line-height: 1.19;
}
.step-list {
  margin: 0;
  padding-left: 16px;
  font-size: 8.05pt;
}
.step-list li {
  margin-bottom: 1.8px;
}
.foot {
  border-top: 0.8pt solid #c8d5d2;
  padding-top: 3px;
  margin-top: 2px;
  font-size: 8.0pt;
  color: #435a56;
  display: flex;
  justify-content: space-between;
  gap: 10px;
}
.facing-cue {
  background: #e8f3f0;
  border-left: 4pt solid #0f6659;
  padding: 3.5px 7px;
  border-radius: 4px;
  font-size: 8.15pt;
  margin-bottom: 4px;
  color: #123832;
}
.equip-strip {
  background: #f3f7f6;
  border: 0.9pt solid #bfd0cd;
  border-radius: 4px;
  padding: 3.5px 7px;
  margin-bottom: 4px;
  font-size: 8.05pt;
  color: #163832;
}
.g-action {
  border: 1pt solid #bdd0cc;
  border-radius: 6px;
  padding: 4.5px 7px;
  margin-bottom: 4px;
  background: #ffffff;
  font-size: 8.15pt;
}
.g-action-head {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 2px;
}
.g-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 17px;
  height: 17px;
  border-radius: 50%;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.2pt;
  flex-shrink: 0;
}
.g-title {
  font-size: 8.8pt;
  font-weight: 800;
  color: #102e29;
}
.g-meta {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  font-size: 8.0pt;
  margin-top: 3px;
}
.g-tip {
  background: #f2f8f6;
  border-radius: 4px;
  padding: 2.5px 6px;
}
.g-watch {
  background: #fff6e9;
  border-radius: 4px;
  padding: 2.5px 6px;
  color: #5a3609;
}
a { color: #0d5c50; }
"""


def svg_locator_strip(active_part: int, height: int = 180, x0: int = 514) -> str:
    """Compact vertical 'ZONE' elevation locator on the right side of Guided Parts 1..5 SVGs."""
    zones = [
        ("Cap/Cone", 28, 22, active_part == 4),
        ("Roof Deck", 52, 22, active_part in (2, 4)),
        ("66\" Attic", 76, 26, active_part == 3),
        ("Ceiling", 104, 22, active_part in (3, 5)),
        ("Kitchen", 128, 26, active_part in (1, 3)),
    ]
    cx = x0 + 38
    out = [
        f'<rect x="{x0}" y="8" width="76" height="{height - 16}" fill="#f3f8f7" stroke="#9ab3ae" stroke-width="1.1" rx="4"/>',
        f'<text x="{cx}" y="22" text-anchor="middle" font-size="10.5" font-weight="800" fill="#143b35">ZONE</text>',
    ]
    for label, zy, zh, is_act in zones:
        fill = "#ffe5b4" if is_act else "#ffffff"
        stroke = "#b86b11" if is_act else "#bfd0cd"
        sw = "2.0" if is_act else "1.0"
        fw = "800" if is_act else "600"
        tc = "#7a4206" if is_act else "#425a56"
        out.append(
            f'<rect x="{x0 + 5}" y="{zy}" width="66" height="{zh}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="3"/>'
        )
        out.append(
            f'<text x="{cx}" y="{round(zy + zh/2 + 3.8, 1)}" text-anchor="middle" font-size="10.5" font-weight="{fw}" fill="{tc}">{label}</text>'
        )
    return "\n  ".join(out)


def svg_full_vertical_section(plain_guided: bool = False) -> str:
    """Equal-scale (scaleX === scaleY = 1.92 units/in -> 1:48 [1/4" = 1'-0"] on Letter)
    vertical section from floor (0") through 121-1/2" ceiling, 66" attic, 8"-12" tall flat-roof
    flashing cone, storm collar, and raised 6" gooseneck damper cap (227" top).
    """
    k = 1.92
    x0 = 40.0
    y0 = 458.0

    def X(in_s: float) -> float:
        return round(x0 + in_s * k, 1)

    def Y(in_aff: float) -> float:
        return round(y0 - in_aff * k, 1)

    wall_w = round(66.25 * k, 1)
    cl_x = X(33.0)
    duct_l = X(30.0)
    duct_w = round(6.0 * k, 1)

    y_floor = Y(0)
    y_ctop = Y(36)
    y_hbot = Y(67)
    y_hcol = Y(77.75)
    y_hbox_lo = Y(82.25)
    y_hbox_hi = Y(85.25)
    y_cov_top = Y(112)
    y_ceil = Y(121.5)
    y_attic_fl = Y(130.5)
    y_attic_top = Y(196.5)
    y_roof_top = Y(206.5)
    y_cone_top = Y(216.5)
    y_cap_throat = Y(220.5)
    y_cap_top = Y(227.0)

    aff_lbl = "above floor" if plain_guided else "AFF"

    return f"""<svg viewBox="0 0 335 496" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale vertical section of straight-up 6 inch hood exhaust, stainless chimney cover, 66 inch attic, and tall flat-roof flashing">
  <defs>
    <pattern id="soilHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#9fb0ac" stroke-width="1.2"/>
    </pattern>
  </defs>

  <text x="8" y="14" font-size="11.2" font-weight="700" fill="#143b35">Facing West: South 0&quot; Left | North 66-1/4&quot; Right</text>

  <rect x="20" y="{y_roof_top}" width="164" height="{round(y_attic_top - y_roof_top, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="16" y1="{y_roof_top}" x2="188" y2="{y_roof_top}" stroke="#143b35" stroke-width="2.4"/>

  <rect x="24" y="{y_attic_top}" width="156" height="{round(y_attic_fl - y_attic_top, 1)}" fill="#f6faf9" stroke="#9ab3ae" stroke-width="1"/>
  <text x="32" y="{round((y_attic_top + y_attic_fl)/2 - 4, 1)}" font-size="11.2" font-weight="700" fill="#143b35">66&quot; Attic</text>
  <text x="32" y="{round((y_attic_top + y_attic_fl)/2 + 10, 1)}" font-size="11.0" fill="#3f5854">5 ft 6 in</text>

  <rect x="20" y="{y_attic_fl}" width="164" height="{round(y_ceil - y_attic_fl, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="20" y1="{y_ceil}" x2="184" y2="{y_ceil}" stroke="#143b35" stroke-width="2.1"/>

  <rect x="{x0}" y="{y_ceil}" width="{wall_w}" height="{round(y_floor - y_ceil, 1)}" fill="#ffffff" stroke="#143b35" stroke-width="1.7"/>

  <rect x="{X(0)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(9)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>
  <rect x="{X(18)}" y="{y_ctop}" width="{round(30*k, 1)}" height="{round(36*k, 1)}" fill="#dce4e8" stroke="#1c2a33" stroke-width="1.5"/>
  <text x="{cl_x}" y="{Y(22)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#132026">30&quot;</text>
  <text x="{cl_x}" y="{Y(10)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#132026">Range</text>
  <rect x="{X(48)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(57)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>

  <line x1="16" y1="{y_floor}" x2="188" y2="{y_floor}" stroke="#102e29" stroke-width="2.4"/>

  <rect x="{X(28.69)}" y="{y_cov_top}" width="{round(8.625*k, 1)}" height="{round(y_hcol - y_cov_top, 1)}" fill="#d8e1e8" stroke="#2d3b42" stroke-width="1.6"/>
  <rect x="{X(27.8)}" y="{y_ceil}" width="{round(10.4*k, 1)}" height="{round(Y(111) - y_ceil, 1)}" fill="#fef6e2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="{duct_l}" y="{y_cap_throat}" width="{duct_w}" height="{round(y_hcol - y_cap_throat, 1)}" fill="#cbe7e1" fill-opacity="0.72" stroke="#0b6154" stroke-width="1.8" stroke-dasharray="4 2"/>

  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_fl - 7, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_fl - 7, 1)}" stroke="#0b6154" stroke-width="2.1"/>
  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_top + 9, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_top + 9, 1)}" stroke="#0b6154" stroke-width="2.1"/>

  <line x1="{round(cl_x - 22, 1)}" y1="{y_roof_top}" x2="{round(cl_x + 22, 1)}" y2="{y_roof_top}" stroke="#9e6416" stroke-width="3.0"/>
  <polygon points="{round(cl_x - 14, 1)},{y_roof_top} {round(cl_x + 14, 1)},{y_roof_top} {round(cl_x + 7, 1)},{y_cone_top} {round(cl_x - 7, 1)},{y_cone_top}" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <line x1="{round(cl_x - 9, 1)}" y1="{round(y_cone_top - 1.5, 1)}" x2="{round(cl_x + 9, 1)}" y2="{round(y_cone_top - 1.5, 1)}" stroke="#7a4206" stroke-width="2.2"/>
  <path d="M {round(cl_x - 6, 1)} {y_cap_throat} L {round(cl_x - 6, 1)} {y_cap_top} L {round(cl_x + 15, 1)} {y_cap_top} L {round(cl_x + 17, 1)} {round(y_cap_throat + 5, 1)} L {round(cl_x + 6, 1)} {round(y_cap_throat + 5, 1)}" fill="#d5e5e2" stroke="#102e29" stroke-width="1.7"/>

  <polygon points="{X(18.06)},{y_hbot} {X(47.94)},{y_hbot} {X(37.31)},{y_hcol} {X(28.69)},{y_hcol}" fill="#cfd8de" stroke="#132026" stroke-width="1.7"/>
  <rect x="{X(34.25)}" y="{y_hbox_hi}" width="{round(2.0*k, 1)}" height="{round(3.0*k, 1)}" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <line x1="{cl_x}" y1="{round(y_cap_top - 2, 1)}" x2="{cl_x}" y2="{Y(36)}" stroke="#0b6154" stroke-width="1" stroke-dasharray="5 3"/>

  <line x1="{round(cl_x + 17, 1)}" y1="{round(y_cap_top + 4, 1)}" x2="190" y2="35" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="34" font-size="11.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="194" y="47" font-size="11.0" fill="#7a4206">12&quot;-18&quot; cap opening</text>
  <text x="194" y="60" font-size="11.0" fill="#9e6416">8&quot;-12&quot; tall cone</text>

  <line x1="{round(duct_l + duct_w, 1)}" y1="{round((y_attic_top + y_attic_fl)/2, 1)}" x2="190" y2="118" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="116" font-size="11.2" font-weight="700" fill="#0b6154">Straight 6&quot; pipe</text>
  <text x="194" y="129" font-size="11.0" fill="#3f5854">no elbows (3 x 5-ft)</text>

  <line x1="184" y1="{y_ceil}" x2="190" y2="194" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="194" font-size="11.1" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot;</text>

  <line x1="{X(38.2)}" y1="{round((y_ceil + Y(111))/2, 1)}" x2="190" y2="224" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="224" font-size="11.1" font-weight="700" fill="#9e6416">3-sided wood box</text>

  <line x1="{X(37.3)}" y1="{Y(98)}" x2="190" y2="254" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="254" font-size="11.1" font-weight="700" fill="#2d3b42">8-5/8&quot; steel cover</text>

  <line x1="{X(36.3)}" y1="{round((y_hbox_hi + y_hbox_lo)/2, 1)}" x2="190" y2="286" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="285" font-size="11.1" font-weight="700" fill="#166944">Box plate bottom</text>
  <text x="194" y="298" font-size="11.0" fill="#3f5854">~82-1/4&quot; to 85-1/4&quot;</text>

  <line x1="{X(47.94)}" y1="{y_hbot}" x2="190" y2="{y_hbot}" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="{round(y_hbot - 1, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Hood 67&quot; {aff_lbl}</text>
  <text x="194" y="{round(y_hbot + 12, 1)}" font-size="11.0" fill="#3f5854">Collar at 77-3/4&quot;</text>

  <text x="194" y="{round(y_ctop + 4, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Cooktop 36&quot;</text>
  <text x="194" y="{round(y_floor - 2, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Floor 0&quot;</text>

  <text x="{X(0)}" y="474" font-size="11.0" font-weight="700" fill="#143b35">0&quot; S</text>
  <text x="{cl_x}" y="487" text-anchor="middle" font-size="11.0" font-weight="700" fill="#0b6154">33&quot; center</text>
  <text x="{X(66.25)}" y="474" text-anchor="end" font-size="11.0" font-weight="700" fill="#143b35">66-1/4&quot; N</text>
  <line x1="196" y1="483" x2="{round(196 + 24*k, 1)}" y2="483" stroke="#102e29" stroke-width="2.2"/>
  <line x1="196" y1="478" x2="196" y2="488" stroke="#102e29" stroke-width="1.6"/>
  <line x1="{round(196 + 12*k, 1)}" y1="479" x2="{round(196 + 12*k, 1)}" y2="487" stroke="#102e29" stroke-width="1.3"/>
  <line x1="{round(196 + 24*k, 1)}" y1="478" x2="{round(196 + 24*k, 1)}" y2="488" stroke="#102e29" stroke-width="1.6"/>
  <text x="{round(196 + 24*k + 6, 1)}" y="487" font-size="11.0" font-weight="700" fill="#102e29">24&quot; scale</text>
</svg>"""


def svg_shroud_cutaway() -> str:
    """Equal-scale 1:6 (2" = 1'-0", 13.333 units/in) top-down cutaway inside 8-5/8" W x 7-1/2" D stainless cover."""
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale top-down cutaway inside 8-5/8 inch by 7-1/2 inch chimney cover">
  <text x="8" y="14" font-size="10.4" font-weight="700" fill="#143b35">Top-Down Inside 8-5/8&quot; x 7-1/2&quot; Cover</text>

  <rect x="10" y="22" width="272" height="22" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="10" y1="44" x2="282" y2="44" stroke="#102e29" stroke-width="2.2"/>
  <text x="14" y="37" font-size="10.0" font-weight="700" fill="#35524d">S</text>
  <text x="72" y="37" text-anchor="middle" font-size="10.0" fill="#2c4540">Wall + 1&quot; backer/tile</text>
  <text x="278" y="37" text-anchor="end" font-size="10.0" font-weight="700" fill="#35524d">N</text>

  <rect x="58.5" y="44" width="115" height="100" fill="#e9eff2" stroke="#102e29" stroke-width="2"/>
  <line x1="116" y1="20" x2="116" y2="152" stroke="#0b6154" stroke-width="1" stroke-dasharray="4 3"/>

  <circle cx="116" cy="94" r="40" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.1"/>
  <text x="116" y="92" text-anchor="middle" font-size="10.5" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="116" y="105" text-anchor="middle" font-size="10.0" fill="#1c3d38">3/4&quot; off tile</text>

  <rect x="132.7" y="22" width="26.6" height="22" fill="#d8f2e5" stroke="#166944" stroke-width="1.8"/>
  <rect x="127.7" y="41" width="36.6" height="5" fill="#166944"/>

  <line x1="164" y1="43" x2="175" y2="54" stroke="#166944" stroke-width="1"/>
  <text x="177" y="56" font-size="10.1" font-weight="700" fill="#166944">HD-1 (2-3/4&quot; plate)</text>
  <text x="177" y="69" font-size="10.0" fill="#354c48">35-1/4&quot; planned</text>
  <text x="177" y="82" font-size="10.0" fill="#7a4206">7/8&quot; to 1-3/4&quot; gap</text>
  <text x="177" y="95" font-size="10.0" font-weight="700" fill="#7a4206">90-degree whip</text>
  <text x="177" y="108" font-size="10.0" font-weight="700" fill="#7a4206">BEFORE 6&quot; pipe</text>

  <text x="116" y="165" text-anchor="middle" font-size="10.2" font-weight="700" fill="#102e29">8-5/8&quot; W x 7-1/2&quot; D cover</text>
  <line x1="16" y1="188" x2="96" y2="188" stroke="#102e29" stroke-width="2.2"/>
  <line x1="16" y1="183" x2="16" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <line x1="96" y1="183" x2="96" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <text x="103" y="192" font-size="10.2" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_flat_roof_flashing_detail(wide: bool = False) -> str:
    """Section detail of tall-cone flat-roof flashing (8"-12"), cone + 4" pipe trim, storm collar, and gooseneck cap."""
    if wide:
        loc = svg_locator_strip(4, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, cone plus 4 inch pipe trim, storm collar, and raised 6 inch gooseneck damper cap">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.9" font-weight="700" fill="#143b35">Tall Roof Cone (8&quot; to 12&quot;), Pipe Trim &amp; Gooseneck Cap (Diagram — not to scale)</text>

  <rect x="128" y="46" width="38" height="122" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="72" y1="116" x2="222" y2="116" stroke="#9e6416" stroke-width="3.4"/>
  <polygon points="98,116 196,116 170,76 124,76" fill="#fcecd2" stroke="#9e6416" stroke-width="1.7"/>
  <polygon points="118,75 176,75 169,68 125,68" fill="#f5d19b" stroke="#7a4206" stroke-width="1.6"/>

  <path d="M 124 64 L 124 28 L 210 28 L 220 56 L 170 56" fill="#d5e5e2" stroke="#102e29" stroke-width="1.9"/>
  <line x1="174" y1="34" x2="189" y2="52" stroke="#b86b11" stroke-width="2.2"/>

  <line x1="230" y1="56" x2="230" y2="116" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="225" y1="56" x2="235" y2="56" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="225" y1="116" x2="235" y2="116" stroke="#7a4206" stroke-width="1.5"/>
  <text x="238" y="90" font-size="10.6" font-weight="700" fill="#7a4206">12&quot;-18&quot;</text>

  <rect x="38" y="116" width="214" height="6" fill="#3a4c49"/>
  <rect x="38" y="122" width="214" height="8" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="58" y="130" width="22" height="38" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="212" y="130" width="22" height="38" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <line x1="80" y1="150" x2="212" y2="150" stroke="#0b6154" stroke-width="2.5"/>
  <circle cx="80" cy="150" r="3" fill="#102e29"/>
  <circle cx="212" cy="150" r="3" fill="#102e29"/>

  <text x="284" y="44" font-size="10.6" font-weight="700" fill="#102e29">Raised 6&quot; gooseneck damper cap</text>
  <text x="284" y="59" font-size="10.5" fill="#7a4206">12&quot; to 18&quot; clear + 1/4&quot; to 1/2&quot; mesh</text>
  <text x="284" y="83" font-size="10.6" font-weight="700" fill="#7a4206">6&quot; storm collar 1/4&quot; above cone</text>
  <text x="284" y="107" font-size="10.6" font-weight="700" fill="#9e6416">8&quot; to 12&quot; cone (4&quot; pipe above cone)</text>
  <text x="284" y="122" font-size="10.5" fill="#354c48">12&quot; to 16&quot; pipe top (14&quot; at 10&quot; cone)</text>
  <text x="284" y="147" font-size="10.6" font-weight="700" fill="#0b6154">Strap to rafter sides only</text>
  <text x="284" y="162" font-size="10.5" fill="#354c48">Never screw upward into deck</text>

  {loc}
</svg>"""

    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, storm collar, raised gooseneck damper cap, and rafter strap">
  <text x="8" y="14" font-size="10.4" font-weight="700" fill="#143b35">Tall Flat-Roof Cone &amp; Gooseneck Cap</text>

  <rect x="62" y="50" width="32" height="140" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>
  <line x1="22" y1="126" x2="134" y2="126" stroke="#9e6416" stroke-width="3.2"/>
  <polygon points="38,126 118,126 98,84 58,84" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <polygon points="53,82 103,82 97,75 59,75" fill="#f5d19b" stroke="#7a4206" stroke-width="1.4"/>
  <path d="M 58 72 L 58 30 L 128 30 L 136 60 L 96 60" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>
  <line x1="100" y1="36" x2="114" y2="56" stroke="#b86b11" stroke-width="2.1"/>

  <rect x="12" y="126" width="134" height="6" fill="#3a4c49"/>
  <rect x="12" y="132" width="134" height="8" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="20" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <rect x="120" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <line x1="38" y1="164" x2="120" y2="164" stroke="#0b6154" stroke-width="2.4"/>

  <line x1="135" y1="45" x2="149" y2="45" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="43" font-size="10.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="152" y="56" font-size="10.0" fill="#7a4206">12&quot;-18&quot; clear + damper</text>

  <line x1="104" y1="79" x2="149" y2="79" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="82" font-size="10.1" font-weight="700" fill="#7a4206">Storm collar + caulk</text>

  <line x1="112" y1="108" x2="149" y2="108" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="111" font-size="10.1" font-weight="700" fill="#9e6416">8&quot;-12&quot; tall roof cone</text>
  <text x="152" y="124" font-size="10.0" fill="#354c48">Trim 4&quot; above cone</text>

  <line x1="139" y1="164" x2="149" y2="158" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="159" font-size="10.1" font-weight="700" fill="#0b6154">Strap to rafter sides</text>
  <text x="152" y="172" font-size="10.0" fill="#354c48">no roof-deck screws</text>
</svg>"""


def svg_ceiling_box_cut_diagram() -> str:
    """TRUE 1:6 EQUAL-SCALE (k = 13.333 units/in -> 6" = 80.0 units = 1.00 in across 7.97 in Letter frame) top-down ceiling plan for Guided Part 5."""
    loc = svg_locator_strip(5, height=192, x0=550)
    return f"""<svg viewBox="0 0 638 192" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="True 1 to 6 equal-scale top-down ceiling plan of 3-sided 1x14 pine box and four 2x2 corner cleats clear of 6 inch pipe">
  <rect x="6" y="4" width="626" height="184" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="20" font-size="11.2" font-weight="700" fill="#143b35">Ceiling Top-Down: 3-Sided 1x14 Box &amp; Four 2x2 Corner Cleats (Equal scale 1:6)</text>

  <!-- Tiled range wall at top (y=24..40) with explicit West wall tile & S/N labels -->
  <rect x="20" y="24" width="212" height="16" fill="#e5eeec" stroke="#35524d" stroke-width="1.2"/>
  <line x1="20" y1="40" x2="232" y2="40" stroke="#102e29" stroke-width="2.2"/>
  <text x="26" y="36" font-size="11.0" font-weight="700" fill="#35524d">S</text>
  <text x="126.0" y="36" text-anchor="middle" font-size="11.0" font-weight="700" fill="#143b35">West wall tile</text>
  <text x="226" y="36" text-anchor="end" font-size="11.0" font-weight="700" fill="#35524d">N</text>

  <!-- Two 3/4" x 7-5/8" side returns (10.0 x 101.7 u) -->
  <rect x="56.8" y="40.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="185.2" y="40.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>

  <!-- Front 10-3/8" x 3/4" board (138.4 x 10.0 u) overlapping both side edges -->
  <rect x="56.8" y="141.7" width="138.4" height="10.0" fill="#f5d19b" stroke="#7a4206" stroke-width="1.7"/>

  <!-- FOUR 2x2 corner cleat blocks (1-1/2" x 1-3/4" = 20.0 x 23.3 u), all at least 9/16" clear of 6" pipe -->
  <rect x="66.8" y="40.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="165.2" y="40.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="66.8" y="118.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="165.2" y="118.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>

  <!-- Inner 8-5/8" x 7-1/2" stainless cover (115.0 x 100.0 u, dashed) -->
  <rect x="68.5" y="40.0" width="115.0" height="100.0" fill="none" stroke="#2d3b42" stroke-width="1.3" stroke-dasharray="4 2"/>

  <!-- True-scale 6" pipe (r=40.0 u -> diameter 80.0 u = x 86.0..166.0) + vertical projection ticks down to 80.0 u 6" scale bar -->
  <line x1="86.0" y1="90.0" x2="86.0" y2="165.0" stroke="#7c9893" stroke-width="0.9" stroke-dasharray="3 2"/>
  <line x1="166.0" y1="90.0" x2="166.0" y2="165.0" stroke="#7c9893" stroke-width="0.9" stroke-dasharray="3 2"/>
  <circle cx="126.0" cy="90.0" r="40.0" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>
  <text x="126.0" y="88" text-anchor="middle" font-size="11.2" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="126.0" y="102" text-anchor="middle" font-size="11.0" fill="#1c3d38">33&quot; center</text>

  <!-- True 6" scale bar (80.0 u aligned directly under 6" pipe x=86.0..166.0) -->
  <line x1="86.0" y1="165" x2="166.0" y2="165" stroke="#102e29" stroke-width="2.2"/>
  <line x1="86.0" y1="160" x2="86.0" y2="170" stroke="#102e29" stroke-width="1.6"/>
  <line x1="166.0" y1="160" x2="166.0" y2="170" stroke="#102e29" stroke-width="1.6"/>
  <text x="126.0" y="182" text-anchor="middle" font-size="11.0" font-weight="700" fill="#102e29">6&quot; scale (2&quot; to 1 ft)</text>

  <!-- Right-side plain-word cut list x=256..536 -->
  <text x="256" y="42" font-size="11.3" font-weight="700" fill="#102e29">True-Scale 1x14 Cut List (6-ft board):</text>
  <text x="256" y="61" font-size="11.1" fill="#7a4206">1. Front board: 10-3/8&quot; wide by (gap + 1&quot;)</text>
  <text x="256" y="79" font-size="11.1" fill="#9e6416">2. Two sides: 7-5/8&quot; deep by (gap + 1&quot;)</text>
  <text x="256" y="97" font-size="11.1" fill="#2d3b42">3. Inside clear: 8-7/8&quot; by 7-5/8&quot; (1/8&quot; play)</text>
  <text x="256" y="116" font-size="11.2" font-weight="700" fill="#166944">4. Four 2x2 corner blocks (1-3/4&quot; long):</text>
  <text x="256" y="133" font-size="11.1" fill="#354c48">At least 9/16&quot; clear; 3-1/2&quot; or 4&quot; screws up</text>
  <text x="256" y="150" font-size="11.1" fill="#5a3609">into 12&quot; south &amp; north 2x4 attic blocks</text>
  <text x="256" y="167" font-size="11.1" fill="#7a4206">5. Red fireblock caulk seals ceiling gap</text>

  {loc}
</svg>"""


def svg_guided_step(step_no: int) -> str:
    """Full-width 600-unit viewBox diagrams for Guided Plan Parts 1..4 with right-side ZONE locator strip."""
    if step_no == 1:
        loc = svg_locator_strip(1, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hang hood, drill upper bracket, connect Circuit 7 90-degree whip first, and check plumb line">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.8" font-weight="700" fill="#102e29">Hang Hood, Wire Whip First &amp; Plumb Ceiling Hole (Diagram — not to scale)</text>
  <line x1="28" y1="34" x2="256" y2="34" stroke="#102e29" stroke-width="2.3"/>
  <rect x="134" y="29" width="32" height="10" fill="#fff3d6" stroke="#b86b11" stroke-width="1.7"/>
  <rect x="132" y="45" width="36" height="5" fill="#94a3b8" stroke="#334155" stroke-width="1.1"/>

  <line x1="150" y1="39" x2="150" y2="112" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="150" cy="105" r="4.2" fill="#0b6154"/>

  <rect x="159" y="68" width="12" height="17" fill="#d8f2e5" stroke="#166944" stroke-width="1.6"/>
  <path d="M 165 85 L 165 112" stroke="#166944" stroke-width="2.1"/>

  <polygon points="88,132 212,132 176,112 124,112" fill="#cfd8de" stroke="#102e29" stroke-width="1.8"/>
  <text x="150" y="146" text-anchor="middle" font-size="10.6" font-weight="700" fill="#102e29">Zephyr 30&quot; Hood (67&quot;)</text>

  <line x1="36" y1="164" x2="150" y2="164" stroke="#143b35" stroke-width="1.7"/>
  <line x1="36" y1="159" x2="36" y2="169" stroke="#143b35" stroke-width="1.9"/>
  <line x1="150" y1="159" x2="150" y2="169" stroke="#143b35" stroke-width="1.9"/>
  <text x="93" y="159" text-anchor="middle" font-size="10.5" font-weight="800" fill="#143b35">33&quot; from south</text>

  <text x="266" y="45" font-size="10.7" font-weight="700" fill="#7a4206">1. Existing 6&quot; ceiling hole (121-1/2&quot;)</text>
  <text x="266" y="60" font-size="10.5" fill="#354c48">Hang bob DOWN to 33&quot; collar; shoot laser</text>
  <text x="266" y="75" font-size="10.5" fill="#354c48">or hang bob from attic roof deck to mark cut</text>

  <text x="266" y="99" font-size="10.6" font-weight="700" fill="#166944">2. Box plate: at least 12&quot; above hood bottom</text>
  <text x="266" y="114" font-size="10.5" fill="#7a4206">Land 90-degree whip BEFORE 6&quot; pipe</text>
  <text x="266" y="138" font-size="10.6" font-weight="700" fill="#2d3b42">3. Drill upper chimney bracket on tile now</text>
  <text x="266" y="153" font-size="10.5" fill="#354c48">Carbide/diamond bit (hammer off) before pipe</text>

  {loc}
</svg>"""
    if step_no == 2:
        loc = svg_locator_strip(2, height=176)
        return f"""<svg viewBox="0 0 600 176" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Verify flat-roof setbacks and surface type, then cut single 6-1/2 inch round opening between rafters">
  <rect x="6" y="4" width="588" height="168" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.9" font-weight="700" fill="#143b35">Single 6-1/2&quot; Roof Cut Between Rafters (Diagram — not to scale)</text>

  <rect x="30" y="58" width="224" height="8" fill="#3a4c49"/>
  <rect x="30" y="66" width="224" height="10" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="54" y="76" width="22" height="52" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="206" y="76" width="22" height="52" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <rect x="122" y="56" width="38" height="22" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8" stroke-dasharray="4 2"/>
  <line x1="141" y1="32" x2="141" y2="136" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="141" y="154" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0b6154">Attic plumb mark on deck</text>

  <text x="270" y="46" font-size="10.7" font-weight="700" fill="#102e29">1. Owner go + makeup-air + dry roof</text>
  <text x="270" y="65" font-size="10.5" fill="#354c48">2. At least 3 ft from lot lines &amp; windows</text>
  <text x="270" y="84" font-size="10.5" fill="#354c48">3. 10 ft from air intakes (or 3 ft above)</text>
  <text x="270" y="104" font-size="10.6" font-weight="700" fill="#9e6416">4. Match tall cone to roof surface first</text>
  <text x="270" y="124" font-size="10.6" font-weight="700" fill="#7a4206">5. Cut 6-1/2&quot; hole between rafters only</text>
  <text x="270" y="142" font-size="10.5" fill="#5a3609">(If rafter hits mark, stop &amp; ask owner)</text>

  {loc}
</svg>"""
    if step_no == 3:
        loc = svg_locator_strip(3, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Assemble three 5-foot 26-gauge 6 inch pipe sections one at a time with pre-cut top stick and side 2x4 attic blocks">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.9" font-weight="700" fill="#143b35">Build Pipe One Section at a Time + Side 2x4 Attic Blocks (Diagram — not to scale)</text>
  <line x1="30" y1="46" x2="246" y2="46" stroke="#102e29" stroke-width="2.3"/>
  <text x="34" y="38" font-size="10.5" font-weight="700" fill="#102e29">Flat roof deck</text>
  <line x1="30" y1="126" x2="246" y2="126" stroke="#102e29" stroke-width="2.0"/>
  <text x="34" y="84" font-size="10.6" font-weight="700" fill="#143b35">66&quot; clear attic</text>
  <text x="34" y="99" font-size="10.5" fill="#354c48">(5 ft 6 in)</text>

  <!-- Two flat 2x4 attic blocks placed clear alongside south & north edges of 6-1/2" hole -->
  <rect x="134" y="118" width="24" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>
  <rect x="198" y="118" width="24" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>

  <rect x="162" y="24" width="32" height="142" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="159" y1="68" x2="197" y2="68" stroke="#b86b11" stroke-width="2.4"/>
  <line x1="159" y1="114" x2="197" y2="114" stroke="#b86b11" stroke-width="2.4"/>
  <line x1="138" y1="56" x2="218" y2="56" stroke="#0b6154" stroke-width="2.4"/>
  <line x1="138" y1="106" x2="218" y2="106" stroke="#0b6154" stroke-width="2.4"/>

  <text x="262" y="42" font-size="10.6" font-weight="700" fill="#0b6154">3. Pre-cut top stick (~23-3/4&quot; to 27-3/4&quot;)</text>
  <text x="262" y="57" font-size="10.5" fill="#354c48">Joint to deck + 1-1/2&quot; lap + cone + 4&quot;</text>

  <text x="262" y="80" font-size="10.6" font-weight="700" fill="#7a4206">2. Join middle 5-ft stick in 66&quot; attic</text>
  <text x="262" y="95" font-size="10.5" fill="#5a3609">+ south &amp; north 2x4 blocks beside hole</text>

  <text x="262" y="118" font-size="10.5" fill="#354c48">Three 1/2&quot; screws + metal foil tape &amp; mastic</text>

  <text x="262" y="141" font-size="10.6" font-weight="700" fill="#0b6154">1. Push bottom 5-ft stick up from kitchen</text>
  <text x="262" y="156" font-size="10.5" fill="#354c48">Seat on 77-3/4&quot; collar; check damper flaps</text>

  {loc}
</svg>"""
    return svg_flat_roof_flashing_detail(wide=True)


def svg_ceiling_box_topdown_small() -> str:
    """Equal-scale 1:6 (k = 13.333 u/in) top-down ceiling box showing shared 4 cleats and Option A butt-lap vs Option B 45-deg miter."""
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale 1:6 top-down 3-sided ceiling box showing four 2x2 cleats and Option A butt-lap versus Option B 45-degree miter corners">
  <text x="8" y="14" font-size="10.3" font-weight="700" fill="#143b35">Ceiling Top-Down: 3-Sided Box (Opt A &amp; Opt B)</text>

  <rect x="10" y="22" width="176" height="18" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="10" y1="40" x2="186" y2="40" stroke="#102e29" stroke-width="2.2"/>
  <text x="14" y="34" font-size="10.0" font-weight="700" fill="#35524d">S</text>
  <text x="98" y="34" text-anchor="middle" font-size="10.0" fill="#2c4540">West wall tile</text>
  <text x="182" y="34" text-anchor="end" font-size="10.0" font-weight="700" fill="#35524d">N</text>

  <!-- 3-sided box at k=13.333 u/in: outer width 10.375"=138.3u (x=28.8..167.2), inner 8.875"=118.3u (x=38.8..157.2), side inside depth 7.625"=101.7u (y=40..141.7) -->
  <rect x="28.8" y="40.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="157.2" y="40.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="28.8" y="141.7" width="138.4" height="10.0" fill="#f5d19b" stroke="#7a4206" stroke-width="1.6"/>
  <!-- Dashed 45-deg miter lines at front corners illustrating Option B -->
  <line x1="28.8" y1="151.7" x2="38.8" y2="141.7" stroke="#7a4206" stroke-width="1.5" stroke-dasharray="2.5 1.5"/>
  <line x1="167.2" y1="151.7" x2="157.2" y2="141.7" stroke="#7a4206" stroke-width="1.5" stroke-dasharray="2.5 1.5"/>

  <!-- Four 2x2 cleats (1.5" x 1.75" = 20.0 x 23.3 u) -->
  <rect x="38.8" y="40.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.4"/>
  <rect x="137.2" y="40.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.4"/>
  <rect x="38.8" y="118.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.4"/>
  <rect x="137.2" y="118.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.4"/>

  <!-- 6" pipe centered at x=98, y=40+50=90 (r=40) -->
  <circle cx="98.0" cy="90.0" r="40.0" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.0"/>
  <text x="98.0" y="88" text-anchor="middle" font-size="10.4" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="98.0" y="101" text-anchor="middle" font-size="10.0" fill="#1c3d38">33&quot; center</text>

  <text x="174" y="54" font-size="10.1" font-weight="700" fill="#166944">Four 2x2 cleats</text>
  <text x="174" y="67" font-size="10.0" fill="#354c48">1-3/4&quot; out from tile</text>
  <text x="174" y="86" font-size="10.1" font-weight="700" fill="#7a4206">Opt A: Butt-lap</text>
  <text x="174" y="99" font-size="10.0" fill="#354c48">10-3/8&quot; + 7-5/8&quot;</text>
  <text x="174" y="118" font-size="10.1" font-weight="700" fill="#9e6416">Opt B: 45° miter</text>
  <text x="174" y="131" font-size="10.0" fill="#354c48">10-3/8&quot; + 8-3/8&quot;</text>
  <text x="174" y="150" font-size="10.0" font-weight="700" fill="#102e29">Inside: 8-7/8&quot;x7-5/8&quot;</text>

  <line x1="18" y1="188" x2="98" y2="188" stroke="#102e29" stroke-width="2.2"/>
  <line x1="18" y1="183" x2="18" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <line x1="98" y1="183" x2="98" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <text x="105" y="192" font-size="10.2" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_roof_curb_option_b_detail() -> str:
    """Schematic section of Roof Option B: 2x10/2x12 wood roof curb (>=8" above membrane), 45-deg cant strips, wrapped base flashing, and 14-1/2"x14-1/2" counterflashing cap adapter."""
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Roof Option B diagram not to scale: site-built 2x10 or 2x12 wood roof curb with 45-degree cant strips, wrapped base flashing, and curb-mount cap adapter">
  <text x="8" y="14" font-size="10.3" font-weight="700" fill="#143b35">Option B: Site-Built Wood Curb &amp; Cap</text>

  <rect x="62" y="50" width="32" height="140" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>
  <!-- 2x10 / 2x12 wood curb walls (x=36..48 and x=108..120, y=82..126) -->
  <rect x="38" y="82" width="12" height="44" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>
  <rect x="106" y="82" width="12" height="44" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>
  <!-- 45-degree cant strips at outer curb toes -->
  <polygon points="24,126 38,126 38,112" fill="#d97706"/>
  <polygon points="132,126 118,126 118,112" fill="#d97706"/>
  <!-- Continuous roof membrane wrapped up cant strips & over curb top -->
  <polyline points="14,125 24,125 38,111 38,80 50,80" fill="none" stroke="#9e6416" stroke-width="2.8"/>
  <polyline points="142,125 132,125 118,111 118,80 106,80" fill="none" stroke="#9e6416" stroke-width="2.8"/>
  <!-- 14-1/2" counterflashing curb hood adapter with 2" vertical turn-down skirt -->
  <polyline points="33,96 33,76 123,76 123,96" fill="none" stroke="#102e29" stroke-width="2.2"/>
  <polygon points="56,76 100,76 96,69 60,69" fill="#f5d19b" stroke="#7a4206" stroke-width="1.4"/>
  <!-- Raised 6" metal gooseneck damper cap -->
  <path d="M 58 68 L 58 28 L 128 28 L 136 58 L 96 58" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>
  <line x1="100" y1="34" x2="114" y2="54" stroke="#b86b11" stroke-width="2.1"/>

  <rect x="12" y="126" width="134" height="6" fill="#3a4c49"/>
  <rect x="12" y="132" width="134" height="8" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="20" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <rect x="120" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <line x1="38" y1="164" x2="120" y2="164" stroke="#0b6154" stroke-width="2.4"/>

  <text x="148" y="42" font-size="10.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="148" y="55" font-size="10.0" fill="#7a4206">12&quot;-18&quot; clear + damper</text>

  <text x="148" y="79" font-size="10.1" font-weight="700" fill="#102e29">14-1/2&quot; curb cap skirt</text>
  <text x="148" y="92" font-size="10.0" fill="#354c48">Screw side skirt only</text>

  <text x="148" y="114" font-size="10.1" font-weight="700" fill="#9e6416">2x10/2x12 curb (8&quot;+ tall)</text>
  <text x="148" y="127" font-size="10.0" fill="#354c48">45° cant + wrap top</text>

  <text x="148" y="159" font-size="10.1" font-weight="700" fill="#0b6154">Pipe: curb + 3&quot;</text>
  <text x="148" y="172" font-size="10.0" fill="#354c48">Strap to rafter sides</text>
</svg>"""


def header_html(d: dict, sheet_code: str, page_str: str, title: str, subtitle: str, kind_label: str) -> str:
    return f"""
  <div class="tblock">
    <div>
      <div class="tblock-kicker">{esc(d['address'])} &middot; {esc(kind_label)}</div>
      <div class="tblock-title">{esc(sheet_code)} &middot; {esc(title)}</div>
      <div class="tblock-sub">{esc(subtitle)}</div>
    </div>
    <div class="tblock-meta">
      <div><span class="sheet-pill">{esc(sheet_code)} ({esc(page_str)})</span></div>
      <div class="meta-rev">Rev {esc(d['revision'])} &middot; {esc(d['issue_date_human'])}</div>
      <div><span class="status-pill">{esc(d['status'])}</span></div>
    </div>
  </div>"""


def footer_html(d: dict, left_note: str, page_str: str) -> str:
    return f"""
  <div class="foot">
    <span>{esc(left_note)}</span>
    <span>{esc(d['room'])} &middot; Page {esc(page_str)}</span>
  </div>"""


def build_builder_html(d: dict) -> str:
    h = d["appliances"]["hood"]
    r = d["appliances"]["range"]

    mat_rows = "\n".join(
        f"""<tr>
          <td><strong>{esc(m['item'])}</strong><br><span class="spec-sub">{esc(m['spec'])}</span></td>
          <td>{esc(m['net_needed'])}</td>
          <td><span class="qty-badge">{esc(m['buy_qty'])}</span></td>
          <td>{esc(m['note'])}</td>
        </tr>"""
        for m in d["materials_to_buy"]
    )

    onsite_rows = "\n".join(
        f"""<tr>
          <td><strong>{esc(x['item'])}</strong></td>
          <td>{esc(x['state'])}</td>
          <td>{esc(x['check'])}</td>
        </tr>"""
        for x in d["already_on_site"]
    )

    tool_items = "\n".join(
        f"<li><strong>{esc(t['tool'])}:</strong> {esc(t['purpose'])}</li>"
        for t in d["equipment_and_tools"]
    )

    open_items_html = "\n".join(
        f"<li><strong>{esc(o['title'])}:</strong> {esc(o['detail'])}</li>"
        for o in d["open_items"]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Kitchen Hood Exhaust &amp; Flat-Roof Exit — Builder Plan ({esc(d['revision'])})</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="screen-bar no-print">
    <div><strong>Unit 4 Kitchen — Isolated Hood Exhaust &amp; Flat-Roof Exit Builder Plan ({esc(d['revision'])})</strong> &middot; Straight-up 6&quot; roof run, no elbows</div>
    <div>
      <a href="./guided-en.html">Open Dedicated Guided Plan</a>
      <a href="./index.html">Open Dedicated Interactive Plan</a>
      <a href="../kitchen-west-ks4/">West Range Wall Plan</a>
    </div>
  </div>

  <!-- SHEET HE-01 -->
  <section class="sheet" id="he-01">
    <div>
      {header_html(d, "HE-01", "1 / 6", "Straight-Up Roof Exhaust Section & Vertical Elevations", "Dedicated 6\" 26-gauge rigid duct straight through 121-1/2\" ceiling, 66\" attic & flat roof (both Roof Options A & B included)", "Builder Plan")}
      <div class="hold-strip">
        <strong>Active Pre-Cut Hold:</strong> {esc(d['governing_hold'])} Do not cut a second ceiling hole and keep the old south-chase duct disconnected.
      </div>
      <div class="grid-2">
        <div>
          <div class="svg-frame">
            {svg_full_vertical_section(plain_guided=False)}
            <div class="svg-cap">
              <span>Equal X/Y scale 1:48 (1/4&quot; to 1 ft)</span>
              <span>18&quot; + 30&quot; + 18&quot; + 1/4&quot; N scribe</span>
            </div>
          </div>
          <div class="terms-bar">
            <strong>Terms:</strong> <strong>AFF</strong> (above finished floor) &middot; <strong>AFCI</strong> (arc-fault breaker) &middot; <strong>ASTM E814</strong> (firestop penetration test standard) &middot; <strong>CFM</strong> (cubic feet/min) &middot; <strong>CMC / SFMC</strong> (CA / San Francisco Mechanical Code) &middot; <strong>eq. ft</strong> (equivalent duct length) &middot; <strong>HD-1</strong> (hood 1-gang box) &middot; <strong>NRCA</strong> (National Roofing Contractors Assoc.) &middot; <strong>UL 181</strong> (listed duct tape/mastic)
          </div>
        </div>
        <div>
          <div class="card">
            <h3>Vertical Dimension Chain (Floor to Gooseneck Cap)</h3>
            <table class="sched">
              <thead><tr><th style="width:38%">Segment</th><th style="width:62%">Height / Span</th></tr></thead>
              <tbody>
                <tr><td>Finished floor &amp; bay</td><td>0&quot; AFF (+3/4&quot; provisional off bare subfloor); 18&quot; S + 30&quot; range + 18&quot; N + 1/4&quot; N filler scribe (66-1/4&quot; span)</td></tr>
                <tr><td>Cooktop &amp; hood bottom</td><td>36&quot; cooktop; <strong>67&quot; AFF planned hood</strong> (66&quot; min; at least 12&quot; below HD-1 plate bottom, 70-1/4&quot; if plate is at 82-1/4&quot; AFF)</td></tr>
                <tr><td>Hood 6&quot; top collar</td><td>77-3/4&quot; AFF at 67&quot; hood bottom (10-3/4&quot; canopy; center 3-3/4&quot; off tile)</td></tr>
                <tr><td>Kitchen pipe &amp; cover</td><td><strong>43-3/4&quot;</strong> pipe rise inside 8-5/8&quot; &times; 7-1/2&quot; stainless cover + 3-sided box</td></tr>
                <tr><td>Ceiling joists + plaster</td><td><strong>9&quot; nominal</strong> (8&quot; to 10&quot;, check thickness at existing 6&quot; hole)</td></tr>
                <tr><td><strong>Recorded clear attic</strong></td><td><strong>66&quot; (5 ft 6 in)</strong> recorded near attic hatch (verify at 33&quot; plumb line)</td></tr>
                <tr><td>Flat-roof rafters + deck</td><td><strong>10&quot; nominal</strong> (8&quot; to 12&quot;, verify in field)</td></tr>
                <tr><td><strong>Roof exit (Opt A or B)</strong></td><td><strong>Opt A:</strong> 8&quot;–12&quot; tall cone (pipe at cone + 4&quot;: 12&quot;–16&quot;) &middot; <strong>Opt B:</strong> 2x10/2x12 curb 8&quot;+ tall (pipe at curb + 3&quot;: 12-1/4&quot;–14-1/4&quot;); both 12&quot;–18&quot; clear cap</td></tr>
                <tr><td><strong>Total straight 6&quot; pipe</strong></td><td><strong>142-3/4&quot; nom. (Opt A) / 141&quot;–143&quot; nom. (Opt B)</strong>; 11 ft 3 in to 12 ft 7 in full buying range across both options &middot; <strong>3 x 5-ft</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Appliances, Circuit 7 Box &amp; Maker Manuals</h3>
            <p><strong>Range Hood:</strong> {esc(h['model'])} ({esc(h['width_in'])} W &times; {esc(h['depth_in'])} D, {esc(h['airflow_cfm'])} CFM, 6&quot; vertical round outlet, 120 V / 415 W on Dining Subpanel circuit 7; 1-gang box HD-1 roughed in) &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a> ({esc(h['install_manual_where'])})</p>
            <p><strong>Gas Range:</strong> {esc(r['model'])} (30&quot; gas range, 1&quot; rear island trim; sets 30&quot; to 36&quot; hood clearance above 36&quot; cooktop, manual page 11) &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a> ({esc(r['install_manual_where'])})</p>
          </div>
          <div class="card">
            <h3>Equivalent-Length Check (Zephyr Limit: 100 eq. ft)</h3>
            <p><strong>12 ft</strong> straight 6&quot; 26-gauge smooth pipe plus <strong>30 ft</strong> raised roof cap gives <strong>42 eq. ft</strong> under both Roof Option A and Option B (58 eq. ft margin below 100 eq. ft limit).</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Equal horizontal and vertical scale; verify floor buildup, HD-1 plate bottom, attic height at plumb line, and post-raise ceiling gap.", "1 / 6")}
  </section>

  <!-- SHEET HE-02: SHROUD CUTAWAY, PIPE RISE & CEILING-BOX OPTIONS A & B -->
  <section class="sheet" id="he-02">
    <div>
      {header_html(d, "HE-02", "2 / 6", "Shroud Cutaway, Attic-Lowered Pipe Rise & Ceiling-Box Options A / B", "Top-down HD-1 whip clearance, all-crimps-down pipe assembly, and 3-sided ceiling box Option A (Butt-Lap Pine) vs Option B (45° Mitered Poplar)", "Builder Plan")}
      <div class="grid-equal">
        <div class="svg-frame">
          {svg_shroud_cutaway()}
          <div class="svg-cap"><span>Equal scale 1:6 (2&quot; to 1 ft)</span><span>Top-down at 84&quot; AFF</span></div>
        </div>
        <div class="svg-frame">
          {svg_ceiling_box_topdown_small()}
          <div class="svg-cap"><span>Equal scale 1:6 (2&quot; to 1 ft)</span><span>Ceiling top-down (Opt A &amp; Opt B)</span></div>
        </div>
      </div>
      <div class="grid-equal" style="margin-top:4px">
        <div class="card">
          <h3>1. Chimney Shroud &amp; Roughed-In HD-1 Whip</h3>
          <ul class="step-list">
            <li><strong>6&quot; pipe setback:</strong> Collar center sits 33&quot; from south and 3-3/4&quot; off finished tile (spans 30&quot; to 36&quot;), leaving <strong>3/4&quot; directly behind the pipe at 33&quot;</strong> and 3/4&quot; in front inside the 8-5/8&quot; W &times; 7-1/2&quot; D cover.</li>
            <li><strong>1-gang box HD-1 (2-3/4&quot; cover plate):</strong> Roughed in (confirmed), planned at 35-1/4&quot; from south — measure position &amp; cover-plate bottom (~82-1/4&quot; to 85-1/4&quot; AFF). Keep hood bottom at least 12&quot; below plate bottom (70-1/4&quot; if plate is at 82-1/4&quot; AFF).</li>
            <li><strong>Land 90-degree whip BEFORE pipe:</strong> Across the 2-3/4&quot; cover plate (33-7/8&quot; to 36-5/8&quot;), only <strong>7/8&quot; to 1-3/4&quot;</strong> remains to the curved pipe wall. Mount upper bracket (#10 &times; 2-1/2&quot; screws) and land a low-profile 90-degree whip (1-1/2&quot; max projection, exiting down or north) before setting pipe.</li>
          </ul>
        </div>
        <div class="card">
          <h3>2. Straight 6&quot; Pipe Rise (All 3 Sticks Crimped End Down)</h3>
          <ul class="step-list">
            <li><strong>Lower 1st 5-ft stick from 66&quot; attic (crimp DOWN):</strong> Because only 43-3/4&quot; sits between the mounted 77-3/4&quot; collar and 121-1/2&quot; ceiling, lower the bottom 5-ft 26-ga stick straight down from the 66&quot; attic through the ceiling hole (use open 6-1/2&quot; roof hole overhead if needed) and seat its crimped end 1-1/2&quot; inside the collar (or via 6&quot; sleeve).</li>
            <li><strong>Middle &amp; pre-cut top stick (crimp DOWN):</strong> Slip middle 5-ft stick crimped end 1-1/2&quot; inside bottom stick in attic. Cut excess off the <strong>plain upper end</strong> of the 3rd stick per Roof Option A (~23-3/4&quot; to 27-3/4&quot;) or Roof Option B (~24&quot; to 26&quot;) on Sheet HE-03, and lower crimped-end-down.</li>
          </ul>
        </div>
      </div>
      <div class="card">
        <h3>3. Shared 12&quot; 2x4 Attic Blocks + Four 2x2 Cleats &amp; Ceiling-Box Joinery (Option A Butt-Lap vs. Option B 45° Miter)</h3>
        <p><strong>Shared attic blocking, firestop &amp; cleats:</strong> Press <strong>two flat 12&quot; 2x4 blocks</strong> on ceiling lath flush alongside south (26-1/4&quot;–29-3/4&quot;) and north (36-1/4&quot;–39-3/4&quot;) edges of the 6-1/2&quot; hole (~1/4&quot; clear of 6&quot; pipe, 0&quot;–12&quot; east off west top plate); <strong>toe-screw sideways into joists or 2x4 cross-headers (#10 &times; 3-1/2&quot;, never down into lath)</strong>. After roof hose test passes, gun ASTM E814 red fireblock caulk flush at ceiling, measure cover gap (4-1/2&quot;–10-1/2&quot;), lower upper cover, pre-drill slightly toward outer boards &amp; screw <strong>four 2x2 corner cleats (1-1/2&quot; tall &times; 1-1/2&quot; wide &times; 1-3/4&quot; east-out from wall tile, 9/16&quot; clear of pipe)</strong> up into the 12&quot; blocks (<strong>#10 &times; 3-1/2&quot; up to 1&quot; plaster; #10 &times; 4&quot; for 1&quot;–1-1/2&quot;</strong>), and re-seat cover. Rip 3/4&quot; boards to (gap + 1&quot;) for <strong>8-7/8&quot; &times; 7-5/8&quot; clear inside</strong>:<br>
        <strong>&bull; Ceiling-Box Option A (Square Butt-Lap 1x14 Primed Pine — straight 90° cuts):</strong> Cut two <strong>7-5/8&quot;</strong> square side returns (butt to tile) + one <strong>10-3/8&quot;</strong> square front overlapping both sides; prime all 6 faces (shellac/alkyd), pin corners (18-ga &times; 1-1/2&quot;), nail to cleats (16-ga &times; 1-3/4&quot;).<br>
        <strong>&bull; Ceiling-Box Option B (45°-Mitered 3/4&quot; Primed Poplar — hides front end-grain):</strong> Cut 45° front bevels on one <strong>10-3/8&quot;</strong> outer-width front + two <strong>8-3/8&quot;</strong> outer-depth sides (7-5/8&quot; inside to miter tip); PVA-glue &amp; cross-pin (18-ga) on bench, prime all 6 faces, slide U-collar over cleats &amp; pin (16-ga &times; 1-3/4&quot;). Both options: fill &amp; sand before acrylic ceiling caulk, paint, cure, 100% silicone at tile last.</p>
      </div>
    </div>
    {footer_html(d, "Both Ceiling-Box Options A and B use the exact same four 2x2 corner cleats and keep the stainless cover removable.", "2 / 6")}
  </section>

  <!-- SHEET HE-03: FLAT-ROOF PENETRATION OPTIONS SIDE BY SIDE (OPTION A VS OPTION B) -->
  <section class="sheet" id="he-03">
    <div>
      {header_html(d, "HE-03", "3 / 6", "Flat-Roof Penetration Details — Option A (Tall Cone) vs. Option B (Wood Curb)", "Complete engineering details, pipe-cut formulas, and waterproofing sequences for BOTH NRCA 8\"-minimum flat-roof termination methods", "Builder Plan")}
      <div class="grid-equal">
        <div class="svg-frame">
          {svg_flat_roof_flashing_detail(wide=False)}
          <div class="svg-cap"><span>Diagram — not to scale</span><span>Option A: 8&quot;–12&quot; Tall-Cone Flashing Jack</span></div>
        </div>
        <div class="svg-frame">
          {svg_roof_curb_option_b_detail()}
          <div class="svg-cap"><span>Diagram — not to scale</span><span>Option B: 2x10/2x12 Wood Curb (at least 8&quot;) &amp; Curb Cap</span></div>
        </div>
      </div>
      <div class="grid-equal" style="margin-top:5px">
        <div class="card">
          <h3>Roof Option A — 8&quot; to 12&quot; Tall-Cone Pipe Flashing Jack</h3>
          <ul class="step-list">
            <li><strong>When to use Option A:</strong> Flat roof has positive drainage (at least 1/4&quot; per ft) with no ponding depression at the 33&quot; plumb mark, and a prefabricated 8&quot; to 12&quot; tall cone (at least 8&quot; NRCA vertical height) matches the existing membrane.</li>
            <li><strong>Roof cut &amp; top-stick cut formula:</strong> Cut 6-1/2&quot; round hole centered between intact rafters. Pre-cut plain upper end of 3rd 5-ft 26-ga stick to <strong>[middle pipe top to roof deck (~10-1/4&quot;) + 1-1/2&quot; lap + cone height (8&quot;–12&quot;) + 4&quot;] (~23-3/4&quot; to 27-3/4&quot;</strong>; 25-3/4&quot; at 10&quot; cone) so pipe top stands <strong>cone + 4&quot; (12&quot;–16&quot;)</strong> above deck.</li>
            <li><strong>Membrane tie-in (licensed roofer):</strong> Slide tall cone flat onto prepped roof. Bond flange watertight by membrane type: <em>Granule roll:</em> cold-applied modified-bitumen adhesive / self-adhered plies; <em>Tar &amp; gravel:</em> spud gravel to smooth plies, bed in mastic + reinforcing fabric; <em>Single-ply:</em> heat-welded coated flange or tall single-ply boot (never asphalt on single-ply).</li>
            <li><strong>Storm collar &amp; gooseneck cap:</strong> Clamp 6&quot; storm collar <strong>1/4&quot; above cone top</strong> and gun exterior sealant on upper lip. Fasten raised 6&quot; metal gooseneck damper cap (<strong>12&quot;–18&quot; clear discharge above roof</strong>, 1/4&quot;–1/2&quot; mesh).</li>
          </ul>
        </div>
        <div class="card">
          <h3>Roof Option B — Site-Built 2x10/2x12 Wood Roof Curb (at least 8&quot;)</h3>
          <ul class="step-list">
            <li><strong>When to use Option B:</strong> Dead-flat / ponding roof zone, thick multi-layer built-up gravel roof, or when the licensed roofer prefers wrapping base flashing up vertical wood curb walls with no flat flange seam.</li>
            <li><strong>Curb framing &amp; cant strips:</strong> Frame a square <strong>11&quot; &times; 11&quot; inside (14&quot; &times; 14&quot; outside)</strong> box from <strong>2x10 (9-1/4&quot;) or 2x12 (11-1/4&quot;) Douglas fir</strong> (two 14&quot; &amp; two 11&quot; pieces, giving 2-1/4&quot; clearance around 6&quot; pipe) so curb top stands <strong>at least 8&quot; clear above finished roof membrane</strong>. Anchor into rafters/headers around the 6-1/2&quot; hole (#10 &times; 3-1/2&quot; screws, no rafter cuts) and fit <strong>45° cant strips</strong> on all 4 outer base edges.</li>
            <li><strong>Top-stick cut formula:</strong> Pre-cut plain upper end of 3rd 5-ft stick to <strong>[middle pipe top to roof deck (~10-1/4&quot;) + 1-1/2&quot; lap + curb height (9-1/4&quot;–11-1/4&quot;) + 3&quot;] (~24&quot; to 26&quot;)</strong> so pipe extends <strong>3&quot; above curb top</strong> (12-1/4&quot;–14-1/4&quot; above deck; uses same 3 sticks).</li>
            <li><strong>Membrane wrap &amp; counterflashing cap:</strong> Licensed roofer wraps base flashing up 45° cants, up all 4 curb faces, and <strong>over top edge of wood curb</strong>. Set <strong>14-1/2&quot; &times; 14-1/2&quot; metal counterflashing cap adapter</strong> (2&quot; turn-down skirt; screw horizontally into side skirt ONLY, never top), seal 6&quot; collar + raised 6&quot; gooseneck damper cap (12&quot;–18&quot; clear).</li>
          </ul>
        </div>
      </div>
      <div class="card">
        <h3>Shared Roof Requirements (Apply Equally to Both Option A and Option B)</h3>
        <p><strong>Setbacks &amp; testing:</strong> Maintain at least <strong>3 ft</strong> from property lines and operable windows/skylights, and <strong>10 ft</strong> from air intakes (or 3 ft above). Strap 6&quot; pipe to vertical rafter sides in attic (#10 &times; 1-1/2&quot; screws, <strong>never drive upward screws into roof deck</strong>). Run a controlled <strong>dry-weather garden-hose water test</strong> around the cone or curb while a helper checks attic rafters stay bone-dry, plus a 3-speed fan &amp; damper check BEFORE closing the kitchen ceiling box.</p>
      </div>
    </div>
    {footer_html(d, "Licensed roofer inspects flat roof in Step 3 before purchasing Option A cone or Option B curb flashing materials.", "3 / 6")}
  </section>

  <!-- SHEET HE-04: SUPPLIES SCHEDULE -->
  <section class="sheet" id="he-04">
    <div>
      {header_html(d, "HE-04", "4 / 6", "Supplies & Buy-Quantity Schedule (Shared + Option A vs. Option B)", "Complete materials takeoff for straight-up 6\" pipe, Roof Option A or Option B, and Ceiling-Box Option A or Option B", "Builder Plan")}
      <div class="card">
        <h3>Supplies to Buy (Buy Shared Rows + Either Roof Option A OR Roof Option B + Chosen Ceiling-Box Board)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:36%">Material &amp; Specification</th>
              <th style="width:17%">Net Required</th>
              <th style="width:24%">Buy Quantity</th>
              <th style="width:23%">Field &amp; Ordering Note</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Confirm Roof Option A vs. Option B after roof surface check on site; check on-hand fasteners before ordering.", "4 / 6")}
  </section>

  <!-- SHEET HE-05: EQUIPMENT, ON-SITE STATE & CODE / MAKEUP-AIR PATHS -->
  <section class="sheet" id="he-05">
    <div>
      {header_html(d, "HE-05", "5 / 6", "Equipment & Tools, Verified Site State & Code / Makeup-Air Paths", "Complete tool loadout, verified vs prerequisite items, CMC/SFMC/NRCA rules, and Makeup-Air Paths A & B", "Builder Plan")}
      <div class="card">
        <h3>On-Site &amp; Companion-Plan Items (Verify State &amp; Fit Before Install)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:29%">Item</th>
              <th style="width:34%">Recorded Site State</th>
              <th style="width:37%">Pre-Install Field Check</th>
            </tr>
          </thead>
          <tbody>
            {onsite_rows}
          </tbody>
        </table>
      </div>
      <div class="grid-equal" style="margin-top:4px">
        <div class="card">
          <h3>Equipment &amp; Tools Needed</h3>
          <ul class="step-list">
            {tool_items}
          </ul>
        </div>
        <div class="card">
          <h3>Flat-Roof Code Rules &amp; Pre-Cut Makeup-Air Paths A / B</h3>
          <ul class="step-list">
            <li><strong>Setbacks (2025 CMC §502 &amp; SFMC §504):</strong> At least 3 ft from lot lines and operable windows/doors/skylights; at least 10 ft from mechanical air intakes (or 3 ft above an intake within 10 ft).</li>
            <li><strong>NRCA 8&quot;-minimum vertical flashing (both options):</strong> Option A 8&quot;–12&quot; tall cone OR Option B 2x10/2x12 wood curb (at least 8&quot; above membrane with 45° cants &amp; wrapped top) + 12&quot;–18&quot; clear gooseneck damper cap with 1/4&quot;–1/2&quot; mesh.</li>
            <li><strong>Makeup-Air Check (2025 CMC §504 &amp; §701 — 685 CFM hood + attic gas furnace):</strong> Resolve before roof cut:<br>
            <em>&bull; Path A (Natural Infiltration Passes):</em> Heating contractor confirms flat volume/infiltration prevents furnace back-drafting; verify worst-case closed-window draft test on High (685 CFM) at heating start-up (0 extra kitchen duct).<br>
            <em>&bull; Path B (Interlocked Damper Required):</em> If depressurization exceeds safe furnace draft limits, heating contractor installs a 6&quot;–8&quot; motorized/barometric fresh-air damper interlocked via current relay on Circuit 7 (separate HVAC scope; this 6&quot; vertical hood duct installs identically).</li>
            <li><strong>Rafter stop &amp; dedicated metal duct:</strong> Never cut a roof rafter; 26-ga smooth galvanized steel only, separate from furnace Type B flue, bath fans, and old south-chase duct.</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Stage temporary weather plug/tarp on roof whenever opening the flat-roof membrane.", "5 / 6")}
  </section>

  <!-- SHEET HE-06: CHRONOLOGICAL SEQUENCE WITH OPTION A / B BRANCHES -->
  <section class="sheet" id="he-06">
    <div>
      {header_html(d, "HE-06", "6 / 6", "Chronological Build Sequence (With Option A / B Branches) & Open Items", "8-step physical sequence covering BOTH Roof Options A/B and BOTH Ceiling-Box Options A/B", "Builder Plan")}
      <div class="card">
        <h3>Chronological Installation Sequence (8 Physical Steps With Option A &amp; Option B Instructions)</h3>
        <ol class="step-list">
          <li><strong>Once West Range Wall backing &amp; tile are finished — mount upper bracket &amp; hood:</strong> Measure roughed-in 1-gang HD-1 cover-plate bottom (~82-1/4&quot;–85-1/4&quot; AFF; planned 35-1/4&quot; — measure), drill tile (hammer off), mount upper bracket (~111&quot;–116&quot; AFF, #10 &times; 2-1/2&quot; screws, 1-1/2&quot; wood bite), and hang hood at 67&quot; AFF planned (66&quot; min, at least 12&quot; below plate bottom).</li>
          <li><strong>Connect Circuit 7 90-degree whip BEFORE setting 6&quot; pipe:</strong> Lock Dining Subpanel circuit 7 (15 A AFCI + handle lock) OFF; electrician lands low-profile 90-degree flex whip (1-1/2&quot; max projection, exiting down or north) from HD-1 into hood top box before 6&quot; pipe narrows clearance to 7/8&quot;–1-3/4&quot;.</li>
          <li><strong>Plumb 6&quot; hole, clear holds, choose Roof Option A or B &amp; cut 6-1/2&quot; roof hole:</strong> Plumb down from 121-1/2&quot; ceiling hole to 33&quot; collar, then up across 66&quot; attic (STOP if rafter hit). Clear makeup-air check (Path A or B) &amp; dry weather, drill 1/8&quot; locator, verify 3 ft / 10 ft setbacks, have roofer select Option A (tall cone) or Option B (wood curb), and cut 6-1/2&quot; hole between rafters.</li>
          <li><strong>Lower bottom 5-ft pipe from 66&quot; attic + middle 5-ft pipe (crimp down) + 12&quot; side 2x4 attic blocks:</strong> Lower 1st 5-ft 26-ga stick straight down from 66&quot; attic into 77-3/4&quot; collar (1-1/2&quot; in or sleeve; three #8 &times; 1/2&quot; screws clear of dampers + UL 181 tape/mastic); slip 2nd stick crimp 1-1/2&quot; inside 1st &amp; strap. Toe-screw two flat 12&quot; 2x4s flush beside south &amp; north edges of 6-1/2&quot; hole (~1/4&quot; off pipe, 0&quot;–12&quot; off west plate; #10 &times; 3-1/2&quot; sideways into joists/headers, never down into lath).</li>
          <li><strong>Pre-cut plain upper end of 3rd stick &amp; complete Roof Option A OR Roof Option B:</strong><br>
          <em>&bull; If Option A (Tall Cone):</em> Cut plain upper end to [middle top to deck + 1-1/2&quot; + cone + 4&quot;] (~23-3/4&quot;–27-3/4&quot;), lower crimp-down, strap to rafter sides; roofer bonds 8&quot;–12&quot; cone, clamps 6&quot; storm collar 1/4&quot; above cone, mounts raised 6&quot; gooseneck cap (12&quot;–18&quot; clear).<br>
          <em>&bull; If Option B (Wood Curb):</em> Anchor 11&quot;&times;11&quot; inside (14&quot;&times;14&quot; outside) 2x10/2x12 curb (at least 8&quot; above membrane) + 45° cants; cut plain upper end to [middle top to deck + 1-1/2&quot; + curb + 3&quot;] (~24&quot;–26&quot;), lower crimp-down &amp; strap; roofer wraps membrane over curb top, screws 14-1/2&quot; counterflashing cap adapter horizontally into side skirt only, seals 6&quot; raised gooseneck cap.</li>
          <li><strong>Hose-test roof flashing, test 685 CFM airflow &amp; firestop ceiling:</strong> Flow hose water around cone/curb (confirm attic rafters bone-dry), test 3 fan speeds + damper drop, and gun ASTM E814 red fireblock caulk flush at 121-1/2&quot; ceiling.</li>
          <li><strong>Measure gap, lower upper cover, screw four 2x2 cleats &amp; re-seat cover:</strong> Measure cover gap (4-1/2&quot;–10-1/2&quot;), lower cover, pre-drill toward outer boards &amp; screw four 2x2 cleats (1-3/4&quot; east from tile) up into 12&quot; blocks (#10 &times; 3-1/2&quot; up to 1&quot; plaster; 4&quot; for 1&quot;–1-1/2&quot;), then re-seat cover.</li>
          <li><strong>Build Ceiling-Box Option A OR Option B (rip to gap + 1&quot;, 8-7/8&quot;&times;7-5/8&quot; clear inside):</strong> <em>Option A:</em> 1x14 pine butt-lap (10-3/8&quot; front + two 7-5/8&quot; square sides). <em>Option B:</em> 3/4&quot; poplar 45° miters (10-3/8&quot; front + two 8-3/8&quot; sides, glued &amp; cross-pinned on bench). Prime all 6 faces (shellac/alkyd), nail to cleats (16-ga), fill, sand before acrylic caulk, paint, cure, 100% silicone at tile last.</li>
        </ol>
      </div>
      <div class="grid-equal">
        <div class="card">
          <h3>Field Measurements Required Before Cutting</h3>
          <ul class="step-list">
            <li><strong>Floor buildup, backing &amp; HD-1 plate:</strong> Confirm +3/4&quot; provisional floor buildup, West-wall wood backing, and exact HD-1 plate position &amp; height.</li>
            <li><strong>Attic &amp; roof option measurements:</strong> Verify attic height at 33&quot; plumb line, clear rafter bay, roof slope/membrane (Option A vs B), and middle pipe top to deck.</li>
            <li><strong>Plaster &amp; box gap:</strong> Check plaster thickness at 6&quot; hole and post-raise cover gap.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Items &amp; Related Plans</h3>
          <ul class="step-list">
            {open_items_html}
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Keep Circuit 7 breaker locked OFF during whip hookup; verify bone-dry attic rafters before closing the 3-sided ceiling box.", "6 / 6")}
  </section>
</body>
</html>
"""



def main() -> None:
    from guided_crew_edition import build_crew_guided_html

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    b_path = PLAN_DIR / "builder-en.html"
    g_path = PLAN_DIR / "guided-en.html"
    b_path.write_text(nowrap_fractions(build_builder_html(data)), encoding="utf-8")
    g_path.write_text(nowrap_fractions(build_crew_guided_html(data)), encoding="utf-8")
    print(f"Wrote {b_path} ({b_path.stat().st_size} bytes)")
    print(f"Wrote {g_path} ({g_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
