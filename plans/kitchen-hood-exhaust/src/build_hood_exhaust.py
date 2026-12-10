#!/usr/bin/env python3
"""Deterministic R4 HTML + SVG Builder Plan & Dedicated Guided Plan generator
for Unit 4 Kitchen Hood Exhaust & Flat-Roof Penetration (`plans/kitchen-hood-exhaust/`).

Reads `src/hood-exhaust-data.json` and emits:
  - `../builder-en.html` (5 Letter sheets: HE-01..HE-05)
  - `../guided-en.html`  (9 Letter sheets: Part 0..Part 8 dedicated vent & roof penetration guide)

R4 Closure (Resolving 100% of Claude Opus 5.5 R3 Build, Reader & Records Review):
  - True 1:6 equal-scale ceiling-box & cleats top-down diagram on Guided Part 5 using FOUR 2x2 corner cleat blocks
    (1-1/2" x 1-1/2" x 1-3/4" at the 4 inside corners, 9/16" to 5/8" clear of the 6" pipe) + red fireblock caulk
    without a clashing 6" metal trim ring under the cleats.
  - Default two flat 2x4 attic blocks pressed flush on ceiling lath (27"-39" from south, 0"-8" off west wall)
    fastened into joists with #10 x 3-1/2" wood screws.
  - Explicit top-stick pre-cut formula (attic middle joint to roof deck + 1-1/2" overlap + cone height + 4") so
    pipe trims cleanly to cone height + 4" (12" to 16" above roof deck; 14" nominal for a 10" cone).
  - Single consistent behind-pipe clearance (3/4" at 33" pipe center; 1" to 1-3/4" at offset 35-1/4" 1-gang box).
  - Physically accurate downward plumb-bob + attic roof-hung bob / vertical laser upward transfer.
  - Compact "WHERE" vertical locator strip on Guided Parts 1-5 diagrams, .g-meta check/watch-out boxes on Part 5,
    plain-sentence 4-row Field Decisions table + separate Rafter Stop Rule on Part 0, zero repo file paths on sheets,
    complete HE-01 Terms Key (ASTM E814 & SFMC added, unused AFUE removed), and correct finish order (fill -> sand ->
    spot-prime -> caulk ceiling -> paint -> cure -> 100% silicone at tile).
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
  font-size: 8.9pt;
  line-height: 1.29;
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
  padding: 0.16in 0.19in;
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
  padding: 4px 7px;
  margin-bottom: 4px;
  font-size: 8.1pt;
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
  font-size: 8.1pt;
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
  font-size: 8.1pt;
  table-layout: fixed;
  word-wrap: break-word;
}
table.sched th {
  background: #143b35;
  color: #ffffff;
  text-align: left;
  padding: 3px 5px;
  font-weight: 700;
  font-size: 8.1pt;
}
table.sched td {
  border-bottom: 0.75pt solid #d3dfdc;
  padding: 2.5px 5px;
  vertical-align: top;
  font-size: 8.1pt;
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
  font-size: 8.1pt;
  padding: 1px 5px;
  border-radius: 3px;
  white-space: normal;
  line-height: 1.20;
}
.step-list {
  margin: 0;
  padding-left: 16px;
  font-size: 8.1pt;
}
.step-list li {
  margin-bottom: 2.5px;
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
  font-size: 8.2pt;
  margin-bottom: 4px;
  color: #123832;
}
.equip-strip {
  background: #f3f7f6;
  border: 0.9pt solid #bfd0cd;
  border-radius: 4px;
  padding: 3.5px 7px;
  margin-bottom: 4px;
  font-size: 8.1pt;
  color: #163832;
}
.g-action {
  border: 1pt solid #bdd0cc;
  border-radius: 6px;
  padding: 4.5px 7px;
  margin-bottom: 4px;
  background: #ffffff;
  font-size: 8.2pt;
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


def svg_locator_strip(active_part: int, height: int = 180) -> str:
    """Compact vertical 'WHERE' elevation locator on the right side (x=514..590) of Guided Parts 1..5 SVGs.
    Highlights the active zone (1=Wall, 2=Roof Cut, 3=Full Run, 4=Above Roof, 5=Ceiling).
    All text >= 10.5 SVG units (prints >= 9.1 pt on 520pt wide frame) with generous vertical spacing.
    """
    zones = [
        ("Cap/Cone", 28, 22, active_part == 4),
        ("Roof Deck", 52, 22, active_part in (2, 4)),
        ("66\" Attic", 76, 26, active_part == 3),
        ("Ceiling", 104, 22, active_part in (3, 5)),
        ("Kitchen", 128, 26, active_part in (1, 3)),
    ]
    out = [
        f'<rect x="514" y="8" width="76" height="{height - 16}" fill="#f3f8f7" stroke="#9ab3ae" stroke-width="1.1" rx="4"/>',
        '<text x="552" y="22" text-anchor="middle" font-size="10.5" font-weight="800" fill="#143b35">ZONE</text>',
    ]
    for label, zy, zh, is_act in zones:
        fill = "#ffe5b4" if is_act else "#ffffff"
        stroke = "#b86b11" if is_act else "#bfd0cd"
        sw = "2.0" if is_act else "1.0"
        fw = "800" if is_act else "600"
        tc = "#7a4206" if is_act else "#425a56"
        out.append(
            f'<rect x="519" y="{zy}" width="66" height="{zh}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" rx="3"/>'
        )
        out.append(
            f'<text x="552" y="{round(zy + zh/2 + 3.8, 1)}" text-anchor="middle" font-size="10.5" font-weight="{fw}" fill="{tc}">{label}</text>'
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

    return f"""<svg viewBox="0 0 356 496" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale vertical section of straight-up 6 inch hood exhaust, stainless chimney cover, 66 inch attic, and tall flat-roof flashing">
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
  <text x="194" y="47" font-size="11.0" fill="#7a4206">12&quot;-18&quot; above roof</text>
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
  <text x="194" y="285" font-size="11.1" font-weight="700" fill="#166944">1-gang hood box</text>
  <text x="194" y="298" font-size="11.0" fill="#3f5854">Roughed in (~83&quot;-86&quot;)</text>

  <line x1="{X(47.94)}" y1="{y_hbot}" x2="190" y2="{y_hbot}" stroke="#47635e" stroke-width="1"/>
  <text x="194" y="{round(y_hbot - 1, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Hood 67&quot; {aff_lbl}</text>
  <text x="194" y="{round(y_hbot + 12, 1)}" font-size="11.0" fill="#3f5854">Collar at 77-3/4&quot;</text>

  <text x="194" y="{round(y_ctop + 4, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Cooktop 36&quot;</text>
  <text x="194" y="{round(y_floor - 2, 1)}" font-size="11.1" font-weight="700" fill="#102e29">Floor 0&quot; (+1/4&quot; N)</text>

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
    """Equal-scale 1:6 (2" = 1'-0", 13.333 units/in) top-down cutaway inside 8-5/8" W x 7-1/2" D stainless cover.
    Draws the 2-3/4" cover plate over the 2" box at 35-1/4" and prints unified 3/4" (center) vs 1"-1-3/4" (box) gap.
    """
    return """<svg viewBox="0 0 292 204" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal-scale top-down cutaway inside 8-5/8 inch by 7-1/2 inch chimney cover">
  <text x="8" y="14" font-size="10.4" font-weight="700" fill="#143b35">Top-Down Inside 8-5/8&quot; x 7-1/2&quot; Cover</text>

  <rect x="10" y="22" width="272" height="22" fill="#eef3f2" stroke="#8aa39e" stroke-width="1.2"/>
  <line x1="10" y1="44" x2="282" y2="44" stroke="#102e29" stroke-width="2.2"/>
  <text x="14" y="37" font-size="10.0" fill="#2c4540">Wall + 1&quot; backer/tile</text>

  <rect x="58.5" y="44" width="115" height="100" fill="#e9eff2" stroke="#102e29" stroke-width="2"/>
  <line x1="116" y1="20" x2="116" y2="152" stroke="#0b6154" stroke-width="1" stroke-dasharray="4 3"/>

  <circle cx="116" cy="94" r="40" fill="#cbe7e1" stroke="#0b6154" stroke-width="2.1"/>
  <text x="116" y="92" text-anchor="middle" font-size="10.5" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="116" y="105" text-anchor="middle" font-size="10.0" fill="#1c3d38">3/4&quot; off tile</text>

  <!-- 2" wide box (26.7u) at 35-1/4" (cx=146) + 2-3/4" cover plate (36.7u, x=127.7..164.3) -->
  <rect x="132.7" y="22" width="26.6" height="22" fill="#d8f2e5" stroke="#166944" stroke-width="1.8"/>
  <rect x="127.7" y="41" width="36.6" height="5" fill="#166944"/>

  <line x1="164" y1="43" x2="175" y2="54" stroke="#166944" stroke-width="1"/>
  <text x="177" y="56" font-size="10.1" font-weight="700" fill="#166944">HD-1 (2-3/4&quot; plate)</text>
  <text x="177" y="69" font-size="10.0" fill="#354c48">35-1/4&quot; from south</text>
  <text x="177" y="82" font-size="10.0" fill="#7a4206">1&quot;-1-3/4&quot; to pipe</text>
  <text x="177" y="95" font-size="10.0" font-weight="700" fill="#7a4206">90-degree whip</text>
  <text x="177" y="108" font-size="10.0" font-weight="700" fill="#7a4206">BEFORE 6&quot; pipe</text>

  <text x="116" y="165" text-anchor="middle" font-size="10.2" font-weight="700" fill="#102e29">8-5/8&quot; W x 7-1/2&quot; D cover</text>
  <line x1="16" y1="188" x2="96" y2="188" stroke="#102e29" stroke-width="2.2"/>
  <line x1="16" y1="183" x2="16" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <line x1="96" y1="183" x2="96" y2="193" stroke="#102e29" stroke-width="1.6"/>
  <text x="103" y="192" font-size="10.2" font-weight="700" fill="#102e29">6&quot; scale bar</text>
</svg>"""


def svg_flat_roof_flashing_detail(wide: bool = False) -> str:
    """Section detail of tall-cone flat-roof flashing (8"-12"), cone+4" pipe trim, storm collar, and gooseneck cap."""
    if wide:
        loc = svg_locator_strip(4, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tall-cone flat-roof flashing, cone plus 4 inch pipe trim, storm collar, and raised 6 inch gooseneck damper cap">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.9" font-weight="700" fill="#143b35">Tall Roof Cone (8&quot;-12&quot;), Cone+4&quot; Trim &amp; Gooseneck Cap (Diagram — not to scale)</text>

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
  <text x="284" y="59" font-size="10.5" fill="#7a4206">12&quot;-18&quot; clear + 1/4&quot;-1/2&quot; screen</text>
  <text x="284" y="83" font-size="10.6" font-weight="700" fill="#7a4206">6&quot; storm collar 1/4&quot; above cone</text>
  <text x="284" y="107" font-size="10.6" font-weight="700" fill="#9e6416">8&quot;-12&quot; cone (trim pipe cone + 4&quot;)</text>
  <text x="284" y="122" font-size="10.5" fill="#354c48">12&quot;-16&quot; pipe top (14&quot; at 10&quot; cone)</text>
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
  <text x="152" y="124" font-size="10.0" fill="#354c48">Trim to cone + 4&quot;</text>

  <line x1="139" y1="164" x2="149" y2="158" stroke="#5b736e" stroke-width="0.9"/>
  <text x="152" y="159" font-size="10.1" font-weight="700" fill="#0b6154">Strap to rafter sides</text>
  <text x="152" y="172" font-size="10.0" fill="#354c48">no roof-deck screws</text>
</svg>"""


def svg_ceiling_box_cut_diagram() -> str:
    """TRUE 1:6 EQUAL-SCALE (k = 13.333 units/in -> 6" = 80 units) top-down ceiling plan for Guided Part 5:
    - Wall tile face at y=38.0; 33" centerline at cx=126.0
    - Inside box clear opening: 8-7/8" W x 7-5/8" D (118.3 x 101.7 u -> x=66.8..185.2, y=38.0..139.7)
    - Two 3/4" x 7-5/8" side returns: x=56.8..66.8 and x=185.2..195.2, y=38.0..139.7
    - Front 10-3/8" x 3/4" board overlapping both sides: x=56.8..195.2 (w=138.4), y=139.7..149.7
    - Inner 8-5/8" x 7-1/2" stainless cover (1/8" inside box): x=68.5..183.5 (w=115.0), y=38.0..138.0 (h=100.0)
    - 6" pipe (r=3"=40.0 u) at 3-3/4" (50.0 u) from tile: cx=126.0, cy=88.0, r=40.0 (3/4" clear front & back)
    - FOUR 2x2 corner cleat blocks (1-1/2" x 1-3/4" = 20.0 x 23.3 u) tucked in the 4 corners, sitting
      visibly 9/16" to 5/8" (7.4 to 8.4 u) clear of the 6" pipe circle with zero trim-ring clash!
    """
    loc = svg_locator_strip(5, height=184)
    return f"""<svg viewBox="0 0 600 184" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="True 1 to 6 equal-scale top-down ceiling plan of 3-sided 1x14 pine box and four 2x2 corner cleats clear of 6 inch pipe">
  <rect x="6" y="4" width="588" height="176" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="20" font-size="10.8" font-weight="700" fill="#143b35">Ceiling Top-Down: 3-Sided 1x14 Box &amp; Four 2x2 Corner Cleats (Equal scale 1:6)</text>

  <!-- Tiled range wall at top (y=24..38) -->
  <rect x="20" y="24" width="212" height="14" fill="#e5eeec" stroke="#35524d" stroke-width="1.2"/>
  <line x1="20" y1="38" x2="232" y2="38" stroke="#102e29" stroke-width="2.2"/>

  <!-- Two 3/4" x 7-5/8" side returns (10.0 x 101.7 u) -->
  <rect x="56.8" y="38.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="185.2" y="38.0" width="10.0" height="101.7" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>

  <!-- Front 10-3/8" x 3/4" board (138.4 x 10.0 u) overlapping both side edges -->
  <rect x="56.8" y="139.7" width="138.4" height="10.0" fill="#f5d19b" stroke="#7a4206" stroke-width="1.7"/>

  <!-- FOUR 2x2 corner cleat blocks (1-1/2" x 1-3/4" = 20.0 x 23.3 u), all 9/16"-5/8" clear of 6" pipe -->
  <rect x="66.8" y="38.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="165.2" y="38.0" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="66.8" y="116.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>
  <rect x="165.2" y="116.4" width="20.0" height="23.3" fill="#d8f2e5" stroke="#166944" stroke-width="1.5"/>

  <!-- Inner 8-5/8" x 7-1/2" stainless cover (115.0 x 100.0 u, dashed) -->
  <rect x="68.5" y="38.0" width="115.0" height="100.0" fill="none" stroke="#2d3b42" stroke-width="1.3" stroke-dasharray="4 2"/>

  <!-- True-scale 6" pipe (r=40.0 u at cx=126.0, cy=88.0 -> 3-3/4" from tile, 3/4" clear front/back) -->
  <circle cx="126.0" cy="88.0" r="40.0" fill="#cbe7e1" stroke="#0b6154" stroke-width="1.9"/>
  <text x="126.0" y="86" text-anchor="middle" font-size="10.6" font-weight="800" fill="#094a40">6&quot; Pipe</text>
  <text x="126.0" y="100" text-anchor="middle" font-size="10.5" fill="#1c3d38">33&quot; center</text>

  <!-- True 6" scale bar (80.0 u) -->
  <line x1="22" y1="168" x2="102" y2="168" stroke="#102e29" stroke-width="2.2"/>
  <line x1="22" y1="163" x2="22" y2="173" stroke="#102e29" stroke-width="1.6"/>
  <line x1="102" y1="163" x2="102" y2="173" stroke="#102e29" stroke-width="1.6"/>
  <text x="109" y="172" font-size="10.5" font-weight="700" fill="#102e29">6&quot; scale (2&quot; to 1 ft)</text>

  <!-- Right-side exact cut list x=242..504 -->
  <text x="242" y="42" font-size="10.7" font-weight="700" fill="#102e29">True-Scale 1x14 Cut List (6-ft board):</text>
  <text x="242" y="61" font-size="10.5" fill="#7a4206">1. Front board: 10-3/8&quot; W x (gap + 1&quot; lap)</text>
  <text x="242" y="79" font-size="10.5" fill="#9e6416">2. Two side returns: 7-5/8&quot; D x (gap + 1&quot; lap)</text>
  <text x="242" y="97" font-size="10.5" fill="#2d3b42">3. Inside clear: 8-7/8&quot; x 7-5/8&quot; (1/8&quot; play)</text>
  <text x="242" y="116" font-size="10.6" font-weight="700" fill="#166944">4. Four 2x2 corner blocks (1-3/4&quot; long):</text>
  <text x="242" y="133" font-size="10.5" fill="#354c48">9/16&quot; clear of 6&quot; pipe; #10 x 3-1/2&quot; screws</text>
  <text x="242" y="150" font-size="10.5" fill="#5a3609">into two flat 2x4 attic blocks on lath</text>
  <text x="242" y="167" font-size="10.5" fill="#7a4206">5. Red fireblock caulk seals ceiling gap</text>

  {loc}
</svg>"""


def svg_guided_step(step_no: int) -> str:
    """Full-width 600-unit viewBox diagrams for Guided Plan Parts 1..4 with right-side ZONE locator strip.
    Every <text> uses font-size >= 10.5 (prints >= 9.1 pt). Zero outline crossings or overlaps.
    """
    if step_no == 1:
        loc = svg_locator_strip(1, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hang hood, drill upper bracket, connect Circuit 7 90-degree whip first, and check plumb line">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.8" font-weight="700" fill="#102e29">Hang Hood, Wire Whip First &amp; Plumb Ceiling Hole (Diagram — not to scale)</text>
  <line x1="28" y1="34" x2="256" y2="34" stroke="#102e29" stroke-width="2.3"/>
  <rect x="134" y="29" width="32" height="10" fill="#fff3d6" stroke="#b86b11" stroke-width="1.7"/>
  <!-- Upper chimney bracket pre-mounted at ~113" AFF -->
  <rect x="132" y="45" width="36" height="5" fill="#94a3b8" stroke="#334155" stroke-width="1.1"/>

  <line x1="150" y1="39" x2="150" y2="112" stroke="#0b6154" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="150" cy="105" r="4.2" fill="#0b6154"/>

  <!-- 1-gang box visibly >=12" above hood canopy -->
  <rect x="159" y="68" width="12" height="17" fill="#d8f2e5" stroke="#166944" stroke-width="1.6"/>
  <path d="M 165 85 L 165 112" stroke="#166944" stroke-width="2.1"/>

  <polygon points="88,132 212,132 176,112 124,112" fill="#cfd8de" stroke="#102e29" stroke-width="1.8"/>
  <text x="150" y="146" text-anchor="middle" font-size="10.6" font-weight="700" fill="#102e29">Zephyr 30&quot; Hood (67&quot;)</text>

  <line x1="36" y1="164" x2="150" y2="164" stroke="#143b35" stroke-width="1.7"/>
  <line x1="36" y1="159" x2="36" y2="169" stroke="#143b35" stroke-width="1.9"/>
  <line x1="150" y1="159" x2="150" y2="169" stroke="#143b35" stroke-width="1.9"/>
  <text x="93" y="159" text-anchor="middle" font-size="10.5" font-weight="800" fill="#143b35">33&quot; from south</text>

  <text x="268" y="45" font-size="10.7" font-weight="700" fill="#7a4206">1. Existing 6&quot; ceiling hole (121-1/2&quot;)</text>
  <text x="268" y="60" font-size="10.5" fill="#354c48">Hang bob DOWN to 33&quot; collar; shoot laser</text>
  <text x="268" y="75" font-size="10.5" fill="#354c48">or hang bob from attic roof deck to mark cut</text>

  <text x="268" y="99" font-size="10.7" font-weight="700" fill="#166944">2. 1-gang box at 35-1/4&quot; (12&quot;+ above hood)</text>
  <text x="268" y="114" font-size="10.5" fill="#7a4206">Land 90-degree whip BEFORE 6&quot; pipe</text>
  <text x="268" y="138" font-size="10.6" font-weight="700" fill="#2d3b42">3. Drill upper chimney bracket on tile now</text>
  <text x="268" y="153" font-size="10.5" fill="#354c48">Easier while wall behind pipe is wide open</text>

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

  <text x="270" y="46" font-size="10.7" font-weight="700" fill="#102e29">1. Dry weather + owner go check</text>
  <text x="270" y="65" font-size="10.5" fill="#354c48">2. At least 3 ft from lot lines &amp; windows</text>
  <text x="270" y="84" font-size="10.5" fill="#354c48">3. 10 ft from air intakes (or 3 ft above)</text>
  <text x="270" y="104" font-size="10.6" font-weight="700" fill="#9e6416">4. Match tall cone to roof surface first</text>
  <text x="270" y="124" font-size="10.6" font-weight="700" fill="#7a4206">5. Cut 6-1/2&quot; hole between rafters only</text>
  <text x="270" y="142" font-size="10.5" fill="#5a3609">(If rafter hits mark, stop &amp; ask owner)</text>

  {loc}
</svg>"""
    if step_no == 3:
        loc = svg_locator_strip(3, height=180)
        return f"""<svg viewBox="0 0 600 180" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Assemble three 5-foot 26-gauge 6 inch pipe sections one at a time with pre-cut top stick and flat 2x4 attic blocking">
  <rect x="6" y="4" width="588" height="172" fill="#fbfdfc" stroke="#c3d4d0" rx="5"/>
  <text x="16" y="21" font-size="10.9" font-weight="700" fill="#143b35">Build Pipe One Section at a Time + 2x4 Attic Blocks (Diagram — not to scale)</text>
  <line x1="30" y1="46" x2="246" y2="46" stroke="#102e29" stroke-width="2.3"/>
  <text x="34" y="38" font-size="10.5" font-weight="700" fill="#102e29">Flat roof deck</text>
  <line x1="30" y1="126" x2="246" y2="126" stroke="#102e29" stroke-width="2.0"/>
  <text x="34" y="84" font-size="10.6" font-weight="700" fill="#143b35">66&quot; clear attic</text>
  <text x="34" y="99" font-size="10.5" fill="#354c48">(5 ft 6 in)</text>

  <!-- Two flat 2x4 attic blocks pressed flush on ceiling lath beside pipe -->
  <rect x="136" y="118" width="22" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>
  <rect x="198" y="118" width="22" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>

  <rect x="162" y="24" width="32" height="142" fill="#cbe7e1" stroke="#0b6154" stroke-width="2"/>
  <line x1="159" y1="68" x2="197" y2="68" stroke="#b86b11" stroke-width="2.4"/>
  <line x1="159" y1="114" x2="197" y2="114" stroke="#b86b11" stroke-width="2.4"/>
  <line x1="138" y1="56" x2="218" y2="56" stroke="#0b6154" stroke-width="2.4"/>
  <line x1="138" y1="106" x2="218" y2="106" stroke="#0b6154" stroke-width="2.4"/>

  <text x="264" y="42" font-size="10.6" font-weight="700" fill="#0b6154">3. Pre-cut top stick &amp; lower from roof</text>
  <text x="264" y="57" font-size="10.5" fill="#354c48">Joint-to-deck + 1-1/2&quot; lap + cone + 4&quot;</text>

  <text x="264" y="80" font-size="10.6" font-weight="700" fill="#7a4206">2. Join middle 5-ft stick in 66&quot; attic</text>
  <text x="264" y="95" font-size="10.5" fill="#5a3609">+ screw two flat 2x4 blocks on ceiling lath</text>

  <text x="264" y="118" font-size="10.5" fill="#354c48">Three 1/2&quot; screws + metal foil tape &amp; mastic</text>

  <text x="264" y="141" font-size="10.6" font-weight="700" fill="#0b6154">1. Push bottom 5-ft stick up from kitchen</text>
  <text x="264" y="156" font-size="10.5" fill="#354c48">Seat on 77-3/4&quot; collar; check damper flaps</text>

  {loc}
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
              <thead><tr><th style="width:40%">Segment</th><th style="width:60%">Height / Span</th></tr></thead>
              <tbody>
                <tr><td>Finished floor &amp; bay</td><td>0&quot; AFF (+3/4&quot; provisional off bare subfloor); 18&quot; S + 30&quot; range + 18&quot; N + 1/4&quot; N filler scribe (66-1/4&quot; span)</td></tr>
                <tr><td>Cooktop &amp; hood bottom</td><td>36&quot; cooktop; <strong>67&quot; AFF planned hood</strong> (66&quot; min; at least 12&quot; below HD-1 plate, ~70-1/4&quot; at 83&quot; box)</td></tr>
                <tr><td>Hood 6&quot; top collar</td><td>77-3/4&quot; AFF at 67&quot; hood bottom (10-3/4&quot; canopy; center 3-3/4&quot; off tile)</td></tr>
                <tr><td>Kitchen pipe &amp; cover</td><td><strong>43-3/4&quot;</strong> pipe rise inside 8-5/8&quot; &times; 7-1/2&quot; stainless cover + 3-sided box</td></tr>
                <tr><td>Ceiling joists + plaster</td><td><strong>9&quot; nominal</strong> (8&quot; to 10&quot;, check thickness at existing 6&quot; hole)</td></tr>
                <tr><td><strong>Recorded clear attic</strong></td><td><strong>66&quot; (5 ft 6 in)</strong> recorded near hallway hatch (verify at 33&quot; plumb line)</td></tr>
                <tr><td>Flat-roof rafters + deck</td><td><strong>10&quot; nominal</strong> (8&quot; to 12&quot;, verify in field)</td></tr>
                <tr><td><strong>Tall cone + gooseneck</strong></td><td>Recommended <strong>8&quot;-12&quot; cone</strong> + <strong>12&quot;-18&quot; clear cap</strong> (pipe trimmed to cone + 4&quot;: 12&quot;-16&quot;, 14&quot; nominal)</td></tr>
                <tr><td><strong>Total straight 6&quot; pipe</strong></td><td><strong>11 ft 3 in to 12 ft 7 in</strong> rounded buying range (142-3/4&quot; / 11 ft 10-3/4 in nominal; includes attic &amp; cone variation) &middot; <strong>3 x 5-ft</strong></td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3>Appliances, Circuit 7 Box &amp; Maker Manuals</h3>
            <p><strong>Range Hood:</strong> {esc(h['model'])} ({esc(h['width_in'])} W &times; {esc(h['depth_in'])} D, {esc(h['airflow_cfm'])} CFM, 6&quot; vertical round outlet, 120 V / 415 W on Dining Subpanel circuit 7; 1-gang box HD-1 confirmed roughed-in) &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a> ({esc(h['install_manual_where'])})</p>
            <p><strong>Gas Range:</strong> {esc(r['model'])} (30&quot; gas range, 1&quot; rear island trim; sets 30&quot;-36&quot; hood clearance above 36&quot; cooktop, manual page 11) &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a> ({esc(r['install_manual_where'])})</p>
          </div>
          <div class="card">
            <h3>Equivalent-Length Check (Zephyr Limit: 100 eq. ft)</h3>
            <p><strong>12 ft</strong> straight 6&quot; 26-gauge smooth pipe plus <strong>30 ft</strong> raised roof cap gives <strong>42 eq. ft</strong> (58 eq. ft margin below 100 eq. ft limit).</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Equal horizontal and vertical scale; verify floor buildup, HD-1 plate bottom, attic height at plumb line, and post-raise ceiling gap.", "1 / 5")}
  </section>

  <!-- SHEET HE-02 -->
  <section class="sheet" id="he-02">
    <div>
      {header_html(d, "HE-02", "2 / 5", "Shroud Cutaway, Section-by-Section Pipe Rise & 3-Sided Box Cuts", "Top-down HD-1 whip clearance, pre-cut top pipe & cone+4\" trim height, and clash-free 4-corner-cleat 1x14 ceiling box", "Builder Plan")}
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
      <div class="grid-equal" style="margin-top:4px">
        <div class="card">
          <h3>1. Chimney Shroud &amp; Confirmed Roughed-In HD-1 Whip</h3>
          <ul class="step-list">
            <li><strong>6&quot; pipe setback:</strong> Collar center sits 33&quot; from south and 3-3/4&quot; off finished tile (spans 30&quot;-36&quot;), leaving <strong>3/4&quot; directly behind the pipe at 33&quot;</strong> and 3/4&quot; in front inside the 8-5/8&quot; W &times; 7-1/2&quot; D cover.</li>
            <li><strong>1-gang box HD-1 (2-3/4&quot; cover plate):</strong> Confirmed roughed-in at 35-1/4&quot; from south (~83&quot;-86&quot; AFF), 1&quot; proud for 1/2&quot; backer + tile. Keep hood bottom at least 12&quot; below plate bottom (~70-1/4&quot; at 83&quot; box).</li>
            <li><strong>Land 90-degree whip BEFORE pipe:</strong> Along the curved pipe wall opposite 34-1/4&quot;-36-1/4&quot;, only <strong>1&quot; to 1-3/4&quot;</strong> remains in front of HD-1. Drill upper chimney bracket holes and land a low-profile 90-degree whip (exiting down or north) into the hood before setting pipe.</li>
          </ul>
        </div>
        <div class="card">
          <h3>2. Section-by-Section Pipe Rise &amp; Cone+4&quot; Trim Height</h3>
          <ul class="step-list">
            <li><strong>Build one 5-ft section at a time:</strong> A joined 12-ft pipe cannot tilt inside a 121-1/2&quot; room. Push <strong>bottom 5-ft section</strong> up from kitchen &amp; seat on 77-3/4&quot; collar; join <strong>middle 5-ft section</strong> in 66&quot; attic (tilt in rafter bay or feed through roof hole if attic is under 66&quot;).</li>
            <li><strong>Pre-cut top section &amp; cone+4&quot; trim:</strong> Measure middle attic joint to roof deck, add <strong>1-1/2&quot; lap + installed cone height (8&quot;-12&quot;) + 4&quot;</strong>, pre-cut third stick with snips before lowering, slide cone over pipe, trim square to <strong>cone height + 4&quot;</strong> (12&quot;-16&quot; above deck; 14&quot; at 10&quot; cone) for 1/4&quot; gap + 1-1/2&quot; storm collar + 2-1/4&quot; cap throat, and mount gooseneck cap (12&quot;-18&quot; clear).</li>
          </ul>
        </div>
      </div>
      <div class="card">
        <h3>3. Ceiling Firestop, Default 2x4 Attic Blocking &amp; 3-Sided 1x14 Ceiling Box (Four 2x2 Corner Cleats)</h3>
        <p><strong>Default attic blocking:</strong> During the attic pass, fit <strong>two flat 2x4 blocks between ceiling joists</strong> (spanning bay at 27&quot;-39&quot; from south, one 0&quot;-3-1/2&quot; and one 4-1/2&quot;-8&quot; off west wall) pressed flush on ceiling lath and end- or toe-screwed into joists with <strong>#10 &times; 3-1/2&quot; wood screws</strong>. <strong>Firestop (no clashing trim ring):</strong> Gun ASTM E814 red fireblock caulk flush into the 1/4&quot; ceiling gap around the 6&quot; pipe (hidden inside closed wood box). Mount 8-5/8&quot; &times; 7-1/2&quot; stainless covers and measure ceiling gap (4-1/2&quot;-11-1/2&quot;). Screw <strong>four 2x2 corner cleat blocks (1-1/2&quot; &times; 1-1/2&quot; &times; 1-3/4&quot;)</strong> at the 4 inside corners of the 8-7/8&quot; &times; 7-5/8&quot; outline (each sits <strong>9/16&quot; to 5/8&quot; clear of the 6&quot; pipe</strong>) into the 2x4 attic blocking with #10 &times; 3-1/2&quot; screws. Rip 1x14 primed pine to (gap + 1&quot; lap): two <strong>7-5/8&quot;</strong> side returns + one <strong>10-3/8&quot;</strong> front board. Prime all 6 faces first; nail with galvanized 16-ga &times; 1-3/4&quot; finish nails into cleats (plus wood glue &amp; galvanized 18-ga &times; 1-1/2&quot; brads at front-to-side edges); <strong>fill, sand, spot-prime, caulk ceiling seam, paint, let cure, then 100% silicone at wall tile last</strong>.</p>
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
              <th style="width:30%">Material &amp; Specification</th>
              <th style="width:20%">Net Required</th>
              <th style="width:25%">Buy Quantity</th>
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
      {header_html(d, "HE-04", "4 / 5", "Equipment & Tools Needed, On-Site Items & Flat-Roof Rules", "Complete tool loadout, verified vs planned on-site items, and Mechanical Code / NRCA flat-roof termination rules", "Builder Plan")}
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
      <div class="grid-equal" style="margin-top:4px">
        <div class="card">
          <h3>Equipment &amp; Tools Needed</h3>
          <ul class="step-list">
            {tool_items}
          </ul>
        </div>
        <div class="card">
          <h3>Flat-Roof Penetration &amp; Code Rules</h3>
          <ul class="step-list">
            <li><strong>Setbacks (2025 California Mechanical Code Section 502 &amp; San Francisco Mechanical Code Section 504):</strong> At least 3 ft from property lines, at least 3 ft from operable windows/doors/skylights, and at least 10 ft from mechanical air intakes (or at least 3 ft above an intake within 10 ft).</li>
            <li><strong>Recommended tall flat-roof flashing (NRCA):</strong> Minimum 8&quot; vertical base flashing above roof membrane (8&quot;-12&quot; tall cone) + pipe trimmed to cone height + 4&quot; + clamped storm collar + 12&quot;-18&quot; clear discharge height above roof. Licensed roofer performs membrane tie-in using cold adhesive/self-adhered plies or fire-watched torch work.</li>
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
      {header_html(d, "HE-05", "5 / 5", "Chronological Build Sequence, Field Measurements & Open Items", "Exact 8-step physical sequence from backing & tile check through pre-cut top pipe, tall cone, and 4-cleat ceiling box", "Builder Plan")}
      <div class="card">
        <h3>Chronological Installation Sequence (8 Physical Steps)</h3>
        <ol class="step-list">
          <li><strong>Verify wall backing, tile, HD-1 plate height, upper chimney bracket &amp; hang Zephyr hood:</strong> Verify 2x6/2x10 backing before close-in. On finished tile, measure roughed-in 1-gang HD-1 cover-plate bottom (~82-1/4&quot;-85-1/4&quot; AFF at 35-1/4&quot; from south), drill &amp; mount the Zephyr upper chimney bracket near cover top (~111&quot;-116&quot; AFF) while wall is open, and hang hood at 67&quot; AFF planned (66&quot; min and at least 12&quot; below HD-1 plate).</li>
          <li><strong>Connect Circuit 7 90-degree whip BEFORE setting 6&quot; pipe:</strong> With Dining Subpanel circuit 7 (15 A AFCI + handle lock) locked OFF, have the qualified electrician land a low-profile 90-degree flex whip (exiting down or north) from HD-1 into the hood top box before the 6&quot; pipe narrows front clearance to 1&quot;-1-3/4&quot;.</li>
          <li><strong>Plumb existing 6&quot; ceiling hole down &amp; transfer center up to roof deck:</strong> Hang a plumb bob down from the center of the 121-1/2&quot; ceiling hole to verify alignment over the 33&quot; hood collar. In the 66&quot; attic, hang the bob from the underside of the roof deck until its point centers in the ceiling hole (or shoot a vertical laser up from hole center) and mark deck. If a rafter hits the mark, STOP and ask owner; after owner go, dry-weather &amp; 3 ft / 10 ft setback checks, cut one 6-1/2&quot; roof hole between rafters.</li>
          <li><strong>Install bottom &amp; middle 5-ft pipe sections + default 2x4 attic blocking:</strong> Push bottom 5-ft 26-gauge section up from kitchen onto 77-3/4&quot; collar (three #8 &times; 1/2&quot; screws clear of damper flaps + UL 181 tape &amp; mastic). Join middle 5-ft section in attic (crimped end down) and strap to joist side. Fit two flat 2x4 blocks between ceiling joists pressed flush on ceiling lath (27&quot;-39&quot; from south, 0&quot;-8&quot; from west wall) using #10 &times; 3-1/2&quot; wood screws.</li>
          <li><strong>Pre-cut top pipe section, flash 8&quot;-12&quot; tall cone, clamp storm collar &amp; set gooseneck cap:</strong> Measure middle attic joint to roof deck, add 1-1/2&quot; lap + installed cone height + 4&quot;, pre-cut third 5-ft stick with snips, lower onto middle section, seal &amp; strap to rafter sides (no roof-deck screws). Slide 8&quot;-12&quot; tall cone over pipe &amp; bond watertight; check/trim pipe square to cone height + 4&quot; (12&quot;-16&quot;); clamp &amp; seal 6&quot; storm collar 1/4&quot; above cone; fasten raised 6&quot; gooseneck damper cap (12&quot;-18&quot; clear).</li>
          <li><strong>Firestop ceiling, hose-test roof flashing &amp; test 685 CFM airflow:</strong> Gun ASTM E814 red fireblock caulk flush into the 121-1/2&quot; ceiling gap around the 6&quot; pipe. Run controlled dry-weather hose test (verify attic rafters bone-dry) and test all 3 blower speeds + quiet damper drop.</li>
          <li><strong>Slide stainless covers &amp; screw four 2x2 corner cleats:</strong> Fit lower/upper 8-5/8&quot; &times; 7-1/2&quot; stainless covers onto hood &amp; upper bracket; measure ceiling gap (4-1/2&quot;-11-1/2&quot;). Screw four 1-3/4&quot;-long 2x2 corner cleat blocks at the 4 inside corners of the 8-7/8&quot; &times; 7-5/8&quot; outline (9/16&quot; clear of 6&quot; pipe) into the 2x4 attic blocking with #10 &times; 3-1/2&quot; wood screws.</li>
          <li><strong>Fit, sand, caulk, paint &amp; silicone 3-sided 1x14 ceiling box:</strong> Rip two 7-5/8&quot; side returns and one 10-3/8&quot; front board to (gap + 1&quot; lap), prime all 6 faces, fasten with galvanized 16-ga &times; 1-3/4&quot; nails into cleats and glue + 18-ga &times; 1-1/2&quot; brads at front corners; fill, sand, spot-prime, caulk ceiling seam, apply final paint, let cure, and run 100% silicone at wall tile last.</li>
        </ol>
      </div>
      <div class="grid-equal">
        <div class="card">
          <h3>Field Measurements Required Before Cutting</h3>
          <ul class="step-list">
            <li><strong>Floor buildup, backing &amp; HD-1 plate bottom:</strong> Confirm +3/4&quot; provisional floor buildup, wood backing bite, and exact HD-1 cover-plate height.</li>
            <li><strong>Attic height, plumb &amp; top-stick length:</strong> Verify clear attic height at 33&quot; plumb line, clear rafter bay, and middle-joint-to-deck distance + cone height.</li>
            <li><strong>Post-raise cover gap:</strong> Measure exact stainless cover-to-ceiling gap before ripping 1x14 pine.</li>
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

  <!-- PAGE 1: PART 0 OVERVIEW & 4 FIELD DECISIONS UP FRONT -->
  <section class="sheet" id="g-part-0">
    <div>
      {header_html(d, "Part 0", "1 / 9", "How the Straight-Up Vent & Flat-Roof Exit Work", "Step-by-step guide for the straight 6\" pipe, stainless chimney cover, tall flat-roof flashing, ceiling box, tools & supplies", "Guided Plan")}
      <div class="hold-strip">
        <strong>Before cutting the flat roof:</strong> {esc(d['governing_hold'])}
      </div>
      <div class="facing-cue">
        <strong>You are standing in the kitchen facing west (the range wall).</strong> South step corner is 0&quot; on your left; north corner is 66-1/4&quot; on your right (18&quot; south cabinet + 30&quot; range + 18&quot; north cabinet + 1/4&quot; north filler scribe).
      </div>
      <div class="grid-2">
        <div class="svg-frame">
          {svg_full_vertical_section(plain_guided=True)}
          <div class="svg-cap"><span>Equal scale 1/4&quot; to 1 ft</span><span>Straight up &middot; no elbows</span></div>
        </div>
        <div>
          <div class="card">
            <h3>The Design &amp; Parts</h3>
            <p>Exhaust rises <strong>straight up with no elbows</strong> from the 30&quot; Zephyr hood's 6&quot; collar (33&quot; from south, 3-3/4&quot; off wall tile) inside its <strong>8-5/8&quot; &times; 7-1/2&quot; stainless chimney cover</strong>, through the 121-1/2&quot; ceiling, and across the <strong>66&quot; attic</strong>. A <strong>3-sided painted 1x14 pine box</strong> on four 2x2 corner cleats closes the top gap; on the roof, a recommended <strong>8&quot;-12&quot; tall cone</strong>, <strong>6&quot; storm collar</strong>, and <strong>raised 6&quot; gooseneck cap</strong> keep exhaust 12&quot;-18&quot; clear.</p>
          </div>
          <div class="card">
            <h3>4 Field Decisions Made on Site</h3>
            <table class="sched">
              <thead><tr><th style="width:24%">Decision</th><th style="width:36%">Choices on Site</th><th style="width:40%">How to Choose &amp; What It Changes</th></tr></thead>
              <tbody>
                {fd_rows}
              </tbody>
            </table>
            <p style="margin-top:3px;color:#7a4206;"><strong>Pre-cut rafter stop rule:</strong> {esc(d['rafter_stop_rule'])}</p>
          </div>
          <div class="card">
            <h3>Order of Work (Parts 1 to 8)</h3>
            <p><strong>Start:</strong> Stage Tools (Part 7) &amp; Supplies (Part 6 — buy the tall roof flashing only after checking the roof surface in Part 2). <strong>Part 1:</strong> Upper bracket, hood hang, wire whip <em>before</em> pipe, plumb check. <strong>Part 2:</strong> Roof surface &amp; 6-1/2&quot; cut. <strong>Part 3:</strong> Pipe one section at a time + flat 2x4 attic blocks + pre-cut top stick. <strong>Part 4:</strong> Tall cone, collar, cap &amp; tests. <strong>Part 5:</strong> Firestop, covers &amp; 3-sided box. <strong>Part 8:</strong> Site items &amp; manuals.</p>
          </div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 0 — inspect flat-roof surface type and measure the roughed-in hood electrical box before cutting or buying flashing.", "1 / 9")}
  </section>

  <!-- PAGE 2: PART 1 HANG HOOD, CONNECT ELECTRICAL WHIP FIRST & PLUMB CHECK -->
  <section class="sheet" id="g-part-1">
    <div>
      {header_html(d, "Part 1", "2 / 9", "Hang the Hood, Wire the Electrical Whip & Plumb Ceiling Hole", "Pre-mount the upper chimney bracket, hang the hood, wire the top box before pipe, and transfer true plumb to the roof deck", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 1:</strong> 25-ft tape measure &middot; Plumb bob with string (plus vertical plumb-dot laser if available) &middot; 8-ft step ladder &amp; headlamp &middot; Drill/driver with masonry tile bit &amp; #2 Phillips/square driver bit &middot; Zephyr mounting screws &amp; upper bracket &middot; Low-profile 90-degree flex whip (from Kitchen Electrical Plan supplies; Circuit 7 locked OFF).
      </div>
      <div class="svg-frame" style="margin-bottom:4px">
        {svg_guided_step(1)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Measure the 1-gang electrical box cover plate, pre-mount the upper chimney bracket &amp; hang the hood</span></div>
        <div>Measure the roughed-in 1-gang electrical box at <strong>35-1/4&quot; from the south corner</strong> (about 83&quot; to 86&quot; above finished floor): keep the hood bottom at <strong>67&quot; above finished floor</strong> (67-3/4&quot; off bare wood subfloor) — at least 66&quot; for the Viking range and at least <strong>12&quot; below the box cover plate</strong> (about 70-1/4&quot; upper stop if box sits at 83&quot;; 12&quot; gives 10-3/4&quot; hood height plus 1-1/4&quot; whip bend room). While the upper wall is open, drill and screw the Zephyr upper chimney bracket centered on 33&quot; near 111&quot; to 116&quot; (just below planned cover top), then mount the hood on solid wood backing.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Helpful mark:</strong> Mark the 33&quot; centerline and 8-5/8&quot; stainless cover edges (28-11/16&quot; and 37-5/16&quot; from south) on painter's tape.</div>
          <div class="g-watch"><strong>Height guard:</strong> Mounting below 66&quot; breaks the Viking manual's 30&quot; minimum clearance above the 36&quot; cooktop.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Connect the Circuit 7 90-degree electrical whip into the hood BEFORE installing the 6&quot; pipe</span></div>
        <div>The 6&quot; pipe sits <strong>3/4&quot; off the tile at 33&quot; center</strong> and leaves only <strong>1&quot; to 1-3/4&quot;</strong> along its curved back opposite the 35-1/4&quot; wall box. With Dining Subpanel circuit 7 locked OFF, have the qualified electrician connect a low-profile 90-degree flex whip (exiting down or north) from the 1-gang box into the hood's top wiring compartment now before any pipe blocks access.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Hang a plumb bob down from the 6&quot; ceiling hole, then transfer center up to the attic roof deck</span></div>
        <div>First hang the plumb bob <strong>down</strong> from the center of the existing 6&quot; ceiling hole (121-1/2&quot;) to confirm it points straight to the 33&quot; hood collar (77-3/4&quot;). Next climb into the <strong>66&quot; attic</strong> (verify clear height at this spot) and hold the plumb-bob string against the underside of the roof deck until the bob point hangs centered in the 6&quot; ceiling hole below (or shoot a vertical plumb-dot laser straight up from the hole center), then mark the roof deck.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Ceiling hole aligns over the 33&quot; collar below and attic roof mark lands cleanly between rafters above.</div>
          <div class="g-watch"><strong>Stop rule:</strong> Never cut a second ceiling hole and never cut a roof rafter. If a rafter sits on the mark, STOP and ask the owner.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 1 — finish wall tile, upper chimney bracket, hood hang, whip hookup, and plumb transfer before cutting the roof.", "2 / 9")}
  </section>

  <!-- PAGE 3: PART 2 FLAT-ROOF CHECKS, PLAIN-SIGHT SURFACE MATCH & 6-1/2" ROOF OPENING -->
  <section class="sheet" id="g-part-2">
    <div>
      {header_html(d, "Part 2", "3 / 9", "Check Roof Clearances, Identify Roof Surface & Cut 6-1/2\" Hole", "Confirm owner go, dry weather, 3-foot / 10-foot clearances, and flat-roof surface type before cutting one round hole", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 2:</strong> 25-ft tape measure &middot; Drill with long 1/8&quot; locator bit &middot; 6-1/2&quot; hole saw or reciprocating saw &middot; Headlamp, safety glasses, N95 mask &amp; gloves &middot; Temporary weather tarp/plug &amp; roof cleaner (licensed roofer on flat roof in dry weather).
      </div>
      <div class="svg-frame" style="margin-bottom:4px">
        {svg_guided_step(2)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Confirm owner go, dry weather, and 3-foot / 10-foot exterior clearances</span></div>
        <div>Drill a small 1/8&quot; locator hole straight up at the attic plumb mark to spot the center on top of the flat roof. Measure across the roof: keep the opening at least <strong>3 ft from property lines</strong>, at least <strong>3 ft from operable windows, doors, or skylights</strong>, and at least <strong>10 ft from any mechanical outside-air intake</strong> (or at least 3 ft above an intake within 10 ft).</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> All exterior distances meet the 3 ft and 10 ft clearance rules with clear dry weather ahead.</div>
          <div class="g-watch"><strong>Dry-roof rule:</strong> Confirm any active roof leak check is dry and keep a temporary rain plug on hand before opening the roof.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Look at the flat-roof surface so you buy and bond the matching 8&quot; to 12&quot; tall cone</span></div>
        <div>Identify what covers the roof before buying or setting the tall-cone flashing: <strong>(A) Granule-surfaced roll sheets</strong> (looks like coarse mineral sandpaper in lapped 3-ft rolls) uses an asphalt/bitumen tall cone and compatible asphalt roof cement; <strong>(B) Tar and gravel</strong> (loose/embedded gravel over black asphalt) has the roofer scrape gravel to smooth black plies and bed the flange in roof mastic and reinforcing fabric; <strong>(C) Smooth rubber or plastic sheet</strong> (single smooth white, gray, or black sheet) uses a matching heat-welded flange or tall rubber boot curb.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Fire safety:</strong> Prefer cold-applied adhesive or self-adhered flashing plies; any open-flame torch work is by the licensed roofer with a fire watch.</div>
          <div class="g-watch"><strong>Likely mistake:</strong> Mixing asphalt roof cement onto a rubber or plastic single-ply roof chemical-burns the sheet and causes leaks.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Cut one clean 6-1/2&quot; round roof opening centered between the rafters</span></div>
        <div>Saw a clean <strong>6-1/2&quot; round opening</strong> through the roof surface and wood sheathing centered on the locator hole between the rafters (1/4&quot; play around the 6&quot; pipe). If the existing 6&quot; kitchen ceiling hole below feels tight, ease that same hole to 6-1/2&quot; round so the pipe slides smoothly without cutting a second hole.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Clean 6-1/2&quot; circle between intact rafters, 18&quot; of roof around hole brushed clean and dry.</div>
          <div class="g-watch"><strong>Order guard:</strong> Do not mount the roof cap yet — the pipe sections assemble through this hole first in Part 3.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 2 — never cut a roof rafter; if work pauses after cutting the hole, seal it immediately with a temporary weather cover.", "3 / 9")}
  </section>

  <!-- PAGE 4: PART 3 INSTALL STRAIGHT 6" PIPE SECTION BY SECTION + ATTIC BLOCKING + PRE-CUT TOP STICK -->
  <section class="sheet" id="g-part-3">
    <div>
      {header_html(d, "Part 3", "4 / 9", "Build the Straight 6\" Pipe One Section at a Time + Attic Blocks", "Bottom section from kitchen, middle section + two flat 2x4 ceiling blocks in 66\" attic, and pre-cut top section from roof", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 3:</strong> 25-ft tape, tin snips &amp; crimper &middot; Impact driver with 1/4&quot; hex &amp; #2 Phillips/square driver bits &middot; Tape squeegee, mastic brush &amp; gloves &middot; <strong>3 five-foot sections</strong> of 6&quot; 26-gauge smooth pipe + 2 connector sleeves &middot; #8 &times; 1/2&quot; sheet-metal screws &middot; Foil duct tape &amp; 1 qt mastic &middot; 1-1/2&quot; strap + #10 &times; 1-1/2&quot; strap screws &middot; <strong>2x4 &times; 8-ft stud + #10 &times; 3-1/2&quot; wood screws</strong>.
      </div>
      <div class="svg-frame" style="margin-bottom:4px">
        {svg_guided_step(3)}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">From the kitchen ladder: push the bottom 5-ft pipe section up and seat it on the hood collar</span></div>
        <div>Total straight pipe is about <strong>11 ft 10-3/4 in</strong> (11 ft 3 in to 12 ft 7 in rounded range), which cannot tilt upright as one piece inside a 121-1/2&quot; room. Snap-lock the first 5-ft section closed, slide its top up through the ceiling hole into the attic, and seat its bottom onto the 77-3/4&quot; hood collar. Drive three <strong>#8 &times; 1/2&quot; pan-head screws</strong>, flip both internal hood damper flaps by hand to confirm they swing clear of the screw tips, then seal with <strong>rigid aluminum foil duct tape</strong> and <strong>duct mastic</strong>.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Inside the 66&quot; attic: join the middle 5-ft section &amp; screw two flat 2x4 ceiling-box blocks on the lath</span></div>
        <div>Tilt the middle 5-ft section upright along the open rafter bay (or lower it down through the 6-1/2&quot; roof hole if your attic height at the plumb line is under 66&quot;), slip its <strong>crimped male end downward</strong> 1-1/2&quot; onto the bottom section, drive three #8 &times; 1/2&quot; screws, foil-tape and mastic, and strap to the ceiling joist side with 1-1/2&quot; strap and #10 &times; 1-1/2&quot; screws. <strong>Standard attic blocking:</strong> cut two <strong>2x4 blocks</strong> to span tight between the ceiling joists across the 33&quot; line (27&quot; to 39&quot; from south: one block 0&quot; to 3-1/2&quot; off the west wall, one block 4-1/2&quot; to 8&quot; out), press them <strong>flush on top of the ceiling lath</strong>, and end-screw or toe-screw into the joists with <strong>#10 &times; 3-1/2&quot; wood screws</strong>.</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Pre-cut the top 5-ft pipe section to formula, lower it from the flat roof &amp; strap to rafter sides</span></div>
        <div>Measure from the top of the middle pipe section in the attic up to the top of the flat-roof deck (typically ~12&quot;). Add <strong>1-1/2&quot; bottom overlap + your flashing cone height (8&quot; to 12&quot;) + 4&quot;</strong> (about 27&quot; to 31&quot; total), and <strong>cut the third 5-ft stick on the roof with tin snips before lowering it</strong> (an uncut 5-ft stick would stick up 4 ft). Lower the cut piece crimped-end-down 1-1/2&quot; onto the middle section, drive three #8 &times; 1/2&quot; screws, tape and mastic, and strap to the vertical sides of the roof rafters.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Pre-cut pipe stands cone height + 4&quot; (12&quot; to 16&quot;) above the roof deck, ready for the cone, collar, and cap.</div>
          <div class="g-watch"><strong>Roof-deck guard:</strong> Keep straps clear of the 24&quot; attic walkway from the hallway hatch and never drive screws upward into the roof deck.</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 3 — install the two flat 2x4 ceiling-lath blocks with 3-1/2\" screws now so Part 5 cleats bite solid wood.", "4 / 9")}
  </section>

  <!-- PAGE 5: PART 4 TALL ROOF FLASHING, STORM COLLAR, GOOSENECK CAP & TESTS -->
  <section class="sheet" id="g-part-4">
    <div>
      {header_html(d, "Part 4", "5 / 9", "Flash the Tall Roof Cone, Mount Gooseneck Cap & Run Live Tests", "Slide the 8\"-12\" cone over the pipe, trim to cone height + 4\", clamp storm collar, mount raised cap, and test", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 4:</strong> 25-ft tape, roofing trowel, tin snips, 1/4&quot; nut driver, caulk gun &amp; garden hose &middot; Recommended <strong>8&quot; to 12&quot; tall-cone flat-roof flashing</strong> + 2 tubes exterior roof sealant &middot; <strong>6&quot; storm collar</strong> + <strong>raised 6&quot; metal gooseneck damper cap</strong> (1/4&quot;-1/2&quot; pest screen).
      </div>
      <div class="svg-frame" style="margin-bottom:4px">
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
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Check/trim pipe square to cone height + 4&quot;, clamp the 6&quot; storm collar &amp; mount the gooseneck cap</span></div>
        <div>Check that the 6&quot; pipe top sits square at <strong>installed cone height + 4&quot;</strong> above the roof deck (<strong>12&quot; to 16&quot; above deck</strong>; 14&quot; for a 10&quot; cone — leaving a full 4&quot; above the cone top for the 1/4&quot; gap, 1-1/2&quot; storm collar band, and 2-1/4&quot; cap slip-on throat). Clamp the <strong>6&quot; storm collar</strong> tight <strong>1/4&quot; above the cone top</strong> and seal its upper lip with exterior roof sealant. Slip and screw the <strong>raised 6&quot; metal gooseneck exhaust cap</strong> onto the pipe so its exhaust opening sits <strong>12&quot; to 18&quot; clear above the flat roof</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Damper &amp; screen check:</strong> Reach inside the gooseneck throat before fastening to verify the backdraft damper swings smoothly and the 1/4&quot; to 1/2&quot; pest mesh is secure.</div>
          <div class="g-watch"><strong>Watch out:</strong> Never cut to a fixed 14&quot; if using a 12&quot; cone — always measure 4&quot; above your actual installed cone top.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Run a controlled dry-weather water test and test all 3 hood fan speeds</span></div>
        <div>Flow water from a garden hose around the flashed base on the roof while a helper checks from the 66&quot; attic with a headlamp that the wood sheathing and rafters stay completely dry. Turn Dining Subpanel circuit 7 ON and run fan speeds 1, 2, and 3 (685 cubic feet per minute on High): verify strong outdoor discharge and listen for quiet damper closure when shut off.</div>
      </div>
    </div>
    {footer_html(d, "Part 4 — do not close the kitchen ceiling box in Part 5 until the attic underside tests bone-dry.", "5 / 9")}
  </section>

  <!-- PAGE 6: PART 5 FIRESTOP, STAINLESS COVERS & TRUE-SCALE 4-CLEAT 3-SIDED CEILING BOX -->
  <section class="sheet" id="g-part-5">
    <div>
      {header_html(d, "Part 5", "6 / 9", "Firestop Ceiling, Fit Covers & Build 3-Sided 1x14 Ceiling Box", "Seal the 121-1/2\" ceiling gap with red fireblock caulk, slide stainless covers, and mount the 4-corner-cleat wood box", "Guided Plan")}
      <div class="equip-strip">
        <strong>Equipment &amp; Supplies for Part 5:</strong> Caulk gun, miter/table saw, 16-ga finish &amp; 18-ga brad nailers, drill with #2 Phillips/square bit, sanding sponge &amp; brush &middot; 2 tubes red fireblock caulk &middot; <strong>1x14 &times; 6-ft primed pine</strong>, 2x2 &times; 4-ft stock, <strong>#10 &times; 3-1/2&quot; wood screws</strong>, galvanized 16-ga &times; 1-3/4&quot; &amp; 18-ga &times; 1-1/2&quot; nails, wood glue, spackle, 1 qt primer, paintable caulk &amp; 100% silicone.
      </div>
      <div class="svg-frame" style="margin-bottom:4px">
        {svg_ceiling_box_cut_diagram()}
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">1</span><span class="g-title">Gun red fireblock caulk flush at the 121-1/2&quot; ceiling, then mount the stainless chimney covers</span></div>
        <div>Fill the 1/4&quot; gap between the 6&quot; metal pipe and the 121-1/2&quot; ceiling plaster flush with <strong>red fireblock sealant</strong> so the penetration is fire- and draft-tight inside the closed wood box. Set the lower and upper <strong>8-5/8&quot; wide by 7-1/2&quot; deep telescoping stainless covers</strong> onto the hood canopy and the upper bracket installed in Part 1, slide the upper cover up, and measure the remaining ceiling gap (<strong>4-1/2&quot; to 11-1/2&quot;</strong>).</div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">2</span><span class="g-title">Screw four 2x2 corner cleats inside the 8-7/8&quot; by 7-5/8&quot; outline &amp; cut the 1x14 boards</span></div>
        <div>Mark an <strong>8-7/8&quot; wide by 7-5/8&quot; deep</strong> rectangle on the ceiling centered at 33&quot; from south (1/8&quot; clearance per side around the cover). Cut <strong>four 1-3/4&quot;-long blocks from 2x2 stock</strong> and screw them into the 4 inside corners (each block sits <strong>9/16&quot; to 5/8&quot; clear of the 6&quot; pipe</strong>) up into the flat 2x4 attic blocks with <strong>#10 &times; 3-1/2&quot; wood screws</strong>. Rip <strong>1x14 primed pine</strong> to height <strong>(ceiling gap + 1&quot; overlap)</strong> and cut <strong>two 7-5/8&quot; side returns</strong> plus <strong>one 10-3/8&quot; front board</strong>.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> All four corner cleats sit solid against the ceiling at least 9/16&quot; clear of the 6&quot; pipe, and dry-fit boards leave 1/8&quot; play around the stainless cover.</div>
          <div class="g-watch"><strong>Likely mistake:</strong> Never run full-length 2x2 side or front bars across the 6&quot; pipe — full bars collide with the pipe; use the four 1-3/4&quot; corner blocks shown above.</div>
        </div>
      </div>
      <div class="g-action">
        <div class="g-action-head"><span class="g-num">3</span><span class="g-title">Prime all 6 faces, nail to corner cleats, fill &amp; sand BEFORE caulk/paint, then silicone tile LAST</span></div>
        <div>Prime <strong>all 6 faces and cut ends</strong> first. Glue and pin the front board onto the two side edges with <strong>galvanized 18-gauge &times; 1-1/2&quot; brads</strong> (prevents splitting 3/4&quot; pine), then nail the U-box onto the four 2x2 ceiling cleats with <strong>galvanized 16-gauge &times; 1-3/4&quot; finish nails</strong>. <strong>Exact finish order:</strong> fill nail holes, <strong>sand smooth</strong>, spot-prime, gun <strong>paintable acrylic caulk</strong> at the ceiling seam, apply final paint (after owner picks color), let cure, and run <strong>100% silicone</strong> at the wall tile last.</div>
        <div class="g-meta">
          <div class="g-tip"><strong>Pass check:</strong> Box sits tight to ceiling, front overlaps both sides cleanly, and stainless cover remains removable below the 1&quot; lap.</div>
          <div class="g-watch"><strong>Finish guard:</strong> Sand before caulking (sanding smears caulk), and never put 100% silicone on before final paint cures (paint will not stick to silicone).</div>
        </div>
      </div>
    </div>
    {footer_html(d, "Part 5 — fill and sand before caulking the ceiling seam, and apply 100% silicone at wall tile only after paint cures.", "6 / 9")}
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
    {footer_html(d, "Part 6 — confirm existing flat-roof surface type in Part 2 before buying the 8\"-12\" tall-cone flashing.", "7 / 9")}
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
      <div class="card" style="margin-top:5px">
        <h3>Pre-Work Crew &amp; Safety Readiness</h3>
        <ul class="step-list">
          <li><strong>Two-person pass for Part 3:</strong> Have one person on the 8-ft step ladder in the kitchen and one person on walk-boards off the 24&quot; hallway-hatch attic walkway when joining the three pipe sections and installing the flat 2x4 ceiling blocks.</li>
          <li><strong>Licensed roofer &amp; rain protection:</strong> Flat-roof cutting and tall-cone flashing require dry weather, a temporary weather plug/tarp on standby, and cold-applied adhesive or fire-watched roofing tools matched to the roof surface.</li>
          <li><strong>Electrical lock-off:</strong> Keep Dining Subpanel circuit 7 (15-amp arc-fault breaker with handle lock) locked OFF until the low-profile 90-degree flex whip is landed and closed inside the hood wiring compartment.</li>
        </ul>
      </div>
    </div>
    {footer_html(d, "Part 7 — stage all tools, foil tape, mastic, storm collar, and temporary weather plug before opening the flat-roof deck.", "8 / 9")}
  </section>

  <!-- PAGE 9: PART 8 ON-SITE ITEMS, FIELD LIMITS, OPEN ITEMS & MANUALS -->
  <section class="sheet" id="g-part-8">
    <div>
      {header_html(d, "Part 8", "9 / 9", "On-Site Items, Sourced Limits, Open Choices & Manuals", "Verified vs planned site items, code & manual limits, open owner choices, and wiki manual links", "Guided Plan")}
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
      <div class="grid-equal" style="margin-top:4px">
        <div class="card">
          <h3>Sourced Field Decision Limits</h3>
          <ul class="step-list">
            <li><strong>Hood height window:</strong> 66&quot; minimum above finished floor (Viking manual page 11: 30&quot;-36&quot; above 36&quot; cooktop) and at least 12&quot; below the 1-gang electrical box cover plate (set by the 10-3/4&quot; Zephyr hood canopy height plus 1-1/4&quot; 90-degree whip bend room; ~70-1/4&quot; upper stop if box sits at 83&quot;; 67&quot; planned).</li>
            <li><strong>Roof setbacks:</strong> At least 3 ft from property lines and operable windows/skylights, and at least 10 ft from mechanical air intakes or 3 ft above an intake within 10 ft (2025 California Mechanical Code Section 502 &amp; San Francisco Mechanical Code Section 504).</li>
            <li><strong>Flat-roof flashing &amp; trim height:</strong> Recommended minimum 8&quot; vertical base flashing cone (NRCA low-slope guideline), pipe trimmed to cone height + 4&quot; (12&quot;-16&quot;), and 12&quot;-18&quot; clear cap discharge above roof.</li>
            <li><strong>Airflow resistance budget:</strong> 12 ft straight 6&quot; smooth steel pipe plus 30 ft raised roof cap uses 42 ft out of the Zephyr manual's 100-ft maximum equivalent duct budget.</li>
          </ul>
        </div>
        <div class="card">
          <h3>Open Owner Choices &amp; Manuals</h3>
          <ul class="step-list">
            {open_items_html}
            <li><strong>Hood Manuals:</strong> {esc(h['model'])} &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a> ({esc(h['install_manual_where'])})</li>
            <li><strong>Range Manual:</strong> {esc(r['model'])} &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a> ({esc(r['install_manual_where'])})</li>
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
