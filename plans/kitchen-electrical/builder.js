(function(root){
  'use strict';
  const D=typeof module!=='undefined'&&module.exports?require('./artwork.js'):root.KitchenDraw;
  const {tx,esc,num,title,schedule,elevation,elevationSheet,keyplan,cn}=D;
  const byNo=(x,y)=>cn(x)-cn(y);
  const REV='R14';
  /* Each circuit: the wall it serves, its plain name, and its route written as a sentence (no arrow strips). */
  const circuits={
    1:{wall:'east',name:['East counter','Cubierta este','Восточная столешница'],stops:['E1','E2'],
       path:['From the Dining Subpanel through the wall to the first east counter outlet, a GFCI with the feed on LINE. From its LOAD side, on to the second east counter outlet.',
             'Del Subtablero del comedor por el muro al primer contacto de la cubierta este, un GFCI con la alimentación en LINE. Desde su lado LOAD, sigue al segundo contacto de la cubierta este.']},
    2:{wall:'south',alsoWalls:['west'],name:['South & west counters','Cubiertas sur y oeste','Южная и западная столешницы'],stops:['JB-KIT-SOUTH','S1','S2','JB-KIT-WEST','W1','W2'],
       path:['From the Dining Subpanel up to the kitchen south attic box, where the circuit splits in two. One branch drops to the first south counter outlet (a GFCI, feed on LINE) and from its LOAD side to the second south counter outlet. The other branch runs across the attic to the kitchen west attic box and drops to the first west counter outlet (a GFCI, feed on LINE), then from its LOAD side to the second west counter outlet.',
             'Del Subtablero del comedor sube a la caja sur de la cocina en el ático, donde el circuito se divide en dos. Un ramal baja al primer contacto de la cubierta sur (GFCI, alimentación en LINE) y desde su lado LOAD al segundo contacto sur. El otro ramal cruza el ático hasta la caja oeste de la cocina y baja al primer contacto de la cubierta oeste (GFCI, alimentación en LINE), y desde su lado LOAD al segundo contacto oeste.']},
    4:{wall:'east',name:['Refrigerator','Refrigerador','Холодильник'],stops:['REF'],
       path:['From the Dining Subpanel through the wall to the refrigerator outlet.','Del Subtablero del comedor por el muro al contacto del refrigerador.']},
    5:{wall:'south',name:['Dishwasher','Lavavajillas','Посудомоечная машина'],stops:['JB-KIT-SOUTH','DW · LINE'],
       path:['From the Dining Subpanel up to the kitchen south attic box, then down to the dishwasher GFCI outlet in the sink cabinet, feed on LINE.','Del Subtablero del comedor sube a la caja sur de la cocina en el ático y baja al contacto GFCI del lavavajillas en el gabinete del fregadero, alimentación en LINE.']},
    6:{wall:'south',name:['Disposal','Triturador','Измельчитель'],stops:['JB-KIT-SOUTH','GD · LINE'],
       path:['From the Dining Subpanel up to the kitchen south attic box, then down to the disposal GFCI outlet in the sink cabinet, feed on LINE. The air button on the sink deck works the disposal.','Del Subtablero del comedor sube a la caja sur de la cocina en el ático y baja al contacto GFCI del triturador en el gabinete del fregadero, alimentación en LINE. El botón de aire en la cubierta acciona el triturador.']},
    7:{wall:'west',name:['Range ignition','Encendido de estufa','Розжиг плиты'],stops:['JB-KIT-WEST','RG'],
       path:['From the Dining Subpanel up to the kitchen west attic box, then down to the range outlet behind the range.','Del Subtablero del comedor sube a la caja oeste de la cocina en el ático y baja al contacto detrás de la estufa.']},
    8:{wall:'west',name:['Hood','Campana','Вытяжка'],stops:['JB-KIT-WEST','HD'],
       path:['From the Dining Subpanel up to the kitchen west attic box, then down to the hood supply box inside the chimney cover.','Del Subtablero del comedor sube a la caja oeste de la cocina en el ático y baja a la caja de alimentación de la campana dentro de la chimenea.']},
    9:{wall:'north',name:['Kitchen lights','Luces de cocina','Освещение кухни'],stops:['JB-KIT-LIGHT','SW-ENTRY'],upstream:true,
       path:['The lighting circuit arrives in the attic at the kitchen lighting box. One cable drops from that box to the entry dimmer box. Two switched cables go back up to the lighting box: one to the main ceiling light, one to the pendant over the sink. The run from the same box on to the other rooms is Stage 2: leave it capped in the box and connect it later.',
             'El circuito de alumbrado llega por el ático a la caja de alumbrado de la cocina. Un cable baja de esa caja a la caja de atenuadores de la entrada. Dos cables conmutados regresan a la caja de alumbrado: uno a la luz principal del plafón y otro al colgante sobre el fregadero. El tramo de esa caja a los demás cuartos es de la etapa 2: déjalo tapado en la caja y conéctalo después.']}
  };
  const wallNotes={
    east:[
      ['Stand facing east. Start at the inside southeast corner on your right and measure north. The hall opening is on your left.','De frente al este, empieza en la esquina interior sureste, a tu derecha. Mide hacia el norte. El vano del pasillo queda a tu izquierda.'],
      ['The shaded vertical strip is the back of the Dining Subpanel and its cables. Keep boxes, screws and nails out of this strip.','La franja vertical sombreada es el respaldo del Subtablero del comedor y sus cables. No pongas cajas, tornillos ni clavos en esta franja.']],
    south:[
      ['Face south. The inside southeast corner is on your left. Measure west from that corner to each device and to both edges of the window casing.','Mira al sur. La esquina interior sureste está a tu izquierda. Mide hacia el oeste desde esa esquina a cada dispositivo y a ambos lados de la moldura de la ventana.'],
      ['From the corner: 36″ corner base, 12″ pullout, 24″ dishwasher and 30″ sink cabinet. The sink cabinet is centered 87″ from the corner. Tape the window, drain and passage from the same corner before marking. Both outlets go inside the sink cabinet, clear of the dishwasher.','Desde la esquina: base esquinera de 36″, extraíble de 12″, lavavajillas de 24″ y gabinete del fregadero de 30″. El gabinete del fregadero queda centrado a 87″ de la esquina. Mide ventana, desagüe y paso desde la misma esquina antes de trazar. Los dos contactos van dentro del gabinete del fregadero, lejos del lavavajillas.']],
    west:[
      ['Face west. Start at the south end of the short range wall, at the inside step on your left. Measure north.','Mira al oeste. Empieza en el entrante del extremo sur del muro de la estufa, a tu izquierda. Mide hacia el norte.'],
      ['Check that the range plug and the gas shutoff both fit in the pocket behind the range.','Verifica que la clavija de la estufa y la llave de gas quepan juntas en el hueco detrás de la estufa.']],
    north:[
      ['Face north. Start at the northeast corner on your right. The hallway doorway is around the corner on the east wall.','Mira al norte. Empieza en la esquina noreste, a tu derecha. La entrada al pasillo está al dar la vuelta, en el muro este.'],
      ['Check the actual dimmers and their side clearance in the box before fixing the box.','Revisa los atenuadores reales y su espacio lateral en la caja antes de fijarla.']]
  };
  function access(l,wall) {
    const paths={
      east:['Open stud bays: run the cable straight through the studs. Where lath and plaster stays, mark the outlet from the real trim, check the bay first, then cut only the outlet opening.',
            'Huecos abiertos: pasa el cable directo por los montantes. Donde queda listón y yeso, marca el contacto desde la moldura real, revisa el hueco primero y corta solo la abertura del contacto.'],
      south:['These cables drop from the south attic box. Match each outlet to its stud bay from above before drilling the top plate. Where lath and plaster stays, cut only the outlet opening.',
             'Estos cables bajan de la caja sur del ático. Ubica el hueco de cada contacto desde arriba antes de perforar la solera. Donde queda listón y yeso, corta solo la abertura del contacto.'],
      west:['These cables drop from the west attic box. Keep each drop clear of the hood duct and the wood backing. On lath and plaster walls, open only the outlet hole.',
            'Estos cables bajan de la caja oeste del ático. Mantén cada bajada lejos del ducto de la campana y de los refuerzos. En muros de listón y yeso, abre solo el hueco del contacto.'],
      north:['Mark the dimmer box from the hallway casing. Check the stud bay and the top plate above before cutting, and size the opening for a deep 2-gang box.',
             'Marca la caja de atenuadores desde la moldura del pasillo. Revisa el hueco y la solera antes de cortar, y deja la abertura para una caja doble profunda.']
    };
    return tx(l,...paths[wall]);
  }
  function lengths(d,n){const r=d.planned_wire_routes.find(r=>r.sp===n);return {main:r.cut_length_ft,alt:r.alternate_in_wall_length_ft};}
  function upstreamHold(l) {
    const a=tx.bind(null,l);
    return '<div class="hold"><strong>'+a('Lighting feed to the kitchen','Alimentación del alumbrado a la cocina')+'</strong><p>'+a('The lighting circuit serves every light in the unit except the bathroom and the laundry-closet light. Its attic run to the kitchen lighting box is on the attic view. Measure that run before cutting cable.','El circuito de alumbrado da servicio a todas las luces de la unidad salvo el baño y la luz del clóset de lavado. Su tramo por el ático hasta la caja de alumbrado de la cocina está en la vista del ático. Mide ese tramo antes de cortar cable.')+'</p></div>';
  }
  function jacket(r,l) {
    const yellow=r.jacket_color?/yellow/i.test(r.jacket_color):/^12/.test(String(r.wire_gauge_awg));
    return {key:yellow?'yellow':'white',word:yellow?tx(l,'Yellow','Amarillo','Жёлтый'):tx(l,'White','Blanco','Белый')};
  }
  function wirePill(d,n,l) {
    const r=d.planned_wire_routes.find(r=>r.sp===n),j=jacket(r,l);
    return '<span class="u4-wire-pill wire-'+j.key+'" data-circuit="'+n+'" data-jacket="'+j.key+'">'+j.word+' '+esc(r.wire_gauge_awg)+' Cu NM-B</span>';
  }
  function wireKey(d,l,only) {
    const a=tx.bind(null,l),rows=d.planned_wire_routes.filter(r=>circuits[r.sp]&&(!only||only.includes(r.sp)));
    const group=key=>rows.filter(r=>jacket(r,l).key===key).map(r=>cn(r.sp)).sort((x,y)=>x-y).map(n=>'#'+n).join(', ');
    const part=(key,word,size,amps)=>group(key)?'<span class="u4-wire-pill wire-'+key+'" data-jacket="'+key+'">'+word+' '+size+' Cu NM-B</span> '+amps+' A: '+a('circuits','circuitos')+' '+group(key):'';
    return '<div class="legend wirekey"><strong>'+a('Cable','Cable','Кабели')+' · Romex</strong>'+[part('yellow',a('Yellow','Amarillo','Жёлтый'),'12/2',20),part('white',a('White','Blanco','Белый'),'14/2',15)].filter(Boolean).map(v=>'<div class="wirerow">'+v+'</div>').join('')+'</div>';
  }
  function routeHead(d,n,l) {
    const r=d.planned_wire_routes.find(r=>r.sp===n),rr=circuits[n],a=tx.bind(null,l),len=lengths(d,n);
    const length=rr.upstream?a('measure the attic run','mide el tramo del ático'):a('about','aprox.')+' '+num(len.main)+' ft';
    return '<div class="route"><strong>#'+cn(n)+' · '+tx(l,...rr.name)+'</strong> · '+wirePill(d,n,l)+' · '+r.breaker_amps+' A <small> · '+length+'</small></div>';
  }
  const westBranch=['Circuit 3, west branch: from the kitchen west attic box down to West 1 (GFCI, feed on LINE), then from its LOAD side to West 2. The full route is on the south wall sheet.','Circuito 3, ramal oeste: de la caja oeste del ático baja a Oeste 1 (GFCI, alimentación en LINE) y desde su lado LOAD a Oeste 2. La ruta completa está en la hoja del muro sur.'];
  function route(d,n,l,wall) {
    const r=d.planned_wire_routes.find(r=>r.sp===n),rr=circuits[n],a=tx.bind(null,l),len=lengths(d,n);
    const length=rr.upstream?a('measure the attic run','mide el tramo del ático'):a('about','aprox.')+' '+num(len.main)+' ft';
    const path=(n===2&&wall==='west')?tx(l,...westBranch):tx(l,...rr.path);
    return '<div class="route"><strong>#'+cn(n)+' · '+tx(l,...rr.name)+'</strong> · '+wirePill(d,n,l)+' · '+r.breaker_amps+' A <small> · '+length+'</small><p>'+path+'</p>'+(rr.upstream?upstreamHold(l):'')+'</div>';
  }
  /* Open items: each prints once, on the Decisions page. A wall sheet carries only a one-line flag. */
  const openItems={
    range:{title:['Range outlet protection','Protección del contacto de la estufa'],line:['a dual-function breaker at the Dining Subpanel and a plain tamper-resistant outlet behind the range','un interruptor de doble función en el Subtablero del comedor y un contacto TR sencillo detrás de la estufa'],drawn:['Drawn: the plain outlet behind the range.','Dibujado: el contacto sencillo detrás de la estufa.'],rec:[
      ['At start-up, light each burner and the oven several times. If the breaker trips on ignition while the range, its cord and the outlet are fine, change to an arc-fault breaker and add a GFCI outlet in the wall behind the next base cabinet, feeding the range outlet from its LOAD side.'],
      ['En el arranque, enciende varias veces cada quemador y el horno. Si el interruptor se dispara al encender y la estufa, su cable y el contacto están bien, cambia a un interruptor de falla de arco y agrega un contacto GFCI en el muro detrás del gabinete base contiguo, que alimente el contacto de la estufa desde su lado LOAD.']]},
    twoplace:{title:['How the second switch spot is wired','Cómo se cablea el segundo lugar de encendido'],line:['three-way: for each light group, a 3-way dimmer at the entry, a 3-way switch in a second 2-gang box beside the rear door, and one 14/3 cable between the two boxes','tres vías: para cada grupo de luces, un atenuador de 3 vías en la entrada, un apagador de 3 vías en una segunda caja doble junto a la puerta trasera y un cable 14/3 entre las dos cajas'],drawn:['Not drawn. The wall sheets show the entry box only.','Sin dibujar. Las hojas de muro muestran solo la caja de la entrada.'],rec:[
      ['Box sizes for the three-way: the entry box holds three 14/2 and two 14/3 cables and two dimmers, so use a deep 2-gang box of at least 36 cubic inches. The second box holds two 14/3 cables and two switches: at least 24 cubic inches.','The other option is a wireless remote at the second spot, with no extra cable. The second spot is set on site.'],
      ['Tamaño de cajas para tres vías: la caja de la entrada lleva tres cables 14/2, dos 14/3 y dos atenuadores, así que usa una caja doble profunda de al menos 36 pulgadas cúbicas. La segunda caja lleva dos cables 14/3 y dos apagadores: al menos 24 pulgadas cúbicas.','La otra opción es un control inalámbrico en el segundo lugar, sin cable adicional. El segundo lugar se define en obra.']]},
    southroute:{title:['South wall cable route','Ruta de cables del muro sur'],line:['run circuits 3, 4 and 5 overhead through the kitchen south attic box','llevar los circuitos 3, 4 y 5 por arriba, por la caja sur de la cocina en el ático'],drawn:['Drawn as recommended.','Dibujado como se recomienda.'],rec:[
      ['Each cable drops into its own checked stud bay, clear of the corner, the window framing and the plumbing.'],
      ['Cada cable baja por su propio hueco revisado, lejos de la esquina, del marco de la ventana y de la plomería.']]},
    northoutlets:{title:['Outlets on the north wall and the step wall','Contactos en el muro norte y en el muro del entrante'],line:['add one outlet midway along the north wall and one near the step corner on the west side, on circuit 1 or 3, unless fixed cabinets will cover those walls','agregar un contacto a la mitad del muro norte y otro cerca de la esquina del entrante al oeste, en el circuito 1 o 3, salvo que gabinetes fijos cubran esos muros'],drawn:['Not drawn. The owner and the electrician settle the spacing rule for these walls.','Sin dibujar. La propietaria y el electricista definen la regla de separación para estos muros.'],rec:[[],[]]}
  };
  /* Decided items: one plain sentence each, printed once on the Decisions page. */
  const acceptedItems={
    stages:{title:['Two stages','Dos etapas'],text:[
      ['Stage 1: kitchen circuits 1 to 7 and the kitchen lights on circuit 8, wired and connected. Stage 2: every other circuit, run now where the sheets say so and connected later.'],
      ['Etapa 1: circuitos de cocina del 1 al 7 y las luces de la cocina en el circuito 8, cableados y conectados. Etapa 2: todos los demás circuitos, tendidos ahora donde las hojas lo indican y conectados después.']]},
    entrycontrols:{title:['Entry light controls','Controles de luz en la entrada'],text:[
      ['Two LED dimmers at the entry: one for the main ceiling light, one for the pendant. Both light groups also switch from a second spot; how that is wired is open item 2.'],
      ['Dos atenuadores LED en la entrada: uno para la luz principal y otro para el colgante. Los dos grupos también se encienden desde un segundo lugar; cómo se cablea es el punto abierto 2.']]},
    pendants:{title:['Pendant','Colgante'],text:[
      ['One pendant, centered on the sink, on circuit 8 and the pendant dimmer. If the sink moves, the pendant moves with the sink center.'],
      ['Un colgante, centrado en el fregadero, en el circuito 8 y el atenuador del colgante. Si el fregadero se mueve, el colgante se mueve con el eje del fregadero.']]},
    hoodbox:{title:['Hood supply box','Caja de la campana'],text:[
      ['Already installed. Check its position against the duct on site (west wall sheet).'],
      ['Ya instalada. Revisa su posición contra el ducto en obra (hoja del muro oeste).']]},
    futurerange:{title:['Future 240 V range','Futura estufa 240 V'],text:[
      ['A 6/3 Romex from the Dining Subpanel straight up to its own attic junction box, capped and not connected to any breaker. One empty 1″ EMT with a pull string down the range wall to a covered box low behind the range.'],
      ['Un Romex 6/3 del Subtablero del comedor directo a su propia caja de paso en el ático, tapado y sin conectar a ningún interruptor. Un tubo EMT de 1″ vacío con guía, bajando por el muro de la estufa a una caja con tapa abajo detrás de la estufa.']]},
    romex:{title:['Cable','Cable'],text:[
      ['Romex throughout: yellow 12/2 on the 20 A circuits, white 14/2 on the 15 A circuits.'],
      ['Romex en todo: amarillo 12/2 en los circuitos de 20 A, blanco 14/2 en los de 15 A.']]},
    twocounters:{title:['Countertop circuits','Circuitos de cubierta'],text:[
      ['Two 20 A countertop circuits. As drawn, circuit 1 serves the east counter and circuit 3 serves the south and west counters.'],
      ['Dos circuitos de cubierta de 20 A. En el dibujo, el circuito 1 sirve la cubierta este y el circuito 3 las cubiertas sur y oeste.']]},
    lighting:{title:['Lighting box','Caja de alumbrado'],text:[
      ['A kitchen lighting box goes in the attic; the lights and dimmers connect through it.'],
      ['Una caja de alumbrado de la cocina va en el ático; las luces y los atenuadores se conectan a través de ella.']]}
  };
  const acceptedLabel=l=>tx(l,'Decided','Decidido');
  const openOrder=Object.keys(openItems);
  function acceptedItem(l,key) {
    const item=acceptedItems[key],i=l==='es'?1:0;if(!item)return '';
    return '<div class="note accepted" data-accepted-item="'+key+'"><strong>'+tx(l,...item.title)+'</strong>'+item.text[i].map(p=>'<p>'+p+'</p>').join('')+'</div>';
  }
  const openLabel=(l,line)=>tx(l,'OPEN. Recommended: ','ABIERTO. Se recomienda: ')+line+'.';
  function openItem(l,key) {
    const item=openItems[key],i=l==='es'?1:0,no=openOrder.indexOf(key)+1;if(!item)return '';
    return '<div class="note openitem" data-open-item="'+key+'"><strong>'+no+'. '+tx(l,...item.title)+'</strong><p class="openline">'+openLabel(l,tx(l,...item.line))+'</p>'+item.rec[i].map(p=>'<p>'+p+'</p>').join('')+'<p class="legend">'+tx(l,...item.drawn)+'</p></div>';
  }
  function openFlag(l,key){
    const item=openItems[key],no=openOrder.indexOf(key)+1;if(!item)return '';
    return '<p class="legend openflag" data-open-flag="'+key+'"><strong>'+tx(l,'Open item ','Punto abierto ')+no+'</strong> · '+tx(l,...item.title)+tx(l,'. See the Decisions page.','. Ver la página de decisiones.')+'</p>';
  }
  const drawnToRec=()=>'';
  const rangeAnswer=l=>openFlag(l,'range');
  function guarded(d,l) {
    return tx(l,'Keep the Dining Subpanel side entry, final box positions and wall closing on hold. Marking and measuring can go ahead.',
    'Siguen pendientes la entrada lateral al Subtablero del comedor, la posición final de las cajas y el cierre de muros. Se puede trazar y medir.',
    'Боковой ввод щита столовой, окончательные точки коробок и зашивка стен на удержании. Разметку и замеры можно делать.');
  }
  const wallSource=()=>'';
  const sourceLine=()=>'';
  const planSource=()=>'';
  const tapeLine=l=>tx(l,'Positions are planned centers. Confirm each one by tape before marking.','Las posiciones son ejes de proyecto. Confirma cada una con cinta antes de trazar.');
  const elevationKey=l=>tx(l,'Seen from inside the kitchen, in inches, at equal horizontal and vertical scale (see the scale bar). Filled square: device center, with its circuit number. Tinted strip: keep boxes and fasteners out. Blue outline: existing opening or duct space. Shaded: planned cabinet or appliance.','Vista desde dentro de la cocina, en pulgadas, a la misma escala horizontal y vertical (ver la barra de escala). Cuadro lleno: eje del dispositivo con su número de circuito. Franja sombreada: sin cajas ni fijaciones. Contorno azul: vano existente o espacio del ducto. Sombreado: gabinete o aparato de proyecto.');
  const planCenters=l=>tx(l,'Heights are above the finished floor. From the bare subfloor, add the thickness of the finished floor.','Las alturas son sobre el piso terminado. Desde el subpiso, suma el espesor del piso terminado.');
  let sheetNo=0;
  const resetSheets=()=>{sheetNo=0;};
  function layout(d,l,id,heading,lead,body,teaching=false) {
    const a=tx.bind(null,l);sheetNo+=1;
    return '<section class="sheet" id="'+id+'"><div class="kicker"><span>'+a('1231 11th Avenue · Unit 4','1231 11th Avenue · Unidad 4','1231 11th Avenue · кв. 4')+'</span><span>'+a('Staged for review · 8 Dec 2026','Para revisión · 8 dic 2026','На проверку · 08.12.2026')+'</span></div><h1>'+heading+'</h1><p class="intro">'+lead+'</p>'+body+'<footer><span>'+a('Kitchen electrical','Instalación eléctrica de cocina','Электрика кухни')+' · '+(teaching?a('Guided Plan','Plan guiado','Пошаговый план'):a('Builder Plan','Plan de obra','Рабочий план'))+'</span><span>Rev '+REV+' · '+a('Sheet','Hoja','Лист')+' '+sheetNo+'</span></footer></section>';
  }
  const fig=(s,cap,cl='')=>'<figure'+(cl?' class="'+cl+'"':'')+'>'+s+(cap?'<figcaption>'+cap+'</figcaption>':'')+'</figure>';
  function wallSheet(d,w,l) {
    const a=tx.bind(null,l),ids=Object.keys(circuits).map(Number).filter(n=>circuits[n].wall===w||(circuits[n].alsoWalls||[]).includes(w)).sort(byNo);
    const wall=d.room_geometry_in.walls[w];let details=wallNotes[w];
    let info='<h2>'+(w==='north'?a('Lighting feed','Alimentación del alumbrado','Ввод освещения'):a('From the Dining Subpanel','Desde el Subtablero del comedor','От щита столовой'))+'</h2>'+ids.map(n=>route(d,n,l,w)).join('');
    if(w==='east'){const z=wall.exclusion_zones[0];details=[details[0],[a('The shaded strip,','La franja sombreada,')+' '+num(z.s_from_se_start_in)+'″ '+a('to','a')+' '+num(z.s_from_se_end_in)+'″ '+a('north of the corner and from','al norte de la esquina y de')+' '+num(z.aff_bottom_in)+'″ '+a('up to the ceiling, is the back of the Dining Subpanel and its cables. Keep boxes, screws and nails out of it.','hasta el plafón, es el respaldo del Subtablero del comedor y sus cables. No pongas cajas, tornillos ni clavos en ella.'),'']];}
    if(w==='south')info+=openFlag(l,'southroute');
    if(w==='west'){const hc=wall.hood_and_chase,cl=hc.center_from_south_step_in,hb=d.kitchen_devices.find(v=>v.id==='HD-1'),top=Math.round(hc.hood_canopy_top_at_67_5_aff_in),fx=D.EXTRAS.west[0];
      info+='<div class="note"><strong>'+a('Check the hood supply box on site','Revisa en obra la caja de la campana')+'</strong><p>'+a('The box is already in, scheduled at','La caja ya está puesta, programada a')+' '+num(hb.station_in)+'″ '+a('from the south step and','del entrante sur y a')+' '+num(hb.aff_in)+'″ '+a('above the finished floor. Check the installed box before the tile goes on.','sobre el piso terminado. Revisa la caja instalada antes de poner el azulejo.')+'</p><ul><li>'+a('Height: the hood bottom is planned at','Altura: la parte baja de la campana está prevista a')+' '+num(hc.hood_bottom_target_aff_in[0])+'″ '+a('to','a')+' '+num(hc.hood_bottom_target_aff_in[1])+'″, '+a('so its top is at about','así que su parte alta queda a unas')+' '+num(top)+'″. '+a('The box sits above that, inside the chimney cover, 83″ to 86″ up.','La caja va arriba de eso, dentro de la chimenea, de 83″ a 86″ de altura.')+'</li><li>'+a('Duct strip: the 6″ duct runs up the hood centerline,','Franja del ducto: el ducto de 6″ sube por el eje de la campana,')+' '+num(cl-3)+'″ '+a('to','a')+' '+num(cl+3)+'″ '+a('from the south step. Both side edges of the box must be outside it; the scheduled center is inside it. If the box is in the strip, the electrician moves it beside the duct, still inside the chimney cover. Read the knockout side on the delivered hood.','del entrante sur. Los dos bordes laterales de la caja deben quedar fuera; el eje programado cae dentro. Si la caja queda en la franja, el electricista la mueve al lado del ducto, aún dentro de la chimenea. Lee el lado de la entrada en la campana entregada.')+'</li></ul></div>';
      info+='<div class="note"><strong>'+a('Future 240 V range','Futura estufa 240 V')+'</strong><p>'+a('One empty 1″ EMT runs down the range wall from the attic to a covered 4″ square metal box, centered','Un tubo EMT de 1″ vacío baja por el muro de la estufa desde el ático a una caja metálica cuadrada de 4″ con tapa, con eje a')+' '+num(fx.station_in)+'″ '+a('from the south step and','del entrante sur y a')+' '+num(fx.aff_in)+'″ '+a('up. That is inside the range maker’s low outlet zone (range manual page 13), clear of the range outlet on circuit 6.','de altura. Así queda dentro de la zona baja de conexión del fabricante (manual de la estufa, página 13), lejos del contacto de la estufa del circuito 6.')+' '+a('If the gas outlet lands at this end, use the north end of the zone, 42″ from the south step. Keep the conduit out of the duct strip, bore the hood backing at its middle, leave a pull string, and label both ends "future 240 V range".','Si la salida de gas queda en este extremo, usa el extremo norte de la zona, a 42″ del entrante sur. Mantén el tubo fuera de la franja del ducto, perfora el refuerzo de la campana a la mitad, deja una guía y rotula ambas puntas "futura estufa 240 V".')+'</p></div>'+openFlag(l,'range')+openFlag(l,'northoutlets');}
    if(w==='north'){const lm=d.kitchen_devices.find(v=>v.id==='L1-MAIN'),pd=d.kitchen_devices.find(v=>v.id==='T1-T2-T3');info+='<div class="note"><strong>'+a('Ceiling lights','Luces de plafón','Потолочный свет')+'</strong><p>'+a('Main ceiling light:','Luz principal:')+' '+num(lm.east_west_x_in)+'″ '+a('west and','al oeste y')+' '+num(lm.south_north_y_in)+'″ '+a('north of the southeast corner. Measure out from the south wall before cutting the ceiling hole.','al norte de la esquina sureste. Mide desde el muro sur antes de cortar el hueco del plafón.')+'</p><p>'+a('Pendant:','Colgante:')+' '+num(pd.stations_from_se_in[0])+'″ '+a('west of the southeast corner, on the sink center, and','al oeste de la esquina sureste, en el eje del fregadero, y a')+' '+num(pd.offset_from_south_wall_in)+'″ '+a('out from the finished south wall. The bottom of the shade hangs','del muro sur terminado. La parte baja de la pantalla queda a')+' '+num(pd.shade_bottom_aff_in)+'″ '+a('above the finished floor,','sobre el piso terminado,')+' '+num(pd.shade_bottom_aff_in-d.room_geometry_in.counter_height_aff)+'″ '+a('above the counter. If the sink moves, move the pendant box with the sink center.','sobre la cubierta. Si el fregadero se mueve, mueve la caja del colgante con el eje del fregadero.')+'</p></div><div class="note"><strong>'+a('Entry dimmers','Atenuadores de la entrada')+'</strong><p>'+a('Two LED dimmers in one deep 2-gang box: the left one for the main ceiling light, the right one for the pendant. Keep a neutral in the box. Size the box for the three-way wiring: at least 36 cubic inches (open item 2).','Dos atenuadores LED en una caja doble profunda: el izquierdo para la luz principal y el derecho para el colgante. Deja un neutro en la caja. Dimensiona la caja para el cableado de tres vías: al menos 36 pulgadas cúbicas (punto abierto 2).')+'</p></div>'+openFlag(l,'twoplace')+openFlag(l,'northoutlets');}
    return layout(d,l,'wall-'+w,title(l,w),tx(l,...details[0]),fig(elevationSheet(d,w,l),'','fig-full')+'<h2>'+a('Marking schedule','Tabla de trazos','Таблица разметки')+'</h2>'+schedule(d,l,w)+info+'<div class="note">'+(Array.isArray(details[1])&&details[1].length===3&&details[1][2]===''?details[1][0]:tx(l,...details[1]))+'</div><p class="legend"><strong>'+a('Getting the cable in','Cómo pasar el cable','Ввод кабеля')+'</strong> · '+access(l,w)+'</p>');
  }
  function front(d,l){
    const a=tx.bind(null,l);
    return layout(d,l,'orientation',a('Kitchen electrical','Instalación eléctrica de cocina','Электрика кухни'),a('Builder Plan for the eight kitchen circuits, 1 to 8. Find your wall on the floor plan, then use that wall\u2019s sheet.','Plan de obra de los ocho circuitos de la cocina, del 1 al 8. Ubica tu muro en la planta y usa la hoja de ese muro.','Рабочий план восьми цепей кухни.'),'<div class="two wide-fig">'+fig(keyplan(d,l),a('Floor plan, north up. The southeast corner is the starting point for the east and south walls.','Planta, norte arriba. La esquina sureste es el punto de inicio de los muros este y sur.','План, север вверху.'))+'<div><h2>'+a('Find your wall','Ubica tu muro','Найдите стену')+'</h2><ul class="route-list">'+Object.keys(wallNames()).map(w=>'<li><a href="#wall-'+w+'">'+title(l,w)+'</a> · '+a('circuits','circuitos')+' '+Object.entries(circuits).filter(([,r])=>r.wall===w||(r.alsoWalls||[]).includes(w)).map(([n])=>cn(+n)).sort((x,y)=>x-y).join(', ')+'</li>').join('')+'</ul><p class="legend">'+tapeLine(l)+'</p>'+wireKey(d,l)+'</div></div><h2>'+a('How to read the wall sheets','Cómo leer las hojas de muro')+'</h2><p class="legend">'+elevationKey(l)+'</p><h2>'+a('Set the two starting points','Define los dos puntos de inicio','Два начала отсчёта')+'</h2><p>'+a('Across the wall: start from the inside corner named on each wall sheet. Up the wall: heights are above the finished floor. On the bare subfloor, add the thickness of the finished floor; it is about ¾″, so measure the real floor layers first.','A lo largo del muro: empieza desde la esquina interior que indica cada hoja. Hacia arriba: las alturas son sobre el piso terminado. Sobre el subpiso, suma el espesor del piso terminado; es de aproximadamente ¾″, así que mide primero las capas reales del piso.')+'</p><p>'+a('Counter outlets: center 44″ above the finished floor, which is 8″ above a 36″ counter. If the installed counter is not 36″ high, set the center 8″ above the actual counter.','Contactos de cubierta: eje a 44″ sobre el piso terminado, que son 8″ sobre una cubierta de 36″. Si la cubierta instalada no mide 36″ de alto, coloca el eje 8″ sobre la cubierta real.')+'</p><h2>'+a('Two stages','Dos etapas')+'</h2><p>'+a('Stage 1, wire and connect now: kitchen circuits 1 to 7 and the kitchen lights on circuit 8.','Etapa 1, cablear y conectar ahora: circuitos de cocina del 1 al 7 y las luces de la cocina en el circuito 8.')+'</p><p>'+a('Stage 2, connect later: every other circuit in the panel. Where a sheet says to run a Stage 2 cable now, leave its ends capped and labeled.','Etapa 2, conectar después: todos los demás circuitos del tablero. Donde una hoja pide tender ahora un cable de la etapa 2, deja sus puntas tapadas y rotuladas.')+'</p><div class="hold">'+guarded(d,l)+'</div>');
  }
  function wallNames(){return D.wallNames;}
  const API={REV,circuits,wallNotes,access,lengths,route,routeHead,jacket,wirePill,wireKey,upstreamHold,openItems,openItem,openFlag,openLabel,acceptedItems,acceptedItem,acceptedLabel,drawnToRec,rangeAnswer,guarded,layout,resetSheets,fig,front,wallSheet,wallSource,sourceLine,planSource,tapeLine,elevationKey,planCenters};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenBuilder=API;
})(typeof window==='undefined'?globalThis:window);
