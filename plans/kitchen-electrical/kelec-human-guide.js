(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — KITCHEN ELECTRICAL END-TO-END UNFOLDED CIRCUIT-ROUTE GUIDE (Rev R9)
   * Every circuit run (#1–#9) is visible in its entirety from Dining Subpanel to end box:
   *   Step 1 (KE-01): Walk-In Overview, 7-Box Attic Spine & All 9 Complete Routes
   *   Step 2 (KE-02): Unfolded East + South L-Wall (126-1/4" + 147" @ SE 0") — #1, #4, #2, #5, #6
   *   Step 3 (KE-03): Dining Subpanel -> Attic JB-KIT-WEST -> West Tile Wall — #3, #7, #8
   *   Step 4 (KE-04): Dining Subpanel #9 -> North SW-ENTRY -> Attic JB-KIT-LIGHT -> 4 Light Loads
   *   Step 5 (KE-05): Visual Wago 221 / Riser Armor Reference & 12-Point Pre-Drywall Photo Gate
   * Hydrated live from U4PlanNav.loadPlanTruth("kitchen-electrical") (?live_refresh=1).
   * Zero crew names, zero shift dates, zero prices, zero retired panel codes.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_PROGRESS_KEY = "u4_ui_kelec_v3";

  var state = {
    lang: "en",
    step: "playbyplay",
    pbpIdx: 0,
    activeFocusId: "",
    checkedActions: {},
    floorDown: false,
    subfloorDeltaIn: 0.75,
    counterAff: 44,
    circuitFilter: "ALL",
    selectedDevice: "E1",
    showAllPbp: false,
    bilingualHuddle: false,
    liveRev: "2026-11-30-r9-endtoend",
    liveSource: "seed",
    coldBrief: null,
    cutaways: []
  };

  var TABS = [
    { id: "playbyplay", en: "Walk-In Routes (1–5)", es: "Rutas Paso a Paso (1–5)", ru: "Маршруты (1–5)" },
    { id: "walls", en: "Unfolded Wall Elevations", es: "Elevaciones Desplegadas", ru: "Развёртки стен" },
    { id: "circuits", en: "Cable Map (#1–#9)", es: "Mapa de Cables (#1–#9)", ru: "Трассы (#1–#9)" },
    { id: "parts", en: "Parts, Cuts & Holds", es: "Cortes, Piezas y Pausas", ru: "Нарезка и паузы" }
  ];

  var DEVICES = [
    {
      id: "E1", cir: 1, wall: "east", stationIn: 10.0, affIn: 44.0, counterDep: true, xIn: 147.0, yIn: 224.0,
      datumEn: "North of SE corner", datumEs: "al Norte de esquina SE", datumRu: "к северу от ЮВ угла",
      ringEn: "1/2\" drywall ring", ringEs: "anillo 1/2\" tablaroca", ringRu: "кольцо 1/2\" под ГКЛ",
      nameEn: "East Counter 1 — 20A Slim GFCI (LINE -> E2)",
      nameEs: "Cubierta Este 1 — GFCI 20A Delgado (LINE -> E2)",
      nameRu: "Восток 1 — УЗО 20А розетка (LINE -> E2)",
      noteEn: "Deep 1-gang 10\" N of SE; land #1 YELLOW 12/2 (~18 ft) on LINE pressure plates + 1× 221-413 gnd -> LOAD jumper to E2.",
      noteEs: "Caja profunda a 10\" N de SE; conecta #1 AMARILLO 12/2 (~18 pies) en placas LINE + 1× 221-413 tierra -> puente LOAD a E2.",
      noteRu: "Подрозетник в 10\" от ЮВ; ввод #1 ЖЁЛТЫЙ 12/2 (~18 фут) на LINE + 1× 221-413 земля -> шлейф LOAD к E2."
    },
    {
      id: "E2", cir: 1, wall: "east", stationIn: 45.0, affIn: 44.0, counterDep: true, xIn: 147.0, yIn: 189.0,
      datumEn: "North of SE corner", datumEs: "al Norte de esquina SE", datumRu: "к северу от ЮВ угла",
      ringEn: "1/2\" drywall ring", ringEs: "anillo 1/2\" tablaroca", ringRu: "кольцо 1/2\" под ГКЛ",
      nameEn: "East Counter 2 — 20A Plain TR Duplex (LOAD from E1)",
      nameEs: "Cubierta Este 2 — Contacto Doble TR (LOAD de E1)",
      nameRu: "Восток 2 — Двойная розетка TR (LOAD от E1)",
      noteEn: "Plain 20A TR duplex centered over 18\" drawer base (36\"–54\" N), fed by YELLOW 12/2 jumper from E1 LOAD via clockwise J-hook.",
      noteEs: "Contacto doble 20A TR sobre cajonera de 18\" (36\"–54\" N), alimentado desde E1 LOAD con gancho J horario.",
      noteRu: "Двойная розетка TR над тумбой 18\", шлейф ЖЁЛТЫЙ 12/2 от E1 LOAD."
    },
    {
      id: "REF-1", cir: 4, wall: "east", stationIn: 68.0, affIn: 15.0, counterDep: false, xIn: 147.0, yIn: 166.0,
      datumEn: "North of SE corner", datumEs: "al Norte de esquina SE", datumRu: "к северу от ЮВ угла",
      ringEn: "Recessed 1-gang box", ringEs: "caja empotrada 1 módulo", ringRu: "утопленная коробка",
      nameEn: "Haier Fridge — Recessed 15A TR Duplex or 20A Single 5-20R",
      nameEs: "Refrigerador Haier — Empotrado Doble 15A TR o Sencillo 20A",
      nameRu: "Холодильник Haier — Утопленная двойная 15А или 20А",
      noteEn: "Recessed box in 28\" Haier bay (54\"–82\" N); pull #4 YELLOW 12/2 (~16 ft) via 24\" AFF low bore (<53\" panel) to Dining Subpanel #4.",
      noteEs: "Caja empotrada en nicho Haier 28\" (54\"–82\" N); tiende #4 AMARILLO 12/2 (~16 pies) por banda baja 24\" AFF al Subtablero #4.",
      noteRu: "В нише холодильника 28\"; кабель ЖЁЛТЫЙ 12/2 (~16 фут) по нижней трассе 24\" AFF к щиту #4."
    },
    {
      id: "S1", cir: 2, wall: "south", stationIn: 24.0, affIn: 44.0, counterDep: true, xIn: 123.0, yIn: 234.0,
      datumEn: "West of SE corner", datumEs: "al Oeste de esquina SE", datumRu: "к западу от ЮВ угла",
      ringEn: "1/2\" drywall ring", ringEs: "anillo 1/2\" tablaroca", ringRu: "кольцо 1/2\" под ГКЛ",
      nameEn: "South Counter 1 — 20A Slim GFCI (LINE -> S2*)",
      nameEs: "Cubierta Sur 1 — GFCI 20A Delgado (LINE -> S2*)",
      nameRu: "Юг 1 — УЗО 20А розетка (LINE -> S2*)",
      noteEn: "Drop #2 YELLOW 12/2 (~30 ft) from Dining Subpanel -> Attic JB-KIT-SOUTH -> 24\" W vertical drop to S1 LINE + 1× 221-413 -> 30\" jumper to S2*.",
      noteEs: "Baja #2 AMARILLO 12/2 (~30 pies) de Subtablero -> Ático JB-KIT-SOUTH -> 24\" O a S1 LINE + 1× 221-413 -> puente 30\" a S2*.",
      noteRu: "Спуск #2 ЖЁЛТЫЙ 12/2 из JB-KIT-SOUTH на 24\" в S1 LINE + 1× 221-413 -> шлейф к S2*."
    },
    {
      id: "S2", cir: 2, wall: "south", stationIn: 62.0, affIn: 44.0, counterDep: true, xIn: 85.0, yIn: 234.0, hold: true,
      datumEn: "West of SE corner (verify window CL)", datumEs: "al Oeste de SE (verificar eje ventana)", datumRu: "от ЮВ угла (сверить ось окна)",
      ringEn: "1/2\" drywall ring", ringEs: "anillo 1/2\" tablaroca", ringRu: "кольцо 1/2\" под ГКЛ",
      nameEn: "South Counter 2* — Plain TR Duplex (LOAD from S1)",
      nameEs: "Cubierta Sur 2* — Contacto Doble TR (LOAD de S1)",
      nameRu: "Юг 2* — Двойная розетка TR (LOAD от S1)",
      noteEn: "Confirm 87\" vs 90\" window centerline first; fed by 30\" AFF jumper from S1 LOAD via clockwise J-hook (0 window king/jack stud bores).",
      noteEs: "Confirma eje 87\" vs 90\" de ventana antes de fijar; puente 30\" desde S1 LOAD con gancho J (0 barrenos en postes de ventana).",
      noteRu: "Сверьте ось окна 87\"/90\" до крепежа; шлейф от S1 LOAD под винт (0 сверлений стоек окна)."
    },
    {
      id: "DW-L", cir: 5, wall: "south", stationIn: 76.0, affIn: 14.0, counterDep: false, xIn: 71.0, yIn: 234.0, hold: true,
      datumEn: "West of SE corner (dry side of 30\" sink base)", datumEs: "al Oeste de SE (lado seco base tarja 30\")", datumRu: "от ЮВ угла (сухая сторона мойки 30\")",
      ringEn: "Deep 2-gang LEFT yoke (1/2\" ring)", ringEs: "caja doble profunda IZQ (anillo 1/2\")", ringRu: "двойная коробка ЛЕВ",
      nameEn: "Under-Sink LEFT — #5 Dishwasher 20A Slim GFCI (YELLOW 12/2)",
      nameEs: "Bajo Tarja IZQ — #5 Lavavajillas GFCI 20A (AMARILLO 12/2)",
      nameRu: "Под мойкой ЛЕВ — #5 Посудомойка УЗО 20А (ЖЁЛТЫЙ 12/2)",
      noteEn: "Dry side of 30\" sink base (48\"–72\" DW bay empty); drop #5 YELLOW 12/2 from JB-KIT-SOUTH onto LEFT GFCI LINE clamps (LOAD taped; sep. neutral).",
      noteEs: "Lado seco de tarja 30\" (48\"–72\" vacío); baja #5 AMARILLO 12/2 desde JB-KIT-SOUTH a LINE IZQ (LOAD encintado; neutro separado).",
      noteRu: "Сухая сторона мойки 30\"; спуск #5 ЖЁЛТЫЙ 12/2 из JB-KIT-SOUTH на LINE ЛЕВ (отдельный ноль)."
    },
    {
      id: "GD-R", cir: 6, wall: "south", stationIn: 76.0, affIn: 14.0, counterDep: false, xIn: 71.0, yIn: 234.0, hold: true,
      datumEn: "West of SE corner (same deep 2-gang)", datumEs: "al Oeste de SE (misma caja doble)", datumRu: "от ЮВ угла (та же двойная коробка)",
      ringEn: "Deep 2-gang RIGHT yoke (1/2\" ring)", ringEs: "caja doble profunda DER (anillo 1/2\")", ringRu: "двойная коробка ПРАВ",
      nameEn: "Under-Sink RIGHT — #6 Disposal 15A Slim GFCI (WHITE 14/2)",
      nameEs: "Bajo Tarja DER — #6 Triturador GFCI 15A (BLANCO 14/2)",
      nameRu: "Под мойкой ПРАВ — #6 Измельчитель УЗО 15А (БЕЛЫЙ 14/2)",
      noteEn: "Drop #6 WHITE 14/2 from JB-KIT-SOUTH onto RIGHT 15A Slim GFCI LINE clamps (LOAD taped; separate neutral) + 1× 221-415 shared ground.",
      noteEs: "Baja #6 BLANCO 14/2 desde JB-KIT-SOUTH a LINE DER (LOAD encintado; neutro separado) + 1× 221-415 tierra compartida.",
      noteRu: "Спуск #6 БЕЛЫЙ 14/2 из JB-KIT-SOUTH на LINE ПРАВ (отдельный ноль) + 1× 221-415 земли."
    },
    {
      id: "GD-AIR", cir: 6, wall: "south", stationIn: 90.0, affIn: 36.0, counterDep: false, xIn: 57.0, yIn: 234.0, hold: true,
      datumEn: "West of SE corner (sink deck)", datumEs: "al Oeste de SE (cubierta tarja)", datumRu: "от ЮВ угла (столешница мойки)",
      ringEn: "Clear air tube (zero 120V)", ringEs: "tubo de aire (cero 120V)", ringRu: "воздушная трубка (без 120В)",
      nameEn: "Sink-Deck Air Button — Pneumatic Tube to #6 (Zero 120V)",
      nameEs: "Botón de Aire en Tarja — Tubo Neumático a #6 (Cero 120V)",
      nameRu: "Пневмокнопка мойки — Трубка к #6 (без 120В)",
      noteEn: "Clear pneumatic air tube from under-sink disposal module up to sink deck; zero 120V wire at counter.",
      noteEs: "Manguera transparente de aire desde bajo tarja hasta la cubierta; cero cables de 120V arriba.",
      noteRu: "Прозрачная воздушная трубка от модуля под мойкой к отверстию столешницы."
    },
    {
      id: "W1", cir: 3, wall: "west", stationIn: 9.0, affIn: 44.0, counterDep: true, xIn: 31.5, yIn: 165.0,
      datumEn: "North of SW step corner", datumEs: "al Norte del escalón SO", datumRu: "к северу от ЮЗ уступа",
      ringEn: "4\"×4\" metal + ~1\" tile mud ring", ringEs: "caja 4\"×4\" + anillo ~1\" azulejo", ringRu: "коробка 4\"×4\" + кольцо ~1\"",
      nameEn: "West Counter 1 — 20A Slim GFCI (LINE -> W2 · ~1\" Tile Ring)",
      nameEs: "Cubierta Oeste 1 — GFCI 20A Delgado (LINE -> W2 · Anillo ~1\")",
      nameRu: "Запад 1 — УЗО 20А розетка (LINE -> W2 · Кольцо ~1\")",
      noteEn: "4\"×4\" metal box + ~1\" tile ring + #10-32 bond; drop #3 YELLOW 12/2 (~44 ft) from JB-KIT-WEST to LINE->LOAD clamps + 1× 221-415 gnd.",
      noteEs: "Caja metálica 4\"×4\" + anillo ~1\" + tornillo #10-32; baja #3 AMARILLO 12/2 (~44 pies) de JB-KIT-WEST a LINE->LOAD + 1× 221-415 tierra.",
      noteRu: "Металлическая 4\"×4\" с кольцом ~1\" и винтом #10-32; спуск #3 ЖЁЛТЫЙ 12/2 из JB-KIT-WEST на LINE->LOAD + 1× 221-415."
    },
    {
      id: "W2", cir: 3, wall: "west", stationIn: 57.0, affIn: 44.0, counterDep: true, xIn: 31.5, yIn: 117.0,
      datumEn: "North of SW step corner", datumEs: "al Norte del escalón SO", datumRu: "к северу от ЮЗ уступа",
      ringEn: "4\"×4\" metal + ~1\" tile mud ring", ringEs: "caja 4\"×4\" + anillo ~1\" azulejo", ringRu: "коробка 4\"×4\" + кольцо ~1\"",
      nameEn: "West Counter 2 — Plain TR Duplex (LOAD from W1 · ~1\" Tile Ring)",
      nameEs: "Cubierta Oeste 2 — Contacto Doble TR (LOAD de W1 · Anillo ~1\")",
      nameRu: "Запад 2 — Двойная розетка TR (LOAD от W1 · Кольцо ~1\")",
      noteEn: "4\"×4\" metal box + ~1\" tile ring + #10-32 pigtail; fed by 50\" AFF jumper from W1 LOAD -> clockwise J-hook + 1× 221-413 ground.",
      noteEs: "Caja metálica 4\"×4\" + anillo ~1\" + cola #10-32; puente LOAD por banda 50\" -> gancho J + 1× 221-413 tierra.",
      noteRu: "Металлическая 4\"×4\" с кольцом ~1\"; шлейф LOAD на 50\" + 1× 221-413 земли."
    },
    {
      id: "RG-1", cir: 7, wall: "west", stationIn: 33.0, affIn: 3.0, counterDep: false, xIn: 31.5, yIn: 141.0,
      datumEn: "North of SW step corner", datumEs: "al Norte del escalón SO", datumRu: "к северу от ЮЗ уступа",
      ringEn: "Recessed 1-gang low pocket", ringEs: "caja empotrada baja", ringRu: "нижняя утопленная коробка",
      nameEn: "Viking Range Igniter — 15A Recessed Outlet (WHITE 14/2)",
      nameEs: "Encendido Viking — Contacto Empotrado 15A (BLANCO 14/2)",
      nameRu: "Поджиг плиты Viking — Утопленная розетка 15А (БЕЛЫЙ 14/2)",
      noteEn: "3\" AFF inside 4-3/8\" H Viking 1\" P30TII pocket beside <=2\" gas valve; drop #7 WHITE 14/2 (~38 ft) from JB-KIT-WEST (BRN115A1CS or Viking p.4 BRN115AFCS + deadfront GFCI).",
      noteEs: "3\" AFF en hueco Viking P30TII de 4-3/8\" junto a llave gas <=2\"; baja #7 BLANCO 14/2 (~38 pies) de JB-KIT-WEST (BRN115A1CS o BRN115AFCS + GFCI ciego).",
      noteRu: "На 3\" AFF в нише Viking P30TII рядом с газовым краном <=2\"; спуск #7 БЕЛЫЙ 14/2 из JB-KIT-WEST."
    },
    {
      id: "HD-1", cir: 8, wall: "west", stationIn: 35.25, affIn: 84.5, counterDep: false, xIn: 31.5, yIn: 138.75,
      datumEn: "North of SW step (33\" ± 2-1/4\")", datumEs: "al Norte de SO (33\" ± 2-1/4\")", datumRu: "от ЮЗ уступа (33\" ± 2-1/4\")",
      ringEn: "Flush 1-gang 2\"×3\" (~1\" tile proud)", ringEs: "caja 1 módulo 2\"×3\" (~1\" salida)", ringRu: "коробка 2\"×3\" (~1\" выступ)",
      nameEn: "Zephyr Savona Hood — Flush 1-Gang 2\"×3\" @ 84-1/2\" (WHITE 14/2)",
      nameEs: "Campana Zephyr Savona — Caja 2\"×3\" a 84-1/2\" (BLANCO 14/2)",
      nameRu: "Вытяжка Zephyr Savona — Коробка 2\"×3\" на 84-1/2\" (БЕЛЫЙ 14/2)",
      noteEn: "Flush 2\"×3\" box ~1\" proud inside 8-5/8\" shroud clear of 28\"–38\" 6\" duct; drop #8 WHITE 14/2 (~34 ft) from JB-KIT-WEST + BRLWCS lock-off.",
      noteEs: "Caja 2\"×3\" ~1\" en chimenea 8-5/8\" libre del ducto 6\"; baja #8 BLANCO 14/2 (~34 pies) de JB-KIT-WEST + seguro BRLWCS.",
      noteRu: "Коробка 2\"×3\" ~1\" в коробе 8-5/8\"; спуск #8 БЕЛЫЙ 14/2 из JB-KIT-WEST + блокиратор BRLWCS."
    },
    {
      id: "SW-ENTRY", cir: 9, wall: "north", stationIn: 6.0, affIn: 48.0, counterDep: false, xIn: 141.0, yIn: 108.0,
      datumEn: "West of NE Hallway corner", datumEs: "al Oeste de esquina NE", datumRu: "к западу от СВ угла",
      ringEn: "Extra-deep >=54 cu in 3-gang (1/2\" ring)", ringEs: "caja triple >=54 plg³ (anillo 1/2\")", ringRu: "тройная коробка >=54 дюйм³ (1/2\")",
      nameEn: "Entry 3-Switch — Ceiling | Sink Pendants | Under-Cab LED (WHITE 14/2)",
      nameEs: "Apagador Triple Entrada — Techo | Colgantes | LED Gabinete (BLANCO 14/2)",
      nameRu: "Тройной выключатель у входа — Свет | Подвесы | LED (БЕЛЫЙ 14/2)",
      noteEn: "6\" W of NE; #9 WHITE 14/2 (~62 ft; 0 ft 14/3 on #9; #12 JB-SMOKE-LT uses 14/3) -> 1× 415 Hot, 3× 412 Sw, 1× 415 N, 2× 415 + 6\" jumper (7 gnds) -> JB-KIT-LIGHT.",
      noteEs: "6\" O de NE; #9 BLANCO 14/2 (~62 pies; 0 pies 14/3 en #9; #12 JB-SMOKE-LT lleva 14/3) -> 1× 415 Fase, 3× 412 Sw, 1× 415 N, 2× 415 + puente 6\" -> JB-KIT-LIGHT.",
      noteRu: "В 6\" от СВ; #9 БЕЛЫЙ 14/2 (~62 фут) -> 1× 415 фаза, 3× 412 выходы, 1× 415 ноль, 2× 415 + перемычка 6\" -> JB-KIT-LIGHT."
    }
  ];

  var CIRCUITS = [
    { num: 1, code: "SA-A", amps: "20A", wire: "12/2 NM-B Yellow", cutFt: 18, breaker: "Eaton BRN120AFCS (20A AFCI)", gfci: "E1=20A Slim GFCI Pressure-Plate LINE->LOAD + 1× 221-413 gnd -> E2=20A TR J-Hook", route: "Dining Subpanel -> East 48\" AFF bore (<53\" tub) -> E1 -> E2", color: "#1d4ed8", boxes: ["E1", "E2"], tagEn: "#1 EAST COUNTER — 12/2 YELLOW (20A)", nameEn: "East Counter", nameEs: "Cubierta Este", nameRu: "Столешница Восток", waypointsIn: [[147, 213.75], [143.5, 213.75], [143.5, 224], [143.5, 189]] },
    { num: 2, code: "SA-B", amps: "20A", wire: "12/2 NM-B Yellow", cutFt: 30, breaker: "Eaton BRN120AFCS (20A AFCI)", gfci: "S1=20A Slim GFCI LINE->LOAD + 1× 221-413 gnd -> S2*=20A TR J-Hook", route: "Dining Subpanel -> 77\"–121.5\" armored East riser -> Attic JB-KIT-SOUTH -> 24\" W drop to S1 -> 30\" jumper to S2*", color: "#2563eb", boxes: ["S1", "S2"], tagEn: "#2 SOUTH COUNTER — 12/2 YELLOW (20A)", nameEn: "South Counter", nameEs: "Cubierta Sur", nameRu: "Столешница Юг", waypointsIn: [[147, 213.75], [147, 218], [95, 218], [123, 218], [123, 234], [85, 234]] },
    { num: 3, code: "SA-C", amps: "20A", wire: "12/2 NM-B Yellow", cutFt: 44, breaker: "Eaton BRN120AFCS (20A AFCI)", gfci: "W1=20A Slim GFCI LINE->LOAD + 1× 221-415 gnd -> W2=20A TR + 1× 221-413 gnd", route: "Dining Subpanel -> East riser -> Attic JB-KIT-WEST -> 9\" N drop to W1 -> 50\" AFF jumper to W2", color: "#3b82f6", boxes: ["W1", "W2"], tagEn: "#3 WEST COUNTER — 12/2 YELLOW (20A)", nameEn: "West Range Counter", nameEs: "Cubierta Oeste", nameRu: "Столешница Запад", waypointsIn: [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, 165], [31.5, 117]] },
    { num: 4, code: "REF", amps: "20A", wire: "12/2 NM-B Yellow", cutFt: 16, breaker: "Eaton BRN120A1CS (20A Dual-Function)", gfci: "At Dining Subpanel breaker · REF-1=15A TR Duplex or 20A 5-20R (0 Wagos)", route: "Dining Subpanel -> East 24\" AFF low bore (<53\" tub) -> REF-1", color: "#b45309", boxes: ["REF-1"], tagEn: "#4 HAIER FRIDGE — 12/2 YELLOW (20A)", nameEn: "Haier Refrigerator", nameEs: "Refrigerador Haier", nameRu: "Холодильник Haier", waypointsIn: [[147, 213.75], [141, 213.75], [141, 166]] },
    { num: 5, code: "DW", amps: "20A", wire: "12/2 NM-B Yellow", cutFt: 28, breaker: "Eaton BRN120AFCS (20A AFCI)", gfci: "DW-L=20A Slim GFCI LINE-only (LOAD taped, sep. neutral) + 1× 221-415 shared gnd", route: "Dining Subpanel -> East riser -> Attic JB-KIT-SOUTH -> 76\"* W drop to DW-L left yoke (48\"–72\" DW empty)", color: "#d97706", boxes: ["DW-L"], tagEn: "#5 DW — 12/2 YELLOW (20A)", nameEn: "24\" Dishwasher", nameEs: "Lavavajillas 24\"", nameRu: "Посудомойка 24\"", waypointsIn: [[147, 213.75], [147, 218], [95, 218], [71, 218], [71, 234]] },
    { num: 6, code: "GD", amps: "15A", wire: "14/2 NM-B White", cutFt: 28, breaker: "Eaton BRN115AFCS (15A AFCI)", gfci: "GD-R=15A Slim GFCI LINE-only (LOAD taped, sep. neutral) + air tube", route: "Dining Subpanel -> East riser -> Attic JB-KIT-SOUTH -> 76\"* W drop to GD-R right yoke + air tube to 90\"*", color: "#ea580c", boxes: ["GD-R", "GD-AIR"], tagEn: "#6 DISPOSAL — 14/2 WHITE (15A)", nameEn: "Garbage Disposal", nameEs: "Triturador Tarja", nameRu: "Измельчитель", waypointsIn: [[147, 213.75], [147, 218], [95, 218], [71, 218], [71, 234]] },
    { num: 7, code: "RG", amps: "15A", wire: "14/2 NM-B White", cutFt: 38, breaker: "BRN115A1CS (or Viking p.4 BRN115AFCS + Deadfront GFCI)", gfci: "RG-1=15A Recessed J-Hook @ 3\" AFF inside 4-3/8\" H P30TII pocket", route: "Dining Subpanel -> East riser -> Attic JB-KIT-WEST -> 24\" N drop clear of 28\"–38\" 6\" duct -> RG-1", color: "#9333ea", boxes: ["RG-1"], tagEn: "#7 VIKING IGNITER — 14/2 WHITE (15A)", nameEn: "Viking Gas Igniter", nameEs: "Encendido Viking", nameRu: "Поджиг Viking", waypointsIn: [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, 141]] },
    { num: 8, code: "HD", amps: "15A", wire: "14/2 NM-B White", cutFt: 34, breaker: "Eaton BRN115AFCS + BRLWCS Lock-Off", gfci: "Direct hardwire whip: 2× Wago 221-412 + 1× 221-413 gnd (@ 84-1/2\" AFF)", route: "Dining Subpanel -> East riser -> Attic JB-KIT-WEST -> 35-1/4\" N drop into 2\"×3\" ~1\" proud HD-1", color: "#be123c", boxes: ["HD-1"], tagEn: "#8 ZEPHYR HOOD — 14/2 WHITE (15A)", nameEn: "Zephyr Range Hood", nameEs: "Campana Zephyr", nameRu: "Вытяжка Zephyr", waypointsIn: [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, 138.75]] },
    { num: 9, code: "LT", amps: "15A", wire: "14/2 NM-B White", cutFt: 62, breaker: "Eaton BRN115AFCS (15A AFCI)", gfci: "SW-ENTRY (>=54ci) -> JB-KIT-LIGHT (paired per-leg neutral Wagos: 2× 413 PEND 1->2, 2–4× 412 L1/E-U2 1->1)", route: "Dining Subpanel #9 -> North SW-ENTRY (6\" W of NE) -> Attic JB-KIT-LIGHT -> L1-MAIN, PEND-1/2, E-U2 (36\"–48\" N)", color: "#0f766e", boxes: ["SW-ENTRY"], tagEn: "#9 LIGHTS — 14/2 WHITE (15A)", nameEn: "Kitchen Lights & Pendants", nameEs: "Luces y Colgantes", nameRu: "Свет и подвесы", waypointsIn: [[147, 213.75], [147, 108], [141, 108], [141, 135], [115, 135], [89, 135], [89, 159], [89, 219], [72, 219], [48, 219]] }
  ];

  function devById(id) {
    for (var i = 0; i < DEVICES.length; i++) {
      if (DEVICES[i].id === id) return DEVICES[i];
    }
    return DEVICES[0];
  }

  function cirByNum(num) {
    for (var i = 0; i < CIRCUITS.length; i++) {
      if (CIRCUITS[i].num === num) return CIRCUITS[i];
    }
    return CIRCUITS[0];
  }

  function recomputeDeviceFloorCoords(d) {
    var st = Number(d.stationIn);
    if (!isFinite(st)) return;
    if (d.wall === "east") {
      d.xIn = 147.0;
      d.yIn = 234.0 - st;
    } else if (d.wall === "south") {
      d.xIn = 147.0 - st;
      d.yIn = 234.0;
    } else if (d.wall === "west") {
      d.xIn = 31.5;
      d.yIn = 174.0 - st;
    } else if (d.wall === "north") {
      d.xIn = 147.0 - st;
      d.yIn = 108.0;
    }
  }

  function applyLiveData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");

    if (data.cold_start_playbook && typeof data.cold_start_playbook === "object") {
      var pb = data.cold_start_playbook;
      if (typeof pb.subfloor_delta_in === "number" && isFinite(pb.subfloor_delta_in)) {
        state.subfloorDeltaIn = pb.subfloor_delta_in;
      }
      if (pb.cold_start_brief) state.coldBrief = pb.cold_start_brief;
    }

    var opts = data.interactive_option_toggles;
    if (opts && typeof opts === "object") {
      if (opts.subfloor_allowance_in && typeof opts.subfloor_allowance_in.default_t_in === "number") {
        state.subfloorDeltaIn = opts.subfloor_allowance_in.default_t_in;
      }
      if (typeof opts.provisional_t_in === "number") {
        state.subfloorDeltaIn = opts.provisional_t_in;
      }
    }

    if (Array.isArray(data.collision_cutaways)) {
      state.cutaways = data.collision_cutaways;
    }

    var rawList = Array.isArray(data.kitchen_devices)
      ? data.kitchen_devices
      : (Array.isArray(data.devices) ? data.devices : []);

    rawList.forEach(function (rd) {
      if (!rd || !rd.id) return;
      var targetIds = [rd.id];
      if (rd.id === "DW-GD") targetIds = ["DW-L", "GD-R"];
      else if (rd.id === "GD-AIR-OR-SW") targetIds = ["GD-AIR"];

      targetIds.forEach(function (tid) {
        var dev = null;
        for (var i = 0; i < DEVICES.length; i++) {
          if (DEVICES[i].id === tid) { dev = DEVICES[i]; break; }
        }
        if (!dev) return;
        if (rd.station_in != null && isFinite(Number(rd.station_in))) dev.stationIn = Number(rd.station_in);
        if (rd.aff_in != null && isFinite(Number(rd.aff_in))) dev.affIn = Number(rd.aff_in);
        if (rd.x_in != null && isFinite(Number(rd.x_in)) && rd.y_in != null && isFinite(Number(rd.y_in))) {
          dev.xIn = Number(rd.x_in);
          dev.yIn = Number(rd.y_in);
        } else {
          recomputeDeviceFloorCoords(dev);
        }
      });
    });

    if (Array.isArray(data.circuit_pull_cut_tag_schedule)) {
      data.circuit_pull_cut_tag_schedule.forEach(function (row) {
        var c = cirByNum(Number(row.sp));
        if (!c || c.num !== Number(row.sp)) return;
        if (row.wire_gauge_color) c.wire = String(row.wire_gauge_color);
        if (row.est_cut_length_ft != null && isFinite(Number(row.est_cut_length_ft))) c.cutFt = Number(row.est_cut_length_ft);
        if (row.breaker_sku) c.breaker = String(row.breaker_sku);
        if (row.yoke_termination) c.gfci = String(row.yoke_termination);
        if (row.sharpie_tag_en) c.tagEn = String(row.sharpie_tag_en);
      });
    }

    if (Array.isArray(data.accessible_attic_jboxes)) {
      state.atticJboxes = data.accessible_attic_jboxes;
    }

    var e1 = devById("E1"), e2 = devById("E2"), ref1 = devById("REF-1");
    var s1 = devById("S1"), s2 = devById("S2"), dwl = devById("DW-L");
    var w1 = devById("W1"), w2 = devById("W2"), rg1 = devById("RG-1"), hd1 = devById("HD-1"), swE = devById("SW-ENTRY");
    cirByNum(1).waypointsIn = [[147, 213.75], [143.5, 213.75], [143.5, e1.yIn], [143.5, e2.yIn]];
    cirByNum(2).waypointsIn = [[147, 213.75], [147, 218], [95, 218], [s1.xIn, 218], [s1.xIn, s1.yIn], [s2.xIn, s2.yIn]];
    cirByNum(3).waypointsIn = [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, w1.yIn], [31.5, w2.yIn]];
    cirByNum(4).waypointsIn = [[147, 213.75], [141, 213.75], [141, ref1.yIn]];
    cirByNum(5).waypointsIn = [[147, 213.75], [147, 218], [95, 218], [dwl.xIn, 218], [dwl.xIn, dwl.yIn]];
    cirByNum(6).waypointsIn = [[147, 213.75], [147, 218], [95, 218], [dwl.xIn, 218], [dwl.xIn, dwl.yIn]];
    cirByNum(7).waypointsIn = [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, rg1.yIn]];
    cirByNum(8).waypointsIn = [[147, 213.75], [147, 145], [60, 145], [31.5, 145], [31.5, hd1.yIn]];
    cirByNum(9).waypointsIn = [[147, 213.75], [147, swE.yIn], [swE.xIn, swE.yIn], [swE.xIn, 135], [115, 135], [89, 135], [89, 159], [89, 219], [72, 219], [48, 219]];

    render();
    return true;
  }

  function saveUiProgress() {
    try {
      window.localStorage.setItem(UI_PROGRESS_KEY, JSON.stringify({
        step: state.step,
        pbpIdx: state.pbpIdx,
        checkedActions: state.checkedActions
      }));
    } catch (_) {}
  }

  function loadUiProgress() {
    try {
      var raw = window.localStorage.getItem(UI_PROGRESS_KEY);
      if (!raw) return;
      var parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object") {
        if (parsed.step && mapStepAlias(parsed.step)) state.step = mapStepAlias(parsed.step);
        if (typeof parsed.pbpIdx === "number" && parsed.pbpIdx >= 0 && parsed.pbpIdx <= 4) state.pbpIdx = parsed.pbpIdx;
        if (parsed.checkedActions && typeof parsed.checkedActions === "object") state.checkedActions = parsed.checkedActions;
      }
    } catch (_) {}
  }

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
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function bi(en, es, ru) {
    if (state.bilingualHuddle) {
      return esc(en) + '<div style="margin-top:4px;padding-top:4px;border-top:1px dashed rgba(100,116,139,0.28);color:#0f766e;font-size:0.93em;"><strong>ES:</strong> ' + esc(es || en) + '</div>';
    }
    return esc(t(en, es, ru));
  }

  function fmtIn(val) {
    var n = Number(val);
    var whole = Math.floor(n);
    var rem = Math.round((n - whole) * 16);
    if (rem === 16) { whole += 1; rem = 0; }
    if (rem === 0) return whole + '"';
    var g = function (a, b) { return b ? g(b, a % b) : a; };
    var d = g(rem, 16);
    var frac = (rem / d) + "/" + (16 / d);
    return (whole > 0 ? whole + "-" + frac : frac) + '"';
  }

  function effAff(dev) {
    return dev.counterDep ? state.counterAff : dev.affIn;
  }

  function tapeH(affVal) {
    if (state.floorDown) return fmtIn(affVal) + " AFF";
    return fmtIn(affVal + state.subfloorDeltaIn) + t(" off bare wood (", " desde subpiso (", " от чернового пола (") + fmtIn(affVal) + " AFF)";
  }

  function shortTapeH(affVal) {
    return state.floorDown ? fmtIn(affVal) + " AFF" : fmtIn(affVal + state.subfloorDeltaIn) + t(" subfloor", " subpiso", " чернового пола");
  }

  /* ── 5 END-TO-END UNFOLDED CIRCUIT-ROUTE STEPS (KE-01 .. KE-05) ── */
  function getPlayByPlaySteps() {
    var cH = shortTapeH(state.counterAff);
    var e1 = devById("E1"), e2 = devById("E2"), ref1 = devById("REF-1");
    var s1 = devById("S1"), s2 = devById("S2"), dwl = devById("DW-L"), gdAir = devById("GD-AIR");
    var w1 = devById("W1"), w2 = devById("W2"), rg1 = devById("RG-1"), hd1 = devById("HD-1");
    var swE = devById("SW-ENTRY");
    var c1 = cirByNum(1), c2 = cirByNum(2), c3 = cirByNum(3), c4 = cirByNum(4);
    var c5 = cirByNum(5), c6 = cirByNum(6), c7 = cirByNum(7), c8 = cirByNum(8), c9 = cirByNum(9);

    return [
      {
        id: "ke01-overview",
        num: 1,
        pillEn: "1. Overview",
        pillEs: "1. Resumen",
        pillRu: "1. Обзор",
        badgeEn: "Step 1 of 5 · Kitchen Wire Overview",
        badgeEs: "Paso 1 de 5 · Resumen de Cables en Cocina",
        badgeRu: "Шаг 1 из 5 · Обзор кабелей кухни",
        titleEn: "Stage Wire Rolls, Protect Subpanel Riser & Walk All 9 Paths",
        titleEs: "Prepara Cables, Protege Subida Este y Revisa las 9 Rutas",
        titleRu: "Подготовьте кабель, защитите стояк и проверьте 9 трасс",
        svgMode: "ke01-overview",
        whereEn: "Stand at SE corner (Tape 0\").",
        whereEs: "Entra por el pasillo y párate en esquina SE (Cinta 0\").",
        whereRu: "Войдите из коридора и встаньте у ЮВ угла — зацепите рулетку 0\" здесь.",
        grabWireCards: true,
        grabRows: [
          {
            key: t("3 Kitchen Attic Boxes", "3 Cajas en Ático", "3 коробки чердака"),
            val: t("West, South & Lights (4-11/16\" metal + Wago 221, 1-1/2\" below roof)", "Oeste, Sur y Luces (metálicas 4-11/16\" + palancas Wago 221, 1-1/2\" bajo techo)", "Запад, Юг и Свет (4-11/16\" металл + клеммы Wago 221, 1-1/2\" ниже кровли)"),
            tag: t("3 boxes", "3 cajas", "3 шт.")
          },
          {
            key: t("1×2 Cable Guard Strips", "Listones 1×2 en Ático", "Бруски 1×2 на чердаке"),
            val: t("Untreated 1×2 furring lumber alongside cables (at least cable height, zero roof screws)", "Listones 1×2 sin tratar junto a cables en ático (altura igual o mayor al cable, cero tornillos al techo)", "Рейки 1×2 вдоль кабелей чердака (не ниже кабеля, без саморезов в кровлю)"),
            tag: t("1×2 wood", "madera 1×2", "рейка 1×2")
          }
        ],
        actions: [
          {
            id: "1a", focus: "NOSCREW",
            en: "Mark East 13\"–27-1/2\" (" + shortTapeH(53) + " to ceiling) NO SCREWS and cover with 1/16\" steel plates.",
            es: "Marcar Muro Este 13\"–27-1/2\" desde SE (" + shortTapeH(53) + " al techo) SIN TORNILLOS y proteger con placas 1/16\".",
            ru: "Отметьте на Востоке 13\"–27-1/2\" (" + shortTapeH(53) + " до потолка) БЕЗ САМОРЕЗОВ и закройте пластинами 1/16\"."
          },
          {
            id: "1b", focus: "DWZONE",
            en: "Mark South 48\"–72\" from SE as the 24\" Dishwasher bay (zero outlets) and set counter laser at " + cH + ".",
            es: "Marcar Muro Sur 48\"–72\" desde SE como hueco de Lavavajillas 24\" (cero cajas) y trazar láser a " + cH + ".",
            ru: "Отметьте на Юге 48\"–72\" под посудомойку 24\" (без розеток) и выставьте лазер на " + cH + "."
          },
          {
            id: "1c", focus: "CHALK",
            en: "Install 3 Kitchen attic metal boxes, 1×2 wood cable guard strips on joists, and 1/2\" or 1\" rings.",
            es: "Instalar 3 cajas metálicas en ático, listones de madera 1×2 sobre vigas y anillos de 1/2\" o 1\".",
            ru: "Установите 3 коробки чердака, защитные бруски 1×2 по балкам и кольца 1/2\" или 1\"."
          }
        ],
        guardEn: "Armor East riser behind upper rail (80\"–86\") with 1/16\" steel plates and screw 1×2 guards into joists only (zero roof screws).",
        guardEs: "Protege la subida Este (80\"–86\") con placas 1/16\" y fija listones 1×2 solo a vigas (cero tornillos al techo).",
        guardRu: "Кабели идут за рейкой верхнего шкафа Востока (80\"–86\") — закройте стойки пластинами 1/16\" и не крутите саморезы в кровлю.",
        checkEn: "Riser taped, 24\" DW bay clear, laser at " + cH + ", and 1×2 guards ready.",
        checkEs: "Subida marcada, hueco lavavajillas libre, láser a " + cH + " y listones 1×2 listos.",
        checkRu: "Запретная зона размечена, ниша ПММ свободна, лазер выставлен, коробки готовы."
      },
      {
        id: "ke02-east-south",
        num: 2,
        pillEn: "2. East + South",
        pillEs: "2. Este + Sur",
        pillRu: "2. Восток + Юг",
        badgeEn: "Step 2 of 5 · East & South Walls (#1, #4, #2, #5, #6)",
        badgeEs: "Paso 2 de 5 · Muros Este y Sur (#1, #4, #2, #5, #6)",
        badgeRu: "Шаг 2 из 5 · Стены Восток и Юг (#1, #4, #2, #5, #6)",
        titleEn: "Wire East Counter & Fridge (#1, #4) and South Counter & Sink (#2, #5, #6)",
        titleEs: "Cablea Este Cubierta y Refri (#1, #4) y Sur Cubierta y Tarja (#2, #5, #6)",
        titleRu: "Разведите Восток (#1, #4) и Юг столешница и мойка (#2, #5, #6)",
        svgMode: "ke02-east-south",
        photoAsset: "./assets/south-sink-wall.jpg",
        photoCapEn: "South Sink Wall open-stud photo (SE 0\" corner on left)",
        photoCapEs: "Foto real del Muro Sur abierto (esquina SE 0\" a la izquierda)",
        whereEn: "Stand at the SE corner (Tape 0\"): measure Left (North) along East Wall and Right (West) along South Wall.",
        whereEs: "Párate en la esquina SE (Cinta 0\"): mide a la Izquierda (Norte) en Este y a la Derecha (Oeste) en Sur.",
        whereRu: "Встаньте у ЮВ угла (0\"): влево на Север по Востоку и вправо на Запад по Югу.",
        grabRows: [
          {
            key: t("#1 East Counter (YELLOW 12/2)", "#1 Cubierta Este (AMARILLO 12/2)", "#1 Восток (ЖЁЛТЫЙ 12/2)"),
            val: t("48\" bore to E1 Slim GFCI (LINE), then LOAD jumper to E2", "Barreno a 48\" hacia E1 GFCI (LINE) y puente LOAD a E2", "Проходка 48\" к E1 УЗО (LINE) и шлейф LOAD к E2"),
            tag: c1.cutFt + " ft"
          },
          {
            key: t("#4 Fridge (YELLOW 12/2)", "#4 Refrigerador (AMARILLO 12/2)", "#4 Холодильник (ЖЁЛТЫЙ 12/2)"),
            val: t("Low 24\" bore below Subpanel to recessed box REF-1", "Barreno bajo a 24\" hacia caja empotrada REF-1", "Нижняя проходка 24\" к утопленной коробке REF-1"),
            tag: c4.cutFt + " ft"
          },
          {
            key: t("#2 South Counter (YELLOW 12/2)", "#2 Cubierta Sur (AMARILLO 12/2)", "#2 Юг (ЖЁЛТЫЙ 12/2)"),
            val: t("Via South attic box down at 24\" W to S1 GFCI, jumper to S2*", "Por caja Sur de ático baja en 24\" O a S1 GFCI y puente a S2*", "Через южную коробку спуск на 24\" к S1 и шлейф к S2*"),
            tag: c2.cutFt + " ft"
          },
          {
            key: t("#5 & #6 Under-Sink 2-Gang", "#5 y #6 Caja Doble Bajo Tarja", "#5 и #6 Двойная под мойкой"),
            val: t("Left: #5 DW YELLOW 12/2 · Right: #6 Disp WHITE 14/2 (separate neutrals)", "Izq: #5 DW AMARILLO 12/2 · Der: #6 Trit BLANCO 14/2 (neutros separados)", "Лев: #5 ПММ 12/2 · Прав: #6 Измельч. 14/2 (нули раздельно)"),
            tag: c5.cutFt + "' + " + c6.cutFt + "'"
          }
        ],
        actions: [
          {
            id: "2a", focus: "E1",
            en: "Install East boxes E1 (" + fmtIn(e1.stationIn) + " N), E2 (" + fmtIn(e2.stationIn) + " N) at " + cH + ", and REF-1 (" + fmtIn(ref1.stationIn) + " N); pull #1 and #4.",
            es: "Instala en Este E1 (" + fmtIn(e1.stationIn) + " N), E2 (" + fmtIn(e2.stationIn) + " N) a " + cH + " y REF-1 (" + fmtIn(ref1.stationIn) + " N); tiende #1 y #4.",
            ru: "Установите на Востоке E1, E2 на " + cH + " и REF-1 (" + fmtIn(ref1.stationIn) + " N); протяните #1 и #4."
          },
          {
            id: "2b", focus: "NOSCREW",
            en: "Protect East studs at 13\"–27-1/2\" N above the Subpanel (77\"–121-1/2\") with continuous 1/16\" steel plates.",
            es: "Proteger postes Este en 13\"–27-1/2\" N arriba del Subtablero (77\"–121-1/2\") con placas continuas de 1/16\".",
            ru: "Закройте стойки Востока 13\"–27-1/2\" над щитом (77\"–121-1/2\") стальными пластинами 1/16\"."
          },
          {
            id: "2c", focus: "S1",
            en: "Install South attic box JB-KIT-SOUTH; pull #2 YELLOW 12/2 down 24\" W to S1 and jumper to S2* (" + fmtIn(s2.stationIn) + " W).",
            es: "Instalar JB-KIT-SOUTH en ático; tender #2 AMARILLO 12/2 en 24\" O a S1 y conectar S2* (" + fmtIn(s2.stationIn) + " O).",
            ru: "Закрепите JB-KIT-SOUTH; опустите #2 ЖЁЛТЫЙ 12/2 на 24\" к S1 и проведите шлейф к S2*."
          },
          {
            id: "2d", focus: "DWL",
            en: "Pull #5 YELLOW 12/2 and #6 WHITE 14/2 to the " + fmtIn(dwl.stationIn) + "* W under-sink 2-gang box (LINE-only, separate neutrals).",
            es: "Tender #5 AMARILLO 12/2 y #6 BLANCO 14/2 a la caja doble bajo tarja en " + fmtIn(dwl.stationIn) + "* O (solo LINE, neutros separados).",
            ru: "Проведите #5 (12/2) и #6 (14/2) к двойной коробке " + fmtIn(dwl.stationIn) + "* под мойкой (раздельные нули)."
          }
        ],
        guardEn: "Keep screws out of 13\"–27-1/2\" N, never drill window studs, and keep #5 & #6 neutrals separate.",
        guardEs: "Fija gabinetes fuera de 13\"–27-1/2\" N, no perfores postes de ventana Sur y separa neutros de #5 y #6.",
        guardRu: "Не крутите шкафы в 13\"–27-1/2\", не сверлите стойки окна и держите нули #5 и #6 раздельно.",
        checkEn: "All 5 East and South runs pulled end-to-end with 1/16\" steel plates on the East riser.",
        checkEs: "Las 5 rutas Este y Sur tendidas completas con placas 1/16\" en la subida Este.",
        checkRu: "Линии Востока и Юга проведены полностью, стояк защищён стальными пластинами 1/16\"."
      },
      {
        id: "ke03-west",
        num: 3,
        pillEn: "3. West Wall",
        pillEs: "3. Muro Oeste",
        pillRu: "3. Запад",
        badgeEn: "Step 3 of 5 · West Range & Hood Tile Wall (#3, #7, #8)",
        badgeEs: "Paso 3 de 5 · Muro Oeste de Estufa y Campana (#3, #7, #8)",
        badgeRu: "Шаг 3 из 5 · Западная стена плиты и вытяжки (#3, #7, #8)",
        titleEn: "Wire West Counter (#3), Range Igniter (#7) & Range Hood (#8)",
        titleEs: "Cablea Cubierta Oeste (#3), Encendido de Estufa (#7) y Campana (#8)",
        titleRu: "Разведите столешницу Запада (#3), поджиг плиты (#7) и вытяжку (#8)",
        svgMode: "ke03-west",
        photoAsset: "./assets/west-range-wall.jpeg",
        photoCapEn: "West Range Wall open-stud photo (blocking & 6\" hood duct chase)",
        photoCapEs: "Foto real del Muro Oeste abierto (refuerzos y ducto de 6\")",
        whereEn: "Face WEST toward the 66-1/4\" range wall — Left is the South step corner (Tape 0\"), Right is North (66-1/4\").",
        whereEs: "Mira al OESTE hacia el muro de estufa de 66-1/4\" — Izquierda es esquina Sur (Cinta 0\"), Derecha es Norte (66-1/4\").",
        whereRu: "Лицом на ЗАПАД к стене плиты 66-1/4\" — слева южный уступ (0\"), справа северный угол (66-1/4\").",
        grabRows: [
          {
            key: t("#3 West Counter (YELLOW 12/2)", "#3 Cubierta Oeste (AMARILLO 12/2)", "#3 Столешница (ЖЁЛТЫЙ 12/2)"),
            val: t("4\"×4\" metal box W1 (9\" N, 1\" tile ring) + 50\" jumper to W2 (57\" N)", "Caja 4\"×4\" W1 (9\" N, anillo 1\" azulejo) + puente a 50\" hacia W2 (57\" N)", "Металл 4\"×4\" W1 (9\" N, кольцо 1\") + перемычка на 50\" к W2 (57\" N)"),
            tag: c3.cutFt + " ft"
          },
          {
            key: t("#7 Gas Range (WHITE 14/2)", "#7 Estufa Gas (BLANCO 14/2)", "#7 Газовая плита (БЕЛЫЙ 14/2)"),
            val: t("Drops at 24\" N (clear of 6\" duct) into low recessed outlet RG-1 (3\" high)", "Baja en 24\" N (libre del ducto 6\") a contacto bajo empotrado RG-1 (3\" alto)", "Спуск на 24\" N мимо канала 6\" в нижнюю розетку RG-1 (3\")"),
            tag: c7.cutFt + " ft"
          },
          {
            key: t("#8 Range Hood (WHITE 14/2)", "#8 Campana (BLANCO 14/2)", "#8 Вытяжка (БЕЛЫЙ 14/2)"),
            val: t("Flush 1-gang box HD-1 (" + fmtIn(hd1.stationIn) + " N, " + fmtIn(hd1.affIn) + " high, 1\" tile ring) + breaker lock", "Caja 1 módulo HD-1 (" + fmtIn(hd1.stationIn) + " N, " + fmtIn(hd1.affIn) + " alto, anillo 1\") + seguro breaker", "Коробка HD-1 (" + fmtIn(hd1.stationIn) + " N, " + fmtIn(hd1.affIn) + ", кольцо 1\") + блокиратор"),
            tag: c8.cutFt + " ft"
          }
        ],
        actions: [
          {
            id: "3a", focus: "W1",
            en: "Install West attic box JB-KIT-WEST and 4\"×4\" metal boxes W1 (" + fmtIn(w1.stationIn) + " N) & W2 (" + fmtIn(w2.stationIn) + " N) at " + cH + " with 1\" tile rings.",
            es: "Instala JB-KIT-WEST y cajas metálicas 4\"×4\" W1 (" + fmtIn(w1.stationIn) + " N) y W2 (" + fmtIn(w2.stationIn) + " N) a " + cH + " con anillos de 1\".",
            ru: "Закрепите JB-KIT-WEST и коробки 4\"×4\" W1 и W2 на " + cH + " с кольцами 1\" под плитку."
          },
          {
            id: "3b", focus: "W2",
            en: "Pull #3 YELLOW 12/2 into W1 LINE, then run a 50\" high jumper from W1 LOAD to W2.",
            es: "Tender #3 AMARILLO 12/2 hacia W1 LINE y conectar puente a 50\" de W1 LOAD hacia W2.",
            ru: "Заведите #3 ЖЁЛТЫЙ 12/2 на W1 LINE и протяните шлейф на высоте 50\" от W1 LOAD к W2."
          },
          {
            id: "3c", focus: "RG-1",
            en: "Install recessed range box RG-1 (" + fmtIn(rg1.stationIn) + " N, " + shortTapeH(effAff(rg1)) + " inside low back pocket) and pull #7 WHITE 14/2.",
            es: "Instala caja baja RG-1 (" + fmtIn(rg1.stationIn) + " N, " + shortTapeH(effAff(rg1)) + " en hueco bajo) y tiende #7 BLANCO 14/2.",
            ru: "Установите нижнюю коробку RG-1 (" + fmtIn(rg1.stationIn) + " N, " + shortTapeH(effAff(rg1)) + ") и протяните #7 БЕЛЫЙ 14/2."
          },
          {
            id: "3d", focus: "HD-1",
            en: "Install 1-gang hood box HD-1 (1\" proud at " + fmtIn(hd1.stationIn) + " N, " + shortTapeH(effAff(hd1)) + "), pull #8 WHITE 14/2, and prepare breaker lock.",
            es: "Instala caja 1 módulo HD-1 (1\" afuera en " + fmtIn(hd1.stationIn) + " N, " + shortTapeH(effAff(hd1)) + "), tiende #8 BLANCO 14/2 y prepara seguro.",
            ru: "Установите коробку HD-1 (выступ 1\"), протяните #8 БЕЛЫЙ 14/2 и подготовьте блокиратор автомата."
          }
        ],
        guardEn: "Zero stud shims here, 1\" tile rings on W1/W2/HD-1, 6\" duct bay (28\"–38\" N) clear, and 3 neutrals separate.",
        guardEs: "Cero calzas en postes, usa anillos de 1\" en W1/W2/HD-1, deja libre el ducto de 6\" (28\"–38\" N) y separa los 3 neutros.",
        guardRu: "Без подкладок на стойках, кольца 1\" на W1/W2/HD-1, канал 6\" свободен, нули всех 3 линий раздельно.",
        checkEn: "All 3 West runs pulled from JB-KIT-WEST, metal boxes grounded, and top plate firestopped.",
        checkEs: "Las 3 rutas Oeste tendidas desde JB-KIT-WEST, cajas aterrizadas y cabezal sellado.",
        checkRu: "Линии Запада (#3, #7, #8) проведены через JB-KIT-WEST, коробки заземлены и герметизированы."
      },
      {
        id: "ke04-north",
        num: 4,
        pillEn: "4. Lights #9",
        pillEs: "4. Luces #9",
        pillRu: "4. Свет #9",
        badgeEn: "Step 4 of 5 · Entry 3-Switch & Kitchen Lights (#9)",
        badgeEs: "Paso 4 de 5 · Apagador Triple y Luces de Cocina (#9)",
        badgeRu: "Шаг 4 из 5 · Тройной выключатель и свет кухни (#9)",
        titleEn: "Wire Entry 3-Switch Box, Attic Light Box & 4 Light Runs",
        titleEs: "Cablea Apagador Triple de Entrada, Caja de Ático y 4 Luces",
        titleRu: "Подключите тройной выключатель у входа и 4 группы света",
        svgMode: "ke04-north",
        whereEn: "Face NORTH toward the 115-1/2\" entry wall — Right is the NE hallway corner (Tape 0\"), Left is West (115-1/2\").",
        whereEs: "Mira al NORTE hacia el muro de 115-1/2\" — Derecha es esquina NE (Cinta 0\"), Izquierda es Oeste (115-1/2\").",
        whereRu: "Лицом на СЕВЕР к входной стене 115-1/2\" — справа СВ угол (0\"), слева западный угол.",
        grabRows: [
          {
            key: t("#9 Main Feed (WHITE 14/2)", "#9 Alimentación (BLANCO 14/2)", "#9 Ввод света (БЕЛЫЙ 14/2)"),
            val: t("Dining Subpanel #9 to extra-deep 3-gang box SW-ENTRY (6\" W of NE)", "Subtablero #9 a caja triple profunda SW-ENTRY (6\" O de NE)", "От щита #9 в глубокую 3-постовую коробку SW-ENTRY (6\" от СВ)"),
            tag: c9.cutFt + " ft total"
          },
          {
            key: t("3-Switch Box Wago Splices", "Empalmes Wago en SW-ENTRY", "Клеммы Wago в SW-ENTRY"),
            val: t("Strip 7/16\" — 5-port Wagos on hot, neutral & grounds; 2-port on 3 switch legs", "Pelar 7/16\" — Wagos 5 puertos en fase, neutro y tierras; 2 puertos en regresos", "Зачистка 11 мм — Wago на 5 портов (фаза, ноль, земля) и 2 порта (выходы)"),
            tag: "Wago 221"
          },
          {
            key: t("Attic Light Box (JB-KIT-LIGHT)", "Caja de Luces en Ático", "Коробка света JB-KIT-LIGHT"),
            val: t("Splits WHITE 14/2 legs to main ceiling light, 2 sink pendants & East LED whip", "Reparte BLANCO 14/2 a luz central, 2 colgantes en tarja y tira LED Este", "Разводит БЕЛЫЙ 14/2 на центр, 2 подвеса мойки и подсветку шкафа Востока"),
            tag: "4 loads"
          }
        ],
        actions: [
          {
            id: "4a", focus: "SW-ENTRY",
            en: "Install attic box JB-KIT-LIGHT and extra-deep 3-gang box SW-ENTRY + 1/2\" ring at " + fmtIn(swE.stationIn) + " W of NE, " + shortTapeH(effAff(swE)) + ".",
            es: "Instala JB-KIT-LIGHT y caja triple profunda SW-ENTRY + anillo 1/2\" a " + fmtIn(swE.stationIn) + " O de NE, " + shortTapeH(effAff(swE)) + ".",
            ru: "Установите JB-KIT-LIGHT и глубокую тройную коробку SW-ENTRY в " + fmtIn(swE.stationIn) + " от СВ на " + shortTapeH(effAff(swE)) + "."
          },
          {
            id: "4b", focus: "HOMERUN9",
            en: "Pull #9 WHITE 14/2 feed into SW-ENTRY and make up Wago 221 splices (bridge two 5-port Wagos for the 7 grounds).",
            es: "Tender llegada #9 BLANCO 14/2 a SW-ENTRY y armar bloques Wago 221 (unir dos Wagos de 5 puertos para las 7 tierras).",
            ru: "Заведите #9 БЕЛЫЙ 14/2 в SW-ENTRY и соберите клеммы Wago 221 (соедините 2 клеммы на 7 земель)."
          },
          {
            id: "4c", focus: "CEILING9",
            en: "Run switched WHITE 14/2 legs through JB-KIT-LIGHT to center light L1-MAIN and sink pendants PEND-1/2 (75\"/99\"* W).",
            es: "Tender regresos BLANCO 14/2 por JB-KIT-LIGHT hacia luz central L1-MAIN y colgantes PEND-1/2 (75\"/99\"* O).",
            ru: "Проведите линии БЕЛЫЙ 14/2 через JB-KIT-LIGHT к центральной точке L1-MAIN и подвесам мойки."
          },
          {
            id: "4d", focus: "UNDERCAB9",
            en: "Route the under-cabinet WHITE 14/2 whip down East wall at 36\"–48\" N (55\" high — well North of the Subpanel riser).",
            es: "Tender látigo LED BLANCO 14/2 en Muro Este entre 36\"–48\" N (55\" alto — fuera de la subida del Subtablero).",
            ru: "Опустите вывод подсветки БЕЛЫЙ 14/2 на Востоке 36\"–48\" N (55\" — в стороне от стояка щита)."
          }
        ],
        guardEn: "Wait to cut final pendant holes in drywall until the 87\" vs 90\" window center confirms, and keep the LED whip clear of 13\"–27-1/2\" N.",
        guardEs: "Espera confirmar el eje 87\" vs 90\" antes de abrir los colgantes en techo, y saca el látigo LED fuera de 13\"–27-1/2\" N.",
        guardRu: "Не режьте ГКЛ под подвесы до сверки оси окна 87\"/90\" и выводите подсветку вне 13\"–27-1/2\".",
        checkEn: "Circuit #9 WHITE 14/2 runs cleanly from Subpanel through SW-ENTRY and JB-KIT-LIGHT to all 4 light spots.",
        checkEs: "Circuito #9 BLANCO 14/2 completo desde Subtablero por SW-ENTRY y JB-KIT-LIGHT hacia las 4 luces.",
        checkRu: "Линия #9 БЕЛЫЙ 14/2 проведена через SW-ENTRY и JB-KIT-LIGHT ко всем 4 точкам света."
      },
      {
        id: "ke05-wago-photos",
        num: 5,
        pillEn: "5. Final Check & Photos",
        pillEs: "5. Revisión y Fotos",
        pillRu: "5. Проверка и фото",
        badgeEn: "Step 5 of 5 · Pre-Drywall Check & Open-Wall Photos",
        badgeEs: "Paso 5 de 5 · Revisión Final y Fotos a Muro Abierto",
        badgeRu: "Шаг 5 из 5 · Финальная проверка и фото открытых стен",
        titleEn: "Check Wago Levers, Steel Riser Plates & Snap Open-Wall Photos",
        titleEs: "Revisa Palancas Wago, Placas de Acero y Toma Fotos Abiertas",
        titleRu: "Проверьте клеммы Wago, стальные пластины и снимите фото стен",
        svgMode: "ke05-wago-photos",
        whereEn: "Check the 9 labeled 36\" coils at the Dining Subpanel, check the 3 attic boxes, and walk all 4 walls with a tape and camera.",
        whereEs: "Revisa los 9 rollos rotulados de 36\" en el Subtablero, las 3 cajas en ático y recorre los 4 muros con cinta y cámara.",
        whereRu: "Проверьте 9 подписанных бухт 36\" у щита, 3 коробки чердака и обойдите 4 стены с рулеткой и камерой.",
        grabRows: [
          {
            key: t("9 Labeled Subpanel Coils", "9 Rollos en Subtablero", "9 бухт у щита"),
            val: t("5 YELLOW 12/2 (#1–#5) + 4 WHITE 14/2 (#6–#9), each with 36\" slack & Sharpie tag", "5 AMARILLO 12/2 (#1–#5) + 4 BLANCO 14/2 (#6–#9), con 36\" de holgura y etiqueta", "5 ЖЁЛТЫЙ 12/2 (#1–#5) + 4 БЕЛЫЙ 14/2 (#6–#9), запас 36\" и бирка"),
            tag: "9 runs"
          },
          {
            key: t("Clamp & Splice Check", "Revisión de Conexiones", "Проверка зажимов"),
            val: t("Wago 221 stripped 7/16\" (no twist nuts) · GFCI screw plates stripped 1/2\" (no backstabs)", "Wago 221 pelado 7/16\" (cero rosca) · placas GFCI peladas 1/2\" (cero inserción trasera)", "Wago 221 на 11 мм (без скруток) · винтовые пластины УЗО на 1/2\""),
            tag: "0 twist nuts"
          },
          {
            key: t("Steel Plates & Firestop", "Placas y Cortafuego", "Пластины и герметик"),
            val: t("Continuous 1/16\" steel plates on East riser + orange firestop caulk at top-plate holes", "Placas continuas 1/16\" en subida Este + sellador cortafuego en pases al ático", "Сплошные пластины 1/16\" на стояке Востока + огнестойкий герметик"),
            tag: "1/16\" steel"
          }
        ],
        actions: [
          {
            id: "5a", focus: "P1",
            en: "Photograph East Wall: show E1, E2, REF-1, low bores (24\" & 48\"), and 1/16\" steel plates over the 77\"–121-1/2\" riser.",
            es: "Fotografiar Muro Este: mostrar E1, E2, REF-1, barrenos 24\" y 48\", y placas 1/16\" sobre la subida 77\"–121-1/2\".",
            ru: "Сфотографируйте Восток: E1, E2, REF-1, проходки 24\" и 48\", и пластины 1/16\" на 77\"–121-1/2\"."
          },
          {
            id: "5b", focus: "P2",
            en: "Photograph South Wall: show JB-KIT-SOUTH drops, S1, empty 48\"–72\" DW bay, intact window studs, S2*, and 2-gang.",
            es: "Fotografiar Muro Sur: mostrar bajadas JB-KIT-SOUTH, S1, hueco 48\"–72\" vacío, postes de ventana, S2* y caja doble.",
            ru: "Сфотографируйте Юг: спуски JB-KIT-SOUTH, S1, пустую нишу ПММ 48\"–72\", стойки окна, S2* и 2-gang."
          },
          {
            id: "5c", focus: "P3",
            en: "Photograph West Tile Wall: show JB-KIT-WEST drops, W1 & W2 (1\" rings), RG-1 (3\" high), HD-1 (1\" proud), and 6\" duct.",
            es: "Fotografiar Muro Oeste: mostrar bajadas JB-KIT-WEST, W1 y W2 (anillos 1\"), RG-1 (3\"), HD-1 (1\" afuera) y ducto 6\".",
            ru: "Сфотографируйте Запад: спуски JB-KIT-WEST, W1 и W2 (кольца 1\"), RG-1 (3\"), HD-1 и канал 6\"."
          },
          {
            id: "5d", focus: "P4",
            en: "Check firestop caulk, 1-1/2\" roof clearance, and 1×2 wood cable guards in attic, then photograph SW-ENTRY and 9 coils.",
            es: "Verificar cortafuego, 1-1/2\" bajo techo y listones 1×2 en ático, y fotografiar SW-ENTRY más los 9 rollos.",
            ru: "Проверьте огнезащиту, зазор 1-1/2\" от кровли и бруски 1×2 на чердаке, затем снимите SW-ENTRY и 9 бухт."
          }
        ],
        guardEn: "Do NOT cut Dining Subpanel side notches before the feeder check, and hang zero drywall or backer board until photos pass.",
        guardEs: "NO cortes muescas laterales del Subtablero antes de revisar el alimentador, ni cuelgues tablaroca sin aprobar fotos.",
        guardRu: "Не режьте боковые вводы щита до сверки фидера и не зашивайте стены до проверки фото.",
        checkEn: "All 9 Kitchen circuits verified end-to-end with steel plates and open-wall tape photos saved.",
        checkEs: "Los 9 circuitos de Cocina verificados con placas de acero y fotos abiertas guardadas.",
        checkRu: "Все 9 линий кухни проверены полностью, защищены пластинами и сфотографированы."
      }
    ];
  }

  /* ── SVG HELPERS (UNIFORM 1:1 TRUE SCALE: scaleX === scaleY) ── */
  function wirePillSvg(x, y, text, isYellow12) {
    var bg = isYellow12 ? "#fef08a" : "#ffffff";
    var stroke = isYellow12 ? "#ca8a04" : "#334155";
    var fg = isYellow12 ? "#713f12" : "#0f172a";
    var w = Math.max(90, Math.round(String(text).length * 5.2 + 12));
    return '<g class="u4-wire-pill">' +
      '<rect x="' + (x - w / 2).toFixed(1) + '" y="' + (y - 8.5).toFixed(1) + '" width="' + w + '" height="16.5" rx="4" fill="' + bg + '" stroke="' + stroke + '" stroke-width="1.35"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 3).toFixed(1) + '" text-anchor="middle" font-size="7.9" font-weight="800" font-family="ui-monospace,monospace" fill="' + fg + '">' + esc(text) + '</text>' +
    '</g>';
  }

  function compassRoseSvg(cx, cy) {
    return '<g transform="translate(' + cx + ',' + cy + ')">' +
      '<circle cx="0" cy="0" r="18" fill="#ffffff" stroke="#475569" stroke-width="1.2"/>' +
      '<text x="0" y="-6" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f172a">' + esc(t("N", "N", "С")) + '</text>' +
      '<text x="0" y="13" text-anchor="middle" font-size="9" fill="#475569">' + esc(t("S", "S", "Ю")) + '</text>' +
      '<text x="11" y="3" text-anchor="middle" font-size="9" fill="#475569">' + esc(t("E", "E", "В")) + '</text>' +
      '<text x="-11" y="3" text-anchor="middle" font-size="9" fill="#475569">' + esc(t("W", "O", "З")) + '</text>' +
    '</g>';
  }

  function firestopDotSvg(x, y, label) {
    return '<g><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="4.5" fill="#ea580c" stroke="#ffffff" stroke-width="1.4"/>' +
      (label ? '<text x="' + x.toFixed(1) + '" y="' + (y + 11.5).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#9a3412">' + esc(label) + '</text>' : '') +
    '</g>';
  }

  /* KE-01 SVG: 1:1 Top-Down Complete 9-Circuit Route Map + 7-Box 42 cu in Attic Spine */
  function renderKe01OverviewSvg() {
    var S = 3.6, ox = 56, oy = 50;
    function kx(xIn) { return ox + xIn * S; }
    function ky(yIn) { return oy + (yIn - 108.0) * S; }
    var svgW = 684, svgH = 590;
    var polyPts = [
      kx(31.5).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(174).toFixed(1),
      kx(31.5).toFixed(1) + "," + ky(174).toFixed(1)
    ].join(" ");
    var f = state.activeFocusId;

    var routesSvg = "";
    CIRCUITS.forEach(function (c) {
      if (!Array.isArray(c.waypointsIn) || c.waypointsIn.length < 2) return;
      var dash = (c.num !== 1 && c.num !== 4) ? ' stroke-dasharray="6 3"' : '';
      var pts = c.waypointsIn.map(function (pt) { return kx(pt[0]).toFixed(1) + "," + ky(pt[1]).toFixed(1); }).join(" ");
      routesSvg += '<polyline class="u4-orth-route" points="' + pts + '" fill="none" stroke="' + c.color + '" stroke-width="2.3"' + dash + '/>';
    });

    var pinsSvg = "";
    DEVICES.forEach(function (d) {
      var cx = kx(d.xIn), cy = ky(d.yIn);
      var drawX = d.id === "GD-R" ? cx - 25 : (d.id === "GD-AIR" ? cx - 6 : (d.id === "SW-ENTRY" ? cx - 8 : cx));
      var drawY = d.id === "HD-1" ? cy - 8 : (d.id === "RG-1" ? cy + 8 : (d.id === "SW-ENTRY" ? cy + 10 : cy));
      var col = d.cir <= 5 ? "#b45309" : "#0f766e";
      var badgeSvg = d.id.length > 4
        ? '<rect x="' + (drawX - (d.id.length * 2.35 + 5)).toFixed(1) + '" y="' + (drawY - 8.5).toFixed(1) + '" width="' + (d.id.length * 4.7 + 10).toFixed(1) + '" height="17" rx="8.5" fill="#ffffff" stroke="' + col + '" stroke-width="2"/>'
        : '<circle cx="' + drawX.toFixed(1) + '" cy="' + drawY.toFixed(1) + '" r="9.5" fill="#ffffff" stroke="' + col + '" stroke-width="2"/>';
      pinsSvg += '<g class="u4k-dev" data-dev-id="' + esc(d.id) + '" style="cursor:pointer;">' +
        badgeSvg +
        '<text x="' + drawX.toFixed(1) + '" y="' + (drawY + 2.6).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#0f172a">' + esc(d.id) + '</text>' +
      '</g>';
    });

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("Kitchen Electrical Top-Down Route Map for Circuits 1 through 9", "Mapa de las 9 Rutas Eléctricas de Cocina desde el Subtablero", "Карта всех 9 трасс кухни от щита столовой")) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2 - 18).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(t("KITCHEN ELECTRICAL · ALL 9 CIRCUIT ROUTES FROM DINING SUBPANEL (1:1)", "ELÉCTRICO DE COCINA · LAS 9 RUTAS DESDE EL SUBTABLERO COMEDOR (1:1)", "ЭЛЕКТРИКА КУХНИ · ВСЕ 9 ТРАСС ОТ ЩИТА СТОЛОВОЙ (1:1)")) + '</text>' +
      '<polygon points="' + polyPts + '" fill="#ffffff" stroke="#0f172a" stroke-width="3"/>' +
      '<line x1="' + kx(147).toFixed(1) + '" y1="' + ky(108.25).toFixed(1) + '" x2="' + kx(147).toFixed(1) + '" y2="' + ky(137.75).toFixed(1) + '" stroke="#16a34a" stroke-width="6"/>' +
      '<text x="' + kx(143).toFixed(1) + '" y="' + ky(121).toFixed(1) + '" text-anchor="end" font-size="8.6" font-weight="800" fill="#15803d">' + esc(t('WALK IN NE (29-1/2")', 'ENTRA NE (29-1/2")', 'ВХОД СВ (29-1/2")')) + '</text>' +
      '<rect x="' + kx(147).toFixed(1) + '" y="' + ky(206.5).toFixed(1) + '" width="22" height="' + (14.5 * S).toFixed(1) + '" fill="#1e3a8a" stroke="#0f172a" stroke-width="1.8"/>' +
      '<text x="' + (kx(147) + 11).toFixed(1) + '" y="' + ky(213.75).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#ffffff" transform="rotate(90 ' + (kx(147) + 11).toFixed(1) + ' ' + ky(213.75).toFixed(1) + ')">' + esc(t("SUBPANEL", "SUBTABLERO", "ЩИТ")) + '</text>' +
      '<rect x="' + (kx(147) - 18).toFixed(1) + '" y="' + ky(206.5).toFixed(1) + '" width="18" height="' + (14.5 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="' + (f === "NOSCREW" ? 3.8 : 2.4) + '"/>' +
      '<text x="' + (kx(147) - 22).toFixed(1) + '" y="' + ky(200.8).toFixed(1) + '" text-anchor="end" font-size="7.9" font-weight="800" fill="#b91c1c">' + esc(t('53"–121.5" NO SCREWS + 1/16" PLATES', '53"–121.5" 0 TORNILLOS + PLACAS 1/16"', '53"–121.5" БЕЗ САМОРЕЗОВ + ПЛАСТИНЫ')) + '</text>' +
      '<text x="' + (kx(147) - 22).toFixed(1) + '" y="' + ky(204.6).toFixed(1) + '" text-anchor="end" font-size="7.4" font-weight="700" fill="#991b1b">' + esc(t('Subpanel + Riser (13"–27.5" N)', 'Subtablero + Subida (13"–27.5" N)', 'Щит + стояк (13"–27.5" С)')) + '</text>' +
      '<rect x="' + kx(75).toFixed(1) + '" y="' + ky(210).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="' + (f === "DWZONE" ? 3.4 : 2) + '" stroke-dasharray="6 3"/>' +
      '<text x="' + kx(87).toFixed(1) + '" y="' + ky(221).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#92400e">' + esc(t('48"–72" W: DW (0 BOXES)', '48"–72" O: LAVAVAJ. (0 CAJAS)', '48"–72": ПММ (0 КОРОБОК)')) + '</text>' +
      /* 1x2 Wood Furring Attic Guard Strips along Kitchen Attic Trunk */
      '<rect x="' + kx(60).toFixed(1) + '" y="' + (ky(141) - 11).toFixed(1) + '" width="' + (82 * S).toFixed(1) + '" height="4" fill="#fed7aa" stroke="#c2410c" stroke-width="0.9"/>' +
      '<rect x="' + kx(60).toFixed(1) + '" y="' + (ky(141) + 7).toFixed(1) + '" width="' + (82 * S).toFixed(1) + '" height="4" fill="#fed7aa" stroke="#c2410c" stroke-width="0.9"/>' +
      routesSvg +
      /* Mounted 4-11/16" Square Metal Attic J-Boxes Connected Directly to Wire Junctions */
      '<rect x="' + (kx(76) - 9).toFixed(1) + '" y="' + (ky(141) - 9).toFixed(1) + '" width="18" height="18" rx="2" fill="#fef08a" stroke="#b45309" stroke-width="2.2"/>' +
      '<rect x="' + (kx(56) - 66).toFixed(1) + '" y="' + (ky(127) - 9.5).toFixed(1) + '" width="132" height="18" rx="4" fill="#eef2ff" stroke="#4338ca" stroke-width="1.8"/>' +
      '<text x="' + kx(56).toFixed(1) + '" y="' + (ky(127) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#312e81">JB-KIT-WEST (#3, #7, #8)</text>' +
      '<line x1="' + kx(56).toFixed(1) + '" y1="' + (ky(127) + 8.5).toFixed(1) + '" x2="' + kx(76).toFixed(1) + '" y2="' + (ky(141) - 9).toFixed(1) + '" stroke="#4338ca" stroke-width="1.4" stroke-dasharray="3 2"/>' +
      '<rect x="' + (kx(95) - 9).toFixed(1) + '" y="' + (ky(218) - 9).toFixed(1) + '" width="18" height="18" rx="2" fill="#fef08a" stroke="#b45309" stroke-width="2.2"/>' +
      '<line x1="' + kx(95).toFixed(1) + '" y1="' + (ky(218) - 9).toFixed(1) + '" x2="' + kx(95).toFixed(1) + '" y2="' + (ky(196) + 9).toFixed(1) + '" stroke="#4338ca" stroke-width="1.5" stroke-dasharray="3 2"/>' +
      '<rect x="' + (kx(95) - 70).toFixed(1) + '" y="' + (ky(196) - 9.5).toFixed(1) + '" width="140" height="18" rx="4" fill="#eef2ff" stroke="#4338ca" stroke-width="1.8"/>' +
      '<text x="' + kx(95).toFixed(1) + '" y="' + (ky(196) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#312e81">JB-KIT-SOUTH (#2, #5, #6)</text>' +
      '<rect x="' + (kx(115) - 9).toFixed(1) + '" y="' + (ky(135) - 9).toFixed(1) + '" width="18" height="18" rx="2" fill="#fef08a" stroke="#0f766e" stroke-width="2.2"/>' +
      '<line x1="' + kx(96).toFixed(1) + '" y1="' + (ky(121) + 8.5).toFixed(1) + '" x2="' + kx(115).toFixed(1) + '" y2="' + (ky(135) - 9).toFixed(1) + '" stroke="#0f766e" stroke-width="1.4" stroke-dasharray="3 2"/>' +
      '<rect x="' + (kx(96) - 60).toFixed(1) + '" y="' + (ky(121) - 9.5).toFixed(1) + '" width="120" height="18" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.8"/>' +
      '<text x="' + kx(96).toFixed(1) + '" y="' + (ky(121) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#115e59">JB-KIT-LIGHT (#9 Lights)</text>' +
      pinsSvg +
      '<circle cx="' + kx(147).toFixed(1) + '" cy="' + ky(234).toFixed(1) + '" r="6" fill="#dc2626"/>' +
      '<text x="' + kx(147).toFixed(1) + '" y="' + (ky(234) + 15).toFixed(1) + '" text-anchor="end" font-size="8.6" font-weight="800" fill="#b91c1c">' + esc(t('SE Corner — Hook Tape 0"', 'Esquina SE — Cinta 0"', 'Угол ЮВ — Рулетка 0"')) + '</text>' +
      wirePillSvg(kx(82), ky(163), t("5× YELLOW 12/2 (20A): #1–#5 Counters, Fridge, DW", "5× AMARILLO 12/2 (20A): #1–#5 Cubiertas, Refri, DW", "5× ЖЁЛТЫЙ 12/2 (20А): #1–#5 Столешницы, Холод., ПММ"), true) +
      wirePillSvg(kx(82), ky(176), t("4× WHITE 14/2 (15A): #6–#9 Disp, Range, Hood, Lights", "4× BLANCO 14/2 (15A): #6–#9 Trit, Estufa, Campana, Luces", "4× БЕЛЫЙ 14/2 (15А): #6–#9 Измельч., Плита, Вытяжка, Свет"), false) +
      '<rect x="18" y="' + (svgH - 46) + '" width="' + (svgW - 36) + '" height="36" rx="6" fill="#eef2ff" stroke="#4338ca" stroke-width="1.5"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 31) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#312e81">' + esc(t('3 KITCHEN ATTIC SPLICE BOXES (4-11/16" deep metal · keep 1-1/2" below roof, 0 roof screws):', '3 CAJAS METÁLICAS EN ÁTICO PARA COCINA (4-11/16" · mantener 1-1/2" bajo techo, 0 tornillos):', '3 ЧЕРДАЧНЫЕ КОРОБКИ КУХНИ (4-11/16" металл · 1-1/2" ниже кровли):')) + '</text>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 17) + '" text-anchor="middle" font-size="7.6" font-weight="700" fill="#1e1b4b">' + esc(t("JB-KIT-WEST (#3, #7, #8)  ·  JB-KIT-SOUTH (#2, #5, #6)  ·  JB-KIT-LIGHT (#9 Kitchen Lights)", "JB-KIT-WEST (#3, #7, #8)  ·  JB-KIT-SOUTH (#2, #5, #6)  ·  JB-KIT-LIGHT (#9 Luces Cocina)", "JB-KIT-WEST (#3, #7, #8)  ·  JB-KIT-SOUTH (#2, #5, #6)  ·  JB-KIT-LIGHT (#9 Свет кухни)")) + '</text>' +
      compassRoseSvg(svgW - 34, 30) +
    '</svg></div>';
  }

  /* KE-02 SVG: PANORAMIC 1:1 UNFOLDED EAST (126-1/4") + SOUTH (147") CONTINUOUS L-WALL ELEVATION ACROSS SE 0" HINGE */
  function renderUnfoldedEastSouthSvg() {
    var S = 3.0, ox = 38, oy = 38, WE = 126.25, WS = 147.0, WT = WE + WS, H = 121.5, AH = 25.0, TH = H + AH;
    var hingeX = ox + WE * S;
    function ex(stIn) { return ox + (WE - stIn) * S; }
    function sx(stIn) { return hingeX + stIn * S; }
    function uy(affIn) { return oy + (TH - affIn) * S; }
    var svgW = Math.round(ox * 2 + WT * S), svgH = Math.round(oy + TH * S + 44);

    var e1 = devById("E1"), e2 = devById("E2"), ref1 = devById("REF-1");
    var s1 = devById("S1"), s2 = devById("S2"), dwl = devById("DW-L"), gda = devById("GD-AIR");
    var e1Aff = effAff(e1), e2Aff = effAff(e2), refAff = effAff(ref1);
    var s1Aff = effAff(s1), s2Aff = effAff(s2), dwAff = effAff(dwl), airAff = effAff(gda);
    var c1 = cirByNum(1), c2 = cirByNum(2), c4 = cirByNum(4), c5 = cirByNum(5), c6 = cirByNum(6);
    var f = state.activeFocusId;
    var jbSouthX = sx(52);

    /* Unbroken orthogonal routes starting directly at Dining Subpanel (13"–27.5" N, 53"–77" AFF) */
    var orth1Pts = [
      ex(19).toFixed(1) + "," + uy(53).toFixed(1),
      ex(19).toFixed(1) + "," + uy(48).toFixed(1),
      ex(e1.stationIn).toFixed(1) + "," + uy(48).toFixed(1),
      ex(e1.stationIn).toFixed(1) + "," + uy(e1Aff).toFixed(1),
      ex(e1.stationIn).toFixed(1) + "," + uy(48).toFixed(1),
      ex(e2.stationIn).toFixed(1) + "," + uy(48).toFixed(1),
      ex(e2.stationIn).toFixed(1) + "," + uy(e2Aff).toFixed(1)
    ].join(" ");

    var orth4Pts = [
      ex(22).toFixed(1) + "," + uy(53).toFixed(1),
      ex(22).toFixed(1) + "," + uy(24).toFixed(1),
      ex(ref1.stationIn).toFixed(1) + "," + uy(24).toFixed(1),
      ex(ref1.stationIn).toFixed(1) + "," + uy(refAff).toFixed(1)
    ].join(" ");

    var orth2Pts = [
      ex(18).toFixed(1) + "," + uy(77).toFixed(1),
      ex(18).toFixed(1) + "," + uy(136).toFixed(1),
      jbSouthX.toFixed(1) + "," + uy(136).toFixed(1),
      sx(s1.stationIn).toFixed(1) + "," + uy(136).toFixed(1),
      sx(s1.stationIn).toFixed(1) + "," + uy(s1Aff).toFixed(1),
      sx(s1.stationIn).toFixed(1) + "," + uy(30).toFixed(1),
      sx(s2.stationIn).toFixed(1) + "," + uy(30).toFixed(1),
      sx(s2.stationIn).toFixed(1) + "," + uy(s2Aff).toFixed(1)
    ].join(" ");

    var orth5Pts = [
      ex(20.5).toFixed(1) + "," + uy(77).toFixed(1),
      ex(20.5).toFixed(1) + "," + uy(132.5).toFixed(1),
      jbSouthX.toFixed(1) + "," + uy(132.5).toFixed(1),
      sx(dwl.stationIn - 1.2).toFixed(1) + "," + uy(132.5).toFixed(1),
      sx(dwl.stationIn - 1.2).toFixed(1) + "," + uy(dwAff).toFixed(1)
    ].join(" ");

    var orth6Pts = [
      ex(23).toFixed(1) + "," + uy(77).toFixed(1),
      ex(23).toFixed(1) + "," + uy(129).toFixed(1),
      jbSouthX.toFixed(1) + "," + uy(129).toFixed(1),
      sx(dwl.stationIn + 1.4).toFixed(1) + "," + uy(129).toFixed(1),
      sx(dwl.stationIn + 1.4).toFixed(1) + "," + uy(dwAff).toFixed(1)
    ].join(" ");

    var eu2WhipPts = [
      ex(92).toFixed(1) + "," + uy(141).toFixed(1),
      ex(44).toFixed(1) + "," + uy(141).toFixed(1),
      ex(44).toFixed(1) + "," + uy(55).toFixed(1)
    ].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("KE-02 Unfolded East and South Continuous L-Wall Elevation Showing End-to-End Routes 1, 4, 2, 5, and 6", "KE-02 Elevación Desplegada Continua Muros Este y Sur Mostrando Rutas Completas 1, 4, 2, 5 y 6", "KE-02 Развёртка стен Восток и Юг с полными трассами 1, 4, 2, 5 и 6")) + '">' +
      '<defs>' +
        '<pattern id="u4PatRiserArmor" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">' +
          '<rect width="8" height="8" fill="#fef3c7"/>' +
          '<line x1="0" y1="0" x2="0" y2="8" stroke="#dc2626" stroke-width="2"/>' +
        '</pattern>' +
      '</defs>' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      /* Dual Wall Headers */
      '<text x="' + (ox + (WE * S) / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(t('EAST WALL (126-1/4") · ← N | S →', 'MURO ESTE (126-1/4") · ← N | S →', 'ВОСТОЧНАЯ СТЕНА (126-1/4") · ← С | Ю →')) + '</text>' +
      '<text x="' + hingeX.toFixed(1) + '" y="22" text-anchor="middle" font-size="10.0" font-weight="800" fill="#b91c1c">' + esc(t('SE HINGE 0"', 'BISAGRA SE 0"', 'УГОЛ ЮВ 0"')) + '</text>' +
      '<text x="' + (hingeX + (WS * S) / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(t('SOUTH WALL (147") · ← E | W →', 'MURO SUR (147") · ← E | O →', 'ЮЖНАЯ СТЕНА (147") · ← В | З →')) + '</text>' +
      /* Continuous Attic Zone Across Both Walls (121.5" - 146.5" AFF) */
      '<rect x="' + ox + '" y="' + uy(TH).toFixed(1) + '" width="' + (WT * S).toFixed(1) + '" height="' + (AH * S).toFixed(1) + '" fill="#eef2ff" stroke="#4338ca" stroke-width="1.8" stroke-dasharray="6 3"/>' +
      '<text x="' + (ox + 8) + '" y="' + (uy(TH) + 12).toFixed(1) + '" font-size="7.8" font-weight="800" fill="#312e81">' + esc(t("ATTIC ZONE (121-1/2\"+ AFF · >=1-1/2\" BELOW FLAT ROOF · 0 ROOF SCREWS · CONTINUOUS SUBPANEL -> JB-KIT-SOUTH)", "ZONA ÁTICO (121-1/2\"+ AFF · >=1-1/2\" BAJO TECHO PLANO · 0 TORNILLOS · RUTA CONTINUA SUBTABLERO -> JB-KIT-SOUTH)", "ЗОНА ЧЕРДАКА (121-1/2\"+ · >=1-1/2\" ОТ КРОВЛИ · ТРАССА ЩИТ -> JB-KIT-SOUTH)")) + '</text>' +
      /* East + South Main Wall Shells Unfolded at hingeX */
      '<rect x="' + ox + '" y="' + uy(H).toFixed(1) + '" width="' + (WE * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.3"/>' +
      '<rect x="' + hingeX.toFixed(1) + '" y="' + uy(H).toFixed(1) + '" width="' + (WS * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.3"/>' +
      /* East Architectural Obstacles */
      '<rect x="' + ex(126).toFixed(1) + '" y="' + uy(79).toFixed(1) + '" width="' + (29.5 * S).toFixed(1) + '" height="' + (79 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="1.8"/>' +
      '<text x="' + ex(111.25).toFixed(1) + '" y="' + uy(42).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#166534">' + esc(t('NE Hall 29-1/2"', 'Vano NE 29-1/2"', 'СВ проём 29-1/2"')) + '</text>' +
      '<rect x="' + ex(82).toFixed(1) + '" y="' + uy(70).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (70 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>' +
      '<text x="' + ex(68).toFixed(1) + '" y="' + uy(56).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="700" fill="#075985">' + esc(t('28" Haier Fridge', 'Refri Haier 28"', 'Холодильник 28"')) + '</text>' +
      '<rect x="' + ex(54).toFixed(1) + '" y="' + uy(95.5).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (40.5 * S).toFixed(1) + '" fill="#f8fafc" stroke="#64748b" stroke-width="1.3" stroke-dasharray="4 3"/>' +
      '<rect x="' + ex(54).toFixed(1) + '" y="' + uy(86).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (6 * S).toFixed(1) + '" fill="#fde68a" opacity="0.75"/>' +
      '<text x="' + ex(39).toFixed(1) + '" y="' + uy(81.5).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#334155">' + esc(t('E-U2 24"–54"N (80"–86" Rail)', 'E-U2 24"–54"N (Riel 80"–86")', 'E-U2 24"–54" (рейка 80"–86")')) + '</text>' +
      '<rect x="' + ex(54).toFixed(1) + '" y="' + uy(36).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1.2"/>' +
      '<rect x="' + ex(36).toFixed(1) + '" y="' + uy(36).toFixed(1) + '" width="' + (36 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1.2"/>' +
      /* CRITICAL 53"–121.5" AFF SUBPANEL TUB + 15-CABLE RISER STEEL-PLATE PROTECTION ZONE */
      '<rect x="' + ex(27.5).toFixed(1) + '" y="' + uy(121.5).toFixed(1) + '" width="' + (14.5 * S).toFixed(1) + '" height="' + ((121.5 - 77) * S).toFixed(1) + '" fill="url(#u4PatRiserArmor)" stroke="#dc2626" stroke-width="' + (f === "NOSCREW" ? 3.4 : 2.2) + '"/>' +
      '<rect x="' + ex(27.5).toFixed(1) + '" y="' + uy(77).toFixed(1) + '" width="' + (14.5 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#fee2e2" stroke="#b91c1c" stroke-width="2.5"/>' +
      '<text x="' + ex(20.25).toFixed(1) + '" y="' + uy(68).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#991b1b">' + esc(t("SUBPANEL", "SUBTABLERO", "ЩИТ")) + '</text>' +
      '<text x="' + ex(20.25).toFixed(1) + '" y="' + uy(60).toFixed(1) + '" text-anchor="middle" font-size="6.9" font-weight="800" fill="#991b1b">' + esc(t('53"–77" NO SCREW', '53"–77" 0 TORN.', '53"–77" БЕЗ ВИНТ.')) + '</text>' +
      /* South Architectural Obstacles */
      '<rect x="' + sx(26).toFixed(1) + '" y="' + uy(80).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (37 * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 3"/>' +
      '<rect x="' + sx(70.5).toFixed(1) + '" y="' + uy(108).toFixed(1) + '" width="' + (2.4 * S).toFixed(1) + '" height="' + (72 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="1.1"/>' +
      '<rect x="' + sx(106.7).toFixed(1) + '" y="' + uy(108).toFixed(1) + '" width="' + (2.4 * S).toFixed(1) + '" height="' + (72 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="1.1"/>' +
      '<rect x="' + sx(72.875).toFixed(1) + '" y="' + uy(104).toFixed(1) + '" width="' + (33.8 * S).toFixed(1) + '" height="' + (58 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + sx(89.75).toFixed(1) + '" y="' + uy(78).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#075985">' + esc(t('Window (CL 87"/90")', 'Ventana (Eje 87"/90")', 'Окно (ось 87"/90")')) + '</text>' +
      '<text x="' + sx(89.75).toFixed(1) + '" y="' + uy(68).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="800" fill="#b91c1c">' + esc(t("NO HORIZ. STUD BORE", "0 BARRENOS EN POSTES", "НЕ СВЕРЛИТЬ СТОЙКИ")) + '</text>' +
      '<rect x="' + sx(0).toFixed(1) + '" y="' + uy(36).toFixed(1) + '" width="' + (48 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1.2"/>' +
      '<rect x="' + sx(48).toFixed(1) + '" y="' + uy(36).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5 3"/>' +
      '<text x="' + sx(60).toFixed(1) + '" y="' + uy(12).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#92400e">' + esc(t('24" DW (0 BOXES)', '24" LAVAVAJ. (0 CAJAS)', '24" ПММ (0 КОРОБОК)')) + '</text>' +
      '<rect x="' + sx(72).toFixed(1) + '" y="' + uy(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.5"/>' +
      '<line x1="' + sx(90).toFixed(1) + '" y1="' + uy(34).toFixed(1) + '" x2="' + sx(90).toFixed(1) + '" y2="' + uy(2).toFixed(1) + '" stroke="#0369a1" stroke-width="3.5"/>' +
      '<rect x="' + sx(116.375).toFixed(1) + '" y="' + uy(78.625).toFixed(1) + '" width="' + (25.875 * S).toFixed(1) + '" height="' + (78.625 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#475569" stroke-width="1.6"/>' +
      '<text x="' + sx(129.3).toFixed(1) + '" y="' + uy(42).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#334155">' + esc(t("Rear Door", "Puerta Sur", "Задняя дверь")) + '</text>' +
      /* SE 0" Corner Vertical Hinge Line */
      '<line x1="' + hingeX.toFixed(1) + '" y1="' + uy(TH).toFixed(1) + '" x2="' + hingeX.toFixed(1) + '" y2="' + (oy + TH * S + 8).toFixed(1) + '" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/>' +
      /* Continuous Unbroken Circuit Polylines #1, #4, #2, #5, #6 + E-U2 Whip */
      '<polyline class="u4-orth-route" points="' + eu2WhipPts + '" fill="none" stroke="#0f766e" stroke-width="1.9" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + orth4Pts + '" fill="none" stroke="#b45309" stroke-width="2.5"/>' +
      '<polyline class="u4-orth-route" points="' + orth1Pts + '" fill="none" stroke="#1d4ed8" stroke-width="2.5"/>' +
      '<polyline class="u4-orth-route" points="' + orth2Pts + '" fill="none" stroke="#2563eb" stroke-width="2.5"/>' +
      '<polyline class="u4-orth-route" points="' + orth5Pts + '" fill="none" stroke="#ca8a04" stroke-width="2.4"/>' +
      '<polyline class="u4-orth-route" points="' + orth6Pts + '" fill="none" stroke="#475569" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      /* JB-KIT-SOUTH in Attic */
      '<rect x="' + (jbSouthX - 78).toFixed(1) + '" y="' + (uy(133) - 9.5).toFixed(1) + '" width="156" height="19" rx="4" fill="#ffffff" stroke="#4338ca" stroke-width="1.8"/>' +
      '<text x="' + jbSouthX.toFixed(1) + '" y="' + (uy(133) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#312e81">JB-KIT-SOUTH (42ci · #2,#5,#6)</text>' +
      firestopDotSvg(ex(20.25), uy(H), t("15-Riser", "15-Subida", "15-Стояк")) +
      firestopDotSvg(sx(s1.stationIn), uy(H), '24"' + t("W", "O", "З")) +
      firestopDotSvg(sx(dwl.stationIn), uy(H), '76"*' + t("W", "O", "З")) +
      /* Riser Steel-Plate Callout Banner */
      '<rect x="' + (ex(56) - 6).toFixed(1) + '" y="' + uy(116).toFixed(1) + '" width="208" height="22" rx="4" fill="#fef2f2" stroke="#dc2626" stroke-width="1.4"/>' +
      '<text x="' + (ex(56) + 98).toFixed(1) + '" y="' + (uy(116) + 9.5).toFixed(1) + '" text-anchor="middle" font-size="7.1" font-weight="800" fill="#991b1b">' + esc(t('77"–121.5" AFF: 15-CABLE RISER BEHIND E-U2', '77"–121.5" AFF: 15 CABLES DETRÁS DE E-U2', '77"–121.5" AFF: 15 КАБЕЛЕЙ ЗА E-U2')) + '</text>' +
      '<text x="' + (ex(56) + 98).toFixed(1) + '" y="' + (uy(116) + 18.5).toFixed(1) + '" text-anchor="middle" font-size="6.9" font-weight="800" fill="#b45309">' + esc(t('ARMOR 13"–27.5" N W/ 1/16" STEEL PLATES!', '¡PON PLACAS DE ACERO 1/16" EN 13"–27.5" N!', 'ЗАЩИТИТЬ ПЛАСТИНАМИ 1/16" В 13"–27.5"!')) + '</text>' +
      /* Wire Pills */
      wirePillSvg(ex(50), uy(25), t("#4 FRIDGE @ 24\" LOW BORE · 12/2 YELLOW · ~" + c4.cutFt + " ft", "#4 REFRI @ 24\" · 12/2 AMARILLO · ~" + c4.cutFt + " ft", "#4 ХОЛОД. @ 24\" · 12/2 ЖЁЛТЫЙ · ~" + c4.cutFt + " ft"), true) +
      wirePillSvg(ex(36), uy(51.5), t("#1 COUNTER @ 48\" BORE · 12/2 YELLOW · ~" + c1.cutFt + " ft", "#1 CUBIERTA @ 48\" · 12/2 AMARILLO · ~" + c1.cutFt + " ft", "#1 СТОЛЕШН. @ 48\" · 12/2 ЖЁЛТЫЙ · ~" + c1.cutFt + " ft"), true) +
      wirePillSvg(sx(35), uy(112), t("#2 SUBPANEL->JB->S1->S2* · 12/2 YELLOW · ~" + c2.cutFt + " ft", "#2 SUBTABLERO->JB->S1->S2* · 12/2 AMARILLO · ~" + c2.cutFt + " ft", "#2 ЩИТ->JB->S1->S2* · 12/2 ЖЁЛТЫЙ · ~" + c2.cutFt + " ft"), true) +
      wirePillSvg(sx(112), uy(114), t("#5 DW LEFT · 12/2 YELLOW · ~" + c5.cutFt + " ft", "#5 LAVAVAJ. IZQ · 12/2 AMARILLO · ~" + c5.cutFt + " ft", "#5 ПММ ЛЕВ. · 12/2 ЖЁЛТЫЙ · ~" + c5.cutFt + " ft"), true) +
      wirePillSvg(sx(112), uy(98), t("#6 DISP RIGHT · 14/2 WHITE · ~" + c6.cutFt + " ft", "#6 TRITURADOR DER · 14/2 BLANCO · ~" + c6.cutFt + " ft", "#6 ИЗМЕЛЬЧ. ПРАВ. · 14/2 БЕЛЫЙ · ~" + c6.cutFt + " ft"), false) +
      /* East Devices (staggered E2 above / E1 below so zero label collision!) */
      '<g class="u4k-dev" data-dev-id="REF-1" data-station-in="' + ref1.stationIn + '" data-aff-in="' + refAff + '" style="cursor:pointer;">' +
        '<circle cx="' + ex(ref1.stationIn).toFixed(1) + '" cy="' + uy(refAff).toFixed(1) + '" r="8" fill="#b45309" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + ex(ref1.stationIn).toFixed(1) + '" y="' + (uy(refAff) - 11).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#7c2d12">REF-1 #4 (' + esc(fmtIn(ref1.stationIn)) + ' N)</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="E2" data-station-in="' + e2.stationIn + '" data-aff-in="' + e2Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + ex(e2.stationIn).toFixed(1) + '" cy="' + uy(e2Aff).toFixed(1) + '" r="8" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + (ex(e2.stationIn) - 6).toFixed(1) + '" y="' + (uy(e2Aff) - 12).toFixed(1) + '" text-anchor="middle" font-size="7.9" font-weight="800" fill="#1e3a8a">E2 #1 LOAD (' + esc(fmtIn(e2.stationIn)) + ' N)</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="E1" data-station-in="' + e1.stationIn + '" data-aff-in="' + e1Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + ex(e1.stationIn).toFixed(1) + '" cy="' + uy(e1Aff).toFixed(1) + '" r="8" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + (ex(e1.stationIn) + 12).toFixed(1) + '" y="' + (uy(e1Aff) + 19).toFixed(1) + '" text-anchor="end" font-size="7.9" font-weight="800" fill="#1e3a8a">E1 #1 LINE (' + esc(fmtIn(e1.stationIn)) + ' N)</text>' +
      '</g>' +
      /* South Devices */
      '<g class="u4k-dev" data-dev-id="S1" data-station-in="' + s1.stationIn + '" data-aff-in="' + s1Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + sx(s1.stationIn).toFixed(1) + '" cy="' + uy(s1Aff).toFixed(1) + '" r="8" fill="#2563eb" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + sx(s1.stationIn).toFixed(1) + '" y="' + (uy(s1Aff) - 11).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1e3a8a">S1 #2 (' + esc(fmtIn(s1.stationIn)) + ' ' + esc(t("W", "O", "З")) + ')</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="S2" data-station-in="' + s2.stationIn + '" data-aff-in="' + s2Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + sx(s2.stationIn).toFixed(1) + '" cy="' + uy(s2Aff).toFixed(1) + '" r="8" fill="#d97706" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + sx(s2.stationIn).toFixed(1) + '" y="' + (uy(s2Aff) - 11).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#92400e">S2* #2 (' + esc(fmtIn(s2.stationIn)) + ' ' + esc(t("W", "O", "З")) + ')</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="DW-L" data-station-in="' + dwl.stationIn + '" data-aff-in="' + dwAff + '" style="cursor:pointer;">' +
        '<rect x="' + (sx(dwl.stationIn) - 12).toFixed(1) + '" y="' + (uy(dwAff) - 7).toFixed(1) + '" width="24" height="14" rx="3" fill="#0f766e" stroke="#ffffff" stroke-width="1.8"/>' +
        '<text x="' + sx(dwl.stationIn).toFixed(1) + '" y="' + (uy(dwAff) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#115e59">' + esc(t("Dry 2-Gang ", "Caja 2G Seca ", "Коробка 2G ")) + esc(fmtIn(dwl.stationIn)) + '* (#5/#6)</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="GD-AIR" data-station-in="' + gda.stationIn + '" data-aff-in="' + airAff + '" style="cursor:pointer;">' +
        '<circle cx="' + sx(gda.stationIn).toFixed(1) + '" cy="' + uy(airAff).toFixed(1) + '" r="6" fill="#0284c7" stroke="#ffffff" stroke-width="1.6"/>' +
        '<text x="' + (sx(gda.stationIn) + 8).toFixed(1) + '" y="' + (uy(airAff) - 3).toFixed(1) + '" font-size="7.5" font-weight="700" fill="#0369a1">' + esc(t("Air ", "Aire ", "Кнопка ")) + esc(fmtIn(gda.stationIn)) + '*</text>' +
      '</g>' +
      '<text x="' + ox + '" y="' + (oy + TH * S + 22) + '" text-anchor="start" font-size="9" font-weight="700" fill="#334155">' + esc(t('← North (126-1/4" N)', '← Norte (126-1/4" N)', '← Север (126-1/4")')) + '</text>' +
      '<text x="' + hingeX.toFixed(1) + '" y="' + (oy + TH * S + 22) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">' + esc(t('SE Corner = Tape 0" Hinge', 'Esquina SE = Cinta 0" Bisagra', 'Угол ЮВ = Рулетка 0"')) + '</text>' +
      '<text x="' + (ox + WT * S).toFixed(1) + '" y="' + (oy + TH * S + 22) + '" text-anchor="end" font-size="9" font-weight="700" fill="#334155">' + esc(t('SW Rear Door (147" W) →', 'Puerta Sur (147" O) →', 'Задняя дверь (147") →')) + '</text>' +
    '</svg></div>';
  }

  /* KE-03 SVG: 1:1 END-TO-END ROUTE FROM DINING SUBPANEL RISER -> ATTIC JB-KIT-WEST -> WEST TILE WALL (#3, #7, #8) */
  function renderEndToEndWestSvg() {
    var S = 4.0, ox = 210, oy = 38, W = 66.25, H = 121.5, AH = 24.0, TH = H + AH;
    function wx(stIn) { return ox + stIn * S; }
    function wy(affIn) { return oy + (TH - affIn) * S; }
    var svgW = Math.round(ox + W * S + 96), svgH = Math.round(oy + TH * S + 44);
    var w1 = devById("W1"), w2 = devById("W2"), rg1 = devById("RG-1"), hd1 = devById("HD-1");
    var w1Aff = effAff(w1), w2Aff = effAff(w2), rgAff = effAff(rg1), hdAff = effAff(hd1);
    var c3 = cirByNum(3), c7 = cirByNum(7), c8 = cirByNum(8);
    var subX = 52, jbW = 33.0;

    var orth3Pts = [
      subX.toFixed(1) + "," + wy(77).toFixed(1),
      subX.toFixed(1) + "," + wy(136).toFixed(1),
      wx(jbW).toFixed(1) + "," + wy(136).toFixed(1),
      wx(w1.stationIn).toFixed(1) + "," + wy(136).toFixed(1),
      wx(w1.stationIn).toFixed(1) + "," + wy(w1Aff).toFixed(1),
      wx(w1.stationIn).toFixed(1) + "," + wy(50).toFixed(1),
      wx(w2.stationIn).toFixed(1) + "," + wy(50).toFixed(1),
      wx(w2.stationIn).toFixed(1) + "," + wy(w2Aff).toFixed(1)
    ].join(" ");
    var orth7Pts = [
      (subX + 6).toFixed(1) + "," + wy(77).toFixed(1),
      (subX + 6).toFixed(1) + "," + wy(132).toFixed(1),
      wx(jbW).toFixed(1) + "," + wy(132).toFixed(1),
      wx(24).toFixed(1) + "," + wy(132).toFixed(1),
      wx(24).toFixed(1) + "," + wy(rgAff).toFixed(1),
      wx(rg1.stationIn).toFixed(1) + "," + wy(rgAff).toFixed(1)
    ].join(" ");
    var orth8Pts = [
      (subX + 12).toFixed(1) + "," + wy(77).toFixed(1),
      (subX + 12).toFixed(1) + "," + wy(128).toFixed(1),
      wx(jbW).toFixed(1) + "," + wy(128).toFixed(1),
      wx(hd1.stationIn).toFixed(1) + "," + wy(128).toFixed(1),
      wx(hd1.stationIn).toFixed(1) + "," + wy(hdAff).toFixed(1)
    ].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("KE-03 Complete End-to-End Route from Dining Subpanel to Attic JB-KIT-WEST and West Range Wall", "KE-03 Ruta Completa desde Subtablero Comedor a JB-KIT-WEST y Muro Oeste de Estufa", "KE-03 Полная трасса от щита к JB-KIT-WEST и западной стене")) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(t('WEST RANGE WALL (66-1/4") · ← S | N → · COMPLETE ROUTE FROM SUBPANEL', 'MURO OESTE ESTUFA (66-1/4") · ← S | N → · RUTA COMPLETA DESDE SUBTABLERO', 'ЗАПАДНАЯ СТЕНА ПЛИТЫ (66-1/4") · ← Ю | С → · ТРАССА ОТ ЩИТА')) + '</text>' +
      /* Continuous Attic Trunk Band Across Origin + West Wall */
      '<rect x="20" y="' + wy(TH).toFixed(1) + '" width="' + (svgW - 44).toFixed(1) + '" height="' + (AH * S).toFixed(1) + '" fill="#eef2ff" stroke="#4338ca" stroke-width="1.8" stroke-dasharray="6 3"/>' +
      '<text x="28" y="' + (wy(TH) + 12).toFixed(1) + '" font-size="7.7" font-weight="800" fill="#312e81">' + esc(t("ATTIC ZONE (121-1/2\"+ AFF · >=1-1/2\" BELOW FLAT ROOF · 0 ROOF SCREWS · SUBPANEL -> JB-KIT-WEST)", "ZONA ÁTICO (121-1/2\"+ AFF · >=1-1/2\" BAJO TECHO · 0 TORNILLOS · SUBTABLERO -> JB-KIT-WEST)", "ЗОНА ЧЕРДАКА (121-1/2\"+ · >=1-1/2\" ОТ КРОВЛИ · ЩИТ -> JB-KIT-WEST)")) + '</text>' +
      /* Left Origin Column: Dining Subpanel + 77"–121.5" Armored East Riser */
      '<rect x="24" y="' + wy(121.5).toFixed(1) + '" width="72" height="' + ((121.5 - 77) * S).toFixed(1) + '" fill="#fef3c7" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="5 3"/>' +
      '<text x="60" y="' + wy(102).toFixed(1) + '" text-anchor="middle" font-size="7.1" font-weight="800" fill="#991b1b">' + esc(t('77"–121.5" RISER', 'SUBIDA 77"–121.5"', 'СТОЯК 77"–121.5"')) + '</text>' +
      '<text x="60" y="' + wy(94).toFixed(1) + '" text-anchor="middle" font-size="6.9" font-weight="800" fill="#b45309">' + esc(t('1/16" PLATES', 'PLACAS 1/16"', 'ПЛАСТИНЫ 1/16"')) + '</text>' +
      '<rect x="24" y="' + wy(77).toFixed(1) + '" width="72" height="' + (24 * S).toFixed(1) + '" fill="#fee2e2" stroke="#b91c1c" stroke-width="2.2"/>' +
      '<text x="60" y="' + wy(68).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#991b1b">' + esc(t("DINING", "SUBTABLERO", "ЩИТ")) + '</text>' +
      '<text x="60" y="' + wy(60).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#991b1b">' + esc(t("SUBPANEL", "COMEDOR", "СТОЛОВОЙ")) + '</text>' +
      '<text x="60" y="' + wy(56).toFixed(1) + '" text-anchor="middle" font-size="6.9" font-weight="700" fill="#7f1d1d">#3 · #7 · #8</text>' +
      /* West Tile Wall (1:1 S = 4.0) */
      '<rect x="' + ox + '" y="' + wy(H).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f0fdfa" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + wx(28).toFixed(1) + '" y="' + wy(121.5).toFixed(1) + '" width="' + (10 * S).toFixed(1) + '" height="' + (43.5 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.6"/>' +
      '<text x="' + wx(33).toFixed(1) + '" y="' + wy(112).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#334155">' + esc(t('6" Duct Chase', 'Canal Ducto 6"', 'Канал 6"')) + '</text>' +
      '<rect x="' + wx(18).toFixed(1) + '" y="' + wy(78).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (10.5 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.8"/>' +
      '<text x="' + wx(33).toFixed(1) + '" y="' + wy(71.5).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#0f172a">' + esc(t("Zephyr Hood", "Campana Zephyr", "Вытяжка Zephyr")) + '</text>' +
      '<rect x="' + wx(0).toFixed(1) + '" y="' + wy(36).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#ffffff" stroke="#475569" stroke-width="1.3"/>' +
      '<rect x="' + wx(18).toFixed(1) + '" y="' + wy(36).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>' +
      '<text x="' + wx(33).toFixed(1) + '" y="' + wy(22).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#92400e">' + esc(t('30" Viking (1" P30TII)', 'Estufa Viking 30" (1" P30TII)', 'Плита Viking 30" (1" P30TII)')) + '</text>' +
      '<rect x="' + wx(27.5).toFixed(1) + '" y="' + wy(5.5).toFixed(1) + '" width="12" height="10" rx="2" fill="#f59e0b" stroke="#78350f" stroke-width="1.2"/>' +
      '<rect x="' + wx(48).toFixed(1) + '" y="' + wy(36).toFixed(1) + '" width="' + (18.25 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#ffffff" stroke="#475569" stroke-width="1.3"/>' +
      /* End-to-End Polylines */
      '<polyline class="u4-orth-route" points="' + orth3Pts + '" fill="none" stroke="#ca8a04" stroke-width="2.6"/>' +
      '<polyline class="u4-orth-route" points="' + orth7Pts + '" fill="none" stroke="#475569" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + orth8Pts + '" fill="none" stroke="#be123c" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<rect x="' + (wx(jbW) - 82).toFixed(1) + '" y="' + (wy(132) - 9.5).toFixed(1) + '" width="164" height="19" rx="4" fill="#ffffff" stroke="#4338ca" stroke-width="1.8"/>' +
      '<text x="' + wx(jbW).toFixed(1) + '" y="' + (wy(132) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#312e81">JB-KIT-WEST (4-11/16" 42ci · #3,#7,#8)</text>' +
      firestopDotSvg(wx(w1.stationIn), wy(H), '9"N') +
      firestopDotSvg(wx(24), wy(H), '24"N') +
      firestopDotSvg(wx(hd1.stationIn), wy(H), '35"N') +
      wirePillSvg(wx(33), wy(53), t("#3 W-COUNTER · 12/2 YELLOW (20A) · ~" + c3.cutFt + " ft", "#3 CUBIERTA OESTE · 12/2 AMARILLO (20A) · ~" + c3.cutFt + " ft", "#3 СТОЛЕШН. ЗАПАД · 12/2 ЖЁЛТЫЙ · ~" + c3.cutFt + " ft"), true) +
      wirePillSvg(wx(14), wy(97), t("#7 VIKING · 14/2 WHITE · ~" + c7.cutFt + " ft", "#7 VIKING · 14/2 BLANCO · ~" + c7.cutFt + " ft", "#7 VIKING · 14/2 БЕЛЫЙ · ~" + c7.cutFt + " ft"), false) +
      wirePillSvg(wx(52), wy(105), t("#8 HOOD · 14/2 WHITE · ~" + c8.cutFt + " ft + BRLWCS", "#8 CAMPANA · 14/2 BLANCO · ~" + c8.cutFt + " ft + BRLWCS", "#8 ВЫТЯЖКА · 14/2 БЕЛЫЙ · ~" + c8.cutFt + " ft + BRLWCS"), false) +
      '<g class="u4k-dev" data-dev-id="W1" data-station-in="' + w1.stationIn + '" data-aff-in="' + w1Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + wx(w1.stationIn).toFixed(1) + '" cy="' + wy(w1Aff).toFixed(1) + '" r="8.5" fill="#3b82f6" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + wx(w1.stationIn).toFixed(1) + '" y="' + (wy(w1Aff) - 11).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#1e3a8a">W1 #3 (' + esc(fmtIn(w1.stationIn)) + ' · ' + esc(t('~1" ring', 'anillo ~1"', 'кольцо ~1"')) + ')</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="W2" data-station-in="' + w2.stationIn + '" data-aff-in="' + w2Aff + '" style="cursor:pointer;">' +
        '<circle cx="' + wx(w2.stationIn).toFixed(1) + '" cy="' + wy(w2Aff).toFixed(1) + '" r="8.5" fill="#3b82f6" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + wx(w2.stationIn).toFixed(1) + '" y="' + (wy(w2Aff) - 11).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#1e3a8a">W2 #3 (' + esc(fmtIn(w2.stationIn)) + ' · ' + esc(t('~1" ring', 'anillo ~1"', 'кольцо ~1"')) + ')</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="RG-1" data-station-in="' + rg1.stationIn + '" data-aff-in="' + rgAff + '" style="cursor:pointer;">' +
        '<circle cx="' + wx(rg1.stationIn).toFixed(1) + '" cy="' + wy(rgAff).toFixed(1) + '" r="8" fill="#9333ea" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + (wx(rg1.stationIn) + 11).toFixed(1) + '" y="' + (wy(rgAff) + 3).toFixed(1) + '" font-size="8" font-weight="800" fill="#581c87">RG-1 #7 (3" P30TII)</text>' +
      '</g>' +
      '<g class="u4k-dev" data-dev-id="HD-1" data-station-in="' + hd1.stationIn + '" data-aff-in="' + hdAff + '" style="cursor:pointer;">' +
        '<rect x="' + (wx(hd1.stationIn) - 7).toFixed(1) + '" y="' + (wy(hdAff) - 10).toFixed(1) + '" width="14" height="20" rx="3" fill="#be123c" stroke="#ffffff" stroke-width="1.8"/>' +
        '<text x="' + (wx(hd1.stationIn) + 11).toFixed(1) + '" y="' + (wy(hdAff) + 3).toFixed(1) + '" font-size="8" font-weight="800" fill="#9f1239">HD-1 #8 (2"×3" ~1")</text>' +
      '</g>' +
      '<text x="' + ox + '" y="' + (oy + TH * S + 20) + '" text-anchor="start" font-size="8.3" font-weight="800" fill="#b91c1c">' + esc(t('← South Step 0" (0 Shims)', '← Escalón Sur 0" (0 Calzas)', '← Южный уступ 0"')) + '</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + TH * S + 20) + '" text-anchor="end" font-size="8.3" font-weight="700" fill="#334155">' + esc(t('North 66-1/4" →', 'Norte 66-1/4" →', 'Север 66-1/4" →')) + '</text>' +
    '</svg></div>';
  }

  /* KE-04 SVG: 1:1 END-TO-END ROUTE FROM DINING SUBPANEL #9 -> NORTH SW-ENTRY -> ATTIC JB-KIT-LIGHT -> ALL 4 LIGHT LOADS */
  function renderEndToEndNorthSvg() {
    var S = 3.5, ox = 42, oy = 38, W = 115.5, H = 121.5, AH = 25.0, TH = H + AH;
    function nx(stIn) { return ox + (W - stIn) * S; }
    function ny(affIn) { return oy + (TH - affIn) * S; }
    var svgW = Math.round(ox + W * S + 160), svgH = Math.round(oy + TH * S + 44);
    var swE = devById("SW-ENTRY");
    var swAff = effAff(swE);
    var c9 = cirByNum(9);
    var subX = ox + W * S + 68;

    /* Unbroken #9 Homerun: Subpanel #9 -> East Riser -> North SW-ENTRY */
    var hr9Pts = [
      subX.toFixed(1) + "," + ny(77).toFixed(1),
      subX.toFixed(1) + "," + ny(138).toFixed(1),
      nx(swE.stationIn - 2).toFixed(1) + "," + ny(138).toFixed(1),
      nx(swE.stationIn - 2).toFixed(1) + "," + ny(swAff).toFixed(1)
    ].join(" ");
    /* 3 Switched Legs UP from SW-ENTRY -> Attic JB-KIT-LIGHT -> L1-MAIN, PEND-1/2, E-U2 */
    var swToJbPts = [
      nx(swE.stationIn + 2).toFixed(1) + "," + ny(swAff).toFixed(1),
      nx(swE.stationIn + 2).toFixed(1) + "," + ny(131.5).toFixed(1),
      nx(36).toFixed(1) + "," + ny(131.5).toFixed(1)
    ].join(" ");
    var jbToLoadsPts = [
      nx(36).toFixed(1) + "," + ny(131.5).toFixed(1),
      nx(96).toFixed(1) + "," + ny(131.5).toFixed(1)
    ].join(" ");
    var jbToEu2Pts = [
      nx(40).toFixed(1) + "," + ny(131.5).toFixed(1),
      nx(40).toFixed(1) + "," + ny(127).toFixed(1),
      (subX - 38).toFixed(1) + "," + ny(127).toFixed(1),
      (subX - 38).toFixed(1) + "," + ny(55).toFixed(1)
    ].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("KE-04 Complete End-to-End Lighting Route 9 from Dining Subpanel to SW-ENTRY, JB-KIT-LIGHT, and 4 Loads", "KE-04 Ruta Completa de Iluminación #9 desde Subtablero a SW-ENTRY, JB-KIT-LIGHT y 4 Cargas", "KE-04 Полная трасса освещения #9 от щита к SW-ENTRY, JB-KIT-LIGHT и 4 нагрузкам")) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(t('NORTH WALL (115-1/2") · ← W | E → · COMPLETE #9 ROUTE FROM SUBPANEL', 'MURO NORTE (115-1/2") · ← O | E → · RUTA COMPLETA #9 DESDE SUBTABLERO', 'СЕВЕРНАЯ СТЕНА (115-1/2") · ← З | В → · ПОЛНАЯ ТРАССА #9 ОТ ЩИТА')) + '</text>' +
      /* Attic Zone Band */
      '<rect x="' + ox + '" y="' + ny(TH).toFixed(1) + '" width="' + (svgW - ox - 20).toFixed(1) + '" height="' + (AH * S).toFixed(1) + '" fill="#eef2ff" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="6 3"/>' +
      '<text x="' + (ox + 8) + '" y="' + (ny(TH) + 12).toFixed(1) + '" font-size="7.6" font-weight="800" fill="#115e59">' + esc(t("ATTIC ZONE (121-1/2\"+ AFF · >=1-1/2\" BELOW FLAT ROOF · PAIRED PER-LEG WAGOS IN JB-KIT-LIGHT)", "ZONA ÁTICO (121-1/2\"+ AFF · >=1-1/2\" BAJO TECHO · WAGOS PAREADOS POR RAMA EN JB-KIT-LIGHT)", "ЗОНА ЧЕРДАКА (121-1/2\"+ · >=1-1/2\" ОТ КРОВЛИ · ПАРНЫЕ WAGO В JB-KIT-LIGHT)")) + '</text>' +
      /* North Wall Shell */
      '<rect x="' + ox + '" y="' + ny(H).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      /* Right Side: Adjacent East Wall Strip w/ Dining Subpanel #9 + E-U2 Whip */
      '<rect x="' + (subX - 28).toFixed(1) + '" y="' + ny(121.5).toFixed(1) + '" width="68" height="' + ((121.5 - 77) * S).toFixed(1) + '" fill="#fef3c7" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="4 3"/>' +
      '<rect x="' + (subX - 28).toFixed(1) + '" y="' + ny(77).toFixed(1) + '" width="68" height="' + (24 * S).toFixed(1) + '" fill="#fee2e2" stroke="#b91c1c" stroke-width="2"/>' +
      '<text x="' + (subX + 6).toFixed(1) + '" y="' + ny(67).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#991b1b">' + esc(t("SUBPANEL #9", "SUBTABLERO #9", "ЩИТ #9")) + '</text>' +
      '<text x="' + (subX + 6).toFixed(1) + '" y="' + ny(59).toFixed(1) + '" text-anchor="middle" font-size="6.8" font-weight="700" fill="#7f1d1d">' + esc(t('53"–121.5" ARMOR', 'PLACAS 53"–121.5"', 'ЗАЩИТА 53"–121.5"')) + '</text>' +
      /* Polylines */
      '<polyline class="u4-orth-route" points="' + hr9Pts + '" fill="none" stroke="#0f766e" stroke-width="2.6"/>' +
      '<polyline class="u4-orth-route" points="' + swToJbPts + '" fill="none" stroke="#0d9488" stroke-width="2.4" stroke-dasharray="6 3"/>' +
      '<polyline class="u4-orth-route" points="' + jbToLoadsPts + '" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + jbToEu2Pts + '" fill="none" stroke="#ca8a04" stroke-width="2.1" stroke-dasharray="4 3"/>' +
      /* JB-KIT-LIGHT & Load Badges */
      '<rect x="' + (nx(40) - 76).toFixed(1) + '" y="' + (ny(131.5) - 9.5).toFixed(1) + '" width="152" height="19" rx="4" fill="#ffffff" stroke="#0f766e" stroke-width="1.8"/>' +
      '<text x="' + nx(40).toFixed(1) + '" y="' + (ny(131.5) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#115e59">' + esc(t("JB-KIT-LIGHT (42ci · Paired Wagos)", "JB-KIT-LIGHT (42ci · Wagos Pareados)", "JB-KIT-LIGHT (42ci · Парные Wago)")) + '</text>' +
      '<circle cx="' + nx(74).toFixed(1) + '" cy="' + ny(131.5).toFixed(1) + '" r="7" fill="#fef08a" stroke="#ca8a04" stroke-width="1.6"/>' +
      '<text x="' + nx(74).toFixed(1) + '" y="' + (ny(131.5) - 10).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#713f12">L1-MAIN</text>' +
      '<circle cx="' + nx(98).toFixed(1) + '" cy="' + ny(131.5).toFixed(1) + '" r="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + nx(98).toFixed(1) + '" y="' + (ny(131.5) - 10).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#075985">PEND-1/2 (75"/99"*)</text>' +
      '<circle cx="' + (subX - 38).toFixed(1) + '" cy="' + ny(55).toFixed(1) + '" r="6.5" fill="#fef08a" stroke="#ca8a04" stroke-width="1.6"/>' +
      '<text x="' + (subX - 34).toFixed(1) + '" y="' + (ny(55) + 14).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#92400e">' + esc(t('E-U2 Whip 36"–48"N', 'Látigo E-U2 36"–48"N', 'Вывод E-U2 36"–48"')) + '</text>' +
      firestopDotSvg(nx(swE.stationIn), ny(H), '6"' + t("W", "O", "З")) +
      wirePillSvg(nx(56), ny(98), t("#9 WHITE 14/2 · ~" + c9.cutFt + " ft (0ft 14/3; #12 JB-SMOKE-LT uses 14/3)", "#9 BLANCO 14/2 · ~" + c9.cutFt + " ft (0ft 14/3; #12 JB-SMOKE-LT usa 14/3)", "#9 БЕЛЫЙ 14/2 · ~" + c9.cutFt + " ft (14/3 на #12 JB-SMOKE-LT)"), false) +
      wirePillSvg(nx(56), ny(80), t("SW-ENTRY (>=54ci): 1×415 Hot · 3×412 Sw · 1×415 N · 2×415+6\" Gnd", "SW-ENTRY (>=54ci): 1×415 Fase · 3×412 Reg · 1×415 N · 2×415+6\" Tierra", "SW-ENTRY (>=54ci): 1×415 Фаза · 3×412 Вых · 1×415 N · 2×415+6\" Земля"), false) +
      wirePillSvg(nx(56), ny(63), "JB-KIT-LIGHT: 2× 221-413 PEND (1->2) · 2–4× 221-412 L1/E-U2 (1->1)", false) +
      '<g class="u4k-dev" data-dev-id="SW-ENTRY" data-station-in="' + swE.stationIn + '" data-aff-in="' + swAff + '" style="cursor:pointer;">' +
        '<rect x="' + (nx(swE.stationIn) - 15).toFixed(1) + '" y="' + (ny(swAff) - 9).toFixed(1) + '" width="30" height="18" rx="4" fill="#0f766e" stroke="#ffffff" stroke-width="2"/>' +
        '<text x="' + (nx(swE.stationIn) - 20).toFixed(1) + '" y="' + (ny(swAff) + 4).toFixed(1) + '" text-anchor="end" font-size="8.4" font-weight="800" fill="#115e59">SW-ENTRY #9 (' + esc(fmtIn(swE.stationIn)) + ' ' + esc(t("W of NE", "O de NE", "от СВ")) + ' · ' + esc(shortTapeH(swAff)) + ')</text>' +
      '</g>' +
      '<text x="' + ox + '" y="' + (oy + TH * S + 20) + '" text-anchor="start" font-size="9.0" font-weight="700" fill="#334155">' + esc(t('← West Corner (115-1/2")', '← Esquina Oeste (115-1/2")', '← Западный угол (115-1/2")')) + '</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + TH * S + 20) + '" text-anchor="end" font-size="9.0" font-weight="800" fill="#15803d">' + esc(t('NE Corner = Tape 0" →', 'Esquina NE = Cinta 0" →', 'СВ угол = Рулетка 0" →')) + '</text>' +
    '</svg></div>';
  }

  /* KE-05 SVG: Visual Wago 221 / Pressure-Plate / 53"-121.5" Riser Armor & 12-Point Photo Gate */
  function renderKe05WagoPhotosSvg() {
    var S = 3.6, ox = 56, oy = 46;
    function kx(xIn) { return ox + xIn * S; }
    function ky(yIn) { return oy + (yIn - 108.0) * S; }
    var svgW = 660, svgH = 546;
    var polyPts = [
      kx(31.5).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(174).toFixed(1),
      kx(31.5).toFixed(1) + "," + ky(174).toFixed(1)
    ].join(" ");
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("KE-05 Subpanel 9-Tail Coils, 53-121.5 Riser Armor, and Pre-Drywall Photo Gate", "KE-05 9 Puntas en Subtablero, Placas 53-121.5 y Filtro Fotográfico Pre-Tablaroca", "KE-05 9 бухт у щита, защита 53-121.5 и 12 проверок с фото")) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2 - 14).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.0" font-weight="800" fill="#0f172a">' + esc(t('KE-05 · WAGO 221 QA, 53"–121.5" RISER ARMOR & PRE-DRYWALL PHOTO GATE', 'KE-05 · CONTROL WAGO 221, PLACAS 53"–121.5" Y FILTRO DE FOTOS PRE-TABLAROCA', 'KE-05 · ПРОВЕРКА WAGO 221, ПЛАСТИНЫ 53"–121.5" И ФОТОКОНТРОЛЬ')) + '</text>' +
      '<polygon points="' + polyPts + '" fill="#ffffff" stroke="#0f172a" stroke-width="3"/>' +
      '<rect x="' + (kx(147) - 16).toFixed(1) + '" y="' + ky(206.5).toFixed(1) + '" width="26" height="' + (14.5 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="2.6"/>' +
      '<text x="' + kx(90).toFixed(1) + '" y="' + ky(131).toFixed(1) + '" text-anchor="middle" font-size="9.8" font-weight="800" fill="#0f172a">' + esc(t('9 TAGGED 36" COILS + 53"–121.5" 1/16" RISER PLATES', '9 PUNTAS ROTULADAS 36" + PLACAS 1/16" EN 53"–121.5"', '9 БУХТ 36" + ПЛАСТИНЫ 1/16" НА 53"–121.5"')) + '</text>' +
      wirePillSvg(kx(90), ky(146), t("5× YELLOW 12/2: #1(18') #2(30') #3(44') #4(16') #5(28')", "5× AMARILLO 12/2: #1(18') #2(30') #3(44') #4(16') #5(28')", "5× ЖЁЛТЫЙ 12/2: #1(18') #2(30') #3(44') #4(16') #5(28')"), true) +
      wirePillSvg(kx(90), ky(161), t("4× WHITE 14/2: #6(28') #7(38') #8(34') #9(62') · 0 Twist Nuts", "4× BLANCO 14/2: #6(28') #7(38') #8(34') #9(62') · 0 Con. Rosca", "4× БЕЛЫЙ 14/2: #6(28') #7(38') #8(34') #9(62') · Без скруток"), false) +
      wirePillSvg(kx(90), ky(176), t("Wago 221 = 7/16\" (11mm) · Slim GFCI = 1/2\" Clamp (0 Backstabs)", "Wago 221 = 7/16\" (11mm) · GFCI = 1/2\" Placa (0 Inserción)", "Wago 221 = 11 мм · УЗО = 1/2\" пластина"), false) +
      '<g><rect x="' + (kx(122) - 62).toFixed(1) + '" y="' + (ky(198) - 10).toFixed(1) + '" width="124" height="20" rx="10" fill="#0f172a"/><text x="' + kx(122).toFixed(1) + '" y="' + (ky(198) + 3.5).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#ffffff">' + esc(t('East: 24"/48" + Riser Plates', 'Este: 24"/48" + Placas 1/16"', 'Восток: 24"/48" + пластины')) + '</text></g>' +
      '<g><rect x="' + (kx(86) - 60).toFixed(1) + '" y="' + (ky(222) - 10).toFixed(1) + '" width="120" height="20" rx="10" fill="#0f172a"/><text x="' + kx(86).toFixed(1) + '" y="' + (ky(222) + 3.5).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#ffffff">' + esc(t('South: JB-SOUTH + Dry 2G', 'Sur: JB-SOUTH + Caja 2G', 'Юг: JB-SOUTH + коробка 2G')) + '</text></g>' +
      '<g><rect x="' + (kx(24) - 58).toFixed(1) + '" y="' + (ky(204) - 10).toFixed(1) + '" width="116" height="20" rx="10" fill="#0f172a"/><text x="' + kx(24).toFixed(1) + '" y="' + (ky(204) + 3.5).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#ffffff">' + esc(t('West: JB-WEST + ~1" Rings', 'Oeste: JB-WEST + Anillos ~1"', 'Запад: JB-WEST + кольца ~1"')) + '</text></g>' +
      '<g><rect x="' + (kx(116) - 60).toFixed(1) + '" y="' + (ky(116) - 10).toFixed(1) + '" width="120" height="20" rx="10" fill="#0f172a"/><text x="' + kx(116).toFixed(1) + '" y="' + (ky(116) + 3.5).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#ffffff">' + esc(t('North: SW-ENTRY + 9 Coils', 'Norte: SW-ENTRY + 9 Puntas', 'Север: SW-ENTRY + 9 бухт')) + '</text></g>' +
      compassRoseSvg(svgW - 42, 34) +
    '</svg></div>';
  }

  /* Interactive Cable Map (#step=circuits) — Preserves Exact 1:1 Pin Geometry for E2E Parity */
  function renderKitchenFloorSvg(mode) {
    var S = 3.6, ox = 56, oy = 46;
    function kx(xIn) { return ox + xIn * S; }
    function ky(yIn) { return oy + (yIn - 108.0) * S; }
    var svgW = 660, svgH = 546;

    var polyPts = [
      kx(31.5).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(108).toFixed(1),
      kx(147).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(234).toFixed(1),
      kx(0).toFixed(1) + "," + ky(174).toFixed(1),
      kx(31.5).toFixed(1) + "," + ky(174).toFixed(1)
    ].join(" ");

    var focus = state.activeFocusId;
    var routesSvg = "";
    var cList = state.circuitFilter === "ALL"
      ? CIRCUITS
      : CIRCUITS.filter(function (c) { return String(c.num) === String(state.circuitFilter); });
    cList.forEach(function (c) {
      if (!Array.isArray(c.waypointsIn) || c.waypointsIn.length < 2) return;
      var dash = (c.num !== 1 && c.num !== 4) ? ' stroke-dasharray="7 4"' : '';
      var pts = c.waypointsIn.map(function (pt) {
        return kx(pt[0]).toFixed(1) + "," + ky(pt[1]).toFixed(1);
      }).join(" ");
      routesSvg += '<polyline class="u4-orth-route" data-route-cir="' + c.num + '" points="' + pts + '" fill="none" stroke="' + c.color + '" stroke-width="2.6"' + dash + '/>';
    });

    var pinsSvg = "";
    DEVICES.forEach(function (d) {
      if (mode === "circuits" && state.circuitFilter !== "ALL" && String(d.cir) !== String(state.circuitFilter)) return;
      var cx = kx(d.xIn), cy = ky(d.yIn);
      var drawX = d.id === "GD-R" ? cx - 22 : cx;
      var isSel = state.selectedDevice === d.id || focus === d.id;
      var col = d.hold ? "#b45309" : "#0f766e";
      pinsSvg += '<g class="u4k-dev" data-dev-id="' + esc(d.id) + '" data-station-in="' + d.stationIn + '" data-aff-in="' + effAff(d) + '" data-x-in="' + d.xIn + '" data-y-in="' + d.yIn + '" style="cursor:pointer;">' +
        '<circle cx="' + drawX.toFixed(1) + '" cy="' + cy.toFixed(1) + '" r="' + (isSel ? 14 : 11) + '" fill="' + (isSel ? col : "#ffffff") + '" stroke="' + col + '" stroke-width="' + (isSel ? 3.2 : 2.2) + '"/>' +
        '<text x="' + drawX.toFixed(1) + '" y="' + (cy + 3.2).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" font-family="ui-monospace,monospace" fill="' + (isSel ? "#ffffff" : "#0f172a") + '">' + esc(d.id) + '</text>' +
      '</g>';
    });

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(t("1:1 Kitchen Cable Map", "Mapa de Cables 1:1 de Cocina", "Карта кабелей кухни 1:1")) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<polygon points="' + polyPts + '" fill="#ffffff" stroke="#0f172a" stroke-width="3"/>' +
      '<rect x="' + (kx(147) - 10).toFixed(1) + '" y="' + ky(206.5).toFixed(1) + '" width="24" height="' + (14.5 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="2.4"/>' +
      '<rect x="' + (kx(60) - 52).toFixed(1) + '" y="' + (ky(145) - 18).toFixed(1) + '" width="104" height="18" rx="4" fill="#eef2ff" stroke="#4338ca" stroke-width="1.5"/>' +
      '<text x="' + kx(60).toFixed(1) + '" y="' + (ky(145) - 6).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#312e81">JB-KIT-WEST (42ci)</text>' +
      '<rect x="' + (kx(95) - 55).toFixed(1) + '" y="' + (ky(218) - 22).toFixed(1) + '" width="110" height="18" rx="4" fill="#eef2ff" stroke="#4338ca" stroke-width="1.5"/>' +
      '<text x="' + kx(95).toFixed(1) + '" y="' + (ky(218) - 10).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#312e81">JB-KIT-SOUTH (42ci)</text>' +
      '<rect x="' + (kx(115) - 52).toFixed(1) + '" y="' + (ky(135) - 18).toFixed(1) + '" width="104" height="18" rx="4" fill="#ecfdf5" stroke="#0f766e" stroke-width="1.5"/>' +
      '<text x="' + kx(115).toFixed(1) + '" y="' + (ky(135) - 6).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#115e59">JB-KIT-LIGHT (42ci)</text>' +
      routesSvg +
      pinsSvg +
      compassRoseSvg(svgW - 42, 34) +
    '</svg></div>';
  }

  function renderStepVisual(st) {
    var mode = st.svgMode;
    var svg = "";
    if (mode === "ke02-east-south") svg = renderUnfoldedEastSouthSvg();
    else if (mode === "ke03-west") svg = renderEndToEndWestSvg();
    else if (mode === "ke04-north") svg = renderEndToEndNorthSvg();
    else if (mode === "ke05-wago-photos") svg = renderKe05WagoPhotosSvg();
    else svg = renderKe01OverviewSvg();

    if (st.photoAsset) {
      svg += '<details style="margin-top:8px;"><summary style="cursor:pointer;font-size:0.84rem;font-weight:700;color:#0f766e;padding:4px 0;">📷 ' +
        esc(t("Show real Unit 4 open-stud wall photo", "Ver foto real del muro abierto en Unidad 4", "Показать реальное фото открытой стены")) +
        ' ▾</summary><figure class="u4h-photo-card" style="margin:6px 0 0;"><img src="' + esc(st.photoAsset) + '" alt="' + esc(t(st.photoCapEn, st.photoCapEs, st.photoCapEn)) + '" loading="lazy" style="width:100%;max-height:340px;object-fit:cover;border-radius:8px;border:1px solid var(--line);"><figcaption style="font-size:0.78rem;color:var(--muted);margin-top:4px;">' + esc(t(st.photoCapEn, st.photoCapEs, st.photoCapEn)) + '</figcaption></figure></details>';
    }
    return svg;
  }

  function renderKitchenConnectionHandbook(forceOpen) {
    return '<details class="u4h-handbook-drawer u4h-card" id="u4KelecHandbook"' + (forceOpen ? " open" : "") + ' style="margin-top:10px;padding:10px 14px;">' +
      '<summary style="cursor:pointer;font-weight:800;font-size:0.9rem;color:#0f766e;">📘 ' +
        esc(t("Kitchen Electrical Connection & Wago Handbook ▾", "Manual de Conexiones Eléctricas y Palancas Wago 221 ▾", "Справочник соединений и клемм Wago 221 для кухни ▾")) +
      '</summary>' +
      '<div style="margin-top:8px;font-size:0.86rem;line-height:1.45;">' +
        '<ul style="margin:0 0 0 18px;padding:0;">' +
          '<li style="margin-bottom:6px;"><p style="margin:0 0 2px;"><strong>' + esc(t("1. Wago 221 Lever Splices (221-412 2p · 221-413 3p · 221-415 5p · Zero Twist Connectors):", "1. Empalmes Wago 221 (221-412 · 221-413 · 221-415 · Cero Conectores de Rosca):", "1. Рычажные клеммы Wago 221 (без скруток):")) + '</strong> ' +
            esc(t("Strip 7/16\" (11mm) to the side gauge, seat 1 wire per port to the clear top stop (0 bare wire outside), snap flat, and tug-test.", "Pelar 7/16\" (11mm) con la guía lateral hasta el tope transparente (0 cobre afuera, 1 cable por puerto) y jalar para probar.", "Зачистка 11 мм по шаблону до упора (1 провод на порт).")) + '</p><p style="margin:0;">' +
            esc(t("When >5 grounds meet (SW-ENTRY, JB-KIT-WEST/SOUTH = 7 grounds), bridge 2× Wago 221-415 with a 6\" solid bare jumper (#12 with 20A, #14 if 15A-only).", "Con >5 tierras (7 en SW-ENTRY y JB-KIT-WEST/SOUTH), une 2× Wago 221-415 mediante puente desnudo de 6\" (#12 con 20A, #14 solo 15A).", "При >5 землях соедините 2× Wago 221-415 перемычкой 6\".")) + '</p></li>' +
          '<li style="margin-bottom:6px;"><p style="margin:0 0 2px;"><strong>' + esc(t("2. Slim GFCI Back-Wire Pressure-Plate Clamps (E1, S1, W1, DW-L, GD-R):", "2. Mordazas de Placa en GFCI Delgados (E1, S1, W1, DW-L, GD-R):", "2. Винтовые прижимные пластины УЗО (E1, S1, W1, DW-L, GD-R):")) + '</strong> ' +
            esc(t("Strip 1/2\" straight copper under brass (Hot) & silver (Neutral) screw-driven pressure plates — ZERO push-in backstabs!", "Pelar 1/2\" recto bajo las placas atornilladas dorada y plateada — ¡cero inserción trasera!", "Зачистка 1/2\" под винтовые пластины (без самозажимов!).")) + '</p><p style="margin:0;">' +
            esc(t("LINE vs LOAD: E1->E2, S1->S2*, W1->W2; Under-Sink DW-L (#5 20A) & GD-R (#6 15A) are LINE-ONLY with yellow LOAD tape left ON.", "LINE vs LOAD: E1->E2, S1->S2*, W1->W2; bajo tarja DW-L (#5) y GD-R (#6) van SOLO EN LINE con cinta en LOAD.", "В E1/S1/W1 выход LOAD на вторую розетку; в DW-L и GD-R строго только LINE.")) + '</p></li>' +
          '<li style="margin-bottom:6px;"><p style="margin:0;"><strong>' + esc(t("3. TR Duplex Clockwise J-Hook (E2, S2*, W2, REF-1, RG-1):", "3. Contactos TR con Gancho J Horario (E2, S2*, W2, REF-1, RG-1):", "3. Розетки TR под винт по часовой стрелке:")) + '</strong> ' +
            esc(t("Wrap copper clockwise 3/4 turn on Brass and Silver screws. On 20A #4 REF-1, install a 15A TR Duplex (CEC 210.21(B)(3)) OR 20A Single 5-20R — NEVER a 15A single!", "Envuelve en sentido horario. En #4 REF-1 (20A) usa doble 15A TR o sencillo 20A 5-20R — ¡jamás sencillo 15A!", "Петля по часовой стрелке. На #4 REF-1 (20А) ставьте двойную 15А TR или 20А 5-20R.")) + '</p></li>' +
          '<li style="margin-bottom:6px;"><p style="margin:0 0 2px;"><strong>' + esc(t("4. Metal Box Bonding & 7-Box Attic Spine:", "4. Tierra en Cajas Metálicas y 7 Cajas en Ático:", "4. Заземление металлических коробок и 7 боксов чердака:")) + '</strong> ' +
            esc(t("Use UL 3/8\" NM clamps + green #10-32 ground screw with 6\" pigtail, and keep all 7 Attic J-Boxes (incl. JB-SMOKE-LT #12) at least 1-1/2\" below the flat roof deck (0 roof screws).", "Usa conectores NM 3/8\" + tornillo verde #10-32 con cola 6\" y mantén las 7 cajas de Ático (incl. JB-SMOKE-LT #12) al menos 1-1/2\" bajo el techo plano.", "Сальники 3/8\" + винт #10-32 с поводком 6\". Все 7 коробок чердака минимум 1-1/2\" ниже кровли.")) + '</p><p style="margin:0;">' +
            esc(t("Screw ordinary 1×2 wood furring guard strips into joists alongside exposed attic cables (standing at least as high as the cables; cable jacket provides electrical insulation).", "Fija listones de madera 1×2 sobre vigas junto a cables expuestos en ático (altura igual o mayor al cable; el forro del cable da el aislamiento eléctrico).", "Закрепите бруски 1×2 по балкам вдоль открытых кабелей чердака (не ниже кабеля; изоляцию даёт оболочка кабеля).")) + '</p></li>' +
          '<li><p style="margin:0;"><strong>' + esc(t("5. AFCI/GFCI Neutral Separation & 53\"–121-1/2\" Riser Armor:", "5. Separación de Neutros AFCI/GFCI y Placas 53\"–121-1/2\":", "5. Разделение нулей AFCI/GFCI и защита стояка 53\"–121-1/2\":")) + '</strong> ' +
            esc(t("NEVER share White neutrals across circuits (#5/#6 under sink or inside JB-KIT-*). Armor East 13\"–27-1/2\" N × 77\"–121-1/2\" AFF riser behind E-U2 80\"–86\" rail with 1/16\" steel plates.", "¡NUNCA compartas neutros blancos entre circuitos! Protege la subida Este 13\"–27-1/2\" N × 77\"–121-1/2\" AFF detrás del riel E-U2 con placas de acero 1/16\".", "Строго раздельные нули по всем линиям! Закройте стояк 77\"–121-1/2\" стальными пластинами 1/16\".")) + '</p></li>' +
        '</ul>' +
      '</div>' +
    '</details>';
  }

  function renderTopControls() {
    var pdfHref = state.lang === "es"
      ? "../../documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_ES.pdf"
      : "../../documents/kitchen/2026-11-30_U4_Kitchen_Walk-In-Electrical-Playbook_RevR9_EN.pdf";
    var datumSummary = state.floorDown
      ? t("Finished floor (AFF) · " + state.counterAff + "\" counters", "Piso terminado (AFF) · cubiertas " + state.counterAff + "\"", "Чистовой пол (AFF) · розетки " + state.counterAff + "\"")
      : t("Subfloor (+" + fmtIn(state.subfloorDeltaIn) + ") · " + state.counterAff + "\" counters", "Subpiso (+" + fmtIn(state.subfloorDeltaIn) + ") · cubiertas " + state.counterAff + "\"", "Черновой пол (+" + fmtIn(state.subfloorDeltaIn) + ") · розетки " + state.counterAff + "\"");

    var viewBar = '<div class="u4h-pill-group" role="tablist" aria-label="' + esc(t("Kitchen electrical plan views", "Vistas del plan eléctrico de cocina", "Режимы электроплана кухни")) + '">' +
      TABS.map(function (tb, idx) {
        return '<button type="button" class="u4h-pill' + (state.step === tb.id ? " is-active" : "") + '" role="tab" aria-selected="' + (state.step === tb.id ? "true" : "false") + '" data-step="' + tb.id + '">' + (idx + 1) + '. ' + esc(t(tb.en, tb.es, tb.ru)) + '</button>';
      }).join("") +
    '</div>';

    return '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Tape Rule:", "Regla de Cinta:", "Рулетка:")) + '</strong> ' + esc(datumSummary) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Reference ▾", "Opciones y Tablas ▾", "Опции и таблицы ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" class="u4h-pill' + (!state.floorDown ? " is-active" : "") + '" data-fl="bare">' + esc(t("Bare Subfloor (+" + fmtIn(state.subfloorDeltaIn) + ")", "Subpiso (+" + fmtIn(state.subfloorDeltaIn) + ")", "Черновой пол")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.floorDown ? " is-active" : "") + '" data-fl="done">' + esc(t("Finished Floor (AFF)", "Piso Terminado (AFF)", "Чистовой пол")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.counterAff === 44 ? " is-active" : "") + '" data-caff="44">44"</button>' +
          '<button type="button" class="u4h-pill' + (state.counterAff === 41 ? " is-active" : "") + '" data-caff="41">41" Alt</button>' +
          '<button type="button" class="u4h-pill' + (state.bilingualHuddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAllPbp ? " is-active" : "") + '" data-toggle-all-pbp="1">' + esc(state.showAllPbp ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 5 Steps", "Ver los 5 Pasos", "Все 5 шагов")) + '</button>' +
          '<button type="button" class="u4h-pill" data-open-handbook="1">📘 ' + esc(t("Wago & Connection Handbook", "Manual Wago y Conexiones", "Справочник Wago")) + '</button>' +
          '<button type="button" class="u4h-pill" data-u4-refresh="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<a class="u4h-btn is-primary" id="u4MasterPdfBtn" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ 5-Sheet Playbook PDF (KE-01..05)", "⬇ Guía 5 Hojas PDF (KE-01..05)", "⬇ PDF KE-01..05")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>' + viewBar;
  }

  function renderKitchenWireCards() {
    var c1 = cirByNum(1), c2 = cirByNum(2), c3 = cirByNum(3), c4 = cirByNum(4), c5 = cirByNum(5);
    var c6 = cirByNum(6), c7 = cirByNum(7), c8 = cirByNum(8), c9 = cirByNum(9);
    return '<div class="u4h-wire-cols">' +
      '<div class="u4h-wire-card is-yellow">' +
        '<div class="u4h-wire-head">' +
          '<span class="u4h-wire-badge is-yellow">' + esc(t("YELLOW 12/2 · 20A", "AMARILLO 12/2 · 20A", "ЖЁЛТЫЙ 12/2 · 20А")) + '</span>' +
          '<span class="u4h-wire-sub">' + esc(t("5 kitchen runs", "5 tramos cocina", "5 линий кухни")) + '</span>' +
        '</div>' +
        '<div class="u4h-circuit-row"><span><strong>#1</strong> ' + esc(t("East Counter", "Cubierta Este", "Восток")) + ' <span class="u4h-muted-inline">· ' + esc(t("2 outlets", "2 contactos", "2 роз.")) + '</span></span><span class="u4h-cut-pill">' + c1.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#2</strong> ' + esc(t("South Counter", "Cubierta Sur", "Юг")) + ' <span class="u4h-muted-inline">· ' + esc(t("2 outlets", "2 contactos", "2 роз.")) + '</span></span><span class="u4h-cut-pill">' + c2.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#3</strong> ' + esc(t("West Counter", "Cubierta Oeste", "Запад")) + ' <span class="u4h-muted-inline">· ' + esc(t("2 outlets", "2 contactos", "2 роз.")) + '</span></span><span class="u4h-cut-pill">' + c3.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#4</strong> ' + esc(t("Fridge", "Refrigerador", "Холодильник")) + ' <span class="u4h-muted-inline">· ' + esc(t("behind fridge", "atrás refri", "за холод.")) + '</span></span><span class="u4h-cut-pill">' + c4.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#5</strong> ' + esc(t("Dishwasher", "Lavavajillas", "Посудомойка")) + ' <span class="u4h-muted-inline">· ' + esc(t("under sink", "bajo tarja", "под мойкой")) + '</span></span><span class="u4h-cut-pill">' + c5.cutFt + ' ft</span></div>' +
      '</div>' +
      '<div class="u4h-wire-card is-white">' +
        '<div class="u4h-wire-head">' +
          '<span class="u4h-wire-badge is-white">' + esc(t("WHITE 14/2 · 15A", "BLANCO 14/2 · 15A", "БЕЛЫЙ 14/2 · 15А")) + '</span>' +
          '<span class="u4h-wire-sub">' + esc(t("4 kitchen runs", "4 tramos cocina", "4 линии кухни")) + '</span>' +
        '</div>' +
        '<div class="u4h-circuit-row"><span><strong>#6</strong> ' + esc(t("Disposal", "Triturador", "Измельчитель")) + ' <span class="u4h-muted-inline">· ' + esc(t("under sink", "bajo tarja", "под мойкой")) + '</span></span><span class="u4h-cut-pill">' + c6.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#7</strong> ' + esc(t("Gas Range", "Estufa Gas", "Газовая плита")) + ' <span class="u4h-muted-inline">· ' + esc(t("low behind range", "bajo atrás", "внизу за плитой")) + '</span></span><span class="u4h-cut-pill">' + c7.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#8</strong> ' + esc(t("Range Hood", "Campana", "Вытяжка")) + ' <span class="u4h-muted-inline">· ' + esc(t("above hood", "arriba campana", "над вытяжкой")) + '</span></span><span class="u4h-cut-pill">' + c8.cutFt + ' ft</span></div>' +
        '<div class="u4h-circuit-row"><span><strong>#9</strong> ' + esc(t("Kitchen Lights", "Luces Cocina", "Свет кухни")) + ' <span class="u4h-muted-inline">· ' + esc(t("entry 3-switch", "apagador triple", "3-кл. выкл.")) + '</span></span><span class="u4h-cut-pill">' + c9.cutFt + ' ft</span></div>' +
      '</div>' +
    '</div>';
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

  function renderSinglePlayByPlayStep(st, idx, total) {
    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">';
    html += '<div class="u4h-card-head"><div>' +
      '<div style="font-size:0.78rem;font-weight:700;color:#0f766e;margin-bottom:3px;">' +
        esc(t(st.badgeEn, st.badgeEs, st.badgeRu)) +
      '</div>' +
      '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
    '</div></div>';

    html += renderStepVisual(st);

    html += '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:12px;border-left:4px solid #15803d;">' +
      '<div class="u4h-info-title">' + esc(t("Where to Stand", "Dónde Pararte", "Где встать")) + '</div>' +
      '<div style="margin:2px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
    '</div>';

    html += '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
      '<div class="u4h-info-title">' + esc(t("Wire & Boxes for This Step", "Cables y Cajas de Este Paso", "Кабели и коробки этого шага")) + '</div>' +
      (st.grabWireCards ? renderKitchenWireCards() : "") +
      renderKvRows(st.grabRows) +
    '</div>';

    html += '<div data-crew-slot="actions" style="margin-top:12px;">' +
      '<h3 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Steps", "Pasos en Orden", "Пошагово")) + '</h3>';
    st.actions.forEach(function (act, actIdx) {
      var done = Boolean(state.checkedActions[act.id]);
      var active = state.activeFocusId === act.focus;
      html += '<div class="u4h-check-row" data-substep="' + esc(act.id) + '" data-focus="' + esc(act.focus) + '" style="display:flex;gap:10px;align-items:flex-start;padding:10px 12px;margin-bottom:8px;border:1px solid ' + (active ? "#0f766e" : "rgba(100,116,139,0.28)") + ';border-radius:8px;cursor:pointer;background:' + (done ? "rgba(15,118,110,0.08)" : "transparent") + ';">' +
        '<input type="checkbox" data-chk="' + esc(act.id) + '"' + (done ? " checked" : "") + ' style="margin-top:4px;width:18px;height:18px;flex-shrink:0;" aria-label="Step ' + (actIdx + 1) + '">' +
        '<div><strong>' + (actIdx + 1) + '.</strong> ' + bi(act.en, act.es, act.ru) + '</div>' +
      '</div>';
    });
    html += '</div>';

    html += '<div class="u4h-callout" data-crew-slot="guard" style="margin-top:10px;padding:10px 12px;border-radius:8px;border-left:4px solid #dc2626;background:rgba(220,38,38,0.07);">' +
      '<strong>' + esc(t("Watch Out:", "Cuidado:", "Внимание:")) + '</strong> ' +
      bi(st.guardEn, st.guardEs, st.guardRu) +
    '</div>';

    html += '<div class="u4h-info-box" data-crew-slot="check" style="margin-top:10px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;">' +
      '<p style="margin:0;flex:1 1 240px;"><strong>' + esc(t("Ready for Next Step:", "Listo cuando:", "Готово, когда:")) + '</strong> ' + bi(st.checkEn, st.checkEs, st.checkRu) + '</p>';
    if (!state.showAllPbp) {
      html += '<div style="display:flex;gap:8px;flex-wrap:wrap;">' +
        (idx > 0 ? '<button type="button" class="u4h-btn u4h-pager-btn is-prev" data-pbp-idx="' + (idx - 1) + '">← ' + esc(t("Step " + idx, "Paso " + idx, "Шаг " + idx)) + '</button>' : '') +
        (idx < total - 1
          ? '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-pbp-idx="' + (idx + 1) + '">' + esc(t("Done — Next: Step " + (idx + 2) + " →", "Listo — Siguiente: Paso " + (idx + 2) + " →", "Далее: Шаг " + (idx + 2) + " →")) + '</button>'
          : '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-pbp-idx="0">' + esc(t("Review From Step 1 ↺", "Revisar desde Paso 1 ↺", "К Шагу 1 ↺")) + '</button>') +
      '</div>';
    }
    html += '</div></section>';
    return html;
  }

  function renderPlayByPlayTab() {
    var steps = getPlayByPlaySteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.pbpIdx));
    var html = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Kitchen Electrical Walk-In Plan", "Plan Eléctrico Paso a Paso de Cocina", "Пошаговый план электрики кухни")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered walk-in steps">';
    steps.forEach(function (s, i) {
      var active = !state.showAllPbp && i === idx;
      html += '<button type="button" class="u4h-pill' + (active ? " is-active" : "") + '" data-pbp-idx="' + i + '">' +
        esc(t(s.pillEn, s.pillEs, s.pillRu)) +
      '</button>';
    });
    html += '</div></div>';

    if (state.showAllPbp) {
      steps.forEach(function (s, i) { html += renderSinglePlayByPlayStep(s, i, steps.length); });
    } else {
      html += renderSinglePlayByPlayStep(steps[idx], idx, steps.length);
    }
    html += renderKitchenConnectionHandbook(Boolean(state.handbookOpen));
    return html;
  }

  function renderBackToStepsStrip() {
    return '<div style="margin-bottom:10px;"><button type="button" class="u4h-btn is-primary" data-step="playbyplay">← ' +
      esc(t("Back to Walk-In Routes (KE-01–KE-05)", "Volver a Rutas Paso a Paso (KE-01–KE-05)", "Назад к маршрутам (KE-01–KE-05)")) +
    '</button></div>';
  }

  function renderWallsTab() {
    var html = renderBackToStepsStrip() + '<section class="u4h-card">' +
      '<h1 class="u4h-title">' + esc(t("Unfolded End-to-End Kitchen Wall Elevations & Box Coordinates", "Elevaciones Desplegadas de Principio a Fin y Coordenadas Exactas", "Развёртки стен кухни с полными маршрутами и привязками")) + '</h1>' +
      '<p class="u4h-sub">' + esc(t("East + South unfold side-by-side across the SE 0\" corner hinge, and West + North show the complete unbroken run from Dining Subpanel through Attic 42 cu in J-Boxes to every box.", "Este + Sur se despliegan juntos en la esquina SE 0\", y Oeste + Norte muestran la ruta continua desde el Subtablero Comedor vía cajas de Ático de 42 plg³ hasta cada caja.", "Восток + Юг развёрнуты по углу ЮВ 0\", а Запад и Север показывают полный путь от щита до каждой коробки.")) + '</p>' +
      '<div style="display:grid;gap:14px;margin-top:10px;">' +
        renderUnfoldedEastSouthSvg() +
        renderEndToEndWestSvg() +
        renderEndToEndNorthSvg() +
      '</div>' +
      '<h2 class="u4h-section-title" style="margin:18px 0 8px;">' + esc(t("13 Kitchen Rough-In Positions (Clockwise Order)", "13 Posiciones Eléctricas de Cocina (Orden Horario)", "13 точек электромонтажа кухни")) + '</h2>' +
      '<div style="overflow-x:auto;"><table class="u4h-table" style="width:100%;border-collapse:collapse;"><thead><tr>' +
        '<th>' + esc(t("Box & Circuit", "Caja y Circuito", "Код и линия")) + '</th>' +
        '<th>' + esc(t("Horizontal Tape", "Distancia Horizontal", "Горизонталь")) + '</th>' +
        '<th>' + esc(t("Vertical Height", "Altura Vertical", "Высота")) + '</th>' +
        '<th>' + esc(t("Box / Mud Ring, Termination Type & Wagos", "Caja / Anillo, Tipo de Conexión y Wagos", "Коробка / кольцо, клеммы и Wago")) + '</th>' +
      '</tr></thead><tbody>';
    DEVICES.forEach(function (d) {
      var hVal = effAff(d);
      html += '<tr data-row-dev="' + esc(d.id) + '">' +
        '<td><strong>' + esc(d.id) + ' (#' + d.cir + ')</strong></td>' +
        '<td>' + esc(fmtIn(d.stationIn) + " " + t(d.datumEn, d.datumEs, d.datumRu)) + '</td>' +
        '<td>' + esc(tapeH(hVal)) + '</td>' +
        '<td>' + esc(t(d.ringEn, d.ringEs, d.ringRu) + " — " + t(d.noteEn, d.noteEs, d.noteRu)) + '</td>' +
      '</tr>';
    });
    html += '</tbody></table></div></section>';
    return html;
  }

  function renderCircuitsTab() {
    var activeDev = devById(state.selectedDevice);
    var html = renderBackToStepsStrip() + '<section class="u4h-card">' +
      '<h1 class="u4h-title">' + esc(t("Kitchen Cable Pull Map & Circuits #1–#9 (Dining Subpanel)", "Mapa de Tendido de Cables y Circuitos #1–#9 (Subtablero Comedor)", "Карта протяжки кабелей и линии #1–#9")) + '</h1>' +
      '<p class="u4h-sub">' + esc(t("Tap any circuit pill below to isolate its complete orthogonal path from Dining Subpanel (15 Active + 5 Spares) through Attic 42 cu in J-Boxes to final boxes.", "Toca un circuito para aislar su ruta ortogonal completa desde el Subtablero Comedor (15 Activos + 5 Libres) hasta sus cajas.", "Выберите номер линии для подсветки полной трассы от щита.")) + '</p>' +
      '<div class="u4h-pill-group" style="margin:10px 0;">' +
        '<button type="button" class="u4h-pill' + (state.circuitFilter === "ALL" ? " is-active" : "") + '" data-cfilt="ALL">' + esc(t("All 9 Circuits", "Los 9 Circuitos", "Все 9 линий")) + '</button>';
    CIRCUITS.forEach(function (c) {
      html += '<button type="button" class="u4h-pill' + (String(state.circuitFilter) === String(c.num) ? " is-active" : "") + '" data-cfilt="' + c.num + '">#' + c.num + ' ' + esc(t(c.nameEn, c.nameEs, c.nameRu)) + '</button>';
    });
    html += '</div>' +
      renderKitchenFloorSvg("circuits") +
      '<div class="u4h-info-box" style="margin-top:10px;">' +
        '<div class="u4h-info-title">' + esc(activeDev.id + " · #" + activeDev.cir + " · " + t(activeDev.nameEn, activeDev.nameEs, activeDev.nameRu)) + '</div>' +
        '<p style="margin:4px 0 0;">' + esc(fmtIn(activeDev.stationIn) + " " + t(activeDev.datumEn, activeDev.datumEs, activeDev.datumRu) + " · " + tapeH(effAff(activeDev)) + " · " + t(activeDev.noteEn, activeDev.noteEs, activeDev.noteRu)) + '</p>' +
      '</div>' +
      '<div style="overflow-x:auto;margin-top:14px;"><table class="u4h-table" style="width:100%;border-collapse:collapse;"><thead><tr>' +
        '<th>' + esc(t("Space", "Espacio", "Место")) + '</th>' +
        '<th>' + esc(t("Wire & Cut", "Cable y Corte", "Кабель и отрез")) + '</th>' +
        '<th>' + esc(t("Eaton Breaker & Termination", "Breaker Eaton y Conexión", "Автомат Eaton и схема")) + '</th>' +
        '<th>' + esc(t("Complete End-to-End Route", "Ruta Completa de Principio a Fin", "Полная трасса")) + '</th>' +
      '</tr></thead><tbody>';
    CIRCUITS.forEach(function (c) {
      html += '<tr>' +
        '<td><strong>#' + c.num + ' ' + esc(t(c.nameEn, c.nameEs, c.nameRu)) + '</strong> (' + c.amps + ')</td>' +
        '<td>' + esc(c.wire + " · ~" + c.cutFt + " ft") + '</td>' +
        '<td>' + esc(c.breaker + " · " + c.gfci) + '</td>' +
        '<td>' + esc(c.route) + '</td>' +
      '</tr>';
    });
    html += '</tbody></table></div></section>';
    return html;
  }

  function renderPartsTab() {
    return renderBackToStepsStrip() + '<section class="u4h-card">' +
      '<h1 class="u4h-title">' + esc(t("Kitchen Wire Cuts, 7-Box Attic Spine, Hardware & Active Holds", "Cortes de Cable, 7 Cajas Ático, Materiales y Pausas Activas", "Нарезка кабеля, 7 коробок чердака, материалы и паузы")) + '</h1>' +
      '<p class="u4h-sub">' + esc(t("Verify boxes, ~1\" tile rings, 7× 42 cu in Attic J-Boxes, 1/16\" riser armor plates, and open-wall holds before hanging drywall.", "Verifica cajas, anillos ~1\", las 7 cajas 42 plg³ de Ático, placas 1/16\" en subida y pausas activas antes de cerrar muros.", "Проверьте коробки, кольца ~1\", 7 чердачных боксов 42 дюйм³, пластины 1/16\" и паузы до обшивки.")) + '</p>' +
      '<div class="u4h-info-box" style="margin-top:10px;border-left:4px solid #dc2626;">' +
        '<div class="u4h-info-title">' + esc(t("3 Active Kitchen Hold Gates", "3 Pausas Activas en Cocina", "3 активных ограничения кухни")) + '</div>' +
        '<ul style="margin:6px 0 0 18px;padding:0;">' +
          '<li style="margin-bottom:5px;">' + esc(t("Hold 1 — Dining Subpanel & Riser Bay (13\"–27-1/2\" N × 53\"–121-1/2\" AFF): Zero screws in 53\"–77\" tub, armor 77\"–121-1/2\" 15-cable riser w/ 1/16\" steel plates behind E-U2 80\"–86\" rail, and hold side notches.", "Pausa 1 — Subtablero y Subida (13\"–27-1/2\" N × 53\"–121-1/2\" AFF): Cero tornillos en 53\"–77\", placas de acero 1/16\" en subida 77\"–121-1/2\" detrás del riel E-U2 y espera en muescas laterales.", "Пауза 1 — Щит и стояк (13\"–27-1/2\" × 53\"–121-1/2\" AFF): Без саморезов в 53\"–77\" и пластины 1/16\" на 77\"–121-1/2\".")) + '</li>' +
          '<li style="margin-bottom:5px;">' + esc(t("Hold 2 — South Sink & Window Centerline (87\" vs 90\" W of SE): Confirm tape markout before permanently fastening S2*, under-sink 2-gang, and pendants.", "Pausa 2 — Eje Sur de Ventana y Tarja (87\" vs 90\" desde SE): Confirma trazo con cinta antes de fijar definitivamente S2*, caja bajo tarja y colgantes.", "Пауза 2 — Ось южного окна и мойки (87\" или 90\" от ЮВ): Подтвердите разметку до крепежа S2* и коробки под мойкой.")) + '</li>' +
          '<li>' + esc(t("Hold 3 — Drywall Close-In Gate (43 half-inch sheets): Indoor dry staging only — zero Kitchen wall close-in until all open-wall tape photos and riser steel plates are verified.", "Pausa 3 — Cierre de Tablaroca (43 hojas de 1/2\"): Solo acopio seco interior — cero cierre sin aprobar fotos a muro abierto y placas de acero en subida.", "Пауза 3 — Зашивка ГКЛ (43 листа 1/2\"): Не закрывать стены до проверки всех открытых фото и стальных пластин.")) + '</li>' +
        '</ul>' +
      '</div>' +
      '<h2 class="u4h-section-title" style="margin:16px 0 8px;">' + esc(t("Kitchen Rough-In & Trim Hardware Summary (Quantities Only)", "Resumen de Materiales Eléctricos de Cocina (Solo Cantidades)", "Сводка материалов электрики кухни (только количества)")) + '</h2>' +
      '<div style="overflow-x:auto;"><table class="u4h-table" style="width:100%;border-collapse:collapse;"><thead><tr>' +
        '<th>' + esc(t("Item", "Material", "Позиция")) + '</th>' +
        '<th>' + esc(t("Qty", "Cant.", "Кол-во")) + '</th>' +
        '<th>' + esc(t("Where Used in Kitchen & Subpanel", "Dónde va en Cocina y Subtablero", "Применение")) + '</th>' +
      '</tr></thead><tbody>' +
        '<tr><td><strong>4-11/16" × 2-1/8" Deep Metal Attic J-Boxes</strong></td><td>3 (+4 Unit = 7)</td><td>' + esc(t("JB-KIT-WEST, JB-KIT-SOUTH, JB-KIT-LIGHT (+ JB-BATH #13, JB-LAUNDRY #14, JB-COMMON #10, JB-SMOKE-LT #12 14/3 Smoke/CO; 1-1/2\" below roof)", "JB-KIT-WEST, JB-KIT-SOUTH, JB-KIT-LIGHT (+ JB-BATH #13, JB-LAUNDRY #14, JB-COMMON #10, JB-SMOKE-LT #12 Humo/CO 14/3; 1-1/2\" bajo techo)", "JB-KIT-WEST, JB-KIT-SOUTH, JB-KIT-LIGHT (+ JB-BATH, JB-LAUNDRY, JB-COMMON, JB-SMOKE-LT #12)")) + '</td></tr>' +
        '<tr><td><strong>Untreated 1×2 × 8 ft Wood Furring Strips (Lowe\'s #4511) — Attic Cable Guards</strong></td><td>' + esc(t("Measure runs", "Medir tramos", "По замеру")) + '</td><td>' + esc(t("Screw into ceiling joists alongside exposed attic cables near hatch & walkway (at least cable height for physical protection; 0 roof screws)", "Fijar sobre vigas junto a cables expuestos en ático cerca de escotilla y pasarela (altura igual o mayor al cable; 0 tornillos al techo)", "Крепить к балкам вдоль открытых кабелей чердака у люка и настила (не ниже кабеля; без саморезов в кровлю)")) + '</td></tr>' +
        '<tr><td><strong>Eaton BRN120AFCS (20A AFCI-Only)</strong></td><td>4 Kit (+1 Unit)</td><td>' + esc(t("Dining Subpanel #1 East, #2 South, #3 West counters + #5 Dishwasher (+ #10 Common)", "Subtablero Comedor #1 Este, #2 Sur, #3 Oeste + #5 Lavavajillas (+ #10 Común)", "Щит столовой #1, #2, #3 столешницы + #5 ПММ (+ #10)")) + '</td></tr>' +
        '<tr><td><strong>Eaton BRN120A1CS (20A Dual-Function)</strong></td><td>1 Kit (+1 Unit)</td><td>' + esc(t("Dining Subpanel #4 Haier Fridge (+ #14 Laundry; accessible reset at panel)", "Subtablero Comedor #4 Refri Haier (+ #14 Lavandería; reinicio en tablero)", "Щит столовой #4 Холодильник Haier (+ #14 Прачечная)")) + '</td></tr>' +
        '<tr><td><strong>Eaton BRN115AFCS (15A AFCI) + 1× BRLWCS</strong></td><td>3 Kit (+1 #12)</td><td>' + esc(t("Subpanel #6 Disposal, #8 Zephyr Hood (w/ BRLWCS lock), #9 Lights (+ #12 Smoke/CO via JB-SMOKE-LT)", "Subtablero #6 Triturador, #8 Campana (con seguro BRLWCS), #9 Luces (+ #12 Humo/CO)", "Щит #6 Измельчитель, #8 Вытяжка (BRLWCS), #9 Свет (+ #12 Дым/CO)")) + '</td></tr>' +
        '<tr><td><strong>Eaton BRN115A1CS (or BRN115AFCS + Deadfront GFCI)</strong></td><td>1</td><td>' + esc(t("Subpanel #7 Viking Gas Igniter (panel DF or Viking p.4 AFCI + accessible deadfront GFCI)", "Subtablero #7 Encendido Viking (DF en tablero o Viking p.4 AFCI + GFCI ciego accesible)", "Щит #7 Поджиг Viking (АВДТ или AFCI + глухое УЗО)")) + '</td></tr>' +
        '<tr><td><strong>20A & 15A Slim White TR Self-Test GFCIs</strong></td><td>4× 20A + 1× 15A</td><td>' + esc(t("E1, S1, W1 (LINE->LOAD) + Under-sink DW-L (20A) & GD-R (15A, LINE-only, separate neutrals)", "E1, S1, W1 (LINE->LOAD) + Bajo tarja DW-L (20A) y GD-R (15A, solo LINE, neutros separados)", "E1, S1, W1 + под мойкой DW-L (20А) и GD-R (15А, раздельные нули)")) + '</td></tr>' +
        '<tr><td><strong>West Tile Boxes (~1\" Proud) + 1/16\" Steel Riser Plates</strong></td><td>3 boxes + plates</td><td>' + esc(t("2× 4\"×4\" metal w/ ~1\" tile rings (W1, W2) + 1× 2\"×3\" ~1\" proud (HD-1) + continuous 1/16\" plates across East 77\"–121-1/2\" riser", "2× cajas 4\"×4\" con anillo ~1\" (W1, W2) + 1× 2\"×3\" ~1\" (HD-1) + placas 1/16\" en subida Este 77\"–121-1/2\"", "Коробки W1, W2, HD-1 (~1\") + стальные пластины 1/16\" на стояке 77\"–121-1/2\"")) + '</td></tr>' +
        '<tr><td><strong>Wago 221 Lever Connectors (24–12 AWG, 20A UL)</strong></td><td>Assorted</td><td>' + esc(t("221-412, 221-413, 221-415 — strip 7/16\" (11mm) to clear stop; paired per-leg Wagos in JB-KIT-LIGHT; 0 twist connectors", "221-412, 221-413, 221-415 — pelar 7/16\" (11mm) al tope; Wagos pareados en JB-KIT-LIGHT; 0 conectores de rosca", "221-412, 221-413, 221-415 — зачистка 11 мм; без скруток")) + '</td></tr>' +
      '</tbody></table></div></section>' + renderKitchenConnectionHandbook(true);
  }

  function renderHoldBanner() {
    var el = document.getElementById("u4hHoldStrip");
    if (!el) return;
    el.innerHTML = '<strong>' + esc(t("Before Drilling:", "Antes de Perforar:", "Перед сверлением:")) + '</strong> ' +
      esc(t("East 13\"–27-1/2\" = no screws (1/16\" plates) · Check 87\"/90\" window center · Photograph open walls first.",
            "Este 13\"–27-1/2\" sin tornillos (placas 1/16\") · Confirma eje Sur 87\"/90\" · Toma fotos abiertas primero.",
            "Зона Востока 13\"–27-1/2\" без саморезов (пластины 1/16\") · Сверьте ось окна 87\"/90\" · Сделайте фото до зашивки."));
  }

  function mapStepAlias(raw) {
    var s = String(raw || "").trim().toLowerCase();
    if (!s) return "";
    if (s === "1" || s === "playbyplay" || s === "outlets" || s === "walkin" || s === "steps") return "playbyplay";
    if (s === "2" || s === "walls") return "walls";
    if (s === "3" || s === "circuits" || s === "panel" || s === "attic-guide") return "circuits";
    if (s === "4" || s === "5" || s === "parts" || s === "holds") return "parts";
    return "";
  }

  function syncUrlStep() {
    var rawHash = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(rawHash.indexOf("=") >= 0 ? rawHash : (rawHash ? "step=" + rawHash : ""));
    var sp = new URLSearchParams(window.location.search || "");
    if (sp.get("lang")) state.lang = normLang(sp.get("lang"));
    var mapped = mapStepAlias(hp.get("step") || sp.get("step") || "");
    var pbp = hp.get("pbp") || sp.get("pbp");
    var changed = false;
    if (mapped && mapped !== state.step) {
      state.step = mapped;
      changed = true;
    }
    if (pbp != null && pbp !== "") {
      var pi = Math.min(4, Math.max(0, parseInt(pbp, 10) - 1));
      if (!isNaN(pi) && pi !== state.pbpIdx) {
        state.pbpIdx = pi;
        state.step = "playbyplay";
        changed = true;
      }
    }
    return changed;
  }

  function buildRichAiStepContext() {
    var steps = getPlayByPlaySteps();
    var cur = steps[Math.max(0, Math.min(steps.length - 1, state.pbpIdx))];
    return "Kitchen Electrical Walk-In Plan (" + state.liveRev + ", src=" + state.liveSource + ") · View=" + state.step +
      " · Active Step " + cur.num + "/5 (" + cur.titleEn + ") · Datum=" + (state.floorDown ? "Finished Floor AFF" : ("Bare Wood Subfloor +" + fmtIn(state.subfloorDeltaIn))) +
      " · Counter height=" + state.counterAff + "\" · Where=" + cur.whereEn + " · Guard=" + cur.guardEn;
  }

  function render() {
    document.documentElement.setAttribute("lang", state.lang);
    renderHoldBanner();
    var host = document.getElementById("u4hBody");
    if (!host) return;

    var body = "";
    if (state.step === "walls") body = renderWallsTab();
    else if (state.step === "circuits") body = renderCircuitsTab();
    else if (state.step === "parts") body = renderPartsTab();
    else body = renderPlayByPlayTab();

    host.innerHTML = renderTopControls() + body;

    if (window.U4ZoomPan && typeof window.U4ZoomPan.attach === "function") {
      try { window.U4ZoomPan.attach(); } catch (_) {}
    }
    if (window.U4PinDragger && typeof window.U4PinDragger.attach === "function") {
      try { window.U4PinDragger.attach(); } catch (_) {}
    }
    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      var wallMap = ["overview", "east-south", "west", "north", "all"];
      window.U4PlanNav.reportPlanContext({
        step: state.step,
        pbpStep: state.pbpIdx + 1,
        wall: wallMap[state.pbpIdx] || "",
        summary: buildRichAiStepContext()
      });
    }
  }

  function wireEvents() {
    var host = document.getElementById("u4hBody");
    if (!host) return;
    window.addEventListener("hashchange", function () {
      if (syncUrlStep()) render();
    });
    host.addEventListener("change", function (ev) {
      var chk = ev.target.closest("[data-chk]");
      if (chk) {
        var id = chk.getAttribute("data-chk");
        state.checkedActions[id] = Boolean(chk.checked);
        saveUiProgress();
        render();
      }
    });
    host.addEventListener("click", function (ev) {
      if (ev.target.closest("input[type='checkbox']") || ev.target.closest("a[href]") || ev.target.closest("summary")) return;
      var btn = ev.target.closest("[data-step],[data-pbp-idx],[data-toggle-all-pbp],[data-substep],[data-fl],[data-caff],[data-cfilt],[data-dev-id],[data-huddle],[data-open-handbook],[data-u4-refresh]");
      if (!btn) return;
      if (btn.hasAttribute("data-u4-refresh")) {
        if (window.U4PlanNav && typeof window.U4PlanNav.refreshPlanData === "function") {
          window.U4PlanNav.refreshPlanData({ manual: true, liveRefresh: true });
        }
        return;
      }
      if (btn.hasAttribute("data-open-handbook")) {
        state.step = "playbyplay";
        state.handbookOpen = true;
        render();
        var hb = document.getElementById("u4KelecHandbook");
        if (hb && hb.scrollIntoView) hb.scrollIntoView({ behavior: "smooth", block: "start" });
        return;
      }
      if (btn.hasAttribute("data-step")) {
        var ns = mapStepAlias(btn.getAttribute("data-step"));
        if (ns) {
          state.step = ns;
          saveUiProgress();
          if (window.history && window.history.replaceState) window.history.replaceState(null, "", "#step=" + encodeURIComponent(ns));
          window.scrollTo(0, 0);
        }
      } else if (btn.hasAttribute("data-pbp-idx")) {
        state.pbpIdx = Math.min(4, Math.max(0, parseInt(btn.getAttribute("data-pbp-idx"), 10) || 0));
        state.activeFocusId = "";
        state.showAllPbp = false;
        saveUiProgress();
        window.scrollTo(0, 0);
      } else if (btn.hasAttribute("data-toggle-all-pbp")) {
        state.showAllPbp = !state.showAllPbp;
      } else if (btn.hasAttribute("data-substep")) {
        state.activeFocusId = btn.getAttribute("data-focus") || "";
      } else if (btn.hasAttribute("data-fl")) {
        state.floorDown = btn.getAttribute("data-fl") === "done";
      } else if (btn.hasAttribute("data-caff")) {
        state.counterAff = parseInt(btn.getAttribute("data-caff"), 10) === 41 ? 41 : 44;
      } else if (btn.hasAttribute("data-cfilt")) {
        state.circuitFilter = btn.getAttribute("data-cfilt") || "ALL";
      } else if (btn.hasAttribute("data-huddle")) {
        state.bilingualHuddle = !state.bilingualHuddle;
      } else if (btn.hasAttribute("data-dev-id")) {
        state.selectedDevice = btn.getAttribute("data-dev-id") || "E1";
        state.activeFocusId = state.selectedDevice;
      }
      render();
    });
  }

  window.U4PlanControl = {
    showView: function (arg) {
      var raw = (arg && typeof arg === "object") ? (arg.step || arg.view || "") : arg;
      var mapped = mapStepAlias(raw);
      if (mapped) state.step = mapped;
      if (arg && typeof arg === "object" && arg.pbpStep != null) {
        var pi = Math.min(4, Math.max(0, parseInt(arg.pbpStep, 10) - 1));
        if (!isNaN(pi)) { state.pbpIdx = pi; state.step = "playbyplay"; }
      }
      saveUiProgress();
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
      if (act === "counter_height") {
        state.counterAff = parseInt(args.value, 10) === 41 ? 41 : 44;
        render();
        return true;
      }
      return false;
    },
    applyLiveData: applyLiveData,
    reloadLiveData: function (truth) {
      if (truth && truth.data) return applyLiveData(truth.data, truth.meta, truth);
      return false;
    },
    getState: function () {
      return {
        ok: true,
        planId: "kitchen-electrical",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: state.step,
        pbpStep: state.pbpIdx + 1,
        floorDown: state.floorDown,
        subfloorDeltaIn: state.subfloorDeltaIn,
        counterAff: state.counterAff,
        circuitFilter: state.circuitFilter,
        selectedDevice: state.selectedDevice,
        summary: buildRichAiStepContext()
      };
    }
  };

  function boot() {
    loadUiProgress();
    var sp = new URLSearchParams(window.location.search || "");
    if (sp.get("lang")) state.lang = normLang(sp.get("lang"));
    if (window.U4PlanNav && typeof window.U4PlanNav.init === "function") {
      window.U4PlanNav.init({
        planId: "kitchen-electrical",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
      var bp = window.U4PlanNav.getBootParams ? window.U4PlanNav.getBootParams() : {};
      if (bp.step) {
        var ms = mapStepAlias(bp.step);
        if (ms) state.step = ms;
      }
    }
    syncUrlStep();
    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "kitchen-electrical",
        room: "kitchen",
        titleEn: "Kitchen Electrical Walk-In Plan (KE-01–KE-05)",
        titleEs: "Plan Eléctrico Paso a Paso de Cocina (KE-01–KE-05)",
        titleRu: "Пошаговый план электрики кухни (KE-01–KE-05)",
        getContext: buildRichAiStepContext
      });
    }
    wireEvents();
    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
