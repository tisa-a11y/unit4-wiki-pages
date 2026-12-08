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
    E1:['First counter outlet (GFCI)','Primer contacto de cubierta (GFCI)','Восток 1'],E2:['Second counter outlet','Segundo contacto de cubierta','Восток 2'],'REF-1':['Fridge outlet','Contacto del refrigerador','Холодильник'],S1:['First counter outlet (GFCI)','Primer contacto de cubierta (GFCI)','Юг 1'],S2:['Second counter outlet','Segundo contacto de cubierta','Юг 2'],'DW-GD':['Sink outlets: dishwasher and disposal (two GFCIs)','Contactos del fregadero: lavavajillas y triturador (dos GFCI)','Под мойкой'],'GD-AIR-OR-SW':['Counter hole for the disposal air button','Perforación en la cubierta para el botón de aire del triturador','Пневмокнопка'],W1:['First counter outlet (GFCI)','Primer contacto de cubierta (GFCI)','Запад 1'],W2:['Second counter outlet','Segundo contacto de cubierta','Запад 2'],'RG-1':['Range outlet','Contacto de la estufa','Плита'],'HD-1':['Hood supply box, already installed; check its position on site','Caja de la campana, ya instalada; revisa su posición en obra','Вытяжка'],'SW-ENTRY':['Entry dimmers, deep 2-gang box','Atenuadores de la entrada, caja doble profunda','Диммеры у входа']};
  const title = (l,w) => tx(l,...wallNames[w]);
  const dname = (l,id) => tx(l,...(devNames[id] || [id,id,id]));
  const TAGS={E1:['East 1','Este 1'],E2:['East 2','Este 2'],'REF-1':['Fridge','Refri'],S1:['South 1','Sur 1'],S2:['South 2','Sur 2'],'DW-GD':['Sink','Fregadero'],'GD-AIR-OR-SW':['Air button hole','Hueco del botón de aire'],W1:['West 1','Oeste 1'],W2:['West 2','Oeste 2'],'RG-1':['Range','Estufa'],'HD-1':['Hood','Campana'],'SW-ENTRY':['Dimmers','Atenuadores']};
  const tag = (l,id) => tx(l,...(TAGS[id] || [id,id]));
  /* Dining Subpanel numbers as printed. The plan data keeps its earlier internal ids (1, 2, 4 to 9). */
  const CIRCUIT={1:1,4:2,2:3,5:4,6:5,7:6,8:7,9:8,15:9,16:10,10:11,17:12,13:13,14:14};
  const cn = n => CIRCUIT[n] ?? n;
  /* Builder-plan items that are not in the device data: the empty conduit and box for a future 240 V range. */
  const EXTRAS={west:[{id:'FUT-240',station_in:24,aff_in:2.375,tag:['Future 240 V range','Futura estufa 240 V'],name:['Future 240 V range: covered 4″ square metal box, empty 1″ EMT up to the attic, pull string','Futura estufa 240 V: caja metálica cuadrada de 4″ con tapa, tubo EMT de 1″ vacío hasta el ático, guía'],circuit:['Not connected','Sin conectar']}]};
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
    b+=txt(X(W)-8,Y(H-(span.s_from_se_start_in+span.s_from_se_end_in)/2)+4,a('Subpanel strip','Franja del subtablero','Полоса щита'),'small','end');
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
      const x=X(v.station_in),y=Y(v.aff_in);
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
      labels+=Math.max(...lines.map(tw))>wide-6?vtxt(mid(v.start_in,v.end_in)+4,Y(C/2),lines.join(' ')):mtxt(mid(v.start_in,v.end_in),Y(27),lines);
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
      labels+=line(lx+3,ly+10,X(z.s_from_se_end_in),ly+10,'leader')+mtxt(lx,ly,[a('Dining Subpanel strip','Franja del Subtablero','Полоса щита'),a('keep boxes and fasteners out','sin cajas ni fijaciones','без коробок и крепежа')],'small','end');
      opens.push(z.s_from_se_start_in,z.s_from_se_end_in);heights.add(z.aff_bottom_in);heights.add(C);
      rows.push([a('Cabinets','Gabinetes','Шкафы'),cabs],[a('Fixed objects','Objetos fijos','Объекты'),opens]);
    }
    if(w==='south'){
      const names={'cab-s-corner':[['Corner base'],['Base esquinera'],['Угловая тумба']],'cab-s-trash':[['Pullout'],['Extraíble'],['Выдвижной']],'cab-s-dw':[['Dishwasher'],['Lavavajillas'],['Посудомойка']],'cab-s-sink':[['Sink base'],['Fregadero'],['Мойка']],'cab-s-filler':[['Filler'],['Relleno'],['Доборка']]};
      const cabs=[],opens=[];
      for(const v of wall.zones_from_se_west_in.filter(v=>names[v.id])){cabinet(v,names[v.id]);cabs.push(v.start_in,v.end_in);}
      for(const v of wall.wall_features_from_se_west_in){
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
        labels+=line(x+3,Y(18),X(W)+18,Y(18),'leader')+mtxt(X(W)+22,Y(18)-3,[a('Future 240 V range','Futura estufa 240 V','Будущая плита 240 V'),a('empty 1″ EMT with pull string','tubo EMT de 1″ vacío con guía','пустая труба 1″'),a('down to a covered box','hasta una caja con tapa','до коробки с крышкой')],'small','start');
      }
      rows.push([a('Cabinets','Gabinetes','Шкафы'),[...cabs,cl]]);
    }
    body+=line(ox,y0,ox+dw,y0,'floor');
    const dirs={east:['N','S'],south:['E','W'],west:['S','N'],north:['W','E']};
    const word={N:a('North end','Extremo norte','Север'),S:a('South end','Extremo sur','Юг'),E:a('East end','Extremo este','Восток'),W:a('West end','Extremo oeste','Запад')};const [left,right]=dirs[w];body+=txt(ox,oy-14,word[left],'datum','start')+txt(ox+dw,oy-14,word[right],'datum','end');
    const devices=d.kitchen_devices.filter(v=>v.wall===w && devNames[v.id]);
    devices.forEach(v=>{
      const x=X(v.station_in),y=Y(v.aff_in);
      const label=v.id==='GD-AIR-OR-SW'?tag(l,v.id):tag(l,v.id)+' · #'+[].concat(v.space).map(cn).join(' #');
      const side=v.id==='HD-1'||v.id==='RG-1'||v.id==='DW-GD',below=false;
      body+=rect(x-5,y-5,10,10,'symbol');
      labels+=v.id==='SW-ENTRY'?txt(x-10,y+4,label,'tag','end'):v.id==='RG-1'?line(x+6,y,X(W)+18,y,'leader')+txt(X(W)+22,y+4,label,'tag','start'):side?txt(x+10,y+4,label,'tag','start'):txt(x,below?y+19:y-10,label,'tag');
      heights.add(v.aff_in);
    });
    rows.unshift([a('Devices','Dispositivos','Точки'),[...devices.map(v=>v.station_in),...(EXTRAS[w]||[]).map(v=>v.station_in)]]);
    (EXTRAS[w]||[]).forEach(v=>heights.add(v.aff_in));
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
    const extra=(EXTRAS[wall]||[]).map(v=>'<tr><td>'+tx(l,...v.tag)+'</td><th scope="row">'+tx(l,...v.name)+'</th><td>'+tx(l,...v.circuit)+'</td><td>'+num(v.station_in)+'″</td><td>'+num(v.aff_in)+'″</td><td>'+num(v.aff_in+0.75)+'″</td></tr>').join('');
    return '<table><thead><tr>'+[a('On drawing','En el dibujo','На чертеже'),a('What it is','Qué es','Что это'),a('Circuit','Circuito','Цепь'),a('From the corner','Desde la esquina','От угла'),a('Above finished floor','Sobre piso terminado','От чистого пола'),a('Above bare subfloor, with a ¾″ floor','Sobre subpiso, con piso de ¾″','От чернового пола')].map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+devs.map(v=>'<tr><td>'+tag(l,v.id)+'</td><th scope="row">'+dname(l,v.id)+'</th><td>'+circuitCell(l,v)+'</td><td>'+num(v.station_in)+'″</td><td>'+num(v.aff_in)+'″</td><td>'+num(v.aff_in+0.75)+'″</td></tr>').join('')+extra+'</tbody></table>';
  }
  const API={tx,esc,num,inch,tw,wallNames,title,dname,tag,cn,EXTRAS,txt,mtxt,vtxt,svg,rect,line,keyplan,elevation,elevationSheet,schedule,crossCheck,fromModel1};
  if(typeof module!=='undefined'&&module.exports) module.exports=API; else root.KitchenDraw=API;
})(typeof window==='undefined'?globalThis:window);
