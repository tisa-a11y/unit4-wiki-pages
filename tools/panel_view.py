#!/usr/bin/env python3
"""The one Dining Subpanel panel view.

Source of truth: content/data/whole-unit-electrical-master-data.json
  - subpanel_schedule_20_spaces                 the one panel schedule (20 spaces)
  - key_landmarks_in.dining_subpanel.panel_view  entries, holds, decision notes, sources

    python3 tools/panel_view.py build   # redraw every panel view from the schedule
    python3 tools/panel_view.py check   # exit 1 if any panel view in the repo disagrees with the schedule

To change the panel: edit the data file, run build, run check, then re-render the PDFs
(.field-review/panel-view-r1/render.py). Never edit text between PANEL-VIEW markers by hand.
"""
import html
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'content/data/whole-unit-electrical-master-data.json'
DOCS = ROOT / 'documents/electrical'
MASTER = {'en': DOCS / '2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html',
          'es': DOCS / '2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html'}
DINING = {'en': DOCS / '2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html',
          'es': DOCS / '2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.html'}
SVG_DIR = DOCS / 'panel-view'
GUIDE_JS = [ROOT / 'plans/whole-unit-electrical/whole-unit-elec-guide.js',
            ROOT / 'plans/dining-subpanel/whole-unit-elec-guide.js']
STATUSES = ['SETTLED', 'PROPOSED', 'OPEN', 'SPARE', 'BY OTHERS (NEXT)']
FONT = 'Arial, Helvetica, sans-serif'
MIN_FONT = 12.5          # SVG units; 540-unit drawings print at 8.3 pt in a half-sheet column
W = 540

# ---------------------------------------------------------------- strings
S = {
 'status': {'SETTLED': ('SETTLED', 'DEFINIDO'), 'PROPOSED': ('PROPOSED', 'PROPUESTO'), 'OPEN': ('OPEN', 'ABIERTO'),
            'SPARE': ('SPARE', 'RESERVA'), 'BY OTHERS (NEXT)': ('BY NEXT', 'POR NEXT'), 'HOLD': ('HOLD', 'PAUSA')},
 'status_long': {'SETTLED': ('', ''), 'PROPOSED': ('not decided yet', 'sin decidir'),
                 'OPEN': ('open question', 'pregunta abierta'), 'SPARE': ('empty space', 'espacio vacío'),
                 'BY OTHERS (NEXT)': ('by others: NEXT, the heating contractor', 'por otros: NEXT (calefacción)'),
                 'HOLD': ('do not install yet', 'no instalar todavía')},
 'front_title': ('Dining Subpanel: breaker spaces', 'Subtablero del Comedor: espacios'),
 'front_sub': ('Seen from the dining room. Your left is south.', 'Visto desde el comedor. Tu izquierda es el sur.'),
 'lugs1': ('Main lugs, 80 A feeder', 'Zapatas, alimentador 80 A'),
 'lugs2': ('FEEDER ON HOLD', 'ALIMENTADOR EN PAUSA'),
 'bars1': ('Neutral bar · Ground bar', 'Barra neutros · Barra tierras'),
 'bars2': ('place not confirmed', 'lugar sin confirmar'),
 'front_note': ('Space numbers and bar positions: from manufacturer catalog, confirm against the installed can. '
                'Not to scale. Catalog can size: 14.31 in wide, 21 in high.',
                'Números de espacio y lugar de las barras: del catálogo del fabricante, confirmar con el gabinete instalado. '
                'Sin escala. Gabinete según catálogo: 14.31 por 21 pulg.'),
 'spare_spec': ('no breaker, no cable', 'sin interruptor ni cable'),
 'ko_title': ('Where each cable enters the can', 'Por dónde entra cada cable al gabinete'),
 'ko_sub': ('PROPOSED pairing and order only. Real knockout count, size and position: UNKNOWN until the can is photographed.',
            'Solo se PROPONEN parejas y orden. Orificios reales (número, tamaño, posición): DESCONOCIDOS hasta fotografiar el gabinete.'),
 'left': ('your left (south)', 'tu izquierda (sur)'), 'right': ('your right (north)', 'tu derecha (norte)'),
 'top_of_can': ('top of the can', 'parte superior'), 'bottom_of_can': ('bottom', 'parte inferior'),
 'feeder_q': ('feeder ON HOLD: side not chosen', 'alimentador EN PAUSA: lado sin definir'),
 'fit_rule': ('Each entry is one snap-in connector, 1/2 in or 3/4 in, holding one or two cables: per listing, confirm.',
              'Cada entrada: conector a presión de 1/2 o 3/4 pulg., uno o dos cables según su listado.'),
 'to': ('to', 'hacia'), 'one_cable': ('1 cable', '1 cable'), 'two_cables': ('2 cables', '2 cables'),
 'fit_short': ('fitting per listing, confirm', 'conector según listado, confirmar'),
 'owner_row': ('owner row', 'renglón de la dueña'),
 'reserved': ('Spares {spares}: no cable and no knockout. Leave every other knockout closed.',
              'Reservas {spares}: sin cable ni orificio. Dejar cerrados todos los demás orificios.'),
 'th': (['Space', 'Circuit', 'Amps', 'Breaker', 'Cable', 'Status', 'Enters by (proposed)', 'Where the cable goes next'],
        ['Esp.', 'Circuito', 'Amp.', 'Interruptor', 'Cable', 'Estado', 'Entra por (propuesto)', 'A dónde va el cable después']),
 'proposed_paren': ('proposed', 'propuesto'),
 'find': ('{name}: space {n}, {side} column, row {row} from the top. {entry}',
          '{name}: espacio {n}, columna {side}, fila {row} desde arriba. {entry}'),
 'find_entry': ('Cable entry {e} (proposed).', 'Entrada de cable {e} (propuesta).'),
 'find_none': ('No cable.', 'Sin cable.'),
 'side_l': ('left', 'izquierda'), 'side_r': ('right', 'derecha'),
 'count_line': ('{circuits} circuits ({settled} settled, {next} by NEXT, {proposed} proposed) and {spares} spares ({spare_list})',
                '{circuits} circuitos ({settled} definidos, {next} por NEXT, {proposed} propuesto) y {spares} reservas ({spare_list})'),
 'catalog_tag': ('From manufacturer catalog, confirm against the installed can', 'Del catálogo del fabricante, confirmar con el gabinete instalado'),
 'owner_dec6': ('owner, Dec 6', 'dueña, 6 dic.'),
 'swipe': ('Swipe sideways to see each whole drawing.', 'Desliza hacia los lados para ver cada dibujo completo.'),
 'legend_title': ('How to read the status', 'Cómo leer el estado'),
}


def t(key, lang, **kw):
    v = S[key]
    s = v[0] if lang == 'en' else v[1]
    return s.format(**kw) if kw else s


# ---------------------------------------------------------------- data
def load():
    d = json.loads(DATA.read_text(encoding='utf-8'))
    rows = d['subpanel_schedule_20_spaces']
    pv = d['key_landmarks_in']['dining_subpanel']['panel_view']
    return d, rows, pv


def validate(rows, pv):
    errs = []
    if [r.get('space') for r in rows] != list(range(1, 21)):
        errs.append('schedule must list spaces 1 to 20 in order')
    entry_ids = {e['id'] for e in pv['entries']}
    for r in rows:
        n = r.get('space')
        if r.get('status') not in STATUSES:
            errs.append(f'space {n}: status {r.get("status")!r} is not one of {STATUSES}')
        for k in ('name', 'short_label', 'panel_label', 'breaker_plain', 'goes_next'):
            v = r.get(k)
            if not (isinstance(v, dict) and v.get('en') and v.get('es')):
                errs.append(f'space {n}: missing {k}.en/.es')
        if not r.get('status_basis'):
            errs.append(f'space {n}: missing status_basis')
        if r.get('status') == 'SPARE':
            if r.get('knockout'):
                errs.append(f'space {n}: a spare has no knockout')
        else:
            if r.get('knockout') not in entry_ids:
                errs.append(f'space {n}: knockout {r.get("knockout")!r} is not an entry in panel_view.entries')
            if not r.get('amps'):
                errs.append(f'space {n}: missing amps')
    for e in pv['entries']:
        if len(e['spaces']) > pv['entry_rules']['max_cables_per_fitting']:
            errs.append(f'entry {e["id"]}: more than {pv["entry_rules"]["max_cables_per_fitting"]} cables')
        for n in e['spaces']:
            if rows[n - 1].get('knockout') != e['id']:
                errs.append(f'entry {e["id"]} lists space {n} but the schedule row says {rows[n - 1].get("knockout")!r}')
    for r in rows:
        if r.get('knockout'):
            e = next((e for e in pv['entries'] if e['id'] == r['knockout']), None)
            if e and r['space'] not in e['spaces']:
                errs.append(f'space {r["space"]} names entry {e["id"]} but that entry does not list it')
    # owner-ruled facts that must not drift (row ids are in each status_basis)
    facts = [(9, 'lighting', 'RUL-20261204-13'), (12, 'alarm', 'RUL-20261204-14'), (16, 'attic service receptacle', 'RUL-20261204-14'),
             (13, 'bathroom', None), (14, 'laundry', 'RUL-20261204-13'), (15, 'furnace', None)]
    for n, word, row in facts:
        if word not in rows[n - 1]['name']['en'].lower():
            errs.append(f'space {n}: name must say {word!r} (owner ruling)')
        if row and row not in rows[n - 1].get('status_basis', ''):
            errs.append(f'space {n}: status_basis must cite {row}')
    if rows[17]['status'] != 'SPARE':
        errs.append('space 18 must be a spare (RUL-20261204-25: never three room-receptacle circuits)')
    return errs


def counts(rows, lang='en'):
    by = lambda s: [r['space'] for r in rows if r['status'] == s]
    spares = by('SPARE')
    c = dict(settled=len(by('SETTLED')), next=len(by('BY OTHERS (NEXT)')), proposed=len(by('PROPOSED')), open=len(by('OPEN')),
             spares=len(spares), spare_list=', '.join(map(str, spares)))
    c['circuits'] = 20 - c['spares']
    return c


# ---------------------------------------------------------------- text measuring (Arial metrics, 1/1000 em)
_AW = {' ': 278, '!': 278, '"': 355, '#': 556, '%': 889, '&': 667, "'": 191, '(': 333, ')': 333, '*': 389, '+': 584, ',': 278, '-': 333,
       '.': 278, '/': 278, ':': 278, ';': 278, '<': 584, '=': 584, '>': 584, '?': 556, '@': 1015, '·': 333, '–': 556, '—': 1000, '¿': 611, '¡': 333,
       'A': 667, 'B': 667, 'C': 722, 'D': 722, 'E': 667, 'F': 611, 'G': 778, 'H': 722, 'I': 278, 'J': 500, 'K': 667, 'L': 556, 'M': 833,
       'N': 722, 'O': 778, 'P': 667, 'Q': 778, 'R': 722, 'S': 667, 'T': 611, 'U': 722, 'V': 667, 'W': 944, 'X': 667, 'Y': 667, 'Z': 611,
       'a': 556, 'b': 556, 'c': 500, 'd': 556, 'e': 556, 'f': 278, 'g': 556, 'h': 556, 'i': 222, 'j': 222, 'k': 500, 'l': 222, 'm': 833,
       'n': 556, 'o': 556, 'p': 556, 'q': 556, 'r': 333, 's': 500, 't': 278, 'u': 556, 'v': 500, 'w': 722, 'x': 500, 'y': 500, 'z': 500}
for _d in '0123456789':
    _AW[_d] = 556


def text_w(s, size, bold=False):
    tot = 0
    for ch in s:
        base = unicodedata.normalize('NFD', ch)[0]
        tot += _AW.get(ch, _AW.get(base, 600))
    return tot * size / 1000.0 * (1.10 if bold else 1.03)


def wrap(s, width, size, bold=False):
    out, cur = [], ''
    for word in s.split():
        trial = (cur + ' ' + word).strip()
        if cur and text_w(trial, size, bold) > width:
            out.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        out.append(cur)
    for ln in out:
        if text_w(ln, size, bold) > width:
            raise SystemExit(f'panel_view: text does not fit its box ({width} units at {size}): {ln!r}')
    return out


def esc(s):
    return html.escape(str(s), quote=True)


def T(x, y, s, size=MIN_FONT, bold=False, anchor='start', fill='#14201c', italic=False):
    assert size >= MIN_FONT, f'font below minimum: {size} for {s!r}'
    a = f' text-anchor="{anchor}"' if anchor != 'start' else ''
    b = ' font-weight="700"' if bold else ''
    i = ' font-style="italic"' if italic else ''
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}"{b}{i}{a} fill="{fill}">{esc(s)}</text>'


def defs():
    return ('<defs><pattern id="pv-hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="7" height="7" fill="#ffffff"/><line x1="0" y1="0" x2="0" y2="7" stroke="#8a6d1f" stroke-width="2.2"/></pattern></defs>')


def status_box(x, y, w, h, status):
    """One status = one line style / fill (never colour alone); the word is drawn by the caller."""
    if status == 'SETTLED':
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="#ffffff" stroke="#14201c" stroke-width="2.4"/>'
    if status == 'PROPOSED':
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="url(#pv-hatch)" stroke="#6b4e00" stroke-width="2.2" stroke-dasharray="7 4"/>'
    if status == 'OPEN':
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="#ffffff" stroke="#8a1c1c" stroke-width="2.6" stroke-dasharray="2 3"/>'
    if status == 'SPARE':
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="none" stroke="#6b7672" stroke-width="1.1" stroke-dasharray="3 3"/>'
    if status == 'BY OTHERS (NEXT)':
        return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="#ffffff" stroke="#1f3f6b" stroke-width="1.6"/>'
                f'<rect x="{x + 3.5:g}" y="{y + 3.5:g}" width="{w - 7:g}" height="{h - 7:g}" rx="2" fill="none" stroke="#1f3f6b" stroke-width="1.6"/>')
    if status == 'HOLD':
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="3" fill="#fff4d6" stroke="#8a1c1c" stroke-width="2.4" stroke-dasharray="9 3 2 3"/>'
    raise ValueError(status)


def white_plate(x, y, w, h):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="#ffffff" fill-opacity="0.92"/>'


def svg_open(h, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h:g}" role="img" aria-label="{esc(label)}" '
            f'font-family="{FONT}" preserveAspectRatio="xMidYMin meet">{defs()}<rect x="0" y="0" width="{W}" height="{h:g}" fill="#ffffff"/>')


def spec_line(r, lang):
    if r['status'] == 'SPARE':
        return t('spare_spec', lang)
    amps = r.get('amps_text', {}).get(lang) or str(r['amps'])
    return f"{amps} A · {r['breaker_short'][lang]} · {r['cable_short']}"


# ---------------------------------------------------------------- drawing 1: the front of the panel
def svg_front(rows, pv, lang):
    BW, BUS, PAD = 90, 12, 5
    can_w = BW * 2 + BUS + PAD * 2
    cx0 = (W - can_w) / 2
    lx, rx = cx0 + PAD, cx0 + PAD + BW + BUS
    lab_w = cx0 - 14
    ROW_H, BH = 51, 45
    top = 38
    lug_y, lug_h = top + 4, 38
    rows_y = lug_y + lug_h + 4
    bars_y = rows_y + ROW_H * 10
    can_bottom = bars_y + 36
    o = []
    o.append(T(W / 2, 15, t('front_title', lang), 15, True, 'middle'))
    o.append(T(W / 2, 31, t('front_sub', lang), MIN_FONT, False, 'middle'))
    o.append(f'<rect x="{cx0:g}" y="{top}" width="{can_w:g}" height="{can_bottom - top:g}" rx="5" fill="#eef1ee" stroke="#14201c" stroke-width="2.6"/>')
    o.append(status_box(cx0 + PAD, lug_y, can_w - PAD * 2, lug_h, 'HOLD'))
    o.append(T(W / 2, lug_y + 15.5, t('lugs1', lang), MIN_FONT, True, 'middle'))
    o.append(T(W / 2, lug_y + 30.5, t('lugs2', lang), MIN_FONT, True, 'middle', '#8a1c1c'))
    last_bottom = {True: 0.0, False: 0.0}
    o.append(f'<rect x="{lx + BW + 3:g}" y="{rows_y:g}" width="{BUS - 6:g}" height="{ROW_H * 10 - 6:g}" fill="#9aa5a0"/>')
    for r in rows:
        n = r['space']
        i = (n - 1) // 2
        left = n % 2 == 1
        y = rows_y + i * ROW_H
        bx = lx if left else rx
        o.append(f'<g data-panel-space="{n}" data-panel-status="{esc(r["status"])}">')
        o.append(status_box(bx, y, BW, BH, r['status']))
        if r['status'] == 'PROPOSED':
            o.append(white_plate(bx + 5, y + 4, BW - 10, BH - 8))
        fill = '#59635f' if r['status'] == 'SPARE' else '#14201c'
        o.append(T(bx + BW / 2, y + 21, str(n), 19, True, 'middle', fill))
        tag = S['status'][r['status']][0 if lang == 'en' else 1]
        assert text_w(tag, MIN_FONT, True) <= BW - 3, tag
        o.append(T(bx + BW / 2, y + 38.5, tag, MIN_FONT, True, 'middle', fill))
        lines = [(ln, True) for ln in wrap(r['panel_label'][lang], lab_w, MIN_FONT, True)]
        lines += [(ln, False) for ln in wrap(spec_line(r, lang), lab_w, MIN_FONT)]
        if len(lines) > 4:
            raise SystemExit(f'panel_view: label for space {n} ({lang}) needs {len(lines)} lines; shorten panel_label')
        lh = 13.2
        ty = y + (BH - lh * len(lines)) / 2 + 10.4
        if ty - 10.4 < last_bottom[left] - 0.2:
            raise SystemExit(f'panel_view: label for space {n} ({lang}) runs into the label above it; shorten panel_label')
        last_bottom[left] = ty - 10.4 + lh * len(lines)
        for k, (ln, bold) in enumerate(lines):
            if left:
                o.append(T(cx0 - 7, ty + k * lh, ln, MIN_FONT, bold, 'end', fill))
            else:
                o.append(T(cx0 + can_w + 7, ty + k * lh, ln, MIN_FONT, bold, 'start', fill))
        o.append('</g>')
    o.append(f'<rect x="{cx0 + PAD:g}" y="{bars_y:g}" width="{can_w - PAD * 2:g}" height="31" rx="3" fill="#ffffff" stroke="#59635f" stroke-width="1.3" stroke-dasharray="5 3"/>')
    o.append(T(W / 2, bars_y + 13, t('bars1', lang), MIN_FONT, True, 'middle'))
    o.append(T(W / 2, bars_y + 26.5, t('bars2', lang), MIN_FONT, False, 'middle'))
    y = can_bottom + 15
    for ln in wrap(t('front_note', lang), W - 8, MIN_FONT):
        o.append(T(4, y, ln, MIN_FONT, False, 'start', '#3b4541', True))
        y += 13.6
    h = y - 6
    return svg_open(h, t('front_title', lang)) + ''.join(o) + '</svg>', h


# ---------------------------------------------------------------- drawing 2: where each cable enters
def entry_names(e, rows, lang):
    return ' + '.join(f"{rows[n - 1]['short_label'][lang]} ({n})" for n in e['spaces'])


def svg_entries(rows, pv, lang):
    o = []
    o.append(T(W / 2, 15, t('ko_title', lang), 15, True, 'middle'))
    y = 31
    for ln in wrap(t('ko_sub', lang), W - 8, MIN_FONT, True):
        o.append(T(W / 2, y, ln, MIN_FONT, True, 'middle', '#6b4e00'))
        y += 13.6
    # locator: the can with numbered entries along the top edge
    top_entries = sorted([e for e in pv['entries'] if e['face'] == 'top'], key=lambda e: e['order'])
    bx0, bx1 = 150, 390
    by0 = y + 22
    by1 = by0 + 46
    o.append(f'<rect x="{bx0}" y="{by0:g}" width="{bx1 - bx0}" height="{by1 - by0:g}" rx="4" fill="#eef1ee" stroke="#14201c" stroke-width="2.2"/>')
    step = (bx1 - bx0) / len(top_entries)
    for k, e in enumerate(top_entries):
        x = bx0 + step * (k + 0.5)
        st = 'HOLD' if e['status'] == 'HOLD' else 'PROPOSED'
        dash = '2 2' if st == 'PROPOSED' else '5 2 1 2'
        col = '#6b4e00' if st == 'PROPOSED' else '#8a1c1c'
        o.append(f'<circle cx="{x:g}" cy="{by0:g}" r="8" fill="#ffffff" stroke="{col}" stroke-width="2" stroke-dasharray="{dash}"/>')
        o.append(T(x, by0 - 11, str(e['order']), MIN_FONT, True, 'middle'))
    o.append(f'<circle cx="{(bx0 + bx1) / 2:g}" cy="{by1:g}" r="8" fill="#ffffff" stroke="#6b4e00" stroke-width="2" stroke-dasharray="2 2"/>')
    o.append(T((bx0 + bx1) / 2, by0 + 20, t('top_of_can', lang), MIN_FONT, False, 'middle'))
    o.append(T((bx0 + bx1) / 2, by1 - 11, t('bottom_of_can', lang), MIN_FONT, False, 'middle'))
    o.append(T(bx0 - 8, by0 + 14, t('left', lang), MIN_FONT, True, 'end'))
    o.append(T(bx1 + 8, by0 + 14, t('right', lang), MIN_FONT, True, 'start'))
    for xq, anchor in ((bx0, 'end'), (bx1, 'start')):
        o.append(f'<path d="M{xq - 7:g} {by1 - 12:g} l7 -7 l7 7 l-7 7 z" fill="#fff4d6" stroke="#8a1c1c" stroke-width="1.6" data-panel-entry="SIDE-FEEDER"/>')
    fq = wrap(t('feeder_q', lang), bx0 - 20, MIN_FONT)
    for k, ln in enumerate(fq):
        o.append(T(bx0 - 12, by1 - 8 + k * 13.4 - (len(fq) - 1) * 6, ln, MIN_FONT, False, 'end', '#8a1c1c'))
        o.append(T(bx1 + 12, by1 - 8 + k * 13.4 - (len(fq) - 1) * 6, ln, MIN_FONT, False, 'start', '#8a1c1c'))
    y = by1 + 24
    GX, TX = 44, 92
    TW = W - TX - 4
    lh = 13.8

    def row(e, lines, tag_status):
        nonlocal y
        hgt = max(len(lines) * lh + 6, 34)
        o.append(f'<g data-panel-entry="{esc(e["id"])}">')
        o.append(f'<line x1="2" y1="{y - 4:g}" x2="{W - 2}" y2="{y - 4:g}" stroke="#c6cfca" stroke-width="1"/>')
        col = '#6b4e00' if tag_status == 'PROPOSED' else '#8a1c1c'
        dash = '3 2' if tag_status == 'PROPOSED' else '6 2 1 2'
        if e.get('kind') == 'spare_raceway':
            o.append(f'<circle cx="{GX}" cy="{y + 8:g}" r="9" fill="#fff4d6" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash}"/>')
            o.append(f'<circle cx="{GX}" cy="{y + 8:g}" r="4.5" fill="none" stroke="{col}" stroke-width="1.4"/>')
        elif e.get('kind') == 'feeder':
            o.append(f'<path d="M{GX - 11} {y + 9:g} l11 -11 l11 11 l-11 11 z" fill="#fff4d6" stroke="{col}" stroke-width="2.2"/>')
        else:
            o.append(f'<circle cx="{GX}" cy="{y + 8:g}" r="9" fill="#ffffff" stroke="{col}" stroke-width="2.2" stroke-dasharray="{dash}"/>')
            n = len(e['spaces'])
            for k in range(n):
                dx = 0 if n == 1 else (-3.8 if k == 0 else 3.8)
                o.append(f'<circle cx="{GX + dx:g}" cy="{y + 8:g}" r="2.7" fill="#14201c"/>')
        tag = S['status'][tag_status][0 if lang == 'en' else 1]
        o.append(T(GX, y + 30.5, tag, MIN_FONT, True, 'middle', col))
        for k, (ln, bold, fill) in enumerate(lines):
            o.append(T(TX, y + 10.5 + k * lh, ln, MIN_FONT, bold, 'start', fill))
        o.append('</g>')
        y += hgt + 3

    ink, red = '#14201c', '#8a1c1c'
    for e in sorted(pv['entries'], key=lambda e: ({'top': 0, 'bottom': 1, 'side': 2}[e['face']], e['order'])):
        cn = e['crew_name'][lang]
        if e.get('kind') == 'spare_raceway':
            lines = [(ln, True, ink) for ln in wrap(f"{cn}: {e['label'][lang]}", TW, MIN_FONT, True)]
            lines += [(ln, False, red) for ln in wrap(e['sheet_line'][lang], TW, MIN_FONT)]
            lines += [(ln, False, ink) for ln in wrap(e['size_fallback'][lang], TW, MIN_FONT)]
            lines += [(ln, False, ink) for ln in wrap(f"{e['method_fact'][lang]} [{e['owner_row'].split(';')[0]}]", TW, MIN_FONT)]
            row(e, lines, e['status'])
        elif e.get('kind') == 'feeder':
            continue      # the feeder is not a branch cable: it is on the front view, the locator above and the holds list
        else:
            lines = [(ln, True, ink) for ln in wrap(f"{cn}: {entry_names(e, rows, lang)}", TW, MIN_FONT, True)]
            nc = t('two_cables', lang) if len(e['spaces']) == 2 else t('one_cable', lang)
            lines += [(ln, False, ink) for ln in wrap(f"{t('to', lang)} {e['toward'][lang]} · {nc}", TW, MIN_FONT)]
            if e.get('field_rule'):
                lines += [(ln, False, red) for ln in wrap(e['field_rule'][lang], TW, MIN_FONT)]
            row(e, lines, 'PROPOSED')
    o.append(f'<line x1="2" y1="{y - 4:g}" x2="{W - 2}" y2="{y - 4:g}" stroke="#c6cfca" stroke-width="1"/>')
    y += 9
    c = counts(rows)
    for para in (t('reserved', lang, spares=c['spare_list']), t('fit_rule', lang), pv['home_run_build_note'][lang]):
        for ln in wrap(para, W - 8, MIN_FONT):
            o.append(T(4, y, ln, MIN_FONT, False, 'start', '#3b4541', True))
            y += 13.6
        y += 2
    h = y - 8
    return svg_open(h, t('ko_title', lang)) + ''.join(o) + '</svg>', h


# ---------------------------------------------------------------- HTML blocks
def legend_html(rows, lang):
    used = {r['status'] for r in rows}
    items = []
    for st in [x for x in STATUSES if x in used] + ['HOLD']:
        sw = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 20" width="34" height="20" aria-hidden="true" style="width:34px;height:20px;flex:none;display:inline-block">'
              f'{defs().replace("pv-hatch", "pv-hatch-l")}{status_box(2, 2, 30, 16, st).replace("pv-hatch", "pv-hatch-l")}</svg>')
        word = S['status'][st][0 if lang == 'en' else 1]
        longw = S['status_long'][st][0 if lang == 'en' else 1]
        items.append(f'<span style="display:inline-flex;align-items:center;gap:4px;white-space:nowrap">{sw}<b>{esc(word)}</b>' + (f'&nbsp;{esc(longw)}' if longw else '') + '</span>')
    return f'<div class="pv-legend" role="note" aria-label="{esc(t("legend_title", lang))}">' + ''.join(items) + '</div>'


def drawings_html(rows, pv, lang):
    f, _ = svg_front(rows, pv, lang)
    k, _ = svg_entries(rows, pv, lang)
    return (f'<p class="pv-swipe">{esc(t("swipe", lang))}</p>' + '<div class="panel-front-map pv-grid">' + f'<div class="pv-cell">{f}</div><div class="pv-cell">{k}</div>' + '</div>' + legend_html(rows, lang))


def cable_text(r, lang):
    """Jacket colour in the reader's language; the cable type itself is not translated."""
    c = r['cable']
    if lang == 'es':
        c = c.replace('(yellow)', '(amarillo)').replace('(white)', '(blanco)')
    return c


def status_cell(st, lang):
    word = S['status'][st][0 if lang == 'en' else 1]
    sw = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 22 14" width="22" height="14" aria-hidden="true" style="width:22px;height:14px;vertical-align:-2px;display:inline-block">'
          f'{defs().replace("pv-hatch", "pv-hatch-t")}{status_box(1.5, 1.5, 19, 11, st).replace("pv-hatch", "pv-hatch-t")}</svg>')
    return f'{sw} <b>{esc(word)}</b>'


def find_text(r, pv, lang):
    n = r['space']
    side = t('side_l', lang) if n % 2 else t('side_r', lang)
    if r.get('knockout'):
        e = next(e for e in pv['entries'] if e['id'] == r['knockout'])
        entry = t('find_entry', lang, e=e['crew_name'][lang])
    else:
        entry = t('find_none', lang)
    return t('find', lang, name=r['name'][lang], n=n, side=side, row=(n + 1) // 2, entry=entry)


def table_html(rows, pv, lang):
    th = S['th'][0 if lang == 'en' else 1]
    o = ['<div class="pv-table-wrap"><table class="pv-table"><thead><tr>' + ''.join(f'<th>{esc(x)}</th>' for x in th) + '</tr></thead><tbody>']
    for r in rows:
        n = r['space']
        spare = r['status'] == 'SPARE'
        amps = '' if spare else (r.get('amps_text', {}).get(lang) or str(r['amps'])) + ' A'
        sku = r.get('eaton_breaker_sku')
        sku = sku if (sku and re.fullmatch(r'BR[A-Z0-9]+', sku)) else ''
        brk = '—' if spare else esc(r['breaker_plain'][lang]) + (f' <span class="pv-sku">Eaton {esc(sku)}</span>' if sku else '')
        cable = '—' if spare else esc(cable_text(r, lang))
        if r.get('knockout'):
            e = next(e for e in pv['entries'] if e['id'] == r['knockout'])
            ent = esc(e['crew_name'][lang])
        else:
            ent = '—'
        nxt = esc(r['goes_next'][lang])
        cls = ' class="pv-spare"' if spare else ''
        o.append(f'<tr data-panel-row="{n}" data-panel-status="{esc(r["status"])}" data-panel-find="{esc(find_text(r, pv, lang))}"{cls}>'
                 f'<td class="pv-n">{n}</td><td><b>{esc(r["name"][lang])}</b></td><td>{esc(amps) or "—"}</td><td>{brk}</td><td>{cable}</td>'
                 f'<td>{status_cell(r["status"], lang)}</td><td>{ent}</td><td>{nxt}</td></tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)


def count_sentence(rows, lang):
    return t('count_line', lang, **counts(rows))


NOTES = {
 'h_dec': ('Owner decisions drawn on these sheets', 'Decisiones de la dueña dibujadas en estas hojas'),
 'h_rr': ('Room receptacles: one circuit or two', 'Contactos de los cuartos: uno o dos circuitos'),
 'h_meas': ('Field steps that settle what is unknown', 'Pasos en sitio que resuelven lo desconocido'),
 'fs_look': ('Look at', 'Ver'), 'fs_write': ('Write down', 'Anotar'), 'fs_rule': ('Rule', 'Regla'),
 'h_holds': ('Holds', 'Pausas'),
 'h_rows': ('Notes on single spaces', 'Notas de espacios específicos'), 'space_word': ('Space', 'Espacio'),
 'h_src': ('Sources', 'Fuentes'),
 'owner_typed': ('The owner typed, Dec 4', 'La dueña escribió, 4 dic.'),
 'h_race': ('Spare raceway to the Dining Subpanel', 'Tubo de reserva al Subtablero del Comedor'),
 'wall_drop': ('Wall drop', 'Bajada por el muro'),
 'dec': ([
     ('Space 12 is the smoke and CO alarms only. Space 16 is the attic service receptacle only. The hatch switch and the two attic lights are on lighting circuit 9.', 'RUL-20261204-14'),
     ('One lighting circuit (9) for everything except the bathroom. The laundry receptacle has its own circuit (14).', 'RUL-20261204-13'),
     ('{laundry_light}', 'RUL-20261204-26'),
     ('The laundry closet receptacle is one receptacle at 18 in above the floor, roughed in. Owner-reported; not field-verified by an agent.', 'RUL-20261204-26'),
     ('One or two cables in each knockout, with a plan for the knockouts and for the layout of the panel.', 'RUL-20261204-11'),
     ('Wiring is NM cable (Romex). The existing hold on pulling the room receptacle circuits is unchanged.', 'RUL-20261204-31'),
     ('Spare raceway to the Dining Subpanel: metal conduit; one 1-1/2 in. EMT recommended, not yet accepted. Her words: “we will probably need metal conduit then. include this in the plan”. Labels and the field step are on sheet 4.', 'RUL-20261206-12; RUL-20261204-11'),
     ('There is one subpanel. Its only name is Dining Subpanel.', 'RUL-20261204-12'),
   ], [
     ('El espacio 12 es solo para las alarmas de humo y CO. El espacio 16 es solo el contacto de servicio del ático. El apagador de la escotilla y las dos luces del ático van en el circuito de alumbrado 9.', 'RUL-20261204-14'),
     ('Un circuito de alumbrado (9) para todo excepto el baño. El contacto de lavandería tiene su propio circuito (14).', 'RUL-20261204-13'),
     ('{laundry_light}', 'RUL-20261204-26'),
     ('El contacto del clóset de lavandería es un solo contacto a 18 pulg. del piso, ya en obra negra. Lo reporta la dueña; ningún agente lo verificó en sitio.', 'RUL-20261204-26'),
     ('Uno o dos cables por orificio, con un plan para los orificios y para el acomodo del tablero.', 'RUL-20261204-11'),
     ('El cableado es cable NM (Romex). La pausa existente de tender los circuitos de contactos no cambia.', 'RUL-20261204-31'),
     ('Tubo de reserva al Subtablero del Comedor: conduit metálico; se recomienda un EMT de 1-1/2 pulg., aún no aceptado. Sus palabras: “we will probably need metal conduit then. include this in the plan”. Los rótulos y el paso en sitio están en la hoja 4.', 'RUL-20261206-12; RUL-20261204-11'),
     ('Hay un solo subtablero. Su único nombre es Subtablero del Comedor.', 'RUL-20261204-12'),
   ]),
 'hold_pull': ('No wire pull yet for the room receptacle circuits (10 and proposed 17). This is the existing hold 1; these sheets do not change it.',
               'Aún no tender cable de los circuitos de contactos (10 y 17 propuesto). Es la pausa 1 existente; estas hojas no la cambian.'),
 'src_opened': ('Opened: Eaton BRP20L125G product page (size, 20 spaces, 125 A main lugs, ground bar). Arlington NM942 sheet, as an example of a two-cable snap-in connector only.',
                'Abiertas: página del Eaton BRP20L125G (medidas, 20 espacios, zapatas de 125 A, barra de tierras). Hoja Arlington NM942, solo como ejemplo de conector para dos cables.'),
 'src_not': ('Not opened: Eaton catalog pages V1-T1-53 and V1-T1-79 (space numbering, knockout pattern, bar positions). The file is offered only as a download. Everything drawn from it is marked.',
             'Sin abrir: páginas V1-T1-53 y V1-T1-79 del catálogo Eaton (numeración, orificios, barras); solo se ofrece como descarga. Lo dibujado a partir de él está marcado.'),
 'src_none': ('No photo or measurement of this installed can is on file.', 'No hay foto ni medida de este gabinete instalado en el expediente.'),
 'spanish_flag': ('', 'Texto en español escrito por un agente, sin revisión de un hablante nativo.'),
 'basis_word': ('Basis', 'Fundamento'),
}


def notes_html(rows, pv, lang):
    """Decisions sheet: what the owner settled, the holds, the one recommendation, the sources."""
    i = 0 if lang == 'en' else 1
    rr = pv['room_receptacle_decision']
    o = ['<div class="pv-notes">']
    o.append(f'<div><h2>{esc(NOTES["h_dec"][i])}</h2><ul>')
    for txt, rid in NOTES['dec'][i]:
        txt = txt.replace('{laundry_light}', pv['laundry_closet_light'][lang])
        o.append(f'<li>{esc(txt)} <span class="pv-row">[{esc(rid)}]</span></li>')
    o.append('</ul>' + holds_sources_html(rows, pv, lang))
    noted = [r for r in rows if r.get('row_note')]
    if noted:
        o.append(f'<h2>{esc(NOTES["h_rows"][i])}</h2><ul>')
        for r in noted:
            o.append(f'<li><b>{esc(NOTES["space_word"][i])} {r["space"]}.</b> {esc(r["row_note"][lang])}</li>')
        o.append('</ul>')
    o.append('</div>')
    o.append(f'<div><h2>{esc(NOTES["h_rr"][i])}</h2>')
    o.append(f'<p>{esc(NOTES["owner_typed"][i])} <span class="pv-row">[{esc(rr["row"])}]</span>:</p><ul class="pv-quotes">')
    for q in rr['owner_words']:
        o.append(f'<li>“{esc(q["quote"])}” <span class="pv-row">({esc(q["time"].replace("2026-12-04 ", ""))})</span></li>')
    o.append('</ul>')
    o.append(f'<p class="pv-rec"><b>{esc(rr["label"][lang])}.</b> {esc(NOTES["basis_word"][i])}:</p><ol>')
    for b in rr['basis'][lang]:
        o.append(f'<li>{esc(b)}</li>')
    o.append('</ol>')
    o.append(f'<p><i>{esc(rr["limits"][lang])}</i></p><p>{esc(rr["if_one"][lang])}</p>'
             f'<p>{esc(pv["room_outlet_method"][lang])} <span class="pv-row">[{esc(pv["room_outlet_method"]["owner_rows"])}]</span></p>' + sources_html(lang) + '</div></div>')
    return ''.join(o)


def field_html(rows, pv, lang):
    """Field sheet: what to look at, what to write down, and the rule that turns the answer into the drawing."""
    i = 0 if lang == 'en' else 1
    o = [f'<p class="pv-count">{esc(pv["field_steps"]["intro"][lang])}</p><ol class="pv-steps">']
    for st in pv['field_steps']['steps']:
        a, b, c = st[lang]
        blank = '<br>' if '____' in b else '<span class="pv-blank" aria-hidden="true"></span>'   # a step with its own blanks needs no extra write-in line
        o.append(f'<li><b>{esc(a)}.</b> {esc(b)}{blank}<i>{esc(NOTES["fs_rule"][i])}:</i> {esc(c)}</li>')
    o.append('</ol>')
    e = next(x for x in pv['entries'] if x.get('kind') == 'spare_raceway')
    o.append(f'<div class="pv-rec pv-race"><b>{esc(e["label"][lang])}.</b> {esc(e["size_fallback"][lang])} {esc(e["sheet_line"][lang])} '
             f'{esc(e["attic_label"][lang])} {esc(e["drop_label"][lang])} {esc(e["fallback"][lang])} '
             f'{esc(e["method_fact"][lang])} {esc(e["record_facts"][lang])} {esc(e["to_design"][lang])} '
             f'<span class="pv-row">[{esc(e["owner_row"])}; {esc(e["cite"])}; {esc(e["size_cite"])}]</span></div>')
    o.append(f'<p class="pv-count">{esc(pv["attic_box_positions"][lang])}</p>')
    return ''.join(o)


def holds_sources_html(rows, pv, lang):
    i = 0 if lang == 'en' else 1
    o = [f'<h2>{esc(NOTES["h_holds"][i])}</h2><ul>']
    for e in pv['entries']:
        if e.get('hold'):
            extra = f' <span class="pv-row">[{esc(e["owner_row"])}; {esc(e["cite"])}]</span>' if e.get('cite') else ''
            body = esc(e["hold"][lang])
            o.append(f'<li><b>{esc(e["label"][lang])}.</b> {body}{extra}</li>')
    for e in pv['entries']:
        if e.get('hold_line'):
            o.append(f'<li>{esc(e["hold_line"][lang])} <span class="pv-row">[{esc(e["cite"])}]</span></li>')
    o.append(f'<li>{esc(NOTES["hold_pull"][i])}</li></ul>')
    return ''.join(o)


def sources_html(lang):
    i = 0 if lang == 'en' else 1
    opened = esc(NOTES["src_opened"][i])
    for word, url in (('Eaton BRP20L125G', 'https://www.eaton.com/us/en-us/skuPage.BRP20L125G.html'), ('Arlington NM942', 'https://www.aifittings.com/media/spec-sheets/NM942.pdf')):
        assert word in opened
        opened = opened.replace(word, f'<a href="{url}">{word}</a>', 1)
    o = [f'<h2>{esc(NOTES["h_src"][i])}</h2><p>{opened} {esc(NOTES["src_not"][i])} {esc(NOTES["src_none"][i])}</p>']
    if NOTES['spanish_flag'][i]:
        o.append(f'<p><i>{esc(NOTES["spanish_flag"][i])}</i></p>')
    return ''.join(o)


CSS = """
.pv-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.12in;align-items:start}
.pv-grid svg{width:100%;height:auto;display:block}
.pv-legend{display:flex;flex-wrap:wrap;gap:2pt 12pt;font-size:8.2pt;line-height:1.2;align-items:center;border-top:1px solid #92a398;padding-top:3pt}
.pv-table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:8.2pt;line-height:1.14}
.pv-table th,.pv-table td{border:1px solid #9fb0a8;padding:1.6pt 4pt;text-align:left;vertical-align:top;font-size:8.2pt;line-height:1.14}
.pv-table th{background:#e7eeea;font-size:8.2pt}
.pv-table td.pv-n{font-weight:700;font-size:10pt;text-align:center}
.pv-table tr.pv-spare td{color:#48524e}
.pv-table .pv-sku{font-size:8pt;color:#3b4541;white-space:nowrap}
.pv-table td:nth-child(6){white-space:nowrap}
.pv-table th:nth-child(1){width:4.3%}.pv-table th:nth-child(2){width:20%}.pv-table th:nth-child(3){width:5.2%}.pv-table th:nth-child(4){width:17.2%}
.pv-table th:nth-child(5){width:7.6%}.pv-table th:nth-child(6){width:10.8%}.pv-table th:nth-child(7){width:8.2%}
.pv-count{font-size:9pt;line-height:1.25;margin:0}
.pv-swipe{display:none}
.pv-body{display:flex;flex-direction:column;gap:4pt;flex:1;min-height:0}
.pv-count .pv-row{font-size:8pt;color:#3b4541}
.pv-notes{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:.2in;align-items:start}
.pv-notes h2{font-size:10.5pt;line-height:1.2;margin:0 0 2pt;color:#193c33}
.pv-notes div>h2:not(:first-child){margin-top:6pt}
.pv-notes p,.pv-notes li{font-size:9pt;line-height:1.24;margin:0 0 2pt}
.pv-notes ul,.pv-notes ol{margin:0 0 2pt;padding-left:14pt}
.pv-notes .pv-row{font-size:8pt;color:#3b4541;overflow-wrap:anywhere}
.pv-notes .pv-rec{border:1.4px dashed #6b4e00;padding:2pt 4pt;margin:3pt 0}
.pv-steps{columns:2;column-gap:.22in;margin:3pt 0;padding-left:15pt}
.pv-steps li{font-size:9pt;line-height:1.24;margin:0 0 4pt;break-inside:avoid}
.pv-race{font-size:9pt;line-height:1.25;border:1.4px dashed #6b4e00;padding:3pt 5pt;margin:2pt 0 4pt}
.pv-race .pv-row{font-size:8pt;color:#3b4541;overflow-wrap:anywhere}
.pv-blank{display:block;height:10pt;border-bottom:1px solid #59635f;margin:0 0 3pt}
.pv-sheet-h1{font-size:15pt!important;line-height:1.12!important;margin:2pt 0!important}
@media screen and (max-width:650px){
  .pv-sheet{width:100%!important;height:auto!important;min-height:0!important;overflow:visible!important;padding:.7rem!important;box-sizing:border-box}
  .pv-grid,.pv-notes{grid-template-columns:minmax(0,1fr)}
  .pv-grid{gap:1rem}
  .pv-cell{overflow-x:auto}
  .pv-swipe{display:block;font-size:12px;margin:0 0 4px}
  .pv-grid svg{min-width:540px}
  .pv-steps{columns:1}
  .pv-table-wrap{overflow-x:auto}
  .pv-table{min-width:700px}
  .pv-legend,.pv-notes p,.pv-notes li,.pv-steps li,.pv-count,.pv-race,.pv-table th,.pv-table td{font-size:12px}
}
"""


SHEET_TITLES = {
 1: ('Dining Subpanel: find each circuit and each cable', 'Subtablero del Comedor: ubica cada circuito y cada cable'),
 2: ('Dining Subpanel schedule: all 20 spaces', 'Tabla del Subtablero del Comedor: los 20 espacios'),
 3: ('Dining Subpanel: owner decisions, holds and the room receptacle recommendation', 'Subtablero del Comedor: decisiones de la dueña, pausas y recomendación de contactos'),
 4: ('Dining Subpanel: look and write down before any cable goes in', 'Subtablero del Comedor: ver y anotar antes de meter cualquier cable'),
}
def master_sections(rows, pv, lang):
    i = 0 if lang == 'en' else 1
    L = lambda en, es: en if lang == 'en' else es
    c = count_sentence(rows, lang)
    c = c[0].upper() + c[1:]

    def sheet(sid, k, lead, body, foot, extra_cls=''):
        return (f'<section id="{sid}" class="sheet field-detail{extra_cls} pv-sheet">\n<header>\n'
                f'<small>{L("Unit 4 · E-02A · Dining Subpanel · sheet", "Unidad 4 · E-02A · Subtablero del Comedor · hoja")} {k} {L("of", "de")} 4</small>\n'
                f'<h1 class="pv-sheet-h1">{esc(SHEET_TITLES[k][i])}</h1>\n' + (f'<p>{lead}</p>\n' if lead else '') + '</header>\n'
                f'{body}\n<footer>{esc(foot)}</footer>\n</section>')
    s1 = sheet('E-02A', 1, f'Eaton BRP20L125G. {esc(c)}. ' + L('Left: the front. Right: where each cable enters.', 'Izquierda: el frente. Derecha: entradas de cable.'),
               drawings_html(rows, pv, lang),
               L('Dining Subpanel · drawn from the one panel schedule · nothing here is measured on site', 'Subtablero del Comedor · dibujado desde la única tabla del tablero · nada aquí está medido en sitio'), ' panel-map-sheet')
    s2 = sheet('E-02A-directory', 2, f'{esc(c)}. ' + L('This is the one schedule; every other panel view is drawn from it.', 'Esta es la única tabla; todas las demás vistas del tablero salen de ella.'),
               table_html(rows, pv, lang),
               L('Dining Subpanel · schedule · entries are proposed until the can is photographed', 'Subtablero del Comedor · tabla · las entradas son propuestas hasta fotografiar el gabinete'))
    s3 = sheet('E-02A-notes', 3, '', notes_html(rows, pv, lang),
               L('Dining Subpanel · decisions and holds · row numbers are in the owner rulings file', 'Subtablero del Comedor · decisiones y pausas · los renglones están en el archivo de decisiones de la dueña'))
    s4 = sheet('E-02A-field', 4, '', field_html(rows, pv, lang),
               L('Dining Subpanel · field steps · power off and tested dead before the cover comes off', 'Subtablero del Comedor · pasos en sitio · sin energía y comprobado antes de quitar la tapa'))
    return '\n'.join([s1, s2, s3, s4])


def e02_table(rows, pv, lang):
    """Compact schedule printed on sheet E-02 beside the riser."""
    L = lambda en, es: en if lang == 'en' else es
    o = [f'<table class="pv-e02"><thead><tr><th>{L("Sp", "Esp")}</th><th>{L("Circuit", "Circuito")}</th><th>{L("Amps / cable", "Amperes / cable")}</th>'
         f'<th>{L("Breaker", "Interruptor")}</th><th>{L("Status", "Estado")}</th></tr></thead><tbody>']
    for r in rows:
        spare = r['status'] == 'SPARE'
        amps = '—' if spare else f"{r.get('amps_text', {}).get(lang) or r['amps']} A · {r['cable_short']}"
        sku = r.get('eaton_breaker_sku') or ''
        sku = sku if re.fullmatch(r'BR[A-Z0-9]+', sku) else ''
        brk = '—' if spare else esc(r['breaker_plain'][lang]) + (f' · Eaton {esc(sku)}' if sku else '')
        o.append(f'<tr data-panel-row="{r["space"]}"><td><b>{r["space"]}</b></td><td>{esc(r["name"][lang])}</td><td>{esc(amps)}</td><td>{brk}</td>'
                 f'<td><b>{esc(S["status"][r["status"]][0 if lang == "en" else 1])}</b></td></tr>')
    o.append('</tbody></table>')
    return ''.join(o)


def dining_sections(rows, pv, lang, qr):
    L = lambda en, es: en if lang == 'en' else es
    c = count_sentence(rows, lang)
    kicker = L('1231 11th Ave Unit 4 · Dining Subpanel plan (Eaton BRP20L125G)', '1231 11th Ave Unidad 4 · Plano del Subtablero del Comedor (Eaton BRP20L125G)')
    foot = L('1231 11th Ave Unit 4 · Dining Subpanel plan · drawn from the one panel schedule · no prices', '1231 11th Ave Unidad 4 · Plano del Subtablero del Comedor · dibujado desde la única tabla del tablero · sin precios')
    url = 'https://tisa-a11y.github.io/unit4-wiki-pages/#plan:dining-subpanel'

    def page(k, body):
        title = SHEET_TITLES[k][0 if lang == 'en' else 1]
        return (f'<section class="sheet-page pv-sheet" id="DS-0{k}"><header class="hdr"><div class="hdr-left"><div class="kicker">{esc(kicker)}</div>'
                f'<h1>DS-0{k} · {esc(title)}</h1></div><div class="hdr-right-wrap"><div class="hdr-right"><span class="sheet-badge">DS-0{k} ({k}/6)</span><br>'
                f'{L("Panel view 2026-12-06 · EN", "Vista del tablero 2026-12-06 · ES")}</div>{qr}</div></header>'
                f'<div class="pv-body">{body}</div>'
                f'<footer class="ftr"><span>{esc(foot)}</span><span>{L("Sheet", "Hoja")} {k} / 6 · {url}</span></footer></section>')
    p1 = page(1, drawings_html(rows, pv, lang))
    p2 = page(2, f'<p class="pv-count">{esc(c[0].upper() + c[1:])}.</p>{table_html(rows, pv, lang)}')
    p3 = page(3, notes_html(rows, pv, lang))
    p4 = page(4, field_html(rows, pv, lang))
    return '\n'.join([p1, p2, p3, p4])


def slots_js(rows):
    """Seed table inside both interactive guide scripts (they overwrite it from the live data when it loads)."""
    out = []
    for r in rows:
        spare = r['status'] == 'SPARE'
        sku = r.get('eaton_breaker_sku') or ''
        out.append('    ' + json.dumps({
            'sp': r['space'], 'code': r['short_label']['en'], 'codeEs': r['short_label']['es'], 'codeRu': r['short_label'].get('ru', r['short_label']['en']),
            'status': r['status'], 'amps': '—' if spare else f"{r['amps']}A", 'wire': '—' if spare else r['cable'], 'wshort': '' if spare else r['cable_short'],
            'sku': '—' if spare else sku,
            'servesEn': r['name']['en'], 'servesEs': r['name']['es'], 'servesRu': r['name'].get('ru', r['name']['en']),
            'spare': spare, 'df': 'A1CS' in sku}, ensure_ascii=False))
    return '[\n' + ',\n'.join(out) + '\n  ]'


# ---------------------------------------------------------------- marker blocks
def block_re(name, style):
    if style == 'html':
        return re.compile(r'(<!-- PANEL-VIEW:BEGIN %s -->)(.*?)(<!-- PANEL-VIEW:END %s -->)' % (re.escape(name), re.escape(name)), re.S)
    if style == 'css':
        return re.compile(r'(/\* PANEL-VIEW:BEGIN %s \*/)(.*?)(/\* PANEL-VIEW:END %s \*/)' % (re.escape(name), re.escape(name)), re.S)
    raise ValueError(style)


def expected_blocks():
    """{path: [(block name, style, expected text)]} for every generated panel view."""
    d, rows, pv = load()
    out = {}
    for lang in ('en', 'es'):
        out[MASTER[lang]] = [('css', 'css', CSS), ('e02-table', 'html', '\n' + e02_table(rows, pv, lang) + '\n'),
                             ('e02a', 'html', '\n' + master_sections(rows, pv, lang) + '\n')]
        txt = DINING[lang].read_text(encoding='utf-8') if DINING[lang].exists() else ''
        m = re.search(r'<a class="qr-box".*?</a>', txt, re.S)
        qr = m.group(0) if m else ''
        out[DINING[lang]] = [('css', 'css', CSS), ('ds-panel', 'html', '\n' + dining_sections(rows, pv, lang, qr) + '\n')]
    for p in GUIDE_JS:
        out[p] = [('slots', 'css', ' ' + slots_js(rows) + ' ')]
    return out, rows, pv


def svg_files(rows, pv):
    out = {}
    for lang in ('en', 'es'):
        out[SVG_DIR / f'Dining-Subpanel_panel-front_{lang.upper()}.svg'] = svg_front(rows, pv, lang)[0] + '\n'
        out[SVG_DIR / f'Dining-Subpanel_cable-entries_{lang.upper()}.svg'] = svg_entries(rows, pv, lang)[0] + '\n'
    return out


def build():
    exp, rows, pv = expected_blocks()
    errs = validate(rows, pv)
    if errs:
        print('\n'.join('SCHEDULE ERROR: ' + e for e in errs))
        return 1
    for path, blocks in exp.items():
        txt = path.read_text(encoding='utf-8')
        for name, style, body in blocks:
            rx = block_re(name, style)
            if not rx.search(txt):
                print(f'MISSING MARKER {name} in {path.relative_to(ROOT)}')
                return 1
            txt = rx.sub(lambda m: m.group(1) + body + m.group(3), txt, count=1)
        path.write_text(txt, encoding='utf-8')
        print('wrote', path.relative_to(ROOT))
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    for path, body in svg_files(rows, pv).items():
        path.write_text(body, encoding='utf-8')
        print('wrote', path.relative_to(ROOT))
    return 0


# ---------------------------------------------------------------- the check
# A "panel view" is any tracked text file that states what is in the Dining Subpanel.
# STALE_ANYWHERE: claims about the panel itself. They may not appear in any tracked text file that mentions the panel.
STALE_ANYWHERE = [
    (r'#11,\s?#1[2-79]|11, 19 (?:and|y|и) 20', 'old spare list'),
    (r'#12 SMOKE-LT|SMOKE-LT 15A|#12 HUMO-LUZ|#12 = SMOKE-LT|Smoke ?\+ ?Attic Aux|smoke/CO \+ attic|alarms \+ attic (?:aux|lights)', 'space 12 is smoke and CO alarms only'),
    (r'(?<![\w-])C(?:0[1-9]|1[0-8])(?![\w-])', 'C01-style circuit code'),
    (r'cable fished directly', 'not an owner decision'),
    (r'(?:#|Space |space |Proposed |proposed )18\b[^.\n<]{0,40}(?:[Ll]iving|[Ss]ala|[Bb]edroom|[Rr]ec[aá]mara)|(?:[Ll]iving|LIVING|[Ss]ala)[^.\n<]{0,30}#18\b', 'space 18 is a spare'),
    (r'#10, #17 (?:and|y|и) #18|№10, №17 и №18', 'space 18 is a spare'),
    (r'row \d+ (?:left|right)|fila \d+ (?:izq|der)', 'invented row label'),
    (r'\b20-SP\b', 'the panel is named Dining Subpanel'),
]
# Count claims are compared with the schedule, so a count that was right yesterday fails the day the schedule changes.
PANEL_CONTEXT = re.compile(r'[Ss]ubpanel|SUBPANEL|[Ss]ubtablero|SUBTABLERO|BRP20L125G|[Bb]reaker|щит|[Kk]itchen ·|KITCHEN ·|[Cc]ocina ·|COCINA ·|J-[Bb]ox|#1\d')
COUNT_CLAIMS = [
    ('circuits', re.compile(r'(?<![#\w/.+-])`?(1[2-9])`? (?:active|Active|ACTIVE|activos|Activos|[Aa]llocated|[Aa]signados|активн\w+)\b')),
    ('circuits', re.compile(r'(?<![#\w/.+-])`?(1[2-9])`?[ -](?:new |active |Active |[Ss]ubpanel )?(?:circuits|Circuits|CIRCUITS|circuitos|Circuitos|CIRCUITOS|линий)\b')),
    ('spares', re.compile(r'(?<![#\w/.+-])`?([3-9])`? (?:[Oo]pen |[Pp]roposed )?(?:spare\b|spares\b|Spares?\b|SPARES?\b|reservas\b|Reservas\b|RESERVAS\b|[Ll]ibres\b|LIBRES\b|Espacios Libres\b|резерв\w*)')),
    ('spares_word', re.compile(r'\b(?:[Tt]hree|[Ff]ive|[Ss]ix|[Tt]res|[Cc]inco|[Ss]eis|[Тт]ри|[Пп]ять) (?:proposed |open )?(?:spare|espacios propuestos libres|reservas|места резерв)')),
]
# STALE_IN_PLANS: facts the schedule now settles; checked in the two plans and the pages that present them.
STALE_IN_PLANS = [
    (r'\bD-?0?04\b', 'D004 is not a name for anything'),
    (r'SMOKE-LT', 'crew-facing code for the alarm circuit'),
    (r'(?:3/4 in|3/4 pulg\.?|3/4") (?:blue |azul )?ENT|blue ENT|ENT azul|Keep #10 ENT|#10 ENT', 'old ENT wording'),
    (r'38 ?(?:in|pulg\.?|") AFF|@ 38 in|@ 38"|38 in \(', 'laundry receptacle is at 18 in'),
    (r'ENT per owner|ENT según la dueña|DBI answer pending|respuesta de DBI pendiente|ответ DBI|[Ee]mpty ENT|ENT vacío|tubo vacío ENT', 'the spare raceway is metal conduit (owner, 2026-12-06)'),
    (r'\bJohn\b', 'no crew names on crew-facing pages'),
    (r'three feeds|Contactos de cuartos · tres circuitos|Convenience circuit proposal|Propuesta de contactos: separar', 'three room-receptacle circuits were rejected (RUL-20261204-25)'),
    (r'size not chosen|tamaño sin elegir|размер не выбран|under check|en revisión|на проверке', 'spare raceway: one 1-1/2 in. EMT, recommended, not yet accepted (decisions file R1, 2026-12-06)'),
    (r'unless the building department|salvo que el departamento|type to be confirmed|tipo por confirmar|written building department|permiso escrito|без письменного разрешения', 'withdrawn spare raceway wording (root, 2026-12-06)'),
    (r'[Ll]aundry[- ](?:closet )?light[^.\n<]{0,60}(?:transition|unresolved|pending)|[Pp]ending transition|Transición pendiente', 'laundry closet light is settled: own existing circuit'),
]
PLAN_FILES = [
    'documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.html', 'documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.html',
    'documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html', 'documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.html',
    'plans/whole-unit-electrical/whole-unit-elec-guide.js', 'plans/dining-subpanel/whole-unit-elec-guide.js', 'plans/whole-unit-electrical/master-details.js',
    'plans/whole-unit-electrical/index.html', 'plans/dining-subpanel/index.html',
    'content/pages/electrical/en.md', 'content/pages/electrical/es.md', 'content/pages/electrical/ru.md', 'content/pages/electrical/key-facts.json',
    'tools/generate_static_plan_pdfs.py',
]
COND_OK = re.compile(r'[Ii]f one room circuit is chosen and five spares remain|becomes a spare \(five spares\)|five spares remain')   # the one-room-circuit case (decisions file R1, decision 6 (b))
ID_OK = re.compile(r'"(?:circuit_id|id|logical_circuit|jbox_id|attic_junction_box)"\s*:\s*"[^"]*"|data-jbox="JB-SMOKE-LT"|\[data-|getElementById|querySelector')


def tracked_text_files():
    names = subprocess.check_output(['git', 'ls-files'], cwd=ROOT).decode('utf-8').splitlines()
    keep = []
    for n in names:
        if n.startswith(('.field-review/', 'wiki-pdfs/', 'wiki-images/', 'node_modules/', 'tests/')):
            continue
        if n in ('CHANGELOG.md', 'tools/panel_view.py') or n in NOT_SCANNED:
            continue
        if not n.endswith(('.html', '.js', '.json', '.md', '.py', '.svg', '.css')):
            continue
        keep.append(n)
    return keep


# Not panel views a crew reads; named here so the exclusion is visible in the check output.
NOT_SCANNED = {
    'tools/generate_official_electrical_modules_r5.py': 'legacy r5 generator, not run by tools/build.py; its old panel directory is superseded by sheet E-02A',
    'wiki-assets/unit4-backend-knowledge.json': 'search bundle rebuilt by tools/build.py from the files that are scanned',
}
PANEL_WORD = re.compile(r'BRP20L125G|[Ss]ubpanel|[Ss]ubtablero|SUBPANEL|щиток столовой', re.S)


def check(verbose=True):
    problems = []
    exp, rows, pv = expected_blocks()
    problems += ['schedule: ' + e for e in validate(rows, pv)]
    # 1. every generated view equals what the schedule produces now
    for path, blocks in exp.items():
        if not path.exists():
            problems.append(f'{path.relative_to(ROOT)}: file missing')
            continue
        txt = path.read_text(encoding='utf-8')
        for name, style, body in blocks:
            m = block_re(name, style).search(txt)
            if not m:
                problems.append(f'{path.relative_to(ROOT)}: generated block {name!r} is missing')
            elif m.group(2) != body:
                problems.append(f'{path.relative_to(ROOT)}: block {name!r} differs from the schedule (run: python3 tools/panel_view.py build)')
    for path, body in svg_files(rows, pv).items():
        if not path.exists() or path.read_text(encoding='utf-8') != body:
            problems.append(f'{path.relative_to(ROOT)}: drawing differs from the schedule (run build)')
    # 2. no panel view anywhere in the repo carries a stale claim
    for n in tracked_text_files():
        p = ROOT / n
        try:
            txt = p.read_text(encoding='utf-8')
        except (UnicodeDecodeError, FileNotFoundError):
            continue
        if p == DATA:
            # site_state / status_sync mirror STATUS-NOW.md and are rewritten by the status refresh, not by this schedule
            dd = json.loads(txt)
            dd.pop('site_state', None)
            dd.pop('status_sync', None)
            txt = json.dumps(dd, indent=2, ensure_ascii=False)
        if not PANEL_WORD.search(txt):
            continue
        pats = STALE_ANYWHERE + (STALE_IN_PLANS if n in PLAN_FILES else [])
        cc = counts(rows)
        for ln_no, line in enumerate(txt.splitlines(), 1):
            scan = COND_OK.sub('', ID_OK.sub('', line))
            for pat, why in pats:
                m = re.search(pat, scan)
                if m:
                    problems.append(f'{n}:{ln_no}: {m.group(0)!r} ({why})')
            if PANEL_CONTEXT.search(scan):
                for kind, rx in COUNT_CLAIMS:
                    for m in rx.finditer(scan):
                        if kind == 'spares_word':
                            problems.append(f'{n}:{ln_no}: {m.group(0)!r} (spare count is {cc["spares"]} in the schedule)')
                        elif int(m.group(1)) != cc[kind]:
                            problems.append(f'{n}:{ln_no}: {m.group(0)!r} (the schedule has {cc["circuits"]} circuits and {cc["spares"]} spares)')
    # 3. count sentences in the two plans match the schedule
    c = counts(rows)
    for lang in ('en', 'es'):
        for p in (MASTER[lang], DINING[lang]):
            if p.exists() and count_sentence(rows, lang) not in p.read_text(encoding='utf-8').replace('&amp;', '&'):
                problems.append(f'{p.relative_to(ROOT)}: count sentence not found ({count_sentence(rows, lang)})')
    if verbose:
        if problems:
            print(f'PANEL VIEW CHECK: FAIL ({len(problems)} problem(s))')
            for x in problems[:400]:
                print('  -', x)
        else:
            print(f'PANEL VIEW CHECK: PASS. {count_sentence(rows, "en")}. '
                  f'{sum(len(b) for b in exp.values())} generated blocks and {len(svg_files(rows, pv))} drawings match the schedule; '
                  f'{len(tracked_text_files())} tracked text files scanned for stale panel claims.')
            for k, v in NOT_SCANNED.items():
                print(f'  not scanned: {k} ({v})')
    return 1 if problems else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'build':
        sys.exit(build())
    if cmd == 'check':
        sys.exit(check())
    if cmd == 'svg':     # print drawing heights, for layout work
        _, rows, pv = load()
        for lang in ('en', 'es'):
            print(lang, 'front', svg_front(rows, pv, lang)[1], 'entries', svg_entries(rows, pv, lang)[1])
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
