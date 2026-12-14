(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — BATHROOM TILE & NICHES PLAN (Focused 5-Step Section-by-Section Guide)
   * Hydrates live from U4PlanNav.loadPlanTruth("bathroom-tile") -> bathroom-plan-data.json.
   * 1 Step = 1 Physical Section / 1 Wall at a Time:
   *   Step 1: Floor Grout (#93 Warm Gray), 3"x12" Base & Pre-Tile Gate
   *   Step 2: Wet Saw — 2x 24"x48" Porcelain Niche Slab Cuts & 4-Step Build
   *   Step 3: Face North Tub Back Wall (69-5/16" · 2-5/8" Start -> 93-1/4" · Run A)
   *   Step 4: Face East Valve Wet Wall (35" Stop · Runs B & C + C1 Corners)
   *   Step 5: Face West Window Wet Wall (35" Stop to 43" Sill · Run D + #77 Frost)
   * Zero crew names, zero shift dates, zero prices, zero Master-Plan lumping.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_btile_v2";

  var state = {
    lang: "en",
    view: "steps",
    stepIdx: 0,
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261130-bath-tile-r4",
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
      window.localStorage.setItem(UI_KEY, JSON.stringify({ stepIdx: state.stepIdx, checked: state.checked }));
    } catch (_) {}
  }

  function loadProgress() {
    try {
      var p = JSON.parse(window.localStorage.getItem(UI_KEY) || "null");
      if (p && typeof p === "object") {
        if (typeof p.stepIdx === "number" && p.stepIdx >= 0 && p.stepIdx <= 4) state.stepIdx = p.stepIdx;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
      }
    } catch (_) {}
  }

  function applyLiveBathroomData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");
    if (data.materials_bom || data.tile_and_wainscot_specs || data.room_geometry) {
      state.data = data;
    } else if (state.data && typeof state.data === "object") {
      if (data.pins) state.data.pins = data.pins;
      if (data.field_overrides) state.data.field_overrides = data.field_overrides;
    } else {
      state.data = data;
    }
    render();
    return true;
  }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Floor & Prep",
        pillEs: "1. Piso y Prep",
        pillRu: "1. Пол и база",
        badgeEn: "Step 1 of 5 · Floor Grout (#93 Warm Gray), 3\"×12\" Base & Pre-Tile Gate",
        badgeEs: "Paso 1 de 5 · Boquilla de Piso (#93 Warm Gray), Zoclo 3\"×12\" y Filtro Previo",
        badgeRu: "Шаг 1 из 5 · Затирка пола (#93 Warm Gray), плинтус 3\"×12\" и проверка",
        titleEn: "Verify Window & Waterproofing, Grout 12\"×24\" Floor & Cover with Ram Board",
        titleEs: "Verifica Ventana e Impermeabilización, Emboquilla Piso 12\"×24\" y Cubre con Ram Board",
        titleRu: "Проверьте окно и гидроизоляцию, затрите пол 12\"×24\" и укройте картоном",
        svgFn: buildStep1FloorSvg,
        whereEn: "Work across the laid 72-1/8\" × 82-1/8\" Calacatta Gem 12\"×24\" matte floor toward the South door.",
        whereEs: "Trabaja sobre el piso colocado Calacatta Gem 12\"×24\" (72-1/8\" × 82-1/8\") saliendo hacia la puerta Sur.",
        whereRu: "Работайте по уложенному матовому керамограниту Calacatta Gem 12\"×24\" по направлению к южной двери.",
        grabRows: [
          {
            key: t("Floor Grout & Base", "Boquilla Piso y Zoclo", "Затирка пола и плинтус"),
            val: t("MAPEI #93 Warm Gray (floor only); dry-wall base is the 1×8 pine wainscot base", "MAPEI #93 Warm Gray (solo piso); el zoclo en muros secos es la base de pino 1×8", "MAPEI #93 Warm Gray (только пол) + 18 шт. плинтуса 3\"×12\""),
            tag: t("Floor only", "Solo piso", "Пол")
          },
          {
            key: t("Wall Tile Count", "Conteo Azulejo Muro", "Запас плитки стен"),
            val: t("5 boxes 3\"×6\" Ice White, 46 pcs 2\"×6\" bullnose, 2 C1 corners, 2 slabs", "5 cajas 3\"×6\" Ice White, 46 boleados 2\"×6\", 2 esquinas C1, 2 losas", "5 коробок 3\"×6\", 46 булноузов 2\"×6\", 2 угла C1, 2 плиты"),
            tag: t("Verify stock", "Verificar", "Проверить")
          },
          {
            key: t("Surface Protection", "Protección de Piso y Tina", "Защита пола и ванны"),
            val: t("Heavy Ram Board + seam tape + 2-layer marble tub deck cover (zero acid)", "Ram Board grueso + cinta + doble cubierta sobre mármol de tina (cero ácido)", "Ram Board + лента + двойная защита мраморного борта (без кислот)"),
            tag: t("2 layers", "2 capas", "2 слоя")
          }
        ],
        actions: [
          {
            id: "t1a",
            en: "Confirm frosted window, solid 1×6 pine casing, 43\" sill waterproofing, and RedGard photo check pass first.",
            es: "Confirma ventana esmerilada, marco de pino 1×6, repisa 43\" sellada y foto de RedGard antes del muro.",
            ru: "Убедитесь, что матовое окно, сосновый наличник 1×6, гидроизоляция подоконника 43\" и фото RedGard готовы."
          },
          {
            id: "t1b",
            en: "Verify 5 boxes of 3\"×6\" tile, 46 glossy 2\"×6\" bullnose pieces, 2 C1 corners, and 2 slabs on site.",
            es: "Verifica en sitio 5 cajas de azulejo 3\"×6\", 46 boleados brillantes 2\"×6\", 2 esquinas C1 y 2 losas.",
            ru: "Проверьте наличие 5 коробок 3\"×6\", 46 шт. глянцевого булноуза 2\"×6\", 2 углов C1 и 2 плит 24\"×48\"."
          },
          {
            id: "t1c",
            en: "Grout the 12\"×24\" floor in #93 Warm Gray. No tile base on the dry walls: the pine wainscot base goes there.",
            es: "Emboquilla el piso 12\"×24\" con #93 Warm Gray. Sin zoclo de azulejo en muros secos: ahí va la base de pino.",
            ru: "Установите 18 шт. плинтуса 3\"×12\" в сухих зонах и затрите пол 12\"×24\" составом #93 Warm Gray."
          },
          {
            id: "t1d",
            en: "Protect cured floor tile, the rimless Kohler tub, and the marble deck before starting wall tile.",
            es: "Proteger el piso curado, la tina sin pestaña Kohler y la cubierta de mármol antes de azulejar muros.",
            ru: "Укройте затёртый пол, безбортную ванну Kohler и мраморную плиту до начала облицовки стен."
          }
        ],
        guardEn: "Do not start wall tile until the frosted window, solid 1×6 pine casing, and RedGard photo check pass. Never use #77 Frost on the floor.",
        guardEs: "No inicies azulejo de muro sin ventana esmerilada, marco de pino 1×6 y foto de RedGard aprobada. Nunca uses #77 Frost en el piso.",
        guardRu: "Не начинайте облицовку стен без готового окна, соснового наличника 1×6 и фото гидроизоляции RedGard.",
        checkEn: "Floor grouted in #93 Warm Gray, 3\"×12\" base set, Ram Board taped down, and wall tile stock verified.",
        checkEs: "Piso con boquilla #93 Warm Gray, zoclo colocado, Ram Board sellado y material de muro verificado.",
        checkRu: "Пол затёрт (#93 Warm Gray), плинтус установлен, Ram Board проклеен, запас плитки проверен."
      },
      {
        num: 2,
        pillEn: "2. Niche Slabs",
        pillEs: "2. Losas Nichos",
        pillRu: "2. Плиты ниш",
        badgeEn: "Step 2 of 5 · At the Wet Saw · 2× 24\"×48\" Porcelain Niche Slabs",
        badgeEs: "Paso 2 de 5 · En Cortadora · 2 Losas de Porcelanato 24\"×48\" para Nichos",
        badgeRu: "Шаг 2 из 5 · Плиткорез · Раскрой 2 плит 24\"×48\" для ниш",
        titleEn: "Cut Both Side-by-Side Niche Liners & Build in 4-Step Hidden-Edge Order",
        titleEs: "Corta Forros de Ambos Nichos en Losas 24\"×48\" y Arma con Cantos Ocultos",
        titleRu: "Раскроите обе ниши из плит 24\"×48\" и соберите в 4 шага со скрытым торцом",
        svgFn: buildStep2NicheSawSvg,
        whereEn: "Measure both waterproofed North-wall recesses on site (11\"×19\" left and 7.5\"×14\" right, aligned at 58\" top), then cut at the wet saw.",
        whereEs: "Mide en sitio ambos nichos impermeabilizados del Muro Norte (11\"×19\" izq y 7.5\"×14\" der, alineados a 58\" arriba) y corta en húmedo.",
        whereRu: "Замерьте по месту обе готовые ниши на северной стене (11\"×19\" слева и 7.5\"×14\" справа) и раскроите на станке.",
        grabRows: [
          {
            key: t("2× Porcelain Slabs", "2× Losas 24\"×48\"", "2× Плиты 24\"×48\""),
            val: t("Slab 1 = seamless 1-piece backs · Slab 2 = pitched sills, jambs & heads", "Losa 1 = fondos de 1 pieza · Losa 2 = repisas, jambas y cabezales", "Плита 1 = цельные задние стенки · Плита 2 = полки и откосы"),
            tag: t("24\"×48\"", "24\"×48\"", "24\"×48\"")
          },
          {
            key: t("Saw & Thinset", "Cortadora y Adhesivo", "Станок и клей"),
            val: t("Continuous-rim porcelain diamond blade, polishing pad & white modified thinset", "Disco continuo de diamante, esponja pulidora y adhesivo blanco modificado", "Алмазный диск, полировальный брусок и белый клей"),
            tag: t("Zero metal", "Cero metal", "Без металла")
          },
          {
            key: t("Sill Pitch Check", "Pendiente de Repisa", "Уклон полок"),
            val: t("Torpedo level to set 1/4\" per foot pitch toward tub on both sills", "Nivel torpedo para dar 1/4\" por pie de caída hacia la tina", "Короткий уровень для уклона полок 1/4\" на фут к ванне"),
            tag: t("1/4\"/ft", "1/4\"/pie", "1/4\"/фут")
          }
        ],
        actions: [
          {
            id: "t2a",
            en: "Cut seamless 1-piece back panels for the 11\"×19\" and 7.5\"×14\" niches from Slab 1 and polish cut edges smooth.",
            es: "Cortar fondos de 1 pieza para los nichos 11\"×19\" y 7.5\"×14\" de la Losa 1 y pule los cantos.",
            ru: "Вырежьте цельные задние стенки ниш 11\"×19\" и 7.5\"×14\" из Плиты 1 и отшлифуйте кромки."
          },
          {
            id: "t2b",
            en: "Set each seamless back panel flat into its RedGard recess first with 95%+ white thinset coverage.",
            es: "Instala primero cada panel trasero en el nicho impermeabilizado con 95%+ de cobertura de adhesivo blanco.",
            ru: "Сначала уложите задние стенки в гидроизолированные ниши с покрытием белым клеем 95%+."
          },
          {
            id: "t2c",
            en: "Set each bottom sill overlapping the back panel with a 1/4\" per foot downward pitch toward the tub.",
            es: "Instalar cada repisa inferior cubriendo el canto trasero con caída de 1/4\" por pie hacia la tina.",
            ru: "Установите нижние полки внахлёст на заднюю стенку с уклоном 1/4\" на фут в сторону ванны."
          },
          {
            id: "t2d",
            en: "Stand left and right jambs on top of the pitched sill, then set the top head last (zero metal trim).",
            es: "Instalar jambas laterales sobre la repisa inclinada y coloca el cabezal superior al final (cero metal).",
            ru: "Поставьте боковые откосы поверх уклонной полки, а верхнюю перемычку установите последней."
          }
        ],
        guardEn: "Zero metal trim: side jambs must stand on top of the pitched sill (never beside it) so corner water drains into the tub.",
        guardEs: "Cero perfiles metálicos: las jambas laterales deben apoyar encima de la repisa inclinada para escurrir hacia la tina.",
        guardRu: "Без металлических профилей: боковые откосы ставятся строго поверх уклонной полки.",
        checkEn: "Both porcelain niche liners sit square with polished edges and water drains cleanly off both sills.",
        checkEs: "Ambos nichos quedan a escuadra con cantos pulidos y el agua escurre limpio hacia la tina.",
        checkRu: "Обе ниши облицованы с полированными кромками, вода свободно стекает с полок в ванну."
      },
      {
        num: 3,
        pillEn: "3. North Back Wall",
        pillEs: "3. Muro Norte",
        pillRu: "3. Северная стена",
        badgeEn: "Step 3 of 5 · Face North Tub Back Wall (69-5/16\" · ← W | E →)",
        badgeEs: "Paso 3 de 5 · De Frente al Muro Norte de Tina (69-5/16\" · ← O | E →)",
        badgeRu: "Шаг 3 из 5 · Лицом к северной стене ванны (69-5/16\" · ← З | В →)",
        titleEn: "North Tub Back Wall — 2-5/8\" Starter Course on Marble Deck to 93-1/4\" Cap",
        titleEs: "Muro Norte de Tina — Hilada Inicial 2-5/8\" sobre Mármol hasta Remate 93-1/4\"",
        titleRu: "Северная стена ванны — Старт 2-5/8\" от мраморного борта до 93-1/4\"",
        svgFn: buildStep3NorthWallSvg,
        whereEn: "Stand inside the tub facing NORTH (Left = West window wall 0\", Right = East valve wall 69-5/16\"). Measure up from the 22\" marble deck.",
        whereEs: "Párate frente al Muro NORTE (Izquierda = Oeste 0\", Derecha = Este 69-5/16\"). Mide hacia arriba desde la cubierta de mármol (22\").",
        whereRu: "Встаньте лицом на СЕВЕР (слева — западная стена 0\", справа — восточная 69-5/16\"). Отмеряйте от мраморной плиты 22\".",
        grabRows: [
          {
            key: t("Field Tile", "Azulejo de Muro", "Основная плитка"),
            val: t("Ice White 3\"×6\" glossy subway in 50% running bond with 1/16\" spacers", "Ice White 3\"×6\" brillante al 50% con separadores de 1/16\"", "Ice White 3\"×6\" глянцевая вразбежку 50% с крестиками 1/16\""),
            tag: t("3\"×6\"", "3\"×6\"", "3\"×6\"")
          },
          {
            key: t("Top Cap (Run A)", "Remate Superior (A)", "Верх (Участок A)"),
            val: t("12 uncut sticks of 2\"×6\" glossy bullnose, curved edge up at 93-1/4\" high", "12 piezas enteras de boleado 2\"×6\", canto curvo arriba a 93-1/4\"", "12 целых булноузов 2\"×6\", скругление вверх на 93-1/4\""),
            tag: t("12 pcs", "12 pzas", "12 шт.")
          },
          {
            key: t("Deck Joint", "Junta en Mármol", "Шов у мрамора"),
            val: t("1/8\" horseshoe shims on marble deck + 100% neutral silicone (rimless drop-in)", "Calzas de 1/8\" sobre mármol + silicón neutro 100% (tina sin pestaña)", "Подкладки 1/8\" на мрамор + 100% нейтральный силикон"),
            tag: t("1/8\" gap", "Junta 1/8\"", "Шов 1/8\"")
          }
        ],
        actions: [
          {
            id: "t3a",
            en: "Confirm continuous wall waterproofing ties onto the marble deck top (protecting the 3/4\" OSB subdeck).",
            es: "Confirma que la membrana baje continua sobre la cubierta de mármol protegiendo el OSB de 3/4\".",
            ru: "Убедитесь, что гидроизоляция заведена на мраморную плиту (защита основания OSB 3/4\")."
          },
          {
            id: "t3b",
            en: "Set the 2-5/8\" scribed starter row on 1/8\" shims above the marble deck (never drive screws into waterproofing).",
            es: "Instalar la hilada inicial de 2-5/8\" sobre calzas de 1/8\" en el mármol (cero tornillos en la membrana).",
            ru: "Уложите стартовый ряд 2-5/8\" на подкладки 1/8\" над мраморной плитой (без саморезов в мембране)."
          },
          {
            id: "t3c",
            en: "Run 3\"×6\" rows cleanly around both porcelain niche frames up to 91-1/4\" high with a 1/8\" niche joint.",
            es: "Instalar hiladas 3\"×6\" enmarcando ambos nichos hasta 91-1/4\" de alto dejando junta limpia de 1/8\".",
            ru: "Выложите ряды 3\"×6\" вокруг обеих ниш до отметки 91-1/4\" со швом 1/8\"."
          },
          {
            id: "t3d",
            en: "Finish the top with 12 pieces of Run A 2\"×6\" glossy bullnose to finish dead-level at 93-1/4\" high.",
            es: "Cerrar arriba con 12 piezas de boleado 2\"×6\" (Tramo A) a nivel exacto en 93-1/4\" de alto.",
            ru: "Установите 12 шт. верхнего булноуза 2\"×6\" (Участок A) закруглением вверх до отметки 93-1/4\"."
          }
        ],
        guardEn: "Rimless Kohler tub has zero flange: keep thinset out of the 1/8\" marble joint and seal stone-to-tub with 100% neutral silicone.",
        guardEs: "La tina Kohler no tiene pestaña: deja limpia la junta de 1/8\" en mármol y sella piedra-tina con silicón neutro 100%.",
        guardRu: "У ванны K-1821 нет бортика: держите чистым шов 1/8\" у мрамора и герметизируйте стык 100% нейтральным силиконом.",
        checkEn: "North Wall rows carry level onto East and West walls, and Run A bullnose sits dead-level at 93-1/4\".",
        checkEs: "Las hiladas del Muro Norte pasan a nivel al Este y Oeste, y el Tramo A cierra en 93-1/4\".",
        checkRu: "Ряды северной стены переходят по уровню на смежные стены, верх ровно 93-1/4\"."
      },
      {
        num: 4,
        pillEn: "4. East Valve Wall",
        pillEs: "4. Muro Este",
        pillRu: "4. Восточная стена",
        badgeEn: "Step 4 of 5 · Face East Valve Wet Wall (35\" Stop · ← N | S →)",
        badgeEs: "Paso 4 de 5 · De Frente al Muro Este de Válvula (Tope 35\" · ← N | S →)",
        badgeRu: "Шаг 4 из 5 · Лицом к восточной стене смесителя (Край 35\" · ← С | Ю →)",
        titleEn: "East Valve Wet Wall — Tile to 35\" Plumb Stop + Bullnose Runs B, C & C1 Corner",
        titleEs: "Muro Este de Válvula — Azulejo hasta Tope 35\" + Boleados B, C y Esquina C1",
        titleRu: "Восточная стена смесителя — Плитка до 35\" + булноузы B, C и угол C1",
        svgFn: buildStep4EastValveSvg,
        whereEn: "Face EAST (Left = North corner 0\", Right = 35\" plumb stop: 32\" tub + 3\" margin). Hook tape 0\" at the North corner.",
        whereEs: "Mira al ESTE (Izquierda = esquina Norte 0\", Derecha = tope a plomo en 35\"). Engancha la cinta 0\" en la esquina Norte.",
        whereRu: "Встаньте лицом на ВОСТОК (слева — северный угол 0\", справа — вертикаль 35\"). Ноль рулетки в северном углу.",
        grabRows: [
          {
            key: t("Valve Cutouts", "Cortes de Válvula", "Вырезы под смеситель"),
            val: t("3\"×6\" field tile + diamond hole saws for shower valve & shower arm", "Azulejo 3\"×6\" + brocas diamantadas para válvula y brazo de regadera", "Плитка 3\"×6\" + алмазные коронки под смеситель и излив душа"),
            tag: t("Diamond bit", "Broca diam.", "Коронка")
          },
          {
            key: t("Runs B & C Bullnose", "Boleados B y C", "Булноузы B и C"),
            val: t("6 pcs Run B (top at 93-1/4\") + 16 pcs Run C (vertical plumb stop at 35\")", "6 pzas Tramo B (arriba 93-1/4\") + 16 pzas Tramo C (vertical en 35\")", "6 шт. Участок B (верх 93-1/4\") + 16 шт. Участок C (вертикаль 35\")"),
            tag: t("22 pcs", "22 pzas", "22 шт.")
          },
          {
            key: t("Top Corner (C1)", "Esquina Superior C1", "Уголок C1"),
            val: t("2\"×2\" glossy bullnose corner piece at 35\" South × 93-1/4\" top corner", "Esquina boleada 2\"×2\" brillante en el cruce 35\" Sur × 93-1/4\"", "Глянцевый угловой элемент 2\"×2\" в точке 35\" × 93-1/4\""),
            tag: t("C1 corner", "Esquina C1", "Угол C1")
          }
        ],
        actions: [
          {
            id: "t4a",
            en: "Check shower valve plaster-guard depth against finished tile and strike a laser-plumb stop line at 35\" South.",
            es: "Verifica la profundidad de la válvula frente al azulejo terminado y traza línea a plomo en 35\" Sur.",
            ru: "Проверьте вылет монтажного короба смесителя и отбейте вертикаль края плитки на 35\"."
          },
          {
            id: "t4b",
            en: "Run 3\"×6\" rows from the North corner to 33\" South (leaving 2\" for Run C), including the narrow apron leg.",
            es: "Instalar hiladas 3\"×6\" desde el Norte hasta 33\" Sur (dejando 2\" para Tramo C), bajando junto al faldón.",
            ru: "Продолжите ряды 3\"×6\" от северного угла до 33\" (оставив 2\" под булноуз C), включая участок у ванны."
          },
          {
            id: "t4c",
            en: "Set 16 Run C 2\"×6\" bullnose pieces vertically at 35\" from floor to 91-1/4\" (curved edge South).",
            es: "Instalar 16 piezas de boleado 2\"×6\" (Tramo C) verticales en 35\" del piso a 91-1/4\" (canto curvo al Sur).",
            ru: "Установите 16 шт. булноуза 2\"×6\" (Участок C) вертикально по линии 35\" скруглением на Юг."
          },
          {
            id: "t4d",
            en: "Set 6 Run B top bullnose pieces at 93-1/4\" and finish the corner with the 2\"×2\" C1 piece.",
            es: "Instalar 6 piezas superiores Tramo B a 93-1/4\" y cierra la esquina 35\" × 93-1/4\" con la pieza 2\"×2\" C1.",
            ru: "Установите 6 верхних булноузов Участка B на 93-1/4\" и замкните угол элементом 2\"×2\" C1."
          }
        ],
        guardEn: "Confirm solid wood blocking sits behind tile along the 32\" glass-screen line (22\" to 80\" high) before grouting.",
        guardEs: "Confirma refuerzo sólido de madera detrás del azulejo en la línea de mampara de 32\" (22\" a 80\") antes de emboquillar.",
        guardRu: "Проверьте наличие деревянной закладной за плиткой по линии стеклянной шторки 32\" до затирки.",
        checkEn: "East wall has a plumb 35\" bullnose stop, clean 2\"×2\" C1 corner, and horizontal rows matching North Wall.",
        checkEs: "Muro Este con tope vertical a plomo en 35\", esquina C1 limpia e hiladas alineadas con el Norte.",
        checkRu: "Восточная зона готова: вертикальный край 35\", угол C1 и точное совпадение швов."
      },
      {
        num: 5,
        pillEn: "5. West Sill & Grout",
        pillEs: "5. Oeste y Boquilla",
        pillRu: "5. Запад и затирка",
        badgeEn: "Step 5 of 5 · Face West Window Wall (Below 43\" Sill Only) + #77 Frost Grout",
        badgeEs: "Paso 5 de 5 · Muro Oeste (Solo Bajo Repisa 43\") + Boquilla #77 Frost",
        badgeRu: "Шаг 5 из 5 · Западная стена (до подоконника 43\") + затирка #77 Frost",
        titleEn: "West Window Wall (Below 43\" Sill Only) + #77 Frost Wall Grout & 100% Silicone",
        titleEs: "Muro Oeste bajo Repisa 43\" (8 Boleados D) + Boquilla #77 Frost y Silicón 100%",
        titleRu: "Западная стена ниже подоконника 43\" (8 булноузов D) + затирка #77 Frost и силикон",
        svgFn: buildStep5WestWindowSvg,
        whereEn: "Face WEST (Left = 35\" plumb stop, Right = North corner 0\"). Tile ONLY from 22\" tub deck up to the 43\" pine window sill.",
        whereEs: "Mira al OESTE (Izquierda = tope 35\", Derecha = esquina Norte 0\"). Azuleja SOLO desde la tina (22\") hasta la repisa de 43\".",
        whereRu: "Встаньте лицом на ЗАПАД (слева — 35\", справа — северный угол 0\"). Плитка ТОЛЬКО от ванны 22\" до подоконника 43\".",
        grabRows: [
          {
            key: t("Run D Bullnose", "Boleado Tramo D", "Булноуз Участка D"),
            val: t("8 uncut sticks of 2\"×6\" glossy bullnose along 35\" stop up to 43\" sill", "8 tiras enteras de boleado 2\"×6\" verticales en 35\" hasta la repisa de 43\"", "8 целых булноузов 2\"×6\" вертикально по линии 35\" до подоконника 43\""),
            tag: t("8 pcs", "8 pzas", "8 шт.")
          },
          {
            key: t("Wall Grout", "Boquilla de Muros", "Затирка стен"),
            val: t("MAPEI Ultracolor Plus FA #77 Frost — wet walls and porcelain niches only", "MAPEI Ultracolor Plus FA #77 Frost — solo muros húmedos y nichos", "MAPEI Ultracolor Plus FA #77 Frost — только стены и ниши"),
            tag: t("Walls only", "Solo muros", "Стены")
          },
          {
            key: t("Flexible Silicone", "Silicón 100%", "100% силикон"),
            val: t("MAPEI Mapesil T Plus 100% Silicone #77 Frost at tub deck, corners & 43\" sill", "Silicón 100% MAPEI #77 Frost en tina, esquinas interiores y repisa 43\"", "100% силикон MAPEI #77 Frost у ванны, во внутренних углах и под подоконником"),
            tag: t("100% silicone", "Silicón", "Силикон")
          }
        ],
        actions: [
          {
            id: "t5a",
            en: "Set 3\"×6\" rows on the West 35\" wet zone strictly below the 43\" pine sill (zero tile on window casing).",
            es: "Instalar hiladas 3\"×6\" en la zona Oeste de 35\" solo debajo de la repisa de pino de 43\" (cero azulejo en marco).",
            ru: "Уложите плитку 3\"×6\" на западном участке 35\" строго ниже подоконника 43\" (без плитки на наличнике)."
          },
          {
            id: "t5b",
            en: "Set 8 pieces of Run D 2\"×6\" bullnose vertically along the 35\" stop up to the underside of the 43\" sill.",
            es: "Instalar 8 piezas de boleado 2\"×6\" (Tramo D) verticales en 35\" hasta tocar bajo la repisa de 43\".",
            ru: "Установите 8 шт. булноуза 2\"×6\" (Участок D) вертикально по линии 35\" до низа подоконника 43\"."
          },
          {
            id: "t5c",
            en: "Grout all 3\"×6\" wet walls and both porcelain niches in MAPEI #77 Frost once thinset cures.",
            es: "Aplicar boquilla y sellar los 3 muros húmedos 3\"×6\" y ambos nichos con MAPEI #77 Frost una vez curado el adhesivo.",
            ru: "Затрите стены с плиткой 3\"×6\" и обе ниши составом MAPEI #77 Frost после высыхания клея."
          },
          {
            id: "t5d",
            en: "Seal the 22\" tub deck joint, inside corners, and 43\" sill joint with 100% #77 Frost silicone and take final photo.",
            es: "Sellar perímetro de tina (22\"), esquinas y repisa 43\" con silicón 100% #77 Frost y toma foto final.",
            ru: "Просиликоньте периметр ванны 22\", углы и шов под подоконником 43\" составом #77 Frost и сделайте фото."
          }
        ],
        guardEn: "Stop West wall tile under the 43\" pine sill (zero tile on casing), and use 100% silicone at tub deck and corners.",
        guardEs: "Detén el azulejo Oeste bajo la repisa de 43\" (cero azulejo en marco) y usa silicón 100% en tina y esquinas.",
        guardRu: "Стоп под подоконником 43\": выше плитка не кладётся. Примыкание к ванне и углы — только 100% силикон.",
        checkEn: "Wet walls and niches grouted in #77 Frost, movement joints siliconed, and completion photo saved.",
        checkEs: "Muros y nichos con boquilla #77 Frost, juntas con silicón 100% y foto final guardada.",
        checkRu: "Стены и ниши затёрты (#77 Frost), швы просиликонены, финальное фото сохранено."
      }
    ];
  }

  /* ── SINGLE-SECTION 1:1 PROGRAMMATIC SVGS (scaleX === scaleY) ── */
  function badgeSvg(x, y, txt, bg, fg) {
    var w = Math.max(92, Math.round(String(txt).length * 5.6 + 14));
    return '<g><rect x="' + (x - w / 2).toFixed(1) + '" y="' + (y - 9).toFixed(1) + '" width="' + w + '" height="18" rx="4" fill="' + (bg || "#0f172a") + '"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 3.5).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" font-family="ui-monospace,monospace" fill="' + (fg || "#ffffff") + '">' + esc(txt) + '</text></g>';
  }

  function compassRoseTileSvg(cx, cy) {
    return '<g transform="translate(' + cx.toFixed(1) + ',' + cy.toFixed(1) + ')">' +
      '<circle cx="0" cy="0" r="15" fill="#ffffff" stroke="#475569" stroke-width="1.2"/>' +
      '<text x="0" y="-5" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0f172a">' + esc(t("N", "N", "С")) + '</text>' +
      '<text x="0" y="11" text-anchor="middle" font-size="7.8" fill="#475569">' + esc(t("S", "S", "Ю")) + '</text>' +
      '<text x="9" y="3" text-anchor="middle" font-size="7.8" fill="#475569">' + esc(t("E", "E", "В")) + '</text>' +
      '<text x="-9" y="3" text-anchor="middle" font-size="7.8" fill="#475569">' + esc(t("W", "O", "З")) + '</text>' +
    '</g>';
  }

  function buildStep1FloorSvg() {
    var S = 4.2, ox = 86, oy = 48, W = 72.125, H = 82.125;
    var svgW = Math.round(ox * 2 + W * S + 28), svgH = Math.round(oy + (H + 28) * S + 28);
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var doorHingeX = 7.5, doorLatchX = 35.5;
    var swingArc = "M " + bx(doorLatchX).toFixed(1) + " " + by(H).toFixed(1) + " A " + (28 * S).toFixed(1) + " " + (28 * S).toFixed(1) + " 0 0 1 " + bx(doorHingeX).toFixed(1) + " " + by(H + 28).toFixed(1);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Bathroom Floor Grout Plan">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">STEP 1 · FLOOR GROUT (#93 WARM GRAY) &amp; 3"×12" BASE (1:1)</text>' +
      '<text x="' + bx(W / 2).toFixed(1) + '" y="40" text-anchor="middle" font-size="8.4" font-weight="700" fill="#475569">← 72-1/8" Width (66"×32" Tub + East Valve Pocket) · 82-1/8" Depth →</text>' +
      compassRoseTileSvg(svgW - 32, 70) +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f1f5f9" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (66 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>' +
      '<rect x="' + bx(66).toFixed(1) + '" y="' + oy + '" width="' + (6.125 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#64748b" stroke-width="1.4" stroke-dasharray="4 2"/>' +
      '<text x="' + bx(33).toFixed(1) + '" y="' + by(17).toFixed(1) + '" text-anchor="middle" font-size="10.0" font-weight="800" fill="#075985">Kohler 66"×32" Tub (Protect w/ Blanket)</text>' +
      '<line x1="' + ox + '" y1="' + by(56).toFixed(1) + '" x2="' + bx(W).toFixed(1) + '" y2="' + by(56).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      '<line x1="' + bx(24).toFixed(1) + '" y1="' + by(32).toFixed(1) + '" x2="' + bx(24).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      '<line x1="' + bx(48).toFixed(1) + '" y1="' + by(32).toFixed(1) + '" x2="' + bx(48).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      /* Dry perimeter: pine wainscot base (no tile base) */
      '<polyline class="u4-orth-route" points="' + ox + ',' + by(35).toFixed(1) + ' ' + ox + ',' + by(H).toFixed(1) + ' ' + bx(doorHingeX).toFixed(1) + ',' + by(H).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="4.2"/>' +
      '<polyline class="u4-orth-route" points="' + bx(doorLatchX).toFixed(1) + ',' + by(H).toFixed(1) + ' ' + bx(W).toFixed(1) + ',' + by(H).toFixed(1) + ' ' + bx(W).toFixed(1) + ',' + by(35).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="4.2"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorLatchX).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#ffffff" stroke-width="5"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorHingeX).toFixed(1) + '" y2="' + by(H + 28).toFixed(1) + '" stroke="#15803d" stroke-width="2.8"/>' +
      '<path d="' + swingArc + '" fill="none" stroke="#15803d" stroke-width="1.5" stroke-dasharray="5 3"/>' +
      '<text x="' + bx(23).toFixed(1) + '" y="' + by(H + 15).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#166534">28" Outward Door (Grout Out Threshold · Base Stops at Jambs)</text>' +
      badgeSvg(bx(W / 2), by(45.5), "12\"×24\" FLOOR -> #93 WARM GRAY GROUT", "#334155", "#ffffff") +
      badgeSvg(bx(W / 2), by(60), "DRY WALLS -> PINE WAINSCOT BASE (NO TILE BASE)", "#0f766e", "#ffffff") +
      badgeSvg(bx(W / 2), by(73), "COVER FULL FLOOR IN TAPED RAM BOARD", "#b45309", "#ffffff") +
    '</svg></div>';
  }

  function buildStep2NicheSawSvg() {
    var S = 3.8, ox = 36, oy = 48;
    var svgW = 580, svgH = 304;
    var s2Y = oy + 31 * S;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 1:1 2x 24x48 Porcelain Niche Slab Cut Map and Cross Section">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="290" y="22" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">STEP 2 · 2× 24"×48" SLAB CUTS (1:1) &amp; 4-STEP HIDDEN-EDGE SECTION</text>' +
      /* Slab 1 (1:1 48"x24"): Seamless 1-piece backs */
      '<rect x="' + ox + '" y="' + oy + '" width="' + (48 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.0"/>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (oy - 6) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#0f172a">SLAB 1 (24"×48" · 1:1) — 1-PIECE BACKS</text>' +
      '<rect x="' + (ox + 6) + '" y="' + (oy + 7) + '" width="' + (19 * S).toFixed(1) + '" height="' + (11 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + (ox + 6 + 9.5 * S).toFixed(1) + '" y="' + (oy + 7 + 6.2 * S).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#075985">Back 1: 11"×19"</text>' +
      '<rect x="' + (ox + 22 * S).toFixed(1) + '" y="' + (oy + 7) + '" width="' + (14 * S).toFixed(1) + '" height="' + (7.5 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + (ox + 29 * S).toFixed(1) + '" y="' + (oy + 7 + 4.4 * S).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#075985">Back 2: 7.5"×14"</text>' +
      /* Slab 2 (1:1 48"x24"): True-scale cut pieces for 2 sills, 4 jambs, 2 heads */
      '<rect x="' + ox + '" y="' + s2Y.toFixed(1) + '" width="' + (48 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.0"/>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (s2Y - 6).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#0f172a">SLAB 2 (24"×48" · 1:1) — SILLS, JAMBS &amp; HEADS</text>' +
      '<rect x="' + (ox + 5) + '" y="' + (s2Y + 5).toFixed(1) + '" width="' + (19 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.3"/>' +
      '<rect x="' + (ox + 5) + '" y="' + (s2Y + 5 + 4.8 * S).toFixed(1) + '" width="' + (19 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.3"/>' +
      '<text x="' + (ox + 5 + 9.5 * S).toFixed(1) + '" y="' + (s2Y + 5 + 3.0 * S).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#115e59">2× Jambs 19"</text>' +
      '<rect x="' + (ox + 21.5 * S).toFixed(1) + '" y="' + (s2Y + 5).toFixed(1) + '" width="' + (14 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.3"/>' +
      '<rect x="' + (ox + 21.5 * S).toFixed(1) + '" y="' + (s2Y + 5 + 4.8 * S).toFixed(1) + '" width="' + (14 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.3"/>' +
      '<text x="' + (ox + 28.5 * S).toFixed(1) + '" y="' + (s2Y + 5 + 3.0 * S).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#115e59">2× Jambs 14"</text>' +
      '<rect x="' + (ox + 5) + '" y="' + (s2Y + 15.2 * S).toFixed(1) + '" width="' + (11 * S).toFixed(1) + '" height="' + (4.5 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>' +
      '<rect x="' + (ox + 13 * S).toFixed(1) + '" y="' + (s2Y + 15.2 * S).toFixed(1) + '" width="' + (7.5 * S).toFixed(1) + '" height="' + (4.5 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.4"/>' +
      '<rect x="' + (ox + 22 * S).toFixed(1) + '" y="' + (s2Y + 15.2 * S).toFixed(1) + '" width="' + (11 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.3"/>' +
      '<rect x="' + (ox + 34.5 * S).toFixed(1) + '" y="' + (s2Y + 15.2 * S).toFixed(1) + '" width="' + (7.5 * S).toFixed(1) + '" height="' + (4.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="1.3"/>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (s2Y + 22.8 * S).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#78350f">2× Sills (1/4"/ft Pitch) + 2× Heads</text>' +
      /* Right Side: True Geometric Cross-Section Diagram of 4-Step Hidden-Edge Assembly */
      '<rect x="242" y="42" width="320" height="242" rx="8" fill="#ffffff" stroke="#0f766e" stroke-width="2"/>' +
      '<text x="402" y="61" text-anchor="middle" font-size="9.8" font-weight="800" fill="#0f766e">NICHE SIDE SECTION (HIDDEN RAW EDGES)</text>' +
      /* Backer + RedGard cavity */
      '<path d="M 278 74 L 278 228 L 352 228 L 352 198 L 296 198 L 296 102 L 352 102 L 352 74 Z" fill="#fee2e2" stroke="#dc2626" stroke-width="1.6"/>' +
      /* 1. Back piece */
      '<rect x="298" y="104" width="10" height="92" fill="#bae6fd" stroke="#0284c7" stroke-width="1.6"/>' +
      /* 4. Top Head */
      '<rect x="308" y="104" width="44" height="9" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>' +
      /* 3. Side Jamb standing ON Sill */
      '<rect x="310" y="113" width="38" height="75" fill="rgba(204,251,241,0.55)" stroke="#0f766e" stroke-width="1.5" stroke-dasharray="4 2"/>' +
      /* 2. Pitched Sill (sloped 1/4"/ft forward into tub) */
      '<polygon points="308,188 358,192 358,200 308,196" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>' +
      /* Face wall tile overlapping front */
      '<rect x="352" y="76" width="9" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>' +
      '<rect x="352" y="200" width="9" height="28" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>' +
      '<text x="372" y="96" font-size="8.2" font-weight="800" fill="#334155">4. Top Head (last)</text>' +
      '<text x="372" y="132" font-size="8.2" font-weight="800" fill="#075985">1. Seamless Back (first)</text>' +
      '<text x="372" y="160" font-size="8.2" font-weight="800" fill="#0f766e">3. Jamb stands ON Sill</text>' +
      '<text x="372" y="194" font-size="8.2" font-weight="800" fill="#b45309">2. Sill: 1/4"/ft pitch →</text>' +
      '<text x="372" y="218" font-size="7.8" font-weight="700" fill="#b91c1c">RedGard membrane behind</text>' +
      badgeSvg(402, 260, "ZERO METAL / ZERO SCHLUTER TRIM", "#dc2626", "#ffffff") +
    '</svg></div>';
  }

  function buildStep3NorthWallSvg() {
    var S = 4.3, ox = 76, oy = 54, W = 69.3125, H = 71.25;
    var svgW = Math.round(ox * 2 + W * S), svgH = Math.round(oy + H * S + 48);
    var lgTopY = oy + (93.25 - 58.0) * S;
    var smTopY = oy + (93.25 - 58.0) * S;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 3 1:1 North Tub Back Wall Tile Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="20" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">NORTH TUB BACK WALL (69-5/16" · 1:1) · ← W 0" | E 69-5/16" →</text>' +
      badgeSvg(ox + W * S / 2, 39, "RUN A TOP: 12 pcs 2\"×6\" GLOSSY BULLNOSE @ 93-1/4\" AFF", "#0f766e", "#ffffff") +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      '<rect x="' + (ox + 19 * S).toFixed(1) + '" y="' + lgTopY.toFixed(1) + '" width="' + (11 * S).toFixed(1) + '" height="' + (19 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>' +
      '<text x="' + (ox + 24.5 * S).toFixed(1) + '" y="' + (lgTopY + 8.5 * S).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#075985">11"×19"</text>' +
      '<text x="' + (ox + 24.5 * S).toFixed(1) + '" y="' + (lgTopY + 11.5 * S).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="700" fill="#0369a1">19"–30"</text>' +
      '<rect x="' + (ox + 37.5 * S).toFixed(1) + '" y="' + smTopY.toFixed(1) + '" width="' + (7.5 * S).toFixed(1) + '" height="' + (14 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>' +
      '<text x="' + (ox + 41.25 * S).toFixed(1) + '" y="' + (smTopY + 6.2 * S).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#075985">7.5×14</text>' +
      '<text x="' + (ox + 41.25 * S).toFixed(1) + '" y="' + (smTopY + 9.0 * S).toFixed(1) + '" text-anchor="middle" font-size="6.9" font-weight="700" fill="#0369a1">37.5"–45"</text>' +
      '<text x="' + (ox + W * S / 2).toFixed(1) + '" y="' + (lgTopY - 7).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#0369a1">Staggered Niches (~39"–58" &amp; ~44"–58" AFF · Aligned @ 58" Head)</text>' +
      '<rect x="' + ox + '" y="' + (oy + (H - 2.625) * S).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (2.625 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>' +
      badgeSvg(ox + W * S / 2, oy + H * S - 24, "STARTER: 2-5/8\" ON 1/8\" SHIMS OVER 22\" TUB DECK", "#b45309", "#ffffff") +
      '<line x1="' + (ox - 10) + '" y1="' + (oy + H * S).toFixed(1) + '" x2="' + (ox + W * S + 10).toFixed(1) + '" y2="' + (oy + H * S).toFixed(1) + '" stroke="#0f172a" stroke-width="3.2"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.2" font-weight="800" fill="#334155">← West Window Corner (0")</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.2" font-weight="800" fill="#334155">East Valve Corner (69-5/16") →</text>' +
    '</svg></div>';
  }

  function buildStep4EastValveSvg() {
    var S = 4.0, ox = 86, oy = 54, W = 54.0, H = 93.25;
    var svgW = Math.round(ox * 2 + W * S + 68), svgH = Math.round(oy + H * S + 46);
    function ey(aff) { return oy + (H - aff) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 4 1:1 East Valve Wet Wall Tile Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="20" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">EAST VALVE WET WALL (0"–35" STOP · 1:1) · ← N 0" | S →</text>' +
      badgeSvg(ox + 22 * S, 39, "RUN B: 6 pcs 2\"×6\" @ 93-1/4\" + C1 2\"×2\" CORNER", "#0f766e", "#ffffff") +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>' +
      '<rect x="' + ox + '" y="' + ey(93.25).toFixed(1) + '" width="' + (35 * S).toFixed(1) + '" height="' + (71.25 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + (ox + 35 * S).toFixed(1) + '" y="' + ey(43).toFixed(1) + '" width="' + (19 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/>' +
      '<text x="' + (ox + 44.5 * S).toFixed(1) + '" y="' + ey(20).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#475569">43" Dry Wainscot</text>' +
      '<rect x="' + (ox + 32 * S).toFixed(1) + '" y="' + ey(22).toFixed(1) + '" width="' + (3 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>' +
      /* 32" Tub End + 33" Stone Apron + 32" Halo Glass Screen / Wood Blocking Line (22"-80.25" AFF) */
      '<rect x="' + ox + '" y="' + ey(22).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>' +
      '<text x="' + (ox + 16.5 * S).toFixed(1) + '" y="' + ey(10).toFixed(1) + '" text-anchor="middle" font-size="9.0" font-weight="800" fill="#334155">32" Tub + 33" Apron</text>' +
      '<line x1="' + (ox + 32 * S).toFixed(1) + '" y1="' + ey(80.25).toFixed(1) + '" x2="' + (ox + 32 * S).toFixed(1) + '" y2="' + ey(22).toFixed(1) + '" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="6 3"/>' +
      '<text x="' + (ox + 30.5 * S).toFixed(1) + '" y="' + ey(66).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#0369a1">32" Glass Screen / Blocking</text>' +
      '<rect x="' + ox + '" y="' + ey(93.25).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.6"/>' +
      '<rect x="' + (ox + 33 * S).toFixed(1) + '" y="' + ey(91.25).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (91.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      '<rect x="' + (ox + 33 * S).toFixed(1) + '" y="' + ey(93.25).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#fde047" stroke="#ca8a04" stroke-width="2"/>' +
      '<circle cx="' + (ox + 16 * S).toFixed(1) + '" cy="' + ey(46).toFixed(1) + '" r="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>' +
      '<text x="' + (ox + 16 * S).toFixed(1) + '" y="' + (ey(46) + 3).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#92400e">Delta</text>' +
      '<circle cx="' + (ox + 16 * S).toFixed(1) + '" cy="' + ey(80).toFixed(1) + '" r="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>' +
      badgeSvg(ox + 45.5 * S, ey(56), "RUN C: 16 pcs 2\"×6\" @ 35\"", "#0f172a", "#ffffff") +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.2" font-weight="800" fill="#b91c1c">← North Corner = Tape 0"</text>' +
      '<text x="' + (ox + 35 * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#0f766e">35" Plumb Stop →</text>' +
    '</svg></div>';
  }

  function buildStep5WestWindowSvg() {
    var S = 4.0, ox = 86, oy = 50, W = 54.0, H = 93.25;
    var svgW = Math.round(ox * 2 + W * S + 68), svgH = Math.round(oy + H * S + 46);
    function wy(aff) { return oy + (H - aff) * S; }
    function wx(fromNorth) { return ox + (W - fromNorth) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 5 1:1 West Window Wet Wall Below 43 Inch Sill">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">WEST WINDOW WET WALL (BELOW 43" SILL · 1:1) · ← S | N 0" →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>' +
      /* Left of 35" stop: Dry 43" Wainscot Cap aligning directly into 43" Window Sill */
      '<rect x="' + wx(54).toFixed(1) + '" y="' + wy(43).toFixed(1) + '" width="' + (19 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.4"/>' +
      '<text x="' + wx(44.5).toFixed(1) + '" y="' + wy(14).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#475569">43" Dry Wainscot</text>' +
      /* Frosted Window + 5-1/4" (1x6) Solid Pine Casing whose South/Left outer edge aligns with 35" Sill/Tile Stop */
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(84.25).toFixed(1) + '" width="' + (34.25 * S).toFixed(1) + '" height="' + (41.25 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1.8"/>' +
      '<rect x="' + wx(29.75).toFixed(1) + '" y="' + wy(79).toFixed(1) + '" width="' + (23.75 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>' +
      '<text x="' + wx(17.875).toFixed(1) + '" y="' + wy(64).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#075985">Frosted Window + 5-1/4" Pine Casing</text>' +
      '<text x="' + wx(17.875).toFixed(1) + '" y="' + wy(54).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">ZERO WALL TILE ABOVE 43" SILL</text>' +
      /* Continuous 43" Sill / Wainscot Cap datum + 35" Wet Tile Zone Below Sill */
      '<line x1="' + wx(54).toFixed(1) + '" y1="' + wy(43).toFixed(1) + '" x2="' + wx(0).toFixed(1) + '" y2="' + wy(43).toFixed(1) + '" stroke="#0f172a" stroke-width="3.0"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(43).toFixed(1) + '" width="' + (35 * S).toFixed(1) + '" height="' + (21 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(22).toFixed(1) + '" width="' + (3 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(43).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      '<rect x="' + wx(32).toFixed(1) + '" y="' + wy(22).toFixed(1) + '" width="' + (32 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>' +
      '<text x="' + wx(16).toFixed(1) + '" y="' + wy(10).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#334155">32" Tub End</text>' +
      badgeSvg(wx(16.5), wy(33), "3\"×6\" TILE STOPS AT 43\" SILL", "#0284c7", "#ffffff") +
      badgeSvg(wx(44.5), wy(27), "RUN D: 8 pcs 2\"×6\" @ 35\"", "#0f766e", "#ffffff") +
      badgeSvg(wx(25), wy(90), "WET WALL GROUT: #77 FROST + 100% SILICONE", "#0f172a", "#ffffff") +
      '<text x="' + wx(35).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#0f766e">← 35" Sill &amp; Bullnose Stop</text>' +
      '<text x="' + wx(0).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.2" font-weight="800" fill="#b91c1c">North Corner = Tape 0" →</text>' +
    '</svg></div>';
  }

  function renderMaterialsDrawer() {
    var bom = (state.data && Array.isArray(state.data.materials_bom)) ? state.data.materials_bom : [];
    var tileRows = bom.filter(function (m) {
      return m && (m.category === "tile_and_setting" || m.category === "waterproofing_and_substrates" || String(m.id || "").indexOf("MAT-TILE") === 0 || String(m.id || "").indexOf("MAT-WP") === 0);
    });
    if (!tileRows.length) return "";
    var html = '<section class="u4h-card" style="margin-top:12px;">' +
      '<h2 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Bathroom Tile, Bullnose, Grout & Silicone List (Tile Scope Only)", "Materiales de Azulejo, Boleados, Boquilla y Silicón (Solo Azulejo)", "Материалы плитки, булноузов, затирки и силикона")) + '</h2>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>' + esc(t("Item", "Material", "Позиция")) + '</th>' +
        '<th>' + esc(t("SKU / Spec", "SKU / Modelo", "Артикул")) + '</th>' +
        '<th>' + esc(t("Qty", "Cant.", "Кол-во")) + '</th>' +
      '</tr></thead><tbody>';
    tileRows.forEach(function (m) {
      var nm = state.lang === "es" ? (m.name_es || m.name_en) : (state.lang === "ru" ? (m.name_ru || m.name_en) : m.name_en);
      html += '<tr><td><strong>' + esc(nm) + '</strong></td><td><code>' + esc(m.sku_or_model || "") + '</code></td><td>' + esc(m.qty_gross || m.qty_net || "") + '</td></tr>';
    });
    html += '</tbody></table></div></section>';
    return html;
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
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:12px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Stand", "Dónde Pararte", "Где встать")) + '</div>' +
        '<div style="margin:2px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<div class="u4h-info-title">' + esc(t("Tile & Materials for This Step", "Azulejo y Materiales de Este Paso", "Плитка и материалы шага")) + '</div>' +
        renderKvRows(st.grabRows) +
      '</div>' +
      '<div data-crew-slot="actions" style="margin-top:12px;">' +
        '<h3 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Steps", "Pasos en Orden", "Пошагово")) + '</h3>';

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
      holdEl.innerHTML = '<strong>' + esc(t("Pre-Tile Gate:", "Filtro Pre-Azulejo:", "Перед укладкой:")) + '</strong> ' +
        esc(t("Verify pine window trim + RedGard photo first · Zero metal trim · #93 Warm Gray floor, #77 Frost walls.",
              "Verifica marco de pino + foto RedGard antes de azulejar · Cero metal · Piso #93 Warm Gray, muros #77 Frost.",
              "Проверьте окно и фото RedGard · Без металла · Пол #93 Warm Gray, стены #77 Frost."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_ES.pdf"
      : "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_EN.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Tile Datum:", "Referencia:", "Отметки:")) + '</strong> ' + esc(t("22\" tub · 2-5/8\" start · 58\" niches · 93-1/4\" cap · 35\" stops", "Tina 22\" · inicio 2-5/8\" · nichos 58\" · tope 93-1/4\" · cierre 35\"", "Борт 22\" · старт 2-5/8\" · ниши 58\" · верх 93-1/4\" · края 35\"")) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Tile List ▾", "Opciones y Materiales ▾", "Опции и материалы ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 5 Steps", "Ver los 5 Pasos", "Все 5 шагов")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.view === "bom" ? " is-active" : "") + '" data-toggle-bom="1">' + esc(t("Tile & Grout List", "Lista de Azulejo y Boquilla", "Ведомость плитки")) + '</button>' +
          '<a class="u4h-btn is-primary" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Printable Tile PDF", "⬇ PDF de Azulejo", "⬇ PDF плитки")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Bathroom Tile & Niches Plan (Steps 1–5)", "Baño: Plan de Azulejo y Nichos (Pasos 1–5)", "Ванная: План плитки и ниш (Шаги 1–5)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered tile steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && state.view === "steps" && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var body = "";
    if (state.view === "bom") {
      body = renderMaterialsDrawer();
    } else if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderMaterialsDrawer();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length);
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
        summary: "Bathroom Tile & Niches Plan (" + state.liveRev + ") · Step " + cur.num + "/5: " + cur.titleEn + " · " + cur.guardEn
      });
    }
  }

  function syncFromHash() {
    var h = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(h.indexOf("=") >= 0 ? h : (h ? "step=" + h : ""));
    var raw = String(hp.get("step") || "").toLowerCase();
    if (raw === "bom" || raw === "materials") { state.view = "bom"; return true; }
    var n = parseInt(raw.replace(/^step-?/, ""), 10);
    if (!isNaN(n) && n >= 1 && n <= 5) { state.view = "steps"; state.stepIdx = n - 1; return true; }
    return false;
  }

  window.U4PLAN = {
    getState: function () {
      var steps = getSteps();
      var cur = steps[state.stepIdx] || steps[0];
      return {
        ok: true,
        planId: "bathroom-tile",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: "step-" + cur.num,
        phase: cur.num,
        summary: "Bathroom Tile & Niches Plan · Step " + cur.num + "/5 (" + cur.titleEn + ")"
      };
    },
    setLang: function (l) { state.lang = normLang(l); render(); },
    getLang: function () { return state.lang; },
    applyLiveData: applyLiveBathroomData
  };

  window.U4PlanControl = {
    showView: function (args) {
      if (args && args.step) {
        var n = parseInt(String(args.step).replace(/\D+/g, ""), 10);
        if (!isNaN(n) && n >= 1 && n <= 5) { state.stepIdx = n - 1; state.view = "steps"; }
      }
      render();
      return window.U4PLAN.getState();
    },
    applyLiveData: applyLiveBathroomData,
    reloadLiveData: function (truth) {
      if (truth && truth.data) return applyLiveBathroomData(truth.data, truth.meta, truth);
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
        planId: "bathroom-tile",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveBathroomData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "bathroom-tile",
        room: "bathroom",
        titleEn: "Bathroom Tile & Niches Plan",
        titleEs: "Baño: Plan de Azulejo y Nichos",
        titleRu: "Ванная: План плитки и ниш",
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
        var b = ev.target.closest("[data-step-idx],[data-huddle],[data-show-all],[data-toggle-bom],[data-u4-refresh]");
        if (!b) return;
        if (b.hasAttribute("data-step-idx")) {
          state.view = "steps";
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
          window.scrollTo(0, 0);
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.view = "steps";
          state.showAll = !state.showAll;
        } else if (b.hasAttribute("data-toggle-bom")) {
          state.view = state.view === "bom" ? "steps" : "bom";
        } else if (b.hasAttribute("data-u4-refresh")) {
          if (window.U4PlanNav && typeof window.U4PlanNav.loadPlanTruth === "function") {
            window.U4PlanNav.loadPlanTruth("bathroom-tile", { liveRefresh: true, query: "live_refresh=1", onPlanData: applyLiveBathroomData });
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
