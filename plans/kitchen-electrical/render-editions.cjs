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
function emit(product, lang, content){
  const title = D.tx(lang, product==='builder'?'Kitchen electrical · Builder drawings':'Kitchen electrical · Illustrated guide',product==='builder'?'Cocina · Planos eléctricos':'Cocina · Guía eléctrica ilustrada');
  const other=lang==='es'?'en':'es';
  const nav='<a href="'+product+'-'+lang+'.pdf">PDF</a> · <a href="'+product+'-'+other+'.html">'+(other==='es'?'Español':'English')+'</a> · <a href="'+(product==='builder'?'diy':'builder')+'-'+lang+'.html">'+D.tx(lang,product==='builder'?'Illustrated guide':'Builder drawings',product==='builder'?'Guía ilustrada':'Planos técnicos')+'</a> · <a href="index.html?lang='+lang+'">'+D.tx(lang,'Interactive steps','Pasos interactivos')+'</a>';
  const vendorCss='<link rel="stylesheet" href="../vendor/u4-live-ai-widget.css"><link rel="stylesheet" href="../vendor/u4-pin-dragger.css">';
  const vendorJs='<script src="../vendor/u4-live-ai-widget.js"></script><script src="../vendor/u4-pin-dragger.js"></script>';
  fs.writeFileSync(path.join(root,product+'-'+lang+'.html'),'<!doctype html><html lang="'+lang+'"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+css+'</style>'+vendorCss+'<nav class="editionbar" aria-label="'+D.tx(lang,'Editions','Ediciones')+'">'+nav+'</nav><main>'+content+'</main>'+vendorJs+'</html>');
}
for(const l of ['en','es']){
  emit('builder',l,B.front(data,l)+['east','south','west','north'].map(w=>B.wallSheet(data,w,l)).join('')+details.pages(data,l)+require('./wiring.js').sheets(data,l));
  emit('diy',l,T.units.map((u,i)=>T.page(data,l,i)).join('')+details.openSheet(data,l,true));
}

// Embed only fields required by the drawings. Project status records and raw metadata stay out of the fallback.
const pick=(v,keys)=>Object.fromEntries(keys.filter(k=>k in v).map(k=>[k,v[k]]));
const geom=data.room_geometry_in,walls={};
for(const [name,w] of Object.entries(geom.walls)){
  const reduced=pick(w,['length_in','range_run_length_in','recess_step_depth_in','recess_wall_length_in','provenance']);
  for(const key of ['zones_from_se_north_in','zones_from_se_west_in','zones_from_south_step_north_in','wall_features_from_se_west_in','exclusion_zones']){
    if(w[key])reduced[key]=w[key].map(z=>pick(z,['id','type','start_in','end_in','height_in','sill_aff_in','head_aff_in','height_aff_in','s_from_se_start_in','s_from_se_end_in','aff_bottom_in','aff_top_in']));
  }
  if(w.hood_and_chase)reduced.hood_and_chase=pick(w.hood_and_chase,['center_from_south_step_in']);
  walls[name]=reduced;
}
const visible={
  ...pick(data,['module_id','revision']),
  governing_sources:pick(data.governing_sources,['kitchen_spec','electrical_spec']),
  room_geometry_in:{...pick(geom,['ceiling_height_aff','counter_height_aff']),walls},
  subpanel_dining:pick(data.subpanel_dining,['active_new_subpanel_circuits','open_spares','kitchen_backside_station_from_se_model_in']),
  kitchen_devices:data.kitchen_devices.map(v=>pick(v,['id','wall','space','station_in','aff_in','east_west_x_in','south_north_y_in','project_box_capacity_target_cuin','stations_from_se_in'])),
  planned_wire_routes:data.planned_wire_routes.map(v=>pick(v,['sp','cut_length_ft','alternate_in_wall_length_ft','wire_gauge_awg','jacket_color','breaker_amps'])),
  accessible_attic_jboxes:data.accessible_attic_jboxes.filter(v=>v.id.startsWith('JB-KIT-')).map(v=>pick(v,['id','x_in','y_in']))
};
const entry=path.join(root,'index.html'),base=fs.readFileSync(entry,'utf8');
const pattern=/(<script id="ke-issued" type="application\/json">)[\s\S]*?(<\/script>)/;
if(!pattern.test(base))throw Error('Kitchen fallback slot missing');
fs.writeFileSync(entry,base.replace(pattern,(_,start,end)=>start+JSON.stringify(visible).replace(/</g,'\\u003c')+end));
