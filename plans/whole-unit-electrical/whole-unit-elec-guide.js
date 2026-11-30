(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — DINING SUBPANEL PLAN (20-Space Eaton BRP20L125G Schedule & Box)
   * Focused 3-Step Subpanel Guide hydrated from whole-unit-electrical-master-data.json:
   *   Step 1: Panel Box Mounting, NEC 110.26 Clear Space & Side-Entry Hold
   *   Step 2: Interactive 20-Space Breaker Schedule (Spaces 1–20 + Exact SKUs)
   *   Step 3: Floating Neutral, Ground Bar, Pigtails & Open-Panel Photo Check
   * Zero apartment-wide clutter, zero crew names, zero shift dates, zero prices.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_subpanel_v2";

  var SLOTS = [
    { sp: 1, code: "SA-A", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120AFCS (AFCI)", servesEn: "Kitchen East Counter (E1 GFCI LINE -> E2 LOAD)", servesEs: "Cubierta Este Cocina (E1 GFCI LINE -> E2 LOAD)", servesRu: "Столешница Восток (E1 УЗО -> E2)" },
    { sp: 2, code: "SA-B", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120AFCS (AFCI)", servesEn: "Kitchen South Counter (S1 GFCI LINE -> S2* LOAD)", servesEs: "Cubierta Sur Cocina (S1 GFCI LINE -> S2* LOAD)", servesRu: "Столешница Юг (S1 УЗО -> S2*)" },
    { sp: 3, code: "SA-C", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120AFCS (AFCI)", servesEn: "Kitchen West Counter (W1 GFCI LINE -> W2 LOAD)", servesEs: "Cubierta Oeste Cocina (W1 GFCI LINE -> W2 LOAD)", servesRu: "Столешница Запад (W1 УЗО -> W2)" },
    { sp: 4, code: "REF", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120A1CS (Dual-Func)", servesEn: "Haier 28\" Fridge REF-1 @ 15\" AFF (Reset at Panel)", servesEs: "Refrigerador Haier 28\" REF-1 a 15\" (Reinicio en Tablero)", servesRu: "Холодильник Haier 28\" (АВДТ в щите)", df: true },
    { sp: 5, code: "DW", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120AFCS (AFCI)", servesEn: "24\" Dishwasher (Under-Sink LEFT 20A GFCI LINE)", servesEs: "Lavavajillas 24\" (Bajo Tarja IZQ GFCI 20A LINE)", servesRu: "Посудомойка 24\" (левое УЗО 20А)" },
    { sp: 6, code: "GD", amps: "15A", wire: "WHITE 14/2", sku: "BRN115AFCS (AFCI)", servesEn: "Garbage Disposal (Under-Sink RIGHT 15A GFCI LINE)", servesEs: "Triturador (Bajo Tarja DER GFCI 15A LINE)", servesRu: "Измельчитель (правое УЗО 15А)" },
    { sp: 7, code: "RG", amps: "15A", wire: "WHITE 14/2", sku: "BRN115A1CS (Dual-Func)", servesEn: "Viking 30\" Range Igniter RG-1 @ 3\" AFF (Reset at Panel)", servesEs: "Encendido Estufa Viking RG-1 a 3\" (Reinicio en Tablero)", servesRu: "Поджиг плиты Viking (АВДТ в щите)", df: true },
    { sp: 8, code: "HD", amps: "15A", wire: "WHITE 14/2", sku: "BRN115AFCS + BRLWCS", servesEn: "Zephyr Hood Hardwired 2\"×3\" @ 84-1/2\" (+ Breaker Lock)", servesEs: "Campana Zephyr Directa 2\"×3\" a 84-1/2\" (+ Seguro BRLWCS)", servesRu: "Вытяжка Zephyr (+ блокиратор BRLWCS)" },
    { sp: 9, code: "LT", amps: "15A", wire: "WHITE 14/2", sku: "BRN115AFCS (AFCI)", servesEn: "Kitchen Lights (Entry 3-Switch -> Main, Pendants, LED)", servesEs: "Luces Cocina (Apagador Triple -> Central, Colgantes, LED)", servesRu: "Свет кухни (тройной выключатель)" },
    { sp: 10, code: "COMMON", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120AFCS (AFCI)", servesEn: "New Common Drops ONLY (D2/D3, L2/L5, H1, B1–B5 · ENT Hold)", servesEs: "SOLO Contactos Nuevos Comunes (Pausa manguera ENT)", servesRu: "ТОЛЬКО новые розетки комнат (пауза ENT)" },
    { sp: 11, code: "SPARE", amps: "—", wire: "Open Spare", sku: "Open Space", servesEn: "Open Spare (Future Bed/Hall Split from Attic J-Box)", servesEs: "Reserva Libre (División futura Recámara/Pasillo)", servesRu: "Свободный резерв", spare: true },
    { sp: 12, code: "SMOKE-LT", amps: "15A", wire: "WHITE 14/2 -> 14/3", sku: "BRN115AFCS (AFCI)", servesEn: "Hardwired 120V Interconnected Smoke/CO + Aux Attic Light via 7th Attic J-Box JB-SMOKE-LT (K&T Switches Untouched)", servesEs: "Detectores Humo/CO 120V (14/3) + Luz Auxiliar vía 7a Caja JB-SMOKE-LT (Apagadores K&T Intactos)", servesRu: "Датчики дыма/CO 120В (14/3) через 7-ю коробку JB-SMOKE-LT (старые выключатели без изменений)" },
    { sp: 13, code: "BATH", amps: "20A", wire: "YELLOW 12/2", sku: "BR120 (Standard 20A)", servesEn: "Bathroom All-in-One (100% 12/2 · V1 & T1 LINE GFCIs)", servesEs: "Baño Todo-en-Uno (100% 12/2 · V1 y T1 GFCI LINE)", servesRu: "Ванная (100% 12/2 · УЗО V1 и T1 LINE)" },
    { sp: 14, code: "LAUN", amps: "20A", wire: "YELLOW 12/2", sku: "BRN120A1CS (Dual-Func)", servesEn: "Laundry LG WashTower Duplex @ 38\" AFF East (Reset at Panel)", servesEs: "Lavandería LG WashTower a 38\" Este (Reinicio en Tablero)", servesRu: "Прачечная LG WashTower (АВДТ в щите)", df: true },
    { sp: 15, code: "HVAC", amps: "20A", wire: "YELLOW 12/2", sku: "NEXT HVAC Scope", servesEn: "Attic Gas Furnace F1 + Local Disconnect (NEXT HVAC)", servesEs: "Calefactor de Gas en Ático F1 + Desconectador (NEXT)", servesRu: "Чердачная печь F1 (подрядчик NEXT)" },
    { sp: 16, code: "ATTIC", amps: "15A", wire: "WHITE 14/2", sku: "NEXT HVAC Scope", servesEn: "Attic Service GFCI (<=25 ft) + Hatch Switch & 2 LEDs", servesEs: "GFCI de Servicio en Ático (<=25') + Escotilla y 2 LEDs", servesRu: "Сервисная розетка чердака + свет люка" },
    { sp: 17, code: "SPARE", amps: "—", wire: "Open Spare", sku: "Open Space", servesEn: "Open Spare (Split-Ready Dining D2/D3 Leg)", servesEs: "Reserva Libre (Lista para dividir Comedor D2/D3)", servesRu: "Свободный резерв (столовая D2/D3)", spare: true },
    { sp: 18, code: "SPARE", amps: "—", wire: "Open Spare", sku: "Open Space", servesEn: "Open Spare (Future Split)", servesEs: "Reserva Libre", servesRu: "Свободный резерв", spare: true },
    { sp: 19, code: "SPARE", amps: "—", wire: "Open Spare", sku: "Open Space", servesEn: "Open Spare (Split-Ready Bathroom T1 Bidet Leg)", servesEs: "Reserva Libre (Lista para ramal T1 Bidet del Baño)", servesRu: "Свободный резерв (ветка биде T1)", spare: true },
    { sp: 20, code: "SPARE", amps: "—", wire: "Open Spare", sku: "Open Space", servesEn: "Open Spare (5 Total Open Spaces (#11, #17–#20))", servesEs: "Reserva Libre (5 Espacios Libres en Total (#11, #17–#20))", servesRu: "Свободный резерв (всего 5 мест (#11, #17–#20))", spare: true }
  ];

  var state = {
    lang: "en",
    stepIdx: 0,
    selSlot: 1,
    showAll: false,
    huddle: false,
    checked: {},
    liveRev: "rev-20261130-subpanel-r9",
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
      || (data.subpanel_dining && (data.subpanel_dining.slots_1_to_20 || data.subpanel_dining.schedule_20_spaces || data.subpanel_dining))
      || (data.subpanel_d04 && data.subpanel_d04.slots_1_to_20);
    if (Array.isArray(sched)) {
      sched.forEach(function (row) {
        var spNum = Number(row.space || row.slot);
        var target = SLOTS[spNum - 1];
        if (!target) return;
        if (row.circuit_id && row.status !== "OPEN_SPARE") target.code = String(row.circuit_id);
        if (typeof row.amps === "number" && row.amps > 0) target.amps = row.amps + "A";
        if (row.cable && row.status !== "OPEN_SPARE") target.wire = String(row.cable).slice(0, 26);
        target.spare = (row.status === "OPEN_SPARE");
        if (row.eaton_breaker_sku || row.eaton_cat || row.breaker_sku) target.sku = String(row.eaton_breaker_sku || row.eaton_cat || row.breaker_sku);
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
    var S = 3.8, ox = 74, oy = 38, W = 54.0, H = 84.0;
    var svgW = 540, svgH = Math.round(oy + H * S + 40);
    function py(aff) { return oy + (H - aff) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Dining Subpanel Mounting and Wall Clearance">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="270" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 1 · DINING SUBPANEL BOX (EATON BRP20L125G · 1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + (ox + 12 * S).toFixed(1) + '" y="' + py(78).toFixed(1) + '" width="' + (30 * S).toFixed(1) + '" height="' + (78 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 3"/>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(14).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">NEC 110.26 Clear Working Space (30"W × 36"D × 78"H)</text>' +
      '<rect x="' + (ox + 19.8 * S).toFixed(1) + '" y="' + py(75.5).toFixed(1) + '" width="' + (14.31 * S).toFixed(1) + '" height="' + (21 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="2.4"/>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(66).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#0f172a">BRP20L125G</text>' +
      '<text x="' + (ox + 27 * S).toFixed(1) + '" y="' + py(62).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="700" fill="#334155">Center ~65" AFF (&lt;=79" Top)</text>' +
      '<rect x="312" y="54" width="206" height="240" rx="8" fill="#ffffff" stroke="#dc2626" stroke-width="2"/>' +
      '<text x="415" y="76" text-anchor="middle" font-size="10" font-weight="800" fill="#991b1b">SHARED STUD CAVITY CUTAWAY</text>' +
      '<text x="324" y="104" font-size="9" font-weight="700" fill="#0f172a">• Can Depth: 3-7/8" in 4-1/2" studs</text>' +
      '<text x="324" y="128" font-size="9" font-weight="800" fill="#b91c1c">• Kitchen East Back Gap: 1/8"–5/8"</text>' +
      '<text x="324" y="152" font-size="9" font-weight="700" fill="#991b1b">• ZERO screws / back entries behind!</text>' +
      '<text x="324" y="176" font-size="9" font-weight="700" fill="#0369a1">• Zero Dining outlets on panel wall</text>' +
      '<text x="324" y="200" font-size="9" font-weight="800" fill="#b45309">• HOLD side notches until 80A/#4</text>' +
      '<text x="324" y="216" font-size="9" font-weight="800" fill="#b45309">  vs 100A/#3 feeder check clears</text>' +
      '<text x="270" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">Dining Side (Faces Room) · Top Breaker Handle Strictly &lt;= 79" AFF (CEC 240.24)</text>' +
    '</svg></div>';
  }

  function buildStep2BusSvg() {
    var svgW = 580, svgH = 390;
    var rowsSvg = "";
    for (var r = 0; r < 10; r++) {
      var leftSp = SLOTS[r * 2];
      var rightSp = SLOTS[r * 2 + 1];
      var y = 56 + r * 31;
      [leftSp, rightSp].forEach(function (sl, side) {
        var x = side === 0 ? 34 : 298;
        var isSel = state.selSlot === sl.sp;
        var fill = sl.spare ? "#f8fafc" : (sl.df ? "#fef3c7" : "#f0fdfa");
        var stroke = isSel ? "#0f172a" : (sl.spare ? "#cbd5e1" : (sl.df ? "#d97706" : "#0f766e"));
        rowsSvg += '<g data-slot="' + sl.sp + '" style="cursor:pointer;">' +
          '<rect x="' + x + '" y="' + y + '" width="248" height="26" rx="5" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + (isSel ? 2.6 : 1.4) + '"/>' +
          '<text x="' + (x + 10) + '" y="' + (y + 17) + '" font-size="9.2" font-weight="800" font-family="ui-monospace,monospace" fill="#0f172a">#' + sl.sp + ' ' + esc(sl.code) + ' (' + esc(sl.amps) + ' · ' + esc(sl.wire) + ')</text>' +
        '</g>';
      });
    }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 20-Space Eaton BRP20L125G Breaker Map">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="290" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">EATON BRP20L125G · 20-SPACE BREAKER DIRECTORY (TAP ANY SPACE)</text>' +
      '<text x="290" y="42" text-anchor="middle" font-size="9.2" font-weight="700" fill="#475569">15 Active Circuits (#1–#10, #12 SMOKE-LT, #13–#16) + 5 Open Spares (#11, #17–#20) · 7 Attic Metal J-Boxes</text>' +
      rowsSvg +
    '</svg></div>';
  }

  function buildStep3BusbarSvg() {
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 270" role="img" aria-label="Step 3 Subpanel Floating Neutral and Ground Bar Separation">' +
      '<rect x="0" y="0" width="560" height="270" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 3 · SUBPANEL FLOATING NEUTRAL vs. BONDED GROUND (CEC 250.24)</text>' +
      '<rect x="34" y="44" width="234" height="196" rx="8" fill="#ffffff" stroke="#0284c7" stroke-width="2.2"/>' +
      '<text x="151" y="68" text-anchor="middle" font-size="10.5" font-weight="800" fill="#075985">FLOATING NEUTRAL BAR (ISOLATED)</text>' +
      '<text x="48" y="96" font-size="9.2" font-weight="700" fill="#0f172a">• DO NOT install green bonding screw!</text>' +
      '<text x="48" y="120" font-size="9.2" font-weight="700" fill="#0f172a">• Land 1 white neutral per hole ONLY</text>' +
      '<text x="48" y="144" font-size="9.2" font-weight="700" fill="#0f172a">• AFCI/DF white pigtails -> Neutral bar</text>' +
      '<text x="48" y="168" font-size="9.2" font-weight="700" fill="#0369a1">• Branch circuit white -> Breaker LOAD N</text>' +
      '<text x="48" y="192" font-size="9.2" font-weight="800" fill="#b91c1c">• Keep #5 DW &amp; #6 GD neutrals separate</text>' +
      '<rect x="292" y="44" width="234" height="196" rx="8" fill="#ffffff" stroke="#15803d" stroke-width="2.2"/>' +
      '<text x="409" y="68" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">EQUIPMENT GROUND BAR (BONDED)</text>' +
      '<text x="306" y="96" font-size="9.2" font-weight="700" fill="#0f172a">• Bonded directly to steel BRP20L125G can</text>' +
      '<text x="306" y="120" font-size="9.2" font-weight="700" fill="#0f172a">• Land bare Cu branch grounds here</text>' +
      '<text x="306" y="144" font-size="9.2" font-weight="700" fill="#0f172a">• Torque lugs to Eaton door label spec</text>' +
      '<text x="306" y="168" font-size="9.2" font-weight="700" fill="#15803d">• Install BRLWCS lock-off on #8 Hood</text>' +
      '<text x="306" y="192" font-size="9.2" font-weight="800" fill="#0f766e">• Snap open-cover photo before closing</text>' +
    '</svg></div>';
  }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Panel Box & Hold",
        pillEs: "1. Caja y Pausa",
        pillRu: "1. Корпус и пауза",
        badgeEn: "Step 1 of 3 · Panel Enclosure, Clearances & Feeder Hold",
        badgeEs: "Paso 1 de 3 · Gabinete del Subtablero, Espacios Libres y Pausa",
        badgeRu: "Шаг 1 из 3 · Корпус щита, габариты и пауза по вводу",
        titleEn: "Verify Eaton BRP20L125G Mounting, Clear Space & Hold Side Notches",
        titleEs: "Verifica Montaje Eaton BRP20L125G, Espacio Libre y Pausa en Muescas",
        titleRu: "Проверьте установку корпуса Eaton BRP20L125G и паузу боковых вводов",
        svgFn: buildStep1CanSvg,
        whereEn: "Stand on the Dining Room side of the shared Dining/Kitchen wall (centerline 23-7/8\" North of dining window casing; Kitchen East backside = 13\"–27-1/2\" N of SE).",
        whereEs: "Párate del lado del Comedor frente al muro compartido con Cocina (eje a 23-7/8\" al Norte de chambrana; respaldo en Cocina = 13\"–27-1/2\" N de SE).",
        whereRu: "Встаньте со стороны столовой у общей со кухней стены (задняя стенка щита на кухне = 13\"–27-1/2\" от ЮВ).",
        grab: [
          t("Panel enclosure on site: Eaton BRP20L125G (125A Main-Lug-Only, 20 full-size spaces) + Eaton BRPX2A20L1F flush cover", "Gabinete en obra: Eaton BRP20L125G (125A zapatas principales, 20 espacios) + tapa al ras BRPX2A20L1F", "Корпус на объекте: Eaton BRP20L125G (125А, 20 мест) + крышка BRPX2A20L1F"),
          t("NM cable clamps + 1/16\" steel nail plates + Wago 221 lever connectors (221-412 / 221-413 / 221-415, 24–12 AWG 20A UL, strip 7/16\" / 11mm) for any box/attic splices", "Conectores NM + placas de acero 1/16\" + conectores de palanca Wago 221 (221-412 / 221-413 / 221-415, pelar 7/16\" / 11mm)", "Сальники NM + пластины 1/16\" + рычажные клеммы Wago 221 (221-412 / 221-413 / 221-415, зачистка 11 мм)")
        ],
        actions: [
          {
            id: "p1a",
            en: "Confirm 30\" wide × 36\" deep × 78\" high unobstructed NEC 110.26 working space in front of the Dining Subpanel.",
            es: "Confirma espacio libre de trabajo NEC 110.26 de 30\" ancho × 36\" fondo × 78\" alto frente al Subtablero Comedor.",
            ru: "Проверьте свободную рабочую зону 30\" × 36\" × 78\" перед щитом столовой по нормам NEC 110.26."
          },
          {
            id: "p1b",
            en: "Verify top breaker handle sits <= 79\" AFF (CEC 240.24(A)) and zero Dining receptacles sit on the Subpanel wall.",
            es: "Verifica que la palanca del breaker más alto quede a <= 79\" SNPT y que haya cero contactos en ese muro.",
            ru: "Убедитесь, что верхний рычаг автомата не выше 79\" AFF и на стене щита нет розеток столовой."
          },
          {
            id: "p1c",
            en: "Verify the Kitchen East backside (13\"–27-1/2\" N × 53\"–121.5\" AFF) is steel-plated and taped RED with zero drywall/cabinet screws.",
            es: "Verifica que el respaldo Este en Cocina (13\"–27-1/2\" N × 53\"–121.5\" AFF) lleve placas de acero y marca ROJA sin tornillos.",
            ru: "Проверьте стальные накладки и красную запретную разметку за щитом со стороны кухни (13\"–27-1/2\" × 53\"–121.5\" AFF)."
          },
          {
            id: "p1d",
            en: "Hold side-entry stud notches and framing closure until NEXT HVAC reconciles the 80A/#4 Cu vs 100A/#3 Cu feeder.",
            es: "Pausa muescas laterales y cierre del muro hasta conciliar con NEXT HVAC el alimentador 80A/#4 vs 100A/#3 Cu.",
            ru: "Не делайте боковые вырезы в стойках и не зашивайте стену до согласования сечения ввода с NEXT HVAC."
          }
        ],
        guardEn: "ACTIVE HOLD: Do NOT cut stud side-entry notches, route cables through the mudded panel back, or close the Dining Subpanel wall before feeder sign-off.",
        guardEs: "PAUSA ACTIVA: NO cortes muescas laterales en postes, no pases cables por el respaldo ni cierres el muro antes de confirmar el alimentador.",
        guardRu: "ПАУЗА: Не режьте боковые стойки, не заводите кабели сзади и не закрывайте стену щита до проверки фидера.",
        checkEn: "Enclosure height, 30\"×36\" working clearance, and Kitchen red zone verified; coiled branch runs staged cleanly.",
        checkEs: "Altura del gabinete, espacio libre 30\"×36\" y zona roja de Cocina verificados con puntas enrolladas listas.",
        checkRu: "Высота щита, рабочая зона 30\"×36\" и запретная зона на кухне проверены."
      },
      {
        num: 2,
        pillEn: "2. 20-Space Schedule",
        pillEs: "2. Los 20 Espacios",
        pillRu: "2. Схема 20 мест",
        badgeEn: "Step 2 of 3 · Rev R9 Option 2 Breaker Map (15 Active + 5 Open Spares)",
        badgeEs: "Paso 2 de 3 · Mapa de Breakers Rev R9 Opción 2 (15 Activos + 5 Libres)",
        badgeRu: "Шаг 2 из 3 · Распределение 20 мест (15 рабочих + 5 резервных)",
        titleEn: "Install Exact Eaton Type BR Breakers in Spaces 1–20 (Zero Double-GFCI)",
        titleEs: "Coloca Cada Breaker Eaton Tipo BR en los Espacios 1–20 (Cero Doble GFCI)",
        titleRu: "Установите автоматы Eaton Type BR по местам 1–20 (без двойного УЗО)",
        svgFn: buildStep2BusSvg,
        whereEn: "Tap any space #1–#20 on the panel diagram above to inspect its exact wire gauge, Eaton catalog number, and GFCI/AFCI rule.",
        whereEs: "Toca cualquier espacio #1–#20 en el diagrama superior para ver su calibre exacto, modelo Eaton y regla GFCI/AFCI.",
        whereRu: "Нажмите на любое место #1–#20 на схеме выше для просмотра сечения кабеля и марки автомата.",
        grab: [
          t("Dual-Function AFCI/GFCI breakers ONLY on 3 spaces: #4 Fridge (20A BRN120A1CS), #7 Range (15A BRN115A1CS), #14 Laundry (20A BRN120A1CS)", "Breakers Doble Función SOLO en 3 espacios: #4 Refri (20A), #7 Estufa (15A) y #14 Lavandería (20A)", "Дифавтоматы АВДТ ТОЛЬКО на 3 линиях: #4 Холодильник, #7 Плита и #14 Прачечная"),
          t("AFCI-Only breakers on 9 spaces: 20A BRN120AFCS (#1, #2, #3, #5, #10) + 15A BRN115AFCS (#6, #8 + BRLWCS lock, #9, #12 SMOKE-LT via JB-SMOKE-LT)", "Breakers solo AFCI en 9 espacios: 20A BRN120AFCS (#1, #2, #3, #5, #10) + 15A BRN115AFCS (#6, #8 + seguro BRLWCS, #9, #12 SMOKE-LT)", "Автоматы AFCI на 9 линиях: 20А (#1–#3, #5, #10) + 15А (#6, #8 + блокиратор, #9, #12 SMOKE-LT)"),
          t("Standard 20A BR120 on #13 Bathroom (AFCI-exempt CEC 210.12(B)) + NEXT HVAC supplies #15 & #16 + 5 blank filler plates (#11, #17–#20) if needed", "Estándar 20A BR120 en #13 Baño + NEXT suministra #15 y #16 + 5 espacios de reserva libres (#11, #17–#20)", "Обычный 20А BR120 на #13 Ванная + #15/#16 от NEXT + 5 резервных мест (#11, #17–#20)")
        ],
        actions: [
          {
            id: "p2a",
            en: "Install Dual-Function AFCI/GFCI breakers ONLY on #4 Fridge, #7 Range, and #14 Laundry where outlets sit behind appliances.",
            es: "Instala breakers Doble Función AFCI/GFCI ÚNICAMENTE en #4 Refri, #7 Estufa y #14 Lavandería.",
            ru: "Установите дифавтоматы АВДТ ТОЛЬКО на линии #4 Холодильник, #7 Плита и #14 Прачечная."
          },
          {
            id: "p2b",
            en: "Install AFCI-only breakers on #1–#3 counters, #5 DW, #6 Disposal, #8 Hood (add BRLWCS lock-off), #9 Lights, #10 Common, and #12 SMOKE-LT (15A BRN115AFCS -> 7th Attic J-Box JB-SMOKE-LT -> ceiling-dropped 14/3 120V Smoke/CO chain).",
            es: "Instala breakers solo AFCI en #1–#3 cubiertas, #5 DW, #6 Triturador, #8 Campana (seguro BRLWCS), #9 Luces, #10 Comunes y #12 SMOKE-LT (15A BRN115AFCS -> 7a Caja JB-SMOKE-LT -> lazo 14/3 Humo/CO 120V).",
            ru: "Установите автоматы AFCI на #1–#3, #5, #6, #8 (с блокиратором BRLWCS), #9 и #10."
          },
          {
            id: "p2c",
            en: "Install standard 20A BR120 on #13 Bathroom (protected at wall by LINE-only V1 & T1 Slim GFCIs).",
            es: "Instala breaker estándar 20A BR120 en #13 Baño (protegido en muro por contactos GFCI V1 y T1 en LINE).",
            ru: "Установите стандартный автомат 20А BR120 на #13 Ванная (защита УЗО V1 и T1 на стене)."
          },
          {
            id: "p2d",
            en: "Leave spaces #11 and #17–#20 (5 spaces) open as spares (reused original room lights/switches remain on Existing Panel).",
            es: "Deja libres las 5 reservas #11 y #17–#20 (las luces y apagadores originales quedan en el Panel Existente).",
            ru: "Оставьте 5 мест #11 и #17–#20 свободными (существующий свет остаётся на старом щите)."
          }
        ],
        guardEn: "ZERO DOUBLE-GFCI: Never put a Dual-Function breaker upstream of a wall GFCI (#1, #2, #3, #5, #6, #13) — stacked GFCIs cause nuisance lockouts.",
        guardEs: "CERO DOBLE GFCI: Nunca pongas breaker Doble Función donde ya lleva contacto GFCI en muro (#1, #2, #3, #5, #6, #13).",
        guardRu: "БЕЗ ДВОЙНОГО УЗО: Не ставьте дифавтомат в щите перед розетками со встроенным УЗО (#1–#3, #5, #6, #13).",
        checkEn: "All 13 Owner Eaton breakers (#1–#10, #12 SMOKE-LT, #13, #14) + BRLWCS lock match Spaces 1–14, #15–#16 reserved for NEXT, 5 spares open.",
        checkEs: "Los 13 breakers Eaton (#1–#10, #12 SMOKE-LT, #13, #14) + seguro BRLWCS coinciden, #15–#16 para NEXT y 5 reservas libres.",
        checkRu: "Все 13 автоматов + блокиратор BRLWCS соответствуют схеме, #15–#16 под NEXT, 5 мест в резерве."
      },
      {
        num: 3,
        pillEn: "3. Neutral & Landing",
        pillEs: "3. Neutro y Conexión",
        pillRu: "3. Ноль и сборка",
        badgeEn: "Step 3 of 3 · Subpanel Neutral/Ground Separation, Torque & Directory",
        badgeEs: "Paso 3 de 3 · Separación Neutro/Tierra, Torque y Directorio",
        badgeRu: "Шаг 3 из 3 · Разделение нуля и земли, затяжка и маркировка",
        titleEn: "Keep Neutral Unbonded, Land AFCI Pigtails & Photograph Before Cover",
        titleEs: "Mantén Neutro Aislado, Conecta Colillas AFCI y Toma Foto Antes de Tapar",
        titleRu: "Оставьте шину нуля изолированной, подключите выводы AFCI и снимите фото",
        svgFn: buildStep3BusbarSvg,
        whereEn: "Work at the de-energized Dining Subpanel interior ONLY after C-10 / NEXT feeder termination and inspection release.",
        whereEs: "Trabaja dentro del Subtablero sin energía SOLO tras conexión del alimentador por NEXT/C-10 y liberación.",
        whereRu: "Выполняйте сборку обесточенного щита ТОЛЬКО после ввода питающего кабеля подрядчиком NEXT/C-10.",
        grab: [
          t("Calibrated torque screwdriver (inch-pounds per Eaton BRP20L125G door chart)", "Destornillador dinamométrico calibrado (libras-pulgada según tabla en puerta Eaton)", "Динамометрическая отвёртка (момент затяжки по таблице Eaton)"),
          t("Printed 20-space circuit directory card + Eaton BRPX2A20L1F flush cover + knockout filler plates", "Tarjeta impresa del directorio de 20 circuitos + tapa al ras BRPX2A20L1F + tapones ciegos", "Печатная таблица 20 линий + крышка BRPX2A20L1F + заглушки")
        ],
        actions: [
          {
            id: "p3a",
            en: "Verify the neutral busbar is 100% isolated (floating) from the steel subpanel enclosure — remove/omit green bonding screw.",
            es: "Verifica que la barra de neutros esté 100% aislada (flotante) del gabinete metálico — sin tornillo verde de unión.",
            ru: "Убедитесь, что нулевая шина полностью изолирована от стального корпуса субщита (без винта заземления)."
          },
          {
            id: "p3b",
            en: "Land bare copper grounds on the bonded ground bar and land only 1 white neutral wire per neutral-bar lug.",
            es: "Conecta tierras desnudas en la barra de tierra aterrizada y coloca solo 1 cable blanco neutro por tornillo.",
            ru: "Подключите голые проводники земли на шину PE, а белые нули — строго по одному проводу под винт."
          },
          {
            id: "p3c",
            en: "Land each branch white wire on its AFCI/DF breaker LOAD neutral screw and coil the white pigtail neatly to the neutral bar.",
            es: "Conecta el blanco de cada circuito al tornillo LOAD neutral de su breaker AFCI/DF y su colilla a la barra de neutros.",
            ru: "Подключите рабочий ноль линии к клемме LOAD автомата AFCI/DF, а его белый хвостовик — к нулевой шине."
          },
          {
            id: "p3d",
            en: "Torque all lugs, attach the typed 1–20 directory inside the door, and snap a sharp open-cover verification photo.",
            es: "Aprieta terminales con torque, pega el directorio impreso 1–20 en la puerta y toma foto nítida antes de poner la tapa.",
            ru: "Протяните клеммы по моменту, наклейте опись 1–20 на дверцу и сфотографируйте открытый щит до установки крышки."
          }
        ],
        guardEn: "CEC 250.24(A)(5) SUBPANEL RULE: Bonding neutral to ground inside a subpanel puts neutral current onto metal framing/piping and trips AFCI/GFCI breakers immediately.",
        guardEs: "REGLA CEC 250.24(A)(5): Unir neutro con tierra en un subtablero electrifica tuberías y dispara de inmediato los breakers AFCI/GFCI.",
        guardRu: "ПРАВИЛО СУБЩИТА: Объединение нуля и земли во вторичном щите запрещено и вызывает ложные срабатывания AFCI/УЗО.",
        checkEn: "Complete: Neutral isolated, grounds bonded, #8 BRLWCS lock installed, directory filled out, and open-panel photo saved.",
        checkEs: "Completo: Neutro aislado, tierras unidas, seguro #8 BRLWCS puesto, directorio lleno y foto guardada.",
        checkRu: "Готово: Ноль изолирован, земля на корпусе, блокиратор #8 установлен, опись наклеена, фото сохранено."
      }
    ];
  }

  function renderSlotInspector() {
    var sl = SLOTS[state.selSlot - 1] || SLOTS[0];
    var sv = state.lang === "es" ? sl.servesEs : (state.lang === "ru" ? sl.servesRu : sl.servesEn);
    var html = '<section class="u4h-card" style="margin-top:12px;">' +
      '<div class="u4h-info-box" style="margin-bottom:12px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">Space #' + sl.sp + ' (' + esc(sl.code) + ') · ' + esc(sl.amps) + ' · ' + esc(sl.wire) + ' · ' + esc(sl.sku) + '</div>' +
        '<p style="margin:4px 0 0;">' + esc(sv) + '</p>' +
      '</div>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>#</th><th>' + esc(t("Amps & Wire", "Amps y Cable", "Ток и кабель")) + '</th><th>' + esc(t("Eaton Breaker", "Breaker Eaton", "Автомат Eaton")) + '</th><th>' + esc(t("Circuit Scope", "Circuito", "Назначение")) + '</th>' +
      '</tr></thead><tbody>';
    SLOTS.forEach(function (s) {
      var desc = state.lang === "es" ? s.servesEs : (state.lang === "ru" ? s.servesRu : s.servesEn);
      html += '<tr data-slot="' + s.sp + '" style="cursor:pointer;' + (s.sp === state.selSlot ? "background:rgba(15,118,110,0.09);" : "") + '">' +
        '<td><strong>#' + s.sp + '</strong></td><td>' + esc(s.amps + " · " + s.wire) + '</td><td><code>' + esc(s.sku) + '</code></td><td>' + esc(desc) + '</td></tr>';
    });
    html += '</tbody></table></div></section>';
    return html;
  }

  function renderSingleStep(st, idx, total) {
    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">' +
      '<div class="u4h-card-head"><div>' +
        '<div style="font-size:0.78rem;font-weight:800;text-transform:uppercase;letter-spacing:0.04em;color:#0f766e;margin-bottom:3px;">' + esc(t(st.badgeEn, st.badgeEs, st.badgeRu)) + '</div>' +
        '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
      '</div></div>' +
      st.svgFn() +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:12px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Work", "Dónde Trabajar", "Место работы")) + '</div>' +
        '<div style="margin:4px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<div class="u4h-info-title">' + esc(t("Panel Hardware & Breakers for This Step", "Equipo y Breakers para Este Paso", "Оборудование и автоматы")) + '</div>' +
        '<ul style="margin:6px 0 0 18px;padding:0;">' +
          st.grab.map(function (g) { return '<li style="margin-bottom:4px;">' + esc(g) + '</li>'; }).join("") +
        '</ul>' +
      '</div>' +
      '<div data-crew-slot="actions" style="margin-top:12px;">' +
        '<h3 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Do in This Exact Order", "Hazlo en Este Orden Exacto", "Выполняйте строго по порядку")) + '</h3>';

    st.actions.forEach(function (a, ai) {
      var done = Boolean(state.checked[a.id]);
      html += '<div class="u4h-check-row" data-substep="' + esc(a.id) + '" style="display:flex;gap:10px;align-items:flex-start;padding:10px 12px;margin-bottom:8px;border:1px solid rgba(100,116,139,0.28);border-radius:8px;cursor:pointer;background:' + (done ? "rgba(15,118,110,0.08)" : "transparent") + ';">' +
        '<input type="checkbox" data-chk="' + esc(a.id) + '"' + (done ? " checked" : "") + ' style="margin-top:4px;width:18px;height:18px;flex-shrink:0;" aria-label="Action ' + (ai + 1) + '">' +
        '<div><strong>' + (ai + 1) + '.</strong> ' + bi(a.en, a.es, a.ru) + '</div>' +
      '</div>';
    });

    html += '</div>' +
      '<div class="u4h-callout" data-crew-slot="guard" style="margin-top:10px;padding:10px 12px;border-radius:8px;border-left:4px solid #dc2626;background:rgba(220,38,38,0.07);">' +
        '<strong>' + esc(t("Stop & Mistake Guard:", "Pausa y Regla Crítica:", "Стоп и защита от ошибок:")) + '</strong> ' + bi(st.guardEn, st.guardEs, st.guardRu) +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="check" style="margin-top:10px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;">' +
        '<p style="margin:0;flex:1 1 240px;"><strong>' + esc(t("Done Check:", "Verificación:", "Проверка:")) + '</strong> ' + bi(st.checkEn, st.checkEs, st.checkRu) + '</p>';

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
      holdEl.innerHTML = '<strong>' + esc(t("Dining Subpanel Holds:", "Pausas del Subtablero Comedor:", "Паузы по щиту столовой:")) + '</strong> ' +
        esc(t("Hold side-entry notches & wall closure until NEXT feeder check (80A/#4 vs 100A/#3) · Keep #10 closed-wall ENT tubes empty before inspection · Floating neutral only.",
              "Pausa muescas laterales y cierre hasta revisar alimentador NEXT (80A/#4 vs 100A/#3) · Tubo ENT #10 vacío hasta inspección · Neutro flotante aislado.",
              "Не резать боковые стойки до сверки фидера NEXT · Гофра ENT #10 пустая до инспекции · Нулевая шина изолирована."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES.pdf"
      : "../../wiki-pdfs/2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Enclosure:", "Gabinete:", "Щит:")) + '</strong> Eaton BRP20L125G (20 Spaces: 15 Active + 5 Spares) · Top handle &lt;= 79" AFF</span>' +
      '<button type="button" id="u4hRefreshBtn" class="u4h-btn" data-u4-refresh="1" title="?live_refresh=1" style="padding:4px 9px;font-size:0.78rem;">↻ Refresh</button><details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Room Plans ▾", "Opciones y Cuartos ▾", "Опции и комнаты ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 3 Steps", "Ver los 3 Pasos", "Все 3 шага")) + '</button>' +
          '<a class="u4h-btn" href="../kitchen-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Kitchen #1–#9 Plan →", "Cocina #1–#9 →", "Кухня #1–#9 →")) + '</a>' +
          '<a class="u4h-btn" href="../bathroom-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Bathroom #13 Plan →", "Baño #13 →", "Ванная #13 →")) + '</a>' +
          '<a class="u4h-btn is-primary" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Panel Schedule PDF", "⬇ PDF del Subtablero", "⬇ PDF щита")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Dining Subpanel Plan — 20-Space Schedule & Box (Steps 1–3)", "Plano del Subtablero del Comedor — 20 Espacios y Caja (Pasos 1–3)", "План щитка столовой — 20 мест и монтаж (Шаги 1–3)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered subpanel steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var body = "";
    if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderSlotInspector();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length);
      if (idx === 1) body += renderSlotInspector();
    }

    host.innerHTML = top + headerCard + body;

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
        planId: "whole-unit-electrical",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "whole-unit-electrical",
        room: "electrical",
        titleEn: "Dining Subpanel Plan (20-Space Schedule)",
        titleEs: "Plano del Subtablero del Comedor (20 Espacios)",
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
