/* Unit 4 Bathroom 43" Pine Wainscot — Interactive Plan, Rev R7 (English first).
 * Same numbers as builder-en.html / guided-en.html (src/data/bathroom-wainscot.json).
 * Parts 1–5. Live controls: three taped spans (South pier bay rule) and the under-cap moulding option (OPEN owner choice).
 * Item 3: same flat-wall tile joint West and East.
 * No adhesive, no glue, 0 MDF. Phone-first: taps >= 44px, drawing text >= 11px.
 */
(function () {
  "use strict";

  var STACK = { shim: 0.125, baseTop: 7.375, stileTop: 36.75, railTop: 42.25, cap: 43, stile: 29.375, stileW: 2.5, bead: 1.0625 };
  var KEY = "u4-bath-wainscot-r6";
  var state = load() || { part: 0, west: 45.5, east: 47.125, south: 31.875, uc: "A", done: {} };
  if (!state.uc) state.uc = "A";

  function load() { try { return JSON.parse(localStorage.getItem(KEY)); } catch (_) { return null; } }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (_) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function fr(x) {
    var n = Math.round(x * 16), w = Math.floor(n / 16), r = n % 16, d = 16;
    while (r && r % 2 === 0) { r /= 2; d /= 2; }
    if (!r) return w + '"';
    return (w ? w + "-" : "") + r + "/" + d + '"';
  }

  // ---- bay math (matches the Builder Plan) ----
  function wall(id) {
    if (id === "west") { var wd = state.west - 0.125; return { wood: wd, bays: 3, extra: 0, bay: (wd - 4 * STACK.stileW) / 3 }; }
    if (id === "east") { var we = state.east - 0.125; return { wood: we, bays: 3, extra: 0.75, bay: (we - 4 * STACK.stileW - 0.75) / 3 }; }
    var cw = state.south, n = cw >= 28 ? 2 : 1;
    return { wood: cw, bays: n, extra: 0, bay: (cw - (n + 1) * STACK.stileW) / n };
  }

  function bayList(w) {
    if (w.bays !== 3) { var a = []; for (var i = 0; i < w.bays; i++) a.push(w.bay); return a; }
    var side = Math.floor(w.bay * 16) / 16;
    return [side, w.bay * 3 - 2 * side, side];
  }

  // ---- drawings (true proportion, 360-wide viewBox) ----
  function elevation(id, title) {
    var w = wall(id), span = w.wood, VW = 360, VH = 320, pad = 34;
    var s = Math.min((VW - 2 * pad) / span, (VH - 70) / 46);
    var ox = (VW - span * s) / 2, oy = VH - 40;
    function X(i) { return ox + i * s; } function Y(a) { return oy - a * s; }
    var g = '<rect width="' + VW + '" height="' + VH + '" fill="#ffffff"/>';
    g += '<rect x="' + X(0) + '" y="' + Y(STACK.baseTop) + '" width="' + span * s + '" height="' + (STACK.baseTop - STACK.shim) * s + '" fill="#bbf7d0" stroke="#166534"/>';
    g += '<rect x="' + X(0) + '" y="' + Y(STACK.railTop) + '" width="' + span * s + '" height="' + 5.5 * s + '" fill="#fef3c7" stroke="#92400e"/>';
    g += '<rect x="' + X(0) + '" y="' + Y(STACK.cap) + '" width="' + span * s + '" height="' + 0.75 * s + '" fill="#ede9fe" stroke="#6d28d9"/>';
    var x = 0, bl = bayList(w);
    for (var i = 0; i <= w.bays; i++) {
      var sw = (id === "east" && i === w.bays) ? STACK.stileW + w.extra : STACK.stileW;
      g += '<rect x="' + X(x) + '" y="' + Y(STACK.stileTop) + '" width="' + sw * s + '" height="' + STACK.stile * s + '" fill="#e0f2fe" stroke="#0369a1"/>';
      if (i < w.bays) {
        var bx = x + sw;
        g += '<rect x="' + X(bx + STACK.bead) + '" y="' + Y(STACK.stileTop - STACK.bead) + '" width="' + (bl[i] - 2 * STACK.bead) * s + '" height="' + (STACK.stile - 2 * STACK.bead) * s + '" fill="none" stroke="#a21caf" stroke-width="1.5"/>';
        g += '<text x="' + X(bx + bl[i] / 2) + '" y="' + Y(22) + '" text-anchor="middle" font-size="11" font-weight="800" fill="#0f172a">' + fr(bl[i]) + '</text>';
        x = bx + bl[i];
      }
    }
    g += '<text x="' + VW / 2 + '" y="18" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a2f">' + esc(title) + '</text>';
    g += '<text x="' + VW / 2 + '" y="' + (oy + 22) + '" text-anchor="middle" font-size="12" font-weight="700" fill="#334155">Wood span ' + fr(span) + ' · ' + w.bays + (w.bays === 1 ? " bay" : " bays") + ' · equal scale</text>';
    g += '<text x="6" y="' + Y(STACK.cap) + '" font-size="11" font-weight="700" fill="#6d28d9">43"</text>';
    g += '<text x="6" y="' + Y(STACK.baseTop) + '" font-size="11" font-weight="700" fill="#166534">7-3/8"</text>';
    return '<svg viewBox="0 0 ' + VW + ' ' + VH + '" role="img" aria-label="' + esc(title) + '" style="width:100%;max-width:520px;height:auto;display:block;margin:0 auto;">' + g + "</svg>";
  }

  function stackSvg() {
    var VW = 360, VH = 330, s = 6.4, ox = 40, oy = VH - 14, g = '<rect width="360" height="330" fill="#ffffff"/>';
    var L = [[0, STACK.shim, "#e2e8f0", '1/8" shim'], [STACK.shim, STACK.baseTop, "#bbf7d0", '1×8 base to 7-3/8"'],
      [STACK.baseTop, STACK.stileTop, "#e0f2fe", '1×3 stiles 29-3/8"'], [STACK.stileTop, STACK.railTop, "#fef3c7", '1×6 rail to 42-1/4"'],
      [STACK.railTop, STACK.cap, "#ede9fe", '1×2 cap to 43"']];
    L.forEach(function (l, i) {
      var y = oy - l[1] * s, h = Math.max((l[1] - l[0]) * s, 2);
      g += '<rect x="' + ox + '" y="' + y + '" width="90" height="' + h + '" fill="' + l[2] + '" stroke="#334155"/>';
      var ty = i === 0 ? oy - 2 : (i === 4 ? y - 2 : y + h / 2 + 4);
      g += '<text x="' + (ox + 102) + '" y="' + ty + '" font-size="12" font-weight="800" fill="#0f172a">' + l[3] + "</text>";
    });
    return '<svg viewBox="0 0 ' + VW + " " + VH + '" role="img" aria-label="The layers, floor to 43 inches" style="width:100%;max-width:420px;height:auto;display:block;margin:0 auto;">' + g + "</svg>";
  }

  function tileJoint(title) {
    // Same flat-wall joint West and East: pine ~3/8" proud of tile, 2x6 bullnose kept, silicone tooled at tile depth.
    var s = 26, VW = 360, VH = 200, ox = 150, oy = 50, g = '<rect width="360" height="200" fill="#ffffff"/>';
    function R(x0, y0, x1, y1, f, st) { return '<rect x="' + (ox + x0 * s) + '" y="' + (oy + y0 * s) + '" width="' + (x1 - x0) * s + '" height="' + (y1 - y0) * s + '" fill="' + f + '" stroke="' + st + '"/>'; }
    g += R(-5, -0.8, 7.5, 0, "#fde7c7", "#b45309");
    g += R(-5, 0, 7.5, 0.5, "#e2e8f0", "#64748b");
    g += R(-5, 0.5, -2, 0.875, "#bae6fd", "#0284c7") + R(-2, 0.5, 0, 0.875, "#7dd3fc", "#0369a1");
    g += R(0, 0.5, 0.125, 0.875, "#f1f5f9", "#0284c7");
    g += R(0.125, 0.5, 2.625, 1.25, "#bbf7d0", "#15803d") + R(2.625, 0.5, 7.5, 1.25, "#ecfdf5", "#15803d");
    g += '<text x="' + VW / 2 + '" y="18" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a2f">' + esc(title) + "</text>";
    g += '<text x="' + (ox - 120) + '" y="' + (oy + 52) + '" font-size="12" font-weight="800" fill="#0369a1">tile + 2×6 bullnose</text>';
    g += '<text x="' + (ox + 14) + '" y="' + (oy + 62) + '" font-size="12" font-weight="800" fill="#15803d">pine, 3/8" proud of tile</text>';
    g += '<text x="' + VW / 2 + '" y="' + (VH - 10) + '" text-anchor="middle" font-size="12" font-weight="700" fill="#0284c7">1/8" Frost silicone, tooled flat at tile depth</text>';
    return '<svg viewBox="0 0 ' + VW + " " + VH + '" role="img" aria-label="' + esc(title) + '" style="width:100%;max-width:460px;height:auto;display:block;margin:0 auto;">' + g + "</svg>";
  }

  // ---- under-cap moulding options (OPEN owner choice; same as BW-10) ----
  var UC = [
    { id: "A", name: "A · Owned cove", t: 0.625, h: 0.625, cove: true, cap: 1.5, lip: '1/8"–1/4"', buy: [["Under-cap boards to buy", "0 (check at least 11 ft of owned cove)"], ["8167 bead boards", "8"], ["Cap boards", "2 × 1×2"]] },
    { id: "B1", name: "B1 · Slim base cap", t: 0.375, h: 1.25, cap: 1.5, lip: '3/8"', buy: [["Under-cap boards to buy", "2 × 8 ft slim base cap"], ["8167 bead boards", "8"], ["Cap boards", "2 × 1×2"]] },
    { id: "B2", name: "B2 · Deeper base cap", t: 0.5625, h: 1.75, cap: 1.5, lip: '3/16"–1/4"', buy: [["Under-cap boards to buy", "2 × 8 ft deeper base cap"], ["8167 bead boards", "8"], ["Cap boards", "2 × 1×2"]] },
    { id: "C1", name: "C1 · 8167 under 1×2", t: 0.6875, h: 1.0625, cap: 1.5, lip: '0"–1/16"', buy: [["Under-cap boards to buy", "+2 × 8167"], ["8167 bead boards", "10 (8 bays + 2 under-cap)"], ["Cap boards", "2 × 1×2"]] },
    { id: "C2", name: "C2 · 8167 under 1×3", t: 0.6875, h: 1.0625, cap: 2.5, lip: 'about 1"', buy: [["Under-cap boards to buy", "+2 × 8167"], ["8167 bead boards", "10 (8 bays + 2 under-cap)"], ["Cap boards", "2 × 1×3 (replace the 1×2)"]] }
  ];
  function ucOpt() { for (var i = 0; i < UC.length; i++) if (UC[i].id === state.uc) return UC[i]; return UC[0]; }
  function ucSvg() {
    var o = ucOpt(), s = 40, VW = 360, VH = 230, x0 = 120, y43 = 50, g = '<rect width="360" height="230" fill="#ffffff"/>';
    function Y(a) { return y43 + (43 - a) * s; }
    g += '<rect x="' + (x0 - 16) + '" y="' + Y(43.4) + '" width="16" height="' + 4.2 * s + '" fill="#f1f5f9" stroke="#94a3b8"/>';
    g += '<rect x="' + x0 + '" y="' + Y(42.25) + '" width="' + 0.75 * s + '" height="' + 3.0 * s + '" fill="#d1fae5" stroke="#166534"/>';
    g += '<rect x="' + x0 + '" y="' + Y(43) + '" width="' + o.cap * s + '" height="' + 0.75 * s + '" fill="#86efac" stroke="#14532d" stroke-width="1.5"/>';
    var cx = x0 + 0.75 * s, cy = Y(42.25), tt = o.t * s, hh = o.h * s;
    g += o.cove ? '<path d="M ' + cx + ',' + cy + ' L ' + (cx + tt) + ',' + cy + ' Q ' + (cx + 0.12 * tt) + ',' + (cy + 0.12 * hh) + ' ' + cx + ',' + (cy + hh) + ' Z" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>'
      : '<path d="M ' + cx + ',' + cy + ' L ' + (cx + tt) + ',' + cy + ' L ' + (cx + tt) + ',' + (cy + 0.3 * hh) + ' C ' + (cx + tt) + ',' + (cy + 0.7 * hh) + ' ' + (cx + 0.15 * tt) + ',' + (cy + 0.55 * hh) + ' ' + cx + ',' + (cy + hh) + ' Z" fill="#fde68a" stroke="#92400e" stroke-width="1.4"/>';
    g += '<line x1="' + (x0 - 16) + '" y1="' + Y(43) + '" x2="350" y2="' + Y(43) + '" stroke="#dc2626" stroke-width="1.3" stroke-dasharray="5,3"/>';
    g += '<text x="348" y="' + (Y(43) - 6) + '" text-anchor="end" font-size="13" font-weight="800" fill="#b91c1c">43" cap top</text>';
    g += '<text x="' + (x0 + 0.9 * s) + '" y="' + Y(40.2) + '" font-size="12" font-weight="700" fill="#166534">1×6 rail</text>';
    g += '<text x="' + (x0 - 22) + '" y="' + Y(41.5) + '" text-anchor="end" font-size="12" font-weight="700" fill="#475569">wall</text>';
    g += '<text x="' + VW / 2 + '" y="20" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a2f">Under-cap ' + esc(o.name) + ' · side view</text>';
    g += '<text x="' + VW / 2 + '" y="' + (VH - 10) + '" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">Lip under the cap: ' + esc(o.lip) + '</text>';
    return '<svg viewBox="0 0 ' + VW + " " + VH + '" role="img" aria-label="Under-cap moulding option ' + esc(o.id) + '" style="width:100%;max-width:460px;height:auto;display:block;margin:12px auto 0;">' + g + "</svg>";
  }
  function eastTransitionSvg() {
    // Face-on East wall near the 35" tile edge: tile 0–35" to 93-1/4"; bullnose 33–35"; wainscot to 43"; painted wall above.
    var S = 3.4, ox = 20, oy = 30, VW = 360, VH = 380, g = '<rect width="360" height="380" fill="#ffffff"/>';
    function X(x) { return ox + x * S; }
    function Y(a) { return oy + (96 - a) * S; }
    function R(x0, a0, x1, a1, f, st) { return '<rect x="' + X(x0) + '" y="' + Y(a1) + '" width="' + (x1 - x0) * S + '" height="' + (a1 - a0) * S + '" fill="' + f + '" stroke="' + st + '"/>'; }
    g += R(0, 0, 82.125, 96, "#f8fafc", "#94a3b8") + R(0, 22, 35, 93.25, "#e0f2fe", "#0284c7") + R(32, 0, 35, 22, "#e0f2fe", "#0284c7");
    g += R(0, 0, 32, 22, "#ffffff", "#0f172a") + R(33, 0, 35, 93.25, "#7dd3fc", "#0369a1");
    g += R(35.125, 0.125, 82.125, 7.375, "#d1fae5", "#166534") + R(35.125, 36.75, 82.125, 42.25, "#d1fae5", "#166534") + R(35.125, 42.25, 82.125, 43, "#86efac", "#14532d");
    [[0.125, 2.625], [14.6875, 17.1875], [29.3125, 31.8125], [43.875, 47.125]].forEach(function (p) { g += R(35 + p[0], 7.375, 35 + p[1], 36.75, "#bbf7d0", "#15803d"); });
    g += '<text x="' + X(16) + '" y="' + Y(60) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#0369a1">tile</text>';
    g += '<text x="' + X(60) + '" y="' + Y(68) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#475569">painted wall</text>';
    g += '<text x="' + X(16) + '" y="' + Y(10) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#1e3a8a">tub</text>';
    g += '<text x="' + X(58) + '" y="' + Y(38.2) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#166534">wainscot</text>';
    g += '<text x="' + X(34) + '" y="' + (Y(0) + 16) + '" text-anchor="middle" font-size="12" font-weight="800" fill="#0369a1">35" bullnose</text>';
    g += '<text x="' + (X(82.125) + 2) + '" y="' + (Y(43) + 4) + '" font-size="12" font-weight="800" fill="#b91c1c">43"</text>';
    g += '<text x="' + VW / 2 + '" y="18" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a2f">East wall: tile edge meets the wainscot</text>';
    return '<svg viewBox="0 0 ' + VW + " " + VH + '" role="img" aria-label="East wall tile-to-wainscot mock-up" style="width:100%;max-width:460px;height:auto;display:block;margin:12px auto 0;">' + g + "</svg>";
  }

  // ---- the five parts (5-slot crew card) ----
  function parts() {
    var s = wall("south");
    return [
      { title: "Part 1 — Before You Cut: Edges, Tapes & Base", svg: stackSvg(), inputs: true,
        where: "All three dry walls: West (sink), East (toilet), South pier by the door.",
        grab: '1×8 base (2 boards) · 1/8" floor shims · 2-1/2" 15-ga stainless finish nails · tape · mitre saw · level',
        actions: ['Wait for the window sill (bottom at 43"), the door casing and the 35" tile edges.', "Tape the West, East and South clear spans wall to wall; type each number in the boxes below.", 'Set 1/8" shims; cut the base to the taped spans; seal cut ends.', 'Nail the base into each stud with 2-1/2" stainless nails; check its top is 7-3/8" above the floor.'],
        guard: "No adhesive and no glue. Nails only.", check: 'Base top reads 7-3/8" above the finished floor on all three walls.' },
      { title: "Part 2 — West Wall (Sink Wall)", svg: elevation("west", "West wall, face-on") + tileJoint("8A West tile edge, looking down"),
        where: "West wall, from the South door casing to the North tile edge.",
        grab: '4 stiles at 29-3/8" · 1×6 rail · stainless finish nails',
        actions: ['Stile 4 (North, at the tile) stops 1/8" short of the bullnose (Item 3, 8A).', "Nail 4 stiles into studs at the bay marks.", 'Pin the 1×6 rail on top (36-3/4" to 42-1/4").', 'Nail a hidden 3/4" pine pad (primed all 6 sides) into the sink blocking in Bay 2, flush with Stiles 2 and 3, behind the sink bolts.', 'Check the sink before mounting: no back lip above 36-3/4"; spout no higher than about 41-1/2".', 'Check the sill: its horn overhangs ~1" past the tile line; if its bottom reads 42-7/8", trim 1/8" off all stiles; a new sill above 43" keeps the cap at 43" with a 45° return.', "Keep the vanity outlet horizontal and below the 50\" mirror cabinet."],
        guard: 'Cap top stays at 43", tucked under the window sill. Never raise it to the sill top (~44-3/8").', check: "Each bay is square and the widths match the drawing." },
      { title: "Part 3 — East Wall (Toilet Wall)", svg: elevation("east", "East wall, face-on") + tileJoint("8B East tile edge, looking down (same joint)") + eastTransitionSvg(),
        where: "East wall, from the 35\" tile edge to the Southeast corner.",
        grab: '3 stiles + 3-1/4" corner stile · 1×6 rail · stainless nails · flush box extender',
        actions: ["Pull the toilet for now; reset it after this wall.", 'The wall is already closed flat with the shower board: no furring step.', 'Nail stiles with 2-1/2" 15-ga stainless into studs.', "At the tile: stile 1/8\" off the bullnose, pine about 3/8\" proud (same joint as the West).", 'Toilet outlet centered at 15-1/2" in Bay 3.', 'At 43": end the cap and under-cap moulding with a 45° return, 1/8" short of the bullnose.', 'Above 43": paint the wall, then a small Frost silicone bead where the bullnose meets it.'],
        guard: "Check tank clearance to the finished pine face before resetting the toilet.", check: "East cap runs all the way to the corner." },
      { title: "Part 4 — South Pier & Southeast Corner", svg: elevation("south", "South pier, face-on"),
        where: "South wall between the East corner and the door casing.",
        grab: (s.bays + 1) + ' stiles · 1×6 rail · stainless nails',
        actions: ['Set the 3-1/4" East corner stile first (South face shows 2-1/2").', 'South clear wood = ' + fr(state.south) + ' → ' + s.bays + (s.bays === 1 ? " bay" : " bays") + ' (28" or wider = 2 bays; under 28" = 1 bay).', "Nail the stiles into studs; pin the rail.", 'Cut the South cap to butt the East cap (31-1/8" as drawn).'],
        guard: "Re-tape after the door casing is on; the bay count follows the tape.", check: "Bays are equal and the corner shows 2-1/2\" on both faces." },
      { title: "Part 5 — Beads, Cap, Under-Cap, Paint & Silicone", svg: stackSvg() + ucSvg(), ucOpts: true,
        where: "All three walls.",
        grab: '8 pine bead boards (10 with C1/C2) · 2 cap boards · under-cap moulding (owner picks) · 18-ga brads · filler · primer · enamel · silicone',
        actions: ['Miter a bead frame in every bay; pin with 1-1/2" 18-ga stainless brads.', 'Lay the cap flat at 43" (1×2; 1×3 only with option C2); nail 2" stainless at 12" O.C.', 'Under-cap moulding: fit the owner\'s pick under the cap (cap top stays at 43"); prime 2 coats first; 1-1/2" 18-ga stainless brads at 12" O.C., no glue.', "Fill holes, let dry, sand, spot-prime, then 2 coats of enamel.", "Pull shims. Silicone last: Warm Gray at the floor, Frost at the tile."],
        guard: "Paint shade and sheen are open — don't buy paint yet.", check: "All 8 bays (or 7 with a 1-bay South) beaded, capped and painted." }
    ];
  }

  function card(p, idx) {
    var acts = p.actions.map(function (a, i) {
      var id = "p" + idx + "a" + i, on = !!state.done[id];
      return '<label class="u4h-check-row" style="display:flex;gap:12px;align-items:flex-start;min-height:44px;padding:6px 0;cursor:pointer;">' +
        '<input type="checkbox" data-chk="' + id + '"' + (on ? " checked" : "") + ' style="width:24px;height:24px;flex-shrink:0;margin-top:2px;">' +
        "<span>" + esc(a) + "</span></label>";
    }).join("");
    var inputs = "";
    if (p.inputs) {
      inputs = '<div class="u4h-info-box" style="margin-top:10px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">' +
        ["west", "east", "south"].map(function (k) {
          var lbl = { west: "West span", east: "East span", south: "South clear wood" }[k];
          return '<label style="font-weight:700;font-size:14px;">' + lbl + '<input type="number" step="0.0625" inputmode="decimal" data-span="' + k + '" value="' + state[k] + '" style="width:100%;min-height:44px;font-size:16px;"></label>';
        }).join("") + "</div>";
    }
    var opts = "";
    if (p.ucOpts) {
      var o = ucOpt();
      opts = '<div class="u4h-info-box" style="margin-top:10px;"><strong>Under-cap moulding — owner\'s choice (OPEN):</strong>' +
        '<div class="u4h-pill-group" role="radiogroup" aria-label="Under-cap option" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;">' +
        UC.map(function (u) { return '<button type="button" class="u4h-pill' + (u.id === o.id ? " is-active" : "") + '" data-uc="' + u.id + '" role="radio" aria-checked="' + (u.id === o.id) + '" style="min-height:44px;min-width:56px;">' + u.id + "</button>"; }).join("") +
        "</div>" +
        '<table style="width:100%;margin-top:8px;border-collapse:collapse;font-size:15px;"><tbody>' +
        o.buy.map(function (r) { return '<tr><td style="padding:4px 6px;border-top:1px solid rgba(127,127,127,.3);">' + esc(r[0]) + '</td><td style="padding:4px 6px;border-top:1px solid rgba(127,127,127,.3);font-weight:700;">' + esc(r[1]) + "</td></tr>"; }).join("") +
        "</tbody></table>" +
        '<div style="margin-top:6px;font-size:14px;">Cut map (B1–C2): board 1 = East ~47" + West ~45-7/8"; board 2 = South ~31-7/8" + four 45° returns (~57-1/2" spare). Don\'t buy until the owner picks.</div></div>';
    }
    return '<section class="u4h-card" style="padding:12px 14px;">' +
      '<h2 style="margin:0 0 8px;">' + esc(p.title) + "</h2>" +
      '<div class="u4h-zoom-wrap">' + p.svg + "</div>" + opts + inputs +
      '<div class="u4h-info-box" data-crew-slot="where" style="margin-top:10px;"><strong>Where:</strong> ' + esc(p.where) + "</div>" +
      '<div class="u4h-info-box" data-crew-slot="grab" style="margin-top:8px;"><strong>Grab:</strong> ' + esc(p.grab) + "</div>" +
      '<div data-crew-slot="actions" style="margin-top:8px;">' + acts + "</div>" +
      '<div class="u4h-callout" data-crew-slot="guard" style="margin-top:8px;padding:10px 12px;border-left:4px solid #dc2626;"><strong>Watch:</strong> ' + esc(p.guard) + "</div>" +
      '<div class="u4h-info-box" data-crew-slot="check" style="margin-top:8px;"><strong>Check:</strong> ' + esc(p.check) + "</div>" +
      '<div style="display:flex;gap:8px;margin-top:12px;">' +
      (idx > 0 ? '<button type="button" class="u4h-btn" data-part="' + (idx - 1) + '" style="min-height:44px;flex:1;">← Part ' + idx + "</button>" : "") +
      (idx < 4 ? '<button type="button" class="u4h-btn is-primary" data-part="' + (idx + 1) + '" style="min-height:44px;flex:1;">Done — Part ' + (idx + 2) + " →</button>" : "") +
      "</div></section>";
  }

  function render() {
    var ps = parts(), idx = Math.max(0, Math.min(4, state.part | 0));
    var hold = document.getElementById("u4hHoldStrip");
    if (hold) hold.innerHTML = "<strong>Rules:</strong> nails only · 0 MDF · tape 3 spans first · cap top 43\" under the sill · keep the bullnose · under-cap OPEN.";
    var host = document.getElementById("u4hBody");
    if (!host) return;
    var pills = ps.map(function (p, i) {
      return '<button type="button" class="u4h-pill' + (i === idx ? " is-active" : "") + '" data-part="' + i + '" style="min-height:44px;">Part ' + (i + 1) + "</button>";
    }).join("");
    host.innerHTML =
      '<div class="u4h-card" style="padding:10px 14px;margin-bottom:10px;">' +
      '<h1 class="u4h-title" style="margin:0 0 6px;">Bathroom 43" Pine Wainscot (Parts 1–5)</h1>' +
      '<div class="u4h-pill-group" role="tablist" aria-label="Parts">' + pills + "</div>" +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;">' +
      '<a class="u4h-btn" href="./builder-en.pdf" target="_blank" rel="noopener" style="min-height:44px;display:inline-flex;align-items:center;">Builder Plan PDF</a>' +
      '<a class="u4h-btn" href="./guided-en.pdf" target="_blank" rel="noopener" style="min-height:44px;display:inline-flex;align-items:center;">Guided Plan PDF</a>' +
      "</div></div>" + card(ps[idx], idx);
    if (window.U4ZoomPan && typeof window.U4ZoomPan.attach === "function") { try { window.U4ZoomPan.attach(); } catch (_) {} }
    if (window.U4PlanNav && typeof window.U4PlanNav.reportPlanContext === "function") {
      try { window.U4PlanNav.reportPlanContext({ step: "part-" + (idx + 1), pbpStep: idx + 1, summary: "Bathroom 43\" Wainscot · " + ps[idx].title }); } catch (_) {}
    }
  }

  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("[data-part],[data-uc],[data-u4-refresh]") : null;
    if (!t) return;
    if (t.hasAttribute("data-part")) { state.part = +t.getAttribute("data-part"); save(); render(); window.scrollTo(0, 0); }
    else if (t.hasAttribute("data-uc")) { state.uc = t.getAttribute("data-uc"); save(); render(); }
    else if (t.hasAttribute("data-u4-refresh")) { window.location.search = "?live_refresh=1"; }
  });
  document.addEventListener("change", function (e) {
    var t = e.target;
    if (t.hasAttribute && t.hasAttribute("data-chk")) { state.done[t.getAttribute("data-chk")] = t.checked; save(); }
    if (t.hasAttribute && t.hasAttribute("data-span")) {
      var v = parseFloat(t.value);
      if (v > 10 && v < 90) { state[t.getAttribute("data-span")] = v; save(); render(); }
    }
  });
  var m = (window.location.hash || "").match(/part=(\d)/);
  if (m) state.part = +m[1] - 1;

  window.U4PLAN = {
    getState: function () {
      var p = parts()[Math.max(0, Math.min(4, state.part | 0))];
      return { planId: "bathroom-wainscot", part: (state.part | 0) + 1, summary: "Bathroom 43\" Wainscot · " + p.title + " · spans W " + fr(state.west) + ", E " + fr(state.east) + ", S " + fr(state.south) + " · under-cap option " + state.uc + " (OPEN)" };
    }
  };

  function boot() {
    if (window.U4PlanNav && typeof window.U4PlanNav.init === "function" && document.getElementById("u4hTopbar")) {
      try {
        window.U4PlanNav.init({
          planId: "bathroom-wainscot",
          headerEl: document.getElementById("u4hTopbar"),
          onLangChange: function () { render(); },
          onThemeChange: function () { render(); },
          onPlanData: function () {}
        });
      } catch (_) {}
    }
    if (window.U4LiveAi && typeof window.U4LiveAi.init === "function") {
      try {
        window.U4LiveAi.init({
          planId: "bathroom-wainscot",
          room: "bathroom",
          titleEn: "Bathroom 43\" Wainscot Plan",
          titleEs: "Baño: Plan de Lambrín 43\"",
          titleRu: "Ванная: План панелей 43\"",
          getContext: function () { return window.U4PLAN.getState().summary; }
        });
      } catch (_) {}
    }
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
