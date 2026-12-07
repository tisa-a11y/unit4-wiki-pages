from pathlib import Path
import re,json
from html import escape as e
j=json.loads(Path('content/data/whole-unit-electrical-master-data.json').read_text())
schedule={r['space']:r for r in j['subpanel_schedule_20_spaces']}
for es,lang in enumerate(('EN','ES')):
 p=next(Path('documents/electrical').glob('*Master*'+lang+'.html'));s=p.read_text();t=lambda en,sp:sp if es else en
 title={n:schedule[n]['name'][lang.lower()] for n in (9,10,12,16,17,18)}
 def rs(a,b):
  global s
  s=s.replace(a,b)
 for a,b in [('fifteen single-pole circuits and five spares','seventeen proposed single-pole circuits and three spares'),('quince circuitos monopolares y cinco espacios de reserva','diecisiete circuitos monopolares propuestos y tres reservas'),('15 Active + 5 Open Spares','17 proposed · 3 spares'),('15 Activos + 5 Reservas Libres','17 propuestos · 3 reservas'),('Smoke/CO &amp; auxiliary light','Smoke/CO alarms'),('Humo/CO y luz auxiliar','Alarmas de humo/CO'),('D2(#10)','D2(#17)'),('D3(#10)','D3(#17)'),('L2(#10)','L2(#18)'),('L5(#10)','L5(#18)'),('ASW(#16)','ASW(#9)'),('#16 ASW','#9 ASW'),('#10 D2/D3 · old feeds TBD','#17 · D1–D4 proposed'),('#10 L2/L5 · old feeds TBD','#18 · L1–L5 proposed'),('#10 D2/D3 · revisar anteriores','#17 · D1–D4 propuesto'),('#10 L2/L5 · revisar anteriores','#18 · L1–L5 propuesto'),('<text x="332" y="164" text-anchor="middle" font-size="6.8" fill="#15181a">#11 Only</text>\n      <text x="332" y="176" text-anchor="middle" font-size="6.8" fill="#15181a">#17–#20</text>','<text x="332" y="164" text-anchor="middle" font-size="6.8" fill="#15181a">#11, #19–#20</text>'),('<text x="332" y="164" text-anchor="middle" font-size="6.8" fill="#15181a">Solo #11</text>\n      <text x="332" y="176" text-anchor="middle" font-size="6.8" fill="#15181a">#17–#20</text>','<text x="332" y="164" text-anchor="middle" font-size="6.8" fill="#15181a">#11, #19–#20</text>'),('D2/D3 sep. leg -&gt; Spare #17','D1–D4 → #17'),('D2/D3 and B1–B5 · #10','Dining #17 · Bed/Hall #10'),('Ramales D2/D3 (#17) y B1–B5 (#11)','Comedor #17 · Rec/Pas #10')]:rs(a,b)
 # Replace each modeled device association on the floor plan without moving its symbol.
 head,tail=s.split('<!-- ==================== SHEET E-02',1)
 for id,num in [('D1',17),('D4',17),('L1',18),('L3',18),('L4',18),('DNS',9),('LVS',9),('BDS',9),('HL1',9),('HL2',9),('HSW1',9),('HSW2',9)]:
  head=head.replace(id+'(Ex)',f'{id}(#{num})')
 s=head+'<!-- ==================== SHEET E-02'+tail
 # For the two new proposed circuits use a mirrored shape from another cable in the same bank.
 for n in (17,18):
  src=15 if n%2 else 16
  pat=lambda k:fr'<g data-panel-space="{k}".*?</g>'
  g=re.search(pat(src),s,re.S)[0];target=re.search(pat(n),s,re.S)[0]
  g=re.sub(r'data-panel-space="\d+"',f'data-panel-space="{n}"',g)
  g=re.sub(r'data-physical-row="\d+"','data-physical-row="9"',g)
  g=re.sub(r'data-panel-circuit="[^"]+"',f'data-panel-circuit="C{n}"',g)
  g=re.sub(r' y="([0-9]+)"',lambda m:' y="'+str(int(m[1])+32)+'"',g)
  g=re.sub(r'(d="M[0-9.]+ )([0-9.]+)(H)',lambda m:m[1]+str(int(float(m[2]))+32)+m[3],g)
  g=g.replace('>'+str(src)+'</text>','>'+str(n)+'</text>')
  labels=re.findall(r'<text[^>]+>[^<>]*</text>',g);g=g.replace(labels[-2],re.sub('>[^<>]*</text>','>'+title[n]+'</text>',labels[-2]))
  g=g.replace(labels[-1],re.sub('>[^<>]*</text>',f'>C{n} · 20 A · '+t('row 9 '+('left' if n%2 else 'right'),'fila 9 '+('izq.' if n%2 else 'der.'))+'</text>',labels[-1]))
  s=s.replace(target,g)
 for n in (9,10,12,16):
  group=re.search(fr'<g data-panel-space="{n}".*?</g>',s,re.S)[0];label=re.findall(r'<text[^>]+>[^<>]*</text>',group)[-2];s=s.replace(group,group.replace(label,re.sub('>[^<>]*</text>','>'+title[n]+'</text>',label)))
 def cells(row,fields):
  out=[]; i=0
  for m in re.finditer(r'<td[^>]*>.*?</td>',row,re.S):
   out.append(row[i:m.start()]);i=m.end()
   val=fields.get(len(out)//2);out.append(re.sub(r'(<td[^>]*>).*?(</td>)',lambda z:z[1]+val+z[2],m[0],flags=re.S) if val is not None else m[0])
  out.append(row[i:]);return ''.join(out)
 for n in (9,10,12,16):
  row=re.search(fr'<tr data-panel-row="{n}">.*?</tr>',s,re.S)[0]; desc=title[n]+' · '+(', '.join(schedule[n]['devices']) if n!=9 else t('Kitchen, hall, three rooms and attic → E-06A','Cocina, pasillo, tres cuartos y ático → E-06A'))
  s=s.replace(row,cells(row,{1:desc}))
 row=re.search(r'<tr data-panel-row="16">.*?</tr>',s,re.S)[0]
 more=''
 for n in (17,18):
  more+=cells(row,{0:f'{n} · C{n}',1:title[n]+' · '+', '.join(schedule[n]['devices']),2:t('20 A proposed · confirm protection','20 A propuesto · verificar protección'),3:'12/2'}).replace('data-panel-row="16"',f'data-panel-row="{n}"')
 rs(row,row+more)
 def schedrow(n):
  return re.search(r"<tr><td class='mono'><strong>#"+str(n)+r"</strong></td>.*?</tr>",s,re.S)[0]
 for n,desc in [(9,t('Independent kitchen, hall, room and attic switch branches → E-06A.','Controles independientes: cocina, pasillo, cuartos y ático → E-06A.')),(10,t('Bedroom B1–B5 and hallway H1.','Recámara B1–B5 y pasillo H1.')),(16,t('AREC service receptacle only; attic lights now proposed on #9.','Solo contacto AREC. Luces del ático propuestas en #9.'))]:
  r=schedrow(n);rs(r,cells(r,{6:desc}))
 r=schedrow('17-20');rs(r,cells(r,{0:'<strong>#17/#18</strong>',1:'D / L',2:'20 A',3:t('Verify protection','Verificar protección'),4:'—',5:t('Proposed','Propuesto'),6:t('Dining D1–D4 / Living L1–L5. #19 and #20 remain spare.','Comedor D1–D4 / sala L1–L5. #19 y #20 quedan libres.')}))
 # Update existing short schedule/BOM and plan notes without inventing material counts.
 for a,b in [('#10 New Common-Room Drops (BRN120AFCS)','#10 Bedroom/Hall · #17 Dining · #18 Living'),('#10 Contactos Comunes Nuevos (BRN120AFCS)','#10 Rec/Pas · #17 Comedor · #18 Sala'),('D2,D3,L2,L5,H1 + B1–B5 (#10 wire pull held)','Three outlet groups · wire pull held'),('D2,D3,L2,L5,H1 + B1–B5 (#10 tendido pendiente)','Tres grupos · tendido pendiente'),('Space #12','Circuit #12'),('Espacio #12','Circuito #12'),('7 Attic 4-11/16" J-Boxes, 5 Open Spares (#11, #17–#20) &amp; #12 Interconnected 120V Smoke/CO','Modeled attic boxes, proposed room branches and interconnected #12 Smoke/CO'),('7 Cajas 4-11/16" en Ático, 5 Reservas (#11, #17–#20) y #12 Humo/CO 120V Interconectado','Cajas modeladas, ramales propuestos y alarmas interconectadas #12')]:rs(a,b)
 s=re.sub(r'<li><strong>(?:#16 Attic Service|#16 Servicio Ático).*?</li>', '<li><strong>'+t('Attic outlets and lights.','Contactos y luces del ático.')+'</strong> '+t('#16 feeds the AREC service GFCI independently of F1. #9 feeds hatch switch ASW and both enclosed attic LEDs. Retain common landing lighting separately.','#16 alimenta el contacto AREC de servicio independientemente de F1. #9 alimenta el apagador ASW y las dos luces del ático. Conservar aparte la luz del descanso común.')+'</li>',s,flags=re.S)
 s=re.sub(r'<li><strong>(?:#10 new drops\.|Contactos nuevos #10\.).*?</li>','<li><strong>'+t('Outlet branch plan.','Ramales de contactos.')+'</strong> '+t('Bedroom/Hall #10, Dining #17 and Living #18. Coordinate openings with E-04A and all branch feeds with E-06A.','Recámara/pasillo #10, comedor #17 y sala #18. Coordinar las aberturas con E-04A y las alimentaciones con E-06A.')+'</li>',s,flags=re.S)
 s=re.sub(r'(?:keep all 5 open spares \(#11, #17–#20\) available|dejan 5 reservas \(#11, #17–#20\) listas)',t('are the seven modeled boxes; additional accessible distribution depends on box fill','son las siete cajas modeladas; verificar capacidad y acceso para las nuevas derivaciones'),s)
 # Keep sources visible for site observations; reference field-status for schedule changes.
 rs('Subpanel · evaluate spare 20 (row 10, right) → shared attic pathway → proposed accessible room-light junction → three parallel branches','Subpanel · proposed lighting circuit 9 (row 5, left) → accessible lighting junction on the spine → three parallel switch branches')
 rs('Subpanel · evaluar reserva 20 (fila 10, derecha) → paso común del ático → caja accesible propuesta para luces → tres ramales en paralelo','Subpanel · circuito de alumbrado propuesto 9 (fila 5, izq.) → caja de luces accesible sobre el paso común → tres ramales independientes')
 rs('Old panel: retain only the laundry-closet LIGHT. Its breaker and route still need tracing. Hall lights HL1/HL2 and both hall switches have a separate re-feed question.','On this same lighting circuit the kitchen junction serves SW-ENTRY, hall switches HSW1/HSW2 control HL1/HL2, and attic switch ASW controls both utility LEDs. Keep the old laundry-closet LIGHT energized through any changeover. Trace it and resolve final transfer or exception.')
 rs('Tablero anterior: conservar solo la LUZ del clóset de lavandería. Falta rastrear su pastilla y recorrido. Las luces HL1/HL2 y sus dos apagadores del pasillo aún requieren definir su alimentación.','El mismo circuito alimenta la caja de cocina y SW-ENTRY, HSW1/HSW2 para HL1/HL2 en el pasillo y ASW para ambos LED del ático. Conservar la LUZ del clóset de lavandería durante la transición. Rastrearla y resolver transferencia o excepción final.')
 rs('Study: spare 17','Proposed 17');rs('Study: spare 18','Proposed 18');rs('En estudio: 17','Propuesto 17');rs('En estudio: 18','Propuesto 18')
 s=s.replace('accessible branch points','accessible branch points')
 for branch,eng,sp in [('living','Living junction','Caja de sala'),('dining','Dining junction','Caja de comedor')]:
  rg=re.search(fr'<div class="route" data-branch="{branch}">.*?</div><div class="ends">.*?</div></div>',s,re.S)[0];rs(rg,rg.replace('JB-COMMON',t(eng,sp)))
 rs('Three separate feeds into JB-COMMON require new box-fill and entry checks; use separate accessible enclosures if needed.','Keep each feed distinct at its junction. Reuse suitable accessible enclosures after a box-fill and entry check; extra purchase quantities are unknown.')
 rs('Revisar capacidad y entradas de JB-COMMON para tres circuitos; usar cajas accesibles separadas si hace falta.','Conservar cada circuito separado en su derivación. Reutilizar cajas accesibles tras verificar capacidad y entradas; aún no hay cantidades de compra.')
 rs('Attic service + lighting','Attic service receptacle');rs('Servicio y luz del ático','Contacto de servicio del ático')
 rs('Always powered → AREC service GFCI. Separate switched leg → Door-4 hatch switch ASW → ALED-1 and ALED-2. These two attic lights occur only here.','Always powered → AREC service GFCI. The two utility lights have their own switched leg on the non-bathroom lighting circuit above.')
 rs('Alimentación permanente → AREC GFCI de servicio. Ramal conmutado → apagador ASW en escotilla puerta 4 → ALED-1 y ALED-2. Ambas luces del ático van solo aquí.','Alimentación permanente → AREC GFCI de servicio. Las dos luces del ático llevan un ramal con apagador en el circuito de alumbrado indicado arriba.')
 first='<div class="route-list">'
 branch='<div class="route" data-branch="lighting"><div><b>'+title[9]+'</b><small>'+t('Circuit 9 · row 5 left','Circuito 9 · fila 5 izq.')+'</small></div><div class="via"><b>'+t('Accessible lighting junction','Caja de luces accesible')+'</b><small>'+t('Proposed on spine','Propuesta en el paso común')+'</small></div><div class="ends"><span>'+t('→ shared lighting junction → SW-ENTRY (one feed) → three switched cables → JB-KIT-LIGHT → main light, pendants, under-cabinet. → Three room switches/lights on previous sheet.','→ caja de luces compartida → SW-ENTRY (una alimentación) → tres cables conmutados → JB-KIT-LIGHT → luz principal, colgantes, bajo gabinete. → Tres apagadores/luces en hoja anterior.')+'</span><span>'+t('→ Hall HSW1/HSW2 → HL1/HL2. → Hatch ASW → attic ALED-1/2. Confirm junction count, access, box fill, switch configuration and combined fixture/driver load.','→ Pasillo HSW1/HSW2 → HL1/HL2. → Escotilla ASW → ALED-1/2. Verificar cajas, acceso, capacidad, controles y carga total de luminarias/fuentes.')+'</span></div></div>'
 rs(first,first+branch)
 p.write_text(s)
