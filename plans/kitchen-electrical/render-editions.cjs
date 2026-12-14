/* Run from any working directory. Reads only the named kitchen plan; writes this plan's HTML editions. */
const fs = require('node:fs');
const path = require('node:path');
const B = require('./builder.js');
const D = require('./artwork.js');
const details = require('./details.js');
const T=require('./teaching.js');
const root = __dirname;
const data = JSON.parse(fs.readFileSync(path.join(root,'../../content/data/kitchen-electrical-plan-data.json')));
const css = fs.readFileSync(path.join(root,'editions.css'),'utf8');
const guidedCss = fs.readFileSync(path.join(root,'guided.css'),'utf8');
const STOP_BOX = {
  en: '<div role="alert" style="border:4px solid #b00020;background:#fff0f0;color:#000;padding:12px 16px;margin:12px;font:600 17px/1.45 system-ui,sans-serif"><div style="font-size:20px;color:#b00020">STOP — correction, 14 Dec 2026</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>80 A feeder: through the south exterior wall, up high, straight into a SOUTH-side knockout. Bottom cables stay, each with a connector.</li><li>Circuits 1 and 3 leave the NORTH side: right side from the dining room, LEFT side from the kitchen.</li><li>No cable on a stud face. Drill centered holes 1-1/4″ in, or plate. Recessed blocking: cable must sit 1-1/4″ behind the stud faces.</li><li>Range circuit 6: AFCI breaker, GFCI outlet in the right base. This box overrides any drawing.</li></ul></div>',
  es: '<div role="alert" style="border:4px solid #b00020;background:#fff0f0;color:#000;padding:12px 16px;margin:12px;font:600 17px/1.45 system-ui,sans-serif"><div style="font-size:20px;color:#b00020">ALTO — corrección, 14 dic 2026</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>Alimentador de 80 A: por el muro exterior sur, en alto, directo a un agujero del costado SUR. Los cables de abajo se quedan, cada uno con conector.</li><li>Circuitos 1 y 3 salen por el costado NORTE: derecho desde el comedor, IZQUIERDO desde la cocina.</li><li>Ningún cable sobre la cara de un poste. Barrenos al centro a 1-1/4″, o placa. Bloque hundido: el cable a 1-1/4″ detrás de los postes.</li><li>Circuito 6 (estufa): pastilla AFCI, contacto GFCI en la base derecha. Este cuadro manda sobre cualquier dibujo.</li></ul></div>'
};
function emit(product, lang, content, sheetCss=css){
  const title = (lang==='en'?B.REVIEW_STATUS+' · ':'')+D.tx(lang, product==='builder'?'Kitchen electrical · Builder Plan':'Kitchen electrical · Guided Plan',product==='builder'?'Cocina · Plan de obra eléctrico':'Cocina · Plan guiado eléctrico');
  const other=lang==='es'?'en':'es';
  const nav='<a href="'+product+'-'+lang+'.pdf">PDF</a> · <a href="'+product+'-'+other+'.html">'+(other==='es'?'Español':'English')+'</a> · <a href="'+(product==='builder'?'diy':'builder')+'-'+lang+'.html">'+D.tx(lang,product==='builder'?'Guided Plan':'Builder Plan',product==='builder'?'Plan guiado':'Plan de obra')+'</a> · <a href="index.html?lang='+lang+'">'+D.tx(lang,'Interactive Plan','Plan interactivo')+'</a>';
  const vendorCss='<link rel="stylesheet" href="../vendor/u4-live-ai-widget.css"><link rel="stylesheet" href="../vendor/u4-pin-dragger.css">';
  const vendorJs='<script src="../vendor/u4-live-ai-widget.js"></script><script src="../vendor/u4-pin-dragger.js"></script>';
  fs.writeFileSync(path.join(root,product+'-'+lang+'.html'),'<!doctype html><html lang="'+lang+'"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+sheetCss+'</style>'+vendorCss+'<nav class="editionbar" aria-label="'+D.tx(lang,'Editions','Ediciones')+'">'+nav+'</nav><main>'+(STOP_BOX[lang]||'')+content+'</main>'+vendorJs+'</html>');
}
/* R14: one page group per crew part, in the approved order. Part 5 (kitchen lights) comes from go-lights.js, after
   the west range wall. The Builder Plan is written here in English only; builder-es.html is its hand-made Spanish and
   is not overwritten. The Guided Plan is written in both languages: diy-es.html comes from guided.js with the Spanish
   words in guided-words-es.js. */
const G=require('./goes.js');
const GL=require('./go-lights.js');
/* The Guided Plan: crew task cards, one numbered action per drawing, in guided.js with its own guided.css. */
const GV=require('./guided.js');
B.resetSheets();emit('builder','en',G.builderGo0(data,'en')+G.builderPanel(data,'en')+G.builderFridge(data,'en')+G.builderSouth(data,'en')+G.builderWest(data,'en')+GL.builderLights(data,'en')+G.builderBeforeClose(data,'en')+G.builderDevices(data,'en')+G.builderReference(data,'en'));
const diyLangs=(process.env.KE_LANGS||'en,es').split(',');
for(const l of diyLangs)emit('diy',l,GV.guided(data,l),l==='es'?guidedCss+GV.ES_PRINT_CSS:guidedCss);

// Embed only fields required by the drawings. Project status records and raw metadata stay out of the fallback.
const pick=(v,keys)=>Object.fromEntries(keys.filter(k=>k in v).map(k=>[k,v[k]]));
const geom=data.room_geometry_in,walls={};
for(const [name,w] of Object.entries(geom.walls)){
  const reduced=pick(w,['length_in','range_run_length_in','recess_step_depth_in','recess_wall_length_in','provenance']);
  for(const key of ['zones_from_se_north_in','zones_from_se_west_in','zones_from_south_step_north_in','wall_features_from_se_west_in','exclusion_zones']){
    if(w[key])reduced[key]=w[key].map(z=>pick(z,['id','type','start_in','end_in','height_in','sill_aff_in','head_aff_in','height_aff_in','s_from_se_start_in','s_from_se_end_in','aff_bottom_in','aff_top_in','photo_scaled_start_in','photo_scaled_end_in','aff_bottom_model_in','aff_top_photo_in','station_in','run_aff_in','run_end_in']));
  }
  if(w.hood_and_chase)reduced.hood_and_chase=pick(w.hood_and_chase,['center_from_south_step_in','hood_bottom_target_aff_in','hood_canopy_top_at_67_5_aff_in']);
  walls[name]=reduced;
}
const visible={
  ...pick(data,['module_id','revision']),
  governing_sources:pick(data.governing_sources,['kitchen_spec','electrical_spec']),
  room_geometry_in:{...pick(geom,['ceiling_height_aff','counter_height_aff']),walls},
  subpanel_dining:pick(data.subpanel_dining,['active_new_subpanel_circuits','open_spares','kitchen_backside_station_from_se_model_in']),
  kitchen_devices:data.kitchen_devices.map(v=>pick(v,['id','wall','space','station_in','aff_in','east_west_x_in','south_north_y_in','project_box_capacity_target_cuin','stations_from_se_in','offset_from_south_wall_in','shade_bottom_aff_in'])),
  planned_wire_routes:data.planned_wire_routes.map(v=>pick(v,['sp','cut_length_ft','cable_a_cut_length_ft','cable_b_cut_length_ft','w1_w2_cut_length_ft','leg_cut_lengths_ft','alternate_in_wall_length_ft','wire_gauge_awg','jacket_color','breaker_amps'])),
  accessible_attic_jboxes:data.accessible_attic_jboxes.filter(v=>v.id.startsWith('JB-KIT-')).map(v=>pick(v,['id','x_in','y_in']))
};
const entry=path.join(root,'index.html'),base=fs.readFileSync(entry,'utf8');
const pattern=/(<script id="ke-issued" type="application\/json">)[\s\S]*?(<\/script>)/;
if(!pattern.test(base))throw Error('Kitchen fallback slot missing');
fs.writeFileSync(entry,base.replace(pattern,(_,start,end)=>start+JSON.stringify(visible).replace(/</g,'\\u003c')+end));
