/* Kitchen electrical R14 Interactive Plan: the parts, their live drawings, controls and checks.
   Facts come from three places only, so the Interactive Plan never says something the other two plans do not:
   - the Guided Plan words, copied into #ke-guided by render-interactive.cjs (both languages);
   - goes.js: FIELD rows (each with its `ctl` numbers and Spanish words) and OWNER rows;
   - the plan snapshot #ke-issued (room geometry, cable sizes), or live plan data after a refresh.
   checks.js holds the limit checks. kelec-human-guide.js boots the page and calls render().
   One state object S holds every value the worker sets; the slider, the number box and the drag handle all
   write S.v[key] through set(), then refresh() redraws the drawing and the readouts. Nothing is preselected:
   a value exists only after the worker moves, types, drags or taps "Use the suggested spot". Prices typed in
   Equipment & Supplies live in S.price only and are gone on reload. */
(function(root){
  'use strict';
  const B=root.KitchenBuilder,G=root.KitchenGoes,C=root.KitchenChecks,PH=root.KitchenPhotos||{};
  const GUIDED=JSON.parse((document.getElementById('ke-guided')||{}).textContent||'{}');
  const inch=C.inch;
  const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const fin=Number.isFinite;

  /* ---------- Words the Interactive Plan adds (controls, buttons, tips). Everything else is Guided text. ---------- */
  const UI={
    en:{
      part:'Part',tabs:['Start','Subpanel (electrician only)','Fridge wall','South wall (sink)','West range wall','Kitchen lights','Before the walls close','Devices after close-in','Decisions and models'],
      soon:'coming next',
      subs:{'1.1':'1.1 Spaces & legend','1.2':'1.2 Cables & doorframe studs','1.3':'1.3 Conduits & feeder (elec.)','2.1':'2.1 Counter outlets','2.2':'2.2 Fridge outlet and runs','3.1':'3.1 Sink wall boxes','3.2':'3.2 Route & stud check','4.1':'4.1 Counter outlets','4.2':'4.2 Behind the range','4.3':'4.3 Range outlet and attic'},
      subNav:'Sections of this part',
      chips:'Tap a cable to follow it',showAll:'Show all cables',cableA:'cable A',cableB:'cable B',
      useStart:'Use suggested',notSet:'Not set',suggested:'suggested',
      along:{east:'From the SE corner',south:'From the SE corner',west:'From the step corner',north:'From the bare west wall studs'},
      upFloor:'Above the floor',overCounter:'Above the counter',runUp:'Height above the finished floor',
      fromCorner:'from the SE corner',fromStep:'north of the step',fromWestFace:'east of the bare west wall studs',aboveCounter:'above the counter',aboveFloor:'above the finished floor',fromSub:'from the bare subfloor',
      onCounter:c=>'on a '+inch(c)+' counter',
      rangeLimits:'Range and limits',whatSets:'What sets the limit',startAt:'Start at',who:'Who settles it',
      ok:'OK',out:'Out of range',unset:'Not set',
      counterCheck:'Counter check',usingSuggested:'Spots not set yet count at their suggested start.',
      quick:'Quick check',qWhat:'Spot',qRange:'Range',qNow:'Now',qMark:'Mark',
      boxSheet:'Box',close:'Close',faces:'Faces',joins:'Joins here',device:'Device',why:'Why here',height:'Height',distance:'Along the wall',
      ownerTitle:'Owner choice, open',ownerNote:'Noted on this screen; the owner decides.',sameWay:'Built now either way',other:'Something else: write it down',otherPh:'Write the other choice',
      steps:'Steps',equip:'Equipment & Supplies',checklist:'Field checklist',manuals:'Manuals',guided:'Open the Guided page',
      prices:'Prices you type stay on this screen.',item:'Item',qty:'Qty',price:'Price each',total:'Total',partTotal:'Part total',plan:'plan',placed:(a,b)=>a+' placed of '+b,
      appliance:'Appliance',cable:'Cable',volts:'120 V',amps:a=>a+' A',ownCircuit:'its own circuit',
      watch:'Watch out',photo:'Photo check: tape readable in the photo; requested, not required.',
      yes:'Yes',no:'No',
      floorQ:'Is the finished floor down yet?',floorNoTip:'Mark every box from the bare subfloor at plan height plus t.',floorYesTip:'Measure every height from the finished floor.',
      tQ:'Finished floor build-up t (measure a sample)',tHint:'about 3/4',counterQ:'How high is the counter?',counterHint:'36',inches:'inches',
      counterTip:c=>'Counter outlet heights now count from a '+inch(c)+' counter.',
      spots:'Spots you set on site',goPart:n=>'Part '+n,
      wallJump:'Tap a wall to open its part.',
      panelTap:'Tap a space for its cable and exit.',bottom:'Sides',top:'Top',allSpaces:'All spaces',
      space:'Space',breaker:'Breaker',exit:'Leaves by',serves:'Serves',inPart:'Part',
      clampQ:'Does your top snap-on plastic connector hold three Romex cables?',clampYes:'One top knockout holds CTR 2, RNG and HOOD together.',clampNo:'Use two top knockouts side by side with snap-on plastic connectors.',
      holesQ:'Cables in each top plate hole',holeNames:['The bundle (cable B, 6, 7)','9 to 12 (two per hole)','Lights (8)'],add:'Add one',remove:'Remove one',cables:'2-wire cables',
      split:'Circuit 2 splits in the panel',
      studQ:'Hole check for one stud',studDepth:'Stud depth',studHole:'Hole size',studEdge:'Hole edge to the stud face',studHint:['3 1/2','1','1 1/4'],
      atticQ:'Attic path for the bundle',diagonal:'The diagonal',alongJ:'Along the joists',
      atticTip:'Holes at mid-height, at least 2″ from top and bottom, never wider than a third of the joist depth, out of the bearing ends.',
      fixed:'Fixed on the plan',conduit:'Future range conduit',hood:'Hood box',
      closeCount:(a,b)=>a+'/'+b,setHere:'Set on this screen',
      valuesTitle:'Spots set on this screen',noValues:'No spots set yet on this screen.',
      devicesTap:'Tap a wall to see its boxes.',
      openChoice:'open',noted:'noted',
      checkPrefix:'',
      builder:'Builder Plan',guidedPlan:'Guided Plan',interactive:'Interactive Plan',pdf:'PDF',
      partHold:{fridge:'Panel strip on this wall: no box and no screw 13″ to 27 1/2″ from the SE corner, from 53″ up.',panel:'Electrician only — crew skips Part 1 (leaves 36″ labeled coils at the Subpanel bay on Parts 2 to 5). ' + G.FEEDER_HOLD},
      tipDefault:'Start at the suggested spot; move only if something is in the way.',
      e1High:'Too far from the corner: with South 1 the two must add up to 48″ or less.',
      refLow:'Keep the fridge outlet in the north half so it can be reached.',
      stripTip:'Panel strip: no box, no screw.',
      heightHigh:'Above the plan height: East and South outlets sit 6″ above the counter (42″ up); West 1 and West 2 stay in place on the range wall.',
      notedTip:'Noted on this screen; the owner decides. Nothing on the drawing changes.'
    },
    es:{
      part:'Parte',tabs:['Inicio','Subtablero (solo electricista)','Muro del refri','Muro sur (tarja)','Muro oeste de la estufa','Luces de la cocina','Antes de cerrar los muros','Dispositivos después de cerrar','Decisiones y modelos'],
      soon:'sigue después',
      subs:{'1.1':'1.1 Espacios y leyenda','1.2':'1.2 Cables y marco de puerta','1.3':'1.3 Tubos y alimentador','2.1':'2.1 Contactos de cubierta','2.2':'2.2 Contacto del refri y recorridos','3.1':'3.1 Cajas del muro de la tarja','3.2':'3.2 Ruta y revisión de poste','4.1':'4.1 Contactos de cubierta','4.2':'4.2 Detrás de la estufa','4.3':'4.3 Contacto de la estufa y ático'},
      subNav:'Secciones de esta parte',
      chips:'Toca un cable para seguirlo',showAll:'Ver todos los cables',cableA:'cable A',cableB:'cable B',
      useStart:'Usar sugerido',notSet:'Sin marcar',suggested:'sugerido',
      along:{east:'Desde la esquina SE',south:'Desde la esquina SE',west:'Desde el quiebre',north:'Desde los postes sin forrar del muro oeste'},
      upFloor:'Sobre el piso',overCounter:'Sobre la cubierta',runUp:'Altura sobre el piso terminado',
      fromCorner:'desde la esquina SE',fromStep:'al norte del quiebre',fromWestFace:'al este de los postes sin forrar del muro oeste',aboveCounter:'sobre la cubierta',aboveFloor:'sobre el piso terminado',fromSub:'desde el subpiso',
      onCounter:c=>'con una cubierta de '+inch(c),
      rangeLimits:'Rango y límites',whatSets:'Qué fija el límite',startAt:'Para empezar',who:'Quién lo decide',
      ok:'Bien',out:'Fuera de rango',unset:'Sin marcar',
      counterCheck:'Revisión de la cubierta',usingSuggested:'Los puntos sin marcar cuentan en su punto sugerido.',
      quick:'Revisión rápida',qWhat:'Punto',qRange:'Rango',qNow:'Ahora',qMark:'Marca',
      boxSheet:'Caja',close:'Cerrar',faces:'Posición',joins:'Qué se une aquí',device:'Dispositivo',why:'Por qué aquí',height:'Altura',distance:'A lo largo del muro',
      ownerTitle:'Decisión de la propietaria, pendiente',ownerNote:'Anotado en esta pantalla; decide la propietaria.',sameWay:'Se instala ahora en los dos casos',other:'Otra cosa: escríbela',otherPh:'Escribe la otra opción',
      steps:'Pasos',equip:'Equipo y suministros',checklist:'Lista de revisión en obra',manuals:'Manuales',guided:'Abrir la página del Plan guiado',
      prices:'Los precios que escribas se quedan en esta pantalla.',item:'Material',qty:'Cant.',price:'Precio c/u',total:'Total',partTotal:'Total de la parte',plan:'plano',placed:(a,b)=>a+' puestas de '+b,
      appliance:'Aparato',cable:'Cable',volts:'120 V',amps:a=>a+' A',ownCircuit:'su propio circuito',
      watch:'Cuidado',photo:'Foto: la cinta se lee en la foto; se pide, no es obligatoria.',
      yes:'Sí',no:'No',
      floorQ:'¿Ya está puesto el piso terminado?',floorNoTip:'Marca cada caja desde el subpiso a la altura del plano más t.',floorYesTip:'Mide cada altura desde el piso terminado.',
      tQ:'Espesor del piso terminado t (mide una muestra)',tHint:'aprox. 3/4',counterQ:'¿Qué tan alta es la cubierta?',counterHint:'36',inches:'pulgadas',
      counterTip:c=>'Las alturas de los contactos de cubierta cuentan ahora desde una cubierta de '+inch(c)+'.',
      spots:'Puntos que fijas en obra',goPart:n=>'Parte '+n,
      wallJump:'Toca un muro para abrir su parte.',
      panelTap:'Toca un espacio para ver su cable y su salida.',bottom:'Costados',top:'Arriba',allSpaces:'Todos los espacios',
      space:'Espacio',breaker:'Pastilla',exit:'Sale por',serves:'Alimenta',inPart:'Parte',
      clampQ:'¿Tu conector plástico a presión superior acepta tres cables Romex?',clampYes:'Una salida superior sujeta CTR 2, RNG y HOOD juntos.',clampNo:'Usa dos salidas superiores lado a lado con conectores plásticos a presión.',
      holesQ:'Cables en cada barreno de la solera superior',holeNames:['El paquete (cable B, 6, 7)','11 a 14 (dos por barreno)','Luces (8)'],add:'Agregar uno',remove:'Quitar uno',cables:'cables de 2 conductores',
      split:'El circuito 2 se divide en el subtablero',
      studQ:'Revisión del barreno en un montante',studDepth:'Ancho del montante',studHole:'Tamaño del barreno',studEdge:'Del borde del barreno a la cara del montante',studHint:['3 1/2','1','1 1/4'],
      atticQ:'Ruta del paquete en el ático',diagonal:'En diagonal',alongJ:'A lo largo de las viguetas',
      atticTip:'Barrenos a media altura, a 2″ mín. de arriba y abajo, nunca más de un tercio del peralte, fuera de los extremos de apoyo.',
      fixed:'Fijo en el plano',conduit:'Tubo para la estufa futura',hood:'Caja de la campana',
      closeCount:(a,b)=>a+'/'+b,setHere:'Marcado en esta pantalla',
      valuesTitle:'Puntos marcados en esta pantalla',noValues:'Todavía no hay puntos marcados en esta pantalla.',
      devicesTap:'Toca un muro para ver sus cajas.',
      openChoice:'pendiente',noted:'anotado',
      checkPrefix:'',
      builder:'Plano técnico',guidedPlan:'Plan guiado',interactive:'Plan interactivo',pdf:'PDF',
      partHold:{fridge:'Franja del subtablero en este muro: sin cajas ni tornillos de 13″ a 27 1/2″ desde la esquina SE, de 53″ para arriba.',panel:'Solo electricista — la cuadrilla salta la Parte 1 (deja rollos de 36″ rotulados en el hueco del subtablero en las Partes 2 a 5). Alimentador 80 A: EMT 1″ a la salida del costado sur por un barreno centrado de 1-3/8″ en el poste sur. Cables de abajo se quedan con conector.'},
      tipDefault:'Empieza en el punto sugerido; muévete solo si algo estorba.',
      e1High:'Muy lejos de la esquina: con Sur 1 los dos deben sumar 48″ o menos.',
      refLow:'Deja el contacto del refri en la mitad norte para que se alcance.',
      stripTip:'Franja del subtablero: sin cajas, sin tornillos.',
      heightHigh:'Arriba de la altura del plano: Este y Sur a 6″ sobre la cubierta (42″ de alto); Oeste 1 y Oeste 2 a 3 ½″ sobre ella (39 ½″ de alto).',
      notedTip:'Anotado en esta pantalla; decide la propietaria. El dibujo no cambia.'
    }
  };
  const S={lang:'en',step:0,sub:{},floorDown:null,t:null,counter:null,v:{},choice:{},note:{},price:{},qty:{},
    circuit:null,box:null,space:null,filter:null,last:null,tip:'',stud:{}};
  let checks={};
  try{checks=JSON.parse(sessionStorage.getItem('ke-r14-checks')||'{}');}catch(_){}
  let DATA=null,HOST=null,onStep=null;
  const L=()=>UI[S.lang]||UI.en;
  const Wd=id=>((GUIDED[S.lang]||GUIDED.en||{})[id])||{h1:'',intro:'',blocks:[],tables:[],notes:[]};
  const blk=(id,i)=>Wd(id).blocks[i]||{h:'',list:[],text:''};
  const lines=s=>String(s||'').split('\n').filter(Boolean);
  const noBox=s=>String(s).replace(/^☐\s*/,'');

  /* ---------- The parts, in the owner's order (Guided numbering, part 5 the lights pages to come). ---------- */
  const PARTS=[
    {id:'start',link:'g-go0-start'},
    {id:'panel',link:'g-go1-panel',subs:['1.1','1.2','1.3']},
    {id:'fridge',link:'g-go2-boxes',subs:['2.1','2.2'],circuits:['1','3']},
    {id:'south',link:'g-go3-plan',subs:['3.1','3.2'],circuits:['2A','4','5']},
    {id:'range',link:'g-go4-plan',subs:['4.1','4.2','4.3'],circuits:['2B','6','7']},
    {id:'lights',link:'g-go5-run'},
    {id:'close',link:'g-go6-check'},
    {id:'devices',link:'g-go7-devices'},
    {id:'decisions',link:'g-go8-models'}
  ];
  const ALIAS={orient:'start',datum:'start',subpanel:'panel',east:'fridge',boxes:'fridge',outlets:'fridge',sink:'south',west:'range',walk:'close',models:'decisions'};
  function find(value){
    const key=String(value==null?'':value).toLowerCase().trim();
    if(/^\d+$/.test(key)){const n=Number(key);return n>=0&&n<PARTS.length?n:-1;}
    return PARTS.findIndex(p=>p.id===(ALIAS[key]||key));
  }

  /* ---------- Controls: one per FIELD row value, limits from the row's ctl, the slider span from the room. ---------- */
  const row=id=>G.FIELD.find(r=>r.ctl&&(r.ctl.id===id||(r.ctl.boxes||[]).some(b=>b.id===id)));
  const ctlOf=id=>{const r=row(id);if(!r)return null;const c=r.ctl;return c.boxes?c.boxes.find(b=>b.id===id):c;};
  /* key -> slider: [field ctl id, lower limit, upper limit, suggested start, slider span from, to, kind] */
  function sliders(){
    const c=id=>ctlOf(id)||{};
    const r12=c('runs12'), home=G.EAST_COUNTER_HOME;
    return {
      counterH:{ctl:'counterH',min:c('counterH').min,max:c('counterH').max,start:c('counterH').start,lo:0,hi:24,kind:'over'},
      E1:{ctl:'E1',min:c('E1').min,max:c('E1').max,start:c('E1').start,lo:0,hi:54,kind:'along',wall:'east'},
      E2:{ctl:'E2',min:c('E2').min,max:c('E2').max,start:c('E2').start,lo:0,hi:54,kind:'along',wall:'east'},
      'REF-1':{ctl:'REF-1',min:c('REF-1').min,max:c('REF-1').max,start:c('REF-1').start,lo:54,hi:82,kind:'along',wall:'east'},
      'REF-1:h':{ctl:'REF-1',min:c('REF-1').hmin,max:c('REF-1').hmax,start:c('REF-1').hstart,lo:30,hi:69.75,kind:'up'},
      r1:{ctl:'runs12',...home,lo:12,hi:60,kind:'run',circuit:1},
      r2:{ctl:'runs12',min:r12.min,max:r12.max,start:r12.start2,lo:12,hi:60,kind:'run',circuit:3},
      S1:{ctl:'S1',min:c('S1').min,max:c('S1').max,start:c('S1').start,lo:0,hi:72,kind:'along',wall:'south'},
      S2:{ctl:'S2',min:c('S2').min,max:c('S2').max,start:c('S2').start,lo:0,hi:72,kind:'along',wall:'south'},
      'DW-GD':{ctl:'DW-GD',min:c('DW-GD').min,max:c('DW-GD').max,start:c('DW-GD').start,lo:75,hi:108,kind:'along',wall:'south'},
      'DW-GD:h':{ctl:'DW-GD',min:c('DW-GD').hmin,max:c('DW-GD').hmax,start:c('DW-GD').hstart,lo:6,hi:30,kind:'up'},
      row:{ctl:'row',min:c('row').min,max:c('row').max,start:c('row').start,lo:20,hi:40,kind:'run'},
      W1:{ctl:'W1',min:c('W1').min,max:c('W1').max,start:c('W1').start,lo:0,hi:18,kind:'along',wall:'west'},
      W2:{ctl:'W2',min:c('W2').min,max:c('W2').max,start:c('W2').start,lo:48,hi:66.25,kind:'along',wall:'west'},
      'RG-CAB':{ctl:'RG-CAB',min:c('RG-CAB').min,max:c('RG-CAB').max,start:c('RG-CAB').start,lo:48,hi:66.25,kind:'along',wall:'west'},
      'RG-CAB:h':{ctl:'RG-CAB',min:c('RG-CAB').hmin,max:c('RG-CAB').hmax,start:c('RG-CAB').hstart,lo:6,hi:30,kind:'up'},
      cutB:{ctl:'cutB',min:c('cutB').min,max:c('cutB').max,start:c('cutB').start,lo:20,hi:54,kind:'run'}
    };
  }
  let SL={};
  /* Suggested spots follow the plan data, so a live Refresh moves them; the limits stay with the FIELD rows. */
  function fromPlan(sl){
    const dev=id=>((DATA&&DATA.kitchen_devices)||[]).find(d=>d.id===id);
    for(const [k,s] of Object.entries(sl)){
      const id=k.split(':')[0],d=dev(id);if(!d)continue;
      if(k.indexOf(':h')>0&&fin(d.aff_in))s.start=d.aff_in;
      else if(s.kind==='along'&&fin(d.station_in))s.start=d.station_in;
    }
    return sl;
  }
  const isSet=k=>fin(S.v[k]);
  const eff=k=>isSet(k)?S.v[k]:(SL[k]?SL[k].start:NaN);
  const counterTop=()=>fin(S.counter)?S.counter:(DATA&&DATA.room_geometry_in&&DATA.room_geometry_in.counter_height_aff)||36;
  const subT=()=>S.floorDown===false&&fin(S.t)?S.t:null;
  const COUNTER_BOXES=['E1','E2','S1','S2','W1','W2'];
  /* West 1 and West 2 stay in place on the west range wall: schematic drawing height only, no height printed. */
  const WEST_BOXES=['W1','W2'];
  const overOf=id=>WEST_BOXES.includes(id)?7:eff('counterH');
  function boxH(id){
    if(WEST_BOXES.includes(id))return counterTop()+7;
    if(COUNTER_BOXES.includes(id))return counterTop()+overOf(id);
    if(id==='REF-1')return eff('REF-1:h');if(id==='DW-GD')return eff('DW-GD:h');if(id==='RG-CAB')return eff('RG-CAB:h');
    if(id==='HD-1')return 84.5;if(id==='FR')return fixedRow().up;return NaN;
  }
  function boxS(id){
    if(id==='HD-1')return 35.25;if(id==='FR')return fixedRow().at;return eff(id);
  }
  const fixedRow=()=>ctlOf('conduit')||{at:42,up:6};
  /* A slider value's check, as a checks.js result. */
  function check(k){
    const s=SL[k];if(!s)return null;const x=S.v[k];
    if(k==='counterH')return C.counterHeight({min:s.min,max:s.max,start:s.start,codeMax:(ctlOf('counterH')||{}).codeMax},x);
    if(k==='r1'||k==='r2'){const c=ctlOf('runs12');return C.run({min:s.min,max:s.max,start:s.start,clear:c.clear,strip:c.strip},x,isSet('row')?S.v.row:eff('row'));}
    if(k==='row'){const c=ctlOf('row');return C.row({min:s.min,max:s.max,start:s.start,clear:c.clear},x,[eff('r1'),eff('r2')]);}
    return C.range({min:s.min,max:s.max,start:s.start},x);
  }

  /* ---------- Small HTML helpers ---------- */
  const h=(tag,attrs,inner)=>'<'+tag+(attrs?' '+attrs:'')+'>'+(inner==null?'':inner)+'</'+tag+'>';
  /* Prose: one paragraph per sentence once a block runs long, so each block stays short on a phone. */
  function prose(text,cls,attrs){
    const t=String(text||'').trim();if(!t)return '';
    const words=t.split(/\s+/).length,commas=(t.match(/,/g)||[]).length;
    let parts=(words>24||commas>=4)?(t.match(/[^.!?]+[.!?]+(?:\s+|$)|[^.!?]+$/g)||[t]).map(x=>x.trim()).filter(Boolean):[t];
    parts=parts.reduce((a,x)=>a.concat(x.split(/\s+/).length>24?x.split(/(?<=[;:])\s+/):[x]),[]);
    return parts.map(p=>'<p'+(cls?' class="'+cls+'"':'')+(attrs?' '+attrs:'')+'>'+esc(p)+'</p>').join('');
  }
  /* List items, split at semicolons when an item runs long. */
  function items(list){
    const out=[];
    for(const raw of list||[]){
      const it=noBox(raw).replace(/\n/g,' ');
      const words=it.split(/\s+/).length,commas=(it.match(/,/g)||[]).length;
      if(words>24||commas>=4){
        const sent=x=>x.split(/\s+/).length>24?x.split(/(?<!\b\d\.)(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚ¿¡])/):[x];
        const parts=it.split(/;\s+/).reduce((a,x)=>a.concat(sent(x)),[]).map(x=>x.trim()).filter(Boolean);
        if(parts.length>1){parts.forEach(p=>out.push(p));continue;}
      }
      out.push(it);
    }
    return out;
  }
  /* "Photos: every wall, every box, the corner" reads as a short list: the head, then one line per item. */
  function commaSplit(x){
    const m=x.match(/^([^:]{2,30}):\s*(.+)$/);if(!m||(m[2].match(/,/g)||[]).length<3)return null;
    const out=[];let depth=0,cur='';
    for(const ch of m[2]){if(ch==='(')depth++;if(ch===')')depth--;if(ch===','&&!depth){out.push(cur.trim());cur='';}else cur+=ch;}
    out.push(cur.trim());
    const list=out.map(y=>y.replace(/^(and|y)\s+/,'').replace(/\.$/,'')),pairs=[];
    for(let i=0;i<list.length;i+=2)pairs.push(list.slice(i,i+2).join(', '));
    return {head:m[1],list:pairs};
  }
  const itemHtml=x=>{const c=commaSplit(x);return c?esc(c.head)+':<ul class="ke-sub">'+c.list.map(y=>'<li>'+esc(y)+'</li>').join('')+'</ul>':esc(x);};
  const ul=(list,attrs)=>list.length?'<ul class="ke-list"'+(attrs?' '+attrs:'')+'>'+items(list).map(x=>'<li>'+itemHtml(x)+'</li>').join('')+'</ul>':'';
  function ticks(list,prefix,attrs){
    return '<ul class="ke-ticks"'+(attrs?' '+attrs:'')+'>'+items(list).map((x,i)=>{const id=prefix+'-'+i;return '<li><label><input type="checkbox" data-tick="'+id+'"'+(checks[id]?' checked':'')+'> <span>'+itemHtml(x)+'</span></label></li>';}).join('')+'</ul>';
  }
  /* Collapsed sections fill in when opened: the page stays light, and screen readers and the AI helper see
     the open part's drawing and controls first. */
  let LAZY=[];
  const details=(summary,inner,attrs)=>inner?'<details class="ke-more" data-lazy="'+(LAZY.push(inner)-1)+'"'+(attrs?' '+attrs:'')+'><summary>'+esc(summary)+'</summary><div class="ke-more-body"></div></details>':'';
  function fillLazy(d){
    const body=d.querySelector(':scope > .ke-more-body'),n=d.dataset.lazy;
    if(!body||n==null||body.dataset.filled)return;
    body.innerHTML=LAZY[Number(n)]||'';body.dataset.filled='1';wire(body);refresh();
  }
  function tableHtml(t,cls){
    if(!t||!t.rows||!t.rows.length)return '';
    return '<div class="ke-table-wrap"><table class="'+(cls||'ke-table')+'"><thead><tr>'+t.head.map(x=>'<th scope="col">'+esc(x)+'</th>').join('')+'</tr></thead><tbody>'+
      t.rows.map(r=>'<tr>'+r.map((x,i)=>i?'<td>'+esc(x)+'</td>':'<th scope="row">'+esc(x)+'</th>').join('')+'</tr>').join('')+'</tbody></table></div>';
  }
  /* Cable jacket badge without the engineer shorthand: "Yellow 12/2". */
  function pill(n){
    const r=(DATA.planned_wire_routes||[]).find(x=>String(x.sp)===String(n).replace(/[AB]$/,''));
    if(!r)return '';
    const j=B.jacket(r,S.lang);
    return '<span class="u4-wire-pill wire-'+j.key+'" data-circuit="'+esc(String(n).replace(/[AB]$/,''))+'" data-jacket="'+j.key+'">'+esc(j.word+' '+r.wire_gauge_awg)+'</span>';
  }
  const amps=n=>{const r=(DATA.planned_wire_routes||[]).find(x=>String(x.sp)===String(n).replace(/[AB]$/,''));return r?r.breaker_amps:'';};
  const circuitName=n=>{const m=String(n).match(/^(\d+)([AB])?$/);return '#'+m[1]+(m[2]?' '+(m[2]==='A'?L().cableA:L().cableB):'');};

  /* ---------- Box names and Guided box words ---------- */
  const BOXITEM={E1:['g-go2-boxes',1,0],E2:['g-go2-boxes',1,1],'REF-1':['g-go2-boxes',1,2],S1:['g-go3-boxes',0,0],S2:['g-go3-boxes',0,1],'DW-GD':['g-go3-boxes',0,2],W1:['g-go4-counter',0,0],W2:['g-go4-counter',0,1],'RG-CAB':['g-go4-counter',1,0],'HD-1':['g-go4-counter',1,1],FR:['g-go4-counter',1,2]};
  const DEVROWS={E1:[0],E2:[1],'REF-1':[2],S1:[3],S2:[4],'DW-GD':[5,6],W1:[7],W2:[8],'RG-CAB':[9],'HD-1':[10],FR:[11]};
  const BOXCIRCUIT={E1:'1',E2:'1','REF-1':'3',S1:'2A',S2:'2A','DW-GD':'4 5',W1:'2B',W2:'2B','RG-CAB':'6','HD-1':'7',FR:''};
  const FALLBACK_NAMES={
    en:{E1:'East 1',E2:'East 2','REF-1':'Fridge outlet',S1:'South 1',S2:'South 2','DW-GD':'Under-sink 2-gang',W1:'West 1',W2:'West 2','RG-CAB':'Range outlet','HD-1':'Hood box',FR:'Future 240 V'},
    es:{E1:'Este 1',E2:'Este 2','REF-1':'Contacto del refri',S1:'Sur 1',S2:'Sur 2','DW-GD':'Caja doble bajo tarja',W1:'Oeste 1',W2:'Oeste 2','RG-CAB':'Contacto estufa','HD-1':'Caja campana',FR:'Caja futura 240 V'}
  };
  function boxItem(id){const p=(id==='W2'&&S.lang==='es')?['g-go4-counter',0,2]:BOXITEM[id];return p?(blk(p[0],p[1]).list[p[2]]||''):'';}
  function boxName(id){
    const raw=(lines(boxItem(id))[0]||'').split(/[,.:(]/)[0].trim();
    if(raw&&raw.length<=24)return raw;
    return ((FALLBACK_NAMES[S.lang]||FALLBACK_NAMES.en)[id])||raw;
  }

  /* ---------- Drawing frame: true proportion, one scale for x and y. ---------- */
  const PAPER={ink:'#1d2326',muted:'#5d686d',cab:'#e7ebe8',cabLine:'#9aa5a1',app:'#dfe8ec',open:'#1f5f7a',strip:'#f6dcd7',stripLine:'#a8281c',run:'#15766a',row:'#6c777c',ok:'rgba(47,107,63,0.45)',bad:'#a8281c',pipe:'#b35c00',handle:'#1f5f7a'};
  function frame(len,top,flip,K,m){
    m=m||{l:44,r:44,t:60,b:64};
    return {len,top,flip,K,m,W:m.l+len*K+m.r,H:m.t+top*K+m.b,X:s=>m.l+(flip?len-s:s)*K,Y:z=>m.t+(top-z)*K,
      sAt:x=>flip?len-(x-m.l)/K:(x-m.l)/K,zAt:y=>top-(y-m.t)/K};
  }
  const R=(x,y,w,hh,fill,stroke,extra)=>'<rect x="'+r1(x)+'" y="'+r1(y)+'" width="'+r1(w)+'" height="'+r1(hh)+'" fill="'+fill+'" stroke="'+(stroke||'none')+'"'+(extra||'')+'/>';
  const T=(x,y,s,cls,anchor,extra)=>'<text class="'+(cls||'ke-t')+'" x="'+r1(x)+'" y="'+r1(y)+'" text-anchor="'+(anchor||'middle')+'"'+(extra||'')+'>'+esc(s)+'</text>';
  const Ln=(x1,y1,x2,y2,stroke,extra)=>'<line x1="'+r1(x1)+'" y1="'+r1(y1)+'" x2="'+r1(x2)+'" y2="'+r1(y2)+'" stroke="'+stroke+'"'+(extra||'')+'/>';
  function r1(n){return Math.round(n*10)/10;}
  /* A rectangle between two wall stations and two heights. */
  function zrect(F,s0,s1,z0,z1,fill,stroke,extra){const xa=F.X(s0),xb=F.X(s1);return R(Math.min(xa,xb),F.Y(z1),Math.abs(xb-xa),F.Y(z0)-F.Y(z1),fill,stroke,extra);}
  /* An orthogonal cable path through wall points [s,z]. */
  function run(F,pts,circuit,label){
    const d=pts.map((p,i)=>(i?'L':'M')+r1(F.X(p[0]))+' '+r1(F.Y(p[1]))).join(' ');
    const sel=S.circuit,on=!sel||sel===circuit,isSel=sel===circuit;
    let s='<g class="ke-run u4-svg-clickable'+(isSel?' is-sel':'')+'" data-run="'+circuit+'" role="button" tabindex="0" aria-label="'+esc(circuitName(circuit))+'" opacity="'+(on?1:0.25)+'">'+
      '<path d="'+d+'" fill="none" stroke="transparent" stroke-width="14"/>'+
      '<path d="'+d+'" fill="none" stroke="'+PAPER.run+'" stroke-width="'+(isSel?4.5:2.6)+'"'+(isSel?' stroke-dasharray="10 5"':'')+'/>';
    if(label){const p=label;s+='<circle cx="'+r1(F.X(p[0]))+'" cy="'+r1(F.Y(p[1]))+'" r="11" fill="#ffffff" stroke="'+PAPER.run+'" stroke-width="1.6"/>'+T(F.X(p[0]),F.Y(p[1])+5,String(circuit),'ke-t ke-num');}
    return s+'</g>';
  }
  /* A box symbol: sideways (counter outlets), upright, or a 2-gang square. */
  function box(F,id,label,shape,labelAt){
    const s=boxS(id),z=boxH(id);if(!fin(s)||!fin(z))return '';
    const set=isFixedBox(id)||isBoxSet(id);
    const w=shape==='side'?4:shape==='two'?4:2.25,hh=shape==='side'?2.25:shape==='two'?4:4;
    const x=F.X(s)-w*F.K/2,y=F.Y(z)-hh*F.K/2;
    const circ=BOXCIRCUIT[id]||'',onC=!S.circuit||circ.split(' ').includes(S.circuit);
    const ring=S.circuit&&onC?'<circle cx="'+r1(F.X(s))+'" cy="'+r1(F.Y(z))+'" r="'+r1(Math.max(w,hh)*F.K*0.9)+'" fill="none" stroke="'+PAPER.run+'" stroke-width="2.4" stroke-dasharray="6 3"/>':'';
    const sel=S.box===id?'<rect x="'+r1(x-6)+'" y="'+r1(y-6)+'" width="'+r1(w*F.K+12)+'" height="'+r1(hh*F.K+12)+'" fill="none" stroke="#1f5f7a" stroke-width="2.4"/>':'';
    const lab=labelAt||[0,-1];
    /* A wider invisible hit area so a thumb can tap the box. */
    const hit='<rect x="'+r1(x-14)+'" y="'+r1(y-14)+'" width="'+r1(w*F.K+28)+'" height="'+r1(hh*F.K+28)+'" fill="transparent"/>';
    return '<g class="ke-box u4-svg-clickable" data-box="'+id+'" role="button" tabindex="0" aria-label="'+esc(label)+'" opacity="'+(onC?1:0.35)+'">'+hit+ring+sel+
      '<rect x="'+r1(x)+'" y="'+r1(y)+'" width="'+r1(w*F.K)+'" height="'+r1(hh*F.K)+'" fill="'+(set?PAPER.ink:'#ffffff')+'" stroke="'+PAPER.ink+'" stroke-width="2"'+(set?'':' stroke-dasharray="4 3"')+'/>'+
      T(F.X(s)+lab[0],lab[1]<0?y-8:y+hh*F.K+18,label,'ke-t ke-boxlab')+'</g>';
  }
  const isFixedBox=id=>id==='HD-1'||id==='FR';
  function isBoxSet(id){
    if(WEST_BOXES.includes(id))return isSet(id);
    if(COUNTER_BOXES.includes(id))return isSet(id)&&isSet('counterH');
    if(id==='REF-1')return isSet('REF-1')&&isSet('REF-1:h');if(id==='DW-GD')return isSet('DW-GD')&&isSet('DW-GD:h');
    if(id==='RG-CAB')return isSet('RG-CAB')&&isSet('RG-CAB:h');return false;
  }
  /* Coverage bands (24″ each side) and red gaps on a counter line. pieces: [{from,to}], outlets [{at}] in wall stations. */
  function bands(F,z,outlets,pieces){
    let s='';const y=F.Y(z)-F.K*1.6,hh=F.K*1.6;
    for(const pc of pieces){
      const res=C.coverage(pc,outlets.map((o,i)=>({name:o.name||String(i),at:o.at})));
      for(const o of outlets){if(!fin(o.at))continue;const a=Math.max(pc.from,o.at-C.COVER),b=Math.min(pc.to,o.at+C.COVER);if(b>a)s+=zrect(F,a,b,z,z+1.6,PAPER.ok,'none');}
      for(const g of res.v.gaps)s+=zrect(F,g.from,g.to,z,z+1.6,PAPER.bad,'none',' class="ke-gap"');
    }
    return s;
  }
  function datums(F,left,right){return T(F.m.l-30,26,left,'ke-t datum','start')+T(F.W-F.m.r+30,26,right,'ke-t datum','end');}
  function svgOpen(F,label,cls){return '<svg class="ke-svg '+(cls||'')+'" viewBox="0 0 '+r1(F.W)+' '+r1(F.H)+'" role="img" aria-label="'+esc(label)+'" preserveAspectRatio="xMidYMid meet">';}
  /* Drag handles live in their own group, so a redraw never removes the handle being dragged. */
  function handleShort(key){
    const es=S.lang==='es';
    const M={
      E1:es?'Este 1':'East 1',E2:es?'Este 2':'East 2','REF-1':es?'Refri':'Fridge','REF-1:h':es?'Alt. refri':'Fridge H',
      S1:es?'Sur 1':'South 1',S2:es?'Sur 2':'South 2','DW-GD':es?'Bajo tarja':'Under-sink','DW-GD:h':es?'Alt. tarja':'2-gang H',
      W1:es?'Oeste 1':'West 1',W2:es?'Oeste 2':'West 2','RG-CAB':es?'Estufa':'Range','RG-CAB:h':es?'Alt. estufa':'Range H',
      counterH:es?'Alt. cajas':'Boxes H',r1:es?'Ruta 1':'#1 Home',r2:es?'Ruta 3':'#3 Fridge',row:es?'Ruta 30″':'30″ row',cutB:es?'Cruce 2B':'2B cut'
    };
    return M[key]||'';
  }
  function handleXY(F,key,x,y,glyph){
    const set=isSet(key),tag=handleShort(key);
    return '<g class="ke-handle u4-drag-move" data-key="'+key+'" data-value="'+(isSet(key)?S.v[key]:'')+'" role="slider" tabindex="0" aria-label="'+esc(quickName(key)+' · '+sliderLabel(key))+'" aria-valuemin="'+SL[key].lo+'" aria-valuemax="'+SL[key].hi+'" aria-valuenow="'+(isSet(key)?S.v[key]:SL[key].start)+'" transform="translate('+r1(x)+' '+r1(y)+')">'+
      '<circle r="16" fill="'+(set?PAPER.handle:'#ffffff')+'" stroke="'+PAPER.handle+'" stroke-width="2.4"'+(set?'':' stroke-dasharray="5 3"')+'/>'+
      '<text class="ke-t ke-glyph" y="6" text-anchor="middle" fill="'+(set?'#ffffff':PAPER.handle)+'">'+glyph+'</text></g>'+
      (tag?'<text class="ke-t ke-hlabel" data-hlabel="'+key+'" x="'+r1(x)+'" y="'+r1(y+28)+'" text-anchor="middle" style="font-size:10.5px;fill:#374246;pointer-events:none">'+esc(tag)+'</text>':'');
  }

  /* ---------- East wall (part 2): face on, north on the left, the SE corner on the right. ---------- */
  function eastArt(F){
    const g=DATA.room_geometry_in.walls.east,ct=counterTop();
    const z=(id)=>(g.zones_from_se_north_in||[]).find(x=>x.id===id)||{};
    const strip=(g.exclusion_zones||[])[0]||{s_from_se_start_in:13,s_from_se_end_in:27.5,aff_bottom_in:53,aff_top_in:77};
    const bay=(DATA.subpanel_dining&&DATA.subpanel_dining.kitchen_backside_station_from_se_model_in)||20.25;
    let s=R(F.m.l,F.Y(0),F.len*F.K,2,PAPER.ink,'none');
    s+=zrect(F,0,36,0,ct,PAPER.cab,PAPER.cabLine)+zrect(F,36,54,0,ct,PAPER.cab,PAPER.cabLine);
    const fr=z('app-fridge');s+=zrect(F,fr.start_in||54,fr.end_in||82,0,fr.height_in||69.875,PAPER.app,PAPER.cabLine)+T(F.X(((fr.start_in||54)+(fr.end_in||82))/2),F.Y(62),S.lang==='es'?'Espacio del refri':'Fridge space','ke-t ke-small');
    const op=z('east-hall-open');if(op.start_in!=null)s+=zrect(F,op.start_in,op.end_in,0,F.top-2,'none',PAPER.open,' stroke-dasharray="8 5"')+T(F.X((op.start_in+op.end_in)/2),F.Y(F.top/2),S.lang==='es'?'Vano al pasillo':'Hall opening','ke-t ke-small');
    s+=Ln(F.X(0),F.Y(ct),F.X(54),F.Y(ct),PAPER.ink,' stroke-width="2.4"');
    s+=zrect(F,strip.s_from_se_start_in,strip.s_from_se_end_in,strip.aff_bottom_in,strip.aff_top_in,PAPER.strip,PAPER.stripLine,' stroke-dasharray="6 3"');
    s+=T(F.X((strip.s_from_se_start_in+strip.s_from_se_end_in)/2),F.Y(strip.aff_top_in)-10,S.lang==='es'?'Franja del subtablero':'Panel strip','ke-t ke-small ke-bad');
    /* The drilled row (part 3) runs from the south-side panel knockouts (13 in) down to 30 in and south to the SE corner. */
    const rz=eff('row');
    s+=Ln(F.X(13),F.Y(55),F.X(6),F.Y(55),PAPER.row,' stroke-width="2" stroke-dasharray="7 4"')+Ln(F.X(6),F.Y(55),F.X(6),F.Y(rz),PAPER.row,' stroke-width="2" stroke-dasharray="7 4"')+Ln(F.X(6),F.Y(rz),F.X(0),F.Y(rz),PAPER.row,' stroke-width="2" stroke-dasharray="7 4"');
    s+=R(F.X(52),F.Y(rz)-11,F.X(31)-F.X(52),18,'#ffffff','none',' opacity="0.92" rx="3"');
    s+=T(F.X(31.5),F.Y(rz)+4,(S.lang==='es'?'Ruta ':'Row ')+inch(rz)+' · 2A, 4, 5','ke-t ke-small','end');
    const a=eff('r1'),b=eff('r2'),e1=eff('E1'),e2=eff('E2'),rf=eff('REF-1'),h1=boxH('E1'),hr=boxH('REF-1');
    s+=run(F,G.eastCounterPath(strip,e1,h1,a),'1',[e1,a]);
    s+=run(F,[[e1,h1],[e2,h1]],'1',[(e1+e2)/2,h1]);
    s+=T(F.X(36),F.Y(a)-4,(S.lang==='es'?'#1 recorrido · ':'#1 home run · ')+inch(a),'ke-t ke-small','end');
    s+=T(F.X(32),F.Y(55),S.lang==='es'?'#1 y #3 · salidas norte (izq.)':'#1 + #3 · north exits (left)','ke-t ke-small','end');
    s+=run(F,[[27.5,56],[29.5,56],[29.5,b],[rf,b],[rf,hr]],'3',[(29.5+rf)/2+6,b]);
    s+=bands(F,ct,[{at:e1},{at:e2},{at:-eff('S1')}],[{from:0,to:54}]);
    s+=box(F,'E1',boxName('E1'),'side',[0,1])+box(F,'E2',boxName('E2'),'side')+box(F,'REF-1',boxName('REF-1'),'up');
    s+=T(F.X(0),F.Y(0)+112,'SE 0″','ke-t ke-small','end')+T(F.X(54),F.Y(0)+112,'54″','ke-t ke-small');
    return s+datums(F,S.lang==='es'?'← NORTE (desde cocina: norte = izq.)':'← NORTH (from kitchen: north = left)',S.lang==='es'?'SUR →':'SOUTH →');
  }
  /* Handles sit off the wall face so they never cover a box or a label: the ↔ handles on a rail under the floor
     line, one under each box; the ↕ handles in the right margin, each in its own column, level with its line. */
  const railY=F=>F.Y(0)+34;
  const colX=(F,i)=>F.m.l+F.len*F.K+28+i*36;
  function rail(F,keys,second){
    let s=Ln(F.m.l,railY(F),F.m.l+F.len*F.K,railY(F),PAPER.muted,' stroke-width="1.2" stroke-dasharray="2 4"');
    for(const k of keys)s+=handleXY(F,k,F.X(eff(k)),railY(F),'↔');
    for(const k of second||[])s+=Ln(F.X(eff(k)),railY(F),F.X(eff(k)),railY(F)+36,PAPER.muted,' stroke-width="1.2" stroke-dasharray="2 4"')+handleXY(F,k,F.X(eff(k)),railY(F)+36,'↔');
    return s;
  }
  function column(F,list){
    let s='';
    list.forEach(([k,z],i)=>{const x=colX(F,i),y=F.Y(z);s+=Ln(F.m.l+F.len*F.K,y,x,y,PAPER.muted,' stroke-width="1.2" stroke-dasharray="2 4"')+handleXY(F,k,x,y,'↕');});
    return s;
  }
  function eastHandles(F){
    const ct=counterTop();
    return rail(F,['E1','E2'],['REF-1'])+column(F,[['counterH',ct+eff('counterH')],['REF-1:h',eff('REF-1:h')],['r1',eff('r1')],['r2',eff('r2')]]);
  }
  /* ---------- South wall (part 3): face on, east on the left, the SE corner on the left. ---------- */
  function southArt(F){
    const g=DATA.room_geometry_in.walls.south,ct=counterTop();
    const z=id=>(g.zones_from_se_west_in||[]).find(x=>x.id===id)||{};
    const f=id=>(g.wall_features_from_se_west_in||[]).find(x=>x.id===id)||{};
    let s=R(F.m.l,F.Y(0),F.len*F.K,2,PAPER.ink,'none');
    for(const id of ['cab-s-corner','cab-s-trash','cab-s-sink','cab-s-filler']){const q=z(id);if(q.start_in!=null)s+=zrect(F,q.start_in,q.end_in,0,ct,PAPER.cab,PAPER.cabLine);}
    const dw=z('cab-s-dw');if(dw.start_in!=null)s+=zrect(F,dw.start_in,dw.end_in,0,ct-1.5,PAPER.app,PAPER.cabLine)+T(F.X((dw.start_in+dw.end_in)/2),F.Y(22),S.lang==='es'?'Lavavajillas':'Dishwasher','ke-t ke-small');
    s+=Ln(F.X(0),F.Y(ct),F.X(108),F.Y(ct),PAPER.ink,' stroke-width="2.4"');
    const w=f('south-window');if(w.start_in!=null)s+=zrect(F,w.start_in,w.end_in,w.sill_aff_in,w.head_aff_in,'#eef5f8',PAPER.open)+T(F.X((w.start_in+w.end_in)/2),F.Y(w.head_aff_in)+22,S.lang==='es'?'Ventana':'Window','ke-t ke-small');
    const d=f('rear-door');if(d.start_in!=null)s+=zrect(F,d.start_in,d.end_in,0,d.height_aff_in,'none',PAPER.open,' stroke-dasharray="8 5"')+T(F.X((d.start_in+d.end_in)/2),F.Y(d.height_aff_in/2),S.lang==='es'?'Puerta trasera':'Rear door','ke-t ke-small');
    const ps=f('pie-safe-niche');if(ps.photo_scaled_start_in!=null)s+=zrect(F,ps.photo_scaled_start_in,ps.photo_scaled_end_in,ct,ps.aff_top_photo_in,'none',PAPER.cabLine,' stroke-dasharray="3 3"')+T(F.X((ps.photo_scaled_start_in+ps.photo_scaled_end_in)/2),F.Y(ps.aff_top_photo_in)-8,S.lang==='es'?'Muro nuevo sobre la alacena':'New cover wall','ke-t ke-small');
    const p=f('foam-pipe');if(p.station_in!=null){
      s+=Ln(F.X(p.station_in),F.Y(p.run_end_in||72),F.X(p.station_in),F.Y(p.run_aff_in||22),PAPER.pipe,' stroke-width="3" stroke-dasharray="9 5"');
      s+=Ln(F.X(p.station_in),F.Y(p.run_aff_in||22),F.X(p.run_end_in||72),F.Y(p.run_aff_in||22),PAPER.pipe,' stroke-width="2.4" stroke-dasharray="7 5" opacity="0.7"');
      s+=R(F.X(1.5),F.Y(65),146,20,'#fff8f2',PAPER.pipe,' rx="4" stroke-width="1"');
      s+=T(F.X(p.station_in)-4,F.Y(60),S.lang==='es'?'Tubo ~20″: identifícalo':'Pipe ~20″: identify first','ke-t ke-small ke-pipe','end');
    }
    /* Sink centre from the plan data: follows the cabinet order (owner, 2026-12-15/16), confirm when the cabinets are set. */
    const scx=(z('cab-s-sink').center_in)||91.5;
    s+=Ln(F.X(scx),F.Y(ct)-4,F.X(scx),F.Y(ct)+10,PAPER.muted,' stroke-width="2"')+T(F.X(scx),F.Y(ct)-10,(S.lang==='es'?'Tarja ':'Sink ')+inch(scx)+(S.lang==='es'?' (pedido)':' (per order)'),'ke-t ke-small');
    /* Cable A, 4 and 5 on one level row from the corner; A rises to South 1 then South 2, 4 and 5 drop into the under-sink box. */
    const rz=eff('row'),s1=eff('S1'),s2=eff('S2'),dg=eff('DW-GD'),hc=boxH('S1'),hd=boxH('DW-GD');
    s+=run(F,[[0,rz+0.75],[s1,rz+0.75],[s1,hc]],'2A',[8,rz+0.75]);
    s+=run(F,[[s1,rz+0.75],[s2,rz+0.75],[s2,hc]],'2A');
    s+=run(F,[[0,rz],[dg-1,rz],[dg-1,hd]],'4',[18,rz-4]);
    s+=run(F,[[0,rz-0.75],[dg+1,rz-0.75],[dg+1,hd]],'5',[28,rz-6]);
    const sk0=z('cab-s-sink').start_in||75;/* the counter run ends at the sink base (follows the cabinet order) */
    s+=bands(F,ct,[{at:s1},{at:s2},{at:-eff('E1')}],[{from:0,to:sk0}]);
    s+=box(F,'S1',boxName('S1'),'side')+box(F,'S2',boxName('S2'),'side')+box(F,'DW-GD',boxName('DW-GD'),'two',[0,1]);
    s+=T(F.X(0),F.Y(0)+112,'SE 0″','ke-t ke-small','start')+T(F.X(sk0),F.Y(0)+112,inch(sk0),'ke-t ke-small');
    return s+datums(F,'← E','W →');
  }
  function southHandles(F){
    const ct=counterTop();
    return rail(F,['S1','S2'],['DW-GD'])+column(F,[['counterH',ct+eff('counterH')],['DW-GD:h',eff('DW-GD:h')],['row',eff('row')]]);
  }
  /* ---------- West range wall (part 4): face on, the south step on the left. ---------- */
  function westArt(F){
    const g=DATA.room_geometry_in.walls.west,ct=counterTop(),hc=g.hood_and_chase||{center_from_south_step_in:33,hood_bottom_target_aff_in:[67,68],hood_canopy_top_at_67_5_aff_in:82};
    const z=id=>(g.zones_from_south_step_north_in||[]).find(x=>x.id===id)||{};
    let s=R(F.m.l,F.Y(0),F.len*F.K,2,PAPER.ink,'none');
    const lb=z('cab-w-left'),rg=z('app-range'),rb=z('cab-w-right');
    s+=zrect(F,lb.start_in||0,lb.end_in||18,0,ct,PAPER.cab,PAPER.cabLine)+zrect(F,rb.start_in||48,g.range_run_length_in||66.25,0,ct,PAPER.cab,PAPER.cabLine);
    s+=zrect(F,rg.start_in||18,rg.end_in||48,0,ct,PAPER.app,PAPER.cabLine)+T(F.X(((rg.start_in||18)+(rg.end_in||48))/2),F.Y(ct/2)+4,S.lang==='es'?'Estufa':'Range','ke-t ke-small');
    s+=Ln(F.X(0),F.Y(ct),F.X(18),F.Y(ct),PAPER.ink,' stroke-width="2.4"')+Ln(F.X(48),F.Y(ct),F.X(F.len),F.Y(ct),PAPER.ink,' stroke-width="2.4"');
    const hb=(hc.hood_bottom_target_aff_in||[67,68]),hcx=hc.center_from_south_step_in||33;
    s+=zrect(F,hcx-15,hcx+15,(hb[0]+hb[1])/2,hc.hood_canopy_top_at_67_5_aff_in||82,'#f2f4f3',PAPER.cabLine)+T(F.X(hcx),F.Y(70),S.lang==='es'?'Campana':'Hood','ke-t ke-small');
    s+=Ln(F.X(0),F.Y(68),F.X(F.len),F.Y(68),PAPER.muted,' stroke-width="1.4" stroke-dasharray="3 4"');
    const fx=fixedRow();
    s+=Ln(F.X(fx.at),F.Y(F.top),F.X(fx.at),F.Y(fx.up+2),PAPER.muted,' stroke-width="4" stroke-dasharray="2 3"');
    s+=R(F.X(19.5),F.Y(58),130,20,'#ffffff',PAPER.cabLine,' rx="4" opacity="0.92"');
    s+=T(F.X(fx.at)-5,F.Y(54),S.lang==='es'?'Tubo vacío (240 V)':'Empty 1″ conduit','ke-t ke-small','end');
    /* Cable B, 6 and 7 drop from the attic: B into West 1 then level behind the range to West 2; 6 into the range outlet in the right base; 7 to the hood box. */
    const w1=eff('W1'),w2=eff('W2'),cb=eff('cutB'),hw=boxH('W1'),cab=eff('RG-CAB'),hcab=boxH('RG-CAB');
    s+=run(F,[[w1,F.top],[w1,hw]],'2B',[w1+4,F.top-8]);
    s+=run(F,[[w1+1,hw],[w1+1,cb],[w2-1,cb],[w2-1,hw]],'2B');
    s+=run(F,[[cab,F.top],[cab,hcab]],'6',[cab-4,F.top-8]);
    s+=run(F,[[35.25,F.top],[35.25,84.5]],'7',[35.25,F.top-3]);
    s+=bands(F,ct,[{at:w1},{at:w2}],[{from:0,to:18},{from:48,to:F.len}]);
    s+=box(F,'W1',boxName('W1'),'side')+box(F,'W2',boxName('W2'),'side')+box(F,'RG-CAB',boxName('RG-CAB'),'up',[26,1])+box(F,'HD-1',boxName('HD-1'),'side',[-54,1])+box(F,'FR',boxName('FR'),'up',[-58,-1]);
    s+=T(F.X(0),F.Y(0)+112,(S.lang==='es'?'Quiebre ':'Step ')+'0″','ke-t ke-small','start');
    return s+datums(F,'← S','N →');
  }
  function westHandles(F){
    return rail(F,['W1','W2'],['RG-CAB'])+column(F,[['cutB',eff('cutB')],['RG-CAB:h',eff('RG-CAB:h')]]);
  }
  /* ---------- Plan view of the kitchen (parts 0, 6, 7): north up, the east wall on the right. ---------- */
  function planArt(F,mode){
    const P=(w,n)=>[F.m.l+(147-w)*F.K,F.m.t+(126.25-n)*F.K];
    const seg=(a,b,extra)=>{const p=P(a[0],a[1]),q=P(b[0],b[1]);return Ln(p[0],p[1],q[0],q[1],PAPER.ink,' stroke-width="'+(extra||5)+'" stroke-linecap="square"');};
    const box2=(w0,n0,w1,n1,fill)=>{const p=P(w1,n1),q=P(w0,n0);return R(p[0],p[1],q[0]-p[0],q[1]-p[1],fill,PAPER.cabLine);};
    let s='';
    s+=box2(0,0,24,54,PAPER.cab)+box2(0,54,30,82,PAPER.app)+box2(0,0,108,24,PAPER.cab)+box2(91.5,59.75,115.5,126.25,PAPER.cab)+box2(91.5,77.75,115.5,107.75,PAPER.app);
    s+=seg([0,0],[0,96.5])+seg([0,126],[0,126.25])+seg([0,0],[116.375,0])+seg([142.25,0],[147,0])+seg([147,0],[147,59.75])+seg([147,59.75],[115.5,59.75])+seg([115.5,59.75],[115.5,126.25])+seg([115.5,126.25],[0,126.25]);
    const wn=P(72.875,0),wx=P(106.6875,0);s+=Ln(wn[0],wn[1],wx[0],wx[1],'#ffffff',' stroke-width="2"');
    const pn=P(-1,13),px=P(-7,27.5);s+=R(pn[0],pn[1]-(pn[1]-px[1]),px[0]-pn[0],pn[1]-px[1],PAPER.strip,PAPER.stripLine);
    const lab=(w,n,txt,go,anchor)=>{const p=P(w,n);return '<g class="ke-jump u4-svg-clickable" data-goto="'+go+'" role="button" tabindex="0" aria-label="'+esc(txt)+'">'+T(p[0],p[1],txt,'ke-t ke-jumplab',anchor||'middle')+'</g>';};
    const n=(i)=>L().part+' '+i;
    s+=lab(36,40,n(2),2)+lab(54,12,n(3),3)+lab(100,92,n(4),4)+lab(-9,33,n(1),1,'start');
    const se=P(0,0);s+=T(se[0]-6,se[1]+26,'SE 0″','ke-t ke-small','end');
    s+=T(F.m.l+147*F.K/2,F.m.t-22,S.lang==='es'?'Norte ↑':'North ↑','ke-t ke-small');
    if(mode==='close'){
      const c=closeCounts();
      const put=(w,nn,k)=>{if(!c[k])return '';const p=P(w,nn);return T(p[0],p[1],L().closeCount(c[k][0],c[k][1]),'ke-t ke-small ke-count');};
      s+=put(36,60,1)+put(54,30,2)+put(100,70,3)+put(60,110,4);
    }
    return s;
  }
  /* ---------- Subpanel front & back (electrician only) (part 1) ---------- */
  const PANEL={x0:130,y0:96,w:145,hh:240};
  const BOTTOM=['1','2','3','4','5'],TOP=['2','6','7','8','9','10','11','12','13','14','15','16','17','18','19','20'];
  function esPanelSvg(raw){
    const map=[
      ['Front of Dining Subpanel from dining room: SOUTH left (80 A feeder high, 2A/4/5 lower), NORTH right (3 and 1 lower), top spare conduits C (optional) and B plus HVAC, 8 Lights, 11 to 14 and 2B/6/7, existing bottom cables stay; Conduits A and D not installed.','Frente del subtablero desde el comedor: SUR izq. (alimentador 80 A arriba, 2A/4/5 abajo), NORTE der. (3 y 1 abajo), arriba tubos de reserva C (opcional) y B más HVAC, 8 Luces, 11 a 14 y 2B/6/7; los cables de abajo se quedan; los tubos A y D no se instalan.'],
      ['Back of Dining Subpanel seen from the kitchen: NORTH on the left (3 and 1 lower), SOUTH on the right (80 A feeder high, 2A/4/5 lower), mirrored top: 2B/6/7, 11 to 14, 8 Lights, spare conduits B and C (optional) and HVAC; Conduits A and D not installed; flanking doorframe studs and recessed blocking, existing bottom cables stay.','Espalda del subtablero vista desde la cocina: NORTE a la izq. (3 y 1 abajo), SUR a la der. (alimentador 80 A arriba, 2A/4/5 abajo), arriba en espejo: 2B/6/7, 11 a 14, 8 Luces, tubos de reserva B y C (opcional) y HVAC; los tubos A y D no se instalan; postes del marco, bloque hundido y cables de abajo se quedan.'],
      ['Subpanel from the dining room: 80 A feeder enters the SOUTH (left) side; spare conduits B (future range) and C (optional) and the light cable 8 leave the top; circuits 11 to 14 leave the top north half as four cables, two per top-plate hole; Conduits A and D are not installed.','Subtablero desde el comedor: el alimentador 80 A entra por el costado SUR (izq.); los tubos de reserva B (estufa futura) y C (opcional) y el cable de luz 8 salen por arriba; los circuitos 11 a 14 salen arriba en la mitad norte como cuatro cables, dos por barreno; los tubos A y D no se instalan.'],
      ['South KO, 1-3/8″ bore','Salida sur, barreno 1-3/8″'],
      ['C · 1-1/4″ EMT · optional','C · EMT 1-1/4″ · opcional'],
      ['11–14 · 4 cables, 2 holes','11–14 · 4 cables, 2 barrenos'],
      ['11–14 · 4 × 12/2','11–14 · 4 × 12/2'],
      ['2 per hole, to','2 por barreno, a'],
      ['their attic boxes','sus cajas del ático'],
      ['LT: room lights','LT: luces de cuartos'],
      ['spliced now','empalmadas ya'],
      ['Conduits A and D: not installed','Tubos A y D: no se instalan'],
      ['One or two spare conduits (B, C): not yet decided','Uno o dos tubos de reserva (B, C): aún sin decidir'],
      ['FRONT · from dining room','FRENTE · desde el comedor'],
      ['BACK · seen from kitchen','ESPALDA · visto desde la cocina'],
      ['(from the kitchen: north = left)','(desde la cocina: norte = izq.)'],
      ['Dining Subpanel','Subtablero'],
      ['Subpanel BACK','Espalda tablero'],
      ['Doorframe studs','Postes del marco'],
      ['(not structural)','(no estructurales)'],
      ['Recessed blocking:','Bloque hundido:'],
      ['Recessed blocking','Bloque hundido'],
      ['holds panel','sostiene tablero'],
      ['1-1/4″+ behind','1-1/4″+ atrás'],
      ['stud faces (never','de postes (nunca'],
      ['on stud face);','en cara); placa'],
      ['plate if closer','si más cerca'],
      ['No rear KO','Sin paso atrás'],
      ['No rear entry','Sin paso atrás'],
      ['SOUTH (left)','SUR (izq.)'],
      ['NORTH (right)','NORTE (der.)'],
      ['NORTH (left)','NORTE (izq.)'],
      ['SOUTH (right)','SUR (der.)'],
      ['SOUTH · left','SUR · izq.'],
      ['NORTH · right','NORTE · der.'],
      ['80 A feeder · 1″ EMT','Alim. 80 A · EMT 1″'],
      ['80 A feeder','Alim. 80 A'],
      ['1″ EMT (south)','EMT 1″ (sur)'],
      ['High, south ext. wall','Alto, muro ext. sur'],
      ['B · 1-1/4″ EMT · future range','B · EMT 1-1/4″ · estufa futura'],
      ['C · 1-1/4″ EMT · spare','C · EMT 1-1/4″ · reserva'],
      ['D · 1″ EMT · spare','D · EMT 1″ · reserva'],
      ['A · 1″ EMT · Phase 2 (rest of building) · bottom','A · EMT 1″ · Fase 2 (resto del edificio) · abajo'],
      ['Own bottom-north KO (not shared with branch cables) · routed by electrician','Salida propia abajo-norte (separada de cables) · ruta por electricista'],
      ['Own bottom-north KO · routed by electrician to Box A','Salida propia abajo-norte · electricista lleva a Caja A'],
      ['Existing bottom cables stay','Cables de abajo se quedan'],
      ['(own listed connectors)','(conectores listados)'],
      ['A (own KO)','A (propia)'],
      ['Routed by','Ruta definida'],
      ['electrician','por electricista'],
      ['to Box A','a Caja A'],
      ['Box A','Caja A'],
      ['Phase 2','Fase 2'],
      ['2A · Sink','2A · Tarja'],
      ['4 · Dishwasher','4 · Lavavajillas'],
      ['5 · Disposal','5 · Triturador'],
      ['3 · Fridge','3 · Refri'],
      ['1 · East counters','1 · Cubierta este'],
      ['8 · Lights','8 · Luces'],
      ['Attic backer board · from dining room','Tabla en ático · desde el comedor'],
      ['Top plate','Solera sup.']
    ];
    let s=raw;
    for(const [a,b] of map)s=s.split(a).join(b);
    return s;
  }
  function panelArt(){
    const sub=S.sub.panel||'1.1',en=S.lang==='en';
    const xform=raw=>(en?raw:esPanelSvg(raw));
    if(sub==='1.3')return xform(G.atticRow()).replace('<svg ','<svg x="0" y="0" width="560" height="358" ');
    if(sub==='1.2')return xform(G.panelRomexSvg()).replace('<svg ','<svg x="0" y="0" width="480" height="384" ');
    const P=PANEL;
    let s=R(P.x0,P.y0,P.w,P.hh,'#f2f4f3',PAPER.ink,' stroke-width="2.4"');
    for(let n=1;n<=20;n++){
      const r=Math.floor((n-1)/2),c=(n-1)%2,w=57,x=P.x0+12+c*64,y=P.y0+20+r*20;
      const sel=S.space===n;
      s+='<g class="ke-space u4-svg-clickable" data-space="'+n+'" role="button" tabindex="0" aria-label="'+esc(L().space+' '+n)+'">'+
        R(x,y,w,18,sel?'#1f5f7a':(n<=8?'#ffffff':'#eef1ef'),PAPER.ink,' stroke-width="'+(sel?2.4:1.2)+'"')+T(x+w/2,y+14,String(n),'ke-t ke-num'+(sel?' ke-on':''))+'</g>';
    }
    s+=T(P.x0+P.w/2,48,en?'1A · Spaces 1 to 20 (tap any space)':'1A · Espacios 1 a 20 (toca un espacio)','ke-t ke-small');
    s+=T(P.x0+60,P.y0+P.hh+26,en?'SOUTH (odd)':'SUR (nones)','ke-t ke-small','end')+T(P.x0+85,P.y0+P.hh+26,en?'NORTH (even)':'NORTE (pares)','ke-t ke-small','start');
    s+=T(P.x0+P.w/2,P.y0+P.hh+46,en?'(from the kitchen: north = left)':'(desde la cocina: norte = izq.)','ke-t ke-small');
    return s;
  }
  /* ---------- One stud, to scale (part 3.2): the hole, the 1 1/4″ zones on each face, the 40% limit. ---------- */
  function studArt(){
    const K=40,d=fin(S.stud.d)?S.stud.d:3.5,dia=fin(S.stud.dia)?S.stud.dia:1,e=fin(S.stud.e)?S.stud.e:1.25;
    const x0=60,y0=40,W=d*K,HH=4*K;
    let s=R(x0,y0,W,HH,'#f3e9d6',PAPER.cabLine,' stroke-width="2"');
    s+=R(x0,y0,C.FACE*K,HH,'rgba(168,40,28,0.12)','none')+R(x0+W-C.FACE*K,y0,C.FACE*K,HH,'rgba(168,40,28,0.12)','none');
    const res=C.studHole(d,dia,e),bad=!res.ok,plate=res.code==='plate';
    s+='<circle cx="'+r1(x0+(e+dia/2)*K)+'" cy="'+r1(y0+HH/2)+'" r="'+r1(dia*K/2)+'" fill="#ffffff" stroke="'+(bad?PAPER.bad:PAPER.ink)+'" stroke-width="2.4"/>';
    if(plate)s+=R(x0-6,y0+HH/2-30,6,60,'#6c777c','none');
    s+=T(x0+W/2,y0-12,(S.lang==='es'?'Montante ':'Stud ')+inch(d),'ke-t ke-small');
    s+=T(x0+C.FACE*K/2,y0+HH+24,'1 1/4″','ke-t ke-small')+T(x0+W-C.FACE*K/2,y0+HH+24,'1 1/4″','ke-t ke-small');
    s+=T(x0-10,y0+HH/2+5,S.lang==='es'?'Cara':'Face','ke-t ke-small','end')+T(x0+W+10,y0+HH/2+5,S.lang==='es'?'Cara':'Face','ke-t ke-small','start');
    return {s,W:x0*2+W,H:y0+HH+44};
  }

  /* ---------- Checks and readouts ---------- */
  function counterOutlets(scope){
    const list=[];
    const add=(name,at,id)=>list.push({name,at,id});
    if(scope==='L'){add(boxName('E1'),-eff('E1'),'E1');add(boxName('E2'),-eff('E2'),'E2');add(boxName('S1'),eff('S1'),'S1');add(boxName('S2'),eff('S2'),'S2');}
    return list;
  }
  function counterCheck(part){
    const out=[];const why=res=>({ok:res.ok,text:C.reason(S.lang,res)});
    if(part==='range'){
      for(const [k,pc] of [['W1',{from:0,to:18}],['W2',{from:48,to:66.25}]]){
        const res=C.coverage(pc,[{name:boxName(k),at:eff(k)}]);
        out.push({ok:res.ok,text:boxName(k)+': '+C.reason(S.lang,res.v.gaps.length?{code:'gap',v:res.v}:res)});
      }
    }else{
      const sk0=((DATA.room_geometry_in.walls.south.zones_from_se_west_in||[]).find(x=>x.id==='cab-s-sink')||{}).start_in||75;
      const res=C.coverage({from:-54,to:sk0},counterOutlets('L'));
      if(res.v.spread.length)out.push(why({code:'spread',ok:false,v:res.v}));
      if(res.v.gaps.length)out.push(why({code:'gap',ok:false,v:res.v}));
      if(res.ok)out.push(why(res));
      out.push(why(C.aroundCorner(eff('E1'),eff('S1'))));
    }
    if(part!=='range'){const hc=check('counterH');if(isSet('counterH')&&hc.code==='codeHigh')out.push(why(hc));}
    const pending=part==='range'?['W1','W2'].some(k=>!isSet(k)):['E1','E2','S1','S2','counterH'].some(k=>!isSet(k));
    return '<div class="ke-card ke-counter-check" data-counter-check="'+part+'"><h3>'+esc(L().counterCheck)+'</h3>'+
      out.map(o=>o.note?'<div class="ke-line ke-muted" data-check-note>'+esc(o.text)+'</div>':'<div class="ke-line '+(o.ok?'is-ok':'is-bad')+'" data-check-line><span class="ke-mark" aria-hidden="true">'+(o.ok?'✓':'✗')+'</span> '+esc(o.text)+'</div>').join('')+
      (pending?'<div class="ke-line ke-muted">'+esc(L().usingSuggested)+'</div>':'')+'</div>';
  }
  function sliderLabel(k){
    const s=SL[k],l=L();if(!s)return k;
    if(s.kind==='along')return l.along[s.wall];
    if(s.kind==='over')return l.overCounter;
    return l.upFloor;
  }
  /* Heights: above the counter first for counter outlets, then above the finished floor, then from the bare subfloor. */
  function heightWords(z,over){
    const l=L(),t=subT();const parts=[];
    if(fin(over))parts.push(inch(over)+' '+l.aboveCounter);
    parts.push(inch(z)+' '+l.aboveFloor);
    if(t!=null)parts.push(inch(z+t)+' '+l.fromSub);
    return parts.join(' · ');
  }
  function readout(k){
    const s=SL[k],l=L();
    if(!isSet(k))return l.notSet+' ('+l.suggested+' '+inch(s.start)+')';
    const x=S.v[k];
    if(s.kind==='along')return inch(x)+' '+(s.wall==='west'?l.fromStep:s.wall==='north'?l.fromWestFace:l.fromCorner);
    if(s.kind==='over')return heightWords(counterTop()+x,x)+(fin(S.counter)?'':' ('+l.onCounter(counterTop())+')');
    return heightWords(x);
  }
  function statusOf(k){
    if(!isSet(k))return {cls:'is-unset',text:''};
    const r=check(k);return {cls:r.ok?'is-ok':'is-bad',text:C.reason(S.lang,r)};
  }

  /* ---------- Cards ---------- */
  const fieldWords=r=>S.lang==='es'&&r.es?r.es:r;
  function limits(r){
    const w=fieldWords(r),l=L();
    return details(l.rangeLimits,'<dl class="ke-dl"><dt>'+esc(l.rangeLimits)+'</dt><dd>'+esc(w.range)+'</dd><dt>'+esc(l.whatSets)+'</dt><dd>'+esc(w.governs)+'</dd><dt>'+esc(l.startAt)+'</dt><dd>'+esc(w.start)+'</dd><dt>'+esc(l.who)+'</dt><dd>'+esc(w.who)+'</dd></dl>');
  }
  function sliderRow(k,named){
    const s=SL[k],l=L(),set=isSet(k),v=set?S.v[k]:s.start,st=statusOf(k),lab=named?quickName(k)+' · '+sliderLabel(k).replace(/^./,c=>c.toLowerCase()):sliderLabel(k);
    const id='ke-in-'+k.replace(/[^a-z0-9]/gi,'');
    return '<div class="ke-slider'+(set?' is-set':'')+'" data-slider="'+k+'" data-set="'+(set?1:0)+'">'+
      '<label class="ke-label" for="'+id+'">'+esc(lab)+'</label>'+
      '<div class="ke-ctl-row"><input type="range" id="'+id+'" class="ke-range" data-key="'+k+'" min="'+s.lo+'" max="'+s.hi+'" step="0.25" value="'+v+'" aria-valuetext="'+esc(set?inch(v):l.notSet)+'">'+
      '<input type="number" class="ke-num-in" data-key="'+k+'" min="'+s.lo+'" max="'+s.hi+'" step="0.25" inputmode="decimal" placeholder="'+esc(String(s.start))+'" value="'+(set?v:'')+'" aria-label="'+esc(lab+' ('+l.inches+')')+'"><span class="ke-unit">″</span></div>'+
      '<output class="ke-out" data-out="'+k+'">'+esc(readout(k))+'</output>'+
      '<div class="ke-status '+st.cls+'" data-status="'+k+'">'+(st.text?'<span class="ke-mark" aria-hidden="true">'+(st.cls==='is-ok'?'✓':'✗')+'</span> '+esc(st.text):'')+'</div></div>';
  }
  function fieldCard(rowWhat,keys,extra){
    const r=G.FIELD.find(x=>x.what===rowWhat);if(!r)return '';
    const w=fieldWords(r),l=L();
    return '<div class="ke-card ke-field" data-card="'+esc(r.ctl.id)+'" data-keys="'+keys.join(' ')+'"><h3>'+esc(w.what)+'</h3>'+
      keys.map(k=>sliderRow(k,keys.length>1)).join('')+(keys.length?'<button type="button" class="ke-btn ke-use" data-use="'+keys.join(' ')+'">'+esc(l.useStart)+'</button>':'')+(extra||'')+
      '<p class="ke-tip" data-tip="'+esc(r.ctl.id)+'" aria-live="polite"'+(S.last===r.ctl.id&&S.tip?'':' hidden')+'>'+esc(S.last===r.ctl.id?S.tip:'')+'</p>'+limits(r)+'</div>';
  }
  /* A yes/no or pick-one question: buttons, none pressed until tapped. */
  function choice(key,q,opts,card){
    return '<div class="ke-choice" role="group" aria-label="'+esc(q)+'"><div class="ke-q">'+esc(q)+'</div><div class="ke-opts">'+
      opts.map(o=>'<button type="button" class="ke-opt" data-choice="'+key+'" data-val="'+o[0]+'" aria-pressed="'+(S.choice[key]===o[0])+'">'+esc(o[1])+'</button>').join('')+'</div>'+
      '<p class="ke-tip" data-tip="'+(card||key)+'" aria-live="polite"'+(S.last===(card||key)&&S.tip?'':' hidden')+'>'+esc(S.last===(card||key)?S.tip:'')+'</p></div>';
  }
  /* Owner choice: option cards, none selected; the last one adds a note line. Never drawn as decided. */
  function ownerCard(what,brief){
    const r=G.OWNER.find(o=>o.what===what);if(!r)return '';
    const w=S.lang==='es'&&r.es?r.es:r,l=L(),key='owner:'+r.what;
    const opts=/^\([a-z]\)\s/.test(w.options)?w.options.split(/\s+(?=\([a-z]\)\s)/).map(x=>x.trim()):[];
    const pick=S.choice[key];
    return '<div class="ke-card ke-owner" data-owner="'+esc(r.what)+'"><h3>'+esc(w.what)+' <span class="ke-badge">'+esc(l.openChoice)+'</span></h3>'+
      (opts.length?'<div class="ke-opts ke-owner-opts">'+opts.map((o,i)=>'<button type="button" class="ke-opt ke-owner-opt" data-choice="'+esc(key)+'" data-val="'+i+'" aria-pressed="'+(pick===String(i))+'">'+esc(o)+'</button>').join('')+
        '<button type="button" class="ke-opt ke-owner-opt" data-choice="'+esc(key)+'" data-val="other" aria-pressed="'+(pick==='other')+'">'+esc(l.other)+'</button></div>':prose(w.options))+
      (pick==='other'?'<input type="text" class="ke-note-in" data-note="'+esc(key)+'" value="'+esc(S.note[key]||'')+'" placeholder="'+esc(l.otherPh)+'" aria-label="'+esc(l.otherPh)+'">':'')+
      (pick!=null?'<p class="ke-tip" aria-live="polite">'+esc(l.notedTip)+'</p>':'')+
      (brief?'':prose(l.sameWay+': '+w.same,'ke-same'))+'</div>';
  }
  function chips(list){
    if(!list||!list.length)return '';
    const l=L();
    return '<div class="ke-chips" role="group" aria-label="'+esc(l.chips)+'">'+list.map(n=>'<button type="button" class="ke-chip" data-circuit="'+n+'" aria-pressed="'+(S.circuit===n)+'"><span class="ke-chip-n">'+esc(circuitName(n))+'</span> '+pill(n)+' <span class="ke-chip-a">'+esc(l.amps(amps(n)))+'</span></button>').join('')+
      '<button type="button" class="ke-chip ke-chip-all" data-circuit="" aria-pressed="false"'+(S.circuit?'':' hidden')+'>'+esc(l.showAll)+'</button></div>';
  }
  /* Box sheet: placement, heights, why, what joins here. */
  function boxSheet(){
    const id=S.box;if(!id)return '';
    const l=L(),it=lines(boxItem(id)),dev=(DEVROWS[id]||[]).map(i=>(Wd('g-go7-devices').tables[0]||{rows:[]}).rows[i]).filter(Boolean);
    const z=boxH(id),s=boxS(id),over=COUNTER_BOXES.includes(id)&&!WEST_BOXES.includes(id)?overOf(id):NaN;
    const hText=WEST_BOXES.includes(id)&&S.lang!=='es'?'Leave in place; do not lower (measure on site)':(fin(z)?heightWords(z,over):'');
    const wall=BOXITEM[id][0];
    const why=wall==='g-go2-boxes'?blk('g-go2-boxes',2).text:wall==='g-go3-plan'?(fieldWords(row(id)||row('S1'))||{}).governs:(fieldWords(row(id)||row('W1'))||{}).governs;
    return '<div class="ke-card ke-boxsheet" data-sheet="'+id+'" aria-live="polite"><div class="ke-sheet-head"><h3>'+esc(boxName(id))+'</h3><button type="button" class="ke-btn ke-close" data-close-box>'+esc(l.close)+'</button></div>'+
      '<dl class="ke-dl">'+
      '<dt>'+esc(l.height)+'</dt><dd>'+esc(hText)+'</dd>'+
      '<dt>'+esc(l.distance)+'</dt><dd>'+esc(fin(s)?inch(s)+' '+(wall==='g-go4-counter'?l.fromStep:l.fromCorner):'')+'</dd>'+
      '<dt>'+esc(l.faces)+'</dt><dd>'+esc(it[0]||'')+'</dd>'+
      (it.length>1?'<dt>'+esc(l.rangeLimits)+'</dt><dd>'+it.slice(1).map(esc).join('<br>')+'</dd>':'')+
      (why?'<dt>'+esc(l.why)+'</dt><dd>'+esc(why)+'</dd>':'')+
      dev.map(r=>'<dt>'+esc(l.device)+'</dt><dd>'+esc(r[0]+': '+r[2]+' · '+r[4])+'</dd><dt>'+esc(l.joins)+'</dt><dd>'+esc(r[3])+'</dd>').join('')+
      '</dl></div>';
  }

  /* ---------- Equipment & Supplies, checklist, manuals, steps, Guided link ---------- */
  const MANUAL_PART={Eaton:1,Haier:2,InSinkErator:3,Viking:4,Zephyr:4,Leviton:7,WAGO:7,Southwire:5};
  const CABLE_FT={fridge:{'12/2':36},south:{'12/2':36,'14/2':16},range:{'12/2':33,'14/2':60},lights:{'14/2':24}};
  const BRING_SHEETS={
    start:['g-go0-start','g-go0-floor'],
    panel:['g-go1-split','g-go1-stage2'],
    fridge:['g-go2-boxes','g-go2-holes'],
    south:['g-go3-boxes','g-go3-pull'],
    range:['g-go4-counter','g-go4-boxes','g-go4-runs'],
    lights:['g-go5-run','g-go5-boxes','g-go5-pull']
  };
  const PARTBOXES={fridge:['E1','E2','REF-1'],south:['S1','S2','DW-GD'],range:['W1','W2','RG-CAB']};
  function bringList(pid){
    const ids=BRING_SHEETS[pid]||[];
    const seen=new Set(),out=[];
    for(const sid of ids){
      for(const b of (Wd(sid).blocks||[])){
        const all=[b.text].concat(b.list||[]).join('\n');
        for(const raw of lines(all)){
          if(/^(Tools & parts|Bring|Herramientas|Lleva|Llevar|Qué llevar|Trae)\s*:/i.test(raw)){
            const clean=raw.replace(/^[^:]{2,28}:\s*/,'').replace(/\.$/,'');
            for(const tok of clean.split(/,\s+/)){
              const t=tok.trim();
              if(t&&!seen.has(t.toLowerCase())){seen.add(t.toLowerCase());out.push(t);}
            }
          }
        }
      }
    }
    return out;
  }
  function cableQty(pid,word){
    return (CABLE_FT[pid]&&CABLE_FT[pid][word])||0;
  }
  function autoQty(pid,itemText){
    const l=L();
    if(/12\/2/.test(itemText)){const n=cableQty(pid,'12/2');if(n)return (S.lang==='es'?'aprox. ':'about ')+n+' ft ('+l.plan+')';}
    if(/14\/2/.test(itemText)){const n=cableQty(pid,'14/2');if(n)return (S.lang==='es'?'aprox. ':'about ')+n+' ft ('+l.plan+')';}
    if(/plastic box|new-work box|cajas? plástic|caja profunda/i.test(itemText)&&PARTBOXES[pid]){const list=PARTBOXES[pid];return l.placed(list.filter(isBoxSet).length,list.length);}
    return null;
  }
  function equip(pid){
    const l=L(),list=bringList(pid);
    const rows=list.map((it,i)=>{
      const key=pid+':'+i,a=autoQty(pid,it);
      return '<tr data-eq="'+key+'"><th scope="row">'+esc(it)+'</th><td>'+(a!=null?'<span class="ke-auto" data-auto="'+key+'">'+esc(a)+'</span>':'<input type="number" class="ke-qty" data-qty="'+key+'" min="0" step="1" value="'+(fin(S.qty[key])?S.qty[key]:'')+'" aria-label="'+esc(l.qty+': '+it)+'">')+'</td>'+
        '<td><input type="number" class="ke-price" data-price="'+key+'" min="0" step="0.01" value="'+(fin(S.price[key])?S.price[key]:'')+'" aria-label="'+esc(l.price+': '+it)+'"></td><td class="ke-rowtotal" data-rowtotal="'+key+'"></td></tr>';
    }).join('');
    if(!rows)return '';
    return details(l.equip,'<p class="ke-muted">'+esc(l.prices)+'</p><div class="ke-table-wrap"><table class="ke-table ke-eq"><thead><tr><th scope="col">'+esc(l.item)+'</th><th scope="col">'+esc(l.qty)+'</th><th scope="col">'+esc(l.price)+'</th><th scope="col">'+esc(l.total)+'</th></tr></thead><tbody>'+rows+
      '</tbody><tfoot><tr><th scope="row" colspan="3">'+esc(l.partTotal)+'</th><td class="ke-parttotal" data-parttotal="'+pid+'"></td></tr></tfoot></table></div>',' data-crew-slot="grab"');
  }
  function eqTotals(){
    let sum=0,any=false;
    (HOST||document).querySelectorAll('tr[data-eq]').forEach(tr=>{
      const key=tr.dataset.eq,p=S.price[key],q=fin(S.qty[key])?S.qty[key]:(()=>{const a=tr.querySelector('[data-auto]');const m=a&&a.textContent.match(/(\d+)/);return m?Number(m[1]):NaN;})();
      const cell=tr.querySelector('[data-rowtotal]');
      if(fin(p)&&fin(q)){cell.textContent=(p*q).toFixed(2);sum+=p*q;any=true;}else cell.textContent='';
    });
    (HOST||document).querySelectorAll('[data-parttotal]').forEach(c=>{c.textContent=any?sum.toFixed(2):'';});
  }
  function manuals(pid,all){
    const list=(GUIDED.manuals||[]).filter(m=>all||MANUAL_PART[m.brand]===PARTS.findIndex(p=>p.id===pid));
    if(!list.length)return '';
    return details(L().manuals,'<ul class="ke-list">'+list.map(m=>'<li><a href="../../documents/manuals/'+encodeURI(m.file)+'" target="_blank" rel="noopener">'+esc(m.brand+' '+m.model)+'</a> · '+esc(m.doc)+'</li>').join('')+'</ul>');
  }
  const CHECKS={panel:[['g-go1-split',0],['g-go1-stage2',0]],fridge:[['g-go2-holes',1]],south:[['g-go3-pull',1]],range:[['g-go4-runs',1]],lights:[['g-go5-pull',1]]};
  const WATCH={panel:['g-go1-split',0,1],fridge:['g-go2-holes',0,2],south:['g-go3-plan',1,0],range:['g-go4-plan',1,0],lights:['g-go5-run',1,0]};
  function partIntro(sid){
    const ls=lines(blk(sid,0).text);
    return ls[1]||ls[0]||Wd(sid).intro||'';
  }
  function fieldChecklist(pid){
    const l=L(),src=CHECKS[pid];
    let list=[];
    if(pid==='start')list=S.lang==='es'?['Escribe “SE 0” con cinta en el muro del refri y en el muro sur.','Mide una muestra del piso terminado y anota t junto al 0″.','Revisa que tengas las cajas de plástico y los conectores a presión para las partes 2 a 5.']
      :['Write “SE 0” on tape on the fridge wall and on the south wall.','Measure a sample of the finished floor build-up and write t beside the 0″.','Check the plastic new-work boxes and snap-on connectors are on hand for parts 2 to 5.'];
    else for(const [id,b,only] of src||[]){const li=blk(id,b).list;list=list.concat(only?only.map(i=>li[i]).filter(Boolean):li);}
    const w=WATCH[pid]?(blk(WATCH[pid][0],WATCH[pid][1]).list[WATCH[pid][2]]||''):'';
    const where=pid==='start'?lines(blk('g-go0-start',0).text)[0]:partIntro(PARTS.find(p=>p.id===pid).link);
    return details(l.checklist,prose(where,'ke-muted')+(pid==='start'?'<div class="ke-checkrows">'+list.map((x,i)=>{const id='start-'+i;return '<label class="u4h-check-row"><input type="checkbox" data-tick="'+id+'"'+(checks[id]?' checked':'')+'> '+esc(x)+'</label>';}).join('')+'</div>':ticks(list,pid))+
      (w?'<p class="ke-watch"><strong>'+esc(l.watch)+':</strong> '+esc(noBox(w))+'</p>':'')+'<p class="ke-muted">'+esc(l.photo)+'</p>',' data-crew-slot="check"');
  }
  function stepsMore(pid){
    const l=L();let s='';
    const addAll=id=>{for(const b of (Wd(id).blocks||[])){if(b.h&&(b.list.length||b.text))s+='<h4>'+esc(b.h)+'</h4>'+ul(b.list)+prose(b.text.split('\n').filter(x=>!/^(Tools & parts|Bring|Herramientas|Lleva|Llevar|Qué llevar|Trae)\s*:/i.test(x)).join('\n'));}};
    if(pid==='panel'){addAll('g-go1-panel');addAll('g-go1-split');addAll('g-go1-stage2');}
    if(pid==='fridge'){addAll('g-go2-boxes');addAll('g-go2-holes');}
    if(pid==='south'){addAll('g-go3-plan');addAll('g-go3-boxes');addAll('g-go3-tools');addAll('g-go3-pull');}
    if(pid==='range'){addAll('g-go4-plan');addAll('g-go4-counter');if(S.lang==='es')addAll('g-go4-north');addAll('g-go4-boxes');addAll('g-go4-runs');}
    if(pid==='lights'){addAll('g-go5-run');addAll('g-go5-boxes');addAll('g-go5-pull');}
    if(pid==='start'){addAll('g-go0-start');addAll('g-go0-floor');}
    return details(l.steps,s);
  }
  function guidedLink(pid){
    const p=PARTS.find(x=>x.id===pid),lg=S.lang==='es'?'es':'en';
    return '<p class="ke-links"><a class="ke-link" href="diy-'+lg+'.html#'+(p.link||'')+'">'+esc(L().guided)+'</a></p>';
  }
  function bottom(pid){return '<div class="ke-bottom">'+stepsMore(pid)+equip(pid)+fieldChecklist(pid)+manuals(pid)+guidedLink(pid)+'</div>';}
  function quick(keys){
    const l=L();
    return '<details class="ke-more ke-quick" data-quick-keys="'+keys.join(' ')+'"><summary>'+esc(quickSummary(keys))+'</summary><div class="ke-more-body"><div class="ke-table-wrap"><table class="ke-table"><thead><tr><th scope="col">'+esc(l.qWhat)+'</th><th scope="col">'+esc(l.qRange)+'</th><th scope="col">'+esc(l.qNow)+'</th><th scope="col">'+esc(l.qMark)+'</th></tr></thead><tbody>'+
      keys.map(k=>{const s=SL[k],st=statusOf(k);return '<tr data-quick="'+k+'"><th scope="row">'+esc(quickName(k))+'</th><td>'+esc(inch(s.min)+' – '+inch(s.max))+'</td><td data-qnow="'+k+'">'+esc(isSet(k)?inch(S.v[k]):'—')+'</td><td data-qmark="'+k+'">'+esc(st.cls==='is-ok'?'✓ '+l.ok:st.cls==='is-bad'?'✗ '+l.out:'—')+'</td></tr>';}).join('')+'</tbody></table></div></div></details>';
  }
  function quickSummary(keys){
    const l=L(),set=keys.filter(isSet),out=set.filter(k=>!check(k).ok).length;
    return l.quick+' · '+(S.lang==='es'?set.length+' de '+keys.length+' marcados':set.length+' of '+keys.length+' set')+(out?' · '+out+' '+(S.lang==='es'?'fuera':'out'):'');
  }
  function quickName(k){
    const l=L(),base=k.split(':')[0];
    if(k==='counterH')return fieldWords(row('counterH')).what.replace(/,.*$/,'');
    if(k==='r1'||k==='r2')return S.lang==='es'?'Recorrido '+k.slice(1):(k==='r1'?'#1 home run':'#3 fridge run');
    if(k==='row'||k==='cutB')return fieldWords(row(k)).what;
    return boxName(base)+(k.indexOf(':h')>0?' · '+l.height.toLowerCase():'');
  }

  /* ---------- The parts ---------- */
  function head(i,where){
    const p=PARTS[i],l=L(),g=G.GOES[i]||[];
    const name=S.lang==='es'?l.tabs[i]:(g[1]||l.tabs[i]);
    return '<h1 tabindex="-1">'+esc(l.part+' '+i+' · '+name)+'</h1>'+(B.reviewSheet(S.lang,'go'+i+'-')?prose(B.REVIEW_STATUS,'ke-muted'):'')+prose(where,'ke-where',' data-crew-slot="where"');
  }
  function subnav(p){
    if(!p.subs)return '';
    const cur=S.sub[p.id]||p.subs[0];
    return '<div class="ke-subnav" role="group" aria-label="'+esc(L().subNav)+'">'+p.subs.map(s=>'<button type="button" class="ke-subbtn" data-wtab="'+s+'" aria-pressed="'+(s===cur)+'">'+esc(L().subs[s])+'</button>').join('')+'</div>';
  }
  function figure(F,art,handles,label,wall){
    return '<figure class="u4h-svg-wrap ke-fig" data-wall="'+(wall||'')+'">'+svgOpen(F,label)+'<g class="ke-art">'+art+'</g><g class="ke-handles">'+(handles||'')+'</g></svg><figcaption>'+esc(label)+'</figcaption></figure>';
  }
  const holdCard=(text,attrs)=>text?'<div class="ke-hold" role="note"'+(attrs?' '+attrs:'')+'>'+esc(text)+'</div>':'';
  const F_EAST=()=>frame(DATA.room_geometry_in.walls.east.length_in||126.25,96,true,4.4,{l:44,r:180,t:60,b:124});
  const F_SOUTH=()=>frame(DATA.room_geometry_in.walls.south.length_in||147,108,false,4,{l:44,r:140,t:60,b:124});
  const F_WEST=()=>frame(DATA.room_geometry_in.walls.west.range_run_length_in||66.25,92,false,6,{l:44,r:214,t:60,b:124});
  const F_PLAN=()=>frame(147,126.25,false,3,{l:70,r:110,t:56,b:52});
  const wallTitle=w=>({east:S.lang==='es'?'Muro del refri (este), visto de frente':'Fridge wall (east), face on',south:S.lang==='es'?'Muro sur, visto de frente':'South wall, face on',west:S.lang==='es'?'Muro de la estufa (oeste), visto de frente':'Range wall (west), face on',plan:S.lang==='es'?'Planta de la cocina':'Kitchen plan',panel:S.lang==='es'?'Frente del subtablero (solo electricista)':'Subpanel front (electrician only)',stud:S.lang==='es'?'Un montante, a escala':'One stud, to scale'})[w];

  function partStart(){
    const l=L(),F=F_PLAN();
    let s=head(0,Wd('g-go0-start').intro);
    s+=figure(F,planArt(F),'',wallTitle('plan'),'plan')+'<p class="ke-muted">'+esc(l.wallJump)+'</p>';
    s+='<div class="ke-card" data-card="corner0"><h3>'+esc(blk('g-go0-start',0).h.replace(/^\d+\.\s*/,''))+'</h3>'+prose(blk('g-go0-start',0).text)+'</div>';
    s+='<div class="ke-card" data-card="floor" data-crew-slot="actions"><h3>'+esc(blk('g-go0-start',1).h.replace(/^\d+\.\s*/,''))+'</h3>'+
      choice('floorDown',l.floorQ,[['no',l.no],['yes',l.yes]],'floor')+
      (S.choice.floorDown==='no'?'<label class="ke-label" for="ke-t">'+esc(l.tQ)+'</label><div class="ke-ctl-row"><input type="number" id="ke-t" class="ke-num-in ke-wide" data-field="t" min="0" max="3" step="0.0625" inputmode="decimal" placeholder="'+esc(l.tHint)+'" value="'+(fin(S.t)?S.t:'')+'"><span class="ke-unit">″</span><output class="ke-out" data-out="t">'+(fin(S.t)?esc(inch(S.t)):'')+'</output></div>':'')+
      '</div>';
    s+='<div class="ke-card" data-card="counter"><h3>'+esc(l.counterQ)+'</h3><div class="ke-ctl-row"><input type="number" id="ke-counter" class="ke-num-in ke-wide" data-field="counter" min="30" max="40" step="0.125" inputmode="decimal" placeholder="'+esc(l.counterHint)+'" value="'+(fin(S.counter)?S.counter:'')+'" aria-label="'+esc(l.counterQ)+'"><span class="ke-unit">″</span><output class="ke-out" data-out="counter">'+(fin(S.counter)?esc(inch(S.counter)):'')+'</output></div>'+
      '<p class="ke-tip" data-tip="counter" aria-live="polite"'+(S.last==='counter'&&S.tip?'':' hidden')+'>'+esc(S.last==='counter'?S.tip:'')+'</p></div>';
    const spots=(Wd('g-go0-start').tables||[]).reduce((a,t)=>a.concat(t.rows),[]);
    s+=details(l.spots+' ('+spots.length+')','<ul class="ke-list">'+spots.map(r=>'<li><button type="button" class="ke-linkbtn" data-goto="'+esc(r[0])+'">'+esc(l.goPart(r[0]))+'</button> '+esc(r[1])+': '+esc(r[2])+'</li>').join('')+'</ul>');
    s+='<div data-crew-slot="guard">'+prose(blk('g-go0-start',3).text,'ke-muted')+'</div>';
    return s+bottom('start');
  }
  function partPanel(){
    const l=L(),p=PARTS[1],sub=S.sub.panel||'1.1';
    let s=head(1,Wd('g-go1-panel').intro);
    const P=PANEL,en=S.lang==='en';
    const directory=sub==='1.1';
    const W=sub==='1.3'?560:sub==='1.2'?480:P.x0*2+P.w;
    const H=sub==='1.3'?358:sub==='1.2'?384:346;
    if(!directory){
      s+='<figure class="u4h-svg-wrap ke-fig" data-wall="panel"><svg class="ke-svg" viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+esc(wallTitle('panel'))+'"><g class="ke-art">'+panelArt()+'</g><g class="ke-handles"></g></svg><figcaption>'+esc(wallTitle('panel'))+'</figcaption></figure>';
      if(sub==='1.2'){
        const backSvg=(en?G.panelBackSvg():esPanelSvg(G.panelBackSvg())).replace('<svg ','<svg class="ke-svg" ');
        const backCap=en?'Subpanel back (seen from the kitchen: north = left)':'Espalda del subtablero (visto desde la cocina: norte = izq.)';
        s+='<figure class="u4h-svg-wrap ke-fig" data-wall="panel-back">'+backSvg+'<figcaption>'+esc(backCap)+'</figcaption></figure>';
      }
    }
    s+=subnav(p)+holdCard(l.partHold.panel,'data-crew-slot="guard"')+spaceCard();
    if(directory){
      const tbl=Wd('g-go1-panel').tables[0];
      if(en){
        const circuitButton=circuit=>{
          if(circuit==='13–20'||circuit==='15–20')return circuit;
          const n=Number(circuit),name=GUIDED.en.spaces[n-1];
          return '<button type="button" class="ke-spacebtn ke-directory-space" data-space="'+n+'" aria-pressed="'+(S.space===n)+'" aria-label="'+esc('Circuit '+n+' · '+name)+'">'+n+'</button>';
        };
        s+='<section class="ke-card ke-breaker-directory-card" data-crew-slot="actions"><h3>Breaker protection</h3>'+G.breakerDirectoryHtml(circuitButton)+'</section>';
      }else if(tbl&&tbl.rows.length){
        const bodyRows=tbl.rows.map(r=>r.length===1?'<tr class="directory-group"><th colspan="3">'+esc(r[0])+'</th></tr>':'<tr class="directory-row"><th scope="row">'+(r[0]==='13–20'||r[0]==='15–20'?esc(r[0]):'<button type="button" class="ke-spacebtn ke-directory-space" data-space="'+esc(r[0])+'" aria-pressed="'+(S.space===Number(r[0]))+'" aria-label="'+esc('Circuito '+r[0]+' · '+r[1])+'">'+esc(r[0])+'</button>')+'</th><td>'+esc(r[1])+'</td><td>'+esc(r[2])+'</td></tr>').join('');
        s+='<section class="ke-card ke-breaker-directory-card" data-crew-slot="actions"><h3>Protección de pastillas</h3><div class="breaker-directory"><table><thead><tr>'+tbl.head.map(c=>'<th scope="col">'+esc(c)+'</th>').join('')+'</tr></thead><tbody>'+bodyRows+'</tbody></table></div></section>';
      }
    }else if(sub==='1.2'){
      const b0=blk('g-go1-split',0),b1=blk('g-go1-split',1);
      s+='<div class="ke-card" data-crew-slot="actions"><h3>'+esc(b0.h)+'</h3>'+ul(b0.list)+'</div>';
      if(b1.h)s+='<div class="ke-card"><h3>'+esc(b1.h)+'</h3>'+ul(b1.list)+'</div>';
      s+='<div class="ke-card" data-card="clamp">'+choice('clamp',l.clampQ,[['yes',l.yes],['no',l.no]],'clamp')+'</div>';
    }else{
      const b=blk('g-go1-stage2',0);
      s+='<div class="ke-card" data-crew-slot="actions"><h3>'+esc(b.h)+'</h3>'+ul(b.list)+'</div>';
    }
    return s+bottom('panel');
  }
  function spaceCard(){
    const n=S.space;if(!n)return '';
    const l=L(),t=(GUIDED[S.lang]||GUIDED.en).panel||{rows:[]};
    const r=t.rows.find(x=>x[0]===String(n))||((n===9||n===10)?t.rows.find(x=>x[0]==='9, 10'):null)||(n>=13?t.rows.find(x=>n>=15?/^(?:13|15)/.test(x[0]):/^13/.test(x[0])):null);
    const name=(GUIDED[S.lang]||GUIDED.en).spaces[n-1];
    return '<div class="ke-card ke-spacecard" data-spacecard="'+n+'" aria-live="polite"><div class="ke-sheet-head"><h3>'+esc(l.space+' '+n+' · '+name)+'</h3><button type="button" class="ke-btn ke-close" data-close-space>'+esc(l.close)+'</button></div>'+
      (r?'<dl class="ke-dl"><dt>'+esc(l.breaker)+'</dt><dd>'+esc(r[2])+'</dd><dt>'+esc(l.cable)+'</dt><dd>'+(/^[1-8]$/.test(String(n))?pill(n):esc(r[3]))+'</dd><dt>'+esc(l.exit)+'</dt><dd>'+esc(r[4])+'</dd><dt>'+esc(l.serves)+'</dt><dd>'+esc(r[1])+'</dd><dt>'+esc(l.inPart)+'</dt><dd>'+esc(r[5])+'</dd></dl>':'')+'</div>';
  }
  function holesCard(){
    const l=L(),r=G.FIELD.find(x=>x.ctl&&x.ctl.id==='holes'),w=fieldWords(r),max=r.ctl.max;
    const start=[3,2,1];
    return '<div class="ke-card ke-field" data-card="holes"><h3>'+esc(w.what)+'</h3><div class="ke-q">'+esc(l.holesQ)+'</div>'+
      l.holeNames.map((nm,i)=>{const k='hole'+i,v=S.v[k],res=C.hole(v,max);
        return '<div class="ke-stepper" data-hole="'+i+'"><span class="ke-label">'+esc(nm)+'</span><button type="button" class="ke-btn ke-step" data-hole-step="'+i+'" data-d="-1" aria-label="'+esc(l.remove+': '+nm)+'">−</button><output class="ke-out" data-out="'+k+'">'+(fin(v)?v:'—')+'</output><button type="button" class="ke-btn ke-step" data-hole-step="'+i+'" data-d="1" aria-label="'+esc(l.add+': '+nm)+'">+</button>'+
          '<span class="ke-status '+(fin(v)?(res.ok?'is-ok':'is-bad'):'is-unset')+'" data-status="'+k+'">'+esc(fin(v)?C.reason(S.lang,res):l.unset)+'</span></div>';}).join('')+
      '<button type="button" class="ke-btn ke-use" data-use-holes="'+start.join(' ')+'">'+esc(l.useStart)+'</button>'+
      '<p class="ke-tip" data-tip="holes" aria-live="polite"'+(S.last==='holes'&&S.tip?'':' hidden')+'>'+esc(S.last==='holes'?S.tip:'')+'</p>'+limits(r)+'</div>';
  }
  function partFridge(){
    const l=L(),p=PARTS[2],sub=S.sub.fridge||'2.1',F=F_EAST();
    let s=head(2,Wd('g-go2-boxes').intro);
    s+=figure(F,eastArt(F),eastHandles(F),wallTitle('east'),'east')+chips(p.circuits)+subnav(p)+boxSheet();
    if(sub==='2.1'){
      s+='<div data-crew-slot="actions">'+fieldCard('Counter outlet heights',['counterH'])+fieldCard('East 1 position',['E1'])+fieldCard('East 2 position',['E2'])+'</div>'+counterCheck('fridge')+ownerCard('Outlet on the north (entry) wall');
    }else{
      s+=holdCard(l.partHold.fridge,'data-crew-slot="guard"')+'<div data-crew-slot="actions">'+fieldCard('Fridge outlet',['REF-1','REF-1:h'])+fieldCard('Runs for circuits 1 and 3',['r1','r2'])+'</div>';
    }
    return s+quick(sub==='2.1'?['counterH','E1','E2']:['REF-1','REF-1:h','r1','r2'])+bottom('fridge');
  }
  function sitePhotoCard(which){
    if(!PH||!PH[which])return '';
    const es=S.lang==='es';
    if(which==='sinkWall'){
      if(!es)return '';
      const sum='Foto real del muro de la tarja (antes de tablaroca)';
      const cap='De frente al muro sur: postes nuevos 2×4 con cavidad trasera vacía (26″–59″), tubo a ~20″ a la izquierda y desagüe bajo la ventana.';
      return '<div class="ke-card"><h3 style="margin-top:0">'+esc(sum)+'</h3><figure class="ke-fig" style="margin:6px 0"><img src="'+PH.sinkWall.uri+'" alt="'+esc(cap)+'" style="width:100%;max-height:320px;object-fit:cover;border-radius:6px;display:block"><figcaption>'+esc(cap)+'</figcaption></figure></div>';
    }
    if(which==='rangeWall'){
      const sum=es?'Foto real del muro de la estufa (antes de tablaroca)':'Real framing photo of range wall (before drywall)';
      const cap=es?'De frente al muro oeste: caja alta de campana arriba al centro, tiros metálicos verticales (mantener cables lejos del metal) y salida de gas abajo.':'Facing the range wall: high hood box top-center, vertical sheet-metal flues (keep cables off metal), and low brass gas stub.';
      return '<div class="ke-card"><h3 style="margin-top:0">'+esc(sum)+'</h3><figure class="ke-fig" style="margin:6px 0"><img src="'+PH.rangeWall.uri+'" alt="'+esc(cap)+'" style="width:100%;max-height:320px;object-fit:cover;border-radius:6px;display:block"><figcaption>'+esc(cap)+'</figcaption></figure></div>';
    }
    return '';
  }
  function hwPhotoCard(openNow){
    if(!PH||!PH.impactDriver)return '';
    const es=S.lang==='es';
    const sum=es?'Fotos de herramientas y herrajes':'Tool & hardware photos';
    const items=[
      [PH.impactDriver.uri,es?'Atornillador de impacto compacto (+ broca corta hex 1/4″)':'Compact impact driver (+ 1/4″ hex stubby auger)'],
      [PH.spadeBit.uri,es?'✕ Broca plana de paleta (no usar: atrapa clavos)':'✕ Flat spade bit (do not use: grabs nails)'],
      [PH.caulkGun.uri,es?'Sellador contra fuego (solo solera superior o bloqueos)':'Fire-block caulk (ceiling top plate or fireblocks only)'],
      [PH.box1g.uri,es?'Caja plástica profunda de obra nueva':'Deep plastic new-work wall box'],
      [PH.wago221.uri,es?'Conector de palanca Wago 221':'Wago 221 lever connector'],
      [PH.gfci20a.uri,es?'Contacto GFCI 20 A resistente a manipulación (solo LINE)':'20 A tamper-resistant GFCI outlet (LINE only)']
    ];
    const grid='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px;margin:6px 0">'+
      items.map(it=>'<figure style="margin:0;padding:6px;border:1px solid #cdd8d5;border-radius:6px;background:#fff"><img src="'+it[0]+'" alt="'+esc(it[1])+'" style="width:100%;height:84px;object-fit:contain;display:block"><figcaption style="font-size:12px;margin-top:4px;color:#1d2326">'+esc(it[1])+'</figcaption></figure>').join('')+'</div>';
    return openNow?'<div class="ke-card"><h3 style="margin-top:0">'+esc(sum)+'</h3>'+grid+'</div>':details(sum,grid);
  }
  function coverWallSvg(){
    const es=S.lang==='es';
    let s='<svg class="ke-svg" viewBox="0 0 680 162" role="img" aria-label="'+esc(es?'Vista superior del muro falso y tamaños de barreno':'Cover-wall top view and hole sizes')+'">';
    s+=R(8,8,664,80,'#f7faf8','#bfd0cc',' rx="8"');
    s+=T(20,26,es?'A. Muro falso nuevo 2×4 (26″–59″, vista superior): engrapa DETRÁS de los postes (0 hoyos)':'A. New 2×4 cover wall (26″–59″, top view): staple to BACK of wood studs (0 holes)','ke-t ke-small','start');
    s+=R(20,34,640,5,'#8c9c98','none');
    s+='<circle cx="52" cy="50" r="8" fill="#fad2cf" stroke="#b53324" stroke-width="1.5"/>';
    s+=T(68,54,es?'Tiro cancelado (cable lejos del metal)':'Dead flue (keep wire off metal)','ke-t ke-small ke-bad','start');
    s+=R(28,60,624,4,'#f2c418','#7a5a10',' rx="2"');
    for(const x of [150,330,510]){s+=R(x+1,57,14,5,'#1f5f7a','none',' rx="1"');s+=R(x,64,16,16,'#e8d9b5','#7a5a2a');}
    s+=R(20,80,640,5,'#dadce0','#7f8c89');
    s+=R(8,96,664,58,'#fffefa','#bfd0cc',' rx="8"');
    s+=T(20,116,es?'B. Postes sólidos — tamaño de broca corta (hex 1/4″):':'B. Solid studs — 1/4″ hex stubby auger size by cable count:','ke-t ke-small','start');
    s+=T(20,138,es?'1 cable: hoyo 3/4″   ·   2 cables: hoyo 7/8″ a 1″   ·   3 cables máx.: hoyo 1″ (+ placa 1/16″)':'1 cable: 3/4″ hole   ·   2 cables: 7/8″ to 1″ hole   ·   3 cables max: 1″ hole (+ 1/16″ steel plate)','ke-t ke-small','start');
    return s+'</svg>';
  }
  function partSouth(){
    const p=PARTS[3],sub=S.sub.south||'3.1';
    let s=head(3,partIntro('g-go3-plan'));
    if(sub==='3.2'){
      const st=studArt();
      s+=subnav(p)+'<div class="ke-card">'+coverWallSvg()+'</div>';
      s+='<figure class="u4h-svg-wrap ke-fig" data-wall="stud"><svg class="ke-svg ke-stud" viewBox="0 0 '+st.W+' '+st.H+'" role="img" aria-label="'+esc(wallTitle('stud'))+'"><g class="ke-art">'+st.s+'</g><g class="ke-handles"></g></svg><figcaption>'+esc(wallTitle('stud'))+'</figcaption></figure>';
      s+='<div data-crew-slot="actions">'+fieldCard('Drilled row height',['row'])+studCard()+'</div>';
      s+='<div class="ke-card" data-crew-slot="guard"><h3>'+esc(blk('g-go3-boxes',1).h.replace(/^\d+\s*/,''))+'</h3>'+ul(blk('g-go3-boxes',1).list)+ul(blk('g-go3-tools',0).list)+'</div>';
      s+=hwPhotoCard(true)+sitePhotoCard('sinkWall');
    }else{
      const F=F_SOUTH();
      s+=figure(F,southArt(F),southHandles(F),wallTitle('south'),'south')+chips(p.circuits)+subnav(p)+boxSheet()+sitePhotoCard('sinkWall');
      s+='<div data-crew-slot="actions">'+fieldCard('Sink wall outlet height',['counterH'])+fieldCard('South 1 position',['S1'])+fieldCard('South 2 position',['S2'])+fieldCard('Under-sink box',['DW-GD','DW-GD:h'])+'</div>'+counterCheck('south');
      s+=ownerCard('Dishwasher model');
    }
    return s+(sub==='3.2'?quick(['row']):quick(['counterH','S1','S2','DW-GD','DW-GD:h']))+bottom('south');
  }
  function studCard(){
    const l=L(),keys=[['d',l.studDepth,0],['dia',l.studHole,1],['e',l.studEdge,2]];
    const res=C.studHole(S.stud.d,S.stud.dia,S.stud.e);
    return '<div class="ke-card" data-card="stud"><h3>'+esc(l.studQ)+'</h3>'+keys.map(k=>'<label class="ke-label" for="ke-stud-'+k[0]+'">'+esc(k[1])+'</label><div class="ke-ctl-row"><input type="number" id="ke-stud-'+k[0]+'" class="ke-num-in ke-wide" data-stud="'+k[0]+'" min="0" max="12" step="0.0625" inputmode="decimal" placeholder="'+esc(l.studHint[k[2]])+'" value="'+(fin(S.stud[k[0]])?S.stud[k[0]]:'')+'"><span class="ke-unit">″</span></div>').join('')+
      '<div class="ke-status '+(res.code==='pending'?'is-unset':res.ok?'is-ok':'is-bad')+'" data-status="stud">'+esc(C.reason(S.lang,res))+'</div></div>';
  }
  function partRange(){
    const l=L(),p=PARTS[4],sub=S.sub.range||'4.1',F=F_WEST();
    let s=head(4,partIntro('g-go4-plan'));
    s+=figure(F,westArt(F),westHandles(F),wallTitle('west'),'west')+sitePhotoCard('rangeWall')+chips(p.circuits)+subnav(p)+boxSheet();
    if(sub==='4.1'){
      const westNotes=S.lang==='es'?'<p class="ke-note">'+esc('Oeste 2: en bloque 2× nuevo, nunca en el poste de la esquina. Poste de esquina a más de 4 1/2″ de los postes sin forrar del muro oeste: detente y pregunta antes de cortar.')+'</p>':
        prose('Leave both west wall counter outlet boxes in place; do not lower them; do not move the right-hand one to the north wall; change both to horizontal orientation.','ke-note')+
        prose('The stone ledge on this wall is being decided; its blocking height is not final; this wall is not closed with board until told; see the west range wall plan.','ke-note');
      s+='<div data-crew-slot="actions">'+fieldCard('West 1 and West 2 positions',['W1','W2'],westNotes)+(S.lang==='es'?fieldCard('Counter outlet heights',['counterH']):'')+'</div>'+counterCheck('range')+ownerCard('Outlet on the step wall');
    }else if(sub==='4.2'){
      s+='<div data-crew-slot="actions">'+fieldCard('Cable B cut-over, West 1 to West 2',['cutB'])+'</div>';
      const b=blk('g-go4-boxes',1);
      s+='<div class="ke-card ke-fixed" data-crew-slot="guard"><h3>'+esc(l.fixed)+'</h3>'+ul(b.list)+'</div>';
      const n=Wd('g-go4-plan').notes[0];if(n)s+=details(n.h,prose(n.text));
    }else{
      const at=G.FIELD.find(r=>r.ctl&&r.ctl.id==='attic');
      s+='<div data-crew-slot="actions">'+fieldCard('Range outlet, in the right base',['RG-CAB','RG-CAB:h'])+
        '<div class="ke-card ke-field" data-card="attic"><h3>'+esc(fieldWords(at).what)+'</h3>'+choice('attic',l.atticQ,[['diagonal',l.diagonal],['along',l.alongJ]],'attic')+limits(at)+'</div></div>';
    }
    return s+quick(sub==='4.1'?(S.lang==='es'?['counterH','W1','W2']:['W1','W2']):sub==='4.2'?['cutB']:['RG-CAB','RG-CAB:h'])+bottom('range');
  }
  function lightsArt(){
    /* Circuit 8 as a run picture (not to scale): solid = now, before the north wall closes; dashed = later, after the ceiling drywall and the cabinets. Light spots are a DRAFT (owner, 16 Dec). */
    const es=S.lang==='es',dash=' stroke-dasharray="7 5"';
    let s='<svg class="ke-svg" viewBox="0 0 700 340" role="img" aria-label="'+esc(es?'Circuito 8 de luces de cocina: ahora y después (borrador)':'Circuit 8 kitchen lights: now and later (draft)')+'">';
    s+=R(14,12,672,112,'#f4f1e6','#b59a63',' rx="6"');
    s+=T(674,30,es?'Ático (sobre el techo)':'Attic (above ceiling)','ke-t ke-small','end');
    s+=R(14,132,672,150,'#f9fbfa','#9aa5a1',' rx="6"');
    s+=R(30,216,118,54,'#dfe9e2','#1d2326',' rx="4" stroke-width="1.8"');
    s+=T(89,239,es?'Subtablero':'Subpanel','ke-t ke-boxlab');
    s+=T(89,257,es?'Pastilla 8 (15 A)':'Breaker 8 (15 A)','ke-t ke-small');
    s+=R(24,22,250,54,'#fdf5e2','#1d2326',' rx="4" stroke-width="1.8" stroke-dasharray="5 3"');
    s+=T(149,44,es?'Caja de luces de la cocina (metálica 4-11/16″)':'Kitchen Light Box (4-11/16″ metal)','ke-t ke-small');
    s+=T(149,63,es?'Deriva cocina + resto del depto.':'Branches kitchen + apartment','ke-t ke-small');
    s+=Ln(89,216,89,76,PAPER.run,' stroke-width="3"');
    s+='<circle cx="89" cy="160" r="11" fill="#ffffff" stroke="'+PAPER.run+'" stroke-width="1.8"/>'+T(89,165,'1','ke-t ke-num');
    s+=R(250,206,166,62,'#e7ebe8','#1d2326',' rx="4" stroke-width="1.8"');
    s+=T(333,228,es?'Caja doble entrada':'Entry 2-gang box','ke-t ke-boxlab');
    s+=T(333,246,es?'2 atenuadores · 48″ alt.':'2 dimmers · 48″ up','ke-t ke-small');
    s+=T(333,262,es?'6″ de esquina NE':'6″ from NE corner','ke-t ke-small');
    s+='<path d="M 274 50 L 300 50 L 300 206" fill="none" stroke="'+PAPER.run+'" stroke-width="3"/>';
    s+='<circle cx="300" cy="104" r="11" fill="#ffffff" stroke="'+PAPER.run+'" stroke-width="1.8"/>'+T(300,109,'2','ke-t ke-num');
    /* Dimmer legs: up now and coiled in the attic; the runs to the lights come later. */
    s+=Ln(350,206,350,96,PAPER.run,' stroke-width="2.6"')+Ln(380,206,380,84,PAPER.run,' stroke-width="2.6"');
    s+='<circle cx="350" cy="96" r="5" fill="none" stroke="'+PAPER.run+'" stroke-width="2"/><circle cx="380" cy="84" r="5" fill="none" stroke="'+PAPER.run+'" stroke-width="2"/>';
    s+=T(342,150,'D1','ke-t ke-small','end')+T(388,150,'D2','ke-t ke-small','start');
    const lx={R2:440,R3:490,R1:540,R4:590,R5:640};
    s+='<path d="M 355 96 L 440 96 L 440 140 M 440 96 L 490 96 L 490 140 M 440 108 L 540 108 L 540 140 M 540 116 L 590 116 L 590 140 M 590 116 L 640 116 L 640 140" fill="none" stroke="'+PAPER.run+'" stroke-width="2.2"'+dash+'/>';
    for(const [k,x] of Object.entries(lx))s+='<circle cx="'+x+'" cy="150" r="10" fill="#ffffff" stroke="#1d2326" stroke-width="1.8" stroke-dasharray="3 2"/>'+T(x,178,k,'ke-t ke-small');
    s+='<path d="M 385 84 L 668 84 L 668 140" fill="none" stroke="'+PAPER.run+'" stroke-width="2.2"'+dash+'/>';
    s+='<polygon points="658,160 678,160 673,142 663,142" fill="#ffffff" stroke="#1d2326" stroke-width="1.8" stroke-dasharray="3 2"/>'+T(668,178,'P1','ke-t ke-small');
    s+=T(540,206,es?'BORRADOR: lugares sin fijar':'DRAFT: spots not fixed','ke-t ke-small ke-bad');
    s+=T(540,224,es?'después del techo y los gabinetes':'after the ceiling and the cabinets','ke-t ke-small');
    s+=Ln(40,304,80,304,PAPER.run,' stroke-width="3"')+T(88,309,es?'Ahora: antes de cerrar el muro norte':'Now: before the north wall closes','ke-t ke-small','start');
    s+=Ln(380,304,420,304,PAPER.run,' stroke-width="2.4"'+dash)+T(428,309,es?'Después: tras techo y gabinetes':'Later: after ceiling and cabinets','ke-t ke-small','start');
    s+=T(350,330,es?'Blanco 14/2 (15 A) · sellar con sellador contra fuego los huecos de la solera':'White 14/2 (15 A) · fire-caulk the top-plate holes','ke-t ke-small');
    return s+'</svg>';
  }
  function partLights(){
    const es=S.lang==='es',ids=['g-go5-run','g-go5-boxes','g-go5-pull'];
    let s=head(5,partIntro('g-go5-run'));
    s+='<figure class="u4h-svg-wrap ke-fig" data-wall="lights">'+lightsArt()+'<figcaption>'+esc(es?'Circuito 8: ahora la caja metálica en ático y la caja de atenuadores con sus tres cables; después, 5 luces empotradas y una lámpara colgante en lugares de BORRADOR. Un diagrama, no a escala.':'Circuit 8: now, the metal attic box and the dimmer box with its three cables; later, 5 recessed lights and a sink pendant at DRAFT spots. A diagram, not to scale.')+'</figcaption></figure>';
    s+=chips(['8']);
    s+='<div data-crew-slot="actions">';
    ids.forEach(id=>{
      const w=Wd(id);
      (w.blocks||[]).forEach(b=>{
        if(!b.h)return;
        const body=ul(b.list||[])+(b.text?prose(b.text.split('\n').filter(x=>!/^(Tools & parts|Herramientas)/i.test(x)).join('\n')):'');
        if(b.h||body)s+='<div class="ke-card"><h3>'+esc(b.h)+'</h3>'+body+'</div>';
      });
    });
    s+='</div>';
    if(PH&&PH.ceilingBox){
      const cap=es?'Caja metálica para la lámpara colgante (después del acomodo) y conectores Wago 221':'Metal pendant box (after the layout is set) & Wago 221 lever connectors';
      s+='<div class="ke-card"><h3 style="margin-top:0">'+esc(es?'Caja de la colgante y conectores':'Pendant box & connectors')+'</h3><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px"><figure style="margin:0;padding:8px;border:1px solid #cdd8d5;border-radius:6px;background:#fff"><img src="'+PH.ceilingBox.uri+'" alt="'+esc(cap)+'" style="width:100%;height:96px;object-fit:contain;display:block"><figcaption style="font-size:12px;margin-top:4px;color:#1d2326">'+esc(es?'Caja para la colgante (×1, después)':'Pendant box (×1, later)')+'</figcaption></figure>'+(PH.wago221?'<figure style="margin:0;padding:8px;border:1px solid #cdd8d5;border-radius:6px;background:#fff"><img src="'+PH.wago221.uri+'" alt="Wago 221" style="width:100%;height:96px;object-fit:contain;display:block"><figcaption style="font-size:12px;margin-top:4px;color:#1d2326">'+esc(es?'Conectores Wago 221':'Wago 221 lever connectors')+'</figcaption></figure>':'')+'</div></div>';
    }
    s+=ownerCard('Light layout')+ownerCard('Pendant fixture')+ownerCard('Dimmer model');
    return s+bottom('lights');
  }
  function closeCounts(){
    const src=blk('g-go6-check',1).list.length?blk('g-go6-check',1).list:blk('g-go6-check',0).list;
    const res={};
    src.forEach((it,i)=>{const subs=items([it]);const done=subs.filter((_,j)=>checks['close-'+i+'-'+j]).length;res[i]=[done,subs.length];});
    return res;
  }
  function partClose(){
    const l=L(),F=F_PLAN();
    let s=head(6,blk('g-go6-check',0).text.split('\n')[1]||Wd('g-go6-check').intro);
    s+=figure(F,planArt(F,'close'),'',wallTitle('plan'),'plan');
    const b1=blk('g-go6-check',1),b2=blk('g-go6-check',2);
    s+='<h2>'+esc(b1.h.replace(/^\d+\s*/,''))+'</h2><div data-crew-slot="check">'+ticks(b1.list,'close')+'</div>';
    s+='<h2>'+esc(b2.h.replace(/^\d+\s*/,''))+'</h2>'+ticks(b2.list,'photos');
    s+='<div data-crew-slot="guard">'+prose(b2.text.split('\n')[0]||'','ke-hold-text')+'</div>';
    s+=guidedLink('close');
    return s;
  }
  function partDevices(){
    const l=L(),F=F_PLAN();
    let s=head(7,blk('g-go7-devices',0).text.split('\n')[1]||Wd('g-go7-devices').intro);
    s+=figure(F,planArt(F),'',wallTitle('plan'),'plan')+'<p class="ke-muted">'+esc(l.wallJump)+'</p>';
    const b1=blk('g-go7-devices',1),b2=blk('g-go7-outlets',0),b3=blk('g-go7-lights',0);
    s+='<h2>'+esc(b1.h.replace(/^\d+\s*/,''))+'</h2><div data-crew-slot="check">'+ticks(b1.list.concat(b2.list,b3.list),'devices')+'</div>';
    s+='<div data-crew-slot="actions">'+hwPhotoCard(true)+'</div>';
    s+=manuals('devices')+guidedLink('devices');
    return s;
  }
  function partDecisions(){
    const l=L();
    let s=head(8,blk('g-go8-models',0).text.split('\n')[1]||Wd('g-go8-models').intro);
    s+='<div data-crew-slot="actions">'+G.OWNER.map(o=>ownerCard(o.what,true)).join('')+'</div>';
    const keys=Object.keys(SL).filter(isSet);
    s+='<div class="ke-card" data-crew-slot="check"><h3>'+esc(l.valuesTitle)+'</h3>'+(keys.length?'<div class="ke-table-wrap"><table class="ke-table"><tbody>'+keys.map(k=>'<tr><th scope="row">'+esc(quickName(k))+'</th><td>'+esc(readout(k))+'</td></tr>').join('')+'</tbody></table></div>':'<p class="ke-muted">'+esc(l.noValues)+'</p>')+'</div>';
    const m=Wd('g-go8-models');
    if(m.tables[1])s+=details(blk('g-go8-models',2).h||l.equip,tableHtml(m.tables[1]),' data-crew-slot="grab"');
    s+=hwPhotoCard();
    s+='<div data-crew-slot="guard">'+manuals('decisions',true)+'</div>'+guidedLink('decisions');
    return s;
  }
  const RENDER=[partStart,partPanel,partFridge,partSouth,partRange,partLights,partClose,partDevices,partDecisions];

  function tabs(){
    const l=L();
    return '<div class="ke-tabs" role="tablist" aria-label="'+esc(l.part)+'">'+PARTS.map((p,i)=>{
      const name=S.lang==='es'?l.tabs[i]:((G.GOES[i]||[])[1]||l.tabs[i]);
      return '<button type="button" role="tab" class="ke-tab'+(p.soon?' is-soon':'')+'" data-step-idx="'+i+'" data-step="'+p.id+'" aria-selected="'+(i===S.step)+'"'+(i===S.step?' aria-current="page"':'')+'>'+esc(l.part+' '+i+' · '+name+(p.soon?': '+l.soon:''))+'</button>';
    }).join('')+'</div>';
  }
  function editions(){
    const l=L(),lg=S.lang==='es'?'es':'en',n=S.step;
    const partLbl=S.lang==='es'?'PDF Parte '+n:'Part '+n+' PDF';
    const fullLbl=S.lang==='es'?'PDF completo (28 h.)':'Full PDF (24 pp)';
    return '<nav class="ke-editions" aria-label="'+esc(l.interactive)+'"><a href="packets/g-'+n+'-'+lg+'.pdf">'+esc(partLbl)+'</a><a href="diy-'+lg+'.pdf">'+esc(fullLbl)+'</a><a href="diy-'+lg+'.html">'+esc(l.guidedPlan)+'</a><a href="builder-'+lg+'.html">'+esc(l.builder)+'</a><span aria-current="page">'+esc(l.interactive)+'</span></nav>';
  }

  /* ---------- Render and live refresh ---------- */
  /* Crew-facing change box (removed on English 17 Dec 2026 per owner review; kept on held Spanish). */
  function changeBox(){
    if(S.lang==='en')return '';
    const t=S.lang==='es'?['CAMBIO 16 dic 2026: una sola pasada','Toda la unidad se cablea y se conecta en una sola pasada.','No hay espera de Etapa 2.','El alimentador entra por el costado sur del Subtablero.','Los tubos A y D no se instalan.']:['CHANGED 16 Dec 2026: one pass','The whole unit is wired and connected in one pass.','There is no Stage 2 hold.','The feeder enters the south side of the Dining Subpanel.','Conduit A and Conduit D are not installed.'];
    return '<div role="alert" class="ke-change" style="border:4px solid #b00020;background:#fff0f0;color:#000;padding:10px 14px;margin:0 0 12px;font:600 15px/1.4 system-ui,sans-serif"><div style="font-size:18px;color:#b00020">'+esc(t[0])+'</div><ul style="margin:.3em 0 0 1.1em;padding:0">'+t.slice(1).map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul></div>';
  }
  function render(host,ctx){
    HOST=host;DATA=ctx.data;S.lang=ctx.lang==='es'?'es':'en';SL=fromPlan(sliders());
    LAZY=[];
    if(!host.dataset.keWired){
      host.dataset.keWired='1';
      host.addEventListener('click',svgClick);
      host.addEventListener('keydown',ev=>{if((ev.key==='Enter'||ev.key===' ')&&ev.target.closest&&ev.target.closest('svg [role="button"]')){ev.preventDefault();svgClick(ev);}});
      host.addEventListener('toggle',ev=>{const d=ev.target;if(d&&d.tagName==='DETAILS'&&d.open)fillLazy(d);},true);
    }
    host.innerHTML='<article class="job ke-job" data-step="'+PARTS[S.step].id+'" lang="'+S.lang+'">'+changeBox()+tabs()+'<div class="ke-part">'+RENDER[S.step]()+'</div>'+editions()+'</article>';
    wire(host);refresh();
  }
  function rerender(){if(HOST)render(HOST,{data:DATA,lang:S.lang});if(onStep)onStep();}
  /* Redraw the drawing and every readout without replacing the inputs (focus and drags survive). */
  function refresh(){
    if(!HOST)return;
    const fig=HOST.querySelector('.ke-fig[data-wall]');
    if(fig){
      const wall=fig.dataset.wall,svg=fig.querySelector('svg'),art=svg&&svg.querySelector('.ke-art'),hs=svg&&svg.querySelector('.ke-handles');
      const F=wall==='east'?F_EAST():wall==='south'?F_SOUTH():wall==='west'?F_WEST():wall==='plan'?F_PLAN():null;
      if(art){
        if(wall==='east')art.innerHTML=eastArt(F);else if(wall==='south')art.innerHTML=southArt(F);else if(wall==='west')art.innerHTML=westArt(F);
        else if(wall==='plan')art.innerHTML=planArt(F,PARTS[S.step].id==='close'?'close':'');else if(wall==='panel')art.innerHTML=panelArt();else if(wall==='stud')art.innerHTML=studArt().s;
      }
      if(hs&&F&&!dragging){
        const html=wall==='east'?eastHandles(F):wall==='south'?southHandles(F):wall==='west'?westHandles(F):'';
        hs.innerHTML=html;
      }else if(hs&&F&&dragging){
        /* Move the handles in place; the one under the finger keeps its element. */
        const tmp=document.createElementNS('http://www.w3.org/2000/svg','g');
        tmp.innerHTML=wall==='east'?eastHandles(F):wall==='south'?southHandles(F):westHandles(F);
        tmp.querySelectorAll('.ke-handle').forEach(n=>{const cur=hs.querySelector('.ke-handle[data-key="'+n.dataset.key+'"]');if(cur){cur.setAttribute('transform',n.getAttribute('transform'));cur.setAttribute('data-value',n.getAttribute('data-value'));cur.setAttribute('aria-valuenow',n.getAttribute('aria-valuenow'));cur.innerHTML=n.innerHTML;}});
        tmp.querySelectorAll('[data-hlabel]').forEach(n=>{const cur=hs.querySelector('[data-hlabel="'+n.dataset.hlabel+'"]');if(cur){cur.setAttribute('x',n.getAttribute('x'));cur.setAttribute('y',n.getAttribute('y'));}});
      }
    }
    for(const k of Object.keys(SL)){
      const o=HOST.querySelector('[data-out="'+k+'"]');if(o)o.textContent=readout(k);
      const st=statusOf(k),el=HOST.querySelector('[data-status="'+k+'"]');
      if(el){el.className='ke-status '+st.cls;el.innerHTML=st.text?'<span class="ke-mark" aria-hidden="true">'+(st.cls==='is-ok'?'✓':'✗')+'</span> '+esc(st.text):'';}
      HOST.querySelectorAll('[data-slider="'+k+'"]').forEach(d=>{d.dataset.set=isSet(k)?1:0;d.classList.toggle('is-set',isSet(k));});
      HOST.querySelectorAll('input[data-key="'+k+'"]').forEach(inp=>{
        if(document.activeElement===inp&&inp.type==='number')return;
        if(inp.type==='range'){inp.value=isSet(k)?S.v[k]:SL[k].start;inp.setAttribute('aria-valuetext',isSet(k)?inch(S.v[k]):L().notSet);}
        else inp.value=isSet(k)?S.v[k]:'';
      });
      const qn=HOST.querySelector('[data-qnow="'+k+'"]');if(qn)qn.textContent=isSet(k)?inch(S.v[k]):'—';
      const qm=HOST.querySelector('[data-qmark="'+k+'"]');if(qm)qm.textContent=st.cls==='is-ok'?'✓ '+L().ok:st.cls==='is-bad'?'✗ '+L().out:'—';
    }
    HOST.querySelectorAll('[data-quick-keys]').forEach(d=>{const sm=d.querySelector('summary');if(sm)sm.textContent=quickSummary(d.dataset.quickKeys.split(' '));});
    const cc=HOST.querySelector('[data-counter-check]');
    if(cc){const tmp=document.createElement('div');tmp.innerHTML=counterCheck(cc.dataset.counterCheck);cc.replaceWith(tmp.firstChild);}
    HOST.querySelectorAll('[data-auto]').forEach(a=>{const [pid,i]=a.dataset.auto.split(':');const it=bringList(pid)[Number(i)];const v=autoQty(pid,it||'');if(v!=null)a.textContent=v;});
    const sheet=HOST.querySelector('[data-sheet]');
    if(sheet){const tmp=document.createElement('div');tmp.innerHTML=boxSheet();if(tmp.firstChild)sheet.replaceWith(tmp.firstChild);}
    HOST.querySelectorAll('[data-tip]').forEach(p=>{const on=p.dataset.tip===S.last&&!!S.tip;p.hidden=!on;p.textContent=on?S.tip:'';});
    eqTotals();
  }

  /* One place that writes a value: slider, number box, drag handle and "Use the suggested spot" all come here. */
  function set(k,x,from){
    const s=SL[k];if(!s)return;
    if(x===''||x==null||!fin(Number(x))){delete S.v[k];}
    else S.v[k]=Math.min(s.hi,Math.max(s.lo,Math.round(Number(x)*16)/16));
    S.last=cardOf(k);S.tip=tipFor(k);
    refresh();
    if(from!=='drag'&&root.U4PlanNav&&root.U4PlanNav.reportPlanContext)root.U4PlanNav.reportPlanContext(context());
  }
  const cardOf=k=>({counterH:'counterH','REF-1:h':'REF-1','DW-GD:h':'DW-GD','RG-CAB:h':'RG-CAB',r1:'runs12',r2:'runs12',W1:'W',W2:'W'})[k]||k;
  function tipFor(k){
    const l=L(),r=check(k),x=S.v[k];
    if(!fin(x))return '';
    if(k==='E1'&&x>SL.E1.max)return l.e1High;
    if(k==='S1'&&x>(SL.S1.min+SL.S1.max)/2)return blk('g-go3-plan',1).list[1]||'';
    if(k==='REF-1'&&x<SL['REF-1'].min)return l.refLow;
    if((k==='r1'||k==='r2')&&r.code==='strip')return l.stripTip;
    if((k==='r1'||k==='r2')&&!r.ok)return blk('g-go2-boxes',1).list[2]||C.reason(S.lang,r);
    if(k==='counterH'&&r.code==='codeHigh')return C.reason(S.lang,r);
    if(k==='counterH'&&!r.ok)return l.heightHigh;
    if(k==='row')return (blk('g-go3-boxes',0).list[0]||'');
    if(k.indexOf('DW-GD')===0)return blk('g-go3-plan',1).list[2]||'';
    if(k==='cutB'||k.indexOf('RG-CAB')===0)return fieldWords(row(k.split(':')[0])).governs;
    if(!r.ok)return C.reason(S.lang,r);
    return l.tipDefault;
  }
  function choose(key,val){
    const l=L();
    S.choice[key]=S.choice[key]===val?undefined:val;
    if(S.choice[key]===undefined)delete S.choice[key];
    const v=S.choice[key];
    S.last=({floorDown:'floor'})[key]||key;
    S.tip=key==='floorDown'?(v==='no'?(blk('g-go0-start',1).text.split(/(?<=\.)\s+/).slice(-1)[0]||l.floorNoTip):v==='yes'?l.floorYesTip:'')
      :key==='clamp'?(v==='yes'?l.clampYes:v==='no'?l.clampNo:'')
      :key==='attic'?(v?l.atticTip:''):'';
    rerender();
  }

  /* ---------- Events ---------- */
  let dragging=null;
  function wire(host){
    host.querySelectorAll('.ke-tab').forEach(b=>b.addEventListener('click',()=>go(Number(b.dataset.stepIdx),true)));
    host.querySelectorAll('.ke-subbtn').forEach(b=>b.addEventListener('click',()=>{S.sub[PARTS[S.step].id]=b.dataset.wtab;S.box=null;rerender();}));
    host.querySelectorAll('input.ke-range').forEach(inp=>inp.addEventListener('input',()=>set(inp.dataset.key,inp.value,'slider')));
    host.querySelectorAll('input.ke-num-in[data-key]').forEach(inp=>{inp.addEventListener('input',()=>set(inp.dataset.key,inp.value,'number'));inp.addEventListener('change',()=>refresh());});
    host.querySelectorAll('[data-use]').forEach(b=>b.addEventListener('click',()=>{for(const k of b.dataset.use.split(' '))S.v[k]=SL[k].start;const k0=b.dataset.use.split(' ')[0];set(k0,S.v[k0],'use');}));
    host.querySelectorAll('[data-choice]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.choice,b.dataset.val)));
    host.querySelectorAll('[data-note]').forEach(i=>i.addEventListener('input',()=>{S.note[i.dataset.note]=i.value;}));
    host.querySelectorAll('[data-field]').forEach(inp=>inp.addEventListener('input',()=>{
      const f=inp.dataset.field,v=inp.value===''?null:Number(inp.value);S[f]=fin(v)?v:null;
      const o=host.querySelector('[data-out="'+f+'"]');if(o)o.textContent=fin(v)?inch(v):'';
      S.last=f==='t'?'floor':'counter';S.tip=f==='counter'&&fin(v)?L().counterTip(v):(f==='t'&&fin(v)?(blk('g-go0-start',1).text.split(/(?<=\.)\s+/).slice(-1)[0]):'');
      refresh();
    }));
    host.querySelectorAll('[data-stud]').forEach(inp=>inp.addEventListener('input',()=>{
      const v=inp.value===''?null:Number(inp.value);S.stud[inp.dataset.stud]=fin(v)?v:null;
      const res=C.studHole(S.stud.d,S.stud.dia,S.stud.e),el=host.querySelector('[data-status="stud"]');
      if(el){el.className='ke-status '+(res.code==='pending'?'is-unset':res.ok?'is-ok':'is-bad');el.textContent=C.reason(S.lang,res);}
      refresh();
    }));
    host.querySelectorAll('[data-hole-step]').forEach(b=>b.addEventListener('click',()=>{
      const k='hole'+b.dataset.holeStep,v=fin(S.v[k])?S.v[k]:0;S.v[k]=Math.max(0,v+Number(b.dataset.d));
      const res=C.hole(S.v[k],(ctlOf('holes')||{}).max);S.last='holes';S.tip=C.reason(S.lang,res);rerender();
    }));
    host.querySelectorAll('[data-use-holes]').forEach(b=>b.addEventListener('click',()=>{b.dataset.useHoles.split(' ').forEach((n,i)=>{S.v['hole'+i]=Number(n);});S.last='holes';S.tip=fieldWords(row('holes')).start;rerender();}));
    host.querySelectorAll('[data-qty]').forEach(i=>i.addEventListener('input',()=>{const v=Number(i.value);S.qty[i.dataset.qty]=i.value===''?undefined:v;eqTotals();}));
    host.querySelectorAll('[data-price]').forEach(i=>i.addEventListener('input',()=>{const v=Number(i.value);if(i.value==='')delete S.price[i.dataset.price];else S.price[i.dataset.price]=v;eqTotals();}));
    host.querySelectorAll('[data-tick]').forEach(c=>c.addEventListener('change',()=>{checks[c.dataset.tick]=c.checked;try{sessionStorage.setItem('ke-r14-checks',JSON.stringify(checks));}catch(_){}
      if(PARTS[S.step].id==='close'){const cnt=closeCounts();host.querySelectorAll('[data-count]').forEach(bd=>{const i=bd.dataset.count;bd.textContent=L().closeCount(cnt[i][0],cnt[i][1]);});refresh();}}));
    host.querySelectorAll('[data-filter]').forEach(b=>b.addEventListener('click',()=>{S.filter=b.dataset.filter||null;rerender();}));
    host.querySelectorAll('.ke-spacebtn').forEach(b=>b.addEventListener('click',()=>{const n=Number(b.dataset.space);S.space=S.space===n?null:n;rerender();}));
    host.querySelectorAll('.ke-chip[data-circuit]').forEach(b=>b.addEventListener('click',()=>{const n=b.dataset.circuit||null;S.circuit=S.circuit===n?null:n;rerender();}));
    host.querySelectorAll('[data-goto]').forEach(b=>{if(b.tagName==='BUTTON')b.addEventListener('click',()=>go(Number(b.dataset.goto),true));});
    host.querySelectorAll('[data-close-box]').forEach(b=>b.addEventListener('click',()=>{S.box=null;rerender();}));
    host.querySelectorAll('[data-close-space]').forEach(b=>b.addEventListener('click',()=>{S.space=null;rerender();}));
    const svg=host.querySelector('.ke-fig svg');
    if(svg){svg.addEventListener('pointerdown',dragStart);svg.addEventListener('keydown',handleKey);}
  }
  function svgClick(ev){
    const t=ev.target&&ev.target.closest?ev.target:null;if(!t||!t.closest('svg'))return;
    if(t.closest('.ke-handle'))return;
    const g=t.closest('[data-run],[data-box],[data-space],[data-goto]');if(!g)return;
    if(g.dataset.run!=null){S.circuit=S.circuit===g.dataset.run?null:g.dataset.run;rerender();}
    else if(g.dataset.box){S.box=S.box===g.dataset.box?null:g.dataset.box;rerender();}
    else if(g.dataset.space){const n=Number(g.dataset.space);S.space=S.space===n?null:n;rerender();}
    else if(g.dataset.goto)go(Number(g.dataset.goto),true);
  }
  function svgPoint(svg,ev){
    const r=svg.getBoundingClientRect(),vb=svg.viewBox.baseVal;
    const sc=Math.min(r.width/vb.width,r.height/vb.height),ox=r.left+(r.width-vb.width*sc)/2,oy=r.top+(r.height-vb.height*sc)/2;
    return [(ev.clientX-ox)/sc+vb.x,(ev.clientY-oy)/sc+vb.y];
  }
  function frameFor(wall){return wall==='east'?F_EAST():wall==='south'?F_SOUTH():wall==='west'?F_WEST():null;}
  /* A handle moves along the wall (↔), up and down (↕), or both for boxes with a height range (✥). */
  function moveTo(key,svg,ev){
    const wall=svg.closest('.ke-fig').dataset.wall,F=frameFor(wall);if(!F)return;
    const [x,y]=svgPoint(svg,ev),s=F.sAt(x),z=F.zAt(y),sl=SL[key];
    if(sl.kind==='along')set(key,Math.round(s*4)/4,'drag');
    else if(sl.kind==='over')set(key,Math.round((z-counterTop())*4)/4,'drag');
    else set(key,Math.round(z*4)/4,'drag');
  }
  function dragStart(ev){
    const hEl=ev.target.closest&&ev.target.closest('.ke-handle');if(!hEl)return;
    ev.preventDefault();ev.stopPropagation();
    const svg=hEl.ownerSVGElement,key=hEl.dataset.key;dragging=key;
    try{hEl.setPointerCapture(ev.pointerId);}catch(_){}
    const mv=e=>{e.preventDefault();moveTo(key,svg,e);};
    const up=()=>{dragging=null;hEl.removeEventListener('pointermove',mv);hEl.removeEventListener('pointerup',up);hEl.removeEventListener('pointercancel',up);refresh();
      if(root.U4PlanNav&&root.U4PlanNav.reportPlanContext)root.U4PlanNav.reportPlanContext(context());};
    hEl.addEventListener('pointermove',mv);hEl.addEventListener('pointerup',up);hEl.addEventListener('pointercancel',up);
    moveTo(key,svg,ev);
  }
  function handleKey(ev){
    const hEl=ev.target.closest&&ev.target.closest('.ke-handle');if(!hEl)return;
    const k=hEl.dataset.key,s=SL[k],step=ev.shiftKey?1:0.25,cur=isSet(k)?S.v[k]:s.start;
    const d={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[ev.key];if(!d)return;
    ev.preventDefault();
    const wall=hEl.closest('.ke-fig').dataset.wall,flip=wall==='east'&&s.kind==='along'&&(ev.key==='ArrowRight'||ev.key==='ArrowLeft')?-1:1;
    set(k,cur+d*flip*step,'key');
    const again=HOST.querySelector('.ke-handle[data-key="'+k+'"]');if(again)again.focus();
  }
  function go(i,focus){
    if(!(i>=0&&i<PARTS.length))return false;
    S.step=i;S.box=null;S.circuit=null;S.space=null;S.filter=null;S.last=null;S.tip='';
    try{const u=new URL(location.href);u.searchParams.set('step',PARTS[i].id);u.hash='';history.replaceState(null,'',u);}catch(_){}
    rerender();
    if(focus&&HOST){const h1=HOST.querySelector('h1');if(h1){h1.focus({preventScroll:true});}try{HOST.scrollIntoView({block:'start'});}catch(_){}}
    return true;
  }
  function context(){
    const p=PARTS[S.step];
    const vals={};for(const k of Object.keys(S.v))if(SL[k])vals[quickName(k)]=inch(S.v[k]);
    return {ok:true,planId:'kitchen-electrical',step:p.id,part:S.step,sub:S.sub[p.id]||null,lang:S.lang,values:vals,choices:Object.assign({},S.choice),circuitFilter:S.circuit||'all'};
  }
  /* Parts that carry the plan's own hold line in the hold strip. */
  const showsHold=()=>[0,1,2,3,4,6].includes(S.step);

  root.KitchenInteractive={PARTS,find,render,go,context,showsHold,state:S,set,choose,
    get step(){return S.step;},set step(i){S.step=i;},onStep:fn=>{onStep=fn;},getStep:()=>S.step};
})(window);
