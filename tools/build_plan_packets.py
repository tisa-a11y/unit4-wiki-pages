#!/usr/bin/env python3
"""Build small plan packets from a full plan set, without changing a word or a drawing.

A packet is one job for one person in one visit: a cover page, then whole sheets copied byte for byte from the
full-set HTML. Each set has a manifest (packets.json) that lists the packets and their sheet ids. This tool writes
one HTML and one PDF per packet and language, plus a one-page index per language, from that manifest.

    python3 tools/build_plan_packets.py MANIFEST              write the HTML, print the PDFs with Chrome, then check
    python3 tools/build_plan_packets.py MANIFEST --no-pdf     write the HTML only
    python3 tools/build_plan_packets.py MANIFEST --check      check only (no writing)

MANIFEST is, for example, plans/kitchen-electrical/packets/packets.json.

The full-set HTML stays the source. Change a sheet there (or in its generator), rebuild the full set as its
SAVE-POINT.md says, then run this tool. A hand edit to a packet HTML is lost on the next run.

Without Python: open a packet HTML in Chrome, File > Print, Save as PDF, "Headers and footers" off,
"Background graphics" on. The paper size and margins are set inside the HTML.

The checks: every sheet of the full set is in exactly one packet (or listed as dropped in the manifest); every
packet is 10 pages or fewer; every sheet in a packet HTML is byte for byte the sheet in the full-set HTML; and,
on macOS, every page after the cover of every packet PDF carries exactly the words of one page of the full set,
printed fresh with the same Chrome (read with tools/pdf_pages.js). Python standard library only.
"""
from __future__ import annotations

import argparse
import collections
import html as htmllib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PDF_PAGES_JS = ROOT / "tools" / "pdf_pages.js"
MAX_PAGES = 10

WORDS = {
    "en": {
        "unit": "1231 11th Avenue · Unit 4",
        "packet": "Packet",
        "packets": "packets",
        "for": "For",
        "sheets": "Sheets in this packet",
        "locked": "Locked on these sheets",
        "open": "Open on these sheets",
        "none": "None prints on these sheets.",
        "summary": "Every open item and locked decision, in full: packet {key}, {sheets}.",
        "summary_here": "Every open item and locked decision, in full, is in this packet: {sheets}.",
        "sheet_one": "sheet “{a}”",
        "sheet_many": "sheets {a} and “{b}”",
        "next": "Next",
        "open_next": "Open next: packet {key} · {title}.",
        "last": "This is the last packet of this set ({source}). The index lists every packet.",
        "cover_foot": "Packet cover · not a drawing sheet",
        "index": "Index",
        "index_title": "{set} · packets",
        "index_lead": "One packet is one job for one visit. Each packet starts with a cover page that says what it is for, what is locked, what is open and which packet comes next.",
        "index_lead_nocover": "Each standalone part opens directly on the first page of that part (no cover page).",
        "total_nocover": "{n} pages in all.",
        "col_packet": "Packet",
        "col_for": "For",
        "col_sheets": "Sheets",
        "col_pages": "Pages",
        "full_set": "Full set, unchanged",
        "total": "{n} pages in all, covers included.",
        "dropped": "Not carried into a packet",
        "other_lang": "Español",
        "pdf": "PDF",
        "prev": "Previous",
        "next_nav": "Next",
        "index_foot": "Packet index",
    },
    "es": {
        "unit": "1231 11th Avenue · Unidad 4",
        "packet": "Paquete",
        "packets": "paquetes",
        "for": "Para",
        "sheets": "Hojas de este paquete",
        "locked": "Fijado en estas hojas",
        "open": "Abierto en estas hojas",
        "none": "Ninguno se imprime en estas hojas.",
        "summary": "Todos los puntos abiertos y las decisiones fijadas, completos: paquete {key}, {sheets}.",
        "summary_here": "Todos los puntos abiertos y las decisiones fijadas, completos, están en este paquete: {sheets}.",
        "sheet_one": "hoja “{a}”",
        "sheet_many": "hojas {a} y “{b}”",
        "next": "Siguiente",
        "open_next": "Abre después: paquete {key} · {title}.",
        "last": "Este es el último paquete de este juego ({source}). El índice lista todos los paquetes.",
        "cover_foot": "Portada del paquete · no es una hoja de dibujo",
        "index": "Índice",
        "index_title": "{set} · paquetes",
        "index_lead": "Un paquete es un trabajo para una visita. Cada paquete empieza con una portada que dice para qué sirve, qué está fijado, qué sigue abierto y qué paquete sigue.",
        "index_lead_nocover": "Cada parte independiente abre directamente en la primera página de esa parte (sin portada).",
        "total_nocover": "{n} páginas en total.",
        "col_packet": "Paquete",
        "col_for": "Para",
        "col_sheets": "Hojas",
        "col_pages": "Páginas",
        "full_set": "Juego completo, sin cambios",
        "total": "{n} páginas en total, con portadas.",
        "dropped": "No pasa a ningún paquete",
        "other_lang": "English",
        "pdf": "PDF",
        "prev": "Anterior",
        "next_nav": "Siguiente",
        "index_foot": "Índice de paquetes",
    },
}

# The one wording each plan already uses for an open item, in each language.
OPEN_RE = {
    "en": re.compile(r"OPEN: recommended .{3,500}?; not yet accepted"),
    "es": re.compile(r"ABIERTO: se recomiendan? .{3,500}?; a[uú]n no aceptad[oa]s?"),
}
LOCKED_RE = re.compile(r"<strong>([^<]*(?:LOCKED: accepted|FIJADO: aceptado)[^<]*)</strong>")

PACKET_CSS = """
.pk-nav{max-width:950px;margin:0 auto;padding:12px 24px;display:flex;gap:16px;flex-wrap:wrap;font:15px/1.4 system-ui,sans-serif}
.pk-nav a{color:#0e6159}
.pk-cover{max-width:950px;margin:0 auto 22px;background:#fffefa;border-top:3px solid #116e66;padding:30px 36px;font:16px/1.42 system-ui,sans-serif;color:#172d2c;box-sizing:border-box}
.pk-cover .pk-kicker,.pk-cover .pk-foot{display:flex;justify-content:space-between;gap:20px;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#465c5a;font-weight:650}
.pk-cover h1{font-family:Georgia,serif;font-weight:500;font-size:34px;line-height:1.1;letter-spacing:-.02em;margin:12px 0 8px;color:#172d2c}
.pk-cover h2{font-size:17px;margin:16px 0 6px;color:#172d2c}
.pk-cover p{margin:6px 0}
.pk-cover .pk-lead{font-size:18px}
.pk-cover ol,.pk-cover ul{margin:4px 0;padding-left:1.4em}
.pk-cover li{margin:3px 0}
.pk-cover .pk-id{color:#465c5a;font-size:.85em}
.pk-cover .pk-item{list-style:none;margin:6px 0 6px -1.4em;padding:6px 10px;border-left:4px solid #8a6a1f;background:#fbf6e6}
.pk-cover .pk-item.pk-locked{border-color:#116e66;background:#eef4ee}
.pk-cover .pk-foot{border-top:1px solid #b6c9c5;margin-top:18px;padding-top:9px;font-size:10px}
.pk-cover table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}
.pk-cover th,.pk-cover td{text-align:left;padding:6px 5px;vertical-align:top;border-bottom:1px solid #b6c9c5}
.pk-cover thead{background:#e9efea}
@media print{
  .pk-nav{display:none!important}
  .pk-cover{max-width:none;margin:0;padding:6px 0 0;box-shadow:none;break-after:page;page-break-after:always;font-size:10pt;line-height:1.3}
  .pk-cover h1{font-size:22pt;margin:8px 0 6px}
  .pk-cover h2{font-size:12pt;margin:9px 0 3px}
  .pk-cover .pk-lead{font-size:11pt}
  .pk-cover li{margin:2px 0}
  .pk-cover .pk-item{margin:3px 0 3px -1.4em;padding:3px 8px}
  .pk-cover .pk-foot{margin-top:10px;padding-top:6px;font-size:8pt}
  .pk-cover table{font-size:9.5pt}
  .pk-cover *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""


# ---------------------------------------------------------------- reading a full set

def split_sheets(html: str, code_re: str | None = None):
    """Split a full-set HTML into (prefix, [(sheet_id, sheet_html)], between, suffix).

    A sheet is a top-level <section>. Its id is the section's id attribute or, when it has none, the first match
    of code_re in its text. `between` is whatever stood between sheets (whitespace or comments are expected).
    """
    tokens = list(re.finditer(r"<section\b[^>]*>|</section\s*>", html))
    depth, start, spans = 0, None, []
    for t in tokens:
        if t.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                spans.append((start, t.end()))
            if depth < 0:
                raise ValueError("unbalanced </section>")
        else:
            if depth == 0:
                start = t.start()
            depth += 1
    if depth:
        raise ValueError("unclosed <section>")
    if not spans:
        raise ValueError("no <section> sheets found")
    sheets, between = [], []
    for i, (a, b) in enumerate(spans):
        chunk = html[a:b]
        tag = re.match(r"<section\b[^>]*>", chunk).group(0)
        m = re.search(r'\bid="([^"]+)"', tag)
        sid = m.group(1) if m else None
        if sid is None and code_re:
            m = re.search(code_re, visible_text(chunk))
            sid = m.group(0) if m else None
        if sid is None:
            raise ValueError(f"sheet {i + 1} has no id and no sheet code")
        sheets.append((sid, chunk))
        if i:
            between.append(html[spans[i - 1][1]:a])
    ids = [s for s, _ in sheets]
    dupes = [s for s, n in collections.Counter(ids).items() if n > 1]
    if dupes:
        raise ValueError(f"duplicate sheet ids: {dupes}")
    return html[:spans[0][0]], sheets, between, html[spans[-1][1]:]


def visible_text(fragment: str, keep_svg: bool = True) -> str:
    s = re.sub(r"<(style|script)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    if not keep_svg:
        s = re.sub(r"<svg\b.*?</svg>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>|</(p|li|div|td|th|h\d|tr|text|figcaption|header|footer)>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = htmllib.unescape(s)
    return "\n".join(re.sub(r"[ \t\r\f\v]+", " ", line).strip() for line in s.split("\n"))


def sheet_title(chunk: str, sid: str) -> str:
    for tag in ("h1", "h2"):
        m = re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}>", chunk, flags=re.S | re.I)
        if m:
            t = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()
            if t:
                return t
    return sid


def open_lines(chunks: list[str], lang: str) -> list[str]:
    """Every distinct "OPEN: recommended ...; not yet accepted" sentence on the sheets, drawing text included
    (a drawing may wrap the sentence over several lines)."""
    seen, out = set(), []
    for chunk in chunks:
        text = re.sub(r"\s+", " ", visible_text(chunk, keep_svg=True))
        for m in OPEN_RE[lang].finditer(text):
            key = m.group(0)
            if key not in seen:
                seen.add(key)
                out.append(key)
    return out


def svg_lines(fragment: str) -> list[str]:
    """Drawing text as sentences: each SVG's <text> runs in document order, a run joined to the next while it does
    not end a sentence (a drawing wraps one sentence over several <text> lines)."""
    out = []
    for svg in re.findall(r"<svg\b.*?</svg>", fragment, flags=re.S | re.I):
        runs = [re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", t))).strip()
                for t in re.findall(r"<text\b[^>]*>.*?</text>", svg, flags=re.S | re.I)]
        cur = ""
        for r in (x for x in runs if x):
            cur = f"{cur} {r}".strip()
            if not re.search(r"[,;:(\[–-]$", cur):
                out.append(cur)
                cur = ""
        if cur:
            out.append(cur)
    return out


def locked_lines(chunks: list[str], lang: str, line_re: str | None = None) -> list[str]:
    """Locked decisions as the sheets print them: a <strong>... LOCKED: accepted ...</strong> heading, or, with
    line_re, every text line that cites an owner ruling and is not itself an open item, drawing text included."""
    seen, out = set(), []
    for chunk in chunks:
        found = [re.sub(r"\s+", " ", htmllib.unescape(m.group(1))).strip() for m in LOCKED_RE.finditer(chunk)]
        if line_re:
            lines = visible_text(chunk, keep_svg=False).split("\n") + svg_lines(chunk)
            found += [l for l in lines if re.search(line_re, l) and not OPEN_RE[lang].search(l)]
        for t in found:
            if t not in seen:
                seen.add(t)
                out.append(t)
    return out


# ---------------------------------------------------------------- writing packets

def esc(s: str) -> str:
    return htmllib.escape(s, quote=True)


def tr(item: dict, field: str, lang: str) -> str:
    return item.get(field + lang.capitalize()) or item.get(field + "En") or ""


def fname(key: str, lang: str, ext: str = "html") -> str:
    return f"{key.lower()}-{lang}.{ext}"


class PlanSet:
    def __init__(self, manifest_path: pathlib.Path):
        self.path = manifest_path.resolve()
        self.m = json.loads(self.path.read_text(encoding="utf-8"))
        self.out = ROOT / self.m["outDir"]
        self.langs = self.m["langs"]
        self.code_re = self.m.get("sheetCodeRegex")
        self.full = {}  # (source, lang) -> (prefix, sheets dict, ordered ids, suffix)
        for src, spec in self.m["sources"].items():
            for lang in self.langs:
                text = (ROOT / spec[lang]).read_text(encoding="utf-8")
                prefix, sheets, between, suffix = split_sheets(text, spec.get("sheetCodeRegex", self.code_re))
                junk = [b for b in between if re.sub(r"<!--.*?-->", "", b, flags=re.S).strip()]
                if junk:
                    raise ValueError(f"{spec[lang]}: content between sheets would be lost: {junk[0][:80]!r}")
                self.full[(src, lang)] = (prefix, dict(sheets), [s for s, _ in sheets], suffix)

    # Which packet holds a source's summary sheets (open items and locked decisions).
    # "summarySheets": ["open-items"] names sheets of the same source; "ds:DS-04" names a sheet of source ds.
    def summary(self, src: str):
        spec = self.m["sources"][src]
        names = spec.get("summarySheets") or ([spec["summarySheet"]] if spec.get("summarySheet") else [])
        if not names:
            return None
        refs = [tuple(n.split(":", 1)) if ":" in n else (src, n) for n in names]
        holders = {p["key"] for s_src, sid in refs for p in self.packets_of(s_src) if sid in p["sheets"]}
        if len(holders) != 1:
            raise ValueError(f"summary sheets {names} must sit in exactly one packet, found {sorted(holders)}")
        key = holders.pop()
        return next(p for p in self.m["packets"] if p["key"] == key), refs

    def packets_of(self, src: str):
        return [p for p in self.m["packets"] if p["source"] == src]

    def chain(self, src: str):
        """The order "open next" follows: per source (default) or across all packets ("chain": "all")."""
        return self.m["packets"] if self.m.get("chain") == "all" else self.packets_of(src)

    def nav(self, lang: str, p: dict | None) -> str:
        w = WORDS[lang]
        other = next((l for l in self.langs if l != lang), None)
        links = [f'<a href="index-{lang}.html">{w["index"]}</a>']
        if p is not None:
            seq = self.m["packets"]
            i = seq.index(p)
            if i > 0:
                links.append(f'<a href="{fname(seq[i - 1]["key"], lang)}">{w["prev"]}: {esc(seq[i - 1]["key"])}</a>')
            if i + 1 < len(seq):
                links.append(f'<a href="{fname(seq[i + 1]["key"], lang)}">{w["next_nav"]}: {esc(seq[i + 1]["key"])}</a>')
            links.append(f'<a href="{fname(p["key"], lang, "pdf")}">{w["pdf"]}</a>')
            if other:
                links.append(f'<a href="{fname(p["key"], other)}">{WORDS[lang]["other_lang"]}</a>')
        else:
            links.append(f'<a href="index-{lang}.pdf">{w["pdf"]}</a>')
            if other:
                links.append(f'<a href="index-{other}.html">{WORDS[lang]["other_lang"]}</a>')
        return '<nav class="pk-nav" aria-label="' + esc(w["packets"]) + '">' + " · ".join(links) + "</nav>"

    def cover(self, lang: str, p: dict) -> str:
        w = WORDS[lang]
        src = p["source"]
        _, sheets, _, _ = self.full[(src, lang)]
        chunks = [sheets[s] for s in p["sheets"]]
        set_title, src_title = tr(self.m, "title", lang), tr(self.m["sources"][src], "title", lang)
        h = ['<div class="pk-cover" data-packet-cover="' + esc(p["key"]) + '">']
        h.append(f'<div class="pk-kicker"><span>{esc(w["unit"])}</span><span>{esc(set_title)} · {esc(src_title)}</span></div>')
        h.append(f'<h1>{esc(w["packet"])} {esc(p["key"])} · {esc(tr(p, "title", lang))}</h1>')
        h.append(f'<p class="pk-lead"><strong>{esc(w["for"])}:</strong> {esc(tr(p, "note", lang))}</p>')
        h.append(f'<h2>{esc(w["sheets"])}</h2><ol>')
        for sid, chunk in zip(p["sheets"], chunks):
            h.append(f'<li>{esc(sheet_title(chunk, sid))} <span class="pk-id">· {esc(sid)}</span></li>')
        h.append("</ol>")
        summ = self.summary(src)
        here = summ is not None and summ[0] is p
        if not (here and self.m.get("coverListsSummaryPacket", True) is False):
            locked = locked_lines(chunks, lang, self.m.get("lockedLineRegex"))
            h.append(f'<h2>{esc(w["locked"])}</h2>')
            h.append("<ul>" + "".join(f'<li class="pk-item pk-locked">{esc(t)}</li>' for t in locked) + "</ul>" if locked else f'<p>{esc(w["none"])}</p>')
            opens = open_lines(chunks, lang)
            h.append(f'<h2>{esc(w["open"])}</h2>')
            h.append("<ul>" + "".join(f'<li class="pk-item">{esc(t)}</li>' for t in opens) + "</ul>" if opens else f'<p>{esc(w["none"])}</p>')
        if summ:
            sp, refs = summ
            titles = [sheet_title(self.full[(s_src, lang)][1][sid], sid) for s_src, sid in refs]
            sheets_txt = (w["sheet_one"].format(a=titles[0]) if len(titles) == 1
                          else w["sheet_many"].format(a=", ".join(f"“{t}”" for t in titles[:-1]), b=titles[-1]))
            h.append(f'<p>{esc(w["summary_here" if here else "summary"].format(key=sp["key"], sheets=sheets_txt))}</p>')
        h.append(f'<h2>{esc(w["next"])}</h2>')
        seq = self.chain(src)
        i = seq.index(p)
        if i + 1 < len(seq):
            n = seq[i + 1]
            h.append(f'<p>{esc(w["open_next"].format(key=n["key"], title=tr(n, "title", lang)))}</p>')
        else:
            h.append(f'<p>{esc(w["last"].format(source=set_title if self.m.get("chain") == "all" else src_title))}</p>')
        h.append(f'<div class="pk-foot"><span>{esc(w["cover_foot"])}</span><span>{esc(p["key"])}</span></div></div>')
        return "".join(h)

    def vendor_rel(self) -> str:
        return os.path.relpath(ROOT / "plans" / "vendor", self.out).replace("\\", "/")

    @staticmethod
    def strip_vendor_tags(fragment: str) -> str:
        fragment = re.sub(r'<link\b[^>]*u4-(?:live-ai-widget|pin-dragger)\.css[^>]*>\s*', "", fragment, flags=re.I)
        fragment = re.sub(r'<script\b[^>]*u4-(?:live-ai-widget|pin-dragger)\.js[^>]*>\s*</script>\s*', "", fragment, flags=re.I)
        return fragment

    def head(self, prefix: str, title: str, nav_re: str | None) -> str:
        prefix = self.strip_vendor_tags(prefix)
        prefix = re.sub(r"<title>.*?</title>", "<title>" + esc(title) + "</title>", prefix, count=1, flags=re.S)
        if nav_re:
            prefix = re.sub(nav_re, "", prefix, flags=re.S)
        vrel = self.vendor_rel()
        vendor_links = (
            f'<link rel="stylesheet" href="{vrel}/u4-live-ai-widget.css">'
            f'<link rel="stylesheet" href="{vrel}/u4-pin-dragger.css">'
        )
        style = '<style id="pk-style">' + PACKET_CSS + "</style>" + vendor_links
        if "</head>" in prefix:
            return prefix.replace("</head>", style + "</head>", 1)
        idx = prefix.rfind("</style>")
        if idx < 0:
            raise ValueError("no </head> or </style> to anchor the packet style")
        idx += len("</style>")
        return prefix[:idx] + style + prefix[idx:]

    def tail(self, suffix: str) -> str:
        suffix = self.strip_vendor_tags(suffix)
        vrel = self.vendor_rel()
        vendor_scripts = (
            f'<script src="{vrel}/u4-live-ai-widget.js"></script>'
            f'<script src="{vrel}/u4-pin-dragger.js"></script>'
        )
        if "</body>" in suffix:
            return suffix.replace("</body>", vendor_scripts + "</body>", 1)
        if "</html>" in suffix:
            return suffix.replace("</html>", vendor_scripts + "</html>", 1)
        return suffix + vendor_scripts

    def has_cover(self, lang: str, p: dict | None = None) -> bool:
        cfg = (p or {}).get("coverPage", self.m.get("coverPage", True))
        return bool(cfg.get(lang, True)) if isinstance(cfg, dict) else bool(cfg)

    def packet_html(self, lang: str, p: dict) -> str:
        prefix, sheets, _, suffix = self.full[(p["source"], lang)]
        title = f'{tr(p, "title", lang)} · {tr(self.m, "title", lang)}' if not self.has_cover(lang, p) else f'{WORDS[lang]["packet"]} {p["key"]} · {tr(p, "title", lang)} · {tr(self.m, "title", lang)}'
        nav_re = self.m["sources"][p["source"]].get("navRegex", self.m.get("navRegex"))
        head = self.head(prefix, title, nav_re)
        cover_html = self.cover(lang, p) if self.has_cover(lang, p) else ""
        body = self.nav(lang, p) + cover_html + "".join(sheets[s] for s in p["sheets"])
        return head + body + self.tail(suffix)

    def index_html(self, lang: str) -> str:
        w = WORDS[lang]
        first_src = next(iter(self.m["sources"]))
        prefix, _, _, suffix = self.full[(first_src, lang)]
        set_title = tr(self.m, "title", lang)
        nav_re = self.m["sources"][first_src].get("navRegex", self.m.get("navRegex"))
        head = self.head(prefix, w["index_title"].format(set=set_title), nav_re)
        h = [self.nav(lang, None), '<div class="pk-cover pk-index" data-packet-index="1">']
        h.append(f'<div class="pk-kicker"><span>{esc(w["unit"])}</span><span>{esc(set_title)}</span></div>')
        h.append(f'<h1>{esc(w["index_title"].format(set=set_title))}</h1>')
        lead_key = "index_lead" if self.has_cover(lang) else "index_lead_nocover"
        h.append(f'<p class="pk-lead">{esc(tr(self.m, "note", lang))}</p><p>{esc(w[lead_key])}</p>')
        total = 0
        for src, spec in self.m["sources"].items():
            h.append(f'<h2>{esc(tr(spec, "title", lang))}</h2>')
            h.append(f'<table><thead><tr><th>{w["col_packet"]}</th><th>{w["col_for"]}</th><th>{w["col_sheets"]}</th><th>{w["col_pages"]}</th></tr></thead><tbody>')
            for p in self.packets_of(src):
                pages = p.get("pages", {}).get(lang)
                total += pages or 0
                h.append(f'<tr><th><a href="{fname(p["key"], lang)}">{esc(p["key"])}</a> · {esc(tr(p, "title", lang))}</th>'
                         f'<td>{esc(tr(p, "note", lang))}</td><td>{len(p["sheets"])}</td><td>{pages if pages is not None else "–"}</td></tr>')
            h.append("</tbody></table>")
            full_pdf = spec.get("pdf" + lang.capitalize()) or re.sub(r"\.html$", ".pdf", spec[lang])
            rel = pathlib.Path(full_pdf).name
            fp = spec.get("pages", {}).get(lang)
            h.append(f'<p>{esc(w["full_set"])}: {esc(rel)}' + (f' ({fp} {esc(w["col_pages"].lower())})' if fp else "") + "</p>")
        notes = [tr(d, "note", lang) for d in self.m.get("dropped", []) if tr(d, "note", lang)]
        if notes:
            h.append(f'<h2>{esc(w["dropped"])}</h2><ul>' + "".join(f"<li>{esc(n)}</li>" for n in notes) + "</ul>")
        tot_key = "total" if self.has_cover(lang) else "total_nocover"
        h.append(f'<p>{esc(w[tot_key].format(n=total))}</p>')
        h.append(f'<div class="pk-foot"><span>{esc(w["index_foot"])}</span><span>{esc(set_title)}</span></div></div>')
        return head + "".join(h) + self.tail(suffix)

    def write_html(self, with_index: bool = True) -> list[pathlib.Path]:
        self.out.mkdir(parents=True, exist_ok=True)
        written = []
        for lang in self.langs:
            for p in self.m["packets"]:
                f = self.out / fname(p["key"], lang)
                f.write_text(self.packet_html(lang, p), encoding="utf-8")
                written.append(f)
            if with_index:
                f = self.out / f"index-{lang}.html"
                f.write_text(self.index_html(lang), encoding="utf-8")
                written.append(f)
        return written

    def save_manifest(self) -> None:
        self.path.write_text(json.dumps(self.m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- PDFs

def page_count(pdf: pathlib.Path) -> int:
    """Count page objects in a Chrome-written PDF (page dictionaries are stored uncompressed)."""
    return len(re.findall(rb"/Type\s*/Page(?![s\w])", pdf.read_bytes()))


def print_pdf(html: pathlib.Path, pdf: pathlib.Path, chrome: str = CHROME) -> int:
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", str(html)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    return page_count(pdf)


def build_pdfs(ps: PlanSet, chrome: str) -> None:
    for lang in ps.langs:
        for p in ps.m["packets"]:
            n = print_pdf(ps.out / fname(p["key"], lang), ps.out / fname(p["key"], lang, "pdf"), chrome)
            p.setdefault("pages", {})[lang] = n
            print(f"{fname(p['key'], lang, 'pdf')}: {n} pages")
    for src, spec in ps.m["sources"].items():
        for lang in ps.langs:
            full_pdf = ROOT / (spec.get("pdf" + lang.capitalize()) or re.sub(r"\.html$", ".pdf", spec[lang]))
            if full_pdf.is_file():
                spec.setdefault("pages", {})[lang] = page_count(full_pdf)
    ps.save_manifest()
    ps.write_html()  # the index now carries the page counts
    for lang in ps.langs:
        n = print_pdf(ps.out / f"index-{lang}.html", ps.out / f"index-{lang}.pdf", chrome)
        ps.m.setdefault("indexPages", {})[lang] = n
        print(f"index-{lang}.pdf: {n} pages")
    ps.save_manifest()


# ---------------------------------------------------------------- checks

def pdf_texts(pdf: pathlib.Path) -> list[str]:
    out = subprocess.run(["osascript", "-l", "JavaScript", str(PDF_PAGES_JS), "text", str(pdf)],
                         check=True, capture_output=True, text=True, timeout=240).stdout
    return [re.sub(r"\s+", " ", t).strip() for t in json.loads(out)]


def check(ps: PlanSet, chrome: str, compare_pdf: bool = True) -> list[str]:
    problems: list[str] = []
    dropped = {d["sheet"]: d for d in ps.m.get("dropped", []) if "sheet" in d}
    # 1. tally
    print("Sheet tally (sheet id -> packet):")
    for src in ps.m["sources"]:
        ids = ps.full[(src, ps.langs[0])][2]
        for lang in ps.langs[1:]:
            if ps.full[(src, lang)][2] != ids:
                problems.append(f"{src}: sheet ids differ between {ps.langs[0]} and {lang}")
        holders = collections.defaultdict(list)
        for p in ps.packets_of(src):
            for s in p["sheets"]:
                holders[s].append(p["key"])
        for s in ids:
            where = holders.get(s, [])
            ds = dropped.get(f"{src}:{s}") or dropped.get(s)
            label = ", ".join(where) if where else ("dropped" if ds else "MISSING")
            print(f"  {src:10} {s:24} {label}")
            if len(where) > 1:
                problems.append(f"{src}:{s} is in {len(where)} packets: {where}")
            if not where and not ds:
                problems.append(f"{src}:{s} is in no packet and not listed as dropped")
            if where and ds:
                problems.append(f"{src}:{s} is both in a packet and dropped")
        for s in holders:
            if s not in ids:
                problems.append(f"{src}: packet names sheet {s!r}, which is not in the full set")
    # 2. page counts, 3. byte-for-byte sheets
    for lang in ps.langs:
        for p in ps.m["packets"]:
            f = ps.out / fname(p["key"], lang)
            if not f.is_file():
                problems.append(f"missing {f.relative_to(ROOT)}")
                continue
            _, got, _, _ = split_sheets(f.read_text(encoding="utf-8"), ps.m["sources"][p["source"]].get("sheetCodeRegex", ps.code_re))
            want = ps.full[(p["source"], lang)][1]
            if [s for s, _ in got] != p["sheets"]:
                problems.append(f"{f.name}: sheets {[s for s, _ in got]} != manifest {p['sheets']}")
            for s, chunk in got:
                if want.get(s) != chunk:
                    problems.append(f"{f.name}: sheet {s} differs from the full set")
            pdf = ps.out / fname(p["key"], lang, "pdf")
            if pdf.is_file():
                n = page_count(pdf)
                if n > MAX_PAGES:
                    problems.append(f"{pdf.name}: {n} pages, more than {MAX_PAGES}")
                if p.get("pages", {}).get(lang) != n:
                    problems.append(f"{pdf.name}: {n} pages on disk, manifest says {p.get('pages', {}).get(lang)}")
            else:
                problems.append(f"missing {pdf.relative_to(ROOT)}")
        idx = ps.out / f"index-{lang}.pdf"
        if not idx.is_file() or page_count(idx) != 1:
            problems.append(f"index-{lang}.pdf missing or not one page")
    # 4. word-for-word: each packet page after the cover is one page of a fresh full-set print
    if compare_pdf and sys.platform == "darwin" and shutil.which("osascript"):
        print("Word comparison (packet pages after the cover against a fresh print of the full set):")
        with tempfile.TemporaryDirectory() as tmp:
            for src, spec in ps.m["sources"].items():
                for lang in ps.langs:
                    fresh = pathlib.Path(tmp) / f"{src}-{lang}.pdf"
                    print_pdf(ROOT / spec[lang], fresh, chrome)
                    full = pdf_texts(fresh)
                    # Compare each page's letters, ignoring spacing and reading order: the PDF text reader can split
                    # a word ("m uro") or place the running header at a different point in one print than in another.
                    squash = lambda t: "".join(sorted(re.sub(r"\s", "", t)))
                    pool = collections.Counter(squash(t) for t in full)
                    used = 0
                    for p in ps.packets_of(src):
                        pages = pdf_texts(ps.out / fname(p["key"], lang, "pdf"))
                        if ps.has_cover(lang, p):
                            if not pages or re.sub(r"\s", "", WORDS[lang]["cover_foot"]).lower() not in re.sub(r"\s", "", pages[0]).lower():
                                problems.append(f"{p['key']}-{lang}: page 1 is not the packet cover")
                            body_pages = list(enumerate(pages[1:], start=2))
                        else:
                            body_pages = list(enumerate(pages, start=1))
                        for i, t in body_pages:
                            if pool[squash(t)] > 0:
                                pool[squash(t)] -= 1
                                used += 1
                            else:
                                problems.append(f"{fname(p['key'], lang, 'pdf')} page {i}: words match no unused page of the full set: {t[:90]!r}")
                    left = [t for t, n in pool.items() for _ in range(n)]
                    print(f"  {src}-{lang}: full set {len(full)} pages; {used} matched word for word; {len(left)} not in any packet")
                    for t in left:
                        print(f"      not in a packet: {t[:100]!r}")
                    if left and not ps.m.get("dropped"):
                        problems.append(f"{src}-{lang}: {len(left)} full-set pages are in no packet")
    elif compare_pdf:
        print("Word comparison skipped: needs macOS (osascript and PDFKit).")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("manifest")
    ap.add_argument("--no-pdf", action="store_true", help="write the HTML only")
    ap.add_argument("--check", action="store_true", help="check only; write nothing")
    ap.add_argument("--no-compare", action="store_true", help="skip the PDF word comparison")
    ap.add_argument("--chrome", default=CHROME)
    a = ap.parse_args(argv)
    ps = PlanSet(pathlib.Path(a.manifest))
    if not a.check:
        for f in ps.write_html():
            print("wrote", f.relative_to(ROOT))
        if a.no_pdf:
            return 0
        build_pdfs(ps, a.chrome)
    problems = check(ps, a.chrome, compare_pdf=not a.no_compare)
    for p in problems:
        print("PROBLEM:", p)
    print("ok" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
