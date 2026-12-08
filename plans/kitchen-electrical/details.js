(function(root){
  'use strict';
  const D=typeof module!=='undefined'&&module.exports?require('./artwork.js'):root.KitchenDraw;
  const B=typeof module!=='undefined'&&module.exports?require('./builder.js'):root.KitchenBuilder;
  const {tx,num,esc,txt,mtxt,vtxt,tw,rect,line,svg,cn}=D;
  const SHORT={E1:['East 1','Este 1'],E2:['East 2','Este 2'],'REF-1':['Fridge','Refri'],S1:['South 1','Sur 1'],S2:['South 2','Sur 2'],'DW-GD':['Sink outlets','Contactos fregadero'],'GD-AIR-OR-SW':['Air button hole','Hueco del botón de aire'],W1:['West 1','Oeste 1'],W2:['West 2','Oeste 2'],'RG-1':['Range','Estufa'],'HD-1':['Hood','Campana'],'SW-ENTRY':['Entry dimmers','Atenuadores']};
  const shortName=(l,id)=>tx(l,...(SHORT[id]||[id,id]));
  const BOXES={'JB-KIT-SOUTH':['South attic box','Caja sur del ático'],'JB-KIT-WEST':['West attic box','Caja oeste del ático'],'JB-KIT-LIGHT':['Lighting attic box','Caja de alumbrado del ático']};
  const boxLabel=(l,id)=>tx(l,...(BOXES[id]||[id,id]));
  /* Route mini-plan, north up. Labels are placed by trying the four corners around their point and keeping the
     first position that no route, wall line or earlier label touches. */
  function trace(d,n,l){
    const a=tx.bind(null,l),w=B.circuits[n].wall,walls=d.room_geometry_in.walls,ww=walls.south.length_in,hh=walls.east.length_in,north=walls.north.length_in,step=walls.west.range_run_length_in;
    const K=2.25,X=x=>26+x*K,Y=y=>26+y*K;
    const corners=[[ww-north,0],[ww,0],[ww,hh],[0,hh],[0,step],[ww-north,step]];
    const start=[ww,hh-d.subpanel_dining.kitchen_backside_station_from_se_model_in];
    const segs=[],boxes=[];
    corners.forEach((c,i)=>{const e=corners[(i+1)%corners.length];segs.push([X(c[0]),Y(c[1]),X(e[0]),Y(e[1])]);});
    let b='<polygon class="shell" points="'+corners.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>',marks='';
    const boxname=B.circuits[n].stops.find(s=>s.startsWith('JB-')),box=d.accessible_attic_jboxes.find(j=>j.id===boxname);
    const destinations=d.kitchen_devices.filter(v=>[].concat(v.space).includes(n)&&v.wall===w&&v.id!=='GD-AIR-OR-SW').map(v=>{
      const p=w==='east'?[ww,hh-v.station_in]:w==='south'?[ww-v.station_in,hh]:w==='west'?[ww-north,step-v.station_in]:[ww-v.station_in,0];
      return {pt:p,label:shortName(l,v.id)};
    });
    function stroke(list,style,dash,halo){
      list.forEach((c,i)=>{if(i)segs.push([X(list[i-1][0]),Y(list[i-1][1]),X(c[0]),Y(c[1])]);});
      const pts=list.map(([x,y])=>X(x)+','+Y(y)).join(' ');
      /* A white edge under a later line shows that it crosses an earlier one without joining it. */
      return (halo?'<polyline points="'+pts+'" fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round"/>':'')+'<polyline class="u4-orth-route" points="'+list.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'" fill="none" stroke="'+style+'" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'+(dash?' stroke-dasharray="7 5"':'')+'/>';
    }
    function pair(from,to){return [from,[to[0],from[1]],to];}
    const hit=(r,q)=>{const [x1,y1,x2,y2]=q,lo=Math.min,hi=Math.max;return hi(x1,x2)>=r[0]&&lo(x1,x2)<=r[2]&&hi(y1,y2)>=r[1]&&lo(y1,y2)<=r[3];};
    function label(px,py,text,cl='small',order=[[1,-1],[-1,-1],[1,1],[-1,1]]){
      const width=tw(text),x=X(px),y=Y(py);
      const place=([sx,sy])=>{const tx0=sx>0?x+9:x-9-width,ty=sy<0?y-8:y+18;return {r:[tx0-2,ty-11,tx0+width+2,ty+3],at:sx>0?x+9:x-9,ty,anchor:sx>0?'start':'end'};};
      const clear=({r})=>r[0]>2&&r[2]<378&&r[1]>2&&!segs.some(q=>hit(r,q))&&!boxes.some(q=>r[0]<q[2]&&r[2]>q[0]&&r[1]<q[3]&&r[3]>q[1]);
      const chosen=order.map(place).find(clear)||place(order[0]);
      boxes.push(chosen.r);marks+=txt(chosen.at,chosen.ty,text,cl,chosen.anchor);
    }
    const wp=box?[box.x_in,box.y_in-108]:null;
    const alsoWest=(B.circuits[n].alsoWalls||[]).includes('west');
    const boxWest=alsoWest?d.accessible_attic_jboxes.find(j=>j.id==='JB-KIT-WEST'):null;
    const wpWest=boxWest?[boxWest.x_in,boxWest.y_in-108]:null;
    const westDests=alsoWest?d.kitchen_devices.filter(v=>[].concat(v.space).includes(n)&&v.wall==='west').map(v=>({pt:[ww-north,step-v.station_in],label:shortName(l,v.id)})):[];
    const first=destinations[0].pt;
    /* #9: only the kitchen part is drawn. The run that reaches SW-ENTRY is in the whole-unit electrical set; its entry position is not located here. */
    const upstream=!!B.circuits[n].upstream;
    if(wp && !upstream)b+=stroke(pair(start,wp),'#15766a')+stroke(pair(wp,first),'#15766a',false,true);
    else if(upstream)b+=stroke(pair(first,wp),'#15766a');
    else b+=stroke(pair(start,first),'#15766a');
    if(destinations.length>1)b+=stroke(pair(first,destinations[1].pt),'#15766a');
    if(alsoWest && wp && wpWest && westDests.length){
      b+=stroke([...pair(wp,wpWest),...pair(wpWest,westDests[0].pt).slice(1)],'#15766a');
      if(westDests.length>1)b+=stroke(pair(westDests[0].pt,westDests[1].pt),'#15766a');
    }
    if(n===9){
      const main=d.kitchen_devices.find(v=>v.id==='L1-MAIN'),p=[ww-main.east_west_x_in,hh-main.south_north_y_in];
      const pendant=d.kitchen_devices.find(v=>v.id==='T1-T2-T3'),ps=pendant.stations_from_se_in.map(s=>[ww-s,hh-pendant.offset_from_south_wall_in]);
      b+=stroke(pair(wp,p),'#76643c',true)+stroke([wp,[ps[0][0],wp[1]],ps[0],ps[ps.length-1]],'#76643c',true);
      b+='<circle cx="'+X(p[0])+'" cy="'+Y(p[1])+'" r="5" class="symbol"/>';
      ps.forEach(q=>{b+='<circle cx="'+X(q[0])+'" cy="'+Y(q[1])+'" r="5" class="symbol"/>';});
      label(p[0],p[1],a('Main light','Luz principal','Основной свет'));
      marks+=mtxt(X(ps[0][0])+9,Y(ps[0][1])-4,[a('Pendant','Colgante','Подвес'),a('on the sink center','en el eje del fregadero','над мойкой')],'small','start',13);
    }
    if(wp){b+=rect(X(wp[0])-5,Y(wp[1])-5,10,10,'symbol');label(wp[0],wp[1],boxLabel(l,boxname));}
    if(wpWest){b+=rect(X(wpWest[0])-5,Y(wpWest[1])-5,10,10,'symbol');label(wpWest[0],wpWest[1],boxLabel(l,'JB-KIT-WEST'),'small',[[1,-1],[1,1],[-1,-1],[-1,1]]);}
    if(upstream){b+=line(X(wp[0]),Y(wp[1])-6,X(wp[0]),4,'dash');marks+=txt(X(wp[0])-7,14,a('Lighting circuit from the attic','Circuito de alumbrado desde el ático','Цепь освещения с чердака'),'tag','end');}
    else{b+=rect(X(start[0])-5,Y(start[1])-5,10,10,'symbol');marks+=vtxt(X(ww)+16,Y(start[1]),a('Dining Subpanel','Subtablero','Щит')+' · #'+cn(n));}
    destinations.forEach(({pt,label:name})=>{
      b+=rect(X(pt[0])-4,Y(pt[1])-4,8,8,'symbol');
      if(w==='south'){marks+=txt(X(pt[0]),Y(pt[1])+17,name,'tag');boxes.push([X(pt[0])-tw(name)/2,Y(pt[1])+5,X(pt[0])+tw(name)/2,Y(pt[1])+20]);}
      else if(w==='north'){marks+=line(X(pt[0])+5,Y(pt[1]),X(ww)+7,Y(pt[1]),'leader')+vtxt(X(ww)+13,Y(pt[1])+52,name,'tag');}
      else if(w==='west')label(pt[0],pt[1],name,'tag',[[-1,-1],[-1,1]]);
      else label(pt[0],pt[1],name,'tag',[[-1,1],[-1,-1]]);
    });
    westDests.forEach(({pt,label:name})=>{
      b+=rect(X(pt[0])-4,Y(pt[1])-4,8,8,'symbol');
      label(pt[0],pt[1],name,'tag',[[-1,-1],[-1,1]]);
    });
    b+=txt(14,16,a('North up','Norte arriba','Север вверху'),'datum','start')+txt(X(ww)+2,Y(hh)+18,'SE','datum','end');
    return svg(380,Y(hh)+26+(n===9?14:0),a('Route diagram, schematic path','Diagrama de ruta, recorrido esquemático','Схема трассы'),b+marks);
  }
  function jboxMap(d,l){
    const a=tx.bind(null,l),walls=d.room_geometry_in.walls,W=walls.south.length_in,H=walls.east.length_in,N=walls.north.length_in,step=walls.west.range_run_length_in;
    const K=2.3,X=x=>34+x*K,Y=y=>34+y*K;
    const pts=[[W-N,0],[W,0],[W,H],[0,H],[0,step],[W-N,step]];
    let b='<polygon class="shell" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>';
    for(const v of d.accessible_attic_jboxes.filter(q=>q.id.startsWith('JB-KIT-'))){
      const x=X(v.x_in),y=Y(v.y_in-108),right=v.id==='JB-KIT-SOUTH';
      b+=rect(x-6,y-6,12,12,'symbol')+txt(right?x+12:x-12,y+4,boxLabel(l,v.id),'small',right?'start':'end');
    }
    b+=txt(X(W-N/2),Y(0)-9,a('North · entry','Norte · entrada','Север · вход'),'small')+txt(X(W/2),Y(H)+18,a('South · sink','Sur · fregadero','Юг · мойка'),'small');
    b+=vtxt(X(W)+16,Y(H/2),a('East · refrigerator','Este · refrigerador','Восток · холодильник'))+vtxt(X(W-N)-9,Y(step/2),a('West · range','Oeste · estufa','Запад · плита'));
    b+=txt(18,Y(0)+2,'N','label')+line(18,Y(0)+10,18,Y(0)+40,'arrow')+'<path d="M13 '+(Y(0)+18)+' L18 '+(Y(0)+9)+' L23 '+(Y(0)+18)+'" class="arrow"/>'+txt(X(W)+4,Y(H)+18,a('SE corner','Esquina SE','Угол SE'),'datum','end');
    return svg(416,Y(H)+28,a('Planned accessible junction boxes above the kitchen','Cajas de paso accesibles sobre la cocina','Проектные доступные коробки над кухней'),b);
  }
  const paragraphs=(text,attr='')=>String(text).split('\n').map(p=>'<p'+attr+'>'+p+'</p>').join('');
  const fishUnit={
    id:'fish',sheet:'wall-access',
    title:['Fish cable into a closed wall','Pasa el cable por un muro cerrado','Протяжка кабеля в закрытой стене'],
    act:['Use this page only where a wall is already closed, with lath and plaster or new drywall. On open stud walls, run the cable straight through the studs.',
         'Usa esta página solo donde el muro ya está cerrado, con listón y yeso o tablaroca nueva. En muros con montantes abiertos, pasa el cable directo por los montantes.',
         'Только для закрытых стен.'],
    method:['Mark the outlet center from the real trim and the floor. Find the same stud bay from above, using a wall corner you can see from both the room and the attic.\nThe electrician turns off and tests any old wiring in the wall. Look into the bay from the outlet opening and from above for old wires, pipes and blocking.\nWhen the bay is clear, drill only the top plate above it and push a fish rod down to the outlet opening. If the rod stops, do not force it. Open a small hole at the blockage, mark its edges, and patch it after.',
            'Marca el eje del contacto desde la moldura real y el piso. Ubica el mismo hueco desde arriba, usando una esquina de muro que se vea desde el cuarto y desde el ático.\nEl electricista apaga y prueba cualquier cable viejo del muro. Revisa el hueco desde la abertura del contacto y desde arriba: cables viejos, tubos y bloqueos.\nCon el hueco libre, perfora solo la solera encima y baja una guía hasta la abertura. Si la guía se detiene, no la fuerces. Abre un hueco pequeño en el bloqueo, marca sus bordes y resánalo después.',
            ''],
    tools:['Tape, flashlight and a mirror or a small camera on a cable. Fish rods and pull line. Drill with a short bit for the top plate. Oscillating tool with an outlet-cutting blade.',
           'Cinta, lámpara y un espejo o una cámara pequeña con cable. Guías y cordón. Taladro con broca corta para la solera. Herramienta oscilante con hoja para cortar contactos.',''],
    tip:['Use the outlet opening itself to look into the bay and to catch the fish rod. Cover the finished floor below.',
         'Usa la misma abertura del contacto para revisar el hueco y recibir la guía. Cubre el piso terminado debajo.',''],
    check:['Write down the circuit and the stud bay on the wall sheet. Mark any extra opening that needs patching.',
           'Anota el circuito y el hueco en la hoja del muro. Marca cualquier abertura adicional que necesite resane.','']
  };
  function fishDiagram(l) {
    const a=tx.bind(null,l),t=(x,y,v)=>txt(x,y,v,'small','start');
    let b=rect(14,29,143,12,'cab')+rect(14,41,14,130,'cab')+rect(143,41,14,130,'cab');
    b+=rect(70,29,13,12,'symbol')+line(77,9,77,29,'route')+line(77,42,77,133,'dash')+rect(65,133,24,23,'symbol');
    b+=line(83,33,174,33,'dash')+t(179,36,a('Drill only the top plate','Perfora solo la solera','Сверлить только обвязку'));
    b+=line(88,144,174,144,'dash')+t(179,148,a('Mark the outlet center first','Marca primero el eje del contacto','Сначала центр розетки'));
    b+=line(91,86,173,86,'dash')+t(179,89,a('Look into the bay; fish a pull line','Revisa el hueco; pasa la guía','Осмотрите полость; протяжка'));
    b+='<rect x="67" y="98" width="69" height="20" fill="none" stroke="#9e513e" stroke-dasharray="3 2"/>'+rect(84,102,48,10,'cab')+t(177,115,a('Possible blocking: find it first','Posible bloqueo: ubícalo primero','Возможная перемычка'));
    b+=t(14,196,a('Wall cutaway','Corte del muro','Разрез стены'));
    return svg(430,211,a('Fishing cable down a closed wall from the attic','Paso del cable desde el ático por un muro cerrado','Протяжка с чердака'),b);
  }
  /* Lever connectors per box, written out in words. */
  const connections=[
    [['East 1 and East 2','Este 1 y Este 2'],['Plastic 1-gang, deep: East 1 at least 20 cubic inches, East 2 at least 18.','Plástica sencilla, profunda: Este 1 de al menos 20 pulgadas cúbicas, Este 2 de al menos 18.'],['East 1: one 3-port for the grounds. East 2: none; the wires go on the outlet.','Este 1: uno de 3 puertos para las tierras. Este 2: ninguno; los cables van al contacto.'],['Feed on LINE at East 1; East 2 is fed from LOAD.','Alimentación en LINE en Este 1; Este 2 sale de LOAD.']],
    [['South 1 and South 2','Sur 1 y Sur 2'],['Plastic 1-gang, deep: South 1 at least 20 cubic inches, South 2 at least 18.','Plástica sencilla, profunda: Sur 1 de al menos 20 pulgadas cúbicas, Sur 2 de al menos 18.'],['South 1: one 3-port for the grounds. South 2: none.','Sur 1: uno de 3 puertos para las tierras. Sur 2: ninguno.'],['South 1 is the reset point for South 2.','Sur 1 es el punto de rearme de Sur 2.']],
    [['West 1 and West 2','Oeste 1 y Oeste 2'],['Metal 4″ square, 2\u00a01/8″ deep, with a 1-gang ring set for the tile.','Metálica cuadrada de 4″, de 2\u00a01/8″ de fondo, con aro sencillo ajustado al azulejo.'],['West 1: one 5-port for the grounds. West 2: one 3-port for the grounds.','Oeste 1: uno de 5 puertos para las tierras. Oeste 2: uno de 3 puertos para las tierras.'],['Bond each metal box.','Une a tierra cada caja metálica.']],
    [['Fridge','Refrigerador'],['Recessed 1-gang, at least 18 cubic inches.','Empotrada sencilla, de al menos 18 pulgadas cúbicas.'],['None.','Ninguno.'],['Check there is space for the plug behind the fridge.','Verifica el espacio para la clavija detrás del refrigerador.']],
    [['Sink outlets','Contactos del fregadero'],['Plastic 2-gang, at least 32 cubic inches.','Plástica doble, de al menos 32 pulgadas cúbicas.'],['One 5-port for the grounds only.','Uno de 5 puertos, solo para las tierras.'],['Left: dishwasher, circuit 4. Right: disposal, circuit 5. Each has its own hot and its own neutral.','Izquierda: lavavajillas, circuito 4. Derecha: triturador, circuito 5. Cada uno con su fase y su neutro propios.']],
    [['Range','Estufa'],['Recessed 1-gang, plastic or metal, at least 18 cubic inches.','Empotrada sencilla, plástica o metálica, de al menos 18 pulgadas cúbicas.'],['Plastic box: none. Metal box: one 3-port for the grounds.','Caja plástica: ninguno. Caja metálica: uno de 3 puertos para las tierras.'],['Behind the range, low in the range maker’s outlet zone.','Detrás de la estufa, abajo en la zona de conexión del fabricante.']],
    [['Hood','Campana'],['Already installed.','Ya instalada.'],['Two 2-port (hot, neutral) and one 3-port (grounds).','Dos de 2 puertos (fase, neutro) y uno de 3 puertos (tierras).'],['Hardwired into the hood’s own wiring box. Fit a lock-off on the breaker.','Conexión fija en la caja de la campana. Pon un bloqueo en el interruptor.']],
    [['Entry dimmers','Atenuadores de la entrada'],['Deep 2-gang, at least 36 cubic inches for the three-way wiring.','Doble profunda, de al menos 36 pulgadas cúbicas para el cableado de tres vías.'],['Two 2-port, one 3-port and two 5-port, for dimmers with neutral wires. Without neutral wires on the dimmers, join the neutrals with one 3-port.','Dos de 2 puertos, uno de 3 y dos de 5, para atenuadores con neutro. Si los atenuadores no tienen neutro, une los neutros con uno de 3 puertos.'],['Recount the connectors for the three-way travelers once open item 2 is settled.','Vuelve a contar los conectores para los viajeros de tres vías cuando se resuelva el punto abierto 2.']],
    [['Each ceiling light','Cada luz de plafón'],['Ceiling box rated for the fixture.','Caja de plafón apta para la luminaria.'],['Two 2-port and one 3-port.','Dos de 2 puertos y uno de 3.'],['Check the fixture support and that the light works with the dimmer.','Revisa el soporte de la luminaria y que funcione con el atenuador.']]
  ];
  /* The Decisions page: every decided item and every open item, once. */
  function openSheet(d,l,teaching=false){
    const a=tx.bind(null,l);
    return B.layout(d,l,'open-items',a('Decisions','Decisiones','Решения'),a('Decided items are drawn as decided. Each open item says whether the sheets draw it.','Lo decidido se dibuja como se decidió. Cada punto abierto dice si las hojas lo dibujan.','Решения'),'<h2>'+a('Decided','Decidido','Решено')+'</h2><ul class="decided">'+Object.entries(B.acceptedItems).map(([k,it])=>'<li data-accepted-item="'+k+'"><strong>'+tx(l,...it.title)+':</strong> '+it.text[l==='es'?1:0].join(' ')+'</li>').join('')+'</ul>'+'<h2>'+a('Open','Abierto','Открыто')+'</h2>'+Object.keys(B.openItems).map(k=>B.openItem(l,k)).join(''),teaching);
  }
  function pages(d,l){
    const a=tx.bind(null,l),panel=d.subpanel_dining,make=B.layout;
    let b='<div class="two"><div><h2>'+a('At the Dining Subpanel','En el Subtablero del comedor','В щите столовой')+'</h2><p>'+a('20-space panel. ','Tablero de 20 espacios. ')+panel.active_new_subpanel_circuits+' '+a('circuits in use and','circuitos en uso y')+' '+panel.open_spares+' '+a('spare spaces.','espacios libres.')+'</p><p>'+a('80 A feeder: two #4 copper hots, a #4 copper neutral and a #8 ground, in 1″ metal conduit. The side openings and the wall around the panel wait for the PG&E service and main breaker check. Do not cut through the back of the panel.','Alimentador de 80 A: dos fases de cobre #4, neutro de cobre #4 y tierra #8, en tubo metálico de 1″. Las aberturas laterales y el muro alrededor del tablero esperan la revisión del servicio de PG&E y del interruptor principal. No cortes por detrás del tablero.')+'</p><p>'+a('Where the cables go up through the top plate above the panel, drill several holes and run no more than two cables through each one.','Donde los cables suben por la solera sobre el tablero, perfora varios orificios y pasa no más de dos cables por cada uno.')+'</p><p>'+a('Two spare 1″ EMT conduits run from the top of the panel straight up into the attic, empty, each with a pull string, for future runs to the spare spaces.','Dos tubos EMT de 1″ de reserva salen de la parte alta del tablero directo al ático, vacíos y con guía, para futuros tendidos a los espacios libres.')+'</p></div><div><h2>'+a('In the attic','En el ático','На чердаке')+'</h2><p>'+a('The kitchen uses three attic boxes: south, west and lighting. Each is a 4\u00a011/16″ square metal box, 2\u00a01/8″ deep, with a labeled blank cover that stays reachable.','La cocina usa tres cajas en el ático: sur, oeste y alumbrado. Cada una es metálica, cuadrada de 4\u00a011/16″ y 2\u00a01/8″ de fondo, con tapa ciega rotulada y accesible.')+'</p></div></div><h2>'+a('Kitchen circuits','Circuitos de la cocina','Цепи кухни')+'</h2><table><thead><tr><th>#</th><th>'+a('Serves','Sirve a','Нагрузка')+'</th><th>'+a('Cable','Cable','Кабель')+'</th><th>'+a('Protection','Protección','Защита')+'</th><th>'+a('Stage','Etapa','Этап')+'</th></tr></thead><tbody>';
    for(const [n,c] of Object.entries(B.circuits).sort((x,y)=>cn(+x[0])-cn(+y[0]))){const r=d.planned_wire_routes.find(x=>x.sp==n);const protection=n<=3?a('Arc-fault breaker; GFCI at the first counter outlet','Interruptor de falla de arco; GFCI en el primer contacto de cubierta'):n==4?a('Dual-function breaker','Interruptor de doble función'):n==5||n==6?a('Arc-fault breaker; its own GFCI outlet under the sink','Interruptor de falla de arco; su propio GFCI bajo el fregadero'):n==7?a('Dual-function breaker (open item 1)','Interruptor de doble función (punto abierto 1)'):n==8?a('Arc-fault breaker with a handle lock','Interruptor de falla de arco con bloqueo'):a('Arc-fault breaker','Interruptor de falla de arco');b+='<tr><td>'+cn(+n)+'</td><th>'+tx(l,...c.name)+'</th><td>'+B.wirePill(d,Number(n),l)+' · '+r.breaker_amps+' A</td><td>'+protection+'</td><td>1</td></tr>';}
    b+='</tbody></table><h2>'+a('Stage 2: run now, connect later','Etapa 2: tender ahora, conectar después')+'</h2><p>'+a('Other circuits in the panel: 9, attic furnace, and 10, attic service outlet, both by the HVAC contractor; 11, living room and bedroom outlets; 12, dining room outlets and the hallway outlet; 13, bathroom; 14, laundry closet outlet, 18″ above the floor at the back. Spaces 15 to 20 are spare. The laundry-closet light stays on its existing circuit.','Otros circuitos del tablero: 9, calefactor del ático, y 10, contacto de servicio del ático, ambos por el contratista de HVAC; 11, contactos de sala y recámara; 12, contactos del comedor y el contacto del pasillo; 13, baño; 14, contacto del clóset de lavado, a 18″ del piso al fondo. Los espacios 15 a 20 quedan libres. La luz del clóset de lavado sigue en su circuito existente.')+'</p><ul><li>'+a('Circuits 11 to 14: run each Romex from the panel straight up to one attic junction box. Cap each cable there, label it with its circuit number, and leave it off the breakers.','Circuitos 11 a 14: tiende cada Romex del tablero directo a una caja de paso en el ático. Tapa ahí cada cable, rotúlalo con su número de circuito y déjalo sin conectar a los interruptores.')+'</li><li>'+a('Future 240 V range: run a 6/3 Romex from the panel straight up to its own attic junction box. Cap both ends, connect it to no breaker, and label it "future 240 V range". The electrician confirms the size when the range is chosen.','Futura estufa 240 V: tiende un Romex 6/3 del tablero directo a su propia caja de paso en el ático. Tapa ambas puntas, no lo conectes a ningún interruptor y rotúlalo "futura estufa 240 V". El electricista confirma el calibre cuando se elija la estufa.')+'</li></ul>';
    let result=make(d,l,'panel',a('Panel and attic','Tablero y ático','Щит и чердак'),a('Match the label on each kitchen cable to its circuit.','Relaciona la etiqueta de cada cable de la cocina con su circuito.','Сверьте маркировку кабелей.'),b);
    result+=make(d,l,'attic-boxes',a('The three kitchen attic boxes','Las tres cajas de la cocina en el ático','Три коробки кухни на чердаке'),a('Box positions on this plan are approximate. Set each one between joists where its lid stays reachable after the ceiling is closed.','Las posiciones de las cajas en este plano son aproximadas. Coloca cada una entre vigas donde la tapa quede accesible después de cerrar el plafón.','Положение коробок ориентировочное.'),'<div class="two wide-fig">'+B.fig(jboxMap(d,l),a('North up','Norte arriba','Север вверху'))+'<div><h2>'+a('West attic box','Caja oeste del ático')+'</h2><p>'+a('Over the west side of the kitchen. Circuit 3 (west branch), 6 and 7 meet here, each kept separate. Drop each cable clear of the hood duct and the wood backing.','Sobre el lado oeste de la cocina. Aquí llegan el circuito 3 (ramal oeste), el 6 y el 7, cada uno por separado. Baja cada cable lejos del ducto de la campana y de los refuerzos.')+'</p><h2>'+a('South attic box','Caja sur del ático')+'</h2><p>'+a('Over the sink side. Circuit 3 splits here into the south branch and the west branch. Circuits 4 and 5 also pass through, each dropping into its own checked stud bay, clear of the corner, the window framing and the plumbing.','Sobre el lado del fregadero. Aquí el circuito 3 se divide en el ramal sur y el ramal oeste. Los circuitos 4 y 5 también pasan por aquí, cada uno bajando por su propio hueco revisado, lejos de la esquina, del marco de la ventana y de la plomería.')+'</p><h2>'+a('Lighting attic box','Caja de alumbrado del ático')+'</h2><p>'+a('Over the northeast entry. Circuit 8, the lighting circuit, comes in here, drops to the entry dimmers, and the two switched cables come back here to go to the main light and the pendant. The run on to the other rooms leaves from here and is connected in Stage 2.','Sobre la entrada noreste. Aquí llega el circuito 8, de alumbrado, baja a los atenuadores de la entrada, y los dos cables conmutados regresan aquí para ir a la luz principal y al colgante. El tramo a los demás cuartos sale de aquí y se conecta en la etapa 2.')+'</p></div></div><div class="note">'+a('Keep each circuit\u2019s hot and neutral joined only with its own circuit. Bond every metal box. Fasten cables and guards to the framing only, never into the roof deck.','Une la fase y el neutro de cada circuito solo con su propio circuito. Une a tierra cada caja metálica. Fija cables y protecciones solo a la estructura, nunca a la cubierta del techo.')+'</div>');
    const pairs=[[1,4],[2],[5,6],[7,8],[9]];
    for(const group of pairs){
      const section=group.map(n=>'<div class="routepair">'+B.fig(trace(d,n,l),B.circuits[n].upstream?a('North up · kitchen part of the lighting circuit','Norte arriba · tramo de cocina del circuito de alumbrado'):a('North up','Norte arriba','Север вверху'))+'<div>'+B.routeHead(d,n,l)+'</div></div>').join('')+'<p class="legend">'+(group.includes(9)?a('Solid green line: cable. Dashed brown line: switched cables to the lights. Filled square: attic box or device. Filled circle: ceiling light.','Línea verde continua: cable. Línea café punteada: cables conmutados a las luces. Cuadro lleno: caja del ático o dispositivo. Círculo lleno: luz de plafón.'):a('Solid green line: cable. Filled square: panel, attic box or device.','Línea verde continua: cable. Cuadro lleno: tablero, caja del ático o dispositivo.'))+'</p>';
      const label=group.length>1?a('Circuits','Circuitos','Цепи')+' '+group.map(cn).join(a(' and ',' y ')):a('Circuit','Circuito','Цепь')+' '+cn(group[0]);
      result+=make(d,l,'routes-'+cn(group[0]),label,a('Follow each cable from the panel to its wall. Check holes, turns and length on site.','Sigue cada cable desde el tablero hasta su muro. Revisa perforaciones, vueltas y longitud en obra.','Трассы'),section);
    }
    const rows=connections.map(([where,boxsize,ports,note])=>'<tr><th>'+tx(l,...where)+'</th><td>'+tx(l,...boxsize)+'</td><td>'+tx(l,...ports)+'</td><td>'+tx(l,...note)+'</td></tr>').join('');
    result+=make(d,l,'connections',a('Boxes and connections','Cajas y conexiones','Коробки и соединения'),a('Lever connectors needed in each box. Recount against the actual box, pigtails and devices.','Conectores de palanca para cada caja. Vuelve a contar con la caja, los puentes y los dispositivos reales.','Соединители.'),'<table><thead><tr><th>'+a('Box','Caja','Коробка')+'</th><th>'+a('Box type and size','Tipo y tamaño de caja','Тип коробки')+'</th><th>'+a('Lever connectors','Conectores de palanca','Соединители')+'</th><th>'+a('Connection','Conexión','Подключение')+'</th></tr></thead><tbody>'+rows+'</tbody></table>');
    result+=make(d,l,'field',a('Before the walls are closed','Antes de cerrar los muros','До зашивки стен'),a('Check each item and write down what you measured.','Revisa cada punto y anota lo que mediste.','Проверки.'),'<ol>'+[
      a('Measure the finished-floor thickness, both walls from the southeast corner, the window casing, the sink drain, the clear passage and the hood knockout.','Mide el espesor del piso terminado, los dos muros desde la esquina sureste, la moldura de la ventana, el desagüe del fregadero, el paso libre y la entrada de la campana.'),
      a('Confirm each cable drops into its own stud bay and each attic box is labeled and reachable. Leave the Dining Subpanel side openings uncut.','Confirma que cada cable baja por su propio hueco y que cada caja del ático está rotulada y accesible. No cortes las aberturas laterales del Subtablero del comedor.'),
      a('Fit a steel nail plate wherever a cable passes less than 1\u00a01/4″ from the face of a stud. Staple each cable within 12″ of every box. Seal every hole through a top plate.','Pon una placa de acero donde un cable pase a menos de 1\u00a01/4″ de la cara del montante. Engrapa cada cable a menos de 12″ de cada caja. Sella cada perforación en la solera.'),
      a('Check the installed hood supply box against the duct strip and the chimney cover (west wall sheet). Check tile depth with a sample of the finished tile.','Revisa la caja instalada de la campana contra la franja del ducto y la chimenea (hoja del muro oeste). Revisa el espesor del azulejo con una muestra del azulejo terminado.'),
      a('Future 240 V range: the empty 1″ EMT runs from the attic to its covered box behind the range, with a pull string, and both ends are labeled.','Futura estufa 240 V: el tubo EMT de 1″ vacío va del ático a su caja con tapa detrás de la estufa, con guía, y ambas puntas están rotuladas.'),
      a('The electrician turns off and tests every circuit before working on it.','El electricista apaga y prueba cada circuito antes de trabajar en él.')
    ].map(s=>'<li>'+s+'</li>').join('')+'</ol><h2>'+a('Appliance manuals','Manuales de los aparatos','Инструкции')+'</h2><p><a href="https://tisa-a11y.github.io/unit4-wiki-pages/documents/manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf">'+a('Hood installation manual','Manual de instalación de la campana')+'</a>: '+a('page 3, 120 V on its own 15 or 20 A circuit.','página 3, 120 V en su propio circuito de 15 o 20 A.')+' <a href="https://tisa-a11y.github.io/unit4-wiki-pages/documents/manuals/Viking-VGCC5304BSS-Installation-Manual.pdf">'+a('Range installation manual','Manual de instalación de la estufa')+'</a>: '+a('page 12, 120 V on its own circuit; page 13, the gas and electrical area behind the range.','página 12, 120 V en su propio circuito; página 13, la zona de gas y electricidad detrás de la estufa.')+'</p>');
    result+=openSheet(d,l);
    result+=B.layout(d,l,'wall-access',a(...fishUnit.title),a(...fishUnit.act),B.fig(fishDiagram(l),a('Lath and plaster wall, cutaway','Muro de listón y yeso, corte','Штукатурка по дранке'),'fig-mid')+paragraphs(a(...fishUnit.method))+'<div class="note"><strong>'+a('Bring','Lleva')+'</strong> · '+a(...fishUnit.tools)+'</div><p>'+a(...fishUnit.tip)+'</p><p>'+a(...fishUnit.check)+'</p>');
    return result;
  }
  const API={trace,pages,openSheet,jboxMap,fishUnit,fishDiagram,paragraphs}; if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenDetails=API;
})(typeof window==='undefined'?globalThis:window);
