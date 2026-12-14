(function () {
  "use strict";

  const params = new URLSearchParams(window.location.search);
  const U4_PRODUCT_LOOKUP_URL = (params.get("lookup_api") || "https://mac-mini.tailcf4007.ts.net").replace(/\/$/, "") + "/api/unit4/product-lookup";

  /* P5 product lookup (root decision 957a68df; 405 contract unit4-product-lookup/2, R1 0e91aea5).
     A lookup result is a proposal: it never becomes the tile selection by itself, and a no-match, ambiguous or
     unavailable result leaves the current tile unchanged. A deliberate "Use this tile" or picked suggestion fills only
     the product's known fields; unknown fields stay unknown instead of keeping the previous tile's values. */
  function ks4Esc(v) { return String(v == null ? "" : v).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
  function ks4Tri(v) { if (v === true || v === false) return v; if (typeof v === "string") { const t = v.trim().toLowerCase(); if (t === "true") return true; if (t === "false") return false; } return null; }
  function ks4Num(v) { if (v === null || v === undefined || v === "") return null; const n = Number(v); return Number.isFinite(n) && n > 0 ? n : null; }
  function ks4LookupProduct(raw) {
    if (!raw || typeof raw !== "object") return null;
    const id = raw.identification && typeof raw.identification === "object" ? raw.identification : null;
    const kind = raw.kind ? String(raw.kind) : null;
    const METAL = /\b(schluter|jolly|metal|alumin(?:um|ium)|stainless|brass|chrome|nickel)\b/i;
    const parts = Array.isArray(raw.matching_trim_parts) ? raw.matching_trim_parts.filter((x) => x && typeof x === "object").map((x) => ({
      type: x.type ? String(x.type) : null, name: x.name ? String(x.name) : null, length_in: ks4Num(x.length_in), sku: x.sku ? String(x.sku) : null,
      conflicts_zero_metal_rule: METAL.test(`${x.type || ""} ${x.name || ""}`)
    })) : [];
    return {
      name: raw.name || raw.title ? String(raw.name || raw.title) : null,
      brand: raw.brand ? String(raw.brand) : null,
      sku: raw.sku ? String(raw.sku) : null,
      source_url: raw.source_url && /^https?:\/\//i.test(String(raw.source_url)) ? String(raw.source_url) : null,
      thickness_in: ks4Num(raw.thickness_in),
      matching_trim_parts: parts,
      recommended_trim_options: Array.isArray(raw.recommended_trim_options) ? raw.recommended_trim_options.filter(Boolean).map(String) : [],
      invalid_fields: Array.isArray(raw.invalid_fields) ? raw.invalid_fields.map((f) => String((f && f.field) || f)).filter(Boolean) : [],
      kind,
      width_in: ks4Num(raw.width_in), height_in: ks4Num(raw.height_in), sqft_per_box: ks4Num(raw.sqft_per_box),
      bullnose_available: ks4Tri(raw.bullnose_available), bullnose_length_in: ks4Num(raw.bullnose_length_in),
      glazed_edge_available: ks4Tri(raw.glazed_edge_available),
      recommended_pattern: raw.recommended_pattern ? String(raw.recommended_pattern) : null,
      notes: raw.notes ? String(raw.notes) : null,
      verified: !!(id && id.verified === true),
      id_method: id && id.method ? String(id.method) : null,
      provenance: id && id.provenance ? String(id.provenance) : null,
      unknown_fields: Array.isArray(raw.unknown_fields) ? raw.unknown_fields.map(String) : [],
      offline: !!raw.offline
    };
  }
  function ks4NormalizeLookup(d) {
    d = d && typeof d === "object" ? d : {};
    /* "tile" and "unspecified" (kind not stated: unknown, still selectable) are kept; any other stated kind is not a tile. */
    const isTile = (x) => x && (x.kind === null || x.kind === undefined || x.kind === "tile" || x.kind === "unspecified");
    const cands = (Array.isArray(d.candidates) ? d.candidates : []).map(ks4LookupProduct).filter((x) => x && isTile(x));
    const base = {
      method: d.method && typeof d.method === "object" ? (d.method.used || null) : (d.method || null),
      source: d.source && d.source !== "none" ? String(d.source) : null,
      reason: d.unavailable_reason ? String(d.unavailable_reason) : null,
      conflicts: Array.isArray(d.project_conflicts) ? d.project_conflicts.filter(Boolean).map((c) => String(c.detail || c.field || "")) : [],
      guidance: d.zero_metal_trim_guidance ? String(d.zero_metal_trim_guidance) : null,
      urlNotRetrieved: !!(d.input && d.input.url_supplied && d.input.url_retrieved === false)
    };
    /* Only a declared unit4-product-lookup/2 result is read as a contract outcome; anything else is an unconfirmed legacy result. */
    if (d.schema === "unit4-product-lookup/2" && ["matched", "ambiguous", "no_match", "unavailable"].includes(d.outcome)) {
      let prod = d.outcome === "matched" ? ks4LookupProduct(d.product) : null;
      let outcome = d.outcome;
      if (outcome === "matched" && (!prod || !isTile(prod))) { outcome = "no_match"; prod = null; }
      return Object.assign(base, { outcome, proposal: prod, candidates: cands });
    }
    const legacy = d.product && d.ok !== false && d.outcome !== "no_match" && d.outcome !== "unavailable" ? [ks4LookupProduct(d.product)].filter((x) => x && isTile(x)) : [];
    const all = legacy.concat(cands);
    return Object.assign(base, { outcome: all.length ? "unconfirmed" : "unavailable", proposal: null, candidates: all });
  }
  function ks4OfflineTileSuggestions(txt) {
    const low = String(txt || "").toLowerCase();
    const out = [];
    const ex = (name, w, h, box, bn, gl) => ({ name, kind: "tile", width_in: w, height_in: h, sqft_per_box: box, bullnose_available: bn, bullnose_length_in: null, glazed_edge_available: gl, recommended_pattern: null, notes: null, verified: false, id_method: "offline_catalog", provenance: null, unknown_fields: [], offline: true });
    if (low.includes("zellige") || low.includes("cletile")) out.push(ex('Handmade Square 4"×4"', 4, 4, 5.4, false, true));
    if (low.includes("cloe") || low.includes("bedrosians")) out.push(ex('Bedrosians Cloe 2.5"×8"', 2.5, 8, 10.8, true, null));
    if (low.includes("fireclay")) out.push(ex('Fireclay 3"×12"', 3, 12, 10.0, true, true));
    if (low.includes("heath")) out.push(ex('Heath 2"×6"', 2, 6, 10.0, false, true));
    if (low.includes("subway") || low.includes("daltile")) out.push(ex('Ceramic Subway 3"×6"', 3, 6, 10.0, true, null));
    const dm = low.match(/(\d+(?:[.\-]\d+)?)\s*(?:in\.?|-in-|-inch-|")?\s*(?:x|×|by|-x-)\s*(\d+(?:[.\-]\d+)?)/);
    if (dm) {
      const pw = parseFloat(dm[1].replace("-", ".")), ph = parseFloat(dm[2].replace("-", "."));
      if (pw >= 1 && pw <= 24 && ph >= 1 && ph <= 24) {
        const t = ex(`Size typed in the search: ${pw}"×${ph}"`, pw, ph, null, null, null);
        t.id_method = "typed_size"; t.unknown_fields = ["sqft_per_box", "bullnose_available", "glazed_edge_available"];
        out.push(t);
      }
    }
    return out;
  }
  function ks4LookupNote(r, lang) {
    const T = (en, es, ru) => (lang === "es" ? es : (lang === "ru" ? (ru || en) : en));
    if (!r) return "";
    const how = [...new Set([r.method, r.source].filter(Boolean))].map(ks4Esc).join(" · ");
    const head = {
      matched: T(`<b>Match found</b>${how ? ` (${how})` : ""} — not applied; use it only if it is the right tile.`, `<b>Coincidencia encontrada</b>${how ? ` (${how})` : ""} — no aplicada; úsala solo si es el azulejo correcto.`, `<b>Найдено совпадение</b>${how ? ` (${how})` : ""} — не применено.`),
      ambiguous: T("<b>Several possible matches</b> — pick one below or refine the search. Current tile unchanged.", "<b>Varias coincidencias posibles</b> — elige una abajo o refina la búsqueda. El azulejo actual no cambió.", "<b>Несколько вариантов</b> — выберите ниже. Текущая плитка не изменена."),
      no_match: T("<b>No match</b> — current tile unchanged.", "<b>Sin coincidencia</b> — el azulejo actual no cambió.", "<b>Нет совпадения</b> — текущая плитка не изменена."),
      unavailable: T("<b>Lookup unavailable</b> — current tile unchanged.", "<b>Búsqueda no disponible</b> — el azulejo actual no cambió.", "<b>Поиск недоступен</b> — текущая плитка не изменена."),
      unconfirmed: T("<b>Result not confirmed as a match</b> — pick it only if it is right. Current tile unchanged.", "<b>Resultado no confirmado</b> — elígelo solo si es correcto. El azulejo actual no cambió.", "<b>Результат не подтверждён</b> — текущая плитка не изменена."),
      offline_suggestions: T("<b>Lookup unavailable</b> · suggestions from this page's examples (not identified). Current tile unchanged.", "<b>Búsqueda no disponible</b> · sugerencias de los ejemplos de esta página (no identificadas). El azulejo actual no cambió.", "<b>Поиск недоступен</b> · примеры на странице (не определены).")
    }[r.outcome] || ks4Esc(r.outcome);
    const lines = [head];
    if (r.reason) lines.push(T("Reason: ", "Motivo: ", "Причина: ") + ks4Esc(r.reason));
    if (r.urlNotRetrieved) lines.push(T("The link was not opened; the result does not come from that page.", "El enlace no se abrió; el resultado no viene de esa página.", "Ссылка не открывалась."));
    if (r.proposal) lines.push(ks4ProductLine(r.proposal, lang));
    r.conflicts.forEach((c) => lines.push(T("Conflicts with the zero-metal trim rule: ", "Choca con la regla sin metal: ", "Противоречит правилу без металла: ") + ks4Esc(c)));
    if (r.guidance) lines.push(ks4Esc(r.guidance));
    if (r.selected) lines.push(T("<b>Using</b> ", "<b>Usando</b> ", "<b>Выбрано</b> ") + ks4ProductLine(r.selected, lang) + T(" — local proposal, not saved.", " — propuesta local, sin guardar.", " — локально, не сохранено."));
    return lines.join("<br>");
  }
  function ks4ProductLine(p, lang) {
    const T = (en, es, ru) => (lang === "es" ? es : (lang === "ru" ? (ru || en) : en));
    const tri = (v, y, n, u) => (v === true ? y : (v === false ? n : u));
    const size = p.width_in && p.height_in ? `${p.width_in}"×${p.height_in}"` : T("size unknown", "medida desconocida", "размер неизвестен");
    const box = p.sqft_per_box ? T(`${p.sqft_per_box} sf/box`, `${p.sqft_per_box} ft²/caja`, `${p.sqft_per_box} кв.фут/кор.`) : T("sf/box unknown", "ft²/caja desconocido", "кв.фут/кор. неизвестно");
    const bn = tri(p.bullnose_available, T(`bullnose listed${p.bullnose_length_in ? ` (${p.bullnose_length_in}")` : ""}`, `bullnose listado${p.bullnose_length_in ? ` (${p.bullnose_length_in}")` : ""}`, "булноуз есть"), T("bullnose listed as not available", "bullnose listado como no disponible", "булноуза нет"), T("bullnose unknown", "bullnose desconocido", "булноуз неизвестен"));
    const gl = tri(p.glazed_edge_available, T("glazed edge listed", "canto esmaltado listado", "глазурованный край есть"), T("glazed edge not available", "canto esmaltado no disponible", "глазурованного края нет"), T("glazed edge unknown", "canto esmaltado desconocido", "глазурованный край неизвестен"));
    const id = p.offline ? T("offline example, not verified for your product", "ejemplo sin conexión, no verificado para tu producto", "офлайн-пример")
      : (p.verified ? T("verified catalog record", "registro de catálogo verificado", "проверенная запись") + (p.provenance ? ` · ${ks4Esc(p.provenance)}` : "")
        : (p.id_method === "model_extraction" ? T("model extraction (unverified)", "extracción del modelo (sin verificar)", "извлечено моделью (не проверено)") : T("no recorded provenance", "sin procedencia registrada", "без источника")));
    const who = [p.brand, p.sku ? `SKU ${p.sku}` : null].filter(Boolean).map(ks4Esc).join(" · ");
    const kindTxt = p.kind === "unspecified" ? T("; kind not stated by the source", "; tipo no indicado por la fuente", "; тип не указан") : "";
    const unk = (p.unknown_fields || []).concat(p.invalid_fields || []);
    const unkTxt = unk.length ? `<br><span>${T("Unknown: ", "Desconocido: ", "Неизвестно: ")}${unk.map(ks4Esc).join(", ")}</span>` : "";
    const partsTxt = (p.matching_trim_parts || []).length ? `<br><span>${T("Trim parts listed: ", "Piezas de remate listadas: ", "Детали: ")}${p.matching_trim_parts.map((x) => `${ks4Esc(x.name || x.type || "?")}${x.length_in ? ` (${x.length_in}")` : ""}${x.sku ? ` ${ks4Esc(x.sku)}` : ""}${x.conflicts_zero_metal_rule ? T(" — conflicts with the zero-metal rule", " — choca con la regla sin metal", " — противоречит правилу") : ""}`).join(" · ")}</span>` : "";
    const recTxt = (p.recommended_trim_options || []).length ? `<br><span>${T("Source trim suggestions: ", "Remates sugeridos por la fuente: ", "Рекомендации: ")}${p.recommended_trim_options.map(ks4Esc).join(", ")}</span>` : "";
    return `<b>${ks4Esc(p.name || T("Unnamed product", "Producto sin nombre", "Без названия"))}</b>${who ? ` · ${who}` : ""} (${size}, ${box}; ${bn}; ${gl}; ${id}${kindTxt})${p.notes ? `<br><span>${ks4Esc(p.notes)}</span>` : ""}${partsTxt}${recTxt}${unkTxt}`;
  }
  function ks4LookupButtonsHtml() {
    const r = state.tileLookup;
    if (!r) return "";
    const b = [];
    if (r.proposal) b.push(`<button class="mini-btn primary" type="button" data-tlk="use">${L("Use this tile", "Usar este azulejo", "Использовать")}</button>`);
    (r.candidates || []).slice(0, 4).forEach((c, i) => b.push(`<button class="mini-btn" type="button" data-tlk="c${i}">${ks4Esc(c.name || `${L("Option", "Opción", "Вариант")} ${i + 1}`)}${c.sku ? ` · ${ks4Esc(c.sku)}` : ""}${c.width_in && c.height_in ? ` · ${c.width_in}"×${c.height_in}"` : ""}</button>`));
    return b.length ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px">${(r.candidates || []).length ? `<span style="align-self:center">${r.outcome === "matched" ? L("Other options:", "Otras opciones:", "Другие:") : L("Suggestions (not identified):", "Sugerencias (no identificadas):", "Варианты (не определены):")}</span>` : ""}${b.join("")}</div>` : "";
  }
  function ks4UseLookupProduct(p, how) {
    if (!p) return;
    state.tileProductKey = "lookup";
    /* The chosen product is committed state, kept apart from later lookup attempts: only a deliberate use, a preset or a typed size changes it. */
    state.tileSelected = p;
    state.tileCustomName = p.name || "";
    state.tileW = p.width_in;
    state.tileH = p.height_in;
    state.tileBoxSqft = p.sqft_per_box;
    state.tilePriceSqft = null;
    state.tileLookup = Object.assign({}, state.tileLookup, { selected: p, selectedHow: how, proposal: null, candidates: [] });
    state.tileLookupNoteEn = ks4LookupNote(state.tileLookup, "en");
    state.tileLookupNoteEs = ks4LookupNote(state.tileLookup, "es");
    state.tileLookupNoteRu = ks4LookupNote(state.tileLookup, "ru");
  }

  const I18N = {
    en: {
      brandTitle: "Unit 4 Binder",
      navOverview: "Overview",
      navRooms: "Rooms & trades",
      home: "Home",
      decisions: "Open decisions",
      kitchen: "Kitchen",
      ovenRange: "Oven & Range",
      sinkNorth: "Sink & North Wall",
      bedroom: "Bedroom",
      bathroom: "Bathroom",
      hvac: "HVAC & Attic",
      electrical: "Electrical",
      plans: "Plans",
      menuLabel: "Menu",
      rooms: "Rooms",
      note: "Note",
      addNote: "+ Note",
      askAi: "Ask AI",
      currentPlans: "Current plans",
      planHint: "Tap any plan to view beside checklist",
      checklist: "Checklist",
      techSpecs: "Full technical details & code references",
      noteTitle: "Add site note or photo",
      noteRoomLabel: "Room",
      noteFromLabel: "From",
      noteTextLabel: "What changed or needs checking?",
      saveNote: "Save note",
      aiTitle: "Unit 4 AI Helper (Voice & Text)",
      send: "Send",
      doneOf: (d, t) => `${d} of ${t} done`,
      openInPane: "Interactive plan",
      viewing: "Viewing",
      inTabs: "Interactive · open",
      pdf: "Manual PDF",
      collapse: "Hide",
      circleMark: "Circle mark",
      markingOn: "Tap SVG to drop pin",
      exportPdf: "Export PDF",
      clearPins: "Clear marks",
      hoodSlider: "Hood bottom (AFF)",
      passViking: (c) => `PASS · ${c}" above range (Viking 30"–36" OK)`,
      failLow: (c) => `FAIL · ${c}" is below Viking 30" minimum`,
      failHigh: (c) => `WARN · ${c}" exceeds 36" recommended max`,
    },
    es: {
      brandTitle: "Carpeta Unidad 4",
      navOverview: "Resumen",
      navRooms: "Cuartos y oficios",
      home: "Inicio",
      decisions: "Decisiones abiertas",
      kitchen: "Cocina",
      ovenRange: "Estufa y Campana",
      sinkNorth: "Fregadero y Muro Norte",
      bedroom: "Recámara",
      bathroom: "Baño",
      hvac: "Clima y Ático",
      electrical: "Electricidad",
      plans: "Planos",
      menuLabel: "Menú",
      rooms: "Cuartos",
      note: "Nota",
      addNote: "+ Nota",
      askAi: "Ayuda IA",
      currentPlans: "Planos vigentes",
      planHint: "Toca un plano para verlo junto a la lista",
      checklist: "Lista de pasos",
      techSpecs: "Detalles técnicos y código",
      noteTitle: "Agregar nota o foto de obra",
      noteRoomLabel: "Cuarto",
      noteFromLabel: "De",
      noteTextLabel: "¿Qué cambió o falta verificar?",
      saveNote: "Guardar nota",
      aiTitle: "Asistente IA Unidad 4 (Voz y Texto)",
      send: "Enviar",
      doneOf: (d, t) => `${d} de ${t} listos`,
      openInPane: "Plano interactivo",
      viewing: "Viendo",
      inTabs: "Interactivo · abierto",
      pdf: "Manual PDF",
      collapse: "Ocultar",
      circleMark: "Marcar círculo",
      markingOn: "Toca el plano para marcar",
      exportPdf: "Exportar PDF",
      clearPins: "Borrar marcas",
      hoodSlider: "Base campana (AFF)",
      passViking: (c) => `OK · ${c}" sobre estufa (rango Viking 30"–36")`,
      failLow: (c) => `FALLA · ${c}" está debajo del mínimo Viking de 30"`,
      failHigh: (c) => `AVISO · ${c}" pasa el máximo de 36"`,
    },
    ru: {
      brandTitle: "Папка Кв. 4",
      navOverview: "Обзор",
      navRooms: "Помещения и разделы",
      home: "Главная",
      decisions: "Открытые решения",
      kitchen: "Кухня",
      ovenRange: "Плита и вытяжка",
      sinkNorth: "Мойка и северная стена",
      bedroom: "Спальня",
      bathroom: "Ванная",
      hvac: "Отопление и чердак",
      electrical: "Электрика",
      plans: "Планы",
      menuLabel: "Меню",
      rooms: "Помещения",
      note: "Заметка",
      addNote: "+ Заметка",
      askAi: "Спросить ИИ",
      currentPlans: "Действующие планы",
      planHint: "Выберите план для просмотра рядом с чек-листом",
      checklist: "Чек-лист",
      techSpecs: "Технические детали и нормы",
      noteTitle: "Добавить заметку или фото с объекта",
      noteRoomLabel: "Помещение",
      noteFromLabel: "От кого",
      noteTextLabel: "Что изменилось или требует проверки?",
      saveNote: "Сохранить заметку",
      aiTitle: "Голосовой ИИ Кв. 4",
      send: "Отправить",
      doneOf: (d, tot) => `Выполнено ${d} из ${tot}`,
      openInPane: "Интерактивный план",
      viewing: "Просмотр",
      inTabs: "Интерактивно · открыто",
      pdf: "PDF инструкция",
      collapse: "Скрыть",
      circleMark: "Отметить точку",
      markingOn: "Коснитесь чертежа для отметки",
      exportPdf: "Экспорт PDF",
      clearPins: "Сбросить метки",
      hoodSlider: "Низ вытяжки от чистого пола (AFF)",
      passViking: (c) => `НОРМА · ${c}" над плитой (допуск Viking 30"–36")`,
      failLow: (c) => `НАРУШЕНИЕ · ${c}" ниже минимума Viking 30"`,
      failHigh: (c) => `ВНИМАНИЕ · ${c}" выше рекомендуемых 36"`,
    }
  };

  function normLang(raw) {
    const s = String(raw || "").trim().toLowerCase();
    if (s === "ru" || s.indexOf("ru-") === 0) return "ru";
    if (s === "es" || s.indexOf("es-") === 0) return "es";
    return "en";
  }

  const state = {
    lang: normLang(params.get("lang") || "en"),
    theme: (params.get("theme") || "").toLowerCase() === "dark" ? "dark" : "light",
    activeTab: "range-hood-plan",
    installStep: "ks4-live",
    hoodAff: 68,
    wallWidthIn: 66.25,
    ceilingHeightIn: 121.5,
    counterHeightIn: 36,
    leftCabIn: 18,
    rangeOpenIn: 30,
    hoodWidthIn: 30,
    rightCabIn: 18,
    liveRev: "rev-20261120-001",
    floorInstalled: false,
    floorUndecided: true,
    floorT: 0.75,
    blockingFocus: "both",
    studLayout: "1bay",
    jboxMode: "oem1gang",
    koSide: "north",
    ductMode: "roof", /* Dec 9 [RUL-20261209-01]: straight-up vertical 6" smooth rigid metal pipe through the 121-1/2" ceiling, 66" recorded attic, and flat roof cap — zero elbows */
    ventRun: { straightFt: null },
    gasProtrusion: "recessed",
    vikingTrim: "island1",
    tileW: null,
    tileH: null,
    tileOrient: "horizontal",
    tilePattern: "stacked",
    tileTrim: "quarter",
    tileTrimCeiling: false,
    tileBoxSqft: null,
    tilePriceSqft: null,
    tileWastePct: 15,
    tileProductKey: null,
    tileShowCustom: false,
    tileCustomName: "",
    tileUrlInput: "",
    tileLookupBusy: false,
    tileLookupNoteEn: "",
    tileLookupNoteEs: "",
    tileLookupNoteRu: "",
    tileLookup: null,
    tileSelected: null,
    tileSnapPreview: "",
    prevPlanBeforeManual: null,
    calcOpenByStep: {},
    foldOpen: { edgeBubble: true },
    voiceOpen: false,
    voiceLive: false,
    voiceMuted: false,
    voiceReply: "",
    selectedMarkId: null,
    marksBySheet: {
      "ks4-live": [],
      "hood-s1": [],
      "hood-s2": [],
      "range-gas": [],
      "tile-plan": []
    }
  };

  const PLANS = {
    "range-hood-plan": {
      id: "range-hood-plan",
      tabEn: "Range & Hood Install Plan",
      tabEs: "Plan de Estufa y Campana",
      tabRu: "План монтажа плиты и вытяжки",
      titleEn: "Range & Hood Install Plan (5 Connected Steps)",
      titleEs: "Plan de Instalación de Estufa y Campana (5 Pasos)",
      titleRu: "План монтажа плиты и вытяжки (5 связанных шагов)",
      subEn: "One connected plan: 1. Wall Layout · 2. Blocking · 3. Vent & 15A · 4. Gas & Outlet · 5. HardieBacker & Tile",
      subEs: "Un solo plan conectado: 1. Alzado · 2. Respaldos · 3. Ducto y 15A · 4. Gas y Contacto · 5. HardieBacker y Azulejo",
      subRu: "Единый план: 1. Разметка стены · 2. Закладные · 3. Воздуховод и 15А · 4. Газ и розетка · 5. Раскладка плитки",
      kind: "interactive-unified"
    },
    "ks4-live": {
      id: "ks4-live",
      parentPlan: "range-hood-plan",
      stepNum: 1,
      tabEn: "1. Wall Layout",
      tabEs: "1. Alzado",
      tabRu: "1. Разметка стены",
      titleEn: "Range & Hood Install Plan — Step 1: Wall Layout & Height",
      titleEs: "Plan Estufa y Campana — Paso 1: Alzado del Muro y Altura",
      titleRu: "Монтаж плиты и вытяжки — Шаг 1: Разметка стены и высота",
      subEn: "Full West wall at 1:1 scale (18\" | 30\" | 18\"), live hood height slider & HardieBacker + tile",
      subEs: "Muro Oeste escala 1:1 (18\" | 30\" | 18\"), altura de campana y HardieBacker + azulejo",
      subRu: "Западная стена в масштабе 1:1 (18\" | 30\" | 18\"), ползунок высоты вытяжки и HardieBacker + плитка",
      kind: "interactive"
    },
    "hood-s1": {
      id: "hood-s1",
      parentPlan: "range-hood-plan",
      stepNum: 2,
      tabEn: "2. Blocking",
      tabEs: "2. Respaldos",
      tabRu: "2. Закладные",
      titleEn: "Range & Hood Install Plan — Step 2: Wood Blocking & Mounting",
      titleEs: "Plan Estufa y Campana — Paso 2: Respaldos y Puntos de Montaje",
      titleRu: "Монтаж плиты и вытяжки — Шаг 2: Закладные и точки крепления",
      subEn: "Exact hanging screw heights (synced to Step 1), compact 1-bay blocking & ceiling bracket",
      subEs: "Altura exacta de los 2 tornillos (conectada al Paso 1), respaldos compactos y soporte superior",
      subRu: "Точная высота 2 несущих винтов (связана с Шагом 1), компактные закладные 2×10 / 2×6 и верхний кронштейн",
      kind: "interactive-sheet-1"
    },
    "hood-s2": {
      id: "hood-s2",
      parentPlan: "range-hood-plan",
      stepNum: 3,
      tabEn: "3. Vent & 15A",
      tabEs: "3. Ducto y 15A",
      tabRu: "3. Воздуховод и 15А",
      titleEn: "Range & Hood Install Plan — Step 3: Vent Duct & 15A Wiring",
      titleEs: "Plan Estufa y Campana — Paso 3: Ducto 6\" y Caja Eléctrica 15A",
      titleRu: "Монтаж плиты и вытяжки — Шаг 3: Воздуховод 6\" и коробка 15А",
      subEn: "True-scale 8-5/8\"×7-1/2\" casing cutaway, 1-gang box right above hood & dedicated roof exhaust route",
      subEs: "Corte real de cubierta 8-5/8\"×7-1/2\", caja 1-gang arriba de la campana y ducto exclusivo a la azotea",
      subRu: "Разрез кожуха 8-5/8\"×7-1/2\" в масштабе, подрозетник 1-gang над куполом и отдельный воздуховод через кровлю",
      kind: "interactive-sheet-2"
    },
    "range-gas": {
      id: "range-gas",
      parentPlan: "range-hood-plan",
      stepNum: 4,
      tabEn: "4. Gas & Outlet",
      tabEs: "4. Gas y Contacto",
      tabRu: "4. Газ и розетка",
      titleEn: "Range & Hood Install Plan — Step 4: Stove Gas & Outlet Check",
      titleEs: "Plan Estufa y Campana — Paso 4: Gas y Contacto de Estufa",
      titleRu: "Монтаж плиты и вытяжки — Шаг 4: Газовый вывод и розетка 120В",
      subEn: "Check gas line height (9/16\"–4-15/16\" off floor), 2\" max wall poke-out & side-by-side 120V outlet",
      subEs: "Revisar altura de gas (9/16\"–4-15/16\" del piso), salida máx. 2\" y contacto 120V al lado",
      subRu: "Проверка высоты газа (9/16\"–4-15/16\" от пола), вылета макс. 2\" от стены и розетки 120В рядом",
      kind: "interactive-sheet-4"
    },
    "tile-plan": {
      id: "tile-plan",
      parentPlan: "range-hood-plan",
      stepNum: 5,
      tabEn: "5. Tile Plan",
      tabEs: "5. Azulejo",
      tabRu: "5. Раскладка плитки",
      titleEn: "Range & Hood Install Plan — Step 5: HardieBacker & Full-Height Tile Plan",
      titleEs: "Plan Estufa y Campana — Paso 5: HardieBacker y Azulejo hasta el Techo",
      titleRu: "Монтаж плиты и вытяжки — Шаг 5: HardieBacker и раскладка плитки",
      subEn: "Enter tile size or scan product for live takeoff, centered layout, W1/W2 counter outlets & zero 4\" curb",
      subEs: "Ingresa medida o escanea producto para cálculo de cajas, trazo centrado, contactos W1/W2 y sin zoclo de 4\"",
      subRu: "Выберите размер плитки или отсканируйте этикетку: расчёт коробок, розетки W1/W2, кромка без металла и без бортика 4\"",
      kind: "interactive-sheet-5"
    },
    "zephyr-oem": {
      id: "zephyr-oem",
      tabEn: "Zephyr Manual",
      tabEs: "Manual Zephyr",
      tabRu: "Паспорт Zephyr",
      titleEn: "Zephyr Savona Hood Manual (ZSA-E30AS)",
      titleEs: "Manual Campana Zephyr Savona (ZSA-E30AS)",
      titleRu: "Инструкция вытяжки Zephyr Savona (ZSA-E30AS)",
      subEn: "Official PDF · Page 3 hardwire & Page 4 mounting (Drive link included)",
      subEs: "PDF oficial · Pág. 3 eléctrica y Pág. 4 montaje (con enlace Drive)",
      subRu: "Официальный PDF · Стр. 3 прямое подключение и Стр. 4 крепление (ссылка Drive)",
      kind: "pdf",
      driveUrl: "https://drive.google.com/file/d/1QH6N_nnFVBHvfaEZiU0ZP1pyJDXAeNz3/view",
      specUrl: "https://drive.google.com/file/d/1D2YflscPC7hJGxr-AptP887Gci1LZLKO/view",
      pages: [
        { titleEn: "Page 1 & 2 — Clearances & Ducting (6\" Rigid Metal Only)", titleEs: "Págs. 1 y 2 — Distancias y Ducto (Solo Metal Rígido de 6\")", titleRu: "Стр. 1 и 2 — Зазоры и воздуховод (только жёсткий металл 6\")", bodyEn: "Minimum 6\" round or 3-1/4\" × 10\" rectangular rigid smooth metal duct (max 100 equiv ft; deduct 15 ft per 90° elbow, 9 ft per 45° elbow, 30 ft for roof/wall cap). Never use flexible duct or vent into attic/wall cavity. Note: Viking range 30\"–36\" clearance overrides Zephyr's 28\" minimum.", bodyEs: "Mínimo ducto metálico rígido liso de 6\" redondo (o 3-1/4\" × 10\" rectangular), máximo 100 pies equiv. (restar 15 pies por codo 90°, 9 pies por codo 45°, 30 pies por sombrero de techo/muro). Nunca usar ducto flexible ni ventilar al ático o muro. Nota: la regla de 30\"–36\" de Viking manda sobre el mínimo de 28\" de Zephyr.", bodyRu: "Минимум гладкий жёсткий металлический воздуховод Ø6\" (или 3-1/4\" × 10\"), макс. 100 эквив. футов (минус 15 футов на отвод 90°, 9 футов на 45°, 30 футов на колпак крыши). Гибкая гофра и выброс в чердак запрещены. Правило плиты Viking 30\"–36\" имеет приоритет над минимумом Zephyr 28\"." },
        { titleEn: "Page 3 — Dimensions & Electrical (Direct Hardwire)", titleEs: "Pág. 3 — Medidas y Electricidad (Conexión Directa)", titleRu: "Стр. 3 — Габариты и электрика (прямое подключение)", bodyEn: "Hood canopy: 29-7/8\" W × 19-7/16\" D × 10-3/4\" H. Chimney casing: 8-5/8\" W × 7-1/2\" D (stock telescopic reach 28-1/2\"–44\", max 117\" ceiling; Z1C-00SA extension kit reaches 14'). Power: 120V 60Hz, 415W / 3.4A, dedicated 15A or 20A 2-wire + ground branch circuit wired straight into the hood's built-in top wiring box (with breaker lock-off at subpanel).", bodyEs: "Cuerpo de campana: 29-7/8\" ancho × 19-7/16\" fondo × 10-3/4\" alto. Cubierta de chimenea: 8-5/8\" ancho × 7-1/2\" fondo (alcance telescópico estándar 28-1/2\"–44\", hasta techo de 117\"; kit extensión Z1C-00SA hasta 14 pies). Energía: 120V 60Hz, 415W / 3.4A, circuito dedicado 15A o 20A de 2 hilos + tierra conectado directo a la caja eléctrica propia de la campana (con seguro en el breaker).", bodyRu: "Купол вытяжки: 29-7/8\" Ш × 19-7/16\" Г × 10-3/4\" В. Кожух короба: 8-5/8\" Ш × 7-1/2\" Г (штатный телескоп 28-1/2\"–44\", потолок до 117\"; удлинитель Z1C-00SA до 14 футов). Питание: 120В 60Гц, 415Вт / 3.4А, выделенная линия 15А с заземлением напрямую в клеммную коробку вытяжки (с блокиратором автомата в щите столовой)." },
        { titleEn: "Page 4 (fig. A) — Exact Mounting Points", titleEs: "Pág. 4 (fig. A) — Puntos Exactos de Montaje", titleRu: "Стр. 4 (рис. A) — Точные координаты крепления", bodyEn: "Mark the hood bottom (67\"–68\" off finished floor) and vertical centerline (33\" from South corner). The 2 hanging screws sit 9-9/16\" above the hood bottom, spaced 9-27/32\" apart (±4-15/16\" from center) into solid wood blocking, plus the narrow 8-5/8\" upper chimney bracket directly below the ceiling or soffit.", bodyEs: "Marca el borde inferior de la campana (67\"–68\" del piso terminado) y el centro vertical (33\" desde la esquina Sur). Los 2 tornillos de carga van 9-9/16\" arriba del borde inferior, separados 9-27/32\" (±4-15/16\" del centro) en madera sólida, más el soporte angosto superior de 8-5/8\" justo debajo del techo o cajillo.", bodyRu: "Отметьте низ вытяжки (67\"–68\" от чистого пола) и вертикальную ось (33\" от южного угла). Два несущих винта крепятся на 9-9/16\" выше низа вытяжки с шагом 9-27/32\" (±4-15/16\" от оси) в сплошную закладную доску 2×10, плюс верхний кронштейн 8-5/8\" под самым потолком." }
      ]
    },
    "viking-oem": {
      id: "viking-oem",
      tabEn: "Viking Manual",
      tabEs: "Manual Viking",
      tabRu: "Паспорт Viking",
      titleEn: "Viking 30\" Gas Range Manual (VGCC5304BSS)",
      titleEs: "Manual Estufa Viking 30\" (VGCC5304BSS)",
      titleRu: "Инструкция газовой плиты Viking 30\" (VGCC5304BSS)",
      subEn: "Official Form F20543H · Hood height, 1/2\" gas stub (≤ 2\"), 120V outlet",
      subEs: "Manual F20543H · Altura de campana, gas 1/2\" (máx. 2\") y contacto 120V",
      subRu: "Паспорт F20543H · Высота вытяжки, газовый вывод 1/2\" (≤ 2\") и розетка 120В",
      kind: "pdf",
      driveUrl: "https://www.manualslib.com/p/897490/Viking-Professional-Custom-Vgcc5304bss.html",
      specUrl: "https://www.vikingrange.com/",
      pages: [
        { titleEn: "Hood Clearance Rule (Governs Over Zephyr)", titleEs: "Altura de Campana (Manda sobre Zephyr)", titleRu: "Высота вытяжки (приоритет над Zephyr)", bodyEn: "Viking VGCC5304BSS requires 30\" minimum to 36\" maximum open space from the 36\" cooking surface to the bottom of the metal hood (= 66\"–72\" off finished floor; target 67\"–68\"). Mounting at 64\" fails Viking.", bodyEs: "La estufa Viking VGCC5304BSS exige mínimo 30\" y máximo 36\" libres sobre la superficie de cocción de 36\" hasta la base de la campana (= 66\"–72\" del piso terminado; meta 67\"–68\"). Colgarla a 64\" falla la regla Viking.", bodyRu: "Газовая плита Viking VGCC5304BSS требует от 30\" до 36\" свободного зазора от конфорок (36\") до низа металлической вытяжки (= 66\"–72\" от чистого пола; цель 67\"–68\"). Высота 64\" нарушает требования Viking." },
        { titleEn: "Low Rear Gas Line & Shutoff Valve (≤ 2\" Max Poke-Out)", titleEs: "Tubería de Gas Baja y Llave de Paso (Máx. 2\" de Salida)", titleRu: "Низкий вывод газа и кран (вылет не более 2\")", bodyEn: "1/2\" rigid gas stub + accessible manual T-handle shutoff valve placed very low (9/16\" to 4-15/16\" off finished floor), recessed in a wall box or poking out 2\" max so the stove pushes back flush. Air-seal all wall and floor holes behind the range and pressure-test before closing the wall.", bodyEs: "Tubería rígida de gas de 1/2\" con llave de paso manual accesible colocada muy baja (entre 9/16\" y 4-15/16\" del piso terminado), empotrada en caja o saliendo máximo 2\" para que la estufa entre al ras. Sellar todos los huecos detrás de la estufa y hacer prueba de presión antes de cerrar el muro.", bodyRu: "Жёсткий газовый вывод 1/2\" с доступным ручным краном ставится в самом низу (от 9/16\" до макс. 4-15/16\" от чистого пола) в утопленном коробе или с вылетом не более 2\" от стены, чтобы плита встала вплотную. Загерметизируйте проходы в стене и полу и проведите опрессовку до зашивки." },
        { titleEn: "Standard 120V / 15A Plug Outlet (14/2 Wire — No 240V)", titleEs: "Contacto Normal 120V / 15A (Cable 14/2 — Sin 240V)", titleRu: "Стандартная розетка 120В / 15А (кабель 14/2 — НЕ 240В)", bodyEn: "All-gas range: needs a standard grounded 120V 3-prong outlet on its own dedicated 15A circuit run with 14/2 copper wire with ground (factory 4-ft cord plugs straight in for igniters, light, and fan). Place side-by-side with the gas stub in that same low strip, clear of the anti-tip bracket at 25-3/4\" from the South corner.", bodyEs: "Estufa 100% a gas: solo requiere contacto normal aterrizado de 120V (3 patas) en circuito dedicado de 15A con cable de cobre 14/2 con tierra (su cable de fábrica de 4 pies conecta directo para chisperos, luz y ventilador). Colocar junto al gas en la misma franja baja, libre del soporte antivuelco a 25-3/4\" de la esquina Sur.", bodyRu: "Полностью газовая плита: требуется обычная заземлённая розетка 120В (3 контакта) на выделенной линии 15А медным кабелем 14/2 (штатный шнур 4 фута питает розжиг, подсветку и конвекцию). Размещается рядом с газом в нижней полосе, не перекрывая антиопрокидывающий кронштейн на 25-3/4\" от южного угла." }
      ]
    }
  };

  const SHEET_ORDER = ["ks4-live", "hood-s1", "hood-s2", "range-gas", "tile-plan", "zephyr-oem", "viking-oem"];

  const INSTALL_STEPS = ["ks4-live", "hood-s1", "hood-s2", "range-gas", "tile-plan"];

  function isRu() {
    return state.lang === "ru";
  }

  function L(en, es, ru) {
    if (state.lang === "ru") return ru != null ? ru : en;
    if (state.lang === "es") return es != null ? es : en;
    return en;
  }

  function t(key, ...args) {
    const dict = I18N[state.lang] || I18N.en;
    const val = dict[key] !== undefined ? dict[key] : I18N.en[key];
    return typeof val === "function" ? val(...args) : val;
  }

  let toastTimer = null;
  function showToast(msg) {
    const el = document.getElementById("u4gToast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2600);
  }

  function scrollPlanTop() {
    const reset = () => { window.scrollTo(0, 0); };
    reset();
    requestAnimationFrame(reset);
  }

  function openPlan(planId) {
    const p = PLANS[planId];
    if (p && p.kind === "pdf" && state.activeTab && PLANS[state.activeTab] && PLANS[state.activeTab].kind !== "pdf") {
      state.prevPlanBeforeManual = state.activeTab === "range-hood-plan" ? state.installStep : state.activeTab;
    }
    if (p && p.parentPlan) {
      state.installStep = planId;
      state.activeTab = p.parentPlan;
    } else if (p) {
      state.activeTab = planId;
    }
    renderDrawer();
    scrollPlanTop();
  }

  function installStepNavHtml(curStep) {
    return `
      <div class="sheet-seg-tabs" role="tablist" aria-label="${L("Range & Hood Install Plan Steps", "Pasos del plan de estufa y campana", "Этапы монтажа плиты и вытяжки")}">
        ${INSTALL_STEPS.map(sid => {
          const sp = PLANS[sid];
          const act = curStep === sid;
          return `<button class="seg-tab-btn step-tab ${act ? "active" : ""}" data-step="${sid}" data-jump-sheet="${sid}" type="button" role="tab" aria-selected="${act}">${L(sp.tabEn, sp.tabEs, sp.tabRu)}</button>`;
        }).join("")}
      </div>
    `;
  }

  function buildKs4CrewSlots() {
    const lNum = Number(state.leftCabIn) || 18;
    const rNum = Number(state.rangeOpenIn) || 30;
    const nNum = Number(state.rightCabIn) || 18;
    const hWNum = Number(state.hoodWidthIn) || 30;
    const hAffNum = Number(state.hoodAff) || 68;
    const ctrNum = Number(state.counterHeightIn) || 36;
    const ceilNum = Number(state.ceilingHeightIn) || 121.5;
    const effT = effectiveFloorT();
    const lIn = fmtFrac(lNum);
    const rIn = fmtFrac(rNum);
    const nIn = fmtFrac(nNum);
    const hWIn = fmtFrac(hWNum);
    const rEnd = fmtFrac(lNum + rNum);
    const clIn = fmtFrac(lNum + rNum / 2);
    const cH = fmtFrac(ceilNum);
    const ctrH = fmtFrac(ctrNum);
    const hAff = fmtFrac(hAffNum);
    const hSub = fmtFrac(hAffNum + effT);
    const tStr = fmtFrac(effT);
    const hMarkEn = state.floorInstalled
      ? `Measure and mark the ${hAff}" AFF hood base height off finished floor.`
      : `Mark ${hAff}" AFF hood base (${hSub}" off bare subfloor with +${tStr}" floor allowance).`;
    const hMarkEs = state.floorInstalled
      ? `Medir y marcar la base de campana a ${hAff}" del piso terminado.`
      : `Marcar base de campana ${hAff}" AFF (${hSub}" desde subpiso con +${tStr}" de piso).`;
    const jbLow = Math.max(83, Math.ceil(hAffNum + 10.75 + 3));
    const jbHigh = jbLow + 3;
    const jbSpanEn = state.floorInstalled
      ? `${jbLow}"–${jbHigh}" AFF`
      : `${jbLow}"–${jbHigh}" AFF (${fmtFrac(jbLow + effT)}"–${fmtFrac(jbHigh + effT)}" subfloor)`;
    const jbSpanEs = state.floorInstalled
      ? `${jbLow}"–${jbHigh}" del piso`
      : `${jbLow}"–${jbHigh}" AFF (${fmtFrac(jbLow + effT)}"–${fmtFrac(jbHigh + effT)}" subpiso)`;
    const outAffNum = ctrNum + 8;
    const outAff = fmtFrac(outAffNum);
    const outSub = fmtFrac(outAffNum + effT);
    const outSpanEn = state.floorInstalled ? `${outAff}" AFF` : `${outAff}" AFF (${outSub}" subfloor)`;
    const outSpanEs = state.floorInstalled ? `${outAff}" del piso` : `${outAff}" AFF (${outSub}" subpiso)`;
    return {
      "ks4-live": {
        where: [`Stand in Kitchen facing West Range Wall (0" at South step corner; ${clIn}" C/L).`, `Párate en Cocina frente al Muro Oeste (0" en esquina Sur; eje ${clIn}").`],
        actions: [
          [`Mark the ${clIn}" vertical hood and range centerline from the South wall corner.`, `Marcar el eje vertical de campana y estufa a ${clIn}" del muro Sur.`],
          [hMarkEn, hMarkEs],
          [`Verify ${lIn}" South cabinet, ${rIn}" range opening, and ${nIn}" North cabinet widths.`, `Verificar ancho de gabinete Sur ${lIn}", vano de estufa ${rIn}" y gabinete Norte ${nIn}".`]
        ],
        guard: ['Hold wallboard until rough-in framing, duct, gas, and wire photos pass.', 'Mantener muro abierto hasta revisar fotos de refuerzo, ducto, gas y contacto.'],
        check: [`Photograph tape measure on the ${clIn}" centerline and ${hAff}" AFF hood mark.`, `Fotografiar cinta en el eje de ${clIn}" y marca de campana ${hAff}" AFF.`]
      },
      "hood-s1": {
        where: [`West Range Wall open stud cavity centered on ${clIn}" hood axis.`, `Postes abiertos del Muro Oeste centrados en el eje de ${clIn}".`],
        actions: [
          ['Fasten 3" structural screws through each stud end into the 2×10 hood blocking.', 'Asegurar tornillos estructurales de 3" en cada poste del refuerzo 2×10 de campana.'],
          [`Anchor the upper 2×6 chimney frame block tight under the ${cH}" ceiling plate.`, `Anclar el refuerzo 2×6 superior de chimenea bajo el techo de ${cH}".`],
          [`Plumb and level stud and blocking faces within 1/8" across the ${hWIn}" hood zone.`, 'Revisar con regla de 4 pies que postes y refuerzo queden planos (máx. 1/8") en el muro.']
        ],
        guard: ['Keep wood blocking flush with stud faces before 1/2" backer board.', 'Mantener refuerzos al ras del poste antes de instalar placa de 1/2".'],
        check: ['Photograph installed 2×10 and 2×6 blocking with tape measure in frame.', 'Fotografiar refuerzos 2×10 y 2×6 con cinta métrica en el muro abierto.']
      },
      "hood-s2": {
        where: ['Upper West Range Wall inside the 8-5/8" × 7-1/2" chimney shroud zone and straight up through the 66" attic.', 'Parte alta del Muro Oeste dentro del trazo de chimenea de 8-5/8" × 7-1/2" y recto por el ático de 66".'],
        actions: [
          [`The hood box is reported installed: record its measured height and offset against the plan band ${jbSpanEn}; do not set a second box.`, `La caja de la campana ya está instalada (reportado): anotar su altura y desfase medidos contra la franja del plano ${jbSpanEs}; no instalar otra caja.`],
          ['Pull dedicated white 14/2 copper cable (Dining Subpanel #7 15A AFCI) with 18" whip and panel breaker lock.', 'Tender cable blanco 14/2 (Subpanel Comedor #7 15A AFCI) a la campana con punta de 18" y seguro en breaker.'],
          ['Check plumb alignment through the reported 6" ceiling hole across the 66" attic to the flat roof; run straight-up 6" smooth rigid pipe (3 five-foot sticks) with no elbows.', 'Verificar plomada por el hoyo de 6" a través del ático de 66" hasta la azotea; subir tubo rígido liso recto de 6" (3 tramos de 5 pies) sin codos.']
        ],
        guard: ['Straight smooth rigid 26-ga galvanized steel pipe only — no elbows, no flex duct; keep completely separate from the old left-chase duct and furnace flue.', 'Solo tubo recto de acero galvanizado rígido liso cal. 26 — sin codos ni ducto flexible; mantener separado del ducto viejo izquierdo y de la calefacción.'],
        check: ['Record ceiling-hole plumb check, post-raise cover gap, and straight vertical cut length (10-1/4 to 11-1/4 ft); photograph 1" tile ring and labeled #7 cable (photos requested, not required).', 'Anotar plomada del hoyo en plafón, espacio tras subir campana y largo recto vertical (10-1/4 a 11-1/4 pies); fotografiar anillo de 1" y cable #7 (fotos solicitadas, no obligatorias).']
      },
      "range-gas": {
        where: [`Lower West Range Wall inside the ${rIn}" rear range pocket (${lIn}"–${rEnd}" N).`, `Parte baja del Muro Oeste detrás de la estufa de ${rIn}" (${lIn}"–${rEnd}" Norte).`],
        actions: [
          ['Install the 1/2" gas shutoff valve at 9/16"–4-15/16" height (max 2" from wall).', 'Instalar válvula de gas de 1/2" a 9/16"–4-15/16" del piso (máx. 2" del muro).'],
          ['Install the dedicated 120V/15A grounded range outlet (#6 14/2) in the low pocket.', 'Instalar contacto dedicado 120V/15A de estufa (#6 14/2) en la parte baja del muro.'],
          ['Test threaded gas joints with leak-detection solution before sliding range back.', 'Probar uniones de gas detrás de la estufa con solución jabonosa antes de cerrar.']
        ],
        guard: ['Do not wire a 240V range receptacle; Viking gas range uses 120V/15A.', 'Evitar contacto de 240V; la estufa Viking usa contacto 120V/15A en muro.'],
        check: ['Photograph tape measure confirming max 2" gas valve depth and low 120V outlet.', 'Fotografiar cinta confirmando válvula máx. 2" del muro y contacto 120V.']
      },
      "tile-plan": {
        where: [`West Range Wall above the ${ctrH}" counter up to the ${cH}" ceiling.`, `Muro Oeste sobre cubierta de ${ctrH}" hasta el techo de ${cH}".`],
        actions: [
          ['Fasten 1/2" cement backer board directly to studs with zero stud shims.', 'Instalar placa de cemento de 1/2" directo a postes del muro sin calzas.'],
          [`Set W1 and W2 counter outlet boxes with 1" tile rings at ${outSpanEn}.`, `Instalar contactos W1 y W2 de cubierta con anillos de 1" a ${outSpanEs}.`],
          [`Lay out centered wall tile on the ${clIn}" axis with ceramic bullnose left edge.`, `Trazar azulejo centrado en el eje de ${clIn}" con remate cerámico en el muro.`]
        ],
        guard: ['Avoid metal or Schluter tile edge strips, 45° miters, and 4" counter curbs.', 'Evitar perfiles metálicos en azulejo, cortes 45° y zoclo de 4" en cubierta.'],
        check: ['Photograph centered tile layout, 1" W1/W2 rings, and zero-metal left edge.', 'Fotografiar trazo de azulejo centrado, anillos 1" y orilla sin metal.']
      }
    };
  }

  function renderKs4CrewSlots(planId) {
    const cfg = buildKs4CrewSlots()[planId];
    if (!cfg) return "";
    state.stepChecks = state.stepChecks || {};
    return `
      <details class="key-facts" style="margin-top:8px;"><summary style="cursor:pointer;font-weight:700;font-size:0.84rem;">${L("Step Field Checklist ▾", "Lista de Verificación del Paso ▾", "Чек-лист шага ▾")}</summary>
        <div data-crew-slot="where" style="font-size:12px;margin:8px 0 6px;"><strong>${L("Where:", "Dónde:", "Где:")}</strong> ${L(cfg.where[0], cfg.where[1], cfg.where[0])}</div>
        <div data-crew-slot="actions" style="display:grid;gap:4px;margin-bottom:6px;">
          ${cfg.actions.map((pair, i) => {
            const cid = planId + "-chk-" + i;
            const on = !!state.stepChecks[cid];
            return `<label class="u4h-check-row" style="display:flex;gap:7px;align-items:flex-start;font-size:12px;cursor:pointer;"><input type="checkbox" data-ks4-chk="${cid}" ${on ? "checked" : ""}><span>${L(pair[0], pair[1], pair[0])}</span></label>`;
          }).join("")}
        </div>
        <div data-crew-slot="guard" style="font-size:11.8px;color:#b42318;margin-bottom:4px;"><strong>${L("Watch Out:", "Cuidado:", "Важно:")}</strong> ${L(cfg.guard[0], cfg.guard[1], cfg.guard[0])}</div>
        <div data-crew-slot="check" style="font-size:11.8px;color:#184e77;"><strong>${L("Photo Check:", "Foto de Control:", "Фотоконтроль:")}</strong> ${L(cfg.check[0], cfg.check[1], cfg.check[0])}</div>
      </details>
    `;
  }

  function renderSheetPager(planId) {
    const idx = SHEET_ORDER.indexOf(planId);
    if (idx < 0) return "";
    const prevId = idx > 0 ? SHEET_ORDER[idx - 1] : null;
    const nextId = idx < SHEET_ORDER.length - 1 ? SHEET_ORDER[idx + 1] : null;
    const prev = prevId ? PLANS[prevId] : null;
    const next = nextId ? PLANS[nextId] : null;
    const isStep = INSTALL_STEPS.includes(planId);
    return `
      ${isStep ? renderKs4CrewSlots(planId) : ""}
      <div class="binder-pager">
        <button class="pager-btn" ${prevId ? `data-jump-sheet="${prevId}"` : "disabled"} type="button">← ${prev ? L(prev.tabEn, prev.tabEs, prev.tabRu) : L("Prev", "Anterior", "Назад")}</button>
        <span class="pager-meta">${isStep ? L(`Step ${INSTALL_STEPS.indexOf(planId) + 1} of 5`, `Paso ${INSTALL_STEPS.indexOf(planId) + 1} de 5`, `Шаг ${INSTALL_STEPS.indexOf(planId) + 1} из 5`) : L("Manual", "Manual", "Паспорт")}</span>
        <button class="pager-btn" ${nextId ? `data-jump-sheet="${nextId}"` : "disabled"} type="button">${next ? L(next.tabEn, next.tabEs, next.tabRu) : L("Next", "Siguiente", "Далее")} →</button>
      </div>
    `;
  }

  function triggerBlueprintPdfExport() {
    if (window.U4PlanNav && typeof window.U4PlanNav.getStaticPdfUrl === "function") {
      var staticUrl = window.U4PlanNav.getStaticPdfUrl("kitchen-west-ks4", state.lang);
      if (staticUrl) {
        var win = window.open(staticUrl, "_blank", "noopener");
        if (win) return;
        window.location.href = staticUrl;
        return;
      }
    }
    showToast(L("Generating 2-page print PDF...", "Generando PDF de 2 páginas...", "Формирование PDF на 2 страницы…"));
    if (window.U4PLAN && typeof window.U4PLAN.setLang === "function") {
      window.U4PLAN.setLang(state.lang);
    }
    const bpBtn = document.getElementById("btn-download-pdf");
    if (bpBtn) bpBtn.click();
    else window.print();
  }

  function renderVoiceStrip() { /* standalone 5-step mode uses inline toast & mark replies */ }
  function renderPage() {}
  function renderAll() { renderTopChrome(); renderDrawer(); }

  function setAppMode(mode) {
    const isBp = mode === "blueprint";
    const guideEl = document.getElementById("u4-5step-app");
    const bpEl = document.getElementById("blueprint-sheet-shell");
    if (guideEl) guideEl.hidden = isBp;
    if (bpEl) bpEl.hidden = !isBp;
    document.body.classList.toggle("mode-5step", !isBp);
    if (isBp && window.U4PLAN && typeof window.U4PLAN.render === "function") {
      window.U4PLAN.setLang(state.lang);
      window.U4PLAN.render();
    }
    window.scrollTo(0, 0);
  }

  function renderTopChrome() {
    const es = state.lang === "es";
    const isWikiPlans = /\/plans\//.test(window.location.pathname || "");
    const backHref = isWikiPlans ? "../../#kitchen" : "../../index.html#kitchen";
    const fpHref = (isWikiPlans ? "../kitchen-floor-plan/index.html" : "../floor-plan-pilot/index.html") + `?lang=${state.lang}`;
    const backEl = document.getElementById("u4gBackKitchen");
    const fpEl = document.getElementById("u4gFloorPlanLink");
    const langBtn = document.getElementById("u4gLangBtn");
    const themeBtn = document.getElementById("u4gThemeBtn");
    const pdfBtn = document.getElementById("u4gPdfBtn");
    const bpBtn = document.getElementById("u4gBlueprintBtn");
    const holdEl = document.getElementById("u4gHoldStrip");
    const retLbl = document.getElementById("u4gBpReturnLabel");
    const retBtn = document.getElementById("u4gBpReturnBtn");

    document.documentElement.lang = state.lang;
    document.documentElement.setAttribute("data-theme", state.theme);
    document.title = L("West Range & Hood Wall — Unit 4 Kitchen", "Muro Oeste de Estufa y Campana — Cocina U4", "Западная стена плиты и вытяжки — Кухня Кв. 4");
    if (window.U4LiveAi && typeof window.U4LiveAi.setLang === "function") window.U4LiveAi.setLang(state.lang);
    if (backEl) { backEl.href = backHref; backEl.textContent = L("← Back to Kitchen", "← Cocina", "← Назад: Кухня"); }
    if (fpEl) { fpEl.href = fpHref; fpEl.textContent = L("Full Floor Plan →", "Planta de Cocina →", "План этажа кухни →"); }
    if (langBtn) langBtn.textContent = L("Español (MX)", "Русский (RU)", "English (EN)");
    if (themeBtn) themeBtn.textContent = state.theme === "dark" ? L("☀ Light", "☀ Claro", "☀ Светлая") : L("☾ Dark", "☾ Oscuro", "☾ Тёмная");
    if (pdfBtn) pdfBtn.textContent = L("Print", "Imprimir", "Печать");
    if (bpBtn) bpBtn.hidden = true;
    if (holdEl) {
      holdEl.innerHTML = L(
        "<strong>MOCKUP &amp; PLANNING ONLY:</strong> Pre-drywall mockup guide. <strong>NOT</strong> final gas/electrical tie-in and <strong>NOT</strong> drywall close-in permission.",
        "<strong>SOLO MAQUETA Y PLANEACIÓN:</strong> Referencia pre-tablaroca. <strong>NO</strong> autoriza conexión final de gas/electricidad ni cierre de muro.",
        "<strong>ТОЛЬКО РАЗМЕТКА И ПРОВЕРКА ДО ГКЛ:</strong> Руководство для примерки по открытому каркасу. <strong>НЕ</strong> является разрешением на финальное подключение газа/электрики или зашивку стены."
      );
    }
    if (retLbl) retLbl.textContent = L("Viewing Technical Print Blueprint", "Viendo plano técnico de impresión", "Просмотр технического чертежа для печати");
    if (retBtn) retBtn.textContent = L("← Back to 5-Step Interactive Guide", "← Volver a la Guía de 5 Pasos", "← Назад к интерактивному плану из 5 шагов");
  }

  function fmtFrac(v) {
    const num = Number(v);
    if (!Number.isFinite(num)) return "0";
    const sign = num < 0 ? "-" : "";
    const abs = Math.abs(num);
    let whole = Math.floor(abs);
    let rem16 = Math.round((abs - whole) * 16);
    if (rem16 === 16) {
      whole += 1;
      rem16 = 0;
    }
    if (rem16 === 0) return `${sign}${whole}`;
    let a = rem16, b = 16;
    while (b) { const t = b; b = a % b; a = t; }
    const frac = `${rem16 / a}/${16 / a}`;
    return whole > 0 ? `${sign}${whole}-${frac}` : `${sign}${frac}`;
  }

  function currentSheetKey() {
    if (state.activeTab === "range-hood-plan") return state.installStep || "ks4-live";
    if (["ks4-live", "hood-s1", "hood-s2", "range-gas", "tile-plan"].includes(state.activeTab)) return state.activeTab;
    return null;
  }

  function detectZone(sheetKey, x, y) {
    if (sheetKey === "ks4-live") {
      if (y < 54) return L("Upper Blocking (110\"–121-1/2\")", "Refuerzo superior (110\"–121-1/2\")", "Верхняя закладная (110\"–121-1/2\")");
      if (x >= 196 && x <= 212 && y >= 94 && y <= 114) return L("1-Gang 15A Box (84\"–88\" AFF)", "Caja 1-gang 15A (84\"–88\" AFF)", "Подрозетник 1-gang 15А (84\"–88\" от пола)");
      if (x >= 180 && x <= 200 && y < 140) return L("6\" Rigid Duct", "Ducto rígido 6\"", "Жёсткий воздуховод 6\"");
      if (y >= 104 && y <= 134) return L("Lower Blocking (72\"–83\" · 9-27/32\" screws)", "Refuerzo inferior (72\"–83\" · 9-27/32\")", "Нижняя закладная 2×10 (72\"–83\" · винты 9-27/32\")");
      if (y >= 122 && y <= 165 && x >= 156 && x <= 224) return L("Zephyr 30\" Hood", "Campana Zephyr 30\"", "Вытяжка Zephyr 30\"");
      if (y >= 205 && x >= 157 && x <= 223) return L("Viking 30\" Range", "Estufa Viking 30\"", "Газовая плита Viking 30\"");
      if (y >= 205 && x >= 116 && x < 157) return L("South 18\" Base Cabinet", "Gabinete base Sur (18\")", "Южная нижняя тумба (18\")");
      if (y >= 205 && x > 223 && x <= 264) return L("North 18\" Base Cabinet", "Gabinete base Norte (18\")", "Северная нижняя тумба (18\")");
      return L("West Wall", "Muro Oeste", "Западная стена");
    }
    if (sheetKey === "hood-s1") {
      if (y < 76) return L("Upper 8-5/8\" Bracket & Blocking (110\"–121-1/2\")", "Soporte superior 8-5/8\" (110\"–121-1/2\")", "Верхний кронштейн 8-5/8\" и закладная (110\"–121-1/2\")");
      if (y >= 124 && y <= 216) return L("Line B Screws (9-27/32\" on C/L 33\")", "Tornillos Línea B (9-27/32\" en C/L 33\")", "Несущие винты Линии B (9-27/32\" по оси 33\")");
      return L("West Wall Stud Framing (16\" OC)", "Postes muro Oeste (16\" OC)", "Стойки каркаса западной стены (шаг 16\")");
    }
    if (sheetKey === "hood-s2") {
      if (y < 158) return L("8-5/8\"×7-1/2\" Chimney Cutaway & 1-Gang Box", "Corte chimenea 8-5/8\"×7-1/2\" y caja 1-gang", "Разрез короба 8-5/8\"×7-1/2\" и коробка 1-gang");
      return L("Dedicated Roof Exhaust Route (6\")", "Ducto exclusivo a la azotea (6\")", "Отдельный воздуховод через кровлю (6\")");
    }
    if (sheetKey === "range-gas") {
      if (y < 145) return L("Viking Lower Rear Utility Zone (Gas + 120V + Anti-Tip)", "Zona trasera Viking (gas 1/2\" + 120V + antivuelco)", "Нижняя зона за плитой Viking (газ 1/2\" + 120В + упор)");
      return L("Side Depth Cutaway: Max Gas Protrusion (≤ 2\") & Rear Trim", "Corte lateral: salida máxima de gas (≤ 2\") y respaldo trasero", "Боковой разрез: вылет газа (≤ 2\") и задняя планка");
    }
    if (sheetKey === "tile-plan") {
      if (y >= 175 && x < 165) return L("Left Countertop Outlet W1 (9\" from South)", "Contacto de cubierta izquierdo W1 (9\" del Sur)", "Левая розетка столешницы W1 (9\" от Юга)");
      if (y >= 175 && x > 215) return L("Right Countertop Outlet W2 (57\" from South)", "Contacto de cubierta derecho W2 (57\" del Sur)", "Правая розетка столешницы W2 (57\" от Юга)");
      if (y > 215) return L("Tile-to-Counter Seam (Silicone only, no 4\" stone curb)", "Unión azulejo con cubierta (silicón, sin zoclo de 4\")", "Примыкание плитки к столешнице (силикон, без бортика 4\")");
      return L("Full-Height Tile Layout on 1/2\" HardieBacker", "Trazo de azulejo sobre HardieBacker 1/2\"", "Раскладка плитки до потолка по HardieBacker 1/2\"");
    }
    return L("Plan Spot", "Punto en plano", "Точка на плане");
  }

  const MIC_SVG = `<svg width="14" height="14" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7" y="2.5" width="6" height="9.5" rx="3"/><path d="M4.5 9.5a5.5 5.5 0 0 0 11 0"/><line x1="10" y1="15" x2="10" y2="18"/><line x1="7" y1="18" x2="13" y2="18"/></svg>`;

  function sheetViewBoxHeight(sheetKey) {
    return sheetKey === "tile-plan" ? 292 : (sheetKey === "range-gas" ? 288 : 310);
  }

  function activePinSteerHtml(sheetKey) {
    const es = state.lang === "es";
    const marks = state.marksBySheet[sheetKey] || [];
    const idx = marks.findIndex(m => m.id === state.selectedMarkId);
    if (idx < 0) return "";
    const m = marks[idx];
    const isListening = dictatingMarkId === m.id;
    const vbH = sheetViewBoxHeight(sheetKey);
    const pctX = (m.x / 380) * 100;
    const pctY = (m.y / vbH) * 100;
    const placeBelow = pctY < 62;
    const topStyle = placeBelow
      ? `top:calc(${pctY.toFixed(1)}% + ${m.r + 8}px);`
      : `bottom:calc(${(100 - pctY).toFixed(1)}% + ${m.r + 8}px);`;
    const leftPct = Math.max(2, Math.min(50, pctX - 34));
    return `
      <div class="pin-steer" id="activePinSteer" style="left:clamp(8px, ${leftPct.toFixed(1)}%, calc(100% - 304px));${topStyle}">
        <div class="pin-steer-head">
          <div style="display:flex;align-items:center;gap:5px;min-width:0">
            <span class="mark-num" style="width:18px;height:18px;font-size:10px;background:var(--cobalt)">${idx + 1}</span>
            <span class="mark-zone">${detectZone(sheetKey, m.x, m.y)}</span>
          </div>
          <button class="pin-steer-btn" data-del-mark="${m.id}" type="button" style="height:22px;padding:0 6px;color:var(--crimson)">×</button>
        </div>
        <div class="pin-steer-row">
          <input id="steerInput" data-input-mark="${m.id}" type="text" value="${(m.comment || "").replace(/"/g, "&quot;")}" placeholder="${L("Ask or change this spot...", "Escribe o usa el micrófono...", "Спросите или измените эту точку…")}">
          <button class="pin-steer-btn ${isListening ? "listening" : ""}" data-dictate-mark="${m.id}" type="button" aria-label="${L("Voice dictation", "Dictado por voz", "Голосовой ввод")}" title="${L("Microphone", "Micrófono", "Микрофон")}" style="display:inline-flex;align-items:center;justify-content:center;width:30px;padding:0">${MIC_SVG}</button>
          <button class="pin-steer-btn send" data-send-steer="${m.id}" type="button">${L("Send", "Enviar", "Отправить")}</button>
        </div>
        <div class="pin-steer-foot">
          <span>${L("Drag circle to move · pull dot to resize", "Arrastra el círculo para moverlo", "Потяните круг для сдвига или точку для размера")}</span>
          <div style="display:flex;gap:4px">
            <button class="pin-steer-btn" data-send-ask="${m.id}" type="button" style="height:22px;padding:0 7px">${L("Ask", "Preguntar", "Спросить")}</button>
            <button class="pin-steer-btn" data-send-modify="${m.id}" type="button" style="height:22px;padding:0 7px">${L("Modify", "Modificar", "Изменить")}</button>
          </div>
        </div>
        ${m.reply ? `<div class="comment-reply ${m.status === "applied" ? "applied" : ""}" style="font-size:11.5px;padding:5px 8px">${m.reply}</div>` : ""}
      </div>
    `;
  }

  function svgMarksHtml(sheetKey) {
    const marks = state.marksBySheet[sheetKey] || [];
    const maxTagY = sheetViewBoxHeight(sheetKey) - 22;
    return marks.map((m, idx) => {
      const sel = m.id === state.selectedMarkId;
      const stroke = m.status === "applied" ? "#1B6B46" : (sel ? "#184E77" : "#B42318");
      const fill = m.status === "applied" ? "rgba(27,107,70,0.14)" : (sel ? "rgba(24,78,119,0.14)" : "rgba(180,35,24,0.12)");
      // Callout leader line extending cleanly to the left or right edge
      const goRight = m.x >= 190;
      const edgeX = m.x + (goRight ? m.r : -m.r);
      const tagX = goRight ? Math.min(342, m.x + m.r + 24) : Math.max(38, m.x - m.r - 24);
      const tagY = Math.max(22, Math.min(maxTagY, m.y - 6));
      const handleX = m.x + Math.round(m.r * 0.72);
      const handleY = m.y + Math.round(m.r * 0.72);
      return `
        <g class="mark-group" data-mark-id="${m.id}">
          <line x1="${edgeX}" y1="${m.y}" x2="${tagX}" y2="${tagY}" stroke="${stroke}" stroke-width="1.4" stroke-dasharray="3 2"/>
          <circle cx="${m.x}" cy="${m.y}" r="${m.r}" fill="${fill}" stroke="${stroke}" stroke-width="${sel ? 2.4 : 1.7}" stroke-dasharray="${sel ? 'none' : '4 2'}"/>
          <rect x="${tagX - 18}" y="${tagY - 10}" width="36" height="20" rx="10" fill="${stroke}" stroke="#FFFFFF" stroke-width="1.5"/>
          <text x="${tagX}" y="${tagY + 3.5}" text-anchor="middle" font-size="9" font-weight="700" fill="#FFFFFF" pointer-events="none">#${idx + 1}</text>
          ${sel ? `<circle class="mark-resize" data-resize-id="${m.id}" cx="${handleX}" cy="${handleY}" r="5" fill="#FFFFFF" stroke="${stroke}" stroke-width="2"/>` : ""}
        </g>
      `;
    }).join("");
  }

  let activeRecog = null;
  let dictatingMarkId = null;

  function markEditorAndListHtml(sheetKey) {
    const es = state.lang === "es";
    const marks = state.marksBySheet[sheetKey] || [];
    if (!marks.length) return "";
    return `
      <div class="mark-list">
        ${marks.map((m, idx) => {
          const sel = m.id === state.selectedMarkId;
          const isListening = dictatingMarkId === m.id;
          return `
            <div class="comment-card ${sel ? "selected" : ""}" data-card-mark="${m.id}">
              <div class="comment-top">
                <div style="display:flex;align-items:center;gap:6px;min-width:0">
                  <span class="mark-num" style="background:${m.status === 'applied' ? 'var(--pine)' : (sel ? 'var(--cobalt)' : 'var(--crimson)')}">${idx + 1}</span>
                  <span class="mark-zone">${detectZone(sheetKey, m.x, m.y)}</span>
                </div>
                <button class="mini-btn" data-del-mark="${m.id}" type="button" style="padding:2px 7px;color:var(--crimson)">×</button>
              </div>

              <div class="comment-line-row">
                <input class="comment-line-input" data-input-mark="${m.id}" type="text" value="${(m.comment || "").replace(/"/g, "&quot;")}" placeholder="${L("Type or use microphone...", "Escribe o usa el micrófono...", "Введите текст или нажмите микрофон…")}">
                <button class="mic-btn ${isListening ? "listening" : ""}" data-dictate-mark="${m.id}" type="button" aria-label="${L("Voice dictation", "Dictado por voz", "Голосовой ввод")}" title="${L("Microphone", "Micrófono", "Микрофон")}" style="display:inline-flex;align-items:center;justify-content:center;width:34px;padding:0">${MIC_SVG}</button>
              </div>

              <div class="comment-actions">
                <span style="font-size:11px;color:var(--ink-3)">${L("Send this comment individually:", "Enviar este comentario al agente:", "Отправить комментарий помощнику:")}</span>
                <div style="display:flex;gap:5px">
                  <button class="mini-btn" data-send-ask="${m.id}" type="button">${L("Ask AI", "Preguntar IA", "Спросить ИИ")}</button>
                  <button class="mini-btn primary" data-send-modify="${m.id}" type="button">${L("Modify plan", "Modificar plano", "Изменить план")}</button>
                </div>
              </div>

              ${m.reply ? `<div class="comment-reply ${m.status === "applied" ? "applied" : ""}">${m.reply}</div>` : ""}
            </div>
          `;
        }).join("")}
      </div>
    `;
  }

  function handleIndividualComment(sheetKey, mark, mode) {
    const es = state.lang === "es";
    const zone = detectZone(sheetKey, mark.x, mark.y);
    const txt = (mark.comment || "").trim();
    const low = txt.toLowerCase();

    if (mode === "modify") {
      // Real interactive agent plan modification based on the comment!
      const numMatch = low.match(/(\d+(?:\.\d+)?)/);
      if (low.includes("hood") || low.includes("campana") || (sheetKey === "ks4-live" && numMatch && Number(numMatch[1]) >= 60 && Number(numMatch[1]) <= 76)) {
        const target = numMatch ? Math.max(64, Math.min(74, Math.round(Number(numMatch[1])))) : 70;
        state.hoodAff = target;
        const clr = target - 36;
        mark.status = "applied";
        mark.reply = es
          ? `✓ Plano modificado: altura de campana actualizada a ${target}" (${clr}" sobre la estufa Viking · ${clr >= 30 && clr <= 36 ? "CUMPLE" : "REVISAR"}).`
          : `✓ Plan modified: hood bottom updated to ${target}" (${clr}" above 36" Viking range · ${clr >= 30 && clr <= 36 ? "Viking 30\"–36\" PASS" : "OUT OF VIKING RANGE"}).`;
      } else if (low.includes("floor") || low.includes("piso") || low.includes("buildup") || low.includes("1 inch") || low.includes("1\"")) {
        state.floorT = low.includes("0.5") || low.includes("1/2") ? 0.5 : (low.includes("1") && !low.includes("3/4") ? 1.0 : 0.75);
        mark.status = "applied";
        mark.reply = es
          ? `✓ Plano modificado: espesor de piso actualizado a ${fmtFrac(state.floorT)}" — todas las cotas sobre subpiso recalculadas.`
          : `✓ Plan modified: floor buildup updated to ${fmtFrac(state.floorT)}" — all subfloor tape marks recalculated live.`;
      } else if (low.includes("4x4") || low.includes("4\"x4\"") || low.includes("4×4")) {
        state.jboxMode = "box4x4";
        mark.status = "applied";
        mark.reply = es ? "✓ Ducto y 15A actualizado: mostrando por qué la caja 4\"×4\" sobresale 2-11/16\" fuera de la chimenea de 8-5/8\"." : "✓ Vent Duct & 15A updated: showing why a 4\"×4\" box beside the 6\" pipe sticks 2-11/16\" past the 8-5/8\" chimney onto the tile.";
      } else if (low.includes("clash") || low.includes("center") || low.includes("100")) {
        state.jboxMode = "centerClash";
        mark.status = "applied";
        mark.reply = es ? "✓ Ducto y 15A actualizado: mostrando el choque si se centra la caja detrás del ducto de 6\"." : "✓ Vent Duct & 15A updated: showing collision when centered behind the 6\" pipe (< 1\" wall gap).";
      } else if (low.includes("1-gang") || low.includes("hardwire") || low.includes("offset") || low.includes("move") || low.includes("desplaz")) {
        state.jboxMode = "oem1gang";
        mark.status = "applied";
        mark.reply = es ? "✓ Ducto y 15A actualizado: caja 1-gang (2\"×3\") a 84\"–88\" AFF y ±2-1/4\" del centro — oculta 100% dentro de 8-5/8\"." : "✓ Vent Duct & 15A updated: recessed 1-gang (2\"×3\") box at 84\"–88\" AFF, C/L ± 2-1/4\" — hidden 11/16\" inside 8-5/8\" chimney.";
      } else if (low.includes("attic") || low.includes("ático") || low.includes("side") || low.includes("lateral") || low.includes("takeoff") || low.includes("tie-in") || low.includes("empalme") || low.includes("elbow") || low.includes("codo")) {
        /* Dec 9: straight-up vertical roof route ONLY with zero elbows; old chase tie-in and elbows are disallowed */
        mark.status = "answered";
        mark.reply = es
          ? "Ruta recta vertical bloqueada (sin codos): tubo rígido liso de 6\" sube recto por el hoyo de 6\" del plafón (121-1/2\"), cruza el ático de 66\" (5' 6\") y sale directo por tapa metálica de 6\" en azotea (3 tramos de 5 pies = 15 pies; ~41 de 100 pies equiv.). El ducto viejo queda aparte."
          : "Straight-up roof route locked (no elbows): 6\" smooth rigid steel pipe rises straight through the 6\" ceiling hole (121-1/2\"), across the 66\" (5 ft 6 in) attic, and straight out a flashed 6\" metal roof cap (buy 3 five-foot sticks = 15 ft; ~41 of 100 equiv. ft). Old chase duct stays separate.";
      } else if (low.includes("flex")) {
        mark.status = "answered";
        mark.reply = es ? "No se permite ducto flexible: solo metal rígido liso de 6\"." : "Flexible duct is not allowed: 6\" smooth rigid metal only.";
      } else {
        mark.status = "applied";
        mark.reply = es
          ? `✓ Cambio propuesto registrado en "${zone}" en la bandeja del proyecto para revisión: "${txt || "Ajuste marcado"}".`
          : `✓ Proposed edit logged on "${zone}" and saved to project intake for review: "${txt || "Marked adjustment"}".`;
      }
      showToast(mark.status === "applied" ? (es ? "Agente aplicó el cambio al plano" : "Agent applied comment to plan") : (es ? "Nota registrada; el plano no cambió" : "Note logged; plan unchanged"));
      renderAll();
      return;
    }

    // mode === "ask"
    mark.status = "answered";
    if (zone.toLowerCase().includes("cabinet") || zone.toLowerCase().includes("gabinete")) {
      mark.reply = es
        ? `Respuesta IA (${zone}): Base proporcional de 18" ancho × 36" alto a cada lado de la estufa Viking de 30" (total muro Oeste 66-1/4" con ajuste de 1/4").`
        : `AI Answer (${zone}): Proportional 18" W × 36" H prefinished base cabinet flanking the 30" Viking range (66-1/4" total wall width with +1/4" scribe).`;
    } else if (zone.toLowerCase().includes("1-gang") || zone.toLowerCase().includes("chimney") || zone.toLowerCase().includes("caja") || low.includes("box") || low.includes("100")) {
      mark.reply = es
        ? `Respuesta IA (${zone}): Manual Zephyr p. 3 es conexión directa (120V/415W/15A). Usa caja empotrada 1-gang (2"×3", placa 2-3/4") a 84"–88" AFF, desplazada 2-1/4" del centro al lado del knockout — queda 11/16" oculta dentro de la chimenea de 8-5/8" y libra el ducto curvo de 6". Nunca pongas una caja 4"×4" al lado del ducto (sobresale 2-11/16").`
        : `AI Answer (${zone}): Zephyr Manual p. 3 is direct hardwire (120V/415W/15A). Use a flush 1-gang box (2"×3", 2-3/4" KO plate + 90° 3/8" whip) at 84"–88" AFF, offset 2-1/4" from C/L on the hood knockout side — stays 11/16" hidden inside the 8-5/8" cover and clears the curved 6" pipe (~1.9" gap). A 4"×4" box sticks 2-11/16" out past the chimney.`;
    } else if (zone.toLowerCase().includes("duct") || zone.toLowerCase().includes("exhaust") || zone.toLowerCase().includes("roof") || low.includes("attic") || low.includes("side") || low.includes("roof")) {
      mark.reply = es
        ? `Respuesta IA (${zone}): La campana sale recto hacia arriba por la azotea sin ningún codo: tubo de acero galvanizado rígido liso cal. 26 de 6" por el hoyo de 6" (121-1/2" AFF), cruzando el ático registrado de 66" (5' 6") hasta una tapa metálica de 6" con compuerta (10-1/4 a 11-1/4 pies netos -> comprar 3 tramos de 5 pies = 15 pies + 2 coples; ~41 de 100 pies equiv.). El ducto viejo queda aparte.`
        : `AI Answer (${zone}): The hood vents straight up through the roof with no elbows: 6" 26-ga smooth rigid galvanized pipe through the 6" ceiling hole (121-1/2" AFF), straight across the recorded 66" (5 ft 6 in) clear attic, into a flashed 6" metal roof cap with backdraft damper (10-1/4 to 11-1/4 ft net -> buy 3 five-foot sticks = 15 ft + 2 couplings; ~41 of 100 equivalent ft). Old left-chase duct stays separate.`;
    } else if (zone.toLowerCase().includes("block") || zone.toLowerCase().includes("screw") || zone.toLowerCase().includes("refuerzo") || zone.toLowerCase().includes("tornill")) {
      const lineB = fmtFrac(state.hoodAff + (KS4.line_b != null ? KS4.line_b : 9.5625));
      mark.reply = es
        ? `Respuesta IA (${zone}): Manual Zephyr p. 4: solo 2 tornillos en Línea B (${lineB}" AFF) separados 9-27/32" (±4-15/16" del centro 33"), más soporte superior de 8-5/8". Pon respaldo 2× entre postes estrictamente dentro del ancho de 30" (inf. 72"–83", sup. 110"–121-1/2").`
        : `AI Answer (${zone}): Zephyr Manual p. 4 fig. A: only 2 screws on Line B (${lineB}" AFF) spaced 9-27/32" apart (±4-15/16" from C/L 33"), plus narrow 8-5/8" top bracket. Nail solid 2× stud-to-stud strictly inside the 30" hood width (lower 72"–83", upper 110"–121-1/2").`;
    } else {
      mark.reply = es
        ? `Respuesta IA (${zone}): Campana actual a ${state.hoodAff}" AFF (${+(state.hoodAff - state.counterHeightIn).toFixed(4)}" sobre estufa Viking · Línea B ${fmtFrac(state.hoodAff + (KS4.line_b != null ? KS4.line_b : 9.5625))}"). Ducto rígido 6" al ducto dedicado de cocina; caja 1-gang 15A a 84"–88" AFF.`
        : `AI Answer (${zone}): Current hood bottom is ${state.hoodAff}" AFF (${+(state.hoodAff - state.counterHeightIn).toFixed(4)}" above Viking range · Line B ${fmtFrac(state.hoodAff + (KS4.line_b != null ? KS4.line_b : 9.5625))}"). 6" rigid duct to dedicated kitchen exhaust; recessed 1-gang 15A box at 84"–88" AFF.`;
    }
    renderDrawer();
  }

  function wireInteractiveSvgMarks(sheetKey, svgId, wrapId) {
    const svg = document.getElementById(svgId);
    const wrap = document.getElementById(wrapId);
    if (!svg || !wrap) return;
    const es = state.lang === "es";
    const marks = state.marksBySheet[sheetKey] || (state.marksBySheet[sheetKey] = []);
    const vb = svg.viewBox && svg.viewBox.baseVal;
    const vbW = (vb && vb.width) ? vb.width : 380;
    const vbH = (vb && vb.height) ? vb.height : sheetViewBoxHeight(sheetKey);

    function ensureDragGhost() {
      let el = document.getElementById("dragGhost");
      if (!el) {
        el = document.createElement("div");
        el.id = "dragGhost";
        el.className = "drag-ghost no-print";
        el.setAttribute("aria-hidden", "true");
        el.textContent = "⊕";
        document.body.appendChild(el);
      }
      return el;
    }

    let tapPlaceMode = false;
    const dragPill = document.getElementById("dragMarkPill");
    function setTapPlace(on) {
      tapPlaceMode = !!on;
      wrap.classList.toggle("drop-target", tapPlaceMode);
      if (dragPill) {
        dragPill.classList.toggle("is-armed", tapPlaceMode);
        dragPill.setAttribute("aria-pressed", tapPlaceMode ? "true" : "false");
        dragPill.textContent = tapPlaceMode
          ? L("Tap plan ✕", "Toca el plano ✕", "Коснитесь плана ✕")
          : L("⊕ Drag / Tap", "⊕ Arrastrar / Tocar", "⊕ Перетащить / Отметить");
      }
    }

    function clientToSvg(cx, cy) {
      const rect = svg.getBoundingClientRect();
      const w = rect.width || 1;
      const h = rect.height || 1;
      return {
        x: Math.max(20, Math.min(vbW - 20, Math.round(((cx - rect.left) / w) * vbW))),
        y: Math.max(20, Math.min(vbH - 20, Math.round(((cy - rect.top) / h) * vbH)))
      };
    }

    function addMarkAt(pt) {
      document.getElementById("u4gToast")?.classList.remove("show");
      const id = sheetKey + "-" + Date.now();
      marks.push({ id, x: pt.x, y: pt.y, r: 16, comment: "", reply: "", status: "" });
      state.selectedMarkId = id;
      renderDrawer();
      const inp = document.getElementById("steerInput") || document.querySelector(`[data-input-mark="${id}"]`);
      if (inp) {
        try { inp.focus({ preventScroll: true }); } catch (_) { inp.focus(); }
      }
    }

    svg.ondblclick = (e) => {
      setTapPlace(false);
      addMarkAt(clientToSvg(e.clientX, e.clientY));
    };

    let activeDrag = null;
    svg.onpointerdown = (e) => {
      const resizeEl = e.target.closest("[data-resize-id]");
      const markEl = e.target.closest("[data-mark-id]");
      if (resizeEl) {
        const m = marks.find(x => x.id === resizeEl.dataset.resizeId);
        if (!m) return;
        e.preventDefault();
        activeDrag = { mode: "resize", mark: m };
        try { svg.setPointerCapture(e.pointerId); } catch (_) {}
        return;
      }
      if (markEl) {
        const m = marks.find(x => x.id === markEl.dataset.markId);
        if (!m) return;
        e.preventDefault();
        state.selectedMarkId = m.id;
        const pt = clientToSvg(e.clientX, e.clientY);
        activeDrag = { mode: "move", mark: m, dx: m.x - pt.x, dy: m.y - pt.y, moved: false };
        try { svg.setPointerCapture(e.pointerId); } catch (_) {}
        return;
      }
      if (tapPlaceMode) {
        e.preventDefault();
        setTapPlace(false);
        addMarkAt(clientToSvg(e.clientX, e.clientY));
      }
    };
    svg.onpointermove = (e) => {
      if (!activeDrag) return;
      const pt = clientToSvg(e.clientX, e.clientY);
      const m = activeDrag.mark;
      if (activeDrag.mode === "move") {
        m.x = Math.max(20, Math.min(vbW - 20, pt.x + activeDrag.dx));
        m.y = Math.max(20, Math.min(vbH - 20, pt.y + activeDrag.dy));
        activeDrag.moved = true;
      } else if (activeDrag.mode === "resize") {
        m.r = Math.max(10, Math.min(46, Math.round(Math.hypot(pt.x - m.x, pt.y - m.y))));
      }
      const g = svg.querySelector(`[data-mark-id="${m.id}"]`);
      if (g) {
        const goRight = m.x >= 190;
        const edgeX = m.x + (goRight ? m.r : -m.r);
        const tagX = goRight ? Math.min(342, m.x + m.r + 24) : Math.max(38, m.x - m.r - 24);
        const tagY = Math.max(22, Math.min(vbH - 22, m.y - 6));
        const hx = m.x + Math.round(m.r * 0.72), hy = m.y + Math.round(m.r * 0.72);
        const line = g.querySelector("line");
        const circles = g.querySelectorAll("circle");
        const rect = g.querySelector("rect");
        const txt = g.querySelector("text");
        if (line) { line.setAttribute("x1", edgeX); line.setAttribute("y1", m.y); line.setAttribute("x2", tagX); line.setAttribute("y2", tagY); }
        if (circles[0]) { circles[0].setAttribute("cx", m.x); circles[0].setAttribute("cy", m.y); circles[0].setAttribute("r", m.r); }
        if (rect) { rect.setAttribute("x", tagX - 18); rect.setAttribute("y", tagY - 10); }
        if (txt) { txt.setAttribute("x", tagX); txt.setAttribute("y", tagY + 3.5); }
        if (circles[1]) { circles[1].setAttribute("cx", hx); circles[1].setAttribute("cy", hy); }
      }
    };
    svg.onpointerup = () => {
      if (!activeDrag) return;
      const moved = activeDrag.moved || activeDrag.mode === "resize";
      activeDrag = null;
      renderDrawer();
      if (moved) showToast(L("Comment moved — target updated", "Comentario reposicionado", "Метка перемещена"));
    };
    svg.onpointercancel = () => {
      activeDrag = null;
    };

    const ghost = ensureDragGhost();
    if (dragPill && ghost) {
      dragPill.onpointerdown = (e) => {
        if (e.button !== undefined && e.button !== 0 && e.pointerType === "mouse") return;
        e.preventDefault();
        const pointerId = e.pointerId;
        const startX = e.clientX;
        const startY = e.clientY;
        let moved = false;
        try { dragPill.setPointerCapture(pointerId); } catch (_) {}
        const blockScroll = (tev) => { if (tev.cancelable) tev.preventDefault(); };
        window.addEventListener("touchmove", blockScroll, { passive: false });

        function cleanup() {
          document.removeEventListener("pointermove", onMove);
          document.removeEventListener("pointerup", onUp);
          document.removeEventListener("pointercancel", onCancel);
          window.removeEventListener("touchmove", blockScroll);
          try { if (dragPill.hasPointerCapture && dragPill.hasPointerCapture(pointerId)) dragPill.releasePointerCapture(pointerId); } catch (_) {}
          ghost.classList.remove("active");
        }
        function onMove(ev) {
          if (ev.pointerId !== pointerId) return;
          if (!moved && Math.hypot(ev.clientX - startX, ev.clientY - startY) >= 6) {
            moved = true;
            ghost.classList.add("active");
            wrap.classList.add("drop-target");
          }
          if (moved) {
            ghost.style.left = ev.clientX + "px";
            ghost.style.top = ev.clientY + "px";
          }
        }
        function onCancel(ev) {
          if (ev.pointerId !== pointerId) return;
          cleanup();
          wrap.classList.toggle("drop-target", tapPlaceMode);
        }
        function onUp(ev) {
          if (ev.pointerId !== pointerId) return;
          cleanup();
          if (moved) {
            setTapPlace(false);
            const rect = svg.getBoundingClientRect();
            const margin = 16;
            const inside = ev.clientX >= rect.left - margin && ev.clientX <= rect.right + margin && ev.clientY >= rect.top - margin && ev.clientY <= rect.bottom + margin;
            if (inside) {
              addMarkAt(clientToSvg(ev.clientX, ev.clientY));
            } else {
              showToast(L("Drop ⊕ onto the drawing, or tap ⊕ then tap any spot", "Suelta ⊕ sobre el dibujo, o toca ⊕ y luego toca el dibujo", "Перетащите ⊕ на чертёж или нажмите ⊕, затем точку на плане"));
            }
          } else {
            const next = !tapPlaceMode;
            setTapPlace(next);
            if (next) {
              showToast(L("Now tap any spot on the drawing to place a note", "Ahora toca cualquier punto del plano para poner una nota", "Теперь коснитесь любой точки чертежа, чтобы поставить метку"));
            }
          }
        }
        document.addEventListener("pointermove", onMove);
        document.addEventListener("pointerup", onUp);
        document.addEventListener("pointercancel", onCancel);
      };
    }

    // Wire per-comment cards (input, dictation, individual Ask AI / Modify Plan, delete)
    document.querySelectorAll("[data-card-mark]").forEach(card => {
      card.onclick = (e) => {
        if (e.target.closest("button") || e.target.closest("input")) return;
        state.selectedMarkId = card.dataset.cardMark;
        renderDrawer();
      };
    });
    document.querySelectorAll("[data-input-mark]").forEach(inp => {
      inp.onfocus = () => { state.selectedMarkId = inp.dataset.inputMark; };
      inp.oninput = () => {
        const m = marks.find(x => x.id === inp.dataset.inputMark);
        if (m) m.comment = inp.value;
      };
      inp.onkeydown = (e) => {
        if (e.key === "Enter") {
          const m = marks.find(x => x.id === inp.dataset.inputMark);
          if (m) handleIndividualComment(sheetKey, m, "ask");
        }
      };
    });
    document.querySelectorAll("[data-del-mark]").forEach(btn => {
      btn.onclick = () => {
        const idx = marks.findIndex(x => x.id === btn.dataset.delMark);
        if (idx >= 0) marks.splice(idx, 1);
        state.selectedMarkId = marks.length ? marks[marks.length - 1].id : null;
        renderDrawer();
      };
    });
    // Wire smart Send (auto-steers Voice AI — modifies plan if edit intent, answers if question, and mirrors reply in the always-on Voice AI bar!)
    document.querySelectorAll("[data-send-steer]").forEach(btn => {
      btn.onclick = () => {
        const m = marks.find(x => x.id === btn.dataset.sendSteer);
        if (!m) return;
        const low = (m.comment || "").toLowerCase();
        const isEdit = /\b(move|set|change|make|raise|lower|update|offset|center|flex|rigid|sube|baja|cambia|mueve|pon)\b|\b\d{2}\s*(?:in|inch|\"|pulg)/i.test(low);
        handleIndividualComment(sheetKey, m, isEdit ? "modify" : "ask");
        state.voiceOpen = true;
        state.voiceReply = m.reply;
        renderVoiceStrip();
      };
    });
    document.querySelectorAll("[data-send-ask]").forEach(btn => {
      btn.onclick = () => {
        const m = marks.find(x => x.id === btn.dataset.sendAsk);
        if (m) {
          handleIndividualComment(sheetKey, m, "ask");
          state.voiceOpen = true;
          state.voiceReply = m.reply;
          renderVoiceStrip();
        }
      };
    });
    document.querySelectorAll("[data-send-modify]").forEach(btn => {
      btn.onclick = () => {
        const m = marks.find(x => x.id === btn.dataset.sendModify);
        if (m) {
          handleIndividualComment(sheetKey, m, "modify");
          state.voiceOpen = true;
          state.voiceReply = m.reply;
          renderVoiceStrip();
        }
      };
    });
    document.querySelectorAll("[data-dictate-mark]").forEach(btn => {
      btn.onclick = () => {
        const m = marks.find(x => x.id === btn.dataset.dictateMark);
        if (!m) return;
        const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (!SR) {
          showToast(L("Browser speech mic unavailable in this preview frame", "El micrófono del navegador no está disponible en esta vista previa", "Голосовой ввод недоступен в этом окне браузера"));
          return;
        }
        if (activeRecog) { try { activeRecog.stop(); } catch (e) {} activeRecog = null; }
        const recog = new SR();
        recog.lang = state.lang === "ru" ? "ru-RU" : (state.lang === "es" ? "es-MX" : "en-US");
        recog.interimResults = false;
        dictatingMarkId = m.id;
        activeRecog = recog;
        renderDrawer();
        recog.onresult = (ev) => {
          const spoken = ev.results && ev.results[0] && ev.results[0][0] ? ev.results[0][0].transcript : "";
          if (spoken) m.comment = (m.comment ? (m.comment + " ") : "") + spoken;
        };
        recog.onend = () => { dictatingMarkId = null; activeRecog = null; renderDrawer(); };
        recog.onerror = () => { dictatingMarkId = null; activeRecog = null; renderDrawer(); };
        recog.start();
      };
    });
  }

  /* ================= DOCKED LIVE VOICE STRIP ================= */
  function openVoiceStripWithAnswer(zone, userNote) {
    state.voiceOpen = true;
    const es = state.lang === "es";
    if (zone) {
      const lineB = fmtFrac(state.hoodAff + (KS4.line_b != null ? KS4.line_b : 9.5625));
      state.voiceReply = es
        ? `Viendo tu marca en "${zone}"${userNote ? ` ("${userNote}")` : ""}: campana a ${state.hoodAff}" AFF (Línea B ${lineB}", 2 tornillos a 9-27/32"). Caja 1-gang 15A a 83"–86" AFF justo arriba de la campana dentro de la cubierta de 8-5/8".`
        : `Looking at your mark on "${zone}"${userNote ? ` ("${userNote}")` : ""}: hood bottom is ${state.hoodAff}" AFF (Line B ${lineB}", 2 screws spaced 9-27/32"). 1-gang 15A hardwire box sits at 83"–86" AFF right above the canopy, hidden inside the 8-5/8" casing.`;
    }
    renderVoiceStrip();
  }

  function renderVoiceStrip() {
    const strip = document.getElementById("voiceStrip");
    if (!strip) return;
    strip.classList.toggle("open", state.voiceOpen);
    if (!state.voiceOpen) return;
    const es = state.lang === "es";
    document.getElementById("voicePulse").classList.toggle("muted", state.voiceMuted);
    document.getElementById("voiceStatusLabel").textContent = state.voiceMuted
      ? (es ? "Voz silenciada · Plano sincronizado" : "Mic muted · Room + open plan synced")
      : (es ? "Voz en vivo · Viendo cuarto + plano abierto" : "Live Voice · Seeing room + open plan");
    document.getElementById("voiceMuteBtn").textContent = state.voiceMuted ? (es ? "Activar" : "Unmute") : (es ? "Silenciar" : "Mute");
    document.getElementById("voiceEndBtn").textContent = es ? "Terminar" : "End";
    document.getElementById("voiceReplyBox").textContent = state.voiceReply || (es
      ? "Escuchando — prueba un comando abajo o arrastra ⊕ a cualquier parte del plano."
      : "Listening — tap a live voice command below or drag ⊕ onto any spot on the plan.");

    const sk = currentSheetKey();
    const marks = sk ? (state.marksBySheet[sk] || []) : [];
    const activeMark = marks.find(m => m.id === state.selectedMarkId) || marks[0];
    const cmds = [
      { id: "mark", label: activeMark ? (es ? "Explícame la marca" : "Explain selected mark") : (es ? "¿Dónde va la caja 15A?" : "Where does 15A box go?") },
      { id: "hood70", label: es ? "Sube campana a 70\"" : "Move hood to 70\"" },
      { id: "sheets", label: es ? "Ver Respaldos y Montaje" : "Open Wood Blocking & Mounting" },
      { id: "jbox", label: es ? "Ver Ducto y Caja 15A" : "Open Vent Duct & 15A Wiring" }
    ];
    const row = document.getElementById("voiceQuickCmds");
    row.innerHTML = cmds.map(c => `<button class="ai-chip" data-vcmd="${c.id}" type="button">${c.label}</button>`).join("");
    row.querySelectorAll("[data-vcmd]").forEach(btn => {
      btn.onclick = () => {
        const id = btn.dataset.vcmd;
        if (id === "mark") {
          const z = activeMark ? detectZone(sk, activeMark.x, activeMark.y) : "1-Gang 15A Hardwire Box";
          openVoiceStripWithAnswer(z, activeMark ? activeMark.comment : "");
        } else if (id === "hood70") {
          state.hoodAff = 70;
          openPlan("ks4-live");
          state.voiceReply = es
            ? "Listo — campana a 70\" del piso (34\" sobre estufa Viking · tornillos a 79-9/16\" · CUMPLE 30\"–36\")."
            : "Done — hood bottom moved to 70\" off floor (34\" above Viking range · hanging screws at 79-9/16\" · PASS 30\"–36\").";
          renderAll();
        } else if (id === "sheets") {
          openPlan("hood-s1");
          state.voiceReply = es
            ? "Abrí Respaldos y Montaje: solo necesitas un 2×10 abajo (73\"–82-1/4\") para los 2 tornillos a 9-27/32\" y un 2×6 arriba (116\"–121-1/2\") para el soporte de 8-5/8\"."
            : "Opened Wood Blocking & Mounting: you only need one compact 2×10 below (73\"–82-1/4\") for the two 9-27/32\" Line B screws and one 2×6 at the ceiling (116\"–121-1/2\") for the 8-5/8\" bracket.";
          renderAll();
        } else if (id === "jbox") {
          openPlan("hood-s2");
          state.jboxMode = "oem1gang";
          state.voiceReply = es
            ? "Abrí Ducto y Cableado 15A: la cubierta mide 8-5/8\" × 7-1/2\" y el tubo de 6\" va al centro. Usa caja 1-gang (2\"×3\") a 83\"–86\" AFF justo arriba de la campana, a ±2-1/4\" del centro."
            : "Opened Vent Duct & 15A Wiring: casing is 8-5/8\" W × 7-1/2\" D with the 6\" vent centered. Set a flush 1-gang (2\"×3\") box at 83\"–86\" AFF right above the canopy, ±2-1/4\" from C/L on the hood's knockout side.";
          renderAll();
        }
      };
    });
  }

  function manualLinksBarHtml() {
    return `
      <div class="manual-links">
        <a class="manual-link" href="https://drive.google.com/file/d/1QH6N_nnFVBHvfaEZiU0ZP1pyJDXAeNz3/view" target="_blank" rel="noopener">↗ ${L("Zephyr Savona Manual (PDF)", "Manual Zephyr Savona (PDF)", "Паспорт Zephyr Savona (PDF)")}</a>
        <a class="manual-link" href="https://drive.google.com/file/d/1D2YflscPC7hJGxr-AptP887Gci1LZLKO/view" target="_blank" rel="noopener">↗ ${L("Zephyr Spec Sheet", "Ficha Zephyr", "Спецификация Zephyr")}</a>
        <a class="manual-link" href="https://www.manualslib.com/p/897490/Viking-Professional-Custom-Vgcc5304bss.html" target="_blank" rel="noopener">↗ ${L("Viking VGCC5304BSS Manual", "Manual Estufa Viking", "Паспорт плиты Viking VGCC5304BSS")}</a>
        <button class="manual-link" data-jump-sheet="zephyr-oem" type="button" style="cursor:pointer">${L("Open Zephyr Summary", "Ver resumen Zephyr", "Сводка Zephyr")}</button>
        <button class="manual-link" data-jump-sheet="viking-oem" type="button" style="cursor:pointer">${L("Open Viking Summary", "Ver resumen Viking", "Сводка Viking")}</button>
      </div>
    `;
  }

  function topDragBarHtml() {
    return "";
  }

  // U4_PRODUCT_LOOKUP_URL declared at top of IIFE (supports ?lookup_api= override)

  /* P4 S3: declared fact bindings for the printed K-S4 guide (view adapter, not a source of truth).
     Every printed measurement and conclusion comes from one accepted plan input revision
     (content/data/kitchen-west-ks4-plan-data.json or the backend copy). Independent facts stay independent:
     equal numbers (30" range opening, 30" clearance minimum) are separate fields. A null value is printed
     "measure on site" and its conclusions print unresolved; nothing falls back silently to a built-in number. */
  const KS4_FACT_DECL = [
    { id: "wall_w",     path: ["dimensions", "wall_width_in"],             base: 66.25 },
    { id: "ceil_h",     path: ["dimensions", "ceiling_height_in"],         base: 121.5 },
    { id: "counter_h",  path: ["dimensions", "counter_height_in"],         base: 36 },
    { id: "floor_t",    path: ["dimensions", "floor_buildup_t_in"],        base: 0.75 },
    { id: "hood_aff",   path: ["dimensions", "hood_bottom_aff_in"],        base: 66.9375 },
    { id: "left_cab",   path: ["dimensions", "left_base_cab_in"],          base: 18 },
    { id: "range_open", path: ["dimensions", "range_opening_in"],          base: 30 },
    { id: "right_cab",  path: ["dimensions", "right_base_cab_in"],         base: 18 },
    { id: "low_min",    path: ["dimensions", "lower_blocking_min_aff_in"], base: 68 },
    { id: "low_max",    path: ["dimensions", "lower_blocking_max_aff_in"], base: 86 },
    { id: "up_min",     path: ["dimensions", "upper_blocking_min_aff_in"], base: 104 },
    { id: "left_chase", path: ["dimensions", "left_chase_width_in"],       base: null },
    { id: "clr_min",    path: ["appliances", "range", "clearance_min_in"], base: 30, plain: true },
    { id: "clr_max",    path: ["appliances", "range", "clearance_max_in"], base: 36, plain: true },
    { id: "hood_w",     path: ["appliances", "hood", "width_in"],          base: 29.875, plain: true },
    { id: "chim_w",     path: ["appliances", "hood", "chimney_width_in"],  base: 8.625, plain: true },
    { id: "chim_d",     path: ["appliances", "hood", "chimney_depth_in"],  base: 7.5, plain: true },
    { id: "duct_d",     path: ["appliances", "hood", "duct_diameter_in"],  base: 6, plain: true },
    { id: "line_b",     path: ["appliances", "hood", "line_b_offset_above_a_in"], base: 9.5625, plain: true },
    { id: "box_min",    path: ["appliances", "hood", "electrical_box", "aff_min_in"], base: 83, plain: true },
    { id: "box_max",    path: ["appliances", "hood", "electrical_box", "aff_max_in"], base: 86, plain: true },
    { id: "hood_model",  path: ["appliances", "hood", "model"],  base: "Zephyr Savona ZSA-E30AS", plain: true, text: true },
    { id: "range_model", path: ["appliances", "range", "model"], base: "Viking VGCC5304BSS", plain: true, text: true }
  ];
  /* The hood bracket, chimney, duct and box drawings (sheets 2–3) and the Viking gas/outlet limits (sheet 4) were
     drawn for these models and manual values. Any other model or value is "not reconciled": nothing here
     re-derives those drawings. */
  const KS4_MODEL_BASIS = { hood_model: "Zephyr Savona ZSA-E30AS", chim_w: 8.625, chim_d: 7.5, duct_d: 6, line_b: 9.5625, range_model: "Viking VGCC5304BSS" };
  const KS4 = {};
  const KS4_STATUS = {};
  KS4_FACT_DECL.forEach((d) => { KS4[d.id] = d.base; });
  KS4_STATUS.wall_w = "VERIFY_ON_SITE"; KS4_STATUS.ceil_h = "VERIFY_ON_SITE"; KS4_STATUS.floor_t = "MEASURE_ON_SITE"; KS4_STATUS.left_chase = "MEASURE_ON_SITE";
  const ks4Input = { rev: "", source: "embedded", holds: [], applied: false, staleReason: "", ventRoute: null };

  function ks4FactOf(data, d) {
    let cur = data;
    for (let i = 0; i < d.path.length; i++) {
      if (!cur || typeof cur !== "object" || !(d.path[i] in cur)) return { missing: true };
      cur = cur[d.path[i]];
    }
    let status = "";
    if (!d.plain) {
      if (!cur || typeof cur !== "object" || !("value" in cur)) return { missing: true };
      status = String(cur.verified || "");
      cur = cur.value;
    }
    if (cur === null) return { value: null, status: status };
    if (d.text) return typeof cur === "string" && cur.trim() ? { value: cur.trim(), status: status } : { missing: true };
    const n = Number(cur);
    return (typeof cur === "number" || (typeof cur === "string" && cur.trim() !== "")) && Number.isFinite(n) ? { value: n, status: status } : { missing: true };
  }

  /* Validate the whole input first; apply every fact together or none. A rejected input leaves the last
     accepted revision on screen and tells the shared nav, which keeps its accepted stamp. */
  function applyKs4FactInput(data, meta) {
    const problems = [];
    if (!data || data.wall_id !== "K-S4" || !data.dimensions || typeof data.dimensions !== "object") problems.push("not the K-S4 kitchen west wall plan input");
    const next = {}, nextStatus = {};
    if (!problems.length) {
      KS4_FACT_DECL.forEach((d) => {
        const r = ks4FactOf(data, d);
        if (r.missing) problems.push(d.path.join(".") + (d.plain ? "" : ".value") + " missing or not " + (d.text ? "a name" : "a number"));
        else { next[d.id] = r.value; nextStatus[d.id] = r.status; }
      });
    }
    if (!problems.length && !Array.isArray(data.active_holds)) problems.push("active_holds missing or not a list");
    if (problems.length) {
      ks4Input.staleReason = problems.join("; ");
      if (window.U4PlanNav && typeof window.U4PlanNav.rejectPlanData === "function") window.U4PlanNav.rejectPlanData(ks4Input.staleReason);
      return false;
    }
    KS4_FACT_DECL.forEach((d) => { KS4[d.id] = next[d.id]; KS4_STATUS[d.id] = nextStatus[d.id]; });
    ks4Input.holds = data.active_holds.map((h, i) => (typeof h === "string"
      ? { id: "hold-" + (i + 1), en: h, es: h }
      : { id: String((h && h.id) || "hold-" + (i + 1)), en: String((h && h.en) || ""), es: String((h && (h.es || h.en)) || "") }));
    /* unit4-d34.4: the selected hood vent route is a fact of the plan data (appliances.hood.vent_route); Step 3 shows it as stated */
    const vr = data.appliances && data.appliances.hood && data.appliances.hood.vent_route;
    ks4Input.ventRoute = (vr && typeof vr === "object" && typeof vr.en === "string")
      ? { selected: String(vr.selected || ""), status: String(vr.status || ""), en: vr.en, es: String(vr.es || vr.en) } : null;
    ks4Input.rev = String((meta && meta.baseRev) || data.base_rev || data.revision || "");
    ks4Input.source = (meta && meta.source) || "local";
    ks4Input.applied = true;
    ks4Input.staleReason = "";
    /* drawing state follows the accepted facts; an unknown size is drawn at its nominal value and marked */
    state.wallWidthIn = KS4.wall_w != null ? KS4.wall_w : 66.25;
    state.ceilingHeightIn = KS4.ceil_h != null ? KS4.ceil_h : 121.5;
    state.counterHeightIn = KS4.counter_h != null ? KS4.counter_h : 36;
    state.leftCabIn = KS4.left_cab != null ? KS4.left_cab : 18;
    state.rangeOpenIn = KS4.range_open != null ? KS4.range_open : 30;
    state.rightCabIn = KS4.right_cab != null ? KS4.right_cab : 18;
    state.hoodAff = KS4.hood_aff != null ? Math.round(KS4.hood_aff * 16) / 16 : 66.9375;   /* a dragged what-if never outlives a new revision */
    state.hoodWidthIn = KS4.hood_w == null ? 30 : (Math.abs(KS4.hood_w - 29.875) < 0.2 ? 30 : Math.round(KS4.hood_w * 16) / 16);   /* 29-7/8" body = 30" nominal model */
    if (KS4.floor_t != null) state.floorT = KS4.floor_t;
    state.floorUndecided = KS4.floor_t == null || /MEASURE|TO_MEASURE|UNVERIFIED/.test(KS4_STATUS.floor_t || "");
    return true;
  }

  function ks4Near(a, b) { return a != null && b != null && Math.abs(a - b) < 1 / 32; }
  function ks4HoodWhatIf() { return KS4.hood_aff != null && Math.abs(state.hoodAff - Math.round(KS4.hood_aff * 16) / 16) > 1 / 64; }
  /* The printed conclusions, from the accepted facts only (a dragged hood height is a labelled what-if). */
  function ks4Derived() {
    const f = KS4;
    const d = {};
    const run = [f.left_cab, f.range_open, f.right_cab];
    if (f.wall_w == null || run.some((v) => v == null)) d.run = { state: "unresolved", value: null };
    else {
      const scribe = +(f.wall_w - (run[0] + run[1] + run[2])).toFixed(4);
      d.run = { state: scribe >= 0 ? "fits" : "over", value: scribe };
    }
    const whatIf = ks4HoodWhatIf();
    const hood = whatIf ? state.hoodAff : f.hood_aff;
    if (hood == null || f.counter_h == null || f.clr_min == null || f.clr_max == null) d.clear = { state: "unresolved", value: null, whatIf: whatIf };
    else {
      const c = +(hood - f.counter_h).toFixed(4);
      d.clear = { state: c < f.clr_min ? "low" : (c > f.clr_max ? "high" : "pass"), value: c, whatIf: whatIf };
    }
    const lineB = hood == null || f.line_b == null ? null : hood + f.line_b;
    if (lineB == null || f.low_min == null || f.low_max == null) d.low = { state: "unresolved", bot: null, top: null };
    else {
      const bot = Math.max(70, Math.round((lineB - 4.5) * 4) / 4), top = bot + 9.25;
      d.low = { state: bot >= f.low_min && top <= f.low_max ? "within" : "outside", bot: bot, top: top };
    }
    if (f.ceil_h == null || f.up_min == null) d.up = { state: "unresolved" };
    else d.up = { state: f.ceil_h - 5.5 >= f.up_min ? "within" : "outside" };
    if (hood == null || f.box_min == null || f.box_max == null) d.box = { state: "unresolved" };
    else {
      const lo = Math.max(f.box_min, Math.ceil(hood + 10.75 + 3));
      d.box = { state: lo + 3 <= f.box_max ? "within" : "outside", lo: lo, hi: lo + 3 };
    }
    d.hoodModel = (f.hood_model === KS4_MODEL_BASIS.hood_model && ["chim_w", "chim_d", "duct_d", "line_b"].every((k) => ks4Near(f[k], KS4_MODEL_BASIS[k]))) ? "reconciled" : "not-reconciled";
    d.rangeModel = f.range_model === KS4_MODEL_BASIS.range_model ? "reconciled" : "not-reconciled";
    if (f.wall_w == null || f.ceil_h == null || f.counter_h == null) d.area = { state: "unresolved", value: null };
    else d.area = { state: "known", value: +(f.wall_w * (f.ceil_h - f.counter_h) / 144).toFixed(1) };
    return d;
  }

  function ks4Esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function ks4Fmt(v) { return v == null ? L("measure on site", "medir en obra", "измерить на месте") : fmtFrac(v) + '"'; }
  /* KV: HTML slot, KS: SVG slot, KP: plain text for attributes. */
  function KV(id) { return '<span class="u4h-fact" data-u4-fact="' + id + '"' + (KS4[id] == null ? ' data-u4-unresolved="1"' : "") + ">" + ks4Esc(ks4Fmt(KS4[id])) + "</span>"; }
  function KS(id) { return '<tspan data-u4-fact="' + id + '"' + (KS4[id] == null ? ' data-u4-unresolved="1"' : "") + ">" + ks4Esc(ks4Fmt(KS4[id])) + "</tspan>"; }
  function KP(id) { return ks4Fmt(KS4[id]); }
  function ks4DerivedSpan(id, st, txt, svg, value) {
    const tag = svg ? "tspan" : "span";
    return "<" + tag + ' data-u4-derived="' + id + '" data-u4-state="' + st + '"' + (value != null ? ' data-u4-value="' + ks4Esc(value) + '"' : "") + ">" + ks4Esc(txt) + "</" + tag + ">";
  }
  function ks4StatusTxt(id) {
    const s = KS4_STATUS[id] || "";
    if (/MEASURE|TO_MEASURE|UNVERIFIED/.test(s)) return " " + L("(provisional, measure on site)", "(provisional, medir en obra)", "(предварительно, замерить)");
    if (/VERIFY/.test(s)) return " " + L("(verify on site)", "(verificar en obra)", "(проверить на месте)");
    return "";
  }
  function ks4ClearTxt(dv) {
    if (dv.clear.state === "unresolved") return L("Hood clearance unresolved: hood height or counter to confirm", "Altura de campana sin resolver: confirmar campana o cubierta", "Зазор вытяжки не определён");
    const c = fmtFrac(dv.clear.value) + '"';
    const rng = fmtFrac(KS4.clr_min) + '"–' + fmtFrac(KS4.clr_max) + '"';
    const wi = dv.clear.whatIf ? L(" (what-if, not the plan data)", " (prueba, no son datos del plano)", " (пример, не данные плана)") : "";
    if (dv.clear.state === "pass") return L("PASS · " + c + " above range (Viking " + rng + " OK)", "CUMPLE · " + c + " sobre la estufa (Viking " + rng + ")", "НОРМА · " + c + " над плитой (Viking " + rng + ")") + wi;
    return (dv.clear.state === "low" ? L("TOO LOW · ", "MUY BAJA · ", "СЛИШКОМ НИЗКО · ") : L("TOO HIGH · ", "MUY ALTA · ", "СЛИШКОМ ВЫСОКО · ")) + c + L(" above range (Viking " + rng + ")", " sobre la estufa (Viking " + rng + ")", " над плитой (Viking " + rng + ")") + wi;
  }
  function ks4RunTxt(dv) {
    if (dv.run.state === "unresolved") return L("Run vs wall unresolved: measure on site", "Tramo vs muro sin resolver: medir en obra", "Ряд vs стена не определён");
    if (dv.run.state === "fits") return L("Run fits the wall · " + fmtFrac(dv.run.value) + '" scribe', "El tramo cabe · ajuste " + fmtFrac(dv.run.value) + '"', "Ряд помещается · подгонка " + fmtFrac(dv.run.value) + '"');
    return L("Run is " + fmtFrac(-dv.run.value) + '" longer than the wall: re-plan before ordering', "El tramo excede el muro " + fmtFrac(-dv.run.value) + '": replanear antes de pedir', "Ряд длиннее стены на " + fmtFrac(-dv.run.value) + '": пересчитать до заказа');
  }
  function ks4ModelNote(dv) {
    const out = [];
    if (dv.hoodModel !== "reconciled") out.push(L("Hood bracket, chimney, duct and box sheets are drawn for the Zephyr ZSA-E30AS (8-5/8\" × 7-1/2\" chimney, 6\" duct, Line B +9-9/16\"); the plan data now names " + (KS4.hood_model || "?") + ": not reconciled, re-derive before rough-in.", "Las hojas de soporte, chimenea, ducto y caja son para la Zephyr ZSA-E30AS; los datos ahora indican " + (KS4.hood_model || "?") + ": sin conciliar, recalcular antes del rough-in.", "Листы кронштейна, кожуха и короба рассчитаны на Zephyr ZSA-E30AS; в данных теперь " + (KS4.hood_model || "?") + ": не согласовано."));
    if (dv.rangeModel !== "reconciled") out.push(L("Gas and outlet limits are from the Viking VGCC5304BSS manual; the plan data now names " + (KS4.range_model || "?") + ": not reconciled.", "Los límites de gas y contacto son del manual Viking VGCC5304BSS; los datos indican " + (KS4.range_model || "?") + ": sin conciliar.", "Пределы газа и розетки взяты из инструкции Viking VGCC5304BSS; в данных " + (KS4.range_model || "?") + ": не согласовано."));
    return out;
  }

  /* Recorded only after the printed guide has rendered this input (P4 S2/S3 acceptance). */
  function recordKs4GuideAcceptance() {
    if (!ks4Input.applied) return;
    const vals = JSON.stringify(KS4_FACT_DECL.map((d) => KS4[d.id]));
    const prev = (window.U4AcceptedInput || []).filter((a) => a.component === "printed-guide").pop();
    if (prev && prev.base_rev === ks4Input.rev && prev.source === ks4Input.source && JSON.stringify(prev.bound_facts.map((b) => b.value)) === vals) return;
    window.U4AcceptedInput = (window.U4AcceptedInput || []).concat([{
      file: ks4Input.source === "local" ? "kitchen-west-ks4-plan-data.json" : null,
      source: ks4Input.source,
      base_rev: ks4Input.rev,
      component: "printed-guide",
      bound_facts: KS4_FACT_DECL.map((d) => ({ id: d.id, path: d.path.join("."), value: KS4[d.id] })),
      bound_holds: ks4Input.holds.map((h) => h.id)
    }]);
  }

  /* A link is a Todoist card only when its destination is a todoist.com task link and its label is that task's ID. */
  function ks4IsTodoistCardLink(label, url) {
    let u;
    try { u = new URL(url); } catch (e) { return false; }
    if (!/(^|\.)todoist\.com$/i.test(u.hostname)) return false;
    const seg = u.pathname.split("/").filter(Boolean);
    const id = (seg.length >= 2 && seg[seg.length - 2] === "task") ? seg[seg.length - 1].split("-").pop()
      : (/\/showTask$/i.test(u.pathname) ? (u.searchParams.get("id") || "") : "");
    return !!id && label === id;
  }

  /* Hold text is authored Markdown. Show it as words with real links: a Todoist task link labelled with its own task ID
     reads "Todoist card" (the hold's own sentence says what it is for); every other label stays as authored; ** and
     backticks are formatting. The governing hold text itself is not changed. */
  function ks4HoldHtml(text) {
    const LINK = /\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g;
    const fmt = (seg) => ks4Esc(seg).replace(/\*\*(.+?)\*\*/g, (_, t) => "<strong>" + t + "</strong>").replace(/`([^`]+)`/g, (_, t) => t);
    let out = "", last = 0, m;
    while ((m = LINK.exec(text))) {
      out += fmt(text.slice(last, m.index));
      const label = m[1].replace(/`/g, "").trim();
      const isId = ks4IsTodoistCardLink(label, m[2]);
      out += '<a href="' + ks4Esc(m[2]) + '" data-u4-ref="' + ks4Esc(label) + '">' + (isId ? L("Todoist card", "tarjeta de Todoist", "карточка Todoist") : fmt(label)) + "</a>";
      last = LINK.lastIndex;
    }
    return out + fmt(text.slice(last));
  }

  function ks4FactStripHtml() {
    const dv = ks4Derived();
    const holds = ks4Input.holds.map((h) => '<div class="u4h-fact-hold" data-u4-hold="' + ks4Esc(h.id) + '"><strong>' + L("Active hold", "Candado activo", "Активная пауза") + ":</strong> " + ks4HoldHtml(state.lang === "es" ? h.es : h.en) + "</div>").join("");
    const stale = ks4Input.staleReason
      ? '<div class="u4h-fact-stale" data-u4-stale="1"><strong>' + L("Not refreshed", "No actualizado", "Не обновлено") + ":</strong> " + ks4Esc(ks4Input.staleReason) + " · " + L("showing", "mostrando", "показано") + " " + ks4Esc(ks4Input.rev || L("built-in values", "valores integrados", "встроенные значения")) + "</div>"
      : "";
    const models = ks4ModelNote(dv).map((t) => '<div class="u4h-fact-stale">' + ks4Esc(t) + "</div>").join("");
    const st = (id) => ks4Esc(ks4StatusTxt(id));
    return '<div class="u4h-fact-strip" data-u4-facts="kitchen-west-ks4">' +
      "<div><strong>" + L("Plan data", "Datos del plano", "Данные плана") + ':</strong> <span data-u4-fact="rev">' + ks4Esc(ks4Input.rev || L("built-in values (no plan data loaded)", "valores integrados (sin datos del plano)", "встроенные значения")) + "</span>" +
      " · " + L("Wall", "Muro", "Стена") + ": " + KV("wall_w") + st("wall_w") +
      " · " + L("Ceiling", "Techo", "Потолок") + ": " + KV("ceil_h") + st("ceil_h") +
      " · " + L("Counter", "Cubierta", "Столешница") + ": " + KV("counter_h") +
      " · " + L("Floor buildup t", "Espesor de piso t", "Толщина пола t") + ": " + KV("floor_t") + st("floor_t") +
      " · " + L("Run", "Tramo", "Ряд") + ": " + KV("left_cab") + " + " + KV("range_open") + " + " + KV("right_cab") +
      " · " + L("Hood bottom", "Fondo de campana", "Низ вытяжки") + ": " + KV("hood_aff") + " AFF" +
      " · " + L("Lower blocking band", "Banda de refuerzo inferior", "Нижняя зона закладных") + ": " + KV("low_min") + "–" + KV("low_max") + " AFF" +
      " · " + L("Upper blocking from", "Refuerzo superior desde", "Верхняя закладная от") + " " + KV("up_min") + " AFF" +
      " · " + L("Left chase", "Ducto izquierdo", "Левый короб") + ": " + KV("left_chase") +
      " · " + L("Range clearance", "Distancia a estufa", "Зазор над плитой") + ": " + KV("clr_min") + "–" + KV("clr_max") +
      " · " + L("Hood box", "Caja de campana", "Коробка вытяжки") + ": " + KV("box_min") + "–" + KV("box_max") + " AFF." +
      " " + ks4DerivedSpan("run_fit", dv.run.state, ks4RunTxt(dv), false, dv.run.value) + ".</div>" +
      (/MEASURE|TO_MEASURE|UNVERIFIED/.test(KS4_STATUS.floor_t || "") || KS4.floor_t == null
        ? '<div class="u4h-fact-stale">' + ks4Esc(L("Every subfloor figure on this sheet adds the provisional floor buildup t; re-check those marks once t is measured.", "Cada cota sobre subpiso suma el espesor provisional t; revisarlas cuando se mida t.", "Все отметки от чернового пола включают предварительную толщину t; перепроверить после замера t.")) + "</div>"
        : "") +
      models + holds + stale + "</div>";
  }
  /* After each render: the fact strip fills its own "Plan measurements" panel, once per page, beside the hold
     bar (which keeps only the hold). The printed sheets still carry it on every sheet (generate_static_plan_pdfs). */
  function ks4FactSummaryHtml() {
    const n = ks4Input.holds.length;
    const flags = (ks4Input.staleReason ? " · " + L("Not refreshed", "No actualizado", "Не обновлено") : "") +
      (ks4ModelNote(ks4Derived()).length ? " · " + L("models not reconciled", "modelos sin conciliar", "модели не согласованы") : "");
    return "<summary>" + (n
      ? L("Plan measurements and active holds (" + n + ")", "Medidas del plano y candados activos (" + n + ")", "Размеры плана и активные паузы (" + n + ")")
      : L("Plan measurements", "Medidas del plano", "Размеры плана")) +
      ks4Esc(flags) + "</summary>";
  }
  function injectKs4FactStrip() {
    const panel = document.getElementById("u4PlanFacts");
    if (!panel) return;
    panel.innerHTML = ks4FactSummaryHtml() + '<div class="u4-plan-facts-body">' + ks4FactStripHtml() + "</div>";
  }

  function effectiveFloorT() {
    /* an accepted zero stays zero; only a missing value falls back to the nominal 3/4" (marked provisional elsewhere) */
    if (state.floorInstalled) return 0;
    const t = Number(state.floorT);
    return state.floorT === null || state.floorT === undefined || state.floorT === "" || !Number.isFinite(t) ? 0.75 : t;
  }

  function foldBoxHtml(key, cls, titleHtml, bodyHtml) {
    const isOpen = !!state.foldOpen[key];
    return `
      <div class="u4-fold ${cls || ""}">
        <button class="u4-fold-btn" data-fold-key="${key}" type="button" aria-expanded="${isOpen}">
          <span>${titleHtml}</span>
          <span class="u4-fold-chev">${isOpen ? "▴" : "▾"}</span>
        </button>
        ${isOpen ? `<div class="u4-fold-body">${bodyHtml}</div>` : ""}
      </div>
    `;
  }

  function wireFoldBoxes() {
    document.querySelectorAll("[data-fold-key]").forEach(btn => {
      btn.onclick = () => {
        const k = btn.dataset.foldKey;
        state.foldOpen[k] = !state.foldOpen[k];
        renderDrawer();
      };
    });
  }

  function floorStatusControlHtml() {
    const tVal = effectiveFloorT();
    return `
      <div class="slider-row" style="flex-wrap:wrap">
        <span>${L("Is the finished floor down yet?", "¿El piso terminado ya está puesto?", "Чистовой пол уже уложен?")}</span>
        <div style="display:flex;gap:5px;flex-wrap:wrap">
          <button class="intent-btn ${!state.floorInstalled ? "active" : ""}" data-floor-inst="bare" type="button">${L("No — bare subfloor (current)", "No — subpiso crudo (actual)", "Нет — черновой пол (сейчас)")}</button>
          <button class="intent-btn ${state.floorInstalled ? "active" : ""}" data-floor-inst="done" type="button">${L("Yes — finished floor down", "Sí — piso terminado puesto", "Да — чистовой пол уложен")}</button>
        </div>
      </div>
      ${!state.floorInstalled ? `
        <div class="slider-row" style="flex-wrap:wrap">
          <span>${L("Future flooring allowance:", "Grosor futuro del piso:", "Припуск на будущий чистовой пол (+t):")}</span>
          <div style="display:flex;gap:4px;flex-wrap:wrap">
            <button class="intent-btn ${state.floorUndecided ? "active" : ""}" data-floor-t="undecided" type="button">${L('Not picked yet (~3/4" safe)', 'Sin elegir aún (~3/4" seguro)', 'Ещё не выбран (~3/4" с запасом)')}</button>
            <button class="intent-btn ${!state.floorUndecided && state.floorT === 0.5 ? "active" : ""}" data-floor-t="0.5" type="button">${L('1/2" LVP', '1/2" LVP', '1/2" кварцвинил')}</button>
            <button class="intent-btn ${!state.floorUndecided && state.floorT === 0.75 ? "active" : ""}" data-floor-t="0.75" type="button">${L('3/4" wood', '3/4" madera', '3/4" дерево')}</button>
            <button class="intent-btn ${!state.floorUndecided && state.floorT === 1.0 ? "active" : ""}" data-floor-t="1" type="button">${L('1" tile', '1" azulejo', '1" плитка')}</button>
          </div>
        </div>
        <div class="floor-note">
          ${L(
            `<strong>When the floor isn't finished yet:</strong> measure straight up from <b>bare subfloor</b> adding <b>+${fmtFrac(tVal)}"</b> for future flooring. Both the 2×10 block (9-1/4" tall) and the low stove utility band (4-3/8" tall) stay forgiving even if final flooring shifts ±1/2" later.`,
            `<strong>Si el piso aún no está puesto:</strong> mide desde el <b>subpiso crudo</b> sumando <b>+${fmtFrac(tVal)}"</b> para el piso futuro. El bloque 2×10 mide 9-1/4" de alto y la zona de gas mide 4-3/8", así que ambos toleran sin problema si el piso cambia ±1/2" después.`,
            `<strong>Пока чистовой пол не уложен:</strong> отмеряйте вверх от <b>чернового пола</b>, прибавляя <b>+${fmtFrac(tVal)}"</b> на толщину покрытия. Закладная 2×10 (высота 9-1/4") и нижняя зона газа (4-3/8") имеют запас даже при смещении пола на ±1/2".`
          )}
        </div>
      ` : `
        <div class="floor-note">
          ${L(
            "<strong>Finished floor is already installed:</strong> measure straight off the floor you're standing on (no extra thickness added).",
            "<strong>Piso terminado ya puesto:</strong> mide directo desde el piso donde estás parado (sin sumar extra).",
            "<strong>Чистовой пол уже уложен:</strong> отмеряйте прямо от готового пола (без добавления толщины +t)."
          )}
        </div>
      `}
    `;
  }

  function wireFloorStatusControls() {
    document.querySelectorAll("[data-floor-inst]").forEach(b => {
      b.onclick = () => {
        state.floorInstalled = (b.dataset.floorInst === "done");
        renderDrawer();
      };
    });
    document.querySelectorAll("[data-floor-t]").forEach(b => {
      b.onclick = () => {
        if (b.dataset.floorT === "undecided") {
          state.floorUndecided = true;
          state.floorT = 0.75;
        } else {
          state.floorUndecided = false;
          state.floorT = Number(b.dataset.floorT);
        }
        renderDrawer();
      };
    });
  }

  function equipStripHtml(stepId) {
    const clEq = fmtFrac((Number(state.leftCabIn) || 18) + (Number(state.rangeOpenIn) || 30) / 2);
    const EQUIP = {
      "ks4-live": [
        { ico: "📏", en: "Tape & Laser", es: "Cinta y Láser", ru: "Рулетка и лазер", subEn: `${clEq}" centerline`, subEs: `Centro a ${clEq}"`, subRu: `Ось на ${clEq}"` },
        { ico: "📐", en: "4-ft Level", es: "Nivel 4 pies", ru: "Уровень 4 фута", subEn: "Check wall flat", subEs: "Revisar plano", subRu: "Проверка плоскости" },
        { ico: "✏️", en: "Carpenter Pencil", es: "Lápiz obra", ru: "Карандаш плотника", subEn: "Mark studs", subEs: "Marcar postes", subRu: "Разметка стоек" },
        { ico: "📸", en: "Phone Camera", es: "Cámara cel", ru: "Камера телефона", subEn: "Tape-in-frame", subEs: "Foto con cinta", subRu: "Фото с рулеткой" }
      ],
      "hood-s1": [
        { ico: "🪚", en: "Circular / Miter Saw", es: "Sierra corte", ru: "Торцовка / циркулярка", subEn: "Cut 2×10 & 2×6", subEs: "Cortar 2×10/2×6", subRu: "Рез доски 2×10 и 2×6" },
        { ico: "🔩", en: "Impact Driver", es: "Atornillador", ru: "Импульсный шуруповёрт", subEn: "3\" structural screws", subEs: "Tornillos 3\"", subRu: "Конструкц. саморезы 3\"" },
        { ico: "📐", en: "6-ft Straightedge", es: "Regla 6 pies", ru: "Правило 6 футов", subEn: "≤ 1/8\" flat", subEs: "Plano ≤ 1/8\"", subRu: "Допуск ≤ 1/8\"" },
        { ico: "🔦", en: "Stud Finder", es: "Detector postes", ru: "Детектор стоек", subEn: "Find 1 vs 2 bays", subEs: "Ver claros", subRu: "1 или 2 пролёта" }
      ],
      "hood-s2": [
        { ico: "✂️", en: "Tin Snips & Crimper", es: "Tijera lámina", ru: "Ножницы по металлу", subEn: "6\" rigid duct", subEs: "Ducto rígido 6\"", subRu: "Жёсткая труба 6\"" },
        { ico: "⚡", en: "Wire Stripper & Tester", es: "Pelacables/Tester", ru: "Стриппер и тестер", subEn: "14/2 · 15A AFCI", subEs: "14/2 · 15A AFCI", subRu: "Кабель 14/2 · 15А AFCI" },
        { ico: "📏", en: "Tape & Flashlight", es: "Cinta y Lámpara", ru: "Рулетка и фонарь", subEn: "Trace attic route", subEs: "Trazar ruta ático", subRu: "Трасса на чердаке" },
        { ico: "🪜", en: "8-ft Step Ladder", es: "Escalera 8 pies", ru: "Стремянка 8 футов", subEn: "10' ceiling reach", subEs: "Techo 10'", subRu: "Для потолка 10 футов" }
      ],
      "range-gas": [
        { ico: "🔧", en: "2 Pipe Wrenches", es: "2 Llaves Stilson", ru: "2 трубных ключа", subEn: "1/2\" black iron", subEs: "Tubo gas 1/2\"", subRu: "Стальная труба 1/2\"" },
        { ico: "⏱️", en: "15 PSI Test Gauge", es: "Manómetro 15 PSI", ru: "Манометр 15 PSI", subEn: "10 psi / 15 min", subEs: "Prueba 15 min", subRu: "Опрессовка 15 мин" },
        { ico: "🫧", en: "Leak Solution", es: "Detector fugas", ru: "Мыльный раствор", subEn: "Bubble check", subEs: "Prueba burbuja", subRu: "Проверка стыков" },
        { ico: "⚡", en: "Outlet / GFCI Tester", es: "Probador GFCI", ru: "Тестер розеток GFCI", subEn: "120V / 15A 14/2", subEs: "120V / 15A 14/2", subRu: "120В / 15А кабель 14/2" }
      ],
      "tile-plan": [
        { ico: "🌊", en: "Wet Tile Saw", es: "Cortadora c/ agua", ru: "Мокрорез", subEn: "Clean tile cuts", subEs: "Cortes limpios", subRu: "Чистый рез плитки" },
        { ico: "💎", en: "Wet Diamond Bits", es: "Brocas diamante", ru: "Алмазные свёрла", subEn: "2 hood screws", subEs: "2 hoyos campana", subRu: "2 отв. под вытяжку" },
        { ico: "🧱", en: "Notched Trowel", es: "Llana dentada", ru: "Зубчатый шпатель", subEn: "1/4\"–3/8\" notch", subEs: "Diente 1/4\"–3/8\"", subRu: "Гребёнка 1/4\"–3/8\"" },
        { ico: "🧽", en: "Grout Float & Sponge", es: "Flota y Esponja", ru: "Тёрка и губка", subEn: "Grout + silicone", subEs: "Boquilla/silicón", subRu: "Затирка и силикон" }
      ]
    };
    const items = EQUIP[stepId] || [];
    if (!items.length) return "";
    return `
      <div class="equip-block">
        <div class="equip-head">
          <span>🔧 ${L("Equipment & tools needed for this step", "Equipo y herramientas para este paso", "Инструменты для этого этапа")}</span>
        </div>
        <div class="equip-grid">
          ${items.map(it => `
            <div class="equip-card">
              <div class="equip-ico">${it.ico}</div>
              <div class="equip-name">${L(it.en, it.es, it.ru)}</div>
              <div class="equip-sub">${L(it.subEn, it.subEs, it.subRu)}</div>
            </div>
          `).join("")}
        </div>
      </div>
    `;
  }

  function calcMaterialsBlockHtml(stepId, _esUnused, ctx) {
    const isOpen = !!state.calcOpenByStep[stepId];
    let rows = [];
    let estNote = "";
    const is2Bay = state.studLayout === "2bay";
    const tVal = effectiveFloorT();

    if (stepId === "ks4-live") {
      const clMat = fmtFrac((Number(state.leftCabIn) || 18) + (Number(state.rangeOpenIn) || 30) / 2);
      rows = [
        [L(`Layout reference (${clMat}" centerline)`, `Láser / línea de tiza (centro ${clMat}")`, `Осевая разметка лазером (центр ${clMat}")`), L("1 set", "1 juego", "1 компл.")],
        [L("Painter's tape (mock up hood height)", "Cinta azul pintor (maqueta altura campana)", "Малярная лента (примерка высоты вытяжки)"), L("1 roll", "1 rollo", "1 рулон")],
        [L("Current floor datum", "Nota piso actual", "Текущая отметка пола"), state.floorInstalled ? L("Finished floor (+0\")", "Piso terminado (+0\")", "Чистовой пол (+0\")") : L(`Bare subfloor (+${fmtFrac(tVal)}")`, `Subpiso crudo (+${fmtFrac(tVal)}")`, `Черновой пол (+${fmtFrac(tVal)}")`)]
      ];
      estNote = L(
        "Layout & height check step — actual lumber, duct, wire, gas & tile quantities calculate in Steps 2–5.",
        "Paso de trazo y revisión — compra la madera, ducto, cables y azulejo en los Pasos 2–5.",
        "Этап разметки и проверки высот — точный расход доски, трубы, кабеля, газа и плитки рассчитывается на Шагах 2–5."
      );
    } else if (stepId === "hood-s1") {
      const ceilMat = fmtFrac(Number(state.ceilingHeightIn) || 121.5);
      rows = [
        [L(`Lower 2×10 lumber (holds 2 screws at ${ctx.lineBAff}" floor)`, `Bloque inferior 2×10 (horma los 2 tornillos a ${ctx.lineBAff}" piso)`, `Нижняя доска 2×10 (под 2 винта на ${ctx.lineBAff}" от пола)`), is2Bay ? L("1 × 2×10×4' (2 bays)", "1 pieza 2×10×4' (2 claros)", "1 доска 2×10×4' (2 пролёта)") : L("1 × 2×10×2' (1 bay)", "1 pieza 2×10×2' (1 claro)", "1 доска 2×10×2' (1 пролёт)")],
        [L("Upper 2×6 lumber (ceiling chimney bracket)", `Bloque superior 2×6 (soporte techo ${ceilMat}")`, `Верхняя доска 2×6 (кронштейн у потолка ${ceilMat}")`), is2Bay ? L("1 × 2×6×4'", "1 pieza 2×6×4'", "1 доска 2×6×4'") : L("1 × 2×6×2'", "1 pieza 2×6×2'", "1 доска 2×6×2'")],
        [L("3\" structural framing screws (for blocks)", "Tornillos estructurales 3\" (para fijar bloques)", "Конструкционные саморезы 3\" (крепление закладных)"), L("1 box (~20 pcs)", "1 caja (~20 pzs)", "1 уп. (~20 шт.)")],
        [L("Hood mounting screws (2-1/2\"–3\" through tile)", "Tornillos campana (acero inox., muerden ≥ 1-1/2\" tras azulejo)", "Винты навески вытяжки (2-1/2\"–3\" сквозь плитку)"), L("4 pcs (#10 or 1/4\")", "4 pzs (#10 / 1/4\")", "4 шт. (#10 или 1/4\")")]
      ];
      estNote = L("Quantities only — verify on-hand stock before ordering.", "Solo cantidades — verifica stock en obra antes de pedir.", "Только количество — проверьте наличие на объекте перед заказом.");
    } else if (stepId === "hood-s2") {
      const nomIn = Math.max(48, (Number(state.ceilingHeightIn) || 121.5) - ((Number(state.hoodAff) || 68) + 10.75) + 9 + 66 + 12);
      const vrRaw = state.ventRun && state.ventRun.straightFt;
      const enteredFt = (vrRaw !== null && vrRaw !== undefined && vrRaw !== "" && Number.isFinite(Number(vrRaw)) && Number(vrRaw) > 0) ? Number(vrRaw) : null;
      const effFt = enteredFt != null ? enteredFt : +(nomIn / 12).toFixed(1);
      const sticks5 = Math.max(1, Math.ceil(effFt / 5));
      const coupCnt = Math.max(1, sticks5 - 1);
      rows = [
        [L("6\" × 5-ft smooth rigid 26-ga galvanized round duct pipe (straight up, no elbows)", "Tubo redondo galvanizado rígido liso cal. 26 de 6\" × 5 pies (recto vertical, sin codos)", "Гладкая жёсткая оцинкованная труба Ø6\" × 5 футов (строго вертикально, без отводов)"),
         enteredFt != null
           ? L(`${sticks5} sticks of 5 ft (${sticks5 * 5} ft · ${fmtFrac(enteredFt)} ft entered)`, `${sticks5} tramos de 5 pies (${sticks5 * 5} pies · ${fmtFrac(enteredFt)} pies medidos)`, `${sticks5} шт. по 5 фут (${sticks5 * 5} фут)`)
           : L(`${sticks5} sticks of 5 ft (${sticks5 * 5} ft · 10-1/4–11-1/4 ft net across 66" attic)`, `${sticks5} tramos de 5 pies (${sticks5 * 5} pies · 10-1/4–11-1/4 pies netos por ático de 66")`, `${sticks5} шт. по 5 фут (${sticks5 * 5} фут · чердак 66")`)],
        [L("6\" galvanized round crimped duct couplings", "Coples redondos galvanizados de 6\"", "Соединительные муфты Ø6\""),
         L(`${coupCnt} couplings`, `${coupCnt} coples`, `${coupCnt} шт.`)],
        [L("6\" metal roof exhaust cap with backdraft damper & bird screen", "Tapa metálica de azotea 6\" con compuerta antirretorno y malla", "Металлический кровельный колпак Ø6\" с обратным клапаном и сеткой"),
         L("1 roof cap (metal only)", "1 tapa de azotea (solo metal)", "1 колпак (только металл)")],
        [L("Flat-roof flashing kit + compatible exterior roofing sealant", "Kit tapajuntas para azotea plana + sellador impermeable compatible", "Комплект примыкания для плоской кровли + кровельный герметик"),
         L("1 flashing kit + 2 tubes sealant (match roof membrane)", "1 kit tapajuntas + 2 tubos sellador (según membrana)", "1 компл. + 2 тубы герметика")],
        [L("6\" storm collar (1/4\" above tall roof cone)", "Collarín de tormenta 6\" (1/4\" sobre cono alto)", "Штормовой хомут Ø6\" (на 1/4\" выше конуса)"),
         L("1 storm collar", "1 collarín de tormenta", "1 штормовой хомут")],
        [L("UL 181 rigid aluminum foil HVAC tape + UL 181 duct mastic", "Cinta aluminio rígida UL 181 + mástique UL 181 para ductos", "Алюминиевая лента UL 181 + мастика UL 181"),
         L("1 roll foil tape + 1 qt mastic", "1 rollo cinta + 1 bote (1 qt) mástique", "1 рулон + 1 банка мастики")],
        [L("Red fireblock penetration sealant (flush at 121-1/2\" ceiling gap)", "Sellador cortafuego rojo (al ras en plafón de 121-1/2\")", "Красный огнезащитный герметик (проход потолка 121-1/2\")"),
         L("2 tubes (10 oz)", "2 tubos (10 oz)", "2 тубы (10 унц.)")],
        [L("1-1/2\" galvanized hanger strap + #8×1/2\" sheet-metal & #10×1-1/2\" strap screws", "Solera perforada galvanizada 1-1/2\" + pijas lámina #8×1/2\" y fleje #10×1-1/2\"", "Перфолента 1-1/2\" + саморезы по металлу #8×1/2\" и дереву #10×1-1/2\""),
         L("1 roll (25 ft) + 1 box each", "1 rollo (25 pies) + 1 caja c/u", "1 рулон (25 фут) + по 1 уп.")],
        [L("3-sided painted ceiling box stock (1×14 primed pine, four 2×2 corner cleats, flat 2×4 attic blocks & #10×3-1/2\" screws)", "Madera para caja pintada de 3 lados (pino 1×14, 4 tacos 2×2 en esquinas, bloques 2×4 y tornillos #10×3-1/2\")", "Доска для П-образного короба у потолка (сосна 1×14, 4 угловых бруска 2×2, блоки 2×4 и саморезы #10×3-1/2\")"),
         L("1 × 6-ft 1×14 + 1 × 4-ft 2×2 + 1 × 8-ft 2×4 + #10×3-1/2\" screws & galv. nails", "1 tabla 1×14×6' + 2×2×4' + 2×4×8' + tornillos #10×3-1/2\" y clavos galv.", "1 доска 1×14×6' + 2×2×4' + 2×4×8' + саморезы #10×3-1/2\"")],
        [L("1-gang (2\"×3\") hood box + 1\" tile ring + white 14/2 (Circuit #7) + breaker lock", "Caja 1-gang (2\"×3\") + anillo 1\" + cable blanco 14/2 (Circuito #7) + seguro breaker", "Коробка 1-gang (2\"×3\") + кольцо 1\" + кабель 14/2 (линия #7) + блокиратор"),
         L("Box installed (reported) — excluded from buying; verify ring, whip & lock", "Caja instalada (reportado) — no comprar; verificar anillo, conector y seguro", "Коробка установлена (со слов) — не покупать; проверить кольцо и блокиратор")]
      ];
      estNote = L(
        "Quantities sized for straight-up vertical 6\" roof route with NO elbows across 121-1/2\" ceiling + recorded 66\" (5 ft 6 in) clear attic cavity (zero prices). Confirm flat-roof membrane type before buying flashing kit.",
        "Cantidades calculadas para ruta vertical recta de 6\" SIN codos a través de plafón 121-1/2\" + ático registrado de 66\" (5' 6\") (sin precios). Confirmar tipo de membrana de azotea antes de comprar tapajuntas.",
        "Количество рассчитано для строго вертикального воздуховода Ø6\" БЕЗ отводов через потолок 121-1/2\" и чердак 66\" (без цен)."
      );
    } else if (stepId === "range-gas") {
      rows = [
        [L("1/2\" black iron nipple + manual T-handle shutoff", "Tubo hierro negro 1/2\" + válvula de cierre manual tipo T", "Стальной сгон 1/2\" + ручной газовый кран с Т-ручкой"), L("1 set (≤ 2\" poke-out)", "1 juego (sale ≤ 2\")", "1 компл. (вылет ≤ 2\")")],
        [L("Recessed gas outlet box (optional for tight wall)", "Caja empotrada de gas (opcional para máxima holgura)", "Утопленный газовый короб (опционально)"), L("1 box", "1 caja", "1 короб")],
        [L("1/2\" stainless gas appliance flex connector (final)", "Conector flexible acero inox. 1/2\" para estufa (final)", "Нержавеющая газовая подводка 1/2\" для плиты"), L("1 pc (36\"–48\")", "1 pza (36\"–48\")", "1 шт. (36\"–48\")")],
        [L("14/2 copper w/ ground (120V / 15A — NOT 240V)", "Cable 14/2 cobre con tierra (120V / 15A — NO 240V)", "Медный кабель 14/2 с землёй (120В / 15А — НЕ 240В)"), L("1 dedicated circuit", "1 circuito dedicado", "1 выделенная линия")],
        [L("120V/15A grounded outlet + accessible dead-front GFCI", "Contacto 120V/15A aterrizado + GFCI frente muerto accesible", "Заземлённая розетка 120В/15А + доступная защита GFCI"), L("1 set", "1 juego", "1 компл.")],
        [L("Air-seal caulk / foam (rear wall & floor openings)", "Sellador de huecos (piso y muro atrás de estufa)", "Герметик / пена для герметизации ввода за плитой"), L("1 tube", "1 tubo", "1 туба")]
      ];
      estNote = L("Quantities only — 1/2\" gas stub & dedicated 120V/15A on 14/2 copper (zero prices).", "Solo cantidades — gas 1/2\" y circuito dedicado 120V/15A en cobre 14/2 (sin precios).", "Только количество — вывод газа 1/2\" и выделенная линия 120В/15А кабелем 14/2 (без цен).");
    } else if (stepId === "tile-plan") {
      const tileRowQty = !ctx.hasTile
        ? L("Pick tile size above", "Elige medida arriba", "Выберите размер плитки выше")
        : (ctx.boxesNeeded != null
          ? `${ctx.boxesNeeded} ${L("boxes", "cajas", "кор.")} (~${ctx.tilesNeeded} ${L("pcs", "pzs", "шт.")})`
          : `${ctx.orderSqft} ${L("sq ft", "ft²", "кв. фут")} (~${ctx.tilesNeeded} ${L("pcs", "pzs", "шт.")})`);
      rows = [
        [ctx.hasTile
          ? L(`Tile ${ctx.tw}"×${ctx.th}" (${ctx.grossSqft} sf + ${state.tileWastePct}% = ${ctx.orderSqft} sf)`, `Azulejo ${ctx.tw}"×${ctx.th}" (${ctx.grossSqft} ft² + ${state.tileWastePct}% = ${ctx.orderSqft} ft²)`, `Плитка ${ctx.tw}"×${ctx.th}" (${ctx.grossSqft} кв.фут + ${state.tileWastePct}% = ${ctx.orderSqft} кв.фут)`)
          : L(`Tile TBD (${ctx.grossSqft} sf wall + ${state.tileWastePct}% = ${ctx.orderSqft} sf)`, `Azulejo por elegir (${ctx.grossSqft} ft² pared + ${state.tileWastePct}% = ${ctx.orderSqft} ft²)`, `Плитка не выбрана (${ctx.grossSqft} кв.фут стены + ${state.tileWastePct}% = ${ctx.orderSqft} кв.фут)`), tileRowQty],
        [L(`Zero-metal edge (Left edge only = ${ctx.edgeFt || 7.1} ft)`, `Remate sin metal (solo orilla Izq. = ${ctx.edgeFt || 7.1} ft)`, `Кромка без металла (только левый край = ${ctx.edgeFt || 7.1} фута)`), L(ctx.trimShortEn, ctx.trimShortEs, ctx.trimShortRu)],
        [L("1/2\" HardieBacker 500 (3'×5' sheets)", "HardieBacker 500 1/2\" (hojas 3'×5')", "Цементная плита HardieBacker 500 1/2\" (листы 3'×5')"), `${ctx.hardieSheets} ${L("sheets", "hojas", "листа")}`],
        [L("Transition to purchased 1/2\" drywall (0.42\" vs 0.50\")", "Unión con tablaroca de 1/2\" comprada (0.42\" vs 0.50\")", "Стык с закупленным ГКЛ 1/2\" (0.42\" и 0.50\", без подкладок)"), L("~1/16\" skim/feather", "Emparejar ~1/16\"", "Шпаклёвка ~1/16\"")],
        [L("Modified thinset (2 bags) + grout + color-matched silicone", "Pegazulejo modificado + boquilla + silicón al color", "Эластичный клей (2 мешка) + затирка + силикон в цвет"), L("1 set", "1 juego", "1 компл.")],
        [L("2\" mesh tape + Backer-On screws + two 1\" rings (W1/W2)", "Cinta malla 2\" + tornillos Backer-On + 2 anillos 1\" (W1/W2)", "Щелочестойкая сетка 2\" + саморезы Backer-On + 2 кольца 1\" (W1/W2)"), L("1 set", "1 juego", "1 компл.")]
      ];
      estNote = !ctx.hasTile
        ? L(`Wall area: ${ctx.grossSqft} sq ft (${ctx.orderSqft} sf with +${state.tileWastePct}%). Pick a size or look up a product above to calculate exact boxes.`, `Pared: ${ctx.grossSqft} ft² (${ctx.orderSqft} ft² con +${state.tileWastePct}%). Elige medida o busca un producto arriba para calcular cajas exactas.`, `Площадь стены: ${ctx.grossSqft} кв. фут (${ctx.orderSqft} кв. фут с запасом +${state.tileWastePct}%). Выберите размер плитки выше для точного расчёта коробок.`)
        : (ctx.boxesNeeded != null
          ? L(`Quantities only: ${ctx.boxesNeeded} boxes (${ctx.billedSqft} gross sf) — verify stock before ordering.`, `Solo cantidades: ${ctx.boxesNeeded} cajas (${ctx.billedSqft} ft² brutos) — verifica stock antes de pedir.`, `Только количество: ${ctx.boxesNeeded} кор. (${ctx.billedSqft} кв. фут брутто) — проверьте остаток перед заказом.`)
          : L(`Add sf/box under (+ Add custom) or look up a product to calculate boxes.`, `Agrega ft²/caja en (+ Agregar medida) o busca un producto para calcular cajas.`, `Укажите кв.фут/кор. в блоке (+ Свой размер) или найдите плитку для расчёта коробок.`));
    }

    return `
      <div class="calc-mat-wrap" data-crew-slot="grab">
        <button class="calc-mat-btn ${isOpen ? "open" : ""}" data-calc-step="${stepId}" type="button" aria-expanded="${isOpen}">
          🔧 ${isOpen
            ? L("Hide Equipment & Supplies ▴", "Ocultar equipo y suministros ▴", "Скрыть оборудование и материалы ▴")
            : L("Equipment & Supplies ▾", "Equipo y suministros ▾", "Оборудование и материалы ▾")}
        </button>
        ${isOpen ? `
          <div class="calc-mat-panel">
            ${equipStripHtml(stepId)}
            <div style="font-weight:800;color:var(--cobalt);font-size:12.5px;margin-top:2px">
              🧮 ${L("Calculated supplies from your current selections:", "Suministros calculados según tus opciones actuales:", "Расчёт материалов по выбранным параметрам:")}
            </div>
            <div>
              ${rows.map(([item, qty]) => `<div class="calc-row"><span>${item}</span><span class="calc-qty">${qty}</span></div>`).join("")}
            </div>
            <div style="font-size:11.5px;color:var(--ink-2);background:var(--paper);padding:6px 8px;border-radius:6px">${estNote}</div>
          </div>
        ` : ""}
      </div>
    `;
  }

  function wireCalcMaterials() {
    document.querySelectorAll("[data-ks4-chk]").forEach(inp => {
      inp.onchange = () => {
        state.stepChecks = state.stepChecks || {};
        state.stepChecks[inp.dataset.ks4Chk] = !!inp.checked;
      };
    });
    document.querySelectorAll("[data-calc-step]").forEach(btn => {
      btn.onclick = () => {
        const sid = btn.dataset.calcStep;
        state.calcOpenByStep[sid] = !state.calcOpenByStep[sid];
        renderDrawer();
      };
    });
  }


  /* Every redraw (including handlers that only redraw the drawer) carries the fact strip and acceptance record. */
  function renderDrawer() { renderDrawerBody(); injectKs4FactStrip(); recordKs4GuideAcceptance(); }
  function renderDrawerBody() {
    const es = state.lang === "es";
    const toolEl = document.getElementById("u4gToolBar");
    const bodyEl = document.getElementById("u4gBody");
    if (!toolEl || !bodyEl) return;

    const active = state.activeTab === "range-hood-plan"
      ? (PLANS[state.installStep] || PLANS["ks4-live"])
      : (PLANS[state.activeTab] || PLANS["ks4-live"]);
    toolEl.hidden = !(active && active.kind === "pdf");

    const effT = effectiveFloorT();
    const ceilInAll = Number(state.ceilingHeightIn) || 121.5;
    const counterInAll = Number(state.counterHeightIn) || 36;
    const wallWinAll = Number(state.wallWidthIn) || 66.25;
    const leftInAll = Number(state.leftCabIn) || 18;
    const rngInAll = Number(state.rangeOpenIn) || 30;
    const hoodInAll = Number(state.hoodWidthIn) || 30;
    const rightInAll = Number(state.rightCabIn) || 18;
    const clFromSouthIn = +(leftInAll + rngInAll / 2).toFixed(4);
    const dv = ks4Derived();
    /* "≈" marks a number computed from a fact that is still unknown (drawn at its nominal value) */
    const ap = (ids) => (ids.some((k) => KS4[k] == null) ? "≈" : "");
    const clF = ap(["left_cab", "range_open"]) + fmtFrac(clFromSouthIn);
    const upBotAffAll = +(ceilInAll - 5.5).toFixed(2);
    const lineBAffNum = state.hoodAff + (KS4.line_b != null ? KS4.line_b : 9.5625); // Line A + 9-9/16" (Manual p. 4)
    const lineBAff = ap(["hood_aff", "line_b"]) + fmtFrac(lineBAffNum);
    const lineBSub = ap(["hood_aff", "line_b"]) + fmtFrac(lineBAffNum + effT);
    const canopyTopAff = state.hoodAff + 10.75; // 10-3/4" hood canopy height (Manual p. 3)
    /* The hood box band is the same derived record the printed checks use (ks4Derived().box). While the hood height or
       the box band is unknown, the box is drawn at a nominal position, marked "≈" and stated unresolved. */
    const boxKnown = dv.box.state !== "unresolved";
    const boxLowAff = boxKnown ? dv.box.lo : Math.max(83, Math.ceil(canopyTopAff + 3));
    const boxHighAff = boxLowAff + 3;
    const boxAp = boxKnown ? "" : "≈";
    const boxBandTxt = `${boxAp}${boxLowAff}"–${boxHighAff}"` + (boxKnown ? (dv.box.state === "outside" ? L(" (outside the box band)", " (fuera de la banda)", " (вне зоны)") : "") : L(" (unresolved)", " (sin resolver)", " (не определено)"));
    const koSouthIn = fmtFrac(clFromSouthIn - 2.25);
    const koNorthIn = fmtFrac(clFromSouthIn + 2.25);
    const koFromSouth = state.koSide === "south" ? `${koSouthIn}"` : `${koNorthIn}"`;

    if (active.kind === "interactive") {
      toolEl.innerHTML = `
        <span style="font-weight:600;color:var(--ink)">${L("Range Wall Elevation · 1:1 Scale", "Alzado Muro Estufa · Escala 1:1", "Развёртка стены плиты · Масштаб 1:1")}</span>
        <button class="mini-btn primary" id="exportPdfBtn" type="button">${t("exportPdf")}</button>
      `;
      document.getElementById("exportPdfBtn").onclick = () => {
        triggerBlueprintPdfExport();
      };

      // STRICT 1:1 PROPORTIONAL TRUE SCALE (scaleX === scaleY === 2.15 px/in)
      const S = 2.15;
      const floorY = 285.2;
      const ceilIn = ceilInAll;
      const counterIn = counterInAll;
      const wallWinS1 = wallWinAll;
      const leftIn = leftInAll;
      const rngIn = rngInAll;
      const hoodIn = hoodInAll;
      const rightIn = rightInAll;
      const ceilY = +(floorY - ceilIn * S).toFixed(1);
      const wallW = +(wallWinS1 * S).toFixed(1);
      const wallX0 = +(190 - wallW / 2).toFixed(1);
      const cabW = +(leftIn * S).toFixed(1);
      const cabH = +(counterIn * S).toFixed(1);
      const rangeW = +(rngIn * S).toFixed(1);
      const hoodW = +(hoodIn * S).toFixed(1);
      const rightCabW = +(rightIn * S).toFixed(1);
      const rangeX = +(wallX0 + cabW).toFixed(1);
      const rightCabX = +(rangeX + rangeW).toFixed(1);
      const clX = +(rangeX + rangeW / 2).toFixed(1);
      const hoodX0 = +(clX - hoodW / 2).toFixed(1);
      const hoodX1 = +(clX + hoodW / 2).toFixed(1);
      const counterY = +(floorY - cabH).toFixed(1);
      const hoodBottomY = +(floorY - state.hoodAff * S).toFixed(1);
      const hoodTopY = +(hoodBottomY - 10.75 * S).toFixed(1);
      const ductW = +(6 * S).toFixed(1);
      const shroudW = +(8.625 * S).toFixed(1);

      const blkW = +(14.5 * S).toFixed(1);
      const blkX = +(clX - blkW / 2).toFixed(1);
      const lowBlkBotS1 = Math.max(70, Math.round((lineBAffNum - 4.5) * 4) / 4);
      const lowBlkTopS1 = lowBlkBotS1 + 9.25;
      const lowTopY = +(floorY - lowBlkTopS1 * S).toFixed(1);
      const lowBotY = +(floorY - lowBlkBotS1 * S).toFixed(1);
      const upBotAffS1 = upBotAffAll;
      const upBotY = +(floorY - upBotAffS1 * S).toFixed(1);
      const lineBY = +(floorY - lineBAffNum * S).toFixed(1);
      const screwDx = +(4.922 * S).toFixed(1);
      const jboxY = +(floorY - boxHighAff * S).toFixed(1);
      const jboxH = +(3 * S).toFixed(1);
      const jboxW = +(2 * S).toFixed(1);
      const koDir = state.koSide === "south" ? -1 : 1;
      const jboxX = +(clX + koDir * (2.25 * S) - jboxW / 2).toFixed(1);

      const clearanceNum = +(state.hoodAff - counterIn).toFixed(4);
      const clearance = fmtFrac(clearanceNum);
      const subfloorAff = fmtFrac(state.hoodAff + effT);
      const isPass = dv.clear.state === "pass";
      const statusCls = dv.clear.state === "unresolved" ? "warn" : (isPass ? "pass" : "fail");
      const statusTxt = ks4DerivedSpan("hood_clearance", dv.clear.state, ks4ClearTxt(dv), false, dv.clear.value);

      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L("Range Wall Elevation — Full West Wall", "Alzado Muro Oeste — Estufa y Campana", "Развёртка западной стены — Плита и вытяжка")}</div>
              <div class="sheet-sub">${L(`← South (0") | North → · Strict 1:1 Scale (${KV("left_cab")} | ${KV("range_open")} | ${KV("right_cab")}) · Compact Blocking`, `← Sur (0") | Norte → · Escala 1:1 (${fmtFrac(leftIn)}" | ${fmtFrac(rngIn)}" | ${fmtFrac(rightIn)}") · Respaldos compactos`, `← Юг (0") | Север → · Масштаб 1:1 (${fmtFrac(leftIn)}" | ${fmtFrac(rngIn)}" | ${fmtFrac(rightIn)}") · Компактные закладные`)}</div>
            </div>
            <span class="compass">${L("N ↑ · 1:1", "N ↑ · 1:1", "С ↑ · 1:1")}</span>
          </div>

          ${installStepNavHtml("ks4-live")}
          ${topDragBarHtml()}

          <div class="ks4-svg-wrap" id="ks4SvgWrap">
            <svg class="ks4-svg" id="ks4Svg" viewBox="0 0 380 310" xmlns="http://www.w3.org/2000/svg">
              <defs>
                <pattern id="woodHatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                  <line x1="0" y1="0" x2="0" y2="6" stroke="#A15206" stroke-width="1.3" stroke-opacity="0.55"/>
                </pattern>
              </defs>
              <!-- Wall Envelope (exact 66-1/4" W x 121-1/2" H at 2.15 px/in) -->
              <rect data-u4-geom="ks4-wall"${KS4.wall_w == null || KS4.ceil_h == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : ""} x="${wallX0}" y="${ceilY}" width="${wallW}" height="${(floorY - ceilY).toFixed(1)}" fill="#FFFFFF" stroke="#C2CCD6" stroke-width="1"/>
              <rect data-u4-geom="ks4-hood-aff"${KS4.hood_aff == null ? ' data-u4-unresolved="1"' : ""} x="${(wallX0 + wallW + 2).toFixed(1)}" y="${hoodBottomY}" width="0.1" height="${(floorY - hoodBottomY).toFixed(1)}" fill="none" stroke="none"/>
              <!-- Subtle 16" OC studs behind wall (illustrative: locate studs on site) -->
              ${[-23.9, -7.9, 8.1, 24.1].map(o => +(clX + o * S - 1.6).toFixed(1)).filter(sx => sx > wallX0 && sx < wallX0 + wallW - 3.2).map(sx => `<rect x="${sx}" y="${ceilY}" width="3.2" height="${(floorY - ceilY).toFixed(1)}" fill="#F1ECE4" stroke="#DDD3C5" stroke-width="0.6"/>`).join("")}
              <!-- Centerline C/L -->
              <line x1="${clX}" y1="${ceilY}" x2="${clX}" y2="${floorY}" stroke="#184E77" stroke-width="0.8" stroke-dasharray="4 3" opacity="0.6"/>

              <line x1="16" y1="${ceilY}" x2="364" y2="${ceilY}" stroke="#131A22" stroke-width="1.8"/>
              <text x="20" y="16" font-size="7.6" font-family="monospace" fill="#485563">${L(`CEILING ${KS("ceil_h")} (${ap(["ceil_h"])}${fmtFrac(ceilIn + effT)}" subfloor) · CENTER = ${clF}" FROM SOUTH`, `TECHO ${KS("ceil_h")} (${ap(["ceil_h"])}${fmtFrac(ceilIn + effT)}" subpiso) · CENTRO = ${clF}" DEL SUR`, `ПОТОЛОК ${fmtFrac(ceilIn)}" (${fmtFrac(ceilIn + effT)}" черн.пол) · ОСЬ = ${fmtFrac(clFromSouthIn)}" ОТ ЮГА`)}</text>
              <line x1="16" y1="${floorY}" x2="364" y2="${floorY}" stroke="#131A22" stroke-width="2.2"/>
              <text x="20" y="300" font-size="7.5" font-family="monospace" fill="#485563">${L(`← SOUTH 0"  |  ${KS("left_cab")} BASE · ${KS("range_open")} RANGE · ${KS("right_cab")} BASE (${KS("wall_w")})  |  NORTH →`, `← SUR 0"  |  ${KS("left_cab")} BASE · ${KS("range_open")} ESTUFA · ${KS("right_cab")} BASE (${KS("wall_w")})  |  NORTE →`, `← ЮГ 0"  |  ${KS("left_cab")} ТУМБА · ${KS("range_open")} ПЛИТА · ${KS("right_cab")} ТУМБА (${KS("wall_w")})  |  СЕВЕР →`)}</text>

              <!-- COMPACT Upper 2x6 Wood Blocking -->
              <rect x="${blkX}" y="${ceilY}" width="${blkW}" height="${(upBotY - ceilY).toFixed(1)}" fill="url(#woodHatch)" stroke="#A15206" stroke-width="1.2"/>
              <line x1="114" y1="${((ceilY + upBotY) / 2).toFixed(1)}" x2="${blkX}" y2="${((ceilY + upBotY) / 2).toFixed(1)}" stroke="#A15206" stroke-width="0.9"/>
              <text x="110" y="${(ceilY + 12).toFixed(1)}" text-anchor="end" font-size="7.0" font-weight="700" fill="#A15206">${L("2×6 UPPER BLOCK", "BLOQUE 2×6 SUP.", "ЗАКЛАДНАЯ 2×6 ВЕРХ")}</text>
              <text x="110" y="${(ceilY + 21).toFixed(1)}" text-anchor="end" font-size="6.5" font-family="monospace" fill="#78350F">${ap(["ceil_h"])}${fmtFrac(upBotAffS1)}"–${KS("ceil_h")} · ${L("1 bay", "1 claro", "1 пролёт")}</text>
              <text x="110" y="${(ceilY + 29).toFixed(1)}" text-anchor="end" font-size="6.2" fill="#78350F">${ks4DerivedSpan("upper_band", dv.up.state, dv.up.state === "within" ? L("in upper band", "en banda superior", "в верхней зоне") : (dv.up.state === "outside" ? L("below the upper band", "bajo la banda", "ниже зоны") : L("band unresolved", "banda sin resolver", "зона не определена")), true)}</text>

              <!-- COMPACT Lower 2x10 Wood Blocking -->
              <rect id="ks4LowerBlkRect" x="${blkX}" y="${lowTopY}" width="${blkW}" height="${(lowBotY - lowTopY).toFixed(1)}" fill="url(#woodHatch)" stroke="#A15206" stroke-width="1.2"/>
              <line id="ks4LowerBlkLine" x1="114" y1="${((lowTopY + lowBotY) / 2).toFixed(1)}" x2="${blkX}" y2="${((lowTopY + lowBotY) / 2).toFixed(1)}" stroke="#A15206" stroke-width="0.9"/>
              <text id="ks4LowerBlkTxt1" x="110" y="${((lowTopY + lowBotY) / 2 - 1).toFixed(1)}" text-anchor="end" font-size="7.0" font-weight="700" fill="#A15206">${L("2×10 LOWER BLOCK", "BLOQUE 2×10 INF.", "ЗАКЛАДНАЯ 2×10 НИЗ")}</text>
              <text id="ks4LowerBlkTxt2" x="110" y="${((lowTopY + lowBotY) / 2 + 8).toFixed(1)}" text-anchor="end" font-size="6.5" font-family="monospace" fill="#78350F">${ap(["hood_aff"])}${fmtFrac(lowBlkBotS1)}"–${fmtFrac(lowBlkTopS1)}" · ${L("1 bay", "1 claro", "1 пролёт")}</text>
              <text x="110" y="${((lowTopY + lowBotY) / 2 + 16).toFixed(1)}" text-anchor="end" font-size="6.2" fill="#78350F">${ks4DerivedSpan("lower_band", dv.low.state, dv.low.state === "within" ? L("in lower band", "en banda inferior", "в нижней зоне") : (dv.low.state === "outside" ? L("OUTSIDE lower band", "FUERA de banda", "ВНЕ зоны") : L("band unresolved", "banda sin resolver", "зона не определена")), true)}</text>

              <rect id="ks4ShroudRect" x="${(clX - shroudW / 2).toFixed(1)}" y="${ceilY}" width="${shroudW}" height="${Math.max(20, hoodTopY - ceilY).toFixed(1)}" fill="rgba(220,226,233,0.45)" stroke="#6E7D8C" stroke-dasharray="3 2"/>
              <rect id="ks4DuctRect" x="${(clX - ductW / 2).toFixed(1)}" y="${ceilY}" width="${ductW}" height="${Math.max(20, hoodTopY - ceilY).toFixed(1)}" fill="#E6F0F8" stroke="#184E77" stroke-width="1.2"/>
              <rect x="${(clX - shroudW / 2 + 1).toFixed(1)}" y="${(ceilY + 2).toFixed(1)}" width="${(shroudW - 2).toFixed(1)}" height="3" fill="#184E77"/>

              <rect id="ks4JboxRect" x="${jboxX}" y="${jboxY}" width="${jboxW}" height="${jboxH}" fill="#1B6B46" stroke="#FFFFFF" stroke-width="0.7"/>
              <line id="ks4JboxLine" x1="${(Number(jboxX) + Number(jboxW)).toFixed(1)}" y1="${(Number(jboxY) + Number(jboxH) / 2).toFixed(1)}" x2="268" y2="96" stroke="#1B6B46" stroke-width="0.9"/>
              <text x="272" y="94" font-size="7.0" font-weight="700" fill="#1B6B46">${L("1-GANG 15A BOX", "CAJA 1-GANG 15A", "КОРОБКА 1-GANG 15А")}</text>
              <text id="ks4JboxSub" x="272" y="103" font-size="6.5" font-family="monospace" fill="#1B6B46">${boxAp}${boxLowAff}"–${boxHighAff}" ${L("floor", "piso", "пол")}</text>
              <text x="272" y="112" font-size="6.5" font-family="monospace" fill="#1B6B46">${ks4DerivedSpan("box_band", dv.box.state, dv.box.state === "within" ? L("in box band", "en banda", "в зоне") : (dv.box.state === "outside" ? L("OUTSIDE box band", "FUERA de banda", "ВНЕ зоны") : L("unresolved", "sin resolver", "не определено")), true)}</text>

              <line x1="${(clX + shroudW / 2).toFixed(1)}" y1="62" x2="268" y2="62" stroke="#184E77" stroke-width="0.9"/>
              <text x="272" y="60" font-size="7.0" font-weight="700" fill="#184E77">${L('8-5/8" CASING', 'CUBIERTA 8-5/8"', 'КОЖУХ 8-5/8"')}</text>
              <text x="272" y="69" font-size="6.5" font-family="monospace" fill="#485563">${L('6" rigid vent centered', 'Ducto 6" al centro', 'Труба 6" по центру')}</text>

              <circle id="ks4ScrewL" cx="${(clX - screwDx).toFixed(1)}" cy="${lineBY}" r="2.4" fill="#B42318" stroke="#FFFFFF" stroke-width="0.8"/>
              <circle id="ks4ScrewR" cx="${(clX + screwDx).toFixed(1)}" cy="${lineBY}" r="2.4" fill="#B42318" stroke="#FFFFFF" stroke-width="0.8"/>

              <g id="ks4HoodDragHandle" class="u4-drag-ns" data-drag-hood="step1" tabindex="0" role="slider" aria-label="${L('Drag Zephyr hood height', 'Arrastrar altura de campana Zephyr', 'Переместить высоту вытяжки Zephyr')}" aria-valuemin="64" aria-valuemax="74" aria-valuenow="${state.hoodAff}">
                <rect id="ks4HoodHit" x="${(hoodX0 - 8).toFixed(1)}" y="${(hoodTopY - 8).toFixed(1)}" width="${(hoodW + 16).toFixed(1)}" height="${(hoodBottomY - hoodTopY + 24).toFixed(1)}" fill="transparent"/>
                <polygon id="ks4HoodPoly" class="u4-drag-grip" points="${(clX - shroudW / 2).toFixed(1)},${hoodTopY} ${(clX + shroudW / 2).toFixed(1)},${hoodTopY} ${hoodX1},${hoodBottomY} ${hoodX0},${hoodBottomY}" fill="rgba(220,226,233,0.86)" stroke="#184E77" stroke-width="1.6"/>
                <text id="ks4HoodText" x="${clX}" y="${(hoodBottomY - 4).toFixed(1)}" text-anchor="middle" font-size="6.8" font-weight="700" fill="#131A22" pointer-events="none">ZEPHYR ${fmtFrac(hoodIn)}"</text>
                <g id="ks4HoodGrip" pointer-events="none">
                  <rect x="${(clX - 25).toFixed(1)}" y="${(hoodBottomY + 2.5).toFixed(1)}" width="50" height="11" rx="5.5" fill="#184E77"/>
                  <text x="${clX}" y="${(hoodBottomY + 10.3).toFixed(1)}" text-anchor="middle" font-size="5.8" font-weight="800" fill="#FFFFFF">${L("↕ DRAG", "↕ MOVER", "↕ ТЯНУТЬ")}</text>
                </g>
              </g>

              <line id="ks4ClearLine" x1="${(wallX0 + wallW + 14).toFixed(1)}" y1="${hoodBottomY}" x2="${(wallX0 + wallW + 14).toFixed(1)}" y2="${counterY}" stroke="${isPass ? '#184E77' : (dv.clear.state === "unresolved" ? '#9A5B06' : '#B42318')}" stroke-width="1.5"/>
              <line id="ks4ClearTopTick" x1="${(wallX0 + wallW + 9).toFixed(1)}" y1="${hoodBottomY}" x2="${(wallX0 + wallW + 19).toFixed(1)}" y2="${hoodBottomY}" stroke="${isPass ? '#184E77' : (dv.clear.state === "unresolved" ? '#9A5B06' : '#B42318')}" stroke-width="1.5"/>
              <line id="ks4ClearBotTick" x1="${(wallX0 + wallW + 9).toFixed(1)}" y1="${counterY}" x2="${(wallX0 + wallW + 19).toFixed(1)}" y2="${counterY}" stroke="${isPass ? '#184E77' : (dv.clear.state === "unresolved" ? '#9A5B06' : '#B42318')}" stroke-width="1.5"/>
              <text id="ks4ClearText" x="${(wallX0 + wallW + 23).toFixed(1)}" y="${((hoodBottomY + counterY) / 2 - 1).toFixed(1)}" font-size="9.0" font-weight="700" font-family="monospace" fill="${isPass ? '#184E77' : (dv.clear.state === "unresolved" ? '#9A5B06' : '#B42318')}">${dv.clear.value == null ? L("? clear", "? libre", "? зазор") : (dv.clear.whatIf ? "≈" : "") + clearance + '" ' + L("clear", "libre", "зазор")}</text>
              <text id="ks4ClearFloorText" x="${(wallX0 + wallW + 23).toFixed(1)}" y="${((hoodBottomY + counterY) / 2 + 10).toFixed(1)}" font-size="7.6" fill="#485563">${dv.clear.whatIf ? fmtFrac(state.hoodAff) + '" ' + L("what-if", "prueba", "пример") : KS("hood_aff")} ${L("floor", "piso", "от пола")}</text>

              <rect data-u4-geom="ks4-base-left"${KS4.left_cab == null || KS4.counter_h == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : ""} x="${wallX0}" y="${counterY}" width="${cabW}" height="${cabH}" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.3"/>
              <line x1="${wallX0}" y1="${(counterY + 14).toFixed(1)}" x2="${(wallX0 + cabW).toFixed(1)}" y2="${(counterY + 14).toFixed(1)}" stroke="#2D4A3E" stroke-width="0.9"/>
              <text x="${(wallX0 + cabW / 2).toFixed(1)}" y="${(counterY + 42).toFixed(1)}" text-anchor="middle" font-size="8" font-weight="700" fill="#2D4A3E">${KS("left_cab")}</text>
              <text x="${(wallX0 + cabW / 2).toFixed(1)}" y="${(counterY + 53).toFixed(1)}" text-anchor="middle" font-size="6.5" fill="#485563">${L("BASE (S)", "BASE (S)", "ТУМБА (Ю)")}</text>

              <rect data-u4-geom="ks4-range"${KS4.range_open == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : ""} x="${rangeX}" y="${counterY}" width="${rangeW}" height="${cabH}" rx="1.5" fill="#EEF1F5" stroke="#131A22" stroke-width="1.6"/>
              <line x1="${rangeX}" y1="${(counterY + 12).toFixed(1)}" x2="${(rangeX + rangeW).toFixed(1)}" y2="${(counterY + 12).toFixed(1)}" stroke="#131A22" stroke-width="1"/>
              <text x="${(rangeX + rangeW / 2).toFixed(1)}" y="${(counterY + 40).toFixed(1)}" text-anchor="middle" font-size="8" font-weight="700" fill="#131A22">VIKING ${KS("range_open")}</text>
              <text x="${(rangeX + rangeW / 2).toFixed(1)}" y="${(counterY + 51).toFixed(1)}" text-anchor="middle" font-size="6.8" fill="#485563">${L(`${KS("counter_h")} counter`, `cubierta ${KS("counter_h")}`, `столешница ${KS("counter_h")}`)}</text>

              <rect data-u4-geom="ks4-base-right"${KS4.right_cab == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : ""} x="${rightCabX}" y="${counterY}" width="${rightCabW}" height="${cabH}" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.3"/>
              <line x1="${rightCabX}" y1="${(counterY + 14).toFixed(1)}" x2="${(rightCabX + rightCabW).toFixed(1)}" y2="${(counterY + 14).toFixed(1)}" stroke="#2D4A3E" stroke-width="0.9"/>
              <text x="${(rightCabX + rightCabW / 2).toFixed(1)}" y="${(counterY + 42).toFixed(1)}" text-anchor="middle" font-size="8" font-weight="700" fill="#2D4A3E">${KS("right_cab")}</text>
              <text x="${(rightCabX + rightCabW / 2).toFixed(1)}" y="${(counterY + 53).toFixed(1)}" text-anchor="middle" font-size="6.5" fill="#485563">${L("BASE (N)", "BASE (N)", "ТУМБА (С)")}</text>

              ${svgMarksHtml("ks4-live")}
            </svg>
            ${activePinSteerHtml("ks4-live")}
          </div>

          <div class="ks4-controls">
            <div class="slider-row">
              <label for="hoodRange">${t("hoodSlider")}</label>
              <input id="hoodRange" type="range" min="64" max="74" step="1" value="${Math.round(state.hoodAff)}">
              <span id="ks4HoodReadout" class="slider-readout">${fmtFrac(state.hoodAff)}"</span>
            </div>
            <div id="ks4SubfloorSummary" style="font-size:12px;color:var(--ink-2);font-family:var(--mono)">
              ${L(`Off bare subfloor: ${subfloorAff}" · 2 hanging screws: ${lineBAff}" off floor (${lineBSub}" off subfloor)`, `Desde subpiso: ${subfloorAff}" · 2 tornillos de carga: ${lineBAff}" piso (${lineBSub}" subpiso)`, `От чернового пола: ${subfloorAff}" · 2 несущих винта: ${lineBAff}" от пола (${lineBSub}" от чернового)`)}
            </div>
            ${floorStatusControlHtml()}
            <div id="ks4StatusStrip" class="status-strip ${statusCls}"><span>${statusTxt}</span></div>
            <div class="status-strip ${dv.run.state === "fits" ? "pass" : (dv.run.state === "over" ? "fail" : "warn")}"><span>${ks4DerivedSpan("run_fit", dv.run.state, ks4RunTxt(dv), false, dv.run.value)}</span></div>
          </div>

          ${markEditorAndListHtml("ks4-live")}

          <div class="key-facts">
            <div class="u4h-info-title">${L("Quick Spec Check", "Resumen Rápido", "Коротко о главном")}</div>
            <div class="u4h-kv-grid">
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Hood Height", "Altura Campana", "Высота вытяжки")}</span><span class="u4h-kv-val">${(() => {
                const band = KS4.counter_h == null || KS4.clr_min == null || KS4.clr_max == null ? null : [fmtFrac(KS4.counter_h + KS4.clr_min), fmtFrac(KS4.counter_h + KS4.clr_max)];
                const bandTxt = band ? band[0] + '"–' + band[1] + '"' : L("unresolved", "sin resolver", "не определено");
                const rng = KV("clr_min") + "–" + KV("clr_max");
                const set = dv.clear.whatIf ? fmtFrac(state.hoodAff) + '" ' + L("what-if", "prueba", "пример") : KV("hood_aff");
                return L(`${bandTxt} AFF (${rng} above burners; set at ${set} AFF${state.floorInstalled ? "" : ` / ${subfloorAff}" subfloor`})`, `${bandTxt} del piso (${rng} sobre hornillas; en ${set} AFF${state.floorInstalled ? "" : ` / ${subfloorAff}" subpiso`})`, `${bandTxt} от пола (${rng} над конфорками; сейчас ${set})`);
              })()}</span><span class="u4h-cut-pill">${KP("clr_min")}–${KP("clr_max")}</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Wood Backing", "Respaldo Madera", "Закладные")}</span><span class="u4h-kv-val">${L(`Short 2×10 at screw line + short 2×6 at ceiling inside ${fmtFrac(hoodIn)}" hood width`, `Bloque corto 2×10 en tornillos + 2×6 al techo dentro de las ${fmtFrac(hoodIn)}"`, `Короткая доска 2×10 по винтам + 2×6 у потолка внутри ${fmtFrac(hoodIn)}"`)}</span><span class="u4h-cut-pill">2×10 + 2×6</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Wall Buildup", "Espesor Muro", "Пирог стены")}</span><span class="u4h-kv-val">${L("1/2\" HardieBacker + tile (~1\" total); set 1-gang hood box 1\" proud of studs", "HardieBacker 1/2\" + azulejo (~1\" total); deja caja 1-gang 1\" al frente", "HardieBacker 1/2\" + плитка (~1\"); выпустите коробку 1-gang на 1\"")}</span><span class="u4h-cut-pill">1" ring</span></div>
            </div>
            <details style="margin-top:8px;"><summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("Manufacturer Manuals & Ceiling Cover Note", "Manuales y Nota de Cubierta al Techo", "Инструкции производителей и кожух у потолка")}</summary><p style="margin:6px 0;">${L(`Stock Zephyr cover reaches ~110"–117" vs ${fmtFrac(ceilIn)}" ceiling; measure leftover gap during test-hang before choosing cover option.`, `La cubierta estándar llega a ~110"–117" frente al techo de ${fmtFrac(ceilIn)}"; mide el hueco en la prueba antes de elegir cubierta.`, `Штатный короб доходит до ~110"–117" при потолке ${fmtFrac(ceilIn)}"; замерьте остаток при примерке.`)}</p>${manualLinksBarHtml()}</details>
          </div>

          ${calcMaterialsBlockHtml("ks4-live", es, {})}
          ${renderSheetPager("ks4-live")}
        </div>
      `;

      function updateKs4Step1Live(newAff) {
        const aff = Math.max(64, Math.min(74, Math.round(newAff)));
        state.hoodAff = aff;
        const hBotY = +(floorY - aff * S).toFixed(1);
        const hTopY = +(hBotY - 10.75 * S).toFixed(1);
        const lbAffNum = aff + (KS4.line_b != null ? KS4.line_b : 9.5625);
        const lbY = +(floorY - lbAffNum * S).toFixed(1);
        const lbBot = Math.max(70, Math.round((lbAffNum - 4.5) * 4) / 4);
        const lbTop = lbBot + 9.25;
        const lTopY = +(floorY - lbTop * S).toFixed(1);
        const lBotY = +(floorY - lbBot * S).toFixed(1);
        const bLow = Math.max(83, Math.ceil(aff + 10.75 + 3));
        const bHigh = bLow + 3;
        const jbY = +(floorY - bHigh * S).toFixed(1);
        const clr = +(aff - counterIn).toFixed(2);
        const dvLive = ks4Derived();
        const ok = dvLive.clear.state === "pass";
        const col = ok ? "#184E77" : "#B42318";

        const poly = document.getElementById("ks4HoodPoly");
        if (poly) poly.setAttribute("points", `${(clX - shroudW / 2).toFixed(1)},${hTopY} ${(clX + shroudW / 2).toFixed(1)},${hTopY} ${hoodX1},${hBotY} ${hoodX0},${hBotY}`);
        const hTxt = document.getElementById("ks4HoodText");
        if (hTxt) hTxt.setAttribute("y", (hBotY - 4).toFixed(1));
        const hHit = document.getElementById("ks4HoodHit");
        if (hHit) { hHit.setAttribute("y", (hTopY - 8).toFixed(1)); hHit.setAttribute("height", (hBotY - hTopY + 24).toFixed(1)); }
        const hGrip = document.getElementById("ks4HoodGrip");
        if (hGrip) {
          const r = hGrip.querySelector("rect"), tx = hGrip.querySelector("text");
          if (r) r.setAttribute("y", (hBotY + 2.5).toFixed(1));
          if (tx) tx.setAttribute("y", (hBotY + 10.3).toFixed(1));
        }
        const sh = document.getElementById("ks4ShroudRect");
        if (sh) sh.setAttribute("height", Math.max(20, hTopY - ceilY).toFixed(1));
        const dt = document.getElementById("ks4DuctRect");
        if (dt) dt.setAttribute("height", Math.max(20, hTopY - ceilY).toFixed(1));
        const scL = document.getElementById("ks4ScrewL"), scR = document.getElementById("ks4ScrewR");
        if (scL) scL.setAttribute("cy", lbY);
        if (scR) scR.setAttribute("cy", lbY);
        const jb = document.getElementById("ks4JboxRect"), jbl = document.getElementById("ks4JboxLine"), jbs = document.getElementById("ks4JboxSub");
        if (jb) jb.setAttribute("y", jbY);
        if (jbl) jbl.setAttribute("y1", (jbY + Number(jboxH) / 2).toFixed(1));
        if (jbs) jbs.textContent = `${bLow}"–${bHigh}" ${L("floor · hidden", "piso · oculta", "пол · скрыта")}`;
        const lbR = document.getElementById("ks4LowerBlkRect"), lbLn = document.getElementById("ks4LowerBlkLine");
        const lbT1 = document.getElementById("ks4LowerBlkTxt1"), lbT2 = document.getElementById("ks4LowerBlkTxt2");
        const lbMid = ((lTopY + lBotY) / 2).toFixed(1);
        if (lbR) { lbR.setAttribute("y", lTopY); lbR.setAttribute("height", (lBotY - lTopY).toFixed(1)); }
        if (lbLn) { lbLn.setAttribute("y1", lbMid); lbLn.setAttribute("y2", lbMid); }
        if (lbT1) lbT1.setAttribute("y", (Number(lbMid) - 1).toFixed(1));
        if (lbT2) { lbT2.setAttribute("y", (Number(lbMid) + 8).toFixed(1)); lbT2.textContent = `${fmtFrac(lbBot)}"–${fmtFrac(lbTop)}" · ${L("1 bay", "1 claro", "1 пролёт")}`; }

        const clL = document.getElementById("ks4ClearLine"), clT = document.getElementById("ks4ClearTopTick"), clB = document.getElementById("ks4ClearBotTick");
        const clTx = document.getElementById("ks4ClearText"), clFl = document.getElementById("ks4ClearFloorText");
        if (clL) { clL.setAttribute("y1", hBotY); clL.setAttribute("stroke", col); }
        if (clT) { clT.setAttribute("y1", hBotY); clT.setAttribute("y2", hBotY); clT.setAttribute("stroke", col); }
        if (clB) clB.setAttribute("stroke", col);
        if (clTx) { clTx.setAttribute("y", ((hBotY + counterY) / 2 - 1).toFixed(1)); clTx.setAttribute("fill", col); clTx.textContent = `≈${clr}" ${L("clear", "libre", "зазор")}`; }
        if (clFl) { clFl.setAttribute("y", ((hBotY + counterY) / 2 + 10).toFixed(1)); clFl.textContent = `${aff}" ${L("what-if", "prueba", "пример")} ${L("floor", "piso", "от пола")}`; }

        const rng = document.getElementById("hoodRange");
        if (rng) rng.value = String(aff);
        const ro = document.getElementById("ks4HoodReadout");
        if (ro) ro.textContent = `${aff}"`;
        const subEl = document.getElementById("ks4SubfloorSummary");
        if (subEl) {
          const sf = fmtFrac(aff + effT);
          const lbA = fmtFrac(lbAffNum);
          const lbS = fmtFrac(lbAffNum + effT);
          subEl.textContent = L(
            `Off bare subfloor: ${sf}" · 2 hanging screws: ${lbA}" off floor (${lbS}" off subfloor)`,
            `Desde subpiso: ${sf}" · 2 tornillos de carga: ${lbA}" piso (${lbS}" subpiso)`,
            `От чернового пола: ${sf}" · 2 несущих винта: ${lbA}" от пола (${lbS}" от чернового)`
          );
        }
        const stEl = document.getElementById("ks4StatusStrip");
        if (stEl) {
          stEl.className = "status-strip " + (dvLive.clear.state === "unresolved" ? "warn" : (ok ? "pass" : "fail"));
          stEl.innerHTML = `<span>${ks4DerivedSpan("hood_clearance", dvLive.clear.state, ks4ClearTxt(dvLive), false, dvLive.clear.value)}</span>`;
        }
        const dh = document.getElementById("ks4HoodDragHandle");
        if (dh) dh.setAttribute("aria-valuenow", String(aff));
      }

      const hoodRangeEl = document.getElementById("hoodRange");
      hoodRangeEl.oninput = (e) => {
        updateKs4Step1Live(Number(e.target.value));
      };
      hoodRangeEl.onchange = () => {
        renderDrawer();
      };

      const hoodDragEl = document.getElementById("ks4HoodDragHandle");
      const ks4SvgEl = document.getElementById("ks4Svg");
      const ks4WrapEl = document.getElementById("ks4SvgWrap");
      if (hoodDragEl && ks4SvgEl) {
        hoodDragEl.addEventListener("pointerdown", (e) => {
          if (ks4WrapEl && ks4WrapEl.classList.contains("drop-target")) return;
          if (e.button !== undefined && e.button !== 0 && e.pointerType === "mouse") return;
          e.preventDefault();
          e.stopPropagation();
          const pointerId = e.pointerId;
          const startAff = state.hoodAff;
          const rect = ks4SvgEl.getBoundingClientRect();
          const pxPerSvgY = (rect.height || 310) / 310;
          const startClientY = e.clientY;
          hoodDragEl.classList.add("is-dragging");
          try { hoodDragEl.setPointerCapture(pointerId); } catch (_) {}
          const blockScroll = (tev) => { if (tev.cancelable) tev.preventDefault(); };
          window.addEventListener("touchmove", blockScroll, { passive: false });

          function onMove(ev) {
            if (ev.pointerId !== pointerId) return;
            const deltaSvgY = (ev.clientY - startClientY) / (pxPerSvgY || 1);
            const deltaIn = -deltaSvgY / S;
            updateKs4Step1Live(startAff + deltaIn);
          }
          function finish(ev) {
            if (ev && ev.pointerId !== pointerId) return;
            hoodDragEl.classList.remove("is-dragging");
            document.removeEventListener("pointermove", onMove);
            document.removeEventListener("pointerup", finish);
            document.removeEventListener("pointercancel", finish);
            window.removeEventListener("touchmove", blockScroll);
            try { if (hoodDragEl.hasPointerCapture && hoodDragEl.hasPointerCapture(pointerId)) hoodDragEl.releasePointerCapture(pointerId); } catch (_) {}
            renderDrawer();
          }
          document.addEventListener("pointermove", onMove);
          document.addEventListener("pointerup", finish);
          document.addEventListener("pointercancel", finish);
        });
        hoodDragEl.addEventListener("keydown", (e) => {
          if (e.key === "ArrowUp" || e.key === "ArrowRight") { e.preventDefault(); updateKs4Step1Live(state.hoodAff + 1); }
          if (e.key === "ArrowDown" || e.key === "ArrowLeft") { e.preventDefault(); updateKs4Step1Live(state.hoodAff - 1); }
        });
      }

      wireFloorStatusControls();
      wireCalcMaterials();
      wireInteractiveSvgMarks("ks4-live", "ks4Svg", "ks4SvgWrap");

    } else if (active.kind === "interactive-sheet-1") {
      toolEl.innerHTML = `
        <span style="font-weight:600;color:var(--ink)">${L("Wood Blocking & Exact Mounting Points", "Respaldos y Puntos de Montaje", "Деревянные закладные и точки крепления")}</span>
        <button class="mini-btn primary" id="exportSheetPdfBtn" type="button">${t("exportPdf")}</button>
      `;
      document.getElementById("exportSheetPdfBtn").onclick = () => {
        triggerBlueprintPdfExport();
      };

      const is2Bay = state.studLayout === "2bay";
      const lowBlkBotAff = Math.max(70, Math.round((lineBAffNum - 4.5) * 4) / 4);
      const lowBlkTopAff = lowBlkBotAff + 9.25; // exact 2x10 height (9-1/4") centered on Line B!
      const lowSub = `${fmtFrac(lowBlkBotAff + effT)}"–${fmtFrac(lowBlkTopAff + effT)}"`;
      const ceilIn2 = Number(state.ceilingHeightIn) || 121.5;
      const upSub = `${fmtFrac(ceilIn2 - 5.5 + effT)}"–${fmtFrac(ceilIn2 + effT)}"`;
      const stockMaxReach = state.hoodAff + 10.75 + 44; // canopy 10-3/4" + stock 44" chimney cover
      const ceilingGap = Math.max(0, +(ceilIn2 - stockMaxReach).toFixed(2));
      const soffitBotAff = +(ceilIn2 - ceilingGap).toFixed(2);

      // Strict 1:1 true scale (scaleX === scaleY === 4.2 px/in) centered at x=190 (C/L = 33" from South)
      // 30" hood = 126px (127..253); 8-5/8" chimney = 36.2px (171.9..208.1); 9-27/32" screws = 41.34px (169.3..210.7)
      // 16" OC stud spacing = 67.2px; 1.5" stud = 6.3px; 2x10 (9-1/4") = 38.85px; 2x6 (5-1/2") = 23.1px
      const S1 = 4.2;
      const ceilY1 = 24.0;
      const y1 = (aff) => +(ceilY1 + (ceilIn2 - aff) * S1).toFixed(1);
      const studs = is2Bay
        ? [119.65, 186.85, 254.05]    // stud dead on C/L -> 2 bays spanning inside 30" hood
        : [86.05, 153.25, 220.45, 287.65]; // centered 14.5" clear bay inside 30" hood
      const blkX0 = is2Bay ? 125.95 : 159.55;
      const blkW = is2Bay ? 128.1 : 60.9;
      const lineBY = y1(lineBAffNum);
      const lowBlkY = y1(lowBlkTopAff);
      const lowBlkH = +(y1(lowBlkBotAff) - lowBlkY).toFixed(1);
      const upBlkH = +(5.5 * S1).toFixed(1);
      const hoodTopY = y1(state.hoodAff + 27);
      const hoodBotY = y1(state.hoodAff);
      const hoodW2 = +(hoodInAll * S1).toFixed(1);
      const hoodX2 = +(190 - hoodW2 / 2).toFixed(1);
      const hoodLblX2 = Math.min(305, +(hoodX2 + hoodW2 + 5).toFixed(1));

      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L("Wood Blocking & Exact Mounting Points", "Respaldos de Madera y Puntos Exactos de Montaje", "Деревянные закладные и точные точки крепления")}</div>
              <div class="sheet-sub">${L(`← South (0") | North → · Strict 1:1 Scale on C/L ${fmtFrac(clFromSouthIn)}" (Zephyr Manual p. 4)`, `← Sur (0") | Norte → · Escala 1:1 real desde centro ${fmtFrac(clFromSouthIn)}" (Manual Zephyr p. 4)`, `← Юг (0") | Север → · Масштаб 1:1 от оси ${fmtFrac(clFromSouthIn)}" (Паспорт Zephyr стр. 4)`)}</div>
            </div>
            <span class="compass">${L(`C/L = ${fmtFrac(clFromSouthIn)}"`, `C/L = ${fmtFrac(clFromSouthIn)}"`, `Ось = ${fmtFrac(clFromSouthIn)}"`)}</span>
          </div>

          ${installStepNavHtml("hood-s1")}
          ${topDragBarHtml()}

          <div class="ks4-svg-wrap" id="s1SvgWrap">
            <svg class="ks4-svg" id="s1Svg" viewBox="0 0 380 296" data-scale-x="4.2" data-scale-y="4.2" xmlns="http://www.w3.org/2000/svg">
              <defs>
                <pattern id="woodHatchS1" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                  <line x1="0" y1="0" x2="0" y2="7" stroke="#A15206" stroke-width="1.3" stroke-opacity="0.48"/>
                </pattern>
              </defs>

              <!-- 16" OC Vertical Wall Studs (1:1 6.3px = 1-1/2") -->
              ${studs.map(sx => `<rect x="${sx.toFixed(1)}" y="${ceilY1}" width="6.3" height="240" fill="#EFE6D8" stroke="#BEA98D" stroke-width="1"/>`).join("")}

              <line x1="16" y1="${ceilY1}" x2="364" y2="${ceilY1}" stroke="#131A22" stroke-width="2"/>
              <text x="190" y="15" text-anchor="middle" font-size="7.5" font-weight="700" font-family="monospace" fill="#184E77">${L(`1:1 SCALE · PLUMB CENTERLINE = ${clF}" FROM SOUTH`, `ESCALA 1:1 · LÍNEA CENTRAL = ${clF}" DESDE ESQUINA SUR`, `МАСШТАБ 1:1 · ОСЬ = ${clF}" ОТ ЮЖНОГО УГЛА`)}</text>
              <line x1="190" y1="${ceilY1}" x2="190" y2="264" stroke="#184E77" stroke-width="1.1" stroke-dasharray="5 3"/>

              <rect data-u4-geom="ks4-chimney"${KS4.chim_w == null ? ' data-u4-unresolved="1"' : ""} x="${(190 - (KS4.chim_w != null ? KS4.chim_w : 8.625) * S1 / 2).toFixed(1)}" y="${ceilY1}" width="${((KS4.chim_w != null ? KS4.chim_w : 8.625) * S1).toFixed(1)}" height="${(hoodBotY - ceilY1).toFixed(1)}" fill="rgba(220,226,233,0.22)" stroke="#6E7D8C" stroke-width="1" stroke-dasharray="3 3"/>
              <text x="213" y="96" font-size="6.8" fill="#485563">${L(`${KS("chim_w")} flue cover`, `cubierta ${KS("chim_w")}`, `кожух ${KS("chim_w")}`)}</text>

              <rect x="${hoodX2}" y="${hoodTopY}" width="${hoodW2}" height="${(hoodBotY - hoodTopY).toFixed(1)}" fill="none" stroke="#131A22" stroke-width="1.1" stroke-dasharray="4 3"/>
              <text x="${hoodLblX2}" y="${(hoodBotY - 12).toFixed(1)}" font-size="6.8" font-weight="700" fill="#131A22">${L(`${fmtFrac(hoodInAll)}" hood width`, `campana ${fmtFrac(hoodInAll)}"`, `вытяжка ${fmtFrac(hoodInAll)}"`)}</text>
              <text x="${hoodLblX2}" y="${(hoodBotY - 3).toFixed(1)}" font-size="6.2" fill="#485563">${L('(blocking inside)', '(madera dentro)', '(доска внутри)')}</text>

              <rect x="${blkX0.toFixed(1)}" y="${ceilY1}" width="${blkW.toFixed(1)}" height="${upBlkH}" fill="url(#woodHatchS1)" stroke="#A15206" stroke-width="1.7"/>
              ${is2Bay ? `<rect x="186.85" y="${ceilY1}" width="6.3" height="${upBlkH}" fill="#EFE6D8" stroke="#BEA98D" stroke-width="1"/>` : ""}
              <rect x="173" y="${ceilY1 + 4}" width="34" height="7" rx="1.5" fill="#184E77"/>
              <circle cx="179" cy="${ceilY1 + 7.5}" r="2" fill="#FFFFFF"/>
              <circle cx="201" cy="${ceilY1 + 7.5}" r="2" fill="#FFFFFF"/>
              <text x="190" y="59" text-anchor="middle" font-size="6.8" font-weight="700" fill="#78350F">${L(`2×6 UPPER BLOCK (${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KS("ceil_h")} AFF · Sub: ${upSub})`, `BLOQUE 2×6 SUP. (${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KS("ceil_h")} AFF · Sub: ${upSub})`, `ВЕРХНЯЯ 2×6 (${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KS("ceil_h")} · Черн.: ${upSub})`)}</text>
              <text x="190" y="69" text-anchor="middle" font-size="6.4" font-family="monospace" fill="#184E77">${L(`Holds ${KS("chim_w")} top flue bracket`, `Soporte superior de ${KS("chim_w")}`, `Верхний кронштейн ${KS("chim_w")}`)}</text>

              <rect data-u4-geom="ks4-low-band"${KS4.low_min == null || KS4.low_max == null ? ' data-u4-unresolved="1"' : ""} x="${blkX0.toFixed(1)}" y="${y1(KS4.low_max != null ? KS4.low_max : 86)}" width="${blkW.toFixed(1)}" height="${(((KS4.low_max != null ? KS4.low_max : 86) - (KS4.low_min != null ? KS4.low_min : 68)) * S1).toFixed(1)}" fill="rgba(161,82,6,0.08)" stroke="#A15206" stroke-width="0.9" stroke-dasharray="3 2"/>
              <text x="20" y="${y1(84.5)}" font-size="6.3" font-weight="700" fill="#78350F">${L(`${KS("low_min")}–${KS("low_max")} AFF spec band`, `Banda ${KS("low_min")}–${KS("low_max")} AFF`, `Зона ${KS("low_min")}–${KS("low_max")}`)}</text>

              <rect id="s1LowBlkRect" x="${blkX0.toFixed(1)}" y="${lowBlkY}" width="${blkW.toFixed(1)}" height="${lowBlkH}" fill="url(#woodHatchS1)" stroke="#A15206" stroke-width="1.8"/>
              ${is2Bay ? `<rect id="s1MidStudLow" x="186.85" y="${lowBlkY}" width="6.3" height="${lowBlkH}" fill="#EFE6D8" stroke="#BEA98D" stroke-width="1"/>` : ""}
              <rect x="58" y="114" width="264" height="14" rx="3" fill="#FFFFFF" fill-opacity="0.95"/>
              <text id="s1LowBlockText" x="190" y="123.5" text-anchor="middle" font-size="6.5" font-weight="700" fill="#78350F">${L(`2×10 LOWER BLOCK: ${fmtFrac(lowBlkBotAff)}"–${fmtFrac(lowBlkTopAff)}" (${KS("low_min")}–${KS("low_max")} band · ${ks4DerivedSpan("lower_band", dv.low.state, dv.low.state === "within" ? "in band" : (dv.low.state === "outside" ? "OUTSIDE band" : "unresolved"), true)} · Sub: ${lowSub})`, `BLOQUE 2×10 INF.: ${fmtFrac(lowBlkBotAff)}"–${fmtFrac(lowBlkTopAff)}" (banda ${KS("low_min")}–${KS("low_max")} · ${ks4DerivedSpan("lower_band", dv.low.state, dv.low.state === "within" ? "en banda" : (dv.low.state === "outside" ? "FUERA de banda" : "sin resolver"), true)} · Sub: ${lowSub})`, `НИЖНЯЯ 2×10: ${fmtFrac(lowBlkBotAff)}"–${fmtFrac(lowBlkTopAff)}" (зона ${KS("low_min")}–${KS("low_max")} · Черн.: ${lowSub})`)}</text>

              <g id="s1ScrewDragHandle" class="u4-drag-ns" data-drag-hood="step2" tabindex="0" role="slider" aria-label="${L('Drag hood hanging screw height', 'Arrastrar altura de tornillos de carga', 'Переместить высоту несущих винтов вытяжки')}" aria-valuemin="66" aria-valuemax="72" aria-valuenow="${Math.max(66, Math.min(72, state.hoodAff))}" transform="translate(0, 0)">
                <rect x="120" y="${lineBY - 14}" width="140" height="48" fill="transparent"/>
                <line x1="128" y1="${lineBY}" x2="252" y2="${lineBY}" stroke="#B42318" stroke-width="1.4" stroke-dasharray="3 2"/>
                <circle class="u4-drag-grip" cx="169.3" cy="${lineBY}" r="5" fill="rgba(180,35,24,0.18)" stroke="#B42318" stroke-width="1.8"/>
                <circle cx="169.3" cy="${lineBY}" r="2" fill="#B42318"/>
                <circle class="u4-drag-grip" cx="210.7" cy="${lineBY}" r="5" fill="rgba(180,35,24,0.18)" stroke="#B42318" stroke-width="1.8"/>
                <circle cx="210.7" cy="${lineBY}" r="2" fill="#B42318"/>

                <line x1="169.3" y1="${lineBY + 15}" x2="210.7" y2="${lineBY + 15}" stroke="#B42318" stroke-width="1.3"/>
                <line x1="169.3" y1="${lineBY + 11}" x2="169.3" y2="${lineBY + 19}" stroke="#B42318" stroke-width="1.3"/>
                <line x1="210.7" y1="${lineBY + 11}" x2="210.7" y2="${lineBY + 19}" stroke="#B42318" stroke-width="1.3"/>
                <rect x="137" y="${lineBY + 19}" width="106" height="14" rx="4" fill="#FEECEB" stroke="#B42318" stroke-width="1.1"/>
                <text x="190" y="${lineBY + 28.5}" text-anchor="middle" font-size="6.6" font-weight="800" font-family="monospace" fill="#B42318">↕ ${L('9-27/32" · DRAG', '9-27/32" · MOVER', '9-27/32" · ТЯНУТЬ')}</text>

                <text x="118" y="${lineBY - 3}" text-anchor="end" font-size="6.8" font-weight="700" fill="#B42318">${L("LEFT SCREW", "TORNILLO IZQ.", "ЛЕВЫЙ ВИНТ")}</text>
                <text x="118" y="${lineBY + 6.5}" text-anchor="end" font-size="6.5" font-family="monospace" fill="#131A22">${L(`${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn - 4.9375)}" S`, `${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn - 4.9375)}" Sur`, `${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn - 4.9375)}" Юг`)}</text>
                <text x="118" y="${lineBY + 15}" text-anchor="end" font-size="6.1" fill="#485563">${L('(C/L − 4-15/16")', '(Eje − 4-15/16")', '(Ось − 4-15/16")')}</text>

                <text x="262" y="${lineBY - 3}" font-size="6.8" font-weight="700" fill="#B42318">${L("RIGHT SCREW", "TORNILLO DER.", "ПРАВЫЙ ВИНТ")}</text>
                <text x="262" y="${lineBY + 6.5}" font-size="6.5" font-family="monospace" fill="#131A22">${L(`${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn + 4.9375)}" S`, `${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn + 4.9375)}" Sur`, `${ap(["left_cab", "range_open"])}${fmtFrac(clFromSouthIn + 4.9375)}" Юг`)}</text>
                <text x="262" y="${lineBY + 15}" font-size="6.1" fill="#485563">${L('(C/L + 4-15/16")', '(Eje + 4-15/16")', '(Ось + 4-15/16")')}</text>
              </g>

              <line x1="${hoodX2}" y1="${hoodBotY}" x2="${(hoodX2 + hoodW2).toFixed(1)}" y2="${hoodBotY}" stroke="#184E77" stroke-width="1.6"/>
              <text id="s1FooterReadout" x="190" y="274" text-anchor="middle" font-size="6.9" font-weight="700" font-family="monospace" fill="#184E77">${L(`HOOD BASE: ${fmtFrac(state.hoodAff)}" AFF · 2 SCREWS: ${lineBAff}" (${lineBSub}" subfloor)`, `BASE CAMPANA: ${fmtFrac(state.hoodAff)}" AFF · 2 TORNILLOS: ${lineBAff}" (${lineBSub}" subpiso)`, `НИЗ ВЫТЯЖКИ: ${fmtFrac(state.hoodAff)}" · 2 ВИНТА: ${lineBAff}" (${lineBSub}" черн.)`)}</text>
              <text x="190" y="286" text-anchor="middle" font-size="6.5" fill="#485563">${L('Flush w/ studs for 1/2" HardieBacker + tile (~1" buildup) · 2-1/2"–3" screws', 'Al ras de postes para HardieBacker 1/2" + azulejo (~1") · tornillos 2-1/2"–3"', 'Заподлицо со стойками под HardieBacker 1/2" + плитку (~1") · винты 2-1/2"–3"')}</text>

              ${svgMarksHtml("hood-s1")}
            </svg>
            ${activePinSteerHtml("hood-s1")}
          </div>

          <div class="ks4-controls">
            <div class="slider-row">
              <label for="s1HoodRange">${L("Chosen hood bottom height:", "Altura elegida (borde inferior):", "Выбранная высота низа вытяжки:")}</label>
              <input id="s1HoodRange" type="range" min="66" max="72" step="1" value="${Math.max(66, Math.min(72, Math.round(state.hoodAff)))}">
              <span id="s1HoodReadout" class="slider-readout">${fmtFrac(state.hoodAff)}" ${L("off floor", "piso", "от пола")}</span>
            </div>
            <div class="slider-row">
              <span>${L("Where the wall studs fall:", "Cómo caen los postes:", "Расположение стоек каркаса:")}</span>
              <div style="display:flex;gap:5px;flex-wrap:wrap">
                <button class="intent-btn ${!is2Bay ? "active" : ""}" data-studs="1bay" type="button">${L('1 bay (~14-1/2")', '1 claro (~14-1/2")', '1 пролёт (~14-1/2")')}</button>
                <button class="intent-btn ${is2Bay ? "active" : ""}" data-studs="2bay" type="button">${L("Stud on center (2 bays)", "Poste al centro (2 claros)", "Стойка по оси (2 пролёта)")}</button>
              </div>
            </div>
            ${floorStatusControlHtml()}
            <div class="status-strip pass" style="flex-direction:column;align-items:flex-start;gap:6px">
              ${isRu() ? `
                <div>
                  <strong>1. Нижняя закладная (2×10) — несёт вес вытяжки:</strong><br>
                  • <b>2 винта:</b> на ${KV("line_b")} выше низа вытяжки → <b>${lineBAff}" от пола</b> (${lineBSub}" от чернового) · шаг 9-27/32" (~5" в каждую сторону от оси)<br>
                  • <b>Доска:</b> горизонтальная вставка 2×10 на высоте <b>${fmtFrac(lowBlkBotAff)}"–${fmtFrac(lowBlkTopAff)}"</b> от пола
                </div>
                <div style="padding-top:4px;border-top:1px dashed rgba(27,107,70,0.28);width:100%">
                  <strong>2. Верхняя закладная (2×6) — держит верх короба:</strong><br>
                  • <b>Доска:</b> вставка 2×6 вплотную к потолку (<b>${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KV("ceil_h")}</b> от пола / ${upSub} от чернового)<br>
                  • <b>Высота кожуха:</b> ${ceilingGap > 0 ? `не хватает ${fmtFrac(ceilingGap)}" до потолка — нужен удлинитель или опуск короба до ${fmtFrac(soffitBotAff)}"` : "штатный телескопический кожух достаёт до потолка"}
                </div>
              ` : (es ? `
                <p style="margin:0"><strong>1. Bloque inferior (2×10):</strong> 2 tornillos a ${KV("line_b")} sobre la base → <b>${lineBAff}" AFF</b> (${lineBSub}" subpiso), a 9-27/32" entre sí; 2×10 de <b>${fmtFrac(lowBlkBotAff)}" a ${fmtFrac(lowBlkTopAff)}"</b> AFF.</p>
                <p style="margin:4px 0 0;padding-top:4px;border-top:1px dashed rgba(27,107,70,0.28);width:100%"><strong>2. Bloque superior (2×6):</strong> 2×6 al techo (<b>${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KV("ceil_h")}</b> AFF / ${upSub} subpiso). ${ceilingGap > 0 ? `Falta ${fmtFrac(ceilingGap)}" — extensión o cajillo a ${fmtFrac(soffitBotAff)}".` : "Cubierta llega al techo."}</p>
              ` : `
                <p style="margin:0"><strong>1. Lower block (2×10):</strong> 2 screws ${KV("line_b")} above hood base → <b>${lineBAff}" AFF</b> (${lineBSub}" subfloor), 9-27/32" apart; set 2×10 from <b>${fmtFrac(lowBlkBotAff)}"–${fmtFrac(lowBlkTopAff)}"</b> AFF.</p>
                <p style="margin:4px 0 0;padding-top:4px;border-top:1px dashed rgba(27,107,70,0.28);width:100%"><strong>2. Upper block (2×6):</strong> 2×6 tight to ceiling (<b>${ap(["ceil_h"])}${fmtFrac(ceilIn2 - 5.5)}"–${KV("ceil_h")}</b> AFF / ${upSub} subfloor). ${ceilingGap > 0 ? `${fmtFrac(ceilingGap)}" gap — add extension or soffit to ${fmtFrac(soffitBotAff)}".` : "Cover reaches ceiling."}</p>
              `)}
            </div>
          </div>

          ${markEditorAndListHtml("hood-s1")}

          <div class="key-facts">
            <div class="u4h-info-title">${L("Mounting Summary", "Resumen de Montaje", "Сводка по креплению")}</div>
            <div class="u4h-kv-grid">
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("2 Hanging Screws", "2 Tornillos Carga", "2 несущих винта")}</span><span class="u4h-kv-val">${L(`${KV("line_b")} above hood bottom (${lineBAff}" at ${fmtFrac(state.hoodAff)}" hood), 4-15/16" left & right of center`, `${KV("line_b")} sobre base (${lineBAff}" para campana a ${fmtFrac(state.hoodAff)}"), 4-15/16" a cada lado`, `${KV("line_b")} выше низа (${lineBAff}"), по 4-15/16" влево и вправо от оси`)}</span><span class="u4h-cut-pill">2×10</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Top Bracket Block", "Bloque Superior", "Верхний брусок")}</span><span class="u4h-kv-val">${L(`Short 2×6 under ${KV("ceil_h")} ceiling (or ${fmtFrac(soffitBotAff)}" drop box) inside ${KV("chim_w")} cover`, `2×6 corto bajo techo ${KV("ceil_h")} (o cajillo ${fmtFrac(soffitBotAff)}") dentro de ${KV("chim_w")}`, `Доска 2×6 под потолком ${KV("ceil_h")} внутри кожуха ${KV("chim_w")}`)}</span><span class="u4h-cut-pill">2×6</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Centerline Datum", "Eje Central", `Ось ${clF}"`)}</span><span class="u4h-kv-val">${L(`Strike plumb line at ${clF}" from South corner; measure both screws from center, never off studs`, `Traza plomo a ${clF}" desde esquina Sur; mide tornillos desde el centro, nunca de postes`, `Отбейте ось ${clF}" от южного угла; отмеряйте винты от оси, не от стоек`)}</span><span class="u4h-cut-pill">${clF}" center</span></div>
            </div>
            <details style="margin-top:8px;"><summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("Manufacturer Manuals", "Manuales de Fábrica", "Инструкции")}</summary>${manualLinksBarHtml()}</details>
          </div>

          ${calcMaterialsBlockHtml("hood-s1", es, { lineBAff })}
          ${renderSheetPager("hood-s1")}
        </div>
      `;

      const s1InitLineBY = lineBY;
      function updateKs4Step2Live(newAff) {
        const aff = Math.max(66, Math.min(72, Math.round(newAff)));
        state.hoodAff = aff;
        const lbNum = aff + (KS4.line_b != null ? KS4.line_b : 9.5625);
        const targetY = y1(lbNum);
        const dy = +(targetY - s1InitLineBY).toFixed(1);
        const gEl = document.getElementById("s1ScrewDragHandle");
        if (gEl) {
          gEl.setAttribute("transform", `translate(0, ${dy})`);
          gEl.setAttribute("aria-valuenow", String(aff));
        }
        const lbA = fmtFrac(lbNum);
        const lbS = fmtFrac(lbNum + effT);
        const lbBot = Math.max(70, Math.round((lbNum - 4.5) * 4) / 4);
        const lbTop = lbBot + 9.25;
        const lSub = `${fmtFrac(lbBot + effT)}"–${fmtFrac(lbTop + effT)}"`;
        const lbR = document.getElementById("s1LowBlkRect");
        if (lbR) { lbR.setAttribute("y", y1(lbTop)); lbR.setAttribute("height", (y1(lbBot) - y1(lbTop)).toFixed(1)); }
        const mSt = document.getElementById("s1MidStudLow");
        if (mSt) { mSt.setAttribute("y", y1(lbTop)); mSt.setAttribute("height", (y1(lbBot) - y1(lbTop)).toFixed(1)); }
        const rng = document.getElementById("s1HoodRange");
        if (rng) rng.value = String(aff);
        const ro = document.getElementById("s1HoodReadout");
        if (ro) ro.textContent = `${aff}" ${L("off floor", "piso", "от пола")}`;
        const lbl = document.getElementById("s1LowBlockText");
        if (lbl) lbl.textContent = L(`2×10 LOWER BLOCK: ${fmtFrac(lbBot)}"–${fmtFrac(lbTop)}" (${KP("low_min")}–${KP("low_max")} band · Sub: ${lSub})`, `BLOQUE 2×10 INF.: ${fmtFrac(lbBot)}"–${fmtFrac(lbTop)}" (banda ${KP("low_min")}–${KP("low_max")} · Sub: ${lSub})`, `НИЖНЯЯ 2×10: ${fmtFrac(lbBot)}"–${fmtFrac(lbTop)}" (зона ${KP("low_min")}–${KP("low_max")} · Черн.: ${lSub})`);
        const ft = document.getElementById("s1FooterReadout");
        if (ft) ft.textContent = L(`HOOD BASE: ${aff}" AFF · 2 SCREWS: ${lbA}" (${lbS}" subfloor)`, `BASE CAMPANA: ${aff}" AFF · 2 TORNILLOS: ${lbA}" (${lbS}" subpiso)`, `НИЗ ВЫТЯЖКИ: ${aff}" · 2 ВИНТА: ${lbA}" (${lbS}" черн.)`);
      }

      const s1RangeEl = document.getElementById("s1HoodRange");
      s1RangeEl.oninput = (e) => updateKs4Step2Live(Number(e.target.value));
      s1RangeEl.onchange = () => renderDrawer();

      const s1DragEl = document.getElementById("s1ScrewDragHandle");
      const s1SvgEl = document.getElementById("s1Svg");
      const s1WrapEl = document.getElementById("s1SvgWrap");
      if (s1DragEl && s1SvgEl) {
        s1DragEl.addEventListener("pointerdown", (e) => {
          if (s1WrapEl && s1WrapEl.classList.contains("drop-target")) return;
          if (e.button !== undefined && e.button !== 0 && e.pointerType === "mouse") return;
          e.preventDefault();
          e.stopPropagation();
          const pointerId = e.pointerId;
          const startAff = Math.max(66, Math.min(72, state.hoodAff));
          const rect = s1SvgEl.getBoundingClientRect();
          const pxPerSvgY = (rect.height || 310) / 310;
          const startClientY = e.clientY;
          s1DragEl.classList.add("is-dragging");
          try { s1DragEl.setPointerCapture(pointerId); } catch (_) {}
          const blockScroll = (tev) => { if (tev.cancelable) tev.preventDefault(); };
          window.addEventListener("touchmove", blockScroll, { passive: false });

          function onMove(ev) {
            if (ev.pointerId !== pointerId) return;
            const deltaSvgY = (ev.clientY - startClientY) / (pxPerSvgY || 1);
            const deltaIn = -deltaSvgY / S1;
            updateKs4Step2Live(startAff + deltaIn);
          }
          function finish(ev) {
            if (ev && ev.pointerId !== pointerId) return;
            s1DragEl.classList.remove("is-dragging");
            document.removeEventListener("pointermove", onMove);
            document.removeEventListener("pointerup", finish);
            document.removeEventListener("pointercancel", finish);
            window.removeEventListener("touchmove", blockScroll);
            try { if (s1DragEl.hasPointerCapture && s1DragEl.hasPointerCapture(pointerId)) s1DragEl.releasePointerCapture(pointerId); } catch (_) {}
            renderDrawer();
          }
          document.addEventListener("pointermove", onMove);
          document.addEventListener("pointerup", finish);
          document.addEventListener("pointercancel", finish);
        });
        s1DragEl.addEventListener("keydown", (e) => {
          if (e.key === "ArrowUp" || e.key === "ArrowRight") { e.preventDefault(); updateKs4Step2Live(state.hoodAff + 1); }
          if (e.key === "ArrowDown" || e.key === "ArrowLeft") { e.preventDefault(); updateKs4Step2Live(state.hoodAff - 1); }
        });
      }

      wireFloorStatusControls();
      wireCalcMaterials();
      document.querySelectorAll("[data-studs]").forEach(b => b.onclick = () => { state.studLayout = b.dataset.studs; renderDrawer(); });
      wireInteractiveSvgMarks("hood-s1", "s1Svg", "s1SvgWrap");

    } else if (active.kind === "interactive-sheet-2") {
      toolEl.innerHTML = `
        <span style="font-weight:600;color:var(--ink)">${L("Vent Duct Tie-In & Exact 15A Box Placement", "Ducto 6\" y Ubicación Exacta 15A", "Воздуховод 6\" и точное место коробки 15А")}</span>
        <button class="mini-btn primary" id="exportSheetPdfBtn" type="button">${t("exportPdf")}</button>
      `;
      document.getElementById("exportSheetPdfBtn").onclick = () => {
        showToast(L("Exporting Vent Duct & 15A Wiring PDF...", "Exportando Ducto y Cableado 15A en PDF...", "Экспорт схемы воздуховода и 15А в PDF…"));
      };

      const jm = state.jboxMode;
      const dm = "roof"; /* Dec 9 [RUL-20261209-01]: straight-up vertical 6" smooth rigid steel pipe through roof ONLY, zero elbows */
      const vr = state.ventRun || {};
      const vBlank = (v) => v === null || v === undefined || v === "";
      const vEnteredFt = (!vBlank(vr.straightFt) && isFinite(Number(vr.straightFt)) && Number(vr.straightFt) > 0) ? Number(vr.straightFt) : null;
      const vBadEntry = !vBlank(vr.straightFt) && vEnteredFt === null;
      const vNomIn = Math.max(48, (Number(ceilInAll) || 121.5) - ((Number(state.hoodAff) || 68) + 10.75) + 9 + 66 + 12);
      const vNomFt = Math.round((vNomIn / 12) * 4) / 4;
      const vActiveFt = vEnteredFt !== null ? vEnteredFt : vNomFt;
      const vSticks5 = Math.max(1, Math.ceil(vActiveFt / 5));
      const vEq = +(vActiveFt + 30).toFixed(2); /* 0 elbows + 30 ft roof cap */
      const vState = vBadEntry ? "incomplete" : (vEq > 100 ? "over" : (vEnteredFt !== null ? "entered" : "planned"));
      const ventStatus = vState === "incomplete" ? {
        cls: "warn",
        text: L("Enter a valid straight vertical length in feet (> 0), or leave blank for the 66\" attic takeoff.",
                "Ingresa un largo vertical recto válido en pies (> 0), o déjalo vacío para el cálculo con ático de 66\".",
                "Введите корректную длину вертикального участка в футах (> 0) или оставьте пустым.")
      } : vState === "over" ? {
        cls: "fail",
        text: L(`Over budget: ${fmtFrac(vEq)} of 100 equivalent ft (${fmtFrac(vActiveFt)} ft straight + 30 ft roof cap, no elbows).`,
                `Excede límite: ${fmtFrac(vEq)} de 100 pies equivalentes (${fmtFrac(vActiveFt)} pies rectos + 30 pies tapa, sin codos).`,
                `Превышение: ${fmtFrac(vEq)} из 100 экв. футов.`)
      } : vState === "entered" ? {
        cls: "pass",
        text: L(`PASS · ${fmtFrac(vActiveFt)} ft straight + 30 ft cap = ${fmtFrac(vEq)}/100 eq. ft · Buy ${vSticks5} × 5-ft sticks (0 elbows).`,
                `CUMPLE · ${fmtFrac(vActiveFt)} pies rectos + 30 pies tapa = ${fmtFrac(vEq)}/100 pies equiv. · Comprar ${vSticks5} × 5' (0 codos).`,
                `НОРМА · ${fmtFrac(vActiveFt)} фут прямо + 30 фут колпак = ${fmtFrac(vEq)}/100 · Купить ${vSticks5} × 5' (0 отводов).`)
      } : {
        cls: "pass",
        text: L(`PASS · ~${fmtFrac(vNomFt)} ft straight (66" attic) + 30 ft cap = ~${fmtFrac(vEq)}/100 eq. ft · Buy ${vSticks5} × 5-ft sticks (0 elbows).`,
                `CUMPLE · ~${fmtFrac(vNomFt)} pies rectos (ático 66") + 30 pies tapa = ~${fmtFrac(vEq)}/100 equiv. · Comprar ${vSticks5} × 5' (0 codos).`,
                `НОРМА · ~${fmtFrac(vNomFt)} фут прямо (чердак 66") + 30 фут колпак = ~${fmtFrac(vEq)}/100 · Купить ${vSticks5} × 5'.`)
      };
      const ventClause = ks4Input.ventRoute
        ? (state.lang === "es" ? ks4Input.ventRoute.es : ks4Input.ventRoute.en)
        : L("Run a continuous straight-up 6\" smooth rigid galvanized steel pipe vertically from the Savona's top outlet through the existing 6\" ceiling hole (121-1/2\" AFF), straight across the recorded 66\" (5 ft 6 in) clear attic cavity, and out through a flashed 6\" metal roof cap with backdraft damper — no elbows. Keep the former left-chase kitchen duct completely separate. The painted rectangular ceiling box closes the top cover gap; its color and taped post-raise height remain open.",
            "Llevar un tubo recto vertical continuo de acero galvanizado rígido liso de 6\" desde la salida superior de la Savona por el hoyo existente de 6\" en el plafón (121-1/2\" AFF), cruzando recto el ático registrado de 66\" (5 pies 6 pulg.) de altura libre, hasta una tapa metálica de azotea de 6\" con compuerta — sin codos. Mantener separado el ducto viejo del cajón izquierdo.",
            "Прямой вертикальный гладкий оцинкованный воздуховод Ø6\" от верхнего патрубка Savona через отверстие 6\" в потолке (121-1/2\"), чердак 66\" (5' 6\") и кровельный колпак Ø6\" с обратным клапаном — без отводов.");
      const koDir = state.koSide === "south" ? -1 : 1;
      const sideLabel = state.koSide === "south"
        ? L(`Left (South · ${koSouthIn}")`, `Izq. (Sur · ${koSouthIn}")`, `Слева (Юг · ${koSouthIn}")`)
        : L(`Right (North · ${koNorthIn}")`, `Der. (Norte · ${koNorthIn}")`, `Справа (Север · ${koNorthIn}")`);

      // TOP-DOWN TRUE-SCALE CUTAWAY OF 8-5/8" W x 7-1/2" D CASING (12 px/in!)
      // Wall finish plane y = 40; Casing width = 8.625 * 12 = 103.5px (138.2..241.8); Casing depth = 7.5 * 12 = 90px (40..130)
      // 6" Round Vent Pipe centered at x=190, cy=85 (radius 36px -> 9px = 3/4" off back wall, 9px = 3/4" from front of casing)
      const boxCx = +(190 + koDir * (2.25 * 12)).toFixed(1); // ±27px -> 163 or 217
      const box4x4X = koDir > 0 ? 226 : (154 - 48); // beside 6" pipe (190±36) -> visibly sticks 32px (2-11/16") OUTSIDE 138..242 casing!

      let boxSvg = "";
      let boxStatus = { cls: "pass", text: "" };
      if (jm === "oem1gang") {
        boxSvg = `
          <rect x="${(boxCx - 12).toFixed(1)}" y="18" width="24" height="22" fill="#E5F4EC" stroke="#1B6B46" stroke-width="1.8"/>
          <rect x="${(boxCx - 16.5).toFixed(1)}" y="38" width="33" height="4" fill="#1B6B46"/>
          <path d="M ${boxCx} 42 L ${boxCx} 51 L ${koDir > 0 ? boxCx - 6 : boxCx + 6} 55" fill="none" stroke="#1B6B46" stroke-width="2.4" stroke-linecap="round"/>
          <text x="${boxCx}" y="31" text-anchor="middle" font-size="6.8" font-weight="700" fill="#1B6B46">2"×3"</text>
          <text x="${koDir > 0 ? 248 : 132}" y="54" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="7.2" font-weight="700" fill="#1B6B46">${(dv.hoodModel === "reconciled" ? "✓ " : "? ") + L("1-GANG HARDWIRE", "1-GANG DIRECTO", "1-GANG НАПРЯМУЮ")}</text>
          <text x="${koDir > 0 ? 248 : 132}" y="64" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.6" font-family="monospace" fill="#131A22">${boxAp}${boxLowAff}"–${boxHighAff}" ${L("floor", "piso", "пол")} · ${koFromSouth}</text>
          <text x="${koDir > 0 ? 248 : 132}" y="73" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.4" fill="#1B6B46">${L('11/16" inside · clears pipe', '11/16" oculta · libra tubo', 'скрыта на 11/16" · мимо трубы')}</text>
        `;
        /* The model fit (2"×3" box inside the casing) is independent; the vertical placement follows the derived band. */
        boxStatus = dv.box.state === "within" ? {
          cls: "pass",
          text: L(
            `PASS · 1-gang box (2"×3", 2-3/4" cover + 90° whip) at ${boxLowAff}"–${boxHighAff}" off floor, ${koFromSouth} from South — hidden 11/16" inside ${KP("chim_w")} casing`,
            `OK · Caja 1-gang (2"×3") a ${boxLowAff}"–${boxHighAff}" del piso, ${koFromSouth} del Sur — oculta 11/16" dentro de ${KP("chim_w")} y libra el ducto`,
            `НОРМА · Коробка 1-gang (2"×3", угловой ввод 90°) на ${boxLowAff}"–${boxHighAff}" от пола (${koFromSouth} от Юга) — полностью скрыта внутри кожуха ${KP("chim_w")}`
          )
        } : (dv.box.state === "outside" ? {
          cls: "fail",
          text: L(
            `CHECK · 1-gang box (2"×3") fits inside the ${KP("chim_w")} casing, but ${boxLowAff}"–${boxHighAff}" off floor is outside the hood's box band (${KV("box_min")}–${KV("box_max")}) — resolve the hood height or box position first`,
            `REVISAR · La caja 1-gang (2"×3") cabe dentro de ${KP("chim_w")}, pero ${boxLowAff}"–${boxHighAff}" del piso queda fuera de la banda de la campana (${KV("box_min")}–${KV("box_max")}) — resuelve la altura de la campana o la caja primero`,
            `ПРОВЕРИТЬ · Коробка 1-gang помещается в кожух ${KP("chim_w")}, но ${boxLowAff}"–${boxHighAff}" вне зоны (${KV("box_min")}–${KV("box_max")})`
          )
        } : {
          cls: "warn",
          text: L(
            `UNRESOLVED · 1-gang box (2"×3") fits inside the ${KP("chim_w")} casing; its height is not set yet (drawn at ≈${boxLowAff}"–${boxHighAff}" nominal) because the hood height or the box band is unknown — measure before setting the box`,
            `SIN RESOLVER · La caja 1-gang (2"×3") cabe dentro de ${KP("chim_w")}; su altura aún no se fija (dibujada a ≈${boxLowAff}"–${boxHighAff}" nominal) porque falta la altura de la campana o la banda — mide antes de poner la caja`,
            `НЕ ОПРЕДЕЛЕНО · Коробка 1-gang помещается в кожух ${KP("chim_w")}; высота ещё не задана (≈${boxLowAff}"–${boxHighAff}" номинально)`
          )
        });
      } else if (jm === "outlet1gang") {
        boxSvg = `
          <rect x="${(boxCx - 12).toFixed(1)}" y="18" width="24" height="22" fill="#FDF2E4" stroke="#A15206" stroke-width="1.8"/>
          <rect x="${(boxCx - 16.5).toFixed(1)}" y="38" width="33" height="4" fill="#A15206"/>
          <rect x="${(boxCx - 6).toFixed(1)}" y="42" width="12" height="12" rx="2" fill="#F5B461" stroke="#A15206" stroke-width="1.2"/>
          <text x="${boxCx}" y="31" text-anchor="middle" font-size="6.3" font-weight="700" fill="#A15206">${L("REC", "REC", "РОЗ.")}</text>
          <text x="${koDir > 0 ? 248 : 132}" y="54" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="7.1" font-weight="700" fill="#A15206">${L("⚠ RECESSED OUTLET", "⚠ CONTACTO EMPOTRADO", "⚠ УТОПЛЕННАЯ РОЗЕТКА")}</text>
          <text x="${koDir > 0 ? 248 : 132}" y="64" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.5" fill="#78350F">${L("Needs clock-recess + flat plug", "Solo tipo reloj + clavija plana", "Только утопленная + плоская вилка")}</text>
          <text x="${koDir > 0 ? 248 : 132}" y="73" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.4" fill="#485563">${L("Savona ships hardwired (p. 3)", "Viene directa de fábrica (p. 3)", "Savona идёт под прямой провод")}</text>
        `;
        boxStatus = {
          cls: "fail",
          text: L(
            "NOTE · Zephyr Savona ships hardwired (Manual p. 3, no cord). Only use a recessed clock outlet + flat right-angle plug if adding a cord kit.",
            "AVISO · La Zephyr Savona viene para conexión directa (sin clavija); solo cabe un contacto empotrado tipo reloj con clavija plana",
            "ВНИМАНИЕ · Вытяжка Zephyr Savona подключается напрямую кабелем (стр. 3 паспорта, без вилки); стандартная вилка упрётся в трубу."
          )
        };
      } else if (jm === "box4x4") {
        boxSvg = `
          <rect x="${box4x4X}" y="18" width="48" height="22" fill="#FEECEB" stroke="#B42318" stroke-width="2"/>
          <rect x="${box4x4X}" y="38" width="48" height="6" fill="#B42318"/>
          <text x="${box4x4X + 24}" y="32" text-anchor="middle" font-size="7.0" font-weight="700" fill="#B42318">${L('4"×4" BOX', 'CAJA 4"×4"', 'КОРОБ 4"×4"')}</text>
          <text x="${koDir > 0 ? 279 : 101}" y="54" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="7.2" font-weight="700" fill="#B42318">${L('✗ STICKS OUT 2-11/16"!', '✗ SALE 2-11/16"!', '✗ TORЧИТ НА 2-11/16"!')}</text>
          <text x="${koDir > 0 ? 279 : 101}" y="64" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.6" fill="#B42318">${(() => { const d6 = KS4.duct_d != null ? KS4.duct_d : 6, sum = d6 + 4; return L(`${KS("duct_d")} + 4" = ${fmtFrac(sum)}" ${sum > (KS4.chim_w || 0) ? ">" : "≤"} ${KS("chim_w")} casing`, `${KS("duct_d")} + 4" = ${fmtFrac(sum)}" ${sum > (KS4.chim_w || 0) ? ">" : "≤"} ${KS("chim_w")}`, `${KS("duct_d")} + 4" = ${fmtFrac(sum)}" ${sum > (KS4.chim_w || 0) ? ">" : "≤"} ${KS("chim_w")}`); })()}</text>
          <text x="${koDir > 0 ? 279 : 101}" y="74" text-anchor="${koDir > 0 ? 'start' : 'end'}" font-size="6.5" fill="#78350F">${L("Exposed on tile wall!", "¡Queda visible en azulejo!", "Вылезает наружу на плитку!")}</text>
        `;
        boxStatus = {
          cls: "fail",
          text: L(
            `FAIL · A 4"×4" box beside the ${KP("duct_d")} pipe needs ${fmtFrac((KS4.duct_d || 6) + 4)}" width (> ${KP("chim_w")} casing) — it sticks out onto the visible wall tile!`,
            `FALLA · Caja 4"×4" al lado del ducto de ${KP("duct_d")} suma ${fmtFrac((KS4.duct_d || 6) + 4)}" (> ${KP("chim_w")}) y sobresale sobre el azulejo visible`,
            `ОШИБКА · Коробка 4"×4" рядом с трубой ${KP("duct_d")} требует ${fmtFrac((KS4.duct_d || 6) + 4)}" (> ${KP("chim_w")}) и торчит наружу на плитку!`
          )
        };
      } else {
        boxSvg = `
          <rect x="178" y="18" width="24" height="22" fill="#FEECEB" stroke="#B42318" stroke-width="2"/>
          <rect x="174" y="38" width="32" height="14" fill="rgba(180,35,24,0.45)" stroke="#B42318" stroke-width="1.6"/>
          <text x="190" y="31" text-anchor="middle" font-size="6.6" font-weight="700" fill="#B42318">${L("CLASH", "CHOQUE", "УДАР")}</text>
          <text x="248" y="54" font-size="7.2" font-weight="700" fill="#B42318">${L('✗ HITS 6" PIPE!', '✗ CHOCA CON TUBO 6"!', '✗ УПИРАЕТСЯ В ТРУБУ 6"!')}</text>
          <text x="248" y="64" font-size="6.6" fill="#B42318">${L('Only 3/4" behind pipe', 'Solo 3/4" atrás del tubo', 'Всего 3/4" за трубой')}</text>
          <text x="248" y="74" font-size="6.5" fill="#78350F">${L("Cover blocked by duct", "Tapa bloqueada por ducto", "Крышка перекрыта воздуховодом")}</text>
        `;
        boxStatus = {
          cls: "fail",
          text: L(
            "CLASH · Centering a box on center behind the 6\" pipe leaves < 1\" wall gap and blocks cover access.",
            "CHOQUE · Centrar la caja detrás del tubo de 6\" deja menos de 1\" de hueco y bloquea el acceso a la tapa",
            "ПЕРЕСЕЧЕНИЕ · Коробка строго по оси за трубой 6\" оставляет зазор менее 1\" и блокирует доступ к крышке."
          )
        };
      }

      const overallFail = boxStatus.cls === "fail" || dv.hoodModel !== "reconciled";
      const overallWarn = !overallFail && boxStatus.cls === "warn";
      if (dv.hoodModel !== "reconciled") boxStatus.text = ks4ModelNote(dv)[0];
      boxStatus.text = ks4DerivedSpan("hood_model", dv.hoodModel, boxStatus.text, false);
      const finalStatusTxt = boxStatus.text;

      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L("Step 3 — Roof Vent Route & Exact 15A Box Placement", "Paso 3 — Ducto a la Azotea y Caja Eléctrica 15A", "Шаг 3 — Вытяжка через кровлю и коробка питания 15А")}</div>
              <div class="sheet-sub">${L(`True-proportion ${KV("chim_w")}×${KV("chim_d")} casing cutaway (top) + dedicated roof exhaust route, schematic (bottom)`, `Corte en proporción real de cubierta ${KV("chim_w")}×${KV("chim_d")} (arriba) + ducto exclusivo a la azotea, esquemático (abajo)`, "Горизонтальный разрез кожуха 8-5/8\"×7-1/2\" (сверху) + отдельный воздуховод через кровлю, схема (снизу)")}</div>
            </div>
            <span class="compass">${KV("chim_w")} × ${KV("chim_d")}</span>
          </div>

          ${installStepNavHtml("hood-s2")}
          ${topDragBarHtml()}

          <div class="ks4-svg-wrap" id="s2SvgWrap">
            <svg class="ks4-svg" id="s2Svg" viewBox="0 0 380 310" xmlns="http://www.w3.org/2000/svg">
              <text x="16" y="13" font-size="7.2" font-weight="700" font-family="monospace" fill="#184E77">${L(`TOP-DOWN VIEW INSIDE CHIMNEY CASING (TRUE PROPORTION: ${KS("chim_w")} W × ${KS("chim_d")} D)`, `VISTA SUPERIOR CUBIERTA CHIMENEA (PROPORCIÓN REAL: ${KS("chim_w")} × ${KS("chim_d")})`, 'ВИД СВЕРХУ ВНУТРИ КОЖУХА ВЫТЯЖКИ (МАСШТАБ 1:1: 8-5/8" × 7-1/2")')}</text>
              <rect x="20" y="18" width="340" height="22" fill="#F4F6F9" stroke="#C2CCD6" stroke-width="1"/>
              <line x1="20" y1="40" x2="360" y2="40" stroke="#131A22" stroke-width="2.2"/>
              <text x="26" y="32" font-size="6.5" fill="#485563">${L('STUDS + 1/2" HARDIEBACKER + TILE (~1")', 'POSTES + HARDIEBACKER 1/2" + AZULEJO (~1")', 'СТОЙКИ + HARDIEBACKER 1/2" + ПЛИТКА (~1")')}</text>
              <text x="354" y="32" text-anchor="end" font-size="6.5" fill="#485563">${L("(← South | North →)", "(← Sur | Norte →)", "(← Юг | Север →)")}</text>

              <rect data-u4-geom="ks4-casing"${KS4.chim_w == null || KS4.chim_d == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : ""} x="${(190 - (KS4.chim_w != null ? KS4.chim_w : 8.625) * 6).toFixed(1)}" y="40" width="${((KS4.chim_w != null ? KS4.chim_w : 8.625) * 12).toFixed(1)}" height="${((KS4.chim_d != null ? KS4.chim_d : 7.5) * 12).toFixed(1)}" fill="rgba(220,226,233,0.38)" stroke="#131A22" stroke-width="1.8"/>
              <line x1="190" y1="18" x2="190" y2="144" stroke="#184E77" stroke-width="0.9" stroke-dasharray="4 3"/>
              <text x="190" y="143" text-anchor="middle" font-size="7.1" font-weight="700" font-family="monospace" fill="#131A22">${L(`← ${KS("chim_w")} STAINLESS CASING (${KS("chim_d")} DEEP) →`, `← CUBIERTA INOX ${KS("chim_w")} (${KS("chim_d")} FONDO) →`, '← НЕРЖ. КОЖУХ 8-5/8" (ГЛУБИНА 7-1/2") →')}</text>

              <circle data-u4-geom="ks4-pipe" cx="190" cy="${(40 + (KS4.chim_d != null ? KS4.chim_d : 7.5) * 6).toFixed(1)}" r="${((KS4.duct_d != null ? KS4.duct_d : 6) * 6).toFixed(1)}" fill="${dm === 'flex' ? '#FEECEB' : '#E6F0F8'}" stroke="${dm === 'flex' ? '#B42318' : '#184E77'}" stroke-width="2" stroke-dasharray="${dm === 'flex' ? '5 3' : 'none'}"/>
              <text x="190" y="83" text-anchor="middle" font-size="7.8" font-weight="700" fill="${dm === 'flex' ? '#B42318' : '#184E77'}">${L(`${KS("duct_d")} VENT`, `DUCTO ${KS("duct_d")}`, `ТРУБА ${KS("duct_d")}`)}</text>
              <text x="190" y="93" text-anchor="middle" font-size="6.6" fill="#485563">${L("DEAD CENTER", "AL CENTRO", "СТРОГО ПО ОСИ")}</text>
              <text x="190" y="102" text-anchor="middle" font-size="6.3" font-family="monospace" fill="#485563">${L(`(Center = ${fmtFrac(clFromSouthIn)}")`, `(Centro = ${fmtFrac(clFromSouthIn)}")`, `(Ось = ${fmtFrac(clFromSouthIn)}")`)}</text>

              <text x="133" y="90" text-anchor="end" font-size="6.6" fill="#485563">${L('1-5/16" flat', '1-5/16" libre', '1-5/16" сбоку')}</text>
              <text x="133" y="99" text-anchor="end" font-size="6.4" fill="#485563">${L("side gap", "por lado", "до борта")}</text>

              ${boxSvg}

              <line x1="16" y1="156" x2="364" y2="156" stroke="#C2CCD6" stroke-width="1" stroke-dasharray="4 3"/>

              <text x="16" y="166" font-size="7.0" font-weight="700" font-family="monospace" fill="#184E77">${L("STRAIGHT-UP ROOF EXHAUST ROUTE (NO ELBOWS · 66\" RECORDED ATTIC · READ BOTTOM-UP)", "DUCTO RECTO VERTICAL A LA AZOTEA (SIN CODOS · ÁTICO 66\" · DE ABAJO ARRIBA)", "ПРЯМОЙ ВЕРТИКАЛЬНЫЙ ВЫХОД ЧЕРЕЗ КРОВЛЮ (БЕЗ ОТВОДОВ · ЧЕРДАК 66\")")}</text>

              <defs><pattern id="ks4RoofDeck" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" fill="none" stroke="#AAB5B7" stroke-width="0.8"/></pattern></defs>
              <line x1="20" y1="188" x2="232" y2="188" stroke="#344E55" stroke-width="2.4"/>
              <rect x="20" y="189" width="212" height="5" fill="url(#ks4RoofDeck)"/>
              <text x="22" y="185" font-size="6.2" font-weight="700" fill="#485563">${L("FLAT ROOF · match flashing", "AZOTEA PLANA · tapajuntas", "ПЛОСКАЯ КРОВЛЯ · примыкание")}</text>
              <text x="22" y="210" font-size="6.3" font-weight="700" fill="#0B6154">${L('66" ATTIC (5\' 6")', 'ÁTICO 66" (5\' 6")', 'ЧЕРДАК 66" (5\' 6")')}</text>
              <text x="22" y="219" font-size="5.9" fill="#485563">${L("clear cavity height", "altura libre registrada", "чистая высота")}</text>
              <line x1="20" y1="238" x2="232" y2="238" stroke="#131A22" stroke-width="2"/>
              <text x="22" y="235" font-size="6.2" font-weight="700" fill="#485563">${L(`CEILING ${fmtFrac(ceilInAll)}"`, `TECHO ${fmtFrac(ceilInAll)}"`, `ПОТОЛОК ${fmtFrac(ceilInAll)}"`)}</text>

              <rect x="128" y="194" width="16" height="86" fill="#EFECE6" stroke="#6E7D8C" stroke-width="1.4" stroke-dasharray="4 2"/>
              <text x="122" y="256" text-anchor="end" font-size="6.6" font-weight="700" fill="#485563">${L("Old kitchen", "Ducto viejo", "Старый")}</text>
              <text x="122" y="265" text-anchor="end" font-size="6.4" fill="#485563">${L("duct: separate", "aparte", "воздуховод")}</text>
              <text x="122" y="274" text-anchor="end" font-size="6.1" fill="#A15206">${L("trace & cap separate", "trazar y tapar aparte", "заглушить отдельно")}</text>
              <text x="162" y="222" text-anchor="middle" font-size="9" font-weight="700" fill="#B42318">✕</text>
              <text x="162" y="231" text-anchor="middle" font-size="5.8" fill="#B42318">${L("no link", "sin unir", "не соед.")}</text>

              <rect x="170" y="238" width="40" height="14" fill="#FFFBEB" stroke="#9C682C" stroke-width="1.3" stroke-dasharray="3 2"/>
              <rect x="185.5" y="252" width="9" height="32" fill="#DCE2E9" stroke="#131A22" stroke-width="1"/>
              <!-- Solid Straight-Up Vertical 6" Smooth Rigid Galvanized Pipe (Zero Elbows) -->
              <path d="M 184 284 L 184 180 L 196 180 L 196 284 Z" fill="#CBE7E1" stroke="#0B6154" stroke-width="2"/>
              <!-- Couplings & Attic Straps -->
              <line x1="182" y1="205" x2="198" y2="205" stroke="#B86B11" stroke-width="1.8"/>
              <line x1="182" y1="248" x2="198" y2="248" stroke="#B86B11" stroke-width="1.8"/>
              <line x1="175" y1="199" x2="205" y2="199" stroke="#0B6154" stroke-width="1.8"/>
              <line x1="175" y1="231" x2="205" y2="231" stroke="#0B6154" stroke-width="1.8"/>
              <path d="M 176 182 L 176 177 L 190 170 L 204 177 L 204 182 Z" fill="#D5E5E2" stroke="#102E29" stroke-width="1.8"/>
              <path d="M 170 188 L 210 188" stroke="#9C682C" stroke-width="2.6"/>

              <polygon points="${(190 - hoodInAll * 1.2).toFixed(1)},284 ${(190 + hoodInAll * 1.2).toFixed(1)},284 ${(190 + hoodInAll * 1.2 + 10).toFixed(1)},298 ${(190 - hoodInAll * 1.2 - 10).toFixed(1)},298" fill="#DCE2E9" stroke="#131A22" stroke-width="1.4"/>
              <text x="190" y="294" text-anchor="middle" font-size="6.8" font-weight="700" fill="#131A22">${L(`ZEPHYR ${fmtFrac(hoodInAll)}" HOOD`, `CAMPANA ZEPHYR ${fmtFrac(hoodInAll)}"`, `ВЫТЯЖКА ZEPHYR ${fmtFrac(hoodInAll)}"`)}</text>

              <g font-size="6.5">
                <line x1="205" y1="177" x2="238" y2="177" stroke="#5C6B72" stroke-width="0.8"/>
                <text x="241" y="176" font-weight="700" fill="#0B6154">${L("6\" metal roof cap + damper", "Tapa metálica 6\" + compuerta", "Колпак Ø6\" + клапан")}</text>
                <text x="241" y="184" fill="#485563">${L("flashed to flat-roof membrane", "impermeabilizada a azotea", "примыкание к мембране")}</text>
                <line x1="197" y1="212" x2="238" y2="205" stroke="#5C6B72" stroke-width="0.8"/>
                <text x="241" y="203" font-weight="700" fill="#0B6154">${L("Straight 6\" rigid steel pipe", "Tubo rígido liso 6\" recto", "Прямая жёсткая труба Ø6\"")}</text>
                <text x="241" y="211" font-weight="700" fill="#1B6B46">${L(`NO ELBOWS · buy ${vSticks5} × 5-ft sticks`, `SIN CODOS · ${vSticks5} tramos de 5'`, `БЕЗ ОТВОДОВ · ${vSticks5} шт. по 5'`)}</text>
                <text x="241" y="219" fill="#485563">${L("strap to joists (0 roof screws)", "fijar a vigas (0 pijas a techo)", "хомуты к балкам")}</text>
                <line x1="210" y1="244" x2="238" y2="241" stroke="#5C6B72" stroke-width="0.8"/>
                <text x="241" y="240" font-weight="700" fill="#9C682C">${L("Painted ceiling box", "Caja pintada al plafón", "Окрашенный короб")}</text>
                <text x="241" y="248" fill="#485563">${L("tape post-raise gap · firestop ring", "medir tras subir · sello fuego", "замер зазора · огнезащита")}</text>
                <text x="241" y="256" fill="#A15206">${L("6\" ceiling hole drilled (check plumb)", "hoyo 6\" hecho (ver plomada)", "отверстие 6\" (отвес)")}</text>
                <line x1="196" y1="272" x2="238" y2="272" stroke="#5C6B72" stroke-width="0.8"/>
                <text x="241" y="271" font-weight="700" fill="#131A22">${L(`${KS("duct_d")} vertical outlet`, `Salida vertical ${KS("duct_d")}`, `Вертикальный патрубок ${KS("duct_d")}`)}</text>
                <text x="241" y="279" fill="#485563">${L("Zephyr ZSA-E30AS · Circuit #7", "Zephyr ZSA-E30AS · Circuito #7", "Zephyr ZSA-E30AS · Линия #7")}</text>
              </g>

              ${svgMarksHtml("hood-s2")}
            </svg>
            ${activePinSteerHtml("hood-s2")}
          </div>

          <div class="ks4-controls">
            <div class="slider-row" style="flex-wrap:wrap">
              <span>${L("15A Box / Outlet (Circuit #7):", "Caja 15A / contacto (Circuito #7):", "Коробка питания 15А (Линия #7):")}</span>
              <div style="display:flex;gap:4px;flex-wrap:wrap">
                <button class="intent-btn ${jm === 'oem1gang' ? 'active' : ''}" data-jbox="oem1gang" type="button">${L("1-Gang Hardwire (OEM)", "1-Gang Directo (Ideal)", "1-Gang напрямую (норма)")}</button>
                <button class="intent-btn ${jm === 'outlet1gang' ? 'active' : ''}" data-jbox="outlet1gang" type="button">${L("Recessed Outlet", "Contacto Empotrado", "Утопленная розетка")}</button>
                <button class="intent-btn ${jm === 'box4x4' ? 'active' : ''}" data-jbox="box4x4" type="button">${L('4"×4" Beside Duct', '4"×4" Al Lado', 'Коробка 4"×4" сбоку')}</button>
                <button class="intent-btn ${jm === 'centerClash' ? 'active' : ''}" data-jbox="centerClash" type="button">${L("Centered Behind Duct", "Centrada Atrás", "По центру за трубой")}</button>
              </div>
            </div>
            <div class="slider-row" style="flex-wrap:wrap">
              <span>${L("Hood knockout side (check carton):", "Lado del orificio eléctrico (ver caja):", "Сторона ввода кабеля на вытяжке:")}</span>
              <div style="display:flex;gap:5px;flex-wrap:wrap">
                <button class="intent-btn ${state.koSide === 'south' ? 'active' : ''}" data-koside="south" type="button">${L(`Left / South (${koSouthIn}")`, `Izq. / Sur (${koSouthIn}")`, `Слева / Юг (${koSouthIn}")`)}</button>
                <button class="intent-btn ${state.koSide === 'north' ? 'active' : ''}" data-koside="north" type="button">${L(`Right / North (${koNorthIn}")`, `Der. / Norte (${koNorthIn}")`, `Справа / Север (${koNorthIn}")`)}</button>
              </div>
            </div>
            <div class="slider-row" style="flex-wrap:wrap">
              <span>${L("Straight-up 6\" roof pipe (no elbows):", "Tubo recto 6\" a azotea (sin codos):", "Прямая труба Ø6\" через кровлю (без отводов):")}</span>
              <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:12px">
                <label>${L("Field straight ft (optional override)", "Pies rectos medidos (opcional)", "Прямые футы (опц.)")} <input id="ventStraightFt" type="number" min="1" step="0.25" inputmode="decimal" placeholder="${fmtFrac(vNomFt)}" style="width:5.4em" value="${vr.straightFt == null ? "" : ks4Esc(vr.straightFt)}"></label>
                <span style="color:var(--ink-2)">${L("0 elbows + 30 ft roof cap (100 eq. ft max)", "0 codos + 30 pies tapa (máx. 100 pies equiv.)", "0 отводов + 30 фут колпак (макс. 100)")}</span>
              </div>
            </div>
            <div class="status-strip ${ventStatus.cls}" data-ks4-vent-status="${vState}">
              <span>${ventStatus.text}</span>
            </div>
            <div class="status-strip ${overallFail ? "fail" : (overallWarn ? "warn" : "pass")}">
              <span>${finalStatusTxt}</span>
            </div>
          </div>

          <div class="key-facts" data-ks4-vent-route="${ks4Input.ventRoute ? "plan-data" : "built-in"}">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <div class="u4h-info-title">${L("Straight-Up Roof Exhaust (No Elbows)", "Salida Recta por Azotea (Sin Codos)", "Прямой выход через кровлю (Без отводов)")}</div>
              <div style="display:flex;gap:6px;flex-wrap:wrap">
                <a class="mini-btn primary" href="../kitchen-hood-exhaust/index.html" style="text-decoration:none">${L("🧭 Vent & Roof Interactive Plan →", "🧭 Plan Interactivo Ducto y Azotea →", "🧭 Интерактивный план вытяжки →")}</a>
                <a class="mini-btn" href="${L("../kitchen-hood-exhaust/guided-en.pdf", "../kitchen-hood-exhaust/guided-es.pdf", "../kitchen-hood-exhaust/guided-en.pdf")}" target="_blank" rel="noopener" style="text-decoration:none">${L("📘 Guided PDF (4 pp)", "📘 Guía PDF (4 pp)", "📘 Гид PDF (4 стр.)")}</a>
                <a class="mini-btn" href="${L("../kitchen-hood-exhaust/builder-en.pdf", "../kitchen-hood-exhaust/builder-es.pdf", "../kitchen-hood-exhaust/builder-en.pdf")}" target="_blank" rel="noopener" style="text-decoration:none">${L("📄 Builder PDF (5 pp)", "📄 Obra PDF (5 pp)", "📄 План PDF (5 стр.)")}</a>
              </div>
            </div>
            <p style="margin:6px 0;font-size:12.5px;line-height:1.45" data-ks4-hood-field-status="reported">${L("Straight 6\" pipe across 66\" attic through 8\"–12\" tall cone & gooseneck cap — no elbows (3 × 5-ft sticks).", "Tubo recto 6\" por ático 66\", cono alto 8\"–12\" y gorro alto — sin codos (3 tramos de 5').", "Прямая труба Ø6\" через чердак 66\", высокий конус 8\"–12\" и оголовок — без отводов.")}</p>
            <details style="margin-top:4px;">
              <summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("66\" attic math, tall-cone roof sequence & manual sources", "Cálculo ático 66\", secuencia en azotea y manuales", "Расчёт чердака 66\", шаги на крыше и источники")}</summary>
              <p style="margin:6px 0;font-size:12.5px;line-height:1.45">${L("Vertical span: 43-3/4\" kitchen rise (at 67\" hood) + ~9\" ceiling joists + 66\" (5 ft 6 in) recorded clear attic + ~10\" roof rafters + 14\" nominal above-roof riser (cone height + 4\", 12\"–16\") = 11 ft 3 in to 12 ft 7 in rounded range (142-3/4\" / 11 ft 10-3/4 in nominal; buy 3 × 5-ft 26-ga sticks + 2 connector sleeves).", "Tramo vertical: 43-3/4\" en cocina + ~9\" vigas plafón + 66\" (5' 6\") ático libre + ~10\" techo + 14\" nominales sobre azotea (cono + 4\", 12\"–16\") = 11 pies 3 pulg. a 12 pies 7 pulg. (142-3/4\" / 11 pies 10-3/4 pulg. nominal; comprar 3 tramos de 5' cal. 26 + 2 coples).", "Вертикаль: 11 футов 3 дюйма – 12 футов 7 дюймов (номинал 142-3/4\" / 11 футов 10-3/4 дюйма; 3 × 5' + 2 муфты).")}</p>
              <p style="margin:6px 0;font-size:12.5px;line-height:1.45">${ks4Esc(ventClause)}</p>
              <ol style="margin:0 0 6px;padding-left:1.2rem;font-size:12.5px;line-height:1.45">
                <li>${L("<strong>Pre-mount upper chimney bracket, hang hood, land Circuit 7 whip first &amp; plumb:</strong> roughed-in 1-gang HD-1 box is planned at 35-1/4\" (measure plate bottom first); drill upper bracket on tile (hammer off), connect low-profile 90° whip into the hood top box BEFORE setting the 6\" pipe, hang plumb bob down from the 6\" ceiling hole to the 33\" collar, and transfer center up in the 66\" attic via roof-hung bob or vertical laser.", "<strong>Soporte superior, campana, látigo Circuito 7 y plomada:</strong> fija soporte superior sin golpe, conecta el látigo 90° de la caja 1-gang HD-1 (35-1/4\" plan — medir) ANTES del tubo de 6\", baja plomada del hoyo de 6\" al cuello y transfiere el centro al techo desde el ático.", "<strong>Верхний кронштейн, вытяжка, кабель линии 7 до трубы 6\" и перенос центра отвесом/лазером на крышу:</strong> второе отверстие в потолке не резать.")}</li>
                <li>${L("<strong>Flat-roof membrane &amp; clearance check:</strong> identify the existing flat-roof surface so the 8\"–12\" tall-cone flashing matches watertight; keep cap ≥ 3 ft from property lines/windows and ≥ 10 ft from air intakes (or ≥ 3 ft above).", "<strong>Membrana y distancias en azotea:</strong> identificar superficie existente para el cono alto de 8\"–12\"; mantener gorro ≥ 3 pies de linderos/ventanas y ≥ 10 pies de tomas de aire.", "<strong>Мембрана и отступы на кровле:</strong> подобрать высокий конус 8\"–12\" под мембрану; ≥ 3 футов от границ/окон и ≥ 10 футов от воздухозаборов.")}</li>
                <li>${L("<strong>Clear holds, cut 6-1/2\" roof hole, assemble 6\" pipe stick-by-stick &amp; toe-screw 12\" side 2×4 blocks:</strong> clear owner go, makeup-air check &amp; dry weather first, drill 1/8\" locator &amp; cut one 6-1/2\" round hole between rafters (stop &amp; ask owner if a rafter hits the mark), push bottom 5-ft stick up over collar, join middle 5-ft stick in attic + toe-screw two 12\" flat 2×4 blocks sideways to joists/headers clear south &amp; north of the 6-1/2\" hole (0\"–12\" off west top plate, zero screws down into lath), and pre-cut top stick to (middle joint to deck + 1-1/2\" + cone height + 4\") before lowering.", "<strong>Liberar esperas, hoyo 6-1/2\", tubo tramo por tramo y bloques laterales 2×4 de 12\":</strong> confirmar esperas y clima seco primero, cortar entre vigas, subir tramo inferior, unir tramo medio + dos bloques 2×4 de 12\" atornillados de lado a vigas (0\"–12\" desde solera oeste, 0 tornillos hacia el plafón), y pre-cortar el tramo superior a (unión a techo + 1-1/2\" + cono + 4\").", "<strong>Проверки до резки, вырез 6-1/2\", сборка трубы Ø6\" по секциям, два боковых блока 2×4 по 12\" с косым креплением к балкам и подрезка верхней секции.</strong>")}</li>
                <li>${L("<strong>Slide 8\"–12\" tall cone down, trim to cone + 4\", clamp storm collar &amp; mount gooseneck cap:</strong> bond tall flashing flange into flat-roof surface (NRCA ≥ 8\" vertical height), verify pipe top at cone height + 4\" (12\"–16\"), seal storm collar 1/4\" above cone, and fasten raised 6\" gooseneck damper cap (12\"–18\" clear above roof).", "<strong>Deslizar cono alto 8\"–12\", ajustar a cono + 4\", collarín y gorro cuello de ganso:</strong> integrar base en azotea, verificar punta a cono + 4\" (12\"–16\"), fijar collarín y gorro metálico alto de 6\" (12\"–18\" libre sobre azotea).", "<strong>Надеть высокий конус 8\"–12\", проверить срез конус + 4\" (12\"–16\"), штормовой хомут и высокий оголовок Ø6\" (12\"–18\" над крышей).</strong>")}</li>
                <li>${L("<strong>Firestop ceiling, water/airflow test &amp; fit 3-sided 1×14 box on 4 corner cleats:</strong> gun red fireblock caulk flush at 121-1/2\" ceiling, test roof dryness and all 3 fan speeds (685 CFM), measure cover gap then lower upper cover to pre-drill &amp; screw four 2×2 corner cleats (at least 9/16\" clear of 6\" pipe) up into the 12\" side 2×4 attic blocks (#10×3-1/2\" if plaster ≤1\", #10×4\" if 1\"–1-1/2\"), re-seat cover, and fit/finish the primed 3-sided 1×14 pine box (fill, sand, spot-prime, caulk ceiling, paint, cure, 100% silicone at tile). Keep old south-chase former kitchen duct separate.", "<strong>Cortafuego rojo, pruebas y caja 1×14 de 3 lados sobre 4 tacos 2×2:</strong> sellar plafón al ras con cortafuego rojo, probar agua y 3 velocidades, medir hueco, bajar cubierta para atornillar 4 tacos 2×2 (#10×3-1/2\" si yeso ≤1\", #10×4\" si 1\"–1-1/2\"), subir cubierta e instalar caja pintada 1×14. Ducto viejo del sur aparte.", "<strong>Огнезащита потолка герметиком, тест на воду и 3 скорости, затем П-образный короб 1×14 на 4 угловых брусках 2×2 (#10×3-1/2\" или #10×4\"). Старый южный канал отдельно.</strong>")}</li>
              </ol>
              <p style="margin:0;font-size:11px;color:var(--ink-2)" data-ks4-vent-source="ca84927aa0f3">Zephyr Savona ZSA-E30AS · <a href="../../documents/manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf" target="_blank" rel="noopener">${L("Installation manual AUG06.0301", "Manual de instalación AUG06.0301", "Инструкция AUG06.0301")}</a> ${L("printed pp. 1–2", "págs. 1–2", "стр. 1–2")} · <a href="../../documents/manuals/Zephyr-ZSA-E30AS-Spec-Sheet.pdf" target="_blank" rel="noopener">${L("Specification sheet may08.0101", "Ficha may08.0101", "Спецификация may08.0101")}</a> · ${L("Attic height 66\" (5 ft 6 in) per attic/SPEC.md", "Ático 66\" (5' 6\") según attic/SPEC.md", "Чердак 66\" по attic/SPEC.md")}</p>
            </details>
          </div>

          ${markEditorAndListHtml("hood-s2")}

          <div class="key-facts">
            <div class="u4h-info-title">${L("Chimney Box & Duct Summary", "Resumen de Caja y Ducto", "Сводка по коробке и трубе")}</div>
            <div class="u4h-kv-grid">
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Chimney Space", `Cubierta ${KP("chim_w")}`, `Кожух ${KP("chim_w")}`)}</span><span class="u4h-kv-val">${L(`${KV("chim_w")} × ${KV("chim_d")} cover around ${KV("duct_d")} round duct; never use a 4"×4" box (sticks onto tile)`, `Cubierta ${KV("chim_w")} × ${KV("chim_d")} con tubo de ${KV("duct_d")}; nunca uses caja 4"×4" (sale al azulejo)`, `Кожух ${KV("chim_w")} × ${KV("chim_d")} вокруг трубы ${KV("duct_d")}; коробка 4"×4" не поместится`)}</span><span class="u4h-cut-pill">1-gang only</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Circuit #7 Box", "Caja Circuito #7", "Коробка Линия #7")}</span><span class="u4h-kv-val">${L(`Recessed 1-gang at ${boxBandTxt} high, 2-1/4" ${sideLabel} of center, 1" proud for tile (15A AFCI + handle lock)`, `1-gang empotrada a ${boxBandTxt}, 2-1/4" a ${sideLabel}, salida 1" para azulejo (15A AFCI + seguro)`, `1-gang на ${boxBandTxt}, смещение 2-1/4", вылет 1" под плитку`)}</span><span class="u4h-cut-pill">WHITE 14/2</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Straight 6\" Pipe", "Tubo Recto 6\"", "Труба Ø6\"")}</span><span class="u4h-kv-val">${L(`Straight 26-ga pipe across 66" attic to 6" roof cap — no elbows (${vSticks5} × 5-ft sticks). Old duct separate.`, `Tubo recto cal. 26 por ático 66" a tapa 6" — sin codos (${vSticks5} × 5'). Ducto viejo aparte.`, `Прямая труба Ø6\" через чердак 66\" к колпаку — без отводов (${vSticks5} × 5').`)}</span><span class="u4h-cut-pill">0 elbows</span></div>
            </div>
            <details style="margin-top:8px;"><summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("Manufacturer Manuals", "Manuales de Fábrica", "Инструкции")}</summary>${manualLinksBarHtml()}</details>
          </div>

          ${calcMaterialsBlockHtml("hood-s2", es, {})}
          ${renderSheetPager("hood-s2")}
        </div>
      `;

      document.querySelectorAll("[data-jbox]").forEach(b => b.onclick = () => { state.jboxMode = b.dataset.jbox; renderDrawer(); });
      document.querySelectorAll("[data-koside]").forEach(b => b.onclick = () => { state.koSide = b.dataset.koside; renderDrawer(); });
      const vStraightEl = document.getElementById("ventStraightFt");
      if (vStraightEl) {
        vStraightEl.onchange = () => {
          const v = vStraightEl.value.trim();
          state.ventRun = { straightFt: v === "" ? null : v };
          renderDrawer();
        };
      }
      wireCalcMaterials();
      wireInteractiveSvgMarks("hood-s2", "s2Svg", "s2SvgWrap");

    } else if (active.kind === "interactive-sheet-4") {
      toolEl.innerHTML = `
        <span style="font-weight:600;color:var(--ink)">${L("Viking Stove — Gas & Outlet Check", "Gas y Contacto de la Estufa Viking", "Плита Viking — Газовый вывод и розетка")}</span>
        <button class="mini-btn primary" id="exportSheetPdfBtn" type="button">${t("exportPdf")}</button>
      `;
      document.getElementById("exportSheetPdfBtn").onclick = () => {
        showToast(L("Exporting Step 4 (Gas & Outlet) PDF...", "Exportando Paso 4 (Gas y Contacto) en PDF...", "Экспорт Шага 4 (газ и розетка) в PDF…"));
      };

      const isRecessed = state.gasProtrusion === "recessed";
      const bandLowSub = fmtFrac(0.5625 + effT);
      const bandHighSub = fmtFrac(4.9375 + effT);

      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L("Step 4 — Stove Gas Pipe & Outlet Check", "Paso 4 — Posición del Gas y Contacto de la Estufa", "Шаг 4 — Проверка газового вывода и розетки плиты")}</div>
              <div class="sheet-sub">${L(`Just 2 things to check behind the ${KV("range_open")} Viking: 4-15/16" max height & gas pokes out 2" max`, `Solo 2 cosas que verificar atrás de la Viking de ${KV("range_open")}: altura máx. 4-15/16" y que el gas no salga más de 2"`, `Две главные проверки за плитой Viking ${KV("range_open")}: высота макс. 4-15/16" и вылет газа не более 2"`)}</div>
            </div>
            <span class="compass">${L('MAX 4-15/16"', 'MÁX 4-15/16"', 'МАКС. 4-15/16"')}</span>
          </div>

          ${installStepNavHtml("range-gas")}
          ${topDragBarHtml()}

          <div class="ks4-svg-wrap" id="s4SvgWrap">
            <svg class="ks4-svg" id="s4Svg" viewBox="0 0 380 288" xmlns="http://www.w3.org/2000/svg">
              <text x="190" y="16" text-anchor="middle" font-size="8.0" font-weight="700" fill="#184E77">${L(`BACK WALL BEHIND THE ${KS("range_open")} STOVE`, `MURO TRASERO DETRÁS DE LA ESTUFA DE ${KS("range_open")}`, `СТЕНА ЗА ГАЗОВОЙ ПЛИТОЙ ${KS("range_open")}`)}</text>

              <rect x="65" y="26" width="250" height="122" rx="4" fill="#FAFBFD" stroke="#8C9BAB" stroke-width="1.4" stroke-dasharray="5 3"/>
              <line x1="20" y1="148" x2="360" y2="148" stroke="#131A22" stroke-width="2.2"/>
              <text x="65" y="161" text-anchor="middle" font-size="7.2" fill="#485563">${L(`Left edge (${KS("left_cab")})`, `Borde izq. (${KS("left_cab")})`, `Лев. край (${KS("left_cab")})`)}</text>
              <text x="190" y="161" text-anchor="middle" font-size="7.2" font-weight="700" fill="#184E77">${L(`Center (${clF}")`, `Centro (${clF}")`, `Ось (${clF}")`)}</text>
              <text x="315" y="161" text-anchor="middle" font-size="7.2" fill="#485563">${L(`Right edge (${ap(["left_cab", "range_open"])}${fmtFrac(leftInAll + rngInAll)}")`, `Borde der. (${ap(["left_cab", "range_open"])}${fmtFrac(leftInAll + rngInAll)}")`, `Прав. край (${ap(["left_cab", "range_open"])}${fmtFrac(leftInAll + rngInAll)}")`)}</text>

              <line x1="48" y1="92" x2="332" y2="92" stroke="#B42318" stroke-width="1.8" stroke-dasharray="5 3"/>
              <rect x="64" y="42" width="252" height="44" rx="4" fill="#FEECEB" stroke="#B42318" stroke-width="1"/>
              <text x="190" y="55" text-anchor="middle" font-size="6.8" font-weight="800" fill="#B42318">${L('▲ MAX HEIGHT FOR GAS & OUTLET: 4-15/16" OFF FLOOR ▲', '▲ ALTURA MÁX. GAS Y CONTACTO: 4-15/16" DEL PISO ▲', '▲ МАКС. ВЫСОТА ГАЗА И РОЗЕТКИ: 4-15/16" ОТ ПОЛА ▲')}</text>
              <text x="190" y="67" text-anchor="middle" font-size="6.9" font-weight="700" fill="#78350F">${state.floorInstalled ? L('DO NOT GO ABOVE 4-15/16" (finished floor)', 'NO SUBIR ARRIBA DE 4-15/16" (piso terminado)', 'НЕ ВЫШЕ 4-15/16" ОТ ЧИСТОВОГО ПОЛА') : L(`MAX ${bandHighSub}" OFF BARE SUBFLOOR (min ${bandLowSub}")`, `MAX ${bandHighSub}" DESDE SUBPISO CRUDO (mín. ${bandLowSub}")`, `МАКС. ${bandHighSub}" ОТ ЧЕРНОВОГО ПОЛА (мин. ${bandLowSub}")`)}</text>
              <text x="190" y="79" text-anchor="middle" font-size="6.3" fill="#485563">${L("Anything higher hits the oven body — stove won't sit flush", "Más arriba choca con el horno — la estufa no pegaría atrás", "Выше этой линии упрётся в корпус духовки — плита не встанет к стене")}</text>

              <rect x="78" y="94" width="224" height="46" rx="5" fill="#E5F4EC" stroke="#1B6B46" stroke-width="1.6"/>
              <line x1="322" y1="92" x2="322" y2="148" stroke="#B42318" stroke-width="1.2"/>
              <line x1="318" y1="92" x2="326" y2="92" stroke="#B42318" stroke-width="1.4"/>
              <line x1="318" y1="148" x2="326" y2="148" stroke="#B42318" stroke-width="1.4"/>
              <text x="331" y="117" font-size="6.6" font-weight="800" fill="#B42318">${L("MAX", "MÁX", "МАКС.")}</text>
              <text x="331" y="126" font-size="6.6" font-weight="800" fill="#B42318">4-15/16"</text>
              <text x="331" y="135" font-size="5.8" fill="#485563">${state.floorInstalled ? L("floor", "piso", "пол") : `${bandHighSub}" ${L("sub", "sub", "черн.")}`}</text>

              <rect x="114" y="100" width="70" height="30" rx="4" fill="#FFFFFF" stroke="#B42318" stroke-width="1.8"/>
              <circle cx="130" cy="115" r="7" fill="#FEECEB" stroke="#B42318" stroke-width="1.5"/>
              <line x1="124" y1="115" x2="136" y2="115" stroke="#B42318" stroke-width="1.8"/>
              <text x="160" y="113" text-anchor="middle" font-size="7.2" font-weight="700" fill="#B42318">${L("GAS", "GAS", "ГАЗ")}</text>
              <text x="160" y="123" text-anchor="middle" font-size="6.4" fill="#78350F">${L('1/2" valve', 'llave 1/2"', 'кран 1/2"')}</text>

              <rect x="198" y="100" width="88" height="30" rx="4" fill="#FFFFFF" stroke="#184E77" stroke-width="1.8"/>
              <circle cx="213" cy="115" r="6" fill="#E6F0F8" stroke="#184E77" stroke-width="1.5"/>
              <text x="252" y="113" text-anchor="middle" font-size="7.1" font-weight="700" fill="#184E77">120V · 15A</text>
              <text x="252" y="123" text-anchor="middle" font-size="6.3" fill="#485563">${L("14/2 wire · 3-prong", "cable 14/2 · 3 patas", "кабель 14/2 · земля")}</text>

              <line x1="20" y1="176" x2="360" y2="176" stroke="#DCE2E9" stroke-width="1"/>
              <text x="190" y="193" text-anchor="middle" font-size="7.8" font-weight="700" fill="#184E77">${L("SIDE CHECK: HOW FAR THE GAS PIPE CAN POKE OUT", "REVISIÓN LATERAL: CUÁNTO PUEDE SALIR EL GAS", "ВИД СБОКУ: ДОПУСТИМЫЙ ВЫЛЕТ ГАЗОВОГО КРАНА")}</text>

              <rect x="44" y="204" width="24" height="68" fill="#EFE6D8" stroke="#B69F82" stroke-width="1.2"/>
              <line x1="68" y1="204" x2="68" y2="272" stroke="#131A22" stroke-width="2.2"/>
              <line x1="26" y1="272" x2="354" y2="272" stroke="#131A22" stroke-width="2.2"/>
              <text x="56" y="238" text-anchor="middle" font-size="6.0" font-weight="700" fill="#485563" transform="rotate(-90 56 238)">${L("WALL", "MURO", "СТЕНА")}</text>

              <path d="M 86 206 L 196 206 L 196 272 L 114 272 L 114 236 L 86 236 Z" fill="#EEF1F5" stroke="#131A22" stroke-width="1.6"/>
              <text x="155" y="242" text-anchor="middle" font-size="7.8" font-weight="700" fill="#131A22">${L("BACK OF", "ESPALDA", "ЗАДНЯЯ ЧАСТЬ")}</text>
              <text x="155" y="253" text-anchor="middle" font-size="7.8" font-weight="700" fill="#131A22">${L("VIKING STOVE", "ESTUFA VIKING", "ПЛИТЫ VIKING")}</text>

              ${isRecessed ? `
                <rect x="52" y="242" width="16" height="22" rx="2" fill="#E5F4EC" stroke="#1B6B46" stroke-width="1.6"/>
                <rect x="68" y="248" width="16" height="9" rx="2" fill="#1B6B46"/>
                <text x="214" y="232" font-size="7.8" font-weight="700" fill="#1B6B46">${L('✓ RECESSED OR ≤ 2" MAX', '✓ EMPOTRADO O MÁX. 2"', '✓ УТОПЛЕН ИЛИ ≤ 2" МАКС.')}</text>
                <text x="214" y="245" font-size="7.2" fill="#131A22">${L("Fits cleanly in the stove's", "Cabe limpio en el hueco", "Свободно входит в нижнюю")}</text>
                <text x="214" y="256" font-size="7.2" fill="#131A22">${L("lower back pocket — stove", "bajo atrás — la estufa", "нишу корпуса — плита встаёт")}</text>
                <text x="214" y="267" font-size="7.2" fill="#1B6B46">${L("slides all the way back flush!", "entra al ras del muro!", "вплотную к стене!")}</text>
              ` : `
                <rect x="68" y="247" width="54" height="11" rx="2" fill="#FEECEB" stroke="#B42318" stroke-width="1.8"/>
                <text x="214" y="232" font-size="7.8" font-weight="700" fill="#B42318">${L('✗ POKES OUT MORE THAN 2"', '✗ SALE MÁS DE 2"', '✗ ВЫСТУПАЕТ БОЛЕЕ 2"')}</text>
                <text x="214" y="245" font-size="7.2" fill="#B42318">${L("Hits the back of the stove!", "¡Choca con la estufa!", "Упирается в спинку плиты!")}</text>
                <text x="214" y="256" font-size="7.2" fill="#78350F">${L("The stove will stick out into", "La estufa queda salida", "Плита будет торчать вперёд")}</text>
                <text x="214" y="267" font-size="7.2" fill="#78350F">${L("the room or pinch the gas hose.", "o aplasta la manguera.", "или пережмёт газовый шланг.")}</text>
              `}

              ${svgMarksHtml("range-gas")}
            </svg>
            ${activePinSteerHtml("range-gas")}
          </div>

          <div class="ks4-controls">
            <div class="slider-row" style="flex-wrap:wrap">
              <span>${L("How far the gas sticks out:", "Cuánto sale el gas de la pared:", "Вылет газового вывода от стены:")}</span>
              <div style="display:flex;gap:5px;flex-wrap:wrap">
                <button class="intent-btn ${isRecessed ? 'active' : ''}" data-gasdepth="recessed" type="button">${L('Tucked in / 2" max (Fits flush)', 'Empotrado / máx. 2" (Bien)', 'Утоплен / макс. 2" (вплотную)')}</button>
                <button class="intent-btn ${!isRecessed ? 'active' : ''}" data-gasdepth="stickout" type="button">${L('Sticks out > 2" (Hits stove)', 'Sale > 2" (Choca)', 'Выступает > 2" (мешает плите)')}</button>
              </div>
            </div>
            ${floorStatusControlHtml()}
            <div class="status-strip ${dv.rangeModel !== "reconciled" ? "warn" : (isRecessed ? "pass" : "fail")}">
              <span>${dv.rangeModel !== "reconciled" ? ks4DerivedSpan("range_model", dv.rangeModel, ks4ModelNote(dv).slice(-1)[0], false) : ""}${dv.rangeModel !== "reconciled" ? "" : ks4DerivedSpan("range_model", dv.rangeModel, "", false)}${dv.rangeModel !== "reconciled" ? "" : isRecessed
                ? L(`OK · Gas & outlet stay low (max 4-15/16" off floor / ${bandHighSub}" off subfloor) and gas stays within 2" of the wall`, `OK · Gas y contacto bajos (máx. 4-15/16" piso / ${bandHighSub}" subpiso) y gas sale máx. 2"`, `НОРМА · Газ и розетка расположены низко (макс. 4-15/16" от пола / ${bandHighSub}" от чернового), вылет газа ≤ 2"`)
                : L("BLOCKED · Gas sticking out more than 2\" stops the Viking stove from pushing back flush", "PROBLEMA · Si el gas sale más de 2\", la estufa no puede pegarse a la pared", "НАРУШЕНИЕ · Вылет газа более 2\" не даст придвинуть плиту Viking вплотную к стене")}</span>
            </div>
          </div>

          ${markEditorAndListHtml("range-gas")}

          <div class="key-facts">
            <div class="u4h-info-title">${L("Gas & 120V Pocket Summary", "Resumen de Gas y Contacto 120V", "Сводка по газу и розетке 120В")}</div>
            <div class="u4h-kv-grid">
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Low Gas Valve", "Llave de Gas Baja", "Газовый кран")}</span><span class="u4h-kv-val">${L(`9/16" to max 4-15/16" finished (${bandLowSub}"–${bandHighSub}" off subfloor), max 2" projection`, `9/16" a máx. 4-15/16" terminado (${bandLowSub}"–${bandHighSub}" subpiso), salida máx. 2"`, `9/16"–4-15/16" от чистого пола (${bandLowSub}"–${bandHighSub}" от чернового), вылет до 2"`)}</span><span class="u4h-cut-pill">max 2" out</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("120V Stove Outlet", "Contacto 120V", "Розетка 120В")}</span><span class="u4h-kv-val">${L(`Dedicated 15A WHITE 14/2 grounded 120V outlet in low pocket; keep ~${fmtFrac(leftInAll + rngInAll - 22.25)}" clear for anti-tip`, `Contacto 120V 15A en cable BLANCO 14/2 en franja baja; deja ~${fmtFrac(leftInAll + rngInAll - 22.25)}" libre para antivuelco`, `Розетка 120В 15А кабелем 14/2 в нижней нише; оставьте ~${fmtFrac(leftInAll + rngInAll - 22.25)}" под кронштейн`)}</span><span class="u4h-cut-pill">WHITE 14/2</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Before Closing Wall", "Antes de Cerrar", "До зашивки")}</span><span class="u4h-kv-val">${L("Seal pipe/floor penetrations against drafts and pass open-wall gas pressure test", "Sella pasos de tubos contra corrientes y aprueba prueba de presión de gas", "Уплотните проходы труб и проведите манометрическую опрессовку газа")}</span><span class="u4h-cut-pill">Pressure test</span></div>
            </div>
            <details style="margin-top:8px;"><summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("Manufacturer Manuals", "Manuales de Fábrica", "Инструкции")}</summary>${manualLinksBarHtml()}</details>
          </div>

          ${calcMaterialsBlockHtml("range-gas", es, {})}
          ${renderSheetPager("range-gas")}
        </div>
      `;

      document.querySelectorAll("[data-gasdepth]").forEach(b => b.onclick = () => { state.gasProtrusion = b.dataset.gasdepth; renderDrawer(); });
      wireFloorStatusControls();
      wireCalcMaterials();
      wireInteractiveSvgMarks("range-gas", "s4Svg", "s4SvgWrap");

    } else if (active.kind === "interactive-sheet-5") {
      toolEl.innerHTML = `
        <span style="font-weight:600;color:var(--ink)">${L("HardieBacker & Full-Height Tile Plan", "Plan de HardieBacker y Azulejo", "Плита HardieBacker и раскладка плитки до потолка")}</span>
        <button class="mini-btn primary" id="exportSheetPdfBtn" type="button">${t("exportPdf")}</button>
      `;
      document.getElementById("exportSheetPdfBtn").onclick = () => {
        showToast(L("Exporting Step 5 (HardieBacker & Tile Plan) PDF...", "Exportando Paso 5 (HardieBacker y Azulejo) en PDF...", "Экспорт Шага 5 (раскладка плитки) в PDF…"));
      };

      // Wall above 36" counter to 121.5" ceiling: 66.25" W x 85.5" H = 39.34 sq ft gross (NO tiled return!)
      const wallWin = wallWinAll;
      const wallHin = Math.max(24, +(ceilInAll - counterInAll).toFixed(2));
      const grossSqft = +(wallWin * wallHin / 144).toFixed(1); // 39.3 sq ft
      const areaShow = (dv.area.state === "known" ? "" : "≈") + grossSqft;   /* quantity from the accepted wall, ceiling and counter */

      // Neutral common tile sizes ONLY (no hardcoded Zellige/Cloe brand labels!)
      const TILE_PRESETS = {
        sub26:  { w: 2,   h: 6,  box: 10.0, waste: 15, pat: "stacked", orient: "vertical",   bnAvail: true,  en: '2"×6" Narrow',  es: 'Angosto 2"×6"',  ru: 'Узкая 2"×6"' },
        sub258: { w: 2.5, h: 8,  box: 10.8, waste: 15, pat: "brick",   orient: "horizontal", bnAvail: true,  en: '2.5"×8" Slim',  es: 'Delgado 2.5"×8"', ru: 'Вытянутая 2.5"×8"' },
        sub36:  { w: 3,   h: 6,  box: 10.0, waste: 10, pat: "brick",   orient: "horizontal", bnAvail: true,  en: '3"×6" Subway',  es: 'Subway 3"×6"',    ru: 'Кабанчик 3"×6"' },
        sub312: { w: 3,   h: 12, box: 12.0, waste: 15, pat: "third",   orient: "horizontal", bnAvail: true,  en: '3"×12" Long',   es: 'Largo 3"×12"',    ru: 'Длинная 3"×12"' },
        sq44:   { w: 4,   h: 4,  box: 10.0, waste: 15, pat: "stacked", orient: "horizontal", bnAvail: false, en: '4"×4" Square',  es: 'Cuadrado 4"×4"',  ru: 'Квадрат 4"×4"' },
        sub412: { w: 4,   h: 12, box: 12.0, waste: 15, pat: "third",   orient: "horizontal", bnAvail: true,  en: '4"×12" Large',  es: 'Grande 4"×12"',   ru: 'Крупная 4"×12"' },
        sq66:   { w: 6,   h: 6,  box: 10.0, waste: 10, pat: "stacked", orient: "horizontal", bnAvail: true,  en: '6"×6" Square',  es: 'Cuadrado 6"×6"',  ru: 'Квадрат 6"×6"' }
      };

      const hasTile = !!(Number(state.tileW) > 0 && Number(state.tileH) > 0);
      /* Paper wording follows the actual state: a size or product chosen, a product chosen without a stated size, or nothing chosen. */
      const paperSizeUnknown = !hasTile && !!(state.tileProductKey === "lookup" && state.tileSelected);
      /* Use the size as given (a looked-up 24"×48" stays 24"×48"); the pattern grid is not drawn below 1" (see drawGrid). */
      const tw = hasTile ? Number(state.tileW) : null;
      const th = hasTile ? Number(state.tileH) : null;
      const shortSide = hasTile ? Math.min(tw, th) : 3;
      const longSide = hasTile ? Math.max(tw, th) : 6;
      const isSquare = hasTile ? (Math.abs(longSide - shortSide) < 0.05) : false;
      const boxSqft = (Number(state.tileBoxSqft) > 0) ? Number(state.tileBoxSqft) : null;
      const priceSqft = (Number(state.tilePriceSqft) > 0) ? Number(state.tilePriceSqft) : null;
      const wasteMul = 1 + (Number(state.tileWastePct) || 15) / 100;
      const orderSqft = +(grossSqft * wasteMul).toFixed(1);
      const tileSqftEach = hasTile ? ((tw * th) / 144) : null;
      const boxesNeeded = (hasTile && boxSqft) ? Math.ceil(orderSqft / boxSqft) : null;
      const billedSqft = boxesNeeded ? +(boxesNeeded * boxSqft).toFixed(1) : orderSqft;
      const tilesNeeded = hasTile ? Math.ceil(billedSqft / tileSqftEach) : null;
      const hardieSheets = Math.ceil(grossSqft / 15); // 3'x5' = 15 sq ft -> 3 sheets
      const tileTotalCost = (hasTile && priceSqft != null) ? Math.round(billedSqft * priceSqft) : null;
      const hardieSuppliesCost = 176; // 3 HardieBacker + thinset/grout/silicone + tape/screws + 2x 1" rings (no 3/16" shims w/ 1/2" drywall!)

      const curPreset = TILE_PRESETS[state.tileProductKey] || null;
      const productLabel = curPreset
        ? L(curPreset.en, curPreset.es, curPreset.ru)
        : (state.tileCustomName || (hasTile ? L(`Custom ${tw}"×${th}"`, `Medida ${tw}"×${th}"`, `Свой размер ${tw}"×${th}"`) : L("None selected yet", "Sin elegir aún", "Ещё не выбрана")));

      // REAL UNIT 4 GEOMETRY — ZERO METAL TRIM & NO TILED RETURN:
      // Right (North, 66-1/4") = perpendicular North wall (inside 90° corner -> ZERO trim, silicone only!)
      // Left (South, 0") = tile stops against a long flat painted return wall (ONLY 1 edge = 85-1/2" = 7.1 ft!)
      const validTrims = ["bullnose", "quarter", "wood", "glazed"];
      if (!validTrims.includes(state.tileTrim)) state.tileTrim = "quarter";
      const edgeBaseIn = wallHin;
      const trimTotalIn = state.tileTrimCeiling ? (edgeBaseIn + wallWin) : edgeBaseIn;
      const trimTotalFt = +(trimTotalIn / 12).toFixed(1);

      let trimShortEn = "", trimShortEs = "", trimShortRu = "", trimCost = 0, trimWarnEn = "", trimWarnEs = "", trimWarnRu = "";
      let edgeDescEn = "", edgeDescEs = "", edgeDescRu = "", cornerDetailSvg = "";

      if (state.tileTrim === "bullnose") {
        /* A looked-up product uses only its own listed bullnose part or length; otherwise the count is unresolved.
           A size preset or typed size has no product data, so its piece length is a stated assumption (tile long side). */
        const selP = state.tileProductKey === "lookup" ? state.tileSelected : null;
        const bnPart = selP && (selP.matching_trim_parts || []).find((x) => /bullnose/i.test(`${x.type || ""} ${x.name || ""}`) && x.length_in);
        const bnLen = selP ? (selP.bullnose_available === false ? null : ((bnPart && bnPart.length_in) || selP.bullnose_length_in || null)) : Math.max(4, longSide);
        const bnPcs = bnLen ? Math.ceil((trimTotalIn / bnLen) * 1.15) : null;
        const bnWhy = selP && selP.bullnose_available === false ? L("bullnose listed as not available", "bullnose listado como no disponible", "булноуза нет") : L("matching bullnose length not listed", "largo del bullnose no listado", "длина булноуза не указана");
        trimCost = 0;
        trimShortEn = bnPcs ? `${bnPcs} bullnose pcs (${bnLen}"${selP ? "" : ", assumed"})` : `bullnose count unresolved: ${bnWhy}`;
        trimShortEs = bnPcs ? `${bnPcs} pzs bullnose (${bnLen}"${selP ? "" : ", supuesto"})` : `cantidad de bullnose sin resolver: ${bnWhy}`;
        trimShortRu = bnPcs ? `${bnPcs} шт. булноуз (${bnLen}")` : `количество булноуза не определено: ${bnWhy}`;
        edgeDescEn = "Factory rounded glazed bullnose finishes the Left edge cleanly right where the tile stops against the long flat painted wall — soft glazed edge, zero metal.";
        edgeDescEs = "El bullnose cerámico redondeado remata limpio el borde izquierdo justo donde termina el azulejo contra el muro plano pintado — borde curvo esmaltado, cero metal.";
        edgeDescRu = "Керамический булноуз со скруглённым глазурованным краем аккуратно завершает левый (южный) край плитки на плоской окрашенной стене — без металлических уголков.";
        trimWarnEn = "Check if your chosen tile line makes matching bullnose. If NOT available, switch to Ceramic Pencil / Quarter-Round, Painted Edwardian Wood Trim, or Factory Glazed-Edge.";
        trimWarnEs = "Verifica si tu azulejo tiene bullnose en la misma línea. Si NO existe, usa Lápiz / Cuarto Bocel cerámico, Madera Pintada o Canto Esmaltado.";
        trimWarnRu = "Проверьте наличие заводского булноуза в выбранной коллекции. Если его нет — используйте керамический карандаш / четверть круга, крашеную деревянную планку Edwardian или плитку с глазурованным торцом.";
        cornerDetailSvg = `
          <path d="M 16 42 L 106 42 L 106 32 L 198 32 L 198 56 L 16 56 Z" fill="#EFE6D8" stroke="#9C8468" stroke-width="1.2"/>
          <rect x="106" y="25" width="92" height="7" fill="#D5DEE8" stroke="#6E7D8C" stroke-width="0.9"/>
          <rect x="136" y="17" width="62" height="8" fill="#F4E3CA" stroke="#A15206" stroke-width="1.2"/>
          <path d="M 106 25 L 106 21 Q 106 17 112 17 L 136 17 L 136 25 Z" fill="#E8B878" stroke="#A15206" stroke-width="1.6"/>
          <text x="152" y="12" text-anchor="middle" font-size="6.6" font-weight="700" fill="#A15206">${L("ROUNDED BULLNOSE", "BULLNOSE CERÁMICO", "КЕРАМИЧЕСКИЙ БУЛНОУЗ")}</text>
          <text x="210" y="24" font-size="7.0" font-weight="700" fill="#A15206">${bnPcs ? L(`CERAMIC BULLNOSE (${bnPcs} PCS)`, `BULLNOSE (${bnPcs} PZS)`, `БУЛНОУЗ (${bnPcs} ШТ.)`) : L("CERAMIC BULLNOSE (COUNT UNRESOLVED)", "BULLNOSE (CANTIDAD SIN RESOLVER)", "БУЛНОУЗ (КОЛ-ВО НЕ ОПРЕДЕЛЕНО)")}</text>
          <text x="210" y="35" font-size="6.3" fill="#485563">${L("Curved glazed edge · zero metal", "Borde esmaltado curvo · cero metal", "Глазурованный край · без металла")}</text>
          <text x="210" y="46" font-size="6.3" fill="#485563">${L("Stops cleanly on flat painted wall", "Termina limpio en el muro pintado", "Чистое примыкание к крашеной стене")}</text>
          <text x="60" y="51" text-anchor="middle" font-size="5.9" fill="#485563">${L("LONG PAINTED WALL", "MURO PLANO PINTADO", "КРАШЕНАЯ СТЕНА")}</text>
          <text x="156" y="47" text-anchor="middle" font-size="5.9" fill="#485563">${L("RANGE WALL", "MURO ESTUFA", "СТЕНА ПЛИТЫ")}</text>
        `;
      } else if (state.tileTrim === "quarter") {
        const qrPcs = Math.ceil((trimTotalIn / 12) * 1.15);
        trimCost = 0;
        trimShortEn = `${qrPcs} pencil/1/4-rnd pcs (12")`;
        trimShortEs = `${qrPcs} pzs lápiz/bocel (12")`;
        trimShortRu = `${qrPcs} шт. карандаш/четверть (12")`;
        edgeDescEn = "Timeless San Francisco Edwardian finish: a slim glazed ceramic pencil liner or quarter-round frames the Left edge cleanly against the long painted wall — works even when your main tile has no matching bullnose.";
        edgeDescEs = "Acabado clásico estilo Edwardian de San Francisco: una moldura lápiz o cuarto bocel cerámico enmarca limpio el borde izquierdo contra el muro pintado — funciona aunque tu azulejo no tenga bullnose.";
        edgeDescRu = "Классическое эдвардианское решение Сан-Франциско: узкий глазурованный керамический карандаш или четверть круга закрывает левый торец плитки на плоской стене без металла.";
        cornerDetailSvg = `
          <path d="M 16 42 L 106 42 L 106 32 L 198 32 L 198 56 L 16 56 Z" fill="#EFE6D8" stroke="#9C8468" stroke-width="1.2"/>
          <rect x="106" y="25" width="92" height="7" fill="#D5DEE8" stroke="#6E7D8C" stroke-width="0.9"/>
          <rect x="118" y="17" width="80" height="8" fill="#F4E3CA" stroke="#A15206" stroke-width="1.2"/>
          <path d="M 118 17 L 118 25 L 106 25 L 106 23 Q 106 17 112 17 Z" fill="#D8B4FE" stroke="#6D28D9" stroke-width="1.6"/>
          <text x="152" y="12" text-anchor="middle" font-size="6.5" font-weight="700" fill="#6D28D9">${L("CERAMIC PENCIL / 1/4-ROUND", "MOLDURA LÁPIZ / CUARTO BOCEL", "КЕРАМИЧЕСКИЙ КАРАНДАШ / ЧЕТВЕРТЬ")}</text>
          <text x="210" y="24" font-size="7.0" font-weight="700" fill="#6D28D9">${L(`CERAMIC LINER (${qrPcs} PCS)`, `LÁPIZ CERÁMICO (${qrPcs} PZS)`, `КАРАНДАШ (${qrPcs} ШТ.)`)}</text>
          <text x="210" y="35" font-size="6.3" fill="#485563">${L("Frames raw edge cleanly · zero metal", "Enmarca el borde sin metal", "Закрывает торец · без металла")}</text>
          <text x="210" y="46" font-size="6.3" fill="#485563">${L("Works even if tile has no bullnose", "Sirve aunque no haya bullnose", "Подходит для любой коллекции")}</text>
          <text x="60" y="51" text-anchor="middle" font-size="5.9" fill="#485563">${L("LONG PAINTED WALL", "MURO PLANO PINTADO", "КРАШЕНАЯ СТЕНА")}</text>
          <text x="156" y="47" text-anchor="middle" font-size="5.9" fill="#485563">${L("RANGE WALL", "MURO ESTUFA", "СТЕНА ПЛИТЫ")}</text>
        `;
      } else if (state.tileTrim === "wood") {
        const woodStrips = state.tileTrimCeiling ? 2 : 1;
        trimCost = 0;
        trimShortEn = `${woodStrips} × 8' wood trim`;
        trimShortEs = `${woodStrips} tira(s) madera`;
        trimShortRu = `${woodStrips} × 8' деревянная рейка`;
        edgeDescEn = "Slim painted wood vertical trim or narrow flat casing frames the Left tile edge in the exact wall color — blends into Unit 4's original Edwardian woodwork, zero metal, works with ANY tile.";
        edgeDescEs = "Moldura vertical delgada de madera pintada igual que el muro — se integra con la carpintería Edwardian original de Unit 4, cero metal, funciona con cualquier azulejo.";
        edgeDescRu = "Тонкая деревянная планка в цвет стены аккуратно обрамляет левый край плитки, сочетаясь с историческими эдвардианскими наличниками Кв. 4 — ноль металла, подходит к любой плитке.";
        cornerDetailSvg = `
          <path d="M 16 42 L 106 42 L 106 32 L 198 32 L 198 56 L 16 56 Z" fill="#EFE6D8" stroke="#9C8468" stroke-width="1.2"/>
          <rect x="106" y="25" width="92" height="7" fill="#D5DEE8" stroke="#6E7D8C" stroke-width="0.9"/>
          <rect x="118" y="17" width="80" height="8" fill="#F4E3CA" stroke="#A15206" stroke-width="1.2"/>
          <rect x="98" y="15" width="20" height="17" rx="1.5" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.6"/>
          <text x="152" y="12" text-anchor="middle" font-size="6.5" font-weight="700" fill="#2D4A3E">${L("PAINTED WOOD TRIM STRIP", "MOLDURA DE MADERA PINTADA", "КРАШЕНАЯ ДЕРЕВЯННАЯ ПЛАНКА")}</text>
          <text x="210" y="24" font-size="7.0" font-weight="700" fill="#2D4A3E">${L(`WOOD TRIM (${woodStrips} × 8' STRIP)`, `MADERA (${woodStrips} TIRA 8')`, `ДЕРЕВО (${woodStrips} ПЛАНКА 8')`)}</text>
          <text x="210" y="35" font-size="6.3" fill="#485563">${L("Painted wall color · zero metal", "Pintada al color del muro · sin metal", "В цвет стены · без металла")}</text>
          <text x="210" y="46" font-size="6.3" fill="#485563">${L("Matches Unit 4 Edwardian woodwork", "Estilo Edwardian original de Unit 4", "В стиле столярки Edwardian Кв. 4")}</text>
          <text x="60" y="51" text-anchor="middle" font-size="5.9" fill="#485563">${L("LONG PAINTED WALL", "MURO PLANO PINTADO", "КРАШЕНАЯ СТЕНА")}</text>
          <text x="156" y="47" text-anchor="middle" font-size="5.9" fill="#485563">${L("RANGE WALL", "MURO ESTUFA", "СТЕНА ПЛИТЫ")}</text>
        `;
      } else {
        const glLen = Math.max(2, state.tileOrient === "vertical" ? longSide : shortSide);
        const glPcs = Math.ceil((edgeBaseIn / glLen) * 1.15);
        trimCost = 0;
        trimShortEn = `${glPcs} glazed-edge pcs`;
        trimShortEs = `${glPcs} pzs canto esmalt.`;
        trimShortRu = `${glPcs} шт. с глаз. торцом`;
        edgeDescEn = "Order factory-glazed edge pieces for just the single Left column — stops cleanly flush against the painted flat wall with zero extra trim pieces (check if offered for your tile).";
        edgeDescEs = "Pide piezas con canto esmaltado de fábrica solo para la columna izquierda — termina limpio contra el muro plano pintado sin molduras extra (confirma si tu marca lo ofrece).";
        edgeDescRu = "Заводская плитка с глазурованным боковым торцом только для левого вертикального ряда — ровное завершение без дополнительных планок.";
        cornerDetailSvg = `
          <path d="M 16 42 L 106 42 L 106 32 L 198 32 L 198 56 L 16 56 Z" fill="#EFE6D8" stroke="#9C8468" stroke-width="1.2"/>
          <rect x="106" y="25" width="92" height="7" fill="#D5DEE8" stroke="#6E7D8C" stroke-width="0.9"/>
          <rect x="106" y="17" width="92" height="8" fill="#F4E3CA" stroke="#A15206" stroke-width="1.2"/>
          <line x1="106" y1="16.5" x2="106" y2="25.5" stroke="#184E77" stroke-width="3.2" stroke-linecap="round"/>
          <text x="152" y="12" text-anchor="middle" font-size="6.5" font-weight="700" fill="#184E77">${L("FACTORY GLAZED EDGE", "CANTO ESMALTADO DE FÁBRICA", "ЗАВОДСКОЙ ГЛАЗУРОВАННЫЙ ТОРЕЦ")}</text>
          <text x="210" y="24" font-size="7.0" font-weight="700" fill="#184E77">${L(`GLAZED-EDGE TILE (${glPcs} PCS)`, `CANTO ESMALTADO (${glPcs} PZS)`, `ГЛАЗ. ТОРЕЦ (${glPcs} ШТ.)`)}</text>
          <text x="210" y="35" font-size="6.3" fill="#485563">${L("Zero trim piece · clean glazed stop", "Sin moldura · termina limpio al ras", "Без доборных планок · ровный край")}</text>
          <text x="210" y="46" font-size="6.3" fill="#485563">${L("Caulk neat paintable bead at wall", "Sella la unión al muro pintado", "Тонкий шов герметика под покраску")}</text>
          <text x="60" y="51" text-anchor="middle" font-size="5.9" fill="#485563">${L("LONG PAINTED WALL", "MURO PLANO PINTADO", "КРАШЕНАЯ СТЕНА")}</text>
          <text x="156" y="47" text-anchor="middle" font-size="5.9" fill="#485563">${L("RANGE WALL", "MURO ESTUFA", "СТЕНА ПЛИТЫ")}</text>
        `;
      }

      const S = 2.6;
      const wx0 = +(190 - (wallWin * S) / 2).toFixed(1);
      const clX5 = +(wx0 + clFromSouthIn * S).toFixed(1);
      const wpx = +(wallWin * S).toFixed(1);
      const wy0 = 24;
      const hpx = +(wallHin * S).toFixed(1);
      const counterY = +(wy0 + hpx).toFixed(1);
      const wallMidY = +(wy0 + hpx / 2).toFixed(1);

      let gridSvg = "";
      const drawGrid = hasTile && shortSide >= 1;
      if (drawGrid) {
        const effW = (state.tileOrient === "vertical") ? shortSide : longSide;
        const effH = (state.tileOrient === "vertical") ? longSide : shortSide;

        if (state.tileOrient === "horizontal") {
          const rowCount = Math.ceil(wallHin / effH);
          for (let r = 0; r <= rowCount; r++) {
            const y = +(counterY - r * effH * S).toFixed(1);
            gridSvg += `<line x1="${wx0}" y1="${y}" x2="${(wx0 + wpx).toFixed(1)}" y2="${y}" stroke="#C8B9A6" stroke-width="0.65"/>`;
            if (r < rowCount) {
              const yBot = +(counterY - r * effH * S).toFixed(1);
              const yTop = +(counterY - (r + 1) * effH * S).toFixed(1);
              let offsetIn = 0;
              if (state.tilePattern === "brick" && r % 2 === 1) offsetIn = effW / 2;
              else if (state.tilePattern === "third") offsetIn = (r % 3) * (effW / 3);
              const kMax = Math.ceil(wallWin / effW) + 2;
              for (let k = -kMax; k <= kMax; k++) {
                const x = +(clX5 + (k * effW + offsetIn) * S).toFixed(1);
                if (x > wx0 - 1 && x < wx0 + wpx + 1) {
                  gridSvg += `<line x1="${x}" y1="${yTop}" x2="${x}" y2="${yBot}" stroke="#C8B9A6" stroke-width="0.65"/>`;
                }
              }
            }
          }
        } else if (state.tileOrient === "vertical") {
          const colHalf = Math.ceil((wallWin / 2) / effW) + 2;
          for (let c = -colHalf; c <= colHalf; c++) {
            const x = +(clX5 + c * effW * S).toFixed(1);
            gridSvg += `<line x1="${x}" y1="${wy0}" x2="${x}" y2="${counterY}" stroke="#C8B9A6" stroke-width="0.65"/>`;
            const xNext = +(clX5 + (c + 1) * effW * S).toFixed(1);
            let yOffIn = 0;
            if (state.tilePattern === "brick" && Math.abs(c) % 2 === 1) yOffIn = effH / 2;
            else if (state.tilePattern === "third") yOffIn = (((c % 3) + 3) % 3) * (effH / 3);
            const rMax = Math.ceil(wallHin / effH) + 2;
            for (let r = -1; r <= rMax; r++) {
              const y = +(counterY - (r * effH + yOffIn) * S).toFixed(1);
              if (y > wy0 - 1 && y < counterY + 1) {
                gridSvg += `<line x1="${x}" y1="${y}" x2="${xNext}" y2="${y}" stroke="#C8B9A6" stroke-width="0.65"/>`;
              }
            }
          }
        } else if (state.tileOrient === "diagonal" || (state.tileOrient === "herringbone" && isSquare)) {
          const span = 62;
          let inner = "";
          const rMax = Math.ceil(span / effH) + 1;
          const kMax = Math.ceil(span / effW) + 1;
          for (let r = -rMax; r <= rMax; r++) {
            const y = +(wallMidY + r * effH * S).toFixed(1);
            inner += `<line x1="${(190 - span * S).toFixed(1)}" y1="${y}" x2="${(190 + span * S).toFixed(1)}" y2="${y}" stroke="#C8B9A6" stroke-width="0.65"/>`;
          }
          for (let k = -kMax; k <= kMax; k++) {
            const x = +(190 + k * effW * S).toFixed(1);
            inner += `<line x1="${x}" y1="${(wallMidY - span * S).toFixed(1)}" x2="${x}" y2="${(wallMidY + span * S).toFixed(1)}" stroke="#C8B9A6" stroke-width="0.65"/>`;
          }
          gridSvg = `<g transform="rotate(45 190 ${wallMidY})">${inner}</g>`;
        } else if (state.tileOrient === "herringbone") {
          const hbL = longSide, hbW = shortSide;
          const bound = 62;
          const pMax = Math.min(36, Math.ceil(bound / hbW) + 2);
          const qMax = Math.min(20, Math.ceil(bound / hbL) + 2);
          let rects = "";
          for (let p = -pMax; p <= pMax; p++) {
            for (let q = -qMax; q <= qMax; q++) {
              const u = p * hbW + q * hbL;
              const v = p * hbW - q * hbL;
              if (Math.abs(u) > bound || Math.abs(v) > bound) continue;
              const hx = +(190 + u * S).toFixed(1);
              const hy = +(wallMidY + v * S).toFixed(1);
              const vx = hx;
              const vy = +(wallMidY + (v + hbW) * S).toFixed(1);
              rects += `<rect x="${hx}" y="${hy}" width="${(hbL * S).toFixed(1)}" height="${(hbW * S).toFixed(1)}" fill="none" stroke="#C8B9A6" stroke-width="0.6"/>`;
              rects += `<rect x="${vx}" y="${vy}" width="${(hbW * S).toFixed(1)}" height="${(hbL * S).toFixed(1)}" fill="none" stroke="#C8B9A6" stroke-width="0.6"/>`;
            }
          }
          gridSvg = `<g transform="rotate(-45 190 ${wallMidY})">${rects}</g>`;
        }
      } else {
        gridSvg = "";
      }
      const emptyCalloutSvg = hasTile ? "" : `
        <g pointer-events="none">
          <rect x="${(wx0 + 8).toFixed(1)}" y="${(counterY - 58).toFixed(1)}" width="${(wpx - 16).toFixed(1)}" height="32" rx="6" fill="#FFFFFF" fill-opacity="0.97" stroke="#C2CCD6" stroke-width="1"/>
          <text class="no-print" x="190" y="${(counterY - 44).toFixed(1)}" text-anchor="middle" font-size="6.2" font-weight="800" fill="#184E77">${L(`${areaShow} sq ft — pick a size or product below`, `${areaShow} ft² — elige medida o producto abajo`, `${areaShow} кв. фут — выберите размер плитки ниже`)}</text>
          <text class="u4-print-only" style="display:none" x="190" y="${(counterY - 44).toFixed(1)}" text-anchor="middle" font-size="6.2" font-weight="800" fill="#184E77">${paperSizeUnknown ? L(`${areaShow} sq ft — size not stated`, `${areaShow} ft² — medida sin indicar`, `${areaShow} кв. фут — размер не указан`) : L(`${areaShow} sq ft — tile not chosen`, `${areaShow} ft² — azulejo sin elegir`, `${areaShow} кв. фут — плитка не выбрана`)}</text>
          <text class="no-print" x="190" y="${(counterY - 33).toFixed(1)}" text-anchor="middle" font-size="5.8" fill="#485563">${L('to preview the live pattern on this wall', 'para ver el patrón en vivo aquí', 'чтобы увидеть раскладку в масштабе 1:1')}</text>
          <text class="u4-print-only" style="display:none" x="190" y="${(counterY - 33).toFixed(1)}" text-anchor="middle" font-size="5.8" fill="#485563">${paperSizeUnknown ? L('pattern not drawn; see live plan', 'sin patrón; ver plano en vivo', 'раскладка не показана') : L('choose size or product in the live plan', 'elige azulejo en el plano en vivo', 'выберите в живом плане')}</text>
        </g>
      `;

      let leftEdgePiecesSvg = "";
      const trimColor = { bullnose: "#A15206", quarter: "#6D28D9", wood: "#2D4A3E", glazed: "#184E77" }[state.tileTrim];
      if (state.tileTrim === "bullnose" || state.tileTrim === "quarter") {
        const pcH = (state.tileTrim === "quarter" ? 12 : Math.max(4, longSide)) * S;
        const fillCol = state.tileTrim === "bullnose" ? "#F3D3A6" : "#E9D5FF";
        for (let y = counterY; y > wy0 + 1; y -= pcH) {
          const yTop = Math.max(wy0, y - pcH);
          const wStrip = state.tileTrim === "bullnose" ? 6 : 5;
          leftEdgePiecesSvg += `<rect x="${(wx0 - (state.tileTrim === 'quarter' ? 4 : 0)).toFixed(1)}" y="${yTop.toFixed(1)}" width="${wStrip}" height="${(y - yTop).toFixed(1)}" rx="1.5" fill="${fillCol}" stroke="${trimColor}" stroke-width="0.9"/>`;
        }
      } else if (state.tileTrim === "wood") {
        leftEdgePiecesSvg = `<rect x="${(wx0 - 6).toFixed(1)}" y="${wy0}" width="6" height="${hpx}" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.4"/>`;
      } else {
        leftEdgePiecesSvg = `<line x1="${wx0}" y1="${wy0}" x2="${wx0}" y2="${counterY}" stroke="#184E77" stroke-width="3.2"/>`;
      }

      const trimSvgLabel = {
        bullnose: L("Bullnose", "Bullnose", "Булноуз"),
        quarter: L("Pencil / 1/4-rnd", "Lápiz / Bocel", "Карандаш"),
        wood: L("Wood trim", "Madera pintada", "Рейка Edwardian"),
        glazed: L("Glazed edge", "Canto esmalt.", "Глаз. торец")
      }[state.tileTrim];

      const orientLabelEn = { horizontal: "HORIZONTAL", vertical: "VERTICAL", diagonal: "45° DIAGONAL", herringbone: isSquare ? "45° DIAMOND" : "HERRINGBONE" }[state.tileOrient];
      const orientLabelEs = { horizontal: "HORIZONTAL", vertical: "VERTICAL", diagonal: "DIAGONAL 45°", herringbone: isSquare ? "DIAMANTE 45°" : "ESPIGA (HERRINGBONE)" }[state.tileOrient];
      const orientLabelRu = { horizontal: "ГОРИЗОНТАЛЬНО", vertical: "ВЕРТИКАЛЬНО", diagonal: "ДИАГОНАЛЬ 45°", herringbone: isSquare ? "РОМБ 45°" : "ЁЛОЧКА" }[state.tileOrient];
      const patLabelEn = (state.tileOrient === "horizontal" || state.tileOrient === "vertical")
        ? ({ stacked: "STACKED", brick: "50% BRICK", third: "1/3 OFFSET" }[state.tilePattern] || "STACKED") : "";
      const patLabelEs = (state.tileOrient === "horizontal" || state.tileOrient === "vertical")
        ? ({ stacked: "ALINEADO", brick: "LADRILLO 50%", third: "DESFASE 1/3" }[state.tilePattern] || "ALINEADO") : "";
      const patLabelRu = (state.tileOrient === "horizontal" || state.tileOrient === "vertical")
        ? ({ stacked: "ШОВ В ШОВ", brick: "ВРАЗБЕЖКУ 50%", third: "СМЕЩЕНИЕ 1/3" }[state.tilePattern] || "ШОВ В ШОВ") : "";

      const w1In = +(leftInAll / 2).toFixed(4);
      const w2In = +(leftInAll + rngInAll + rightInAll / 2).toFixed(4);
      const w1X = +(wx0 + w1In * S).toFixed(1);
      const w2X = +(wx0 + w2In * S).toFixed(1);
      const outY = +(counterY - 8 * S).toFixed(1);
      const screwY = +(counterY - (lineBAffNum - counterInAll) * S).toFixed(1);
      const screwDx = +(4.922 * S).toFixed(1);
      const shroudW = +(8.625 * S).toFixed(1);
      const isCalcOpen = !!state.calcOpenByStep["tile-plan"];

      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L("Step 5 — HardieBacker & Full-Height Tile Plan", "Paso 5 — Plan de HardieBacker y Azulejo al Techo", "Шаг 5 — Основание HardieBacker 1/2\" и раскладка плитки до потолка")}</div>
              <div class="sheet-sub">${ks4DerivedSpan("tile_area", dv.area.state, areaShow + " sq ft", false, dv.area.value)} · ${L(`${areaShow} sq ft total wall`, `Área total ${areaShow} ft²`, `Общая площадь ${areaShow} кв. фут`)}<span class="u4-live-only">${L(" · pick pattern & size or search a product, then calculate", " · elige orientación, medida o busca un producto, y calcula al final", " · выберите схему, размер или товар, затем откройте расчёт")}</span>${hasTile ? "" : `<span class="u4-print-only" style="display:none">${paperSizeUnknown
                ? L(" · product chosen, size not stated: pattern and quantities not drawn", " · producto elegido, medida no indicada: sin patrón ni cantidades", " · товар выбран, размер не указан: раскладка и количество не рассчитаны")
                : L(" · tile not chosen on paper; choose it in the live plan", " · azulejo sin elegir en papel; elígelo en el plano en vivo", " · плитка не выбрана; выберите в живом плане")}</span>`}</div>
            </div>
            <span class="compass">${areaShow} ${L("sq ft", "ft²", "кв. фут")}</span>
          </div>

          ${installStepNavHtml("tile-plan")}
          ${topDragBarHtml()}

          <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin-bottom:9px">
            <div style="padding:7px 9px;border-radius:8px;background:var(--surface);border:1px solid var(--rule)">
              <div style="font-size:10.5px;color:var(--ink-3);font-weight:600;text-transform:uppercase">${L("Total wall area", "Área total pared", "Площадь стены")}</div>
              <div style="font-size:15px;font-weight:800;color:var(--cobalt)">${areaShow} ${L("sq ft", "ft²", "кв. фут")}</div>
              <div style="font-size:10.5px;color:var(--ink-2)">${KV("wall_w")} × ${ap(["ceil_h", "counter_h"])}${fmtFrac(wallHin)}"</div>
            </div>
            <div style="padding:7px 9px;border-radius:8px;background:var(--surface);border:1px solid var(--rule)">
              <div style="font-size:10.5px;color:var(--ink-3);font-weight:600;text-transform:uppercase">${L("Selected tile", "Azulejo elegido", "Выбранная плитка")}</div>
              <div style="font-size:14px;font-weight:800;color:var(--ink)">${hasTile ? `${tw}"×${th}"` : "—"}</div>
              <div style="font-size:10.5px;color:var(--ink-2)">${hasTile ? (isCalcOpen && boxesNeeded ? `${boxesNeeded} ${L("boxes", "cajas", "кор.")} (+${state.tileWastePct}%)` : L("Ready to calculate", "Listo para calcular", "Готово к расчёту")) : L("Pick size below", "Elige abajo", "Выберите размер ниже")}</div>
            </div>
            <div style="padding:7px 9px;border-radius:8px;background:var(--surface);border:1px solid var(--rule)">
              <div style="font-size:10.5px;color:var(--ink-3);font-weight:600;text-transform:uppercase">${L("Est. qty / boxes", "Cajas / cant.", "Расход / коробки")}</div>
              <div style="font-size:15px;font-weight:800;color:var(--pine)">${(hasTile && boxesNeeded != null) ? `${boxesNeeded} ${L("boxes", "cajas", "кор.")}` : (hasTile ? `${orderSqft} ${L("sq ft", "ft²", "кв.фут")}` : "—")}</div>
              <div style="font-size:10.5px;color:var(--ink-2)">${hasTile ? L(`Includes +${state.tileWastePct}% waste`, `Incluye +${state.tileWastePct}% margen`, `С запасом +${state.tileWastePct}%`) : L("Quantities only", "Solo cantidades", "Только количество")}</div>
            </div>
          </div>

          <div class="ks4-svg-wrap" id="s5SvgWrap">
            <svg class="ks4-svg" id="s5Svg" viewBox="0 0 380 292" xmlns="http://www.w3.org/2000/svg">
              <defs>
                <clipPath id="tileWallClip">
                  <rect x="${wx0}" y="${wy0}" width="${wpx}" height="${hpx}"/>
                </clipPath>
              </defs>

              <line x1="20" y1="${wy0}" x2="360" y2="${wy0}" stroke="#131A22" stroke-width="1.8"/>
              <text x="190" y="15" text-anchor="middle" font-size="7.0" font-weight="700" font-family="monospace" fill="#184E77">${hasTile ? L(`CEILING ${KS("ceil_h")} · ${areaShow} SQ FT · ${tw}"×${th}" ${orientLabelEn}${patLabelEn ? " · " + patLabelEn : ""}`, `TECHO ${KS("ceil_h")} · ${areaShow} FT² · ${tw}"×${th}" ${orientLabelEs}${patLabelEs ? " · " + patLabelEs : ""}`, `ПОТОЛОК ${KS("ceil_h")} · ${areaShow} КВ.ФУТ · ${tw}"×${th}" ${orientLabelRu}${patLabelRu ? " · " + patLabelRu : ""}`) : L(`CEILING ${KS("ceil_h")} · WALL ${KS("wall_w")} × ${ap(["ceil_h", "counter_h"])}${fmtFrac(wallHin)}" = ${areaShow} SQ FT`, `TECHO ${KS("ceil_h")} · PARED ${KS("wall_w")} × ${ap(["ceil_h", "counter_h"])}${fmtFrac(wallHin)}" = ${areaShow} FT²`, `ПОТОЛОК ${KS("ceil_h")} · СТЕНА ${KS("wall_w")} × ${ap(["ceil_h", "counter_h"])}${fmtFrac(wallHin)}" = ${areaShow} КВ. ФУТ`)}</text>

              <rect x="${(wx0 - 24).toFixed(1)}" y="${wy0}" width="24" height="${hpx}" fill="#F3F5F8" stroke="#CBD5E1" stroke-width="1" stroke-dasharray="3 2"/>
              <text x="${(wx0 - 12).toFixed(1)}" y="135" text-anchor="middle" font-size="5.6" font-weight="700" fill="#64748B" transform="rotate(-90 ${(wx0 - 12).toFixed(1)} 135)">${L("LONG PAINTED FLAT WALL (UNTILED)", "MURO PLANO PINTADO (SIN AZULEJO)", "КРАШЕНАЯ СТЕНА (БЕЗ ПЛИТКИ)")}</text>

              <rect x="${(wx0 + wpx).toFixed(1)}" y="${wy0}" width="16" height="${hpx}" fill="#E6EBF1" stroke="#64748B" stroke-width="1.1"/>
              <line x1="${(wx0 + wpx).toFixed(1)}" y1="${wy0}" x2="${(wx0 + wpx).toFixed(1)}" y2="${counterY}" stroke="#1B6B46" stroke-width="2.2"/>
              <text x="${(wx0 + wpx + 22).toFixed(1)}" y="66" font-size="6.5" font-weight="700" fill="#1B6B46">${L("NORTH WALL", "MURO NORTE", "СЕВЕРНАЯ СТЕНА")}</text>
              <text x="${(wx0 + wpx + 22).toFixed(1)}" y="75" font-size="6.0" fill="#485563">${L("Inside 90° corner", "Esquina interior 90°", "Внутренний угол 90°")}</text>
              <text x="${(wx0 + wpx + 22).toFixed(1)}" y="84" font-size="5.9" fill="#1B6B46">${L("No trim (silicone)", "Sin remate (silicón)", "Без уголка (силикон)")}</text>

              <rect data-u4-geom="ks4-tile-wall"${dv.area.state !== "known" ? ' data-u4-unresolved="1"' : ""} x="${wx0}" y="${wy0}" width="${wpx}" height="${hpx}" fill="#FBF6EE" stroke="#A15206" stroke-width="1.2"/>
              <g clip-path="url(#tileWallClip)">${gridSvg}</g>

              ${leftEdgePiecesSvg}
              ${state.tileTrimCeiling ? `<line x1="${wx0}" y1="${wy0}" x2="${(wx0 + wpx).toFixed(1)}" y2="${wy0}" stroke="${trimColor}" stroke-width="2.6"/>` : ""}
              <text x="${(wx0 - 28).toFixed(1)}" y="56" text-anchor="end" font-size="6.4" font-weight="700" fill="${trimColor}">${trimSvgLabel}</text>
              <text x="${(wx0 - 28).toFixed(1)}" y="65" text-anchor="end" font-size="6.0" fill="#485563">${L("Left edge (South)", "Orilla Izq. (Sur)", "Левый край (Юг)")}</text>
              <text x="${(wx0 - 28).toFixed(1)}" y="74" text-anchor="end" font-size="5.8" fill="#485563">${L(`Only 1 edge (${+(wallHin / 12).toFixed(1)} ft)`, `Solo 1 lado (${+(wallHin / 12).toFixed(1)} ft)`, `Только 1 край (${+(wallHin / 12).toFixed(1)} фут)`)}</text>

              <rect x="${(clX5 - shroudW / 2).toFixed(1)}" y="${wy0}" width="${shroudW}" height="${Math.max(30, screwY - wy0).toFixed(1)}" fill="rgba(220,226,233,0.44)" stroke="#6E7D8C" stroke-dasharray="3 2"/>
              <circle cx="${(clX5 - screwDx).toFixed(1)}" cy="${screwY}" r="3" fill="#B42318" stroke="#FFFFFF" stroke-width="0.9"/>
              <circle cx="${(clX5 + screwDx).toFixed(1)}" cy="${screwY}" r="3" fill="#B42318" stroke="#FFFFFF" stroke-width="0.9"/>
              <line x1="${(clX5 + screwDx + 4).toFixed(1)}" y1="${screwY}" x2="294" y2="${screwY}" stroke="#B42318" stroke-width="0.9"/>
              <text x="297" y="${screwY - 1}" font-size="6.4" font-weight="700" fill="#B42318">${L("Wet diamond drill", "Broca diamante", "Алмазное сверло")}</text>
              <text x="297" y="${screwY + 8}" font-size="6.0" fill="#78350F">${L("(mount over tile)", "(sobre azulejo)", "(поверх плитки)")}</text>

              <rect x="${(w1X - 9).toFixed(1)}" y="${(outY - 6).toFixed(1)}" width="18" height="12" rx="2" fill="#FFFFFF" stroke="#1B6B46" stroke-width="1.8"/>
              <circle cx="${(w1X - 3.5).toFixed(1)}" cy="${outY}" r="1.5" fill="#1B6B46"/>
              <circle cx="${(w1X + 3.5).toFixed(1)}" cy="${outY}" r="1.5" fill="#1B6B46"/>
              <line x1="76" y1="${outY}" x2="${(w1X - 10).toFixed(1)}" y2="${outY}" stroke="#1B6B46" stroke-width="1"/>
              <text x="73" y="${outY - 2}" text-anchor="end" font-size="6.6" font-weight="700" fill="#1B6B46">${L("OUTLET W1", `W1 (${fmtFrac(w1In)}")`, "РОЗЕТКА W1")}</text>
              <text x="73" y="${outY + 7}" text-anchor="end" font-size="5.8" fill="#485563">${L(`${fmtFrac(w1In)}" · 1" mud ring`, '20A · anillo 1"', `${fmtFrac(w1In)}" · рамка 1"`)}</text>

              <rect x="${(w2X - 9).toFixed(1)}" y="${(outY - 6).toFixed(1)}" width="18" height="12" rx="2" fill="#FFFFFF" stroke="#1B6B46" stroke-width="1.8"/>
              <circle cx="${(w2X - 3.5).toFixed(1)}" cy="${outY}" r="1.5" fill="#1B6B46"/>
              <circle cx="${(w2X + 3.5).toFixed(1)}" cy="${outY}" r="1.5" fill="#1B6B46"/>
              <line x1="${(w2X + 10).toFixed(1)}" y1="${outY}" x2="294" y2="${outY}" stroke="#1B6B46" stroke-width="1"/>
              <text x="297" y="${outY - 2}" font-size="6.6" font-weight="700" fill="#1B6B46">${L("OUTLET W2", `W2 (${fmtFrac(w2In)}")`, "РОЗЕТКА W2")}</text>
              <text x="297" y="${outY + 7}" font-size="5.8" fill="#485563">${L(`${fmtFrac(w2In)}" · 1" mud ring`, '20A · anillo 1"', `${fmtFrac(w2In)}" · рамка 1"`)}</text>

              <rect x="${wx0}" y="${counterY}" width="${(leftInAll * S).toFixed(1)}" height="12" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.3"/>
              <rect x="${(wx0 + leftInAll * S).toFixed(1)}" y="${counterY}" width="${(rngInAll * S).toFixed(1)}" height="12" fill="#EEF1F5" stroke="#131A22" stroke-width="1.3"/>
              <rect x="${(wx0 + (leftInAll + rngInAll) * S).toFixed(1)}" y="${counterY}" width="${(rightInAll * S).toFixed(1)}" height="12" fill="#E6EEE8" stroke="#2D4A3E" stroke-width="1.3"/>
              <line x1="${wx0}" y1="${counterY}" x2="${(wx0 + wpx).toFixed(1)}" y2="${counterY}" stroke="#1B6B46" stroke-width="2.4"/>
              <text x="190" y="${(counterY + 24).toFixed(1)}" text-anchor="middle" font-size="6.8" font-weight="700" fill="#1B6B46">${L(`FLAT ${fmtFrac(counterInAll)}" COUNTER — NO 4" STONE CURB (color-matched silicone · drop 1 row behind stove)`, `CUBIERTA PLANA ${fmtFrac(counterInAll)}" — SIN ZOCLO DE PIEDRA 4" (silicón al color · baja 1 fila atrás de estufa)`, `ПЛОСКАЯ СТОЛЕШНИЦА ${fmtFrac(counterInAll)}" — БЕЗ БОРТИКА 4" (силикон в цвет · +1 ряд за плитой)`)}</text>
              <text x="190" y="${(counterY + 35).toFixed(1)}" text-anchor="middle" font-size="6.4" fill="#485563">${L('1/2" HardieBacker 500 (0.42") next to purchased 1/2" drywall (0.50") · feather ~1/16" seam', 'HardieBacker 1/2" (0.42") junto a tablaroca 1/2" comprada (0.50") · emparejar ~1/16" en unión', 'HardieBacker 1/2" (0.42") встык с ГКЛ 1/2" (0.50") · без подкладок, шпаклёвка ~1/16"')}</text>

              ${emptyCalloutSvg}
              ${svgMarksHtml("tile-plan")}
            </svg>
            ${activePinSteerHtml("tile-plan")}
          </div>

          <div class="ks4-controls">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap;font-size:11.5px;font-weight:700;color:var(--ink-2)">
              <span>${L("Select Tile Size:", "Elegir medida de azulejo:", "Выберите размер плитки:")}</span>
              <span style="font-weight:600;color:var(--cobalt)">${productLabel}</span>
            </div>
            <div style="display:flex;gap:4px;flex-wrap:wrap">
              ${Object.entries(TILE_PRESETS).map(([k, p]) => `
                <button class="intent-btn ${state.tileProductKey===k ? 'active' : ''}" data-tilepreset="${k}" type="button">${p.w}"×${p.h}"</button>
              `).join("")}
            </div>

            <div class="slider-row" style="flex-wrap:wrap">
              <span>${L("Orientation:", "Orientación:", "Ориентация:")}</span>
              <div style="display:flex;gap:4px;flex-wrap:wrap">
                <button class="intent-btn ${state.tileOrient==='horizontal' ? 'active' : ''}" data-torient="horizontal" type="button">${L("Horizontal", "Horizontal", "Горизонтально")}</button>
                <button class="intent-btn ${state.tileOrient==='vertical' ? 'active' : ''}" data-torient="vertical" type="button">${L("Vertical", "Vertical", "Вертикально")}</button>
                <button class="intent-btn ${state.tileOrient==='diagonal' ? 'active' : ''}" data-torient="diagonal" type="button">${L("Diagonal 45°", "Diagonal 45°", "Диагональ 45°")}</button>
                <button class="intent-btn ${state.tileOrient==='herringbone' ? 'active' : ''}" data-torient="herringbone" type="button">${L("Herringbone", "Espiga (Herringbone)", "Ёлочка")}</button>
              </div>
            </div>

            ${(state.tileOrient === "horizontal" || state.tileOrient === "vertical") ? `
              <div class="slider-row" style="flex-wrap:wrap">
                <span>${L("Pattern & waste:", "Patrón y cortes:", "Схема раскладки и запас:")}</span>
                <div style="display:flex;gap:4px;flex-wrap:wrap">
                  <button class="intent-btn ${state.tilePattern==='stacked' ? 'active' : ''}" data-tpat="stacked" type="button">${L("Stacked", "Alineado (Stacked)", "Шов в шов")}</button>
                  <button class="intent-btn ${state.tilePattern==='brick' ? 'active' : ''}" data-tpat="brick" type="button">${L("50% Brick", "Ladrillo 50%", "Вразбежку 50%")}</button>
                  <button class="intent-btn ${state.tilePattern==='third' ? 'active' : ''}" data-tpat="third" type="button">${L("1/3 Offset", "Desfase 1/3", "Смещение 1/3")}</button>
                  <button class="intent-btn ${state.tileWastePct===10 ? 'active' : ''}" data-twaste="10" type="button">+10%</button>
                  <button class="intent-btn ${state.tileWastePct===15 ? 'active' : ''}" data-twaste="15" type="button">+15%</button>
                  <button class="intent-btn ${state.tileWastePct===20 ? 'active' : ''}" data-twaste="20" type="button">+20%</button>
                </div>
              </div>
            ` : `
              <div class="slider-row" style="flex-wrap:wrap">
                <span>${L("Pattern & diagonal waste:", "Patrón y cortes diagonales:", "Диагональный запас на подрезку:")}</span>
                <div style="display:flex;gap:4px;flex-wrap:wrap">
                  <button class="intent-btn ${state.tileWastePct===15 ? 'active' : ''}" data-twaste="15" type="button">+15%</button>
                  <button class="intent-btn ${state.tileWastePct===20 ? 'active' : ''}" data-twaste="20" type="button">+20% ${L("(rec.)", "(rec.)", "(рек.)")}</button>
                  <button class="intent-btn ${state.tileWastePct===25 ? 'active' : ''}" data-twaste="25" type="button">+25%</button>
                </div>
              </div>
            `}
            ${(state.tileOrient === "herringbone" && hasTile && isSquare) ? `
              <div class="status-strip warn">${L('Note: Herringbone needs a rectangular tile (like 2.5"×8" or 3"×6") — showing 45° diamond for square tile.', 'Nota: El patrón espiga (Herringbone) requiere azulejo rectangular (como 2.5"×8" o 3"×6") — mostrando diamante 45° para pieza cuadrada.', 'Примечание: Раскладка «ёлочкой» требует прямоугольной плитки (например, 2.5"×8" или 3"×6") — для квадрата показан ромб 45°.')}</div>
            ` : ""}

            <div style="font-size:11.5px;font-weight:700;color:var(--cobalt);margin-top:2px">
              ${L("Product lookup (name, URL or photo — shows a result for you to confirm; nothing changes until you use it):", "Buscar producto (nombre, URL o foto — muestra un resultado para que lo confirmes; nada cambia hasta que lo usas):", "Поиск плитки (название, ссылка или фото — результат нужно подтвердить; ничего не меняется, пока вы его не выберете):")}
            </div>
            <div style="display:flex;gap:5px;flex-wrap:wrap;align-items:center">
              <input id="tileUrlIn" type="text" value="${state.tileUrlInput.replace(/"/g, "&quot;")}" placeholder="${L("Paste store product URL or type tile name / SKU...", "Pega link de tienda o escribe nombre / SKU del azulejo...", "Вставьте ссылку магазина или введите название / артикул плитки…")}" style="flex:1;min-width:170px;height:31px;padding:0 9px;border-radius:6px;border:1px solid var(--rule-strong);background:var(--surface);font-size:12px;color:var(--ink)">
              <button class="mini-btn primary" id="tileUrlFillBtn" type="button" ${state.tileLookupBusy ? "disabled" : ""}>${state.tileLookupBusy ? L("Searching...", "Buscando...", "Поиск…") : L("Search / Add", "Buscar / Agregar", "Найти / Добавить")}</button>
              <button class="mini-btn" id="tileCamBtn" type="button" ${state.tileLookupBusy ? "disabled" : ""}>📷 ${L("Camera / Photo", "Cámara / Foto", "Камера / Фото")}</button>
              <input id="tileCamInput" type="file" accept="image/*" capture="environment" style="display:none">
            </div>
            ${(state.tileLookupNoteEn || state.tileSnapPreview) ? `
              <div style="display:flex;align-items:flex-start;gap:8px;padding:7px 9px;border-radius:6px;background:var(--surface);border:1px solid var(--rule);font-size:11.5px;color:var(--ink-2);line-height:1.45">
                ${state.tileSnapPreview ? `<img src="${state.tileSnapPreview}" alt="${L("Tile label scan", "Escaneo de etiqueta", "Скан этикетки плитки")}" style="width:42px;height:42px;object-fit:cover;border-radius:5px;border:1px solid var(--rule);flex-shrink:0">` : ""}
                <div>${L(state.tileLookupNoteEn, state.tileLookupNoteEs, state.tileLookupNoteRu || state.tileLookupNoteEn)}${ks4LookupButtonsHtml()}</div>
              </div>
            ` : ""}

            <div style="display:flex;align-items:center;justify-content:space-between;gap:6px;margin-top:2px">
              <span style="font-size:11.5px;font-weight:700;color:var(--ink-2)">${L("Custom tile dimensions:", "Medida manual y rendimiento:", "Ручной ввод размеров плитки:")}</span>
              <button class="intent-btn ${state.tileShowCustom ? 'active' : ''}" id="toggleCustomTileBtn" type="button">${state.tileShowCustom ? "▾ " : "+ "}${L("Add custom", "Agregar medida", "Свой размер")}</button>
            </div>
            ${state.tileShowCustom ? `
              <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;font-size:11.5px;padding:7px;border-radius:7px;background:var(--surface);border:1px solid var(--rule)">
                <label style="display:grid;gap:2px;font-weight:600;color:var(--ink-2)">
                  ${L('Width "', 'Ancho "', 'Ширина "')}
                  <input id="tileWIn" type="number" step="0.25" min="1" max="24" value="${tw ?? ""}" placeholder="3" style="height:30px;padding:0 6px;border-radius:6px;border:1px solid var(--rule-strong);background:var(--paper);color:var(--ink)">
                </label>
                <label style="display:grid;gap:2px;font-weight:600;color:var(--ink-2)">
                  ${L('Height "', 'Alto "', 'Высота "')}
                  <input id="tileHIn" type="number" step="0.25" min="1" max="24" value="${th ?? ""}" placeholder="6" style="height:30px;padding:0 6px;border-radius:6px;border:1px solid var(--rule-strong);background:var(--paper);color:var(--ink)">
                </label>
                <label style="display:grid;gap:2px;font-weight:600;color:var(--ink-2)">
                  ${L('sf / box', 'ft²/caja', 'кв.фут/кор.')}
                  <input id="tileBoxIn" type="number" step="0.1" min="1" max="40" value="${boxSqft ?? ""}" placeholder="10" style="height:30px;padding:0 6px;border-radius:6px;border:1px solid var(--rule-strong);background:var(--paper);color:var(--ink)">
                </label>
              </div>
            ` : ""}

            <div style="padding:10px 11px;border-radius:12px;background:var(--surface);border:1.5px solid var(--rule-strong);display:grid;gap:7px;margin-top:4px">
              <div style="font-size:11.5px;font-weight:700;color:var(--ink)">
                ${L("Zero-metal edge & bullnose finishes (Left edge only = 7.1 ft · North side meets wall):", "Acabado de orilla SIN metal (solo borde Izq. = 7.1 ft · lado Norte muere en muro):", "Варианты левого (южного) края БЕЗ металла (7.1 фута · северный край упирается в угол):")}
              </div>
              <div style="display:flex;gap:4px;flex-wrap:wrap">
                <button class="intent-btn ${state.tileTrim==='bullnose' ? 'active' : ''}" data-ttrim="bullnose" type="button">${L("Ceramic Bullnose", "Bullnose cerámico", "Керамический булноуз")}</button>
                <button class="intent-btn ${state.tileTrim==='quarter' ? 'active' : ''}" data-ttrim="quarter" type="button">${L("Pencil / 1/4-Round", "Lápiz / Cuarto bocel", "Карандаш / четверть")}</button>
                <button class="intent-btn ${state.tileTrim==='wood' ? 'active' : ''}" data-ttrim="wood" type="button">${L("Painted Wood Trim", "Madera Edwardian", "Деревянная рейка Edwardian")}</button>
                <button class="intent-btn ${state.tileTrim==='glazed' ? 'active' : ''}" data-ttrim="glazed" type="button">${L("Glazed-Edge Tile", "Canto esmaltado", "Глазурованный торец")}</button>
                <button class="intent-btn ${state.tileTrimCeiling ? 'active' : ''}" id="tileTrimCeilBtn" type="button">${state.tileTrimCeiling ? "✓ " : "+ "}${L("Cap ceiling", "Remate techo", "Кромка у потолка")}</button>
              </div>
              ${trimWarnEn ? `<div class="status-strip warn">${L(trimWarnEn, trimWarnEs, trimWarnRu)}</div>` : ""}
              <div>
                <div style="font-size:11px;font-weight:700;color:var(--ink-2);margin-bottom:4px">
                  ${L("Close-up top-down mockup against the long painted flat wall:", "Vista superior ampliada contra el muro plano pintado:", "Узел примыкания левого края к окрашенной стене (вид сверху):")}
                </div>
                <svg viewBox="0 0 380 68" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;display:block;border-radius:7px;background:var(--paper);border:1px solid var(--rule)">
                  ${cornerDetailSvg}
                </svg>
                <div style="font-size:11.3px;color:var(--ink-2);margin-top:5px;line-height:1.45">${L(edgeDescEn, edgeDescEs, edgeDescRu)}</div>
              </div>
            </div>

            ${calcMaterialsBlockHtml("tile-plan", false, { hasTile, tw, th, grossSqft, orderSqft, boxesNeeded, billedSqft, tilesNeeded, tileTotalCost, hardieSheets, trimCost, hardieSuppliesCost, trimShortEn, trimShortEs, trimShortRu, edgeFt: +(wallHin / 12).toFixed(1) })}
          </div>

          ${markEditorAndListHtml("tile-plan")}

          <div class="key-facts">
            <div class="u4h-info-title">${L("Tile Edge, Counter & Outlet Summary", "Resumen de Orilla, Cubierta y Contactos", "Сводка по кромке, столешнице и розеткам")}</div>
            <div class="u4h-kv-grid">
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("Zero-Metal Edges", "Orilla sin Metal", "Без металла")}</span><span class="u4h-kv-val">${L("Right corner = 100% silicone; Left edge = ceramic bullnose/liner, glazed edge, or painted wood trim", "Derecha = silicón 100%; Izquierda = bullnose/lápiz cerámico, canto esmaltado o madera pintada", "Справа = силикон; Слева = керамический булноуз, глазурованный край или деревянная планка")}</span><span class="u4h-cut-pill">Zero metal</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("No 4\" Stone Curb", "Sin Zoclo 4\"", "Без бортика 4\"")}</span><span class="u4h-kv-val">${L("Run flat counter straight to wall; start tile on slab with silicone and drop 1 row behind stove", "Cubierta plana directo al muro; inicia azulejo con silicón y baja 1 fila detrás de la estufa", "Столешница вплотную к стене; плитка от камня на силиконе и на 1 ряд ниже за плитой")}</span><span class="u4h-cut-pill">Flat slab</span></div>
              <div class="u4h-kv-row"><span class="u4h-kv-key">${L("1/2\" Board & Rings", "Placa 1/2\" y Anillos", "ГВЛ 1/2\" и рамки")}</span><span class="u4h-kv-val">${L(`1/2" HardieBacker meets 1/2" drywall with zero stud shims; install 1" tile rings on W1 (${fmtFrac(w1In)}") & W2 (${fmtFrac(w2In)}")`, `HardieBacker 1/2" junto a tablaroca 1/2" sin calzas; pon anillos de 1" en W1 (${fmtFrac(w1In)}") y W2 (${fmtFrac(w2In)}")`, `HardieBacker 1/2" и ГКЛ 1/2" без подкладок; рамки 1" на розетках W1 (${fmtFrac(w1In)}") и W2 (${fmtFrac(w2In)}")`)}</span><span class="u4h-cut-pill">1" rings</span></div>
            </div>
            <details style="margin-top:8px;"><summary style="cursor:pointer;font-weight:600;font-size:0.84rem;">${L("Manufacturer Manuals", "Manuales de Fábrica", "Инструкции")}</summary>${manualLinksBarHtml()}</details>
          </div>

          ${renderSheetPager("tile-plan")}
        </div>
      `;

      // Wire common tile presets (tap again to deselect)
      document.querySelectorAll("[data-tilepreset]").forEach(b => {
        b.onclick = () => {
          const k = b.dataset.tilepreset;
          const p = TILE_PRESETS[k];
          if (!p) return;
          state.tileProductKey = k;
          state.tileSelected = null;
          state.tileW = p.w;
          state.tileH = p.h;
          state.tileBoxSqft = p.box;
          state.tilePriceSqft = null;
          state.tileWastePct = p.waste;
          state.tilePattern = p.pat;
          state.tileOrient = p.orient;
          state.tileCustomName = "";
          state.tileLookupNoteEn = "";
          state.tileLookupNoteEs = "";
          state.tileLookupNoteRu = "";
          state.tileLookup = null;
          renderDrawer();
        };
      });

      document.getElementById("toggleCustomTileBtn").onclick = () => {
        state.tileShowCustom = !state.tileShowCustom;
        renderDrawer();
      };

      // Product lookup: the result is shown as a proposal; nothing is applied until "Use this tile" or a picked suggestion.
      async function runProductLookup(payload, rawInput, fileName) {
        state.tileLookupBusy = true;
        renderDrawer();
        let r = null;
        try {
          const ctrl = new AbortController();
          const timer = setTimeout(() => ctrl.abort(), 14000);
          const resp = await fetch(U4_PRODUCT_LOOKUP_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(Object.assign({ category: "tile", check_matching_trim_parts: true }, payload)),
            signal: ctrl.signal
          });
          clearTimeout(timer);
          if (resp.ok) r = ks4NormalizeLookup(await resp.json());
        } catch (_) {
          r = null;
        }
        if (!r || r.outcome === "unavailable") {
          const off = (rawInput || "").trim() ? ks4OfflineTileSuggestions(rawInput) : [];
          r = Object.assign({ outcome: "unavailable", proposal: null, candidates: [], method: null, source: null, reason: null, conflicts: [], guidance: null, urlNotRetrieved: false }, r || {});
          if (off.length) Object.assign(r, { outcome: "offline_suggestions", candidates: off, backendMethod: r.method || null, method: "offline_catalog" });
        }
        /* A new lookup is only an attempt or proposal: it never replaces the committed selection or its dependent figures. */
        if (state.tileProductKey === "lookup" && state.tileSelected) r.selected = state.tileSelected;
        state.tileLookup = r;
        state.tileLookupNoteEn = ks4LookupNote(r, "en");
        state.tileLookupNoteEs = ks4LookupNote(r, "es");
        state.tileLookupNoteRu = ks4LookupNote(r, "ru");
        state.tileLookupBusy = false;
        renderDrawer();
      }

      function triggerSearchOrUrl(raw) {
        const val = (raw || "").trim();
        state.tileUrlInput = val;
        if (!val) {
          showToast(L("Enter a product name or URL first", "Escribe un nombre o pega un link primero", "Сначала введите название или вставьте ссылку на плитку"));
          return;
        }
        const isUrl = /^https?:\/\//i.test(val) || /\.[a-z]{2,}\//i.test(val);
        runProductLookup(isUrl ? { url: val } : { query: val }, val, "");
      }
      document.getElementById("tileUrlFillBtn").onclick = () => triggerSearchOrUrl(document.getElementById("tileUrlIn").value);
      document.getElementById("tileUrlIn").onkeydown = (e) => { if (e.key === "Enter") triggerSearchOrUrl(e.target.value); };

      // Wire Camera / Photo box-label scanner to live backend + preview
      document.getElementById("tileCamBtn").onclick = () => document.getElementById("tileCamInput").click();
      document.getElementById("tileCamInput").onchange = (e) => {
        const f = e.target.files && e.target.files[0];
        if (!f) return;
        const reader = new FileReader();
        reader.onload = () => {
          state.tileSnapPreview = reader.result;
          runProductLookup({ image_base64: reader.result, image_mime: f.type || "image/jpeg" }, "", f.name || "photo.jpg");
        };
        reader.readAsDataURL(f);
      };

      document.querySelectorAll("[data-tlk]").forEach((btn) => {
        btn.onclick = () => {
          const r = state.tileLookup;
          if (!r) return;
          const k = btn.dataset.tlk;
          if (k === "use") ks4UseLookupProduct(r.proposal, "used lookup match");
          else ks4UseLookupProduct((r.candidates || [])[Number(k.slice(1))], "picked suggestion");
          renderDrawer();
        };
      });

      // Wire custom inputs (only mounted when + Add custom is toggled open)
      const wIn = document.getElementById("tileWIn");
      const hIn = document.getElementById("tileHIn");
      const bIn = document.getElementById("tileBoxIn");
      const pIn = document.getElementById("tilePriceIn");
      if (wIn) wIn.onchange = (e) => { state.tileW = e.target.value ? Number(e.target.value) : null; state.tileProductKey = "custom"; state.tileSelected = null; state.tileCustomName = ""; renderDrawer(); };
      if (hIn) hIn.onchange = (e) => { state.tileH = e.target.value ? Number(e.target.value) : null; state.tileProductKey = "custom"; state.tileSelected = null; state.tileCustomName = ""; renderDrawer(); };
      if (bIn) bIn.onchange = (e) => { state.tileBoxSqft = e.target.value ? Number(e.target.value) : null; renderDrawer(); };
      if (pIn) pIn.onchange = (e) => { state.tilePriceSqft = e.target.value ? Number(e.target.value) : null; renderDrawer(); };

      // Wire Orientation, Pattern, Waste, Zero-Metal Edge & Collapsed Calculate Materials
      document.querySelectorAll("[data-torient]").forEach(b => {
        b.onclick = () => {
          state.tileOrient = b.dataset.torient;
          if ((state.tileOrient === "diagonal" || state.tileOrient === "herringbone") && state.tileWastePct < 20) {
            state.tileWastePct = 20;
          }
          renderDrawer();
        };
      });
      document.querySelectorAll("[data-tpat]").forEach(b => b.onclick = () => { state.tilePattern = b.dataset.tpat; renderDrawer(); });
      document.querySelectorAll("[data-twaste]").forEach(b => b.onclick = () => { state.tileWastePct = Number(b.dataset.twaste); renderDrawer(); });
      document.querySelectorAll("[data-ttrim]").forEach(b => b.onclick = () => { state.tileTrim = b.dataset.ttrim; renderDrawer(); });
      document.getElementById("tileTrimCeilBtn").onclick = () => { state.tileTrimCeiling = !state.tileTrimCeiling; renderDrawer(); };
      wireCalcMaterials();
      wireInteractiveSvgMarks("tile-plan", "s5Svg", "s5SvgWrap");

    } else {
      const backTarget = state.prevPlanBeforeManual || "ks4-live";
      toolEl.innerHTML = `
        <button class="mini-btn" id="manualBackTopBtn" type="button">← ${L("Back to plan", "Volver al plan", "Назад к плану")}</button>
        <span style="font-weight:600;color:var(--ink);flex:1;text-align:center">${L(active.titleEn, active.titleEs, active.titleRu)}</span>
        ${active.driveUrl ? `<a class="mini-btn primary" href="${active.driveUrl}" target="_blank" rel="noopener">${L("Open PDF ↗", "Abrir PDF ↗", "Открыть PDF ↗")}</a>` : ""}
      `;
      document.getElementById("manualBackTopBtn").onclick = () => { state.prevPlanBeforeManual = null; openPlan(backTarget); };
      bodyEl.innerHTML = `
        <div class="sheet-card">
          <div class="sheet-head">
            <div>
              <div class="sheet-title">${L(active.titleEn, active.titleEs, active.titleRu)}</div>
              <div class="sheet-sub">${L(active.subEn, active.subEs, active.subRu)}</div>
            </div>
            <button class="mini-btn" id="manualBackCardBtn" type="button">← ${L("Back", "Regresar", "Назад")}</button>
          </div>
          ${active.pages.map((pg) => `
            <div style="padding:10px 0;border-bottom:1px solid var(--rule)">
              <div style="font-size:13.5px;font-weight:700;color:var(--ink);margin-bottom:4px">${L(pg.titleEn || pg.title, pg.titleEs || pg.titleEn || pg.title, pg.titleRu || pg.titleEn || pg.title)}</div>
              <p style="margin:0;font-size:13px;color:var(--ink-2);line-height:1.5">${L(pg.bodyEn || pg.body, pg.bodyEs || pg.bodyEn || pg.body, pg.bodyRu || pg.bodyEn || pg.body)}</p>
            </div>
          `).join("")}
          <div class="manual-links" style="margin-top:12px">
            <button class="manual-link" id="manualBackFootBtn" type="button" style="cursor:pointer">← ${L("Return to previous screen", "Volver a la pantalla anterior", "Вернуться на предыдущий экран")}</button>
            ${active.driveUrl ? `<a class="manual-link" href="${active.driveUrl}" target="_blank" rel="noopener">↗ ${L("Open full official manual", "Abrir manual oficial completo", "Открыть полный официальный паспорт")}</a>` : ""}
            ${active.specUrl ? `<a class="manual-link" href="${active.specUrl}" target="_blank" rel="noopener">↗ ${L("Open spec sheet / portal", "Abrir ficha técnica", "Открыть спецификацию")}</a>` : ""}
          </div>
          ${renderSheetPager(active.id)}
        </div>
      `;
      document.getElementById("manualBackCardBtn").onclick = () => { state.prevPlanBeforeManual = null; openPlan(backTarget); };
      document.getElementById("manualBackFootBtn").onclick = () => { state.prevPlanBeforeManual = null; openPlan(backTarget); };
    }

    // Wire sheet-to-sheet navigation buttons inside drawer body!
    bodyEl.querySelectorAll("[data-jump-sheet]").forEach(btn => {
      btn.onclick = () => openPlan(btn.dataset.jumpSheet);
    });
  }

  function applyHashRoute() {
    const h = (window.location.hash || "").replace(/^#/, "");
    if (h === "view=blueprint") {
      setAppMode("blueprint");
      return;
    }
    const STEP_ALIASES = {
      layout: "ks4-live",
      wall: "ks4-live",
      blocking: "hood-s1",
      hood: "hood-s2",
      vent: "hood-s2",
      gas: "range-gas",
      outlet: "range-gas",
      tile: "tile-plan"
    };
    const m = h.match(/^step=([a-z0-9-]+)$/i);
    if (m) {
      const key = STEP_ALIASES[m[1].toLowerCase()] || m[1];
      if (PLANS[key]) openPlan(key);
    }
  }

  function boot5StepGuide() {
    if (params.get("print") === "1") {
      setAppMode("blueprint");
      return;
    }
    document.getElementById("u4gLangBtn")?.addEventListener("click", () => {
      const order = ["en", "es", "ru"];
      state.lang = order[(order.indexOf(normLang(state.lang)) + 1) % order.length];
      if (window.U4PLAN && typeof window.U4PLAN.setLang === "function") {
        window.U4PLAN.setLang(state.lang);
      }
      renderAll();
    });
    document.getElementById("u4gThemeBtn")?.addEventListener("click", () => {
      state.theme = state.theme === "light" ? "dark" : "light";
      renderTopChrome();
    });
    document.getElementById("u4gPdfBtn")?.addEventListener("click", triggerBlueprintPdfExport);
    document.getElementById("u4gBlueprintBtn")?.addEventListener("click", () => setAppMode("blueprint"));
    document.getElementById("u4gBpReturnBtn")?.addEventListener("click", () => setAppMode("guide"));

    document.getElementById("btn-lang")?.addEventListener("click", () => {
      setTimeout(() => {
        if (window.U4PLAN && typeof window.U4PLAN.getLang === "function") {
          state.lang = normLang(window.U4PLAN.getLang());
          renderAll();
        }
      }, 20);
    });

    function toFiniteNum(rawVal) {
      if (rawVal === null || rawVal === undefined || typeof rawVal === "boolean" || typeof rawVal === "object") return null;
      if (typeof rawVal === "string" && rawVal.trim() === "") return null;
      const n = Number(rawVal);
      return Number.isFinite(n) ? n : null;
    }

    function readDimVal(dims, key) {
      if (!dims || typeof dims !== "object" || !(key in dims)) return null;
      const raw = dims[key];
      if (raw === null || raw === undefined) return null;
      if (typeof raw === "object") return toFiniteNum(raw.value);
      return toFiniteNum(raw);
    }

    function applyLiveKs4Data(payload, meta, truth) {
      const data = (payload && payload.data && typeof payload.data === "object" && !payload.dimensions && !payload.measured_dimensions)
        ? payload.data
        : payload;
      if (!data || typeof data !== "object") return false;
      const dims = data.dimensions || data.measured_dimensions || null;
      const opts = data.options || null;
      let applied = false;

      const ts = data.takeoff_settings || null;
      /* P4 S3: the declared facts are validated and applied together (applyKs4FactInput); a rejected input
         changes nothing here, keeps the last accepted revision and is reported as not accepted. */
      if (!applyKs4FactInput(data, meta)) { renderAll(); return false; }
      let guideApplied = true;
      if (opts && typeof opts === "object") {
        if (opts.floor_condition === "finished_installed") { state.floorInstalled = true; guideApplied = true; }
        else if (opts.floor_condition === "bare_subfloor") { state.floorInstalled = false; guideApplied = true; }
        if (opts.stud_layout === "center_stud" || opts.stud_layout === "2bay") { state.studLayout = "2bay"; guideApplied = true; }
        else if (opts.stud_layout === "one_bay" || opts.stud_layout === "1bay") { state.studLayout = "1bay"; guideApplied = true; }
        if (opts.rear_trim === "island_trim_1in") { state.vikingTrim = "island1"; guideApplied = true; }
        else if (opts.rear_trim === "backguard_high") { state.vikingTrim = "high8"; guideApplied = true; }
      }
      if (ts && typeof ts === "object") {
        const wp = toFiniteNum(ts.waste_pct);
        if (wp !== null && wp >= 0 && wp <= 50) { state.tileWastePct = wp; guideApplied = true; }
        const bs = toFiniteNum(ts.tile_box_sqft);
        if (bs !== null && bs >= 0.1 && bs <= 200) { state.tileBoxSqft = bs; guideApplied = true; }
        const trimMap = { ceramic_bullnose: "bullnose", ceramic_pencil: "quarter", painted_wood_trim: "wood", glazed_edge_tile: "glazed" };
        if (ts.south_edge_trim && trimMap[ts.south_edge_trim]) { state.tileTrim = trimMap[ts.south_edge_trim]; guideApplied = true; }
        if (typeof ts.cap_ceiling === "boolean") { state.tileTrimCeiling = ts.cap_ceiling; guideApplied = true; }
      }
      let renApplied = false;
      if (window.U4PLAN && typeof window.U4PLAN.applyLiveData === "function") {
        renApplied = (window.U4PLAN.applyLiveData(data, meta, truth) === true);
      }
      applied = guideApplied;   /* the printed guide decides acceptance; the hidden renderer only follows it */
      state.liveRev = ks4Input.rev;
      renderAll();
      return true;
    }

    async function reloadLiveKs4() {
      const urls = [
        "/api/unit4/plans/kitchen-west-ks4?live_refresh=1",
        "../../content/data/kitchen-west-ks4-plan-data.json?t=" + Date.now()
      ];
      for (const u of urls) {
        try {
          const res = await fetch(u, { cache: "no-store" });
          if (res && res.ok) {
            const payload = await res.json();
            if (applyLiveKs4Data(payload, null, { source: u.indexOf("/api/") === 0 ? "live-8444" : "local-seed" })) {
              return true;
            }
          }
        } catch (_) {}
      }
      return false;
    }

    if (window.U4PlanNav && document.getElementById("u4hTopbar")) {
      window.U4PlanNav.init({
        planId: "kitchen-west-ks4",
        headerEl: document.getElementById("u4hTopbar"),
        onPlanData: (data, meta, truth) => applyLiveKs4Data(data, meta, truth),
        onRefresh: (truth) => applyLiveKs4Data(truth, truth && truth.meta, truth),
        onRefreshFailed: () => { ks4Input.staleReason = L("plan data could not be loaded", "no se pudieron cargar los datos del plano", "не удалось загрузить данные плана"); renderAll(); },
        onLangChange: (l) => {
          state.lang = normLang(l);
          if (window.U4PLAN && typeof window.U4PLAN.setLang === "function") window.U4PLAN.setLang(state.lang);
          renderAll();
          if (window.U4LiveAi) window.U4LiveAi.refreshPrompts();
        },
        onThemeChange: (th) => {
          state.theme = th === "dark" ? "dark" : "light";
          renderTopChrome();
        }
      });
      state.lang = normLang(window.U4PlanNav.getLang());
      state.theme = window.U4PlanNav.getTheme() === "dark" ? "dark" : "light";
      if (window.U4PLAN && typeof window.U4PLAN.setLang === "function") {
        try { window.U4PLAN.setLang(state.lang); } catch (_) {}
      }
    }
    if (window.U4LiveAi) {
      window.U4LiveAi.init({
        planId: "kitchen-west-ks4",
        room: "kitchen",
        titleEn: "Kitchen West Range & Hood Wall",
        titleEs: "Cocina: Muro de Estufa y Campana",
        titleRu: "Кухня: Западная стена плиты и вытяжки",
        getContext: () => "Step=" + (currentSheetKey() || state.activeTab) + ", HoodBottomAFF=" + state.hoodAff + "in, FloorInstalled=" + state.floorInstalled + ", StudLayout=" + state.studLayout + ", VentRoute=roof (dedicated, through roof), TileTrim=" + state.tileTrim + " (zero metal trim, zero 45deg miter).",
        quickPrompts: (lang) => lang === "ru"
          ? ["На какой высоте закладная 2×10 от чернового пола?", "Где ставится подрозетник 15А для вытяжки?", "Чем закрывается левый край плитки без металла?"]
          : (lang === "es"
            ? ["¿Altura del bloque 2×10 desde subpiso?", "¿Dónde va la caja 15A de la campana?", "¿Por qué cero metal en la orilla del azulejo?"]
            : ["What height is the 2×10 block off bare subfloor?", "Where does the 15A hood box go?", "Why zero metal edge trim on the tile?"])
      });
    }
    setAppMode("guide");
    renderAll();
    applyHashRoute();
    window.addEventListener("hashchange", applyHashRoute);

    window.U4GUIDE = {
      getStep: () => state.activeTab === "range-hood-plan" ? state.installStep : state.activeTab,
      openStep: (id) => openPlan(id),
      setLang: (l) => { state.lang = normLang(l); if (window.U4PLAN) window.U4PLAN.setLang(state.lang); renderAll(); },
      setMode: (m) => setAppMode(m),
      applyLiveData: (data, meta, truth) => applyLiveKs4Data(data, meta, truth),
      reloadLive: () => reloadLiveKs4(),
      getState: () => Object.assign({}, state)
    };

    function applyKs4View(args) {
      args = args || {};
      var stepRaw = args.step;
      var target = null;
      if (stepRaw != null && stepRaw !== "") {
        var n = Number(stepRaw);
        if (isFinite(n) && n >= 1 && n <= INSTALL_STEPS.length) {
          target = INSTALL_STEPS[n - 1];
        } else {
          var s = String(stepRaw).toLowerCase().trim();
          var map = {
            layout: "ks4-live", step1: "ks4-live", wall: "ks4-live", west: "ks4-live",
            blocking: "hood-s1", step2: "hood-s1",
            vent: "hood-s2", "15a": "hood-s2", step3: "hood-s2",
            gas: "range-gas", outlet: "range-gas", step4: "range-gas",
            tile: "tile-plan", step5: "tile-plan"
          };
          target = map[s] || (INSTALL_STEPS.indexOf(s) >= 0 ? s : null);
        }
      }
      if (target) {
        openPlan(target);
        if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
          window.U4PlanNav.reportPlanContext();
        }
        return true;
      }
      return false;
    }

    window.U4PlanControl = {
      showView: (args) => applyKs4View(args),
      applyChange: (args) => {
        args = args || {};
        var act = String(args.action || args.target || "").toLowerCase();
        var val = args.value;
        if (act === "hood_aff" || act === "hood_height" || act === "hood") {
          var aff = Math.max(64, Math.min(74, Math.round(Number(val))));
          if (!isFinite(aff)) return false;
          state.hoodAff = aff;
          renderAll();
          if (window.U4PlanNav) window.U4PlanNav.reportPlanContext();
          return true;
        }
        if (act === "floor_installed" || act === "floor_down" || act === "floor") {
          state.floorInstalled = val === true || val === "yes" || val === "done" || val === "true";
          renderAll();
          if (window.U4PlanNav) window.U4PlanNav.reportPlanContext();
          return true;
        }
        if (act === "reset") {
          state.hoodAff = 68;
          state.floorInstalled = false;
          renderAll();
          if (window.U4PlanNav) window.U4PlanNav.reportPlanContext();
          return true;
        }
        return false;
      },
      getState: () => ({
        planId: "kitchen-west-ks4",
        step: currentSheetKey() || state.activeTab,
        wall: "west",
        hoodAff: state.hoodAff,
        floorInstalled: state.floorInstalled,
        studLayout: state.studLayout,
        ventRoute: "roof",
        tileTrim: state.tileTrim,
        summary: "Kitchen West Range & Hood Wall: step=" + (currentSheetKey() || state.activeTab) + ", hoodBottomAFF=" + state.hoodAff + "in, floorInstalled=" + state.floorInstalled + "."
      })
    };

    if (window.U4PlanNav && typeof window.U4PlanNav.getBootParams === "function") {
      var bp = window.U4PlanNav.getBootParams();
      if (bp.step) applyKs4View(bp);
      window.U4PlanNav.reportPlanContext();
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot5StepGuide);
  } else {
    boot5StepGuide();
  }
})();
