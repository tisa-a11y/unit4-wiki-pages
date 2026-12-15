"""R14. Visual step-by-step kitchen hood exhaust guide (EN + ES; Guided = 4 pages, Builder = 5 pages)."""
from html import escape
import re

_NB_FRAC_RE = re.compile(r"(\b\d+-\d+/\d+″?|\b\d+/\d+″?|\b\d+″–\d+″|\b\d+-\d+/\d+″–\d+″)")


def nb(text: str) -> str:
    """Escape text and keep fractional inch dimensions together on one line."""
    escaped = escape(text)
    return _NB_FRAC_RE.sub(r'<span class="nb">\1</span>', escaped)


CSS = """
*{box-sizing:border-box}
html{scroll-padding-top:72px;background:#eef3f1;color:#142d39;font:16.5px/1.48 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}
body{margin:0}
a{color:#05635d;text-underline-offset:3px}
.nb{white-space:nowrap}
nav{position:sticky;top:0;z-index:5;background:#102e3d;color:#fff;padding:6px 10px;display:flex;justify-content:center;align-items:center;gap:5px}
nav a{color:inherit;text-decoration:none;line-height:1.2;font-weight:650;font-size:14.5px;border:0;border-radius:8px;display:inline-flex;align-items:center;min-height:44px;padding:6px 10px;white-space:nowrap}
nav a:hover,nav a[aria-current]{background:#c9f4e9;color:#103b40}
nav .other{border:1px solid #769398;margin-left:3px}
nav .lang{border:1px solid #9bd8cc;color:#d6faf2;font-weight:750}
main{max-width:1020px;margin:0 auto;padding:18px 16px 28px}
section.sheet{background:#fff;border:1px solid #cddbd7;padding:clamp(20px,3vw,32px);border-radius:16px;margin:0 0 22px}
header,footer{display:flex;justify-content:space-between;gap:10px;align-items:center}
header{color:#0f685e;font-size:14px;font-weight:750;letter-spacing:.06em;text-transform:uppercase}
header em{font-size:13px;font-weight:650;letter-spacing:0;text-transform:none;color:#7f3b18;background:#fff1de;padding:5px 10px;border-radius:999px;font-style:normal}
h1{font-size:clamp(25px,3.4vw,33px);line-height:1.12;letter-spacing:-.025em;margin:10px 0 6px;color:#102935}
.lead{font-size:16.5px;line-height:1.38;margin:0 0 14px;color:#355563;font-weight:450}
.prep-box{background:#eff9f6;border:1px solid #bde0d7;border-left:5px solid #0c6e62;border-radius:10px;padding:12px 15px;margin:0 0 15px}
.prep-box h2{font-size:16.5px;margin:0 0 7px;color:#0a5249}
.prep-box ol{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:5px}
.prep-box li{font-size:15px;line-height:1.38;color:#1b3b48}
.prep-box li strong{color:#0b4d45}
.parts-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:13px;margin:0 0 15px}
.part-card{background:#f8fbfa;border:1px solid #d1e0dc;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.part-media{background:#fff;padding:9px;display:flex;align-items:center;justify-content:center;height:168px;border-bottom:1px solid #e1ece9}
.part-media img{width:100%;height:100%;object-fit:contain;display:block}
.part-media svg{width:100%;height:100%;display:block}
.part-info{padding:10px 12px 11px;display:flex;flex-direction:column;gap:3px}
.part-info strong{font-size:15.5px;line-height:1.25;color:#102b37}
.part-info span{font-size:13.8px;line-height:1.3;color:#355664}
.safety{background:#fff4df;border-left:5px solid #c45f1d;color:#622e10;padding:12px 15px;border-radius:9px;font-size:15.5px;line-height:1.4;margin:4px 0 0}
.safety strong{color:#4d2108}
.steps{display:flex;flex-direction:column;gap:14px}
.step-card{display:grid;grid-template-columns:256px 1fr;gap:18px;align-items:center;background:#f9fcfb;border:1px solid #d3e1dd;border-radius:13px;padding:13px}
.step-visual{margin:0;border-radius:10px;overflow:hidden;border:1px solid #cfdeda;background:#fff;display:flex;flex-direction:column}
.step-visual>a{display:block;line-height:0}
.step-visual img.site-photo{display:block;width:100%;height:152px;object-fit:cover}
.step-visual img.attic{object-position:center 40%}
.step-visual img.roof{object-position:center 42%}
.step-visual svg{display:block;width:100%;height:auto;background:#f5faf8}
.step-visual figcaption{font-size:13px;line-height:1.3;padding:7px 9px;color:#274a59;background:#eff6f4;border-top:1px solid #d3e1dd}
.step-body{display:flex;flex-direction:column;gap:7px;min-width:0}
.step-head{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.step-badge{display:inline-flex;align-items:center;justify-content:center;background:#0c6e62;color:#fff;font-size:14px;font-weight:750;padding:4px 11px;border-radius:999px;white-space:nowrap}
.step-card h2{font-size:19px;line-height:1.22;margin:0;color:#102935;letter-spacing:-.01em}
.step-card p{margin:0;font-size:16px;line-height:1.44;color:#203f4d}
.step-card p strong{color:#0b4d45}
.ask-flag{background:#fff6e3;border:1px solid #e6c587;border-left:5px solid #c46a16;border-radius:9px;padding:9px 12px;font-size:14.8px;line-height:1.38;color:#522c0c;margin-top:2px}
.ask-flag strong{color:#472205}
.flag-pill{display:inline-block;background:#b8580e;color:#fff;font-size:12.5px;font-weight:800;letter-spacing:.03em;text-transform:uppercase;padding:2px 8px;border-radius:999px;margin-right:6px;vertical-align:1px}
svg text{font-family:-apple-system,BlinkMacSystemFont,Arial,sans-serif;font-weight:700;fill:#163949}
svg .teal{fill:#08665c}
svg .warm{fill:#8c3d19}
svg .blue{fill:#145680}
svg path,svg line,svg circle,svg rect{vector-effect:non-scaling-stroke}
.spec-table{width:100%;border-collapse:collapse;font-size:14.5px;margin:0 0 16px}
.spec-table th,.spec-table td{border-bottom:1px solid #d2e0dc;padding:7px 8px;text-align:left;vertical-align:top}
.spec-table th{background:#eaf5f2;color:#0e4f48;font-weight:750;font-size:14px}
.spec-table td.qty{font-weight:700;color:#0a5c53;white-space:nowrap}
.spec-table td.sku{color:#32515f;font-size:13.5px}
.checks-box{background:#f3f9f7;border:1px solid #c3dcd5;border-radius:12px;padding:14px 16px}
.checks-box h2{font-size:17.5px;margin:0 0 10px;color:#0c5149}
.checks-list{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
.checks-list li{font-size:14.5px;line-height:1.38;color:#1c3b48;padding-left:14px;position:relative}
.checks-list li::before{content:"•";position:absolute;left:0;color:#0c6e62;font-weight:700}
.refs{margin-top:12px;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14px}
.refs a{display:inline-flex;align-items:center;min-height:44px;padding:4px 2px}
footer{margin-top:16px;font-size:14.5px;border-top:1px solid #d1dfdb;padding-top:10px;flex-wrap:wrap;color:#3d5c69}
footer a{font-weight:650;display:inline-flex;align-items:center;min-height:44px;padding:4px 6px}
a:focus-visible{outline:3px solid #ec853a;outline-offset:2px}
.mini{display:none}
@media(prefers-color-scheme:dark){
 html{background:#10171a;color:#e7eff1}
 a{color:#7cd8cd}
 nav{background:#0b202b;color:#f1f6f5}
 nav a:hover,nav a[aria-current]{background:#7cd8cd;color:#0b202b}
 nav .other{border-color:#5f8790}
 nav .lang{border-color:#7cd8cd;color:#c9faf0}
 section.sheet{background:#172227;border-color:#314852}
 header{color:#7cd8cd}
 header em{background:#3c2616;color:#ffd5ae}
 h1{color:#f0f6f8}
 .lead{color:#bdd0d8}
 .prep-box{background:#162e32;border-color:#2d555d;border-left-color:#7cd8cd}
 .prep-box h2{color:#92e6db}
 .prep-box li{color:#d8e6eb}
 .prep-box li strong{color:#92e6db}
 .part-card{background:#1d2b31;border-color:#344e59}
 .part-media{background:#ffffff;border-bottom-color:#344e59}
 .part-info strong{color:#f0f6f8}
 .part-info span{color:#c0d3dc}
 .safety{background:#382414;border-left-color:#ee8e42;color:#ffe2c4}
 .safety strong{color:#fff0dc}
 .step-card{background:#1c2930;border-color:#324a54}
 .step-visual{border-color:#3b5662;background:#f5faf8}
 .step-visual figcaption{background:#e5efec;color:#1b3b49;border-top-color:#c6d8d3}
 .step-badge{background:#7cd8cd;color:#0b242a}
 .step-card h2{color:#f1f7f9}
 .step-card p{color:#d8e5ea}
 .step-card p strong{color:#8ce5da}
 .ask-flag{background:#382613;border-color:#755029;border-left-color:#f09843;color:#ffe6c8}
 .ask-flag strong{color:#fff3e2}
 .flag-pill{background:#f09843;color:#1f1104}
 .spec-table th{background:#173539;color:#92e6db;border-bottom-color:#2e555d}
 .spec-table td{border-bottom-color:#2c434d;color:#dce8ec}
 .spec-table td.qty{color:#8ce5da}
 .spec-table td.sku{color:#b1cad4}
 .checks-box{background:#162e32;border-color:#2d555d}
 .checks-box h2{color:#92e6db}
 .checks-list li{color:#d8e6eb}
 .checks-list li::before{color:#7cd8cd}
 footer{border-top-color:#314852;color:#acc2cb}
}
@media(max-width:740px){
 html{font-size:16px;scroll-padding-top:60px}
 main{padding:8px 8px 20px}
 section.sheet{padding:14px;border-radius:12px;margin-bottom:14px}
 nav{gap:2px;padding:4px 3px}
 nav a{font-size:12px;padding:6px 4px}
 nav .other{margin-left:1px}
 .mini{display:inline}
 .wide{display:none}
 header{font-size:12px;flex-wrap:wrap;gap:6px}
 header em{font-size:12px;padding:4px 8px}
 h1{font-size:23px}
 .lead{font-size:15px;margin-bottom:12px}
 .prep-box{padding:10px 12px;margin-bottom:12px}
 .prep-box h2{font-size:15px}
 .prep-box li{font-size:14px}
 .parts-grid{grid-template-columns:1fr 1fr;gap:10px}
 .part-media{height:122px;padding:8px}
 .part-info{padding:8px 9px 10px}
 .part-info strong{font-size:14px}
 .part-info span{font-size:12.8px}
 .safety{font-size:14.5px;padding:11px 12px}
 .step-card{grid-template-columns:1fr;gap:12px;padding:12px}
 .step-visual img.site-photo{height:176px}
 .step-card h2{font-size:17.5px}
 .step-card p{font-size:15.5px}
 .ask-flag{font-size:14.2px;padding:9px 11px}
 .spec-table{font-size:13px}
 .spec-table th,.spec-table td{padding:6px 5px}
 footer{font-size:13.5px}
}
@media(max-width:395px){
 nav a{font-size:11.2px;padding:6px 3.5px}
}
@page{size:letter;margin:.34in}
@media print{
 *{print-color-adjust:exact;-webkit-print-color-adjust:exact}
 html,body,main{background:#fff;color:#142d39;margin:0;padding:0;font:10pt/1.3 Arial,sans-serif}
 nav,.screen{display:none!important}
 section.sheet{background:#fff;border:0;padding:0;margin:0;break-after:page;border-radius:0}
 section.sheet:last-child{break-after:auto}
 header{color:#0f685e;font-size:8.5pt}
 header em{background:#fff1de;color:#7f3b18;font-size:8.5pt;padding:3px 8px}
 h1{font-size:17.5pt;margin:4px 0 4px;color:#102935}
 .lead{font-size:9.6pt;margin:0 0 8px;color:#355563}
 .prep-box{background:#eff9f6;border:1px solid #bde0d7;border-left:4px solid #0c6e62;padding:7px 10px;margin:0 0 9px;break-inside:avoid}
 .prep-box h2{font-size:9.8pt;margin:0 0 4px;color:#0a5249}
 .prep-box ol{gap:3px;padding-left:17px}
 .prep-box li{font-size:8.8pt;line-height:1.28;color:#1b3b48}
 .parts-grid{grid-template-columns:repeat(3,1fr);gap:9px;margin:0 0 9px}
 .part-card{background:#f8fbfa;border:1px solid #c9dad6;border-radius:8px;break-inside:avoid}
 .part-media{height:126px;padding:6px;background:#fff;border-bottom-color:#dde8e5}
 .part-info{padding:6px 8px 7px}
 .part-info strong{font-size:9.3pt;color:#102b37}
 .part-info span{font-size:8.4pt;line-height:1.24;color:#355664}
 .safety{background:#fff4df;border-left:4px solid #c45f1d;color:#622e10;padding:7px 10px;font-size:9.2pt;margin:4px 0 0;break-inside:avoid}
 .steps{gap:10px}
 .step-card{grid-template-columns:238px 1fr;gap:13px;padding:9px 11px;border-radius:10px;background:#f9fcfb;border:1px solid #cddcd8;break-inside:avoid}
 .step-visual{border-color:#c8dad5;background:#fff}
 .step-visual img.site-photo{height:136px}
 .step-visual svg{width:236px;height:136px;background:#f5faf8}
 .step-visual figcaption{font-size:8.2pt;padding:4px 7px;background:#eff6f4;color:#274a59}
 .step-badge{background:#0c6e62;color:#fff;font-size:8.5pt;padding:2px 8px}
 .step-card h2{font-size:10.8pt;color:#102935}
 .step-card p{font-size:9.3pt;line-height:1.31;color:#203f4d}
 .ask-flag{background:#fff6e3;border:1px solid #e6c587;border-left:4px solid #c46a16;padding:6px 9px;font-size:8.8pt;line-height:1.28;color:#522c0c}
 .flag-pill{background:#b8580e;color:#fff;font-size:8.2pt;padding:1.5px 6px}
 section.dense-4 .lead{margin-bottom:7px}
 section.dense-4 .steps{gap:7px}
 section.dense-4 .step-card{padding:7.5px 10px;gap:12px}
 section.dense-4 .step-visual svg{width:236px;height:132px}
 section.dense-4 .step-card h2{font-size:10.4pt}
 section.dense-4 .step-card p{font-size:9.0pt;line-height:1.28}
 .spec-table{font-size:8.6pt;margin:0 0 10px}
 .spec-table th,.spec-table td{padding:4.5px 6px}
 .spec-table th{font-size:8.6pt;background:#eaf5f2;color:#0e4f48}
 .spec-table td.sku{font-size:8.3pt}
 .checks-box{padding:10px 12px;background:#f3f9f7;border:1px solid #c3dcd5;break-inside:avoid}
 .checks-box h2{font-size:10.5pt;margin:0 0 6px}
 .checks-list{gap:5px}
 .checks-list li{font-size:8.8pt;line-height:1.3}
 footer{margin-top:8px;padding-top:5px;font-size:8.4pt;border-top-color:#cbd9d5;color:#3d5c69}
 footer a{min-height:0;padding:0;display:inline;text-decoration:none}
}
"""


def svg_wrap(key: str, title: str, body: str, vb: str = "0 0 320 190") -> str:
    return (
        f'<svg viewBox="{vb}" role="img" aria-label="{escape(title)}">'
        f'<defs><marker id="{key}" markerWidth="7" markerHeight="7" refX="5.5" refY="3.5" orient="auto">'
        f'<path d="M0 0L7 3.5 0 7Z" fill="#08665c"/></marker></defs>'
        f'<g stroke="#2d5061" stroke-width="1.8" fill="none" stroke-linejoin="round" stroke-linecap="round">'
        + body.replace("__ARROW__", f'marker-end="url(#{key})"')
        + "</g></svg>"
    )


def txt(x: int, y: int, s: str, cls: str = "", size: int = 16, anchor: str = "start") -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    anc_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text x="{x}" y="{y}" font-size="{size}"{cls_attr}{anc_attr} stroke="none">{escape(s)}</text>'


def supplies_card_svg(es: bool = False) -> str:
    body = (
        '<circle cx="47" cy="40" r="22" fill="#d5e1e6"/>'
        '<circle cx="47" cy="40" r="10" fill="#ffffff"/>'
        '<path d="M62 54 L76 62" stroke="#5c7684" stroke-width="5"/>'
        '<circle cx="47" cy="24" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="62" cy="40" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="47" cy="56" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="32" cy="40" r="2" fill="#2d5061" stroke="none"/>'
        '<g fill="#738c99">'
        '<rect x="108" y="24" width="12" height="7" rx="1"/>'
        '<path d="M111 31 V55 L114 60 L117 55 V31 Z" fill="#b4c5cd"/>'
        '<rect x="126" y="28" width="12" height="7" rx="1"/>'
        '<path d="M129 35 V57 L132 62 L135 57 V35 Z" fill="#b4c5cd"/>'
        '<rect x="144" y="24" width="12" height="7" rx="1"/>'
        '<path d="M147 31 V55 L150 60 L153 55 V31 Z" fill="#b4c5cd"/>'
        "</g>"
        '<ellipse cx="210" cy="40" rx="22" ry="18" fill="#c7d9de"/>'
        '<ellipse cx="210" cy="40" rx="10" ry="8" fill="#ffffff"/>'
        '<path d="M228 48 L248 56 L242 64 L218 56 Z" fill="#dff0ed"/>'
        '<path d="M44 106 H94 L89 138 H49 Z" fill="#2f3942"/>'
        '<rect x="41" y="100" width="56" height="8" rx="2" fill="#4f5d69"/>'
        '<path d="M48 100 C48 88 90 88 90 100" stroke="#4f5d69" stroke-width="2"/>'
        '<rect x="148" y="106" width="44" height="28" rx="4" fill="#f7cf46" stroke="#a67c14"/>'
        '<path d="M158 106 V134 M168 106 V134 M178 106 V134 M148 115 H192 M148 124 H192" stroke="#b58918" stroke-width="1"/>'
        '<rect x="206" y="108" width="14" height="30" rx="2" fill="#d4e3e8"/>'
        '<path d="M209 108 L213 94 L217 108 Z" fill="#2f3942"/>'
        + txt(47, 81, "Fleje" if es else "Strap", size=14, anchor="middle")
        + txt(132, 81, "Pijas" if es else "Screws", size=14, anchor="middle")
        + txt(210, 81, "Cinta alum." if es else "Foil tape", size=14, anchor="middle")
        + txt(68, 156, "Cemento" if es else "Roof cement", size=14, anchor="middle")
        + txt(188, 156, "Malla y sello" if es else "Mesh & caulk", size=14, anchor="middle")
    )
    title = (
        "Insumos: fleje metálico, pijas cortas, cinta de aluminio, cemento asfáltico, malla amarilla y sellador."
        if es
        else "Supplies: metal strap, short screws, silver foil tape, black roof cement, yellow mesh, and caulk."
    )
    return svg_wrap("sup", title, body, vb="0 0 260 165")


def step2_svg(es: bool = False) -> str:
    body = (
        '<rect x="18" y="34" width="26" height="122" rx="2" fill="#dfb987"/>'
        '<rect x="276" y="34" width="26" height="122" rx="2" fill="#dfb987"/>'
        '<rect x="44" y="54" width="232" height="24" fill="#f0d8b2"/>'
        '<path d="M124 118 V66 H84 M196 118 V66 H236" stroke="#597280" stroke-width="6.5"/>'
        '<circle cx="160" cy="118" r="36" fill="#ffffff" stroke="#08665c" stroke-width="4.5"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3.2" fill="#173847" stroke="none"/>'
            for x, y in [
                (31, 61), (31, 71), (289, 61), (289, 71),
                (94, 66), (110, 66), (210, 66), (226, 66),
                (124, 108), (124, 128), (196, 108), (196, 128),
            ]
        )
        + '<path d="M210 29 L196 52 M114 166 L123 136 M206 166 L197 136" stroke="#537280" stroke-width="1.4"/>'
        + txt(14, 24, "Viga plafón" if es else "Ceiling beam")
        + txt(212, 24, "Bloque 2×4" if es else "2×4 block", anchor="middle")
        + txt(160, 123, "Tubo 6″" if es else "6″ pipe", cls="teal", size=15, anchor="middle")
        + txt(160, 182, "2 flejes metálicos" if es else "2 metal straps", cls="teal", anchor="middle")
    )
    title = (
        "Vista superior de un bloque 2x4 atornillado entre dos vigas del plafón con dos flejes metálicos sosteniendo el tubo de 6 pulgadas."
        if es
        else "Top view of a 2x4 block screwed between two ceiling beams with two metal straps holding the 6-inch pipe."
    )
    return svg_wrap("s2", title, body)


def step3_svg(es: bool = False) -> str:
    body = (
        '<rect x="12" y="10" width="296" height="10" fill="#e6cfa9"/>'
        '<rect x="14" y="20" width="60" height="34" rx="2" fill="#d7ae78"/>'
        '<rect x="102" y="10" width="54" height="170" fill="#dff3ee" stroke="#2d5061"/>'
        '<path d="M74 33 H162 V43 H74 Z" fill="#7c96a3"/>'
        '<circle cx="64" cy="38" r="3.5" fill="#173847" stroke="none"/>'
        '<rect x="106" y="84" width="46" height="46" rx="3" fill="#bce8dc" stroke="#08665c" stroke-width="2"/>'
        '<path d="M129 116 L113 94 M129 116 L145 94" stroke="#08665c" stroke-width="2.6"/>'
        '<circle cx="129" cy="116" r="3.2" fill="#08665c" stroke="none"/>'
        '<path d="M129 156 V64" stroke="#08665c" stroke-width="3" __ARROW__/>'
        + txt(14, 74, "Viga techo" if es else "Roof beam")
        + txt(172, 44, "Fleje arriba" if es else "Top strap")
        + txt(172, 104, "Compuerta 6″" if es else "Spring flapper", cls="teal")
        + txt(168, 132, "FLECHA ARRIBA ↑" if es else "ARROW UP ↑", cls="teal", size=15)
    )
    title = (
        "Vista lateral de la compuerta con resorte de 6 pulgadas dentro del tubo con la flecha hacia arriba y un fleje superior al costado de la viga."
        if es
        else "Side view of the 6-inch spring flapper inside the attic pipe with arrow pointing up and one top strap screwed to the side of a roof beam."
    )
    return svg_wrap("s3", title, body)


def step5_svg(es: bool = False) -> str:
    body = (
        # Wood roof boards band (leaves clean top y=0..34 and bottom y=152..190 label strips with zero overlay!)
        '<rect x="14" y="34" width="292" height="114" rx="4" fill="#f1e4ce"/>'
        '<path d="M14 62 H306 M14 91 H306 M14 120 H306" stroke="#d5c09e" stroke-width="1.2"/>'
        # Two roof beams clear on left and right
        '<rect x="24" y="34" width="26" height="114" fill="#cfa36d"/>'
        '<rect x="270" y="34" width="26" height="114" fill="#cfa36d"/>'
        # Outer 14x14 cone base footprint preview showing wide metal flange coverage
        '<rect x="100" y="39" width="120" height="104" rx="4" fill="#e3f0ec" fill-opacity="0.6" stroke="#5b827b" stroke-width="1.5" stroke-dasharray="5 4"/>'
        # 6-1/2 to 7 inch traced cut circle (dashed)
        '<circle cx="160" cy="91" r="36" fill="#ffffff" stroke="#08665c" stroke-width="2.8" stroke-dasharray="6 4"/>'
        # Inner 6-inch pipe reference circle showing 1/4 to 1/2 in gap all around
        '<circle cx="160" cy="91" r="28" fill="#f4fbf9" stroke="#85b5ac" stroke-width="1.4"/>'
        # 1/2-inch starter drill hole on inside bottom-left edge of traced cut line
        '<circle cx="137" cy="113" r="5" fill="#c45f1d" stroke="#ffffff" stroke-width="1.2"/>'
        # Clean Sawzall/jigsaw blade cutting along top-right edge of circle
        '<path d="M193 77 L218 68 L221 76 L195 84 Z" fill="#2d5061" stroke="none"/>'
        '<rect x="217" y="63" width="28" height="15" rx="4" fill="#173847"/>'
        # Clean leader lines out to margin labels (zero text overlaying wood or circle!)
        '<path d="M37 34 V27 M210 39 L224 27 M134 118 L104 158 M182 121 L212 158" stroke="#537280" stroke-width="1.5"/>'
        + txt(14, 23, "Viga azotea" if es else "Roof beam", size=15)
        + txt(306, 23, "Base cono 14″×14″" if es else "14″×14″ cone base", size=15, anchor="end")
        + txt(160, 96, "6″", cls="teal", size=15, anchor="middle")
        + txt(14, 176, "Broca inicial 1/2″" if es else "1/2″ starter hole", cls="warm", size=15)
        + txt(306, 176, "Corte 6-1/2″–7″" if es else "6-1/2″–7″ cut", cls="teal", size=15, anchor="end")
    )
    title = (
        "Vista superior sin texto encima: trazar un círculo de 6-1/2 a 7 pulgadas alrededor del tubo de 6 pulgadas, hacer un barreno inicial de 1/2 pulgada en el borde interior y cortar dentro de la base de 14x14 del cono."
        if es
        else "Top view with clear margin labels: trace a 6-1/2 to 7 inch circle around the 6-inch pipe, drill a 1/2-inch starter hole on the inside edge, and cut inside the 14x14 cone base."
    )
    return svg_wrap("s5", title, body)


def step6_svg(es: bool = False) -> str:
    body = (
        '<rect x="12" y="148" width="296" height="16" fill="#dfb987"/>'
        '<rect x="92" y="148" width="40" height="36" fill="#c7dae0"/>'
        '<path d="M72 146 L90 84 H134 L152 146 Z" fill="#bcd1da"/>'
        '<path d="M56 146 H168" stroke="#2d5061" stroke-width="4.5"/>'
        '<rect x="92" y="46" width="40" height="102" fill="#9de2d0" fill-opacity="0.72" stroke="#08665c" stroke-width="2.2"/>'
        '<path d="M74 46 H84 M74 84 H84 M78 46 V84" stroke="#08665c" stroke-width="2"/>'
        '<rect x="90" y="29" width="44" height="10" fill="#bcd1da"/>'
        '<rect x="92" y="19" width="40" height="10" fill="#eef6f4" stroke-dasharray="2 2"/>'
        '<path d="M72 19 L112 7 L152 19 Z" fill="#98b4c0"/>'
        '<path d="M150 22 L166 22 M136 66 L166 66 M146 116 L166 116 M136 172 L166 172" stroke="#537280" stroke-width="1.4"/>'
        + txt(170, 28, "Gorro con malla" if es else "Rain cap", size=15)
        + txt(170, 72, "Sale 4″–6″" if es else "Sticks up 4″–6″", cls="teal", size=15)
        + txt(170, 122, "Cono de 12″" if es else "12″ tall cone", size=15)
        + txt(170, 178, "Tubo inferior" if es else "Lower pipe", size=15)
    )
    title = (
        "Vista lateral del cono alto de 12 pulgadas con el tubo superior saliendo de 4 a 6 pulgadas arriba del cono y el gorro encima."
        if es
        else "Side view of the 12-inch tall roof cone with the green top pipe sticking up 4 to 6 inches above it and the rain cap on top."
    )
    return svg_wrap("s6", title, body)


def step7_svg(es: bool = False) -> str:
    body = (
        '<rect x="12" y="138" width="296" height="22" fill="#dfb987"/>'
        '<path d="M12 135 H308" stroke="#2e3740" stroke-width="5"/>'
        '<rect x="82" y="22" width="38" height="156" fill="#d8edf1"/>'
        '<path d="M62 131 L80 54 H122 L140 131 Z" fill="#b9ced7"/>'
        '<path d="M40 131 H162" stroke="#2d5061" stroke-width="4.5"/>'
        '<path d="M18 133 L42 125 H68 M134 125 H160 L186 133" stroke="#2c353e" stroke-width="7"/>'
        '<path d="M24 131 L44 125 H66 M136 125 H158 L180 131" stroke="#f7ca38" stroke-width="3" stroke-dasharray="6 3"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3.2" fill="#77848a" stroke="none"/>'
            for x, y in [
                (198, 130), (208, 128), (218, 130), (229, 129),
                (240, 130), (252, 128), (264, 130), (276, 129),
                (288, 130), (299, 129),
            ]
        )
        + '<path d="M128 52 L148 44 M156 120 L166 94" stroke="#537280" stroke-width="1.4"/>'
        + txt(154, 48, "Cono 12″" if es else "12″ cone")
        + txt(138, 86, "Cemento + malla 6″" if es else "Cement + yellow mesh", cls="warm", size=15)
        + txt(248, 117, "Grava" if es else "Gravel")
        + txt(206, 180, "Techo madera" if es else "Wood roof", size=15)
    )
    title = (
        "Corte mostrando la base plana sellada con cemento asfáltico en frío y malla amarilla, con la grava limpia alrededor."
        if es
        else "Cross-section showing the flat metal base sealed in black roof cement and yellow mesh with gravel pushed back outside."
    )
    return svg_wrap("s7", title, body)


def step8_svg(es: bool = False) -> str:
    body = (
        '<path d="M56 184 L70 124 H104 L118 184 Z" fill="#b9ced7"/>'
        '<rect x="70" y="54" width="34" height="130" fill="#d8edf1"/>'
        '<path d="M64 120 L70 107 H104 L110 120 Z" fill="#7c97a4"/>'
        '<path d="M69 105 H105" stroke="#08665c" stroke-width="5"/>'
        '<rect x="68" y="46" width="38" height="15" fill="#bcd1da"/>'
        '<circle cx="75" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<circle cx="87" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<circle cx="99" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<rect x="70" y="30" width="34" height="16" fill="#eef6f4" stroke-dasharray="2 2"/>'
        '<path d="M78 30 V46 M87 30 V46 M96 30 V46 M70 38 H104" stroke="#64808c" stroke-width="1"/>'
        '<path d="M48 30 L87 10 L126 30 Z" fill="#96b2bf"/>'
        '<path d="M110 42 L120 42 M109 104 L120 100 M112 117 L120 134" stroke="#537280" stroke-width="1.4"/>'
        + txt(124, 46, "Gorro · 3 pijas" if es else "Screened cap · 3 screws", size=15)
        + txt(124, 104, "Sellador negro" if es else "Black caulk", cls="teal", size=15)
        + txt(124, 142, "Collarín 6″" if es else "Storm ring", size=15)
    )
    title = (
        "Detalle del collarín ajustado arriba del cono con sellador negro en su borde superior y el gorro con malla atornillado arriba."
        if es
        else "Close-up showing the storm ring clamped above the cone with black caulk on its top edge and the screened rain cap screwed on top."
    )
    return svg_wrap("s8", title, body)


def step9_svg(es: bool = False) -> str:
    body = (
        '<circle cx="76" cy="86" r="46" fill="#ffffff" stroke="#2d5061" stroke-width="2.2"/>'
        '<circle cx="76" cy="86" r="40" fill="none" stroke="#5aa191" stroke-width="1.6"/>'
        '<circle cx="76" cy="43" r="5" fill="#08665c" stroke="none"/>'
        '<circle cx="38" cy="108" r="5" fill="#08665c" stroke="none"/>'
        '<circle cx="114" cy="108" r="5" fill="#08665c" stroke="none"/>'
        '<rect x="190" y="28" width="58" height="118" fill="#d3e3e8"/>'
        '<rect x="212" y="28" width="14" height="118" fill="#bce8dc" stroke="#08665c" stroke-dasharray="4 3"/>'
        '<rect x="180" y="68" width="78" height="36" rx="2" fill="#9edfd0" fill-opacity="0.88" stroke="#08665c" stroke-width="2"/>'
        '<path d="M180 86 H258" stroke="#2d5061" stroke-width="1.8" stroke-dasharray="5 3"/>'
        + txt(219, 20, "Costura lateral" if es else "Side seam", cls="teal", size=15, anchor="middle")
        + txt(76, 174, "3 pijas cortas" if es else "3 short screws", size=15, anchor="middle")
        + txt(219, 174, "Cinta aluminio" if es else "Silver foil tape", cls="teal", size=15, anchor="middle")
    )
    title = (
        "Vista frontal de tres pijas cortas repartidas en la unión y vista lateral de la cinta de aluminio sellando unión y costura."
        if es
        else "End view of three short screws spaced around a pipe joint and side view of silver foil tape sealing the joint and side seam."
    )
    return svg_wrap("s9", title, body)


def step10_svg(es: bool = False) -> str:
    body = (
        '<rect x="12" y="66" width="128" height="10" fill="#dfb987"/>'
        '<rect x="66" y="14" width="32" height="162" fill="#d8edf1"/>'
        '<path d="M52 66 L64 26 H100 L112 66 Z" fill="#b9ced7"/>'
        '<path d="M14 38 L30 34" stroke="#145680" stroke-width="4.5"/>'
        '<path d="M34 34 Q46 28 56 42 M35 40 Q45 38 54 52 M36 46 Q44 48 50 60" stroke="#2d87ba" stroke-width="2" stroke-dasharray="3 3"/>'
        '<circle cx="118" cy="96" r="13" fill="#c7f0e4" stroke="#08665c" stroke-width="2"/>'
        '<path d="M112 96 L116 101 L125 91" stroke="#08665c" stroke-width="2.6"/>'
        '<rect x="12" y="136" width="128" height="10" fill="#e5d5bc"/>'
        '<circle cx="64" cy="136" r="4.5" fill="#c95922" stroke="none"/>'
        '<circle cx="100" cy="136" r="4.5" fill="#c95922" stroke="none"/>'
        '<rect x="52" y="146" width="60" height="10" rx="2" fill="#8fa7b3"/>'
        + txt(148, 44, "Prueba con agua" if es else "Hose test on roof", cls="blue", size=15)
        + txt(148, 101, "Revisar seco abajo" if es else "Watch dry in attic", cls="teal", size=15)
        + txt(148, 156, "Sellador + anillo 6″" if es else "Caulk + trim ring", size=15)
    )
    title = (
        "Prueba con agua de manguera alrededor del cono revisando seco en el ático, y sellador cortafuego con anillo de 6 pulgadas en el plafón."
        if es
        else "Hose water test around the roof cone while watching dry inside the attic, and fireblock caulk plus trim ring at the kitchen ceiling."
    )
    return svg_wrap("s10", title, body)


def site_photo(name: str, caption: str, alt: str) -> str:
    return (
        f'<figure class="step-visual">'
        f'<a href="assets/{name}.jpg" target="_blank" rel="noopener">'
        f'<img class="site-photo {name}" src="assets/{name}-preview.jpg" alt="{escape(alt)}">'
        f"</a>"
        f"<figcaption>{nb(caption)}</figcaption>"
        f"</figure>"
    )


def diagram_box(svg_html: str) -> str:
    return f'<figure class="step-visual">{svg_html}</figure>'


def get_parts_cards(es: bool = False):
    if es:
        return [
            (
                "img",
                "assets/component-reference/round-metal-duct-example.jpg",
                "Tramos de tubo redondo de lámina galvanizada de 6 pulgadas",
                "Tubo redondo de lámina de 6″",
                "Pared sencilla cal. 26 · ~12–14 pies estimados (menos 1 tramo ya en obra — cortar a medida)",
            ),
            (
                "img",
                "assets/component-reference/spring-damper.jpg",
                "Compuerta redonda con resorte de 6 pulgadas",
                "Compuerta con resorte de 6″",
                "1 pieza · va dentro del tubo en el ático",
            ),
            (
                "img",
                "assets/component-reference/tall-cone-flashing.jpg",
                "Cono alto metálico de 12 pulgadas con base plana para azotea",
                "Cono alto de 12″ para azotea plana",
                "1 pieza · para tubo sencillo de 6″ (no B-vent)",
            ),
            (
                "img",
                "assets/component-reference/storm-collar.jpg",
                "Collarín metálico contra lluvia de 6 pulgadas",
                "Collarín metálico contra lluvia de 6″",
                "1 pieza · sella el tubo arriba del cono",
            ),
            (
                "img",
                "assets/component-reference/screened-rain-cap.jpg",
                "Gorro contra lluvia de 6 pulgadas con malla",
                "Gorro contra lluvia con malla de 6″",
                "1 pieza · con malla de 1/4″ arriba",
            ),
            (
                "svg",
                None,
                None,
                "Cemento de techo, malla e insumos",
                "Cemento asfáltico en frío, malla amarilla 6″, sellador negro, cinta aluminio, fleje, pijas 1/2″, sellador cortafuego, anillo 6″ y 1 segueta económica para madera/chapopote",
            ),
        ]
    return [
        (
            "img",
            "assets/component-reference/round-metal-duct-example.jpg",
            "6-inch round metal pipe sections showing crimped end",
            "6″ round metal pipe",
            "Single-wall 26-ga · ~12–14 ft estimated (minus 1 section on site — cut to fit)",
        ),
        (
            "img",
            "assets/component-reference/spring-damper.jpg",
            "6-inch round metal spring flapper",
            "6″ spring flapper",
            "1 piece · goes inside attic pipe",
        ),
        (
            "img",
            "assets/component-reference/tall-cone-flashing.jpg",
            "12-inch tall flat-roof metal cone flashing on flat base",
            "12″ tall flat-roof cone",
            "1 piece · fits 6″ single-wall pipe (not B-vent)",
        ),
        (
            "img",
            "assets/component-reference/storm-collar.jpg",
            "6-inch metal storm ring",
            "6″ metal storm ring",
            "1 piece · seals around pipe above cone",
        ),
        (
            "img",
            "assets/component-reference/screened-rain-cap.jpg",
            "6-inch rain cap with bird screen",
            "6″ rain cap with screen",
            "1 piece · 1/4″ bird screen on top",
        ),
        (
            "svg",
            None,
            None,
            "Roof cement, mesh & supplies",
            "Black roof cement, 6″ yellow mesh, black roof caulk, foil tape, metal strap, 1/2″ screws, fire caulk, 6″ trim ring & 1 spare wood/demo blade (for tar)",
        ),
    ]


def build_step_pages(es: bool = False):
    if es:
        return [
            {
                "badge": "Pasos 1–3",
                "title": "Sube el tubo recto y carga su peso",
                "lead": "Alinea la subida en el ático, apoya el tubo en un bloque 2×4 y coloca la compuerta con resorte.",
                "dense": False,
                "steps": [
                    (
                        1,
                        site_photo(
                            "attic",
                            "Ático Depto. 4 — el tubo nuevo sube justo a la derecha de estos dos tubos viejos",
                            "Ático mostrando los dos tubos metálicos viejos y las vigas de madera",
                        ),
                        "Marca la línea recta arriba junto a los tubos viejos",
                        (
                            "Apunta un láser o plomada recto hacia arriba desde la salida de la campana por el hoyo del plafón. "
                            "En el ático, el tubo nuevo de 6″ sube <strong>justo a la derecha de los dos tubos viejos</strong> — "
                            "nunca te conectes a ellos y deja libre la caja eléctrica de la pared."
                        ),
                        "",
                    ),
                    (
                        2,
                        diagram_box(step2_svg(True)),
                        "Atornilla un bloque 2×4 entre vigas y sujeta el tubo",
                        (
                            "Corta un bloque de madera 2×4 justo entre dos vigas del plafón junto al tubo y atorníllalo "
                            "(lejos de cables viejos; nunca cortes las vigas). Cierra la costura del tubo con la "
                            "<strong>punta angosta corrugada hacia ARRIBA</strong> y atornilla dos flejes metálicos del tubo al "
                            "2×4 para que la madera — <strong>no la campana</strong> — cargue el peso."
                        ),
                        "",
                    ),
                    (
                        3,
                        diagram_box(step3_svg(True)),
                        "Coloca la compuerta de 6″ y un fleje guía arriba",
                        (
                            "Mete la compuerta con resorte de 6″ en el tubo del ático donde se alcance fácil, con la "
                            "<strong>flecha apuntando hacia ARRIBA</strong>, y mueve las aletas con la mano para ver que abran libremente. "
                            "Pon un fleje metálico más arriba atornillado al <strong>costado de una viga de la azotea</strong> "
                            "para que el tubo no se mueva (nunca atornilles hacia las tablas del techo)."
                        ),
                        "",
                    ),
                ],
            },
            {
                "badge": "Pasos 4–6",
                "title": "Abre el hoyo en la azotea y presenta el tubo",
                "lead": "Trabaja en día seco. Retira la grava hasta ver el chapopote negro, abre el hoyo redondo y presenta el cono antes del cemento.",
                "dense": False,
                "steps": [
                    (
                        4,
                        site_photo(
                            "roof",
                            "Azotea de chapopote y grava — despeja la grava 12″ hasta el chapopote limpio",
                            "Azotea plana de chapopote y grava del Depto. 4",
                        ),
                        "Despeja la grava suelta 12″ alrededor en día seco",
                        (
                            "Solo abre la azotea en clima seco, y revisa primero desde el ático que el punto libre las vigas "
                            "y tenga madera seca y firme. Arriba en la azotea, retira la grava suelta unas 12″ alrededor de "
                            "tu marca hasta llegar al chapopote negro firme."
                        ),
                        "",
                    ),
                    (
                        5,
                        diagram_box(step5_svg(True)),
                        "Abre un hoyo de 6-1/2″ a 7″ (sin broca sierra grande)",
                        (
                            "Pon una lona abajo y pasa una broca guía desde el ático. Centra un tramo del tubo de 6″ sobre la marca, "
                            "traza un círculo <strong>1/4″ a 1/2″ más ancho todo alrededor (6-1/2″ a 7″ de diámetro)</strong>, haz "
                            "<strong>un barreno inicial de 1/2″</strong> en el borde interior de la línea con una broca normal y corta "
                            "alrededor con <strong>sierra sable (Sawzall) o caladora</strong> usando una segueta económica de madera/demolición "
                            "que no importe llenar de chapopote (no compres ni uses broca sierra de 6-1/2″: se tapa al instante con el chapopote "
                            "pegajoso y patea fuerte en las tablas gruesas de 1″ de 1906). <strong>El corte no necesita quedar perfecto:</strong> "
                            "esa holgura de 1/4″–1/2″ deja que la costura del tubo suba sin atorarse, y la base plana de 14″×14″ del cono más "
                            "el cemento cubren todo — solo mantén el hoyo <strong>menor a 7-1/2″</strong> para que la base apoye en madera firme "
                            "y <strong>nunca cortes una viga</strong>."
                        ),
                        (
                            '<div class="ask-flag"><span class="flag-pill">Pregúntale a John</span>'
                            "<strong>Pregúntale a John específicamente qué sierra y qué segueta usar</strong> de la herramienta que ya "
                            "tienen (a lo mucho lleva una segueta económica de repuesto para madera/clavos para no manchar de chapopote una hoja limpia).</div>"
                        ),
                    ),
                    (
                        6,
                        diagram_box(step6_svg(True)),
                        "Presenta el cono alto de 12″ y corta el tubo superior",
                        (
                            "Asienta el cono alto de 12″ sobre el chapopote limpio (sin cemento todavía) y sube el tubo de 6″ "
                            "por dentro. Corta el tramo superior para que sobresalga <strong>de 4″ a 6″ arriba del cono</strong> "
                            "(sumando el traslape donde embona abajo) y prueba el gorro con malla antes de abrir el cemento."
                        ),
                        "",
                    ),
                ],
            },
            {
                "badge": "Pasos 7–10",
                "title": "Sella la azotea en frío y encinta uniones",
                "lead": "Sin soplete. Sella la base con cemento asfáltico y malla amarilla, ajusta el collarín, encinta uniones interiores y prueba con agua.",
                "dense": True,
                "steps": [
                    (
                        7,
                        diagram_box(step7_svg(True)),
                        "Sella la base plana con cemento negro y malla amarilla",
                        (
                            "Extiende una capa de 1/8″ de cemento asfáltico en frío sobre el chapopote limpio, presiona firme "
                            "la base del cono y atornilla las orillas a la madera. Cubre 4″ más afuera con cemento, asienta la "
                            "malla amarilla de 6″, cúbrela con otra mano de cemento y regresa grava limpia alrededor (sin soplete)."
                        ),
                        "",
                    ),
                    (
                        8,
                        diagram_box(step8_svg(True)),
                        "Ajusta el collarín contra lluvia y atornilla el gorro",
                        (
                            "Baja el collarín metálico de 6″ alrededor del tubo hasta dejarlo 1/4″ arriba del cono, aprieta su "
                            "pestaña y aplica un cordón continuo de sellador negro para techo en su borde superior contra el tubo. "
                            "Fija el gorro con malla arriba usando tres pijas cortas de 1/2″."
                        ),
                        "",
                    ),
                    (
                        9,
                        diagram_box(step9_svg(True)),
                        "Pon 3 pijas cortas y cinta de aluminio en cada unión interior",
                        (
                            "En el ático y la cocina, coloca <strong>tres pijas cortas de 1/2″</strong> repartidas en cada unión "
                            "— revisando antes que ninguna pija trabe las aletas móviles de la campana ni de la compuerta. "
                            "Limpia el polvo del metal y pega bien <strong>cinta de aluminio</strong> sobre cada unión, pija y costura."
                        ),
                        "",
                    ),
                    (
                        10,
                        diagram_box(step10_svg(True)),
                        "Sella el plafón de la cocina y haz prueba con agua",
                        (
                            "Rellena la holgura alrededor del tubo en el plafón de la cocina con sellador cortafuego y coloca "
                            "el anillo metálico de 6″. Rocía agua suave con manguera alrededor del cono en la azotea mientras "
                            "otra persona revisa desde el ático que no entre ni una gota."
                        ),
                        "",
                    ),
                ],
            },
        ]

    return [
        {
            "badge": "Steps 1–3",
            "title": "Run the pipe up & hold its weight",
            "lead": "Line up the straight path in the attic, support the pipe on a 2×4 block, and slide in the spring flapper.",
            "dense": False,
            "steps": [
                (
                    1,
                    site_photo(
                        "attic",
                        "Unit 4 attic — new pipe goes just right of these two old pipes",
                        "Unit 4 attic showing the two old metal pipes and wood ceiling beams",
                    ),
                    "Shine a laser straight up next to the old pipes",
                    (
                        "Shine a laser or drop a string straight up from the top of the hood through the ceiling hole. "
                        "In the attic, your new 6″ pipe goes <strong>just right of the two old metal pipes</strong> — "
                        "never tie into them, and keep the wall electrical box clear."
                    ),
                    "",
                ),
                (
                    2,
                    diagram_box(step2_svg(False)),
                    "Screw a 2×4 between the ceiling beams & strap the pipe",
                    (
                        "Cut a 2×4 block snug between two ceiling beams next to the pipe and screw it in "
                        "(clear of old wires; never cut into the beams). Snap the pipe seam shut with the "
                        "<strong>crimped narrow end pointing UP</strong>, and screw two metal straps from the pipe to "
                        "the 2×4 so the wood — <strong>not the hood</strong> — holds the weight."
                    ),
                    "",
                ),
                (
                    3,
                    diagram_box(step3_svg(False)),
                    "Slide in the 6″ spring flapper & add one top strap",
                    (
                        "Slide the 6″ spring flapper into the pipe in the attic where you can reach it, with the "
                        "<strong>arrow pointing UP</strong>, and push both flaps by hand so they swing freely. "
                        "Wrap one metal strap higher up and screw it to the <strong>side of a roof beam</strong> so "
                        "the pipe cannot wobble (never screw up into the roof boards)."
                    ),
                    "",
                ),
            ],
        },
        {
            "badge": "Steps 4–6",
            "title": "Cut the roof hole & test-fit the pipe",
            "lead": "Work on a dry day. Scrape the gravel back to black tar, cut the roof opening, and test-fit the tall cone before opening cement.",
            "dense": False,
            "steps": [
                (
                    4,
                    site_photo(
                        "roof",
                        "Unit 4 tar-and-gravel roof — scrape gravel back 12″ to black tar",
                        "Unit 4 flat tar-and-gravel roof",
                    ),
                    "Scrape loose gravel back 12″ on a dry day",
                    (
                        "Only open the roof in dry weather, and check from inside the attic first that your spot misses "
                        "the roof beams and has dry, solid wood. Up on the roof, scrape loose gravel back about 12″ all "
                        "around your mark until you reach clean black tar."
                    ),
                    "",
                ),
                (
                    5,
                    diagram_box(step5_svg(False)),
                    "Cut a 6-1/2″ to 7″ hole (skip big hole saws)",
                    (
                        "Put a drop cloth below and drill one small center mark up from the attic. Hold a piece of 6″ pipe centered on "
                        "the mark, trace a circle <strong>1/4″ to 1/2″ wider all around (6-1/2″ to 7″ across)</strong>, drill <strong>one "
                        "1/2″ starter hole</strong> on the inside edge of the line with a regular drill bit, and cut around the circle with "
                        "a <strong>Sawzall (reciprocating saw) or jigsaw</strong> using an inexpensive wood/demo blade you don't mind getting "
                        "tar on (don't buy or use a 6-1/2″ hole saw — sticky asphalt tar gums it up instantly and it kicks hard in 1″ thick "
                        "1906 roof boards). <strong>The hole doesn't need to be perfect:</strong> that extra 1/4″–1/2″ gap lets the pipe seam "
                        "slide straight up without binding, and the wide 14″×14″ flat cone base and roof cement patch cover it completely — "
                        "just keep the hole <strong>under 7-1/2″</strong> so the metal flange rests on solid wood all around, and "
                        "<strong>never cut a roof beam</strong>."
                    ),
                    (
                        '<div class="ask-flag"><span class="flag-pill">Ask John</span>'
                        "<strong>Ask John specifically which saw and blade to use</strong> from the tools already in the kit "
                        "(at most grab one cheap spare wood/nail-cutting blade so you don't gum up a clean blade with tar).</div>"
                    ),
                ),
                (
                    6,
                    diagram_box(step6_svg(False)),
                    "Test-fit the tall cone & cut the top pipe",
                    (
                        "Set the 12″ tall roof cone flat on the scraped tar (no cement yet) and slide the 6″ pipe up "
                        "through it. Cut the top pipe so it sticks up <strong>4″ to 6″ above the top of the cone</strong> "
                        "(add the overlap where the pipes slip together), and test-fit the screened rain cap before opening cement."
                    ),
                    "",
                ),
            ],
        },
        {
            "badge": "Steps 7–10",
            "title": "Seal the roof cold & tape indoor joints",
            "lead": "No torch needed. Bed the flat base in black roof cement and yellow mesh, clamp the storm ring, tape every indoor seam, and hose-test.",
            "dense": True,
            "steps": [
                (
                    7,
                    diagram_box(step7_svg(False)),
                    "Seal the flat base with black cement & yellow mesh",
                    (
                        "Spread a 1/8″ layer of black roof cement on the clean tar, press the flat metal base down hard, "
                        "and screw the edges into the wood roof. Spread cement 4″ past all four edges, press the 6″ yellow "
                        "mesh flat into it, cover all yellow mesh with a second coat, and push clean gravel back outside (no torch)."
                    ),
                    "",
                ),
                (
                    8,
                    diagram_box(step8_svg(False)),
                    "Clamp the storm ring & screw on the rain cap",
                    (
                        "Slide the 6″ metal storm ring down around the pipe to 1/4″ above the cone, tighten its tab snug, "
                        "and run a smooth bead of black roof caulk around its top edge against the pipe. Screw the 6″ "
                        "screened rain cap onto the pipe top with three short 1/2″ screws."
                    ),
                    "",
                ),
                (
                    9,
                    diagram_box(step9_svg(False)),
                    "Put 3 short screws & silver foil tape on every indoor joint",
                    (
                        "Inside the attic and kitchen, put <strong>three short 1/2″ screws</strong> evenly around each "
                        "pipe joint — check first that no screw touches the moving flaps at the hood or attic flapper. "
                        "Wipe dust off the metal and press <strong>silver foil tape</strong> tight over every joint, screw head, and side seam."
                    ),
                    "",
                ),
                (
                    10,
                    diagram_box(step10_svg(False)),
                    "Seal the ceiling gap & hose-test for leaks",
                    (
                        "Fill the gap around the pipe at the kitchen ceiling with fireblock caulk and slide on the 6″ "
                        "trim ring. Gently spray water around the roof cone with a garden hose while a helper watches "
                        "inside the attic to make sure no drops get in."
                    ),
                    "",
                ),
            ],
        },
    ]


def wrap_body_fractions(html_snippet: str) -> str:
    """Wrap fractional inch strings outside HTML tags in <span class='nb'>."""
    parts = re.split(r"(<[^>]+>)", html_snippet)
    for idx in range(0, len(parts), 2):
        parts[idx] = _NB_FRAC_RE.sub(r'<span class="nb">\1</span>', parts[idx])
    return "".join(parts)


JS = """
const parts=[...document.querySelectorAll('section.sheet')],links=[...document.querySelectorAll('[data-jump]')],other=document.querySelector('.other[data-prefix]');
function showPart(){
 let i=parts.filter(s=>s.getBoundingClientRect().top<=96).length-1;
 i=Math.max(0,i);
 links.forEach((a,k)=>k===i?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
 if(other){
  const maxOther=parseInt(other.dataset.max||'4',10);
  const target=Math.min(i+1,maxOther);
  other.href=other.href.split('#')[0]+'#'+other.dataset.prefix+'-part-'+target;
 }
}
addEventListener('scroll',showPart,{passive:true});
addEventListener('load',showPart);
showPart();
"""


def render_page1_prep(es: bool = False) -> str:
    if es:
        return (
            '<div class="prep-box">'
            "<h2>Revisa en la obra y mide antes de ir a la tienda</h2>"
            "<ol>"
            "<li><strong>Revisa primero qué materiales ya hay en la obra:</strong> Ya hay <strong>un tramo de tubo de 6″</strong> y un <strong>rollo de fleje metálico perforado</strong> en la obra — revisa también madera 2×4, pijas, cinta de aluminio y sellador cortafuego para comprar solo lo que falte.</li>"
            "<li><strong>Confirma la medida total de tubo (~12–14 pies estimados en total):</strong> Mide recto desde la salida de la campana ya colgada, subiendo por el plafón y el ático hasta <span class=\"nb\">16″–18″</span> arriba de la azotea (más <span class=\"nb\">1-1/2″</span> de traslape por unión); compra el largo necesario y corta a la medida.</li>"
            "<li><strong>Prueba las piezas en el mostrador:</strong> Mete el cono alto, el collarín, la compuerta y el gorro en un tubo liso de 6″ en la tienda para confirmar que entren justos (pared sencilla de 6″, no B-vent ancho de <span class=\"nb\">6-5/8″</span>).</li>"
            "</ol></div>"
        )
    return (
        '<div class="prep-box">'
        "<h2>Check on site &amp; measure before going to the store</h2>"
        "<ol>"
        "<li><strong>Check what we already have on site first:</strong> There is already <strong>one section of 6″ pipe</strong> and a <strong>roll of perforated metal strap</strong> on site — check those plus any 2×4 wood, screws, foil tape, and fireblock caulk so you only buy what is missing.</li>"
        "<li><strong>Double-check how much pipe is needed (~12–14 ft estimated total):</strong> Measure straight up from the hung hood collar through the ceiling hole and attic to <span class=\"nb\">16″–18″</span> above the flat roof (plus <span class=\"nb\">1-1/2″</span> overlap per joint), buy whatever length covers the remaining need, and cut to fit.</li>"
        "<li><strong>Test-fit at the store counter:</strong> Slide the tall cone, storm ring, spring flapper, and rain cap onto a piece of 6″ single-wall pipe at the counter so every piece fits snug (6″ single-wall, not loose <span class=\"nb\">6-5/8″</span> B-vent).</li>"
        "</ol></div>"
    )


def render_page1_parts(es: bool = False) -> str:
    cards = []
    for media_kind, src, alt, name, qty in get_parts_cards(es):
        if media_kind == "img":
            media = f'<img src="{escape(src)}" alt="{escape(alt)}">'
        else:
            media = supplies_card_svg(es)
        cards.append(
            f'<div class="part-card">'
            f'<div class="part-media">{media}</div>'
            f'<div class="part-info"><strong>{nb(name)}</strong><span>{nb(qty)}</span></div>'
            f"</div>"
        )
    return '<div class="parts-grid">' + "".join(cards) + "</div>"


def render_builder_page5(data: dict, es: bool = False) -> str:
    list_key = "shopping_list_es" if es else "shopping_list"
    rows = []
    for item in data.get(list_key, []):
        rows.append(
            "<tr>"
            f'<td class="qty">{nb(item["qty"])}</td>'
            f'<td>{nb(item["name"])}</td>'
            f'<td class="sku">{nb(item["sku"])}</td>'
            "</tr>"
        )
    th_qty, th_part, th_sku = ("Cant.", "Material", "Modelo / Referencia") if es else ("Qty", "Part", "Model / Store SKU")
    table_html = (
        '<table class="spec-table">'
        f"<thead><tr><th>{th_qty}</th><th>{th_part}</th><th>{th_sku}</th></tr></thead>"
        f'<tbody>{"".join(rows)}</tbody></table>'
    )
    if es:
        notes_html = (
            '<div class="checks-box">'
            "<h2>Verificaciones de ingeniería y código ya resueltas (No son tareas de cuadrilla)</h2>"
            '<ul class="checks-list">'
            "<li><strong>Campana ya instalada:</strong> Zephyr Savona ZSA-E30AS (salida vertical redonda de 6″, circuito 7 del Subpanel del Comedor, pastilla de 15 A); la vista superior de acero inoxidable queda diferida (sin cajillo en plafón).</li>"
            "<li><strong>Longitud equivalente del ducto — APROBADA (~41 pies eq., muy por debajo del límite de 100 pies eq.):</strong> ~11–12 pies de tubo recto vertical cal. 26 (sin codos) más 30 pies equivalentes del gorro suman ~41–42 pies eq. (máximo del manual Zephyr p. 2: 100 pies eq.).</li>"
            "<li><strong>Distancias en azotea — APROBADAS (CMC 2025 §502.2.1):</strong> Sale junto a los tubos existentes en el centro de la azotea plana (a mucho más de 3 pies de linderos y ventanas, más de 30 pies sobre banquetas y lejos de tomas de aire).</li>"
            "<li><strong>Aire de reposición — VERIFICADO (CMC 2022/2025 Caps. 5 y 7, SF DBI M-07):</strong> Edificio multifamiliar R-2 no activa la regla unifamiliar CRC de 400 CFM, y el Depto. 4 no tiene calentadores ni tiros abiertos de combustión por gravedad dentro de la vivienda.</li>"
            "</ul></div>"
        )
    else:
        notes_html = (
            '<div class="checks-box">'
            "<h2>Pre-Checked Engineering &amp; Code Notes (Already Verified — Not Crew Tasks)</h2>"
            '<ul class="checks-list">'
            "<li><strong>Hood already mounted:</strong> Zephyr Savona ZSA-E30AS (6″ round vertical outlet, Dining Subpanel circuit 7, 15 A breaker); upper stainless cover extension stays deferred (no ceiling box).</li>"
            "<li><strong>Duct equivalent length — PASSED (about 41–42 eq. ft, well under 100 eq. ft max):</strong> About 11–12 ft straight vertical 26-ga galvanized pipe (no elbows) plus 30 ft cap allowance equals about 41–42 eq. ft (Zephyr manual p. 2 max 100 eq. ft).</li>"
            "<li><strong>Rooftop clearances — PASSED (2025 CMC §502.2.1):</strong> Exits beside existing interior flues in the center of the multi-story flat roof (well over 3 ft from lot lines and windows, over 30 ft above public walkways, and clear of rooftop intakes).</li>"
            "<li><strong>Makeup air — CHECKED (2022/2025 CMC Ch. 5 &amp; Ch. 7, SF DBI M-07):</strong> Multi-unit R-2 scope does not trigger the 400 CFM single-family CRC damper rule, and Unit 4 has no in-unit open natural-draft gravity flues (no in-unit water heater; new attic furnace under C-20 scope uses mechanical power-vent or sealed direct-vent).</li>"
            "</ul></div>"
        )
    sources = data.get("sources_es" if es else "sources", {})
    refs = "".join(
        f'<a target="_blank" rel="noopener" href="{escape(url)}">{escape(label)}</a>'
        for label, url in sources.items()
    )
    return table_html + notes_html + (f'<div class="refs screen">{refs}</div>' if refs else "")


def render(data: dict, kind: str, lang: str = "en") -> str:
    es = lang == "es"
    other_lang = "en" if es else "es"
    prefix = kind[0]
    alt = "guided" if kind == "builder" else "builder"
    is_builder = kind == "builder"
    total_pages = 5 if is_builder else 4
    other_max = 4 if is_builder else 5

    if es:
        labels = data["builder_parts_es"] if is_builder else data["guided_parts_es"]
        short_labels = data["builder_short_parts_es"] if is_builder else data["guided_short_parts_es"]
        kind_disp = "Plano Obra" if is_builder else "Guía"
        alt_disp = "Guía" if is_builder else "Obra"
        page_word = "Página"
        of_word = "de"
        hood_short = "Campana cocina"
        print_lbl = "PDF"
        next_word = "Siguiente"
        status_txt = data.get("status_es", "Azotea plana de chapopote y grava")
    else:
        labels = data["builder_parts"] if is_builder else data["guided_parts"]
        short_labels = data["builder_short_parts"] if is_builder else data["guided_short_parts"]
        kind_disp = kind.title()
        alt_disp = alt.title()
        page_word = "Page"
        of_word = "of"
        hood_short = "Kitchen hood"
        print_lbl = "Print PDF"
        next_word = "Next"
        status_txt = data["status"]

    rev = data.get("revision", "R14")
    title = (
        f"Ducto campana cocina · {kind_disp} · {rev}"
        if es
        else f"Kitchen hood exhaust · {kind_disp} · {rev}"
    )

    nav = "".join(
        f'<a data-jump href="#{prefix}-part-{i}" aria-label="{page_word} {i} {escape(label)}">'
        f'<span class="wide">{i}\u00a0{escape(label)}</span>'
        f'<span class="mini">{i}\u00a0{escape(short_labels[i - 1])}</span></a>'
        for i, label in enumerate(labels, 1)
    )
    nav += (
        f'<a class="other" data-prefix="{alt[0]}" data-max="{other_max}" '
        f'href="{alt}-{lang}.html#{alt[0]}-part-1">{alt_disp}</a>'
        f'<a class="other lang" href="{kind}-{other_lang}.html#{prefix}-part-1" '
        f'aria-label="{"English version" if es else "Versión en español"}">{other_lang.upper()}</a>'
    )

    sections_html = []

    # Page 1: Materials & Supplies / Materiales e insumos
    p1_h1 = "Materiales e insumos" if es else "Materials & Supplies"
    p1_lead = (
        "La campana ya está colgada en la pared. Revisa qué materiales ya tenemos en la obra, confirma la medida de altura y lleva esta hoja para comprar solo lo que falte."
        if es
        else "The hood is already mounted on the wall. Check what we already have on site, double-check the vertical pipe measurement, and bring this sheet to buy only what is missing."
    )
    p1_safety = (
        '<div class="safety"><strong>Nota:</strong> Deja sin poner la vista superior de acero inoxidable para después.</div>'
        if es
        else '<div class="safety"><strong>Note:</strong> Leave the upper stainless hood cover off for later.</div>'
    )
    p1_footer = (
        f'<footer><span>{hood_short} · {escape(rev)} · {page_word} 1 {of_word} {total_pages}</span>'
        f'<a class="screen" href="{kind}-{lang}.pdf">{print_lbl}</a>'
        f'<a class="screen" href="{alt}-{lang}.html#{alt[0]}-part-1">{alt_disp}</a>'
        f'<a href="#{prefix}-part-2">{next_word} · {escape(labels[1])} ›</a></footer>'
    )
    sections_html.append(
        f'<section class="sheet" id="{prefix}-part-1">'
        f'<header>{escape(kind_disp)} · {page_word} 1 {of_word} {total_pages} <em>{escape(status_txt)}</em></header>'
        f"<h1>{escape(p1_h1)}</h1>"
        f'<p class="lead">{nb(p1_lead)}</p>'
        f"{render_page1_prep(es)}"
        f"{render_page1_parts(es)}"
        f"{p1_safety}"
        f"{p1_footer}</section>"
    )

    # Pages 2–4: Visual DIY Step Pages (Steps 1–10)
    step_word = "Paso" if es else "Step"
    back_p1 = "Volver a Materiales e insumos ↑" if es else "Back to Materials & Supplies ↑"
    for page_offset, spec in enumerate(build_step_pages(es), start=2):
        step_cards = []
        for step_num, visual_html, step_title, step_body, extra_html in spec["steps"]:
            step_cards.append(
                f'<article class="step-card">'
                f"{visual_html}"
                f'<div class="step-body">'
                f'<div class="step-head"><span class="step-badge">{step_word} {step_num}</span><h2>{nb(step_title)}</h2></div>'
                f"<p>{wrap_body_fractions(step_body)}</p>"
                f"{wrap_body_fractions(extra_html) if extra_html else ''}"
                f"</div></article>"
            )
        nxt = page_offset + 1 if page_offset < total_pages else 1
        nxt_label = (
            f"{next_word} · {escape(labels[page_offset])} ›"
            if page_offset < total_pages
            else back_p1
        )
        cls_extra = " dense-4" if spec["dense"] else ""
        nxt_cls = ' class="screen"' if page_offset == total_pages else ""
        sections_html.append(
            f'<section class="sheet{cls_extra}" id="{prefix}-part-{page_offset}">'
            f'<header>{escape(kind_disp)} · {page_word} {page_offset} {of_word} {total_pages} <em>{escape(spec["badge"])}</em></header>'
            f"<h1>{nb(spec['title'])}</h1>"
            f'<p class="lead">{nb(spec["lead"])}</p>'
            f'<div class="steps">{"".join(step_cards)}</div>'
            f'<footer><span>{hood_short} · {escape(rev)} · {page_word} {page_offset} {of_word} {total_pages}</span>'
            f'<a class="screen" href="{kind}-{lang}.pdf">{print_lbl}</a>'
            f'<a class="screen" href="{alt}-{lang}.html#{alt[0]}-part-{page_offset}">{alt_disp} · {page_word} {page_offset}</a>'
            f'<a{nxt_cls} href="#{prefix}-part-{nxt}">{nxt_label}</a></footer>'
            f"</section>"
        )

    # Page 5 (Builder ONLY): Owner Materials List & Pre-Checked Specs
    if is_builder:
        p5_badge = "Referencia propietario / PM" if es else "Owner & PM reference"
        p5_h1 = (
            "Lista de materiales del propietario y verificaciones técnicas"
            if es
            else "Owner materials list & pre-checked specs"
        )
        p5_lead = (
            "Códigos de referencia y revisiones de código ya verificadas — no son tareas para la cuadrilla."
            if es
            else "Reference part codes and engineering checks already completed — not crew tasks."
        )
        sections_html.append(
            f'<section class="sheet" id="b-part-5">'
            f"<header>{escape(kind_disp)} · {page_word} 5 {of_word} 5 <em>{escape(p5_badge)}</em></header>"
            f"<h1>{escape(p5_h1)}</h1>"
            f'<p class="lead">{escape(p5_lead)}</p>'
            f"{render_builder_page5(data, es)}"
            f'<footer><span>{hood_short} · {escape(rev)} · {page_word} 5 {of_word} 5</span>'
            f'<a class="screen" href="builder-{lang}.pdf">{print_lbl}</a>'
            f'<a class="screen" href="guided-{lang}.html#g-part-1">{alt_disp}</a>'
            f'<a class="screen" href="#b-part-1">{escape(back_p1)}</a></footer>'
            f"</section>"
        )

    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(title)}</title><style>{CSS}</style></head><body>"
        f'<nav aria-label="{"Páginas de la guía" if es else "Guide pages"}">{nav}</nav>'
        f'<main>{"".join(sections_html)}</main>'
        f"<script>{JS}</script></body></html>"
    )
