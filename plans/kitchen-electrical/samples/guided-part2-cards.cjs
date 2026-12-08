/* Guided Plan SAMPLE: kitchen electrical, Part 2 (fridge wall), in the crew-guide style the owner approved on
   2026-12-08 ("build it but just be fucking better"): a short title, the one-line facing cue, the subpanel mini
   diagram with this part's breakers lit, then numbered actions in work order, each with only its own numbers and one
   big drawing of just that bit of wall. A short "For the electrician" end page stands in for the Builder Plan.

   Run from anywhere:  node plans/kitchen-electrical/samples/guided-part2-cards.cjs
   It writes guided-part2-cards.html beside this file (CSS inlined from guided-part2-cards.css, no script), which
   prints to Letter with plain Chrome.

   Facts are not copied in: positions and ranges come from goes.js (FIELD rows and their `ctl` numbers), the wall
   geometry and cables from content/data/kitchen-electrical-plan-data.json, the cable colour from builder.js.
   The two numbers that are not yet in those files are the fridge outlet height (decided 2026-12-08, now in
   electrical/SPEC.md circuit 2, kitchen/SPEC.md and continuity/CURRENT-DECISIONS.md, not yet in goes.js or the plan
   data) and are set below with their source. Nothing in the live plan is changed by this script. */
'use strict';
const fs = require('node:fs');
const P_ = require('node:path');
const D = require('../artwork.js');
const B = require('../builder.js');
const G = require('../goes.js');

const here = __dirname;
const data = JSON.parse(fs.readFileSync(P_.join(here, '../../../content/data/kitchen-electrical-plan-data.json'), 'utf8'));
const css = fs.readFileSync(P_.join(here, 'guided-part2-cards.css'), 'utf8');
const { esc, num, svg } = D;
const inch = n => num(n) + '″';
const span = (a, z) => (num(a) + '–' + num(z)).replace(/ /g, '');   /* 13–27½, no space before the fraction */

/* ---------- Facts, each read from its source ---------- */
const row = what => { const r = G.FIELD.find(f => f.what === what); if (!r || !r.ctl) throw Error('goes.js FIELD row missing: ' + what); return r; };
/* Plain words for FIELD text printed on the end page: goes.js says "panel strip"; the crew pages say what it is. */
const plain = s => String(s).replace(/the panel strip/g, 'the strip behind the panel').replace(/Panel strip/g, 'Strip behind the panel').replace(/panel strip/g, 'strip behind the panel');
const E1 = row('East 1 position').ctl;                 /* goes.js FIELD "East 1 position": 4–18, start 10 */
const E2 = row('East 2 position').ctl;                 /* goes.js FIELD "East 2 position": 30–52, start 45 */
const FR = row('Fridge outlet').ctl;                   /* goes.js FIELD "Fridge outlet": 68–79 along, start 78 */
const CH = row('Counter outlet height, all six').ctl;  /* goes.js FIELD: 6–12 above the counter, start 8 */
const RUNS = row('Runs for circuits 1 and 2').ctl;     /* goes.js FIELD: 24–34, start 34 and 24, 2 clear, strip from 53 */
const ROW = row('Drilled row height').ctl;             /* goes.js FIELD (part 3) "Drilled row height": start 30 */
const geom = data.room_geometry_in, east = geom.walls.east;
const COUNTER = geom.counter_height_aff;               /* plan data: 36 */
const zone = id => east.zones_from_se_north_in.find(z => z.id === id);
const CORNER_BASE = zone('cab-e-corner'), DRAWER_BASE = zone('cab-e-drawer'), FRIDGE = zone('app-fridge');
const STRIP = east.exclusion_zones[0];                 /* plan data: 13 to 27 1/2 from the SE corner, 53 up */
const BAY = data.subpanel_dining.kitchen_backside_station_from_se_model_in; /* plan data: panel centre 20 1/4 */
const BOX_H = COUNTER + CH.start;                      /* 36 + 8 = 44; plan data E1/E2 aff_in 44 */
/* Fridge outlet height: DECIDED 2026-12-08, centre 12 in above the finished floor (electrical/SPEC.md circuit 2;
   kitchen/SPEC.md; CURRENT-DECISIONS "Fridge outlet"). goes.js FIELD/ctl (40–56, start 44) and the plan data REF-1
   aff_in 44 are older and are not used here. */
const FRIDGE_H = 12;
/* Where each circuit drops inside the panel bay, as goes.js eastZones() draws it (circuit 1 at 17, circuit 2 at 23 1/2). */
const DROP1 = 17, DROP2 = 23.5;
/* Coil and staple numbers as goes.js guidedFridge() prints them: "A 36″ coil at the panel", "Staple within 8″ of each box". */
const COIL = 36, STAPLE = 8;
const r1 = data.planned_wire_routes.find(r => r.sp === 1), r2 = data.planned_wire_routes.find(r => r.sp === 2);
const jack = B.jacket(r1, 'en');
if (B.jacket(r2, 'en').key !== jack.key || r1.wire_gauge_awg !== r2.wire_gauge_awg) throw Error('circuits 1 and 2 no longer share one cable');
const CABLE = jack.word.toLowerCase() + ' ' + r1.wire_gauge_awg;   /* "yellow 12/2" */

/* ---------- Drawing frame: the fridge wall, face on, SE corner on the right. Equal x and y scale, 4 units per inch. ---------- */
const K = 4, S0 = 84, OX = 12, VW = 360, OY = 34;
function frame(hmax, opt = {}) {
  const X = s => OX + (S0 - s) * K, Y = h => OY + (hmax - h) * K;
  const rect = (s1, s0, h0, h1, attrs) => '<rect x="' + X(s1) + '" y="' + Y(h1) + '" width="' + (s1 - s0) * K + '" height="' + (h1 - h0) * K + '" ' + attrs + '/>';
  let b = '<rect x="' + X(S0) + '" y="' + Y(hmax) + '" width="' + S0 * K + '" height="' + hmax * K + '" fill="#fffefa"/>';
  for (const c of [CORNER_BASE, DRAWER_BASE]) b += rect(c.end_in, c.start_in, 0, COUNTER, 'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
  b += '<line x1="' + X(DRAWER_BASE.end_in) + '" x2="' + X(0) + '" y1="' + Y(COUNTER) + '" y2="' + Y(COUNTER) + '" stroke="#7b918c" stroke-width="2"/>';
  b += rect(FRIDGE.end_in, FRIDGE.start_in, 0, hmax, 'fill="none" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="7 4"');
  if (opt.panel) b += rect(STRIP.s_from_se_end_in, STRIP.s_from_se_start_in, STRIP.aff_bottom_in, hmax, opt.panel === 'skip'
    ? 'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.6"' : 'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="5 3"');
  b += '<line x1="' + X(S0) + '" x2="' + X(0) + '" y1="' + Y(0) + '" y2="' + Y(0) + '" stroke="#123f37" stroke-width="3"/>';
  b += '<line x1="' + X(0) + '" x2="' + X(0) + '" y1="' + Y(0) + '" y2="' + Y(hmax) + '" stroke="#123f37" stroke-width="3"/>';
  let t = T(X(0), OY - 12, 'SE corner', 'lab-b', 'end') + T(X(S0), OY - 12, '← north', 'ctx', 'start');
  if (opt.counterLabel) t += T(X(DRAWER_BASE.end_in) + 4, Y(COUNTER - 3.4), 'counter', 'ctx', 'start');
  if (opt.fridgeLabel) t += T(X((FRIDGE.start_in + FRIDGE.end_in) / 2), Y(opt.fridgeLabel), 'fridge space', 'ctx');
  return { X, Y, b, t, rect };
}
const T = (x, y, s, cl, anchor = 'middle') => '<text class="' + cl + '" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '">' + esc(s) + '</text>';
const line = (x1, y1, x2, y2, attrs) => '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" ' + attrs + '/>';
const path = (pts, attrs) => '<path d="' + pts.map((p, i) => (i ? 'L' : 'M') + p[0] + ' ' + p[1]).join(' ') + '" fill="none" ' + attrs + '/>';
/* Boxes drawn at cover-plate size (4 1/2 by 2 3/4 in): sideways for the counter outlets, upright for the fridge outlet. */
const boxAt = (F, s, h, sideways, fill = '#0c6862') => {
  const w = (sideways ? 4.5 : 2.75) * K, hh = (sideways ? 2.75 : 4.5) * K;
  return '<rect x="' + (F.X(s) - w / 2) + '" y="' + (F.Y(h) - hh / 2) + '" width="' + w + '" height="' + hh + '" rx="2" fill="' + fill + '" stroke="#fff" stroke-width="1.5"/>';
};
const band = (F, a, z, h, half) => '<rect x="' + F.X(z) + '" y="' + F.Y(h + half) + '" width="' + (z - a) * K + '" height="' + 2 * half * K + '" fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"/>';
const vdim = (F, s, h) => line(F.X(s), F.Y(0), F.X(s), F.Y(h), 'stroke="#35524d" stroke-width="1.6" marker-start="url(#ar)" marker-end="url(#ar)"');
const DEFS = '<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#35524d"/></marker>' +
  '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#f6dccb"/><line x1="0" y1="0" x2="0" y2="8" stroke="#c4704f" stroke-width="3"/></pattern></defs>';
const draw = (h, label, body) => svg(VW, h, label, DEFS + body);

/* Action 1: mark the boxes. Numbers: 10, 45, 44, 68–79, 12, and the slide ranges 4–18 and 30–52. */
function drawMark() {
  const F = frame(56, { counterLabel: true, fridgeLabel: 50 }), { X, Y } = F;
  let b = F.b, t = F.t;
  b += band(F, E1.min, E1.max, BOX_H, 2.25) + band(F, E2.min, E2.max, BOX_H, 2.25) + band(F, FR.min, FR.max, FRIDGE_H, 3);
  b += line(X(E2.start), Y(BOX_H), X(E1.start), Y(BOX_H), 'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
  b += boxAt(F, E1.start, BOX_H, true) + boxAt(F, E2.start, BOX_H, true) + boxAt(F, FR.start, FRIDGE_H, false);
  t += T(X(E1.start), Y(BOX_H + 4.2), 'East 1', 'lab-b') + T(X(E2.start), Y(BOX_H + 4.2), 'East 2', 'lab-b');
  t += T(X((E1.min + E1.max) / 2), Y(BOX_H - 6.4), span(E1.min, E1.max) + '″', 'lab') + T(X((E2.min + E2.max) / 2), Y(BOX_H - 6.4), span(E2.min, E2.max) + '″', 'lab');
  /* height of the counter outlets */
  b += vdim(F, 27, BOX_H); t += T(X(27) + 6, Y(18), inch(BOX_H), 'big', 'start');
  /* height of the fridge outlet */
  b += vdim(F, 65, FRIDGE_H) + line(X(65), Y(FRIDGE_H), X(FR.start + 1.4), Y(FRIDGE_H), 'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');
  t += T(X(65) - 6, Y(1.4), inch(FRIDGE_H), 'big', 'end');
  t += T(X(FRIDGE.end_in) + 4, Y(FRIDGE_H + 4.8), 'Fridge outlet', 'lab-b', 'start');
  /* along the wall, as a tape run from the SE corner */
  const ty = Y(0) + 30;
  b += line(X(S0), ty, X(0), ty, 'stroke="#123f37" stroke-width="2"') + line(X(0), ty - 8, X(0), ty + 8, 'stroke="#123f37" stroke-width="2"');
  for (const s of [E1.start, E2.start]) b += line(X(s), ty, X(s), ty + 8, 'stroke="#123f37" stroke-width="2"');
  b += line(X(FR.max), ty + 5, X(FR.min), ty + 5, 'stroke="#123f37" stroke-width="2"') + line(X(FR.max), ty, X(FR.max), ty + 9, 'stroke="#123f37" stroke-width="2"') + line(X(FR.min), ty, X(FR.min), ty + 9, 'stroke="#123f37" stroke-width="2"');
  t += T(X(0), ty - 8, 'along the wall from the SE corner', 'ctx', 'end');
  t += T(X(E1.start), ty + 31, inch(E1.start), 'big') + T(X(E2.start), ty + 31, inch(E2.start), 'big') + T(X((FR.min + FR.max) / 2), ty + 31, span(FR.min, FR.max) + '″', 'big');
  return draw(ty + 40, 'Fridge wall, face on, SE corner on the right: where to mark East 1, East 2 and the fridge outlet', b + t);
}

/* Action 2: drill the holes. Numbers: 34, 24, the strip behind the panel (13–27½, from 53 up) and the row at 30. */
function drawDrill() {
  const F = frame(64, { panel: 'skip', fridgeLabel: 45 }), { X, Y } = F;
  let b = F.b, t = F.t;
  const s0 = STRIP.s_from_se_start_in, s1 = STRIP.s_from_se_end_in, sb = STRIP.aff_bottom_in;
  t += T(X((s0 + s1) / 2), Y(sb + 4.4), 'skip', 'warn');
  t += T(X(s1) - 6, Y(sb + 6.4), 'Strip behind the panel', 'warn', 'end') + T(X(s1) - 6, Y(sb + 1.4), span(s0, s1) + '″, ' + inch(sb) + ' and up', 'warn', 'end');
  /* the sink-wall row (part 3): from the panel bay to the corner, 2 in clear each side */
  b += F.rect(BAY, 0, ROW.start - ROW.clear, ROW.start + ROW.clear, 'fill="#e4e8e6" stroke="#8a9a96" stroke-dasharray="4 3"');
  b += line(X(BAY), Y(ROW.start), X(0), Y(ROW.start), 'stroke="#69817b" stroke-width="1.6" stroke-dasharray="6 4"');
  b += line(X(6), Y(ROW.start - ROW.clear), X(6), Y(19.4), 'stroke="#69817b" stroke-width="1.2"');
  t += T(X(0) - 4, Y(15.4), 'Sink-wall row, ' + inch(ROW.start) + ' up:', 'lab', 'end') + T(X(0) - 4, Y(10.4), 'keep ' + inch(ROW.clear) + ' clear', 'lab', 'end');
  /* where the holes go */
  const holes = 'stroke="#15766a" stroke-width="4" stroke-linecap="round" stroke-dasharray="0.1 9"';
  b += line(X(E2.start), Y(RUNS.start1), X(E1.start), Y(RUNS.start1), holes);
  b += line(X(FR.start), Y(RUNS.start2), X(DROP2), Y(RUNS.start2), holes);
  b += line(X(DRAWER_BASE.end_in + 1), Y(RUNS.start1), X(E2.start + 2), Y(RUNS.start1), 'stroke="#15766a" stroke-width="1"');
  t += T(X(DRAWER_BASE.end_in + 1.5), Y(RUNS.start1 + 5.6), 'Circuit 1', 'lab-b', 'end') + T(X(DRAWER_BASE.end_in + 1.5), Y(RUNS.start1 - 2), inch(RUNS.start1) + ' up', 'big', 'end');
  t += T(X(66), Y(RUNS.start2 - 6.6), inch(RUNS.start2) + ' up', 'big') + T(X(66), Y(RUNS.start2 - 12.4), 'Circuit 2', 'lab-b');
  return draw(Y(0) + 14, 'Fridge wall, face on: where the holes for circuits 1 and 2 go, and what not to drill', b + t);
}

/* Cable paths, shared by actions 3 and 4 (positions as goes.js eastZones draws them). */
const cablePaths = F => {
  const { X, Y } = F, top = STRIP.aff_bottom_in;
  return {
    /* The feed comes in at East 1's north end; the second cable leaves from its south end, below the feed, so the
       two never cross or run side by side at the box. */
    c1: [[X(DROP1), Y(top)], [X(DROP1), Y(35.5)], [X(E1.start + 2.1), Y(35.5)], [X(E1.start + 2.1), Y(BOX_H - 1.4)]],
    c1b: [[X(E1.start - 2.1), Y(BOX_H - 1.4)], [X(E1.start - 2.1), Y(31.5)], [X(E2.start), Y(31.5)], [X(E2.start), Y(BOX_H - 1.4)]],
    c2: [[X(DROP2), Y(top)], [X(DROP2), Y(RUNS.start2)], [X(FR.start), Y(RUNS.start2)], [X(FR.start), Y(FRIDGE_H + 2.25)]]
  };
};
const yellow = p => path(p, 'stroke="#6d5a10" stroke-width="7" stroke-linejoin="round"') + path(p, 'stroke="#f2c418" stroke-width="4.2" stroke-linejoin="round"');
const badge = (x, y, n) => '<circle cx="' + x + '" cy="' + y + '" r="12" fill="#123f37" stroke="#fff" stroke-width="2"/>' + T(x, y + 5.6, n, 'num-in');
const staple = (x, y, vertical) => vertical ? line(x - 7, y, x + 7, y, 'stroke="#222" stroke-width="3"') : line(x, y - 7, x, y + 7, 'stroke="#222" stroke-width="3"');

/* Action 3: pull the cables. Numbers: the cable, the 36 in coil, staples within 8 in. */
function drawPull() {
  const F = frame(64, { panel: 'ghost', fridgeLabel: 45 }), { X, Y } = F, P = cablePaths(F);
  let b = F.b, t = F.t;
  t += T(X(BAY), Y(STRIP.aff_bottom_in + 4.4), 'panel', 'lab-b');
  t += T(X(STRIP.s_from_se_end_in) - 6, Y(STRIP.aff_bottom_in + 4.4), 'Leave a ' + inch(COIL) + ' coil at the panel', 'lab-b', 'end');
  b += yellow(P.c1) + yellow(P.c1b) + yellow(P.c2);
  b += boxAt(F, E1.start, BOX_H, true) + boxAt(F, E2.start, BOX_H, true) + boxAt(F, FR.start, FRIDGE_H, false);
  b += staple(X(E1.start + 2.1), Y(BOX_H - 4.5), true) + staple(X(E1.start - 2.1), Y(BOX_H - 7.5), true) + staple(X(E2.start), Y(BOX_H - 6), true) + staple(X(FR.start), Y(FRIDGE_H + 7), true);
  t += T(X(0) - 4, Y(BOX_H + 4.2), 'East 1', 'lab-b', 'end') + T(X(E2.start), Y(BOX_H + 4.2), 'East 2', 'lab-b');
  t += T(X(FR.start) + 10, Y(FRIDGE_H - 1.4), 'Fridge outlet', 'lab-b', 'start');
  /* Circuit 1: its number on the feed from the panel, and "1 · second cable" at the end of the East 1 to East 2 cable,
     level with it. Circuit 2 carries only its 2. */
  b += badge(X(DROP1), Y(48.5), '1') + badge(X(DROP2), Y(41), '2') + badge(X(62), Y(RUNS.start2), '2');
  t += T(X(E2.start + 1.2), Y(30.4), '1 · second cable', 'lab-b', 'end');
  const ny = Y(0) + 26;
  b += line(X(S0) + 4, ny - 5, X(S0) + 34, ny - 5, 'stroke="#6d5a10" stroke-width="7"') + line(X(S0) + 4, ny - 5, X(S0) + 34, ny - 5, 'stroke="#f2c418" stroke-width="4.2"');
  t += T(X(S0) + 42, ny, 'All three cables: ' + CABLE, 'lab-b', 'start');
  b += staple(X(S0) + 19, ny + 18, true);
  t += T(X(S0) + 42, ny + 24, 'Staples within ' + inch(STAPLE) + ' of each box', 'lab-b', 'start');
  return draw(ny + 34, 'Fridge wall, face on: the cables for circuits 1 and 2 from the panel to the boxes', b + t);
}

/* Action 4: check. No new numbers. */
function drawCheck() {
  const F = frame(64, { panel: 'ghost' }), { X, Y } = F, P = cablePaths(F);
  let b = F.b, t = F.t;
  t += T(X(BAY), Y(STRIP.aff_bottom_in + 4.4), 'panel', 'lab-b');
  for (const p of [P.c1, P.c1b, P.c2]) b += path(p, 'stroke="#b9c5c2" stroke-width="3" stroke-linejoin="round"');
  b += line(X(E2.start), Y(BOX_H), X(E1.start), Y(BOX_H), 'stroke="#0c6862" stroke-width="1.8" stroke-dasharray="6 4"');
  b += boxAt(F, E1.start, BOX_H, true) + boxAt(F, E2.start, BOX_H, true) + boxAt(F, FR.start, FRIDGE_H, false);
  t += T(X(26), Y(BOX_H + 3.4), '✓ level, one height', 'lab-b', 'end');
  t += T(X(STRIP.s_from_se_end_in) - 6, Y(STRIP.aff_bottom_in + 4.4), '✓ labels on both ends', 'lab-b', 'end');
  t += T(X(25), Y(RUNS.start2 + 2.4), '✓ plates on close holes', 'lab-b', 'end');
  t += T(X(FR.start) + 10, Y(FRIDGE_H - 1.4), '✓ box fronts set for the finish', 'lab-b', 'start');
  return draw(Y(0) + 12, 'Fridge wall, face on: what to check before moving on', b + t);
}

/* The Dining Subpanel, small, seen from the dining room: this part's breakers (1 and 2) lit, the rest grey. */
function drawPanel() {
  const x0 = 122, w = 116, y0 = 30, rh = 19, cw = 50;
  let b = '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + (10 * rh + 12) + '" rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>', t = '';
  for (let r = 0; r < 10; r++) for (const side of [0, 1]) {
    const n = 2 * r + 1 + side, x = side ? x0 + w - 6 - cw : x0 + 6, y = y0 + 6 + r * rh, lit = n === 1 || n === 2;
    b += '<rect x="' + x + '" y="' + y + '" width="' + cw + '" height="' + (rh - 4) + '" rx="2" ' + (lit ? 'fill="#0c6862" stroke="#0c6862"' : 'fill="#f1f3f2" stroke="#c2ccc9"') + '/>';
    b += '<text x="' + (x + cw / 2) + '" y="' + (y + rh - 8.5) + '" text-anchor="middle" style="font-size:15px;font-weight:' + (lit ? 800 : 500) + ';fill:' + (lit ? '#fff' : '#98a6a2') + ';stroke:none">' + n + '</text>';
  }
  const ry = y0 + 6 + (rh - 4) / 2;
  b += line(x0 - 4, ry, x0 + 6, ry, 'stroke="#0c6862" stroke-width="2"') + line(x0 + w - 6, ry, x0 + w + 4, ry, 'stroke="#0c6862" stroke-width="2"');
  t += T(x0 - 8, ry + 5, 'East 1, East 2', 'lab-b', 'end') + T(x0 - 8, ry + 23, '20 A', 'lab', 'end');
  t += T(x0 + w + 8, ry + 5, 'Fridge outlet', 'lab-b', 'start') + T(x0 + w + 8, ry + 23, '20 A', 'lab', 'start');
  t += T(x0 + w / 2, y0 - 10, 'Dining Subpanel', 'lab-b') + T(x0 + w / 2, y0 + 10 * rh + 34, 'seen from the dining room', 'ctx');
  return svg(VW, y0 + 10 * rh + 44, 'Dining Subpanel from the dining room: breakers 1 and 2 are this part, the rest are greyed', b + t);
}

/* ---------- The page ---------- */
const cue = 'You’re facing the fridge wall. The SE corner is on your right.';
const fig = (art, caption) => '<figure><p class="fig-cue">' + cue + '</p>' + art + (caption ? '<figcaption>' + caption + '</figcaption>' : '') + '</figure>';
const action = (n, head, src, paras, art, caption) => '<section class="action" id="a' + n + '">' + src +
  '<div class="words"><h2><span class="n">' + n + '</span>' + head + '</h2>' + paras.map(p => '<p>' + p + '</p>').join('') + '</div>' + fig(art, caption) + '</section>';

const body =
'<p class="sample">Sample for a usability check. Not the live plan.</p>' +
'<section class="part" id="part2"><div class="words">' +
'<p class="kicker">Kitchen electrical · Guided Plan · Part 2</p>' +
'<h1>Fridge wall: two outlets and the fridge outlet</h1>' +
'<p class="cue">You’re facing the fridge wall. The SE corner is on your right; the panel is behind this wall on the dining side.</p>' +
'<p class="floor-note">Every height is above the finished floor. Floor not down yet? Add t from Part 0.</p></div>' +
'<figure class="panel-fig">' + drawPanel() + '<figcaption>The breakers for this part: 1 and 2.</figcaption></figure>' +
'</section>' +

action(1, 'Mark the boxes.',
  '<!-- Sources. East 1: goes.js FIELD "East 1 position" (4–18, start 10); plan data E1 station_in 10; electrical/SPEC.md circuit 1.' +
  ' East 2: FIELD "East 2 position" (30–52, start 45); plan data E2 station_in 45. Height 44: FIELD "Counter outlet height, all six"' +
  ' (8 above a 36 counter, 44 up); plan data E1/E2 aff_in 44; SPEC "Counter outlet height (all six)". Sideways: CURRENT-DECISIONS' +
  ' (all six counter outlets horizontal). Fridge outlet: 68–79 from FIELD "Fridge outlet"; centre 12 in above the finished floor,' +
  ' near the left (north) edge, flush, behind the fridge: electrical/SPEC.md circuit 2, kitchen/SPEC.md, CURRENT-DECISIONS' +
  ' "Fridge outlet" (2026-12-08). Stud rule: brief ("find the studs first; if a mark lands on a stud, move the box within its range"). -->',
  ['Measure along the wall from the SE corner.',
   '<b>East 1</b>: ' + num(E1.start) + ' in from the corner, center ' + num(BOX_H) + ' in above the floor, sideways.',
   '<b>East 2</b>: ' + num(E2.start) + ' in, same height, sideways.',
   '<b>Fridge outlet</b>: near the left (north) edge of the fridge space, ' + span(FR.min, FR.max) + ' in from the corner, center ' + num(FRIDGE_H) + ' in above the floor.',
   'If a stud is on your mark, slide the box to the stud’s side: East 1 can sit ' + span(E1.min, E1.max) + ' in, East 2 ' + span(E2.min, E2.max) + ' in.'],
  drawMark(), 'Light band: where a box can slide if a stud is on the mark.') +

action(2, 'Drill the holes.',
  '<!-- Sources. Runs 34 and 24, behind the base cabinets: goes.js FIELD "Runs for circuits 1 and 2" (start 34 and 24, range 24–34,' +
  ' 2 in from the 30 in row, out of the strip from 53 up); electrical/SPEC.md "Circuits 1 and 2 on the fridge wall (east)".' +
  ' Strip: plan data east exclusion zone 13 to 27 1/2 from the SE corner, from 53 up; SPEC pre-wire checklist item 2.' +
  ' Row at 30: FIELD (part 3) "Drilled row height" start 30; artwork.js RUNS.east (row from the panel bay to the corner).' +
  ' Where the holes go: goes.js eastZones() (circuit 1 from East 1 to East 2 under the panel, circuit 2 from the panel bay to the fridge box). -->',
  ['<b>Circuit 1</b> runs at ' + num(RUNS.start1) + ' in, <b>circuit 2</b> at ' + num(RUNS.start2) + ' in, behind the base cabinets.',
   'Skip the strip behind the panel (' + span(STRIP.s_from_se_start_in, STRIP.s_from_se_end_in) + ' in from the corner, ' + num(STRIP.aff_bottom_in) + ' in and up) and stay ' + num(ROW.clear) + ' in clear of the sink-wall row at ' + num(ROW.start) + ' in.'],
  drawDrill(), 'Dotted lines: where the holes go.') +

action(3, 'Pull the cables (' + CABLE + ').',
  '<!-- Sources. Cable: plan data planned_wire_routes sp 1 and sp 2 (Yellow, 12/2, 20 A). Order: goes.js guidedFridge()' +
  ' ("Circuit 1: panel to East 1, then a second cable East 1 to East 2. Circuit 2: panel to the fridge box"); electrical/SPEC.md' +
  ' circuit 2 ("circuit 2 drops from its 24 in run to the box"). Coil 36 and staples within 8: goes.js guidedFridge(). Label both' +
  ' ends: goes.js guidedFridge(); SPEC sequence step 9. -->',
  ['<b>Circuit 1</b>: panel to East 1, then a second cable East 1 to East 2.',
   '<b>Circuit 2</b>: panel to the fridge box, dropping from its ' + num(RUNS.start2) + ' in run to the box.',
   num(COIL) + ' in coil at the panel, staples within ' + num(STAPLE) + ' in of each box, label both ends.'],
  drawPull(), 'The number on each cable is its circuit.') +

action(4, 'Check before moving on.',
  '<!-- Source: the owner-approved model page, step 4. No new numbers. -->',
  ['Boxes level and at one height, fronts set for the finish, plates on close holes, labels on.'],
  drawCheck(), '') +

/* ---------- End page: what the crew pages leave out ---------- */
'<section class="endpage" id="electrician">' +
'<!-- Stands in for the Builder Plan in this sample. Sources: goes.js FIELD rows for Part 2 and OWNER row "Outlet on the north (entry) wall";' +
' plan data subpanel_dining.slots_1_to_20 spaces 1 and 2 and planned_wire_routes sp 1 and 2; electrical/SPEC.md schedule rows 1 and 2;' +
' CURRENT-DECISIONS "Kitchen outlets and lights" and "Fridge outlet". -->' +
'<p class="kicker">Part 2 · Fridge wall</p><h2>For the electrician</h2>' +
'<p>The crew steps carry only the numbers to act on. The limits behind them, for whoever sets the boxes on site:</p>' +
'<h3>Breakers and cable</h3><table><thead><tr><th>Breaker</th><th>Cable</th><th>Serves</th><th>Protection</th></tr></thead><tbody>' +
'<tr><th scope="row">1 · ' + r1.breaker_amps + ' A AFCI</th><td>' + CABLE + '</td><td>East 1, then East 2</td><td>Each counter outlet is its own GFCI outlet (Test and Reset buttons)</td></tr>' +
'<tr><th scope="row">2 · ' + r2.breaker_amps + ' A AFCI/GFCI</th><td>' + CABLE + '</td><td>Fridge outlet, plain tamper-resistant, flush box (not recessed)</td><td>At the breaker: the outlet is hidden behind the fridge</td></tr>' +
'</tbody></table>' +
'<h3>Where each box may sit</h3><table><thead><tr><th>Box</th><th>Start</th><th>Range set on site</th><th>What sets the limit</th></tr></thead><tbody>' +
'<tr><th scope="row">East 1</th><td>' + inch(E1.start) + ' from the SE corner</td><td>' + esc(plain(row('East 1 position').range)) + '</td><td>' + esc(plain(row('East 1 position').governs)) + '</td></tr>' +
'<tr><th scope="row">East 2</th><td>' + inch(E2.start) + '</td><td>' + esc(plain(row('East 2 position').range)) + '</td><td>' + esc(plain(row('East 2 position').governs)) + '</td></tr>' +
'<tr><th scope="row">East 1 and East 2 height</th><td>' + inch(BOX_H) + ' up (' + inch(CH.start) + ' above a ' + inch(COUNTER) + ' counter)</td><td>' + esc(plain(row('Counter outlet height, all six').range)) + '</td><td>' + esc(plain(row('Counter outlet height, all six').governs)) + '</td></tr>' +
'<tr><th scope="row">Fridge outlet</th><td>About ' + inch(FR.start) + ', center ' + inch(FRIDGE_H) + ' up</td><td>' + span(FR.min, FR.max) + '″ from the SE corner, near the north edge of the fridge space; behind the fridge</td><td>Decided: a regular outlet at normal outlet height. Fridge manual (Haier QJS15HYRFS): no outlet zone, its own grounded outlet, no extension cord, 2″ gap at the back, so a flush box</td></tr>' +
'<tr><th scope="row">Runs for circuits 1 and 2</th><td>' + inch(RUNS.start1) + ' and ' + inch(RUNS.start2) + '</td><td>' + esc(plain(row('Runs for circuits 1 and 2').range)) + '</td><td>' + esc(plain(row('Runs for circuits 1 and 2').governs)) + '</td></tr>' +
'</tbody></table>' +
'<h3>Holes and staples</h3><ul><li>A steel nail plate wherever a hole edge is within 1 1/4″ of a stud face, and behind every cabinet back rail.</li><li>Staple within 8″ of each box and every 4 1/2′ along the run.</li><li>Cable length, plan estimate: about ' + num(r1.cut_length_ft) + ' ft for circuit 1 and ' + num(r2.cut_length_ft) + ' ft for circuit 2.</li></ul>' +
'<h3>Owner choice still open</h3><p><b>' + esc(G.OWNER.find(o => o.go === 2).what) + '</b>: ' + esc(G.OWNER.find(o => o.go === 2).options) + ' ' + esc(G.OWNER.find(o => o.go === 2).same) + '</p>' +
'</section>';

/* Phone: each table row stacks, every cell carrying its column name. */
const labelCells = h => h.replace(/<table>([\s\S]*?)<\/table>/g, (m, inner) => {
  const heads = [...inner.matchAll(/<th>([^<]*)<\/th>/g)].map(x => x[1]);
  return '<table class="stack">' + inner.replace(/<tr>([\s\S]*?)<\/tr>/g, (r, cells) => { let i = 0; return '<tr>' + cells.replace(/<(td|th scope="row")>/g, (c, tag) => { const lab = heads[i++] || ''; return tag === 'td' ? '<td data-label="' + lab + '">' : '<th scope="row" data-label="' + lab + '">'; }) + '</tr>'; }) + '</table>';
});
const html = '<!doctype html>\n<!-- GENERATED by guided-part2-cards.cjs from goes.js, artwork.js, builder.js and the plan data. Edit the script or the CSS, then run:\n' +
  '     node plans/kitchen-electrical/samples/guided-part2-cards.cjs\n' +
  '   PDF: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --no-pdf-header-footer --user-data-dir="$(mktemp -d)" --print-to-pdf=guided-part2-cards.pdf guided-part2-cards.html -->\n' +
  '<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kitchen electrical · Guided Plan · Part 2 sample</title><style>' + css + '</style></head>' +
  '<body><main>' + labelCells(body) + '</main></body></html>\n';
fs.writeFileSync(P_.join(here, 'guided-part2-cards.html'), html);
console.log('wrote', P_.join(here, 'guided-part2-cards.html'), html.length, 'bytes');
