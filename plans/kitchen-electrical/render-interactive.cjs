/* Kitchen electrical R14 Interactive Plan: copy the Guided Plan words into the Interactive page.
   Run from any working directory, after render-editions.cjs:  node plans/kitchen-electrical/render-interactive.cjs
   Reads the two Guided editions (diy-en.html, diy-es.html) and the manuals index, and writes one JSON slot,
   <script id="ke-guided">, into index.html. The Interactive Plan shows these words as they are; it adds controls,
   live checks and tips, never facts of its own. Owner quotes ("The owner: ...") are left out: this is a crew page. */
const fs = require('node:fs');
const path = require('node:path');
const root = __dirname;
const G = require('./goes.js');

const ENT = {'&amp;':'&','&lt;':'<','&gt;':'>','&quot;':'"','&#39;':"'",'&nbsp;':' '};
const decode = s => s.replace(/&(?:amp|lt|gt|quot|#39|nbsp);/g, m => ENT[m]);
/* <br> keeps its line break; inline tags vanish; every other tag becomes a space. */
const text = html => decode(html.replace(/<br\s*\/?>/g, '\n').replace(/<\/?(?:strong|em|b|i|span|a|abbr|small|sup|sub)\b[^>]*>/g, '').replace(/<[^>]+>/g, ' '))
  .split('\n').map(l => l.replace(/\s+/g, ' ').trim()).filter(Boolean).join('\n');

function sections(file) {
  const html = fs.readFileSync(path.join(root, file), 'utf8');
  const out = {};
  for (const m of html.matchAll(/<section class="sheet[^"]*" id="(g-[^"]+)">([\s\S]*?)<\/section>/g)) out[m[1]] = m[2];
  return out;
}

/* Figure text labels, in drawing order (used for the panel space names). */
const figureTexts = (body, cls) => [...body.matchAll(new RegExp('<text class="' + cls + '"[^>]*>([^<]*)</text>', 'g'))].map(m => decode(m[1]));

function parse(body) {
  const sec = {h1: '', intro: '', blocks: [], tables: [], notes: []};
  let b = body.replace(/<div class="kicker">[\s\S]*?<\/div>/, '').replace(/<footer>[\s\S]*?<\/footer>/, '');
  b = b.replace(/<figure[\s\S]*?<\/figure>/g, ' ');
  b = b.replace(/<div class="(note|hold)"><strong>([\s\S]*?)<\/strong>([\s\S]*?)<\/div>/g, (_, kind, h, inner) => {
    sec.notes.push({kind, h: text(h), text: text(inner)});
    return ' ';
  });
  let current = null;
  const open = h => { current = {h, list: [], text: []}; sec.blocks.push(current); return current; };
  const re = /<h1>([\s\S]*?)<\/h1>|<p class="intro">([\s\S]*?)<\/p>|<h2>([\s\S]*?)<\/h2>|<(ul|ol)[^>]*>([\s\S]*?)<\/\4>|<p class="owner-words">[\s\S]*?<\/p>|<p[^>]*>([\s\S]*?)<\/p>|<table\b[^>]*>([\s\S]*?)<\/table>/g;
  for (const m of b.matchAll(re)) {
    if (m[1] !== undefined) sec.h1 = text(m[1]);
    else if (m[2] !== undefined) sec.intro = text(m[2]);
    else if (m[3] !== undefined) open(text(m[3]));
    else if (m[5] !== undefined) (current || open('')).list.push(...[...m[5].matchAll(/<li>([\s\S]*?)<\/li>/g)].map(x => text(x[1])));
    else if (m[6] !== undefined) (current || open('')).text.push(text(m[6]));
    else if (m[7] !== undefined) {
      const rows = [...m[7].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => text(c[1])));
      sec.tables.push({h: current ? current.h : '', head: rows[0] || [], rows: rows.slice(1)});
    }
  }
  for (const blk of sec.blocks) blk.text = blk.text.join('\n');
  return sec;
}

function edition(file) {
  const raw = sections(file);
  const out = {};
  for (const [id, body] of Object.entries(raw)) out[id] = parse(body);
  const dirRows = ((out['g-go1-panel'] && out['g-go1-panel'].tables && out['g-go1-panel'].tables[0]) || {rows: []}).rows.filter(r => r.length >= 3);
  out.spaces = dirRows.length
    ? dirRows.flatMap(r => /^13/.test(r[0]) ? Array(8).fill(r[1]) : /^15/.test(r[0]) ? Array(6).fill(r[1]) : [r[1]])
    : G.BREAKER_DIRECTORY.filter(row=>row.circuit).flatMap(row=>row.circuit==='13–20'?Array(8).fill(row.serves):row.circuit==='15–20'?Array(6).fill(row.serves):[decode(row.serves)]);
  return out;
}

const en = edition('diy-en.html'), es = edition('diy-es.html');
for (const [lang, ed] of [['en', en], ['es', es]]) {
  if (ed.spaces.length !== 20) throw Error(lang + ': panel figure lost its 20 space names');
  for (const id of Object.keys(en)) if (!ed[id]) throw Error(lang + ': Guided section missing ' + id);
}

/* Manuals for this plan: brand, a short model name, the kind of document and the file in documents/manuals/.
   Sensor dimmers are left out: the kitchen lights use plain dimmers only, and their part comes later. */
const index = JSON.parse(fs.readFileSync(path.join(root, '../../content/data/unit4-oem-manuals-index.json'), 'utf8'));
const manuals = index.manuals
  .filter(m => (m.plan_ids || []).includes('kitchen-electrical') && m.filename && !/sensor/i.test(m.model))
  .map(m => ({brand: m.brand, model: String(m.model).replace(/\s*\(.*$/, ''), doc: String(m.doc_type).replace(/\s*\(.*$/, ''), file: m.filename}));

/* The Dining Subpanel schedule (space, breaker, cable, exit, what it serves, part) as the Builder Plan prints it. */
function panelTable(html, source) {
  for (const t of html.matchAll(/<table>([\s\S]*?)<\/table>/g)) {
    const rows = [...t[1].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => text(c[1]).replace(/ Cu NM-B/g, '')));
    if (rows.length > 10 && /^(Space|Espacio)$/.test(rows[0][0])) return {head: rows[0], rows: rows.slice(1)};
  }
  throw Error(source + ': panel schedule table not found');
}
const seed = JSON.parse(fs.readFileSync(path.join(root, '../../content/data/kitchen-electrical-plan-data.json'), 'utf8'));
en.panel = panelTable(G.panelSchedule(seed, 'en'), 'English breaker details');
es.panel = panelTable(G.panelSchedule(seed, 'es'), 'Spanish breaker details');

const slot = {en, es, manuals};
const entry = path.join(root, 'index.html'), base = fs.readFileSync(entry, 'utf8');
const pattern = /(<script id="ke-guided" type="application\/json">)[\s\S]*?(<\/script>)/;
if (!pattern.test(base)) throw Error('Interactive Guided slot missing in index.html');
fs.writeFileSync(entry, base.replace(pattern, (_, start, end) => start + JSON.stringify(slot).replace(/</g, '\\u003c') + end));
