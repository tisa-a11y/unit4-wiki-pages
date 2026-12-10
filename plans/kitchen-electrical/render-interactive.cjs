/* Kitchen electrical R14.2 Interactive Plan: copy the Guided Plan words into the Interactive page.
   Run from any working directory, after render-editions.cjs:  node plans/kitchen-electrical/render-interactive.cjs
   Reads the two Guided editions (diy-en.html, diy-es.html), Builder reference tables (builder-en.html, builder-es.html)
   and the manuals index, and writes one JSON slot, <script id="ke-guided">, into index.html. The Interactive Plan shows
   these words as they are; it adds controls, live checks and tips, never facts of its own. Owner quotes ("The owner: ...")
   are left out: this is a crew page. */
const fs = require('node:fs');
const path = require('node:path');
const root = __dirname;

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

/* Split a paragraph containing one or more "<b>Label</b>: ..." clauses into clean per-item lines. */
function extractBoldItems(pInner) {
  if (!/<b>[^<]+<\/b>\s*:/.test(pInner)) return [];
  const parts = pInner.split(/(?=(?:^|[.!?]\s+)<b>[^<]+<\/b>\s*:)/).map(x => x.replace(/^[.!?]\s+/, '').trim()).filter(Boolean);
  /* Handle cases where split kept leading punctuation on previous sentence or starts cleanly with <b>Label</b>: */
  const out = [];
  for (const raw of pInner.split(/(?<=[\.\?!])\s+(?=<b>[^<]+<\/b>\s*:)/)) {
    const s = text(raw);
    if (s && /^[^:]{2,40}:/.test(s)) out.push(s);
  }
  return out.length ? out : parts.map(text).filter(s => /^[^:]{2,40}:/.test(s));
}

function parse(body) {
  const sec = {h1: '', intro: '', blocks: [], tables: [], notes: [], with: []};
  let b = body
    .replace(/<!--[\s\S]*?-->/g, '')
    .replace(/<div class="kicker">[\s\S]*?<\/div>/g, '')
    .replace(/<footer>[\s\S]*?<\/footer>/g, '')
    .replace(/<p class="part-name">[\s\S]*?<\/p>/g, '')
    .replace(/<figure[\s\S]*?<\/figure>/g, ' ');
  b = b.replace(/<div class="(note|hold)"><strong>([\s\S]*?)<\/strong>([\s\S]*?)<\/div>/g, (_, kind, h, inner) => {
    sec.notes.push({kind, h: text(h), text: text(inner)});
    return ' ';
  });
  let current = null;
  const open = h => { current = {h, list: [], text: [], items: [], calls: []}; sec.blocks.push(current); return current; };
  const re = /<h1>([\s\S]*?)<\/h1>|<p class="(?:intro|cue)">([\s\S]*?)<\/p>|<p class="with">([\s\S]*?)<\/p>|<div class="call">([\s\S]*?)<\/div>|<h2>([\s\S]*?)<\/h2>|<(ul|ol)[^>]*>([\s\S]*?)<\/\6>|<p class="owner-words">[\s\S]*?<\/p>|<p[^>]*>([\s\S]*?)<\/p>|<table[^>]*>([\s\S]*?)<\/table>/g;
  for (const m of b.matchAll(re)) {
    if (m[1] !== undefined) sec.h1 = text(m[1]);
    else if (m[2] !== undefined) { if (!sec.intro) sec.intro = text(m[2]); }
    else if (m[3] !== undefined) sec.with.push(text(m[3]));
    else if (m[4] !== undefined) {
      const target = current || open('');
      for (const pm of m[4].matchAll(/<p(?![^>]*class="call-head")[^>]*>([\s\S]*?)<\/p>/g)) {
        const line = text(pm[1]);
        if (line) target.calls.push(line);
      }
    }
    else if (m[5] !== undefined) open(text(m[5].replace(/<span class="n">[\s\S]*?<\/span>/g, '')));
    else if (m[7] !== undefined) (current || open('')).list.push(...[...m[7].matchAll(/<li>([\s\S]*?)<\/li>/g)].map(x => text(x[1])));
    else if (m[8] !== undefined) {
      const t = text(m[8]);
      if (!t) continue;
      if (!current && !sec.intro) { sec.intro = t; continue; }
      if (!current) continue;
      current.text.push(t);
      const bi = extractBoldItems(m[8]);
      if (bi.length) current.items.push(...bi);
    }
    else if (m[9] !== undefined) {
      const rows = [...m[9].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => text(c[1])));
      sec.tables.push({h: current ? current.h : '', head: rows[0] || [], rows: rows.slice(1)});
    }
  }
  for (const blk of sec.blocks) blk.text = blk.text.join('\n');
  return sec;
}

function builderSection(file, id) {
  const html = fs.readFileSync(path.join(root, file), 'utf8');
  const m = html.match(new RegExp('<section class="sheet[^"]*" id="' + id + '">([\\s\\S]*?)<\\/section>'));
  if (!m) throw Error(file + ': section ' + id + ' not found');
  return m[1];
}

function builderTable(file, id, index) {
  const body = builderSection(file, id);
  const tables = [...body.matchAll(/<table[^>]*>([\s\S]*?)<\/table>/g)];
  if (!tables[index]) throw Error(file + ': table #' + index + ' in ' + id + ' not found');
  const rows = [...tables[index][1].matchAll(/<tr>([\s\S]*?)<\/tr>/g)]
    .map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => text(c[1]).replace(/ Cu NM-B/g, '')));
  return {head: rows[0] || [], rows: rows.slice(1)};
}

function edition(file, builderFile) {
  const raw = sections(file);
  const out = {};
  for (const [id, body] of Object.entries(raw)) out[id] = parse(body);
  const panel = raw['g-go1-panel'] || '';
  let spaces = figureTexts(panel, 'small').slice(0, 20);
  if (spaces.length !== 20 && builderFile) {
    spaces = figureTexts(builderSection(builderFile, 'go1-layout'), 'small').slice(0, 20);
  }
  out.spaces = spaces;
  return out;
}

const en = edition('diy-en.html', 'builder-en.html'), es = edition('diy-es.html', 'builder-es.html');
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

/* The Dining Subpanel schedule (space, breaker, cable, exit, what it serves, part) and Builder-only reference tables
   (devices, models, cable takeoff) as the R14.2 Builder Plan prints them. */
function panelTable(file) {
  const html = fs.readFileSync(path.join(root, file), 'utf8');
  for (const t of html.matchAll(/<table[^>]*>([\s\S]*?)<\/table>/g)) {
    const rows = [...t[1].matchAll(/<tr>([\s\S]*?)<\/tr>/g)].map(r => [...r[1].matchAll(/<t[hd][^>]*>([\s\S]*?)<\/t[hd]>/g)].map(c => text(c[1]).replace(/ Cu NM-B/g, '')));
    if (rows.length > 10 && /^(Space|Espacio)$/.test(rows[0][0])) return {head: rows[0], rows: rows.slice(1)};
  }
  throw Error(file + ': panel schedule table not found');
}
en.panel = panelTable('builder-en.html');
es.panel = panelTable('builder-es.html');
en.devices = builderTable('builder-en.html', 'go7-devices', 0);
es.devices = builderTable('builder-es.html', 'go7-devices', 0);
en.ownerChoices = builderTable('builder-en.html', 'go8-decisions', 1);
es.ownerChoices = builderTable('builder-es.html', 'go8-decisions', 1);
en.models = builderTable('builder-en.html', 'go8-decisions', 2);
es.models = builderTable('builder-es.html', 'go8-decisions', 2);
en.takeoff = builderTable('builder-en.html', 'go8-takeoff', 0);
es.takeoff = builderTable('builder-es.html', 'go8-takeoff', 0);

const slot = {en, es, manuals};
const entry = path.join(root, 'index.html'), base = fs.readFileSync(entry, 'utf8');
const pattern = /(<script id="ke-guided" type="application\/json">)[\s\S]*?(<\/script>)/;
if (!pattern.test(base)) throw Error('Interactive Guided slot missing in index.html');
fs.writeFileSync(entry, base.replace(pattern, (_, start, end) => start + JSON.stringify(slot).replace(/</g, '\\u003c') + end));
