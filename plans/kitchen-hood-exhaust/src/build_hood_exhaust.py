#!/usr/bin/env python3
"""Deterministic HTML + SVG Builder Plan & Guided Plan generator for Unit 4 Kitchen Hood Exhaust Exit.

Reads `src/hood-exhaust-data.json` and emits:
  - `../builder-en.html` (5 Letter sheets: HE-01..HE-05)
  - `../guided-en.html`  (7 Letter sheets: Part 0..Part 6 in crew-guide card style)

Strict compliance:
  - Straight-up vertical 6" smooth rigid galvanized pipe through roof, no elbows.
  - Recorded 66" (5 ft 6 in) clear attic cavity + 121-1/2" ceiling -> 3 x 5-ft sticks (15 ft) buy takeoff.
  - Passes `tools/check_print_sheets.py` and `src/check_hood_exhaust.py` (0 overflow, 0 SVG clip/overlap).
"""
from __future__ import annotations

import html
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
PLAN_DIR = HERE.parent
DATA_PATH = HERE / "hood-exhaust-data.json"


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


SHARED_CSS = """
@page {
  size: letter portrait;
  margin: 0.36in;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #e9ecea;
  color: #152220;
  font-family: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  font-size: 9.3pt;
  line-height: 1.35;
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
    height: 10.22in !important;
    max-height: 10.22in !important;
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
  font-size: 9.3pt;
}
.screen-bar a {
  color: #bfe8df;
  text-decoration: underline;
  margin-left: 12px;
}
section.sheet {
  width: 7.78in;
  height: 10.22in;
  max-height: 10.22in;
  margin: 14px auto;
  padding: 0.20in 0.22in;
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
  padding-bottom: 5px;
  margin-bottom: 7px;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 10px;
}
.tblock-kicker {
  font-size: 7.6pt;
  color: #3f5854;
  font-weight: 600;
  letter-spacing: 0.02em;
}
.tblock-title {
  font-size: 12.4pt;
  font-weight: 800;
  color: #102e29;
  margin: 1px 0 0;
  line-height: 1.16;
}
.tblock-sub {
  font-size: 8.3pt;
  color: #354c48;
  margin-top: 2px;
}
.tblock-meta {
  text-align: right;
  min-width: 1.65in;
  flex-shrink: 0;
}
.sheet-pill {
  display: inline-block;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.8pt;
  padding: 2px 8px;
  border-radius: 4px;
}
.status-pill {
  display: inline-block;
  margin-top: 3px;
  background: #fdf2dc;
  color: #7c4708;
  border: 1px solid #d9a45b;
  font-weight: 700;
  font-size: 7.4pt;
  padding: 1px 6px;
  border-radius: 3px;
}
.hold-strip {
  background: #fff7e8;
  border: 1pt solid #d59b43;
  border-left: 4pt solid #b86b11;
  border-radius: 4px;
  padding: 5px 8px;
  margin-bottom: 7px;
  font-size: 8.2pt;
  color: #3b280c;
}
.hold-strip strong { color: #7a4206; }
.grid-2 {
  display: grid;
  grid-template-columns: 1.24fr 0.96fr;
  gap: 9px;
  align-items: start;
}
.grid-equal {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 9px;
  align-items: start;
}
.card {
  border: 1pt solid #c8d5d2;
  border-radius: 5px;
  padding: 6px 8px;
  background: #fbfdfc;
  margin-bottom: 6px;
}
.card h3 {
  margin: 0 0 4px;
  font-size: 9.4pt;
  font-weight: 800;
  color: #143b35;
}
.svg-frame {
  border: 1pt solid #b8c9c5;
  border-radius: 5px;
  background: #ffffff;
  padding: 4px;
}
.svg-frame svg {
  display: block;
}
.svg-cap {
  font-size: 7.6pt;
  color: #3f5854;
  margin-top: 3px;
  display: flex;
  justify-content: space-between;
  gap: 8px;
}
table.sched {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.0pt;
  table-layout: fixed;
  word-wrap: break-word;
}
table.sched th {
  background: #143b35;
  color: #ffffff;
  text-align: left;
  padding: 4px 5px;
  font-weight: 700;
}
table.sched td {
  border-bottom: 0.75pt solid #d3dfdc;
  padding: 4px 5px;
  vertical-align: top;
}
table.sched tr:nth-child(even) td {
  background: #f5f9f8;
}
.qty-badge {
  display: inline-block;
  background: #e3f3ef;
  color: #0d4a40;
  border: 0.8pt solid #7ab5aa;
  font-weight: 800;
  padding: 1px 5px;
  border-radius: 3px;
  white-space: normal;
  line-height: 1.25;
}
.step-list {
  margin: 0;
  padding-left: 16px;
}
.step-list li {
  margin-bottom: 4px;
}
.foot {
  border-top: 0.8pt solid #c8d5d2;
  padding-top: 4px;
  margin-top: 4px;
  font-size: 7.4pt;
  color: #4a615d;
  display: flex;
  justify-content: space-between;
  gap: 10px;
}
/* Guided Plan task-card additions */
.facing-cue {
  background: #e8f3f0;
  border-left: 4pt solid #0f6659;
  padding: 5px 8px;
  border-radius: 4px;
  font-size: 8.6pt;
  margin-bottom: 7px;
  color: #123832;
}
.g-action {
  border: 1pt solid #bdd0cc;
  border-radius: 6px;
  padding: 6px 9px;
  margin-bottom: 6px;
  background: #ffffff;
  font-size: 8.6pt;
}
.g-action-head {
  display: flex;
  align-items: center;
  gap: 7px;
  margin-bottom: 3px;
}
.g-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 19px;
  height: 19px;
  border-radius: 50%;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.5pt;
  flex-shrink: 0;
}
.g-title {
  font-size: 9.4pt;
  font-weight: 800;
  color: #102e29;
}
.g-meta {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  font-size: 8.0pt;
  margin-top: 4px;
}
.g-tip {
  background: #f2f8f6;
  border-radius: 4px;
  padding: 4px 6px;
}
.g-watch {
  background: #fff6e9;
  border-radius: 4px;
  padding: 4px 6px;
  color: #5a3609;
}
a { color: #0d5c50; }
"""


def svg_full_vertical_section() -> str:
    """Equal-scale (scaleX === scaleY = 2.10 px/in) vertical section from floor (0") to roof cap (215").

    ViewBox: 440 x 520. All text cleanly inside [8..432] x [8..514], zero overlap.
    """
    k = 2.10
    x0 = 84.0
    y0 = 488.0

    def X(in_s: float) -> float:
        return round(x0 + in_s * k, 1)

    def Y(in_aff: float) -> float:
        return round(y0 - in_aff * k, 1)

    wall_w = 66.25 * k
    cl_x = X(33.0)
    duct_l = X(30.0)
    duct_w = round(6.0 * k, 1)

    y_floor = Y(0)
    y_ctop = Y(36)
    y_hbot = Y(67)
    y_hcol = Y(77.75)
    y_hbox_lo = Y(83)
    y_hbox_hi = Y(86)
    y_cov_top = Y(111)
    y_ceil = Y(121.5)
    y_attic_fl = Y(130.5)
    y_attic_top = Y(196.5)
    y_roof_top = Y(206.5)
    y_cap_top = Y(214.5)

    return f"""<svg viewBox="0 0 440 518" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale vertical section of straight-up 6 inch hood exhaust from kitchen floor through 66 inch attic to roof cap">
  <defs>
    <pattern id="soilHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#9fb0ac" stroke-width="1.2"/>
    </pattern>
  </defs>

  <!-- Two-line clean header inside viewBox -->
  <text x="12" y="15" font-size="9.6" font-weight="700" fill="#143b35">West Range Wall &amp; 66&quot; Attic Section (Facing West)</text>
  <text x="12" y="27" font-size="8.6" fill="#354c48">South step corner 0&quot; on left &middot; North wall corner 66-1/4&quot; on right</text>

  <!-- Roof framing & membrane band -->
  <rect x="54" y="{y_roof_top}" width="204" height="{round(y_attic_top - y_roof_top, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.4"/>
  <line x1="50" y1="{y_roof_top}" x2="262" y2="{y_roof_top}" stroke="#143b35" stroke-width="2.5"/>

  <!-- Recorded 66" Attic Clear Cavity -->
  <rect x="58" y="{y_attic_top}" width="196" height="{round(y_attic_fl - y_attic_top, 1)}" fill="#f6faf9" stroke="#9ab3ae" stroke-width="1"/>

  <!-- Old left-chase duct on far left (x=62..72), label cleanly to the left (x=8..54) -->
  <rect x="62" y="{round(y_roof_top + 6, 1)}" width="10" height="{round(y_ceil - y_roof_top + 18, 1)}" fill="#ece8df" stroke="#7c7567" stroke-width="1.1" stroke-dasharray="4 2"/>
  <text x="8" y="{round(y_ceil - 15, 1)}" font-size="8.2" fill="#6b5c43">Old duct</text>
  <text x="8" y="{round(y_ceil - 4, 1)}" font-size="8.2" fill="#6b5c43">separate</text>

  <!-- Attic label centered cleanly between x=78 and duct_l=147 -->
  <text x="80" y="{round((y_attic_top + y_attic_fl)/2 - 7, 1)}" font-size="9.2" font-weight="700" fill="#143b35">66&quot; Attic</text>
  <text x="80" y="{round((y_attic_top + y_attic_fl)/2 + 5, 1)}" font-size="8.6" fill="#3f5854">Clear cavity</text>
  <text x="80" y="{round((y_attic_top + y_attic_fl)/2 + 16, 1)}" font-size="8.4" fill="#3f5854">(5 ft 6 in)</text>

  <!-- Ceiling joists band -->
  <rect x="54" y="{y_attic_fl}" width="204" height="{round(y_ceil - y_attic_fl, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.4"/>
  <line x1="54" y1="{y_ceil}" x2="258" y2="{y_ceil}" stroke="#143b35" stroke-width="2.2"/>

  <!-- Kitchen West Wall Bay -->
  <rect x="{x0}" y="{y_ceil}" width="{round(wall_w, 1)}" height="{round(y_floor - y_ceil, 1)}" fill="#ffffff" stroke="#143b35" stroke-width="1.8"/>

  <!-- Base cabinets & 30" Viking range -->
  <rect x="{X(0)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.3"/>
  <text x="{X(9)}" y="{Y(18)}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#1c3d38">18&quot;</text>
  <rect x="{X(18)}" y="{y_ctop}" width="{round(30*k, 1)}" height="{round(36*k, 1)}" fill="#dce4e8" stroke="#1c2a33" stroke-width="1.6"/>
  <text x="{cl_x}" y="{Y(21)}" text-anchor="middle" font-size="9.2" font-weight="700" fill="#132026">Viking 30&quot;</text>
  <text x="{cl_x}" y="{Y(10)}" text-anchor="middle" font-size="8.4" fill="#354c48">36&quot; counter</text>
  <rect x="{X(48)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.3"/>
  <text x="{X(57)}" y="{Y(18)}" text-anchor="middle" font-size="9.0" font-weight="700" fill="#1c3d38">18&quot;</text>

  <!-- Floor line -->
  <line x1="50" y1="{y_floor}" x2="262" y2="{y_floor}" stroke="#102e29" stroke-width="2.5"/>

  <!-- Painted rectangular ceiling box -->
  <rect x="{X(28.0)}" y="{y_ceil}" width="{round(10.0*k, 1)}" height="{round(y_cov_top - y_ceil, 1)}" fill="#fef6e2" stroke="#9e6416" stroke-width="1.4" stroke-dasharray="3 2"/>

  <!-- Stainless chimney cover -->
  <rect x="{X(28.69)}" y="{y_cov_top}" width="{round(8.625*k, 1)}" height="{round(y_hcol - y_cov_top, 1)}" fill="#e3e9ed" stroke="#2d3b42" stroke-width="1.3"/>

  <!-- Continuous Straight-Up 6" Rigid Galvanized Duct -->
  <rect x="{duct_l}" y="{round(y_roof_top - 7, 1)}" width="{duct_w}" height="{round(y_hcol - (y_roof_top - 7), 1)}" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.0"/>

  <!-- Attic hanger straps -->
  <line x1="{round(duct_l - 11, 1)}" y1="{round(y_attic_fl - 8, 1)}" x2="{round(duct_l + duct_w + 11, 1)}" y2="{round(y_attic_fl - 8, 1)}" stroke="#0b6154" stroke-width="2.2"/>
  <line x1="{round(duct_l - 11, 1)}" y1="{round(y_attic_top + 10, 1)}" x2="{round(duct_l + duct_w + 11, 1)}" y2="{round(y_attic_top + 10, 1)}" stroke="#0b6154" stroke-width="2.2"/>

  <!-- Flat-roof flashing flange + 6" roof cap -->
  <line x1="{round(cl_x - 21, 1)}" y1="{y_roof_top}" x2="{round(cl_x + 21, 1)}" y2="{y_roof_top}" stroke="#9e6416" stroke-width="3.0"/>
  <polygon points="{round(cl_x - 15, 1)},{round(y_roof_top - 6, 1)} {round(cl_x + 15, 1)},{round(y_roof_top - 6, 1)} {round(cl_x + 10, 1)},{y_cap_top} {round(cl_x - 10, 1)},{y_cap_top}" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>

  <!-- Zephyr Savona 30" Hood Canopy -->
  <polygon points="{X(18.06)},{y_hbot} {X(47.94)},{y_hbot} {X(37.31)},{y_hcol} {X(28.69)},{y_hcol}" fill="#cfd8de" stroke="#132026" stroke-width="1.8"/>

  <!-- HD-1 1-gang hardwire box -->
  <rect x="{X(34.25)}" y="{y_hbox_hi}" width="{round(2.0*k, 1)}" height="{round(3.0*k, 1)}" fill="#d8f2e5" stroke="#166944" stroke-width="1.4"/>

  <!-- Plumb centerline -->
  <line x1="{cl_x}" y1="{round(y_cap_top - 4, 1)}" x2="{cl_x}" y2="{Y(36)}" stroke="#0b6154" stroke-width="1" stroke-dasharray="5 3"/>

  <!-- Right-side callout leaders & labels (x=274..432) -->
  <line x1="{round(cl_x + 16, 1)}" y1="{round(y_cap_top + 4, 1)}" x2="270" y2="42" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="41" font-size="9.2" font-weight="700" fill="#102e29">6&quot; metal roof cap + damper</text>
  <text x="274" y="52" font-size="8.4" fill="#3f5854">Flashed to flat-roof membrane</text>

  <line x1="{round(duct_l + duct_w, 1)}" y1="{round((y_attic_top + y_attic_fl)/2, 1)}" x2="270" y2="140" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="138" font-size="9.2" font-weight="700" fill="#0b6154">Straight 6&quot; rigid steel pipe</text>
  <text x="274" y="149" font-size="8.4" fill="#3f5854">No elbows; 10-1/4 to 11-1/4 ft</text>
  <text x="274" y="160" font-size="8.4" fill="#3f5854">Buy 3 sticks of 5 ft (15 ft)</text>

  <line x1="258" y1="{y_ceil}" x2="270" y2="{y_ceil}" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="{round(y_ceil - 2, 1)}" font-size="9.2" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot; AFF</text>
  <text x="274" y="{round(y_ceil + 9, 1)}" font-size="8.4" fill="#7a4206">6&quot; hole drilled; check plumb</text>

  <line x1="{X(38.0)}" y1="{round((y_ceil + y_cov_top)/2, 1)}" x2="270" y2="262" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="261" font-size="9.0" font-weight="700" fill="#7a4206">Painted ceiling box</text>
  <text x="274" y="272" font-size="8.3" fill="#3f5854">Closes top cover gap (tape fit)</text>

  <line x1="{X(36.3)}" y1="{round((y_hbox_hi + y_hbox_lo)/2, 1)}" x2="270" y2="308" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="307" font-size="9.0" font-weight="700" fill="#166944">1-gang hood box 83&quot; to 86&quot;</text>
  <text x="274" y="318" font-size="8.3" fill="#3f5854">Circuit 7 white 14/2 at 35-1/4&quot;</text>

  <line x1="{X(47.94)}" y1="{y_hbot}" x2="270" y2="{y_hbot}" stroke="#47635e" stroke-width="1"/>
  <text x="274" y="{round(y_hbot - 1, 1)}" font-size="9.0" font-weight="700" fill="#102e29">Hood bottom 67&quot; planned</text>
  <text x="274" y="{round(y_hbot + 10, 1)}" font-size="8.3" fill="#3f5854">66&quot; to 72&quot; AFF (add 3/4&quot; sub)</text>

  <text x="274" y="{round(y_ctop + 4, 1)}" font-size="9.0" font-weight="700" fill="#102e29">Cooktop 36&quot; AFF</text>
  <text x="274" y="{round(y_floor - 2, 1)}" font-size="9.0" font-weight="700" fill="#102e29">Finished floor 0&quot;</text>

  <!-- Centerline label & Graphic 24" scale bar -->
  <text x="{cl_x}" y="507" text-anchor="middle" font-size="8.8" font-weight="700" fill="#0b6154">Plumb centerline 33&quot; from south corner</text>
  <line x1="274" y1="503" x2="{round(274 + 24*k, 1)}" y2="503" stroke="#102e29" stroke-width="2.2"/>
  <line x1="274" y1="498" x2="274" y2="508" stroke="#102e29" stroke-width="1.6"/>
  <line x1="{round(274 + 12*k, 1)}" y1="499" x2="{round(274 + 12*k, 1)}" y2="507" stroke="#102e29" stroke-width="1.3"/>
  <line x1="{round(274 + 24*k, 1)}" y1="498" x2="{round(274 + 24*k, 1)}" y2="508" stroke="#102e29" stroke-width="1.6"/>
  <text x="{round(274 + 24*k + 6, 1)}" y="507" font-size="8.6" font-weight="700" fill="#102e29">24&quot; scale</text>
</svg>"""


def svg_shroud_cutaway() -> str:
    """Equal-scale (15 px/in) top-down cutaway of 8-5/8" W x 7-1/2" D stainless chimney cover.

    ViewBox: 380 x 220. Zero collision with 2"x3" box.
    """
    return """<svg viewBox="0 0 380 222" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale top-down cutaway inside 8-5/8 inch by 7-1/2 inch chimney cover">
  <text x="12" y="15" font-size="9.5" font-weight="700" fill="#143b35">Top-Down Inside 8-5/8&quot; by 7-1/2&quot; Cover</text>
  <text x="368" y="15" text-anchor="end" font-size="8.6" font-weight="700" fill="#354c48">South Left | North Right</text>

  <!-- Stud + backer + tile wall (y=24..48); 2"x3" box sits at x=196..226, so wall label sits cleanly x=24..184 -->
  <rect x="18" y="24" width="344" height="24" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="18" y1="48" x2="362" y2="48" stroke="#102e29" stroke-width="2.3"/>
  <text x="24" y="40" font-size="8.5" fill="#2c4540">Studs + 1/2&quot; backer + tile (1&quot;)</text>

  <!-- 8.625" x 7.5" cover at 15 px/in: width 129.4, height 112.5, centered at x=176 -->
  <rect x="111.3" y="48" width="129.4" height="112.5" fill="#e9eff2" stroke="#102e29" stroke-width="2"/>
  <line x1="176" y1="22" x2="176" y2="172" stroke="#0b6154" stroke-width="1" stroke-dasharray="4 3"/>

  <!-- 6" pipe at 15 px/in: radius 45 px, centered at (176, 104.25) -->
  <circle cx="176" cy="104.3" r="45" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.2"/>
  <text x="176" y="102" text-anchor="middle" font-size="10.0" font-weight="800" fill="#094a40">6&quot; Rigid Pipe</text>
  <text x="176" y="115" text-anchor="middle" font-size="8.6" fill="#1c3d38">33&quot; centerline</text>

  <!-- HD-1 1-gang 2"x3" box at +2.25" (+33.75 px -> cx=209.8, width=30 -> x=194.8..224.8) -->
  <rect x="194.8" y="24" width="30" height="24" fill="#d8f2e5" stroke="#166944" stroke-width="1.8"/>
  <rect x="191.0" y="45" width="37.5" height="5" fill="#166944"/>
  <text x="209.8" y="39" text-anchor="middle" font-size="8.4" font-weight="700" fill="#104f32">2&quot;x3&quot;</text>

  <!-- Left & right callouts cleanly outside x=111..241 -->
  <text x="103" y="102" text-anchor="end" font-size="8.6" fill="#354c48">1-5/16&quot; clear</text>
  <text x="103" y="114" text-anchor="end" font-size="8.6" fill="#354c48">each side</text>
  <text x="249" y="70" font-size="8.9" font-weight="700" fill="#166944">1-gang box at 35-1/4&quot;</text>
  <text x="249" y="82" font-size="8.4" fill="#354c48">83&quot; to 86&quot; AFF, 1&quot; proud</text>
  <text x="249" y="94" font-size="8.4" fill="#354c48">Hidden 11/16&quot; inside cover</text>

  <!-- Bottom dimension & 6" scale bar (90 px) -->
  <text x="176" y="184" text-anchor="middle" font-size="8.9" font-weight="700" fill="#102e29">8-5/8&quot; wide by 7-1/2&quot; deep stainless cover</text>
  <line x1="20" y1="204" x2="110" y2="204" stroke="#102e29" stroke-width="2.2"/>
  <line x1="20" y1="199" x2="20" y2="209" stroke="#102e29" stroke-width="1.6"/>
  <line x1="110" y1="199" x2="110" y2="209" stroke="#102e29" stroke-width="1.6"/>
  <text x="117" y="208" font-size="8.6" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_flat_roof_flashing_detail(wide: bool = False) -> str:
    """Section detail of flat-roof flashing, storm collar, damper cap, and attic rafter strap.

    When `wide=True` (Guided Plan full-width card), uses viewBox 640 x 195 so labels render crisp and compact.
    When `wide=False` (Builder HE-02 half-width card), uses viewBox 380 x 222 with diagram shifted left so all callouts fit inside x=372.
    """
    if wide:
        return """<svg viewBox="0 0 640 192" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flat-roof flashing, storm collar, backdraft damper cap, and attic rafter strap detail">
  <rect x="8" y="6" width="624" height="180" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="22" y="25" font-size="11.5" font-weight="700" fill="#143b35">Flat-Roof Flashing, 6&quot; Damper Cap &amp; Attic Rafter Strap</text>

  <!-- Roof cap centered at x=210 -->
  <polygon points="154,60 266,60 248,38 172,38" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>
  <rect x="182" y="60" width="56" height="22" fill="#dfe9e7" stroke="#102e29" stroke-width="1.5"/>
  <line x1="187" y1="77" x2="208" y2="65" stroke="#b86b11" stroke-width="2.2"/>
  <line x1="233" y1="77" x2="212" y2="65" stroke="#b86b11" stroke-width="2.2"/>

  <!-- Storm collar + flashing cone -->
  <polygon points="175,90 245,90 238,82 182,82" fill="#f7deb6" stroke="#9e6416" stroke-width="1.5"/>
  <polygon points="140,112 280,112 240,91 180,91" fill="#fcecd2" stroke="#9e6416" stroke-width="1.6"/>

  <!-- Flat roof membrane + sheathing + rafters (x=70..350) -->
  <rect x="70" y="112" width="280" height="7" fill="#3a4c49"/>
  <rect x="70" y="119" width="280" height="10" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="96" y="129" width="26" height="48" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="298" y="129" width="26" height="48" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <!-- Straight 6" pipe + strap to rafters -->
  <rect x="186" y="80" width="48" height="98" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="122" y1="154" x2="298" y2="154" stroke="#0b6154" stroke-width="2.8"/>
  <circle cx="122" cy="154" r="3" fill="#102e29"/>
  <circle cx="298" cy="154" r="3" fill="#102e29"/>

  <!-- Right-side labels cleanly in x=370..620 -->
  <line x1="268" y1="49" x2="364" y2="49" stroke="#5b736e" stroke-width="1"/>
  <text x="370" y="48" font-size="11" font-weight="700" fill="#102e29">6&quot; metal roof cap + bird screen</text>
  <text x="370" y="62" font-size="10.2" fill="#7a4206">Internal backdraft damper swings freely</text>

  <line x1="246" y1="86" x2="364" y2="86" stroke="#5b736e" stroke-width="1"/>
  <text x="370" y="89" font-size="10.8" font-weight="700" fill="#9e6416">Storm collar + sealant above cone</text>

  <line x1="282" y1="110" x2="364" y2="114" stroke="#5b736e" stroke-width="1"/>
  <text x="370" y="117" font-size="10.8" font-weight="700" fill="#9e6416">Flashing bonded to roof membrane</text>

  <line x1="325" y1="154" x2="364" y2="150" stroke="#5b736e" stroke-width="1"/>
  <text x="370" y="152" font-size="10.8" font-weight="700" fill="#0b6154">1-1/2&quot; hanger strap to side of rafters</text>
  <text x="370" y="166" font-size="10.2" fill="#354c48">Never drive screws upward into roof deck</text>
</svg>"""

    return """<svg viewBox="0 0 380 222" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Flat-roof flashing, storm collar, backdraft damper cap, and attic rafter strap detail">
  <text x="12" y="15" font-size="9.8" font-weight="700" fill="#143b35">Flat-Roof Flashing, Damper Cap &amp; Rafter Strap</text>

  <!-- Shifted left to cx=118 so right callouts at x=216..372 have zero overlap or clip -->
  <polygon points="70,56 166,56 151,34 85,34" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>
  <rect x="94" y="56" width="48" height="22" fill="#dfe9e7" stroke="#102e29" stroke-width="1.5"/>
  <line x1="99" y1="73" x2="116" y2="62" stroke="#b86b11" stroke-width="2.1"/>
  <line x1="137" y1="73" x2="120" y2="62" stroke="#b86b11" stroke-width="2.1"/>

  <!-- Storm collar + flashing cone -->
  <polygon points="88,86 148,86 142,78 94,78" fill="#f7deb6" stroke="#9e6416" stroke-width="1.4"/>
  <polygon points="62,110 174,110 144,88 92,88" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>

  <!-- Flat roof membrane + sheathing + rafters (x=18..204) -->
  <rect x="18" y="110" width="186" height="7" fill="#3a4c49"/>
  <rect x="18" y="117" width="186" height="10" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="32" y="127" width="22" height="54" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <rect x="176" y="127" width="22" height="54" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>

  <!-- Straight 6" pipe + strap to rafters -->
  <rect x="97" y="76" width="42" height="132" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="54" y1="156" x2="176" y2="156" stroke="#0b6154" stroke-width="2.6"/>
  <circle cx="54" cy="156" r="2.8" fill="#102e29"/>
  <circle cx="176" cy="156" r="2.8" fill="#102e29"/>

  <!-- Clean right-hand callouts at x=212..372 -->
  <line x1="168" y1="45" x2="208" y2="45" stroke="#5b736e" stroke-width="0.9"/>
  <text x="212" y="44" font-size="8.9" font-weight="700" fill="#102e29">Metal roof cap + screen</text>
  <text x="212" y="56" font-size="8.4" fill="#7a4206">Damper swings freely inside</text>

  <line x1="150" y1="83" x2="208" y2="83" stroke="#5b736e" stroke-width="0.9"/>
  <text x="212" y="86" font-size="8.8" font-weight="700" fill="#9e6416">Storm collar + sealant</text>

  <line x1="176" y1="108" x2="208" y2="112" stroke="#5b736e" stroke-width="0.9"/>
  <text x="212" y="114" font-size="8.8" font-weight="700" fill="#9e6416">Flashing matches membrane</text>

  <line x1="199" y1="156" x2="208" y2="156" stroke="#5b736e" stroke-width="0.9"/>
  <text x="212" y="155" font-size="8.8" font-weight="700" fill="#0b6154">1-1/2&quot; strap to rafters</text>
  <text x="212" y="167" font-size="8.4" fill="#354c48">Never screw into roof deck</text>
  <text x="212" y="185" font-size="8.4" fill="#354c48">UL 181 foil tape all seams</text>
</svg>"""


def svg_guided_step(step_no: int) -> str:
    """Full-width 640-unit viewBox diagrams for Guided Plan task sheets — crisp proportions, zero clipping."""
    if step_no == 1:
        return """<svg viewBox="0 0 640 185" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Plumb check from 33 inch hood collar through existing 6 inch ceiling hole">
  <rect x="8" y="6" width="624" height="173" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <line x1="44" y1="42" x2="410" y2="42" stroke="#102e29" stroke-width="2.5"/>
  <text x="48" y="31" font-size="11" font-weight="700" fill="#102e29">Kitchen ceiling 121-1/2&quot; above finished floor</text>
  <rect x="206" y="37" width="38" height="10" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8"/>
  <line x1="225" y1="47" x2="225" y2="117" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="225" cy="112" r="5" fill="#0b6154"/>
  <polygon points="155,142 295,142 252,118 198,118" fill="#cfd8de" stroke="#102e29" stroke-width="1.8"/>
  <text x="225" y="136" text-anchor="middle" font-size="10.4" font-weight="700" fill="#102e29">Zephyr 30&quot; Hood (67&quot; planned)</text>

  <!-- 1-gang HD-1 box offset 2-1/4" north -->
  <rect x="242" y="88" width="14" height="18" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>

  <!-- Tape from South 0" to 33" centerline -->
  <line x1="65" y1="163" x2="225" y2="163" stroke="#143b35" stroke-width="1.8"/>
  <line x1="65" y1="156" x2="65" y2="170" stroke="#143b35" stroke-width="2"/>
  <line x1="225" y1="156" x2="225" y2="170" stroke="#143b35" stroke-width="2"/>
  <text x="145" y="157" text-anchor="middle" font-size="10.1" font-weight="800" fill="#143b35">33&quot; from south corner (0&quot;)</text>

  <!-- Right-hand callouts cleanly inside x=420..620 -->
  <line x1="246" y1="44" x2="416" y2="54" stroke="#5b736e" stroke-width="1"/>
  <text x="422" y="56" font-size="11" font-weight="700" fill="#7a4206">Existing 6&quot; ceiling hole</text>
  <text x="422" y="70" font-size="10.2" fill="#354c48">Drop plumb bob straight to 6&quot; collar</text>

  <line x1="258" y1="97" x2="416" y2="104" stroke="#5b736e" stroke-width="1"/>
  <text x="422" y="106" font-size="10.8" font-weight="700" fill="#166944">1-gang box at 35-1/4&quot; (83&quot; to 86&quot;)</text>
  <text x="422" y="120" font-size="10.2" fill="#354c48">Set 1&quot; proud; hidden inside 8-5/8&quot; cover</text>
</svg>"""
    if step_no == 2:
        return svg_flat_roof_flashing_detail(wide=True)
    if step_no == 3:
        return """<svg viewBox="0 0 640 186" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three 5-foot 6 inch rigid pipe sticks joined straight vertically across 66 inch attic">
  <rect x="8" y="6" width="624" height="174" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <line x1="48" y1="36" x2="336" y2="36" stroke="#102e29" stroke-width="2.4"/>
  <text x="52" y="28" font-size="10.8" font-weight="700" fill="#102e29">Flat roof deck</text>
  <line x1="48" y1="122" x2="336" y2="122" stroke="#102e29" stroke-width="2.0"/>
  <text x="64" y="78" font-size="11" font-weight="700" fill="#143b35">66&quot; clear attic cavity</text>
  <text x="64" y="93" font-size="10.2" fill="#354c48">(5 ft 6 in recorded height)</text>

  <!-- Vertical 6" pipe across 3 sticks -->
  <rect x="224" y="24" width="36" height="142" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="221" y1="66" x2="263" y2="66" stroke="#b86b11" stroke-width="2.6"/>
  <line x1="221" y1="114" x2="263" y2="114" stroke="#b86b11" stroke-width="2.6"/>

  <!-- Right-hand labels in x=356..620 -->
  <line x1="262" y1="48" x2="350" y2="48" stroke="#5b736e" stroke-width="1"/>
  <text x="356" y="51" font-size="11" font-weight="700" fill="#0b6154">Stick 3: 5-ft pipe trimmed straight</text>

  <line x1="264" y1="66" x2="350" y2="74" stroke="#5b736e" stroke-width="1"/>
  <text x="356" y="77" font-size="10.4" font-weight="700" fill="#7a4206">6&quot; coupling + three 1/2&quot; screws + foil tape</text>

  <line x1="262" y1="94" x2="350" y2="102" stroke="#5b736e" stroke-width="1"/>
  <text x="356" y="105" font-size="11" font-weight="700" fill="#0b6154">Stick 2: full 5-ft 26-ga smooth pipe</text>

  <line x1="262" y1="146" x2="350" y2="140" stroke="#5b736e" stroke-width="1"/>
  <text x="356" y="141" font-size="11" font-weight="700" fill="#0b6154">Stick 1: seats on 77-3/4&quot; hood collar</text>
  <text x="356" y="156" font-size="10.2" fill="#5a3609">Keep collar screws clear of damper flaps</text>
</svg>"""
    return """<svg viewBox="0 0 640 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ceiling firestop collar and painted rectangular ceiling box above stainless chimney cover">
  <rect x="8" y="6" width="624" height="168" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <line x1="48" y1="46" x2="392" y2="46" stroke="#102e29" stroke-width="2.6"/>
  <text x="52" y="36" font-size="10.8" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot; AFF</text>

  <rect x="192" y="41" width="76" height="7" fill="#e05a47"/>
  <rect x="174" y="46" width="112" height="44" fill="#fef6e2" stroke="#9e6416" stroke-width="1.8"/>
  <rect x="186" y="90" width="88" height="68" fill="#e3e9ed" stroke="#2d3b42" stroke-width="1.6"/>
  <rect x="204" y="22" width="52" height="136" fill="none" stroke="#0b6154" stroke-width="1.6" stroke-dasharray="4 3"/>

  <text x="52" y="68" font-size="10.5" font-weight="700" fill="#a83223">Fireblock caulk +</text>
  <text x="52" y="82" font-size="10.5" font-weight="700" fill="#a83223">6&quot; metal trim ring</text>

  <line x1="288" y1="68" x2="398" y2="68" stroke="#5b736e" stroke-width="1"/>
  <text x="404" y="66" font-size="11" font-weight="700" fill="#9e6416">Painted rectangular ceiling box</text>
  <text x="404" y="81" font-size="10.2" fill="#354c48">Tape exact gap after hood height locks</text>
  <text x="404" y="95" font-size="10.2" fill="#354c48">(4-1/2&quot; to 11-1/2&quot; typical height)</text>

  <line x1="276" y1="126" x2="398" y2="126" stroke="#5b736e" stroke-width="1"/>
  <text x="404" y="129" font-size="10.8" font-weight="700" fill="#2d3b42">8-5/8&quot; by 7-1/2&quot; stainless cover</text>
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
      <div style="font-size:7.9pt;color:#3f5854;margin-top:2px">Rev {esc(d['revision'])} &middot; {esc(d['issue_date_human'])}</div>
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
          <td><strong>{esc(m['item'])}</strong><br><span style="color:#4a615d;font-size:7.5pt">{esc(m['spec'])}</span></td>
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

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Kitchen Hood Exhaust Exit — Builder Plan ({esc(d['revision'])})</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="screen-bar no-print">
    <div><strong>Unit 4 Kitchen — Isolated Hood Exhaust Exit Builder Plan ({esc(d['revision'])})</strong> &middot; Straight-up vertical roof run, no elbows</div>
    <div>
      <a href="./guided-en.html">Open Guided Plan</a>
      <a href="../kitchen-west-ks4/">Open West Wall Interactive Plan</a>
    </div>
  </div>

  <!-- SHEET HE-01 -->
  <section class="sheet" id="he-01">
    <div>
      {header_html(d, "HE-01", "1 / 5", "Straight-Up Roof Exhaust Section & Vertical Elevations", "Dedicated 6\" smooth rigid steel duct straight up through 121-1/2\" ceiling, 66\" attic, and flat roof cap", "Builder Plan")}
      <div class="hold-strip">
        <strong>Pre-cut hold before opening the flat roof:</strong> Check plumb alignment from the hood's 6&quot; top collar through the already-drilled 6&quot; ceiling hole up to the underside of the roof rafters, and identify the existing flat-roof membrane so the flashing matches watertight. Do not cut a second ceiling hole and do not tie into the old left-chase duct.
      </div>
      <div class="grid-2">
        <div class="svg-frame">
          {svg_full_vertical_section()}
          <div class="svg-cap">
            <span>Equal horizontal and vertical scale (not full size)</span>
            <span>Print ratio approx. 1/32&quot; per 1&quot;</span>
          </div>
        </div>
        <div>
          <div class="card">
            <h3>Vertical Dimension Chain (Floor to Roof Cap)</h3>
            <table class="sched">
              <thead><tr><th style="width:42%">Segment</th><th style="width:58%">Height / Span</th></tr></thead>
              <tbody>
                <tr><td>Finished floor reference</td><td>0&quot; (add 3/4&quot; provisional off bare subfloor; verify floor buildup)</td></tr>
                <tr><td>Cooktop height</td><td>36&quot; AFF (36-3/4&quot; off bare subfloor)</td></tr>
                <tr><td>Hood bottom height</td><td><strong>67&quot; AFF planned</strong> (66&quot; to 72&quot; allowed; 67-3/4&quot; subfloor)</td></tr>
                <tr><td>Hood 6&quot; top collar</td><td>77-3/4&quot; AFF at 67&quot; hood bottom (10-3/4&quot; canopy height)</td></tr>
                <tr><td>Kitchen pipe rise</td><td><strong>43-3/4&quot;</strong> up to 121-1/2&quot; ceiling (38-3/4&quot; at 72&quot; max hood)</td></tr>
                <tr><td>Ceiling joists + plaster</td><td><strong>9&quot; nominal</strong> (8&quot; to 10&quot;, verify in field)</td></tr>
                <tr><td><strong>Recorded clear attic</strong></td><td><strong>66&quot; (5 ft 6 in)</strong> clear cavity above ceiling joists</td></tr>
                <tr><td>Roof rafters + curb collar</td><td><strong>12&quot; nominal</strong> (10&quot; to 14&quot;, verify in field)</td></tr>
                <tr><td><strong>Total straight 6&quot; pipe</strong></td><td><strong>10-1/4 ft to 11-1/4 ft</strong> (130-3/4&quot; nominal) &middot; <strong>No elbows</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Appliances &amp; Maker Manuals</h3>
            <p style="margin:0 0 5px;font-size:8.1pt"><strong>Range Hood:</strong> {esc(h['model'])} ({esc(h['width_in'])} wide by {esc(h['depth_in'])} deep, {esc(h['airflow_cfm'])} CFM, 6&quot; vertical round outlet, 120 V, 415 W on Dining Subpanel circuit 7) &middot; <a href="{esc(h['install_manual_rel'])}">Installation Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a></p>
            <p style="margin:0;font-size:8.1pt"><strong>Gas Range:</strong> {esc(r['model'])} (30&quot; gas range, 1&quot; rear island trim; sets 30&quot; to 36&quot; hood clearance above 36&quot; cooktop) &middot; <a href="{esc(r['install_manual_rel'])}">Installation Manual</a></p>
          </div>
          <div class="card">
            <h3>Equivalent-Length Check (Maker Limit 100 ft)</h3>
            <p style="margin:0;font-size:8.2pt"><strong>11 ft</strong> straight 6&quot; smooth rigid pipe plus <strong>30 ft</strong> roof cap with no elbows gives <strong>41 equivalent ft</strong> (59 equivalent ft inside the 100 equivalent-ft maker ceiling).</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Equal horizontal and vertical scale; verify floor buildup, joist depth, and post-raise ceiling gap on site.", "1 / 5")}
  </section>

  <!-- SHEET HE-02 -->
  <section class="sheet" id="he-02">
    <div>
      {header_html(d, "HE-02", "2 / 5", "Chimney Shroud Cutaway, Attic Plumb Support & Roof Flashing", "Top-down clearance inside 8-5/8\" cover, 66\" attic joist strapping, and flat-roof damper cap assembly", "Builder Plan")}
      <div class="grid-equal">
        <div class="svg-frame">
          {svg_shroud_cutaway()}
          <div class="svg-cap"><span>Equal horizontal and vertical scale</span><span>Top-down section at 84&quot; AFF</span></div>
        </div>
        <div class="svg-frame">
          {svg_flat_roof_flashing_detail(wide=False)}
          <div class="svg-cap"><span>Section schematic</span><span>Flat/low-slope roof &amp; attic top</span></div>
        </div>
      </div>
      <div class="grid-equal" style="margin-top:8px">
        <div class="card">
          <h3>1. Chimney Shroud &amp; Circuit 7 Hardwire Fit</h3>
          <ul class="step-list" style="font-size:8.2pt">
            <li><strong>6&quot; duct position:</strong> Centered at 33&quot; north of the south step corner inside the 8-5/8&quot; wide by 7-1/2&quot; deep stainless cover (leaves 1-5/16&quot; side clearance and 3/4&quot; front/back clearance).</li>
            <li><strong>1-gang hardwire box:</strong> Recessed 2&quot; by 3&quot; metal box at 35-1/4&quot; from south (offset 2-1/4&quot; north of center), 83&quot; to 86&quot; AFF, set 1&quot; proud of studs for 1/2&quot; HardieBacker and tile. Never use a 4&quot; square box beside the pipe because 6&quot; plus 4&quot; exceeds the 8-5/8&quot; cover.</li>
            <li><strong>Damper screw guard:</strong> At the hood's 6&quot; top starting collar, place short 1/2&quot; sheet-metal screws where they cannot catch either internal damper flap; flip both flaps by hand to confirm full travel before taping.</li>
          </ul>
        </div>
        <div class="card">
          <h3>2. Attic Bracing &amp; Flat-Roof Weatherproofing</h3>
          <ul class="step-list" style="font-size:8.2pt">
            <li><strong>Plumb line before roof cut:</strong> Send a plumb line or laser straight up from the 33&quot; hood collar through the existing 6&quot; ceiling hole to the underside of the roof deck across the 66&quot; attic. Confirm the vertical path clears rafters, cables, and plumbing vents before cutting the roof opening.</li>
            <li><strong>Attic strapping:</strong> Wrap 1-1/2&quot; perforated galvanized hanger strap around the 6&quot; pipe and anchor with #10 by 1-1/2&quot; wood screws into the sides of ceiling joists and roof rafters. Never drive screws upward into the flat-roof sheathing or membrane.</li>
            <li><strong>Roof cap &amp; clearances:</strong> Flash a metal 6&quot; roof exhaust cap (with backdraft damper and bird screen, rated for 685 CFM) into the existing flat-roof membrane using a compatible curb or membrane flashing kit and storm collar. Keep at least 3 ft from property lines and operable openings, and at least 10 ft from mechanical air intakes.</li>
          </ul>
        </div>
      </div>
      <div class="card" style="margin-top:2px">
        <h3>3. Separation from Old Left-Chase Duct &amp; Ceiling Firestop</h3>
        <p style="margin:0;font-size:8.2pt">Keep the former kitchen duct inside the south/left framed chase completely disconnected from the new straight-up 6&quot; pipe. Trace the old duct's endpoints and document its diameter so it can be capped separately. At the 121-1/2&quot; kitchen ceiling penetration, seal the annular gap around the new 6&quot; rigid pipe with fireblock sealant and a 6&quot; sheet-metal trim collar before installing the painted rectangular ceiling box.</p>
      </div>
    </div>
    {footer_html(d, "Verify flat-roof membrane material and 3 ft / 10 ft exterior clearances on the roof before cutting the opening.", "2 / 5")}
  </section>

  <!-- SHEET HE-03 -->
  <section class="sheet" id="he-03">
    <div>
      {header_html(d, "HE-03", "3 / 5", "Materials & Buy-Quantity Schedule (66\" Attic Takeoff)", "Complete shopping list for the isolated straight-up 6\" hood exhaust exit", "Builder Plan")}
      <div class="card">
        <h3>Materials to Buy (Quantities Sized for 121-1/2&quot; Ceiling + 66&quot; Clear Attic Cavity)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:31%">Material &amp; Specification</th>
              <th style="width:22%">Net Required</th>
              <th style="width:20%">Buy Quantity</th>
              <th style="width:27%">Field &amp; Ordering Note</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Check flat-roof membrane type before purchasing the flashing kit; check on-hand screws and caulk before ordering.", "3 / 5")}
  </section>

  <!-- SHEET HE-04 -->
  <section class="sheet" id="he-04">
    <div>
      {header_html(d, "HE-04", "4 / 5", "On-Site Exclusions, Tools Required & Roof Clearances", "Items already owned or installed on site, installation tools, and exterior termination rules", "Builder Plan")}
      <div class="card">
        <h3>Already Owned or Installed on Site (Excluded from Buying — Verify Fit Only)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:32%">On-Site Item</th>
              <th style="width:28%">Recorded Site State</th>
              <th style="width:40%">Pre-Install Check</th>
            </tr>
          </thead>
          <tbody>
            {onsite_rows}
          </tbody>
        </table>
      </div>
      <div class="grid-equal" style="margin-top:6px">
        <div class="card">
          <h3>Tools Needed for This Job</h3>
          <ul class="step-list" style="font-size:8.2pt">
            <li><strong>Plumb bob or vertical cross-line laser:</strong> Transfer 33&quot; hood collar center straight through the existing 6&quot; ceiling hole to the roof deck.</li>
            <li><strong>Aviation tin snips &amp; 5-blade pipe crimper:</strong> Square-cut the third 5-ft 26-gauge duct stick and crimp cut ends cleanly.</li>
            <li><strong>Reciprocating / hole saw &amp; roofing trowel:</strong> Cut the single 6-1/4&quot; to 6-1/2&quot; roof deck opening and bed flat-roof flashing cement/membrane.</li>
            <li><strong>Impact driver with 1/4&quot; nut-driver bit:</strong> Drive #8 by 1/2&quot; self-tapping sheet-metal screws and #10 by 1-1/2&quot; wood framing screws.</li>
            <li><strong>Foil-tape squeegee, mastic brush &amp; caulk gun:</strong> Burnish UL 181 foil tape flat, coat seams with mastic, and apply fireblock &amp; roof sealant.</li>
            <li><strong>8-ft step ladder &amp; headlamp:</strong> Reach the 121-1/2&quot; kitchen ceiling and work safely across the 66&quot; attic joists.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Exterior Roof Cap &amp; Duct Rules</h3>
          <ul class="step-list" style="font-size:8.2pt">
            <li><strong>Property line &amp; window setback:</strong> Keep the roof exhaust cap at least 3 ft from property lines and at least 3 ft from operable windows, doors, or skylights.</li>
            <li><strong>Air-intake &amp; flue separation:</strong> Keep at least 10 ft from any mechanical outside-air intake (or at least 3 ft above an intake within 10 ft), and keep this dedicated kitchen exhaust completely independent of the attic furnace Type B flue and bathroom exhaust ducts.</li>
            <li><strong>Smooth rigid metal only:</strong> 26-gauge galvanized steel round pipe throughout; flex duct and plastic caps are prohibited on kitchen range exhaust.</li>
            <li><strong>Backdraft damper &amp; screen:</strong> Cap must include an integral gravity or spring backdraft damper and exterior bird/rodent screen (unlike clothes-dryer vents, kitchen hood caps keep their pest screen).</li>
            <li><strong>Water-shedding flat-roof detail:</strong> Lap upper membrane/flashing layers over lower layers in the direction of roof drainage so no water ponds against an unsealed seam.</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Verify on-hand rough-in hardware and lumber scrap before purchasing duplicate fasteners or cleats.", "4 / 5")}
  </section>

  <!-- SHEET HE-05 -->
  <section class="sheet" id="he-05">
    <div>
      {header_html(d, "HE-05", "5 / 5", "Step-by-Step Build Sequence, Field Checks & Open Items", "Execution order from plumb-line check through roof flashing, straight pipe install, test, and ceiling box", "Builder Plan")}
      <div class="card">
        <h3>Chronological Installation Sequence (7 Steps)</h3>
        <ol class="step-list" style="font-size:8.3pt">
          <li><strong>Confirm hood mounting height &amp; existing 6&quot; ceiling hole alignment:</strong> Verify finished-floor buildup thickness (3/4&quot; provisional), confirm final hood bottom height between 66&quot; and 72&quot; AFF (67&quot; planned, 30&quot; to 36&quot; above the 36&quot; Viking cooktop), and drop a plumb line from the existing 6&quot; ceiling hole directly onto the hood's 6&quot; top collar at 33&quot; from the south corner.</li>
          <li><strong>Inspect the 66&quot; attic path &amp; flat-roof surface:</strong> From the attic above the 6&quot; ceiling hole, shoot the vertical plumb mark onto the underside of the roof sheathing. Confirm clear framing passage, measure distance to property lines (at least 3 ft), windows/skylights (at least 3 ft), and air intakes (at least 10 ft), identify the flat-roof membrane type, and trace the separate old left-chase duct without connecting to it.</li>
          <li><strong>Cut the single roof opening &amp; flash the 6&quot; metal roof cap:</strong> Cut one clean round roof opening centered on the plumb mark during dry weather. Install the membrane-matched flat-roof curb or flashing base, set the 6&quot; metal roof exhaust cap with backdraft damper and bird screen, and seal the storm collar above the flashing cone.</li>
          <li><strong>Assemble the straight vertical 6&quot; rigid pipe (no elbows):</strong> Dry-fit and trim the three 5-ft sticks of 26-gauge 6&quot; smooth galvanized round pipe (10-1/4 ft to 11-1/4 ft net). Seat each slip joint 1-1/2&quot; deep, fasten with three #8 by 1/2&quot; self-tapping sheet-metal screws per joint (keeping screws clear of the hood's top damper blades), and seal every round and lengthwise seam airtight with UL 181 foil tape and UL 181 duct mastic.</li>
          <li><strong>Strap the vertical pipe in the attic &amp; firestop the ceiling:</strong> Brace the pipe at the ceiling joist level and near the roof rafters with 1-1/2&quot; galvanized hanger strap and #10 by 1-1/2&quot; wood screws into framing sides (never into the roof deck). Seal the 121-1/2&quot; ceiling gap around the pipe with fireblock sealant and the 6&quot; sheet-metal trim ring.</li>
          <li><strong>Water-test the roof flashing &amp; test all 3 blower speeds:</strong> Check the attic underside after a controlled water test or rain to verify a bone-dry roof seal. Once circuit 7 (15 A AFCI with breaker handle lock) is connected by the qualified installer, run low, medium, and high (685 CFM) to verify strong outdoor discharge at the roof cap and quiet damper closure when shut off.</li>
          <li><strong>Fit the painted rectangular ceiling box:</strong> Slide the 8-5/8&quot; by 7-1/2&quot; stainless chimney cover up, measure the exact post-raise gap below the 121-1/2&quot; ceiling (4-1/2&quot; to 11-1/2&quot; range), screw 2x2 wood cleats to ceiling framing, and install the primed and painted rectangular collar box neatly around the top of the stainless cover while keeping service access to the cover screws.</li>
        </ol>
      </div>
      <div class="grid-equal">
        <div class="card">
          <h3>Field Measurements Required Before Cutting</h3>
          <ul class="step-list" style="font-size:8.1pt">
            <li><strong>Plumb alignment:</strong> Center of existing 6&quot; ceiling hole vs. 33&quot; hood collar centerline and roof rafters above.</li>
            <li><strong>Exact vertical cut length:</strong> Top of hood collar to roof cap sleeve across ceiling joists, 66&quot; attic, and roof deck.</li>
            <li><strong>Flat-roof membrane type:</strong> Modified bitumen, built-up, or single-ply so flashing cement/boot matches.</li>
            <li><strong>Post-raise ceiling gap:</strong> Assembled stainless cover top to 121-1/2&quot; finished ceiling before cutting the 1x12 box.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Choices &amp; Coordination Notes</h3>
          <ul class="step-list" style="font-size:8.1pt">
            <li><strong>OPEN — Ceiling box paint color &amp; final height:</strong> Rectangular painted ceiling box is decided; exact height waits for final hood height lock, and paint shade matches owner's kitchen ceiling/wall selection.</li>
            <li><strong>OPEN — Old left-chase duct cap:</strong> Trace old duct and measure diameter first; cap separately after documenting.</li>
            <li><strong>Trade pointers:</strong> Circuit 7 wiring follows the Kitchen Electrical Plan (Part 4); tile behind the range follows the West Range Wall Plan.</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Staged for owner review; publish and generate Spanish edition only after owner approval.", "5 / 5")}
  </section>
</body>
</html>
"""


def build_guided_html(d: dict) -> str:
    h = d["appliances"]["hood"]
    r = d["appliances"]["range"]
    mat_rows = "\n".join(
        f"""<tr>
          <td>&#9744; <strong>{esc(m['item'])}</strong></td>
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
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Kitchen Hood Exhaust Exit — Guided Plan ({esc(d['revision'])})</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="screen-bar no-print">
    <div><strong>Unit 4 Kitchen — Isolated Hood Exhaust Exit Guided Plan ({esc(d['revision'])})</strong> &middot; Step-by-step field guide</div>
    <div>
      <a href="./builder-en.html">Open Builder Plan</a>
      <a href="../kitchen-west-ks4/">Open West Wall Interactive Plan</a>
    </div>
  </div>

  <!-- PAGE 1: PART 0 DESIGN INTRO & WHERE TO START -->
  <section class="sheet" id="g-part-0">
    <div>
      {header_html(d, "Part 0", "1 / 7", "How the Straight-Up Hood Vent Works & Where to Start", "One straight 6\" rigid metal pipe from the hood top straight out through the roof, with no elbows", "Guided Plan")}
      <div class="facing-cue">
        <strong>You are standing in the kitchen facing west (the range wall).</strong> The south step corner is 0&quot; on your left; the north wall corner is 66-1/4&quot; on your right. Every height is measured above the finished floor (add 3/4&quot; if measuring off the bare subfloor before flooring goes down).
      </div>
      <div class="grid-2">
        <div class="svg-frame">
          {svg_full_vertical_section()}
        </div>
        <div>
          <div class="card">
            <h3>The Design in Plain Words</h3>
            <p style="margin:0 0 5px;font-size:8.3pt">The 30&quot; Zephyr Savona hood sits centered 33&quot; from the south corner above the 30&quot; Viking gas range. Exhaust air leaves the 6&quot; round collar on top of the hood and goes <strong>straight up</strong> through the existing 6&quot; ceiling hole, straight across the <strong>66&quot; (5 ft 6 in) attic</strong>, and straight out through a flashed 6&quot; metal roof cap on the flat roof.</p>
            <p style="margin:0;font-size:8.3pt"><strong>Why straight up:</strong> With no elbows, the entire vertical pipe is only about 11 ft long (41 equivalent ft including the roof cap, out of 100 allowed), giving full 685 CFM airflow and quiet operation. The old duct in the left chase stays disconnected. A painted rectangular box closes the small gap at the ceiling above the stainless cover.</p>
          </div>
          <div class="card">
            <h3>Walk-In — Order of Work</h3>
            <ol class="step-list" style="font-size:8.3pt">
              <li><strong>Part 1:</strong> Check hood height (67&quot; planned) and drop a plumb line through the existing 6&quot; ceiling hole.</li>
              <li><strong>Part 2:</strong> Check the 66&quot; attic rafters and flat-roof membrane, cut one roof hole on the plumb mark, and flash the 6&quot; roof cap.</li>
              <li><strong>Part 3:</strong> Join and foil-tape the 3 five-foot sticks of 6&quot; rigid steel pipe straight up and strap them to attic framing.</li>
              <li><strong>Part 4:</strong> Firestop the ceiling gap, test for dryness and damper swing, and fit the painted ceiling box.</li>
            </ol>
          </div>
          <div class="card">
            <h3>Quick Buy List (Full Checklist on Page 6)</h3>
            <ul class="step-list" style="font-size:8.1pt">
              <li><strong>3 sticks</strong> of 6&quot; by 5-ft smooth rigid 26-ga galvanized pipe + <strong>2 couplings</strong></li>
              <li><strong>1 metal 6&quot; roof cap</strong> with backdraft damper &amp; screen + <strong>1 flat-roof flashing kit</strong> &amp; <strong>2 tubes roof sealant</strong></li>
              <li><strong>1 roll UL 181 foil tape</strong> + <strong>1 qt duct mastic</strong> + <strong>2 tubes fireblock caulk</strong></li>
              <li><strong>1 storm collar</strong> + <strong>1 ceiling trim ring</strong> + <strong>25-ft strap</strong> + <strong>1/2&quot; sheet-metal screws</strong> + <strong>1x12 pine &amp; 2x2 cleat</strong></li>
            </ul>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 0 overview — check roof membrane type before buying the flat-roof flashing kit.", "1 / 7")}
  </section>

  <!-- PAGE 2: PART 1 CHECK HOOD HEIGHT & PLUMB LINE -->
  <section class="sheet" id="g-part-1">
    <div>
      {header_html(d, "Part 1", "2 / 7", "Check Hood Height, 1-Gang Box & Ceiling Plumb Line", "Confirm the 33\" centerline and existing 6\" ceiling hole line up straight before touching the roof", "Guided Plan")}
      <div class="facing-cue">
        <strong>Facing west at the range wall:</strong> Hook your tape on the south step corner on your left (0&quot;).
      </div>
      <div class="svg-frame" style="margin-bottom:7px">
        {svg_guided_step(1)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Confirm hood bottom height is between 66&quot; and 72&quot; above finished floor</span></div>
        <div>Measure from the floor to the bottom edge of the Zephyr hood canopy. Target is <strong>67&quot; above finished floor</strong> (<strong>67-3/4&quot;</strong> off bare subfloor if 3/4&quot; flooring is not down yet), keeping 30&quot; to 36&quot; above the 36&quot; Viking cooktop. At 67&quot;, the hood's 6&quot; top duct collar sits at <strong>77-3/4&quot;</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Field tip:</strong> Mark both the 33&quot; centerline and the 8-5/8&quot; chimney cover edges (28-11/16&quot; and 37-5/16&quot; from south) in pencil on the wall framing.</div>
          <div class="g-watch"><strong>Watch out:</strong> Mounting below 66&quot; AFF violates the Viking range manual's 30&quot; minimum clearance above the burners.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Check the installed 1-gang hood box inside the cover outline</span></div>
        <div>Confirm the flush 2&quot; by 3&quot; metal hood box sits at <strong>35-1/4&quot; from the south corner</strong> (2-1/4&quot; north of center) between <strong>83&quot; and 86&quot; AFF</strong>, set 1&quot; proud of the studs so it finishes flush with 1/2&quot; HardieBacker plus tile and stays hidden inside the 8-5/8&quot; cover.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Drop a plumb bob through the existing 6&quot; ceiling hole</span></div>
        <div>The 6&quot; ceiling hole at 121-1/2&quot; is already drilled. Hang a plumb bob (or shine a vertical laser) straight through the center of that ceiling hole down to the hood's 6&quot; top collar, and straight up to the underside of the roof deck in the attic.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Check before Part 2:</strong> Plumb line hits the 33&quot; hood collar below and marks the exact spot on the roof deck above.</div>
          <div class="g-watch"><strong>Stop if blocked:</strong> Do not cut a second ceiling hole. If a roof rafter sits directly on the plumb mark, ask the owner before shifting anything.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 1 — make no roof cuts until the plumb mark is verified from both below and inside the attic.", "2 / 7")}
  </section>

  <!-- PAGE 3: PART 2 ATTIC CHECK & FLAT-ROOF CAP FLASHING -->
  <section class="sheet" id="g-part-2">
    <div>
      {header_html(d, "Part 2", "3 / 7", "Check the 66\" Attic Path & Flash the 6\" Flat-Roof Cap", "Verify roof clearances and membrane type, cut one clean roof opening, and seal the damper cap watertight", "Guided Plan")}
      <div class="facing-cue">
        <strong>In the 66&quot; attic and up on the flat roof directly over the kitchen west wall:</strong> Work only in dry weather.
      </div>
      <div class="svg-frame" style="margin-bottom:7px">
        {svg_guided_step(2)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Verify roof clearances and flat-roof membrane type before cutting</span></div>
        <div>Drill a tiny locator pilot pin straight up at the attic plumb mark if needed, then measure on the roof: keep the cap at least <strong>3 ft from property lines</strong>, at least <strong>3 ft from operable windows or skylights</strong>, and at least <strong>10 ft from any mechanical air intake</strong>. Confirm the existing flat-roof membrane surface so your flashing kit and sealant match it.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Old duct stays separate:</strong> Note where the old left-chase duct goes and measure its diameter for a future cap, leaving it disconnected.</div>
          <div class="g-watch"><strong>Watch out:</strong> Never use a pitched-shingle roof jack alone on a flat roof; flat roofs need a membrane-bonded flashing base or curb so ponded water cannot creep under.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Cut the single round roof hole and bond the flat-roof flashing</span></div>
        <div>Cut a clean 6-1/4&quot; to 6-1/2&quot; round opening centered on the plumb mark between the roof rafters (never cut a structural roof rafter). Clean the roof membrane around the hole, bed and bond the flat-roof flashing base into compatible roofing sealant/membrane layers so water sheds smoothly past the opening.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Set the 6&quot; metal roof cap with backdraft damper &amp; storm collar</span></div>
        <div>Mount the 6&quot; heavy-metal roof exhaust cap (rated for 685 CFM, with built-in backdraft damper and bird screen), slide the 6&quot; storm collar snug down above the flashing cone, and seal the top lip of the storm collar with exterior roofing sealant. Check by hand that the cap's internal damper swings open effortlessly.</div>
      </div>
    </div>
    {footer_html(d, "Part 2 — verify dry weather and membrane compatibility before opening the flat roof.", "3 / 7")}
  </section>

  <!-- PAGE 4: PART 3 ASSEMBLE & STRAP STRAIGHT 6" PIPE -->
  <section class="sheet" id="g-part-3">
    <div>
      {header_html(d, "Part 3", "4 / 7", "Run & Strap the Straight 6\" Rigid Pipe (No Elbows)", "Join the three 5-ft sticks of 26-gauge smooth galvanized pipe straight from the hood collar into the roof cap", "Guided Plan")}
      <div class="facing-cue">
        <strong>Between the kitchen ladder and the 66&quot; attic:</strong> Two people make feeding the straight pipe effortless — one guiding at the hood collar below, one receiving in the attic above.
      </div>
      <div class="svg-frame" style="margin-bottom:7px">
        {svg_guided_step(3)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Measure exact straight length and cut the third 5-ft stick</span></div>
        <div>Measure straight from the top of the Zephyr hood's 6&quot; starting collar (77-3/4&quot; AFF at 67&quot; hood bottom) through the 121-1/2&quot; ceiling, across the <strong>66&quot; attic</strong>, and into the roof cap sleeve. Total net pipe is <strong>10-1/4 ft to 11-1/4 ft</strong>. Snap the lengthwise lock seams closed on three 5-ft sticks of 26-gauge 6&quot; smooth galvanized pipe and trim the top stick square with tin snips.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Fasten joints with short 1/2&quot; screws and seal with UL 181 foil tape + mastic</span></div>
        <div>Seat each pipe joint and 6&quot; crimped coupling a full 1-1/2&quot; deep. Drive three <strong>#8 by 1/2&quot; self-tapping sheet-metal screws</strong> per joint, then seal every round joint and every lengthwise snap-lock seam airtight with <strong>UL 181 rigid aluminum foil tape</strong> and a brush coat of <strong>UL 181 duct mastic</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Damper check at hood collar:</strong> Before taping the bottom joint onto the hood collar, reach in or look through to verify your 1/2&quot; screws do not block the two internal damper flaps.</div>
          <div class="g-watch"><strong>Never use cloth tape or flex duct:</strong> Cloth tape dries out and peels; corrugated flex traps grease and cuts airflow in half.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Strap the vertical pipe to attic joists and rafters</span></div>
        <div>In the 66&quot; attic, wrap <strong>1-1/2&quot; galvanized hanger strap</strong> snugly around the pipe at the ceiling joists and near the roof rafters, anchoring into the wood framing sides with <strong>#10 by 1-1/2&quot; wood screws</strong> so the hood canopy carries none of the upper pipe weight. <strong>Never drive any screw upward into the roof deck.</strong></div>
      </div>
    </div>
    {footer_html(d, "Part 3 — support pipe weight on joists and rafters; keep every screw out of the roof deck and damper blades.", "4 / 7")}
  </section>

  <!-- PAGE 5: PART 4 CEILING SEAL, TEST & PAINTED CEILING BOX -->
  <section class="sheet" id="g-part-4">
    <div>
      {header_html(d, "Part 4", "5 / 7", "Firestop the Ceiling, Test Airflow & Fit the Painted Ceiling Box", "Seal the 121-1/2\" ceiling ring, verify a watertight roof seal and full 685 CFM exhaust, then close the top cover gap", "Guided Plan")}
      <div class="facing-cue">
        <strong>At the top of the west range wall (110&quot; to 121-1/2&quot; above finished floor):</strong> Do not close the top box until the roof seal and fan damper pass their live check.
      </div>
      <div class="svg-frame" style="margin-bottom:7px">
        {svg_guided_step(4)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Seal the 121-1/2&quot; ceiling penetration around the 6&quot; pipe</span></div>
        <div>Fill the gap between the 6&quot; rigid steel pipe and the ceiling plaster/framing with <strong>fireblock sealant</strong> and fit the <strong>6&quot; sheet-metal ceiling trim collar</strong> so attic dust and air cannot draft into the chimney cover.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Check roof dryness and test all 3 hood speeds</span></div>
        <div>Inspect the underside of the roof flashing from the attic after a hose water test or rain to confirm the framing stays completely dry. Once circuit 7 (white 14/2 on the 15 A AFCI breaker with handle lock) is connected into the hood's top wiring box, run speeds 1, 2, and 3: confirm crisp airflow out the roof cap and listen for both dampers dropping shut cleanly when turned off.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Measure the post-raise gap and fit the painted rectangular ceiling box</span></div>
        <div>Slide the upper 8-5/8&quot; by 7-1/2&quot; stainless chimney cover up and measure the exact remaining gap to the 121-1/2&quot; finished ceiling (typically <strong>4-1/2&quot; to 11-1/2&quot;</strong> depending on final hood height). Screw 2x2 wood cleats to ceiling framing around the cover footprint, build a square 4-sided collar from <strong>1x12 primed solid pine</strong> sized neatly around the cover, prime and paint it (ask the owner for the paint color first), and attach with finish screws/brads so the stainless cover can still be serviced if ever needed.</div>
      </div>
    </div>
    {footer_html(d, "Part 4 — test water tightness and damper travel before closing the painted ceiling box.", "5 / 7")}
  </section>

  <!-- PAGE 6: PART 5 COMPLETE SHOPPING CHECKLIST -->
  <section class="sheet" id="g-part-5">
    <div>
      {header_html(d, "Part 5", "6 / 7", "Complete Shopping Checklist (Hood Exhaust Exit)", "Everything to buy for the straight-up 6\" roof vent across the 121-1/2\" ceiling and 66\" attic", "Guided Plan")}
      <div class="card">
        <h3>Materials to Buy &amp; Exact Quantities</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:36%">Item to Buy</th>
              <th style="width:24%">Buy Quantity</th>
              <th style="width:40%">Why / Ordering Check</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Part 5 — confirm flat-roof membrane type before purchasing the roof flashing kit.", "6 / 7")}
  </section>

  <!-- PAGE 7: PART 6 ON-SITE ITEMS, FIELD DECISIONS, OPEN CHOICES & MANUALS -->
  <section class="sheet" id="g-part-6">
    <div>
      {header_html(d, "Part 6", "7 / 7", "On-Site Items, Field Decisions, Open Choices & Manuals", "What is already on site, allowed field ranges, open owner decisions, and appliance manuals", "Guided Plan")}
      <div class="card">
        <h3>Already on Site (Do Not Re-Buy — Check Fit Only)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:32%">Item</th>
              <th style="width:28%">Current State</th>
              <th style="width:40%">Check Before Install</th>
            </tr>
          </thead>
          <tbody>
            {onsite_rows}
          </tbody>
        </table>
      </div>
      <div class="grid-equal" style="margin-top:6px">
        <div class="card">
          <h3>Field Decisions &amp; Allowed Ranges</h3>
          <ul class="step-list" style="font-size:8.1pt">
            <li><strong>Hood bottom height:</strong> 66&quot; to 72&quot; AFF (30&quot; to 36&quot; above 36&quot; Viking cooktop; planned start 67&quot; AFF, add 3/4&quot; off bare subfloor until real flooring is measured).</li>
            <li><strong>Exact top-stick cut length:</strong> Measure collar-to-cap once roof cap is set (10-1/4 ft to 11-1/4 ft across ceiling, 66&quot; attic, and roof deck; 41 of 100 equivalent ft).</li>
            <li><strong>Flat-roof flashing match:</strong> Match flashing base and sealant to the actual roof membrane found on site; keep cap at least 3 ft from lot lines/windows and 10 ft from air intakes.</li>
            <li><strong>Ceiling box height:</strong> Cut 1x12 pine only after taping the real cover-to-ceiling gap (4-1/2&quot; to 11-1/2&quot; range).</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Owner Choices &amp; Manuals</h3>
          <ul class="step-list" style="font-size:8.1pt">
            <li><strong>Ask owner before painting ceiling box:</strong> Exact white/ceiling paint shade and sheen for the rectangular ceiling box.</li>
            <li><strong>Old left-chase duct closure:</strong> After tracing and measuring old duct diameter, confirm cap method before sealing chase.</li>
            <li><strong>Hood Manual:</strong> {esc(h['model'])} &middot; <a href="{esc(h['install_manual_rel'])}">Installation Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a></li>
            <li><strong>Range Manual:</strong> {esc(r['model'])} &middot; <a href="{esc(r['install_manual_rel'])}">Installation Manual</a></li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 6 — staged English edition; Spanish edition builds from this source upon owner publish approval.", "7 / 7")}
  </section>
</body>
</html>
"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    b_path = PLAN_DIR / "builder-en.html"
    g_path = PLAN_DIR / "guided-en.html"
    b_path.write_text(build_builder_html(data), encoding="utf-8")
    g_path.write_text(build_guided_html(data), encoding="utf-8")
    print(f"Wrote {b_path} ({b_path.stat().st_size} bytes)")
    print(f"Wrote {g_path} ({g_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
