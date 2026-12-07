/* ============================================================================
   Plan 1: Attic Hatch, Wood Walkway & Service Platform (R8 Pin & Uninsulated Lid)
   4 Focused Carpentry Views:
     1. Walkway Map (24"×36" hatch outside Door 4 + pinned NW Bedroom Closet + draggable 30"×30" platform)
     2. Door 4 Framing (full-width framing SVG + uncropped upright Door 4 landing photo)
     3. Lid & Lumber (uninsulated 3/4" plywood lid + foam dust gasket + walkway/platform lumber)
     4. Pre-Cut Checks (interactive crew pre-cut hold checklist)
   Zero Lid Batts/Dam · Pinned NW Closet (X=315.4–352.0, Y=5.4–88.0) · Zero Prices · EN / MX-ES / RU
   ============================================================================ */
(function () {
  "use strict";

  var STEPS = [
    { id: "map",     en: "1. Walkway Map",     es: "1. Mapa y Pasillo",    ru: "1. Карта и мостки" },
    { id: "framing", en: "2. Door 4 Framing",  es: "2. Marco Puerta 4",    ru: "2. Проём у двери 4" },
    { id: "seal",    en: "3. Lid & Lumber",    es: "3. Tapa y Madera",     ru: "3. Крышка и доски" },
    { id: "checks",  en: "4. Pre-Cut Checks",  es: "4. Candados de Corte", ru: "4. Проверки до резки" }
  ];

  var SC = 0.86;
  var OX = 28;
  var OY = 40;
  function px(xIn) { return +(OX + xIn * SC).toFixed(1); }
  function py(yIn) { return +(OY + yIn * SC).toFixed(1); }

  var HATCH_DOOR4 = { x: 112, y: 74, w: 24, h: 36 };

  /* P4 S3: declared fact bindings (view adapter, not a source of truth).
     Each fact names its path in the accepted plan input (content/data/attic-hatch-plan-data.json or the
     backend's copy of it). The printed guide states these values only through FV/FS/FP below, so one input
     revision changes the text, the drawing and the checks together. Independent facts stay independent:
     the walkway width is its own field even when it has the same number as the hatch width. */
  var FACT_DECL = [
    { id: "hatch_w",  path: ["dimensions", "finished_clear_width_in", "value"],  base: 24 },
    { id: "hatch_l",  path: ["dimensions", "finished_clear_length_in", "value"], base: 36 },
    { id: "walk_w",   path: ["dimensions", "walkway_min_width_in", "value"],     base: 24 },
    { id: "platform", path: ["dimensions", "service_platform_in", "value"],      base: 30 },
    { id: "attic_h",  path: ["dimensions", "attic_height_in", "value"],          base: 66 },
    { id: "joist_b",  path: ["dimensions", "joist_bay_width_b_in", "value"],     base: null },
    { id: "kit_w",    path: ["dimensions", "proposed_wood_kit_cut_width_in", "value"],  base: 27.5 },
    { id: "kit_l",    path: ["dimensions", "proposed_wood_kit_cut_length_in", "value"], base: 39.5 },
    { id: "fur_w",    path: ["equipment_basis", "furnace", "width_in"],  base: 14.19 },
    { id: "fur_d",    path: ["equipment_basis", "furnace", "depth_in"],  base: 29 },
    { id: "fur_h",    path: ["equipment_basis", "furnace", "height_in"], base: 33.25 }
  ];
  /* The proposed wood kit (rough opening) in the plan data was proposed for this finished clear opening
     (Attic Practical Guide R6). With any other clear opening the kit is "not reconciled": nothing here
     re-derives it. */
  var KIT_BASIS = { hatch_w: 24, hatch_l: 36, kit_w: 27.5, kit_l: 39.5 };
  var FACTS = {};
  FACT_DECL.forEach(function (d) { FACTS[d.id] = d.base; });
  var factInput = { rev: "", source: "embedded", holds: [], applied: false, staleReason: "", fireGate: "hold" };
  /* Ceiling fire-rating gate from the plan data (enclosure_rules.fire_rating_gate). Missing or unknown stays a
     hold; the on-page buttons are a labelled local what-if and never outlive a new revision. */
  /* Explicit supported statuses only; anything else (e.g. UNRATED_PENDING_CONFIRMATION) stays a hold. */
  var FIRE_GATE_STATUS = { "CLEARED_UNRATED_1906_LANDING_CEILING": "non_rated" };
  function fireGateOf(data) {
    var g = String((data && data.enclosure_rules && data.enclosure_rules.fire_rating_gate) || "").trim();
    return Object.prototype.hasOwnProperty.call(FIRE_GATE_STATUS, g) ? FIRE_GATE_STATUS[g] : "hold";
  }

  function factOf(data, path) {
    var cur = data;
    for (var i = 0; i < path.length; i++) {
      if (!cur || typeof cur !== "object" || !(path[i] in cur)) return { missing: true };
      cur = cur[path[i]];
    }
    if (cur === null) return { value: null };
    var n = Number(cur);
    return (typeof cur === "number" || (typeof cur === "string" && cur.trim() !== "")) && isFinite(n) ? { value: n } : { missing: true };
  }

  /* Validate a whole input first; apply all facts together or none (refresh stays coherent). */
  function applyFactInput(data, meta) {
    var problems = [];
    if (!data || data.room_id !== "attic" || !data.dimensions || typeof data.dimensions !== "object") problems.push("not the attic plan input");
    var next = {};
    if (!problems.length) {
      FACT_DECL.forEach(function (d) {
        var r = factOf(data, d.path);
        if (r.missing) problems.push(d.path.join(".") + " missing or not a number");
        else next[d.id] = r.value;
      });
    }
    var holds = [];
    if (!problems.length && !Array.isArray(data.active_holds)) problems.push("active_holds missing or not a list");
    if (!problems.length) {
      data.active_holds.forEach(function (h) {
        if (h && h.id && String(h.status || "").indexOf("HOLD") >= 0) holds.push({ id: String(h.id), en: String(h.en || ""), es: String(h.es || "") });
      });
    }
    if (problems.length) {
      factInput.staleReason = problems.join("; ");
      if (window.U4PlanNav && typeof window.U4PlanNav.rejectPlanData === "function") window.U4PlanNav.rejectPlanData(factInput.staleReason);
      return { ok: false, problems: problems };
    }
    if (next.joist_b !== FACTS.joist_b) state.joistBay = "unknown";   /* local what-if never outlives a new measured value */
    FACT_DECL.forEach(function (d) { FACTS[d.id] = next[d.id]; });
    factInput.rev = String((meta && meta.baseRev) || data.base_rev || data.revision || "");
    factInput.source = (meta && meta.source) || "local";
    factInput.holds = holds;
    factInput.fireGate = fireGateOf(data);
    state.ceilingType = factInput.fireGate;
    factInput.applied = true;
    factInput.staleReason = "";
    HATCH_DOOR4.w = FACTS.hatch_w != null ? FACTS.hatch_w : 24;   /* unresolved: drawn dashed at the nominal size, labelled "measure on site" */
    HATCH_DOOR4.h = FACTS.hatch_l != null ? FACTS.hatch_l : 36;
    return { ok: true, problems: [] };
  }

  function near(a, b) { return a != null && b != null && Math.abs(a - b) < 1 / 32; }
  /* Kit: reconciled only for the clear opening it was proposed for; never re-derived here. */
  function kitState() {
    var f = FACTS;
    if (f.hatch_w == null || f.hatch_l == null || f.kit_w == null || f.kit_l == null) return "unresolved";
    if (f.kit_w <= f.hatch_w || f.kit_l <= f.hatch_l) return "short";
    return (near(f.hatch_w, KIT_BASIS.hatch_w) && near(f.hatch_l, KIT_BASIS.hatch_l) && near(f.kit_w, KIT_BASIS.kit_w) && near(f.kit_l, KIT_BASIS.kit_l)) ? "reconciled" : "not-reconciled";
  }
  /* Joist bay gate from the plan data: B equal to the kit width fits; wider needs solid side backing; narrower
     needs a structural header plan or another spot. The measured B governs; a local what-if is labelled. */
  function bayDecision() {
    var measured = FACTS.joist_b;
    var whatIf = state.joistBay === "unknown" ? null : parseFloat(state.joistBay);
    var bay = measured != null ? measured : whatIf;
    var d = { bay: bay, basis: measured != null ? "measured" : (whatIf != null ? "what-if" : "none"), kit: kitState() };
    if (bay == null || FACTS.kit_w == null || d.kit !== "reconciled") d.state = "unresolved";
    else if (near(bay, FACTS.kit_w)) d.state = "fits";
    else d.state = bay > FACTS.kit_w ? "backing" : "header";
    return d;
  }
  /* Furnace passes end-first when its width and depth are both inside the clear opening. */
  function furnacePass() {
    var f = FACTS;
    var mw = f.hatch_w == null || f.fur_w == null ? null : f.hatch_w - f.fur_w;
    var ml = f.hatch_l == null || f.fur_d == null ? null : f.hatch_l - f.fur_d;
    if ((mw != null && mw <= 0) || (ml != null && ml <= 0)) return { state: "fail", mw: mw, ml: ml };
    return { state: mw == null || ml == null ? "unresolved" : "pass", mw: mw, ml: ml };
  }
  function derivedSpan(id, st, txt, svg, value) {
    var tag = svg ? "tspan" : "span";
    return "<" + tag + ' data-u4-derived="' + id + '" data-u4-state="' + st + '"' + (value != null ? ' data-u4-value="' + esc(value) + '"' : "") + ">" + esc(txt) + "</" + tag + ">";
  }
  /* Printed wording for the data's fire-rating gate (with its derived slot for the producer check). */
  function fireGateLead(lang) {
    var g = factInput.fireGate;
    var t = g === "non_rated"
      ? { en: "measure joist bay B first (fire rating cleared: unrated 1906 landing ceiling).", es: "mide primero el claro B entre vigas (cortafuego descartado: plafón 1906 sin clasificación).", ru: "сначала замерьте просвет балок B (огнестойкость не требуется: потолок 1906 г. без класса)." }
      : g === "fire_rated"
        ? { en: "order a listed fire-rated door first (rated ceiling).", es: "pide primero una puerta cortafuego listada (plafón clasificado).", ru: "сначала закажите сертифицированный противопожарный люк." }
        : { en: "confirm fire-rating &amp; joist bay first.", es: "verifica vigas y cortafuego primero.", ru: "подтвердите огнестойкость и шаг балок." };
    return '<span data-u4-derived="fire_gate" data-u4-state="' + g + '">' + t[lang] + "</span>";
  }
  function walkSummary(m) {
    return m.walkKnown
      ? m.walkFt + "ft " + m.walkState + " 20ft limit (" + m.walkSheets + " walkway sheets + 1 platform/lid sheet)"
      : "unresolved (provisional ≈" + m.walkFt + "ft, ≈" + m.walkSheets + " walkway sheets + 1 platform/lid sheet; measure on site: " + m.walkUnknown.join(", ") + ")";
  }
  function walkColors(m) {
    return m.walkState === "within" ? ["#2f6b3f", "#e4f0e6", "is-ok", "is-pass"] : m.walkState === "over" ? ["#a8281c", "#f9e6e4", "is-fail", "is-fail"] : ["#9a5b06", "#fdf3e1", "is-warn", "is-warn"];
  }
  function marginTxt(v) { return v == null ? fmtIn(null) : (v < 0 ? "-" : "+") + fmtIn(Math.abs(v)); }
  function kitPair() { return fmtIn(FACTS.kit_w) + " × " + fmtIn(FACTS.kit_l); }
  function kitNoteTxt(ks) {
    return ks === "reconciled" ? L("proposed kit (hold until joist bay B is checked)", "marco propuesto (en espera hasta revisar el claro B)", "предлагаемая рама (ждать проверки просвета B)")
      : ks === "short" ? L("kit is not larger than the clear opening: not usable", "el marco no es mayor que el claro libre: no sirve", "рама не больше просвета: не годится")
      : ks === "not-reconciled" ? L("kit not reconciled with this clear opening: re-derive before cutting", "marco no conciliado con este claro libre: recalcular antes de cortar", "рама не согласована с этим просветом: пересчитать до резки")
      : L("kit size unresolved", "medida del marco sin resolver", "размер рамы не определён");
  }
  function bayTxt(bd) {
    var src = bd.basis === "measured" ? L(" (measured, plan data)", " (medido, datos del plano)", " (замер, данные плана)") : L(" (what-if, not measured)", " (supuesto, no medido)", " (допущение, не замер)");
    if (bd.bay == null) return L("Joist bay B: measure on site before cutting", "Claro entre vigas B: medir en obra antes de cortar", "Просвет балок B: замерить на месте до резки");
    var head = L("Joist bay B = ", "Claro entre vigas B = ", "Просвет балок B = ") + fmtIn(bd.bay) + src;
    if (bd.state === "fits") return head + L(" — kit fits between joists", " — el marco calza entre vigas", " — рама входит между балками");
    if (bd.state === "backing") return head + L(" — add solid side backing", " — agregar respaldo lateral sólido", " — добавить боковые вкладыши");
    if (bd.state === "header") return head + L(" — structural header plan or another spot", " — plan de cabezal estructural u otro lugar", " — несущая перемычка или другое место");
    return head + L(" — no decision: " + kitNoteTxt(bd.kit), " — sin decisión: " + kitNoteTxt(bd.kit), " — решения нет: " + kitNoteTxt(bd.kit));
  }

  function fmtIn(v) {
    if (v == null) return L("measure on site", "medir en obra", "измерить на месте");
    var n = Math.round(v * 16) / 16;
    var whole = Math.floor(n);
    var six = Math.round((n - whole) * 16);
    if (!six) return whole + '"';
    var den = 16;
    while (six % 2 === 0) { six /= 2; den /= 2; }
    return whole + "-" + six + "/" + den + '"';
  }
  function numTxt(v) { return v == null ? "?" : String(+(+v).toFixed(3)); }
  /* FV: HTML slot, FS: SVG slot, FP: plain text (escaped contexts). Pairs: "hatch" (W × L), "platform" (P × P). */
  function slotPair(id) { return id === "hatch" ? ["hatch_w", "hatch_l"] : (id === "platform" ? ["platform", "platform"] : [id]); }
  function FP(id) { return slotPair(id).map(function (f) { return fmtIn(FACTS[f]); }).join(" × "); }
  function FX(id, sep) { return slotPair(id).map(function (f) { return numTxt(FACTS[f]); }).join(sep || "x"); }
  function FV(id) {
    return slotPair(id).map(function (f) {
      return '<span class="u4h-fact" data-u4-fact="' + f + '"' + (FACTS[f] == null ? ' data-u4-unresolved="1"' : "") + ">" + esc(fmtIn(FACTS[f])) + "</span>";
    }).join(" × ");
  }
  function FS(id) {
    return slotPair(id).map(function (f) {
      return '<tspan data-u4-fact="' + f + '"' + (FACTS[f] == null ? ' data-u4-unresolved="1"' : "") + ">" + esc(fmtIn(FACTS[f])) + "</tspan>";
    }).join(" × ");
  }

  /* Recorded only after the printed guide has rendered this input (P4 S2/S3 acceptance). */
  function recordGuideAcceptance() {
    if (!factInput.applied) return;
    var prev = (window.U4AcceptedInput || []).filter(function (a) { return a.component === "printed-guide"; }).pop();
    if (prev && prev.base_rev === factInput.rev && prev.source === factInput.source &&
        JSON.stringify(prev.bound_facts.map(function (b) { return b.value; })) === JSON.stringify(FACT_DECL.map(function (d) { return FACTS[d.id]; }))) return;
    window.U4AcceptedInput = (window.U4AcceptedInput || []).concat([{
      file: factInput.source === "local" ? "attic-hatch-plan-data.json" : null,
      source: factInput.source,
      base_rev: factInput.rev,
      component: "printed-guide",
      bound_facts: FACT_DECL.map(function (d) { return { id: d.id, path: d.path.join("."), value: FACTS[d.id] }; }),
      bound_holds: factInput.holds.map(function (h) { return h.id; })
    }]);
  }

  function factStripHtml() {
    var holds = factInput.holds.map(function (h) {
      var txt = L(h.en, h.es || h.en, h.en);
      return '<div class="u4h-fact-hold" data-u4-hold="' + esc(h.id) + '"><strong>' + L("Active hold", "Candado activo", "Активная пауза") + " (" + esc(h.id) + "):</strong> " + esc(txt) + "</div>";
    }).join("");
    var stale = factInput.staleReason
      ? '<div class="u4h-fact-stale" data-u4-stale="1"><strong>' + L("Not refreshed", "No actualizado", "Не обновлено") + ":</strong> " + esc(factInput.staleReason) + " · " + L("showing", "mostrando", "показано") + " " + esc(factInput.rev || L("built-in values", "valores integrados", "встроенные значения")) + "</div>"
      : "";
    return '<div class="u4h-fact-strip" data-u4-facts="attic-hatch">' +
      "<div><strong>" + L("Plan data", "Datos del plano", "Данные плана") + ':</strong> <span data-u4-fact="rev">' + esc(factInput.rev || L("built-in values (no plan data loaded)", "valores integrados (sin datos del plano)", "встроенные значения (данные не загружены)")) + "</span>" +
      " · " + L("Hatch clear", "Escotilla libre", "Люк в свету") + ": " + FV("hatch") +
      " · " + L("Walkway min. width", "Ancho mín. pasillo", "Мин. ширина мостков") + ": " + FV("walk_w") +
      " · " + L("Platform", "Plataforma", "Площадка") + ": " + FV("platform") +
      " · " + L("Attic height", "Altura del ático", "Высота чердака") + ": " + FV("attic_h") +
      " · " + L("Joist bay B", "Claro entre vigas B", "Просвет балок B") + ": " + FV("joist_b") +
      " · " + L("Proposed kit (rough opening)", "Marco propuesto (vano rústico)", "Предлагаемая рама (черновой проём)") + ": " + FV("kit_w") + " × " + FV("kit_l") +
      " · " + L("Furnace W × D × H", "Calefactor an. × fondo × alto", "Печь Ш × Г × В") + ": " + FV("fur_w") + " × " + FV("fur_d") + " × " + FV("fur_h") + ".</div>" +
      holds + stale + "</div>";
  }
  /* The fact strip has its own "Plan measurements" panel, once per page, beside the hold bar (which keeps only
     the hold). The printed sheets still carry it (generate_static_plan_pdfs). */
  function factPanelHtml() {
    var n = factInput.holds.length;
    var flag = factInput.staleReason ? " · " + L("Not refreshed", "No actualizado", "Не обновлено") : "";
    return "<summary>" + (n
      ? L("Plan measurements and active holds (" + n + ")", "Medidas del plano y candados activos (" + n + ")", "Размеры плана и активные паузы (" + n + ")")
      : L("Plan measurements", "Medidas del plano", "Размеры плана")) +
      esc(flag) + "</summary>" +
      '<div class="u4-plan-facts-body">' + factStripHtml() + "</div>";
  }


  var bootParams = new URLSearchParams(window.location.search || "");

  function resolveStep(raw) {
    var s = String(raw || "").toLowerCase().trim();
    if (s === "2" || s === "framing" || s === "hatch" || s === "spot" || s === "opening") return "framing";
    if (s === "3" || s === "seal" || s === "lid" || s === "lumber" || s === "dam") return "seal";
    if (s === "4" || s === "checks" || s === "hold" || s === "gates") return "checks";
    return "map";
  }

  var rawFx = bootParams.get("fx");
  var rawFy = bootParams.get("fy");
  var initFx = rawFx !== null && rawFx !== "" ? Number(rawFx) : NaN;
  var initFy = rawFy !== null && rawFy !== "" ? Number(rawFy) : NaN;
  var state = {
    step: resolveStep(bootParams.get("step")),
    furnacePos: {
      x: isFinite(initFx) && initFx >= 162 && initFx <= 420 ? Math.round(initFx) : 174,
      y: isFinite(initFy) && initFy >= 140 && initFy <= 274 ? Math.round(initFy) : 258
    },
    preset: "sw_dining",
    ceilingType: "non_rated",
    joistBay: "unknown",
    checks: {},
    dragActive: false
  };

  function getLang() {
    if (window.U4PlanNav && typeof window.U4PlanNav.getLang === "function") {
      var l = window.U4PlanNav.getLang();
      if (l === "ru" || l === "es") return l;
      return "en";
    }
    var hl = String(document.documentElement.lang || "").toLowerCase();
    if (hl.indexOf("ru") === 0) return "ru";
    if (hl.indexOf("es") === 0) return "es";
    return "en";
  }

  function L(en, es, ru) {
    var l = getLang();
    return l === "ru" ? ru : (l === "es" ? es : en);
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function computeWalkway(fPos) {
    var h = HATCH_DOOR4;
    var halfP = (FACTS.platform != null ? FACTS.platform : 30) / 2;
    var halfD = (FACTS.fur_d != null ? FACTS.fur_d : 29) / 2;
    var platCenterY = fPos.y - (halfD + halfP);
    var hallSpineY = 108;
    var platEdgeY = platCenterY <= hallSpineY ? Math.min(fPos.y - halfD, platCenterY + halfP) : platCenterY - halfP;
    var hatchEastX = h.x + h.w / 2;
    var hatchMidY = h.y;
    var pts;

    if (fPos.x >= 162 && fPos.x <= 192 && platEdgeY >= hatchMidY) {
      pts = [
        { x: hatchEastX, y: hatchMidY },
        { x: fPos.x,     y: hatchMidY },
        { x: fPos.x,     y: platEdgeY }
      ];
    } else {
      var entryX = 170;
      pts = [
        { x: hatchEastX, y: hatchMidY },
        { x: entryX,     y: hatchMidY },
        { x: entryX,     y: hallSpineY },
        { x: fPos.x,     y: hallSpineY },
        { x: fPos.x,     y: platEdgeY }
      ];
    }

    var lenIn = 0;
    for (var i = 1; i < pts.length; i++) {
      lenIn += Math.abs(pts[i].x - pts[i - 1].x) + Math.abs(pts[i].y - pts[i - 1].y);
    }
    var walkFt = +(lenIn / 12).toFixed(1);
    /* The route's endpoints depend on the hatch width, platform size and furnace depth. If any is unknown the
       drawn route is provisional: no definite length and no 20 ft verdict. */
    var unknown = [];
    if (FACTS.hatch_w == null) unknown.push(L("hatch width", "ancho de escotilla", "ширина люка"));
    if (FACTS.platform == null) unknown.push(L("platform size", "tamaño de plataforma", "размер площадки"));
    if (FACTS.fur_d == null) unknown.push(L("furnace depth", "fondo del calefactor", "глубина печи"));
    var walkKnown = unknown.length === 0;
    var walkPass = walkKnown ? walkFt <= 20.0 : null;
    var walkSheets = walkFt <= 7 ? 1 : (walkFt <= 14 ? 2 : (walkFt <= 20 ? 3 : Math.ceil(walkFt / 7)));
    var dStr = pts.map(function (pt, idx) {
      return (idx === 0 ? "M " : " L ") + px(pt.x) + " " + py(pt.y);
    }).join("");

    return {
      pts: pts,
      d: dStr,
      walkFt: walkFt,
      walkPass: walkPass,
      walkKnown: walkKnown,
      walkUnknown: unknown,
      walkState: walkKnown ? (walkPass ? "within" : "over") : "unresolved",
      lenTxt: walkKnown ? walkFt + " ft" : "≈" + walkFt + " ft " + L("(provisional)", "(provisional)", "(предварительно)"),
      sheetsTxt: walkKnown ? String(walkSheets) : "≈" + walkSheets,
      walkSheets: walkSheets,
      totalSheets: walkSheets + 1
    };
  }

  function syncUrl() {
    try {
      var next = new URLSearchParams(window.location.search || "");
      next.set("step", state.step);
      next.set("fx", String(Math.round(state.furnacePos.x)));
      next.set("fy", String(Math.round(state.furnacePos.y)));
      window.history.replaceState(null, "", "?" + next.toString() + (window.location.hash || ""));
    } catch (_) {}
  }

  function renderMapLegend() {
    var items = [
      { col: "#1f5f7a", lbl: L('' + FP("hatch") + ' Clear Hatch (Outside Door 4)', 'Escotilla ' + FP("hatch") + ' (Afuera Puerta 4)', 'Чистовой люк ' + FP("hatch") + ' (у двери 4)') },
      { col: "#d99b52", lbl: L('' + FP("walk_w") + ' Continuous Wood Walkway', 'Pasillo Continuo Madera ' + FP("walk_w") + '', 'Сплошные деревянные мостки ' + FP("walk_w") + '') },
      { col: "#2f6b3f", lbl: L('' + FP("platform") + ' Wood Service Platform', 'Plataforma Servicio ' + FP("platform") + '', 'Сервисная площадка ' + FP("platform") + '') },
      { col: "#7c4d12", lbl: L('1×2 Wood Cable Guards (0 roof screws)', 'Guardacables madera 1×2 (0 tornillos techo)', 'Ограждение кабелей 1×2 (0 винтов в крышу)') },
      { col: "#9a5b06", lbl: L("NW Temp. Closet (Keep Open)", "Clóset NO Temp. (Mantener Abierto)", "Врем. проём шкафа СЗ (не закрывать)") }
    ];
    return '<div class="u4h-legend-row">' +
      items.map(function (it) {
        return '<span class="u4h-legend-chip"><span class="u4h-legend-dot" style="background:' + it.col + '"></span>' + esc(it.lbl) + "</span>";
      }).join("") +
      "</div>";
  }

  function renderEquipDrawer(m) {
    var rows = [
      L(
        m.sheetsTxt + ' sheets (4×8) of 23/32" rated OSB or 3/4" structural plywood for the ' + FP("walk_w") + ' walkway (1 strip per sheet; never 3/8" ply).',
        m.sheetsTxt + ' hojas 4×8 de OSB estructural 23/32" o triplay CDX 3/4" para el pasillo de ' + FP("walk_w") + ' (1 tira por hoja; nunca triplay 3/8").',
        m.sheetsTxt + ' лист. (4×8 футов) конструкционной плиты OSB 23/32" или фанеры CDX 3/4" для мостков шириной ' + FP("walk_w") + ' (1 полоса с листа; фанеру 3/8" не применять).'
      ),
      L(
        '1 additional 4×8 sheet of 3/4" plywood for the level ' + FP("platform") + ' North service platform and removable lid (no lid batts or dam above unconditioned Door 4 landing).',
        '1 hoja 4×8 adicional de triplay 3/4" para la plataforma nivelada de ' + FP("platform") + ' (lado Norte) y la tapa removible (sin fibra ni dique sobre el descanso no acondicionado).',
        '1 дополнительный лист 4×8 фанеры 3/4" для горизонтальной сервисной площадки ' + FP("platform") + ' (с севера) и съёмной крышки люка (без утеплителя и бортика над неотапливаемой площадкой двери 4).'
      ),
      L(
        'Clean 1×2 ledger strips + continuous 1/2" × 1/8" closed-cell foam dust gasket + 3/8" backer rod and caulk for fixed outer frame.',
        'Tiras limpias de 1×2 + empaque continuo de espuma cerrada de 1/2" × 1/8" + cordón de respaldo de 3/8" y sellador en el marco fijo.',
        'Чистые опорные бруски 1×2 + сплошной пылезащитный уплотнитель из закрытоячеистой пены 1/2" × 1/8" + шнур 3/8" и герметик по контуру неподвижной рамы.'
      ),
      L(
        '4 compression latches mounted outside the ' + FP("hatch") + ' clear opening' + (factInput.fireGate === "non_rated" ? '.' : ' (or listed ' + FP("hatch") + ' clear fire door if ceiling is fire-rated).'),
        '4 broches de compresión montados fuera del claro libre de ' + FP("hatch") + (factInput.fireGate === "non_rated" ? '.' : ' (o puerta cortafuego listada de ' + FP("hatch") + ' libres si aplica).'),
        '4 прижимные защёлки снаружи чистового просвета ' + FP("hatch") + (factInput.fireGate === "non_rated" ? '.' : ' (или сертифицированный противопожарный люк с просветом ' + FP("hatch") + ', если потолок противопожарный).')
      ),
      L(
        '1 permanent switched enclosed LED utility light near hatch + 1 line-side 120V GFCI outlet within 25 ft of furnace.',
        '1 lámpara LED cerrada permanente con apagador junto a la escotilla + 1 contacto GFCI 120V a ≤ 25 pies del calefactor.',
        '1 стационарный закрытый LED-светильник с выключателем у люка + 1 сервисная розетка GFCI 120В не далее 25 футов от печи.'
      )
    ];
    return '<details class="u4h-equip-wrap">' +
      '<summary class="u4h-equip-btn"><span>' + L("Equipment & Supplies (Carpentry & Lid)", "Equipo y suministros (Carpintería y Tapa)", "Оборудование и материалы (Плотницкие работы и крышка)") + '</span><span>▾</span></summary>' +
      '<div class="u4h-equip-body"><ul class="u4h-info-list">' +
      rows.map(function (r) { return "<li>" + esc(r) + "</li>"; }).join("") +
      "</ul></div>" +
      "</details>";
  }

  function walkPillText(m) {
    return L(
      'Continuous ' + FP("walk_w") + ' wood walkway: ' + m.lenTxt + ' (20 ft max) · ' + m.sheetsTxt + ' walkway sheets + 1 sheet ' + FP("platform") + ' platform',
      'Pasillo continuo ' + FP("walk_w") + ': ' + m.lenTxt.replace(" ft", " pies") + ' (máx. 20 pies) · ' + m.sheetsTxt + ' hojas pasillo + 1 hoja plataforma ' + FP("platform") + '',
      'Сплошные мостки ' + FP("walk_w") + ': ' + m.lenTxt.replace(" ft", " фут.") + ' (макс. 20 фут.) · ' + m.sheetsTxt + ' лист. мостки + 1 лист площадка ' + FP("platform") + ''
    );
  }

  function renderCarpentryMapSvg(m) {
    var h = HATCH_DOOR4;
    var hx = px(h.x), hy = py(h.y);
    var hw = +(h.w * SC).toFixed(1), hh = +(h.h * SC).toFixed(1);
    var fx = px(state.furnacePos.x);
    var fy = py(state.furnacePos.y);
    var fW = +((FACTS.fur_h != null ? FACTS.fur_h : 33.25) * SC).toFixed(1);
    var fH = +((FACTS.fur_d != null ? FACTS.fur_d : 29) * SC).toFixed(1);
    var pS = +((FACTS.platform != null ? FACTS.platform : 30) * SC).toFixed(1);
    var walkW = FACTS.walk_w != null ? FACTS.walk_w : 24;
    var walkCol = walkColors(m)[0];
    var walkFill = walkColors(m)[1];
    var clX = px(315.4), clY = py(5.4), clW = +(36.6 * SC).toFixed(1), clH = +(82.6 * SC).toFixed(1);
    var clMidX = +(clX + clW / 2).toFixed(1);

    return '<svg id="atticWalkwaySvg" viewBox="0 0 516 344" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(L("True-scale map of " + FX("hatch") + " hatch outside Door 4, pinned NW bedroom closet, " + FX("walk_w") + "-inch" + " wood walkway and " + FX("platform") + " service platform", "Mapa a escala de escotilla " + FX("hatch") + " afuera de Puerta 4, clóset NO temporal, pasillo de madera de " + FX("walk_w") + " pulgadas y plataforma de " + FX("platform") + "", "Карта чердака в масштабе 1:1: люк " + FX("hatch") + " у двери 4, временный проём шкафа СЗ, мостки " + FX("walk_w") + " дюйма и площадка " + FX("platform") + "")) + '" style="touch-action:none">' +
      (function () {
        var t = L(
          'TRUE-SCALE ATTIC MAP · ' + FS("hatch") + ' HATCH (OUTSIDE DOOR 4)|' + FS("walk_w") + ' WALKWAY + ' + FS("platform") + ' PLATFORM',
          'PLANTA DE ÁTICO A ESCALA · ESCOTILLA ' + FS("hatch") + ' (PUERTA 4)|PASILLO ' + FS("walk_w") + ' + PLATAFORMA ' + FS("platform") + '',
          'КАРТА ЧЕРДАКА 1:1 · ЛЮК ' + FS("hatch") + ' (У ДВЕРИ 4)|МОСТКИ ' + FS("walk_w") + ' + ПЛОЩАДКА ' + FS("platform") + ''
        ).split("|");
        return '<text x="14" y="16" font-size="8.6" font-weight="800" fill="#1f5f7a">' + t[0] + "</text>" +
          '<text x="14" y="28" font-size="8.6" font-weight="800" fill="#1f5f7a">+ ' + t[1] + "</text>";
      })() +
      '<g transform="translate(486,25)">' +
        '<circle r="19" fill="#f4f5f3" stroke="#98a4a8" stroke-width="1"/>' +
        '<polygon points="0,-4 -2.5,1.5 2.5,1.5" fill="#a8281c"/>' +
        '<text x="0" y="-8" text-anchor="middle" font-size="8.6" font-weight="800" fill="#a8281c">' + L("N", "N", "С") + '</text>' +
        '<text x="0" y="15" text-anchor="middle" font-size="8.6" font-weight="700" fill="#5d686d">' + L("S", "S", "Ю") + '</text>' +
        '<text x="12" y="3.5" text-anchor="middle" font-size="8.6" font-weight="700" fill="#5d686d">' + L("E", "E", "В") + '</text>' +
        '<text x="-12" y="3.5" text-anchor="middle" font-size="8.6" font-weight="700" fill="#5d686d">' + L("W", "O", "З") + "</text>" +
      "</g>" +

      '<rect x="' + px(66) + '" y="' + py(34) + '" width="' + +(81 * SC).toFixed(1) + '" height="' + +(74 * SC).toFixed(1) + '" rx="3" fill="#fdf6e7" stroke="#9a5b06" stroke-width="1.4" stroke-dasharray="5 3"/>' +
      '<text x="' + px(96) + '" y="' + py(44) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#9a5b06">' + L("DOOR 4 LANDING", "DESCANSO PUERTA 4", "ПЛОЩАДКА ДВЕРИ 4") + "</text>" +
      '<line x1="' + px(147) + '" y1="' + py(58) + '" x2="' + px(147) + '" y2="' + py(94) + '" stroke="#1f5f7a" stroke-width="2.4"/>' +
      '<path d="M ' + px(147) + " " + py(94) + " A " + +(26 * SC).toFixed(1) + " " + +(26 * SC).toFixed(1) + " 0 0 0 " + px(173) + " " + py(58) + '" fill="none" stroke="#1f5f7a" stroke-width="1" stroke-dasharray="3 2"/>' +

      '<path d="M ' + px(31.5) + " " + py(108) + " L " + px(147) + " " + py(108) + " L " + px(147) + " " + py(234) + " L " + px(0) + " " + py(234) + " L " + px(0) + " " + py(174) + " L " + px(31.5) + " " + py(174) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(88) + '" y="' + py(174) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Kitchen", "Cocina", "Кухня") + "</text>" +

      '<path d="M ' + px(147) + " " + py(58) + " L " + px(207) + " " + py(58) + " L " + px(207) + " " + py(88) + " L " + px(352) + " " + py(88) + " L " + px(352) + " " + py(142) + " L " + px(147) + " " + py(142) + ' Z" fill="#f4f5f3" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(256) + '" y="' + py(120) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Central Hallway", "Pasillo Central", "Центральный коридор") + "</text>" +

      '<rect x="' + px(207) + '" y="' + py(0) + '" width="' + +(72.1 * SC).toFixed(1) + '" height="' + +(82.125 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(243) + '" y="' + py(43) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Bathroom", "Baño", "Ванная") + "</text>" +

      '<!-- Untreated 1x2 wood furring cable guard strips within 6 ft of hatch/NW closet + catwalk (0 roof screws) -->' +
      '<line x1="' + px(140) + '" y1="' + py(64) + '" x2="' + px(198) + '" y2="' + py(64) + '" stroke="#7c4d12" stroke-width="2.0" stroke-dasharray="6 2"/>' +
      '<line x1="' + px(140) + '" y1="' + py(84) + '" x2="' + px(198) + '" y2="' + py(84) + '" stroke="#7c4d12" stroke-width="2.0" stroke-dasharray="6 2"/>' +
      '<line x1="' + px(294) + '" y1="' + py(96) + '" x2="' + px(352) + '" y2="' + py(96) + '" stroke="#7c4d12" stroke-width="2.0" stroke-dasharray="6 2"/>' +
      '<text x="' + px(203) + '" y="' + py(94) + '" text-anchor="start" font-size="8.6" font-weight="800" fill="#7c4d12">' + L("1×2 wood guards", "Guardacables 1×2", "Бруски 1×2") + "</text>" +
      '<text x="' + px(203) + '" y="' + py(105) + '" text-anchor="start" font-size="8.6" font-weight="700" fill="#7c4d12">' + L("(0 roof screws)", "(0 tornillos al techo)", "(0 винтов в крышу)") + "</text>" +

      '<rect x="' + px(279.1) + '" y="' + py(5.4) + '" width="' + +(36.3 * SC).toFixed(1) + '" height="' + +(82.6 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(297.2) + '" y="' + py(47) + '" text-anchor="middle" font-size="8.6" font-weight="700" fill="#5d686d" transform="rotate(-90 ' + px(297.2) + ' ' + py(47) + ')">' + L("Laundry", "Lavandería", "Прачечная") + "</text>" +

      '<rect x="' + clX + '" y="' + clY + '" width="' + clW + '" height="' + clH + '" rx="2.5" fill="#fdf6e7" stroke="#9a5b06" stroke-width="1.5" stroke-dasharray="4 2"/>' +
      '<text x="' + clMidX + '" y="' + (clY - 4).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#9a5b06">' + L("Temp. closet (open)", "Clóset temporal (abierto)", "Временный шкаф (открыт)") + "</text>" +

      '<path d="M ' + px(352) + " " + py(0) + " L " + px(437.5) + " " + py(0) + " L " + px(474) + " " + py(34) + " L " + px(474) + " " + py(96) + " L " + px(437.5) + " " + py(136) + " L " + px(352) + " " + py(136) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(410) + '" y="' + py(66) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Bedroom", "Recámara", "Спальня") + "</text>" +

      '<rect x="' + px(147) + '" y="' + py(142) + '" width="' + +(146.7 * SC).toFixed(1) + '" height="' + +(155.75 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(246) + '" y="' + py(166) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Dining Room", "Comedor", "Столовая") + "</text>" +

      '<path d="M ' + px(293.7) + " " + py(142) + " L " + px(473.5) + " " + py(142) + " L " + px(508) + " " + py(178) + " L " + px(508) + " " + py(258) + " L " + px(473.5) + " " + py(297.75) + " L " + px(293.7) + " " + py(297.75) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(400) + '" y="' + py(222) + '" text-anchor="middle" font-size="9.0" font-weight="700" fill="#5d686d">' + L("Living Room", "Sala", "Гостиная") + "</text>" +

      '<path id="atticWalkHalo" d="' + m.d + '" fill="none" stroke="' + walkCol + '" stroke-width="' + +(30 * SC).toFixed(1) + '" stroke-linejoin="round" opacity="0.12"/>' +
      '<path id="atticWalkBand" data-u4-geom="walkway-band"' + (FACTS.walk_w == null ? ' data-u4-unresolved="1"' : '') + ' d="' + m.d + '" fill="none" stroke="#d9a86c" stroke-width="' + +(walkW * SC).toFixed(1) + '" stroke-linejoin="round" opacity="0.62"/>' +
      '<path id="atticWalkCenter" d="' + m.d + '" fill="none" stroke="' + walkCol + '" stroke-width="2.2" stroke-dasharray="5 3"/>' +

      '<g id="atticHatchBox" style="cursor:pointer">' +
        '<rect data-u4-geom="hatch-clear"' + (FACTS.hatch_w == null || FACTS.hatch_l == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : '') + ' x="' + (hx - hw / 2).toFixed(1) + '" y="' + (hy - hh / 2).toFixed(1) + '" width="' + hw + '" height="' + hh + '" rx="2.5" fill="#e3eef2" stroke="#1f5f7a" stroke-width="2.3"/>' +
        '<line x1="' + (hx - hw / 2).toFixed(1) + '" y1="' + hy + '" x2="' + (hx - hw / 2 - 12).toFixed(1) + '" y2="' + hy + '" stroke="#1f5f7a" stroke-width="1.4"/>' +
        '<rect x="2" y="' + (hy - 17).toFixed(1) + '" width="106" height="34" rx="4" fill="#1f5f7a"/>' +
        '<text x="55" y="' + (hy - 3).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#ffffff">' + L('' + FS("hatch") + ' Hatch', 'Escotilla ' + FS("hatch") + '', 'Люк ' + FS("hatch") + '') + "</text>" +
        '<text x="55" y="' + (hy + 10).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="700" fill="#d8eff8">' + L("Outside Door 4", "Afuera Puerta 4", "У входной двери 4") + "</text>" +
      "</g>" +

      '<g id="atticPlatformDrag" class="u4-drag-move" tabindex="0" role="application" aria-label="' + esc(L("Drag " + FX("platform") + " wood service platform and furnace footprint", "Arrastrar plataforma de servicio de " + FX("platform") + " y huella del calefactor", "Перетащить сервисную площадку " + FX("platform") + " и контур печи")) + '" transform="translate(0, 0)">' +
        '<rect data-u4-geom="platform"' + (FACTS.platform == null ? ' data-u4-unresolved="1" stroke-dasharray="4 2"' : '') + ' x="' + (fx - pS / 2).toFixed(1) + '" y="' + (fy - fH / 2 - pS).toFixed(1) + '" width="' + pS + '" height="' + pS + '" rx="3" fill="#e4f0e6" stroke="#2f6b3f" stroke-width="2.1"/>' +
        '<rect x="' + (fx + pS / 2 + 5).toFixed(1) + '" y="' + (fy - fH / 2 - pS / 2 - 10.5).toFixed(1) + '" width="116" height="22" rx="4" fill="#e4f0e6" stroke="#2f6b3f" stroke-width="1.2"/>' +
        '<text x="' + (fx + pS / 2 + 63).toFixed(1) + '" y="' + (fy - fH / 2 - pS / 2 + 3).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#1f512c" pointer-events="none">' + L('' + FS("platform") + ' Platform', 'Plataforma ' + FS("platform") + '', 'Площадка ' + FS("platform") + '') + "</text>" +
        '<rect class="u4-drag-grip" x="' + (fx - fW / 2).toFixed(1) + '" y="' + (fy - fH / 2).toFixed(1) + '" width="' + fW + '" height="' + fH + '" rx="3.5" fill="#1d2326" stroke="#ffffff" stroke-width="1.5"/>' +
        '<rect x="' + (fx + fW / 2 + 5).toFixed(1) + '" y="' + (fy - 10.5).toFixed(1) + '" width="140" height="22" rx="4" fill="#1d2326"/>' +
        '<text x="' + (fx + fW / 2 + 75).toFixed(1) + '" y="' + (fy + 3).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#ffffff" pointer-events="none">' + L('Furnace ', 'Calefactor ', 'Печь ') + FS("fur_h") + " × " + FS("fur_d") + "</text>" +
      "</g>" +

      '<rect id="atticWalkPill" x="14" y="306" width="488" height="34" rx="5" fill="' + walkFill + '" stroke="' + walkCol + '" stroke-width="1.1"/>' +
      '<text id="atticWalkPillTxt" x="258" y="320" text-anchor="middle" font-size="8.6" font-weight="800" fill="' + walkCol + '">' +
        (function () { var parts = walkPillText(m).split(" · "); return '<tspan x="258" dy="0">' + esc(parts[0]) + '</tspan>' + (parts.length > 1 ? '<tspan x="258" dy="11">' + esc(parts.slice(1).join(" · ")) + "</tspan>" : ""); })() +
      "</text>" +
    "</svg>";
  }

  function renderFramingSvg() {
    var bd = bayDecision();
    var fp = furnacePass();
    var isFire = state.ceilingType === "fire_rated";
    var isHold = state.ceilingType === "hold";
    var frameStroke = isFire ? "#a8281c" : (isHold ? "#9a5b06" : (bd.state === "fits" && bd.basis === "measured" ? "#2f6b3f" : "#9a5b06"));
    var frameLabel = isFire
      ? L('ORDER LISTED FIRE-RATED DOOR (FULL ' + FP("hatch") + ' CLEAR)', 'PUERTA CORTAFUEGO LISTADA (MANTENER ' + FP("hatch") + ' LIBRES)', 'ЗАКАЗАТЬ СЕРТИФИЦИРОВАННЫЙ ПРОТИВОПОЖАРНЫЙ ЛЮК (' + FP("hatch") + ' В СВЕТУ)')
      : isHold
        ? L("HOLD BEFORE CUTTING: VERIFY FIRE-RATING & JOISTS ON SITE", "CANDADO ACTIVO: VERIFICAR CORTAFUEGO Y VIGAS ANTES DE CORTAR", "СТОП ДО РЕЗКИ: ПРОВЕРИТЬ ОГНЕСТОЙКОСТЬ И ШАГ БАЛОК НА ОБЪЕКТЕ")
        : L("Non-rated ceiling: wood frame allowed · " + kitPair() + " " + kitNoteTxt(bd.kit), "Plafón no cortafuego: se permite marco de madera · " + kitPair() + " " + kitNoteTxt(bd.kit), "Неогнестойкий потолок: деревянная рама допустима · " + kitPair() + " " + kitNoteTxt(bd.kit));
    var furCol = fp.state === "pass" ? "#2f6b3f" : (fp.state === "fail" ? "#a8281c" : "#9a5b06");
    var furHead = fp.state === "pass" ? L("FURNACE PASSES END-FIRST ✓", "CALEFACTOR SUBE DE PUNTA ✓", "ПЕЧЬ ПРОХОДИТ ТОРЦОМ ✓")
      : fp.state === "fail" ? L("FURNACE DOES NOT PASS END-FIRST ✗", "EL CALEFACTOR NO PASA DE PUNTA ✗", "ПЕЧЬ НЕ ПРОХОДИТ ТОРЦОМ ✗")
      : L("FURNACE PASS: UNRESOLVED", "PASO DEL CALEFACTOR: SIN RESOLVER", "ПРОХОД ПЕЧИ: НЕ ОПРЕДЕЛЁН");
    var mW = '<tspan data-u4-fact="fur_margin_w"' + (fp.mw == null ? ' data-u4-unresolved="1"' : "") + ">" + esc(marginTxt(fp.mw)) + "</tspan>";
    /* Proportional plan view: kit, clear opening and furnace drawn from the data at one common scale (length
       left-right, width top-bottom). An unknown size is drawn dashed at its nominal value and marked unresolved. */
    var NOM = { hatch_w: 24, hatch_l: 36, kit_w: 27.5, kit_l: 39.5, fur_w: 14.19, fur_d: 29 };
    function dim(id) { return FACTS[id] != null ? FACTS[id] : NOM[id]; }
    var gs = Math.min(340 / Math.max(dim("kit_l"), dim("hatch_l"), dim("fur_d")), 136 / Math.max(dim("kit_w"), dim("hatch_w"), dim("fur_w"), FACTS.joist_b || 0));
    var gcx = 240, gcy = 126;
    function frameRect(geom, l, w, unresolved, attrs) {
      var W = dim(l) * gs, H = dim(w) * gs;
      return '<rect data-u4-geom="' + geom + '"' + (unresolved ? ' data-u4-unresolved="1"' : "") + ' x="' + (gcx - W / 2).toFixed(2) + '" y="' + (gcy - H / 2).toFixed(2) + '" width="' + W.toFixed(2) + '" height="' + H.toFixed(2) + '" ' + attrs + (unresolved && attrs.indexOf("dasharray") < 0 ? ' stroke-dasharray="4 2"' : "") + "/>";
    }
    var kitTop = gcy - dim("kit_w") * gs / 2;
    var joists = FACTS.joist_b != null
      ? ['<line x1="30" y1="' + (gcy - FACTS.joist_b * gs / 2).toFixed(2) + '" x2="450" y2="' + (gcy - FACTS.joist_b * gs / 2).toFixed(2) + '" stroke="#d9a86c" stroke-width="4" stroke-dasharray="10 4" opacity="0.55"/>',
         '<line x1="30" y1="' + (gcy + FACTS.joist_b * gs / 2).toFixed(2) + '" x2="450" y2="' + (gcy + FACTS.joist_b * gs / 2).toFixed(2) + '" stroke="#d9a86c" stroke-width="4" stroke-dasharray="10 4" opacity="0.55"/>'].join("")
      : "";   /* joist positions are not drawn until bay B is measured */
    var mL = '<tspan data-u4-fact="fur_margin_l"' + (fp.ml == null ? ' data-u4-unresolved="1"' : "") + ">" + esc(marginTxt(fp.ml)) + "</tspan>";

    return '<svg viewBox="0 0 480 264" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(L("Diagram of " + FX("hatch", " by ") + " inch" + " finished clear opening outside Door 4 and end-first furnace pass", "Diagrama de abertura libre de " + FX("hatch", " por ") + " pulgadas afuera de Puerta 4 y paso del calefactor de punta", "Схема чистового проёма " + FX("hatch", " на ") + " дюймов снаружи двери 4 и прохода печи торцом")) + '">' +
      '<text x="14" y="18" font-size="8.2" font-weight="800" fill="#1f5f7a">' +
        L('OUTSIDE FRONT DOOR 4 · FULL ' + FS("hatch") + ' FINISHED CLEAR OPENING', 'ABERTURA AFUERA DE PUERTA 4 · ' + FS("hatch") + ' LIBRES TERMINADAS (NO REDUCIR)', 'ПЛОЩАДКА У ДВЕРИ 4 · ПОЛНЫЙ ЧИСТОВОЙ ПРОСВЕТ ' + FS("hatch") + ' (НЕ ЗАУЖАТЬ)') + "</text>" +
      '<rect x="30" y="32" width="420" height="184" rx="6" fill="#fbfcfb" stroke="#c5ccc9" stroke-width="1.3"/>' +
      joists +
      '<text x="40" y="32" font-size="7.1" font-weight="700" fill="#5d686d">' + L("← Stairs & Window (West)", "← Escaleras y Ventana (Oeste)", "← Лестница и окно (Запад)") + "</text>" +
      '<text x="440" y="32" text-anchor="end" font-size="7.1" font-weight="800" fill="#1f5f7a">' + L("Front Door 4 →", "Puerta Principal 4 →", "Входная дверь 4 →") + "</text>" +
      frameRect("frame-kit", "kit_l", "kit_w", FACTS.kit_w == null || FACTS.kit_l == null, 'fill="#f7ecd9" fill-opacity="0.48" stroke="' + frameStroke + '" stroke-width="2" stroke-dasharray="6 4"') +
      (function () {
        var cut = frameLabel.indexOf(" · ");
        var l1 = cut > 0 ? frameLabel.slice(0, cut) : frameLabel, l2 = cut > 0 ? frameLabel.slice(cut + 3) : "";
        return '<text x="240" y="' + (kitTop - (l2 ? 13 : 3)).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="800" fill="' + frameStroke + '">' + derivedSpan("kit_state", bd.kit, l1, true) + "</text>" +
          (l2 ? '<text x="240" y="' + (kitTop - 3).toFixed(1) + '" text-anchor="middle" font-size="6.4" font-weight="700" fill="' + frameStroke + '">' + esc(l2) + "</text>" : "");
      })() +
      frameRect("frame-opening", "hatch_l", "hatch_w", FACTS.hatch_w == null || FACTS.hatch_l == null, 'fill="#e3eef2" stroke="#1f5f7a" stroke-width="2.3"') +
      frameRect("frame-furnace", "fur_d", "fur_w", FACTS.fur_w == null || FACTS.fur_d == null, 'rx="4" fill="' + (fp.state === "pass" ? "#e4f0e6" : "#fdf3e1") + '" stroke="' + furCol + '" stroke-width="2"') +
      '<text x="240" y="116" text-anchor="middle" font-size="8.4" font-weight="800" fill="' + furCol + '">' + derivedSpan("furnace_pass", fp.state, furHead, true) + "</text>" +
      '<text x="240" y="221" text-anchor="middle" font-size="6.4" font-weight="700" fill="#1d2326">' + L(FS("fur_w") + ' × ' + FS("fur_d") + ' profile inside ' + FS("hatch") + ' clear', 'Perfil ' + FS("fur_w") + ' × ' + FS("fur_d") + ' dentro de ' + FS("hatch") + ' libres', 'Профиль ' + FS("fur_w") + ' × ' + FS("fur_d") + ' внутри ' + FS("hatch") + ' в свету') + "</text>" +
      '<text x="240" y="233" text-anchor="middle" font-size="7.0" font-weight="700" fill="' + furCol + '">' + L("Clear margin: " + mW + " (width) & " + mL + " (length)", "Holgura: " + mW + " (ancho) y " + mL + " (largo)", "Запас: " + mW + " (ширина) и " + mL + " (длина)") + "</text>" +
      '<text x="240" y="208" text-anchor="middle" font-size="7.4" font-weight="800" fill="#1f5f7a">' + L('' + FS("hatch") + ' IS FINISHED CLEAR · MOUNT LATCHES OUTSIDE OPENING', '' + FS("hatch") + ' ES MEDIDA LIBRE TERMINADA · BROCHES FUERA DEL CLARO', '' + FS("hatch") + ' — ЧИСТОВОЙ ПРОСВЕТ · ЗАЩЁЛКИ СТАВИТЬ СНАРУЖИ') + "</text>" +
      '<text x="240" y="252" text-anchor="middle" font-size="7.5" font-weight="800" fill="' + (bd.state === "header" ? "#a8281c" : (bd.state === "fits" && bd.basis === "measured" ? "#2f6b3f" : "#9a5b06")) + '">' +
        derivedSpan("bay_decision", bd.state, bayTxt(bd), true) +
      "</text>" +
    "</svg>";
  }

  function renderAirSealSvg() {
    return '<svg viewBox="0 0 470 204" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(L("Cross-section of uninsulated 3/4 plywood lid, closed-cell foam dust gasket and latches outside clear opening", "Corte de tapa de triplay de 3/4 sin aislante, empaque guardapolvo de espuma y broches fuera del claro", "Разрез неутеплённой фанерной крышки 3/4 дюйма с пылезащитным уплотнителем и защёлками снаружи проёма")) + '">' +
      '<text x="235" y="17" text-anchor="middle" font-size="7.9" font-weight="800" fill="#1f5f7a">' +
        L(
          'UNCONDITIONED LANDING HATCH: SNUG 3/4" PLYWOOD LID + FOAM GASKET (NO BATTS OR DAM)',
          'CORTE DE ESCOTILLA (DESCANSO NO ACONDICIONADO): TAPA 3/4" + EMPAQUE (SIN FIBRA NI DIQUE)',
          'ЛЮК НАД НЕОТАПЛИВАЕМОЙ ПЛОЩАДКОЙ: КРЫШКА 3/4" + УПЛОТНИТЕЛЬ (БЕЗ УТЕПЛИТЕЛЯ И БОРТИКА)'
        ) + "</text>" +
      '<rect x="8" y="54" width="454" height="44" rx="5" fill="#f4f5f3" stroke="#98a4a8" stroke-width="1.1" stroke-dasharray="4 3"/>' +
      '<text x="235" y="74" text-anchor="middle" font-size="7.6" font-weight="800" fill="#1f5f7a">' +
        L(
          "Attic above unconditioned common stair landing outside Front Door 4",
          "Ático sobre descanso común no acondicionado afuera de Puerta Principal 4",
          "Чердак над неотапливаемой общей лестничной площадкой у двери 4"
        ) + "</text>" +
      '<text x="235" y="88" text-anchor="middle" font-size="6.9" font-weight="700" fill="#5d686d">' +
        L(
          "Zero lid insulation · Zero wire loops/screw eyes · Zero perimeter dam (2025 CA Energy Code §160.1(a))",
          "Cero aislante en tapa · Cero alambres/armellas · Cero dique perimetral (Código Energía CA §160.1(a))",
          "Ноль утеплителя на крышке · Ноль проволоки/проушин · Ноль бортика (Энергокодекс CA 2025 §160.1(a))"
        ) + "</text>" +
      '<rect x="114" y="106" width="13" height="46" fill="#d9a86c" stroke="#7c4d12" stroke-width="1.4"/>' +
      '<rect x="343" y="106" width="13" height="46" fill="#d9a86c" stroke="#7c4d12" stroke-width="1.4"/>' +
      '<rect x="132" y="116" width="206" height="18" rx="2" fill="#e3eef2" stroke="#1f5f7a" stroke-width="1.9"/>' +
      '<text x="235" y="162" text-anchor="middle" font-size="7.3" font-weight="800" fill="#1f5f7a">' +
        L(
          'Snug 3/4" plywood lid (leave removable seam UNCAULKED · test twice)',
          'Tapa triplay 3/4" ajustada (dejar junta SIN sellador · probar 2 veces)',
          'Плотная фанерная крышка 3/4" (съёмный стык НЕ ГЕРМЕТИЗИРОВАТЬ · открыть 2 раза)'
        ) + "</text>" +
      '<rect x="127" y="134" width="22" height="10" fill="#2f6b3f"/>' +
      '<rect x="321" y="134" width="22" height="10" fill="#2f6b3f"/>' +
      '<rect x="94" y="140" width="18" height="9" rx="2" fill="#1d2326"/>' +
      '<rect x="358" y="140" width="18" height="9" rx="2" fill="#1d2326"/>' +
      '<line x1="24" y1="152" x2="127" y2="152" stroke="#1d2326" stroke-width="2.3"/>' +
      '<line x1="343" y1="152" x2="446" y2="152" stroke="#1d2326" stroke-width="2.3"/>' +
      '<text x="235" y="176" text-anchor="middle" font-size="7.4" font-weight="800" fill="#2f6b3f">' +
        L(
          '1/2"×1/8" closed-cell foam dust gasket on 1×2 strips · 4 latches outside ' + FS("hatch") + ' clear',
          'Empaque espuma cerrada 1/2"×1/8" sobre tiras 1×2 · 4 broches fuera del claro ' + FS("hatch") + '',
          'Пеноуплотнитель 1/2"×1/8" на брусках 1×2 · 4 защёлки снаружи просвета ' + FS("hatch") + ''
        ) + "</text>" +
      '<text x="235" y="193" text-anchor="middle" font-size="7.0" font-weight="600" fill="#5d686d">' +
        L(
          factInput.fireGate === "non_rated" ? "Landing ceiling recorded unrated (1906): wood frame, keep the full " + FS("hatch") + " clear" : "If landing ceiling is fire-rated: use listed fire-rated access door preserving full " + FS("hatch") + " clear",
          factInput.fireGate === "non_rated" ? "Plafón del descanso registrado sin clasificación (1906): marco de madera, conservar " + FS("hatch") + " libres" : "Si el descanso requiere plafón cortafuego: instalar puerta cortafuego listada con " + FS("hatch") + " libres reales",
          factInput.fireGate === "non_rated" ? "Потолок площадки без класса (1906): деревянная рама, сохранить просвет " + FS("hatch") : "Если потолок площадки противопожарный: ставить сертифицированный люк с полным просветом " + FS("hatch") + ""
        ) + "</text>" +
    "</svg>";
  }

  function wirePlatformDrag() {
    var svg = document.getElementById("atticWalkwaySvg");
    var handle = document.getElementById("atticPlatformDrag");
    var hatchBox = document.getElementById("atticHatchBox");
    if (hatchBox) {
      hatchBox.addEventListener("click", function () {
        state.step = "framing";
        syncUrl();
        render();
        window.scrollTo(0, 0);
      });
    }
    if (!svg || !handle) return;
    var initX = state.furnacePos.x;
    var initY = state.furnacePos.y;

    function updateInPlace(nxIn, nyIn) {
      var nx = Math.max(162, Math.min(410, Math.round(nxIn)));
      var ny = Math.max(140, Math.min(274, Math.round(nyIn)));
      state.furnacePos.x = nx;
      state.furnacePos.y = ny;
      state.preset = "custom";
      var dxPx = +(px(nx) - px(initX)).toFixed(1);
      var dyPx = +(py(ny) - py(initY)).toFixed(1);
      handle.setAttribute("transform", "translate(" + dxPx + ", " + dyPx + ")");

      var m = computeWalkway(state.furnacePos);
      var walkCol = walkColors(m)[0];
      var walkFill = walkColors(m)[1];
      var halo = document.getElementById("atticWalkHalo");
      var band = document.getElementById("atticWalkBand");
      var cntr = document.getElementById("atticWalkCenter");
      if (halo) { halo.setAttribute("d", m.d); halo.setAttribute("stroke", walkCol); }
      if (band) band.setAttribute("d", m.d);
      if (cntr) { cntr.setAttribute("d", m.d); cntr.setAttribute("stroke", walkCol); }

      var pill = document.getElementById("atticWalkPill");
      var ptxt = document.getElementById("atticWalkPillTxt");
      if (pill) { pill.setAttribute("fill", walkFill); pill.setAttribute("stroke", walkCol); }
      if (ptxt) {
        ptxt.setAttribute("fill", walkCol);
        var parts = walkPillText(m).split(" · ");
        ptxt.innerHTML = '<tspan x="258" dy="0">' + esc(parts[0]) + "</tspan>" + (parts.length > 1 ? '<tspan x="258" dy="11">' + esc(parts.slice(1).join(" · ")) + "</tspan>" : "");
      }

      var kpiLen = document.getElementById("atticKpiLen");
      if (kpiLen) {
        kpiLen.className = "u4h-kpi-val " + walkColors(m)[2];
        kpiLen.innerHTML = derivedSpan("walkway_limit", m.walkState, m.lenTxt + L(" / 20 ft", " / 20 pies", " / 20 фут."), false, m.walkFt);
      }
      var kpiSht = document.getElementById("atticKpiSheets");
      if (kpiSht) kpiSht.textContent = (m.walkKnown ? m.totalSheets : "≈" + m.totalSheets) + L(" sheets 4×8 total", " hojas 4×8 total", " лист. 4×8 всего");
    }

    handle.addEventListener("pointerdown", function (ev) {
      if (ev.button !== undefined && ev.button !== 0 && ev.pointerType === "mouse") return;
      ev.preventDefault();
      var pid = ev.pointerId;
      state.dragActive = true;
      handle.classList.add("is-dragging");
      try { handle.setPointerCapture(pid); } catch (_) {}
      var blockScroll = function (tev) { if (tev.cancelable) tev.preventDefault(); };
      window.addEventListener("touchmove", blockScroll, { passive: false });

      function onMove(e) {
        if (!state.dragActive || e.pointerId !== pid) return;
        var rect = svg.getBoundingClientRect();
        var svgX = ((e.clientX - rect.left) / (rect.width || 516)) * 516;
        var svgY = ((e.clientY - rect.top) / (rect.height || 344)) * 344;
        updateInPlace((svgX - OX) / SC, (svgY - OY) / SC);
      }
      function finish(e) {
        if (e && e.pointerId !== pid) return;
        state.dragActive = false;
        handle.classList.remove("is-dragging");
        document.removeEventListener("pointermove", onMove);
        document.removeEventListener("pointerup", finish);
        document.removeEventListener("pointercancel", finish);
        window.removeEventListener("touchmove", blockScroll);
        try { if (handle.hasPointerCapture && handle.hasPointerCapture(pid)) handle.releasePointerCapture(pid); } catch (_) {}
        syncUrl();
        render();
      }
      document.addEventListener("pointermove", onMove);
      document.addEventListener("pointerup", finish);
      document.addEventListener("pointercancel", finish);
    });
  }


  function renderCanonical5SlotSummary(whereTxt, grabTxt, actionsArr, guardTxt, checkTxt, planId) {
    var rows = actionsArr.map(function (a, i) {
      return '<div class="u4h-check-row" style="display:flex;gap:8px;align-items:flex-start;padding:6px 8px;margin-bottom:4px;border:1px solid rgba(100,116,139,0.22);border-radius:6px;">' +
        '<input type="checkbox" data-slot-chk="' + planId + '_' + i + '" style="margin-top:3px;">' +
        '<span>' + esc(a) + '</span></div>';
    }).join("");
    return '<details class="u4h-5slot-summary" style="margin-top:12px;padding:10px 12px;border:1px solid rgba(100,116,139,0.25);border-radius:8px;">' +
      '<summary style="cursor:pointer;font-weight:700;display:flex;justify-content:space-between;align-items:center;">' +
        '<span>' + L("Field Quick-Check Card (Where · Grab · Steps · Guard · Verify)", "Tarjeta Rápida de Campo (Dónde · Equipo · Pasos · Cuidado · Foto)", "Карточка проверки на месте") + '</span>' +
      '</summary>' +
      '<div style="margin-top:8px;display:flex;justify-content:flex-end;">' +
        '<button type="button" id="u4hRefreshBtn" class="u4h-btn" data-u4-refresh="1" onclick="if(window.U4PlanNav&&window.U4PlanNav.loadPlanTruth){window.U4PlanNav.loadPlanTruth(\'' + planId + '\',{liveRefresh:true,query:\'live_refresh=1\'});}event.stopPropagation();" style="padding:3px 8px;font-size:0.76rem;">' + L("↻ Refresh", "↻ Actualizar", "↻ Обновить") + '</button>' +
      '</div>' +
      '<div data-crew-slot="where" style="margin-top:8px;"><strong>' + L('Where & 0" Datum:', 'Dónde y Cero 0":', 'Место и база 0":') + '</strong> ' + esc(whereTxt) + '</div>' +
      '<div data-crew-slot="grab" style="margin-top:6px;"><strong>' + L("Tools & Materials:", "Herramientas y Materiales:", "Инструменты и материалы:") + '</strong> ' + esc(grabTxt) + '</div>' +
      '<div data-crew-slot="actions" style="margin-top:6px;"><strong>' + L("Ordered Steps:", "Pasos en Orden:", "Шаги по порядку:") + '</strong>' + rows + '</div>' +
      '<div data-crew-slot="guard" style="margin-top:6px;color:#b91c1c;"><strong>' + L("Mistake Guard:", "Evitar Errores:", "Защита от ошибок:") + '</strong> ' + esc(guardTxt) + '</div>' +
      '<div data-crew-slot="check" style="margin-top:6px;"><strong>' + L("Check (photo requested):", "Revisión (se pide foto):", "Проверка (фото желательно):") + '</strong> ' + esc(checkTxt) + '</div>' +
    '</details>';
  }

  function render() {
    var host = document.getElementById("u4hBody");
    var holdEl = document.getElementById("u4hHoldStrip");
    if (!host) return;
    var m = computeWalkway(state.furnacePos);
    var idx = STEPS.findIndex(function (s) { return s.id === state.step; });
    if (idx < 0) idx = 0;
    var hvacHref = (window.U4PlanNav && typeof window.U4PlanNav.planUrl === "function")
      ? window.U4PlanNav.planUrl("hvac-layout")
      : "../hvac-layout/index.html";

    if (holdEl) {
      holdEl.className = "u4h-hold-strip";
      var factPanel = document.getElementById("u4PlanFacts");
      if (factPanel) factPanel.innerHTML = factPanelHtml();
      holdEl.innerHTML = '<div class="u4h-hold-lead">' + L(
        '<strong>Before Cutting Ceiling:</strong> Mark <code>' + FV("hatch") + '</code> clear opening outside <strong>Front Door 4</strong> and ' + fireGateLead("en") + ' <a href="' + esc(hvacHref) + '">2. Furnace &amp; Ducts &rarr;</a>',
        '<strong>Antes de Cortar Plafón:</strong> Traza <code>' + FV("hatch") + '</code> libres afuera de <strong>Puerta 4</strong> y ' + fireGateLead("es") + ' <a href="' + esc(hvacHref) + '">2. Calefactor y Ductos &rarr;</a>',
        '<strong>До выреза потолка:</strong> Разметьте <code>' + FV("hatch") + '</code> снаружи у <strong>двери 4</strong> и ' + fireGateLead("ru") + ' <a href="' + esc(hvacHref) + '">2. Печь и воздуховоды &rarr;</a>'
      ) + "</div>";
    }

    var stepPills = '<div class="u4h-steps" role="tablist">' +
      STEPS.map(function (s) {
        var act = s.id === state.step;
        return '<button type="button" class="u4h-step-btn' + (act ? " is-active" : "") + '" data-step="' + s.id + '" role="tab" aria-selected="' + (act ? "true" : "false") + '">' + esc(L(s.en, s.es, s.ru)) + "</button>";
      }).join("") +
      "</div>";

    var titleTxt = L("Attic Hatch, Wood Walkway & Service Platform", "Escotilla del Ático, Pasillo de Madera y Plataforma", "Чердачный люк, деревянные мостки и сервисная площадка");
    var subTxt = L(
      'Outside Front Door 4 (' + FP("hatch") + ' clear) — drag the ' + FP("platform") + ' platform to check the 20 ft walkway limit',
      'Afuera de Puerta Principal 4 (' + FP("hatch") + ' libres) — arrastra la plataforma de ' + FP("platform") + ' para revisar el límite de 20 pies',
      'Снаружи у двери 4 (просвет ' + FP("hatch") + ') — перетащите площадку ' + FP("platform") + ' для проверки лимита мостков 20 футов'
    );
    var inner = "";

    if (state.step === "map") {
      var stCls = walkColors(m)[3];
      var stTxt = !m.walkKnown
        ? L(
            "Walkway route not resolved: " + m.walkUnknown.join(", ") + " to measure on site. The drawn route (" + m.lenTxt + ") is provisional and the 20 ft limit is not checked.",
            "Ruta del pasillo sin resolver: medir en obra " + m.walkUnknown.join(", ") + ". La ruta dibujada (" + m.lenTxt.replace(" ft", " pies") + ") es provisional y no se revisa el límite de 20 pies.",
            "Маршрут мостков не определён: замерить на месте " + m.walkUnknown.join(", ") + ". Нарисованный маршрут (" + m.lenTxt.replace(" ft", " фут.") + ") предварительный, лимит 20 футов не проверен."
          )
        : m.walkPass
        ? L(
            '✓ Within 20 ft limit: Continuous ' + FP("walk_w") + ' wood walkway measures ' + m.walkFt + ' ft at ' + FP("attic_h") + ' flat-roof attic height.',
            '✓ Dentro del límite: Pasillo continuo de madera de ' + FP("walk_w") + ' mide ' + m.walkFt + ' pies (máx. 20 pies con ' + FP("attic_h") + ' de altura en ático).',
            '✓ В пределах нормы 20 футов: сплошные мостки шириной ' + FP("walk_w") + ' составляют ' + m.walkFt + ' фут. при высоте чердака ' + FP("attic_h") + '.'
          )
        : L(
            "✗ Over 20 ft limit (" + m.walkFt + " ft): move the service platform closer toward Southwest Dining.",
            "✗ Excede 20 pies (" + m.walkFt + " pies): acerca la plataforma hacia el Comedor Suroeste.",
            "✗ Превышен лимит 20 футов (" + m.walkFt + " фут.): сдвиньте сервисную площадку ближе к юго-западу столовой."
          );

      inner =
        '<div class="u4h-kpi-grid">' +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L("Finished Clear Opening", "Claro Libre Permanente", "Чистовой просвет люка") + "</div>" +
            '<div class="u4h-kpi-val is-info">' + FV("hatch") + '</div>' +
            '<div class="u4h-kpi-sub">' + L("Unconditioned Door 4 landing", "Descanso afuera Puerta 4 (sin fibra)", "Неотапл. площадка двери 4 (без утепл.)") + "</div>" +
          "</div>" +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L('' + FV("walk_w") + ' Wood Walkway', 'Pasillo Madera ' + FV("walk_w") + '', 'Деревянные мостки ' + FV("walk_w") + '') + "</div>" +
            '<div id="atticKpiLen" class="u4h-kpi-val ' + walkColors(m)[2] + '">' + derivedSpan("walkway_limit", m.walkState, m.lenTxt + L(" / 20 ft", " / 20 pies", " / 20 фут."), false, m.walkFt) + "</div>" +
            '<div class="u4h-kpi-sub">' + L('30" clear height above walkway', '30" libres de altura sobre pasillo', 'Мин. 30" в свету над мостками') + "</div>" +
          "</div>" +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L('23/32" OSB or 3/4" Plywood', 'OSB 23/32" o Triplay 3/4"', 'Плита OSB 23/32" или фанера 3/4"') + "</div>" +
            '<div id="atticKpiSheets" class="u4h-kpi-val ' + (m.walkKnown ? "is-ok" : "is-warn") + '">' + (m.walkKnown ? m.totalSheets : "≈" + m.totalSheets) + L(" sheets 4×8 total", " hojas 4×8 total", " лист. 4×8 всего") + "</div>" +
            '<div class="u4h-kpi-sub">' + m.sheetsTxt + L(" walkway + 1 platform/lid", " pasillo + 1 plataforma/tapa", " мостки + 1 площадка/крышка") + "</div>" +
          "</div>" +
        "</div>" +
        renderMapLegend() +
        '<div class="u4h-svg-wrap">' + renderCarpentryMapSvg(m) + "</div>" +
        '<div class="u4h-svg-hint">' + L('Tip: Drag the ' + FV("platform") + ' platform on the map, or tap the ' + FV("hatch") + ' hatch to inspect ceiling framing.', 'Consejo: Arrastra la plataforma ' + FV("platform") + ' en el plano, o toca la escotilla ' + FV("hatch") + ' para ver el marco y vigas.', 'Подсказка: перетащите площадку ' + FV("platform") + ' по карте или нажмите на люк ' + FV("hatch") + ', чтобы открыть схему обвязки балок.') + "</div>" +
        '<div class="u4h-status ' + stCls + '">' + derivedSpan("walkway_limit", m.walkState, stTxt, false, m.walkFt) + "</div>" +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L('' + FV("platform") + ' Platform spot:', 'Posición de plataforma ' + FV("platform") + ':', 'Точка площадки ' + FV("platform") + ':') + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.preset === "sw_dining" ? " is-active" : "") + '" data-preset="sw_dining">' + L("Southwest Dining · 15.8 ft (Recommended)", "Comedor SO · 15.8 pies (Recomendado)", "ЮЗ столовая · 15.8 фут. (реком.)") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.preset === "nw_dining" ? " is-active" : "") + '" data-preset="nw_dining">' + L("Northwest Dining · 10.6 ft", "Comedor NO · 10.6 pies", "СЗ столовая · 10.6 фут.") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.preset === "east_living" ? " is-active" : "") + '" data-preset="east_living">' + L("East Living · >20 ft (Over limit)", "Sala Este · >20 pies (Excede)", "Восток гостиной · >20 фут. (превышение)") + "</button>" +
            "</div>" +
          "</div>" +
        "</div>" +
        renderEquipDrawer(m);

    } else if (state.step === "framing") {
      titleTxt = L('Door 4 Landing Framing & ' + FP("hatch") + ' Clear Opening', 'Marco en Descanso de Puerta 4 y Claro Libre de ' + FP("hatch") + '', 'Обвязка проёма у двери 4 и чистовой просвет ' + FP("hatch") + '');
      subTxt = L(
        '' + FP("hatch") + ' is finished clear (not rough cut) — ' + (factInput.fireGate === "non_rated" ? "unrated ceiling; verify joist bay B before cutting" : "verify ceiling fire-rating and joist bay before cutting"),
        '' + FP("hatch") + ' es paso libre terminado (no corte rústico) — ' + (factInput.fireGate === "non_rated" ? "plafón sin clasificación; verificar claro B antes de cortar" : "verificar cortafuego y vigas antes de cortar"),
        '' + FP("hatch") + ' — чистовой размер в свету (не черновой вырез); ' + (factInput.fireGate === "non_rated" ? "потолок без класса; до резки проверить просвет балок B" : "до резки проверить огнестойкость и шаг балок")
      );

      var bdF = bayDecision();
      var fCls = (state.ceilingType === "non_rated" && bdF.state === "fits" && bdF.basis === "measured") ? "is-pass" : "is-warn";
      var fTxt = state.ceilingType === "fire_rated"
        ? L(
            'Fire-rated ceiling: order a listed fire door keeping a full ' + FP("hatch") + ' clear opening (do not build wood kit).',
            'Plafón cortafuego: pedir puerta listada que conserve las ' + FP("hatch") + ' libres reales (no armar marco de madera).',
            'Противопожарный потолок: заказать сертифицированный люк с чистовым просветом ' + FP("hatch") + ' (без деревянного короба).'
          )
        : state.ceilingType === "hold"
          ? L(
              'Active hold: mark out outside Front Door 4 and confirm ceiling fire-rating and joist bay before cutting (a photo of the mark-out is requested, not required).',
              'Candado activo: trazar afuera de Puerta 4 y confirmar cortafuego y vigas antes de cortar (se pide una foto del trazo; no es obligatoria).',
              'Пауза: разметить снаружи у двери 4 и подтвердить огнестойкость и шаг балок до резки (фото разметки желательно, но не обязательно).'
            )
          : bdF.state === "unresolved"
            ? (bdF.kit !== "reconciled"
                ? L("The proposed kit " + kitPair() + ": " + kitNoteTxt(bdF.kit) + ". The clear opening is " + FP("hatch") + ".", "Marco propuesto " + kitPair() + ": " + kitNoteTxt(bdF.kit) + ". El claro libre es " + FP("hatch") + ".", "Предлагаемая рама " + kitPair() + ": " + kitNoteTxt(bdF.kit) + ". Просвет " + FP("hatch") + ".")
                : L("Non-rated ceiling — measure joist bay B on site before cutting.", "Plafón no cortafuego — medir el claro entre vigas B en obra antes de cortar.", "Неогнестойкий потолок — замерьте просвет балок B на месте перед вырезом."))
            : (bdF.basis === "what-if" ? L("What-if, not measured: ", "Supuesto, no medido: ", "Допущение, не замер: ") : "") +
              (bdF.state === "fits"
                ? L("joist bay B " + fmtIn(bdF.bay) + ": the " + kitPair() + " kit fits directly with a full " + FP("hatch") + " clear opening.", "claro B " + fmtIn(bdF.bay) + ": el marco " + kitPair() + " calza directo dejando " + FP("hatch") + " libres.", "просвет B " + fmtIn(bdF.bay) + ": рама " + kitPair() + " встаёт напрямую с полным просветом " + FP("hatch") + ".")
                : bdF.state === "backing"
                  ? L("joist bay B " + fmtIn(bdF.bay) + " is wider than the " + fmtIn(FACTS.kit_w) + " kit: add solid side backing; the opening stays " + FP("hatch") + " clear.", "claro B " + fmtIn(bdF.bay) + " es mayor que el marco de " + fmtIn(FACTS.kit_w) + ": agregar respaldo lateral sólido; el claro sigue en " + FP("hatch") + ".", "просвет B " + fmtIn(bdF.bay) + " шире рамы " + fmtIn(FACTS.kit_w) + ": добавить боковые вкладыши; проём остаётся " + FP("hatch") + ".")
                  : L("joist bay B " + fmtIn(bdF.bay) + " is narrower than the " + fmtIn(FACTS.kit_w) + " kit: structural header plan or another spot, so the opening stays " + FP("hatch") + " clear.", "claro B " + fmtIn(bdF.bay) + " es menor que el marco de " + fmtIn(FACTS.kit_w) + ": plan de cabezal estructural u otro lugar, para mantener " + FP("hatch") + " libres.", "просвет B " + fmtIn(bdF.bay) + " уже рамы " + fmtIn(FACTS.kit_w) + ": несущая перемычка или другое место, чтобы проём остался " + FP("hatch") + "."));

      inner =
        '<div class="u4h-svg-wrap">' + renderFramingSvg() + "</div>" +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("Ceiling fire-rating gate:", "Estado cortafuego del plafón:", "Проверка огнестойкости потолка:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.ceilingType === "hold" ? " is-active" : "") + '" data-ceil="hold">' + L("Unverified Hold (Do not cut)", "Pendiente verificar (Candado)", "Не проверено (Стоп резка)") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.ceilingType === "non_rated" ? " is-active" : "") + '" data-ceil="non_rated">' + L("Non-Rated Confirmed", "No cortafuego confirmado", "Неогнестойкий подтверждён") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.ceilingType === "fire_rated" ? " is-active" : "") + '" data-ceil="fire_rated">' + L("Fire-Rated (Listed door)", "Cortafuego (Puerta listada)", "Противопожарный (серт. люк)") + "</button>" +
            "</div>" +
          "</div>" +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + (FACTS.joist_b != null
              ? L("Joist bay B (measured, plan data): ", "Claro B (medido, datos del plano): ", "Просвет B (замер, данные плана): ") + esc(fmtIn(FACTS.joist_b)) + L(" · what-if below is ignored", " · el supuesto de abajo no se usa", " · допущение ниже не используется")
              : L("Joist bay B what-if (not measured):", "Supuesto del claro B (no medido):", "Допущение просвета B (не замер):")) + "</span>" +
            '<div class="u4h-pill-group">' +
              [
                ["unknown", L("Measure on site", "Por medir", "Замерить на месте")],
                ["14.5", L('14-1/2" (16" OC)', '14-1/2" (16" eje)', '14-1/2" (шаг 16")')],
                ["22.5", L('22-1/2" (24" OC)', '22-1/2" (24" eje)', '22-1/2" (шаг 24")')],
                [String(FACTS.kit_w), fmtIn(FACTS.kit_w) + L(" (= kit)", " (= marco)", " (= рама)")],
                [String((FACTS.kit_w || 27.5) + 2.5), "> " + fmtIn(FACTS.kit_w)]
              ].map(function (opt) {
                return '<button type="button" class="u4h-pill' + (state.joistBay === opt[0] ? " is-active" : "") + '" data-bay="' + opt[0] + '">' + opt[1] + "</button>";
              }).join("") +
            "</div>" +
          "</div>" +
        "</div>" +
        '<div class="u4h-status ' + fCls + '">' + esc(fTxt) + "</div>" +
        '<div class="u4h-photo-card is-contain">' +
          '<img src="./assets/attic-hatch-candidate.jpg" alt="' + esc(L("Upright site photo of common landing outside Front Door 4 showing ceiling, fixture, and original 103-inch picture rail", "Foto real del descanso común afuera de Puerta Principal 4 mostrando plafón, lámpara y riel original a 103 pulgadas", "Вертикальное фото площадки снаружи двери 4: потолок, светильник и оригинальный молдинг на высоте 103 дюйма")) + '">' +
          '<div class="u4h-photo-cap"><strong>' + L("Site Photo — Common Landing Outside Front Door 4:", "Foto del sitio — Descanso afuera de Puerta 4:", "Фото объекта — Площадка снаружи входной двери 4:") + "</strong> " +
            L(
              'Keep the landing light fixture, original 103" high picture rail, and Door 4 / stairwell window casings intact and separate from hatch trim.',
              'Conservar la lámpara, el riel original de cuadros a 103" y los contramarcos de Puerta 4 y ventana completamente separados del marco de la escotilla.',
              'Сохранить светильник площадки, оригинальный верхний молдинг 103" и наличники двери 4 и лестничного окна нетронутыми и отдельно от обрамления люка.'
            ) +
          "</div>" +
        "</div>";

    } else if (state.step === "seal") {
      titleTxt = L('Uninsulated 3/4" Lid, Foam Gasket & Crew Lumber List', 'Tapa de 3/4" Sin Aislante, Empaque y Lista de Madera', 'Неутеплённая крышка 3/4", уплотнитель и ведомость досок');
      subTxt = L(
        "Unconditioned common landing outside Door 4 — zero lid insulation or perimeter dam; dust-sealed lid, walkway decking, LED light & GFCI",
        "Descanso común no acondicionado afuera de Puerta 4 — sin aislante ni dique; tapa con empaque, madera de pasillo, luz LED y GFCI",
        "Неотапливаемая общая площадка у двери 4 — без утеплителя и бортика на крышке; пылезащитный контур, настил мостков, свет LED и розетка GFCI"
      );

      inner =
        '<div class="u4h-svg-wrap">' + renderAirSealSvg() + "</div>" +
        '<div class="u4h-two-col">' +
          '<div class="u4h-info-box" style="margin:0">' +
            '<div class="u4h-info-title">' + L('Uninsulated 3/4" Lid & Gasket Rules', 'Tapa de 3/4" y Empaque Guardapolvo', 'Правила сборки неутеплённой крышки 3/4" и уплотнителя') + "</div>" +
            '<ul class="u4h-info-list">' +
              "<li>" + L("Unconditioned common landing outside Door 4: NO lid insulation, wire loops, screw eyes, or perimeter dam.", "Descanso común no acondicionado afuera de Puerta 4: NO instalar aislante en tapa, alambres, armellas ni dique perimetral.", "Площадка снаружи двери 4 не отапливается: НЕ крепить к крышке минвату, проволоку, проушины и не ставить бортик утеплителя.") + "</li>" +
              "<li>" + L('Caulk fixed outer frame perimeter using 3/8" backer rod and paintable sealant.', 'Sellar el marco fijo exterior con cordón de respaldo de 3/8" y sellador pintable.', 'Загерметизировать неподвижную внешнюю раму уплотнительным шнуром 3/8" и окрашиваемым герметиком.') + "</li>" +
              "<li>" + L('Continuous 1/2" × 1/8" closed-cell foam gasket on clean 1×2 ledger strips + leave removable 3/4" lid seam UNCAULKED (test-open twice).', 'Empaque continuo de espuma cerrada de 1/2" × 1/8" sobre tiras limpias de 1×2 + dejar junta de tapa SIN sellador (probar abrir 2 veces).', 'Наклеить сплошной пеноуплотнитель 1/2" × 1/8" на бруски 1×2 + оставить съёмный стык крышки 3/4" БЕЗ герметика (дважды проверить открывание).') + "</li>" +
              "<li>" + L('Mount 4 compression latches outside the ' + FV("hatch") + ' clear opening' + (factInput.fireGate === "non_rated" ? '.' : ' (or listed ' + FV("hatch") + ' clear fire door if ceiling is fire-rated).'), 'Montar 4 broches de compresión fuera del claro de ' + FV("hatch") + (factInput.fireGate === "non_rated" ? '.' : ' (o puerta cortafuego listada de ' + FV("hatch") + ' libres si aplica).'), 'Установить 4 прижимные защёлки снаружи чистового проёма ' + FV("hatch") + (factInput.fireGate === "non_rated" ? '.' : ' (или сертифицированный противопожарный люк ' + FV("hatch") + ' в свету).')) + "</li>" +
            "</ul>" +
          "</div>" +
          '<div class="u4h-info-box" style="margin:0">' +
            '<div class="u4h-info-title">' + L("Walkway Lumber & Attic Electrical", "Madera y Eléctrico en Ático", "Пиломатериалы мостков и электрика чердака") + "</div>" +
            '<ul class="u4h-info-list">' +
              "<li>" + m.sheetsTxt + L(' sheets 4×8 of 23/32" OSB or 3/4" structural plywood for the ' + FV("walk_w") + ' walkway (' + m.lenTxt + '; never 3/8").', ' hojas 4×8 de OSB 23/32" o triplay estructural 3/4" para el pasillo de ' + FV("walk_w") + ' (' + m.lenTxt.replace(" ft", " pies") + '; nunca usar 3/8").', ' лист. 4×8 плиты OSB 23/32" или конструкционной фанеры 3/4" для мостков ' + FV("walk_w") + ' (' + m.lenTxt.replace(" ft", " фут.") + '; фанеру 3/8" не брать).') + "</li>" +
              "<li>" + L('1 additional 4×8 sheet for the level ' + FV("platform") + ' North service platform and removable hatch lid.', '1 hoja 4×8 adicional para la plataforma nivelada de ' + FV("platform") + ' (lado Norte) y la tapa removible.', '1 дополнительный лист 4×8 для ровной сервисной площадки ' + FV("platform") + ' с севера и съёмной крышки люка.') + "</li>" +
              "<li>" + L("Circuit #16 attic service: switched enclosed LED light at hatch + 120V GFCI outlet within 25 ft using Wago 221 levers.", "Circuito #16 en ático: lámpara LED cerrada con apagador en escotilla + contacto GFCI 120V a máx. 25 pies con Wago 221.", "Линия #16 чердака: закрытый светильник LED у люка + розетка GFCI 120В до 25 футов на клеммах Wago 221.") + "</li>" +
              "<li>" + L("Untreated 1×2 wood furring cable guard strips within 6 ft of hatch or closet opening (at least cable height, zero roof screws, measure runs on site).", "Tiras de madera 1×2 sin tratar como guardacables a menos de 6 pies de escotilla o clóset (altura mínima del cable, cero tornillos al techo, medir tramos en sitio).", "Необработанные бруски 1×2 для защиты кабелей ближе 6 футов от люка (не ниже кабеля, ноль винтов в крышу, замер на месте).") + "</li>" +
              "<li>" + L("Keep temporary NW bedroom-closet opening open until both thermostat cable and permanent hatch are finished.", "Mantener abierta la abertura temporal del clóset NO de recámara hasta terminar el cable de termostato y la escotilla.", "Оставить открытым временный проём в потолке шкафа СЗ спальни до завершения протяжки кабеля термостата и монтажа постоянного люка.") + "</li>" +
            "</ul>" +
          "</div>" +
        "</div>" +
        renderEquipDrawer(m);

    } else {
      titleTxt = L("Pre-Cut & Closeout Field Checks", "Candados de Campo Antes de Cortar o Cerrar", "Полевые проверки до выреза и закрытия");
      subTxt = L(
        "Tap to check off each verification gate on site before cutting the Door 4 landing ceiling",
        "Marca cada verificación en sitio antes de cortar el plafón afuera de Puerta Principal 4",
        "Отметьте каждый обязательный пункт на объекте перед вырезом потолка на площадке двери 4"
      );

      var gateItems = [
        {
          id: "markout",
          tEn: '1. Mark out ' + FP("hatch") + ' outside Front Door 4 (photo requested, not required)',
          tEs: '1. Trazar ' + FP("hatch") + ' afuera de Puerta 4 (se pide foto; no es obligatoria)',
          tRu: '1. Разметить просвет ' + FP("hatch") + ' снаружи у двери 4 (фото желательно, не обязательно)',
          dEn: "Check ladder setup, lid swing, Door 4 swing, and landing light clearance.",
          dEs: "Confirmar escalera, giro de tapa, giro de Puerta 4 y distancia a la lámpara.",
          dRu: "Проверить установку стремянки, ход крышки, открывание двери 4 и отступ от светильника."
        },
        {
          id: "fire_joist",
          tEn: factInput.fireGate === "non_rated" ? "2. Measure joist bay width B (fire rating cleared: unrated ceiling)" : "2. Confirm ceiling fire-rating & joist bay width",
          tEs: factInput.fireGate === "non_rated" ? "2. Medir el claro B entre vigas (cortafuego descartado: plafón sin clasificación)" : "2. Confirmar clasificación cortafuego y separación entre vigas",
          tRu: factInput.fireGate === "non_rated" ? "2. Замерить просвет балок B (огнестойкость не требуется)" : "2. Подтвердить огнестойкость потолка и просвет между балками",
          dEn: factInput.fireGate === "non_rated" ? "The plan data records the 1906 landing ceiling as unrated, so a wood frame is allowed; measure bay B before cutting." : 'Confirm non-rated ceiling before cutting wood frame, or order a listed fire door.',
          dEs: factInput.fireGate === "non_rated" ? "Los datos registran el plafón de 1906 sin clasificación: se permite marco de madera; medir el claro B antes de cortar." : 'Confirmar plafón no cortafuego antes de cortar, o pedir puerta cortafuego listada.',
          dRu: factInput.fireGate === "non_rated" ? "По данным плана потолок 1906 г. без класса: деревянная рама допустима; до резки замерить просвет B." : 'Подтвердить неогнестойкий потолок до выреза; иначе заказать противопожарный люк.'
        },
        {
          id: "roof_dry",
          tEn: "3. Verify flat-roof leak repair is completely dry before closing ceilings",
          tEs: "3. Verificar completamente seca la reparación de gotera en techo plano antes de cerrar plafones",
          tRu: "3. Убедиться, что зона ремонта протечки плоской крыши полностью сухая до закрытия потолков",
          dEn: "Moisture check roof framing above landing/hallway and NW bedroom closet before final enclosure.",
          dEs: "Revisar humedad en vigas superiores sobre descanso/pasillo y clóset NO antes de cerrar.",
          dRu: "Проверить влажность балок перекрытия над площадкой/коридором и гардеробной СЗ спальни."
        },
        {
          id: "trim_safe",
          tEn: '4. Protect original 103" picture rail, 9-1/2" baseboard & Door 4 casings',
          tEs: '4. Proteger riel original a 103", zoclo de 9-1/2" y contramarcos de Puerta 4',
          tRu: '4. Защитить оригинальный молдинг 103", плинтус 9-1/2" и наличники двери 4',
          dEn: "Keep hatch casing/trim completely separate from original Edwardian woodwork.",
          dEs: "Mantener el marco de la escotilla completamente separado de la carpintería original.",
          dRu: "Держать наличник люка полностью отдельно от исторических деревянных элементов."
        },
        {
          id: "temp_closet",
          tEn: "5. Keep temporary NW closet ceiling opening OPEN",
          tEs: "5. Mantener ABIERTA la abertura temporal del clóset NO",
          tRu: "5. Держать ОТКРЫТЫМ временный проём в потолке шкафа СЗ",
          dEn: "Close closet ceiling only after thermostat wire pull and Door 4 hatch finish.",
          dEs: "Cerrar techo del clóset solo al terminar cable de termostato y escotilla Puerta 4.",
          dRu: "Зашивать потолок шкафа СЗ только после протяжки кабеля термостата и сдачи люка."
        }
      ];

      var doneCount = gateItems.filter(function (g) { return !!state.checks[g.id]; }).length;
      var allDone = doneCount === gateItems.length;

      inner =
        '<div class="u4h-status ' + (allDone ? "is-pass" : "is-warn") + '">' +
          esc(allDone
            ? L("✓ All 5 pre-cut & closeout checks marked verified on this device.", "✓ Los 5 candados previos verificados en este dispositivo.", "✓ Все 5 предмонтажных проверок отмечены выполненными на этом устройстве.")
            : L(
                doneCount + " of " + gateItems.length + " checks verified — hold ceiling cuts until pre-cut gates are confirmed.",
                doneCount + " de " + gateItems.length + " candados verificados — no cortar plafón hasta completar los candados previos.",
                "Проверено " + doneCount + " из " + gateItems.length + " — не вырезать потолок до подтверждения всех стоп-пунктов."
              )) +
        "</div>" +
        '<div class="u4h-check-grid">' +
          gateItems.map(function (g) {
            var ck = !!state.checks[g.id];
            return '<label class="u4h-check-row' + (ck ? " is-checked" : "") + '">' +
              '<input type="checkbox" data-gate-check="' + g.id + '"' + (ck ? " checked" : "") + ">" +
              '<span class="u4h-check-body"><strong class="u4h-check-title">' + esc(L(g.tEn, g.tEs, g.tRu)) + '</strong> <span class="u4h-check-desc">' + esc(L(g.dEn, g.dEs, g.dRu)) + "</span></span>" +
            "</label>";
          }).join("") +
        "</div>" +
        renderEquipDrawer(m);
    }

    var pager = '<div class="u4h-pager">' +
      '<button type="button" id="atticPrevBtn" class="u4h-pager-btn"' + (idx <= 0 ? " disabled" : "") + ">&larr; " + L("Prev", "Anterior", "Назад") + "</button>" +
      '<span class="u4h-pager-count">' + L("Step ", "Paso ", "Шаг ") + (idx + 1) + L(" of ", " de ", " из ") + STEPS.length + "</span>" +
      '<button type="button" id="atticNextBtn" class="u4h-pager-btn is-next"' + (idx >= STEPS.length - 1 ? " disabled" : "") + ">" + L("Next", "Siguiente", "Далее") + " &rarr;</button>" +
    "</div>";

    host.innerHTML =
      '<div class="u4h-card u4h-animate-in">' +
        '<div class="u4h-card-head">' +
          "<div>" +
            '<div class="u4h-title">' + esc(titleTxt) + "</div>" +
            '<div class="u4h-sub">' + esc(subTxt) + "</div>" +
          "</div>" +
          '<span class="u4h-compass">' + L("Plan 1 · Hatch & Walkway", "Plano 1 · Escotilla y Pasillo", "План 1 · Люк и мостки") + "</span>" +
        "</div>" +
        stepPills +
        inner +
        renderCanonical5SlotSummary(
          L('Stand on unconditioned 1906 landing outside Front Door 4; mark ' + FP("hatch") + ' finished-clear ceiling opening with 0" from hall framing.', 'Párate en el descanso común afuera de Puerta 4; traza abertura libre de ' + FP("hatch") + ' midiendo 0" desde el marco.', 'Встаньте на площадке снаружи двери 4; разметьте просвет ' + FP("hatch") + ' от 0" каркаса.'),
          L('Stud finder, blue tape, 4 sheets 4×8 3/4" OSB, foam gasket, and untreated 1×2 wood furring cable guards (measure runs).', 'Detector de vigas, cinta azul, 4 hojas OSB 3/4" 4×8, empaque de espuma y tiras 1×2 guardacables (medir tramos).', 'Детектор балок, лента, 4 листа OSB 3/4" 4×8, уплотнитель и бруски 1×2 (по замеру).'),
          [
            L('Mark out the ' + FP("hatch") + ' ceiling outline outside Door 4 only (photo requested, not required); cut zero joists or plaster yet.', 'Trazar el contorno de ' + FP("hatch") + ' afuera de Puerta 4 únicamente (se pide foto; no es obligatoria); no cortar vigas ni yeso aún.', 'Разметить контур ' + FP("hatch") + ' у двери 4 (фото желательно, не обязательно); балки и штукатурку пока не резать.'),
            L('Confirm clear joist bay width and route obstructions before building uninsulated 3/4" plywood lid kit.', 'Confirmar separación libre entre vigas y obstáculos antes de armar tapa de triplay 3/4" sin aislante.', 'Проверить шаг балок и препятствия перед сборкой неутеплённой крышки 3/4".'),
            L('Stage 4 sheets 4×8 OSB for ' + FP("walk_w") + ' walkway and ' + FP("platform") + ' platform plus 1×2 wood cable guards (zero roof screws).', 'Preparar 4 hojas OSB 4×8 para pasillo de ' + FP("walk_w") + ' y plataforma ' + FP("platform") + ' más tiras 1×2 guardacables (cero tornillos al techo).', 'Подготовить 4 листа OSB 4×8 для мостков ' + FP("walk_w") + ' и площадки ' + FP("platform") + ' и бруски 1×2 (ноль винтов в крышу).')
          ],
          L('Active ceiling-cut hold: unrated 1906 landing confirmed, but cut zero joists or plaster until the joist bay and the carry route are confirmed.', 'Candado de corte activo: plafón 1906 no cortafuego confirmado, pero no cortar vigas ni yeso hasta confirmar el claro entre vigas y la ruta.', 'Пауза на вырез: потолок 1906 неогнестойкий, но балки не резать до подтверждения пролёта и маршрута.'),
          L('Before any saw cut, check the mark-out against the plan; a photo with the tape visible is requested, not required.', 'Antes de cualquier corte, revisar el trazo contra el plano; se pide una foto con la cinta visible, no es obligatoria.', 'Перед резкой сверить разметку с планом; фото с рулеткой желательно, но не обязательно.'),
          "attic-hatch"
        ) + pager +
      "</div>";

    host.querySelectorAll("[data-step]").forEach(function (b) {
      b.addEventListener("click", function () { state.step = b.getAttribute("data-step"); syncUrl(); render(); window.scrollTo(0, 0); });
    });
    host.querySelectorAll("[data-preset]").forEach(function (b) {
      b.addEventListener("click", function () {
        var p = b.getAttribute("data-preset");
        state.preset = p;
        if (p === "sw_dining") state.furnacePos = { x: 174, y: 258 };
        else if (p === "nw_dining") state.furnacePos = { x: 174, y: 196 };
        else state.furnacePos = { x: 350, y: 248 };
        syncUrl();
        render();
      });
    });
    host.querySelectorAll("[data-ceil]").forEach(function (b) {
      b.addEventListener("click", function () { state.ceilingType = b.getAttribute("data-ceil"); render(); });
    });
    host.querySelectorAll("[data-bay]").forEach(function (b) {
      b.addEventListener("click", function () { state.joistBay = b.getAttribute("data-bay"); render(); });
    });
    host.querySelectorAll("[data-gate-check]").forEach(function (chk) {
      chk.addEventListener("change", function () {
        var k = chk.getAttribute("data-gate-check");
        state.checks[k] = !!chk.checked;
        render();
      });
    });

    var pBtn = document.getElementById("atticPrevBtn");
    var nBtn = document.getElementById("atticNextBtn");
    if (pBtn) pBtn.addEventListener("click", function () { if (idx > 0) { state.step = STEPS[idx - 1].id; syncUrl(); render(); window.scrollTo(0, 0); } });
    if (nBtn) nBtn.addEventListener("click", function () { if (idx < STEPS.length - 1) { state.step = STEPS[idx + 1].id; syncUrl(); render(); window.scrollTo(0, 0); } });

    if (state.step === "map") wirePlatformDrag();

    if (window.U4ZoomPan && typeof window.U4ZoomPan.refresh === "function") {
      try { window.U4ZoomPan.refresh(); } catch (_) {}
    }
    if (window.U4PinDragger && typeof window.U4PinDragger.refresh === "function") {
      try { window.U4PinDragger.refresh(); } catch (_) {}
    }
    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      window.U4PlanNav.reportPlanContext();
    }
  }

  window.U4PlanControl = {
    showView: function (args) {
      args = args || {};
      if (args.step != null && args.step !== "") {
        state.step = resolveStep(args.step);
        syncUrl();
        render();
        return true;
      }
      return false;
    },
    applyChange: function (args) {
      args = args || {};
      var act = String(args.action || args.target || "").toLowerCase();
      var val = String(args.value || "").toLowerCase();
      if (act === "ceiling_type" || act === "fire_rating") {
        state.ceilingType = val.indexOf("fire") >= 0 || val === "yes" ? "fire_rated" : (val.indexOf("non") >= 0 ? "non_rated" : "hold");
      } else if (act === "joist_bay") {
        state.joistBay = String(args.value || "unknown");
      } else if (act === "reset") {
        state.furnacePos = { x: 174, y: 258 };
        state.preset = "sw_dining";
        state.ceilingType = factInput.fireGate;
        state.joistBay = "unknown";
      } else {
        return false;
      }
      syncUrl();
      render();
      return true;
    },
    applyLiveData: function (data, meta) {
      if (!data || typeof data !== "object") return false;
      var factRes = applyFactInput(data, meta);
      if (!factRes.ok) { render(); return false; }
      state.liveSeed = data;
      state.liveRev = (meta && meta.baseRev) || data.base_rev || data.revision || "";
      if (data.furnace && isFinite(Number(data.furnace.x_in)) && isFinite(Number(data.furnace.y_in))) {
        state.furnacePos = { x: Number(data.furnace.x_in), y: Number(data.furnace.y_in) };
      }
      render();
      recordGuideAcceptance();
      return true;
    },
    reloadLiveData: function (truth) {
      if (truth && truth.data) return window.U4PlanControl.applyLiveData(truth.data, truth.meta);
      return false;
    },
    getState: function () {
      var m = computeWalkway(state.furnacePos);
      return {
        planId: "attic-hatch",
        step: state.step,
        wall: "attic_carpentry",
        hatchSpot: "door4",
        lidInsulation: "none_unconditioned_landing",
        tempClosetNicheIn: { xMin: 315.4, xMax: 352.0, yMin: 5.4, yMax: 88.0 },
        ceilingType: state.ceilingType,
        joistBay: state.joistBay,
        walkFt: m.walkFt,               /* numeric, kept for API compatibility; provisional unless walkKnown */
        totalSheets: m.totalSheets,     /* same */
        walkKnown: m.walkKnown,
        walkState: m.walkState,         /* within | over | unresolved */
        walkUnknownInputs: m.walkUnknown,
        summary: "Plan 1 Attic Hatch & Walkway: view=" + state.step + ", spot=door4 (" + FX("hatch") + " clear, uninsulated lid), nwCloset=(315.4..352, 5.4..88), walkway=" + walkSummary(m) + ", fireGate=" + state.ceilingType + "."
      };
    }
  };

  function boot() {
    if (window.U4PlanNav) {
      window.U4PlanNav.init({
        planId: "attic-hatch",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function () { render(); if (window.U4LiveAi) window.U4LiveAi.refreshPrompts(); },
        onPlanData: function (d, m) { return window.U4PlanControl.applyLiveData(d, m); },
        onRefreshFailed: function () {
          factInput.staleReason = L("plan data could not be loaded", "no se pudieron cargar los datos del plano", "не удалось загрузить данные плана");
          render();
        }
      });
      var bp = window.U4PlanNav.getBootParams ? window.U4PlanNav.getBootParams() : {};
      if (bp.step) state.step = resolveStep(bp.step);
    }
    window.addEventListener("u4:lang-change", function () {
      render();
      if (window.U4LiveAi) window.U4LiveAi.refreshPrompts();
    });
    if (window.U4LiveAi) {
      window.U4LiveAi.init({
        planId: "attic-hatch",
        room: "attic-access",
        titleEn: "Attic Hatch, Wood Walkway & Platform",
        titleEs: "Escotilla del Ático, Pasillo de Madera y Plataforma",
        titleRu: "Чердачный люк, деревянные мостки и площадка",
        getContext: function () {
          var m = computeWalkway(state.furnacePos);
          return "Plan1=attic-hatch, View=" + state.step + ", Hatch=Outside Front Door 4 (" + FX("hatch") + "in finished clear on unconditioned landing, uninsulated 3/4 plywood lid + foam gasket, zero batts/dam), NWTempCloset=(315.4..352.0, 5.4..88.0), Walkway=" + walkSummary(m) + ", FireGate=" + state.ceilingType + ", JoistBay=" + state.joistBay + ".";
        },
        quickPrompts: function (lang) {
          if (lang === "ru") {
            return [
              "Почему крышка люка " + FX("hatch", "×") + " у двери 4 делается без утеплителя?",
              "Сколько листов OSB или фанеры 3/4 нужно на мостки и площадку?",
              "Что меняется, если потолок площадки требует противопожарный люк?"
            ];
          }
          return lang === "es"
            ? ["¿Cómo sellamos la tapa de " + FX("hatch", "×") + " con empaque sin pegar la junta?", "¿Cuántas hojas de OSB/triplay lleva el pasillo y plataforma?", "¿Qué cambia si el plafón del descanso requiere puerta cortafuego?"]
            : ["How do we gasket the uninsulated " + FX("hatch", "×") + " lid so it lifts cleanly?", "How many 4×8 sheets of OSB or 3/4 plywood are needed?", "What changes if the landing ceiling requires a fire-rated hatch door?"];
        }
      });
    }
    var lastLang = getLang();
    if (window.MutationObserver) {
      new MutationObserver(function () {
        var curLang = getLang();
        if (curLang !== lastLang) {
          lastLang = curLang;
          render();
        }
      }).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
    }
    syncUrl();
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot, { once: true });
  else boot();
})();
