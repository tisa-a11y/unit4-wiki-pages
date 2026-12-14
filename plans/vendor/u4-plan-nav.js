/* ============================================================================
   Unit 4 Interactive Plans — Plan Toolbar, Part Navigation, Print Bridge
   & Persistent Shell Iframe Bridge (All 7 Interactive Room Plans · EN | ES | RU)
   ============================================================================ */
(function () {
  "use strict";

  var LEGACY_PLAN_ALIASES = {
    "attic-hvac": "hvac-layout",
    "bathroom-measurements": "bathroom-wainscot"
  };

  var LIVE_8444_ORIGIN_DEFAULT = "https://mac-mini.tailcf4007.ts.net:8444";
  var LIVE_8791_ORIGIN_DEFAULT = "https://mac-mini.tailcf4007.ts.net";
  var PAGES_CANONICAL_BASE = "https://tisa-a11y.github.io/unit4-wiki-pages";

  var PLAN_SEED_MAP = {
    "kitchen-electrical": {
      apiSlug: "kitchen-electrical",
      localUrls: ["../../content/data/kitchen-electrical-plan-data.json"]
    },
    "whole-unit-electrical": {
      apiSlug: "whole-unit-electrical",
      localUrls: ["../../content/data/whole-unit-electrical-master-data.json"]
    },
    "dining-subpanel": {
      apiSlug: "whole-unit-electrical",
      localUrls: ["../../content/data/whole-unit-electrical-master-data.json"]
    },
    "kitchen-floor-plan": {
      apiSlug: "kitchen-floor-plan",
      localUrls: ["../../content/data/kitchen-cabinet-schedule.json"]
    },
    "kitchen-west-ks4": {
      apiSlug: "kitchen-west-ks4",
      localUrls: ["../../content/data/kitchen-west-ks4-plan-data.json"]
    },
    "kitchen-hood-exhaust": {
      apiSlug: "kitchen-hood-exhaust",
      localUrls: ["../../content/data/kitchen-hood-exhaust-plan-data.json"]
    },
    "bathroom-tile": {
      apiSlug: "bathroom",
      localUrls: ["../../content/data/bathroom-plan-data.json"]
    },
    "bathroom-wainscot": {
      apiSlug: "bathroom",
      localUrls: ["../../content/data/bathroom-plan-data.json"]
    },
    "bathroom-electrical": {
      apiSlug: "bathroom",
      localUrls: ["../../content/data/bathroom-plan-data.json"]
    },
    "attic-hatch": {
      apiSlug: "attic-hatch",
      localUrls: ["../../content/data/attic-hatch-plan-data.json"]
    },
    "hvac-layout": {
      apiSlug: "hvac-layout",
      localUrls: ["../../content/data/hvac-layout-plan-data.json"]
    },
    "murphy-door": {
      apiSlug: "murphy-door",
      localUrls: ["../../content/data/murphy-door-plan-data.json"]
    }
  };

  var ALL_PLANS = [
    {
      id: "bathroom-tile",
      rel: "../bathroom-tile/index.html",
      roomHash: "bathroom",
      roomEn: "Bathroom",
      roomEs: "Baño",
      roomRu: "Ванная",
      shortEn: "Tile & Niches",
      shortEs: "Azulejo y Nichos",
      shortRu: "Плитка и ниши",
      labelEn: "Bathroom Tile & Niches Plan",
      labelEs: "Baño: Plan de Azulejo y Nichos",
      labelRu: "Ванная: План плитки и ниш",
      group: "bathroom"
    },
    {
      id: "bathroom-wainscot",
      rel: "../bathroom-wainscot/index.html",
      roomHash: "bathroom",
      roomEn: "Bathroom",
      roomEs: "Baño",
      roomRu: "Ванная",
      shortEn: "43\" Wainscot",
      shortEs: "Lambrín 43\"",
      shortRu: "Панели 43\" и дверь",
      labelEn: "Bathroom 43\" Wainscot, Door & Casing Plan",
      labelEs: "Baño: Plan de Lambrín 43\", Puerta y Marcos",
      labelRu: "Ванная: Панели 43\", дверь и наличники",
      group: "bathroom"
    },
    {
      id: "bathroom-electrical",
      rel: "../bathroom-electrical/index.html",
      roomHash: "bathroom",
      roomEn: "Bathroom",
      roomEs: "Baño",
      roomRu: "Ванная",
      shortEn: "Electrical (#13)",
      shortEs: "Eléctrico (#13)",
      shortRu: "Электрика (#13)",
      labelEn: "Bathroom Electrical Plan (Circuit #13)",
      labelEs: "Baño: Plan Eléctrico (Circuito #13)",
      labelRu: "Ванная: План электрики (Линия #13)",
      group: "bathroom"
    },
    {
      id: "kitchen-electrical",
      rel: "../kitchen-electrical/index.html",
      roomHash: "kitchen",
      roomEn: "Kitchen",
      roomEs: "Cocina",
      roomRu: "Кухня",
      shortEn: "Kitchen electrical",
      shortEs: "Electricidad de cocina",
      shortRu: "Электрика кухни",
      labelEn: "Kitchen Electrical Walk-In Plan (Steps 1–5)",
      labelEs: "Guía Eléctrica Paso a Paso de Cocina (Pasos 1–5)",
      labelRu: "Пошаговый план электрики кухни (Шаги 1–5)",
      group: "kitchen"
    },
    {
      id: "kitchen-floor-plan",
      rel: "../kitchen-floor-plan/index.html",
      roomHash: "kitchen",
      roomEn: "Kitchen",
      roomEs: "Cocina",
      roomRu: "Кухня",
      shortEn: "Floor & Cabinets",
      shortEs: "Planta y Gabinetes",
      shortRu: "План и шкафы",
      labelEn: "Kitchen Floor Plan & Cabinet Schedule",
      labelEs: "Cocina: Planta y Lista de Gabinetes",
      labelRu: "Кухня: План этажа и раскладка шкафов",
      group: "kitchen"
    },
    {
      id: "kitchen-west-ks4",
      rel: "../kitchen-west-ks4/index.html",
      roomHash: "kitchen",
      roomEn: "Kitchen",
      roomEs: "Cocina",
      roomRu: "Кухня",
      shortEn: "Range & Hood",
      shortEs: "Estufa y Campana",
      shortRu: "Плита и вытяжка",
      labelEn: "Kitchen West Range & Hood Wall",
      labelEs: "Cocina: Muro de Estufa y Campana",
      labelRu: "Кухня: Западная стена плиты и вытяжки",
      group: "kitchen"
    },
    {
      id: "kitchen-hood-exhaust",
      rel: "../kitchen-hood-exhaust/index.html",
      roomHash: "kitchen-oven-range",
      roomEn: "Kitchen",
      roomEs: "Cocina",
      roomRu: "Кухня",
      shortEn: "Hood Vent & Roof",
      shortEs: "Ducto y Azotea",
      shortRu: "Вытяжка и крыша",
      labelEn: "Kitchen Hood Vent & Flat-Roof Penetration Plan",
      labelEs: "Cocina: Ventilación de Campana y Salida por Azotea Plana",
      labelRu: "Кухня: Вытяжка и проход плоской крыши",
      group: "kitchen"
    },
    {
      id: "dining-subpanel",
      rel: "../dining-subpanel/index.html",
      roomHash: "electrical",
      roomEn: "Electrical",
      roomEs: "Electricidad",
      roomRu: "Электрика",
      shortEn: "Subpanel (20-Space)",
      shortEs: "Subtablero (20 Esp.)",
      shortRu: "Щиток столовой (20 мест)",
      labelEn: "Subpanel Plan (20-Space Breaker Schedule & Panel Box)",
      labelEs: "Plano del Subtablero (20 Espacios y Caja)",
      labelRu: "План щитка столовой (20 автоматов и корпус)",
      group: "electrical"
    },
    {
      id: "whole-unit-electrical",
      retired: true,
      rel: "../dining-subpanel/index.html",
      roomHash: "electrical",
      roomEn: "Electrical",
      roomEs: "Electricidad",
      roomRu: "Электрика",
      shortEn: "Subpanel (20-Space)",
      shortEs: "Subtablero (20 Esp.)",
      shortRu: "Щиток столовой (20 мест)",
      labelEn: "Subpanel Plan (20-Space Breaker Schedule & Panel Box)",
      labelEs: "Plano del Subtablero (20 Espacios y Caja)",
      labelRu: "План щитка столовой (20 автоматов и корпус)",
      group: "electrical"
    },
    {
      id: "attic-hatch",
      rel: "../attic-hatch/index.html",
      roomHash: "attic-access",
      roomEn: "Attic Access",
      roomEs: "Acceso Ático",
      roomRu: "Люк на чердак",
      shortEn: "Attic Hatch & Walkway",
      shortEs: "Escotilla y Pasillo",
      shortRu: "Люк и мостки",
      labelEn: "Attic Hatch, Wood Walkway & Platform",
      labelEs: "Escotilla del Ático, Pasillo de Madera y Plataforma",
      labelRu: "Чердачный люк, деревянные мостки и площадка",
      group: "attic"
    },
    {
      id: "hvac-layout",
      rel: "../hvac-layout/index.html",
      roomHash: "hvac",
      roomEn: "Heating / HVAC",
      roomEs: "Calefacción",
      roomRu: "Отопление HVAC",
      shortEn: "Furnace, Ducts & Exhaust",
      shortEs: "Calefactor, Ductos y Salida",
      shortRu: "Печь и воздуховоды",
      labelEn: "Heating System: Furnace, Ducts & Sidewall Exhaust",
      labelEs: "Sistema de Calefacción: Calefactor, Ductos y Salida Lateral",
      labelRu: "Система отопления: Печь, воздуховоды и боковой выброс",
      group: "hvac"
    },
    {
      id: "murphy-door",
      rel: "../murphy-door/index.html",
      roomHash: "laundry",
      roomEn: "Laundry Closet",
      roomEs: "Lavandería",
      roomRu: "Прачечная",
      shortEn: "Murphy Bookcase Door",
      shortEs: "Puerta Librero Murphy",
      shortRu: "Шкаф-дверь Murphy",
      labelEn: "Murphy Bookcase Door (Hallway B)",
      labelEs: "Puerta Librero Murphy (Pasillo B)",
      labelRu: "Потайная шкаф-дверь Murphy (Коридор B)",
      group: "laundry"
    },
    {
      id: "bathroom-measurements",
      retired: true,
      rel: "../bathroom-tile/index.html",
      roomHash: "bathroom",
      roomEn: "Bathroom",
      roomEs: "Baño",
      roomRu: "Ванная",
      shortEn: "Tile & Niches",
      shortEs: "Azulejo y Nichos",
      shortRu: "Плитка и ниши",
      labelEn: "Bathroom Tile & Niches Plan",
      labelEs: "Baño: Plan de Azulejo y Nichos",
      labelRu: "Ванная: План плитки и ниш",
      group: "bathroom"
    }
  ];

  function normalizePlanId(id) {
    var clean = String(id || "").trim();
    return LEGACY_PLAN_ALIASES[clean] || clean;
  }

  function normLang(raw) {
    var s = String(raw || "").trim().toLowerCase();
    if (s === "ru" || s.indexOf("ru-") === 0) return "ru";
    if (s === "es" || s.indexOf("es-") === 0) return "es";
    return "en";
  }

  function readPref(key) {
    if (key !== "u4_lang" && key !== "u4_theme") return null;
    try { return window.localStorage.getItem(key); } catch (_) { return null; }
  }

  function writePref(key, val) {
    if (key !== "u4_lang" && key !== "u4_theme") return;
    try { window.localStorage.setItem(key, String(val)); } catch (_) {}
  }

  function resolveInitialLang(urlParams) {
    var q = (urlParams.get("lang") || "").toLowerCase();
    if (q === "ru" || q.indexOf("ru-") === 0 || q === "es" || q.indexOf("es-") === 0 || q === "en" || q.indexOf("en-") === 0) {
      var norm = normLang(q);
      writePref("u4_lang", norm);
      return norm;
    }
    var stored = (readPref("u4_lang") || "").toLowerCase();
    if (stored === "ru" || stored === "es" || stored === "en") return stored;
    try {
      var navL = String((typeof navigator !== "undefined" && (navigator.language || (navigator.languages && navigator.languages[0]))) || "").toLowerCase();
      if (navL.indexOf("es") === 0) return "es";
      if (navL.indexOf("ru") === 0) return "ru";
    } catch (_) {}
    return "en";
  }

  function resolveInitialTheme(urlParams) {
    var q = (urlParams.get("theme") || "").toLowerCase();
    if (q === "dark" || q === "light") {
      writePref("u4_theme", q);
      return q;
    }
    var stored = (readPref("u4_theme") || "").toLowerCase();
    if (stored === "dark" || stored === "light") return stored;
    try {
      if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) {
        return "dark";
      }
    } catch (_) {}
    return "light";
  }

  function detectPlanIdFromPath() {
    var path = String(window.location.pathname || "");
    if (path.indexOf("/attic-hatch/") >= 0) return "attic-hatch";
    if (path.indexOf("/hvac-layout/") >= 0 || path.indexOf("/attic-hvac/") >= 0) return "hvac-layout";
    for (var i = 0; i < ALL_PLANS.length; i++) {
      if (path.indexOf("/" + ALL_PLANS[i].id + "/") >= 0) return ALL_PLANS[i].id;
    }
    return "kitchen-floor-plan";
  }

  var params = new URLSearchParams(window.location.search || "");
  if (params.get("print") === "1") {
    document.documentElement.setAttribute("data-u4-print", "1");
  }
  var initialPlanId = detectPlanIdFromPath();
  var initialLang = resolveInitialLang(params);
  var initialTheme = resolveInitialTheme(params);
  var isTopLevel = false;
  try { isTopLevel = (window.self === window.top); } catch (_) { isTopLevel = false; }
  var isEmbedded = !isTopLevel || params.has("embedded") || params.has("embed") || params.has("u4_shell");

  if (
    isTopLevel &&
    !params.has("print") &&
    !params.has("standalone") &&
    !params.has("embedded") &&
    !params.has("embed") &&
    !params.has("u4_shell") &&
    window.location.hash !== "#view=blueprint" &&
    window.location.protocol !== "file:"
  ) {
    var hashParts = [];
    if (params.get("step")) hashParts.push("step=" + encodeURIComponent(params.get("step")));
    if (params.get("wall")) hashParts.push("wall=" + encodeURIComponent(params.get("wall")));
    if (params.get("view")) hashParts.push("view=" + encodeURIComponent(params.get("view")));
    if (params.get("zoom")) hashParts.push("zoom=" + encodeURIComponent(params.get("zoom")));
    var wrapTarget =
      "../../index.html?lang=" + encodeURIComponent(initialLang) +
      "&theme=" + encodeURIComponent(initialTheme) +
      "#plan:" + encodeURIComponent(initialPlanId) +
      (hashParts.length ? "?" + hashParts.join("&") : "");
    try {
      window.location.replace(wrapTarget);
    } catch (_) {}
  }

  var state = {
    planId: initialPlanId,
    lang: initialLang,
    theme: initialTheme,
    mode: params.get("print") === "1" ? "blueprint" : "human",
    menuOpen: false,
    onLangChange: null,
    onThemeChange: null,
    onPlanData: null,
    onRefresh: null,
    onRefreshFailed: null,
    pendingRejection: null,
    liveData: null,
    liveMeta: null,
    lastRefreshAt: 0,
    refreshing: false,
    refreshToastTimer: null,
    headerEl: null,
    ctxTimer: null
  };

  document.documentElement.lang = state.lang;
  document.documentElement.setAttribute("data-theme", state.theme);
  if (isEmbedded) {
    document.documentElement.setAttribute("data-u4-embedded", "1");
  }

  function postToParent(payload) {
    if (!isEmbedded || !window.parent || window.parent === window) return;
    try {
      window.parent.postMessage(payload, "*");
    } catch (_) {}
  }

  function getPlanMeta(id) {
    var norm = normalizePlanId(id);
    for (var i = 0; i < ALL_PLANS.length; i++) {
      if (ALL_PLANS[i].id === norm) return ALL_PLANS[i];
    }
    return ALL_PLANS[0];
  }

  function matchPlanIdFromHref(href) {
    if (!href) return null;
    if (href.indexOf("/attic-hatch/") >= 0 || href.indexOf("attic-hatch/index.html") >= 0) return "attic-hatch";
    if (
      href.indexOf("/hvac-layout/") >= 0 || href.indexOf("hvac-layout/index.html") >= 0 ||
      href.indexOf("/attic-hvac/") >= 0 || href.indexOf("attic-hvac/index.html") >= 0
    ) {
      return "hvac-layout";
    }
    for (var i = 0; i < ALL_PLANS.length; i++) {
      if (href.indexOf("/" + ALL_PLANS[i].id + "/") >= 0 || href.indexOf(ALL_PLANS[i].id + "/index.html") >= 0) {
        return ALL_PLANS[i].id;
      }
    }
    return null;
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function planUrl(id) {
    var norm = normalizePlanId(id);
    var m = getPlanMeta(norm);
    var suffix = params.has("standalone") ? "&standalone=1" : (params.has("embedded") ? "&embedded=1" : "");
    return m.rel + "?lang=" + state.lang + "&theme=" + state.theme + suffix;
  }

  function wikiBackUrl() {
    var m = getPlanMeta(state.planId);
    return "../../index.html?lang=" + state.lang + "&theme=" + state.theme + "#" + m.roomHash;
  }

  function syncUrlSearchParams() {
    try {
      var next = new URLSearchParams(window.location.search || "");
      next.set("lang", state.lang);
      next.set("theme", state.theme);
      var nextUrl = "?" + next.toString() + (window.location.hash || "");
      window.history.replaceState(null, "", nextUrl);
    } catch (_) {}
  }

  function dispatchLangEvent() {
    try {
      window.dispatchEvent(new CustomEvent("u4:lang-change", { detail: { lang: state.lang } }));
    } catch (_) {}
  }

  function applyThemeAndLang() {
    document.documentElement.lang = state.lang;
    document.documentElement.setAttribute("data-theme", state.theme);
    var curMeta = getPlanMeta(state.planId);
    if (curMeta) {
      document.title = (state.lang === "ru" ? (curMeta.labelRu || curMeta.labelEn) : (state.lang === "es" ? curMeta.labelEs : curMeta.labelEn)) + " — Unit 4";
    }
    if (window.U4LiveAi && typeof window.U4LiveAi.setLang === "function") {
      window.U4LiveAi.setLang(state.lang);
    }
    if (window.U4PLAN && typeof window.U4PLAN.setLang === "function") {
      try {
        if (typeof window.U4PLAN.getLang !== "function" || window.U4PLAN.getLang() !== state.lang) {
          window.U4PLAN.setLang(state.lang);
        }
      } catch (_) {}
    }
    dispatchLangEvent();
  }

  function setMode(mode) {
    var bpShell = document.getElementById("blueprint-sheet-shell");
    var hasBpContent = Boolean(bpShell && bpShell.innerHTML && bpShell.innerHTML.trim().length > 0);
    state.mode = (mode === "blueprint" && hasBpContent) ? "blueprint" : "human";
    document.body.classList.toggle("u4-mode-human", state.mode === "human");
    document.body.classList.toggle("u4-mode-blueprint", state.mode === "blueprint");
    if (bpShell) bpShell.hidden = state.mode !== "blueprint";
    var retLbl = document.getElementById("u4gBpReturnLabel");
    var retBtn = document.getElementById("u4gBpReturnBtn");
    if (retLbl) {
      retLbl.textContent = state.lang === "ru"
        ? "Просмотр технического чертежа для печати"
        : (state.lang === "es" ? "Viendo plano técnico de impresión" : "Viewing Technical Print Blueprint");
    }
    if (retBtn) {
      retBtn.textContent = state.lang === "ru"
        ? "← Назад к интерактивному плану"
        : (state.lang === "es" ? "← Volver a la guía interactiva" : "← Back to Interactive Guide");
    }
    if (state.mode === "blueprint" && window.U4PLAN && typeof window.U4PLAN.render === "function") {
      try { window.U4PLAN.render(); } catch (_) {}
    }
  }

  var STATIC_PDF_MAP = {
    "bathroom-electrical": {
      en: "../../documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf",
      es: "../../documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES.pdf"
    },
    "bathroom-tile": {
      en: "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_EN.pdf",
      es: "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_ES.pdf"
    },
    "bathroom-wainscot": {
      en: "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_EN.pdf",
      es: "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_ES.pdf"
    },
    "kitchen-electrical": {
      en: "../../plans/kitchen-electrical/diy-en.pdf",
      es: "../../plans/kitchen-electrical/diy-es.pdf"
    },
    "kitchen-west-ks4": {
      en: "../../documents/kitchen/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_EN.pdf",
      es: "../../documents/kitchen/2026-11-30_U4_Kitchen_West-Range-Hood-Plan_RevR4_ES.pdf"
    },
    "kitchen-hood-exhaust": {
      en: "../../plans/kitchen-hood-exhaust/guided-en.pdf",
      es: "../../plans/kitchen-hood-exhaust/guided-es.pdf"
    },
    "kitchen-floor-plan": {
      en: "../../documents/kitchen/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_EN.pdf",
      es: "../../documents/kitchen/2026-11-30_U4_Kitchen_Floor-and-Cabinet-Plan_RevR4_ES.pdf"
    },
    "dining-subpanel": {
      en: "../../plans/kitchen-electrical/packets/g-1-en.pdf",
      es: "../../plans/kitchen-electrical/packets/g-1-es.pdf"
    },
    "whole-unit-electrical": {
      en: "../../plans/kitchen-electrical/packets/g-1-en.pdf",
      es: "../../plans/kitchen-electrical/packets/g-1-es.pdf"
    },
    "attic-hatch": {
      en: "../../documents/attic/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_EN.pdf",
      es: "../../documents/attic/2026-11-30_U4_Attic_Hatch-and-Walkway-Plan_RevR6_ES.pdf"
    },
    "hvac-layout": {
      en: "../../documents/hvac/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_EN.pdf",
      es: "../../documents/hvac/2026-11-30_U4_HVAC_Furnace-and-Duct-Plan_RevR5_ES.pdf"
    },
    "murphy-door": {
      en: "../../documents/laundry/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_EN.pdf",
      es: "../../documents/laundry/2026-11-30_U4_Laundry_Murphy-Bookcase-Door-Plan_RevR3_ES.pdf"
    }
  };

  function getStaticPdfPair(planIdOpt) {
    var norm = normalizePlanId(planIdOpt || state.planId);
    return STATIC_PDF_MAP[norm] || STATIC_PDF_MAP["kitchen-electrical"];
  }

  function getStaticPdfUrl(planIdOpt, langOpt) {
    var pair = getStaticPdfPair(planIdOpt);
    var l = normLang(langOpt || state.lang);
    return (l === "es" && pair.es) ? pair.es : pair.en;
  }

  function triggerPrintPdf(ev) {
    var url = getStaticPdfUrl(state.planId, state.lang);
    if (url) {
      if (ev && ev.currentTarget && ev.currentTarget.tagName === "A") {
        return;
      }
      try {
        var w = window.open(url, "_blank", "noopener");
        if (w) return;
      } catch (_) {}
      window.location.href = url;
      return;
    }
    if (window.U4PLAN && typeof window.U4PLAN.openMasterPdf === "function") {
      if (window.U4PLAN.openMasterPdf() === true) return;
    }
    window.print();
  }

  function closeAllPlansMenu(returnFocus) {
    if (!state.menuOpen) return;
    state.menuOpen = false;
    var pop = document.getElementById("u4hAllPlansPop");
    var btn = document.getElementById("u4hAllPlansBtn");
    if (pop) pop.hidden = true;
    if (btn) {
      btn.setAttribute("aria-expanded", "false");
      if (returnFocus) btn.focus();
    }
  }

  function getFullPlanState() {
    var cur = getPlanMeta(state.planId);
    var ctrlState = (window.U4PlanControl && typeof window.U4PlanControl.getState === "function")
      ? window.U4PlanControl.getState()
      : {};
    var zoom = (window.U4ZoomPan && typeof window.U4ZoomPan.getPrimaryZoom === "function")
      ? window.U4ZoomPan.getPrimaryZoom()
      : 1;
    return Object.assign({
      planId: state.planId,
      room: cur.roomHash,
      title: state.lang === "ru" ? (cur.labelRu || cur.labelEn) : (state.lang === "es" ? cur.labelEs : cur.labelEn),
      lang: state.lang,
      theme: state.theme,
      zoom: Math.round(zoom * 100) + "%",
      zoomScale: zoom
    }, ctrlState || {});
  }

  function reportPlanContext(extra) {
    if (!isEmbedded) return;
    clearTimeout(state.ctxTimer);
    state.ctxTimer = setTimeout(function () {
      var full = getFullPlanState();
      if (extra && typeof extra === "object") Object.assign(full, extra);
      postToParent({
        type: "u4:plan-context",
        planId: full.planId,
        room: full.room,
        title: full.title,
        step: full.step || "",
        wall: full.wall || "",
        zoom: full.zoom || "100%",
        summary: full.summary || "",
        state: full
      });
    }, 40);
  }

  function drawPinOverlaysOnCanvas(ctx, hostEl, canvasW, canvasH) {
    if (!hostEl) return;
    var dots = hostEl.querySelectorAll(".u4-pin-dot");
    if (!dots || !dots.length) return;
    for (var i = 0; i < dots.length; i++) {
      var xPct = parseFloat(dots[i].style.left);
      var yPct = parseFloat(dots[i].style.top);
      if (!isFinite(xPct) || !isFinite(yPct)) continue;
      var cx = (xPct / 100) * canvasW;
      var cy = (yPct / 100) * canvasH;
      var r = Math.max(14, Math.round(canvasW * 0.018));
      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(168, 40, 28, 0.16)";
      ctx.fill();
      ctx.lineWidth = 3;
      ctx.setLineDash([5, 3]);
      ctx.strokeStyle = "#a8281c";
      ctx.stroke();
      ctx.setLineDash([]);
      ctx.beginPath();
      ctx.arc(cx, cy, Math.max(9, Math.round(r * 0.56)), 0, Math.PI * 2);
      ctx.fillStyle = "#a8281c";
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold " + Math.max(11, Math.round(r * 0.72)) + "px sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(String(i + 1), cx, cy + 1);
      ctx.restore();
    }
  }

  function captureActivePlanSnapshot(opts) {
    opts = opts || {};
    var full = getFullPlanState();
    var targetPref = String(opts.target || "").toLowerCase();
    var root = document.getElementById("u4hBody") || document.getElementById("u4gBody") || document.body;
    var svgEl = null;
    var imgEl = null;

    if (targetPref === "photo") imgEl = root.querySelector(".u4h-photo-card img");
    if (!imgEl) {
      var svgs = root.querySelectorAll(".u4h-svg-wrap svg, .ks4-svg-wrap svg, svg");
      for (var i = 0; i < svgs.length; i++) {
        var r = svgs[i].getBoundingClientRect();
        if (r.width > 40 && r.height > 40) { svgEl = svgs[i]; break; }
      }
      if (!svgEl) imgEl = root.querySelector(".u4h-photo-card img, img");
    }

    var label = opts.label || (full.title + (full.wall ? " (" + full.wall + ")" : "") + (full.step ? " — " + full.step : ""));

    return new Promise(function (resolve) {
      function fallbackCanvas(errNote) {
        var c = document.createElement("canvas");
        c.width = 800;
        c.height = 420;
        var ctx = c.getContext("2d");
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, c.width, c.height);
        ctx.strokeStyle = "#1f5f7a";
        ctx.lineWidth = 4;
        ctx.strokeRect(12, 12, c.width - 24, c.height - 24);
        ctx.fillStyle = "#1d2326";
        ctx.font = "bold 24px sans-serif";
        ctx.fillText(label.slice(0, 60), 32, 70);
        ctx.font = "16px sans-serif";
        ctx.fillStyle = "#5d686d";
        ctx.fillText(String(full.summary || errNote || "Unit 4 Interactive Plan").slice(0, 96), 32, 118);
        var dataUrl = c.toDataURL("image/jpeg", 0.85);
        resolve({
          dataUrl: dataUrl, base64: dataUrl.split(",")[1] || "", mimeType: "image/jpeg",
          width: c.width, height: c.height, planId: full.planId, step: full.step || "", wall: full.wall || "", label: label
        });
      }

      if (svgEl) {
        try {
          var hostEl = svgEl.closest(".u4h-svg-wrap, .ks4-svg-wrap");
          var vb = svgEl.viewBox && svgEl.viewBox.baseVal;
          var vbW = (vb && vb.width) ? vb.width : (svgEl.getBoundingClientRect().width || 460);
          var vbH = (vb && vb.height) ? vb.height : (svgEl.getBoundingClientRect().height || 300);
          var outW = Math.min(1200, Math.max(640, Math.round(vbW * 2)));
          var outH = Math.max(320, Math.round((outW / vbW) * vbH));

          var clone = svgEl.cloneNode(true);
          clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
          clone.setAttribute("width", String(outW));
          clone.setAttribute("height", String(outH));
          if (!clone.getAttribute("viewBox")) clone.setAttribute("viewBox", "0 0 " + vbW + " " + vbH);
          var styleEl = document.createElementNS("http://www.w3.org/2000/svg", "style");
          styleEl.textContent = "text{font-family:'IBM Plex Sans',-apple-system,BlinkMacSystemFont,Arial,sans-serif;}";
          clone.insertBefore(styleEl, clone.firstChild);

          var xml = new XMLSerializer().serializeToString(clone);
          var svgDataUrl = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(xml);
          var img = new Image();
          img.onload = function () {
            try {
              var canvas = document.createElement("canvas");
              canvas.width = outW;
              canvas.height = outH;
              var ctx = canvas.getContext("2d");
              ctx.fillStyle = "#ffffff";
              ctx.fillRect(0, 0, outW, outH);
              ctx.drawImage(img, 0, 0, outW, outH);
              drawPinOverlaysOnCanvas(ctx, hostEl, outW, outH);
              var dataUrl = canvas.toDataURL("image/jpeg", 0.86);
              resolve({
                dataUrl: dataUrl, base64: dataUrl.split(",")[1] || "", mimeType: "image/jpeg",
                width: outW, height: outH, planId: full.planId, step: full.step || "", wall: full.wall || "", label: label
              });
            } catch (e) { fallbackCanvas(String(e)); }
          };
          img.onerror = function () { fallbackCanvas("svg_render_error"); };
          img.src = svgDataUrl;
          return;
        } catch (e) { fallbackCanvas(String(e)); return; }
      }

      if (imgEl && imgEl.complete && imgEl.naturalWidth > 0) {
        try {
          var photoHost = imgEl.closest(".u4h-photo-card");
          var scale = Math.min(1, 1200 / imgEl.naturalWidth);
          var pw = Math.max(320, Math.round(imgEl.naturalWidth * scale));
          var ph = Math.max(240, Math.round(imgEl.naturalHeight * scale));
          var c2 = document.createElement("canvas");
          c2.width = pw;
          c2.height = ph;
          var ctx2 = c2.getContext("2d");
          ctx2.fillStyle = "#ffffff";
          ctx2.fillRect(0, 0, pw, ph);
          ctx2.drawImage(imgEl, 0, 0, pw, ph);
          drawPinOverlaysOnCanvas(ctx2, photoHost, pw, ph);
          var d2 = c2.toDataURL("image/jpeg", 0.86);
          resolve({
            dataUrl: d2, base64: d2.split(",")[1] || "", mimeType: "image/jpeg",
            width: pw, height: ph, planId: full.planId, step: full.step || "", wall: full.wall || "", label: label
          });
          return;
        } catch (e) { fallbackCanvas(String(e)); return; }
      }

      fallbackCanvas("no_visual_element");
    });
  }

  function commitNavLang(nextL, focusCode) {
    var cleanL = normLang(nextL);
    if (cleanL === state.lang && !focusCode) return;
    state.lang = cleanL;
    writePref("u4_lang", state.lang);
    syncUrlSearchParams();
    applyThemeAndLang();
    renderHeader();
    enhanceInteractiveTabBars();
    if (typeof state.onLangChange === "function") state.onLangChange(state.lang);
    postToParent({ type: "u4:sync-pref", lang: state.lang, theme: state.theme });
    reportPlanContext();
      if (isEmbedded) postToParent({ type: "u4:query-rail" });
    if (focusCode) {
      var nextBtn = document.querySelector('#u4hLangBtn [data-lang="' + focusCode + '"]');
      if (nextBtn && nextBtn.focus) nextBtn.focus();
    }
  }

  function renderHeader() {
    var host = state.headerEl;
    if (!host) return;
    var es = state.lang === "es", ru = state.lang === "ru";
    var cur = getPlanMeta(state.planId);

    var isMobViewport = typeof window !== "undefined" && window.innerWidth <= 760;
    var fullBackTxt = ru ? ("Назад: " + (cur.roomRu || cur.roomEn)) : (es ? ("Volver a " + cur.roomEs) : ("Back to " + cur.roomEn));
    var backTxt = isMobViewport ? (ru ? (cur.roomRu || cur.roomEn) : (es ? cur.roomEs : cur.roomEn)) : fullBackTxt;
    var sidebarLbl = ru ? "Меню" : (es ? "Menú" : "Menu");
    var planTitle = ru ? (cur.shortRu || cur.shortEn) : (es ? cur.shortEs : cur.shortEn);
    var sidebarAria = ru ? "Боковое меню навигации" : (es ? "Menú de navegación" : "Toggle navigation sidebar");
    var langAria = ru ? "Язык" : (es ? "Idioma" : "Language");
    var themeAria = state.theme === "dark"
      ? (ru ? "Включить светлую тему" : (es ? "Cambiar a modo claro" : "Switch to light mode"))
      : (ru ? "Включить тёмную тему" : (es ? "Cambiar a modo oscuro" : "Switch to dark mode"));
    var pdfAria = ru ? "Открыть статический PDF плана для печати" : (es ? "Abrir plano PDF estático para imprimir" : "Open printable static plan PDF");
    var staticPdfHref = getStaticPdfUrl(state.planId, state.lang);
    var refreshAria = ru ? "Обновить живые данные плана" : (es ? "Actualizar datos en vivo del plano" : "Refresh live plan data & measurements");

    host.innerHTML =
      '<div class="u4h-nav-left">' +
        '<a class="u4h-nav-link" id="u4hBackLink" href="' + esc(wikiBackUrl()) + '" aria-label="' + esc(fullBackTxt) + '"><span class="u4h-back-label">&larr; ' + esc(backTxt) + '</span><span class="u4h-plan-title">' + esc(planTitle) + '</span></a>' +
      "</div>" +
      '<div class="u4h-nav-right">' +
        '<button type="button" id="u4hRefreshBtn" class="u4h-mini-btn u4h-refresh-btn" title="' + esc(refreshAria) + '" aria-label="' + esc(refreshAria) + '"><span class="u4h-refresh-ic" aria-hidden="true">&#8635;</span></button>' +
        '<div id="u4hLangBtn" class="u4h-lang-btn u4-lang-seg" role="radiogroup" aria-label="' + langAria + '" data-lang="' + state.lang + '">' +
          '<span class="u4-seg-thumb" aria-hidden="true"></span>' +
          '<button type="button" class="u4-seg-opt' + (state.lang === "en" ? " is-active" : "") + '" role="radio" data-lang="en" aria-checked="' + (state.lang === "en" ? "true" : "false") + '" tabindex="' + (state.lang === "en" ? "0" : "-1") + '">EN</button>' +
          '<button type="button" class="u4-seg-opt' + (state.lang === "es" ? " is-active" : "") + '" role="radio" data-lang="es" aria-checked="' + (state.lang === "es" ? "true" : "false") + '" tabindex="' + (state.lang === "es" ? "0" : "-1") + '">ES</button>' +
          '<button type="button" class="u4-seg-opt' + (state.lang === "ru" ? " is-active" : "") + '" role="radio" data-lang="ru" aria-checked="' + (state.lang === "ru" ? "true" : "false") + '" tabindex="' + (state.lang === "ru" ? "0" : "-1") + '">RU</button>' +
        '</div>' +
        '<button type="button" id="u4hThemeBtn" class="u4h-mini-btn u4h-bin-switch" role="switch" aria-checked="' + (state.theme === "dark" ? "true" : "false") + '" aria-label="' + themeAria + '"><span class="u4-seg-thumb" aria-hidden="true"></span><span class="u4-seg-opt is-a"><svg viewBox="0 0 16 16" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1M11.5 11.5l1.1 1.1M12.6 3.4l-1.1 1.1M4.5 11.5l-1.1 1.1"/></svg></span><span class="u4-seg-opt is-b"><svg viewBox="0 0 16 16" width="13" height="13" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.2 9.9A5.4 5.4 0 0 1 6.1 2.8a5.5 5.5 0 1 0 7.1 7.1Z"/></svg></span></button>' +
        '<a id="u4hPdfBtn" class="u4h-mini-btn primary u4h-pdf-direct" href="' + esc(staticPdfHref) + '" target="_blank" rel="noopener" title="' + esc(pdfAria) + '" aria-label="' + esc(pdfAria) + '"><svg viewBox="0 0 16 16" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6V2.5h8V6M4 11.5H2.5v-4a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v4H12"/><rect x="4" y="9.5" width="8" height="4" rx="0.5"/></svg></a>' +
      "</div>" +
      '<button type="button" id="u4hSidebarBtn" class="u4h-mini-btn u4h-sidebar-btn" aria-expanded="' + (state.railOpen ? "true" : "false") + '" title="' + esc(sidebarAria) + '" aria-label="' + esc(sidebarAria) + '">&#9776; <span>' + esc(sidebarLbl) + '</span></button>';

    var sidebarBtn = document.getElementById("u4hSidebarBtn");
    if (sidebarBtn) {
      sidebarBtn.addEventListener("click", function (ev) {
        ev.stopPropagation();
        togglePlanSidebar();
      });
    }

    var backLink = document.getElementById("u4hBackLink");
    if (backLink && isEmbedded) {
      backLink.addEventListener("click", function (ev) {
        ev.preventDefault();
        postToParent({ type: "u4:nav-wiki", room: cur.roomHash, href: wikiBackUrl() });
      });
    }

    var langHost = document.getElementById("u4hLangBtn");
    if (langHost) {
      langHost.addEventListener("click", function (ev) {
        var opt = ev.target && ev.target.closest ? ev.target.closest("[data-lang]") : null;
        if (opt && langHost.contains(opt)) {
          commitNavLang(opt.getAttribute("data-lang"), "");
          return;
        }
        var order = ["en", "es", "ru"];
        var idx = order.indexOf(normLang(state.lang));
        commitNavLang(order[(idx + 1) % order.length], "");
      });
      langHost.addEventListener("keydown", function (ev) {
        var order = ["en", "es", "ru"];
        var idx = order.indexOf(normLang(state.lang));
        var nextIdx = -1;
        if (ev.key === "ArrowRight" || ev.key === "ArrowDown") nextIdx = (idx + 1) % order.length;
        else if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") nextIdx = (idx + order.length - 1) % order.length;
        else if (ev.key === "Home") nextIdx = 0;
        else if (ev.key === "End") nextIdx = order.length - 1;
        if (nextIdx >= 0) {
          ev.preventDefault();
          commitNavLang(order[nextIdx], order[nextIdx]);
        }
      });
    }

    document.getElementById("u4hThemeBtn").addEventListener("click", function () {
      state.theme = state.theme === "dark" ? "light" : "dark";
      writePref("u4_theme", state.theme);
      syncUrlSearchParams();
      applyThemeAndLang();
      renderHeader();
      if (typeof state.onThemeChange === "function") state.onThemeChange(state.theme);
      postToParent({ type: "u4:sync-pref", lang: state.lang, theme: state.theme });
    });

    var refreshBtn = document.getElementById("u4hRefreshBtn");
    if (refreshBtn) {
      refreshBtn.addEventListener("click", function () {
        refreshPlanData({ manual: true });
      });
    }

    document.getElementById("u4hPdfBtn").addEventListener("click", triggerPrintPdf);
    var actSeg = host.querySelector("div.u4h-seg-switch .u4h-seg-item.is-active");
    if (actSeg && typeof actSeg.scrollIntoView === "function") {
      try { actSeg.scrollIntoView({ inline: "nearest", block: "nearest" }); } catch (_) {}
    }
  }

  function showRefreshToast(msg) {
    var el = document.getElementById("u4RefreshToast");
    if (!el) {
      el = document.createElement("div");
      el.id = "u4RefreshToast";
      el.className = "u4-refresh-toast no-print";
      el.setAttribute("role", "status");
      el.setAttribute("aria-live", "polite");
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.style.display = "block";
    clearTimeout(state.refreshToastTimer);
    state.refreshToastTimer = setTimeout(function () {
      el.style.display = "none";
    }, 3600);
  }

  async function fetchJsonNoStore(url, timeoutMs) {
    var ctrl = typeof AbortController === "function" ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, timeoutMs || 4500) : null;
    try {
      var opts = {
        method: "GET",
        cache: "no-store"
      };
      if (ctrl) opts.signal = ctrl.signal;
      var res = await fetch(url, opts);
      if (timer) clearTimeout(timer);
      if (!res.ok) return null;
      return await res.json();
    } catch (_) {
      if (timer) clearTimeout(timer);
      return null;
    }
  }

  /* ==========================================================================
     ISO/IEC 18004 Version 4-L (33x33) Scannable Inline SVG QR Code Generator
     Encodes up to 78 ASCII bytes (all Unit 4 #plan:<id> URLs) with RS(100,80).
     ========================================================================== */
  function generateQrSvg(text, sizePx) {
    var raw = String(text || "").slice(0, 78);
    var bytes = [];
    for (var i = 0; i < raw.length; i++) bytes.push(raw.charCodeAt(i) & 0xff);
    var bits = [];
    function pushBits(val, len) {
      for (var b = len - 1; b >= 0; b--) bits.push((val >>> b) & 1);
    }
    pushBits(4, 4); // Byte mode (0100)
    pushBits(bytes.length, 8);
    for (var bi = 0; bi < bytes.length; bi++) pushBits(bytes[bi], 8);
    for (var ti = 0; ti < 4 && bits.length < 640; ti++) bits.push(0);
    while (bits.length % 8 !== 0) bits.push(0);
    var dataCw = [];
    for (var ci = 0; ci < bits.length; ci += 8) {
      var v = 0;
      for (var k = 0; k < 8; k++) v = (v << 1) | bits[ci + k];
      dataCw.push(v);
    }
    var pad = [0xec, 0x11], pi = 0;
    while (dataCw.length < 80) { dataCw.push(pad[pi & 1]); pi++; }

    var gfExp = new Array(512), gfLog = new Array(256), gx = 1;
    for (var gi = 0; gi < 255; gi++) {
      gfExp[gi] = gx; gfLog[gx] = gi; gx <<= 1;
      if (gx & 0x100) gx ^= 0x11d;
    }
    for (var gj = 255; gj < 512; gj++) gfExp[gj] = gfExp[gj - 255];
    var gen = [152, 185, 240, 5, 111, 99, 6, 220, 112, 150, 69, 36, 187, 22, 228, 198, 121, 121, 165, 174];
    var ecc = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
    for (var di = 0; di < 80; di++) {
      var factor = dataCw[di] ^ ecc[0];
      ecc.shift();
      ecc.push(0);
      if (factor !== 0) {
        var lf = gfLog[factor];
        for (var ei = 0; ei < 20; ei++) ecc[ei] ^= gfExp[gfLog[gen[ei]] + lf];
      }
    }
    var allCw = dataCw.concat(ecc);
    var N = 33;
    var mat = [], rsv = [];
    for (var r = 0; r < N; r++) {
      mat.push(new Array(N).fill(0));
      rsv.push(new Array(N).fill(false));
    }
    function setMod(rr, cc, dark) {
      if (rr >= 0 && rr < N && cc >= 0 && cc < N) { mat[rr][cc] = dark ? 1 : 0; rsv[rr][cc] = true; }
    }
    function placeFinder(r0, c0) {
      for (var dr = -1; dr <= 7; dr++) {
        for (var dc = -1; dc <= 7; dc++) {
          var inOuter = dr >= 0 && dr <= 6 && dc >= 0 && dc <= 6;
          var dark = inOuter && (dr === 0 || dr === 6 || dc === 0 || dc === 6 || (dr >= 2 && dr <= 4 && dc >= 2 && dc <= 4));
          setMod(r0 + dr, c0 + dc, dark);
        }
      }
    }
    placeFinder(0, 0); placeFinder(0, N - 7); placeFinder(N - 7, 0);
    for (var ar = -2; ar <= 2; ar++) {
      for (var ac = -2; ac <= 2; ac++) {
        setMod(26 + ar, 26 + ac, Math.max(Math.abs(ar), Math.abs(ac)) !== 1);
      }
    }
    for (var t = 8; t < N - 8; t++) {
      if (!rsv[6][t]) setMod(6, t, t % 2 === 0);
      if (!rsv[t][6]) setMod(t, 6, t % 2 === 0);
    }
    setMod(N - 8, 8, true);
    for (var fi = 0; fi < 9; fi++) {
      if (!rsv[8][fi]) rsv[8][fi] = true;
      if (!rsv[fi][8]) rsv[fi][8] = true;
    }
    for (var fj = 0; fj < 8; fj++) {
      rsv[8][N - 1 - fj] = true;
      rsv[N - 1 - fj][8] = true;
    }

    var cwBitIdx = 0, totalBits = allCw.length * 8;
    var upward = true;
    for (var col = N - 1; col >= 1; col -= 2) {
      if (col === 6) col = 5;
      for (var step = 0; step < N; step++) {
        var row = upward ? (N - 1 - step) : step;
        for (var dx = 0; dx < 2; dx++) {
          var cx = col - dx;
          if (!rsv[row][cx]) {
            var bit = cwBitIdx < totalBits ? ((allCw[cwBitIdx >>> 3] >>> (7 - (cwBitIdx & 7))) & 1) : 0;
            cwBitIdx++;
            if ((row + cx) % 2 === 0) bit ^= 1; // Mask 0
            mat[row][cx] = bit;
          }
        }
      }
      upward = !upward;
    }
    var fmt = 0x77c4; // EC Level L (01) + Mask 0 (000) BCH(15,5)
    var fPosA = [[8,0],[8,1],[8,2],[8,3],[8,4],[8,5],[8,7],[8,8],[7,8],[5,8],[4,8],[3,8],[2,8],[1,8],[0,8]];
    var fPosB = [[N-1,8],[N-2,8],[N-3,8],[N-4,8],[N-5,8],[N-6,8],[N-7,8],[8,N-8],[8,N-7],[8,N-6],[8,N-5],[8,N-4],[8,N-3],[8,N-2],[8,N-1]];
    for (var fb = 0; fb < 15; fb++) {
      var fBit = (fmt >>> (14 - fb)) & 1;
      mat[fPosA[fb][0]][fPosA[fb][1]] = fBit;
      mat[fPosB[fb][0]][fPosB[fb][1]] = fBit;
    }
    var pathParts = [];
    for (var y = 0; y < N; y++) {
      for (var x = 0; x < N; x++) {
        if (mat[y][x]) pathParts.push("M" + (x + 2) + "," + (y + 2) + "h1v1h-1z");
      }
    }
    var dim = sizePx || 64;
    return '<svg class="u4-qr-svg" viewBox="0 0 ' + (N + 4) + ' ' + (N + 4) + '" width="' + dim + '" height="' + dim + '" shape-rendering="crispEdges" role="img" aria-label="QR Code for ' + esc(raw) + '">' +
      '<rect width="' + (N + 4) + '" height="' + (N + 4) + '" fill="#ffffff"/>' +
      '<path d="' + pathParts.join("") + '" fill="#0f172a"/>' +
    '</svg>';
  }

  function renderPrintQrStamp() {
    if (typeof document === "undefined") return;
    var pid = normalizePlanId(state.planId);
    var liveUrl = PAGES_CANONICAL_BASE + "/#plan:" + pid;
    var revTxt = (state.liveMeta && state.liveMeta.baseRev) ? state.liveMeta.baseRev : "Rev R9 · 2026-11-30";
    var es = state.lang === "es", ru = state.lang === "ru";
    var scanTitle = ru
      ? "Наведите камеру телефона для проверки актуальной ревизии и отметки замера"
      : (es ? "Escanea con tu celular para verificar la revisión en vivo o dejar una medida" : "Scan on phone to verify live rev & drop a field measurement pin");
    var html =
      '<div style="flex:1;min-width:0;">' +
        '<div style="font:700 11.5px/1.3 var(--body,sans-serif);color:#0f172a;">' + esc(scanTitle) + '</div>' +
        '<div style="font:600 10.5px/1.35 var(--mono,monospace);color:#1f5f7a;word-break:break-all;margin-top:2px;">' + esc(liveUrl) + '</div>' +
        '<div style="font:500 10px/1.3 var(--mono,monospace);color:#475569;margin-top:2px;">Live Revision: <span data-u4-qr-rev>' + esc(revTxt) + '</span></div>' +
      '</div>' +
      '<div style="flex:none;">' + generateQrSvg(liveUrl, 62) + '</div>';

    var targets = [
      { id: "u4hPrintQrStamp", host: document.querySelector("#u4-human-app main, #u4-human-app") },
      { id: "u4gPrintQrStamp", host: document.querySelector("#blueprint-sheet-shell main, #blueprint-sheet-shell") }
    ];
    targets.forEach(function (t) {
      if (!t.host) return;
      var el = document.getElementById(t.id);
      if (!el) {
        el = document.createElement("div");
        el.id = t.id;
        el.className = "u4h-print-qr-stamp";
        t.host.insertBefore(el, t.host.firstChild);
      }
      el.setAttribute("data-qr-url", liveUrl);
      el.innerHTML = html;
    });
  }

  /* ==========================================================================
     Shared 3-Tier Plan Truth Loader:
       1. Tailnet :8444/api/unit4/plans/<slug>?live_refresh=1 (~1.5s timeout)
       2. Funnel  :8791/api/unit4/plans/<slug>?live_refresh=1 (~2.0s timeout)
       3. Bundled local JSON seed (../../content/data/<seed>.json?t=<now>)
     ========================================================================== */
  async function loadPlanTruth(planIdOpt, opts) {
    if (planIdOpt && typeof planIdOpt === "object") {
      opts = planIdOpt;
      planIdOpt = state.planId;
    }
    opts = opts || {};
    var targetPlanId = normalizePlanId(planIdOpt || state.planId);
    var manual = Boolean(opts.manual);
    var liveRefresh = opts.liveRefresh !== false;
    var cfg = PLAN_SEED_MAP[targetPlanId] || { apiSlug: targetPlanId, localUrls: [] };

    if (targetPlanId === state.planId) {
      state.refreshing = true;
      var btn = document.getElementById("u4hRefreshBtn");
      if (btn) {
        btn.classList.add("is-loading");
        btn.setAttribute("aria-busy", "true");
      }
    }

    var ts = Date.now();
    var qs = (liveRefresh ? "?live_refresh=1&_ts=" : "?_ts=") + ts;
    var api8444 = String(params.get("plan_api") || window.U4_PLAN_API_BASE || LIVE_8444_ORIGIN_DEFAULT).replace(/\/$/, "");
    var api8791 = String(params.get("funnel_api") || window.U4_FUNNEL_API_BASE || LIVE_8791_ORIGIN_DEFAULT).replace(/\/$/, "");

    var sourceKind = "";
    var unwrapped = null;
    var meta = { planId: targetPlanId, apiSlug: cfg.apiSlug, refreshedAt: ts, source: "none", baseRev: "" };

    function tryUnwrap(rawResp, srcTag) {
      if (!rawResp || typeof rawResp !== "object" || rawResp.ok === false) return null;
      if (rawResp.data || rawResp.seed || rawResp.schema_version || rawResp.module_id || rawResp.room_id || rawResp.cabinets || rawResp.kitchen_devices) {
        var cand = rawResp.data || rawResp.seed || rawResp;
        if (cand && typeof cand === "object" && Object.keys(cand).length > 1) {
          sourceKind = srcTag;
          meta.source = srcTag;
          meta.baseRev = String(rawResp.base_rev || cand.base_rev || cand.revision || "");
          return cand;
        }
      }
      return null;
    }

    // Tier 1: Tailnet :8444 live overrides (~1.5s timeout)
    var r8444 = await fetchJsonNoStore(api8444 + "/api/unit4/plans/" + encodeURIComponent(cfg.apiSlug) + qs, 1500);
    unwrapped = tryUnwrap(r8444, "live-8444");

    // Tier 2: Public Funnel :8791 read-only live plan endpoint (~2.0s timeout)
    if (!unwrapped && api8791 !== api8444) {
      var r8791 = await fetchJsonNoStore(api8791 + "/api/unit4/plans/" + encodeURIComponent(cfg.apiSlug) + qs, 2000);
      unwrapped = tryUnwrap(r8791, "live-8791");
    }

    // Tier 3: Bundled local JSON seed fallback
    if (!unwrapped && Array.isArray(cfg.localUrls)) {
      for (var i = 0; i < cfg.localUrls.length; i++) {
        var sep = cfg.localUrls[i].indexOf("?") >= 0 ? "&" : "?";
        var loc = await fetchJsonNoStore(cfg.localUrls[i] + sep + "t=" + ts, 3000);
        unwrapped = tryUnwrap(loc, "local");
        if (unwrapped) break;
      }
    }

    var truth = {
      ok: Boolean(unwrapped),
      planId: targetPlanId,
      slug: cfg.apiSlug,
      source: sourceKind || "none",
      base_rev: meta.baseRev,
      data: unwrapped,
      meta: meta
    };

    if (targetPlanId === state.planId) {
      state.refreshing = false;
      state.lastRefreshAt = ts;
      var btnAfter = document.getElementById("u4hRefreshBtn");
      if (btnAfter) {
        btnAfter.classList.remove("is-loading");
        btnAfter.removeAttribute("aria-busy");
      }
      var appliedToView = false;
      var rejectedReason = null;
      if (unwrapped) {
        /* P4 S3: the shown page must accept the payload before its revision becomes the shared current one.
           A page that validates and refuses it calls U4PlanNav.rejectPlanData(reason) from its callback. */
        var prevData = state.liveData, prevMeta = state.liveMeta;
        state.pendingRejection = null;
        state.liveData = unwrapped;
        state.liveMeta = meta;
        var applySteps = [];
        if (typeof state.onPlanData === "function") {
          applySteps.push(function () { return state.onPlanData(unwrapped, meta, truth); });
        }
        if (typeof state.onRefresh === "function") {
          applySteps.push(function () { return state.onRefresh(truth); });
        }
        if (window.U4PlanControl && typeof window.U4PlanControl.reloadLiveData === "function") {
          applySteps.push(function () { return window.U4PlanControl.reloadLiveData(truth); });
        }
        if (window.U4PlanControl && typeof window.U4PlanControl.applyLiveData === "function") {
          applySteps.push(function () { return window.U4PlanControl.applyLiveData(unwrapped, meta, truth); });
        }
        if (window.U4PLAN && typeof window.U4PLAN.applyLiveData === "function") {
          applySteps.push(function () { return window.U4PLAN.applyLiveData(unwrapped, meta, truth); });
        } else if (manual && window.U4PLAN && typeof window.U4PLAN.reloadLive === "function") {
          applySteps.push(function () { return window.U4PLAN.reloadLive(); });
        }
        for (var si = 0; si < applySteps.length; si++) {
          try { if (applySteps[si]() !== false) appliedToView = true; } catch (_) {}
          if (state.pendingRejection) break;   /* never let another (hidden) component apply what the shown page refused */
        }
        if (state.pendingRejection) {
          rejectedReason = state.pendingRejection;
          state.pendingRejection = null;
          state.liveData = prevData;
          state.liveMeta = prevMeta;
          appliedToView = false;
          truth.ok = false;
          truth.rejected = rejectedReason;
        } else {
          renderPrintQrStamp();
        }
        if (appliedToView) {
          try {
            window.dispatchEvent(new CustomEvent("u4:plan-data-refreshed", { detail: truth }));
          } catch (_) {}
        }
        reportPlanContext();
      } else if (typeof state.onRefreshFailed === "function") {
        /* P4 S3: no plan data could be loaded; the page says it is showing its previous revision */
        try { state.onRefreshFailed(truth); } catch (_) {}
      }
      if (manual) {
        var es = state.lang === "es", ru = state.lang === "ru";
        if (appliedToView) {
          var isLiveSrc = sourceKind === "live-8444" || sourceKind === "live-8791";
          var msg = isLiveSrc
            ? (ru ? "✓ План обновлён актуальными замерами" : (es ? "✓ Plano actualizado con las últimas medidas" : "✓ Plan refreshed with latest site measurements"))
            : (ru ? "✓ План обновлён из сохранённой базы" : (es ? "✓ Plano actualizado desde la base guardada" : "✓ Plan refreshed from latest saved plan data"));
          showRefreshToast(msg);
        } else if (rejectedReason) {
          showRefreshToast(ru ? "Данные плана загружены, но не приняты — показана последняя принятая версия" : (es ? "Se cargaron datos del plano pero no se aceptaron; se muestra la última versión aceptada" : "Plan data loaded but not accepted — showing the last accepted revision"));
        } else if (!unwrapped) {
          showRefreshToast(ru ? "Не удалось загрузить данные плана — показана последняя загруженная версия" : (es ? "No se pudieron cargar los datos del plano; se muestra la última versión cargada" : "Could not load plan data — showing the last loaded revision"));
        } else {
          showRefreshToast(ru ? "План уже актуален" : (es ? "El plano ya está al día" : "Plan view is already up to date"));
        }
      }
    }

    return truth;
  }

  function refreshPlanData(opts) {
    return loadPlanTruth(state.planId, opts);
  }

  /* Zero-Click Silent Auto-Refresh on Phone Unlock / Tab Return */
  function maybeAutoRefreshOnReturn() {
    if (state.refreshing || params.get("snapshot") === "1") return;
    if (typeof document !== "undefined" && document.visibilityState && document.visibilityState !== "visible") return;
    var now = Date.now();
    if (now - state.lastRefreshAt < 8000) return;
    loadPlanTruth(state.planId, { manual: false, liveRefresh: true });
  }
  if (typeof document !== "undefined") {
    document.addEventListener("visibilitychange", function () {
      if (document.visibilityState === "visible") maybeAutoRefreshOnReturn();
    });
  }
  if (typeof window !== "undefined") {
    window.addEventListener("focus", maybeAutoRefreshOnReturn);
  }

  document.addEventListener("click", function (ev) {
    if (state.menuOpen) {
      var pop = document.getElementById("u4hAllPlansPop");
      var btn = document.getElementById("u4hAllPlansBtn");
      if (pop && !pop.contains(ev.target) && btn && !btn.contains(ev.target)) {
        closeAllPlansMenu(false);
      }
    }
    if (!isEmbedded) return;
    var a = ev.target && ev.target.closest ? ev.target.closest("a[href]") : null;
    if (!a || (state.headerEl && state.headerEl.contains(a))) return;
    var href = a.getAttribute("href") || "";
    var targetPlan = matchPlanIdFromHref(href);
    if (targetPlan) {
      ev.preventDefault();
      postToParent({ type: "u4:nav-plan", planId: targetPlan });
      return;
    }
    if (href.indexOf("../../index.html") === 0) {
      ev.preventDefault();
      var hashPart = href.indexOf("#") >= 0 ? href.split("#")[1] : getPlanMeta(state.planId).roomHash;
      postToParent({ type: "u4:nav-wiki", room: hashPart, href: href });
    }
  });

  function setStandaloneRail(open) {
    state.railOpen = Boolean(open);
    var sbBtn = document.getElementById("u4hSidebarBtn");
    if (sbBtn) sbBtn.setAttribute("aria-expanded", state.railOpen ? "true" : "false");
    var drawer = document.getElementById("u4hStandaloneRail");
    var shadeEl = document.getElementById("u4hStandaloneShade");
    if (!drawer) {
      if (!open) return;
      shadeEl = document.createElement("div");
      shadeEl.id = "u4hStandaloneShade";
      shadeEl.className = "u4h-genie-shade no-print";
      shadeEl.hidden = true;
      shadeEl.addEventListener("click", function () { setStandaloneRail(false); });
      drawer = document.createElement("nav");
      drawer.id = "u4hStandaloneRail";
      drawer.className = "u4h-genie-rail no-print";
      drawer.setAttribute("aria-label", "Unit 4 Wiki navigation");
      document.body.appendChild(shadeEl);
      document.body.appendChild(drawer);
    }
    var es = state.lang === "es", ru = state.lang === "ru";
    var baseWiki = "../../index.html?lang=" + encodeURIComponent(state.lang) + "&theme=" + encodeURIComponent(state.theme);
    var rooms = [
      { h: "home", en: "Home", es: "Inicio", ru: "Главная" },
      { h: "roadmap", en: "Roadmap", es: "Hoja de ruta", ru: "План работ" },
      { h: "decisions", en: "Project Planning", es: "Planeación", ru: "Планирование" },
      { h: "kitchen", en: "Kitchen", es: "Cocina", ru: "Кухня" },
      { h: "bathroom", en: "Bathroom", es: "Baño", ru: "Ванная" },
      { h: "hvac", en: "HVAC", es: "Calefacción HVAC", ru: "Отопление HVAC" },
      { h: "attic-access", en: "Attic Access", es: "Acceso Ático", ru: "Люк на чердак" },
      { h: "electrical", en: "Electrical", es: "Electricidad", ru: "Электрика" },
      { h: "laundry", en: "Laundry Closet", es: "Lavandería", ru: "Прачечная" },
      { h: "bedroom", en: "Bedroom", es: "Recámara", ru: "Спальня" },
      { h: "living-dining", en: "Living & Dining", es: "Sala y Comedor", ru: "Гостиная и столовая" },
      { h: "hallway", en: "Hallway", es: "Pasillo", ru: "Коридор" },
      { h: "paint-floors", en: "Walls & Floors", es: "Muros y pisos", ru: "Стены и полы" }
    ];
    if (open) {
      drawer.innerHTML =
        '<div class="u4h-grail-head"><div><strong>Unit 4 Wiki</strong><small>1231 11th Ave · Remodel</small></div>' +
        '<button type="button" class="u4h-grail-close" id="u4hStandaloneCloseBtn" aria-label="Close sidebar">&laquo;</button></div>' +
        '<div class="u4h-grail-grp">' + esc(ru ? "Разделы Wiki" : (es ? "Páginas del proyecto" : "Wiki Pages & Rooms")) + "</div>" +
        rooms.map(function (r) {
          return '<a class="u4h-grail-link" href="' + esc(baseWiki + "#" + r.h) + '">' + esc(ru ? r.ru : (es ? r.es : r.en)) + "</a>";
        }).join("");
      var cBtn = document.getElementById("u4hStandaloneCloseBtn");
      if (cBtn) cBtn.addEventListener("click", function () { setStandaloneRail(false); });
      drawer.classList.remove("is-closing");
      drawer.classList.add("is-open");
      if (shadeEl) shadeEl.hidden = false;
      return;
    }
    if (!drawer.classList.contains("is-open")) return;
    if (shadeEl) shadeEl.hidden = true;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce) {
      drawer.classList.remove("is-open", "is-closing");
      return;
    }
    drawer.classList.add("is-closing");
    drawer.addEventListener("animationend", function done() {
      drawer.removeEventListener("animationend", done);
      drawer.classList.remove("is-open", "is-closing");
    }, { once: true });
  }

  function togglePlanSidebar() {
    if (isEmbedded && window.parent && window.parent !== window) {
      postToParent({ type: "u4:toggle-rail" });
      return;
    }
    setStandaloneRail(!state.railOpen);
  }

  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && state.menuOpen) {
      ev.preventDefault();
      closeAllPlansMenu(true);
    } else if (ev.key === "Escape" && state.railOpen) {
      if (isEmbedded) postToParent({ type: "u4:close-rail" });
      else setStandaloneRail(false);
    }
  });

  window.addEventListener("message", async function (ev) {
    var msg = ev && ev.data;
    if (!msg || typeof msg !== "object" || typeof msg.type !== "string") return;

    if (msg.type === "u4:rail-state") {
      state.railOpen = Boolean(msg.open);
      var sbBtn = document.getElementById("u4hSidebarBtn");
      if (sbBtn) sbBtn.setAttribute("aria-expanded", state.railOpen ? "true" : "false");
      return;
    }

    if (msg.type === "u4:set-pref") {
      var langChanged = false;
      var themeChanged = false;
      if ((msg.lang === "en" || msg.lang === "es" || msg.lang === "ru") && msg.lang !== state.lang) {
        state.lang = msg.lang;
        writePref("u4_lang", state.lang);
        langChanged = true;
      }
      if ((msg.theme === "light" || msg.theme === "dark") && msg.theme !== state.theme) {
        state.theme = msg.theme;
        writePref("u4_theme", state.theme);
        themeChanged = true;
      }
      if (langChanged || themeChanged) {
        syncUrlSearchParams();
        applyThemeAndLang();
        renderHeader();
        renderPrintQrStamp();
        if (langChanged && typeof state.onLangChange === "function") state.onLangChange(state.lang);
        if (themeChanged && typeof state.onThemeChange === "function") state.onThemeChange(state.theme);
        reportPlanContext();
      }
      return;
    }

    if (msg.type === "u4:plan-cmd") {
      var cmd = String(msg.cmd || "");
      var reqId = msg.id || null;
      var args = (msg.args && typeof msg.args === "object") ? msg.args : msg;
      try {
        if (cmd === "show_plan_view") {
          if (window.U4PlanControl && typeof window.U4PlanControl.showView === "function") {
            window.U4PlanControl.showView(args);
          }
          if (args.zoom != null && args.zoom !== "" && window.U4ZoomPan) {
            window.U4ZoomPan.setPrimaryZoom(args.zoom);
          }
          var stView = getFullPlanState();
          reportPlanContext();
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: true, cmd: cmd, result: stView });
          return;
        }

        if (cmd === "update_plan_state") {
          var handled = false;
          if (window.U4PlanControl && typeof window.U4PlanControl.applyChange === "function") {
            handled = window.U4PlanControl.applyChange(args) !== false;
          }
          var actLow = String(args.action || "").toLowerCase();
          if ((actLow === "zoom" || actLow === "set_zoom" || String(args.target || "").toLowerCase() === "zoom") && window.U4ZoomPan) {
            window.U4ZoomPan.setPrimaryZoom(args.value != null ? args.value : args.zoom);
            handled = true;
          }
          var stUpd = getFullPlanState();
          reportPlanContext();
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: true, cmd: cmd, handled: handled, result: stUpd });
          return;
        }

        if (cmd === "set_language") {
          commitNavLang(args.language || args.lang || "en", "");
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: true, cmd: cmd, result: getFullPlanState() });
          return;
        }

        if (cmd === "get_plan_state") {
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: true, cmd: cmd, result: getFullPlanState() });
          return;
        }

        if (cmd === "refresh_plan" || cmd === "reload_plan") {
          var refRes = await loadPlanTruth(state.planId, { manual: Boolean(args.manual), liveRefresh: true });
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: refRes.ok, cmd: cmd, result: getFullPlanState(), source: refRes.source });
          return;
        }

        if (cmd === "capture_snapshot" || cmd === "capture_screen_snapshot") {
          var snap = await captureActivePlanSnapshot(args);
          postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: true, cmd: cmd, result: snap });
          return;
        }

        postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: false, cmd: cmd, error: "unknown_cmd" });
      } catch (err) {
        postToParent({ type: "u4:plan-cmd-result", id: reqId, ok: false, cmd: cmd, error: String(err && err.message ? err.message : err) });
      }
    }
  });

  window.addEventListener("storage", function (ev) {
    if (!ev || !ev.key) return;
    if (ev.key === "u4_lang" && (ev.newValue === "en" || ev.newValue === "es" || ev.newValue === "ru") && ev.newValue !== state.lang) {
      state.lang = ev.newValue;
      syncUrlSearchParams();
      applyThemeAndLang();
      renderHeader();
      renderPrintQrStamp();
      if (typeof state.onLangChange === "function") state.onLangChange(state.lang);
    } else if (ev.key === "u4_theme" && (ev.newValue === "light" || ev.newValue === "dark") && ev.newValue !== state.theme) {
      state.theme = ev.newValue;
      syncUrlSearchParams();
      applyThemeAndLang();
      renderHeader();
      if (typeof state.onThemeChange === "function") state.onThemeChange(state.theme);
    }
  });

  /* ==========================================================================
     Shared Part Navigation (Previous / Current Part / Next)
     The disclosure retains each plan's own buttons and handlers.
     ========================================================================== */
  var _enhancingTabs = false;

  function _findActiveTabIndex(tabs) {
    for (var i = 0; i < tabs.length; i++) {
      var b = tabs[i];
      if (
        b.classList.contains("is-active") ||
        b.classList.contains("active") ||
        b.getAttribute("aria-selected") === "true" ||
        b.getAttribute("aria-current") === "page"
      ) {
        return i;
      }
    }
    return 0;
  }

  function enhanceInteractiveTabBars() {
    if (_enhancingTabs || typeof document === "undefined") return;
    _enhancingTabs = true;
    try {
      var rawRoots = document.querySelectorAll("#u4hBody [role='tablist'], #u4gBody [role='tablist']");
      var roots = [];
      for (var rr = 0; rr < rawRoots.length; rr++) {
        var cand = rawRoots[rr];
        if (!cand || cand.closest("#u4hTopbar, #blueprint-sheet-shell, #u4PrintRoot")) continue;
        if (cand.offsetParent === null && cand.getClientRects().length === 0 && !cand.closest(".u4h-part-picker")) continue;
        if (cand.querySelectorAll("button, [role='tab']").length >= 2) roots.push(cand);
      }
      if (roots.length > 1) {
        // Unwrap/clean upper view-switcher tablists so only the primary step tablist gets the gray arrow stepper shell
        for (var ui = 0; ui < roots.length - 1; ui++) {
          var upperTl = roots[ui];
          upperTl.classList.remove("u4h-enhanced-tablist");
          upperTl.classList.add("u4h-flat-view-tabs");
          var oldUpperShell = upperTl.closest(".u4h-tab-nav-shell");
          if (oldUpperShell && oldUpperShell.parentNode) {
            oldUpperShell.parentNode.insertBefore(upperTl, oldUpperShell);
            oldUpperShell.parentNode.removeChild(oldUpperShell);
          }
        }
        roots = [roots[roots.length - 1]];
      }
      var es = state.lang === "es", ru = state.lang === "ru";
      for (var rIdx = 0; rIdx < roots.length; rIdx++) {
        var tl = roots[rIdx];
        if (!tl || tl.closest("#u4hTopbar, #blueprint-sheet-shell, #u4PrintRoot")) continue;
        var tabs = Array.prototype.slice.call(tl.querySelectorAll("button, [role='tab']"));
        if (tabs.length < 2) continue;

        for (var ti = 0; ti < tabs.length; ti++) {
          tabs[ti].classList.add("u4h-clickable-tab");
          if (!tabs[ti].getAttribute("role")) tabs[ti].setAttribute("role", "tab");
        }
        tl.classList.add("u4h-enhanced-tablist");

        var actIdx = _findActiveTabIndex(tabs);
        for (var si = 0; si < tabs.length; si++) {
          tabs[si].setAttribute("aria-selected", si === actIdx ? "true" : "false");
        }

        var shell = tl.closest(".u4h-tab-nav-shell");
        if (!shell) {
          shell = document.createElement("nav");
          shell.className = "u4h-tab-nav-shell u4h-pager no-print";
          shell.setAttribute("aria-label", ru ? "Навигация по вкладкам плана" : (es ? "Navegación de pestañas del plano" : "Interactive plan tab navigation"));

          var picker = document.createElement("details");
          picker.className = "u4h-part-picker";
          var summary = document.createElement("summary");
          summary.className = "u4h-part-summary";
          summary.innerHTML = '<span class="u4h-part-current"></span><span class="u4h-tab-pos-badge"></span><span class="u4h-part-chevron" aria-hidden="true">⌄</span>';
          picker.appendChild(summary);

          var navRow = document.createElement("div");
          navRow.className = "u4h-tab-nav-row";

          var prevBtn = document.createElement("button");
          prevBtn.type = "button";
          prevBtn.className = "u4h-tab-arrow is-prev";
          prevBtn.setAttribute("data-u4-tab-dir", "prev");

          var nextBtn = document.createElement("button");
          nextBtn.type = "button";
          nextBtn.className = "u4h-tab-arrow is-next";
          nextBtn.setAttribute("data-u4-tab-dir", "next");

          tl.parentNode.insertBefore(shell, tl);
          navRow.appendChild(prevBtn);
          picker.appendChild(tl);
          navRow.appendChild(picker);
          navRow.appendChild(nextBtn);
          shell.appendChild(navRow);
        }

        var posEl = shell.querySelector(".u4h-tab-pos-badge");
        var currentLabel = (tabs[actIdx].textContent || "").replace(/\s+/g, " ").trim();
        var progress = (actIdx + 1) + " / " + tabs.length;
        if (posEl && posEl.textContent !== progress) posEl.textContent = progress;
        var currentEl = shell.querySelector(".u4h-part-current");
        if (currentEl && currentEl.textContent !== currentLabel) currentEl.textContent = currentLabel;
        var summaryEl = shell.querySelector(".u4h-part-summary");
        if (summaryEl) summaryEl.setAttribute("aria-label", (ru ? "Выбрать часть" : (es ? "Elegir parte" : "Choose part")) + ": " + currentLabel + ", " + progress);
        shell.setAttribute("aria-label", ru ? "Части плана" : (es ? "Partes del plano" : "Plan parts"));

        var pBtn = shell.querySelector(".u4h-tab-arrow.is-prev");
        var nBtn = shell.querySelector(".u4h-tab-arrow.is-next");
        if (pBtn) {
          pBtn.disabled = actIdx <= 0;
          pBtn.setAttribute("aria-label", ru ? "Предыдущая часть" : (es ? "Parte anterior" : "Previous part"));
          var prevMarkup = '← <span class="u4h-arrow-txt">' + esc(ru ? "Назад" : (es ? "Anterior" : "Previous")) + "</span>";
          if (pBtn.innerHTML !== prevMarkup) pBtn.innerHTML = prevMarkup;
        }
        if (nBtn) {
          nBtn.disabled = actIdx >= tabs.length - 1;
          nBtn.setAttribute("aria-label", ru ? "Следующая часть" : (es ? "Siguiente parte" : "Next part"));
          var nextMarkup = '<span class="u4h-arrow-txt">' + esc(ru ? "Далее" : (es ? "Siguiente" : "Next")) + "</span> →";
          if (nBtn.innerHTML !== nextMarkup) nBtn.innerHTML = nextMarkup;
        }
      }
    } finally {
      _enhancingTabs = false;
    }
  }

  function _getPrimaryStepTabs() {
    var shell = document.querySelector(".u4h-tab-nav-shell");
    var tl = shell
      ? shell.querySelector("[role='tablist']")
      : document.querySelector("#u4hBody [role='tablist'], #u4gBody [role='tablist']");
    if (!tl) return [];
    // A closed disclosure hides the list without disabling its Previous/Next targets.
    return Array.prototype.slice.call(tl.querySelectorAll("button, [role='tab']")).filter(function (b) {
      if (b.disabled || b.hidden || b.getAttribute("aria-hidden") === "true") return false;
      var style = window.getComputedStyle(b);
      return style.display !== "none" && style.visibility !== "hidden" && style.visibility !== "collapse";
    });
  }

  function stepBy(delta, opts) {
    opts = opts || {};
    var tabs = _getPrimaryStepTabs();
    if (tabs.length < 2) return { changed: false, index: 0, total: tabs.length };
    var curIdx = _findActiveTabIndex(tabs);
    var dir = delta < 0 ? -1 : 1;
    var nextIdx = Math.max(0, Math.min(tabs.length - 1, curIdx + dir));
    if (nextIdx === curIdx || !tabs[nextIdx]) {
      return { changed: false, index: curIdx, total: tabs.length };
    }
    tabs[nextIdx].click();
    try { window.scrollTo(0, 0); } catch (_) {}
    setTimeout(function () {
      enhanceInteractiveTabBars();
      try { window.scrollTo(0, 0); } catch (_) {}
      try {
        var refreshedShell = document.querySelector(".u4h-tab-nav-shell");
        var activeTab = refreshedShell && refreshedShell.querySelector(".u4h-clickable-tab[aria-selected='true']");
        if (activeTab && activeTab.scrollIntoView) activeTab.scrollIntoView({ inline: "nearest", block: "nearest" });
        if (opts.toast && activeTab) {
          var lbl = (activeTab.textContent || "").replace(/\s+/g, " ").trim();
          showRefreshToast((nextIdx + 1) + " / " + tabs.length + (lbl ? " · " + lbl : ""));
        }
      } catch (_) {}
    }, 20);
    return { changed: true, index: nextIdx, total: tabs.length };
  }

  function _isSwipeBlockedTarget(target) {
    if (!target || !target.closest) return false;
    if (document.querySelector(".is-pin-armed")) return true;
    if (target.closest(
      ".u4h-topbar, .u4h-genie-rail, .u4-pin-pop, .u4-pin-dot, .u4-pin-topbar-btn, .u4-pin-float-pill, .u4-live-ai-root, " +
      "input, textarea, select, [role='slider'], .ke-handle, [data-drag], [data-reg], [data-drag-id], " +
      "#atticPlatformHandle, #hvacFurnaceHandle, #zephyrHoodGroup, #ks4HoodDragHandle, [cursor='grab'], [style*='grab']"
    )) {
      return true;
    }
    var zoomVp = target.closest(".u4-zoom-viewport");
    if (zoomVp) {
      var stage = zoomVp.querySelector(".u4-zoom-stage");
      if (stage) {
        var zVar = parseFloat(stage.style.getPropertyValue("--u4-zoom") || "1");
        var mScale = /scale\(([0-9.]+)\)/.exec(stage.style.transform || "");
        var z = mScale ? parseFloat(mScale[1]) : zVar;
        if (isFinite(z) && z > 1.03) return true;
      }
    }
    var scroller = target.closest(".u4h-enhanced-tablist, .ke-tabs, .u4h-flat-view-tabs, .ke-table-wrap, .u4b-table-wrap, pre");
    if (scroller && scroller.scrollWidth > scroller.clientWidth + 4) {
      return true;
    }
    return false;
  }

  function installSwipeStepNavigation() {
    if (typeof document === "undefined" || window.__u4SwipeNavInstalled) return;
    window.__u4SwipeNavInstalled = true;
    var active = false;
    var multiTouch = false;
    var startX = 0;
    var startY = 0;
    var startTime = 0;
    var maxAbsDy = 0;

    document.addEventListener("touchstart", function (ev) {
      if (!ev.touches || ev.touches.length !== 1) {
        active = false;
        multiTouch = true;
        return;
      }
      if (state.mode === "blueprint" || document.documentElement.getAttribute("data-u4-print") === "1") {
        active = false;
        return;
      }
      if (_isSwipeBlockedTarget(ev.target)) {
        active = false;
        return;
      }
      var t = ev.touches[0];
      var vw = window.innerWidth || (document.documentElement && document.documentElement.clientWidth) || 390;
      if (t.clientX < 22 || t.clientX > vw - 22) {
        active = false;
        return;
      }
      active = true;
      multiTouch = false;
      startX = t.clientX;
      startY = t.clientY;
      startTime = Date.now();
      maxAbsDy = 0;
    }, { passive: true });

    document.addEventListener("touchmove", function (ev) {
      if (!active) return;
      if (!ev.touches || ev.touches.length > 1) {
        multiTouch = true;
        active = false;
        return;
      }
      var t = ev.touches[0];
      var dx = t.clientX - startX;
      var dy = t.clientY - startY;
      maxAbsDy = Math.max(maxAbsDy, Math.abs(dy));
      if (maxAbsDy > 48 && Math.abs(dx) < maxAbsDy) {
        active = false;
      }
    }, { passive: true });

    document.addEventListener("touchend", function (ev) {
      if (!active || multiTouch) {
        active = false;
        return;
      }
      active = false;
      var t = ev.changedTouches && ev.changedTouches[0];
      if (!t) return;
      var dx = t.clientX - startX;
      var dy = t.clientY - startY;
      var dt = Date.now() - startTime;
      if (dt > 800) return;
      if (Math.abs(dx) >= 52 && Math.abs(dx) > Math.max(24, Math.abs(dy) * 1.5)) {
        stepBy(dx < 0 ? 1 : -1, { toast: true });
      }
    }, { passive: true });

    document.addEventListener("touchcancel", function () {
      active = false;
      multiTouch = false;
    }, { passive: true });
  }

  installSwipeStepNavigation();

  var arrowSelectedTab = null;

  document.addEventListener("click", function (ev) {
    var chosenTab = ev.target && ev.target.closest ? ev.target.closest(".u4h-part-picker [role='tab']") : null;
    if (chosenTab) {
      var pickerWasOpen = chosenTab.closest(".u4h-part-picker").open;
      var keepPickerOpen = pickerWasOpen && chosenTab === arrowSelectedTab;
      setTimeout(function () {
        enhanceInteractiveTabBars();
        var picker = document.querySelector(".u4h-part-picker");
        if (!picker) return;
        picker.open = keepPickerOpen;
        if (keepPickerOpen) {
          var activeTab = picker.querySelector("[role='tab'][aria-selected='true']");
          if (activeTab) activeTab.focus();
        } else if (pickerWasOpen) {
          picker.querySelector("summary").focus();
        }
      }, 0);
    }
    var arrow = ev.target && ev.target.closest ? ev.target.closest(".u4h-tab-arrow[data-u4-tab-dir]") : null;
    if (!arrow || arrow.disabled) return;
    var dir = arrow.getAttribute("data-u4-tab-dir") === "prev" ? -1 : 1;
    var res = stepBy(dir, { toast: false });
    if (res.changed) {
      ev.preventDefault();
      ev.stopPropagation();
    }
  }, true);

  document.addEventListener("keydown", function (ev) {
    var openPicker = ev.target && ev.target.closest ? ev.target.closest(".u4h-part-picker[open]") : null;
    if (ev.key === "Escape" && openPicker) {
      openPicker.open = false;
      openPicker.querySelector("summary").focus();
      ev.preventDefault();
      return;
    }
    if (ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
    var tabBtn = ev.target && ev.target.closest ? ev.target.closest(".u4h-tab-nav-shell [role='tablist'] button, .u4h-tab-nav-shell [role='tab']") : null;
    if (!openPicker || !tabBtn) return;
    var tl = tabBtn.closest("[role='tablist']");
    if (!tl) return;
    var tabs = Array.prototype.slice.call(tl.querySelectorAll("button, [role='tab']"));
    var curIdx = tabs.indexOf(tabBtn);
    if (curIdx < 0) curIdx = _findActiveTabIndex(tabs);
    var delta = ev.key === "ArrowLeft" ? -1 : 1;
    var nextIdx = Math.max(0, Math.min(tabs.length - 1, curIdx + delta));
    if (nextIdx !== curIdx && tabs[nextIdx]) {
      ev.preventDefault();
      arrowSelectedTab = tabs[nextIdx];
      arrowSelectedTab.click();
      arrowSelectedTab = null;
    }
  });

  var _tabObserverTimer = null;
  if (typeof MutationObserver === "function" && typeof document !== "undefined") {
    var _tabObs = new MutationObserver(function () {
      if (_enhancingTabs) return;
      clearTimeout(_tabObserverTimer);
      _tabObserverTimer = setTimeout(enhanceInteractiveTabBars, 12);
    });
    if (document.body) {
      _tabObs.observe(document.body, { childList: true, subtree: true });
    } else {
      document.addEventListener("DOMContentLoaded", function () {
        if (document.body) _tabObs.observe(document.body, { childList: true, subtree: true });
        enhanceInteractiveTabBars();
      });
    }
  }

  window.U4PlanNav = {
    ALL_PLANS: ALL_PLANS,
    PLAN_SEED_MAP: PLAN_SEED_MAP,
    STATIC_PDF_MAP: STATIC_PDF_MAP,
    getStaticPdfUrl: getStaticPdfUrl,
    getStaticPdfPair: getStaticPdfPair,
    enhanceInteractiveTabBars: enhanceInteractiveTabBars,
    stepBy: stepBy,
    init: function (opts) {
      opts = opts || {};
      if (opts.planId) state.planId = normalizePlanId(opts.planId);
      if (opts.headerEl) state.headerEl = opts.headerEl;
      if (opts.onLangChange) state.onLangChange = opts.onLangChange;
      if (opts.onThemeChange) state.onThemeChange = opts.onThemeChange;
      if (opts.onPlanData) state.onPlanData = opts.onPlanData;
      if (opts.onRefresh) state.onRefresh = opts.onRefresh;
      if (opts.onRefreshFailed) state.onRefreshFailed = opts.onRefreshFailed;

      var retBtn = document.getElementById("u4gBpReturnBtn");
      if (retBtn) retBtn.addEventListener("click", function () { setMode("human"); });

      applyThemeAndLang();
      setMode(params.get("print") === "1" || window.location.hash === "#view=blueprint" ? "blueprint" : "human");
      renderHeader();
      renderPrintQrStamp();
      enhanceInteractiveTabBars();
      setTimeout(enhanceInteractiveTabBars, 60);

      window.addEventListener("beforeprint", function () {
        renderPrintQrStamp();
        if (state.mode !== "blueprint") setMode("blueprint");
      });
      window.addEventListener("afterprint", function () {
        if (params.get("print") !== "1" && window.location.hash !== "#view=blueprint") setMode("human");
      });

      reportPlanContext();
      if (opts.autoHydrate !== false && params.get("snapshot") !== "1") {
        setTimeout(function () { loadPlanTruth(state.planId, { manual: false, liveRefresh: true }); }, 20);
      }

      // Silent Network-First Service Worker for offline job-site basement resilience (zero UI prompts)
      if (!isEmbedded && typeof navigator !== "undefined" && "serviceWorker" in navigator && window.location.protocol === "https:") {
        try { navigator.serviceWorker.register("../../sw.js").catch(function () {}); } catch (_) {}
      }
    },
    getLang: function () { return state.lang; },
    setLang: function (nextL) { commitNavLang(nextL, ""); },
    getTheme: function () { return state.theme; },
    getPlanId: function () { return state.planId; },
    getLiveData: function () { return state.liveData; },
    getLastPlanRev: function () { return (state.liveMeta && state.liveMeta.baseRev) || ""; },
    loadPlanTruth: loadPlanTruth,
    rejectPlanData: function (reason) { state.pendingRejection = String(reason || "rejected by the page"); },
    refreshPlanData: refreshPlanData,
    generateQrSvg: generateQrSvg,
    renderPrintQrStamp: renderPrintQrStamp,
    isEmbedded: function () { return isEmbedded; },
    getBootParams: function () {
      return {
        step: params.get("step") || "",
        wall: params.get("wall") || "",
        zoom: params.get("zoom") || ""
      };
    },
    postToParent: postToParent,
    reportPlanContext: reportPlanContext,
    captureActivePlanSnapshot: captureActivePlanSnapshot,
    planUrl: planUrl,
    wikiBackUrl: wikiBackUrl,
    renderHeader: renderHeader,
    setMode: setMode,
    triggerPrintPdf: triggerPrintPdf
  };
})();
