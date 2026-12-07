/* The onsite flow projects one authored static teaching unit at a time.
   The builder and PDF editions keep the snapshot with which they were published. */
(function(){
  'use strict';
  const D=window.KitchenDraw,B=window.KitchenBuilder,G=window.KitchenDetails,T=window.KitchenTeaching;
  const body=document.getElementById('u4hBody'), technical=document.getElementById('current-builder');
  const params=new URLSearchParams(location.search);
  const snapshot=JSON.parse(document.getElementById('ke-issued').textContent);
  let data=snapshot,lang=['es','ru'].includes(params.get('lang'))?params.get('lang'):'en',source='snapshot';
  let step=0,circuit=0,lastData=null,notice='';
  let checks={};
  try{checks=JSON.parse(sessionStorage.getItem('ke-r10-checks')||'{}');}catch(_){}
  const labels=(en,es,ru)=>D.tx(lang,en,es,ru);
  function chooseStep(value){
    const aliases={floor:'orient',panel:'walk',outlets:'east',subpanel:'east',north:'lights',wires:'walk',holds:'walk',entry:'lights',overview:'orient',playbyplay:'orient',walls:'east',materials:'walk',datum:'datum'};
    const key=String(value||'').toLowerCase();
    if(/^\d+$/.test(key)){const n=Number(key)-1;return n>=0&&n<T.units.length?n:-1;}
    return T.units.findIndex(u=>u.id===(aliases[key]||key));
  }
  function stepTo(i,focus=false){
    if(i<0||i>=T.units.length)return false;
    step=i;circuit=0;
    const url=new URL(location.href);url.searchParams.set('step',T.units[i].id);history.replaceState(null,'',url);
    try{sessionStorage.setItem('ke-r10-step',T.units[i].id);}catch(_){}
    draw();
    if(focus)body.querySelector('h1').focus({preventScroll:false});
    return true;
  }
  function state(){
    const u=T.units[step];
    return {ok:true,planId:'kitchen-electrical',step:u.id,pbpStep:step+1,revision:data.revision,liveSource:source,circuitFilter:circuit||'all',lang,
      summary:[labels(...u.title),labels(...u.act),labels(...u.check)].join(' '), holds:B.guarded(data,lang)};
  }
  function model(d,meta){
    if(d===lastData)return true;
    try{
      if(!d||d.module_id!==snapshot.module_id||!d.kitchen_devices?.some(v=>v.id==='SW-ENTRY'&&Number.isFinite(v.project_box_capacity_target_cuin))||!d.revision)throw new Error('edition');
      // Require every displayed primary anchor; zero is a valid value.
      const ids=snapshot.kitchen_devices.map(v=>v.id);
      if(!ids.every(id=>d.kitchen_devices.some(v=>v.id===id)))throw new Error('devices');
      for(const v of d.kitchen_devices.filter(x=>D.wallNames[x.wall]))if(!Number.isFinite(v.station_in)||!Number.isFinite(v.aff_in))throw new Error('location');
      if(![1,2,3,4,5,6,7,8,9].every(n=>d.planned_wire_routes.some(r=>r.sp===n&&Number.isFinite(r.cut_length_ft))))throw new Error('routes');
      if(!d.room_geometry_in?.walls?.east?.exclusion_zones?.length||!d.accessible_attic_jboxes?.some(v=>v.id==='JB-KIT-SOUTH'))throw new Error('geometry');
      const previous=data;data=d;
      try{draw(true);}catch(e){data=previous;draw(true);throw e;}
      window.KitchenComparisonSeed=d;
      source=meta?.source||'saved';lastData=d;notice='';draw();
      return true;
    }catch(e){
      notice=labels('Current data could not be applied. Showing the last usable drawing.','No se pudieron aplicar los datos. Se muestra el último dibujo válido.','Данные не применены. Показан последний доступный чертёж.');
      if(window.U4PlanNav?.rejectPlanData)window.U4PlanNav.rejectPlanData(notice);
      draw();return false;
    }
  }
  function toolbar(u){
    const opts=T.units.map((v,i)=>'<option value="'+i+'" '+(i===step?'selected':'')+'>'+(i+1)+' · '+labels(...v.title)+'</option>').join('');
    return '<div class="stepsnav"><label>'+labels('Step','Paso','Шаг')+' <select id="ke-step">'+opts+'</select></label><span class="eyebrow">'+(step+1)+' / '+T.units.length+'</span></div>';
  }
  function textAside(u){
    let s=(u.method?G.paragraphs(labels(...u.method),' data-ke-method'):'')+'<h2>'+labels('Check before continuing','Comprueba antes de seguir','Перед следующим шагом')+'</h2><div data-crew-slot="check"><label class="u4h-check-row"><input type="checkbox" id="ke-check" '+(checks[u.id]?'checked':'')+'> '+labels(...u.check)+'</label></div>';
    if(u.id==='east')s+='<p class="hold" data-crew-slot="guard">'+T.zone(data,lang)+'</p>';
    if(u.id==='lights')s+='<p class="note">'+T.pendants(data,lang)+'</p>';
    s+=(T.openFor[u.id]||[]).map(k=>B.openItem(lang,k)).join('')+(T.acceptedFor[u.id]||[]).map(k=>B.acceptedItem(lang,k)).join('');
    if(u.id==='orient'){
      /* Same guarded text as the builder sheet, after its lead sentence (the hold bar prints that), as two short
         hold paragraphs so each stays scannable onsite. */
      const parts=(B.guarded(data,lang).match(/[^.]+\.(?:\s+|$)/g)||[B.guarded(data,lang)]).slice(1),cut=Math.min(1,parts.length-1)||parts.length;
      s+=[parts.slice(0,cut),parts.slice(cut)].filter(x=>x.length).map(x=>'<p class="hold" data-crew-slot="guard">'+x.join('').trim()+'</p>').join('');
    }
    return s;
  }
  /* Hold bar: the lead sentence of the plan's own hold text (builder.js guarded). The rest of that text, with the
     permit wording unchanged, stays in step 1. Text only, no task id. Hidden when the plan carries no hold. */
  function holdBar(){
    const el=document.getElementById('u4hHoldStrip');
    if(!el)return;
    const full=String(B.guarded(data,lang)||'').trim();
    if(!full){el.hidden=true;el.innerHTML='';return;}
    const lead=(full.match(/[^.]+\.(?:\s+|$)/)||[full])[0].trim();
    el.hidden=false;
    el.innerHTML='<div class="u4h-hold-lead" data-crew-slot="hold"><strong>'+labels('Active hold','Pendiente activo','Активная пауза')+':</strong> '+lead+' '+labels('Details in step 1.','Detalles en el paso 1.','Подробности в шаге 1.')+'</div>';
  }
  function draw(builderToo=false){
    const u=T.units[step],locLang=lang==='es'?'es':'en';
    holdBar();
    if(builderToo)technical.innerHTML=B.front(data,lang)+['east','south','west','north'].map(w=>B.wallSheet(data,w,lang)).join('')+G.pages(data,lang)+window.KitchenWiring.sheets(data,lang);
    const selected=circuit?data.planned_wire_routes.find(r=>r.sp===circuit):null;
    const diagram=selected?G.trace(data,circuit,lang):T.graph(data,lang,u);
    const routePicker=(u.circuits||[]).map(n=>'<button type="button" data-ke-circuit="'+n+'" aria-pressed="'+(n===circuit)+'">#'+n+' · '+D.tx(lang,...B.circuits[n].name)+'</button>').join('');
    body.innerHTML='<article class="job" data-step="'+u.id+'">'+toolbar(u)+'<h1 tabindex="-1">'+labels(...u.title)+'</h1><p class="intro" data-crew-slot="actions">'+labels(...u.act)+'</p>'+
      '<div class="two"><figure class="u4h-svg-wrap" data-wall="'+(u.wall||'floor')+'">'+diagram+'<figcaption data-crew-slot="where">'+ (selected?(B.circuits[circuit].upstream?labels('Route schematic · kitchen part only · feed-in point not located','Esquema de ruta · solo el tramo de cocina · llegada sin ubicar','Схема трассы · только кухонная часть · точка ввода не определена'):labels('Route schematic · trace by circuit','Esquema de ruta · sigue el circuito','Схема трассы по цепи')):u.id==='fish'?labels('Wall section · existing lath and plaster','Sección de muro · listón y yeso existentes','Разрез стены · штукатурка по дранке'):u.wiring?window.KitchenWiring.legend(lang,u.id):u.id==='boxes'?labels('Attic box locations · diagrammatic','Ubicaciones propuestas en el ático','Схема размещения чердачных коробок'):u.id==='datum'?labels('Floor section','Sección de piso','Разрез пола'):u.wall?D.title(lang,u.wall):labels('Orientation plan','Planta de ubicación','План ориентации'))+'</figcaption></figure><div>'+textAside(u)+'</div></div>'+
      (routePicker?'<h2>'+labels('Follow a circuit','Sigue un circuito','Проследите цепь')+'</h2><div class="circuit-picks">'+routePicker+'</div>'+(selected?B.route(data,circuit,lang):''):'')+B.wireKey(data,lang,u.circuits)+
      '<details><summary>'+labels('Tools, tip & marking dimensions','Herramientas, consejo y cotas','Инструменты, советы и размеры')+'</summary><p data-crew-slot="grab"><strong>'+labels('Bring','Lleva','Подготовьте')+'</strong> · '+labels(...u.tools)+'</p><p>'+labels(...u.tip)+'</p>'+(u.wall&&u.id!=='datum'?D.schedule(data,lang,u.wall)+'<p>'+B.access(lang,u.wall)+'</p>':'')+'</details>'+
      '<div class="stepsnav"><button type="button" data-ke-move="-1" '+(!step?'disabled':'')+'>'+labels('← Previous','← Anterior','← Назад')+'</button><button type="button" data-ke-move="1" '+(step===T.units.length-1?'disabled':'')+'>'+labels('Next →','Siguiente →','Далее →')+'</button></div><div class="techlinks"><a href="builder-'+locLang+'.html#'+u.sheet+'">'+labels('Builder drawing','Plano técnico','Рабочий чертёж (EN)')+'</a><a href="diy-'+locLang+'.html#step-'+(step+1)+'">'+labels('Illustrated guide','Guía ilustrada','Печатная памятка (EN)')+'</a><button type="button" id="ke-compare">'+labels('Layout tools','Comparar trazos','Сравнить варианты')+'</button></div><small aria-live="polite">'+D.esc(notice||data.revision)+'</small></article>';
    const box=body.querySelector('#ke-check');
    if(box)box.onchange=()=>{checks[u.id]=box.checked;try{sessionStorage.setItem('ke-r10-checks',JSON.stringify(checks));}catch(_){}};
    body.querySelector('#ke-step').addEventListener('change',e=>stepTo(Number(e.target.value),true));
    body.querySelectorAll('[data-ke-move]').forEach(btn=>btn.onclick=()=>stepTo(step+Number(btn.dataset.keMove),true));
    body.querySelectorAll('[data-ke-circuit]').forEach(btn=>btn.onclick=()=>{const n=Number(btn.dataset.keCircuit);circuit=circuit===n?0:n;draw();});
    body.querySelector('#ke-compare').onclick=()=>{window.U4PlanNav?.setMode('blueprint');const tools=document.getElementById('comparison-tools');tools.open=true;tools.scrollIntoView();};
    window.U4ZoomPan?.attach();window.U4PinDragger?.attach();
    window.U4PlanNav?.reportPlanContext(state());
  }
  function show(arg){const raw=typeof arg==='object'?(arg.pbpStep||arg.step||arg.view):arg;const i=chooseStep(raw);if(i>=0)stepTo(i);return state();}
  window.U4PlanControl={showView:show,applyLiveData:model,reloadLiveData:t=>t?.data?model(t.data,t.meta):false,getState:state,
    applyChange:args=>{
      if(['floor','datum','counter_height'].includes(args?.action)){
        window.U4PlanNav?.setMode('blueprint');const ed=document.getElementById('comparison-tools');ed.open=true;
        if(args.action==='counter_height')window.U4PLAN?.applyLocalPatch({counter_outlet_height_in:Number(args.value)});
        else window.U4PLAN?.setFloorCondition(['done','finished'].includes(args.value)?'finished_installed':'bare_subfloor');
        ed.scrollIntoView();return true;
      }return false;
    }};
  function boot(){
    /* Older links carried the step in the hash (#step=…, #pbp=N); accept both forms. */
    const fromHash=()=>{const h=new URLSearchParams(location.hash.replace(/^#/,''));return h.get('step')||h.get('pbp')||'';};
    const urlStep=chooseStep(params.get('step')||params.get('view')||fromHash());let saved=-1;
    window.addEventListener('hashchange',()=>{const i=chooseStep(fromHash());if(i>=0&&i!==step)stepTo(i);});
    try{saved=chooseStep(sessionStorage.getItem('ke-r10-step'));}catch(_){}
    step=urlStep>=0?urlStep:saved>=0?saved:0;
    if(window.U4PlanNav?.STATIC_PDF_MAP)window.U4PlanNav.STATIC_PDF_MAP['kitchen-electrical']={en:'./diy-en.pdf',es:'./diy-es.pdf'};
    window.U4PlanNav?.init({planId:'kitchen-electrical',headerEl:document.getElementById('u4hTopbar'),onLangChange:l=>{lang=['en','es','ru'].includes(l)?l:'en';draw(true);},onPlanData:model,autoHydrate:location.protocol!=='file:'});
    lang=window.U4PlanNav?.getLang()||lang;
    window.U4LiveAi?.init({planId:'kitchen-electrical',room:'kitchen',titleEn:'Kitchen electrical',titleEs:'Instalación eléctrica de cocina',titleRu:'Электрика кухни',getContext:state});
    draw(true);
  }
  document.addEventListener('DOMContentLoaded',boot,{once:true});
})();
