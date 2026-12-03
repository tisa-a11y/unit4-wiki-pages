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
    var S = 4.0, ox = 84, oy = 42, W = 72.125, H = 82.125;
    var svgW = Math.round(ox * 2 + W * S + 24), svgH = Math.round(oy + (H + 32) * S + 30);
    function bx(x) { return ox + x * S; }
    function by(y) { return oy + y * S; }
    var doorHingeX = 7.5, doorLatchX = 35.5, bswX = 55.8125;
    var swingArc = "M " + bx(doorLatchX).toFixed(1) + " " + by(H).toFixed(1) + " A " + (28 * S).toFixed(1) + " " + (28 * S).toFixed(1) + " 0 0 1 " + bx(doorHingeX).toFixed(1) + " " + by(H + 28).toFixed(1);
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 1 Bathroom Door, J-01 Furring, Casing and Blocking Plan">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="24" text-anchor="middle" font-size="11.6" font-weight="800" fill="#0f172a">STEP 1 · DOOR, J-01 WC FURRING, 1×6 CASING &amp; BLOCKING (1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.6"/>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (66 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>' +
      '<rect x="' + bx(66).toFixed(1) + '" y="' + oy + '" width="' + (6.125 * S).toFixed(1) + '" height="' + (32 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 2"/>' +
      '<text x="' + bx(33).toFixed(1) + '" y="' + by(10).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#475569">Kohler 66"×32" Tub + East Valve Pocket</text>' +
      '<rect x="' + (ox - 6) + '" y="' + by(6).toFixed(1) + '" width="12" height="' + (24 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="2"/>' +
      '<text x="' + bx(34).toFixed(1) + '" y="' + by(22).toFixed(1) + '" text-anchor="middle" font-size="8.4" font-weight="800" fill="#92400e">Frosted Window + Solid 1×6 Pine Casing (43" Sill)</text>' +
      '<rect x="' + (ox - 5) + '" y="' + by(42).toFixed(1) + '" width="10" height="' + (28 * S).toFixed(1) + '" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>' +
      '<text x="' + bx(6).toFixed(1) + '" y="' + by(48).toFixed(1) + '" font-size="8.2" font-weight="800" fill="#166534">2×6 Blocking: B19 (15.75"×23.62") + Sink</text>' +
      '<rect x="' + (bx(W) - 1.625 * S).toFixed(1) + '" y="' + by(35).toFixed(1) + '" width="' + (1.625 * S).toFixed(1) + '" height="' + (47.125 * S).toFixed(1) + '" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>' +
      badgeSvg(bx(39), by(59), "J-01 EAST FURRING 1-5/8\": 12\" -> 10\" FINISHED WC", "#dc2626", "#ffffff") +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorLatchX).toFixed(1) + '" y2="' + by(H).toFixed(1) + '" stroke="#ffffff" stroke-width="5"/>' +
      '<rect x="' + bx(doorHingeX - 5.25).toFixed(1) + '" y="' + (by(H) - 3).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="6" fill="#fde68a" stroke="#b45309" stroke-width="1"/>' +
      '<rect x="' + bx(doorLatchX).toFixed(1) + '" y="' + (by(H) - 3).toFixed(1) + '" width="' + (5.25 * S).toFixed(1) + '" height="6" fill="#fde68a" stroke="#b45309" stroke-width="1"/>' +
      '<line x1="' + bx(doorHingeX).toFixed(1) + '" y1="' + by(H).toFixed(1) + '" x2="' + bx(doorHingeX).toFixed(1) + '" y2="' + by(H + 28).toFixed(1) + '" stroke="#15803d" stroke-width="3"/>' +
      '<path d="' + swingArc + '" fill="none" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 3"/>' +
      '<circle cx="' + bx(doorLatchX - 2).toFixed(1) + '" cy="' + by(H + 2).toFixed(1) + '" r="3.5" fill="#b45309"/>' +
      '<rect x="' + (bx(bswX) - 11).toFixed(1) + '" y="' + (by(H) - 10).toFixed(1) + '" width="22" height="10" rx="2" fill="#0f766e"/>' +
      '<text x="' + bx(bswX).toFixed(1) + '" y="' + (by(H) + 14).toFixed(1) + '" text-anchor="middle" font-size="8" font-weight="800" fill="#0f766e">BSW 2-Gang (16-5/16" W of SE)</text>' +
      badgeSvg(bx(36), by(73), "28\" OUTWARD DOOR · WEST HINGES / EAST KNOB BESIDE BSW", "#15803d", "#ffffff") +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="' + (svgH - 8) + '" text-anchor="middle" font-size="8.6" font-weight="800" fill="#475569">Hang 1/2" Mold-Guard Drywall Only After Framing, Blocking &amp; Rough-In Photos Pass</text>' +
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
      '<rect x="' + (ox + 3.875 * S).toFixed(1) + '" y="' + sy(35.125).toFixed(1) + '" width="' + (5.5 * S).toFixed(1) + '" height="' + (26.5 * S).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="1.2"/>' +
      '<rect x="' + (ox + 10.75 * S).toFixed(1) + '" y="' + sy(36.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.4"/>' +
      '<rect x="' + (ox + 14.625 * S).toFixed(1) + '" y="' + sy(35.125).toFixed(1) + '" width="' + (5.5 * S).toFixed(1) + '" height="' + (26.5 * S).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="1.2"/>' +
      '<rect x="' + (ox + 21.5 * S).toFixed(1) + '" y="' + sy(36.5).toFixed(1) + '" width="' + (2.5 * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.4"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(25.5).toFixed(1) + '" font-size="9.0" font-weight="800" fill="#0f172a">Stiles: 1×3 × 29-1/4" (11 Total) + Inner Bead Frames</text>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(19.8).toFixed(1) + '" font-size="8.6" font-weight="700" fill="#0369a1">3 × 29-1/4" = 87-3/4" &lt;= 96" Stick · Blue-Tape Check First!</text>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(14.2).toFixed(1) + '" font-size="8.7" font-weight="800" fill="#b91c1c">2 Coats Oil/Shellac Primer on ALL Cut Ends</text>' +
      '<rect x="' + ox + '" y="' + sy(7.25).toFixed(1) + '" width="' + (24 * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.6"/>' +
      '<text x="' + (ox + 26 * S).toFixed(1) + '" y="' + sy(4).toFixed(1) + '" font-size="9" font-weight="700" fill="#334155">1/8"–7-1/4" Base: 1×8 (7-1/8" Net) on 1/8" Shims</text>' +
      '<line x1="' + (ox - 8) + '" y1="' + sy(0).toFixed(1) + '" x2="' + (ox + 24 * S + 8).toFixed(1) + '" y2="' + sy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.5"/>' +
    '</svg></div>';
  }

  function buildSingleWainscotWallSvg(title, spanIn, bays, edgeLeft, edgeRight, ticksLabel, extraSvg) {
    var S = 4.6, ox = 72, oy = 42, H = 78.0;
    var svgW = Math.round(ox * 2 + spanIn * S + 48), svgH = Math.round(oy + H * S + 44);
    function wx(x) { return ox + x * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var stileW = 2.5, reveal = 1.0625;
    var clearBay = (spanIn - (bays + 1) * stileW) / bays;
    var stilesSvg = "", beadsSvg = "";
    for (var i = 0; i <= bays; i++) {
      var sx0 = i * (stileW + clearBay);
      stilesSvg += '<rect x="' + wx(sx0).toFixed(1) + '" y="' + wy(36.5).toFixed(1) + '" width="' + (stileW * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>' +
        '<text x="' + wx(sx0 + stileW / 2).toFixed(1) + '" y="' + (wy(43) - 5).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#0f766e">' + sx0.toFixed(1) + '"</text>';
      if (i < bays) {
        var bx0 = sx0 + stileW + reveal;
        var bw = Math.max(4, clearBay - 2 * reveal);
        beadsSvg += '<rect x="' + wx(bx0).toFixed(1) + '" y="' + wy(35.4375).toFixed(1) + '" width="' + (bw * S).toFixed(1) + '" height="' + (27.125 * S).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="1.3"/>';
      }
    }

    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="' + esc(title) + '">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.2" font-weight="800" fill="#0f172a">' + esc(title) + '</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (42.875 * S).toFixed(1) + '" fill="#f8fafc" stroke="#334155" stroke-width="1.4"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (0.75 * S).toFixed(1) + '" fill="#0f766e"/>' +
      '<rect x="' + ox + '" y="' + wy(42.25).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (5.75 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>' +
      stilesSvg +
      beadsSvg +
      '<rect x="' + ox + '" y="' + wy(7.25).toFixed(1) + '" width="' + (spanIn * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>' +
      (extraSvg ? extraSvg(wx, wy) : "") +
      badgeSvg(ox + spanIn * S / 2, wy(22), ticksLabel, "#0f172a", "#ffffff") +
      '<line x1="' + (ox - 10) + '" y1="' + wy(0).toFixed(1) + '" x2="' + (ox + spanIn * S + 10).toFixed(1) + '" y2="' + wy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.2" font-weight="800" fill="#b91c1c">' + esc(edgeLeft) + '</text>' +
      '<text x="' + (ox + spanIn * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.2" font-weight="800" fill="#334155">' + esc(edgeRight) + '</text>' +
    '</svg></div>';
  }

  function buildStep3WestWainscotSvg() {
    return buildSingleWainscotWallSvg(
      'WEST SINK WALL · 3 BAYS (45-1/2" · 1:1) · ← S 0" Casing | CL 22-3/4" | N 45-1/2" →',
      45.5, 3,
      '← SW 1×6 Door Casing = Tape 0"',
      '45-1/2" Sill / 35" Wet Stop →',
      '3 Equal Bays (~11-13/16" Clear · 9-11/16"×27-1/8" Beads)',
      function (wx, wy) {
        return '<rect x="' + wx(14.88).toFixed(1) + '" y="' + wy(73.62).toFixed(1) + '" width="' + (15.75 * 4.6).toFixed(1) + '" height="' + (23.62 * 4.6).toFixed(1) + '" fill="#f8fafc" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 2"/>' +
          '<text x="' + wx(22.75).toFixed(1) + '" y="' + wy(61.5).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#334155">B19 (15.75"×23.62")</text>' +
          '<circle cx="' + wx(7.5).toFixed(1) + '" cy="' + wy(65).toFixed(1) + '" r="6.5" fill="#b45309"/>' +
          '<text x="' + wx(7.5).toFixed(1) + '" y="' + (wy(65) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#7c2d12">Left 7-1/2"</text>' +
          '<circle cx="' + wx(38.0).toFixed(1) + '" cy="' + wy(65).toFixed(1) + '" r="6.5" fill="#b45309"/>' +
          '<text x="' + wx(38.0).toFixed(1) + '" y="' + (wy(65) + 16).toFixed(1) + '" text-anchor="middle" font-size="7.4" font-weight="800" fill="#7c2d12">Right 38"</text>' +
          '<circle cx="' + wx(24.5).toFixed(1) + '" cy="' + wy(48).toFixed(1) + '" r="6.5" fill="#1d4ed8"/>' +
          '<text x="' + (wx(24.5) + 10).toFixed(1) + '" y="' + (wy(48) + 3).toFixed(1) + '" font-size="7.8" font-weight="800" fill="#1e3a8a">V1 @ 48" AFF</text>';
      }
    );
  }

  function buildStep4EastWainscotSvg() {
    return buildSingleWainscotWallSvg(
      'EAST TOILET WALL · 3 BAYS (47-1/8" · 1:1 ON J-01 FURRING) · ← N 35" | S 82-1/8" →',
      47.125, 3,
      '← 35" Tile Stop = Tape 0"',
      'SE Corner (47-1/8" Span) →',
      '3 Equal Bays (~12-3/8" Clear · 10-1/4"×27-1/8" Beads)',
      function (wx, wy) {
        return '<rect x="' + wx(15.0625).toFixed(1) + '" y="' + wy(30).toFixed(1) + '" width="' + (17 * 4.6).toFixed(1) + '" height="' + (30 * 4.6).toFixed(1) + '" rx="4" fill="rgba(224,242,254,0.48)" stroke="#0284c7" stroke-width="1.4" stroke-dasharray="4 2"/>' +
          '<text x="' + wx(23.5625).toFixed(1) + '" y="' + wy(52).toFixed(1) + '" text-anchor="middle" font-size="8.2" font-weight="800" fill="#075985">10" WC Centered in Middle Bay (58-9/16" S)</text>' +
          '<rect x="' + (wx(38.4375) - 6).toFixed(1) + '" y="' + (wy(13) - 9).toFixed(1) + '" width="12" height="18" rx="2" fill="#1d4ed8"/>' +
          '<text x="' + wx(38.4375).toFixed(1) + '" y="' + (wy(13) - 13).toFixed(1) + '" text-anchor="middle" font-size="7.8" font-weight="800" fill="#1e3a8a">T1 @ 13" AFF</text>';
      }
    );
  }

  function buildStep5SouthWainscotSvg() {
    var S = 4.4, ox = 72, oy = 40, W = 72.125, H = 86.0;
    var svgW = Math.round(ox * 2 + W * S + 16), svgH = Math.round(oy + H * S + 44);
    function wx(xFromSE) { return ox + xFromSE * S; }
    function wy(aff) { return oy + (H - aff) * S; }
    var pierW = 32.625, stileW = 2.5, reveal = 1.0625, clearBay = (pierW - 3 * stileW) / 2;
    var stilesSvg = "", beadsSvg = "";
    for (var i = 0; i <= 2; i++) {
      var sx0 = i * (stileW + clearBay);
      stilesSvg += '<rect x="' + wx(sx0).toFixed(1) + '" y="' + wy(36.5).toFixed(1) + '" width="' + (stileW * S).toFixed(1) + '" height="' + (29.25 * S).toFixed(1) + '" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>';
      if (i < 2) {
        var bx0 = sx0 + stileW + reveal;
        var bw = clearBay - 2 * reveal;
        beadsSvg += '<rect x="' + wx(bx0).toFixed(1) + '" y="' + wy(35.4375).toFixed(1) + '" width="' + (bw * S).toFixed(1) + '" height="' + (27.125 * S).toFixed(1) + '" fill="none" stroke="#0f766e" stroke-width="1.3"/>';
      }
    }
    var doorLeftX = 37.875, doorRightX = 65.875;
    return '<div class="u4h-svg-wrap"><svg viewBox="0 0 ' + svgW + ' ' + svgH + '" role="img" aria-label="Step 5 South Door Wall 32-5/8 East Pier 2 Bays, BSW Switch and 28-Inch Outward Door">' +
      '<rect x="0" y="0" width="' + svgW + '" height="' + svgH + '" fill="#f8fafc" rx="8"/>' +
      '<text x="' + (svgW / 2).toFixed(1) + '" y="22" text-anchor="middle" font-size="11.4" font-weight="800" fill="#0f172a">SOUTH DOOR WALL · 32-5/8" EAST PIER (2 BAYS + BSW @ 48") &amp; 28" DOOR (1:1)</text>' +
      '<rect x="' + ox + '" y="' + oy + '" width="' + (W * S).toFixed(1) + '" height="' + (H * S).toFixed(1) + '" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>' +
      '<rect x="' + ox + '" y="' + wy(43).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (0.75 * S).toFixed(1) + '" fill="#0f766e"/>' +
      '<rect x="' + ox + '" y="' + wy(42.25).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (5.75 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.4"/>' +
      stilesSvg +
      beadsSvg +
      '<rect x="' + ox + '" y="' + wy(7.25).toFixed(1) + '" width="' + (pierW * S).toFixed(1) + '" height="' + (7.125 * S).toFixed(1) + '" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>' +
      '<rect x="' + (wx(16.3125) - 13).toFixed(1) + '" y="' + (wy(48) - 9).toFixed(1) + '" width="26" height="18" rx="3" fill="#0f766e" stroke="#ffffff" stroke-width="1.8"/>' +
      '<text x="' + wx(16.3125).toFixed(1) + '" y="' + (wy(48) - 13).toFixed(1) + '" text-anchor="middle" font-size="8.0" font-weight="800" fill="#0f766e">BSW 2-Gang @ 48" AFF (16-5/16" W of SE)</text>' +
      badgeSvg(wx(16.3125), wy(22), "32-5/8\" Pier = 2 Bays (12-9/16\" Clear)", "#0f172a", "#ffffff") +
      /* 1x6 (5-1/4") Door Casings + 28"x80" Outward Door */
      '<rect x="' + wx(pierW).toFixed(1) + '" y="' + wy(85.25).toFixed(1) + '" width="' + (38.5 * S).toFixed(1) + '" height="' + (85.25 * S).toFixed(1) + '" fill="#fde68a" stroke="#b45309" stroke-width="1.4"/>' +
      '<rect x="' + wx(doorLeftX).toFixed(1) + '" y="' + wy(80).toFixed(1) + '" width="' + (28 * S).toFixed(1) + '" height="' + (80 * S).toFixed(1) + '" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>' +
      '<text x="' + wx(51.875).toFixed(1) + '" y="' + wy(68).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="800" fill="#92400e">1×6 (5-1/4") Door Casing</text>' +
      '<polyline points="' + wx(doorRightX).toFixed(1) + ',' + wy(78).toFixed(1) + ' ' + wx(doorLeftX).toFixed(1) + ',' + wy(36).toFixed(1) + ' ' + wx(doorRightX).toFixed(1) + ',' + syDoorBot(wy) + '" fill="none" stroke="#15803d" stroke-width="1.4" stroke-dasharray="5 3"/>' +
      '<circle cx="' + (wx(doorLeftX) + 10).toFixed(1) + '" cy="' + wy(36).toFixed(1) + '" r="4.5" fill="#b45309" stroke="#ffffff" stroke-width="1.4"/>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(70).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(42).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<rect x="' + (wx(doorRightX) - 3).toFixed(1) + '" y="' + wy(14).toFixed(1) + '" width="5" height="10" fill="#166534"/>' +
      '<text x="' + wx(51.875).toFixed(1) + '" y="' + wy(54).toFixed(1) + '" text-anchor="middle" font-size="8.8" font-weight="800" fill="#166534">28" Outward Door</text>' +
      '<text x="' + wx(51.875).toFixed(1) + '" y="' + wy(45).toFixed(1) + '" text-anchor="middle" font-size="7.6" font-weight="700" fill="#166534">Knob Left (E) · Hinges Right (W)</text>' +
      '<line x1="' + (ox - 10) + '" y1="' + wy(0).toFixed(1) + '" x2="' + (ox + W * S + 10).toFixed(1) + '" y2="' + wy(0).toFixed(1) + '" stroke="#0f172a" stroke-width="2.6"/>' +
      '<text x="' + ox + '" y="' + (oy + H * S + 22) + '" text-anchor="start" font-size="9.2" font-weight="800" fill="#b91c1c">← SE Corner = Tape 0" (32-5/8" to 1×6 Casing)</text>' +
      '<text x="' + (ox + W * S).toFixed(1) + '" y="' + (oy + H * S + 22) + '" text-anchor="end" font-size="9.2" font-weight="800" fill="#334155">SW Corner (West Hinges) →</text>' +
    '</svg></div>';
  }
  function syDoorBot(wy) { return wy(2).toFixed(1); }

  function getSteps() {
    return [
      {
        num: 1,
        pillEn: "1. Door & Furring",
        pillEs: "1. Puerta y Tiras",
        pillRu: "1. Дверь и каркас",
        badgeEn: "Step 1 of 5 · Open-Wall Carpentry Prep",
        badgeEs: "Paso 1 de 5 · Preparación en Muro Abierto",
        badgeRu: "Шаг 1 из 5 · Подготовка каркаса",
        titleEn: "Frame 28\" Outward Door, Fur East Wall 1-5/8\" & Set Pine Window Trim",
        titleEs: "Enmarca Puerta 28\" Afuera, Engrosa Muro Este 1-5/8\" y Marco de Pino",
        titleRu: "Проём двери 28\" наружу, обрешётка 1-5/8\" и сосновый наличник окна",
        svgFn: buildStep1PrepSvg,
        whereEn: "Work clockwise on open framing: South door wall, East toilet wall, then West sink wall.",
        whereEs: "Avanza en muros abiertos: Muro Sur de puerta, Muro Este de inodoro y Muro Oeste de lavabo.",
        whereRu: "Работайте по каркасу: южная стена двери, восточная стена унитаза, затем западная стена.",
        grabRows: [
          {
            key: t("Door & East Furring", "Puerta y Tiras Este", "Дверь и обрешётка"),
            val: t("2×4 framing for 28\" outward door + 1-5/8\" furring on East dry wall", "Postes 2×4 para puerta 28\" + tiras 1-5/8\" en muro seco Este", "Брус 2×4 под дверь 28\" + рейки 1-5/8\" на восточной стене"),
            tag: "1-5/8\" furring"
          },
          {
            key: t("Window & Wood Backing", "Ventana y Refuerzos", "Окно и закладные"),
            val: t("Frosted window + solid pine 1×6 trim (43\" sill) + 2×6 cabinet blocking", "Ventana esmerilada + marco pino 1×6 (repisa 43\") + refuerzos 2×6", "Матовое окно + сосновый наличник 1×6 + брус 2×6 под шкаф"),
            tag: "Solid pine"
          },
          {
            key: t("1/2\" Mold-Guard Drywall", "Tablaroca 1/2\" Mold-Guard", "ГКЛ 1/2\" Mold-Guard"),
            val: t("Hang 2 sheets ONLY after open-wall framing and wire photos pass", "Cuelga 2 hojas SOLO después de aprobar fotos de bastidor y cables", "Монтировать 2 листа ТОЛЬКО после проверки фото открытых стен"),
            tag: "2 sheets"
          }
        ],
        actions: [
          {
            id: "w1a",
            en: "Frame South wall for a 28\" outward door (West hinges, East knob beside BSW).",
            es: "Enmarcar muro Sur para puerta abatible de 28\" (bisagras Oeste, perilla Este junto a BSW).",
            ru: "Соберите проём под дверь 28\" наружу (петли на Западе, ручка на Востоке у BSW)."
          },
          {
            id: "w1b",
            en: "Shim East dry wall out 1-5/8\" so the toilet drain lands at 10\" finished.",
            es: "Instalar listones de 1-5/8\" en muro seco Este para dejar el drenaje a 10\" terminados.",
            ru: "Набейте обрешётку 1-5/8\" на восточную стену под выпуск унитаза 10\"."
          },
          {
            id: "w1c",
            en: "Install frosted window with solid primed pine 1×6 trim and 43\" sill (zero MDF).",
            es: "Instala ventana esmerilada con marco de pino sólido 1×6 y repisa 43\" (cero MDF).",
            ru: "Установите матовое окно с сосновым наличником 1×6 и подоконником 43\" (без МДФ)."
          },
          {
            id: "w1d",
            en: "Add 2×6 wood blocking for mirror cabinet B19 (50\"–74\"), pedestal sink, and tub glass.",
            es: "Instalar refuerzos 2×6 para botiquín B19 (50\"–74\"), lavabo de pedestal y mampara.",
            ru: "Установите закладные 2×6 под шкаф B19 (50\"–74\"), раковину и стекло ванны."
          }
        ],
        guardEn: "Furring East wall 1-5/8\" brings the 12\" drain to 10\" finished after 1/2\" drywall.",
        guardEs: "Engrosar 1-5/8\" el muro Este lleva el drenaje de 12\" a 10\" terminados con el yeso.",
        guardRu: "Обрешётка 1-5/8\" выводит трубу 12\" на чистовой размер 10\" после монтажа ГКЛ.",
        checkEn: "Door framing, East furring, pine window trim, and blocking photographed before drywall.",
        checkEs: "Marco de puerta, engrosado Este, ventana y refuerzos fotografiados antes del yeso.",
        checkRu: "Проём двери, обрешётка, окно и закладные сняты на фото до монтажа ГКЛ."
      },
      {
        num: 2,
        pillEn: "2. Tape & 18 Sticks",
        pillEs: "2. Cinta y 18 Tiras",
        pillRu: "2. Замер и 18 реек",
        badgeEn: "Step 2 of 5 · Blue-Tape Layout & Saw Prep",
        badgeEs: "Paso 2 de 5 · Trazo con Cinta y Cortes",
        badgeRu: "Шаг 2 из 5 · Разметка и раскрой 18 реек",
        titleEn: "Tape-Check All 3 Wall Spans, Cut 18 Sticks & Prime Cut Ends",
        titleEs: "Mide los 3 Claros con Cinta, Corta 18 Tiras y Sella Cortes",
        titleRu: "Проверьте 3 пролёта, нарежьте 18 реек и загрунтуйте спилы",
        svgFn: buildStep2StackAndSawSvg,
        whereEn: "Measure clear drywall spans first (West ~45-1/2\", East ~47-1/8\", South pier ~32-5/8\"), then cut.",
        whereEs: "Mide primero los claros reales sobre yeso (Oeste ~45-1/2\", Este ~47-1/8\", Sur ~32-5/8\") y luego corta.",
        whereRu: "Сначала замерьте чистые пролёты по ГКЛ (Запад, Восток, Юг), затем пилите.",
        grabRows: [
          {
            key: t("18 Primed 96\" Trim Sticks", "18 Tiras de 96\"", "18 реек по 96\""),
            val: t("1×8 base · 11× stiles at 29-1/4\" (1×3) · 1×6 top rail · cap & bead", "Rodapié 1×8 · 11× verticales 29-1/4\" (1×3) · riel 1×6 · tapa y junquillo", "База 1×8 · 11 стоек 29-1/4\" (1×3) · царга 1×6 · карниз и багет"),
            tag: "18 sticks"
          },
          {
            key: t("Cut-End Sealer", "Sellador de Cortes", "Грунт торцов"),
            val: t("Oil or shellac primer — brush 2 coats on every cut end before nailing", "Primer de aceite o goma laca — 2 manos en cada corte antes de clavar", "Масляный или шеллачный грунт — 2 слоя на каждый спил до монтажа"),
            tag: "2 coats"
          }
        ],
        actions: [
          {
            id: "w2a",
            en: "Tape-measure clear spans on West, East, and South pier, then mark stile spots with blue tape.",
            es: "Mide los claros en Oeste, Este y mocheta Sur, y marca los verticales con cinta azul.",
            ru: "Замерьте пролёты на Западе, Востоке и Юге и разметьте стойки малярной лентой."
          },
          {
            id: "w2b",
            en: "Shoot a 43\" laser line to confirm top cap aligns with window sill below 48\" boxes.",
            es: "Trazar láser a 43\" y confirmar que la tapa alinee con la ventana bajo las cajas de 48\".",
            ru: "Проверьте лазером уровень 43\" вровень с подоконником и ниже коробок 48\"."
          },
          {
            id: "w2c",
            en: "Cut all 11 vertical 1×3 stiles at 29-1/4\" (4 West, 4 East, 3 South) plus rails and caps.",
            es: "Cortar los 11 verticales 1×3 a 29-1/4\" (4 Oeste, 4 Este, 3 Sur) más rieles y tapas.",
            ru: "Нарежьте 11 стоек 1×3 по 29-1/4\" (4 З, 4 В, 3 Ю), а также базы и карнизы."
          },
          {
            id: "w2d",
            en: "Paint 2 coats of oil or shellac primer onto every cut end and bottom edge before nailing.",
            es: "Pintar 2 manos de primer de aceite o goma laca en cada corte y canto inferior.",
            ru: "Нанесите 2 слоя грунта на все торцы и нижние кромки до монтажа."
          }
        ],
        guardEn: "Measure net South pier span after 1×6 door trim is up before cutting South rails; zero MDF near tub window.",
        guardEs: "Mide el claro real Sur con el marco 1×6 ya puesto antes de cortar; cero MDF en ventana.",
        guardRu: "Замеряйте пролёт Юга после установки наличника двери; никакого МДФ у окна ванны.",
        checkEn: "All 3 spans blue-taped and all 18-stick pieces cut and sealed with 2 primer coats.",
        checkEs: "Los 3 claros marcados y todas las piezas cortadas y selladas con 2 manos.",
        checkRu: "Все 3 пролёта размечены, детали нарезаны и загрунтованы в 2 слоя."
      },
      {
        num: 3,
        pillEn: "3. West Wall (3 Bays)",
        pillEs: "3. Muro Oeste (3)",
        pillRu: "3. Запад (3 секции)",
        badgeEn: "Step 3 of 5 · West Sink Wall (45-1/2\" · 3 Bays)",
        badgeEs: "Paso 3 de 5 · Muro Oeste (45-1/2\" · 3 Bahías)",
        badgeRu: "Шаг 3 из 5 · Западная стена (45-1/2\" · 3 секции)",
        titleEn: "Install West Wall 3-Bay Wainscot on 1/8\" Shims",
        titleEs: "Instala Lambrín de 3 Bahías en Muro Oeste sobre Calzas 1/8\"",
        titleRu: "Смонтируйте 3 секции панелей на Западе на клиньях 1/8\"",
        svgFn: buildStep3WestWainscotSvg,
        whereEn: "Face WEST (Left = SW door casing 0\", Right = 35\" tile stop at 45-1/2\"). Centerline is 22-3/4\".",
        whereEs: "Mira al OESTE (Izquierda = marco SO 0\", Derecha = tope azulejo a 45-1/2\"). El eje es 22-3/4\".",
        whereRu: "Лицом на ЗАПАД (слева — наличник 0\", справа — край плитки 45-1/2\"). Ось — 22-3/4\".",
        grabRows: [
          {
            key: t("West Wall Trim Set", "Juego Muro Oeste", "Комплект Запада"),
            val: t("1×8 base · 4× 29-1/4\" stiles · 1×6 top rail · cap & panel bead", "Base 1×8 · 4× verticales 29-1/4\" · riel 1×6 · tapa y junquillo", "База 1×8 · 4 стойки 29-1/4\" · царга 1×6 · карниз и багет"),
            tag: "45-1/2\""
          },
          {
            key: t("Shims & Fasteners", "Calzas y Clavos", "Клинья и крепёж"),
            val: t("1/8\" plastic floor shims, 18-ga stainless brads & panel adhesive", "Calzas plásticas 1/8\", clavos inox cal. 18 y adhesivo", "Пластиковые клинья 1/8\", нержавеющие шпильки 18-ga и клей"),
            tag: "18-ga inox"
          }
        ],
        actions: [
          {
            id: "w3a",
            en: "Set the 45-1/2\" 1×8 base on 1/8\" shims above floor tile (top at 7-1/4\").",
            es: "Instalar la base 1×8 de 45-1/2\" sobre calzas de 1/8\" encima del piso (arriba a 7-1/4\").",
            ru: "Установите базу 1×8 (45-1/2\") на клинья 1/8\" над плиткой пола."
          },
          {
            id: "w3b",
            en: "Level the 1×6 top rail and cap nose so top finishes at 43\" flush with window sill.",
            es: "Instalar a nivel el riel 1×6 y la tapa cerrando en 43\" al ras de la repisa de ventana.",
            ru: "Выставьте царгу 1×6 и карниз на 43\" вровень с подоконником."
          },
          {
            id: "w3c",
            en: "Mark 4 stile positions (0\" · 14.3\" · 28.7\" · 43.0\") centered on 22-3/4\".",
            es: "Marcar los 4 verticales (0\" · 14.3\" · 28.7\" · 43.0\") centrados en 22-3/4\".",
            ru: "Разметьте 4 стойки (0\" · 14,3\" · 28,7\" · 43,0\") по оси 22-3/4\"."
          },
          {
            id: "w3d",
            en: "Nail all 4 plumb 29-1/4\" stiles and mitered beads with 18-ga stainless brads.",
            es: "Instalar y anclar los 4 verticales de 29-1/4\" y junquillos a plomo con clavos inox cal. 18.",
            ru: "Закрепите 4 стойки 29-1/4\" и рамки багета нержавеющими шпильками."
          }
        ],
        guardEn: "Keep the 1/8\" shim gap under the base against moisture, and keep sink pipes inside the center bay.",
        guardEs: "Mantén la junta de 1/8\" abajo contra humedad y deja las tomas dentro de la bahía central.",
        guardRu: "Сохраняйте зазор 1/8\" у пола и проверьте выход труб внутри центральной секции.",
        checkEn: "West wall has 3 equal plumb bays centered on 22-3/4\" and level at 43\".",
        checkEs: "Muro Oeste con 3 bahías iguales centradas en 22-3/4\" y niveladas a 43\".",
        checkRu: "Западная стена собрана в 3 равные секции с карнизом на 43\"."
      },
      {
        num: 4,
        pillEn: "4. East Wall (3 Bays)",
        pillEs: "4. Muro Este (3)",
        pillRu: "4. Восток (3 секции)",
        badgeEn: "Step 4 of 5 · East Toilet Wall (47-1/8\" · 3 Bays)",
        badgeEs: "Paso 4 de 5 · Muro Este (47-1/8\" · 3 Bahías)",
        badgeRu: "Шаг 4 из 5 · Восточная стена (47-1/8\" · 3 секции)",
        titleEn: "Install East Wall 3-Bay Wainscot Over Furred Wall",
        titleEs: "Instala Lambrín de 3 Bahías en Muro Este",
        titleRu: "Смонтируйте 3 секции панелей на Востоке",
        svgFn: buildStep4EastWainscotSvg,
        whereEn: "Face EAST (Left = 35\" vertical tile bullnose stop 0\", Right = SE corner at 47-1/8\").",
        whereEs: "Mira al ESTE (Izquierda = boleado vertical 35\" = 0\", Derecha = esquina SE a 47-1/8\").",
        whereRu: "Лицом на ВОСТОК (слева — булноуз 35\" = 0\", справа — ЮВ угол 47-1/8\").",
        grabRows: [
          {
            key: t("East Wall Trim Set", "Juego Muro Este", "Комплект Востока"),
            val: t("1×8 base · 4× 29-1/4\" stiles · 1×6 top rail · cap & bead", "Base 1×8 · 4× verticales 29-1/4\" · riel 1×6 · tapa y junquillo", "База 1×8 · 4 стойки 29-1/4\" · царга 1×6 · карниз"),
            tag: "47-1/8\""
          },
          {
            key: t("Bidet Outlet T1 Fit", "Ajuste Contacto T1", "Коробка биде T1"),
            val: t("Box extender so vertical GFCI T1 (13\" high) sits flush in South bay", "Extensor para que el contacto vertical T1 (13\") quede al ras en bahía Sur", "Удлинитель коробки, чтобы T1 (13\") встала заподлицо"),
            tag: "Flush fit"
          }
        ],
        actions: [
          {
            id: "w4a",
            en: "Set the 47-1/8\" 1×8 base on 1/8\" shims from the 35\" bullnose stop to SE corner.",
            es: "Instalar la base 1×8 de 47-1/8\" sobre calzas 1/8\" del boleado 35\" a la esquina SE.",
            ru: "Установите базу 1×8 (47-1/8\") на клинья 1/8\" от булноуза 35\" до ЮВ угла."
          },
          {
            id: "w4b",
            en: "Level the 47-1/8\" 1×6 top rail and cap at 43\", butting into vertical bullnose Run C.",
            es: "Instalar a nivel el riel 1×6 y la tapa a 43\", topando limpio contra el boleado vertical C.",
            ru: "Выставьте царгу 1×6 и карниз на 43\" встык к вертикальному булноузу C."
          },
          {
            id: "w4c",
            en: "Mark East stile edges (0\" · 14.9\" · 29.8\" · 44.6\") for 3 equal bays.",
            es: "Marcar los 4 verticales (0\" · 14.9\" · 29.8\" · 44.6\") para 3 bahías iguales.",
            ru: "Разметьте 4 стойки (0\" · 14,9\" · 29,8\" · 44,6\") на 3 равные секции."
          },
          {
            id: "w4d",
            en: "Nail all 4 plumb 29-1/4\" stiles, keeping bidet outlet T1 clear inside the South bay.",
            es: "Instalar y anclar los 4 verticales de 29-1/4\" dejando libre el contacto T1 en la bahía Sur.",
            ru: "Закрепите 4 стойки 29-1/4\", оставив розетку T1 внутри южной секции."
          }
        ],
        guardEn: "Confirm 10\" finished flange-to-wall clearance for the toilet tank before nailing stiles.",
        guardEs: "Confirma 10\" libres de brida a muro terminado antes de clavar detrás del inodoro.",
        guardRu: "Проверьте чистовые 10\" от стены до фланца унитаза перед крепежом стоек.",
        checkEn: "East wall has 3 equal plumb bays, 43\" cap matches West wall, and T1 sits flush.",
        checkEs: "Muro Este con 3 bahías a plomo, tapa a 43\" alineada y T1 al ras.",
        checkRu: "Восточная стена собрана в 3 секции, карниз 43\" ровный, T1 заподлицо."
      },
      {
        num: 5,
        pillEn: "5. South Pier & Paint",
        pillEs: "5. Muro Sur y Pintura",
        pillRu: "5. Юг и покраска",
        badgeEn: "Step 5 of 5 · South Pier (2 Bays) & Paint",
        badgeEs: "Paso 5 de 5 · Mocheta Sur (2 Bahías) y Pintura",
        badgeRu: "Шаг 5 из 5 · Южный простенок и покраска",
        titleEn: "Build South 2-Bay Pier, Paint OC-65 & Silicone Floor",
        titleEs: "Arma Mocheta Sur de 2 Bahías, Pinta OC-65 y Sella Piso",
        titleRu: "Соберите 2 секции Юга, покрасьте OC-65 и просиликоньте пол",
        svgFn: buildStep5SouthWainscotSvg,
        whereEn: "Face SOUTH (Left = SE corner 0\", Right = East 1×6 door casing). Tape-verify clear pier span (~32-5/8\").",
        whereEs: "Mira al SUR (Izquierda = esquina SE 0\", Derecha = marco 1×6 puerta). Verifica el claro real (~32-5/8\").",
        whereRu: "Лицом на ЮГ (слева — ЮВ угол 0\", справа — наличник двери 1×6). Замерьте пролёт (~32-5/8\").",
        grabRows: [
          {
            key: t("South Pier Trim Set", "Juego Mocheta Sur", "Комплект Юга"),
            val: t("Cut 1×8 base, 1×6 rail & cap to measured span + 3× 29-1/4\" stiles", "Corta base 1×8, riel 1×6 y tapa al claro medido + 3× verticales 29-1/4\"", "База 1×8, царга 1×6 и карниз по замеру + 3 стойки 29-1/4\""),
            tag: "2 bays"
          },
          {
            key: t("Paint & Floor Sealant", "Pintura y Silicón", "Эмаль и силикон"),
            val: t("BM OC-65 Chantilly Lace Semi-Gloss + paintable caulk + 100% silicone", "BM OC-65 Chantilly Lace semibrillo + acrílico pintable + silicón 100%", "Полуглянцевая эмаль BM OC-65 + акрил + 100% силикон"),
            tag: "OC-65"
          }
        ],
        actions: [
          {
            id: "w5a",
            en: "Install South pier 1×8 base on 1/8\" shims, 43\" cap below BSW (48\"), and 3× 29-1/4\" stiles.",
            es: "Instala base 1×8 sobre calzas 1/8\", tapa a 43\" bajo BSW (48\") y 3× verticales 29-1/4\".",
            ru: "Установите базу 1×8 на клинья 1/8\", карниз 43\" ниже BSW и 3 стойки 29-1/4\"."
          },
          {
            id: "w5b",
            en: "Fill nail holes, sand smooth, and caulk wall seams (leave bottom 1/8\" floor gap open for now).",
            es: "Resanar clavos, lija y calafatea uniones con muro (deja libre el 1/8\" abajo hasta pintar).",
            ru: "Зашпаклюйте гвозди, отшлифуйте и пройдите швы (зазор 1/8\" у пола оставьте)."
          },
          {
            id: "w5c",
            en: "Paint 2 coats of BM OC-65 Chantilly Lace Semi-Gloss on wainscot, window trim, and 28\" door.",
            es: "Pintar 2 manos de BM OC-65 Chantilly Lace semibrillo en lambrín, ventana y puerta 28\".",
            ru: "Нанесите 2 слоя эмали BM OC-65 Chantilly Lace на панели, окно и дверь 28\"."
          },
          {
            id: "w5d",
            en: "Pull 1/8\" shims, seal base-to-tile joint with 100% silicone, and photograph all 3 walls.",
            es: "Retirar calzas 1/8\", sella unión con piso usando silicón 100% y fotografía los 3 muros.",
            ru: "Уберите клинья 1/8\", заполните шов у пола 100% силиконом и снимите 3 стены."
          }
        ],
        guardEn: "Never put rigid painter's caulk against floor tile — seal the 1/8\" floor gap with 100% silicone after paint dries.",
        guardEs: "Nunca pongas acrílico rígido contra el piso — sella el 1/8\" con silicón 100% tras secar pintura.",
        guardRu: "Не заполняйте нижний шов акрилом — после покраски используйте только 100% силикон.",
        checkEn: "All 8 wainscot bays (3 West · 3 East · 2 South) plus door and window finished in OC-65.",
        checkEs: "Las 8 bahías de lambrín (3 O · 3 E · 2 S) más puerta y ventana terminadas en OC-65.",
        checkRu: "Все 8 секций панелей, дверь и окно полностью окрашены эмалью OC-65."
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
      var nmAll = String((m && m.name_en) || "") + " " + String((m && m.status) || "");
      if (/return|oversized|20.?[x×].?32/i.test(nmAll)) return false;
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
        '<div class="u4h-info-title">' + esc(t("Parts for This Step", "Piezas de Este Paso", "Материалы этого шага")) + '</div>' +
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
      holdEl.innerHTML = '<strong>' + esc(t("Carpentry Rule:", "Regla Carpintería:", "Правило столярки:")) + '</strong> ' +
        esc(t("Solid pine window trim (zero MDF in wet zone) · Tape-check 3 spans before cutting · Prime all cuts 2 coats.",
              "Marco de ventana en pino sólido (cero MDF húmedo) · Mide los 3 claros antes de cortar · 2 manos de primer.",
              "Окно только из массива сосны · Замерьте 3 пролёта до резки · 2 слоя грунта на спилы."));
    }

    var host = document.getElementById("u4hBody");
    if (!host) return;
    var steps = getSteps();
    var idx = Math.max(0, Math.min(steps.length - 1, state.stepIdx));
    var pdfHref = state.lang === "es"
      ? "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_ES.pdf"
      : "../../documents/bathroom/2026-11-29_U4_Bathroom_Wainscot-Plan_RevR4_EN.pdf";

    var top = '<div class="u4h-datum-strip">' +
      '<span><strong>' + esc(t("Height:", "Altura:", "Высота:")) + '</strong> ' + esc(t("43\" cap · 8 bays total (3 West · 3 East · 2 South) · 18 sticks", "Tapa 43\" · 8 bahías (3 Oeste · 3 Este · 2 Sur) · 18 tiras", "Карниз 43\" · 8 секций (3 З · 3 В · 2 Ю) · 18 реек")) + '</span>' +
      '<details class="u4h-quiet-opts">' +
        '<summary>' + esc(t("Options & 18-Stick Sheet ▾", "Opciones y 18 Tiras ▾", "Опции и раскрой 18 реек ▾")) + '</summary>' +
        '<div class="u4h-quiet-opts-body">' +
          '<button type="button" id="u4hRefreshBtn" class="u4h-pill" data-u4-refresh="1" title="?live_refresh=1">↻ ' + esc(t("Refresh Live Data", "Actualizar Datos", "Обновить")) + '</button>' +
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
      if (idx === 1) body += '<details class="u4h-card" style="margin-top:10px;padding:10px 14px;"><summary style="cursor:pointer;font-weight:800;color:#0f766e;">🪵 ' + esc(t("Open 18-Stick Saw Map & Carpentry Materials Table ▾", "Abrir Mapa de 18 Tiras y Tabla de Materiales ▾", "Открыть карту раскроя 18 реек и материалы ▾")) + '</summary>' + renderStickAndMaterialsDrawer() + '</details>';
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
