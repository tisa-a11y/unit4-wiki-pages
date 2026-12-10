(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — DEDICATED KITCHEN HOOD VENT & FLAT-ROOF PENETRATION INTERACTIVE PLAN
   * Built directly from the R2 Dedicated Guided Plan (`guided-en.html/pdf`).
   * Hydrates live from U4PlanNav.loadPlanTruth("kitchen-hood-exhaust") ->
   *   content/data/kitchen-hood-exhaust-plan-data.json (?live_refresh=1 supported).
   *
   * 5 Focused Physical Steps (Straight-Up 6" 26-Gauge Pipe · 0 Elbows):
   *   Step 1: Hang Hood, Wire Circuit 7 Whip First & Drop Plumb Bob
   *   Step 2: Flat-Roof Clearances, Membrane Match & 6-1/2" Roof Cut
   *   Step 3: Send Straight 6" Pipe Up Through Roof & Strap in 66" Attic
   *   Step 4: Slide 8"-12" Tall Flashing Cone, Storm Collar, Gooseneck Cap & Test
   *   Step 5: Ceiling Firestop & 3-Sided 1x12 Painted Wood Ceiling Box
   *
   * Zero crew names, zero shift dates, zero prices, zero top clutter on mobile.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_khood_vent_v1";

  var state = {
    lang: "en",
    view: "steps",
    stepIdx: 0,
    bareSubfloor: true,
    subfloorIn: 0.75,
    hoodAffIn: 67,
    hd1BoxBottomIn: 83,
    membrane: "sbs",
    rafterClear: true,
    coverTopAffIn: 114,
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261209-hood-exhaust-r3",
    liveSource: "seed"
  };

  var SUPPLIES_SCHEDULE = [
    {
      en: "6\" × 5-ft smooth rigid 26-gauge galvanized duct pipe",
      es: "Tubo rígido liso galvanizado calibre 26 de 6\" × 5 pies",
      ru: "Гладкая оцинкованная труба 6\" × 5 футов (26-gauge)",
      specEn: "Straight snap-lock round steel pipe; crimped ends point down",
      specEs: "Tubo redondo recto con costura; extremo corrugado hacia abajo",
      qtyEn: "3 sticks of 5 ft (15 ft)",
      qtyEs: "3 tramos de 5 pies (15 pies)",
      steps: [3]
    },
    {
      en: "6\" galvanized round crimped duct couplings",
      es: "Coples redondos galvanizados corrugados de 6\"",
      ru: "Соединительные муфты 6\" из оцинкованной стали",
      specEn: "26-gauge connector sleeves (1-1/2\" overlap each side)",
      specEs: "Coples calibre 26 (traslape de 1-1/2\" por lado)",
      qtyEn: "2 couplings",
      qtyEs: "2 coples",
      steps: [3]
    },
    {
      en: "8\"–12\" tall-cone flat-roof pipe flashing + roof sealant",
      es: "Tapajuntas de cono alto 8\"–12\" para azotea plana + sellador",
      ru: "Высокий кровельный проход 8\"–12\" для плоской крыши + герметик",
      specEn: "Minimum 8\" vertical flashing height matched to flat-roof membrane",
      specEs: "Mínimo 8\" de altura vertical compatible con la membrana",
      qtyEn: "1 tall flashing + 2 tubes sealant",
      qtyEs: "1 cono alto + 2 tubos sellador",
      steps: [2, 4]
    },
    {
      en: "6\" storm collar + raised 6\" metal gooseneck damper cap",
      es: "Collarín de tormenta 6\" + gorro cuello de ganso 6\" con compuerta",
      ru: "Штормовой хомут 6\" + высокий металлический колпак 6\" с клапаном",
      specEn: "Metal cap rated 685 CFM, internal damper & pest screen, 12\"–18\" clear",
      specEs: "Gorro metálico 685 CFM con compuerta y malla, 12\"–18\" libre sobre techo",
      qtyEn: "1 storm collar + 1 gooseneck cap",
      qtyEs: "1 collarín + 1 gorro alto 6\"",
      steps: [4]
    },
    {
      en: "UL 181 rigid aluminum foil tape + UL 181 duct mastic",
      es: "Cinta rígida de aluminio UL 181 + mástique UL 181 para ductos",
      ru: "Алюминиевая лента UL 181 + мастика UL 181",
      specEn: "Seals all 3 lengthwise seams and all round slip joints airtight",
      specEs: "Sella herméticamente costuras longitudinales y uniones redondas",
      qtyEn: "1 roll tape + 1 quart mastic",
      qtyEs: "1 rollo cinta + 1 cuarto mástique",
      steps: [3]
    },
    {
      en: "1-1/2\" galvanized hanger strap + sheet-metal & wood screws",
      es: "Fleje galvanizado perforado 1-1/2\" + pijas para lámina y madera",
      ru: "Монтажная оцинкованная лента 1-1/2\" + саморезы",
      specEn: "#8 × 1/2\" pan-head duct screws + #10 × 1-1/2\" wood joist screws",
      specEs: "Pijas #8 × 1/2\" para ducto + tornillos #10 × 1-1/2\" para vigas",
      qtyEn: "25-ft roll + 1 box each screw",
      qtyEs: "Rollo 25 pies + 1 caja c/tornillo",
      steps: [3, 4]
    },
    {
      en: "Red fireblock penetration caulk + 6\" metal ceiling trim ring",
      es: "Sellador rojo cortafuego + anillo metálico de 6\" para plafón",
      ru: "Огнестойкий герметик + потолочное кольцо 6\"",
      specEn: "ASTM E814 listed fireblock sealant around 121-1/2\" ceiling hole",
      specEs: "Sellador cortafuego listado alrededor del paso en plafón 121-1/2\"",
      qtyEn: "2 tubes caulk + 1 trim ring",
      qtyEs: "2 tubos cortafuego + 1 anillo 6\"",
      steps: [5]
    },
    {
      en: "3-sided ceiling box 1×14 pine, 2×2 cleats, 2×4 blocking & caulks",
      es: "Pino 1×14 para caja de 3 lados, listón 2×2, bloqueo 2×4 y selladores",
      ru: "Доска сосны 1×14 для П-образного короба, брусок 2×2 и крепёж",
      specEn: "1×12 × 6-ft primed pine + 2×2 × 8-ft + #10 × 3\" screws + 18-ga brads",
      specEs: "Pino 1×12 × 6 pies + 2×2 × 8 pies + tornillos #10 × 3\" + clavos cal. 18",
      qtyEn: "1 board + 1 cleat + caulk & silicone",
      qtyEs: "1 tabla + 1 listón + acrílico y silicón",
      steps: [5]
    }
  ];

  var EQUIPMENT_TOOLS = [
    {
      en: "Plumb bob with string (or vertical laser) & 25-ft tape",
      es: "Plomada con hilo (o láser vertical) y cinta de 25 pies",
      useEn: "Drops true center from 6\" ceiling hole to 33\" hood collar and up to roof",
      useEs: "Marca el centro vertical desde el plafón hasta la campana y la azotea"
    },
    {
      en: "8-ft fiberglass step ladder, attic walk-board & headlamp",
      es: "Escalera de 8 pies, tablón para ático y lámpara frontal",
      useEn: "Safe reach to 121-1/2\" ceiling and across joists in 66\" attic",
      useEs: "Alcance seguro al plafón de 121-1/2\" y apoyo sobre vigas en ático de 66\""
    },
    {
      en: "6-1/2\" hole saw or reciprocating saw + long locator bit",
      es: "Sierra cortacírculos de 6-1/2\" o sierra sable + broca guía larga",
      useEn: "Spots roof center from attic and cuts clean 6-1/2\" opening between rafters",
      useEs: "Ubica el centro desde el ático y corta abertura limpia de 6-1/2\" entre vigas"
    },
    {
      en: "Roofing trowel, membrane cleaner, utility knife & roofer heat gear",
      es: "Llana de impermeabilización, limpiador, navaja y equipo de techador",
      useEn: "Bonds the 8\"–12\" tall flashing flange watertight into flat-roof membrane",
      useEs: "Integra la base del cono alto de 8\"–12\" a la membrana de azotea plana"
    },
    {
      en: "Aviation tin snips (left/right) & 5-blade pipe crimper",
      es: "Tijeras de aviación para lámina y engargoladora de 5 hojas",
      useEn: "Trims top 26-gauge 5-ft pipe stick square to cap throat height",
      useEs: "Recorta a escuadra el tercer tramo calibre 26 a la altura del gorro"
    },
    {
      en: "Impact driver / drill with 1/4\" hex nut-driver bit",
      es: "Atornillador de impacto / taladro con punta hexagonal de 1/4\"",
      useEn: "Drives 1/2\" sheet-metal screws, 1-1/2\" strap screws, and 3\" cleat screws",
      useEs: "Instala pijas de 1/2\", tornillos de 1-1/2\" en ático y de 3\" en plafón"
    },
    {
      en: "Foil-tape squeegee, 2\" mastic brush & 10-oz caulk gun",
      es: "Espátula para cinta aluminio, brocha de 2\" y pistola de calafateo",
      useEn: "Burnishes UL 181 tape, coats mastic, and guns roof/fireblock/silicone",
      useEs: "Asienta cinta UL 181, aplica mástique y sella azotea, plafón y azulejo"
    },
    {
      en: "Miter saw, 18-gauge brad nailer, sanding sponge & trim brush",
      es: "Sierra ingleteadora, clavadora calibre 18, lija y brocha angular",
      useEn: "Cuts and finishes the 3-sided 1×14 painted ceiling collar (10-3/8\" front + two 7-5/8\" sides)",
      useEs: "Corta y detalla la caja pintada de 3 lados en pino 1×14 (frente 10-3/8\" + lados 7-5/8\")"
    },
    {
      en: "Cut-resistant gloves, safety glasses & N95 dust mask",
      es: "Guantes anticorte, lentes de seguridad y mascarilla N95",
      useEn: "Protects hands on 26-gauge steel edges and eyes during overhead cuts",
      useEs: "Protege manos con lámina calibre 26 y ojos al cortar sobre cabeza"
    }
  ];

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

  function fmtIn(val) {
    var whole = Math.floor(val + 1e-6);
    var rem = Math.round((val - whole) * 4) / 4;
    if (rem >= 1) { whole += 1; rem = 0; }
    var frac = rem === 0.25 ? "-1/4" : (rem === 0.5 ? "-1/2" : (rem === 0.75 ? "-3/4" : ""));
    return whole + frac + '"';
  }

  function tapeMark(affIn) {
    var v = state.bareSubfloor ? (affIn + state.subfloorIn) : affIn;
    return fmtIn(v);
  }

  function saveProgress() {
    try {
      window.localStorage.setItem(UI_KEY, JSON.stringify({
        stepIdx: state.stepIdx,
        bareSubfloor: state.bareSubfloor,
        hoodAffIn: state.hoodAffIn,
        hd1BoxBottomIn: state.hd1BoxBottomIn,
        membrane: state.membrane,
        rafterClear: state.rafterClear,
        coverTopAffIn: state.coverTopAffIn,
        checked: state.checked
      }));
    } catch (_) {}
  }

  function loadProgress() {
    try {
      var p = JSON.parse(window.localStorage.getItem(UI_KEY) || "null");
      if (p && typeof p === "object") {
        if (typeof p.stepIdx === "number" && p.stepIdx >= 0 && p.stepIdx <= 4) state.stepIdx = p.stepIdx;
        if (typeof p.bareSubfloor === "boolean") state.bareSubfloor = p.bareSubfloor;
        if (typeof p.hoodAffIn === "number" && p.hoodAffIn >= 66 && p.hoodAffIn <= 72) state.hoodAffIn = p.hoodAffIn;
        if (typeof p.hd1BoxBottomIn === "number" && p.hd1BoxBottomIn >= 82 && p.hd1BoxBottomIn <= 88) state.hd1BoxBottomIn = p.hd1BoxBottomIn;
        if (p.membrane === "sbs" || p.membrane === "bur" || p.membrane === "tpo") state.membrane = p.membrane;
        if (typeof p.rafterClear === "boolean") state.rafterClear = p.rafterClear;
        if (typeof p.coverTopAffIn === "number" && p.coverTopAffIn >= 110 && p.coverTopAffIn <= 117) state.coverTopAffIn = p.coverTopAffIn;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
      }
    } catch (_) {}
  }

  function applyLiveHoodData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");
    state.data = data;
    render();
    return true;
  }

  function getMembraneSpec() {
    if (state.membrane === "bur") {
      return {
        labelEn: "Built-Up Tar & Gravel",
        labelEs: "Asfalto Multicapa y Grava",
        flashEn: "Spud gravel clean; embed 8\"–12\" tall cone flange in compatible mastic and reinforcing fabric plies.",
        flashEs: "Retira grava hasta capas lisas; asienta la brida del cono de 8\"–12\" con mástique y malla de refuerzo."
      };
    }
    if (state.membrane === "tpo") {
      return {
        labelEn: "Single-Ply TPO / PVC / EPDM",
        labelEs: "Membrana TPO / PVC / EPDM",
        flashEn: "Use heat-welded coated metal tall-cone flange or listed 8\"–12\" EPDM pipe-boot curb system.",
        flashEs: "Usa brida metálica recubierta termosoldada o bota con brocal elevado de 8\"–12\" compatible."
      };
    }
    return {
      labelEn: "Modified Bitumen (SBS)",
      labelEs: "Bitumen Modificado (SBS)",
      flashEn: "Prime membrane and bond 8\"–12\" tall-cone metal jack with torch or self-adhered SBS target ply.",
      flashEs: "Imprima la superficie y sella el cono metálico de 8\"–12\" con parche SBS adherido o termofusionado."
    };
  }

  /* ── 5 EQUAL-SCALE 1:1 PROGRAMMATIC SVGS (scaleX === scaleY) ── */

  function buildStep1PlumbSvg() {
    var k = 3.2, ox = 56, oy = 32;
    var W = 66.25, H = 121.5;
    var svgW = 586, svgH = Math.round(oy + H * k + 40);
    function X(inS) { return (ox + inS * k).toFixed(1); }
    function Y(aff) { return (oy + (H - aff) * k).toFixed(1); }

    var collarAff = state.hoodAffIn + 10.75;
    var plateBottom = state.hd1BoxBottomIn - 0.75;
    var whipOk = (plateBottom - state.hoodAffIn) >= 11.75;
    var datumWord = state.bareSubfloor
      ? t("subfloor +3/4\"", "subpiso +3/4\"", "черн. пол +3/4\"")
      : t("finished floor", "piso terminado", "чист. пол");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 West Range Wall Hood Hang, Circuit 7 Whip and 6-Inch Plumb Check">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="20" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("STEP 1 · FACING WEST: HANG HOOD, LAND WHIP FIRST & PLUMB 6\" HOLE (1:1)", "PASO 1 · MIRANDO AL OESTE: COLGAR CAMPANA, CONECTAR CABLE Y PLOMADA (1:1)", "ШАГ 1 · ВИД НА ЗАПАД: ВЫТЯЖКА, КАБЕЛЬ И ОТВЕС 6\" (1:1)")) + '</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * k).toFixed(1) + '" height="' + (H * k).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>' +
      '<line x1="' + (ox - 12) + '" y1="' + Y(121.5) + '" x2="' + (ox + W * k + 12).toFixed(1) + '" y2="' + Y(121.5) + '" stroke="#0f172a" stroke-width="3"/>' +
      '<rect x="' + X(30) + '" y="' + (Number(Y(121.5)) - 5).toFixed(1) + '" width="' + (6 * k).toFixed(1) + '" height="10" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>' +
      '<line x1="' + X(33) + '" y1="' + Y(121.5) + '" x2="' + X(33) + '" y2="' + Y(collarAff) + '" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 4"/>' +
      '<circle cx="' + X(33) + '" cy="' + (Number(Y(collarAff)) - 6).toFixed(1) + '" r="4.5" fill="#0f766e"/>' +
      '<rect x="' + X(34.25) + '" y="' + Y(state.hd1BoxBottomIn + 3) + '" width="' + (2 * k).toFixed(1) + '" height="' + (3 * k).toFixed(1) + '" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>' +
      '<line x1="' + X(35.25) + '" y1="' + Y(state.hd1BoxBottomIn) + '" x2="' + X(35.25) + '" y2="' + Y(collarAff) + '" stroke="#15803d" stroke-width="2.4"/>' +
      '<polygon points="' + X(18.06) + ',' + Y(state.hoodAffIn) + ' ' + X(47.94) + ',' + Y(state.hoodAffIn) + ' ' + X(37.31) + ',' + Y(collarAff) + ' ' + X(28.69) + ',' + Y(collarAff) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>' +
      '<rect x="' + X(0) + '" y="' + Y(36) + '" width="' + (18 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.3"/>' +
      '<rect x="' + X(18) + '" y="' + Y(36) + '" width="' + (30 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>' +
      '<text x="' + X(33) + '" y="' + Y(19) + '" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1e3a8a">Viking 30"</text>' +
      '<rect x="' + X(48) + '" y="' + Y(36) + '" width="' + (18 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.3"/>' +
      '<line x1="' + (ox - 12) + '" y1="' + Y(0) + '" x2="' + (ox + W * k + 12).toFixed(1) + '" y2="' + Y(0) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="292" y="54" font-size="11" font-weight="800" fill="#b45309">' + esc(t("Existing 6\" ceiling hole at ", "Hoyo existente 6\" en plafón a ", "Отверстие 6\" в потолке ")) + esc(tapeMark(121.5)) + '</text>' +
      '<text x="292" y="70" font-size="10.2" fill="#334155">' + esc(t("Drop plumb bob straight to 33\" hood collar", "Baja plomada recta al cuello de 33\"", "Опустите отвес к патрубку 33\"")) + '</text>' +
      '<text x="292" y="122" font-size="11" font-weight="800" fill="#15803d">' + esc(t("Confirmed 1-gang box HD-1 (35-1/4\")", "Caja 1-gang HD-1 confirmada (35-1/4\")", "Коробка 1-gang HD-1 (35-1/4\")")) + '</text>' +
      '<text x="292" y="138" font-size="10.2" font-weight="700" fill="#b91c1c">' + esc(t("Connect 90° whip BEFORE 6\" pipe goes in", "Conecta látigo 90° ANTES de poner el tubo 6\"", "Подключите кабель 90° ДО установки трубы 6\"")) + '</text>' +
      '<text x="292" y="190" font-size="11" font-weight="800" fill="#0f172a">' + esc(t("Hood bottom: ", "Base campana: ", "Низ вытяжки: ")) + esc(tapeMark(state.hoodAffIn)) + ' (' + esc(datumWord) + ')</text>' +
      '<text x="292" y="206" font-size="10.2" font-weight="700" fill="' + (whipOk ? "#15803d" : "#dc2626") + '">' + esc(whipOk ? t("PASS: clears Viking 30\"–36\" & HD-1 plate", "PASA: cumple Viking 30\"–36\" y tapa HD-1", "НОРМА: проходит по высоте") : t("TOO HIGH: crowds HD-1 cover plate — lower hood", "MUY ALTA: choca con tapa HD-1 — baja campana", "СЛИШКОМ ВЫСОКО: задевает крышку HD-1")) + '</text>' +
      '<text x="292" y="222" font-size="10.2" fill="#334155">' + esc(t("6\" hood top collar sits at ", "Cuello superior 6\" queda a ", "Патрубок 6\" на высоте ")) + esc(tapeMark(collarAff)) + '</text>' +
      '<text x="' + X(0) + '" y="' + (svgH - 18) + '" font-size="9.8" font-weight="700" fill="#0f766e">' + esc(t("0\" South", "0\" Sur", "0\" Юг")) + '</text>' +
      '<text x="' + X(33) + '" y="' + (svgH - 6) + '" text-anchor="middle" font-size="10" font-weight="800" fill="#0f172a">' + esc(t("33\" Centerline", "33\" Centro", "33\" Ось")) + '</text>' +
      '<text x="' + X(66.25) + '" y="' + (svgH - 18) + '" text-anchor="end" font-size="9.8" font-weight="700" fill="#0f766e">' + esc(t("66-1/4\" North", "66-1/4\" Norte", "66-1/4\" Север")) + '</text>' +
    '</svg></div>';
  }

  function buildStep2RoofCutSvg() {
    var mem = getMembraneSpec();
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 228" role="img" aria-label="Step 2 Flat-Roof Clearances, Membrane Match and 6-1/2 Inch Cut Between Rafters">' +
      '<rect x="0" y="0" width="560" height="228" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("STEP 2 · FLAT-ROOF SETBACKS, MEMBRANE MATCH & 6-1/2\" CUT (1:1)", "PASO 2 · RETIROS EN AZOTEA, MEMBRANA Y CORTE REDONDO 6-1/2\" (1:1)", "ШАГ 2 · ОТСТУПЫ НА КРЫШЕ, МЕМБРАНА И ВЫРЕЗ 6-1/2\" (1:1)")) + '</text>' +
      '<rect x="34" y="84" width="236" height="9" fill="#334155"/>' +
      '<rect x="34" y="93" width="236" height="12" fill="#e2e8f0" stroke="#64748b"/>' +
      '<rect x="60" y="105" width="24" height="68" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/>' +
      '<rect x="220" y="105" width="24" height="68" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/>' +
      (state.rafterClear
        ? '<rect x="130" y="82" width="44" height="25" fill="#dcfce7" stroke="#15803d" stroke-width="2" stroke-dasharray="5 3"/>'
        : '<rect x="140" y="105" width="24" height="68" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>') +
      '<line x1="152" y1="44" x2="152" y2="196" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 4"/>' +
      '<text x="152" y="214" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0f766e">' + esc(t("Plumb mark across 66\" attic", "Marca de plomada en ático de 66\"", "Линия отвеса через чердак 66\"")) + '</text>' +
      '<text x="290" y="56" font-size="10.8" font-weight="800" fill="#0f172a">' + esc(t("Selected Roof: ", "Azotea elegida: ", "Кровля: ")) + esc(t(mem.labelEn, mem.labelEs, mem.labelEn)) + '</text>' +
      '<text x="290" y="76" font-size="10.2" fill="#334155">' + esc(t("Keep 3 ft from lot lines & windows", "Mantén 3 pies a linderos y ventanas", "Минимум 3 фута от границ и окон")) + '</text>' +
      '<text x="290" y="94" font-size="10.2" fill="#334155">' + esc(t("Keep 10 ft from mechanical air intakes", "Mantén 10 pies a tomas de aire exterior", "Минимум 10 футов от притока воздуха")) + '</text>' +
      '<text x="290" y="122" font-size="10.6" font-weight="800" fill="' + (state.rafterClear ? "#15803d" : "#dc2626") + '">' + esc(state.rafterClear ? t("Rafter Bay Clear: Cut 6-1/2\" hole", "Claro libre entre vigas: Corta hoyo 6-1/2\"", "Пролёт свободен: вырез 6-1/2\"") : t("STOP: Rafter on plumb — ask owner first", "ALTO: Viga en plomada — consulta a dueña", "СТОП: Балка на линии отвеса")) + '</text>' +
      '<text x="290" y="144" font-size="10.1" fill="#92400e">' + esc(t("Do NOT mount cap yet — pipe goes up first", "NO pongas el gorro aún — el tubo sube primero", "Колпак пока не ставить — сначала труба")) + '</text>' +
      '<text x="290" y="164" font-size="10.1" fill="#475569">' + esc(t("Old left-chase duct stays disconnected", "Ducto viejo izquierdo queda desconectado", "Старый канал слева не подключать")) + '</text>' +
    '</svg></div>';
  }

  function buildStep3PipeSvg() {
    var collarAff = state.hoodAffIn + 10.75;
    var kitchenRise = 121.5 - collarAff;
    var totalIn = kitchenRise + 9 + 66 + 10 + 15;
    var totalFt = (totalIn / 12).toFixed(1);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 242" role="img" aria-label="Step 3 Straight 6-Inch 26-Gauge Pipe Across 66-Inch Attic With Crimped Ends Pointing Down">' +
      '<rect x="0" y="0" width="560" height="242" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("STEP 3 · FEED 3 × 5-FT STRAIGHT 6\" STICKS UP & STRAP IN 66\" ATTIC", "PASO 3 · SUBIR 3 TRAMOS RECTOS DE 6\" × 5 PIES Y FIJAR EN ÁTICO DE 66\"", "ШАГ 3 · ПРЯМАЯ ТРУБА 6\" (3 × 5 ФУТОВ) ЧЕРЕЗ ЧЕРДАК 66\"")) + '</text>' +
      '<line x1="34" y1="62" x2="254" y2="62" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="38" y="53" font-size="10.4" font-weight="700" fill="#0f172a">' + esc(t("Flat roof deck", "Cubierta de azotea", "Плоская крыша")) + '</text>' +
      '<line x1="34" y1="168" x2="254" y2="168" stroke="#0f172a" stroke-width="2.2"/>' +
      '<text x="40" y="114" font-size="10.8" font-weight="800" fill="#0f766e">' + esc(t("66\" Clear Attic", "Ático libre 66\"", "Чердак 66\"")) + '</text>' +
      '<text x="40" y="130" font-size="10.1" fill="#475569">(5 ft 6 in)</text>' +
      '<rect x="166" y="32" width="36" height="186" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>' +
      '<line x1="162" y1="92" x2="206" y2="92" stroke="#b45309" stroke-width="2.6"/>' +
      '<line x1="162" y1="152" x2="206" y2="152" stroke="#b45309" stroke-width="2.6"/>' +
      '<line x1="134" y1="76" x2="234" y2="76" stroke="#15803d" stroke-width="2.8"/>' +
      '<line x1="134" y1="158" x2="234" y2="158" stroke="#15803d" stroke-width="2.8"/>' +
      '<text x="274" y="48" font-size="10.6" font-weight="800" fill="#0f766e">' + esc(t("Stick 3 projects 14\"–18\" above roof deck", "Tramo 3 sobresale 14\"–18\" sobre la azotea", "Секция 3 выступает на 14\"–18\" над крышей")) + '</text>' +
      '<text x="274" y="78" font-size="10.5" font-weight="800" fill="#b45309">' + esc(t("Crimped male ends point DOWN toward hood", "Extremos corrugados apuntan ABAJO a campana", "Гофрированный конец направлен ВНИЗ")) + '</text>' +
      '<text x="274" y="96" font-size="10.1" fill="#334155">' + esc(t("Three #8 × 1/2\" screws + UL 181 tape & mastic", "Tres pijas #8 × 1/2\" + cinta UL 181 y mástique", "3 самореза 1/2\" + лента UL 181 и мастика")) + '</text>' +
      '<text x="274" y="128" font-size="10.6" font-weight="800" fill="#15803d">' + esc(t("1-1/2\" strap to joist & rafter sides only", "Fleje 1-1/2\" al costado de vigas del ático", "Лента 1-1/2\" только к боковинам балок")) + '</text>' +
      '<text x="274" y="146" font-size="10.1" fill="#b91c1c">' + esc(t("Never drive screws upward into roof deck", "Nunca atornilles hacia arriba al techo plano", "Не крутить саморезы вверх в настил крыши")) + '</text>' +
      '<text x="274" y="182" font-size="10.6" font-weight="800" fill="#0f172a">' + esc(t("Live net straight pipe: ", "Tramo recto neto: ", "Чистая длина трубы: ")) + esc(fmtIn(totalIn)) + ' (~' + esc(totalFt) + ' ft)</text>' +
      '<text x="274" y="200" font-size="10.2" fill="#0f766e">' + esc(t("Buy 3 sticks of 5 ft (42 of 100 eq. ft, 0 elbows)", "Compra 3 tramos de 5 pies (42 de 100 pies eq., 0 codos)", "Купить 3 трубы по 5 футов (без колен)")) + '</text>' +
    '</svg></div>';
  }

  function buildStep4FlashingCapSvg() {
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 584 232" role="img" aria-label="Step 4 Tall 8 to 12 Inch Flat-Roof Flashing Cone, Storm Collar and Raised 6-Inch Gooseneck Damper Cap">' +
      '<rect x="0" y="0" width="584" height="232" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("STEP 4 · 8\"–12\" TALL FLASHING CONE, STORM COLLAR & GOOSENECK CAP", "PASO 4 · CONO ALTO 8\"–12\", COLLARÍN DE TORMENTA Y GORRO ALTO 6\"", "ШАГ 4 · ВЫСОКИЙ КОЛПАК ПРОХОДА 8\"–12\", ХОМУТ И ОГОЛОВОК 6\"")) + '</text>' +
      '<rect x="132" y="64" width="38" height="148" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.1"/>' +
      '<line x1="68" y1="152" x2="234" y2="152" stroke="#b45309" stroke-width="4"/>' +
      '<polygon points="96,152 206,152 176,104 126,104" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>' +
      '<polygon points="121,102 181,102 174,94 128,94" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>' +
      '<path d="M 126 90 L 126 42 L 216 42 L 226 78 L 174 78" fill="#cbd5e1" stroke="#0f172a" stroke-width="2"/>' +
      '<line x1="180" y1="48" x2="196" y2="72" stroke="#b45309" stroke-width="2.4"/>' +
      '<line x1="238" y1="78" x2="238" y2="152" stroke="#92400e" stroke-width="1.6"/>' +
      '<line x1="233" y1="78" x2="243" y2="78" stroke="#92400e" stroke-width="1.6"/>' +
      '<line x1="233" y1="152" x2="243" y2="152" stroke="#92400e" stroke-width="1.6"/>' +
      '<text x="247" y="119" font-size="10.4" font-weight="800" fill="#92400e">12"–18"</text>' +
      '<rect x="38" y="152" width="226" height="7" fill="#334155"/>' +
      '<rect x="38" y="159" width="226" height="10" fill="#e2e8f0" stroke="#64748b"/>' +
      '<text x="296" y="56" font-size="10.7" font-weight="800" fill="#0f172a">' + esc(t("3. Raised 6\" gooseneck damper cap", "3. Gorro metálico alto 6\" con compuerta", "3. Высокий металлический оголовок 6\"")) + '</text>' +
      '<text x="296" y="73" font-size="10.1" fill="#334155">' + esc(t("12\"–18\" clear above flat roof + pest screen", "Descarga 12\"–18\" libre sobre azotea + malla", "Выброс 12\"–18\" над крышей + сетка")) + '</text>' +
      '<text x="296" y="102" font-size="10.7" font-weight="800" fill="#92400e">' + esc(t("2. Clamp 6\" storm collar 1/4\" above cone", "2. Fija collarín 1/4\" sobre el cono + sellador", "2. Штормовой хомут на 1/4\" выше конуса")) + '</text>' +
      '<text x="296" y="132" font-size="10.7" font-weight="800" fill="#b45309">' + esc(t("1. Slide 8\"–12\" tall cone over pipe first", "1. Desliza cono alto 8\"–12\" sobre el tubo", "1. Наденьте высокий конус 8\"–12\" на трубу")) + '</text>' +
      '<text x="296" y="149" font-size="10.1" fill="#334155">' + esc(t("Licensed roofer bonds flange into membrane", "Techador integra la base en la membrana", "Кровельщик герметизирует фланец в мембрану")) + '</text>' +
      '<text x="296" y="182" font-size="10.5" font-weight="800" fill="#15803d">' + esc(t("4. Dry-weather hose test + 3-speed fan check", "4. Prueba de agua en seco + 3 velocidades", "4. Пролив водой и проверка 3 скоростей")) + '</text>' +
    '</svg></div>';
  }

  function buildStep5CeilingBoxSvg() {
    var gapIn = Math.max(2, 121.5 - state.coverTopAffIn) + 1.0;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 218" role="img" aria-label="Step 5 Ceiling Firestop Ring and 3-Sided 1x12 Painted Wood Ceiling Box">' +
      '<rect x="0" y="0" width="560" height="218" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("STEP 5 · COVERS, FIRESTOP & 3-SIDED 1×14 PAINTED WOOD BOX", "PASO 5 · CUBIERTAS, CORTAFUEGO Y CAJA PINTADA DE 3 LADOS (1×14)", "ШАГ 5 · ОГНЕЗАЩИТА ПОТОЛКА И П-ОБРАЗНЫЙ КОРОБ 1×12")) + '</text>' +
      '<line x1="34" y1="54" x2="274" y2="54" stroke="#0f172a" stroke-width="2.8"/>' +
      '<text x="38" y="45" font-size="10.3" font-weight="700" fill="#0f172a">' + esc(t("Finished ceiling 121-1/2\"", "Plafón terminado 121-1/2\"", "Чистовой потолок 121-1/2\"")) + '</text>' +
      '<rect x="130" y="49" width="60" height="7" fill="#ef4444"/>' +
      '<rect x="112" y="54" width="96" height="50" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>' +
      '<rect x="122" y="104" width="76" height="82" fill="#e2e8f0" stroke="#334155" stroke-width="1.8"/>' +
      '<rect x="138" y="34" width="44" height="152" fill="none" stroke="#0f766e" stroke-width="1.8" stroke-dasharray="5 3"/>' +
      '<text x="288" y="58" font-size="10.7" font-weight="800" fill="#dc2626">' + esc(t("1. Red fireblock caulk + 6\" metal trim ring", "1. Sellador rojo cortafuego + anillo 6\"", "1. Огнестойкий герметик + кольцо 6\"")) + '</text>' +
      '<text x="288" y="88" font-size="10.7" font-weight="800" fill="#b45309">' + esc(t("2. 2×2 cleats (#10 × 3\" screws into joists)", "2. Listones 2×2 (tornillos #10 × 3\" a vigas)", "2. Бруски 2×2 (саморезы #10 × 3\" в балки)")) + '</text>' +
      '<text x="288" y="118" font-size="10.7" font-weight="800" fill="#0f172a">' + esc(t("3. 3-sided 1×14 box (10-3/8\"×7-5/8\"): height ", "3. Caja 1×14 de 3 lados (10-3/8\"×7-5/8\"): alto ", "3. П-образный короб 1×12: высота ")) + esc(fmtIn(gapIn)) + '</text>' +
      '<text x="288" y="136" font-size="10.1" fill="#334155">' + esc(t("Front + 2 sides return cleanly to wall tile", "Frente + 2 lados cierran contra el azulejo", "Фасад и 2 боковины примыкают к плитке")) + '</text>' +
      '<text x="288" y="164" font-size="10.2" fill="#0f766e">' + esc(t("Paintable caulk at ceiling · 100% silicone at tile", "Acrílico pintable en plafón · Silicón 100% en azulejo", "Акрил у потолка · 100% силикон у плитки")) + '</text>' +
      '<text x="288" y="184" font-size="10.1" fill="#92400e">' + esc(t("Ask owner for exact ceiling-box paint color first", "Pregunta a la dueña el color de pintura antes", "Уточните цвет краски у владельца")) + '</text>' +
    '</svg></div>';
  }

  function renderStepFieldControls(stepNum) {
    if (stepNum === 1) {
      return '<div class="u4h-info-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Live Field Tape & Height Controls", "Controles de Piso y Altura en Obra", "Настройка пола и высоты вытяжки")) + '</div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">' +
          '<button type="button" class="u4h-pill' + (state.bareSubfloor ? " is-active" : "") + '" data-floor-bare="1">' + esc(t("Bare Subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой пол (+3/4\")")) + '</button>' +
          '<button type="button" class="u4h-pill' + (!state.bareSubfloor ? " is-active" : "") + '" data-floor-bare="0">' + esc(t("Finished Floor", "Piso Terminado", "Чистовой пол")) + '</button>' +
          [66, 67, 69, 70].map(function (h) {
            return '<button type="button" class="u4h-pill' + (state.hoodAffIn === h ? " is-active" : "") + '" data-hood-h="' + h + '">' + esc(t("Hood " + h + "\"", "Campana " + h + "\"", "Вытяжка " + h + "\"")) + (h === 67 ? " ★" : "") + '</button>';
          }).join("") +
          [83, 84.5, 86].map(function (bh) {
            return '<button type="button" class="u4h-pill' + (state.hd1BoxBottomIn === bh ? " is-active" : "") + '" data-box-h="' + bh + '">' + esc(t("Box " + bh + "\"", "Caja " + bh + "\"", "Коробка " + bh + "\"")) + '</button>';
          }).join("") +
        '</div></div>';
    }
    if (stepNum === 2) {
      var mem = getMembraneSpec();
      return '<div class="u4h-info-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Select Flat-Roof Membrane & Rafter Check", "Elige Membrana de Azotea y Claro de Vigas", "Выбор мембраны крыши и проверка балок")) + '</div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">' +
          '<button type="button" class="u4h-pill' + (state.membrane === "sbs" ? " is-active" : "") + '" data-mem="sbs">' + esc(t("Modified Bitumen (SBS)", "Bitumen SBS", "Битум SBS")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.membrane === "bur" ? " is-active" : "") + '" data-mem="bur">' + esc(t("Built-Up Tar & Gravel", "Multicapa / Grava", "Битум + гравий")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.membrane === "tpo" ? " is-active" : "") + '" data-mem="tpo">' + esc(t("Single-Ply TPO / EPDM", "TPO / PVC / EPDM", "Мембрана TPO / EPDM")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.rafterClear ? " is-active" : "") + '" data-rafter="1">' + esc(t("Bay Clear", "Claro Libre", "Пролёт чист")) + '</button>' +
          '<button type="button" class="u4h-pill' + (!state.rafterClear ? " is-active" : "") + '" data-rafter="0">' + esc(t("Rafter Hits Plumb", "Viga en Plomada", "Балка на отвесе")) + '</button>' +
        '</div>' +
        '<p style="margin:6px 0 0;font-size:0.86rem;">' + esc(t(mem.flashEn, mem.flashEs, mem.flashEn)) + '</p>' +
      '</div>';
    }
    if (stepNum === 5) {
      return '<div class="u4h-info-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Measured Stainless Cover Top Reach", "Alcance Real de Cubierta Inoxidable", "Высота верха кожуха")) + '</div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">' +
          [110, 112, 114, 117].map(function (c) {
            return '<button type="button" class="u4h-pill' + (state.coverTopAffIn === c ? " is-active" : "") + '" data-cov-h="' + c + '">' + esc(t("Cover " + c + "\" → Box " + fmtIn(122.5 - c), "Cubierta " + c + "\" → Caja " + fmtIn(122.5 - c), "Кожух " + c + "\" → Короб " + fmtIn(122.5 - c))) + '</button>';
          }).join("") +
        '</div></div>';
    }
    return "";
  }

  function renderFullEquipmentAndSuppliesDrawer() {
    var html = '<details class="u4h-card" style="margin-top:12px;padding:10px 14px;">' +
      '<summary style="cursor:pointer;font-weight:800;color:#0f766e;">🧰 ' +
        esc(t("Full Equipment, Tools, Supplies Buy List & Printable PDFs ▾", "Lista Completa de Equipo, Herramientas, Materiales y PDFs ▾", "Полный список инструмента, материалов и PDF ▾")) +
      '</summary>' +
      '<div style="margin-top:10px;">' +
        '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;">' +
          '<a class="u4h-btn is-primary" href="./guided-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("⬇ Dedicated Guided Plan PDF (9 pp)", "⬇ PDF Guía Paso a Paso (9 págs.)", "⬇ Пошаговый PDF (9 стр.)")) + '</a>' +
          '<a class="u4h-btn" href="./builder-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("⬇ Builder Plan PDF (5 pp)", "⬇ PDF Plano de Obra (5 págs.)", "⬇ Строительный PDF (5 стр.)")) + '</a>' +
          '<a class="u4h-btn" href="../kitchen-west-ks4/index.html" style="text-decoration:none;font-size:0.82rem;">' + esc(t("← West Range Wall Plan", "← Plan Muro de Estufa", "← План западной стены")) + '</a>' +
          '<a class="u4h-btn" href="../../documents/manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("Zephyr Hood Manual", "Manual Campana Zephyr", "Инструкция Zephyr")) + '</a>' +
          '<a class="u4h-btn" href="../../documents/manuals/Viking-VGCC5304BSS-Installation-Manual.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("Viking Range Manual", "Manual Estufa Viking", "Инструкция Viking")) + '</a>' +
        '</div>' +
        '<h3 class="u4h-section-title" style="margin:0 0 6px;">' + esc(t("1. Supplies to Buy (Sized for 121-1/2\" Ceiling + 66\" Attic + Tall Roof Cone)", "1. Materiales a Comprar (Plafón 121-1/2\" + Ático 66\" + Cono Alto)", "1. Материалы к покупке")) + '</h3>' +
        '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
          '<th>' + esc(t("Supply Item", "Material", "Материал")) + '</th>' +
          '<th>' + esc(t("Specification", "Especificación", "Спецификация")) + '</th>' +
          '<th>' + esc(t("Buy Quantity", "Cantidad", "Кол-во")) + '</th>' +
        '</tr></thead><tbody>';

    SUPPLIES_SCHEDULE.forEach(function (m) {
      html += '<tr><td><strong>' + esc(t(m.en, m.es, m.ru)) + '</strong></td>' +
        '<td>' + esc(t(m.specEn, m.specEs, m.specEn)) + '</td>' +
        '<td><strong>' + esc(t(m.qtyEn, m.qtyEs, m.qtyEn)) + '</strong></td></tr>';
    });

    html += '</tbody></table></div>' +
      '<h3 class="u4h-section-title" style="margin:12px 0 6px;">' + esc(t("2. Equipment & Tools Needed on Site", "2. Equipo y Herramientas Necesarias", "2. Необходимый инструмент")) + '</h3>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>' + esc(t("Equipment / Tool", "Herramienta / Equipo", "Инструмент")) + '</th>' +
        '<th>' + esc(t("Purpose on This Job", "Uso en Esta Instalación", "Назначение")) + '</th>' +
      '</tr></thead><tbody>';

    EQUIPMENT_TOOLS.forEach(function (tl) {
      html += '<tr><td><strong>' + esc(t(tl.en, tl.es, tl.en)) + '</strong></td>' +
        '<td>' + esc(t(tl.useEn, tl.useEs, tl.useEn)) + '</td></tr>';
    });

    html += '</tbody></table></div>' +
      '<h3 class="u4h-section-title" style="margin:12px 0 6px;">' + esc(t("3. Open Items & Already On-Site Notes", "3. Puntos Abiertos y Equipo ya en Obra", "3. Открытые вопросы и наличие на объекте")) + '</h3>' +
      '<ul style="margin:0;padding-left:18px;font-size:0.86rem;">' +
        '<li>' + esc(t("Already on site: Zephyr ZSA-E30AS 30\" hood, 2x10/2x6 wall blocking, and roughed-in 1-gang HD-1 electrical box on Circuit 7.", "Ya en obra: campana Zephyr ZSA-E30AS 30\", refuerzos 2x10/2x6 y caja eléctrica 1-gang HD-1 instalada en Circuito 7.", "На объекте: вытяжка Zephyr 30\", закладные 2x10/2x6 и коробка HD-1 (линия 7).")) + '</li>' +
        '<li>' + esc(t("OPEN — Makeup-air check: run worst-case furnace draft check at HVAC commissioning with hood at 685 CFM.", "ABIERTO — Aire de reposición: verificar tiro del calefactor al comisionar HVAC con campana a 685 CFM.", "ОТКРЫТО — Приточный воздух: проверить тягу печи при вытяжке 685 CFM.")) + '</li>' +
        '<li>' + esc(t("OPEN — Ceiling box paint color & old left-chase duct cap: ask owner for paint shade; measure old duct diameter before capping.", "ABIERTO — Color de caja superior y tapón del ducto viejo izquierdo: confirmar pintura con dueña y medir diámetro viejo.", "ОТКРЫТО — Цвет короба у потолка и заглушка старого канала слева.")) + '</li>' +
      '</ul>' +
      '</div></details>';
    return html;
  }

  function getSteps() {
    var collarMark = tapeMark(state.hoodAffIn + 10.75);
    var hoodMark = tapeMark(state.hoodAffIn);
    var mem = getMembraneSpec();
    var boxCut = fmtIn(Math.max(2, 121.5 - state.coverTopAffIn) + 1.0);

    return [
      {
        num: 1,
        pillEn: "1. Plumb & Whip",
        pillEs: "1. Plomada y Cable",
        pillRu: "1. Отвес и кабель",
        badgeEn: "STEP 1 OF 5 · WALL PREP, HOOD HANG & PLUMB LINE",
        badgeEs: "PASO 1 DE 5 · COLGAR CAMPANA, CABLEADO Y PLOMADA",
        badgeRu: "ШАГ 1 ИЗ 5 · НАВЕСКА ВЫТЯЖКИ, КАБЕЛЬ И ОТВЕС",
        titleEn: "Hang Hood, Connect Circuit 7 Whip First & Plumb 6\" Hole",
        titleEs: "Colgar Campana, Conectar Látigo Eléctrico y Plomear Hoyo 6\"",
        titleRu: "Навеска вытяжки, подключение кабеля линии 7 и отвес 6\"",
        svgFn: buildStep1PlumbSvg,
        whereEn: "Facing west at the range wall: south step corner is 0\" on left, hood center is 33\".",
        whereEs: "Mirando al oeste frente a la estufa: esquina sur es 0\" a tu izquierda, centro a 33\".",
        whereRu: "Лицом на запад к стене плиты: южный угол 0\" слева, ось вытяжки 33\".",
        grabRows: [
          { key: t("Tools", "Herramienta", "Инструмент"), val: t("25-ft tape, plumb bob, 8-ft ladder, drill/driver", "Cinta 25 pies, plomada, escalera 8 pies, taladro", "Рулетка 25 футов, отвес, стремянка, шуруповёрт"), tag: t("Equip", "Equipo", "Инстр.") },
          { key: t("Hood & Screws", "Campana", "Вытяжка"), val: t("Zephyr ZSA-E30AS on tile at " + hoodMark + " bottom", "Zephyr ZSA-E30AS sobre azulejo a " + hoodMark, "Zephyr ZSA-E30AS на высоте " + hoodMark), tag: t("On site", "En obra", "На месте") },
          { key: t("Circuit 7 Whip", "Circuito 7", "Линия 7"), val: t("90° whip from roughed-in 1-gang box at 35-1/4\"", "Látigo 90° desde caja 1-gang instalada a 35-1/4\"", "Кабель 90° из коробки 1-gang на 35-1/4\""), tag: "15A AFCI" }
        ],
        actions: [
          {
            id: "he_s1_1",
            en: "Measure roughed-in 1-gang box bottom, then mount Zephyr hood at " + hoodMark + " onto wood blocking.",
            es: "Mide la base de la caja 1-gang instalada y fija la campana Zephyr a " + hoodMark + " en los refuerzos.",
            ru: "Замерьте низ коробки 1-gang и закрепите вытяжку Zephyr на отметке " + hoodMark + "."
          },
          {
            id: "he_s1_2",
            en: "With Circuit 7 locked OFF, connect the 90-degree whip into the hood top box BEFORE setting 6\" pipe.",
            es: "Con Circuito 7 bloqueado APAGADO, conecta el látigo de 90° en la campana ANTES de poner el tubo 6\".",
            ru: "Отключив автомат 7, подключите ввод 90° к вытяжке ДО установки трубы 6\"."
          },
          {
            id: "he_s1_3",
            en: "Drop a plumb bob through the existing 6\" ceiling hole to the " + collarMark + " collar and mark the attic roof deck.",
            es: "Baja plomada por el hoyo de 6\" del plafón al cuello (" + collarMark + ") y marca el techo dentro del ático.",
            ru: "Опустите отвес через отверстие 6\" в потолке к патрубку (" + collarMark + ") и отметьте крышу."
          }
        ],
        guardEn: "Never cut a second ceiling hole, and never set the 6\" pipe before wiring the top hood box.",
        guardEs: "No cortes otro hoyo en el plafón ni instales el tubo de 6\" antes de conectar el cable eléctrico.",
        guardRu: "Не режьте второе отверстие в потолке и не ставьте трубу 6\" до подключения питания.",
        checkEn: "Hood mounted solid, Circuit 7 whip landed, and plumb mark verified on roof deck above 66\" attic.",
        checkEs: "Campana firme, látigo del Circuito 7 conectado y plomada marcada sobre el techo del ático de 66\".",
        checkRu: "Вытяжка закреплена, питание подключено, точка отвеса отмечена на настиле крыши."
      },
      {
        num: 2,
        pillEn: "2. Roof Cut",
        pillEs: "2. Corte Azotea",
        pillRu: "2. Вырез крыши",
        badgeEn: "STEP 2 OF 5 · FLAT-ROOF SETBACKS, MEMBRANE & 6-1/2\" CUT",
        badgeEs: "PASO 2 DE 5 · RETIROS, MEMBRANA Y CORTE DE 6-1/2\" EN AZOTEA",
        badgeRu: "ШАГ 2 ИЗ 5 · ОТСТУПЫ, МЕМБРАНА И ВЫРЕЗ КРЫШИ 6-1/2\"",
        titleEn: "Verify Roof Clearances, Match Membrane & Cut 6-1/2\" Hole",
        titleEs: "Verificar Retiros, Igualar Membrana y Cortar Hoyo de 6-1/2\"",
        titleRu: "Проверка отступов, подбор прохода под мембрану и вырез 6-1/2\"",
        svgFn: buildStep2RoofCutSvg,
        whereEn: "Inside the 66\" clear attic and on the flat roof directly over the kitchen west wall in dry weather.",
        whereEs: "Dentro del ático libre de 66\" y sobre la azotea plana encima del muro oeste, solo en clima seco.",
        whereRu: "На чердаке (66\") и на плоской крыше над западной стеной кухни в сухую погоду.",
        grabRows: [
          { key: t("Cutting Tools", "Corte", "Инструмент"), val: t("Drill with long locator bit, 6-1/2\" hole saw, safety gear", "Taladro con broca guía larga, sierra 6-1/2\", equipo seguridad", "Длинное сверло, коронка 6-1/2\", СИЗ"), tag: t("Equip", "Equipo", "Инстр.") },
          { key: t("Tall Flashing", "Cono Alto", "Фартук"), val: t("8\"–12\" tall-cone flat-roof jack for " + mem.labelEn, "Cono alto 8\"–12\" para " + mem.labelEs, "Высокий проход 8\"–12\" под мембрану"), tag: t("1 kit", "1 pieza", "1 компл.") },
          { key: t("Prep Cleaner", "Limpieza", "Очистка"), val: t("Roof membrane cleaner, trowel, utility knife & rags", "Limpiador de membrana, llana, navaja y trapos", "Очиститель мембраны, шпатель, нож"), tag: t("Roofer", "Techador", "Кровля") }
        ],
        actions: [
          {
            id: "he_s2_1",
            en: "Confirm owner release, dry weather, 3 ft lot and window setback, and 10 ft air-intake clearance.",
            es: "Confirma autorización, clima seco, 3 pies a linderos o ventanas y 10 pies a tomas de aire.",
            ru: "Проверьте разрешение, сухую погоду, отступ 3 фута от границ/окон и 10 футов от воздухозабора."
          },
          {
            id: "he_s2_2",
            en: "Match the 8\"–12\" tall-cone flat-roof flashing base and sealant to the existing roof membrane.",
            es: "Verifica que la base del cono alto de 8\"–12\" y el sellador correspondan a la membrana actual.",
            ru: "Подберите фланец высокого конуса 8\"–12\" и герметик точно под тип кровельной мембраны."
          },
          {
            id: "he_s2_3",
            en: "Cut one clean 6-1/2\" round roof opening centered between rafters and prep 18\" of surrounding membrane.",
            es: "Corta un hoyo redondo limpio de 6-1/2\" centrado entre vigas y limpia 18\" alrededor en la membrana.",
            ru: "Вырежьте круглое отверстие 6-1/2\" строго между балками и очистите 18\" мембраны вокруг."
          }
        ],
        guardEn: "Never cut a roof rafter and do not mount the roof cap yet; the straight 6\" pipe comes up first.",
        guardEs: "Nunca cortes una viga del techo ni instales el gorro todavía; el tubo recto de 6\" sube primero.",
        guardRu: "Не подрезайте балки крыши и не ставьте колпак до подъёма прямой трубы 6\".",
        checkEn: "Clean 6-1/2\" opening cut between rafters in dry weather, old left-chase duct untouched.",
        checkEs: "Abertura limpia de 6-1/2\" entre vigas en seco, dejando desconectado el ducto viejo izquierdo.",
        checkRu: "Чистый вырез 6-1/2\" между балками готов, старый левый канал не затронут."
      },
      {
        num: 3,
        pillEn: "3. Straight 6\" Pipe",
        pillEs: "3. Tubo Recto 6\"",
        pillRu: "3. Труба 6\"",
        badgeEn: "STEP 3 OF 5 · STRAIGHT 6\" 26-GAUGE PIPE & ATTIC STRAPPING",
        badgeEs: "PASO 3 DE 5 · TUBO RECTO 6\" CALIBRE 26 Y SOPORTE EN ÁTICO",
        badgeRu: "ШАГ 3 ИЗ 5 · ПРЯМАЯ ТРУБА 6\" И КРЕПЛЕНИЕ НА ЧЕРДАКЕ",
        titleEn: "Send Straight 6\" Pipe Up Through Roof & Strap in Attic",
        titleEs: "Subir Tubo Recto de 6\" por la Azotea y Fijar en el Ático",
        titleRu: "Подъём прямой трубы 6\" через крышу и крепление на чердаке",
        svgFn: buildStep3PipeSvg,
        whereEn: "Two-person pass: one guiding on the kitchen ladder at 33\", one receiving on walk-boards in the 66\" attic.",
        whereEs: "Entre dos personas: una guiando en escalera a 33\" y otra recibiendo sobre tablón en el ático de 66\".",
        whereRu: "Работа вдвоём: один направляет у вытяжки (33\"), второй принимает на настиле чердака (66\").",
        grabRows: [
          { key: t("6\" Rigid Pipe", "Tubo Rígido 6\"", "Труба 6\""), val: t("26-gauge smooth galvanized sticks (0 elbows) + couplings", "Tramos lisos galvanizados cal. 26 (0 codos) + coples", "Гладкая оцинкованная труба 26-ga (без колен)"), tag: t("3 × 5-ft + 2", "3 × 5' + 2", "3 × 5 фт") },
          { key: t("Tape & Mastic", "Cinta y Mástique", "Герметизация"), val: t("UL 181 foil tape + UL 181 duct mastic + #8 × 1/2\" screws", "Cinta aluminio UL 181 + mástique UL 181 + pijas #8 × 1/2\"", "Лента UL 181 + мастика UL 181 + саморезы 1/2\""), tag: t("1 roll + 1 qt", "1 rollo + 1 qt", "1 рул. + 1 л") },
          { key: t("Strap & Tools", "Fleje y Herram.", "Крепёж и инстр."), val: t("1-1/2\" strap, #10 × 1-1/2\" wood screws, snips, crimper, squeegee", "Fleje 1-1/2\", tornillos #10 × 1-1/2\", tijeras, engargoladora", "Лента 1-1/2\", саморезы 1-1/2\", ножницы, гофратор"), tag: t("25-ft roll", "Rollo 25 pies", "25 футов") }
        ],
        actions: [
          {
            id: "he_s3_1",
            en: "Push bottom 5-ft 26-gauge section up from kitchen onto hood collar (check damper flaps clear 1/2\" screws, then tape & mastic).",
            es: "Sube el tramo inferior de 5 pies desde la cocina al cuello de campana (revisa compuertas libres de pijas 1/2\", cinta y mástique).",
            ru: "Соберите три 5-футовые трубы гофрированным концом ВНИЗ к вытяжке."
          },
          {
            id: "he_s3_2",
            en: "Push pipe 14\"–18\" above roof, seat on hood collar, verify 1/2\" screws clear damper flaps, and foil-tape + mastic seams.",
            es: "Sube el tubo 14\"–18\" sobre la azotea, asienta en el cuello, revisa compuertas y sella con cinta UL 181 y mástique.",
            ru: "Выведите трубу на 14\"–18\" выше крыши, посадите на патрубок, проверьте заслонки и проклейте швы UL 181."
          },
          {
            id: "he_s3_3",
            en: "Strap pipe to ceiling joist and roof rafter sides with 1-1/2\" strap and #10 × 1-1/2\" wood screws.",
            es: "Asegura el tubo al costado de vigas inferiores y superiores con fleje de 1-1/2\" y tornillos #10 × 1-1/2\".",
            ru: "Закрепите трубу лентой 1-1/2\" к боковинам потолочных и кровельных балок саморезами 1-1/2\"."
          }
        ],
        guardEn: "Never use cloth tape or flex duct, and never drive any screw upward into the flat-roof sheathing.",
        guardEs: "Nunca uses cinta gris de tela ni ducto flexible, ni atornilles hacia arriba contra la cubierta del techo.",
        guardRu: "Запрещены тканевый скотч, гофра и вкручивание саморезов снизу в настил крыши.",
        checkEn: "Straight 6\" pipe seated airtight, hood damper flaps flip freely, top projects 14\"–18\" above roof.",
        checkEs: "Tubo recto de 6\" sellado, compuertas de campana abren libres y punta sobresale 14\"–18\" arriba.",
        checkRu: "Прямая труба 6\" герметична, клапаны свободны, верх выступает на 14\"–18\" над крышей."
      },
      {
        num: 4,
        pillEn: "4. Tall Cone & Cap",
        pillEs: "4. Cono y Gorro",
        pillRu: "4. Конус и колпак",
        badgeEn: "STEP 4 OF 5 · TALL FLAT-ROOF FLASHING, STORM COLLAR & GOOSENECK CAP",
        badgeEs: "PASO 4 DE 5 · CONO ALTO 8\"–12\", COLLARÍN Y GORRO CUELLO DE GANSO",
        badgeRu: "ШАГ 4 ИЗ 5 · ВЫСОКИЙ ПРОХОД 8\"–12\", ШТОРМОВОЙ ХОМУТ И ОГОЛОВОК",
        titleEn: "Flash 8\"–12\" Tall Cone, Clamp Storm Collar, Set Cap & Test",
        titleEs: "Integrar Cono Alto 8\"–12\", Collarín, Gorro Alto 6\" y Probar",
        titleRu: "Монтаж конуса 8\"–12\", штормового хомута, высокого оголовка 6\" и тест",
        svgFn: buildStep4FlashingCapSvg,
        whereEn: "On the flat roof above the kitchen west wall (licensed roofer bonds membrane) plus attic check below.",
        whereEs: "En la azotea plana sobre la cocina oeste (techador sella membrana) con revisión simultánea en ático.",
        whereRu: "На плоской крыше над западной стеной кухни и контроль снизу с чердака.",
        grabRows: [
          { key: t("Tall Flashing", "Cono + Sellador", "Конус"), val: t("8\"–12\" tall-cone flat-roof jack + compatible roof sealant", "Cono alto 8\"–12\" para azotea plana + sellador compatible", "Высокий проход 8\"–12\" + кровельный герметик"), tag: t("1 + 2 tubes", "1 + 2 tubos", "1 + 2 тубы") },
          { key: t("Collar & Cap", "Collarín y Gorro", "Хомут и колпак"), val: t("6\" storm collar + raised 6\" metal gooseneck damper cap", "Collarín 6\" + gorro metálico cuello de ganso 6\" con compuerta", "Штормовой хомут 6\" + высокий оголовок 6\" с клапаном"), tag: t("12\"–18\" clear", "12\"–18\" libre", "12\"–18\" над крышей") },
          { key: t("Roofing Gear", "Equipo Azotea", "Инструмент"), val: t("Roofing trowel, caulk gun, tin snips, nut driver & garden hose", "Llana, pistola calafateo, tijeras lámina y manguera de prueba", "Шпатель, пистолет, ножницы и шланг для теста"), tag: t("Equip", "Equipo", "Инстр.") }
        ],
        actions: [
          {
            id: "he_s4_1",
            en: "Slide the 8\"–12\" tall flashing cone down over the 6\" pipe and bond its flange watertight into the roof membrane.",
            es: "Desliza el cono alto de 8\"–12\" sobre el tubo de 6\" e integra su brida herméticamente en la membrana.",
            ru: "Наденьте высокий конус 8\"–12\" сверху на трубу 6\" и герметично вклейте фланец в мембрану крыши."
          },
          {
            id: "he_s4_2",
            en: "Trim pipe to cap-throat height, clamp the 6\" storm collar 1/4\" above the cone, and caulk its top lip.",
            es: "Recorta el tubo a medida, aprieta el collarín 1/4\" arriba del cono y sella su borde superior.",
            ru: "Подрежьте трубу по высоте, затяните штормовой хомут на 1/4\" выше конуса и загерметизируйте верх."
          },
          {
            id: "he_s4_3",
            en: "Fasten the raised 6\" metal gooseneck damper cap (12\"–18\" clear above roof), hose-test roof, and test all 3 fan speeds.",
            es: "Fija el gorro metálico alto de 6\" (12\"–18\" libre sobre azotea), haz prueba de agua y prueba las 3 velocidades.",
            ru: "Установите высокий оголовок 6\" (12\"–18\" над крышей), пролейте водой и проверьте все 3 скорости вытяжки."
          }
        ],
        guardEn: "Never use a squat 3\"–5\" shingle cap or plastic cap on a flat roof; verify attic rafters stay bone-dry.",
        guardEs: "Nunca uses gorro bajo de 3\"–5\" ni de plástico en azotea plana; confirma vigas secas en el ático.",
        guardRu: "Не ставьте низкий скатный или пластиковый колпак на плоскую крышу; проверьте сухость стропил.",
        checkEn: "Attic framing stays bone-dry under hose test, strong 685 CFM exhaust outdoors, quiet damper drop.",
        checkEs: "Ático seco tras prueba de agua, flujo firme de 685 CFM afuera y cierre suave de compuertas.",
        checkRu: "Чердак сухой после пролива, мощный выброс 685 CFM наружу, тихое закрытие клапана."
      },
      {
        num: 5,
        pillEn: "5. Firestop & Box",
        pillEs: "5. Sello y Caja",
        pillRu: "5. Огнезащита и короб",
        badgeEn: "STEP 5 OF 5 · CEILING FIRESTOP & 3-SIDED 1×12 PAINTED WOOD BOX",
        badgeEs: "PASO 5 DE 5 · CORTAFUEGO EN PLAFÓN Y CAJA PINTADA DE 3 LADOS",
        badgeRu: "ШАГ 5 ИЗ 5 · ОГНЕЗАЩИТА ПОТОЛКА И П-ОБРАЗНЫЙ КОРОБ 1×12",
        titleEn: "Firestop 121-1/2\" Ceiling & Fit 3-Sided Painted Ceiling Box",
        titleEs: "Sellar Plafón con Cortafuego e Instalar Caja Pintada de 3 Lados",
        titleRu: "Огнезащита потолка 121-1/2\" и монтаж П-образного короба 1×12",
        svgFn: buildStep5CeilingBoxSvg,
        whereEn: "On the 8-ft ladder at the top of the kitchen west wall (110\" to 121-1/2\" above finished floor).",
        whereEs: "Sobre la escalera en la parte alta del muro oeste (110\" a 121-1/2\" sobre piso terminado).",
        whereRu: "На стремянке у верха западной стены кухни (от 110\" до потолка 121-1/2\").",
        grabRows: [
          { key: t("Firestop", "Cortafuego", "Огнезащита"), val: t("Red fireblock caulk + 6\" sheet-metal ceiling trim collar", "Sellador rojo cortafuego + anillo metálico de 6\" para plafón", "Огнестойкий герметик + потолочное кольцо 6\""), tag: t("2 tubes + 1", "2 tubos + 1", "2 тубы + 1") },
          { key: t("3-Sided Box", "Caja 3 Lados", "П-короб"), val: t("1×14 × 6-ft primed pine (10-3/8\"×7-5/8\", rip " + boxCut + ") + 2×2 × 8-ft cleat", "Pino 1×14 × 6 pies (10-3/8\"×7-5/8\", alto " + boxCut + ") + listón 2×2 × 8 pies", "Сосна 1×12 (высота " + boxCut + ") + брусок 2×2"), tag: boxCut },
          { key: t("Finish Kit", "Acabado", "Отделка"), val: t("#10 × 3\" cleat screws, 18-ga brads, miter saw, caulk & 100% silicone", "Tornillos #10 × 3\", clavos cal. 18, ingleteadora, acrílico y silicón", "Саморезы 3\", шпильки 18-ga, торцовка, акрил и силикон"), tag: t("Equip+Sup", "Equipo+Mat", "Набор") }
        ],
        actions: [
          {
            id: "he_s5_1",
            en: "Seal the 121-1/2\" ceiling gap around the 6\" pipe with red fireblock caulk and fit the 6\" metal trim ring.",
            es: "Sella la holgura del plafón (121-1/2\") alrededor del tubo de 6\" con cortafuego rojo y coloca el anillo de 6\".",
            ru: "Заполните зазор в потолке 121-1/2\" вокруг трубы 6\" огнестойким герметиком и поставьте кольцо 6\"."
          },
          {
            id: "he_s5_2",
            en: "Mount stainless covers, tape ceiling gap + 1\" lap (" + boxCut + "), and screw 2×2 cleats to joists with #10 × 3\" screws.",
            es: "Instala cubiertas inoxidables, mide hueco + 1\" (" + boxCut + ") y atornilla listones 2×2 a vigas con #10 × 3\".",
            ru: "Поднимите кожух, замерьте зазор (" + boxCut + ") и закрепите бруски 2×2 к балкам саморезами #10 × 3\"."
          },
          {
            id: "he_s5_3",
            en: "Prime all 6 faces, nail 3-sided 1×14 box, fill & caulk ceiling BEFORE final paint, then run 100% silicone at tile last.",
            es: "Imprima 6 caras, clava caja 1×14 de 3 lados, resana y sella plafón ANTES de pintar, y aplica silicón 100% al azulejo al final.",
            ru: "Установите окрашенный П-образный короб 1×12 впритык к плитке; акрил у потолка, 100% силикон у плитки."
          }
        ],
        guardEn: "Ask the owner for the exact ceiling-box paint shade before topcoating; use 2×4 attic backer if joists miss.",
        guardEs: "Pregunta a la dueña el tono exacto de pintura antes de pintar; pon respaldo 2×4 en ático si no hay viga.",
        guardRu: "Уточните цвет краски у владельца до покраски; добавьте закладную 2×4 на чердаке мимо балок.",
        checkEn: "Ceiling firestopped, 3-sided collar flush against ceiling and wall tile, stainless cover serviceable.",
        checkEs: "Plafón sellado contra fuego, caja de 3 lados limpia contra plafón y azulejo, cubierta desmontable.",
        checkRu: "Потолок герметизирован, П-образный короб плотно примыкает к потолку и плитке."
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

  function renderSingleStep(st, idx, total) {
    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">' +
      '<div class="u4h-card-head"><div>' +
        '<div style="font-size:0.78rem;font-weight:700;color:#0f766e;margin-bottom:3px;">' + esc(t(st.badgeEn, st.badgeEs, st.badgeRu)) + '</div>' +
        '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
      '</div></div>' +
      st.svgFn() +
      renderStepFieldControls(st.num) +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:10px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Stand", "Dónde Pararte", "Рабочая зона")) + '</div>' +
        '<div style="margin:2px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<div class="u4h-info-title">' + esc(t("Equipment & Supplies for This Step", "Equipo y Materiales de Este Paso", "Инструмент и материалы шага")) + '</div>' +
        renderKvRows(st.grabRows) +
      '</div>' +
      '<div data-crew-slot="actions" style="margin-top:12px;">' +
        '<h3 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Steps in Order", "Pasos en Orden", "Пошагово")) + '</h3>';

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
      holdEl.innerHTML = '<strong>' + esc(t("Pre-Cut Hold:", "Espera Antes de Cortar:", "Проверка до резки:")) + '</strong> ' +
        esc(t("Wait for owner release, dry weather, plumb check across 66\" attic, and makeup-air check before cutting flat roof.",
              "Espera autorización, clima seco, verificación de plomada en ático de 66\" y revisión de aire antes de abrir azotea.",
              "Дождитесь разрешения владельца, сухой погоды и проверки отвеса через чердак 66\" до резки крыши."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));

    var datumBar = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Route:", "Ruta:", "Маршрут:")) + '</strong> ' +
        esc(t("Straight 6\" rigid pipe (0 elbows) · 66\" attic · 8\"–12\" tall cone + gooseneck cap",
              "Tubo recto 6\" (0 codos) · Ático 66\" · Cono alto 8\"–12\" + gorro cuello de ganso",
              "Прямая труба 6\" (без колен) · Чердак 66\" · Высокий конус 8\"–12\" + оголовок")) +
      '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & PDFs ▾", "Opciones y PDFs ▾", "Опции и PDF ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 5 Steps", "Ver los 5 Pasos", "Все 5 шагов")) + '</button>' +
          '<a class="u4h-btn is-primary" href="./guided-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Guided Plan PDF", "⬇ PDF Guía", "⬇ Пошаговый PDF")) + '</a>' +
          '<a class="u4h-btn" href="./builder-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Builder PDF", "⬇ PDF Obra", "⬇ Строит. PDF")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Hood Vent & Flat-Roof Penetration Plan (Steps 1–5)", "Ventilación de Campana y Salida por Azotea Plana (Pasos 1–5)", "Вытяжка кухни и проход плоской крыши (Шаги 1–5)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered hood vent steps">' +
        steps.map(function (s, i) {
          var act = !state.showAll && i === idx;
          return '<button type="button" role="tab" aria-selected="' + (act ? "true" : "false") + '" class="u4h-pill' + (act ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var body = "";
    if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderFullEquipmentAndSuppliesDrawer();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length) + renderFullEquipmentAndSuppliesDrawer();
    }

    host.innerHTML = datumBar + headerCard + body;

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
        summary: "Kitchen Hood Vent & Flat-Roof Penetration Plan · Step " + cur.num + "/5: " + cur.titleEn
      });
    }
  }

  function syncFromHash() {
    var h = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(h.indexOf("=") >= 0 ? h : (h ? "step=" + h : ""));
    var raw = String(hp.get("step") || "").toLowerCase();
    var n = parseInt(raw.replace(/^step-?/, ""), 10);
    if (!isNaN(n) && n >= 1 && n <= 5) { state.stepIdx = n - 1; return true; }
    return false;
  }

  window.U4PLAN = {
    getState: function () {
      var steps = getSteps();
      var cur = steps[state.stepIdx] || steps[0];
      return {
        ok: true,
        planId: "kitchen-hood-exhaust",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: "step-" + cur.num,
        membrane: state.membrane,
        hoodAffIn: state.hoodAffIn,
        summary: "Kitchen Hood Vent & Flat-Roof Penetration Plan · Step " + cur.num + "/5 (" + cur.titleEn + ")"
      };
    },
    setLang: function (l) { state.lang = normLang(l); render(); },
    getLang: function () { return state.lang; },
    applyLiveData: applyLiveHoodData
  };

  window.U4PlanControl = {
    showView: function (args) {
      if (args && args.step) {
        var n = parseInt(String(args.step).replace(/\D+/g, ""), 10);
        if (!isNaN(n) && n >= 1 && n <= 5) { state.stepIdx = n - 1; }
      }
      render();
      return window.U4PLAN.getState();
    },
    applyLiveData: applyLiveHoodData,
    reloadLiveData: function (truth) {
      if (truth && truth.data) return applyLiveHoodData(truth.data, truth.meta, truth);
      return false;
    },
    getState: function () { return window.U4PLAN.getState(); }
  };

  function boot() {
    loadProgress();
    var sp = new URLSearchParams(window.location.search || "");
    if (sp.get("lang")) state.lang = normLang(sp.get("lang"));
    syncFromHash();

    if (window.U4PlanNav && document.getElementById("u4hTopbar")) {
      window.U4PlanNav.init({
        planId: "kitchen-hood-exhaust",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveHoodData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "kitchen-hood-exhaust",
        room: "kitchen",
        titleEn: "Hood Vent & Flat-Roof Penetration Plan",
        titleEs: "Ventilación de Campana y Salida por Azotea Plana",
        titleRu: "Вытяжка кухни и проход плоской крыши",
        getContext: function () { return window.U4PLAN.getState().summary; }
      });
    }

    window.addEventListener("hashchange", function () { if (syncFromHash()) render(); });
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
        var b = ev.target.closest("[data-step-idx],[data-floor-bare],[data-hood-h],[data-box-h],[data-mem],[data-rafter],[data-cov-h],[data-huddle],[data-show-all]");
        if (!b) return;
        if (b.hasAttribute("data-step-idx")) {
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
          window.scrollTo(0, 0);
        } else if (b.hasAttribute("data-floor-bare")) {
          state.bareSubfloor = b.getAttribute("data-floor-bare") === "1";
          saveProgress();
        } else if (b.hasAttribute("data-hood-h")) {
          state.hoodAffIn = parseFloat(b.getAttribute("data-hood-h")) || 67;
          saveProgress();
        } else if (b.hasAttribute("data-box-h")) {
          state.hd1BoxBottomIn = parseFloat(b.getAttribute("data-box-h")) || 83;
          saveProgress();
        } else if (b.hasAttribute("data-mem")) {
          state.membrane = b.getAttribute("data-mem") || "sbs";
          saveProgress();
        } else if (b.hasAttribute("data-rafter")) {
          state.rafterClear = b.getAttribute("data-rafter") === "1";
          saveProgress();
        } else if (b.hasAttribute("data-cov-h")) {
          state.coverTopAffIn = parseFloat(b.getAttribute("data-cov-h")) || 114;
          saveProgress();
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.showAll = !state.showAll;
        }
        render();
      });
    }
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
