/* Kitchen electrical R14.2 Interactive Plan: the parts, their live drawings, controls and checks.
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
  const B=root.KitchenBuilder,G=root.KitchenGoes,C=root.KitchenChecks;
  const GUIDED=JSON.parse((document.getElementById('ke-guided')||{}).textContent||'{}');
  const inch=C.inch;
  const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const fin=Number.isFinite;

  /* ---------- Words the Interactive Plan adds (controls, buttons, tips). Everything else is Guided text. ---------- */
  const UI={
    en:{
      part:'Part',tabs:['Start','Dining Subpanel','Fridge wall','South wall (sink)','West range wall','Kitchen lights','Before the walls close','Devices after close-in','Decisions and models'],
      soon:'coming next',
      subs:{'1.1':'1.1 Panel layout','1.2':'1.2 Conduits and attic boxes','2.1':'2.1 Counter outlets','2.2':'2.2 Fridge outlet and runs','3.1':'3.1 Plan and row','3.2':'3.2 Through the corner','3.3':'3.3 Sink wall boxes','4.1':'4.1 Counter outlets','4.2':'4.2 Behind the range','4.3':'4.3 Range outlet and attic'},
      subNav:'Sections of this part',
      chips:'Tap a cable to follow it',showAll:'Show all cables',cableA:'cable A',cableB:'cable B',
      useStart:'Use suggested',notSet:'Not set',suggested:'suggested',
      along:{east:'From the SE corner',south:'From the SE corner',west:'From the step corner'},
      upFloor:'Above the floor',overCounter:'Above the counter',runUp:'Height above the finished floor',
      upShort:'up',
      fromCorner:'from the SE corner',fromStep:'north of the step',aboveCounter:'above the counter',aboveFloor:'above the finished floor',fromSub:'from the bare subfloor',
      onCounter:c=>'on a '+inch(c)+' counter',
      rangeLimits:'Range and limits',whatSets:'What sets the limit',startAt:'Start at',startShort:'Start',who:'Who settles it',
      ok:'OK',out:'Out of range',unset:'Not set',
      counterCheck:'Counter check',usingSuggested:'Spots not set yet count at their suggested start.',
      quick:'Quick check',qWhat:'Spot',qRange:'Range',qNow:'Now',qMark:'Mark',
      boxSheet:'Box',close:'Close',faces:'Faces',joins:'Joins here',device:'Device',why:'Why here',height:'Height',distance:'Along the wall',
      ownerTitle:'Owner choice, open',ownerShort:'Open',ownerNote:'Noted on this screen; the owner decides.',sameWay:'Built now either way',other:'Something else: write it down',otherPh:'Write the other choice',
      steps:'Steps',equip:'Equipment & Supplies',checklist:'Field checklist',manuals:'Manuals',guided:'Open the Guided page',
      sheetLabels:{'g-go0-floor':'Floor & field decisions','g-go1-split':'Split & top plate','g-go1-stage2':'Conduits & attic boxes','g-go2-holes':'Holes & cables','g-go3-boxes':'Sink boxes & row','g-go3-pull':'Pull & check','g-go4-boxes':'Range boxes & attic','g-go4-runs':'Level run & pull','g-go5-boxes':'Entry & ceiling boxes','g-go5-pull':'Attic & pull cables','g-go7-outlets':'Fridge, sink & range','g-go7-lights':'Dimmers, lights & test'},
      prices:'Prices you type stay on this screen.',item:'Item',qty:'Qty',price:'Price each',total:'Total',partTotal:'Part total',plan:'plan',placed:(a,b)=>a+' placed of '+b,
      appliance:'Appliance',cable:'Cable',volts:'120 V',amps:a=>a+' A',ownCircuit:'its own circuit',
      watch:'Watch out',photo:'Photo check: tape readable in the photo; requested, not required.',
      yes:'Yes',no:'No',
      floorQ:'Is the finished floor down yet?',floorNoTip:'Mark every box from the bare subfloor at plan height plus t.',floorYesTip:'Measure every height from the finished floor.',
      tQ:'Finished floor build-up t (measure a sample)',tHint:'about 3/4',counterQ:'How high is the counter?',counterHint:'36',inches:'inches',
      counterTip:c=>'Counter outlet heights now count from a '+inch(c)+' counter.',
      spots:'Spots you set on site',goPart:n=>'Part '+n,
      wallJump:'Tap a wall to open its part.',
      breaker:'Breaker',
      fromNE:'from the NE corner',westOfFridge:'west of the fridge wall',northOfSink:'north of the sink wall',outFromSouth:'out from the south wall',
      decideOnSite:'Decide on site',
      /* The Dining Subpanel widget (Parts 1 to 7). */
      pw:'Dining Subpanel',fromDining:'seen from the dining room',
      exitWords:{bottom:'Bottom: down the panel bay',bundle:'Top, in the bundle by the north stud: up to the attic',top8:'Top: up to the attic light box'},
      /* Part 1: the conduit row above the panel and the check before Part 2 (Guided and Builder Part 1 check words). */
      attic:{t1:'each conduit to its own box',t2:'on a board across the joists',panel:'Dining Subpanel',plate:'top plate',south:'South',north:'North'},
      atticFig:'Above the panel, from the dining room: four empty conduits, each to its own box on a board across the joists; C sits higher than B so both boxes fit; the kitchen light box at the north end',
      atticCap:'A: 11 to 14, later. B: the roomiest, for the future range. C and D: spares. 8: the kitchen light box.',
      p1Check:'Check before moving on.',clearTicks:'Clear these ticks',
      p1Ticks:['Every space labeled 1 to 20.','Bottom knockouts marked: 1, 2A, 3, 4 and 5.','Top knockouts marked: the bundle (2B, 6, 7) and 8.','Four conduits, A to D, a pull string in each.','Each conduit in its own covered box; B marked for the future range.','Fire caulk in every top plate hole; the steel strap on.'],
      cornerQ:'Can the corner be drilled?',cornerNo:'Stop and tell the owner. No notching, no new route.',cornerStopped:'The corner is on hold: no pulls through it until the owner decides.',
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
      partHold:{fridge:'Panel strip on this wall: no box and no screw 13″ to 27 1/2″ from the SE corner, from 53″ up.',panel:'The feeder side entry is on hold: never through the back of the panel.'},
      cornerShort:'Inside SE corner: 0″ for both walls. Mark “SE 0” on tape.',
      everyWall:'Every wall',
      closeWalls:[
        ['Dining Subpanel',['Snap-in connector in each knockout.','Cable ends coiled 36″ and labeled.','Fire caulk in top plate holes.','Nothing screwed into the panel strip.']],
        ['Fridge wall',['Circuits 1 and 3 level in own holes, 24″–34″, 2″ from 30″ row.','Plates on close holes and behind cabinet rails.']],
        ['South wall',['30″ row level through SE corner; 3 cables/hole, no foam.','South 1 and East 1 add up to 48″ or less.','Under-sink box east of drain, not behind dishwasher.']],
        ['Range wall',['West 1 and West 2 set flush for tile.','Range box low in right base, near range side.','Conduit empty with pull string; metal box covered.']],
        ['Attic',['Bundle unbroken: no attic box or splice on range run.','Joist holes mid-height, out of bearing ends.','Guard strips by hatch and walkway.']]
      ],
      closeEvery:['Each box in range; mark on stud.','Six counter outlets one height, horizontal.','Box fronts set for finish (tile on range wall).','Nail plates on close holes; staples near boxes.','Labels on both ends of every cable.','Photos: walls, boxes, corner, panel and attic bundle.'],
      closeWrong:'Do not cover it. Fix it, or ask the owner.',
      tipDefault:'Start at the suggested spot; move only if something is in the way.',
      e1High:'Too far from the corner: with South 1 the two must add up to 48″ or less.',
      refLow:'Keep the fridge outlet in the north half so it can be reached.',
      stripTip:'Panel strip: no box, no screw.',
      heightHigh:'Above the plan range: the six counter outlets share one height, 6″ to 12″ above the counter.',
      notedTip:'Noted on this screen; the owner decides. Nothing on the drawing changes.'
    },
    es:{
      part:'Parte',tabs:['Inicio','Subtablero del comedor','Muro del refri','Muro sur (tarja)','Muro oeste de la estufa','Luces de la cocina','Antes de cerrar los muros','Dispositivos después de cerrar','Decisiones y modelos'],
      soon:'sigue después',
      subs:{'1.1':'1.1 Acomodo del subtablero','1.2':'1.2 Los cuatro tubos y las cajas del ático','2.1':'2.1 Contactos de cubierta','2.2':'2.2 Contacto del refri y recorridos','3.1':'3.1 Plan y hilera','3.2':'3.2 A través de la esquina','3.3':'3.3 Cajas del muro de la tarja','4.1':'4.1 Contactos de cubierta','4.2':'4.2 Detrás de la estufa','4.3':'4.3 Contacto de la estufa y ático'},
      subNav:'Secciones de esta parte',
      chips:'Toca un cable para seguirlo',showAll:'Ver todos los cables',cableA:'cable A',cableB:'cable B',
      useStart:'Usar sugerido',notSet:'Sin marcar',suggested:'sugerido',
      along:{east:'Desde la esquina SE',south:'Desde la esquina SE',west:'Desde el quiebre'},
      upFloor:'Sobre el piso',overCounter:'Sobre la cubierta',runUp:'Altura sobre el piso terminado',
      upShort:'arriba',
      fromCorner:'desde la esquina SE',fromStep:'al norte del quiebre',aboveCounter:'sobre la cubierta',aboveFloor:'sobre el piso terminado',fromSub:'desde el subpiso',
      onCounter:c=>'con una cubierta de '+inch(c),
      rangeLimits:'Rango y límites',whatSets:'Qué fija el límite',startAt:'Para empezar',startShort:'Inicio',who:'Quién lo decide',
      ok:'Bien',out:'Fuera de rango',unset:'Sin marcar',
      counterCheck:'Revisión de la cubierta',usingSuggested:'Los puntos sin marcar cuentan en su punto sugerido.',
      quick:'Revisión rápida',qWhat:'Punto',qRange:'Rango',qNow:'Ahora',qMark:'Marca',
      boxSheet:'Caja',close:'Cerrar',faces:'Posición',joins:'Qué se une aquí',device:'Dispositivo',why:'Por qué aquí',height:'Altura',distance:'A lo largo del muro',
      ownerTitle:'Decisión de la propietaria, pendiente',ownerShort:'Pendiente',ownerNote:'Anotado en esta pantalla; decide la propietaria.',sameWay:'Se instala ahora en los dos casos',other:'Otra cosa: escríbela',otherPh:'Escribe la otra opción',
      steps:'Pasos',equip:'Equipo y suministros',checklist:'Lista de revisión en obra',manuals:'Manuales',guided:'Abrir la página del Plan guiado',
      sheetLabels:{'g-go0-floor':'Piso y decisiones','g-go1-split':'Dividir y solera','g-go1-stage2':'Tubos y cajas del ático','g-go2-holes':'Barrenos y cables','g-go3-boxes':'Cajas e hilera','g-go3-pull':'Jalar y revisar','g-go4-boxes':'Cajas y ático','g-go4-runs':'Recorrido y jalar','g-go5-boxes':'Entrada y techo','g-go5-pull':'Ático y cables','g-go7-outlets':'Refri, tarja y estufa','g-go7-lights':'Atenuadores y pruebas'},
      prices:'Los precios que escribas se quedan en esta pantalla.',item:'Material',qty:'Cant.',price:'Precio c/u',total:'Total',partTotal:'Total de la parte',plan:'plano',placed:(a,b)=>a+' puestas de '+b,
      appliance:'Aparato',cable:'Cable',volts:'120 V',amps:a=>a+' A',ownCircuit:'su propio circuito',
      watch:'Cuidado',photo:'Foto: la cinta se lee en la foto; se pide, no es obligatoria.',
      yes:'Sí',no:'No',
      floorQ:'¿Ya está puesto el piso terminado?',floorNoTip:'Marca cada caja desde el subpiso a la altura del plano más t.',floorYesTip:'Mide cada altura desde el piso terminado.',
      tQ:'Espesor del piso terminado t (mide una muestra)',tHint:'aprox. 3/4',counterQ:'¿Qué tan alta es la cubierta?',counterHint:'36',inches:'pulgadas',
      counterTip:c=>'Las alturas de los contactos de cubierta cuentan ahora desde una cubierta de '+inch(c)+'.',
      spots:'Puntos que fijas en obra',goPart:n=>'Parte '+n,
      wallJump:'Toca un muro para abrir su parte.',
      breaker:'Pastilla',fromNE:'desde la esquina NE',
      /* Spanish only where the plan already has the words (guided-words-es.js, builder-es.html, the lines above);
         a key left out shows in English until the Spanish pass at publish (English first). */
      pw:'Subtablero del comedor',fromDining:'visto desde el comedor',
      exitWords:{bottom:'Abajo: por el hueco del subtablero'},
      attic:{t1:'cada tubo a su propia caja',t2:'en una tabla sobre las viguetas',panel:'Subtablero',plate:'solera superior',south:'Sur',north:'Norte'},
      atticFig:'Arriba del subtablero, visto desde el comedor: cuatro tubos vacíos, cada uno a su propia caja en una tabla atravesada sobre las viguetas; C va más arriba que B para que quepan las dos cajas; la caja de luces de la cocina en el extremo norte',
      atticCap:'A: 11 a 14, después. B: el más amplio, para la futura estufa. C y D: de reserva. 8: la caja de luces de la cocina.',
      p1Check:'Revisa antes de seguir.',
      p1Ticks:['Cada espacio rotulado del 1 al 20.'],
      cornerQ:'¿Se puede barrenar la esquina?',cornerNo:'Para y avísale a la propietaria. Sin muescas, sin ruta nueva.',cornerStopped:'La esquina está en pausa: no se jala nada por ahí hasta que decida la propietaria.',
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
      partHold:{fridge:'Franja del subtablero en este muro: sin cajas ni tornillos de 13″ a 27 1/2″ desde la esquina SE, de 53″ para arriba.',panel:'La entrada lateral del alimentador está en pausa: nunca por atrás del subtablero.'},
      cornerShort:'Esquina SE interior: 0″ para ambos muros. Marca “SE 0” con cinta.',
      everyWall:'Todos los muros',
      closeWalls:[
        ['Subtablero del comedor',['Conector de presión en cada ponchado.','Cables enrollados 36″ y etiquetados.','Sellador contra fuego en solera superior.','Nada atornillado en la franja del subtablero.']],
        ['Muro del refri',['Circuitos 1 y 3 a nivel, 24″–34″, a 2″ de fila 30″.','Placas en barrenos cercanos y tras rieles de gabinete.']],
        ['Muro sur',['Fila 30″ a nivel en esquina SE; 3 cables/barreno, sin espuma.','Sur 1 y Este 1 suman 48″ o menos.','Caja bajo tarja al este del desagüe, no tras lavavajillas.']],
        ['Muro de la estufa',['Oeste 1 y Oeste 2 al ras del azulejo.','Caja de estufa abajo en gabinete derecho, junto a estufa.','Tubo EMT vacío con cordón guía; caja metálica tapada.']],
        ['Ático',['Paquete sin cortes ni empalmes hacia la estufa.','Barrenos de vigueta a media altura, fuera de apoyos.','Listones guardacables junto a escotilla y pasillo.']]
      ],
      closeEvery:['Cada caja en rango; medida en el montante.','Seis contactos de cubierta a una altura, horizontales.','Frentes listos para acabado (azulejo en estufa).','Placas en barrenos cercanos; grapas cerca de cajas.','Etiquetas en ambos extremos de cada cable.','Fotos: muros, cajas, esquina, subtablero y paquete del ático.'],
      closeWrong:'No lo tapes. Corrígelo o pregunta a la propietaria.',
      tipDefault:'Empieza en el punto sugerido; muévete solo si algo estorba.',
      e1High:'Muy lejos de la esquina: con Sur 1 los dos deben sumar 48″ o menos.',
      refLow:'Deja el contacto del refri en la mitad norte para que se alcance.',
      stripTip:'Franja del subtablero: sin cajas, sin tornillos.',
      heightHigh:'Arriba del rango del plano: los seis contactos de cubierta van a una sola altura, de 6″ a 12″ sobre la cubierta.',
      notedTip:'Anotado en esta pantalla; decide la propietaria. El dibujo no cambia.'
    }
  };
  /* A Spanish key not written yet falls back to the English (objects and lists key by key, item by item). */
  (function fill(es,en){for(const k of Object.keys(en)){
    if(es[k]==null)es[k]=en[k];
    else if(Array.isArray(en[k])&&Array.isArray(es[k]))en[k].forEach((x,i)=>{if(es[k][i]==null)es[k][i]=x;});
    else if(en[k]&&typeof en[k]==='object'&&!Array.isArray(en[k]))fill(es[k],en[k]);}})(UI.es,UI.en);
  const S={lang:'en',step:0,sub:{},floorDown:null,t:null,counter:null,v:{},choice:{},note:{},price:{},qty:{},
    circuit:null,box:null,last:null,tip:'',stud:{}};
  /* Ticks stay on this device (localStorage), every part's list in one store; a tab's earlier ticks carry over once. */
  let checks={};
  try{checks=JSON.parse(localStorage.getItem('ke-r14-checks')||sessionStorage.getItem('ke-r14-checks')||'{}')||{};}catch(_){}
  const saveChecks=()=>{try{localStorage.setItem('ke-r14-checks',JSON.stringify(checks));}catch(_){}};
  /* The widget's open or folded state: Parts 1, 6, 7 open by default; compact bar on Parts 2–5 folds the diagram
     until a circuit chip, the toggle, or a box/run on the drawing is tapped. User toggles persist in localStorage. */
  let pwPref=null,pwForce=null;
  try{const v=localStorage.getItem('ke-pw-open');if(v==='0'||v==='1')pwPref=v==='1';}catch(_){}
  function isPwOpen(list){
    if(pwForce!=null)return pwForce;
    if(pwPref!=null)return pwPref;
    return (list&&list.length>3)||false;
  }
  let DATA=null,HOST=null,onStep=null;
  const L=()=>UI[S.lang]||UI.en;
  const Wd=id=>((GUIDED[S.lang]||GUIDED.en||{})[id])||{h1:'',intro:'',blocks:[],tables:[],notes:[],with:[]};
  const blk=(id,i)=>Wd(id).blocks[i]||{h:'',list:[],text:'',items:[],calls:[]};
  const lines=s=>String(s||'').split('\n').filter(Boolean);
  const noBox=s=>String(s).replace(/^☐\s*/,'');

  /* ---------- The parts, in the owner's order (Guided R14.2 numbering, every Guided sheet reachable from its part). ---------- */
  const PARTS=[
    {id:'start',link:'g-go0-start',sheets:['g-go0-start','g-go0-floor']},
    {id:'panel',link:'g-go1-panel',sheets:['g-go1-panel','g-go1-split','g-go1-stage2'],subs:['1.1','1.2'],circuits:['1','2','3','4','5','6','7','8']},
    {id:'fridge',link:'g-go2-boxes',sheets:['g-go2-boxes','g-go2-holes'],subs:['2.1','2.2'],circuits:['1','3']},
    {id:'south',link:'g-go3-plan',sheets:['g-go3-plan','g-go3-boxes','g-go3-pull'],subs:['3.1','3.2','3.3'],circuits:['2A','4','5']},
    {id:'range',link:'g-go4-plan',sheets:['g-go4-plan','g-go4-boxes','g-go4-runs'],subs:['4.1','4.2','4.3'],circuits:['2B','6','7']},
    {id:'lights',link:'g-go5-run',sheets:['g-go5-run','g-go5-boxes','g-go5-pull'],circuits:['8']},
    {id:'close',link:'g-go6-check',sheets:['g-go6-check'],circuits:['1','2','3','4','5','6','7','8']},
    {id:'devices',link:'g-go7-devices',sheets:['g-go7-devices','g-go7-outlets','g-go7-lights'],circuits:['1','2','3','4','5','6','7','8']},
    {id:'decisions',link:'g-go8-models',sheets:['g-go8-models']}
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
    const r12=c('runs12');
    return {
      counterH:{ctl:'counterH',min:c('counterH').min,max:c('counterH').max,start:c('counterH').start,lo:0,hi:24,kind:'over'},
      E1:{ctl:'E1',min:c('E1').min,max:c('E1').max,start:c('E1').start,lo:0,hi:54,kind:'along',wall:'east'},
      E2:{ctl:'E2',min:c('E2').min,max:c('E2').max,start:c('E2').start,lo:0,hi:54,kind:'along',wall:'east'},
      'REF-1':{ctl:'REF-1',min:c('REF-1').min,max:c('REF-1').max,start:c('REF-1').start,lo:54,hi:82,kind:'along',wall:'east'},
      'REF-1:h':{ctl:'REF-1',min:c('REF-1').hmin,max:c('REF-1').hmax,start:c('REF-1').hstart,lo:30,hi:69.75,kind:'up'},
      r1:{ctl:'runs12',min:r12.min,max:r12.max,start:r12.start1,lo:12,hi:60,kind:'run',circuit:1},
      r2:{ctl:'runs12',min:r12.min,max:r12.max,start:r12.start2,lo:12,hi:60,kind:'run',circuit:2},
      S1:{ctl:'S1',min:c('S1').min,max:c('S1').max,start:c('S1').start,lo:0,hi:72,kind:'along',wall:'south'},
      S2:{ctl:'S2',min:c('S2').min,max:c('S2').max,start:c('S2').start,lo:0,hi:72,kind:'along',wall:'south'},
      'DW-GD':{ctl:'DW-GD',min:c('DW-GD').min,max:c('DW-GD').max,start:c('DW-GD').start,lo:72,hi:102,kind:'along',wall:'south'},
      'DW-GD:h':{ctl:'DW-GD',min:c('DW-GD').hmin,max:c('DW-GD').hmax,start:c('DW-GD').hstart,lo:6,hi:30,kind:'up'},
      row:{ctl:'row',min:c('row').min,max:c('row').max,start:c('row').start,lo:20,hi:40,kind:'run'},
      W1:{ctl:'W1',min:c('W1').min,max:c('W1').max,start:c('W1').start,lo:0,hi:18,kind:'along',wall:'west'},
      W2:{ctl:'W2',min:c('W2').min,max:c('W2').max,start:c('W2').start,lo:48,hi:66.25,kind:'along',wall:'west'},
      'RG-CAB':{ctl:'RG-CAB',min:c('RG-CAB').min,max:c('RG-CAB').max,start:c('RG-CAB').start,lo:48,hi:66.25,kind:'along',wall:'west'},
      'RG-CAB:h':{ctl:'RG-CAB',min:c('RG-CAB').hmin,max:c('RG-CAB').hmax,start:c('RG-CAB').hstart,lo:6,hi:30,kind:'up'},
      cutB:{ctl:'cutB',min:c('cutB').min,max:c('cutB').max,start:c('cutB').start,lo:36,hi:70,kind:'run'},
      /* Part 5, the lights: limits from the go-lights.js FIELD words (entry box 4 to 10 from the NE corner; the main
         light within 6 of its start; the pendant 12 to 14 out from the south wall, never moved along it); starts from
         the plan data (fromPlan). */
      'LT-ENTRY':{ctl:'LT-ENTRY',min:4,max:10,start:6,lo:0,hi:24,kind:'plan',words:'fromNE'},
      'LT-MAIN:x':{ctl:'LT-MAIN',min:52,max:64,start:58,lo:40,hi:76,kind:'plan',words:'westOfFridge',move:6},
      'LT-MAIN:y':{ctl:'LT-MAIN',min:69,max:81,start:75,lo:57,hi:93,kind:'plan',words:'northOfSink',move:6},
      'LT-PEND':{ctl:'LT-PEND',min:12,max:14,start:13,lo:6,hi:24,kind:'plan',words:'outFromSouth'}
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
    const sw=dev('SW-ENTRY'),lm=dev('L1-MAIN'),pd=dev('T1-T2-T3');
    if(sw&&fin(sw.station_in))sl['LT-ENTRY'].start=sw.station_in;
    if(lm&&fin(lm.east_west_x_in)){const s=sl['LT-MAIN:x'];s.start=lm.east_west_x_in;s.min=s.start-s.move;s.max=s.start+s.move;}
    if(lm&&fin(lm.south_north_y_in)){const s=sl['LT-MAIN:y'];s.start=lm.south_north_y_in;s.min=s.start-s.move;s.max=s.start+s.move;}
    if(pd&&fin(pd.offset_from_south_wall_in))sl['LT-PEND'].start=pd.offset_from_south_wall_in;
    return sl;
  }
  const isSet=k=>fin(S.v[k]);
  const eff=k=>isSet(k)?S.v[k]:(SL[k]?SL[k].start:NaN);
  const counterTop=()=>fin(S.counter)?S.counter:(DATA&&DATA.room_geometry_in&&DATA.room_geometry_in.counter_height_aff)||36;
  const subT=()=>S.floorDown===false&&fin(S.t)?S.t:null;
  const COUNTER_BOXES=['E1','E2','S1','S2','W1','W2'];
  function boxH(id){
    if(COUNTER_BOXES.includes(id))return counterTop()+eff('counterH');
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
        const sent=x=>x.split(/\s+/).length>24?(x.match(/[^.!?]+[.!?]+(?:\s+|$)|[^.!?]+$/g)||[x]):[x];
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
    /* One tick per printed line: a line is never split into two ticks. */
    /* A long line keeps its one tick and shows as short sentences under it. */
    const text=x=>{const parts=items([x]);return parts.length>1?'<div class="ke-tick-text">'+parts.map(p=>'<p>'+itemHtml(p)+'</p>').join('')+'</div>':'<span>'+itemHtml(x)+'</span>';};
    return '<ul class="ke-ticks"'+(attrs?' '+attrs:'')+'>'+(list||[]).map(x=>noBox(x).replace(/\n/g,' ')).map((x,i)=>{const id=prefix+'-'+i;return '<li><label><input type="checkbox" data-tick="'+id+'"'+(checks[id]?' checked':'')+'> '+text(x)+'</label></li>';}).join('')+'</ul>';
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
  const BOXITEM={E1:['g-go2-boxes',0,0],E2:['g-go2-boxes',0,1],'REF-1':['g-go2-boxes',0,2],S1:['g-go3-boxes',0,0],S2:['g-go3-boxes',0,1],'DW-GD':['g-go3-boxes',0,2],
    W1:['g-go4-plan',0,0],W2:['g-go4-plan',0,1],'RG-CAB':['g-go4-boxes',0,0],'HD-1':['g-go4-boxes',0,1],FR:['g-go4-boxes',0,2]};
  const DEVROWS={E1:[0],E2:[1],'REF-1':[2],S1:[3],S2:[4],'DW-GD':[5,6],W1:[7],W2:[8],'RG-CAB':[9],'HD-1':[10],FR:[11]};
  const BOXCIRCUIT={E1:'1',E2:'1','REF-1':'3',S1:'2A',S2:'2A','DW-GD':'4 5',W1:'2B',W2:'2B','RG-CAB':'6','HD-1':'7',FR:''};
  function boxItem(id){const p=BOXITEM[id];if(!p)return '';const b=blk(p[0],p[1]);return (b.items&&b.items[p[2]])||(b.list&&b.list[p[2]])||'';}
  function boxName(id){return (lines(boxItem(id))[0]||'').split(/[,.:]/)[0].trim();}

  /* ---------- Circuits: the breaker space, the way the cable leaves the panel, the boxes it feeds in order ----------
     Boxes: plan data planned_wire_routes to_node (circuit 1 East 1 then East 2; 2 cable A South 1 then South 2, cable B
     West 1 then West 2; 3 the fridge outlet; 4 and 5 the under-sink box; 6 the range outlet in the right base; 7 the hood
     box; 8 the attic light box, the entry box, then the main light and the pendant). Exits: the R14.2 Part 1 panel
     schedule (Bottom / Top, read from the Builder table in #ke-guided) and panel front: cable B of 2, 6 and 7 leave the
     top together in the bundle beside the north stud; 8 has its own knockout. Light names: Guided Part 5 sheets. */
  const CIRC={'1':['E1','E2'],'2A':['S1','S2'],'2B':['W1','W2'],'3':['REF-1'],'4':['DW-GD'],'5':['DW-GD'],'6':['RG-CAB'],'7':['HD-1'],'8':['L0','L1','L2','L3']};
  const BUNDLE=['2B','6','7'];
  const SEL='#c2410c';
  const legs=c=>c==='2'?['2A','2B']:c?[c]:[];
  const spaceOf=c=>Number(String(c).replace(/[AB]$/,''));
  /* A run or box of circuit c lights when the selection is c, or 2 and c is one of its two cables. */
  const runOn=(sel,c)=>!!sel&&legs(sel).includes(c);
  const prow=n=>(((GUIDED[S.lang]||GUIDED.en).panel||{rows:[]}).rows||[]).find(x=>x[0]===String(n));
  function exitOf(c){
    if(/A$/.test(c))return 'bottom';if(BUNDLE.includes(c))return 'bundle';
    const r=((GUIDED.en.panel||{rows:[]}).rows||[]).find(x=>x[0]===String(spaceOf(c)));
    return r&&/^Bottom/i.test(r[3])?'bottom':'top8';
  }
  const labelHead=s=>{const t=String(s||'').split(/[,.:]/)[0].trim();return t?t.charAt(0).toUpperCase()+t.slice(1):'';};
  const lightNames=()=>[
    labelHead((blk('g-go5-run',0).calls||[])[0]),
    labelHead((blk('g-go5-boxes',0).items||[])[0]),
    labelHead((blk('g-go5-boxes',1).items||[])[0]),
    labelHead((blk('g-go5-boxes',1).items||[])[1])
  ];
  const boxLabel=id=>/^L\d$/.test(id)?(lightNames()[Number(id[1])]||''):boxName(id);
  /* Short name for a chip: the panel label without its note in brackets ("Counter #1", "Fridge"). */
  const shortName=c=>String(((GUIDED[S.lang]||GUIDED.en).spaces||[])[spaceOf(c)-1]||'').replace(/\s*\(.*\)\s*$/,'');
  /* On a part whose chips list breaker 2 whole, a tap on cable A or B selects 2. */
  function pickCircuit(c){const list=PARTS[S.step].circuits||[];if(list.includes(c))return c;const b=String(spaceOf(c));return list.includes(b)?b:c;}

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
    /* The selected circuit is drawn thick and orange, the panel widget's colour; every other run fades. */
    const sel=S.circuit,isSel=runOn(sel,circuit),on=!sel||isSel,col=isSel?SEL:PAPER.run;
    let s='<g class="ke-run u4-svg-clickable'+(isSel?' is-sel':'')+'" data-run="'+circuit+'" role="button" tabindex="0" aria-label="'+esc(circuitName(circuit))+'" opacity="'+(on?1:0.25)+'">'+
      '<path d="'+d+'" fill="none" stroke="transparent" stroke-width="14"/>'+
      '<path d="'+d+'" fill="none" stroke="'+col+'" stroke-width="'+(isSel?5:2.6)+'" stroke-linejoin="round"/>';
    if(label){const p=label;s+='<circle cx="'+r1(F.X(p[0]))+'" cy="'+r1(F.Y(p[1]))+'" r="15" fill="#ffffff" stroke="'+col+'" stroke-width="'+(isSel?2.8:1.8)+'"/>'+T(F.X(p[0]),F.Y(p[1])+6.5,String(circuit),'ke-t ke-num');}
    return s+'</g>';
  }
  /* A box symbol: sideways (counter outlets), upright, or a 2-gang square. */
  function box(F,id,label,shape,labelAt){
    const s=boxS(id),z=boxH(id);if(!fin(s)||!fin(z))return '';
    const set=isFixedBox(id)||isBoxSet(id);
    const w=shape==='side'?4:shape==='two'?4:2.25,hh=shape==='side'?2.25:shape==='two'?4:4;
    const x=F.X(s)-w*F.K/2,y=F.Y(z)-hh*F.K/2;
    const circ=BOXCIRCUIT[id]||'',onC=!S.circuit||circ.split(' ').some(c=>runOn(S.circuit,c));
    const ring=S.circuit&&onC?'<circle cx="'+r1(F.X(s))+'" cy="'+r1(F.Y(z))+'" r="'+r1(Math.max(w,hh)*F.K*0.9)+'" fill="none" stroke="'+SEL+'" stroke-width="3"/>':'';
    const sel=S.box===id?'<rect x="'+r1(x-6)+'" y="'+r1(y-6)+'" width="'+r1(w*F.K+12)+'" height="'+r1(hh*F.K+12)+'" fill="none" stroke="#1f5f7a" stroke-width="2.4"/>':'';
    const lab=labelAt||[0,-1];
    /* A wider invisible hit area so a thumb can tap the box. */
    const hit='<rect x="'+r1(x-14)+'" y="'+r1(y-14)+'" width="'+r1(w*F.K+28)+'" height="'+r1(hh*F.K+28)+'" fill="transparent"/>';
    return '<g class="ke-box u4-svg-clickable" data-box="'+id+'" role="button" tabindex="0" aria-label="'+esc(label)+'" opacity="'+(onC?1:0.35)+'">'+hit+ring+sel+
      '<rect x="'+r1(x)+'" y="'+r1(y)+'" width="'+r1(w*F.K)+'" height="'+r1(hh*F.K)+'" fill="'+(set?PAPER.ink:'#ffffff')+'" stroke="'+PAPER.ink+'" stroke-width="2"'+(set?'':' stroke-dasharray="4 3"')+'/>'+
      T(F.X(s)+lab[0],lab[1]<0?F.Y(z)-30:F.Y(z)+44,label,'ke-t ke-boxlab')+'</g>';
  }
  const isFixedBox=id=>id==='HD-1'||id==='FR';
  function isBoxSet(id){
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
  function datums(F,left,right){return T(18,24,left,'ke-t datum','start')+T(F.W-24,24,right,'ke-t datum','end');}
  function svgOpen(F,label,cls){return '<svg class="ke-svg '+(cls||'')+'" viewBox="0 0 '+r1(F.W)+' '+r1(F.H)+'" role="img" aria-label="'+esc(label)+'" preserveAspectRatio="xMidYMid meet">';}
  /* Drag handles live in their own group, so a redraw never removes the handle being dragged. Each one sits on what
     it moves: a ring round a box (arrows left and right to slide it along the wall; up and down too for a box with a
     height range) or a ring on a run line, beside the line's circuit number. A tap without a drag opens the box. */
  function handleAt(key,x,y,o){
    o=o||{};const s=SL[key],dirs=o.dirs||'h',set=isSet(key)||(o.key2&&isSet(o.key2));
    const tri=a=>{const c=Math.cos(a),n=Math.sin(a),r=23,k=7;return '<path d="M'+r1(c*(r+k))+' '+r1(n*(r+k))+' L'+r1(c*r-n*k)+' '+r1(n*r+c*k)+' L'+r1(c*r+n*k)+' '+r1(n*r-c*k)+' z" fill="'+PAPER.handle+'"/>';};
    const angs=dirs==='h'?[0,Math.PI]:dirs==='v'?[Math.PI/2,-Math.PI/2]:[0,Math.PI,Math.PI/2,-Math.PI/2];
    return '<g class="ke-handle u4-drag-move" data-key="'+key+'"'+(o.key2?' data-key2="'+o.key2+'"':'')+(o.box?' data-hbox="'+o.box+'"':'')+' data-value="'+(isSet(key)?S.v[key]:'')+'" role="slider" tabindex="0" aria-label="'+esc(quickName(key)+(o.key2?' · '+quickName(o.key2):''))+'" aria-valuemin="'+s.lo+'" aria-valuemax="'+s.hi+'" aria-valuenow="'+(isSet(key)?S.v[key]:s.start)+'" transform="translate('+r1(x)+' '+r1(y)+')">'+
      '<circle r="36" fill="transparent"/><circle r="18" fill="none" stroke="'+PAPER.handle+'" stroke-width="'+(set?3.4:2.4)+'"'+(set?'':' stroke-dasharray="5 3"')+'/>'+angs.map(tri).join('')+'</g>';
  }
  const boxHandle=(F,id,key2)=>handleAt(id,F.X(eff(id)),F.Y(boxH(id)),{box:id,key2,dirs:key2?'hv':'h'});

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
    /* The drilled row (part 3) runs from the panel bay to the corner: cable A, 4 and 5. */
    const rz=eff('row');
    s+=Ln(F.X(bay),F.Y(strip.aff_bottom_in),F.X(bay),F.Y(rz),PAPER.row,' stroke-width="2" stroke-dasharray="7 4"')+Ln(F.X(bay),F.Y(rz),F.X(0),F.Y(rz),PAPER.row,' stroke-width="2" stroke-dasharray="7 4"');
    s+=T(F.X(1),F.Y(rz)+24,(S.lang==='es'?'Hilera ':'Row ')+inch(rz)+' · A, 4, 5','ke-t ke-small','end');
    /* Circuit 1: panel bay south to East 1, East 1 north to East 2. Circuit 3: panel bay north to the fridge box. */
    const a=eff('r1'),b=eff('r2'),e1=eff('E1'),e2=eff('E2'),rf=eff('REF-1'),h1=boxH('E1'),hr=boxH('REF-1');
    s+=run(F,[[bay-1,strip.aff_bottom_in],[bay-1,a],[e1,a],[e1,h1]],'1',[(bay+e1)/2,a]);
    s+=run(F,[[e1,a],[e2,a],[e2,h1]],'1');
    s+=run(F,[[bay+1,strip.aff_bottom_in],[bay+1,b],[rf,b],[rf,hr]],'3',[(bay+rf)/2+8,b]);
    s+=bands(F,ct,[{at:e1},{at:e2},{at:-eff('S1')}],[{from:0,to:54}]);
    s+=box(F,'E1',boxName('E1'),'side')+box(F,'E2',boxName('E2'),'side')+box(F,'REF-1',boxName('REF-1'),'up',[0,1]);
    s+=T(F.X(0),F.Y(0)+26,'SE 0″','ke-t ke-small','end')+T(F.X(54),F.Y(0)+26,'54″','ke-t ke-small');
    return s+datums(F,'← N','S →');
  }
  /* The ↕ handle of each run sits on its level stretch, clear of the run's number. */
  function eastHandles(F){
    return boxHandle(F,'E1')+boxHandle(F,'E2')+boxHandle(F,'REF-1')+handleAt('r1',F.X(29),F.Y(eff('r1')),{dirs:'v'})+handleAt('r2',F.X(44),F.Y(eff('r2')),{dirs:'v'});
  }
  /* ---------- South wall (part 3): face on, east on the left, the SE corner on the left. ---------- */
  function southArt(F){
    const g=DATA.room_geometry_in.walls.south,ct=counterTop();
    const z=id=>(g.zones_from_se_west_in||[]).find(x=>x.id===id)||{};
    const f=id=>(g.wall_features_from_se_west_in||[]).find(x=>x.id===id)||{};
    let s=R(F.m.l,F.Y(0),F.len*F.K,2,PAPER.ink,'none');
    for(const id of ['cab-s-corner','cab-s-trash','cab-s-sink','cab-s-filler']){const q=z(id);if(q.start_in!=null)s+=zrect(F,q.start_in,q.end_in,0,ct,PAPER.cab,PAPER.cabLine);}
    const dw=z('cab-s-dw');if(dw.start_in!=null)s+=zrect(F,dw.start_in,dw.end_in,0,ct-1.5,PAPER.app,PAPER.cabLine)+T(F.X((dw.start_in+dw.end_in)/2),F.Y(10),S.lang==='es'?'Lavavajillas':'Dishwasher','ke-t ke-small');
    s+=Ln(F.X(0),F.Y(ct),F.X(108),F.Y(ct),PAPER.ink,' stroke-width="2.4"');
    const w=f('south-window');if(w.start_in!=null)s+=zrect(F,w.start_in,w.end_in,w.sill_aff_in,w.head_aff_in,'#eef5f8',PAPER.open)+T(F.X((w.start_in+w.end_in)/2),F.Y(w.head_aff_in)+22,S.lang==='es'?'Ventana':'Window','ke-t ke-small');
    const d=f('rear-door');if(d.start_in!=null&&d.start_in<F.len)s+=zrect(F,d.start_in,d.end_in,0,d.height_aff_in,'none',PAPER.open,' stroke-dasharray="8 5"')+T(F.X((d.start_in+d.end_in)/2),F.Y(d.height_aff_in/2),S.lang==='es'?'Puerta trasera':'Rear door','ke-t ke-small');
    const ps=f('pie-safe-niche');if(ps.photo_scaled_start_in!=null)s+=zrect(F,ps.photo_scaled_start_in,ps.photo_scaled_end_in,ct,ps.aff_top_photo_in,'none',PAPER.cabLine,' stroke-dasharray="3 3"')+T(F.X((ps.photo_scaled_start_in+ps.photo_scaled_end_in)/2),F.Y(ps.aff_top_photo_in)-8,S.lang==='es'?'Muro nuevo sobre la alacena':'New cover wall','ke-t ke-small');
    const p=f('foam-pipe');if(p.station_in!=null)s+=Ln(F.X(p.station_in),F.Y(p.run_aff_in),F.X(p.run_end_in),F.Y(p.run_aff_in),PAPER.pipe,' stroke-width="3" stroke-dasharray="9 5"')+T(F.X(p.station_in)+4,F.Y(p.run_aff_in)+20,S.lang==='es'?'Tubo aprox. 20″: identifícalo':'Pipe about 20″: identify it','ke-t ke-small ke-pipe','start');
    s+=Ln(F.X(87),F.Y(ct)-4,F.X(87),F.Y(ct)+10,PAPER.muted,' stroke-width="2"')+T(F.X(87),F.Y(ct)-10,(S.lang==='es'?'Centro de la tarja ':'Sink center ')+'87″','ke-t ke-small');
    /* Cable A, 4 and 5 on one level row from the corner; A rises to South 1 then South 2, 4 and 5 drop into the under-sink box. */
    const rz=eff('row'),s1=eff('S1'),s2=eff('S2'),dg=eff('DW-GD'),hc=boxH('S1'),hd=boxH('DW-GD');
    s+=run(F,[[0,rz+0.75],[s1,rz+0.75],[s1,hc]],'2A',[8,rz+0.75]);
    s+=run(F,[[s1,rz+0.75],[s2,rz+0.75],[s2,hc]],'2A');
    s+=run(F,[[0,rz],[dg-1,rz],[dg-1,hd]],'4',[18,rz-4]);
    s+=run(F,[[0,rz-0.75],[dg+1,rz-0.75],[dg+1,hd]],'5',[28,rz-6]);
    s+=bands(F,ct,[{at:s1},{at:s2},{at:-eff('E1')}],[{from:0,to:72}]);
    s+=box(F,'S1',boxName('S1'),'side')+box(F,'S2',boxName('S2'),'side')+box(F,'DW-GD',boxName('DW-GD'),'two',[0,1]);
    s+=T(F.X(0),F.Y(0)+26,'SE 0″','ke-t ke-small','start')+T(F.X(72),F.Y(0)+26,'72″','ke-t ke-small')+T(F.X(F.len),F.Y(0)+26,inch(F.len),'ke-t ke-small','end');
    return s+datums(F,'← E','W →');
  }
  function southHandles(F){
    return boxHandle(F,'S1')+boxHandle(F,'S2')+boxHandle(F,'DW-GD','DW-GD:h')+handleAt('row',F.X(64),F.Y(eff('row')),{dirs:'v'});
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
    s+=Ln(F.X(fx.at),F.Y(F.top),F.X(fx.at),F.Y(fx.up+2),PAPER.muted,' stroke-width="4" stroke-dasharray="2 3"')+T(F.X(fx.at)-8,F.Y(60),S.lang==='es'?'Tubo vacío':'Empty conduit','ke-t ke-small','end');
    /* Cable B, 6 and 7 drop from the attic: B into West 1 then level to West 2; 6 into the range outlet in the right base; 7 to the hood box. */
    const w1=eff('W1'),w2=eff('W2'),cb=eff('cutB'),hw=boxH('W1'),cab=eff('RG-CAB'),hcab=boxH('RG-CAB');
    s+=run(F,[[w1,F.top],[w1,hw]],'2B',[w1+4,F.top-8]);
    s+=run(F,[[w1+1,hw],[w1+1,cb],[w2,cb],[w2,hw]],'2B');
    s+=run(F,[[cab,F.top],[cab,hcab]],'6',[cab-4,F.top-8]);
    s+=run(F,[[35.25,F.top],[35.25,84.5]],'7',[35.25,F.top-2]);
    s+=bands(F,ct,[{at:w1}],[{from:0,to:18}])+bands(F,ct,[{at:w2}],[{from:48,to:F.len}]);
    s+=box(F,'W1',boxName('W1'),'side')+box(F,'W2',boxName('W2'),'side')+box(F,'RG-CAB',boxName('RG-CAB'),'up',[0,1])+box(F,'HD-1',boxName('HD-1'),'side',[-70,-1])+box(F,'FR',boxName('FR'),'up',[-64,-1]);
    s+=T(F.X(0),F.Y(0)+26,(S.lang==='es'?'Quiebre ':'Step ')+'0″','ke-t ke-small','start');
    return s+datums(F,'← S','N →');
  }
  function westHandles(F){
    return boxHandle(F,'W1')+boxHandle(F,'W2')+boxHandle(F,'RG-CAB','RG-CAB:h')+handleAt('cutB',F.X(28),F.Y(eff('cutB')),{dirs:'v'});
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
    const se=P(0,0);
    s+=T(se[0]-6,se[1]+26,'SE 0″','ke-t ke-small','end');
    /* Part 7: each wall name opens its boxes below the plan. */
    if(mode==='devices'){const l=L();
      const lab=(w,n,wall,txt)=>{const p=P(w,n),on=S.wallTap===wall;return '<g class="ke-walltap u4-svg-clickable" data-wall-tap="'+wall+'" role="button" tabindex="0" aria-pressed="'+on+'" aria-label="'+esc(txt)+'"><rect x="'+r1(p[0]-92)+'" y="'+r1(p[1]-24)+'" width="184" height="36" fill="transparent"/>'+T(p[0],p[1],txt,'ke-t ke-jumplab'+(on?' ke-pwl-on':''))+'</g>';};
      s+=lab(46,46,'east',l.tabs[2])+lab(60,34,'south',l.tabs[3])+lab(62,96,'west',l.tabs[4])+lab(48,114,'north',l.tabs[5]);}
    s+=T(F.m.l+147*F.K/2,F.m.t-22,S.lang==='es'?'Norte ↑':'North ↑','ke-t ke-small');
    if(mode==='close'){
      const c=closeCounts();
      const put=(w,nn,k)=>{const p=P(w,nn);return T(p[0],p[1],L().closeCount(c[k][0],c[k][1]),'ke-t ke-small ke-count');};
      s+=put(36,60,1)+put(54,30,2)+put(100,70,3)+put(60,110,4);
    }
    if(mode==='devices')s+=planRuns(P);
    return '<defs><marker id="ke-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="'+SEL+'"/></marker></defs>'+s;
  }
  /* ---------- The Dining Subpanel widget drawing: the panel from the dining room, 8 units per inch both ways. ----------
     Box 14.30 W x 21.10 H (Eaton, the R14.2 Part 1 drawing). Spots across the top and bottom, in inches from the south
     (left) end, scaled off the Builder Part 1 panel front (goes.js panelFront, 16.08 px per inch, x0 245): 9 and 10
     (HVAC contractor) 0.87 and 1.12; conduit C (1-1/4 in) 2.61; conduit B (1-1/4 in) 7.15, the center; 8 at 11.75;
     conduit D (1 in) 12.69; the bundle (2B, 6, 7) 13.68, beside the north stud; conduit A (1 in) out the south side
     2.6 in below the top, through the stud, up 7 in south of the panel (Builder sheet 5). Bottom: 1 at 3.42, 2A 5.29,
     3 7.15, 4 9.02, 5 10.88. The 20 spaces are drawn in two columns, odd on the left, inside the box. */
  const PW={K:8,x0:64,y0:58,w:14.3,h:21.1,bottom:[['1',3.42],['2A',5.29],['3',7.15],['4',9.02],['5',10.88]],hvac:[0.87,1.12],
    C:2.61,B:7.15,D:12.69,eight:11.75,bundle:13.68,aDown:2.6,aOut:-7,studs:[[-1.6,-0.1],[14.4,15.9]]};
  function pwSvg(list){
    const P=PW,K=P.K,X=v=>P.x0+v*K,y0=P.y0,W=P.w*K,H=P.h*K,yb=y0+H,sel=S.circuit,GREY='#b3bcb9';
    const partHas=c=>list.some(x=>legs(x).includes(c)||x===c);
    /* exit state: sel (the selected cable), alt (the other cable of breaker 2), part (this part's), dim */
    const st=ids=>{const L1=legs(sel);if(ids.some(c=>L1.includes(c)))return (sel==='2A'||sel==='2B')&&!ids.includes(sel)?'alt':'sel';
      if(sel&&/^2[AB]$/.test(sel)&&ids.some(c=>/^2[AB]$/.test(c)))return 'alt';return ids.some(partHas)?'part':'dim';};
    const line=(x,y1,y2,state,w)=>{const c=state==='sel'||state==='alt'?SEL:state==='part'?PAPER.run:GREY;
      return Ln(x,y1,x,y2,c,' stroke-width="'+(state==='sel'?4:w||2.4)+'"'+(state==='alt'?' stroke-dasharray="4 3"':'')+(state==='dim'?' opacity="0.7"':''));};
    const arrow=(x,y,up,state)=>state==='sel'?'<path d="M'+r1(x-6)+' '+r1(y)+' L'+r1(x)+' '+r1(up?y-9:y+9)+' L'+r1(x+6)+' '+r1(y)+' z" fill="'+SEL+'"/>':'';
    let s='';
    for(const [a,b] of P.studs)s+=R(X(a),y0-46,(b-a)*K,H+60,'#efe4c8','#d2c094');
    s+=R(X(0),y0,W,H,'#f2f4f3',PAPER.ink,' stroke-width="2" rx="3"');
    /* the spaces: this part's kitchen spaces full, the others faded; the selected space filled orange */
    const selSp=sel?spaceOf(sel):0,cw=(W-18)/2,pitch=16.4,ch=14.6,top=y0+(H-10*pitch)/2+1;
    for(let n=1;n<=20;n++){
      const r=Math.floor((n-1)/2),c=(n-1)%2,x=X(0)+6+c*(cw+6),y=top+r*pitch,k=n<=8,on=n===selSp,mine=list.some(x=>spaceOf(x)===n);
      s+='<g class="ke-pw-sp" data-pw-space="'+n+'"'+(on?' data-on="1"':'')+' opacity="'+(on||mine?1:k?0.38:0.5)+'">'+
        R(x,y,cw,ch,on?SEL:k?'#ffffff':'#e3e7e5',on?SEL:k?PAPER.ink:'#c5ccc9',' stroke-width="'+(on?2:1)+'" rx="2"')+
        T(x+cw/2,y+ch-2.6,String(n),'ke-t ke-pwn'+(on?' ke-on':k?'':' ke-pwn-off'))+'</g>';
    }
    /* top: 9 and 10 (HVAC contractor), conduits C, B and D, A out the south side, 8, the bundle */
    for(const v of P.hvac)s+=Ln(X(v),y0,X(v),y0-12,GREY,' stroke-width="2.4"');
    const emt=(v,od,n)=>R(X(v)-od*K/2,y0-38,od*K,38,'#ffffff','#7d8b88',' stroke-width="1.4"')+T(X(v),y0-43,n,'ke-t ke-pwl');
    s+=emt(P.C,1.51,'C')+emt(P.B,1.51,'B')+emt(P.D,1.163,'D');
    const ya=y0+P.aDown*K,xa=X(P.aOut);
    s+='<path d="M'+r1(X(0))+' '+r1(ya)+' H'+r1(xa)+' V'+r1(y0-38)+'" fill="none" stroke="#7d8b88" stroke-width="'+r1(1.163*K+2)+'" stroke-linejoin="round"/>'+
      '<path d="M'+r1(X(0))+' '+r1(ya)+' H'+r1(xa)+' V'+r1(y0-38)+'" fill="none" stroke="#ffffff" stroke-width="'+r1(1.163*K-1)+'" stroke-linejoin="round"/>'+T(xa,y0-43,'A','ke-t ke-pwl');
    const s8=st(['8']);s+=line(X(P.eight),y0,y0-26,s8)+arrow(X(P.eight),y0-26,true,s8)+T(X(P.eight)-5,y0-8,'8','ke-t ke-pwl'+(s8==='sel'?' ke-pwl-on':''),'end');
    const sb=st(BUNDLE),xb=X(P.bundle);
    s+=[-2.6,0,2.6].map(d=>line(xb+d,y0,y0-30,sb,2)).join('')+R(xb-6,y0-8,12,8,'#ffffff',sb==='sel'||sb==='alt'?SEL:PAPER.ink,' stroke-width="1.4"')+arrow(xb,y0-30,true,sb);
    s+=Ln(xb+5,y0-30,X(P.studs[1][1])+4,y0-30,sb==='dim'?GREY:sb==='part'?PAPER.run:SEL,' stroke-width="1.2"')+T(X(P.studs[1][1])+6,y0-26,'2B 6 7','ke-t ke-pwl'+(sb==='sel'?' ke-pwl-on':''),'start');
    /* bottom: 1, 2A, 3, 4, 5 down the panel bay */
    P.bottom.forEach(([c,v],i)=>{const e=st([c]),y=yb+(i%2?54:38);s+=line(X(v),yb,yb+22,e)+(i%2?Ln(X(v),yb+22,X(v),y-13,'#b3bcb9',' stroke-width="1"'):'')+arrow(X(v),yb+22,false,e)+T(X(v),y,c,'ke-t ke-pwl'+(e==='sel'?' ke-pwl-on':''));});
    const vw=X(P.studs[1][1])+52,vh=yb+86;
    s+=T(vw/2,vh-8,L().fromDining,'ke-t ke-pwcap');
    return '<svg class="ke-svg ke-pw-svg" viewBox="0 0 '+r1(vw)+' '+r1(vh)+'" role="img" aria-label="'+esc(L().pw+', '+L().fromDining)+'">'+s+'</svg>';
  }
  /* ---------- Part 1.2: the row of boxes above the panel, from the dining room, 11 units per inch both ways ----------
     Builder sheet 5 (goes.js atticRow): the backer board across the joists, the top plate, the studs, the panel 0 to
     14.3 in; EMT C (1-1/4 in, its 6x6x4 box set higher), B (1-1/4 in, 6x6x4), D (1 in, 4-11/16 in); A (1 in) out the
     south side and up 7 in south of the panel to its 4-11/16 in box with a ring; 8 straight up and across to the
     kitchen light box (4-11/16 in) 18.5 in north of the panel's south end. */
  function atticArt(){
    const l=L(),a=l.attic,k=11,X=v=>130+k*v,dy=36,yp=250+dy,low=184+dy,hi=112+dy,on8=runOn(S.circuit,'8');
    let s=T(X(5.25),18,a.t1,'ke-t ke-small')+T(X(5.25),38,a.t2,'ke-t ke-small');
    s+=R(X(-11),40+dy,X(21.5)-X(-11),150,'#efe4c8','#b59a63',' stroke-width="1.2"');
    s+=R(X(-11),208+dy,X(21.5)-X(-11),16,'#e8d9b5','#7a5a2a',' stroke-width="1.2"')+T(X(15.9)+4,220+dy,a.plate,'ke-t ke-small','start');
    for(const [s0,s1] of [[-1.6,-0.1],[14.4,15.9]])s+=R(X(s0),224+dy,X(s1)-X(s0),86,'#efe4c8','#b59a63');
    s+=R(X(0),yp,X(14.3)-X(0),56,'#dfe9e2','#1d4945',' stroke-width="1.6" rx="3"')+T(X(7.15),yp+36,a.panel,'ke-t ke-small');
    const emt=(x,y1,y2,od)=>R(x-od*k/2,y1,od*k,y2-y1,'#fffefa','#35524d',' stroke-width="1.3"');
    const box=(x,sz,bot,n,ring,hl)=>{const w=sz*k;return R(x-w/2,bot-w,w,w,hl?'#fde7d9':'#e4e8e6',hl?SEL:'#35524d',' stroke-width="'+(hl?3:1.6)+'" rx="2"')+(ring?R(x-w/2+5,bot-w+5,w-10,w-10,'none','#69817b',' stroke-width="1" stroke-dasharray="3 2" rx="2"'):'')+T(x,bot-w/2+6,n,'ke-t ke-boxlab');};
    const xA=X(-7),xC=X(2.6),xB=X(7.15),xD=X(13.1),xL=X(18.5);
    s+=emt(xC,hi,yp,1.51)+emt(xB,low,yp,1.51)+emt(xD,low,yp,1.163);
    const ya=yp+2.6*k,d='M'+r1(X(0))+' '+r1(ya)+' H'+r1(xA)+' V'+low;
    s+='<path d="'+d+'" fill="none" stroke="#35524d" stroke-width="'+r1(1.163*k+2)+'" stroke-linejoin="round"/><path d="'+d+'" fill="none" stroke="#fffefa" stroke-width="'+r1(1.163*k-1)+'" stroke-linejoin="round"/>';
    const d8='M'+r1(X(11.8))+' '+yp+' V'+(196+dy)+' H'+r1(xL)+' V'+low;
    s+='<g class="ke-run u4-svg-clickable'+(on8?' is-sel':'')+'" data-run="8" role="button" tabindex="0" aria-label="'+esc(circuitName('8'))+'"><path d="'+d8+'" fill="none" stroke="transparent" stroke-width="14"/><path d="'+d8+'" fill="none" stroke="'+(on8?SEL:PAPER.run)+'" stroke-width="'+(on8?4.5:2.4)+'"/>'+box(xL,4.6875,low,'8',false,on8)+'</g>';
    s+=box(xA,4.6875,low,'A',true)+box(xB,6,low,'B')+box(xD,4.6875,low,'D')+box(xC,6,hi,'C');
    s+=T(X(0),326+dy,a.south,'ke-t ke-small','start')+T(X(14.3),326+dy,a.north,'ke-t ke-small','end');
    return {s,W:X(21.5)+100,H:334+dy+6};
  }
  /* ---------- Part 0: the SE corner from above, north up, true proportion: the zero for the fridge wall and the sink
     wall, the way to measure from it along each wall, the base cabinets that meet there and the panel strip behind the
     fridge wall (plan data room geometry). Equal x/y scale (4.4 u/in). ---------- */
  const F_CORNER=()=>frame(56,46,false,4.4,{l:20,r:68,t:26,b:44});
  function cornerArt(F){
    const g=DATA.room_geometry_in.walls,ez=(g.east.zones_from_se_north_in||[]),sz=(g.south.zones_from_se_west_in||[]);
    const P=(w,n)=>[F.X(56-w),F.Y(n)],l=L(),strip=(g.east.exclusion_zones||[])[0]||{s_from_se_start_in:13,s_from_se_end_in:27.5};
    const box=(w0,n0,w1,n1,fill)=>{const a=P(Math.min(56,w1),Math.min(46,n1)),b=P(w0,n0);return R(a[0],a[1],b[0]-a[0],b[1]-a[1],fill,PAPER.cabLine);};
    const eb=ez.filter(z=>/^cab-e/.test(z.id)).reduce((m,z)=>Math.max(m,z.end_in||0),46),sb=sz.filter(z=>/^cab-s/.test(z.id)).reduce((m,z)=>Math.max(m,z.end_in||0),56);
    let s=box(0,0,24,eb,PAPER.cab)+box(0,0,sb,24,PAPER.cab);
    const se=P(0,0),ne=P(0,46),sw=P(56,0);
    s+=Ln(se[0],se[1],ne[0],ne[1],PAPER.ink,' stroke-width="6" stroke-linecap="square"')+Ln(se[0],se[1],sw[0],sw[1],PAPER.ink,' stroke-width="6" stroke-linecap="square"');
    const a=P(-1,strip.s_from_se_start_in),b=P(-6,strip.s_from_se_end_in);s+=R(a[0],b[1],b[0]-a[0],a[1]-b[1],PAPER.strip,PAPER.stripLine);
    const q=P(3,34),r=P(38,3);
    s+='<defs><marker id="ke-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="'+SEL+'"/></marker></defs>';
    s+=Ln(q[0],se[1]-14,q[0],q[1],SEL,' stroke-width="4" marker-end="url(#ke-ar)"')+Ln(se[0]-14,r[1],r[0],r[1],SEL,' stroke-width="4" marker-end="url(#ke-ar)"');
    s+='<circle cx="'+r1(se[0])+'" cy="'+r1(se[1])+'" r="9" fill="'+SEL+'"/>'+T(se[0]+14,se[1]+30,'SE 0″','ke-t ke-pwl-on datum','end');
    s+=T(q[0]-12,q[1]+20,l.tabs[2],'ke-t ke-small','end')+T((se[0]+sw[0])/2,se[1]+36,l.tabs[3],'ke-t ke-small');
    s+=T(F.X(0)+4,20,S.lang==='es'?'Norte ↑':'North ↑','ke-t ke-small','start');
    return s;
  }
  /* ---------- Part 5: the kitchen lights on the plan, from above, north up (Guided Part 5 ceiling marks and runs) ----------
     Plan data: the entry box (SW-ENTRY, inches west of the NE corner), the main light (L1-MAIN, west of the fridge wall
     and north of the sink wall), the pendant (T1-T2-T3, on the sink center, inches out from the south wall); the attic
     light box sits above the panel, 5 in in from the fridge wall at the panel bay (Guided runs plan). The cables follow
     the Guided Part 5 order: 1 up from the panel to the attic box, 2 along above the fridge wall and down to the entry
     box, 3 and 4 from the entry box to the main light and the pendant, drawn square to the walls (the attic path, straight
     or diagonal, is set on site). Allowed zones: the entry box 4 to 10 in from the corner, the main light within 6 in,
     the pendant 12 to 14 in out (go-lights.js FIELD). */
  function lightSpots(){
    const dev=id=>((DATA.kitchen_devices||[]).find(d=>d.id===id)||{}),bay=(DATA.subpanel_dining&&DATA.subpanel_dining.kitchen_backside_station_from_se_model_in)||20.25;
    const pd=dev('T1-T2-T3'),sink=(pd.stations_from_se_in||[87])[0];
    return {attic:[5,bay],entry:[eff('LT-ENTRY'),126.25],main:[eff('LT-MAIN:x'),eff('LT-MAIN:y')],pend:[sink,eff('LT-PEND')],sink};
  }
  function ceilingArt(F){
    const P=(w,n)=>[F.X(147-w),F.Y(n)],pt=(w,n)=>P(w,n).map(r1).join(' '),lt=lightSpots(),names=lightNames();
    const isSel=runOn(S.circuit,'8'),col=isSel?SEL:PAPER.run,band='fill="rgba(47,107,63,0.25)" stroke="#2f6b3f" stroke-width="1.2"';
    let s=planArt(F,'lights');
    const zone=(w0,n0,w1,n1)=>{const a=P(w1,n1),b=P(w0,n0);return '<rect x="'+r1(a[0])+'" y="'+r1(a[1])+'" width="'+r1(b[0]-a[0])+'" height="'+r1(b[1]-a[1])+'" '+band+'/>';};
    const m0=SL['LT-MAIN:x'],m1=SL['LT-MAIN:y'],pe=SL['LT-PEND'],en=SL['LT-ENTRY'];
    s+=zone(en.min,124.25,en.max,126.25)+zone(m0.min,m1.min,m0.max,m1.max)+zone(lt.sink-2,pe.min,lt.sink+2,pe.max);
    const [ew]=lt.entry,ab=lt.attic;
    const d='M'+pt(-4,ab[1])+' L'+pt(ab[0],ab[1])+' L'+pt(ab[0],122.25)+' L'+pt(ew,122.25)+' L'+pt(ew,126.25)+
      ' M'+pt(ew-1,122.25)+' L'+pt(lt.main[0],122.25)+' L'+pt(lt.main[0],lt.main[1])+
      ' M'+pt(ew+1,122.25)+' L'+pt(ew+1,lt.pend[1]+18)+' L'+pt(lt.pend[0],lt.pend[1]+18)+' L'+pt(lt.pend[0],lt.pend[1]);
    const q=k=>P(lt[k][0],lt[k][1]);
    s+='<g class="ke-run u4-svg-clickable'+(isSel?' is-sel':'')+'" data-run="8" role="button" tabindex="0" aria-label="'+esc(circuitName('8'))+'">'+
      '<path d="'+d+'" fill="none" stroke="transparent" stroke-width="14"/><path d="'+d+'" fill="none" stroke="'+col+'" stroke-width="'+(isSel?4.5:2.6)+'" stroke-linejoin="round"/>'+
      R(q('attic')[0]-8,q('attic')[1]-8,16,16,'#ffffff',col,' stroke-width="2.6"')+R(q('entry')[0]-9,q('entry')[1]-6,18,12,'#ffffff',col,' stroke-width="2.6"')+
      '<circle cx="'+r1(q('main')[0])+'" cy="'+r1(q('main')[1])+'" r="9" fill="#ffffff" stroke="'+col+'" stroke-width="2.6"/><circle cx="'+r1(q('pend')[0])+'" cy="'+r1(q('pend')[1])+'" r="9" fill="#ffffff" stroke="'+col+'" stroke-width="2.6"/></g>';
    s+=T(q('attic')[0]-14,q('attic')[1]+44,names[0],'ke-t ke-boxlab','end')+T(q('entry')[0]-30,q('entry')[1]+34,names[1],'ke-t ke-boxlab','end')+
      T(q('main')[0],q('main')[1]-34,names[2],'ke-t ke-boxlab')+T(q('pend')[0],q('pend')[1]-62,names[3],'ke-t ke-boxlab');
    return s;
  }
  function ceilingHandles(F){
    const P=(w,n)=>[F.X(147-w),F.Y(n)],lt=lightSpots(),e=P(...lt.entry),m=P(...lt.main),p=P(...lt.pend);
    return handleAt('LT-ENTRY',e[0],e[1],{})+handleAt('LT-MAIN:x',m[0],m[1],{key2:'LT-MAIN:y',dirs:'hv'})+handleAt('LT-PEND',p[0],p[1],{dirs:'v'});
  }
  /* ---------- Parts 6 and 7, the kitchen plan: each circuit grouped, its boxes at their wall stations. ----------
     The in-wall runs (1 and 3 along the fridge wall; cable A of 2, 4 and 5 from the panel bay round the SE corner along
     the sink wall) are drawn just inside their walls, a few inches apart so they can be told apart. The attic runs (cable B
     of 2, 6, 7, 8) are shown by their boxes only: the path across the attic is set on site. Lights: lightSpots(). */
  function planRuns(P){
    const bay=(DATA.subpanel_dining&&DATA.subpanel_dining.kitchen_backside_station_from_se_model_in)||20.25,step=59.75,rw=115.5;
    const dev=id=>((DATA.kitchen_devices||[]).find(d=>d.id===id)||{});
    const wallOf={E1:'e',E2:'e','REF-1':'e',S1:'s',S2:'s','DW-GD':'s',W1:'w',W2:'w','RG-CAB':'w','HD-1':'w'};
    const at=id=>{const s=boxS(id),w=wallOf[id];return w==='e'?[0,s]:w==='s'?[s,0]:[rw,step+s];};
    const lt=lightSpots(),lightAt={L0:lt.attic,L1:lt.entry,L2:lt.main,L3:lt.pend};
    const OFF={'1':3,'3':6,'2A':9,'4':12,'5':15};
    const pt=(w,n)=>P(w,n).map(r1).join(' ');
    let s='';
    for(const c of ['1','3','2A','4','5','2B','6','7','8']){
      const isSel=runOn(S.circuit,c),on=!S.circuit||isSel,col=isSel?SEL:PAPER.run,o=OFF[c];
      let d='';const marks=[];
      if(c==='8'){for(const id of ['L0','L1','L2','L3'])marks.push(lightAt[id]);}
      else for(const id of CIRC[c]){const p=at(id);if(fin(p[0])&&fin(p[1]))marks.push(p);}
      if(o!=null){
        const south=c==='2A'||c==='4'||c==='5';
        d='M'+pt(-4,bay)+' L'+pt(o,bay);
        for(const [w,n] of marks)d+=south?' M'+pt(o,bay)+' L'+pt(o,o)+' L'+pt(w,o)+' L'+pt(w,0.8):' M'+pt(o,bay)+' L'+pt(o,n)+' L'+pt(0.8,n);
      }
      s+='<g class="ke-run u4-svg-clickable'+(isSel?' is-sel':'')+'" data-run="'+c+'" role="button" tabindex="0" aria-label="'+esc(circuitName(c))+'" opacity="'+(on?1:0.25)+'">'+
        (d?'<path d="'+d+'" fill="none" stroke="transparent" stroke-width="12"/><path d="'+d+'" fill="none" stroke="'+col+'" stroke-width="'+(isSel?4:2)+'" stroke-linejoin="round"/>':'')+
        marks.map(([w,n],i)=>{const q=P(w,n);return (c==='8'&&i===0?R(q[0]-6,q[1]-6,12,12,'#ffffff',col,' stroke-width="2.4"'):'<circle cx="'+r1(q[0])+'" cy="'+r1(q[1])+'" r="'+(isSel?7:5.5)+'" fill="'+col+'" stroke="#ffffff" stroke-width="1.5"/>')+'<circle cx="'+r1(q[0])+'" cy="'+r1(q[1])+'" r="14" fill="transparent"/>';}).join('')+
        (isSel&&marks.length?(()=>{const q=P(marks[marks.length-1][0],marks[marks.length-1][1]);return '<circle cx="'+r1(q[0])+'" cy="'+r1(q[1]-20)+'" r="11" fill="#ffffff" stroke="'+SEL+'" stroke-width="2.4"/>'+T(q[0],q[1]-15,c,'ke-t ke-num');})():'')+'</g>';
    }
    return s;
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
        out.push({ok:res.ok,text:boxName(k)+': '+C.reason(S.lang,res.v.gaps.length?{code:'gap',v:res.v}:res),plain:C.reason(S.lang,res)});
      }
      if(out.every(o=>o.ok))out.splice(0,out.length,{ok:true,text:out[0].plain});
    }else{
      const res=C.coverage({from:-54,to:72},counterOutlets('L'));
      if(res.v.spread.length)out.push(why({code:'spread',ok:false,v:res.v}));
      if(res.v.gaps.length)out.push(why({code:'gap',ok:false,v:res.v}));
      if(res.ok)out.push(why(res));
      out.push(why(C.aroundCorner(eff('E1'),eff('S1'))));
    }
    const hc=check('counterH');if(isSet('counterH')&&hc.code==='codeHigh')out.push(why(hc));
    const pending=(part==='range'?['W1','W2']:['E1','E2','S1','S2']).concat(['counterH']).some(k=>!isSet(k));
    return '<div class="ke-card ke-counter-check" data-counter-check="'+part+'"><h3>'+esc(L().counterCheck)+'</h3>'+
      out.map(o=>'<div class="ke-line '+(o.ok?'is-ok':'is-bad')+'" data-check-line><span class="ke-mark" aria-hidden="true">'+(o.ok?'✓':'✗')+'</span> '+esc(o.text)+'</div>').join('')+
      (pending?'<div class="ke-line ke-muted">'+esc(L().usingSuggested)+'</div>':'')+'</div>';
  }
  const cap=t=>String(t||'').charAt(0).toUpperCase()+String(t||'').slice(1);
  function sliderLabel(k){
    const s=SL[k],l=L();if(!s)return k;
    if(s.words)return cap(l[s.words]);
    if(s.kind==='along')return l.along[s.wall];
    if(s.kind==='over')return l.overCounter;
    return l.upFloor;
  }
  /* The allowed range as one line, with the plan's starting spot. */
  function rangeLine(k){
    const s=SL[k],l=L();
    const w=s.words?l[s.words]:s.kind==='along'?(s.wall==='west'?l.fromStep:l.fromCorner):s.kind==='over'?l.aboveCounter:l.aboveFloor;
    return [inch(s.min)+'–'+inch(s.max)+' '+w,l.startAt+' '+inch(s.start)];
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
    if(!isSet(k))return '';
    const x=S.v[k];
    if(s.words)return inch(x)+' '+l[s.words];
    if(s.kind==='along')return inch(x)+' '+(s.wall==='west'?l.fromStep:l.fromCorner);
    if(s.kind==='over')return heightWords(counterTop()+x,x)+(fin(S.counter)?'':' ('+l.onCounter(counterTop())+')');
    return heightWords(x);
  }
  function statusOf(k){
    if(!isSet(k))return {cls:'is-unset',text:''};
    const r=check(k);return {cls:r.ok?'is-ok':'is-bad',text:C.reason(S.lang,r)};
  }

  /* ---------- Cards ---------- */
  const fieldWords=r=>S.lang==='es'&&r.es?r.es:r;
  /* One lean card per field decision: the allowed range as one line, a slider and a number box; the readout and the
     check show once a value is set. The number box stays empty until then, so nothing looks set that is not. */
  const FROW=what=>G.FIELD.find(x=>x.what===what)||((root.KitchenGoLights||{}).FIELD||[]).find(x=>x.what===what);
  function sliderRow(k,opts){
    opts=opts||{};
    const s=SL[k],l=L(),set=isSet(k),v=set?S.v[k]:s.start,st=statusOf(k);
    const id='ke-in-'+k.replace(/[^a-z0-9]/gi,''),name=quickName(k);
    const stLbl=l.startShort||l.startAt,dir=opts.compact&&s.kind!=='along'&&!s.words?' '+(l.upShort||'up'):'';
    const meta=opts.sharedRange?stLbl+' '+inch(s.start):(opts.compact?inch(s.min)+'–'+inch(s.max)+dir+' · '+stLbl+' '+inch(s.start):rangeLine(k)[0]+' · '+stLbl+' '+inch(s.start));
    return '<div class="ke-slider'+(set?' is-set':'')+'" data-slider="'+k+'" data-set="'+(set?1:0)+'">'+
      '<div class="ke-row-head"><label class="ke-label" for="'+id+'">'+esc(name)+'</label><span class="ke-range-meta">'+esc(meta)+'</span></div>'+
      '<div class="ke-ctl-row"><input type="range" id="'+id+'" class="ke-range" data-key="'+k+'" min="'+s.lo+'" max="'+s.hi+'" step="0.25" value="'+v+'" aria-valuetext="'+esc(set?inch(v):l.notSet)+'">'+
      '<input type="number" class="ke-num-in" data-key="'+k+'" min="'+s.lo+'" max="'+s.hi+'" step="0.25" inputmode="decimal" value="'+(set?v:'')+'" aria-label="'+esc(name+' ('+l.inches+')')+'"><span class="ke-unit">″</span></div>'+
      '<output class="ke-out" data-out="'+k+'">'+esc(readout(k))+'</output>'+
      '<div class="ke-status '+st.cls+'" data-status="'+k+'">'+(st.text?'<span class="ke-mark" aria-hidden="true">'+(st.cls==='is-ok'?'✓':'✗')+'</span> '+esc(st.text):'')+'</div></div>';
  }
  /* One card for the field decisions of one part: compact 1-line row headers; when rows share a range (r1/r2), the
     shared range prints once at the top of the card so nothing repeats (Gate 13). */
  function fieldCard(keys,title,opts){
    opts=opts||{};
    const r=title?FROW(title):null,on=keys.includes(S.last)&&!!S.tip;
    const shared=opts.sharedRange?rangeLine(keys[0])[0]:'';
    return '<div class="ke-card ke-field" data-keys="'+keys.join(' ')+'">'+
      (r?'<div class="ke-card-head"><h3>'+esc(fieldWords(r).what)+'</h3>'+(shared?'<span class="ke-range-meta">'+esc(shared)+'</span>':'')+'</div>':(opts.sub?'<p class="ke-range-line">'+esc(opts.sub)+'</p>':''))+
      keys.map(k=>sliderRow(k,{sharedRange:!!opts.sharedRange,compact:!!opts.compact})).join('')+'<p class="ke-tip" data-tip="'+keys.join(' ')+'" aria-live="polite"'+(on?'':' hidden')+'>'+esc(on?S.tip:'')+'</p></div>';
  }
  /* A yes/no or pick-one question: buttons, none pressed until tapped. */
  function choice(key,q,opts,card){
    return '<div class="ke-choice" role="group" aria-label="'+esc(q)+'"><div class="ke-q">'+esc(q)+'</div><div class="ke-opts">'+
      opts.map(o=>'<button type="button" class="ke-opt" data-choice="'+key+'" data-val="'+o[0]+'" aria-pressed="'+(S.choice[key]===o[0])+'">'+esc(o[1])+'</button>').join('')+'</div>'+
      '<p class="ke-tip" data-tip="'+(card||key)+'" aria-live="polite"'+(S.last===(card||key)&&S.tip?'':' hidden')+'>'+esc(S.last===(card||key)?S.tip:'')+'</p></div>';
  }
  /* An open choice as one line at the step it affects, linked to the Guided Plan's end pages where the choices and how
     to make them are written out. Each option is cut at its first reason, so the line names the choice and its options
     only. label: 'decideOnSite' or 'ownerTitle'. */
  function openLine(what,label){
    const r=G.OWNER.find(o=>o.what===what);if(!r)return '';
    const w=S.lang==='es'&&r.es?r.es:r,l=L(),lg=S.lang==='es'?'es':'en';
    const opts=String(w.options||'').split(/\s*\([a-z]\)\s*/).map(x=>x.split(/:|;|,\s+(?:where|donde|as|porque)\b|\.\s/)[0].replace(/\.$/,'').trim()).filter(Boolean);
    return '<p class="ke-decide" data-decide="'+esc(r.what)+'"><b>'+esc(l[label||'decideOnSite'])+':</b> <a href="diy-'+lg+'.html#g-go8-models">'+esc(w.what)+'</a>'+(opts.length>1?' · '+esc(opts.join(' / ')):'')+'</p>';
  }
  /* Choices still open with nothing to set on site: one line of names, linked the same way. */
  function openNames(list){
    const l=L(),lg=S.lang==='es'?'es':'en',rows=list.map(w=>G.OWNER.find(o=>o.what===w)).filter(Boolean);
    if(!rows.length)return '';
    return '<p class="ke-decide"><b>'+esc(l.ownerShort||l.ownerTitle)+':</b> '+rows.map(r=>'<a href="diy-'+lg+'.html#g-go8-models">'+esc(S.lang==='es'&&r.es?r.es.what:r.what)+'</a>').join(' · ')+'</p>';
  }
  /* The Dining Subpanel widget: a one-line strip (folds the widget; shows the selected breaker), the panel from the
     dining room, one chip per breaker of this part, and one line for the selected one: the breaker, the cable, the
     way it leaves the panel and the boxes it feeds in order. Breaker 2 lists both cables; the one on this wall first. */
  /* The Dining Subpanel widget: on Parts 1, 6 and 7 (all 8 breakers) it opens by default with a 2-column chip grid;
     on Parts 2–5 (1–3 breakers) it starts as a single compact bar with the part's breaker chips right next to the
     toggle, and opens the panel drawing automatically as soon as a chip or a wall box/run is tapped. */
  function widget(list){
    if(!list||!list.length)return '';
    const l=L(),sel=S.circuit&&list.includes(S.circuit)?S.circuit:null,many=list.length>3,open=isPwOpen(list);
    if(!many){
      const chipsInline='<div class="ke-chips ke-pw-inline" role="group" aria-label="'+esc(l.pw)+'">'+list.map(n=>'<button type="button" class="ke-chip" data-circuit="'+n+'" aria-pressed="'+(sel===n)+'" aria-label="'+esc(n+' '+shortName(n))+'" title="'+esc(n+' · '+shortName(n))+'"><span class="ke-chip-n">'+esc(n)+'</span></button>').join('')+'</div>';
      const strip='<div class="ke-pw-bar"><button type="button" class="ke-pw-strip" data-pw-toggle aria-expanded="'+open+'" aria-controls="ke-pw-body">'+
        '<span class="ke-pw-title">'+esc(l.pw)+'</span>'+(sel&&!open?'<span class="ke-pw-sel"><span class="ke-chip-n">'+esc(sel)+'</span> '+esc(shortName(sel))+'</span>':'')+
        '<span class="ke-pw-chev" aria-hidden="true">'+(open?'▴':'▾')+'</span></button>'+chipsInline+'</div>';
      const keyList=!sel?'<div class="ke-pw-key">'+list.map(n=>'<p><b>'+esc(n)+'</b> '+esc(shortName(n))+'</p>').join('')+'</div>':'';
      return '<section class="ke-pw is-compact" data-panel-widget aria-label="'+esc(l.pw)+'">'+strip+
        '<div class="ke-pw-body" id="ke-pw-body"'+(open?'':' hidden')+'><div class="ke-pw-grid"><figure class="ke-pw-art">'+pwSvg(list)+'</figure>'+keyList+'</div>'+
        pwLine(sel)+'</div></section>';
    }
    const strip='<button type="button" class="ke-pw-strip" data-pw-toggle aria-expanded="'+open+'" aria-controls="ke-pw-body">'+
      '<span class="ke-pw-title">'+esc(l.pw)+'</span>'+(sel?'<span class="ke-pw-sel"><span class="ke-chip-n">'+esc(sel)+'</span> '+esc(shortName(sel))+'</span>':'')+
      '<span class="ke-pw-chev" aria-hidden="true">'+(open?'▴':'▾')+'</span></button>';
    const chipsHtml='<div class="ke-chips ke-pw-chips" role="group" aria-label="'+esc(l.pw)+'">'+list.map(n=>'<button type="button" class="ke-chip" data-circuit="'+n+'" aria-pressed="'+(sel===n)+'"><span class="ke-chip-n">'+esc(n)+'</span> <span class="ke-chip-t">'+esc(shortName(n))+'</span></button>').join('')+'</div>';
    return '<section class="ke-pw is-many" data-panel-widget aria-label="'+esc(l.pw)+'">'+strip+
      '<div class="ke-pw-body" id="ke-pw-body"'+(open?'':' hidden')+'><div class="ke-pw-grid"><figure class="ke-pw-art">'+pwSvg(list)+'</figure>'+chipsHtml+'</div>'+
      pwLine(sel)+'</div></section>';
  }
  function pwLine(c){
    if(!c)return '';
    const l=L(),n=spaceOf(c),r=prow(n);
    const own=legs(c),both=/^2/.test(c)?['2A','2B'].sort((a,b)=>(own.includes(b)?1:0)-(own.includes(a)?1:0)):own;
    const leg=k=>'<p class="ke-pw-leg'+(own.includes(k)?'':' ke-muted')+'" data-pw-leg="'+k+'">'+(both.length>1?'<b>'+esc(k)+'</b> ':'')+esc(l.exitWords[exitOf(k)])+' → '+esc(CIRC[k].map(boxLabel).filter(Boolean).join(' → '))+'</p>';
    return '<div class="ke-pw-line" aria-live="polite" data-pw-line="'+c+'"><p class="ke-pw-head"><b>'+esc(l.breaker+' '+n)+'</b> · '+esc(r?r[1]:'')+' · '+pill(n)+'</p>'+both.map(leg).join('')+'</div>';
  }
  /* Box sheet: placement, heights, why, what joins here. */
  function boxSheet(){
    const id=S.box;if(!id)return '';
    const l=L(),it=lines(boxItem(id)),dev=(DEVROWS[id]||[]).map(i=>(((GUIDED[S.lang]||GUIDED.en).devices||{rows:[]}).rows||[])[i]).filter(Boolean);
    const z=boxH(id),s=boxS(id),over=COUNTER_BOXES.includes(id)?eff('counterH'):NaN;
    const wall=BOXITEM[id][0];
    return '<div class="ke-card ke-boxsheet" data-sheet="'+id+'" aria-live="polite"><div class="ke-sheet-head"><h3>'+esc(boxName(id))+'</h3><button type="button" class="ke-btn ke-close" data-close-box>'+esc(l.close)+'</button></div>'+
      '<dl class="ke-dl">'+
      '<dt>'+esc(l.height)+'</dt><dd>'+esc(fin(z)?heightWords(z,over):'')+'</dd>'+
      '<dt>'+esc(l.distance)+'</dt><dd>'+esc(fin(s)?inch(s)+' '+(/^g-go4-/.test(wall)?l.fromStep:l.fromCorner):'')+'</dd>'+
      '<dt>'+esc(l.faces)+'</dt><dd>'+esc(it[0]||'')+'</dd>'+
      (it.length>1?'<dt>'+esc(l.rangeLimits)+'</dt><dd>'+it.slice(1).map(esc).join('<br>')+'</dd>':'')+

      dev.map(r=>'<dt>'+esc(l.device)+'</dt><dd>'+esc(r[0]+': '+r[2]+' · '+r[4])+'</dd><dt>'+esc(l.joins)+'</dt><dd>'+esc(r[3])+'</dd>').join('')+
      '</dl></div>';
  }

  /* ---------- Equipment & Supplies, checklist, manuals, steps, Guided link ---------- */
  const APPLIANCES={panel:[[0,''],[6,'']],fridge:[[3,'3']],south:[[4,'4'],[5,'5']],range:[[1,'6'],[2,'7']],devices:[[7,'']]};
  const TAKEOFF={fridge:[0,4],south:[1,5,6],range:[2,3,7,8],lights:[9]};
  const BRING={start:['g-go0-start','g-go0-floor'],panel:['g-go1-panel','g-go1-split','g-go1-stage2'],fridge:['g-go2-boxes','g-go2-holes'],south:['g-go3-plan','g-go3-boxes','g-go3-pull'],range:['g-go4-plan','g-go4-boxes','g-go4-runs'],lights:['g-go5-run','g-go5-boxes','g-go5-pull']};
  const PARTBOXES={fridge:['E1','E2','REF-1'],south:['S1','S2','DW-GD'],range:['W1','W2','RG-CAB']};
  function splitWithLine(raw){
    const line=String(raw||'').replace(/^(?:With what|Con qué|Bring|Lleva|Llevar|Qué llevar|Trae)\s*:\s*/i,'').replace(/\.$/,'').trim();
    if(!line)return [];
    const out=[];let depth=0,cur='';
    for(const ch of line){if(ch==='(')depth++;else if(ch===')'&&depth)depth--;if(ch===','&&!depth){out.push(cur.trim());cur='';}else cur+=ch;}
    if(cur.trim())out.push(cur.trim());
    return out.filter(Boolean);
  }
  function bringList(pid){
    const sids=BRING[pid];if(!sids)return [];
    const seen=new Set(),out=[];
    for(const sid of sids){
      for(const w of (Wd(sid).with||[])){
        for(const item of splitWithLine(w)){
          const k=item.toLowerCase();
          if(!seen.has(k)){seen.add(k);out.push(item);}
        }
      }
    }
    return out;
  }
  function cableQty(pid,word){
    const t=(((GUIDED[S.lang]||GUIDED.en).takeoff||{rows:[]}).rows)||[];
    let sum=0;for(const i of TAKEOFF[pid]||[]){const r=t[i];if(r&&r[1].indexOf(word)>=0){const m=(r[3]||'').match(/(\d+)\s*ft/);if(m)sum+=Number(m[1]);}}
    return sum;
  }
  function autoQty(pid,itemText){
    const l=L();
    if(/12\/2/.test(itemText)){const n=cableQty(pid,'12/2');if(n)return (S.lang==='es'?'aprox. ':'about ')+n+' ft ('+l.plan+')';}
    if(/14\/2/.test(itemText)){const n=cableQty(pid,'14/2');if(n)return (S.lang==='es'?'aprox. ':'about ')+n+' ft ('+l.plan+')';}
    if(/new-work box|cajas? .*(nueva|plástic)|caja profunda/i.test(itemText)&&PARTBOXES[pid]){const list=PARTBOXES[pid];return l.placed(list.filter(isBoxSet).length,list.length);}
    return null;
  }
  /* Concise, distinct human-readable manual link labels (fixes Gate 13 repeated link names and trims Part 8 words). */
  const MANUAL_LABEL={
    'Viking-VGCC5304BSS-Installation-Manual.pdf':['Viking manual','Manual Viking'],
    'Zephyr-ZSA-E30AS-Installation-Manual.pdf':['Zephyr install manual','Manual Zephyr'],
    'Zephyr-ZSA-E30AS-Spec-Sheet.pdf':['Zephyr spec sheet','Ficha Zephyr'],
    'Haier-QJS15HYRFS-Installation-Manual.pdf':['Haier manual','Manual Haier'],
    'Haier-QJS15HYRFS-Spec-Sheet.pdf':['Haier dimensions','Medidas Haier'],
    'InSinkErator-SinkTop-Air-Switch-STS-OO-Submittal-Sheet.pdf':['Air-switch submittal','Ficha botón de aire'],
    'InSinkErator-SinkTop-Air-Switch-STS-Installation-Manual.pdf':['Air-switch manual','Manual botón de aire'],
    'InSinkErator-Badger-Disposal-Installation-Manual.pdf':['Disposal manual','Manual triturador'],
    'Eaton-BRP20L125G-Spec-Sheet.pdf':['Panel spec sheet','Ficha del subtablero'],
    'Eaton-Type-BR-AFCI-DF-Breaker-Spec-Sheet.pdf':['Breaker spec sheet','Ficha de pastillas'],
    'Eaton-BRP20L125G-and-BRLWCS-OEM-Spec-Reference.pdf':['Breaker & lock-off reference','Referencia pastillas y seguro'],
    'Leviton-GFTR2-Slim-GFCI-Spec-Sheet.pdf':['GFCI spec bulletin','Ficha GFCI'],
    'Leviton-GFTR2-GFTR1-Installation-Instructions.pdf':['GFCI install leaflet','Guía instalación GFCI']
  };
  const manualLabel=m=>{const p=MANUAL_LABEL[m.file];return p?(S.lang==='es'?p[1]:p[0]):(m.brand+' · '+String(m.doc||'').replace(/^Official\s+/i,''));};
  const MODEL_BRAND=['Eaton','Viking','Zephyr','Haier','','InSinkErator','Eaton','Leviton'];
  function manualsForModel(ri){
    const brand=MODEL_BRAND[ri];if(!brand)return [];
    const all=(GUIDED.manuals||[]).filter(m=>m.brand===brand);
    if(ri===0)return all.filter(m=>/BRP20L125G-Spec-Sheet/.test(m.file));
    if(ri===6)return all.filter(m=>!/BRP20L125G-Spec-Sheet/.test(m.file));
    return all;
  }
  function equip(pid){
    const l=L(),list=bringList(pid);
    const rows=list.map((it,i)=>{
      const key=pid+':'+i,a=autoQty(pid,it);
      return '<tr data-eq="'+key+'"><th scope="row">'+esc(it)+'</th><td>'+(a!=null?'<span class="ke-auto" data-auto="'+key+'">'+esc(a)+'</span>':'<input type="number" class="ke-qty" data-qty="'+key+'" min="0" step="1" value="'+(fin(S.qty[key])?S.qty[key]:'')+'" aria-label="'+esc(l.qty+': '+it)+'">')+'</td>'+
        '<td><input type="number" class="ke-price" data-price="'+key+'" min="0" step="0.01" value="'+(fin(S.price[key])?S.price[key]:'')+'" aria-label="'+esc(l.price+': '+it)+'"></td><td class="ke-rowtotal" data-rowtotal="'+key+'"></td></tr>';
    }).join('');
    const apps=(APPLIANCES[pid]||[]).map(([ri,n])=>{
      const r=(((GUIDED[S.lang]||GUIDED.en).models||{rows:[]}).rows||[])[ri];if(!r)return '';
      const mans=manualsForModel(ri);
      return '<div class="ke-app"><strong>'+esc(r[0])+'</strong> · '+esc(r[1])+(n?' · '+pill(n)+' · '+esc(l.amps(amps(n)))+' · '+esc(l.volts)+' · '+esc(l.ownCircuit):'')+
        '<div class="ke-app-sets">'+esc(r[3])+'</div>'+(mans.length?'<div class="ke-app-man">'+mans.map(m=>'<a href="../../documents/manuals/'+encodeURI(m.file)+'" target="_blank" rel="noopener">'+esc(manualLabel(m))+'</a>').join(' · ')+'</div>':'')+'</div>';
    }).join('');
    if(!rows&&!apps)return '';
    return details(l.equip,'<p class="ke-muted">'+esc(l.prices)+'</p>'+(rows?'<div class="ke-table-wrap"><table class="ke-table ke-eq"><thead><tr><th scope="col">'+esc(l.item)+'</th><th scope="col">'+esc(l.qty)+'</th><th scope="col">'+esc(l.price)+'</th><th scope="col">'+esc(l.total)+'</th></tr></thead><tbody>'+rows+
      '</tbody><tfoot><tr><th scope="row" colspan="3">'+esc(l.partTotal)+'</th><td class="ke-parttotal" data-parttotal="'+pid+'"></td></tr></tfoot></table></div>':'')+apps,' data-crew-slot="grab"');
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
  const CHECKS={fridge:[['g-go2-holes',2]],south:[['g-go3-pull',1]],range:[['g-go4-runs',2]],lights:[['g-go5-pull',2]]};
  const WATCH={panel:['g-go1-panel',0,2],fridge:['g-go2-holes',0,1],south:['g-go3-plan',0,1],range:['g-go4-boxes',1,0]};
  function checkItemsFromBlock(b){
    if(b.list&&b.list.length)return b.list;
    const raw=String(b.text||'').replace(/\n/g,' ').trim();if(!raw)return [];
    const semi=raw.split(/;\s+/).map(x=>x.replace(/\.$/,'').trim()).filter(Boolean);
    if(semi.length>1)return semi.map(x=>x.charAt(0).toUpperCase()+x.slice(1)+'.');
    const comma=raw.split(/,\s+/).map(x=>x.replace(/\.$/,'').trim()).filter(Boolean);
    return comma.map(x=>x.charAt(0).toUpperCase()+x.slice(1)+'.');
  }
  function fieldChecklist(pid){
    const l=L(),src=CHECKS[pid];
    let list=[];
    if(pid==='start')list=S.lang==='es'?['Escribe “SE 0” con cinta en el muro del refri y en el muro sur.','Mide una muestra del piso terminado y anota t junto al 0″.','Revisa que tengas las cajas de plástico y los conectores a presión para las partes 1 a 4.']
      :['Write “SE 0” on tape on the fridge wall and on the south wall.','Measure a sample of the finished floor build-up and write t beside the 0″.','Check the plastic new-work boxes and snap-in connectors are on hand for parts 1 to 4.'];
    else for(const [id,b,only] of src||[]){const li=checkItemsFromBlock(blk(id,b));list=list.concat(only?only.map(i=>li[i]).filter(Boolean):li);}
    const w=WATCH[pid]?(lines(blk(WATCH[pid][0],WATCH[pid][1]).text)[WATCH[pid][2]]||''):'';
    return details(l.checklist,(pid==='start'?'<div class="ke-checkrows">'+list.map((x,i)=>{const id='start-'+i;return '<label class="u4h-check-row"><input type="checkbox" data-tick="'+id+'"'+(checks[id]?' checked':'')+'> '+esc(x)+'</label>';}).join('')+'</div>':ticks(list,pid))+
      (w?'<p class="ke-watch"><strong>'+esc(l.watch)+':</strong> '+esc(noBox(w))+'</p>':''),' data-crew-slot="check"');
  }
  /* The part's bottom: Equipment & Supplies, the Field checklist, the Guided pages for this part (and the whole Guided PDF
     in the language on screen), then Previous part / Next part. Part 1 also links its Builder Plan sheet. */
  function guidedLink(pid){
    const p=PARTS.find(x=>x.id===pid),l=L(),lg=S.lang==='es'?'es':'en';
    const extra=(p.sheets||[]).slice(1).map(sid=>'<a class="ke-link" href="diy-'+lg+'.html#'+sid+'">'+esc((l.sheetLabels&&l.sheetLabels[sid])||sid)+'</a>').join('');
    return '<p class="ke-links"><a class="ke-link" href="diy-'+lg+'.html#'+(p.link||'')+'">'+esc(l.guided)+'</a>'+extra+
      (pid==='panel'?'<a class="ke-link" href="builder-'+lg+'.html#go1-layout">'+esc(l.builder+' · '+l.part+' 1')+'</a>':'')+
      '<a class="ke-link" href="diy-'+lg+'.pdf" target="_blank" rel="noopener">'+esc(l.guidedPlan+' · '+l.pdf)+'</a></p>';
  }
  function partName(j){const l=L();return l.part+' '+j+' · '+(S.lang==='es'?l.tabs[j]:((G.GOES[j]||[])[1]||l.tabs[j]));}
  function prevNext(i){
    return '<nav class="ke-prevnext" aria-label="'+esc(L().part)+'">'+(i>0?'<button type="button" class="ke-btn ke-prev" data-goto="'+(i-1)+'"><span aria-hidden="true">← </span>'+esc(partName(i-1))+'</button>':'<span></span>')+
      (i<PARTS.length-1?'<button type="button" class="ke-btn ke-next" data-goto="'+(i+1)+'">'+esc(partName(i+1))+'<span aria-hidden="true"> →</span></button>':'')+'</nav>';
  }
  function bottom(pid){
    const i=PARTS.findIndex(p=>p.id===pid),eq=equip(pid),ck=(CHECKS[pid]||pid==='start'?fieldChecklist(pid):'');
    const drawers=(eq&&ck)?'<div class="ke-more-row">'+eq+ck+'</div>':(eq+ck);
    return '<div class="ke-bottom">'+drawers+guidedLink(pid)+prevNext(i)+'</div>';
  }
  function quickName(k){
    const l=L(),base=k.split(':')[0];
    if(k==='counterH')return fieldWords(row('counterH')).what;
    if(k==='r1'||k==='r2')return (S.lang==='es'?'Circuito ':'Circuit ')+(k==='r1'?'1':'3');
    if(SL[k]&&SL[k].words){const r=FROW({'LT-ENTRY':'Entry dimmer box','LT-MAIN':'Main ceiling light box','LT-PEND':'Pendant box'}[base]);return (r?fieldWords(r).what+' · ':'')+L()[SL[k].words];}
    if(k==='row'||k==='cutB')return fieldWords(row(k)).what;
    return boxName(base)+(k.indexOf(':h')>0?' · '+l.height.toLowerCase():'');
  }

  /* ---------- The parts ----------
     One scroll per part, in work order: the drawing of the wall with its handles, the Dining Subpanel widget, one lean
     card per field decision, the checks, a one-line prompt for any choice still open, then the part's bottom. */
  function head(i,where){
    const p=PARTS[i],l=L(),g=G.GOES[i]||[];
    const name=S.lang==='es'?l.tabs[i]:(g[1]||l.tabs[i]);
    return '<h1 tabindex="-1">'+esc(l.part+' '+i+' · '+name)+'</h1>'+prose(where,'ke-where',' data-crew-slot="where"');
  }
  function figure(F,art,handles,label,wall,cap){
    return '<figure class="u4h-svg-wrap ke-fig" data-wall="'+(wall||'')+'">'+svgOpen(F,label)+'<g class="ke-art">'+art+'</g><g class="ke-handles">'+(handles||'')+'</g></svg><figcaption>'+esc(cap||label)+'</figcaption></figure>';
  }
  const holdCard=(text,attrs)=>text?'<div class="ke-hold" role="note"'+(attrs?' '+attrs:'')+'>'+esc(text)+'</div>':'';
  /* Margins carry only the labels: the handles sit on the boxes. */
  const F_EAST=()=>frame(DATA.room_geometry_in.walls.east.length_in||126.25,86,true,4.4,{l:38,r:38,t:44,b:36});
  /* The sink wall is drawn from the SE corner to the end of the counter run (108 in): every Part 3 box is on it. */
  const F_SOUTH=()=>frame(Math.min(108,DATA.room_geometry_in.walls.south.length_in||147),106,false,5,{l:38,r:38,t:40,b:36});
  const F_WEST=()=>frame(DATA.room_geometry_in.walls.west.range_run_length_in||66.25,90,false,6,{l:96,r:48,t:40,b:36});
  const F_PLAN=()=>frame(147,126.25,false,3,{l:70,r:110,t:56,b:52});
  const wallTitle=w=>({east:S.lang==='es'?'Muro del refri (este), visto de frente':'Fridge wall (east), face on',south:S.lang==='es'?'Muro sur, visto de frente':'South wall, face on',west:S.lang==='es'?'Muro de la estufa (oeste), visto de frente':'Range wall (west), face on',plan:S.lang==='es'?'Planta de la cocina':'Kitchen plan'})[w];

  function partStart(){
    const l=L(),F=F_CORNER();
    let s=head(0,Wd('g-go0-start').intro);
    s+='<div class="ke-card ke-corner0" data-card="corner0">'+figure(F,cornerArt(F),'',wallTitle('plan'),'corner')+prose(l.cornerShort)+'</div>';
    s+='<div class="ke-card ke-setup" data-card="floor" data-crew-slot="actions">'+
      '<div class="ke-inline-q">'+choice('floorDown',l.floorQ,[['no',l.no],['yes',l.yes]],'floor')+'</div>'+
      (S.choice.floorDown==='no'?'<div class="ke-inline-row"><label class="ke-label" for="ke-t">'+esc(l.tQ)+'</label><div class="ke-ctl-row"><input type="number" id="ke-t" class="ke-num-in" data-field="t" min="0" max="3" step="0.0625" inputmode="decimal" placeholder="'+esc(l.tHint)+'" value="'+(fin(S.t)?S.t:'')+'"><span class="ke-unit">″</span><output class="ke-out" data-out="t">'+(fin(S.t)?esc(inch(S.t)):'')+'</output></div></div>':'')+
      '<div class="ke-inline-row ke-sep"><label class="ke-label" for="ke-counter">'+esc(l.counterQ)+'</label><div class="ke-ctl-row"><input type="number" id="ke-counter" class="ke-num-in" data-field="counter" min="30" max="40" step="0.125" inputmode="decimal" value="'+(fin(S.counter)?S.counter:'')+'" aria-label="'+esc(l.counterQ)+'"><span class="ke-unit">″</span><output class="ke-out" data-out="counter">'+(fin(S.counter)?esc(inch(S.counter)):'')+'</output></div></div>'+
      '<p class="ke-tip" data-tip="counter" aria-live="polite"'+(S.last==='counter'&&S.tip?'':' hidden')+'>'+esc(S.last==='counter'?S.tip:'')+'</p>'+
      /* The six counter outlets share one height above the counter: set once here, used on Parts 2, 3 and 4. */
      sliderRow('counterH')+'<p class="ke-tip" data-tip="counterH" aria-live="polite"'+(S.last==='counterH'&&S.tip?'':' hidden')+'>'+esc(S.last==='counterH'?S.tip:'')+'</p></div>';
    return s+bottom('start');
  }
  /* Part 1: the panel (the widget with every kitchen breaker), the hold, how circuit 2 splits, the four conduits and
     their boxes above the panel, then the check before Part 2, kept on this device. */
  function partPanel(){
    const l=L(),p=PARTS[1],b=blk('g-go1-split',0),a=atticArt();
    let s=head(1,Wd('g-go1-panel').intro);
    s+=widget(p.circuits)+holdCard(l.partHold.panel,'data-crew-slot="guard"');
    s+='<div class="ke-card" data-crew-slot="actions"><h3>'+esc(b.h)+'</h3>'+prose(lines(b.text)[0])+'</div>';
    s+='<figure class="u4h-svg-wrap ke-fig" data-wall="attic"><svg class="ke-svg" viewBox="0 0 '+r1(a.W)+' '+r1(a.H)+'" role="img" aria-label="'+esc(l.atticFig)+'"><g class="ke-art">'+a.s+'</g><g class="ke-handles"></g></svg><figcaption>'+esc(l.atticCap)+'</figcaption></figure>';
    s+='<div class="ke-card">'+prose(lines(blk('g-go1-stage2',0).text)[0])+'</div>'+p1Ticks();
    return s+bottom('panel');
  }
  function p1Ticks(){
    const l=L(),list=l.p1Ticks,done=list.filter((_,i)=>checks['p1-'+i]).length;
    return '<div class="ke-card ke-p1check" data-crew-slot="check"><div class="ke-sheet-head"><h3>'+esc(l.p1Check)+' <span class="ke-badge" data-p1count>'+done+'/'+list.length+'</span></h3>'+
      '<button type="button" class="ke-btn" data-reset-ticks="p1-"'+(done?'':' hidden')+'>'+esc(l.clearTicks)+'</button></div>'+
      '<ul class="ke-ticks">'+list.map((x,i)=>'<li><label><input type="checkbox" data-tick="p1-'+i+'"'+(checks['p1-'+i]?' checked':'')+'> <span>'+esc(x)+'</span></label></li>').join('')+'</ul></div>';
  }
  function partFridge(){
    const l=L(),p=PARTS[2],F=F_EAST();
    let s=head(2,Wd('g-go2-boxes').intro);
    s+=figure(F,eastArt(F),eastHandles(F),wallTitle('east'),'east')+widget(p.circuits)+boxSheet()+holdCard(l.partHold.fridge,'data-crew-slot="guard"');
    s+='<div data-crew-slot="actions">'+fieldCard(['E1','E2','REF-1'],null,{compact:true,sub:l.along.east})+
      '<details class="ke-more ke-field" data-keys="r1 r2"><summary><span>'+esc(fieldWords(FROW('Runs for circuits 1 and 3')).what)+'</span><span class="ke-range-meta">'+esc(rangeLine('r1')[0])+'</span></summary><div class="ke-more-body">'+
      sliderRow('r1',{sharedRange:true})+sliderRow('r2',{sharedRange:true})+
      '<p class="ke-tip" data-tip="r1 r2" aria-live="polite"'+(('r1 r2'.split(' ').includes(S.last)&&!!S.tip)?'':' hidden')+'>'+esc(('r1 r2'.split(' ').includes(S.last)?S.tip:''))+'</p></div></details></div>';
    s+=counterCheck('fridge')+openLine('Outlet on the north (entry) wall');
    return s+bottom('fridge');
  }
  /* Part 3 starts with the one question that stops the part: can the corner be drilled? */
  function partSouth(){
    const l=L(),p=PARTS[3],F=F_SOUTH(),b0=blk('g-go3-plan',0),bRow=blk('g-go3-boxes',1);
    const drillList=lines(b0.text).slice(0,2).concat(lines(bRow.text).slice(0,1)).map(x=>x.split(/(?<=\.)\s+/)[0]).filter(Boolean);
    let s=head(3,Wd('g-go3-plan').intro);
    s+='<div class="ke-card ke-field ke-inline-q" data-card="corner" data-crew-slot="actions">'+choice('corner',l.cornerQ,[['yes',l.yes],['no',l.no]],'corner')+'</div>';
    if(S.choice.corner==='no')s+=holdCard(l.cornerNo,'data-crew-slot="guard"');
    s+=figure(F,southArt(F),southHandles(F),wallTitle('south'),'south')+widget(p.circuits)+boxSheet();
    s+=fieldCard(['row','S1','S2','DW-GD','DW-GD:h'],null,{compact:true,sub:l.along.south});
    s+=counterCheck('south')+'<h3 class="ke-h">'+esc(b0.h)+'</h3>'+ticks(drillList,'drill');
    s+=openNames(['Disposal','Dishwasher model']);
    return s+bottom('south');
  }
  function partRange(){
    const l=L(),p=PARTS[4],F=F_WEST(),its=blk('g-go4-boxes',0).items||[];
    const fixedList=[(its[0]||'').split(/(?<=\.)\s+/).slice(-1)[0],its[1],its[2]].filter(Boolean);
    let s=head(4,Wd('g-go4-plan').intro);
    s+=figure(F,westArt(F),westHandles(F),wallTitle('west'),'west')+widget(p.circuits)+boxSheet();
    s+='<div data-crew-slot="actions">'+fieldCard(['W1','W2','RG-CAB','RG-CAB:h','cutB'],null,{compact:true,sub:l.along.west})+'</div>'+counterCheck('range');
    /* What is fixed on this wall, without the later range wiring note. */
    s+='<div class="ke-card ke-fixed" data-crew-slot="guard"><h3>'+esc(l.fixed)+'</h3>'+ul(fixedList.map(x=>x.split(/(?<=\.)\s+/).filter(t=>!/THHN/.test(t)).join(' ').replace(/\s*\([^)]*\)/g,'')))+'</div>';
    s+=openLine('Outlet on the step wall')+openNames(['Range protection']);
    return s+bottom('range');
  }
  /* Part 5: the four light boxes on the plan, each with its allowed zone; drag or type the three that move. */
  function partLights(){
    const F=F_PLAN();
    let s=head(5,Wd('g-go5-run').intro);
    s+=figure(F,ceilingArt(F),ceilingHandles(F),Wd('g-go5-run').h1.replace(/^[^:]+:\s*/,''),'ceiling')+widget(PARTS[5].circuits);
    s+='<div data-crew-slot="actions">'+fieldCard(['LT-ENTRY','LT-MAIN:x','LT-MAIN:y','LT-PEND'])+'</div>';
    s+=openNames(['Pendant fixture','Dimmer model']);
    return s+bottom('lights');
  }
  function closeCounts(){
    const walls=L().closeWalls||[],res={};
    walls.forEach(([,subs],i)=>{const done=subs.filter((_,j)=>checks['close-'+i+'-'+j]).length;res[i]=[done,subs.length];});
    return res;
  }
  /* Part 6: the walk before the walls close, every tick visible (none folded), shortened to stay within the 320/355 word gate. */
  function partClose(){
    const l=L(),walls=l.closeWalls||[],evList=l.closeEvery||[],cnt=closeCounts();
    let s=head(6,'')+widget(PARTS[6].circuits);
    const setLine=i=>{const keys={1:['E1','E2','REF-1'],2:['S1','S2','DW-GD'],3:['W1','W2','RG-CAB']}[i]||[];
      const vals=keys.filter(isBoxSet).map(k=>boxName(k)+': '+inch(boxS(k))+', '+(COUNTER_BOXES.includes(k)?inch(eff('counterH'))+' '+l.aboveCounter:inch(boxH(k))+' '+l.aboveFloor));
      return vals.length?'<p class="ke-muted ke-set">'+esc(l.setHere+' · '+vals.join('; '))+'</p>':'';};
    s+='<div data-crew-slot="check">'+walls.map(([title,subs],i)=>
      '<div class="ke-wallcheck"><h2>'+esc(title)+' <span class="ke-badge" data-count="'+i+'">'+esc(l.closeCount(cnt[i][0],cnt[i][1]))+'</span></h2>'+setLine(i)+
      '<ul class="ke-ticks">'+subs.map((x,j)=>{const id='close-'+i+'-'+j;return '<li><label><input type="checkbox" data-tick="'+id+'"'+(checks[id]?' checked':'')+'> <span>'+esc(x)+'</span></label></li>';}).join('')+'</ul></div>'
    ).join('');
    const ev=evList.filter((_,i)=>checks['every-'+i]).length;
    s+='<div class="ke-wallcheck ke-every-open"><h2>'+esc(l.everyWall)+' <span class="ke-badge" data-every-count>'+ev+'/'+evList.length+'</span></h2>'+ticks(evList,'every')+'</div></div>';
    s+='<div data-crew-slot="guard">'+prose(l.closeWrong,'ke-hold-text')+'</div>';
    return s+bottom('close');
  }
  /* Part 7: tap a wall on the plan for its boxes and what goes in each; the circuits light up from the widget. */
  const WALLROWS={east:[0,1,2],south:[3,4,5,6],west:[7,8,9,10,11],north:[12]};
  function wallBoxes(){
    const w=S.wallTap;if(!w)return '';
    const l=L(),t=((GUIDED[S.lang]||GUIDED.en).devices||{rows:[]}),name={east:l.tabs[2],south:l.tabs[3],west:l.tabs[4],north:l.tabs[5]}[w];
    return '<div class="ke-card ke-wallboxes" data-wallboxes="'+w+'" aria-live="polite"><h3>'+esc(name)+'</h3><ul class="ke-list">'+WALLROWS[w].map(i=>t.rows[i]).filter(Boolean).map(r=>'<li><b>'+esc(r[0])+'</b> · '+esc(r[2])+(r[3]?'<ul class="ke-sub"><li>'+esc(r[3])+'</li>'+(r[4]?'<li>'+esc(r[4])+'</li>':'')+'</ul>':'')+'</li>').join('')+'</ul></div>';
  }
  function partDevices(){
    const l=L(),F=F_PLAN(),b1=blk('g-go7-lights',1);
    const devTicks=(lines(b1.text)[0]||'').split(/(?:Then test:|Luego prueba:|;\s+)/i).map(x=>x.replace(/\.$/,'').trim()).filter(Boolean).map(x=>x.charAt(0).toUpperCase()+x.slice(1)+'.');
    const dirLine=lines(b1.text)[1];if(dirLine)devTicks.push(dirLine.split(':')[0]+'.');
    let s=head(7,Wd('g-go7-devices').intro);
    s+=figure(F,planArt(F,'devices'),'',wallTitle('plan'),'plan',l.devicesTap)+wallBoxes()+widget(PARTS[7].circuits);
    s+='<h2>'+esc(b1.h)+'</h2><div data-crew-slot="check">'+ticks(devTicks,'devices')+'</div>';
    return s+bottom('devices');
  }
  /* Part 8: the owner's open choices as one list, the spots set on this screen, and the models with their manuals. */
  function partDecisions(){
    const l=L(),b0=blk('g-go8-models',0),m=Wd('g-go8-models'),ed=(GUIDED[S.lang]||GUIDED.en),ownerRows=(ed.ownerChoices||m.tables[0]||{rows:[]}).rows,mt=(ed.models||{rows:[]});
    let s=head(8,m.intro.split(/(?<=\.)\s+/)[0]);
    s+='<h2>'+esc(b0.h)+'</h2><ul class="ke-list" data-crew-slot="actions">'+ownerRows.map(r=>'<li><b>'+esc(r[0])+'</b> ('+esc(l.part+' '+(r[2]||r[3]||''))+'): '+esc(r[1])+'</li>').join('')+'</ul>';
    const keys=Object.keys(SL).filter(isSet);
    s+='<div class="ke-card" data-crew-slot="check"><h3>'+esc(l.valuesTitle)+'</h3>'+(keys.length?'<div class="ke-table-wrap"><table class="ke-table"><tbody>'+keys.map(k=>'<tr><th scope="row">'+esc(quickName(k))+'</th><td>'+esc(readout(k))+'</td></tr>').join('')+'</tbody></table></div>':'<p class="ke-muted">'+esc(l.noValues)+'</p>')+'</div>';
    s+='<h2>'+esc(l.manuals)+'</h2><ul class="ke-list ke-models" data-crew-slot="grab">'+mt.rows.map((r,i)=>{
      const mans=manualsForModel(i);
      return '<li><b>'+esc(r[0])+'</b> · '+esc(r[1])+(mans.length?'<ul class="ke-sub">'+mans.map(x=>'<li><a href="../../documents/manuals/'+encodeURI(x.file)+'" target="_blank" rel="noopener">'+esc(manualLabel(x))+'</a></li>').join('')+'</ul>':'')+'</li>';}).join('')+'</ul>';
    return s+bottom('decisions');
  }
  const RENDER=[partStart,partPanel,partFridge,partSouth,partRange,partLights,partClose,partDevices,partDecisions];

  function tabs(){
    const l=L();
    return '<div class="ke-tabs" role="tablist" aria-label="'+esc(l.part)+'">'+PARTS.map((p,i)=>{
      const name=S.lang==='es'?l.tabs[i]:((G.GOES[i]||[])[1]||l.tabs[i]);
      return '<button type="button" role="tab" class="ke-tab'+(p.soon?' is-soon':'')+'" data-step-idx="'+i+'" data-step="'+p.id+'" aria-selected="'+(i===S.step)+'"'+(i===S.step?' aria-current="page"':'')+'>'+esc(l.part+' '+i+' · '+name+(p.soon?': '+l.soon:''))+'</button>';
    }).join('')+'</div>';
  }
  /* ---------- Render and live refresh ---------- */
  function render(host,ctx){
    HOST=host;DATA=ctx.data;S.lang=ctx.lang==='es'?'es':'en';SL=fromPlan(sliders());
    LAZY=[];
    if(!host.dataset.keWired){
      host.dataset.keWired='1';
      host.addEventListener('click',svgClick);
      host.addEventListener('keydown',ev=>{if((ev.key==='Enter'||ev.key===' ')&&ev.target.closest&&ev.target.closest('svg [role="button"]')){ev.preventDefault();svgClick(ev);}});
      host.addEventListener('toggle',ev=>{const d=ev.target;if(d&&d.tagName==='DETAILS'&&d.open)fillLazy(d);},true);
    }
    host.innerHTML='<article class="job ke-job" data-step="'+PARTS[S.step].id+'" lang="'+S.lang+'">'+tabs()+'<div class="ke-part">'+RENDER[S.step]()+'</div></article>';
    wire(host);refresh();
  }
  function rerender(){if(HOST)render(HOST,{data:DATA,lang:S.lang});if(onStep)onStep();}
  /* Redraw the drawing and every readout without replacing the inputs (focus and drags survive). */
  function refresh(){
    if(!HOST)return;
    const fig=HOST.querySelector('.ke-fig[data-wall]');
    if(fig){
      const wall=fig.dataset.wall,svg=fig.querySelector('svg'),art=svg&&svg.querySelector('.ke-art'),hs=svg&&svg.querySelector('.ke-handles');
      const F=frameFor(wall),hf=HANDLES[wall];
      if(art&&ART[wall])art.innerHTML=ART[wall](F);
      if(hs&&F&&hf&&!dragging)hs.innerHTML=hf(F);
      else if(hs&&F&&hf&&dragging){
        /* Move the handles in place; the one under the finger keeps its element. */
        const tmp=document.createElementNS('http://www.w3.org/2000/svg','g');
        tmp.innerHTML=hf(F);
        tmp.querySelectorAll('.ke-handle').forEach(n=>{const cur=hs.querySelector('.ke-handle[data-key="'+n.dataset.key+'"]');if(cur){cur.setAttribute('transform',n.getAttribute('transform'));cur.setAttribute('data-value',n.getAttribute('data-value'));cur.setAttribute('aria-valuenow',n.getAttribute('aria-valuenow'));cur.innerHTML=n.innerHTML;}});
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
    }
    const cc=HOST.querySelector('[data-counter-check]');
    if(cc){const tmp=document.createElement('div');tmp.innerHTML=counterCheck(cc.dataset.counterCheck);cc.replaceWith(tmp.firstChild);}
    HOST.querySelectorAll('[data-auto]').forEach(a=>{const [pid,i]=a.dataset.auto.split(':');const it=bringList(pid)[Number(i)];const v=autoQty(pid,it||'');if(v!=null)a.textContent=v;});
    const sheet=HOST.querySelector('[data-sheet]');
    if(sheet){const tmp=document.createElement('div');tmp.innerHTML=boxSheet();if(tmp.firstChild)sheet.replaceWith(tmp.firstChild);}
    HOST.querySelectorAll('[data-tip]').forEach(p=>{const on=p.dataset.tip.split(' ').includes(S.last)&&!!S.tip;p.hidden=!on;p.textContent=on?S.tip:'';});
    eqTotals();
  }

  /* One place that writes a value: slider, number box, drag handle and "Use the suggested spot" all come here. */
  function set(k,x,from){
    const s=SL[k];if(!s)return;
    if(x===''||x==null||!fin(Number(x))){delete S.v[k];}
    else S.v[k]=Math.min(s.hi,Math.max(s.lo,Math.round(Number(x)*16)/16));
    S.last=k;S.tip=tipFor(k);
    refresh();
    if(from!=='drag'&&root.U4PlanNav&&root.U4PlanNav.reportPlanContext)root.U4PlanNav.reportPlanContext(context());
  }
  /* A tip speaks only to the value just set, and only when it helps: a warning, or the corner rule for South 1. */
  function tipFor(k){
    const l=L(),r=check(k),x=S.v[k];
    if(!fin(x))return '';
    if(k==='S1'&&x>(SL.S1.min+SL.S1.max)/2){const c=(blk('g-go3-boxes',0).calls||[])[0]||'';return (c.match(/(?:if South 1 moves|si Sur 1 se mueve)[^.]+/i)||[c])[0];}
    if(r.ok)return '';
    if(k==='E1'&&x>SL.E1.max)return l.e1High;
    if(k==='REF-1'&&x<SL['REF-1'].min)return l.refLow;
    if((k==='r1'||k==='r2')&&r.code==='strip')return l.stripTip;
    if(k==='counterH')return r.code==='codeHigh'?'':l.heightHigh;
    return '';
  }
  function choose(key,val){
    const l=L();
    S.choice[key]=S.choice[key]===val?undefined:val;
    if(S.choice[key]===undefined)delete S.choice[key];
    const v=S.choice[key];
    S.last=({floorDown:'floor'})[key]||key;
    S.tip=key==='floorDown'?(v==='no'?(lines(blk('g-go0-floor',0).text)[1]||l.floorNoTip):v==='yes'?l.floorYesTip:'')
      :key==='corner'?(v==='yes'?(lines(blk('g-go3-plan',0).text)[1]||''):v==='no'?l.cornerNo:'')
      :'';
    rerender();
  }

  /* ---------- Events ---------- */
  let dragging=null;
  /* Each figure's drawing and handles, by its data-wall. */
  const ART={east:F=>eastArt(F),south:F=>southArt(F),west:F=>westArt(F),attic:()=>atticArt().s,corner:F=>cornerArt(F),ceiling:F=>ceilingArt(F),plan:F=>planArt(F,'devices')};
  const HANDLES={east:eastHandles,south:southHandles,west:westHandles,ceiling:ceilingHandles};
  function frameFor(wall){return wall==='east'?F_EAST():wall==='south'?F_SOUTH():wall==='west'?F_WEST():wall==='corner'?F_CORNER():['plan','ceiling'].includes(wall)?F_PLAN():null;}
  function wire(host){
    host.querySelectorAll('.ke-tab').forEach(b=>b.addEventListener('click',()=>go(Number(b.dataset.stepIdx),true)));
    host.querySelectorAll('input.ke-range').forEach(inp=>inp.addEventListener('input',()=>set(inp.dataset.key,inp.value,'slider')));
    host.querySelectorAll('input.ke-num-in[data-key]').forEach(inp=>{inp.addEventListener('input',()=>set(inp.dataset.key,inp.value,'number'));inp.addEventListener('change',()=>refresh());});
    host.querySelectorAll('[data-choice]').forEach(b=>b.addEventListener('click',()=>choose(b.dataset.choice,b.dataset.val)));
    host.querySelectorAll('[data-field]').forEach(inp=>inp.addEventListener('input',()=>{
      const f=inp.dataset.field,v=inp.value===''?null:Number(inp.value);S[f]=fin(v)?v:null;
      const o=host.querySelector('[data-out="'+f+'"]');if(o)o.textContent=fin(v)?inch(v):'';
      S.last=f==='t'?'floor':'counter';S.tip=f==='counter'&&fin(v)?L().counterTip(v):(f==='t'&&fin(v)?(lines(blk('g-go0-floor',0).text)[1]||L().floorNoTip):'');
      refresh();
    }));
    host.querySelectorAll('[data-qty]').forEach(i=>i.addEventListener('input',()=>{const v=Number(i.value);S.qty[i.dataset.qty]=i.value===''?undefined:v;eqTotals();}));
    host.querySelectorAll('[data-price]').forEach(i=>i.addEventListener('input',()=>{const v=Number(i.value);if(i.value==='')delete S.price[i.dataset.price];else S.price[i.dataset.price]=v;eqTotals();}));
    /* Ticks stay on this device; Part 1's count and its Clear button follow them. */
    host.querySelectorAll('[data-tick]').forEach(c=>c.addEventListener('change',()=>{checks[c.dataset.tick]=c.checked;saveChecks();
      if(/^p1-/.test(c.dataset.tick)){const n=L().p1Ticks.filter((_,i)=>checks['p1-'+i]).length,bd=host.querySelector('[data-p1count]'),rb=host.querySelector('[data-reset-ticks="p1-"]');if(bd)bd.textContent=n+'/'+L().p1Ticks.length;if(rb)rb.hidden=!n;}
      if(PARTS[S.step].id==='close'){const cnt=closeCounts();host.querySelectorAll('[data-count]').forEach(bd=>{const i=bd.dataset.count;bd.textContent=L().closeCount(cnt[i][0],cnt[i][1]);});
        const evList=L().closeEvery||[],ev=host.querySelector('[data-every-count]');if(ev)ev.textContent=evList.filter((_,i)=>checks['every-'+i]).length+'/'+evList.length;}}));
    host.querySelectorAll('[data-reset-ticks]').forEach(b=>b.addEventListener('click',()=>{const pre=b.dataset.resetTicks;for(const k of Object.keys(checks))if(k.indexOf(pre)===0)delete checks[k];saveChecks();rerender();}));
    host.querySelectorAll('[data-pw-toggle]').forEach(b=>b.addEventListener('click',()=>{const next=!isPwOpen(PARTS[S.step].circuits);pwForce=next;pwPref=next;try{localStorage.setItem('ke-pw-open',next?'1':'0');}catch(_){}
      rerender();}));
    host.querySelectorAll('.ke-chip[data-circuit]').forEach(b=>b.addEventListener('click',()=>{const n=b.dataset.circuit||null;S.circuit=S.circuit===n?null:n;if(S.circuit)pwForce=true;rerender();}));
    host.querySelectorAll('[data-goto]').forEach(b=>{if(b.tagName==='BUTTON')b.addEventListener('click',()=>go(Number(b.dataset.goto),true));});
    host.querySelectorAll('[data-close-box]').forEach(b=>b.addEventListener('click',()=>{S.box=null;rerender();}));
    const svg=host.querySelector('.ke-fig svg');
    if(svg){svg.addEventListener('pointerdown',dragStart);svg.addEventListener('keydown',handleKey);}
  }
  /* A box tap opens its placement and selects its circuit in the widget; a run tap selects its circuit; a wall name
     on the Part 7 plan lists that wall's boxes. */
  function tapBox(id){
    S.box=S.box===id?null:id;
    const cs=(BOXCIRCUIT[id]||'').split(' ').filter(Boolean);
    if(S.box&&cs.length&&!cs.some(c=>runOn(S.circuit,c)))S.circuit=pickCircuit(cs[0]);
    if(S.circuit)pwForce=true;
    rerender();
  }
  function svgClick(ev){
    const t=ev.target&&ev.target.closest?ev.target:null;if(!t||!t.closest('svg'))return;
    if(t.closest('.ke-handle'))return;
    const g=t.closest('[data-run],[data-box],[data-wall-tap]');if(!g)return;
    if(g.dataset.run!=null){const c=pickCircuit(g.dataset.run);S.circuit=S.circuit===c?null:c;if(S.circuit)pwForce=true;rerender();}
    else if(g.dataset.box)tapBox(g.dataset.box);
    else if(g.dataset.wallTap){S.wallTap=S.wallTap===g.dataset.wallTap?null:g.dataset.wallTap;rerender();}
  }
  function svgPoint(svg,ev){
    const r=svg.getBoundingClientRect(),vb=svg.viewBox.baseVal;
    const sc=Math.min(r.width/vb.width,r.height/vb.height),ox=r.left+(r.width-vb.width*sc)/2,oy=r.top+(r.height-vb.height*sc)/2;
    return [(ev.clientX-ox)/sc+vb.x,(ev.clientY-oy)/sc+vb.y];
  }
  /* A handle moves along the wall, up and down, or both (a box with a height range, the main light). On the plan the
     along value counts west of the east wall (or of the NE corner) and the up value north of the south wall. */
  function valueAt(key,F,wall,x,y){
    const sl=SL[key],s=F.sAt(x),z=F.zAt(y);
    if(wall==='ceiling')return Math.round(((sl.words==='fromNE'||sl.words==='westOfFridge')?147-s:z)*4)/4;
    if(sl.kind==='along')return Math.round(s*4)/4;
    if(sl.kind==='over')return Math.round((z-counterTop())*4)/4;
    return Math.round(z*4)/4;
  }
  function moveTo(hEl,svg,ev){
    const wall=svg.closest('.ke-fig').dataset.wall,F=frameFor(wall);if(!F)return;
    const [x,y]=svgPoint(svg,ev),k=hEl.dataset.key,k2=hEl.dataset.key2;
    if(k2)S.v[k2]=Math.min(SL[k2].hi,Math.max(SL[k2].lo,valueAt(k2,F,wall,x,y)));
    set(k,valueAt(k,F,wall,x,y),'drag');
  }
  function dragStart(ev){
    const hEl=ev.target.closest&&ev.target.closest('.ke-handle');if(!hEl)return;
    ev.preventDefault();ev.stopPropagation();
    const svg=hEl.ownerSVGElement,x0=ev.clientX,y0=ev.clientY;let moved=false;
    try{hEl.setPointerCapture(ev.pointerId);}catch(_){}
    const mv=e=>{e.preventDefault();if(!moved&&Math.hypot(e.clientX-x0,e.clientY-y0)<5)return;moved=true;dragging=hEl.dataset.key;moveTo(hEl,svg,e);};
    const up=()=>{hEl.removeEventListener('pointermove',mv);hEl.removeEventListener('pointerup',up);hEl.removeEventListener('pointercancel',up);
      if(!moved){if(hEl.dataset.hbox)tapBox(hEl.dataset.hbox);return;}
      dragging=null;refresh();if(root.U4PlanNav&&root.U4PlanNav.reportPlanContext)root.U4PlanNav.reportPlanContext(context());};
    hEl.addEventListener('pointermove',mv);hEl.addEventListener('pointerup',up);hEl.addEventListener('pointercancel',up);
  }
  function handleKey(ev){
    const hEl=ev.target.closest&&ev.target.closest('.ke-handle');if(!hEl)return;
    const d={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[ev.key];if(!d)return;
    ev.preventDefault();
    const wall=hEl.closest('.ke-fig').dataset.wall,vert=ev.key==='ArrowUp'||ev.key==='ArrowDown';
    const k=vert&&hEl.dataset.key2?hEl.dataset.key2:hEl.dataset.key,s=SL[k],step=ev.shiftKey?1:0.25,cur=isSet(k)?S.v[k]:s.start;
    /* On a face-on wall drawn with the corner on the right, and on the plan, right is toward the smaller station. */
    const flip=!vert&&((wall==='east'&&s.kind==='along')||(wall==='ceiling'&&(s.words==='fromNE'||s.words==='westOfFridge')))?-1:1;
    set(k,cur+d*flip*step,'key');
    const again=HOST.querySelector('.ke-handle[data-key="'+hEl.dataset.key+'"]');if(again)again.focus();
  }
  function go(i,focus){
    if(!(i>=0&&i<PARTS.length))return false;
    S.step=i;S.box=null;S.circuit=null;S.wallTap=null;S.last=null;S.tip='';pwForce=null;
    try{const u=new URL(location.href);u.searchParams.set('step',PARTS[i].id);u.hash='';history.replaceState(null,'',u);}catch(_){}
    rerender();
    if(focus&&HOST){const h1=HOST.querySelector('h1');if(h1){h1.focus({preventScroll:true});}try{HOST.scrollIntoView({block:'start'});}catch(_){}}
    return true;
  }
  function context(){
    const p=PARTS[S.step];
    const vals={};for(const k of Object.keys(S.v))if(SL[k])vals[quickName(k)]=inch(S.v[k]);
    return {ok:true,planId:'kitchen-electrical',step:p.id,part:S.step,lang:S.lang,values:vals,choices:Object.assign({},S.choice),circuitFilter:S.circuit||'all'};
  }
  /* Parts that carry the plan's own hold line in the hold strip. */
  const showsHold=()=>[0,1,2,3,4,6].includes(S.step);

  root.KitchenInteractive={PARTS,find,render,go,context,showsHold,state:S,set,choose,
    get step(){return S.step;},set step(i){S.step=i;},onStep:fn=>{onStep=fn;}};
})(window);
