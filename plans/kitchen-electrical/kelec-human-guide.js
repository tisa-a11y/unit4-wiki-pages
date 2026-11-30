/* ============================================================================
   Unit 4 Whole-Unit Interactive Electrical Plan (Rev R9 · Option 2 Hybrid)
   14 New Subpanel Circuits (#1–#10, #13–#16) + 6 Open Spares (#11, #12, #17–#20)
   - Full 1:1 Whole-Unit Floor Plan with real walls, doors, compass, color-coded
     circuits #1–#16 + Existing Panel, box labels, homerun arrows & circuit filter
   - Room Wall-Elevation Drill-Downs for ALL 6 room groups + bare-subfloor +t toggle
   - Interactive 2-Column 20-Space Eaton BRP20L125G Panel Schedule + Master PDF bar
   - Unified #u4-human-app / U4PlanNav / U4ZoomPan / U4PinDragger / Persistent Shell
   - Complete EN | ES | RU parity · Zero $ prices · Zero Private IDs · Ephemeral pins
   ============================================================================ */
(function () {
  "use strict";

  var STEPS = [
    { id: "outlets",     en: "1. Whole-Unit 1:1 Map",   es: "1. Mapa General 1:1",      ru: "1. План квартиры 1:1" },
    { id: "walls",       en: "2. Room Elevations",      es: "2. Elevaciones y Cuartos", ru: "2. Развёртки комнат" },
    { id: "panel",       en: "3. Eaton 20-Sp Panel",    es: "3. Tablero Eaton 20-Esp",  ru: "3. Щит Eaton 20 мест" },
    { id: "attic-runs",  en: "4. Attic 1:1 Map",        es: "4. Mapa Ático 1:1",        ru: "4. План чердака 1:1" },
    { id: "attic-guide", en: "5. Attic Rules",          es: "5. Reglas del Ático",      ru: "5. Правила чердака" },
    { id: "holds",       en: "6. Holds & Takeoff",      es: "6. Pausas y Materiales",   ru: "6. Паузы и комплект" }
  ];

  var ROOM_TABS = [
    { id: "kitchen",       en: "1. Kitchen (#1–#9)",          es: "1. Cocina (#1–#9)",           ru: "1. Кухня (#1–#9)" },
    { id: "living-dining", en: "2. Living & Dining (#10)",    es: "2. Sala y Comedor (#10)",     ru: "2. Гостиная и столовая (#10)" },
    { id: "bathroom",      en: "3. Bathroom (#13)",           es: "3. Baño (#13)",               ru: "3. Ванная (#13)" },
    { id: "laundry",       en: "4. Laundry Closet (#14)",     es: "4. Lavandería (#14)",         ru: "4. Прачечная (#14)" },
    { id: "bedroom-hall",  en: "5. Bedroom & Hall (#10)",     es: "5. Recámara y Pasillo (#10)", ru: "5. Спальня и коридор (#10)" },
    { id: "attic-safety",  en: "6. Attic & Smoke/CO (#15–16)",es: "6. Ático y Humo/CO (#15–16)", ru: "6. Чердак и дым/CO (#15–16)" }
  ];

  var CIRCUITS = [
    { sp: 1, id: "SA-A", grp: "kitchen", col: "#D97706", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      shortEn: "Kitchen East Counter", shortEs: "Cubierta Este", shortRu: "Фартук Восток",
      en: "Kitchen East Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Este Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Восток — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "East 1 (10\" N, 20A Slim GFCI LINE/LOAD) -> East 2 (45\" N, Plain TR LOAD) @ 44\" AFF (+t) · 50\" bore band",
      routeEs: "Este 1 (10\" N, GFCI 20A LINE/LOAD) -> Este 2 (45\" N, TR LOAD) @ 44\" AFF (+t) · franja 50\"",
      routeRu: "East 1 (10\" С, УЗО 20А LINE/LOAD) -> East 2 (45\" С, TR LOAD) @ 44\" AFF (+t) · зона 50\"" },
    { sp: 2, id: "SA-B", grp: "kitchen", col: "#B45309", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      shortEn: "Kitchen South Counter", shortEs: "Cubierta Sur", shortRu: "Фартук Юг",
      en: "Kitchen South Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Sur Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Юг — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "South 1 (24\" W, 20A Slim GFCI LINE/LOAD) -> South 2 (62\" W* HOLD verify 87\"/90\" CL, Plain TR LOAD) @ 44\" AFF (+t)",
      routeEs: "Sur 1 (24\" O, GFCI 20A LINE/LOAD) -> Sur 2 (62\" O* PAUSA eje 87\"/90\", TR LOAD) @ 44\" AFF (+t)",
      routeRu: "South 1 (24\" З, УЗО 20А LINE/LOAD) -> South 2 (62\" З* ПАУЗА ось 87\"/90\", TR LOAD) @ 44\" AFF (+t)" },
    { sp: 3, id: "SA-C", grp: "kitchen", col: "#CA8A04", st: "NEW", amp: "20A", cat: "BRN120AFCS + Wall GFCI", wire: "12/2 Yellow",
      shortEn: "Kitchen West Counter", shortEs: "Cubierta Oeste", shortRu: "Фартук Запад",
      en: "Kitchen West Counter — 20A AFCI-Only (BRN120AFCS) + Wall GFCI",
      es: "Cubierta Oeste Cocina — 20A AFCI (BRN120AFCS) + GFCI muro",
      ru: "Столешница Запад — 20А AFCI (BRN120AFCS) + УЗО розетка",
      routeEn: "West 1 (9\" N, 20A Slim GFCI LINE/LOAD) -> West 2 (57\" N, Plain TR LOAD) @ 44\" AFF (+t), ~1\" tile mud rings on X=31.5\" wall",
      routeEs: "Oeste 1 (9\" N, GFCI 20A LINE/LOAD) -> Oeste 2 (57\" N, TR LOAD) @ 44\" AFF (+t), aros ~1\" en muro X=31.5\"",
      routeRu: "West 1 (9\" С, УЗО 20А LINE/LOAD) -> West 2 (57\" С, TR LOAD) @ 44\" AFF (+t), рамки ~1\" на стене X=31.5\"" },
    { sp: 4, id: "REF", grp: "kitchen", col: "#1D4ED8", st: "NEW", amp: "20A", cat: "BRN120A1CS (Panel DF)", wire: "12/2 Yellow",
      shortEn: "Haier 28\" Fridge", shortEs: "Refrigerador 28\"", shortRu: "Холодильник 28\"",
      en: "Fridge — 20A Dual-Function at Panel (BRN120A1CS)",
      es: "Refrigerador — 20A Doble Función en tablero (BRN120A1CS)",
      ru: "Холодильник — 20А АВДТ в щите (BRN120A1CS)",
      routeEn: "REF-1: 15A White TR Recessed Duplex (CEC/NEC 210.21(B)(3)) or 20A Single Recessed (5-20R) @ East 68\" N, 15\" AFF behind 54\"–82\" bay",
      routeEs: "REF-1: Doble Empotrado 15A TR Blanco (210.21(B)(3)) o Sencillo 20A (5-20R) @ Este 68\" N, 15\" AFF tras bahía 54\"–82\"",
      routeRu: "REF-1: двойная утопленная 15А TR (210.21(B)(3)) или одиночная 20А (5-20R) @ Восток 68\" С, 15\" AFF за нишей 54\"–82\"" },
    { sp: 5, id: "DW", grp: "kitchen", col: "#2563EB", st: "NEW", amp: "20A", cat: "BRN120AFCS + Under-Sink GFCI", wire: "12/2 Yellow",
      shortEn: "24\" Dishwasher", shortEs: "Lavavajillas 24\"", shortRu: "Посудомойка 24\"",
      en: "Dishwasher — 20A AFCI-Only (BRN120AFCS) + Under-Sink GFCI",
      es: "Lavavajillas — 20A AFCI (BRN120AFCS) + GFCI bajo fregadero",
      ru: "Посудомойка — 20А AFCI (BRN120AFCS) + УЗО под мойкой",
      routeEn: "Under-Sink deep 2-Gang LEFT yoke (76\" W* HOLD, 14\" AFF), 20A Slim GFCI LINE-only, separate neutral (24\" finished-front DW)",
      routeEs: "Caja doble profunda bajo tarja yugo IZQ. (76\" O* PAUSA, 14\" AFF), GFCI 20A solo LINE, neutro separado",
      routeRu: "Глубокая двойная коробка под мойкой ЛЕВ. (76\" З* ПАУЗА, 14\" AFF), УЗО 20А только LINE, отдельная нейтраль" },
    { sp: 6, id: "GD", grp: "kitchen", col: "#3B82F6", st: "NEW", amp: "15A", cat: "BRN115AFCS + Under-Sink GFCI", wire: "14/2 White",
      shortEn: "Garbage Disposal", shortEs: "Triturador", shortRu: "Измельчитель",
      en: "Disposal — 15A AFCI-Only (BRN115AFCS) + Under-Sink GFCI",
      es: "Triturador — 15A AFCI (BRN115AFCS) + GFCI bajo fregadero",
      ru: "Измельчитель — 15А AFCI (BRN115AFCS) + УЗО под мойкой",
      routeEn: "Under-Sink deep 2-Gang RIGHT yoke (76\" W* HOLD, 14\" AFF), 15A (5-15R) Slim GFCI LINE-only + Air Button (90\" W*)",
      routeEs: "Caja doble profunda bajo tarja yugo DER. (76\" O* PAUSA, 14\" AFF), GFCI 15A (5-15R) solo LINE + Botón Aire (90\" O*)",
      routeRu: "Глубокая двойная коробка под мойкой ПРАВ. (76\" З* ПАУЗА, 14\" AFF), УЗО 15А (5-15R) только LINE + пневмокнопка (90\" З*)" },
    { sp: 7, id: "RG", grp: "kitchen", col: "#DC2626", st: "NEW", amp: "15A", cat: "BRN115A1CS / BRP115DF*", wire: "14/2 White",
      shortEn: "Viking 30\" Range", shortEs: "Estufa Viking 30\"", shortRu: "Плита Viking 30\"",
      en: "Gas Range — 15A Dual-Function at Panel (BRN115A1CS / BRP115DF)*",
      es: "Estufa de Gas — 15A Doble Función en tablero (BRN115A1CS / BRP115DF)*",
      ru: "Газовая плита — 15А АВДТ в щите (BRN115A1CS / BRP115DF)*",
      routeEn: "RG-1 15A White TR Recessed (West 33\" N, 3\" AFF low Viking pocket beside <=2\" gas shutoff; *check Viking manual p. 4 with C-10)",
      routeEs: "RG-1 Empotrado 15A TR Blanco (Oeste 33\" N, 3\" AFF junto a llave de gas <=2\"; *confirmar manual Viking p. 4 con C-10)",
      routeRu: "RG-1 утопленная 15А TR (Запад 33\" С, 3\" AFF рядом с газовым краном <=2\"; *сверить стр. 4 Viking с C-10)" },
    { sp: 8, id: "HD", grp: "kitchen", col: "#B91C1C", st: "NEW", amp: "15A", cat: "BRN115AFCS + BRLWCS*", wire: "14/2 White",
      shortEn: "Zephyr Range Hood", shortEs: "Campana Zephyr", shortRu: "Вытяжка Zephyr",
      en: "Range Hood — 15A AFCI-Only (BRN115AFCS) + BRLWCS Lock*",
      es: "Campana — 15A AFCI (BRN115AFCS) + Bloqueo BRLWCS*",
      ru: "Вытяжка — 15А AFCI (BRN115AFCS) + Фиксатор BRLWCS*",
      routeEn: "Hardwired Zephyr flush 1-gang 2\"×3\" (~1\" proud, West 33\" ± 2-1/4\" N, 83\"–86\" AFF; zero outlet/GFCI; *confirm BRLWCS vs BRLW1)",
      routeEs: "Conexión directa Zephyr 1-gang 2\"×3\" (~1\" salida, Oeste 33\" ± 2-1/4\" N, 83\"–86\" AFF; *confirmar BRLWCS vs BRLW1)",
      routeRu: "Прямое подключение Zephyr 1-gang 2\"×3\" (~1\" выступ, Запад 33\" ± 2-1/4\" С, 83\"–86\" AFF; *уточнить BRLWCS/BRLW1)" },
    { sp: 9, id: "LT", grp: "kitchen", col: "#A16207", st: "NEW", amp: "15A", cat: "BRN115AFCS", wire: "14/2 White",
      shortEn: "Kitchen Lights", shortEs: "Luces Cocina", shortRu: "Свет кухни",
      en: "Kitchen Lights — 15A AFCI-Only (BRN115AFCS)",
      es: "Luces de Cocina — 15A AFCI (BRN115AFCS)",
      ru: "Свет кухни — 15А AFCI (BRN115AFCS)",
      routeEn: "Entry 3-Switch (North 6\" W of NE, 48\" AFF) -> Main Light, Sink Pendants (75\"/99\" W), Under-Cab LEDs",
      routeEs: "3-Apagadores Entrada (Norte 6\" O de NE, 48\" AFF) -> Luz Central, Colgantes (75\"/99\" O), LEDs Bajo Gabinete",
      routeRu: "3-выключатель входа (Север 6\" З от СВ, 48\" AFF) -> основной свет, подвесы (75\"/99\" З), подсветка" },
    { sp: 10, id: "COMMON-R", grp: "unit", col: "#0284C7", st: "NEW ONLY", amp: "20A", cat: "BRN120AFCS", wire: "12/2 Yellow",
      shortEn: "New Common Outlets", shortEs: "Contactos Nuevos", shortRu: "Новые розетки",
      en: "New Common-Room Outlets ONLY — 20A AFCI-Only (BRN120AFCS)",
      es: "Contactos Nuevos Comunes SOLO — 20A AFCI (BRN120AFCS)",
      ru: "Новые розетки комнат ТОЛЬКО — 20А AFCI (BRN120AFCS)",
      routeEn: "New drops ONLY: D2, D3, L2, L5, H1 (Plain White TR @ 18\" AFF) + Bed B1–B5 (Plain Black TR @ 11-1/2\" AFF) — HOLD empty-ENT no-wire-pull before inspection!",
      routeEs: "SOLO bajadas nuevas: D2, D3, L2, L5, H1 (Blancos @ 18\" AFF) + Rec B1–B5 (Negros @ 11-1/2\" AFF) — ¡PAUSA ENT vacía sin cablear hasta inspección!",
      routeRu: "ТОЛЬКО новые линии: D2, D3, L2, L5, H1 (белые @ 18\" AFF) + спальня B1–B5 (чёрные @ 11-1/2\" AFF) — ПАУЗА пустая гофра ENT до инспекции!" },
    { sp: 11, id: "SPARE-11", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare (Bed Split)", shortEs: "Reserva (Recámara)", shortRu: "Резерв (Спальня)",
      en: "Open Spare — Future Bedroom / Room Outlet Split",
      es: "Reserva Libre — División futura recámara / cuartos",
      ru: "Резерв — будущее разделение спальни / комнат",
      routeEn: "Split-ready from accessible Attic J-Box with zero drywall demo",
      routeEs: "Lista para dividir desde Caja en Ático sin romper tablaroca",
      routeRu: "Готово к отделению из чердачной коробки без вскрытия ГКЛ" },
    { sp: 12, id: "SPARE-12", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare (Ex. Lights)", shortEs: "Reserva (Luces Ex.)", shortRu: "Резерв (Старый свет)",
      en: "Open Spare — Original Room Lights Stay on Existing Panel (0 Spaces)",
      es: "Reserva Libre — Luces originales quedan en Tablero Existente (0 espacios)",
      ru: "Резерв — родной свет остаётся на существующем щите (0 мест)",
      routeEn: "Existing Panel keeps Living, Dining, Bedroom & Hallway lights, switches & 3-way travelers (0 spaces used here)",
      routeEs: "El Tablero Existente conserva luces, apagadores y 3-vías de Sala, Comedor, Recámara y Pasillo (0 espacios aquí)",
      routeRu: "Существующий щит сохраняет свет, выключатели и проходные схемы гостиной, столовой, спальни и коридора (0 мест здесь)" },
    { sp: 13, id: "BATH", grp: "unit", col: "#15803D", st: "NEW", amp: "20A", cat: "BR120 + 2× LINE GFCIs", wire: "100% 12/2 Yellow",
      shortEn: "Bathroom All-in-One", shortEs: "Baño Todo-en-Uno", shortRu: "Ванная (100% 12/2)",
      en: "Bathroom All-in-One — 20A Standard (BR120, AFCI-Exempt) + 2× Wall GFCIs",
      es: "Baño Todo-en-Uno — 20A Estándar (BR120) + 2× GFCI muro",
      ru: "Ванная — 20А Стандарт (BR120, без AFCI) + 2× УЗО розетки",
      routeEn: "100% 12/2 Yellow via Bath J-Box: Vanity V1 (48\" AFF West) & Toilet T1 (12\"–13\" AFF East, sep. pre-tile leg for #19) LINE-only GFCIs + Sconces, Damp/Wet Light, Fan",
      routeEs: "100% 12/2 Amarillo vía Caja Baño: Lavabo V1 (48\" Oeste) e Inodoro T1 (12\"–13\" Este, ramal pre-azulejo #19) GFCI solo LINE + Apliques, Luz, Extractor",
      routeRu: "100% 12/2 жёлтый через Bath JB: V1 (48\" Запад) и T1 (12\"–13\" Восток, отд. спуск до плитки #19) УЗО только LINE + бра, свет, вентилятор" },
    { sp: 14, id: "LAUN", grp: "unit", col: "#C2410C", st: "NEW", amp: "20A", cat: "BRN120A1CS (Panel DF)", wire: "12/2 Yellow",
      shortEn: "Laundry WashTower", shortEs: "Lavandería LG", shortRu: "Прачечная LG",
      en: "Laundry WashTower — 20A Dual-Function at Panel (BRN120A1CS)",
      es: "Lavandería WashTower — 20A Doble Función en tablero (BRN120A1CS)",
      ru: "Прачечная WashTower — 20А АВДТ в щите (BRN120A1CS)",
      routeEn: "1× Plain White TR Duplex on East/Right wall @ 38\" AFF (both 120V LG WKG101HVA plugs; clears 8-1/4\" Murphy bookcase door)",
      routeEs: "1× Contacto Doble Blanco TR en muro Este/derecho @ 38\" AFF (ambos enchufes 120V LG WKG101HVA; libra puerta Murphy 8-1/4\")",
      routeRu: "1× белая двойная розетка TR на восточной/правой стене @ 38\" AFF (обе вилки 120В LG WKG101HVA; зазор двери Murphy 8-1/4\")" },
    { sp: 15, id: "HVAC", grp: "unit", col: "#1E293B", st: "NEXT HVAC", amp: "15A/20A", cat: "NEXT HVAC Scope", wire: "12/2 Yellow",
      shortEn: "Attic Furnace F1", shortEs: "Calefactor F1", shortRu: "Печь чердака F1",
      en: "Attic Furnace F1 — 15A/20A per Nameplate (NEXT HVAC Scope)",
      es: "Calefactor Ático F1 — 15A/20A según placa (Alcance NEXT HVAC)",
      ru: "Печь на чердаке F1 — 15А/20А по шильдику (Зона NEXT HVAC)",
      routeEn: "Dedicated run to F1 local Disconnect @ attic platform (174\", 258\") — NEXT HVAC supplies & terminates",
      routeEs: "Línea dedicada al desconectador local F1 en plataforma del ático (174\", 258\") — suministra y conecta NEXT HVAC",
      routeRu: "Выделенная линия к рубильнику печи F1 на чердачной площадке (174\", 258\") — поставка и монтаж NEXT HVAC" },
    { sp: 16, id: "ATTIC-SVC", grp: "unit", col: "#0F766E", st: "NEXT HVAC", amp: "15A", cat: "NEXT HVAC + LINE GFCI", wire: "14/2 White",
      shortEn: "Attic Service & LEDs", shortEs: "Servicio Ático", shortRu: "Сервис чердака",
      en: "Attic Service & Lights — 15A AFCI/Std + LINE GFCI (NEXT HVAC Scope)",
      es: "Servicio y Luces Ático — 15A + GFCI LINE (Alcance NEXT HVAC)",
      ru: "Сервис и свет чердака — 15А + УЗО LINE (Зона NEXT HVAC)",
      routeEn: "LINE-only 15A TR GFCI <=25 ft from F1 (LOAD taped off), Hatch Switch outside Door 4, 2× enclosed rafter LEDs — NEXT HVAC scope (Smoke/CO = 10-yr sealed battery)",
      routeEs: "GFCI 15A solo LINE <=25 pies de F1 (LOAD encintado), Apagador fuera Puerta 4, 2× LEDs cerrados — NEXT HVAC (Humo/CO = batería sellada 10 años)",
      routeRu: "УЗО 15А только LINE <=25 фут. от F1 (LOAD изолирован), выкл. у Двери 4, 2× закрытых LED — NEXT HVAC (Дым/CO = батарея 10 лет)" },
    { sp: 17, id: "SPARE-17", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare (Liv/Din)", shortEs: "Reserva (Sala/Com)", shortRu: "Резерв (Гост/Стол)",
      en: "Open Spare — Future Living / Dining Split", es: "Reserva Libre — División futura Sala / Comedor", ru: "Резерв — будущее разделение гостиной / столовой",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" },
    { sp: 18, id: "SPARE-18", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare (Bed)", shortEs: "Reserva (Recámara)", shortRu: "Резерв (Спальня)",
      en: "Open Spare — Future Bedroom Split", es: "Reserva Libre — División futura Recámara", ru: "Резерв — будущее разделение спальни",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" },
    { sp: 19, id: "SPARE-19", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare (Bidet)", shortEs: "Reserva (Bidet)", shortRu: "Резерв (Биде)",
      en: "Open Spare — Future Toilet Bidet Split (from Bath J-Box)", es: "Reserva Libre — Futuro Bidet Inodoro (desde Caja Baño)", ru: "Резерв — будущая линия биде (от коробки ванной)",
      routeEn: "Pre-tile Toilet T1 12/2 leg already separated in Bath J-Box", routeEs: "Ramal 12/2 pre-azulejo T1 ya separado en Caja Baño", routeRu: "Отдельный спуск 12/2 к унитазу T1 уже выведен в коробку ванной" },
    { sp: 20, id: "SPARE-20", grp: "spare", col: "#94A3B8", st: "SPARE", amp: "—", cat: "Open Spare", wire: "—",
      shortEn: "Open Spare", shortEs: "Reserva Libre", shortRu: "Резерв",
      en: "Open Spare — Future Expansion", es: "Reserva Libre — Expansión futura", ru: "Резерв — дальнейшее расширение",
      routeEn: "Reserved full-size subpanel space", routeEs: "Espacio libre tamaño completo", routeRu: "Полноразмерное резервное место" }
  ];

  var EXISTING_PANEL_INFO = {
    sp: "EX", id: "EXISTING", grp: "existing", col: "#64748B", st: "EXISTING PANEL", amp: "Existing", cat: "0 Subpanel Spaces", wire: "Existing",
    en: "Existing Panel — Reused Room Lights, Switches & Outlets (0 Subpanel Spaces)",
    es: "Tablero Existente — Luces, Apagadores y Contactos Reusados (0 Espacios en Subpanel)",
    ru: "Существующий щит — сохранённый свет, выключатели и розетки (0 мест в субщитке)",
    routeEn: "Keeps D1, D4, L1, L3, L4 outlets + all original Living, Dining, Bedroom & Hallway switches, 3-way travelers, and ceiling lights on Existing Panel.",
    routeEs: "Mantiene contactos D1, D4, L1, L3, L4 y luces/apagadores originales de Sala, Comedor, Recámara y Pasillo en el Tablero Existente.",
    routeRu: "Сохраняет розетки D1, D4, L1, L3, L4 и родной свет/выключатели гостиной, столовой, спальни и коридора на существующем щите."
  };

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
    circuitFilter: "all", // "all" | "SA-A".."ATTIC-SVC" | "EXISTING"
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
    if (window.U4PlanNav && typeof window.U4PlanNav.getLang === "function") return window.U4PlanNav.getLang();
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
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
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

  function getCircuitObj(id) {
    if (id === "EXISTING") return EXISTING_PANEL_INFO;
    return CIRCUITS.find(function (c) { return c.id === id; }) || CIRCUITS[0];
  }

  function svgCompass(cx, cy) {
    return '<g transform="translate(' + cx + ',' + cy + ')">' +
      '<circle r="15" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.3"/>' +
      '<polygon points="0,-9.5 3.2,-1.5 0,-3.8 -3.2,-1.5" fill="#DC2626"/>' +
      '<text x="0" y="-10.5" text-anchor="middle" font-size="6.8" font-weight="800" fill="#DC2626">' + t("N", "N", "С") + '</text>' +
      '<text x="0" y="12.2" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + t("S", "S", "Ю") + '</text>' +
      '<text x="10.2" y="2.4" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + t("E", "E", "В") + '</text>' +
      '<text x="-10.2" y="2.4" text-anchor="middle" font-size="6.6" font-weight="700" fill="#334155">' + t("W", "O", "З") + '</text>' +
    '</g>';
  }

  function datumBannerHtml() {
    var modeTxt = state.floorDown
      ? t("Finished Floor Mode (AFF = 0\" offset)", "Modo Piso Terminado (AFF = 0\")", "Режим чистового пола (AFF = 0\")")
      : t("Bare Subfloor Down — add +3/4\" (+t, confirm on site) to all AFF heights", "Subpiso descubierto — sume +3/4\" (+t, confirmar en obra) a todas las alturas AFF", "Открыт черновой пол — добавляйте +3/4\" (+t, уточнить на месте) ко всем высотам AFF");
    return '<div class="u4h-datum-strip"><strong>' + esc(t("Datum:", "Referencia:", "Отметка:")) + '</strong> ' + esc(modeTxt) + '</div>';
  }

  function masterPdfBarHtml() {
    return '<div class="u4h-master-pdf-bar">' +
      '<span><strong>' + esc(t("Master Sheet Set (E-01–E-06 · Rev R9):", "Juego Maestro (E-01–E-06 · Rev R9):", "Мастер-листы (E-01–E-06 · Ред. R9):")) + '</strong> ' +
        esc(t("Whole-Unit Plan, Kitchen & Room Elevations, 20-Space Panel & Attic", "Planta General, Elevaciones, Tablero 20-Espacios y Ático", "План квартиры, развёртки комнат, щит 20 мест и чердак")) + '</span>' +
      '<button type="button" class="u4h-btn is-primary" id="u4MasterPdfBtn">' + esc(t("⬇ Export / Print Master PDF (E-01–E-06)", "⬇ Exportar / Imprimir PDF Maestro", "⬇ Печать / PDF Мастер-листов")) + '</button>' +
    '</div>';
  }

  /* ── TAB 1: FULL 1:1 WHOLE-UNIT FLOOR PLAN WITH CLICKABLE CIRCUIT FILTER, BOX LABELS & HOMERUN ARROWS ── */
  function renderWholeUnitMapSvg() {
    var S = 1.12;
    var ox = 56, oy = 42;
    function ux(x) { return ox + x * S; }
    function uy(y) { return oy + y * S; }
    var flt = state.circuitFilter;
    function opFor(cirId) { return (flt === "all" || flt === cirId) ? "1" : "0.14"; }
    function isHi(cirId) { return flt === cirId || (flt === "all" && state.selectedCircuit === cirId); }

    var masterCoords = {};
    if (window.U4_ELECTRICAL_MASTER && window.U4_ELECTRICAL_MASTER.devices_by_room_and_elevation && typeof window.U4_ELECTRICAL_MASTER.devices_by_room_and_elevation === "object") {
      var byRoom = window.U4_ELECTRICAL_MASTER.devices_by_room_and_elevation;
      var rmList = Array.isArray(byRoom) ? byRoom : Object.keys(byRoom).map(function (k) { return byRoom[k]; });
      rmList.forEach(function (rm) {
        var devArr = Array.isArray(rm) ? rm : (rm && Array.isArray(rm.devices) ? rm.devices : []);
        devArr.forEach(function (d) {
          if (d && d.id && typeof d.x_in === "number" && typeof d.y_in === "number") {
            masterCoords[d.id] = [d.x_in, d.y_in];
          }
        });
      });
    }

    function devBox(x, y, cirId, lbl, lx, ly, anchor, tip, col, devId) {
      if (devId && masterCoords[devId]) {
        x = masterCoords[devId][0];
        y = masterCoords[devId][1];
      }
      var op = opFor(cirId);
      var hi = isHi(cirId);
      var idAttr = devId ? ' data-dev-id="' + esc(devId) + '" data-x-in="' + x + '" data-y-in="' + y + '"' : '';
      return '<g data-cir="' + cirId + '"' + idAttr + ' data-box="' + esc(tip) + '" opacity="' + op + '" style="cursor:pointer">' +
        '<title>' + esc(tip) + '</title>' +
        '<circle cx="' + ux(x).toFixed(1) + '" cy="' + uy(y).toFixed(1) + '" r="' + (hi ? "5.4" : "4.1") + '" fill="' + (hi ? "#F59E0B" : col) + '" stroke="#0F2537" stroke-width="1.3"/>' +
        '<text x="' + (ux(x) + lx).toFixed(1) + '" y="' + (uy(y) + ly).toFixed(1) + '" text-anchor="' + anchor + '" font-size="6.1" font-weight="800" fill="' + (hi ? "#991B1B" : "#0F2537") + '">' + esc(lbl) + '</text>' +
      '</g>';
    }

    function exDot(x, y, lbl, lx, ly, tip) {
      var op = opFor("EXISTING");
      return '<g data-cir="EXISTING" data-box="' + esc(tip) + '" opacity="' + op + '" style="cursor:pointer">' +
        '<title>' + esc(tip) + '</title>' +
        '<circle cx="' + ux(x).toFixed(1) + '" cy="' + uy(y).toFixed(1) + '" r="3.9" fill="#FFFFFF" stroke="#475569" stroke-width="1.4" stroke-dasharray="2,1.5"/>' +
        (lbl ? '<text x="' + (ux(x) + lx).toFixed(1) + '" y="' + (uy(y) + ly).toFixed(1) + '" text-anchor="middle" font-size="5.6" font-weight="700" fill="#475569">' + esc(lbl) + '</text>' : '') +
      '</g>';
    }

    function homerun(pts, cirId, col) {
      var op = flt === "all" ? "0.35" : (flt === cirId ? "0.95" : "0.06");
      var sw = flt === cirId ? "2.4" : "1.3";
      var pStr = pts.map(function (p) { return ux(p[0]).toFixed(1) + "," + uy(p[1]).toFixed(1); }).join(" ");
      return '<polyline points="' + pStr + '" fill="none" stroke="' + col + '" stroke-width="' + sw + '" stroke-dasharray="' + (flt === cirId ? "none" : "4,2") + '" opacity="' + op + '" marker-end="url(#u4HrArrow)"/>';
    }

    return '<svg viewBox="0 0 680 456" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' +
      esc(t("True 1:1 Unit 4 Whole-Unit Electrical Master Plan Rev R9", "Plano Eléctrico Maestro 1:1 Unidad 4 Rev R9", "Мастер-план электрики квартиры 4 1:1 Ред. R9")) + '">' +
      '<defs>' +
        '<marker id="u4HrArrow" viewBox="0 0 8 8" refX="6" refY="4" markerWidth="5" markerHeight="5" orient="auto-start-reverse">' +
          '<path d="M 0 1 L 7 4 L 0 7 z" fill="#DC2626"/>' +
        '</marker>' +
      '</defs>' +
      '<rect x="0" y="0" width="680" height="456" fill="#F8FAFC" rx="8"/>' +
      '<text x="340" y="23" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' +
        esc(t("E-01 WHOLE-UNIT ELECTRICAL MASTER PLAN (REV R9 · 1:1 · 14 NEW + 6 OPEN SPARES)",
              "E-01 PLANO ELÉCTRICO MAESTRO UNIDAD 4 (REV R9 · 1:1 · 14 NUEVOS + 6 RESERVAS)",
              "E-01 МАСТЕР-ПЛАН ЭЛЕКТРИКИ КВАРТИРЫ 4 (РЕД. R9 · 1:1 · 14 ЛИНИЙ + 6 РЕЗЕРВ)")) +
      '</text>' +
      svgCompass(646, 46) +

      // Real Architectural Room Polygons (1:1 true scale)
      '<polygon points="' + polyStr(U4_ROOMS.landing, ux, uy) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1.5" stroke-dasharray="5,3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.kitchen, ux, uy) + '" fill="#FEFCE8" stroke="#B45309" stroke-width="2.0"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.dining, ux, uy) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="1.8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, ux, uy) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="1.8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.hall, ux, uy) + '" fill="#FFFFFF" stroke="#475569" stroke-width="1.6"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bath, ux, uy) + '" fill="#F0FDF4" stroke="#15803D" stroke-width="1.9"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.laundry, ux, uy) + '" fill="#FFF7ED" stroke="#C2410C" stroke-width="1.9"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.tempCloset, ux, uy) + '" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, ux, uy) + '" fill="#EEF2FF" stroke="#4338CA" stroke-width="1.8"/>' +

      // Real Doors & Openings (Front Door 4, Kitchen-Hall 29.5", Bath 28" Outward, Dining/Living Pocket, Rear Door)
      '<line x1="' + ux(147).toFixed(1) + '" y1="' + uy(68).toFixed(1) + '" x2="' + ux(147).toFixed(1) + '" y2="' + uy(100).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<path d="M ' + ux(147).toFixed(1) + ',' + uy(68).toFixed(1) + ' L ' + ux(177).toFixed(1) + ',' + uy(68).toFixed(1) + ' A 33,33 0 0,1 ' + ux(147).toFixed(1) + ',' + uy(100).toFixed(1) + '" fill="none" stroke="#9A5B06" stroke-width="1.1" stroke-dasharray="2,2"/>' +
      '<line x1="' + ux(147).toFixed(1) + '" y1="' + uy(108.5).toFixed(1) + '" x2="' + ux(147).toFixed(1) + '" y2="' + uy(137.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<line x1="' + ux(293.7).toFixed(1) + '" y1="' + uy(186).toFixed(1) + '" x2="' + ux(293.7).toFixed(1) + '" y2="' + uy(252.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<line x1="' + ux(225).toFixed(1) + '" y1="' + uy(88).toFixed(1) + '" x2="' + ux(253).toFixed(1) + '" y2="' + uy(88).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4"/>' +
      '<path d="M ' + ux(225).toFixed(1) + ',' + uy(88).toFixed(1) + ' L ' + ux(225).toFixed(1) + ',' + uy(112).toFixed(1) + ' A 26,26 0 0,0 ' + ux(253).toFixed(1) + ',' + uy(88).toFixed(1) + '" fill="none" stroke="#15803D" stroke-width="1.1" stroke-dasharray="2,2"/>' +
      '<line x1="' + ux(6).toFixed(1) + '" y1="' + uy(234.25).toFixed(1) + '" x2="' + ux(30).toFixed(1) + '" y2="' + uy(234.25).toFixed(1) + '" stroke="#B45309" stroke-width="2.6" stroke-dasharray="3,2"/>' +

      // Attic Hatch outside Door 4 + Eaton 20-Space Subpanel @ X=147", Y=213.75"
      '<rect x="' + ux(100).toFixed(1) + '" y="' + uy(56).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" rx="2" fill="#E3EEF2" stroke="#1F5F7A" stroke-width="1.8" data-cir="ATTIC-SVC" data-box="Attic Hatch 24×36 (#16 Switch)" style="cursor:pointer"/>' +
      '<text x="' + ux(112).toFixed(1) + '" y="' + uy(76).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1F5F7A">HATCH</text>' +
      '<rect x="' + ux(147).toFixed(1) + '" y="' + uy(198.75).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.3" stroke-dasharray="3,2"/>' +
      '<rect x="' + (ux(147) - 3.5).toFixed(1) + '" y="' + uy(203).toFixed(1) + '" width="7" height="' + (22 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + ux(165.5).toFixed(1) + '" y="' + uy(216.5).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#991B1B">PANEL</text>' +

      // Color-Coded Homerun Arrows to Subpanel (X=147, Y=213.75)
      homerun([[31.5,141],[85,175],[143,210]], "SA-C", "#CA8A04") +
      homerun([[31.5,141],[85,182],[143,213]], "RG", "#DC2626") +
      homerun([[31.5,141],[85,168],[143,207]], "HD", "#B91C1C") +
      homerun([[141,108],[143,195]], "LT", "#A16207") +
      homerun([[71,234],[118,224],[143,216]], "DW", "#2563EB") +
      homerun([[71,234],[118,229],[143,219]], "GD", "#3B82F6") +
      homerun([[123,234],[143,220]], "SA-B", "#B45309") +
      homerun([[147,166],[147,200]], "REF", "#1D4ED8") +
      homerun([[147,189],[147,202]], "SA-A", "#D97706") +
      homerun([[243,68],[198,136],[150,208]], "BATH", "#15803D") +
      homerun([[315.4,52],[226,136],[152,210]], "LAUN", "#C2410C") +
      homerun([[395,68],[265,120],[154,212]], "COMMON-R", "#0284C7") +
      homerun([[174,258],[151,222]], "HVAC", "#1E293B") +
      homerun([[112,74],[149,145],[149,205]], "ATTIC-SVC", "#0F766E") +

      // Clean Room Names (Centered)
      '<text x="' + ux(106.5).toFixed(1) + '" y="' + uy(46).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#9A5B06">' + esc(t("STAIR LANDING", "DESCANSO", "ПЛОЩАДКА")) + '</text>' +
      '<text x="' + ux(88).toFixed(1) + '" y="' + uy(172).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#92400E">' + esc(t("KITCHEN", "COCINA", "КУХНЯ")) + '</text>' +
      '<text x="' + ux(232).toFixed(1) + '" y="' + uy(224).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#075985">' + esc(t("DINING ROOM", "COMEDOR", "СТОЛОВАЯ")) + '</text>' +
      '<text x="' + ux(402).toFixed(1) + '" y="' + uy(224).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#075985">' + esc(t("LIVING ROOM", "SALA", "ГОСТИНАЯ")) + '</text>' +
      '<text x="' + ux(250).toFixed(1) + '" y="' + uy(122).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#334155">' + esc(t("HALLWAY", "PASILLO", "КОРИДОР")) + '</text>' +
      '<text x="' + ux(246).toFixed(1) + '" y="' + uy(30).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#166534">' + esc(t("BATHROOM", "BAÑO", "ВАННАЯ")) + '</text>' +
      '<text x="' + ux(297.2).toFixed(1) + '" y="' + uy(44).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#9A3412">' + esc(t("LAUNDRY", "LAV.", "ПРАЧ.")) + '</text>' +
      '<text x="' + ux(414).toFixed(1) + '" y="' + uy(68).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#3730A3">' + esc(t("BEDROOM", "RECÁMARA", "СПАЛЬНЯ")) + '</text>' +

      // Labeled 1:1 New Subpanel Boxes (#1–#10, #13–#16)
      devBox(31.5, 165.25, "SA-C", "W1 #3", -7, 2, "end", "West 1 (#3 · 20A GFCI @ 44\" AFF)", "#FEF08A") +
      devBox(31.5, 117.25, "SA-C", "W2 #3", -7, 2, "end", "West 2 (#3 · Plain TR LOAD @ 44\" AFF)", "#FEF08A") +
      devBox(31.5, 141.0,  "RG",   "RG #7", -7, -2, "end", "Range RG-1 (#7 · 15A Recessed @ 3\" AFF)", "#FCA5A5") +
      devBox(31.5, 146.5,  "HD",   "HD #8", -7, 6, "end", "Hood HD-1 (#8 · Flush 1-Gang @ 83\"–86\" AFF)", "#FCA5A5") +
      devBox(147,  224.25, "SA-A", "E1 #1", -7, 3, "end", "East 1 (#1 · 20A GFCI @ 44\" AFF)", "#FEF08A") +
      devBox(147,  189.25, "SA-A", "E2 #1", -7, 3, "end", "East 2 (#1 · Plain TR LOAD @ 44\" AFF)", "#FEF08A") +
      devBox(147,  166.25, "REF",  "REF #4", -7, 3, "end", "Fridge REF-1 (#4 · 15A Recessed Duplex / 20A 5-20R @ 15\" AFF)", "#93C5FD") +
      devBox(123,  234.25, "SA-B", "S1 #2", 0, 13, "middle", "South 1 (#2 · 20A GFCI @ 44\" AFF)", "#FEF08A") +
      devBox(89,   234.25, "SA-B", "S2 #2", 0, 13, "middle", "South 2 (#2 · Plain TR LOAD @ 44\" AFF)", "#FEF08A") +
      devBox(64,   234.25, "DW",   "DW #5", 0, 13, "middle", "Under-Sink LEFT (#5 DW 20A GFCI @ 14\" AFF)", "#93C5FD") +
      devBox(64,   227.0,  "GD",   "GD #6", 0, -6, "middle", "Under-Sink RIGHT (#6 Disposal 15A GFCI @ 14\" AFF)", "#93C5FD") +
      devBox(141,  108.0,  "LT",   "3-SW #9", -4, -7, "end", "Entry 3-Switch (#9 · 6\" W of NE @ 48\" AFF)", "#FDE68A") +
      // All 7 Bathroom #13 devices (r5 canonical coordinates incl. Tisa's 18:22 PT BFAN pin)
      devBox(219.5,    15.0,    "BATH", "BFAN #13", 6, 2, "start", "Bath Humidity Fan BFAN (#13 · 219.5\", 15.0\" — Tisa pin)", "#86EFAC", "BFAN") +
      devBox(243.0625, 45.0,    "BATH", "BLT #13", 0, -7, "middle", "Bath Ceiling Main Light BLT (#13 · 243.06\", 45.0\")", "#FEF3C7", "BLT") +
      devBox(216.0,    82.125,  "BATH", "BSW #13", 7, -3, "start", "Bath 2-Gang Switch BSW (#13 · South jamb @ 48\" AFF)", "#FCA5A5", "BSW") +
      devBox(207.0,    44.5,    "BATH", "B20-L", -6, -1, "end", "Bath Vanity Left Sconce B20-L (#13 · West wall @ 65\" AFF)", "#FEF3C7", "B20-L") +
      devBox(207.0,    56.0,    "BATH", "V1 #13", -6, 2, "end", "Bath Vanity V1 (#13 · 20A LINE GFCI @ 48\" AFF)", "#86EFAC", "V1") +
      devBox(207.0,    71.0,    "BATH", "B20-R", -6, 4, "end", "Bath Vanity Right Sconce B20-R (#13 · West wall @ 65\" AFF)", "#FEF3C7", "B20-R") +
      devBox(279.125,  73.4375, "BATH", "T1 #13", 6, 2, "start", "Bath Toilet T1 (#13 · 20A LINE GFCI @ 13\" AFF · pre-tile leg)", "#86EFAC", "T1") +
      devBox(315.4,    44.0,    "LAUN", "LAUN-1 #14", 7, -3, "start", "Laundry WashTower (#14 · Plain TR East @ 38\" AFF)", "#FDBA74", "LAUN-1") +
      devBox(174.0,    258.0,   "HVAC", "F1 #15", 0, 12, "middle", "Attic Furnace F1 (#15 · NEXT HVAC @ 174\", 258\")", "#CBD5E1", "F1") +
      devBox(174.0,    210.0,   "ATTIC-SVC", "AREC #16", 7, 3, "start", "Attic Service LINE GFCI (#16 · NEXT HVAC <=25 ft)", "#99F6E4", "AREC") +
      devBox(138.0,    74.0,    "ATTIC-SVC", "ASW #16", -6, 2, "end", "Attic Hatch Switch ASW (#16 · Outside Door 4)", "#99F6E4", "ASW") +
      devBox(142.0,    118.0,   "ATTIC-SVC", "ALED-1", -6, 4, "end", "Attic Enclosed LED 1 (#16 · NEXT HVAC)", "#99F6E4", "ALED-1") +
      devBox(174.0,    200.0,   "ATTIC-SVC", "ALED-2", 7, -2, "start", "Attic Enclosed LED 2 (#16 · NEXT HVAC)", "#99F6E4", "ALED-2") +
      // Common-Room New #10 Drops (D2, D3, L2, L5, H1, B1–B5) + BED-CL-LV (r5 exact coordinates)
      devBox(245.0,    142.0,   "COMMON-R", "H1 #10", -4, -7, "end", "Hall H1 (#10 · 18\" AFF · HOLD ENT)", "#7DD3FC", "H1") +
      devBox(265.0,    142.0,   "COMMON-R", "D2 #10", 4, -7, "start", "Dining D2 (#10 · 18\" AFF · HOLD ENT · #17 leg)", "#7DD3FC", "D2") +
      devBox(173.0,    297.75,  "COMMON-R", "D3 #10", 0, 13, "middle", "Dining D3 (#10 · 18\" AFF · HOLD ENT · #17 leg)", "#7DD3FC", "D3") +
      devBox(421.0,    142.0,   "COMMON-R", "L2 #10", 0, -7, "middle", "Living L2 (#10 · 18\" AFF · HOLD ENT)", "#7DD3FC", "L2") +
      devBox(508.0,    218.0,   "COMMON-R", "L5 #10", 7, 2, "start", "Living L5 (#10 · 18\" AFF · HOLD ENT)", "#7DD3FC", "L5") +
      devBox(329.4625, 0.0,     "COMMON-R", "B1 #10", 0, -7, "middle", "Bedroom B1 (#10 · 14-1/16\" -47\" Headboard CL · 11.5\" Black Horiz)", "#7DD3FC", "B1") +
      devBox(423.4625, 0.0,     "COMMON-R", "B2 #10", 0, -7, "middle", "Bedroom B2 (#10 · 108-1/16\" +47\" Headboard CL · 11.5\" Black Horiz)", "#7DD3FC", "B2") +
      devBox(394.7625, 136.0,   "COMMON-R", "B3 #10", 0, 12, "middle", "Bedroom B3 (#10 · Wall C South 60-5/16\" CL · 11.5\" Black Horiz)", "#7DD3FC", "B3") +
      devBox(315.4,    46.0,    "COMMON-R", "B4 #10", 7, 4, "start", "Bedroom B4 (#10 · Wall D West 46\" S · 11.5\" Black Horiz)", "#7DD3FC", "B4") +
      devBox(474.0,    65.0,    "COMMON-R", "B5 #10", 7, 2, "start", "Bedroom B5 (#10 · Wall B East Bay 31\" CL · 11.5\" Black Horiz)", "#7DD3FC", "B5") +
      devBox(317.0,    70.0,    "COMMON-R", "BED-CL-LV", 7, 3, "start", "NW Closet Low-Voltage Switch Coil BED-CL-LV (48\" AFF -> Attic)", "#FDE68A", "BED-CL-LV") +

      // Reused Existing Panel Outlets & Ceiling Lights (0 Subpanel Spaces)
      exDot(182, 142,    "D1", 0, -7, "Dining D1 (Existing Panel · 0 spaces)") +
      exDot(190, 297.75, "D4", 0, 13, "Dining D4 (Existing Panel · 0 spaces)") +
      exDot(322, 142,    "L1", 0, -7, "Living L1 (Existing Panel · 0 spaces)") +
      exDot(345, 297.75, "L3", 0, 13, "Living L3 (Existing Panel · 0 spaces)") +
      exDot(508, 218,    "L4", -12, 2, "Living L4 (Existing Panel · 0 spaces)") +
      exDot(228, 190,    "", 0, 0, "Dining Ceiling Light (Existing Panel · 0 spaces)") +
      exDot(402, 190,    "", 0, 0, "Living Ceiling Light (Existing Panel · 0 spaces)") +
      exDot(414, 42,     "", 0, 0, "Bedroom Ceiling Light (Existing Panel · 0 spaces)") +
      exDot(185, 102,    "", 0, 0, "Hallway Light W (Existing Panel · 0 spaces)") +
      exDot(315, 102,    "", 0, 0, "Hallway Light E (Existing Panel · 0 spaces)") +

      // Unclipped 1-Line Bottom Legend inside 456px viewBox
      '<rect x="18" y="410" width="644" height="32" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>' +
      '<circle cx="38" cy="426" r="4.5" fill="#FEF08A" stroke="#0F2537" stroke-width="1.3"/>' +
      '<text x="48" y="429" font-size="7.5" font-weight="700" fill="#0F2537">' +
        esc(t("● Solid + Homerun Arrow = New Subpanel Circuit (#1–#10, #13–#16)",
              "● Sólido + Flecha = Circuito Nuevo en Tablero (#1–#10, #13–#16)",
              "● Сплошной + стрелка = Новая линия щита (#1–#10, #13–#16)")) +
      '</text>' +
      '<circle cx="408" cy="426" r="4.5" fill="#FFFFFF" stroke="#475569" stroke-width="1.5" stroke-dasharray="2,1.5"/>' +
      '<text x="418" y="429" font-size="7.5" font-weight="700" fill="#334155">' +
        esc(t("◌ Dashed = Existing Panel (0 subpanel spaces)",
              "◌ Punteado = Tablero Existente (0 espacios)",
              "◌ Пунктир = Существующий щит (0 мест)")) +
      '</text>' +
    '</svg>';
  }

  /* ── KITCHEN 1:1 FLOOR PLAN ZOOM ── */
  function renderKitchenPlanSvg() {
    var S = 2.45;
    var ox = 72, oy = 48 - 108 * S;
    function kx(x) { return ox + x * S; }
    function ky(y) { return oy + y * S; }
    var cH = fmtIn(state.counterH + off());
    var pts = U4_ROOMS.kitchen.map(function (p) { return kx(p[0]).toFixed(1) + "," + ky(p[1]).toFixed(1); }).join(" ");
    function bFill(id, def) { return state.selectedCircuit === id ? "#F59E0B" : def; }

    return '<svg viewBox="0 0 640 436" width="100%" xmlns="http://www.w3.org/2000/svg">' +
      '<rect x="0" y="0" width="640" height="436" fill="#F8FAFC" rx="8"/>' +
      '<text x="320" y="22" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' +
        esc(t("KITCHEN 1:1 FLOOR PLAN (REV R9 · #1–#9) · COUNTERS @ " + cH,
              "PLANO 1:1 COCINA (REV R9 · #1–#9) · CUBIERTAS @ " + cH,
              "ПЛАН КУХНИ 1:1 (РЕД. R9 · #1–#9) · ФАРТУК @ " + cH)) +
      '</text>' +
      svgCompass(604, 44) +
      '<polygon points="' + pts + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="2.4"/>' +
      '<line x1="' + kx(147).toFixed(1) + '" y1="' + ky(108).toFixed(1) + '" x2="' + kx(147).toFixed(1) + '" y2="' + ky(137.5).toFixed(1) + '" stroke="#FFFFFF" stroke-width="5.5"/>' +
      '<line x1="' + kx(147).toFixed(1) + '" y1="' + ky(108).toFixed(1) + '" x2="' + kx(147).toFixed(1) + '" y2="' + ky(137.5).toFixed(1) + '" stroke="#15539E" stroke-width="1.5" stroke-dasharray="4,3"/>' +
      '<text x="' + (kx(147) + 10).toFixed(1) + '" y="' + ky(123.5).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#15539E">' + esc(t("HALL 29-1/2\"", "PASILLO 29-1/2\"", "ПРОЁМ 29-1/2\"")) + '</text>' +
      '<line x1="' + kx(4.75).toFixed(1) + '" y1="' + ky(234.25).toFixed(1) + '" x2="' + kx(30.625).toFixed(1) + '" y2="' + ky(234.25).toFixed(1) + '" stroke="#B45309" stroke-width="3.2" stroke-dasharray="4,2"/>' +
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(108).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18.25 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(126.25).toFixed(1) + '" width="' + (26 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.5"/>' +
      '<text x="' + kx(44.5).toFixed(1) + '" y="' + ky(143).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#9A3412">VIKING 30"</text>' +
      '<rect x="' + kx(31.5).toFixed(1) + '" y="' + ky(156.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<polygon points="' + kx(147).toFixed(1) + ',' + ky(234.25).toFixed(1) + ' ' + kx(111).toFixed(1) + ',' + ky(234.25).toFixed(1) + ' ' + kx(111).toFixed(1) + ',' + ky(210.25).toFixed(1) + ' ' + kx(123).toFixed(1) + ',' + ky(198.25).toFixed(1) + ' ' + kx(147).toFixed(1) + ',' + ky(198.25).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B" stroke-width="1.3"/>' +
      '<text x="' + kx(132).toFixed(1) + '" y="' + ky(220).toFixed(1) + '" text-anchor="middle" font-size="7" font-weight="800" fill="#334155">36" DIAG</text>' +
      '<rect x="' + kx(123).toFixed(1) + '" y="' + ky(180.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (18 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<rect x="' + kx(119).toFixed(1) + '" y="' + ky(152.25).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (28 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569" stroke-width="1.5"/>' +
      '<text x="' + kx(133).toFixed(1) + '" y="' + ky(168).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1E293B">FRIDGE 28"</text>' +
      '<rect x="' + kx(99).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (12 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8"/>' +
      '<rect x="' + kx(75).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.4"/>' +
      '<text x="' + kx(87).toFixed(1) + '" y="' + ky(224).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#0369A1">DW 24"</text>' +
      '<rect x="' + kx(45).toFixed(1) + '" y="' + ky(210.25).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/>' +
      '<text x="' + kx(60).toFixed(1) + '" y="' + ky(224).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1E40AF">SINK 30"</text>' +
      '<rect x="' + (kx(147) + 4).toFixed(1) + '" y="' + ky(198.75).toFixed(1) + '" width="' + (34 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" rx="4" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,2"/>' +
      '<rect x="' + (kx(147) - 3).toFixed(1) + '" y="' + ky(206.75).toFixed(1) + '" width="8" height="' + (14.5 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + (kx(147) + 45).toFixed(1) + '" y="' + ky(211).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#991B1B">PANEL (20-Sp)</text>' +
      '<g data-cir="SA-C" style="cursor:pointer"><circle cx="' + kx(31.5).toFixed(1) + '" cy="' + ky(165.25).toFixed(1) + '" r="6.8" fill="' + bFill("SA-C", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(165.25) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#0F2537">W1 GFCI (#3)</text><circle cx="' + kx(31.5).toFixed(1) + '" cy="' + ky(117.25).toFixed(1) + '" r="6.8" fill="' + bFill("SA-C", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(117.25) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#0F2537">W2 LOAD (#3)</text></g>' +
      '<g data-cir="HD" style="cursor:pointer"><rect x="' + (kx(31.5) - 5).toFixed(1) + '" y="' + (ky(140) - 6).toFixed(1) + '" width="10" height="12" rx="2" fill="' + bFill("HD", "#FEE2E2") + '" stroke="#DC2626" stroke-width="1.6"/><text x="' + (kx(31.5) - 12).toFixed(1) + '" y="' + (ky(141) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#991B1B">RG #7 / HD #8</text></g>' +
      '<g data-cir="SA-A" style="cursor:pointer"><circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(224.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-A", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(231) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">E1 GFCI 10" (#1)</text><circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(189.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-A", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(189.25) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">E2 LOAD 45" (#1)</text></g>' +
      '<g data-cir="REF" style="cursor:pointer"><circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(166.25).toFixed(1) + '" r="6.5" fill="' + bFill("REF", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + (kx(147) + 12).toFixed(1) + '" y="' + (ky(166.25) + 3).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#0F2537">REF-1 68" (#4)</text></g>' +
      '<g data-cir="SA-B" style="cursor:pointer"><circle cx="' + kx(123).toFixed(1) + '" cy="' + ky(234.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-B", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + kx(123).toFixed(1) + '" y="' + (ky(234.25) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#0F2537">S1 24" (#2)</text><circle cx="' + kx(85).toFixed(1) + '" cy="' + ky(234.25).toFixed(1) + '" r="6.5" fill="' + bFill("SA-B", "#FEF08A") + '" stroke="#713F12" stroke-width="1.6"/><text x="' + kx(92).toFixed(1) + '" y="' + (ky(234.25) + 32).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#0F2537">S2 62"* (#2)</text></g>' +
      '<g data-cir="DW" style="cursor:pointer"><rect x="' + (kx(71) - 7).toFixed(1) + '" y="' + (ky(234.25) - 9).toFixed(1) + '" width="14" height="9" rx="2" fill="' + bFill("DW", "#DBEAFE") + '" stroke="#1D4ED8" stroke-width="1.6"/><text x="' + kx(58).toFixed(1) + '" y="' + (ky(234.25) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#1D4ED8">DW+GD 76"* (#5/#6)</text></g>' +
      '<g data-cir="LT" style="cursor:pointer"><rect x="' + (kx(141) - 8).toFixed(1) + '" y="' + (ky(108) - 4).toFixed(1) + '" width="16" height="8" rx="2" fill="' + bFill("LT", "#FEE2E2") + '" stroke="#DC2626" stroke-width="1.5"/><text x="' + kx(136).toFixed(1) + '" y="' + (ky(108) - 8).toFixed(1) + '" text-anchor="end" font-size="7.5" font-weight="800" fill="#991B1B">3-SW 6" W (#9)</text></g>' +
      '<text x="320" y="420" text-anchor="middle" font-size="7.8" font-weight="700" fill="#475569">*Verify South window CL (87" vs 90" W) before fastening S2 &amp; DW/GD · Zero screws 53"–77" AFF behind Panel</text>' +
    '</svg>';
  }

  /* ── TAB 2: 4 COUPLED KITCHEN WALL ELEVATIONS (SAME 1:1 PX/IN SCALE) ── */
  function renderKitchen4WallElevations() {
    var S = 2.0, ceil = 121.5, baseY = 258;
    function ey(aff) { return baseY - aff * S; }
    var cH = state.counterH, cHLbl = fmtIn(cH + off());

    // True Interior Face-On Looking East: Left = North (NE Hall 126-1/4"), Right = South (SE Corner 0")
    var oxE = 24;
    function exE(sFromSE) { return oxE + (126.25 - sFromSE) * S; }
    function exERect(sFromSE, wIn) { return exE(sFromSE + wIn); }
    var eastSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("EAST WALL (126-1/4\") · ← N | S →", "MURO ESTE (126-1/4\") · ← N | S →", "ВОСТОК (126-1/4\") · ← С | Ю →")) + '</text>' +
      '<rect x="' + exERect(0, 126.25).toFixed(1) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (126.25 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      '<rect x="' + exERect(0, 36).toFixed(1) + '" y="' + ey(36).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B"/>' +
      '<rect x="' + exERect(36, 18).toFixed(1) + '" y="' + ey(36).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      '<rect x="' + exERect(54, 28).toFixed(1) + '" y="' + ey(70).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (70 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569" stroke-width="1.3"/>' +
      '<text x="' + exE(68).toFixed(1) + '" y="' + ey(48).toFixed(1) + '" text-anchor="middle" font-size="7.5" font-weight="800" fill="#1E293B">FRIDGE 28"</text>' +
      '<rect x="' + exERect(96.75, 29.5).toFixed(1) + '" y="' + ey(79).toFixed(1) + '" width="' + (29.5 * S).toFixed(1) + '" height="' + (79 * S).toFixed(1) + '" fill="#EFF6FF" stroke="#1D4ED8" stroke-dasharray="4,2"/>' +
      '<rect x="' + exERect(13, 14.5).toFixed(1) + '" y="' + ey(77).toFixed(1) + '" width="' + (14.5 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4" stroke-dasharray="3,2"/>' +
      '<text x="' + exE(20.25).toFixed(1) + '" y="' + ey(65).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#991B1B">NO SCREWS</text>' +
      '<rect x="' + (exE(10) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exE(10).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">E1 #1</text>' +
      '<rect x="' + (exE(45) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exE(45).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">E2 #1</text>' +
      '<rect x="' + (exE(68) - 4).toFixed(1) + '" y="' + (ey(15) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/><text x="' + exE(68).toFixed(1) + '" y="' + (ey(15) + 15).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1D4ED8">REF-1 #4</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">Facing East (Left=NE Hall, Right=SE 0") · E1/E2 @ ' + esc(cHLbl) + '</text></svg>';

    var oxS = 13; function exS(w) { return oxS + w * S; }
    var southSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("SOUTH WALL (147\") · ← E | W →", "MURO SUR (147\") · ← E | O →", "ЮГ (147\") · ← В | З →")) + '</text>' +
      '<rect x="' + exS(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (147 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      '<rect x="' + exS(0) + '" y="' + ey(36).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#64748B"/>' +
      '<rect x="' + exS(36) + '" y="' + ey(36).toFixed(1) + '" width="' + (12 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#64748B"/>' +
      '<rect x="' + exS(48) + '" y="' + ey(36).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7"/>' +
      '<rect x="' + exS(72) + '" y="' + ey(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#DBEAFE" stroke="#1D4ED8"/>' +
      '<rect x="' + exS(26) + '" y="' + ey(80).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (37 * S).toFixed(1) + '" fill="#F1F5F9" stroke="#94A3B8" stroke-dasharray="3,2"/>' +
      '<rect x="' + exS(71) + '" y="' + ey(96).toFixed(1) + '" width="' + (34 * S).toFixed(1) + '" height="' + (52 * S).toFixed(1) + '" fill="#EFF6FF" stroke="#3B82F6"/>' +
      '<rect x="' + (exS(24) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exS(24).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">S1 #2</text>' +
      '<rect x="' + (exS(62) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exS(62).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">S2* #2</text>' +
      '<rect x="' + (exS(76) - 6).toFixed(1) + '" y="' + (ey(14) - 5).toFixed(1) + '" width="12" height="10" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/><text x="' + exS(84).toFixed(1) + '" y="' + (ey(14) + 14).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="800" fill="#1D4ED8">#5/#6</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">S1/S2* @ ' + esc(cHLbl) + ' · 2-Gang #5/#6 @ ' + esc(fmtIn(14 + off())) + '</text></svg>';

    var oxW = 94; function exW(n) { return oxW + n * S; }
    var westSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("WEST RANGE WALL (66-1/4\") · ← S | N →", "MURO OESTE (66-1/4\") · ← S | N →", "ЗАПАД (66-1/4\") · ← Ю | С →")) + '</text>' +
      '<rect x="' + exW(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (66.25 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      '<rect x="' + exW(18) + '" y="' + ey(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.4"/>' +
      '<rect x="' + exW(18) + '" y="' + ey(74).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (6 * S).toFixed(1) + '" fill="#E2E8F0" stroke="#475569"/>' +
      '<rect x="' + (exW(9) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exW(9).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">W1 #3</text>' +
      '<rect x="' + (exW(57) - 4).toFixed(1) + '" y="' + (ey(cH) - 5).toFixed(1) + '" width="8" height="10" rx="1.5" fill="#FEF08A" stroke="#92400E" stroke-width="1.4"/><text x="' + exW(57).toFixed(1) + '" y="' + (ey(cH) - 9).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0F2537">W2 #3</text>' +
      '<rect x="' + (exW(33) - 4).toFixed(1) + '" y="' + (ey(3) - 5).toFixed(1) + '" width="8" height="8" rx="1.5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.4"/><text x="' + (exW(33) + 38).toFixed(1) + '" y="' + (ey(3) + 2).toFixed(1) + '" font-size="6.4" font-weight="800" fill="#1D4ED8">RG-1 #7</text>' +
      '<rect x="' + (exW(35.25) - 3.5).toFixed(1) + '" y="' + (ey(84.5) - 5).toFixed(1) + '" width="7" height="10" rx="1.5" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.4"/><text x="' + (exW(35.25) + 46).toFixed(1) + '" y="' + (ey(84.5) + 2).toFixed(1) + '" font-size="6.4" font-weight="800" fill="#991B1B">HD-1 #8</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">W1/W2 @ ' + esc(cHLbl) + ' · RG-1 @ ' + esc(fmtIn(3 + off())) + ' · HD-1 @ 83"–86"</text></svg>';

    var oxN = 44; function exN(e) { return oxN + e * S; }
    var northSvg = '<svg viewBox="0 0 320 282" xmlns="http://www.w3.org/2000/svg"><rect width="320" height="282" fill="#F8FAFC" rx="6"/>' +
      '<text x="160" y="15" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("NORTH WALL (115-1/2\") · ← W | E →", "MURO NORTE (115-1/2\") · ← O | E →", "СЕВЕР (115-1/2\") · ← З | В →")) + '</text>' +
      '<rect x="' + exN(0) + '" y="' + ey(ceil).toFixed(1) + '" width="' + (115.5 * S).toFixed(1) + '" height="' + (ceil * S).toFixed(1) + '" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.6"/>' +
      '<line x1="' + exN(0) + '" y1="' + ey(103).toFixed(1) + '" x2="' + exN(115.5).toFixed(1) + '" y2="' + ey(103).toFixed(1) + '" stroke="#9A5B06" stroke-width="1.4" stroke-dasharray="4,2"/>' +
      '<rect x="' + exN(0) + '" y="' + ey(9.5).toFixed(1) + '" width="' + (115.5 * S).toFixed(1) + '" height="' + (9.5 * S).toFixed(1) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1"/>' +
      '<rect x="' + (exN(109.5) - 6).toFixed(1) + '" y="' + (ey(48) - 6).toFixed(1) + '" width="12" height="12" rx="2" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>' +
      '<text x="' + (exN(109.5) - 10).toFixed(1) + '" y="' + (ey(48) + 2).toFixed(1) + '" text-anchor="end" font-size="7" font-weight="800" fill="#991B1B">3-SW #9 (' + esc(fmtIn(48 + off())) + ')</text>' +
      '<text x="160" y="274" text-anchor="middle" font-size="6.8" fill="#475569">Solid wall · 3-Switch #9 @ 6" W of NE (' + esc(fmtIn(48 + off())) + ')</text></svg>';

    return '<div class="u4h-room-elev-grid">' +
      '<div class="u4h-room-elev-card">' + eastSvg + '<div class="u4h-room-elev-cap">' + esc(t("East Wall — #1, #4 Fridge & Panel Back", "Muro Este — #1, #4 y Reverso Panel", "Восток — #1, #4 и тыл щита")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + southSvg + '<div class="u4h-room-elev-cap">' + esc(t("South Wall — #2 & #5/#6 Under-Sink", "Muro Sur — #2 y #5/#6 Bajo Tarja", "Юг — #2 и #5/#6 под мойкой")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + westSvg + '<div class="u4h-room-elev-cap">' + esc(t("West Range — #3, #7 Range & #8 Hood", "Muro Oeste — #3, #7 y #8 Campana", "Запад — #3, #7 и #8 вытяжка")) + '</div></div>' +
      '<div class="u4h-room-elev-card">' + northSvg + '<div class="u4h-room-elev-cap">' + esc(t("North Entry — #9 3-Switch & Trim", "Muro Norte — #9 y Molduras", "Север — #9 и молдинги")) + '</div></div>' +
    '</div>';
  }

  /* ── TAB 2 ROOM 2–6: TRUE-SCALE 1:1 ROOM PLANS + DIMENSIONED WALL ELEVATIONS ── */
  function renderLivingDiningSvg() {
    var S = 1.48, ox = 54 - 147 * S, oy = 46 - 142 * S;
    function lx(x) { return ox + x * S; }
    function ly(y) { return oy + y * S; }
    var floorSvg = '<svg viewBox="0 0 640 316" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="640" height="316" fill="#F8FAFC" rx="8"/>' +
      '<text x="320" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' + esc(t("LIVING & DINING 1:1 PLAN · #10 NEW DROPS vs EXISTING PANEL", "SALA Y COMEDOR 1:1 · #10 NUEVOS vs TABLERO EXISTENTE", "ГОСТИНАЯ И СТОЛОВАЯ 1:1 · #10 НОВЫЕ vs СТАРЫЙ ЩИТ")) + '</text>' +
      svgCompass(606, 42) +
      '<polygon points="' + polyStr(U4_ROOMS.dining, lx, ly) + '" fill="#F0F9FF" stroke="#0369A1" stroke-width="2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, lx, ly) + '" fill="#FFFFFF" stroke="#0369A1" stroke-width="2"/>' +
      '<rect x="' + (lx(293.7) - 5).toFixed(1) + '" y="' + ly(146).toFixed(1) + '" width="10" height="' + (34 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<rect x="' + (lx(293.7) - 5).toFixed(1) + '" y="' + ly(256).toFixed(1) + '" width="10" height="' + (34 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<rect x="' + lx(147).toFixed(1) + '" y="' + ly(198.75).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<rect x="' + (lx(147) - 4).toFixed(1) + '" y="' + ly(203).toFixed(1) + '" width="8" height="' + (22 * S).toFixed(1) + '" fill="#DC2626"/>' +
      '<text x="' + lx(165).toFixed(1) + '" y="' + ly(216).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#991B1B">PANEL</text>' +
      '<text x="' + lx(228).toFixed(1) + '" y="' + ly(220).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#075985">' + esc(t("DINING ROOM", "COMEDOR", "СТОЛОВАЯ")) + '</text>' +
      '<text x="' + lx(400).toFixed(1) + '" y="' + ly(220).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#075985">' + esc(t("LIVING ROOM", "SALA", "ГОСТИНАЯ")) + '</text>' +
      '<circle cx="' + lx(216).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(216).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">D2 #10</text>' +
      '<circle cx="' + lx(256).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(256).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">D3 #10</text>' +
      '<circle cx="' + lx(368).toFixed(1) + '" cy="' + ly(142).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(368).toFixed(1) + '" y="' + (ly(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">L2 #10</text>' +
      '<circle cx="' + lx(432).toFixed(1) + '" cy="' + ly(297.75).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + lx(432).toFixed(1) + '" y="' + (ly(297.75) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369A1">L5 #10</text>' +
      '<text x="320" y="306" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">New #10 @ ' + esc(fmtIn(18 + off())) + ' (HOLD ENT) · Zero Panel-wall outlet · Reused D1/D4/L1/L3/L4 on Existing Panel</text></svg>';

    // Dimensioned 1:1 Dining West Panel Wall Elevation (155-3/4" x 121-1/2")
    var elevSvg = '<svg viewBox="0 0 360 220" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="360" height="220" fill="#F8FAFC" rx="6"/>' +
      '<text x="180" y="16" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0F2537">' + esc(t("DINING WEST WALL ELEVATION (1:1) — EATON BRP20L125G PANEL", "ELEVACIÓN MURO OESTE COMEDOR (1:1) — TABLERO EATON", "РАЗВЁРТКА ЗАПАДНОЙ СТЕНЫ СТОЛОВОЙ (1:1) — ЩИТ EATON")) + '</text>' +
      '<rect x="34" y="28" width="292" height="162" fill="#FFFFFF" stroke="#0F2537" stroke-width="1.5"/>' +
      '<rect x="148" y="88" width="28" height="36" rx="2" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.8"/>' +
      '<text x="162" y="108" text-anchor="middle" font-size="7" font-weight="800" fill="#991B1B">PANEL</text>' +
      '<rect x="132" y="84" width="60" height="106" fill="none" stroke="#DC2626" stroke-dasharray="3,2"/>' +
      '<text x="162" y="152" text-anchor="middle" font-size="6.8" font-weight="700" fill="#991B1B">30"W × 36"D × 78"H CLR</text>' +
      '<text x="180" y="206" text-anchor="middle" font-size="7" fill="#475569">Panel @ ' + esc(fmtIn(53 + off())) + '–' + esc(fmtIn(77 + off())) + ' · ZERO outlets on Panel wall · Adjacent wall #10 @ ' + esc(fmtIn(18 + off())) + '</text></svg>';

    return '<div class="u4h-svg-wrap">' + floorSvg + '</div><div class="u4h-svg-wrap" style="margin-top:10px">' + elevSvg + '</div>';
  }

  function renderBathroomSvg() {
    var S = 2.6, ox = 186, oy = 46;
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var floorSvg = '<svg viewBox="0 0 560 326" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="560" height="326" fill="#F8FAFC" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' + esc(t("BATHROOM 1:1 PLAN (72-1/8\" × 82-1/8\") · #13 ALL 7 DEVICES", "BAÑO 1:1 (72-1/8\" × 82-1/8\") · #13 (7 DISPOSITIVOS)", "ВАННАЯ 1:1 (72-1/8\" × 82-1/8\") · #13 (7 ТОЧЕК)")) + '</text>' +
      svgCompass(524, 42) +
      '<rect x="' + bx(0) + '" y="' + by(0) + '" width="' + (72.125 * S).toFixed(1) + '" height="' + (82.125 * S).toFixed(1) + '" fill="#F0FDF4" stroke="#15803D" stroke-width="2.2"/>' +
      '<rect x="' + bx(0) + '" y="' + by(0) + '" width="' + (72.125 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.5"/>' +
      '<text x="' + bx(44).toFixed(1) + '" y="' + by(18).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#0369A1">TUB / SHOWER</text>' +
      // 1. BFAN Humidity Fan (12.5", 15.0" — exact Tisa 18:22 PT pin)
      '<circle cx="' + bx(12.5).toFixed(1) + '" cy="' + by(15.0).toFixed(1) + '" r="8.5" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/>' +
      '<text x="' + bx(12.5).toFixed(1) + '" y="' + (by(15.0) + 2.4).toFixed(1) + '" text-anchor="middle" font-size="6.0" font-weight="800" fill="#166534">BFAN</text>' +
      // 2. BLT Ceiling Main Light (36.06", 45.0")
      '<circle cx="' + bx(36.06).toFixed(1) + '" cy="' + by(45.0).toFixed(1) + '" r="7.0" fill="#FEF3C7" stroke="#A15206" stroke-width="1.6"/>' +
      '<text x="' + bx(36.06).toFixed(1) + '" y="' + (by(45.0) + 2.3).toFixed(1) + '" text-anchor="middle" font-size="5.8" font-weight="800" fill="#92400E">BLT</text>' +
      // 3 & 4. West Wall Vanity Sconces B20-L (0, 44.5") & B20-R (0, 71.0") @ 65" AFF
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(44.5).toFixed(1) + '" r="5.2" fill="#FEF3C7" stroke="#A15206" stroke-width="1.5"/>' +
      '<text x="' + (bx(0) - 9).toFixed(1) + '" y="' + (by(44.5) + 2).toFixed(1) + '" text-anchor="end" font-size="6.8" font-weight="800" fill="#92400E">B20-L @ ' + esc(fmtIn(65 + off())) + '</text>' +
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(71.0).toFixed(1) + '" r="5.2" fill="#FEF3C7" stroke="#A15206" stroke-width="1.5"/>' +
      '<text x="' + (bx(0) - 9).toFixed(1) + '" y="' + (by(71.0) + 2).toFixed(1) + '" text-anchor="end" font-size="6.8" font-weight="800" fill="#92400E">B20-R @ ' + esc(fmtIn(65 + off())) + '</text>' +
      // 5. West Wall Vanity V1 (0, 56.0") @ 48" AFF
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(56.0).toFixed(1) + '" r="6.5" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/>' +
      '<text x="' + (bx(0) - 10).toFixed(1) + '" y="' + (by(56.0) + 2.2).toFixed(1) + '" text-anchor="end" font-size="7.4" font-weight="800" fill="#166534">V1 LINE GFCI @ ' + esc(fmtIn(48 + off())) + '</text>' +
      // 6. East Wall Toilet T1 (72.125", 73.4375") @ 13" AFF
      '<circle cx="' + bx(72.125).toFixed(1) + '" cy="' + by(73.4375).toFixed(1) + '" r="6.5" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/>' +
      '<text x="' + (bx(72.125) + 10).toFixed(1) + '" y="' + (by(73.4375) + 2.2).toFixed(1) + '" font-size="7.4" font-weight="800" fill="#166534">T1 LINE GFCI @ ' + esc(fmtIn(13 + off())) + '</text>' +
      // 7. South Wall 28" Outward Door + BSW 2-Gang Switch (9.0", 82.125") @ 48" AFF
      '<line x1="' + bx(22).toFixed(1) + '" y1="' + by(82.125).toFixed(1) + '" x2="' + bx(50).toFixed(1) + '" y2="' + by(82.125).toFixed(1) + '" stroke="#FFFFFF" stroke-width="4.5"/>' +
      '<path d="M ' + bx(22).toFixed(1) + ',' + by(108).toFixed(1) + ' A ' + (28 * S).toFixed(1) + ',' + (28 * S).toFixed(1) + ' 0 0,0 ' + bx(50).toFixed(1) + ',' + by(82.125).toFixed(1) + '" fill="none" stroke="#15803D" stroke-width="1.2" stroke-dasharray="3,2"/>' +
      '<text x="' + bx(54).toFixed(1) + '" y="' + by(99).toFixed(1) + '" font-size="7.2" font-weight="800" fill="#166534">28" OUTWARD DOOR</text>' +
      '<rect x="' + (bx(9.0) - 6).toFixed(1) + '" y="' + (by(82.125) - 4).toFixed(1) + '" width="12" height="8" rx="1.5" fill="#FEE2E2" stroke="#DC2626"/>' +
      '<text x="' + (bx(9.0) - 10).toFixed(1) + '" y="' + (by(82.125) + 12).toFixed(1) + '" text-anchor="end" font-size="7.2" font-weight="800" fill="#991B1B">BSW 2-Gang @ ' + esc(fmtIn(48 + off())) + '</text></svg>';

    var elevSvg = '<svg viewBox="0 0 360 210" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="360" height="210" fill="#F8FAFC" rx="6"/>' +
      '<text x="180" y="16" text-anchor="middle" font-size="8.4" font-weight="800" fill="#0F2537">' + esc(t("BATHROOM ELEVATION HEIGHTS (#13 · 100% 12/2 YELLOW)", "ALTURAS DE BAÑO (#13 · 100% 12/2 AMARILLO)", "ВЫСОТЫ ВАННОЙ (#13 · 100% 12/2)")) + '</text>' +
      '<rect x="30" y="28" width="140" height="150" fill="#FFFFFF" stroke="#15803D" stroke-width="1.4"/>' +
      '<text x="100" y="42" text-anchor="middle" font-size="7.2" font-weight="800" fill="#166534">WEST VANITY WALL</text>' +
      '<rect x="64" y="102" width="10" height="12" rx="1.5" fill="#FEF08A" stroke="#15803D"/><text x="100" y="112" font-size="6.8" font-weight="800" fill="#0F2537">V1 @ ' + esc(fmtIn(48 + off())) + '</text>' +
      '<circle cx="72" cy="72" r="5" fill="#FEF3C7" stroke="#A15206"/><circle cx="128" cy="72" r="5" fill="#FEF3C7" stroke="#A15206"/><text x="100" y="62" text-anchor="middle" font-size="6.4" fill="#92400E">B20-L / B20-R @ ' + esc(fmtIn(65 + off())) + '</text>' +
      '<rect x="190" y="28" width="140" height="150" fill="#FFFFFF" stroke="#15803D" stroke-width="1.4"/>' +
      '<text x="260" y="42" text-anchor="middle" font-size="7.2" font-weight="800" fill="#166534">EAST TOILET WALL</text>' +
      '<rect x="255" y="152" width="10" height="12" rx="1.5" fill="#FEF08A" stroke="#15803D"/><text x="260" y="144" text-anchor="middle" font-size="6.8" font-weight="800" fill="#0F2537">T1 @ ' + esc(fmtIn(13 + off())) + ' (Pre-Tile)</text>' +
      '<text x="180" y="196" text-anchor="middle" font-size="6.8" fill="#475569">Both V1 &amp; T1 wired LINE-only · BFAN @ (12.5", 15.0") NW over tub</text></svg>';

    return '<div class="u4h-svg-wrap">' + floorSvg + '</div><div class="u4h-svg-wrap" style="margin-top:10px">' + elevSvg + '</div>';
  }

  function renderLaundrySvg() {
    var S = 2.6, ox = 230, oy = 46;
    function mx(x) { return ox + x * S; }
    function my(y) { return oy + y * S; }
    var floorSvg = '<svg viewBox="0 0 560 320" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="560" height="320" fill="#F8FAFC" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' + esc(t("LAUNDRY CLOSET 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER", "LAVANDERÍA 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER", "ПРАЧЕЧНАЯ 1:1 (36-1/4\" × 82-5/8\") · #14 LG WASHTOWER")) + '</text>' +
      svgCompass(524, 42) +
      '<rect x="' + mx(0) + '" y="' + my(0) + '" width="' + (36.25 * S).toFixed(1) + '" height="' + (82.625 * S).toFixed(1) + '" fill="#FFF7ED" stroke="#C2410C" stroke-width="2.2"/>' +
      '<rect x="' + mx(4.6).toFixed(1) + '" y="' + my(4).toFixed(1) + '" width="' + (27 * S).toFixed(1) + '" height="' + (30.375 * S).toFixed(1) + '" rx="3" fill="#E2E8F0" stroke="#475569" stroke-width="1.6"/>' +
      '<text x="' + mx(18.1).toFixed(1) + '" y="' + my(18).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#1E293B">LG WKG101HVA</text>' +
      '<circle cx="' + mx(36.25).toFixed(1) + '" cy="' + my(46).toFixed(1) + '" r="6.8" fill="#FEF08A" stroke="#C2410C" stroke-width="1.8"/><text x="' + (mx(36.25) + 12).toFixed(1) + '" y="' + my(46).toFixed(1) + '" font-size="7.4" font-weight="800" fill="#9A3412">#14 Duplex @ ' + esc(fmtIn(38 + off())) + '</text>' +
      '<rect x="' + mx(0) + '" y="' + my(74.375).toFixed(1) + '" width="' + (36.25 * S).toFixed(1) + '" height="' + (8.25 * S).toFixed(1) + '" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/><text x="' + mx(18.1).toFixed(1) + '" y="' + my(79.5).toFixed(1) + '" text-anchor="middle" font-size="6.2" font-weight="800" fill="#991B1B">8-1/4" MURPHY</text>' +
      '<text x="280" y="306" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">Move LG WashTower in BEFORE hanging Murphy door · Panel DF BRN120A1CS</text></svg>';

    var elevSvg = '<svg viewBox="0 0 360 200" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="360" height="200" fill="#F8FAFC" rx="6"/>' +
      '<text x="180" y="16" text-anchor="middle" font-size="8.4" font-weight="800" fill="#0F2537">LAUNDRY EAST WALL ELEVATION (#14 @ ' + esc(fmtIn(38 + off())) + ')</text>' +
      '<rect x="60" y="28" width="240" height="145" fill="#FFFFFF" stroke="#C2410C" stroke-width="1.4"/>' +
      '<rect x="74" y="54" width="88" height="119" fill="#E2E8F0" stroke="#475569"/><text x="118" y="114" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">LG 74-3/8" H</text>' +
      '<rect x="198" y="112" width="12" height="14" rx="2" fill="#FEF08A" stroke="#C2410C" stroke-width="1.6"/><text x="216" y="122" font-size="7.2" font-weight="800" fill="#9A3412">#14 @ ' + esc(fmtIn(38 + off())) + '</text>' +
      '<rect x="276" y="28" width="24" height="145" fill="#FEE2E2" stroke="#DC2626" stroke-dasharray="3,2"/><text x="288" y="102" text-anchor="middle" font-size="6" font-weight="800" fill="#991B1B" transform="rotate(-90 288 102)">8-1/4" MURPHY CLR</text>' +
      '<text x="180" y="190" text-anchor="middle" font-size="6.8" fill="#475569">Both 120V WashTower plugs share 1× Plain White TR Duplex on East wall</text></svg>';

    return '<div class="u4h-svg-wrap">' + floorSvg + '</div><div class="u4h-svg-wrap" style="margin-top:10px">' + elevSvg + '</div>';
  }

  function renderBedroomHallSvg() {
    var S = 1.55, ox = 36 - 147 * S, oy = 46;
    function hx(x) { return ox + x * S; }
    function hy(y) { return oy + y * S; }
    var floorSvg = '<svg viewBox="0 0 580 302" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="580" height="302" fill="#F8FAFC" rx="8"/>' +
      '<text x="290" y="22" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0F2537">' + esc(t("BEDROOM & HALLWAY 1:1 · #10 NEW DROPS + EXISTING LIGHTS", "RECÁMARA Y PASILLO 1:1 · #10 NUEVOS + LUCES EXISTENTES", "СПАЛЬНЯ И КОРИДОР 1:1 · #10 НОВЫЕ + РОДНОЙ СВЕТ")) + '</text>' +
      svgCompass(544, 42) +
      '<polygon points="' + polyStr(U4_ROOMS.hall, hx, hy) + '" fill="#FFFFFF" stroke="#475569" stroke-width="1.8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.tempCloset, hx, hy) + '" fill="#FEF3C7" stroke="#9A5B06" stroke-width="1.5" stroke-dasharray="4,2"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, hx, hy) + '" fill="#EEF2FF" stroke="#4338CA" stroke-width="2"/>' +
      '<text x="' + hx(250).toFixed(1) + '" y="' + hy(118).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#334155">' + esc(t("HALLWAY", "PASILLO", "КОРИДОР")) + '</text>' +
      '<text x="' + hx(414).toFixed(1) + '" y="' + hy(70).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#3730A3">' + esc(t("BEDROOM", "RECÁMARA", "СПАЛЬНЯ")) + '</text>' +
      '<circle cx="' + hx(245).toFixed(1) + '" cy="' + hy(142).toFixed(1) + '" r="6" fill="#DBEAFE" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(245).toFixed(1) + '" y="' + (hy(142) - 9).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#0369A1">H1 #10 (' + esc(fmtIn(18 + off())) + ')</text>' +
      '<circle cx="' + hx(329.4625).toFixed(1) + '" cy="' + hy(0).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(329.4625).toFixed(1) + '" y="' + (hy(0) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B1</text>' +
      '<circle cx="' + hx(423.4625).toFixed(1) + '" cy="' + hy(0).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(423.4625).toFixed(1) + '" y="' + (hy(0) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B2</text>' +
      '<circle cx="' + hx(394.7625).toFixed(1) + '" cy="' + hy(136).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + hx(394.7625).toFixed(1) + '" y="' + (hy(136) + 15).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1E293B">B3</text>' +
      '<circle cx="' + hx(315.4).toFixed(1) + '" cy="' + hy(46).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + (hx(315.4) + 10).toFixed(1) + '" y="' + (hy(46) + 3).toFixed(1) + '" text-anchor="start" font-size="7.2" font-weight="800" fill="#1E293B">B4</text>' +
      '<circle cx="' + hx(474).toFixed(1) + '" cy="' + hy(65).toFixed(1) + '" r="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.8"/><text x="' + (hx(474) - 10).toFixed(1) + '" y="' + (hy(65) + 3).toFixed(1) + '" text-anchor="end" font-size="7.2" font-weight="800" fill="#1E293B">B5</text>' +
      '<rect x="' + (hx(317) - 5).toFixed(1) + '" y="' + (hy(70) - 5).toFixed(1) + '" width="10" height="10" rx="2" fill="#FDE68A" stroke="#92400E" stroke-width="1.5"/><text x="' + (hx(317) + 10).toFixed(1) + '" y="' + (hy(70) + 3).toFixed(1) + '" text-anchor="start" font-size="6.8" font-weight="800" fill="#92400E">BED-CL-LV</text>' +
      '<text x="290" y="290" text-anchor="middle" font-size="7.4" font-weight="700" fill="#475569">B1–B5 Plain Black TR horiz @ ' + esc(fmtIn(11.5 + off())) + ' · H1 @ ' + esc(fmtIn(18 + off())) + ' (HOLD ENT) · Lights on Existing Panel</text></svg>';

    var elevSvg = '<svg viewBox="0 0 360 185" width="100%" xmlns="http://www.w3.org/2000/svg"><rect width="360" height="185" fill="#F8FAFC" rx="6"/>' +
      '<text x="180" y="16" text-anchor="middle" font-size="8.4" font-weight="800" fill="#0F2537">BEDROOM TRIM CLEARANCE ELEVATION (B1–B5 @ ' + esc(fmtIn(11.5 + off())) + ')</text>' +
      '<rect x="40" y="28" width="280" height="130" fill="#FFFFFF" stroke="#4338CA" stroke-width="1.4"/>' +
      '<rect x="40" y="138" width="280" height="20" fill="#FDF6E7" stroke="#9A5B06"/><text x="180" y="151" text-anchor="middle" font-size="6.4" font-weight="700" fill="#9A5B06">9-1/2" BASEBOARD</text>' +
      '<rect x="166" y="124" width="28" height="10" rx="1.5" fill="#1E293B" stroke="#0284C7"/><text x="180" y="118" text-anchor="middle" font-size="6.8" font-weight="800" fill="#1E293B">B1–B5 Black Horiz @ ' + esc(fmtIn(11.5 + off())) + '</text>' +
      '<rect x="64" y="42" width="232" height="62" fill="none" stroke="#94A3B8" stroke-dasharray="3,2"/><text x="180" y="76" text-anchor="middle" font-size="6.8" fill="#64748B">Lower Decorative Trim Frames (>=13-1/2" AFF)</text>' +
      '<text x="180" y="174" text-anchor="middle" font-size="6.8" fill="#475569">Clears 9-1/2" baseboard &amp; 13-1/2" lower trim · HOLD empty-ENT before wire pull</text></svg>';

    return '<div class="u4h-svg-wrap">' + floorSvg + '</div><div class="u4h-svg-wrap" style="margin-top:10px">' + elevSvg + '</div>';
  }

  function renderAtticMapSvg() {
    var S = 1.12, ox = 56, oy = 42;
    function ax(x) { return ox + x * S; }
    function ay(y) { return oy + y * S; }
    var flt = state.atticFilter, swOpt = state.atticSwitchOpt;
    var all = flt === "all" || state.step === "walls";
    var opKit = (all || flt === "kitchen") ? "1" : "0.16";
    var opAtt = (all || flt === "attic") ? "1" : "0.16";
    var opBth = (all || flt === "bath") ? "1" : "0.16";
    var opCom = (all || flt === "common") ? "1" : "0.16";
    var swX = swOpt === "optA" ? 94 : 112, swY = swOpt === "optA" ? 74 : 92;
    var swLbl = swOpt === "optA" ? t("Hatch Sw Opt A (Landing Wall)", "Apagador Op. A (Muro Descanso)", "Выкл. вар. A (стена)") : t("Hatch Sw Opt B (Inside 2× Curb)", "Apagador Op. B (Marco 2×)", "Выкл. вар. B (короб 2×)");

    return '<svg viewBox="0 0 680 448" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="680" height="448" fill="#F8FAFC" rx="8"/>' +
      '<text x="340" y="23" text-anchor="middle" font-size="10.8" font-weight="800" fill="#0F2537">' + esc(t("ATTIC 1:1 MAP (REV R9 · 508\" × 298\" · #15/#16 NEXT HVAC + 10-YR BATTERY SMOKE/CO)", "MAPA ÁTICO 1:1 (REV R9 · #15/#16 NEXT HVAC + HUMO/CO BATERÍA)", "ПЛАН ЧЕРДАКА 1:1 (РЕД. R9 · #15/#16 NEXT HVAC + ДАТЧИКИ 10 ЛЕТ)")) + '</text>' +
      svgCompass(646, 46) +
      '<polygon points="' + polyStr(U4_ROOMS.landing, ax, ay) + '" fill="#FDF6E7" stroke="#9A5B06" stroke-width="1.4" stroke-dasharray="5,3"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.kitchen, ax, ay) + '" fill="#FEFCE8" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.dining, ax, ay) + '" fill="#FFFFFF" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.living, ax, ay) + '" fill="#FFFFFF" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.hall, ax, ay) + '" fill="#F8FAFC" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bath, ax, ay) + '" fill="#F0FDF4" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.laundry, ax, ay) + '" fill="#FFF7ED" stroke="#94A3B8"/>' +
      '<polygon points="' + polyStr(U4_ROOMS.bedroom, ax, ay) + '" fill="#EEF2FF" stroke="#94A3B8"/>' +
      '<rect x="' + ax(28).toFixed(1) + '" y="' + ay(2).toFixed(1) + '" width="' + (168 * S).toFixed(1) + '" height="' + (162 * S).toFixed(1) + '" fill="none" stroke="#DC2626" stroke-width="1.2" stroke-dasharray="5,3"/>' +
      '<text x="' + ax(112).toFixed(1) + '" y="' + ay(15).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#991B1B">NEC 320.23(A): 72" HATCH GUARD ZONE</text>' +
      '<polyline points="' + ax(124).toFixed(1) + ',' + ay(74).toFixed(1) + ' ' + ax(174).toFixed(1) + ',' + ay(74).toFixed(1) + ' ' + ax(174).toFixed(1) + ',' + ay(213.5).toFixed(1) + '" fill="none" stroke="#D9A86C" stroke-width="' + (24 * S).toFixed(1) + '" opacity="0.55"/>' +
      '<rect x="' + ax(159).toFixed(1) + '" y="' + ay(213.5).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#E4F0E6" stroke="#2F6B3F" stroke-width="1.6"/>' +
      '<rect x="' + ax(157.4).toFixed(1) + '" y="' + ay(243.5).toFixed(1) + '" width="' + (33.25 * S).toFixed(1) + '" height="' + (29 * S).toFixed(1) + '" rx="3" fill="#1E293B"/>' +
      '<text x="' + ax(174).toFixed(1) + '" y="' + ay(261).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#FFFFFF">F1 #15</text>' +
      '<rect x="' + ax(100).toFixed(1) + '" y="' + ay(56).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" rx="2.5" fill="#E3EEF2" stroke="#1F5F7A" stroke-width="2"/><text x="' + ax(112).toFixed(1) + '" y="' + ay(76).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="#1F5F7A">HATCH</text>' +
      '<rect x="' + (ax(147) - 5).toFixed(1) + '" y="' + (ay(213.75) - 7).toFixed(1) + '" width="10" height="14" fill="#DC2626"/>' +
      '<g opacity="' + opKit + '"><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(76).toFixed(1) + ',' + ay(141).toFixed(1) + ' ' + ax(31.5).toFixed(1) + ',' + ay(141).toFixed(1) + '" fill="none" stroke="#D97706" stroke-width="2.4"/><rect x="' + (ax(76) - 6).toFixed(1) + '" y="' + (ay(141) - 6).toFixed(1) + '" width="12" height="12" fill="#FEF08A" stroke="#B45309" stroke-width="1.6"/><text x="' + ax(76).toFixed(1) + '" y="' + (ay(141) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.6" font-weight="800" fill="#92400E">Kit JB</text></g>' +
      '<g opacity="' + opAtt + '"><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(159).toFixed(1) + ',' + ay(258).toFixed(1) + '" fill="none" stroke="#0F172A" stroke-width="2.6"/><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(147).toFixed(1) + ',' + ay(92).toFixed(1) + ' ' + ax(swX).toFixed(1) + ',' + ay(swY).toFixed(1) + '" fill="none" stroke="#16A34A" stroke-width="2.2" stroke-dasharray="5,3"/><circle cx="' + ax(swX).toFixed(1) + '" cy="' + ay(swY).toFixed(1) + '" r="5" fill="#DCFCE7" stroke="#15803D" stroke-width="1.8"/><text x="' + (ax(swX) - 7).toFixed(1) + '" y="' + (ay(swY) + 12).toFixed(1) + '" text-anchor="end" font-size="6.8" font-weight="800" fill="#166534">' + esc(swLbl) + '</text><rect x="' + (ax(159) - 2).toFixed(1) + '" y="' + (ay(228) - 4).toFixed(1) + '" width="12" height="9" rx="2" fill="#FEF3C7" stroke="#B45309"/><text x="' + (ax(159) + 38).toFixed(1) + '" y="' + (ay(228) + 3).toFixed(1) + '" font-size="6.8" font-weight="800" fill="#92400E">GFCI #16</text></g>' +
      '<g opacity="' + opBth + '"><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(243).toFixed(1) + ',' + ay(68).toFixed(1) + '" fill="none" stroke="#15803D" stroke-width="2.3"/><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(315).toFixed(1) + ',' + ay(52).toFixed(1) + '" fill="none" stroke="#EA580C" stroke-width="2.3"/><rect x="' + (ax(243) - 6).toFixed(1) + '" y="' + (ay(68) - 6).toFixed(1) + '" width="12" height="12" fill="#FEF08A" stroke="#15803D" stroke-width="1.8"/><text x="' + ax(243).toFixed(1) + '" y="' + (ay(68) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#166534">Bath JB #13</text></g>' +
      '<g opacity="' + opCom + '"><polyline points="' + ax(147).toFixed(1) + ',' + ay(213.75).toFixed(1) + ' ' + ax(265).toFixed(1) + ',' + ay(108).toFixed(1) + ' ' + ax(395).toFixed(1) + ',' + ay(68).toFixed(1) + '" fill="none" stroke="#0284C7" stroke-width="2.2" stroke-dasharray="6,3"/><rect x="' + (ax(395) - 6).toFixed(1) + '" y="' + (ay(68) - 6).toFixed(1) + '" width="12" height="12" fill="#E0F2FE" stroke="#0284C7" stroke-width="1.8"/><text x="' + ax(395).toFixed(1) + '" y="' + (ay(68) - 10).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#075985">Common JB #10</text></g>' +
      '<circle cx="' + ax(250).toFixed(1) + '" cy="' + ay(115).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/><text x="' + ax(250).toFixed(1) + '" y="' + (ay(115) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
      '<circle cx="' + ax(414).toFixed(1) + '" cy="' + ay(102).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/><text x="' + ax(414).toFixed(1) + '" y="' + (ay(102) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
      '<circle cx="' + ax(402).toFixed(1) + '" cy="' + ay(218).toFixed(1) + '" r="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/><text x="' + ax(402).toFixed(1) + '" y="' + (ay(218) + 2.2).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="#991B1B">SD</text>' +
      '<rect x="18" y="402" width="644" height="32" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/><text x="340" y="421" text-anchor="middle" font-size="7.6" font-weight="700" fill="#334155">SD = 10-yr sealed-battery Smoke/CO (0 hardwired 14/3 pulls) · 3 flagged J-Boxes · Zero screws into flat roof deck</text></svg>';
  }

  function renderRoomDetail() {
    var r = state.roomTab;
    var cH = fmtIn(state.counterH + off());

    if (r === "kitchen") {
      return datumBannerHtml() +
        '<div class="u4h-svg-wrap">' + renderKitchenPlanSvg() + '</div>' +
        renderKitchen4WallElevations() +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 1: Kitchen (#1–#9) — Option 2 Wall-Reset Hybrid", "Cuarto 1: Cocina (#1–#9) — Opción 2 Híbrida", "Комната 1: Кухня (#1–#9) — Вариант 2 Гибрид")) + '</h3>' +
          '<ul class="u4h-StatusList">' +
            '<li>' + esc(t("Counter outlets @ " + cH + " (#1 East, #2 South, #3 West: 20A AFCI-Only BRN120AFCS + Wall Slim TR GFCI). Zero screws/boxes in East 13\"–27-1/2\" × 53\"–77\" AFF Panel-back zone.", "Contactos cubierta @ " + cH + " (#1 Este, #2 Sur, #3 Oeste: AFCI BRN120AFCS + GFCI muro). Cero tornillos en respaldo tablero 13\"–27-1/2\" × 53\"–77\" AFF.", "Розетки фартука @ " + cH + " (#1 Восток, #2 Юг, #3 Запад: AFCI BRN120AFCS + УЗО в стене). Ноль саморезов за щитом 13\"–27-1/2\" × 53\"–77\".")) + '</li>' +
            '<li>' + esc(t("Fridge REF-1 (#4 · BRN120A1CS): 15A White TR Recessed Duplex (210.21(B)(3)) or 20A Single Recessed (5-20R) @ East 68\" N, " + fmtIn(15 + off()) + ". Range RG-1 (#7 · BRN115A1CS / BRP115DF*): 15A TR Recessed @ West 33\" N, " + fmtIn(3 + off()) + ". Hood HD-1 (#8 · BRN115AFCS + BRLWCS*): flush 1-gang 2\"×3\" @ 83\"–86\" AFF.", "Refrigerador REF-1 (#4 · BRN120A1CS): Doble Empotrado 15A TR (210.21(B)(3)) o Sencillo 20A (5-20R) @ " + fmtIn(15 + off()) + ". Estufa RG-1 (#7 · BRN115A1CS / BRP115DF*): @ " + fmtIn(3 + off()) + ". Campana HD-1 (#8 · BRN115AFCS + BRLWCS*): 1-gang 2\"×3\" @ 83\"–86\".", "Холодильник REF-1 (#4 · BRN120A1CS): двойная 15А TR (210.21(B)(3)) или одиночная 20А (5-20R) @ " + fmtIn(15 + off()) + ". Плита RG-1 (#7 · BRN115A1CS / BRP115DF*): @ " + fmtIn(3 + off()) + ". Вытяжка HD-1 (#8 · BRN115AFCS + BRLWCS*): 83\"–86\".")) + '</li>' +
          '</ul></div>' +
        '<div class="u4h-photo-grid">' +
          '<div class="u4h-photo-card"><img src="./assets/west-range-wall.jpeg" alt="Kitchen West Range Wall"><div class="u4h-photo-cap">' + esc(t("West Range Wall — Open Studs, Hood & Range", "Muro Oeste — Postes Abiertos, Campana y Estufa", "Западная стена — открытый каркас, вытяжка и плита")) + '</div></div>' +
          '<div class="u4h-photo-card"><img src="./assets/south-sink-wall.jpg" alt="Kitchen South Wall"><div class="u4h-photo-cap">' + esc(t("South Wall — Sink, Window & Pie-Safe", "Muro Sur — Tarja, Ventana y Pie-Safe", "Южная стена — мойка и окно")) + '</div></div>' +
        '</div>';
    }
    if (r === "living-dining") {
      return datumBannerHtml() + renderLivingDiningSvg() +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 2: Living & Dining (#10 New Drops + Existing Panel)", "Cuarto 2: Sala y Comedor (#10 Nuevos + Panel Existente)", "Комната 2: Гостиная и столовая (#10 Новые + старый щит)")) + '</h3><ul class="u4h-StatusList">' +
        '<li>' + esc(t("Reused outlets (D1, D4, L1, L3, L4) and room lights stay on Existing Panel (0 subpanel spaces). #10 (BRN120AFCS) feeds ONLY new 12/2 drops (D2, D3, L2, L5 @ " + fmtIn(18 + off()) + " — HOLD empty-ENT).", "Existentes (D1, D4, L1, L3, L4) y luces siguen en Panel Existente (0 espacios). #10 SOLO bajadas nuevas (D2, D3, L2, L5 @ " + fmtIn(18 + off()) + " — PAUSA ENT).", "Старые розетки и свет остаются на старом щите (0 мест). #10 ТОЛЬКО новые линии (D2, D3, L2, L5 @ " + fmtIn(18 + off()) + " — ПАУЗА ENT).")) + '</li></ul></div>';
    }
    if (r === "bathroom") {
      return datumBannerHtml() + renderBathroomSvg() +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 3: Bathroom (#13 All-in-One 100% 12/2)", "Cuarto 3: Baño (#13 Todo-en-Uno 100% 12/2)", "Комната 3: Ванная (#13 — 100% 12/2)")) + '</h3><ul class="u4h-StatusList">' +
        '<li>' + esc(t("Single 20A Standard BR120 (AFCI-exempt CEC 210.12(B)) + 100% 12/2 Yellow via Bath J-Box. V1 (@ " + fmtIn(48 + off()) + ") & T1 (@ " + fmtIn(12.5 + off()) + ", separate pre-tile leg for #19) LINE-only GFCIs so lights/fan stay ON. Pocket door RETIRED -> 28\" outward door.", "Interruptor estándar 20A BR120 + 100% 12/2 vía Caja Baño. V1 (@ " + fmtIn(48 + off()) + ") y T1 (@ " + fmtIn(12.5 + off()) + ", ramal pre-azulejo #19) solo LINE. Puerta corrediza RETIRADA -> 28\" afuera.", "Автомат 20А BR120 + 100% 12/2 через Bath JB. V1 (@ " + fmtIn(48 + off()) + ") и T1 (@ " + fmtIn(12.5 + off()) + ", отд. спуск до плитки #19) только LINE. Дверь 28\" наружу.")) + '</li></ul></div>';
    }
    if (r === "laundry") {
      return datumBannerHtml() + renderLaundrySvg() +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 4: Laundry Closet (#14 LG WashTower)", "Cuarto 4: Lavandería (#14 LG WashTower)", "Комната 4: Прачечная (#14 LG WashTower)")) + '</h3><ul class="u4h-StatusList">' +
        '<li>' + esc(t("Both 120V plugs of LG WKG101HVA share 1× Plain White TR duplex East wall @ " + fmtIn(38 + off()) + " (clears 8-1/4\" Murphy door; Panel DF BRN120A1CS). Move WashTower in BEFORE hanging Murphy door.", "Ambos enchufes 120V LG WKG101HVA en 1× contacto doble TR muro Este @ " + fmtIn(38 + off()) + " (libra puerta Murphy 8-1/4\"; Panel DF BRN120A1CS).", "Обе вилки 120В LG WKG101HVA в 1× двойную розетку TR Восток @ " + fmtIn(38 + off()) + " (зазор Murphy 8-1/4\"; АВДТ BRN120A1CS).")) + '</li></ul></div>';
    }
    if (r === "bedroom-hall") {
      return datumBannerHtml() + renderBedroomHallSvg() +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 5: Bedroom & Hallway (#10 New Drops + Existing Panel)", "Cuarto 5: Recámara y Pasillo (#10 Nuevos + Panel Existente)", "Комната 5: Спальня и коридор (#10 Новые + старый щит)")) + '</h3><ul class="u4h-StatusList">' +
        '<li>' + esc(t("B1–B5 Plain Black TR horizontal @ " + fmtIn(11.5 + off()) + " + Hall H1 @ " + fmtIn(18 + off()) + " on #10 (HOLD empty-ENT before inspection; split-ready to #11). Keep NW Temp Closet ceiling OPEN; lights stay on Existing Panel.", "B1–B5 negras horizontales @ " + fmtIn(11.5 + off()) + " + H1 @ " + fmtIn(18 + off()) + " en #10 (PAUSA ENT). Techo clóset NO abierto; luces en Panel Existente.", "B1–B5 чёрные гориз. @ " + fmtIn(11.5 + off()) + " + H1 @ " + fmtIn(18 + off()) + " на #10 (ПАУЗА ENT). Потолок шкафа СЗ открыт; свет на старом щите.")) + '</li></ul></div>';
    }
    return datumBannerHtml() + '<div class="u4h-svg-wrap">' + renderAtticMapSvg() + '</div>' +
      '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Room 6: Attic & Smoke/CO (#15, #16 NEXT HVAC + 10-Yr Battery)", "Cuarto 6: Ático y Humo/CO (#15, #16 NEXT HVAC + Batería 10 Años)", "Комната 6: Чердак и дым/CO (#15, #16 NEXT HVAC + батарея 10 лет)")) + '</h3><ul class="u4h-StatusList">' +
      '<li>' + esc(t("NEXT HVAC supplies & terminates #15 (F1 Furnace + Disconnect) & #16 (LINE-only 15A TR GFCI <=25 ft, Hatch Switch outside Door 4, 2× enclosed LEDs). 3 ceiling 10-yr sealed-battery Smoke/CO alarms (0 hardwired 14/3 pulls).", "NEXT HVAC suministra #15 (F1) y #16 (GFCI 15A LINE, apagador fuera Puerta 4, 2× LEDs). 3 detectores Humo/CO de batería 10 años (0 cables 14/3).", "NEXT HVAC выполняет #15 (F1) и #16 (УЗО 15А LINE, выкл. у Двери 4, 2× LED). 3 датчика дыма/CO на 10 лет (0 кабелей 14/3).")) + '</li></ul></div>';
  }

  /* ── INTERACTIVE 2-COLUMN 20-SPACE EATON BRP20L125G PANEL SCHEDULE ── */
  function renderVisualPanelBoard() {
    var odd = [], even = [];
    CIRCUITS.forEach(function (c) {
      if (c.sp % 2 === 1) odd.push(c); else even.push(c);
    });
    var rows = [];
    for (var i = 0; i < 10; i++) {
      var L = odd[i], R = even[i];
      [L, R].forEach(function (c) {
        if (!c) return;
        var sel = state.selectedCircuit === c.id;
        rows.push(
          '<button type="button" class="u4h-panel-slot' + (sel ? " is-selected" : "") + (c.grp === "spare" ? " is-spare" : "") + '" data-pslot="' + c.id + '">' +
            '<span class="u4h-slot-num" style="background:' + c.col + '">#' + c.sp + '</span>' +
            '<span class="u4h-slot-info">' +
              '<div class="u4h-slot-name">' + esc(t(c.shortEn, c.shortEs, c.shortRu)) + '</div>' +
              '<div class="u4h-slot-meta">' + esc(c.amp + " · " + c.cat) + '</div>' +
            '</span>' +
          '</button>'
        );
      });
    }
    var cur = getCircuitObj(state.selectedCircuit);
    return '<div class="u4h-panel-board">' +
      '<div class="u4h-panel-hdr">' +
        '<span>EATON BRP20L125G (125A · 20 SPACES · DINING WEST WALL @ 65" CL)</span>' +
        '<span>14 NEW + 6 OPEN SPARES</span>' +
      '</div>' +
      '<div class="u4h-panel-grid">' + rows.join("") + '</div>' +
    '</div>' +
    '<div class="u4h-item-card is-selected">' +
      '<div class="u4h-item-main">' +
        '<div class="u4h-item-name">#' + cur.sp + ' · ' + esc(t(cur.en, cur.es, cur.ru)) + '</div>' +
        '<div class="u4h-item-meta">' + esc(cur.st + " · " + cur.amp + " · " + cur.cat + " · " + cur.wire) + '</div>' +
        '<div class="u4h-item-note">' + esc(t(cur.routeEn, cur.routeEs, cur.routeRu)) + '</div>' +
      '</div>' +
      (cur.grp !== "spare" ? '<button type="button" class="u4h-btn is-primary" data-jump-cir="' + cur.id + '">' + esc(t("Highlight on Map →", "Ver en Mapa →", "Показать на плане →")) + '</button>' : '') +
    '</div>';
  }

  /* ── MAIN RENDER ── */
  function render() {
    var host = document.getElementById("u4hBody");
    var holdEl = document.getElementById("u4hHoldStrip");
    if (!host) return;

    if (holdEl) {
      holdEl.className = "u4h-hold-strip";
      holdEl.innerHTML =
        '<strong>' + esc(t("REV R9 MASTER PLAN — ACTIVE HOLDS:", "PLAN MAESTRO REV R9 — PAUSAS ACTIVAS:", "МАСТЕР-ПЛАН РЕД. R9 — АКТИВНЫЕ ПАУЗЫ:")) + '</strong> ' +
        esc(t("Do NOT pull non-kitchen #10 wire through empty ENT, cut Dining Subpanel side-entry notches, or cut the Door 4 attic hatch before inspection/owner sign-off and open-wall verification photos.",
              "NO jalar cable #10 en ENT fuera de cocina, NO cortar muescas laterales en el Subtablero Comedor ni cortar la escotilla Puerta 4 antes de aprobación y fotos de verificación.",
              "НЕ протягивать кабель #10 в гофре ENT вне кухни, НЕ делать боковые вырезы Щитка столовой и НЕ вырезать люк Двери 4 до согласования и контрольных фото."));
    }

    var stepIdx = STEPS.findIndex(function (s) { return s.id === state.step; });
    if (stepIdx < 0) { stepIdx = 0; state.step = STEPS[0].id; }

    var stepPills = '<div class="u4h-steps" role="tablist">' +
      STEPS.map(function (s) {
        var act = s.id === state.step;
        return '<button type="button" class="u4h-step-btn' + (act ? " is-active" : "") + '" data-step="' + s.id + '" role="tab" aria-selected="' + (act ? "true" : "false") + '">' + esc(t(s.en, s.es, s.ru)) + '</button>';
      }).join("") +
    '</div>';

    var title = t("Whole-Unit Interactive Electrical Plan (Rev R9 · 14 New + 6 Open Spares)", "Plano Eléctrico Interactivo General (Rev R9 · 14 Nuevos + 6 Reservas)", "Интерактивный план электрики квартиры (Ред. R9 · 14 линий + 6 резерв)");
    var sub = t("Option 2 Wall-Reset Hybrid · Click any circuit #1–#16 or Existing Panel to highlight exact boxes, homeruns & breaker slot", "Opción 2 Híbrida · Toca cualquier circuito #1–#16 o Tablero Existente para resaltar cajas, rutas y espacio", "Вариант 2 Гибрид · Нажмите на любую линию #1–#16 или существующий щит для подсветки коробок и трасс");
    var inner = "";

    if (state.step === "outlets") {
      var activeCir = getCircuitObj(state.circuitFilter !== "all" ? state.circuitFilter : state.selectedCircuit);
      var filterChips = [
        { id: "all", lbl: t("All Circuits", "Todos", "Все линии"), col: "#1f5f7a" }
      ].concat(CIRCUITS.filter(function (c) { return c.grp !== "spare"; }).map(function (c) {
        return { id: c.id, lbl: "#" + c.sp, col: c.col };
      })).concat([
        { id: "EXISTING", lbl: t("Existing Panel", "Panel Existente", "Старый щит"), col: "#64748B" }
      ]);

      inner =
        '<div class="u4h-kpi-grid">' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Subpanel Used", "Tablero Usado", "Занято в щите")) + '</div><div class="u4h-kpi-val is-ok">14 / 20</div><div class="u4h-kpi-sub">#1–#10, #13–#16</div></div>' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Open Spares", "Reservas Libres", "Свободный резерв")) + '</div><div class="u4h-kpi-val is-info">6 Spares</div><div class="u4h-kpi-sub">#11, #12, #17–#20</div></div>' +
          '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(t("Counter Outlets", "Altura Cubierta", "Высота фартука")) + '</div><div class="u4h-kpi-val is-info">' + fmtIn(state.counterH + off()) + '</div><div class="u4h-kpi-sub">' + esc(state.floorDown ? t("Finished floor", "Piso terminado", "Чистовой пол") : t("Bare subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой пол (+3/4\")")) + '</div></div>' +
        '</div>' +
        masterPdfBarHtml() +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Map View:", "Vista:", "Вид:")) + '</span>' +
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
        '<div class="u4h-cir-filter-bar" role="group" aria-label="Circuit filter">' +
          filterChips.map(function (fc) {
            var on = state.circuitFilter === fc.id;
            return '<button type="button" class="u4h-cir-chip' + (on ? " is-active" : "") + '" data-cfilt="' + fc.id + '">' +
              '<span class="u4h-cir-swatch" style="background:' + fc.col + '"></span>' + esc(fc.lbl) +
            '</button>';
          }).join("") +
        '</div>' +
        '<div class="u4h-svg-wrap">' + (state.mapMode === "unit" ? renderWholeUnitMapSvg() : renderKitchenPlanSvg()) + '</div>' +
        '<div class="u4h-item-card is-selected">' +
          '<div class="u4h-item-main">' +
            (state.selectedBoxLabel ? '<div class="u4h-item-meta" style="color:var(--accent);font-weight:700;margin-bottom:2px;">' + esc(state.selectedBoxLabel) + '</div>' : '') +
            '<div class="u4h-item-name">#' + activeCir.sp + ' · ' + esc(t(activeCir.en, activeCir.es, activeCir.ru)) + '</div>' +
            '<div class="u4h-item-meta">' + esc(activeCir.st + " · " + activeCir.amp + " · " + activeCir.cat + " · " + activeCir.wire) + '</div>' +
            '<div class="u4h-item-note">' + esc(t(activeCir.routeEn, activeCir.routeEs, activeCir.routeRu)) + '</div>' +
          '</div>' +
        '</div>';

    } else if (state.step === "walls") {
      title = t("Room Wall Elevations & 1:1 Details (All 6 Room Groups · Rev R9)", "Elevaciones y Detalles 1:1 por Cuarto (6 Grupos · Rev R9)", "Развёртки стен и детали 1:1 (6 групп комнат · Ред. R9)");
      sub = t("Dimensioned 1:1 room plans & wall elevations with live bare-subfloor (+t) datum toggle", "Planos y elevaciones 1:1 acotadas con referencia de subpiso (+t) en vivo", "Планы и развёртки 1:1 с живым переключением отметки чернового пола (+t)");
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
      title = t("Interactive 20-Space Eaton BRP20L125G Panel Schedule (Rev R9)", "Tablero Interactivo Eaton BRP20L125G de 20 Espacios (Rev R9)", "Интерактивная схема щита Eaton BRP20L125G на 20 мест (Ред. R9)");
      sub = t("Click any breaker slot to inspect its Option 2 Hybrid spec or highlight its boxes & homerun on the Whole-Unit Map", "Toca cualquier espacio para ver su especificación Opción 2 Híbrida o resaltarlo en el Mapa General", "Нажмите на любой автомат для просмотра спецификации или подсветки на плане квартиры");
      inner = masterPdfBarHtml() + renderVisualPanelBoard();

    } else if (state.step === "attic-runs") {
      title = t("Attic & Ceiling Homeruns — 1:1 Map (Rev R9)", "Rutas en Ático y Techo — Mapa 1:1 (Rev R9)", "Чердачные трассы — план 1:1 (Ред. R9)");
      sub = t("24\"×36\" Hatch outside Door 4 · 24\" walkway to F1 #15 & GFCI #16 (NEXT HVAC) · 3 Flagged J-Boxes · 3 Battery Smoke/CO", "Escotilla 24\"×36\" afuera Puerta 4 · Pasillo 24\" a F1 #15 y GFCI #16 · 3 Cajas Abanderadas · 3 Humo/CO Batería", "Люк 24\"×36\" у Двери 4 · Мостки 24\" к F1 #15 и УЗО #16 · 3 коробки с флажками · 3 датчика дыма/CO");
      inner =
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Filter group:", "Filtrar grupo:", "Фильтр:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              [["all", t("All Attic Runs", "Todas", "Все")], ["kitchen", t("Kitchen (#3, #7–#9)", "Cocina", "Кухня")], ["attic", t("Attic / NEXT (#15, #16)", "Ático / NEXT", "Чердак / NEXT")], ["bath", t("Bath / Laundry (#13, #14)", "Baño / Lav.", "Ванная / Прач.")], ["common", t("New #10 Drops", "Nuevos #10", "Новые #10")]].map(function (f) {
                return '<button type="button" class="u4h-pill' + (state.atticFilter === f[0] ? " is-active" : "") + '" data-afilt="' + f[0] + '">' + esc(f[1]) + '</button>';
              }).join("") +
            '</div>' +
          '</div>' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + esc(t("Hatch Switch:", "Apagador Escotilla:", "Выключатель люка:")) + '</span>' +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.atticSwitchOpt === "optA" ? " is-active" : "") + '" data-asw="optA">' + esc(t("Option A: Landing Wall", "Opción A: Muro Descanso", "Вариант A: стена")) + '</button>' +
              '<button type="button" class="u4h-pill' + (state.atticSwitchOpt === "optB" ? " is-active" : "") + '" data-asw="optB">' + esc(t("Option B: Inside 2× Curb", "Opción B: Marco 2×", "Вариант B: короб 2×")) + '</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-svg-wrap">' + renderAtticMapSvg() + '</div>';

    } else if (state.step === "attic-guide") {
      title = t("Attic J-Box, Flat-Roof & Protection Rules (Rev R9)", "Reglas de Cajas en Ático, Techo Plano y Protección (Rev R9)", "Правила коробок чердака и плоской крыши (Ред. R9)");
      sub = t("Keep all 3 J-Boxes accessible above insulation · Zero screws into flat roof deck · 72\" guard strips at Door 4 Hatch", "Mantener las 3 cajas accesibles sobre aislamiento · Cero tornillos al techo plano · Listones a 72\" de Escotilla Puerta 4", "Все 3 коробки выше утеплителя · Без саморезов в настил крыши · Планки 72\" у люка Двери 4");
      inner = '<div class="u4h-card"><ul class="u4h-StatusList">' +
        '<li><strong>NEC 320.23(A) — 72" Hatch Guard Zone:</strong> ' + esc(t("Protect any NM-B cable within 6 ft (72\") of the outside-Door-4 24\"×36\" hatch edge with wood guard strips along joists, and never trap cable under the 24\" OSB walkway.", "Proteger cualquier cable NM-B dentro de 72\" de la escotilla 24\"×36\" con listones de madera y nunca atrapar cable bajo el pasillo OSB de 24\".", "Защитить кабели NM-B в радиусе 72\" от люка 24\"×36\" деревянными планками; не зажимать под настилом 24\".")) + '</li>' +
        '<li><strong>Flat Roof Deck Protection (#16 NEXT HVAC):</strong> ' + esc(t("Mount both enclosed attic LEDs on horizontal 2×4 rafter blocking >=1-1/2\" below flat roof deck — ZERO screws upward into roofing membrane. Wire 15A TR GFCI <=25 ft from F1 LINE-only (LOAD taped off).", "Montar los 2 LEDs cerrados sobre bloqueo 2×4 >=1-1/2\" bajo la cubierta — CERO tornillos a la membrana. Cablear GFCI 15A <=25 pies de F1 solo LINE (LOAD encintado).", "Крепить оба закрытых LED на перемычках 2×4 >=1-1/2\" ниже настила — БЕЗ саморезов в кровлю. УЗО 15А <=25 фут. от F1 только LINE (LOAD изолирован).")) + '</li>' +
        '<li><strong>3 Flagged Accessible Attic J-Boxes:</strong> ' + esc(t("Mount 4-11/16\" × 2-1/8\" metal J-Boxes (Kitchen West/North, Bath #13, Common #10) above insulation with blank covers and visible flags; max 2 cables per top-plate hole sealed with fire caulk.", "Montar cajas metálicas 4-11/16\" × 2-1/8\" (Cocina, Baño #13, Comunes #10) sobre el aislamiento con tapa ciega y bandera; máx. 2 cables por perforación con sellador cortafuego.", "Металлические коробки 4-11/16\" × 2-1/8\" (Кухня, Ванная #13, Общие #10) выше утеплителя с глухими крышками и флажками; макс. 2 кабеля в отверстие + огнезащитный герметик.")) + '</li>' +
      '</ul></div>';

    } else {
      title = t("Active Holds & Rev R9 Hardware Takeoff (Zero Prices)", "Pausas Activas y Lista de Herrajes Rev R9 (Sin Precios)", "Активные паузы и спецификация Ред. R9 (без цен)");
      sub = t("Owner supplies 12 breakers + 1× BRLWCS* + 23 TR outlets · NEXT HVAC supplies #15 & #16 · Reused circuits stay on Existing Panel", "Propietaria suministra 12 pastillas + 1× BRLWCS* + 23 contactos TR · NEXT HVAC #15 y #16 · Reusados en Panel Existente", "Владелец: 12 автоматов + 1× BRLWCS* + 23 розетки TR · NEXT HVAC: #15 и #16 · Старые линии на старом щите");
      inner =
        '<div class="u4h-banner is-warn"><strong>' + esc(t("3 Mandatory Active Holds & Pre-Close-In Gates:", "3 Pausas Activas Obligatorias y Filtros Pre-Cierre:", "3 обязательные активные паузы до зашивки стен:")) + '</strong><ul class="u4h-StatusList" style="margin-top:6px;">' +
          '<li><strong>1. Non-Kitchen Empty-ENT Hold:</strong> ' + esc(t("Set boxes and empty blue ENT smurf tube only for new #10 closed-wall drops (D2, D3, L2, L5, H1, B1–B5) — pull zero wire until post-inspection release.", "Instalar solo cajas y manguera ENT vacía para bajadas nuevas #10 (D2, D3, L2, L5, H1, B1–B5) — no jalar cable hasta liberación post-inspección.", "Только коробки и пустая гофра ENT для новых линий #10 (D2, D3, L2, L5, H1, B1–B5) — без протяжки кабеля до релиза после инспекции.")) + '</li>' +
          '<li><strong>2. Dining Subpanel Side-Entry Notch Hold:</strong> ' + esc(t("Confirm 80A/#4 Cu vs. 100A/#3 Cu feeder with NEXT HVAC before cutting side-entry notches or closing framing; keep zero screws 53\"–77\" AFF on Kitchen back (13\"–27-1/2\" N).", "Confirmar alimentador 80A/#4 vs. 100A/#3 con NEXT HVAC antes de cortar muescas o cerrar muro; cero tornillos 53\"–77\" AFF detrás en Cocina.", "Согласовать ввод 80А/#4 или 100А/#3 с NEXT HVAC до вырезов и зашивки; без саморезов 53\"–77\" со стороны кухни.")) + '</li>' +
          '<li><strong>3. Door-4 Attic Hatch &amp; Pre-Close-In Photo Gate:</strong> ' + esc(t("Hold outside-Door-4 24\"×36\" hatch cuts until NEXT markout; verify South window centerline (87\" vs 90\" W) before fastening S2 & DW/GD; pull separate pre-tile Toilet T1 12/2 leg and photograph open walls.", "Pausar corte de escotilla 24\"×36\" afuera Puerta 4 hasta trazo con NEXT; verificar eje ventana Sur (87\"/90\") antes de fijar S2/DW-GD; tomar fotos con cinta métrica antes de cerrar.", "Не вырезать люк 24\"×36\" у Двери 4 до разметки NEXT; проверить ось южного окна (87\"/90\") до крепежа S2/DW-GD; сфотографировать открытые стены.")) + '</li>' +
        '</ul></div>' +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Owner-Supplied Eaton Type BR Breakers (12 Total + 1 Handle Lock; NEXT HVAC Supplies #15 & #16)", "Pastillas Eaton Tipo BR Propietaria (12 Total + 1 Bloqueo; NEXT HVAC #15 y #16)", "Автоматы Eaton Type BR от владельца (12 шт. + 1 фиксатор; NEXT HVAC #15 и #16)")) + '</h3><ul class="u4h-StatusList">' +
          '<li><strong>2× 20A Dual-Function AFCI/GFCI (BRN120A1CS / BRP120DF)</strong> — #4 Fridge, #14 WashTower</li>' +
          '<li><strong>1× 15A Dual-Function AFCI/GFCI (BRN115A1CS pigtail / BRP115DF plug-on)*</strong> — #7 Gas Range (*confirm Viking manual p. 4 vs BRN115AFCS with C-10)</li>' +
          '<li><strong>5× 20A AFCI-Only (BRN120AFCS / BRP120AF)</strong> — #1, #2, #3, #5, #10</li>' +
          '<li><strong>3× 15A AFCI-Only (BRN115AFCS / BRP115AF)</strong> — #6 Disposal, #8 Hood (+ 1× BRLWCS lock, confirm vs BRLW1), #9 Kitchen Lights</li>' +
          '<li><strong>1× 20A Standard (BR120)</strong> — #13 Bathroom All-in-One (AFCI-exempt per CEC 210.12(B))</li>' +
        '</ul></div>' +
        '<div class="u4h-card"><h3 style="margin:0 0 8px;font-size:15px;">' + esc(t("Owner-Supplied TR Wall Receptacles (23 Total; Excludes NEXT HVAC #16 Attic GFCI)", "Contactos de Muro TR Propietaria (23 Total; Excluye GFCI Ático #16 NEXT HVAC)", "Розетки TR от владельца (23 шт.; без чердачного УЗО #16 NEXT HVAC)")) + '</h3><ul class="u4h-StatusList">' +
          '<li><strong>6× 20A White TR Self-Test Slim GFCI (GFTR2-W)</strong> — #1 East 1, #2 South 1, #3 West 1, #5 DW (LINE-only), #13 Bath V1 &amp; T1 (LINE-only)</li>' +
          '<li><strong>1× 15A White TR Self-Test Slim GFCI (GFTR1-W, 5-15R)</strong> — #6 Disposal (LINE-only)</li>' +
          '<li><strong>2× Recessed TR Receptacles</strong> — #4 Fridge (15A White TR Recessed Duplex per 210.21(B)(3) or 20A Single 5-20R @ 15\" AFF) + #7 Range (15A White TR Recessed @ 3\" AFF)</li>' +
          '<li><strong>9× Plain White TR Decorator Duplex (1× 10-pk)</strong> — #1 East 2, #2 South 2, #3 West 2, #14 Laundry, #10 D2, D3, L2, L5, H1</li>' +
          '<li><strong>5× Plain Black TR Decorator Duplex (HOLD until post-inspection #10 release)</strong> — #10 Bedroom B1–B5 (11-1/2\" AFF horizontal)</li>' +
        '</ul></div>';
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

  function triggerMasterPdf() {
    var l = getLang();
    var stem = l === "es" ? "2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES" : "2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN";
    var pdfUrl = "../../wiki-pdfs/" + stem + ".pdf";
    fetch(pdfUrl, { method: "HEAD" }).then(function (r) {
      if (r.ok) {
        if (window.U4PlanNav && window.U4PlanNav.isEmbedded && window.U4PlanNav.isEmbedded()) {
          window.U4PlanNav.postToParent({ type: "u4:nav-wiki", hash: "#doc:" + stem });
        } else {
          window.open(pdfUrl, "_blank", "noopener");
        }
      } else if (window.U4PlanNav && typeof window.U4PlanNav.triggerPrintPdf === "function") {
        window.U4PlanNav.triggerPrintPdf();
      } else {
        window.print();
      }
    }).catch(function () {
      if (window.U4PlanNav && typeof window.U4PlanNav.triggerPrintPdf === "function") window.U4PlanNav.triggerPrintPdf();
      else window.print();
    });
  }

  function syncUrlStep() {
    var rawHash = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(rawHash.indexOf("=") >= 0 ? rawHash : (rawHash ? "step=" + rawHash : ""));
    var sp = new URLSearchParams(window.location.search || "");
    var wantStep = hp.get("step") || sp.get("step") || "";
    var wantRoom = hp.get("room") || sp.get("room") || "";
    var changed = false;
    if (wantStep) {
      var n = parseInt(wantStep, 10);
      if (!isNaN(n) && n >= 1 && n <= STEPS.length && state.step !== STEPS[n - 1].id) {
        state.step = STEPS[n - 1].id;
        changed = true;
      } else {
        var sm = STEPS.find(function (s) { return s.id === wantStep; });
        if (sm && state.step !== sm.id) { state.step = sm.id; changed = true; }
      }
    }
    if (wantRoom) {
      var rm = ROOM_TABS.find(function (rt) { return rt.id === wantRoom; });
      if (rm) {
        if (state.step !== "walls") { state.step = "walls"; changed = true; }
        if (state.roomTab !== rm.id) { state.roomTab = rm.id; changed = true; }
      }
    }
    return changed;
  }

  function wireEvents() {
    var host = document.getElementById("u4hBody");
    if (!host) return;
    window.addEventListener("hashchange", function () {
      if (syncUrlStep()) render();
    });
    host.addEventListener("click", function (ev) {
      if (ev.target.closest("#u4MasterPdfBtn")) { triggerMasterPdf(); return; }
      var btn = ev.target.closest("[data-step],[data-nav],[data-mmode],[data-fl],[data-rtab],[data-cfilt],[data-pslot],[data-jump-cir],[data-afilt],[data-asw],[data-cir]");
      if (!btn) return;
      if (btn.hasAttribute("data-step")) {
        state.step = btn.getAttribute("data-step");
        if (window.history && window.history.replaceState) window.history.replaceState(null, "", "#step=" + encodeURIComponent(state.step));
        window.scrollTo(0, 0);
      } else if (btn.hasAttribute("data-nav")) {
        var idx = STEPS.findIndex(function (s) { return s.id === state.step; });
        var nxt = idx + parseInt(btn.getAttribute("data-nav"), 10);
        if (nxt >= 0 && nxt < STEPS.length) {
          state.step = STEPS[nxt].id;
          if (window.history && window.history.replaceState) window.history.replaceState(null, "", "#step=" + encodeURIComponent(state.step));
          window.scrollTo(0, 0);
        }
      } else if (btn.hasAttribute("data-mmode")) {
        state.mapMode = btn.getAttribute("data-mmode");
      } else if (btn.hasAttribute("data-fl")) {
        state.floorDown = btn.getAttribute("data-fl") === "done";
      } else if (btn.hasAttribute("data-rtab")) {
        state.roomTab = btn.getAttribute("data-rtab");
      } else if (btn.hasAttribute("data-cfilt")) {
        var cf = btn.getAttribute("data-cfilt");
        state.circuitFilter = cf;
        if (cf !== "all") state.selectedCircuit = cf;
        state.selectedBoxLabel = "";
      } else if (btn.hasAttribute("data-pslot")) {
        state.selectedCircuit = btn.getAttribute("data-pslot");
      } else if (btn.hasAttribute("data-jump-cir")) {
        var jc = btn.getAttribute("data-jump-cir");
        state.step = "outlets";
        state.mapMode = "unit";
        state.circuitFilter = jc;
        state.selectedCircuit = jc;
        window.scrollTo(0, 0);
      } else if (btn.hasAttribute("data-afilt")) {
        state.atticFilter = btn.getAttribute("data-afilt");
      } else if (btn.hasAttribute("data-asw")) {
        state.atticSwitchOpt = btn.getAttribute("data-asw");
      } else if (btn.hasAttribute("data-cir")) {
        var cid = btn.getAttribute("data-cir");
        state.selectedCircuit = cid;
        state.selectedBoxLabel = btn.getAttribute("data-box") || "";
      }
      render();
    });
  }

  window.U4PlanControl = {
    showView: function (args) {
      args = args || {};
      if (args.step != null && args.step !== "") {
        var n = parseInt(args.step, 10);
        if (!isNaN(n) && n >= 1 && n <= STEPS.length) state.step = STEPS[n - 1].id;
        else {
          var sm = STEPS.find(function (s) { return s.id === String(args.step); });
          if (sm) state.step = sm.id;
        }
      }
      if (args.room) {
        var rm = ROOM_TABS.find(function (rt) { return rt.id === String(args.room); });
        if (rm) { state.step = "walls"; state.roomTab = rm.id; }
      }
      if (args.circuit) {
        state.step = "outlets";
        state.mapMode = "unit";
        state.circuitFilter = String(args.circuit);
        state.selectedCircuit = String(args.circuit);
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
        state.circuitFilter = String(args.value);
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
        circuitFilter: state.circuitFilter,
        floorDown: state.floorDown,
        selectedCircuit: state.selectedCircuit,
        summary: "Whole-Unit Interactive Electrical Plan Rev R9 (14 New + 6 Open Spares, Option 2 Hybrid) · Step: " + state.step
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
    syncUrlStep();
    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "kitchen-electrical",
        room: "electrical",
        titleEn: "Whole-Unit Interactive Electrical Plan (Rev R9)",
        titleEs: "Plano Eléctrico Interactivo General (Rev R9)",
        getContext: function () { return window.U4PlanControl.getState().summary; }
      });
    }
    fetch("../../content/data/whole-unit-electrical-master-data.json").then(function (r) {
      return r.ok ? r.json() : null;
    }).then(function (master) {
      if (master && typeof master === "object") {
        window.U4_ELECTRICAL_MASTER = master;
        render();
      }
    }).catch(function () {});
    wireEvents();
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
