(function(root){
  'use strict';
  const D=typeof module!=='undefined'&&module.exports?require('./artwork.js'):root.KitchenDraw;
  const {tx,esc,num,title,schedule,elevation,elevationSheet,keyplan}=D;
  const circuits={
    1:{wall:'east',name:['East counter','Cubierta este','Восточная столешница'],stops:['E1','E2']},
    2:{wall:'south',alsoWalls:['west'],name:['South & west counters','Cubiertas sur y oeste','Южная и западная столешницы'],stops:['JB-KIT-SOUTH','S1','S2','JB-KIT-WEST','W1','W2']},
    4:{wall:'east',name:['Refrigerator','Refrigerador','Холодильник'],stops:['REF']},
    5:{wall:'south',name:['Dishwasher','Lavavajillas','Посудомоечная машина'],stops:['JB-KIT-SOUTH','DW · LINE']},
    6:{wall:'south',name:['Disposal','Triturador','Измельчитель'],stops:['JB-KIT-SOUTH','GD · LINE']},
    7:{wall:'west',name:['Range ignition','Encendido de estufa','Розжиг плиты'],stops:['JB-KIT-WEST','RG']},
    8:{wall:'west',name:['Hood','Campana','Вытяжка'],stops:['JB-KIT-WEST','HD']},
    9:{wall:'north',name:['Kitchen lights','Luces de cocina','Освещение кухни'],stops:['SW-ENTRY','JB-KIT-LIGHT','MAIN / PEND'],upstream:true}
  };
  const wallNotes={
    east:[
      ['Stand facing east. Start at the inside southeast corner on your right and measure north. The hall opening is on your left.','De frente al este, empieza en la esquina interior sureste, a tu derecha. Mide hacia el norte. El vano del pasillo queda a tu izquierda.','Лицом на восток: отсчёт от правого юго-восточного угла к северу. Проём в коридор слева.'],
      ['The shaded vertical strip is the back of the dining Subpanel and its riser. Keep boxes, fasteners and rear entry out of this strip. Coordinate entry from the dining side.','La franja vertical sombreada corresponde al respaldo y la subida del subtablero. Mantén fuera cajas y tornillos. Coordina la entrada por el costado desde el comedor.','Заштрихованная полоса — тыльная сторона щита и стояк. Здесь нельзя ставить коробки, сверлить, крепить или заводить кабель сзади.']],
    south:[
      ['Face south. The inside southeast corner is on your left. Measure west from that single zero to each device and both window casing edges.','Mira al sur. La esquina interior sureste está a tu izquierda. Desde ese mismo cero mide hacia el oeste a cada dispositivo y a ambos lados de la moldura.','Лицом на юг: юго-восточный угол слева. Измеряйте к западу от одного нуля до точек и обоих краёв наличника.'],
      ['Lay out the 36″ corner, 12″ pullout, 24″ dishwasher and 30″ sink cabinet. The 87″ cabinet center is a plan dimension. The window, drain and passage still need a common field measurement. Keep the two receptacles in the sink cabinet, clear of the dishwasher.','Traza el esquinero de 36″, el extraíble de 12″, el lavavajillas de 24″ y el gabinete del fregadero de 30″. El eje de 87″ es de plano. Verifica ventana, desagüe y paso desde el mismo cero. Los dos contactos van dentro del gabinete del fregadero.','От угла: 36″ угловой шкаф, 12″ выдвижной, 24″ посудомойка, 30″ тумба. 87″ — проектная ось. Снимите общим отсчётом окно, слив и проход. Обе розетки — в тумбе мойки.']],
    west:[
      ['Face west. Start at the south end of the short range wall, at the inside step on your left. Measure north toward the far end.','Mira al oeste. Empieza en el entrante del extremo sur del muro de la estufa, a tu izquierda. Mide hacia el norte.','Лицом на запад: начало у южного уступа слева. Измеряйте к северу.'],
      ['Keep the duct and backing clear. Align the hood supply with the actual knockout and finished tile face. The hood box is drawn at its model point for location only; set it by the hood supply box rule. Confirm the range plug and gas shutoff fit the Viking rear pocket together.','Deja libres el ducto y los refuerzos. Alinea la alimentación con la entrada real de la campana y el azulejo terminado. La caja se dibuja en su punto de modelo solo como ubicación; colócala con la regla de la caja de la campana. Verifica el espacio para clavija y llave de gas detrás de la estufa Viking.','Оставьте место под канал и закладные. Точка HD показана по модели только для ориентира; коробку ставят по правилу для коробки вытяжки. Сверьте ввод вытяжки, плоскость плитки, место для вилки и газового крана в нише Viking.']],
    north:[
      ['Face north. Start at the northeast corner on your right. The hallway doorway is around the corner on the east wall.','Mira al norte. Empieza en la esquina noreste, a tu derecha. La entrada al pasillo está al dar la vuelta, en el muro este.','Лицом на север: начало в северо-восточном углу справа. Проём коридора находится на смежной восточной стене.'],
      ['Trace two switched groups from the entry: the main light and the two sink pendants. Keep the sink remote wireless. Verify the actual devices, dimmer clearances, box marking and fill before fixing the box.','Traza dos grupos desde la entrada: la luz principal y los dos colgantes. El control del fregadero es inalámbrico. Comprueba dispositivos, espacio de atenuadores, volumen marcado y ocupación antes de fijar la caja.','Две группы: основной свет и два подвеса. Пульт у мойки беспроводной. Проверьте выбранные устройства, маркировку объёма и расчёт заполнения коробки.']]
  };
  function access(l,wall) {
    const paths={
      east:['East counter and fridge feeds follow the in-wall design. At retained lath and plaster, locate the faceplate from real trim and mark the local access and protected panel strip. Confirm the cable path in the bay before opening the finish.',
            'Los contactos del este y el refrigerador siguen la ruta por muro. En listón y yeso conservados localiza la placa desde la moldura y marca el acceso local y la franja protegida. Confirma la ruta antes de abrir.',
            'Восточная столешница и холодильник питаются внутри стены. На сохранившейся штукатурке по дранке отметьте локальные вырезы и защищённую полосу щита. Перед вскрытием проверьте путь внутри стены.'],
      south:['South feeds descend from the accessible attic box. Locate each faceplate from the common room datum, then match its bay above. Use local access where the bay is uncertain. Where the lath-and-plaster finish remains, mark the device opening separately. Any extra access opening depends on the traced bay.',
             'Las alimentaciones del sur bajan de la caja accesible del ático. Localiza cada placa desde la referencia común del cuarto y confirma su hueco arriba. Prevé acceso local si sigue incierto. Marca por separado la abertura del dispositivo en listón y yeso. Toda abertura adicional depende del recorrido real.',
             'Южные линии спускаются от доступной чердачной коробки. Отметьте возможный ввод сверху для нужной ячейки. Локальный вырез под устройство в штукатурке по дранке отметьте отдельно. Дополнительный доступ зависит от фактической трассы.'],
      west:['Trace each planned attic drop against the actual range-wall backing and hood duct. Locate the faceplate from the actual range-wall return. Mark a top entry only after matching its bay; local access is available. Where lath and plaster remains, select further access only after tracing the bay.',
            'Traza cada bajada desde el ático con el refuerzo y el ducto reales. Ubica la placa desde el entrante del muro. Marca la entrada superior solo al confirmar el hueco; el acceso local también es válido. En listón y yeso conservados, define cualquier acceso adicional tras rastrear el hueco.',
            'Сверьте чердачные опуски с закладными и вытяжным каналом. Раздельно отметьте ввод сверху и вырез под устройство. В сохранившейся штукатурке по дранке дополнительный доступ выбирают после трассировки.'],
      north:['Locate the switch opening from the retained hallway casing. Match its bay above, or select local access where it cannot be identified. Verify the top-plate path, framing and actual opening required for the larger switch box before cutting retained lath and plaster.',
             'Ubica los apagadores desde la moldura conservada del pasillo. Confirma el hueco arriba o elige acceso local. Confirma solera, montantes y la abertura real de la caja múltiple antes de cortar listón y yeso conservados.',
             'Отметьте вырез под выключатели и чердачную трассу к коробке освещения. До вскрытия штукатурки по дранке проверьте верхнюю обвязку, каркас и размер выреза для блока управления.']
    };
    return tx(l,...paths[wall]);
  }
  function lengths(d,n){const r=d.planned_wire_routes.find(r=>r.sp===n);return {main:r.cut_length_ft,alt:r.alternate_in_wall_length_ft};}
  /* #9 is the unit's one lighting circuit (bathroom and laundry-closet light excepted). Its run to SW-ENTRY belongs to the whole-unit electrical set and is not measured. */
  function upstreamHold(l) {
    const a=tx.bind(null,l);
    return '<div class="hold"><strong>'+a('Hold · #9 run to this entry box','Pendiente · tramo del #9 hasta esta caja','Удержание · участок #9 до этой коробки')+'</strong><p>'+a('#9 is the unit’s one lighting circuit: all lighting except the bathroom and the laundry-closet light (owner direction, 4 Dec 2026; design target, not installed). The run from the Dining Subpanel to this entry box is shown in the whole-unit electrical set, now being redrawn. Its length is not measured; measure before cutting.','El #9 es el único circuito de alumbrado de la unidad, salvo baño y luz del clóset de lavado (indicación del 4 dic 2026; meta de diseño, sin instalar). Su tramo del Subtablero del comedor a esta caja está en el juego eléctrico de toda la unidad, en redibujo. Sin medir: mide antes de cortar.','#9 — единая цепь освещения квартиры: весь свет, кроме ванной и света шкафа постирочной (указание владелицы, 04.12.2026; проектная цель, не смонтировано). Участок от щита столовой до этой входной коробки показан в общем комплекте электрики квартиры, который сейчас перерисовывается. Его длина не измерена; измерьте перед резкой.')+'</p></div>';
  }
  /* Cable jacket colour is printed with the size on every route strip (owner rule: wire size and colour inline on every step). */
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
    const group=key=>rows.filter(r=>jacket(r,l).key===key).map(r=>'#'+r.sp).join(' ');
    const part=(key,word,size,amps)=>group(key)?'<span class="u4-wire-pill wire-'+key+'" data-jacket="'+key+'">'+word+' '+size+' Cu NM-B</span> '+amps+' A · '+group(key):'';
    return '<div class="legend wirekey"><strong>'+a('Cable key','Clave de cables','Кабели')+' · Romex</strong>'+[part('yellow',a('Yellow','Amarillo','Жёлтый'),'12/2',20),part('white',a('White','Blanco','Белый'),'14/2',15)].filter(Boolean).map(v=>'<div class="wirerow">'+v+'</div>').join('')+'</div>';
  }
  function route(d,n,l) {
    const r=d.planned_wire_routes.find(r=>r.sp===n),rr=circuits[n],a=tx.bind(null,l),len=lengths(d,n);
    const origin=rr.upstream?a('#9 feed in · whole-unit electrical set','Llegada del #9 · juego eléctrico de toda la unidad','Ввод #9 · общий комплект электрики'):a('Dining Subpanel','Subtablero del comedor','Щит столовой');
    const length=rr.upstream?a('run length not measured','longitud sin medir','длина не измерена'):'≈ '+num(len.main)+' ft';
    const stops=[origin,...rr.stops.map((stop)=>{
      if(n>3||stop.startsWith('JB-'))return stop;
      if(stop.endsWith('1'))return stop+' · '+a('GFCI: feed to LINE; onward from LOAD','GFCI: alimentación a LINE; salida desde LOAD','GFCI: ввод LINE; выход LOAD');
      return stop+' · '+a('protected downstream outlet','contacto protegido aguas abajo','защищённая розетка далее');
    })];
    return '<div class="route"><strong>#'+n+' · '+tx(l,...rr.name)+'</strong> · '+wirePill(d,n,l)+' · '+r.breaker_amps+' A <small> · '+length+'</small><div class="strip">'+stops.map((v,i)=>(i?'<i aria-hidden="true">→</i>':'')+'<span>'+esc(v)+'</span>').join('')+'</div>'+(rr.upstream?upstreamHold(l):'')+'</div>';
  }
  /* Open items. Each prints one wording, labelled "recommended, not yet accepted", wherever it appears.
     Text source: DECISIONS-ELECTRICAL-RECOMMENDATIONS-R1 items 2-5 and DECISIONS-DESIGN-RECOMMENDATIONS-R1 items 4-5 (root, 6 Dec 2026). */
  const openItems={
    range:{title:['#7 range ignition outlet','#7 contacto de encendido de la estufa','#7 розетка розжига плиты'],line:['a dual-function breaker at the Dining Subpanel and a plain tamper-resistant outlet behind the range','interruptor de doble función en el Subtablero del comedor y contacto TR sencillo detrás de la estufa','автомат двойной функции в щите столовой и обычная розетка TR за плитой'],rec:[
      ['Dual-function breaker at the Dining Subpanel. Plain 15 A tamper-resistant outlet behind the range.','At start-up, light each burner and the oven several times.','If the breaker trips on ignition with nothing wrong at the range, its cord or the outlet: change to an arc-fault breaker plus a GFCI outlet in the wall behind the next base cabinet, feeding the range outlet from LOAD.','Nothing for that fallback is built now. The range manual (p. 4) prefers a GFCI outlet on a standard breaker; its wording is about warranty.'],
      ['Interruptor de doble función en el Subtablero del comedor. Contacto TR sencillo de 15 A detrás de la estufa.','En el arranque, enciende varias veces cada quemador y el horno.','Si el interruptor se dispara al encender sin falla en la estufa, su cable o el contacto: cambia a interruptor de falla de arco más un contacto GFCI en el muro tras el gabinete base contiguo, que alimente desde LOAD el contacto de la estufa.','Esa alternativa no se construye ahora. El manual de la estufa (p. 4) prefiere un contacto GFCI con interruptor estándar; su texto trata de la garantía.'],
      ['Автомат двойной функции в щите столовой. Обычная розетка TR 15 A за плитой.','При пуске несколько раз зажгите каждую конфорку и духовку.','Если автомат срабатывает при розжиге, а плита, шнур и розетка исправны: замените его на AFCI и поставьте розетку GFCI в стене за соседней тумбой, питая розетку плиты с LOAD.','Для этого запасного варианта сейчас ничего не строится. Инструкция плиты (с. 4) предпочитает розетку GFCI на обычном автомате; её формулировка касается гарантии.']]},
    outletheight:{title:['Counter outlet height','Altura de contactos de cubierta','Высота розеток столешницы'],line:['every counter outlet centre 44″ above the finished floor','el eje de cada contacto de cubierta a 44″ sobre el piso terminado','центр каждой розетки столешницы на 44″ от чистого пола'],rec:[
      ['Every counter outlet centre 44″ above the finished floor (44″ + t from bare subfloor). That is 8″ above a 36″ counter.','If the installed counter top is not at 36″, set the centre 8″ above the actual top.'],
      ['Eje de cada contacto de cubierta a 44″ sobre el piso terminado (44″ + t desde el subpiso). Son 8″ sobre una cubierta de 36″.','Si la cubierta instalada no queda a 36″, coloca el eje 8″ sobre la cubierta real.'],
      ['Центр каждой розетки столешницы — 44″ от чистого пола (44″ + t от чернового). Это 8″ над столешницей 36″.','Если установленная столешница не на 36″, центр — 8″ над фактическим верхом.']]},
    pendants:{title:['Sink pendant centres','Ejes de los colgantes del fregadero','Оси подвесов над мойкой'],line:['the two pendants centred on the sink, 12″ each side of its centre line','los dos colgantes centrados en el fregadero, a 12″ a cada lado de su eje','два подвеса по центру мойки, по 12″ от её оси'],rec:[
      ['Centre the two pendants on the sink, 12″ each side of the sink centre line: 75″ and 99″ W of SE for a sink centre at 87″.','If the tape moves the sink centre, the pendants move with it. Pendants follow the sink, never the window.'],
      ['Centra los dos colgantes en el fregadero, 12″ a cada lado de su eje: 75″ y 99″ al O de SE para un eje de fregadero en 87″.','Si la cinta mueve el eje del fregadero, los colgantes se mueven con él. Siguen al fregadero, nunca a la ventana.'],
      ['Два подвеса — по центру мойки, по 12″ в каждую сторону от её оси: 75″ и 99″ к западу от SE при оси мойки 87″.','Если замер сдвинет ось мойки, подвесы сдвигаются вместе с ней. Подвесы следуют за мойкой, не за окном.']]},
    hoodfeed:{title:['Hood supply box position','Posición de la caja de la campana','Положение коробки питания вытяжки'],line:['set the hood supply box by the tape rule below, with the hood hung','ubicar la caja de la campana con la regla de cinta de abajo, con la campana colgada','ставить коробку вытяжки по правилу ниже, при навешенной вытяжке'],rec:[
      ['Hang the hood at its final height first (bottom 66–72″ AFF). Tape from the finished floor to the top of the hood body at the wall: T = ______″.','Set the 2 × 3″ box with its bottom edge 1″ above T. Box centre = T + 2 ½″ = ______″.','Box centre 2 ¼″ north of the measured hood centreline = ______″, wholly inside the chimney cover and clear of the duct. If the duct comes within 1″ of the box edge, mirror it to 2 ¼″ south.','If T + 2 ½″ falls outside 83–86″, re-check the hood height first. Do not move the box to fit that window.'],
      ['Cuelga primero la campana a su altura final (base a 66–72″ AFF). Mide del piso terminado al borde superior del cuerpo de la campana en el muro: T = ______″.','Coloca la caja de 2 × 3″ con su borde inferior 1″ sobre T. Eje de la caja = T + 2 ½″ = ______″.','Eje de la caja 2 ¼″ al norte del eje medido de la campana = ______″, toda dentro de la chimenea y libre del ducto. Si el ducto queda a menos de 1″ del borde de la caja, pásala a 2 ¼″ al sur.','Si T + 2 ½″ cae fuera de 83–86″, revisa primero la altura de la campana. No muevas la caja para ajustarla a ese rango.'],
      ['Сначала повесьте вытяжку на окончательной высоте (низ 66–72″ AFF). Измерьте от чистого пола до верха корпуса у стены: T = ______″.','Коробка 2 × 3″: нижний край на 1″ выше T. Центр коробки = T + 2 ½″ = ______″.','Центр коробки на 2 ¼″ севернее измеренной оси вытяжки = ______″, целиком внутри кожуха и вне воздуховода. Если воздуховод ближе 1″ к краю коробки, перенесите её на 2 ¼″ южнее.','Если T + 2 ½″ выходит за 83–86″, сначала проверьте высоту вытяжки. Не подгоняйте коробку под этот диапазон.']]},
    hoodbox:{title:['Painted box above the hood','Cajillo pintado sobre la campana','Окрашенный короб над вытяжкой'],line:['a painted box above the hood in the ceiling colour, built after the tile','una caja pintada sobre la campana en el color del plafón, hecha después del azulejo','окрашенный короб над вытяжкой в цвет потолка, после плитки'],rec:[
      ['Same colour as the kitchen ceiling, in satin enamel.','Size it from the tape with the hood hung: G = top of chimney cover to ceiling ______″, W = cover width ______″, D = cover depth ______″.','Inside width = W + ½″. Inside depth = D + ½″. Height = G + 1″.','Build it after the range-wall tile, scribed tight to the tile. Fix one side or the front with screws so the duct can be reached.'],
      ['Mismo color que el plafón de la cocina, en esmalte satinado.','Dimensiónalo con cinta y la campana colgada: G = de la chimenea al plafón ______″, W = ancho de la chimenea ______″, D = fondo de la chimenea ______″.','Ancho interior = W + ½″. Fondo interior = D + ½″. Altura = G + 1″.','Constrúyelo después del azulejo del muro de la estufa, ajustado al azulejo. Fija un costado o el frente con tornillos para alcanzar el ducto.'],
      ['Цвет — как у потолка кухни, полуматовая эмаль.','Размер — по замеру с повешенной вытяжкой: G = от верха кожуха до потолка ______″, W = ширина кожуха ______″, D = глубина кожуха ______″.','Внутренняя ширина = W + ½″. Внутренняя глубина = D + ½″. Высота = G + 1″.','Собирают после плитки стены плиты, вплотную к плитке. Одну сторону или фасад крепят шурупами для доступа к воздуховоду.']]},
    southroute:{title:['South wall cable route','Ruta de cables del muro sur','Трасса кабелей южной стены'],line:['keep the overhead route through the attic junction box','conservar la ruta por arriba a través de la caja de paso del ático','оставить верхнюю трассу через чердачную коробку'],rec:[
      ['Keep the overhead route through the attic junction box JB-KIT-SOUTH for #2, #5 and #6.','The in-wall alternative is dropped from this sheet on this recommendation.'],
      ['Conserva la ruta por arriba, por la caja de paso del ático JB-KIT-SOUTH, para #2, #5 y #6.','La alternativa por muro se retira de esta hoja por esta recomendación.'],
      ['Сохранить верхнюю трассу через чердачную коробку JB-KIT-SOUTH для #2, #5 и #6.','Вариант в стене снят с этого листа по данной рекомендации.']]}
  };
  /* Decided by the owner. Printed as accepted, in one wording, wherever it appears. Box fill: skill checker
     cec_box_fill_and_clearance_check.py box-fill --c14 6 --yokes 2 --egcs 3 --largest-egc-awg 14 --clamps 1 => 24.0 cu in. */
  const acceptedItems={
    entrycontrols:{title:['Entry light controls','Controles de luz en la entrada','Управление светом у входа'],cite:['owner, 2026-12-06 16:33 PT · RUL-20261206-24','propietaria, 2026-12-06 16:33 PT · RUL-20261206-24','владелица, 2026-12-06 16:33 PT · RUL-20261206-24'],text:[
      ['Two LED-rated dimmers in one 2-gang old-work box. Gang 1: the main kitchen ceiling light. Gang 2: the two sink pendants (the kind that pairs with a wireless remote at the sink). No product is named.','Keep the neutral in the box. Box fill by the project checker: 24.0 in³ required for three 14/2 cables (feed in, main light, pendants), two dimmers, grounds and internal clamps. Use a box marked 24 in³ or more; recount if any other cable enters.'],
      ['Dos atenuadores para LED en una caja de 2 módulos para muro existente. Módulo 1: la luz principal de plafón de la cocina. Módulo 2: los dos colgantes del fregadero (del tipo que se enlaza con un control inalámbrico en el fregadero). No se nombra producto.','Conserva el neutro en la caja. Ocupación según el verificador del proyecto: se requieren 24.0 pulg³ para tres cables 14/2 (entrada, luz principal, colgantes), dos atenuadores, tierras y abrazaderas internas. Usa una caja marcada con 24 pulg³ o más; recalcula si entra otro cable.'],
      ['Два диммера для LED в одной двухпостовой коробке для существующей стены. Пост 1: основной потолочный свет кухни. Пост 2: два подвеса над мойкой (с беспроводным пультом у мойки). Изделие не названо.','Нейтраль остаётся в коробке. Заполнение по проектной проверке: требуется 24.0 куб. дюйма для трёх кабелей 14/2 (ввод, основной свет, подвесы), двух диммеров, земли и внутренних зажимов. Коробка с маркировкой 24 куб. дюйма или больше; пересчитайте, если входит ещё кабель.']]},
    nolighting:{title:['Under-cabinet lighting','Iluminación bajo gabinete','Подсветка под шкафами'],cite:['owner, 2026-12-06 16:34 PT · RUL-20261206-25','propietaria, 2026-12-06 16:34 PT · RUL-20261206-25','владелица, 2026-12-06 16:34 PT · RUL-20261206-25'],text:[
      ['No under-cabinet lighting. No whip, feed, switch leg or junction-box branch for it is in this plan.'],
      ['Sin iluminación bajo gabinete. Este plano no incluye chicote, alimentación, retorno ni derivación en caja de paso para ella.'],
      ['Подсветки под шкафами нет. В этом плане для неё нет вывода, питания, управляемой линии и отвода в коробке.']]},
    romex:{title:['Cable type','Tipo de cable','Тип кабеля'],cite:['owner · RUL-20261204-31','propietaria · RUL-20261204-31','владелица · RUL-20261204-31'],text:[
      ['Romex throughout the kitchen circuits: yellow 12/2 on the 20 A circuits, white 14/2 on the 15 A circuits.'],
      ['Romex en todos los circuitos de cocina: amarillo 12/2 en los circuitos de 20 A, blanco 14/2 en los de 15 A.'],
      ['Romex на всех кухонных цепях: жёлтый 12/2 на цепях 20 A, белый 14/2 на цепях 15 A.']]},
    twocounters:{title:['Two countertop receptacle circuits','Dos circuitos de contactos de cubierta','Две цепи розеток столешницы'],cite:['owner, 2026-12-07 17:33 PT · RUL-20261207-19','propietaria, 2026-12-07 17:33 PT · RUL-20261207-19','владелица, 2026-12-07 17:33 PT · RUL-20261207-19'],text:[
      ['Two dedicated 20 A yellow 12/2 countertop circuits only: #1 East (E1 LINE → E2 LOAD) and #2 South + West (JB-KIT-SOUTH 34.44/42 in³ splits to S1 LINE → S2 LOAD and JB-KIT-WEST → W1 LINE → W2 LOAD). Dining Subpanel Space #3 is a spare.'],
      ['Solo dos circuitos de cubierta de 20 A (amarillo 12/2): #1 Este (E1 LINE → E2 LOAD) y #2 Sur + Oeste (JB-KIT-SOUTH 34.44/42 pulg³ deriva a S1 LINE → S2 LOAD y JB-KIT-WEST → W1 LINE → W2 LOAD). El espacio #3 queda de reserva.'],
      ['Только две цепи розеток столешницы 20 A (жёлтый 12/2): #1 Восток (E1 → E2) и #2 Юг + Запад (JB-KIT-SOUTH 34.44/42 куб. дюйма → S1 → S2 и JB-KIT-WEST → W1 → W2). Место #3 в щите — резерв.']]}
  };
  const acceptedLabel=l=>tx(l,'LOCKED: accepted by the owner','FIJADO: aceptado por la propietaria','ЗАФИКСИРОВАНО: принято владелицей');
  function acceptedItem(l,key) {
    const item=acceptedItems[key],i=Math.max(0,['en','es','ru'].indexOf(l));
    return '<div class="note accepted" data-accepted-item="'+key+'"><strong>'+tx(l,...item.title)+' · '+acceptedLabel(l)+' ('+tx(l,...item.cite)+')</strong>'+item.text[i].map(p=>'<p>'+p+'</p>').join('')+'</div>';
  }
  const openLabel=(l,line)=>tx(l,'OPEN: recommended ','ABIERTO: se recomienda ','ОТКРЫТО: рекомендовано ')+line+tx(l,'; not yet accepted','; aún no aceptado','; ещё не принято');
  function openItem(l,key) {
    const item=openItems[key],i=Math.max(0,['en','es','ru'].indexOf(l));
    return '<div class="note openitem" data-open-item="'+key+'"><strong>'+tx(l,...item.title)+'</strong><p class="openline">'+openLabel(l,tx(l,...item.line))+'</p>'+item.rec[i].map(p=>'<p>'+p+'</p>').join('')+'</div>';
  }
  const drawnToRec=l=>tx(l,'Drawn to the recommendation.','Dibujado según la recomendación.','Показано по рекомендации.');
  const rangeAnswer=l=>openItem(l,'range');
  function guarded(d,l) {
    return tx(l,'Keep panel side-entry, final box positions and wall closure on hold. Mark and measure freely. The permit holder controls electrical installation and inspection before cover. Photos are welcome; record the actual measurements and inspection disposition.',
    'Siguen pendientes la entrada lateral al subtablero, la fijación final de cajas y el cierre. Se puede trazar y medir. El responsable del permiso coordina la instalación y la inspección antes de cubrir. Se agradecen fotos; registra las medidas y el resultado de la inspección.',
    'Боковой ввод щита, окончательные точки и зашивка остаются на удержании. Разметка и замеры доступны. Электромонтаж и осмотр до зашивки ведёт держатель разрешения. Фото по возможности; замеры и результат осмотра запишите.');
  }
  /* Where each printed dimension comes from. No kitchen dimension on these sheets is from a tape. */
  function wallSource(d,l,w) {
    const a=tx.bind(null,l),wall=d.room_geometry_in.walls[w],len=wall.length_in??wall.range_run_length_in,cc=D.crossCheck(wall);
    const name=a(...{east:['East wall','Muro este','Восточная стена'],south:['South wall','Muro sur','Южная стена'],north:['North wall','Muro norte','Северная стена'],west:['West range run','Tramo de estufa al oeste','Запад у плиты']}[w]);
    let out=name+' '+num(len)+'″ '+a('(model)','(modelo)','(модель)');
    if(cc==null)return out+a('; no field cross-check on record','; sin comprobación de obra registrada','; полевой проверки в записях нет');
    const diff=Math.round(Math.abs(len-cc)*16)/16;
    return out+a('; field cross-check on record ','; comprobación de obra registrada ','; полевая проверка в записях ')+num(cc)+'″'+(diff?', '+num(diff)+'″ '+(cc<len?a('shorter','menos','короче'):a('longer','más','длиннее')):'')+a(' (date and method not recorded)',' (sin fecha ni método registrados)',' (дата и способ не записаны)');
  }
  const modelNote=l=>tx(l,'Magicplan model, not taped.','Modelo Magicplan, sin medir con cinta.','Модель Magicplan, рулеткой не измерено.');
  function sourceLine(d,l,w) {
    const a=tx.bind(null,l);
    return '<p class="legend source" data-source-line="'+w+'"><strong>'+a('Source','Fuente','Источник')+'</strong> · '+modelNote(l)+' '+wallSource(d,l,w)+'. '+a('Device stations and heights are plan centers, not field marks. Every fixed object is drawn at its position from the model: confirm by tape before marking.','Distancias y alturas de dispositivos son ejes de proyecto, no marcas de obra. Cada objeto fijo se dibuja en su posición de modelo: confirma con cinta antes de trazar.','Привязки и высоты точек — проектные оси, не разметка на месте. Каждый существующий объект показан по модели: до разметки проверьте рулеткой.')+'</p>';
  }
  function planSource(d,l) {
    const a=tx.bind(null,l);
    return '<p class="legend source" data-source-line="plan"><strong>'+a('Source','Fuente','Источник')+'</strong> · '+modelNote(l)+' '+['east','south','north','west'].map(w=>wallSource(d,l,w)).join('. ')+'. '+a('Openings and the Subpanel strip: position from model, confirm by tape.','Vanos y franja del subtablero: posición de modelo, confirma con cinta.','Проёмы и полоса щита: положение по модели, проверьте рулеткой.')+'</p>';
  }
  const elevationKey=l=>tx(l,'Interior face-on · inches · equal proportion, not a print scale. Filled square = device center with its circuit. Tinted dashed strip = no boxes or fasteners. Blue dashed outline = existing opening or duct strip. Shaded = planned cabinet or appliance.','Vista interior frontal · pulgadas · proporción uniforme, sin escala de impresión. Cuadro lleno = eje del dispositivo con su circuito. Franja punteada sombreada = sin cajas ni fijaciones. Contorno azul punteado = vano existente o franja de ducto. Sombreado = gabinete o aparato de proyecto.','Вид из кухни · дюймы · единая пропорция, не печатный масштаб. Квадрат — центр точки и её цепь. Тонированная пунктирная полоса — без коробок и крепежа. Синий пунктир — существующий проём или полоса воздуховода. Заливка — проектный шкаф или прибор.');
  const planCenters=l=>tx(l,'Plan centers. t = measured finished-floor build-up. AFF = height from finished floor.','Ejes de proyecto. t = espesor medido del piso terminado. AFF = altura sobre piso terminado.','Оси проектные. t = измеренная толщина чистого пола. AFF — высота от чистого пола.');
  function layout(d,l,id,heading,lead,body,teaching=false) {
    const a=tx.bind(null,l);
    return '<section class="sheet" id="'+id+'"><div class="kicker"><span>'+a('1231 11th Avenue · Unit 4','1231 11th Avenue · Unidad 4','1231 11th Avenue · кв. 4')+'</span><span>'+a('Planning issue · 07 Dec 2026','Edición de planeación · 07 dic 2026','Проектная версия · 07.12.2026')+'</span></div><h1>'+heading+'</h1><p class="intro">'+lead+'</p>'+body+'<footer><span>'+a('Kitchen electrical','Instalación eléctrica de cocina','Электрика кухни')+' / '+(teaching?a('Illustrated guide','Guía ilustrada','Пошаговое руководство'):a('Builder sheets','Planos técnicos','Рабочие чертежи'))+'</span><span>'+esc(d.revision)+' · '+id+'</span></footer></section>';
  }
  const fig=(s,cap,cl='')=>'<figure'+(cl?' class="'+cl+'"':'')+'>'+s+'<figcaption>'+cap+'</figcaption></figure>';
  function wallSheet(d,w,l) {
    const a=tx.bind(null,l),ids=Object.keys(circuits).map(Number).filter(n=>circuits[n].wall===w||(circuits[n].alsoWalls||[]).includes(w));
    const wall=d.room_geometry_in.walls[w],details=wallNotes[w];
    let info='<h2>'+(w==='north'?a('Lighting feed','Llegada del alumbrado','Ввод освещения'):a('From the Subpanel','Desde el subtablero','От щита'))+'</h2>'+ids.map(n=>route(d,n,l)).join('');
    if(w==='east'){const z=wall.exclusion_zones[0];info+='<div class="hold"><strong>'+a('Protected strip','Franja protegida','Защитная полоса')+'</strong><p>'+num(z.s_from_se_start_in)+'–'+num(z.s_from_se_end_in)+'″ '+a('north of SE','N de SE','к северу от SE')+' · '+num(z.aff_bottom_in)+'–'+num(d.room_geometry_in.ceiling_height_aff)+'″ AFF.</p></div>';}
    if(w==='south')info+='<p class="legend">'+a('Drawn route: overhead through JB-KIT-SOUTH. Measure the run before cutting.','Ruta dibujada: por arriba, por JB-KIT-SOUTH. Mide el tendido antes de cortar.','Показана верхняя трасса через JB-KIT-SOUTH. Перед резкой измерьте трассу.')+'</p>'+openItem(l,'southroute');
    if(w==='west')info+='<p class="legend">'+a('HD supply planning window 83–86″ AFF inside the shroud. Knockout side: a field check, read it on the delivered hood.','HD: rango de planeación 83–86″ AFF dentro de la chimenea. Lado de entrada: verificación de obra, léelo en la campana entregada.','HD: проектный диапазон 83–86″ AFF внутри кожуха. Сторона ввода — проверка на месте по поставленной вытяжке.')+'</p>'+openItem(l,'hoodfeed')+openItem(l,'hoodbox');
    if(w==='north'){const lm=d.kitchen_devices.find(v=>v.id==='L1-MAIN');info+='<div class="note"><strong>'+a('Ceiling lights','Luces de plafón','Потолочный свет')+'</strong><p>'+a('Main','Principal','Основная')+': '+num(lm.east_west_x_in)+'″ W / '+num(lm.south_north_y_in)+'″ N '+a('from SE','desde SE','от SE')+'. '+a('Pendant centers','Ejes de colgantes','Оси подвесов')+': '+d.kitchen_devices.find(v=>v.id==='T1-T2-T3').stations_from_se_in.map(n=>num(n)+'″').join(' / ')+' W. '+a('Measure projection from south wall before either ceiling cut.','Verifica el retiro al muro sur antes de cortar el plafón.','Перед вырезкой проверьте отступ от южной стены.')+'</p></div>'+openItem(l,'pendants')+acceptedItem(l,'entrycontrols');}
    if(w!=='north')info+=acceptedItem(l,'twocounters')+openItem(l,'outletheight');
    return layout(d,l,'wall-'+w,title(l,w),tx(l,...details[0]),fig(elevationSheet(d,w,l),sourceLine(d,l,w),'fig-full')+'<p class="legend">'+elevationKey(l)+(w==='north'?'':' '+drawnToRec(l))+'</p>'+'<h2>'+a('Marking schedule','Tabla de trazos','Таблица разметки')+'</h2>'+schedule(d,l,w)+'<p class="legend">'+planCenters(l)+'</p>'+info+'<div class="note">'+tx(l,...details[1])+'</div><p class="legend"><strong>'+a('Wall access','Acceso al muro','Доступ к стене')+'</strong> · '+access(l,w)+'</p>');
  }
  function front(d,l){
    const a=tx.bind(null,l),walls=d.room_geometry_in.walls;
    return layout(d,l,'orientation',a('Kitchen electrical','Instalación eléctrica de cocina','Электрика кухни'),a('Builder drawings for the eight kitchen circuits (#1, #2, #4–#9). Read the floor plan first, then use the face-on sheet at the wall you are marking.','Planos técnicos de los ocho circuitos de cocina (#1, #2, #4–#9). Ubícate en la planta y usa la elevación del muro que vas a trazar.','Рабочие чертежи восьми цепей кухни (#1, #2, #4–#9). Найдите стену на плане, затем откройте её развёртку.'),'<div class="two wide-fig">'+fig(keyplan(d,l),a('Plan view · north up. SE is the shared zero for the east and south walls.','Planta · norte arriba. SE es el cero común de los muros este y sur.','План · север вверху. SE — общий ноль восточной и южной стен.'))+'<div><h2>'+a('Find your wall','Ubica tu muro','Найдите стену')+'</h2><ul class="route-list">'+Object.keys(wallNames()).map(w=>'<li><a href="#wall-'+w+'">'+title(l,w)+'</a> · '+Object.entries(circuits).filter(([,r])=>r.wall===w||(r.alsoWalls||[]).includes(w)).map(([n])=>'#'+n).join(' / ')+'</li>').join('')+'</ul><p class="legend">'+a('Drawn to equal proportions. Read labeled inches; use a tape for field layout.','Geometría proporcional. Lee las cotas en pulgadas y verifica en obra con cinta.','Пропорции едины. Пользуйтесь подписанными размерами и рулеткой.')+'</p></div></div><h2>'+a('Set the two datums','Define los dos ceros','Два начала отсчёта')+'</h2><p>'+a('Horizontal: use the inside corner named on each elevation. Vertical: the plan uses finished-floor height (AFF). From exposed subfloor, mark AFF + t. The ¾″ build-up is an estimate; measure the actual assembly first.','Horizontal: usa la esquina interior indicada en la elevación. Vertical: se mide desde piso terminado (AFF). Desde el subpiso descubierto marca AFF + t. El espesor de ¾″ es estimado; mide la composición real.','Горизонтально — от указанного внутреннего угла. Вертикально — от чистого пола (AFF). На черновом полу добавьте измеренную толщину t; ¾″ пока оценка.')+'</p><div class="hold">'+guarded(d,l)+'</div>'+planSource(d,l));
  }
  function wallNames(){return D.wallNames;}
  const API={circuits,wallNotes,access,lengths,route,jacket,wirePill,wireKey,upstreamHold,openItems,openItem,openLabel,acceptedItems,acceptedItem,acceptedLabel,drawnToRec,rangeAnswer,guarded,layout,fig,front,wallSheet,wallSource,sourceLine,planSource,elevationKey,planCenters};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenBuilder=API;
})(typeof window==='undefined'?globalThis:window);
