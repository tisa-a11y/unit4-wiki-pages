/* ============================================================================
   Unit 4 Whole-Unit Electrical (Rev R9) — True 1:1 Human-First Interactive Guide
   Option 2 Wall-Reset Hybrid AFCI/GFCI · 14 New Subpanel Circuits + 6 Open Spares
   - Unified #u4-human-app / U4PlanNav / U4ZoomPan / U4PinDragger / Persistent Shell
   - Clean room-name-only polygons on Tab 1 + hover/tap device tooltips & box cards
   - Tab 2: All 6 Room Groups with True-Scale 1:1 SVGs + 4 Coupled Kitchen Wall Elevs
   - Complete EN | ES | RU parity · Zero $ prices · Zero Private IDs · Ephemeral pins
   ============================================================================ */
(function () {
  "use strict";

  var STEPS = [
    { id: "outlets",     en: "1. Unit & Kitchen Map",  es: "1. Mapa General y Cocina", ru: "1. План квартиры и кухни" },
    { id: "walls",       en: "2. Room Details",        es: "2. Detalles por Cuarto",   ru: "2. Детали по комнатам" },
    { id: "panel",       en: "3. Subpanel (14 + 6)",   es: "3. Tablero (14 + 6)",      ru: "3. Щит (14 + 6)" },
    { id: "attic-runs",  en: "4. Attic 1:1 Map",       es: "4. Mapa Ático 1:1",        ru: "4. План чердака 1:1" },
    { id: "attic-guide", en: "5. Attic Rules",         es: "5. Reglas del Ático",      ru: "5. Правила чердака" },
    { id: "holds",       en: "6. Holds & Breakers",    es: "6. Pausas y Pastillas",    ru: "6. Паузы и автоматы" }
  ];

  var ROOM_TABS = [
    { id: "kitchen",       en: "1. Kitchen (#1–#9)",         es: "1. Cocina (#1–#9)",          ru: "1. Кухня (#1–#9)" },
    { id: "living-dining", en: "2. Living & Dining (#10)",   es: "2. Sala y Comedor (#10)",    ru: "2. Гостиная и столовая (#10)" },
    { id: "bathroom",      en: "3. Bathroom (#13)",          es: "3. Baño (#13)",              ru: "3. Ванная (#13)" },
    { id: "laundry",       en: "4. Laundry Closet (#14)",    es: "4. Lavandería (#14)",        ru: "4. Прачечная (#14)" },
    { id: "bedroom-hall",  en: "5. Bedroom & Hall (#10)",    es: "5. Recámara y Pasillo (#10)",ru: "5. Спальня и коридор (#10)" },
    { id: "attic-safety",  en: "6. Attic & Smoke/CO (#15–16)",es: "6. Ático y Humo/CO (#15–16)",ru: "6. Чердак и дым/CO (#15–16)" }
  ];

  var CIRCUITS = [
    { sp: 1, id: "SA-A", grp: "kitchen", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      en: "Kitchen East Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Este Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Восток — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "East 1 (10\" N, 20A Slim GFCI LINE/LOAD) -> East 2 (45\" N, Plain TR LOAD) @ 44\" AFF (+t) · 50\" bore band",
      routeEs: "Este 1 (10\" N, GFCI 20A LINE/LOAD) -> Este 2 (45\" N, TR LOAD) @ 44\" AFF (+t) · franja 50\"",
      routeRu: "East 1 (10\" С, УЗО 20А LINE/LOAD) -> East 2 (45\" С, TR LOAD) @ 44\" AFF (+t) · зона 50\"" },
    { sp: 2, id: "SA-B", grp: "kitchen", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      en: "Kitchen South Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Sur Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Юг — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "South 1 (24\" W, 20A Slim GFCI LINE/LOAD) -> South 2 (62\" W* HOLD verify 87\"/90\" CL, Plain TR LOAD) @ 44\" AFF (+t)",
      routeEs: "Sur 1 (24\" O, GFCI 20A LINE/LOAD) -> Sur 2 (62\" O* PAUSA eje 87\"/90\", TR LOAD) @ 44\" AFF (+t)",
      routeRu: "South 1 (24\" З, УЗО 20А LINE/LOAD) -> South 2 (62\" З* ПАУЗА ось 87\"/90\", TR LOAD) @ 44\" AFF (+t)" },
    { sp: 3, id: "SA-C", grp: "kitchen", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      en: "Kitchen West Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Oeste Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Запад — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "West 1 (9\" N, 20A Slim GFCI LINE/LOAD) -> West 2 (57\" N, Plain TR LOAD) @ 44\" AFF (+t), ~1\" tile mud rings on X=31.5\" wall",
      routeEs: "Oeste 1 (9\" N, GFCI 20A LINE/LOAD) -> Oeste 2 (57\" N, TR LOAD) @ 44\" AFF (+t), aros ~1\" en muro X=31.5\"",
      routeRu: "West 1 (9\" С, УЗО 20А LINE/LOAD) -> West 2 (57\" С, TR LOAD) @ 44\" AFF (+t), рамки ~1\" на стене X=31.5\"" },
    { sp: 4, id: "REF", grp: "kitchen", st: "NEW", amp: "20A", cat: "BRN120A1CS (Panel DF)", wire: "12/2 Yellow",
      en: "Fridge — 20A Dual-Function at Panel (BRN120A1CS)",
      es: "Refrigerador — 20A Doble Función en tablero (BRN120A1CS)",
      ru: "Холодильник — 20А АВДТ в щите (BRN120A1CS)",
      routeEn: "REF-1: 15A White TR Recessed Duplex (CEC/NEC 210.21(B)(3)) or 20A Single Recessed (5-20R) @ East 68\" N, 15\" AFF behind 54\"–82\" bay (52.5\" bore band)",
      routeEs: "REF-1: Doble Empotrado 15A TR Blanco (210.21(B)(3)) o Sencillo 20A (5-20R) @ Este 68\" N, 15\" AFF tras bahía 54\"–82\" (franja 52.5\")",
      routeRu: "REF-1: двойная утопленная 15А TR (210.21(B)(3)) или одиночная 20А (5-20R) @ Восток 68\" С, 15\" AFF за нишей 54\"–82\"" },
    { sp: 5, id: "DW", grp: "kitchen", st: "NEW", amp: "20A", cat: "BRN120AFCS + Under-Sink GFCI", wire: "12/2 Yellow",
      en: "Dishwasher — 20A AFCI-Only (BRN120AFCS) + Under-Sink GFCI",
      es: "Lavavajillas — 20A AFCI (BRN120AFCS) + GFCI bajo fregadero",
      ru: "Посудомойка — 20А AFCI (BRN120AFCS) + УЗО под мойкой",
      routeEn: "Under-Sink deep 2-Gang LEFT yoke (76\" W* HOLD, 14\" AFF), 20A Slim GFCI LINE-only, separate neutral (24\" finished-front DW)",
      routeEs: "Caja doble profunda bajo tarja yugo IZQ. (76\" O* PAUSA, 14\" AFF), GFCI 20A solo LINE, neutro separado",
      routeRu: "Глубокая двойная коробка под мойкой ЛЕВ. (76\" З* ПАУЗА, 14\" AFF), УЗО 20А только LINE, отдельная нейтраль" },
    { sp: 6, id: "GD", grp: "kitchen", st: "NEW", amp: "15A", cat: "BRN115AFCS + Under-Sink GFCI", wire: "14/2 White",
      en: "Disposal — 15A AFCI-Only (BRN115AFCS) + Under-Sink GFCI",
      es: "Triturador — 15A AFCI (BRN115AFCS) + GFCI bajo fregadero",
      ru: "Измельчитель — 15А AFCI (BRN115AFCS) + УЗО под мойкой",
      routeEn: "Under-Sink deep 2-Gang RIGHT yoke (76\" W* HOLD, 14\" AFF), 15A (5-15R) Slim GFCI LINE-only + Air Button (90\" W*)",
      routeEs: "Caja doble profunda bajo tarja yugo DER. (76\" O* PAUSA, 14\" AFF), GFCI 15A (5-15R) solo LINE + Botón Aire (90\" O*)",
      routeRu: "Глубокая двойная коробка под мойкой ПРАВ. (76\" З* ПАУЗА, 14\" AFF), УЗО 15А (5-15R) только LINE + пневмокнопка (90\" З*)" },
    { sp: 7, id: "RG", grp: "kitchen", st: "NEW", amp: "15A", cat: "BRN115A1CS / BRP115DF*", wire: "14/2 White",
      en: "Gas Range — 15A Dual-Function at Panel (BRN115A1CS / BRP115DF)*",
      es: "Estufa de Gas — 15A Doble Función en tablero (BRN115A1CS / BRP115DF)*",
      ru: "Газовая плита — 15А АВДТ в щите (BRN115A1CS / BRP115DF)*",
      routeEn: "RG-1 15A White TR Recessed (West 33\" N, 3\" AFF low Viking pocket beside <=2\" gas shutoff; *check Viking manual p. 4 with C-10)",
      routeEs: "RG-1 Empotrado 15A TR Blanco (Oeste 33\" N, 3\" AFF junto a llave de gas <=2\"; *confirmar manual Viking p. 4 con C-10)",
      routeRu: "RG-1 утопленная 15А TR (Запад 33\" С, 3\" AFF рядом с газовым краном <=2\"; *сверить стр. 4 Viking с C-10)" },
    { sp: 8, id: "HD", grp: "kitchen", st: "NEW", amp: "15A", cat: "BRN115AFCS + BRLWCS*", wire: "14/2 White",
      en: "Range Hood — 15A AFCI-Only (BRN115AFCS) + BRLWCS Lock*",
      es: "Campana — 15A AFCI (BRN115AFCS) + Bloqueo BRLWCS*",
      ru: "Вытяжка — 15А AFCI (BRN115AFCS) + Фиксатор BRLWCS*",
      routeEn: "Hardwired Zephyr flush 1-gang 2\"×3\" (~1\" proud, West 33\" ± 2-1/4\" N, 83\"–86\" AFF; zero outlet/GFCI; *confirm BRLWCS vs BRLW1)",
      routeEs: "Conexión directa Zephyr 1-gang 2\"×3\" (~1\" salida, Oeste 33\" ± 2-1/4\" N, 83\"–86\" AFF; sin contacto/GFCI; *confirmar BRLWCS vs BRLW1)",
      routeRu: "Прямое подключение Zephyr 1-gang 2\"×3\" (~1\" выступ, Запад 33\" ± 2-1/4\" С, 83\"–86\" AFF; без розетки/УЗО; *уточнить BRLWCS/BRLW1)" },
    { sp: 9, id: "LT", grp: "kitchen", st: "NEW", amp: "15A", cat: "BRN115AFCS", wire: "14/2 White",
      en: "Kitchen Lights — 15A AFCI-Only (BRN115AFCS)",
      es: "Luces de Cocina — 15A AFCI (BRN115AFCS)",
      ru: "Свет кухни — 15А AFCI (BRN115AFCS)",
      routeEn: "Entry 3-Switch (North 6\" W of NE, 48\" AFF) -> Main Light, Sink Pendants (75\"/99\" W), Under-Cab LEDs",
      routeEs: "3-Apagadores Entrada (Norte 6\" O de NE, 48\" AFF) -> Luz Central, Colgantes (75\"/99\" O), LEDs Bajo Gabinete",
      routeRu: "3-выключатель входа (Север 6\" З от СВ, 48\" AFF) -> основной свет, подвесы (75\"/99\" З), подсветка" },
    { sp: 10, id: "COMMON-R", grp: "unit", st: "NEW ONLY", amp: "20A", cat: "BRN120AFCS", wire: "12/2 Yellow",
      en: "New Common-Room Outlets ONLY — 20A AFCI-Only (BRN120AFCS)",
      es: "Contactos Nuevos Comunes SOLO — 20A AFCI (BRN120AFCS)",
      ru: "Новые розетки комнат ТОЛЬКО — 20А AFCI (BRN120AFCS)",
      routeEn: "New drops ONLY: D2, D3, L2, L5, H1 (Plain White TR @ 18\" AFF) + Bed B1–B5 (Plain Black TR @ 11-1/2\" AFF) — HOLD empty-ENT no-wire-pull before inspection!",
      routeEs: "SOLO bajadas nuevas: D2, D3, L2, L5, H1 (Blancos @ 18\" AFF) + Rec B1–B5 (Negros @ 11-1/2\" AFF) — ¡PAUSA ENT vacía sin cablear hasta inspección!",
      routeRu: "ТОЛЬКО новые линии: D2, D3, L2, L5, H1 (белые @ 18\" AFF) + спальня B1–B5 (чёрные @ 11-1/2\" AFF) — ПАУЗА пустая гофра ENT до инспекции!" },
    { sp: 11, id: "SPARE-11", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Future Bedroom / Room Outlet Split",
      es: "Reserva Libre — División futura recámara / cuartos",
      ru: "Резерв — будущее разделение спальни / комнат",
      routeEn: "Split-ready from accessible Attic J-Box with zero drywall demo",
      routeEs: "Lista para dividir desde Caja en Ático sin romper tablaroca",
      routeRu: "Готово к отделению из чердачной коробки без вскрытия ГКЛ" },
    { sp: 12, id: "SPARE-12", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Original Room Lights Stay on Existing Panel (0 Spaces)",
      es: "Reserva Libre — Luces originales quedan en Tablero Existente (0 espacios)",
      ru: "Резерв — родной свет остаётся на существующем щите (0 мест)",
      routeEn: "Existing Panel keeps Living, Dining, Bedroom & Hallway lights, switches & 3-way travelers (0 spaces used here)",
      routeEs: "El Tablero Existente conserva luces, apagadores y 3-vías de Sala, Comedor, Recámara y Pasillo (0 espacios aquí)",
      routeRu: "Существующий щит сохраняет свет, выключатели и проходные схемы гостиной, столовой, спальни и коридора (0 мест здесь)" },
    { sp: 13, id: "BATH", grp: "unit", st: "NEW", amp: "20A", cat: "BR120 + 2× LINE GFCIs", wire: "100% 12/2 Yellow",
      en: "Bathroom All-in-One — 20A Standard (BR120, AFCI-Exempt) + 2× Wall GFCIs",
      es: "Baño Todo-en-Uno — 20A Estándar (BR120) + 2× GFCI muro",
      ru: "Ванная — 20А Стандарт (BR120, без AFCI) + 2× УЗО розетки",
      routeEn: "100% 12/2 Yellow via Bath J-Box: Vanity V1 (48\" AFF West) & Toilet T1 (12\"–13\" AFF East, sep. pre-tile leg for #19) LINE-only GFCIs + Sconces, Damp/Wet Light, Fan",
      routeEs: "100% 12/2 Amarillo vía Caja Baño: Lavabo V1 (48\" Oeste) e Inodoro T1 (12\"–13\" Este, ramal pre-azulejo #19) GFCI solo LINE + Apliques, Luz, Extractor",
      routeRu: "100% 12/2 жёлтый через Bath JB: V1 (48\" Запад) и T1 (12\"–13\" Восток, отд. спуск до плитки #19) УЗО только LINE + бра, свет, вентилятор" },
    { sp: 14, id: "LAUN", grp: "unit", st: "NEW", amp: "20A", cat: "BRN120A1CS (Panel DF)", wire: "12/2 Yellow",
      en: "Laundry WashTower — 20A Dual-Function at Panel (BRN120A1CS)",
      es: "Lavandería WashTower — 20A Doble Función en tablero (BRN120A1CS)",
      ru: "Прачечная WashTower — 20А АВДТ в щите (BRN120A1CS)",
      routeEn: "1× Plain White TR Duplex on East/Right wall @ 38\" AFF (both 120V LG WKG101HVA plugs; clears 8-1/4\" Murphy bookcase door)",
      routeEs: "1× Contacto Doble Blanco TR en muro Este/derecho @ 38\" AFF (ambos enchufes 120V LG WKG101HVA; libra puerta Murphy 8-1/4\")",
      routeRu: "1× белая двойная розетка TR на восточной/правой стене @ 38\" AFF (обе вилки 120В LG WKG101HVA; зазор двери Murphy 8-1/4\")" },
    { sp: 15, id: "HVAC", grp: "unit", st: "NEXT HVAC", amp: "15A/20A", cat: "NEXT HVAC Scope", wire: "12/2 Yellow",
      en: "Attic Furnace F1 — 15A/20A per Nameplate (NEXT HVAC Scope)",
      es: "Calefactor Ático F1 — 15A/20A según placa (Alcance NEXT HVAC)",
      ru: "Печь на чердаке F1 — 15А/20А по шильдику (Зона NEXT HVAC)",
      routeEn: "Dedicated run to F1 local Disconnect @ attic platform (174\", 258\") — NEXT HVAC supplies & terminates",
      routeEs: "Línea dedicada al desconectador local F1 en plataforma del ático (174\", 258\") — suministra y conecta NEXT HVAC",
      routeRu: "Выделенная линия к рубильнику печи F1 на чердачной площадке (174\", 258\") — поставка и монтаж NEXT HVAC" },
    { sp: 16, id: "ATTIC-SVC", grp: "unit", st: "NEXT HVAC", amp: "15A", cat: "NEXT HVAC + LINE GFCI", wire: "14/2 White",
      en: "Attic Service & Lights — 15A AFCI/Std + LINE GFCI (NEXT HVAC Scope)",
      es: "Servicio y Luces Ático — 15A + GFCI LINE (Alcance NEXT HVAC)",
      ru: "Сервис и свет чердака — 15А + УЗО LINE (Зона NEXT HVAC)",
      routeEn: "LINE-only 15A TR GFCI <=25 ft from F1 (LOAD taped off), Hatch Switch outside Door 4, 2× enclosed rafter LEDs — NEXT HVAC scope (Smoke/CO = 10-yr sealed battery)",
      routeEs: "GFCI 15A solo LINE <=25 pies de F1 (LOAD encintado), Apagador fuera Puerta 4, 2× LEDs cerrados — NEXT HVAC (Humo/CO = batería sellada 10 años)",
      routeRu: "УЗО 15А только LINE <=25 фут. от F1 (LOAD изолирован), выкл. у Двери 4, 2× закрытых LED — NEXT HVAC (Дым/CO = батарея 10 лет)" },
    { sp: 17, id: "SPARE-17", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Future Living / Dining Split",
      es: "Reserva Libre — División futura Sala / Comedor",
      ru: "Резерв — будущее разделение гостиной / столовой",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" },
    { sp: 18, id: "SPARE-18", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Future Bedroom Split",
      es: "Reserva Libre — División futura Recámara",
      ru: "Резерв — будущее разделение спальни",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" },
    { sp: 19, id: "SPARE-19", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Future Toilet Bidet Split (from Bath J-Box)",
      es: "Reserva Libre — Futuro Bidet Inodoro (desde Caja Baño)",
      ru: "Резерв — будущая линия биде (от коробки ванной)",
      routeEn: "Pre-tile Toilet T1 12/2 leg already separated in Bath J-Box",
      routeEs: "Ramal 12/2 pre-azulejo T1 ya separado en Caja Baño",
      routeRu: "Отдельный спуск 12/2 к унитазу T1 уже выведен в коробку ванной" },
    { sp: 20, id: "SPARE-20", grp: "spare", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      en: "Open Spare — Future Expansion",
      es: "Reserva Libre — Expansión futura",
      ru: "Резерв — дальнейшее расширение",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" }
  ];

  // Exact 1:1 room polygons: X = 0..508" W->E, Y = 0..298" N->S, North UP
  var U4_ROOMS = {
    landing:    [[66,34],[147,34],[147,108],[66,108]],
    kitchen:    [[31.5,108],[147,108],[147,234.25],[0,234.25],[0,174.25],[31.5,174.25]],
    dining:     [[147,142],[293.7,142],[293.7,297.75],[147,297.75]],
    living:     [[293.7,142],[473.5,142],[508,178],[508,258],[473.5,297.75],[293.7,297.75]],
    hall:       [[147,58],[207,58],[207,88],[352,88],[352,142],[147,142]],
    bath:       [[207,0],[279.1,0],[279.1,88],[207,88]],
    laundry:    [[279.1,5.4],[315.4,5.4],[315.4,88],[279.1,88]],
    tempCloset: [[315.4,5.4],[352.0,5.4],[352.0,88],[315.4,88]],
    bedroom:    [[352,0],[437.5,0],[474,34],[474,96],[437.5,136],[352,136]]
  };

  var state = {
    step: "outlets",
    mapMode: "unit",
    floorDown: false,
    counterH: 44,
    roomTab: "kitchen",
    panelFilter: "all",
    atticFilter: "all",
    atticSwitchOpt: "optA",
    selectedCircuit: "SA-A",
    selectedBoxLabel: ""
  };

  function getLang() {
    if (window.U4PlanNav && typeof window.U4PlanNav.getLang === "function") {
      return window.U4PlanNav.getLang();
    }
    var attr = (document.documentElement.getAttribute("data-u4-lang") || document.documentElement.lang || "en").toLowerCase();
    if (attr.indexOf("ru") === 0) return "ru";
    if (attr.indexOf("es") === 0) return "es";
    return "en";
  }

  function t(en, es, ru) {
    var l = getLang();
    if (l === "ru") return ru !== undefined ? ru : en;
    if (l === "es") return es !== undefined ? es : en;
    return en;
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function off() { return state.floorDown ? 0 : 0.75; }

  function fmtIn(v) {
    var whole = Math.floor(v + 1e-6);
    var rem = Math.round((v - whole) * 8);
    if (rem === 8) { whole += 1; rem = 0; }
    var map = { 0: "", 1: "-1/8", 2: "-1/4", 3: "-3/8", 4: "-1/2", 5: "-5/8", 6: "-3/4", 7: "-7/8" };
    return whole + (map[rem] || "") + '"';
  }

  function polyStr(pts, fx, fy) {
    return pts.map(function (p) { return fx(p[0]).toFixed(1) + "," + fy(p[1]).toFixed(1); }).join(" ");
  }

  function svgCompass(cx, cy) {
    var nL = t("N", "N", "С");
    var sL = t("S", "S", "Ю");
    var eL = t("E", "E", "В");
    var wL = t("W", "O", "З");
    return '<g transform="translate(' + cx + ',' + cy + ')">' +
      '<circle r="15" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.3"/>' +
      '<polygon points="0,-9.5 3.2,-1.5 0,-3.8 -3.2,-1.5" fill="#DC2626"/>' +
      '<text x="0" y="-10.5" text-anchor="middle" font-size="6.8" font-weight="800" fill="#DC2626">' + nL + '</text>' +
      '<text x="0" y="12.2" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + sL + '</text>' +
      '<text x="10.2" y="2.4" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + eL + '</text>' +
      '<text x="-10.2" y="2.4" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + wL + '</text>' +
    '</g>';
  }

  function datumBannerHtml() {
    var modeTxt = state.floorDown
      ? t("Finished Floor Mode (AFF = 0\" offset)", "Modo Piso Terminado (AFF = 0\")", "Режим чистового пола (AFF = 0\")")
      : t("Bare Subfloor Down — add +3/4\" (+t, confirm on site) to all AFF heights", "Subpiso descubierto — sume +3/4\" (+t, confirmar en obra) a todas las alturas AFF", "Открыт черновой пол — добавляйте +3/4\" (+t, уточнить на месте) ко всем высотам AFF");
    return '<div class="u4h-datum-strip">' +
      '<strong>' + esc(t("Datum:", "Referencia:", "Отметка:")) + '</strong> ' + esc(modeTxt) +
    '</div>';
  }

  /* ── TAB 1: WHOLE-UNIT 1:1 MAP (Expanded viewBox 680x448, Clean Room Names, Interactive Tooltips) ── */
  function renderWholeUnitMapSvg() {
    var S = 1.12;
    var ox = 56, oy = 42;
    function ux(x) { return ox + x * S; }
    function uy(y) { return oy + y * S; }

    function newDot(x, y, cir, tip, fill, stroke) {
      var isSel = state.selectedCircuit === cir;
      return '<g data-cir="' + cir + '" data-box="' + esc(tip) + '" style="cursor:pointer">' +
        '<title>' + esc(tip) + '</title>' +
        '<circle cx="' + ux(x).toFixed(1) + '" cy="' + uy(y).toFixed(1) + '" r="' + (isSel ? "5.6" : "4.3") + '" fill="' + (isSel ? "#F59E0B" : fill) + '" stroke="' + stroke + '" stroke-width="1.6"/>' +
      '</g>';
    }
    function reusedDot(x, y, cir, tip) {
      return '<g data-cir="' + cir + '" data-box="' + esc(tip) + '" style="cursor:pointer">' +
        '<title>' + esc(tip) + '</title>' +
        '<circle cx="' + ux(x).toFixed(1) + '" cy="' + uy(y).toFixed(1) + '" r="4.3" fill="#FFFFFF" stroke="#475569" stroke-width="1.5" stroke-dasharray="2,1.5"/>' +
      '</g>';
    }

    return '<svg viewBox="0 0 680 448" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
      esc(t("True 1:1 Unit 4 Whole-Unit Electrical Map Rev R9", "Mapa Eléctrico 1:1 de Toda la Unidad 4 Rev R9", "План электрики всей квартиры 1:1 Ред. R9")) + '">' +
      '<rect x="0" y="0" width="680" height="448" fill="#F8FAFC" rx="8"/>' +
      '<text x="340" y="23" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' +
        esc(t("UNIT 4 ELECTRICAL MAP (REV R9 · 1:1 SCALE · 14 NEW + 6 OPEN SPARES)",
              "MAPA ELÉCTRICO UNIDAD 4 (REV R9 · ESCALA 1:1 · 14 NUEVOS + 6 RESERVAS)",
              "СХЕМА ЭЛЕКТРИКИ КВАРТИРЫ 4 (РЕД. R9 · 1:1 · 14 ЛИНИЙ + 6 РЕЗЕРВ)")) +
      '</text>' +
      svgCompass(646, 46) +

      // Clean Room Polygons (1:1 true scale)
      '<polygon points="' + polyStr(U4_ROOMS.landing, ux, uy) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1.4" stroke-dasharray="5,3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.kitchen, ux, uy) + '" fill="#FEFCE8" stroke="#B45309" stroke-width="2.0" data-cir="SA-A" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.dining, ux, uy) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="1.8" data-cir="COMMON-R" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, ux, uy) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="1.8" data-cir="COMMON-R" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.hall, ux, uy) + '" fill="#FFFFFF" stroke="#475569" stroke-width="1.6" data-cir="COMMON-R" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bath, ux, uy) + '" fill="#F0FDF4" stroke="#15803D" stroke-width="1.9" data-cir="BATH" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.laundry, ux, uy) + '" fill="#FFF7ED" stroke="#C2410C" stroke-width="1.9" data-cir="LAUN" style="cursor:pointer"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.tempCloset, ux, uy) + '" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, ux, uy) + '" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8" data-cir="COMMON-R" style="cursor:pointer"/>' +

      // Cased openings: Kitchen-to-Hallway (East wall X=147, Y=108..137.5) & Dining-to-Living
      '<line x1="' + ux(147).toFixed(1) + '" y1="' + uy(108.5).toFixed(1) + '" x2="' + ux(147).toFixed(1) + '" y2="' + uy(137.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<line x1="' + ux(147).toFixed(1) + '" y1="' + uy(108.5).toFixed(1) + '" x2="' + ux(147).toFixed(1) + '" y2="' + uy(137.5).toFixed(1) + '" stroke="#475569" stroke-width="1.2" stroke-dasharray="3,2"/>' +
      '<line x1="' + ux(293.7).toFixed(1) + '" y1="' + uy(186).toFixed(1) + '" x2="' + ux(293.7).toFixed(1) + '" y2="' + uy(252.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +

      // 24"x36" Attic Hatch on Common Stair Landing (Strictly HATCH, never D4/D04)
      '<rect x="' + ux(100).toFixed(1) + '" y="' + uy(56).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" rx="2" fill="#E3EEF2" stroke="#1F5F7A" stroke-width="1.8" data-cir="ATTIC-SVC" data-box="Attic Hatch 24×36 (#16 Switch)" style="cursor:pointer"/>' +
      '<text x="' + ux(112).toFixed(1) + '" y="' + uy(76).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1F5F7A">HATCH</text>' +

      // New 20-Space Eaton Subpanel @ X=147, Y=213.75 (faces East into Dining) + 30x36 clear zone
      '<rect x="' + ux(147).toFixed(1) + '" y="' + uy(198.75).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.3" stroke-dasharray="3,2"/>' +
      '<rect x="' + (ux(147) - 3.5).toFixed(1) + '" y="' + uy(203).toFixed(1) + '" width="7" height="' + (22 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + ux(165.5).toFixed(1) + '" y="' + uy(216.5).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#991B1B">PANEL</text>' +

      // Clean Room Names ONLY (Locked Nov 25 rule: zero circuit/wire sublabels inside room polygons!)
      '<text x="' + ux(106.5).toFixed(1) + '" y="' + uy(46).toFixed(1) + '" text-anchor="middle" font-size="6.6" font-weight="800" fill="#9A5B06">' + esc(t("STAIR LANDING", "DESCANSO", "ПЛОЩАДКА")) + '</text>' +
      '<text x="' + ux(88).toFixed(1) + '" y="' + uy(172).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#92400E">' + esc(t("KITCHEN", "COCINA", "КУХНЯ")) + '</text>' +
      '<text x="' + ux(232).toFixed(1) + '" y="' + uy(222).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#075985">' + esc(t("DINING ROOM", "COMEDOR", "СТОЛОВАЯ")) + '</text>' +
      '<text x="' + ux(402).toFixed(1) + '" y="' + uy(222).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#075985">' + esc(t("LIVING ROOM", "SALA", "ГОСТИНАЯ")) + '</text>' +
      '<text x="' + ux(250).toFixed(1) + '" y="' + uy(118).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#334155">' + esc(t("HALLWAY", "PASILLO", "КОРИДОР")) + '</text>' +
      '<text x="' + ux(243).toFixed(1) + '" y="' + uy(46).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#166534">' + esc(t("BATHROOM", "BAÑO", "ВАННАЯ")) + '</text>' +
      '<text x="' + ux(297.2).toFixed(1) + '" y="' + uy(46).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#9A3412">' + esc(t("LAUNDRY", "LAV.", "ПРАЧ.")) + '</text>' +
      '<text x="' + ux(414).toFixed(1) + '" y="' + uy(68).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#3730A3">' + esc(t("BEDROOM", "RECÁMARA", "СПАЛЬНЯ")) + '</text>' +

      // Visual 1:1 Device Markers — Solid = New Subpanel Circuits (with hover/tap box & # circuit labels!)
      // Kitchen (#1–#9)
      newDot(31.5, 165.25, "SA-C", "West 1 (#3 · 20A GFCI @ 44\" AFF)", "#FEF08A", "#92400E") +
      newDot(31.5, 117.25, "SA-C", "West 2 (#3 · Plain TR LOAD @ 44\" AFF)", "#FEF08A", "#92400E") +
      newDot(31.5, 141.0,  "HD",   "Range RG-1 (#7 · 3\" AFF) / Hood HD-1 (#8 · 83\"–86\" AFF)", "#FEE2E2", "#DC2626") +
      newDot(147,  224.25, "SA-A", "East 1 (#1 · 20A GFCI @ 44\" AFF)", "#FEF08A", "#92400E") +
      newDot(147,  189.25, "SA-A", "East 2 (#1 · Plain TR LOAD @ 44\" AFF)", "#FEF08A", "#92400E") +
      newDot(147,  166.25, "REF",  "Fridge REF-1 (#4 · 15A Recessed Duplex / 20A 5-20R @ 15\" AFF)", "#FEF08A", "#92400E") +
      newDot(123,  234.25, "SA-B", "South 1 (#2 · 20A GFCI @ 44\" AFF)", "#FEF08A", "#92400E") +
      newDot(85,   234.25, "SA-B", "South 2 (#2 · Plain TR LOAD @ 44\" AFF · verify CL)", "#FEF08A", "#92400E") +
      newDot(71,   234.25, "DW",   "Under-Sink 2-Gang (#5 DW 20A GFCI / #6 GD 15A GFCI @ 14\" AFF)", "#DBEAFE", "#1D4ED8") +
      newDot(141.0,108.0,  "LT",   "Entry 3-Switch (#9 · 6\" W of NE @ 48\" AFF)", "#FEF3C7", "#A15206") +
      // Bathroom (#13) & Laundry (#14)
      newDot(207,  58,     "BATH", "Bath Vanity V1 (#13 · 20A LINE GFCI @ 48\" AFF)", "#DCFCE7", "#15803D") +
      newDot(279,  60,     "BATH", "Bath Toilet T1 (#13 · 20A LINE GFCI @ 12\"–13\" AFF · pre-tile leg)", "#DCFCE7", "#15803D") +
      newDot(243,  22,     "BATH", "Bath Damp/Wet Light & Humidity Fan (#13)", "#DCFCE7", "#15803D") +
      newDot(315.4,52,     "LAUN", "Laundry LG WashTower (#14 · Plain TR Duplex East @ 38\" AFF)", "#FFEDD5", "#C2410C") +
      // Common-Room New #10 Drops (D2, D3, L2, L5, H1 @ 18" AFF; B1–B5 @ 11-1/2" AFF)
      newDot(265,  88,     "COMMON-R", "Hall H1 (#10 · Plain White TR @ 18\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(212,  142,    "COMMON-R", "Dining D2 (#10 · Plain White TR @ 18\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(258,  297.75, "COMMON-R", "Dining D3 (#10 · Plain White TR @ 18\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(365,  142,    "COMMON-R", "Living L2 (#10 · Plain White TR @ 18\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(435,  297.75, "COMMON-R", "Living L5 (#10 · Plain White TR @ 18\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(370,  0,      "COMMON-R", "Bedroom B1 (#10 · Plain Black TR @ 11-1/2\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(426,  0,      "COMMON-R", "Bedroom B2 (#10 · Plain Black TR @ 11-1/2\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(474,  65,     "COMMON-R", "Bedroom B3 (#10 · Plain Black TR @ 11-1/2\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      newDot(415,  136,    "COMMON-R", "Bedroom B4–B5 (#10 · Plain Black TR @ 11-1/2\" AFF · HOLD ENT)", "#DBEAFE", "#0284C7") +
      // Reused Existing Panel Outlets & Ceiling Lights (0 Subpanel Spaces!)
      reusedDot(182, 142,    "SPARE-12", "Dining D1 (Reused on Existing Panel · 0 subpanel spaces)") +
      reusedDot(190, 297.75, "SPARE-12", "Dining D4 (Reused on Existing Panel · 0 subpanel spaces)") +
      reusedDot(322, 142,    "SPARE-12", "Living L1 (Reused on Existing Panel · 0 subpanel spaces)") +
      reusedDot(345, 297.75, "SPARE-12", "Living L3 (Reused on Existing Panel · 0 subpanel spaces)") +
      reusedDot(508, 218,    "SPARE-12", "Living L4 (Reused on Existing Panel · 0 subpanel spaces)") +
      reusedDot(228, 190,    "SPARE-12", "Dining Ceiling Light (Reused on Existing Panel · 0 spaces)") +
      reusedDot(402, 190,    "SPARE-12", "Living Ceiling Light (Reused on Existing Panel · 0 spaces)") +
      reusedDot(414, 42,     "SPARE-12", "Bedroom Ceiling Light (Reused on Existing Panel · 0 spaces)") +
      reusedDot(185, 102,    "SPARE-12", "Hallway Light W (Reused on Existing Panel · 0 spaces)") +
      reusedDot(315, 102,    "SPARE-12", "Hallway Light E (Reused on Existing Panel · 0 spaces)") +

      // Unclipped 1-Line Bottom Legend inside expanded 448px viewBox
      '<rect x="18" y="402" width="644" height="32" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>' +
      '<circle cx="42" cy="418" r="4.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.5"/>' +
      '<text x="52" y="421" font-size="7.6" font-weight="700" fill="#0F2537">' +
        esc(t("● Solid = New Subpanel Circuit (#1–#10, #13–#16) · Tap any dot for box & circuit",
              "● Sólido = Circuito Nuevo (#1–#10, #13–#16) · Toca un punto para ver caja",
              "● Сплошной = Новая линия щита (#1–#10, #13–#16) · Нажмите для деталей")) +
      '</text>' +
      '<circle cx="412" cy="418" r="4.5" fill="#FFFFFF" stroke="#475569" stroke-width="1.5" stroke-dasharray="2,1.5"/>' +
      '<text x="422" y="421" font-size="7.6" font-weight="700" fill="#334155">' +
        esc(t("◌ Dashed = Reused on Existing Panel (0 spaces)",
              "◌ Punteado = Tablero Existente (0 espacios)",
              "◌ Пунктир = На существующем щите (0 мест)")) +
      '</text>' +
    '</svg>';
  }

  /* ── KITCHEN 1:1 FLOOR PLAN ZOOM (Used in Tab 1 Zoom & Tab 2 Room 1) ── */
  function renderKitchenPlanSvg() {
    var S = 2.45;
    var ox = 72, oy = 48 - 108 * S;
    function kx(x) { return ox + x * S; }
    function ky(y) { return oy + y * S; }
    var cH = fmtIn(state.counterH + off());
    var pts = U4_ROOMS.kitchen.map(function (p) { return kx(p[0]).toFixed(1) + "," + ky(p[1]).toFixed(1); }).join(" ");
    function bFill(id, def) { return state.selectedCircuit === id ? "#F59E0B" : def; }

    return '<svg viewBox="0 0 640 436" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
      esc(t("True 1:1 Unit 4 Kitchen Electrical Floor Plan Rev R9", "Plano 1:1 Eléctrico de Cocina Rev R9", "План электрики кухни 1:1 Ред. R9")) + '">' +
      '<rect x="0" y="0" width="640" height="436" fill="#F8FAFC" rx="8"/>' +
      '<text x="320" y="22" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' +
        esc(t("KITCHEN 1:1 FLOOR PLAN (REV R9 · #1–#9) · COUNTERS @ " + cH,
              "PLANO 1:1 COCINA (REV R9 · #1–#9) · CUBIERTAS @ " + cH,
              "ПЛАН КУХНИ 1:1 (РЕД. R9 · #1–#9) · ФАРТУК @ " + cH)) +
      '</text>' +
      svgCompass(604, 44) +

      '<polygon points="' + pts + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="2.4"/>' +

      // East Hallway Opening (29-1/2" @ 96-1/2"–126" N) & South Rear Door + Window
      '<line x1="' + kx(147).toFixed(1) + '" y1="' + ky(108).toFixed(1) + '" x2="' + kx(147).toFixed(1) + '" y2="' + ky(137.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="5.5"/>' +
      '<line x1="' + kx(147).toFixed(1) + '" y1="' + ky(108).toFixed(1) + '" x2="' + kx(147).toFixed(1) + '" y2="' + ky(137.5).toFixed(1) + '" stroke="#15539E" stroke-width="1.5" stroke-dasharray="4,3"/>' +
      '<text x="' + (kx(147) + 10).toFixed(1) + '" y="' + ky(123.5).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#15539E">' + esc(t("HALL 29-1/2\"", "PASILLO 29-1/2\"", "ПРОЁМ 29-1/2\"")) + '</text>' +
      '<line x1="' + kx(4.75).toFixed(1) + '" y1="' + ky(234.25).toFixed(1) + '" x2="' + kx(30.625).toFixed(1) + '" y2="' + ky(234.25).toFixed(1) + '" stroke="#B45309" stroke-width="3.2" stroke-dasharray="4,2"/>' +
      '<text x="' + kx(17.5).toFixed(1) + '" y="' + (ky(234.25) + 14).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="700" fill="#92400E">' + esc(t("REAR DOOR", "PTA TRAS.", "ЗАДН. ДВ.")) + '</text>' +

      // West Range Wall (18" + 30" Viking + 18")
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(108).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18.25 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(126.25).toFixed(1) + '" width="' + (26 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.5"/>' +
      '<text x="' + kx(44.5).toFixed(1) + '" y="' + ky(143).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#9A3412">VIKING 30"</text>' +
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(156.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +

      // SE 36" Diagonal Corner + 18" East Drawer + 28" Haier Fridge
      '<polygon points="' + kx(147).toFixed(1) + ',' + ky(234.25).toFixed(1) + ' ' + kx(111).toFixed(1) + ',' + ky(234.25).toFixed(1) + ' ' + kx(111).toFixed(1) + ',' + ky(210.25).toFixed(1) + ' ' + kx(123).toFixed(1) + ',' + ky(198.25).toFixed(1) + ' ' + kx(147).toFixed(1) + ',' + ky(198.25).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B" stroke-width="1.3"/>' +
      '<text x="' + kx(132).toFixed(1) + '" y="' + ky(220).toFixed(1) + '" text-anchor="middle" font-size="7" font-weight="800" fill="#334155">36" DIAG</text>' +
      '<rect x="' + kx(123).toFixed(1) + '" y="' + ky(180.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<rect x="' + kx(119).toFixed(1) + '" y="' + ky(152.25).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (28 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569" stroke-width="1.5"/>' +
      '<text x="' + kx(133).toFixed(1) + '" y="' + ky(168).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1E293B">FRIDGE 28"</text>' +

      // South Run: 12" Trash + 24" DW + 30" Sink + 6" End
      '<rect x="' + kx(99).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (12 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<text x="' + kx(105).toFixed(1) + '" y="' + ky(224).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="700" fill="#475569">12"</text>' +
      '<rect x="' + kx(75).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.4"/>' +
      '<text x="' + kx(87).toFixed(1) + '" y="' + ky(224).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#0369A1">DW 24"</text>' +
      '<rect x="' + kx(45).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>' +
      '<text x="' + kx(60).toFixed(1) + '" y="' + ky(224).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1E40AF">SINK 30"</text>' +

      // Panel + Back-Exclusion Zone
      '<rect x="' + (kx(147) + 4).toFixed(1) + '" y="' + ky(198.75).toFixed(1) + '" width="' + (34 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" rx="4" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,2"/>' +
      '<rect x="' + (kx(147) - 3).toFixed(1) + '" y="' + ky(206.75).toFixed(1) + '" width="8" height="' + (14.5 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + (kx(147) + 45).toFixed(1) + '" y="' + ky(211).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#991B1B">PANEL (20-Sp)</text>' +
      '<text x="' + (kx(147) + 45).toFixed(1) + '" y="' + ky(221).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="700" fill="#B91C1C">' + esc(t("Dining Side · 30×36\"", "Lado Comedor · 30×36\"", "Столовая · 30×36\"")) + '</text>' +

      // Labeled Kitchen Electrical Boxes (#1–#9)
      '<g data-cir="SA-C" data-box="West 1 & 2 (#3 · 20A GFCI -> LOAD)" style="cursor:pointer">' +
        '<circle cx="' + kx(31.5).toFixed(1) + '" cy="' + ky(165.25).toFixed(1) + '" r="6.8" fill="' + bFill("SA-C", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(165.25) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#0F2537">W1 GFCI (#3)</text>' +
        '<circle cx="' + kx(31.5).toFixed(1) + '" cy="' + ky(117.25).toFixed(1) + '" r="6.8" fill="' + bFill("SA-C", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(117.25) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#0F2537">W2 LOAD (#3)</text>' +
      '</g>' +
      '<g data-cir="HD" data-box="RG-1 (#7 · 3\" AFF) / HD-1 (#8 · 83\"–86\" AFF)" style="cursor:pointer">' +
        '<rect x="' + (kx(31.5) - 5).toFixed(1) + '" y="' + (ky(140) - 6).toFixed(1) + '" width="10" height="12" rx="2" fill="' + bFill("HD", "#FEE2E2") + '" stroke="#DC2626" stroke-width="1.6"/>' +
        '<text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(141) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#991B1B">RG #7 / HD #8</text>' +
      '</g>' +
      '<g data-cir="SA-A" data-box="East 1 & 2 (#1 · 20A GFCI -> LOAD)" style="cursor:pointer">' +
        '<circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(224.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-A", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(231) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">E1 GFCI 10" (#1)</text>' +
        '<circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(189.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-A", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(189.25) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">E2 LOAD 45" (#1)</text>' +
      '</g>' +
      '<g data-cir="REF" data-box="Fridge REF-1 (#4 · 15A Recessed Duplex / 20A 5-20R)" style="cursor:pointer">' +
        '<circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(166.25).toFixed(1) + '" r="6.5" fill="' + bFill("REF", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(166.25) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">REF-1 68" (#4)</text>' +
      '</g>' +
      '<g data-cir="SA-B" data-box="South 1 & 2 (#2 · 20A GFCI -> LOAD)" style="cursor:pointer">' +
        '<circle cx="' + kx(123).toFixed(1) + '" cy="' + ky(234.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-B", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + kx(123).toFixed(1) + '" y="' + (ky(234.25) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#0F2537">S1 24" (#2)</text>' +
        '<circle cx="' + kx(85).toFixed(1) + '" cy="' + ky(234.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-B", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/>' +
        '<text x="' + kx(92).toFixed(1) + '" y="' + (ky(234.25) + 32).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#0F2537">S2 62"* (#2)</text>' +
      '</g>' +
      '<g data-cir="DW" data-box="Under-Sink 2-Gang (#5 DW / #6 GD @ 14\" AFF)" style="cursor:pointer">' +
        '<rect x="' + (kx(71) - 7).toFixed(1) + '" y="' + (ky(234.25) - 9).toFixed(1) + '" width="14" height="9" rx="2" fill="' + bFill("DW", "#DBEAFE") + '" stroke="#1D4ED8" stroke-width="1.6"/>' +
        '<text x="' + kx(58).toFixed(1) + '" y="' + (ky(234.25) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#1D4ED8">DW+GD 76"* (#5/#6)</text>' +
      '</g>' +
      '<g data-cir="LT" data-box="Entry 3-Switch (#9 · 6\" W of NE @ 48\" AFF)" style="cursor:pointer">' +
        '<rect x="' + (kx(141) - 8).toFixed(1) + '" y="' + (ky(108) - 4).toFixed(1) + '" width="16" height="8" rx="2" fill="' + bFill("LT", "#FEE2E2") + '" stroke="#DC2626" stroke-width="1.5"/>' +
        '<text x="' + kx(136).toFixed(1) + '" y="' + (ky(108) - 8).toFixed(1) + '" text-anchor="end" font-size="7.5" font-weight="800" fill="#991B1B">3-SW 6" W (#9)</text>' +
        '<circle cx="' + kx(89).toFixed(1) + '" cy="' + ky(159).toFixed(1) + '" r="8" fill="#FEF3C7" stroke="#A15206" stroke-width="1.6"/>' +
        '<text x="' + kx(89).toFixed(1) + '" y="' + (ky(159) + 3).toFixed(1) + '" text-anchor="middle" font-size="7" font-weight="800" fill="#92400E">L1</text>' +
        '<circle cx="' + kx(72).toFixed(1) + '" cy="' + ky(201).toFixed(1) + '" r="5.5" fill="#FEF3C7" stroke="#A15206" stroke-width="1.4"/>' +
        '<circle cx="' + kx(48).toFixed(1) + '" cy="' + ky(201).toFixed(1) + '" r="5.5" fill="#FEF3C7" stroke="#A15206" stroke-width="1.4"/>' +
      '</g>' +

      '<text x="320" y="420" text-anchor="middle" font-size="7.8" font-weight="700" fill="#475569">' +
        esc(t("*Verify South window CL (87\" vs 90\" W) before fastening S2 & DW/GD · Zero screws 53\"–77\" AFF behind Panel",
              "*Verificar eje ventana Sur (87\" vs 90\" O) antes de fijar S2 y DW/GD · Cero tornillos 53\"–77\" AFF tras Panel",
              "*Сверить ось южного окна (87\" и 90\" З) до крепежа S2 и DW/GD · Без саморезов 53\"–77\" за щитком")) +
      '</text>' +
    '</svg>';
  }

  /* ── TAB 2 ROOM 1: 4 COUPLED KITCHEN WALL ELEVATIONS (SAME 1:1 PX/IN SCALE = 2.0) ── */
  function renderKitchen4WallElevations() {
    var S = 2.0; // uniform scaleX === scaleY across all 4 walls
    var ceil = 121.5;
    var baseY = 258; // floor line y
    function ey(aff) { return baseY - aff * S; }
    var cH = state.counterH;
    var cHLbl = fmtIn(cH + off());

    // 1. East Wall (126-1/4" S -> N)
    var oxE = 24;
    function exE(s) { return oxE + s * S; }
    var eastSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("EAST WALL (126-1/4\") · ← S | N →", "MURO ESTE (126-1/4\") · ← S | N →", "ВОСТОЧНАЯ СТЕНА (126-1/4\") · ← Ю | С →")) + '</text>' +
      '<rect x="' + exE(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (126.25 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      // Base cabinets: 36" corner + 18" drawer + 28" Haier fridge (70" H) + 29-1/2" Hall opening (79" H)
      '<rect x="' + exE(0) + '" y="' + ey(36).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B"/>' +
      '<rect x="' + exE(36) + '" y="' + ey(36).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      '<rect x="' + exE(54) + '" y="' + ey(70).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (70 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569" stroke-width="1.3"/>' +
      '<text x="' + exE(68).toFixed(1) + '" y="' + ey(48).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#1E293B">FRIDGE 28"</text>' +
      '<rect x="' + exE(96.5) + '" y="' + ey(79).toFixed(1) + '" width="' + (29.5 * S).toFixed(1) + '" height="' + (79 * S).toFixed(1) + '" fill="#EFF6FF" stroke="#1D4ED8" stroke-dasharray="4,2"/>' +
      '<text x="' + exE(111.25).toFixed(1) + '" y="' + ey(44).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1D4ED8">HALL 29.5"</text>' +
      // Red hatched NO SCREWS Panel-back exclusion zone (13"–27.5" N, 53"–77" AFF)
      '<rect x="' + exE(13) + '" y="' + ey(77).toFixed(1) + '" width="' + (14.5 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4" stroke-dasharray="3,2"/>' +
      '<text x="' + exE(20.25).toFixed(1) + '" y="' + ey(65).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#991B1B">NO SCREWS</text>' +
      '<text x="' + exE(20.25).toFixed(1) + '" y="' + ey(58).toFixed(1) + '" text-anchor="middle" font-size="5.8" font-weight="700" fill="#991B1B">53"–77"</text>' +
      // Outlets: E1 (10", 44"), E2 (45", 44"), REF-1 (68", 15")
      '<rect x="' + (exE(10) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exE(10).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">E1 #1</text>' +
      '<rect x="' + (exE(45) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exE(45).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">E2 #1</text>' +
      '<rect x="' + (exE(68) - 4).toFixed(1) + '" y="' + (ey(15) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>' +
      '<text x="' + exE(68).toFixed(1) + '" y="' + (ey(15) + 15).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1D4ED8">REF-1 #4 (15")</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">E1 GFCI 10" · E2 LOAD 45" @ ' + esc(cHLbl) + ' · REF-1 68" @ ' + esc(fmtIn(15 + off())) + '</text>' +
    '</svg>';

    // 2. South Wall (147" E -> W)
    var oxS = 13;
    function exS(w) { return oxS + w * S; }
    var southSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("SOUTH SINK WALL (147\") · ← E | W →", "MURO SUR TARJA (147\") · ← E | O →", "ЮЖНАЯ СТЕНА МОЙКИ (147\") · ← В | З →")) + '</text>' +
      '<rect x="' + exS(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (147 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      // 36" corner + 12" trash + 24" DW + 30" sink + 6" end + Rear Door
      '<rect x="' + exS(0) + '" y="' + ey(36).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B"/>' +
      '<rect x="' + exS(36) + '" y="' + ey(36).toFixed(1) + '" width="' + (12 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      '<rect x="' + exS(48) + '" y="' + ey(36).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7"/>' +
      '<text x="' + exS(60).toFixed(1) + '" y="' + ey(18).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#0369A1">DW 24"</text>' +
      '<rect x="' + exS(72) + '" y="' + ey(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#DBEAFE" stroke="#1D4ED8"/>' +
      '<text x="' + exS(87).toFixed(1) + '" y="' + ey(24).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#1E40AF">SINK 30"</text>' +
      '<rect x="' + exS(116) + '" y="' + ey(82).toFixed(1) + '" width="' + (26 * S).toFixed(1) + '" height="' + (82 * S).toFixed(1) + '" fill="#FEF3C7" stroke="#B45309" stroke-dasharray="4,2"/>' +
      '<text x="' + exS(129).toFixed(1) + '" y="' + ey(44).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#92400E">DOOR</text>' +
      // Sealed Flush Pie-Safe (26"–59" W, 43"–80" AFF) & Window over Sink
      '<rect x="' + exS(26) + '" y="' + ey(80).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (37 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8" stroke-dasharray="3,2"/>' +
      '<text x="' + exS(42.5).toFixed(1) + '" y="' + ey(62).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="700" fill="#64748B">SEALED PIE-SAFE</text>' +
      '<rect x="' + exS(71) + '" y="' + ey(96).toFixed(1) + '" width="' + (34 * S).toFixed(1) + '" height="' + (52 * S).toFixed(1) + '" fill="#EFF6FF" stroke="#3B82F6"/>' +
      '<text x="' + exS(88).toFixed(1) + '" y="' + ey(70).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="700" fill="#1D4ED8">WIN (87"/90"*)</text>' +
      // Outlets: S1 (24", 44"), S2 (62"*, 44"), Under-Sink 2-Gang (76"*, 14"), Air Button (90"*, 36")
      '<rect x="' + (exS(24) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exS(24).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">S1 #2</text>' +
      '<rect x="' + (exS(62) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exS(62).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">S2* #2</text>' +
      '<rect x="' + (exS(76) - 6).toFixed(1) + '" y="' + (ey(14) - 5).toFixed(1) + '" width="12" height="10" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>' +
      '<text x="' + exS(84).toFixed(1) + '" y="' + (ey(14) + 14).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="800" fill="#1D4ED8">#5/#6 (14")</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">S1 24" · S2* 62" @ ' + esc(cHLbl) + ' · 2-Gang #5/#6 @ 76"* (' + esc(fmtIn(14 + off())) + ')</text>' +
    '</svg>';

    // 3. West Range Wall (66-1/4" S -> N, same S=2.0!)
    var oxW = 94;
    function exW(n) { return oxW + n * S; }
    var westSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("WEST RANGE WALL (66-1/4\") · ← S | N →", "MURO OESTE ESTUFA (66-1/4\") · ← S | N →", "ЗАПАДНАЯ СТЕНА ПЛИТЫ (66-1/4\") · ← Ю | С →")) + '</text>' +
      '<rect x="' + exW(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (66.25 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      // 18" base + 30" Viking Range + 18" base
      '<rect x="' + exW(0) + '" y="' + ey(36).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      '<rect x="' + exW(18) + '" y="' + ey(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.4"/>' +
      '<text x="' + exW(33).toFixed(1) + '" y="' + ey(20).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#9A3412">VIKING 30"</text>' +
      '<rect x="' + exW(48) + '" y="' + ey(36).toFixed(1) + '" width="' + (18.25 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      // Zephyr 30" Hood + 8-5/8" Shroud
      '<rect x="' + exW(18) + '" y="' + ey(74).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (6 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569"/>' +
      '<rect x="' + exW(28.7) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (8.6 * S).toFixed(1) + '" height="' + ((ceil - 74) * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B" stroke-dasharray="3,2"/>' +
      // Boxes: W1 (9", 44"), W2 (57", 44"), RG-1 (33", 3"), HD-1 (35.25", 84.5")
      '<rect x="' + (exW(9) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exW(9).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">W1 #3</text>' +
      '<rect x="' + (exW(57) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/>' +
      '<text x="' + exW(57).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">W2 #3</text>' +
      '<rect x="' + (exW(33) - 4).toFixed(1) + '" y="' + (ey(3) - 5).toFixed(1) + '" width="8" height="8" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>' +
      '<text x="' + (exW(33) + 38).toFixed(1) + '" y="' + (ey(3) + 2).toFixed(1) + '" font-size="6.4" font-weight="800" fill="#1D4ED8">RG-1 #7 (3")</text>' +
      '<rect x="' + (exW(35.25) - 3.5).toFixed(1) + '" y="' + (ey(84.5) - 5).toFixed(1) + '" width="7" height="10" rx="1.5" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4"/>' +
      '<text x="' + (exW(35.25) + 46).toFixed(1) + '" y="' + (ey(84.5) + 2).toFixed(1) + '" font-size="6.4" font-weight="800" fill="#991B1B">HD-1 #8 (83"–86")</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">W1/W2 ~1" rings @ ' + esc(cHLbl) + ' · RG-1 @ ' + esc(fmtIn(3 + off())) + ' · HD-1 flush 1-gang</text>' +
    '</svg>';

    // 4. North Entry Wall (115-1/2" W -> E, same S=2.0!)
    var oxN = 44;
    function exN(e) { return oxN + e * S; }
    var northSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("NORTH WALL (115-1/2\") · ← W | E →", "MURO NORTE (115-1/2\") · ← O | E →", "СЕВЕРНАЯ СТЕНА (115-1/2\") · ← З | В →")) + '</text>' +
      '<rect x="' + exN(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (115.5 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      // Intact 103" picture rail + 9-1/2" historic baseboard
      '<line x1="' + exN(0) + '" y1="' + ey(103).toFixed(1) + '" x2="' + exN(115.5).toFixed(1) + '" y2="' + ey(103).toFixed(1) + '" stroke="#9A5B06" stroke-width="1.4" stroke-dasharray="4,2"/>' +
      '<text x="' + exN(50).toFixed(1) + '" y="' + (ey(103) - 5).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="700" fill="#9A5B06">103" PICTURE RAIL (KEEP)</text>' +
      '<rect x="' + exN(0) + '" y="' + ey(9.5).toFixed(1) + '" width="' + (115.5 * S).toFixed(1) + '" height="' + (9.5 * S).toFixed(1) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1"/>' +
      '<text x="' + exN(58).toFixed(1) + '" y="' + ey(3.5).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="700" fill="#9A5B06">9-1/2" BASEBOARD (KEEP)</text>' +
      // Entry 3-Switch @ 6" W of NE corner (X=109.5" from W), 48" AFF
      '<rect x="' + (exN(109.5) - 6).toFixed(1) + '" y="' + (ey(48) - 6).toFixed(1) + '" width="12" height="12" rx="2" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>' +
      '<text x="' + (exN(109.5) - 10).toFixed(1) + '" y="' + (ey(48) + 2).toFixed(1) + '" text-anchor="end" font-size="7" font-weight="800" fill="#991B1B">3-SW #9 (6" W of NE · ' + esc(fmtIn(48 + off())) + ')</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">Solid partition to Landing · Entry 3-Switch #9 @ ' + esc(fmtIn(48 + off())) + '</text>' +
    '</svg>';

    return '<div class="u4h-room-elev-grid">' +
      '<div class="u4h-room-elev-card">' + eastSvg + '<div class="u4h-room-elev-cap">' + esc(t("East Wall — #1 Counter, #4 Fridge & Panel Back Zone", "Muro Este — #1 Cubierta, #4 Refri y Reverso Tablero", "Восток — #1 Фартук, #4 Холодильник и тыл щита")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + southSvg + '<div class="u4h-room-elev-cap">' + esc(t("South Wall — #2 Counter & #5/#6 Under-Sink 2-Gang", "Muro Sur — #2 Cubierta y #5/#6 Caja Doble Bajo Tarja", "Юг — #2 Фартук и #5/#6 Двойная коробка под мойкой")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + westSvg + '<div class="u4h-room-elev-cap">' + esc(t("West Range Wall — #3 Counter, #7 Range & #8 Hood", "Muro Oeste Estufa — #3 Cubierta, #7 Estufa y #8 Campana", "Запад — #3 Фартук, #7 Плита и #8 Вытяжка")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + northSvg + '<div class="u4h-room-elev-cap">' + esc(t("North Entry Wall — #9 Entry 3-Switch & Historic Trim", "Muro Norte — #9 3-Apagadores y Moldura Original", "Север — #9 3-выключатель и исторические молдинги")) + '</div></div>' +
    '</div>';
  }

  /* ── TAB 2 ROOM 2–6: TRUE-SCALE 1:1 ROOM SVG DIAGRAMS ── */
  function renderLivingDiningSvg() {
    var S = 1.48;
    var ox = 54 - 147 * S, oy = 46 - 142 * S;
    function lx(x) { return ox + x * S; }
    function ly(y) { return oy + y * S; }
    return '<svg viewBox="0 0 640 316" width="100%" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="640" height="316" fill="#F8FAFC" rx="8"/>' +
      '<text x="320" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' +
        esc(t("LIVING & DINING (1:1 SCALE) · #10 NEW DROPS vs EXISTING PANEL",
              "SALA Y COMEDOR (1:1) · #10 BAJADAS NUEVAS vs TABLERO EXISTENTE",
              "ГОСТИНАЯ И СТОЛОВАЯ (1:1) · #10 НОВЫЕ ЛИНИИ vs СТАРЫЙ ЩИТ")) +
      '</text>' +
      svgCompass(606, 42) +
      '<polygon points="' + polyStr(U4_ROOMS.dining, lx, ly) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, lx, ly) + '" fill="#FFFFFF" stroke="#0369A1" stroke-width="2"/>' +
      // Pocket door ~33" no-box cavities (D03/L02)
      '<rect x="' + (lx(293.7) - 5).toFixed(1) + '" y="' + ly(146).toFixed(1) + '" width="10" height="' + (34 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<rect x="' + (lx(293.7) - 5).toFixed(1) + '" y="' + ly(256).toFixed(1) + '" width="10" height="' + (34 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<text x="' + lx(293.7).toFixed(1) + '" y="' + ly(222).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#991B1B">~33" POCKET</text>' +
      // Subpanel @ X=147, Y=213.75 + 30x36 clear working zone
      '<rect x="' + lx(147).toFixed(1) + '" y="' + ly(198.75).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<rect x="' + (lx(147) - 4).toFixed(1) + '" y="' + ly(203).toFixed(1) + '" width="8" height="' + (22 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + lx(165).toFixed(1) + '" y="' + ly(216).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#991B1B">PANEL</text>' +
      '<text x="' + lx(165).toFixed(1) + '" y="' + ly(226).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="700" fill="#991B1B">30"×36" CLR</text>' +
      // Room Names
      '<text x="' + lx(228).toFixed(1) + '" y="' + ly(220).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#075985">' + esc(t("DINING ROOM", "COMEDOR", "СТОЛОВАЯ")) + '</text>' +
      '<text x="' + lx(400).toFixed(1) + '" y="' + ly(220).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#075985">' + esc(t("LIVING ROOM", "SALA", "ГОСТИНАЯ")) + '</text>' +
      // Solid New #10 Drops (D2, D3, L2, L5 @ 18" AFF)
      '<circle cx="' + lx(216).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(216).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">D2 #10</text>' +
      '<circle cx="' + lx(256).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(256).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">D3 #10</text>' +
      '<circle cx="' + lx(368).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(368).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">L2 #10</text>' +
      '<circle cx="' + lx(432).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(432).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">L5 #10</text>' +
      // Dashed Reused Existing Panel Outlets (D1, D4, L1, L3, L4) & Lights
      '<circle cx="' + lx(176).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="5" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/><text x="' + lx(176).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.8" fill="#475569">D1 (Ex)</text>' +
      '<circle cx="' + lx(196).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="5" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/><text x="' + lx(196).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="6.8" fill="#475569">D4 (Ex)</text>' +
      '<circle cx="' + lx(322).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="5" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/><text x="' + lx(322).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.8" fill="#475569">L1 (Ex)</text>' +
      '<circle cx="' + lx(345).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="5" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/><text x="' + lx(345).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="6.8" fill="#475569">L3 (Ex)</text>' +
      '<circle cx="' + lx(508).toFixed(1) + '" cy="' + ly(218).toFixed(1) + '" r="5" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/><text x="' + (lx(508) - 10).toFixed(1) + '" y="' + (ly(218) + 3).toFixed(1) + '" text-anchor="end" font-size="6.8" fill="#475569">L4 (Ex)</text>' +
      '<circle cx="' + lx(228).toFixed(1) + '" cy="' + ly(194).toFixed(1) + '" r="6" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/>' +
      '<circle cx="' + lx(400).toFixed(1) + '" cy="' + ly(194).toFixed(1) + '" r="6" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/>' +
      '<text x="320" y="306" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">' +
        esc(t("New #10 Plain White TR @ " + fmtIn(18 + off()) + " (HOLD empty-ENT) · Zero Panel-wall outlet · Reused D1/D4/L1/L3/L4 & lights stay on Existing Panel",
              "#10 Nuevos @ " + fmtIn(18 + off()) + " (PAUSA ENT) · Sin contacto en muro Panel · Existentes siguen en Panel Existente",
              "Новые #10 @ " + fmtIn(18 + off()) + " (ПАУЗА ENT) · Без розеток на стене щита · Старые остаются на существующем щите")) +
      '</text>' +
    '</svg>';
  }

  function renderBathroomSvg() {
    var S = 2.6; // 72.125" x 82.125" -> 187.5 x 213.5 px
    var ox = 186, oy = 46;
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    return '<svg viewBox="0 0 560 326" width="100%" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="560" height="326" fill="#F8FAFC" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' +
        esc(t("BATHROOM 1:1 PLAN (72-1/8\" × 82-1/8\") · #13 ALL-IN-ONE (100% 12/2)",
              "BAÑO 1:1 (72-1/8\" × 82-1/8\") · #13 TODO-EN-UNO (100% 12/2)",
              "ВАННАЯ 1:1 (72-1/8\" × 82-1/8\") · #13 (100% 12/2)")) +
      '</text>' +
      svgCompass(524, 42) +
      '<rect x="' + bx(0) + '" y="' + by(0) + '" width="' + (72.125 * S).toFixed(1) + '" height="' + (82.125 * S).toFixed(1) + '" fill="#F0FDF4" stroke="#15803D" stroke-width="2.2"/>' +
      // Tub along North wall (72" x 32")
      '<rect x="' + bx(0) + '" y="' + by(0) + '" width="' + (72.125 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.5"/>' +
      '<text x="' + bx(36).toFixed(1) + '" y="' + by(18).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0369A1">TUB / SHOWER</text>' +
      // Damp/Wet Light & Humidity Fan
      '<circle cx="' + bx(36).toFixed(1) + '" cy="' + by(26).toFixed(1) + '" r="6" fill="#FEF3C7" stroke="#A15206" stroke-width="1.5"/>' +
      '<circle cx="' + bx(36).toFixed(1) + '" cy="' + by(52).toFixed(1) + '" r="8" fill="#DCFCE7" stroke="#15803D" stroke-width="1.5"/>' +
      '<text x="' + bx(36).toFixed(1) + '" y="' + by(54.5).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#166534">FAN</text>' +
      // West Wall Vanity V1 (48" AFF LINE GFCI + 2x Sconces)
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(56).toFixed(1) + '" r="6.5" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/>' +
      '<text x="' + (bx(0) - 10).toFixed(1) + '" y="' + (by(54)).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#166534">V1 20A LINE GFCI</text>' +
      '<text x="' + (bx(0) - 10).toFixed(1) + '" y="' + (by(59)).toFixed(1) + '" text-anchor="end" font-size="6.8" fill="#475569">@ ' + esc(fmtIn(48 + off())) + ' + 2× Sconces</text>' +
      // East Wall Toilet T1 (12"–13" AFF LINE GFCI, separate pre-tile 12/2 leg)
      '<circle cx="' + bx(72.125).toFixed(1) + '" cy="' + by(56).toFixed(1) + '" r="6.5" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/>' +
      '<text x="' + (bx(72.125) + 10).toFixed(1) + '" y="' + (by(54)).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#166534">T1 20A LINE GFCI</text>' +
      '<text x="' + (bx(72.125) + 10).toFixed(1) + '" y="' + (by(59)).toFixed(1) + '" font-size="6.8" fill="#475569">@ ' + esc(fmtIn(12.5 + off())) + ' (sep. pre-tile #19 leg)</text>' +
      // South Wall 28" Outward-Swing Hallway Door + Solid Jamb 2-Gang Switches
      '<line x1="' + bx(22).toFixed(1) + '" y1="' + by(82.125).toFixed(1) + '" x2="' + bx(50).toFixed(1) + '" y2="' + by(82.125).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<line x1="' + bx(22).toFixed(1) + '" y1="' + by(82.125).toFixed(1) + '" x2="' + bx(22).toFixed(1) + '" y2="' + by(108).toFixed(1) + '" stroke="#15803D" stroke-width="2"/>' +
      '<path d="M ' + bx(22).toFixed(1) + ',' + by(108).toFixed(1) + ' A ' + (28 * S).toFixed(1) + ',' + (28 * S).toFixed(1) + ' 0 0,0 ' + bx(50).toFixed(1) + ',' + by(82.125).toFixed(1) + '" fill="none" stroke="#15803D" stroke-width="1.2" stroke-dasharray="3,2"/>' +
      '<text x="' + bx(54).toFixed(1) + '" y="' + by(99).toFixed(1) + '" font-size="7.2" font-weight="800" fill="#166534">28" OUTWARD DOOR (Pocket Retired)</text>' +
      '<rect x="' + (bx(10) - 6).toFixed(1) + '" y="' + (by(82.125) - 4).toFixed(1) + '" width="12" height="8" rx="1.5" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4"/>' +
      '<text x="' + (bx(10) - 10).toFixed(1) + '" y="' + (by(82.125) + 12).toFixed(1) + '" text-anchor="end" font-size="7.2" font-weight="800" fill="#991B1B">2-Gang Sw @ ' + esc(fmtIn(48 + off())) + '</text>' +
    '</svg>';
  }

  function renderLaundrySvg() {
    var S = 2.6; // 36.25" x 82.625"
    var ox = 230, oy = 46;
    function mx(x) { return ox + x * S; }
    function my(y) { return oy + y * S; }
    return '<svg viewBox="0 0 560 320" width="100%" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="560" height="320" fill="#F8FAFC" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' +
        esc(t("LAUNDRY CLOSET 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER",
              "CLÓSET LAVANDERÍA 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER",
              "ПРАЧЕЧНАЯ 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER")) +
      '</text>' +
      svgCompass(524, 42) +
      '<rect x="' + mx(0) + '" y="' + my(0) + '" width="' + (36.25 * S).toFixed(1) + '" height="' + (82.625 * S).toFixed(1) + '" fill="#FFF7ED" stroke="#C2410C" stroke-width="2.2"/>' +
      // LG WKG101HVA footprint (27" W x 30-3/8" D, 4" rear clearance)
      '<rect x="' + mx(4.6).toFixed(1) + '" y="' + my(4).toFixed(1) + '" width="' + (27 * S).toFixed(1) + '" height="' + (30.375 * S).toFixed(1) + '" rx="3" fill="#E2E8F0" stroke="#475569" stroke-width="1.6"/>' +
      '<text x="' + mx(18.1).toFixed(1) + '" y="' + my(17).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#1E293B">LG WKG101HVA</text>' +
      '<text x="' + mx(18.1).toFixed(1) + '" y="' + my(24).toFixed(1) + '" text-anchor="middle" font-size="6.6" fill="#475569">27"×30-3/8"</text>' +
      // Rear utilities: 4" Rigid Dryer Duct + Gas Shutoff + Water Box
      '<circle cx="' + mx(10).toFixed(1) + '" cy="' + my(2).toFixed(1) + '" r="4.5" fill="#FEE2E2" stroke="#DC2626"/>' +
      '<circle cx="' + mx(26).toFixed(1) + '" cy="' + my(2).toFixed(1) + '" r="4.5" fill="#DBEAFE" stroke="#1D4ED8"/>' +
      '<text x="' + (mx(36.25) + 12).toFixed(1) + '" y="' + my(8).toFixed(1) + '" font-size="7" font-weight="700" fill="#475569">Rear: 4" Rigid Duct · Gas · Water</text>' +
      // East/Right Wall #14 Plain White TR Duplex @ 38" AFF
      '<circle cx="' + mx(36.25).toFixed(1) + '" cy="' + my(46).toFixed(1) + '" r="6.8" fill="#FEF08A" stroke="#C2410C" stroke-width="1.8"/>' +
      '<text x="' + (mx(36.25) + 12).toFixed(1) + '" y="' + my(44).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#9A3412">#14 Plain White TR Duplex</text>' +
      '<text x="' + (mx(36.25) + 12).toFixed(1) + '" y="' + my(50).toFixed(1) + '" font-size="6.8" fill="#475569">East wall @ ' + esc(fmtIn(38 + off())) + ' (Panel DF BRN120A1CS)</text>' +
      // 8-1/4" Murphy Bookcase Door Clearance Zone at South entry
      '<rect x="' + mx(0) + '" y="' + my(74.375).toFixed(1) + '" width="' + (36.25 * S).toFixed(1) + '" height="' + (8.25 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<text x="' + mx(18.1).toFixed(1) + '" y="' + my(79.5).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#991B1B">8-1/4" MURPHY DOOR CLR</text>' +
      '<text x="280" y="306" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">' +
        esc(t("Move LG WashTower in BEFORE hanging Murphy bookcase door · Both 120V plugs share #14 East duplex",
              "Meter LG WashTower ANTES de colgar puerta Murphy · Ambos enchufes 120V comparten #14 Este",
              "Занести LG WashTower ДО навески двери Murphy · Обе вилки 120В в розетку #14 на восточной стене")) +
      '</text>' +
    '</svg>';
  }

  function renderBedroomHallSvg() {
    var S = 1.55;
    var ox = 36 - 147 * S, oy = 46;
    function hx(x) { return ox + x * S; }
    function hy(y) { return oy + y * S; }
    return '<svg viewBox="0 0 580 302" width="100%" xmlns="http://www.w3.org/2000/svg">' +
      '<rect width="580" height="302" fill="#F8FAFC" rx="8"/>' +
      '<text x="290" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' +
        esc(t("BEDROOM & CENTRAL HALLWAY (1:1 SCALE) · #10 NEW DROPS + EXISTING LIGHTS",
              "RECÁMARA Y PASILLO CENTRAL (1:1) · #10 NUEVOS + LUCES EXISTENTES",
              "СПАЛЬНЯ И КОРИДОР (1:1) · #10 НОВЫЕ + РОДНОЙ СВЕТ")) +
      '</text>' +
      svgCompass(544, 42) +
      '<polygon points="' + polyStr(U4_ROOMS.hall, hx, hy) + '" fill="#FFFFFF" stroke="#475569" stroke-width="1.8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.tempCloset, hx, hy) + '" fill="#FEF3C7" stroke="#9A5B06" stroke-width="1.5" stroke-dasharray="4,2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, hx, hy) + '" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>' +
      '<text x="' + hx(250).toFixed(1) + '" y="' + hy(118).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#334155">' + esc(t("HALLWAY", "PASILLO", "КОРИДОР")) + '</text>' +
      '<text x="' + hx(333.7).toFixed(1) + '" y="' + hy(46).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#9A5B06">NW TEMP</text>' +
      '<text x="' + hx(333.7).toFixed(1) + '" y="' + hy(54).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#9A5B06">OPEN</text>' +
      '<text x="' + hx(414).toFixed(1) + '" y="' + hy(70).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#3730A3">' + esc(t("BEDROOM", "RECÁMARA", "СПАЛЬНЯ")) + '</text>' +
      // Hall H1 @ 18" AFF + Bedroom B1–B5 @ 11-1/2" AFF dark horizontal plates (HOLD ENT!)
      '<circle cx="' + hx(274).toFixed(1) + '" cy="' + hy(88).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(274).toFixed(1) + '" y="' + (hy(88) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#0369A1">H1 #10 (18")</text>' +
      '<circle cx="' + hx(372).toFixed(1) + '" cy="' + hy(0).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(372).toFixed(1) + '" y="' + (hy(0) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B1</text>' +
      '<circle cx="' + hx(426).toFixed(1) + '" cy="' + hy(0).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(426).toFixed(1) + '" y="' + (hy(0) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B2</text>' +
      '<circle cx="' + hx(474).toFixed(1) + '" cy="' + hy(64).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + (hx(474) - 12).toFixed(1) + '" y="' + (hy(64) + 3).toFixed(1) + '" text-anchor="end" font-size="7.2" font-weight="800" fill="#1E293B">B3</text>' +
      '<circle cx="' + hx(426).toFixed(1) + '" cy="' + hy(136).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(426).toFixed(1) + '" y="' + (hy(136) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B4</text>' +
      '<circle cx="' + hx(376).toFixed(1) + '" cy="' + hy(136).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(376).toFixed(1) + '" y="' + (hy(136) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B5</text>' +
      // Dashed Existing Panel ceiling lights
      '<circle cx="' + hx(185).toFixed(1) + '" cy="' + hy(108).toFixed(1) + '" r="6" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/>' +
      '<circle cx="' + hx(315).toFixed(1) + '" cy="' + hy(108).toFixed(1) + '" r="6" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/>' +
      '<circle cx="' + hx(414).toFixed(1) + '" cy="' + hy(48).toFixed(1) + '" r="6" fill="#FFF" stroke="#475569" stroke-dasharray="2,1.5"/>' +
      '<text x="290" y="290" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">' +
        esc(t("B1–B5 Plain Black TR horizontal @ " + fmtIn(11.5 + off()) + " · H1 Plain White TR @ " + fmtIn(18 + off()) + " (HOLD empty-ENT) · Lights stay on Existing Panel",
              "B1–B5 placas negras @ " + fmtIn(11.5 + off()) + " · H1 @ " + fmtIn(18 + off()) + " (PAUSA ENT) · Luces siguen en Panel Existente",
              "B1–B5 чёрные гориз. @ " + fmtIn(11.5 + off()) + " · H1 @ " + fmtIn(18 + off()) + " (ПАУЗА ENT) · Свет на старом щите")) +
      '</text>' +
    '</svg>';
  }

  /* ── ATTIC 1:1 MAP (Used in Tab 4 & Tab 2 Room 6; Expanded viewBox 680x448 + 3 J-Boxes + 3 Battery Smoke/CO) ── */
  function renderAtticMapSvg() {
    var S = 1.12;
    var ox = 56, oy = 42;
    function ax(x) { return ox + x * S; }
    function ay(y) { return oy + y * S; }
    var flt = state.atticFilter;
    var swOpt = state.atticSwitchOpt;
    var all = flt === "all" || state.step === "walls";

    var opKit = (all || flt === "kitchen") ? "1" : "0.16";
    var opAtt = (all || flt === "attic") ? "1" : "0.16";
    var opBth = (all || flt === "bath") ? "1" : "0.16";
    var opCom = (all || flt === "common") ? "1" : "0.16";

    var swX = swOpt === "optA" ? 94 : 112;
    var swY = swOpt === "optA" ? 74 : 92;
    var swLbl = swOpt === "optA"
      ? t("Hatch Sw Opt A (Landing Wall)", "Apagador Op. A (Muro Descanso)", "Выкл. вар. A (стена площадки)")
      : t("Hatch Sw Opt B (Inside 2× Curb)", "Apagador Op. B (Marco 2×)", "Выкл. вар. B (внутри короба 2×)");

    return '<svg viewBox="0 0 680 448" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
      esc(t("True 1:1 Unit 4 Attic & Ceiling Romex Map Rev R9", "Mapa 1:1 de Ático y Techo Unidad 4 Rev R9", "План чердака и потолочных трасс 1:1 Ред. R9")) + '">' +
      '<rect x="0" y="0" width="680" height="448" fill="#F8FAFC" rx="8"/>' +
      '<text x="340" y="23" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' +
        esc(t("ATTIC 1:1 MAP (REV R9 · 508\" × 298\" · #15/#16 NEXT HVAC + 10-YR BATTERY SMOKE/CO)",
              "MAPA ÁTICO 1:1 (REV R9 · 508\" × 298\" · #15/#16 NEXT HVAC + HUMO/CO BATERÍA 10 AÑOS)",
              "ПЛАН ЧЕРДАКА 1:1 (РЕД. R9 · 508\" × 298\" · #15/#16 NEXT HVAC + ДАТЧИКИ НА 10 ЛЕТ)")) +
      '</text>' +
      svgCompass(646, 46) +

      '<polygon points="' + polyStr(U4_ROOMS.landing, ax, ay) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1.4" stroke-dasharray="5,3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.kitchen, ax, ay) + '" fill="#FEFCE8" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.dining, ax, ay) + '" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, ax, ay) + '" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.hall, ax, ay) + '" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bath, ax, ay) + '" fill="#F0FDF4" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.laundry, ax, ay) + '" fill="#FFF7ED" stroke="#94A3B8" stroke-width="1.3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.tempCloset, ax, ay) + '" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, ax, ay) + '" fill="#EEF2FF" stroke="#94A3B8" stroke-width="1.3"/>' +

      // Clean Room Names
      '<text x="' + ax(84).toFixed(1) + '" y="' + ay(222).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#92400E">' + esc(t("KITCHEN", "COCINA", "КУХНЯ")) + '</text>' +
      '<text x="' + ax(242).toFixed(1) + '" y="' + ay(286).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#475569">' + esc(t("DINING ROOM", "COMEDOR", "СТОЛОВАЯ")) + '</text>' +
      '<text x="' + ax(402).toFixed(1) + '" y="' + ay(286).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#475569">' + esc(t("LIVING ROOM", "SALA", "ГОСТИНАЯ")) + '</text>' +
      '<text x="' + ax(243).toFixed(1) + '" y="' + ay(20).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#166534">' + esc(t("BATHROOM", "BAÑO", "ВАННАЯ")) + '</text>' +
      '<text x="' + ax(297.2).toFixed(1) + '" y="' + ay(20).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#9A3412">' + esc(t("LAUNDRY", "LAV.", "ПРАЧ.")) + '</text>' +
      '<text x="' + ax(414).toFixed(1) + '" y="' + ay(20).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#3730A3">' + esc(t("BEDROOM", "RECÁMARA", "СПАЛЬНЯ")) + '</text>' +

      // 72" Hatch Guard-Strip Zone around 24"x36" Attic Hatch
      '<rect x="' + ax(28).toFixed(1) + '" y="' + ay(2).toFixed(1) + '" width="' + (168 * S).toFixed(1) + '" height="' + (162 * S).toFixed(1) + '" fill="none" stroke="#DC2626" stroke-width="1.2" stroke-dasharray="5,3"/>' +
      '<text x="' + ax(112).toFixed(1) + '" y="' + ay(15).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#991B1B">NEC 320.23(A): 72" HATCH GUARD ZONE</text>' +

      // 24" OSB Walkway + 30"x30" Platform + F1 Furnace (174", 258")
      '<polyline points="' + ax(124).toFixed(1) + ',' + ay(74).toFixed(1) + ' ' + ax(174).toFixed(1) + ',' + ay(74).toFixed(1) + ' ' + ax(174).toFixed(1) + ',' + ay(213.5).toFixed(1) + '" fill="none" stroke="#D9A86C" stroke-width="' + (24 * S).toFixed(1) + '" opacity="0.55"/>' +
      '<rect x="' + ax(159).toFixed(1) + '" y="' + ay(213.5).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#E4F0E6" stroke="#2F6B3F" stroke-width="1.6"/>' +
      '<rect x="' + ax(157.4).toFixed(1) + '" y="' + ay(243.5).toFixed(1) + '" width="' + (33.25 * S).toFixed(1) + '" height="' + (29 * S).toFixed(1) + '" rx="3" fill="#1E293B" stroke="#0F172A"/>' +
      '<text x="' + ax(174).toFixed(1) + '" y="' + ay(261).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#FFFFFF">F1 #15</text>' +

      // 24"x36" Attic Hatch outside Door 4
      '<rect x="' + ax(100).toFixed(1) + '" y="' + ay(56).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" rx="2.5" fill="#E3EEF2" stroke="#1F5F7A" stroke-width="2.0"/>' +
      '<text x="' + ax(112).toFixed(1) + '" y="' + ay(76).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1F5F7A">HATCH</text>' +

      // Subpanel Top Riser @ X=147, Y=213.75
      '<rect x="' + (ax(147) - 5).toFixed(1) + '" y="' + (ay(213.75) - 7).toFixed(1) + '" width="10" height="14" fill="#DC2626"/>' +
      '<text x="' + (ax(147) - 9).toFixed(1) + '" y="' + (ay(213.75) + 3).toFixed(1) + '" text-anchor="end" font-size="7.4" font-weight="800" fill="#991B1B">PANEL</text>' +

      // 1. Kitchen Attic Homeruns (#3, #7, #8, #9) + Flagged Kitchen JB
      '<g opacity="' + opKit + '">' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(76).toFixed(1) + ',' + ay(141).toFixed(1) + ' ' + ax(31.5).toFixed(1) + ',' + ay(141).toFixed(1) + '" fill="none" stroke="#D97706" stroke-width="2.4"/>' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(141).toFixed(1) + ',' + ay(108).toFixed(1) + '" fill="none" stroke="#2563EB" stroke-width="2"/>' +
        '<rect x="' + (ax(76) - 6).toFixed(1) + '" y="' + (ay(141) - 6).toFixed(1) + '" width="12" height="12" fill="#FEF08A" stroke="#B45309" stroke-width="1.6"/>' +
        '<text x="' + ax(76).toFixed(1) + '" y="' + (ay(141) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.6" font-weight="800" fill="#92400E">Kit JB</text>' +
      '</g>' +

      // 2. Attic Furnace (#15) & Attic Service LINE GFCI + Hatch LEDs (#16 — NEXT HVAC)
      '<g opacity="' + opAtt + '">' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(159).toFixed(1) + ',' + ay(258).toFixed(1) + '" fill="none" stroke="#0F172A" stroke-width="2.6"/>' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(147).toFixed(1) + ',' + ay(92).toFixed(1) + ' ' + ax(swX).toFixed(1) + ',' + ay(swY).toFixed(1) + '" fill="none" stroke="#16A34A" stroke-width="2.2" stroke-dasharray="5,3"/>' +
        '<circle cx="' + ax(swX).toFixed(1) + '" cy="' + ay(swY).toFixed(1) + '" r="5" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/>' +
        '<text x="' + (ax(swX) - 7).toFixed(1) + '" y="' + (ay(swY) + 12).toFixed(1) + '" text-anchor="end" font-size="6.8" font-weight="800" fill="#166534">' + esc(swLbl) + '</text>' +
        '<circle cx="' + ax(152).toFixed(1) + '" cy="' + ay(74).toFixed(1) + '" r="4.8" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.6"/>' +
        '<circle cx="' + ax(174).toFixed(1) + '" cy="' + ay(175).toFixed(1) + '" r="4.8" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.6"/>' +
        '<rect x="' + (ax(159) - 2).toFixed(1) + '" y="' + (ay(228) - 4).toFixed(1) + '" width="12" height="9" rx="2" fill="#FEF3C7" stroke="#B45309" stroke-width="1.4"/>' +
        '<text x="' + (ax(159) + 38).toFixed(1) + '" y="' + (ay(228) + 3).toFixed(1) + '" font-size="6.8" font-weight="800" fill="#92400E">GFCI #16</text>' +
      '</g>' +

      // 3. Bath (#13 via Bath J-Box) & Laundry (#14 East wall @ 38" AFF)
      '<g opacity="' + opBth + '">' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(243).toFixed(1) + ',' + ay(68).toFixed(1) + '" fill="none" stroke="#15803D" stroke-width="2.3"/>' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(315).toFixed(1) + ',' + ay(52).toFixed(1) + '" fill="none" stroke="#EA580C" stroke-width="2.3"/>' +
        '<rect x="' + (ax(243) - 6).toFixed(1) + '" y="' + (ay(68) - 6).toFixed(1) + '" width="12" height="12" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/>' +
        '<text x="' + ax(243).toFixed(1) + '" y="' + (ay(68) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#166534">Bath JB #13</text>' +
      '</g>' +

      // 4. New Common-Room Outlet Drops (#10) + 3 Battery Smoke/CO Alarms (Hall, Bedroom, Living)
      '<g opacity="' + opCom + '">' +
        '<polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(265).toFixed(1) + ',' + ay(108).toFixed(1) + ' ' + ax(395).toFixed(1) + ',' + ay(68).toFixed(1) + '" fill="none" stroke="#0284C7" stroke-width="2.2" stroke-dasharray="6,3"/>' +
        '<rect x="' + (ax(395) - 6).toFixed(1) + '" y="' + (ay(68) - 6).toFixed(1) + '" width="12" height="12" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.8"/>' +
        '<text x="' + ax(395).toFixed(1) + '" y="' + (ay(68) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#075985">Common JB #10</text>' +
      '</g>' +

      // 3 Ceiling 10-Yr Sealed-Battery Smoke/CO Alarms (Zero 14/3 pulls!)
      '<g>' +
        '<circle cx="' + ax(250).toFixed(1) + '" cy="' + ay(115).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>' +
        '<text x="' + ax(250).toFixed(1) + '" y="' + (ay(115) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
        '<circle cx="' + ax(414).toFixed(1) + '" cy="' + ay(102).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>' +
        '<text x="' + ax(414).toFixed(1) + '" y="' + (ay(102) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
        '<circle cx="' + ax(402).toFixed(1) + '" cy="' + ay(218).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>' +
        '<text x="' + ax(402).toFixed(1) + '" y="' + (ay(218) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
      '</g>' +

      '<rect x="18" y="402" width="644" height="32" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>' +
      '<text x="340" y="421" text-anchor="middle" font-size="7.6" font-weight="700" fill="#334155">' +
        esc(t("SD = 10-yr sealed-battery Smoke/CO (0 hardwired 14/3 pulls) · 3 flagged J-Boxes above insulation · Zero screws into flat roof deck",
              "SD = Humo/CO batería 10 años (0 cables 14/3) · 3 cajas abanderadas sobre aislamiento · Cero tornillos al techo plano",
              "SD = Датчики дыма/CO на 10 лет (0 кабелей 14/3) · 3 коробки с флажками выше утеплителя · Без саморезов в кровлю")) +
      '</text>' +
    '</svg>';
  }

  /* ── TAB 2: 6 ROOM GROUPS WITH 1:1 SVGs + REV R9 CARDS + BARE-SUBFLOOR DATUM ── */
  function renderRoomDetail() {
    var r = state.roomTab;
    var cH = fmtIn(state.counterH + off());

    if (r === "kitchen") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderKitchenPlanSvg() + '</div>' +
        renderKitchen4WallElevations() +
        '<div class="u4h-card">' +
          '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 1: Kitchen (#1–#9) — Option 2 Wall-Reset Hybrid", "Cuarto 1: Cocina (#1–#9) — Opción 2 Híbrida (Reinicio en Muro)", "Комната 1: Кухня (#1–#9) — Вариант 2 Гибрид (УЗО в стене)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("Bare subfloor down — add +3/4\" (confirm on site) to all AFF heights (Counter outlets @ " + cH + "). Keep zero screws/boxes in East 13\"–27-1/2\" × 53\"–77\" AFF Panel-back zone.", "Subpiso descubierto — sume +3/4\" (confirmar en obra) a todas las alturas AFF (cubierta @ " + cH + "). Cero tornillos ni cajas en respaldo del tablero (Este 13\"–27-1/2\" × 53\"–77\" AFF).", "Открыт черновой пол — добавляйте +3/4\" (уточнить на месте) ко всем высотам AFF (фартук @ " + cH + "). Ноль саморезов и коробок сзади щита (Восток 13\"–27-1/2\" × 53\"–77\" AFF).")) + '</li>' +
            '<li>' + esc(t("Verify South window CL (87\" vs 90\") before fastening South 2 (#2) and Under-Sink 2-Gang (#5 DW 20A Slim GFCI LEFT / #6 Disposal 15A 5-15R Slim GFCI RIGHT @ " + fmtIn(14 + off()) + ").", "Verificar eje de ventana Sur (87\" o 90\") antes de fijar Sur 2 (#2) y caja doble bajo tarja (#5 DW GFCI 20A IZQ. / #6 Triturador GFCI 15A DER. @ " + fmtIn(14 + off()) + ").", "Проверить ось южного окна (87\" или 90\") до крепежа Юг 2 (#2) и двойной коробки под мойкой (#5 посудомойка УЗО 20А ЛЕВ. / #6 измельчитель УЗО 15А ПРАВ. @ " + fmtIn(14 + off()) + ").")) + '</li>' +
            '<li>' + esc(t("Fridge REF-1 (#4 · BRN120A1CS): 15A White TR Recessed Duplex (CEC/NEC 210.21(B)(3)) or 20A Single Recessed (5-20R) @ East 68\" N, " + fmtIn(15 + off()) + ". Range RG-1 (#7 · BRN115A1CS / BRP115DF*): 15A TR Recessed @ West 33\" N, " + fmtIn(3 + off()) + ". Hood HD-1 (#8 · BRN115AFCS + BRLWCS*): flush 1-gang 2\"×3\" @ 83\"–86\" AFF.", "Refrigerador REF-1 (#4 · BRN120A1CS): Doble Empotrado 15A TR (210.21(B)(3)) o Sencillo 20A (5-20R) @ Este 68\" N, " + fmtIn(15 + off()) + ". Estufa RG-1 (#7 · BRN115A1CS / BRP115DF*): 15A TR @ Oeste 33\" N, " + fmtIn(3 + off()) + ". Campana HD-1 (#8 · BRN115AFCS + BRLWCS*): 1-gang 2\"×3\" @ 83\"–86\" AFF.", "Холодильник REF-1 (#4 · BRN120A1CS): двойная утопленная 15А TR (210.21(B)(3)) или одиночная 20А (5-20R) @ Восток 68\" С, " + fmtIn(15 + off()) + ". Плита RG-1 (#7 · BRN115A1CS / BRP115DF*): 15А TR @ Запад 33\" С, " + fmtIn(3 + off()) + ". Вытяжка HD-1 (#8 · BRN115AFCS + BRLWCS*): 1-gang 2\"×3\" @ 83\"–86\" AFF.")) + '</li>' +
          '</ul>' +
        '</div>' +
        '<div class="u4h-photo-grid">' +
          '<div class="u4h-photo-card"><img src="./assets/west-range-wall.jpeg" alt="Kitchen West Range Wall"><div class="u4h-photo-cap">' + esc(t("West Range Wall — Open Studs, Hood & Range Rough-In", "Muro Oeste Estufa — Postes Abiertos, Campana y Estufa", "Западная стена плиты — открытый каркас, вытяжка и плита")) + '</div></div>' +
          '<div class="u4h-photo-card"><img src="./assets/south-sink-wall.jpg" alt="Kitchen South Wall"><div class="u4h-photo-cap">' + esc(t("South Wall — Sink, Window & Pie-Safe", "Muro Sur — Tarja, Ventana y Pie-Safe", "Южная стена — мойка и окно")) + '</div></div>' +
        '</div>';
    }

    if (r === "living-dining") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderLivingDiningSvg() + '</div>' +
        '<div class="u4h-card">' +
          '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 2: Living & Dining (#10 New Drops + Existing Panel Reused)", "Cuarto 2: Sala y Comedor (#10 Bajadas Nuevas + Tablero Existente)", "Комната 2: Гостиная и столовая (#10 Новые линии + старый щит)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("Reused outlets (D1, D4, L1, L3, L4) and room lights stay on Existing Panel (0 subpanel spaces). #10 (BRN120AFCS) feeds ONLY new 12/2 drops (D2, D3, L2, L5 @ " + fmtIn(18 + off()) + " — HOLD empty-ENT no-wire-pull before inspection).", "Contactos existentes (D1, D4, L1, L3, L4) y luces siguen en el tablero existente (0 espacios). #10 alimenta SOLO bajadas nuevas 12/2 (D2, D3, L2, L5 a " + fmtIn(18 + off()) + " — PAUSA ENT sin cablear).", "Старые розетки (D1, D4, L1, L3, L4) и свет остаются на существующем щите (0 мест). #10 питает ТОЛЬКО новые линии 12/2 (D2, D3, L2, L5 на " + fmtIn(18 + off()) + " — ПАУЗА ENT до инспекции).")) + '</li>' +
            '<li>' + esc(t("Subpanel Eaton BRP20L125G @ X=147\", Y=213.75\" opens East into Dining (keep 30\" W × 36\" D × 78\" H clear). Zero outlet on West Panel wall; zero boxes inside ~33\" pocket-door cavities (D03/L02, D6/L6 hold).", "Subpanel Eaton BRP20L125G @ X=147\", Y=213.75\" abre al Comedor (30\"×36\"×78\" libres). Sin contacto en muro del tablero; sin cajas en huecos de puertas corredizas (~33\").", "Щит Eaton BRP20L125G @ X=147\", Y=213.75\" открывается в столовую (свободная зона 30\"×36\"×78\"). Без розеток на стене щита; без коробок в кассетах раздвижных дверей (~33\").")) + '</li>' +
          '</ul>' +
        '</div>';
    }

    if (r === "bathroom") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderBathroomSvg() + '</div>' +
        '<div class="u4h-card">' +
          '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 3: Bathroom (#13 All-in-One 100% 12/2)", "Cuarto 3: Baño (#13 Todo-en-Uno 100% 12/2)", "Комната 3: Ванная (#13 — 100% 12/2)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("Single 20A Standard breaker (BR120, AFCI-exempt per CEC 210.12(B)) feeding 100% 12/2 Yellow via Bath Attic J-Box. V1 (@ " + fmtIn(48 + off()) + " West) and T1 (@ " + fmtIn(12.5 + off()) + " East, separate pre-tile 12/2 leg for future #19 bidet) are wired LINE-only so lights and fan stay ON if a GFCI trips.", "Un solo interruptor estándar 20A (BR120, exento de AFCI) con 100% 12/2 amarillo vía caja en ático. V1 (" + fmtIn(48 + off()) + " Oeste) y T1 (" + fmtIn(12.5 + off()) + " Este, ramal pre-azulejo para #19) solo en LINE para que luces y extractor sigan encendidos si salta un GFCI.", "Один стандартный автомат 20А (BR120, без AFCI) и 100% 12/2 жёлтый через коробку на чердаке. V1 (" + fmtIn(48 + off()) + " Запад) и T1 (" + fmtIn(12.5 + off()) + " Восток, отд. спуск до плитки для #19) подключены только на LINE — свет и вентилятор не гаснут при срабатывании УЗО.")) + '</li>' +
            '<li>' + esc(t("Pocket door permanently RETIRED (Nov 24): 28\" × 1-3/8\" outward-swing hallway door leaves solid South stud jamb for 2-gang Bath switches @ " + fmtIn(48 + off()) + ".", "Puerta corrediza RETIRADA (24 nov): puerta de 28\" abate hacia el pasillo y deja muro Sur sólido para apagadores @ " + fmtIn(48 + off()) + ".", "Кассетная дверь отменена (24 нояб.): распашная дверь 28\" наружу в коридор, выключатели на южной каркасной стене @ " + fmtIn(48 + off()) + ".")) + '</li>' +
          '</ul>' +
        '</div>';
    }

    if (r === "laundry") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderLaundrySvg() + '</div>' +
        '<div class="u4h-card">' +
          '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 4: Laundry Closet (#14 LG WashTower)", "Cuarto 4: Lavandería (#14 LG WashTower)", "Комната 4: Прачечная (#14 LG WashTower)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("Both 120V plugs of LG WKG101HVA Gas WashTower share one Plain White TR duplex on East/Right wall @ " + fmtIn(38 + off()) + " (clears 8-1/4\" Murphy bookcase door). GFCI + AFCI protection is at Subpanel #14 (BRN120A1CS).", "Ambos enchufes 120V de la torre LG WKG101HVA comparten un contacto doble blanco TR en el muro Este/derecho a " + fmtIn(38 + off()) + " (libra puerta Murphy 8-1/4\"). Protección GFCI + AFCI en tablero #14 (BRN120A1CS).", "Обе вилки 120В колонны LG WKG101HVA включаются в одну белую розетку TR на восточной/правой стене @ " + fmtIn(38 + off()) + " (не мешает двери Murphy 8-1/4\"). Защита АВДТ в щите #14 (BRN120A1CS).")) + '</li>' +
            '<li>' + esc(t("Move LG WashTower into closet BEFORE hanging Murphy bookcase door. Closet light never taps #14 (reuses existing light or taps #16 utility lighting above).", "Meter el LG WashTower al clóset ANTES de colgar la puerta Murphy. La luz nunca va en #14.", "Занести LG WashTower ДО навески двери Murphy. Свет не подключается к #14.")) + '</li>' +
          '</ul>' +
        '</div>';
    }

    if (r === "bedroom-hall") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderBedroomHallSvg() + '</div>' +
        '<div class="u4h-card">' +
          '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 5: Bedroom & Central Hallway (#10 New Drops + Existing Panel)", "Cuarto 5: Recámara y Pasillo (#10 Bajadas Nuevas + Tablero Existente)", "Комната 5: Спальня и коридор (#10 Новые линии + старый щит)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("B1–B5 use Plain Black TR horizontal plates @ " + fmtIn(11.5 + off()) + " and Hall H1 uses Plain White TR @ " + fmtIn(18 + off()) + " on #10 (HOLD empty-ENT / no-wire-pull before inspection; split-ready to Spare #11).", "B1–B5 llevan placas horizontales negras a " + fmtIn(11.5 + off()) + " y Pasillo H1 a " + fmtIn(18 + off()) + " en #10 (PAUSA ENT sin cablear hasta inspección; divisible a Reserva #11).", "B1–B5 — чёрные горизонтальные рамки на " + fmtIn(11.5 + off()) + ", H1 на " + fmtIn(18 + off()) + " на линии #10 (ПАУЗА пустая гофра ENT до инспекции; готово к переносу на Резерв #11).")) + '</li>' +
            '<li>' + esc(t("Keep NW Bedroom Temp Closet ceiling OPEN until LV switch wire, Door 4 hatch, and furnace passage clear. Hallway & Bedroom lights + 3-way switches stay on Existing Panel (0 subpanel spaces).", "Mantener abierto el techo del clóset NO hasta terminar cableado LV, escotilla Puerta 4 y paso del calefactor. Luces siguen en tablero existente.", "Потолок шкафа СЗ спальни держать открытым до слаботочки, люка Двери 4 и проноса печи. Свет остаётся на существующем щите.")) + '</li>' +
          '</ul>' +
        '</div>';
    }

    return datumBannerHtml() +
      '<div class="u4h-svg-wrap">' + renderAtticMapSvg() + '</div>' +
      '<div class="u4h-card">' +
        '<h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 6: Attic & Life-Safety Smoke/CO (#15, #16 NEXT HVAC + 10-Yr Battery)", "Cuarto 6: Ático y Humo/CO (#15, #16 NEXT HVAC + Batería 10 Años)", "Комната 6: Чердак и датчики дыма/CO (#15, #16 NEXT HVAC + батарея 10 лет)")) + '</h3>' +
        '<ul class="u4h-StatusList">' +
          '<li>' + esc(t("NEXT HVAC owns #15 (F1 Furnace + Disconnect @ 174\", 258\") and #16 (LINE-only 15A TR GFCI <=25 ft with LOAD taped off, Hatch Switch outside Door 4, 2× enclosed rafter LEDs >=1-1/2\" below flat roof deck).", "NEXT HVAC ejecuta #15 (calefactor F1 + desconectador) y #16 (GFCI 15A solo LINE <=25 pies con LOAD encintado, apagador fuera de Puerta 4, 2× LEDs cerrados).", "NEXT HVAC выполняет #15 (печь F1 + рубильник) и #16 (УЗО 15А только LINE <=25 фут. с изолированным LOAD, выключатель у Двери 4, 2× закрытых LED).")) + '</li>' +
          '<li>' + esc(t("Install 3 listed 10-year sealed-battery Smoke/CO alarms at final trim (Hall, Bedroom, Living — 0 hardwired 14/3 pulls). Zero screws into flat roof deck; hold Door 4 hatch cuts until rescheduled NEXT visit.", "Instalar 3 detectores Humo/CO de batería sellada de 10 años al acabado (0 cables 14/3). Cero tornillos en el techo plano; pausa de corte en escotilla Puerta 4.", "3 датчика дыма/CO с батареей на 10 лет на чистовом этапе (0 кабелей 14/3). Ноль саморезов в плоскую кровлю; пауза выреза люка Двери 4.")) + '</li>' +
        '</ul>' +
      '</div>';
  }

  /* ── MAIN RENDER INTO UNIFIED #u4hHoldStrip + #u4hBody ── */
  function render() {
    var host = document.getElementById("u4hBody");
    var holdEl = document.getElementById("u4hHoldStrip");
    if (!host) return;

    if (holdEl) {
      holdEl.className = "u4h-hold-strip";
      holdEl.innerHTML =
        '<strong>' + esc(t("REV R9 PLANNING & MOCKUP — ACTIVE HOLDS:", "REV R9 PLANIFICACIÓN — PAUSAS ACTIVAS:", "РЕД. R9 ПЛАНИРОВАНИЕ — АКТИВНЫЕ ПАУЗЫ:")) + '</strong> ' +
        esc(t("Do NOT pull non-kitchen #10 wire through held ENT (6hvRcQ7Gmh3fG5m7), cut D04 side-entry notches (6hvRcQ4XC9mr56g7), or cut the Door 4 attic hatch (6j3RvWmJ329qPCc7) before sign-off & @verification-photo gates.",
              "NO jalar cable #10 en ENT fuera de cocina (6hvRcQ7Gmh3fG5m7), NO cortar muescas laterales en D04 (6hvRcQ4XC9mr56g7) ni cortar la escotilla Puerta 4 (6j3RvWmJ329qPCc7) antes de aprobación y fotos.",
              "НЕ протягивать кабель #10 в гофре ENT вне кухни (6hvRcQ7Gmh3fG5m7), НЕ делать боковые вырезы D04 (6hvRcQ4XC9mr56g7) и НЕ вырезать люк Двери 4 (6j3RvWmJ329qPCc7) до согласования и фотофиксации."));
    }

    var stepIdx = STEPS.findIndex(function (s) { return s.id === state.step; });
    if (stepIdx < 0) { stepIdx = 0; state.step = STEPS[0].id; }

    var stepPills = '<div class="u4h-steps" role="tablist">' +
      STEPS.map(function (s) {
        var act = s.id === state.step;
        return '<button type="button" class="u4h-step-btn' + (act ? " is-active" : "") + '" data-step="' + s.id + '" role="tab" aria-selected="' + (act ? "true" : "false") + '">' + esc(t(s.en, s.es, s.ru)) + '</button>';
      }).join("") +
    '</div>';

    var title = t("Whole-Unit Electrical Map (Rev R9 · 14 New + 6 Open Spares)", "Mapa Eléctrico General (Rev R9 · 14 Nuevos + 6 Reservas)", "Схема электрики квартиры (Ред. R9 · 14 линий + 6 резерв)");
    var sub = t("Option 2 Wall-Reset Hybrid · Reused room lights & outlets stay on Existing Panel (0 spaces) · 10-yr sealed-battery Smoke/CO", "Opción 2 Híbrida (Reinicio en Muro) · Luces y contactos existentes en Tablero Existente (0 espacios) · Humo/CO batería 10 años", "Вариант 2 Гибрид (УЗО в стене) · Старый свет и розетки на существующем щите (0 мест) · Датчики дыма/CO на 10 лет");
    var inner = "";

    if (state.step === "outlets") {
      var sel = CIRCUITS.find(function (c) { return c.id === state.selectedCircuit; }) || CIRCUITS[0];
      inner =
        '<div class="u4h-kpi-grid">' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Subpanel Used", "Tablero Usado", "Занято в щите")) + '</div><div class="u4h-kpi-val is-ok">14 / 20</div><div class="u4h-kpi-sub">#1–#10, #13–#16</div></div>' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Open Spares", "Reservas Libres", "Свободный резерв")) + '</div><div class="u4h-kpi-val is-info">6 Spares</div><div class="u4h-kpi-sub">#11, #12, #17–#20</div></div>' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Counter Outlets", "Altura Cubierta", "Высота фартука")) + '</div><div class="u4h-kpi-val is-info">' + fmtIn(state.counterH + off()) + '</div><div class="u4h-kpi-sub">' + esc(state.floorDown ? t("Finished floor", "Piso terminado", "Чистовой пол") : t("Bare subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой пол (+3/4\")")) + '</div></div>' +
        '</div>' +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Map View:", "Vista del Mapa:", "Вид плана:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.mapMode === "unit" ? " is-active" : "") + '" data-mmode="unit">' + esc(t("Whole-Unit 1:1 Map", "Toda la Unidad 1:1", "Вся квартира 1:1")) + '</button>' +
              '<button type="button" class="u4h-pill' + (state.mapMode === "kitchen" ? " is-active" : "") + '" data-mmode="kitchen">' + esc(t("Kitchen 1:1 Zoom (#1–#9)", "Zoom Cocina 1:1 (#1–#9)", "Кухня крупно 1:1 (#1–#9)")) + '</button>' +
            '</div>' +
          '</div>' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Floor Datum:", "Referencia Piso:", "Уровень пола:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (!state.floorDown ? " is-active" : "") + '" data-fl="bare">' + esc(t("Bare Subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой (+3/4\")")) + '</button>' +
              '<button type="button" class="u4h-pill' + (state.floorDown ? " is-active" : "") + '" data-fl="done">' + esc(t("Finished Floor", "Piso Terminado", "Чистовой пол")) + '</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-svg-wrap">' + (state.mapMode === "unit" ? renderWholeUnitMapSvg() : renderKitchenPlanSvg()) + '</div>' +
        '<div class="u4h-item-card is-selected">' +
          '<div class="u4h-item-main">' +
            (state.selectedBoxLabel ? '<div class="u4h-item-meta" style="color:var(--accent);font-weight:700;margin-bottom:2px;">' + esc(state.selectedBoxLabel) + '</div>' : '') +
            '<div class="u4h-item-name">#' + sel.sp + ' · ' + esc(t(sel.en, sel.es, sel.ru)) + '</div>' +
            '<div class="u4h-item-meta">' + esc(sel.st + " · " + sel.amp + " · " + sel.cat + " · " + sel.wire) + '</div>' +
            '<div class="u4h-item-note">' + esc(t(sel.routeEn, sel.routeEs, sel.routeRu)) + '</div>' +
          '</div>' +
        '</div>';

    } else if (state.step === "walls") {
      title = t("Room-by-Room Electrical Details & 1:1 Diagrams (Rev R9)", "Detalles Eléctricos por Cuarto y Diagramas 1:1 (Rev R9)", "Детали электрики по комнатам и схемы 1:1 (Ред. R9)");
      sub = t("Select any of the 6 room groups for true-scale 1:1 diagrams, exact box heights, and Option 2 Hybrid protection rules", "Elige cualquiera de los 6 grupos para ver diagramas 1:1, alturas de cajas y protección Opción 2 Híbrida", "Выберите любую из 6 групп комнат для схем 1:1, высот коробок и правил защиты Вариант 2 Гибрид");
      inner =
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Room Group:", "Cuarto:", "Комната:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              ROOM_TABS.map(function (rt) {
                return '<button type="button" class="u4h-pill' + (state.roomTab === rt.id ? " is-active" : "") + '" data-rtab="' + rt.id + '">' + esc(t(rt.en, rt.es, rt.ru)) + '</button>';
              }).join("") +
            '</div>' +
          '</div>' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Floor Datum:", "Referencia Piso:", "Уровень пола:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (!state.floorDown ? " is-active" : "") + '" data-fl="bare">' + esc(t("Bare Subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой (+3/4\")")) + '</button>' +
              '<button type="button" class="u4h-pill' + (state.floorDown ? " is-active" : "") + '" data-fl="done">' + esc(t("Finished Floor", "Piso Terminado", "Чистовой пол")) + '</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        renderRoomDetail();

    } else if (state.step === "panel") {
      title = t("Eaton BRP20L125G Subpanel (Rev R9) — 14 New + 6 Open Spares", "Tablero Eaton BRP20L125G (Rev R9) — 14 Nuevos + 6 Reservas", "Щит Eaton BRP20L125G (Ред. R9) — 14 линий + 6 резервов");
      sub = t("Option 2 Wall-Reset Hybrid (Zero Double-GFCI) · Owner supplies 12 breakers (#1–#10, #13, #14) · NEXT HVAC supplies #15 & #16", "Opción 2 Híbrida (Cero Doble-GFCI) · Propietaria 12 pastillas (#1–#10, #13, #14) · NEXT HVAC #15 y #16", "Вариант 2 Гибрид (без двойного УЗО) · Владелец 12 автоматов (#1–#10, #13, #14) · NEXT HVAC #15 и #16");
      var list = CIRCUITS.filter(function (c) {
        if (state.panelFilter === "all") return true;
        return c.grp === state.panelFilter;
      });
      inner =
        '<div class="u4h-controls"><div class="u4h-ctrl-row">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Filter:", "Filtrar:", "Фильтр:")) + '</span>' +
          '<div class="u4h-pill-group">' +
            [
              ["all",     t("All 20 Spaces", "Todos (20)", "Все 20 мест")],
              ["kitchen", t("Kitchen (#1–#9)", "Cocina (#1–#9)", "Кухня (#1–#9)")],
              ["unit",    t("New Unit (#10, #13–#16)", "Nuevos Unidad (#10, #13–#16)", "Новые (#10, #13–#16)")],
              ["spare",   t("6 Open Spares (#11, #12, #17–#20)", "6 Reservas (#11, #12, #17–#20)", "6 резервов (#11, #12, #17–#20)")]
            ].map(function (f) {
              return '<button type="button" class="u4h-pill' + (state.panelFilter === f[0] ? " is-active" : "") + '" data-pfilt="' + f[0] + '">' + esc(f[1]) + '</button>';
            }).join("") +
          '</div>' +
        '</div></div>' +
        '<div class="u4h-item-list">' +
          list.map(function (c) {
            return '<div class="u4h-item-card' + (state.selectedCircuit === c.id ? " is-selected" : "") + '" data-cir="' + c.id + '" style="cursor:pointer">' +
              '<div class="u4h-item-main">' +
                '<div class="u4h-item-name">#' + c.sp + ' — ' + esc(t(c.en, c.es, c.ru)) + '</div>' +
                '<div class="u4h-item-meta">' + esc(c.amp + " · " + c.cat + " · " + c.wire) + '</div>' +
                '<div class="u4h-item-note">' + esc(t(c.routeEn, c.routeEs, c.routeRu)) + '</div>' +
              '</div>' +
              '<span class="u4h-badge' + (c.grp === "kitchen" ? " is-locked" : "") + '">' + esc(c.st) + '</span>' +
            '</div>';
          }).join("") +
        '</div>';

    } else if (state.step === "attic-runs") {
      title = t("Attic & Ceiling Homeruns — 1:1 Map (Rev R9)", "Rutas en Ático y Techo — Mapa 1:1 (Rev R9)", "Чердачные трассы — план 1:1 (Ред. R9)");
      sub = t("24\"×36\" Hatch outside Door 4 · 24\" walkway to F1 #15 & GFCI #16 (NEXT HVAC) · 3 Flagged J-Boxes · 3 Battery Smoke/CO", "Escotilla 24\"×36\" afuera Puerta 4 · Pasillo 24\" a F1 #15 y GFCI #16 (NEXT HVAC) · 3 Cajas Abanderadas · 3 Humo/CO Batería", "Люк 24\"×36\" у Двери 4 · Мостки 24\" к F1 #15 и УЗО #16 (NEXT HVAC) · 3 коробки с флажками · 3 датчика дыма/CO");
      inner =
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Filter group:", "Filtrar grupo:", "Фильтр:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              [
                ["all",     t("All Attic Runs", "Todas", "Все трассы")],
                ["kitchen", t("Kitchen (#3, #7–#9)", "Cocina (#3, #7–#9)", "Кухня (#3, #7–#9)")],
                ["attic",   t("Attic / NEXT (#15, #16)", "Ático / NEXT (#15, #16)", "Чердак / NEXT (#15, #16)")],
                ["bath",    t("Bath / Laundry (#13, #14)", "Baño / Lav. (#13, #14)", "Ванная / Прач. (#13, #14)")],
                ["common",  t("New #10 Drops", "Bajadas #10", "Новые #10")]
              ].map(function (f) {
                return '<button type="button" class="u4h-pill' + (state.atticFilter === f[0] ? " is-active" : "") + '" data-afilt="' + f[0] + '">' + esc(f[1]) + '</button>';
              }).join("") +
            '</div>' +
          '</div>' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Hatch Switch:", "Apagador Escotilla:", "Выключатель люка:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.atticSwitchOpt === "optA" ? " is-active" : "") + '" data-asw="optA">' + esc(t("Option A: Landing Wall", "Opción A: Muro Descanso", "Вариант A: стена площадки")) + '</button>' +
              '<button type="button" class="u4h-pill' + (state.atticSwitchOpt === "optB" ? " is-active" : "") + '" data-asw="optB">' + esc(t("Option B: Inside 2× Curb", "Opción B: Marco 2×", "Вариант B: внутри короба 2×")) + '</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-svg-wrap">' + renderAtticMapSvg() + '</div>';

    } else if (state.step === "attic-guide") {
      title = t("Attic J-Box, Flat-Roof & Protection Rules (Rev R9)", "Reglas de Cajas en Ático, Techo Plano y Protección (Rev R9)", "Правила коробок чердака и плоской крыши (Ред. R9)");
      sub = t("Keep all 3 J-Boxes accessible above insulation · Zero screws into flat roof deck · 72\" guard strips at Door 4 Hatch", "Mantener las 3 cajas accesibles sobre aislamiento · Cero tornillos al techo plano · Listones a 72\" de Escotilla Puerta 4", "Все 3 коробки выше утеплителя · Без саморезов в настил крыши · Планки 72\" у люка Двери 4");
      inner =
        '<div class="u4h-card"><ul class="u4h-StatusList">' +
          '<li><strong>' + esc(t("NEC 320.23(A) — 72\" Hatch Guard Zone:", "NEC 320.23(A) — Zona 72\" Escotilla:", "NEC 320.23(A) — Зона 72\" у люка:")) + '</strong> ' + esc(t("Protect any NM-B cable within 6 ft (72\") of the outside-Door-4 24\"×36\" hatch edge with wood guard strips along joists, and never trap cable under the 24\" OSB walkway.", "Proteger cualquier cable NM-B dentro de 72\" de la escotilla 24\"×36\" con listones de madera y nunca atrapar cable bajo el pasillo OSB de 24\".", "Защитить кабели NM-B в радиусе 72\" от люка 24\"×36\" деревянными планками; не зажимать под настилом 24\".")) + '</li>' +
          '<li><strong>' + esc(t("Flat Roof Deck Protection (#16 NEXT HVAC):", "Protección Techo Plano (#16 NEXT HVAC):", "Плоская крыша (#16 NEXT HVAC):")) + '</strong> ' + esc(t("Mount both enclosed attic LEDs on horizontal 2×4 rafter blocking >=1-1/2\" below the flat roof deck — ZERO screws upward into roofing membrane. Wire 15A TR GFCI <=25 ft from F1 LINE-only (LOAD taped off).", "Montar los 2 LEDs cerrados sobre bloqueo 2×4 >=1-1/2\" bajo la cubierta — CERO tornillos a la membrana. Cablear GFCI 15A <=25 pies de F1 solo LINE (LOAD encintado).", "Крепить оба закрытых LED на перемычках 2×4 >=1-1/2\" ниже настила — БЕЗ саморезов в кровлю. УЗО 15А <=25 фут. от F1 только LINE (LOAD изолирован).")) + '</li>' +
          '<li><strong>' + esc(t("3 Flagged Accessible Attic J-Boxes:", "3 Cajas Abanderadas en Ático:", "3 коробки чердака с флажками:")) + '</strong> ' + esc(t("Mount 4-11/16\" × 2-1/8\" metal J-Boxes (Kitchen West/North, Bath #13, Common #10) above insulation with blank covers and visible flags; max 2 cables per top-plate hole sealed with fire caulk.", "Montar cajas metálicas 4-11/16\" × 2-1/8\" (Cocina, Baño #13, Comunes #10) sobre el aislamiento con tapa ciega y bandera; máx. 2 cables por perforación con sellador cortafuego.", "Металлические коробки 4-11/16\" × 2-1/8\" (Кухня, Ванная #13, Общие #10) выше утеплителя с глухими крышками и флажками; макс. 2 кабеля в отверстие + огнезащитный герметик.")) + '</li>' +
        '</ul></div>';

    } else {
      title = t("Active Holds & Rev R9 Hardware Takeoff (Zero Prices)", "Pausas Activas y Lista de Herrajes Rev R9 (Sin Precios)", "Активные паузы и спецификация Ред. R9 (без цен)");
      sub = t("Owner supplies 12 breakers + 1× BRLWCS* + 23 TR outlets · NEXT HVAC supplies #15 & #16 · Reused circuits stay on Existing Panel", "Propietaria suministra 12 pastillas + 1× BRLWCS* + 23 contactos TR · NEXT HVAC #15 y #16 · Reusados en Panel Existente", "Владелец: 12 автоматов + 1× BRLWCS* + 23 розетки TR · NEXT HVAC: #15 и #16 · Старые линии на старом щите");
      inner =
        '<div class="u4h-banner is-warn">' +
          '<strong>' + esc(t("3 Mandatory Active Holds & Pre-Close-In Gates:", "3 Pausas Activas Obligatorias y Filtros Pre-Cierre:", "3 обязательные активные паузы до зашивки стен:")) + '</strong>' +
          '<ul class="u4h-StatusList" style="margin-top:6px;">' +
            '<li><strong>' + esc(t("1. Non-Kitchen Empty-ENT / No-Wire-Pull-Before-Inspection Hold (6hvRcQ7Gmh3fG5m7):", "1. Pausa ENT Vacía Fuera de Cocina (6hvRcQ7Gmh3fG5m7):", "1. Пауза пустой гофры ENT вне кухни (6hvRcQ7Gmh3fG5m7):")) + '</strong> ' + esc(t("Applies to ALL new #10 closed-wall drops (D2, D3, L2, L5, H1, B1–B5) until owner/C-10 post-inspection release.", "Aplica a TODAS las bajadas nuevas #10 en muros cerrados (D2, D3, L2, L5, H1, B1–B5) hasta liberación post-inspección.", "Относится ко ВСЕМ новым линиям #10 в закрытых стенах (D2, D3, L2, L5, H1, B1–B5) до релиза после инспекции.")) + '</li>' +
            '<li><strong>' + esc(t("2. D04 Side-Entry Notch / Framing-Closure Hold (6hvRcQ4XC9mr56g7):", "2. Pausa Muescas Laterales y Cierre D04 (6hvRcQ4XC9mr56g7):", "2. Пауза боковых вырезов и зашивки D04 (6hvRcQ4XC9mr56g7):")) + '</strong> ' + esc(t("Reconcile 80A/#4 Cu vs. 100A/#3 Cu feeder with NEXT HVAC before cutting side-entry notches or closing framing; ZERO screws/boxes 53\"–77\" AFF on Kitchen back (13\"–27-1/2\" N).", "Conciliar alimentador 80A/#4 vs. 100A/#3 con NEXT HVAC antes de cortar muescas o cerrar muro; CERO tornillos 53\"–77\" AFF detrás en Cocina.", "Согласовать ввод 80А/#4 или 100А/#3 с NEXT HVAC до вырезов и зашивки; БЕЗ саморезов 53\"–77\" со стороны кухни.")) + '</li>' +
            '<li><strong>' + esc(t("3. Attic Door-4 Hatch Cut Hold (6j3RvWmJ329qPCc7) & @verification-photo Gate:", "3. Pausa Corte Escotilla Puerta 4 (6j3RvWmJ329qPCc7) y Fotos:", "3. Пауза выреза люка Двери 4 (6j3RvWmJ329qPCc7) и фотофиксация:")) + '</strong> ' + esc(t("Do NOT cut outside-Door-4 24\"×36\" hatch before rescheduled NEXT planning markout; verify South window CL (87\" vs 90\" W) before fastening S2 & DW/GD; pull separate pre-tile Toilet T1 12/2 leg; capture @verification-photo before any close-in.", "NO cortar escotilla 24\"×36\" afuera Puerta 4 antes de la visita reprogramada de NEXT; verificar eje ventana Sur (87\"/90\") antes de fijar S2/DW-GD; foto obligatoria antes de cerrar.", "НЕ вырезать люк 24\"×36\" у Двери 4 до переноса визита NEXT; проверить ось южного окна (87\"/90\") до крепежа S2/DW-GD; обязательное фото до зашивки.")) + '</li>' +
          '</ul>' +
        '</div>' +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Owner-Supplied Eaton Type BR Breakers (12 Total + 1 Handle Lock; NEXT HVAC Supplies #15 & #16)", "Pastillas Eaton Tipo BR Propietaria (12 Total + 1 Bloqueo; NEXT HVAC #15 y #16)", "Автоматы Eaton Type BR от владельца (12 шт. + 1 фиксатор; NEXT HVAC #15 и #16)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li><strong>2× 20A Dual-Function AFCI/GFCI (BRN120A1CS / BRP120DF)</strong> — #4 Fridge, #14 WashTower</li>' +
            '<li><strong>1× 15A Dual-Function AFCI/GFCI (BRN115A1CS pigtail / BRP115DF plug-on)*</strong> — #7 Gas Range (*confirm Viking manual p. 4 vs BRN115AFCS with C-10)</li>' +
            '<li><strong>5× 20A AFCI-Only (BRN120AFCS / BRP120AF)</strong> — #1, #2, #3, #5, #10</li>' +
            '<li><strong>3× 15A AFCI-Only (BRN115AFCS / BRP115AF)</strong> — #6 Disposal, #8 Hood (+ 1× BRLWCS lock, confirm vs BRLW1), #9 Kitchen Lights</li>' +
            '<li><strong>1× 20A Standard (BR120)</strong> — #13 Bathroom All-in-One (AFCI-exempt per CEC 210.12(B))</li>' +
          '</ul>' +
        '</div>' +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Owner-Supplied TR Wall Receptacles (23 Total; Excludes NEXT HVAC #16 Attic GFCI)", "Contactos de Muro TR Propietaria (23 Total; Excluye GFCI Ático #16 NEXT HVAC)", "Розетки TR от владельца (23 шт.; без чердачного УЗО #16 NEXT HVAC)")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li><strong>6× 20A White TR Self-Test Slim GFCI (GFTR2-W)</strong> — #1 East 1, #2 South 1, #3 West 1, #5 DW (LINE-only), #13 Bath V1 &amp; T1 (LINE-only)</li>' +
            '<li><strong>1× 15A White TR Self-Test Slim GFCI (GFTR1-W, 5-15R)</strong> — #6 Disposal (LINE-only)</li>' +
            '<li><strong>2× Recessed TR Receptacles</strong> — #4 Fridge (15A White TR Recessed Duplex per 210.21(B)(3) or 20A Single 5-20R @ 15\" AFF) + #7 Range (15A White TR Recessed @ 3\" AFF)</li>' +
            '<li><strong>9× Plain White TR Decorator Duplex (1× 10-pk)</strong> — #1 East 2, #2 South 2, #3 West 2, #14 Laundry, #10 D2, D3, L2, L5, H1</li>' +
            '<li><strong>5× Plain Black TR Decorator Duplex (HOLD until post-inspection #10 release)</strong> — #10 Bedroom B1–B5 (11-1/2\" AFF horizontal)</li>' +
          '</ul>' +
        '</div>';
    }

    var prevDisabled = stepIdx <= 0 ? " disabled" : "";
    var nextHidden = stepIdx >= STEPS.length - 1 ? ' style="visibility:hidden"' : "";

    host.innerHTML =
      stepPills +
      '<div class="u4h-head"><h2 class="u4h-title">' + esc(title) + '</h2><p class="u4h-sub">' + esc(sub) + '</p></div>' +
      inner +
      '<div class="u4h-pager">' +
        '<button type="button" class="u4h-btn" data-nav="-1"' + prevDisabled + '>' + esc(t("← Prev", "← Ant.", "← Назад")) + '</button>' +
        '<span class="u4h-step-count">' + esc(t("Step " + (stepIdx + 1) + " of " + STEPS.length, "Paso " + (stepIdx + 1) + " de " + STEPS.length, "Шаг " + (stepIdx + 1) + " из " + STEPS.length)) + '</span>' +
        '<button type="button" class="u4h-btn is-primary" data-nav="1"' + nextHidden + '>' + esc(t("Next →", "Sig. →", "Далее →")) + '</button>' +
      '</div>';

    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      window.U4PlanNav.reportPlanContext();
    }
  }

  function wireEvents() {
    var host = document.getElementById("u4hBody");
    if (!host) return;
    host.addEventListener("click", function (ev) {
      var btn = ev.target.closest("[data-step],[data-nav],[data-mmode],[data-fl],[data-rtab],[data-pfilt],[data-afilt],[data-asw],[data-cir]");
      if (!btn) return;
      if (btn.hasAttribute("data-step")) {
        state.step = btn.getAttribute("data-step");
        window.scrollTo(0, 0);
      } else if (btn.hasAttribute("data-nav")) {
        var idx = STEPS.findIndex(function (s) { return s.id === state.step; });
        var nxt = idx + parseInt(btn.getAttribute("data-nav"), 10);
        if (nxt >= 0 && nxt < STEPS.length) {
          state.step = STEPS[nxt].id;
          window.scrollTo(0, 0);
        }
      } else if (btn.hasAttribute("data-mmode")) {
        state.mapMode = btn.getAttribute("data-mmode");
      } else if (btn.hasAttribute("data-fl")) {
        state.floorDown = btn.getAttribute("data-fl") === "done";
      } else if (btn.hasAttribute("data-rtab")) {
        state.roomTab = btn.getAttribute("data-rtab");
      } else if (btn.hasAttribute("data-pfilt")) {
        state.panelFilter = btn.getAttribute("data-pfilt");
      } else if (btn.hasAttribute("data-afilt")) {
        state.atticFilter = btn.getAttribute("data-afilt");
      } else if (btn.hasAttribute("data-asw")) {
        state.atticSwitchOpt = btn.getAttribute("data-asw");
      } else if (btn.hasAttribute("data-cir")) {
        state.selectedCircuit = btn.getAttribute("data-cir");
        state.selectedBoxLabel = btn.getAttribute("data-box") || "";
      }
      render();
    });
  }

  /* ── PERSISTENT SHELL AI CONTROL BRIDGE (window.U4PlanControl) ── */
  window.U4PlanControl = {
    showView: function (args) {
      args = args || {};
      if (args.step != null && args.step !== "") {
        var n = parseInt(args.step, 10);
        if (!isNaN(n) && n >= 1 && n <= STEPS.length) {
          state.step = STEPS[n - 1].id;
        } else {
          var sMatch = STEPS.find(function (s) { return s.id === String(args.step); });
          if (sMatch) state.step = sMatch.id;
        }
      }
      if (args.room) {
        var rMatch = ROOM_TABS.find(function (rt) { return rt.id === String(args.room); });
        if (rMatch) {
          state.step = "walls";
          state.roomTab = rMatch.id;
        }
      }
      if (args.wall && ["east", "south", "west", "north"].indexOf(String(args.wall).toLowerCase()) >= 0) {
        state.step = "walls";
        state.roomTab = "kitchen";
      }
      render();
      return window.U4PlanControl.getState();
    },
    applyChange: function (args) {
      args = args || {};
      var act = String(args.action || "").toLowerCase();
      if (act === "floor" || act === "datum") {
        state.floorDown = String(args.value || "").toLowerCase() === "done" || String(args.value || "").toLowerCase() === "finished";
        render();
        return true;
      }
      if (act === "circuit" && args.value) {
        state.selectedCircuit = String(args.value);
        render();
        return true;
      }
      return false;
    },
    getState: function () {
      return {
        planId: "kitchen-electrical",
        revision: "Rev R9",
        step: state.step,
        roomTab: state.roomTab,
        mapMode: state.mapMode,
        floorDown: state.floorDown,
        selectedCircuit: state.selectedCircuit,
        summary: "Whole-Unit Electrical Rev R9 (14 New + 6 Open Spares, Option 2 Wall-Reset Hybrid) · Step: " + state.step
      };
    }
  };

  function boot() {
    if (window.U4PlanNav && typeof window.U4PlanNav.init === "function") {
      window.U4PlanNav.init({
        planId: "kitchen-electrical",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function () { render(); },
        onThemeChange: function () { render(); }
      });
      var bp = window.U4PlanNav.getBootParams ? window.U4PlanNav.getBootParams() : {};
      if (bp.step) window.U4PlanControl.showView({ step: bp.step });
    }
    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "kitchen-electrical",
        room: "electrical",
        titleEn: "Whole-Unit Electrical (Rev R9)",
        titleEs: "Eléctrico General (Rev R9)",
        getContext: function () { return window.U4PlanControl.getState().summary; }
      });
    }
    wireEvents();
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
})();
