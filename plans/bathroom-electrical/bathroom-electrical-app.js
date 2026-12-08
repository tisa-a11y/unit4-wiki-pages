(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — BATHROOM ELECTRICAL PLAN (Circuit #13 · 100% YELLOW 12/2 · 20A)
   * Hydrates live from U4PlanNav.loadPlanTruth("bathroom-electrical") -> bathroom-plan-data.json.
   * 1 Step = 1 Section / 1 Wall at a Time (Boxes + Wire Pulls Completed Together):
   *   Step 1: Ceiling & Attic (JB-BATH, BFAN 12.5"E×15"S from V1 LOAD, BLT 36.06"E×45"S from BSW Gang 1)
   *   Step 2: Face West Sink Wall (CL=22-3/4" · V1 @ 48" LINE + LOAD->BFAN, B20-R/L @ 65" from BSW Gang 2)
   *   Step 3: Face East Toilet Wall (T1 @ 13" AFF, 73-7/16" S · Dedicated LINE-Only 12/2 Leg)
   *   Step 4: Face South Door Wall (BSW 2-Gang on East 32-5/8" Pier @ 16-5/16" from SE / 55-13/16" E of SW, 48" AFF)
   * Zero crew names, zero shift dates, zero prices, zero 14/2 White wire.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_belec_v1";

  var state = {
    lang: "en",
    view: "steps",
    stepIdx: 0,
    floorDown: true,
    subfloorDeltaIn: 0.75,
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261207-bath-elec-r5",
    liveSource: "seed",
    devs: {
      BFAN: { xIn: 12.5, yIn: 15.0, affIn: 121.5 },
      BLT: { xIn: 36.0625, yIn: 45.0, affIn: 121.5 },
      BSW: { xIn: 55.8125, fromSeIn: 16.3125, yIn: 82.125, affIn: 48.0 },
      V1: { stIn: 24.5, affIn: 48.0 },
      B20R: { stIn: 7.5, affIn: 65.0 },
      B20L: { stIn: 38.0, affIn: 65.0 },
      T1: { yIn: 73.4375, affIn: 13.0 },
      H1: { xIn: 65.0, yIn: 86.0, affIn: 11.5 }
    }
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

  function fmtIn(val) {
    var n = Number(val);
    var w = Math.floor(n);
    var r = Math.round((n - w) * 16);
    if (r === 16) { w += 1; r = 0; }
    if (r === 0) return w + '"';
    var g = function (a, b) { return b ? g(b, a % b) : a; };
    var d = g(r, 16);
    return (w > 0 ? w + "-" : "") + (r / d) + "/" + (16 / d) + '"';
  }

  function shortTapeH(affVal) {
    return state.floorDown ? fmtIn(affVal) + " AFF" : fmtIn(affVal + state.subfloorDeltaIn) + " subfloor (" + fmtIn(affVal) + " AFF)";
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
        if (typeof p.stepIdx === "number" && p.stepIdx >= 0 && p.stepIdx <= 3) state.stepIdx = p.stepIdx;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
      }
    } catch (_) {}
  }

  function applyLiveBathroomData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");
    state.data = data;

    var e13 = data.electrical_circuit_13;
    if (e13 && Array.isArray(e13.devices)) {
      e13.devices.forEach(function (d) {
        if (!d || !d.id) return;
        if (d.id === "BFAN") {
          if (isFinite(Number(d.local_bath_x_in))) state.devs.BFAN.xIn = Number(d.local_bath_x_in);
          if (isFinite(Number(d.local_bath_y_in))) state.devs.BFAN.yIn = Number(d.local_bath_y_in);
        } else if (d.id === "BLT") {
          if (isFinite(Number(d.local_bath_x_in))) state.devs.BLT.xIn = Number(d.local_bath_x_in);
          if (isFinite(Number(d.local_bath_y_in))) state.devs.BLT.yIn = Number(d.local_bath_y_in);
        } else if (d.id === "BSW") {
          if (isFinite(Number(d.local_bath_x_in)) && Number(d.local_bath_x_in) > 36) {
            state.devs.BSW.xIn = Number(d.local_bath_x_in);
            state.devs.BSW.fromSeIn = 72.125 - state.devs.BSW.xIn;
          }
          if (isFinite(Number(d.aff_in))) state.devs.BSW.affIn = Number(d.aff_in);
        } else if (d.id === "V1") {
          if (isFinite(Number(d.west_elev_x_from_sw_casing_in))) state.devs.V1.stIn = Number(d.west_elev_x_from_sw_casing_in);
          if (isFinite(Number(d.aff_in))) state.devs.V1.affIn = Number(d.aff_in);
        } else if (d.id === "B20-R") {
          if (isFinite(Number(d.west_elev_x_from_sw_casing_in))) state.devs.B20R.stIn = Number(d.west_elev_x_from_sw_casing_in);
          if (isFinite(Number(d.aff_in))) state.devs.B20R.affIn = Number(d.aff_in);
        } else if (d.id === "B20-L") {
          if (isFinite(Number(d.west_elev_x_from_sw_casing_in))) state.devs.B20L.stIn = Number(d.west_elev_x_from_sw_casing_in);
          if (isFinite(Number(d.aff_in))) state.devs.B20L.affIn = Number(d.aff_in);
        } else if (d.id === "T1") {
          if (isFinite(Number(d.local_bath_y_in))) state.devs.T1.yIn = Number(d.local_bath_y_in);
          if (isFinite(Number(d.aff_in))) state.devs.T1.affIn = Number(d.aff_in);
        }
      });
    }
    render();
    return true;
  }

  function wirePillSvg(x, y, text) {
    var w = Math.max(106, Math.round(String(text).length * 5.6 + 14));
    return '<g class="u4-wire-pill">' +
      '<rect x="' + (x - w / 2).toFixed(1) + '" y="' + (y - 9).toFixed(1) + '" width="' + w + '" height="18" rx="4" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 3.5).toFixed(1) + '" text-anchor="middle" font-size="8.3" font-weight="800" font-family="ui-monospace,monospace" fill="#713f12">' + esc(text) + '</text>' +
    '</g>';
  }

  function compassRoseSvg(cx, cy) {
    return '<g transform="translate(' + cx.toFixed(1) + ',' + cy.toFixed(1) + ')">' +
      '<circle cx="0" cy="0" r="16" fill="#ffffff" stroke="#475569" stroke-width="1.2"/>' +
      '<text x="0" y="-5.5" text-anchor="middle" font-size="8.6" font-weight="800" fill="#0f172a">' + esc(t("N", "N", "С")) + '</text>' +
      '<text x="0" y="11.5" text-anchor="middle" font-size="8.0" fill="#475569">' + esc(t("S", "S", "Ю")) + '</text>' +
      '<text x="9.5" y="3" text-anchor="middle" font-size="8.0" fill="#475569">' + esc(t("E", "E", "В")) + '</text>' +
      '<text x="-9.5" y="3" text-anchor="middle" font-size="8.0" fill="#475569">' + esc(t("W", "O", "З")) + '</text>' +
    '</g>';
  }

  /* ── 4 SINGLE-SECTION 1:1 SVGS WITH INLINE YELLOW 12/2 CALLOUTS ── */
  function buildStep1CeilingSvg() {
    var S = 4.5, ox = 132, oy = 52, W = 72.125, H = 82.125;
    var svgW = 604, svgH = 592;
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var fan = state.devs.BFAN, blt = state.devs.BLT, bsw = state.devs.BSW;
    var v1Y = 56.0;
    var b20SouthY = 71.0, b20NorthY = 44.5;
    var doorHingeX = 7.5, doorLatchX = 35.5;
    var jbX = 36.0, jbDrawY = 37.5;

    var hrPts = [
      bx(50).toFixed(1) + "," + by(H + 23).toFixed(1),
      bx(50).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(jbX).toFixed(1) + "," + by(jbDrawY).toFixed(1)
    ].join(" ");
    var jbToBswPts = [
      bx(jbX).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(jbX).toFixed(1) + "," + by(73).toFixed(1),
      bx(bsw.xIn).toFixed(1) + "," + by(73).toFixed(1),
      bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1)
    ].join(" ");
    var jbToV1Pts = [
      bx(jbX).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(20).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(20).toFixed(1) + "," + by(v1Y).toFixed(1),
      bx(0).toFixed(1) + "," + by(v1Y).toFixed(1)
    ].join(" ");
    var jbToT1Pts = [
      bx(jbX).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(W).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(W).toFixed(1) + "," + by(state.devs.T1.yIn).toFixed(1)
    ].join(" ");
    var jbToH1Pts = [
      bx(jbX).toFixed(1) + "," + by(jbDrawY).toFixed(1),
      bx(65.0).toFixed(1) + "," + by(jbDrawY + 4).toFixed(1),
      bx(65.0).toFixed(1) + "," + by(H + 3.5).toFixed(1)
    ].join(" ");
    var fanPts = [
      bx(0).toFixed(1) + "," + by(v1Y).toFixed(1),
      bx(fan.xIn).toFixed(1) + "," + by(v1Y).toFixed(1),
      bx(fan.xIn).toFixed(1) + "," + by(fan.yIn).toFixed(1)
    ].join(" ");
    var bltPts = [
      bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1),
      bx(bsw.xIn).toFixed(1) + "," + by(blt.yIn).toFixed(1),
      bx(blt.xIn).toFixed(1) + "," + by(blt.yIn).toFixed(1)
    ].join(" ");
    var b20Pts = [
      bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1),
      bx(bsw.xIn).toFixed(1) + "," + by(H - 3.5).toFixed(1),
      bx(3.2).toFixed(1) + "," + by(H - 3.5).toFixed(1),
      bx(3.2).toFixed(1) + "," + by(b20SouthY).toFixed(1),
      bx(0).toFixed(1) + "," + by(b20SouthY).toFixed(1),
      bx(3.2).toFixed(1) + "," + by(b20SouthY).toFixed(1),
      bx(3.2).toFixed(1) + "," + by(b20NorthY).toFixed(1),
      bx(0).toFixed(1) + "," + by(b20NorthY).toFixed(1)
    ].join(" ");
    var swingArc = "M " + bx(doorLatchX).toFixed(1) + " " + by(H).toFixed(1) +
      " A " + (28 * S).toFixed(1) + " " + (28 * S).toFixed(1) + " 0 0 1 " +
      bx(doorHingeX).toFixed(1) + " " + by(H + 28).toFixed(1);

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Bathroom Circuit 13 Ceiling and Attic JB-BATH Layout Across All 7 Boxes">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="20" text-anchor="middle" font-size="10.2" font-weight="800" fill="#0f172a">STEP 1 · CIRCUIT #13 ATTIC JB-BATH &amp; ALL 7 BATHROOM BOXES (Equal H & V scale · YELLOW 12/2)</text>' +
      '<text x="' + bx(W / 2).toFixed(1) + '" y="41" text-anchor="middle" font-size="8.4" font-weight="700" fill="#334155">← 72-1/8" Width (69-5/16" Tub Backer) · 82-1/8" Depth →</text>' +
      compassRoseSvg(572, 74) +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (66 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.6"/>' +
      '<rect x="' + bx(4).toFixed(1) + '" y="' + by(3.5).toFixed(1) + '" width="' + (58 * S).toFixed(1) + '" height="' + (25 * S).toFixed(1) + '" rx="18" fill="#e0f2fe" stroke="#38bdf8" stroke-width="1.1"/>' +
      '<rect x="' + bx(66).toFixed(1) + '" y="' + oy + '" width="' + (6.125 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 2"/>' +
      '<text x="' + bx(46).toFixed(1) + '" y="' + by(8.5).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#0369a1">Kohler 66"×32" Tub</text>' +
      '<rect x="' + (ox - 4).toFixed(1) + '" y="' + by(6).toFixed(1) + '" width="8" height="' + (24 * S).toFixed(1) + '" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>' +
      '<text x="' + (ox - 10).toFixed(1) + '" y="' + by(18).toFixed(1) + '" text-anchor="end" font-size="8.0" font-weight="700" fill="#0369a1">43" Window</text>' +
      '<rect x="' + bx(0.5).toFixed(1) + '" y="' + by(49).toFixed(1) + '" width="' + (17 * S).toFixed(1) + '" height="' + (18 * S).toFixed(1) + '" rx="7" fill="none" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="3 2"/>' +
      '<rect x="' + bx(W - 18).toFixed(1) + '" y="' + by(51).toFixed(1) + '" width="' + (17.5 * S).toFixed(1) + '" height="' + (15 * S).toFixed(1) + '" rx="5" fill="none" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="3 2"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorLatchX).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#ffffff" stroke-width="5"/>' +
      '<rect x="' + bx(doorHingeX - 5.25).toFixed(1) + '" y="' + (by(H) - 3).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="6" fill="#fde68a" stroke="#b45309" stroke-width="1"/>' +
      '<rect x="' + bx(doorLatchX).toFixed(1) + '" y="' + (by(H) - 3).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="6" fill="#fde68a" stroke="#b45309" stroke-width="1"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorHingeX).toFixed(1) + '" y2="' + by(H + 28).toFixed(1) + '" stroke="#15803d" stroke-width="3"/>' +
      '<path d="' + swingArc + '" fill="none" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 3"/>' +
      '<circle cx="' + bx(doorLatchX - 2).toFixed(1) + '" cy="' + by(H + 2).toFixed(1) + '" r="3.5" fill="#b45309"/>' +
      '<text x="' + bx(21.5).toFixed(1) + '" y="' + by(H + 15).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#166534">28" Outward Door (W Hinges)</text>' +
      '<rect x="' + (bx(50) - 9).toFixed(1) + '" y="' + by(jbDrawY).toFixed(1) + '" width="4.5" height="' + ((H + 16 - jbDrawY) * S).toFixed(1) + '" fill="#fed7aa" stroke="#c2410c" stroke-width="1"/>' +
      '<rect x="' + (bx(50) + 4.5).toFixed(1) + '" y="' + by(jbDrawY).toFixed(1) + '" width="4.5" height="' + ((H + 16 - jbDrawY) * S).toFixed(1) + '" fill="#fed7aa" stroke="#c2410c" stroke-width="1"/>' +
      '<text x="' + (bx(W) + 10).toFixed(1) + '" y="' + by(41).toFixed(1) + '" text-anchor="start" font-size="7.8" font-weight="800" fill="#9a3412">1×2 Wood Guards</text>' +
      '<text x="' + (bx(W) + 10).toFixed(1) + '" y="' + (by(41) + 10).toFixed(1) + '" text-anchor="start" font-size="7.2" font-weight="700" fill="#9a3412">(Joists only · 0 roof screws)</text>' +
      '<polyline class="u4-orth-route" points="' + hrPts + '" fill="none" stroke="#ca8a04" stroke-width="3.0" stroke-dasharray="7 3"/>' +
      '<polyline class="u4-orth-route" points="' + jbToBswPts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + jbToV1Pts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + jbToT1Pts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + jbToH1Pts + '" fill="none" stroke="#ea580c" stroke-width="2.2" stroke-dasharray="5 2.5"/>' +
      '<polyline class="u4-orth-route" points="' + fanPts + '" fill="none" stroke="#0284c7" stroke-width="2.3" stroke-dasharray="6 3"/>' +
      '<polyline class="u4-orth-route" points="' + bltPts + '" fill="none" stroke="#0f766e" stroke-width="2.3" stroke-dasharray="6 3"/>' +
      '<polyline class="u4-orth-route" points="' + b20Pts + '" fill="none" stroke="#b45309" stroke-width="2.1" stroke-dasharray="4 3"/>' +
      '<rect x="' + (bx(50) - 96).toFixed(1) + '" y="' + by(H + 22).toFixed(1) + '" width="192" height="24" rx="5" fill="#fef08a" stroke="#b45309" stroke-width="1.8"/>' +
      '<text x="' + bx(50).toFixed(1) + '" y="' + (by(H + 22) + 10).toFixed(1) + '" text-anchor="middle" font-size="7.7" font-weight="800" fill="#713f12">↑ FROM SUBPANEL #13 (BR120 20A)</text>' +
      '<text x="' + bx(50).toFixed(1) + '" y="' + (by(H + 22) + 19.5).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="700" fill="#92400e">~45 ft Attic Run (Hallway SE — Not in Bathroom)</text>' +
      '<g data-dev-id="JB-BATH">' +
      '<line x1="' + bx(jbX).toFixed(1) + '" y1="' + by(jbDrawY).toFixed(1) + '" x2="' + bx(36).toFixed(1) + '" y2="' + by(44).toFixed(1) + '" stroke="#b45309" stroke-width="1.4" stroke-dasharray="2 2"/>' +
      '<rect x="' + (bx(jbX) - 11.5).toFixed(1) + '" y="' + (by(jbDrawY) - 11.5).toFixed(1) + '" width="23" height="23" rx="2.5" fill="#fef08a" stroke="#b45309" stroke-width="2.5"/>' +
      '<circle cx="' + (bx(jbX) - 8).toFixed(1) + '" cy="' + (by(jbDrawY) - 8).toFixed(1) + '" r="1.5" fill="#78350f"/>' +
      '<circle cx="' + (bx(jbX) + 8).toFixed(1) + '" cy="' + (by(jbDrawY) + 8).toFixed(1) + '" r="1.5" fill="#78350f"/>' +
      '<line x1="' + (bx(jbX) - 7).toFixed(1) + '" y1="' + (by(jbDrawY) - 7).toFixed(1) + '" x2="' + (bx(jbX) + 7).toFixed(1) + '" y2="' + (by(jbDrawY) + 7).toFixed(1) + '" stroke="#92400e" stroke-width="1.6"/>' +
      '<line x1="' + (bx(jbX) + 7).toFixed(1) + '" y1="' + (by(jbDrawY) - 7).toFixed(1) + '" x2="' + (bx(jbX) - 7).toFixed(1) + '" y2="' + (by(jbDrawY) + 7).toFixed(1) + '" stroke="#92400e" stroke-width="1.6"/>' +
      '<rect x="' + (bx(jbX) - 76).toFixed(1) + '" y="' + (by(30.2) - 8.5).toFixed(1) + '" width="152" height="17" rx="4" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
      '<text x="' + bx(jbX).toFixed(1) + '" y="' + (by(30.2) + 3).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#713f12">JB-BATH · 36"E×44"S Attic (4-11/16")</text>' +
      '</g>' +
      '<g data-dev-id="BFAN"><rect x="' + (bx(fan.xIn) - 10).toFixed(1) + '" y="' + (by(fan.yIn) - 10).toFixed(1) + '" width="20" height="20" rx="3" fill="#0284c7" stroke="#ffffff" stroke-width="1.8"/>' +
      '<circle cx="' + bx(fan.xIn).toFixed(1) + '" cy="' + by(fan.yIn).toFixed(1) + '" r="6" fill="none" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + (bx(fan.xIn) + 14).toFixed(1) + '" y="' + (by(fan.yIn) + 3).toFixed(1) + '" font-size="8.2" font-weight="800" fill="#075985">BFAN (' + esc(fmtIn(fan.xIn)) + 'E × ' + esc(fmtIn(fan.yIn)) + 'S)</text></g>' +
      '<g data-dev-id="BLT"><circle cx="' + bx(blt.xIn).toFixed(1) + '" cy="' + by(blt.yIn).toFixed(1) + '" r="9.5" fill="#0f766e" stroke="#ffffff" stroke-width="2"/>' +
      '<rect x="' + (bx(blt.xIn) - 108).toFixed(1) + '" y="' + (by(blt.yIn) - 7).toFixed(1) + '" width="96" height="14" rx="3" fill="#ffffff" fill-opacity="0.96" stroke="#99f6e4" stroke-width="1"/>' +
      '<text x="' + (bx(blt.xIn) - 13).toFixed(1) + '" y="' + (by(blt.yIn) + 3).toFixed(1) + '" text-anchor="end" font-size="7.6" font-weight="800" fill="#115e59">BLT (' + esc(fmtIn(blt.xIn)) + 'E×' + esc(fmtIn(blt.yIn)) + 'S)</text></g>' +
      '<g data-dev-id="BSW"><rect x="' + (bx(bsw.xIn) - 12).toFixed(1) + '" y="' + (by(H) - 10).toFixed(1) + '" width="24" height="10" rx="2" fill="#0f766e"/>' +
      '<text x="' + bx(bsw.xIn + 2).toFixed(1) + '" y="' + (by(H) + 14).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#0f766e">BSW 2-Gang (' + esc(fmtIn(bsw.fromSeIn)) + ' W of SE)</text></g>' +
      '<g data-dev-id="V1"><rect x="' + (ox - 5).toFixed(1) + '" y="' + (by(v1Y) - 7).toFixed(1) + '" width="11" height="14" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.5"/>' +
      '<text x="' + (ox - 10).toFixed(1) + '" y="' + (by(v1Y) + 3).toFixed(1) + '" text-anchor="end" font-size="7.9" font-weight="800" fill="#1e3a8a">V1 GFCI (48" AFF)</text></g>' +
      '<g data-dev-id="B20-L"><circle cx="' + ox.toFixed(1) + '" cy="' + by(b20NorthY).toFixed(1) + '" r="5.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + (ox - 10).toFixed(1) + '" y="' + (by(b20NorthY) + 3).toFixed(1) + '" text-anchor="end" font-size="7.8" font-weight="800" fill="#7c2d12">Right Sconce (38")</text></g>' +
      '<g data-dev-id="B20-R"><circle cx="' + ox.toFixed(1) + '" cy="' + by(b20SouthY).toFixed(1) + '" r="5.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + (ox - 10).toFixed(1) + '" y="' + (by(b20SouthY) + 3).toFixed(1) + '" text-anchor="end" font-size="7.8" font-weight="800" fill="#7c2d12">Left Sconce (7-1/2")</text></g>' +
      '<g data-dev-id="T1"><rect x="' + (bx(W) - 6).toFixed(1) + '" y="' + (by(state.devs.T1.yIn) - 7).toFixed(1) + '" width="11" height="14" rx="2" fill="#1d4ed8" stroke="#ffffff" stroke-width="1.5"/>' +
      '<text x="' + (bx(W) + 10).toFixed(1) + '" y="' + (by(state.devs.T1.yIn) + 3).toFixed(1) + '" text-anchor="start" font-size="7.9" font-weight="800" fill="#1e3a8a">T1 GFCI (13" AFF)</text></g>' +
      '<g data-dev-id="H1"><rect x="' + (bx(65.0) - 9).toFixed(1) + '" y="' + by(H + 1).toFixed(1) + '" width="18" height="9" rx="2" fill="#ea580c" stroke="#ffffff" stroke-width="1.5"/>' +
      '<text x="' + (bx(W) + 10).toFixed(1) + '" y="' + (by(H + 4) + 3).toFixed(1) + '" text-anchor="start" font-size="7.6" font-weight="800" fill="#9a3412">H1 Hall Face L (____")</text></g>' +
      wirePillSvg(bx(39), by(21.5), "V1 LOAD -> BFAN · YELLOW 12/2 · 14 ft") +
      wirePillSvg(bx(36), by(55.0), "JB-BATH (5× 12/2): BSW + V1 + T1 + H1") +
      wirePillSvg(bx(36), by(64.5), "BSW: SW1 VACANCY->BLT · SW2->SCONCES") +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 8) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#b91c1c">0" AFF = LAID 12×24 FLOOR TILE · JB-BATH 4-11/16" (42 cu in) · ZERO 14/2 WIRE</text>' +
    '</svg></div>';
  }

  function buildStep2WestWallSvg() {
    var S = 4.2, ox = 78, oy = 42, W = 58.0, H = 96.0;
    var svgW = Math.round(ox + W * S + 150), svgH = Math.round(oy + H * S + 46);
    function wx(st) { return ox + st * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var v1 = state.devs.V1, bLeft = state.devs.B20R, bRight = state.devs.B20L;

    var v1LinePts = [wx(v1.stIn - 2).toFixed(1) + "," + oy.toFixed(1), wx(v1.stIn - 2).toFixed(1) + "," + wy(v1.affIn).toFixed(1)].join(" ");
    var v1LoadPts = [wx(v1.stIn + 2.5).toFixed(1) + "," + wy(v1.affIn).toFixed(1), wx(v1.stIn + 2.5).toFixed(1) + "," + oy.toFixed(1)].join(" ");
    var scPts = [
      wx(0).toFixed(1) + "," + wy(68).toFixed(1),
      wx(bLeft.stIn).toFixed(1) + "," + wy(68).toFixed(1),
      wx(bLeft.stIn).toFixed(1) + "," + wy(bLeft.affIn).toFixed(1),
      wx(bLeft.stIn).toFixed(1) + "," + wy(68).toFixed(1),
      wx(bRight.stIn).toFixed(1) + "," + wy(68).toFixed(1),
      wx(bRight.stIn).toFixed(1) + "," + wy(bRight.affIn).toFixed(1)
    ].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 Face-On West Sink Wall Electrical Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">WEST SINK WALL (Equal H & V scale) · ← SOUTH 0" Casing | CL 22-3/4" | NORTH Window →</text>' +
      compassRoseSvg(svgW - 34, 66) +
      '<rect x="' + (ox - 5.25 * S).toFixed(1) + '" y="' + wy(80).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="' + (80 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + wx(45.5).toFixed(1) + '" y="' + wy(82).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="' + (39 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>' +
      '<rect x="' + wx(50.75).toFixed(1) + '" y="' + wy(79).toFixed(1) + '" width="' + (7.25 * S).toFixed(1) + '" height="' + (36 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + (wx(58) + 8).toFixed(1) + '" y="' + wy(62).toFixed(1) + '" font-size="7.8" font-weight="700" fill="#0369a1">43" Window +</text>' +
      '<text x="' + (wx(58) + 8).toFixed(1) + '" y="' + (wy(62) + 10).toFixed(1) + '" font-size="7.5" font-weight="700" fill="#92400e">1×6 Pine Trim</text>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (45.5 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      [0, 14.3, 28.7, 43.0].map(function (sx) {
        return '<rect x="' + wx(sx).toFixed(1) + '" y="' + wy(39.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (32.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#94a3b8" stroke-width="0.9"/>';
      }).join("") +
      '<path d="M ' + wx(12.75).toFixed(1) + ' ' + wy(34).toFixed(1) + ' L ' + wx(32.75).toFixed(1) + ' ' + wy(34).toFixed(1) + ' L ' + wx(29.5).toFixed(1) + ' ' + wy(27).toFixed(1) + ' L ' + wx(25.5).toFixed(1) + ' ' + wy(0).toFixed(1) + ' L ' + wx(20.0).toFixed(1) + ' ' + wy(0).toFixed(1) + ' L ' + wx(16.0).toFixed(1) + ' ' + wy(27).toFixed(1) + ' Z" fill="rgba(224,242,254,0.55)" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4 2"/>' +
      '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(14).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="700" fill="#075985">Sink CL 22-3/4" (3-Bay 43" Wainscot)</text>' +
      '<rect x="' + wx(13.5).toFixed(1) + '" y="' + wy(74).toFixed(1) + '" width="' + (18.5 * S).toFixed(1) + '" height="' + (24 * S).toFixed(1) + '" fill="#fef3c7" stroke="#d97706" stroke-width="1.1" stroke-dasharray="3 2"/>' +
      '<rect x="' + wx(14.88).toFixed(1) + '" y="' + wy(73.62).toFixed(1) + '" width="' + (15.75 * S).toFixed(1) + '" height="' + (23.62 * S).toFixed(1) + '" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>' +
      '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(63).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#334155">B19 (15-3/4"×23-5/8")</text>' +
      '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(57).toFixed(1) + '" text-anchor="middle" font-size="7.1" font-weight="700" fill="#92400e">2×6 Backing 50"–74"</text>' +
      '<rect x="' + (wx(v1.stIn) - 44).toFixed(1) + '" y="' + (oy - 15).toFixed(1) + '" width="88" height="15" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
      '<text x="' + wx(v1.stIn).toFixed(1) + '" y="' + (oy - 4.5).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#713f12">JB-BATH (Attic)</text>' +
      '<polyline class="u4-orth-route" points="' + v1LinePts + '" fill="none" stroke="#ca8a04" stroke-width="2.6"/>' +
      '<polyline class="u4-orth-route" points="' + v1LoadPts + '" fill="none" stroke="#0284c7" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + scPts + '" fill="none" stroke="#eab308" stroke-width="2.4" stroke-dasharray="6 3"/>' +
      wirePillSvg(wx(26), wy(91), "JB-BATH -> V1 LINE · YELLOW 12/2 · 18 ft") +
      wirePillSvg(wx(26), wy(84), "V1 LOAD -> BFAN OVER TUB · YELLOW 12/2 · 14 ft") +
      wirePillSvg(wx(26), wy(77), "BSW SW2 -> LEFT (7-1/2\") -> RIGHT (38\") · 26 ft") +
      '<g data-dev-id="V1"><circle cx="' + wx(v1.stIn).toFixed(1) + '" cy="' + wy(v1.affIn).toFixed(1) + '" r="8.5" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (wx(v1.stIn) + 12).toFixed(1) + '" y="' + (wy(v1.affIn) + 3).toFixed(1) + '" font-size="8.1" font-weight="800" fill="#1e3a8a">V1 GFCI (' + esc(fmtIn(v1.stIn)) + ' · ' + esc(shortTapeH(v1.affIn)) + ')</text></g>' +
      '<g data-dev-id="B20-R"><circle cx="' + wx(bLeft.stIn).toFixed(1) + '" cy="' + wy(bLeft.affIn).toFixed(1) + '" r="8" fill="#b45309" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + wx(bLeft.stIn).toFixed(1) + '" y="' + (wy(bLeft.affIn) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#7c2d12">Left (' + esc(fmtIn(bLeft.stIn)) + ')</text></g>' +
      '<g data-dev-id="B20-L"><circle cx="' + wx(bRight.stIn).toFixed(1) + '" cy="' + wy(bRight.affIn).toFixed(1) + '" r="8" fill="#b45309" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + wx(bRight.stIn + 2).toFixed(1) + '" y="' + (wy(bRight.affIn) + 18).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#7c2d12">Right (' + esc(fmtIn(bRight.stIn)) + ' · ' + esc(shortTapeH(bRight.affIn)) + ')</text></g>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.0" font-weight="800" fill="#b91c1c">← SW 1×6 Door Casing = Tape 0"</text>' +
      '<text x="' + wx(45.5).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.0" font-weight="700" fill="#334155">45-1/2" Sill / 35" Wet Stop →</text>' +
    '</svg></div>';
  }

  function buildStep3EastWallSvg() {
    var S = 4.2, ox = 86, oy = 42, W = 57.125, H = 96.0;
    var svgW = Math.round(ox + W * S + 110), svgH = Math.round(oy + H * S + 46);
    function ex(yFromN) { return ox + (yFromN - 25.0) * S; }
    function ey(aff) { return oy + (H - aff) * S; }
    var t1 = state.devs.T1;
    var t1Pts = [ex(t1.yIn).toFixed(1) + "," + oy.toFixed(1), ex(t1.yIn).toFixed(1) + "," + ey(t1.affIn).toFixed(1)].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 3 Face-On East Toilet Wall T1 Dedicated Leg">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">EAST TOILET WALL (Equal H & V scale · 1-5/8" Furred) · ← N 35" Tile Stop | S 82-1/8" →</text>' +
      compassRoseSvg(svgW - 34, 66) +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ex(25).toFixed(1) + '" y="' + ey(93.25).toFixed(1) + '" width="' + (10 * S).toFixed(1) + '" height="' + (71.25 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>' +
      '<rect x="' + ex(25).toFixed(1) + '" y="' + ey(22).toFixed(1) + '" width="' + (8 * S).toFixed(1) + '" height="' + (22 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#475569" stroke-width="1.4"/>' +
      '<line x1="' + ex(32).toFixed(1) + '" y1="' + ey(80.25).toFixed(1) + '" x2="' + ex(32).toFixed(1) + '" y2="' + ey(22).toFixed(1) + '" stroke="#0369a1" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<text x="' + ex(30).toFixed(1) + '" y="' + ey(85).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369a1">32" Glass</text>' +
      '<rect x="' + ex(35).toFixed(1) + '" y="' + ey(43).toFixed(1) + '" width="' + (47.125 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      [35.0, 49.875, 64.75, 79.625].map(function (sy) {
        return '<rect x="' + ex(sy).toFixed(1) + '" y="' + ey(39.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (32.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#94a3b8" stroke-width="0.9"/>';
      }).join("") +
      '<rect x="' + ex(50.0625).toFixed(1) + '" y="' + ey(30).toFixed(1) + '" width="' + (17 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + ex(58.5625).toFixed(1) + '" y="' + ey(16).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#075985">10" WC (CL 58-9/16" S)</text>' +
      '<rect x="' + (ex(t1.yIn) - 44).toFixed(1) + '" y="' + (oy - 15).toFixed(1) + '" width="88" height="15" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
      '<text x="' + ex(t1.yIn).toFixed(1) + '" y="' + (oy - 4.5).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#713f12">JB-BATH (Attic)</text>' +
      '<polyline class="u4-orth-route" points="' + t1Pts + '" fill="none" stroke="#ca8a04" stroke-width="2.8"/>' +
      wirePillSvg(ex(58), ey(68), "JB-BATH (ATTIC) -> T1 · YELLOW 12/2 · 22 ft") +
      wirePillSvg(ex(58), ey(56), "T1 LINE-ONLY · TAG \"T1 BIDET 12/2 — SPARE #19\"") +
      '<g data-dev-id="T1"><rect x="' + (ex(t1.yIn) - 6.5).toFixed(1) + '" y="' + (ey(t1.affIn) - 9.5).toFixed(1) + '" width="13" height="19" rx="3" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (ex(t1.yIn) - 10).toFixed(1) + '" y="' + (ey(t1.affIn) + 3.5).toFixed(1) + '" text-anchor="end" font-size="8.2" font-weight="800" fill="#1e3a8a">T1 GFCI (' + esc(fmtIn(t1.yIn)) + ' S · ' + esc(shortTapeH(t1.affIn)) + ')</text></g>' +
      '<text x="' + ex(35).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="8.8" font-weight="800" fill="#0f766e">← 35" Bullnose Stop (&gt;36" Clear to T1)</text>' +
      '<text x="' + ex(82.125).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="8.8" font-weight="800" fill="#334155">SE Corner (82-1/8" S) →</text>' +
    '</svg></div>';
  }

  function buildStep4SouthWallSvg() {
    var S = 4.2, ox = 72, oy = 42, W = 72.125, H = 96.0;
    var svgW = Math.round(ox * 2 + W * S + 36), svgH = Math.round(oy + H * S + 46);
    function sx(xFromW) { return ox + (W - xFromW) * S; }
    function sy(aff) { return oy + (H - aff) * S; }
    var bsw = state.devs.BSW;
    var doorEastLatchX = 34.25, doorWestHingeX = 6.25;
    var feedPts = [sx(bsw.xIn - 2).toFixed(1) + "," + oy.toFixed(1), sx(bsw.xIn - 2).toFixed(1) + "," + sy(bsw.affIn).toFixed(1)].join(" ");
    var bltLegPts = [sx(bsw.xIn).toFixed(1) + "," + sy(bsw.affIn).toFixed(1), sx(bsw.xIn).toFixed(1) + "," + oy.toFixed(1)].join(" ");
    var b20LegPts = [sx(bsw.xIn + 2).toFixed(1) + "," + sy(bsw.affIn).toFixed(1), sx(bsw.xIn + 2).toFixed(1) + "," + oy.toFixed(1)].join(" ");
    var h1X = 64.5;
    var h1LegPts = [sx(h1X).toFixed(1) + "," + sy(4.75).toFixed(1), sx(h1X).toFixed(1) + "," + oy.toFixed(1)].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 4 Face-On South Door Wall BSW 2-Gang Switch on East Pier">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">SOUTH DOOR WALL (72-1/8" · Equal H & V scale) · ← EAST SE 0" (32-5/8" Pier) | WEST SW →</text>' +
      compassRoseSvg(svgW - 32, 66) +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + (sx(bsw.xIn) - 44).toFixed(1) + '" y="' + (oy - 15).toFixed(1) + '" width="88" height="15" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="1.6"/>' +
      '<text x="' + sx(bsw.xIn).toFixed(1) + '" y="' + (oy - 4.5).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#713f12">JB-BATH (Attic)</text>' +
      '<rect x="' + ox + '" y="' + sy(43).toFixed(1) + '" width="' + (32.625 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      [0, 15.0625, 30.125].map(function (px) {
        return '<rect x="' + (ox + px * S).toFixed(1) + '" y="' + sy(39.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (32.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#94a3b8" stroke-width="0.9"/>';
      }).join("") +
      '<text x="' + (ox + 16.3125 * S).toFixed(1) + '" y="' + sy(16).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="700" fill="#475569">32-5/8" East Pier (2 Bays)</text>' +
      '<rect x="' + (ox + 32.625 * S).toFixed(1) + '" y="' + sy(85.25).toFixed(1) + '" width="' + (38.5 * S).toFixed(1) + '" height="' + (85.25 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>' +
      '<rect x="' + sx(doorEastLatchX).toFixed(1) + '" y="' + sy(80).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (80 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<text x="' + sx(20.25).toFixed(1) + '" y="' + sy(66).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#92400e">1×6 (5-1/4") Door Casing</text>' +
      '<polyline points="' + sx(doorWestHingeX).toFixed(1) + ',' + sy(78).toFixed(1) + ' ' + sx(doorEastLatchX).toFixed(1) + ',' + sy(36).toFixed(1) + ' ' + sx(doorWestHingeX).toFixed(1) + ',' + sy(2).toFixed(1) + '" fill="none" stroke="#15803d" stroke-width="1.4" stroke-dasharray="5 3"/>' +
      '<circle cx="' + (sx(doorEastLatchX) + 10).toFixed(1) + '" cy="' + sy(36).toFixed(1) + '" r="4.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + sx(20.25).toFixed(1) + '" y="' + sy(52).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#166534">28" Outward Door</text>' +
      '<text x="' + sx(20.25).toFixed(1) + '" y="' + sy(43).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="700" fill="#166534">Knob Left (E) · Hinges Right (W)</text>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(70).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(42).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(14).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<polyline class="u4-orth-route" points="' + feedPts + '" fill="none" stroke="#ca8a04" stroke-width="2.8"/>' +
      '<polyline class="u4-orth-route" points="' + bltLegPts + '" fill="none" stroke="#eab308" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + b20LegPts + '" fill="none" stroke="#d97706" stroke-width="2.2" stroke-dasharray="4 3"/>' +
      '<polyline class="u4-orth-route" points="' + h1LegPts + '" fill="none" stroke="#ea580c" stroke-width="2.4" stroke-dasharray="5 2.5"/>' +
      wirePillSvg(sx(47), sy(91), "JB-BATH -> BSW (16') + H1 FACE L (16') · 12/2") +
      wirePillSvg(sx(47), sy(84), "SW1 VACANCY -> BLT (16') · SW2 -> SCONCES (26')") +
      wirePillSvg(sx(47), sy(77), "GATE: WIRE H1 IN 9-1/2\" HALL BASE BEFORE WALL CLOSES") +
      '<rect x="' + (sx(70.5)).toFixed(1) + '" y="' + sy(9.5).toFixed(1) + '" width="' + (34.0 * S).toFixed(1) + '" height="' + (9.5 * S).toFixed(1) + '" fill="#fff7ed" fill-opacity="0.38" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="4 2"/>' +
      '<g data-dev-id="BSW"><rect x="' + (sx(bsw.xIn) - 13).toFixed(1) + '" y="' + (sy(bsw.affIn) - 9).toFixed(1) + '" width="26" height="18" rx="4" fill="#0f766e" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + sx(bsw.xIn).toFixed(1) + '" y="' + sy(56.5).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#115e59">BSW 2-Gang (' + esc(fmtIn(bsw.fromSeIn)) + ' W of SE · ' + esc(shortTapeH(bsw.affIn)) + ')</text></g>' +
      '<g data-dev-id="H1"><rect x="' + (sx(h1X) - 11).toFixed(1) + '" y="' + (sy(4.75) - 6).toFixed(1) + '" width="22" height="12" rx="3" fill="#fff7ed" stroke="#ea580c" stroke-width="2" stroke-dasharray="3 1.5"/>' +
      '<text x="' + (sx(h1X) + 14).toFixed(1) + '" y="' + (sy(4.75) + 3).toFixed(1) + '" text-anchor="start" font-size="7.6" font-weight="800" fill="#9a3412">H1 in 9-1/2" Hall Base (____")</text></g>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.0" font-weight="800" fill="#b91c1c">← SE Corner = Tape 0" (' + esc(fmtIn(bsw.fromSeIn)) + ' to BSW)</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.0" font-weight="700" fill="#334155">SW Corner (West Hinges) →</text>' +
    '</svg></div>';
  }

  function getSteps() {
    var fan = state.devs.BFAN, blt = state.devs.BLT, bsw = state.devs.BSW;
    var v1 = state.devs.V1, br = state.devs.B20R, bl = state.devs.B20L, t1 = state.devs.T1;
    return [
      {
        num: 1,
        pillEn: "1. Ceiling & Attic",
        pillEs: "1. Techo y Ático",
        pillRu: "1. Потолок и чердак",
        badgeEn: "Step 1 of 4 · Ceiling & Attic",
        badgeEs: "Paso 1 de 4 · Techo y Ático",
        badgeRu: "Шаг 1 из 4 · Потолок и чердак",
        titleEn: "Mount Attic Box JB-BATH, Tub Fan & Ceiling Light",
        titleEs: "Instala Caja JB-BATH, Extractor y Luz de Techo",
        titleRu: "Установите JB-BATH, вытяжку и потолочный свет",
        svgFn: buildStep1CeilingSvg,
        whereEn: "Open ceiling (North = tub 0\", West = window 0\"). YELLOW 12/2 only.",
        whereEs: "Trabaja en techo abierto (Norte = tina 0\", Oeste = ventana 0\"). Usa solo AMARILLO 12/2.",
        whereRu: "Работайте на открытом потолке (Север = ванна 0\", Запад = окно 0\"). Везде только ЖЁЛТЫЙ 12/2 (20А).",
        grabRows: [
          {
            key: t("Attic Box (JB-BATH)", "Caja en Ático (JB-BATH)", "Коробка чердака (JB-BATH)"),
            val: t("4-11/16\" metal box, blank cover, 3/8\" clamps & ground pigtail", "Caja metálica profunda 4-11/16\" con tapa ciega, conectores 3/8\" y cola a tierra", "Металлическая коробка 4-11/16\" с крышкой и поводком земли"),
            tag: "1 box"
          },
          {
            key: t("Attic Wago Splices", "Empalmes Wago en Ático", "Клеммы Wago чердака"),
            val: t("4× Wago 221-415 + 6\" #12 ground jumper (joins feed to BSW, V1, T1 & Hall H1)", "4× Wago 221-415 + puente tierra #12 de 6\" (une a BSW, V1, T1 y Pasillo H1)", "4× Wago 221-415 + перемычка земли #12 6\" (к BSW, V1, T1 и коридору H1)"),
            tag: "4× 221-415"
          },
          {
            key: t("YELLOW 12/2 Runs", "Tramos Techo AMARILLO 12/2", "Потолок ЖЁЛТЫЙ 12/2"),
            val: t("Subpanel (45 ft) · Tub fan BFAN (14 ft) · Ceiling BLT (16 ft)", "Alimentación (45 pies) · Extractor BFAN de V1 LOAD (14 pies) · Luz BLT (16 pies)", "Ввод от щита (45 фут) · Вытяжка BFAN от V1 LOAD (14 фут) · Свет BLT (16 фут)"),
            tag: "20A 12/2"
          },
          {
            key: t("1×2 Cable Guard Strips", "Listones 1×2 en Ático", "Бруски 1×2 на чердаке"),
            val: t("Ordinary 1×2 furring lumber alongside cables (at least cable height, zero roof screws)", "Listones 1×2 junto a cables en ático (altura igual o mayor al cable, cero tornillos al techo)", "Рейки 1×2 вдоль кабелей чердака (не ниже кабеля, без саморезов в кровлю)"),
            tag: "1×2 wood"
          }
        ],
        actions: [
          {
            id: "e1a",
            en: "Install JB-BATH (~36\" E × 44\" S, 1-1/2\" below roof) and screw 1×2 wood cable guards to joists.",
            es: "Instalar caja metálica JB-BATH (~36\" E × 44\" S, 1-1/2\" bajo techo) y fijar listones 1×2 sobre las vigas.",
            ru: "Закрепите коробку JB-BATH (1-1/2\" ниже кровли) и защитные бруски 1×2 по балкам."
          },
          {
            id: "e1b",
            en: "Pull 45 ft YELLOW 12/2 to JB-BATH and splice BSW, V1, T1 & Hall H1 in 4× Wago 221-415.",
            es: "Tender 45 pies AMARILLO 12/2 a JB-BATH y unir BSW, V1, T1 y Pasillo H1 con 4× Wago 221-415.",
            ru: "Протяните 45 фут ЖЁЛТЫЙ 12/2 в JB-BATH и соедините BSW, V1, T1 и H1 через 4× Wago 221-415."
          },
          {
            id: "e1c",
            en: "Install tub fan BFAN at " + fmtIn(fan.xIn) + " E × " + fmtIn(fan.yIn) + " S and pull 14 ft YELLOW 12/2 to V1 LOAD.",
            es: "Instala extractor BFAN en " + fmtIn(fan.xIn) + " E × " + fmtIn(fan.yIn) + " S y tiende 14 pies AMARILLO 12/2 a V1 LOAD.",
            ru: "Установите вытяжку BFAN и протяните 14 фут ЖЁЛТЫЙ 12/2 к V1 LOAD."
          },
          {
            id: "e1d",
            en: "Install ceiling box BLT at " + fmtIn(blt.xIn) + " E × " + fmtIn(blt.yIn) + " S and pull 16 ft YELLOW 12/2 to BSW Switch 1.",
            es: "Instala caja de techo BLT en " + fmtIn(blt.xIn) + " E × " + fmtIn(blt.yIn) + " S y tiende 16 pies AMARILLO 12/2 a BSW 1.",
            ru: "Установите коробку BLT и протяните 16 фут ЖЁЛТЫЙ 12/2 к BSW 1."
          }
        ],
        guardEn: "Strip wires 7/16\" to Wago stop, screw 1×2 guards into joists only, and use zero White 14/2 wire.",
        guardEs: "Pela cables 7/16\" al tope Wago, fija listones 1×2 solo a vigas y usa cero cable blanco 14/2.",
        guardRu: "Зачищайте жилы на 11 мм до упора Wago и не используйте белый кабель 14/2.",
        checkEn: "JB-BATH plus 1×2 guards, tub fan, and ceiling light installed in YELLOW 12/2.",
        checkEs: "JB-BATH con listones 1×2, extractor y luz de techo instalados en AMARILLO 12/2.",
        checkRu: "JB-BATH, BFAN и BLT установлены, заземлены и подписаны жёлтым кабелем 12/2."
      },
      {
        num: 2,
        pillEn: "2. West Sink Wall",
        pillEs: "2. Muro Oeste",
        pillRu: "2. Западная стена",
        badgeEn: "Step 2 of 4 · West Sink Wall (Centerline 22-3/4\")",
        badgeEs: "Paso 2 de 4 · Muro Oeste de Lavabo (Eje 22-3/4\")",
        badgeRu: "Шаг 2 из 4 · Западная стена раковины (Ось 22-3/4\")",
        titleEn: "Mount Vanity GFCI V1 & Both Sconce Boxes",
        titleEs: "Instala Contacto GFCI V1 y las 2 Cajas de Arbotantes",
        titleRu: "Установите розетку УЗО V1 и 2 коробки бра",
        svgFn: buildStep2WestWallSvg,
        whereEn: "Face WEST toward the sink wall — hook Tape 0\" on the left (SW door casing); vanity centerline is 22-3/4\".",
        whereEs: "Mira al OESTE frente al lavabo — engancha Cinta 0\" a la izquierda (marco puerta SO); el eje es 22-3/4\".",
        whereRu: "Встаньте лицом на ЗАПАД к раковине — рулетка 0\" слева у наличника двери; ось — 22-3/4\".",
        grabRows: [
          {
            key: t("Vanity GFCI (V1 · YELLOW 12/2)", "Contacto GFCI (V1 · AMARILLO 12/2)", "Розетка УЗО (V1 · ЖЁЛТЫЙ 12/2)"),
            val: t("Deep 1-gang + 1/2\" ring + 20A Slim GFCI (LINE from attic, LOAD to tub fan)", "Caja profunda + anillo 1/2\" + GFCI 20A (LINE de ático, LOAD a extractor)", "Глубокая коробка + кольцо 1/2\" + УЗО 20А (LINE ввод, LOAD вытяжка)"),
            tag: "18 ft"
          },
          {
            key: t("2 Sconce Boxes (Left & Right)", "2 Cajas Arbotantes (Izq. y Der.)", "2 коробки бра (лев. и прав.)"),
            val: t("4\"×1-1/2\" metal octagon boxes (zero shallow pancake boxes) + ground pigtails", "Cajas octagonales metálicas 4\"×1-1/2\" (cero cajas planas) + colas a tierra", "Металлические восьмигранные 4\"×1-1/2\" (без плоских коробок)"),
            tag: "26 ft"
          },
          {
            key: t("Mirror Wood Backing", "Refuerzo para Botiquín", "Закладная зеркала"),
            val: t("Flat 2×6 blocking at 50\"–74\" high between sconces for cabinet B19", "Refuerzo plano 2×6 de 50\"–74\" entre arbotantes para botiquín B19", "Брус 2×6 на 50\"–74\" между бра под навесной шкаф B19"),
            tag: "2×6 wood"
          }
        ],
        actions: [
          {
            id: "e2a",
            en: "Install deep box V1 + 1/2\" ring at " + fmtIn(v1.stIn) + " from SW casing, " + shortTapeH(v1.affIn) + " (above 43\" wainscot cap).",
            es: "Instala caja profunda V1 + anillo 1/2\" a " + fmtIn(v1.stIn) + " del marco SO y " + shortTapeH(v1.affIn) + " (arriba del lambrín 43\").",
            ru: "Установите глубокую коробку V1 с кольцом 1/2\" в " + fmtIn(v1.stIn) + " от наличника на высоте " + shortTapeH(v1.affIn) + "."
          },
          {
            id: "e2b",
            en: "Connect JB-BATH YELLOW 12/2 (18 ft) on V1 LINE, tub fan BFAN (14 ft) on V1 LOAD, and grounds in a 3-port Wago.",
            es: "Conectar AMARILLO 12/2 de JB-BATH en V1 LINE, extractor BFAN en V1 LOAD y tierras en un Wago de 3 puertos.",
            ru: "Подключите ввод JB-BATH на V1 LINE, вытяжку BFAN на V1 LOAD, земли — в клемму Wago."
          },
          {
            id: "e2c",
            en: "Install 4\"×1-1/2\" metal octagon boxes for left sconce (" + fmtIn(br.stIn) + ") and right sconce (" + fmtIn(bl.stIn) + ") at " + shortTapeH(br.affIn) + ".",
            es: "Instala cajas octagonales 4\"×1-1/2\" para arbotante izq. (" + fmtIn(br.stIn) + ") y der. (" + fmtIn(bl.stIn) + ") a " + shortTapeH(br.affIn) + ".",
            ru: "Установите коробки 4\"×1-1/2\" для левого (" + fmtIn(br.stIn) + ") и правого (" + fmtIn(bl.stIn) + ") бра на " + shortTapeH(br.affIn) + "."
          },
          {
            id: "e2d",
            en: "Pull 26 ft YELLOW 12/2 from BSW Switch 2 through left sconce (" + fmtIn(br.stIn) + ") over to right sconce (" + fmtIn(bl.stIn) + ").",
            es: "Tender 26 pies AMARILLO 12/2 desde BSW 2 pasando por el arbotante izq. (" + fmtIn(br.stIn) + ") al der. (" + fmtIn(bl.stIn) + ").",
            ru: "Протяните 26 фут ЖЁЛТЫЙ 12/2 от BSW 2 через левое бра (" + fmtIn(br.stIn) + ") к правому (" + fmtIn(bl.stIn) + ")."
          }
        ],
        guardEn: "Never use shallow 1/2\" pancake boxes on #12 wire, and keep sconces off V1 LOAD (only the tub fan uses V1 LOAD).",
        guardEs: "Jamás uses cajas planas de 1/2\" con cable #12, y deja los arbotantes fuera de V1 LOAD (solo BFAN va en LOAD).",
        guardRu: "Не ставьте плоские коробки 1/2\" на кабель #12 и подключайте к V1 LOAD только вытяжку BFAN.",
        checkEn: "West wall V1 GFCI and both octagon sconce boxes are mounted, grounded, and wired in YELLOW 12/2.",
        checkEs: "Contacto V1 y ambas cajas octagonales instalados, aterrizados y cableados en AMARILLO 12/2.",
        checkRu: "Коробка V1 и обе коробки бра установлены, заземлены и разведены ЖЁЛТЫМ 12/2."
      },
      {
        num: 3,
        pillEn: "3. East Toilet Wall",
        pillEs: "3. Muro Este",
        pillRu: "3. Восточная стена",
        badgeEn: "Step 3 of 4 · East Toilet Wall",
        badgeEs: "Paso 3 de 4 · Muro Este de Inodoro",
        badgeRu: "Шаг 3 из 4 · Восточная стена унитаза",
        titleEn: "Pull Dedicated YELLOW 12/2 Leg for Bidet Outlet T1",
        titleEs: "Tiende Cable Propio AMARILLO 12/2 para Contacto Bidet T1",
        titleRu: "Протяните отдельную линию ЖЁЛТЫЙ 12/2 для розетки биде T1",
        svgFn: buildStep3EastWallSvg,
        whereEn: "Face EAST toward the toilet wall (Left = 35\" tile stop, Right = SE corner at 82-1/8\"). Measure South from the North tub wall.",
        whereEs: "Mira al ESTE frente al inodoro (Izquierda = tope azulejo 35\", Derecha = esquina SE 82-1/8\"). Mide desde el Muro Norte.",
        whereRu: "Встаньте лицом на ВОСТОК к унитазу (слева — край плитки 35\", справа — ЮВ угол 82-1/8\").",
        grabRows: [
          {
            key: t("Dedicated Bidet Run (YELLOW 12/2)", "Ramal Propio Bidet (AMARILLO 12/2)", "Линия биде (ЖЁЛТЫЙ 12/2)"),
            val: t("Runs straight up furred East wall into attic box JB-BATH (Spare #19 ready)", "Sube directo por el muro Este engrosado hasta JB-BATH (listo para Reserva #19)", "Прямо вверх по стене в коробку JB-BATH (под резерв #19)"),
            tag: "22 ft"
          },
          {
            key: t("Vertical Box & GFCI (T1)", "Caja Vertical y GFCI (T1)", "Вертикальная коробка T1"),
            val: t("Deep 1-gang box + 20A Slim GFCI on LINE clamps only (leave LOAD taped)", "Caja profunda + GFCI 20A solo en placas LINE (dejar cinta en LOAD)", "Глубокая коробка + УЗО 20А только на LINE (LOAD заклеен)"),
            tag: "LINE only"
          }
        ],
        actions: [
          {
            id: "e3a",
            en: "Check the 1-5/8\" East wall furring depth first so T1 sits flush with finished 1/2\" drywall and wainscot.",
            es: "Revisa primero el engrosado de 1-5/8\" para que la caja T1 quede al ras del yeso 1/2\" y el lambrín.",
            ru: "Сначала проверьте обрешётку 1-5/8\", чтобы коробка T1 встала заподлицо с чистовой обшивкой."
          },
          {
            id: "e3b",
            en: "Install vertical box T1 at " + fmtIn(t1.yIn) + " South of North wall, " + shortTapeH(t1.affIn) + " (more than 36\" past tub).",
            es: "Instala caja vertical T1 a " + fmtIn(t1.yIn) + " Sur del Muro Norte y " + shortTapeH(t1.affIn) + " (a más de 36\" de la tina).",
            ru: "Установите вертикальную коробку T1 в " + fmtIn(t1.yIn) + " от северной стены на " + shortTapeH(t1.affIn) + "."
          },
          {
            id: "e3c",
            en: "Pull one unbroken 22 ft YELLOW 12/2 leg from T1 straight up to attic box JB-BATH before hanging board.",
            es: "Tender un tramo continuo de 22 pies AMARILLO 12/2 de T1 directo a JB-BATH antes de cerrar el muro.",
            ru: "Протяните цельную ветку 22 фут ЖЁЛТЫЙ 12/2 от T1 прямо в JB-BATH до зашивки стены."
          },
          {
            id: "e3d",
            en: "Mark the attic end 'T1 BIDET 12/2 — SPARE 19 READY' and land T1 strictly on LINE screw clamps.",
            es: "Marcar etiqueta en ático 'T1 BIDET 12/2 — SPARE 19 READY' y conecta T1 únicamente en placas LINE.",
            ru: "Подпишите конец в JB-BATH «T1 BIDET 12/2» и подключите T1 строго на клеммы LINE."
          }
        ],
        guardEn: "Keep T1 more than 36\" from the tub rim, and never daisy-chain T1 off V1 so Spare #19 stays easy to split later.",
        guardEs: "Mantén T1 a más de 36\" de la tina y jamás puentées T1 desde V1 para dejar lista la Reserva #19.",
        guardRu: "Держите T1 далее 36\" от ванны и ведите отдельной линией в JB-BATH без шлейфа от V1.",
        checkEn: "T1 is mounted at " + fmtIn(t1.yIn) + " S with its own YELLOW 12/2 leg labeled inside JB-BATH.",
        checkEs: "T1 fijo en " + fmtIn(t1.yIn) + " S con su ramal propio AMARILLO 12/2 etiquetado en JB-BATH.",
        checkRu: "Коробка T1 закреплена, отдельная ветка ЖЁЛТЫЙ 12/2 подписана в JB-BATH."
      },
      {
        num: 4,
        pillEn: "4. South & Hall H1",
        pillEs: "4. Sur y Pasillo H1",
        pillRu: "4. Юг и коридор H1",
        badgeEn: "Step 4 of 4 · South BSW & Hallway H1",
        badgeEs: "Paso 4 de 4 · Sur BSW y Pasillo H1",
        badgeRu: "Шаг 4 из 4 · Южная стена BSW и розетка коридора H1",
        titleEn: "Wire Switch Box BSW & Hallway Baseboard H1",
        titleEs: "Conecta Caja BSW y Rodapié de Pasillo H1",
        titleRu: "Подключите BSW и розетку коридора H1 до зашивки стены",
        svgFn: buildStep4SouthWallSvg,
        whereEn: "Face SOUTH at the 28\" door (Left = SE 0\"). Hallway sits behind this wall.",
        whereEs: "Mira al SUR frente a la puerta de 28\" (Izquierda = SE 0\").",
        whereRu: "Встаньте лицом на ЮГ к двери 28\" (слева ЮВ угол 0\"). Коридор Face L находится за этой открытой стеной.",
        grabRows: [
          {
            key: t("Switch Box BSW", "Caja Doble BSW", "Двойная коробка BSW"),
            val: t("Deep 2-gang + 1/2\" ring at " + fmtIn(bsw.fromSeIn) + " from SE, " + shortTapeH(bsw.affIn), "Caja doble + anillo 1/2\" a " + fmtIn(bsw.fromSeIn) + " de SE, " + shortTapeH(bsw.affIn), "Глубокая двойная + кольцо 1/2\" в " + fmtIn(bsw.fromSeIn) + " от ЮВ (только ВКЛ/ВЫКЛ)"),
            tag: "16 ft 12/2"
          },
          {
            key: t("Two ON/OFF Switches", "Dos Apagadores ON/OFF", "Два выключателя ВКЛ/ВЫКЛ"),
            val: t("Sw 1: manual-ON vacancy (BLT) · Sw 2: plain ON/OFF (sconces)", "Mód. 1: sensor vacancia (BLT) · Mód. 2: ON/OFF (arbotantes)", "Пост 1: датчик присутствия (потолок) · Пост 2: клавишный ВКЛ/ВЫКЛ (бра)"),
            tag: "ON/OFF"
          },
          {
            key: t("Hallway Baseboard H1", "Pasillo Rodapié H1", "Розетка коридора H1 (Face L)"),
            val: t("Horizontal 1-gang IN unset 9-1/2\" baseboard (____\") + 20A TR", "Caja horizontal EN rodapié 9-1/2\" sin poner (____\") + 20A TR", "Горизонтальная коробка В неустановленном плинтусе 9-1/2\" (привязка ____\") + розетка TR"),
            tag: "16 ft 12/2"
          },
          {
            key: t("Wago 221 Levers", "Palancas Wago 221", "Клеммы Wago в BSW"),
            val: t("Strip 7/16\" — 3-port hot, 2-port switch legs, 5-port N & G", "Pelar 7/16\" — 3p fase, 2p regresos, 5p neutros y tierras", "Зачистка 11 мм — 3 порта фаза, 2 порта выходы, 5 портов нули и земля"),
            tag: "Wago 221"
          }
        ],
        actions: [
          {
            id: "e4a",
            en: "Check 28\" door swing and mount 2-gang BSW at " + fmtIn(bsw.fromSeIn) + " from SE, " + shortTapeH(bsw.affIn) + ".",
            es: "Revisa puerta de 28\" y fija caja BSW a " + fmtIn(bsw.fromSeIn) + " de SE, " + shortTapeH(bsw.affIn) + ".",
            ru: "Проверьте петли двери на Западе и ручку на Востоке, закрепите BSW в " + fmtIn(bsw.fromSeIn) + " от ЮВ на " + shortTapeH(bsw.affIn) + "."
          },
          {
            id: "e4b",
            en: "Pull 16 ft YELLOW 12/2 from JB-BATH to BSW; wire Sw 1 vacancy (BLT) + Sw 2 ON/OFF (sconces).",
            es: "Tiende 16 pies AMARILLO 12/2 a BSW; conecta Mód. 1 vacancia (BLT) + Mód. 2 ON/OFF (arbotantes).",
            ru: "Заведите 16 фут ЖЁЛТЫЙ 12/2 в BSW и подключите Пост 1 с датчиком (BLT) + Пост 2 клавишный (бра)."
          },
          {
            id: "e4c",
            en: "Mount horizontal H1 IN unset 9-1/2\" hallway baseboard (Face L, ____\") before closing wall or setting base.",
            es: "Monta H1 horizontal EN rodapié 9-1/2\" sin poner (Cara L, ____\") antes de cerrar muro o fijar rodapié.",
            ru: "Установите горизонтальную коробку H1 В плинтусе 9-1/2\" со стороны коридора Face L (запишите ____\") до зашивки стены и установки плинтуса."
          },
          {
            id: "e4d",
            en: "Pull 16 ft YELLOW 12/2 from H1 up open studs to JB-BATH and add nail plates.",
            es: "Sube 16 pies AMARILLO 12/2 de H1 por postes abiertos a JB-BATH y pon placas.",
            ru: "Поднимите 16 фут ЖЁЛТЫЙ 12/2 от H1 по открытым стойкам в JB-BATH, поставьте пластины и запишите замеры."
          }
        ],
        guardEn: "Wire H1 to JB-BATH before closing wall or setting baseboard; keep lights off GFCI LOAD.",
        guardEs: "Sube H1 a JB-BATH antes de cerrar muro o fijar rodapié; deja luces fuera de GFCI LOAD.",
        guardRu: "Не зашивайте открытую стену ванной до подъёма H1 в JB-BATH и не сажайте выключатели на УЗО LOAD.",
        checkEn: "All 7 Bath boxes + Hallway H1 wired in YELLOW 12/2 to JB-BATH.",
        checkEs: "Las 7 cajas + Pasillo H1 cableadas en AMARILLO 12/2 a JB-BATH.",
        checkRu: "Все 7 коробок ванной, розетка коридора H1 и JB-BATH разведены ЖЁЛТЫМ 12/2 до зашивки."
      }
    ];
  }

  function renderBathroomConnectionHandbook() {
    return '<details class="u4h-handbook-drawer u4h-card" style="margin-top:10px;padding:10px 14px;">' +
      '<summary style="cursor:pointer;font-weight:800;font-size:0.9rem;color:#0f766e;">📘 ' +
        esc(t("Bathroom #13 Connection Types & Wago 221 Field Handbook ▾", "Guía de Conexiones y Palancas Wago 221 (Circuito #13) ▾", "Справочник соединений и клемм Wago 221 (Линия #13) ▾")) +
      '</summary>' +
      '<div style="margin-top:8px;font-size:0.86rem;line-height:1.45;">' +
        '<ul style="margin:0 0 0 18px;padding:0;">' +
          '<li style="margin-bottom:5px;"><strong>' + esc(t("1. Wago 221 Lever Splices (JB-BATH, BSW, BLT, BFAN, B20-R/L & Ground Buses):", "1. Empalmes Wago 221 (JB-BATH, BSW, BLT, BFAN, B20-R/L y Tierras):", "1. Рычажные клеммы Wago 221:")) + '</strong> ' +
            esc(t("Strip 7/16\" (11mm) to the side gauge, push copper fully to the clear top stop (0 bare wire outside), snap lever down, and tug-test every wire. Joins 12 AWG solid to fine-stranded fixture leads directly.", "Pelar 7/16\" (11mm) con la guía lateral hasta el tope transparente (0 cobre afuera), bajar palanca y jalar para probar.", "Зачистка 11 мм по боковому шаблону до упора (без голой меди снаружи), проверка рывком.")) + '</li>' +
          '<li style="margin-bottom:5px;"><strong>' + esc(t("2. Slim GFCI Back-Wire Pressure-Plate Clamps (V1 & T1):", "2. Mordazas de Placa en GFCI Delgados (V1 y T1):", "2. Винтовые прижимные пластины УЗО (V1 и T1):")) + '</strong> ' +
            esc(t("Strip 1/2\", insert straight under brass (Hot) and silver (Neutral) screw-driven pressure plates and torque tight — ZERO push-in backstabs! V1: JB-BATH on LINE, BFAN on LOAD. T1: JB-BATH on LINE, tape LOAD shut.", "Pelar 1/2\" bajo placas atornilladas (¡cero inserción trasera!). V1: JB-BATH en LINE, BFAN en LOAD. T1: solo LINE (LOAD encintado).", "Зачистка 1/2\" под винтовые пластины (без самозажимов!). V1: ввод на LINE, BFAN на LOAD; T1: только LINE.")) + '</li>' +
          '<li style="margin-bottom:5px;"><p style="margin:0 0 2px;"><strong>' + esc(t("3. Metal Box Bonding & 1×2 Attic Guard Strips:", "3. Tierra de Cajas Metálicas y Listones 1×2 en Ático:", "3. Заземление коробок и бруски 1×2 на чердаке:")) + '</strong> ' +
            esc(t("Use 3/8\" NM cable clamps on every knockout + #10-32 green ground screw with 6\" solid 12 AWG pigtail landed into one lever of the Wago ground connector.", "Conector NM 3/8\" en cada entrada + tornillo verde #10-32 con cola 6\" 12 AWG hacia un puerto del Wago de tierras.", "Сальники 3/8\" на вводах + зелёный винт #10-32 с поводком 6\" 12 AWG в порт клеммы Wago земли.")) + '</p><p style="margin:0;">' +
            esc(t("Screw ordinary 1×2 wood furring guard strips into joists alongside exposed attic cables (standing at least as high as the cables, zero roof screws).", "Fija listones de madera 1×2 sobre vigas junto a cables expuestos en ático (altura igual o mayor al cable, cero tornillos al techo).", "Закрепите бруски 1×2 по балкам вдоль открытых кабелей чердака (не ниже кабеля, без саморезов в кровлю).")) + '</p></li>' +
          '<li style="margin-bottom:5px;"><strong>' + esc(t("4. Title 24 §160.5(a) ON/OFF Switches, Sconce Boxes & Nail Plates:", "4. Apagadores ON/OFF Título 24 §160.5(a), Cajas Octagonales y Placas:", "4. Выключатели Title 24 §160.5(a), коробки бра и пластины:")) + '</strong> ' +
            esc(t("BSW Gang 1 uses a non-dimming Title 24 manual-ON vacancy ON/OFF switch (Lutron MS-VPS2H -> BLT); Gang 2 uses a plain Decora ON/OFF paddle switch (B20). Use 4\"×1-1/2\" (15.5 cu in) metal octagon sconce boxes (0 pancake boxes), keep JB-BATH >=1-1/2\" below flat roof deck, and add 1/16\" steel nail plates wherever <1-1/4\" from stud face.", "BSW 1 usa apagador ON/OFF con sensor de vacancia manual Título 24 (Lutron MS-VPS2H -> BLT) y BSW 2 apagador sencillo Decora ON/OFF (B20). Usa cajas octagonales metálicas 4\"×1-1/2\" (15.5 plg³, 0 cajas planas), mantén JB-BATH >=1-1/2\" bajo techo y pon placas 1/16\" si <1-1/4\".", "Пост 1 BSW — выключатель ВКЛ/ВЫКЛ с датчиком присутствия Lutron MS-VPS2H; Пост 2 — клавишный выключатель ВКЛ/ВЫКЛ. Коробки бра 4\"×1-1/2\" (15.5 дюйм³).")) + '</li>' +
          '<li><strong>' + esc(t("5. Hallway H1 Baseboard Gate & Four Neutral Electrician Confirmations:", "5. Compuerta de Pasillo H1 en Rodapié y 4 Confirmaciones del Electricista:", "5. Розетка коридора H1 в плинтусе и 4 проверки электрика:")) + '</strong> ' +
            esc(t("Install horizontal H1 IN the unset 9-1/2\" hallway baseboard on Hallway Face L (wood sealed; station OPEN ____\") and pull ~16 ft YELLOW 12/2 straight up to JB-BATH (5× 12/2 = 25.31 / 42.0 cu in PASS; 4× Wago 221-415 + 6\" #12 ground jumper) BEFORE closing Bathroom wall and BEFORE setting that baseboard. Four electrician confirmations: (1) CEC 210.11(C)(3) vs 210.52(H) — if #13 is refused, re-feed H1 from room circuit #10, never drop; (2) CEC 210.12(A) AFCI check (BR120 vs BRN120AFCS); (3) LINE vs LOAD GFCI tie-in; (4) confirm box & horizontal faceplate fit the 9-1/2\" baseboard profile.",
                  "Instalar H1 horizontal EN el rodapié aún no puesto de 9-1/2\" en Pasillo Cara L (madera sellada; estación ABIERTA ____\") y subir ~16p AMARILLO 12/2 directo a JB-BATH (5× 12/2 = 25.31 / 42.0 plg³; 4× Wago 221-415 + puente tierra #12) ANTES de cerrar el Baño y ANTES de colocar ese rodapié. Cuatro confirmaciones para el electricista: (1) CEC 210.11(C)(3) vs 210.52(H) — si se rechaza en #13, realimentar H1 de #10, nunca eliminar; (2) CEC 210.12(A) AFCI (BR120 vs BRN120AFCS); (3) conexión GFCI LINE vs LOAD; (4) confirmar que caja y placa horizontal caben en el perfil del rodapié de 9-1/2\".",
                  "Смонтировать горизонтальную H1 В неустановленном плинтусе 9-1/2\" на Face L (привязка ____\") и вывести ~16 фут ЖЁЛТЫЙ 12/2 в JB-BATH (5× 12/2 = 25.31 / 42.0 дюйм³; 4× Wago 221-415 + перемычка земли) ДО зашивки ванной и установки плинтуса. Четыре проверки электрику: (1) CEC 210.11(C)(3) vs 210.52(H) — при отказе на #13 переключить H1 на #10, не убирать; (2) CEC 210.12(A) AFCI (BR120 или BRN120AFCS); (3) подключение УЗО LINE или LOAD; (4) посадка коробки и рамки в профиль плинтуса 9-1/2\".")) + '</li>' +
        '</ul>' +
      '</div>' +
    '</details>';
  }

  function renderElecMaterials() {
    var bom = (state.data && Array.isArray(state.data.materials_bom)) ? state.data.materials_bom : [];
    var nonRegRx = new RegExp(["dim", "mer|aten", "uador|MS", "CL"].join(""), "i");
    var rows = bom.filter(function (m) {
      return m && (m.category === "electrical_and_ventilation" || String(m.id || "").indexOf("MAT-ELEC") === 0) &&
        String(m.name_en || "").indexOf("#10008") < 0 && String(m.sku_or_model || "").indexOf("#10008") < 0 &&
        !nonRegRx.test(String(m.name_en || "") + " " + String(m.name_es || "") + " " + String(m.sku_or_model || ""));
    });
    var html = '<section class="u4h-card" style="margin-top:12px;">' +
      '<h2 class="u4h-section-title" style="margin:0 0 8px;">' + esc(t("Bathroom Circuit #13 Materials List (Electrical Scope Only)", "Lista de Materiales Circuito #13 (Solo Eléctrico)", "Материалы линии #13 ванной (только электрика)")) + '</h2>' +
      '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>' + esc(t("Item", "Material", "Позиция")) + '</th>' +
        '<th>' + esc(t("SKU / Spec", "SKU / Especificación", "Спецификация")) + '</th>' +
        '<th>' + esc(t("Qty", "Cant.", "Кол-во")) + '</th>' +
      '</tr></thead><tbody>';
    if (rows.length) {
      rows.forEach(function (m) {
        var nm = state.lang === "es" ? (m.name_es || m.name_en) : (state.lang === "ru" ? (m.name_ru || m.name_en) : m.name_en);
        html += '<tr><td><strong>' + esc(nm) + '</strong></td><td><code>' + esc(m.sku_or_model || "") + '</code></td><td>' + esc(m.qty_gross || m.qty_net || "") + '</td></tr>';
      });
      html += '<tr><td><strong>' + esc(t("JB-BATH 4-11/16\" × 2-1/8\" Deep Metal J-Box (42.0 cu in) + 2× 4\"×1-1/2\" Octagon Sconce Boxes", "Caja Metálica 4-11/16\" JB-BATH (42.0 plg³) + 2× Cajas Octagonales 4\"×1-1/2\" (15.5 plg³)", "Коробка 4-11/16\" JB-BATH (42 дюйм³) + 2× восьмигранные коробки 4\"×1-1/2\"")) + '</strong></td><td><code>Blank steel cover + 3/8\" NM clamps + #10-32 ground screws (0 pancake boxes)</code></td><td>1 + 2</td></tr>' +
        '<tr><td><strong>' + esc(t("BSW Title 24 §160.5(a) Manual-ON Vacancy ON/OFF Switch + Plain Decora ON/OFF Switch", "BSW Apagador Sensor Vacancia ON/OFF Título 24 + Apagador Sencillo Decora ON/OFF", "Выключатель с датчиком присутствия Title 24 ВКЛ/ВЫКЛ + клавишный ВКЛ/ВЫКЛ")) + '</strong></td><td><code>Lutron MS-VPS2H (BLT) + Single-Pole Decora ON/OFF (B20)</code></td><td>1 + 1</td></tr>' +
        '<tr><td><strong>' + esc(t("Hallway H1 Horizontal Box & 20A-Rated White TR Duplex (Open Bath Wall Face L)", "Caja Horizontal Pasillo H1 y Contacto Blanco TR 20A (Muro Abierto Cara L)", "Горизонтальная коробка коридора H1 и белая розетка TR (открытая стена Face L)")) + '</strong></td><td><code>Deep 1-gang horiz. (IN unset 9-1/2\" hallway baseboard) -> JB-BATH before close-in & base set</code></td><td>1 + 1</td></tr>' +
        '<tr><td><strong>' + esc(t("Wago 221 Lever Connectors (24–12 AWG, 20A UL)", "Conectores de Palanca Wago 221 (24–12 AWG, 20A UL)", "Рычажные клеммы Wago 221 (24–12 AWG, 20А)")) + '</strong></td><td><code>221-412 (2p) · 221-413 (3p) · 221-415 (5p)</code></td><td>9× 412 · 6× 413 · 7× 415</td></tr>';
    } else {
      html += '<tr><td><strong>YELLOW 12/2 Cu NM-B (20A)</strong></td><td><code>100% of #13 runs incl. Hallway H1 (zero 14/2)</code></td><td>~175 ft</td></tr>' +
        '<tr><td><strong>Eaton BR120 + 2× 20A Slim GFCIs + 1× 20A White TR (H1)</strong></td><td><code>BR120 + V1 (LOAD->BFAN) + T1 (LINE-only) + H1 (Face L)</code></td><td>1 + 2 + 1</td></tr>' +
        '<tr><td><strong>BSW Title 24 Vacancy ON/OFF + Plain Decora ON/OFF Switch</strong></td><td><code>Lutron MS-VPS2H (BLT) + Single-Pole Decora ON/OFF (B20)</code></td><td>1 + 1</td></tr>' +
        '<tr><td><strong>Wago 221 Lever Connectors (20A UL)</strong></td><td><code>221-412 (2p) · 221-413 (3p) · 221-415 (5p)</code></td><td>9× 412 · 6× 413 · 7× 415</td></tr>' +
        '<tr><td><strong>4-11/16"×2-1/8" Metal JB-BATH + 2× 4"×1-1/2" Octagon + 6 Boxes (incl. H1)</strong></td><td><code>Blank cover + #10-32 ground screws (0 pancake boxes)</code></td><td>1 + 8</td></tr>' +
        '<tr><td><strong>Ordinary 1×2 × 8 ft Wood Furring Guard Strips</strong></td><td><code>Alongside exposed attic cables (at least cable height · 0 roof screws)</code></td><td>Measure runs / verify stock</td></tr>';
    }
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
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #ca8a04;">' +
        '<div class="u4h-info-title">' + esc(t("Wire & Parts for This Step (YELLOW 12/2)", "Cable y Piezas de Este Paso (AMARILLO 12/2)", "Кабель и детали этого шага (ЖЁЛТЫЙ 12/2)")) + '</div>' +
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
      holdEl.innerHTML = '<strong>' + esc(t("Circuit #13:", "Circuito #13:", "Линия #13:")) + '</strong> ' +
        esc(t("YELLOW 12/2 (20A) + Wago 221 levers · ON/OFF switches only · Wire Hallway H1 in 9-1/2\" baseboard before closing.",
              "AMARILLO 12/2 (20A) + Wago 221 · Solo apagadores ON/OFF · Cablea Pasillo H1 en rodapié 9-1/2\" antes de cerrar.",
              "ТОЛЬКО ЖЁЛТЫЙ 12/2 (20А) + клеммы Wago 221 · Только ВКЛ/ВЫКЛ · Выведите H1 (Face L) в JB-BATH до зашивки ванной."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_ES.pdf"
      : "../../documents/bathroom/2026-11-29_U4_Bathroom_Electrical-Plan_RevR4_EN.pdf";

    var datumNote = state.floorDown
      ? t("Heights shown from finished floor (AFF) · 100% YELLOW 12/2 (20A)", "Alturas desde piso terminado (AFF) · 100% AMARILLO 12/2 (20A)", "Высоты от чистового пола (AFF) · 100% ЖЁЛТЫЙ 12/2")
      : t("Heights shown off bare subfloor (+3/4\") · 100% YELLOW 12/2 (20A)", "Alturas desde subpiso (+3/4\") · 100% AMARILLO 12/2 (20A)", "Высоты от чернового пола (+3/4\") · 100% ЖЁЛТЫЙ 12/2");

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Tape Rule:", "Regla de Cinta:", "Рулетка:")) + '</strong> ' + esc(datumNote) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & #13 Parts ▾", "Opciones y Piezas #13 ▾", "Опции и детали #13 ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" class="u4h-pill' + (!state.floorDown ? " is-active" : "") + '" data-fl="bare">' + esc(t("Bare Subfloor (+3/4\")", "Subpiso (+3/4\")", "Черновой пол")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.floorDown ? " is-active" : "") + '" data-fl="done">' + esc(t("Finished Floor (AFF)", "Piso Terminado (AFF)", "Чистовой пол")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 4 Steps", "Ver los 4 Pasos", "Все 4 шага")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.view === "bom" ? " is-active" : "") + '" data-toggle-bom="1">' + esc(t("#13 Hardware List", "Materiales #13", "Материалы #13")) + '</button>' +
          '<button type="button" class="u4h-pill" data-u4-refresh="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
          '<a class="u4h-btn is-primary" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Printable #13 PDF", "⬇ PDF Eléctrico #13", "⬇ PDF электрики")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Bathroom Electrical Plan — Circuit #13 (Steps 1–4)", "Baño: Plan Eléctrico — Circuito #13 (Pasos 1–4)", "Ванная: План электрики — Линия #13 (Шаги 1–4)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered bathroom electrical steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && state.view === "steps" && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var body = "";
    if (state.view === "bom") body = renderElecMaterials() + renderBathroomConnectionHandbook();
    else if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderBathroomConnectionHandbook() + renderElecMaterials();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length) + renderBathroomConnectionHandbook();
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
        summary: "Bathroom Electrical Plan (#13 · 100% YELLOW 12/2) · Step " + cur.num + "/4: " + cur.titleEn
      });
    }
  }

  function syncFromHash() {
    var h = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(h.indexOf("=") >= 0 ? h : (h ? "step=" + h : ""));
    var raw = String(hp.get("step") || "").toLowerCase();
    if (raw === "bom" || raw === "parts") { state.view = "bom"; return true; }
    var n = parseInt(raw.replace(/^step-?/, ""), 10);
    if (!isNaN(n) && n >= 1 && n <= 4) { state.view = "steps"; state.stepIdx = n - 1; return true; }
    return false;
  }

  window.U4PLAN = {
    getState: function () {
      var steps = getSteps();
      var cur = steps[state.stepIdx] || steps[0];
      return {
        ok: true,
        planId: "bathroom-electrical",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: "step-" + cur.num,
        summary: "Bathroom Electrical Plan (Circuit #13) · Step " + cur.num + "/4 (" + cur.titleEn + ")"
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
        if (!isNaN(n) && n >= 1 && n <= 4) { state.stepIdx = n - 1; state.view = "steps"; }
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
        planId: "bathroom-electrical",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveBathroomData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "bathroom-electrical",
        room: "bathroom",
        titleEn: "Bathroom Electrical Plan (Circuit #13)",
        titleEs: "Baño: Plan Eléctrico (Circuito #13)",
        titleRu: "Ванная: План электрики (Линия #13)",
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
        var b = ev.target.closest("[data-step-idx],[data-fl],[data-huddle],[data-show-all],[data-toggle-bom],[data-u4-refresh]");
        if (!b) return;
        if (b.hasAttribute("data-u4-refresh")) {
          if (window.U4PlanNav && typeof window.U4PlanNav.refreshPlanData === "function") {
            window.U4PlanNav.refreshPlanData({ manual: true, liveRefresh: true });
          }
          return;
        }
        if (b.hasAttribute("data-step-idx")) {
          state.view = "steps";
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
          window.scrollTo(0, 0);
        } else if (b.hasAttribute("data-fl")) {
          state.floorDown = b.getAttribute("data-fl") === "done";
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.view = "steps";
          state.showAll = !state.showAll;
        } else if (b.hasAttribute("data-toggle-bom")) {
          state.view = state.view === "bom" ? "steps" : "bom";
        }
        render();
      });
    }
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
