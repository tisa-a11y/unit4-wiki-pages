"""R14. Visual step-by-step kitchen hood exhaust guide (Guided = 4 pages, Builder = 5 pages)."""
from html import escape
import re

_NB_FRAC_RE = re.compile(r"(\b\d+-\d+/\d+″?|\b\d+/\d+″?|\b\d+″–\d+″)")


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
nav{position:sticky;top:0;z-index:5;background:#102e3d;color:#fff;padding:6px 10px;display:flex;justify-content:center;align-items:center;gap:6px}
nav a{color:inherit;text-decoration:none;line-height:1.2;font-weight:650;font-size:15px;border:0;border-radius:8px;display:inline-flex;align-items:center;min-height:44px;padding:6px 12px;white-space:nowrap}
nav a:hover,nav a[aria-current]{background:#c9f4e9;color:#103b40}
nav .other{border:1px solid #769398;margin-left:4px}
main{max-width:1020px;margin:0 auto;padding:18px 16px 28px}
section.sheet{background:#fff;border:1px solid #cddbd7;padding:clamp(20px,3vw,32px);border-radius:16px;margin:0 0 22px}
header,footer{display:flex;justify-content:space-between;gap:10px;align-items:center}
header{color:#0f685e;font-size:14px;font-weight:750;letter-spacing:.06em;text-transform:uppercase}
header em{font-size:13px;font-weight:650;letter-spacing:0;text-transform:none;color:#7f3b18;background:#fff1de;padding:5px 10px;border-radius:999px;font-style:normal}
h1{font-size:clamp(25px,3.4vw,33px);line-height:1.12;letter-spacing:-.025em;margin:10px 0 6px;color:#102935}
.lead{font-size:17px;line-height:1.38;margin:0 0 18px;color:#355563;font-weight:450}
.parts-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0 0 18px}
.part-card{background:#f8fbfa;border:1px solid #d1e0dc;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.part-media{background:#fff;padding:10px;display:flex;align-items:center;justify-content:center;height:185px;border-bottom:1px solid #e1ece9}
.part-media img{width:100%;height:100%;object-fit:contain;display:block}
.part-media svg{width:100%;height:100%;display:block}
.part-info{padding:11px 12px 12px;display:flex;flex-direction:column;gap:3px}
.part-info strong{font-size:15.5px;line-height:1.25;color:#102b37}
.part-info span{font-size:14px;line-height:1.3;color:#355664}
.safety{background:#fff4df;border-left:5px solid #c45f1d;color:#622e10;padding:13px 16px;border-radius:9px;font-size:16px;line-height:1.42;margin:4px 0 0}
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
.step-card p{margin:0;font-size:16px;line-height:1.46;color:#203f4d}
.step-card p strong{color:#0b4d45}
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
 section.sheet{background:#172227;border-color:#314852}
 header{color:#7cd8cd}
 header em{background:#3c2616;color:#ffd5ae}
 h1{color:#f0f6f8}
 .lead{color:#bdd0d8}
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
@media(max-width:680px){
 html{font-size:16px;scroll-padding-top:60px}
 main{padding:8px 8px 20px}
 section.sheet{padding:14px;border-radius:12px;margin-bottom:14px}
 nav{gap:2px;padding:4px 4px}
 nav a{font-size:13px;padding:6px 5px}
 nav .other{margin-left:2px}
 .mini{display:inline}
 .wide{display:none}
 header{font-size:12px;flex-wrap:wrap;gap:6px}
 header em{font-size:12px;padding:4px 8px}
 h1{font-size:23px}
 .lead{font-size:15.5px;margin-bottom:14px}
 .parts-grid{grid-template-columns:1fr 1fr;gap:10px}
 .part-media{height:126px;padding:8px}
 .part-info{padding:8px 9px 10px}
 .part-info strong{font-size:14px}
 .part-info span{font-size:13px}
 .safety{font-size:14.5px;padding:11px 12px}
 .step-card{grid-template-columns:1fr;gap:12px;padding:12px}
 .step-visual img.site-photo{height:176px}
 .step-card h2{font-size:17.5px}
 .step-card p{font-size:15.5px}
 .spec-table{font-size:13px}
 .spec-table th,.spec-table td{padding:6px 5px}
 footer{font-size:13.5px}
}
@media(max-width:360px){
 nav a{font-size:12px;padding:6px 4px}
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
 h1{font-size:18pt;margin:5px 0 4px;color:#102935}
 .lead{font-size:10pt;margin:0 0 12px;color:#355563}
 .parts-grid{grid-template-columns:repeat(3,1fr);gap:11px;margin:0 0 14px}
 .part-card{background:#f8fbfa;border:1px solid #c9dad6;border-radius:9px;break-inside:avoid}
 .part-media{height:178px;padding:8px;background:#fff;border-bottom-color:#dde8e5}
 .part-info{padding:8px 10px 9px}
 .part-info strong{font-size:9.8pt;color:#102b37}
 .part-info span{font-size:8.8pt;color:#355664}
 .safety{background:#fff4df;border-left:4px solid #c45f1d;color:#622e10;padding:9px 12px;font-size:9.8pt;margin:6px 0 0;break-inside:avoid}
 .steps{gap:12px}
 .step-card{grid-template-columns:242px 1fr;gap:14px;padding:10px 12px;border-radius:10px;background:#f9fcfb;border:1px solid #cddcd8;break-inside:avoid}
 .step-visual{border-color:#c8dad5;background:#fff}
 .step-visual img.site-photo{height:142px}
 .step-visual svg{width:240px;height:142px;background:#f5faf8}
 .step-visual figcaption{font-size:8.2pt;padding:4px 7px;background:#eff6f4;color:#274a59}
 .step-badge{background:#0c6e62;color:#fff;font-size:8.5pt;padding:2px 8px}
 .step-card h2{font-size:11.2pt;color:#102935}
 .step-card p{font-size:9.6pt;line-height:1.34;color:#203f4d}
 section.dense-4 .lead{margin-bottom:8px}
 section.dense-4 .steps{gap:8px}
 section.dense-4 .step-card{padding:8px 10px;gap:12px}
 section.dense-4 .step-visual svg{width:240px;height:136px}
 section.dense-4 .step-card h2{font-size:10.6pt}
 section.dense-4 .step-card p{font-size:9.2pt;line-height:1.3}
 .spec-table{font-size:8.6pt;margin:0 0 10px}
 .spec-table th,.spec-table td{padding:4.5px 6px}
 .spec-table th{font-size:8.6pt;background:#eaf5f2;color:#0e4f48}
 .spec-table td.sku{font-size:8.3pt}
 .checks-box{padding:10px 12px;background:#f3f9f7;border:1px solid #c3dcd5;break-inside:avoid}
 .checks-box h2{font-size:10.5pt;margin:0 0 6px}
 .checks-list{gap:5px}
 .checks-list li{font-size:8.8pt;line-height:1.3}
 footer{margin-top:10px;padding-top:6px;font-size:8.4pt;border-top-color:#cbd9d5;color:#3d5c69}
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


def supplies_card_svg() -> str:
    body = (
        # Top-left: metal hanger strap roll with holes
        '<circle cx="47" cy="40" r="22" fill="#d5e1e6"/>'
        '<circle cx="47" cy="40" r="10" fill="#ffffff"/>'
        '<path d="M62 54 L76 62" stroke="#5c7684" stroke-width="5"/>'
        '<circle cx="47" cy="24" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="62" cy="40" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="47" cy="56" r="2" fill="#2d5061" stroke="none"/>'
        '<circle cx="32" cy="40" r="2" fill="#2d5061" stroke="none"/>'
        # Top-center: 3 short hex screws
        '<g fill="#738c99">'
        '<rect x="108" y="24" width="12" height="7" rx="1"/>'
        '<path d="M111 31 V55 L114 60 L117 55 V31 Z" fill="#b4c5cd"/>'
        '<rect x="126" y="28" width="12" height="7" rx="1"/>'
        '<path d="M129 35 V57 L132 62 L135 57 V35 Z" fill="#b4c5cd"/>'
        '<rect x="144" y="24" width="12" height="7" rx="1"/>'
        '<path d="M147 31 V55 L150 60 L153 55 V31 Z" fill="#b4c5cd"/>'
        '</g>'
        # Top-right: silver foil tape roll
        '<ellipse cx="210" cy="40" rx="22" ry="18" fill="#c7d9de"/>'
        '<ellipse cx="210" cy="40" rx="10" ry="8" fill="#ffffff"/>'
        '<path d="M228 48 L248 56 L242 64 L218 56 Z" fill="#dff0ed"/>'
        # Bottom-left: black roof cement pail
        '<path d="M44 106 H94 L89 138 H49 Z" fill="#2f3942"/>'
        '<rect x="41" y="100" width="56" height="8" rx="2" fill="#4f5d69"/>'
        '<path d="M48 100 C48 88 90 88 90 100" stroke="#4f5d69" stroke-width="2"/>'
        # Bottom-right: yellow mesh roll + caulk tube
        '<rect x="148" y="106" width="44" height="28" rx="4" fill="#f7cf46" stroke="#a67c14"/>'
        '<path d="M158 106 V134 M168 106 V134 M178 106 V134 M148 115 H192 M148 124 H192" stroke="#b58918" stroke-width="1"/>'
        '<rect x="206" y="108" width="14" height="30" rx="2" fill="#d4e3e8"/>'
        '<path d="M209 108 L213 94 L217 108 Z" fill="#2f3942"/>'
        + txt(47, 81, "Strap", size=15, anchor="middle")
        + txt(132, 81, "Screws", size=15, anchor="middle")
        + txt(212, 81, "Foil tape", size=15, anchor="middle")
        + txt(69, 156, "Roof cement", size=15, anchor="middle")
        + txt(186, 156, "Mesh & caulk", size=15, anchor="middle")
    )
    return svg_wrap(
        "sup",
        "Supplies on site: metal strap, short screws, silver foil tape, black roof cement, yellow mesh, and caulk.",
        body,
        vb="0 0 260 165",
    )


def step2_svg() -> str:
    body = (
        # Two wood ceiling beams (left and right)
        '<rect x="18" y="34" width="26" height="122" rx="2" fill="#dfb987"/>'
        '<rect x="276" y="34" width="26" height="122" rx="2" fill="#dfb987"/>'
        # 2x4 wood block screwed between beams
        '<rect x="44" y="54" width="232" height="24" fill="#f0d8b2"/>'
        # Two steel hanger straps from pipe onto 2x4 block
        '<path d="M124 118 V66 H84 M196 118 V66 H236" stroke="#597280" stroke-width="6.5"/>'
        # 6-inch round metal pipe
        '<circle cx="160" cy="118" r="36" fill="#ffffff" stroke="#08665c" stroke-width="4.5"/>'
        # Screw heads on beam ends, block, and pipe sides
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3.2" fill="#173847" stroke="none"/>'
            for x, y in [
                (31, 61), (31, 71), (289, 61), (289, 71),
                (94, 66), (110, 66), (210, 66), (226, 66),
                (124, 108), (124, 128), (196, 108), (196, 128),
            ]
        )
        # Subtle leader lines
        + '<path d="M210 29 L196 52 M114 166 L123 136 M206 166 L197 136" stroke="#537280" stroke-width="1.4"/>'
        + txt(14, 24, "Ceiling beam")
        + txt(212, 24, "2×4 block", anchor="middle")
        + txt(160, 123, "6″ pipe", cls="teal", size=15, anchor="middle")
        + txt(160, 182, "2 metal straps", cls="teal", anchor="middle")
    )
    return svg_wrap(
        "s2",
        "Top view of a 2x4 block screwed between two ceiling beams with two metal straps holding the 6-inch pipe.",
        body,
    )


def step3_svg() -> str:
    body = (
        # Roof boards strip at very top (no screws into it)
        '<rect x="12" y="10" width="296" height="10" fill="#e6cfa9"/>'
        # Roof beam on left
        '<rect x="14" y="20" width="60" height="34" rx="2" fill="#d7ae78"/>'
        # Vertical 6-inch pipe
        '<rect x="102" y="10" width="54" height="170" fill="#dff3ee" stroke="#2d5061"/>'
        # Top strap looping around pipe and screwed into SIDE of roof beam
        '<path d="M74 33 H162 V43 H74 Z" fill="#7c96a3"/>'
        '<circle cx="64" cy="38" r="3.5" fill="#173847" stroke="none"/>'
        # Inline spring flapper inside pipe
        '<rect x="106" y="84" width="46" height="46" rx="3" fill="#bce8dc" stroke="#08665c" stroke-width="2"/>'
        '<path d="M129 116 L113 94 M129 116 L145 94" stroke="#08665c" stroke-width="2.6"/>'
        '<circle cx="129" cy="116" r="3.2" fill="#08665c" stroke="none"/>'
        '<path d="M129 156 V64" stroke="#08665c" stroke-width="3" __ARROW__/>'
        + txt(14, 74, "Roof beam")
        + txt(174, 44, "Top strap")
        + txt(174, 105, "Spring flapper", cls="teal")
        + txt(174, 132, "ARROW UP ↑", cls="teal")
    )
    return svg_wrap(
        "s3",
        "Side view of the 6-inch spring flapper inside the attic pipe with arrow pointing up and one top strap screwed to the side of a roof beam.",
        body,
    )


def step5_svg() -> str:
    body = (
        # Wood roof boards
        '<rect x="14" y="34" width="292" height="120" rx="4" fill="#f1e4ce"/>'
        '<path d="M14 64 H306 M14 94 H306 M14 124 H306" stroke="#d5c09e" stroke-width="1.2"/>'
        # Two roof beams clear on left and right
        '<rect x="26" y="34" width="30" height="120" fill="#cfa36d"/>'
        '<rect x="264" y="34" width="30" height="120" fill="#cfa36d"/>'
        # Clean 6-1/4 inch round hole centered between beams
        '<circle cx="160" cy="94" r="38" fill="#ffffff" stroke="#08665c" stroke-width="3" stroke-dasharray="6 4"/>'
        '<circle cx="160" cy="94" r="3.5" fill="#9a4018" stroke="none"/>'
        # Clean jigsaw graphic cutting the circle edge
        '<rect x="190" y="64" width="44" height="22" rx="6" fill="#2d5061"/>'
        '<path d="M196 64 C202 52 224 52 228 64" stroke="#2d5061" stroke-width="4.5"/>'
        '<path d="M190 77 L176 81" stroke="#08665c" stroke-width="3"/>'
        # Dimension arrows inside/below hole
        '<path d="M160 135 V158" stroke="#08665c" stroke-width="1.6"/>'
        + txt(14, 24, "Roof beam")
        + txt(306, 24, "Roof beam", anchor="end")
        + txt(160, 178, "6-1/4″ hole", cls="teal", anchor="middle")
    )
    return svg_wrap(
        "s5",
        "Top view of a clean 6-1/4-inch round hole cut through the wood roof between two roof beams.",
        body,
    )


def step6_svg() -> str:
    body = (
        # Flat roof deck
        '<rect x="12" y="148" width="296" height="16" fill="#dfb987"/>'
        # Lower pipe below roof
        '<rect x="92" y="148" width="40" height="36" fill="#c7dae0"/>'
        # 12-inch tall cone sitting flat on roof
        '<path d="M72 146 L90 84 H134 L152 146 Z" fill="#bcd1da"/>'
        '<path d="M56 146 H168" stroke="#2d5061" stroke-width="4.5"/>'
        # Green top cut pipe sticking up 4 to 6 inches above cone
        '<rect x="92" y="46" width="40" height="102" fill="#9de2d0" fill-opacity="0.72" stroke="#08665c" stroke-width="2.2"/>'
        # Dimension bracket for 4-6 inch rise above cone
        '<path d="M74 46 H84 M74 84 H84 M78 46 V84" stroke="#08665c" stroke-width="2"/>'
        # Screened rain cap hovering above top of pipe
        '<rect x="90" y="29" width="44" height="10" fill="#bcd1da"/>'
        '<rect x="92" y="19" width="40" height="10" fill="#eef6f4" stroke-dasharray="2 2"/>'
        '<path d="M72 19 L112 7 L152 19 Z" fill="#98b4c0"/>'
        # Leaders to right labels
        '<path d="M150 22 L166 22 M136 66 L166 66 M146 116 L166 116 M136 172 L166 172" stroke="#537280" stroke-width="1.4"/>'
        + txt(172, 28, "Rain cap")
        + txt(172, 72, "Sticks up 4″–6″", cls="teal")
        + txt(172, 122, "12″ tall cone")
        + txt(172, 178, "Lower pipe")
    )
    return svg_wrap(
        "s6",
        "Side view of the 12-inch tall roof cone with the green top pipe sticking up 4 to 6 inches above it and the rain cap on top.",
        body,
    )


def step7_svg() -> str:
    body = (
        # Wood roof deck
        '<rect x="12" y="138" width="296" height="22" fill="#dfb987"/>'
        # Existing black tar surface
        '<path d="M12 135 H308" stroke="#2e3740" stroke-width="5"/>'
        # Pipe through roof
        '<rect x="82" y="22" width="38" height="156" fill="#d8edf1"/>'
        # 12-inch tall cone & flat base
        '<path d="M62 131 L80 54 H122 L140 131 Z" fill="#b9ced7"/>'
        '<path d="M40 131 H162" stroke="#2d5061" stroke-width="4.5"/>'
        # Black roof cement courses covering flat base and extending 4 in past edges
        '<path d="M18 133 L42 125 H68 M134 125 H160 L186 133" stroke="#2c353e" stroke-width="7"/>'
        # Yellow fiberglass mesh embedded inside black cement
        '<path d="M24 131 L44 125 H66 M136 125 H158 L180 131" stroke="#f7ca38" stroke-width="3" stroke-dasharray="6 3"/>'
        # Clean gravel pushed back around outside
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3.2" fill="#77848a" stroke="none"/>'
            for x, y in [
                (198, 130), (208, 128), (218, 130), (229, 129),
                (240, 130), (252, 128), (264, 130), (276, 129),
                (288, 130), (299, 129),
            ]
        )
        # Leaders
        + '<path d="M128 52 L148 44 M156 120 L166 94" stroke="#537280" stroke-width="1.4"/>'
        + txt(154, 48, "12″ cone")
        + txt(138, 86, "Cement + yellow mesh", cls="warm", size=15)
        + txt(248, 117, "Gravel")
        + txt(216, 180, "Wood roof")
    )
    return svg_wrap(
        "s7",
        "Cross-section showing the flat metal base sealed in black roof cement and yellow mesh with gravel pushed back outside.",
        body,
    )


def step8_svg() -> str:
    body = (
        # Top of 12-inch tall cone
        '<path d="M56 184 L70 124 H104 L118 184 Z" fill="#b9ced7"/>'
        # 6-inch pipe rising above cone
        '<rect x="70" y="54" width="34" height="130" fill="#d8edf1"/>'
        # Storm ring clamped 1/4 in above cone
        '<path d="M64 120 L70 107 H104 L110 120 Z" fill="#7c97a4"/>'
        # Bold black caulk bead along top edge of storm ring
        '<path d="M69 105 H105" stroke="#08665c" stroke-width="5"/>'
        # Screened rain cap screwed on top of pipe
        '<rect x="68" y="46" width="38" height="15" fill="#bcd1da"/>'
        '<circle cx="75" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<circle cx="87" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<circle cx="99" cy="54" r="2.6" fill="#173847" stroke="none"/>'
        '<rect x="70" y="30" width="34" height="16" fill="#eef6f4" stroke-dasharray="2 2"/>'
        '<path d="M78 30 V46 M87 30 V46 M96 30 V46 M70 38 H104" stroke="#64808c" stroke-width="1"/>'
        '<path d="M48 30 L87 10 L126 30 Z" fill="#96b2bf"/>'
        # Leaders
        '<path d="M110 42 L120 42 M109 104 L120 100 M112 117 L120 134" stroke="#537280" stroke-width="1.4"/>'
        + txt(124, 46, "Screened cap · 3 screws")
        + txt(124, 104, "Black caulk", cls="teal")
        + txt(124, 142, "Storm ring")
    )
    return svg_wrap(
        "s8",
        "Close-up showing the storm ring clamped above the cone with black caulk on its top edge and the screened rain cap screwed on top.",
        body,
    )


def step9_svg() -> str:
    body = (
        # Left: end view of 6-inch pipe with 3 evenly spaced screws
        '<circle cx="76" cy="86" r="46" fill="#ffffff" stroke="#2d5061" stroke-width="2.2"/>'
        '<circle cx="76" cy="86" r="40" fill="none" stroke="#5aa191" stroke-width="1.6"/>'
        '<circle cx="76" cy="43" r="5" fill="#08665c" stroke="none"/>'
        '<circle cx="38" cy="108" r="5" fill="#08665c" stroke="none"/>'
        '<circle cx="114" cy="108" r="5" fill="#08665c" stroke="none"/>'
        # Right: side view of pipe joint + foil tape over round joint & vertical side seam
        '<rect x="190" y="28" width="58" height="118" fill="#d3e3e8"/>'
        # Vertical side seam foil tape strip
        '<rect x="212" y="28" width="14" height="118" fill="#bce8dc" stroke="#08665c" stroke-dasharray="4 3"/>'
        # Horizontal round-joint foil tape wrap
        '<rect x="180" y="68" width="78" height="36" rx="2" fill="#9edfd0" fill-opacity="0.88" stroke="#08665c" stroke-width="2"/>'
        '<path d="M180 86 H258" stroke="#2d5061" stroke-width="1.8" stroke-dasharray="5 3"/>'
        + txt(219, 20, "Side seam", cls="teal", anchor="middle")
        + txt(76, 174, "3 short screws", anchor="middle")
        + txt(219, 174, "Silver foil tape", cls="teal", anchor="middle")
    )
    return svg_wrap(
        "s9",
        "End view of three short screws spaced around a pipe joint and side view of silver foil tape sealing the joint and side seam.",
        body,
    )


def step10_svg() -> str:
    body = (
        # Roof deck line + sealed cone at top
        '<rect x="12" y="66" width="128" height="10" fill="#dfb987"/>'
        '<rect x="66" y="14" width="32" height="162" fill="#d8edf1"/>'
        '<path d="M52 66 L64 26 H100 L112 66 Z" fill="#b9ced7"/>'
        # Gentle garden hose water spray droplets on roof
        '<path d="M14 38 L30 34" stroke="#145680" stroke-width="4.5"/>'
        '<path d="M34 34 Q46 28 56 42 M35 40 Q45 38 54 52 M36 46 Q44 48 50 60" stroke="#2d87ba" stroke-width="2" stroke-dasharray="3 3"/>'
        # Dry attic check circle below roof
        '<circle cx="118" cy="96" r="13" fill="#c7f0e4" stroke="#08665c" stroke-width="2"/>'
        '<path d="M112 96 L116 101 L125 91" stroke="#08665c" stroke-width="2.6"/>'
        # Kitchen ceiling line + fireblock caulk + 6-inch trim ring at bottom
        '<rect x="12" y="136" width="128" height="10" fill="#e5d5bc"/>'
        '<circle cx="64" cy="136" r="4.5" fill="#c95922" stroke="none"/>'
        '<circle cx="100" cy="136" r="4.5" fill="#c95922" stroke="none"/>'
        '<rect x="52" y="146" width="60" height="10" rx="2" fill="#8fa7b3"/>'
        # Labels on right
        + txt(150, 44, "Hose test on roof", cls="blue")
        + txt(150, 101, "Watch dry in attic", cls="teal")
        + txt(150, 156, "Caulk + trim ring")
    )
    return svg_wrap(
        "s10",
        "Hose water test around the roof cone while watching dry inside the attic, and fireblock caulk plus trim ring at the kitchen ceiling.",
        body,
    )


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


PARTS_ON_SITE = [
    (
        "img",
        "assets/component-reference/round-metal-duct-example.jpg",
        "6-inch round metal pipe sections showing crimped end",
        "6″ round metal pipe",
        "7 pieces (2 ft each)",
    ),
    (
        "img",
        "assets/component-reference/spring-damper.jpg",
        "6-inch round metal spring flapper",
        "6″ spring flapper",
        "1 piece (goes in attic pipe)",
    ),
    (
        "img",
        "assets/component-reference/tall-cone-flashing.jpg",
        "12-inch tall flat-roof metal cone flashing on flat base",
        "12″ tall flat-roof cone",
        "1 piece (flat base)",
    ),
    (
        "img",
        "assets/component-reference/storm-collar.jpg",
        "6-inch metal storm ring",
        "6″ metal storm ring",
        "1 piece (sits above cone)",
    ),
    (
        "img",
        "assets/component-reference/screened-rain-cap.jpg",
        "6-inch rain cap with bird screen",
        "6″ rain cap with screen",
        "1 piece (top of pipe)",
    ),
    (
        "svg",
        None,
        None,
        "Metal strap, screws & foil tape",
        "Short 1/2″ screws, black roof cement, yellow mesh & caulk",
    ),
]


def build_step_pages():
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
                ),
                (
                    2,
                    diagram_box(step2_svg()),
                    "Screw a 2×4 between the ceiling beams & strap the pipe",
                    (
                        "Cut a 2×4 block snug between two ceiling beams next to the pipe and screw it in "
                        "(clear of old wires; never cut into the beams). Snap the pipe seam shut with the "
                        "<strong>crimped narrow end pointing UP</strong>, and screw two metal straps from the pipe to "
                        "the 2×4 so the wood — <strong>not the hood</strong> — holds the weight."
                    ),
                ),
                (
                    3,
                    diagram_box(step3_svg()),
                    "Slide in the 6″ spring flapper & add one top strap",
                    (
                        "Slide the 6″ spring flapper into the pipe in the attic where you can reach it, with the "
                        "<strong>arrow pointing UP</strong>, and push both flaps by hand so they swing freely. "
                        "Wrap one metal strap higher up and screw it to the <strong>side of a roof beam</strong> so "
                        "the pipe cannot wobble (never screw up into the roof boards)."
                    ),
                ),
            ],
        },
        {
            "badge": "Steps 4–6",
            "title": "Cut the roof hole & test-fit the pipe",
            "lead": "Work on a dry day. Scrape the gravel back to black tar, cut one clean round hole, and test-fit the tall cone before opening cement.",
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
                ),
                (
                    5,
                    diagram_box(step5_svg()),
                    "Cut a clean 6-1/4″ round hole",
                    (
                        "Put a drop cloth below to catch dust and tar crumbs, then drill one small center mark up from "
                        "the attic. Cut a smooth 6-1/4″ round hole straight through the wood roof so the 6″ pipe slides "
                        "up without forcing, and never cut a roof beam."
                    ),
                ),
                (
                    6,
                    diagram_box(step6_svg()),
                    "Test-fit the tall cone & cut the top pipe",
                    (
                        "Set the 12″ tall roof cone flat on the scraped tar (no cement yet) and slide the 6″ pipe up "
                        "through it. Cut the top pipe so it sticks up <strong>4″ to 6″ above the top of the cone</strong> "
                        "(add the overlap where the pipes slip together), and test-fit the screened rain cap before opening cement."
                    ),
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
                    diagram_box(step7_svg()),
                    "Seal the flat base with black cement & yellow mesh",
                    (
                        "Spread a 1/8″ layer of black roof cement on the clean tar, press the flat metal base down hard, "
                        "and screw the edges into the wood roof. Spread cement 4″ past all four edges, press the 6″ yellow "
                        "mesh flat into it, cover all yellow mesh with a second coat, and push clean gravel back outside (no torch)."
                    ),
                ),
                (
                    8,
                    diagram_box(step8_svg()),
                    "Clamp the storm ring & screw on the rain cap",
                    (
                        "Slide the 6″ metal storm ring down around the pipe to 1/4″ above the cone, tighten its tab snug, "
                        "and run a smooth bead of black roof caulk around its top edge against the pipe. Screw the 6″ "
                        "screened rain cap onto the pipe top with three short 1/2″ screws."
                    ),
                ),
                (
                    9,
                    diagram_box(step9_svg()),
                    "Put 3 short screws & silver foil tape on every indoor joint",
                    (
                        "Inside the attic and kitchen, put <strong>three short 1/2″ screws</strong> evenly around each "
                        "pipe joint — check first that no screw touches the moving flaps at the hood or attic flapper. "
                        "Wipe dust off the metal and press <strong>silver foil tape</strong> tight over every joint, screw head, and side seam."
                    ),
                ),
                (
                    10,
                    diagram_box(step10_svg()),
                    "Seal the ceiling gap & hose-test for leaks",
                    (
                        "Fill the gap around the pipe at the kitchen ceiling with fireblock caulk and slide on the 6″ "
                        "trim ring. Gently spray water around the roof cone with a garden hose while a helper watches "
                        "inside the attic to make sure no drops get in."
                    ),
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
const parts=[...document.querySelectorAll('section.sheet')],links=[...document.querySelectorAll('[data-jump]')],other=document.querySelector('.other');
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


def render_page1_parts() -> str:
    cards = []
    for media_kind, src, alt, name, qty in PARTS_ON_SITE:
        if media_kind == "img":
            media = f'<img src="{escape(src)}" alt="{escape(alt)}">'
        else:
            media = supplies_card_svg()
        cards.append(
            f'<div class="part-card">'
            f'<div class="part-media">{media}</div>'
            f'<div class="part-info"><strong>{nb(name)}</strong><span>{nb(qty)}</span></div>'
            f"</div>"
        )
    return '<div class="parts-grid">' + "".join(cards) + "</div>"


def render_builder_page5(data: dict) -> str:
    rows = []
    for item in data.get("shopping_list", []):
        rows.append(
            "<tr>"
            f'<td class="qty">{nb(item["qty"])}</td>'
            f'<td>{nb(item["name"])}</td>'
            f'<td class="sku">{nb(item["sku"])}</td>'
            "</tr>"
        )
    table_html = (
        '<table class="spec-table">'
        "<thead><tr><th>Qty</th><th>Part</th><th>Model / Store SKU</th></tr></thead>"
        f'<tbody>{"".join(rows)}</tbody></table>'
    )
    notes_html = (
        '<div class="checks-box">'
        "<h2>Pre-Checked Engineering &amp; Code Notes (Already Verified — Not Crew Tasks)</h2>"
        '<ul class="checks-list">'
        "<li><strong>Hood already mounted:</strong> Zephyr Savona ZSA-E30AS (6″ round vertical outlet, Dining Subpanel circuit 7, 15 A breaker); upper stainless cover extension stays deferred (no ceiling box).</li>"
        "<li><strong>Duct equivalent length — PASSED (about 41 eq. ft, well under 100 eq. ft max):</strong> About 11 ft straight vertical 26-ga galvanized pipe (no elbows) plus 30 ft cap allowance equals about 41 eq. ft (Zephyr manual p. 2 max 100 eq. ft).</li>"
        "<li><strong>Rooftop clearances — PASSED (2025 CMC §502.2.1):</strong> Exits beside existing interior flues in the center of the multi-story flat roof (well over 3 ft from lot lines and windows, over 30 ft above public walkways, and clear of rooftop intakes).</li>"
        "<li><strong>Makeup air — CHECKED (2022/2025 CMC Ch. 5 &amp; Ch. 7, SF DBI M-07):</strong> Multi-unit R-2 scope does not trigger the 400 CFM single-family CRC damper rule, and Unit 4 has no in-unit open natural-draft gravity flues (no in-unit water heater; new attic furnace under C-20 scope uses mechanical power-vent or sealed direct-vent).</li>"
        "</ul></div>"
    )
    sources = data.get("sources", {})
    refs = "".join(
        f'<a target="_blank" rel="noopener" href="{escape(url)}">{escape(label)}</a>'
        for label, url in sources.items()
    )
    return table_html + notes_html + (f'<div class="refs screen">{refs}</div>' if refs else "")


def render(data: dict, kind: str) -> str:
    prefix = kind[0]
    alt = "guided" if kind == "builder" else "builder"
    is_builder = kind == "builder"
    total_pages = 5 if is_builder else 4
    other_max = 4 if is_builder else 5
    labels = data["builder_parts"] if is_builder else data["guided_parts"]
    short_labels = data["builder_short_parts"] if is_builder else data["guided_short_parts"]
    rev = data.get("revision", "R14")
    title = f"Kitchen hood exhaust · {kind.title()} · {rev}"

    nav = "".join(
        f'<a data-jump href="#{prefix}-part-{i}" aria-label="Page {i} {escape(label)}">'
        f'<span class="wide">{i}\u00a0{escape(label)}</span>'
        f'<span class="mini">{i}\u00a0{escape(short_labels[i - 1])}</span></a>'
        for i, label in enumerate(labels, 1)
    )
    nav += (
        f'<a class="other" data-prefix="{alt[0]}" data-max="{other_max}" '
        f'href="{alt}-en.html#{alt[0]}-part-1">{alt.title()}</a>'
    )

    sections_html = []

    # Page 1: Parts on Site
    p1_footer = (
        f'<footer><span>Kitchen hood · {escape(rev)} · Page 1 of {total_pages}</span>'
        f'<a class="screen" href="{kind}-en.pdf">Print PDF</a>'
        f'<a class="screen" href="{alt}-en.html#{alt[0]}-part-1">{alt.title()} view</a>'
        f'<a href="#{prefix}-part-2">Next · {escape(labels[1])} ›</a></footer>'
    )
    sections_html.append(
        f'<section class="sheet" id="{prefix}-part-1">'
        f'<header>{kind.title()} · Page 1 of {total_pages} <em>{escape(data["status"])}</em></header>'
        f"<h1>Vent the kitchen hood straight out the flat roof</h1>"
        f'<p class="lead">The hood is already mounted on the wall. Use the parts on site below to run one straight 6″ metal pipe up through the attic and out the tar-and-gravel roof.</p>'
        f"{render_page1_parts()}"
        f'<div class="safety"><strong>Before you start:</strong> Turn off the kitchen hood breaker (#7) at the Dining Subpanel. Leave the upper stainless hood cover off for later.</div>'
        f"{p1_footer}</section>"
    )

    # Pages 2–4: Visual DIY Step Pages (Steps 1–10)
    for page_offset, spec in enumerate(build_step_pages(), start=2):
        step_cards = []
        for step_num, visual_html, step_title, step_body in spec["steps"]:
            step_cards.append(
                f'<article class="step-card">'
                f"{visual_html}"
                f'<div class="step-body">'
                f'<div class="step-head"><span class="step-badge">Step {step_num}</span><h2>{nb(step_title)}</h2></div>'
                f"<p>{wrap_body_fractions(step_body)}</p>"
                f"</div></article>"
            )
        nxt = page_offset + 1 if page_offset < total_pages else 1
        nxt_label = (
            f"Next · {escape(labels[page_offset])} ›"
            if page_offset < total_pages
            else "Back to Parts on Site ↑"
        )
        cls_extra = " dense-4" if spec["dense"] else ""
        nxt_cls = ' class="screen"' if page_offset == total_pages else ""
        sections_html.append(
            f'<section class="sheet{cls_extra}" id="{prefix}-part-{page_offset}">'
            f'<header>{kind.title()} · Page {page_offset} of {total_pages} <em>{escape(spec["badge"])}</em></header>'
            f"<h1>{nb(spec['title'])}</h1>"
            f'<p class="lead">{nb(spec["lead"])}</p>'
            f'<div class="steps">{"".join(step_cards)}</div>'
            f'<footer><span>Kitchen hood · {escape(rev)} · Page {page_offset} of {total_pages}</span>'
            f'<a class="screen" href="{kind}-en.pdf">Print PDF</a>'
            f'<a class="screen" href="{alt}-en.html#{alt[0]}-part-{page_offset}">{alt.title()} · Page {page_offset}</a>'
            f'<a{nxt_cls} href="#{prefix}-part-{nxt}">{nxt_label}</a></footer>'
            f"</section>"
        )

    # Page 5 (Builder ONLY): Owner Materials List & Pre-Checked Specs
    if is_builder:
        sections_html.append(
            f'<section class="sheet" id="b-part-5">'
            f"<header>Builder · Page 5 of 5 <em>Owner &amp; PM reference</em></header>"
            f"<h1>Owner materials list &amp; pre-checked specs</h1>"
            f'<p class="lead">Ordering codes for the owner and engineering checks already completed — not crew tasks.</p>'
            f"{render_builder_page5(data)}"
            f'<footer><span>Kitchen hood · {escape(rev)} · Page 5 of 5</span>'
            f'<a class="screen" href="builder-en.pdf">Print PDF</a>'
            f'<a class="screen" href="guided-en.html#g-part-1">Guided view</a>'
            f'<a class="screen" href="#b-part-1">Back to Parts ↑</a></footer>'
            f"</section>"
        )

    return (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(title)}</title><style>{CSS}</style></head><body>"
        f'<nav aria-label="Guide pages">{nav}</nav>'
        f'<main>{"".join(sections_html)}</main>'
        f"<script>{JS}</script></body></html>"
    )
