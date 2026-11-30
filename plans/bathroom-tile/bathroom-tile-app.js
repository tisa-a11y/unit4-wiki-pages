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
        titleEn: "Verify Window/Waterproofing Gate, Grout 12\"×24\" Floor & Protect w/ Ram Board",
        titleEs: "Verifica Ventana e Impermeabilización, Emboquilla Piso 12\"×24\" y Cubre con Ram Board",
        titleRu: "Проверьте окно и гидроизоляцию, затрите пол 12\"×24\" и укройте картоном",
        svgFn: buildStep1FloorSvg,
        whereEn: "Work across the laid 72-1/8\" × 82-1/8\" Calacatta Gem 12\"×24\" matte porcelain floor (South entry threshold = finish exit).",
        whereEs: "Trabaja sobre el piso colocado de porcelanato mate Calacatta Gem 12\"×24\" (72-1/8\" × 82-1/8\") saliendo hacia la puerta Sur.",
        whereRu: "Работайте по уложенному матовому керамограниту Calacatta Gem 12\"×24\" по направлению к южной двери.",
        grab: [
          t("Grout: MAPEI Ultracolor Plus FA #93 Warm Gray (#672472) for FLOOR ONLY + 18 pcs 3\"×12\" porcelain bullnose base (dry walls)", "Boquilla: MAPEI Ultracolor Plus FA #93 Warm Gray (#672472) SOLO PARA PISO + 18 pzas zoclo boleado 3\"×12\"", "Затирка: MAPEI #93 Warm Gray (#672472) ТОЛЬКО ДЛЯ ПОЛА + 18 шт. плинтуса 3\"×12\""),
          t("Wall tile stock check: AO 0025 Ice White 3\"×6\" (5 boxes / 500 pcs) + 46 pcs 2\"×6\" glossy bullnose (41–42 uncut + spares, 0025S42691P4) + 2 pcs 2\"×2\" C1 corners + 2× 24\"×48\" slabs", "Conteo azulejo muro: AO 0025 3\"×6\" (5 cajas / 500 pzas) + 46 pzas boleado 2\"×6\" (0025S42691P4) + 2 esquinas C1 + 2 placas 24\"×48\"", "Проверка запаса: AO 0025 3\"×6\" (5 коробок) + 46 шт. булноуза 2\"×6\" + 2 угла C1 + 2 плиты 24\"×48\""),
          t("Protection: Heavy Ram Board roll + painter's seam tape + 2-layer marble tub deck protection (never use acid near marble!)", "Protección: Rollo Ram Board grueso + cinta + doble protección sobre cubierta de mármol de tina (¡cero ácido!)", "Защита: Листы Ram Board + двухслойная защита мраморного борта ванны (без кислот!)")
        ],
        actions: [
          {
            id: "t1a",
            en: "Confirm frosted window, solid 1×6 pine casing, 43\" sill waterproofing tie-in, and RedGard photo check are complete before wall tile.",
            es: "Confirma ventana esmerilada, marco de pino sólido 1×6, repisa 43\" sellada y foto de RedGard antes de pegar azulejo en muro.",
            ru: "Убедитесь, что матовое окно, сосновый наличник 1×6, гидроизоляция подоконника 43\" и фото RedGard готовы."
          },
          {
            id: "t1b",
            en: "Verify all 5 boxes of 3\"×6\" AO 0025 tile, 46 pieces of 2\"×6\" glossy surface bullnose, 2 C1 corners, and 2 slabs on site.",
            es: "Verifica en sitio las 5 cajas de azulejo 3\"×6\" AO 0025, 46 piezas de boleado brillante 2\"×6\", 2 esquinas C1 y 2 losas 24\"×48\".",
            ru: "Проверьте наличие 5 коробок 3\"×6\" AO 0025, 46 шт. глянцевого булноуза 2\"×6\", 2 углов C1 и 2 плит 24\"×48\"."
          },
          {
            id: "t1c",
            en: "Install 18 pieces of 3\"×12\" bullnose base along dry zones and grout the 12\"×24\" floor in #93 Warm Gray (#672472).",
            es: "Instala las 18 piezas de zoclo boleado 3\"×12\" en zonas secas y aplica boquilla #93 Warm Gray (#672472) en el piso 12\"×24\".",
            ru: "Установите 18 шт. плинтуса 3\"×12\" в сухих зонах и затрите пол 12\"×24\" составом #93 Warm Gray (#672472)."
          },
          {
            id: "t1d",
            en: "Protect cured floor tile, the rimless Kohler K-1821 tub, and the marble deck + 3/4\" OSB subdeck before setting wall tile.",
            es: "Proteger el piso curado, la tina sin pestaña Kohler K-1821, la cubierta de mármol y la base OSB de 3/4\" antes de azulejar muros.",
            ru: "Укройте затёртый пол, безбортную ванну Kohler K-1821, мраморную плиту и основание OSB 3/4\" до облицовки стен."
          }
        ],
        guardEn: "HARD GATE: Never start wall tile until the frosted tub window, solid 1×6 pine casing (zero MDF), and continuous RedGard waterproofing photo check pass. Never use #77 Frost on the floor.",
        guardEs: "FILTRO OBLIGATORIO: Nunca inicies azulejo de muro sin ventana esmerilada, marco de pino 1×6 (cero MDF) y foto de RedGard aprobada. Nunca uses #77 Frost en el piso.",
        guardRu: "СТОП: Не начинайте облицовку стен без готового окна, соснового наличника 1×6 и фото гидроизоляции RedGard.",
        checkEn: "Floor grouted in #93 Warm Gray (#672472), 3\"×12\" base set, Ram Board taped down, and 5 boxes + 46 bullnose verified.",
        checkEs: "Piso emboquillado en #93 Warm Gray (#672472), zoclo colocado, Ram Board sellado y 5 cajas + 46 boleados verificados.",
        checkRu: "Пол затёрт (#93 Warm Gray), плинтус установлен, Ram Board проклеен, 5 коробок + 46 булноузов проверены."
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
        whereEn: "Measure both waterproofed framed recesses on the North Tub Back Wall (11\"×19\" left ~48\"–67\" AFF + 7.5\"×14\" right ~44\"–58\" AFF; field-verify framed openings), then cut at the wet saw.",
        whereEs: "Mide en sitio ambos nichos ya enmarcados e impermeabilizados en el Muro Norte (11\"×19\" izq ~48\"–67\" + 7.5\"×14\" der ~44\"–58\" SNPT) y corta en húmedo.",
        whereRu: "Замерьте по месту обе готовые ниши на северной стене (11\"×19\" слева ~48\"–67\" и 7.5\"×14\" справа ~44\"–58\" AFF) и раскроите на станке.",
        grab: [
          t("2× 24\"×48\" polished/matte white porcelain slabs (Slab 1 = both seamless 1-piece backs; Slab 2 = pitched sills, jambs & heads)", "2× placas blancas de porcelanato 24\"×48\" (Placa 1 = 2 fondos de 1 pieza; Placa 2 = repisas, jambas y cabezales)", "2× белые керамогранитные плиты 24\"×48\" (Плита 1 = задние стенки; Плита 2 = полки и откосы)"),
          t("Wet saw w/ continuous-rim porcelain diamond blade + diamond polishing pad + white polymer-modified thinset", "Cortadora húmeda con disco continuo para porcelanato + esponja diamante + adhesivo blanco modificado", "Мокрый плиткорез с алмазным диском + алмазный брусок + белый клей"),
          t("Torpedo level (verify 1/4\" per foot pitch into tub on both sills)", "Nivel torpedo (verifica pendiente de 1/4\" por pie hacia la tina en ambas repisas)", "Короткий уровень (проверка уклона полок 1/4\" на фут в сторону ванны)")
        ],
        actions: [
          {
            id: "t2a",
            en: "Cut seamless 1-piece back panels for the 11\"×19\" niche and 7.5\"×14\" niche from Slab 1 and dress edges smooth.",
            es: "Prepara los fondos de 1 sola pieza para el nicho 11\"×19\" y el nicho 7.5\"×14\" de la Placa 1 y pule los cantos.",
            ru: "Вырежьте цельные задние стенки ниш 11\"×19\" и 7.5\"×14\" из Плиты 1 и отшлифуйте кромки."
          },
          {
            id: "t2b",
            en: "Install each seamless back panel flat into its RedGard-coated recess first with 95%+ white thinset coverage.",
            es: "Instala primero cada panel trasero al fondo del nicho impermeabilizado con >=95% de cobertura de adhesivo blanco.",
            ru: "Сначала уложите задние стенки в гидроизолированные ниши с покрытием белым клеем не менее 95%."
          },
          {
            id: "t2c",
            en: "Install each bottom sill overlapping the back panel with a 1/4\" per foot downward pitch toward the tub.",
            es: "Instala cada repisa inferior cubriendo el canto del fondo con pendiente de 1/4\" por pie hacia la tina.",
            ru: "Установите нижние полки внахлёст на заднюю стенку с уклоном 1/4\" на фут в сторону ванны."
          },
          {
            id: "t2d",
            en: "Install left/right side jambs standing on top of the pitched sill, then set top head last (zero metal trim).",
            es: "Instala las jambas laterales apoyadas sobre la repisa inclinada y coloca el cabezal superior al final (cero metal).",
            ru: "Поставьте боковые откосы поверх уклонной полки, а верхнюю перемычку установите последней (без металла)."
          }
        ],
        guardEn: "ZERO METAL/SCHLUTER TRIM ANYWHERE: Side jambs MUST sit on top of the pitched sill (never beside it) so corner water sheds straight into the tub.",
        guardEs: "CERO PERFILES METÁLICOS/SCHLUTER: Las jambas laterales DEBEN apoyar encima de la repisa inclinada para que el agua escurra hacia la tina.",
        guardRu: "БЕЗ МЕТАЛЛИЧЕСКИХ ПРОФИЛЕЙ: Боковые откосы ставятся строго ПОВЕРХ полки с уклоном к ванне.",
        checkEn: "Both framed porcelain niche liners set square with #60->#120->#200 polished edges, and water drains cleanly off both pitched sills.",
        checkEs: "Ambos forros de nicho colocados a escuadra con cantos pulidos y ambas repisas drenan limpio hacia la tina.",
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
        titleEn: "North Tub Back Wall — 2-5/8\" Anti-Sliver Start on Marble Deck to 93-1/4\" + 12 Run A Bullnose",
        titleEs: "Muro Norte de Tina — Inicio 2-5/8\" sobre Cubierta de Mármol hasta 93-1/4\" + 12 Boleados A",
        titleRu: "Северная стена ванны — Старт 2-5/8\" от мраморного борта до 93-1/4\" + 12 булноузов A",
        svgFn: buildStep3NorthWallSvg,
        whereEn: "Stand inside the rimless Kohler K-1821 tub facing NORTH (Left = West window wall 0\", Right = East valve wall 69-5/16\"). Hook tape 0\" on the 22\" AFF marble tub deck.",
        whereEs: "Párate frente al Muro NORTE (Izquierda = Oeste ventana 0\", Derecha = Este válvula 69-5/16\"). Mide hacia arriba desde la cubierta de mármol (22\" SNPT).",
        whereRu: "Встаньте лицом на СЕВЕР (слева — западная стена 0\", справа — восточная 69-5/16\"). Отмеряйте от мраморной плиты 22\" AFF.",
        grab: [
          t("Field tile: American Olean 0025 Ice White 3\"×6\" glossy subway (5 boxes total, 50% running bond, 1/16\" spacers + leveling wedges)", "Azulejo: AO 0025 Ice White 3\"×6\" brillante (5 cajas total, cuatrapeado al 50%, separadores 1/16\")", "Плитка: AO 0025 Ice White 3\"×6\" глянцевая (5 коробок, разбежка 50%, крестики 1/16\")"),
          t("Top cap (Run A): 12 uncut sticks of 2\"×6\" glossy surface bullnose (AO 0025S42691P4, bullnosed edge UP at 93-1/4\" AFF)", "Remate superior (Tramo A): 12 tiras enteras de boleado 2\"×6\" (0025S42691P4, canto boleado ARRIBA a 93-1/4\" SNPT)", "Верхний бордюр (Участок A): 12 целых булноузов 2\"×6\" (скругление ВВЕРХ на 93-1/4\" AFF)"),
          t("1/8\" plastic horseshoe shims on marble tub deck + neutral-cure 100% silicone (K-1821 is rimless drop-in — zero tub flange!)", "Calzas de 1/8\" sobre cubierta de mármol + silicón neutro 100% (¡la tina K-1821 no tiene pestaña vertical!)", "Подкладки 1/8\" на мраморную плиту + нейтральный 100% силикон (ванна K-1821 без отбортовки!)")
        ],
        actions: [
          {
            id: "t3a",
            en: "Verify continuous wall membrane ties onto the marble deck top (protecting 3/4\" OSB subdeck) and check stone lip alignment with finished tile.",
            es: "Verifica que la membrana baje continua sobre la cubierta de mármol (protegiendo el OSB de 3/4\") y revisa el volado respecto al azulejo.",
            ru: "Убедитесь, что гидроизоляция заведена на мраморную плиту (защита OSB 3/4\") и проверьте свес камня относительно плитки."
          },
          {
            id: "t3b",
            en: "Install the 2-5/8\" scribed starter course on 1/8\" horseshoe shims above the horizontal marble tub deck (zero ledger screws in membrane).",
            es: "Instala la hilada inicial de 2-5/8\" sobre calzas de 1/8\" encima de la cubierta de mármol (cero tornillos guía en la membrana).",
            ru: "Уложите стартовый ряд 2-5/8\" на подкладки 1/8\" над горизонтальной мраморной плитой (без саморезов в гидроизоляции)."
          },
          {
            id: "t3c",
            en: "Install 3\"×6\" courses cleanly around both porcelain niche frames up to 91-1/4\" AFF (leave 1/8\" perimeter joint at niches).",
            es: "Instala hiladas 3\"×6\" enmarcando al ras ambos nichos de porcelanato hasta 91-1/4\" SNPT con junta limpia de 1/8\".",
            ru: "Выложите ряды 3\"×6\" вокруг обеих керамогранитных ниш до отметки 91-1/4\" AFF со швом 1/8\"."
          },
          {
            id: "t3d",
            en: "Install 12 pieces of Run A 2\"×6\" glossy bullnose horizontally along the top to finish at 93-1/4\" AFF.",
            es: "Instala las 12 piezas de boleado 2\"×6\" (Tramo A) arriba con canto boleado hacia el techo cerrando en 93-1/4\" SNPT.",
            ru: "Установите 12 шт. верхнего булноуза 2\"×6\" (Участок A) закруглением вверх до итоговой отметки 93-1/4\" AFF."
          }
        ],
        guardEn: "RIMLESS K-1821 TUB + MARBLE DECK RULE: K-1821 has ZERO tiling flange! Keep thinset 100% out of the 1/8\" upper tile-to-marble joint AND seal the separate 1/8\" inner stone-to-tub-rim joint with 100% neutral-cure silicone.",
        guardEs: "REGLA TINA K-1821 SIN PESTAÑA: ¡La tina K-1821 NO tiene pestaña! Deja libre de adhesivo la junta superior azulejo-mármol de 1/8\" Y sella aparte la junta interior piedra-tina de 1/8\" con silicón neutro 100%.",
        guardRu: "ПРАВИЛО БЕЗБОРТНОЙ ВАННЫ K-1821: У K-1821 НЕТ вертикального бортика! Очистите шов 1/8\" плитка-мрамор И отдельно просиликоньте внутренний шов 1/8\" мрамор-ванна.",
        checkEn: "North Wall Done: Courses carry straight across to East & West walls and Run A bullnose sits dead-level at 93-1/4\" AFF.",
        checkEs: "Muro Norte Listo: Las juntas continúan a nivel hacia muros Este y Oeste y el Tramo A cierra exacto en 93-1/4\" SNPT.",
        checkRu: "Северная стена готова: швы переходят на смежные стены по уровню, верхний край ровно 93-1/4\" AFF."
      },
      {
        num: 4,
        pillEn: "4. East Valve Wall",
        pillEs: "4. Muro Este",
        pillRu: "4. Восточная стена",
        badgeEn: "Step 4 of 5 · Face East Valve Wet Wall (35\" Stop · ← N | S →)",
        badgeEs: "Paso 4 de 5 · De Frente al Muro Este de Válvula (Tope 35\" · ← N | S →)",
        badgeRu: "Шаг 4 из 5 · Лицом к восточной стене смесителя (Край 35\" · ← С | Ю →)",
        titleEn: "East Valve Wet Wall — Tile to 35\" Plumb Stop + Runs B (6), C (16) & C1 Corners",
        titleEs: "Muro Este de Válvula — Azulejo hasta Tope 35\" + Tramos B (6), C (16) y Esquina C1",
        titleRu: "Восточная стена смесителя — Плитка до 35\" + булноузы B (6), C (16) и угол C1",
        svgFn: buildStep4EastValveSvg,
        whereEn: "Turn right to face EAST (Left = North tub corner 0\", Right = 35\" wet-zone plumb stop; 32\" tub apron + 3\" splash margin). Hook tape 0\" at the LEFT (North) corner.",
        whereEs: "Gira a la derecha mirando al ESTE (Izquierda = esquina Norte 0\", Derecha = línea a plomo en 35\"). Engancha 0\" a la IZQUIERDA (Norte) y mide 35\" a la derecha.",
        whereRu: "Повернитесь лицом на ВОСТОК (слева — северный угол 0\", справа — вертикальная граница 35\"). Отмерьте 35\" вправо.",
        grab: [
          t("AO 0025 3\"×6\" field tile + diamond hole saws for Kohler Rite-Temp valve / Delta Arcadia 144892-CZ-HS trim & shower arm", "Azulejo AO 0025 3\"×6\" + brocas diamantadas para válvula Kohler Rite-Temp / maneral Delta Arcadia 144892-CZ-HS y brazo", "Плитка AO 0025 3\"×6\" + алмазные коронки под клапан Kohler Rite-Temp / смеситель Delta Arcadia 144892-CZ-HS"),
          t("Bullnose: 6 pcs Run B (top horizontal 93-1/4\" AFF) + 16 pcs Run C (vertical plumb stop 0\"->93-1/4\" AFF at 35\")", "Boleado 2\"×6\": 6 pzas Tramo B (arriba a 93-1/4\") + 16 pzas Tramo C (vertical a plomo en 35\" desde piso hasta 93-1/4\")", "Булноуз 2\"×6\": 6 шт. Участок B (верх 93-1/4\") + 16 шт. Участок C (вертикаль на 35\")"),
          t("Corner: 2 pcs AO 0025SN42691P2 2\"×2\" glossy bullnose corner at top-right C1 intersection (35\" S × 93-1/4\" AFF)", "Esquina C1: 2 pzas esquina boleada 2\"×2\" (0025SN42691P2) en el cruce 35\" Sur × 93-1/4\" SNPT", "Угол C1: 2 шт. углового элемента 2\"×2\" (0025SN42691P2) в точке 35\" × 93-1/4\" AFF")
        ],
        actions: [
          {
            id: "t4a",
            en: "Verify Kohler Rite-Temp / Delta Arcadia 144892-CZ-HS plaster guard depth against finished tile face and mark a 35\" S laser-plumb stop.",
            es: "Verifica la profundidad de la válvula Kohler Rite-Temp / maneral Delta Arcadia 144892-CZ-HS frente al azulejo y traza tope a plomo en 35\" Sur.",
            ru: "Проверьте вылет монтажного короба смесителя Kohler Rite-Temp / Delta Arcadia 144892-CZ-HS и отбейте вертикаль края плитки на 35\"."
          },
          {
            id: "t4b",
            en: "Wrap 3\"×6\" courses from the North corner out to 33\" South (leaving 2\" for Run C vertical bullnose), including the 3\"×22\" apron leg.",
            es: "Continúa las hiladas 3\"×6\" desde la esquina Norte hasta 33\" Sur (dejando 2\" para el boleado vertical C) bajando al piso junto al faldón.",
            ru: "Продолжите ряды 3\"×6\" от северного угла до 33\" (оставив 2\" под вертикальный булноуз C), включая участок у экрана ванны."
          },
          {
            id: "t4c",
            en: "Install 16 pieces of Run C 2\"×6\" bullnose vertically along the 35\" plumb stop from floor to 91-1/4\" AFF (bullnose facing South).",
            es: "Instala 16 piezas de boleado 2\"×6\" (Tramo C) verticalmente en el tope de 35\" con el canto boleado mirando al Sur (zona seca).",
            ru: "Установите 16 шт. булноуза 2\"×6\" (Участок C) вертикально по линии 35\" скруглением к сухой зоне."
          },
          {
            id: "t4d",
            en: "Install 6 pieces of Run B top bullnose at 93-1/4\" AFF and finish the 35\" × 93-1/4\" corner with the 2\"×2\" C1 corner piece.",
            es: "Instala 6 piezas superiores Tramo B a 93-1/4\" SNPT y cierra el cruce 35\" × 93-1/4\" con la esquina boleada 2\"×2\" C1.",
            ru: "Установите 6 верхних булноузов Участка B на 93-1/4\" AFF и замкните угол элементом 2\"×2\" C1."
          }
        ],
        guardEn: "Check Halo 34\" hinged glass screen wall-channel plumb line (y=32\" on tub rim) — verify solid wood blocking sits behind tile at 22\"–80\" AFF before grouting.",
        guardEs: "Verifica plomo para el perfil de la mampara Halo de 34\" (en y=32\" sobre tina) y que el refuerzo sólido esté detrás antes de emboquillar.",
        guardRu: "Проверьте вертикаль под профиль стеклянной шторки Halo (y=32\") и наличие закладной за плиткой.",
        checkEn: "East Wet Wall Done: Plumb 35\" bullnose stop, C1 corner clean, and horizontal joints match North Wall.",
        checkEs: "Muro Este Listo: Tope vertical boleado a plomo en 35\", esquina C1 limpia y juntas alineadas con Muro Norte.",
        checkRu: "Восточная мокрая зона готова: ровный вертикальный край 35\", угол C1 и совпадение всех швов."
      },
      {
        num: 5,
        pillEn: "5. West Sill & Grout",
        pillEs: "5. Oeste y Boquilla",
        pillRu: "5. Запад и затирка",
        badgeEn: "Step 5 of 5 · Face West Window Wall (35\" to 43\" Sill ONLY) + #77 Frost Grout",
        badgeEs: "Paso 5 de 5 · Muro Oeste (35\" solo hasta Repisa 43\") + Boquilla #77 Frost",
        badgeRu: "Шаг 5 из 5 · Западная стена (35\" до подоконника 43\") + затирка #77 Frost",
        titleEn: "West Window Wall (Below 43\" Sill Only) + #77 Frost Wall Grout & 100% Silicone",
        titleEs: "Muro Oeste bajo Repisa 43\" (8 Boleados D) + Boquilla #77 Frost y Silicón 100%",
        titleRu: "Западная стена ниже подоконника 43\" (8 булноузов D) + затирка #77 Frost и силикон",
        svgFn: buildStep5WestWindowSvg,
        whereEn: "Turn around to face WEST (Left = 35\" wet-zone plumb stop, Right = North tub corner 0\"). Tile ONLY from 22\" tub rim up to the 43\" solid pine window sill!",
        whereEs: "Gira para mirar al OESTE (Izquierda = tope 35\", Derecha = esquina Norte 0\"). ¡Azuleja ÚNICAMENTE desde la tina (22\") hasta bajo la repisa de pino a 43\" SNPT!",
        whereRu: "Повернитесь лицом на ЗАПАД (слева — граница 35\", справа — северный угол 0\"). Облицовывайте ТОЛЬКО от борта ванны 22\" до подоконника 43\"!",
        grab: [
          t("Run D Bullnose: 8 uncut sticks of 2\"×6\" glossy bullnose along 35\" vertical stop (floor/apron up to 43\" sill)", "Boleado Tramo D: 8 tiras de 2\"×6\" verticales en el tope de 35\" (hasta topar bajo la repisa de 43\")", "Булноуз Участка D: 8 шт. 2\"×6\" вертикально по границе 35\" до подоконника 43\""),
          t("WALL Grout: MAPEI Ultracolor Plus FA #77 Frost (#1053103) — WET WALLS & NICHES ONLY", "Boquilla MUROS: MAPEI Ultracolor Plus FA #77 Frost (#1053103) — SOLO MUROS Y NICHOS", "Затирка СТЕН: MAPEI Ultracolor Plus FA #77 Frost — ТОЛЬКО СТЕНЫ И НИШИ"),
          t("Sealant: MAPEI Mapesil T Plus 100% Silicone #77 Frost (#1053139) for tub rim, inside corners & 43\" window sill", "Sellador: Silicón 100% MAPEI Mapesil T Plus #77 Frost para borde de tina, esquinas interiores y repisa 43\"", "Герметик: 100% силикон MAPEI Mapesil T Plus #77 Frost для примыкания к ванне, углов и подоконника")
        ],
        actions: [
          {
            id: "t5a",
            en: "Install 3\"×6\" courses on the West 35\" wet zone strictly below the 43\" solid pine window sill (zero tile inside window casing).",
            es: "Instala hiladas 3\"×6\" en la zona húmeda Oeste de 35\" únicamente debajo de la repisa de pino de 43\" (cero azulejo en marco).",
            ru: "Уложите плитку 3\"×6\" на западном участке 35\" строго ниже соснового подоконника 43\" (без плитки в зоне наличника)."
          },
          {
            id: "t5b",
            en: "Install 8 pieces of Run D 2\"×6\" bullnose vertically along the 35\" stop up to the underside of the 43\" sill.",
            es: "Instala las 8 piezas de boleado 2\"×6\" (Tramo D) verticalmente en el tope de 35\" hasta tocar bajo la repisa de 43\".",
            ru: "Установите 8 шт. булноуза 2\"×6\" (Участок D) вертикально по линии 35\" до низа подоконника 43\"."
          },
          {
            id: "t5c",
            en: "Apply MAPEI #77 Frost grout across all 3\"×6\" wet walls and both porcelain niches after thinset cures.",
            es: "Aplica boquilla MAPEI #77 Frost en los 3 muros húmedos 3\"×6\" y ambos nichos de porcelanato una vez curado el adhesivo.",
            ru: "Затрите все стены с плиткой 3\"×6\" и обе ниши составом MAPEI #77 Frost после высыхания клея."
          },
          {
            id: "t5d",
            en: "Seal the 22\" tub-rim perimeter, vertical inside corners, and 43\" window sill joint with 100% #77 Frost silicone and snap final photo.",
            es: "Sella todo el perímetro de tina (22\"), esquinas verticales y junta bajo repisa 43\" con silicón 100% #77 Frost y toma foto final.",
            ru: "Загерметизируйте периметр ванны 22\", внутренние углы и шов под подоконником 43\" 100% силиконом #77 Frost и сделайте фото."
          }
        ],
        guardEn: "STOP AT 43\" SILL ON WEST WALL: Zero wall tile goes beside or above the solid 1×6 pine window casing. Never put cementitious grout in the tub-rim or corner movement joints — use 100% silicone only.",
        guardEs: "ALTO EN REPISA 43\" OESTE: Cero azulejo al lado o arriba del marco de pino 1×6. Nunca pongas boquilla rígida en la unión con tina o esquinas — usa solo silicón 100%.",
        guardRu: "СТОП НА ПОДОКОННИКЕ 43\": Выше подоконника плитка на западной стене не кладётся. Примыкание к ванне и углы — только 100% силикон.",
        checkEn: "Complete: Wet walls & niches grouted in #77 Frost, movement joints 100% siliconed, and completion photo saved.",
        checkEs: "Completo: Muros y nichos con boquilla #77 Frost, juntas con silicón 100% y foto final guardada en to-triage.",
        checkRu: "Готово: Стены и ниши затёрты (#77 Frost), швы примыкания просиликонены, финальное фото сохранено."
      }
    ];
  }

  /* ── SINGLE-SECTION 1:1 PROGRAMMATIC SVGS (scaleX === scaleY) ── */
  function badgeSvg(x, y, txt, bg, fg) {
    var w = Math.max(92, Math.round(String(txt).length * 5.6 + 14));
    return '<g><rect x="' + (x - w / 2).toFixed(1) + '" y="' + (y - 9).toFixed(1) + '" width="' + w + '" height="18" rx="4" fill="' + (bg || "#0f172a") + '"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 3.5).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" font-family="ui-monospace,monospace" fill="' + (fg || "#ffffff") + '">' + esc(txt) + '</text></g>';
  }

  function buildStep1FloorSvg() {
    var S = 4.2, ox = 84, oy = 42, W = 72.125, H = 82.125;
    var svgW = Math.round(ox * 2 + W * S), svgH = Math.round(oy + H * S + 44);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 1:1 Bathroom Floor Grout and 3x12 Base Plan">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 1 · FLOOR GROUT (#93 WARM GRAY) &amp; 3"×12" BASE (1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f1f5f9" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>' +
      '<text x="' + (ox + W * S / 2).toFixed(1) + '" y="' + (oy + 17 * S).toFixed(1) + '" text-anchor="middle" font-size="10.5" font-weight="800" fill="#075985">Kohler 66"×32" Tub (Protect w/ Blanket)</text>' +
      '<line x1="' + ox + '" y1="' + (oy + 56 * S).toFixed(1) + '" x2="' + (ox + W * S).toFixed(1) + '" y2="' + (oy + 56 * S).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      '<line x1="' + (ox + 24 * S).toFixed(1) + '" y1="' + (oy + 32 * S).toFixed(1) + '" x2="' + (ox + 24 * S).toFixed(1) + '" y2="' + (oy + H * S).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      '<line x1="' + (ox + 48 * S).toFixed(1) + '" y1="' + (oy + 32 * S).toFixed(1) + '" x2="' + (ox + 48 * S).toFixed(1) + '" y2="' + (oy + H * S).toFixed(1) + '" stroke="#cbd5e1" stroke-width="1.2"/>' +
      '<polyline class="u4-orth-route" points="' + ox + ',' + (oy + 35 * S).toFixed(1) + ' ' + ox + ',' + (oy + H * S).toFixed(1) + ' ' + (ox + W * S).toFixed(1) + ',' + (oy + H * S).toFixed(1) + ' ' + (ox + W * S).toFixed(1) + ',' + (oy + 35 * S).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="4"/>' +
      badgeSvg(ox + W * S / 2, oy + 47 * S, "12\"×24\" FLOOR -> #93 WARM GRAY GROUT", "#334155", "#ffffff") +
      badgeSvg(ox + W * S / 2, oy + 63 * S, "DRY PERIMETER -> 18 pcs 3\"×12\" BULLNOSE BASE", "#0f766e", "#ffffff") +
      badgeSvg(ox + W * S / 2, oy + 74 * S, "COVER FULL FLOOR IN TAPED RAM BOARD", "#b45309", "#ffffff") +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.5" font-weight="700" fill="#334155">South 28" Outward Door (Finish Grouting Out Through Threshold) · N ↑</text>' +
    '</svg></div>';
  }

  function buildStep2NicheSawSvg() {
    var S = 4.0, ox = 42, oy = 46;
    var svgW = 560, svgH = 290;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 1:1 2x 24x48 Porcelain Niche Slab Cut Map">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="280" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 2 · 2× 24"×48" SLAB CUTS &amp; 4-STEP HIDDEN-EDGE ORDER (1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (48 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (oy - 7) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f172a">SLAB 1 (24"×48") — SEAMLESS 1-PIECE BACKS</text>' +
      '<rect x="' + (ox + 8) + '" y="' + (oy + 8) + '" width="' + (19 * S).toFixed(1) + '" height="' + (11 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>' +
      '<text x="' + (ox + 8 + 9.5 * S).toFixed(1) + '" y="' + (oy + 8 + 6 * S).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#075985">1. Back: 11"×19"</text>' +
      '<rect x="' + (ox + 22 * S).toFixed(1) + '" y="' + (oy + 8) + '" width="' + (14 * S).toFixed(1) + '" height="' + (7.5 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>' +
      '<text x="' + (ox + 29 * S).toFixed(1) + '" y="' + (oy + 8 + 4.5 * S).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#075985">1. Back: 7.5"×14"</text>' +
      '<rect x="' + ox + '" y="' + (oy + 29 * S).toFixed(1) + '" width="' + (48 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (oy + 29 * S - 6).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f172a">SLAB 2 (24"×48") — SILLS, JAMBS &amp; HEADS</text>' +
      '<text x="' + (ox + 24 * S).toFixed(1) + '" y="' + (oy + 36 * S).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#0f766e">2. Sills (1/4"/ft Pitch) · 3. Jambs ON Sill · 4. Top Heads</text>' +
      '<rect x="274" y="46" width="256" height="214" rx="8" fill="#ffffff" stroke="#0f766e" stroke-width="2"/>' +
      '<text x="402" y="68" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0f766e">4-STEP HIDDEN-EDGE SECTION</text>' +
      '<text x="290" y="96" font-size="9.5" font-weight="700" fill="#0f172a">1. Set 1-pc Back flat into RedGard</text>' +
      '<text x="290" y="122" font-size="9.5" font-weight="700" fill="#0284c7">2. Set Sill overlapping Back (1/4"/ft pitch)</text>' +
      '<text x="290" y="148" font-size="9.5" font-weight="700" fill="#0f766e">3. Stand Side Jambs ON TOP of Sill</text>' +
      '<text x="290" y="174" font-size="9.5" font-weight="700" fill="#334155">4. Set Top Head last (measure framed opening)</text>' +
      badgeSvg(402, 224, "ZERO METAL / ZERO SCHLUTER TRIM", "#dc2626", "#ffffff") +
    '</svg></div>';
  }

  function buildStep3NorthWallSvg() {
    var S = 4.4, ox = 76, oy = 40, W = 69.3125, H = 71.25;
    var svgW = Math.round(ox * 2 + W * S), svgH = Math.round(oy + H * S + 48);
    var lgTopY = oy + (93.25 - 58.0) * S;
    var smTopY = oy + (93.25 - 58.0) * S;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 3 1:1 North Tub Back Wall Tile Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="23" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">NORTH TUB BACK WALL (69-5/16") · ← W 0" | E 69-5/16" →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      badgeSvg(ox + W * S / 2, oy - 1, "RUN A TOP: 12 pcs 2\"×6\" GLOSSY BULLNOSE @ 93-1/4\" AFF", "#0f766e", "#ffffff") +
      '<rect x="' + (ox + 19 * S).toFixed(1) + '" y="' + lgTopY.toFixed(1) + '" width="' + (11 * S).toFixed(1) + '" height="' + (19 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>' +
      '<text x="' + (ox + 24.5 * S).toFixed(1) + '" y="' + (lgTopY + 9.5 * S).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#075985">11"×19"</text>' +
      '<rect x="' + (ox + 37.5 * S).toFixed(1) + '" y="' + smTopY.toFixed(1) + '" width="' + (7.5 * S).toFixed(1) + '" height="' + (14 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.2"/>' +
      '<text x="' + (ox + 41.25 * S).toFixed(1) + '" y="' + (smTopY + 7 * S).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#075985">7.5×14</text>' +
      '<text x="' + (ox + W * S / 2).toFixed(1) + '" y="' + (lgTopY - 6).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#0369a1">Side-by-Side Framed Niches (~39"–58" &amp; ~44"–58" AFF · Aligned @ 58" Head)</text>' +
      '<rect x="' + ox + '" y="' + (oy + (H - 2.625) * S).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (2.625 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>' +
      badgeSvg(ox + W * S / 2, oy + H * S - 22, "STARTER: 2-5/8\" ON 1/8\" SHIMS OVER MARBLE DECK (RIMLESS K-1821)", "#b45309", "#ffffff") +
      '<line x1="' + (ox - 10) + '" y1="' + (oy + H * S).toFixed(1) + '" x2="' + (ox + W * S + 10).toFixed(1) + '" y2="' + (oy + H * S).toFixed(1) + '" stroke="#0f172a" stroke-width="3.2"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#334155">← West Window Corner (0")</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="800" fill="#334155">East Valve Corner (69-5/16") →</text>' +
    '</svg></div>';
  }

  function buildStep4EastValveSvg() {
    var S = 4.0, ox = 95, oy = 38, W = 50.0, H = 93.25;
    var svgW = Math.round(ox * 2 + W * S + 70), svgH = Math.round(oy + H * S + 44);
    function ey(aff) { return oy + (H - aff) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 4 1:1 East Valve Wet Wall Tile Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">EAST VALVE WET WALL (0"–35" STOP) · ← N 0" | S →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>' +
      '<rect x="' + ox + '" y="' + ey(93.25).toFixed(1) + '" width="' + (35 * S).toFixed(1) + '" height="' + (71.25 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + (ox + 32 * S).toFixed(1) + '" y="' + ey(22).toFixed(1) + '" width="' + (3 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>' +
      '<rect x="' + ox + '" y="' + ey(22).toFixed(1) + '" width="' + (32 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>' +
      '<text x="' + (ox + 16 * S).toFixed(1) + '" y="' + ey(10).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#334155">32" Tub End</text>' +
      '<rect x="' + ox + '" y="' + ey(93.25).toFixed(1) + '" width="' + (33 * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.6"/>' +
      '<rect x="' + (ox + 33 * S).toFixed(1) + '" y="' + ey(91.25).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (91.25 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      '<rect x="' + (ox + 33 * S).toFixed(1) + '" y="' + ey(93.25).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (2 * S).toFixed(1) + '" fill="#fde047" stroke="#ca8a04" stroke-width="2"/>' +
      '<circle cx="' + (ox + 16 * S).toFixed(1) + '" cy="' + ey(46).toFixed(1) + '" r="14" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>' +
      '<text x="' + (ox + 16 * S).toFixed(1) + '" y="' + (ey(46) + 3).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#92400e">Delta</text>' +
      '<circle cx="' + (ox + 16 * S).toFixed(1) + '" cy="' + ey(80).toFixed(1) + '" r="7" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>' +
      badgeSvg(ox + 17 * S, oy - 2, "RUN B: 6 pcs 2\"×6\" @ 93-1/4\" + C1 2\"×2\" CORNER", "#0f766e", "#ffffff") +
      badgeSvg(ox + 44 * S, ey(54), "RUN C: 16 pcs 2\"×6\" @ 35\"", "#0f172a", "#ffffff") +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#b91c1c">← North Corner = Tape 0"</text>' +
      '<text x="' + (ox + 35 * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f766e">35" Plumb Stop →</text>' +
    '</svg></div>';
  }

  function buildStep5WestWindowSvg() {
    var S = 4.0, ox = 95, oy = 38, W = 50.0, H = 93.25;
    var svgW = Math.round(ox * 2 + W * S + 70), svgH = Math.round(oy + H * S + 44);
    function wy(aff) { return oy + (H - aff) * S; }
    function wx(fromNorth) { return ox + (W - fromNorth) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 5 1:1 West Window Wet Wall Below 43 Inch Sill">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">WEST WINDOW WET WALL (BELOW 43" SILL ONLY) · ← S | N 0" →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>' +
      '<rect x="' + wx(33).toFixed(1) + '" y="' + wy(82).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (39 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="2" stroke-dasharray="5 3"/>' +
      '<text x="' + wx(19).toFixed(1) + '" y="' + wy(64).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#991b1b">Frosted Window + 1×6 Pine Casing</text>' +
      '<text x="' + wx(19).toFixed(1) + '" y="' + wy(54).toFixed(1) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">ZERO WALL TILE ABOVE 43" SILL</text>' +
      '<line x1="' + wx(36).toFixed(1) + '" y1="' + wy(43).toFixed(1) + '" x2="' + wx(0).toFixed(1) + '" y2="' + wy(43).toFixed(1) + '" stroke="#0f172a" stroke-width="3.2"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(43).toFixed(1) + '" width="' + (35 * S).toFixed(1) + '" height="' + (21 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(22).toFixed(1) + '" width="' + (3 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>' +
      '<rect x="' + wx(35).toFixed(1) + '" y="' + wy(43).toFixed(1) + '" width="' + (2 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.8"/>' +
      '<rect x="' + wx(32).toFixed(1) + '" y="' + wy(22).toFixed(1) + '" width="' + (32 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>' +
      '<text x="' + wx(16).toFixed(1) + '" y="' + wy(10).toFixed(1) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#334155">32" Tub End</text>' +
      badgeSvg(wx(17.5), wy(33), "3\"×6\" TILE STOPS AT 43\" SILL", "#0284c7", "#ffffff") +
      badgeSvg(wx(42), wy(25), "RUN D: 8 pcs 2\"×6\" @ 35\"", "#0f766e", "#ffffff") +
      badgeSvg(wx(25), wy(88), "WET WALL GROUT: #77 FROST + 100% SILICONE", "#0f172a", "#ffffff") +
      '<text x="' + wx(35).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="middle" font-size="9.5" font-weight="800" fill="#0f766e">← 35" Plumb Stop</text>' +
      '<text x="' + wx(0).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="800" fill="#b91c1c">North Corner = Tape 0" →</text>' +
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

  function renderSingleStep(st, idx, total) {
    var html = '<section class="u4h-card" data-pbp-card="' + idx + '" style="margin-bottom:14px;">' +
      '<div class="u4h-card-head"><div>' +
        '<div style="font-size:0.78rem;font-weight:800;text-transform:uppercase;letter-spacing:0.04em;color:#0f766e;margin-bottom:3px;">' + esc(t(st.badgeEn, st.badgeEs, st.badgeRu)) + '</div>' +
        '<h2 class="u4h-title">' + bi(st.titleEn, st.titleEs, st.titleRu) + '</h2>' +
      '</div></div>' +
      st.svgFn() +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:12px;border-left:4px solid #15803d;">' +
        '<div class="u4h-info-title">' + esc(t("Where to Stand & Hook Tape 0\"", "Dónde Pararte y Enganchar Cinta 0\"", "Где встать и откуда мерить 0\"")) + '</div>' +
        '<div style="margin:4px 0 0;">' + bi(st.whereEn, st.whereEs, st.whereRu) + '</div>' +
      '</div>' +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #0284c7;">' +
        '<div class="u4h-info-title">' + esc(t("Tile, Bullnose, Grout & Tools Needed Right Now", "Azulejo, Boleados, Boquilla y Herramienta para Este Paso", "Плитка, булноузы, затирка и инструмент")) + '</div>' +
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
      holdEl.innerHTML = '<strong>' + esc(t("Pre-Tile Gate:", "Filtro Pre-Azulejo:", "Перед укладкой:")) + '</strong> ' +
        esc(t("Confirm frosted window + solid 1×6 pine casing + RedGard waterproofing photo before setting wall tile · Zero metal trim anywhere · #93 Warm Gray floor / #77 Frost walls.",
              "Confirma ventana esmerilada + marco de pino 1×6 + foto de RedGard antes de azulejar muros · Cero perfiles metálicos · #93 Warm Gray piso / #77 Frost muros.",
              "Проверьте окно, сосновый наличник 1×6 и фото RedGard до укладки стен · Без металла · #93 пол / #77 стены."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_ES.pdf"
      : "../../documents/bathroom/2026-11-29_U4_Bathroom_Tile-Plan_RevR4_EN.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Tile Datum:", "Referencia:", "Отметки:")) + '</strong> ' + esc(t("22\" AFF tub rim -> 2-5/8\" starter -> 58\" niche tops -> 93-1/4\" AFF top bullnose · 35\" E/W stops", "Tina 22\" -> inicio 2-5/8\" -> nichos 58\" -> tope boleado 93-1/4\" · topes E/O a 35\"", "Борт ванны 22\" -> старт 2-5/8\" -> ниши 58\" -> верх 93-1/4\" AFF · края 35\"")) + '</span>' +
      '<button type="button" id="u4hRefreshBtn" class="u4h-btn" data-u4-refresh="1" title="?live_refresh=1" style="padding:4px 9px;font-size:0.78rem;">↻ Refresh</button><details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & Tile List ▾", "Opciones y Materiales ▾", "Опции и материалы ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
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
