(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — DINING SUBPANEL & WHOLE-UNIT ELECTRICAL PLAN (Eaton BRP20L125G)
   * Focused 3-Step Subpanel Guide hydrated from whole-unit-electrical-master-data.json:
   *   Step 1: Panel Box Mounting, Clear Working Space & South-Side Feeder Collar
   *   Step 2: Interactive 20-Space Breaker Schedule (Spaces 1–20, One Pass)
   *   Step 3: Floating Neutral, Ground Bar, Pigtails & Directory Check
   * Zero apartment-wide clutter, zero crew names, zero shift dates, zero prices.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_subpanel_v2";

  var SLOTS = /* PANEL-VIEW:BEGIN slots */ [
    {"sp": 1, "code": "Counter #1 (east)", "codeEs": "Cubierta #1 (este)", "codeRu": "Стол. #1 (восток)", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Counter #1: kitchen east counter E1 -> E2 (42 in AFF +t, horizontal GFCI outlets on LINE only)", "servesEs": "Cubierta #1: cubierta este de cocina E1 -> E2 (42 pulg AFF +t, contactos GFCI horizontales solo en LINE)", "servesRu": "Столешница #1: восточная стена кухни E1 -> E2 (42\" AFF +t, горизонтальные розетки GFCI на LINE)", "spare": false, "df": false},
    {"sp": 2, "code": "Counter #2 (south & west)", "codeEs": "Cubierta #2 (sur y oeste)", "codeRu": "Стол. #2 (юг и запад)", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow, x2)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Counter #2: kitchen south (S1 -> S2 at 42 in AFF +t) and west (W1 -> W2 horizontal on West wall, stay near current spots; see Kitchen Electrical & West Range Wall plans), split at panel", "servesEs": "Cubierta #2: cocina sur (S1 -> S2 a 42 pulg AFF +t) y oeste (W1 -> W2 horizontales en muro oeste, cerca de posición actual; ver planos de Cocina), dividido en tablero", "servesRu": "Столешница #2: юг (S1 -> S2, 42\" AFF +t) и запад (W1 -> W2 горизонтально на западной стене; см. планы кухни), деление в щите", "spare": false, "df": false},
    {"sp": 3, "code": "Refrigerator", "codeEs": "Refrigerador", "codeRu": "Холодильник", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120A1CS", "servesEn": "Haier QJS15HYRFS refrigerator: single flush 1-gang plastic box (not recessed) near north edge (~78 in N, 12 in AFF)", "servesEs": "Refrigerador Haier QJS15HYRFS: caja plástica sencilla al ras (no empotrada) cerca del borde norte (~78 pulg N, 12 pulg AFF)", "servesRu": "Холодильник Haier QJS15HYRFS: обычная пластиковая коробка заподлицо у северного края (~78\" С, 12\" AFF)", "spare": false, "df": true},
    {"sp": 4, "code": "Dishwasher", "codeEs": "Lavavajillas", "codeRu": "Посудомойка", "status": "OPEN", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Dishwasher (model open): under-sink 2-gang (78-1/2 to 80 in W, aim 79 in, 15 in AFF), left 20 A GFCI outlet on LINE only, separate neutral", "servesEs": "Lavavajillas (modelo abierto): caja doble bajo fregadero (78-1/2 a 80 pulg O, centro 79 pulg, 15 pulg AFF), contacto GFCI 20 A izq. solo en LINE, neutro separado", "servesRu": "Посудомоечная машина (модель открыта): двойная коробка под мойкой (78-1/2–80\" З, 15\" AFF), левая розетка GFCI 20 А на LINE, отдельная нейтраль", "spare": false, "df": false},
    {"sp": 5, "code": "Disposal outlet", "codeEs": "Contacto triturador", "codeRu": "Розетка измельчителя", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "Disposal outlet (active now): unswitched 15 A GFCI outlet in under-sink 2-gang on LINE only for future tenant disposal; no disposal or air switch installed", "servesEs": "Contacto para triturador (activo ahora): GFCI 15 A sin interruptor en caja doble bajo fregadero solo en LINE para futuro triturador; sin equipo ni botón", "servesRu": "Розетка измельчителя (активна сейчас): некоммутируемая GFCI 15 А под мойкой на LINE для будущего измельчителя; сам прибор не ставится", "spare": false, "df": false},
    {"sp": 6, "code": "Gas range", "codeEs": "Estufa de gas", "codeRu": "Газовая плита", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "Viking VGCC5304BSS gas range: 15 A GFCI outlet in right base cabinet beside range (50 to 64 in N, 12 to 20 in AFF, 4 ft cord; AFCI breaker BRN115AFCS; no box behind range)", "servesEs": "Estufa de gas Viking VGCC5304BSS: contacto GFCI 15 A en gabinete base derecho (50 a 64 pulg N, 12 a 20 pulg AFF, cordón 4 pies; interruptor AFCI BRN115AFCS; cero caja detrás)", "servesRu": "Газовая плита Viking VGCC5304BSS: розетка GFCI 15 А в правом нижнем шкафу (50–64\" С, 12–20\" AFF, шнур 4 фута; автомат AFCI BRN115AFCS; за плитой розетки нет)", "spare": false, "df": false},
    {"sp": 7, "code": "Range hood", "codeEs": "Campana", "codeRu": "Вытяжка", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS + BRLWCS", "servesEn": "Zephyr Savona ZSA-E30AS range hood: hardwired in existing hood box (33 +/- 2-1/4 in N, 83 to 86 in AFF) with BRLWCS breaker handle lock-off", "servesEs": "Campana Zephyr Savona ZSA-E30AS: conexión directa en caja existente (33 +/- 2-1/4 pulg N, 83 a 86 pulg AFF) con seguro BRLWCS en interruptor", "servesRu": "Вытяжка Zephyr Savona ZSA-E30AS: прямое подключение в коробке вытяжки (83–86\" AFF) с блокиратором автомата BRLWCS", "spare": false, "df": false},
    {"sp": 8, "code": "Unit lights", "codeEs": "Alumbrado unidad", "codeRu": "Освещение квартиры", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "Lights (all except bathroom and laundry closet): Kitchen Light Box -> entry 2-gang (2 dimmers -> draft 5x 4 in cans R1–R5 + sink pendant P1 at 91-1/2 in W) + Dining, Living, Bedroom, Hallway room-light feeds spliced live now", "servesEs": "Alumbrado (todo excepto baño y clóset de lavandería): Caja de Luz Cocina -> caja doble entrada (2 atenuadores -> 5 botes 4 pulg + colgante P1 a 91-1/2 pulg O) + luces de Comedor, Sala, Recámara y Pasillo conectadas ahora", "servesRu": "Освещение (всё, кроме ванной и кладовой прачечной): коробка света кухни -> 2 диммера у входа (5 светильников 4\" + подвес P1) + свет столовой, гостиной, спальни и коридора в один этап", "spare": false, "df": false},
    {"sp": 9, "code": "Living & bedroom outlets", "codeEs": "Contactos sala y recámara", "codeRu": "Розетки гостиной и спальни", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Living Room 3 (LS-W, LS-E, LN-1) + Bedroom 3 (B1, B2, B3 reused south opening) horizontal outlets, daisy-chained, spliced in JB-COMMON straight into Space 9 now", "servesEs": "Sala 3 (LS-W, LS-E, LN-1) + Recámara 3 (B1, B2, B3 hueco sur) contactos horizontales en cadena, empalmados en JB-COMMON directo al Espacio 9 ahora", "servesRu": "Гостиная 3 (LS-W, LS-E, LN-1) + Спальня 3 (B1, B2, B3 юг) горизонтальные розетки шлейфом через JB-COMMON прямо на место 9 в один этап", "spare": false, "df": false},
    {"sp": 10, "code": "Dining & hallway outlets", "codeEs": "Contactos comedor y pasillo", "codeRu": "Розетки столовой и коридора", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Dining Room 3 (O-1, O-2, O-3; zero outlets on Dining Subpanel wall) + Hallway outlet H1 (wall opposite bathroom), daisy-chained, spliced in JB-COMMON straight into Space 10 now", "servesEs": "Comedor 3 (O-1, O-2, O-3; cero en muro del Subtablero) + contacto Pasillo H1 (muro frente al baño), en cadena, empalmados en JB-COMMON directo al Espacio 10 ahora", "servesRu": "Столовая 3 (O-1, O-2, O-3; 0 на стене щита) + розетка коридора H1 (стена напротив ванной) шлейфом через JB-COMMON прямо на место 10 в один этап", "spare": false, "df": false},
    {"sp": 11, "code": "Bathroom", "codeEs": "Baño", "codeRu": "Ванная", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BR120", "servesEn": "Bathroom devices only (V1, T1 wall GFCIs, BSW, sconces B20-L/B20-R, BLT, BFAN; H1 is on Circuit 10), spliced in JB-BATH straight into Space 9 now", "servesEs": "Solo equipos del baño (GFCIs V1 y T1 en muro, BSW, arbotantes B20-L/B20-R, BLT, BFAN; H1 va en Circuito 10), desde JB-BATH directo al Espacio 9 ahora", "servesRu": "Только устройства ванной (розетки GFCI V1 и T1, BSW, бра, BLT, BFAN; H1 на линии 10) через JB-BATH прямо на место 11 в один этап", "spare": false, "df": false},
    {"sp": 12, "code": "Laundry", "codeEs": "Lavandería", "codeRu": "Прачечная", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120A1CS", "servesEn": "Laundry closet LG WKG101HVA WashTower 20 A duplex at 18 in AFF all the way in the back, spliced in JB-LAUNDRY (or run unbroken) straight into Space 10 now", "servesEs": "Contacto doble 20 A para LG WKG101HVA WashTower a 18 pulg AFF al fondo del clóset de lavandería, desde JB-LAUNDRY (o continuo) directo al Espacio 10 ahora", "servesRu": "Прачечная LG WKG101HVA WashTower: двойная розетка 20 А на 18\" AFF у дальней стены через JB-LAUNDRY (или цельным кабелем) на место 12", "spare": false, "df": true},
    {"sp": 13, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 14, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 15, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 16, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 17, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 18, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 19, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false},
    {"sp": 20, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Open spare space (eight spares 13–20 grouped at bottom for up to four 2-pole breakers; 1 or 2 empty 1-1/4 in EMT top conduits B and optional C to 6x6x4 attic boxes)", "servesEs": "Espacio libre de reserva (ocho reservas 13–20 juntas abajo para hasta cuatro interruptores bipolares; 1 o 2 tubos EMT vacíos de 1-1/4 pulg B y C opcional al ático)", "servesRu": "Свободное резервное место (восемь резервов 13–20 внизу под четыре двухполюсных автомата; 1 или 2 пустые трубы EMT 1-1/4\" B и опц. C на чердак)", "spare": true, "df": false}
  ] /* PANEL-VIEW:END slots */;
  function slotName(sl) {
    return state.lang === "es" ? (sl.codeEs || sl.code) : (state.lang === "ru" ? (sl.codeRu || sl.code) : sl.code);
  }
  function slotStatus(sl) {
    var m = {
      "SETTLED": ["SETTLED", "DEFINIDO", "РЕШЕНО"],
      "PROPOSED": ["PROPOSED", "PROPUESTO", "ПРЕДЛОЖЕНО"],
      "OPEN": ["OPEN", "ABIERTO", "ОТКРЫТО"],
      "SPARE": ["SPARE", "RESERVA", "РЕЗЕРВ"],
      "HVAC CONTRACTOR": ["HVAC", "CLIMA", "HVAC"]
    }[sl.status] || [String(sl.status || ""), String(sl.status || ""), String(sl.status || "")];
    return state.lang === "es" ? m[1] : (state.lang === "ru" ? m[2] : m[0]);
  }
  function spareList() {
    return SLOTS.filter(function (s) { return s.spare; }).map(function (s) { return s.sp; }).join(", ");
  }
  function panelCountLine() {
    var spares = SLOTS.filter(function (s) { return s.spare; }).length;
    var openCnt = SLOTS.filter(function (s) { return s.status === "OPEN"; }).length;
    return t((20 - spares) + " circuits (" + openCnt + " open choices) · spare spaces " + spareList(),
      (20 - spares) + " circuitos (" + openCnt + " abiertos) · reservas " + spareList(),
      (20 - spares) + " линий (" + openCnt + " откр.) · резерв " + spareList());
  }

  var state = {
    lang: "en",
    stepIdx: 0,
    selSlot: 1,
    showAll: false,
    huddle: false,
    checked: {},
    liveRev: "rev-20261217-subpanel-r15",
    liveSource: "seed"
  };

  function normLang(raw) {
    var s = String(raw || "").toLowerCase();
    if (s.indexOf("ru") === 0) return "ru";
    if (s.indexOf("es") === 0) return "es";
    return "en";
  }

  function t(en, es, ru) {
    if (state.lang === "es") return es || en;
    if (state.lang === "ru") return ru || en;
    return en;
  }

  function esc(v) {
    return String(v == null ? "" : v)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function bi(en, es, ru) {
    if (state.huddle) {
      return esc(en) + '<div style="margin-top:4px;padding-top:4px;border-top:1px dashed rgba(100,116,139,0.28);color:#0f766e;font-size:0.93em;"><strong>ES:</strong> ' + esc(es || en) + '</div>';
    }
    return esc(t(en, es, ru));
  }

  function saveProgress() {
    try {
      window.localStorage.setItem(UI_KEY, JSON.stringify({ stepIdx: state.stepIdx, selSlot: state.selSlot, checked: state.checked }));
    } catch (_) {}
  }

  function loadProgress() {
    try {
      var p = JSON.parse(window.localStorage.getItem(UI_KEY) || "null");
      if (p && typeof p === "object") {
        if (typeof p.stepIdx === "number" && p.stepIdx >= 0 && p.stepIdx <= 2) state.stepIdx = p.stepIdx;
        if (typeof p.selSlot === "number" && p.selSlot >= 1 && p.selSlot <= 20) state.selSlot = p.selSlot;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
      }
    } catch (_) {}
  }

  function applyLiveData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    window.U4_ELECTRICAL_MASTER = data;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");
    var sched = data.subpanel_schedule_20_spaces
      || (data.subpanel_dining && (data.subpanel_dining.slots_1_to_20 || data.subpanel_dining.schedule_20_spaces || data.subpanel_dining));
    if (Array.isArray(sched)) {
      var r3 = sched[2] || {}, r9 = sched[8] || {}, r15 = sched[14] || {};
      var r9Lbl = String((r9.short_label && r9.short_label.en) || r9.circuit_id || "");
      var r15Lbl = String((r15.short_label && r15.short_label.en) || r15.circuit_id || "");
      if (r3.status === "SPARE" || /furnace|hvac|lighting/i.test(r9Lbl) || /furnace|hvac/i.test(r15Lbl)) {
        if (window.U4PlanNav && typeof window.U4PlanNav.rejectPlanData === "function") {
          window.U4PlanNav.rejectPlanData("stale-pre-9to12-subpanel-schedule");
        }
        return false;
      }
      window.U4AcceptedInput = (window.U4AcceptedInput || []).concat([{ file: "whole-unit-electrical-master-data.json", base_rev: String(data.revision || data.base_rev || ""), component: "printed-guide" }]); /* P4 S2: this guide renders #u4hBody and applied this input */
      sched.forEach(function (row) {
        var spNum = Number(row.space || row.slot);
        var target = SLOTS[spNum - 1];
        if (!target) return;
        var isSpare = (row.status === "SPARE" || row.status === "OPEN_SPARE");
        if (row.short_label && row.short_label.en) {
          target.code = String(row.short_label.en);
          target.codeEs = String(row.short_label.es || row.short_label.en);
          target.codeRu = String(row.short_label.ru || row.short_label.en);
        }
        if (row.status) target.status = String(row.status);
        if (row.cable_short) target.wshort = String(row.cable_short);
        if (typeof row.amps === "number" && row.amps > 0) target.amps = row.amps + "A";
        else if (typeof row.amps === "string" && row.amps) target.amps = row.amps;
        if (row.cable && !isSpare) target.wire = String(row.cable).slice(0, 26);
        target.spare = isSpare;
        if (row.eaton_breaker_sku || row.eaton_cat || row.breaker_sku) {
          target.sku = String(row.eaton_breaker_sku || row.eaton_cat || row.breaker_sku);
          target.df = target.sku.indexOf("A1CS") >= 0;
        }
        if (row.name && row.name.en) target.servesEn = String(row.name.en);
        else if (row.serves_en) target.servesEn = String(row.serves_en);
        if (row.name && row.name.es) target.servesEs = String(row.name.es);
        else if (row.serves_es) target.servesEs = String(row.serves_es);
        if (row.name && row.name.ru) target.servesRu = String(row.name.ru);
      });
    }
    render();
    return true;
  }

  function buildStep1CanSvg() {
    /* Left: Strict 1:1 Elevation (scaleX === scaleY === 2.45 px/in across full 54" W x 121-1/2" H)
       Right: Strict 1:1 Top-Down Horizontal Plan Section (scaleX === scaleY === 9.0 px/in across 17.5" x 5.5" stud bay) */
    var S = 2.45, ox = 46, oy = 36, W = 54.0, H = 121.5;
    var svgW = 560, svgH = Math.round(oy + H * S + 34);
    function py(aff) { return oy + (H - aff) * S; }
    var Sp = 9.0, px0 = 309.25, py0 = 86.0;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Subpanel Equal-Scale Elevation and Equal-Scale Stud-Bay Plan Section">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="21" text-anchor="middle" font-size="9.6" font-weight="800" fill="#0f172a">STEP 1 · DINING SUBPANEL (BRP20L125G · EQUAL X &amp; Y SCALE) &amp; SOUTH-SIDE FEEDER</text>' +
      /* Left: Strict 1:1 Dining West Wall Elevation (54" x 121-1/2" @ 2.45 px/in) */
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      /* 77"-121-1/2" AFF: 14.5" x 44.5" Riser Behind Wall (exact 1:1) */
      '<rect x="' + (ox + 19.75 * S).toFixed(1) + '" y="' + py(121.5).toFixed(1) + '" width="' + (14.5 * S).toFixed(1) + '" height="' + (44.5 * S).toFixed(1) + '" fill="#fef3c7" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4 2"/>' +
      /* Upper & Lower Frames: 41"-100" Upper (104" Rail) & 13.5"-37" Lower */
      '<rect x="' + (ox + 6 * S).toFixed(1) + '" y="' + py(100).toFixed(1) + '" width="' + (42 * S).toFixed(1) + '" height="' + (59 * S).toFixed(1) + '" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 2"/>' +
      '<rect x="' + (ox + 6 * S).toFixed(1) + '" y="' + py(37).toFixed(1) + '" width="' + (42 * S).toFixed(1) + '" height="' + (23.5 * S).toFixed(1) + '" fill="none" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 2"/>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(94.5).toFixed(1) + '" text-anchor="middle" font-size="6.6" font-weight="700" fill="#475569">Upper Frames</text>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(90.0).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="700" fill="#475569">41"–100" (104" Rail)</text>' +
      '<rect x="' + (ox + 12 * S).toFixed(1) + '" y="' + py(78).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (78 * S).toFixed(1) + '" fill="rgba(236,253,245,0.55)" stroke="#15803d" stroke-width="1.5" stroke-dasharray="5 3"/>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(22).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#166534">30"W × 36"D Clear</text>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(17).toFixed(1) + '" text-anchor="middle" font-size="6.5" font-weight="700" fill="#166534">78"H Working Space</text>' +
      '<rect x="' + (ox + 19.845 * S).toFixed(1) + '" y="' + py(75.5).toFixed(1) + '" width="' + (14.31 * S).toFixed(1) + '" height="' + (21 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="2.1"/>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(66).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0f172a">BRP20L125G</text>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(48).toFixed(1) + '" text-anchor="middle" font-size="6.5" font-weight="700" fill="#334155">65" CL (54"–76")</text>' +
      /* Right: Strict 1:1 Top-Down Horizontal Plan Cutaway of 14.5" x 4.5" Stud Bay (scaleX === scaleY === 9.0 px/in) */
      '<rect x="216" y="38" width="326" height="296" rx="8" fill="#ffffff" stroke="#dc2626" stroke-width="2"/>' +
      '<text x="379" y="56" text-anchor="middle" font-size="7.8" font-weight="800" fill="#991b1b">TOP-DOWN STUD BAY SECTION (EQUAL X &amp; Y SCALE)</text>' +
      '<text x="388" y="76" text-anchor="middle" font-size="7.3" font-weight="700" fill="#0f172a">Dining Side (1/2" Drywall · Flush Cover · Collar Open)</text>' +
      '<rect x="' + px0.toFixed(1) + '" y="' + py0.toFixed(1) + '" width="' + (17.5 * Sp).toFixed(1) + '" height="' + (0.5 * Sp).toFixed(1) + '" fill="#e2e8f0" stroke="#64748b" stroke-width="1"/>' +
      '<rect x="' + px0.toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (1.5 * Sp).toFixed(1) + '" height="' + (4.5 * Sp).toFixed(1) + '" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>' +
      '<rect x="' + (px0 + 16.0 * Sp).toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (1.5 * Sp).toFixed(1) + '" height="' + (4.5 * Sp).toFixed(1) + '" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>' +
      '<rect x="' + (px0 + 1.595 * Sp).toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (14.31 * Sp).toFixed(1) + '" height="' + (3.88 * Sp).toFixed(1) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.9"/>' +
      '<text x="388" y="' + (py0 + 2.72 * Sp).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#0f172a">14-5/16" × 3-7/8" Can</text>' +
      '<rect x="' + (px0 + 1.5 * Sp).toFixed(1) + '" y="' + (py0 + 4.38 * Sp).toFixed(1) + '" width="' + (14.5 * Sp).toFixed(1) + '" height="' + (0.62 * Sp).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>' +
      '<line x1="' + px0.toFixed(1) + '" y1="' + (py0 + 5.0 * Sp).toFixed(1) + '" x2="' + (px0 + 17.5 * Sp).toFixed(1) + '" y2="' + (py0 + 5.0 * Sp).toFixed(1) + '" stroke="#dc2626" stroke-width="2.4"/>' +
      '<rect x="' + px0.toFixed(1) + '" y="' + (py0 + 5.0 * Sp).toFixed(1) + '" width="' + (17.5 * Sp).toFixed(1) + '" height="' + (0.5 * Sp).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1"/>' +
      '<text x="379" y="' + (py0 + 5.5 * Sp + 12).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#991b1b">Kitchen Side: 1/2" Drywall + 1/16" Steel Plates (53"–77" No-Screw)</text>' +
      '<text x="234" y="176" font-size="8.0" font-weight="800" fill="#0369a1">• South-Side Feeder: 80 A (3× #4 + #8 Cu in 1" EMT)</text>' +
      '<text x="234" y="194" font-size="8.0" font-weight="800" fill="#b45309">• Keep Dining Collar Open Until South Feeder Lands</text>' +
      '<text x="234" y="214" font-size="8.0" font-weight="800" fill="#0f766e">• Top Spares: 1 or 2× 1-1/4" EMT (B Center, Optional C)</text>' +
      '<text x="234" y="234" font-size="8.0" font-weight="700" fill="#0f172a">• 3-7/8" Can in 4-1/2" Studs = 1/8"–5/8" Kitchen Back Gap</text>' +
      '<text x="234" y="254" font-size="8.0" font-weight="800" fill="#b91c1c">• ZERO Screws or Outlet Boxes Across 53"–77" AFF Behind Can!</text>' +
      '<rect x="234" y="274" width="' + (12 * S).toFixed(1) + '" height="5" fill="#0f172a"/>' +
      '<text x="270" y="280" font-size="7.0" font-weight="700" fill="#475569">Left = 12" (Equal H &amp; V scale)</text>' +
      '<rect x="392" y="274" width="' + (4 * Sp).toFixed(1) + '" height="5" fill="#991b1b"/>' +
      '<text x="434" y="280" font-size="7.0" font-weight="700" fill="#475569">Plan = 4" (Equal H &amp; V scale)</text>' +
      '<text x="280" y="' + (oy + H * S + 21) + '" text-anchor="middle" font-size="8.6" font-weight="700" fill="#334155">Dining West Wall (13"–27-1/2" N) · Top Breaker Handle Max 79" AFF</text>' +
    '</svg></div>';
  }

  function buildStep2BusSvg() {
    var svgW = 580, svgH = 454;
    var rowsSvg = "";
    for (var r = 0; r < 10; r++) {
      var leftSp = SLOTS[r * 2];
      var rightSp = SLOTS[r * 2 + 1];
      var y = 54 + r * 30;
      [leftSp, rightSp].forEach(function (sl, side) {
        if (!sl) return;
        var x = side === 0 ? 34 : 298;
        var isSel = state.selSlot === sl.sp;
        var fill = sl.spare ? "#f8fafc" : (sl.df ? "#fef3c7" : "#f0fdfa");
        var stroke = isSel ? "#0f172a" : (sl.spare ? "#cbd5e1" : (sl.df ? "#d97706" : "#0f766e"));
        var wCompact = String(sl.wire || "").replace(/^100%\s*/i, "").replace(/\s*homerun.*$/i, "").replace(/\s*[—\-]\s*EMT.*$/i, " EMT").slice(0, 22);
        rowsSvg += '<g data-slot="' + sl.sp + '" style="cursor:pointer;">' +
          '<rect x="' + x + '" y="' + y + '" width="248" height="25" rx="5" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + (isSel ? 2.6 : 1.4) + '"/>' +
          '<text x="' + (x + 8) + '" y="' + (y + 16.5) + '" font-size="8.4" font-weight="800" font-family="ui-monospace,monospace" fill="#0f172a">#' + sl.sp + ' ' + esc(slotName(sl)) + (sl.spare ? '' : ' · ' + esc(sl.amps) + ' ' + esc(sl.wshort || wCompact)) + '</text>' +
        '</g>';
      });
    }
    var jbs = [
      ["CONDUIT-B", "1-1/4\" EMT"], ["CONDUIT-C", "OPEN 2nd"], ["KIT-LIGHT", "#8 + 4 rms"],
      ["COMMON", "#9, #10"], ["BATH", "#11 only"], ["LAUNDRY", "#12"]
    ];
    var jbSvg = '<rect x="24" y="362" width="532" height="80" rx="6" fill="#eef2ff" stroke="#4338ca" stroke-width="1.6"/>' +
      '<text x="290" y="378" text-anchor="middle" font-size="8.2" font-weight="800" fill="#312e81">5 (OR 6) BONDED METAL ATTIC BOXES + JOIST-MOUNTED 1×2 WOOD CABLE GUARDS (0 ROOF SCREWS)</text>';
    jbs.forEach(function (jb, idx) {
      var jx = 38 + idx * 86;
      jbSvg += '<rect x="' + jx + '" y="388" width="76" height="44" rx="4" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
        '<text x="' + (jx + 38) + '" y="404" text-anchor="middle" font-size="6.9" font-weight="800" fill="#713f12">JB-' + jb[0] + '</text>' +
        '<text x="' + (jx + 38) + '" y="421" text-anchor="middle" font-size="7.0" font-weight="700" fill="#92400e">' + jb[1] + '</text>';
    });
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 20-Space Eaton BRP20L125G Breaker Map and Attic Metal Boxes">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="290" y="23" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">EATON BRP20L125G · 20-SPACE DIRECTORY (80 A SOUTH-SIDE FEEDER · TAP ANY SPACE)</text>' +
      '<text x="290" y="40" text-anchor="middle" font-size="8.8" font-weight="700" fill="#475569">' + esc(panelCountLine()) + '</text>' +
      rowsSvg +
      jbSvg +
    '</svg></div>';
  }

  function buildStep3BusbarSvg() {
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 286" role="img" aria-label="Step 3 Subpanel Floating Neutral, AFCI Pigtail, and Bonded Ground Bar Schematic">' +
      '<rect x="0" y="0" width="560" height="286" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="9.6" font-weight="800" fill="#0f172a">STEP 3 · SCHEMATIC EXAMPLE · VERIFY BREAKER NEUTRAL &amp; TERMINAL LABELS</text>' +
      '<rect x="28" y="36" width="504" height="234" rx="8" fill="#ffffff" stroke="#334155" stroke-width="2.4"/>' +
      '<text x="280" y="54" text-anchor="middle" font-size="8.4" font-weight="800" fill="#1e3a8a">80 A / #4 AWG CU SOUTH-SIDE FEEDER (L1 · L2 · N · #8 EGC IN 1" EMT)</text>' +
      /* Left: Isolated Floating Neutral Bar */
      '<rect x="48" y="72" width="142" height="178" rx="6" fill="#f0f9ff" stroke="#0284c7" stroke-width="2"/>' +
      '<text x="119" y="90" text-anchor="middle" font-size="8.6" font-weight="800" fill="#075985">FLOATING NEUTRAL</text>' +
      '<text x="119" y="103" text-anchor="middle" font-size="7.4" font-weight="800" fill="#dc2626">(ISOLATED ON INSULATORS)</text>' +
      '<rect x="98" y="114" width="42" height="92" rx="3" fill="#e2e8f0" stroke="#0284c7" stroke-width="1.6"/>' +
      [126, 144, 162, 180, 196].map(function (cy) {
        return '<circle cx="119" cy="' + cy + '" r="4.2" fill="#ffffff" stroke="#334155" stroke-width="1.3"/>';
      }).join("") +
      '<text x="119" y="222" text-anchor="middle" font-size="7.5" font-weight="800" fill="#b91c1c">NO Green Bond Screw!</text>' +
      '<text x="119" y="236" text-anchor="middle" font-size="7.3" font-weight="700" fill="#0f172a">1 White Wire Per Hole</text>' +
      /* Center: AFCI / Dual-Func Breaker + Coiled Pigtail + Branch Load N */
      '<rect x="214" y="88" width="132" height="132" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>' +
      '<text x="280" y="108" text-anchor="middle" font-size="8.4" font-weight="800" fill="#92400e">AFCI / DF BREAKER</text>' +
      '<text x="280" y="122" text-anchor="middle" font-size="7.3" font-weight="700" fill="#78350f">(#7 Hood: Add BRLWCS Lock)</text>' +
      '<polyline class="u4-orth-route" points="214,144 140,144" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="4 2"/>' +
      '<text x="280" y="147" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369a1">← White Pigtail to N Bar</text>' +
      '<polyline class="u4-orth-route" points="256,220 256,252" fill="none" stroke="#0f172a" stroke-width="2.4"/>' +
      '<polyline class="u4-orth-route" points="304,220 304,252" fill="none" stroke="#0284c7" stroke-width="2.4"/>' +
      '<text x="280" y="176" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0f172a">Branch White -&gt; LOAD N</text>' +
      '<text x="280" y="192" text-anchor="middle" font-size="7.4" font-weight="800" fill="#b91c1c">#4 DW &amp; #5 GD Separate N</text>' +
      '<text x="280" y="264" text-anchor="middle" font-size="7.5" font-weight="800" fill="#334155">↓ Branch Hot &amp; Neutral Out</text>' +
      /* Right: Bonded Equipment Ground Bar */
      '<rect x="370" y="72" width="142" height="178" rx="6" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<text x="441" y="90" text-anchor="middle" font-size="8.6" font-weight="800" fill="#166534">GROUND BAR (EGC)</text>' +
      '<text x="441" y="103" text-anchor="middle" font-size="7.4" font-weight="800" fill="#15803d">(BONDED TO STEEL CAN)</text>' +
      '<rect x="420" y="114" width="42" height="92" rx="3" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>' +
      [126, 144, 162, 180, 196].map(function (cy) {
        return '<circle cx="441" cy="' + cy + '" r="4.2" fill="#166534" stroke="#ffffff" stroke-width="1.1"/>';
      }).join("") +
      '<polyline class="u4-orth-route" points="441,206 441,214" fill="none" stroke="#15803d" stroke-width="2.4"/>' +
      '<text x="441" y="226" text-anchor="middle" font-size="7.4" font-weight="800" fill="#166534">Bare Cu Grounds Here</text>' +
      '<text x="441" y="240" text-anchor="middle" font-size="7.2" font-weight="700" fill="#0f172a">Torque to Door Chart</text>' +
    '</svg></div>';
  }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Panel Box & Collar",
        pillEs: "1. Caja y Collarín",
        pillRu: "1. Корпус и проём",
        badgeEn: "Step 1 of 3 · Box, Clear Space & Collar",
        badgeEs: "Paso 1 de 3 · Gabinete, Espacio Libre y Collarín",
        badgeRu: "Шаг 1 из 3 · Корпус щита и проём",
        titleEn: "Check Subpanel Height, Clear Space & Feeder Collar",
        titleEs: "Revisa Altura del Subtablero, Espacio Libre y Collarín",
        titleRu: "Проверьте высоту щита и проём под южный ввод",
        svgFn: buildStep1CanSvg,
        whereEn: "Stand on the Dining side of the shared Dining/Kitchen wall (13\" to 27-1/2\" North of SE corner).",
        whereEs: "Párate del lado del Comedor frente al muro compartido con Cocina (13\" a 27-1/2\" al Norte de esquina SE).",
        whereRu: "Встаньте со стороны столовой у общей со кухней стены (13\"–27-1/2\" к северу от угла).",
        grabRows: [
          {
            key: t("Subpanel & Cover", "Gabinete y Tapa", "Корпус и крышка"),
            val: t("Eaton BRP20L125G (125A, 20 spaces) + flush cover BRPX2A20L1F", "Eaton BRP20L125G (125A, 20 espacios) + tapa al ras BRPX2A20L1F", "Eaton BRP20L125G (125А, 20 мест) + крышка BRPX2A20L1F"),
            tag: "20 spaces"
          },
          {
            key: t("Top Spares & Clamps", "Tubos y Conectores", "Трубы и зажимы"),
            val: t("1 or 2× 1-1/4\" EMT top spares to 6×6×4\" steel boxes + listed NM clamps", "1 o 2 tubos EMT 1-1/4\" a cajas metálicas 6×6×4\" + conectores NM listados", "1 или 2 трубы EMT 1-1/4\" в стальные коробки 6×6×4\" + зажимы NM"),
            tag: "1–2 EMT"
          },
          {
            key: t("1×2 Attic Guards", "Listones 1×2 Ático", "Бруски 1×2 чердака"),
            val: t("Untreated 1×2 furring alongside attic cables (cable height or taller, zero roof screws)", "Listones 1×2 sin tratar junto a cables en ático (altura del cable, cero tornillos al techo)", "Рейки 1×2 вдоль кабелей чердака (не ниже кабеля, без саморезов в кровлю)"),
            tag: "1×2 wood"
          }
        ],
        actions: [
          {
            id: "p1a",
            en: "Confirm 30\" wide × 36\" deep × 78\" high clear space in front of the Dining Subpanel.",
            es: "Confirma espacio libre de 30\" ancho × 36\" fondo × 78\" alto frente al Subtablero.",
            ru: "Проверьте свободную зону 30\" × 36\" × 78\" перед щитом столовой."
          },
          {
            id: "p1b",
            en: "Verify top breaker handle sits max 79\" high and keep outlets off the panel wall.",
            es: "Verifica que la palanca más alta no pase de 79\" y sin contactos en ese muro.",
            ru: "Убедитесь, что верхний рычаг не выше 79\" от пола и на стене щита нет розеток."
          },
          {
            id: "p1c",
            en: "Verify Kitchen backside (13\"–27-1/2\" N × 53\"–77\" high) is steel-plated and marked RED with zero screws.",
            es: "Verifica que el respaldo en Cocina (13\"–27-1/2\" N × 53\"–77\" alto) lleve placas y marca ROJA sin tornillos.",
            ru: "Проверьте стальные накладки и красную разметку без саморезов за щитом (13\"–27-1/2\" × 53\"–77\")."
          },
          {
            id: "p1d",
            en: "Keep Dining-side panel collar open until the electrician lands the south-side 80 A feeder and top spares.",
            es: "Verifica que el collarín del Subtablero en Comedor siga abierto hasta conectar el alimentador sur de 80 A.",
            ru: "Оставьте открытым проём щита со стороны столовой до ввода южного фидера 80 А и верхних труб."
          }
        ],
        guardEn: "Never drive screws behind the panel, bring cables through the back, or put a feeder on the north side.",
        guardEs: "Nunca metas tornillos detrás del tablero, no pases cables por detrás ni pongas alimentador en el lado norte.",
        guardRu: "Не крутите саморезы за щитом, не заводите кабели сзади и не ставьте фидер с северной стороны.",
        checkEn: "Panel height, 30\"×36\" clear floor space, and screw-free zone verified; branch cables coiled with 18\" tails.",
        checkEs: "Altura del gabinete, espacio libre 30\"×36\" y zona sin tornillos verificados con puntas de 18\" listas.",
        checkRu: "Высота щита, рабочая зона 30\"×36\" и запретная зона на кухне проверены; запасы кабелей по 18\" оставлены."
      },
      {
        num: 2,
        pillEn: "2. 20-Space Schedule",
        pillEs: "2. Los 20 Espacios",
        pillRu: "2. Схема 20 мест",
        badgeEn: "Step 2 of 3 · 20-Space Breaker Map",
        badgeEs: "Paso 2 de 3 · Mapa de 20 Espacios",
        badgeRu: "Шаг 2 из 3 · Распределение 20 мест",
        titleEn: "Snap Breakers Into Spaces 1–20 (One Pass)",
        titleEs: "Coloca Breakers en los Espacios 1–20 (Una Etapa)",
        titleRu: "Установите автоматы по местам 1–20 (в один этап)",
        svgFn: buildStep2BusSvg,
        whereEn: "Tap any space 1–20 on the panel diagram above to inspect its cable, breaker, and load.",
        whereEs: "Toca cualquier espacio 1–20 en el diagrama superior para ver su cable, breaker y carga.",
        whereRu: "Нажмите на любое место 1–20 на схеме выше для просмотра кабеля и автомата.",
        grabRows: [
          {
            key: t("2 Dual-Function", "2 Doble Función", "2 дифавтомата"),
            val: t("Refrigerator (3 · 20A) & Laundry (12 · 20A) — BRN120A1CS", "Refrigerador (3 · 20A) y Lavandería (12 · 20A) — BRN120A1CS", "Холодильник (3 · 20А) и Прачечная (12 · 20А) — BRN120A1CS"),
            tag: "3 · 12"
          },
          {
            key: t("9 AFCI Breakers", "9 Breakers AFCI", "9 автоматов AFCI"),
            val: t("5× 20A (1–2 Counters, 4 DW, 9–10 Rooms) + 4× 15A (5 Disp., 6 Range, 7 Hood+lock, 8 Lights)", "5× 20A (1–2 Cubiertas, 4 DW, 9–10 Cuartos) + 4× 15A (5 Trit., 6 Estufa, 7 Campana, 8 Luces)", "5× 20А (1–2 стол., 4 ПММ, 9–10 комн.) + 4× 15А (5 измельч., 6 плита, 7 вытяжка, 8 свет)"),
            tag: "9 spaces"
          },
          {
            key: t("Bath & 8 Spares", "Baño y 8 Reservas", "Ванная и 8 резервов"),
            val: t("20A Bath (11 · BR120) · Open spares: " + spareList(), "20A Baño (11 · BR120) · Reservas: " + spareList(), "20А Ванная (11 · BR120) · Резерв: " + spareList()),
            tag: "11 · 13–20"
          }
        ],
        actions: [
          {
            id: "p2a",
            en: "Install Dual-Function AFCI/GFCI breakers ONLY in spaces 3 (Refrigerator) and 12 (Laundry).",
            es: "Instalar breakers Doble Función AFCI/GFCI SOLO en espacios 3 (Refrigerador) y 12 (Lavandería).",
            ru: "Установите дифавтоматы АВДТ ТОЛЬКО на места 3 (Холодильник) и 12 (Прачечная)."
          },
          {
            id: "p2b",
            en: "Install 20A AFCI breakers in spaces 1–2 (counters), 4 (dishwasher), and 9–10 (room & hallway outlets).",
            es: "Instalar breakers AFCI 20A en espacios 1–2 (cubiertas), 4 (lavavajillas) y 9–10 (contactos cuartos/pasillo).",
            ru: "Установите автоматы AFCI 20А на места 1–2 (столешницы), 4 (посудомойка) и 9–10 (розетки комнат)."
          },
          {
            id: "p2c",
            en: "Install 15A AFCI breakers in spaces 5 (disposal), 6 (range + base GFCI), 7 (hood + lock), and 8 (lights).",
            es: "Instalar breakers AFCI 15A en espacios 5 (triturador), 6 (estufa + GFCI gabinete), 7 (campana + seguro) y 8 (luces).",
            ru: "Установите автоматы AFCI 15А на места 5 (измельчитель), 6 (плита), 7 (вытяжка + замок) и 8 (свет)."
          },
          {
            id: "p2d",
            en: "Install standard 20A breaker in space 11 (Bathroom only); leave spaces 13–20 as eight open spares.",
            es: "Instalar breaker estándar 20A en espacio 11 (solo Baño); dejar espacios 13–20 como ocho reservas.",
            ru: "Установите обычный автомат 20А на место 11 (ванная); оставьте места 13–20 как восемь резервов."
          },
          {
            id: "p2e",
            en: "Keep laundry closet light on its existing circuit; trace its old breaker before blanking retired slots.",
            es: "Mantén la luz de lavandería en su circuito existente y rastrea su interruptor viejo antes de cancelar los demás.",
            ru: "Оставьте свет прачечной на существующей линии и найдите её автомат в старом щите."
          }
        ],
        guardEn: "Never put a Dual-Function breaker ahead of a wall GFCI — stacked GFCIs cause nuisance trips.",
        guardEs: "Nunca pongas breaker Doble Función donde ya hay contacto GFCI — dos GFCIs en serie causan disparos.",
        guardRu: "Не ставьте дифавтомат перед розетками со встроенным УЗО во избежание ложных срабатываний.",
        checkEn: "Active spaces 1–12 match the 1–20 directory, with filler plates on open spares 13–20.",
        checkEs: "Los espacios activos 1–12 coinciden con el directorio 1–20, con tapones ciegos en reservas 13–20.",
        checkRu: "Все рабочие места 1–12 соответствуют схеме 1–20, на резервных местах 13–20 стоят заглушки."
      },
      {
        num: 3,
        pillEn: "3. Neutral & Landing",
        pillEs: "3. Neutro y Conexión",
        pillRu: "3. Ноль и сборка",
        badgeEn: "Step 3 of 3 · Cable Entry and Terminal Landing",
        badgeEs: "Paso 3 de 3 · Entradas y Bornes",
        badgeRu: "Шаг 3 из 3 · Кабельные вводы и клеммы",
        titleEn: "Land Coiled Pigtails, Branch Neutrals and Grounds",
        titleEs: "Conecta Chicotes Blancos, Neutros y Tierras",
        titleRu: "Подключите выводы автоматов, нейтрали и заземление",
        svgFn: buildStep3BusbarSvg,
        whereEn: "Work inside the de-energized Dining Subpanel only after the 80 A feeder breaker is off and tested dead.",
        whereEs: "Trabaja en el Subtablero sin energía solo después de apagar el interruptor de 80 A y comprobar cero voltaje.",
        whereRu: "Работайте в обесточенном щите только после отключения автомата 80 А и проверки отсутствия напряжения.",
        grabRows: [
          {
            key: t("Torque Driver", "Torque", "Динам. отвёртка"),
            val: t("Tighten lugs to the inch-pound chart inside the Eaton door", "Aprieta bornes según tabla en libras-pulgada de la puerta Eaton", "Затяжка клемм по таблице момента на дверце Eaton"),
            tag: "in-lbs"
          },
          {
            key: t("Directory & Cover", "Directorio y Tapa", "Опись и крышка"),
            val: t("Printed 1–20 directory + source label + flush cover BRPX2A20L1F + filler plates", "Directorio impreso 1–20 + etiqueta de fuente + tapa BRPX2A20L1F + tapones", "Печатная таблица 1–20 + метка ввода + крышка BRPX2A20L1F + заглушки"),
            tag: "1–20 card"
          }
        ],
        actions: [
          {
            id: "p3a",
            en: "Keep neutral bar isolated (floating) from the steel box — do NOT install the green bonding screw.",
            es: "Mantén la barra de neutros aislada del gabinete — NO pongas el tornillo verde de unión.",
            ru: "Оставьте нулевую шину изолированной от корпуса — НЕ вкручивайте зелёный винт."
          },
          {
            id: "p3b",
            en: "Land bare copper grounds on the bonded ground bar and put only 1 white neutral per hole.",
            es: "Conecta tierras desnudas en la barra unida al gabinete y pon solo 1 cable blanco por orificio.",
            ru: "Подключите голую землю на шину корпуса, а белые нули — строго по 1 проводу в отверстие."
          },
          {
            id: "p3c",
            en: "Land each Eaton BRN coiled white pigtail on the neutral bar and branch white on breaker LOAD N.",
            es: "Conecta el chicote blanco de cada breaker Eaton BRN a la barra de neutros y el blanco al borne LOAD N.",
            ru: "Подключите белый вывод автомата Eaton BRN к нулевой шине, а белый провод линии — к LOAD N."
          },
          {
            id: "p3d",
            en: "Keep under-sink circuits 4 (dishwasher) and 5 (disposal outlet) on separate neutrals all the way back.",
            es: "Mantén los circuitos 4 (lavavajillas) y 5 (triturador) con neutros separados hasta el tablero.",
            ru: "Ведите нейтрали линий 4 (посудомойка) и 5 (розетка измельчителя) раздельно до самого щита."
          },
          {
            id: "p3e",
            en: "Attach printed 1–20 directory and source label; keep moulding clear so cover swings 90 degrees.",
            es: "Coloca directorio impreso 1–20 y etiqueta de origen; deja libre la moldura para abrir 90 grados.",
            ru: "Наклейте таблицу 1–20 и метку ввода; оставьте зазор от молдинга для открывания на 90 градусов."
          }
        ],
        guardEn: "Keep subpanel neutral isolated and equipment grounds bonded to the steel tub. Torque every lug to label.",
        guardEs: "Mantén aislado el neutro y une la tierra al gabinete metálico. Aprieta cada borne según etiqueta.",
        guardRu: "Нейтраль щита изолирована, шина земли соединена с корпусом. Затягивайте клеммы по таблице.",
        checkEn: "Circuits 1–12 landed and torqued, directory affixed, and optional open-panel photo captured.",
        checkEs: "Circuitos 1–12 conectados con torque, directorio pegado y foto opcional del tablero abierto tomada.",
        checkRu: "Линии 1–12 подключены по моменту, таблица наклеена, при желании сделано фото открытого щита."
      }
    ];
  }

  function renderKvRows(rows) {
    if (!Array.isArray(rows) || !rows.length) return "";
    return '<div class="u4h-kv-grid">' + rows.map(function (r) {
      return '<div class="u4h-kv-row' + (r.tag ? "" : " no-tag") + '">' +
        '<span class="u4h-kv-key">' + esc(r.key) + '</span>' +
        '<span class="u4h-kv-val">' + esc(r.val) + '</span>' +
        (r.tag ? '<span class="u4h-cut-pill">' + esc(r.tag) + '</span>' : '') +
      '</div>';
    }).join("") + '</div>';
  }

  function renderSlotInspector() {
    var sl = SLOTS[state.selSlot - 1] || SLOTS[0];
    var sv = state.lang === "es" ? sl.servesEs : (state.lang === "ru" ? sl.servesRu : sl.servesEn);
    return '<details id="u4-circuit-detail" class="u4h-card"' + (state.detailOpen ? " open" : "") + ' style="margin-top:12px;padding:10px 14px;">' +
      '<summary style="cursor:pointer;font-weight:700;color:var(--accent);">📋 ' +
        esc(t("Space #" + sl.sp + " (" + slotName(sl) + ") & Full 20-Space Breaker Table ▾", "Espacio #" + sl.sp + " (" + slotName(sl) + ") y Tabla Completa de 20 Espacios ▾", "Место #" + sl.sp + " и полная таблица 20 мест ▾")) +
      '</summary>' +
      '<div class="u4h-info-box" style="margin:10px 0 12px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Space #", "Espacio #", "Место #")) + sl.sp + ' (' + esc(slotName(sl)) + ') · ' + esc(slotStatus(sl)) + ' · ' + esc(sl.amps) + ' · ' + esc(sl.wire) + ' · ' + esc(sl.sku) + '</div>' +
        '<p style="margin:4px 0 0;">' + esc(sv) + '</p>' +
      '</div>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>#</th><th>' + esc(t("Amps & Wire", "Amps y Cable", "Ток и кабель")) + '</th><th>' + esc(t("Eaton Breaker", "Breaker Eaton", "Автомат Eaton")) + '</th><th>' + esc(t("Circuit Scope", "Circuito", "Назначение")) + '</th>' +
      '</tr></thead><tbody>' +
      SLOTS.map(function (s) {
        var desc = state.lang === "es" ? s.servesEs : (state.lang === "ru" ? s.servesRu : s.servesEn);
        return '<tr data-slot="' + s.sp + '" style="cursor:pointer;' + (s.sp === state.selSlot ? "background:rgba(15,118,110,0.09);" : "") + '">' +
          '<td><button type="button" data-slot="' + s.sp + '">#' + s.sp + '</button></td><td>' + esc(s.amps + " · " + s.wire) + '</td><td><code>' + esc(s.sku) + '</code></td><td>' + esc(desc) + '</td></tr>';
      }).join("") +
      '</tbody></table></div></details>';
  }

  function renderSingleStep(st, idx, total) {
    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">' +
      '<div class="u4h-card-head"><div>' +
        '<div style="font-size:0.78rem;font-weight:700;color:#0f766e;margin-bottom:3px;">' + esc(t(st.badgeEn, st.badgeEs, st.badgeRu)) + '</div>' +
        '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
      '</div></div>' +
      st.svgFn() +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:12px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Stand", "Dónde Trabajar", "Место работы")) + '</div>' +
        '<div style="margin:2px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<div class="u4h-info-title">' + esc(t("Parts & Breakers for This Step", "Equipo y Breakers de Este Paso", "Оборудование и автоматы")) + '</div>' +
        renderKvRows(st.grabRows) +
      '</div>' +
      '<div data-crew-slot="actions" style="margin-top:12px;">' +
        '<h3 class="u4h-section-title" style="margin:0 0 8px;width:fit-content;max-width:100%;">' + esc(t("Steps", "Pasos en Orden", "Пошагово")) + '</h3>';

    st.actions.forEach(function (a, ai) {
      var done = Boolean(state.checked[a.id]);
      html += '<div class="u4h-check-row" data-substep="' + esc(a.id) + '" style="display:flex;gap:10px;align-items:flex-start;padding:10px 12px;margin-bottom:8px;border:1px solid rgba(100,116,139,0.28);border-radius:8px;cursor:pointer;background:' + (done ? "rgba(15,118,110,0.08)" : "transparent") + ';">' +
        '<input type="checkbox" data-chk="' + esc(a.id) + '"' + (done ? " checked" : "") + ' style="margin-top:4px;width:18px;height:18px;flex-shrink:0;" aria-label="Action ' + (ai + 1) + '">' +
        '<div><strong>' + (ai + 1) + '.</strong> ' + bi(a.en, a.es, a.ru) + '</div>' +
      '</div>';
    });

    html += '</div>' +
      '<div class="u4h-callout" data-crew-slot="guard" style="margin-top:10px;padding:10px 12px;border-radius:8px;border-left:4px solid #dc2626;background:rgba(220,38,38,0.07);">' +
        '<strong>' + esc(t("Watch Out:", "Cuidado:", "Внимание:")) + '</strong> ' + bi(st.guardEn, st.guardEs, st.guardRu) +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="check" style="margin-top:10px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;">' +
        '<p style="margin:0;flex:1 1 240px;"><strong>' + esc(t("Ready for Next Step:", "Listo cuando:", "Готово, когда:")) + '</strong> ' + bi(st.checkEn, st.checkEs, st.checkRu) + '</p>';

    if (!state.showAll) {
      html += '<div style="display:flex;gap:8px;flex-wrap:wrap;">' +
        (idx > 0 ? '<button type="button" class="u4h-btn u4h-pager-btn is-prev" data-step-idx="' + (idx - 1) + '">← ' + esc(t("Step " + idx, "Paso " + idx, "Шаг " + idx)) + '</button>' : '') +
        (idx < total - 1
          ? '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-step-idx="' + (idx + 1) + '">' + esc(t("Done — Next: Step " + (idx + 2) + " →", "Listo — Siguiente: Paso " + (idx + 2) + " →", "Далее: Шаг " + (idx + 2) + " →")) + '</button>'
          : '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-step-idx="0">' + esc(t("Review From Step 1 ↺", "Revisar desde Paso 1 ↺", "К Шагу 1 ↺")) + '</button>') +
      '</div>';
    }
    html += '</div></section>';
    return html;
  }

  function render() {
    document.documentElement.setAttribute("lang", state.lang);
    var holdEl = document.getElementById("u4hHoldStrip");
    if (holdEl) {
      holdEl.innerHTML = '<strong>' + esc(t("One-Pass Wiring:", "Una Etapa:", "Один этап:")) + '</strong> ' +
        esc(t("Wire spaces 1–12 now · Keep Dining collar open for south 80A feeder · Isolate neutral.",
              "Cablear espacios 1–12 ahora · Dejar collarín Comedor abierto para alimentador sur 80A · Aislar neutro.",
              "Развести места 1–12 сейчас · Оставить проём столовой под южный ввод 80А · Изолировать ноль."));
      var factPanel = document.getElementById("u4PlanFacts");
      if (factPanel) {
        var wasOpen = factPanel.open;
        factPanel.innerHTML = '<summary>' + esc(t("Plan measurements and active holds (3)", "Medidas del plano y candados activos (3)", "Размеры плана и активные паузы (3)")) + '</summary>' +
          '<div class="u4-plan-facts-body"><div class="u4h-fact-strip"><div class="u4h-fact-hold" data-u4-hold="subpanel"><strong>' +
          esc(t("One-Pass Rules:", "Reglas de Una Etapa:", "Правила одного этапа:")) + '</strong> ' +
          esc(t("Spaces 1–12 (with room lights on 8) wire and connect in NM-B now · Spaces 13–20 are eight open spares · South-side 80 A feeder in 1\" EMT (keep Dining collar open) · 1 or 2 top 1-1/4\" EMT spares (Conduit B, optional C) · Keep neutral bar unbonded.",
              "Los espacios 1–12 (con luces de cuartos en 8) se conectan en NM-B ahora · Espacios 13–20 son ocho reservas · Alimentador sur de 80 A en EMT 1\" (collarín Comedor abierto) · 1 o 2 tubos EMT 1-1/4\" arriba (B y C opcional) · Barra de neutros aislada.",
              "Места 1–12 (свет комнат на 8) подключаются кабелем NM-B в один этап · Места 13–20 — восемь резервов · Южный ввод 80 А в трубе EMT 1\" · 1 или 2 верхние резервные трубы EMT 1-1/4\" · Шина нуля изолирована.")) + '</div></div></div>';
        factPanel.open = wasOpen;
      }
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = "../whole-unit-electrical/builder-en.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Enclosure:", "Gabinete:", "Щит:")) + '</strong> ' + esc(t('Eaton BRP20L125G (20 spaces) · Top handle max 79" high', 'Eaton BRP20L125G (20 espacios) · Manija superior máx. 79" alto', 'Eaton BRP20L125G (20 мест) · Верхний рычаг макс. 79"')) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Room Plans ▾", "Opciones y Cuartos ▾", "Опции и комнаты ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 3 Steps", "Ver los 3 Pasos", "Все 3 шага")) + '</button>' +
          '<a class="u4h-btn" href="../kitchen-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Kitchen 1–8 Plan →", "Cocina 1–8 →", "Кухня 1–8 →")) + '</a>' +
          '<a class="u4h-btn" href="../bathroom-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Bathroom 11 Plan →", "Baño 11 →", "Ванная 11 →")) + '</a>' +
          '<a class="u4h-btn is-primary" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Builder Plan PDF", "⬇ PDF del Plano", "⬇ PDF плана")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Dining Subpanel Plan — 20-Space One-Pass Schedule (Steps 1–3)", "Plano del Subtablero — 20 Espacios en Una Etapa (Pasos 1–3)", "План щитка столовой — 20 мест в один этап (Шаги 1–3)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered subpanel steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var priorDrawings = host.querySelector("#u4-working-drawings");
    if (priorDrawings) state.drawingsOpen = priorDrawings.open;
    var priorDetail = host.querySelector("#u4-circuit-detail");
    if (priorDetail) state.detailOpen = priorDetail.open;
    var body = "";
    if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderSlotInspector();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length);
      if (idx === 1) body += renderSlotInspector();
    }

    var drawings = '<details id="u4-working-drawings" class="u4-plan-facts"' + (state.drawingsOpen ? " open" : "") + '>' +
      '<summary>' + esc(t("Working drawings: panel map, 1–20 schedule, room outlets & attic boxes", "Dibujos de trabajo: tablero, tabla 1–20, contactos y cajas del ático", "Рабочие чертежи: щит, таблица 1–20, розетки и чердак")) + '</summary>' +
      '<div class="u4-plan-facts-body"><u4-master-details lang="' + esc(state.lang) + '"></u4-master-details></div></details>';
    host.innerHTML = top + headerCard + body + drawings;

    if (window.U4ZoomPan && typeof window.U4ZoomPan.attach === "function") {
      try { window.U4ZoomPan.attach(); } catch (_) {}
    }
    if (window.U4PinDragger && typeof window.U4PinDragger.attach === "function") {
      try { window.U4PinDragger.attach(); } catch (_) {}
    }
    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      var cur = steps[idx];
      window.U4PlanNav.reportPlanContext({
        step: "step-" + cur.num,
        pbpStep: cur.num,
        summary: "Dining Subpanel Plan (Eaton BRP20L125G 20-Space) · Step " + cur.num + "/3: " + cur.titleEn
      });
    }
  }

  window.U4PLAN = {
    getState: function () {
      var steps = getSteps();
      var cur = steps[state.stepIdx] || steps[0];
      return {
        ok: true,
        planId: "whole-unit-electrical",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: "step-" + cur.num,
        selectedSpace: state.selSlot,
        summary: "Dining Subpanel Plan (20-Space) · Step " + cur.num + "/3 (" + cur.titleEn + ")"
      };
    },
    setLang: function (l) { state.lang = normLang(l); render(); },
    getLang: function () { return state.lang; },
    applyLiveData: applyLiveData
  };

  window.U4PlanControl = {
    showView: function (args) {
      if (args && args.step) {
        var n = parseInt(String(args.step).replace(/\D+/g, ""), 10);
        if (!isNaN(n) && n >= 1 && n <= 3) state.stepIdx = n - 1;
      }
      render();
      return window.U4PLAN.getState();
    },
    applyLiveData: applyLiveData,
    reloadLiveData: function (truth) {
      if (truth && truth.data) return applyLiveData(truth.data, truth.meta, truth);
      return false;
    },
    getState: function () { return window.U4PLAN.getState(); }
  };

  function boot() {
    loadProgress();
    var sp = new URLSearchParams(window.location.search || "");
    if (sp.get("lang")) state.lang = normLang(sp.get("lang"));

    if (window.U4PlanNav && document.getElementById("u4hTopbar")) {
      window.U4PlanNav.init({
        planId: "dining-subpanel",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "dining-subpanel",
        room: "electrical",
        titleEn: "Dining Subpanel Plan (20-Space Schedule)",
        titleEs: "Plano del Subtablero (20 Espacios)",
        titleRu: "План щитка столовой (20 мест)",
        getContext: function () { return window.U4PLAN.getState().summary; }
      });
    }

    var host = document.getElementById("u4hBody");
    if (host) {
      host.addEventListener("change", function (ev) {
        var chk = ev.target.closest("[data-chk]");
        if (chk) {
          state.checked[chk.getAttribute("data-chk")] = Boolean(chk.checked);
          saveProgress();
          render();
        }
      });
      host.addEventListener("click", function (ev) {
        if (ev.target.closest("input[type='checkbox']") || ev.target.closest("a[href]") || ev.target.closest("summary")) return;
        var b = ev.target.closest("[data-step-idx],[data-slot],[data-huddle],[data-show-all],[data-u4-refresh]");
        if (!b) return;
        if (b.hasAttribute("data-step-idx")) {
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
          window.scrollTo(0, 0);
        } else if (b.hasAttribute("data-slot")) {
          state.selSlot = parseInt(b.getAttribute("data-slot"), 10) || 1;
          saveProgress();
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.showAll = !state.showAll;
        } else if (b.hasAttribute("data-u4-refresh")) {
          if (window.U4PlanNav && typeof window.U4PlanNav.loadPlanTruth === "function") {
            window.U4PlanNav.loadPlanTruth("whole-unit-electrical", { liveRefresh: true, query: "live_refresh=1", onPlanData: applyLiveData });
          }
          return;
        }
        render();
      });
    }
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
