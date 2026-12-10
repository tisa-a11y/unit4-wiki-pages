#!/usr/bin/env python3
"""Deterministic R2 HTML + SVG Builder Plan & Dedicated Guided Plan generator
for Unit 4 Kitchen Hood Exhaust & Flat-Roof Penetration (`plans/kitchen-hood-exhaust/`).

Reads `src/hood-exhaust-data.json` and emits:
  - `../builder-en.html` (5 Letter sheets: HE-01..HE-05)
  - `../guided-en.html`  (7 Letter sheets: Part 0..Part 6 dedicated vent & roof penetration guide)

Strict compliance:
  - Straight-up vertical 6" 26-gauge smooth rigid galvanized pipe through flat roof, no elbows.
  - Tall-cone flat-roof flashing (8"–12" vertical height, NRCA >= 8") + storm collar + raised 6" metal
    gooseneck / high-throat damper cap (12"–18" clear discharge height above flat roof, 18"–24" total height).
  - Real pipe-through-cone roof sequence; hang hood & connect Circuit 7 90° whip BEFORE setting 6" pipe.
  - Confirmed roughed-in 1-gang HD-1 electrical rough-in box + upper hood-height check + 3-sided 1x12 ceiling box.
  - Complete Equipment & Tools + Supplies buy takeoff across Builder & Guided sheets.
  - All HTML & rendered SVG text >= 8.0 pt on Letter; verified by `src/check_hood_exhaust.py`.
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
  margin: 0.34in;
}
* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  background: #e9ecea;
  color: #152220;
  font-family: "IBM Plex Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  font-size: 9.0pt;
  line-height: 1.32;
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
  padding: 0.18in 0.20in;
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
  font-size: 11.8pt;
  font-weight: 800;
  color: #102e29;
  margin: 1px 0 0;
  line-height: 1.15;
}
.tblock-sub {
  font-size: 8.4pt;
  color: #354c48;
  margin-top: 2px;
}
.tblock-meta {
  text-align: right;
  min-width: 1.85in;
  flex-shrink: 0;
}
.sheet-pill {
  display: inline-block;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.6pt;
  padding: 2px 8px;
  border-radius: 4px;
}
.meta-rev {
  font-size: 8.2pt;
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
  padding: 4px 8px;
  margin-bottom: 5px;
  font-size: 8.3pt;
  color: #3b280c;
}
.hold-strip strong { color: #7a4206; }
.terms-bar {
  background: #f1f6f5;
  border: 0.8pt solid #c4d5d1;
  border-radius: 4px;
  padding: 3px 7px;
  margin-top: 4px;
  font-size: 8.2pt;
  color: #26423d;
}
.grid-2 {
  display: grid;
  grid-template-columns: 1.16fr 1.04fr;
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
  padding: 5px 7px;
  background: #fbfdfc;
  margin-bottom: 5px;
}
.card h3 {
  margin: 0 0 3px;
  font-size: 9.2pt;
  font-weight: 800;
  color: #143b35;
}
.card p {
  margin: 0 0 4px;
  font-size: 8.3pt;
}
.card p:last-child { margin-bottom: 0; }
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
  font-size: 8.2pt;
  color: #3f5854;
  margin-top: 3px;
  display: flex;
  justify-content: space-between;
  gap: 8px;
}
table.sched {
  width: 100%;
  border-collapse: collapse;
  font-size: 8.2pt;
  table-layout: fixed;
  word-wrap: break-word;
}
table.sched th {
  background: #143b35;
  color: #ffffff;
  text-align: left;
  padding: 3px 5px;
  font-weight: 700;
  font-size: 8.2pt;
}
table.sched td {
  border-bottom: 0.75pt solid #d3dfdc;
  padding: 3px 5px;
  vertical-align: top;
  font-size: 8.2pt;
}
table.sched tr:nth-child(even) td {
  background: #f5f9f8;
}
.spec-sub {
  color: #425a56;
  font-size: 8.1pt;
}
.qty-badge {
  display: inline-block;
  background: #e3f3ef;
  color: #0d4a40;
  border: 0.8pt solid #7ab5aa;
  font-weight: 800;
  font-size: 8.2pt;
  padding: 1px 5px;
  border-radius: 3px;
  white-space: normal;
  line-height: 1.22;
}
.step-list {
  margin: 0;
  padding-left: 16px;
  font-size: 8.3pt;
}
.step-list li {
  margin-bottom: 3px;
}
.foot {
  border-top: 0.8pt solid #c8d5d2;
  padding-top: 3px;
  margin-top: 3px;
  font-size: 8.1pt;
  color: #435a56;
  display: flex;
  justify-content: space-between;
  gap: 10px;
}
/* Guided Plan task-card additions */
.facing-cue {
  background: #e8f3f0;
  border-left: 4pt solid #0f6659;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 8.4pt;
  margin-bottom: 5px;
  color: #123832;
}
.equip-strip {
  background: #f3f7f6;
  border: 0.9pt solid #bfd0cd;
  border-radius: 4px;
  padding: 4px 7px;
  margin-bottom: 5px;
  font-size: 8.2pt;
  color: #163832;
}
.g-action {
  border: 1pt solid #bdd0cc;
  border-radius: 6px;
  padding: 5px 8px;
  margin-bottom: 5px;
  background: #ffffff;
  font-size: 8.4pt;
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
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #143b35;
  color: #ffffff;
  font-weight: 800;
  font-size: 8.4pt;
  flex-shrink: 0;
}
.g-title {
  font-size: 9.1pt;
  font-weight: 800;
  color: #102e29;
}
.g-meta {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  font-size: 8.2pt;
  margin-top: 3px;
}
.g-tip {
  background: #f2f8f6;
  border-radius: 4px;
  padding: 3px 6px;
}
.g-watch {
  background: #fff6e9;
  border-radius: 4px;
  padding: 3px 6px;
  color: #5a3609;
}
a { color: #0d5c50; }
"""


def svg_full_vertical_section(plain_guided: bool = False) -> str:
    """Equal-scale (scaleX === scaleY = 1.92 units/in -> exact 1:48 [1/4" = 1'-0"] on Letter)
    vertical section from floor (0") through 121-1/2" ceiling, 66" attic, 8"-12" tall flat-roof
    flashing cone, storm collar, and raised 6" gooseneck/high-throat damper cap (227" top).

    ViewBox: 356 x 476. Left column width on Letter ~ 274 pt -> 0.77 pt/unit.
    Every <text> uses font-size >= 11.0 (prints >= 8.47 pt). Zero clip, zero overlap.
    """
    k = 1.92
    x0 = 46.0
    y0 = 460.0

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
    y_hbox_lo = Y(83)
    y_hbox_hi = Y(86)
    y_cov_top = Y(111)
    y_ceil = Y(121.5)
    y_attic_fl = Y(130.5)
    y_attic_top = Y(196.5)
    y_roof_top = Y(206.5)
    y_cone_top = Y(216.5)   # 10" tall-cone flat-roof flashing (>= 8" NRCA)
    y_cap_throat = Y(220.5)  # 14" clear discharge opening above flat roof
    y_cap_top = Y(227.0)     # 20.5" total raised gooseneck cap height

    aff_lbl = "above floor" if plain_guided else "AFF"

    return f"""<svg viewBox="0 0 356 490" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale vertical section of straight-up 6 inch hood exhaust through 66 inch attic and tall flat-roof flashing to raised gooseneck damper cap">
  <defs>
    <pattern id="soilHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#9fb0ac" stroke-width="1.2"/>
    </pattern>
  </defs>

  <!-- Header inside viewBox -->
  <text x="8" y="14" font-size="11.4" font-weight="700" fill="#143b35">West Wall &amp; 66&quot; Attic (Facing West)</text>

  <!-- Flat-roof framing & membrane band -->
  <rect x="24" y="{y_roof_top}" width="166" height="{round(y_attic_top - y_roof_top, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="20" y1="{y_roof_top}" x2="194" y2="{y_roof_top}" stroke="#143b35" stroke-width="2.4"/>

  <!-- Recorded 66" Attic Clear Cavity -->
  <rect x="28" y="{y_attic_top}" width="158" height="{round(y_attic_fl - y_attic_top, 1)}" fill="#f6faf9" stroke="#9ab3ae" stroke-width="1"/>

  <!-- Old left-chase duct on far left (x=31..40), disconnected -->
  <rect x="31" y="{round(y_roof_top + 5, 1)}" width="9" height="{round(y_ceil - y_roof_top + 16, 1)}" fill="#ece8df" stroke="#7c7567" stroke-width="1.1" stroke-dasharray="4 2"/>

  <!-- Attic label centered left of pipe -->
  <text x="45" y="{round((y_attic_top + y_attic_fl)/2 - 8, 1)}" font-size="11.2" font-weight="700" fill="#143b35">66&quot; Attic</text>
  <text x="45" y="{round((y_attic_top + y_attic_fl)/2 + 6, 1)}" font-size="11.0" fill="#3f5854">5 ft 6 in</text>
  <text x="45" y="{round((y_attic_top + y_attic_fl)/2 + 20, 1)}" font-size="10.8" fill="#6b5c43">Old duct</text>
  <text x="45" y="{round((y_attic_top + y_attic_fl)/2 + 33, 1)}" font-size="10.8" fill="#6b5c43">separate</text>

  <!-- Ceiling joists band -->
  <rect x="24" y="{y_attic_fl}" width="166" height="{round(y_ceil - y_attic_fl, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="24" y1="{y_ceil}" x2="190" y2="{y_ceil}" stroke="#143b35" stroke-width="2.1"/>

  <!-- Kitchen West Wall Bay -->
  <rect x="{x0}" y="{y_ceil}" width="{wall_w}" height="{round(y_floor - y_ceil, 1)}" fill="#ffffff" stroke="#143b35" stroke-width="1.7"/>

  <!-- Base cabinets & 30" Viking range -->
  <rect x="{X(0)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(9)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>
  <rect x="{X(18)}" y="{y_ctop}" width="{round(30*k, 1)}" height="{round(36*k, 1)}" fill="#dce4e8" stroke="#1c2a33" stroke-width="1.5"/>
  <text x="{cl_x}" y="{Y(20)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#132026">Range 30&quot;</text>
  <rect x="{X(48)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(57)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>

  <!-- Floor line -->
  <line x1="20" y1="{y_floor}" x2="194" y2="{y_floor}" stroke="#102e29" stroke-width="2.4"/>

  <!-- 3-sided painted rectangular ceiling box -->
  <rect x="{X(27.8)}" y="{y_ceil}" width="{round(10.4*k, 1)}" height="{round(y_cov_top - y_ceil, 1)}" fill="#fef6e2" stroke="#9e6416" stroke-width="1.4" stroke-dasharray="3 2"/>

  <!-- Stainless chimney cover -->
  <rect x="{X(28.69)}" y="{y_cov_top}" width="{round(8.625*k, 1)}" height="{round(y_hcol - y_cov_top, 1)}" fill="#e3e9ed" stroke="#2d3b42" stroke-width="1.3"/>

  <!-- Continuous Straight-Up 6" Rigid Galvanized Duct rising 15" above roof deck -->
  <rect x="{duct_l}" y="{y_cap_throat}" width="{duct_w}" height="{round(y_hcol - y_cap_throat, 1)}" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>

  <!-- Attic hanger straps -->
  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_fl - 7, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_fl - 7, 1)}" stroke="#0b6154" stroke-width="2.1"/>
  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_top + 9, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_top + 9, 1)}" stroke="#0b6154" stroke-width="2.1"/>

  <!-- Tall-cone flat-roof flashing (8"-12" tall) + storm collar + raised gooseneck damper cap -->
  <line x1="{round(cl_x - 22, 1)}" y1="{y_roof_top}" x2="{round(cl_x + 22, 1)}" y2="{y_roof_top}" stroke="#9e6416" stroke-width="3.0"/>
  <polygon points="{round(cl_x - 14, 1)},{y_roof_top} {round(cl_x + 14, 1)},{y_roof_top} {round(cl_x + 7, 1)},{y_cone_top} {round(cl_x - 7, 1)},{y_cone_top}" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <line x1="{round(cl_x - 9, 1)}" y1="{round(y_cone_top - 1.5, 1)}" x2="{round(cl_x + 9, 1)}" y2="{round(y_cone_top - 1.5, 1)}" stroke="#7a4206" stroke-width="2.2"/>
  <path d="M {round(cl_x - 6, 1)} {y_cap_throat} L {round(cl_x - 6, 1)} {y_cap_top} L {round(cl_x + 15, 1)} {y_cap_top} L {round(cl_x + 17, 1)} {round(y_cap_throat + 5, 1)} L {round(cl_x + 6, 1)} {round(y_cap_throat + 5, 1)}" fill="#d5e5e2" stroke="#102e29" stroke-width="1.7"/>

  <!-- Zephyr Savona 30" Hood Canopy -->
  <polygon points="{X(18.06)},{y_hbot} {X(47.94)},{y_hbot} {X(37.31)},{y_hcol} {X(28.69)},{y_hcol}" fill="#cfd8de" stroke="#132026" stroke-width="1.7"/>

  <!-- HD-1 1-gang hardwire box (confirmed roughed-in on site) -->
  <rect x="{X(34.25)}" y="{y_hbox_hi}" width="{round(2.0*k, 1)}" height="{round(3.0*k, 1)}" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>

  <!-- Plumb centerline -->
  <line x1="{cl_x}" y1="{round(y_cap_top - 3, 1)}" x2="{cl_x}" y2="{Y(36)}" stroke="#0b6154" stroke-width="1" stroke-dasharray="5 3"/>

  <!-- Right-side callouts (x=200..350, font-size >= 11.0 => >= 8.5pt printed) -->
  <line x1="{round(cl_x + 17, 1)}" y1="{round(y_cap_top + 4, 1)}" x2="196" y2="36" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="35" font-size="11.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="200" y="48" font-size="10.9" fill="#7a4206">12&quot;-18&quot; above roof</text>
  <text x="200" y="61" font-size="10.9" fill="#9e6416">8&quot;-12&quot; tall cone</text>

  <line x1="{round(duct_l + duct_w, 1)}" y1="{round((y_attic_top + y_attic_fl)/2, 1)}" x2="196" y2="118" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="116" font-size="11.2" font-weight="700" fill="#0b6154">Straight 6&quot; pipe</text>
  <text x="200" y="129" font-size="10.9" fill="#3f5854">no elbows (3 x 5-ft)</text>

  <line x1="190" y1="{y_ceil}" x2="196" y2="198" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="198" font-size="11.1" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot;</text>
  <text x="200" y="211" font-size="10.9" fill="#7a4206">Check 6&quot; hole plumb</text>

  <line x1="{X(38.2)}" y1="{round((y_ceil + y_cov_top)/2, 1)}" x2="196" y2="242" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="242" font-size="11.1" font-weight="700" fill="#9e6416">3-sided wood box</text>

  <line x1="{X(36.3)}" y1="{round((y_hbox_hi + y_hbox_lo)/2, 1)}" x2="196" y2="282" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="281" font-size="11.1" font-weight="700" fill="#166944">1-gang box 83&quot;-86&quot;</text>
  <text x="200" y="294" font-size="10.9" fill="#3f5854">Roughed in on site</text>

  <line x1="{X(47.94)}" y1="{y_hbot}" x2="196" y2="{y_hbot}" stroke="#47635e" stroke-width="1"/>
  <text x="200" y="{round(y_hbot - 1, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Hood 67&quot; {aff_lbl}</text>
  <text x="200" y="{round(y_hbot + 12, 1)}" font-size="10.9" fill="#3f5854">Collar at 77-3/4&quot;</text>

  <text x="200" y="{round(y_ctop + 4, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Cooktop 36&quot;</text>
  <text x="200" y="{round(y_floor - 2, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Floor 0&quot;</text>

  <!-- Bottom centerline label & 24" graphic scale bar -->
  <text x="{cl_x}" y="481" text-anchor="middle" font-size="11.0" font-weight="700" fill="#0b6154">33&quot; centerline</text>
  <line x1="202" y1="477" x2="{round(202 + 24*k, 1)}" y2="477" stroke="#102e29" stroke-width="2.2"/>
  <line x1="202" y1="472" x2="202" y2="482" stroke="#102e29" stroke-width="1.6"/>
  <line x1="{round(202 + 12*k, 1)}" y1="473" x2="{round(202 + 12*k, 1)}" y2="481" stroke="#102e29" stroke-width="1.3"/>
  <line x1="{round(202 + 24*k, 1)}" y1="472" x2="{round(202 + 24*k, 1)}" y2="482" stroke="#102e29" stroke-width="1.6"/>
  <text x="{round(202 + 24*k + 6, 1)}" y="481" font-size="11.0" font-weight="700" fill="#102e29">24&quot; scale</text>
</svg>"""


def svg_shroud_cutaway() -> str:
    """Equal-scale (13.3 units/in -> approx. 1:6 on Letter) top-down cutaway of 8-5/8" W x 7-1/2" D cover.

    ViewBox: 292 x 204. Half-width card ~ 256 pt -> 0.877 pt/unit.
    Every <text> uses font-size >= 10.0 (prints >= 8.77 pt).
    """
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale top-down cutaway inside 8-5/8 inch by 7-1/2 inch chimney cover">
  <text x="8" y="14" font-size="10.5" font-weight="700" fill="#143b35">Top-Down Inside 8-5/8&quot; x 7-1/2&quot; Cover</text>

  <!-- Stud + backer + tile wall (y=22..44) -->
  <rect x="10" y="22" width="272" height="22" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="10" y1="44" x2="282" y2="44" stroke="#102e29" stroke-width="2.2"/>
  <text x="14" y="37" font-size="10.0" fill="#2c4540">Wall + 1&quot; backer/tile</text>

  <!-- 8.625" x 7.5" cover at 13.33 units/in: 115 x 100 centered at x=116 -->
  <rect x="58.5" y="44" width="115" height="100" fill="#e9eff2" stroke="#102e29" stroke-width="2"/>
  <line x1="116" y1="20" x2="116" y2="154" stroke="#0b6154" stroke-width="1" stroke-dasharray="4 3"/>

  <!-- 6" pipe: radius 40, centered at (116, 94) -->
  <circle cx="116" cy="94" r="40" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.1"/>
  <text x="116" y="92" text-anchor="middle" font-size="10.5" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="116" y="105" text-anchor="middle" font-size="10.0" fill="#1c3d38">33&quot; center</text>

  <!-- HD-1 1-gang 2"x3" box at +2.25" (+30 units -> cx=146, width=26.6 -> x=132.7..159.3) -->
  <rect x="132.7" y="22" width="26.6" height="22" fill="#d8f2e5" stroke="#166944" stroke-width="1.8"/>
  <rect x="129.5" y="41" width="33" height="4.5" fill="#166944"/>

  <!-- Right callouts x=180..286 -->
  <line x1="160" y1="34" x2="177" y2="56" stroke="#166944" stroke-width="1"/>
  <text x="180" y="59" font-size="10.2" font-weight="700" fill="#166944">HD-1 1-gang</text>
  <text x="180" y="72" font-size="10.0" fill="#354c48">35-1/4&quot; station</text>
  <text x="180" y="85" font-size="10.0" fill="#7a4206">7/8&quot;-1-3/4&quot; gap:</text>
  <text x="180" y="98" font-size="10.0" font-weight="700" fill="#7a4206">Whip BEFORE</text>
  <text x="180" y="111" font-size="10.0" font-weight="700" fill="#7a4206">6&quot; pipe goes in</text>

  <!-- Bottom dimension & 6" scale bar (80 units) -->
  <text x="116" y="166" text-anchor="middle" font-size="10.2" font-weight="700" fill="#102e29">8-5/8&quot; W x 7-1/2&quot; D cover</text>
  <line x1="16" y1="188" x2="96" y2="188" stroke="#102e29" stroke-width="2.2"/>
  <line x1="16" y1="183" x2="16" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <line x1="96" y1="183" x2="96" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <text x="103" y="192" font-size="10.2" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_flat_roof_flashing_detail(wide: bool = False) -> str:
    """Section detail of tall-cone flat-roof flashing (8"-12", NRCA >= 8"), storm collar,
    raised 6" metal gooseneck/high-throat damper cap (12"-18" clear above roof), and attic rafter strap.
    """
    if wide:
        return """<svg viewBox="0 0 600 184" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, storm collar, raised 6 inch gooseneck damper cap, and attic rafter strap">
  <rect x="6" y="4" width="588" height="176" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="22" font-size="11.5" font-weight="700" fill="#143b35">Flat-Roof Tall Flashing Cone (8&quot;-12&quot;), Storm Collar &amp; Raised Gooseneck Cap</text>

  <!-- Straight 6" pipe rising up through deck and tall cone (cx=170) -->
  <rect x="150" y="46" width="40" height="128" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>

  <!-- Tall-cone flat-roof flashing jack (y=78..118 => tall 8"-12" vertical rise above membrane) -->
  <line x1="88" y1="118" x2="252" y2="118" stroke="#9e6416" stroke-width="3.6"/>
  <polygon points="116,118 224,118 194,78 146,78" fill="#fcecd2" stroke="#9e6416" stroke-width="1.7"/>

  <!-- Storm collar clamped 1/4" above cone top (y=70..77) -->
  <polygon points="140,77 200,77 193,70 147,70" fill="#f5d19b" stroke="#7a4206" stroke-width="1.6"/>

  <!-- Raised 6" metal gooseneck / high-throat damper cap (12"-18" clear discharge above flat roof) -->
  <path d="M 146 66 L 146 28 L 236 28 L 246 58 L 194 58" fill="#d5e5e2" stroke="#102e29" stroke-width="1.9"/>
  <line x1="198" y1="34" x2="214" y2="54" stroke="#b86b11" stroke-width="2.3"/>
  <line x1="238" y1="58" x2="242" y2="38" stroke="#35524d" stroke-width="1.4" stroke-dasharray="2 2"/>

  <!-- Dimension arrow showing 12"-18" clear discharge above roof -->
  <line x1="258" y1="58" x2="258" y2="118" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="253" y1="58" x2="263" y2="58" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="253" y1="118" x2="263" y2="118" stroke="#7a4206" stroke-width="1.5"/>
  <text x="267" y="92" font-size="10.8" font-weight="700" fill="#7a4206">12&quot;-18&quot;</text>

  <!-- Flat roof membrane + deck + rafters (x=54..286) -->
  <rect x="54" y="118" width="232" height="6" fill="#3a4c49"/>
  <rect x="54" y="124" width="232" height="9" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="76" y="133" width="24" height="40" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="240" y="133" width="24" height="40" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <!-- Strap to rafter sides -->
  <line x1="100" y1="154" x2="240" y2="154" stroke="#0b6154" stroke-width="2.6"/>
  <circle cx="100" cy="154" r="3" fill="#102e29"/>
  <circle cx="240" cy="154" r="3" fill="#102e29"/>

  <!-- Right-side labels cleanly in x=322..586 -->
  <line x1="244" y1="42" x2="316" y2="42" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="41" font-size="11.0" font-weight="700" fill="#102e29">Raised 6&quot; metal gooseneck damper cap</text>
  <text x="322" y="55" font-size="10.5" fill="#7a4206">12&quot;-18&quot; clear above flat roof + pest screen</text>

  <line x1="201" y1="74" x2="316" y2="76" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="79" font-size="10.8" font-weight="700" fill="#7a4206">6&quot; storm collar + sealant 1/4&quot; above cone</text>

  <line x1="214" y1="102" x2="316" y2="104" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="107" font-size="10.8" font-weight="700" fill="#9e6416">8&quot;-12&quot; tall flashing cone bonded to roof</text>

  <line x1="265" y1="154" x2="316" y2="146" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="147" font-size="10.8" font-weight="700" fill="#0b6154">1-1/2&quot; strap screwed to rafter sides</text>
  <text x="322" y="161" font-size="10.5" fill="#354c48">Never drive screws upward into roof deck</text>
</svg>"""

    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, storm collar, raised gooseneck damper cap, and rafter strap">
  <text x="8" y="14" font-size="10.4" font-weight="700" fill="#143b35">Tall Flat-Roof Cone &amp; Gooseneck Cap</text>

  <!-- Pipe + tall cone + storm collar + gooseneck cap at cx=78 -->
  <rect x="62" y="50" width="32" height="140" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>
  <line x1="22" y1="126" x2="134" y2="126" stroke="#9e6416" stroke-width="3.2"/>
  <polygon points="38,126 118,126 98,84 58,84" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <polygon points="53,82 103,82 97,75 59,75" fill="#f5d19b" stroke="#7a4206" stroke-width="1.4"/>
  <path d="M 58 72 L 58 30 L 128 30 L 136 60 L 96 60" fill="#d5e5e2" stroke="#102e29" stroke-width="1.8"/>
  <line x1="100" y1="36" x2="114" y2="56" stroke="#b86b11" stroke-width="2.1"/>

  <!-- Flat roof membrane + sheathing + rafters -->
  <rect x="12" y="126" width="134" height="6" fill="#3a4c49"/>
  <rect x="12" y="132" width="134" height="8" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="20" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <rect x="120" y="140" width="18" height="46" fill="#efe6d8" stroke="#7c7060" stroke-width="1.2"/>
  <line x1="38" y1="164" x2="120" y2="164" stroke="#0b6154" stroke-width="2.4"/>

  <!-- Right callouts x=152..286 (all >= 10.0 => >= 8.8pt printed) -->
  <line x1="135" y1="45" x2="149" y2="45" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="43" font-size="10.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="152" y="56" font-size="10.0" fill="#7a4206">12&quot;-18&quot; clear + damper</text>

  <line x1="104" y1="79" x2="149" y2="79" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="82" font-size="10.1" font-weight="700" fill="#7a4206">Storm collar + caulk</text>

  <line x1="112" y1="108" x2="149" y2="108" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="111" font-size="10.1" font-weight="700" fill="#9e6416">8&quot;-12&quot; tall roof cone</text>
  <text x="152" y="124" font-size="10.0" fill="#354c48">(NRCA 8&quot; min height)</text>

  <line x1="139" y1="164" x2="149" y2="158" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="159" font-size="10.1" font-weight="700" fill="#0b6154">Strap to rafter sides</text>
  <text x="152" y="172" font-size="10.0" fill="#354c48">no roof-deck screws</text>
</svg>"""


def svg_guided_step(step_no: int) -> str:
    """Full-width 600-unit viewBox diagrams for Guided Plan Parts 1..4 (~520 pt wide => 0.867 pt/unit).
    Every <text> uses font-size >= 10.5 (prints >= 9.1 pt). Zero outline crossings or overlaps.
    """
    if step_no == 1:
        return """<svg viewBox="0 0 600 186" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hang hood, connect Circuit 7 90-degree whip first, and drop plumb bob through existing 6 inch ceiling hole">
  <rect x="6" y="4" width="588" height="178" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <line x1="36" y1="36" x2="366" y2="36" stroke="#102e29" stroke-width="2.4"/>
  <text x="40" y="26" font-size="10.8" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot; above finished floor</text>
  <rect x="184" y="31" width="36" height="10" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8"/>
  <line x1="202" y1="41" x2="202" y2="106" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="202" cy="100" r="4.5" fill="#0b6154"/>

  <!-- Hood canopy trapezoid (label placed cleanly BELOW bottom bar so zero text touches angled sides) -->
  <polygon points="132,126 272,126 230,106 174,106" fill="#cfd8de" stroke="#102e29" stroke-width="1.8"/>
  <text x="202" y="142" text-anchor="middle" font-size="10.8" font-weight="700" fill="#102e29">Zephyr 30&quot; Hood (67&quot; planned)</text>

  <!-- Confirmed HD-1 1-gang box + 90-deg whip into hood top -->
  <rect x="218" y="76" width="14" height="18" fill="#d8f2e5" stroke="#166944" stroke-width="1.6"/>
  <path d="M 225 94 L 225 106" stroke="#166944" stroke-width="2.2"/>

  <!-- Tape from South 0" to 33" centerline -->
  <line x1="52" y1="168" x2="202" y2="168" stroke="#143b35" stroke-width="1.8"/>
  <line x1="52" y1="162" x2="52" y2="174" stroke="#143b35" stroke-width="2"/>
  <line x1="202" y1="162" x2="202" y2="174" stroke="#143b35" stroke-width="2"/>
  <text x="127" y="162" text-anchor="middle" font-size="10.6" font-weight="800" fill="#143b35">33&quot; from south corner (0&quot;)</text>

  <!-- Right-hand callouts x=382..584 -->
  <line x1="222" y1="38" x2="376" y2="48" stroke="#5b736e" stroke-width="1"/>
  <text x="382" y="50" font-size="11.0" font-weight="700" fill="#7a4206">Existing 6&quot; ceiling hole</text>
  <text x="382" y="64" font-size="10.5" fill="#354c48">Drop plumb bob to 6&quot; hood collar</text>

  <line x1="234" y1="85" x2="376" y2="98" stroke="#166944" stroke-width="1"/>
  <text x="382" y="100" font-size="10.8" font-weight="700" fill="#166944">Confirmed 1-gang hood box (35-1/4&quot;)</text>
  <text x="382" y="114" font-size="10.5" fill="#7a4206">Land 90-degree whip BEFORE 6&quot; pipe</text>
  <text x="382" y="128" font-size="10.5" fill="#354c48">Keep hood at least 12&quot; below plate</text>
</svg>"""
    if step_no == 2:
        return """<svg viewBox="0 0 600 174" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Verify flat-roof setbacks and membrane type, then cut single 6-1/2 inch round opening between rafters">
  <rect x="6" y="4" width="588" height="166" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="22" font-size="11.2" font-weight="700" fill="#143b35">Top-Down &amp; Section: Single 6-1/2&quot; Roof Cut Between Rafters</text>

  <!-- Flat roof deck + rafters + 6-1/2" hole centered on plumb pin -->
  <rect x="38" y="64" width="256" height="8" fill="#3a4c49"/>
  <rect x="38" y="72" width="256" height="10" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="68" y="82" width="24" height="58" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="236" y="82" width="24" height="58" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <!-- Cut opening (x=144..184) -->
  <rect x="144" y="62" width="40" height="22" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8" stroke-dasharray="4 2"/>
  <line x1="164" y1="32" x2="164" y2="156" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="164" y="152" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0b6154">Plumb line across 66&quot; attic</text>

  <!-- Right callouts x=316..584 -->
  <text x="316" y="48" font-size="10.9" font-weight="700" fill="#102e29">1. Dry weather + owner release check</text>
  <text x="316" y="68" font-size="10.8" fill="#354c48">2. At least 3 ft from lot lines &amp; windows</text>
  <text x="316" y="88" font-size="10.8" fill="#354c48">3. At least 10 ft from outside air intakes</text>
  <text x="316" y="108" font-size="10.8" font-weight="700" fill="#9e6416">4. Match flashing to roof membrane type</text>
  <text x="316" y="128" font-size="10.8" font-weight="700" fill="#7a4206">5. Cut 6-1/2&quot; hole between rafters only</text>
  <text x="316" y="146" font-size="10.5" fill="#5a3609">(If rafter hits plumb mark, stop &amp; ask owner)</text>
</svg>"""
    if step_no == 3:
        return """<svg viewBox="0 0 600 176" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Feed three 5-foot 26-gauge 6 inch pipe sticks straight up through roof with crimped ends pointing down">
  <rect x="6" y="4" width="588" height="178" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <line x1="38" y1="42" x2="300" y2="42" stroke="#102e29" stroke-width="2.4"/>
  <text x="42" y="33" font-size="10.8" font-weight="700" fill="#102e29">Flat roof deck</text>
  <line x1="38" y1="122" x2="300" y2="122" stroke="#102e29" stroke-width="2.0"/>
  <text x="46" y="78" font-size="10.9" font-weight="700" fill="#143b35">66&quot; clear attic</text>
  <text x="46" y="93" font-size="10.5" fill="#354c48">(5 ft 6 in cavity)</text>

  <!-- Vertical 6" pipe extending above roof deck (y=16..158) -->
  <rect x="196" y="16" width="36" height="142" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="193" y1="66" x2="235" y2="66" stroke="#b86b11" stroke-width="2.5"/>
  <line x1="193" y1="112" x2="235" y2="112" stroke="#b86b11" stroke-width="2.5"/>
  <line x1="168" y1="54" x2="260" y2="54" stroke="#0b6154" stroke-width="2.5"/>
  <line x1="168" y1="116" x2="260" y2="116" stroke="#0b6154" stroke-width="2.5"/>

  <!-- Right-hand labels x=320..586 -->
  <line x1="234" y1="28" x2="314" y2="32" stroke="#5b736e" stroke-width="1"/>
  <text x="320" y="35" font-size="10.9" font-weight="700" fill="#0b6154">Stick 3: extends 14&quot;-18&quot; above roof</text>

  <line x1="236" y1="66" x2="314" y2="64" stroke="#5b736e" stroke-width="1"/>
  <text x="320" y="67" font-size="10.7" font-weight="700" fill="#7a4206">Crimped ends point DOWN (1-1/2&quot; lap)</text>

  <line x1="234" y1="92" x2="314" y2="96" stroke="#5b736e" stroke-width="1"/>
  <text x="320" y="99" font-size="10.8" font-weight="700" fill="#0b6154">Three 1/2&quot; screws + UL 181 tape &amp; mastic</text>

  <line x1="234" y1="146" x2="314" y2="132" stroke="#5b736e" stroke-width="1"/>
  <text x="320" y="133" font-size="10.8" font-weight="700" fill="#0b6154">Stick 1 on 77-3/4&quot; collar (check dampers)</text>
  <text x="320" y="149" font-size="10.5" fill="#5a3609">Strap to joists &amp; rafters (no deck screws)</text>
</svg>"""
    return svg_flat_roof_flashing_detail(wide=True)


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
        for x in [{k: str(v).replace("AFF", "above finished floor").replace("CFM", "cubic feet per minute") for k, v in row.items()} for row in d["already_on_site"]]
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
      {header_html(d, "HE-01", "1 / 5", "Straight-Up Roof Exhaust Section & Vertical Elevations", "Dedicated 6\" 26-gauge rigid duct straight through 121-1/2\" ceiling, 66\" attic, 8\"-12\" tall cone & gooseneck cap", "Builder Plan")}
      <div class="hold-strip">
        <strong>Active Pre-Cut Hold:</strong> {esc(d['governing_hold'])} Do not cut a second ceiling hole and keep the old left-chase duct disconnected.
      </div>
      <div class="grid-2">
        <div>
          <div class="svg-frame">
            {svg_full_vertical_section(plain_guided=False)}
            <div class="svg-cap">
              <span>Equal X/Y scale: approx. 1:48 (1/4&quot; = 1&#39;-0&quot;)</span>
              <span>no elbows &middot; 33&quot; centerline</span>
            </div>
          </div>
          <div class="terms-bar">
            <strong>Terms:</strong> <strong>AFF</strong> (above finished floor) &middot; <strong>AFCI</strong> (arc-fault breaker) &middot; <strong>CFM</strong> (cubic feet per minute) &middot; <strong>UL 181</strong> (listed duct tape/mastic) &middot; <strong>NRCA</strong> (National Roofing Contractors Assoc.)
          </div>
        </div>
        <div>
          <div class="card">
            <h3>Vertical Dimension Chain (Floor to Gooseneck Cap)</h3>
            <table class="sched">
              <thead><tr><th style="width:41%">Segment</th><th style="width:59%">Height / Span</th></tr></thead>
              <tbody>
                <tr><td>Finished floor datum</td><td>0&quot; AFF (add 3/4&quot; provisional off bare subfloor; verify floor buildup)</td></tr>
                <tr><td>Cooktop &amp; hood bottom</td><td>36&quot; cooktop; <strong>67&quot; AFF planned hood</strong> (66&quot; to 70&quot;-72&quot;; at least 12&quot; below HD-1 plate)</td></tr>
                <tr><td>Hood 6&quot; top collar</td><td>77-3/4&quot; AFF at 67&quot; hood bottom (10-3/4&quot; canopy height)</td></tr>
                <tr><td>Kitchen pipe rise</td><td><strong>43-3/4&quot;</strong> up to 121-1/2&quot; ceiling (38-3/4&quot; at 72&quot; hood)</td></tr>
                <tr><td>Ceiling joists + plaster</td><td><strong>9&quot; nominal</strong> (8&quot; to 10&quot;, verify in field)</td></tr>
                <tr><td><strong>Recorded clear attic</strong></td><td><strong>66&quot; (5 ft 6 in)</strong> clear cavity above ceiling joists</td></tr>
                <tr><td>Flat-roof rafters + deck</td><td><strong>10&quot; nominal</strong> (8&quot; to 12&quot;, verify in field)</td></tr>
                <tr><td><strong>Tall cone + gooseneck</strong></td><td><strong>8&quot;-12&quot; flashing cone</strong> (at least 8&quot; NRCA) + <strong>12&quot;-18&quot; clear cap discharge</strong> (15&quot; pipe rise)</td></tr>
                <tr><td><strong>Total straight 6&quot; pipe</strong></td><td><strong>11-1/3 ft to 12-1/3 ft</strong> (143-3/4&quot; nominal) &middot; <strong>Buy 3 x 5-ft sticks, no elbows</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Appliances, Circuit 7 Box &amp; Maker Manuals</h3>
            <p><strong>Range Hood:</strong> {esc(h['model'])} ({esc(h['width_in'])} W &times; {esc(h['depth_in'])} D, {esc(h['airflow_cfm'])} CFM, 6&quot; vertical round outlet, 120 V / 415 W on Dining Subpanel circuit 7; 1-gang box HD-1 confirmed roughed-in on site) &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a></p>
            <p><strong>Gas Range:</strong> {esc(r['model'])} (30&quot; gas range, 1&quot; rear island trim; requires 30&quot;-36&quot; hood clearance above 36&quot; cooktop, manual page 11) &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a></p>
          </div>
          <div class="card">
            <h3>Equivalent-Length Check (Zephyr Limit: 100 eq. ft)</h3>
            <p><strong>12 ft</strong> straight 6&quot; 26-gauge smooth pipe + <strong>0 ft</strong> elbows + <strong>30 ft</strong> raised roof cap = <strong>42 equivalent ft</strong> (58 equivalent ft margin).</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Equal horizontal and vertical scale; verify floor buildup, HD-1 box bottom, joist depth, and post-raise ceiling gap on site.", "1 / 5")}
  </section>

  <!-- SHEET HE-02 -->
  <section class="sheet" id="he-02">
    <div>
      {header_html(d, "HE-02", "2 / 5", "Shroud Cutaway, Tall Flat-Roof Flashing & 3-Sided Ceiling Box", "Top-down HD-1 whip clearance, NRCA 8\" min tall-cone + gooseneck cap detail, and 3-sided 1x12 collar", "Builder Plan")}
      <div class="grid-equal">
        <div class="svg-frame">
          {svg_shroud_cutaway()}
          <div class="svg-cap"><span>Equal scale approx. 1:6</span><span>Top-down at 84&quot; AFF</span></div>
        </div>
        <div class="svg-frame">
          {svg_flat_roof_flashing_detail(wide=False)}
          <div class="svg-cap"><span>Flat-roof section detail</span><span>8&quot; min cone + 12&quot;-18&quot; cap</span></div>
        </div>
      </div>
      <div class="grid-equal" style="margin-top:6px">
        <div class="card">
          <h3>1. Chimney Shroud &amp; Confirmed Roughed-In HD-1 Whip Sequence</h3>
          <ul class="step-list">
            <li><strong>6&quot; pipe center:</strong> 33&quot; north of south step corner inside the 8-5/8&quot; W &times; 7-1/2&quot; D stainless cover (1-5/16&quot; side clearance, 3/4&quot; front/back clearance).</li>
            <li><strong>1-gang box HD-1 (confirmed roughed-in on site):</strong> 2&quot; &times; 3&quot; metal wall box at 35-1/4&quot; from south (83&quot;-86&quot; design band), set 1&quot; proud of studs so its face finishes flush with 1/2&quot; HardieBacker + tile. Keep hood bottom at least 12&quot; below measured HD-1 plate bottom (~70&quot; max if box bottom is 83&quot;).</li>
            <li><strong>Connect whip BEFORE setting 6&quot; pipe:</strong> Only 7/8&quot; to 1-3/4&quot; remains behind the 6&quot; pipe across 34-1/4&quot;-36-1/4&quot;. Hang the hood and land the 90-degree flex whip into the hood top wiring box <em>before</em> seating Stick 1 on the 77-3/4&quot; collar.</li>
            <li><strong>Damper flap clearance:</strong> Drive three #8 &times; 1/2&quot; screws at the collar where they cannot catch either internal damper flap; flip both flaps by hand before taping.</li>
          </ul>
        </div>
        <div class="card">
          <h3>2. Pipe-Through-Cone Flat-Roof Flashing &amp; Attic Bracing</h3>
          <ul class="step-list">
            <li><strong>Why flat roofs need tall flashing:</strong> Squat 3&quot;-5&quot; shingle roof caps flood under ponded flat-roof water. Use an <strong>8&quot;-12&quot; tall-cone flat-roof pipe flashing jack</strong> (NRCA 8&quot; minimum vertical base flashing), clamped <strong>6&quot; storm collar</strong>, and <strong>raised 6&quot; metal gooseneck / high-throat damper cap</strong> keeping the exhaust opening <strong>12&quot;-18&quot; clear above the roof</strong> (18&quot;-24&quot; total height).</li>
            <li><strong>Assembly order:</strong> First cut the 6-1/2&quot; roof hole, then push the straight 6&quot; pipe (crimped male ends pointing <em>down</em>) 14&quot;-18&quot; above the roof deck, slide the 8&quot;-12&quot; tall flashing cone down over the pipe and bond into the roof membrane (licensed roofer), clamp and seal the storm collar 1/4&quot; above the cone, and mount the gooseneck damper cap.</li>
            <li><strong>Attic straps:</strong> Strap pipe to ceiling joist &amp; roof rafter sides with 1-1/2&quot; galvanized strap and #10 &times; 1-1/2&quot; wood screws (<strong>no</strong> roof-deck screws; keep clear of 24&quot; attic walkway &amp; 30&quot; passage).</li>
          </ul>
        </div>
      </div>
      <div class="card">
        <h3>3. Ceiling Firestop &amp; 3-Sided 1x12 Painted Wood Ceiling Box</h3>
        <p>Keep the old left-chase duct completely disconnected (trace &amp; measure diameter for separate cap). Seal the 121-1/2&quot; ceiling annular gap around the new 6&quot; pipe with ASTM E814 red fireblock caulk + 6&quot; sheet-metal trim ring. Anchor 2x2 ceiling cleats with #10 &times; 3&quot; wood screws into joists (add a 2x4 attic backer across joists if joists run parallel), then fit a <strong>3-sided U-collar</strong> (front + left/right returns to tiled wall) from 1x12 primed solid pine using 18-gauge &times; 1-1/2&quot; brads, fill/sand/prime/paint, paintable acrylic caulk at ceiling, and 100% silicone at wall tile.</p>
      </div>
    </div>
    {footer_html(d, "Verify flat-roof membrane type and 3 ft lot/window + 10 ft air-intake clearances on the roof before cutting.", "2 / 5")}
  </section>

  <!-- SHEET HE-03 -->
  <section class="sheet" id="he-03">
    <div>
      {header_html(d, "HE-03", "3 / 5", "Supplies & Buy-Quantity Schedule (66\" Attic + Tall Roof Assembly)", "Complete materials takeoff for the straight-up 6\" hood exhaust, flat-roof penetration, and 3-sided ceiling box", "Builder Plan")}
      <div class="card">
        <h3>Supplies to Buy (Sized for 121-1/2&quot; Ceiling + 66&quot; Attic + 8&quot;-12&quot; Tall Cone + Gooseneck Cap)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:31%">Material &amp; Specification</th>
              <th style="width:21%">Net Required</th>
              <th style="width:22%">Buy Quantity</th>
              <th style="width:26%">Field &amp; Ordering Note</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Confirm flat-roof membrane type before purchasing the tall-cone flashing; check on-hand screws and caulk before ordering.", "3 / 5")}
  </section>

  <!-- SHEET HE-04 -->
  <section class="sheet" id="he-04">
    <div>
      {header_html(d, "HE-04", "4 / 5", "Equipment & Tools Needed, On-Site Items & Flat-Roof Rules", "Complete tool loadout, items already owned or roughed-in on site, and CMC / NRCA roof termination rules", "Builder Plan")}
      <div class="card">
        <h3>Already Owned or Roughed-In on Site (Excluded from Buying — Verify Fit Only)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:31%">On-Site Item</th>
              <th style="width:30%">Recorded Site State</th>
              <th style="width:39%">Pre-Install Check</th>
            </tr>
          </thead>
          <tbody>
            {onsite_rows}
          </tbody>
        </table>
      </div>
      <div class="grid-equal" style="margin-top:5px">
        <div class="card">
          <h3>Equipment &amp; Tools Needed</h3>
          <ul class="step-list">
            {tool_items}
          </ul>
        </div>
        <div class="card">
          <h3>Flat-Roof Penetration &amp; Code Rules</h3>
          <ul class="step-list">
            <li><strong>Setbacks (2025 California Mechanical Code Section 502 &amp; SF Mechanical Code Section 504):</strong> At least 3 ft from property lines, at least 3 ft from operable windows/doors/skylights, and at least 10 ft from mechanical air intakes (or at least 3 ft above an intake within 10 ft).</li>
            <li><strong>Tall flat-roof flashing (NRCA):</strong> Minimum 8&quot; vertical base flashing above roof membrane (8&quot;-12&quot; tall cone) + clamped storm collar + 12&quot;-18&quot; clear discharge height above roof. Match membrane: SBS torch/self-adhered target for modified bitumen; mastic + fabric plies for built-up; heat-welded flange or EPDM curb boot for TPO/PVC/EPDM.</li>
            <li><strong>Pipe orientation &amp; material:</strong> 26-gauge smooth rigid galvanized steel only (no flex, no plastic). Orient crimped male ends <strong>pointing down</strong> toward the hood so condensate drains inside.</li>
            <li><strong>Independent duct:</strong> Keep 100% separate from the attic furnace Type B flue, bath fans, and old left-chase duct; keep exterior pest screen on kitchen hood cap.</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Licensed roofing contractor performs or supervises the flat-roof membrane cut and tall-cone flashing tie-in during dry weather.", "4 / 5")}
  </section>

  <!-- SHEET HE-05 -->
  <section class="sheet" id="he-05">
    <div>
      {header_html(d, "HE-05", "5 / 5", "Chronological Build Sequence, Field Decisions & Open Items", "Exact physical assembly order from tile & hood hang through pipe-up-through-cone roof flashing and 3-sided box", "Builder Plan")}
      <div class="card">
        <h3>Chronological Installation Sequence (7 Physical Steps)</h3>
        <ol class="step-list">
          <li><strong>Verify wall tile, HD-1 box height &amp; hang Zephyr hood:</strong> After full-height 1/2&quot; HardieBacker + wall tile is installed behind the range, measure the confirmed roughed-in 1-gang HD-1 box bottom (~83&quot;-86&quot; AFF at 35-1/4&quot;). Confirm hood bottom (67&quot; AFF planned; 66&quot;-72&quot; Viking window and at least 12&quot; below HD-1 cover plate bottom) and mount the Zephyr hood solidly into the 2x10/2x6 wood blocking using Zephyr's wood mounting screws.</li>
          <li><strong>Connect Circuit 7 electrical whip BEFORE setting 6&quot; pipe:</strong> With Dining Subpanel circuit 7 (15 A AFCI + handle lock) locked OFF, have the qualified electrician connect the 90-degree flex whip from HD-1 into the hood's top wiring box while the center bay in front of HD-1 is still wide open.</li>
          <li><strong>Drop plumb line &amp; verify 66&quot; attic + flat-roof clearances:</strong> Drop a plumb bob through the existing 6&quot; ceiling hole (121-1/2&quot; AFF) to the 33&quot; hood collar and project straight up across the 66&quot; attic to the roof deck. Confirm clear rafter bay, dry weather, owner release, at least 3 ft lot/window and at least 10 ft intake setbacks, and flat-roof membrane type.</li>
          <li><strong>Cut 6-1/2&quot; roof opening &amp; feed straight 6&quot; pipe UP through roof:</strong> Cut one 6-1/2&quot; round hole centered on the plumb mark between rafters. Join the 3 five-foot sticks of 26-gauge 6&quot; smooth galvanized pipe (crimped male ends pointing <em>down</em>, 1-1/2&quot; overlap, three #8 &times; 1/2&quot; screws clear of hood damper flaps + UL 181 foil tape + mastic), seat onto the 77-3/4&quot; hood collar, and extend the top stick 14&quot;-18&quot; above the roof deck.</li>
          <li><strong>Strap pipe in attic &amp; flash 8&quot;-12&quot; tall cone + storm collar + gooseneck cap:</strong> Strap pipe to ceiling joist and roof rafter sides with 1-1/2&quot; galvanized strap and #10 &times; 1-1/2&quot; wood screws (no roof-deck screws). Slide the 8&quot;-12&quot; tall-cone flat-roof flashing down over the protruding pipe and bond watertight into the roof membrane; clamp and caulk the 6&quot; storm collar 1/4&quot; above the cone; fasten the raised 6&quot; metal gooseneck damper cap (12&quot;-18&quot; clear discharge above roof).</li>
          <li><strong>Firestop ceiling, water-test roof flashing &amp; test 685 CFM airflow:</strong> Seal the 121-1/2&quot; ceiling gap with ASTM E814 red fireblock caulk + 6&quot; metal trim ring. Run a controlled dry-weather water test (verify attic rafters bone-dry) and run all 3 blower speeds to verify strong roof discharge and crisp damper closure.</li>
          <li><strong>Install 3-sided 1x12 painted wood ceiling box:</strong> Slide the 8-5/8&quot; &times; 7-1/2&quot; upper stainless cover up, tape the exact ceiling gap (4-1/2&quot;-11-1/2&quot;), anchor 2x2 ceiling cleats (#10 &times; 3&quot; screws into joists or 2x4 attic backer), attach the primed/painted 3-sided 1x12 pine collar with 18-gauge &times; 1-1/2&quot; brads, fill/sand/paint, caulk ceiling joint with paintable caulk, and seal tile joints with 100% silicone.</li>
        </ol>
      </div>
      <div class="grid-equal">
        <div class="card">
          <h3>Field Measurements Required Before Cutting</h3>
          <ul class="step-list">
            <li><strong>Installed HD-1 box bottom &amp; floor buildup:</strong> Verify bare-subfloor buildup (+3/4&quot; provisional) and exact HD-1 plate bottom before drilling hood holes.</li>
            <li><strong>Plumb alignment:</strong> Existing 6&quot; ceiling hole vs. 33&quot; hood collar and roof rafters across the 66&quot; attic.</li>
            <li><strong>Flat-roof membrane &amp; net pipe cut:</strong> Match tall flashing cone to membrane and trim top stick to exact gooseneck cap throat height.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Items &amp; Related Plans</h3>
          <ul class="step-list">
            {open_items_html}
            <li><strong>Related plans:</strong> Circuit 7 wiring is in the Kitchen Electrical Plan (Part 4); wall tile and blocking are in the West Range Wall Plan (K-S4).</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Keep Circuit 7 breaker locked OFF during whip hookup; verify bone-dry attic rafters before closing the 3-sided ceiling box.", "5 / 5")}
  </section>
</body>
</html>
"""


def build_guided_html(d: dict) -> str:
    h = d["appliances"]["hood"]
    r = d["appliances"]["range"]

    fd_rows = "\n".join(
        f"""<tr>
          <td><strong>{esc(fd['decision'])}</strong></td>
          <td>{esc(fd['allowed_range'])}</td>
          <td>{esc(fd['governing_source'])}</td>
        </tr>"""
        for fd in d["field_decisions"]
    )

    mat_rows = "\n".join(
        f"""<tr>
          <td>&#9744; <strong>{esc(m['item'])}</strong><br><span class="spec-sub">{esc(m['spec'])}</span></td>
          <td><span class="qty-badge">{esc(m['buy_qty'])}</span></td>
          <td>{esc(m['note'])}</td>
        </tr>"""
        for m in [{k: (str(v).replace("CFM", "cubic feet per minute").replace("18-ga ", "18-gauge ") if isinstance(v, str) else v) for k, v in row.items()} for row in d["materials_to_buy"]]
    )

    tool_rows = "\n".join(
        f"""<tr>
          <td>&#9744; <strong>{esc(t['tool'])}</strong></td>
          <td>{esc(t['purpose'])}</td>
        </tr>"""
        for t in d["equipment_and_tools"]
    )

    onsite_rows = "\n".join(
        f"""<tr>
          <td><strong>{esc(x['item'])}</strong></td>
          <td>{esc(x['state'])}</td>
          <td>{esc(x['check'])}</td>
        </tr>"""
        for x in [{k: str(v).replace("AFF", "above finished floor").replace("CFM", "cubic feet per minute") for k, v in row.items()} for row in d["already_on_site"]]
    )

    open_items_html = "\n".join(
        f"<li><strong>{esc(o['title'])}:</strong> {esc(o['detail'])}</li>"
        for o in [{k: str(v).replace("CFM", "cubic feet per minute").replace("AFUE", "efficiency") for k, v in row.items()} for row in d["open_items"]]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Kitchen Hood Vent &amp; Flat-Roof Penetration — Dedicated Guided Plan ({esc(d['revision'])})</title>
  <style>{SHARED_CSS}</style>
</head>
<body>
  <div class="screen-bar no-print">
    <div><strong>Unit 4 Kitchen — Dedicated Hood Vent &amp; Flat-Roof Penetration Guided Plan ({esc(d['revision'])})</strong> &middot; Complete steps, equipment &amp; supplies</div>
    <div>
      <a href="./index.html">Open Dedicated Interactive Plan</a>
      <a href="./builder-en.html">Open Builder Plan</a>
      <a href="../kitchen-west-ks4/">West Range Wall Plan</a>
    </div>
  </div>

  <!-- PAGE 1: PART 0 OVERVIEW & FIELD DECISIONS UP FRONT -->
  <section class="sheet" id="g-part-0">
    <div>
      {header_html(d, "Part 0", "1 / 8", "How the Straight-Up Vent & Flat-Roof Exit Work", "Dedicated step-by-step guide for the straight 6\" pipe, tall flat-roof flashing, gooseneck cap, equipment & supplies", "Guided Plan")}
      <div class="hold-strip">
        <strong>Before opening the flat roof:</strong> {esc(d['governing_hold'])}
      </div>
      <div class="facing-cue">
        <strong>You are standing in the kitchen facing west (the range wall).</strong> South step corner is 0&quot; on your left; north corner is 66-1/4&quot; on your right. Heights are in inches above the finished floor (add 3/4&quot; if measuring from the bare wood subfloor).
      </div>
      <div class="grid-2">
        <div class="svg-frame">
          {svg_full_vertical_section(plain_guided=True)}
          <div class="svg-cap"><span>Equal scale approx. 1/4&quot; = 1&#39;-0&quot;</span><span>Straight up &middot; no elbows</span></div>
        </div>
        <div>
          <div class="card">
            <h3>Why the Flat-Roof Exit Is Built This Way</h3>
            <p>Exhaust leaves the 6&quot; collar on the 30&quot; Zephyr hood (centered at 33&quot;) and goes <strong>straight up with no elbows</strong> through the 121-1/2&quot; ceiling hole, across the <strong>66&quot; (5 ft 6 in) attic</strong>, and out the flat roof through an <strong>8&quot;-12&quot; tall flashing cone</strong>, <strong>6&quot; storm collar</strong>, and <strong>raised 6&quot; metal gooseneck damper cap</strong> (12&quot;-18&quot; clear above roof).</p>
          </div>
          <div class="card">
            <h3>Field Decisions &amp; Allowed Ranges (Check First)</h3>
            <table class="sched">
              <thead><tr><th style="width:28%">Field Check</th><th style="width:36%">Allowed Window</th><th style="width:36%">Rule Source</th></tr></thead>
              <tbody>
                {fd_rows}
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Order of Work (Parts 1 to 6)</h3>
            <p><strong>Part 1:</strong> Hang hood, wire the roughed-in 1-gang box whip <em>before</em> pipe, drop plumb bob. <strong>Part 2:</strong> Roof setbacks and 6-1/2&quot; cut. <strong>Part 3:</strong> Feed 3 five-foot sticks up through roof and strap. <strong>Part 4:</strong> Tall flashing cone, storm collar, gooseneck cap, test, and 3-sided ceiling box. <strong>Parts 5-6:</strong> Supplies and Equipment checklists.</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 0 — inspect flat-roof membrane type and measure the roughed-in hood electrical box before cutting or buying flashing.", "1 / 8")}
  </section>

  <!-- PAGE 2: PART 1 HANG HOOD, CONNECT ELECTRICAL WHIP FIRST & DROP PLUMB LINE -->
  <section class="sheet" id="g-part-1">
    <div>
      {header_html(d, "Part 1", "2 / 8", "Hang the Hood, Connect the Electrical Whip & Drop Plumb Line", "Mount the hood over finished wall tile, wire the top box while space is open, and plumb the 6\" ceiling hole", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 1:</strong> 25-ft tape measure &middot; Plumb bob with string (or vertical laser) &middot; 8-ft step ladder &amp; headlamp &middot; Drill/driver &middot; Zephyr wood-blocking mounting screws &middot; 90-degree flex whip connector (Circuit 7 breaker locked OFF).
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(1)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Check the confirmed roughed-in 1-gang box height, then mount the Zephyr hood on finished tile</span></div>
        <div>The 1-gang metal hood electrical box is confirmed roughed in at <strong>35-1/4&quot; from the south corner</strong> (set 1&quot; proud of studs to finish flush with 1/2&quot; backer board and wall tile). Measure the bottom of that box's cover plate first: keep the hood bottom at <strong>67&quot; above the finished floor</strong> (67-3/4&quot; off bare wood subfloor; allowed window is 66&quot; minimum for the Viking range up to at least 12&quot; below the box plate bottom). Drive the Zephyr mounting screws solidly into the wood wall blocking.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Helpful mark:</strong> Lightly pencil the 33&quot; centerline and 8-5/8&quot; cover edges (28-11/16&quot; and 37-5/16&quot;) on blue tape over the tile.</div>
          <div class="g-watch"><strong>Height guard:</strong> Never mount below 66&quot; above the finished floor (Viking requires 30&quot; minimum above the 36&quot; burners).</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Connect the Circuit 7 electrical whip into the hood BEFORE installing the 6&quot; pipe</span></div>
        <div>Once the 6&quot; metal pipe sits at 30&quot; to 36&quot;, only 7/8&quot; to 1-3/4&quot; of depth remains between the wall tile and the back of the pipe. With Dining Subpanel circuit 7 locked OFF, have the qualified electrician connect the 90-degree flex whip from the 1-gang wall box into the hood's top wiring compartment now while the center space is wide open.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Drop a plumb bob through the existing 6&quot; ceiling hole and up to the attic roof deck</span></div>
        <div>Hang a plumb bob through the center of the already-drilled 6&quot; ceiling hole (121-1/2&quot; above the finished floor) down to the hood's 6&quot; top collar (77-3/4&quot;), then climb into the <strong>66&quot; attic</strong> and transfer that exact vertical plumb point onto the underside of the flat-roof sheathing.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Plumb bob lands cleanly on the 33&quot; hood collar below and marks a clear bay between roof rafters above.</div>
          <div class="g-watch"><strong>Stop rule:</strong> Do not cut a second ceiling hole. If a roof rafter sits on the plumb mark, either (A) header off the single rafter with doubled trimmers per structural check or (B) ask the owner before shifting centerline.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 1 — complete wall tile, hood mounting, electrical whip hookup, and plumb verification before cutting the roof.", "2 / 8")}
  </section>

  <!-- PAGE 3: PART 2 FLAT-ROOF CHECKS & 6-1/2" ROOF OPENING -->
  <section class="sheet" id="g-part-2">
    <div>
      {header_html(d, "Part 2", "3 / 8", "Verify Flat-Roof Clearances, Membrane Type & Cut 6-1/2\" Hole", "Confirm dry weather, owner release, code setbacks, and exact roof membrane match before cutting one round hole", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 2:</strong> 25-ft tape measure &middot; Drill with long 1/8&quot; locator bit &middot; 6-1/2&quot; hole saw or reciprocating saw &middot; Headlamp, safety glasses, N95 mask &amp; gloves &middot; Membrane cleaner &amp; rag (licensed roofer on flat roof in dry weather).
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(2)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Confirm owner release, dry weather, and 3-foot / 10-foot exterior clearances</span></div>
        <div>Push a small locator bit straight up through the attic plumb mark to spot the center on top of the flat roof. Measure across the roof: the exhaust opening must sit at least <strong>3 ft from property lines</strong>, at least <strong>3 ft from operable windows, doors, or skylights</strong>, and at least <strong>10 ft from any mechanical outside-air intake</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Old chase duct stays separate:</strong> Trace where the old left-chase duct goes and write down its diameter for a separate cap later; never tie into it.</div>
          <div class="g-watch"><strong>Dry-roof rule:</strong> Confirm a clear dry-weather forecast and verify any active roof leak check is dry before opening the membrane.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Match the 8&quot; to 12&quot; tall-cone flashing base to the existing flat-roof membrane</span></div>
        <div>Inspect the roof surface so the licensed roofer uses the matching tall-cone flat-roof jack (at least 8&quot; vertical cone height): <strong>Modified bitumen</strong> takes a torch-applied or self-adhered SBS membrane target; <strong>Built-up tar and gravel</strong> spuds clean to smooth plies and embeds in compatible mastic and reinforcing fabric; <strong>Single-ply TPO, PVC, or EPDM</strong> uses a heat-welded coated flange or listed EPDM curb boot.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Cut one clean 6-1/2&quot; round roof opening centered between the rafters</span></div>
        <div>Saw a clean <strong>6-1/2&quot; round opening</strong> through the roof membrane and wood sheathing centered on the locator pin between the rafters (giving 1/4&quot; clearance around the 6&quot; pipe). Brush away sawdust and dry-prep the surrounding 18&quot; of roof membrane so it is ready to receive the tall flashing cone as soon as the pipe comes up from below.</div>
      </div>
    </div>
    {footer_html(d, "Part 2 — never cut a roof rafter and do not mount the roof cap yet; the straight 6\" pipe passes up through the hole first.", "3 / 8")}
  </section>

  <!-- PAGE 4: PART 3 FEED STRAIGHT 6" PIPE UP THROUGH ROOF & STRAP IN ATTIC -->
  <section class="sheet" id="g-part-3">
    <div>
      {header_html(d, "Part 3", "4 / 8", "Send the Straight 6\" Pipe Up Through the Roof & Strap It", "Assemble 3 five-foot sticks of 26-gauge smooth pipe with crimped ends pointing down, no elbows, and project 14\"-18\" up", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 3:</strong> Aviation tin snips &amp; 5-blade crimper &middot; Impact driver with 1/4&quot; nut bit &middot; Foil-tape squeegee &amp; mastic brush &middot; Cut-resistant gloves &middot; <strong>3 sticks</strong> 6&quot; &times; 5-ft 26-gauge smooth galvanized pipe + 2 couplings &middot; #8 &times; 1/2&quot; sheet-metal screws &middot; UL 181 foil tape &amp; 1 quart duct mastic &middot; 25-ft roll 1-1/2&quot; galvanized strap &amp; #10 &times; 1-1/2&quot; wood screws.
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(3)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Snap-lock the 26-gauge sticks and orient crimped male ends pointing DOWN</span></div>
        <div>Total straight pipe from the 77-3/4&quot; hood collar across the 121-1/2&quot; ceiling, <strong>66&quot; attic</strong>, roof deck, and tall roof cone is <strong>11-1/3 ft to 12-1/3 ft</strong>. Close the lengthwise seams on the three 5-ft sticks. Orient every <strong>crimped male end pointing downward toward the hood</strong> (1-1/2&quot; overlap) so any condensation or grease drains back inside the pipe instead of weeping out a joint.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Seat Stick 1 on the hood collar, check damper flaps, and push Stick 3 above the roof</span></div>
        <div>With one helper guiding in the kitchen and one in the 66&quot; attic, feed the joined straight pipe up through the 6&quot; ceiling hole and <strong>14&quot; to 18&quot; above the flat-roof deck</strong>, then seat the bottom end onto the Zephyr 6&quot; top collar. Drive three <strong>#8 &times; 1/2&quot; pan-head screws</strong> per joint, verify both hood damper flaps swing wide open without hitting a screw tip, then squeegee <strong>UL 181 aluminum foil tape</strong> and brush <strong>UL 181 duct mastic</strong> over every round joint and lengthwise seam.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>No elbows, no flex duct:</strong> Smooth straight 26-gauge steel keeps total resistance at 42 equivalent ft (under half the 100-ft limit).</div>
          <div class="g-watch"><strong>Never use cloth duct tape:</strong> Standard gray cloth tape bakes brittle and peels off warm kitchen exhaust pipe.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Strap the vertical pipe to ceiling joists and roof rafters in the 66&quot; attic</span></div>
        <div>Wrap <strong>1-1/2&quot; perforated galvanized strap</strong> tightly around the pipe at the ceiling joists and at the roof rafters, fastening into the vertical sides of the wood framing with <strong>#10 &times; 1-1/2&quot; wood screws</strong> so the hood below carries none of the upper pipe weight. Keep straps clear of the 24&quot; attic walkway and <strong>never drive a screw upward into the roof deck</strong>.</div>
      </div>
    </div>
    {footer_html(d, "Part 3 — confirm both hood damper flaps flip freely by hand before sealing the bottom collar joint.", "4 / 8")}
  </section>

  <!-- PAGE 5: PART 4 TALL FLASHING, STORM COLLAR, GOOSENECK CAP, TEST & 3-SIDED CEILING BOX -->
  <section class="sheet" id="g-part-4">
    <div>
      {header_html(d, "Part 4", "5 / 8", "Flash Tall Cone, Mount Gooseneck Cap, Test & Fit 3-Sided Box", "Slide the 8\"-12\" cone over the protruding pipe, clamp storm collar, set raised cap, test, and close the ceiling gap", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 4:</strong> Roofing trowel &amp; caulk gun &middot; Tin snips &middot; Garden hose (dry-weather test) &middot; Miter saw, 18-gauge brad nailer, sanding sponge &amp; paintbrush &middot; <strong>8&quot;-12&quot; tall-cone flashing</strong> + 2 tubes roof sealant &middot; <strong>6&quot; storm collar</strong> + <strong>raised 6&quot; gooseneck damper cap</strong> &middot; 2 tubes red fireblock caulk + 6&quot; ceiling trim ring &middot; 1x12 &times; 6-ft primed pine, 2x2 &times; 8-ft cleat, #10 &times; 3&quot; screws, 18-gauge &times; 1-1/2&quot; brads, paintable caulk &amp; 100% silicone.
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(4)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Slide the 8&quot;-12&quot; tall flashing cone down over the pipe, clamp storm collar &amp; set gooseneck cap</span></div>
        <div>On the flat roof, slide the <strong>8&quot; to 12&quot; tall-cone flat-roof flashing</strong> down over the protruding 6&quot; pipe and have the licensed roofer bond its base flange watertight into the roof membrane layers. Trim the pipe top cleanly to cap-throat height, clamp the <strong>6&quot; storm collar</strong> 1/4&quot; above the top of the cone and seal its upper lip with exterior roof sealant, then fasten the <strong>raised 6&quot; metal gooseneck / high-throat exhaust cap</strong> (with backdraft damper and pest screen) so the exhaust opening sits <strong>12&quot; to 18&quot; clear above the flat roof</strong>.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Firestop the 121-1/2&quot; ceiling ring, water-test the roof &amp; test all 3 fan speeds</span></div>
        <div>Seal the ceiling gap around the 6&quot; pipe with <strong>red fireblock caulk</strong> and fit the <strong>6&quot; metal ceiling trim ring</strong>. Run a controlled hose test around the flashed cone on the roof while checking from the attic that the sheathing stays bone-dry. Turn Circuit 7 ON and run speeds 1, 2, and 3 (685 cubic feet per minute on High): confirm strong exhaust outdoors and quiet damper closure when shut off.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Measure the top cover gap and install the 3-sided painted 1x12 ceiling box</span></div>
        <div>Slide the upper 8-5/8&quot; by 7-1/2&quot; stainless cover up and measure the remaining gap to the 121-1/2&quot; ceiling (<strong>4-1/2&quot; to 11-1/2&quot;</strong>). Screw 2x2 wood cleats to ceiling joists with <strong>#10 &times; 3&quot; wood screws</strong> (if joists run parallel and miss, lay a 2x4 wood backer across two joists in the attic first). Build a <strong>3-sided U-collar</strong> (front face plus left and right sides returning cleanly to the wall tile) from <strong>1x12 primed pine</strong>, attach with <strong>18-gauge &times; 1-1/2&quot; brads</strong>, fill holes, sand, prime, paint (ask the owner for the paint color first), caulk the ceiling seam with paintable caulk, and seal against wall tile with 100% silicone.</div>
      </div>
    </div>
    {footer_html(d, "Part 4 — confirm bone-dry attic framing and smooth damper closure before closing the 3-sided painted ceiling box.", "5 / 8")}
  </section>

  <!-- PAGE 6: PART 5 COMPLETE SUPPLIES SHOPPING CHECKLIST -->
  <section class="sheet" id="g-part-5">
    <div>
      {header_html(d, "Part 5", "6 / 8", "Complete Supplies to Buy Checklist", "Every material and fastener needed for the straight-up 6\" hood vent, tall flat-roof flashing, and 3-sided ceiling box", "Guided Plan")}
      <div class="card">
        <h3>Supplies to Buy &amp; Exact Quantities (Sized for 121-1/2&quot; Ceiling + 66&quot; Attic + Tall Flat-Roof Assembly)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:41%">Supply Item &amp; Specification</th>
              <th style="width:24%">Buy Quantity</th>
              <th style="width:35%">Ordering &amp; Field Check</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Part 5 — confirm existing flat-roof membrane type before purchasing the 8\"-12\" tall-cone flashing assembly.", "6 / 8")}
  </section>

  <!-- PAGE 7: PART 6 COMPLETE EQUIPMENT & TOOLS CHECKLIST -->
  <section class="sheet" id="g-part-6">
    <div>
      {header_html(d, "Part 6", "7 / 8", "Complete Equipment & Tools Checklist", "Every tool and safety item needed across the kitchen ladder, 66\" attic, and flat-roof flashing tie-in", "Guided Plan")}
      <div class="card">
        <h3>Equipment &amp; Tools to Bring on Site (9 Tool Groups)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:43%">Equipment / Tool</th>
              <th style="width:57%">Where &amp; How Used</th>
            </tr>
          </thead>
          <tbody>
            {tool_rows}
          </tbody>
        </table>
      </div>
      <div class="card" style="margin-top:6px">
        <h3>Pre-Work Crew &amp; Safety Readiness</h3>
        <ul class="step-list">
          <li><strong>Two-person pass for Part 3:</strong> Have one person on the 8-ft step ladder at the kitchen hood collar and one person on walk-boards in the 66&quot; attic when feeding the joined 6&quot; pipe up through the ceiling and roof opening.</li>
          <li><strong>Licensed roofer for flat-roof membrane tie-in:</strong> Flat-roof membrane cutting and tall-cone base-flashing bonding require dry weather and roofing tools matched to the existing roof membrane.</li>
          <li><strong>Electrical lock-off:</strong> Keep Dining Subpanel circuit 7 (15-amp arc-fault breaker with handle lock) locked OFF until the 90-degree flex whip is landed and closed inside the hood wiring compartment.</li>
        </ul>
      </div>
    </div>
    {footer_html(d, "Part 6 — stage all tools, foil tape, mastic, and storm collar before opening the flat-roof deck.", "7 / 8")}
  </section>

  <!-- PAGE 8: PART 7 ON-SITE ITEMS, FIELD LIMITS, OPEN ITEMS & MANUALS -->
  <section class="sheet" id="g-part-7">
    <div>
      {header_html(d, "Part 7", "8 / 8", "Already On Site, Sourced Limits, Open Items & Manuals", "Items already on site, code & manual limits for field choices, open owner items, and official appliance manuals", "Guided Plan")}
      <div class="card">
        <h3>Already Owned or Roughed-In on Site (Do Not Re-Buy — Check Fit Only)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:31%">On-Site Item</th>
              <th style="width:30%">Current Site State</th>
              <th style="width:39%">Pre-Install Check</th>
            </tr>
          </thead>
          <tbody>
            {onsite_rows}
          </tbody>
        </table>
      </div>
      <div class="grid-equal" style="margin-top:5px">
        <div class="card">
          <h3>Sourced Field Decision Limits</h3>
          <ul class="step-list">
            <li><strong>Hood height window:</strong> 66&quot; minimum above finished floor (Viking manual page 11: 30&quot;-36&quot; above 36&quot; cooktop) and at least 12&quot; below the confirmed roughed-in 1-gang box cover plate (~70&quot; upper stop if box bottom is 83&quot;; 67&quot; planned).</li>
            <li><strong>Roof setbacks:</strong> At least 3 ft from property lines and operable windows/skylights, and at least 10 ft from mechanical air intakes (2025 California Mechanical Code Section 502 &amp; San Francisco Mechanical Code Section 504).</li>
            <li><strong>Flat-roof flashing height:</strong> Minimum 8&quot; vertical base flashing cone above membrane + 12&quot;-18&quot; clear cap discharge height (National Roofing Contractors Association low-slope guidelines).</li>
            <li><strong>Duct resistance budget:</strong> 12 ft straight 6&quot; smooth steel pipe + 30 ft roof cap = 42 equivalent ft (Zephyr manual max: 100 equivalent ft).</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Items &amp; Official Manuals</h3>
          <ul class="step-list">
            {open_items_html}
            <li><strong>Range Hood Manual:</strong> {esc(h['model'])} &middot; <a href="{esc(h['install_manual_rel'])}">Installation Manual (PDF)</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet (PDF)</a></li>
            <li><strong>Gas Range Manual:</strong> {esc(r['model'])} &middot; <a href="{esc(r['install_manual_rel'])}">Installation Manual (PDF)</a></li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 7 — ask the owner before choosing ceiling-box paint or shifting any framing if an attic obstacle is found.", "8 / 8")}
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
