(function () {
  "use strict";

  /* ═══════════════════════════════════════════════════════════════════════════
   * UNIT 4 — BATHROOM 43" WAINSCOT, DOOR & CASING PLAN (Focused 5-Step Guide)
   * Hydrates live from U4PlanNav.loadPlanTruth("bathroom-wainscot") -> bathroom-plan-data.json.
   * 1 Step = 1 Physical Section / 1 Wall at a Time:
   *   Step 1: Prep (28" Outward Door, J-01 1-5/8" 12"->10" WC Furring, 1x6 Casing, Blocking)
   *   Step 2: 3-Wall Blue-Tape Check & At the Saw 18-Stick x 96" Cut Sheet
   *   Step 3: Face West Sink Wall (45-1/2", 3 Bays · <- S 0" | N 45-1/2" ->)
   *   Step 4: Face East Toilet Wall (47-1/8", 3 Bays · <- N 35" | S 82-1/8" ->)
   *   Step 5: Face South Door Pier (32-5/8", 2 Bays) + BM OC-65 Paint & Silicone
   * Zero crew names, zero shift dates, zero prices, zero Master-Plan lumping.
   * ═══════════════════════════════════════════════════════════════════════════ */

  var UI_KEY = "u4_ui_bwain_v1";
  var IMG_CONCEPTS = "../../documents/bathroom/owner-endorsed-concepts/";

  var state = {
    lang: "en",
    view: "steps",
    stepIdx: 0,
    combo: "A",
    showAll: false,
    huddle: false,
    checked: {},
    data: null,
    liveRev: "rev-20261130-bath-wainscot-r4",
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
      window.localStorage.setItem(UI_KEY, JSON.stringify({ stepIdx: state.stepIdx, combo: state.combo, checked: state.checked }));
    } catch (_) {}
  }

  function loadProgress() {
    try {
      var p = JSON.parse(window.localStorage.getItem(UI_KEY) || "null");
      if (p && typeof p === "object") {
        if (typeof p.stepIdx === "number" && p.stepIdx >= 0 && p.stepIdx <= 4) state.stepIdx = p.stepIdx;
        if (p.combo === "B" || p.combo === "A") state.combo = p.combo;
        if (p.checked && typeof p.checked === "object") state.checked = p.checked;
      }
    } catch (_) {}
  }

  function applyLiveBathroomData(data, meta, truth) {
    if (!data || typeof data !== "object") return false;
    state.liveRev = String((meta && meta.baseRev) || data.revision || data.base_rev || state.liveRev);
    state.liveSource = String((truth && truth.source) || (meta && meta.source) || "live");
    state.data = data;
    render();
    return true;
  }

  function badgeSvg(x, y, txt, bg, fg) {
    var w = Math.max(96, Math.round(String(txt).length * 5.6 + 14));
    return '<g><rect x="' + (x - w / 2).toFixed(1) + '" y="' + (y - 9).toFixed(1) + '" width="' + w + '" height="18" rx="4" fill="' + (bg || "#0f172a") + '"/>' +
      '<text x="' + x.toFixed(1) + '" y="' + (y + 3.5).toFixed(1) + '" text-anchor="middle" font-size="8.3" font-weight="800" font-family="ui-monospace,monospace" fill="' + (fg || "#ffffff") + '">' + esc(txt) + '</text></g>';
  }

  /* ── 5 SINGLE-SECTION 1:1 PROGRAMMATIC SVGS (scaleX === scaleY) ── */
  function buildStep1PrepSvg() {
    var S = 4.0, ox = 84, oy = 40, W = 72.125, H = 82.125;
    var svgW = Math.round(ox * 2 + W * S + 16), svgH = Math.round(oy + (H + 32) * S + 28);
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var doorHingeX = 7.5, doorLatchX = 35.5, bswX = 55.8125;
    var swingArc = "M " + bx(doorLatchX).toFixed(1) + " " + by(H).toFixed(1) + " A " + (28 * S).toFixed(1) + " " + (28 * S).toFixed(1) + " 0 0 1 " + bx(doorHingeX).toFixed(1) + " " + by(H + 28).toFixed(1);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Bathroom Door, J-01 Furring, Casing and Blocking Plan">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 1 · DOOR, J-01 WC FURRING, 1×6 CASING &amp; BLOCKING (1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>' +
      '<rect x="' + (ox - 6) + '" y="' + by(4).toFixed(1) + '" width="12" height="' + (26 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="2"/>' +
      '<text x="' + bx(24).toFixed(1) + '" y="' + by(18).toFixed(1) + '" font-size="8.8" font-weight="800" fill="#92400e">Frosted Window + Solid 1×6 Pine Casing (43" Sill)</text>' +
      '<rect x="' + (ox - 5) + '" y="' + by(42).toFixed(1) + '" width="10" height="' + (28 * S).toFixed(1) + '" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>' +
      '<text x="' + bx(6).toFixed(1) + '" y="' + by(55).toFixed(1) + '" font-size="8.6" font-weight="800" fill="#166534">2×6 Blocking: 16"×24" B19 + Pedestal</text>' +
      '<rect x="' + (bx(W) - 1.625 * S).toFixed(1) + '" y="' + by(35).toFixed(1) + '" width="' + (1.625 * S).toFixed(1) + '" height="' + (47.125 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>' +
      badgeSvg(bx(47), by(57), "J-01 EAST FURRING 1-5/8\": 12\" -> 10-3/8\" ROUGH / 10\" FINISHED", "#dc2626", "#ffffff") +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorLatchX).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#ffffff" stroke-width="5"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorHingeX).toFixed(1) + '" y2="' + by(H + 28).toFixed(1) + '" stroke="#15803d" stroke-width="3"/>' +
      '<path d="' + swingArc + '" fill="none" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 3"/>' +
      '<circle cx="' + bx(doorLatchX - 2).toFixed(1) + '" cy="' + by(H + 2).toFixed(1) + '" r="3.5" fill="#b45309"/>' +
      '<rect x="' + (bx(bswX) - 11).toFixed(1) + '" y="' + (by(H) - 10).toFixed(1) + '" width="22" height="10" rx="2" fill="#0f766e"/>' +
      '<text x="' + bx(bswX).toFixed(1) + '" y="' + (by(H) - 14).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#0f766e">BSW 2-Gang (16-5/16" W of SE)</text>' +
      badgeSvg(bx(36), by(73), "28\" OUTWARD DOOR · WEST HINGES / EAST KNOB BESIDE BSW", "#15803d", "#ffffff") +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 8) + '" text-anchor="middle" font-size="9" font-weight="800" fill="#475569">Return oversized 20"×32" mirror #6766937 · 1/2" Mold-Guard delivery Dec 7</text>' +
    '</svg></div>';
  }

  function buildStep2StackAndSawSvg() {
    var S = 5.2, ox = 64, oy = 40;
    var svgW = 580, svgH = 290;
    function sy(aff) { return oy + (43 - aff) * S; }
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 2 1:1 43-Inch Wainscot Vertical Stack and 18-Stick Cut Rule">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="290" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">STEP 2 · 43" VERTICAL STACK (1:1) &amp; 18-STICK SAW PREP</text>' +
      '<rect x="' + ox + '" y="' + sy(43).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (0.75 * S).toFixed(1) + '" fill="#0f766e"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + (sy(42.5) + 4).toFixed(1) + '" font-size="9" font-weight="800" fill="#0f766e">42-1/4"–43" Cap Nose (3/4" × 1-1/2") + Cove</text>' +
      '<rect x="' + ox + '" y="' + sy(42.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (5.75 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + (sy(39.4) + 4).toFixed(1) + '" font-size="9" font-weight="700" fill="#334155">36-1/2"–42-1/4" Top Rail: 1×6 + Cove (#8167)</text>' +
      '<rect x="' + ox + '" y="' + sy(36.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.4"/>' +
      '<rect x="' + (ox + 10.75 * S).toFixed(1) + '" y="' + sy(36.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.4"/>' +
      '<rect x="' + (ox + 21.5 * S).toFixed(1) + '" y="' + sy(36.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.4"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(25).toFixed(1) + '" font-size="9.1" font-weight="800" fill="#0f172a">Stiles: 1×3 × 29-1/4" (11 Total: 4 W + 4 E + 3 S)</text>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(19.5).toFixed(1) + '" font-size="8.6" font-weight="700" fill="#0369a1">3 × 29-1/4" = 87-3/4" &lt;= 96" Stick · Blue-Tape Check First!</text>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(14).toFixed(1) + '" font-size="8.7" font-weight="800" fill="#b91c1c">2 Coats Oil/Shellac Primer on ALL Cut Ends</text>' +
      '<rect x="' + ox + '" y="' + sy(7.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.6"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(4).toFixed(1) + '" font-size="9" font-weight="700" fill="#334155">1/8"–7-1/4" Base: 1×8 (7-1/8" Net) on 1/8" Shims</text>' +
      '<line x1="' + (ox - 8) + '" y1="' + sy(0).toFixed(1) + '" x2="' + (ox + 24 * S + 8).toFixed(1) + '" y2="' + sy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.5"/>' +
    '</svg></div>';
  }

  function buildSingleWainscotWallSvg(title, spanIn, bays, edgeLeft, edgeRight, ticksLabel, extraSvg) {
    var S = 5.4, ox = 72, oy = 44, H = 48.0;
    var svgW = Math.round(ox * 2 + spanIn * S + 40), svgH = Math.round(oy + H * S + 46);
    function wx(x) { return ox + x * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var stileW = 2.5;
    var clearBay = (spanIn - (bays + 1) * stileW) / bays;
    var stilesSvg = "";
    for (var i = 0; i <= bays; i++) {
      var sx0 = i * ( stileW + clearBay );
      stilesSvg += '<rect x="' + wx(sx0).toFixed(1) + '" y="' + wy(36.5).toFixed(1) + '" width="' + (stileW * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>' +
        '<text x="' + wx(sx0 + stileW / 2).toFixed(1) + '" y="' + (wy(43) - 6).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0f766e">' + sx0.toFixed(1) + '"</text>';
    }

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(title) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="23" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">' + esc(title) + '</text>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (42.875 * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (0.75 * S).toFixed(1) + '" fill="#0f766e"/>' +
      '<rect x="' + ox + '" y="' + wy(42.25).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (5.75 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>' +
      stilesSvg +
      '<rect x="' + ox + '" y="' + wy(7.25).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>' +
      (extraSvg ? extraSvg(wx, wy) : "") +
      badgeSvg(ox + spanIn * S / 2, wy(22), ticksLabel, "#0f172a", "#ffffff") +
      '<line x1="' + (ox - 10) + '" y1="' + wy(0).toFixed(1) + '" x2="' + (ox + spanIn * S + 10).toFixed(1) + '" y2="' + wy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#b91c1c">' + esc(edgeLeft) + '</text>' +
      '<text x="' + (ox + spanIn * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="800" fill="#334155">' + esc(edgeRight) + '</text>' +
    '</svg></div>';
  }

  function buildStep3WestWainscotSvg() {
    return buildSingleWainscotWallSvg(
      'WEST SINK WALL · 3 BAYS (45-1/2" SPAN · CL = 22-3/4") · ← S 0" | N 45-1/2" →',
      45.5, 3,
      '← SW Door Casing = Tape 0"',
      '35" Tile Stop (45-1/2") →',
      '3 Equal Bays (~11-13/16" Clear) · 1/8" Floor Shims',
      function (wx, wy) {
        return '<circle cx="' + wx(24.5).toFixed(1) + '" cy="' + wy(46.5).toFixed(1) + '" r="6" fill="#1d4ed8"/>' +
          '<text x="' + wx(24.5).toFixed(1) + '" y="' + (wy(46.5) - 8).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1e3a8a">V1 @ 48" AFF (Above 43" Cap)</text>';
      }
    );
  }

  function buildStep4EastWainscotSvg() {
    return buildSingleWainscotWallSvg(
      'EAST TOILET WALL · 3 BAYS (47-1/8" SPAN ON J-01 FURRING) · ← N 35" | S 82-1/8" →',
      47.125, 3,
      '← 35" Tile Stop = Tape 0"',
      'SE Corner (47-1/8" Span) →',
      '3 Equal Bays (~12-3/8" Clear) · T1 Centered in South Bay',
      function (wx, wy) {
        return '<rect x="' + (wx(38.4) - 6).toFixed(1) + '" y="' + (wy(13) - 9).toFixed(1) + '" width="12" height="18" rx="2" fill="#1d4ed8"/>' +
          '<text x="' + wx(38.4).toFixed(1) + '" y="' + (wy(13) - 13).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#1e3a8a">T1 @ 13"</text>';
      }
    );
  }

  function buildStep5SouthWainscotSvg() {
    var S = 4.4, ox = 72, oy = 38, W = 72.125, H = 86.0;
    var svgW = Math.round(ox * 2 + W * S + 16), svgH = Math.round(oy + H * S + 44);
    function wx(xFromSE) { return ox + xFromSE * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var pierW = 32.625, stileW = 2.5, clearBay = (pierW - 3 * stileW) / 2;
    var stilesSvg = "";
    for (var i = 0; i <= 2; i++) {
      var sx0 = i * (stileW + clearBay);
      stilesSvg += '<rect x="' + wx(sx0).toFixed(1) + '" y="' + wy(36.5).toFixed(1) + '" width="' + (stileW * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>';
    }
    var doorLeftX = 36.625, doorRightX = 64.625;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 5 South Door Wall 32-5/8 East Pier 2 Bays, BSW Switch and 28-Inch Outward Door">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#0f172a">SOUTH DOOR WALL · EAST PIER (2 BAYS + BSW @ 48") &amp; 28" DOOR · ← E 0" | W →</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (0.75 * S).toFixed(1) + '" fill="#0f766e"/>' +
      '<rect x="' + ox + '" y="' + wy(42.25).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (5.75 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>' +
      stilesSvg +
      '<rect x="' + ox + '" y="' + wy(7.25).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>' +
      '<rect x="' + (wx(16.3125) - 13).toFixed(1) + '" y="' + (wy(48) - 9).toFixed(1) + '" width="26" height="18" rx="3" fill="#0f766e" stroke="#ffffff" stroke-width="1.8"/>' +
      '<text x="' + wx(16.3125).toFixed(1) + '" y="' + (wy(48) - 13).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0f766e">BSW 2-Gang @ 48" AFF (Centered on East Pier)</text>' +
      badgeSvg(wx(16.3125), wy(22), "2 Bays · Tape Clear Span (~24-1/4\"–25-1/4\" Net After 1×6 & J-01)", "#0f172a", "#ffffff") +
      '<rect x="' + wx(doorLeftX).toFixed(1) + '" y="' + wy(80).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (80 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<polyline points="' + wx(doorRightX).toFixed(1) + ',' + wy(78).toFixed(1) + ' ' + wx(doorLeftX).toFixed(1) + ',' + wy(36).toFixed(1) + ' ' + wx(doorRightX).toFixed(1) + ',' + wy(2).toFixed(1) + '" fill="none" stroke="#15803d" stroke-width="1.4" stroke-dasharray="5 3"/>' +
      '<circle cx="' + (wx(doorLeftX) + 10).toFixed(1) + '" cy="' + wy(36).toFixed(1) + '" r="4.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<text x="' + (wx(doorLeftX) + 18).toFixed(1) + '" y="' + (wy(36) + 3).toFixed(1) + '" font-size="8" font-weight="800" fill="#92400e">Knob (East / Left)</text>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(70).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(42).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(14).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<text x="' + wx(50.625).toFixed(1) + '" y="' + wy(56).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#166534">28" Outward Door</text>' +
      '<text x="' + wx(50.625).toFixed(1) + '" y="' + wy(47).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="700" fill="#166534">Hinges Right (West) · Knob Left (East)</text>' +
      '<line x1="' + (ox - 10) + '" y1="' + wy(0).toFixed(1) + '" x2="' + (ox + W * S + 10).toFixed(1) + '" y2="' + wy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.5" font-weight="800" fill="#b91c1c">← SE Corner = Tape 0" (Verify Clear Pier Span)</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.5" font-weight="800" fill="#334155">SW Corner (West Hinges) →</text>' +
    '</svg></div>';
  }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Door & Furring",
        pillEs: "1. Puerta y Tiras",
        pillRu: "1. Дверь и каркас",
        badgeEn: "Step 1 of 5 · Carpentry Prep · 28\" Outward Door, J-01 Furring, Window & Blocking",
        badgeEs: "Paso 1 de 5 · Preparación · Puerta 28\" Afuera, Engrosado J-01, Ventana y Refuerzos",
        badgeRu: "Шаг 1 из 5 · Подготовка · Дверь 28\" наружу, обрешётка J-01, окно и закладные",
        titleEn: "Frame 28\" Outward Door, Fur East Wall 1-5/8\" (12\"->10\" WC) & Set Solid Pine Casing",
        titleEs: "Enmarca Puerta 28\" Afuera, Engrosa Muro Este 1-5/8\" (12\"->10\") y Pon Marco de Pino",
        titleRu: "Соберите проём 28\" наружу, обрешётку J-01 (1-5/8\" под унитаз 10\") и сосновый наличник",
        svgFn: buildStep1PrepSvg,
        whereEn: "Work clockwise around open Bathroom framing: South door wall -> East toilet wall -> West vanity & window wall.",
        whereEs: "Trabaja en muros abiertos: Muro Sur de puerta -> Muro Este de inodoro -> Muro Oeste de lavabo y ventana.",
        whereRu: "Работайте по открытому каркасу: южная стена двери -> восточная стена унитаза -> западная стена.",
        grab: [
          t("Framing & J-01 furring: 2×4 studs for 28\" outward door + 1-5/8\" furring strips on East dry wall (35\"->82-1/8\" S)", " Madera y tiras J-01: Postes 2×4 para puerta abatible de 28\" + tiras de 1-5/8\" en zona seca Este (35\"->82-1/8\" S)", "Брус 2×4 под дверь 28\" + рейки обрешётки 1-5/8\" на восточной сухой стене"),
          t("Window & Blocking: Frosted tub window + solid primed pine 1×6 (5-1/4\") casing & 43\" sill + 2×6 blocking for 16\"×24\" B19 (W117828521)", "Ventana y refuerzos: Ventana esmerilada + marco de pino sólido 1×6 y repisa 43\" + refuerzos 2×6 para botiquín 16\"×24\" B19", "Матовое окно + цельный сосновый наличник 1×6 и подоконник 43\" + закладные 2×6 под шкаф B19"),
          t("Drywall note: 2 sheets 1/2\" Mold-Guard (#313288) rescheduled to Dec 7 curbside delivery — hang only after open-wall photo check", "Nota tablaroca: 2 hojas 1/2\" Mold-Guard (#313288) reprogramadas al 7 dic — colocar solo tras aprobar fotos abiertas", "Влагостойкий ГКЛ 1/2\" Mold-Guard (поставка 7 дек.) — монтировать только после фотоконтроля")
        ],
        actions: [
          {
            id: "w1a",
            en: "Frame solid South stud wall for a 28\" × 1-3/8\" outward hallway door with West hinges (right) and East knob (left) beside BSW @ 16-5/16\" from SE.",
            es: "Enmarcar muro Sur para puerta de 28\" × 1-3/8\" abatible al pasillo con bisagras al Oeste y perilla al Este junto a BSW (16-5/16\" de SE).",
            ru: "Соберите южную перегородку под дверь 28\" наружу (петли справа на Западе, ручка слева на Востоке рядом с BSW)."
          },
          {
            id: "w1b",
            en: "Install J-01 1-5/8\" furring on the East dry wall: reduces existing ~12\" rough-in to ~10-3/8\" rough / 10\" finished for DeerValley 10\" WC.",
            es: "Instala tiras J-01 de 1-5/8\" en muro seco Este: reduce descarga de ~12\" a ~10-3/8\" rústico / 10\" terminado para WC de 10\".",
            ru: "Набейте рейки J-01 (1-5/8\") на восточную стену: выпуск ~12\" уменьшится до ~10-3/8\" (10\" от чистовой стены под унитаз 10\")."
          },
          {
            id: "w1c",
            en: "Install frosted window with solid primed pine 1×6 casing and 43\" sill tied into wet-zone waterproofing (zero MDF).",
            es: "Instala ventana esmerilada con marco de pino sólido 1×6 y repisa a 43\" integrada a la impermeabilización (cero MDF).",
            ru: "Установите матовое окно с цельным сосновым наличником 1×6 и подоконником 43\" с примыканием гидроизоляции."
          },
          {
            id: "w1d",
            en: "Install 2×6 blocking for 16\"×24\" surface mirror B19 (50\"–74\" AFF; set aside #6766937 for return), pedestal sink, and glass screen.",
            es: "Instala refuerzos 2×6 para botiquín sobrepuesto B19 de 16\"×24\" (50\"–74\"; apartar #6766937 para devolución), lavabo y mampara.",
            ru: "Закрепите закладные 2×6 под шкаф B19 16\"×24\" (50\"–74\" AFF; #6766937 на возврат), раковину и экран ванны."
          }
        ],
        guardEn: "MATH CHECK ON J-01: Furring the East wall 1-5/8\" into the room REDUCES drain-to-wall distance (~12\" existing - 1-5/8\" furring - 1/2\" drywall = ~10\" finished rough-in for DV-1F52636R).",
        guardEs: "CÁLCULO J-01: Engrosar 1-5/8\" el muro Este REDUCE la distancia al drenaje (~12\" actual -> ~10-3/8\" al bastidor / 10\" al muro terminado para WC de 10\").",
        guardRu: "РАСЧЁТ J-01: Обрешётка 1-5/8\" УМЕНЬШАЕТ расстояние от стены до центра фановой трубы (~12\" -> 10\" в чистоте).",
        checkEn: "Framing, J-01 10\" WC furring, 1×6 pine window casing, and all 2×6 blocking photographed before 1/2\" Mold-Guard closes cavities.",
        checkEs: "Marco de puerta, engrosado J-01 a 10\", marco de pino 1×6 y refuerzos 2×6 fotografiados antes de cerrar con yeso 1/2\".",
        checkRu: "Проём двери, обрешётка J-01, сосновый наличник 1×6 и закладные сфотографированы до зашивки ГКЛ."
      },
      {
        num: 2,
        pillEn: "2. Tape & 18 Sticks",
        pillEs: "2. Cinta y 18 Tiras",
        pillRu: "2. Замер и 18 реек",
        badgeEn: "Step 2 of 5 · Blue-Tape Span Check & At the Saw (18 Sticks × 96\")",
        badgeEs: "Paso 2 de 5 · Trazo con Cinta Azul y Corte de 18 Tiras de 96\"",
        badgeRu: "Шаг 2 из 5 · Разметка лентой и раскрой 18 реек по 96\"",
        titleEn: "Verify 3 Clear Wall Spans First, Cut 18 Sticks & 2-Coat Oil/Shellac Prime All Ends",
        titleEs: "Verifica los 3 Claros Reales, Corta las 18 Tiras y Sella Cantos con 2 Manos de Primer",
        titleRu: "Проверьте 3 пролёта лентой, нарежьте 18 реек и загрунтуйте торцы в 2 слоя",
        svgFn: buildStep2StackAndSawSvg,
        whereEn: "Measure clear drywall spans between casings/bullnose stops first (West ~45-1/2\", East ~47-1/8\", South East pier ~24-1/4\"–25-1/4\" net clear after 5-1/4\" 1×6 door casing & 2-1/8\" J-01 furring on 32-5/8\" rough pier), then cut at the miter saw.",
        whereEs: "Mide primero los claros reales sobre yeso (Oeste ~45-1/2\", Este ~47-1/8\", mocheta Sur ~24-1/4\"–25-1/4\" libre real tras descontar marco 1×6 y engrosado J-01) y luego corta en ingletadora.",
        whereRu: "Сначала замерьте чистые пролёты (Запад ~45-1/2\", Восток ~47-1/8\", Юг ~24-1/4\"–25-1/4\" в свету после наличника 1×6 и обрешётки J-01).",
        grab: [
          t("18× 96\" solid primed pine / PVC sticks: 1×8 base (7-1/8\" net), 1×3 stiles (2-1/2\" × 29-1/4\"), 1×6 top rail + ripped 3/4\"×1-1/2\" cap nose + cove & panel bead", "18× tiras sólidas de 96\": rodapié 1×8 (7-1/8\" neto), 11 verticales 1×3 (29-1/4\"), riel 1×6 + tapa 3/4\"×1-1/2\" + moldura cóncava y junquillo", "18× цельных реек по 96\": база 1×8, 11 стоек 1×3 (по 29-1/4\"), верхняя царга 1×6 + карниз 3/4\"×1-1/2\" и багет"),
          t("Primer: Zinsser BIN shellac or oil-based wood primer + foam brush (seal EVERY cut end with 2 coats before nailing!)", "Sellador: Primer base aceite o goma laca Zinsser BIN (¡2 manos en CADA corte antes de clavar!)", "Грунт: Шеллачный Zinsser BIN или масляный грунт (2 слоя на КАЖДЫЙ спил до монтажа!)")
        ],
        actions: [
          {
            id: "w2a",
            en: "Measure actual clear spans on West, East, and South East pier (between SE J-01 corner & East 1×6 door casing; center BSW @ 48\" AFF on East pier) and lay out blue-tape stile marks before cutting.",
            es: "Mide los claros reales en Oeste, Este y mocheta Este Sur (entre esquina SE J-01 y marco 1×6 de puerta; centra BSW a 48\" en la mocheta) y traza con cinta azul antes de cortar.",
            ru: "Замерьте чистые пролёты на Западе, Востоке и восточном простенке Юга (между ЮВ углом J-01 и наличником двери 1×6; BSW по центру простенка на 48\") до резки."
          },
          {
            id: "w2b",
            en: "Verify the 43\" top cap laser line aligns dead-even with the West 43\" window sill and clears V1 & BSW (48\" AFF).",
            es: "Verifica con láser que el remate superior de 43\" alinee exacto con la repisa de ventana (43\") y libre V1 y BSW (48\").",
            ru: "Проверьте лазером совпадение верхнего карниза 43\" с подоконником 43\" и зазор до V1 и BSW (48\")."
          },
          {
            id: "w2c",
            en: "Cut the 11 vertical 1×3 stiles at 29-1/4\" each (4 W + 4 E + 3 S; 3 × 29-1/4\" = 87-3/4\" <= 96\" stick!) plus wall-matched 1×8 base, 1×6 top rails, and ripped 3/4\"×1-1/2\" caps.",
            es: "Corta los 11 verticales 1×3 a 29-1/4\" c/u (4 O + 4 E + 3 S; 3 × 29-1/4\" = 87-3/4\" <= tira de 96\") más los tramos medidos de base 1×8, riel 1×6 y tapa 3/4\"×1-1/2\".",
            ru: "Нарежьте 11 вертикальных стоек 1×3 по 29-1/4\" (4 З + 4 В + 3 Ю; 3 × 29-1/4\" = 87-3/4\" <= рейки 96\"), базы 1×8, царги 1×6 и карнизы."
          },
          {
            id: "w2d",
            en: "Seal every cut end and back bottom edge with 2 full coats of oil or shellac primer and let dry before nailing.",
            es: "Sella cada corte y canto inferior trasero con 2 manos completas de primer de aceite o goma laca antes de clavar.",
            ru: "Покройте все торцы и нижние кромки 2 слоями шеллачного или масляного грунта до начала монтажа."
          }
        ],
        guardEn: "NEVER CUT BEFORE BLUE-TAPE CHECK (ZERO MDF IN WET WINDOW CASING; SEAL ALL 6 SIDES ON DRY WAINSCOT): Cut South pier sticks to the measured clear span between SE corner and East 1×6 door casing (~24-1/4\"–25-1/4\" net), and seal every saw cut with 2 coats of oil/shellac primer.",
        guardEs: "PROHIBIDO CORTAR SIN TRAZO EN SITIO (CERO MDF EN MARCO DE VENTANA HÚMEDA; SELLA 6 CARAS EN LAMBRÍN SECO): Corta el tramo Sur al claro real medido entre esquina SE y marco 1×6 (~24-1/4\"–25-1/4\"), y sella cada corte con 2 manos de primer.",
        guardRu: "НЕ РЕЖЬТЕ ДО РАЗМЕТКИ НА СТЕНЕ (БЕЗ МДФ НА ОКНЕ МОКРОЙ ЗОНЫ; ГРУНТОВАТЬ ВСЕ 6 СТОРОН ПАНЕЛЕЙ): Режьте южный простенок по фактическому пролёту между ЮВ углом и наличником (~24-1/4\"–25-1/4\") и грунтуйте спилы в 2 слоя.",
        checkEn: "All 3 clear spans verified on site and all 18-stick pieces (incl. 11 × 29-1/4\" stiles) cut and 2-coat end-sealed.",
        checkEs: "Los 3 claros verificados en obra y todas las piezas de las 18 tiras (incl. 11 verticales de 29-1/4\") cortadas y selladas.",
        checkRu: "Все 3 пролёта сверены, все детали из 18 реек (вкл. 11 стоек по 29-1/4\") нарезаны и загрунтованы."
      },
      {
        num: 3,
        pillEn: "3. West Wall (3 Bays)",
        pillEs: "3. Muro Oeste (3)",
        pillRu: "3. Запад (3 секции)",
        badgeEn: "Step 3 of 5 · Face West Sink Wall (45-1/2\" · 3 Equal Bays · ← S | N →)",
        badgeEs: "Paso 3 de 5 · De Frente al Muro Oeste de Lavabo (45-1/2\" · 3 Paneles · ← S | N →)",
        badgeRu: "Шаг 3 из 5 · Лицом к западной стене раковины (45-1/2\" · 3 секции · ← Ю | С →)",
        titleEn: "West Sink Wall — Set 3-Bay 43\" Wainscot on 1/8\" Shims (CL = 22-3/4\")",
        titleEs: "Muro Oeste — Instala Lambrín de 3 Bahías a 43\" sobre Calzas de 1/8\"",
        titleRu: "Западная стена раковины — Монтаж 3-секционных панелей 43\" на клиньях 1/8\"",
        svgFn: buildStep3WestWainscotSvg,
        whereEn: "Stand facing WEST (Left = SW door casing 0\", Right = 35\" wet-zone bullnose stop at 45-1/2\"). Hook tape 0\" against the SW door casing.",
        whereEs: "Párate mirando al OESTE (Izquierda = chambrana puerta SO 0\", Derecha = tope boleado 35\" a 45-1/2\"). Engancha 0\" en la chambrana SO.",
        whereRu: "Встаньте лицом на ЗАПАД (слева — наличник двери 0\", справа — край плитки на 45-1/2\").",
        grab: [
          t("West pieces: 45-1/2\" 1×8 base + 4× 29-1/4\" 1×3 stiles + 45-1/2\" 1×6 top rail + 45-1/2\" 3/4\"×1-1/2\" cap & cove", "Piezas Oeste: Base 1×8 (45-1/2\") + 4× verticales 1×3 (29-1/4\") + riel 1×6 (45-1/2\") + tapa 3/4\"×1-1/2\" y moldura", "Детали Запада: база 1×8 (45-1/2\"), 4 стойки 1×3 (по 29-1/4\"), царга 1×6 и карниз"),
          t("1/8\" composite floor shims + 18-ga stainless brad nails + construction adhesive", "Calzas plásticas de 1/8\" en piso + clavos inoxidables cal. 18 + adhesivo de montaje", "Пластиковые подкладки 1/8\" на пол + нержавеющие шпильки 18-ga + клей")
        ],
        actions: [
          {
            id: "w3a",
            en: "Install the 45-1/2\" 1×8 base board resting on 1/8\" shims above the porcelain floor tile (top datum at 7-1/4\" AFF).",
            es: "Instala el rodapié 1×8 de 45-1/2\" apoyado sobre calzas de 1/8\" encima del porcelanato (canto superior a 7-1/4\" SNPT).",
            ru: "Установите нижнюю базу 1×8 (45-1/2\") на подкладки 1/8\" поверх керамогранита (верх на 7-1/4\" AFF)."
          },
          {
            id: "w3b",
            en: "Install the 1×6 top rail (36-1/2\"–42-1/4\") and 3/4\"×1-1/2\" cap nose dead-level so the top sits at 43\" AFF flush with the window sill.",
            es: "Instala el riel superior 1×6 (36-1/2\"–42-1/4\") y la tapa 3/4\"×1-1/2\" a nivel cerrando en 43\" SNPT al paño de la repisa.",
            ru: "Закрепите верхнюю царгу 1×6 (36-1/2\"–42-1/4\") и карниз по уровню на 43\" AFF вровень с подоконником."
          },
          {
            id: "w3c",
            en: "Mark stile edges left-to-right (0\"–2.5\" | 14.33\"–16.83\" | 28.67\"–31.17\" | 43.0\"–45.5\") so the center bay centers on 22-3/4\".",
            es: "Marca los 4 verticales de izq a der (0\"–2.5\" | 14.33\"–16.83\" | 28.67\"–31.17\" | 43.0\"–45.5\") centrados en 22-3/4\".",
            ru: "Разметьте 4 стойки слева направо (0\" | 14,33\" | 28,67\" | 43,0\") симметрично оси раковины 22-3/4\"."
          },
          {
            id: "w3d",
            en: "Fasten all 4 plumb 29-1/4\" 1×3 stiles + mitered panel bead frames tight between base and top rail with stainless brads.",
            es: "Asegura los 4 verticales 1×3 de 29-1/4\" + junquillos a plomo entre rodapié y riel superior con clavos inoxidables.",
            ru: "Закрепите все 4 стойки 1×3 (29-1/4\") и рамки багета строго вертикально между базой и верхней царгой."
          }
        ],
        guardEn: "Keep the 1/8\" shim gap under the 1×8 base so wood never wicks standing floor water, and verify pedestal sink supply/drain stubs fall cleanly inside the center bay.",
        guardEs: "Respeta la separación de 1/8\" bajo el rodapié 1×8 contra humedad del piso y verifica que las tomas del lavabo queden centradas en la bahía central.",
        guardRu: "Сохраняйте зазор 1/8\" от пола под базой 1×8 и проверьте попадание выводов раковины в центральную секцию.",
        checkEn: "West Sink Wall Done: 3 equal portrait bays plumb, centered on 22-3/4\", and capped at 43\" AFF.",
        checkEs: "Muro Oeste Listo: 3 paneles iguales a plomo, centrados en 22-3/4\" y rematados a 43\" SNPT.",
        checkRu: "Западная стена готова: 3 равные секции по уровню, центр 22-3/4\", верх 43\" AFF."
      },
      {
        num: 4,
        pillEn: "4. East Wall (3 Bays)",
        pillEs: "4. Muro Este (3)",
        pillRu: "4. Восток (3 секции)",
        badgeEn: "Step 4 of 5 · Face East Toilet Wall (47-1/8\" · 3 Equal Bays · ← N 35\" | S →)",
        badgeEs: "Paso 4 de 5 · De Frente al Muro Este de Inodoro (47-1/8\" · 3 Paneles · ← N 35\" | S →)",
        badgeRu: "Шаг 4 из 5 · Лицом к восточной стене унитаза (47-1/8\" · 3 секции · ← С 35\" | Ю →)",
        titleEn: "East Toilet Wall — Set 3-Bay 43\" Wainscot on J-01 Furred Wall",
        titleEs: "Muro Este — Instala Lambrín de 3 Bahías a 43\" sobre Muro Engrosado J-01",
        titleRu: "Восточная стена унитаза — Монтаж 3-секционных панелей 43\" по стене J-01",
        svgFn: buildStep4EastWainscotSvg,
        whereEn: "Turn around to face EAST (Left = 35\" vertical tile bullnose stop 0\", Right = SE corner at 47-1/8\" span). Hook tape 0\" against the 35\" bullnose edge.",
        whereEs: "Gira para mirar al ESTE (Izquierda = canto del boleado vertical 35\" = 0\", Derecha = esquina SE a 47-1/8\"). Engancha 0\" en el boleado de 35\".",
        whereRu: "Повернитесь лицом на ВОСТОК (слева — край вертикального булноуза 35\" = 0\", справа — ЮВ угол 47-1/8\").",
        grab: [
          t("East pieces: 47-1/8\" 1×8 base + 4× 29-1/4\" 1×3 stiles + 47-1/8\" 1×6 top rail + 47-1/8\" 3/4\"×1-1/2\" cap & cove", "Piezas Este: Base 1×8 (47-1/8\") + 4× verticales 1×3 (29-1/4\") + riel 1×6 + tapa 3/4\"×1-1/2\" y moldura", "Детали Востока: база 1×8 (47-1/8\"), 4 стойки 1×3 (по 29-1/4\"), царга 1×6 и карниз"),
          t("Box extender / flush check for vertical T1 bidet GFCI (centered in South bay at 13\" AFF)", "Extensor de caja al ras para contacto vertical T1 de bidet (centrado en bahía Sur a 13\" SNPT)", "Удлинитель коробки под вертикальную розетку T1 в южной секции (13\" AFF)")
        ],
        actions: [
          {
            id: "w4a",
            en: "Install the 47-1/8\" 1×8 base on 1/8\" floor shims from the 35\" bullnose stop to the SE inside corner.",
            es: "Instala el rodapié 1×8 de 47-1/8\" sobre calzas de 1/8\" desde el boleado de 35\" hasta la esquina SE.",
            ru: "Установите базу 1×8 (47-1/8\") на клинья 1/8\" от края булноуза 35\" до ЮВ угла."
          },
          {
            id: "w4b",
            en: "Install the 47-1/8\" 1×6 top rail and 3/4\"×1-1/2\" cap nose level at 43\" AFF, butting cleanly into Run C bullnose.",
            es: "Instala el riel 1×6 y la tapa 3/4\"×1-1/2\" de 47-1/8\" a nivel en 43\" SNPT topando limpio contra el boleado vertical C.",
            ru: "Закрепите царгу 1×6 и карниз (47-1/8\") на высоте 43\" AFF с аккуратным примыканием к булноузу C."
          },
          {
            id: "w4c",
            en: "Mark East stile edges left-to-right (0\"–2.5\" | 14.88\"–17.38\" | 29.75\"–32.25\" | 44.63\"–47.13\").",
            es: "Marca los 4 verticales de izq a der (0\"–2.5\" | 14.88\"–17.38\" | 29.75\"–32.25\" | 44.63\"–47.13\").",
            ru: "Разметьте 4 стойки слева направо (0\" | 14,88\" | 29,75\" | 44,63\") по пролёту 47-1/8\"."
          },
          {
            id: "w4d",
            en: "Fasten all 4 plumb 29-1/4\" 1×3 stiles, confirming T1 sits cleanly inside the flat South bay panel clear of stiles.",
            es: "Clava los 4 verticales 1×3 de 29-1/4\" a plomo verificando que la caja T1 libre limpio los verticales en el panel Sur.",
            ru: "Закрепите 4 стойки 1×3 (29-1/4\") вертикально, убедившись, что розетка T1 свободно стоит внутри южной секции."
          }
        ],
        guardEn: "Confirm 10\" finished flange-to-wall clearance for the DeerValley DV-1F52636R toilet tank before nailing the center-left stile.",
        guardEs: "Confirma los 10\" libres del centro de brida sanitaria al paño terminado antes de fijar el vertical detrás del tanque.",
        guardRu: "Проверьте чистовой размер 10\" от стены до центра фланца унитаза перед крепежом стоек.",
        checkEn: "East Wall Done: 3 equal bays plumb, 43\" cap level with West Wall, and T1 flush in South bay.",
        checkEs: "Muro Este Listo: 3 bahías iguales a plomo, tapa a 43\" alineada con Oeste y T1 al ras en bahía Sur.",
        checkRu: "Восточная стена готова: 3 равные секции по уровню, карниз 43\", коробка T1 заподлицо."
      },
      {
        num: 5,
        pillEn: "5. South Pier & Paint",
        pillEs: "5. Muro Sur y Pintura",
        pillRu: "5. Юг и покраска",
        badgeEn: "Step 5 of 5 · Face South East Pier (2 Bays + BSW @ 48\") + BM OC-65 Semi-Gloss",
        badgeEs: "Paso 5 de 5 · Mocheta Este Sur (2 Bahías + BSW a 48\") + Esmalte BM OC-65",
        badgeRu: "Шаг 5 из 5 · Восточный простенок Юга (2 секции + BSW на 48\") + эмаль BM OC-65",
        titleEn: "South Door East Pier (2 Bays) + Caulk, BM OC-65 Chantilly Lace & Floor Silicone",
        titleEs: "Mocheta Este de Puerta (2 Bahías) + Calafateo, Pintura OC-65 y Silicón en Piso",
        titleRu: "Восточный простенок двери (2 секции) + герметик, покраска OC-65 и силикон у пола",
        svgFn: buildStep5SouthWainscotSvg,
        whereEn: "Turn right to face SOUTH (Left = SE inside corner 0\", Right = East 1×6 casing of 28\" outward door — West hinges / East knob beside BSW). Measure actual net clear pier span (~24-1/4\"–25-1/4\" after 5-1/4\" door casing & 2-1/8\" J-01 furring on 32-5/8\" rough pier).",
        whereEs: "Gira mirando al SUR (Izquierda = esquina SE 0\", Derecha = chambrana Este 1×6 de puerta 28\" con bisagras al Oeste y perilla al Este junto a BSW). Mide el claro libre real (~24-1/4\"–25-1/4\" tras descontar marco 1×6 y J-01).",
        whereRu: "Встаньте лицом на ЮГ (слева — ЮВ угол 0\", справа — восточный наличник 1×6 двери 28\"). Замерьте чистый пролёт (~24-1/4\"–25-1/4\" после наличника и J-01).",
        grab: [
          t("South East-pier pieces (cut to measured net clear span from 32-5/8\" stock): 1×8 base + 3× 29-1/4\" 1×3 stiles + 1×6 top rail + 3/4\"×1-1/2\" cap & cove", "Piezas mocheta Sur (cortadas al claro real desde tramos de 32-5/8\"): Base 1×8 + 3× verticales 1×3 (29-1/4\") + riel 1×6 + tapa y moldura", "Детали Юга (по фактическому пролёту из заготовок 32-5/8\"): база 1×8, 3 стойки 1×3 (29-1/4\"), царга 1×6 и карниз"),
          t("Finish: Wood filler + paintable elastomeric caulk + Benjamin Moore OC-65 Chantilly Lace (Bath & Spa Matte upper / Semi-Gloss trim) + #5093 100% silicone", "Acabado: Resanador + acrílico pintable + pintura BM OC-65 Chantilly Lace semibrillo en lambrín + silicón 100% #5093 en piso", "Отделка: Шпаклёвка + акрил + эмаль BM OC-65 Chantilly Lace полуглянец + 100% силикон #5093 к полу")
        ],
        actions: [
          {
            id: "w5a",
            en: "Verify net clear span between SE J-01 corner and East 1×6 door casing (~24-1/4\"–25-1/4\"), install 1×8 base on 1/8\" shims, level 43\" top rail/cap below BSW (48\" AFF), and set 3 × 29-1/4\" stiles for 2 equal bays.",
            es: "Verifica claro libre entre esquina SE J-01 y marco 1×6 (~24-1/4\"–25-1/4\"), instala base 1×8 sobre calzas 1/8\", nivela tapa a 43\" bajo BSW (48\") y fija 3 verticales de 29-1/4\" para 2 bahías iguales.",
            ru: "Проверьте чистый пролёт между ЮВ углом J-01 и наличником 1×6 (~24-1/4\"–25-1/4\"), установите базу 1×8, верх 43\" ниже BSW (48\") и 3 стойки по 29-1/4\" на 2 равные секции."
          },
          {
            id: "w5b",
            en: "Fill nail holes flush, sand smooth, and caulk wood-to-drywall seams cleanly (leave bottom 1/8\" floor gap open until painted).",
            es: "Resana clavos al ras, lija suave y calafatea uniones de madera con muro (deja abierta la junta inferior de 1/8\" hasta pintar).",
            ru: "Зашпаклюйте шпильки, отшлифуйте и пройдите примыкания акрилом (нижний зазор 1/8\" оставьте открытым до покраски)."
          },
          {
            id: "w5c",
            en: "Apply 2 finish coats of BM OC-65 Chantilly Lace Semi-Gloss across all wainscot, 1×6 window casing, and 28\" door trim.",
            es: "Aplica 2 manos finales de esmalte semibrillo BM OC-65 Chantilly Lace en todo el lambrín, marco 1×6 y puerta 28\".",
            ru: "Нанесите 2 чистовых слоя полуглянцевой эмали BM OC-65 Chantilly Lace на панели, окно и наличники двери."
          },
          {
            id: "w5d",
            en: "Pull the temporary 1/8\" floor shims, seal the base-to-tile joint with #5093 100% silicone, and photograph all 3 finished walls.",
            es: "Retira las calzas de 1/8\", sella la junta entre rodapié y piso con silicón 100% #5093 y fotografía los 3 muros terminados.",
            ru: "Уберите временные клинья 1/8\", заполните шов между базой и плиткой пола 100% силиконом #5093 и сделайте фото."
          }
        ],
        guardEn: "Never caulk the bottom base-to-floor-tile joint with rigid painter's caulk (cracks when wet) — use 100% flexible bathroom silicone after paint dries.",
        guardEs: "Nunca uses acrílico rígido entre el rodapié y el piso de porcelanato — sella esa junta de 1/8\" únicamente con silicón 100%.",
        guardRu: "Не заполняйте нижний шов у пола акрилом — после высыхания краски используйте только 100% санитарный силикон.",
        checkEn: "Complete: All 8 wainscot bays (3 W + 3 E + 2 S), 28\" outward door (West hinges / East knob), and 1×6 pine window trim finished in OC-65.",
        checkEs: "Completo: Las 8 bahías de lambrín (3 O + 3 E + 2 S), puerta 28\" (bisagras Oeste / perilla Este) y marco 1×6 terminados en OC-65.",
        checkRu: "Готово: Все 8 секций панелей (3 З + 3 В + 2 Ю), дверь 28\" и окно окрашены эмалью OC-65."
      }
    ];
  }

  function renderStickAndMaterialsDrawer() {
    var shop = (state.data && state.data.actionable_shop_schedules) || {};
    var ws = (state.data && (state.data.wainscot_18_stick_cut_list || state.data.wainscot_18_stick_cut_schedule)) ||
      shop.wainscot_18_stick_cut_list || shop.wainscot_18_stick_cut_schedule || {};
    var sticks = ws.sticks_1_to_18_yield_map || ws.stick_by_stick_cuts || [];
    var bom = (state.data && Array.isArray(state.data.materials_bom)) ? state.data.materials_bom : [];
    var carpRows = bom.filter(function (m) {
      return m && (m.category === "wainscot_and_trim_carpentry" || m.category === "framing_door_window_blocking" || String(m.id || "").indexOf("MAT-WAIN") === 0 || String(m.id || "").indexOf("MAT-FRM") === 0);
    });

    var html = '<section class="u4h-card" style="margin-top:12px;">' +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;margin-bottom:10px;">' +
        '<h2 class="u4h-section-title" style="margin:0;">' + esc(t("18-Stick × 96\" Cut Schedule & Wainscot Materials", "Lista de Cortes (18 Tiras de 96\") y Materiales de Carpintería", "Карта раскроя 18 реек по 96\" и материалы столярки")) + '</h2>' +
        '<div class="u4h-pill-group">' +
          '<button type="button" class="u4h-pill' + (state.combo === "A" ? " is-active" : "") + '" data-combo="A">Combo A (Pine)</button>' +
          '<button type="button" class="u4h-pill' + (state.combo === "B" ? " is-active" : "") + '" data-combo="B">Combo B (21/32" Primed MDF — Dry Wainscot Only)</button>' +
        '</div>' +
      '</div>';

    if (sticks.length) {
      html += '<div class="u4b-stick-grid" style="margin-bottom:14px;">';
      sticks.forEach(function (sk) {
        var pct = Math.min(100, Math.round((Number(sk.used_in || 0) / 96) * 100));
        var sku = state.combo === "B" ? (sk.sku_combo_b || sk.sku_combo_a) : sk.sku_combo_a;
        html += '<div class="u4b-stick-card">' +
          '<div class="u4b-stick-top"><span>#' + esc(sk.stick_no) + ' · ' + esc(sk.stock_size || "") + '</span><span class="u4b-pill-badge is-info">' + esc(sku || "") + '</span></div>' +
          '<div class="u4b-stick-bar"><div class="u4b-stick-fill" style="width:' + pct + '%;"></div></div>' +
          '<div class="u4b-stick-cuts">' + esc((sk.cuts || []).join(" · ")) + '</div>' +
        '</div>';
      });
      html += '</div>';
    }

    if (carpRows.length) {
      html += '<div class="u4b-table-wrap"><table class="u4b-table"><thead><tr>' +
        '<th>' + esc(t("Item", "Material", "Позиция")) + '</th>' +
        '<th>' + esc(t("SKU / Spec", "SKU / Especificación", "Спецификация")) + '</th>' +
        '<th>' + esc(t("Qty", "Cant.", "Кол-во")) + '</th>' +
      '</tr></thead><tbody>';
      carpRows.forEach(function (m) {
        var nm = state.lang === "es" ? (m.name_es || m.name_en) : (state.lang === "ru" ? (m.name_ru || m.name_en) : m.name_en);
        html += '<tr><td><strong>' + esc(nm) + '</strong></td><td><code>' + esc(m.sku_or_model || "") + '</code></td><td>' + esc(m.qty_gross || m.qty_net || "") + '</td></tr>';
      });
      html += '</tbody></table></div>';
    }

    html += '<details style="margin-top:12px;"><summary style="cursor:pointer;font-weight:700;color:#0f766e;">🖼 ' +
      esc(t("Show Locked 3-Bay Design Concept Render (Design Reference Only)", "Ver Render Conceptual de 3 Bahías (Solo Referencia)", "Показать утверждённый концепт-рендер 3 секций")) +
      ' ▾</summary><figure style="margin:8px 0 0;"><img src="' + IMG_CONCEPTS + '2026-11-26_Unit4-Bathroom-RevR3-Locked-3Bay-3-Wall-Elevations.jpg" alt="Locked 3-Bay Wainscot Concept" loading="lazy" style="width:100%;max-height:360px;object-fit:contain;border-radius:8px;border:1px solid var(--line);"></figure></details>' +
    '</section>';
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
        '<div class="u4h-info-title">' + esc(t("Lumber, Trim, Primer & Fasteners Needed Right Now", "Madera, Molduras, Primer y Herraje para Este Paso", "Пиломатериал, грунт и крепёж для этого шага")) + '</div>' +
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
      holdEl.innerHTML = '<strong>' + esc(t("Wainscot & Casing Rules:", "Reglas de Carpintería:", "Правила столярки:")) + '</strong> ' +
        esc(t("Zero MDF in Bathroom (solid primed pine or PVC only) · Hold saw cuts until 3 blue-tape spans pass · 2 coats oil/shellac primer on all cuts · Set base on 1/8\" shims.",
              "Cero MDF en baño (solo pino sólido o PVC) · No cortes sin verificar los 3 claros con cinta azul · 2 manos de aceite/goma laca en cortes · Calzas de 1/8\".",
              "Без МДФ в ванной · Не резать до проверки 3 пролётов лентой · 2 слоя грунта на спилы · Клинья 1/8\" под базу."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_ES.pdf"
      : "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_EN.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Wainscot Stack:", "Altura Lambrín:", "Высота панелей:")) + '</strong> ' + esc(t("1/8\" shim + 1×8 base (7-1/8\" net) + 29-1/4\" stiles (11 pcs) + 1×6 top rail & cove + 3/4\" cap = 43\" AFF", "Calza 1/8\" + base 1×8 + 11 verticales 29-1/4\" + riel 1×6 + tapa 3/4\" = 43\" SNPT", "Клин 1/8\" + база 1×8 + 11 стоек 29-1/4\" + царга 1×6 + карниз 3/4\" = 43\" AFF")) + '</span>' +
      '<button type="button" id="u4hRefreshBtn" class="u4h-btn" data-u4-refresh="1" title="?live_refresh=1" style="padding:4px 9px;font-size:0.78rem;">↻ Refresh</button><details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & 18-Stick Sheet ▾", "Opciones y 18 Tiras ▾", "Опции и раскрой 18 реек ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" class="u4h-pill' + (state.huddle ? " is-active" : "") + '" data-huddle="1">EN + ES</button>' +
          '<button type="button" class="u4h-pill' + (state.showAll ? " is-active" : "") + '" data-show-all="1">' + esc(state.showAll ? t("1 Step at a Time", "1 Paso a la Vez", "По 1 шагу") : t("Show All 5 Steps", "Ver los 5 Pasos", "Все 5 шагов")) + '</button>' +
          '<button type="button" class="u4h-pill' + (state.view === "sticks" ? " is-active" : "") + '" data-toggle-sticks="1">' + esc(t("18-Stick Cut Sheet & Materials", " Tabla de 18 Tiras y Materiales", "Карта 18 реек и материалы")) + '</button>' +
          '<a class="u4h-btn is-primary" href="' + esc(pdfHref) + '" target="_blank" rel="noopener" style="text-decoration:none;font-size:0.8rem;">' + esc(t("⬇ Printable Wainscot PDF", "⬇ PDF de Lambrín", "⬇ PDF панелей")) + '</a>' +
        '</div>' +
      '</details>' +
    '</div>';

    var headerCard = '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 8px;">' + esc(t("Bathroom 43\" Wainscot, Door & Casing Plan (Steps 1–5)", "Baño: Plan de Lambrín 43\", Puerta y Marcos (Pasos 1–5)", "Ванная: План панелей 43\", двери и наличников (Шаги 1–5)")) + '</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Ordered wainscot steps">' +
        steps.map(function (s, i) {
          return '<button type="button" class="u4h-pill' + (!state.showAll && state.view === "steps" && i === idx ? " is-active" : "") + '" data-step-idx="' + i + '">' + esc(t(s.pillEn, s.pillEs, s.pillRu)) + '</button>';
        }).join("") +
      '</div></div>';

    var body = "";
    if (state.view === "sticks") body = renderStickAndMaterialsDrawer();
    else if (state.showAll) {
      steps.forEach(function (s, i) { body += renderSingleStep(s, i, steps.length); });
      body += renderStickAndMaterialsDrawer();
    } else {
      body = renderSingleStep(steps[idx], idx, steps.length);
      if (idx === 1) body += renderStickAndMaterialsDrawer();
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
        summary: "Bathroom 43\" Wainscot, Door & Casing Plan · Step " + cur.num + "/5: " + cur.titleEn
      });
    }
  }

  function syncFromHash() {
    var h = (window.location.hash || "").replace(/^#/, "");
    var hp = new URLSearchParams(h.indexOf("=") >= 0 ? h : (h ? "step=" + h : ""));
    var raw = String(hp.get("step") || "").toLowerCase();
    if (raw === "sticks" || raw === "bom") { state.view = "sticks"; return true; }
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
        planId: "bathroom-wainscot",
        revision: state.liveRev,
        liveSource: state.liveSource,
        step: "step-" + cur.num,
        combo: state.combo,
        summary: "Bathroom 43\" Wainscot, Door & Casing Plan · Step " + cur.num + "/5 (" + cur.titleEn + ")"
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
        planId: "bathroom-wainscot",
        headerEl: document.getElementById("u4hTopbar"),
        onLangChange: function (l) { state.lang = normLang(l); render(); },
        onThemeChange: function () { render(); },
        onPlanData: applyLiveBathroomData
      });
      state.lang = window.U4PlanNav.getLang ? normLang(window.U4PlanNav.getLang()) : state.lang;
    }

    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      window.U4LiveAi.init({
        planId: "bathroom-wainscot",
        room: "bathroom",
        titleEn: "Bathroom 43\" Wainscot, Door & Casing Plan",
        titleEs: "Baño: Plan de Lambrín 43\", Puerta y Marcos",
        titleRu: "Ванная: План панелей 43\", двери и наличников",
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
        var b = ev.target.closest("[data-step-idx],[data-combo],[data-huddle],[data-show-all],[data-toggle-sticks]");
        if (!b) return;
        if (b.hasAttribute("data-step-idx")) {
          state.view = "steps";
          state.stepIdx = parseInt(b.getAttribute("data-step-idx"), 10) || 0;
          state.showAll = false;
          saveProgress();
          window.scrollTo(0, 0);
        } else if (b.hasAttribute("data-combo")) {
          state.combo = b.getAttribute("data-combo") === "B" ? "B" : "A";
          saveProgress();
        } else if (b.hasAttribute("data-huddle")) {
          state.huddle = !state.huddle;
        } else if (b.hasAttribute("data-show-all")) {
          state.view = "steps";
          state.showAll = !state.showAll;
        } else if (b.hasAttribute("data-toggle-sticks")) {
          state.view = state.view === "sticks" ? "steps" : "sticks";
        }
        render();
      });
    }
    render();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
