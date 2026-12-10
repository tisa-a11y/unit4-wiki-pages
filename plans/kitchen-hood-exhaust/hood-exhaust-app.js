(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — DEDICATED KITCHEN HOOD VENT & FLAT-ROOF PENETRATION INTERACTIVE PLAN
   * Built directly from the R4 Dedicated Guided Plan (`guided-en.html/pdf`).
   * Hydrates live from U4PlanNav.loadPlanTruth("kitchen-hood-exhaust") ->
   *   content/data/kitchen-hood-exhaust-plan-data.json (?live_refresh=1 supported).
   *
   * 5 Focused Physical Steps (Straight-Up 6" 26-Gauge Pipe · 0 Elbows):
   *   Step 1: Upper Chimney Bracket, Hang Hood, Wire Circuit 7 Whip First & Plumb
   *   Step 2: Flat-Roof Clearances, Membrane Match & 6-1/2" Roof Cut
   *   Step 3: Build Pipe One Section at a Time + Flat 2x4 Attic Blocks + Pre-Cut Top Stick
   *   Step 4: Slide 8"-12" Tall Flashing Cone, Trim to Cone+4", Storm Collar, Cap & Test
   *   Step 5: Red Fireblock Caulk, Covers & 3-Sided 1x14 Pine Box on Four 2x2 Corner Cleats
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
    coneHeightIn: 10,
    coverTopAffIn: 114,
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261209-hood-exhaust-r4",
    liveSource: "seed"
  };

  var SUPPLIES_SCHEDULE = [
    {
      en: "6\" × 5-ft smooth rigid 26-gauge galvanized duct pipe",
      es: "Tubo rígido liso galvanizado calibre 26 de 6\" × 5 pies",
      ru: "Гладкая оцинкованная труба 6\" × 5 футов (26-gauge)",
      specEn: "Straight snap-lock steel pipe; pre-cut top stick, crimped ends point down",
      specEs: "Tubo recto con costura; recortar tramo superior, corrugado hacia abajo",
      qtyEn: "3 sticks of 5 ft (15 ft)",
      qtyEs: "3 tramos de 5 pies (15 pies)",
      steps: [3]
    },
    {
      en: "6\" galvanized round crimped connector sleeves (couplings)",
      es: "Coples conectores redondos galvanizados corrugados de 6\"",
      ru: "Соединительные муфты 6\" из оцинкованной стали",
      specEn: "26-gauge male-crimped connector sleeves (1-1/2\" overlap each side)",
      specEs: "Coples calibre 26 (traslape de 1-1/2\" por lado)",
      qtyEn: "2 connector sleeves",
      qtyEs: "2 coples conectores",
      steps: [3]
    },
    {
      en: "8\"–12\" tall-cone flat-roof pipe flashing + roof sealant",
      es: "Tapajuntas de cono alto 8\"–12\" para azotea plana + sellador",
      ru: "Высокий кровельный проход 8\"–12\" для плоской крыши + герметик",
      specEn: "Recommended >=8\" vertical cone matched to flat-roof surface",
      specEs: "Cono recomendado >=8\" de altura compatible con la membrana",
      qtyEn: "1 tall flashing + 2 tubes sealant",
      qtyEs: "1 cono alto + 2 tubos sellador",
      steps: [2, 4]
    },
    {
      en: "6\" storm collar + raised 6\" metal gooseneck damper cap",
      es: "Collarín de tormenta 6\" + gorro cuello de ganso 6\" con compuerta",
      ru: "Штормовой хомут 6\" + высокий металлический колпак 6\" с клапаном",
      specEn: "Recommended metal cap rated 685 CFM, damper & pest screen, 12\"–18\" clear",
      specEs: "Gorro metálico recomendado 685 CFM con compuerta y malla, 12\"–18\" libre",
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
      en: "1-1/2\" galvanized hanger strap + sheet-metal & wood strap screws",
      es: "Fleje galvanizado perforado 1-1/2\" + pijas para lámina y fleje",
      ru: "Монтажная оцинкованная лента 1-1/2\" + саморезы",
      specEn: "#8 × 1/2\" pan-head duct screws + #10 × 1-1/2\" wood strap screws",
      specEs: "Pijas #8 × 1/2\" para ducto + tornillos #10 × 1-1/2\" para fleje en vigas",
      qtyEn: "25-ft roll + 1 box each screw",
      qtyEs: "Rollo 25 pies + 1 caja c/tornillo",
      steps: [3, 4]
    },
    {
      en: "Red fireblock penetration caulk (121-1/2\" ceiling seal)",
      es: "Sellador rojo cortafuego para paso en plafón de 121-1/2\"",
      ru: "Красный огнестойкий герметик для прохода потолка 121-1/2\"",
      specEn: "ASTM E814 listed red sealant around 6\" pipe (no metal trim ring under cleats)",
      specEs: "Sellador rojo listado al ras en plafón (sin anillo metálico bajo listones)",
      qtyEn: "2 tubes (10 oz) fireblock caulk",
      qtyEs: "2 tubos (10 oz) cortafuego",
      steps: [5]
    },
    {
      en: "3-sided ceiling box 1×14 pine, four 2×2 corner cleats, 2×4 attic blocks & finish kit",
      es: "Pino 1×14 para caja de 3 lados, 4 tacos 2×2 en esquinas, bloqueo 2×4 y acabado",
      ru: "Доска сосны 1×14 для П-образного короба, 4 угловых бруска 2×2, блоки 2×4 и крепёж",
      specEn: "1×14 × 6-ft primed pine + 2×2 × 4-ft + 2×4 × 8-ft + #10 × 3-1/2\" wood screws + galvanized 16-ga × 1-3/4\" & 18-ga × 1-1/2\" nails + glue, 1 qt primer, caulk & 100% silicone",
      specEs: "Pino 1×14 × 6 pies + 2×2 × 4 pies + 2×4 × 8 pies + tornillos #10 × 3-1/2\" + clavos galv. cal. 16 y cal. 18 + pegamento, 1 cuarto primer, acrílico y silicón 100%",
      qtyEn: "1 board 1×14 + 2×2 + 2×4 + 3-1/2\" screws & finish kit",
      qtyEs: "1 tabla 1×14 + 2×2 + 2×4 + tornillos 3-1/2\" y kit",
      steps: [3, 5]
    }
  ];

  var EQUIPMENT_TOOLS = [
    {
      en: "Plumb bob with string (plus vertical plumb-dot laser) & 25-ft tape",
      es: "Plomada con hilo (o láser vertical de punto) y cinta de 25 pies",
      useEn: "Hangs down from 6\" ceiling hole to 33\" collar, then hangs from attic roof deck (or laser up) to mark roof",
      useEs: "Cuelga del plafón al cuello de 33\" y desde la cubierta del ático (o láser arriba) para marcar corte"
    },
    {
      en: "8-ft fiberglass step ladder, attic walk-board & headlamp",
      es: "Escalera de 8 pies, tablón para ático y lámpara frontal",
      useEn: "Safe reach to 121-1/2\" ceiling and across joists off 24\" hallway-hatch attic walkway",
      useEs: "Alcance seguro al plafón de 121-1/2\" y apoyo sobre vigas desde pasillo del ático"
    },
    {
      en: "6-1/2\" hole saw or reciprocating saw + long 1/8\" locator bit",
      es: "Sierra cortacírculos de 6-1/2\" o sierra sable + broca guía larga 1/8\"",
      useEn: "Drills small locator hole from attic and cuts clean 6-1/2\" opening between rafters",
      useEs: "Perfora guía desde el ático y corta abertura limpia de 6-1/2\" entre vigas"
    },
    {
      en: "Roofing trowel, cleaner, utility knife, rain plug & roofer gear",
      es: "Llana, limpiador, navaja, tapón de lluvia y equipo de techador",
      useEn: "Bonds the 8\"–12\" tall flashing flange watertight into flat-roof surface",
      useEs: "Integra la base del cono alto de 8\"–12\" a la cubierta de azotea plana"
    },
    {
      en: "Aviation tin snips (left/right) & 5-blade pipe crimper",
      es: "Tijeras de aviación para lámina y engargoladora de 5 hojas",
      useEn: "Pre-cuts top 5-ft 26-gauge pipe stick before lowering and trims square to cone + 4\"",
      useEs: "Recorta el tercer tramo calibre 26 antes de bajarlo y ajusta a cono + 4\""
    },
    {
      en: "Impact driver / drill with 1/4\" hex, masonry tile bit & #2 Phillips/square bits",
      es: "Atornillador / taladro con punta 1/4\", broca azulejo y puntas #2 Phillips/cuadrada",
      useEn: "Drills upper bracket on tile; drives 1/2\" duct, 1-1/2\" strap, and 3-1/2\" blocking & cleat screws",
      useEs: "Perfora soporte superior; instala pijas 1/2\", tornillos 1-1/2\" y 3-1/2\" en bloqueo y tacos"
    },
    {
      en: "Foil-tape squeegee, 2\" mastic brush & 10-oz caulk gun",
      es: "Espátula para cinta aluminio, brocha de 2\" y pistola de calafateo",
      useEn: "Burnishes UL 181 tape, coats mastic, and guns roof/fireblock/caulk/silicone",
      useEs: "Asienta cinta UL 181, aplica mástique y sella azotea, plafón y azulejo"
    },
    {
      en: "Miter/table saw, 16-ga finish & 18-ga brad nailers, sanding sponge & brush",
      es: "Sierra, clavadoras calibre 16 y calibre 18, esponja de lija y brocha",
      useEn: "Cuts and finishes the 3-sided 1×14 painted ceiling collar on four 2×2 corner cleats",
      useEs: "Corta y detalla la caja pintada de 3 lados en pino 1×14 sobre 4 tacos 2×2"
    },
    {
      en: "Cut-resistant gloves, safety glasses, N95 mask & garden hose",
      es: "Guantes anticorte, lentes, mascarilla N95 y manguera de prueba",
      useEn: "Protects hands on 26-gauge edges and runs dry-weather flat-roof water test",
      useEs: "Protege manos con lámina calibre 26 y realiza prueba controlada de agua"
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
        coneHeightIn: state.coneHeightIn,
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
        if (typeof p.coneHeightIn === "number" && p.coneHeightIn >= 8 && p.coneHeightIn <= 12) state.coneHeightIn = p.coneHeightIn;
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
      '<text x="292" y="70" font-size="10.2" fill="#334155">' + esc(t("Hang bob DOWN to collar; laser/bob UP in attic", "Plomada ABAJO al cuello; láser/plomada en ático", "Отвес ВНИЗ к патрубку; лазер/отвес на чердаке")) + '</text>' +
      '<text x="292" y="122" font-size="11" font-weight="800" fill="#15803d">' + esc(t("Confirmed 1-gang box HD-1 (35-1/4\")", "Caja 1-gang HD-1 confirmada (35-1/4\")", "Коробка 1-gang HD-1 (35-1/4\")")) + '</text>' +
      '<text x="292" y="138" font-size="10.2" font-weight="700" fill="#b91c1c">' + esc(t("Drill upper bracket & land 90° whip BEFORE pipe", "Fija soporte alto y látigo 90° ANTES del tubo 6\"", "Крепёж кронштейна и кабеля 90° ДО трубы 6\"")) + '</text>' +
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
    var trimAboveRoof = state.coneHeightIn + 4;
    var totalIn = kitchenRise + 9 + 66 + 10 + trimAboveRoof;
    var totalFt = (totalIn / 12).toFixed(1);
    var preCutEst = Math.round(11.75 + 1.5 + trimAboveRoof);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 242" role="img" aria-label="Step 3 Straight 6-Inch 26-Gauge Pipe One Section at a Time Plus Two Flat 2x4 Attic Blocks">' +
      '<rect x="0" y="0" width="560" height="242" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(t("STEP 3 · BUILD PIPE 1 STICK AT A TIME + 2×4 ATTIC BLOCKS & PRE-CUT TOP", "PASO 3 · ARMAR TUBO 1 TRAMO A LA VEZ + BLOQUES 2×4 Y RECORTE SUPERIOR", "ШАГ 3 · СБОРКА ТРУБЫ ПО СЕКЦИЯМ + БЛОКИ 2×4 И ПОДРЕЗКА ВЕРХА")) + '</text>' +
      '<line x1="34" y1="62" x2="254" y2="62" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="38" y="53" font-size="10.4" font-weight="700" fill="#0f172a">' + esc(t("Flat roof deck", "Cubierta de azotea", "Плоская крыша")) + '</text>' +
      '<line x1="34" y1="168" x2="254" y2="168" stroke="#0f172a" stroke-width="2.2"/>' +
      '<text x="40" y="114" font-size="10.8" font-weight="800" fill="#0f766e">' + esc(t("66\" Clear Attic", "Ático libre 66\"", "Чердак 66\"")) + '</text>' +
      '<text x="40" y="130" font-size="10.1" fill="#475569">(5 ft 6 in)</text>' +
      '<rect x="134" y="158" width="26" height="10" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>' +
      '<rect x="208" y="158" width="26" height="10" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>' +
      '<rect x="166" y="32" width="36" height="186" fill="#ccfbf1" stroke="#0f766e" stroke-width="2.2"/>' +
      '<line x1="162" y1="92" x2="206" y2="92" stroke="#b45309" stroke-width="2.6"/>' +
      '<line x1="162" y1="152" x2="206" y2="152" stroke="#b45309" stroke-width="2.6"/>' +
      '<line x1="134" y1="76" x2="234" y2="76" stroke="#15803d" stroke-width="2.8"/>' +
      '<line x1="134" y1="144" x2="234" y2="144" stroke="#15803d" stroke-width="2.8"/>' +
      '<text x="270" y="48" font-size="10.5" font-weight="800" fill="#0f766e">' + esc(t("Pre-cut Stick 3 (~" + preCutEst + "\"): stands " + trimAboveRoof + "\" above deck", "Pre-corta Tramo 3 (~" + preCutEst + "\"): sube " + trimAboveRoof + "\" sobre techo", "Подрежьте секцию 3 (~" + preCutEst + "\"): " + trimAboveRoof + "\" над крышей")) + '</text>' +
      '<text x="270" y="76" font-size="10.4" font-weight="800" fill="#b45309">' + esc(t("Crimped male ends point DOWN toward hood", "Extremos corrugados apuntan ABAJO a campana", "Гофрированный конец направлен ВНИЗ")) + '</text>' +
      '<text x="270" y="94" font-size="10.1" fill="#334155">' + esc(t("Three #8 × 1/2\" screws + UL 181 tape & mastic", "Tres pijas #8 × 1/2\" + cinta UL 181 y mástique", "3 самореза 1/2\" + лента UL 181 и мастика")) + '</text>' +
      '<text x="270" y="122" font-size="10.4" font-weight="800" fill="#92400e">' + esc(t("Two flat 2×4 blocks on ceiling lath (#10 × 3-1/2\")", "Dos bloques planos 2×4 sobre plafón (#10 × 3-1/2\")", "Два блока 2×4 на потолке (саморезы #10 × 3-1/2\")")) + '</text>' +
      '<text x="270" y="144" font-size="10.3" font-weight="700" fill="#15803d">' + esc(t("1-1/2\" strap to joist/rafter sides (0 deck screws)", "Fleje 1-1/2\" al costado de vigas (0 al techo)", "Лента 1-1/2\" к боковинам балок (не в настил)")) + '</text>' +
      '<text x="270" y="180" font-size="10.5" font-weight="800" fill="#0f172a">' + esc(t("Live net straight pipe: ", "Tramo recto neto: ", "Чистая длина трубы: ")) + esc(fmtIn(totalIn)) + ' (~' + esc(totalFt) + ' ft)</text>' +
      '<text x="270" y="198" font-size="10.1" fill="#0f766e">' + esc(t("Buy 3 sticks of 5 ft (42 of 100 eq. ft, 0 elbows)", "Compra 3 tramos de 5 pies (42 de 100 pies eq., 0 codos)", "Купить 3 трубы по 5 футов (без колен)")) + '</text>' +
    '</svg></div>';
  }

  function buildStep4FlashingCapSvg() {
    var trimAboveRoof = state.coneHeightIn + 4;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 584 232" role="img" aria-label="Step 4 Tall 8 to 12 Inch Flat-Roof Flashing Cone, Cone Plus 4 Inch Trim, Storm Collar and Gooseneck Cap">' +
      '<rect x="0" y="0" width="584" height="232" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.4" font-weight="800" fill="#0f172a">' + esc(t("STEP 4 · " + state.coneHeightIn + "\" CONE, TRIM PIPE TO " + trimAboveRoof + "\", STORM COLLAR & GOOSENECK CAP", "PASO 4 · CONO " + state.coneHeightIn + "\", RECORTAR TUBO A " + trimAboveRoof + "\", COLLARÍN Y GORRO 6\"", "ШАГ 4 · КОНУС " + state.coneHeightIn + "\", ПОДРЕЗКА ТРУБЫ " + trimAboveRoof + "\", ХОМУТ И ОГОЛОВОК 6\"")) + '</text>' +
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
      '<text x="294" y="54" font-size="10.6" font-weight="800" fill="#0f172a">' + esc(t("3. Raised 6\" gooseneck damper cap", "3. Gorro metálico alto 6\" con compuerta", "3. Высокий металлический оголовок 6\"")) + '</text>' +
      '<text x="294" y="71" font-size="10.1" fill="#334155">' + esc(t("12\"–18\" clear above flat roof + pest screen", "Descarga 12\"–18\" libre sobre azotea + malla", "Выброс 12\"–18\" над крышей + сетка")) + '</text>' +
      '<text x="294" y="99" font-size="10.6" font-weight="800" fill="#92400e">' + esc(t("2. Trim pipe to " + trimAboveRoof + "\" (cone + 4\") & clamp storm collar", "2. Tubo a " + trimAboveRoof + "\" (cono + 4\") y collarín 1/4\" arriba", "2. Труба " + trimAboveRoof + "\" (конус + 4\") и штормовой хомут")) + '</text>' +
      '<text x="294" y="129" font-size="10.6" font-weight="800" fill="#b45309">' + esc(t("1. Slide " + state.coneHeightIn + "\" tall cone over pipe & bond flange", "1. Desliza cono alto de " + state.coneHeightIn + "\" e integra la base", "1. Наденьте высокий конус " + state.coneHeightIn + "\" на трубу")) + '</text>' +
      '<text x="294" y="147" font-size="10.1" fill="#334155">' + esc(t("Leaves full 4\" above cone for collar + cap throat", "Deja 4\" arriba del cono para collarín y gorro", "Запас 4\" над конусом под хомут и колпак")) + '</text>' +
      '<text x="294" y="182" font-size="10.5" font-weight="800" fill="#15803d">' + esc(t("4. Dry-weather hose test + 3-speed fan check", "4. Prueba de agua en seco + 3 velocidades", "4. Пролив водой и проверка 3 скоростей")) + '</text>' +
    '</svg></div>';
  }

  function buildStep5CeilingBoxSvg() {
    var gapIn = Math.max(2, 121.5 - state.coverTopAffIn) + 1.0;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 560 222" role="img" aria-label="Step 5 True-Scale 1 to 6 Top-Down Ceiling Box With Four 2x2 Corner Cleats and 1x14 Pine Cuts">' +
      '<rect x="0" y="0" width="560" height="222" fill="#f8fafc" rx="8"/>' +
      '<text x="16" y="22" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(t("STEP 5 · TOP-DOWN 1:6 CEILING BOX: FOUR 2×2 CORNER CLEATS & 1×14 PINE", "PASO 5 · PLANTA 1:6 EN PLAFÓN: 4 TACOS 2×2 EN ESQUINAS Y PINO 1×14", "ШАГ 5 · ПЛАН 1:6 У ПОТОЛКА: 4 УГЛОВЫХ БРУСКА 2×2 И КОРОБ 1×14")) + '</text>' +
      '<rect x="24" y="34" width="212" height="14" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>' +
      '<line x1="24" y1="48" x2="236" y2="48" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="60.8" y="48.0" width="10.0" height="101.7" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>' +
      '<rect x="189.2" y="48.0" width="10.0" height="101.7" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>' +
      '<rect x="60.8" y="149.7" width="138.4" height="10.0" fill="#fde68a" stroke="#92400e" stroke-width="1.8"/>' +
      '<rect x="70.8" y="48.0" width="20.0" height="23.3" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>' +
      '<rect x="169.2" y="48.0" width="20.0" height="23.3" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>' +
      '<rect x="70.8" y="126.4" width="20.0" height="23.3" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>' +
      '<rect x="169.2" y="126.4" width="20.0" height="23.3" fill="#dcfce7" stroke="#15803d" stroke-width="1.6"/>' +
      '<rect x="72.5" y="48.0" width="115.0" height="100.0" fill="none" stroke="#334155" stroke-width="1.3" stroke-dasharray="4 2"/>' +
      '<circle cx="130.0" cy="98.0" r="40.0" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>' +
      '<text x="130.0" y="96" text-anchor="middle" font-size="10.4" font-weight="800" fill="#0f766e">6" Pipe</text>' +
      '<text x="130.0" y="110" text-anchor="middle" font-size="10.0" fill="#0f172a">33" C/L</text>' +
      '<line x1="26" y1="184" x2="106" y2="184" stroke="#0f172a" stroke-width="2.2"/>' +
      '<line x1="26" y1="179" x2="26" y2="189" stroke="#0f172a" stroke-width="1.6"/>' +
      '<line x1="106" y1="179" x2="106" y2="189" stroke="#0f172a" stroke-width="1.6"/>' +
      '<text x="114" y="188" font-size="10.1" font-weight="700" fill="#0f172a">6" scale (1:6)</text>' +
      '<text x="256" y="54" font-size="10.5" font-weight="800" fill="#dc2626">' + esc(t("1. Red fireblock caulk at ceiling (no trim ring)", "1. Cortafuego rojo al ras en plafón (sin anillo)", "1. Огнестойкий герметик в потолке (без кольца)")) + '</text>' +
      '<text x="256" y="82" font-size="10.5" font-weight="800" fill="#15803d">' + esc(t("2. Four 2×2 corner cleats (9/16\" clear of pipe)", "2. Cuatro tacos 2×2 en esquinas (9/16\" libres)", "2. Четыре угловых бруска 2×2 (зазор 9/16\")")) + '</text>' +
      '<text x="256" y="99" font-size="10.0" fill="#334155">' + esc(t("#10 × 3-1/2\" screws into flat 2×4 attic blocks", "Tornillos #10 × 3-1/2\" a bloques 2×4 del ático", "Саморезы #10 × 3-1/2\" в блоки 2×4 на чердаке")) + '</text>' +
      '<text x="256" y="126" font-size="10.5" font-weight="800" fill="#0f172a">' + esc(t("3. 3-sided 1×14 box (10-3/8\"×7-5/8\"): rip ", "3. Caja 1×14 de 3 lados (10-3/8\"×7-5/8\"): alto ", "3. П-образный короб 1×14 (10-3/8\"×7-5/8\"): ")) + esc(fmtIn(gapIn)) + '</text>' +
      '<text x="256" y="145" font-size="10.0" fill="#334155">' + esc(t("Galvanized 16-ga × 1-3/4\" nails + 18-ga corner brads", "Clavos galv. cal. 16 × 1-3/4\" + cal. 18 en esquinas", "Оцинкованные гвозди 16-ga × 1-3/4\" + шпильки 18-ga")) + '</text>' +
      '<text x="256" y="170" font-size="10.1" fill="#0f766e">' + esc(t("Fill → sand → prime → caulk ceiling → paint → silicone", "Resanar → lijar → sellar plafón → pintar → silicón", "Шпаклёвка → шлифовка → акрил → краска → силикон")) + '</text>' +
      '<text x="256" y="190" font-size="10.0" fill="#92400e">' + esc(t("Ask owner for exact ceiling-box paint color first", "Pregunta a la dueña el color de pintura antes", "Уточните цвет краски у владельца")) + '</text>' +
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
    if (stepNum === 3 || stepNum === 4) {
      return '<div class="u4h-info-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Installed Flashing Cone Height → Pipe Trim Height (Cone + 4\")", "Altura del Cono → Altura Final del Tubo (Cono + 4\")", "Высота конуса → Высота обрезки трубы (конус + 4\")")) + '</div>' +
        '<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:6px;">' +
          [8, 10, 12].map(function (ch) {
            return '<button type="button" class="u4h-pill' + (state.coneHeightIn === ch ? " is-active" : "") + '" data-cone-h="' + ch + '">' + esc(t(ch + "\" Cone → Trim " + (ch + 4) + "\"", "Cono " + ch + "\" → Tubo " + (ch + 4) + "\"", "Конус " + ch + "\" → Труба " + (ch + 4) + "\"")) + (ch === 10 ? " ★" : "") + '</button>';
          }).join("") +
        '</div></div>';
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
    var trimAboveRoof = state.coneHeightIn + 4;

    return [
      {
        num: 1,
        pillEn: "1. Plumb & Whip",
        pillEs: "1. Plomada y Cable",
        pillRu: "1. Отвес и кабель",
        badgeEn: "STEP 1 OF 5 · UPPER BRACKET, HOOD HANG, WHIP & PLUMB",
        badgeEs: "PASO 1 DE 5 · SOPORTE, CAMPANA, CABLEADO Y PLOMADA",
        badgeRu: "ШАГ 1 ИЗ 5 · КРОНШТЕЙН, ВЫТЯЖКА, КАБЕЛЬ И ОТВЕС",
        titleEn: "Mount Upper Bracket & Hood, Wire Whip First & Plumb 6\" Hole",
        titleEs: "Fijar Soporte y Campana, Conectar Látigo y Plomear Hoyo 6\"",
        titleRu: "Монтаж кронштейна и вытяжки, кабель линии 7 и отвес 6\"",
        svgFn: buildStep1PlumbSvg,
        whereEn: "Facing west at the range wall: south step corner is 0\" on left, hood center is 33\" (3-3/4\" off tile).",
        whereEs: "Mirando al oeste frente a la estufa: esquina sur es 0\" a tu izquierda, centro a 33\" (3-3/4\" del azulejo).",
        whereRu: "Лицом на запад к стене плиты: южный угол 0\" слева, ось вытяжки 33\" (3-3/4\" от плитки).",
        grabRows: [
          { key: t("Tools", "Herramienta", "Инструмент"), val: t("25-ft tape, plumb bob (+ vertical laser), 8-ft ladder, tile & #2 bits", "Cinta 25 pies, plomada (+ láser vertical), escalera, broca azulejo", "Рулетка 25 футов, отвес (+ лазер), стремянка, сверло по плитке"), tag: t("Equip", "Equipo", "Инстр.") },
          { key: t("Hood & Bracket", "Campana", "Вытяжка"), val: t("Zephyr ZSA-E30AS at " + hoodMark + " + upper wall bracket (~111\"–116\")", "Zephyr ZSA-E30AS a " + hoodMark + " + soporte superior (~111\"–116\")", "Zephyr ZSA-E30AS на " + hoodMark + " + верхний кронштейн"), tag: t("On site", "En obra", "На месте") },
          { key: t("Circuit 7 Whip", "Circuito 7", "Линия 7"), val: t("Low-profile 90° whip from roughed-in 1-gang box at 35-1/4\"", "Látigo 90° bajo perfil desde caja 1-gang instalada a 35-1/4\"", "Низкопрофильный ввод 90° из коробки 1-gang на 35-1/4\""), tag: "15A AFCI" }
        ],
        actions: [
          {
            id: "he_s1_1",
            en: "Measure 1-gang cover plate, mount Zephyr upper bracket on tile (~111\"–116\"), and hang hood at " + hoodMark + ".",
            es: "Mide la tapa 1-gang, fija el soporte superior sobre el azulejo (~111\"–116\") y cuelga la campana a " + hoodMark + ".",
            ru: "Замерьте крышку 1-gang, закрепите верхний кронштейн на плитке и повесьте вытяжку на " + hoodMark + "."
          },
          {
            id: "he_s1_2",
            en: "With Circuit 7 locked OFF, land the low-profile 90-degree whip into the hood BEFORE setting 6\" pipe.",
            es: "Con Circuito 7 bloqueado APAGADO, conecta el látigo de 90° en la campana ANTES del tubo 6\".",
            ru: "Отключив автомат 7, подключите ввод 90° к вытяжке ДО установки трубы 6\"."
          },
          {
            id: "he_s1_3",
            en: "Hang plumb bob DOWN from 6\" ceiling hole to " + collarMark + " collar; hang bob from attic deck (or laser UP) to mark roof.",
            es: "Cuelga plomada ABAJO al cuello (" + collarMark + "); en el ático cuelga plomada del techo (o láser ARRIBA) y marca.",
            ru: "Опустите отвес ВНИЗ к патрубку (" + collarMark + "), затем на чердаке перенесите центр ВВЕРХ отвесом или лазером."
          }
        ],
        guardEn: "Never cut a second ceiling hole or set the 6\" pipe before mounting the upper bracket and whip.",
        guardEs: "No cortes otro hoyo en el plafón ni pongas el tubo de 6\" antes del soporte y el cable.",
        guardRu: "Не режьте второе отверстие в потолке и не ставьте трубу 6\" до кронштейна и питания.",
        checkEn: "Upper bracket & hood solid, Circuit 7 whip landed, and roof plumb mark verified in 66\" attic.",
        checkEs: "Soporte y campana firmes, látigo Circuito 7 conectado y marca lista en el ático de 66\".",
        checkRu: "Кронштейн и вытяжка закреплены, питание подключено, точка на крыше отмечена."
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
          { key: t("Cutting Tools", "Corte", "Инструмент"), val: t("Drill with long 1/8\" locator bit, 6-1/2\" hole saw, safety gear", "Taladro con broca guía larga 1/8\", sierra 6-1/2\", equipo seguridad", "Сверло 1/8\", коронка 6-1/2\", СИЗ"), tag: t("Equip", "Equipo", "Инстр.") },
          { key: t("Tall Flashing", "Cono Alto", "Фартук"), val: t("8\"–12\" tall-cone flat-roof jack for " + mem.labelEn, "Cono alto 8\"–12\" para " + mem.labelEs, "Высокий проход 8\"–12\" под мембрану"), tag: t("1 kit", "1 pieza", "1 компл.") },
          { key: t("Prep & Cover", "Limpieza", "Очистка"), val: t("Roof cleaner, trowel, knife & temporary rain plug", "Limpiador, llana, navaja y tapón temporal de lluvia", "Очиститель, шпатель, нож и временная заглушка"), tag: t("Roofer", "Techador", "Кровля") }
        ],
        actions: [
          {
            id: "he_s2_1",
            en: "Drill 1/8\" locator hole up; verify owner release, dry weather, 3 ft lot/window, and 10 ft air-intake clearance.",
            es: "Perfora guía de 1/8\"; confirma autorización, clima seco, 3 pies a linderos/ventanas y 10 pies a tomas de aire.",
            ru: "Просверлите отверстие 1/8\"; проверьте сухую погоду, 3 фута от границ/окон и 10 футов от притока."
          },
          {
            id: "he_s2_2",
            en: "Inspect the flat-roof surface and match the 8\"–12\" tall-cone flashing base and sealant before cutting.",
            es: "Inspecciona la cubierta de azotea y verifica que el cono alto de 8\"–12\" y el sellador sean compatibles.",
            ru: "Осмотрите покрытие крыши и подберите высокий конус 8\"–12\" и герметик точно под мембрану."
          },
          {
            id: "he_s2_3",
            en: "Cut one clean 6-1/2\" round roof opening centered between rafters and clean 18\" of roof around hole.",
            es: "Corta un hoyo redondo limpio de 6-1/2\" centrado entre vigas y limpia 18\" alrededor en la azotea.",
            ru: "Вырежьте круглое отверстие 6-1/2\" строго между балками и очистите 18\" мембраны вокруг."
          }
        ],
        guardEn: "Never cut a roof rafter (if a rafter hits the mark, STOP and ask owner) and do not mount the cap yet.",
        guardEs: "Nunca cortes una viga del techo (si choca, ALTO y consulta a la dueña) ni pongas el gorro todavía.",
        guardRu: "Не режьте балки крыши (при попадании в балку СТОП) и не ставьте колпак до подъёма трубы.",
        checkEn: "Clean 6-1/2\" opening cut between intact rafters in dry weather, old left-chase duct untouched.",
        checkEs: "Abertura limpia de 6-1/2\" entre vigas intactas en seco, dejando desconectado el ducto viejo.",
        checkRu: "Чистый вырез 6-1/2\" между балками готов, старый левый канал не затронут."
      },
      {
        num: 3,
        pillEn: "3. Pipe & Blocks",
        pillEs: "3. Tubo y Bloques",
        pillRu: "3. Труба и блоки",
        badgeEn: "STEP 3 OF 5 · STICK-BY-STICK 6\" PIPE, 2×4 ATTIC BLOCKS & PRE-CUT TOP",
        badgeEs: "PASO 3 DE 5 · TUBO 6\" TRAMO POR TRAMO, BLOQUES 2×4 Y RECORTE",
        badgeRu: "ШАГ 3 ИЗ 5 · СБОРКА ТРУБЫ 6\" ПО СЕКЦИЯМ И БЛОКИ 2×4 НА ЧЕРДАКЕ",
        titleEn: "Assemble 6\" Pipe One Stick at a Time & Fit 2×4 Attic Blocks",
        titleEs: "Armar Tubo 6\" un Tramo a la Vez y Fijar Bloques 2×4 en Ático",
        titleRu: "Сборка трубы 6\" по секциям и монтаж блоков 2×4 на чердаке",
        svgFn: buildStep3PipeSvg,
        whereEn: "Two-person pass: one on kitchen ladder at 33\", one on walk-boards off the 24\" attic walkway.",
        whereEs: "Entre dos personas: una en escalera a 33\" y otra sobre tablón desde el pasillo del ático de 66\".",
        whereRu: "Работа вдвоём: один на стремянке у вытяжки (33\"), второй на настиле чердака (66\").",
        grabRows: [
          { key: t("6\" Rigid Pipe", "Tubo Rígido 6\"", "Труба 6\""), val: t("3 × 5-ft 26-ga sticks (pre-cut Stick 3) + 2 connector sleeves", "3 tramos 5' cal. 26 (pre-cortar Tramo 3) + 2 coples", "3 трубы по 5 футов 26-ga (подрезать секцию 3) + 2 муфты"), tag: t("0 elbows", "0 codos", "0 колен") },
          { key: t("2×4 Blocks", "Bloques 2×4", "Блоки 2×4"), val: t("Two flat 2×4 ceiling blocks + #10 × 3-1/2\" wood screws", "Dos bloques planos 2×4 en plafón + tornillos #10 × 3-1/2\"", "Два плоских блока 2×4 + саморезы #10 × 3-1/2\""), tag: "#10×3-1/2\"" },
          { key: t("Seal & Strap", "Sello y Fleje", "Крепёж"), val: t("UL 181 tape + mastic, #8 × 1/2\" screws, 1-1/2\" strap + #10 × 1-1/2\"", "Cinta UL 181 + mástique, pijas #8 × 1/2\", fleje 1-1/2\" + #10 × 1-1/2\"", "Лента UL 181 + мастика, саморезы 1/2\", лента 1-1/2\" + саморезы 1-1/2\""), tag: "UL 181" }
        ],
        actions: [
          {
            id: "he_s3_1",
            en: "Push bottom 5-ft section onto hood collar; drive three #8 × 1/2\" screws clear of dampers, then tape & mastic.",
            es: "Sube el tramo inferior al cuello; pon 3 pijas #8 × 1/2\" libres de compuertas, cinta UL 181 y mástique.",
            ru: "Подайте нижнюю 5-футовую секцию снизу на патрубок вытяжки (3 самореза 1/2\" мимо заслонок, лента UL 181 и мастика)."
          },
          {
            id: "he_s3_2",
            en: "Join middle 5-ft section in attic; screw two flat 2×4 blocks flush on ceiling lath with #10 × 3-1/2\" screws.",
            es: "Une el tramo medio en el ático; atornilla dos bloques planos 2×4 sobre el plafón con tornillos #10 × 3-1/2\".",
            ru: "Соедините среднюю секцию на чердаке и закрепите два плоских блока 2×4 к потолку саморезами #10 × 3-1/2\"."
          },
          {
            id: "he_s3_3",
            en: "Pre-cut third stick to (joint-to-deck + 1-1/2\" + " + state.coneHeightIn + "\" cone + 4\"), lower from roof, seal & strap to rafters.",
            es: "Pre-corta el tercer tramo a (unión-techo + 1-1/2\" + cono " + state.coneHeightIn + "\" + 4\"), bájalo, sella y fija a vigas.",
            ru: "Подрежьте секцию 3 (стык-крыша + 1-1/2\" + конус " + state.coneHeightIn + "\" + 4\"), опустите сверху и закрепите к стропилам."
          }
        ],
        guardEn: "Pre-cut the third stick first, use 3-1/2\" screws for 2×4 blocks, and drive zero screws into roof deck.",
        guardEs: "Pre-corta siempre el tercer tramo, usa tornillos 3-1/2\" en bloques 2×4 y nunca atornilles al techo.",
        guardRu: "Подрезайте 3-ю секцию заранее, крепите блоки 2×4 саморезами 3-1/2\" и не крутите саморезы в крышу.",
        checkEn: "Straight 6\" pipe sealed, flat 2×4 blocks solid, top stands " + trimAboveRoof + "\" above roof deck.",
        checkEs: "Tubo recto 6\" sellado, bloques 2×4 firmes y punta a " + trimAboveRoof + "\" sobre la azotea.",
        checkRu: "Прямая труба 6\" герметична, блоки 2×4 закреплены, верх выступает на " + trimAboveRoof + "\" над крышей."
      },
      {
        num: 4,
        pillEn: "4. Tall Cone & Cap",
        pillEs: "4. Cono y Gorro",
        pillRu: "4. Конус и колпак",
        badgeEn: "STEP 4 OF 5 · TALL FLAT-ROOF FLASHING, CONE+4\" TRIM & GOOSENECK CAP",
        badgeEs: "PASO 4 DE 5 · CONO ALTO 8\"–12\", ALTURA CONO+4\" Y GORRO CUELLO DE GANSO",
        badgeRu: "ШАГ 4 ИЗ 5 · ВЫСОКИЙ ПРОХОД 8\"–12\", ОБРЕЗКА КОНУС+4\" И ОГОЛОВОК",
        titleEn: "Flash " + state.coneHeightIn + "\" Tall Cone, Trim to " + trimAboveRoof + "\", Set Cap & Test",
        titleEs: "Integrar Cono de " + state.coneHeightIn + "\", Ajustar a " + trimAboveRoof + "\", Gorro 6\" y Probar",
        titleRu: "Монтаж конуса " + state.coneHeightIn + "\", подрезка " + trimAboveRoof + "\", оголовок 6\" и тест",
        svgFn: buildStep4FlashingCapSvg,
        whereEn: "On the flat roof above the kitchen west wall (licensed roofer bonds membrane) plus attic check below.",
        whereEs: "En la azotea plana sobre la cocina oeste (techador sella membrana) con revisión simultánea en ático.",
        whereRu: "На плоской крыше над западной стеной кухни и контроль снизу с чердака.",
        grabRows: [
          { key: t("Tall Flashing", "Cono + Sellador", "Конус"), val: t("8\"–12\" tall-cone flat-roof jack + compatible roof sealant", "Cono alto 8\"–12\" para azotea plana + sellador compatible", "Высокий проход 8\"–12\" + кровельный герметик"), tag: t("1 + 2 tubes", "1 + 2 tubos", "1 + 2 тубы") },
          { key: t("Collar & Cap", "Collarín y Gorro", "Хомут и колпак"), val: t("6\" storm collar + raised 6\" metal gooseneck damper cap", "Collarín 6\" + gorro metálico cuello de ganso 6\" con compuerta", "Штормовой хомут 6\" + высокий оголовок 6\" с клапаном"), tag: t("12\"–18\" clear", "12\"–18\" libre", "12\"–18\" над крышей") },
          { key: t("Roofing Gear", "Equipo Azotea", "Инструмент"), val: t("25-ft tape, trowel, caulk gun, tin snips, nut driver & garden hose", "Cinta, llana, pistola calafateo, tijeras lámina y manguera", "Рулетка, шпатель, пистолет, ножницы и шланг для теста"), tag: t("Equip", "Equipo", "Инстр.") }
        ],
        actions: [
          {
            id: "he_s4_1",
            en: "Slide the " + state.coneHeightIn + "\" tall flashing cone down over the 6\" pipe and bond its flange watertight into the roof membrane.",
            es: "Desliza el cono alto de " + state.coneHeightIn + "\" sobre el tubo de 6\" e integra su brida herméticamente en la membrana.",
            ru: "Наденьте высокий конус " + state.coneHeightIn + "\" сверху на трубу 6\" и герметично вклейте фланец в мембрану крыши."
          },
          {
            id: "he_s4_2",
            en: "Trim pipe square to " + trimAboveRoof + "\" above roof (cone + 4\"), clamp 6\" storm collar 1/4\" above cone, and caulk lip.",
            es: "Ajusta el tubo a " + trimAboveRoof + "\" sobre el techo (cono + 4\"), aprieta el collarín 1/4\" arriba del cono y sella.",
            ru: "Проверьте/подрежьте трубу ровно на " + trimAboveRoof + "\" над крышей (конус + 4\"), затяните хомут на 1/4\" выше конуса."
          },
          {
            id: "he_s4_3",
            en: "Fasten raised 6\" gooseneck damper cap (12\"–18\" clear above roof), run dry-weather hose test, and test 3 fan speeds.",
            es: "Fija el gorro metálico alto de 6\" (12\"–18\" libre sobre azotea), haz prueba de agua y prueba las 3 velocidades.",
            ru: "Установите высокий оголовок 6\" (12\"–18\" над крышей), пролейте водой и проверьте все 3 скорости вытяжки."
          }
        ],
        guardEn: "Always measure cone height + 4\" (never a fixed 14\" on a 12\" cone), and never use plastic or squat shingle caps.",
        guardEs: "Siempre mide cono + 4\" (no 14\" fijos en cono de 12\"), ni uses gorro bajo de 3\"–5\" o de plástico.",
        guardRu: "Всегда оставляйте ровно конус + 4\" трубы под хомут и оголовок; низкие и пластиковые колпаки запрещены.",
        checkEn: "Attic framing stays bone-dry under hose test, strong 685 CFM exhaust outdoors, quiet damper drop.",
        checkEs: "Ático seco tras prueba de agua, flujo firme de 685 CFM afuera y cierre suave de compuertas.",
        checkRu: "Чердак сухой после пролива, мощный выброс 685 CFM наружу, тихое закрытие клапана."
      },
      {
        num: 5,
        pillEn: "5. Firestop & Box",
        pillEs: "5. Sello y Caja",
        pillRu: "5. Огнезащита и короб",
        badgeEn: "STEP 5 OF 5 · RED FIRESTOP & 3-SIDED 1×14 BOX (4 CORNER CLEATS)",
        badgeEs: "PASO 5 DE 5 · CORTAFUEGO ROJO Y CAJA 1×14 (4 TACOS 2×2)",
        badgeRu: "ШАГ 5 ИЗ 5 · ОГНЕЗАЩИТА И П-ОБРАЗНЫЙ КОРОБ 1×14 (4 БРУСКА)",
        titleEn: "Firestop Ceiling, Fit Covers & Build 3-Sided 1×14 Box",
        titleEs: "Sellar Plafón, Poner Cubiertas y Armar Caja 1×14",
        titleRu: "Огнезащита потолка, кожух и П-образный короб 1×14",
        svgFn: buildStep5CeilingBoxSvg,
        whereEn: "On 8-ft ladder at top of kitchen west wall (110\" to 121-1/2\" above floor).",
        whereEs: "En escalera en la parte alta del muro oeste (110\" a 121-1/2\" sobre piso).",
        whereRu: "На стремянке у верха западной стены кухни (от 110\" до потолка 121-1/2\").",
        grabRows: [
          { key: t("Firestop", "Cortafuego", "Огнезащита"), val: t("ASTM E814 red fireblock caulk gunned flush", "Sellador rojo cortafuego aplicado al ras", "Красный огнестойкий герметик заподлицо"), tag: t("2 tubes", "2 tubos", "2 тубы") },
          { key: t("1×14 + Cleats", "Pino 1×14", "Сосна 1×14"), val: t("1×14 pine (10-3/8\" front + two 7-5/8\" sides, rip " + boxCut + ") + four 1-3/4\" 2×2 cleats", "Pino 1×14 (10-3/8\" + dos 7-5/8\", alto " + boxCut + ") + cuatro tacos 2×2 de 1-3/4\"", "Сосна 1×14 (10-3/8\" + два 7-5/8\", высота " + boxCut + ") + 4 бруска 2×2"), tag: boxCut },
          { key: t("Finish Kit", "Acabado", "Отделка"), val: t("#10 × 3-1/2\" screws, galv. 16-ga & 18-ga nails, glue, primer, caulk & silicone", "Tornillos #10 × 3-1/2\", clavos galv. cal. 16 y 18, pegamento, acrílico y silicón", "Саморезы #10 × 3-1/2\", оцинк. гвозди 16-ga и 18-ga, клей, акрил и силикон"), tag: t("Finish", "Acabado", "Набор") }
        ],
        actions: [
          {
            id: "he_s5_1",
            en: "Gun red fireblock caulk flush at 121-1/2\" ceiling, slide 8-5/8\" × 7-1/2\" covers up, and measure gap + 1\" (" + boxCut + ").",
            es: "Sella al ras con cortafuego rojo en plafón, sube cubiertas de 8-5/8\" × 7-1/2\" y mide hueco + 1\" (" + boxCut + ").",
            ru: "Заполните зазор в потолке огнестойким герметиком, установите кожухи 8-5/8\" × 7-1/2\" и замерьте зазор + 1\" (" + boxCut + ")."
          },
          {
            id: "he_s5_2",
            en: "Screw four 1-3/4\" 2×2 corner cleats inside 8-7/8\" × 7-5/8\" (9/16\" clear of pipe) into 2×4 blocks with #10 × 3-1/2\" screws.",
            es: "Atornilla cuatro tacos 2×2 de 1-3/4\" en las esquinas de 8-7/8\" × 7-5/8\" a los bloques 2×4 con #10 × 3-1/2\".",
            ru: "Закрепите 4 угловых бруска 2×2 (1-3/4\") по углам 8-7/8\" × 7-5/8\" саморезами #10 × 3-1/2\" в блоки 2×4."
          },
          {
            id: "he_s5_3",
            en: "Prime 6 faces, glue/pin corners (18-ga), nail to cleats (16-ga × 1-3/4\"); fill, sand, prime, caulk ceiling, paint, then silicone tile.",
            es: "Imprima 6 caras, pega/fija esquinas (cal. 18), clava a tacos (cal. 16); resana, lija, sella plafón, pinta y silicón al azulejo.",
            ru: "Загрунтуйте 6 граней, склейте углы (18-ga), прибейте к брускам (16-ga); шпаклёвка, шлифовка, акрил, краска, затем силикон."
          }
        ],
        guardEn: "Use four corner blocks only (full 2×2 bars hit the pipe); sand BEFORE caulking and confirm paint color first.",
        guardEs: "Usa solo 4 tacos en esquinas (tiras corridas chocan con el tubo); lija ANTES del acrílico y confirma color.",
        guardRu: "Ставьте только 4 угловых бруска; шлифуйте ДО акрила и уточните цвет краски у владельца.",
        checkEn: "Ceiling firestopped, 4 cleats clear of pipe, 3-sided 1×14 box flush to ceiling & tile, cover removable.",
        checkEs: "Plafón sellado, 4 tacos libres del tubo, caja 1×14 limpia contra plafón y azulejo, cubierta desmontable.",
        checkRu: "Потолок герметизирован, 4 бруска не касаются трубы, короб 1×14 плотно примыкает к потолку и плитке."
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
        var b = ev.target.closest("[data-step-idx],[data-floor-bare],[data-hood-h],[data-box-h],[data-mem],[data-rafter],[data-cone-h],[data-cov-h],[data-huddle],[data-show-all]");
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
        } else if (b.hasAttribute("data-cone-h")) {
          state.coneHeightIn = parseFloat(b.getAttribute("data-cone-h")) || 10;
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
