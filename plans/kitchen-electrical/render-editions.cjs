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
  en: '<div role="alert" style="border:4px solid #b00020;background:#fff0f0;color:#000;padding:12px 16px;margin:12px;font:600 17px/1.45 system-ui,sans-serif;break-after:page;page-break-after:always"><div style="font-size:20px;color:#b00020">STOP — correction, 16 Dec 2026: counter outlets lower, West 2 moves</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>Box centers, from the finished floor like the old 44″: West 1 and West 2 at <span style="white-space:nowrap">39-1/2″</span> (<span style="white-space:nowrap">40-1/4″</span> from the bare subfloor). East 1, East 2, South 1, South 2 at 42″ (<span style="white-space:nowrap">42-3/4″</span> from the bare subfloor). All six still horizontal GFCI.</li><li>West 1 stays 9″ north of the south step. It is the only hole in the 9″ stone strip: box front flush with the 3/4″ stone over 1/2″ backer (adjustable ring). In the West 1 stud bay only, the 2×6 blocking starts at 41″, not <span style="white-space:nowrap">40-1/4″</span>, so the box top clears it. Tape the real box first.</li><li>West 2 leaves the west wall. New spot: north wall, 6″ east of the finished west wall face (<span style="white-space:nowrap">5-1/2″</span> to 6″, never more), center <span style="white-space:nowrap">39-1/2″</span>, flush with 1/2″ drywall. Electrician confirms it is no more than 24″ along the wall from the range edge. Mount it to the side of a stud, not on the corner post.</li><li>Cable B: down into West 1, then level at <span style="white-space:nowrap">39-1/2″</span> through stud centers, round the northwest corner (drill the corner posts centered) into West 2. The range wall gets 2×6 blocking, <span style="white-space:nowrap">40-1/4″</span> to <span style="white-space:nowrap">45-3/4″</span>, face flush with the studs, and steel cleats at <span style="white-space:nowrap">43-3/4″</span> for the stone ledge. Cable B into West 1 and circuit 6 to the right base pass behind the blocking, at least <span style="white-space:nowrap">1-1/4″</span> back from the stud faces. Nail plate on each stud under a cleat. Cleat and backer screws stop inside the blocking.</li></ul><div style="font-size:18px;color:#b00020;margin-top:.5em">Still in force from 14 Dec 2026</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>80 A feeder: through the south exterior wall, up high, straight into a SOUTH-side knockout. Bottom cables stay, each with a connector.</li><li>Circuits 1 and 3 leave the NORTH side: right side from the dining room, LEFT side from the kitchen.</li><li>No cable on a stud face. Drill centered holes <span style="white-space:nowrap">1-1/4″</span> in, or plate. Recessed blocking: cable must sit <span style="white-space:nowrap">1-1/4″</span> behind the stud faces.</li><li>Range circuit 6: AFCI breaker, GFCI outlet in the right base.</li></ul><div style="margin-top:.4em">Drawings still show 44″ and West 2 on the west wall until redrawn. This box overrides any drawing.</div></div>',
  es: '<div role="alert" style="border:4px solid #b00020;background:#fff0f0;color:#000;padding:12px 16px;margin:12px;font:600 17px/1.45 system-ui,sans-serif;break-after:page;page-break-after:always"><div style="font-size:20px;color:#b00020">ALTO — corrección, 16 dic 2026: contactos de cubierta más bajos, Oeste 2 se mueve</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>Centro de caja, desde el piso terminado como los 44″ de antes: Oeste 1 y Oeste 2 a <span style="white-space:nowrap">39-1/2″</span> (<span style="white-space:nowrap">40-1/4″</span> desde el contrapiso). Este 1, Este 2, Sur 1, Sur 2 a 42″ (<span style="white-space:nowrap">42-3/4″</span> desde el contrapiso). Los seis siguen horizontales, GFCI.</li><li>Oeste 1 se queda a 9″ al norte del entrante sur. Es el único hueco en la franja de piedra de 9″: frente de la caja al ras de la piedra de 3/4″ sobre el respaldo de 1/2″ (aro ajustable). Solo en el espacio entre postes de Oeste 1, el bloque de 2×6 empieza a 41″, no a <span style="white-space:nowrap">40-1/4″</span>, para que la caja libre. Mide la caja real antes.</li><li>Oeste 2 sale del muro oeste. Nuevo lugar: muro norte, 6″ al este de la cara terminada del muro oeste (<span style="white-space:nowrap">5-1/2″</span> a 6″, nunca más), centro a <span style="white-space:nowrap">39-1/2″</span>, al ras de la tablaroca de 1/2″. El electricista confirma que queda a no más de 24″ por el muro desde la orilla de la estufa. Fíjala al costado de un poste, no en el poste de la esquina.</li><li>Cable B: baja a Oeste 1, luego a nivel a <span style="white-space:nowrap">39-1/2″</span> por el centro de los postes, da vuelta en la esquina noroeste (barrena los postes de la esquina al centro) hasta Oeste 2. El muro de la estufa lleva bloque de 2×6, de <span style="white-space:nowrap">40-1/4″</span> a <span style="white-space:nowrap">45-3/4″</span>, al ras de la cara de los postes, y escuadras de acero a <span style="white-space:nowrap">43-3/4″</span> para la repisa de piedra. El cable B a Oeste 1 y el circuito 6 a la base derecha pasan detrás del bloque, al menos a <span style="white-space:nowrap">1-1/4″</span> de la cara de los postes. Placa de acero en cada poste bajo una escuadra. Los tornillos de escuadras y respaldo no pasan del bloque.</li></ul><div style="font-size:18px;color:#b00020;margin-top:.5em">Sigue vigente del 14 dic 2026</div><ul style="margin:.3em 0 0 1.1em;padding:0"><li>Alimentador de 80 A: por el muro exterior sur, en alto, directo a un agujero del costado SUR. Los cables de abajo se quedan, cada uno con conector.</li><li>Circuitos 1 y 3 salen por el costado NORTE: derecho desde el comedor, IZQUIERDO desde la cocina.</li><li>Ningún cable sobre la cara de un poste. Barrenos al centro a <span style="white-space:nowrap">1-1/4″</span>, o placa. Bloque hundido: el cable a <span style="white-space:nowrap">1-1/4″</span> detrás de los postes.</li><li>Circuito 6 (estufa): pastilla AFCI, contacto GFCI en la base derecha.</li></ul><div style="margin-top:.4em">Los dibujos aún muestran 44″ y Oeste 2 en el muro oeste hasta que se redibujen. Este cuadro manda sobre cualquier dibujo.</div></div>'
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
