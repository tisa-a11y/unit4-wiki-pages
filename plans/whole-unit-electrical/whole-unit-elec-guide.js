(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — SUBPANEL PLAN (20-Space Eaton BRP20L125G Schedule & Box)
   * Focused 3-Step Subpanel Guide hydrated from whole-unit-electrical-master-data.json:
   *   Step 1: Panel Box Mounting, NEC 110.26 Clear Space & Side-Entry Hold
   *   Step 2: Interactive 20-Space Breaker Schedule (Spaces 1–20 + Exact SKUs)
   *   Step 3: Floating Neutral, Ground Bar, Pigtails & Open-Panel Photo Check
   * Zero apartment-wide clutter, zero crew names, zero shift dates, zero prices.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_subpanel_v2";

  var SLOTS = /* PANEL-VIEW:BEGIN slots */ [
    {"sp": 1, "code": "East counter", "codeEs": "Cubierta este", "codeRu": "Стол. восток", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "East kitchen counter receptacles", "servesEs": "Contactos de la cubierta este de la cocina", "servesRu": "Розетки восточной столешницы кухни", "spare": false, "df": false},
    {"sp": 2, "code": "South & west counters", "codeEs": "Cubiertas sur y oeste", "codeRu": "Стол. юг и запад", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "South and west kitchen counter receptacles", "servesEs": "Contactos de las cubiertas sur y oeste de la cocina", "servesRu": "Розетки южной и западной столешниц кухни", "spare": false, "df": false},
    {"sp": 3, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false},
    {"sp": 4, "code": "Refrigerator", "codeEs": "Refrigerador", "codeRu": "Холодильник", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120A1CS", "servesEn": "Refrigerator", "servesEs": "Refrigerador", "servesRu": "Холодильник", "spare": false, "df": true},
    {"sp": 5, "code": "Dishwasher", "codeEs": "Lavavajillas", "codeRu": "Посудомойка", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Dishwasher", "servesEs": "Lavavajillas", "servesRu": "Посудомоечная машина", "spare": false, "df": false},
    {"sp": 6, "code": "Disposal", "codeEs": "Triturador", "codeRu": "Измельчитель", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "Garbage disposal", "servesEs": "Triturador de basura", "servesRu": "Измельчитель", "spare": false, "df": false},
    {"sp": 7, "code": "Gas range", "codeEs": "Estufa de gas", "codeRu": "Плита", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115A1CS", "servesEn": "Gas range", "servesEs": "Estufa de gas", "servesRu": "Газовая плита", "spare": false, "df": true},
    {"sp": 8, "code": "Range hood", "codeEs": "Campana", "codeRu": "Вытяжка", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "Range hood", "servesEs": "Campana de la estufa", "servesRu": "Вытяжка", "spare": false, "df": false},
    {"sp": 9, "code": "Lighting", "codeEs": "Alumbrado", "codeRu": "Освещение", "status": "SETTLED", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "BRN115AFCS", "servesEn": "All lighting except the bathroom and the laundry closet light", "servesEs": "Todo el alumbrado excepto el baño y la luz del clóset de lavandería", "servesRu": "Всё освещение, кроме ванной и света в кладовой прачечной", "spare": false, "df": false},
    {"sp": 10, "code": "Living, bedroom outlets", "codeEs": "Contactos sala y recámara", "codeRu": "Розетки гостиной и спальни", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120AFCS", "servesEn": "Living room (3) and bedroom (3) receptacles", "servesEs": "Contactos de sala (3) y recámara (3)", "servesRu": "Розетки гостиной и спальни", "spare": false, "df": false},
    {"sp": 11, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false},
    {"sp": 12, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false},
    {"sp": 13, "code": "Bathroom + hall H1", "codeEs": "Baño + pasillo H1", "codeRu": "Ванная и коридор H1", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BR120", "servesEn": "Bathroom receptacles, lights, fan + hallway baseboard H1", "servesEs": "Baño (contactos, luces, extractor) + rodapié pasillo H1", "servesRu": "Ванная: розетки, свет, вытяжка и коридор H1", "spare": false, "df": false},
    {"sp": 14, "code": "Laundry", "codeEs": "Lavandería", "codeRu": "Прачечная", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "BRN120A1CS", "servesEn": "Laundry closet receptacle, on its own circuit", "servesEs": "Contacto del clóset de lavandería, en circuito propio", "servesRu": "Розетка кладовой прачечной, отдельная линия", "spare": false, "df": true},
    {"sp": 15, "code": "Furnace", "codeEs": "Calefactor", "codeRu": "Печь", "status": "BY OTHERS (NEXT)", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "NEXT_HVAC_SUPPLIED", "servesEn": "Attic furnace", "servesEs": "Calefactor del ático", "servesRu": "Печь на чердаке", "spare": false, "df": false},
    {"sp": 16, "code": "Attic outlet", "codeEs": "Contacto ático", "codeRu": "Розетка чердака", "status": "BY OTHERS (NEXT)", "amps": "15A", "wire": "14/2 NM-B (white)", "wshort": "14/2", "sku": "NEXT_HVAC_SUPPLIED", "servesEn": "Attic service receptacle only", "servesEs": "Solo el contacto de servicio del ático", "servesRu": "Только сервисная розетка чердака", "spare": false, "df": false},
    {"sp": 17, "code": "Dining outlets", "codeEs": "Contactos comedor", "codeRu": "Розетки столовой", "status": "SETTLED", "amps": "20A", "wire": "12/2 NM-B (yellow)", "wshort": "12/2", "sku": "", "servesEn": "Dining room receptacles", "servesEs": "Contactos del comedor", "servesRu": "Розетки столовой", "spare": false, "df": false},
    {"sp": 18, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false},
    {"sp": 19, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false},
    {"sp": 20, "code": "Spare", "codeEs": "Reserva", "codeRu": "Резерв", "status": "SPARE", "amps": "—", "wire": "—", "wshort": "", "sku": "—", "servesEn": "Spare", "servesEs": "Reserva", "servesRu": "Резерв", "spare": true, "df": false}
  ] /* PANEL-VIEW:END slots */;
  function slotName(sl) {
    return state.lang === "es" ? (sl.codeEs || sl.code) : (state.lang === "ru" ? (sl.codeRu || sl.code) : sl.code);
  }
  function slotStatus(sl) {
    var m = { "SETTLED": ["SETTLED", "DEFINIDO", "РЕШЕНО"], "PROPOSED": ["PROPOSED", "PROPUESTO", "ПРЕДЛОЖЕНО"], "OPEN": ["OPEN", "ABIERTO", "ОТКРЫТО"],
      "SPARE": ["SPARE", "RESERVA", "РЕЗЕРВ"], "BY OTHERS (NEXT)": ["BY NEXT", "POR NEXT", "NEXT"] }[sl.status] || [String(sl.status || ""), String(sl.status || ""), String(sl.status || "")];
    return state.lang === "es" ? m[1] : (state.lang === "ru" ? m[2] : m[0]);
  }
  function spareList() {
    return SLOTS.filter(function (s) { return s.spare; }).map(function (s) { return s.sp; }).join(", ");
  }
  function panelCountLine() {
    var spares = SLOTS.filter(function (s) { return s.spare; }).length;
    var proposed = SLOTS.filter(function (s) { return s.status === "PROPOSED"; }).length;
    return t((20 - spares) + " circuits (" + proposed + " proposed) · spare spaces " + spareList(),
      (20 - spares) + " circuitos (" + proposed + " propuesto) · reservas " + spareList(),
      (20 - spares) + " линий (" + proposed + " предложена) · резерв " + spareList());
  }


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
        var isSpare = (row.status === "SPARE" || row.status === "OPEN_SPARE");
        if (row.short_label && row.short_label.en) {
          target.code = String(row.short_label.en);
          target.codeEs = String(row.short_label.es || row.short_label.en);
          target.codeRu = String(row.short_label.ru || row.short_label.en);
        }
        if (row.status) target.status = String(row.status);
        if (row.cable_short) target.wshort = String(row.cable_short);
        if (typeof row.amps === "number" && row.amps > 0) target.amps = row.amps + "A";
        if (row.cable && !isSpare) target.wire = String(row.cable).slice(0, 26);
        target.spare = isSpare;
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
    /* Left: Strict 1:1 Elevation (scaleX === scaleY === 2.45 px/in across full 54" W x 121-1/2" H)
       Right: Strict 1:1 Top-Down Horizontal Plan Section (scaleX === scaleY === 9.0 px/in across 17.5" x 5.5" stud bay) */
    var S = 2.45, ox = 46, oy = 36, W = 54.0, H = 121.5;
    var svgW = 560, svgH = Math.round(oy + H * S + 34);
    function py(aff) { return oy + (H - aff) * S; }
    var Sp = 9.0, px0 = 309.25, py0 = 86.0; /* 17.5" * 9 = 157.5px centered around x=388; 5.5" * 9 = 49.5px */
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Subpanel Equal-Scale Elevation and Equal-Scale Stud-Bay Plan Section">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="21" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">STEP 1 · SUBPANEL (EATON BRP20L125G · EQUAL H & V SCALE) &amp; 80A FEEDER HOLD</text>' +
      /* Left: Strict 1:1 Dining West Wall Elevation (54" x 121-1/2" @ 2.45 px/in) */
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      /* 77"-121-1/2" AFF: 14.5" x 44.5" 12-Cable Riser Behind Wall (exact 1:1) */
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
      '<text x="379" y="56" text-anchor="middle" font-size="9.2" font-weight="800" fill="#991b1b">TOP-DOWN STUD BAY PLAN SECTION (EQUAL H & V SCALE · NOT FULL SIZE)</text>' +
      '<text x="388" y="76" text-anchor="middle" font-size="7.3" font-weight="700" fill="#0f172a">Dining Side (1/2" Drywall · Flush Cover)</text>' +
      /* 1/2" Dining Drywall (17.5" x 0.5" = 157.5 x 4.5 px) */
      '<rect x="' + px0.toFixed(1) + '" y="' + py0.toFixed(1) + '" width="' + (17.5 * Sp).toFixed(1) + '" height="' + (0.5 * Sp).toFixed(1) + '" fill="#e2e8f0" stroke="#64748b" stroke-width="1"/>' +
      /* Left & Right 2x4 Studs (1.5" x 4.5" = 13.5 x 40.5 px each) */
      '<rect x="' + px0.toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (1.5 * Sp).toFixed(1) + '" height="' + (4.5 * Sp).toFixed(1) + '" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>' +
      '<rect x="' + (px0 + 16.0 * Sp).toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (1.5 * Sp).toFixed(1) + '" height="' + (4.5 * Sp).toFixed(1) + '" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>' +
      /* 14.31" x 3.88" Eaton BRP20L125G Can (128.8 x 34.9 px at exact 9.0 px/in!) + 0.62" (5.6 px) Kitchen Back Gap */
      '<rect x="' + (px0 + 1.595 * Sp).toFixed(1) + '" y="' + (py0 + 0.5 * Sp).toFixed(1) + '" width="' + (14.31 * Sp).toFixed(1) + '" height="' + (3.88 * Sp).toFixed(1) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.9"/>' +
      '<text x="388" y="' + (py0 + 2.72 * Sp).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#0f172a">14-5/16" × 3-7/8" Can</text>' +
      '<rect x="' + (px0 + 1.5 * Sp).toFixed(1) + '" y="' + (py0 + 4.38 * Sp).toFixed(1) + '" width="' + (14.5 * Sp).toFixed(1) + '" height="' + (0.62 * Sp).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="1"/>' +
      /* 1/16" Steel Riser Plates along Kitchen Face + 1/2" Kitchen Drywall */
      '<line x1="' + px0.toFixed(1) + '" y1="' + (py0 + 5.0 * Sp).toFixed(1) + '" x2="' + (px0 + 17.5 * Sp).toFixed(1) + '" y2="' + (py0 + 5.0 * Sp).toFixed(1) + '" stroke="#dc2626" stroke-width="2.4"/>' +
      '<rect x="' + px0.toFixed(1) + '" y="' + (py0 + 5.0 * Sp).toFixed(1) + '" width="' + (17.5 * Sp).toFixed(1) + '" height="' + (0.5 * Sp).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1"/>' +
      '<text x="388" y="' + (py0 + 5.5 * Sp + 12).toFixed(1) + '" text-anchor="middle" font-size="7.3" font-weight="800" fill="#991b1b">Kitchen Side: 5/8" Gap + 1/16" Steel Plates (53"–121-1/2" No-Screw)</text>' +
      /* Concise Spec Bullets Inside Right Card */
      '<text x="234" y="176" font-size="8.2" font-weight="800" fill="#0369a1">• Feeder Locked: 80A (#4 AWG Cu in 1" Exterior EMT)</text>' +
      '<text x="234" y="194" font-size="8.0" font-weight="800" fill="#b45309">• HOLD Side Notches &amp; Wall Closure (PG&amp;E / Breaker Check)</text>' +
      '<text x="234" y="214" font-size="8.0" font-weight="800" fill="#991b1b">• 77"–121-1/2" AFF: 12-Cable Riser Behind E-U2 (1/16" Plates)</text>' +
      '<text x="234" y="234" font-size="8.0" font-weight="700" fill="#0f172a">• 3-7/8" Can in 4-1/2" Studs = 1/8"–5/8" Kitchen Back Gap</text>' +
      '<text x="234" y="254" font-size="8.0" font-weight="800" fill="#b91c1c">• ZERO Screws or Outlet Boxes Across 53"–121-1/2" AFF!</text>' +
      '<rect x="234" y="274" width="' + (12 * S).toFixed(1) + '" height="5" fill="#0f172a"/>' +
      '<text x="270" y="280" font-size="7.0" font-weight="700" fill="#475569">Left = 12" (Equal H & V scale)</text>' +
      '<rect x="392" y="274" width="' + (4 * Sp).toFixed(1) + '" height="5" fill="#991b1b"/>' +
      '<text x="434" y="280" font-size="7.0" font-weight="700" fill="#475569">Plan = 4" (Equal H & V scale)</text>' +
      '<text x="280" y="' + (oy + H * S + 21) + '" text-anchor="middle" font-size="8.6" font-weight="700" fill="#334155">Dining West Wall (23-7/8" N of Window Casing) · Top Breaker Handle &lt;= 79" AFF</text>' +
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
        var x = side === 0 ? 34 : 298;
        var isSel = state.selSlot === sl.sp;
        var fill = sl.spare ? "#f8fafc" : (sl.df ? "#fef3c7" : "#f0fdfa");
        var stroke = isSel ? "#0f172a" : (sl.spare ? "#cbd5e1" : (sl.df ? "#d97706" : "#0f766e"));
        var wCompact = String(sl.wire || "").replace(/^100%\s*/i, "").replace(/\s*homerun.*$/i, "").replace(/\s*[—\-]\s*EMT.*$/i, " EMT").replace(/\s*\+\s*14\/3.*$/i, "+14/3").slice(0, 26);
        rowsSvg += '<g data-slot="' + sl.sp + '" style="cursor:pointer;">' +
          '<rect x="' + x + '" y="' + y + '" width="248" height="25" rx="5" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + (isSel ? 2.6 : 1.4) + '"/>' +
          '<text x="' + (x + 8) + '" y="' + (y + 16.5) + '" font-size="8.6" font-weight="800" font-family="ui-monospace,monospace" fill="#0f172a">#' + sl.sp + ' ' + esc(slotName(sl)) + (sl.spare ? '' : ' · ' + esc(sl.amps) + ' ' + esc(sl.wshort || wCompact)) + '</text>' +
        '</g>';
      });
    }
    var jbs = [
      ["KIT-W", "#2W,#7,#8"], ["KIT-S", "#2,#5,#6"], ["KIT-LT", "#9"],
      ["BATH", "#13+H1"], ["LAUN", "#14"], ["COMMON", "#10/#17"]
    ];
    var jbSvg = '<rect x="24" y="362" width="532" height="80" rx="6" fill="#eef2ff" stroke="#4338ca" stroke-width="1.6"/>' +
      '<text x="290" y="378" text-anchor="middle" font-size="8.4" font-weight="800" fill="#312e81">6 ATTIC 4-11/16" METAL J-BOX SPINE + JOIST-MOUNTED 1×2 WOOD CABLE GUARDS (0 ROOF SCREWS)</text>';
    jbs.forEach(function (jb, idx) {
      var jx = 38 + idx * 86;
      jbSvg += '<rect x="' + jx + '" y="388" width="76" height="44" rx="4" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
        '<text x="' + (jx + 38) + '" y="404" text-anchor="middle" font-size="7.3" font-weight="800" fill="#713f12">JB-' + jb[0] + '</text>' +
        '<text x="' + (jx + 38) + '" y="421" text-anchor="middle" font-size="7.0" font-weight="700" fill="#92400e">' + jb[1] + '</text>';
    });
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 20-Space Eaton BRP20L125G Breaker Map and 6 Attic J-Boxes">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="290" y="23" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">EATON BRP20L125G · 20-SPACE DIRECTORY (80A / #4 CU FEEDER · TAP ANY SPACE)</text>' +
      '<text x="290" y="40" text-anchor="middle" font-size="8.8" font-weight="700" fill="#475569">' + esc(panelCountLine()) + '</text>' +
      rowsSvg +
      jbSvg +
    '</svg></div>';
  }

  function buildStep3BusbarSvg() {
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 286" role="img" aria-label="Step 3 Subpanel Floating Neutral, AFCI Pigtail, and Bonded Ground Bar Schematic">' +
      '<rect x="0" y="0" width="560" height="286" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="22" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">STEP 3 · SCHEMATIC EXAMPLE · VERIFY ACTUAL BREAKER NEUTRAL AND TERMINAL LABELS</text>' +
      /* Outer steel subpanel enclosure */
      '<rect x="28" y="36" width="504" height="234" rx="8" fill="#ffffff" stroke="#334155" stroke-width="2.4"/>' +
      '<text x="280" y="54" text-anchor="middle" font-size="8.4" font-weight="800" fill="#1e3a8a">80A / #4 AWG CU INCOMING FEEDER (L1 · L2 · N · EGC IN 1" EXTERIOR EMT)</text>' +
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
      '<text x="280" y="122" text-anchor="middle" font-size="7.3" font-weight="700" fill="#78350f">(#8 Hood: Add BRLWCS Lock)</text>' +
      '<polyline class="u4-orth-route" points="214,144 140,144" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="4 2"/>' +
      '<text x="280" y="147" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369a1">← White Pigtail to N Bar</text>' +
      '<polyline class="u4-orth-route" points="256,220 256,256" fill="none" stroke="#0f172a" stroke-width="2.4"/>' +
      '<polyline class="u4-orth-route" points="304,220 304,256" fill="none" stroke="#0284c7" stroke-width="2.4"/>' +
      '<text x="280" y="176" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0f172a">Branch White -&gt; LOAD N</text>' +
      '<text x="280" y="192" text-anchor="middle" font-size="7.4" font-weight="800" fill="#b91c1c">#5 DW &amp; #6 GD Separate</text>' +
      '<text x="280" y="264" text-anchor="middle" font-size="7.5" font-weight="800" fill="#334155">↓ Branch Hot &amp; Neutral Out</text>' +
      /* Right: Bonded Equipment Ground Bar */
      '<rect x="370" y="72" width="142" height="178" rx="6" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<text x="441" y="90" text-anchor="middle" font-size="8.6" font-weight="800" fill="#166534">GROUND BAR (EGC)</text>' +
      '<text x="441" y="103" text-anchor="middle" font-size="7.4" font-weight="800" fill="#15803d">(BONDED TO STEEL CAN)</text>' +
      '<rect x="420" y="114" width="42" height="92" rx="3" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>' +
      [126, 144, 162, 180, 196].map(function (cy) {
        return '<circle cx="441" cy="' + cy + '" r="4.2" fill="#166534" stroke="#ffffff" stroke-width="1.1"/>';
      }).join("") +
      '<polyline class="u4-orth-route" points="441,206 441,256" fill="none" stroke="#15803d" stroke-width="2.4"/>' +
      '<text x="441" y="224" text-anchor="middle" font-size="7.4" font-weight="800" fill="#166534">Bare Cu Grounds Here</text>' +
      '<text x="441" y="238" text-anchor="middle" font-size="7.2" font-weight="700" fill="#0f172a">Torque to Door Chart</text>' +
    '</svg></div>';
  }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Panel Box & Hold",
        pillEs: "1. Caja y Pausa",
        pillRu: "1. Корпус и пауза",
        badgeEn: "Step 1 of 3 · Panel Box, Clear Space & Feeder Hold",
        badgeEs: "Paso 1 de 3 · Gabinete, Espacio Libre y Pausa",
        badgeRu: "Шаг 1 из 3 · Корпус щита и пауза по вводу",
        titleEn: "Check Subpanel Box Height, Clear Space & Hold Side Notches",
        titleEs: "Revisa Altura del Subtablero, Espacio Libre y Pausa en Muescas",
        titleRu: "Проверьте высоту корпуса субщита и паузу боковых вводов",
        svgFn: buildStep1CanSvg,
        whereEn: "Stand on the Dining Room side of the shared Dining/Kitchen wall (23-7/8\" North of dining window casing).",
        whereEs: "Párate del lado del Comedor frente al muro compartido con Cocina (a 23-7/8\" Norte de la ventana).",
        whereRu: "Встаньте со стороны столовой у общей со кухней стены (23-7/8\" от окна).",
        grabRows: [
          {
            key: t("Subpanel Box & Cover", "Gabinete y Tapa", "Корпус и крышка"),
            val: t("Eaton BRP20L125G (125A, 20 spaces) + flush cover BRPX2A20L1F", "Eaton BRP20L125G (125A, 20 espacios) + tapa al ras BRPX2A20L1F", "Eaton BRP20L125G (125А, 20 мест) + крышка BRPX2A20L1F"),
            tag: "20 spaces"
          },
          {
            key: t("Clamps & Riser Plates", "Conectores y Placas", "Сальники и пластины"),
            val: t("Listed one- or two-cable connectors matched to the actual knockout, 1/16\" steel nail plates & Wago 221 lever nuts", "Conectores listados para uno o dos cables según el orificio real, placas de acero 1/16\" y palancas Wago 221", "Вводы на один или два кабеля по маркировке и размеру отверстия, пластины 1/16\" и клеммы Wago 221"),
            tag: "1/16\" steel"
          },
          {
            key: t("1×2 Attic Guard Strips", "Listones 1×2 en Ático", "Бруски 1×2 на чердаке"),
            val: t("Untreated 1×2 furring lumber alongside attic cables (at least cable height, zero roof screws)", "Listones 1×2 sin tratar junto a cables en ático (altura igual o mayor al cable, cero tornillos al techo)", "Рейки 1×2 вдоль кабелей чердака (не ниже кабеля, без саморезов в кровлю)"),
            tag: "1×2 wood"
          }
        ],
        actions: [
          {
            id: "p1a",
            en: "Confirm 30\" wide × 36\" deep × 78\" high clear working space in front of the Subpanel.",
            es: "Confirma espacio libre de trabajo de 30\" ancho × 36\" fondo × 78\" alto frente al Subtablero.",
            ru: "Проверьте свободную рабочую зону 30\" × 36\" × 78\" перед щитом столовой."
          },
          {
            id: "p1b",
            en: "Verify the top breaker handle sits no higher than 79\" off the floor and keep outlets off the panel wall.",
            es: "Verifica que la palanca más alta no pase de 79\" sobre el piso y no pongas contactos en ese muro.",
            ru: "Убедитесь, что верхний рычаг автомата не выше 79\" от пола и на стене щита нет розеток."
          },
          {
            id: "p1c",
            en: "Verify the Kitchen East backside (13\"–27-1/2\" N × 53\"–121-1/2\" high) is steel-plated and taped RED with zero screws.",
            es: "Verifica que el respaldo Este en Cocina (13\"–27-1/2\" N × 53\"–121-1/2\" alto) lleve placas de acero y marca ROJA sin tornillos.",
            ru: "Проверьте стальные накладки и красную запретную разметку за щитом со стороны кухни (13\"–27-1/2\" × 53\"–121-1/2\")."
          },
          {
            id: "p1d",
            en: "Hold stud side notches and wall closure until the 80A feeder routing and main breaker details clear.",
            es: "Pausar muescas laterales y cierre del muro hasta confirmar ruta y breaker del alimentador de 80A.",
            ru: "Не делайте боковые вырезы в стойках и не зашивайте стену до сверки трассы и автомата фидера 80А."
          }
        ],
        guardEn: "Do NOT cut stud side notches, bring cables through the panel back, or close the wall before feeder sign-off.",
        guardEs: "NO cortes muescas laterales, no pases cables por el respaldo ni cierres el muro antes de aprobar el alimentador.",
        guardRu: "Не режьте стойки, не заводите кабели сзади и не закрывайте стену щита до проверки фидера.",
        checkEn: "Panel height, 30\"×36\" clear floor space, and Kitchen red zone verified; branch coils staged cleanly.",
        checkEs: "Altura del gabinete, espacio libre 30\"×36\" y zona roja de Cocina verificados con puntas listas.",
        checkRu: "Высота щита, рабочая зона 30\"×36\" и запретная зона на кухне проверены."
      },
      {
        num: 2,
        pillEn: "2. 20-Space Schedule",
        pillEs: "2. Los 20 Espacios",
        pillRu: "2. Схема 20 мест",
        badgeEn: "Step 2 of 3 · 20-Space Breaker Map",
        badgeEs: "Paso 2 de 3 · Mapa de 20 Espacios",
        badgeRu: "Шаг 2 из 3 · Распределение 20 мест",
        titleEn: "Snap Breakers Into Spaces 1–20 (Zero Stacked GFCI)",
        titleEs: "Coloca Cada Breaker en los Espacios 1–20 (Cero Doble GFCI)",
        titleRu: "Установите автоматы по местам 1–20 (без двойного УЗО)",
        svgFn: buildStep2BusSvg,
        whereEn: "Tap any space 1–20 on the panel diagram above to see its wire color, breaker model, and room load.",
        whereEs: "Toca cualquier espacio 1–20 en el diagrama superior para ver su cable, modelo de breaker y carga.",
        whereRu: "Нажмите на любое место 1–20 на схеме выше для просмотра кабеля и марки автомата.",
        grabRows: [
          {
            key: t("3 Dual-Function (AFCI + GFCI)", "3 Breakers Doble Función", "3 дифавтомата АВДТ"),
            val: t("Fridge (#4 · 20A), Gas Range (#7 · 15A) & Laundry (#14 · 20A)", "Refri (#4 · 20A), Estufa (#7 · 15A) y Lavandería (#14 · 20A)", "Холодильник (#4), Плита (#7) и Прачечная (#14)"),
            tag: "3 spaces"
          },
          {
            key: t("7 AFCI-Only Breakers (+ #17 OPEN)", "7 Breakers Solo AFCI (+ #17 ABIERTO)", "7 автоматов AFCI (+ #17 ОТКР.)"),
            val: t("4× 20A (Counters, DW, Common) + 3× 15A (GD, Hood+lock, Lights)", "4× 20A (Cubiertas, DW, Común) + 3× 15A (Trit, Campana+seguro, Luces)", "4× 20А (стол., ПММ, комнаты) + 3× 15А (измельч., вытяжка, свет)"),
            tag: "7 spaces"
          },
          {
            key: t("Bath, HVAC & Spares", "Baño, Clima y Reservas", "Ванная, HVAC и резерв"),
            val: t("Standard 20A Bath (13) · NEXT 15–16 · Spares: " + spareList(), "Estándar 20A Baño (13) · NEXT 15–16 · Reservas: " + spareList(), "Обычный 20А Ванная (13) · NEXT 15–16 · Резерв: " + spareList()),
            tag: "13 · 15–16"
          }
        ],
        actions: [
          {
            id: "p2a",
            en: "Install Dual-Function AFCI/GFCI breakers ONLY into spaces 4 (Fridge), 7 (Range), and 14 (Laundry).",
            es: "Instalar breakers Doble Función AFCI/GFCI ÚNICAMENTE en espacios 4 (Refri), 7 (Estufa) y 14 (Lavandería).",
            ru: "Установите дифавтоматы АВДТ ТОЛЬКО на места 4 (Холодильник), 7 (Плита) и 14 (Прачечная)."
          },
          {
            id: "p2b",
            en: "Install AFCI-only breakers in spaces 1–2 (counters), 5–6 (sink), 8 (hood lock), 9 (lights), and 10 (17 OPEN; 0 smoke/LV).",
            es: "Instalar breakers solo AFCI en espacios 1–2 (cubiertas), 5–6 (tarja), 8 (campana), 9 (luces) y 10 (17 ABIERTO; 0 humo/BV).",
            ru: "Установите автоматы AFCI на столешницы (#1, #2), ПММ (#5), измельчитель (#6), вытяжку (#8 + замок), свет (#9) и комнаты (#10). Без автоматов дыма и слаботочки."
          },
          {
            id: "p2c",
            en: "Install a standard 20A breaker in space 13 (Bathroom; wall GFCI outlets protect the circuit).",
            es: "Instalar breaker estándar de 20A en espacio 13 (Baño; protegido por contactos GFCI en muro).",
            ru: "Установите обычный автомат 20А на Ванную (#13), где УЗО стоит в розетках на стене."
          },
          {
            id: "p2d",
            en: "Compare room circuits 10 and 17 to E-06A; leave all six spare spaces empty.",
            es: "Comparar circuitos 10 y 17 con E-06A; dejar vacíos los seis espacios de reserva.",
            ru: "Сверьте розеточные линии (10 и 17) с E-06A. Резервные места оставьте пустыми."
          },
          {
            id: "p2e",
            en: "The laundry closet light stays on its own existing circuit; trace its breaker.",
            es: "La luz del clóset de lavandería se queda en su propio circuito existente; rastrear su interruptor.",
            ru: "Свет кладовой прачечной остаётся на своей существующей линии; найдите её автомат."
          }
        ],
        guardEn: "Never put a Dual-Function breaker on a circuit that already has a wall GFCI — stacked GFCIs cause nuisance trips.",
        guardEs: "Nunca pongas breaker Doble Función donde ya hay contacto GFCI en muro — dos GFCIs en serie causan disparos falsos.",
        guardRu: "Не ставьте дифавтомат перед розетками со встроенным УЗО во избежание ложных срабатываний.",
        checkEn: "Compare the actual can, branch labels and protective devices to the proposed directory before installation.",
        checkEs: "Comparar el gabinete, etiquetas y protecciones reales con el directorio propuesto antes de instalar.",
        checkRu: "Сверьте корпус, метки и аппараты защиты с предлагаемой схемой до монтажа."
      },
      {
        num: 3,
        pillEn: "3. Neutral & Landing",
        pillEs: "3. Neutro y Conexión",
        pillRu: "3. Ноль и сборка",
        badgeEn: "Step 3 of 3 · Cable entry and terminal identification",
        badgeEs: "Paso 3 de 3 · Entradas y bornes",
        badgeRu: "Шаг 3 из 3 · Кабельные вводы и клеммы",
        titleEn: "Identify cable entries, neutral paths and grounds",
        titleEs: "Identificar entradas, neutros y tierras",
        titleRu: "Обозначьте кабельные вводы, нейтрали и заземление",
        svgFn: buildStep3BusbarSvg,
        whereEn: "Work inside the de-energized Subpanel ONLY after the main feeder is landed and inspected.",
        whereEs: "Trabaja dentro del Subtablero sin energía SOLO después de conectar y aprobar el alimentador principal.",
        whereRu: "Собирайте обесточенный щит ТОЛЬКО после подключения и проверки вводного кабеля.",
        grabRows: [
          {
            key: t("Torque Screwdriver", "Destornillador de Torque", "Динамометрическая отвёртка"),
            val: t("Tighten lugs to the inch-pound chart inside the Eaton panel door", "Aprieta terminales según la tabla en libras-pulgada de la puerta Eaton", "Затяжка клемм по таблице момента на дверце Eaton"),
            tag: "in-lbs"
          },
          {
            key: t("Directory Card & Cover", "Directorio y Tapa", "Опись и крышка"),
            val: t("Printed 20-space directory label + flush cover + blank filler plates", "Etiqueta impresa de 20 circuitos + tapa al ras + tapones ciegos", "Печатная таблица 20 линий + крышка + заглушки"),
            tag: "1–20 card"
          }
        ],
        actions: [
          {
            id: "p3a",
            en: "Keep the neutral bar 100% isolated (floating) from the metal box — do NOT install the green bonding screw.",
            es: "Mantén la barra de neutros 100% aislada del gabinete metálico — NO pongas el tornillo verde de unión.",
            ru: "Оставьте нулевую шину полностью изолированной от корпуса — НЕ вкручивайте зелёный винт."
          },
          {
            id: "p3b",
            en: "Land bare copper grounds on the ground bar, and put only 1 white neutral wire in each neutral-bar hole.",
            es: "Conectar tierras desnudas en la barra de tierra y pon solo 1 cable blanco neutro por cada orificio.",
            ru: "Подключите голую землю на шину PE, а белые нули — строго по 1 проводу в гнездо."
          },
          {
            id: "p3c",
            en: "Identify the actual breaker model for each circuit.",
            es: "Identificar el modelo de cada interruptor.",
            ru: "Определите модель автомата."
          },
          {
            id: "p3c2",
            en: "Use its marked load-neutral terminal or neutral path as applicable; a plug-on-neutral breaker and a pigtail breaker have different connections.",
            es: "Seguir la conexión de neutro indicada en su etiqueta; los modelos con neutro enchufable y los de chicote se conectan de manera distinta.",
            ru: "Используйте подключение нейтрали по его маркировке; схемы plug-on-neutral и с выводом различаются."
          },
          {
            id: "p3d",
            en: "Match the cable label to its circuit and destination.",
            es: "Vincular la etiqueta del cable con su circuito y destino.",
            ru: "Сопоставьте метку кабеля с цепью и потребителем."
          },
          {
            id: "p3d2",
            en: "Record the actual KO, listed connector and terminal assignment in the directory. An open-panel photo is optional.",
            es: "Anotar el orificio, conector listado y borne reales en el directorio. La foto del tablero abierto es opcional.",
            ru: "Занесите в перечень фактический ввод, подходящий кабельный зажим и клемму. Фото открытого щита по желанию."
          }
        ],
        guardEn: "Keep the Subpanel neutral isolated and equipment grounds bonded to the enclosure. Terminal arrangement, ratings and torque come from the actual panel, bar and breaker labels.",
        guardEs: "Aislar los neutros y unir la barra de tierra al gabinete. Identificar disposición, capacidad y par de apriete en las etiquetas reales del tablero, barra e interruptores.",
        guardRu: "Нейтраль субщита изолирована, защитная шина соединена с корпусом. Расположение, допустимые жилы и момент затяжки сверяются с маркировкой фактического оборудования.",
        checkEn: "Circuit directory, entry map, terminal ratings and side-entry clearance checked at the actual enclosure. A photo can document the check.",
        checkEs: "Verificar directorio, entradas, bornes y espacio lateral en el gabinete real. Una foto puede documentar la revisión.",
        checkRu: "Сверьте перечень цепей, вводы, клеммы и боковой зазор на самом щите. Можно приложить фото."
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
    return '<details id="u4-circuit-inspector" class="u4h-card"' + (state.inspectorOpen ? " open" : "") + ' style="margin-top:12px;padding:10px 14px;">' +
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
      /* The hold bar keeps only the three active holds, in the strip's own words; the full strip text sits,
         word for word, in the collapsed "Plan measurements and active holds" panel under it (as K-S4 and attic). */
      holdEl.innerHTML = '<strong>' + esc(t("Subpanel Holds:", "Pausas Subtablero:", "Паузы щита:")) + '</strong> ' +
        esc(t("Hold side-entry notches & wall closure until feeder check · Hold wire pull for #10 and #17 · Keep neutral bar unbonded.",
              "Pausa muescas laterales y cierre hasta revisar alimentador · No jalar cable del #10 ni del #17 · Neutro aislado sin tornillo verde.",
              "Пауза боковых вводов до сверки фидера · Протяжка №10 и №17 отложена · Шина нуля изолирована."));
      var factPanel = document.getElementById("u4PlanFacts");
      if (factPanel) {
        var wasOpen = factPanel.open;
        factPanel.innerHTML = '<summary>' + esc(t("Plan measurements and active holds (3)", "Medidas del plano y candados activos (3)", "Размеры плана и активные паузы (3)")) + '</summary>' +
          '<div class="u4-plan-facts-body"><div class="u4h-fact-strip"><div class="u4h-fact-hold" data-u4-hold="subpanel"><strong>' +
          esc(t("Subpanel Holds:", "Pausas Subtablero:", "Паузы щита:")) + '</strong> ' +
          esc(t("Hold side-entry notches & wall closure until feeder check · Hold wire pull for #10 and #17 · Owner, 2026-12-06 16:30 PT: Romex to the ten new room outlets pulled to the junction box now, not connected · New room outlets: Romex fished into old-work boxes, no empty tube · Spare conduits: more than one (owner); OPEN: recommended two 1-1/4 in. EMT; not yet accepted · Keep neutral bar unbonded.",
              "Pausa muescas laterales y cierre hasta revisar alimentador · No jalar cable del #10 ni del #17 · Dueña, 2026-12-06 16:30 PT: el Romex de los diez contactos nuevos se tiende a la caja de conexiones ya, sin conectar · Contactos nuevos: Romex guiado a cajas de remodelación, sin tubo vacío · Tubos de reserva: más de uno (dueña); ABIERTO: se recomiendan dos EMT de 1-1/4 pulg.; aún no aceptado · Neutro aislado sin tornillo verde.",
              "Пауза боковых вводов до сверки фидера · Протяжка №10 и №17 отложена · Владелица, 2026-12-06 16:30 PT: Romex к десяти новым розеткам протянуть до коробки сейчас, не подключать · Новые розетки: Romex в ремонтные коробки, без пустой трубы · Резервные трубы: больше одной (владелица); ОТКРЫТО: рекомендуются две трубы EMT 1-1/4 дюйма; ещё не принято · Шина нуля изолирована.")) + '</div></div></div>';
        factPanel.open = wasOpen;
      }
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Enclosure:", "Gabinete:", "Щит:")) + '</strong> ' + esc(t('Eaton BRP20L125G (20 spaces) · Top handle max 79" high', 'Eaton BRP20L125G (20 espacios) · Manija superior máx. 79" alto', 'Eaton BRP20L125G (20 мест) · Верхний рычаг макс. 79"')) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Room Plans ▾", "Opciones y Cuartos ▾", "Опции и комнаты ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 3 Steps", "Ver los 3 Pasos", "Все 3 шага")) + '</button>' +
          '<a class="u4h-btn" href="../kitchen-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Kitchen #1–#9 Plan →", "Cocina #1–#9 →", "Кухня #1–#9 →")) + '</a>' +
          '<a class="u4h-btn" href="../bathroom-electrical/index.html" style="text-decoration:none;font-size:0.8rem;">' + esc(t("Bathroom #13 Plan →", "Baño #13 →", "Ванная #13 →")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Subpanel Plan — 20-Space Schedule & Box (Steps 1–3)", "Plano del Subtablero — 20 Espacios y Caja (Pasos 1–3)", "План щитка столовой — 20 мест и монтаж (Шаги 1–3)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered subpanel steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var priorDrawings = host.querySelector("#u4-working-drawings");
    if (priorDrawings) state.drawingsOpen = priorDrawings.open;
    var priorInspector = host.querySelector("#u4-circuit-inspector");
    if (priorInspector) state.inspectorOpen = priorInspector.open;
    var body = "";
    if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderSlotInspector();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length);
      if (idx === 1) body += renderSlotInspector();
    }

    /* Whole-plan link bar: stays visible on screen and when printing the current part in the displayed language. */
    var kPart1Href = "../kitchen-electrical/packets/" + (state.lang === "es" ? "g-1-es.pdf" : "g-1-en.pdf");
    var kBuilderHref = "../kitchen-electrical/packets/" + (state.lang === "es" ? "k-1-es.pdf" : "k-1-en.pdf");
    var wholePlanBar = '<div id="u4hWholePlanLinks" class="u4h-card u4h-whole-plan-links">' +
      '<strong>' + esc(t("Whole plan (PDF):", "Plan completo (PDF):", "Полный план (PDF):")) + '</strong> ' +
      esc(t("Rooms outside the kitchen (R13): ", "Cuartos fuera de la cocina (R13, en inglés): ", "Комнаты вне кухни (R13, на английском): ")) +
      '<a href="./diy-en.pdf">' + esc(t("Guided Plan", "Plan guiado", "Пошаговый план")) + '</a> · ' +
      '<a href="./builder-en.pdf">' + esc(t("Builder Plan", "Plan de obra", "Рабочий план")) + '</a>. ' +
      esc(t("Dining Subpanel (Kitchen R14, Part 1): ", "Subtablero del Comedor (Cocina R14, Parte 1): ", "Щиток столовой (Кухня R14, часть 1): ")) +
      '<a href="' + esc(kPart1Href) + '">' + esc(t("Guided", "Guiado", "Пошаговый")) + '</a> · ' +
      '<a href="' + esc(kBuilderHref) + '">' + esc(t("Builder", "De obra", "Рабочий")) + '</a>.' +
    '</div>';

    /* The issued master-sheet drawings (panel map, schedule, open items, attic branches) sit in one collapsed
       panel below the active step so the primary step drawing stays high on mobile; nothing in them changes. */
    var drawings = '<details id="u4-working-drawings" class="u4-plan-facts"' + (state.drawingsOpen ? " open" : "") + '>' +
      '<summary>' + esc(t("Working drawings: panel map, schedule, attic branches", "Dibujos de trabajo: tablero, tabla, ramales del ático", "Рабочие чертежи: щит, таблица, чердак")) + '</summary>' +
      '<div class="u4-plan-facts-body"><u4-master-details lang="' + esc(state.lang) + '"></u4-master-details></div></details>';
    host.innerHTML = top + headerCard + body + wholePlanBar + drawings;

    var topPdfBtn = document.getElementById("u4hPdfBtn");
    if (topPdfBtn) {
      var printHint = t("Print current part (whole plan linked on page)", "Imprimir esta parte (plan completo enlazado en la página)", "Печать текущего шага (ссылка на полный план ниже)");
      topPdfBtn.setAttribute("title", printHint);
      topPdfBtn.setAttribute("aria-label", printHint);
    }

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
        summary: "Subpanel Plan (Eaton BRP20L125G 20-Space) · Step " + cur.num + "/3: " + cur.titleEn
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
        summary: "Subpanel Plan (20-Space) · Step " + cur.num + "/3 (" + cur.titleEn + ")"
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
        planId: "dining-subpanel",
        room: "electrical",
        titleEn: "Subpanel Plan (20-Space Schedule)",
        titleEs: "Plano del Subtablero (20 Espacios)",
        titleRu: "План щитка столовой (20 мест)",
        getContext: function () { return window.U4PLAN.getState().summary; }
      });
    }

    /* Printing gives the part currently on screen, in the language currently on screen, with #u4hWholePlanLinks included. */
    document.addEventListener("click", function (ev) {
      var pdfBtn = ev.target && ev.target.closest ? ev.target.closest("#u4hPdfBtn") : null;
      if (!pdfBtn) return;
      ev.preventDefault();
      ev.stopPropagation();
      window.print();
    }, true);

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
