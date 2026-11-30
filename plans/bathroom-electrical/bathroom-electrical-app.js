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
    floorDown: false,
    subfloorDeltaIn: 0.75,
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261130-bath-elec-r4",
    liveSource: "seed",
    devs: {
      BFAN: { xIn: 12.5, yIn: 15.0, affIn: 121.5 },
      BLT: { xIn: 36.0625, yIn: 45.0, affIn: 121.5 },
      BSW: { xIn: 55.8125, fromSeIn: 16.3125, yIn: 82.125, affIn: 48.0 },
      V1: { stIn: 24.5, affIn: 48.0 },
      B20R: { stIn: 7.5, affIn: 65.0 },
      B20L: { stIn: 38.0, affIn: 65.0 },
      T1: { yIn: 73.4375, affIn: 13.0 }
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

  /* ── 4 SINGLE-SECTION 1:1 SVGS WITH INLINE YELLOW 12/2 CALLOUTS ── */
  function buildStep1CeilingSvg() {
    var S = 4.2, ox = 84, oy = 40, W = 72.125, H = 82.125;
    var svgW = Math.round(ox * 2 + W * S + 16), svgH = Math.round(oy + (H + 32) * S + 28);
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var fan = state.devs.BFAN, blt = state.devs.BLT, bsw = state.devs.BSW;
    var v1Y = H - state.devs.V1.stIn;
    var doorHingeX = 7.5, doorLatchX = 35.5;

    var b20rY = H - state.devs.B20R.stIn, b20lY = H - state.devs.B20L.stIn;
    var hrPts = [
      (ox - 54).toFixed(1) + "," + by(44).toFixed(1),
      bx(36).toFixed(1) + "," + by(44).toFixed(1)
    ].join(" ");
    var jbToBswPts = [bx(36).toFixed(1) + "," + by(44).toFixed(1), bx(36).toFixed(1) + "," + by(72).toFixed(1), bx(bsw.xIn).toFixed(1) + "," + by(72).toFixed(1), bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1)].join(" ");
    var jbToV1Pts = [bx(36).toFixed(1) + "," + by(44).toFixed(1), bx(36).toFixed(1) + "," + by(v1Y).toFixed(1), bx(0).toFixed(1) + "," + by(v1Y).toFixed(1)].join(" ");
    var jbToT1Pts = [bx(36).toFixed(1) + "," + by(44).toFixed(1), bx(W).toFixed(1) + "," + by(44).toFixed(1), bx(W).toFixed(1) + "," + by(73.4375).toFixed(1)].join(" ");
    var fanPts = [bx(0).toFixed(1) + "," + by(v1Y).toFixed(1), bx(fan.xIn).toFixed(1) + "," + by(v1Y).toFixed(1), bx(fan.xIn).toFixed(1) + "," + by(fan.yIn).toFixed(1)].join(" ");
    var bltPts = [bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1), bx(bsw.xIn).toFixed(1) + "," + by(blt.yIn).toFixed(1), bx(blt.xIn).toFixed(1) + "," + by(blt.yIn).toFixed(1)].join(" ");
    var b20Pts = [bx(bsw.xIn).toFixed(1) + "," + by(H).toFixed(1), bx(bsw.xIn).toFixed(1) + "," + by(H - 3).toFixed(1), bx(3).toFixed(1) + "," + by(H - 3).toFixed(1), bx(3).toFixed(1) + "," + by(b20rY).toFixed(1), bx(0).toFixed(1) + "," + by(b20rY).toFixed(1), bx(3).toFixed(1) + "," + by(b20rY).toFixed(1), bx(3).toFixed(1) + "," + by(b20lY).toFixed(1), bx(0).toFixed(1) + "," + by(b20lY).toFixed(1)].join(" ");
    var swingArc = "M " + bx(doorLatchX).toFixed(1) + " " + by(H).toFixed(1) + " A " + (28 * S).toFixed(1) + " " + (28 * S).toFixed(1) + " 0 0 1 " + bx(doorHingeX).toFixed(1) + " " + by(H + 28).toFixed(1);

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Bathroom End-to-End Circuit 13 Route from Dining Subpanel to JB-BATH and All 7 Boxes">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="24" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">STEP 1 · END-TO-END #13: DINING SUBPANEL -&gt; JB-BATH -&gt; ALL 7 BOXES (100% YELLOW 12/2)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#f0f9ff" stroke="#0284c7" stroke-width="1.5" stroke-dasharray="5 3"/>' +
      /* Dining Subpanel #13 Origin Badge */
      '<rect x="8" y="' + (by(44) - 18).toFixed(1) + '" width="66" height="36" rx="4" fill="#1e3a8a" stroke="#0f172a" stroke-width="1.6"/>' +
      '<text x="41" y="' + (by(44) - 4).toFixed(1) + '" text-anchor="middle" font-size="7.2" font-weight="800" fill="#ffffff">SUBPANEL</text>' +
      '<text x="41" y="' + (by(44) + 7).toFixed(1) + '" text-anchor="middle" font-size="7.0" font-weight="800" fill="#fef08a">#13 BR120</text>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorLatchX).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#ffffff" stroke-width="5"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorHingeX).toFixed(1) + '" y2="' + by(H + 28).toFixed(1) + '" stroke="#15803d" stroke-width="3"/>' +
      '<path d="' + swingArc + '" fill="none" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 3"/>' +
      '<circle cx="' + bx(doorLatchX - 2).toFixed(1) + '" cy="' + by(H + 2).toFixed(1) + '" r="3.5" fill="#b45309"/>' +
      '<text x="' + bx(24).toFixed(1) + '" y="' + by(H + 16).toFixed(1) + '" font-size="8" font-weight="800" fill="#166534">28" Outward Door (West Hinges · East Knob)</text>' +
      '<rect x="' + (bx(bsw.xIn) - 12).toFixed(1) + '" y="' + (by(H) - 10).toFixed(1) + '" width="24" height="10" rx="2" fill="#0f766e"/>' +
      '<text x="' + bx(bsw.xIn).toFixed(1) + '" y="' + (by(H) + 12).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#0f766e">BSW ON/OFF (East Pier ' + esc(fmtIn(bsw.fromSeIn)) + ' from SE)</text>' +
      '<polyline class="u4-orth-route" points="' + hrPts + '" fill="none" stroke="#ca8a04" stroke-width="3"/>' +
      '<polyline class="u4-orth-route" points="' + jbToBswPts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + jbToV1Pts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + jbToT1Pts + '" fill="none" stroke="#d97706" stroke-width="2.2"/>' +
      '<polyline class="u4-orth-route" points="' + fanPts + '" fill="none" stroke="#0284c7" stroke-width="2.3" stroke-dasharray="6 3"/>' +
      '<polyline class="u4-orth-route" points="' + bltPts + '" fill="none" stroke="#0f766e" stroke-width="2.3" stroke-dasharray="6 3"/>' +
      '<polyline class="u4-orth-route" points="' + b20Pts + '" fill="none" stroke="#b45309" stroke-width="2.1" stroke-dasharray="4 3"/>' +
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(b20rY).toFixed(1) + '" r="4.5" fill="#f59e0b" stroke="#ffffff" stroke-width="1.2"/>' +
      '<circle cx="' + bx(0).toFixed(1) + '" cy="' + by(b20lY).toFixed(1) + '" r="4.5" fill="#f59e0b" stroke="#ffffff" stroke-width="1.2"/>' +
      '<rect x="' + (bx(36) - 42).toFixed(1) + '" y="' + (by(44) - 21).toFixed(1) + '" width="84" height="25" rx="4" fill="#fef08a" stroke="#ca8a04" stroke-width="2.2"/>' +
      '<text x="' + bx(36).toFixed(1) + '" y="' + (by(44) - 6).toFixed(1) + '" text-anchor="middle" font-size="8.1" font-weight="800" fill="#713f12">JB-BATH (4-11/16" 42 cu in)</text>' +
      '<g data-dev-id="BFAN"><circle cx="' + bx(fan.xIn).toFixed(1) + '" cy="' + by(fan.yIn).toFixed(1) + '" r="11" fill="#0284c7" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (bx(fan.xIn) + 15).toFixed(1) + '" y="' + (by(fan.yIn) + 3).toFixed(1) + '" font-size="8.8" font-weight="800" fill="#075985">BFAN Sensor (' + esc(fmtIn(fan.xIn)) + ' E × ' + esc(fmtIn(fan.yIn)) + ' S)</text></g>' +
      '<g data-dev-id="BLT"><circle cx="' + bx(blt.xIn).toFixed(1) + '" cy="' + by(blt.yIn).toFixed(1) + '" r="11" fill="#0f766e" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (bx(blt.xIn) + 15).toFixed(1) + '" y="' + (by(blt.yIn) - 8).toFixed(1) + '" font-size="8.8" font-weight="800" fill="#115e59">BLT (' + esc(fmtIn(blt.xIn)) + ' E × ' + esc(fmtIn(blt.yIn)) + ' S)</text></g>' +
      wirePillSvg(bx(20), by(35), "SUBPANEL #13 -> JB-BATH · YELLOW 12/2 · ~45 ft") +
      wirePillSvg(bx(38), by(54), "JB-BATH (3× WAGO 221-415): BSW + V1 + T1 + BOX GND") +
      wirePillSvg(bx(26), by(24), "V1 LOAD -> BFAN (GFCI OVER TUB) · YELLOW 12/2 · ~14 ft") +
      wirePillSvg(bx(46), by(66), "BSW: SW1 VACANCY ON/OFF->BLT · SW2 ON/OFF->B20") +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 8) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">JB-BATH 4-11/16"×2-1/8" METAL (42 cu in · &gt;=1-1/2" BELOW ROOF) · ON/OFF SWITCHES ONLY · ZERO 14/2</text>' +
    '</svg></div>';
  }

  function buildStep2WestWallSvg() {
    var S = 4.4, ox = 92, oy = 38, W = 45.5, H = 96.0;
    var svgW = Math.round(ox * 2 + W * S + 76), svgH = Math.round(oy + H * S + 44);
    function wx(st) { return ox + st * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var v1 = state.devs.V1, br = state.devs.B20R, bl = state.devs.B20L;

    var v1LinePts = [wx(v1.stIn - 2).toFixed(1) + "," + oy.toFixed(1), wx(v1.stIn - 2).toFixed(1) + "," + wy(v1.affIn).toFixed(1)].join(" ");
    var v1LoadPts = [wx(v1.stIn + 2.5).toFixed(1) + "," + wy(v1.affIn).toFixed(1), wx(v1.stIn + 2.5).toFixed(1) + "," + oy.toFixed(1)].join(" ");
    var scPts = [wx(0).toFixed(1) + "," + wy(68).toFixed(1), wx(br.stIn).toFixed(1) + "," + wy(68).toFixed(1), wx(br.stIn).toFixed(1) + "," + wy(br.affIn).toFixed(1), wx(br.stIn).toFixed(1) + "," + wy(68).toFixed(1), wx(bl.stIn).toFixed(1) + "," + wy(68).toFixed(1), wx(bl.stIn).toFixed(1) + "," + wy(bl.affIn).toFixed(1)].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 Face-On West Sink Wall Electrical Elevation">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">WEST SINK WALL (45-1/2" · CL = 22-3/4") · ← S 0" | N 45-1/2" →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(20).toFixed(1) + '" text-anchor="middle" font-size="9" font-weight="700" fill="#475569">43" 3-Bay Wainscot Zone</text>' +
      '<rect x="' + wx(14.75).toFixed(1) + '" y="' + wy(73.6).toFixed(1) + '" width="' + (16 * S).toFixed(1) + '" height="' + (23.6 * S).toFixed(1) + '" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 3"/>' +
      '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(61).toFixed(1) + '" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">16"×24" B19 Mirror</text>' +
      '<polyline class="u4-orth-route" points="' + v1LinePts + '" fill="none" stroke="#ca8a04" stroke-width="2.6"/>' +
      '<polyline class="u4-orth-route" points="' + v1LoadPts + '" fill="none" stroke="#0284c7" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + scPts + '" fill="none" stroke="#eab308" stroke-width="2.4" stroke-dasharray="6 3"/>' +
      wirePillSvg(wx(23), wy(91), "SUBPANEL #13 -> JB-BATH -> V1 LINE · 12/2 · ~18 ft") +
      wirePillSvg(wx(23), wy(84), "V1 LOAD -> BFAN OVER TUB · YELLOW 12/2 (20A) · ~14 ft") +
      wirePillSvg(wx(23), wy(76), "BSW SW 2 (PLAIN ON/OFF) -> B20-R -> B20-L · ~26 ft") +
      '<g data-dev-id="V1"><circle cx="' + wx(v1.stIn).toFixed(1) + '" cy="' + wy(v1.affIn).toFixed(1) + '" r="9.5" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (wx(v1.stIn) + 13).toFixed(1) + '" y="' + (wy(v1.affIn) + 4).toFixed(1) + '" font-size="8.4" font-weight="800" fill="#1e3a8a">V1 20A GFCI (' + esc(fmtIn(v1.stIn)) + ' · ' + esc(shortTapeH(v1.affIn)) + ' · LOAD->BFAN)</text></g>' +
      '<g data-dev-id="B20-R"><circle cx="' + wx(br.stIn).toFixed(1) + '" cy="' + wy(br.affIn).toFixed(1) + '" r="8.5" fill="#b45309" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + wx(br.stIn).toFixed(1) + '" y="' + (wy(br.affIn) + 19).toFixed(1) + '" text-anchor="middle" font-size="8.1" font-weight="800" fill="#7c2d12">B20-R 4"×1-1/2" Oct (' + esc(fmtIn(br.stIn)) + ')</text></g>' +
      '<g data-dev-id="B20-L"><circle cx="' + wx(bl.stIn).toFixed(1) + '" cy="' + wy(bl.affIn).toFixed(1) + '" r="8.5" fill="#b45309" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + wx(bl.stIn).toFixed(1) + '" y="' + (wy(bl.affIn) + 19).toFixed(1) + '" text-anchor="middle" font-size="8.1" font-weight="800" fill="#7c2d12">B20-L 4"×1-1/2" Oct (' + esc(fmtIn(bl.stIn)) + ' · ' + esc(shortTapeH(bl.affIn)) + ')</text></g>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#b91c1c">← SW Door Casing = Tape 0"</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="700" fill="#334155">35" Wet-Zone Stop →</text>' +
    '</svg></div>';
  }

  function buildStep3EastWallSvg() {
    var S = 4.4, ox = 92, oy = 38, W = 47.125, H = 96.0;
    var svgW = Math.round(ox * 2 + W * S + 60), svgH = Math.round(oy + H * S + 44);
    function ex(yFromN) { return ox + (yFromN - 35.0) * S; }
    function ey(aff) { return oy + (H - aff) * S; }
    var t1 = state.devs.T1;
    var t1Pts = [ex(t1.yIn).toFixed(1) + "," + oy.toFixed(1), ex(t1.yIn).toFixed(1) + "," + ey(t1.affIn).toFixed(1)].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 3 Face-On East Toilet Wall T1 Dedicated Leg">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">EAST TOILET WALL (35"->82-1/8" S) · ← N 35" Stop | S 82-1/8" →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ox + '" y="' + ey(43).toFixed(1) + '" width="' + (W * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      '<rect x="' + ex(48).toFixed(1) + '" y="' + ey(30).toFixed(1) + '" width="' + (18 * S).toFixed(1) + '" height="' + (30 * S).toFixed(1) + '" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.6"/>' +
      '<text x="' + ex(57).toFixed(1) + '" y="' + ey(16).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#075985">10" Rough-In WC</text>' +
      '<polyline class="u4-orth-route" points="' + t1Pts + '" fill="none" stroke="#ca8a04" stroke-width="2.8"/>' +
      wirePillSvg(ex(58), ey(64), "SUBPANEL #13 -> JB-BATH -> T1 · YELLOW 12/2 · ~22 ft") +
      wirePillSvg(ex(58), ey(52), "T1 = LINE-ONLY · TAG \"T1 BIDET 12/2 — SPARE #19 READY\"") +
      '<g data-dev-id="T1"><rect x="' + (ex(t1.yIn) - 7).toFixed(1) + '" y="' + (ey(t1.affIn) - 10).toFixed(1) + '" width="14" height="20" rx="3" fill="#1d4ed8" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (ex(t1.yIn) - 12).toFixed(1) + '" y="' + (ey(t1.affIn) + 4).toFixed(1) + '" text-anchor="end" font-size="8.6" font-weight="800" fill="#1e3a8a">T1 20A GFCI LINE-ONLY (' + esc(fmtIn(t1.yIn)) + ' S · ' + esc(shortTapeH(t1.affIn)) + ')</text></g>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#0f766e">← 35" Tile Plumb Stop (&gt;36" to T1)</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="800" fill="#334155">SE Corner (82-1/8" S) →</text>' +
    '</svg></div>';
  }

  function buildStep4SouthWallSvg() {
    var S = 4.2, ox = 86, oy = 38, W = 72.125, H = 96.0;
    var svgW = Math.round(ox * 2 + W * S + 16), svgH = Math.round(oy + H * S + 44);
    function sx(xFromW) { return ox + (W - xFromW) * S; }
    function sy(aff) { return oy + (H - aff) * S; }
    var bsw = state.devs.BSW;
    var doorEastLatchX = 35.5, doorWestHingeX = 7.5;
    var feedPts = [sx(bsw.xIn - 2).toFixed(1) + "," + oy.toFixed(1), sx(bsw.xIn - 2).toFixed(1) + "," + sy(bsw.affIn).toFixed(1)].join(" ");
    var bltLegPts = [sx(bsw.xIn).toFixed(1) + "," + sy(bsw.affIn).toFixed(1), sx(bsw.xIn).toFixed(1) + "," + oy.toFixed(1)].join(" ");
    var b20LegPts = [sx(bsw.xIn + 2).toFixed(1) + "," + sy(bsw.affIn).toFixed(1), sx(bsw.xIn + 2).toFixed(1) + "," + oy.toFixed(1)].join(" ");

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 4 Face-On South Door Wall BSW 2-Gang Switch on East Pier">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">SOUTH DOOR WALL (72-1/8") · ← EAST SE 0" (32-5/8" Pier) | WEST SW →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>' +
      '<rect x="' + ox + '" y="' + sy(43).toFixed(1) + '" width="' + (32.625 * S).toFixed(1) + '" height="' + (43 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.5"/>' +
      '<text x="' + (ox + 16.3125 * S).toFixed(1) + '" y="' + sy(20).toFixed(1) + '" text-anchor="middle" font-size="8.5" font-weight="700" fill="#475569">32-5/8" East Pier (2 Wainscot Bays)</text>' +
      '<rect x="' + sx(doorEastLatchX).toFixed(1) + '" y="' + sy(80).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (80 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<polyline points="' + sx(doorWestHingeX).toFixed(1) + ',' + sy(78).toFixed(1) + ' ' + sx(doorEastLatchX).toFixed(1) + ',' + sy(36).toFixed(1) + ' ' + sx(doorWestHingeX).toFixed(1) + ',' + sy(2).toFixed(1) + '" fill="none" stroke="#15803d" stroke-width="1.4" stroke-dasharray="5 3"/>' +
      '<circle cx="' + (sx(doorEastLatchX) + 10).toFixed(1) + '" cy="' + sy(36).toFixed(1) + '" r="4.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + (sx(doorEastLatchX) + 18).toFixed(1) + '" y="' + (sy(36) + 3).toFixed(1) + '" font-size="8" font-weight="800" fill="#92400e">Knob (Left / East)</text>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(70).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(42).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (sx(doorWestHingeX) - 3).toFixed(1) + '" y="' + sy(14).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<text x="' + sx(21.5).toFixed(1) + '" y="' + sy(56).toFixed(1) + '" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">28" Outward Door</text>' +
      '<text x="' + sx(21.5).toFixed(1) + '" y="' + sy(47).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="700" fill="#166534">Hinges Right (West) · Knob Left (East)</text>' +
      '<polyline class="u4-orth-route" points="' + feedPts + '" fill="none" stroke="#ca8a04" stroke-width="2.8"/>' +
      '<polyline class="u4-orth-route" points="' + bltLegPts + '" fill="none" stroke="#eab308" stroke-width="2.2" stroke-dasharray="5 3"/>' +
      '<polyline class="u4-orth-route" points="' + b20LegPts + '" fill="none" stroke="#d97706" stroke-width="2.2" stroke-dasharray="4 3"/>' +
      wirePillSvg(sx(38), sy(90), "SUBPANEL #13 -> JB-BATH -> BSW · YELLOW 12/2 · ~16 ft") +
      wirePillSvg(sx(38), sy(82), "SW1 VACANCY ON/OFF -> BLT (~16') · SW2 PLAIN ON/OFF -> B20 (~26')") +
      wirePillSvg(sx(38), sy(74), "ON/OFF ONLY · LIGHTS 100% OFF GFCI LOAD · BFAN ON V1 LOAD") +
      '<g data-dev-id="BSW"><rect x="' + (sx(bsw.xIn) - 14).toFixed(1) + '" y="' + (sy(bsw.affIn) - 9).toFixed(1) + '" width="28" height="18" rx="4" fill="#0f766e" stroke="#ffffff" stroke-width="2"/>' +
      '<text x="' + (sx(bsw.xIn) + 18).toFixed(1) + '" y="' + (sy(bsw.affIn) + 4).toFixed(1) + '" text-anchor="start" font-size="8.6" font-weight="800" fill="#115e59">BSW 2-Gang (' + esc(fmtIn(bsw.fromSeIn)) + ' W of SE · ' + esc(shortTapeH(bsw.affIn)) + ')</text></g>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#b91c1c">← SE Corner = Tape 0" (' + esc(fmtIn(bsw.fromSeIn)) + ' to BSW)</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="700" fill="#334155">SW Corner (West Hinges) →</text>' +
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
        badgeEn: "Step 1 of 4 · Ceiling & Attic · JB-BATH, BFAN & BLT (100% YELLOW 12/2)",
        badgeEs: "Paso 1 de 4 · Techo y Ático · JB-BATH, BFAN y BLT (100% AMARILLO 12/2)",
        badgeRu: "Шаг 1 из 4 · Потолок и чердак · JB-BATH, BFAN и BLT (100% ЖЁЛТЫЙ 12/2)",
        titleEn: "Mount Attic JB-BATH, Fan & Ceiling Box — Pull YELLOW 12/2 (20A)",
        titleEs: "Instala JB-BATH, Extractor y Luz Central — Tiende AMARILLO 12/2 (20A)",
        titleRu: "Установите JB-BATH, вытяжку и потолочный бокс — Протяните ЖЁЛТЫЙ 12/2 (20А)",
        svgFn: buildStep1CeilingSvg,
        whereEn: "Start overhead in the open Bathroom ceiling/attic (North = tub back wall 0\", West = window wall 0\"). Circuit #13 is 20A — use ONLY YELLOW 12/2 on every leg!",
        whereEs: "Inicia arriba en el techo abierto/ático del baño (Norte = muro de tina 0\", Oeste = muro ventana 0\"). ¡El Circuito #13 es de 20A — usa SOLO AMARILLO 12/2 en todo!",
        whereRu: "Начните на открытом потолке ванной (Север = стена ванны 0\", Запад = окно 0\"). Линия #13 на 20А — везде ТОЛЬКО ЖЁЛТЫЙ 12/2!",
        grab: [
          t("JB-BATH 42.0 CU IN METAL SPLICE HUB: Deep 4-11/16\" × 2-1/8\" square metal J-box (42.0 cu in, CEC 314.16) + blank steel cover + 3/8\" NM clamps + #10-32 ground screw pigtail @ ~36\" E × 44\" S, 131-1/2\" AFF (>=1-1/2\" below roof deck, 0 roof screws, never drywalled)", "CENTRO JB-BATH (42.0 CU IN METÁLICA): Caja metálica profunda 4-11/16\" × 2-1/8\" (42 plg³, CEC 314.16) con tapa ciega, conectores NM 3/8\" y tornillo #10-32 en ático (~36\" E × 44\" S, >=1-1/2\" bajo techo, jamás cubrir con yeso)", "JB-BATH (МЕТАЛЛ 4-11/16\" × 2-1/8\", 42 дюйм³): Глухая крышка, сальники 3/8\", винт земли #10-32 с поводком 6\" на чердаке"),
          t("JB-BATH 3× WAGO 221-415 SPLICE MAP (strip 7/16\" / 11mm): 1× 221-415 for 4 Blacks (1 spare lever closed for Spare #19 split), 1× 221-415 for 4 Whites, 1× 221-415 for 4 cable grounds + 1 metal box ground pigtail = 5 ports exact", "MAPA 3× WAGO 221-415 EN JB-BATH (pelar 7/16\" / 11mm): 1× 4 negros (1 palanca libre para Reserva #19), 1× 4 blancos, 1× 4 tierras + 1 cola de caja = 5 puertos exactos", "СХЕМА 3× WAGO 221-415 В JB-BATH (11 мм): 4 фазы, 4 нуля, 4 земли + поводок корпуса = 5 портов"),
          t("FAN OVER TUB (BFAN): YELLOW 12/2 (20A) · ~14 ft from V1 GFCI LOAD -> Panasonic FV-0511VQC1 @ " + fmtIn(fan.xIn) + " E × " + fmtIn(fan.yIn) + " S · Wago 221 Lever Splices (strip 7/16\" / 11mm): 2× Wago 221-412 (2-port, Black & White) + 1× Wago 221-413 (3-port, Grounds)", "EXTRACTOR SOBRE TINA (BFAN): AMARILLO 12/2 (~14 pies) desde V1 LOAD -> Panasonic FV-0511VQC1 · Empalme Wago 221 (7/16\" / 11mm): 2× Wago 221-412 (negro y blanco) + 1× Wago 221-413 (tierras)", "ВЫТЯЖКА (BFAN): ЖЁЛТЫЙ 12/2 (~14 фут) от V1 LOAD · 2× Wago 221-412 (фаза/ноль) + 1× Wago 221-413 (земля)"),
          t("CEILING LIGHT (BLT): YELLOW 12/2 (20A) · ~16 ft from BSW Switch 1 -> 4\" metal box w/ #10-32 ground screw @ " + fmtIn(blt.xIn) + " E × " + fmtIn(blt.yIn) + " S · Wago 221 Lever Splices: 2× Wago 221-412 (12 AWG solid to stranded fixture leads) + 1× Wago 221-413 (12/2 + fixture + box ground pigtail)", "LUZ CENTRAL (BLT): AMARILLO 12/2 (~16 pies) desde BSW 1 -> caja 4\" con tornillo #10-32 · Wago 221: 2× 221-412 (une 12 AWG sólido con multifilar) + 1× 221-413 (3 tierras)", "СВЕТ ПОТОЛКА (BLT): ЖЁЛТЫЙ 12/2 (~16 фут) от BSW 1 · 2× Wago 221-412 + 1× Wago 221-413 (земли)")
        ],
        actions: [
          {
            id: "e1a",
            en: "Install 4-11/16\"×2-1/8\" metal JB-BATH (42 cu in, blank cover, 3/8\" clamps, #10-32 pigtail) at ~36\"E×44\"S, 131-1/2\" AFF (>=1-1/2\" below roof; never drywall).",
            es: "Instala caja metálica 4-11/16\"×2-1/8\" JB-BATH (42 plg³, tapa ciega, conectores 3/8\", cola #10-32) en ~36\"E×44\"S (>=1-1/2\" bajo techo; no cubrir).",
            ru: "Закрепите металлическую коробку 4-11/16\" × 2-1/8\" JB-BATH (42 дюйм³) с глухой крышкой, сальниками 3/8\" и поводком земли #10-32 на чердаке (не закрывать ГКЛ)."
          },
          {
            id: "e1b",
            en: "Pull YELLOW 12/2 (~45 ft) #13 homerun into JB-BATH and connect 4 cables (BSW, V1, T1) + box pigtail using 3× Wago 221-415 (strip 7/16\").",
            es: "Tender llegada AMARILLO 12/2 (~45 pies) #13 a JB-BATH y conectar los 4 cables (BSW, V1, T1) + cola de caja con 3× Wago 221-415 (7/16\").",
            ru: "Протяните ввод ЖЁЛТЫЙ 12/2 (~45 фут) в JB-BATH и соедините 4 кабеля + поводок корпуса через 3× Wago 221-415 (зачистка 11 мм до упора)."
          },
          {
            id: "e1c",
            en: "Install Panasonic BFAN at " + fmtIn(fan.xIn) + " E × " + fmtIn(fan.yIn) + " S, pull YELLOW 12/2 (~14 ft) to V1 LOAD, and land leads with 2× Wago 221-412 + 1× 221-413.",
            es: "Instala extractor BFAN en " + fmtIn(fan.xIn) + " E × " + fmtIn(fan.yIn) + " S, tiende AMARILLO 12/2 (~14 pies) a V1 LOAD y conecta con 2× Wago 221-412 + 1× 221-413.",
            ru: "Установите вытяжку BFAN, протяните ЖЁЛТЫЙ 12/2 (~14 фут) к V1 LOAD и подключите через 2× Wago 221-412 + 1× 221-413."
          },
          {
            id: "e1d",
            en: "Install ceiling box BLT at " + fmtIn(blt.xIn) + " E × " + fmtIn(blt.yIn) + " S, pull YELLOW 12/2 (~16 ft) to BSW Switch 1, and land fixture with 2× Wago 221-412 + 1× 221-413.",
            es: "Instala caja de techo BLT en " + fmtIn(blt.xIn) + " E × " + fmtIn(blt.yIn) + " S, tiende AMARILLO 12/2 (~16 pies) a BSW 1 y conecta con 2× Wago 221-412 + 1× 221-413.",
            ru: "Установите коробку BLT, протяните ЖЁЛТЫЙ 12/2 (~16 фут) к BSW 1 и подключите светильник через 2× Wago 221-412 + 1× 221-413."
          }
        ],
        guardEn: "WAGO 221 & 20A RULE: Strip every conductor exactly 7/16\" (11mm) using the side gauge on the Wago 221, verify copper reaches the clear top window with zero bare copper exposed below, and use 100% YELLOW 12/2.",
        guardEs: "REGLA WAGO 221 Y 20A: Pela cada conductor exactamente 7/16\" (11mm) con la guía lateral del Wago 221, verifica que el cobre llegue al tope transparente sin cobre expuesto afuera y usa 100% AMARILLO 12/2.",
        guardRu: "ПРАВИЛО WAGO 221 И 20А: Зачищайте жилы ровно на 11 мм по шаблону на корпусе Wago 221 до упора без оголённой меди снаружи; везде ЖЁЛТЫЙ 12/2.",
        checkEn: "Ceiling & Attic Done: JB-BATH, BFAN (to V1 LOAD), and BLT (to BSW Switch 1) wired in YELLOW 12/2.",
        checkEs: "Techo y Ático Listo: JB-BATH, BFAN (a V1 LOAD) y BLT (a BSW Apagador 1) cableados en AMARILLO 12/2.",
        checkRu: "Потолок готов: JB-BATH, BFAN (к V1 LOAD) и BLT (к клавише 1 BSW) разведены жёлтым кабелем 12/2."
      },
      {
        num: 2,
        pillEn: "2. West Sink Wall",
        pillEs: "2. Muro Oeste",
        pillRu: "2. Западная стена",
        badgeEn: "Step 2 of 4 · Face West Sink Wall (CL = 22-3/4\" · ← S | N →)",
        badgeEs: "Paso 2 de 4 · De Frente al Muro Oeste de Lavabo (Eje = 22-3/4\" · ← S | N →)",
        badgeRu: "Шаг 2 из 4 · Лицом к западной стене раковины (Ось = 22-3/4\" · ← Ю | С →)",
        titleEn: "West Sink Wall — V1 GFCI @ 48\" (LINE + LOAD->BFAN) & Sconces @ 65\" (BSW Switch 2)",
        titleEs: "Muro Oeste — V1 GFCI a 48\" (LINE + LOAD->BFAN) y Arbotantes a 65\" (BSW Apagador 2)",
        titleRu: "Западная стена — Розетка V1 на 48\" (LINE + LOAD->BFAN) и парные бра на 65\" (Клавиша 2 BSW)",
        svgFn: buildStep2WestWallSvg,
        whereEn: "Stand facing WEST toward the sink wall (Left = SW door casing 0\", Right = 35\" wet-zone stop; sink/mirror centerline = 22-3/4\" from SW casing).",
        whereEs: "Párate mirando al OESTE hacia el muro del lavabo (Izquierda = marco puerta SO 0\", Derecha = tope húmedo 35\"; eje espejo = 22-3/4\").",
        whereRu: "Встаньте лицом на ЗАПАД к стене раковины (слева — наличник двери 0\", ось зеркала = 22-3/4\").",
        grab: [
          t("V1 SLIM GFCI PRESSURE-PLATE CLAMPS (2× 12/2 CABLES): Strip 1/2\", clamp straight under brass/silver screw-driven pressure plates (ZERO push-in backstabs!) — JB-BATH (~18 ft) on LINE, BFAN (~14 ft) on LOAD · Ground: 1× Wago 221-413 (strip 7/16\": 2 cable grounds + 12 AWG pigtail to V1 green screw)", "V1 GFCI MORDAZAS DE PLACA (2 CABLES 12/2): Pelar 1/2\" bajo placas atornilladas (¡CERO inserción trasera!) — JB-BATH en LINE, BFAN en LOAD · Tierra: 1× Wago 221-413 (pelar 7/16\": 2 tierras + cola 12 AWG)", "V1 УЗО ПРИЖИМНЫЕ ПЛАСТИНЫ: Зачистка 1/2\" под винтовые пластины (без самозажимов!) — ввод на LINE, BFAN на LOAD · Земля: 1× Wago 221-413 (11 мм)"),
          t("B20-R FEED-THROUGH (" + fmtIn(br.stIn) + ") + B20-L END (" + fmtIn(bl.stIn) + ") @ " + shortTapeH(br.affIn) + ": 2× 4\"×1-1/2\" (15.5 cu in) or 4\"×2-1/8\" (21.5 cu in) metal octagon boxes w/ 3/8\" NM clamps & #10-32 pigtails (0 pancake boxes — 6 cu in fails CEC 314.16(B)!) · B20-R = 2× 221-413 + 1× 221-415 · B20-L = 2× 221-412 + 1× 221-413", "ARBOTANTES B20-R (PASO) Y B20-L (FINAL): 2× cajas octagonales metálicas 4\"×1-1/2\" (15.5 plg³) o 4\"×2-1/8\" (21.5 plg³) c/ conectores 3/8\" y colas #10-32 (¡0 cajas planas pancake!) · B20-R = 2× 221-413 + 1× 221-415 · B20-L = 2× 221-412 + 1× 221-413", "БРА B20-R и B20-L: Металлические восьмигранные коробки 4\"×1-1/2\" (15.5 дюйм³, без плоских коробок 1/2\"!) · Wago 221-413/415 и 221-412/413"),
          t("Check 2×6 wood blocking between sconces (50\"–74\" AFF) for surface-mounted 16\"×24\" B19 mirror cabinet", "Verifica refuerzo sólido 2×6 entre arbotantes (50\"–74\" SNPT) para botiquín sobrepuesto B19 de 16\"×24\"", "Проверьте закладную 2×6 между бра (50\"–74\" AFF) под навесной шкаф B19")
        ],
        actions: [
          {
            id: "e2a",
            en: "Install 1-gang deep box V1 + 1/2\" ring at " + fmtIn(v1.stIn) + " North of SW casing and " + shortTapeH(v1.affIn) + " (above 43\" wainscot cap).",
            es: "Instala caja profunda V1 + anillo 1/2\" a " + fmtIn(v1.stIn) + " de chambrana SO y " + shortTapeH(v1.affIn) + " (arriba del remate 43\").",
            ru: "Установите глубокую коробку V1 с кольцом 1/2\" в " + fmtIn(v1.stIn) + " от наличника на высоте " + shortTapeH(v1.affIn) + "."
          },
          {
            id: "e2b",
            en: "Land JB-BATH 12/2 on V1 LINE clamps, BFAN 12/2 on V1 LOAD clamps, and tie grounds + pigtail in 1× Wago 221-413.",
            es: "Conecta 12/2 de JB-BATH en mordazas V1 LINE, 12/2 de BFAN en V1 LOAD y une tierras + cola en 1× Wago 221-413.",
            ru: "Подключите ввод на V1 LINE, линию BFAN на V1 LOAD, а земли соедините через 1× Wago 221-413."
          },
          {
            id: "e2c",
            en: "Install 4\"×1-1/2\" (15.5 cu in) metal octagon boxes B20-R (" + fmtIn(br.stIn) + ") & B20-L (" + fmtIn(bl.stIn) + ") at " + shortTapeH(br.affIn) + " w/ #10-32 pigtails (zero 1/2\" pancake boxes!).",
            es: "Instala cajas octagonales metálicas 4\"×1-1/2\" (15.5 plg³) B20-R (" + fmtIn(br.stIn) + ") y B20-L (" + fmtIn(bl.stIn) + ") a " + shortTapeH(br.affIn) + " con colas #10-32 (¡cero cajas planas!).",
            ru: "Установите восьмигранные коробки 4\"×1-1/2\" (15.5 дюйм³) B20-R и B20-L на " + shortTapeH(br.affIn) + " с поводками #10-32 (без плоских коробок!)."
          },
          {
            id: "e2d",
            en: "Pull YELLOW 12/2 (~26 ft) BSW-2 -> B20-R -> B20-L; connect B20-R with 2× Wago 221-413 + 1× 221-415 and B20-L with 2× 221-412 + 1× 221-413.",
            es: "Tiende AMARILLO 12/2 (~26 pies) BSW-2 -> B20-R -> B20-L; usa 2× Wago 221-413 + 1× 221-415 en B20-R y 2× 221-412 + 1× 221-413 en B20-L.",
            ru: "Протяните ЖЁЛТЫЙ 12/2 (~26 фут) к B20-R -> B20-L; соедините через Wago 221-413/415 в B20-R и 221-412/413 в B20-L."
          }
        ],
        guardEn: "Keep V1 at 48\" AFF above the 43\" wainscot cap, NEVER use 1/2\" pancake boxes at B20-R/L (CEC 314.16(B)), and connect ONLY over-tub sensor fan BFAN to V1 LOAD so sconces stay off GFCI LOAD.",
        guardEs: "Mantén V1 a 48\" SNPT, NUNCA uses cajas planas de 1/2\" en B20-R/L (CEC 314.16(B)), y conecta SOLO el extractor BFAN en V1 LOAD.",
        guardRu: "Держите V1 на 48\" AFF, не ставьте плоские коробки 1/2\" на B20-R/L и подключайте к V1 LOAD только вытяжку BFAN.",
        checkEn: "West Sink Wall Done: V1 (LINE + LOAD->BFAN), B20-R, and B20-L wired in YELLOW 12/2.",
        checkEs: "Muro Oeste Listo: V1 (LINE + LOAD->BFAN), B20-R y B20-L cableados en AMARILLO 12/2.",
        checkRu: "Западная стена готова: V1 (LINE + LOAD->BFAN), B20-R и B20-L разведены ЖЁЛТЫМ 12/2."
      },
      {
        num: 3,
        pillEn: "3. East Toilet Wall",
        pillEs: "3. Muro Este",
        pillRu: "3. Восточная стена",
        badgeEn: "Step 3 of 4 · Face East Toilet Wall (← N 35\" Stop | S 82-1/8\" →)",
        badgeEs: "Paso 3 de 4 · De Frente al Muro Este de Inodoro (← N Tope 35\" | S 82-1/8\" →)",
        badgeRu: "Шаг 3 из 4 · Лицом к восточной стене унитаза (← С 35\" | Ю 82-1/8\" →)",
        titleEn: "East Toilet Wall — Dedicated Pre-Tile YELLOW 12/2 Leg for T1 Bidet GFCI",
        titleEs: "Muro Este — Ramal Independiente AMARILLO 12/2 para T1 Bidet GFCI",
        titleRu: "Восточная стена — Отдельная ветка ЖЁЛТЫЙ 12/2 для розетки биде T1",
        svgFn: buildStep3EastWallSvg,
        whereEn: "Turn around to face EAST (Left = 35\" tile plumb stop, Right = SE corner 82-1/8\" S of North wall). Measure South from the North tub wall.",
        whereEs: "Gira para mirar al ESTE (Izquierda = tope de azulejo 35\", Derecha = esquina SE 82-1/8\" desde el Norte). Mide hacia el Sur desde el Muro Norte.",
        whereRu: "Повернитесь лицом на ВОСТОК (слева — край плитки 35\", справа — ЮВ угол 82-1/8\"). Отмеряйте от северной стены.",
        grab: [
          t("DEDICATED T1 LEG: YELLOW 12/2 Cu NM-B (20A) · cut ~22 ft · T1 -> straight UP furred East wall into Attic JB-BATH", "RAMAL PROPIO T1: AMARILLO 12/2 (20A) · corte ~22 pies · T1 -> sube directo por muro Este engrosado hasta JB-BATH", "ОТДЕЛЬНАЯ ВЕТКА T1: ЖЁЛТЫЙ 12/2 (20А) · ~22 фут · T1 -> прямо вверх в JB-BATH"),
          t("Box & Slim GFCI Pressure-Plate Clamp (0 Wagos at T1): 1-gang deep vertical box + 1/2\" ring + 20A Slim GFCI — strip 1/2\", clamp single 12/2 directly under T1 LINE brass/silver pressure plates + green ground screw (zero push-in backstabs; LOAD taped shut)", "Caja y Mordaza de Placa (0 Wagos en T1): Caja vertical + anillo 1/2\" + GFCI 20A — pelar 1/2\" directo bajo placas T1 LINE + tornillo verde (cero inserción trasera; LOAD encintado)", "Коробка и винтовой зажим (0 Wago в T1): Зачистка 1/2\" под прижимные пластины T1 LINE + винт земли (LOAD заклеен)")
        ],
        actions: [
          {
            id: "e3a",
            en: "Verify J-01 1-5/8\" furring plane first so T1 box face sits flush with 1/2\" Mold-Guard drywall + 3-bay wainscot panel.",
            es: "Verifica primero el plomo del engrosado J-01 de 1-5/8\" para que la caja T1 asiente al ras del panel.",
            ru: "Проверьте плоскость обрешётки J-01 (1-5/8\"), чтобы коробка T1 встала заподлицо с обшивкой."
          },
          {
            id: "e3b",
            en: "Install vertical 1-gang deep box T1 at " + fmtIn(t1.yIn) + " South of North wall and " + shortTapeH(t1.affIn) + " (>36\" from tub rim).",
            es: "Instala caja vertical profunda T1 a " + fmtIn(t1.yIn) + " Sur del Muro Norte y " + shortTapeH(t1.affIn) + " (>36\" de la tina).",
            ru: "Установите вертикальную коробку T1 в " + fmtIn(t1.yIn) + " от северной стены на высоте " + shortTapeH(t1.affIn) + " (>36\" от ванны)."
          },
          {
            id: "e3c",
            en: "Pull a dedicated continuous YELLOW 12/2 (~22 ft) leg from T1 straight up into Attic JB-BATH before closing walls.",
            es: "Tiende un ramal continuo independiente AMARILLO 12/2 (~22 pies) desde T1 directo hasta JB-BATH antes de cerrar.",
            ru: "Протяните отдельную цельную ветку ЖЁЛТЫЙ 12/2 (~22 фут) от T1 прямо в чердачную коробку JB-BATH."
          },
          {
            id: "e3d",
            en: "Label the T1 cable inside JB-BATH \"T1 BIDET 12/2 — SPARE #19 READY\" and land T1 strictly on LINE terminals.",
            es: "Etiqueta el cable dentro de JB-BATH \"T1 BIDET 12/2 — SPARE #19 READY\" y conecta T1 únicamente en LINE.",
            ru: "Подпишите кабель в JB-BATH «T1 BIDET 12/2 — SPARE #19 READY» и подключите T1 строго на клеммы LINE."
          }
        ],
        guardEn: "NEC 406.9(C) & Split-Ready Rule: Keep T1 >36\" horizontally from the 32\" tub rim, and never daisy-chain T1 off V1 so T1 can move to Spare #19 later with zero wall demo.",
        guardEs: "NEC 406.9(C) y Reserva #19: Mantén T1 a >36\" del borde de tina y nunca puentées T1 desde V1 para poder separarlo a Reserva #19 sin romper muro.",
        guardRu: "Держите T1 далее 36\" от края ванны и ведите отдельной линией в JB-BATH без шлейфа от V1.",
        checkEn: "East Wall Done: T1 mounted at " + fmtIn(t1.yIn) + " S, dedicated YELLOW 12/2 leg tagged inside JB-BATH.",
        checkEs: "Muro Este Listo: T1 fijo en " + fmtIn(t1.yIn) + " S con su ramal propio AMARILLO 12/2 etiquetado en JB-BATH.",
        checkRu: "Восточная стена готова: T1 закреплён, отдельная линия ЖЁЛТЫЙ 12/2 подписана в JB-BATH."
      },
      {
        num: 4,
        pillEn: "4. South Switch & Photo",
        pillEs: "4. Muro Sur y Foto",
        pillRu: "4. Юг и фото",
        badgeEn: "Step 4 of 4 · Face South Door Wall · BSW 2-Gang on East 32-5/8\" Pier & Photo Gate",
        badgeEs: "Paso 4 de 4 · Muro Sur · Apagador Doble BSW en Mocheta Este 32-5/8\" y Foto Abierta",
        badgeRu: "Шаг 4 из 4 · Южная стена · Выключатель BSW на восточном простенке 32-5/8\" и фотоконтроль",
        titleEn: "South Door Wall — BSW on East Pier (16-5/16\" from SE · Switch 1 = Ceiling, Switch 2 = Vanity)",
        titleEs: "Muro Sur — BSW en Mocheta Este (16-5/16\" de SE · 1 = Luz Techo, 2 = Arbotantes)",
        titleRu: "Южная стена — BSW на восточном простенке (16-5/16\" от ЮВ · 1 = Потолок, 2 = Бра)",
        svgFn: buildStep4SouthWallSvg,
        whereEn: "Turn right to face SOUTH toward the 28\" outward-swing door (Left = East SE corner 0\" & 32-5/8\" 2-bay pier; Right = West SW corner). Door hinges sit on RIGHT (West jamb) and door knob on LEFT (East jamb) right beside BSW!",
        whereEs: "Gira mirando al SUR hacia la puerta abatible de 28\" (Izquierda = esquina SE 0\" y mocheta Este de 32-5/8\"; Derecha = esquina SO). ¡Bisagras a la DERECHA (Oeste) y perilla a la IZQUIERDA (Este) junto a BSW!",
        whereRu: "Встаньте лицом на ЮГ к двери 28\" наружу (слева — ЮВ угол 0\" и восточный простенок 32-5/8\"; петли справа на западе, ручка слева у BSW!).",
        grab: [
          t("BSW 3-CABLE BOX (ON/OFF SWITCHES ONLY): Deep 2-gang + 1/2\" ring centered on East pier @ " + fmtIn(bsw.fromSeIn) + " from SE (" + fmtIn(bsw.xIn) + " E of SW), " + shortTapeH(bsw.affIn) + " · Gang 1 = ON/OFF-Only Title 24 §160.5(a) manual-ON vacancy ON/OFF switch (Lutron MS-VPS2H -> BLT ~16 ft) · Gang 2 = Plain Decora single-pole ON/OFF paddle switch (B20 ~26 ft) · JB-BATH feed IN (~16 ft)", "CAJA DOBLE BSW (SOLO APAGADORES ON/OFF NO REGULABLES): Profunda + anillo 1/2\" en mocheta Este a " + fmtIn(bsw.fromSeIn) + " de SE, " + shortTapeH(bsw.affIn) + " · Módulo 1 = Apagador ON/OFF con sensor de vacancia manual Título 24 §160.5(a) (Lutron MS-VPS2H -> BLT) · Módulo 2 = Apagador sencillo Decora ON/OFF (B20)", "КОРОБКА BSW (ТОЛЬКО ВЫКЛЮЧАТЕЛИ ВКЛ/ВЫКЛ): Пост 1 = выключатель с датчиком присутствия Title 24 Lutron MS-VPS2H (BLT) · Пост 2 = обычный клавишный выключатель Decora ВКЛ/ВЫКЛ (B20)"),
          t("BSW WAGO 221 LEVER MAP (strip 7/16\" / 11mm to clear top stop): Constant Hot (3 wires) = 1× Wago 221-413 · Switched Hots (Sw1 -> BLT & Sw2 -> B20) = 2× Wago 221-412 · Neutrals (3 Whites + vacancy neutral) = 1× Wago 221-415 · Grounds (3 cables + 2 switches = 5) = 1× Wago 221-415", "MAPA WAGO 221 EN BSW (pelar 7/16\" / 11mm hasta el tope): Fase viva (3) = 1× Wago 221-413 · Regresos (BLT y B20) = 2× 221-412 · Neutros = 1× 221-415 · Tierras (5) = 1× 221-415", "СХЕМА WAGO 221 В BSW: Фаза (3) = 1× 221-413 · Отходящие (2) = 2× 221-412 · Нули = 1× 221-415 · Земли (5) = 1× 221-415")
        ],
        actions: [
          {
            id: "e4a",
            en: "Verify 28\" outward door has West hinges (right) and East knob (left), then install deep 2-gang BSW + 1/2\" ring at " + fmtIn(bsw.fromSeIn) + " West of SE, " + shortTapeH(bsw.affIn) + ".",
            es: "Verifica puerta 28\" con bisagras al Oeste y perilla al Este, e instala caja doble BSW + anillo 1/2\" a " + fmtIn(bsw.fromSeIn) + " de SE, " + shortTapeH(bsw.affIn) + ".",
            ru: "Проверьте петли двери 28\" справа (Запад) и ручку слева (Восток), установите коробку BSW в " + fmtIn(bsw.fromSeIn) + " от ЮВ на " + shortTapeH(bsw.affIn) + "."
          },
          {
            id: "e4b",
            en: "Pull YELLOW 12/2 (~16 ft) feed from JB-BATH into BSW; splice Constant Hot in 1× Wago 221-413, Neutrals in 1× 221-415, Grounds in 1× 221-415, and Switched Hots in 2× 221-412 (Sw1=Title 24 MS-VPS2H vacancy ON/OFF to BLT, Sw2=plain ON/OFF to B20).",
            es: "Tiende línea viva AMARILLO 12/2 (~16 pies) a BSW; une Fase en 1× Wago 221-413, Neutros en 1× 221-415, Tierras en 1× 221-415 y Regresos en 2× 221-412 (Sw1=sensor vacancia MS-VPS2H ON/OFF a BLT, Sw2=apagador sencillo ON/OFF a B20).",
            ru: "Заведите 12/2 в BSW; соберите фазу в 1× Wago 221-413, нули в 1× 221-415, земли в 1× 221-415 и выходы выключателей ВКЛ/ВЫКЛ в 2× 221-412."
          },
          {
            id: "e4c",
            en: "Verify JB-BATH feeds V1 LINE (with BFAN on V1 LOAD), T1 LINE-only (LOAD taped shut), and BSW directly so lights never go dark.",
            es: "Verifica que JB-BATH alimente V1 LINE (BFAN en V1 LOAD), T1 solo LINE (LOAD encintado) y BSW directo para no quedar a oscuras.",
            ru: "Проверьте схему JB-BATH: V1 LINE (вытяжка BFAN на V1 LOAD), T1 только LINE и прямое питание света на BSW."
          },
          {
            id: "e4d",
            en: "Install 1/16\" nail plates, firestop attic holes, and photograph all 7 open-wall boxes + JB-BATH with a tape measure.",
            es: "Instala placas metálicas 1/16\", sella pases al ático y fotografía las 7 cajas abiertas + JB-BATH con cinta métrica.",
            ru: "Поставьте пластины 1/16\", огнезащиту и снимите все 7 открытых коробок + JB-BATH с рулеткой."
          }
        ],
        guardEn: "ZERO DOUBLE-GFCI & ZERO DARK-ROOM TRIP: Dining Subpanel #13 uses standard 20A Eaton BR120; T1 is LINE-only, V1 LOAD feeds ONLY over-tub BFAN, and both BSW light gangs stay 100% off GFCI LOAD.",
        guardEs: "CERO DOBLE GFCI Y CERO APAGÓN: Breaker estándar 20A BR120 en #13; T1 solo LINE, V1 LOAD alimenta SOLO extractor BFAN, y ambos apagadores de luz en BSW quedan fuera de LOAD.",
        guardRu: "БЕЗ ТЕМНОТЫ ПРИ СРАБАТЫВАНИИ УЗО: Т1 только на LINE, к V1 LOAD подключена только вытяжка BFAN, а обе клавиши света BSW идут мимо УЗО.",
        checkEn: "Complete: All 7 Bathroom #13 boxes + JB-BATH roughed in 100% YELLOW 12/2, nail-plated, and photographed.",
        checkEs: "Completo: Las 7 cajas #13 del baño + JB-BATH cableadas 100% en AMARILLO 12/2, con placas y fotografiadas.",
        checkRu: "Готово: Все 7 точек линии #13 + JB-BATH разведены 100% ЖЁЛТЫМ 12/2, защищены пластинами и сняты на фото."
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
          '<li style="margin-bottom:5px;"><strong>' + esc(t("3. Metal Box Bonding (4-11/16\" 42 cu in JB-BATH, BLT & Metal Sconce Boxes):", "3. Puesta a Tierra de Cajas Metálicas (JB-BATH 4-11/16\" 42 plg³, BLT y Arbotantes):", "3. Заземление металлических коробок (JB-BATH 42 дюйм³):")) + '</strong> ' +
            esc(t("Use 3/8\" NM cable clamps on every knockout + #10-32 green ground screw with 6\" solid 12 AWG pigtail landed into one lever of the box's Wago 221-415 / 221-413 ground connector.", "Conector NM 3/8\" en cada entrada + tornillo verde #10-32 con cola 6\" 12 AWG hacia un puerto del Wago de tierras.", "Сальники 3/8\" на вводах + зелёный винт #10-32 с поводком 6\" 12 AWG в порт клеммы Wago земли.")) + '</li>' +
          '<li><strong>' + esc(t("4. Title 24 §160.5(a) ON/OFF Switches, Sconce Boxes & Nail Plates:", "4. Apagadores ON/OFF Título 24 §160.5(a), Cajas Octagonales y Placas:", "4. Выключатели Title 24 §160.5(a), коробки бра и пластины:")) + '</strong> ' +
            esc(t("BSW Gang 1 uses a non-dimming Title 24 manual-ON vacancy ON/OFF switch (Lutron MS-VPS2H -> BLT); Gang 2 uses a plain Decora ON/OFF paddle switch (B20). Use 4\"×1-1/2\" (15.5 cu in) metal octagon sconce boxes (0 pancake boxes), keep JB-BATH >=1-1/2\" below flat roof deck, and add 1/16\" steel nail plates wherever <1-1/4\" from stud face.", "BSW 1 usa apagador ON/OFF con sensor de vacancia manual Título 24 (Lutron MS-VPS2H -> BLT) y BSW 2 apagador sencillo Decora ON/OFF (B20). Usa cajas octagonales metálicas 4\"×1-1/2\" (15.5 plg³, 0 cajas planas), mantén JB-BATH >=1-1/2\" bajo techo y pon placas 1/16\" si <1-1/4\".", "Пост 1 BSW — выключатель ВКЛ/ВЫКЛ с датчиком присутствия Lutron MS-VPS2H; Пост 2 — клавишный выключатель ВКЛ/ВЫКЛ. Коробки бра 4\"×1-1/2\" (15.5 дюйм³).")) + '</li>' +
        '</ul>' +
      '</div>' +
    '</details>';
  }

  function renderElecMaterials() {
    var bom = (state.data && Array.isArray(state.data.materials_bom)) ? state.data.materials_bom : [];
    var nonRegRx = new RegExp(["dim", "mer|aten", "uador|MSCL"].join(""), "i");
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
        '<tr><td><strong>' + esc(t("Wago 221 Lever Connectors (24–12 AWG, 20A UL)", "Conectores de Palanca Wago 221 (24–12 AWG, 20A UL)", "Рычажные клеммы Wago 221 (24–12 AWG, 20А)")) + '</strong></td><td><code>221-412 (2p) · 221-413 (3p) · 221-415 (5p)</code></td><td>8× 412 · 6× 413 · 6× 415</td></tr>';
    } else {
      html += '<tr><td><strong>YELLOW 12/2 Cu NM-B (20A)</strong></td><td><code>100% of #13 runs (zero 14/2)</code></td><td>~145 ft</td></tr>' +
        '<tr><td><strong>Eaton BR120 + 2× 20A Slim GFCIs</strong></td><td><code>BR120 + V1 (LOAD->BFAN) + T1 (LINE-only)</code></td><td>1 + 2</td></tr>' +
        '<tr><td><strong>BSW Title 24 Vacancy ON/OFF + Plain Decora ON/OFF Switch</strong></td><td><code>Lutron MS-VPS2H (BLT) + Single-Pole Decora ON/OFF (B20)</code></td><td>1 + 1</td></tr>' +
        '<tr><td><strong>Wago 221 Lever Connectors (20A UL)</strong></td><td><code>221-412 (2p) · 221-413 (3p) · 221-415 (5p)</code></td><td>8× 412 · 6× 413 · 6× 415</td></tr>' +
        '<tr><td><strong>4-11/16"×2-1/8" Metal JB-BATH (42 cu in) + 2× 4"×1-1/2" Octagon + 5 Boxes</strong></td><td><code>Blank cover + #10-32 ground screws (0 pancake boxes)</code></td><td>1 + 7</td></tr>';
    }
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
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:10px;border-left:4px solid #ca8a04;">' +
        '<div class="u4h-info-title">' + esc(t("Exact Wire Gauge (YELLOW 12/2), Cut Length, Box & Connection Type", "Calibre Exacto (AMARILLO 12/2), Largo, Caja y Tipo de Conexión", "Точный кабель (ЖЁЛТЫЙ 12/2), длина, коробки и тип клемм")) + '</div>' +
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
      holdEl.innerHTML = '<strong>' + esc(t("20A Wire & Wago Rule (Circuit #13):", "Regla 20A y Wago (Circuito #13):", "Правило 20А и Wago (Линия #13):")) + '</strong> ' +
        esc(t("Use ONLY YELLOW 12/2 Cu NM-B on EVERY Bathroom box, switch, fan, and sconce leg (NEVER 14/2 White!) · JB-BATH = 4-11/16\"×2-1/8\" metal (42 cu in) · T1 LINE-only · V1 LOAD -> BFAN ONLY · BSW lights 100% off GFCI LOAD.",
              "Usa SOLO AMARILLO 12/2 Cu NM-B en CADA punto del baño (¡NUNCA 14/2!) · JB-BATH metálica 4-11/16\" (42 plg³) · T1 solo LINE · V1 LOAD alimenta SOLO BFAN · Luces BSW fuera de LOAD.",
              "ТОЛЬКО ЖЁЛТЫЙ 12/2 на всех точках ванной · JB-BATH металл 4-11/16\" (42 дюйм³) · T1 только LINE · На V1 LOAD только BFAN · Свет BSW мимо УЗО."));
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
