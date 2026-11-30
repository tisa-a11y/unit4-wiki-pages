/* ============================================================================
   Unit 4 Bathroom — Complete Actionable + Concept 5-Tab Master Plan (Rev R4)
   EN | ES | RU · Light/Dark · 1440px & 390px · Zero $ · Zero D04 · Zero Alex
   Strict Data-Driven Render from ./bathroom-plan-data.json
   ============================================================================ */
(function () {
  "use strict";

  var IMG_BASE = "../../wiki-images/bathroom-r4/";
  var PDF_EN = "../../wiki-pdfs/2026-11-29_U4_Bathroom_Master-Plan_RevR4_EN.pdf";
  var PDF_ES = "../../wiki-pdfs/2026-11-29_U4_Bathroom_Master-Plan_RevR4_ES.pdf";

  var TABS = [
    { id: "steps", en: "1. Build Sequence", es: "1. Secuencia", ru: "1. Этапы" },
    { id: "materials", en: "2. Materials & SKUs", es: "2. Materiales", ru: "2. Материалы" },
    { id: "wainscot", en: "3. Wainscot & Cuts", es: "3. Lambrín y Cortes", ru: "3. Панели и раскрой" },
    { id: "tile", en: "4. Tile & Site Photos", es: "4. Azulejo y Fotos", ru: "4. Плитка и фото" },
    { id: "plan", en: "5. Plan, #13 & PDFs", es: "5. Plano, #13 y PDFs", ru: "5. План, #13 и PDF" }
  ];

  var CAT_LABELS = {
    all: { en: "All Categories", es: "Todas", ru: "Все категории" },
    tile_and_setting: { en: "Tile & Setting", es: "Azulejo y Adhesivo", ru: "Плитка и клей" },
    wainscot_and_trim_18_stick: { en: "Wainscot & Trim", es: "Lambrín y Molduras", ru: "Панели и наличники" },
    electrical_circuit_13: { en: "Electrical #13", es: "Eléctrico #13", ru: "Электрика #13" },
    plumbing_and_fixtures: { en: "Plumbing & Fixtures", es: "Plomería y Muebles", ru: "Сантехника" },
    framing_door_window_blocking: { en: "Framing & Blocking", es: "Estructura y Refuerzos", ru: "Каркас и закладные" },
    returns_and_holds: { en: "Returns & Holds", es: "Devoluciones y Pausas", ru: "Возвраты и паузы" }
  };

  var STATUS_LABELS = {
    all: { en: "All Statuses", es: "Todos", ru: "Все статусы" },
    on_site: { en: "On Site", es: "En Obra", ru: "На объекте" },
    verify_stock: { en: "Verify Stock", es: "Verificar Stock", ru: "Проверить остаток" },
    to_buy: { en: "To Buy", es: "Por Comprar", ru: "Купить" },
    return_pending: { en: "Return Now", es: "Devolver", ru: "Вернуть" }
  };

  var state = {
    lang: "en",
    step: "steps",
    bomStatus: "all",
    bomCategory: "all",
    combo: "A",
    selectedDevice: "BFAN",
    data: null,
    lastScaleInfo: { scaleX: 6, scaleY: 6, ratio: 1 }
  };

  function normLang(raw) {
    var s = String(raw || "").trim().toLowerCase();
    if (s === "ru" || s.indexOf("ru-") === 0) return "ru";
    if (s === "es" || s.indexOf("es-") === 0) return "es";
    return "en";
  }

  function pick(en, es, ru) {
    if (state.lang === "ru") return ru != null ? ru : en;
    if (state.lang === "es") return es != null ? es : en;
    return en;
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function cleanUiText(s) {
    var out = String(s == null ? "" : s);
    out = out.replace(/\b6[A-Za-z0-9]{15}\b/g, "");
    out = out.replace(/\bREQ-\d{8}-\d+\b/g, "");
    out = out.replace(/\(\s*[,;\s]*\)/g, "");
    out = out.replace(/\bx_elev\s*=\s*/gi, "Elev. ");
    out = out.replace(/\by_plan\s*=\s*/gi, "Plan Y ");
    out = out.replace(/\b([A-Za-z])\s*=\s*([0-9])/g, "$1 $2");
    out = out.replace(/\bD04\b/g, "Dining Subpanel");
    out = out.replace(/\bAlex\b/gi, "Ervin & Joel");
    out = out.replace(/\$/g, "");
    out = out.replace(/\b[a-z]{2,}_[a-z0-9_]{3,}\b/g, function (m) {
      return m.replace(/_/g, " ");
    });
    out = out.replace(/\s{2,}/g, " ").trim();
    return out;
  }

  function clampWords(s, maxWords) {
    var cleaned = cleanUiText(s);
    var words = cleaned.split(/\s+/).filter(Boolean);
    if (words.length <= maxWords) return cleaned;
    return words.slice(0, maxWords).join(" ").replace(/[,;:\-]+$/, "") + ".";
  }

  function locField(obj, base) {
    if (!obj) return "";
    var v = obj[base + "_" + state.lang];
    if (v == null || v === "") v = obj[base + "_en"];
    return cleanUiText(v || "");
  }

  function statusClass(st) {
    if (st === "on_site") return "is-ok";
    if (st === "verify_stock") return "is-warn";
    if (st === "return_pending") return "is-alert";
    return "is-info";
  }

  function statusLabel(st) {
    var row = STATUS_LABELS[st] || { en: cleanUiText(st), es: cleanUiText(st), ru: cleanUiText(st) };
    return pick(row.en, row.es, row.ru);
  }

  function catLabel(cat) {
    var row = CAT_LABELS[cat] || { en: cleanUiText(cat), es: cleanUiText(cat), ru: cleanUiText(cat) };
    return pick(row.en, row.es, row.ru);
  }

  function readHashStep() {
    var h = String(window.location.hash || "").replace(/^#/, "");
    var cand = "";
    if (h) {
      var m = h.match(/(?:^|&)step=([a-z0-9_-]+)/i);
      cand = m ? m[1].toLowerCase() : h.toLowerCase();
    }
    if (!cand) {
      try {
        var p = new URLSearchParams(window.location.search || "");
        cand = String(p.get("step") || "").trim().toLowerCase();
      } catch (_) {}
    }
    for (var i = 0; i < TABS.length; i++) {
      if (TABS[i].id === cand) return cand;
    }
    return null;
  }

  function setStep(nextId, updateHash) {
    var valid = false;
    for (var i = 0; i < TABS.length; i++) {
      if (TABS[i].id === nextId) { valid = true; break; }
    }
    state.step = valid ? nextId : "steps";
    if (updateHash !== false) {
      try { window.history.replaceState(null, "", "#step=" + state.step); } catch (_) {}
    }
    renderAll();
  }

  function renderHoldStrip() {
    var el = document.getElementById("u4hHoldStrip");
    if (!el) return;
    el.className = "u4h-hold-strip is-danger";
    el.innerHTML =
      "<strong>" + esc(pick(
        "ACTIVE FIELD HOLDS:",
        "PAUSAS ACTIVAS EN OBRA:",
        "АКТИВНЫЕ СТОП-УСЛОВИЯ:"
      )) + "</strong> " +
      esc(pick(
        "Replace window + 1×6 pine casing BEFORE Ervin & Joel (returning Tue Dec 1) set wall tile. Complete 3 tape checks before sawing 18 wainscot sticks.",
        "Reemplazar ventana + chambrana pino 1×6 ANTES de que Ervin y Joel (regresan martes 1 dic) coloquen azulejo. Hacer 3 revisiones de cinta antes de cortar 18 tiras.",
        "Заменить окно и наличник 1×6 ДО укладки плитки (Эрвин и Джоэл возвращаются во вт 1 дек). Провести 3 замера до распила 18 реек."
      ));
  }

  function renderTabBar() {
    var html = '<nav class="u4h-steps" role="tablist" aria-label="' + esc(pick("Plan sections", "Secciones del plano", "Разделы плана")) + '">';
    for (var i = 0; i < TABS.length; i++) {
      var t = TABS[i];
      var active = t.id === state.step;
      html += '<button type="button" role="tab" class="u4h-step-btn' + (active ? " is-active" : "") + '" data-step="' + t.id + '" aria-selected="' + (active ? "true" : "false") + '">' +
        esc(pick(t.en, t.es, t.ru)) + "</button>";
    }
    html += "</nav>";
    return html;
  }

  function renderPdfBar() {
    return (
      '<div class="u4b-pdf-bar">' +
        '<div><strong>' + esc(pick("Official 6-Sheet Master Plan PDF (Rev R4 · B-01 to B-06)", "PDF Maestro Oficial de 6 Hojas (Rev R4 · B-01 a B-06)", "Официальный мастер-PDF 6 листов (Ред. R4 · B-01–B-06)")) + '</strong>' +
        '<span> — ' + esc(pick("Print-ready shop drawings and schedules", "Planos y listas listos para obra", "Рабочие чертежи и ведомости для печати")) + '</span></div>' +
        '<div class="u4b-pdf-actions">' +
          '<a class="u4h-mini-btn primary" href="' + PDF_EN + '" target="_blank" rel="noopener">' + esc(pick("Open EN PDF", "Abrir PDF EN", "Открыть EN PDF")) + '</a>' +
          '<a class="u4h-mini-btn" href="' + PDF_ES + '" target="_blank" rel="noopener">' + esc(pick("Open ES PDF", "Abrir PDF ES", "Открыть ES PDF")) + '</a>' +
        '</div>' +
      '</div>'
    );
  }

  /* ========================== TAB 1: BUILD SEQUENCE ========================== */
  function renderStepsTab() {
    var d = state.data;
    var kpis = d.key_fact_cards || [];
    var holds = d.active_holds || [];
    var phases = d.steps_8_phase || [];

    var html = '<section class="u4h-card">';
    html += '<div class="u4h-card-head"><div>' +
      '<h1 class="u4h-title">' + esc(pick("Bathroom Master Plan — 8-Phase Build Sequence (Rev R4)", "Plan Maestro del Baño — Secuencia de 8 Fases (Rev R4)", "Мастер-план ванной — 8 этапов монтажа (Ред. R4)")) + '</h1>' +
      '<p class="u4h-sub">' + esc(pick("Follow phases P1 through P8 in order. Hold every photo gate before closing walls.", "Sigue las fases P1 a P8 en orden. Completa cada foto de verificación antes de cerrar muros.", "Выполняйте этапы P1–P8 по порядку. Фиксируйте фото до закрытия стен.")) + '</p>' +
    '</div></div>';

    html += '<div class="u4b-hero-card u4-zoom-wrap">' +
      '<img src="' + IMG_BASE + '2026-11-29_Unit4-Bathroom-RevR4-4Stage-Construction-Sequence.jpg" alt="' + esc(pick("4-Stage Bathroom Construction Sequence Diagram", "Diagrama de Secuencia Constructiva de 4 Etapas", "Схема 4 этапов ремонта ванной")) + '" loading="eager">' +
      '<div class="u4b-hero-cap">' + esc(pick("Visual construction sequence: framing & blocking, wet-zone tile, 3-bay wainscot trim, and final fixtures.", "Secuencia visual: estructura y refuerzos, azulejo en zona húmeda, lambrín de 3 paneles y muebles finales.", "Визуальная последовательность: каркас, плитка мокрой зоны, 3-секционные панели и чистовая установка.")) + '</div>' +
    '</div>';

    if (kpis.length) {
      html += '<div class="u4h-kpi-grid">';
      for (var k = 0; k < kpis.length; k++) {
        var card = kpis[k][state.lang] || kpis[k].en || {};
        html += '<div class="u4h-kpi">' +
          '<div class="u4h-kpi-lbl">' + esc(cleanUiText(card.label || "")) + '</div>' +
          '<div class="u4h-kpi-val is-info">' + esc(cleanUiText(card.value || "")) + '</div>' +
          '<div class="u4h-kpi-sub">' + esc(clampWords(card.sub || "", 24)) + '</div>' +
        '</div>';
      }
      html += '</div>';
    }

    if (holds.length) {
      html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("Active Pre-Cut & Tile Holds", "Pausas Activas Antes de Cortar o Pegar", "Активные стоп-условия")) + '</h2></div>';
      for (var h = 0; h < holds.length; h++) {
        var htxt = holds[h][state.lang] || holds[h].en || "";
        html += '<div class="u4h-info-box" style="margin-bottom:8px;">' +
          '<p style="margin:0;">' + esc(clampWords(htxt, 40)) + '</p>' +
        '</div>';
      }
    }

    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("Phases P1 to P8 (Field Checklist)", "Fases P1 a P8 (Lista de Campo)", "Этапы P1–P8 (Чек-лист работ)")) + '</h2></div>';
    for (var p = 0; p < phases.length; p++) {
      var ph = phases[p];
      var stepsArr = ph["steps_" + state.lang] || ph.steps_en || [];
      html += '<article class="u4b-phase-card">' +
        '<div class="u4b-phase-hdr">' +
          '<h3 class="u4b-phase-title">P' + esc(ph.phase) + ' · ' + esc(locField(ph, "title")) + '</h3>' +
          '<div style="display:flex;gap:6px;flex-wrap:wrap;">' +
            '<span class="u4b-pill-badge is-info">' + esc(cleanUiText(ph.owner || "")) + '</span>' +
            (ph.active_blocker ? '<span class="u4b-pill-badge is-alert">' + esc(pick("HOLD GATE", "PAUSA ACTIVA", "СТОП-ЭТАП")) + '</span>' : '') +
            (ph.verification_photo_gate ? '<span class="u4b-pill-badge is-warn">' + esc(pick("Photo Gate", "Foto Requerida", "Фото-контроль")) + '</span>' : '') +
          '</div>' +
        '</div>' +
        '<ul class="u4h-info-list">';
      for (var s = 0; s < stepsArr.length; s++) {
        html += '<li>' + esc(clampWords(stepsArr[s], 28)) + '</li>';
      }
      html += '</ul></article>';
    }

    html += '</section>';
    return html;
  }

  /* ========================== TAB 2: MATERIALS & SKUS ========================== */
  function renderMaterialsTab() {
    var bom = state.data.materials_bom || [];
    var statuses = ["all", "on_site", "verify_stock", "to_buy", "return_pending"];
    var cats = [
      "all",
      "tile_and_setting",
      "wainscot_and_trim_18_stick",
      "electrical_circuit_13",
      "plumbing_and_fixtures",
      "framing_door_window_blocking",
      "returns_and_holds"
    ];

    var filtered = bom.filter(function (item) {
      if (state.bomStatus !== "all" && item.status !== state.bomStatus) return false;
      if (state.bomCategory !== "all" && item.category !== state.bomCategory) return false;
      return true;
    });

    var counts = { on_site: 0, verify_stock: 0, to_buy: 0, return_pending: 0 };
    for (var i = 0; i < bom.length; i++) {
      if (counts[bom[i].status] != null) counts[bom[i].status]++;
    }

    var html = '<section class="u4h-card">';
    html += '<div class="u4h-card-head"><div>' +
      '<h1 class="u4h-title">' + esc(pick("Bathroom Materials & SKU Schedule (30 Items)", "Materiales y SKUs del Baño (30 Artículos)", "Материалы и артикулы ванной (30 позиций)")) + '</h1>' +
      '<p class="u4h-sub">' + esc(pick("Filter by stock status or trade group. Verify on-site counts before placing new orders.", "Filtra por estado o especialidad. Verifica existencias en obra antes de comprar.", "Фильтруйте по статусу или разделу. Проверьте остатки на объекте перед закупкой.")) + '</p>' +
    '</div></div>';

    html += '<div class="u4h-kpi-grid">' +
      '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(statusLabel("on_site")) + '</div><div class="u4h-kpi-val is-ok">' + counts.on_site + '</div></div>' +
      '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(statusLabel("verify_stock")) + '</div><div class="u4h-kpi-val is-warn">' + counts.verify_stock + '</div></div>' +
      '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(statusLabel("to_buy")) + '</div><div class="u4h-kpi-val is-info">' + counts.to_buy + '</div></div>' +
      '<div class="u4h-kpi"><div class="u4h-kpi-lbl">' + esc(statusLabel("return_pending")) + '</div><div class="u4h-kpi-val is-fail">' + counts.return_pending + '</div></div>' +
    '</div>';

    html += '<div class="u4h-controls">' +
      '<div class="u4h-ctrl-row"><span class="u4h-ctrl-lbl">' + esc(pick("Status:", "Estado:", "Статус:")) + '</span><div class="u4h-pill-group">';
    for (var si = 0; si < statuses.length; si++) {
      var st = statuses[si];
      html += '<button type="button" class="u4h-pill' + (state.bomStatus === st ? " is-active" : "") + '" data-bom-status="' + st + '">' + esc(statusLabel(st)) + '</button>';
    }
    html += '</div></div>' +
      '<div class="u4h-ctrl-row"><span class="u4h-ctrl-lbl">' + esc(pick("Trade:", "Área:", "Раздел:")) + '</span><div class="u4h-pill-group">';
    for (var ci = 0; ci < cats.length; ci++) {
      var c = cats[ci];
      html += '<button type="button" class="u4h-pill' + (state.bomCategory === c ? " is-active" : "") + '" data-bom-cat="' + c + '">' + esc(catLabel(c)) + '</button>';
    }
    html += '</div></div></div>';

    html += '<p class="u4h-sub" style="margin:6px 0 10px;">' + esc(pick(
      "Showing " + filtered.length + " of " + bom.length + " items.",
      "Mostrando " + filtered.length + " de " + bom.length + " artículos.",
      "Показано " + filtered.length + " из " + bom.length + " позиций."
    )) + '</p>';

    html += '<div class="u4b-bom-list">';
    for (var b = 0; b < filtered.length; b++) {
      var it = filtered[b];
      var note = locField(it, "notes");
      html += '<div class="u4b-bom-row">' +
        '<div class="u4b-bom-main">' +
          '<div class="u4b-bom-name">' + esc(locField(it, "name")) + '</div>' +
          '<div class="u4b-bom-meta">' +
            esc(pick("SKU: ", "SKU: ", "Арт.: ")) + esc(cleanUiText(it.sku_or_model || "TBD")) +
            ' · ' + esc(pick("Net: ", "Neto: ", "Нетто: ")) + esc(cleanUiText(it.qty_net || "-")) +
            ' · ' + esc(pick("Order: ", "Pedido: ", "Заказ: ")) + esc(cleanUiText(it.qty_gross || "-")) +
          '</div>' +
          (note ? '<div class="u4h-item-note" style="margin-top:4px;">' + esc(clampWords(note, 34)) + '</div>' : '') +
        '</div>' +
        '<div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;">' +
          '<span class="u4b-pill-badge">' + esc(catLabel(it.category)) + '</span>' +
          '<span class="u4b-pill-badge ' + statusClass(it.status) + '">' + esc(statusLabel(it.status)) + '</span>' +
        '</div>' +
      '</div>';
    }
    html += '</div></section>';
    return html;
  }

  /* ========================== TAB 3: WAINSCOT & 18-STICK CUTS ========================== */
  function buildVerticalStackSvg() {
    var s = 8; // 1 in = 8 px (equal axis 1:1)
    var totalH = 44 * s; // 352 px
    var svgW = 520;
    var svgH = totalH + 64;
    var y0 = svgH - 34;
    function yAt(aff) { return y0 - aff * s; }

    var bands = [
      { a: 0, b: 0.125, fill: "#94a3b8", lbl: pick('0"–1/8" Shim + Silicone', '0"–1/8" Calza + Silicón', '0"–1/8" Клин + силикон') },
      { a: 0.125, b: 7.25, fill: "#cbd5e1", lbl: pick('1/8"–7-1/4" 1×8 Baseboard (7-1/8" net)', '1/8"–7-1/4" Rodapié 1×8 (7-1/8" neto)', '1/8"–7-1/4" Плинтус 1×8') },
      { a: 7.25, b: 36.5, fill: "#e2e8f0", lbl: pick('7-1/4"–36-1/2" 1×3 Stiles (29-1/4" H)', '7-1/4"–36-1/2" Verticales 1×3 (29-1/4")', '7-1/4"–36-1/2" Стойки 1×3 (29-1/4")') },
      { a: 36.5, b: 42.0, fill: "#cbd5e1", lbl: pick('36-1/2"–42" 1×6 Top Rail (5-1/2" net)', '36-1/2"–42" Riel Superior 1×6', '36-1/2"–42" Верхняя рейка 1×6') },
      { a: 42.0, b: 43.0, fill: "#0f766e", lbl: pick('42"–43" Cap Nose (43" AFF Datum)', '42"–43" Remate Superior (43" SNPT)', '42"–43" Верхний карниз (43" AFF)') }
    ];

    var rects = "";
    for (var i = 0; i < bands.length; i++) {
      var b = bands[i];
      var yTop = yAt(b.b);
      var h = Math.max(3, (b.b - b.a) * s);
      var yMid = yTop + h / 2 + 4;
      rects += '<rect x="70" y="' + yTop.toFixed(1) + '" width="120" height="' + h.toFixed(1) + '" fill="' + b.fill + '" stroke="#1e293b" stroke-width="1.2"/>';
      rects += '<line x1="190" y1="' + (yTop + h / 2).toFixed(1) + '" x2="215" y2="' + (yTop + h / 2).toFixed(1) + '" stroke="#64748b" stroke-dasharray="3 2"/>';
      rects += '<text x="222" y="' + yMid.toFixed(1) + '" font-size="12" font-family="ui-monospace,monospace" fill="currentColor">' + esc(b.lbl) + '</text>';
    }
    // Inner panel bead inset inside stile zone
    rects += '<rect x="86" y="' + yAt(35.4375).toFixed(1) + '" width="88" height="' + ((35.4375 - 8.3125) * s).toFixed(1) + '" fill="#f8fafc" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 2"/>';
    rects += '<text x="130" y="' + yAt(21.8).toFixed(1) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="#334155">27-1/8" H</text>';

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(pick("1:1 Wainscot Vertical Stack Cross Section", "Corte Vertical 1:1 del Lambrín", "Вертикальный разрез панелей 1:1")) + '">' +
      '<line x1="40" y1="' + y0 + '" x2="490" y2="' + y0 + '" stroke="#0f172a" stroke-width="2"/>' +
      '<text x="42" y="' + (y0 + 16) + '" font-size="11" font-family="ui-monospace,monospace" fill="currentColor">0" AFF (Finished Tile Floor)</text>' +
      rects +
    '</svg></div>';
  }

  function renderWainscotTab() {
    var sched = (state.data.actionable_shop_schedules || {}).wainscot_18_stick_cut_list || {};
    var sticks = sched.sticks_1_to_18_yield_map || [];
    var ticks = sched.tape_measure_layout_ticks_in || {};

    var html = '<section class="u4h-card">';
    html += '<div class="u4h-card-head"><div>' +
      '<h1 class="u4h-title">' + esc(pick("3-Bay Wainscot Carpentry & 18-Stick Cut Map", "Lambrín de 3 Paneles y Cortes de 18 Tiras", "3-секционные панели и раскрой 18 реек")) + '</h1>' +
      '<p class="u4h-sub">' + esc(pick("Verify 3 blue-tape room spans before cutting any 96-inch stock. Switch Combo A (Pine) or Combo B (MDF) for SKUs.", "Verifica 3 claros con cinta azul antes de cortar tiras de 96 pulgadas. Cambia Combo A (Pino) o Combo B (MDF).", "Проверьте 3 пролёта лентой до распила реек 96 дюймов. Выберите вариант A (сосна) или B (МДФ).")) + '</p>' +
    '</div>' +
    '<div class="u4h-pill-group">' +
      '<button type="button" class="u4h-pill' + (state.combo === "A" ? " is-active" : "") + '" data-combo="A">' + esc(pick("Combo A: Primed Pine", "Combo A: Pino", "Вариант A: Сосна")) + '</button>' +
      '<button type="button" class="u4h-pill' + (state.combo === "B" ? " is-active" : "") + '" data-combo="B">' + esc(pick("Combo B: Primed MDF", "Combo B: MDF", "Вариант B: МДФ")) + '</button>' +
    '</div></div>';

    // 3 Design & Shop Diagrams
    html += '<div class="u4b-img-grid is-three">' +
      '<figure class="u4b-hero-card u4-zoom-wrap" style="margin:0;">' +
        '<img src="' + IMG_BASE + '2026-11-26_Unit4-Bathroom-RevR3-Locked-3Bay-3-Wall-Elevations.jpg" alt="' + esc(pick("Design Concept: 3-Wall Wainscot Elevations", "Concepto: Alzados 3 Muros", "Концепт: Развёртки 3 стен")) + '" loading="eager">' +
        '<figcaption class="u4b-hero-cap">' + esc(pick("Concept Render: Locked 3-Bay Elevations (West, East, South).", "Render Conceptual: Alzados de 3 Paneles (Oeste, Este, Sur).", "Концепт-рендер: Развёртки 3 стен.")) + '</figcaption>' +
      '</figure>' +
      '<figure class="u4b-hero-card u4-zoom-wrap" style="margin:0;">' +
        '<img src="' + IMG_BASE + '2026-11-26_Unit4-Bathroom-RevR3-Locked-3Bay-West-Wall-Orthographic.jpg" alt="' + esc(pick("Design Concept: West Wall Orthographic", "Concepto: Alzado Ortográfico Oeste", "Концепт: Ортогональ западной стены")) + '" loading="eager">' +
        '<figcaption class="u4b-hero-cap">' + esc(pick("Concept Render: West Wall Symmetry (Mirror + Twin Sconces).", "Render Conceptual: Simetría Muro Oeste (Espejo y Arbotantes).", "Концепт-рендер: Симметрия западной стены.")) + '</figcaption>' +
      '</figure>' +
      '<figure class="u4b-hero-card u4-zoom-wrap" style="margin:0;">' +
        '<img src="' + IMG_BASE + '2026-11-29_Unit4-Bathroom-RevR4-3Bay-Wainscot-Carpentry-Shop-Assembly.jpg" alt="' + esc(pick("Shop Assembly Diagram: 3-Bay Wainscot", "Diagrama de Taller: Armado Lambrín", "Сборочный чертёж панелей")) + '" loading="eager">' +
        '<figcaption class="u4b-hero-cap">' + esc(pick("Shop Assembly: 43-inch Cap, 1×3 Stiles, and 1×8 Base.", "Armado Taller: Remate 43\", Verticales 1×3 y Rodapié 1×8.", "Сборка: Карниз 43\", стойки 1×3 и плинтус 1×8.")) + '</figcaption>' +
      '</figure>' +
    '</div>';

    // Vertical Stack 1:1 SVG
    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("Vertical Stack Elevation (0\" to 43\" AFF · 1:1 Scale)", "Elevación Vertical (0\" a 43\" SNPT · Escala 1:1)", "Вертикальный набор (0\"–43\" AFF · Масштаб 1:1)")) + '</h2></div>';
    html += buildVerticalStackSvg();

    // Tape-Measure Left-to-Right Ticks Table
    var westT = ticks.west_facing_left_to_right_from_sw_casing || {};
    var eastT = ticks.east_facing_left_to_right_from_north_wall || {};
    var southT = ticks.south_pier_from_door_casing_to_se_corner || {};

    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("Face-On Tape-Measure Stile Marks (Left to Right)", "Marcas de Cinta Métrica de Izquierda a Derecha", "Разметка стоек рулеткой слева направо")) + '</h2></div>';
    html += '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
      '<th>' + esc(pick("Wall & Edge Orientation", "Muro y Orientación", "Стена и направление")) + '</th>' +
      '<th>' + esc(pick("Nominal Span", "Claro Nominal", "Пролёт")) + '</th>' +
      '<th>' + esc(pick("Stile Edge Ticks (L -> R)", "Marcas de Verticales (Izq -> Der)", "Метки стоек (Л -> П)")) + '</th>' +
    '</tr></thead><tbody>' +
      '<tr><td><strong>' + esc(pick("West Wall (← South | North →)", "Muro Oeste (← Sur | Norte →)", "Западная стена (← Юг | Север →)")) + '</strong></td><td>45-1/2"</td><td><code>' + esc(cleanUiText(westT.stile_ticks_fractions || "")) + '</code></td></tr>' +
      '<tr><td><strong>' + esc(pick("East Wall (← North | South →)", "Muro Este (← Norte | Sur →)", "Восточная стена (← Север | Юг →)")) + '</strong></td><td>47-1/8"</td><td><code>' + esc(cleanUiText(eastT.stile_ticks_fractions || "")) + '</code></td></tr>' +
      '<tr><td><strong>' + esc(pick("South Pier (← East | West →)", "Muro Sur (← Este | Oeste →)", "Южная стена (← Восток | Запад →)")) + '</strong></td><td>32-5/8"</td><td><code>' + esc(cleanUiText(southT.stile_ticks_fractions || "")) + '</code></td></tr>' +
    '</tbody></table></div>';

    // 18-Stick Cut-Yield Cards
    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("18-Stick 96\" Cut-Yield Schedule (Combo " + state.combo + ")", "Lista de Cortes 18 Tiras de 96\" (Combo " + state.combo + ")", "Карта раскроя 18 реек по 96\" (Вариант " + state.combo + ")")) + '</h2></div>';
    html += '<div class="u4b-stick-grid">';
    for (var stIdx = 0; stIdx < sticks.length; stIdx++) {
      var sk = sticks[stIdx];
      var pct = Math.min(100, Math.round((Number(sk.used_in || 0) / 96) * 100));
      var sku = state.combo === "B" ? (sk.sku_combo_b || sk.sku_combo_a) : sk.sku_combo_a;
      var cuts = (sk.cuts || []).map(cleanUiText).join(" · ");
      html += '<div class="u4b-stick-card">' +
        '<div class="u4b-stick-top">' +
          '<span>#' + esc(sk.stick_no) + ' · ' + esc(cleanUiText(sk.stock_size || "")) + '</span>' +
          '<span class="u4b-pill-badge is-info">' + esc(cleanUiText(sku || "")) + '</span>' +
        '</div>' +
        '<div class="u4b-stick-bar"><div class="u4b-stick-fill" style="width:' + pct + '%;"></div></div>' +
        '<div class="u4b-stick-cuts">' + esc(cuts) + '</div>' +
        '<div class="u4b-stick-meta">' + esc(pick("Stick #", "Tira #", "Рейка #")) + esc(sk.stick_no) + ': ' + esc(sk.used_in) + '" / 96" (' + esc(sk.offcut_in) + '" ' + esc(pick("offcut", "sobrante", "остаток")) + ') — ' + esc(clampWords(locField(sk, "note"), 20)) + '</div>' +
      '</div>';
    }
    html += '</div></section>';
    return html;
  }

  /* ========================== TAB 4: TILE, NICHE & REAL SITE PHOTOS ========================== */
  function buildTileNicheSvg() {
    // 1:1 scale: 1 in = 4 px; Field back wall 69-5/16" (277.25px), height 71-1/4" above 22" rim (285px)
    var s = 4;
    var ox = 44, oy = 32;
    var w = 69.3125 * s;
    var h = 71.25 * s;
    // Both niches have tops aligned @ +36" above 22" tub rim => 71.25" - 36" = 35.25" down from 93-1/4" top
    var nicheTopY = oy + 35.25 * s;
    var n1X = ox + 19 * s, n1W = 11 * s, n1H = 19 * s;
    var n2X = ox + 37.5 * s, n2W = 7.5 * s, n2H = 14 * s;
    // Slab diagram on right: 24" x 48" scaled 4 px/in -> 96 x 192 px
    var sx1 = Math.round(ox + w + 38);
    var sy1 = oy + 24;

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 600 370" role="img" aria-label="' + esc(pick("1:1 Tub Alcove Tile & 24x48 Niche Slab Cut Diagram", "Diagrama 1:1 de Azulejo y Corte de Losas 24x48", "Схема 1:1 плитки ванны и раскроя плит 24x48")) + '">' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + w.toFixed(1) + '" height="' + h + '" fill="#f8fafc" stroke="#0f172a" stroke-width="2"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + w.toFixed(1) + '" height="8" fill="#0f766e" opacity="0.25"/>' +
      '<text x="' + (ox + w / 2).toFixed(1) + '" y="' + (oy - 8) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="currentColor">93-1/4" AFF · Run A Bullnose (69-5/16" Field · ← W | E →)</text>' +
      // Side-by-side Niche 1 (11"x19") & Niche 2 (7.5"x14"), tops aligned @ +36" above rim
      '<line x1="' + (ox + 12) + '" y1="' + nicheTopY + '" x2="' + (ox + w - 12).toFixed(1) + '" y2="' + nicheTopY + '" stroke="#0f766e" stroke-width="1" stroke-dasharray="3 3"/>' +
      '<rect x="' + n1X + '" y="' + nicheTopY + '" width="' + n1W + '" height="' + n1H + '" fill="#e2e8f0" stroke="#0f766e" stroke-width="2"/>' +
      '<text x="' + (n1X + n1W / 2) + '" y="' + (nicheTopY + 36) + '" text-anchor="middle" font-size="9.5" font-weight="700" font-family="ui-monospace,monospace" fill="#0f172a">11"×19"</text>' +
      '<rect x="' + n2X + '" y="' + nicheTopY + '" width="' + n2W + '" height="' + n2H + '" fill="#e2e8f0" stroke="#0f766e" stroke-width="2"/>' +
      '<text x="' + (n2X + n2W / 2) + '" y="' + (nicheTopY + 30) + '" text-anchor="middle" font-size="8.5" font-weight="700" font-family="ui-monospace,monospace" fill="#0f172a">7.5×14</text>' +
      '<text x="' + (ox + w / 2).toFixed(1) + '" y="' + (nicheTopY - 6) + '" text-anchor="middle" font-size="9.5" font-family="ui-monospace,monospace" fill="#0f766e">Aligned Niche Tops @ +36" Above Tub Rim</text>' +
      // Bottom tub rim
      '<line x1="' + (ox - 10) + '" y1="' + (oy + h) + '" x2="' + (ox + w + 10).toFixed(1) + '" y2="' + (oy + h) + '" stroke="#0f172a" stroke-width="3"/>' +
      '<text x="' + (ox + w / 2).toFixed(1) + '" y="' + (oy + h + 18) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="currentColor">22" AFF Tub Rim · Anti-Sliver Start 2-5/8"</text>' +
      // Right: 2x 24"x48" Slabs
      '<rect x="' + sx1 + '" y="' + sy1 + '" width="96" height="192" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>' +
      '<line x1="' + sx1 + '" y1="' + (sy1 + 96) + '" x2="' + (sx1 + 96) + '" y2="' + (sy1 + 96) + '" stroke="#0f766e" stroke-dasharray="4 2"/>' +
      '<text x="' + (sx1 + 48) + '" y="' + (sy1 - 8) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="currentColor">Slab 1 (24"×48")</text>' +
      '<text x="' + (sx1 + 48) + '" y="' + (sy1 + 52) + '" text-anchor="middle" font-size="10" font-family="ui-monospace,monospace" fill="#0f172a">11×19 Back</text>' +
      '<text x="' + (sx1 + 48) + '" y="' + (sy1 + 146) + '" text-anchor="middle" font-size="10" font-family="ui-monospace,monospace" fill="#0f172a">7.5×14 Back</text>' +
      '<rect x="' + (sx1 + 112) + '" y="' + sy1 + '" width="96" height="192" fill="#f1f5f9" stroke="#334155" stroke-width="1.5"/>' +
      '<line x1="' + (sx1 + 112) + '" y1="' + (sy1 + 96) + '" x2="' + (sx1 + 208) + '" y2="' + (sy1 + 96) + '" stroke="#0f766e" stroke-dasharray="4 2"/>' +
      '<text x="' + (sx1 + 160) + '" y="' + (sy1 - 8) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="currentColor">Slab 2 (24"×48")</text>' +
      '<text x="' + (sx1 + 160) + '" y="' + (sy1 + 52) + '" text-anchor="middle" font-size="10" font-family="ui-monospace,monospace" fill="#0f172a">2× Pitched Sills</text>' +
      '<text x="' + (sx1 + 160) + '" y="' + (sy1 + 146) + '" text-anchor="middle" font-size="10" font-family="ui-monospace,monospace" fill="#0f172a">Jambs + Heads</text>' +
    '</svg></div>';
  }

  function renderTileTab() {
    var ts = (state.data.actionable_shop_schedules || {}).tile_course_and_cut_schedule || {};
    var bullnose = ts.bullnose_46pc_cut_schedule || [];
    var niche = ts.porcelain_niche_24x48_slab_cut_diagram || {};
    var nicheOrder = niche.four_step_hidden_edge_order || [];
    var measSvg = state.lang === "es" ? "bathroom-tub-surround-measurements-es.svg" : "bathroom-tub-surround-measurements-en.svg";

    var html = '<section class="u4h-card">';
    html += '<div class="u4h-card-head"><div>' +
      '<h1 class="u4h-title">' + esc(pick("Wet-Zone Tile, 46-Pc Bullnose & Niche Slabs", "Azulejo, 46 Boleados y Losas de Nicho", "Плитка мокрой зоны, 46 булноузов и ниши")) + '</h1>' +
      '<p class="u4h-sub">' + esc(pick("Zero metal trims. Set 2-5/8\" anti-sliver start course above tub rim up to 93-1/4\" AFF with 35\" plumb stops.", "Cero perfiles metálicos. Inicia con hilada de 2-5/8\" sobre la tina hasta 93-1/4\" SNPT con topes a 35\".", "Без металлических профилей. Стартовый ряд 2-5/8\" от борта ванны до 93-1/4\" AFF, вертикальный край 35\".")) + '</p>' +
    '</div></div>';

    html += '<div class="u4b-hero-card u4-zoom-wrap">' +
      '<img src="' + IMG_BASE + '2026-11-29_Unit4-Bathroom-RevR4-North-Tub-Alcove-and-Tile-Elevation.jpg" alt="' + esc(pick("North Tub Alcove & Wall Tile Elevation", "Alzado Norte de Tina y Azulejo", "Развёртка северной стены с ванной")) + '" loading="eager">' +
      '<div class="u4b-hero-cap">' + esc(pick("Concept Elevation: North Tub Alcove, dual porcelain niches, and 93-1/4\" bullnose datum.", "Alzado Conceptual: Nichos de porcelanato y remate boleado a 93-1/4\".", "Концепт-развёртка: ниши из керамогранита и верхняя кромка 93-1/4\".")) + '</div>' +
    '</div>';

    html += buildTileNicheSvg();

    // 4-Step Hidden-Edge Niche Assembly
    if (nicheOrder.length) {
      html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("4-Step Hidden-Edge Porcelain Niche Assembly", "Armado de Nicho en 4 Pasos (Bordes Ocultos)", "Сборка ниши в 4 шага (скрытые торцы)")) + '</h2></div>';
      html += '<ul class="u4h-info-list">';
      for (var n = 0; n < nicheOrder.length; n++) {
        html += '<li>' + esc(clampWords(nicheOrder[n], 28)) + '</li>';
      }
      html += '</ul>';
    }

    // 46-Piece Bullnose Table
    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("46-Piece 2\"×6\" Bullnose & C1 Corner Cut Schedule", "Cortes de 46 Piezas Boleado 2\"×6\" y Esquina C1", "Раскрой 46 шт. булноуза 2\"×6\" и угла C1")) + '</h2></div>';
    html += '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
      '<th>' + esc(pick("Run", "Tramo", "Участок")) + '</th>' +
      '<th>' + esc(pick("SKU", "SKU", "Арт.")) + '</th>' +
      '<th>' + esc(pick("Qty", "Cant.", "Кол-во")) + '</th>' +
      '<th>' + esc(pick("Orientation", "Orientación", "Ориентация")) + '</th>' +
    '</tr></thead><tbody>';
    for (var bi = 0; bi < bullnose.length; bi++) {
      var r = bullnose[bi];
      html += '<tr>' +
        '<td><strong>' + esc(cleanUiText(r.run || "")) + '</strong></td>' +
        '<td><code>' + esc(cleanUiText(r.sku || "")) + '</code></td>' +
        '<td>' + esc(r.cut_pcs || r.qty || "-") + '</td>' +
        '<td>' + esc(clampWords(r.orientation || "", 20)) + '</td>' +
      '</tr>';
    }
    html += '</tbody></table></div>';

    // STRICTLY SEPARATED REAL UNIT 4 SITE PHOTOS
    html += '<div class="u4b-section-div">' +
      '<h2 class="u4h-title">' + esc(pick("Real Unit 4 Site Reference Photos (Not Mockups)", "Fotos Reales de Obra Unidad 4 (No son Renders)", "Реальные фото с объекта Кв. 4 (не рендеры)")) + '</h2>' +
      '<p class="u4h-sub">' + esc(pick("Actual open-wall framing, copper/ABS rough-in, and field-measured tub surround before close-in.", "Estructura real abierta, plomería cobre/ABS y medidas reales en obra antes de cerrar.", "Фактический открытый каркас, разводка меди/ABS и реальные замеры до зашивки.")) + '</p>' +
    '</div>';

    var sitePhotos = [
      { file: "2026-11-24_U4_Bathroom_Site-Photo_West-Wall-Full-Open-Framing_IMG_5491.jpg", en: "Site Photo: West Wall Open Framing (IMG 5491)", es: "Foto Obra: Muro Oeste Abierto (IMG 5491)", ru: "Фото объекта: Западная стена каркас (IMG 5491)" },
      { file: "2026-11-24_U4_Bathroom_Site-Photo_West-Wall-Tape-Studs-Blocking_IMG_5489.jpg", en: "Site Photo: West Wall Stud & Blocking Tape Check (IMG 5489)", es: "Foto Obra: Cinta en Postes y Refuerzos Oeste (IMG 5489)", ru: "Фото объекта: Замер стоек и закладных (IMG 5489)" },
      { file: "2026-11-24_U4_Bathroom_Site-Photo_West-Wall-Copper-and-ABS-Drain-Offset_IMG_5490.jpg", en: "Site Photo: Copper Supply & ABS Drain Offset (IMG 5490)", es: "Foto Obra: Cobre y Desagüe ABS Desfasado (IMG 5490)", ru: "Фото объекта: Медные трубы и слив ABS (IMG 5490)" },
      { file: "bathroom-tub-surround-source.jpg", en: "Site Photo: Existing Tub Alcove Field Reference", es: "Foto Obra: Referencia Real de Nicho de Tina", ru: "Фото объекта: Реальная ниша ванны" },
      { file: measSvg, en: "Field Diagram: Measured Tub Surround Dimensions", es: "Diagrama Real: Medidas de Campo en Tina", ru: "Схема замеров: Размеры ниши ванны" }
    ];

    html += '<div class="u4b-img-grid">';
    for (var sp = 0; sp < sitePhotos.length; sp++) {
      var ph = sitePhotos[sp];
      html += '<figure class="u4b-hero-card u4-zoom-wrap" style="margin:0;">' +
        '<img src="' + IMG_BASE + ph.file + '" alt="' + esc(pick(ph.en, ph.es, ph.ru)) + '" loading="eager">' +
        '<figcaption class="u4b-hero-cap">' + esc(pick(ph.en, ph.es, ph.ru)) + '</figcaption>' +
      '</figure>';
    }
    html += '</div></section>';
    return html;
  }

  /* ========================== TAB 5: INTERACTIVE 1:1 PLAN, #13 & PDFs ========================== */
  function buildFloorPlanSvg(devices) {
    // 1:1 scale: 1 in = 6 px; Room 72.125" (W->E) x 82.125" (N->S)
    var s = 6;
    var ox = 54, oy = 46;
    var rw = 72.125 * s; // 432.75
    var rh = 82.125 * s; // 492.75
    var svgW = Math.ceil(ox + rw + 64); // 551
    var svgH = Math.ceil(oy + rh + 66); // 605
    state.lastScaleInfo = { scaleX: s, scaleY: s, ratio: 1 };

    function px(xIn) { return ox + Number(xIn || 0) * s; }
    function py(yIn) { return oy + Number(yIn || 0) * s; }

    var devCoords = {
      BFAN: { x: 12.5, y: 15.0 },
      BLT: { x: 36.0, y: 41.0 },
      BSW: { x: 10.0, y: 78.0 },
      V1: { x: 4.5, y: 56.0 },
      T1: { x: 67.5, y: 66.0 },
      "B20-L": { x: 4.5, y: 44.0 },
      "B20-R": { x: 4.5, y: 72.0 }
    };

    var pins = "";
    for (var i = 0; i < devices.length; i++) {
      var dv = devices[i];
      var id = dv.id || "";
      var pt = devCoords[id] || { x: Number(dv.x_in || 36), y: Number(dv.y_in || 41) };
      if (dv.x_in != null && dv.y_in != null && !isNaN(Number(dv.x_in)) && !isNaN(Number(dv.y_in))) {
        pt = { x: Number(dv.x_in), y: Number(dv.y_in) };
      }
      var cx = px(Math.min(70.0, Math.max(2.2, pt.x)));
      var cy = py(Math.min(79.8, Math.max(2.2, pt.y)));
      var isSel = state.selectedDevice === id;
      pins += '<g class="u4b-dev-pin" data-dev-id="' + esc(id) + '" style="cursor:pointer;">' +
        '<circle cx="' + cx.toFixed(1) + '" cy="' + cy.toFixed(1) + '" r="' + (isSel ? 14 : 11.5) + '" fill="' + (isSel ? "#0f766e" : "#ffffff") + '" stroke="#0f766e" stroke-width="' + (isSel ? 3 : 2) + '"/>' +
        '<text x="' + cx.toFixed(1) + '" y="' + (cy + 3.2).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" font-family="ui-monospace,monospace" fill="' + (isSel ? "#ffffff" : "#0f172a") + '">' + esc(id) + '</text>' +
      '</g>';
    }

    var compN = pick("N", "N", "С");
    var compS = pick("S", "S", "Ю");
    var compE = pick("E", "E", "В");
    var compW = pick("W", "O", "З");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(pick("1:1 Bathroom Floor Plan and Circuit #13 Devices", "Planta 1:1 del Baño y Circuito #13", "План ванной 1:1 и цепь #13")) + '">' +
      // Room interior
      '<rect x="' + ox + '" y="' + oy + '" width="' + rw.toFixed(1) + '" height="' + rh.toFixed(1) + '" fill="#f8fafc" stroke="#0f172a" stroke-width="2.5"/>' +
      // North marble tub deck (72-1/8" x 32") + Kohler K-1821 (66"x32" soaking tub)
      '<rect x="' + ox + '" y="' + oy + '" width="' + rw.toFixed(1) + '" height="' + (32 * s) + '" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.5"/>' +
      '<rect x="' + px(3.0625).toFixed(1) + '" y="' + (oy + 10) + '" width="' + (66 * s) + '" height="' + (32 * s - 20) + '" rx="14" fill="#f0f9ff" stroke="#0369a1" stroke-width="1.2"/>' +
      '<text x="' + px(36.06).toFixed(1) + '" y="' + py(15.5).toFixed(1) + '" text-anchor="middle" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace" fill="#0c4a6e">Kohler K-1821 (66"×32" Tub · 69-5/16" Field)</text>' +
      // 35" Wet Tile Plumb Stop line
      '<line x1="' + ox + '" y1="' + py(35).toFixed(1) + '" x2="' + (ox + rw).toFixed(1) + '" y2="' + py(35).toFixed(1) + '" stroke="#0f766e" stroke-width="1.5" stroke-dasharray="6 4"/>' +
      '<text x="' + (ox + rw - 8).toFixed(1) + '" y="' + (py(35) - 5).toFixed(1) + '" text-anchor="end" font-size="10" font-family="ui-monospace,monospace" fill="#0f766e">35" Wet Tile Stop</text>' +
      // J-01 East Toilet Furring + 10" Rough-In WC envelope (24.5" deep x 17" wide)
      '<rect x="' + px(70.5).toFixed(1) + '" y="' + py(35).toFixed(1) + '" width="' + (1.625 * s).toFixed(1) + '" height="' + (47.125 * s).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1"/>' +
      '<rect x="' + px(46).toFixed(1) + '" y="' + py(50).toFixed(1) + '" width="' + (24.5 * s) + '" height="' + (17 * s) + '" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>' +
      '<text x="' + px(58.25).toFixed(1) + '" y="' + py(59).toFixed(1) + '" text-anchor="middle" font-size="10" font-weight="700" font-family="ui-monospace,monospace" fill="#92400e">10" WC + J-01</text>' +
      // West 24"x18" Pedestal Sink envelope
      '<rect x="' + ox + '" y="' + py(47.375).toFixed(1) + '" width="' + (18 * s) + '" height="' + (24 * s) + '" rx="6" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>' +
      '<text x="' + px(9.5).toFixed(1) + '" y="' + py(60).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-family="ui-monospace,monospace" fill="#1e293b">24"×18" Sink</text>' +
      // South 28" Outward Door
      '<line x1="' + px(10).toFixed(1) + '" y1="' + (oy + rh).toFixed(1) + '" x2="' + px(38).toFixed(1) + '" y2="' + (oy + rh).toFixed(1) + '" stroke="#0f766e" stroke-width="5"/>' +
      '<text x="' + px(24).toFixed(1) + '" y="' + (oy + rh + 18).toFixed(1) + '" text-anchor="middle" font-size="10.5" font-family="ui-monospace,monospace" fill="currentColor">28" Outward Door -> Hall</text>' +
      // Attic JB-BATH marker
      '<rect x="' + px(30).toFixed(1) + '" y="' + py(28).toFixed(1) + '" width="52" height="18" rx="4" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.2"/>' +
      '<text x="' + px(34.3).toFixed(1) + '" y="' + (py(28) + 12).toFixed(1) + '" text-anchor="middle" font-size="9" font-family="ui-monospace,monospace" fill="#991b1b">JB-BATH</text>' +
      // Compass rose (top-right margin)
      '<g transform="translate(' + (svgW - 30) + ',34)">' +
        '<circle cx="0" cy="0" r="18" fill="none" stroke="#64748b" stroke-width="1"/>' +
        '<text x="0" y="-7" text-anchor="middle" font-size="9" font-weight="700" fill="currentColor">' + esc(compN) + '</text>' +
        '<text x="0" y="13" text-anchor="middle" font-size="9" fill="currentColor">' + esc(compS) + '</text>' +
        '<text x="11" y="3" text-anchor="middle" font-size="9" fill="currentColor">' + esc(compE) + '</text>' +
        '<text x="-11" y="3" text-anchor="middle" font-size="9" fill="currentColor">' + esc(compW) + '</text>' +
      '</g>' +
      // Dimension captions
      '<text x="' + (ox + rw / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.5" font-weight="700" font-family="ui-monospace,monospace" fill="currentColor">72-1/8" (West -> East) · 1:1 Scale</text>' +
      '<text x="18" y="' + (oy + rh / 2).toFixed(1) + '" text-anchor="middle" font-size="11" font-family="ui-monospace,monospace" fill="currentColor" transform="rotate(-90 18 ' + (oy + rh / 2).toFixed(1) + ')">82-1/8" (North -> South)</text>' +
      pins +
    '</svg></div>';
  }

  function renderPlanTab() {
    var elec = state.data.electrical_circuit_13 || {};
    var devices = elec.devices || [];
    var blocking = (state.data.actionable_shop_schedules || {}).blocking_and_roughin_coordinates || [];

    var activeDev = devices[0] || {};
    for (var i = 0; i < devices.length; i++) {
      if (devices[i].id === state.selectedDevice) { activeDev = devices[i]; break; }
    }

    var html = '<section class="u4h-card">';
    html += '<div class="u4h-card-head"><div>' +
      '<h1 class="u4h-title">' + esc(pick("Interactive 1:1 Plan, Circuit #13 & Master PDFs", "Plano 1:1, Circuito #13 y PDFs Maestros", "План 1:1, цепь #13 и мастер-PDF")) + '</h1>' +
      '<p class="u4h-sub">' + esc(pick("Click any Circuit #13 device pin (Dining Subpanel, 20A) to inspect coordinates, height, and rough-in rules.", "Toca cualquier dispositivo del Circuito #13 (Subpanel Comedor, 20A) para ver coordenadas y altura.", "Нажмите на любой прибор цепи #13 (щит столовой, 20А), чтобы увидеть координаты и высоту.")) + '</p>' +
    '</div></div>';

    html += renderPdfBar();
    html += buildFloorPlanSvg(devices);

    // Device selector chips
    html += '<div class="u4h-pill-group" style="margin:10px 0;">';
    for (var d = 0; d < devices.length; d++) {
      var dv = devices[d];
      html += '<button type="button" class="u4h-pill' + (dv.id === state.selectedDevice ? " is-active" : "") + '" data-dev-id="' + esc(dv.id) + '">' + esc(dv.id) + '</button>';
    }
    html += '</div>';

    // Selected Device Inspector
    var devDesc = cleanUiText(
      (activeDev.desc && (activeDev.desc[state.lang] || activeDev.desc.en)) ||
      activeDev["note_" + state.lang] ||
      activeDev.note_en ||
      activeDev.label ||
      ""
    );
    html += '<div class="u4h-info-box" style="margin-bottom:14px;">' +
      '<div class="u4h-info-title">' + esc(cleanUiText(activeDev.id || "")) + ' · ' + esc(cleanUiText(activeDev.name || activeDev.type || "Circuit #13")) + '</div>' +
      '<p style="margin:4px 0 0;">' +
        esc(pick("Circuit #13 (Dining Subpanel · 20A) · ", "Circuito #13 (Subpanel Comedor · 20A) · ", "Цепь #13 (Щит столовой · 20А) · ")) +
        (activeDev.aff_in ? esc(pick("Height: ", "Altura: ", "Высота: ")) + esc(cleanUiText(activeDev.aff_in)) + " · " : "") +
        esc(clampWords(devDesc, 34)) +
      '</p>' +
    '</div>';

    // 14-Row Wood Blocking & Rough-In Table
    html += '<div class="u4b-section-div"><h2 class="u4h-title">' + esc(pick("Wood Blocking & Rough-In Coordinates (14 Items)", "Refuerzos de Madera y Coordenadas (14 Puntos)", "Деревянные закладные и привязки (14 позиций)")) + '</h2></div>';
    html += '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
      '<th>' + esc(pick("ID & Wall", "ID y Muro", "Код и стена")) + '</th>' +
      '<th>' + esc(pick("Station", "Posición", "Позиция")) + '</th>' +
      '<th>' + esc(pick("Height (AFF)", "Altura (SNPT)", "Высота (AFF)")) + '</th>' +
      '<th>' + esc(pick("Blocking & Rule", "Refuerzo y Regla", "Закладная и правило")) + '</th>' +
    '</tr></thead><tbody>';
    for (var k = 0; k < blocking.length; k++) {
      var b = blocking[k];
      html += '<tr>' +
        '<td><strong>' + esc(cleanUiText(b.id || "")) + '</strong><br><span>' + esc(cleanUiText(b.wall || "")) + '</span></td>' +
        '<td>' + esc(clampWords(b.station_in || "", 16)) + '</td>' +
        '<td>' + esc(cleanUiText(b.aff_in || "")) + '</td>' +
        '<td>' + esc(clampWords((b.spec || "") + " — " + (b.rule || ""), 28)) + '</td>' +
      '</tr>';
    }
    html += '</tbody></table></div>';

    // Doorway reference render
    html += '<div class="u4b-hero-card u4-zoom-wrap">' +
      '<img src="' + IMG_BASE + '2026-11-26_Unit4-Bathroom-RevR3-Locked-3Bay-Doorway-Reference-Render.jpg" alt="' + esc(pick("Doorway Reference Concept Render", "Render de Referencia Puerta", "Концепт-рендер дверного проёма")) + '" loading="eager">' +
      '<div class="u4b-hero-cap">' + esc(pick("Concept Render: Locked 28-inch outward-swing hallway door and South wainscot pier.", "Render Conceptual: Puerta de 28 pulgadas hacia el pasillo y lambrín Sur.", "Концепт-рендер: дверь 28 дюймов наружу в коридор и южная секция панелей.")) + '</div>' +
    '</div>';

    html += '</section>';
    return html;
  }

  function renderPager() {
    var idx = 0;
    for (var i = 0; i < TABS.length; i++) {
      if (TABS[i].id === state.step) { idx = i; break; }
    }
    var prev = idx > 0 ? TABS[idx - 1] : null;
    var next = idx < TABS.length - 1 ? TABS[idx + 1] : null;
    return '<div class="u4h-pager">' +
      '<button type="button" class="u4h-pager-btn" data-step="' + (prev ? prev.id : "") + '"' + (prev ? "" : " disabled") + '>← ' + esc(prev ? pick(prev.en, prev.es, prev.ru) : pick("Start", "Inicio", "Начало")) + '</button>' +
      '<span class="u4h-pager-count">' + (idx + 1) + ' / ' + TABS.length + '</span>' +
      '<button type="button" class="u4h-pager-btn is-next" data-step="' + (next ? next.id : "") + '"' + (next ? "" : " disabled") + '>' + esc(next ? pick(next.en, next.es, next.ru) : pick("Done", "Fin", "Готово")) + ' →</button>' +
    '</div>';
  }

  function renderPrintSheets() {
    var pr = document.getElementById("u4PrintRoot");
    if (!pr || !state.data) return;
    pr.innerHTML = '<section class="u4-print-page">' +
      '<h2>Unit 4 Bathroom Master Plan (Rev R4)</h2>' +
      '<p>Official 6-sheet print packet: ' + PDF_EN + ' / ' + PDF_ES + '</p>' +
    '</section>';
  }

  function wireEvents() {
    var body = document.getElementById("u4hBody");
    if (!body) return;

    body.querySelectorAll("[data-step]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var s = btn.getAttribute("data-step");
        if (s) setStep(s, true);
      });
    });

    body.querySelectorAll("[data-bom-status]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.bomStatus = btn.getAttribute("data-bom-status") || "all";
        renderAll();
      });
    });

    body.querySelectorAll("[data-bom-cat]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.bomCategory = btn.getAttribute("data-bom-cat") || "all";
        renderAll();
      });
    });

    body.querySelectorAll("[data-combo]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.combo = btn.getAttribute("data-combo") === "B" ? "B" : "A";
        renderAll();
      });
    });

    body.querySelectorAll("[data-dev-id]").forEach(function (el) {
      el.addEventListener("click", function () {
        state.selectedDevice = el.getAttribute("data-dev-id") || "BFAN";
        renderAll();
      });
    });
  }

  function renderAll() {
    if (!state.data) return;
    document.documentElement.lang = state.lang;
    renderHoldStrip();

    var body = document.getElementById("u4hBody");
    if (!body) return;

    var tabContent = "";
    if (state.step === "materials") tabContent = renderMaterialsTab();
    else if (state.step === "wainscot") tabContent = renderWainscotTab();
    else if (state.step === "tile") tabContent = renderTileTab();
    else if (state.step === "plan") tabContent = renderPlanTab();
    else tabContent = renderStepsTab();

    body.innerHTML = renderTabBar() + tabContent + renderPager();
    renderPrintSheets();
    wireEvents();

    if (window.U4ZoomPan && typeof window.U4ZoomPan.attach === "function") {
      try { window.U4ZoomPan.attach(); } catch (_) {}
    }
    if (window.U4PinDragger && typeof window.U4PinDragger.attach === "function") {
      try { window.U4PinDragger.attach(); } catch (_) {}
    }
    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      window.U4PlanNav.reportPlanContext({ step: state.step });
    }
  }

  function init() {
    var params = new URLSearchParams(window.location.search || "");
    if (params.get("lang")) state.lang = normLang(params.get("lang"));
    else {
      try {
        var saved = localStorage.getItem("u4_lang");
        if (saved) state.lang = normLang(saved);
      } catch (_) {}
    }

    var hashStep = readHashStep();
    if (hashStep) state.step = hashStep;

    window.addEventListener("hashchange", function () {
      var hs = readHashStep();
      if (hs && hs !== state.step) {
        state.step = hs;
        renderAll();
      }
    });

    window.U4PLAN = {
      id: "bathroom-tile",
      roomKey: "bathroom",
      documentId: "bathroom-tile",
      rev: "Rev R4",
      getLang: function () { return state.lang; },
      setLang: function (l) { state.lang = normLang(l); renderAll(); },
      getState: function () { return { step: state.step, lang: state.lang, combo: state.combo, selectedDevice: state.selectedDevice }; },
      setStep: function (s) { setStep(s, true); },
      getScaleInfo: function () { return state.lastScaleInfo; },
      render: renderAll
    };

    window.U4PlanControl = {
      getState: function () { return window.U4PLAN.getState(); },
      showView: function (viewId) { setStep(viewId, true); return { ok: true, step: state.step }; },
      applyChange: function (patch) {
        if (!patch) return { ok: false };
        if (patch.step) state.step = patch.step;
        if (patch.combo) state.combo = patch.combo === "B" ? "B" : "A";
        if (patch.selectedDevice) state.selectedDevice = patch.selectedDevice;
        renderAll();
        return { ok: true, state: window.U4PLAN.getState() };
      }
    };

    if (window.U4PlanNav && document.getElementById("u4hTopbar")) {
      window.U4PlanNav.init({
        planId: "bathroom-tile",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) {
          state.lang = normLang(l);
          renderAll();
        },
        onThemeChange: function () {
          renderAll();
        }
      });
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "bathroom-tile",
        room: "bathroom",
        titleEn: "Bathroom Master Plan (Rev R4)",
        titleEs: "Plan Maestro del Baño (Rev R4)",
        titleRu: "Мастер-план ванной (Ред. R4)",
        getContext: function () { return window.U4PLAN.getState(); }
      });
    }

    fetch("./bathroom-plan-data.json?v=rev011")
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (json) {
        state.data = json;
        renderAll();
      })
      .catch(function (err) {
        var body = document.getElementById("u4hBody");
        if (body) {
          body.innerHTML = '<div class="u4h-card"><p>Unable to load bathroom plan data (' + esc(err && err.message) + ').</p></div>';
        }
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
