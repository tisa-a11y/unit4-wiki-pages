"""Shared display helpers for the Builder and English Guided review editions.
All dimensions come from hood-exhaust-data.json; diagrams identify unmeasured zones.
"""
from __future__ import annotations
import html
from fractions import Fraction
from pathlib import Path
import json
import re

PLAN_DIR=Path(__file__).resolve().parent.parent

def installation_sample_facts(d):
    """Resolve the replacement sample from the shared technical proposal."""
    proposal=d['installation_detail_proposal']
    joint=proposal['joint']
    counts={'two':2,'three':3,'four':4,'five':5,'six':6}
    match=re.search(r'\b(two|three|four|five|six|[2-6])\s+evenly spaced',joint['fastening'],re.I)
    if not match:
        raise ValueError('The proposed joint needs a stated screw count before drawing.')
    token=match.group(1).lower()
    count=counts[token] if token in counts else int(token)
    tape=re.search(r'UL\s*181A-P',joint['seal'])
    if not tape:
        raise ValueError('The shared proposal must state its tape rating.')
    return {'proposal':proposal,'joint':joint,'screw_count':count,'tape_rating':'UL 181A-P','diameter':d['resolved_facts']['duct_diameter_in']}

def esc(value):
    return html.escape(str(value), quote=True)

def number(value):
    if isinstance(value,(int,float)):
        return float(value)
    return float(sum((Fraction(v) for v in str(value).replace('"','').replace('-', ' ').split()), Fraction()))

def inch(value):
    if value is None:
        return 'Measure on site'
    f=Fraction(number(value)).limit_denominator(32);whole=f.numerator//f.denominator;rest=f-whole
    return (str(whole) if whole else '')+(' ' if whole and rest else '')+(f'{rest.numerator}/{rest.denominator}' if rest else '')

def dims(value):
    return f'{inch(value)} in'

def svg(body,label,height=300):
    return f'<svg viewBox="0 0 360 {height}" role="img" aria-label="{esc(label)}">{body}</svg>'

def mounting_svg(f):
    rise=number(f['oem_mounting_rise_in']);spread=number(f['oem_mounting_spread_in']);scale=5
    center=120;bottom=225;mount=bottom-rise*scale;left=center-spread*scale/2;right=center+spread*scale/2
    body=f'''<path d="M{center} 120V255" class="hidden"/>
<path d="M25 {bottom}H320" class="dim"/><text x="25" y="250" class="label">Chosen hood bottom</text>
<path d="M25 {mount}H290" class="dim"/><circle cx="{left}" cy="{mount}" r="4" class="point"/><circle cx="{right}" cy="{mount}" r="4" class="point"/>
<path d="M{left} {mount-5}V126M{right} {mount-5}V126M{left} 132H{right}" class="dim"/>
<text x="120" y="112" text-anchor="middle" class="label">{dims(spread)}</text><text x="120" y="90" text-anchor="middle" class="sub">Check actual hood/template</text>
<path d="M295 {mount}V{bottom}M290 {mount}H300M290 {bottom}H300" class="dim"/><text x="279" y="{(mount+bottom)/2+4}" text-anchor="end" class="label">{dims(rise)}</text>
<text x="197" y="{mount-11}" class="sub">Mounting line</text><text x="120" y="49" text-anchor="middle" class="sub">Plumb centerline</text>
<text x="25" y="281" class="fine">Layout only · check actual hood/template</text>'''
    return svg(body,'Face-on hood wall-screw layout from the maker’s dimensions; verify the actual mounting holes.',300)

def assembly_svg(d):
    f=d['resolved_facts'];s=2;floor=490;ceiling=floor-f['ceiling_plan_aff_in']*s;bottom=floor-f['hood_bottom_planned_aff_in']*s
    width=number(d['appliances']['hood']['width_in'])*s;canopy=number(d['appliances']['hood']['canopy_height_in'])*s
    center=96;pipe=f['duct_diameter_in']*s;range_top=floor-number(d['appliances']['range']['cooktop_aff_in'])*s
    body=f'''<rect x="16" y="82" width="158" height="{ceiling-82}" class="zone"/>
<path d="M12 82H181M12 {ceiling}H181" class="hidden"/>
<path d="M{center-pipe/2} 82V155M{center+pipe/2} 82V155M{center-pipe/2} 179V{ceiling}M{center+pipe/2} 179V{ceiling}" class="open-line"/>
<path d="M81 158L111 165L81 172L111 179" class="break"/>
<rect x="{center-pipe/2}" y="{ceiling}" width="{pipe}" height="{bottom-canopy-ceiling}" class="duct"/>
<rect x="86" y="{ceiling+12}" width="20" height="{bottom-canopy-ceiling-12}" class="cover"/>
<path d="M{center-10} {bottom-canopy}H{center+10}L{center+width/2} {bottom}H{center-width/2}Z" class="metal"/>
<rect x="66" y="{range_top}" width="60" height="{floor-range_top}" class="metal"/>
<path d="M12 490H181" class="dim"/><path d="M80 45H120V73H80Z" class="open-box"/>
<text x="18" y="67" class="fine">Roof</text><text x="22" y="122" class="fine">Attic</text><text x="20" y="{ceiling-9}" class="fine">Ceiling</text><text x="19" y="393" class="fine">Kitchen</text>
<path d="M120 55H191" class="leader"/><text x="199" y="52" class="label">Roof assembly open</text><text x="199" y="72" class="sub">Product / height open</text>
<path d="M111 167H191" class="leader"/><text x="199" y="155" class="label">Measure at hood</text><text x="199" y="175" class="sub">Attic span is not verified</text>
<path d="M106 {ceiling+25}H191" class="leader"/><text x="199" y="{ceiling+24}" class="label">Metal extension open</text><text x="199" y="{ceiling+44}" class="sub">Deferred finish</text>
<path d="M106 {bottom-canopy-12}H191" class="leader"/><text x="199" y="{bottom-canopy-18}" class="label">{dims(f['duct_diameter_in'])} duct inside cover</text><text x="199" y="{bottom-canopy+1}" class="sub">{esc(f['duct_material'])}</text>
<path d="M{center+width/2} {bottom}H191" class="leader"/><text x="199" y="{bottom+12}" class="label">Hood bottom</text><text x="199" y="{bottom+32}" class="sub">{dims(f['hood_bottom_planned_aff_in'])} planned only</text>
<text x="20" y="513" class="fine">South (left)</text><text x="171" y="513" text-anchor="end" class="fine">North (right)</text>'''
    return svg(body,'Facing west. Kitchen datums are planned; dashed roof and attic are unmeasured and shown with a broken height chain.',525)

def cut_svg():
    return svg('''<path d="M28 53H323" class="hidden"/><text x="28" y="26" class="label">Required pipe top</text><text x="28" y="45" class="sub">Set by selected roof assembly</text>
<rect x="90" y="184" width="88" height="111" class="metal"/><path d="M94 53H174V219H94Z" class="duct"/>
<path d="M27 184H211" class="dim"/><text x="215" y="184" class="label">Seated middle</text><text x="215" y="203" class="label">pipe top</text>
<path d="M69 53V184M64 53H74M64 184H74" class="dim"/><text x="59" y="124" text-anchor="end" class="label">A</text>
<path d="M194 184V219M189 184H199M189 219H199" class="dim"/><text x="209" y="231" class="label">J: joint overlap</text>
<text x="28" y="325" class="fine">Nesting schematic · joint direction still open</text>''','Measure A from the seated middle-pipe top to required pipe top. Add J, the actual overlap or insertion at the joint. Nesting is schematic; joint direction remains open.',340)

def component_card(key,title,description):
    manifest=json.loads((PLAN_DIR/'assets/component-reference/source-manifest.json').read_text())
    entry=next(x for x in manifest['assets'] if x['file']==key+'.jpg')
    src=f'assets/component-reference/{key}.jpg'
    attribution=f'<a class="photo-source" href="{esc(entry["source_page_url"])}">Photo: {esc(entry["manufacturer"])}</a>'
    return f'<figure class="component"><img src="{src}" alt="{esc(entry["alt_en"])}"><figcaption><strong>Example · {esc(title)}</strong>{esc(description)}<br>{attribution}</figcaption></figure>'

def crew_requirements(d):
    """Plain field wording from the accepted basis; Builder retains source comparison.

    Extract variable ratings/distances from the owning source strings so a future
    basis change cannot leave a copied number silently stale in Guided.
    """
    source=d['resolved_facts']['verified_requirements']
    def field(key,pattern):
        found=re.search(pattern,source[key])
        if not found:
            raise ValueError(f'Update crew wording for changed source field: {key}')
        return found.group(1)
    rating=field('joint_seal',r'(UL\s+181A)')
    separation=field('roof_survey',r'minimum separation: ([^)]+)')
    height=field('roof_survey',r'minimum discharge height: ([^)]+)')
    screen=field('cap_screen',r'openings (.+?) inch;')
    return {
        'outlet':source['outlet'],
        'joint_seal':f'Mechanically fasten and seal connections. Check for {rating} mastic or metal tape. The exact products, fasteners and joint detail still need confirmation.',
        'cap_screen':f'Check corrosion-resistant screen openings of {screen} inch on the actual cap.',
        'backdraft':'Check that the backdraft protection works with the actual hood and cap.',
        'roof_survey':f'Measure from the proposed outlet to property lines and building openings: at least {separation}. Check for at least {height} public ways, and locate every air intake.',
        'intake_separation':'Air-intake separation still needs confirmation before choosing the exit.',
        'waterproofing':'Use a complete flashing detail compatible with this roof covering and its installation instructions. The roof assembly is still open.',
        'ceiling_closure':'Identify the ceiling assembly and the penetration protection it needs before closing the opening.',
        'makeup_air':'Check interaction with combustion appliances and other exhaust fans. The makeup-air design is still open.'
    }

def withdraw_html(doc):
    """Quarantine the owner-rejected R11 candidate without changing its work content."""
    banner='<aside id="plan-withdrawal" role="alert"><strong>Withdrawn · Owner rejected this edition</strong>The hood is already hung. The remaining duct-to-roof instructions are being rebuilt. Do not build from this plan.</aside>'
    style='<style id="withdrawal-style">#plan-withdrawal{position:sticky;top:0;z-index:1000;padding:12px 18px;background:#7b1e24;color:#fff;font:16px/1.4 system-ui,sans-serif;border-bottom:3px solid #e7a8aa}#plan-withdrawal strong{display:block;margin-bottom:3px}.sheet:before{content:"Withdrawn — rejected edition; do not build from this plan.";display:block;padding:8px 10px;margin-bottom:14px;border:2px solid #a33137;color:#a33137;background:#fff;font:700 14px/1.35 system-ui,sans-serif}@media print{#plan-withdrawal{position:static}}</style>'
    if 'id="plan-withdrawal"' not in doc:
        doc=doc.replace('<body>','<body>'+banner,1)
    if 'id="withdrawal-style"' not in doc:
        doc=doc.replace('</head>',style+'</head>',1)
    doc=re.sub(r'<title>(?!Withdrawn)(.*?)</title>',r'<title>Withdrawn — \1</title>',doc,count=1,flags=re.S)
    doc=re.sub(r'(<a[^>]+href="(?:builder-en|guided-en|readability-preview-en)\.pdf"[^>]*>)PDF(</a>)',r'\1Rejected PDF\2',doc)
    return doc
