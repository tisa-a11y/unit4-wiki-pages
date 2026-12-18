/* Kitchen electrical. All distances entering the drawing functions are inches.
   The same artwork is used by the printable sheets and the live guide. */
(function (root) {
  'use strict';
  const langs = ['en','es','ru'];
  const tx = (lang,en,es,ru) => [en,es,ru || en][Math.max(0,langs.indexOf(lang))];
  const esc = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  function num(n) {
    if (n == null) return '—';
    const whole = Math.floor(n), part = Math.round((n-whole)*16);
    if (!part) return String(whole);
    const fractions = ['','1/16','⅛','3/16','¼','5/16','⅜','7/16','½','9/16','⅝','11/16','¾','13/16','⅞','15/16'];
    return [whole || '',fractions[part]].filter(Boolean).join('\u00a0');
  }
  const wallNames = { east:['East · refrigerator','Este · refrigerador','Восток · холодильник'],south:['South · sink','Sur · fregadero','Юг · мойка'],west:['West · range','Oeste · estufa','Запад · плита'],north:['North · entry','Norte · entrada','Север · вход']};
  const devNames = {
    E1:['Counter outlet: GFCI outlet (Test and Reset buttons)','Contacto de cubierta: contacto GFCI (botones Test y Reset)','Восток 1'],E2:['Counter outlet: GFCI outlet','Contacto de cubierta: contacto GFCI','Восток 2'],'REF-1':['Fridge outlet: plain tamper-resistant','Contacto del refrigerador: TR sencillo','Холодильник'],S1:['Counter outlet: GFCI outlet (Test and Reset buttons)','Contacto de cubierta: contacto GFCI (botones Test y Reset)','Юг 1'],S2:['Counter outlet: GFCI outlet','Contacto de cubierta: contacto GFCI','Юг 2'],'DW-GD':['Sink outlets: two GFCI outlets, dishwasher and disposal','Contactos del fregadero: dos contactos GFCI, lavavajillas y triturador','Под мойкой'],W1:['Counter outlet: GFCI outlet (Test and Reset buttons)','Contacto de cubierta: contacto GFCI (botones Test y Reset)','Запад 1'],W2:['Counter outlet: GFCI outlet','Contacto de cubierta: contacto GFCI','Запад 2'],'RG-CAB':['Range outlet, in the right base cabinet: GFCI outlet (standard AFCI breaker); low on the cabinet back wall, set on site','Contacto de la estufa, en el gabinete derecho: contacto GFCI (pastilla AFCI estándar); abajo en el fondo del gabinete, se fija en obra','Шкаф'],'HD-1':['Hood supply box, already installed; check its position on site','Caja de la campana, ya instalada; revisa su posición en obra','Вытяжка'],'SW-ENTRY':['Entry dimmers, deep 2-gang box','Atenuadores de la entrada, caja doble profunda','Диммеры у входа']};
  const title = (l,w) => tx(l,...wallNames[w]);
  const dname = (l,id) => tx(l,...(devNames[id] || [id,id,id]));
  const TAGS={E1:['East 1','Este 1'],E2:['East 2','Este 2'],'REF-1':['Fridge','Refri'],S1:['South 1','Sur 1'],S2:['South 2','Sur 2'],'DW-GD':['Sink','Fregadero'],'GD-AIR-OR-SW':['Air button hole','Hueco del botón de aire'],W1:['West 1','Oeste 1'],W2:['West 2','Oeste 2'],'RG-CAB':['Range outlet','Contacto estufa'],'HD-1':['Hood','Campana'],'SW-ENTRY':['Dimmers','Atenuadores']};
  const tag = (l,id) => tx(l,...(TAGS[id] || [id,id]));
  /* Circuit numbers come straight from the plan data (R14 numbering). */
  const cn = n => n;
  /* Builder-plan items that are not in the device data: the empty conduit and box for a future 240 V range. */
  const EXTRAS={west:[{id:'FUT-240',station_in:24,aff_in:2.375,tag:['Future 240 V range','Futura estufa 240 V'],name:['Future 240 V range: covered 4″ square metal box, empty 1″ EMT up to the attic, pull string','Futura estufa 240 V: caja metálica cuadrada de 4″ con tapa, tubo EMT de 1″ vacío hasta el ático, guía'],circuit:['Not connected','Sin conectar']}]};
  /* Drilled rows of holes behind the base cabinets (sink wall cables). Heights above the finished floor. */
  const RUNS={
    south:[{h:30,from:0,to:76,rises:[30,55],top:44,drops:[76],bottom:14,circuits:'2, 4, 5',tag:['30″ row','Fila 30″'],name:['Drilled row: circuit 2 cable A and circuits 4 and 5. Cable A rises into South 1 and South 2; circuits 4 and 5 drop into the under-sink box','Fila perforada: cable A del circuito 2 y circuitos 4 y 5. El cable A sube a Sur 1 y Sur 2; los circuitos 4 y 5 bajan a la caja bajo el fregadero']}],
    west:[{h:36,from:9,to:57,rises:[9],top:121.5,circuits:'2',tag:['Cut-over','Tramo 44″'],name:['Level cut-over: circuit 2 from West 1 to West 2 behind the range (below any ledge blocking), through holes drilled in the middle of each stud, a steel nail plate where needed. Cable B drops straight down into West 1','Tramo a nivel: circuito 2 de Oeste 1 a Oeste 2, por orificios a la mitad de cada montante, placa de acero en cada montante. El cable B baja directo a Oeste 1']}],
    east:[{h:30,from:0,to:20.25,panel:20.25,circuits:'2, 4, 5',label:'#2 cable A, #4, #5 · 30″ row',tag:['30″ row','Fila 30″'],name:['Drilled row: circuit 2 cable A and circuits 4 and 5, from the south side of the panel (right from kitchen) to the corner','Fila perforada: cable A del circuito 2 y circuitos 4 y 5, del costado sur del tablero (derecho desde la cocina) a la esquina']},
          {h:34,from:10,to:45,panel:20.25,rises:[10,45],top:44,dashed:true,circuits:'1',label:'#1 · north exit (left from kitchen), 34″',tag:['#1 run','Tramo #1'],name:['Circuit 1: leaves the lower north side of the panel (left from kitchen), drops to 34″ to East 1, then level at 44″ to East 2','Circuito 1: sale por el costado norte inferior del tablero (izquierdo desde la cocina), baja a 34″ a Este 1 y sigue a nivel a 44″ a Este 2']},
          {h:24,from:20.25,to:78,panel:20.25,drops:[78],bottom:12,dashed:true,circuits:'3',label:'#3 · north exit (left from kitchen), 24″',tag:['#3 run','Tramo #3'],name:['Circuit 3: leaves the lower north side of the panel (left from kitchen), runs at 24″ to the fridge bay, then down to 12″','Circuito 3: sale por el costado norte inferior del tablero (izquierdo desde la cocina), va a 24″ al espacio del refri y baja a 12″']}]
  };
  const OPTIONS={};
  const COUNTER=['E1','E2','S1','S2','W1','W2'];
  const circuitCell=(l,v)=>v.id==='GD-AIR-OR-SW'?tx(l,'Air tube only','Solo tubo de aire'):[].concat(v.space).map(cn).join(', ');
  const txt = (x,y,s,cl='label',anchor='middle') => '<text class="'+cl+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const line = (x1,y1,x2,y2,cl) => '<line class="'+cl+'" x1="'+x1+'" x2="'+x2+'" y1="'+y1+'" y2="'+y2+'"/>';
  const rect = (x,y,w,h,cl) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" class="'+cl+'"/>';
  const svg = (w,h,label,body) => '<svg role="img" aria-label="'+esc(label)+'" viewBox="0 0 '+w+' '+h+'" xmlns="http://www.w3.org/2000/svg"><title>'+esc(label)+'</title>'+body+'</svg>';
  /* Multi-line and rotated text; width estimate used to keep labels off linework. */
  const mtxt=(x,y,lines,cl='small',anchor='middle',lh=14)=>'<text class="'+cl+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+lines.filter(v=>v!=null&&v!=='').map((s,i)=>'<tspan x="'+x+'"'+(i?' dy="'+lh+'"':'')+'>'+esc(s)+'</tspan>').join('')+'</text>';
  const vtxt=(x,y,s,cl='small')=>'<text class="'+cl+'" text-anchor="middle" transform="translate('+x+' '+y+') rotate(-90)">'+esc(s)+'</text>';
  const tw=s=>String(s).length*6.9;
  const inch=n=>num(n)+'″';
  const fromModel=()=>[];
  const fromModel1=()=>'';
  function crossCheck(wall){const m=/field cross-check ([\d.]+)/.exec(wall&&wall.provenance||'');return m?Number(m[1]):null;}
  /* Key plan, north up. One drawing unit prints as one CSS pixel in the wide figure column. */
  function keyplan(d,l,focus) {
    const a=tx.bind(null,l),walls=d.room_geometry_in.walls, W=walls.south.length_in,H=walls.east.length_in,N=walls.north.length_in,A=walls.west.range_run_length_in;
    const sx=2.3,X=x=>34+x*sx,Y=y=>34+y*sx;
    const pts=[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]];
    let b='<polygon class="shell" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>';
    const face={north:[pts[0],pts[1]],east:[pts[1],pts[2]],south:[pts[2],pts[3]],west:[pts[5],pts[0]]};
    if(focus && face[focus]){const [p,z]=face[focus];b+=line(X(p[0]),Y(p[1]),X(z[0]),Y(z[1]),'highlight');}
    const zones=walls.east.zones_from_se_north_in,opening=zones.find(z=>z.id==='east-hall-open');
    b+=line(X(W),Y(H-opening.end_in),X(W),Y(H-opening.start_in),'open');
    b+=txt(X(W)-8,Y(H-(opening.start_in+opening.end_in)/2)+4,a('Hall opening','Vano del pasillo','Проём в коридор'),'small','end');
    const span=walls.east.exclusion_zones[0];
    b+=line(X(W),Y(H-span.s_from_se_start_in),X(W),Y(H-span.s_from_se_end_in),'dangerline');
    b+=txt(X(W)-8,Y(H-(span.s_from_se_start_in+span.s_from_se_end_in)/2)+4,a('Strip behind the panel','Franja del subtablero','Полоса щита'),'small','end');
    const feats=walls.south.wall_features_from_se_west_in||[],win=feats.find(v=>v.id==='south-window'),door=feats.find(v=>v.id==='rear-door');
    if(win){b+=line(X(W-win.end_in),Y(H),X(W-win.start_in),Y(H),'open')+txt(X(W-(win.start_in+win.end_in)/2),Y(H)-8,a('Window','Ventana','Окно'),'small');}
    if(door){b+=line(X(W-door.end_in),Y(H),X(W-door.start_in),Y(H),'open')+txt(X(W-(door.start_in+door.end_in)/2),Y(H)-8,a('Rear door','Puerta trasera','Задняя дверь'),'small');}
    const marks=d.kitchen_devices.filter(v=>devNames[v.id]&&v.wall===focus);
    marks.forEach(v=>{
      let x,y;
      if(focus==='south'){x=W-v.station_in;y=H;}if(focus==='east'){x=W;y=H-v.station_in;}
      if(focus==='north'){x=W-v.station_in;y=0;}if(focus==='west'){x=W-N;y=A-v.station_in;}
      b+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="3" class="symbol"/>';
    });
    b+=txt(X(W-N/2),Y(H*0.42),a('Kitchen','Cocina','Кухня'),'room');
    b+=txt(X(W-N/2),Y(0)-9,a('North · entry','Norte · entrada','Север · вход')+' · '+inch(N),'small');
    b+=txt(X(W/2),Y(H)+18,a('South · sink','Sur · fregadero','Юг · мойка')+' · '+inch(W),'small');
    b+=vtxt(X(W)+16,Y(H/2),a('East · refrigerator','Este · refrigerador','Восток · холодильник')+' · '+inch(H));
    b+=vtxt(X(W-N)-9,Y(A/2),a('West · range','Oeste · estufa','Запад · плита')+' · '+inch(A));
    b+=txt(18,Y(0)+2,'N','label')+line(18,Y(0)+10,18,Y(0)+40,'arrow')+'<path d="M13 '+(Y(0)+18)+' L18 '+(Y(0)+9)+' L23 '+(Y(0)+18)+'" class="arrow"/>';
    b+=txt(X(W)+4,Y(H)+18,a('SE corner','Esquina SE','Угол SE'),'datum','end');
    return svg(416,Y(H)+28,a('Kitchen key plan, north up','Planta de ubicación, norte arriba','План кухни, север вверху'),b);
  }
  function elevation(d,w,l) {
    const wall=d.room_geometry_in.walls[w], W=wall.length_in ?? wall.range_run_length_in,H=d.room_geometry_in.ceiling_height_aff;
    const S=Math.min(2.65,292/H),dw=W*S,ox=(478-dw)/2,oy=42;
    const reversed=(w==='east'||w==='north'),X=s=>ox+(reversed?W-s:s)*S,Y=h=>oy+(H-h)*S;
    const r=(a,z,b,t,cl)=>rect(Math.min(X(a),X(z)),Y(t),Math.abs(z-a)*S,(t-b)*S,cl);
    let body=rect(ox,oy,dw,H*S,'shell');
    if(w==='east') {
      const z=wall.exclusion_zones[0],a=z.s_from_se_start_in,b=z.s_from_se_end_in;
      body+=r(a,b,z.aff_bottom_in,H,'exclude');
      for (const v of wall.zones_from_se_north_in) {if(v.type==='opening')body+=r(v.start_in,v.end_in,0,79,'opening');else if(v.id==='app-fridge')body+=r(v.start_in,v.end_in,0,v.height_in,'appliance');else if(v.type==='base_cabinet')body+=r(v.start_in,v.end_in,0,d.room_geometry_in.counter_height_aff,'cab');}
    }
    if(w==='south'){
      for (const v of wall.zones_from_se_west_in.filter(v=>v.type==='base_cabinet'||v.type==='appliance'))body+=r(v.start_in,v.end_in,0,d.room_geometry_in.counter_height_aff,'cab');
      for(const v of wall.wall_features_from_se_west_in){if(v.id==='south-window')body+=r(v.start_in,v.end_in,v.sill_aff_in,v.head_aff_in,'opening');if(v.id==='rear-door')body+=r(v.start_in,v.end_in,0,v.height_aff_in,'opening');}
    }
    if(w==='west'){
      for(const v of wall.zones_from_south_step_north_in)body+=r(v.start_in,v.end_in,0,d.room_geometry_in.counter_height_aff,'cab');
      const cl=wall.hood_and_chase.center_from_south_step_in;
      body+=r(cl-3,cl+3,86,H,'opening')+line(X(cl),Y(0),X(cl),Y(H),'dash');
    }
    body+=line(ox,Y(0),ox+dw,Y(0),'floor');
    const dirs={east:['N','S'],south:['E','W'],west:['S','N'],north:['W','E']};
    const [left,right]=dirs[w];body+=txt(ox,25,'← '+left,'datum','start')+txt(ox+dw,25,right+' →','datum','end');
    const zero=X(0);body+=txt(zero,Y(0)+21,'0″','datum')+txt(X(W),Y(0)+21,num(W)+'″','datum');
    const devices=d.kitchen_devices.filter(v=>v.wall===w && devNames[v.id]);
    devices.forEach(v=>{
      const x=X(v.station_in),y=Y(v.aff_in??(d.room_geometry_in.counter_height_aff+7));
      const panelSide=v.id==='HD-1';const label=tag(l,v.id);
      body+=rect(x-4,y-4,8,8,'symbol')+txt(x+(panelSide?8:0),y+(panelSide?3:-9),label,'tag',panelSide?'start':'middle');
    });
    return svg(478,oy+H*S+37,title(l,w),body);
  }
  /* Sheet elevation for the printed builder and guide pages: 4 drawing units per inch on every wall, every drawn
     object labelled, running station strings under the floor line, heights on the left. Geometry comes from the plan data. */
  function elevationSheet(d,w,l) {
    const a=tx.bind(null,l),g=d.room_geometry_in,wall=g.walls[w],W=wall.length_in??wall.range_run_length_in,H=g.ceiling_height_aff,C=g.counter_height_aff;
    const S=4,ox=104,oy=40,dw=W*S,dh=H*S,rev=(w==='east'||w==='north');
    const X=s=>ox+(rev?W-s:s)*S,Y=h=>oy+(H-h)*S,y0=Y(0),mid=(p,q)=>(X(p)+X(q))/2;
    const box=(p,q,b,t,cl)=>rect(Math.min(X(p),X(q)),Y(t),Math.abs(q-p)*S,(t-b)*S,cl);
    const lang=Math.max(0,langs.indexOf(l));
    let body=rect(ox,oy,dw,dh,'shell'),labels='';
    const rows=[],heights=new Set([H]);
    const cabinet=(v,names,cl='cab',top=C)=>{
      const lines=[...names[lang],inch(v.end_in-v.start_in)],wide=Math.abs(v.end_in-v.start_in)*S;
      body+=box(v.start_in,v.end_in,0,top,cl);
      labels+=Math.max(...lines.map(tw))>wide-6?vtxt(mid(v.start_in,v.end_in)+4,Y(RUNS[w]?9:C/2),lines.join(' ')):mtxt(mid(v.start_in,v.end_in),Y(RUNS[w]?10:27),lines);
    };
    if(w==='east'){
      const cabs=[],opens=[];
      for(const v of wall.zones_from_se_north_in){
        if(v.type==='base_cabinet'){cabinet(v,v.id==='cab-e-corner'?[['Corner base'],['Base esquinera'],['Угловая тумба']]:[['Drawer','base'],['Cajonera'],['Тумба с','ящиками']]);cabs.push(v.start_in,v.end_in);}
        else if(v.id==='app-fridge'){body+=box(v.start_in,v.end_in,0,v.height_in,'appliance');labels+=mtxt(mid(v.start_in,v.end_in),Y(v.height_in)+26,[a('Fridge bay','Refrigerador','Холодильник'),inch(v.end_in-v.start_in)+' · '+a('planned','proyecto','проект')]);cabs.push(v.start_in,v.end_in);}
        else if(v.type==='opening'){body+=box(v.start_in,v.end_in,0,79,'opening');labels+=mtxt(mid(v.start_in,v.end_in),Y(79)+34,[a('Hall opening','Vano del pasillo','Проём в коридор'),inch(v.end_in-v.start_in)+' × 79″',...fromModel(l)]);opens.push(v.start_in,v.end_in);}
      }
      const z=wall.exclusion_zones[0];
      body+=box(z.s_from_se_start_in,z.s_from_se_end_in,z.aff_bottom_in,H,'exclude');
      const lx=X(z.s_from_se_end_in)-12,ly=Y(H)+26;
      labels+=line(lx+3,ly+10,X(z.s_from_se_end_in),ly+10,'leader')+mtxt(lx,ly,[a('Strip behind the Dining Subpanel','Franja del Subtablero','Полоса щита'),a('(from the kitchen: north = left)','(desde la cocina: norte = izq.)',''),a('keep boxes and fasteners out','sin cajas ni fijaciones','без коробок и крепежа')],'small','end');
      opens.push(z.s_from_se_start_in,z.s_from_se_end_in);heights.add(z.aff_bottom_in);heights.add(C);
      rows.push([a('Cabinets','Gabinetes','Шкафы'),cabs],[a('Fixed objects','Objetos fijos','Объекты'),opens]);
    }
    if(w==='south'){
      const names={'cab-s-corner':[['Corner base'],['Base esquinera'],['Угловая тумба']],'cab-s-trash':[['Pullout'],['Extraíble'],['Выдвижной']],'cab-s-dw':[['Dishwasher'],['Lavavajillas'],['Посудомойка']],'cab-s-sink':[['Sink base'],['Fregadero'],['Мойка']],'cab-s-filler':[['Filler'],['Relleno'],['Доборка']]};
      const cabs=[],opens=[];
      for(const v of wall.zones_from_se_west_in.filter(v=>names[v.id])){cabinet(v,names[v.id]);cabs.push(v.start_in,v.end_in);}
      for(const v of wall.wall_features_from_se_west_in){
        if(v.id==='pie-safe-niche'){const a0=v.photo_scaled_start_in,a1=v.photo_scaled_end_in;body+='<rect x="'+X(a0)+'" y="'+Y(v.aff_top_photo_in)+'" width="'+(a1-a0)*S+'" height="'+(v.aff_top_photo_in-v.aff_bottom_model_in)*S+'" fill="none" stroke="#9e513e" stroke-width="1.4" stroke-dasharray="6 4"/>';labels+=mtxt(mid(a0,a1),Y(74),[a('Pie-safe recess:','Nicho del trinchador:','Ниша'),a('new cover wall,','muro de cubierta,','новая стенка'),a('outlet blocking;','refuerzo para','с бруском'),a('bottom to confirm','contactos; fondo','низ уточнить'),a('on site','por confirmar','на месте')]);}
        if(v.id==='foam-pipe'){const g='stroke="#7a5a2a" stroke-width="4" stroke-dasharray="2 3" fill="none"';body+='<polyline '+g+' points="'+X(v.station_in)+','+Y(H)+' '+X(v.station_in)+','+Y(v.run_aff_in)+' '+X(v.run_end_in)+','+Y(v.run_aff_in)+'"/>';labels+=mtxt(X(v.station_in)+8,Y(112),[a('Foam-insulated pipe, estimated','Tubo con aislante de espuma, estimado','Труба в изоляции, примерно'),a('from photos; measure before drilling','por fotos; mídelo antes de perforar','измерить до сверления')],'small','start');heights.add(v.run_aff_in);}
        if(v.id==='south-window'){body+=box(v.start_in,v.end_in,v.sill_aff_in,v.head_aff_in,'opening');labels+=mtxt(mid(v.start_in,v.end_in),Y(v.head_aff_in)+70,[a('Window','Ventana','Окно'),a('casing edge to edge','de moldura a moldura','по краям наличника'),...fromModel(l)]);opens.push(v.start_in,v.end_in);}
        if(v.id==='rear-door'){body+=box(v.start_in,v.end_in,0,v.height_aff_in,'opening');labels+=mtxt(mid(v.start_in,v.end_in),Y(v.height_aff_in)+34,[a('Rear door','Puerta trasera','Задняя дверь'),inch(v.end_in-v.start_in)+' '+a('clear','libre','в свету'),...fromModel(l)]);opens.push(v.start_in,v.end_in);}
      }
      heights.add(C);
      rows.push([a('Cabinets','Gabinetes','Шкафы'),cabs],[a('Fixed objects','Objetos fijos','Объекты'),opens]);
    }
    if(w==='west'){
      const cabs=[];
      for(const v of wall.zones_from_south_step_north_in){
        const range=v.id==='app-range';
        body+=box(v.start_in,v.end_in,0,C,range?'appliance':'cab');
        labels+=mtxt(range?mid((v.start_in+v.end_in)/2,v.end_in):mid(v.start_in,v.end_in),Y(27),[range?a('Range','Estufa','Плита'):a('Base','Base','Тумба'),inch(v.end_in-v.start_in)]);
        cabs.push(v.start_in,v.end_in);
      }
      const cl=wall.hood_and_chase.center_from_south_step_in,tx0=X(W)+22;
      const top=Math.round(wall.hood_and_chase.hood_canopy_top_at_67_5_aff_in||86);
      body+=box(cl-3,cl+3,top,H,'opening')+line(X(cl),Y(0),X(cl),Y(H),'dash');
      labels+=line(X(cl+3),Y(110),tx0-4,Y(110),'leader')+mtxt(tx0,Y(110)-3,[a('Hood duct space · keep clear','Espacio del ducto · mantener libre','Полоса воздуховода'),inch(cl-3)+' '+a('to','a','–')+' '+inch(cl+3)+' '+a('from the south step','desde el entrante sur','от уступа'),a('from the hood top, about','desde la parte alta de la campana, aprox.','от верха вытяжки')+' '+inch(top)+', '+a('up to the ceiling','hasta el plafón','до потолка')],'small','start');
      labels+=line(X(cl),Y(64),tx0-4,Y(64),'leader')+mtxt(tx0,Y(64)-3,[a('Range and hood centerline','Eje de estufa y campana','Ось плиты и вытяжки'),inch(cl)+' '+a('from the south step','desde el entrante sur','от южного уступа')],'small','start');
      heights.add(C);
      for(const v of EXTRAS.west){
        const x=X(v.station_in),yb=Y(v.aff_in);
        body+='<line class="dash" x1="'+(x-3)+'" x2="'+(x-3)+'" y1="'+Y(H)+'" y2="'+(yb-8)+'"/><line class="dash" x1="'+(x+3)+'" x2="'+(x+3)+'" y1="'+Y(H)+'" y2="'+(yb-8)+'"/>';
        body+='<rect x="'+(x-8)+'" y="'+(yb-8)+'" width="16" height="16" fill="#fff" stroke="#222" stroke-width="1.4"/>';
        labels+=line(x+3,Y(21),X(W)+18,Y(21),'leader')+mtxt(X(W)+22,Y(21)-3,[a('Future 240 V range: empty 1″ EMT','Futura estufa 240 V: tubo EMT de 1″ vacío','Будущая плита 240 V'),a('with pull string to a covered box','con guía hasta una caja con tapa','до коробки с крышкой')],'small','start');
      }
      rows.push([a('Cabinets','Gabinetes','Шкафы'),[...cabs,cl]]);
    }
    body+=line(ox,y0,ox+dw,y0,'floor');
    for(const r of RUNS[w]||[]){
      const g=r.dashed?'stroke="#15766a" stroke-width="1.6" stroke-dasharray="2 4" fill="none"':'stroke="#15766a" stroke-width="2" stroke-dasharray="7 4" fill="none"';
      body+='<line '+g+' x1="'+X(r.from)+'" x2="'+X(r.to)+'" y1="'+Y(r.h)+'" y2="'+Y(r.h)+'"/>';
      for(const s of r.rises||[])body+='<line '+g+' x1="'+X(s)+'" x2="'+X(s)+'" y1="'+Y(r.h)+'" y2="'+(Y(r.top)+5)+'"/>';
      for(const s of r.drops||[])body+='<line '+g+' x1="'+X(s)+'" x2="'+X(s)+'" y1="'+Y(r.h)+'" y2="'+(Y(r.bottom)-5)+'"/>';
      if(w==='east')body+='<line '+g+' x1="'+X(r.panel??r.to)+'" x2="'+X(r.panel??r.to)+'" y1="'+Y(r.h)+'" y2="'+Y(53)+'"/>';
      labels+=w==='east'?txt(X(r.from)-4,Y(r.h)+13,r.label||('#'+r.circuits+' · '+inch(r.h)),'small','end'):w==='west'?txt(X((r.from+r.to)/2)+8,Y(r.h)+14,'#'+r.circuits+' · '+inch(r.h),'small','start'):txt(X(r.to)+6,Y(r.h)+4,'#'+r.circuits+' · '+inch(r.h),'small','start');
      heights.add(r.h);
    }
    if(OPTIONS[w]){for(const o of OPTIONS[w])body+='<rect x="'+(X(o.station_in)-5)+'" y="'+(Y(o.aff_in)-5)+'" width="10" height="10" fill="#fff" stroke="#15766a" stroke-width="1.4" stroke-dasharray="3 2"/>';const os=OPTIONS[w];labels+=txt((X(os[0].station_in)+X(os[os.length-1].station_in))/2,Y(os[0].aff_in)+17,a('Cover wall option','Opción con muro de cubierta','Вариант'),'tag');}
    const dirs={east:['N','S'],south:['E','W'],west:['S','N'],north:['W','E']};
    const word={N:a('North end','Extremo norte','Север'),S:a('South end','Extremo sur','Юг'),E:a('East end','Extremo este','Восток'),W:a('West end','Extremo oeste','Запад')};const [left,right]=dirs[w];body+=txt(ox,oy-14,word[left],'datum','start')+txt(ox+dw,oy-14,word[right],'datum','end');
    const devices=d.kitchen_devices.filter(v=>v.wall===w && devNames[v.id]);
    devices.forEach(v=>{
      const x=X(v.station_in),y=Y(v.aff_in??(C+7));
      const label=v.id==='GD-AIR-OR-SW'?tag(l,v.id):tag(l,v.id)+' · #'+[].concat(v.space).map(cn).join(' #');
      const side=v.id==='HD-1'||v.id==='RG-1'||v.id==='DW-GD',below=false;
      body+=COUNTER.includes(v.id)?rect(x-7,y-4,14,8,'symbol'):rect(x-5,y-5,10,10,'symbol');
      labels+=v.id==='GD-AIR-OR-SW'?txt(x+9,y-8,label,'tag','start'):v.id==='REF-1'?txt(x+10,y+4,label,'tag','start'):(v.id==='S1'||v.id==='S2'||v.id==='W1')?txt(x+10,y+17,label,'tag','start'):v.id==='SW-ENTRY'?txt(x-10,y+4,label,'tag','end'):(v.id==='RG-1'||v.id==='RG-CAB'||v.id==='W2')?line(x+(v.id==='W2'?8:6),y,X(W)+18,y,'leader')+txt(X(W)+22,y+4,label,'tag','start'):side?txt(x+10,v.id==='DW-GD'?y-6:y+4,label,'tag','start'):txt(x,below?y+19:y-10,label,'tag');
      if(v.aff_in!=null)heights.add(v.aff_in);
    });
    rows.unshift([a('Devices','Dispositivos','Точки'),[...devices.map(v=>v.station_in),...(EXTRAS[w]||[]).map(v=>v.station_in)]]);

    /* Running station strings: every row starts at the wall's zero corner and ends at the wall length. */
    let y=y0+26;
    for(const [name,stations] of rows){
      const pts=[...new Set([0,...stations,W])].map(p=>({p,x:X(p)})).sort((p,q)=>p.x-q.x),edge=[-1e9,-1e9];
      let deep=false;
      body+=line(ox,y,ox+dw,y,'dim')+txt(ox-12,y+4,name,'small','end');
      for(const {p,x} of pts){
        const label=inch(p),half=tw(label)/2+2,level=x-half>edge[0]?0:1;if(level)deep=true;
        edge[level]=x+half;
        body+=line(x,y-5,x,y+5,'dim')+txt(x,y+18+level*13,label,'small');
      }
      y+=deep?48:36;
    }
    const cc=crossCheck(wall);
    body+=line(ox,y,ox+dw,y,'dim')+line(ox,y-6,ox,y+6,'dim')+line(ox+dw,y-6,ox+dw,y+6,'dim')+txt(ox-12,y+4,a('Wall','Muro','Стена'),'small','end');
    body+=txt(ox,y+18,inch(W)+' '+a('planned wall length; tape it before marking','largo de muro de proyecto; mídelo antes de trazar','длина стены по проекту'),'small','start');
    const zero={east:a('inside SE corner','esquina interior SE','внутренний угол SE'),south:a('inside SE corner','esquina interior SE','внутренний угол SE'),west:a('inside south step','entrante sur','южный уступ'),north:a('inside NE corner','esquina interior NE','внутренний угол NE')}[w];
    body+=txt(ox,y+34,a('Running stations in inches from 0″ at the ','Distancias acumuladas en pulgadas desde 0″ en ','Отсчёт в дюймах от 0″: ')+zero+(rev?' ('+a('right end','extremo derecho','правый край')+')':' ('+a('left end','extremo izquierdo','левый край')+')'),'small','start');
    /* Heights above the finished floor. */
    const hx=ox-16;let last=1e9;
    body+=line(hx,y0,hx,oy,'dim')+line(hx-5,y0,hx+5,y0,'dim');
    for(const h of [...heights].sort((p,q)=>p-q)){
      const yy=Y(h);body+=line(hx-5,yy,hx+5,yy,'dim');
      if(last-yy>=13){body+=txt(hx-9,yy+4,inch(h),'small','end');last=yy;}
    }
    body+=vtxt(22,oy+dh/2,a('Height above the finished floor','Altura sobre el piso terminado','Высота от чистого пола'));
    /* Graphic scale bar: 24 in at the drawing's own scale, so it stays true at any print size. */
    const sbx=ox+dw-24*S,sby=y+60;body+=line(sbx,sby,sbx+24*S,sby,'floor')+line(sbx,sby-5,sbx,sby+5,'floor')+line(sbx+12*S,sby-4,sbx+12*S,sby+4,'floor')+line(sbx+24*S,sby-5,sbx+24*S,sby+5,'floor')+txt(sbx,sby-8,'0','small','start')+txt(sbx+12*S,sby-8,'12″','small')+txt(sbx+24*S,sby-8,'24″','small','end')+txt(sbx+12*S,sby+18,a('Scale','Escala','Масштаб'),'small');
    return svg(720,y+86,title(l,w),body+labels);
  }
  function schedule(d,l,wall) {
    const a=tx.bind(null,l),devs=d.kitchen_devices.filter(v=>v.wall===wall && devNames[v.id]);
    const runs=(RUNS[wall]||[]).map(r=>'<tr><td>'+tx(l,...r.tag)+'</td><th scope="row">'+tx(l,...r.name)+'</th><td>'+r.circuits+'</td><td>'+num(r.from)+'″ '+a('to','a','–')+' '+num(r.to)+'″</td><td>'+num(r.h)+'″</td><td>'+num(r.h+0.75)+'″</td></tr>').join('');
    const opts=(OPTIONS[wall]||[]).map((o,i)=>'<tr><td>'+a('Option','Opción')+' '+(i+1)+'</td><th scope="row">'+a('Suggested counter outlet if the pie-safe recess gets a cover wall','Contacto sugerido si el nicho del trinchador recibe un muro de cubierta')+'</th><td>3</td><td>'+a('about','aprox.')+' '+num(o.station_in)+'″</td><td>'+num(o.aff_in)+'″</td><td>'+num(o.aff_in+0.75)+'″</td></tr>').join('');
    const extra=runs+opts+(EXTRAS[wall]||[]).map(v=>'<tr><td>'+tx(l,...v.tag)+'</td><th scope="row">'+tx(l,...v.name)+'</th><td>'+tx(l,...v.circuit)+'</td><td>'+num(v.station_in)+'″</td><td>'+num(v.aff_in)+'″</td><td>'+num(v.aff_in+0.75)+'″</td></tr>').join('');
    return '<table><thead><tr>'+[a('On drawing','En el dibujo','На чертеже'),a('What it is','Qué es','Что это'),a('Circuit','Circuito','Цепь'),a('From the corner','Desde la esquina','От угла'),a('Above finished floor','Sobre piso terminado','От чистого пола'),a('Above bare subfloor, with a ¾″ floor','Sobre subpiso, con piso de ¾″','От чернового пола')].map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+devs.map(v=>'<tr><td>'+tag(l,v.id)+'</td><th scope="row">'+dname(l,v.id)+(COUNTER.includes(v.id)?'<br><span class="legend">'+a('Mounted horizontal.','Montado horizontal.')+' '+(v.wall==='south'?a('Suggested; set on site within the limits below','Sugerido; se fija en obra dentro de los límites'):a('Planned; set on site within the limits below','Proyectado; se fija en obra dentro de los límites'))+'</span>':v.id==='REF-1'?'<br><span class="legend">'+a('Regular flush box, not recessed. Set on site: behind the fridge, near its north side','Caja normal al ras, no empotrada. Se fija en obra: detrás del refrigerador, cerca de su lado norte')+'</span>':'')+'</th><td>'+circuitCell(l,v)+'</td><td>'+num(v.station_in)+'″</td><td>'+(v.aff_in==null?a('In place','En su lugar'):num(v.aff_in)+'″')+'</td><td>'+(v.aff_in==null?'—':num(v.aff_in+0.75)+'″')+'</td></tr>').join('')+extra+'</tbody></table>';
  }
  /* Box placement: every box with its height, landmark, orientation, reason and whether it is fixed or set on site. */
  const COUNTER_H=['Height: 8″ above a 36″ counter (trade practice). Code allows up to 20″ above the counter.','Altura: 8″ sobre una cubierta de 36″ (práctica del oficio). El código permite hasta 20″ sobre la cubierta.'];
  const LIMITS=['Set on site within the limits below','Se fija en obra dentro de los límites'];
  const PLACE={
    E1:{from:v=>[num(v.station_in)+'″ north of the SE inside corner',num(v.station_in)+'″ al norte de la esquina interior SE'],orient:['Horizontal','Horizontal'],why:COUNTER_H,status:LIMITS},
    E2:{from:v=>[num(v.station_in)+'″ north of the SE inside corner',num(v.station_in)+'″ al norte de la esquina interior SE'],orient:['Horizontal','Horizontal'],why:['Height as East 1. Spacing: no counter point over 24″ from an outlet (code).','Altura como Este 1. Separación: ningún punto a más de 24″ de un contacto (código).'],status:LIMITS},
    'REF-1':{from:v=>[num(v.station_in)+'″ north of the SE corner, 4″ inside the north edge of the fridge space',num(v.station_in)+'″ al norte de la esquina SE, 4″ dentro del borde norte del espacio del refrigerador'],orient:['Vertical, flush','Vertical, al ras'],why:['Owner’s choice: north (left) side, easier to reach. Fridge maker’s manual page 8: its own grounded outlet, no extension cord, 2″ gap at the back, so a regular flush box; a recessed box gains nothing.','Decisión de la propietaria: lado norte (izquierdo), más fácil de alcanzar. Manual del refrigerador, página 8: contacto propio aterrizado, sin extensión, 2″ atrás, por eso una caja normal al ras; una caja empotrada no aporta nada.'],status:['Set on site behind the fridge','Se fija en obra detrás del refrigerador']},
    S1:{from:v=>['about '+num(v.station_in)+'″ west of the SE inside corner','unas '+num(v.station_in)+'″ al oeste de la esquina interior SE'],orient:['Horizontal, on new blocking','Horizontal, sobre refuerzo nuevo'],why:['Height as the east counter. Owner’s suggestion on the cover-wall blocking; first south outlet within about 38″ of the corner (code spacing).','Altura como la cubierta este. Sugerencia de la propietaria sobre el refuerzo; primer contacto sur a no más de unas 38″ de la esquina (código).'],status:LIMITS},
    S2:{from:v=>['about '+num(v.station_in)+'″ west of the SE inside corner','unas '+num(v.station_in)+'″ al oeste de la esquina interior SE'],orient:['Horizontal, on new blocking','Horizontal, sobre refuerzo nuevo'],why:['Height as South 1. No more than 48″ from South 1, and covers the counter to the sink (code spacing).','Altura como Sur 1. No más de 48″ desde Sur 1 y cubre la cubierta hasta el fregadero (código).'],status:LIMITS},
    'DW-GD':{from:v=>[num(v.station_in)+'″ west of the SE corner, 11″ east of the sink center',num(v.station_in)+'″ al oeste de la esquina SE, 11″ al este del eje del fregadero'],orient:['Vertical 2-gang','Doble vertical'],why:['Trade practice: low in the sink base beside the drain, where both cords reach; never behind the dishwasher. 15″ up makes the buttons easier to see and reach, and keeps the box higher off the cabinet floor if the sink leaks.','Práctica del oficio: abajo en el gabinete junto al desagüe, donde llegan ambos cables; nunca detrás del lavavajillas. A 15″ los botones se ven y alcanzan mejor, y la caja queda más alta sobre el fondo del gabinete si el fregadero gotea.'],status:['Set on site inside the sink base, clear of the drain','Se fija en obra dentro del gabinete, lejos del desagüe']},
    W1:{from:v=>[num(v.station_in)+'″ north of the south step',num(v.station_in)+'″ al norte del entrante sur'],orient:['Horizontal','Horizontal'],why:['Stays in place, changed to horizontal. Serves the 18″ counter south of the range (code spacing).','Altura como las otras cubiertas. Sirve la cubierta de 18″ al sur de la estufa (código).'],status:['Leave in place; measure on site','Se fija en obra dentro de los límites']},
    W2:{from:v=>[num(v.station_in)+'″ north of the south step',num(v.station_in)+'″ al norte del entrante sur'],orient:['Horizontal','Horizontal'],why:['Stays in place on the west wall, changed to horizontal. Serves the 18″ counter north of the range (code spacing).','Altura como las otras cubiertas. Sirve la cubierta de 18″ al norte de la estufa (código).'],status:['Leave in place; measure on site','Se fija en obra dentro de los límites']},
    'RG-CAB':{from:v=>[num(v.station_in)+'″ north of the south step, on the back wall of the right base cabinet',num(v.station_in)+'″ al norte del entrante sur, en el fondo del gabinete derecho'],orient:['Vertical','Vertical'],why:['Owner’s choice: the range plugs in inside the right base, because the left base has the gas connection. Range maker’s manual: a 4′ cord leaving the range low, in a band 4 3/8″ up along the floor of the opening, into the right base low on its side. Low, near the range side, clear of the drawer slides, reachable with the door open.','Decisión de la propietaria: la estufa se conecta dentro del gabinete derecho, porque el izquierdo tiene el gas. Manual de la estufa: un cordón de 4′ que sale abajo, en una franja de 4 3/8″ a lo largo del piso del hueco, y entra al gabinete derecho abajo, por su costado. Abajo, cerca del lado de la estufa, lejos de las correderas, accesible con la puerta abierta.'],status:['Set on site','Se fija en obra']},
    'HD-1':{from:v=>[num(v.station_in)+'″ north of the south step',num(v.station_in)+'″ al norte del entrante sur'],orient:['Vertical','Vertical'],why:['Already installed, inside the chimney cover above the hood top. Its side edges must clear the 6″ duct strip.','Ya instalada, dentro de la chimenea arriba de la campana. Sus bordes deben librar la franja del ducto de 6″.'],status:['Fixed as installed; check on site','Fija como está; revisar en obra']},
    'SW-ENTRY':{from:v=>[num(v.station_in)+'″ west of the NE inside corner, beside the hallway opening casing',num(v.station_in)+'″ al oeste de la esquina interior NE, junto a la moldura del vano del pasillo'],orient:['Vertical 2-gang','Doble vertical'],why:['Owner’s choice: first thing reached from the hall. 48″ is trade practice for switches. Keep it clear of the casing and of any door swing.','Decisión de la propietaria: lo primero al entrar del pasillo. 48″ es práctica del oficio para apagadores. Libre de la moldura y del giro de cualquier puerta.'],status:['Fixed; check the casing and door swing on site','Fijo; revisar moldura y giro de puerta en obra']}
  };
  function placement(d,l,wall) {
    const a=tx.bind(null,l),i=l==='es'?1:0,devs=d.kitchen_devices.filter(v=>v.wall===wall&&PLACE[v.id]);
    const h=v=>v.aff_in==null?a('In place (measure on site)','En su lugar (medir en obra)'):num(v.aff_in)+'″<br><span class="legend">'+num(v.aff_in+0.75)+'″ '+a('from bare subfloor','desde el subpiso')+'</span>';
    const row=(name,height,from,orient,why,status)=>'<tr><th scope="row">'+name+'</th><td>'+height+'</td><td>'+from+'</td><td>'+orient+'</td><td>'+why+'</td><td>'+status+'</td></tr>';
    let rows=devs.map(v=>{const p=PLACE[v.id];return row(tag(l,v.id),h(v),p.from(v)[i],p.orient[i],p.why[i],p.status[i]);}).join('');
    rows+=(EXTRAS[wall]||[]).map(v=>row(tx(l,...v.tag),h(v),num(v.station_in)+'″ '+a('north of the south step','al norte del entrante sur'),a('Square, covered','Cuadrada, con tapa'),a('Range maker’s manual page 13, low zone. Metal, so the conduit can be grounded once it carries wire.','Manual de la estufa, página 13, zona baja. Metálica, para aterrizar el tubo cuando lleve cable.'),a('Fixed; the north end of the zone, 42″, if the gas outlet lands here','Fija; el extremo norte de la zona, 42″, si la salida de gas queda aquí'))).join('');
    if(wall==='north'){
      const m=d.kitchen_devices.find(v=>v.id==='L1-MAIN'),p=d.kitchen_devices.find(v=>v.id==='T1-T2-T3'),bx=d.accessible_attic_jboxes.find(j=>j.id==='JB-KIT-LIGHT'),ceil=a('At the ceiling','En el plafón');
      if(m)rows+=row(a('Main light','Luz principal'),ceil,num(m.east_west_x_in)+'″ '+a('west and','al oeste y')+' '+num(m.south_north_y_in)+'″ '+a('north of the SE corner','al norte de la esquina SE'),a('Ceiling box','Caja de plafón'),a('Owner’s layout: centered over the open work floor.','Distribución de la propietaria: centrada sobre el área de trabajo.'),a('Fixed; measure from the south wall','Fija; medir desde el muro sur'));
      if(p)rows+=row(a('Pendant','Colgante'),ceil,num(p.stations_from_se_in[0])+'″ '+a('west of the SE corner (sink center),','al oeste de la esquina SE (eje del fregadero),')+' '+num(p.offset_from_south_wall_in)+'″ '+a('out from the south wall','del muro sur'),a('Ceiling box','Caja de plafón'),a('Owner’s choice: on the sink center; shade bottom','Decisión de la propietaria: en el eje del fregadero; pantalla a')+' '+num(p.shade_bottom_aff_in)+'″.',a('Fixed: the sink center is settled','Fija: el eje del fregadero está decidido'));
      if(bx)rows+=row(a('Lighting attic box','Caja de alumbrado del ático'),a('In the attic','En el ático'),a('Directly above the Dining Subpanel, about','Justo sobre el Subtablero del comedor, a unas')+' '+num(d.subpanel_dining.kitchen_backside_station_from_se_model_in)+'″ '+a('north of the SE corner','al norte de la esquina SE'),a('Lid up, reachable','Tapa arriba, accesible'),a('Owner’s choice: circuit 8 goes straight up from the panel.','Decisión de la propietaria: el circuito 8 sube directo del tablero.'),a('Set on site between joists','Se fija en obra entre viguetas'));
    }
    const head=[a('Box','Caja'),a('Center height above the finished floor','Altura del eje sobre piso terminado'),a('Where','Dónde'),a('Orientation','Orientación'),a('Why these numbers','Por qué estas medidas'),a('Fixed or set on site','Fija o en obra')];
    return '<table class="placement"><thead><tr>'+head.map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+rows+'</tbody></table>';
  }
  function runsTable(d,l,wall) {
    const a=tx.bind(null,l),runs=RUNS[wall]||[];if(!runs.length)return '';
    return '<table><thead><tr>'+[a('On drawing','En el dibujo'),a('Cable run','Tramo de cable'),a('Circuit','Circuito'),a('Along the wall','A lo largo del muro'),a('Height','Altura')].map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+runs.map(r=>'<tr><td>'+tx(l,...r.tag)+'</td><th scope="row">'+tx(l,...r.name)+'</th><td>'+r.circuits+'</td><td>'+num(r.from)+'″ '+a('to','a')+' '+num(r.to)+'″</td><td>'+num(r.h)+'″</td></tr>').join('')+'</tbody></table>';
  }
  const API={tx,esc,num,inch,tw,wallNames,title,dname,tag,cn,EXTRAS,txt,mtxt,vtxt,svg,rect,line,keyplan,elevation,elevationSheet,schedule,placement,runsTable,crossCheck,fromModel1};
  if(typeof module!=='undefined'&&module.exports) module.exports=API; else root.KitchenDraw=API;
})(typeof window==='undefined'?globalThis:window);
