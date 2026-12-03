/* ============================================================================
   Plan 2: Heating System — Furnace, Ducts & Sidewall Exhaust (R7 Dark-Mode Polish)
   Focused mechanical & airflow plan:
     View 1: Furnace & Room Duct Map (dark/light dot legend + plain-English draggable registers)
     View 2: 66" Flat-Roof Cavity, Horizontal Sidewall Exhaust & BayREN Rebate Gate (zero roof cuts)
   Zero Walkthrough Tab · Heating System Only · Zero Vibration-Pad Assumptions · EN / MX-ES / RU
   ============================================================================ */
(function () {
  "use strict";

  var STEPS = [
    { id: "ducts", en: "1. Furnace & Room Duct Map", es: "1. Mapa de Calefactor y Ductos", ru: "1. Карта печи и воздуховодов" },
    { id: "exhaust", en: "2. Flat Roof & Sidewall Exhaust", es: "2. Techo Plano y Salida Lateral", ru: "2. Плоская крыша и боковой выброс" }
  ];

  var SC = 0.86;
  var OX = 24;
  var OY = 38;
  function px(xIn) { return +(OX + xIn * SC).toFixed(1); }
  function py(yIn) { return +(OY + yIn * SC).toFixed(1); }

  var HATCH_DOOR4 = { x: 112, y: 74, w: 24, h: 36 };

  var DEFAULTS = {
    f1: { x: 174, y: 258 },
    r1: { x: 248, y: 114 },
    s1: { x: 168, y: 126 },
    s2: { x: 312, y: 212 },
    s3: { x: 406, y: 82 },
    jd1: { x: 352, y: 112 }
  };

  function cloneDefaults() {
    return {
      f1: { x: DEFAULTS.f1.x, y: DEFAULTS.f1.y },
      r1: { x: DEFAULTS.r1.x, y: DEFAULTS.r1.y },
      s1: { x: DEFAULTS.s1.x, y: DEFAULTS.s1.y },
      s2: { x: DEFAULTS.s2.x, y: DEFAULTS.s2.y },
      s3: { x: DEFAULTS.s3.x, y: DEFAULTS.s3.y },
      jd1: { x: DEFAULTS.jd1.x, y: DEFAULTS.jd1.y }
    };
  }

  var bootParams = new URLSearchParams(window.location.search || "");
  var bootNodes = cloneDefaults();
  var bFx = Number(bootParams.get("fx"));
  var bFy = Number(bootParams.get("fy"));
  if (isFinite(bFx) && bFx >= 160 && bFx <= 430) bootNodes.f1.x = Math.round(bFx);
  if (isFinite(bFy) && bFy >= 108 && bFy <= 274) bootNodes.f1.y = Math.round(bFy);

  function resolveStep(raw) {
    var s = String(raw || "").toLowerCase().trim();
    if (s === "2" || s === "exhaust" || s === "section" || s === "vent" || s === "roof" || s === "sidewall") return "exhaust";
    return "ducts";
  }

  var state = {
    step: resolveStep(bootParams.get("step")),
    nodes: bootNodes,
    dischargeDir: "right",
    ductMode: "trunk",
    ventMode: bootParams.get("vent") || "power_venter",
    exitWall: bootParams.get("ewall") || "south",
    southLotSetbackFt: "unknown",
    activePreset: (bootNodes.f1.x === 174 && bootNodes.f1.y === 258) ? "sw_dining" : "custom",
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

  function distIn(a, b) {
    return Math.hypot(a.x - b.x, a.y - b.y);
  }

  function pathLenIn(pts) {
    var total = 0;
    for (var i = 1; i < pts.length; i++) total += distIn(pts[i - 1], pts[i]);
    return total;
  }

  function segHitsRect(p1, p2, r) {
    var steps = 18;
    for (var i = 0; i <= steps; i++) {
      var t = i / steps;
      var xx = p1.x + (p2.x - p1.x) * t;
      var yy = p1.y + (p2.y - p1.y) * t;
      if (xx >= r.x - 4 && xx <= r.x + r.w + 4 && yy >= r.y - 4 && yy <= r.y + r.h + 4) return true;
    }
    return false;
  }

  function polyHitsRect(pts, r) {
    for (var i = 1; i < pts.length; i++) {
      if (segHitsRect(pts[i - 1], pts[i], r)) return true;
    }
    return false;
  }

  function smoothCornerPath(ptsIn, radiusIn) {
    if (!ptsIn || ptsIn.length < 2) return "";
    if (ptsIn.length === 2) {
      return "M " + px(ptsIn[0].x) + " " + py(ptsIn[0].y) + " L " + px(ptsIn[1].x) + " " + py(ptsIn[1].y);
    }
    var r = radiusIn || 14;
    var out = ["M " + px(ptsIn[0].x) + " " + py(ptsIn[0].y)];
    for (var i = 1; i < ptsIn.length - 1; i++) {
      var prev = ptsIn[i - 1], cur = ptsIn[i], next = ptsIn[i + 1];
      var d1 = distIn(prev, cur);
      var d2 = distIn(cur, next);
      var rr = Math.min(r, d1 * 0.45, d2 * 0.45);
      if (rr < 1.5) {
        out.push("L " + px(cur.x) + " " + py(cur.y));
        continue;
      }
      var p1 = { x: cur.x + ((prev.x - cur.x) / d1) * rr, y: cur.y + ((prev.y - cur.y) / d1) * rr };
      var p2 = { x: cur.x + ((next.x - cur.x) / d2) * rr, y: cur.y + ((next.y - cur.y) / d2) * rr };
      out.push("L " + px(p1.x) + " " + py(p1.y));
      out.push("Q " + px(cur.x) + " " + py(cur.y) + " " + px(p2.x) + " " + py(p2.y));
    }
    var last = ptsIn[ptsIn.length - 1];
    out.push("L " + px(last.x) + " " + py(last.y));
    return out.join(" ");
  }

  function computeWalkwayRef(f1) {
    var hatchEastX = HATCH_DOOR4.x + HATCH_DOOR4.w / 2;
    var hatchMidY = HATCH_DOOR4.y;
    var platCenterY = f1.y - 29.5;
    var hallSpineY = 108;
    var platEdgeY = platCenterY <= hallSpineY ? Math.min(f1.y - 14.5, platCenterY + 15) : platCenterY - 15;
    var pts;
    if (f1.x >= 162 && f1.x <= 192 && platEdgeY >= hatchMidY) {
      pts = [{ x: hatchEastX, y: hatchMidY }, { x: f1.x, y: hatchMidY }, { x: f1.x, y: platEdgeY }];
    } else {
      pts = [
        { x: hatchEastX, y: hatchMidY },
        { x: 170, y: hatchMidY },
        { x: 170, y: hallSpineY },
        { x: f1.x, y: hallSpineY },
        { x: f1.x, y: platEdgeY }
      ];
    }
    var walkIn = 0;
    for (var i = 1; i < pts.length; i++) {
      walkIn += Math.abs(pts[i].x - pts[i - 1].x) + Math.abs(pts[i].y - pts[i - 1].y);
    }
    return {
      pts: pts,
      d: pts.map(function (pt, idx) { return (idx === 0 ? "M " : " L ") + px(pt.x) + " " + py(pt.y); }).join(""),
      walkFt: +(walkIn / 12).toFixed(1),
      walkPass: +(walkIn / 12).toFixed(1) <= 20.0
    };
  }

  function computeSidewallFlue(f1) {
    var effectiveWall = (state.exitWall === "south" && state.southLotSetbackFt === "lt4") ? "west" : state.exitWall;
    var pts;
    if (effectiveWall === "west") {
      if (f1.y >= 236) {
        pts = [{ x: f1.x, y: f1.y + 8 }, { x: 147, y: Math.max(246, Math.min(288, f1.y + 8)) }];
      } else {
        var safeY = Math.min(132, Math.max(114, f1.y));
        pts = [{ x: f1.x, y: f1.y }, { x: f1.x, y: safeY }, { x: 31.5, y: safeY }];
      }
    } else {
      pts = [{ x: f1.x, y: f1.y + 14.5 }, { x: f1.x, y: 297.75 }];
    }
    var runFt = +(Math.max(12, pathLenIn(pts)) / 12).toFixed(1);
    return {
      effectiveWall: effectiveWall,
      pts: pts,
      dStr: pts.map(function (pt, idx) { return (idx === 0 ? "M " : " L ") + px(pt.x) + " " + py(pt.y); }).join(""),
      termPt: pts[pts.length - 1],
      runFt: runFt,
      gravityIllegal: state.ventMode === "gravity_unassisted"
    };
  }

  function computeDucts() {
    var n = state.nodes;
    var f1 = n.f1;
    var dir = state.dischargeDir === "right" ? 1 : -1;
    var cabHalfW = 16.625;
    var plenumLen = 24;
    var supFlange = { x: f1.x + dir * cabHalfW, y: f1.y };
    var supEnd = { x: f1.x + dir * (cabHalfW + plenumLen), y: f1.y };
    var retFlange = { x: f1.x - dir * cabHalfW, y: f1.y };
    var retEnd = { x: f1.x - dir * (cabHalfW + 12), y: f1.y };

    var vents = [
      { id: "s1", name: "Kitchen", pt: n.s1 },
      { id: "s2", name: "Living", pt: n.s2 },
      { id: "s3", name: "Bedroom", pt: n.s3 }
    ];

    var trunkSegs = [];
    var branches = [];

    if (state.ductMode === "radial") {
      var extEnd = { x: f1.x + dir * (cabHalfW + 34), y: f1.y };
      trunkSegs.push({ pts: [supFlange, extEnd], d: smoothCornerPath([supFlange, extEnd], 8), strokeW: 8.5 });
      vents.forEach(function (v, idx) {
        var collarX = f1.x + dir * (cabHalfW + 12 + idx * 9);
        var dySign = v.pt.y < f1.y ? -1 : 1;
        var collarPt = { x: collarX, y: f1.y + dySign * 5 };
        var wyeExit = { x: collarPt.x + dir * 14, y: collarPt.y + dySign * 14 };
        var midPt = {
          x: (wyeExit.x + v.pt.x) / 2,
          y: Math.abs(v.pt.y - wyeExit.y) > 45 ? (wyeExit.y + v.pt.y) / 2 : wyeExit.y
        };
        var pts = [collarPt, wyeExit, midPt, v.pt];
        var dStr = "M " + px(collarPt.x) + " " + py(collarPt.y) +
                   " L " + px(wyeExit.x) + " " + py(wyeExit.y) +
                   " Q " + px(midPt.x) + " " + py(midPt.y) + " " + px(v.pt.x) + " " + py(v.pt.y);
        branches.push({ id: v.id, name: v.name, d: dStr, pts: pts, ft: +(pathLenIn(pts) / 12).toFixed(1), takeoff: collarPt });
      });
    } else {
      var forward = [];
      var behind = [];
      vents.forEach(function (v) {
        if ((v.pt.x - supEnd.x) * dir < -22) behind.push(v);
        else forward.push(v);
      });
      if (forward.length === 0) { forward = behind.slice(); behind = []; }
      var avgY = forward.reduce(function (acc, v) { return acc + v.pt.y; }, 0) / forward.length;
      var trunkY = Math.max(96, Math.min(252, Math.round(avgY)));
      if (Math.abs(trunkY - f1.y) < 18) trunkY = f1.y;

      forward.sort(function (a, b) { return ((a.pt.x - supEnd.x) * dir) - ((b.pt.x - supEnd.x) * dir); });

      var elbowX = supEnd.x + dir * (((forward[0].pt.x - supEnd.x) * dir < 0) ? 10 : 16);
      var takeoffs = forward.map(function (v) {
        var dy1 = v.pt.y - trunkY;
        var lead = Math.min(28, Math.max(10, Math.abs(dy1) * 0.42));
        return { tkPt: { x: v.pt.x - dir * lead, y: trunkY }, vent: v };
      });
      takeoffs.sort(function (a, b) { return ((a.tkPt.x - elbowX) * dir) - ((b.tkPt.x - elbowX) * dir); });

      var prePts = [supFlange, supEnd];
      if (Math.abs(trunkY - f1.y) > 4) {
        prePts.push({ x: elbowX, y: f1.y });
        prePts.push({ x: elbowX, y: trunkY });
      }
      var firstTk = takeoffs[0].tkPt;
      if (distIn(prePts[prePts.length - 1], firstTk) > 3) prePts.push(firstTk);
      trunkSegs.push({ pts: prePts, d: smoothCornerPath(prePts, 14), strokeW: 7.4 });

      var curPt = firstTk;
      for (var ti = 0; ti < takeoffs.length; ti++) {
        var tk = takeoffs[ti];
        if (ti > 0) {
          trunkSegs.push({ pts: [curPt, tk.tkPt], d: smoothCornerPath([curPt, tk.tkPt], 10), strokeW: takeoffs.length - ti >= 2 ? 5.6 : 4.0 });
          curPt = tk.tkPt;
        }
        var sv = tk.vent;
        var dySign2 = sv.pt.y >= tk.tkPt.y ? 1 : -1;
        var wyeStub = {
          x: tk.tkPt.x + dir * Math.min(16, Math.abs(sv.pt.x - tk.tkPt.x) * 0.45 + 6),
          y: tk.tkPt.y + dySign2 * Math.min(16, Math.abs(sv.pt.y - tk.tkPt.y) * 0.45 + 4)
        };
        var dStr2 = "M " + px(tk.tkPt.x) + " " + py(tk.tkPt.y) + " Q " + px(wyeStub.x) + " " + py(wyeStub.y) + " " + px(sv.pt.x) + " " + py(sv.pt.y);
        var runIn2 = pathLenIn(prePts) + distIn(firstTk, tk.tkPt) + distIn(tk.tkPt, wyeStub) + distIn(wyeStub, sv.pt);
        branches.push({ id: sv.id, name: sv.name, d: dStr2, pts: [tk.tkPt, wyeStub, sv.pt], ft: +(runIn2 / 12).toFixed(1), takeoff: tk.tkPt });
      }

      behind.forEach(function (bv) {
        var sideSign = bv.pt.y <= f1.y ? -1 : 1;
        var sideTk = { x: f1.x + dir * (cabHalfW + 14), y: f1.y + sideSign * 7 };
        var sweepY = sideSign < 0 ? Math.min(f1.y - 42, (f1.y + bv.pt.y) / 2) : Math.max(f1.y + 24, (f1.y + bv.pt.y) / 2);
        var bPts = [sideTk, { x: sideTk.x + dir * 10, y: sideTk.y + sideSign * 14 }, { x: bv.pt.x, y: sweepY }, bv.pt];
        branches.push({ id: bv.id, name: bv.name, d: smoothCornerPath(bPts, 16), pts: bPts, ft: +((14 + pathLenIn(bPts)) / 12).toFixed(1), takeoff: sideTk });
      });
    }

    var retClearX = Math.max(152, retEnd.x - dir * 8);
    var retMidY = Math.abs(n.r1.y - retEnd.y) > 25 ? Math.min(184, (n.r1.y + retEnd.y) / 2) : retEnd.y;
    var retPts = [retFlange, retEnd, { x: retClearX, y: retEnd.y }, { x: retClearX, y: retMidY }, { x: n.r1.x, y: retMidY }, n.r1];
    if ((n.r1.x - retEnd.x) * (-dir) > 12 && retEnd.x >= 152) {
      retPts = [retFlange, retEnd, { x: n.r1.x, y: retEnd.y }, n.r1];
    }
    var ra1D = smoothCornerPath(retPts, 16);
    var ra1Ft = +(pathLenIn(retPts) / 12).toFixed(1);

    var flue = computeSidewallFlue(f1);
    var walk = computeWalkwayRef(f1);
    var shortCircuitPairs = [];
    vents.forEach(function (v) {
      if (distIn(v.pt, n.r1) < 48) shortCircuitPairs.push({ a: v.pt, b: n.r1 });
      if (distIn(v.pt, n.jd1) < 42) shortCircuitPairs.push({ a: v.pt, b: n.jd1 });
    });

    var hatchRect = { x: HATCH_DOOR4.x - HATCH_DOOR4.w / 2, y: HATCH_DOOR4.y - HATCH_DOOR4.h / 2, w: HATCH_DOOR4.w, h: HATCH_DOOR4.h };
    var hatchBlocked = (Math.abs(f1.x - HATCH_DOOR4.x) < 34 && Math.abs(f1.y - HATCH_DOOR4.y) < 34) ||
      trunkSegs.some(function (ts) { return polyHitsRect(ts.pts, hatchRect); }) ||
      branches.some(function (b) { return polyHitsRect(b.pts, hatchRect); }) ||
      polyHitsRect(retPts, hatchRect);

    var byId = {};
    branches.forEach(function (b) { byId[b.id] = b; });

    return {
      dir: dir,
      trunkSegs: trunkSegs,
      branches: branches,
      byId: byId,
      ra1D: ra1D,
      ra1Ft: ra1Ft,
      flue: flue,
      walk: walk,
      shortCircuitPairs: shortCircuitPairs,
      hatchBlocked: hatchBlocked,
      sa1Ft: byId.s1 ? byId.s1.ft : 0,
      sa2Ft: byId.s2 ? byId.s2.ft : 0,
      sa3Ft: byId.s3 ? byId.s3.ft : 0
    };
  }

  function syncBlueprintAndUrl() {
    try {
      var inpFx = document.getElementById("inp-furnace-x");
      var inpFy = document.getElementById("inp-furnace-y");
      if (inpFx) { inpFx.value = String(Math.round(state.nodes.f1.x)); inpFx.dispatchEvent(new Event("change", { bubbles: true })); }
      if (inpFy) { inpFy.value = String(Math.round(state.nodes.f1.y)); inpFy.dispatchEvent(new Event("change", { bubbles: true })); }
      var selRoute = document.getElementById("sel-roof-route");
      if (selRoute) {
        selRoute.value = state.ventMode === "gravity_unassisted"
          ? "gravity_unassisted_blocked"
          : (state.ventMode === "cat4_pvc"
            ? "cat4_pvc_sidewall"
            : (state.exitWall === "west" ? "sidewall_power_venter_west" : "sidewall_power_venter_south"));
        selRoute.dispatchEvent(new Event("change", { bubbles: true }));
      }
    } catch (_) {}
    try {
      var next = new URLSearchParams(window.location.search || "");
      next.set("step", state.step);
      next.set("fx", String(Math.round(state.nodes.f1.x)));
      next.set("fy", String(Math.round(state.nodes.f1.y)));
      next.set("vent", state.ventMode);
      next.set("ewall", state.exitWall);
      window.history.replaceState(null, "", "?" + next.toString() + (window.location.hash || ""));
    } catch (_) {}
  }

  function computeStatus(m) {
    if (!m.walk.walkPass) {
      return {
        cls: "is-fail",
        txt: L(
          "✗ Furnace is more than 20 ft from the Door 4 hatch (" + m.walk.walkFt + " ft) — move it closer toward Southwest Dining.",
          "✗ El calefactor queda a más de 20 pies de la escotilla (" + m.walk.walkFt + " pies) — acércalo hacia Comedor Suroeste.",
          "✗ Печь расположена дальше 20 футов от люка двери 4 (" + m.walk.walkFt + " фут.) — сдвиньте её ближе к юго-западу столовой."
        )
      };
    }
    if (m.hatchBlocked) {
      return {
        cls: "is-fail",
        txt: L(
          '✗ A duct or furnace blocks the 24" × 36" attic hatch — drag it clear of the opening.',
          '✗ Un ducto o equipo cruza la escotilla de 24"×36" — muévelo fuera del acceso.',
          '✗ Воздуховод или печь перекрывает чердачный люк 24"×36" — отодвиньте трассу от проёма.'
        )
      };
    }
    if (m.flue.gravityIllegal) {
      return {
        cls: "is-fail",
        txt: L(
          "✗ Unassisted horizontal gravity exhaust is not permitted — select Listed Power Venter (Option A) or 95%+ Sealed PVC (Option B).",
          "✗ Salida horizontal por gravedad sin extractor no permitida — elige Extractor Lateral (Opción A) o PVC 95%+ (Opción B).",
          "✗ Горизонтальный самотёчный дымоход без дымососа запрещён — выберите боковой дымосос (Вариант А) или герметичный ПВХ 95%+ (Вариант Б)."
        )
      };
    }
    if (m.shortCircuitPairs.length > 0) {
      return {
        cls: "is-warn",
        txt: L(
          "⚠ Warm supply register is within 4 ft of the Hall Return or Bedroom Transfer — drag them slightly apart.",
          "⚠ Rejilla de aire caliente a menos de 4 pies del retorno o transferencia — sepáralas para no recircular aire.",
          "⚠ Приточная решётка ближе 4 футов от обратки коридора или перетока спальни — разведите их во избежание закольцовки воздуха."
        )
      };
    }
    var wallTxt = m.flue.effectiveWall === "west"
      ? L("West rear-yard wall (≥ 4 ft clear)", "muro Oeste al patio trasero (≥ 4 pies libres)", "западную стену во двор (≥ 4 фут. отступа)")
      : L("South exterior wall (verify ≥ 4 ft to property line)", "muro Sur exterior (verificar ≥ 4 pies a colindancia)", "южную наружную стену (сверить ≥ 4 фут. до границы участка)");
    return {
      cls: "is-pass",
      txt: L(
        "✓ Clean layout: 3 supply runs (" + m.sa1Ft + "' / " + m.sa2Ft + "' / " + m.sa3Ft + "') · Hall Return " + m.ra1Ft + "' · Horizontal exhaust out " + wallTxt + " (zero roof cuts).",
        "✓ Trazado limpio: 3 inyecciones balanceadas (" + m.sa1Ft + "' / " + m.sa2Ft + "' / " + m.sa3Ft + "') · Retorno central " + m.ra1Ft + "' · Salida lateral por " + wallTxt + " (cero cortes en techo).",
        "✓ Чистая трассировка: 3 приточные ветки (" + m.sa1Ft + "' / " + m.sa2Ft + "' / " + m.sa3Ft + "') · Обратка коридора " + m.ra1Ft + "' · Боковой выброс через " + wallTxt + " (ноль проходок кровли)."
      )
    };
  }

  function buildDynamicDuctsSvg(m) {
    var parts = [];
    m.trunkSegs.forEach(function (ts) {
      parts.push('<path d="' + ts.d + '" fill="none" stroke="#1f5f7a" stroke-width="' + ts.strokeW + '" stroke-linecap="round" stroke-linejoin="round" opacity="0.26"/>');
      parts.push('<path d="' + ts.d + '" fill="none" stroke="#1f5f7a" stroke-width="' + Math.max(2.3, +(ts.strokeW * 0.44).toFixed(1)) + '" stroke-linecap="round" stroke-linejoin="round"/>');
    });
    m.branches.forEach(function (b) {
      var bCol = b.ft > 25 ? "#9a5b06" : "#1f5f7a";
      parts.push('<path d="' + b.d + '" fill="none" stroke="' + bCol + '" stroke-width="2.4" stroke-linecap="round"/>');
      parts.push('<circle cx="' + px(b.takeoff.x) + '" cy="' + py(b.takeoff.y) + '" r="2.7" fill="#ffffff" stroke="' + bCol + '" stroke-width="1.3"/>');
    });
    parts.push('<path d="' + m.ra1D + '" fill="none" stroke="#0f766e" stroke-width="5.6" stroke-linecap="round" stroke-linejoin="round" opacity="0.18"/>');
    parts.push('<path d="' + m.ra1D + '" fill="none" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="5 3" stroke-linecap="round" stroke-linejoin="round"/>');

    var flCol = m.flue.gravityIllegal ? "#a8281c" : (state.ventMode === "cat4_pvc" ? "#1f5f7a" : "#b45309");
    parts.push('<path d="' + m.flue.dStr + '" fill="none" stroke="' + flCol + '" stroke-width="3.2" stroke-dasharray="4 2"/>');
    var tx = px(m.flue.termPt.x), ty = py(m.flue.termPt.y);
    var exhaustLbl = m.flue.gravityIllegal
      ? L("Blocked", "No válido", "Запрещено")
      : L("Wall Exhaust", "Salida Muro", "Выброс в стену");
    parts.push('<rect x="' + (tx - 26).toFixed(1) + '" y="' + (ty - 7.5).toFixed(1) + '" width="52" height="15" rx="3.5" fill="' + (m.flue.gravityIllegal ? "#f9e6e4" : "#fef3c7") + '" stroke="' + flCol + '" stroke-width="1.4"/>');
    parts.push('<text x="' + tx + '" y="' + (ty + 2.4).toFixed(1) + '" text-anchor="middle" font-size="5.4" font-weight="800" fill="' + flCol + '">' + esc(exhaustLbl) + "</text>");

    m.shortCircuitPairs.forEach(function (sc) {
      parts.push('<line x1="' + px(sc.a.x) + '" y1="' + py(sc.a.y) + '" x2="' + px(sc.b.x) + '" y2="' + py(sc.b.y) + '" stroke="#a8281c" stroke-width="1.9" stroke-dasharray="2 2"/>');
    });
    return parts.join("");
  }

  function renderColorLegendHtml() {
    var items = [
      { col: "#1d2326", lbl: L("Furnace (45k BTU)", "Calefactor (45k BTU)", "Печь (45k BTU)") },
      { col: "#1f5f7a", lbl: L("Warm Air Supply (3 rooms)", "Aire Caliente (3 cuartos)", "Тёплый приток (3 комнаты)") },
      { col: "#0f766e", lbl: L("Hall Return Air", "Retorno en Pasillo", "Обратка в коридоре") },
      { col: "#6d28d9", lbl: L("Bedroom Air Transfer", "Paso Aire Recámara", "Переточная решётка спальни") },
      { col: "#d97706", lbl: L("Sidewall Exhaust", "Salida Lateral en Muro", "Боковой выброс в стену") }
    ];
    return '<div class="u4h-legend-row">' +
      items.map(function (it) {
        return '<span class="u4h-legend-chip"><span class="u4h-legend-dot" style="background:' + it.col + '"></span>' + esc(it.lbl) + "</span>";
      }).join("") +
    "</div>";
  }

  function renderHvacEquipDrawer() {
    var rows = [
      L(
        "NEXT supplies & installs: horizontal attic gas furnace, wall thermostat, plenums & insulated ducts (3 room supplies, 1 hall return, 1 bedroom transfer).",
        "NEXT suministra e instala: calefactor horizontal en ático, termostato de pared, plenos y ductos aislados (3 inyecciones, 1 retorno central, 1 transferencia).",
        "Подрядчик NEXT поставляет и монтирует: горизонтальную чердачную печь, настенный термостат, пленумы и утеплённые воздуховоды (3 притока, 1 обратка в коридоре, 1 переток спальни)."
      ),
      L(
        "NEXT supplies & installs: horizontal sidewall exhaust out exterior wall (zero flat-roof cuts) + locked 80A (#4 AWG Cu in 1\" EMT) exterior feeder to Unit 4 Dining Subpanel.",
        "NEXT suministra e instala: salida lateral horizontal por muro exterior (cero cortes en el techo plano) + alimentador exterior 80A (#4 AWG Cu en EMT 1\") hacia el Subpanel Comedor.",
        "Подрядчик NEXT поставляет и монтирует: горизонтальный боковой дымоотвод через наружную стену (ноль проходок плоской кровли) + линию питания 80A (#4 AWG Cu в трубе 1\") к щиту столовой."
      ),
      L(
        'Our crew builds: 24" × 36" clear hatch outside Front Door 4, 15.8 ft continuous 24" wood walkway & level 30" × 30" service platform.',
        'Nuestra cuadrilla construye: escotilla de 24" × 36" libres afuera de Puerta 4, pasillo continuo de 24" (15.8 pies) y plataforma nivelada de 30" × 30".',
        'Наша бригада собирает: чистовой люк 24" × 36" снаружи у двери 4, сплошные деревянные мостки 24" (15.8 фут.) и ровную сервисную площадку 30" × 30".'
      ),
      L(
        "Our crew installs: line-side 120V GFCI outlet within 25 ft + permanent switched enclosed LED light near hatch.",
        "Nuestra cuadrilla instala: contacto GFCI 120V a ≤ 25 pies + lámpara LED cerrada permanente con apagador junto a la escotilla.",
        "Наша бригада монтирует: сервисную розетку GFCI 120В не далее 25 футов + стационарный закрытый LED-светильник с выключателем у люка."
      )
    ];
    return '<details class="u4h-equip-wrap">' +
      '<summary class="u4h-equip-btn"><span>' + L("Equipment & Supplies (NEXT vs. Crew)", "Equipo y suministros (NEXT vs. Cuadrilla)", "Оборудование и материалы (Подрядчик NEXT и наша бригада)") + '</span><span>▾</span></summary>' +
      '<div class="u4h-equip-body"><ul class="u4h-info-list">' +
        rows.map(function (r) { return "<li>" + esc(r) + "</li>"; }).join("") +
      "</ul></div>" +
    "</details>";
  }

  function svgPillSummary(m) {
    return L(
      "Supply runs: Kitchen " + m.sa1Ft + "' · Living " + m.sa2Ft + "' · Bedroom " + m.sa3Ft + "' | Return: " + m.ra1Ft + "' | Sidewall exhaust: " + m.flue.runFt + "'",
      "Inyecciones: Cocina " + m.sa1Ft + "' · Sala " + m.sa2Ft + "' · Recámara " + m.sa3Ft + "' | Retorno: " + m.ra1Ft + "' | Salida lateral: " + m.flue.runFt + "'",
      "Приток: Кухня " + m.sa1Ft + "' · Гостиная " + m.sa2Ft + "' · Спальня " + m.sa3Ft + "' | Обратка: " + m.ra1Ft + "' | Боковой выброс: " + m.flue.runFt + "'"
    );
  }

  function renderDuctMapSvg(m) {
    var n = state.nodes;
    var f1x = px(n.f1.x), f1y = py(n.f1.y);
    var r1x = px(n.r1.x), r1y = py(n.r1.y);
    var s1x = px(n.s1.x), s1y = py(n.s1.y);
    var s2x = px(n.s2.x), s2y = py(n.s2.y);
    var s3x = px(n.s3.x), s3y = py(n.s3.y);
    var jdx = px(n.jd1.x), jdy = py(n.jd1.y);
    var dir = m.dir;

    var fW = +(33.25 * SC).toFixed(1);
    var fH = +(29 * SC).toFixed(1);
    var pS = +(30 * SC).toFixed(1);
    var supPlenW = +(24 * SC).toFixed(1);
    var retPlenW = +(12 * SC).toFixed(1);
    var supBoxX = dir > 0 ? (f1x + fW / 2) : (f1x - fW / 2 - supPlenW);
    var retBoxX = dir > 0 ? (f1x - fW / 2 - retPlenW) : (f1x + fW / 2);

    return '<svg id="hvacDuctMapSvg" viewBox="0 0 500 332" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(L("Interactive map of furnace, room supply and return ducts, and sidewall exhaust", "Mapa interactivo de calefactor, ductos por cuarto y salida lateral", "Интерактивная карта печи, комнатных воздуховодов и бокового выброса")) + '" style="touch-action:none">' +
      '<text x="14" y="17" font-size="8.0" font-weight="800" fill="#1f5f7a">' +
        L(
          "HEATING & DUCTWORK MAP · DRAG FURNACE OR ROOM REGISTERS TO TEST ROUTING",
          "MAPA DE CALEFACCIÓN Y DUCTOS · ARRASTRA EL CALEFACTOR O LAS REJILLAS POR CUARTO",
          "СХЕМА ОТОПЛЕНИЯ И ВОЗДУХОВОДОВ · ПЕРЕТАЩИТЕ ПЕЧЬ ИЛИ РЕШЁТКИ ДЛЯ ПРОВЕРКИ ТРАСС"
        ) + "</text>" +
      '<g transform="translate(476,21)">' +
        '<circle r="14" fill="#f4f5f3" stroke="#98a4a8" stroke-width="1"/>' +
        '<polygon points="0,-10 -3,-3.5 3,-3.5" fill="#a8281c"/>' +
        '<text x="0" y="-11" text-anchor="middle" font-size="6.2" font-weight="800" fill="#a8281c">' + L("N", "N", "С") + '</text>' +
        '<text x="0" y="11.8" text-anchor="middle" font-size="5.4" font-weight="700" fill="#5d686d">' + L("S", "S", "Ю") + '</text>' +
        '<text x="9.8" y="2" text-anchor="middle" font-size="5.4" font-weight="700" fill="#5d686d">' + L("E", "E", "В") + '</text>' +
        '<text x="-9.8" y="2" text-anchor="middle" font-size="5.4" font-weight="700" fill="#5d686d">' + L("W", "O", "З") + "</text>" +
      "</g>" +

      '<path d="M ' + px(31.5) + " " + py(108) + " L " + px(147) + " " + py(108) + " L " + px(147) + " " + py(234) + " L " + px(0) + " " + py(234) + " L " + px(0) + " " + py(174) + " L " + px(31.5) + " " + py(174) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(88) + '" y="' + py(174) + '" text-anchor="middle" font-size="8.2" font-weight="700" fill="#5d686d">' + L("Kitchen", "Cocina", "Кухня") + "</text>" +
      '<text x="' + px(70) + '" y="' + py(254) + '" text-anchor="middle" font-size="5.8" font-weight="700" fill="#2f6b3f">' + L("← West Rear Yard", "← Patio Oeste", "← Западный двор") + "</text>" +

      '<path d="M ' + px(147) + " " + py(58) + " L " + px(207) + " " + py(58) + " L " + px(207) + " " + py(88) + " L " + px(352) + " " + py(88) + " L " + px(352) + " " + py(142) + " L " + px(147) + " " + py(142) + ' Z" fill="#f4f5f3" stroke="#8a969b" stroke-width="1.2"/>' +
      '<text x="' + px(214) + '" y="' + py(137) + '" text-anchor="middle" font-size="7.0" font-weight="700" fill="#5d686d">' + L("Hallway", "Pasillo", "Коридор") + "</text>" +

      '<rect x="' + px(207) + '" y="' + py(0) + '" width="' + +(72.1 * SC).toFixed(1) + '" height="' + +(82.125 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(243) + '" y="' + py(42) + '" text-anchor="middle" font-size="7.2" font-weight="700" fill="#5d686d">' + L("Bathroom", "Baño", "Ванная") + "</text>" +

      '<rect x="' + px(279.1) + '" y="' + py(5.4) + '" width="' + +(36.3 * SC).toFixed(1) + '" height="' + +(82.6 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(297.2) + '" y="' + py(46) + '" text-anchor="middle" font-size="6.0" font-weight="700" fill="#5d686d">' + L("Laundry", "Lav.", "Прач.") + "</text>" +

      '<rect x="' + px(315.4) + '" y="' + py(5.4) + '" width="' + +(36.6 * SC).toFixed(1) + '" height="' + +(82.6 * SC).toFixed(1) + '" rx="2" fill="#fdf6e7" stroke="#9a5b06" stroke-width="1.2" stroke-dasharray="3 2"/>' +
      '<text x="' + px(333.7) + '" y="' + py(47) + '" text-anchor="middle" font-size="5.6" font-weight="800" fill="#9a5b06">' + L("Closet", "Clóset", "Шкаф") + "</text>" +
      '<path d="M ' + px(352) + " " + py(0) + " L " + px(437.5) + " " + py(0) + " L " + px(474) + " " + py(34) + " L " + px(474) + " " + py(96) + " L " + px(437.5) + " " + py(136) + " L " + px(352) + " " + py(136) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(410) + '" y="' + py(52) + '" text-anchor="middle" font-size="8.2" font-weight="700" fill="#5d686d">' + L("Bedroom", "Recámara", "Спальня") + "</text>" +

      '<rect x="' + px(147) + '" y="' + py(142) + '" width="' + +(146.7 * SC).toFixed(1) + '" height="' + +(155.75 * SC).toFixed(1) + '" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(242) + '" y="' + py(166) + '" text-anchor="middle" font-size="8.0" font-weight="700" fill="#5d686d">' + L("Dining", "Comedor", "Столовая") + "</text>" +

      '<path d="M ' + px(293.7) + " " + py(142) + " L " + px(473.5) + " " + py(142) + " L " + px(508) + " " + py(178) + " L " + px(508) + " " + py(258) + " L " + px(473.5) + " " + py(297.75) + " L " + px(293.7) + " " + py(297.75) + ' Z" fill="#fbfcfb" stroke="#8a969b" stroke-width="1.3"/>' +
      '<text x="' + px(400) + '" y="' + py(222) + '" text-anchor="middle" font-size="8.2" font-weight="700" fill="#5d686d">' + L("Living Room", "Sala", "Гостиная") + "</text>" +

      '<rect x="' + (px(147) + 2) + '" y="' + (py(213.75) - 6.5).toFixed(1) + '" width="44" height="13" rx="2" fill="#ecedea" stroke="#1f5f7a" stroke-width="1.1"/>' +
      '<text x="' + (px(147) + 24) + '" y="' + (py(213.75) + 2.3).toFixed(1) + '" text-anchor="middle" font-size="5.1" font-weight="800" fill="#1f5f7a">' + L("Subpanel 80A", "Subpanel 80A", "Щит 80A") + "</text>" +

      '<path id="hvacWalkRef" d="' + m.walk.d + '" fill="none" stroke="#cbd5e1" stroke-width="' + +(24 * SC).toFixed(1) + '" stroke-linejoin="round" opacity="0.32"/>' +
      '<rect id="hvacHatchRef" x="' + px(HATCH_DOOR4.x - HATCH_DOOR4.w / 2) + '" y="' + py(HATCH_DOOR4.y - HATCH_DOOR4.h / 2) + '" width="' + +(HATCH_DOOR4.w * SC).toFixed(1) + '" height="' + +(HATCH_DOOR4.h * SC).toFixed(1) + '" rx="2" fill="' + (m.hatchBlocked ? "#f9e6e4" : "#f8fafc") + '" stroke="' + (m.hatchBlocked ? "#a8281c" : "#94a3b8") + '" stroke-width="1.4" stroke-dasharray="3 2"/>' +
      '<text x="' + (px(HATCH_DOOR4.x - HATCH_DOOR4.w / 2) - 4).toFixed(1) + '" y="' + (py(HATCH_DOOR4.y) + 2) + '" text-anchor="end" font-size="5.6" font-weight="700" fill="#64748b">' + L("Hatch", "Escotilla", "Люк") + "</text>" +

      '<g id="hvacDynamicDuctsLayer">' + buildDynamicDuctsSvg(m) + "</g>" +

      '<g class="u4-drag-move" data-node="s1" tabindex="0" role="application" aria-label="' + esc(L("Drag Kitchen Warm Supply", "Arrastrar inyección cocina", "Перетащить приточную решётку кухни")) + '" transform="translate(0, 0)">' +
        '<rect class="u4-drag-grip" x="' + (s1x - 34) + '" y="' + (s1y - 8.5) + '" width="68" height="17" rx="4.5" fill="#1f5f7a" stroke="#ffffff" stroke-width="1.2"/>' +
        '<text x="' + s1x + '" y="' + (s1y + 2.5) + '" text-anchor="middle" font-size="5.8" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Kitchen Supply", "Iny. Cocina", "Приток кухня") + "</text>" +
      "</g>" +
      '<g class="u4-drag-move" data-node="s2" tabindex="0" role="application" aria-label="' + esc(L("Drag Living Room Warm Supply", "Arrastrar inyección sala", "Перетащить приточную решётку гостиной")) + '" transform="translate(0, 0)">' +
        '<rect class="u4-drag-grip" x="' + (s2x - 36) + '" y="' + (s2y - 8.5) + '" width="72" height="17" rx="4.5" fill="#1f5f7a" stroke="#ffffff" stroke-width="1.2"/>' +
        '<text x="' + s2x + '" y="' + (s2y + 2.5) + '" text-anchor="middle" font-size="5.8" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Living Supply", "Iny. Sala", "Приток гостиная") + "</text>" +
      "</g>" +
      '<g class="u4-drag-move" data-node="s3" tabindex="0" role="application" aria-label="' + esc(L("Drag Bedroom Warm Supply", "Arrastrar inyección recámara", "Перетащить приточную решётку спальни")) + '" transform="translate(0, 0)">' +
        '<rect class="u4-drag-grip" x="' + (s3x - 36) + '" y="' + (s3y - 8.5) + '" width="72" height="17" rx="4.5" fill="#1f5f7a" stroke="#ffffff" stroke-width="1.2"/>' +
        '<text x="' + s3x + '" y="' + (s3y + 2.5) + '" text-anchor="middle" font-size="5.8" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Bedroom Supply", "Iny. Recámara", "Приток спальня") + "</text>" +
      "</g>" +

      '<g class="u4-drag-move" data-node="r1" tabindex="0" role="application" aria-label="' + esc(L("Drag Central Hall Return", "Arrastrar retorno pasillo", "Перетащить обратку в коридоре")) + '" transform="translate(0, 0)">' +
        '<rect class="u4-drag-grip" x="' + (r1x - 34) + '" y="' + (r1y - 8.5) + '" width="68" height="17" rx="4.5" fill="#0f766e" stroke="#ffffff" stroke-width="1.2"/>' +
        '<text x="' + r1x + '" y="' + (r1y + 2.5) + '" text-anchor="middle" font-size="5.8" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Hall Return", "Retorno Pasillo", "Обратка коридор") + "</text>" +
      "</g>" +

      '<g class="u4-drag-move" data-node="jd1" tabindex="0" role="application" aria-label="' + esc(L("Drag Bedroom Air Transfer", "Arrastrar paso de aire", "Перетащить переточную решётку спальни")) + '" transform="translate(0, 0)">' +
        '<rect class="u4-drag-grip" x="' + (jdx - 31) + '" y="' + (jdy - 8) + '" width="62" height="15.5" rx="4" fill="#6d28d9" stroke="#ffffff" stroke-width="1.1"/>' +
        '<text x="' + jdx + '" y="' + (jdy + 2) + '" text-anchor="middle" font-size="5.5" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Air Transfer", "Paso de Aire", "Переток спальни") + "</text>" +
      "</g>" +

      '<g class="u4-drag-move" data-node="f1" tabindex="0" role="application" aria-label="' + esc(L("Drag Horizontal Furnace", "Arrastrar calefactor horizontal", "Перетащить горизонтальную печь")) + '" transform="translate(0, 0)">' +
        '<rect x="' + (f1x - pS / 2).toFixed(1) + '" y="' + (f1y - fH / 2 - pS).toFixed(1) + '" width="' + pS + '" height="' + pS + '" rx="3" fill="#e4f0e6" fill-opacity="0.55" stroke="#2f6b3f" stroke-width="1.2" stroke-dasharray="3 2"/>' +
        '<rect x="' + retBoxX.toFixed(1) + '" y="' + (f1y - 8).toFixed(1) + '" width="' + retPlenW + '" height="16" rx="2" fill="#ccfbf1" stroke="#0f766e" stroke-width="1.3"/>' +
        '<rect x="' + supBoxX.toFixed(1) + '" y="' + (f1y - 8.5).toFixed(1) + '" width="' + supPlenW + '" height="17" rx="2" fill="#e3eef2" stroke="#1f5f7a" stroke-width="1.4"/>' +
        '<rect class="u4-drag-grip" x="' + (f1x - fW / 2).toFixed(1) + '" y="' + (f1y - fH / 2).toFixed(1) + '" width="' + fW + '" height="' + fH + '" rx="3.5" fill="#1d2326" stroke="#7cc0dc" stroke-width="1.8"/>' +
        '<text x="' + f1x + '" y="' + (f1y - 1.5) + '" text-anchor="middle" font-size="5.6" font-weight="800" fill="#ffffff" pointer-events="none">' + L("Furnace", "Calefactor", "Печь") + "</text>" +
        '<text x="' + f1x + '" y="' + (f1y + 6.8) + '" text-anchor="middle" font-size="5.0" font-weight="700" fill="#7cc0dc" pointer-events="none">45k ' + (dir > 0 ? "→" : "←") + "</text>" +
      "</g>" +

      '<rect id="hvacSvgPill" x="14" y="303" width="472" height="20" rx="5" fill="#f4f5f3" stroke="#98a4a8" stroke-width="1"/>' +
      '<text id="hvacSvgPillTxt" x="250" y="316" text-anchor="middle" font-size="6.8" font-weight="700" fill="#1d2326">' +
        esc(svgPillSummary(m)) +
      "</text>" +
    "</svg>";
  }

  function renderSidewallExhaustSvg(m) {
    var fl = m.flue;
    var isFail = fl.gravityIllegal;
    var isPvc = state.ventMode === "cat4_pvc";
    var ventStroke = isFail ? "#a8281c" : (isPvc ? "#1f5f7a" : "#b45309");
    var ventFill = isFail ? "#f9e6e4" : (isPvc ? "#e3eef2" : "#fef3c7");
    var wallLbl = fl.effectiveWall === "west"
      ? L("WEST REAR-YARD SIDEWALL EXIT (≥ 4 FT CLEAR)", "SALIDA POR MURO OESTE AL PATIO TRASERO (≥ 4 PIES LIBRES)", "ВЫБРОС В ЗАПАДНУЮ СТЕНУ ВО ДВОР (≥ 4 ФУТ. ОТСТУПА)")
      : L("SOUTH EXTERIOR SIDEWALL EXIT (VERIFY ≥ 4 FT TO PROPERTY LINE)", "SALIDA POR MURO SUR EXTERIOR (VERIFICAR ≥ 4 PIES A COLINDANCIA)", "ВЫБРОС В ЮЖНУЮ СТЕНУ (СВЕРИТЬ ≥ 4 ФУТ. ДО ГРАНИЦЫ УЧАСТКА)");

    return '<svg viewBox="0 0 470 226" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="' + esc(L("66-inch flat-roof attic cross-section showing horizontal sidewall exhaust", "Corte vertical del ático de techo plano de 66 pulgadas con salida lateral horizontal", "Разрез чердака с плоской крышей высотой 66 дюймов и горизонтальным боковым дымоотводом")) + '">' +
      '<text x="235" y="16" text-anchor="middle" font-size="8.2" font-weight="800" fill="#1f5f7a">' +
        L(
          '66" FLAT-ROOF ATTIC · ZERO ROOF PENETRATIONS · HORIZONTAL SIDEWALL EXHAUST',
          'ÁTICO DE TECHO PLANO (66" LIBRES) · CERO CORTES EN TECHO · SALIDA LATERAL',
          'ЧЕРДАК С ПЛОСКОЙ КРЫШЕЙ (66" В СВЕТУ) · НОЛЬ ПРОХОДОК КРОВЛИ · БОКОВОЙ ВЫБРОС'
        ) + "</text>" +
      '<rect x="28" y="26" width="380" height="10" fill="#475569" stroke="#1d2326" stroke-width="1.3"/>' +
      '<rect x="28" y="36" width="380" height="11" fill="#e2e8f0" stroke="#475569" stroke-width="1.0"/>' +
      '<text x="218" y="33.5" text-anchor="middle" font-size="6.2" font-weight="800" fill="#ffffff">' +
        L("EXISTING FLAT ROOF MEMBRANE · DO NOT CUT ROOF", "MEMBRANA DE TECHO PLANO EXISTENTE · NO CORTAR EL TECHO", "СУЩЕСТВУЮЩАЯ МЕМБРАНА ПЛОСКОЙ КРОВЛИ · КРЫШУ НЕ РЕЗАТЬ") + "</text>" +
      '<rect x="28" y="47" width="12" height="125" fill="#cbd5e1" stroke="#1d2326" stroke-width="1.4"/>' +
      '<rect x="40" y="47" width="368" height="125" fill="#fbfcfb" stroke="#98a4a8" stroke-width="1"/>' +
      '<rect x="28" y="172" width="380" height="12" fill="#fde68a" stroke="#7c4d12" stroke-width="1.3"/>' +
      '<text x="286" y="180.5" text-anchor="middle" font-size="6.4" font-weight="700" fill="#7c4d12">' +
        L('Ceiling joists + 24" wood walkway (' + m.walk.walkFt + " ft)", 'Vigas de plafón + pasillo de madera de 24" (' + m.walk.walkFt + " pies)", 'Балки потолка + деревянные мостки 24" (' + m.walk.walkFt + " фут.)") + "</text>" +
      '<line x1="378" y1="47" x2="378" y2="172" stroke="#1f5f7a" stroke-width="1.4" stroke-dasharray="3 2"/>' +
      '<rect x="322" y="98" width="112" height="20" rx="4" fill="#e3eef2" stroke="#1f5f7a" stroke-width="1"/>' +
      '<text x="378" y="111" text-anchor="middle" font-size="7.2" font-weight="800" fill="#1f5f7a">' + L('66" (5\'-6") clear', '66" (5\'-6") libres', '66" (5\'-6") в свету') + "</text>" +
      '<rect x="176" y="165" width="112" height="7" fill="#2f6b3f"/>' +
      '<rect x="192" y="131" width="84" height="34" rx="3" fill="#1d2326" stroke="#7cc0dc" stroke-width="1.6"/>' +
      '<text x="234" y="147" text-anchor="middle" font-size="7.2" font-weight="800" fill="#ffffff">' + L("Furnace 45k", "Calefactor 45k", "Печь 45k") + "</text>" +
      '<text x="234" y="158" text-anchor="middle" font-size="6.0" font-weight="700" fill="#7cc0dc">' + L('Horizontal 14-3/16"', 'Horizontal 14-3/16"', 'Горизонт. 14-3/16"') + "</text>" +
      '<path d="M 192 142 L 166 120 L 22 104" fill="none" stroke="' + ventStroke + '" stroke-width="6.5" stroke-linecap="round" opacity="0.26"/>' +
      '<path d="M 192 142 L 166 120 L 22 104" fill="none" stroke="' + ventStroke + '" stroke-width="2.4" stroke-linecap="round"/>' +
      '<rect x="6" y="92" width="24" height="24" rx="3" fill="' + ventFill + '" stroke="' + ventStroke + '" stroke-width="1.7"/>' +
      '<text x="18" y="107" text-anchor="middle" font-size="5.8" font-weight="800" fill="' + ventStroke + '">' + (isFail ? L("NO", "NO", "НЕТ") : (isPvc ? L("PVC", "PVC", "ПВХ") : L("FAN", "FAN", "ВЕНТ"))) + "</text>" +
      '<rect x="50" y="55" width="262" height="42" rx="4" fill="' + ventFill + '" stroke="' + ventStroke + '" stroke-width="1.2"/>' +
      '<text x="58" y="68" font-size="6.4" font-weight="800" fill="' + ventStroke + '">' + esc(wallLbl) + "</text>" +
      '<text x="58" y="80" font-size="6.3" font-weight="700" fill="#1d2326">' +
        esc(isFail
          ? L("Not permitted: 80% furnace cannot gravity-vent horizontally", "No permitido: equipo 80% no puede salir horizontal sin extractor", "Запрещено: печь 80% нельзя выводить горизонтально без дымососа")
          : isPvc
            ? L("Option B: 95%+ sealed PVC direct-vent (or ducted heat pump)", "Opción B: PVC sellado 95%+ (o bomba de calor sin chimenea)", "Вариант Б: герметичный ПВХ 95%+ (или канальный тепловой насос)")
            : L('Option A: Listed sidewall power venter + ≥1/4"/ft slope (' + fl.runFt + "')", 'Opción A: Extractor lateral listado + pendiente ≥1/4"/pie (' + fl.runFt + "')", 'Вариант А: серт. боковой дымосос + уклон ≥1/4"/фут (' + fl.runFt + "')")) +
      "</text>" +
      '<text x="58" y="91" font-size="6.0" font-weight="600" fill="#5d686d">' +
        L("Maintain ≥ 4 ft from property line & windows · strap every ≤ 5 ft", "Mantener ≥ 4 pies a colindancia y ventanas · sujetar cada ≤ 5 pies", "Отступ ≥ 4 фут. от границы и окон · хомуты через каждые ≤ 5 фут.") +
      "</text>" +
      '<text x="235" y="213" text-anchor="middle" font-size="7.0" font-weight="700" fill="#2f6b3f">' +
        L(
          '30" × 30" North service platform + 120V GFCI outlet (≤ 25 ft) + switched LED light',
          'Plataforma de servicio Norte 30" × 30" + contacto GFCI 120V (≤ 25 pies) + luz LED con apagador',
          'Сервисная площадка 30" × 30" с севера + розетка GFCI 120В (≤ 25 фут.) + закрытый свет LED'
        ) +
      "</text>" +
    "</svg>";
  }

  function wireDuctMapDrags() {
    var svg = document.getElementById("hvacDuctMapSvg");
    if (!svg) return;
    var BOUNDS = {
      f1: { minX: 162, maxX: 430, minY: 118, maxY: 274 },
      r1: { minX: 156, maxX: 380, minY: 68, maxY: 266 },
      s1: { minX: 54, maxX: 310, minY: 72, maxY: 272 },
      s2: { minX: 160, maxX: 468, minY: 148, maxY: 278 },
      s3: { minX: 356, maxX: 454, minY: 24, maxY: 132 },
      jd1: { minX: 316, maxX: 400, minY: 84, maxY: 134 }
    };
    var initPos = {};
    Object.keys(state.nodes).forEach(function (k) {
      initPos[k] = { x: state.nodes[k].x, y: state.nodes[k].y };
    });

    function updateDomInPlace(nodeKey, newXIn, newYIn) {
      var b = BOUNDS[nodeKey] || { minX: 40, maxX: 460, minY: 30, maxY: 280 };
      var nx = Math.max(b.minX, Math.min(b.maxX, Math.round(newXIn)));
      var ny = Math.max(b.minY, Math.min(b.maxY, Math.round(newYIn)));
      state.nodes[nodeKey].x = nx;
      state.nodes[nodeKey].y = ny;
      state.activePreset = "custom";

      var el = svg.querySelector('[data-node="' + nodeKey + '"]');
      if (el) {
        var dxPx = +(px(nx) - px(initPos[nodeKey].x)).toFixed(1);
        var dyPx = +(py(ny) - py(initPos[nodeKey].y)).toFixed(1);
        el.setAttribute("transform", "translate(" + dxPx + ", " + dyPx + ")");
      }

      var m = computeDucts();
      var ductLayer = document.getElementById("hvacDynamicDuctsLayer");
      if (ductLayer) ductLayer.innerHTML = buildDynamicDuctsSvg(m);
      var walkRef = document.getElementById("hvacWalkRef");
      if (walkRef) walkRef.setAttribute("d", m.walk.d);
      var hatchRef = document.getElementById("hvacHatchRef");
      if (hatchRef) {
        hatchRef.setAttribute("fill", m.hatchBlocked ? "#f9e6e4" : "#f8fafc");
        hatchRef.setAttribute("stroke", m.hatchBlocked ? "#a8281c" : "#94a3b8");
      }

      var ptxt = document.getElementById("hvacSvgPillTxt");
      if (ptxt) ptxt.textContent = svgPillSummary(m);

      var kpiSup = document.getElementById("hvacKpiSupply");
      if (kpiSup) kpiSup.textContent = m.sa1Ft + "' · " + m.sa2Ft + "' · " + m.sa3Ft + "'";
      var kpiRet = document.getElementById("hvacKpiReturn");
      if (kpiRet) kpiRet.textContent = m.ra1Ft + L(" ft", " pies", " фут.");
      var kpiExh = document.getElementById("hvacKpiExhaust");
      if (kpiExh) {
        kpiExh.className = "u4h-kpi-val " + (m.walk.walkPass && !m.flue.gravityIllegal ? "is-ok" : "is-fail");
        var wDir = m.flue.effectiveWall === "west" ? L("West", "Oeste", "Запад") : L("South", "Sur", "Юг");
        kpiExh.textContent = m.flue.runFt + L(" ft", " pies", " фут.") + " (" + wDir + ")";
      }

      var st = document.getElementById("hvacStatusBanner");
      if (st) {
        var sObj = computeStatus(m);
        st.className = "u4h-status " + sObj.cls;
        st.textContent = sObj.txt;
      }
    }

    svg.querySelectorAll("[data-node]").forEach(function (handle) {
      var nodeKey = handle.getAttribute("data-node");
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
          var svgX = ((e.clientX - rect.left) / (rect.width || 500)) * 500;
          var svgY = ((e.clientY - rect.top) / (rect.height || 332)) * 332;
          updateDomInPlace(nodeKey, (svgX - OX) / SC, (svgY - OY) / SC);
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
          syncBlueprintAndUrl();
          render();
        }
        document.addEventListener("pointermove", onMove);
        document.addEventListener("pointerup", finish);
        document.addEventListener("pointercancel", finish);
      });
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
      '<div data-crew-slot="check" style="margin-top:6px;"><strong>' + L("Verification Photo Check:", "Foto de Verificación:", "Фото-проверка:") + '</strong> ' + esc(checkTxt) + '</div>' +
    '</details>';
  }

  function render() {
    var host = document.getElementById("u4hBody");
    var holdEl = document.getElementById("u4hHoldStrip");
    if (!host) return;
    var m = computeDucts();
    var idx = STEPS.findIndex(function (s) { return s.id === state.step; });
    if (idx < 0) idx = 0;
    var hatchHref = (window.U4PlanNav && typeof window.U4PlanNav.planUrl === "function")
      ? window.U4PlanNav.planUrl("attic-hatch")
      : "../attic-hatch/index.html";

    if (holdEl) {
      holdEl.className = "u4h-hold-strip";
      holdEl.innerHTML = L(
        '<strong>Heating &amp; Sidewall Exhaust:</strong> Zero flat-roof cuts; confirm written BayREN reservation before ordering equipment. <a href="' + esc(hatchHref) + '">1. Hatch &amp; Walkway &rarr;</a>',
        '<strong>Calefacción y Salida Lateral:</strong> Cero cortes en techo plano; confirma reserva escrita BayREN antes de comprar. <a href="' + esc(hatchHref) + '">1. Escotilla y Pasillo &rarr;</a>',
        '<strong>Отопление и боковой выброс:</strong> Ноль проходок кровли; дождитесь брони BayREN до закупки оборудования. <a href="' + esc(hatchHref) + '">1. Люк и мостки &rarr;</a>'
      );
    }

    var stepPills = '<div class="u4h-steps" role="tablist">' +
      STEPS.map(function (s) {
        var act = s.id === state.step;
        return '<button type="button" class="u4h-step-btn' + (act ? " is-active" : "") + '" data-step="' + s.id + '" role="tab" aria-selected="' + (act ? "true" : "false") + '">' + esc(L(s.en, s.es, s.ru)) + "</button>";
      }).join("") +
    "</div>";

    var titleTxt = L("Heating System: Furnace, Ducts & Sidewall Exhaust", "Sistema de Calefacción: Calefactor, Ductos y Salida Lateral", "Система отопления: Печь, воздуховоды и боковой выброс");
    var subTxt = L(
      "Drag the furnace or any room register to explore duct routing, airflow balance, and sidewall exhaust",
      "Arrastra el calefactor o cualquier rejilla para probar el trazado de ductos, balance de aire y salida lateral",
      "Перетаскивайте печь или комнатные решётки для проверки трасс воздуховодов, баланса воздуха и бокового выброса"
    );
    var inner = "";

    if (state.step === "ducts") {
      var stObj = computeStatus(m);
      var wDir0 = m.flue.effectiveWall === "west" ? L("West", "Oeste", "Запад") : L("South", "Sur", "Юг");
      inner =
        '<div class="u4h-kpi-grid">' +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L("Warm Supplies (Kit · Liv · Bed)", "Inyecciones (Coc · Sala · Rec)", "Приток (Кухня · Гост. · Спальня)") + "</div>" +
            '<div id="hvacKpiSupply" class="u4h-kpi-val is-info">' + m.sa1Ft + "' · " + m.sa2Ft + "' · " + m.sa3Ft + "'</div>" +
            '<div class="u4h-kpi-sub">' + L("Insulated branches (≤ 25 ft target)", "Ductos flexibles aislados (≤ 25' ideal)", "Утеплённые ветки (цель ≤ 25 фут.)") + "</div>" +
          "</div>" +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L("Central Hall Return", "Retorno en Pasillo", "Обратка в коридоре") + "</div>" +
            '<div id="hvacKpiReturn" class="u4h-kpi-val is-ok">' + m.ra1Ft + L(" ft", " pies", " фут.") + "</div>" +
            '<div class="u4h-kpi-sub">' + L("+ Bedroom air-transfer grille", "+ Paso de aire en Recámara", "+ переточная решётка спальни") + "</div>" +
          "</div>" +
          '<div class="u4h-kpi">' +
            '<div class="u4h-kpi-lbl">' + L("Sidewall Flue Exhaust", "Salida Lateral Horizontal", "Горизонтальный боковой выброс") + "</div>" +
            '<div id="hvacKpiExhaust" class="u4h-kpi-val ' + (m.walk.walkPass && !m.flue.gravityIllegal ? "is-ok" : "is-fail") + '">' +
              m.flue.runFt + L(" ft", " pies", " фут.") + " (" + wDir0 + ")" +
            "</div>" +
            '<div class="u4h-kpi-sub">' + L("Zero flat-roof cuts", "Cero cortes en techo plano", "Ноль проходок плоской кровли") + "</div>" +
          "</div>" +
        "</div>" +
        renderColorLegendHtml() +
        '<div class="u4h-svg-wrap">' + renderDuctMapSvg(m) + "</div>" +
        '<div class="u4h-svg-hint">' + L("Tip: Drag the furnace or any room register on the map to test duct lengths & clearances.", "Consejo: Arrastra el calefactor o cualquier rejilla por cuarto para probar largos de ducto y holguras.", "Подсказка: перетащите печь или любую комнатную решётку на схеме, чтобы проверить длину воздуховодов и отступы.") + "</div>" +
        '<div id="hvacStatusBanner" class="u4h-status ' + stObj.cls + '">' + esc(stObj.txt) + "</div>" +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("Furnace position:", "Ubicación del calefactor:", "Положение печи:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.activePreset === "sw_dining" ? " is-active" : "") + '" data-preset="sw_dining">' + L("Southwest Dining · 15.8' (Recommended)", "Comedor SO · 15.8' (Recomendado)", "ЮЗ столовая · 15.8' (реком.)") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.activePreset === "nw_dining" ? " is-active" : "") + '" data-preset="nw_dining">' + L("Northwest Dining · 10.6'", "Comedor NO · 10.6'", "СЗ столовая · 10.6'") + "</button>" +
              '<button type="button" class="u4h-pill" data-preset="reset_all">' + L("Reset all registers", "Restablecer rejillas", "Сбросить решётки") + "</button>" +
            "</div>" +
          "</div>" +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("Sidewall exhaust wall:", "Muro de salida lateral:", "Стена бокового выброса:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.exitWall === "south" ? " is-active" : "") + '" data-ewall="south">' + L("South Wall (verify ≥ 4' to lot line)", "Muro Sur (verificar ≥ 4' a colindancia)", "Южная стена (сверить ≥ 4' до границы)") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.exitWall === "west" ? " is-active" : "") + '" data-ewall="west">' + L("West Rear-Yard Wall (≥ 4' clear)", "Muro Oeste al Patio (≥ 4' libre)", "Западная стена во двор (≥ 4' своб.)") + "</button>" +
            "</div>" +
          "</div>" +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("Duct trunk & airflow:", "Estilo de ductos:", "Схема воздуховодов:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.ductMode === "trunk" ? " is-active" : "") + '" data-dmode="trunk">' + L("Trunk & branch", "Troncal y ramales", "Магистраль и отводы") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.ductMode === "radial" ? " is-active" : "") + '" data-dmode="radial">' + L("Radial plenum", "Pleno radial", "Лучевой коллектор") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.dischargeDir === "right" ? " is-active" : "") + '" data-ddir="right">' + L("Supply East →", "Inyección al Este →", "Подача на Восток →") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.dischargeDir === "left" ? " is-active" : "") + '" data-ddir="left">' + L("← Supply West", "← Inyección al Oeste", "← Подача на Запад") + "</button>" +
            "</div>" +
          "</div>" +
        "</div>" +
        renderHvacEquipDrawer();

    } else {
      titleTxt = L('66" Flat-Roof Cavity & Horizontal Sidewall Exhaust', 'Ático de Techo Plano (66") y Salida Lateral Horizontal', 'Чердак под плоской крышей (66") и боковой дымоотвод');
      subTxt = L(
        "Why the flat roof stays uncut — compare horizontal sidewall exhaust options, property-line clearance, and BayREN gate",
        "Por qué el techo plano no se corta — compara las opciones de salida lateral, distancia a colindancia y reserva BayREN",
        "Почему плоская кровля остаётся без вырезов — сравнение вариантов бокового выброса, отступа от границы и условия BayREN"
      );
      var secObj = computeStatus(m);
      inner =
        '<div class="u4h-svg-wrap">' + renderSidewallExhaustSvg(m) + "</div>" +
        '<div class="u4h-controls">' +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("Sidewall exhaust option:", "Sistema de salida lateral:", "Вариант бокового выброса:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.ventMode === "power_venter" ? " is-active" : "") + '" data-vmode="power_venter">' + L("Option A: 80% + Listed Power Venter", "Opción A: 80% + Extractor listado", "Вариант А: 80% + серт. дымосос") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.ventMode === "cat4_pvc" ? " is-active" : "") + '" data-vmode="cat4_pvc">' + L("Option B: 95%+ Sealed PVC / Heat Pump", "Opción B: PVC sellado 95%+ / Bomba", "Вариант Б: ПВХ 95%+ / Тепловой насос") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.ventMode === "gravity_unassisted" ? " is-active" : "") + '" data-vmode="gravity_unassisted">' + L("Unassisted gravity (Not permitted)", "Gravedad sin extractor (No permitido)", "Самотёк без дымососа (запрещено)") + "</button>" +
            "</div>" +
          "</div>" +
          '<div class="u4h-ctrl-row">' +
            '<span class="u4h-ctrl-lbl">' + L("South wall setback to property line:", "Distancia del muro Sur a colindancia:", "Отступ южной стены от границы участка:") + "</span>" +
            '<div class="u4h-pill-group">' +
              '<button type="button" class="u4h-pill' + (state.southLotSetbackFt === "unknown" ? " is-active" : "") + '" data-lot="unknown">' + L("Verify on site", "Por verificar en sitio", "Сверить на объекте") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.southLotSetbackFt === "gte4" ? " is-active" : "") + '" data-lot="gte4">' + L("≥ 4 ft (South Wall OK)", "≥ 4 pies (Muro Sur OK)", "≥ 4 фут. (Южная стена ОК)") + "</button>" +
              '<button type="button" class="u4h-pill' + (state.southLotSetbackFt === "lt4" ? " is-active" : "") + '" data-lot="lt4">' + L("< 4 ft (Route to West Yard)", "< 4 pies (Salir al Patio Oeste)", "< 4 фут. (Вывести в западный двор)") + "</button>" +
            "</div>" +
          "</div>" +
        "</div>" +
        '<div class="u4h-status ' + secObj.cls + '">' + esc(secObj.txt) + "</div>" +
        '<div class="u4h-info-box">' +
          '<div class="u4h-info-title">' + L("Rebate Gate & Flat-Roof Rule", "Candado BayREN y Regla de Techo", "Субсидия BayREN и защита кровли") + "</div>" +
          '<ul class="u4h-info-list">' +
            "<li>" + L("Confirm written BayREN reservation before ordering equipment or starting HVAC, duct, or insulation work.", "Confirma reserva escrita BayREN antes de comprar equipo o iniciar HVAC, ductos o aislamiento.", "Получите письменную бронь BayREN до закупки оборудования и начала монтажа отопления или утепления.") + "</li>" +
            "<li>" + L("Zero flat-roof penetrations: leave roof membrane untouched and route exhaust horizontally out the verified exterior wall.", "Cero cortes en techo plano: deja intacta la membrana y saca gases por el muro exterior verificado.", "Ноль проходок плоской крыши: мембрану не трогать, выхлоп выводить горизонтально через наружную стену.") + "</li>" +
          "</ul>" +
        "</div>" +
        renderHvacEquipDrawer();
    }

    var pager = '<div class="u4h-pager">' +
      '<button type="button" id="hvacPrevBtn" class="u4h-pager-btn"' + (idx <= 0 ? " disabled" : "") + ">&larr; " + L("Prev", "Anterior", "Назад") + "</button>" +
      '<span class="u4h-pager-count">' + L("Step ", "Paso ", "Шаг ") + (idx + 1) + L(" of ", " de ", " из ") + STEPS.length + "</span>" +
      '<button type="button" id="hvacNextBtn" class="u4h-pager-btn is-next"' + (idx >= STEPS.length - 1 ? " disabled" : "") + ">" + L("Next", "Siguiente", "Далее") + " &rarr;</button>" +
    "</div>";

    host.innerHTML =
      '<div class="u4h-card u4h-animate-in">' +
        '<div class="u4h-card-head">' +
          "<div>" +
            '<div class="u4h-title">' + esc(titleTxt) + "</div>" +
            '<div class="u4h-sub">' + esc(subTxt) + "</div>" +
          "</div>" +
          '<span class="u4h-compass">' + L("Plan 2 · Furnace & Ducts", "Plano 2 · Calefactor y Ductos", "План 2 · Печь и воздуховоды") + "</span>" +
        "</div>" +
        stepPills +
        inner +
        renderCanonical5SlotSummary(
          L('Inspect 66" flat-roof attic cavity above Southwest Dining F1 zone (X=174", Y=258") and sidewall exhaust wall.', 'Inspeccionar cavidad de 66" en ático sobre Comedor SO F1 (X=174", Y=258") y muro de salida lateral.', 'Осмотреть чердак высотой 66" над ЮЗ столовой F1 (X=174", Y=258") и стену бокового выброса.'),
          L('25-ft tape, laser meter, Carrier II810SA-05 manual (33.33" × 14.19" × 29.0" D, min 59" alcove with 30" platform).', 'Cinta de 25 pies, medidor láser, manual Carrier II810SA-05 (33.33" × 14.19" × 29.0" fondo, claro mín. 59" con plataforma 30").', 'Рулетка 25 футов, лазерный дальномер, паспорт Carrier II810SA-05 (мин. 59" с площадкой 30").'),
          [
            L('Verify F1 Southwest Dining spot (X=174", Y=258") with 30" × 30" platform and 120V GFCI within 25 ft on #16.', 'Verificar ubicación F1 en Comedor SO (X=174", Y=258") con plataforma 30" × 30" y GFCI 120V a máx. 25 pies en #16.', 'Проверить точку F1 (X=174", Y=258") с площадкой 30" × 30" и розеткой GFCI до 25 футов (#16).'),
            L('Confirm sidewall vent path (min 4 ft from property line) vs sealed PVC direct-vent with NEXT.', 'Confirmar ruta de salida lateral (mín. 4 pies a colindancia) o PVC sellado directo con NEXT.', 'Согласовать боковой выброс (мин. 4 фута от границы) или герметичный ПВХ с NEXT.'),
            L('Keep kitchen 6" rigid metal hood exhaust duct independent of NEXT heating scope.', 'Mantener el ducto rígido metálico de 6" de campana de cocina independiente del alcance de calefacción NEXT.', 'Держать жёсткий воздуховод кухонной вытяжки 6" отдельно от контура отопления NEXT.')
          ],
          L('Zero flat-roof penetrations anywhere; confirm written BayREN rebate reservation before purchasing energy equipment.', 'Cero cortes en techo plano; confirmar reserva escrita BayREN antes de comprar equipo de energía.', 'Ноль проходок плоской крыши; подтвердить бронь BayREN до покупки оборудования.'),
          L('Log sidewall termination clearance and platform measurements before starting duct rough-in.', 'Registrar medidas de salida lateral y plataforma antes de tender ductos.', 'Зафиксировать отступы бокового выброса и размеры площадки до прокладки воздуховодов.'),
          "hvac-layout"
        ) + pager +
      "</div>";

    host.querySelectorAll("[data-step]").forEach(function (b) {
      b.addEventListener("click", function () { state.step = b.getAttribute("data-step"); syncBlueprintAndUrl(); render(); window.scrollTo(0, 0); });
    });
    host.querySelectorAll("[data-preset]").forEach(function (b) {
      b.addEventListener("click", function () {
        var p = b.getAttribute("data-preset");
        if (p === "reset_all" || p === "sw_dining") {
          state.nodes = cloneDefaults();
          state.dischargeDir = "right";
          state.activePreset = "sw_dining";
        } else if (p === "nw_dining") {
          state.nodes.f1 = { x: 174, y: 196 };
          state.activePreset = "nw_dining";
        }
        syncBlueprintAndUrl();
        render();
      });
    });
    host.querySelectorAll("[data-ewall]").forEach(function (b) {
      b.addEventListener("click", function () { state.exitWall = b.getAttribute("data-ewall"); syncBlueprintAndUrl(); render(); });
    });
    host.querySelectorAll("[data-dmode]").forEach(function (b) {
      b.addEventListener("click", function () { state.ductMode = b.getAttribute("data-dmode"); render(); });
    });
    host.querySelectorAll("[data-ddir]").forEach(function (b) {
      b.addEventListener("click", function () { state.dischargeDir = b.getAttribute("data-ddir"); render(); });
    });
    host.querySelectorAll("[data-vmode]").forEach(function (b) {
      b.addEventListener("click", function () { state.ventMode = b.getAttribute("data-vmode"); syncBlueprintAndUrl(); render(); });
    });
    host.querySelectorAll("[data-lot]").forEach(function (b) {
      b.addEventListener("click", function () { state.southLotSetbackFt = b.getAttribute("data-lot"); render(); });
    });

    var pBtn = document.getElementById("hvacPrevBtn");
    var nBtn = document.getElementById("hvacNextBtn");
    if (pBtn) pBtn.addEventListener("click", function () { if (idx > 0) { state.step = STEPS[idx - 1].id; syncBlueprintAndUrl(); render(); window.scrollTo(0, 0); } });
    if (nBtn) nBtn.addEventListener("click", function () { if (idx < STEPS.length - 1) { state.step = STEPS[idx + 1].id; syncBlueprintAndUrl(); render(); window.scrollTo(0, 0); } });

    if (state.step === "ducts") wireDuctMapDrags();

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
        syncBlueprintAndUrl();
        render();
        return true;
      }
      return false;
    },
    applyChange: function (args) {
      args = args || {};
      var act = String(args.action || args.target || "").toLowerCase();
      var val = String(args.value || "").toLowerCase();
      if (act === "duct_mode" || act === "mode") {
        state.ductMode = val.indexOf("rad") >= 0 ? "radial" : "trunk";
      } else if (act === "vent_mode" || act === "vent") {
        state.ventMode = val.indexOf("pvc") >= 0 || val.indexOf("95") >= 0 ? "cat4_pvc" : (val.indexOf("grav") >= 0 ? "gravity_unassisted" : "power_venter");
      } else if (act === "exit_wall" || act === "sidewall") {
        state.exitWall = val.indexOf("west") >= 0 ? "west" : "south";
      } else if (act === "discharge" || act === "discharge_dir") {
        state.dischargeDir = val.indexOf("left") >= 0 || val.indexOf("west") >= 0 ? "left" : "right";
      } else if (act === "reset") {
        state.nodes = cloneDefaults();
        state.ductMode = "trunk";
        state.dischargeDir = "right";
        state.ventMode = "power_venter";
        state.exitWall = "south";
        state.activePreset = "sw_dining";
      } else {
        return false;
      }
      syncBlueprintAndUrl();
      render();
      return true;
    },
    applyLiveData: function (data, meta) {
      if (!data || typeof data !== "object") return false;
      state.liveSeed = data;
      state.liveRev = (meta && meta.baseRev) || data.base_rev || data.revision || "";
      if (data.nodes && typeof data.nodes === "object") {
        Object.keys(data.nodes).forEach(function (nk) {
          if (state.nodes[nk] && isFinite(Number(data.nodes[nk].x)) && isFinite(Number(data.nodes[nk].y))) {
            state.nodes[nk].x = Number(data.nodes[nk].x);
            state.nodes[nk].y = Number(data.nodes[nk].y);
          }
        });
      }
      syncBlueprintAndUrl();
      render();
      return true;
    },
    reloadLiveData: function (truth) {
      if (truth && truth.data) return window.U4PlanControl.applyLiveData(truth.data, truth.meta);
      return false;
    },
    getState: function () {
      var m = computeDucts();
      return {
        planId: "hvac-layout",
        step: state.step,
        wall: "hvac_duct_map",
        ventMode: state.ventMode,
        exitWall: m.flue.effectiveWall,
        ductMode: state.ductMode,
        dischargeDir: state.dischargeDir,
        runs: { kitchen: m.sa1Ft, living: m.sa2Ft, bedroom: m.sa3Ft, hallReturn: m.ra1Ft, sidewallFlue: m.flue.runFt },
        nodes: state.nodes,
        summary: "Plan 2 Heating System & Ducts: view=" + state.step + ", supplies=(" + m.sa1Ft + "/" + m.sa2Ft + "/" + m.sa3Ft + "ft), return=" + m.ra1Ft + "ft, exhaust=" + state.ventMode + " (" + m.flue.effectiveWall + " wall)."
      };
    }
  };

  function boot() {
    if (window.U4PlanNav) {
      window.U4PlanNav.init({
        planId: "hvac-layout",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function () { render(); if (window.U4LiveAi) window.U4LiveAi.refreshPrompts(); },
        onPlanData: function (d, m) { return window.U4PlanControl.applyLiveData(d, m); }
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
        planId: "hvac-layout",
        room: "hvac",
        titleEn: "Heating System: Furnace, Ducts & Sidewall Exhaust",
        titleEs: "Sistema de Calefacción: Calefactor, Ductos y Salida Lateral",
        titleRu: "Система отопления: Печь, воздуховоды и боковой выброс",
        getContext: function () {
          var m = computeDucts();
          return "Plan2=hvac-layout, View=" + state.step + ", Furnace=(" + state.nodes.f1.x + "in," + state.nodes.f1.y + "in SW Dining), Supplies=(Kitchen " + m.sa1Ft + "ft, Living " + m.sa2Ft + "ft, Bedroom " + m.sa3Ft + "ft), HallReturn=" + m.ra1Ft + "ft, SidewallExhaust=" + state.ventMode + " (" + m.flue.effectiveWall + " wall, zero flat-roof cuts).";
        },
        quickPrompts: function (lang) {
          if (lang === "ru") {
            return [
              "Как разводятся тёплые воздуховоды в кухню, гостиную и спальню?",
              "Какие есть два варианта бокового выброса без резки плоской крыши?",
              "Почему нельзя закупать оборудование до письменной брони BayREN?"
            ];
          }
          return lang === "es"
            ? ["¿Cómo llegan los ductos de aire caliente a Cocina, Sala y Recámara?", "¿Cuáles son las dos opciones de salida lateral sin cortar el techo plano?", "¿Por qué debe separarse la inyección al menos 4 pies del retorno?"]
            : ["How are warm supply ducts routed to the Kitchen, Living Room, and Bedroom?", "What are the two horizontal sidewall exhaust options with zero roof cuts?", "Why keep supply registers at least 4 ft away from the Hall Return?"];
        }
      });
    }
    syncBlueprintAndUrl();
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot, { once: true });
  else boot();
})();
