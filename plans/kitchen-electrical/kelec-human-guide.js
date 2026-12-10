/* Kitchen electrical R14 Interactive Plan: page glue. Boots the shared plan shell (top bar, language, theme,
   Refresh, AI helper, pins, zoom), prints the plan's own hold line, and hands every part to interactive.js.
   The Builder Plan and the Guided Plan keep the snapshot they were published with (#ke-issued). */
(function(){
  'use strict';
  const B=window.KitchenBuilder,KI=window.KitchenInteractive;
  const body=document.getElementById('u4hBody');
  const params=new URLSearchParams(location.search);
  const snapshot=JSON.parse(document.getElementById('ke-issued').textContent);
  let data=snapshot,lang=params.get('lang')==='es'?'es':'en',lastData=null,source='snapshot';
  const tx=(en,es)=>lang==='es'?es:en;

  /* Hold bar: the lead sentence of the plan's own hold text (builder.js guarded), on the parts it touches.
     Text only, no task id. Hidden when the plan carries no hold or the open part has nothing to hold. */
  function holdBar(){
    const el=document.getElementById('u4hHoldStrip');
    if(!el)return;
    const full=String(B.guarded(data,lang)||'').trim();
    if(!full||!KI.showsHold()){el.hidden=true;el.innerHTML='';}
    else{el.hidden=false;
      el.innerHTML='<div class="u4h-hold-lead" data-crew-slot="hold"><strong>'+tx('Active hold','Pendiente activo')+':</strong> '+full.replace(/[<>&]/g,'')+'</div>';}
    /* Update line while the Interactive Plan is redone (2026-12-08): the fridge outlet moved; the Guided Plan leads. */
    const up=document.getElementById('keUpdateLine');
    if(up)up.innerHTML='<strong>'+tx('Update','Aviso')+':</strong> '+
      tx('breakers 2 and 3 swapped: 2 Counter #2 (south and west counters), 3 the fridge, its outlet 12″ up, flush. The range plugs in inside the right base; no outlet behind the range. Follow the Guided Plan while this page is redone.',
         'pastillas 2 y 3 intercambiadas: 2 Cubierta #2 (cubiertas sur y oeste), 3 el refrigerador, su caja a 12″ del piso, normal. La estufa se conecta dentro del gabinete derecho; sin contacto detrás de la estufa. Siga el Plan guiado mientras se rehace esta página.');
  }
  /* Printing follows the screen (2026-12-09): the top bar's Print PDF opens this part's packet in the language on
     screen (packets/g-N-en.pdf or -es.pdf; Russian has no edition, so English); the part's bottom links the whole
     Guided PDF in the same language. Browser print (Cmd+P) prints the part itself: the shell shows the plan in print
     only when the body carries data-print-human, and interactive.css hides the controls. */
  function printTarget(){
    const i=Math.max(0,KI.step||0),lg=lang==='es'?'es':'en',pair={en:'./packets/g-'+i+'-en.pdf',es:'./packets/g-'+i+'-es.pdf'};
    if(window.U4PlanNav?.STATIC_PDF_MAP)window.U4PlanNav.STATIC_PDF_MAP['kitchen-electrical']=pair;
    const a=document.getElementById('u4hPdfBtn');if(a)a.setAttribute('href',pair[lg]);
  }
  function draw(){
    holdBar();
    KI.render(body,{data,lang});
    window.U4ZoomPan?.attach();window.U4PinDragger?.attach();
    window.U4PlanNav?.reportPlanContext(state());
    printTarget();
  }
  function state(){return Object.assign(KI.context(),{revision:data.revision,liveSource:source,holds:B.guarded(data,lang)});}
  /* Live plan data after a Refresh: used only when it carries everything the drawings read. */
  function model(d,meta){
    if(d===lastData)return true;
    try{
      if(!d||d.module_id!==snapshot.module_id||!d.revision)throw new Error('edition');
      const g=d.room_geometry_in&&d.room_geometry_in.walls;
      if(!g||!g.east||!g.south||!g.west||!Number.isFinite(g.east.length_in)||!Number.isFinite(g.west.range_run_length_in))throw new Error('geometry');
      if(![1,2,3,4,5,6,7,8].every(n=>(d.planned_wire_routes||[]).some(r=>r.sp===n&&r.wire_gauge_awg&&r.jacket_color)))throw new Error('routes');
      const previous=data;data=d;
      try{draw();}catch(e){data=previous;draw();throw e;}
      source=meta?.source||'saved';lastData=d;
      return true;
    }catch(e){
      window.U4PlanNav?.rejectPlanData?.(tx('Current data could not be applied. Showing the last usable drawing.','No se pudieron aplicar los datos. Se muestra el último dibujo válido.'));
      draw();return false;
    }
  }
  function show(arg){const raw=typeof arg==='object'&&arg?(arg.step||arg.part||arg.view):arg;const i=KI.find(raw);if(i>=0)KI.go(i,false);return state();}
  window.U4PlanControl={showView:show,applyLiveData:model,reloadLiveData:t=>t?.data?model(t.data,t.meta):false,getState:state,
    applyChange:args=>{
      if(args?.action==='set'&&args.key&&args.value!=null){KI.set(String(args.key),Number(args.value),'ai');return true;}
      return false;
    }};
  function boot(){
    /* Older links carried the step in the hash (#step=…); accept both forms. */
    const fromHash=()=>new URLSearchParams(location.hash.replace(/^#/,'')).get('step')||'';
    const i=KI.find(params.get('step')||params.get('view')||fromHash());
    KI.step=i>=0?i:0;
    window.addEventListener('hashchange',()=>{const j=KI.find(fromHash());if(j>=0&&j!==KI.step)KI.go(j,false);});
    KI.onStep(()=>{holdBar();window.U4ZoomPan?.attach();window.U4PinDragger?.attach();window.U4PlanNav?.reportPlanContext(state());printTarget();});
    document.body.setAttribute('data-print-human','1');
    printTarget();
    window.U4PlanNav?.init({planId:'kitchen-electrical',headerEl:document.getElementById('u4hTopbar'),onLangChange:l=>{lang=l==='es'?'es':'en';draw();},onPlanData:model,autoHydrate:location.protocol!=='file:'});
    const navLang=window.U4PlanNav?.getLang?.();if(navLang)lang=navLang==='es'?'es':'en';
    window.U4LiveAi?.init({planId:'kitchen-electrical',room:'kitchen',titleEn:'Kitchen electrical',titleEs:'Instalación eléctrica de cocina',titleRu:'Электрика кухни',getContext:state});
    draw();
  }
  document.addEventListener('DOMContentLoaded',boot,{once:true});
})();
