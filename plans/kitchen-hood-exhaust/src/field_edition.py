"""R13. Builder defines the off-the-shelf assembly and code basis. Guided walks the crew step by step."""
from html import escape

CSS = """
*{box-sizing:border-box}
html{scroll-padding-top:76px;background:#eef2f0;color:#152f3c;font:17px/1.44 -apple-system,BlinkMacSystemFont,Arial,sans-serif}
body{margin:0}
a{color:#04625f;text-underline-offset:3px}
nav{position:sticky;top:0;z-index:3;background:#102e3d;color:white;padding:6px 8px;display:flex;justify-content:center;align-items:center;gap:6px}
nav a,nav button{color:inherit;text-decoration:none;line-height:1.2;font-family:inherit;font-weight:650;font-size:15px;border:0;border-radius:8px;background:none;display:inline-flex;align-items:center;min-height:44px;padding:6px 12px;cursor:pointer;white-space:nowrap}
nav a:hover,nav a[aria-current],nav button:hover{background:#c9f4e9;color:#103b40}
nav .other{border:1px solid #769398}
main{max-width:1040px;margin:auto;padding:16px}
section{background:white;border:1px solid #ccdad7;padding:clamp(18px,3.2vw,34px);border-radius:16px;margin:0 0 22px}
header,footer{display:flex;justify-content:space-between;gap:10px;align-items:center}
header{color:#17685e;font-size:14px;font-weight:750;letter-spacing:.07em;text-transform:uppercase}
header em{font-size:13px;font-weight:650;letter-spacing:0;text-transform:none;color:#8b401e;background:#fff1df;padding:5px 9px;border-radius:6px;font-style:normal}
h1{font-size:clamp(26px,3.8vw,36px);line-height:1.1;letter-spacing:-.03em;margin:12px 0 6px}
p{margin:0 0 8px}
.lead{font-size:18px;line-height:1.34;margin-bottom:14px;color:#315363;font-weight:500}
.pair,.grid,.fields,.shop-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pair{margin-bottom:14px}
figure{margin:0;background:#f1f6f5;border-radius:11px;overflow:hidden;display:flex;flex-direction:column}
figure>a{display:block}
img,svg{display:block;width:100%;height:230px;object-fit:cover}
img.attic{object-position:center 40%}
img.roof{object-position:center 39%}
figcaption{font-size:14.5px;line-height:1.34;padding:8px 11px;color:#264959;border-top:1px solid #cfddda}
svg text{font:600 14px Arial,sans-serif;fill:#173e50}
svg .minor{font:13px Arial,sans-serif}
svg .accent{fill:#00675e}
svg .cut{fill:#9a411b}
svg path,svg line,svg circle,svg rect{vector-effect:non-scaling-stroke}
.shop{background:#eef7f5;border:1px solid #b5d6ce;border-radius:10px;padding:11px 13px;margin:0 0 13px}
.shop-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:8px;font-size:15px;color:#0e4f49}
.shop-head span{font-size:13.5px;color:#8b401e;font-weight:650}
.shop-grid{gap:6px 16px;list-style:none;margin:0;padding:0}
.shop-grid li{font-size:14px;line-height:1.3;padding:4px 0;border-top:1px solid #cfe3de;color:#173642}
.shop-grid li:nth-child(-n+2){border-top:0;padding-top:0}
.shop .qty{display:inline-block;font-weight:750;color:#005f56;margin-right:5px}
.shop .sku{display:block;font-size:13px;color:#3d5d6b}
article{padding:10px 0 3px;border-top:1px solid #ccdad7}
h2{font-size:18.5px;line-height:1.2;margin:0 0 6px;letter-spacing:-.01em}
h2 b{display:inline-block;color:#006c60;margin-right:7px}
article p{margin:0}
.grid{gap:11px 22px}
aside,.kit{padding:11px 13px;margin:12px 0;line-height:1.36;border-radius:7px}
aside{background:#fff2df;border-left:4px solid #bd5a1e;color:#6a3313}
.kit{background:#e6f4f0;color:#194944}
.fields{grid-template-columns:repeat(4,1fr);gap:10px;margin:12px 0}
label{font-size:14px;font-weight:650;display:flex;flex-direction:column;justify-content:space-between}
input{font:inherit;color:#0a514b;width:100%;min-width:0;border:1px solid #829c9e;border-radius:6px;margin-top:5px;padding:10px;background:white;min-height:44px}
footer{margin-top:13px;font-size:15px;border-top:1px solid #ccdad7;padding-top:10px;flex-wrap:wrap}
footer a{font-weight:650;display:inline-flex;align-items:center;min-height:44px;padding:4px 6px}
.refs{font-size:14px;line-height:1.4;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center}
.refs a{display:inline-flex;align-items:center;min-height:44px;padding:4px 2px}
small{font-size:14px;color:#4b626d}
a:focus-visible,button:focus-visible,input:focus{outline:3px solid #ec853a;outline-offset:2px}
.mini{display:none}
@media(prefers-color-scheme:dark){
 html{background:#101619;color:#e7eef0}
 a{color:#7cd8cd}
 nav{background:#0b202b;color:#f1f6f5}
 nav a:hover,nav a[aria-current],nav button:hover{background:#7cd8cd;color:#0b202b}
 nav .other{border-color:#5f8790}
 section{background:#172126;border-color:#324852}
 header{color:#7cd8cd}
 header em{background:#3c2616;color:#ffd5ae}
 .lead{color:#bdd0d8}
 figure{background:#ecefed;border:1px solid #3c545e}
 figcaption{color:#1c3a47;background:#e3ecea;border-top-color:#c6d7d3}
 .shop{background:#142b30;border-color:#2b535b;color:#e3eff2}
 .shop-head{color:#8ce2d7}
 .shop-head span{color:#ffca99}
 .shop-grid li{border-top-color:#264850;color:#e3eff2}
 .shop .qty{color:#8ce2d7}
 .shop .sku{color:#a8c5ce}
 article{border-top-color:#314750}
 h2 b{color:#7cd8cd}
 .kit{background:#153634;color:#d6f1eb}
 aside{background:#362213;border-left-color:#ec8a3f;color:#ffdebd}
 input{background:#0f191e;color:#dff5f1;border-color:#4b6a74}
 footer{border-top-color:#314750}
 small{color:#a8bec7}
}
@media(max-width:680px){
 html{font-size:16px;scroll-padding-top:62px}
 main{padding:8px}
 section{padding:14px;border-radius:12px}
 nav{gap:2px;padding:4px 3px}
 nav a,nav button{font-size:13.5px;padding:6px 6px}
 .mini{display:inline}
 .wide{display:none}
 header{flex-wrap:wrap;gap:5px;font-size:11.5px;letter-spacing:.025em}
 header em{font-size:11.5px;padding:4px 7px;white-space:nowrap}
 .lead{font-size:16.5px}
 .grid,.pair,.shop-grid{grid-template-columns:1fr;gap:10px}
 .shop-head{flex-direction:column;gap:2px}
 .shop-grid li:nth-child(2){border-top:1px solid #cfe3de;padding-top:4px}
 .fields{grid-template-columns:1fr 1fr}
 svg{height:auto}
 img{height:186px}
 h2{font-size:17.5px}
 article{padding-top:9px}
 figcaption{font-size:14px}
 .kit,aside{padding:10px 11px}
 footer{font-size:14px}
}
@media(max-width:360px){
 nav a,nav button{font-size:12.5px;padding:6px 4px}
}
@page{size:letter;margin:.35in}
@media print{
 *{print-color-adjust:exact;-webkit-print-color-adjust:exact}
 html,body,main{background:white;color:#152f3c;margin:0;padding:0;font:10.5pt/1.28 Arial,sans-serif}
 nav,.screen{display:none}
 section.sheet{background:white;border:0;padding:0;margin:0;break-after:page;border-radius:0}
 section:last-child{break-after:auto}
 header{color:#17685e;font-size:8.5pt}
 header em{background:#fff1df;color:#8b401e;font-size:8.5pt;padding:3px 7px}
 h1{font-size:19pt;margin:6px 0 4px;color:#152f3c}
 .lead{font-size:10.5pt;margin-bottom:8px;color:#315363}
 .pair,.grid,.shop-grid{grid-template-columns:1fr 1fr;gap:8px 16px}
 .pair{margin-bottom:8px}
 figure{background:#f1f6f5;border:0}
 img,svg{height:172px}
 section#b-part-1 img,section#b-part-1 svg,section#g-part-1 img,section#g-part-1 svg{height:158px}
 figcaption{background:#f1f6f5;color:#264959;border-top-color:#cfddda;padding:5px 7px;font-size:8.5pt;line-height:1.25}
 .shop{background:#eef7f5;border:1px solid #b5d6ce;padding:6px 9px;margin:0 0 8px}
 .shop-head{font-size:9pt;margin-bottom:4px;color:#0e4f49}
 .shop-head span{font-size:8.4pt;color:#8b401e}
 .shop-grid{gap:2px 12px}
 .shop-grid li{font-size:8.3pt;line-height:1.18;padding:2px 0;border-top-color:#cfe3de;color:#173642}
 .shop .qty{color:#005f56}
 .shop .sku{display:inline;font-size:8.1pt;color:#3d5d6b;margin-left:4px}
 .grid article{padding:6px 0 2px;border-top-color:#ccdad7}
 h2{font-size:10.8pt;margin:0 0 3px;color:#152f3c}
 h2 b{color:#006c60}
 .fields{margin:7px 0;grid-template-columns:repeat(4,1fr);gap:8px}
 input{min-height:0;padding:3px 4px;font-size:9pt;border:0;border-bottom:1px solid #5c777f;border-radius:0;background:white;color:#0a514b}
 input::placeholder{color:transparent}
 label,small,.refs,footer{font-size:8.4pt;color:#264959}
 .refs{gap:2px 10px}
 .refs a,footer a{min-height:0;padding:0;display:inline}
 .kit{background:#e6f4f0;color:#194944;margin:7px 0;padding:6px 9px;font-size:9.5pt}
 aside{background:#fff2df;border-left-color:#bd5a1e;color:#6a3313;margin:7px 0;padding:6px 9px;font-size:9.5pt}
 footer{margin-top:7px;padding-top:5px;border-top-color:#ccdad7}
 a{text-decoration:none;color:#135456}
 figure,.shop,aside{break-inside:avoid}
}
"""


def draw(key, title, body):
    return (
        f'<svg viewBox="0 0 360 206" role="img" aria-label="{escape(title)}">'
        f'<defs><marker id="{key}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">'
        f'<path d="M0 0L6 3 0 6Z" fill="#08796e"/></marker></defs>'
        f'<g stroke="#36596b" stroke-width="1.7" fill="none" stroke-linejoin="round">'
        + body.replace("ARROW", f'marker-end="url(#{key})"')
        + "</g></svg>"
    )


def note(x, y, s, c=""):
    return f'<text x="{x}" y="{y}" class="{c}" stroke="none">{escape(s)}</text>'


def photo(name, caption, alt):
    return (
        f'<figure><a href="assets/{name}.jpg" target="_blank" rel="noopener">'
        f'<img class="{name}" src="assets/{name}-preview.jpg" alt="{escape(alt)}">'
        f"</a><figcaption>{caption}</figcaption></figure>"
    )


def fig(key, desc, drawing, caption):
    return "<figure>" + draw(key, desc, drawing) + "<figcaption>" + caption + "</figcaption></figure>"


def pictures():
    route = fig(
        "axis",
        "Attic elevation facing the two old metal flues, with the straight 6-inch single-wall hood duct just to their right.",
        '<path fill="#d4ab79" d="M14 30H347V42H14Z M14 159H347V174H14Z"/>'
        '<path fill="#bdccd1" d="M50 42H79V159H50Z M88 42H119V159H88Z"/>'
        '<path d="M183 25H225V179H183Z" fill="#b5e9dc" stroke="#08796e" stroke-dasharray="5 3"/>'
        '<path d="M204 150V54" stroke="#08796e" stroke-width="3" ARROW/>'
        '<path d="M243 43V158 M237 43H249 M237 158H249"/>'
        + note(14, 22, "Roof deck")
        + note(28, 193, "Old flues")
        + note(180, 197, "New 6″", "accent")
        + note(164, 19, "Plumb line", "accent")
        + note(255, 92, "Measure")
        + note(255, 110, "straight up")
        + note(254, 146, "Ceiling", "minor"),
        "Photo direction · Face the two old metal flues. Plumb straight up from the hung hood collar just to their right.",
    )

    support_plan = fig(
        "splan",
        "Top view of a 2x4 wood cross-block screwed between two ceiling joists with two galvanized hanger straps holding the 6-inch pipe.",
        '<g fill="#dfba89"><rect x="26" y="28" width="28" height="150"/><rect x="306" y="28" width="28" height="150"/></g>'
        '<rect x="54" y="50" width="252" height="28" fill="#ebd0a6"/>'
        '<path d="M146 116V64H102 M214 116V64H258" stroke="#627d8a" stroke-width="6.5" stroke-linecap="round"/>'
        '<circle cx="180" cy="116" r="34" fill="white" stroke="#047465" stroke-width="4.5"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3.5" fill="#18394a"/>'
            for x, y in [
                (40, 58),
                (40, 70),
                (320, 58),
                (320, 70),
                (112, 64),
                (130, 64),
                (230, 64),
                (248, 64),
                (146, 104),
                (146, 126),
                (214, 104),
                (214, 126),
            ]
        )
        + '<path d="M174 26L174 49 M292 38L315 56 M102 138L142 120 M246 138L218 122"/>'
        + note(22, 20, "Joist")
        + note(120, 22, "2×4 cross-block")
        + note(302, 20, "Joist")
        + note(232, 42, "#10 × 3″", "minor")
        + note(156, 121, "6″ pipe", "accent")
        + note(58, 154, "3/4″ straps")
        + note(216, 154, "2 screws each", "minor")
        + note(84, 198, "Framing carries pipe weight", "accent"),
        "Looking down at joists · Screw a snug 2×4 block between sound joists (no joist cuts, clear of old wires). Two straps carry the pipe.",
    )

    support_side = fig(
        "sside",
        "Side elevation in the attic showing lower 2x4 block and load straps, inline Fantech RSK6 spring damper, and upper rafter sway strap.",
        '<rect x="14" y="24" width="66" height="26" fill="#d1ae80"/>'
        '<rect x="14" y="150" width="88" height="26" fill="#d1ae80"/>'
        '<path d="M62 150V176"/>'
        '<rect x="106" y="12" width="52" height="182" fill="#e2f4f1"/>'
        '<path d="M80 35H163V45H80Z" fill="#8da5b0"/>'
        '<rect x="110" y="76" width="44" height="44" fill="#c6ebe2" stroke="#08796e" stroke-dasharray="4 3"/>'
        '<path d="M132 106L116 86 M132 106L148 86" stroke="#08796e" stroke-width="2.5"/>'
        '<circle cx="132" cy="106" r="3" fill="#08796e"/>'
        '<path d="M132 130V60" stroke="#08796e" stroke-width="2.5" ARROW/>'
        '<path d="M68 150H163V160H68Z M106 138H158V150H106Z" fill="#73949f"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="3" fill="#18394a"/>'
            for x, y in [(68, 40), (116, 144), (148, 144), (78, 155), (92, 155)]
        )
        + note(16, 18, "Rafter")
        + note(14, 195, "Joist + 2×4")
        + note(174, 37, "Upper sway strap")
        + note(174, 53, "Side of rafter only", "minor")
        + note(174, 93, "RSK6 inline damper", "accent")
        + note(174, 109, "Air ↑ · blades clear", "minor")
        + note(174, 152, "2×4 block + 2 straps", "accent")
        + note(174, 168, "Carries pipe weight", "minor"),
        "Side view · Lower straps hold weight on the 2×4. Insert the RSK6 damper arrow up in open attic. Loop one upper strap to the rafter side.",
    )

    joint = fig(
        "fit",
        "Dry-fit cut diagram showing clear gap between lower pipe and top section plus bottom and top overlaps.",
        '<path d="M111 15V61H166V15 M111 191V149L115 144V125H162V144L166 149V191" fill="#c7d8df"/>'
        '<path d="M108 146V58L115 52V39H162V52L169 58V146Z" fill="#a0e2d0" fill-opacity=".63" stroke="#08796e" stroke-width="2"/>'
        '<path d="M96 39H70V146H96 M178 61H194V125H178 M171 39H203 M171 146H203" stroke="#90522f"/>'
        '<path d="M139 112V75" stroke="#08796e" ARROW stroke-width="3"/>'
        + note(14, 84, "Cut")
        + note(12, 102, "length")
        + note(207, 44, "Top overlap")
        + note(207, 93, "Clear gap")
        + note(207, 147, "Bottom overlap")
        + note(175, 20, "Rain cap", "minor")
        + note(176, 185, "Lower pipe", "minor"),
        "Dry fit · Green is the cut top pipe. Cut length is clear gap plus bottom overlap plus top overlap so pipe finishes 4″–6″ above the cone.",
    )

    cap = fig(
        "cap",
        "Cross-section of FAMCO TFP6 12-inch tall-cone flat-roof flashing, cold 3-course Henry 208R and 183 mesh patch, storm collar with polyurethane sealant, and FAMCO CTS6 screened rain cap.",
        '<path fill="#d7b182" d="M12 156H122V174H12Z M178 156H348V174H178Z"/>'
        '<path d="M12 153H122 M178 153H348" stroke="#323949" stroke-width="4.5"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="2.3" fill="#6d787d" stroke="none"/>'
            for x, y in [(20, 149), (28, 147), (36, 149), (266, 149), (276, 147), (286, 149), (298, 148), (312, 149), (326, 148), (338, 149)]
        )
        + '<rect x="130" y="48" width="40" height="146" fill="#d8ebef"/>'
        '<path d="M150 184V118" stroke="#08796e" stroke-width="2.6" ARROW/>'
        '<path d="M108 148L128 84H172L192 148Z" fill="#b7cdd6"/>'
        '<path d="M74 148H226" stroke="#36596b" stroke-width="4.5"/>'
        '<path d="M46 151L74 143H110 M190 143H226L254 151" stroke="#af561e" stroke-width="6"/>'
        '<path d="M52 149L76 143H108 M192 143H224L248 149" stroke="#f1c232" stroke-width="2.2" stroke-dasharray="4 3"/>'
        '<path d="M126 82L130 72H170L174 82Z" fill="#8ea7b2"/>'
        '<path d="M128 70H172" stroke="#08796e" stroke-width="3.2"/>'
        '<rect x="128" y="44" width="44" height="12" fill="#b7cdd6"/>'
        '<rect x="130" y="29" width="40" height="15" fill="#eef5f4" stroke-dasharray="2 2"/>'
        '<path d="M140 29V44 M150 29V44 M160 29V44 M130 37H170" stroke="#64808c" stroke-width="1"/>'
        '<path d="M110 29L150 11L190 29Z" fill="#9fb9c5"/>'
        '<path d="M90 62L126 62 M78 122L94 142 M86 190L127 185 M190 24L203 24 M176 74L203 68 M182 104L203 104 M234 142L244 134 M240 181L240 174"/>'
        + note(14, 56, "4″–6″ above", "minor")
        + note(14, 71, "tall cone", "minor")
        + note(14, 118, "Flat flange")
        + note(32, 194, "6″ pipe", "accent")
        + note(206, 24, "Rain cap + 1/4″")
        + note(206, 68, "Storm collar + PL", "accent")
        + note(206, 104, "12″ tall cone")
        + note(206, 130, "3-course + mesh", "cut")
        + note(206, 194, "Wood roof deck", "minor"),
        "Section · Bed the FAMCO TFP6 flat flange in Henry 208R, seal with 3-course Henry 183 mesh, caulk storm collar top lip, and screw on CTS6 cap.",
    )

    seam = fig(
        "seam",
        "Three #8 x 1/2-inch screws spaced 120 degrees apart on an ordinary round joint, sealed with UL 181A-P foil tape.",
        '<circle cx="87" cy="95" r="55" fill="white"/><circle cx="87" cy="95" r="49" stroke="#539687"/>'
        + "".join(
            f'<circle cx="{x}" cy="{y}" r="5" fill="#126b61"/>'
            for x, y in [(87, 43), (42, 121), (132, 121)]
        )
        + '<path d="M206 26V105H267V26 M211 185V75H262V185" fill="#d2e2e7"/>'
        '<path d="M197 70H276V113H197Z" fill="#a4d9cc" fill-opacity=".8"/>'
        '<path d="M198 91H223M249 91H276" stroke-width="3"/>'
        '<path d="M267 104H282 M263 75H282"/>'
        + note(34, 23, "End view")
        + note(50, 91, "3 screws")
        + note(46, 108, "120° apart", "minor")
        + note(28, 176, "Ordinary joint")
        + note(192, 20, "Foil tape")
        + note(286, 80, "Seat")
        + note(286, 108, "Edge")
        + note(278, 155, "Both")
        + note(278, 172, "layers"),
        "Fasten first · Drive three #8 × 1/2″ screws (12, 4, 8 o’clock) through both walls, keep dampers clear, then burnish UL 181A-P foil tape.",
    )

    return [
        (
            photo(
                "attic",
                "Actual attic · Find the pair of old metal flues near the back. Run the new 6″ pipe straight up just to their right. Tap for full view.",
                "Unit 4 attic showing the two old metal flues, timber joists, conduit, and wiring",
            ),
            route,
        ),
        (support_plan, support_side),
        (
            photo(
                "roof",
                "Actual tar-and-gravel roof · Locate the exit from below on a dry day, clear of any ponding low spot. Tap for full view.",
                "Unit 4 flat tar-and-gravel roof showing gravel surfacing and existing vent pipes",
            ),
            joint,
        ),
        (cap, seam),
    ]


FIELDS = [
    ("Collar to ceiling · in", "Ceiling to roof deck · in", "Lot / window clear · ft", "Straight run + 30 · ft"),
    ("Joist clear span · in", "Block height · in", "Damper blades clear", "Rafter strap solid"),
    ("Clear gap · in", "Bottom overlap · in", "Top overlap · in", "Top cut length · in"),
    ("Pipe above cone · in", "All seams foil-taped", "Hose / rain dry check", "Outside airflow ok"),
]

KITS = [
    "Plumb laser or plumb bob, tape measure, pencil, headlamp, walk-boards over joists, and roof fall gear. Check the 12 off-the-shelf items above before cutting.",
    "Saw, drill/driver, level, snips, gloves, ~4 ft of 2×4 lumber, #10 × 3″ wood screws, Oatey 3/4″ galvanized hanger strap, #8 × 1/2″ hex screws, and Fantech RSK6 damper.",
    "Stiff scraper and broom for gravel, jigsaw or keyhole saw, tin snips, crimper, file, marker, gloves, 6″ 26-ga pipe, FAMCO TFP6 12″ tall cone, and FAMCO CTS6 rain cap.",
    "Margin trowel, utility knife, rags, caulk gun, squeegee, Henry 208R Wet Patch, Henry 183 yellow mesh, Loctite PL, storm collar, Nashua 324A foil tape, 3M FB 136, and 6″ trim collar.",
]

HOLDS = [
    "Keep Dining Subpanel circuit 7 locked off and whip access open. Confirm straight plumb path clear of framing, old flues, and porcelain wiring before cutting. Never buy 2-layer Type B gas vent pipe.",
    "Carry all duct weight on the 2×4 cross-block and hanger straps — never hang pipe weight on the Zephyr hood or flashing. Never notch a joist and never drive fasteners into roof sheathing.",
    "Dry weather only. Verify dry sound wood roof decking from below before cutting, never cut a rafter, and stay out of any roof ponding low spot. Keep flashing unsealed until dry-fit passes.",
    "Cold-applied Henry 208R and 183 mesh only — no torch or hot kettle. Confirm both hood collar flaps and RSK6 attic blades swing freely before taping. Decorative upper hood cover stays open.",
]

BUILDER = [
    (
        "Off-the-shelf bill of materials & straight route",
        "Zephyr Savona ZSA-E30AS is already hung. Run dedicated 6″ single-wall 26-ga galvanized steel straight up through attic and tar-and-gravel roof, with no elbows and no ceiling box.",
        [
            (
                "Verify plumb axis & lockout",
                "Lock out Dining Subpanel circuit 7 and keep whip access clear. Plumb the hung Zephyr 6″ collar center through the existing ceiling opening and transfer two wall offsets into the attic just right of the two old metal flues.",
            ),
            (
                "Use single-wall 26-ga steel only",
                "Order the 12 off-the-shelf parts above (7 pcs 6″ × 24″ Imperial GV0380). Never substitute 2-layer Type B double-wall gas vent pipe (aluminum inner liner, unsealed under positive fan pressure, 6-5/8″ outside diameter).",
            ),
            (
                "Check roof clearances (2025 CMC §502)",
                "Verify discharge sits at least 3 ft from property lines and building openings/windows, at least 10 ft above any public way, and clear of ventilation intakes per 2025 CMC Table 402.4.1. Never connect into old flues.",
            ),
            (
                "Equivalent length & makeup air",
                "Check Zephyr limit: straight run in feet plus 30 ft roof-cap allowance stays well under 100 equivalent ft (SFMC §504 / SF M-07). Confirm makeup air and fuel-appliance draft safety; decorative stainless cover stays open.",
            ),
        ],
    ),
    (
        "2×4 cross-block, hanger straps & attic damper",
        "Transfer vertical riser weight into existing sound ceiling joists with simple carpentry and galvanized strap. Add an accessible inline backdraft damper (2025 CMC §504.1.1) and one rafter sway loop.",
        [
            (
                "Install 2×4 ceiling cross-block",
                "Cut ~4 ft of 2×4 lumber snug between two sound ceiling joists right beside the 6″ plumb line. Fasten ends with #10 × 3″ wood screws. Make no joist notches and maintain clear separation from porcelain/knob-and-tube wiring.",
            ),
            (
                "Anchor two 3/4″ load straps",
                "Lock longitudinal pipe seams (crimped end up). Fasten two strips of Oatey 3/4″ galvanized perforated strap to the 26-ga pipe wall (two #8 × 1/2″ screws per strap, clear of seams) and anchor both straps to the 2×4 block.",
            ),
            (
                "Install Fantech RSK6 inline damper",
                "Insert the 6″ galvanized spring backdraft damper inside the accessible vertical attic riser with the Air ↑ arrow pointing up (2025 CMC §504.1.1). Verify both butterfly blades swing fully open and close without hitting screws.",
            ),
            (
                "Brace top at rafter side",
                "Loop one upper 3/4″ galvanized hanger strap around the pipe and fasten to the vertical side of an adjacent roof rafter to stop lateral sway. Drive no fasteners into roof sheathing; ease temporary support and verify plumb.",
            ),
        ],
    ),
    (
        "Cut tar-and-gravel roof & dry-fit tall cone",
        "Confirmed tar-and-gravel flat roof. On a dry day, prepare clean asphalt, cut a clean 6-1/4″ opening clear of rafters, and dry-fit FAMCO TFP6 12″ tall-cone flashing and FAMCO CTS6 cap before sealing.",
        [
            (
                "Inspect deck & clear 12″ gravel ring",
                "Verify dry, solid wood decking and clear rafter bay from below first. On top, confirm the exit sits out of any ponding low spot, then scrape loose gravel back 12″ all around down to clean, solid asphalt.",
            ),
            (
                "Cut 6-1/4″ round roof opening",
                "Protect below, transfer the plumb center up, and cut a clean 6-1/4″ round hole through the roof deck clear of rafters so the 6″ 26-ga pipe slides straight through without forcing or racking the lower joints.",
            ),
            (
                "Dry-set FAMCO TFP6 tall cone",
                "Place the 6″ single-wall flat-roof tall-cone flashing (12″ cone rise on flat base; not B-vent or shingle cap) flat on the scraped asphalt. Slide the vertical pipe up through the cone and verify full seating on the lower riser.",
            ),
            (
                "Measure & cut top riser piece",
                "Size the top section so pipe top finishes 4″–6″ above the 12″ cone top (16″–18″ above deck). Cut length is clear gap plus bottom overlap plus top overlap. Cut square, deburr, and dry-fit the FAMCO CTS6 1/4″-screened rain cap.",
            ),
        ],
    ),
    (
        "Cold 3-course tar seal, storm collar, tape & test",
        "Complete cold-applied tar-and-gravel waterproofing (no torch, no hot kettle), lock and foil-tape every indoor duct seam, close the ceiling opening, and verify water-tightness and outdoor airflow.",
        [
            (
                "Bed & fasten TFP6 flat flange",
                "Lift the flashing, trowel an even 1/8″ bed of Henry 208R Rubberized Wet Patch onto clean dry asphalt, and press the flat flange down firmly so cement squeezes out all four edges. Fasten flange perimeter into sound wood decking.",
            ),
            (
                "Apply 3-course Henry 208R + 183 mesh",
                "Trowel Course 1 of Henry 208R 4″ past all four flange edges, embed Henry 183 6″ yellow fiberglass mesh flat with 2″ corner overlaps, cover all yellow mesh completely with Course 2 of Henry 208R, and press clean dry gravel around perimeter.",
            ),
            (
                "Clamp storm collar & screw CTS6 cap",
                "Slide the Imperial 6″ storm collar to 1/4″ above the tall-cone top, tighten firmly, and tool a continuous bead of Loctite PL Roof & Flashing polyurethane sealant along its upper lip. Fasten the FAMCO CTS6 rain cap with three #8 × 1/2″ screws.",
            ),
            (
                "Fasten, foil-tape, fireblock & test",
                "Drive three #8 × 1/2″ screws (12, 4, 8 o’clock) at each indoor joint, confirm Zephyr and RSK6 flaps swing clear, wipe metal clean, and burnish Nashua 324A (UL 181A-P) foil tape over joints, heads, and seams. Seal ceiling with 3M FB 136 and 6″ trim collar; verify dry attic under hose/rain test and outdoor airflow once circuit 7 is live.",
            ),
        ],
    ),
]

GUIDED = [
    (
        "Grab the exact parts & check the straight path",
        "The Zephyr hood is already hung. You are running one straight 6″ metal pipe up through the attic and out the flat tar-and-gravel roof — simple, off-the-shelf parts, no elbows, no ceiling box.",
        [
            (
                "Power off & line up the ceiling hole",
                "Turn off Dining Subpanel circuit 7 and keep the electrical box easy to reach. Shine a laser or drop a plumb line straight up from the hung hood’s 6″ collar through the ceiling opening, and measure from two walls so you find the exact spot in the attic.",
            ),
            (
                "Buy single-wall 26-ga pipe — not B-vent",
                "Grab the 12 exact store items listed above. Make sure the pipe is single-wall 26-ga galvanized steel (Imperial GV0380). Never buy 2-layer Type B gas vent pipe — its loose inner liner leaks fan air and will not fit 6″ single-wall flashing.",
            ),
            (
                "Check the attic just right of the old pipes",
                "Walk on boards across the joists and match the attic photo. Your new 6″ pipe runs straight up just right of the two old metal flues. Stay clear of old porcelain wiring and rafters, and never tie into an old flue.",
            ),
            (
                "Check roof spacing before cutting",
                "Make sure the roof exit will sit at least 3 ft from windows and property lines and at least 10 ft above any walkway. Measure the straight height in feet and add 30 ft for the cap — keep the total under 100 ft. Leave the upper stainless cover for later.",
            ),
        ],
    ),
    (
        "Support the pipe on wood & add the attic damper",
        "A simple 2×4 block and two metal hanger straps hold the whole pipe cleanly from the ceiling joists so no weight ever sits on the hung hood. Then slip in the spring damper and one top brace.",
        [
            (
                "Screw a 2×4 block between two joists",
                "Measure the gap between two solid ceiling joists right beside the pipe line. Cut a snug piece of 2×4 and fasten both ends with #10 × 3″ wood screws. Never cut into a joist and keep wood and screws well away from old wires.",
            ),
            (
                "Hang the pipe weight on two straps",
                "Snap the pipe’s side seam shut with the crimped end pointing up. Screw two strips of 3/4″ galvanized hanger strap to the pipe (two short #8 × 1/2″ screws each, away from seams) and fasten both straps tight onto the 2×4 block.",
            ),
            (
                "Slip in the Fantech RSK6 spring damper",
                "Slide the 6″ spring backdraft damper into the vertical pipe where you can reach it in the attic, with the Air ↑ arrow pointing up. Reach in and push both flaps to make sure they open and snap shut smoothly with no screws in the way.",
            ),
            (
                "Add one sway strap near the roof",
                "Wrap one piece of 3/4″ hanger strap around the upper pipe and screw it into the side of a nearby roof rafter so the pipe cannot wobble. Never drive screws up into the flat roof boards. Let go of temporary props once plumb.",
            ),
        ],
    ),
    (
        "Cut the flat roof & dry-fit the tall cone",
        "Pick a dry day. Clear the loose gravel down to solid tar, cut one clean round hole, set the tall-cone flashing dry, and size the last pipe section so it sticks up cleanly above the cone.",
        [
            (
                "Check dry wood & scrape gravel back 12″",
                "Check from inside the attic first to be sure the roof boards are dry, solid, and clear of rafters. Up on the roof, pick a spot out of any rain puddle zone and scrape loose gravel back about 12″ all around down to clean black tar.",
            ),
            (
                "Cut a clean 6-1/4″ round hole",
                "Protect the kitchen and attic below. Mark the plumb center from inside, then cut a smooth 6-1/4″ round hole through the roof deck — big enough for the 6″ pipe to slide straight through without bending or forcing.",
            ),
            (
                "Dry-fit the FAMCO TFP6 tall cone",
                "Set the 12″ tall-cone flat-roof flashing flat on the clean scraped tar (check that it fits 6″ single-wall pipe, not B-vent or a sloped shingle roof). Push the pipe up through the cone and check that the bottom sits cleanly on the lower pipe.",
            ),
            (
                "Measure, cut & test-fit the rain cap",
                "Size the top pipe so its rim finishes 4″–6″ above the top of the 12″ cone (16″–18″ above the roof). Measure the clear gap, add both real joint overlaps, cut square, smooth sharp edges, and test-fit the FAMCO CTS6 screened cap before opening cement.",
            ),
        ],
    ),
    (
        "Seal the roof cold, tape inside & test",
        "No torch and no hot kettle needed. Seal the flashing flange cold with Wet Patch and yellow fiberglass mesh, clamp and caulk the storm collar, screw and foil-tape indoor joints, and test.",
        [
            (
                "Bed the flat flange in Henry 208R",
                "Lift the tall cone and spread an even 1/8″ layer of Henry 208R Wet Patch on the clean dry tar. Press the metal flange down hard until black cement squeezes out all four edges, then fasten the flange edges down into solid roof wood.",
            ),
            (
                "Do the 3-course mesh patch & gravel",
                "Spread Course 1 of Henry 208R 4″ past every metal edge. Press 6″ Henry 183 yellow fiberglass mesh flat into the wet cement (overlap corners 2″). Spread Course 2 of Henry 208R until no yellow shows, then press clean dry gravel back around the edge.",
            ),
            (
                "Add storm collar, sealant & rain cap",
                "Slide the 6″ storm collar down to 1/4″ above the tall-cone top and tighten it snug. Run a smooth bead of Loctite PL Roof & Flashing around its top lip where it hugs the pipe, then screw the FAMCO CTS6 screened rain cap on with three #8 × 1/2″ screws.",
            ),
            (
                "Screw, foil-tape, seal ceiling & check",
                "Inside, put three #8 × 1/2″ screws (12, 4, 8 o’clock) in every pipe joint while checking that both hood and attic damper flaps swing freely. Wipe dust off and rub Nashua 324A foil tape tight over all joints, screw heads, and seams. Seal the ceiling gap with 3M FB 136 and snap on the 6″ trim collar; hose-test for a dry attic and check strong outdoor airflow once power is connected.",
            ),
        ],
    ),
]

JS = """
const parts = [...document.querySelectorAll('section')], links = [...document.querySelectorAll('[data-jump]')], other = document.querySelector('.other');
function showPart(){
 let index=parts.filter(s=>s.getBoundingClientRect().top<=100).length-1;
 index=Math.max(0,index);
 links.forEach((a,i)=>i===index?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
 other.href=other.href.split('#')[0]+'#'+other.dataset.prefix+'-part-'+(index+1);
}
addEventListener('scroll',showPart,{passive:true}); addEventListener('load',showPart); showPart();
const boxes=[...document.querySelectorAll('input')];
function localOnly(){document.querySelectorAll('.storage').forEach(x=>x.textContent='Notes stay on this page only. Print before leaving.')}
function loadFields(){
 try{
  if(location.protocol==='file:'){localOnly();return}
  boxes.forEach(x=>{x.value=localStorage.getItem(x.id)||''})
 }catch(e){localOnly()}
}
loadFields();addEventListener('storage',loadFields);addEventListener('pageshow',loadFields);
boxes.forEach(x=>x.addEventListener('input',()=>{
 try{if(location.protocol!=='file:')localStorage.setItem(x.id,x.value)}catch(e){localOnly()}
}));
"""


def render_shopping(items, kind):
    heading = "Exact shopping list (12 off-the-shelf items)" if kind == "guided" else "Bill of materials · exact off-the-shelf items"
    sub = "Single-wall 26-ga steel only · Never Type B gas pipe"
    rows = []
    for item in items:
        qty = escape(item["qty"])
        name = escape(item["name"])
        sku = escape(item["sku"])
        rows.append(
            f'<li><span class="qty">{qty}</span><strong>{name}</strong>'
            f'<span class="sku">{sku}</span></li>'
        )
    return (
        f'<div class="shop"><div class="shop-head"><strong>{heading}</strong><span>{sub}</span></div>'
        f'<ul class="shop-grid">{"".join(rows)}</ul></div>'
    )


def render(data, kind):
    prefix = kind[0]
    alt = "guided" if kind == "builder" else "builder"
    title = "Hood exhaust · " + kind.title() + " · " + data["revision"]
    labels = data["parts"]
    short_labels = data.get("short_parts") or labels
    nav = "".join(
        f'<a data-jump href="#{prefix}-part-{i}" aria-label="Part {i} {escape(label)}">'
        f'<span class="wide">{i}\u00a0{escape(label)}</span>'
        f'<span class="mini">{i}\u00a0{escape(short_labels[i - 1])}</span></a>'
        for i, label in enumerate(labels, 1)
    )
    nav += f'<a class="other" data-prefix="{alt[0]}" href="{alt}-en.html#{alt[0]}-part-1">{alt.title()}</a>'
    output = [
        f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(title)}</title><style>{CSS}</style></head><body>"
        f'<nav aria-label="Work areas">{nav}</nav><main>'
    ]
    sections = BUILDER if kind == "builder" else GUIDED
    pics = pictures()
    shop_html = render_shopping(data.get("shopping_list", []), kind)
    for j, (heading, lead, actions) in enumerate(sections):
        i = j + 1
        block = "".join(
            f"<article><h2><b>{k}</b>{escape(h)}</h2><p>{escape(t)}</p></article>"
            for k, (h, t) in enumerate(actions, 1)
        )
        inputs = "".join(
            f'<label>{escape(field)}<input id="hood-r13-{i}-{k}" autocomplete="off" maxlength="32"></label>'
            for k, field in enumerate(FIELDS[j], 1)
        )
        src_items = data["sources"][j].items()
        if kind == "guided":
            src_items = [
                (label, url)
                for label, url in src_items
                if "CMC" not in label
            ]
        refs = "".join(
            f'<a target="_blank" rel="noopener" href="{escape(url)}">{escape(label)}</a>'
            for label, url in src_items
        )
        nxt = i + 1 if i < 4 else 1
        end = f"Next · {escape(labels[i])} ›" if i < 4 else "Back to parts & route ↑"
        mid_box = shop_html if i == 1 else f'<div class="kit"><strong>Bring</strong> · {escape(KITS[j])}</div>'
        output.append(
            f"""<section class="sheet" id="{prefix}-part-{i}">
<header>{kind} · Part {i} of 4 <em>{escape(data['status'])}</em></header>
<h1>{escape(heading)}</h1><p class="lead">{escape(lead)}</p>
<div class="pair">{''.join(pics[j])}</div>
{mid_box}
<div class="grid">{block}</div>
<aside><strong>Watch out</strong> · {escape(HOLDS[j])}</aside>
<div class="fields">{inputs}</div><p class="screen"><small class="storage">Entries stay in this browser and carry across both views. Print to keep a copy.</small></p>
<div class="refs">{refs}</div>
<footer><span>Kitchen hood · {escape(data['revision'])} · {i} / 4 · Equal-proportion sketches</span>
<a class="screen" href="{kind}-en.pdf">Blank PDF</a>
<a class="screen" href="{alt}-en.html#{alt[0]}-part-{i}">{alt.title()} · Part {i}</a>
<a href="#{prefix}-part-{nxt}">{end}</a></footer></section>"""
        )
    return "".join(output) + f"</main><script>{JS}</script></body></html>"
