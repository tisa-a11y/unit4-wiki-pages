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
    return [whole || '',fractions[part]].filter(Boolean).join(' ');
  }
  const wallNames = { east:['East · refrigerator','Este · refrigerador','Восток · холодильник'],south:['South · sink','Sur · fregadero','Юг · мойка'],west:['West · range','Oeste · estufa','Запад · плита'],north:['North · entry','Norte · entrada','Север · вход']};
  const devNames = {
    E1:['East 1','Este 1','Восток 1'],E2:['East 2','Este 2','Восток 2'],'REF-1':['Fridge','Refri','Холодильник'],S1:['South 1','Sur 1','Юг 1'],S2:['South 2','Sur 2','Юг 2'],'DW-GD':['Under sink','Bajo fregadero','Под мойкой'],'GD-AIR-OR-SW':['Air button','Botón de aire','Пневмокнопка'],W1:['West 1','Oeste 1','Запад 1'],W2:['West 2','Oeste 2','Запад 2'],'RG-1':['Range','Estufa','Плита'],'HD-1':['Hood','Campana','Вытяжка'],'SW-ENTRY':['Entry switches','Apagadores','Выключатели']};
  const title = (l,w) => tx(l,...wallNames[w]);
  const dname = (l,id) => tx(l,...(devNames[id] || [id,id,id]));
  const txt = (x,y,s,cl='label',anchor='middle') => '<text class="'+cl+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const line = (x1,y1,x2,y2,cl) => '<line class="'+cl+'" x1="'+x1+'" x2="'+x2+'" y1="'+y1+'" y2="'+y2+'"/>';
  const rect = (x,y,w,h,cl) => '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" class="'+cl+'"/>';
  const svg = (w,h,label,body) => '<svg role="img" aria-label="'+esc(label)+'" viewBox="0 0 '+w+' '+h+'" xmlns="http://www.w3.org/2000/svg"><title>'+esc(label)+'</title>'+body+'</svg>';
  function keyplan(d,l,focus) {
    const walls=d.room_geometry_in.walls, W=walls.south.length_in,H=walls.east.length_in,N=walls.north.length_in,A=walls.west.range_run_length_in;
    const sx=1.85,X=x=>26+x*sx,Y=y=>17+y*sx;
    const pts=[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]];
    let b='<polygon class="shell" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>';
    const face={north:[pts[0],pts[1]],east:[pts[1],pts[2]],south:[pts[2],pts[3]],west:[pts[5],pts[0]]};
    if(focus && face[focus]){const [a,z]=face[focus];b+=line(X(a[0]),Y(a[1]),X(z[0]),Y(z[1]),'highlight');}
    const zones=walls.east.zones_from_se_north_in,opening=zones.find(z=>z.id==='east-hall-open');
    b+=line(X(W),Y(H-opening.end_in),X(W),Y(H-opening.start_in),'open');
    const span=walls.east.exclusion_zones[0];
    b+=line(X(W),Y(H-span.s_from_se_start_in),X(W),Y(H-span.s_from_se_end_in),'dangerline');
    b+=txt(X(W)-6,Y(H-(span.s_from_se_start_in+span.s_from_se_end_in)/2),tx(l,'Subpanel','Subtablero','Щит'),'small','end');
    const marks=d.kitchen_devices.filter(v=>devNames[v.id]&&v.wall===focus);
    marks.forEach(v=>{
      let x,y;
      if(focus==='south'){x=W-v.station_in;y=H;}if(focus==='east'){x=W;y=H-v.station_in;}
      if(focus==='north'){x=W-v.station_in;y=0;}if(focus==='west'){x=W-N;y=A-v.station_in;}
      b+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="3" class="symbol"/>';
    });
    b+=txt(X(W/2),Y(H/2),tx(l,'KITCHEN','COCINA','КУХНЯ'),'room')+txt(X(W/2),Y(H)+17,tx(l,'SOUTH · sink wall','SUR · fregadero','ЮГ · мойка'),'tiny');
    b+=txt(309,26,'N','label')+line(309,35,309,64,'arrow')+'<path d="M304 42 L309 33 L314 42" class="arrow"/>';
    b+=txt(298,Y(H)-5,'SE','datum','end');
    return svg(324,280,tx(l,'Kitchen key plan, north up','Planta de ubicación, norte arriba','План кухни, север вверху'),b);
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
      const panelSide=v.id==='HD-1';const label=v.id==='GD-AIR-OR-SW'?'AIR':v.id==='DW-GD'?'DW/GD':v.id==='SW-ENTRY'?'LT':v.id.replace('-1','');
      body+=rect(x-4,y-4,8,8,'symbol')+txt(x+(panelSide?8:0),y+(panelSide?3:-9),label,'tag',panelSide?'start':'middle');
    });
    return svg(478,oy+H*S+37,title(l,w),body);
  }
  function schedule(d,l,wall) {
    const a=tx.bind(null,l),devs=d.kitchen_devices.filter(v=>v.wall===wall && devNames[v.id]);
    return '<table><thead><tr>'+[a('Device','Dispositivo','Точка'),a('Circuit','Circuito','Цепь'),a('Station','Distancia','Отсчёт'),a('Above finish','Sobre piso final','От чистого пола'),a('From subfloor','Del subpiso','От чернового пола')].map(t=>'<th>'+t+'</th>').join('')+'</tr></thead><tbody>'+devs.map(v=>'<tr><th scope="row">'+dname(l,v.id)+'</th><td>#'+[].concat(v.space).join(' / #')+'</td><td>'+num(v.station_in)+'″</td><td>'+num(v.aff_in)+'″</td><td>'+num(v.aff_in)+'″ + t</td></tr>').join('')+'</tbody></table>';
  }
  const API={tx,esc,num,wallNames,title,dname,txt,svg,rect,line,keyplan,elevation,schedule};
  if(typeof module!=='undefined'&&module.exports) module.exports=API; else root.KitchenDraw=API;
})(typeof window==='undefined'?globalThis:window);
