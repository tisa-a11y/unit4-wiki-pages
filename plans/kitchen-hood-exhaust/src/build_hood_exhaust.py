#!/usr/bin/env python3
"""Deterministic R3 HTML + SVG Builder Plan & Dedicated Guided Plan generator
for Unit 4 Kitchen Hood Exhaust & Flat-Roof Penetration (`plans/kitchen-hood-exhaust/`).

Reads `src/hood-exhaust-data.json` and emits:
  - `../builder-en.html` (5 Letter sheets: HE-01..HE-05)
  - `../guided-en.html`  (9 Letter sheets: Part 0..Part 8 dedicated vent & roof penetration guide)

R3 Upgrades (Resolving 100% of Claude Opus 5.5 3-Role Review):
  - Stick-by-stick 5-ft pipe installation (bottom section from kitchen, middle section + flush-to-lath
    between-joist 2x4 ceiling-box blocking in 66" attic, top section lowered from flat roof; trim to 14" above deck).
  - Closed 3-sided ceiling-box cut list (1x14 primed pine -> 10-3/8" front + two 7-5/8" side returns x [gap + 1" lap],
    three 2x2 cleats with #10 x 3-1/2" wood screws, prime all 6 faces -> nail -> fill -> caulk ceiling -> sand ->
    paint -> cure -> 100% silicone at wall tile) + dedicated Guided Part 5 page & cut-size SVG diagram.
  - Stainless 8-5/8" x 7-1/2" telescoping chimney covers drawn & introduced cleanly on HE-01, Part 0, and Part 5.
  - Tape-readable feet-and-inches (11 ft 3 in to 12 ft 7 in; 11 ft 10-3/4 in nominal), complete HE-01 Terms Key,
    0 internal codes/acronyms/stick numbers/backend filenames on Guided sheets, single unambiguous rafter stop rule,
    and honest LOCKED vs RECOMMENDED/OPEN site-state claims.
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
  line-height: 1.31;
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
  padding: 0.17in 0.20in;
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
  font-size: 11.6pt;
  font-weight: 800;
  color: #102e29;
  margin: 1px 0 0;
  line-height: 1.15;
}
.tblock-sub {
  font-size: 8.3pt;
  color: #354c48;
  margin-top: 2px;
}
.tblock-meta {
  text-align: right;
  min-width: 1.95in;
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
  font-size: 8.2pt;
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
  line-height: 1.26;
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
  padding: 5px 7px;
  background: #fbfdfc;
  margin-bottom: 5px;
}
.card h3 {
  margin: 0 0 3px;
  font-size: 9.1pt;
  font-weight: 800;
  color: #143b35;
}
.card p {
  margin: 0 0 4px;
  font-size: 8.2pt;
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
  font-size: 8.2pt;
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
.facing-cue {
  background: #e8f3f0;
  border-left: 4pt solid #0f6659;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 8.3pt;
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
  font-size: 8.3pt;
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
  font-size: 8.3pt;
  flex-shrink: 0;
}
.g-title {
  font-size: 9.0pt;
  font-weight: 800;
  color: #102e29;
}
.g-meta {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  font-size: 8.1pt;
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
    """Equal-scale (scaleX === scaleY = 1.92 units/in -> 1:48 [1/4" = 1'-0"] on Letter)
    vertical section from floor (0") through 121-1/2" ceiling, 66" attic, 8"-12" tall flat-roof
    flashing cone, storm collar, and raised 6" gooseneck damper cap (227" top).
    Includes South 0" / North 66-1/4" landmarks, compass badge, and explicit 8-5/8" stainless cover callout.
    """
    k = 1.92
    x0 = 42.0
    y0 = 462.0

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
    y_cov_top = Y(112)
    y_ceil = Y(121.5)
    y_attic_fl = Y(130.5)
    y_attic_top = Y(196.5)
    y_roof_top = Y(206.5)
    y_cone_top = Y(216.5)
    y_cap_throat = Y(220.5)
    y_cap_top = Y(227.0)

    aff_lbl = "above floor" if plain_guided else "AFF"

    return f"""<svg viewBox="0 0 356 500" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale vertical section of straight-up 6 inch hood exhaust, stainless chimney cover, 66 inch attic, and tall flat-roof flashing">
  <defs>
    <pattern id="soilHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#9fb0ac" stroke-width="1.2"/>
    </pattern>
  </defs>

  <!-- Header & Compass Orientation -->
  <text x="8" y="14" font-size="11.3" font-weight="700" fill="#143b35">Facing West: South 0&quot; Left | North 66-1/4&quot; Right</text>

  <!-- Flat-roof framing & membrane band -->
  <rect x="22" y="{y_roof_top}" width="164" height="{round(y_attic_top - y_roof_top, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="18" y1="{y_roof_top}" x2="190" y2="{y_roof_top}" stroke="#143b35" stroke-width="2.4"/>

  <!-- Recorded 66" Attic Clear Cavity -->
  <rect x="26" y="{y_attic_top}" width="156" height="{round(y_attic_fl - y_attic_top, 1)}" fill="#f6faf9" stroke="#9ab3ae" stroke-width="1"/>
  <text x="34" y="{round((y_attic_top + y_attic_fl)/2 - 4, 1)}" font-size="11.2" font-weight="700" fill="#143b35">66&quot; Attic</text>
  <text x="34" y="{round((y_attic_top + y_attic_fl)/2 + 10, 1)}" font-size="11.0" fill="#3f5854">5 ft 6 in</text>

  <!-- Ceiling joists band -->
  <rect x="22" y="{y_attic_fl}" width="164" height="{round(y_ceil - y_attic_fl, 1)}" fill="url(#soilHatch)" stroke="#35524d" stroke-width="1.3"/>
  <line x1="22" y1="{y_ceil}" x2="186" y2="{y_ceil}" stroke="#143b35" stroke-width="2.1"/>

  <!-- Kitchen West Wall Bay -->
  <rect x="{x0}" y="{y_ceil}" width="{wall_w}" height="{round(y_floor - y_ceil, 1)}" fill="#ffffff" stroke="#143b35" stroke-width="1.7"/>

  <!-- Base cabinets & 30" Viking range (2-line label so zero squeeze on divider lines) -->
  <rect x="{X(0)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(9)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>
  <rect x="{X(18)}" y="{y_ctop}" width="{round(30*k, 1)}" height="{round(36*k, 1)}" fill="#dce4e8" stroke="#1c2a33" stroke-width="1.5"/>
  <text x="{cl_x}" y="{Y(22)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#132026">30&quot;</text>
  <text x="{cl_x}" y="{Y(10)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#132026">Range</text>
  <rect x="{X(48)}" y="{y_ctop}" width="{round(18*k, 1)}" height="{round(36*k, 1)}" fill="#e5eeec" stroke="#284c46" stroke-width="1.2"/>
  <text x="{X(57)}" y="{Y(17)}" text-anchor="middle" font-size="11.0" font-weight="700" fill="#1c3d38">18&quot;</text>

  <!-- Floor line -->
  <line x1="18" y1="{y_floor}" x2="190" y2="{y_floor}" stroke="#102e29" stroke-width="2.4"/>

  <!-- 8-5/8" Stainless Chimney Cover (drawn as visible outer sleeve around pipe) -->
  <rect x="{X(28.69)}" y="{y_cov_top}" width="{round(8.625*k, 1)}" height="{round(y_hcol - y_cov_top, 1)}" fill="#d8e1e8" stroke="#2d3b42" stroke-width="1.6"/>

  <!-- 3-sided painted rectangular ceiling box lapping 1" over stainless cover top -->
  <rect x="{X(27.8)}" y="{y_ceil}" width="{round(10.4*k, 1)}" height="{round(Y(111) - y_ceil, 1)}" fill="#fef6e2" stroke="#9e6416" stroke-width="1.5"/>

  <!-- Continuous Straight-Up 6" Rigid Galvanized Duct inside cover & attic -->
  <rect x="{duct_l}" y="{y_cap_throat}" width="{duct_w}" height="{round(y_hcol - y_cap_throat, 1)}" fill="#cbe7e1" fill-opacity="0.72" stroke="#0b6154" stroke-width="1.8" stroke-dasharray="4 2"/>

  <!-- Attic hanger straps -->
  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_fl - 7, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_fl - 7, 1)}" stroke="#0b6154" stroke-width="2.1"/>
  <line x1="{round(duct_l - 9, 1)}" y1="{round(y_attic_top + 9, 1)}" x2="{round(duct_l + duct_w + 9, 1)}" y2="{round(y_attic_top + 9, 1)}" stroke="#0b6154" stroke-width="2.1"/>

  <!-- Tall-cone flat-roof flashing + storm collar + raised gooseneck damper cap -->
  <line x1="{round(cl_x - 22, 1)}" y1="{y_roof_top}" x2="{round(cl_x + 22, 1)}" y2="{y_roof_top}" stroke="#9e6416" stroke-width="3.0"/>
  <polygon points="{round(cl_x - 14, 1)},{y_roof_top} {round(cl_x + 14, 1)},{y_roof_top} {round(cl_x + 7, 1)},{y_cone_top} {round(cl_x - 7, 1)},{y_cone_top}" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <line x1="{round(cl_x - 9, 1)}" y1="{round(y_cone_top - 1.5, 1)}" x2="{round(cl_x + 9, 1)}" y2="{round(y_cone_top - 1.5, 1)}" stroke="#7a4206" stroke-width="2.2"/>
  <path d="M {round(cl_x - 6, 1)} {y_cap_throat} L {round(cl_x - 6, 1)} {y_cap_top} L {round(cl_x + 15, 1)} {y_cap_top} L {round(cl_x + 17, 1)} {round(y_cap_throat + 5, 1)} L {round(cl_x + 6, 1)} {round(y_cap_throat + 5, 1)}" fill="#d5e5e2" stroke="#102e29" stroke-width="1.7"/>

  <!-- Zephyr Savona 30" Hood Canopy -->
  <polygon points="{X(18.06)},{y_hbot} {X(47.94)},{y_hbot} {X(37.31)},{y_hcol} {X(28.69)},{y_hcol}" fill="#cfd8de" stroke="#132026" stroke-width="1.7"/>

  <!-- 1-gang hood electrical box -->
  <rect x="{X(34.25)}" y="{y_hbox_hi}" width="{round(2.0*k, 1)}" height="{round(3.0*k, 1)}" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>

  <!-- Plumb centerline -->
  <line x1="{cl_x}" y1="{round(y_cap_top - 2, 1)}" x2="{cl_x}" y2="{Y(36)}" stroke="#0b6154" stroke-width="1" stroke-dasharray="5 3"/>

  <!-- Right-side callouts (x=196..352, all >= 11.0 => >= 8.5pt printed) -->
  <line x1="{round(cl_x + 17, 1)}" y1="{round(y_cap_top + 4, 1)}" x2="192" y2="36" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="35" font-size="11.2" font-weight="700" fill="#102e29">Gooseneck 6&quot; cap</text>
  <text x="196" y="48" font-size="11.0" fill="#7a4206">12&quot;-18&quot; above roof</text>
  <text x="196" y="61" font-size="11.0" fill="#9e6416">8&quot;-12&quot; tall cone</text>

  <line x1="{round(duct_l + duct_w, 1)}" y1="{round((y_attic_top + y_attic_fl)/2, 1)}" x2="192" y2="120" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="118" font-size="11.2" font-weight="700" fill="#0b6154">Straight 6&quot; pipe</text>
  <text x="196" y="131" font-size="11.0" fill="#3f5854">no elbows (3 x 5-ft)</text>

  <line x1="186" y1="{y_ceil}" x2="192" y2="196" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="196" font-size="11.1" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot;</text>

  <line x1="{X(38.2)}" y1="{round((y_ceil + Y(111))/2, 1)}" x2="192" y2="226" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="226" font-size="11.1" font-weight="700" fill="#9e6416">3-sided wood box</text>

  <line x1="{X(37.3)}" y1="{Y(98)}" x2="192" y2="256" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="256" font-size="11.1" font-weight="700" fill="#2d3b42">8-5/8&quot; steel cover</text>

  <line x1="{X(36.3)}" y1="{round((y_hbox_hi + y_hbox_lo)/2, 1)}" x2="192" y2="288" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="287" font-size="11.1" font-weight="700" fill="#166944">1-gang hood box</text>
  <text x="196" y="300" font-size="11.0" fill="#3f5854">Roughed in (~83&quot;-86&quot;)</text>

  <line x1="{X(47.94)}" y1="{y_hbot}" x2="192" y2="{y_hbot}" stroke="#47635e" stroke-width="1"/>
  <text x="196" y="{round(y_hbot - 1, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Hood 67&quot; {aff_lbl}</text>
  <text x="196" y="{round(y_hbot + 12, 1)}" font-size="11.0" fill="#3f5854">Collar at 77-3/4&quot;</text>

  <text x="196" y="{round(y_ctop + 4, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Cooktop 36&quot;</text>
  <text x="196" y="{round(y_floor - 2, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Floor 0&quot;</text>

  <!-- South/Center/North landmarks & 24" scale bar -->
  <text x="{X(0)}" y="478" font-size="11.0" font-weight="700" fill="#143b35">0&quot; S</text>
  <text x="{cl_x}" y="491" text-anchor="middle" font-size="11.0" font-weight="700" fill="#0b6154">33&quot; center</text>
  <text x="{X(66.25)}" y="478" text-anchor="end" font-size="11.0" font-weight="700" fill="#143b35">66-1/4&quot; N</text>
  <line x1="198" y1="487" x2="{round(198 + 24*k, 1)}" y2="487" stroke="#102e29" stroke-width="2.2"/>
  <line x1="198" y1="482" x2="198" y2="492" stroke="#102e29" stroke-width="1.6"/>
  <line x1="{round(198 + 12*k, 1)}" y1="483" x2="{round(198 + 12*k, 1)}" y2="491" stroke="#102e29" stroke-width="1.3"/>
  <line x1="{round(198 + 24*k, 1)}" y1="482" x2="{round(198 + 24*k, 1)}" y2="492" stroke="#102e29" stroke-width="1.6"/>
  <text x="{round(198 + 24*k + 6, 1)}" y="491" font-size="11.0" font-weight="700" fill="#102e29">24&quot; scale</text>
</svg>"""


def svg_shroud_cutaway() -> str:
    """Equal-scale 1:6 (2" = 1'-0") top-down cutaway inside 8-5/8" W x 7-1/2" D stainless chimney cover."""
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale top-down cutaway inside 8-5/8 inch by 7-1/2 inch chimney cover">
  <text x="8" y="14" font-size="10.5" font-weight="700" fill="#143b35">Top-Down Inside 8-5/8&quot; x 7-1/2&quot; Cover</text>

  <rect x="10" y="22" width="272" height="22" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="10" y1="44" x2="282" y2="44" stroke="#102e29" stroke-width="2.2"/>
  <text x="14" y="37" font-size="10.0" fill="#2c4540">Wall + 1&quot; backer/tile</text>

  <rect x="58.5" y="44" width="115" height="100" fill="#e9eff2" stroke="#102e29" stroke-width="2"/>
  <line x1="116" y1="20" x2="116" y2="154" stroke="#0b6154" stroke-width="1" stroke-dasharray="4 3"/>

  <circle cx="116" cy="94" r="40" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.1"/>
  <text x="116" y="92" text-anchor="middle" font-size="10.5" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="116" y="105" text-anchor="middle" font-size="10.0" fill="#1c3d38">33&quot; center</text>

  <rect x="132.7" y="22" width="26.6" height="22" fill="#d8f2e5" stroke="#166944" stroke-width="1.8"/>
  <rect x="129.5" y="41" width="33" height="4.5" fill="#166944"/>

  <line x1="160" y1="34" x2="177" y2="56" stroke="#166944" stroke-width="1"/>
  <text x="180" y="59" font-size="10.2" font-weight="700" fill="#166944">HD-1 1-gang</text>
  <text x="180" y="72" font-size="10.0" fill="#354c48">35-1/4&quot; from S</text>
  <text x="180" y="85" font-size="10.0" fill="#7a4206">7/8&quot; to 1-3/4&quot;</text>
  <text x="180" y="98" font-size="10.0" font-weight="700" fill="#7a4206">Whip BEFORE</text>
  <text x="180" y="111" font-size="10.0" font-weight="700" fill="#7a4206">6&quot; pipe goes in</text>

  <text x="116" y="166" text-anchor="middle" font-size="10.2" font-weight="700" fill="#102e29">8-5/8&quot; W x 7-1/2&quot; D cover</text>
  <line x1="16" y1="188" x2="96" y2="188" stroke="#102e29" stroke-width="2.2"/>
  <line x1="16" y1="183" x2="16" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <line x1="96" y1="183" x2="96" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <text x="103" y="192" font-size="10.2" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_flat_roof_flashing_detail(wide: bool = False) -> str:
    """Section detail of tall-cone flat-roof flashing (8"-12"), storm collar, and raised 6" gooseneck cap."""
    if wide:
        return """<svg viewBox="0 0 600 184" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, storm collar, raised 6 inch gooseneck damper cap, and attic rafter strap">
  <rect x="6" y="4" width="588" height="176" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="22" font-size="11.4" font-weight="700" fill="#143b35">Flat-Roof Tall Flashing Cone (8&quot;-12&quot;), Storm Collar &amp; Gooseneck Cap (Diagram — not to scale)</text>

  <rect x="150" y="46" width="40" height="128" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="88" y1="118" x2="252" y2="118" stroke="#9e6416" stroke-width="3.6"/>
  <polygon points="116,118 224,118 194,78 146,78" fill="#fcecd2" stroke="#9e6416" stroke-width="1.7"/>
  <polygon points="140,77 200,77 193,70 147,70" fill="#f5d19b" stroke="#7a4206" stroke-width="1.6"/>

  <path d="M 146 66 L 146 28 L 236 28 L 246 58 L 194 58" fill="#d5e5e2" stroke="#102e29" stroke-width="1.9"/>
  <line x1="198" y1="34" x2="214" y2="54" stroke="#b86b11" stroke-width="2.3"/>
  <line x1="238" y1="58" x2="242" y2="38" stroke="#35524d" stroke-width="1.4" stroke-dasharray="2 2"/>

  <line x1="258" y1="58" x2="258" y2="118" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="253" y1="58" x2="263" y2="58" stroke="#7a4206" stroke-width="1.5"/>
  <line x1="253" y1="118" x2="263" y2="118" stroke="#7a4206" stroke-width="1.5"/>
  <text x="267" y="92" font-size="10.8" font-weight="700" fill="#7a4206">12&quot;-18&quot;</text>

  <rect x="54" y="118" width="232" height="6" fill="#3a4c49"/>
  <rect x="54" y="124" width="232" height="9" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="76" y="133" width="24" height="40" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="240" y="133" width="24" height="40" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <line x1="100" y1="154" x2="240" y2="154" stroke="#0b6154" stroke-width="2.6"/>
  <circle cx="100" cy="154" r="3" fill="#102e29"/>
  <circle cx="240" cy="154" r="3" fill="#102e29"/>

  <line x1="244" y1="42" x2="316" y2="42" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="41" font-size="11.0" font-weight="700" fill="#102e29">Raised 6&quot; metal gooseneck damper cap</text>
  <text x="322" y="55" font-size="10.5" fill="#7a4206">12&quot;-18&quot; clear above roof + 1/4&quot;-1/2&quot; mesh</text>

  <line x1="201" y1="74" x2="316" y2="76" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="79" font-size="10.8" font-weight="700" fill="#7a4206">6&quot; storm collar + sealant 1/4&quot; above cone</text>

  <line x1="214" y1="102" x2="316" y2="104" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="107" font-size="10.8" font-weight="700" fill="#9e6416">8&quot;-12&quot; tall cone over pipe (trim pipe to 14&quot;)</text>

  <line x1="265" y1="154" x2="316" y2="146" stroke="#5b736e" stroke-width="1"/>
  <text x="322" y="147" font-size="10.8" font-weight="700" fill="#0b6154">1-1/2&quot; strap screwed to rafter sides</text>
  <text x="322" y="161" font-size="10.5" fill="#354c48">Never drive screws upward into roof deck</text>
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
  <text x="152" y="124" font-size="10.0" fill="#354c48">(pipe trimmed to 14&quot;)</text>

  <line x1="139" y1="164" x2="149" y2="158" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="159" font-size="10.1" font-weight="700" fill="#0b6154">Strap to rafter sides</text>
  <text x="152" y="172" font-size="10.0" fill="#354c48">no roof-deck screws</text>
</svg>"""


def svg_ceiling_box_cut_diagram() -> str:
    """Dedicated Part 5 top-down & front/side cut-size diagram for the 3-sided 1x14 painted ceiling box
    and three 2x2 ceiling cleats around the 8-5/8" x 7-1/2" stainless chimney cover.
    """
    return """<svg viewBox="0 0 600 186" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Top-down plan and cut sizes of 3-sided 1x14 painted ceiling box and 2x2 ceiling cleats">
  <rect x="6" y="4" width="588" height="178" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="22" font-size="11.3" font-weight="700" fill="#143b35">Top-Down Plan at Ceiling: 3-Sided 3/4&quot; Pine Box &amp; 2x2 Cleats (Diagram — not to scale)</text>

  <!-- Tiled range wall at top (y=32..50) -->
  <rect x="28" y="32" width="256" height="18" fill="#e5eeec" stroke="#35524d" stroke-width="1.3"/>
  <line x1="28" y1="50" x2="284" y2="50" stroke="#102e29" stroke-width="2.3"/>
  <text x="156" y="45" text-anchor="middle" font-size="10.6" font-weight="700" fill="#143b35">Tiled West Range Wall</text>

  <!-- 2 Side Returns (7-5/8" deep x 3/4" thick): left x=84..96, right x=216..228, y=50..138 -->
  <rect x="84" y="50" width="12" height="88" fill="#fcecd2" stroke="#9e6416" stroke-width="1.6"/>
  <rect x="216" y="50" width="12" height="88" fill="#fcecd2" stroke="#9e6416" stroke-width="1.6"/>

  <!-- Front Face (10-3/8" wide x 3/4" thick, runs past both sides): x=84..228, y=138..150 -->
  <rect x="84" y="138" width="144" height="12" fill="#f5d19b" stroke="#7a4206" stroke-width="1.8"/>
  <text x="156" y="166" text-anchor="middle" font-size="10.8" font-weight="800" fill="#7a4206">Front board: 10-3/8&quot; wide (overlaps both sides)</text>

  <!-- 3 Inside 2x2 Ceiling Cleats (#10 x 3-1/2" wood screws): left, right, front -->
  <rect x="96" y="54" width="16" height="68" fill="#e2efe9" stroke="#166944" stroke-width="1.4" stroke-dasharray="3 2"/>
  <rect x="200" y="54" width="16" height="68" fill="#e2efe9" stroke="#166944" stroke-width="1.4" stroke-dasharray="3 2"/>
  <rect x="96" y="122" width="120" height="16" fill="#e2efe9" stroke="#166944" stroke-width="1.4" stroke-dasharray="3 2"/>

  <!-- Inner 8-5/8" x 7-1/2" Stainless Cover + 6" Pipe -->
  <rect x="102" y="52" width="108" height="82" fill="none" stroke="#2d3b42" stroke-width="1.6"/>
  <circle cx="156" cy="93" r="28" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.8"/>
  <text x="156" y="97" text-anchor="middle" font-size="10.6" font-weight="700" fill="#094a40">6&quot; Pipe</text>

  <!-- Right-side exact cut list x=304..584 -->
  <text x="304" y="48" font-size="11.0" font-weight="700" fill="#102e29">Exact 3-Sided Cut List (from 1x14 pine):</text>
  <text x="304" y="67" font-size="10.6" fill="#7a4206">1. Front face: 10-3/8&quot; wide x (gap + 1&quot; lap)</text>
  <text x="304" y="85" font-size="10.6" fill="#9e6416">2. Two side returns: 7-5/8&quot; deep x (gap + 1&quot; lap)</text>
  <text x="304" y="103" font-size="10.6" fill="#2d3b42">3. Inside clear: 8-7/8&quot; W x 7-5/8&quot; D (1/8&quot; play)</text>
  <text x="304" y="122" font-size="10.6" font-weight="700" fill="#166944">4. Three 2x2 ceiling cleats (#10 x 3-1/2&quot; screws):</text>
  <text x="304" y="139" font-size="10.5" fill="#354c48">Front cleat 8-7/8&quot; + two side cleats 6-1/8&quot;</text>
  <text x="304" y="157" font-size="10.5" fill="#5a3609">(If joists miss, screw into flush 2x4 attic blocking)</text>
</svg>"""


def svg_guided_step(step_no: int) -> str:
    """Full-width 600-unit viewBox diagrams for Guided Plan Parts 1..4 (~520 pt wide => 0.867 pt/unit).
    Every <text> uses font-size >= 10.5 (prints >= 9.1 pt). Zero outline crossings or overlaps.
    """
    if step_no == 1:
        return """<svg viewBox="0 0 600 186" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hang hood, connect Circuit 7 90-degree whip first, and drop plumb bob through existing 6 inch ceiling hole">
  <rect x="6" y="4" width="588" height="178" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="40" y="24" font-size="10.8" font-weight="700" fill="#102e29">Ceiling 121-1/2&quot; above floor (Diagram — not to scale)</text>
  <line x1="36" y1="36" x2="356" y2="36" stroke="#102e29" stroke-width="2.4"/>
  <rect x="184" y="31" width="36" height="10" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8"/>
  <line x1="202" y1="41" x2="202" y2="106" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="202" cy="100" r="4.5" fill="#0b6154"/>

  <polygon points="132,126 272,126 230,106 174,106" fill="#cfd8de" stroke="#102e29" stroke-width="1.8"/>
  <text x="202" y="142" text-anchor="middle" font-size="10.8" font-weight="700" fill="#102e29">Zephyr 30&quot; Hood (67&quot; planned)</text>

  <!-- 1-gang box offset proportional 2-1/4" north of 33" center -->
  <rect x="210" y="76" width="12" height="18" fill="#d8f2e5" stroke="#166944" stroke-width="1.6"/>
  <path d="M 216 94 L 216 106" stroke="#166944" stroke-width="2.2"/>

  <line x1="52" y1="168" x2="202" y2="168" stroke="#143b35" stroke-width="1.8"/>
  <line x1="52" y1="162" x2="52" y2="174" stroke="#143b35" stroke-width="2"/>
  <line x1="202" y1="162" x2="202" y2="174" stroke="#143b35" stroke-width="2"/>
  <text x="127" y="162" text-anchor="middle" font-size="10.6" font-weight="800" fill="#143b35">33&quot; from south corner (0&quot;)</text>

  <line x1="222" y1="38" x2="366" y2="48" stroke="#5b736e" stroke-width="1"/>
  <text x="372" y="50" font-size="11.0" font-weight="700" fill="#7a4206">Existing 6&quot; ceiling hole</text>
  <text x="372" y="64" font-size="10.5" fill="#354c48">Drop plumb bob to 6&quot; hood collar</text>

  <line x1="224" y1="85" x2="366" y2="98" stroke="#166944" stroke-width="1"/>
  <text x="372" y="100" font-size="10.8" font-weight="700" fill="#166944">1-gang box at 35-1/4&quot; from south</text>
  <text x="372" y="114" font-size="10.5" fill="#7a4206">Connect 90-deg whip BEFORE 6&quot; pipe</text>
  <text x="372" y="128" font-size="10.5" fill="#354c48">Measure height (~83&quot;-86&quot;); stay 12&quot; below</text>
</svg>"""
    if step_no == 2:
        return """<svg viewBox="0 0 600 176" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Verify flat-roof setbacks and surface type, then cut single 6-1/2 inch round opening between rafters">
  <rect x="6" y="4" width="588" height="168" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="22" font-size="11.2" font-weight="700" fill="#143b35">Single 6-1/2&quot; Roof Cut Between Rafters (Diagram — not to scale)</text>

  <rect x="38" y="60" width="256" height="8" fill="#3a4c49"/>
  <rect x="38" y="68" width="256" height="10" fill="#e5dcd0" stroke="#7c7060" stroke-width="1"/>
  <rect x="68" y="78" width="24" height="54" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>
  <rect x="236" y="78" width="24" height="54" fill="#efe6d8" stroke="#7c7060" stroke-width="1.3"/>

  <!-- Plumb dashed line stops at y=138 cleanly ABOVE label at y=156 so zero line-text overlap -->
  <rect x="144" y="58" width="40" height="22" fill="#fff3d6" stroke="#b86b11" stroke-width="1.8" stroke-dasharray="4 2"/>
  <line x1="164" y1="32" x2="164" y2="138" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="164" y="156" text-anchor="middle" font-size="10.6" font-weight="700" fill="#0b6154">Plumb mark across 66&quot; attic</text>

  <text x="314" y="48" font-size="10.9" font-weight="700" fill="#102e29">1. Dry weather + owner go check</text>
  <text x="314" y="68" font-size="10.8" fill="#354c48">2. At least 3 ft from lot lines &amp; windows</text>
  <text x="314" y="88" font-size="10.8" fill="#354c48">3. At least 10 ft from outside air intakes</text>
  <text x="314" y="108" font-size="10.8" font-weight="700" fill="#9e6416">4. Match tall cone to flat-roof surface</text>
  <text x="314" y="128" font-size="10.8" font-weight="700" fill="#7a4206">5. Cut 6-1/2&quot; hole between rafters only</text>
  <text x="314" y="146" font-size="10.5" fill="#5a3609">(If rafter hits plumb mark, stop &amp; ask owner)</text>
</svg>"""
    if step_no == 3:
        return """<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Assemble three 5-foot 26-gauge 6 inch pipe sections one at a time across kitchen, 66 inch attic, and roof">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="18" y="21" font-size="11.1" font-weight="700" fill="#143b35">Build Pipe One 5-Foot Section at a Time (Diagram — not to scale)</text>
  <line x1="38" y1="46" x2="294" y2="46" stroke="#102e29" stroke-width="2.4"/>
  <text x="42" y="38" font-size="10.7" font-weight="700" fill="#102e29">Flat roof deck</text>
  <line x1="38" y1="126" x2="294" y2="126" stroke="#102e29" stroke-width="2.0"/>
  <text x="44" y="84" font-size="10.8" font-weight="700" fill="#143b35">66&quot; clear attic</text>
  <text x="44" y="99" font-size="10.5" fill="#354c48">(5 ft 6 in cavity)</text>

  <rect x="196" y="24" width="36" height="142" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="193" y1="70" x2="235" y2="70" stroke="#b86b11" stroke-width="2.5"/>
  <line x1="193" y1="116" x2="235" y2="116" stroke="#b86b11" stroke-width="2.5"/>
  <line x1="168" y1="58" x2="260" y2="58" stroke="#0b6154" stroke-width="2.5"/>
  <line x1="168" y1="120" x2="260" y2="120" stroke="#0b6154" stroke-width="2.5"/>

  <line x1="234" y1="34" x2="308" y2="38" stroke="#5b736e" stroke-width="1"/>
  <text x="314" y="41" font-size="10.8" font-weight="700" fill="#0b6154">3. Top section: lower from roof (14&quot;-18&quot; up)</text>

  <line x1="236" y1="70" x2="308" y2="69" stroke="#5b736e" stroke-width="1"/>
  <text x="314" y="72" font-size="10.6" font-weight="700" fill="#7a4206">2. Middle section: join &amp; strap inside attic</text>

  <line x1="234" y1="98" x2="308" y2="100" stroke="#5b736e" stroke-width="1"/>
  <text x="314" y="103" font-size="10.6" fill="#354c48">Three 1/2&quot; screws + metal foil tape &amp; mastic</text>

  <line x1="234" y1="148" x2="308" y2="132" stroke="#5b736e" stroke-width="1"/>
  <text x="314" y="134" font-size="10.8" font-weight="700" fill="#0b6154">1. Bottom section: push up from kitchen first</text>
  <text x="314" y="150" font-size="10.5" fill="#5a3609">Seat on 77-3/4&quot; collar; add 2x4 lath blocking</text>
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
    cb = d["geometry"]["ceiling_box_cuts"]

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
      {header_html(d, "HE-01", "1 / 5", "Straight-Up Roof Exhaust Section & Vertical Elevations", "Dedicated 6\" 26-gauge rigid duct straight through 121-1/2\" ceiling, 66\" attic, recommended 8\"-12\" tall cone & gooseneck cap", "Builder Plan")}
      <div class="hold-strip">
        <strong>Active Pre-Cut Hold:</strong> {esc(d['governing_hold'])} Do not cut a second ceiling hole and keep the old south-chase duct disconnected.
      </div>
      <div class="grid-2">
        <div>
          <div class="svg-frame">
            {svg_full_vertical_section(plain_guided=False)}
            <div class="svg-cap">
              <span>Equal X/Y scale 1:48 (1/4&quot; to 1 ft)</span>
              <span>Facing West &middot; North Right</span>
            </div>
          </div>
          <div class="terms-bar">
            <strong>Terms:</strong> <strong>AFF</strong> (above finished floor) &middot; <strong>AFCI</strong> (arc-fault breaker) &middot; <strong>AFUE</strong> (furnace efficiency) &middot; <strong>CFM</strong> (cubic feet/min) &middot; <strong>CMC</strong> (CA Mechanical Code) &middot; <strong>eq. ft</strong> (equivalent duct length) &middot; <strong>HD-1</strong> (hood 1-gang box) &middot; <strong>NRCA</strong> (National Roofing Contractors Assoc.) &middot; <strong>UL 181</strong> (listed duct tape/mastic)
          </div>
        </div>
        <div>
          <div class="card">
            <h3>Vertical Dimension Chain (Floor to Gooseneck Cap)</h3>
            <table class="sched">
              <thead><tr><th style="width:41%">Segment</th><th style="width:59%">Height / Span</th></tr></thead>
              <tbody>
                <tr><td>Finished floor datum</td><td>0&quot; AFF (add 3/4&quot; provisional off bare subfloor; verify floor buildup)</td></tr>
                <tr><td>Cooktop &amp; hood bottom</td><td>36&quot; cooktop; <strong>67&quot; AFF planned hood</strong> (66&quot; min; at least 12&quot; below HD-1 plate)</td></tr>
                <tr><td>Hood 6&quot; top collar</td><td>77-3/4&quot; AFF at 67&quot; hood bottom (10-3/4&quot; canopy height)</td></tr>
                <tr><td>Kitchen pipe &amp; cover</td><td><strong>43-3/4&quot;</strong> pipe rise inside 8-5/8&quot; &times; 7-1/2&quot; stainless cover + 3-sided box</td></tr>
                <tr><td>Ceiling joists + plaster</td><td><strong>9&quot; nominal</strong> (8&quot; to 10&quot;, check thickness at existing 6&quot; hole)</td></tr>
                <tr><td><strong>Recorded clear attic</strong></td><td><strong>66&quot; (5 ft 6 in)</strong> recorded near hatch (verify at 33&quot; plumb line)</td></tr>
                <tr><td>Flat-roof rafters + deck</td><td><strong>10&quot; nominal</strong> (8&quot; to 12&quot;, verify in field)</td></tr>
                <tr><td><strong>Tall cone + gooseneck</strong></td><td>Recommended <strong>8&quot;-12&quot; cone</strong> (8&quot; min NRCA) + <strong>12&quot;-18&quot; clear cap</strong> (14&quot; pipe rise)</td></tr>
                <tr><td><strong>Total straight 6&quot; pipe</strong></td><td><strong>11 ft 3 in to 12 ft 7 in</strong> (142-3/4&quot; / 11 ft 10-3/4 in nominal) &middot; <strong>3 x 5-ft, no elbows</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Appliances, Circuit 7 Box &amp; Maker Manuals</h3>
            <p><strong>Range Hood:</strong> {esc(h['model'])} ({esc(h['width_in'])} W &times; {esc(h['depth_in'])} D, {esc(h['airflow_cfm'])} CFM, 6&quot; vertical round outlet, 120 V / 415 W on Dining Subpanel circuit 7; 1-gang box HD-1 confirmed roughed-in) &middot; <a href="{esc(h['install_manual_rel'])}">Manual</a> ({esc(h['install_manual_print'])})</p>
            <p><strong>Gas Range:</strong> {esc(r['model'])} (30&quot; gas range, 1&quot; rear island trim; sets 30&quot;-36&quot; hood clearance above 36&quot; cooktop, manual page 11) &middot; <a href="{esc(r['install_manual_rel'])}">Manual</a> ({esc(r['install_manual_print'])})</p>
          </div>
          <div class="card">
            <h3>Equivalent-Length Check (Zephyr Limit: 100 eq. ft)</h3>
            <p><strong>12 ft</strong> straight 6&quot; 26-gauge smooth pipe + <strong>0 ft</strong> elbows + <strong>30 ft</strong> raised roof cap gives <strong>42 eq. ft</strong> (58 eq. ft margin).</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Equal horizontal and vertical scale; verify floor buildup, HD-1 box bottom, attic height at plumb line, and post-raise ceiling gap.", "1 / 5")}
  </section>

  <!-- SHEET HE-02 -->
  <section class="sheet" id="he-02">
    <div>
      {header_html(d, "HE-02", "2 / 5", "Shroud Cutaway, Section-by-Section Pipe Rise & 3-Sided Box Cuts", "Top-down HD-1 whip clearance, recommended 8\"-12\" tall cone + gooseneck cap, and exact 1x14 ceiling-box cut list", "Builder Plan")}
      <div class="grid-equal">
        <div class="svg-frame">
          {svg_shroud_cutaway()}
          <div class="svg-cap"><span>Equal scale 1:6 (2&quot; to 1 ft)</span><span>Top-down at 84&quot; AFF</span></div>
        </div>
        <div class="svg-frame">
          {svg_flat_roof_flashing_detail(wide=False)}
          <div class="svg-cap"><span>Diagram — not to scale</span><span>Recommended 8&quot;-12&quot; cone + cap</span></div>
        </div>
      </div>
      <div class="grid-equal" style="margin-top:5px">
        <div class="card">
          <h3>1. Chimney Shroud &amp; Confirmed Roughed-In HD-1 Whip</h3>
          <ul class="step-list">
            <li><strong>6&quot; pipe center:</strong> 33&quot; from south corner (spans 30&quot; to 36&quot;) inside the 8-5/8&quot; W &times; 7-1/2&quot; D stainless cover (1-5/16&quot; side, 3/4&quot; front/back play).</li>
            <li><strong>1-gang box HD-1:</strong> Confirmed roughed-in at 35-1/4&quot; from south (measure height: ~83&quot;-86&quot; AFF), set 1&quot; proud for 1/2&quot; backer + tile. Keep hood bottom at least 12&quot; below plate bottom (10-3/4&quot; canopy + 1-1/4&quot; whip room).</li>
            <li><strong>Land whip BEFORE pipe:</strong> Only 7/8&quot; to 1-3/4&quot; remains behind the 6&quot; pipe across 34-1/4&quot;-36-1/4&quot;. Hang hood on verified wood backing and land the 90-deg whip (from Kitchen Electrical Plan supplies) before setting pipe.</li>
          </ul>
        </div>
        <div class="card">
          <h3>2. Section-by-Section Pipe Rise &amp; Tall Flat-Roof Flashing</h3>
          <ul class="step-list">
            <li><strong>Build one 5-ft section at a time:</strong> A joined 14-ft pipe cannot tilt inside a 121-1/2&quot; room. Ease ceiling hole to 6-1/2&quot; if tight; push <strong>bottom 5-ft section</strong> up from kitchen &amp; seat on 77-3/4&quot; collar (check collar fit &amp; damper flaps); join <strong>middle 5-ft section</strong> in 66&quot; attic; lower <strong>top 5-ft section</strong> down from roof (projecting 14&quot;-18&quot; up). Screw (three #8 &times; 1/2&quot;), UL 181 tape &amp; mastic each joint as made; strap to joist/rafter sides (no roof-deck screws).</li>
            <li><strong>Recommended tall flashing &amp; cap:</strong> Slide 8&quot;-12&quot; tall cone over pipe &amp; bond to membrane; trim pipe to 14&quot; above roof; clamp &amp; seal 6&quot; storm collar 1/4&quot; above cone; mount raised 6&quot; gooseneck cap (12&quot;-18&quot; clear, 1/4&quot;-1/2&quot; mesh). Cover hole temporarily if work pauses.</li>
          </ul>
        </div>
      </div>
      <div class="card">
        <h3>3. Ceiling Firestop &amp; Recommended 3-Sided 1x14 Painted Wood Ceiling Box (Exact Cut List)</h3>
        <p>Seal 121-1/2&quot; ceiling gap with ASTM E814 red fireblock caulk + 6&quot; trim ring. Mount Zephyr upper wall bracket and lower/upper 8-5/8&quot; &times; 7-1/2&quot; stainless covers; measure ceiling gap (4-1/2&quot; to 11-1/2&quot;). <strong>Cleats &amp; blocking:</strong> if joists run parallel, fit <strong>2x4 blocking between joists</strong> flush down on ceiling lath and end-screw through joists during attic pass; screw three 2x2 cleats (<strong>8-7/8&quot; front + two 6-1/8&quot; sides</strong>) inside the 8-7/8&quot; &times; 7-5/8&quot; opening using <strong>#10 &times; 3-1/2&quot; wood screws</strong>. <strong>1x14 pine cuts (3/4&quot; thick, height of gap plus 1&quot; overlap):</strong> two side returns <strong>7-5/8&quot; deep</strong> + front face <strong>10-3/8&quot; wide</strong> (overlapping both side edges). Prime all 6 faces first, nail with 16-ga &times; 1-3/4&quot; finish nails, fill, caulk ceiling seam with paintable caulk, sand, apply final paint, let cure, then seal vertical tile joints with 100% silicone.</p>
      </div>
    </div>
    {footer_html(d, "Never cut a roof rafter: if a rafter sits on the 33\" plumb mark, stop and ask the owner before any framing or shift.", "2 / 5")}
  </section>

  <!-- SHEET HE-03 -->
  <section class="sheet" id="he-03">
    <div>
      {header_html(d, "HE-03", "3 / 5", "Supplies & Buy-Quantity Schedule (66\" Attic + Tall Roof Assembly)", "Complete materials takeoff for the straight-up 6\" hood exhaust, flat-roof penetration, and 3-sided 1x14 ceiling box", "Builder Plan")}
      <div class="card">
        <h3>Supplies to Buy (Sized for 121-1/2&quot; Ceiling + 66&quot; Attic + Recommended Tall Flat-Roof Assembly &amp; 1x14 Box)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:31%">Material &amp; Specification</th>
              <th style="width:20%">Net Required</th>
              <th style="width:24%">Buy Quantity</th>
              <th style="width:25%">Field &amp; Ordering Note</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Confirm existing flat-roof surface type before purchasing the tall-cone flashing; check on-hand fasteners before ordering.", "3 / 5")}
  </section>

  <!-- SHEET HE-04 -->
  <section class="sheet" id="he-04">
    <div>
      {header_html(d, "HE-04", "4 / 5", "Equipment & Tools Needed, On-Site Items & Flat-Roof Rules", "Complete tool loadout, verified vs planned on-site items, and CMC / NRCA flat-roof termination rules", "Builder Plan")}
      <div class="card">
        <h3>On-Site &amp; Companion-Plan Items (Verify State &amp; Fit Before Install)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:30%">Item</th>
              <th style="width:32%">Recorded Site State</th>
              <th style="width:38%">Pre-Install Field Check</th>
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
            <li><strong>Setbacks (2025 CMC Section 502 &amp; SFMC Section 504):</strong> At least 3 ft from property lines, at least 3 ft from operable windows/doors/skylights, and at least 10 ft from mechanical air intakes (or at least 3 ft above an intake within 10 ft).</li>
            <li><strong>Recommended tall flat-roof flashing (NRCA):</strong> Minimum 8&quot; vertical base flashing above roof membrane (8&quot;-12&quot; tall cone) + clamped storm collar + 12&quot;-18&quot; clear discharge height above roof. Licensed roofer performs membrane tie-in using cold adhesive/self-adhered plies or fire-watched torch work.</li>
            <li><strong>Rafter stop rule:</strong> Never cut a structural roof rafter; stop and ask owner if plumb mark hits a rafter.</li>
            <li><strong>Independent metal duct:</strong> 26-gauge smooth galvanized steel only (no flex, no plastic), separate from furnace Type B flue, bath fans, and old south-chase duct; 1/4&quot;-1/2&quot; pest mesh on cap.</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Stage temporary weather plug/tarp on roof whenever opening the flat-roof membrane.", "4 / 5")}
  </section>

  <!-- SHEET HE-05 -->
  <section class="sheet" id="he-05">
    <div>
      {header_html(d, "HE-05", "5 / 5", "Chronological Build Sequence, Field Measurements & Open Items", "Exact 8-step physical sequence from backing & tile check through stick-by-stick pipe rise, tall cone, and 3-sided box", "Builder Plan")}
      <div class="card">
        <h3>Chronological Installation Sequence (8 Physical Steps)</h3>
        <ol class="step-list">
          <li><strong>Verify wall backing, tile, HD-1 box height &amp; hang Zephyr hood:</strong> Verify upper 2x6 and lower 2x10 wood backing before wall close-in. After full-height 1/2&quot; HardieBacker + tile is finished, measure the roughed-in 1-gang HD-1 box bottom (~83&quot;-86&quot; AFF at 35-1/4&quot; from south). Mount hood at 67&quot; AFF planned (66&quot; min and at least 12&quot; below HD-1 plate) using Zephyr wood mounting screws.</li>
          <li><strong>Connect Circuit 7 electrical whip BEFORE setting 6&quot; pipe:</strong> With Dining Subpanel circuit 7 (15 A AFCI + handle lock) locked OFF, have the qualified electrician land the 90-degree flex whip (from Kitchen Electrical Plan supplies) from HD-1 into the hood top box while space in front of HD-1 is open.</li>
          <li><strong>Plumb existing 6&quot; ceiling hole &amp; cut 6-1/2&quot; flat-roof hole:</strong> Drop a plumb bob through the 121-1/2&quot; ceiling hole to the 33&quot; hood collar and up across the 66&quot; attic to the roof deck (if a rafter sits on the plumb mark, STOP and ask owner). After owner go, dry-weather check, and 3 ft / 10 ft setback check, cut one 6-1/2&quot; round roof hole between rafters (ease ceiling hole to 6-1/2&quot; if tight).</li>
          <li><strong>Install straight 6&quot; pipe one 5-ft section at a time (no elbows):</strong> Push bottom 5-ft 26-gauge section up from kitchen &amp; seat on 77-3/4&quot; collar (three #8 &times; 1/2&quot; screws clear of damper flaps + UL 181 foil tape + mastic). Join middle 5-ft section in attic (crimped male end down) and strap to joists; fit between-joist 2x4 blocking flush on ceiling lath if joists run parallel. Lower top 5-ft section from roof onto middle section (projecting 14&quot;-18&quot; above roof) and strap to rafter sides (no roof-deck screws).</li>
          <li><strong>Flash 8&quot;-12&quot; tall cone, trim pipe to 14&quot;, clamp storm collar &amp; set gooseneck cap:</strong> Slide tall flashing cone over pipe and bond flange watertight into roof membrane; trim pipe cleanly to 14&quot; above deck; clamp and caulk 6&quot; storm collar 1/4&quot; above cone; fasten raised 6&quot; gooseneck damper cap (12&quot;-18&quot; clear above roof).</li>
          <li><strong>Firestop ceiling, hose-test roof flashing &amp; test 685 CFM airflow:</strong> Seal 121-1/2&quot; ceiling gap with red fireblock caulk + 6&quot; metal trim ring. Run controlled dry-weather hose test (verify attic rafters bone-dry) and test all 3 blower speeds + quiet damper closure.</li>
          <li><strong>Mount Zephyr chimney bracket, stainless covers &amp; 2x2 ceiling cleats:</strong> Install upper chimney bracket and lower/upper 8-5/8&quot; &times; 7-1/2&quot; stainless covers; measure remaining ceiling gap (4-1/2&quot;-11-1/2&quot;). Screw 8-7/8&quot; front and two 6-1/8&quot; side 2x2 cleats inside opening with #10 &times; 3-1/2&quot; wood screws.</li>
          <li><strong>Fit, caulk, paint &amp; silicone 3-sided 1x14 ceiling box:</strong> Rip two 7-5/8&quot; side returns and one 10-3/8&quot; front board to (gap + 1&quot; lap), prime all 6 faces, nail with 16-ga &times; 1-3/4&quot; finish nails, fill holes, caulk ceiling joint with paintable caulk, sand, apply final paint, let cure, and seal tile joints with 100% silicone.</li>
        </ol>
      </div>
      <div class="grid-equal">
        <div class="card">
          <h3>Field Measurements Required Before Cutting</h3>
          <ul class="step-list">
            <li><strong>Floor buildup, backing &amp; HD-1 plate bottom:</strong> Confirm +3/4&quot; provisional floor buildup, wood backing bite, and exact HD-1 box height.</li>
            <li><strong>Attic clear height &amp; plumb check:</strong> Verify clear attic height at 33&quot; plumb line (66&quot; recorded near hatch) and clear rafter bay.</li>
            <li><strong>Post-raise cover gap &amp; joist direction:</strong> Check attic joist direction for 2x4 blocking and measure exact cover-to-ceiling gap before ripping 1x14 pine.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Items &amp; Related Plans</h3>
          <ul class="step-list">
            {open_items_html}
            <li><strong>Related plans:</strong> Circuit 7 cable &amp; whip are in the Kitchen Electrical Plan (Part 4); wall backing &amp; tile are in the West Range Wall Plan.</li>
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
          <td>{esc(fd['options_and_window'])}</td>
          <td>{esc(fd['how_to_choose'])}</td>
        </tr>"""
        for fd in d["field_decisions"]
    )

    mat_rows = "\n".join(
        f"""<tr>
          <td>&#9744; <strong>{esc(m['plain_item'])}</strong><br><span class="spec-sub">{esc(m['plain_spec'])}</span></td>
          <td><span class="qty-badge">{esc(m['buy_qty'])}</span></td>
          <td>{esc(m['note'])}</td>
        </tr>"""
        for m in d["materials_to_buy"]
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
        for x in d["already_on_site"]
    )

    open_items_html = "\n".join(
        f"<li><strong>{esc(o['title'])}:</strong> {esc(o['detail'])}</li>"
        for o in d["open_items"]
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
    <div><strong>Unit 4 Kitchen — Dedicated Hood Vent &amp; Flat-Roof Penetration Guided Plan ({esc(d['revision'])})</strong> &middot; Step-by-step guide, equipment &amp; supplies</div>
    <div>
      <a href="./index.html">Open Dedicated Interactive Plan</a>
      <a href="./builder-en.html">Open Builder Plan</a>
      <a href="../kitchen-west-ks4/">West Range Wall Plan</a>
    </div>
  </div>

  <!-- PAGE 1: PART 0 OVERVIEW & 5 FIELD DECISIONS UP FRONT -->
  <section class="sheet" id="g-part-0">
    <div>
      {header_html(d, "Part 0", "1 / 9", "How the Straight-Up Vent & Flat-Roof Exit Work", "Step-by-step guide for the straight 6\" pipe, stainless chimney cover, tall flat-roof flashing, ceiling box, tools & supplies", "Guided Plan")}
      <div class="hold-strip">
        <strong>Before cutting the flat roof:</strong> {esc(d['governing_hold'])}
      </div>
      <div class="facing-cue">
        <strong>You are standing in the kitchen facing west (the range wall).</strong> South step corner is 0&quot; on your left; north corner is 66-1/4&quot; on your right. Check <strong>Part 6 (Supplies)</strong> and <strong>Part 7 (Tools)</strong> before starting Part 1.
      </div>
      <div class="grid-2">
        <div class="svg-frame">
          {svg_full_vertical_section(plain_guided=True)}
          <div class="svg-cap"><span>Equal scale 1/4&quot; to 1 ft</span><span>Straight up &middot; no elbows</span></div>
        </div>
        <div>
          <div class="card">
            <h3>The Design &amp; Parts</h3>
            <p>Exhaust rises <strong>straight up with no elbows</strong> from the 30&quot; Zephyr hood's 6&quot; collar (33&quot; from south) inside its <strong>8-5/8&quot; &times; 7-1/2&quot; stainless chimney cover</strong>, through the 121-1/2&quot; ceiling, and across the <strong>66&quot; attic</strong>. A <strong>3-sided painted wood box</strong> closes the top gap above the cover; on the flat roof, a recommended <strong>8&quot;-12&quot; tall cone</strong>, <strong>6&quot; storm collar</strong>, and <strong>raised 6&quot; gooseneck cap</strong> keep the outlet 12&quot;-18&quot; clear.</p>
          </div>
          <div class="card">
            <h3>5 Field Decisions &amp; How to Choose (Check First)</h3>
            <table class="sched">
              <thead><tr><th style="width:26%">Field Decision</th><th style="width:34%">Options / Window</th><th style="width:40%">How to Pick &amp; Effect</th></tr></thead>
              <tbody>
                {fd_rows}
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Order of Work (Parts 1 to 8)</h3>
            <p><strong>Start:</strong> Stage Supplies (Part 6) &amp; Tools (Part 7). <strong>Part 1:</strong> Hang hood, wire 1-gang whip <em>before</em> pipe, plumb 6&quot; hole. <strong>Part 2:</strong> Roof checks &amp; 6-1/2&quot; cut. <strong>Part 3:</strong> Pipe one 5-ft section at a time + attic blocking. <strong>Part 4:</strong> Tall cone, storm collar, cap &amp; tests. <strong>Part 5:</strong> Covers, firestop &amp; 3-sided box. <strong>Part 8:</strong> On-site items &amp; manuals.</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 0 — inspect flat-roof surface type and measure the roughed-in hood electrical box before cutting or buying flashing.", "1 / 9")}
  </section>

  <!-- PAGE 2: PART 1 HANG HOOD, CONNECT ELECTRICAL WHIP FIRST & DROP PLUMB LINE -->
  <section class="sheet" id="g-part-1">
    <div>
      {header_html(d, "Part 1", "2 / 9", "Hang the Hood, Connect the Electrical Whip & Drop Plumb Line", "Mount the hood over finished wall tile, wire the top box while space is open, and plumb the 6\" ceiling hole", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 1:</strong> 25-ft tape measure &middot; Plumb bob with string (or vertical laser) &middot; 8-ft step ladder &amp; headlamp &middot; Drill/driver with #2 wood bit &middot; Zephyr wood-mounting screws &middot; 90-degree flex whip (from Kitchen Electrical Plan supplies; Circuit 7 breaker locked OFF).
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(1)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Measure the roughed-in 1-gang hood electrical box, then mount the Zephyr hood on finished tile</span></div>
        <div>The hood's 1-gang metal electrical box is roughed in at <strong>35-1/4&quot; from the south corner</strong> (set 1&quot; proud of studs to finish flush with 1/2&quot; backer board and tile). Measure its installed height first (about <strong>83&quot; to 86&quot;</strong> above the finished floor): keep the hood bottom at <strong>67&quot; above the finished floor</strong> (67-3/4&quot; off bare wood subfloor) — at least 66&quot; for the Viking range and at least <strong>12&quot; below the electrical box cover plate</strong> (10-3/4&quot; hood body plus 1-1/4&quot; bend room for the whip). Verify solid wood backing bite and mount the hood with Zephyr's wood screws.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Helpful mark:</strong> Mark the 33&quot; centerline and the 8-5/8&quot; stainless chimney cover edges (28-11/16&quot; and 37-5/16&quot; from the south corner) on blue painter's tape.</div>
          <div class="g-watch"><strong>Height guard:</strong> Mounting below 66&quot; breaks the Viking manual's 30&quot; minimum clearance above the 36&quot; cooktop.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Connect the Circuit 7 electrical whip into the hood BEFORE installing the 6&quot; pipe</span></div>
        <div>Once the 6&quot; metal pipe is installed (spanning <strong>30&quot; to 36&quot; measured from the south corner</strong>), only 7/8&quot; to 1-3/4&quot; of depth remains between the wall tile and the back of the pipe. With Dining Subpanel circuit 7 locked OFF, have the qualified electrician connect the 90-degree flex whip from the 1-gang wall box into the hood's top wiring compartment now while the space is wide open.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Drop a plumb bob through the existing 6&quot; ceiling hole and up to the attic roof deck</span></div>
        <div>Hang a plumb bob through the center of the already-drilled 6&quot; ceiling hole (121-1/2&quot; above the finished floor) down to the hood's 6&quot; top collar (77-3/4&quot;), then climb into the <strong>66&quot; attic</strong> (verify exact attic height at this plumb line) and mark that exact vertical point on the underside of the flat-roof sheathing.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Plumb line hits the 33&quot; hood collar below and lands cleanly between roof rafters above.</div>
          <div class="g-watch"><strong>Stop rule:</strong> Never cut a second ceiling hole and never cut a roof rafter. If a rafter sits on the plumb mark, STOP and ask the owner.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 1 — complete wall tile, hood mounting, electrical whip hookup, and plumb verification before cutting the roof.", "2 / 9")}
  </section>

  <!-- PAGE 3: PART 2 FLAT-ROOF CHECKS, PLAIN-SIGHT SURFACE MATCH & 6-1/2" ROOF OPENING -->
  <section class="sheet" id="g-part-2">
    <div>
      {header_html(d, "Part 2", "3 / 9", "Check Roof Clearances, Identify Roof Surface & Cut 6-1/2\" Hole", "Confirm owner go, dry weather, 3-foot / 10-foot clearances, and flat-roof surface type before cutting one round hole", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 2:</strong> 25-ft tape measure &middot; Drill with long 1/8&quot; locator bit &middot; 6-1/2&quot; hole saw or reciprocating saw &middot; Headlamp, safety glasses, N95 mask &amp; gloves &middot; Temporary weather tarp/plug &amp; roof cleaner (licensed roofer on flat roof in dry weather).
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(2)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Confirm owner go, dry weather, and 3-foot / 10-foot exterior clearances</span></div>
        <div>Push a small locator bit straight up at the attic plumb mark to spot the center on top of the flat roof. Measure across the roof: keep the opening at least <strong>3 ft from property lines</strong>, at least <strong>3 ft from operable windows, doors, or skylights</strong>, and at least <strong>10 ft from any mechanical outside-air intake</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> All three exterior distances meet or beat 3 ft / 3 ft / 10 ft with clear dry weather ahead.</div>
          <div class="g-watch"><strong>Dry-roof rule:</strong> Confirm any active roof leak check is dry and keep a temporary rain plug on hand before opening the roof.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Look at the flat-roof surface so the tall flashing cone matches it watertight</span></div>
        <div>Identify what covers the roof before buying or setting the 8&quot; to 12&quot; tall-cone flashing: <strong>(A) Granule-surfaced roll sheets</strong> (looks like coarse mineral sandpaper in lapped 3-ft rolls) uses an asphalt/bitumen tall cone and compatible asphalt roof cement; <strong>(B) Tar and gravel</strong> (loose/embedded gravel over black asphalt) has the roofer scrape gravel to smooth black plies and bed the flange in roof mastic and reinforcing fabric; <strong>(C) Smooth rubber or plastic sheet</strong> (single smooth white, gray, or black sheet) uses a matching heat-welded flange or tall rubber boot curb.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Fire safety:</strong> Prefer cold-applied adhesive or self-adhered flashing plies; any open-flame torch work is by the licensed roofer with a fire watch.</div>
          <div class="g-watch"><strong>Likely mistake:</strong> Mixing asphalt roof cement onto a rubber or plastic single-ply roof chemical-burns the sheet and causes leaks.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Cut one clean 6-1/2&quot; round roof opening centered between the rafters</span></div>
        <div>Saw a clean <strong>6-1/2&quot; round opening</strong> through the roof surface and wood sheathing centered on the locator pin between the rafters (1/4&quot; play around the 6&quot; pipe). If the existing 6&quot; kitchen ceiling hole below feels tight, ease that same hole to 6-1/2&quot; round so the pipe slides smoothly without cutting a second hole.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Clean 6-1/2&quot; circle between intact rafters, 18&quot; of roof around hole brushed clean and dry.</div>
          <div class="g-watch"><strong>Order guard:</strong> Do not mount the roof cap yet — the pipe sections assemble through this hole first in Part 3.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 2 — never cut a roof rafter; if work pauses after cutting the hole, seal it immediately with a temporary weather cover.", "3 / 9")}
  </section>

  <!-- PAGE 4: PART 3 INSTALL STRAIGHT 6" PIPE SECTION BY SECTION + ATTIC BLOCKING -->
  <section class="sheet" id="g-part-3">
    <div>
      {header_html(d, "Part 3", "4 / 9", "Build the Straight 6\" Pipe One 5-Foot Section at a Time", "Install bottom section from kitchen, middle section + ceiling-box blocking in 66\" attic, and top section from roof", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 3:</strong> Tin snips &amp; crimper &middot; Impact driver with 1/4&quot; hex &amp; #2 wood bits &middot; Tape squeegee &amp; mastic brush &middot; Cut-resistant gloves &middot; <strong>3 five-foot sections</strong> of 6&quot; 26-gauge smooth galvanized pipe + 2 connector sleeves &middot; #8 &times; 1/2&quot; sheet-metal screws &middot; Rigid aluminum foil metal-duct tape &amp; 1 quart duct mastic &middot; 25-ft roll 1-1/2&quot; galvanized strap, 2x4 blocking &amp; #10 &times; 1-1/2&quot; wood screws.
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(3)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">From the kitchen ladder: push the bottom 5-ft pipe section up and seat it on the hood collar</span></div>
        <div>Total straight pipe is <strong>11 ft 3 in to 12 ft 7 in</strong> (11 ft 10-3/4 in typical), which cannot stand upright as one joined piece inside a 121-1/2&quot; room. Snap-lock the first 5-ft section closed, slide its upper end up through the ceiling hole into the attic, and seat its bottom end onto the 77-3/4&quot; hood collar (check collar fit first). Drive three <strong>#8 &times; 1/2&quot; pan-head screws</strong>, flip both internal hood damper flaps by hand to confirm they swing clear of the screw tips, then seal with <strong>rigid aluminum foil duct tape</strong> and <strong>duct mastic</strong>.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Inside the 66&quot; attic: join the middle 5-ft section, strap to joists &amp; check ceiling-box blocking</span></div>
        <div>In the attic, slip the middle 5-ft section onto the bottom section with its <strong>crimped male end pointing downward</strong> (1-1/2&quot; overlap so moisture drains inside), fasten with three #8 &times; 1/2&quot; screws, foil-tape and mastic the seam, and strap to the ceiling joist side with 1-1/2&quot; galvanized strap and #10 &times; 1-1/2&quot; wood screws. <strong>While right there:</strong> if ceiling joists run parallel and miss the 8-7/8&quot; wide ceiling-box sides, fit <strong>2x4 wood blocking tight between the joists, pressed flush down against the back of the ceiling lath</strong>, and screw through the joists into its ends.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">From the flat roof: lower the top 5-ft section down through the roof hole and strap to rafters</span></div>
        <div>Lower the third 5-ft pipe section down through the 6-1/2&quot; roof opening while the attic helper guides its crimped bottom end 1-1/2&quot; onto the middle section. Fasten with three #8 &times; 1/2&quot; screws, seal with foil tape and mastic, and strap to the vertical sides of the roof rafters (leaving <strong>14&quot; to 18&quot; sticking up above the roof deck</strong> for Part 4).</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Airflow margin:</strong> Smooth straight 6&quot; steel with no elbows uses only 42 ft of the hood maker's 100-ft resistance budget.</div>
          <div class="g-watch"><strong>Roof-deck guard:</strong> Keep straps clear of the 24&quot; attic walkway and never drive any screw upward into the roof sheathing.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 3 — build one 5-ft section at a time and verify both hood damper flaps flip freely before taping the collar.", "4 / 9")}
  </section>

  <!-- PAGE 5: PART 4 TALL ROOF FLASHING, STORM COLLAR, GOOSENECK CAP & TESTS -->
  <section class="sheet" id="g-part-4">
    <div>
      {header_html(d, "Part 4", "5 / 9", "Flash the Tall Roof Cone, Mount Gooseneck Cap & Run Live Tests", "Slide the 8\"-12\" cone over the pipe, trim pipe to 14\", clamp storm collar, mount raised cap, and test water + airflow", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 4:</strong> Roofing trowel, snips, 1/4&quot; nut driver, caulk gun &amp; garden hose &middot; Recommended <strong>8&quot; to 12&quot; tall-cone flat-roof flashing</strong> + 2 tubes exterior roof sealant &middot; <strong>6&quot; storm collar</strong> + <strong>raised 6&quot; metal gooseneck damper cap</strong> (1/4&quot;-1/2&quot; pest screen).
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_guided_step(4)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Slide the 8&quot; to 12&quot; tall flashing cone down over the pipe and bond into the flat-roof surface</span></div>
        <div>On the flat roof, slide the <strong>8&quot; to 12&quot; tall-cone pipe flashing</strong> down over the protruding 6&quot; pipe until its flat base sits snug on the prepped roof surface. Have the licensed roofer bond and lap the flashing flange watertight into the matching roof layers so water sheds smoothly past the cone with no ponding lip.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Vertical cone rises at least 8&quot; above the flat roof with full perimeter bond and no open seam gaps.</div>
          <div class="g-watch"><strong>Watch out:</strong> Never leave nail or screw heads exposed on a flat-roof flange without full membrane/sealant cover.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Trim pipe to 14&quot; above roof, clamp the 6&quot; storm collar &amp; fasten the raised gooseneck cap</span></div>
        <div>Trim the protruding 6&quot; pipe square with tin snips to <strong>14&quot; above the flat-roof deck</strong> (about 2&quot; to 4&quot; above the top of the tall cone so it seats cleanly inside the cap collar). Clamp the <strong>6&quot; storm collar</strong> tight around the pipe <strong>1/4&quot; above the cone top</strong> and run a continuous bead of exterior roof sealant along its upper lip. Seat and screw the <strong>raised 6&quot; metal gooseneck exhaust cap</strong> onto the pipe so its exhaust opening sits <strong>12&quot; to 18&quot; clear above the flat roof</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Damper &amp; screen check:</strong> Reach inside the gooseneck throat before fastening to verify the backdraft damper swings smoothly and the 1/4&quot; to 1/2&quot; pest mesh is secure.</div>
          <div class="g-watch"><strong>Watch out:</strong> Never use a plastic cap or a low 3&quot; to 5&quot; shingle cap on a flat roof.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Run a controlled dry-weather water test and test all 3 hood fan speeds</span></div>
        <div>Flow water from a garden hose around the flashed base on the roof while a helper checks from the 66&quot; attic with a headlamp that the wood sheathing and rafters stay completely dry. Turn Dining Subpanel circuit 7 ON and run fan speeds 1, 2, and 3 (685 cubic feet per minute on High): verify strong outdoor discharge and listen for quiet damper closure when shut off.</div>
      </div>
    </div>
    {footer_html(d, "Part 4 — do not close the kitchen ceiling box in Part 5 until the attic underside tests bone-dry.", "5 / 9")}
  </section>

  <!-- PAGE 6: PART 5 STAINLESS CHIMNEY COVERS, FIRESTOP & 3-SIDED CEILING BOX -->
  <section class="sheet" id="g-part-5">
    <div>
      {header_html(d, "Part 5", "6 / 9", "Fit Stainless Covers, Firestop Ceiling & Build 3-Sided Ceiling Box", "Seal the 121-1/2\" ceiling ring, mount the 8-5/8\" x 7-1/2\" stainless covers, and build the 3-sided 1x14 collar", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 5:</strong> Caulk gun, miter/table saw, 16-gauge finish nailer, drill with #2 bit, sanding sponge &amp; paintbrush &middot; 2 tubes red fireblock caulk + 6&quot; ceiling trim ring &middot; <strong>1x14 &times; 6-ft primed pine</strong>, 2x2 &times; 8-ft cleat, <strong>#10 &times; 3-1/2&quot; wood screws</strong>, 16-gauge &times; 1-3/4&quot; finish nails, spackle, primer, paint, paintable caulk &amp; 100% silicone.
      </div>
      <div class="svg-frame" style="margin-bottom:5px">
        {svg_ceiling_box_cut_diagram()}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Firestop the 121-1/2&quot; ceiling gap, then install the Zephyr stainless chimney covers</span></div>
        <div>Gun <strong>red fireblock sealant</strong> into the gap between the 6&quot; metal pipe and the 121-1/2&quot; ceiling plaster and fit the <strong>6&quot; metal ceiling trim ring</strong>. Screw the Zephyr upper chimney bracket to the top of the tiled wall, set the lower and upper <strong>8-5/8&quot; wide by 7-1/2&quot; deep telescoping stainless chimney covers</strong> onto the hood canopy, slide the upper cover up, and measure the remaining ceiling gap (<strong>4-1/2&quot; to 11-1/2&quot;</strong>).</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Screw three 2x2 ceiling cleats inside the 8-7/8&quot; by 7-5/8&quot; outline &amp; cut the 1x14 boards</span></div>
        <div>Mark an <strong>8-7/8&quot; wide by 7-5/8&quot; deep</strong> rectangle on the ceiling centered at 33&quot; from south (giving 1/8&quot; clearance per side around the stainless cover). Screw one <strong>8-7/8&quot; front 2x2 cleat</strong> and two <strong>6-1/8&quot; side 2x2 cleats</strong> tight inside that line into ceiling joists (or the flush 2x4 attic blocking set in Part 3) using <strong>#10 &times; 3-1/2&quot; wood screws</strong>. From <strong>1x14 primed solid pine</strong> (13-1/4&quot; wide), rip to height <strong>(measured ceiling gap + 1&quot; overlap)</strong> and cut <strong>two 7-5/8&quot; side returns</strong> plus <strong>one 10-3/8&quot; front board</strong> (overlapping both side edges).</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Prime all 6 faces first, nail to cleats, fill &amp; caulk ceiling BEFORE paint, then silicone tile LAST</span></div>
        <div>Prime <strong>all faces, backs, and cut ends</strong> of the three boards first so wide pine cannot cup above the range. Nail the 3-sided box onto the 2x2 cleats with <strong>16-gauge &times; 1-3/4&quot; finish nails</strong>. <strong>In exact finish order:</strong> fill nail holes with spackle, caulk the top ceiling seam with <strong>paintable acrylic caulk</strong>, sand smooth, spot-prime, apply final finish paint (ask the owner for the paint color first), let paint cure completely, and <strong>last</strong> run a clean bead of <strong>100% silicone</strong> where the two side returns meet the wall tile.</div>
      </div>
    </div>
    {footer_html(d, "Part 5 — caulk the ceiling seam before final paint, and apply 100% silicone against wall tile only after paint cures.", "6 / 9")}
  </section>

  <!-- PAGE 7: PART 6 COMPLETE SUPPLIES SHOPPING CHECKLIST -->
  <section class="sheet" id="g-part-6">
    <div>
      {header_html(d, "Part 6", "7 / 9", "Complete Supplies to Buy Checklist", "Every material and fastener needed for the straight-up 6\" hood vent, tall flat-roof flashing, and 3-sided 1x14 ceiling box", "Guided Plan")}
      <div class="card">
        <h3>Supplies to Buy &amp; Exact Quantities (Sized for 121-1/2&quot; Ceiling + 66&quot; Attic + Tall Flat-Roof Assembly)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:40%">Supply Item &amp; Plain Specification</th>
              <th style="width:26%">Buy Quantity</th>
              <th style="width:34%">Ordering &amp; Field Check</th>
            </tr>
          </thead>
          <tbody>
            {mat_rows}
          </tbody>
        </table>
      </div>
    </div>
    {footer_html(d, "Part 6 — confirm existing flat-roof surface type before buying the 8\"-12\" tall-cone flashing.", "7 / 9")}
  </section>

  <!-- PAGE 8: PART 7 COMPLETE EQUIPMENT & TOOLS CHECKLIST -->
  <section class="sheet" id="g-part-7">
    <div>
      {header_html(d, "Part 7", "8 / 9", "Complete Equipment & Tools Checklist", "Every tool and safety item needed across the kitchen ladder, 66\" attic, and flat-roof flashing tie-in", "Guided Plan")}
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
          <li><strong>Two-person pass for Part 3:</strong> Have one person on the 8-ft step ladder in the kitchen and one person on walk-boards in the 66&quot; attic when joining the three 5-ft pipe sections one by one.</li>
          <li><strong>Licensed roofer &amp; rain protection:</strong> Flat-roof cutting and tall-cone flashing require dry weather, a temporary weather plug/tarp on standby, and cold-applied adhesive or fire-watched roofing tools matched to the roof surface.</li>
          <li><strong>Electrical lock-off:</strong> Keep Dining Subpanel circuit 7 (15-amp arc-fault breaker with handle lock) locked OFF until the 90-degree flex whip is landed and closed inside the hood wiring compartment.</li>
        </ul>
      </div>
    </div>
    {footer_html(d, "Part 7 — stage all tools, foil tape, mastic, storm collar, and temporary weather plug before opening the flat-roof deck.", "8 / 9")}
  </section>

  <!-- PAGE 9: PART 8 ON-SITE ITEMS, FIELD LIMITS, OPEN ITEMS & MANUALS -->
  <section class="sheet" id="g-part-8">
    <div>
      {header_html(d, "Part 8", "9 / 9", "On-Site Items, Sourced Limits, Open Choices & Manuals", "Verified vs planned site items, code & manual limits, open owner choices, and printable manual paths", "Guided Plan")}
      <div class="card">
        <h3>On-Site &amp; Companion-Plan Items (Verify State &amp; Fit Only)</h3>
        <table class="sched">
          <thead>
            <tr>
              <th style="width:30%">Item</th>
              <th style="width:32%">Recorded Site State</th>
              <th style="width:38%">Pre-Install Check</th>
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
            <li><strong>Hood height window:</strong> 66&quot; minimum above finished floor (Viking manual page 11: 30&quot;-36&quot; above 36&quot; cooktop) and at least 12&quot; below the hood's 1-gang electrical box cover plate (70&quot; upper stop if box bottom is 83&quot;; 67&quot; planned).</li>
            <li><strong>Roof setbacks:</strong> At least 3 ft from property lines and operable windows/skylights, and at least 10 ft from mechanical air intakes (2025 California Mechanical Code Section 502 &amp; San Francisco Mechanical Code Section 504).</li>
            <li><strong>Flat-roof flashing height:</strong> Recommended minimum 8&quot; vertical base flashing cone above roof surface + 12&quot;-18&quot; clear cap discharge height (National Roofing Contractors Association low-slope guidelines).</li>
            <li><strong>Airflow resistance budget:</strong> 12 ft straight 6&quot; smooth steel pipe + 30 ft roof cap uses 42 ft out of the Zephyr manual's 100-ft maximum equivalent duct budget.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Owner Choices &amp; Manuals</h3>
          <ul class="step-list">
            {open_items_html}
            <li><strong>Hood Manual:</strong> {esc(h['model'])} &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> (<code>{esc(h['install_manual_print'])}</code>) &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a></li>
            <li><strong>Range Manual:</strong> {esc(r['model'])} &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a> (<code>{esc(r['install_manual_print'])}</code>)</li>
          </ul>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 8 — ask the owner before choosing ceiling-box paint or if a roof rafter sits on the 33\" plumb mark.", "9 / 9")}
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
