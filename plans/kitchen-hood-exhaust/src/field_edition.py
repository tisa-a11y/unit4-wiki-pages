"""R12. Builder defines each assembly. Guided uses the same detail, checks and field log."""
from pathlib import Path
from html import escape
import json
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
CSS="""
*{box-sizing:border-box}html{scroll-padding-top:80px;background:#eef2f0;color:#152f3c;font:17px/1.45 -apple-system,BlinkMacSystemFont,Arial,sans-serif}body{margin:0}a{color:#04625f;text-underline-offset:3px}nav{position:sticky;top:0;z-index:3;background:#102e3d;color:white;padding:8px;display:flex;justify-content:center;align-items:center;gap:6px}nav a,nav button{color:inherit;text-decoration:none;line-height:1.2;font-family:inherit;font-weight:650;font-size:15px;border:0;border-radius:8px;background:none;display:inline-flex;align-items:center;min-height:44px;padding:6px 13px;cursor:pointer}nav a:hover,nav a[aria-current],nav button:hover{background:#c9f4e9;color:#103b40}nav .other{border:1px solid #769398}
main{max-width:1040px;margin:auto;padding:16px}section{background:white;border:1px solid #ccdad7;padding:clamp(18px,3.4vw,38px);border-radius:16px;margin:0 0 22px}header,footer{display:flex;justify-content:space-between;gap:10px;align-items:center}header{color:#17685e;font-size:14px;font-weight:750;letter-spacing:.07em;text-transform:uppercase}header em{font-size:13px;font-weight:650;letter-spacing:0;color:#8b401e;background:#fff1df;padding:5px 9px;border-radius:6px;font-style:normal}h1{font-size:clamp(27px,4vw,39px);line-height:1.1;letter-spacing:-.035em;margin:14px 0 8px}p{margin:0 0 8px}.lead{font-size:19px;line-height:1.35;margin-bottom:16px;color:#315363;font-weight:500}.pair,.grid,.fields{display:grid;grid-template-columns:1fr 1fr;gap:15px}.pair{margin-bottom:16px}figure{margin:0;background:#f1f6f5;border-radius:11px;overflow:hidden;display:flex;flex-direction:column}figure>a{display:block}img,svg{display:block;width:100%;height:235px;object-fit:cover}img.attic{object-position:center 40%}img.roof{object-position:center 39%}figcaption{font-size:15px;line-height:1.35;padding:9px 12px;color:#264959;border-top:1px solid #cfddda}svg text{font:600 14px Arial;fill:#173e50}svg .minor{font:13px Arial}svg .accent{fill:#00675e}svg .cut{fill:#9a411b}svg path,svg line,svg circle,svg rect{vector-effect:non-scaling-stroke}article{padding:11px 0 3px;border-top:1px solid #ccdad7}h2{font-size:19px;line-height:1.2;margin:0 0 7px;letter-spacing:-.01em}h2 b{display:inline-block;color:#006c60;margin-right:7px}article p{margin:0}.grid{gap:12px 24px}aside,.kit{padding:12px 14px;margin:14px 0;line-height:1.38;border-radius:7px}aside{background:#fff2df;border-left:4px solid #bd5a1e;color:#6a3313}.kit{background:#e6f4f0;color:#194944}.fields{grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0}label{font-size:14px;font-weight:650;display:flex;flex-direction:column;justify-content:space-between}input{font:inherit;color:#0a514b;width:100%;min-width:0;border:1px solid #829c9e;border-radius:6px;margin-top:5px;padding:10px;background:white}footer{margin-top:15px;font-size:15px;border-top:1px solid #ccdad7;padding-top:12px;flex-wrap:wrap}footer a{font-weight:650;display:inline-block;padding:5px 0}.refs{font-size:14px;line-height:1.4}.refs a{margin-right:12px}small{font-size:14px;color:#4b626d}a:focus-visible,button:focus-visible,input:focus{outline:3px solid #ec853a;outline-offset:2px}.mini{display:none}
@media(max-width:680px){html{font-size:16px;scroll-padding-top:65px}main{padding:8px}section{padding:15px;border-radius:12px}nav{gap:1px;padding:4px}header{flex-wrap:wrap;gap:5px}header em{white-space:nowrap}nav a,nav button{font-size:14px;padding:5px 6px;white-space:nowrap}@media(max-width:354px){nav a,nav button{font-size:13px;padding:5px 4px}}.mini{display:inline}.wide{display:none}header{font-size:11px;letter-spacing:.025em}header em{font-size:11px;padding:4px}.lead{font-size:17px}.grid,.pair{grid-template-columns:1fr;gap:11px}.fields{grid-template-columns:1fr 1fr}svg{height:auto}img{height:188px}h2{font-size:18px}article{padding-top:10px}figcaption{font-size:14px}.kit,aside{padding:10px 11px}footer{font-size:14px}}
@page{size:letter;margin:.38in}
@media print{*{print-color-adjust:exact;-webkit-print-color-adjust:exact}html,body,main{background:white;margin:0;padding:0;font:11.5pt/1.33 Arial}nav,.screen{display:none}section.sheet{border:0;padding:0;margin:0;break-after:page;border-radius:0}section:last-child{break-after:auto}header,header em{font-size:9pt}h1{font-size:22pt;margin:9px 0 5px}.lead{font-size:12pt;margin-bottom:10px}.pair,.grid{grid-template-columns:1fr 1fr;gap:10px 18px}.pair{margin-bottom:9px}img,svg{height:181px}figcaption{padding:6px 8px;font-size:9.5pt}.grid article{padding:8px 0 2px}h2{font-size:12pt;margin:0 0 4px}.fields{margin:9px 0;grid-template-columns:repeat(4,1fr)}input{padding:5px;font-size:10pt;border:0;border-bottom:1px solid #5c777f;border-radius:0}input::placeholder{color:transparent}label,small,.refs,footer{font-size:9pt}.kit,aside{margin:10px 0;padding:8px 11px;font-size:11pt}footer{margin-top:9px;padding-top:7px}footer a{padding:0}a{text-decoration:none;color:#135456}figure{break-inside:avoid}}
"""
def draw(key,title,body):
    return f'<svg viewBox="0 0 360 206" role="img" aria-label="{escape(title)}"><defs><marker id="{key}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3 0 6Z" fill="#08796e"/></marker></defs><g stroke="#36596b" stroke-width="1.7" fill="none" stroke-linejoin="round">'+body.replace('ARROW',f'marker-end="url(#{key})"')+'</g></svg>'
def note(x,y,s,c=''):
    return f'<text x="{x}" y="{y}" class="{c}" stroke="none">{escape(s)}</text>'
def photo(name,caption,alt):
    return f'<figure><a href="assets/{name}.jpg" target="_blank" rel="noopener"><img class="{name}" src="assets/{name}-preview.jpg" alt="{alt}"></a><figcaption>{caption}</figcaption></figure>'
def fig(key,desc,drawing,caption):
    return '<figure>'+draw(key,desc,drawing)+'<figcaption>'+caption+'</figcaption></figure>'
def pictures():
    route=fig('axis','Attic elevation facing the old pipes. Proposed new duct to their right.',
    '<path fill="#d4ab79" d="M14 30H347V42H14Z M14 159H347V174H14Z"/><path fill="#bdccd1" d="M50 42H79V159H50Z M88 42H119V159H88Z"/><path d="M183 25H225V179H183Z" fill="#b5e9dc" stroke="#08796e" stroke-dasharray="5 3"/><path d="M204 150V54" stroke="#08796e" stroke-width="3" ARROW/><path d="M243 43V158 M237 43H249 M237 158H249"/>'+note(14,22,'Roof deck')+note(28,193,'Old flues')+note(180,197,'New 6″','accent')+note(164,19,'Plumb line','accent')+note(255,92,'Measure')+note(255,110,'here')+note(254,146,'Ceiling','minor'),
    'Photo direction · Stand facing the old pipes. Measure at the new centerline. The hatch height does not apply here.')
    band=fig('band','Top view of the lower load support, two rails on two joists and a split steel band.',
    '<g fill="#dfba89"><rect x="38" y="31" width="31" height="147"/><rect x="291" y="31" width="31" height="147"/></g><path fill="#91a9b6" d="M36 47H324V67H36Z M36 141H324V161H36Z"/><circle cx="180" cy="104" r="36" fill="white" stroke="#047465" stroke-width="5"/><path stroke="#047465" stroke-width="4" d="M180 68V53 M180 140V155"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#18394a"/>' for x,y in [(54,57),(306,57),(54,151),(306,151),(180,57),(180,151),(155,79),(205,79),(155,129),(205,129)])+note(30,22,'Joist')+note(285,22,'Joist')+note(127,22,'Steel rails')+note(163,109,'6″')+note(80,99,'Band')+'<path d="M117 96L143 101 M245 93L207 80"/>'+note(220,110,'Fasteners')+note(76,197,'Each ear bears on a rail','accent'),
    'Looking down · Two rails form one support. Fix both band halves to the pipe. The tabs sticking out from the band are its ears.')
    guide=fig('guide','Elevation of a lower weight support and upper guide fixed to wood.',
    '<path fill="#d1ae80" d="M13 34H77V62H13Z M13 150H89V177H13Z"/><path d="M123 13H177V192H123Z" fill="#e2f4f1"/><path d="M76 42H118V36H182V53H118V50H76Z" fill="#8da5b0"/><path d="M44 138H191V150H44Z M111 121H190V138H111Z" fill="#73949f"/><path d="M150 74V114" ARROW stroke="#08796e" stroke-width="3"/><path d="M102 145H64V166" ARROW stroke="#08796e" stroke-width="3"/>'+note(197,44,'Upper guide')+note(197,62,'Limits sway','minor')+note(195,125,'Lower band')+note(195,144,'Carries weight','accent')+note(20,26,'Rafter')+note(23,194,'Joist')+note(200,190,'Keep joints clear','minor'),
    'Side view · The upper guide braces the pipe sideways. It must allow lengthwise movement. Keep fasteners out of the roof deck.')
    cap=fig('cap','Cross-section of a J-shaped metal exhaust cap and built-up roof flashing.',
    '<path fill="#d7b182" d="M13 142H110V162H13Z M168 142H346V162H168Z"/><path d="M13 139H110 M168 139H346" stroke="#323949" stroke-width="5"/><path d="M114 188V51Q114 26 140 26H200L225 50V76H165V188" fill="#d3e3e9"/><path d="M165 76H225" stroke-width="5" stroke-dasharray="3 3"/><path d="M139 181V57H195V100" ARROW stroke="#08796e" stroke-width="3"/><path d="M114 132H54 M165 132H239" stroke-width="5"/><path d="M26 136L54 125H112 M167 125H239L275 136" stroke="#af561e" stroke-width="6"/><path d="M54 128V151 M222 128V151 M12 129H38 M268 130H348" stroke-width="3"/>'+note(9,26,'Rain hood')+'<path d="M84 25L119 36 M236 64L214 76 M248 111L218 124 M235 178L216 156"/>'+note(241,66,'Screen')+note(206,101,'Air out','accent')+note(253,114,'Patches','cut')+note(232,191,'Wood backing')+note(14,93,'Flange')+'<path d="M53 96L82 131"/>'+note(19,186,'6″ neck')+'<path d="M80 181L113 178"/>',
    'Section · The neck drops inside. The wide metal foot is the flashing flange. Roof patches cover its edges and fasteners on all sides.')
    joint=fig('fit','Two joints and one measured gap showing how to mark the closing piece.',
    '<path d="M111 15V61H166V15 M111 191V149L115 144V125H162V144L166 149V191" fill="#c7d8df"/><path d="M108 146V58L115 52V39H162V52L169 58V146Z" fill="#a0e2d0" fill-opacity=".63" stroke="#08796e" stroke-width="2"/><path d="M96 39H70V146H96 M178 61H194V125H178 M171 39H203 M171 146H203" stroke="#90522f"/><path d="M139 112V75" stroke="#08796e" ARROW stroke-width="3"/>'+note(14,84,'Cut')+note(12,102,'length')+note(207,44,'Top overlap')+note(207,93,'Clear gap')+note(207,147,'Bottom overlap')+note(175,20,'Cap neck','minor')+note(176,185,'Lower pipe','minor'),
    'Dry fit · Green is the closing piece. Measure between the two exposed ends. Add only the overlap you actually get at each end.')
    seam=fig('seam','Fastener positions on a round joint and an overlapping pipe seam.',
    '<circle cx="87" cy="95" r="55" fill="white"/><circle cx="87" cy="95" r="49" stroke="#539687"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#126b61"/>' for x,y in [(87,43),(42,121),(132,121)])+'<path d="M206 26V105H267V26 M211 185V75H262V185" fill="#d2e2e7"/><path d="M197 70H276V113H197Z" fill="#a4d9cc" fill-opacity=".8"/><path d="M198 91H223M249 91H276" stroke-width="3"/><path d="M267 104H282 M263 75H282"/>'+note(34,23,'End view')+note(50,91,'3 screws')+note(46,108,'120° apart','minor')+note(28,176,'Ordinary joint')+note(192,20,'Foil tape')+note(286,80,'Seat')+note(286,108,'Edge')+note(278,155,'Both')+note(278,172,'layers'),
    'Fasten first · At an ordinary joint each screw catches both sheets. Rub foil tape around the screw heads so no air channel remains.')
    return [(photo('attic','Actual attic · Find the pair of old metal flues near the back. The new run belongs just to their right. Tap for the full view.','Attic with old flues, timber joists, conduit and wiring'),route),(band,guide),(photo('roof','Actual tar-and-gravel roof · Identify the exit from below. Existing rooftop pipes do not locate this opening. Tap for the full view.','Low-slope roof with gravel surfacing, openings and existing vent pipes'),joint),(cap,seam)]

# One specification for both views. The handoff between 3 and 4 keeps the cap removable.
FIELDS=[
    ('Outlet to ceiling · in','Ceiling to deck · in','Opening / lot · ft','Intake / type · ft'),
    ('Joist span clear · in','Axis to rafter · in','Pipe gauge / load','Rail / anchor detail'),
    ('Gap · in','Lower lap · in','Upper lap · in','Cut length · in'),
    ('Roof system / lap','Anchor pattern','Measured airflow · cfm','Rain check / date')]
KITS=[
    'Laser or plumb bob, tape, square, pencil, light, camera, stable attic platform and roof fall protection. Use the real collar and a 6″ template.',
    'Level, driver, bits, clamps, eye protection and gloves. Split steel band with bolted ears, two steel channels, end clips, rated wood fasteners and a sliding guide.',
    '6″ smooth rigid galvanized pipe, matching cap and template, temporary support, square, paper strip, marker, snips, file, seam tool and hand crimper. Wear cut-resistant gloves.',
    'Driver, short #8 sheet-metal screws, foil tape rated for bare metal (UL 181A-P), roller, rag, roof primer, flashing cement, roof fasteners, reinforcement, cap sheet and surfacing. Airflow meter and combustion test equipment.']
HOLDS=[
    'Survey and mockup only. Before cuts or connections, clear the route, ceiling assembly, outlet, support, roof repair and makeup air for nearby fuel-burning appliances. Keep power locked off.',
    'Verify the actual gauge and rated fastenings before loading. No weight on the hood, flues or flashing. If a rail misses sound wood or a fastener could reach wiring, stop for a backing detail. Never notch a joist or rafter.',
    'First confirm the Part 4 roof system and dry weather. Keep the cap loose until the stack fits. If a full joint cannot seat, change the section lengths. Never shorten a lap or force the duct sideways.',
    'Use this roof recipe only for a confirmed compatible asphalt built-up system. Stop for coal tar, unknown layers, damp insulation, soft decking, ponding or missing backing.']
BUILDER=[
    ('Locate the straight run above the hood',
     'The Savona ZSA-E30AS is hung. Start at its outlet. Run a dedicated 6″ smooth metal duct straight up, with no elbows or connection to the old chase.',
    [('Transfer the center','Plumb the collar center through the reported ceiling hole. Record offsets from two fixed walls on both levels. Match the attic view. If the hole misses, stop before making another.'),
     ('Check the full opening','Trace both duct and roof template footprints. Identify flue use and required clearances. Treat wiring on porcelain as live and leave loose fill undisturbed. Verify the ceiling rating and matching penetration detail.'),
     ('Plot the discharge','Map the nearest property line and building opening. Allow at least 3 ft to each and 10 ft above a public way. Aim away. Record intake type and distance for the applicable separation check.'),
     ('Check the equipment','Measure straight length in feet and add 30 ft for the cap. Stay within 100 equivalent ft. Check backdraft flap travel and pressure loss. Confirm makeup air and combustion safety before proceeding.')]),
    ('Carry the pipe on the ceiling joists',
     'Use one lower weight support and one upper sway guide. The two rails share one load. Use existing sound wood where it lines up. No boxed frame is assumed. Confirm the Part 3 outlet first.',
    [('Size the support','Measure the actual clear span and total supported weight. Check band capacity and tear-out on the actual shell. The planned 26 gauge is provisional. Verify channel capacity, clips, screw embedment and edge distances for the timber.'),
     ('Seat both rails','Lay the channels across two joists, one under each band ear. Level the pair. Confirm whip access at the hood before setting pipe. Fix all four ends through their clips with structural wood screws from the load table for that span and wood.'),
     ('Secure the lower band','Protect below. Open only to the verified ceiling detail. Lock the long seam, small end up. Support temporarily. Close the bolted halves on smooth pipe away from joints. Use at least two rated fasteners through each half into the duct wall. Secure both bearing ears to the rails.'),
     ('Brace near the roof','Mount the guide bracket to the rafter side. Keep the pipe plumb and round with vertical slip at the guide. Ease off temporary support only after checking both ear seats and all anchors.')]),
    ('Fit the outlet and cut the last section',
     'Proposed outlet · A shop-made galvanized J-cap with a sealed flange and 6″ plain socket projecting below the deck. The hooded outlet sheds rain. No separate cone or curb in this detail.',
    [('Specify the mouth','Use a downturned outlet above gravel and high water, with removable corrosion-resistant screen, ⅜″ clear openings. Target at least 29 sq in net free area. Verify losses, backdraft protection and wind attachment before ordering.'),
     ('Prepare the roof opening','After release, protect below. On a dry roof, clear gravel to sound membrane. Keep the whole flange above high water. Check backing beyond all edges and room for laps. Cut to template. Restore primary roof layers over backing.'),
     ('Trial fit on support','Keep the whip clear. Seat the lower pipe. Dry-set the cap at finished bed height with removable spacers. Mark full engagement at both test joints. Use matching approved laps.'),
     ('Make the closing piece','Cut length equals clear gap plus lower lap plus upper lap. Lift the cap off. Cut square, deburr and restore the top crimp. Fit plain end down. Lower the cap over it to verify both marks.')]),
    ('Flash the cap and seal the duct',
     'Work from both sides. The cap sits flat on the prepared roof while the attic connection remains accessible. Keep all seams visible until checked.',
    [('Bed and anchor the flange','Lift off the cap and remove spacers. For the compatible JM detail, prime both clean flange faces with JM asphalt primer and let dry. Bed in ⅛″ MBR flashing cement. Recheck lap marks. Stagger anchors at 3″ centers into wood.'),
     ('Waterproof all four edges','Embed reinforcing ply and cap sheet across the edges and fasteners onto prepared roofing. Stagger laps per the matched roof detail. Roll out voids. Check corners and restore surfacing without blocking drainage.'),
     ('Fix and seal the metal','Use three short #8 screws per ordinary joint, evenly spaced through both walls. Follow the hood instructions at its collar. Keep the damper clear. Clean, dry and burnish foil over seams, joints and heads.'),
     ('Prove the installation','After electrical release, test each speed, damper closure, outdoor flow, airflow against the SF gas-range table and combustion spillage under worst exhaust. Check for leaks after rain. Restore the specified ceiling seal before closing up. Cover extension stays open.')])]

JS="""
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
def render(data,kind):
    prefix=kind[0]
    alt='guided' if kind=='builder' else 'builder'
    title='Hood exhaust · '+kind.title()+' · '+data['revision']
    labels=data['parts']
    nav=''.join(f'<a data-jump href="#{prefix}-part-{i}" aria-label="Part {i} {label}"><span class="wide">{i} </span>{label}</a>' for i,label in enumerate(labels,1))
    nav+=f'<a class="other" data-prefix="{alt[0]}" href="{alt}-en.html#{alt[0]}-part-1">{alt.title()}</a>'
    output=[f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body><nav aria-label="Work areas">{nav}</nav><main>']
    sections=BUILDER if kind=='builder' else GUIDED
    for j,(heading,lead,actions) in enumerate(sections):
        i=j+1
        block=''.join(f'<article><h2><b>{k}</b>{h}</h2><p>{t}</p></article>' for k,(h,t) in enumerate(actions,1))
        inputs=''.join(f'<label>{field}<input id="hood-r12-{i}-{k}" autocomplete="off" maxlength="32"></label>' for k,field in enumerate(FIELDS[j]))
        refs=''.join(f'<a target="_blank" rel="noopener" href="{escape(url)}">{label}</a>' for label,url in data['sources'][j].items())
        if i==4: refs+='<a href="'+data['sources'][0]['SF hood requirements']+'" target="_blank" rel="noopener">Gas range airflow table</a>'
        if i==2: refs+=' SMACNA · Metal duct supports · Fig. 5-10'
        nxt=i+1 if i<4 else 1
        end=f'Next · {labels[i]} ›' if i<4 else 'Back to layout ↑'
        output.append(f"""<section class="sheet" id="{prefix}-part-{i}">
<header>{kind} · Part {i} of 4 <em>{data['status']}</em></header>
<h1>{heading}</h1><p class="lead">{lead}</p>
<div class="pair">{''.join(pictures()[j])}</div>
<div class="kit"><strong>Bring</strong> · {KITS[j]}</div>
<div class="grid">{block}</div>
<aside><strong>Stop check</strong> · {HOLDS[j]}</aside>
<div class="fields">{inputs}</div><p class="screen"><small class="storage">Entries stay in this browser and carry across both views. Print to keep a copy.</small></p>
<div class="refs">{refs}</div>
<footer><span>Kitchen hood • {data['revision']} · {i} / 4 · Sketches only</span>
<a class="screen" href="{kind}-en.pdf">Blank PDF</a>
<a class="screen" href="{alt}-en.html#{alt[0]}-part-{i}">{alt.title()} · Part {i}</a>
<a href="#{prefix}-part-{nxt}">{end}</a></footer></section>""")
    return ''.join(output)+f'</main><script>{JS}</script></body></html>'

GUIDED=[
    ('Start just right of the old flues',
     'Start at the hung hood. Look straight up from the round outlet. The goal is one straight 6″ metal pipe to daylight, clear of both old flues.',
    [('Line up the existing hole','Lock out hood power. Center a laser over the collar and check the ceiling hole. Measure from two walls you can also find above. A miss means pause. Leave the ceiling intact.'),
     ('Find the same spot upstairs','From a safe platform, match the photo. Hold the 6″ template on the line. Check the full circle up to the deck. Leave fill and wiring alone. Identify the flues and their clearances. Never share a flue.'),
     ('Check the roof side','Mark the same point from both references. Allow 3 ft from openings and property lines and 10 ft above public ways. Point away. Note nearby air intakes so their spacing can be checked.'),
     ('Make sure air can escape','Check that the backdraft flap swings clear. Add 30 ft for the cap to the straight run in feet. Stop above 100 ft total. Check the ceiling opening and how fresh air will replace the exhaust.')]),
    ('Give the duct a place to sit',
     'Two rails make one shelf. The ring on that shelf takes the weight. A second ring near the roof keeps the pipe from rocking. Check the roof outlet in Part 3 before starting.',
    [('Pick the two joists','Measure the clear span and pipe weight. Match the rails, clips and wood screws to the load table. Check that the band fasteners can carry the thin pipe without tearing it. Missing values mean wait.'),
     ('Build the shelf','Once cleared, lay a steel rail under each ring ear. Span both joists. Level them together, then fasten all four ends with clips and rated screws. The ears must sit flat without rocking.'),
     ('Catch the pipe','Keep whip access clear. Protect below. Open only to the cleared ceiling detail. Lock the long seam and hold the pipe upright, narrow end up. Bolt the band closed away from seams. Fix each half to the pipe at least twice. Secure both ears.'),
     ('Steady the top','Fasten the upper guide to the rafter side. Sight up both edges. Leave room to slide vertically. Slowly ease off the temporary support. If it slips, twists or dents, support it again and stop.')]),
    ('Fit the last piece before sealing anything',
     'The roof cap hooks downward to keep rain out. Its neck reaches into the attic. Leave it loose so you can lift it off to fit the last pipe.',
    [('Check the cap in hand','Look for a sealed metal foot and a plain 6″ neck. Use a removable rust-resistant screen with ⅜″ clear holes. Check the 29 sq in free-area target, airflow and wind fastening before cutting.'),
     ('Set the cap down dry','On a cleared, dry roof, protect below. Clear gravel and check sound wood beyond the foot, above high water. Cut to template clear of framing. Restore roof layers over wood. Use removable spacers to mimic the final cement bed. Lower the neck through.'),
     ('Get the length right','Test each end with matching pipe. Mark where it seats. Measure the open gap from the lower pipe tip to the neck rim. Add the two measured overlaps once each. Record all four numbers.'),
     ('Cut, then try it together','Lift off the cap. Wrap paper around the pipe and align the edges for a square line. Snip, file smooth and crimp the top. Slip the bottom over the lower pipe. Lower the cap. Both marks should meet the joint edges.')]),
    ('Keep water out and air moving',
     'The roof layers keep water outside. Screws hold the pipe together. Foil tape stops air leaks. Check the roof system below before opening any roofing materials.',
    [('Seat the metal foot','For the matching asphalt roof only, lift the cap and take out the spacers. Clean both flange faces, apply JM asphalt primer and let dry. Set in ⅛″ MBR flashing cement. Check the marks again. Stagger fasteners every 3″ into wood.'),
     ('Cover every fastener','Embed reinforcing strips and a cap sheet over the flange and onto clean roof membrane. Follow the matched lap widths. Offset seams and roll flat. Check corners for lifted edges before replacing surfacing. Keep the mouth open.'),
     ('Join the metal','Check both marks. Drive three short #8 screws through both layers at each ordinary joint, like 12, 4 and 8 on a clock. Follow the manual at the hood. Rub foil firmly over clean, dry seams, joints and screw heads.'),
     ('Check both ends','After power clearance, run each speed. Check the flap opens and closes. Check outside discharge, measured flow against the gas-range table and combustion spillage with other fans on. Recheck below after rain. Finish the required ceiling seal. Leave the decorative extension for later.')])]
