#!/usr/bin/env python3
"""Dedicated Crew-Guide Edition generator for `plans/kitchen-hood-exhaust/guided-en.html` (Rev R8).

Follows the Guided Plan field crew-guide rules (`plan-producer` §0A & `plans/kitchen-electrical/guided.css`):
- Distinct visual identity from `builder-en.html`: warm `#fffefa` cream paper, Georgia serif Part headers,
  clean top kicker, zero engineering schedule tables on step pages, and zero 8-line prose walls.
- Drawing-led field layout: 1 overview drawing on Part 0 + 15 dedicated `360`-unit action drawings across
  Parts 1..5 (one dedicated diagram right beside every numbered action 1, 2, 3 showing only that action's
  numbers and movement).
- Explicit `Field decision` cards (naming who decides, limits & what sets them, and what each choice changes)
  and `Ask the owner` callout boxes right at the step where each choice happens, plus printable checkbox cards
  for Supplies to Buy (Part 6), Equipment & Tools (Part 7), and Open Decisions & Sourced Limits (Part 8).
"""
from __future__ import annotations

import html


def esc(s: object) -> str:
    return html.escape(str(s), quote=True)


GUIDED_CSS = """
@page {
  size: letter portrait;
  margin: 0.34in;
}
* { box-sizing: border-box; }
.nb { white-space: nowrap; }
html, body {
  margin: 0;
  padding: 0;
  background: #e5e9e4;
  color: #172d2c;
  font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  font-size: 9.4pt;
  line-height: 1.33;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
a { color: #0e6159; text-underline-offset: 2px; }
.screen-bar {
  max-width: 7.82in;
  margin: 12px auto 0;
  padding: 8px 14px;
  background: #116e66;
  color: #fffefa;
  border-radius: 6px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 9.2pt;
}
.screen-bar a {
  color: #e6fffb;
  text-decoration: underline;
  margin-left: 12px;
  font-weight: 600;
}
@media print {
  html, body { background: #ffffff; }
  .no-print { display: none !important; }
  section.sheet {
    margin: 0 !important;
    box-shadow: none !important;
    border: none !important;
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
section.sheet {
  width: 7.82in;
  height: 10.26in;
  max-height: 10.26in;
  margin: 14px auto;
  padding: 0.11in 0.17in;
  background: #fffefa;
  border: 1pt solid #b6c9c5;
  box-shadow: 0 3px 12px rgba(0, 0, 0, 0.08);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
}
.g-kicker {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 8.4pt;
  font-weight: 650;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #465c5a;
  padding-bottom: 2px;
}
.g-opener {
  border-top: 3.5pt solid #116e66;
  padding: 5px 0 5px;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 2.15in;
  column-gap: 0.17in;
  align-items: start;
}
.g-opener.wide-right {
  grid-template-columns: minmax(0, 1fr) 3.05in;
}
.g-opener.full {
  display: block;
}
.g-part-lbl {
  margin: 0;
  font-size: 8.6pt;
  font-weight: 700;
  color: #116e66;
  letter-spacing: 0.02em;
}
.g-h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-weight: 500;
  font-size: 17.5pt;
  line-height: 1.11;
  margin: 2px 0 4px;
  color: #132a28;
  letter-spacing: -0.01em;
}
.g-cue {
  margin: 0 0 3px;
  font-size: 9.5pt;
  font-weight: 650;
  color: #172d2c;
}
.g-grab-line {
  margin: 3px 0 0;
  padding: 4px 8px;
  background: #eef4ee;
  border-radius: 5px;
  font-size: 8.5pt;
  color: #263e3c;
  line-height: 1.28;
}
.g-hold-box {
  margin: 4px 0 0;
  padding: 4px 8px;
  border-left: 3.5pt solid #a84519;
  background: #fff2e7;
  font-size: 8.6pt;
  color: #4a2410;
  line-height: 1.28;
}
.g-step-row {
  border-top: 1pt solid #c6d6d2;
  padding: 6px 0 4px;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 3.38in;
  column-gap: 0.17in;
  align-items: start;
}
.g-step-head {
  display: flex;
  align-items: center;
  gap: 7px;
  margin: 0 0 3px;
}
.g-num-circle {
  flex: 0 0 auto;
  width: 21px;
  height: 21px;
  border-radius: 50%;
  background: #116e66;
  color: #ffffff;
  font-size: 10.2pt;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
.g-step-title {
  margin: 0;
  font-size: 10.8pt;
  font-weight: 750;
  line-height: 1.16;
  color: #122c2a;
}
.g-words p {
  margin: 3px 0;
  font-size: 9.1pt;
  line-height: 1.31;
}
.g-words b, .g-words strong {
  color: #0b4c45;
}
.g-decision {
  margin: 3px 0 0;
  padding: 4px 7px;
  border-left: 3pt solid #116e66;
  background: #eaf4f2;
  border-radius: 0 4px 4px 0;
  font-size: 8.5pt;
  line-height: 1.27;
}
.g-ask {
  margin: 3px 0 0;
  padding: 4px 7px;
  border-left: 3pt solid #a84519;
  background: #fff2e7;
  border-radius: 0 4px 4px 0;
  font-size: 8.5pt;
  line-height: 1.27;
}
.g-check-line {
  margin: 3px 0 0;
  font-size: 8.6pt;
  color: #14532d;
  font-weight: 600;
}
.g-fig {
  margin: 0;
  padding: 3px;
  background: #f3f6ef;
  border: 1pt solid #b6c9c5;
  border-radius: 6px;
}
.g-fig svg {
  display: block;
  width: 100%;
  height: auto;
}
.g-fig-cap {
  font-size: 8.3pt;
  color: #465c5a;
  margin: 2px 3px 0;
  display: flex;
  justify-content: space-between;
}
.g-fd-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 5px;
  margin-top: 4px;
}
.g-fd-card {
  padding: 4px 7px;
  background: #f3f6ef;
  border: 1pt solid #c4d4d0;
  border-left: 3pt solid #116e66;
  border-radius: 5px;
  font-size: 8.35pt;
  line-height: 1.24;
}
.g-fd-card.span-2 {
  grid-column: 1 / -1;
}
.g-fd-title {
  font-weight: 800;
  color: #0b4c45;
  font-size: 8.9pt;
  margin-bottom: 1px;
}
.g-shop-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 5px;
  margin-top: 4px;
}
#g-part-6 .g-shop-grid {
  gap: 3.5px;
}
#g-part-6 .g-shop-card {
  padding: 3px 7px;
  font-size: 8.2pt;
  line-height: 1.17;
}
#g-part-6 .g-shop-name {
  font-size: 8.6pt;
}
#g-part-6 .g-qty-pill {
  padding: 1px 6px;
  margin: 1px 0;
  font-size: 8.15pt;
}
.g-shop-card {
  padding: 4px 8px;
  background: #ffffff;
  border: 1pt solid #c2d2ce;
  border-radius: 6px;
  font-size: 8.5pt;
  line-height: 1.24;
}
.g-shop-name {
  font-weight: 750;
  color: #132a28;
  font-size: 9.0pt;
}
.g-qty-pill {
  display: inline-block;
  padding: 2px 7px;
  background: #e2f3ef;
  border: 1pt solid #8ac2b8;
  border-radius: 6px;
  font-weight: 800;
  font-size: 8.3pt;
  line-height: 1.24;
  color: #0b4c45;
  margin: 2px 0 2px;
}
.g-end-box {
  border-top: 3.5pt solid #8a6a1f;
  padding-top: 5px;
}
.g-sec-head {
  font-size: 10.3pt;
  font-weight: 800;
  color: #132a28;
  margin: 6px 0 3px;
}
.g-foot {
  border-top: 1pt solid #c6d6d2;
  padding-top: 4px;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 16px;
  font-size: 8.3pt;
  color: #465c5a;
}
.g-foot > span:last-child {
  flex-shrink: 0;
  text-align: right;
}
"""


def svg_zone_badge(active_part: int) -> str:
    """Compact 220x118 house-zone locator for each Part opener (`effPt >= 8.5pt`)."""
    zones = [
        (4, "Roof Cone or Curb (4A / 4B)", 18),
        (2, "Flat-Roof Cut (Part 2)", 37),
        (3, "66\" Attic & Pipe (Part 3)", 56),
        (5, "Ceiling & Wood Box (Part 5)", 75),
        (1, "Kitchen Range Wall (Part 1)", 94),
    ]
    rows = [
        '<text x="110" y="13" text-anchor="middle" font-size="12.2" font-weight="700" fill="#465c5a">Roof ↑ · Vertical Stack · Floor ↓</text>'
    ]
    for pno, label, y in zones:
        on = pno == active_part
        fill = "#116e66" if on else "#ffffff"
        stroke = "#0b4c45" if on else "#b6c9c5"
        tfill = "#ffffff" if on else "#39504e"
        fw = "800" if on else "600"
        rows.append(
            f'<rect x="6" y="{y}" width="208" height="17" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            f'<text x="110" y="{y + 12.2}" text-anchor="middle" font-size="11.8" font-weight="{fw}" fill="{tfill}">{esc(label)}</text>'
        )
    return (
        '<svg viewBox="0 0 220 118" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Where you are in the vertical run from roof down to kitchen floor">'
        + "".join(rows)
        + "</svg>"
    )


def svg_part0_overview() -> str:
    """320x318 clear overview diagram for Part 0 (`font-size >= 12.3 -> >= 8.2pt`)."""
    return """<svg viewBox="0 0 320 318" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Whole straight-up hood exhaust run from range wall to tall roof cone and gooseneck cap">
  <rect x="2" y="2" width="316" height="314" rx="6" fill="#fffefa"/>
  <!-- Roof deck & rafters -->
  <rect x="20" y="52" width="128" height="6" fill="#35524d"/>
  <rect x="20" y="58" width="128" height="11" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1"/>
  <!-- Tall cone + collar + gooseneck -->
  <polygon points="56,52 112,52 95,27 73,27" fill="#f6dccb" stroke="#a84519" stroke-width="1.5"/>
  <rect x="72" y="23" width="24" height="4" fill="#cbd5e1" stroke="#35524d" stroke-width="1.1"/>
  <path d="M 75 23 L 75 9 L 110 9 L 114 21 L 94 21" fill="#d9e6e3" stroke="#123f37" stroke-width="1.6"/>
  <!-- Attic cavity -->
  <rect x="22" y="69" width="124" height="80" fill="#f4f1e6" stroke="#c5bca8" stroke-dasharray="4 3"/>
  <text x="24" y="101" font-size="12.5" font-weight="800" fill="#123f37">66&quot;</text>
  <text x="24" y="116" font-size="12.4" font-weight="800" fill="#123f37">Attic</text>
  <text x="24" y="131" font-size="12.3" fill="#465c5a">5 ft 6 in</text>
  <!-- Two 12" side 2x4 blocks -->
  <rect x="57" y="141" width="16" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>
  <rect x="97" y="141" width="16" height="8" fill="#fde68a" stroke="#92400e" stroke-width="1.2"/>
  <!-- Ceiling -->
  <rect x="20" y="149" width="128" height="10" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1"/>
  <line x1="20" y1="159" x2="148" y2="159" stroke="#123f37" stroke-width="2.2"/>
  <!-- Straight 6" pipe -->
  <rect x="77" y="19" width="14" height="192" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.7"/>
  <!-- 3-sided wood box + stainless cover -->
  <rect x="69" y="159" width="30" height="16" fill="#fcecd2" stroke="#9e6416" stroke-width="1.4"/>
  <rect x="72" y="172" width="24" height="39" fill="none" stroke="#465c5a" stroke-width="1.3" stroke-dasharray="4 2"/>
  <!-- Roughed-in hood box -->
  <rect x="89" y="197" width="8" height="11" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>
  <!-- Hood & cabinets -->
  <polygon points="50,225 118,225 96,211 72,211" fill="#dfe9e2" stroke="#123f37" stroke-width="1.7"/>
  <rect x="24" y="248" width="32" height="36" fill="#eef4ee" stroke="#7b918c" stroke-width="1.2"/>
  <rect x="56" y="248" width="56" height="36" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.4"/>
  <text x="84" y="270" text-anchor="middle" font-size="12.3" font-weight="800" fill="#1e3a8a">Range</text>
  <rect x="112" y="248" width="32" height="36" fill="#eef4ee" stroke="#7b918c" stroke-width="1.2"/>
  <line x1="18" y1="284" x2="150" y2="284" stroke="#123f37" stroke-width="2.4"/>
  <text x="22" y="298" font-size="12.3" font-weight="700" fill="#116e66">0&quot; S</text>
  <text x="146" y="298" text-anchor="end" font-size="12.3" font-weight="700" fill="#116e66">66-1/4&quot; N</text>
  <text x="84" y="313" text-anchor="middle" font-size="12.4" font-weight="800" fill="#123f37">33&quot; center</text>

  <!-- Right-hand Part callouts -->
  <text x="155" y="21" font-size="12.4" font-weight="800" fill="#a84519">Part 4A/4B: Roof Exit</text>
  <text x="155" y="36" font-size="12.3" fill="#39504e">Tall cone OR wood curb</text>

  <text x="155" y="61" font-size="12.5" font-weight="800" fill="#123f37">Part 2: 6-1/2&quot; Roof Cut</text>
  <text x="155" y="76" font-size="12.3" fill="#39504e">Between intact rafters</text>

  <text x="155" y="106" font-size="12.5" font-weight="800" fill="#0c6862">Part 3: 3 Pipe Sticks</text>
  <text x="155" y="121" font-size="12.3" fill="#39504e">Crimped ends down</text>
  <text x="155" y="136" font-size="12.3" fill="#39504e">+ two 12&quot; side 2x4s</text>

  <text x="155" y="166" font-size="12.5" font-weight="800" fill="#9e6416">Part 5: 3-Sided Box</text>
  <text x="155" y="181" font-size="12.3" fill="#39504e">Opt A pine OR B poplar</text>

  <text x="155" y="214" font-size="12.5" font-weight="800" fill="#15803d">Part 1: Hang &amp; Power</text>
  <text x="155" y="229" font-size="12.3" fill="#39504e">Hood 67&quot; (66&quot; min)</text>
  <text x="155" y="244" font-size="12.3" fill="#39504e">90-degree whip first</text>
  <text x="155" y="263" font-size="12.3" font-weight="700" fill="#123f37">Ceiling: 121-1/2&quot;</text>
  <text x="155" y="279" font-size="12.3" fill="#465c5a">Cooktop: 36&quot;</text>
</svg>"""


# ── 15 DEDICATED 360-UNIT ACTION DRAWINGS ──

def svg_p1_a1() -> str:
    return """<svg viewBox="0 0 360 190" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: upper bracket at 111 to 116 inches, electrical plate bottom, and hood bottom at 67 inches">
  <rect x="14" y="10" width="150" height="146" fill="#fffefa" stroke="#123f37" stroke-width="2"/>
  <rect x="77" y="20" width="24" height="6" fill="#94a3b8" stroke="#123f37" stroke-width="1.2"/>
  <rect x="93" y="54" width="10" height="14" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>
  <polygon points="48,102 130,102 103,84 75,84" fill="#dfe9e2" stroke="#123f37" stroke-width="1.8"/>
  <rect x="52" y="124" width="74" height="32" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.3"/>
  <text x="89" y="144" text-anchor="middle" font-size="13.2" font-weight="700" fill="#1e3a8a">Cooktop</text>
  <text x="16" y="170" font-size="13.3" font-weight="700" fill="#116e66">0&quot; S</text>
  <text x="162" y="170" text-anchor="end" font-size="13.3" font-weight="700" fill="#116e66">66-1/4&quot;</text>
  <text x="89" y="185" text-anchor="middle" font-size="13.6" font-weight="800" fill="#123f37">33&quot; center</text>

  <text x="172" y="26" font-size="13.5" font-weight="800" fill="#123f37">Bracket: 111&quot; to 116&quot;</text>
  <text x="172" y="44" font-size="13.1" fill="#465c5a">Drill tile (hammer OFF)</text>
  <text x="172" y="70" font-size="13.5" font-weight="800" fill="#15803d">Measure plate bottom</text>
  <text x="172" y="88" font-size="13.1" fill="#8a2f14">At least 12&quot; above hood</text>
  <text x="172" y="115" font-size="14.2" font-weight="800" fill="#0b3d37">Hood bottom: 67&quot; plan</text>
  <text x="172" y="133" font-size="13.1" fill="#465c5a">(66&quot; min above floor)</text>
  <text x="172" y="153" font-size="13.2" font-weight="700" fill="#116e66">6&quot; collar at 77-3/4&quot;</text>
</svg>"""


def svg_p1_a2() -> str:
    return """<svg viewBox="0 0 360 170" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: top-down view inside stainless cover showing 90-degree electrical whip connected before 6-inch pipe">
  <rect x="12" y="14" width="144" height="15" fill="#d8e2dc" stroke="#35524d" stroke-width="1.4"/>
  <text x="84" y="25" text-anchor="middle" font-size="12.8" font-weight="700" fill="#172d2c">Finished wall tile</text>
  <rect x="92" y="29" width="28" height="7" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>
  <rect x="34" y="29" width="100" height="88" fill="none" stroke="#35524d" stroke-width="1.5" stroke-dasharray="5 3"/>
  <circle cx="84" cy="73" r="34" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8" stroke-dasharray="4 3"/>
  <text x="84" y="71" text-anchor="middle" font-size="13.5" font-weight="800" fill="#0c6862">6&quot; Pipe</text>
  <text x="84" y="87" text-anchor="middle" font-size="12.8" fill="#172d2c">(set later)</text>
  <path d="M 112 36 Q 127 53 118 73" fill="none" stroke="#15803d" stroke-width="3.2"/>
  <circle cx="118" cy="73" r="4.5" fill="#15803d"/>
  <text x="84" y="156" text-anchor="middle" font-size="12.8" fill="#465c5a">Top-down (8-5/8&quot; cover)</text>

  <text x="164" y="32" font-size="13.6" font-weight="800" fill="#8a2f14">Circuit 7 breaker OFF</text>
  <text x="164" y="56" font-size="13.4" font-weight="800" fill="#15803d">Land 90-degree whip</text>
  <text x="164" y="74" font-size="13.1" fill="#39504e">Exit whip down or north</text>
  <text x="164" y="92" font-size="13.1" fill="#39504e">into hood wiring box</text>
  <text x="164" y="117" font-size="13.2" font-weight="700" fill="#8a2f14">Only 7/8&quot; to 1-3/4&quot; gap</text>
  <text x="164" y="135" font-size="13.1" fill="#465c5a">once 6&quot; pipe is set</text>
</svg>"""


def svg_p1_a3() -> str:
    return """<svg viewBox="0 0 360 168" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: plumb bob down from ceiling hole to 33-inch collar, then plumb or laser up across 66-inch attic">
  <line x1="18" y1="24" x2="156" y2="24" stroke="#7a5a2a" stroke-width="3"/>
  <text x="20" y="17" font-size="13.0" font-weight="700" fill="#7a5a2a">Attic roof deck</text>
  <line x1="18" y1="94" x2="156" y2="94" stroke="#123f37" stroke-width="2.4"/>
  <rect x="75" y="89" width="24" height="10" fill="#fff3d6" stroke="#a84519" stroke-width="1.6"/>
  <line x1="87" y1="24" x2="87" y2="140" stroke="#0c6862" stroke-width="2.2" stroke-dasharray="5 3"/>
  <circle cx="87" cy="28" r="4.5" fill="#a84519"/>
  <polygon points="82,132 92,132 87,142" fill="#0c6862"/>
  <polygon points="56,156 118,156 99,144 75,144" fill="#dfe9e2" stroke="#123f37" stroke-width="1.6"/>
  <text x="20" y="64" font-size="13.3" font-weight="800" fill="#123f37">66&quot; Attic</text>

  <text x="168" y="34" font-size="13.8" font-weight="800" fill="#0c6862">1. Bob DOWN to 33&quot; collar</text>
  <text x="168" y="52" font-size="13.2" fill="#39504e">Confirms 6&quot; ceiling hole</text>
  <text x="168" y="80" font-size="13.8" font-weight="800" fill="#123f37">2. Transfer UP in attic</text>
  <text x="168" y="99" font-size="13.2" fill="#39504e">Hang bob from deck or</text>
  <text x="168" y="117" font-size="13.2" fill="#39504e">shoot vertical laser up</text>
  <text x="168" y="144" font-size="13.4" font-weight="800" fill="#8a2f14">Rafter on mark? STOP</text>
</svg>"""


def svg_p2_a1() -> str:
    return """<svg viewBox="0 0 360 168" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: clear pre-cut holds, drill 1/8 inch locator hole, and check 3 foot and 10 foot roof distances">
  <rect x="16" y="20" width="144" height="124" rx="5" fill="#eef4ee" stroke="#7b918c" stroke-width="1.5"/>
  <circle cx="88" cy="84" r="6" fill="#a84519"/>
  <circle cx="88" cy="84" r="34" fill="none" stroke="#116e66" stroke-width="1.6" stroke-dasharray="4 3"/>
  <text x="88" y="43" text-anchor="middle" font-size="13.2" font-weight="700" fill="#116e66">3 ft min</text>
  <text x="88" y="135" text-anchor="middle" font-size="13.0" fill="#172d2c">1/8&quot; locator hole</text>

  <text x="166" y="32" font-size="13.5" font-weight="800" fill="#8a2f14">Clear holds BEFORE drill:</text>
  <text x="166" y="50" font-size="13.2" fill="#39504e">Owner go + makeup-air</text>
  <text x="166" y="68" font-size="13.2" fill="#39504e">+ dry roof &amp; weather</text>
  <text x="166" y="96" font-size="13.5" font-weight="800" fill="#116e66">Roof clearance check:</text>
  <text x="166" y="114" font-size="13.2" fill="#172d2c">3 ft from lot &amp; windows</text>
  <text x="166" y="132" font-size="13.2" fill="#172d2c">10 ft from air intakes</text>
  <text x="166" y="150" font-size="12.9" fill="#465c5a">(or 3 ft above intake)</text>
</svg>"""


def svg_p2_a2() -> str:
    return """<svg viewBox="0 0 360 170" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Three flat-roof surface options matched by licensed roofer to 8 to 12 inch tall flashing cone">
  <rect x="14" y="12" width="332" height="44" rx="5" fill="#fffefa" stroke="#b6c9c5" stroke-width="1.3"/>
  <text x="24" y="31" font-size="13.6" font-weight="800" fill="#123f37">A. Granule roll sheets (sandpaper look)</text>
  <text x="24" y="48" font-size="13.0" fill="#465c5a">Roofer bonds cone with cold roll adhesive</text>

  <rect x="14" y="62" width="332" height="44" rx="5" fill="#fffefa" stroke="#b6c9c5" stroke-width="1.3"/>
  <text x="24" y="81" font-size="13.6" font-weight="800" fill="#123f37">B. Tar &amp; gravel (loose stones on asphalt)</text>
  <text x="24" y="98" font-size="13.0" fill="#465c5a">Roofer scrapes gravel; beds in mastic &amp; fabric</text>

  <rect x="14" y="112" width="332" height="46" rx="5" fill="#fffefa" stroke="#b6c9c5" stroke-width="1.3"/>
  <text x="24" y="131" font-size="13.6" font-weight="800" fill="#123f37">C. Smooth rubber or plastic single-ply</text>
  <text x="24" y="149" font-size="13.0" fill="#8a2f14">Roofer heat-welds cone or boot (never asphalt)</text>
</svg>"""


def svg_p2_a3() -> str:
    return """<svg viewBox="0 0 360 166" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: single 6-1/2 inch round roof opening centered between intact rafters">
  <rect x="16" y="46" width="152" height="8" fill="#35524d"/>
  <rect x="16" y="54" width="152" height="11" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"/>
  <rect x="28" y="65" width="20" height="54" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.4"/>
  <rect x="136" y="65" width="20" height="54" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.4"/>
  <rect x="70" y="43" width="44" height="24" fill="#dcfce7" stroke="#15803d" stroke-width="2" stroke-dasharray="4 2"/>
  <text x="92" y="140" text-anchor="middle" font-size="13.6" font-weight="800" fill="#15803d">6-1/2&quot; round hole</text>

  <text x="180" y="36" font-size="13.8" font-weight="800" fill="#123f37">Cut between rafters only</text>
  <text x="180" y="56" font-size="13.2" fill="#39504e">Gives 1/4&quot; play around</text>
  <text x="180" y="74" font-size="13.2" fill="#39504e">the 6&quot; rigid metal pipe</text>
  <text x="180" y="101" font-size="13.4" font-weight="700" fill="#116e66">Clean 18&quot; around hole</text>
  <text x="180" y="127" font-size="13.3" font-weight="700" fill="#8a2f14">Leave cap off for Part 3</text>
  <text x="180" y="145" font-size="13.0" fill="#465c5a">(Pipe lowers in first)</text>
</svg>"""


def svg_p3_a1() -> str:
    return """<svg viewBox="0 0 360 168" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: lower first 5-foot 26-gauge pipe section crimped end down from 66-inch attic into 77-3/4 inch hood collar">
  <line x1="18" y1="34" x2="152" y2="34" stroke="#123f37" stroke-width="2.4"/>
  <text x="18" y="25" font-size="12.9" fill="#465c5a">Ceiling</text>
  <rect x="74" y="12" width="24" height="112" fill="#cbe7e1" stroke="#0c6862" stroke-width="2"/>
  <polygon points="48,146 124,146 100,124 72,124" fill="#dfe9e2" stroke="#123f37" stroke-width="1.7"/>
  <line x1="86" y1="50" x2="86" y2="88" stroke="#0c6862" stroke-width="2.4"/>
  <polygon points="81,84 91,84 86,96" fill="#0c6862"/>

  <text x="164" y="32" font-size="13.8" font-weight="800" fill="#0c6862">1st 5-ft stick: crimp DOWN</text>
  <text x="164" y="51" font-size="13.2" fill="#39504e">Lower from 66&quot; attic; seat</text>
  <text x="164" y="69" font-size="13.2" fill="#39504e">1-1/2&quot; in collar (or sleeve)</text>
  <text x="164" y="96" font-size="13.5" font-weight="800" fill="#123f37">Three #8 x 1/2&quot; screws</text>
  <text x="164" y="115" font-size="13.2" fill="#8a2f14">Check damper flaps swing</text>
  <text x="164" y="140" font-size="13.4" font-weight="700" fill="#116e66">Seal: foil tape + mastic</text>
</svg>"""


def svg_p3_a2() -> str:
    return """<svg viewBox="0 0 360 174" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: middle 5-foot stick crimped end down inside bottom stick and two 12-inch 2x4 blocks flush beside 6-1/2 inch hole">
  <line x1="16" y1="136" x2="156" y2="136" stroke="#123f37" stroke-width="2.4"/>
  <rect x="36" y="124" width="32" height="12" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>
  <rect x="104" y="124" width="32" height="12" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>
  <rect x="74" y="18" width="24" height="136" fill="#cbe7e1" stroke="#0c6862" stroke-width="2"/>
  <line x1="70" y1="102" x2="102" y2="102" stroke="#a84519" stroke-width="2.6"/>
  <line x1="54" y1="86" x2="118" y2="86" stroke="#116e66" stroke-width="2.4"/>
  <text x="86" y="166" text-anchor="middle" font-size="13.0" fill="#465c5a">66&quot; attic floor / lath</text>

  <text x="164" y="30" font-size="13.6" font-weight="800" fill="#0c6862">2nd stick: crimp DOWN</text>
  <text x="164" y="48" font-size="13.1" fill="#39504e">1-1/2&quot; inside bottom stick</text>
  <text x="164" y="75" font-size="13.6" font-weight="800" fill="#92400e">Two 12&quot; flat 2x4 blocks</text>
  <text x="164" y="93" font-size="13.1" fill="#39504e">Flush beside 6-1/2&quot; hole</text>
  <text x="164" y="111" font-size="13.1" fill="#39504e">(~1/4&quot; off pipe; 0&quot; to 12&quot; E)</text>
  <text x="164" y="135" font-size="13.3" font-weight="800" fill="#8a2f14">Toe-screw sideways only</text>
  <text x="164" y="153" font-size="13.0" fill="#8a2f14">(never downward into lath)</text>
</svg>"""


def svg_p3_a3() -> str:
    return """<svg viewBox="0 0 360 174" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: cut plain upper end of third 5-foot pipe section and lower crimped end down">
  <rect x="18" y="62" width="136" height="8" fill="#35524d"/>
  <rect x="28" y="70" width="18" height="62" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.3"/>
  <rect x="126" y="70" width="18" height="62" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.3"/>
  <rect x="74" y="20" width="24" height="126" fill="#cbe7e1" stroke="#0c6862" stroke-width="2"/>
  <line x1="70" y1="116" x2="102" y2="116" stroke="#a84519" stroke-width="2.6"/>
  <line x1="46" y1="96" x2="126" y2="96" stroke="#116e66" stroke-width="2.4"/>
  <text x="86" y="162" text-anchor="middle" font-size="13.0" font-weight="700" fill="#116e66">Strap to rafter sides</text>

  <text x="162" y="30" font-size="13.6" font-weight="800" fill="#123f37">Cut PLAIN top end to:</text>
  <text x="162" y="49" font-size="13.0" fill="#39504e">Middle pipe top to deck</text>
  <text x="162" y="67" font-size="13.0" fill="#39504e">+ 1-1/2&quot; + (cone+4 / curb+3)</text>
  <text x="162" y="92" font-size="13.6" font-weight="800" fill="#0c6862">Opt A ~23-3/4&quot;–27-3/4&quot;</text>
  <text x="162" y="110" font-size="13.1" font-weight="700" fill="#92400e">Opt B ~24&quot;–26&quot; (curb)</text>
  <text x="162" y="136" font-size="13.3" font-weight="700" fill="#8a2f14">Never screw into roof deck</text>
</svg>"""


def svg_p4_a1() -> str:
    return """<svg viewBox="0 0 360 164" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: slide 8 to 12 inch tall flashing cone down over 6 inch pipe and bond flange watertight">
  <rect x="18" y="112" width="144" height="9" fill="#35524d"/>
  <rect x="76" y="24" width="24" height="104" fill="#cbe7e1" stroke="#0c6862" stroke-width="2"/>
  <polygon points="40,112 136,112 106,56 70,56" fill="#f6dccb" stroke="#a84519" stroke-width="1.8"/>
  <rect x="30" y="108" width="116" height="4" fill="#a84519"/>
  <text x="88" y="148" text-anchor="middle" font-size="13.2" fill="#465c5a">Full perimeter bond</text>

  <text x="172" y="34" font-size="13.8" font-weight="800" fill="#a84519">8&quot; to 12&quot; tall roof cone</text>
  <text x="172" y="53" font-size="13.2" fill="#39504e">Slide down over 6&quot; pipe;</text>
  <text x="172" y="71" font-size="13.2" fill="#39504e">roofer laps &amp; seals flange</text>
  <text x="172" y="89" font-size="13.2" fill="#39504e">into matching roof plies</text>
  <text x="172" y="116" font-size="13.4" font-weight="700" fill="#116e66">At least 8&quot; tall cone</text>
  <text x="172" y="136" font-size="13.2" fill="#8a2f14">Cover all fastener heads</text>
</svg>"""


def svg_p4_a2() -> str:
    return """<svg viewBox="0 0 360 172" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: pipe 4 inches above cone, storm collar 1/4 inch above cone, and 12 to 18 inch clear cap height above roof">
  <rect x="14" y="134" width="138" height="8" fill="#35524d"/>
  <rect x="64" y="42" width="22" height="106" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <polygon points="34,134 116,134 92,80 58,80" fill="#f6dccb" stroke="#a84519" stroke-width="1.7"/>
  <rect x="60" y="70" width="30" height="7" fill="#cbd5e1" stroke="#123f37" stroke-width="1.4"/>
  <path d="M 62 70 L 62 24 L 118 24 L 124 52 L 86 52" fill="#dfe9e2" stroke="#123f37" stroke-width="1.8"/>
  <line x1="96" y1="31" x2="108" y2="46" stroke="#8a2f14" stroke-width="2.2"/>
  <!-- Clear height dimension arrow strictly ABOVE roof deck (y=52 to y=134) -->
  <line x1="136" y1="52" x2="136" y2="134" stroke="#123f37" stroke-width="1.6"/>
  <line x1="131" y1="52" x2="141" y2="52" stroke="#123f37" stroke-width="1.6"/>
  <line x1="131" y1="134" x2="141" y2="134" stroke="#123f37" stroke-width="1.6"/>
  <text x="80" y="160" text-anchor="middle" font-size="12.8" fill="#465c5a">Roof deck</text>

  <text x="156" y="32" font-size="13.6" font-weight="800" fill="#123f37">Pipe top: cone + 4&quot;</text>
  <text x="156" y="50" font-size="13.1" fill="#465c5a">(12&quot; to 16&quot; above deck)</text>
  <text x="156" y="78" font-size="13.6" font-weight="800" fill="#a84519">6&quot; storm collar + sealant</text>
  <text x="156" y="96" font-size="13.1" fill="#39504e">Clamp 1/4&quot; above cone top</text>
  <text x="156" y="124" font-size="13.6" font-weight="800" fill="#0c6862">Cap: 12&quot; to 18&quot; clear</text>
  <text x="156" y="142" font-size="13.1" fill="#39504e">above roof + pest mesh</text>
</svg>"""


def svg_p4_a3() -> str:
    return """<svg viewBox="0 0 360 160" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: garden-hose water test on roof while helper checks attic stays bone-dry, plus 3-speed fan test">
  <rect x="16" y="76" width="144" height="8" fill="#35524d"/>
  <polygon points="46,76 126,76 102,36 70,36" fill="#f6dccb" stroke="#a84519" stroke-width="1.6"/>
  <path d="M 24 30 Q 44 30 52 58" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="4 2"/>
  <text x="86" y="110" text-anchor="middle" font-size="13.8" font-weight="800" fill="#15803d">Attic stays bone-dry</text>
  <text x="86" y="130" text-anchor="middle" font-size="12.9" fill="#465c5a">Check rafters below</text>

  <text x="170" y="34" font-size="13.8" font-weight="800" fill="#0284c7">1. Dry-weather hose test</text>
  <text x="170" y="53" font-size="13.2" fill="#39504e">Flow water around cone;</text>
  <text x="170" y="71" font-size="13.2" fill="#39504e">verify rafters stay dry</text>
  <text x="170" y="102" font-size="13.8" font-weight="800" fill="#116e66">2. Test all 3 fan speeds</text>
  <text x="170" y="121" font-size="13.2" fill="#39504e">Strong outdoor airflow &amp;</text>
  <text x="170" y="139" font-size="13.2" fill="#39504e">quiet damper drop on OFF</text>
</svg>"""


def svg_p4b_a1() -> str:
    return """<svg viewBox="0 0 360 164" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: frame 11 by 11 inch inside 2x10 or 2x12 wood roof curb with 45-degree cant strips over 6-1/2 inch hole">
  <rect x="16" y="114" width="144" height="8" fill="#35524d"/>
  <rect x="28" y="122" width="18" height="30" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.3"/>
  <rect x="130" y="122" width="18" height="30" fill="#efe6d8" stroke="#7a5a2a" stroke-width="1.3"/>
  <rect x="76" y="24" width="24" height="114" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <rect x="46" y="66" width="14" height="48" fill="#fde68a" stroke="#92400e" stroke-width="1.7"/>
  <rect x="116" y="66" width="14" height="48" fill="#fde68a" stroke="#92400e" stroke-width="1.7"/>
  <polygon points="30,114 46,114 46,98" fill="#d97706"/>
  <polygon points="146,114 130,114 130,98" fill="#d97706"/>

  <text x="168" y="32" font-size="13.6" font-weight="800" fill="#92400e">11&quot;x11&quot; inside wood curb</text>
  <text x="168" y="51" font-size="13.1" fill="#39504e">2x10 or 2x12 (14&quot;x14&quot; out)</text>
  <text x="168" y="69" font-size="13.1" fill="#39504e">At least 8&quot; above roof</text>
  <text x="168" y="96" font-size="13.4" font-weight="700" fill="#123f37">Anchor to intact rafters</text>
  <text x="168" y="115" font-size="13.1" fill="#a84519">Add 45-degree cant strips</text>
  <text x="168" y="134" font-size="13.0" fill="#465c5a">all around outer base</text>
</svg>"""


def svg_p4b_a2() -> str:
    return """<svg viewBox="0 0 360 168" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: roofer wraps base flashing membrane up cant strips and over curb top while 6-inch pipe extends 3 inches above curb">
  <rect x="16" y="126" width="144" height="8" fill="#35524d"/>
  <rect x="76" y="34" width="24" height="106" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <rect x="46" y="76" width="14" height="50" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>
  <rect x="116" y="76" width="14" height="50" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>
  <polygon points="30,126 46,126 46,110" fill="#d97706"/>
  <polygon points="146,126 130,126 130,110" fill="#d97706"/>
  <polyline points="18,125 30,125 46,109 46,74 60,74" fill="none" stroke="#a84519" stroke-width="3.2"/>
  <polyline points="158,125 146,125 130,109 130,74 116,74" fill="none" stroke="#a84519" stroke-width="3.2"/>
  <text x="88" y="154" text-anchor="middle" font-size="12.8" fill="#465c5a">Membrane wraps curb top</text>

  <text x="168" y="34" font-size="13.6" font-weight="800" fill="#a84519">Wrap membrane OVER top</text>
  <text x="168" y="53" font-size="13.1" fill="#39504e">Roofer carries base plies</text>
  <text x="168" y="71" font-size="13.1" fill="#39504e">up cant strips &amp; over curb</text>
  <text x="168" y="99" font-size="13.5" font-weight="800" fill="#0c6862">Pipe top: curb + 3&quot;</text>
  <text x="168" y="118" font-size="13.1" fill="#39504e">(12-1/4&quot; to 14-1/4&quot; above</text>
  <text x="168" y="136" font-size="13.1" fill="#39504e">deck; 2-1/4&quot; clear inside)</text>
</svg>"""


def svg_p4b_a3() -> str:
    return """<svg viewBox="0 0 360 172" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: 14-1/2 inch counterflashing cap adapter screwed through vertical side skirt only, raised gooseneck cap, and hose test">
  <rect x="14" y="134" width="138" height="8" fill="#35524d"/>
  <rect x="64" y="42" width="22" height="104" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <rect x="40" y="88" width="12" height="46" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>
  <rect x="98" y="88" width="12" height="46" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>
  <polyline points="34,104 34,82 116,82 116,104" fill="none" stroke="#123f37" stroke-width="2.4"/>
  <rect x="60" y="73" width="30" height="7" fill="#cbd5e1" stroke="#123f37" stroke-width="1.4"/>
  <path d="M 62 73 L 62 24 L 118 24 L 124 52 L 86 52" fill="#dfe9e2" stroke="#123f37" stroke-width="1.8"/>
  <line x1="134" y1="52" x2="134" y2="134" stroke="#123f37" stroke-width="1.6"/>
  <line x1="129" y1="52" x2="139" y2="52" stroke="#123f37" stroke-width="1.6"/>
  <line x1="129" y1="134" x2="139" y2="134" stroke="#123f37" stroke-width="1.6"/>
  <text x="76" y="160" text-anchor="middle" font-size="12.8" fill="#465c5a">Hose test + 3 fan speeds</text>

  <text x="152" y="32" font-size="13.5" font-weight="800" fill="#123f37">14-1/2&quot; counterflashing cap</text>
  <text x="152" y="50" font-size="13.1" fill="#8a2f14">Screw side skirt ONLY</text>
  <text x="152" y="68" font-size="13.0" fill="#465c5a">(never screw through top)</text>
  <text x="152" y="96" font-size="13.5" font-weight="800" fill="#0c6862">Gooseneck: 12&quot;–18&quot; clear</text>
  <text x="152" y="114" font-size="13.1" fill="#39504e">Seal 6&quot; collar + pest mesh</text>
  <text x="152" y="140" font-size="13.4" font-weight="800" fill="#0284c7">Dry-weather hose test</text>
</svg>"""


def svg_p5_a1() -> str:
    return """<svg viewBox="0 0 360 166" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram not to scale: gun red fireblock caulk flush at 121-1/2 inch ceiling, measure cover gap, then lower upper cover">
  <line x1="18" y1="30" x2="150" y2="30" stroke="#123f37" stroke-width="2.6"/>
  <rect x="71" y="14" width="26" height="134" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <circle cx="69" cy="30" r="4" fill="#dc2626"/>
  <circle cx="99" cy="30" r="4" fill="#dc2626"/>
  <rect x="62" y="70" width="44" height="74" fill="#e2e8f0" stroke="#35524d" stroke-width="1.6"/>
  <line x1="46" y1="30" x2="46" y2="70" stroke="#123f37" stroke-width="1.8"/>
  <text x="40" y="54" text-anchor="end" font-size="13.3" font-weight="800" fill="#123f37">Gap</text>

  <text x="156" y="32" font-size="13.5" font-weight="800" fill="#dc2626">1. Red fireblock caulk</text>
  <text x="156" y="50" font-size="13.1" fill="#39504e">Check plaster depth, then</text>
  <text x="156" y="68" font-size="13.1" fill="#39504e">gun flush at 121-1/2&quot; ceiling</text>
  <text x="156" y="92" font-size="13.3" font-weight="800" fill="#123f37">2. Measure ceiling gap</text>
  <text x="156" y="109" font-size="13.0" fill="#39504e">(4-1/2&quot; to 10-1/2&quot;)</text>
  <text x="156" y="131" font-size="13.2" font-weight="800" fill="#8a2f14">3. Lower cover for drill</text>
  <text x="156" y="149" font-size="13.0" fill="#465c5a">Box height: gap + 1&quot; lap</text>
</svg>"""


def svg_p5_a2_true_scale() -> str:
    """True 1:6 equal-scale top-down ceiling box (`viewBox="0 0 318 198"`)."""
    k = 15.9
    cx = 92.0
    ty = 26.0
    x_out_l = cx - 5.1875 * k
    x_in_l = x_out_l + 0.75 * k
    x_in_r = cx + 4.4375 * k
    side_d = 7.625 * k
    th = 0.75 * k
    cl_w = 1.5 * k
    cl_d = 1.75 * k
    r_pipe = 3.0 * k
    cy_pipe = ty + 3.75 * k
    px_l = cx - r_pipe
    px_r = cx + r_pipe
    return f"""<svg viewBox="0 0 318 198" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Equal horizontal and vertical scale 1:6 print top-down 3-sided 1x14 ceiling box and four 2x2 corner cleats">
  <rect x="6" y="12" width="172" height="14" fill="#d8e2dc" stroke="#35524d" stroke-width="1.2"/>
  <text x="12" y="23" font-size="11.6" font-weight="700" fill="#35524d">S</text>
  <text x="92" y="23" text-anchor="middle" font-size="11.6" font-weight="700" fill="#172d2c">West wall tile</text>
  <text x="172" y="23" text-anchor="end" font-size="11.6" font-weight="700" fill="#35524d">N</text>

  <rect x="{x_out_l:.1f}" y="{ty:.1f}" width="{th:.1f}" height="{side_d:.1f}" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="{x_in_r:.1f}" y="{ty:.1f}" width="{th:.1f}" height="{side_d:.1f}" fill="#fcecd2" stroke="#9e6416" stroke-width="1.5"/>
  <rect x="{x_out_l:.1f}" y="{ty + side_d:.1f}" width="{10.375 * k:.1f}" height="{th:.1f}" fill="#f5d19b" stroke="#7a4206" stroke-width="1.7"/>
  <line x1="{x_out_l:.1f}" y1="{ty + side_d + th:.1f}" x2="{x_in_l:.1f}" y2="{ty + side_d:.1f}" stroke="#7a4206" stroke-width="1.5" stroke-dasharray="3 2"/>
  <line x1="{x_out_l + 10.375 * k:.1f}" y1="{ty + side_d + th:.1f}" x2="{x_in_r:.1f}" y2="{ty + side_d:.1f}" stroke="#7a4206" stroke-width="1.5" stroke-dasharray="3 2"/>

  <rect x="{x_in_l:.1f}" y="{ty:.1f}" width="{cl_w:.1f}" height="{cl_d:.1f}" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>
  <rect x="{x_in_r - cl_w:.1f}" y="{ty:.1f}" width="{cl_w:.1f}" height="{cl_d:.1f}" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>
  <rect x="{x_in_l:.1f}" y="{ty + side_d - cl_d:.1f}" width="{cl_w:.1f}" height="{cl_d:.1f}" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>
  <rect x="{x_in_r - cl_w:.1f}" y="{ty + side_d - cl_d:.1f}" width="{cl_w:.1f}" height="{cl_d:.1f}" fill="#dcfce7" stroke="#15803d" stroke-width="1.4"/>

  <line x1="{px_l:.1f}" y1="{cy_pipe:.1f}" x2="{px_l:.1f}" y2="173" stroke="#7b918c" stroke-width="0.9" stroke-dasharray="3 2"/>
  <line x1="{px_r:.1f}" y1="{cy_pipe:.1f}" x2="{px_r:.1f}" y2="173" stroke="#7b918c" stroke-width="0.9" stroke-dasharray="3 2"/>
  <circle cx="{cx:.1f}" cy="{cy_pipe:.1f}" r="{r_pipe:.1f}" fill="#cbe7e1" stroke="#0c6862" stroke-width="1.8"/>
  <text x="{cx:.1f}" y="{cy_pipe - 3:.1f}" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0b4c45">6&quot; Pipe</text>
  <text x="{cx:.1f}" y="{cy_pipe + 13:.1f}" text-anchor="middle" font-size="11.6" fill="#172d2c">33&quot; center</text>

  <line x1="{px_l:.1f}" y1="173" x2="{px_r:.1f}" y2="173" stroke="#123f37" stroke-width="2.2"/>
  <line x1="{px_l:.1f}" y1="168" x2="{px_l:.1f}" y2="178" stroke="#123f37" stroke-width="1.6"/>
  <line x1="{px_r:.1f}" y1="168" x2="{px_r:.1f}" y2="178" stroke="#123f37" stroke-width="1.6"/>
  <text x="{cx:.1f}" y="191" text-anchor="middle" font-size="11.6" font-weight="700" fill="#123f37">6&quot; scale (1:6 print)</text>

  <text x="184" y="34" font-size="12.0" font-weight="800" fill="#7a4206">Opt A: Butt-lap pine</text>
  <text x="184" y="50" font-size="11.7" fill="#39504e">10-3/8&quot; + two 7-5/8&quot;</text>
  <text x="184" y="70" font-size="12.0" font-weight="800" fill="#9e6416">Opt B: 45° poplar</text>
  <text x="184" y="86" font-size="11.7" fill="#39504e">10-3/8&quot; + two 8-3/8&quot;</text>
  <text x="184" y="106" font-size="12.0" font-weight="800" fill="#15803d">Four 2x2 cleats</text>
  <text x="184" y="122" font-size="11.7" fill="#39504e">1-3/4&quot; out from tile</text>
  <text x="184" y="140" font-size="11.6" font-weight="700" fill="#123f37">Inside: 8-7/8&quot; x 7-5/8&quot;</text>
</svg>"""


def svg_p5_a3() -> str:
    return """<svg viewBox="0 0 360 158" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Finish sequence for 3-sided 1x14 pine ceiling box">
  <rect x="14" y="12" width="332" height="134" rx="6" fill="#fffefa" stroke="#b6c9c5" stroke-width="1.3"/>
  <text x="24" y="34" font-size="13.6" font-weight="800" fill="#123f37">Finish order (do not swap):</text>
  <text x="24" y="55" font-size="13.1" fill="#39504e">1. Coat all 6 faces with stain-block primer</text>
  <text x="24" y="75" font-size="13.1" fill="#39504e">2. Pin corners (18-gauge) &amp; cleats (16-gauge)</text>
  <text x="24" y="95" font-size="13.2" font-weight="700" fill="#0c6862">3. Fill holes &amp; sand smooth BEFORE caulk</text>
  <text x="24" y="115" font-size="13.1" fill="#39504e">4. Acrylic caulk ceiling seam, then final paint</text>
  <text x="24" y="135" font-size="13.2" font-weight="800" fill="#8a2f14">5. Run 100% silicone at wall tile LAST</text>
</svg>"""


def _kicker(d: dict, page_no: int, total: int = 10) -> str:
    return (
        f'<div class="g-kicker">'
        f'<span>1231 11th Avenue &middot; Unit 4 &middot; Guided Field Plan</span>'
        f'<span>Rev {esc(d["revision"])} &middot; {esc(d["issue_date_human"])} &middot; Sheet {page_no} of {total}</span>'
        f'</div>'
    )


def _foot(left: str, page_no: int, total: int = 10) -> str:
    return (
        f'<div class="g-foot">'
        f'<span>{esc(left)}</span>'
        f'<span>Hood Vent &amp; Flat-Roof Exit &middot; Guided Plan &middot; {page_no} / {total}</span>'
        f'</div>'
    )


def _fig_nt(svg_markup: str) -> str:
    return f'<figure class="g-fig">{svg_markup}<figcaption class="g-fig-cap"><span>Diagram — not to scale</span><span></span></figcaption></figure>'


def build_crew_guided_html(d: dict) -> str:
    h = d["appliances"]["hood"]
    r = d["appliances"]["range"]

    fd_cards = []
    for idx, fd in enumerate(d["field_decisions"]):
        span_cls = " span-2" if idx == len(d["field_decisions"]) - 1 and len(d["field_decisions"]) % 2 == 1 else ""
        fd_cards.append(
            f'<div class="g-fd-card{span_cls}">'
            f'<div class="g-fd-title">{esc(fd["decision"])} &mdash; <span style="font-weight:650;color:#39504e;">{esc(fd.get("who_decides", ""))}</span></div>'
            f'<div><strong>Limits &amp; why:</strong> {esc(fd["options_and_window"])}</div>'
            f'<div><strong>How to decide &amp; what changes:</strong> {esc(fd["how_to_choose"])}</div>'
            f'</div>'
        )
    fd_grid_html = "\n".join(fd_cards)

    shop_cards = []
    for m in d["materials_to_buy"]:
        note_txt = m.get("guided_note") or m["note"]
        buy_txt = m.get("guided_buy_qty") or m["buy_qty"]
        shop_cards.append(
            f'<div class="g-shop-card">'
            f'<div class="g-shop-name">&#9744; {esc(m["plain_item"])}</div>'
            f'<div><span class="g-qty-pill">Buy: {esc(buy_txt)}</span></div>'
            f'<div style="color:#39504e;margin-bottom:2px;">{esc(m["plain_spec"])}</div>'
            f'<div><strong>Field tip:</strong> {esc(note_txt)}</div>'
            f'</div>'
        )
    shop_grid_html = "\n".join(shop_cards)

    tool_cards = []
    for tl in d["equipment_and_tools"]:
        tool_cards.append(
            f'<div class="g-shop-card">'
            f'<div class="g-shop-name">&#9744; {esc(tl["tool"])}</div>'
            f'<div style="color:#39504e;margin-top:2px;">{esc(tl["purpose"])}</div>'
            f'</div>'
        )
    tool_grid_html = "\n".join(tool_cards)

    onsite_cards = []
    for x in d["already_on_site"]:
        onsite_cards.append(
            f'<div class="g-shop-card">'
            f'<div class="g-shop-name">{esc(x["item"])}</div>'
            f'<div style="color:#39504e;"><strong>Now:</strong> {esc(x["state"])}</div>'
            f'<div><strong>Check:</strong> {esc(x["check"])}</div>'
            f'</div>'
        )

    open_cards = []
    for o in d["open_items"]:
        open_cards.append(f'<div class="g-ask" style="margin-bottom:4px;"><strong>{esc(o["title"])}:</strong> {esc(o["detail"])}</div>')
    open_html = "\n".join(open_cards)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Kitchen Hood Vent &amp; Flat-Roof Penetration — Guided Plan ({esc(d['revision'])})</title>
  <style>{GUIDED_CSS}</style>
</head>
<body>
  <div class="screen-bar no-print">
    <div><strong>Unit 4 Kitchen — Hood Vent &amp; Flat-Roof Exit Guided Plan ({esc(d['revision'])})</strong> &middot; Field walkthrough, decisions &amp; checklists</div>
    <div>
      <a href="./index.html">Open Mobile Interactive Plan</a>
      <a href="./builder-en.html">Open Technical Builder Plan</a>
      <a href="../kitchen-west-ks4/">West Range Wall Plan</a>
    </div>
  </div>

  <!-- SHEET 1: PART 0 OVERVIEW, PARTS KEY & 5 FIELD DECISIONS -->
  <section class="sheet" id="g-part-0">
    <div>
      {_kicker(d, 1)}
      <div class="g-opener wide-right">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 0 &middot; Start Here</p>
          <h1 class="g-h1">How the Vent &amp; Flat-Roof Exit Work</h1>
          <p class="g-cue">Facing west in the kitchen: south step corner is 0&quot; on your left; north corner is 66-1/4&quot; on your right.</p>
          <p style="margin:3px 0;font-size:8.85pt;">Exhaust rises <strong>straight up with no bends</strong> in three 5-ft sections of 6&quot; steel pipe (all <strong>crimped ends pointing down</strong>) through the 121-1/2&quot; ceiling and <strong>66&quot; attic</strong>. Both flat-roof exit options are instructed in full: <strong>Option A (Part 4A)</strong> uses an 8&quot; to 12&quot; <strong>tall flashing cone</strong> + <strong>storm collar</strong>, OR <strong>Option B (Part 4B)</strong> uses a site-built <strong>2x10/2x12 wood roof curb</strong> + <strong>14-1/2&quot; curb cap skirt</strong> (both topped by a raised 6&quot; <strong>gooseneck cap</strong>). At the ceiling, <strong>Part 5</strong> gives both <strong>Option A (square butt-lap 1x14 pine)</strong> and <strong>Option B (45-degree mitered 3/4&quot; poplar)</strong> on the same four <strong>2x2 corner cleats</strong>.</p>
          <p style="margin:3px 0;font-size:8.7pt;color:#39504e;"><strong>Heights:</strong> Measured above finished floor. Off bare wood subfloor? Add <strong>3/4&quot; provisional</strong> (verify floor buildup on site).</p>
          <div class="g-hold-box">
            <strong>Stop before cutting the roof:</strong> Confirm dry weather, attic plumb check, and the heating contractor's <strong>makeup-air check</strong> (<strong>Path A:</strong> natural infiltration passes furnace draft check, OR <strong>Path B:</strong> interlocked fresh-air damper scope confirmed so the 685 cubic-feet-per-minute hood cannot pull gas-furnace exhaust backward). Rafter on mark? Stop and ask owner.
          </div>
          <div class="g-grab-line" style="margin-top:4px;">
            <strong>Where to start:</strong> Stage Tools (<strong>Part 7</strong>) &amp; Supplies (<strong>Part 6</strong> — roofer picks Roof Option A or B in Part 2 before buying flashing), then follow <strong>Parts 1 to 3</strong>, <strong>Part 4A or 4B</strong>, and <strong>Part 5</strong>.
          </div>
        </div>
        <figure class="g-fig">
          {svg_part0_overview()}
          <figcaption class="g-fig-cap"><span>Parts 1 to 5 overview (not to scale)</span><span>No elbows</span></figcaption>
        </figure>
      </div>

      <div style="border-top:1pt solid #c6d6d2;padding-top:4px;margin-top:3px;">
        <div style="font-size:10.0pt;font-weight:800;color:#132a28;">5 Field Decisions Made on Site (Who Decides, Limits &amp; What Changes)</div>
        <div class="g-fd-grid">
          {fd_grid_html}
        </div>
      </div>
    </div>
    {_foot("Part 0 — measure the electrical cover plate and have the roofer check the roof surface before buying flashing.", 1)}
  </section>

  <!-- SHEET 2: PART 1 HANG HOOD, WIRE WHIP FIRST & PLUMB -->
  <section class="sheet" id="g-part-1">
    <div>
      {_kicker(d, 2)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 1 of 5 &middot; Kitchen Range Wall</p>
          <h1 class="g-h1">Hang the Hood, Wire Power &amp; Plumb</h1>
          <p class="g-cue">Once West-wall backing and tile are finished: facing west in the kitchen, south step corner is 0&quot; on your left; hood center is 33&quot;.</p>
          <div class="g-grab-line"><strong>Grab for Part 1:</strong> 25-ft tape &middot; plumb bob (+ vertical laser) &middot; 8-ft ladder &amp; headlamp &middot; drill with carbide/diamond tile bit (hammer OFF) &middot; #10 &times; 2-1/2&quot; bracket screws &middot; low-profile 90-degree electrical whip.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(1)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Mount the upper bracket &amp; hang the hood</h2></div>
          <p>Drill finished tile at <strong>33&quot; center</strong> (hammer mode OFF) and screw the upper chimney bracket at <strong>111&quot; to 116&quot; above finished floor</strong> (set near 114&quot; to 116&quot; so the upper cover reaches within 5&quot; to 8&quot; of the ceiling, using #10 &times; 2-1/2&quot; screws into wood backing). Hang the Zephyr hood level below it.</p>
          <div class="g-decision"><strong>Field decision — Hood height (crew sets within range):</strong> Measure the roughed-in electrical box cover-plate bottom (~82-1/4&quot; to 85-1/4&quot;; planned 35-1/4&quot; from south). Set hood bottom at <strong>67&quot; planned</strong> — at least <strong>66&quot;</strong> (Viking manual: 30&quot; min over 36&quot; cooktop) and <strong>at least 12&quot; below the cover-plate bottom</strong> (10-3/4&quot; hood canopy + 1-1/4&quot; bend room for the 90-degree whip; 70-1/4&quot; max if plate is 82-1/4&quot;).</div>
        </div>
        {_fig_nt(svg_p1_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Connect the 90-degree whip BEFORE the 6&quot; pipe</h2></div>
          <p>Lock Dining Subpanel <strong>circuit 7 OFF</strong>. Have the electrician land a low-profile 90-degree flex whip (1-1/2&quot; max projection, exiting down or north) from the roughed-in wall box into the hood's top wiring compartment now.</p>
          <p>Once the 6&quot; pipe is installed, only <strong>7/8&quot; to 1-3/4&quot;</strong> remains opposite the cover plate — too tight to wire afterward.</p>
        </div>
        {_fig_nt(svg_p1_a2())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Plumb down to collar, then up to attic roof deck</h2></div>
          <p>Hang a plumb bob <strong>down</strong> from the existing 6&quot; ceiling hole (121-1/2&quot;) to confirm it hits the 33&quot; hood collar (77-3/4&quot;). Then climb into the <strong>66&quot; attic</strong> and hang the bob from the roof deck (or shoot a vertical laser up) to mark the roof cut spot.</p>
          <div class="g-ask"><strong>Ask the owner if a rafter hits your mark:</strong> Never cut a roof rafter and never cut a second ceiling hole.</div>
        </div>
        {_fig_nt(svg_p1_a3())}
      </div>
    </div>
    {_foot("Part 1 — confirm upper bracket solid, Circuit 7 whip landed, and attic roof mark clear between rafters.", 2)}
  </section>

  <!-- SHEET 3: PART 2 ROOF CLEARANCES, SURFACE CHOICE & 6-1/2" CUT -->
  <section class="sheet" id="g-part-2">
    <div>
      {_kicker(d, 3)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 2 of 5 &middot; 66&quot; Attic &amp; Flat Roof</p>
          <h1 class="g-h1">Check Roof Surface &amp; Cut 6-1/2&quot; Opening</h1>
          <p class="g-cue">In the 66&quot; attic and on the flat roof directly over the kitchen west wall, in clear dry weather only.</p>
          <div class="g-grab-line"><strong>Grab for Part 2:</strong> 25-ft tape &middot; drill with long 1/8&quot; locator bit &middot; 6-1/2&quot; hole saw or reciprocating saw &middot; headlamp, glasses, N95 &amp; gloves &middot; roof cleaner &amp; temporary rain plug.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(2)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Clear pre-cut holds FIRST, then drill 1/8&quot; locator</h2></div>
          <div class="g-ask"><strong>Clear holds before drilling:</strong> Confirm dry weather and the heating contractor's makeup-air check (<strong>Path A:</strong> natural infiltration passes furnace draft check, OR <strong>Path B:</strong> interlocked fresh-air damper scope confirmed so the 685 cubic-feet-per-minute hood cannot back-draft the gas furnace).</div>
          <p>Drill a <strong>1/8&quot; locator hole</strong> straight up at the attic plumb mark (seal immediately if work pauses). Measure on the roof: stay at least <strong>3 ft</strong> from lot lines and operable windows/skylights, and <strong>10 ft</strong> from air intakes (or 3 ft above).</p>
        </div>
        {_fig_nt(svg_p2_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Licensed roofer picks Roof Option A or B &amp; matches surface</h2></div>
          <div class="g-decision"><strong>Field decision — Roof Option A vs. Option B &amp; surface (roofer selects):</strong> Check whether the roof is <strong>A (granule roll)</strong>, <strong>B (tar &amp; gravel)</strong>, or <strong>C (smooth single-ply)</strong> at right, and pick <strong>Option A (8&quot;–12&quot; Tall Cone, Part 4A)</strong> for positive-draining roof OR <strong>Option B (2x10/2x12 Wood Curb, Part 4B)</strong> for ponding zones / thick gravel. Never put asphalt cement on single-ply.</div>
          <p>Licensed roofer performs all flashing bonding (prefer cold-applied roll adhesive, self-adhered plies, or heat-weld; fire watch if torched).</p>
        </div>
        <figure class="g-fig">{svg_p2_a2()}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Cut one 6-1/2&quot; round hole between rafters</h2></div>
          <p>Cut a clean <strong>6-1/2&quot; round opening</strong> centered on the locator bit between intact rafters. If the 6&quot; kitchen ceiling hole below is tight, ease it in place to 6-1/2&quot;.</p>
          <p class="g-check-line">&#10003; Brush 18&quot; of roof clean around the hole; keep old south-chase former kitchen duct untouched.</p>
        </div>
        {_fig_nt(svg_p2_a3())}
      </div>
    </div>
    {_foot("Part 2 — keep temporary weather plug beside the hole; do not install the roof cap until the pipe rises in Part 3.", 3)}
  </section>

  <!-- SHEET 4: PART 3 STRAIGHT 6" PIPE SECTIONS (ALL CRIMPED ENDS DOWN) & 12" ATTIC BLOCKS -->
  <section class="sheet" id="g-part-3">
    <div>
      {_kicker(d, 4)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 3 of 5 &middot; Kitchen Ladder + 66&quot; Attic + Flat Roof</p>
          <h1 class="g-h1">Assemble Straight 6&quot; Pipe &amp; 12&quot; Attic Blocks</h1>
          <p class="g-cue">Two-person pass: kitchen ladder + 66&quot; attic walk-boards for sticks 1 &amp; 2, then flat roof + 66&quot; attic for top stick.</p>
          <div class="g-grab-line"><strong>Grab for Part 3:</strong> Three 5-ft sticks of 6&quot; 26-gauge smooth pipe + 2 sleeves &middot; tin snips, crimper &amp; gloves &middot; #8 &times; 1/2&quot; duct screws &middot; foil tape &amp; mastic &middot; 1-1/2&quot; strap + 1-1/2&quot; screws &middot; 2x4 &times; 8-ft stud + #10 &times; 3-1/2&quot; screws.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(3)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Lower 1st 5-ft stick (crimped end DOWN) into collar</h2></div>
          <p>Orient <strong>every pipe stick crimped end pointing DOWN</strong> so grease and condensate stay inside. Lower the first 5-ft stick straight down from the 66&quot; attic through the ceiling hole (use the open 6-1/2&quot; roof hole overhead if needed) while your helper seats its crimped lower end <strong>1-1/2&quot; inside the 77-3/4&quot; hood collar</strong> above the damper stops (or onto the collar with a 6&quot; sleeve).</p>
          <p>Drive three <strong>#8 &times; 1/2&quot; screws</strong>, flip both hood damper flaps by hand to confirm full swing, then seal with <strong>metal foil tape</strong> and <strong>duct mastic</strong>.</p>
        </div>
        {_fig_nt(svg_p3_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Middle stick (crimp DOWN) &amp; two 12&quot; 2x4 blocks</h2></div>
          <p>Slide the middle 5-ft stick's <strong>crimped lower end 1-1/2&quot; inside</strong> the bottom stick's plain upper end in the 66&quot; attic (3 screws, foil tape, mastic, strap to joist side).</p>
          <p>Press <strong>two 12&quot;-long flat 2x4 blocks</strong> on ceiling lath <strong>flush alongside the south and north edges of the 6-1/2&quot; hole (~1/4&quot; clear of the 6&quot; pipe:</strong> 26-1/4&quot; to 29-3/4&quot; and 36-1/4&quot; to 39-3/4&quot; from south), <strong>0&quot; to 12&quot; east off the west top plate</strong>. <strong>Toe-screw sideways into joists (or 2x4 cross-headers toe-screwed between joists) with #10 &times; 3-1/2&quot; screws — never downward into lath.</strong></p>
        </div>
        {_fig_nt(svg_p3_a2())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Cut PLAIN upper end of top stick, lower &amp; strap</h2></div>
          <div class="g-decision"><strong>Field decision — Top pipe cut (matches Option A or Option B):</strong> Measure <strong>top end of middle pipe section up to top of roof deck</strong> (~10-1/4&quot;) + <strong>1-1/2&quot; overlap</strong> + either <strong>[Option A: cone height (8&quot;–12&quot;) + 4&quot; = ~23-3/4&quot; to 27-3/4&quot;]</strong> OR <strong>[Option B: wood curb height (9-1/4&quot;–11-1/4&quot;) + 3&quot; = ~24&quot; to 26&quot;]</strong>. Cut excess off the <strong>plain upper end</strong>.</div>
          <p><em>(If using Roof Option B, frame the wood curb in Part 4B Step 1 before lowering this top stick.)</em> Lower so its <strong>intact crimped lower end slides 1-1/2&quot; inside</strong> the middle stick; drive 3 screws, tape/mastic, and strap to rafter sides.</p>
        </div>
        {_fig_nt(svg_p3_a3())}
      </div>
    </div>
    {_foot("Part 3 — follow Part 4A next if using Roof Option A (Tall Cone), or Part 4B next if using Roof Option B (Wood Curb).", 4)}
  </section>

  <!-- SHEET 5: PART 4A — ROOF OPTION A: TALL FLASHING CONE, COLLAR, GOOSENECK CAP & TESTS -->
  <section class="sheet" id="g-part-4a">
    <div>
      {_kicker(d, 5)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 4A of 5 (Roof Option A) &middot; Flat Roof + 66&quot; Attic Check</p>
          <h1 class="g-h1">Option A — Tall Cone, Storm Collar &amp; Cap</h1>
          <p class="g-cue">Use Part 4A when the roof drains cleanly and uses an 8&quot; to 12&quot; tall cone. (If building a wood roof curb instead, skip to Part 4B on Sheet 6.)</p>
          <div class="g-grab-line"><strong>Grab for Part 4A (Option A):</strong> 8&quot; to 12&quot; tall-cone flashing + 2 tubes compatible roof sealant &middot; 6&quot; storm collar + raised 6&quot; metal gooseneck damper cap &middot; trowel, snips, caulk gun, 1/4&quot; driver &amp; garden hose.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(4)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Slide the 8&quot; to 12&quot; tall cone down &amp; bond flange</h2></div>
          <p>Slide the <strong>8&quot; to 12&quot; tall-cone flashing</strong> down over the 6&quot; pipe flat onto the prepped roof surface (at least 8&quot; vertical cone rise above membrane).</p>
          <p>Licensed roofer laps and bonds the base flange watertight into the matching roof plies so water sheds smoothly with no ponding lip or exposed fastener heads.</p>
        </div>
        {_fig_nt(svg_p4_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Trim pipe 4&quot; above cone, clamp collar &amp; set cap</h2></div>
          <p>Measure <strong>4&quot; above your installed cone top</strong> and trim the plain upper pipe end square if needed (12&quot; to 16&quot; above roof deck). Clamp the <strong>6&quot; storm collar 1/4&quot; above the cone</strong> and seal its top lip.</p>
          <p>Slip on and screw the <strong>raised 6&quot; metal gooseneck damper cap</strong> (12&quot; to 18&quot; clear opening above roof; check damper &amp; 1/4&quot; to 1/2&quot; mesh).</p>
        </div>
        {_fig_nt(svg_p4_a2())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Run garden-hose leak check &amp; 3-speed fan test</h2></div>
          <p>Flow water from a garden hose around the flashed base while your helper checks with a headlamp in the 66&quot; attic that sheathing and rafters stay dry.</p>
          <p class="g-check-line">&#10003; Turn Circuit 7 ON, test speeds 1, 2, and 3 (685 cubic feet per minute on High), listen for quiet damper drop, then go to Part 5 (Sheet 7).</p>
        </div>
        {_fig_nt(svg_p4_a3())}
      </div>
    </div>
    {_foot("Part 4A (Option A) — confirm attic framing stays bone-dry under water test before closing the ceiling box in Part 5.", 5)}
  </section>

  <!-- SHEET 6: PART 4B — ROOF OPTION B: SITE-BUILT WOOD ROOF CURB & COUNTERFLASHING CAP -->
  <section class="sheet" id="g-part-4b">
    <div>
      {_kicker(d, 6)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 4B of 5 (Roof Option B) &middot; Flat Roof + 66&quot; Attic Check</p>
          <h1 class="g-h1">Option B — Wood Roof Curb &amp; Curb-Mount Cap</h1>
          <p class="g-cue">Use Part 4B instead of Part 4A in dead-flat ponding spots, thick tar-and-gravel buildup, or whenever the roofer prefers a curbed box.</p>
          <div class="g-grab-line"><strong>Grab for Part 4B (Option B):</strong> 2x10 or 2x12 &times; 6-ft Douglas fir + 6 ft of 45-degree cant strip &middot; #10 &times; 3-1/2&quot; screws &middot; roofer base-flashing plies &amp; 2 tubes sealant &middot; 14-1/2&quot; &times; 14-1/2&quot; metal counterflashing cap adapter + raised 6&quot; gooseneck damper cap &amp; garden hose.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(4)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Frame 11&quot;&times;11&quot; inside wood curb (at least 8&quot;) + cant strips</h2></div>
          <p>Cut two <strong>14&quot;</strong> and two <strong>11&quot;</strong> pieces of <strong>2x10 (9-1/4&quot;) or 2x12 (11-1/4&quot;) Douglas fir</strong> to form an <strong>11&quot; &times; 11&quot; clear inside (14&quot; &times; 14&quot; outside)</strong> curb centered over the 6-1/2&quot; hole (gives 2-1/4&quot; clear around the 6&quot; pipe and rises <strong>at least 8&quot; above finished roof</strong>).</p>
          <p>Anchor into intact rafters/headers (#10 &times; 3-1/2&quot; screws, never cut a rafter) and set <strong>45-degree cant strips</strong> around all 4 outer base edges.</p>
        </div>
        {_fig_nt(svg_p4b_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Wrap roof membrane over curb top; pipe 3&quot; above curb</h2></div>
          <p>Licensed roofer laps and bonds base-flashing membrane smoothly up the 45-degree cant strips, up all 4 vertical curb walls, and <strong>all the way over the top edge of the wood curb</strong> (continuous vertical water dam).</p>
          <p>Lower the pre-cut top 6&quot; pipe stick (crimped end down) so its plain upper end stands <strong>3&quot; above the wrapped curb top</strong> (12-1/4&quot; to 14-1/4&quot; above roof deck).</p>
        </div>
        {_fig_nt(svg_p4b_a2())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Set 14-1/2&quot; counterflashing cap skirt &amp; run tests</h2></div>
          <p>Set the <strong>14-1/2&quot; &times; 14-1/2&quot; metal counterflashing cap adapter</strong> (2&quot; vertical turn-down skirt) over the curb; drive stainless screws <strong>horizontally into the side skirt ONLY — never downward through the top</strong>. Seal the 6&quot; collar and fasten the <strong>raised 6&quot; metal gooseneck damper cap</strong> (12&quot; to 18&quot; clear above roof).</p>
          <p class="g-check-line">&#10003; Run dry-weather garden-hose water test (confirm attic rafters stay bone-dry) and test all 3 fan speeds before Part 5.</p>
        </div>
        {_fig_nt(svg_p4b_a3())}
      </div>
    </div>
    {_foot("Part 4B (Option B) — screw counterflashing cap horizontally through vertical side skirt only; confirm attic stays bone-dry.", 6)}
  </section>

  <!-- SHEET 7: PART 5 FIRESTOP, 4 CORNER CLEATS & 3-SIDED CEILING BOX (OPTION A PINE OR OPTION B POPLAR) -->
  <section class="sheet" id="g-part-5">
    <div>
      {_kicker(d, 7)}
      <div class="g-opener">
        <div>
          <p class="g-part-lbl">Guided Plan &middot; Part 5 of 5 &middot; Top of Kitchen West Wall</p>
          <h1 class="g-h1">Firestop Ceiling &amp; Fit 3-Sided Wood Box</h1>
          <p class="g-cue">Top of west range wall (111&quot; to 121-1/2&quot; above finished floor), centered on 33&quot;. Gives BOTH Option A (Butt-Lap Pine) and Option B (45° Poplar).</p>
          <div class="g-grab-line"><strong>Grab for Part 5:</strong> 2 tubes red fireblock caulk &middot; four 2x2 cleats (1-3/4&quot; long) + #10 &times; 3-1/2&quot; &amp; 4&quot; screws &middot; <strong>Option A:</strong> 1x14 &times; 6-ft primed pine OR <strong>Option B:</strong> 3/4&quot; &times; 6-ft primed poplar + wood glue &middot; 16-gauge &amp; 18-gauge nailers, saw, stain-blocking primer, spackle, caulk &amp; 100% silicone.</div>
        </div>
        <figure class="g-fig">{svg_zone_badge(5)}</figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">1</span><h2 class="g-step-title">Firestop ceiling, measure cover gap, then lower cover</h2></div>
          <p>Check ceiling plaster + lath thickness at the 6&quot; hole, then gun <strong>red fireblock caulk</strong> flush around the pipe. Fit the 8-5/8&quot; &times; 7-1/2&quot; stainless covers and slide the upper cover up (111&quot; to 117&quot;).</p>
          <div class="g-decision"><strong>Field decision — Box height (carpenter rips to measured gap):</strong> Measure remaining ceiling gap (4-1/2&quot; to 10-1/2&quot;) and add <strong>1&quot; overlap</strong> (sets 5-1/2&quot; to 11-1/2&quot; rip height for Option A or Option B), then <strong>lower the upper cover</strong> so your drill fits.</div>
        </div>
        {_fig_nt(svg_p5_a1())}
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">2</span><h2 class="g-step-title">Screw four 2x2 cleats &amp; cut Option A OR Option B</h2></div>
          <p>Mark <strong>8-7/8&quot; wide &times; 7-5/8&quot; deep</strong> inside opening. Pre-drill slightly toward outer boards and screw <strong>four 2x2 cleats</strong> (1-3/4&quot; out from tile; <strong>3-1/2&quot; screws</strong> up to 1&quot; plaster, <strong>4&quot; screws</strong> for 1&quot;–1-1/2&quot;) into the 12&quot; attic blocks; <strong>re-seat cover</strong>.</p>
          <div class="g-decision"><strong>Field decision — Joinery Option A vs. Option B:</strong> <strong>Option A (Butt-Lap 1x14 Pine):</strong> straight 90-degree cuts — two <strong>7-5/8&quot;</strong> sides + one <strong>10-3/8&quot;</strong> front overlapping both sides. <strong>Option B (45° Mitered 3/4&quot; Poplar):</strong> hides front end-grain — 45-degree bevels on one <strong>10-3/8&quot;</strong> outer front + two <strong>8-3/8&quot;</strong> outer sides, glued &amp; cross-pinned on bench.</div>
        </div>
        <figure class="g-fig">{svg_p5_a2_true_scale()}<figcaption class="g-fig-cap"><span>Equal horizontal &amp; vertical scale</span><span>1:6 print (2&quot; to 1 ft)</span></figcaption></figure>
      </div>

      <div class="g-step-row">
        <div class="g-words">
          <div class="g-step-head"><span class="g-num-circle">3</span><h2 class="g-step-title">Prime 6 faces, nail box, sand, paint &amp; silicone last</h2></div>
          <p>Coat all 6 faces with <strong>stain-blocking primer (shellac or alkyd)</strong>. Fasten corners (galvanized 18-gauge &times; 1-1/2&quot;) and nail to cleats (galvanized 16-gauge &times; 1-3/4&quot;). Fill and <strong>sand before acrylic ceiling caulk</strong>, paint, cure, then <strong>100% silicone</strong> at wall tile last.</p>
          <div class="g-ask"><strong>Ask the owner before topcoating:</strong> Confirm exact white paint shade and sheen to match kitchen ceiling/trim.</div>
        </div>
        <figure class="g-fig">{svg_p5_a3()}</figure>
      </div>
    </div>
    {_foot("Part 5 — both Option A and Option B use the same four 2x2 corner cleats and keep the stainless cover removable.", 7)}
  </section>

  <!-- SHEET 8: PART 6 SUPPLIES TO BUY CHECKLIST (CARDS FOR SHARED + OPTION A / OPTION B) -->
  <section class="sheet" id="g-part-6">
    <div>
      {_kicker(d, 8)}
      <div class="g-opener full">
        <p class="g-part-lbl">Guided Plan &middot; Part 6 &middot; Hardware &amp; Roofing Shopping Guide</p>
        <h1 class="g-h1">Supplies to Buy Checklist (Shared + Option A / B)</h1>
        <p class="g-cue">Buy the 6 shared items, PLUS either the Roof Option A card OR the Roof Option B card (after Part 2 roof check), and your chosen Part 5 board.</p>
      </div>
      <div class="g-shop-grid">
        {shop_grid_html}
      </div>
    </div>
    {_foot("Part 6 — licensed roofer picks Roof Option A (tall cone) or Roof Option B (wood curb) in Part 2 before buying roof flashing.", 8)}
  </section>

  <!-- SHEET 9: PART 7 EQUIPMENT, TOOLS & SAFETY CHECKLIST -->
  <section class="sheet" id="g-part-7">
    <div>
      {_kicker(d, 9)}
      <div class="g-opener full">
        <p class="g-part-lbl">Guided Plan &middot; Part 7 &middot; Site Staging Checklist</p>
        <h1 class="g-h1">Equipment, Tools &amp; Crew Safety (9 Tool Groups)</h1>
        <p class="g-cue">Stage every tool, rain plug, and sealant tube before cutting the flat-roof opening in Part 2.</p>
      </div>
      <div class="g-shop-grid">
        {tool_grid_html}
      </div>
      <div class="g-fd-grid" style="margin-top:6px;">
        <div class="g-fd-card">
          <div class="g-fd-title">Two-Person Pass (Part 3)</div>
          <div>66&quot; attic + kitchen ladder to lower Stick 1 into collar &amp; join Stick 2, then flat roof + 66&quot; attic when lowering the pre-cut top stick.</div>
        </div>
        <div class="g-fd-card">
          <div class="g-fd-title">Circuit 7 Lock-Off &amp; Dry Roof</div>
          <div>Keep Dining Subpanel circuit 7 locked OFF during whip hookup; open the flat roof only in dry weather with a rain plug ready.</div>
        </div>
      </div>
    </div>
    {_foot("Part 7 — wear cut-resistant gloves when handling cut 26-gauge pipe ends.", 9)}
  </section>

  <!-- SHEET 10: PART 8 OPEN OPTIONS, ON-SITE ITEMS, LIMITS & MANUALS -->
  <section class="sheet" id="g-part-8">
    <div>
      {_kicker(d, 10)}
      <div class="g-end-box">
        <p class="g-part-lbl">Guided Plan &middot; Part 8 &middot; Options Summary, On-Site Checks &amp; Manuals</p>
        <h1 class="g-h1">Options Included, Site Prerequisites &amp; Manuals</h1>

        <div class="g-sec-head">1. Open Choices &amp; Both Included Option Paths</div>
        {open_html}

        <div class="g-sec-head">2. Items Already On Site or in Companion Plans (Verify Fit First)</div>
        <div class="g-shop-grid">
          {onsite_cards[0]}
          {onsite_cards[1]}
          {onsite_cards[2]}
          {onsite_cards[3]}
        </div>

        <div class="g-sec-head">3. Where the Field Limits Come From &amp; Maker Manuals</div>
        <div class="g-fd-grid">
          <div class="g-fd-card">
            <div class="g-fd-title">Hood Height &amp; Airflow (Maker Manuals)</div>
            <div>66&quot; min above floor (Viking manual page 11: 30&quot; to 36&quot; over 36&quot; cooktop) &amp; at least 12&quot; below electrical plate (10-3/4&quot; hood + 1-1/4&quot; whip); 12 ft pipe + roof cap (counts as 30 ft) = 42 ft of Zephyr's 100-ft limit.</div>
          </div>
          <div class="g-fd-card">
            <div class="g-fd-title">Roof Setbacks &amp; 8&quot; Flashing Height (Opt A &amp; B)</div>
            <div>At least 3 ft from lot lines/windows &amp; 10 ft from air intakes (California and San Francisco mechanical codes); 8&quot; min vertical rise above roof under both Option A cone and Option B wood curb (low-slope roofing guideline).</div>
          </div>
          <div class="g-fd-card span-2">
            <div class="g-fd-title">Appliance Manuals on the Wiki</div>
            <div><strong>Range Hood:</strong> {esc(h['model'])} &middot; <a href="{esc(h['install_manual_rel'])}">Install Manual</a> &middot; <a href="{esc(h['spec_sheet_rel'])}">Spec Sheet</a> ({esc(h['install_manual_where'])}) &nbsp;|&nbsp; <strong>Gas Range:</strong> {esc(r['model'])} &middot; <a href="{esc(r['install_manual_rel'])}">Install Manual</a> ({esc(r['install_manual_where'])})</div>
          </div>
        </div>
      </div>
    </div>
    {_foot("Part 8 — Circuit 7 cable is in Kitchen Electrical Plan (Part 4); wall backing & tile are in West Range Wall Plan.", 10)}
  </section>
</body>
</html>
"""
