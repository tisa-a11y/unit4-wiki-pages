"""Shared page shell for the Unit 4 trim-plan update pages (static, self-contained HTML).

The style tokens and base rules are carried over from the existing
living-dining/Unit4-Living-Dining-Trim-Plan_R1_EN.html so the update stays in
the same HTML/SVG chain rather than a new framework.

Each room is its own plan (owner direction, Dec 4: separate Bedroom, Living/Dining and
Hallway trim plans). Pages share only this shell and a small navigation strip.
"""
import re

from trimdraw import Svg, C, FONT, esc

CSS = r'''
:root{--bg:#ffffff;--surface:#f4f5f3;--fg:#1d2326;--muted:#5d686d;--border:#d9dedc;--primary:#1f5f7a;
--accent-soft:#e3eef2;--lock:#2f6b3f;--lock-soft:#e4efe6;--open:#9a5b06;--open-soft:#f7ecd9;--crimson:#a8281c;
--crimson-soft:#f9e6e4}
@page{size:letter;margin:14mm 13mm 16mm;
 @bottom-left{content:"__FOOT__";font-family:'DejaVu Sans','IBM Plex Sans',sans-serif;font-size:8.5pt;color:#5d686d}
 @bottom-right{content:"Page " counter(page) " of " counter(pages);font-family:'DejaVu Sans','IBM Plex Sans',sans-serif;font-size:8.5pt;color:#5d686d}}
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg)}
body{font-family:'DejaVu Sans','IBM Plex Sans',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;
 font-size:15px;line-height:1.5;color:var(--fg);-webkit-text-size-adjust:100%}
main.document-flow{max-width:1080px;margin:0 auto;padding:22px 28px 48px}
.title-banner{border-bottom:2.5px solid var(--primary);padding-bottom:10px;margin-bottom:12px}
.doc-meta{font-size:12px;font-weight:700;color:var(--open);margin-bottom:4px;letter-spacing:.02em}
h1{font-size:27px;font-weight:800;line-height:1.2;margin:0 0 7px;text-wrap:balance}
.lead-overview{font-size:15px;margin:0;max-width:74ch}
h2{font-size:19px;font-weight:700;line-height:1.28;margin:26px 0 8px;padding-bottom:4px;border-bottom:1.5px solid var(--primary);
 color:var(--primary);break-after:avoid;page-break-after:avoid}
h3{font-size:16px;font-weight:700;line-height:1.32;margin:16px 0 6px;break-after:avoid;page-break-after:avoid}
p{margin:0 0 9px;max-width:80ch}
ul,ol{margin:0 0 10px;padding-inline-start:20px}
li{margin-bottom:4px;font-size:14px;max-width:84ch}
a{color:var(--primary);text-decoration:underline;overflow-wrap:anywhere}
code{font-family:'DejaVu Sans Mono','IBM Plex Mono',ui-monospace,Menlo,monospace;font-size:.92em;background:var(--surface);
 padding:1px 4px;border-radius:3px;overflow-wrap:anywhere}
.nav{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13.5px;margin:0 0 12px}
.nav a,.nav span{padding:3px 0}
.nav .here{font-weight:700;color:var(--fg);text-decoration:none}
.status{display:inline-block;font-size:12.5px;font-weight:700;color:var(--crimson);border:1.5px solid var(--crimson);
 border-radius:4px;padding:2px 8px;margin:0 0 10px;background:var(--crimson-soft)}
.callout{background:var(--open-soft);border-inline-start:4px solid var(--open);border-radius:5px;padding:10px 14px;margin:12px 0;
 break-inside:avoid;page-break-inside:avoid}
.callout.lock{background:var(--lock-soft);border-inline-start-color:var(--lock)}
.callout.hold{background:var(--crimson-soft);border-inline-start-color:var(--crimson)}
.callout.plain{background:var(--surface);border-inline-start-color:var(--muted)}
.callout-title{font-weight:700;margin-bottom:4px;font-size:14px}
.callout ul,.callout ol{margin-bottom:0}
figure{margin:12px 0;min-width:0}
figcaption{font-size:13px;color:var(--muted);margin-top:6px;line-height:1.4;max-width:92ch}
.svg-frame{border:1px solid var(--border);border-radius:6px;background:#fcfdfd;padding:8px}
.svg-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.pan-hint{font-size:12.5px;color:var(--muted);margin:0 0 6px}
.pan-hint .swipe{display:none;font-weight:700;color:var(--fg)}
@media (max-width:899px){.pan-hint .swipe{display:inline}}
.detail-grid{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin:12px 0}
.detail-grid>*{min-width:0}
@media (min-width:900px){.detail-grid.two{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 .detail-grid.wide-narrow{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}}
.detail-grid figure{margin:0}
.stack>*+*{margin-top:12px}
table{width:100%;border-collapse:collapse;margin:10px 0 14px}
.table-scroll{overflow-x:auto}
@media (max-width:760px){table.access thead{display:none}table.access,table.access tbody,table.access tr,table.access td{display:block;width:auto}table.access tr{border:1px solid var(--border);border-radius:8px;margin:0 0 12px;padding:8px 12px;background:var(--bg)}table.access td{border:0;padding:3px 0}table.access td::before{content:attr(data-label) ": ";font-weight:700;color:var(--muted)}table.access td:first-child{font-size:17px}table.access td:first-child::before{content:"Outlet "}table.widths td:first-child::before{content:"Wall "}}
th,td{text-align:left;padding:6px 8px;font-size:13.5px;line-height:1.35;vertical-align:top;overflow-wrap:break-word}
th.num,td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
th{background:var(--primary);color:#fff;font-weight:700}
td{border-bottom:1px solid var(--border)}
tbody tr:nth-child(even){background:var(--surface)}
tr{break-inside:avoid;page-break-inside:avoid}
.ev{display:inline-block;font-size:10.5px;font-weight:700;line-height:1;padding:2px 5px;border-radius:3px;border:1px solid;
 vertical-align:1px;white-space:nowrap;letter-spacing:.02em}
.ev.rec{color:var(--fg);border-color:var(--fg);background:#fff}
.ev.lock{color:var(--lock);border-color:var(--lock);background:var(--lock-soft)}
.ev.model{color:var(--primary);border-color:var(--primary);background:#eef4f7}
.ev.obs{color:var(--muted);border-color:var(--muted);background:#fff}
.ev.inf{color:var(--muted);border-color:var(--muted);border-style:dashed;background:#fff}
.ev.prop{color:var(--open);border-color:var(--open);border-style:dashed;background:var(--open-soft)}
.ev.unk{color:var(--muted);border-color:var(--muted);border-style:dotted;background:var(--surface)}
.ev.hold{color:var(--crimson);border-color:var(--crimson);background:var(--crimson-soft)}
.cuu{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin:10px 0}
@media (min-width:900px){.cuu{grid-template-columns:repeat(3,minmax(0,1fr))}}
.cuu>div{border:1px solid var(--border);border-radius:6px;padding:10px 12px;background:#fff;min-width:0}
.cuu h3{margin:0 0 6px;font-size:14.5px}
.cuu ul{margin:0;padding-inline-start:18px}
.cuu li{font-size:13.5px}
.cards{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin:12px 0}
@media (min-width:820px){.cards{grid-template-columns:repeat(3,minmax(0,1fr))}}
.card{border:1px solid var(--border);border-radius:6px;padding:12px 14px;background:#fff;min-width:0}
.card h3{margin:0 0 4px;font-size:16px}
.card p{font-size:13.5px;margin:0 0 6px}
.card .go{font-weight:700}
.hero-pair{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin:10px 0 12px}
@media (min-width:760px){.hero-pair{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
.hero-pair figure{margin:0}
.hero-pair img{width:100%;height:210px;object-fit:cover;border:1px solid var(--border);border-radius:4px;background:var(--surface)}
.small{font-size:13px;color:var(--muted)}
.foot{font-size:12.5px;color:var(--muted);border-top:1px solid var(--border);margin-top:28px;padding-top:8px}
@media (max-width:640px){main.document-flow{padding:14px 12px 40px}h1{font-size:22px}h2{font-size:17px}}
@media print{.nav,.pan-hint{display:none!important}.svg-scroll{overflow:visible}main.document-flow{max-width:none;padding:0}
 .svg-frame svg{min-width:0!important}}
'''

EV_WORDS = {'rec': 'REC', 'lock': 'LOCKED', 'model': 'MODEL', 'obs': 'OBS', 'inf': 'INF', 'prop': 'PROPOSED',
            'unk': 'UNKNOWN', 'hold': 'HOLD'}

# Figures registered while a page is being built; written beside the page as
# stand-alone .svg files so a drawing can be opened on its own and zoomed.
FIGURES = []


def ev(kind, word=None):
    return f'<span class="ev {kind}">{word or EV_WORDS[kind]}</span>'


def fig(svg, caption, fid=None, scroll=True):
    inner = f'<div class="svg-scroll">{svg}</div>' if scroll else svg
    idattr = f' id="{fid}"' if fid else ''
    hint = ''
    if fid:
        FIGURES.append((fid, svg))
        hint = (f'<div class="pan-hint"><span class="swipe">↔ Swipe the drawing sideways to see all of it. </span>'
                f'<a href="figures/{fid}.svg">Open this drawing on its own</a> to zoom.</div>')
    # the hint sits above the drawing so a phone reader sees it before the cropped view
    return f'<figure class="svg-frame"{idattr}>{hint}{inner}<figcaption>{caption}</figcaption></figure>'


def standalone_svg(svg):
    """The same drawing as a stand-alone file: it fits the window and can be pinch-zoomed."""
    out = re.sub(r' style="[^"]*"', f' style="font-family:{FONT};background:#fcfdfd;max-width:100%;height:auto"', svg,
                 count=1)
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + out + '\n'


def write_page(dst, html_text):
    """Write the page and the stand-alone copies of its registered figures."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(html_text)
    fdir = dst.parent / 'figures'
    fdir.mkdir(exist_ok=True)
    names = []
    for fid, svg in FIGURES:
        (fdir / f'{fid}.svg').write_text(standalone_svg(svg))
        names.append(fid)
    FIGURES.clear()
    return names


def nav(here):
    items = [('index', 'Trim plans: start', '../index.html'), ('bedroom', 'Bedroom plan', '../bedroom/Unit4-Bedroom-Trim-Plan_R3_EN.html'),
             ('living-dining', 'Living &amp; Dining plan', '../living-dining/Unit4-Living-Dining-Trim-Plan_R2_EN.html'),
             ('hallway', 'Hallway study', '../hallway/Unit4_Hallway_Three-Wall_Design-Review_R4_EN.html')]
    out = []
    for key, label, href in items:
        if here == 'index':
            href = href.replace('../', '')
        if key == here:
            out.append(f'<span class="here">{label}</span>')
        else:
            out.append(f'<a href="{href}">{label}</a>')
    return '<nav class="nav" aria-label="Trim plan pages">' + ' · '.join(out) + '</nav>'


def legend(fid, study=False, schematic=False, new=True, outlets=None, history=False, open_label=False):
    """Line-meaning legend that survives monochrome printing."""
    items = [('ret', 'RETAINED: existing trim, stays')]
    if new:
        items.append(('new', 'NEW: locked design'))
    if schematic:
        items.append(('sch', 'NEW, width not taped yet'))
    if study:
        items.append(('study', 'OPEN: recommended, not yet accepted' if open_label else 'STUDY: proposed, not selected'))
    items += [('hold', 'HOLD or no-screw zone'), ('ctx', 'CONTEXT: furniture, not trim')]
    if history:
        items.append(('hist', 'HISTORY: earlier edition, reference only'))
    col_w = 250
    cols = 2
    rows = (len(items) + cols - 1) // cols
    ev_items = (('rec', 'REC', 'recorded in the project'), ('obs', 'OBS', 'seen in photo/drawing: verify'),
                ('inf', 'INF', 'worked out, not recorded'), ('prop', 'PROP', 'proposed, not accepted'),
                ('model', 'SCAN', 'from scan model, not taped'), ('prop', 'STUDY', 'proportion/design study'),
                ('unk', 'UNK', 'unknown: verify on site'))
    ev_rows = (len(ev_items) + cols - 1) // cols
    out_items = [('plate', 'new opening, on room circuit: horizontal in 4" gap'),
                 ('exist', 'existing opening (seen in photo, verify): horizontal'),
                 ('r1', 'new opening in 9-1/2" baseboard (Bath #13, before base set)'),
                 ('patch', 'unused existing hole ("patch over") or local patch')]
    out_items = [it for it in out_items if outlets and it[0] in outlets]
    w = 24 + col_w * cols
    h = 16 + rows * 26 + 24 + ev_rows * 24 + 6 + (26 + len(out_items) * 22 if out_items else 0)
    g = Svg(w, h, fid, 'Legend: what each line style, outlet symbol and evidence tag means')
    for i, (k, label) in enumerate(items):
        x = 12 + (i % cols) * col_w
        y = 10 + (i // cols) * 26
        if k == 'ret':
            g.rect(x, y, 34, 14, fill=f'url(#{fid}-ret)', stroke=C['ret'], sw=0.9)
        elif k == 'new':
            g.rect(x, y, 34, 14, fill=C['newfill'], stroke=C['primary'], sw=1.7)
        elif k == 'sch':
            g.rect(x, y, 34, 14, fill='#eaf2f5', stroke=C['primary'], sw=1.5, dash='9 4')
        elif k == 'study':
            g.rect(x, y, 34, 14, fill=C['opensoft'], stroke=C['open'], sw=1.5, dash='5 3')
        elif k == 'hold':
            g.rect(x, y, 34, 14, fill=f'url(#{fid}-hold)', stroke=C['crimson'], sw=1, dash='4 2')
        elif k == 'ctx':
            g.rect(x, y, 34, 14, fill='none', stroke=C['ctx'], sw=1.1, dash='2 3')
        elif k == 'hist':
            g.rect(x, y, 34, 14, fill='none', stroke=C['muted'], sw=1.1, dash='4 3')
        g.text(x + 42, y + 11.5, label, size=11.5)
    y0 = 16 + rows * 26 + 8
    g.text(12, y0 + 1, 'Evidence tags', size=11.5, weight=700)
    for i, (kind, word, expl) in enumerate(ev_items):
        x = 12 + (i % cols) * col_w
        y = y0 + 22 + (i // cols) * 24
        g.tag(x, y, word, kind=kind, size=10)
        g.text(x + 54, y, expl, size=11)
    if out_items:
        y1 = y0 + 22 + ev_rows * 24 + 4
        g.text(12, y1, 'Outlets and access', size=11.5, weight=700)
        for i, (k, label) in enumerate(out_items):
            y = y1 + 10 + i * 22
            if k == 'plate':
                g.rect(16, y + 2, 24, 12, fill='#ffffff', stroke=C['fg'], sw=1.2, rx=1.5)
                g.circle(24.5, y + 8, 1.2, fill=C['fg'])
                g.circle(31.5, y + 8, 1.2, fill=C['fg'])
            elif k == 'rec18':
                g.rect(23, y, 12, 16, fill='none', stroke=C['crimson'], sw=1.1, dash='2.5 2')
            elif k == 'exist':
                g.rect(14, y + 2, 24, 12, fill='#ffffff', stroke=C['muted'], sw=1.15, dash='3 2', rx=1.5)
                g.circle(22.5, y + 8, 1.1, fill=C['muted'])
                g.circle(29.5, y + 8, 1.1, fill=C['muted'])
                g.text(41, y + 12, '?', size=10.5, weight=700, fill=C['muted'])
            elif k == 'r1':
                g.rect(14, y + 2, 24, 12, fill='#ffffff', stroke=C['muted'], sw=1, dash='1.5 2.5', rx=1.5)
                g.circle(22.5, y + 8, 1.0, fill=C['muted'])
                g.circle(29.5, y + 8, 1.0, fill=C['muted'])
                g.text(41, y + 12, '?', size=10.5, weight=700, fill=C['muted'])
            elif k == 'patch':
                g.rect(16, y + 1, 24, 14, fill=C['opensoft'], stroke=C['open'], sw=1.3, dash='4 3')
            g.text(54, y + 12, label, size=11.5)
    return g.render()


def page(title, foot, body, lang='en', extra_css=''):
    css = CSS.replace('__FOOT__', foot.replace('"', "'"))
    return ('<!DOCTYPE html>\n<html lang="' + lang + '">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{esc(title)}</title>\n<style>{css}{extra_css}</style>\n</head>\n<body>\n<main class="document-flow">\n'
            + body + '\n</main>\n</body>\n</html>\n')
