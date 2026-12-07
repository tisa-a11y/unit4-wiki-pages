from pathlib import Path
import re
css="""
.lighting-tree{display:grid;grid-template-columns:1.08fr 4.6fr;align-items:center;gap:0;margin:2pt 0}
.lighting-tree .tree-source{border:1.3pt solid #365746;padding:5pt;background:#eff4ef;font-size:9pt;text-align:center}
.lighting-tree .tree-source span,.lighting-tree .tree-loads b{display:block}
.lighting-tree .tree-legs{padding:0;margin:0;list-style:none}
.lighting-tree .tree-legs li{display:grid;grid-template-columns:.82fr 1.4fr 2.3fr;position:relative;padding:2pt 0 2pt 15pt;align-items:center;font-size:8.5pt;line-height:1.12;border-left:1.5pt solid #506957}
.lighting-tree .tree-legs li:before{position:absolute;left:0;top:50%;width:11pt;border-top:1.2pt solid #506957;content:''}
.lighting-tree .tree-legs li:nth-child(even){background:#eff2ed}
.lighting-tree .tree-loads{padding-left:4pt}.lighting-tree .tree-loads:before{content:'→ ';font-weight:700}
.branch-overview .transition{border-left:2px dashed #877553;padding:2pt 6pt}
"""
for es,lang in enumerate(['EN','ES']):
 p=next(Path('documents/electrical').glob('*Master*'+lang+'.html'));s=p.read_text()
 t=lambda a,b: b if es else a
 rows=[('kitchen',t('Kitchen','Cocina'),t('Entry controls · SW-ENTRY','Controles · SW-ENTRY'),t('Main light, sink pendants, under-cabinet provision','Luz central, colgantes y previsión bajo alacena')),('bedroom',t('Bedroom','Recámara'),'BDS',t('Centered bedroom light · BDL','Luz central de recámara · BDL')),('dining',t('Dining','Comedor'),'DNS',t('Centered dining light · DNL','Luz central de comedor · DNL')),('living',t('Living','Sala'),'LVS',t('Centered living light · LVL','Luz central de sala · LVL')),('hall',t('Hallway','Pasillo'),t('HSW1 ⇄ HSW2 · two locations','HSW1 ⇄ HSW2 · dos extremos'),t('Both hallway lights · HL1 + HL2','Ambas luces del pasillo · HL1 + HL2')),('attic',t('Attic','Ático'),t('Hatch switch · ASW','Apagador de escotilla · ASW'),t('Both utility lights · ALED-1 + ALED-2','Ambas luces de servicio · ALED-1 + ALED-2'))]
 root=t('Subpanel #9','Subpanel #9')
 legs=''.join('<li data-light-branch="'+k+'"><b>'+r+'</b><span>'+c+'</span><span class="tree-loads">'+l+'</span></li>' for k,r,c,l in rows)
 tree='<div class="lighting-tree"><div class="tree-source"><b>'+root+'</b><span>↓</span><b>'+t('Accessible lighting junction','Caja accesible de alumbrado')+'</b></div><ul class="tree-legs">'+legs+'</ul></div>'
 sec=re.search(r'<section id="E-06A".*?</section>',s,re.S)[0]
 h=t('One lighting feed · six independently controlled branches','Una alimentación de alumbrado · seis ramales con controles independientes')
 sec2=re.sub(r'<h2>(?:Proposed supply for three independently switched lights|Alimentación propuesta para tres luces con control independiente)</h2>.*?</div></div>','<h2>'+h+'</h2>'+tree,sec,flags=re.S)
 sec2=re.sub(r'<p>(?:On this same lighting circuit|El mismo circuito alimenta).*?</p>','<p class="transition"><b>'+t('Pending transition','Transición pendiente')+'</b> · '+t('Old laundry-light circuit → existing closet light. Trace the existing feed and settle final transfer or exception separately.','Circuito anterior de luz → luz existente del clóset de lavandería. Rastrear la alimentación y definir por separado la transferencia o excepción final.')+'</p>',sec2)
 sec2=sec2.replace('Trace any additional control points before choosing cables. Confirm loads, protection, box fill and routes before allocating the source.','Confirm switch functions, lighting load including drivers, protection, access, box fill and routes. The kitchen branch passes through JB-KIT-LIGHT. Add accessible junctions only where needed.').replace('Rastrear otros puntos de control antes de elegir cables. Verificar cargas, protección, capacidad de cajas y recorridos antes de asignar la alimentación.','Verificar controles, cargas incluidas las fuentes, protección, acceso, cajas y recorridos. Cocina pasa por JB-KIT-LIGHT. Añadir cajas accesibles solo donde haga falta.')
 assert sec2!=sec and sec2.count('data-light-branch=')==6
 # Keep logical routing descriptions clear even when viewed independently from the diagram.
 s=s.replace(sec,sec2).replace('→ shared lighting junction → SW-ENTRY (one feed) → three switched cables → JB-KIT-LIGHT → main light, pendants, under-cabinet. → Three room switches/lights on previous sheet.','Kitchen branch: shared lighting junction → SW-ENTRY (one feed) → three switched cables → JB-KIT-LIGHT → main light, pendants, under-cabinet. Three separate room branches: BDS, DNS and LVS → their centered lights.').replace('→ Hall HSW1/HSW2 → HL1/HL2. → Hatch ASW → attic ALED-1/2.','Hall branch: HSW1/HSW2 → HL1/HL2. Attic branch: hatch ASW → ALED-1/2.').replace('→ caja de luces compartida → SW-ENTRY (una alimentación) → tres cables conmutados → JB-KIT-LIGHT → luz principal, colgantes, bajo gabinete. → Tres apagadores/luces en hoja anterior.','Cocina: caja de luces compartida → SW-ENTRY (una alimentación) → tres cables conmutados → JB-KIT-LIGHT → luz principal, colgantes, bajo gabinete. Tres ramales de cuartos: BDS, DNS y LVS → sus luces centrales.').replace('→ Pasillo HSW1/HSW2 → HL1/HL2. → Escotilla ASW → ALED-1/2.','Pasillo: HSW1/HSW2 → HL1/HL2. Ático: escotilla ASW → ALED-1/2.')
 p.write_text(s.replace('</style>',css+'</style>',1))
p=Path('plans/whole-unit-electrical/master-details.css');p.write_text(p.read_text()+css+'''
.master-detail-body .lighting-tree{margin:1rem 0}.master-detail-body .lighting-tree .tree-source,.master-detail-body .lighting-tree li{font-size:1rem}
.master-detail-body .lighting-tree .tree-legs li{padding-top:.4rem;padding-bottom:.4rem}
@media(max-width:700px){.master-detail-body .lighting-tree{display:block}.master-detail-body .lighting-tree .tree-source{text-align:left;display:flex;gap:.4rem;align-items:center}
.master-detail-body .lighting-tree .tree-legs{margin-left:.5rem}.master-detail-body .lighting-tree .tree-legs li{grid-template-columns:1fr;gap:.15rem}
.master-detail-body .lighting-tree .tree-loads{padding:0}}
''')
