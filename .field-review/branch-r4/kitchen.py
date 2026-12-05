from pathlib import Path
from html import escape
import json,hashlib,subprocess,re
p=Path('content/data/whole-unit-electrical-master-data.json')
source=Path('/Users/tisavo/Code/unit4-kitchen-electrical-author-20261204')
kp=Path('content/data/kitchen-electrical-plan-data.json');head='4bea53d35ba8a69c083ce4afe677b0912e9a7aae'
k=json.loads(subprocess.check_output(['git','show',head+':'+str(kp)],cwd=source))
j=json.loads(p.read_text());kr={r['sp']:r for r in k['planned_wire_routes']};wr={r['sp']:r for r in j['planned_wire_routes']};sc={r['space']:r for r in j['subpanel_schedule_20_spaces']};groups={'JB-KIT-WEST':[3,7,8],'JB-KIT-SOUTH':[2,5,6],'JB-KIT-LIGHT':[9]};jb={r['id']:r for r in k['accessible_attic_jboxes']}
for id in groups:
 for n in groups[id]:
  sc[n]['jbox_id']=id
  if n in (2,5,6):
   sc[n]['route_kind']='attic_via_jb';sc[n]['homerun_route']=kr[n]['en'];sc[n]['homerun_points_in']=kr[n]['waypoints_in']
   for prop in ['medium','hold_active','bore_band_aff','waypoints_in','waypoints','en','es','ru','from_node','to_node']:wr[n][prop]=kr[n][prop]
  elif n in (3,7,8):
   sc[n]['homerun_route']=re.sub(r'JB-KIT \(84", 152"\)',id,sc[n]['homerun_route'])
   wr[n]['en']=wr[n]['en'].replace('Kitchen Attic J-Box',id)
j['non_kitchen_attic_spine_field_plan_2026_12_04']['proposed_distribution']['kitchen_interface']={'source_revision':head,'source':'kitchen-electrical-plan-data.json · planned_wire_routes, accessible_attic_jboxes, kitchen_devices','east_in_wall':[1,4],'attic_groups':groups,'staging_status':'Recorded design routes. Exposed framing, box positions, bore/drop locations and shared-path coincidence with the non-kitchen spine require field coordination.','lighting':'#9 kitchen control branch shares the planned non-bathroom lighting circuit. JB-KIT-LIGHT remains its kitchen junction.'}
p.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
P=Path('content/packets.json');s=P.read_text();a=s.index('"key": "whole-unit-electrical-master-r9"');P.write_text(s[:a]+s[a:].replace('"pages": 12','"pages": 13',1))
css=""".kitchen-route-atlas .kitchen-planes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.15in}
.kitchen-route-atlas .kitchen-planes article{border-top:2px solid #496457;padding-top:5pt}
.kitchen-route-atlas .kitchen-planes h2{font-size:11pt}.kitchen-route-atlas .kitchen-planes svg{height:1.85in;width:100%}
.kitchen-route-atlas .kitchen-planes p{margin:4pt 0;font-size:8.9pt}
.kitchen-route-atlas .coverage-lines{display:grid;grid-template-columns:1fr 1fr;gap:.1in}
.kitchen-route-atlas .coverage-lines div{border-left:2px solid #728977;padding-left:5pt}
"""
for es,lang in enumerate(('EN','ES')):
 t=lambda en,sp:sp if es else en
 def lab(x,y,txt,anchor='start',sz=7):
  return f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="700" text-anchor="{anchor}" fill="#233c32" stroke="white" stroke-width="1.8" paint-order="stroke">{escape(txt)}</text>'
 def card(id,room,paths,notes):
  a=jb[id];x,y=a['x_in'],a['y_in'];cx,cy=147,213.75
  graphic='<svg viewBox="-9 89 190 156" role="img" aria-label="'+room+'"><title>'+room+'</title><polygon points="31.5,108 147,108 147,234 0,234 0,174 31.5,174" fill="#eef1eb" stroke="#63756c" stroke-width="1.2"/>'
  if id=='JB-KIT-LIGHT':
   graphic+='<path d="M147 214H158V141H169" stroke="#56666b" stroke-width="1.7" stroke-dasharray="3 2" fill="none"/><path d="M169 137L173 141L169 145L165 141Z" fill="#e4b56a" stroke="#4d432c"/>'+lab(172,155,t('Lighting JB','Caja de luces'),'end',6.2)
  for n,trace,style,end,label in paths:
   graphic+=f'<g data-kitchen-run="{n}">'+''.join(f'<path d="{d}" stroke="#345b51" stroke-width="1.7" stroke-dasharray="{style}" fill="none"/>' for d in ((trace,) if isinstance(trace,str) else trace))+f'<circle cx="{end[0]}" cy="{end[1]}" r="2.5" fill="white" stroke="#29473d"/></g>'
   if label:graphic+=lab(*label)
  graphic+=f'<rect x="{x-2.9}" y="{y-2.9}" width="5.8" height="5.8" fill="white" stroke="#344e3d"/>'
  graphic+=lab(x-6,y-6,id,'end' if id=='JB-KIT-LIGHT' else 'middle',6.8)
  graphic+='<rect x="144" y="210.75" width="6" height="6" fill="#263f3c"/>'+lab(149,225,'Subpanel')+lab(4,101,'N ↑')+'</svg>'
  return '<article><h2>'+room+'</h2>'+graphic+''.join('<p>'+v+'</p>' for v in notes)+'</article>'
 sfile=next(Path('documents/electrical').glob('*Master*'+lang+'.html'));s=sfile.read_text()
 rows=[]
 rows.append(card('JB-KIT-WEST',t('West · counters, range and hood','Oeste · cubierta, estufa y campana'),[(3,'M147 213.75V141H76H31.5V165.25V117.25','none',(31.5,117.25),(34,115,'W2')),(7,'M149 213.75V143H76V141H31.5','5 2',(31.5,141),(24,137,'RG-1','end')),(8,'M145 213.75V139H76V141H31.5V143.25','2 2',(31.5,143.25),(24,151,'HD-1','end'))],[t('<b>3 · West counter.</b> Drop to W1. Its protected continuation serves W2.','<b>3 · Cubierta oeste.</b> Bajar a W1. Su continuación protegida alimenta W2.'),t('<b>7 · Range.</b> Dedicated drop to RG-1, the range igniter.','<b>7 · Estufa.</b> Bajada propia a RG-1 para encendido.'),t('<b>8 · Hood.</b> Separate drop to HD-1. Coordinate with the duct and enclosure.','<b>8 · Campana.</b> Bajada independiente a HD-1. Coordinar ducto y cubierta.')]))
 rows.append(card('JB-KIT-SOUTH',t('South · counter and under-sink','Sur · cubierta y bajo tarja'),[(2,'M147 213.75V204H92H123V234H85','none',(85,234),(107,229,'S1 → S2','middle')),(5,'M147 215V206H92V204H71V234','5 2',(71,234),(68,223,'DW-L','end')),(6,'M147 212V202H92V204H73V234','2 2',(73,234),(68,239,'GD-R','end'))],[t('<b>2 · South counter.</b> Drop to S1. S2 continues on its protected side.','<b>2 · Cubierta sur.</b> Bajar a S1. S2 sigue en su lado protegido.'),t('<b>5 · Dishwasher.</b> Drop to the left under-sink GFCI, DW-L.','<b>5 · Lavavajillas.</b> Bajar al GFCI izquierdo bajo tarja, DW-L.'),t('<b>6 · Disposal.</b> Drop to the right GFCI, GD-R. Keep its feed and neutral separate from 5.','<b>6 · Triturador.</b> Bajar al GFCI derecho GD-R; alimentación y neutro separados del 5.')]))
 rows.append(card('JB-KIT-LIGHT',t('North entry · lighting branch','Entrada norte · ramal de alumbrado'),[(9,('M169 141H155V108H141','M141 108H128V132'),'none',(141,108),(139,102,'SW-ENTRY','end'))],[t('<b>9 · Lighting.</b> The proposed non-bathroom lighting junction sends one feed to SW-ENTRY (entry controls); three switched cables then run to JB-KIT-LIGHT.','<b>9 · Alumbrado.</b> La caja propuesta de luces fuera del baño envía una alimentación a SW-ENTRY (control de entrada); tres cables conmutados llegan después a JB-KIT-LIGHT.'),t('SW-ENTRY controls the kitchen ceiling light, two sink pendants and under-cabinet provision. Confirm the branch between the two junctions in the attic.','SW-ENTRY controla luz central, dos colgantes y previsión bajo alacena. Confirmar en el ático la conexión entre las dos cajas.')]))
 title=t('Kitchen cables that pass through the attic','Cables de cocina que pasan por el ático')
 link='<a data-draw-to="E-06A-kitchen" href="#E-06A-kitchen">'+t('Kitchen attic routes →','Recorridos de cocina por ático →')+'</a>'
 s=s.replace('The three kitchen boxes belong to E-03.','Follow the kitchen attic routes on the next sheet.').replace('Las tres cajas de cocina se detallan en E-03.','La hoja siguiente muestra los recorridos de cocina por el ático.')
 i=s.index('</section>',s.index('<section id="E-06A-branches"'));f=s.rfind('</p>',s.index('<section id="E-06A-branches"'),i);s=s[:f]+' · '+link+s[f:]
 cov=[(t('Through the attic, outside the kitchen','Por el ático, fuera de cocina'),t('9 lighting; 10 Bedroom/Hall outlets; 12 alarms; 13 bathroom; 14 laundry; 15 furnace; 16 service outlet; 17 Dining and 18 Living outlets. See the two preceding maps for the distinct feeds.','9 alumbrado; 10 contactos recámara/pasillo; 12 alarmas; 13 baño; 14 lavandería; 15 calefactor; 16 servicio; 17 contactos comedor y 18 sala. Los mapas anteriores separan las alimentaciones.')),(t('East wall and open spaces','Muro este y espacios de reserva'),t('1 East counter (E1 → E2) and 4 refrigerator (REF-1) use the open east wall in the kitchen design. Spaces 11, 19 and 20 have no assigned feed. The empty future raceway has no current cable.','1 cubierta este (E1 → E2) y 4 refrigerador (REF-1) van por el muro este abierto. Los espacios 11, 19 y 20 quedan sin alimentación asignada. La canalización futura vacía aún no lleva cable.'))]
 sec='<section id="E-06A-kitchen" class="sheet field-detail kitchen-route-atlas"><header><small>1231 11th Avenue · Unit 4 / E-06A / 2026-12-04</small><h1>'+title+'</h1><p>'+t('North is up. Start at the Subpanel on the dining side. Each circuit listed below has its own cable. Line spacing and wall drops are diagrammatic.','Norte arriba. Partir del subpanel del lado del comedor. Cada circuito indicado lleva su propio cable. Las separaciones y bajadas son esquemáticas.')+'</p></header><div class="kitchen-planes">'+''.join(rows)+'</div><h2>'+t('Panel coverage and route limits','Cobertura del tablero y límites de las rutas')+'</h2><div class="coverage-lines">'+''.join('<div><h2>'+a+'</h2><p>'+b+'</p></div>' for a,b in cov)+'</div><p>'+t('The current kitchen design sends 2, 5 and 6 overhead through JB-KIT-SOUTH. Its earlier in-wall option needs a separate route decision. Check actual framing, access, drop bays and box fill. John’s proposed hallway/dining spine locates the non-kitchen pathway; where a kitchen cable shares it is unmeasured.','El diseño de cocina lleva 2, 5 y 6 por arriba vía JB-KIT-SOUTH. La antigua alternativa dentro del muro requeriría otra decisión. Verificar estructura, acceso, huecos de bajada y capacidad de cajas. El paso común de John cubre las áreas fuera de cocina; falta medir si algún tramo coincide.')+'</p><p><a href="../../plans/kitchen-electrical/" data-kitchen-guide="true">'+t('Kitchen electrical guide','Guía eléctrica de cocina')+'</a> · <a data-draw-to="E-06A-routes" href="#E-06A-routes">'+t('Other attic routes','Otros recorridos del ático')+'</a></p><footer>E-06A · '+t('Kitchen interface • see E-03 for wall details','Interfaz con cocina • detalles de muros en E-03')+'</footer></section>'
 i=s.index('</section>',s.index('<section id="E-06A-branches"'))+len('</section>');s=s[:i]+'\n'+sec+s[i:]
 sfile.write_text(s.replace('</style>',css+'</style>',1))
p=Path('plans/whole-unit-electrical/master-details.js');s=p.read_text().replace('["E-06A-branches","E-06A-routes"].includes(id)','["E-06A-branches","E-06A-routes","E-06A-kitchen"].includes(id)')
s=s.replace('          const table = body.querySelector("table");','          if (id === "E-06A-kitchen") body.classList.add("kitchen-route-atlas");\n          const table = body.querySelector("table");')
s=s.replace('"E-06A-routes":','"E-06A-kitchen": "Чердачные линии кухни: через западную коробку — 3, 7 и 8; южную — 2, 5 и 6; коробку освещения — 9. Восточные линии 1 и 4 идут по стене.",\n              "E-06A-routes":')
p.write_text(s)
p=Path('plans/whole-unit-electrical/master-details.css');p.write_text(p.read_text()+'''
.master-detail-body.kitchen-route-atlas .kitchen-planes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem}
.master-detail-body.kitchen-route-atlas .kitchen-planes svg{min-width:0;width:100%;height:auto;max-height:17rem}
.master-detail-body.kitchen-route-atlas article{border-top:2px solid #698171;padding-top:.4rem}
@media(max-width:800px){.master-detail-body.kitchen-route-atlas .kitchen-planes{grid-template-columns:1fr}}
''')
