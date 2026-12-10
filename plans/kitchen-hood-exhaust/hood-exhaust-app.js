(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — DEDICATED KITCHEN HOOD VENT & FLAT-ROOF PENETRATION INTERACTIVE PLAN
   * Built directly from the R9 Dedicated Guided Plan (`guided-en.html/pdf`).
   * Hydrates live from U4PlanNav.loadPlanTruth("kitchen-hood-exhaust") ->
   *   content/data/kitchen-hood-exhaust-plan-data.json (?live_refresh=1 supported).
   *
   * 5 Focused Physical Steps (Straight-Up 6" 26-Gauge Pipe · No Elbows · Crimp Down):
   *   Step 1: Upper Chimney Bracket, Hang Hood, Wire Circuit 7 Whip First & Plumb
   *   Step 2: Clear Pre-Cut Holds, Roof Clearances, Membrane Match & 6-1/2" Cut
   *   Step 3: Build Pipe Section by Section (All Crimped Ends Down) + 12" Side 2x4s
   *   Step 4: Slide 8"-12" Tall Flashing Cone, Trim 4" Above Cone, Collar, Cap & Test
   *   Step 5: Red Fireblock Caulk, Lower Cover for 4 Cleats & 3-Sided 1x14 Pine Box
   *
   * Phone-native 360-unit SVGs (>=10.6px text on 390px phone), plain human words,
   * zero crew names, zero shift dates, zero prices, zero top clutter on mobile.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_khood_vent_v2";

  var state = {
    lang: "en",
    view: "steps",
    stepIdx: 0,
    bareSubfloor: false,
    subfloorIn: 0.75,
    hoodAffIn: 67,
    hd1BoxBottomIn: 83,
    membrane: "sbs",
    rafterClear: true,
    coneHeightIn: 10,
    coverTopAffIn: 114,
    plasterOver1In: false,
    stepGrabOpen: false,
    drawerOpen: false,
    showAll: false,
    huddle: false,
    checked: {},
    suppliesChecked: {},
    data: null,
    liveRev: "rev-20261209-hood-exhaust-r9",
    liveSource: "seed"
  };

  var SUPPLIES_SCHEDULE = [
    {
      en: "6\" × 5-ft smooth rigid 26-gauge galvanized duct pipe",
      es: "Tubo rígido liso galvanizado calibre 26 de 6\" × 5 pies",
      ru: "Гладкая оцинкованная труба 6\" × 5 футов (26-gauge)",
      specEn: "Straight snap-lock smooth steel pipe; install all 3 sections crimped end pointing down and cut plain top end of third section",
      specEs: "Tubo recto con costura; instalar los 3 tramos con extremo corrugado hacia abajo y cortar el extremo liso superior del tercer tramo",
      specRu: "Прямая стальная труба с замком; все 3 секции гофрой вниз, подрезается гладкий верхний конец третьей секции",
      qtyEn: "3 sections of 5 ft (15 ft)",
      qtyEs: "3 tramos de 5 pies (15 pies)",
      qtyRu: "3 секции по 5 футов (15 футов)",
      steps: [3]
    },
    {
      en: "6\" galvanized round crimped connector sleeves (couplings)",
      es: "Coples conectores redondos galvanizados corrugados de 6\"",
      ru: "Соединительные гофрированные муфты 6\" из оцинкованной стали",
      specEn: "26-gauge male-crimped connector sleeves (1-1/2\" overlap each side; adapter backup for collar fit or field re-cuts)",
      specEs: "Coples calibre 26 (traslape de 1-1/2\" por lado; respaldo para ajuste en cuello o recortes en obra)",
      specRu: "Муфты 26-gauge с гофрой (нахлёст 1-1/2\" с каждой стороны; резерв для посадки на патрубок или подрезки)",
      qtyEn: "2 connector sleeves",
      qtyEs: "2 coples conectores",
      qtyRu: "2 соединительные муфты",
      steps: [3]
    },
    {
      en: "8\"–12\" tall-cone flat-roof pipe flashing + roof sealant",
      es: "Tapajuntas de cono alto 8\"–12\" para azotea plana + sellador",
      ru: "Высокий кровельный проход 8\"–12\" для плоской крыши + герметик",
      specEn: "Recommended vertical cone at least 8\" tall matched to existing flat-roof surface",
      specEs: "Cono recomendado de al menos 8\" de altura compatible con la membrana",
      specRu: "Рекомендуемый высокий конус не менее 8\" под тип кровельной мембраны",
      qtyEn: "1 tall flashing + 2 tubes roof sealant",
      qtyEs: "1 cono alto + 2 tubos sellador",
      qtyRu: "1 высокий проход + 2 тубы герметика",
      steps: [2, 4]
    },
    {
      en: "6\" storm collar + raised 6\" metal gooseneck damper cap",
      es: "Collarín de tormenta 6\" + gorro cuello de ganso 6\" con compuerta",
      ru: "Штормовой хомут 6\" + высокий металлический оголовок 6\" с клапаном",
      specEn: "Recommended heavy-metal cap (685 cubic feet per minute rated), damper & pest mesh, 12\"–18\" clear",
      specEs: "Gorro metálico recomendado con compuerta y malla, descarga 12\"–18\" libre sobre azotea",
      specRu: "Металлический оголовок с обратным клапаном и сеткой (выброс 12\"–18\" над крышей)",
      qtyEn: "1 storm collar + 1 gooseneck cap",
      qtyEs: "1 collarín + 1 gorro alto 6\"",
      qtyRu: "1 хомут + 1 высокий оголовок 6\"",
      steps: [4]
    },
    {
      en: "Rigid aluminum foil metal-duct tape + water-based duct mastic",
      es: "Cinta rígida de aluminio para ductos + mástique para ductos",
      ru: "Жёсткая алюминиевая лента + мастика для металлических воздуховодов",
      specEn: "Listed metal-duct foil tape and fiber-reinforced mastic for all seams and round joints",
      specEs: "Cinta rígida de aluminio listada y mástique para sellar costuras y uniones redondas",
      specRu: "Сертифицированная алюминиевая лента и мастика для всех швов и стыков",
      qtyEn: "1 roll foil tape + 1 quart mastic",
      qtyEs: "1 rollo cinta + 1 cuarto mástique",
      qtyRu: "1 рулон ленты + 1 банка мастики",
      steps: [3]
    },
    {
      en: "1-1/2\" galvanized hanger strap + duct, strap & upper-bracket screws",
      es: "Fleje galvanizado perforado 1-1/2\" + tornillos para ducto, fleje y soporte",
      ru: "Перфорированная лента 1-1/2\" + саморезы для трубы, ленты и кронштейна",
      specEn: "#8 × 1/2\" sheet-metal screws + #10 × 1-1/2\" strap wood screws + #10 × 2-1/2\" bracket screws",
      specEs: "Pijas #8 × 1/2\" para ducto + tornillos #10 × 1-1/2\" para fleje + #10 × 2-1/2\" soporte",
      specRu: "Саморезы #8 × 1/2\" для трубы + #10 × 1-1/2\" для ленты + #10 × 2-1/2\" для кронштейна",
      qtyEn: "25-ft roll + 1 box 1/2\" + 1 box 1-1/2\" + pack 2-1/2\" screws",
      qtyEs: "Rollo 25 pies + cajas 1/2\" y 1-1/2\" + paquete 2-1/2\"",
      qtyRu: "Рулон 25 футов + упаковки саморезов 1/2\", 1-1/2\" и 2-1/2\"",
      steps: [1, 3, 4]
    },
    {
      en: "Red fireblock penetration caulk (121-1/2\" ceiling seal)",
      es: "Sellador rojo cortafuego para paso en plafón de 121-1/2\"",
      ru: "Красный огнестойкий герметик для прохода потолка 121-1/2\"",
      specEn: "Listed red fire-rated sealant gunned flush around the 6\" pipe at the ceiling plaster",
      specEs: "Sellador rojo cortafuego aplicado al ras alrededor del tubo de 6\" en plafón",
      specRu: "Красный огнестойкий герметик заподлицо вокруг трубы 6\" в потолке",
      qtyEn: "2 tubes (10 oz) red fireblock caulk",
      qtyEs: "2 tubos (10 oz) cortafuego rojo",
      qtyRu: "2 тубы (по 10 унций) огнестойкого герметика",
      steps: [5]
    },
    {
      en: "3-sided ceiling box 1×14 pine, four 2×2 corner cleats, 12\" 2×4 attic blocks & finish kit",
      es: "Pino 1×14 para caja de 3 lados, 4 tacos 2×2 en esquinas, bloques 2×4 de 12\" y acabado",
      ru: "Доска сосны 1×14 для П-образного короба, 4 угловых бруска 2×2, блоки 2×4 (12\") и отделка",
      specEn: "1×14 × 6-ft primed pine + 2×2 × 4-ft (four 1-1/2\" tall × 1-3/4\" side-out cleats) + 2×4 × 8-ft (two 12\" side blocks) + #10 × 3-1/2\" & #10 × 4\" screws + galvanized 16-gauge & 18-gauge nails + spackle, 1 quart stain-blocking primer (shellac/alkyd), caulk & 100% silicone",
      specEs: "Pino 1×14 × 6 pies + 2×2 × 4 pies (tacos con lado de 1-3/4\" hacia afuera del azulejo) + 2×4 × 8 pies (dos bloques de 12\") + tornillos #10 × 3-1/2\" y #10 × 4\" + clavos galvanizados cal. 16 y 18 + resanador, 1 cuarto de primer sellador de manchas, acrílico y silicón 100%",
      specRu: "Грунтованная сосна 1×14 × 6 футов + 2×2 × 4 фута (4 бруска 1-3/4\" от плитки) + 2×4 × 8 футов (два блока 12\") + саморезы #10 × 3-1/2\" и #10 × 4\" + оцинк. гвозди 16-gauge и 18-gauge + шпаклёвка, блокирующий грунт, акрил и 100% силикон",
      qtyEn: "1 board 1×14 + 2×2 + 2×4 + 1 box 3-1/2\" + 1 pack 4\" screws & finish kit",
      qtyEs: "1 tabla 1×14 + 2×2 + 2×4 + caja 3-1/2\" + paquete 4\" y kit",
      qtyRu: "1 доска 1×14 + 2×2 + 2×4 + саморезы 3-1/2\" и 4\" и набор",
      steps: [3, 5]
    }
  ];

  var EQUIPMENT_TOOLS = [
    {
      en: "Plumb bob with string (plus vertical plumb-dot laser) & 25-ft tape",
      es: "Plomada con hilo (o láser vertical de punto) y cinta de 25 pies",
      ru: "Отвес со шнуром (плюс вертикальный точечный лазер) и рулетка 25 футов",
      useEn: "Hangs down from 6\" ceiling hole to 33\" collar, then hangs from attic roof deck (or laser up) to mark roof",
      useEs: "Cuelga del plafón al cuello de 33\" y desde la cubierta del ático (o láser arriba) para marcar corte",
      useRu: "Опускается из отверстия 6\" к патрубку 33\", затем с настила крыши (или лазером вверх) для разметки выреза"
    },
    {
      en: "8-ft fiberglass step ladder, attic walk-board & headlamp",
      es: "Escalera de 8 pies, tablón para ático y lámpara frontal",
      ru: "Стремянка 8 футов, ходовая доска для чердака и налобный фонарь",
      useEn: "Safe reach to 121-1/2\" ceiling and across joists off attic walk-boards / 24\" attic walkway",
      useEs: "Alcance seguro al plafón de 121-1/2\" y apoyo sobre vigas desde pasillo del ático",
      useRu: "Безопасный доступ к потолку 121-1/2\" и опора по балкам от чердачного настила 24\""
    },
    {
      en: "6-1/2\" hole saw or reciprocating saw + long 1/8\" locator bit",
      es: "Sierra cortacírculos de 6-1/2\" o sierra sable + broca guía larga 1/8\"",
      ru: "Коронка 6-1/2\" или сабельная пила + длинное направляющее сверло 1/8\"",
      useEn: "Drills small locator hole from attic after holds clear and cuts 6-1/2\" opening between rafters",
      useEs: "Perfora guía desde el ático tras liberar esperas y corta abertura limpia de 6-1/2\" entre vigas",
      useRu: "Контрольное сверление с чердака после проверок и чистый вырез 6-1/2\" между стропилами"
    },
    {
      en: "Roofing trowel, cleaner, utility knife, rain plug & roofer gear",
      es: "Llana, limpiador, navaja, tapón de lluvia y equipo de techador",
      ru: "Кровельный шпатель, очиститель, нож, временная заглушка и инструмент кровельщика",
      useEn: "Licensed roofer bonds the 8\"–12\" tall flashing flange watertight into flat-roof surface",
      useEs: "El techador certificado integra la base del cono alto de 8\"–12\" a la cubierta de azotea plana",
      useRu: "Лицензированный кровельщик герметично вклеивает фланец конуса 8\"–12\" в мембрану плоской крыши"
    },
    {
      en: "Aviation tin snips (left/right) & 5-blade pipe crimper",
      es: "Tijeras de aviación para lámina y engargoladora de 5 hojas",
      ru: "Рычажные ножницы по металлу (левые/правые) и 5-лезвийный гофратор",
      useEn: "Cuts plain upper end of third 5-ft 26-gauge pipe section before lowering and trims square 4\" above cone",
      useEs: "Corta el extremo liso superior del tercer tramo calibre 26 antes de bajarlo y ajusta 4\" arriba del cono",
      useRu: "Подрезка гладкого верхнего конца третьей секции 26-gauge до опускания и точный срез 4\" выше конуса"
    },
    {
      en: "Impact driver / drill with 1/4\" hex, carbide/diamond tile bit (hammer off), 1/8\" pilot & #2 bits",
      es: "Atornillador / taladro con punta 1/4\", broca carburo/diamante (sin percusión), guía 1/8\" y puntas #2",
      ru: "Шуруповёрт / дрель с насадкой 1/4\", сверлом по плитке (без удара), сверлом 1/8\" и битами #2",
      useEn: "Drills upper bracket on tile (hammer off); pre-drills 2×2 cleats and drives 1/2\", 1-1/2\", 2-1/2\", 3-1/2\" & 4\" screws",
      useEs: "Perfora soporte superior sin golpe; guía de 1/8\" en tacos y atornilla pijas 1/2\" a 4\"",
      useRu: "Сверление плитки без удара, пилотные отверстия 1/8\" и крепёж саморезами от 1/2\" до 4\""
    },
    {
      en: "Foil-tape squeegee, 2\" mastic brush & 10-oz caulk gun",
      es: "Espátula para cinta aluminio, brocha de 2\" y pistola de calafateo",
      ru: "Шпатель для фольгированной ленты, кисть 2\" для мастики и пистолет для герметика",
      useEn: "Burnishes metal foil duct tape, coats mastic, and guns roof/fireblock/caulk/silicone",
      useEs: "Asienta cinta de aluminio, aplica mástique y sella azotea, plafón y azulejo",
      useRu: "Прикатка алюминиевой ленты, нанесение мастики и герметизация крыши, потолка и плитки"
    },
    {
      en: "Miter/table saw, 16-gauge finish & 18-gauge brad nailers, sanding sponge & brush",
      es: "Sierra, clavadoras calibre 16 y calibre 18, esponja de lija y brocha",
      ru: "Торцовочная/циркулярная пила, нейлеры 16-gauge и 18-gauge, шлифовальная губка и кисть",
      useEn: "Cuts and finishes the 3-sided 1×14 painted ceiling box on four 2×2 corner cleats",
      useEs: "Corta y detalla la caja pintada de 3 lados en pino 1×14 sobre 4 tacos 2×2",
      useRu: "Раскрой и чистовая отделка П-образного короба 1×14 на четырёх угловых брусках 2×2"
    },
    {
      en: "Cut-resistant gloves, safety glasses, N95 mask & garden hose",
      es: "Guantes anticorte, lentes, mascarilla N95 y manguera de prueba",
      ru: "Перчатки с защитой от порезов, защитные очки, респиратор N95 и садовый шланг",
      useEn: "Protects hands on 26-gauge edges and runs dry-weather flat-roof water test",
      useEs: "Protege manos con lámina calibre 26 y realiza prueba controlada de agua",
      useRu: "Защита рук от кромок стали 26-gauge и пролив кровельного прохода водой в сухую погоду"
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
      return esc(en) + '<div class="u4h-accent-fg" style="margin-top:4px;padding-top:4px;border-top:1px dashed rgba(100,116,139,0.28);font-size:0.93em;"><strong>ES:</strong> ' + esc(es || en) + '</div>';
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
        plasterOver1In: state.plasterOver1In,
        checked: state.checked,
        suppliesChecked: state.suppliesChecked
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
        if (typeof p.coverTopAffIn === "number" && p.coverTopAffIn >= 111 && p.coverTopAffIn <= 117) state.coverTopAffIn = p.coverTopAffIn;
        if (typeof p.plasterOver1In === "boolean") state.plasterOver1In = p.plasterOver1In;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
        if (p.suppliesChecked && typeof p.suppliesChecked === "object") state.suppliesChecked = p.suppliesChecked;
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
        labelEn: "Tar & Gravel",
        labelEs: "Asfalto y Grava",
        labelRu: "Битум с гравием",
        flashEn: "Licensed roofer scrapes gravel to smooth plies and beds the 8\"–12\" tall cone flange in compatible mastic and fabric.",
        flashEs: "El techador certificado retira grava hasta capas lisas y asienta la brida del cono de 8\"–12\" con mástique y malla.",
        flashRu: "Лицензированный кровельщик очищает гравий и утапливает фланец конуса 8\"–12\" в совместимую мастику с тканью."
      };
    }
    if (state.membrane === "tpo") {
      return {
        labelEn: "Smooth Single-Ply",
        labelEs: "Membrana Lisa",
        labelRu: "Гладкая мембрана",
        flashEn: "Licensed roofer heat-welds a coated metal tall-cone flange or listed 8\"–12\" single-ply boot curb (never asphalt cement).",
        flashEs: "El techador certificado termosuelda brida metálica recubierta o bota elevada de 8\"–12\" compatible (nunca cemento asfáltico).",
        flashRu: "Лицензированный кровельщик приваривает совместимый фланец или проходку 8\"–12\" под мембрану (без битума)."
      };
    }
    return {
      labelEn: "Granule Roll",
      labelEs: "Rollo Granulado",
      labelRu: "Рулонное покрытие",
      flashEn: "Licensed roofer bonds the 8\"–12\" tall cone with cold-applied roll adhesive or self-adhered plies (fire-watch if torched).",
      flashEs: "El techador certificado integra el cono de 8\"–12\" con adhesivo en frío o capas autoadheribles (vigilancia contra fuego si usa soplete).",
      flashRu: "Лицензированный кровельщик герметизирует конус 8\"–12\" холодным клеем или самоклеящейся заплатой."
    };
  }

  /* ── 5 PHONE-NATIVE 360-UNIT PROGRAMMATIC SVGS (>=10.6px text on 390px phone) ── */

  function buildStep1PlumbSvg() {
    var k = 2.0, ox = 18, oy = 32;
    var W = 66.25, H = 121.5;
    var svgW = 360, svgH = 314;
    function X(inS) { return (ox + inS * k).toFixed(1); }
    function Y(aff) { return (oy + (H - aff) * k).toFixed(1); }

    var collarAff = state.hoodAffIn + 10.75;
    var plateBottom = state.hd1BoxBottomIn - 0.75;
    var whipOk = (plateBottom - state.hoodAffIn) >= 12.0;
    var datumWord = state.bareSubfloor
      ? t("subfloor +3/4\" prov. — verify", "subpiso +3/4\" prov. — medir", "черн. пол +3/4\" — пров.")
      : t("finished floor", "piso terminado", "чист. пол");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 West Range Wall Hood Hang, Electrical Whip and 6-Inch Plumb Check">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="12" y="19" font-size="11.6" font-weight="800" fill="#0f172a">' + esc(t("Step 1 · Facing West (Equal X/Y Scale)", "Paso 1 · Mirando al Oeste (Escala Igual)", "Шаг 1 · Вид на запад (Равный масштаб)")) + '</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * k).toFixed(1) + '" height="' + (H * k).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="1.8"/>' +
      '<line x1="10" y1="' + Y(121.5) + '" x2="158" y2="' + Y(121.5) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + X(30) + '" y="' + (Number(Y(121.5)) - 4).toFixed(1) + '" width="' + (6 * k).toFixed(1) + '" height="8" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>' +
      '<line x1="' + X(33) + '" y1="' + Y(121.5) + '" x2="' + X(33) + '" y2="' + Y(collarAff) + '" stroke="#0f766e" stroke-width="2" stroke-dasharray="5 3"/>' +
      '<circle cx="' + X(33) + '" cy="' + (Number(Y(collarAff)) - 5).toFixed(1) + '" r="3.8" fill="#0f766e"/>' +
      '<rect x="' + X(34.25) + '" y="' + Y(state.hd1BoxBottomIn + 3) + '" width="' + (2 * k).toFixed(1) + '" height="' + (3 * k).toFixed(1) + '" fill="#dcfce7" stroke="#15803d" stroke-width="1.8"/>' +
      '<line x1="' + X(35.25) + '" y1="' + Y(state.hd1BoxBottomIn) + '" x2="' + X(35.25) + '" y2="' + Y(collarAff) + '" stroke="#15803d" stroke-width="2.2"/>' +
      '<polygon points="' + X(18.06) + ',' + Y(state.hoodAffIn) + ' ' + X(47.94) + ',' + Y(state.hoodAffIn) + ' ' + X(37.31) + ',' + Y(collarAff) + ' ' + X(28.69) + ',' + Y(collarAff) + '" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>' +
      '<rect x="' + X(0) + '" y="' + Y(36) + '" width="' + (18 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>' +
      '<rect x="' + X(18) + '" y="' + Y(36) + '" width="' + (30 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.5"/>' +
      '<text x="' + X(33) + '" y="' + Y(16) + '" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1e3a8a">Range</text>' +
      '<rect x="' + X(48) + '" y="' + Y(36) + '" width="' + (18 * k).toFixed(1) + '" height="' + (36 * k).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>' +
      '<line x1="10" y1="' + Y(0) + '" x2="158" y2="' + Y(0) + '" stroke="#0f172a" stroke-width="2.4"/>' +
      '<text x="' + X(0) + '" y="294" font-size="11.2" font-weight="700" fill="#0f766e">' + esc(t("0\" S", "0\" S", "0\" Ю")) + '</text>' +
      '<text x="' + X(33) + '" y="307" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">' + esc(t("33\" center", "33\" centro", "33\" центр")) + '</text>' +
      '<text x="' + X(66.25) + '" y="294" text-anchor="end" font-size="11.2" font-weight="700" fill="#0f766e">' + esc(t("66-1/4\" N", "66-1/4\" N", "66-1/4\" С")) + '</text>' +

      '<text x="166" y="48" font-size="11.8" font-weight="800" fill="#b45309">' + esc(t("6\" ceiling hole: ", "Hoyo 6\" plafón: ", "Отверстие 6\": ")) + esc(tapeMark(121.5)) + '</text>' +
      '<text x="166" y="65" font-size="11.4" fill="#334155">' + esc(t("Plumb down, then up in attic", "Plomada abajo y en el ático", "Отвес вниз, затем на чердаке")) + '</text>' +

      '<text x="166" y="102" font-size="11.8" font-weight="800" fill="#15803d">' + esc(t("Hood electrical box", "Caja eléctrica campana", "Коробка питания")) + '</text>' +
      '<text x="166" y="119" font-size="11.4" fill="#334155">' + esc(t("35-1/4\" plan — measure", "35-1/4\" plan — medir", "План 35-1/4\" — замерить")) + '</text>' +
      '<text x="166" y="136" font-size="11.4" font-weight="700" fill="#b91c1c">' + esc(t("Plate bottom: ", "Borde tapa: ", "Низ крышки: ")) + esc(tapeMark(plateBottom)) + '</text>' +
      '<text x="166" y="153" font-size="11.4" font-weight="700" fill="#b91c1c">' + esc(t("Wire 90° whip BEFORE pipe", "Conecta cable ANTES del tubo", "Кабель 90° ДО трубы")) + '</text>' +

      '<text x="166" y="192" font-size="11.8" font-weight="800" fill="#0f172a">' + esc(t("Hood bottom: ", "Base campana: ", "Низ вытяжки: ")) + esc(tapeMark(state.hoodAffIn)) + '</text>' +
      '<text x="166" y="209" font-size="11.3" fill="#475569">(' + esc(datumWord) + ')</text>' +
      '<text x="166" y="229" font-size="11.4" font-weight="800" fill="' + (whipOk ? "#15803d" : "#dc2626") + '">' + esc(whipOk ? t("PASS: at least 12\" below plate", "PASA: al menos 12\" bajo tapa", "НОРМА: от 12\" ниже крышки") : t("TOO HIGH: under 12\" below plate", "MUY ALTA: menos de 12\" a tapa", "ВЫСОКО: менее 12\" до крышки")) + '</text>' +
      '<text x="166" y="248" font-size="11.4" fill="#334155">' + esc(t("6\" hood collar: ", "Cuello 6\": ", "Патрубок 6\": ")) + esc(tapeMark(collarAff)) + '</text>' +
    '</svg></div>';
  }

  function buildStep2RoofCutSvg() {
    var mem = getMembraneSpec();
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 360 256" role="img" aria-label="Step 2 Clear Holds, Roof Clearances, Membrane Match and 6-1/2 Inch Cut (Not to Scale)">' +
      '<rect x="0" y="0" width="360" height="256" fill="#f8fafc" rx="8"/>' +
      '<text x="12" y="20" font-size="11.4" font-weight="800" fill="#0f172a">' + esc(t("Step 2 · Flat-Roof Cut (Diagram, Not to Scale)", "Paso 2 · Corte de Azotea (Sin Escala)", "Шаг 2 · Вырез крыши (Схема без масштаба)")) + '</text>' +
      '<rect x="28" y="48" width="304" height="8" fill="#334155"/>' +
      '<rect x="28" y="56" width="304" height="10" fill="#e2e8f0" stroke="#64748b"/>' +
      '<rect x="58" y="66" width="24" height="48" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/>' +
      '<rect x="278" y="66" width="24" height="48" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/>' +
      (state.rafterClear
        ? '<rect x="156" y="46" width="48" height="22" fill="#dcfce7" stroke="#15803d" stroke-width="2" stroke-dasharray="5 3"/>'
        : '<rect x="168" y="66" width="24" height="48" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>') +
      '<line x1="180" y1="30" x2="180" y2="124" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<text x="180" y="140" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0f766e">' + esc(t("Plumb mark from 66\" attic", "Marca de plomada desde ático 66\"", "Линия отвеса из чердака 66\"")) + '</text>' +

      '<text x="16" y="166" font-size="11.6" font-weight="800" fill="#b45309">' + esc(t("1. Clear holds & dry weather BEFORE 1/8\" drill", "1. Libera esperas y clima seco ANTES de broca 1/8\"", "1. Разрешение и сухая погода ДО сверла 1/8\"")) + '</text>' +
      '<text x="16" y="186" font-size="11.6" font-weight="800" fill="#0f172a">' + esc(t("2. Roofer matches cone: ", "2. Techador iguala: ", "2. Кровельщик подбирает: ")) + esc(t(mem.labelEn, mem.labelEs, mem.labelRu)) + '</text>' +
      '<text x="16" y="206" font-size="11.5" fill="#334155">' + esc(t("3. Keep 3 ft from lot/windows, 10 ft air intakes", "3. A 3 pies de linderos/ventanas y 10 pies de tomas", "3. Отступ 3 фута от окон/границ, 10 футов от притока")) + '</text>' +
      '<text x="16" y="226" font-size="11.6" font-weight="800" fill="' + (state.rafterClear ? "#15803d" : "#dc2626") + '">' + esc(state.rafterClear ? t("4. Bay clear: cut 6-1/2\" hole (pipe rises next)", "4. Claro libre: corta 6-1/2\" (tubo sube después)", "4. Пролёт чист: вырез 6-1/2\" (сначала труба)") : t("STOP: Rafter on mark — ask owner before cutting", "ALTO: Viga en marca — consulta a dueña antes", "СТОП: Балка на отметке — спросите владельца")) + '</text>' +
      '<text x="16" y="245" font-size="11.3" fill="#475569">' + esc(t("Leave old south-chase former kitchen duct alone", "Deja desconectado el ducto viejo del sur", "Старый южный канал оставить отключённым")) + '</text>' +
    '</svg></div>';
  }

  function buildStep3PipeSvg() {
    var collarAff = state.hoodAffIn + 10.75;
    var kitchenRise = 121.5 - collarAff;
    var trimAboveRoof = state.coneHeightIn + 4;
    var totalIn = kitchenRise + 9 + 66 + 10 + trimAboveRoof;
    var ftWhole = Math.floor(totalIn / 12);
    var inRem = fmtIn(totalIn - ftWhole * 12).replace('"', " in");
    var totalFtIn = ftWhole + " ft " + inRem;
    var preCutEst = fmtIn(10.25 + 1.5 + trimAboveRoof);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 360 280" role="img" aria-label="Step 3 Diagram Not to Scale: Three 6-Inch Pipe Sections All Crimped Ends Down Plus Two 12-Inch Side 2x4 Attic Blocks">' +
      '<rect x="0" y="0" width="360" height="280" fill="#f8fafc" rx="8"/>' +
      '<text x="12" y="19" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(t("Step 3 · 3 Pipe Sections (Diagram, Not to Scale)", "Paso 3 · 3 Tramos de Tubo (Diagrama Sin Escala)", "Шаг 3 · 3 секции трубы (Схема без масштаба)")) + '</text>' +
      '<line x1="14" y1="60" x2="142" y2="60" stroke="#0f172a" stroke-width="2.4"/>' +
      '<text x="16" y="51" font-size="11.1" font-weight="700" fill="#0f172a">' + esc(t("Roof deck", "Azotea", "Крыша")) + '</text>' +
      '<line x1="14" y1="162" x2="142" y2="162" stroke="#0f172a" stroke-width="2.2"/>' +
      '<text x="16" y="112" font-size="11.2" font-weight="800" fill="#0f766e">' + esc(t("66\" Attic", "Ático 66\"", "Чердак 66\"")) + '</text>' +
      '<text x="16" y="128" font-size="10.9" fill="#475569">(5 ft 6 in)</text>' +
      '<text x="16" y="177" font-size="10.9" fill="#475569">' + esc(t("Ceiling", "Plafón", "Потолок")) + '</text>' +
      '<rect x="54" y="152" width="22" height="10" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>' +
      '<rect x="112" y="152" width="22" height="10" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>' +
      '<rect x="80" y="32" width="26" height="190" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>' +
      /* Hood canopy & 6-inch collar at bottom (y=222..250) */
      '<rect x="78" y="218" width="30" height="8" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.6"/>' +
      '<polygon points="54,250 132,250 108,226 78,226" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.7"/>' +
      '<line x1="77" y1="90" x2="109" y2="90" stroke="#b45309" stroke-width="2.4"/>' +
      '<line x1="77" y1="132" x2="109" y2="132" stroke="#b45309" stroke-width="2.4"/>' +
      '<line x1="67" y1="76" x2="122" y2="76" stroke="#15803d" stroke-width="2.4"/>' +
      '<line x1="67" y1="120" x2="122" y2="120" stroke="#15803d" stroke-width="2.4"/>' +
      /* Dashed horizontal leader lines connecting each part to its right-side callout */
      '<line x1="108" y1="46" x2="152" y2="46" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>' +
      '<line x1="112" y1="96" x2="152" y2="96" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>' +
      '<line x1="136" y1="156" x2="152" y2="156" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>' +
      '<line x1="112" y1="222" x2="152" y2="222" stroke="#64748b" stroke-width="1" stroke-dasharray="3 2"/>' +

      '<text x="156" y="44" font-size="11.4" font-weight="800" fill="#0f766e">' + esc(t("Cut plain top end: ~" + preCutEst, "Corte liso superior: ~" + preCutEst, "Верхний срез: ~" + preCutEst)) + '</text>' +
      '<text x="156" y="60" font-size="11.2" fill="#334155">' + esc(t("Pipe top " + trimAboveRoof + "\" above roof deck", "Tubo sube " + trimAboveRoof + "\" sobre azotea", "Выступ " + trimAboveRoof + "\" над крышей")) + '</text>' +

      '<text x="156" y="94" font-size="11.4" font-weight="800" fill="#15803d">' + esc(t("All 3 sticks: crimp DOWN", "Los 3 tramos: corrugado ABAJO", "Все 3 секции: гофрой ВНИЗ")) + '</text>' +
      '<text x="156" y="110" font-size="11.2" fill="#334155">' + esc(t("Strap into rafter sides only", "Fleje solo al costado de vigas", "Лента только в бок стропил")) + '</text>' +

      '<text x="156" y="148" font-size="11.4" font-weight="800" fill="#92400e">' + esc(t("Two 12\" side 2×4 blocks", "Dos bloques 2×4 de 12\"", "Два боковых блока 2×4 (12\")")) + '</text>' +
      '<text x="156" y="164" font-size="11.2" fill="#334155">' + esc(t("Flush beside hole (~1/4\" off pipe)", "Al ras del hoyo (~1/4\" al tubo)", "У края проёма (~1/4\" от трубы)")) + '</text>' +

      '<text x="156" y="214" font-size="11.4" font-weight="800" fill="#b45309">' + esc(t("Lower 1st stick from 66\" attic", "Baja 1er tramo desde ático 66\"", "Опустите 1-ю секцию с чердака")) + '</text>' +
      '<text x="156" y="230" font-size="11.2" fill="#334155">' + esc(t("1-1/2\" in collar; 3 screws + seal", "1-1/2\" en cuello; 3 pijas + sello", "1-1/2\" в патрубок; 3 самореза")) + '</text>' +

      '<text x="156" y="264" font-size="11.4" font-weight="800" fill="#0f172a">' + esc(t("Total: ", "Total: ", "Всего: ")) + esc(fmtIn(totalIn)) + ' (' + esc(totalFtIn) + ')</text>' +
    '</svg></div>';
  }

  function buildStep4FlashingCapSvg() {
    var trimAboveRoof = state.coneHeightIn + 4;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 360 264" role="img" aria-label="Step 4 Diagram Not to Scale: Tall 8 to 12 Inch Flat-Roof Flashing Cone, Storm Collar and Gooseneck Cap">' +
      '<rect x="0" y="0" width="360" height="264" fill="#f8fafc" rx="8"/>' +
      '<text x="12" y="19" font-size="11.3" font-weight="800" fill="#0f172a">' + esc(t("Step 4 · " + state.coneHeightIn + "\" Cone & Cap (Diagram, Not to Scale)", "Paso 4 · Cono " + state.coneHeightIn + "\" y Gorro (Sin Escala)", "Шаг 4 · Конус " + state.coneHeightIn + "\" и оголовок (Без масштаба)")) + '</text>' +
      '<text x="12" y="37" text-anchor="start" font-size="11.0" font-weight="800" fill="#92400e">' + esc(t("12\"–18\" clear above roof", "12\"–18\" libre sobre azotea", "12\"–18\" над крышей")) + '</text>' +
      '<rect x="58" y="66" width="28" height="144" fill="#ccfbf1" stroke="#0f766e" stroke-width="2"/>' +
      '<line x1="18" y1="158" x2="128" y2="158" stroke="#b45309" stroke-width="3.6"/>' +
      '<polygon points="34,158 110,158 90,110 54,110" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>' +
      '<polygon points="50,108 94,108 88,100 56,100" fill="#fde68a" stroke="#92400e" stroke-width="1.5"/>' +
      '<path d="M 54 96 L 54 48 L 116 48 L 124 82 L 88 82" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>' +
      '<line x1="92" y1="54" x2="105" y2="76" stroke="#b45309" stroke-width="2.2"/>' +
      /* Dimension arrow strictly above roof deck (y=82 cap opening down to y=158 roof deck) */
      '<line x1="130" y1="82" x2="130" y2="158" stroke="#92400e" stroke-width="1.6"/>' +
      '<line x1="126" y1="82" x2="134" y2="82" stroke="#92400e" stroke-width="1.6"/>' +
      '<line x1="126" y1="158" x2="134" y2="158" stroke="#92400e" stroke-width="1.6"/>' +
      '<rect x="14" y="158" width="122" height="6" fill="#334155"/>' +
      '<rect x="14" y="164" width="122" height="9" fill="#e2e8f0" stroke="#64748b"/>' +
      '<text x="72" y="232" text-anchor="middle" font-size="11.1" font-weight="700" fill="#475569">' + esc(t("Roof deck & rafters", "Azotea y vigas", "Настил крыши")) + '</text>' +

      '<text x="146" y="50" font-size="11.6" font-weight="800" fill="#b45309">' + esc(t("1. Slide " + state.coneHeightIn + "\" tall cone down", "1. Desliza cono alto de " + state.coneHeightIn + "\"", "1. Наденьте конус " + state.coneHeightIn + "\"")) + '</text>' +
      '<text x="146" y="67" font-size="11.3" fill="#334155">' + esc(t("Roofer bonds flange watertight", "Techador sella brida en techo", "Кровельщик вклеивает фланец")) + '</text>' +

      '<text x="146" y="100" font-size="11.6" font-weight="800" fill="#92400e">' + esc(t("2. Pipe top " + trimAboveRoof + "\" above deck", "2. Tubo " + trimAboveRoof + "\" sobre azotea", "2. Труба " + trimAboveRoof + "\" над крышей")) + '</text>' +
      '<text x="146" y="117" font-size="11.3" fill="#334155">' + esc(t("Storm collar 1/4\" above cone", "Collarín 1/4\" arriba del cono", "Хомут на 1/4\" выше конуса")) + '</text>' +

      '<text x="146" y="152" font-size="11.6" font-weight="800" fill="#0f172a">' + esc(t("3. Raised 6\" gooseneck cap", "3. Gorro cuello de ganso 6\"", "3. Высокий оголовок 6\"")) + '</text>' +
      '<text x="146" y="169" font-size="11.3" fill="#334155">' + esc(t("12\"–18\" clear + pest screen", "12\"–18\" libre + malla", "12\"–18\" + защитная сетка")) + '</text>' +

      '<text x="146" y="204" font-size="11.6" font-weight="800" fill="#15803d">' + esc(t("4. Dry-weather hose test", "4. Prueba de agua en seco", "4. Пролив водой в сухую погоду")) + '</text>' +
      '<text x="146" y="221" font-size="11.3" fill="#334155">' + esc(t("Check attic dry + 3 fan speeds", "Ático seco + 3 velocidades", "Чердак сухой + 3 скорости")) + '</text>' +
    '</svg></div>';
  }

  function buildStep5CeilingBoxSvg() {
    var gapIn = Math.max(2, 121.5 - state.coverTopAffIn) + 1.0;
    /* Equal X/Y scale: k = 10.0 u/in -> 6" pipe = r=30 (diameter 60 u, x=62..122), 6" scale bar = 60 u (x=62..122) */
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 360 266" role="img" aria-label="Step 5 Equal-Scale Top-Down Ceiling Box With Four 2x2 Corner Cleats and 1x14 Pine Cuts">' +
      '<rect x="0" y="0" width="360" height="266" fill="#f8fafc" rx="8"/>' +
      '<text x="12" y="20" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("Step 5 · Top-Down Ceiling Box (Equal X/Y Scale)", "Paso 5 · Planta de Caja en Plafón (Escala Igual)", "Шаг 5 · План короба у потолка (Равный масштаб)")) + '</text>' +
      '<rect x="14" y="34" width="156" height="16" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>' +
      '<text x="19" y="46" font-size="11.0" font-weight="700" fill="#0f766e">S</text>' +
      '<text x="92" y="46" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">' + esc(t("West wall tile", "Azulejo oeste", "Плитка стены")) + '</text>' +
      '<text x="165" y="46" text-anchor="end" font-size="11.0" font-weight="700" fill="#0f766e">N</text>' +
      '<line x1="14" y1="50" x2="170" y2="50" stroke="#0f172a" stroke-width="2"/>' +

      /* 3-sided 1x14 pine box at k=10 u/in: front 10.375" (103.8 u), sides 3/4" x 7.625" (7.5 x 76.25 u) */
      '<rect x="40.1" y="50.0" width="7.5" height="76.3" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>' +
      '<rect x="136.4" y="50.0" width="7.5" height="76.3" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>' +
      '<rect x="40.1" y="126.3" width="103.8" height="7.5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>' +

      /* Four 2x2 corner cleats (1.5" x 1.75" = 15.0 x 17.5 u) */
      '<rect x="47.6" y="50.0" width="15.0" height="17.5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>' +
      '<rect x="121.4" y="50.0" width="15.0" height="17.5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>' +
      '<rect x="47.6" y="108.8" width="15.0" height="17.5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>' +
      '<rect x="121.4" y="108.8" width="15.0" height="17.5" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>' +

      /* Inner 8-5/8" x 7-1/2" cover (86.25 x 75.0 u) */
      '<rect x="48.9" y="50.0" width="86.3" height="75.0" fill="none" stroke="#334155" stroke-width="1.2" stroke-dasharray="4 2"/>' +

      /* Projection lines from 6" pipe (x=62..122) straight down to 6" scale bar (x=62..122) */
      '<line x1="62.0" y1="87.5" x2="62.0" y2="164.0" stroke="#94a3b8" stroke-width="0.9" stroke-dasharray="3 2"/>' +
      '<line x1="122.0" y1="87.5" x2="122.0" y2="164.0" stroke="#94a3b8" stroke-width="0.9" stroke-dasharray="3 2"/>' +
      '<circle cx="92.0" cy="87.5" r="30.0" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.9"/>' +
      '<text x="92.0" y="85" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f766e">6" Pipe</text>' +
      '<text x="92.0" y="100" text-anchor="middle" font-size="10.4" fill="#0f172a">at 33"</text>' +

      '<line x1="62.0" y1="164" x2="122.0" y2="164" stroke="#0f172a" stroke-width="2.2"/>' +
      '<line x1="62.0" y1="159" x2="62.0" y2="169" stroke="#0f172a" stroke-width="1.6"/>' +
      '<line x1="122.0" y1="159" x2="122.0" y2="169" stroke="#0f172a" stroke-width="1.6"/>' +
      '<text x="92.0" y="182" text-anchor="middle" font-size="11.2" font-weight="700" fill="#0f172a">' + esc(t("6\" scale bar", "Escala 6\"", "Шкала 6\"")) + '</text>' +
      '<text x="92.0" y="197" text-anchor="middle" font-size="10.8" fill="#475569">' + esc(t("(equal X/Y scale)", "(escala X/Y igual)", "(равный масштаб)")) + '</text>' +

      '<text x="178" y="48" font-size="11.5" font-weight="800" fill="#dc2626">' + esc(t("1. Red fireblock caulk", "1. Cortafuego rojo", "1. Огнестойкий герметик")) + '</text>' +
      '<text x="178" y="64" font-size="11.2" fill="#334155">' + esc(t("Gunned flush at ceiling", "Aplicado al ras en plafón", "Заподлицо в потолке")) + '</text>' +

      '<text x="178" y="92" font-size="11.5" font-weight="800" fill="#15803d">' + esc(t("2. Lower cover, screw cleats", "2. Baja cubierta, 4 tacos", "2. Опустите кожух, 4 бруска")) + '</text>' +
      '<text x="178" y="108" font-size="11.2" fill="#334155">' + esc(t("Four 2×2 cleats (9/16\" clear)", "Cuatro 2×2 (9/16\" libres)", "Четыре 2×2 (зазор 9/16\")")) + '</text>' +
      '<text x="178" y="124" font-size="11.2" fill="#334155">' + esc(state.plasterOver1In ? t("#10 × 4\" into 12\" 2×4 blocks", "#10 × 4\" a bloques de 12\"", "#10 × 4\" в блоки 12\"") : t("#10 × 3-1/2\" into 12\" 2×4s", "#10 × 3-1/2\" a bloques 12\"", "#10 × 3-1/2\" в блоки 12\"")) + '</text>' +

      '<text x="178" y="152" font-size="11.5" font-weight="800" fill="#0f172a">' + esc(t("3. 1×14 pine box: ", "3. Caja pino 1×14: ", "3. Короб 1×14: ")) + esc(fmtIn(gapIn)) + '</text>' +
      '<text x="178" y="168" font-size="11.2" fill="#334155">' + esc(t("Prime all 6 faces before nail", "Imprima 6 caras antes", "Грунт 6 граней до сборки")) + '</text>' +
      '<text x="178" y="188" font-size="11.2" fill="#0f766e">' + esc(t("Fill, sand, caulk, then paint", "Resanar, lijar, sellar, pintar", "Шпаклёвка, шлифовка, краска")) + '</text>' +
      '<text x="178" y="204" font-size="11.2" fill="#0f766e">' + esc(t("100% silicone at tile last", "Silicón 100% al azulejo al final", "100% силикон к плитке в конце")) + '</text>' +
      '<text x="178" y="226" font-size="11.1" font-weight="700" fill="#92400e">' + esc(t("Ask owner paint color first", "Confirma color con dueña", "Уточните цвет у владельца")) + '</text>' +
    '</svg></div>';
  }

  function renderStepFieldControls(stepNum) {
    if (stepNum === 1) {
      var plateBottom = state.hd1BoxBottomIn - 0.75;
      var gapIn = plateBottom - state.hoodAffIn;
      var whipOk = gapIn >= 12.0;
      var hoodMark = tapeMark(state.hoodAffIn);
      var collarMark = tapeMark(state.hoodAffIn + 10.75);
      var maxHoodMark = tapeMark(plateBottom - 12.0);
      var provNote = state.bareSubfloor ? t(" (+3/4\" prov. — verify)", " (+3/4\" prov. — medir)", " (+3/4\" пров.)") : "";
      var tipTxt = whipOk
        ? t("Pass: " + fmtIn(gapIn) + " whip gap (12\" min). Mark hood " + hoodMark + ", collar " + collarMark + provNote + ".",
            "Pasa: " + fmtIn(gapIn) + " libres a tapa (mín. 12\"). Marca campana " + hoodMark + ", cuello " + collarMark + provNote + ".",
            "Норма: " + fmtIn(gapIn) + " до крышки (мин. 12\"). Вытяжка " + hoodMark + ", патрубок " + collarMark + provNote + ".")
        : t("Stop: only " + fmtIn(gapIn) + " below plate (need 12\"). Lower hood to " + maxHoodMark + " or below.",
            "Alto: solo " + fmtIn(gapIn) + " bajo tapa (mín. 12\"). Baja campana a " + maxHoodMark + " o menos.",
            "Стоп: всего " + fmtIn(gapIn) + " до крышки (нужно 12\"). Опустите до " + maxHoodMark + ".");
      return '<div class="u4h-info-box u4h-field-ctrl-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Adjust to Your Wall", "Ajusta a Tu Muro", "Подстройка под замеры")) + '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Floor:", "Piso:", "Пол:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            '<button type="button" class="u4h-pill' + (!state.bareSubfloor ? " is-active" : "") + '" data-floor-bare="0">' + esc(t("Finished", "Terminado", "Чистовой")) + '</button>' +
            '<button type="button" class="u4h-pill' + (state.bareSubfloor ? " is-active" : "") + '" data-floor-bare="1">' + esc(t("Subfloor (+3/4\" prov.)", "Subpiso (+3/4\" prov.)", "Черновой (+3/4\" пров.)")) + '</button>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Hood bottom:", "Base campana:", "Низ вытяжки:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            [66, 67, 68, 70].map(function (h) {
              var lbl = h === 67 ? (h + "\"" + t(" (plan)", " (plan)", " (план)")) : (h + "\"");
              return '<button type="button" class="u4h-pill' + (state.hoodAffIn === h ? " is-active" : "") + '" data-hood-h="' + h + '">' + esc(lbl) + '</button>';
            }).join("") +
          '</div>' +
        '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Electrical plate bottom:", "Borde inferior tapa:", "Низ крышки коробки:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            [83, 84.5, 86].map(function (bh) {
              var pb = fmtIn(bh - 0.75);
              return '<button type="button" class="u4h-pill' + (state.hd1BoxBottomIn === bh ? " is-active" : "") + '" data-box-h="' + bh + '">' + esc(pb) + '</button>';
            }).join("") +
          '</div>' +
        '</div>' +
        '<p class="u4h-live-tip' + (whipOk ? "" : " is-warn") + '">' + esc(tipTxt) + '</p>' +
      '</div>';
    }
    if (stepNum === 2) {
      var mem = getMembraneSpec();
      var step2Tip = state.rafterClear
        ? t(mem.flashEn, mem.flashEs, mem.flashRu)
        : t("STOP: Do not cut a roof rafter or add an elbow. Drop a photo pin and ask the owner.",
            "ALTO: No cortes una viga ni agregues codos. Deja un pin con foto y consulta a la dueña.",
            "СТОП: Не режьте балку крыши и не ставьте отводы. Отметьте пин с фото и спросите владельца.");
      return '<div class="u4h-info-box u4h-field-ctrl-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Match Roof & Rafters", "Superficie y Vigas", "Крыша и стропила")) + '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Flat-roof surface (licensed roofer checks):", "Cubierta (revisa techador):", "Покрытие (кровельщик):")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            '<button type="button" class="u4h-pill' + (state.membrane === "sbs" ? " is-active" : "") + '" data-mem="sbs">' + esc(t("Granule Roll", "Rollo Granulado", "Рулонное покрытие")) + '</button>' +
            '<button type="button" class="u4h-pill' + (state.membrane === "bur" ? " is-active" : "") + '" data-mem="bur">' + esc(t("Tar & Gravel", "Asfalto y Grava", "Битум + гравий")) + '</button>' +
            '<button type="button" class="u4h-pill' + (state.membrane === "tpo" ? " is-active" : "") + '" data-mem="tpo">' + esc(t("Smooth Single-Ply", "Membrana Lisa", "Гладкая мембрана")) + '</button>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Rafter bay at plumb mark:", "Vigas en plomada:", "Пролёт стропил:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            '<button type="button" class="u4h-pill' + (state.rafterClear ? " is-active" : "") + '" data-rafter="1">' + esc(t("Bay clear", "Claro libre", "Свободно")) + '</button>' +
            '<button type="button" class="u4h-pill' + (!state.rafterClear ? " is-active" : "") + '" data-rafter="0">' + esc(t("Hits rafter", "Toca viga", "Попало в балку")) + '</button>' +
          '</div>' +
        '</div>' +
        '<p class="u4h-live-tip' + (state.rafterClear ? "" : " is-warn") + '">' + esc(step2Tip) + '</p>' +
      '</div>';
    }
    if (stepNum === 3 || stepNum === 4) {
      var trimIn = state.coneHeightIn + 4;
      var preCutIn = fmtIn(10.25 + 1.5 + trimIn);
      var coneTip = stepNum === 3
        ? t("Cut plain upper end of 3rd stick to ~" + preCutIn + " (middle pipe top to roof deck + 1-1/2\" + " + state.coneHeightIn + "\" cone + 4\").",
            "Corta el extremo liso superior del 3er tramo a ~" + preCutIn + " (tope del tramo medio al techo + 1-1/2\" + cono " + state.coneHeightIn + "\" + 4\").",
            "Подрежьте гладкий верх 3-й секции до ~" + preCutIn + " (от верха средней трубы до крыши + 1-1/2\" + конус " + state.coneHeightIn + "\" + 4\").")
        : t("Trim plain upper pipe end square " + trimIn + "\" above roof deck (" + state.coneHeightIn + "\" cone + 4\") for storm collar and cap.",
            "Corta el tubo a escuadra a " + trimIn + "\" sobre azotea (cono " + state.coneHeightIn + "\" + 4\") para collarín y gorro.",
            "Подрежьте трубу ровно на " + trimIn + "\" над крышей (конус " + state.coneHeightIn + "\" + 4\") под хомут и оголовок.");
      return '<div class="u4h-info-box u4h-field-ctrl-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Match Tall Flashing Cone", "Altura del Cono Alto", "Высота кровельного конуса")) + '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Cone height:", "Cono:", "Конус:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            [8, 10, 12].map(function (ch) {
              var lbl = ch === 10 ? (ch + "\"" + t(" (nominal)", " (nominal)", " (номинал)")) : (ch + "\"");
              return '<button type="button" class="u4h-pill' + (state.coneHeightIn === ch ? " is-active" : "") + '" data-cone-h="' + ch + '">' + esc(lbl) + '</button>';
            }).join("") +
          '</div>' +
        '</div>' +
        '<p class="u4h-live-tip">' + esc(coneTip) + '</p>' +
      '</div>';
    }
    if (stepNum === 5) {
      var boxH = fmtIn(122.5 - state.coverTopAffIn);
      var screwLen = state.plasterOver1In ? '#10 × 4"' : '#10 × 3-1/2"';
      return '<div class="u4h-info-box u4h-field-ctrl-box" style="margin-top:10px;border-left:4px solid #0f766e;">' +
        '<div class="u4h-info-title">' + esc(t("Match Plaster & Cover Height", "Espesor de Yeso y Cubierta", "Толщина потолка и кожух")) + '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Ceiling plaster + lath:", "Yeso + listón:", "Штукатурка:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            '<button type="button" class="u4h-pill' + (!state.plasterOver1In ? " is-active" : "") + '" data-plaster="0">' + esc(t("Up to 1\" (3-1/2\" screws)", "Hasta 1\" (pija 3-1/2\")", "До 1\" (саморез 3-1/2\")")) + '</button>' +
            '<button type="button" class="u4h-pill' + (state.plasterOver1In ? " is-active" : "") + '" data-plaster="1">' + esc(t("1\"–1-1/2\" (4\" screws)", "1\"–1-1/2\" (pija 4\")", "1\"–1-1/2\" (саморез 4\")")) + '</button>' +
          '</div>' +
        '</div>' +
        '<div class="u4h-ctrl-group">' +
          '<span class="u4h-ctrl-lbl">' + esc(t("Measured cover top:", "Tope de cubierta:", "Верх кожуха:")) + '</span>' +
          '<div class="u4h-ctrl-pills">' +
            [111, 114, 116, 117].map(function (c) {
              var lbl = c === 114 ? (c + "\"" + t(" (nominal)", " (nominal)", " (номинал)")) : (c + "\"");
              return '<button type="button" class="u4h-pill' + (state.coverTopAffIn === c ? " is-active" : "") + '" data-cov-h="' + c + '">' + esc(lbl) + '</button>';
            }).join("") +
          '</div>' +
        '</div>' +
        '<p class="u4h-live-tip">' + esc(t("Cut 1×14 box " + boxH + " tall and drive four " + screwLen + " cleat screws into 12\" blocks.", "Corta caja 1×14 de " + boxH + " y usa cuatro tornillos " + screwLen + " en bloques de 12\".", "Высота короба 1×14 — " + boxH + "; крепите 4 бруска саморезами " + screwLen + ".")) + '</p>' +
      '</div>';
    }
    return "";
  }

  function renderFullEquipmentAndSuppliesDrawer() {
    var gotCount = 0;
    SUPPLIES_SCHEDULE.forEach(function (_, idx) {
      if (state.suppliesChecked["sup_" + idx]) gotCount += 1;
    });
    var gotBadge = ' (' + gotCount + '/' + SUPPLIES_SCHEDULE.length + ' ' + t("checked", "marcados", "отмечено") + ')';
    var html = '<details id="u4hSuppliesDrawer" class="u4h-card"' + (state.drawerOpen ? " open" : "") + ' style="margin-top:12px;padding:10px 14px;">' +
      '<summary class="u4h-accent-fg" style="cursor:pointer;font-weight:800;">🧰 ' +
        esc(t("Full Equipment, Tools, Supplies Buy List & PDFs" + gotBadge + " ▾", "Equipo, Herramientas, Materiales y PDFs" + gotBadge + " ▾", "Инструмент, материалы и PDF" + gotBadge + " ▾")) +
      '</summary>' +
      '<div style="margin-top:10px;">' +
        '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px;">' +
          '<a class="u4h-btn is-primary" href="./guided-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("⬇ Dedicated Guided Plan PDF (9 pp)", "⬇ PDF Guía Paso a Paso (9 págs.)", "⬇ Пошаговый PDF (9 стр.)")) + '</a>' +
          '<a class="u4h-btn" href="./builder-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("⬇ Builder Plan PDF (5 pp)", "⬇ PDF Plano de Obra (5 págs.)", "⬇ Строительный PDF (5 стр.)")) + '</a>' +
          '<a class="u4h-btn" href="../kitchen-west-ks4/index.html" style="text-decoration:none;font-size:0.82rem;">' + esc(t("← West Range Wall Plan", "← Plan Muro de Estufa", "← План западной стены")) + '</a>' +
          '<a class="u4h-btn" href="../../documents/manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("Zephyr Hood Manual", "Manual Campana Zephyr", "Инструкция Zephyr")) + '</a>' +
          '<a class="u4h-btn" href="../../documents/manuals/Viking-VGCC5304BSS-Installation-Manual.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.82rem;">' + esc(t("Viking Range Manual", "Manual Estufa Viking", "Инструкция Viking")) + '</a>' +
        '</div>' +
        '<h3 class="u4h-section-title" style="margin:0 0 6px;">' + esc(t("1. Supplies to Buy (Tap items to check off as you shop or stage)", "1. Materiales a Comprar (Toca cada renglón para marcar en tienda u obra)", "1. Материалы к покупке (отмечайте купленное)")) + '</h3>' +
        '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
          '<th>' + esc(t("Supply Item", "Material", "Материал")) + '</th>' +
          '<th>' + esc(t("Specification", "Especificación", "Спецификация")) + '</th>' +
          '<th>' + esc(t("Buy Quantity", "Cantidad", "Кол-во")) + '</th>' +
        '</tr></thead><tbody>';

    SUPPLIES_SCHEDULE.forEach(function (m, sIdx) {
      var sid = "sup_" + sIdx;
      var sDone = Boolean(state.suppliesChecked[sid]);
      html += '<tr style="' + (sDone ? "opacity:0.74;" : "") + '">' +
        '<td><label class="u4h-supply-title-label">' +
          '<input type="checkbox" data-sup-chk="' + sid + '"' + (sDone ? " checked" : "") + ' aria-label="' + esc(m.en) + '">' +
          '<strong>' + esc(t(m.en, m.es, m.ru)) + '</strong>' +
        '</label></td>' +
        '<td>' + esc(t(m.specEn, m.specEs, m.specRu)) + '</td>' +
        '<td><span class="u4h-qty-badge">' + esc(t(m.qtyEn, m.qtyEs, m.qtyRu)) + '</span></td></tr>';
    });

    html += '</tbody></table></div>' +
      '<h3 class="u4h-section-title" style="margin:12px 0 6px;">' + esc(t("2. Equipment & Tools Needed on Site", "2. Equipo y Herramientas Necesarias", "2. Необходимый инструмент")) + '</h3>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>' + esc(t("Equipment / Tool", "Herramienta / Equipo", "Инструмент")) + '</th>' +
        '<th>' + esc(t("Purpose on This Job", "Uso en Esta Instalación", "Назначение")) + '</th>' +
      '</tr></thead><tbody>';

    EQUIPMENT_TOOLS.forEach(function (tl) {
      html += '<tr><td><strong>' + esc(t(tl.en, tl.es, tl.ru)) + '</strong></td>' +
        '<td>' + esc(t(tl.useEn, tl.useEs, tl.useRu)) + '</td></tr>';
    });

    html += '</tbody></table></div>' +
      '<h3 class="u4h-section-title" style="margin:12px 0 6px;">' + esc(t("3. Open Owner Choices & On-Site Notes", "3. Decisiones Abiertas y Notas en Obra", "3. Открытые решения владельца и заметки")) + '</h3>' +
      '<ul style="margin:0;padding-left:18px;font-size:0.86rem;">' +
        '<li>' + esc(t("OPEN (Recommended, drawn here, waiting for owner's OK): 8\"–12\" tall-cone flat-roof flashing + 6\" storm collar + raised 6\" gooseneck cap (12\"–18\" clear above roof) and 3-sided 1×14 primed pine ceiling box on four 2×2 corner cleats.", "ABIERTO (Recomendado, dibujado aquí, esperando confirmación de dueña): cono alto 8\"–12\" + collarín 6\" + gorro cuello de ganso 6\" (12\"–18\" libre) y caja de pino 1×14 de 3 lados sobre cuatro tacos 2×2.", "ОТКРЫТО (Рекомендовано на чертеже, ждёт подтверждения владельца): высокий конус 8\"–12\" + хомут 6\" + оголовок 6\" (12\"–18\" над крышей) и П-образный короб 1×14 на 4 угловых брусках 2×2.")) + '</li>' +
        '<li>' + esc(t("Site & companion-plan state: Zephyr 30\" range hood is on site and the 1-gang hood electrical box on Circuit 7 is roughed in (confirmed; measure planned 35-1/4\" position & cover-plate bottom). Verify West-wall wood hood backing before wall close-in and finish wall tile under the West Range Wall Plan before final hood hang.", "Estado en obra y plan vecino: la campana Zephyr 30\" está en obra y la caja eléctrica 1-gang en Circuito 7 está instalada (confirmada; medir posición planeada 35-1/4\" y borde de tapa). Verificar refuerzos de madera antes de cerrar el muro y terminar el azulejo bajo el Plan del Muro de Estufa antes del montaje final.", "Состояние на объекте: вытяжка Zephyr 30\" на месте, коробка питания 1-gang на линии 7 заложена (подтверждено; замерить позицию 35-1/4\" и низ крышки). Проверить деревянные закладные до зашивки стены и завершить укладку плитки до финальной навески.")) + '</li>' +
        '<li>' + esc(t("OPEN — Makeup-air check (resolve before roof cut): heating contractor confirms enough fresh air enters the flat so the 685 cubic-feet-per-minute hood cannot pull gas-furnace exhaust backward; crew waits for owner's go.", "ABIERTO — Revisión de aire de reposición (resolver antes de cortar azotea): el técnico de calefacción confirma entrada de aire fresco suficiente para que la campana no invierta el tiro del calefactor a gas; esperar autorización de dueña.", "ОТКРЫТО — Проверка приточного воздуха (до резки крыши): специалист по отоплению подтверждает достаточный приток воздуха без обратной тяги газовой печи; ждать разрешения владельца.")) + '</li>' +
        '<li>' + esc(t("OPEN — Ceiling-box paint color & old south-chase former kitchen duct cap: ask owner for paint shade before topcoating; trace endpoints and measure old duct diameter before capping.", "ABIERTO — Color de caja superior y tapón del ducto viejo del sur: confirmar pintura con dueña, trazar extremos y medir diámetro viejo antes de tapar.", "ОТКРЫТО — Цвет короба у потолка и заглушка старого южного канала: уточнить оттенок у владельца и замерить диаметр старого канала.")) + '</li>' +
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
        pillEn: "1. Hang & Plumb",
        pillEs: "1. Campana y Plomo",
        pillRu: "1. Вытяжка и отвес",
        badgeEn: "STEP 1 OF 5 · UPPER BRACKET, HOOD HANG, WHIP & PLUMB",
        badgeEs: "PASO 1 DE 5 · SOPORTE, CAMPANA, CABLEADO Y PLOMADA",
        badgeRu: "ШАГ 1 ИЗ 5 · КРОНШТЕЙН, ВЫТЯЖКА, КАБЕЛЬ И ОТВЕС",
        titleEn: "Mount Upper Bracket & Hood, Wire Whip First & Plumb 6\" Hole",
        titleEs: "Fijar Soporte y Campana, Conectar Cable y Plomear Hoyo 6\"",
        titleRu: "Монтаж кронштейна и вытяжки, кабель питания и отвес 6\"",
        svgFn: buildStep1PlumbSvg,
        whereEn: "Facing west at the range wall: south step corner is 0\" on your left, hood center is 33\" (3-3/4\" off tile).",
        whereEs: "Mirando al oeste frente a la estufa: esquina sur es 0\" a tu izquierda, centro a 33\" (3-3/4\" del azulejo).",
        whereRu: "Лицом на запад к стене плиты: южный угол 0\" слева, ось вытяжки 33\" (3-3/4\" от плитки).",
        grabRows: [
          { key: t("Tools", "Herramienta", "Инструмент"), val: t("25-ft tape, plumb bob (+ vertical laser), 8-ft ladder, carbide/diamond tile bit (hammer off), 1/8\" & #2 bits", "Cinta 25 pies, plomada (+ láser vertical), escalera, broca carburo/diamante sin golpe y puntas #2", "Рулетка 25 футов, отвес (+ лазер), стремянка, сверло по плитке без удара и биты #2") },
          { key: t("Hood & Range", "Campana y Estufa", "Приборы"), valHtml: esc(t("Zephyr Savona ZSA-E30AS hood at " + hoodMark + " (", "Campana Zephyr Savona ZSA-E30AS a " + hoodMark + " (", "Вытяжка Zephyr Savona ZSA-E30AS на " + hoodMark + " (")) + '<a class="u4h-accent-fg" href="../../documents/manuals/Zephyr-ZSA-E30AS-Installation-Manual.pdf" target="_blank" rel="noopener">' + esc(t("Hood Manual", "Manual Campana", "Инструкция")) + '</a>' + esc(t(") over Viking VGCC5304BSS 30\" gas range (", ") sobre estufa Viking VGCC5304BSS 30\" (", ") над плитой Viking VGCC5304BSS 30\" (")) + '<a class="u4h-accent-fg" href="../../documents/manuals/Viking-VGCC5304BSS-Installation-Manual.pdf" target="_blank" rel="noopener">' + esc(t("Range Manual", "Manual Estufa", "Инструкция")) + '</a>)' },
          { key: t("Circuit 7 Whip", "Circuito 7", "Линия 7"), val: t("120 V hardwire (white 14/2, 15 A AFCI) low-profile 90-degree whip from roughed-in hood box (planned 35-1/4\" — measure)", "120 V (blanco 14/2, 15 A AFCI) látigo 90° bajo perfil desde caja eléctrica instalada (35-1/4\" plan — medir)", "120 В (белый 14/2, 15 А AFCI) ввод 90° из коробки питания вытяжки (план 35-1/4\" — замерить)") }
        ],
        actions: [
          {
            id: "he_s1_1",
            en: "Once West-wall backing & tile are done, measure cover-plate bottom, screw bracket (111\"–116\"), and hang hood at " + hoodMark + ".",
            es: "Ya listos refuerzos y azulejo del muro oeste, mide la tapa eléctrica, fija soporte (111\"–116\") y cuelga campana a " + hoodMark + ".",
            ru: "После закладных и плитки стены замерьте низ крышки коробки, закрепите кронштейн (111\"–116\") и повесьте вытяжку на " + hoodMark + "."
          },
          {
            id: "he_s1_2",
            en: "With Circuit 7 locked OFF at Dining Subpanel, connect the 90-degree whip into the hood BEFORE setting 6\" pipe.",
            es: "Con Circuito 7 bloqueado APAGADO, conecta el látigo de 90° en la campana ANTES de poner el tubo 6\".",
            ru: "Отключив автомат 7, подключите ввод 90° к вытяжке ДО установки трубы 6\"."
          },
          {
            id: "he_s1_3",
            en: "Hang plumb bob DOWN from 6\" ceiling hole to " + collarMark + " collar; hang bob from attic deck (or laser UP) to mark roof.",
            es: "Cuelga plomada ABAJO al cuello (" + collarMark + "); en el ático cuelga plomada del techo (o láser ARRIBA) y marca.",
            ru: "Опустите отвес ВНИЗ к патрубку (" + collarMark + "), затем на чердаке перенесите центр ВВЕРХ отвесом или лазером."
          }
        ],
        guardEn: "Never cut a second ceiling hole or set the 6\" pipe before mounting the upper bracket and electrical whip.",
        guardEs: "No cortes otro hoyo en el plafón ni pongas el tubo de 6\" antes del soporte superior y el cable.",
        guardRu: "Не режьте второе отверстие в потолке и не ставьте трубу 6\" до кронштейна и питания.",
        checkEn: "Upper bracket & hood solid, Circuit 7 whip landed, and roof plumb mark verified in 66\" attic.",
        checkEs: "Soporte y campana firmes, cable Circuito 7 conectado y marca lista en el ático de 66\".",
        checkRu: "Кронштейн и вытяжка закреплены, питание подключено, точка на крыше отмечена."
      },
      {
        num: 2,
        pillEn: "2. Roof Cut",
        pillEs: "2. Corte Azotea",
        pillRu: "2. Вырез крыши",
        badgeEn: "STEP 2 OF 5 · CLEAR HOLDS, ROOF SETBACKS & 6-1/2\" CUT",
        badgeEs: "PASO 2 DE 5 · LIBERAR ESPERAS, RETIROS Y CORTE DE 6-1/2\"",
        badgeRu: "ШАГ 2 ИЗ 5 · ПРОВЕРКИ, ОТСТУПЫ И ВЫРЕЗ КРЫШИ 6-1/2\"",
        titleEn: "Clear Pre-Cut Holds, Match Roof Surface & Cut 6-1/2\" Hole",
        titleEs: "Liberar Esperas, Igualar Superficie y Cortar Hoyo de 6-1/2\"",
        titleRu: "Проверки до резки, подбор прохода и вырез 6-1/2\"",
        svgFn: buildStep2RoofCutSvg,
        whereEn: "In the 66\" attic and on the flat roof over the kitchen west wall in dry weather.",
        whereEs: "Dentro del ático libre de 66\" y sobre la azotea plana encima del muro oeste, solo en clima seco.",
        whereRu: "На чердаке (66\") и на плоской крыше над западной стеной кухни в сухую погоду.",
        grabRows: [
          { key: t("Cutting Tools", "Corte", "Инструмент"), val: t("Long 1/8\" locator bit, 6-1/2\" hole saw or recip saw, safety gear", "Taladro con broca guía larga 1/8\", sierra 6-1/2\" y equipo de seguridad", "Длинное сверло 1/8\", коронка 6-1/2\" и защита") },
          { key: t("Tall Flashing", "Cono Alto", "Фартук"), val: t("Tall 8\"–12\" roof cone + 2 tubes roof sealant for " + mem.labelEn, "1 cono alto 8\"–12\" y 2 tubos de sellador para " + mem.labelEs, "1 высокий проход 8\"–12\" и 2 тубы герметика (" + mem.labelRu + ")") },
          { key: t("Prep & Cover", "Limpieza", "Очистка"), val: t("Roof cleaner, trowel, utility knife & temporary rain plug", "Limpiador, llana, navaja y tapón temporal contra lluvia", "Очиститель, шпатель, нож и временная заглушка от дождя") }
        ],
        actions: [
          {
            id: "he_s2_1",
            en: "Confirm owner go, makeup-air check, and dry weather FIRST; drill 1/8\" locator up and check 3 ft / 10 ft setbacks.",
            es: "Confirma autorización, aire de reposición y clima seco PRIMERO; luego perfora guía 1/8\" y mide retiros de 3 y 10 pies.",
            ru: "СНАЧАЛА подтвердите разрешение владельца, приток воздуха и сухую погоду; затем сверлите 1/8\" и проверьте 3 / 10 футов."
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
        guardEn: "Never cut a roof rafter (STOP and ask owner if hit); seal 1/8\" hole if paused, and set pipe before cap.",
        guardEs: "Nunca cortes una viga (si choca, ALTO y consulta a dueña), sella guía 1/8\" si pausas, y sube el tubo antes del gorro.",
        guardRu: "Не режьте стропила (при попадании СТОП), закройте отверстие 1/8\" при паузе и не ставьте колпак до трубы.",
        checkEn: "Clean 6-1/2\" opening cut between rafters in dry weather; old south-chase former kitchen duct untouched.",
        checkEs: "Abertura limpia de 6-1/2\" entre vigas intactas en seco, dejando desconectado el ducto viejo del sur.",
        checkRu: "Чистый вырез 6-1/2\" между балками готов, старый южный канал не затронут."
      },
      {
        num: 3,
        pillEn: "3. Pipe & Blocks",
        pillEs: "3. Tubo y Bloques",
        pillRu: "3. Труба и блоки",
        badgeEn: "STEP 3 OF 5 · 6\" PIPE SECTIONS (CRIMP DOWN), 12\" 2×4 BLOCKS & TOP CUT",
        badgeEs: "PASO 3 DE 5 · TRAMOS DE TUBO 6\" (CORRUGADO ABAJO) Y BLOQUES 2×4 DE 12\"",
        badgeRu: "ШАГ 3 ИЗ 5 · СБОРКА ТРУБЫ 6\" (ГОФРОЙ ВНИЗ) И БОКОВЫЕ БЛОКИ 2×4 (12\")",
        titleEn: "Assemble 6\" Pipe (All Crimped Ends Down) & 12\" 2×4 Blocks",
        titleEs: "Armar Tubo 6\" (Corrugados Abajo) y Fijar Bloques 2×4 de 12\"",
        titleRu: "Сборка трубы 6\" (гофрой вниз) и боковые блоки 2×4 (12\")",
        svgFn: buildStep3PipeSvg,
        whereEn: "Two people: kitchen ladder + 66\" attic walk-boards for sticks 1 & 2, then flat roof + 66\" attic for top stick.",
        whereEs: "Entre dos personas: escalera en cocina + tablón en ático de 66\" (tramos 1 y 2), luego azotea + ático para el tramo superior.",
        whereRu: "Вдвоём: стремянка на кухне + настил чердака 66\" (секции 1 и 2), затем крыша + чердак для верхней секции.",
        grabRows: [
          { key: t("6\" Pipe", "Tubo 6\"", "Труба 6\""), val: t("Three 5-ft 26-gauge smooth pipe sections (all crimped ends down) + 2 backup sleeves", "3 tramos lisos cal. 26 de 5 pies (extremos corrugados abajo) + 2 coples de respaldo", "3 гладкие трубы 26-gauge по 5 футов (все гофрой вниз) + 2 резервные муфты") },
          { key: t("12\" Side 2×4s", "Bloques 2×4", "Блоки 2×4"), val: t("Two 12\" flat 2×4 blocks (flush beside 6-1/2\" hole, ~1/4\" clear of pipe, 0\"–12\" off west plate) + #10 × 3-1/2\" toe-screws", "Dos bloques planos 2×4 de 12\" (al ras del hoyo 6-1/2\", ~1/4\" al tubo, 0\"–12\" desde solera oeste) + tornillos #10 × 3-1/2\"", "Два плоских блока 2×4 по 12\" (у края проёма 6-1/2\", ~1/4\" от трубы, 0\"–12\" от обвязки) + саморезы #10 × 3-1/2\"") },
          { key: t("Seal & Strap", "Sello y Fleje", "Крепёж"), val: t("Foil duct tape, mastic, #8 × 1/2\" duct screws, 1-1/2\" strap & #10 × 1-1/2\" wood screws", "Cinta aluminio, mástique, pijas #8 × 1/2\", fleje 1-1/2\" y tornillos #10 × 1-1/2\"", "Алюминиевая лента, мастика, саморезы 1/2\", лента 1-1/2\" и саморезы 1-1/2\"") }
        ],
        actions: [
          {
            id: "he_s3_1",
            en: "All 3 sticks crimp DOWN: lower 1st stick from 66\" attic into collar (1-1/2\" or sleeve), 3 screws clear of dampers, tape & mastic.",
            es: "Los 3 tramos corrugado ABAJO: baja el 1ro desde el ático de 66\" al cuello (1-1/2\" o cople), 3 pijas libres de compuertas, cinta y mástique.",
            ru: "Все 3 секции гофрой ВНИЗ: опустите 1-ю секцию с чердака 66\" на 1-1/2\" в патрубок (или муфту), 3 самореза мимо заслонок, фольга и мастика."
          },
          {
            id: "he_s3_2",
            en: "Slide 2nd stick crimp 1-1/2\" inside 1st; set two 12\" flat 2×4s flush beside 6-1/2\" hole (~1/4\" off pipe) and toe-screw.",
            es: "Desliza el corrugado del 2do tramo 1-1/2\" dentro del 1ro; pon dos 2×4 planos de 12\" al ras del hoyo 6-1/2\" (~1/4\" al tubo) y atornilla de lado.",
            ru: "Вставьте гофру 2-й секции на 1-1/2\" в 1-ю; уложите два блока 2×4 (12\") у края проёма 6-1/2\" (~1/4\" от трубы) и закрепите косо к балкам."
          },
          {
            id: "he_s3_3",
            en: "Cut plain top end of 3rd stick (middle pipe top to roof deck + 1-1/2\" + " + state.coneHeightIn + "\" cone + 4\"), lower crimp-down & strap.",
            es: "Corta el extremo liso superior del 3er tramo (tope medio al techo + 1-1/2\" + cono " + state.coneHeightIn + "\" + 4\"), bájalo corrugado abajo y fija.",
            ru: "Подрежьте гладкий верх 3-й секции (верх средней трубы до крыши + 1-1/2\" + конус " + state.coneHeightIn + "\" + 4\"), опустите гофрой вниз и закрепите."
          }
        ],
        guardEn: "Toe-screw 12\" blocks sideways into joists or cross-headers — never screw down into lath or up into roof deck.",
        guardEs: "Atornilla los bloques de 12\" de lado a vigas o travesaños — nunca hacia abajo al plafón ni hacia arriba al techo.",
        guardRu: "Крепите блоки 12\" сбоку в балки — никогда не крутите саморезы вниз в штукатурку или вверх в крышу.",
        checkEn: "All 3 pipe sticks crimped-end-down & sealed, 12\" 2×4 blocks toe-screwed solid, pipe top " + trimAboveRoof + "\" above roof.",
        checkEs: "Los 3 tramos corrugado abajo y sellados, bloques de 12\" firmes y punta a " + trimAboveRoof + "\" sobre la azotea.",
        checkRu: "Все 3 секции гофрой вниз и герметичны, боковые блоки 12\" закреплены, верх выступает на " + trimAboveRoof + "\" над крышей."
      },
      {
        num: 4,
        pillEn: "4. Cone & Cap",
        pillEs: "4. Cono y Gorro",
        pillRu: "4. Конус и колпак",
        badgeEn: "STEP 4 OF 5 · TALL FLAT-ROOF FLASHING, STORM COLLAR & GOOSENECK CAP",
        badgeEs: "PASO 4 DE 5 · CONO ALTO 8\"–12\", COLLARÍN Y GORRO CUELLO DE GANSO",
        badgeRu: "ШАГ 4 ИЗ 5 · ВЫСОКИЙ ПРОХОД 8\"–12\", ХОМУТ И ОГОЛОВОК 6\"",
        titleEn: "Flash " + state.coneHeightIn + "\" Tall Cone, Pipe Top " + trimAboveRoof + "\" Above Roof, Cap & Test",
        titleEs: "Integrar Cono " + state.coneHeightIn + "\", Tubo " + trimAboveRoof + "\" Sobre Azotea, Gorro y Probar",
        titleRu: "Монтаж конуса " + state.coneHeightIn + "\", труба " + trimAboveRoof + "\" над крышей, оголовок и тест",
        svgFn: buildStep4FlashingCapSvg,
        whereEn: "Flat roof over west wall + 66\" attic helper. Recommended tall cone & gooseneck cap — waiting for owner's OK.",
        whereEs: "Azotea plana sobre cocina oeste + ayudante en ático de 66\". Cono alto y gorro recomendados — esperando confirmación de dueña.",
        whereRu: "Плоская крыша над кухней + помощник на чердаке 66\". Рекомендуемый конус и оголовок — ждёт подтверждения владельца.",
        grabRows: [
          { key: t("Tall Flashing", "Cono y Sellador", "Конус"), val: t("Recommended 8\"–12\" tall-cone roof flashing + 2 tubes compatible roof sealant", "1 cono alto recomendado de 8\"–12\" para azotea plana y 2 tubos de sellador compatible", "1 высокий проход 8\"–12\" для плоской крыши и 2 тубы кровельного герметика") },
          { key: t("Collar & Cap", "Collarín y Gorro", "Хомут и колпак"), val: t("6\" storm collar + raised 6\" metal gooseneck damper cap (12\"–18\" clear above roof)", "1 collarín de tormenta de 6\" y 1 gorro metálico cuello de ganso de 6\" (12\"–18\" libre sobre azotea)", "1 штормовой хомут 6\" и 1 высокий металлический оголовок 6\" с клапаном (12\"–18\" над крышей)") },
          { key: t("Roofing Gear", "Equipo Azotea", "Инструмент"), val: t("Tape, trowel, caulk gun, tin snips, 1/4\" driver & garden hose", "Cinta, llana, pistola calafateo, tijeras lámina, dado 1/4\" y manguera de prueba", "Рулетка, шпатель, пистолет, ножницы, насадка 1/4\" и садовый шланг") }
        ],
        actions: [
          {
            id: "he_s4_1",
            en: "Slide " + state.coneHeightIn + "\" tall cone over 6\" pipe; licensed roofer bonds flange watertight into roof.",
            es: "Desliza el cono alto de " + state.coneHeightIn + "\" sobre el tubo 6\"; el techador certificado sella la brida en la membrana.",
            ru: "Наденьте высокий конус " + state.coneHeightIn + "\" на трубу 6\"; лицензированный кровельщик герметично вклеивает фланец."
          },
          {
            id: "he_s4_2",
            en: "Trim plain upper pipe end square 4\" above cone (" + trimAboveRoof + "\" above deck), clamp storm collar 1/4\" above cone & seal.",
            es: "Ajusta el tubo 4\" arriba del cono (" + trimAboveRoof + "\" sobre azotea), aprieta el collarín 1/4\" arriba del cono y sella.",
            ru: "Подрежьте верх трубы на 4\" выше конуса (" + trimAboveRoof + "\" над крышей), затяните хомут на 1/4\" выше конуса и загерметизируйте."
          },
          {
            id: "he_s4_3",
            en: "Fasten 6\" gooseneck damper cap (12\"–18\" clear), run hose leak test, and test all 3 speeds.",
            es: "Fija el gorro metálico alto de 6\" (12\"–18\" libre sobre azotea), haz prueba de agua y prueba las 3 velocidades.",
            ru: "Установите высокий оголовок 6\" (12\"–18\" над крышей), пролейте водой и проверьте все 3 скорости вытяжки."
          }
        ],
        guardEn: "Always measure 4\" above your installed cone top; licensed roofer bonds flange (metal cap only, never low shingle or plastic caps).",
        guardEs: "Mide siempre 4\" arriba del cono instalado; el techador sella la brida (solo gorro metálico alto, nunca bajo ni plástico).",
        guardRu: "Всегда отмеряйте 4\" выше установленного конуса; фланец клеит кровельщик (только высокий металлический оголовок, не пластик).",
        checkEn: "Attic framing stays bone-dry under hose test, strong full-speed exhaust outdoors, quiet damper closure.",
        checkEs: "Ático seco tras prueba de agua, flujo firme a máxima velocidad afuera y cierre suave de compuertas.",
        checkRu: "Чердак сухой после пролива, мощный выброс воздуха наружу, тихое закрытие обратного клапана."
      },
      {
        num: 5,
        pillEn: "5. Seal & Box",
        pillEs: "5. Sello y Caja",
        pillRu: "5. Герметик и короб",
        badgeEn: "STEP 5 OF 5 · RED FIRESTOP & 3-SIDED 1×14 BOX (4 CORNER CLEATS)",
        badgeEs: "PASO 5 DE 5 · CORTAFUEGO ROJO Y CAJA 1×14 (4 TACOS 2×2)",
        badgeRu: "ШАГ 5 ИЗ 5 · ОГНЕЗАЩИТА И П-ОБРАЗНЫЙ КОРОБ 1×14 (4 БРУСКА)",
        titleEn: "Firestop Ceiling, Screw 4 Cleats & Fit 3-Sided 1×14 Box",
        titleEs: "Sellar Plafón, Atornillar 4 Tacos y Armar Caja 1×14",
        titleRu: "Огнезащита потолка, 4 бруска и П-ОБРАЗНЫЙ короб 1×14",
        svgFn: buildStep5CeilingBoxSvg,
        whereEn: "Top of west wall (111\"–121-1/2\"). Recommended 3-sided 1×14 box on 4 cleats — waiting for owner's OK.",
        whereEs: "Parte alta del muro oeste (111\"–121-1/2\"). Caja recomendada 1×14 sobre 4 tacos 2×2 — esperando confirmación de dueña.",
        whereRu: "Верх западной стены (111\"–121-1/2\"). Рекомендуемый короб 1×14 на 4 брусках 2×2 — ждёт подтверждения владельца.",
        grabRows: [
          { key: t("Firestop", "Cortafuego", "Огнезащита"), val: t("2 tubes red fireblock caulk gunned flush at ceiling", "2 tubos de sellador rojo cortafuego aplicado al ras en el plafón", "2 тубы красного огнестойкого герметика заподлицо в потолке") },
          { key: t("1×14 + Cleats", "Pino 1×14", "Сосна 1×14"), val: t("1×14 pine (10-3/8\" front, two 7-5/8\" sides, " + boxCut + " tall) + four 2×2 cleats (1-3/4\" side out from tile)", "Pino 1×14 (frente 10-3/8\" + dos lados 7-5/8\", alto " + boxCut + ") + cuatro tacos 2×2 (lado 1-3/4\" hacia afuera del azulejo)", "Сосна 1×14 (10-3/8\" + две боковины 7-5/8\", высота " + boxCut + ") + 4 бруска 2×2 (стороной 1-3/4\" от плитки)") },
          { key: t("Screws & Finish", "Tornillos y Kit", "Крепёж и отделка"), val: t("#10 × 3-1/2\" (up to 1\" plaster) & #10 × 4\" (1\"–1-1/2\") screws, galvanized 16-gauge/18-gauge nails, stain-blocking primer, spackle, caulk, silicone", "Tornillos #10 × 3-1/2\" (yeso hasta 1\") y #10 × 4\" (1\"–1-1/2\"), clavos galv. calibre 16/18, primer sellador, resanador, acrílico, silicón", "Саморезы #10 × 3-1/2\" (до 1\") и #10 × 4\" (1\"–1-1/2\"), оцинк. гвозди 16-gauge/18-gauge, блокирующий грунт, шпаклёвка, акрил, силикон") }
        ],
        actions: [
          {
            id: "he_s5_1",
            en: "Check plaster depth, gun red fireblock flush, measure cover gap + 1\" (" + boxCut + "), then lower cover.",
            es: "Mide espesor de yeso, sella con cortafuego rojo, sube cubiertas para medir hueco + 1\" (" + boxCut + ") y baja cubierta.",
            ru: "Проверьте толщину штукатурки, нанесите герметик, замерьте зазор кожуха + 1\" (" + boxCut + ") и опустите верхний кожух."
          },
          {
            id: "he_s5_2",
            en: "Pre-drill toward outer boards & screw four 2×2 cleats (1-3/4\" out) into 12\" blocks (3-1/2\" or 4\"), then re-seat cover.",
            es: "Perfora hacia orillas y atornilla 4 tacos 2×2 (lado 1-3/4\") a bloques de 12\" (3-1/2\" o 4\"), luego sube cubierta.",
            ru: "Закрепите 4 бруска 2×2 (1-3/4\" от плитки) в блоки 12\" (саморезы 3-1/2\" или 4\"), затем верните кожух."
          },
          {
            id: "he_s5_3",
            en: "Coat 6 faces with stain-blocking primer, pin corners (18-gauge), nail to cleats (16-gauge); fill, sand, caulk, paint & silicone last.",
            es: "Aplica primer sellador en 6 caras, fija esquinas (calibre 18) y tacos (calibre 16); resana, lija, sella plafón, pinta y silicón al final.",
            ru: "Нанесите блокирующий грунт на 6 граней, скрепите углы (18-gauge) и к брускам (16-gauge); шпаклёвка, шлифовка, акрил, краска, силикон."
          }
        ],
        guardEn: "Lower cover before screwing cleats (use 4\" screws over 1\" plaster); sand BEFORE caulk and ask owner paint color.",
        guardEs: "Baja la cubierta antes de atornillar tacos (usa 4\" si el yeso pasa de 1\"); lija ANTES del acrílico y confirma color.",
        guardRu: "Опустите кожух до крепления брусков (саморезы 4\" при штукатурке толще 1\"); шлифуйте ДО акрила и уточните цвет.",
        checkEn: "Ceiling firestopped, 4 cleats solid in 12\" blocks, 1×14 box flush, cover removable.",
        checkEs: "Plafón sellado, 4 tacos firmes en bloques de 12\", caja 1×14 limpia contra plafón y azulejo, cubierta desmontable.",
        checkRu: "Потолок герметизирован, 4 бруска надёжно в блоках 12\", короб 1×14 плотно примыкает к потолку и плитке."
      }
    ];
  }

  function renderKvRows(rows) {
    if (!Array.isArray(rows) || !rows.length) return "";
    return '<div class="u4h-kv-grid">' + rows.map(function (r) {
      return '<div class="u4h-kv-row' + (r.tag ? "" : " no-tag") + '">' +
        '<span class="u4h-kv-key">' + esc(r.key) + '</span>' +
        '<span class="u4h-kv-val">' + (r.valHtml ? r.valHtml : esc(r.val)) + '</span>' +
        (r.tag ? '<span class="u4h-cut-pill">' + esc(r.tag) + '</span>' : '') +
      '</div>';
    }).join("") + '</div>';
  }

  function renderSingleStep(st, idx, total) {
    var doneCount = 0;
    st.actions.forEach(function (a) { if (state.checked[a.id]) doneCount += 1; });
    var allDone = doneCount === st.actions.length;
    var progTxt = allDone
      ? t("✓ All " + st.actions.length + " done", "✓ " + st.actions.length + " de " + st.actions.length + " listos", "✓ Все " + st.actions.length + " готовы")
      : t(doneCount + " of " + st.actions.length + " checked", doneCount + " de " + st.actions.length + " marcados", doneCount + " из " + st.actions.length);

    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">' +
      '<div class="u4h-card-head"><div style="width:100%;">' +
        '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
      '</div></div>' +
      st.svgFn() +
      renderStepFieldControls(st.num) +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:10px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Stand", "Dónde Pararte", "Рабочая зона")) + '</div>' +
        '<div style="margin:2px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div data-crew-slot="actions" style="margin-top:12px;">' +
        '<div class="u4h-step-meta-row">' +
          '<h3 class="u4h-section-title" style="margin:0;">' + esc(t("Tap Each Step as You Finish", "Toca Cada Paso al Terminar", "Отмечайте выполненные шаги")) + '</h3>' +
          '<span class="u4h-step-pill' + (allDone ? " is-done" : "") + '">' + esc(progTxt) + '</span>' +
        '</div>';

    st.actions.forEach(function (a, ai) {
      var done = Boolean(state.checked[a.id]);
      html += '<label class="u4h-check-row' + (done ? " is-checked" : "") + '" data-substep="' + esc(a.id) + '">' +
        '<input type="checkbox" data-chk="' + esc(a.id) + '"' + (done ? " checked" : "") + ' aria-label="Action ' + (ai + 1) + '">' +
        '<div><strong>' + (ai + 1) + '.</strong> ' + bi(a.en, a.es, a.ru) + '</div>' +
      '</label>';
    });

    html += '</div>' +
      '<div class="u4h-callout" data-crew-slot="guard" style="margin-top:10px;padding:10px 12px;border-radius:8px;border-left:4px solid #dc2626;background:rgba(220,38,38,0.07);">' +
        '<strong>' + esc(t("Watch Out:", "Cuidado:", "Внимание:")) + '</strong> ' + bi(st.guardEn, st.guardEs, st.guardRu) +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="check" style="margin-top:10px;">' +
        '<p style="margin:0;"><strong>' + esc(t("Ready for Next Step:", "Listo cuando:", "Готово, когда:")) + '</strong> ' + bi(st.checkEn, st.checkEs, st.checkRu) + '</p>' +
      '</div>' +
      '<details class="u4h-info-box u4h-step-grab-drawer" data-crew-slot="grab"' + (state.stepGrabOpen ? " open" : "") + ' style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<summary class="u4h-accent-fg"><span>🔧 ' + esc(t("Equipment & Supplies (Step " + st.num + ")", "Equipo y Materiales (Paso " + st.num + ")", "Инструмент и материалы (Шаг " + st.num + ")")) + '</span><span>▾</span></summary>' +
        renderKvRows(st.grabRows) +
      '</details>' +
      '<div class="u4h-print-only-banner">' +
        '<strong>' + esc(t("Complete Plan Packet:", "Paquete Completo del Plan:", "Полный пакет плана:")) + '</strong> ' +
        '<a href="./guided-en.pdf">' + esc(t("Open Full 9-Page Guided Plan (English PDF)", "Abrir Plano Guía Completo de 9 Páginas (PDF en inglés)", "Открыть полный пошаговый план — 9 стр. (PDF на англ.)")) + '</a>' +
      '</div>';

    if (!state.showAll) {
      html += '<div class="u4h-mobile-pager">' +
        (idx > 0 ? '<button type="button" class="u4h-btn u4h-pager-btn is-prev" data-step-idx="' + (idx - 1) + '">← ' + esc(t("Step " + idx, "Paso " + idx, "Шаг " + idx)) + '</button>' : '') +
        (idx < total - 1
          ? '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-step-idx="' + (idx + 1) + '">' + esc(t("Done — Next: Step " + (idx + 2) + " →", "Listo — Siguiente: Paso " + (idx + 2) + " →", "Далее: Шаг " + (idx + 2) + " →")) + '</button>'
          : '<button type="button" class="u4h-btn is-primary u4h-next-big u4h-pager-btn is-next" data-step-idx="0">' + esc(t("Back to Step 1 ↺", "Volver al Paso 1 ↺", "К Шагу 1 ↺")) + '</button>') +
        '<button type="button" class="u4h-btn u4h-pager-btn is-print-step" data-print-step="1">🖨 ' + esc(t("Print Step", "Imprimir Paso", "Печать шага")) + '</button>' +
      '</div>';
    }
    html += '</section>';
    return html;
  }

  function syncActiveStepTabScroll() {
    try {
      var tl = document.querySelector("#u4hBody [role='tablist']");
      var act = tl && tl.querySelector("[role='tab'][aria-selected='true'], .is-active");
      if (tl && act) {
        var targetLeft = act.offsetLeft - Math.max(0, (tl.clientWidth - act.offsetWidth) / 2);
        tl.scrollLeft = Math.max(0, targetLeft);
      }
    } catch (_) {}
  }

  function render() {
    document.documentElement.setAttribute("lang", state.lang);
    var holdEl = document.getElementById("u4hHoldStrip");
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    if (holdEl) {
      var showHoldHere = state.showAll || steps[idx].num === 2;
      holdEl.hidden = !showHoldHere;
      holdEl.innerHTML = showHoldHere
        ? ('<strong>' + esc(t("Pre-Cut Hold:", "Espera Antes de Cortar:", "Проверка до резки:")) + '</strong> ' +
            esc(t("Wait for owner go, dry weather, attic plumb check, and heating contractor makeup-air check (fresh air preventing furnace back-draft) before cutting.",
                  "Espera autorización, clima seco, plomada en ático y revisión de aire fresco del técnico de calefacción (evitar tiro inverso) antes de cortar.",
                  "Дождитесь разрешения владельца, сухой погоды, отвеса в чердаке и проверки притока воздуха специалистом по отоплению до резки.")))
        : "";
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var existingDrawer = document.getElementById("u4hSuppliesDrawer");
    if (existingDrawer) state.drawerOpen = Boolean(existingDrawer.open);
    var existingStepGrab = host.querySelector("details.u4h-step-grab-drawer");
    if (existingStepGrab) state.stepGrabOpen = Boolean(existingStepGrab.open);

    var datumBar = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Route:", "Ruta:", "Маршрут:")) + '</strong> ' +
        esc(t("Straight 6\" pipe (no bends) · 66\" attic · 8\"–12\" tall cone + gooseneck cap",
              "Tubo recto 6\" (sin codos) · Ático 66\" · cono alto 8\"–12\" + gorro cuello de ganso",
              "Прямая труба 6\" (без отводов) · Чердак 66\" · высокий конус 8\"–12\" + оголовок")) +
      '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & PDFs ▾", "Opciones y PDFs ▾", "Опции и PDF ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<button type="button" class="u4h-pill" data-print-step="1">🖨 ' + esc(t("Print This Step", "Imprimir Este Paso", "Печать шага")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 5 Steps", "Ver los 5 Pasos", "Все 5 шагов")) + '</button>' +
          '<a class="u4h-btn is-primary" href="./guided-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Guided Plan PDF", "⬇ PDF Guía", "⬇ Пошаговый PDF")) + '</a>' +
          '<a class="u4h-btn" href="./builder-en.pdf" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Builder PDF", "⬇ PDF Obra", "⬇ Строит. PDF")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Hood Vent & Flat-Roof Exit (Steps 1–5)", "Campana y Salida a Azotea (Pasos 1–5)", "Вытяжка и проход крыши (Шаги 1–5)")) + '</h1>' +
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
    syncActiveStepTabScroll();
    setTimeout(syncActiveStepTabScroll, 45);
    setTimeout(syncActiveStepTabScroll, 140);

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
      host.addEventListener("toggle", function (ev) {
        if (ev.target && ev.target.id === "u4hSuppliesDrawer") {
          state.drawerOpen = Boolean(ev.target.open);
        } else if (ev.target && ev.target.classList && ev.target.classList.contains("u4h-step-grab-drawer")) {
          state.stepGrabOpen = Boolean(ev.target.open);
        }
      }, true);
      host.addEventListener("change", function (ev) {
        var prevY = window.scrollY;
        var chk = ev.target.closest("[data-chk]");
        if (chk) {
          state.checked[chk.getAttribute("data-chk")] = Boolean(chk.checked);
          saveProgress();
          render();
          window.scrollTo(0, prevY);
          return;
        }
        var supChk = ev.target.closest("[data-sup-chk]");
        if (supChk) {
          state.drawerOpen = true;
          state.suppliesChecked[supChk.getAttribute("data-sup-chk")] = Boolean(supChk.checked);
          saveProgress();
          render();
          window.scrollTo(0, prevY);
        }
      });
      host.addEventListener("click", function (ev) {
        if (ev.target.closest("input[type='checkbox']") || ev.target.closest("label") || ev.target.closest("a[href]") || ev.target.closest("summary")) return;
        var b = ev.target.closest("[data-step-idx],[data-floor-bare],[data-hood-h],[data-box-h],[data-mem],[data-rafter],[data-cone-h],[data-cov-h],[data-plaster],[data-huddle],[data-show-all],[data-print-step]");
        if (!b) return;
        if (b.hasAttribute("data-print-step")) {
          window.print();
          return;
        }
        var isStepNav = b.hasAttribute("data-step-idx");
        var prevY = window.scrollY;
        if (isStepNav) {
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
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
        } else if (b.hasAttribute("data-plaster")) {
          state.plasterOver1In = b.getAttribute("data-plaster") === "1";
          saveProgress();
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.showAll = !state.showAll;
        }
        render();
        window.scrollTo(0, isStepNav ? 0 : prevY);
      });
    }
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
