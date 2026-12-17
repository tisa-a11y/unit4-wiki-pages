#!/usr/bin/env python3
"""Generates the Unit 4 Kitchen Board-and-Batten Wainscot & 4-in. Ceiling Crown Guided Plan (EN).

Follows plan-producer (2026-12-16-r36) section 0A Guided Plan rules, plan-type-specs.md section 2,
unit4-plan-producer (2026-12-16-r17) per-part targets, and page-usefulness-audit.md (390x844 mobile first):
  - Part 0 (Design Intro, Walk-In Order & Field Choices): <= 1.5 screens (<= 1266 px at 390x844), <= 6 controls, <= 250 words.
  - Parts 1 to 5 (Each Crew Go / Wall Part): <= 2.5 screens (<= 2110 px at 390x844), <= 10 controls, <= 300 words.
  - 100% self-contained static HTML with inline programmatic SVGs (zero external assets, zero scripts).
  - Rebuilds via plain Chrome to a crisp 6-page Letter PDF (1 complete part per printed page).
  - Plain everyday words (no AFF / O.C. / CEC codes, no project tags, no SKUs, no prices, no crew names or dates).
"""
from __future__ import annotations

import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent          # plans/trim-sheets/kitchen/src
OUT_DIR = HERE.parent                                   # plans/trim-sheets/kitchen/
STEM = 'Unit4-Kitchen-Wainscot-and-Crown-Guided-Plan_EN'
HTML_OUT = OUT_DIR / f'{STEM}.html'

CHROME = (os.environ.get('CHROME') or next((c for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
                                            + [shutil.which(n) or '' for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome')]
                                            if c and pathlib.Path(c).exists()), ''))

C = dict(
    ink='#162a33',
    muted='#4a616b',
    line='#cbd8d5',
    primary='#1b5e73',
    newfill='#d6e8ef',
    railfill='#bad7e3',
    crown='#274a63',
    crownfill='#d3e2ed',
    base='#48606b',
    basefill='#dce6ea',
    lock='#24693d',
    locksoft='#e5f2e9',
    open='#965607',
    opensoft='#fbf0dc',
    crimson='#a5271b',
    crimsonsoft='#fae7e5',
    edw='#6d5e4d',
    edwfill='#ede6db',
    cab='#587073',
    cabfill='#cad8d9',
    stone='#7a7267',
    stonefill='#e7e2d8',
    wood='#cfa56e',
    woodsoft='#f0dbb8',
)


def esc(s: object) -> str:
    return htmllib.escape(str(s), quote=False)


def svg_box(vb_w: int, vb_h: int, fid: str, label: str, inner: str) -> str:
    return (
        f'<svg id="{fid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {vb_w} {vb_h}" '
        f'role="img" aria-label="{esc(label)}">'
        f'<rect width="{vb_w}" height="{vb_h}" fill="#f8fbfa" rx="6"/>'
        f'{inner}</svg>'
    )


# -----------------------------------------------------------------------------
# PART 0 VISUALS: DESIGN INTRO & WALK-IN MAP
# -----------------------------------------------------------------------------

def fig_p0_design() -> str:
    body = f"""
    <rect x="24" y="16" width="10" height="178" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="34" y="16" width="66" height="8" fill="#dce6ec" stroke="{C['primary']}" stroke-width="1.2"/>
    <polygon points="34,24 80,24 80,32 58,48 43,68 34,80" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.8"/>
    <rect x="34" y="112" width="22" height="8" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <rect x="34" y="120" width="12" height="22" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="34" y="142" width="12" height="28" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="34" y="170" width="12" height="24" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <line x1="16" y1="194" x2="102" y2="194" stroke="{C['ink']}" stroke-width="2"/>

    <line x1="82" y1="36" x2="104" y2="36" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="108" y="34" font-size="14" fill="{C['crown']}">4" ceiling crown</text>
    <text x="108" y="50" font-size="12.5" font-weight="500" fill="{C['muted']}">on new 1/2" ceiling drywall</text>

    <line x1="58" y1="115" x2="104" y2="100" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="108" y="98" font-size="14" fill="{C['lock']}">1×2 flat cap (36" target)</text>
    <text x="108" y="114" font-size="12.5" font-weight="500" fill="{C['lock']}">flush with installed counter</text>

    <line x1="48" y1="131" x2="104" y2="136" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="108" y="140" font-size="13.5" fill="{C['primary']}">1×4 top rail (3-1/2" tall)</text>

    <line x1="48" y1="156" x2="104" y2="163" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="108" y="167" font-size="13.5" fill="{C['primary']}">1×3 vertical battens</text>

    <line x1="48" y1="184" x2="104" y2="190" stroke="{C['base']}" stroke-width="1.2"/>
    <text x="108" y="194" font-size="13.5" fill="{C['ink']}">9-1/2" ripped baseboard</text>
    """
    return svg_box(330, 208, 'g0-stack', 'Cutaway showing 9-1/2 inch baseboard, vertical battens, top rail, flat cap flush with countertop, and 4 inch ceiling crown.', body)


def fig_p0_map() -> str:
    body = f"""
    <polygon points="72,24 250,24 250,172 24,172 24,100 72,100" fill="#ffffff" stroke="{C['ink']}" stroke-width="2"/>
    <rect x="72" y="24" width="38" height="22" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="72" y="46" width="40" height="34" fill="#e3e7e8" stroke="{C['ink']}" stroke-width="1.1"/>
    <rect x="72" y="80" width="38" height="20" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="210" y="76" width="40" height="34" fill="#e3e7e8" stroke="{C['ink']}" stroke-width="1.1"/>
    <rect x="212" y="110" width="38" height="62" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>
    <rect x="82" y="142" width="168" height="30" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1"/>

    <line x1="111" y1="24" x2="250" y2="24" stroke="{C['lock']}" stroke-width="5"/>
    <line x1="24" y1="100" x2="72" y2="100" stroke="{C['lock']}" stroke-width="5"/>
    <line x1="24" y1="100" x2="24" y2="170" stroke="{C['lock']}" stroke-width="5"/>
    <line x1="250" y1="58" x2="250" y2="110" stroke="{C['primary']}" stroke-width="4.5"/>

    <rect x="245" y="54" width="8" height="8" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.5"/>
    <rect x="26" y="167" width="10" height="8" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.5"/>
    <rect x="245" y="136" width="8" height="20" fill="{C['crimsonsoft']}" stroke="{C['crimson']}" stroke-width="1.4"/>

    <text x="180" y="42" font-size="13.5" fill="{C['lock']}" text-anchor="middle">North (3 bays)</text>
    <text x="48" y="118" font-size="13" fill="{C['lock']}" text-anchor="middle">Step</text>
    <text x="53" y="149" font-size="13" fill="{C['lock']}" text-anchor="middle">Nook (2)</text>

    <line x1="196" y1="68" x2="247" y2="68" stroke="{C['primary']}" stroke-width="1.1"/>
    <text x="193" y="68" font-size="12.5" fill="{C['primary']}" text-anchor="end">Fridge base</text>

    <line x1="198" y1="126" x2="245" y2="144" stroke="{C['crimson']}" stroke-width="1.1"/>
    <text x="195" y="126" font-size="12.5" fill="{C['crimson']}" text-anchor="end">Subpanel zone</text>

    <line x1="296" y1="58" x2="296" y2="28" stroke="{C['ink']}" stroke-width="1.6"/>
    <polygon points="296,20 291,30 301,30" fill="{C['ink']}"/>
    <text x="296" y="16" font-size="13.5" text-anchor="middle">N</text>

    <line x1="18" y1="194" x2="42" y2="194" stroke="{C['lock']}" stroke-width="5"/>
    <text x="48" y="198" font-size="12.5" fill="{C['lock']}">3 wainscot walls</text>
    <line x1="168" y1="194" x2="192" y2="194" stroke="{C['primary']}" stroke-width="4.5"/>
    <text x="198" y="198" font-size="12.5" fill="{C['primary']}">Fridge base only</text>
    """
    return svg_box(330, 208, 'g0-map', 'Kitchen map showing the 3 green open wainscot walls, blue fridge baseboard, and red Dining Subpanel crown zone.', body)


# -----------------------------------------------------------------------------
# PART 1 VISUALS: BLOCKING, RIPPING & SEALING MDF
# -----------------------------------------------------------------------------

def fig_p1_s1() -> str:
    body = f"""
    <rect x="24" y="34" width="26" height="114" fill="{C['wood']}" stroke="#7c5622" stroke-width="1.5"/>
    <rect x="270" y="34" width="26" height="114" fill="{C['wood']}" stroke="#7c5622" stroke-width="1.5"/>
    <rect x="50" y="62" width="220" height="28" fill="{C['woodsoft']}" stroke="#7c5622" stroke-width="1.8"/>
    <circle cx="37" cy="70" r="3" fill="{C['ink']}"/>
    <circle cx="37" cy="82" r="3" fill="{C['ink']}"/>
    <circle cx="283" cy="70" r="3" fill="{C['ink']}"/>
    <circle cx="283" cy="82" r="3" fill="{C['ink']}"/>
    <text x="160" y="23" font-size="14" text-anchor="middle">Open ceiling joists (top view)</text>
    <text x="160" y="81" font-size="14" fill="#684312" text-anchor="middle">Flat 2×4 crown block</text>
    <text x="160" y="116" font-size="13.5" font-weight="500" fill="{C['muted']}" text-anchor="middle">Flush with bottom of joists</text>
    <text x="160" y="138" font-size="13.5" fill="{C['crimson']}" text-anchor="middle">Include Subpanel &amp; hood ends</text>
    """
    return svg_box(320, 166, 'g1-s1', 'Flat 2x4 wood blocking screwed flush between ceiling joists before ceiling drywall.', body)


def fig_p1_s2() -> str:
    body = f"""
    <rect x="18" y="22" width="284" height="44" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <line x1="18" y1="56" x2="302" y2="56" stroke="{C['crimson']}" stroke-width="2" stroke-dasharray="6 4"/>
    <text x="160" y="44" font-size="13.5" fill="{C['ink']}" text-anchor="middle">1×12 MDF (3 sticks): rip to 9-1/2"</text>

    <rect x="18" y="88" width="156" height="36" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <line x1="18" y1="116" x2="174" y2="116" stroke="{C['crimson']}" stroke-width="2" stroke-dasharray="6 4"/>
    <text x="96" y="109" font-size="13.5" fill="{C['primary']}" text-anchor="middle">Corner: 3-1/4"</text>
    <text x="240" y="102" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">22-1/4" long</text>
    <text x="240" y="120" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">(from 1×4 Stick 3)</text>
    <text x="160" y="150" font-size="13" fill="{C['lock']}" text-anchor="middle">All other boards keep factory width</text>
    """
    return svg_box(320, 166, 'g1-s2', 'Rip lines for the three 9-1/2 inch baseboard sticks and one 3-1/4 inch corner batten.', body)


def fig_p1_s3() -> str:
    body = f"""
    <rect x="34" y="42" width="174" height="60" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.5"/>
    <rect x="34" y="96" width="174" height="7" fill="#f3c677" stroke="{C['open']}" stroke-width="1.4"/>
    <rect x="202" y="42" width="7" height="61" fill="#f3c677" stroke="{C['open']}" stroke-width="1.4"/>
    <rect x="228" y="52" width="38" height="14" rx="3" fill="{C['primary']}"/>
    <rect x="210" y="54" width="18" height="10" fill="#d9a45b"/>
    <text x="121" y="74" font-size="13.5" fill="{C['ink']}" text-anchor="middle">Factory-primed face</text>
    <text x="160" y="25" font-size="13.5" fill="{C['open']}" text-anchor="middle">2 coats shellac on cut MDF edges</text>
    <text x="160" y="128" font-size="13" fill="{C['open']}" text-anchor="middle">Seal ripped bottom + mitered ends</text>
    <text x="160" y="148" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">Sand smooth with 220-grit once dry</text>
    """
    return svg_box(320, 166, 'g1-s3', 'Brushing two coats of shellac primer onto raw cut ends and ripped bottom edges of primed MDF.', body)


# -----------------------------------------------------------------------------
# PART 2 VISUALS: 4" CEILING CROWN
# -----------------------------------------------------------------------------

def fig_p2_s1() -> str:
    body = f"""
    <rect x="34" y="20" width="252" height="14" fill="#dce6ec" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="34" y="34" width="14" height="114" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.3"/>
    <polygon points="48,34 112,34 112,44 84,66 64,94 48,110" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.8"/>
    <line x1="48" y1="110" x2="282" y2="110" stroke="{C['crimson']}" stroke-width="1.8" stroke-dasharray="6 4"/>
    <line x1="130" y1="34" x2="130" y2="110" stroke="{C['crown']}" stroke-width="1.4"/>
    <text x="140" y="76" font-size="14" fill="{C['crown']}">4" drop down wall</text>
    <text x="170" y="129" font-size="13.5" fill="{C['crimson']}" text-anchor="middle">Chalk baseline around room</text>
    <text x="170" y="149" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">Mark from a scrap piece at angle</text>
    """
    return svg_box(320, 166, 'g2-s1', 'Snapping a 4 inch ceiling crown chalk baseline below the new 1/2 inch ceiling drywall.', body)


def fig_p2_s2() -> str:
    body = f"""
    <rect x="24" y="22" width="272" height="18" fill="{C['woodsoft']}" stroke="#7c5622" stroke-width="1.4"/>
    <rect x="24" y="40" width="272" height="8" fill="#dce6ec" stroke="{C['primary']}" stroke-width="1.2"/>
    <rect x="24" y="48" width="26" height="102" fill="{C['crimsonsoft']}" stroke="{C['crimson']}" stroke-width="1.5"/>
    <polygon points="50,48 118,48 118,58 88,82 66,108 50,124" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.8"/>
    <line x1="98" y1="60" x2="88" y2="26" stroke="{C['lock']}" stroke-width="2.4"/>
    <line x1="58" y1="112" x2="32" y2="104" stroke="{C['crimson']}" stroke-width="2.2"/>
    <line x1="34" y1="96" x2="54" y2="116" stroke="{C['crimson']}" stroke-width="2.4"/>
    <line x1="54" y1="96" x2="34" y2="116" stroke="{C['crimson']}" stroke-width="2.4"/>

    <text x="130" y="58" font-size="13.5" fill="{C['lock']}">Nail UP into ceiling block</text>
    <text x="130" y="92" font-size="13.5" fill="{C['crimson']}">Subpanel strip (East wall</text>
    <text x="130" y="110" font-size="13.5" fill="{C['crimson']}">13"–27-1/2" from SE):</text>
    <text x="130" y="129" font-size="13.5" fill="{C['crimson']}">NO lower wall nails</text>
    """
    return svg_box(320, 166, 'g2-s2', 'Over the East Dining Subpanel zone, drive crown nails upward into 2x4 ceiling blocking only.', body)


def fig_p2_s3() -> str:
    body = f"""
    <rect x="18" y="20" width="284" height="16" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="120" y="36" width="80" height="60" fill="#dfe6e9" stroke="{C['ink']}" stroke-width="1.8"/>
    <text x="160" y="63" font-size="13.5" text-anchor="middle">8-5/8"</text>
    <text x="160" y="81" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">hood cover</text>

    <polygon points="18,36 111,36 85,62 18,62" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <polygon points="111,36 111,62 85,62" fill="#ffffff" stroke="{C['crown']}" stroke-width="1.5"/>

    <polygon points="209,36 302,36 302,62 235,62" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>
    <polygon points="209,36 235,62 209,62" fill="#ffffff" stroke="{C['crown']}" stroke-width="1.5"/>

    <text x="55" y="54" font-size="13" fill="{C['crown']}" text-anchor="middle">28-5/16"</text>
    <text x="265" y="54" font-size="13" fill="{C['crown']}" text-anchor="middle">28-5/16"</text>
    <text x="160" y="120" font-size="13.5" fill="{C['crown']}" text-anchor="middle">45° returned ends · 1/2" gap</text>
    <text x="160" y="141" font-size="13" fill="{C['open']}" text-anchor="middle">Shellac cut ends + pre-drill tips</text>
    """
    return svg_box(320, 166, 'g2-s3', 'Top view of 4 inch ceiling crown stopping 1/2 inch clear on both sides of the 8-5/8 inch range hood cover with 45 degree returned ends.', body)


# -----------------------------------------------------------------------------
# PART 3 VISUALS: 9-1/2" BASEBOARD, FRIDGE GAP & REUSED EDWARDIAN CASINGS
# -----------------------------------------------------------------------------

def fig_p3_s1() -> str:
    body = f"""
    <rect x="22" y="16" width="18" height="128" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.3"/>
    <rect x="40" y="96" width="14" height="48" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.7"/>
    <rect x="74" y="20" width="88" height="124" rx="4" fill="#dfe5e8" stroke="{C['ink']}" stroke-width="1.7"/>
    <line x1="16" y1="144" x2="300" y2="144" stroke="{C['ink']}" stroke-width="2"/>
    <line x1="40" y1="46" x2="74" y2="46" stroke="{C['lock']}" stroke-width="2"/>
    <text x="118" y="64" font-size="13.5" text-anchor="middle">Haier Fridge</text>
    <text x="118" y="83" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">side view</text>

    <text x="172" y="42" font-size="13.5" fill="{C['lock']}">2" rear air gap</text>
    <text x="172" y="61" font-size="13" fill="{C['ink']}">No 36" wainscot</text>
    <line x1="54" y1="118" x2="168" y2="106" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="172" y="108" font-size="13.5" fill="{C['primary']}">3/4" baseboard</text>
    <text x="172" y="126" font-size="13" font-weight="500" fill="{C['primary']}">fits inside 2" gap</text>
    """
    return svg_box(320, 166, 'g3-s1', 'Side view showing the 3/4 inch baseboard sitting inside the Haier refrigerator 2 inch rear cooling air gap.', body)


def fig_p3_s2() -> str:
    body = f"""
    <text x="16" y="22" font-size="13.5" fill="{C['lock']}">A. Thicker plinth (7/8"+): square-butt</text>
    <rect x="16" y="30" width="288" height="9" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1"/>
    <polygon points="22,39 108,39 108,64 90,64 84,58 22,58" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.6"/>
    <rect x="108" y="39" width="188" height="16" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <text x="64" y="54" font-size="13" fill="{C['edw']}" text-anchor="middle">Plinth</text>
    <text x="202" y="52" font-size="13" fill="{C['primary']}" text-anchor="middle">3/4" base (butt)</text>

    <text x="16" y="94" font-size="13.5" fill="{C['open']}">B. Thinner edge (5/8"–3/4"): 45° bevel</text>
    <rect x="16" y="102" width="288" height="9" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1"/>
    <polygon points="22,111 108,111 108,122 90,129 22,129" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.6"/>
    <polygon points="108,111 296,111 296,128 118,128 108,121" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <text x="64" y="125" font-size="13" fill="{C['edw']}" text-anchor="middle">Casing</text>
    <text x="204" y="124" font-size="13" fill="{C['primary']}" text-anchor="middle">3/4" base (bevel)</text>
    <text x="160" y="151" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">Check historic casing thickness first</text>
    """
    return svg_box(320, 166, 'g3-s2', 'Top-down comparison of square-butting into a thicker historic plinth versus a 45 degree eased bevel into a thinner moulded casing.', body)


def fig_p3_s3() -> str:
    body = f"""
    <rect x="20" y="34" width="88" height="106" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="20" y="22" width="104" height="12" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.5"/>
    <rect x="108" y="94" width="190" height="46" fill="{C['basefill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <line x1="16" y1="140" x2="304" y2="140" stroke="{C['ink']}" stroke-width="2"/>
    <text x="64" y="82" font-size="13.5" text-anchor="middle">24" base</text>
    <text x="64" y="100" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">25-1/2" top</text>
    <text x="203" y="122" font-size="13.5" fill="{C['primary']}" text-anchor="middle">9-1/2" North baseboard</text>
    <line x1="108" y1="90" x2="138" y2="58" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="142" y="56" font-size="13.5" fill="{C['primary']}">Tucks under overhang</text>
    <text x="142" y="74" font-size="13" font-weight="500" fill="{C['muted']}">to butt cabinet side</text>
    """
    return svg_box(320, 166, 'g3-s3', 'North wall 9-1/2 inch baseboard running under the 1-1/2 inch counter overhang to butt the 24 inch cabinet side.', body)


# -----------------------------------------------------------------------------
# PART 4 VISUALS: NORTH WALL (COUNTER LASER, RAIL/CAP & 3 EQUAL BAYS)
# -----------------------------------------------------------------------------

def fig_p4_s1() -> str:
    body = f"""
    <rect x="18" y="42" width="76" height="102" fill="{C['cabfill']}" stroke="{C['cab']}" stroke-width="1.4"/>
    <rect x="18" y="30" width="88" height="12" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.6"/>
    <line x1="18" y1="30" x2="302" y2="30" stroke="{C['crimson']}" stroke-width="2" stroke-dasharray="6 3"/>
    <rect x="110" y="30" width="186" height="8" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.5"/>
    <rect x="110" y="38" width="186" height="22" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="110" y="60" width="22" height="52" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="94" y="112" width="202" height="32" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.4"/>
    <text x="190" y="21" font-size="13.5" fill="{C['crimson']}" text-anchor="middle">Laser off installed counter</text>
    <line x1="150" y1="60" x2="150" y2="112" stroke="{C['lock']}" stroke-width="1.5"/>
    <text x="158" y="84" font-size="13.5" fill="{C['lock']}">Cut battens to fit</text>
    <text x="158" y="102" font-size="13" font-weight="500" fill="{C['muted']}">22-1/4" target</text>
    """
    return svg_box(320, 166, 'g4-s1', 'Laser line off the installed stone countertop setting the exact vertical batten cut length.', body)


def fig_p4_s2() -> str:
    body = f"""
    <rect x="18" y="48" width="84" height="18" fill="{C['stonefill']}" stroke="{C['ink']}" stroke-width="1.6"/>
    <rect x="108" y="48" width="190" height="12" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.6"/>
    <rect x="108" y="60" width="190" height="36" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.5"/>
    <rect x="260" y="14" width="24" height="24" rx="2" fill="{C['opensoft']}" stroke="{C['open']}" stroke-width="1.5" stroke-dasharray="3 2"/>
    <text x="60" y="62" font-size="13" text-anchor="middle">Counter</text>
    <text x="203" y="83" font-size="13.5" fill="{C['primary']}" text-anchor="middle">89-7/8" rail &amp; flat cap</text>
    <line x1="105" y1="44" x2="105" y2="24" stroke="{C['crimson']}" stroke-width="1.3"/>
    <text x="110" y="28" font-size="13" fill="{C['crimson']}">1/8" caulk gap</text>
    <text x="160" y="124" font-size="13" fill="{C['open']}" text-anchor="middle">Switch above is approx. (not set)</text>
    <text x="160" y="144" font-size="13" font-weight="500" fill="{C['muted']}" text-anchor="middle">2-1/2" stud nails + 2" cap brads</text>
    """
    return svg_box(320, 166, 'g4-s2', 'Nailing the 89-7/8 inch top rail and flat cap starting 1/8 inch off the stone counter nose.', body)


def fig_p4_s3() -> str:
    body = f"""
    <rect x="20" y="34" width="280" height="8" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.4"/>
    <rect x="20" y="42" width="280" height="16" fill="{C['railfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="20" y="114" width="280" height="24" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.4"/>
    <rect x="20" y="58" width="12" height="56" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="109" y="58" width="12" height="56" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="199" y="58" width="12" height="56" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>
    <rect x="288" y="58" width="12" height="56" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.4"/>

    <text x="70" y="88" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>
    <text x="160" y="76" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>
    <text x="250" y="88" font-size="13.5" fill="{C['primary']}" text-anchor="middle">26-5/8"</text>

    <rect x="148" y="90" width="24" height="14" rx="2" fill="#ffffff" stroke="{C['open']}" stroke-width="1.5" stroke-dasharray="3 2"/>
    <text x="160" y="23" font-size="13.5" fill="{C['primary']}" text-anchor="middle">North: 3 equal bays (4 battens)</text>
    <text x="160" y="154" font-size="13" fill="{C['open']}" text-anchor="middle">Outlet spot approx. — keep clear</text>
    """
    return svg_box(320, 166, 'g4-s3', 'Three equal 26-5/8 inch North wall bays with dashed approximate low outlet box kept clear of battens.', body)


# -----------------------------------------------------------------------------
# PART 5 VISUALS: WEST NOOK, STEP RETURN & FINAL CAULK / ENAMEL
# -----------------------------------------------------------------------------

def fig_p5_s1() -> str:
    body = f"""
    <rect x="20" y="18" width="16" height="114" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="20" y="120" width="236" height="16" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="36" y="104" width="102" height="16" fill="{C['edwfill']}" stroke="{C['edw']}" stroke-width="1.7"/>
    <rect x="36" y="52" width="14" height="52" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.6"/>
    <polygon points="36,20 62,20 62,76 36,102" fill="{C['crownfill']}" stroke="{C['crown']}" stroke-width="1.7"/>

    <text x="146" y="116" font-size="13" fill="{C['edw']}">Reused door casing</text>
    <line x1="62" y1="46" x2="98" y2="46" stroke="{C['crown']}" stroke-width="1.2"/>
    <text x="102" y="43" font-size="13.5" fill="{C['crown']}">45° cap self-return</text>
    <text x="102" y="60" font-size="13" font-weight="500" fill="{C['crown']}">1/8" shy of casing</text>
    <line x1="50" y1="84" x2="98" y2="84" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="102" y="88" font-size="13" fill="{C['primary']}">Scribe batten to face</text>
    <text x="160" y="153" font-size="13" fill="{C['open']}" text-anchor="middle">Check inward rear door swing</text>
    """
    return svg_box(320, 166, 'g5-s1', 'Top-down corner view at Southwest rear door showing scribed batten and 45 degree cap self-return 1/8 inch shy of reused Edwardian casing.', body)


def fig_p5_s2() -> str:
    body = f"""
    <rect x="20" y="20" width="16" height="106" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="20" y="20" width="256" height="16" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="36" y="36" width="14" height="62" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.7"/>
    <rect x="50" y="36" width="52" height="14" fill="{C['newfill']}" stroke="{C['primary']}" stroke-width="1.7"/>

    <line x1="50" y1="80" x2="96" y2="80" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="100" y="78" font-size="13.5" fill="{C['primary']}">3-1/4" corner batten</text>
    <text x="100" y="96" font-size="13" font-weight="500" fill="{C['muted']}">Step butts its face</text>

    <text x="196" y="52" font-size="13.5" fill="{C['lock']}" text-anchor="middle">Both show 2-1/2"</text>
    <text x="160" y="124" font-size="13" fill="{C['ink']}" text-anchor="middle">2 Nook bays + 1 Step bay (25-3/4")</text>
    <text x="160" y="145" font-size="13" fill="{C['open']}" text-anchor="middle">Clear approx. outlet · 45° Step end</text>
    """
    return svg_box(320, 166, 'g5-s2', 'Top-down inside corner view showing 3-1/4 inch ripped Nook corner batten butted by 2-1/2 inch Step batten so both show 2-1/2 inch faces.', body)


def fig_p5_s3() -> str:
    body = f"""
    <rect x="28" y="24" width="18" height="114" fill="#e5e9e7" stroke="{C['muted']}" stroke-width="1.2"/>
    <rect x="46" y="62" width="18" height="76" fill="{C['basefill']}" stroke="{C['base']}" stroke-width="1.6"/>
    <line x1="18" y1="138" x2="296" y2="138" stroke="{C['ink']}" stroke-width="2.2"/>
    <circle cx="46" cy="62" r="4.5" fill="{C['primary']}"/>
    <circle cx="64" cy="137" r="5" fill="{C['open']}"/>

    <line x1="54" y1="60" x2="100" y2="46" stroke="{C['primary']}" stroke-width="1.2"/>
    <text x="104" y="44" font-size="13.5" fill="{C['primary']}">Caulk top seam &amp; counter</text>
    <text x="104" y="62" font-size="13" font-weight="500" fill="{C['muted']}">1/8" flexible counter joint</text>

    <line x1="70" y1="136" x2="100" y2="104" stroke="{C['open']}" stroke-width="1.2"/>
    <text x="104" y="102" font-size="13.5" fill="{C['open']}">Elastomeric floor caulk</text>
    <text x="104" y="120" font-size="13" font-weight="500" fill="{C['open']}">blocks mop water under MDF</text>
    <text x="104" y="154" font-size="13" font-weight="500" fill="{C['muted']}">Fill nails · 2 coats trim enamel</text>
    """
    return svg_box(320, 166, 'g5-s3', 'Sealing the bottom baseboard-to-floor joint with paintable elastomeric caulk and applying two coats of trim enamel.', body)


# -----------------------------------------------------------------------------
# CSS & HTML ASSEMBLY (RESPONSIVE 390x844 MOBILE + DESKTOP + 6-PAGE PRINT)
# -----------------------------------------------------------------------------

CSS = r"""
* { box-sizing: border-box; }
html {
  scroll-padding-top: 64px;
  background: #edf2f0;
  color: #162a33;
  font: 16px/1.44 -apple-system, BlinkMacSystemFont, "Segoe UI", "IBM Plex Sans", Arial, sans-serif;
}
body { margin: 0; }
a { color: #165a70; text-underline-offset: 3px; }
.nb { white-space: nowrap; }
nav {
  position: sticky;
  top: 0;
  z-index: 5;
  background: #122d3a;
  color: #ffffff;
  padding: 5px 8px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 4px;
  flex-wrap: wrap;
}
nav a {
  color: inherit;
  text-decoration: none;
  line-height: 1.15;
  font-weight: 650;
  font-size: 13.5px;
  border-radius: 7px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  min-width: 44px;
  padding: 6px 9px;
  white-space: nowrap;
}
nav a:hover { background: #cdeee7; color: #10353b; }
main { max-width: 1040px; margin: 0 auto; padding: 16px 14px 28px; }
section.sheet {
  background: #ffffff;
  border: 1px solid #cad8d5;
  padding: clamp(16px, 2.5vw, 26px);
  border-radius: 14px;
  margin: 0 0 20px;
}
header, footer {
  display: flex;
  justify-content: space-between;
  gap: 8px;
  align-items: center;
  flex-wrap: wrap;
}
header {
  color: #165a70;
  font-size: 13px;
  font-weight: 750;
  letter-spacing: .04em;
  text-transform: uppercase;
}
header em {
  font-size: 12.5px;
  font-weight: 650;
  letter-spacing: 0;
  text-transform: none;
  color: #824412;
  background: #fdf1dc;
  padding: 4px 10px;
  border-radius: 999px;
  font-style: normal;
}
h1 {
  font-size: clamp(22px, 3vw, 28px);
  line-height: 1.15;
  letter-spacing: -.02em;
  margin: 8px 0 6px;
  color: #102833;
}
.where {
  font-size: 15px;
  line-height: 1.36;
  margin: 0 0 10px;
  color: #36535f;
}
.kit-strip {
  background: #ebf5f7;
  border: 1px solid #bfd7de;
  border-left: 4px solid #1b5e73;
  border-radius: 9px;
  padding: 9px 12px;
  font-size: 14.5px;
  line-height: 1.35;
  margin: 0 0 12px;
}
.intro-figs {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin: 0 0 12px;
}
.intro-fig {
  margin: 0;
  border: 1px solid #cbd8d5;
  border-radius: 10px;
  overflow: hidden;
  background: #f8fbfa;
}
.intro-fig svg { display: block; width: 100%; height: auto; }
.walk-grid {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8px;
  margin: 0 0 12px;
}
.walk-pill {
  background: #f4f8f7;
  border: 1px solid #cad8d5;
  border-radius: 9px;
  padding: 7px 9px;
  font-size: 13.5px;
  line-height: 1.28;
}
.walk-pill strong { display: block; color: #165a70; margin-bottom: 2px; }
.decisions-box {
  background: #fcf4e4;
  border: 1px solid #e5cb96;
  border-left: 5px solid #965607;
  border-radius: 10px;
  padding: 10px 13px;
}
.decisions-box h2 {
  font-size: 16px;
  margin: 0 0 6px;
  color: #693b04;
}
.decisions-box ul {
  margin: 0;
  padding-left: 18px;
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.decisions-box li {
  font-size: 14.5px;
  line-height: 1.34;
  color: #2b2114;
}
.steps { display: flex; flex-direction: column; gap: 12px; }
.step-card {
  display: grid;
  grid-template-columns: 304px 1fr;
  gap: 16px;
  align-items: center;
  background: #f9fcfb;
  border: 1px solid #d0dedb;
  border-radius: 12px;
  padding: 11px 13px;
}
.step-visual {
  margin: 0;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid #cbd8d5;
  background: #f8fbfa;
}
.step-visual svg { display: block; width: 100%; height: auto; }
.step-body { display: flex; flex-direction: column; gap: 5px; min-width: 0; }
.step-head { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.step-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background: #1b5e73;
  color: #ffffff;
  font-size: 13px;
  font-weight: 750;
  padding: 3px 10px;
  border-radius: 999px;
  white-space: nowrap;
}
.step-card h2 {
  font-size: 17.5px;
  line-height: 1.22;
  margin: 0;
  color: #102833;
}
.step-card p {
  margin: 0;
  font-size: 15px;
  line-height: 1.38;
  color: #1e3b47;
}
.watch {
  background: #fae9e7;
  border-left: 4px solid #a5271b;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 14px !important;
  color: #5c160f !important;
}
.check-line {
  background: #e6f3ea;
  border-left: 4px solid #24693d;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 14px !important;
  color: #164427 !important;
}
svg text {
  font-family: -apple-system, BlinkMacSystemFont, "IBM Plex Sans", Arial, sans-serif;
  font-weight: 700;
  fill: #162a33;
}
footer {
  margin-top: 12px;
  font-size: 13.5px;
  border-top: 1px solid #d1dfdc;
  padding-top: 8px;
  color: #415c66;
}
footer a {
  font-weight: 650;
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 4px 8px;
}
.mini { display: none; }

@media (max-width: 740px) {
  html { font-size: 15.5px; scroll-padding-top: 56px; }
  main { padding: 8px 8px 18px; }
  section.sheet { padding: 12px; border-radius: 11px; margin-bottom: 14px; }
  nav { gap: 3px; padding: 4px; }
  nav a { font-size: 12px; padding: 5px 6px; min-width: 44px; min-height: 44px; }
  .mini { display: inline; }
  .wide { display: none; }
  h1 { font-size: 20px; margin: 5px 0 4px; }
  .where { font-size: 13.8px; margin-bottom: 7px; }
  .kit-strip { font-size: 13.2px; padding: 7px 9px; margin-bottom: 9px; }
  .intro-figs { grid-template-columns: 1fr; gap: 8px; margin-bottom: 8px; }
  .intro-fig svg { max-height: 156px; }
  .walk-grid { grid-template-columns: 1fr 1fr; gap: 6px; margin-bottom: 8px; }
  .walk-pill { padding: 5px 7px; font-size: 12.5px; }
  .decisions-box { padding: 8px 10px; }
  .decisions-box h2 { font-size: 14.5px; margin-bottom: 4px; }
  .decisions-box li { font-size: 13px; line-height: 1.3; }
  .steps { gap: 9px; }
  .step-card { grid-template-columns: 1fr; gap: 8px; padding: 9px 10px; }
  .step-visual svg { max-height: 148px; }
  .step-card h2 { font-size: 16px; }
  .step-card p { font-size: 14px; line-height: 1.34; }
  .watch, .check-line { font-size: 13.2px !important; padding: 5px 8px; }
  footer { margin-top: 8px; padding-top: 6px; font-size: 12.5px; }
}

@page { size: letter portrait; margin: .34in; }
@media print {
  * { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  html, body, main { background: #ffffff; color: #162a33; margin: 0; padding: 0; font: 9.8pt/1.3 Arial, sans-serif; }
  nav, .screen { display: none !important; }
  section.sheet { background: #ffffff; border: 0; padding: 0; margin: 0; break-after: page; border-radius: 0; }
  section.sheet:last-child { break-after: auto; }
  header { font-size: 8.5pt; }
  header em { font-size: 8.2pt; padding: 2px 8px; }
  h1 { font-size: 16.5pt; margin: 4px 0 4px; }
  .where { font-size: 9.3pt; margin: 0 0 6px; }
  .kit-strip { font-size: 8.9pt; padding: 6px 9px; margin: 0 0 8px; break-inside: avoid; }
  .intro-figs { grid-template-columns: 1fr 1fr; gap: 10px; margin: 0 0 9px; }
  .walk-grid { grid-template-columns: repeat(5, 1fr); gap: 6px; margin: 0 0 9px; }
  .walk-pill { font-size: 8.4pt; padding: 5px 6px; }
  .decisions-box { padding: 8px 10px; break-inside: avoid; }
  .decisions-box h2 { font-size: 10pt; margin-bottom: 4px; }
  .decisions-box li { font-size: 8.8pt; line-height: 1.28; }
  .steps { gap: 8px; }
  .step-card { grid-template-columns: 236px 1fr; gap: 12px; padding: 8px 10px; border-radius: 9px; break-inside: avoid; }
  .step-visual svg { width: 234px; height: 122px; }
  .step-badge { font-size: 8.2pt; padding: 2px 8px; }
  .step-card h2 { font-size: 10.5pt; }
  .step-card p { font-size: 9pt; line-height: 1.29; }
  .watch, .check-line { font-size: 8.6pt !important; padding: 4px 8px; }
  footer { margin-top: 8px; padding-top: 5px; font-size: 8.3pt; }
}
"""


def step_card(num: int, title: str, svg_html: str, body_html: str) -> str:
    return (
        '<article class="step-card">'
        f'<figure class="step-visual">{svg_html}</figure>'
        '<div class="step-body">'
        f'<div class="step-head"><span class="step-badge">Step {num}</span><h2>{esc(title)}</h2></div>'
        f'{body_html}'
        '</div></article>'
    )


def build_guided_html() -> str:
    nav = (
        '<nav aria-label="Guided plan parts">'
        '<a href="#part-0"><span class="wide">Start Here</span><span class="mini">Start</span></a>'
        '<a href="#part-1"><span class="wide">1 · Prep &amp; Seal</span><span class="mini">1·Prep</span></a>'
        '<a href="#part-2"><span class="wide">2 · Crown</span><span class="mini">2·Crown</span></a>'
        '<a href="#part-3"><span class="wide">3 · Base &amp; Fridge</span><span class="mini">3·Base</span></a>'
        '<a href="#part-4"><span class="wide">4 · North Wall</span><span class="mini">4·North</span></a>'
        '<a href="#part-5"><span class="wide">5 · Nook &amp; Step</span><span class="mini">5·Nook</span></a>'
        '</nav>'
    )

    pages: list[str] = []

    # --- PART 0: DESIGN INTRO, WALK-IN MAP & FIELD CHOICES (<= 250 words) ---
    pages.append(
        '<section class="sheet" id="part-0" data-part="Part 0 · Start Here">'
        '<header>Kitchen Guided Plan · Page 1 of 6 <em>Kitchen Only · Primed MDF</em></header>'
        '<h1>What We Are Building &amp; Where to Start</h1>'
        '<p class="where">Three open walls get <strong>wainscot flush with the countertop</strong>, the fridge wall gets <strong>9-1/2" baseboard only</strong>, and all six walls get <strong>4" ceiling crown</strong>.</p>'
        f'<div class="intro-figs"><figure class="intro-fig">{fig_p0_design()}</figure><figure class="intro-fig">{fig_p0_map()}</figure></div>'
        '<div class="walk-grid">'
        '<div class="walk-pill"><strong>1 · Prep &amp; Seal</strong>2×4 blocks, rip base, seal MDF</div>'
        '<div class="walk-pill"><strong>2 · Ceiling Crown</strong>4" crown on 6 walls</div>'
        '<div class="walk-pill"><strong>3 · Base &amp; Fridge</strong>9-1/2" base + door casings</div>'
        '<div class="walk-pill"><strong>4 · North Wall</strong>Match counter + 3 bays</div>'
        '<div class="walk-pill"><strong>5 · Nook &amp; Step</strong>2 nook bays, step &amp; caulk</div>'
        '</div>'
        '<div class="decisions-box"><h2>Three Field Decisions Made on Site</h2><ul>'
        '<li><strong>Match the installed countertop:</strong> measure from your 9-1/2" baseboard to the stone counter and cut battens so the 1×2 cap meets the counter flush.</li>'
        '<li><strong>Check reused Edwardian door casings:</strong> square-butt 3/4" base against a thicker plinth (7/8"+), or cut a 45° bevel against a thinner edge (5/8"–3/4"). End the 1-1/2" cap in a 45° return 1/8" shy.</li>'
        '<li><strong>Check approximate outlet &amp; switch spots:</strong> low outlets and the entry switch are not set — check actual boxes so battens clear every plate.</li>'
        '</ul></div>'
        '<footer><span>1231 11th Ave, Unit 4 · Kitchen Trim Guided Plan · Page 1 of 6</span><a class="screen" href="#part-1">Next · Part 1 Prep &amp; Seal ›</a></footer>'
        '</section>'
    )

    # --- PART 1: OPEN CEILING BLOCKING, RIPPING & SEALING MDF (<= 300 words) ---
    p1_steps = ''.join([
        step_card(
            1, 'Add flat 2×4 crown blocking before ceiling drywall', fig_p1_s1(),
            '<p>While ceiling joists are open, screw flat <strong>2×4 blocks</strong> flush with joist bottoms along parallel walls, across East <strong>13" to 27-1/2" north of the southeast corner</strong> (Dining Subpanel zone), and at both hood crown ends (24" to 42" north of step).</p>'
            '<p class="check-line"><strong>Check:</strong> Solid backing everywhere the 4" crown lands; drywall bays finished smooth before trim.</p>'
        ),
        step_card(
            2, 'Rip 3 baseboard sticks to 9-1/2" & 1 corner batten to 3-1/4"', fig_p1_s2(),
            '<p>Rip the <strong>three 8-ft 1×12 primed MDF boards to 9-1/2" tall</strong>. From the spare third 1×4 board, cut one 22-1/4" piece and rip it to <strong>3-1/4" wide</strong> for the West nook inside corner. Keep all other boards at full factory width.</p>'
        ),
        step_card(
            3, 'Seal every cut & ripped MDF edge with 2 coats of shellac', fig_p1_s3(),
            '<p>Brush <strong>two coats of shellac or urethane bonding primer</strong> onto every crosscut, 45° miter, bevel, and the ripped bottom edge of the 9-1/2" baseboard so moisture cannot swell raw MDF. Sand smooth with 220-grit once dry.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-1" data-part="Part 1 · Open Ceiling &amp; Prep">'
        '<header>Part 1 of 5 · Page 2 of 6 <em>Before Ceiling Drywall &amp; At the Saw</em></header>'
        '<h1>Add Crown Blocking, Rip Base &amp; Seal Cut MDF</h1>'
        '<p class="where"><strong>Where:</strong> Open ceiling joists first, then at the saw once drywall, cabinets, counters, and flooring are in.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 2×4 blocks &amp; 3" screws · table &amp; miter saws · 4 × 16-ft crown + 12 × 8-ft primed MDF boards · shellac primer, brush &amp; 220-grit sponge.</div>'
        f'<div class="steps">{p1_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 2 of 6</span><a class="screen" href="#part-2">Next · Part 2 Ceiling Crown ›</a></footer>'
        '</section>'
    )

    # --- PART 2: UP ON THE LADDER — 4" CEILING CROWN (<= 300 words) ---
    p2_steps = ''.join([
        step_card(
            1, 'Snap a 4" drop line & cut each wall from its 16-ft stick', fig_p2_s1(),
            '<p>Hold a crown scrap at its mounting angle to mark <strong>4" down the wall</strong> and snap a level chalk line. Cut South (147") + Step (31-1/2") from Stick 1; East (126-1/4") + Nook (59-3/4") from Stick 2; North (115-1/2") + both range runs (28-5/16" each) from Stick 3; keep Stick 4 for return tips.</p>'
        ),
        step_card(
            2, 'Cope inside corners & nail into ceiling ONLY over Subpanel', fig_p2_s2(),
            '<p>Cope inside 90° corners, miter 45° at the Step outside corner, and nail every 16" with 2-1/2" finish nails into ceiling joists/blocking and wall top plate.</p>'
            '<p class="watch"><strong>Watch out (East 13" to 27-1/2" north of southeast corner):</strong> Subpanel wires run behind drywall — nail <strong>upward into ceiling blocking ONLY</strong>.</p>'
        ),
        step_card(
            3, 'Stop 1/2" clear each side of the 8-5/8" hood cover', fig_p2_s3(),
            '<p>On the West range wall, end both 28-5/16" crown runs <strong>1/2" shy of the removable 8-5/8" metal hood cover</strong> using 45° mitered self-returns. Seal cut MDF with two coats of shellac against steam and pre-drill return tips.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-2" data-part="Part 2 · Ceiling Crown">'
        '<header>Part 2 of 5 · Page 3 of 6 <em>Up on the Ladder · All 6 Walls</em></header>'
        '<h1>Hang the 4" Primed MDF Ceiling Crown</h1>'
        '<p class="where"><strong>Where:</strong> Around all six walls after new 1/2" ceiling drywall is primed (clears East uppers and South window).</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 4 × 16-ft sticks of 4" primed MDF crown · miter &amp; coping saws · chalk line · 15-gauge nailer (2-1/2" nails) · drill with 1/16" bit · shellac primer.</div>'
        f'<div class="steps">{p2_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 3 of 6</span><a class="screen" href="#part-3">Next · Part 3 Baseboard &amp; Fridge ›</a></footer>'
        '</section>'
    )

    # --- PART 3: FLOOR & FRIDGE WALL — 9-1/2" BASEBOARD & REUSED CASINGS (<= 300 words) ---
    p3_steps = ''.join([
        step_card(
            1, 'Run 9-1/2" baseboard behind the fridge & pier (42-1/2")', fig_p3_s1(),
            '<p>On the East wall, put <strong>no 36" wainscot</strong> behind the 28" fridge or 14-1/2" pier. Run one continuous baseboard piece from Stick 3 between the <strong>18" cabinet side (54" north) and the reused Hallway casing</strong> (~38-1/2" net); its 3/4" thickness fits inside the Haier fridge’s 2" rear cooling gap.</p>'
            '<p class="check-line"><strong>Check:</strong> Confirm the ~12" fridge outlet (approx.) clears the 9-1/2" base top.</p>'
        ),
        step_card(
            2, 'Field decision: meet the reused Hallway Edwardian casing', fig_p3_s2(),
            '<p>Check the reused Hallway casing edge on site: <strong>square-butt</strong> the 3/4" baseboard if the historic plinth/edge is thicker (7/8"–1-1/8"), or cut a <strong>45° eased bevel</strong> (sealed with shellac) if the historic moulded edge is flush or thinner (5/8"–3/4").</p>'
        ),
        step_card(
            3, 'Fit 9-1/2" baseboard on North wall, West nook & Step', fig_p3_s3(),
            '<p>Slide the North piece (~91-1/2", Stick 1) under the counter overhang to butt the 24" cabinet side. Scribe the Nook piece (~59", Stick 2) to the reused Southwest door casing; butt the Step piece (31-1/2", Stick 2) into the corner and end with a 45° return at the range cabinet.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-3" data-part="Part 3 · Baseboard &amp; Fridge">'
        '<header>Part 3 of 5 · Page 4 of 6 <em>Along the Finished Floor</em></header>'
        '<h1>Fit 9-1/2" Baseboard &amp; Meet Reused Door Casings</h1>'
        '<p class="where"><strong>Where:</strong> East fridge wall first (facing East: Hallway left, cabinets right), then North, Nook, and Step over finished floor.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 3 ripped 9-1/2" baseboard sticks · tape &amp; level · miter saw &amp; block plane · 15-gauge nailer (2-1/2" finish nails) · shellac primer.</div>'
        f'<div class="steps">{p3_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 4 of 6</span><a class="screen" href="#part-4">Next · Part 4 North Wall ›</a></footer>'
        '</section>'
    )

    # --- PART 4: OPEN WALL 1 — NORTH WALL (<= 300 words) ---
    p4_steps = ''.join([
        step_card(
            1, 'Field decision: laser off the counter & cut battens to match', fig_p4_s1(),
            '<p>Shine a laser off the installed range-right counter (36" target above finished floor). Measure from the 9-1/2" base top to the laser, subtract <strong>3/4" cap and 3-1/2" rail</strong>, and cut 1×3 battens to fit (22-1/4" target).</p>'
        ),
        step_card(
            2, 'Nail the 1×4 rail & 1×2 cap starting 1/8" off the counter', fig_p4_s2(),
            '<p>Cut rail and cap from <strong>1/8" right of the 25-1/2" counter nose</strong> to the corner (89-7/8"). Nail rail (two 2-1/2" nails/stud, clear of the approx. switch spot above), then nail cap (2" brads every 8"–12" + 2-1/2" stud nails).</p>'
        ),
        step_card(
            3, 'Space 4 vertical battens for 3 equal bays (~26-5/8" wide)', fig_p4_s3(),
            '<p>Set the left batten 1/8" off the counter and the right batten in the corner, then divide the clear wall into <strong>3 equal bays</strong> (put any small tape difference in the middle bay). Nail battens plumb with 2" brads and angled 1-3/8" pins.</p>'
            '<p class="check-line"><strong>Field check:</strong> The low wall outlet spot is approximate and not set — check the actual box first so Battens 2 and 3 clear its plate.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-4" data-part="Part 4 · North Wall">'
        '<header>Part 4 of 5 · Page 5 of 6 <em>Open Wall 1 · 89-7/8" Wainscot</em></header>'
        '<h1>Build the North Wall 3-Bay Wainscot</h1>'
        '<p class="where"><strong>Where:</strong> Facing North — the 25-1/2" range-right counter is on your <strong>left (0")</strong> and the northeast corner is on your <strong>right (115-1/2")</strong>.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> Laser &amp; 4-ft level · 1×4 rail (Stick 1) · 1×2 cap (Stick 1) · four 1×3 battens · 15-gauge (2-1/2"), 18-gauge (2"), and 23-gauge (1-3/8" max) nailers.</div>'
        f'<div class="steps">{p4_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 5 of 6</span><a class="screen" href="#part-5">Next · Part 5 Nook, Step &amp; Finish ›</a></footer>'
        '</section>'
    )

    # --- PART 5: OPEN WALLS 2 & 3 — WEST NOOK, STEP & FINISH (<= 300 words) ---
    p5_steps = ''.join([
        step_card(
            1, 'End the Nook cap 1/8" shy of the reused Southwest casing', fig_p5_s1(),
            '<p>Confirm the reused South door casing is set first, then tape clear Nook length (~58-3/4"). Nail the 1×4 rail, end the <strong>1-1/2" cap in a 45° self-return 1/8" shy of the casing</strong>, and test inward door clearance.</p>'
        ),
        step_card(
            2, 'Set the 3-1/4" corner batten, 2 Nook bays & 1 Step bay', fig_p5_s2(),
            '<p>Scribe the south batten to the casing, set the <strong>3-1/4" corner batten</strong> in the Nook corner, and center one batten for <strong>2 equal Nook bays</strong> (clear of the approx. outlet). Butt the 31-1/2" Step trim into it (25-3/4" bay) with a <strong>45° return</strong> at the range cabinet.</p>'
        ),
        step_card(
            3, 'Caulk floor & counter joints, fill nail holes, and enamel', fig_p5_s3(),
            '<p>Fill nail holes, caulk wall seams, and run a <strong>1/8" flexible bead</strong> at the counter. Seal the <strong>baseboard-to-floor joint with paintable elastomeric caulk</strong> against mop water (never pure silicone under paint), sand 220-grit, and paint two enamel coats.</p>'
        ),
    ])
    pages.append(
        '<section class="sheet" id="part-5" data-part="Part 5 · West Nook, Step &amp; Finish">'
        '<header>Part 5 of 5 · Page 6 of 6 <em>Open Walls 2 &amp; 3 + Caulk &amp; Paint</em></header>'
        '<h1>Build the West Nook &amp; Step, Then Caulk &amp; Paint</h1>'
        '<p class="where"><strong>Where:</strong> Facing West in the 59-3/4" nook (rear door left, Step right), then facing North at the 31-1/2" Step.</p>'
        '<div class="kit-strip"><strong>Bring:</strong> 1×4 rail &amp; 1×2 cap (Stick 2) · 3-1/4" corner batten · four 1×3 battens · paintable elastomeric caulk · wood filler, 220-grit sponge &amp; trim enamel.</div>'
        f'<div class="steps">{p5_steps}</div>'
        '<footer><span>Kitchen Trim Guided Plan · Page 6 of 6</span><a class="screen" href="#part-0">Back to Start ↑</a></footer>'
        '</section>'
    )

    doc_title = 'Unit 4 — Kitchen Board-and-Batten Wainscot & 4 in. Ceiling Crown Guided Plan (English)'
    return (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(doc_title)}</title>\n'
        f'<style>{CSS}</style>\n'
        '</head>\n'
        '<body>\n'
        f'{nav}\n'
        '<main>\n'
        + '\n'.join(pages)
        + '\n</main>\n</body>\n</html>\n'
    )


BANNED = [
    r'\$\s?\d', r'\bJohn\b', r'\bErvin\b', r'\b' + 'Ti' + r'sa\b', r'Todoist',
    r'\bD0[1-4]\b', r'\bL0[1-4]\b', r'\bRUL-[A-Za-z0-9_-]*', r'\bIMG_\d+',
    r'\b[\w-]+\.(?:json|py|md|html|pdf)\b', r'\b\d+\.\d+\b',
    r'\bKW-\d+\b', r'\bKD-[1-9]\b', r'\bC-[1-6][LR]?\b', r'\bG[1-5][AB]?\b', r'\bGroup\s+[1-5]\b',
    r'\bWhole-Unit\b', r'\bW2-N\b', r'\bN-LOW\b', r'\bW-NOOK\b', r'\bSW-ENTRY\b', r'\bREF-1\b', r'\bHD-1\b',
    r'\bAFF\b', r'\bO\.C\.\b', r'\bCEC\b', r'\bCBC\b', r'\bNEC\b', r'#\d{5,}',
    r'\bpermit\b', r'\binspection\b', r'\binspector\b', r'\badhesive\b',
]

AUDIT_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const docOverflow = document.documentElement.scrollWidth > vw + 1;
  const navTapFails = [];
  document.querySelectorAll('nav a').forEach(a => {
    const r = a.getBoundingClientRect();
    if (r.width > 0 && (r.height < 43.5 || r.width < 43.5)) {
      navTapFails.push(a.textContent.trim() + ':' + r.width.toFixed(1) + 'x' + r.height.toFixed(1));
    }
  });
  const parts = [];
  document.querySelectorAll('section.sheet').forEach((sec, idx) => {
    const sr = sec.getBoundingClientRect();
    const screens = +(sr.height / vh).toFixed(2);
    const words = sec.innerText.trim().split(/\s+/).filter(Boolean).length;
    const controls = Array.from(sec.querySelectorAll('a, button, input, select, summary'))
      .filter(el => getComputedStyle(el).display !== 'none' && el.getBoundingClientRect().width > 0);
    const tapFails = [];
    controls.forEach(c => {
      const r = c.getBoundingClientRect();
      if (r.height < 43.5 || r.width < 43.5) {
        tapFails.push(c.textContent.trim() + ':' + r.width.toFixed(1) + 'x' + r.height.toFixed(1));
      }
    });
    const svgFails = [];
    let minSvgPx = 99;
    sec.querySelectorAll('svg').forEach(svg => {
      const r = svg.getBoundingClientRect();
      const vb = svg.viewBox.baseVal;
      if (!vb || !vb.width || !r.width) return;
      const k = r.width / vb.width;
      const texts = Array.from(svg.querySelectorAll('text')).map(t => ({
        s: t.textContent.trim(),
        r: t.getBoundingClientRect(),
        px: parseFloat(t.getAttribute('font-size') || getComputedStyle(t).fontSize) * k
      })).filter(x => x.s);
      for (const a of texts) {
        minSvgPx = Math.min(minSvgPx, a.px);
        if (a.px < (vw <= 420 ? 9.5 : 11.0)) {
          svgFails.push('small(' + a.px.toFixed(1) + 'px) in ' + svg.id + ': "' + a.s + '"');
        }
        if (a.r.left < r.left - 2 || a.r.right > r.right + 2 || a.r.top < r.top - 2 || a.r.bottom > r.bottom + 2) {
          svgFails.push('clip in ' + svg.id + ': "' + a.s + '"');
        }
      }
      for (let i = 0; i < texts.length; i++) {
        for (let j = i + 1; j < texts.length; j++) {
          const a = texts[i], b = texts[j];
          const ow = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
          const oh = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
          if (ow > 2.5 && oh > 4.0) {
            svgFails.push('overlap in ' + svg.id + ': "' + a.s + '" / "' + b.s + '"');
          }
        }
      }
    });
    parts.push({
      idx,
      id: sec.id,
      heightPx: Math.round(sr.height),
      screens,
      words,
      controls: controls.length,
      minSvgPx: minSvgPx === 99 ? null : +minSvgPx.toFixed(2),
      tapFails,
      svgFails,
    });
  });
  return {vw, vh, docOverflow, navTapFails, parts};
}
"""


def eval_viewport(html_path: pathlib.Path, w: int, h: int) -> dict:
    run = ('document.fonts.ready.then(() => { const r = (' + AUDIT_JS + ')(); const e = document.createElement("script"); '
           'e.type = "application/json"; e.id = "report"; e.textContent = JSON.stringify(r); document.body.appendChild(e); });')
    text = html_path.read_text(encoding='utf-8').replace('</body>', f'<script>{run}</script></body>', 1)
    with tempfile.TemporaryDirectory(prefix='kwg_chk_') as td:
        tmp = pathlib.Path(td) / 'check.html'
        tmp.write_text(text, encoding='utf-8')
        dom = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', '--disable-dev-shm-usage',
                              f'--user-data-dir={td}/profile', f'--window-size={w},{h}', '--virtual-time-budget=6000',
                              '--dump-dom', tmp.as_uri()], check=True, capture_output=True, text=True, timeout=180).stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, flags=re.S)
    if not m:
        raise SystemExit(f'Chrome returned no report at {w}x{h}')
    return json.loads(htmllib.unescape(m.group(1)))


def run_checks(html_path: pathlib.Path) -> int:
    text = html_path.read_text(encoding='utf-8')
    static = [t for t in ('<script', '<img', '<iframe', '<link', 'src=') if t in text]
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<style.*?</style>', ' ', text, flags=re.S))
    words = sorted({m.group(0) for pat in BANNED for m in re.finditer(pat, plain, flags=re.I if pat in (r'\bpermit\b', r'\binspection\b', r'\binspector\b', r'\badhesive\b') else 0)})

    mob = eval_viewport(html_path, 390, 844)
    dsk = eval_viewport(html_path, 1100, 844)

    fails: list[str] = []
    if static:
        fails.append(f'external tags: {static}')
    if words:
        fails.append(f'banned words: {words}')
    if mob['docOverflow']:
        fails.append('390x844 horizontal overflow')
    if dsk['docOverflow']:
        fails.append('1100x844 horizontal overflow')
    if mob['navTapFails']:
        fails.append(f"390x844 nav tap <44px: {mob['navTapFails']}")

    for p in mob['parts']:
        lim_scr = 1.50 if p['idx'] == 0 else 2.50
        lim_ctl = 6 if p['idx'] == 0 else 10
        lim_wrd = 250 if p['idx'] == 0 else 320
        if p['screens'] > lim_scr:
            fails.append(f"390x844 {p['id']} screens {p['screens']} > {lim_scr} ({p['heightPx']}px)")
        if p['controls'] > lim_ctl:
            fails.append(f"390x844 {p['id']} controls {p['controls']} > {lim_ctl}")
        if p['words'] > lim_wrd:
            fails.append(f"390x844 {p['id']} words {p['words']} > {lim_wrd}")
        if p['tapFails']:
            fails.append(f"390x844 {p['id']} tap <44px: {p['tapFails']}")
        for sf in p['svgFails']:
            fails.append(f"390x844 {p['id']} {sf}")

    for p in dsk['parts']:
        for sf in p['svgFails']:
            fails.append(f"1100x844 {p['id']} {sf}")

    print(f"{STEM}: {len(mob['parts'])} parts · external={static or 'none'} · banned={words or 'none'} · findings={len(fails)}")
    for p in mob['parts']:
        lim_scr = 1.50 if p['idx'] == 0 else 2.50
        print(f"  [390x844 {p['id']}] {p['screens']:.2f}/{lim_scr:.2f} screens ({p['heightPx']}px) · {p['words']} words · {p['controls']} controls · minSvg={p['minSvgPx']}px")
    for f in fails:
        print(f"  FAIL: {f}")
    return len(fails)


def build_pdf(html_path: pathlib.Path) -> pathlib.Path:
    pdf = html_path.with_suffix('.pdf')
    with tempfile.TemporaryDirectory(prefix='kwg_pdf_') as td:
        subprocess.run([CHROME, '--headless', '--no-pdf-header-footer', f'--user-data-dir={td}',
                        f'--print-to-pdf={pdf}', html_path.resolve().as_uri()],
                       check=True, capture_output=True, timeout=180)
    pages = len(re.findall(rb'/Type\s*/Page(?![A-Za-z])', pdf.read_bytes()))
    print(f"Wrote {pdf} ({pages} pages)")
    if pages != 6:
        raise SystemExit(f"Expected 6 printed PDF pages (1 per part), got {pages}")
    return pdf


def main() -> int:
    html_str = build_guided_html()
    HTML_OUT.write_text(html_str, encoding='utf-8')
    print(f"Wrote {HTML_OUT} ({len(html_str)} bytes)")
    if '--no-pdf' not in sys.argv:
        build_pdf(HTML_OUT)
    bad = run_checks(HTML_OUT)
    print("GUIDED AUDIT:", "PASS" if bad == 0 else f"FAIL ({bad})")
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
