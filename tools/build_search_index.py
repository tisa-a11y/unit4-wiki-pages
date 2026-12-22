#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build deterministic, crew-clean static search index (content/data/search-index.json)
for the Unit 4 Crew Wiki and voice-helper offline fallback.
100% Python 3.9+ stdlib compatible (AST JoinedStr == 0, zero PEP 604 unions, raw regexes).
"""
from html.parser import HTMLParser
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(ROOT, "content")

# Mirrors KITCHEN_HOSTED_LINKS in src/template.html so link resolution matches docsBlock 1:1.
KITCHEN_HOSTED_LINKS = {
    "1MtSmNvzrQnAP5mfQuA3w_1wGYD2sUMAJ": "./wiki-docs/2026-11-02_U4_Kitchen_Master-Plan_R2_EN.html",
    "17quaLGnDuRcQyO1bmY8wzYKcyIleNA-L": "./wiki-docs/2026-11-02_U4_Kitchen_Master-Plan_R2_ES.html",
    "2026-11-19_Attic-Opening-Plan-Interactive": "./wiki-docs/attic-opening-plan.html",
    "2026-11-19_U4_HVAC_Attic-Opening-Plan_EN-ES": "./wiki-docs/attic-opening-plan.html",
    "2026-11-19_Attic-Enclosure-and-Requirements": "#attic-access",
    "2026-11-20_Kitchen-Vent-Hood-Wall-Interactive_EN": "./plans/kitchen-west-ks4/index.html?lang=en",
    "2026-11-20_Kitchen-Vent-Hood-Wall-Interactive_ES": "./plans/kitchen-west-ks4/index.html?lang=es",
    "2026-11-20_Kitchen-Floor-Plan-Interactive_EN": "./plans/kitchen-floor-plan/index.html?lang=en",
    "2026-11-20_Kitchen-Floor-Plan-Interactive_ES": "./plans/kitchen-floor-plan/index.html?lang=es",
    "2026-11-20_Attic-Hatch-Interactive_EN": "./plans/attic-hatch/index.html?lang=en",
    "2026-11-20_Attic-Hatch-Interactive_ES": "./plans/attic-hatch/index.html?lang=es",
    "2026-11-20_HVAC-Layout-Interactive_EN": "./plans/hvac-layout/index.html?lang=en",
    "2026-11-20_HVAC-Layout-Interactive_ES": "./plans/hvac-layout/index.html?lang=es",
    "2026-11-20_Murphy-Door-Interactive_EN": "./plans/murphy-door/index.html?lang=en",
    "2026-11-20_Murphy-Door-Interactive_ES": "./plans/murphy-door/index.html?lang=es",
    "2026-11-20_Kitchen-Electrical-Interactive_EN": "./plans/kitchen-electrical/index.html?lang=en",
    "2026-11-20_Kitchen-Electrical-Interactive_ES": "./plans/kitchen-electrical/index.html?lang=es",
    "2026-11-24_Bathroom-Measurements-Interactive_EN": "./plans/bathroom-measurements/index.html?wall=room&view=flat&lang=en",
    "2026-11-24_Bathroom-Measurements-Interactive_ES": "./plans/bathroom-measurements/index.html?wall=room&view=flat&lang=es",
    "2026-11-24_Bathroom-Measurements-Interactive_RU": "./plans/bathroom-measurements/index.html?wall=room&view=flat&lang=ru",
    "2026-11-23_U4_Module1_Kitchen-Electrical_R5_HTML_EN": "./wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_EN.html",
    "2026-11-23_U4_Module1_Kitchen-Electrical_R5_HTML_ES": "./wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_ES.html",
    "2026-11-20_Kitchen-Vent-Hood-Wall-Interactive_RU": "./plans/kitchen-west-ks4/index.html?lang=ru",
    "2026-11-20_Kitchen-Floor-Plan-Interactive_RU": "./plans/kitchen-floor-plan/index.html?lang=ru",
    "2026-11-20_Attic-Hatch-Interactive_RU": "./plans/attic-hatch/index.html?lang=ru",
    "2026-11-20_HVAC-Layout-Interactive_RU": "./plans/hvac-layout/index.html?lang=ru",
    "2026-11-20_Murphy-Door-Interactive_RU": "./plans/murphy-door/index.html?lang=ru",
    "2026-11-20_Kitchen-Electrical-Interactive_RU": "./plans/kitchen-electrical/index.html?lang=ru",
    "2026-11-23_U4_Module1_Kitchen-Electrical_R5_HTML_RU": "./wiki-docs/2026-11-23_U4_Module1_Kitchen-Electrical_R5_RU.html",
    "2026-11-23_U4_Module2_Whole-Unit-Segments_R5_HTML_EN": "./wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_EN.html",
    "2026-11-23_U4_Module2_Whole-Unit-Segments_R5_HTML_ES": "./wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_ES.html",
    "2026-11-24_Bathroom-Tile-Interactive_EN": "./plans/bathroom-tile/index.html?lang=en",
    "2026-11-24_Bathroom-Tile-Interactive_ES": "./plans/bathroom-tile/index.html?lang=es",
    "2026-11-24_Bathroom-Tile-Interactive_RU": "./plans/bathroom-tile/index.html?lang=ru",
    "2026-11-30_Bathroom-Wainscot-Interactive_EN": "./plans/bathroom-wainscot/index.html?lang=en",
    "2026-11-30_Bathroom-Wainscot-Interactive_ES": "./plans/bathroom-wainscot/index.html?lang=es",
    "2026-11-30_Bathroom-Wainscot-Interactive_RU": "./plans/bathroom-wainscot/index.html?lang=ru",
    "2026-11-30_Bathroom-Electrical-Interactive_EN": "./plans/bathroom-electrical/index.html?lang=en",
    "2026-11-30_Bathroom-Electrical-Interactive_ES": "./plans/bathroom-electrical/index.html?lang=es",
    "2026-11-30_Bathroom-Electrical-Interactive_RU": "./plans/bathroom-electrical/index.html?lang=ru",
    "2026-11-29_Whole-Unit-Electrical-Interactive_EN": "./plans/whole-unit-electrical/index.html?lang=en",
    "2026-11-29_Whole-Unit-Electrical-Interactive_ES": "./plans/whole-unit-electrical/index.html?lang=es",
    "2026-11-29_Whole-Unit-Electrical-Interactive_RU": "./plans/whole-unit-electrical/index.html?lang=ru",
    "2026-11-23_U4_Module2_Whole-Unit-Segments_R5_HTML_RU": "./wiki-docs/2026-11-23_U4_Module2_Whole-Unit-Segments_R5_RU.html",
}

REDIRECT_OR_HELD_RE = re.compile(
    r"(?:^|/)(?:_superseded|trim-sheets)(?:/|$)"
    r"|plans/attic-hvac/index\.html$"
    r"|plans/bathroom-measurements/index\.html$",
    re.IGNORECASE,
)

FORBIDDEN_ASSERT_RE = re.compile(
    r"(\$\s*\d|\bD04\b|1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC|todoist\.com|\b6[A-Za-z0-9]{15}\b|mail\.google\.com)",
    re.IGNORECASE,
)


def _read_utf8(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


def scrub_crew_text(text):
    s = str(text or "")
    s = re.sub(r"https?://(?:app\.)?todoist\.com/[^\s)`>\]\"']*", "", s, flags=re.IGNORECASE)
    s = re.sub(r"https?://mail\.google\.com[^\s)`>\]\"']*", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\b6[A-Za-z0-9]{15}\b", "", s)
    s = s.replace("1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC", "")
    s = re.sub(r"\$\s*\d[\d,.]*", "", s)
    s = s.replace("$", "")
    s = re.sub(r"\bsubpanel[_-]d04\b", "Dining Subpanel", s, flags=re.IGNORECASE)
    s = re.sub(r"\bd04[_-]subpanel\b", "Dining Subpanel", s, flags=re.IGNORECASE)
    s = re.sub(r"\bD04\b", "Dining Subpanel", s)
    s = re.sub(r"\b(?:payroll|leases?|bids?|USD|dollars?|GoGreen|CalCoast)\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def strip_md(md_text):
    s = str(md_text or "")
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"[`*_>#~|]+", " ", s)
    return scrub_crew_text(s)


class _VisibleHTMLTextExtractor(HTMLParser):
    _SKIP_TAGS = {"script", "style", "noscript", "template"}
    _HEAD_TAGS = {"h1", "h2", "h3", "h4", "title", "summary"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._in_head = False
        self._in_svg_text = False
        self.headings = []
        self.svg_labels = []
        self.body_chunks = []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in self._SKIP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth > 0:
            return
        attr_map = dict((k.lower(), v or "") for k, v in attrs)
        if "sr-only" in attr_map.get("class", "") or "hidden" in attr_map:
            return
        if t == "svg":
            aria = scrub_crew_text(attr_map.get("aria-label", ""))
            if aria:
                self.svg_labels.append(aria)
        elif t in ("text", "tspan"):
            self._in_svg_text = True
        elif t in self._HEAD_TAGS:
            self._in_head = True

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self._SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1
            return
        if t in ("text", "tspan"):
            self._in_svg_text = False
        elif t in self._HEAD_TAGS:
            self._in_head = False

    def handle_data(self, data):
        if self._skip_depth > 0:
            return
        cleaned = scrub_crew_text(data)
        if not cleaned:
            return
        if self._in_head:
            self.headings.append(cleaned)
        elif self._in_svg_text:
            if len(cleaned) >= 2 and (not self.svg_labels or self.svg_labels[-1] != cleaned):
                self.svg_labels.append(cleaned)
        else:
            self.body_chunks.append(cleaned)


def _extract_html_digest(rel_path, cache):
    norm = str(rel_path or "").strip().lstrip("./").split("?")[0].split("#")[0]
    if not norm or REDIRECT_OR_HELD_RE.search(norm):
        return "", ""
    if norm in cache:
        return cache[norm]
    full = os.path.join(ROOT, norm)
    if not os.path.isfile(full) or not norm.lower().endswith(".html"):
        cache[norm] = ("", "")
        return cache[norm]
    try:
        raw = _read_utf8(full)
    except OSError:
        cache[norm] = ("", "")
        return cache[norm]
    parser = _VisibleHTMLTextExtractor()
    try:
        parser.feed(raw)
    except Exception:
        pass
    seen_h = []
    for h in parser.headings:
        if h not in seen_h:
            seen_h.append(h)
        if len(seen_h) >= 24:
            break
    seen_svg = []
    for sv in parser.svg_labels:
        if sv not in seen_svg and not re.match(r"^[\d\s./\"'×x+-]+$", sv):
            seen_svg.append(sv)
        if len(seen_svg) >= 40:
            break
    kw = scrub_crew_text(" ".join(seen_h + seen_svg))[:750]
    snippet_body = scrub_crew_text(" ".join(seen_h[:8] + parser.body_chunks[:36]))[:750]
    cache[norm] = (kw, snippet_body)
    return cache[norm]


def _flatten_lang_strings(val, lang_key="en"):
    if val is None:
        return ""
    if isinstance(val, str):
        return scrub_crew_text(val)
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, dict):
        if lang_key in val and isinstance(val[lang_key], (str, list, dict)):
            return _flatten_lang_strings(val[lang_key], lang_key)
        if "en" in val and isinstance(val["en"], (str, list, dict)):
            return _flatten_lang_strings(val["en"], lang_key)
        parts = []
        for k, v in val.items():
            if k in ("id", "slug", "todoist_id", "todoistId", "drive_id", "url", "href"):
                continue
            sub_s = _flatten_lang_strings(v, lang_key)
            if sub_s:
                parts.append(sub_s)
        return scrub_crew_text(" · ".join(parts))
    if isinstance(val, list):
        parts = []
        for x in val[:10]:
            sub_s = _flatten_lang_strings(x, lang_key)
            if sub_s:
                parts.append(sub_s)
        return scrub_crew_text(" · ".join(parts))
    return ""


def _extract_interactive_plan_digest(plan_slug, cache):
    key = "plan:" + plan_slug
    if key in cache:
        return cache[key]
    plan_dir = os.path.join(ROOT, "plans", plan_slug)
    if not os.path.isdir(plan_dir) or REDIRECT_OR_HELD_RE.search("plans/" + plan_slug):
        cache[key] = ("", "", "", "")
        return cache[key]
    kw_, body_ = _extract_html_digest("plans/" + plan_slug + "/index.html", cache)
    kw_tokens = [kw_]
    body_by_lang = {"en": [], "es": [], "ru": []}
    data_map = {
        "kitchen-electrical": "kitchen-electrical-plan-data.json",
        "kitchen-west-ks4": "kitchen-west-ks4-plan-data.json",
        "kitchen-floor-plan": "kitchen-cabinet-schedule.json",
        "kitchen-hood-exhaust": "kitchen-hood-exhaust-plan-data.json",
        "bathroom-electrical": "bathroom-plan-data.json",
        "bathroom-tile": "bathroom-plan-data.json",
        "bathroom-wainscot": "bathroom-plan-data.json",
        "dining-subpanel": "whole-unit-electrical-master-data.json",
        "whole-unit-electrical": "whole-unit-electrical-master-data.json",
        "attic-hatch": "attic-hatch-plan-data.json",
        "hvac-layout": "hvac-layout-plan-data.json",
        "murphy-door": "murphy-door-plan-data.json",
    }
    seed_name = data_map.get(plan_slug, "")
    seed_file = os.path.join(CONTENT_DIR, "data", seed_name) if seed_name else ""
    if seed_file and os.path.isfile(seed_file):
        try:
            seed_obj = json.loads(_read_utf8(seed_file))
            for fld in ("title", "plan_title", "summary", "active_holds", "cold_start_playbook"):
                if fld in seed_obj:
                    for lk in ("en", "es", "ru"):
                        clean_s = _flatten_lang_strings(seed_obj[fld], lk)
                        if clean_s:
                            body_by_lang[lk].append(clean_s)
                            kw_tokens.append(clean_s)
        except Exception:
            pass
    merged_kw = scrub_crew_text(" ".join(kw_tokens))[:900]
    b_en = scrub_crew_text(" · ".join(body_by_lang["en"]) or body_)[:750]
    b_es = scrub_crew_text(" · ".join(body_by_lang["es"]) or b_en)[:750]
    b_ru = scrub_crew_text(" · ".join(body_by_lang["ru"]) or b_en)[:750]
    cache[key] = (merged_kw, b_en, b_es, b_ru)
    return cache[key]


def _hosted_plan_path(d):
    if not d:
        return ""
    did = d.get("id", "")
    if did in KITCHEN_HOSTED_LINKS:
        return KITCHEN_HOSTED_LINKS[did]
    p = d.get("path", "")
    if isinstance(p, str) and p.startswith("./plans/"):
        return p
    return ""


def _is_interactive_doc(d):
    hp = _hosted_plan_path(d)
    return bool(hp and hp.startswith("./plans/"))


def _plan_slug_from_raw(raw_val):
    s = str(raw_val or "").strip()
    m = re.search(r"\./plans/([a-z0-9-]+)(?:/|$|\?)", s, re.IGNORECASE)
    if not m:
        m = re.match(r"^plan:([a-z0-9-]+)(?:\?|$)", s, re.IGNORECASE)
    if not m:
        return ""
    pid = m.group(1).lower()
    if pid == "attic-hvac":
        return "hvac-layout"
    if pid == "bathroom-measurements":
        return "bathroom-wainscot"
    return pid


def _is_pdf(d, pdf_blobs):
    title = str(d.get("title") or "")
    did = str(d.get("id") or "")
    return bool(re.search(r"\.pdf$", title, re.IGNORECASE) or (did in pdf_blobs))


def _resolve_doc_href(d, pdf_blobs):
    hosted = _hosted_plan_path(d)
    did = str(d.get("id") or "")
    if hosted and hosted.startswith("./wiki-docs/"):
        return "#doc:" + did, True
    raw_h = hosted or (("#doc:" + did) if _is_pdf(d, pdf_blobs) else ("https://drive.google.com/file/d/" + did + "/view"))
    if raw_h.startswith("./plans/"):
        slug = _plan_slug_from_raw(raw_h)
        if slug:
            q_idx = raw_h.find("?")
            keep_params = []
            if q_idx >= 0:
                q_str = raw_h[q_idx + 1 :].split("#")[0]
                for kv in q_str.split("&"):
                    if "=" in kv:
                        k, v = kv.split("=", 1)
                        if k in ("step", "wall", "view", "zoom") and v:
                            keep_params.append(k + "=" + v)
            return "#plan:" + slug + (("?" + "&".join(keep_params)) if keep_params else ""), True
    is_loc = bool(
        raw_h.startswith("#")
        or raw_h.startswith("./plans/")
        or raw_h.startswith("./wiki-docs/")
        or raw_h.startswith("./wiki-pdfs/")
        or raw_h.startswith("./documents/")
    )
    return raw_h, is_loc


def _plan_group_kind(group_en, d):
    gk = str(group_en or "").lower()
    if "interactive" in gk:
        return "interactive"
    if "guided" in gk:
        return "guided"
    if "builder" in gk:
        return "builder"
    if "reference" in gk:
        return "reference"
    if _is_interactive_doc(d):
        return "interactive"
    return "reference"


def _doc_fallback_title(d, lang_key):
    raw_t = ""
    if lang_key == "ru" and d.get("titleRu"):
        raw_t = d["titleRu"]
    elif lang_key == "es" and d.get("titleEs"):
        raw_t = d["titleEs"]
    else:
        raw_t = d.get("titleEn") or d.get("title") or ""
    s = re.sub(r"\.(pdf|html|md|png|jpe?g|xlsx|docx|csv)$", "", str(raw_t), flags=re.IGNORECASE)
    if not d.get("titleEn") and not d.get("titleEs") and not d.get("titleRu"):
        s = re.sub(r"^\d{4}-\d{2}-\d{2}_?", "", s)
        s = re.sub(r"^U4_", "", s)
        s = s.replace("_", " ").replace("-", " ")
    return scrub_crew_text(s)


def _doc_date(d, doc_dates):
    if d.get("date"):
        return str(d["date"])
    m = re.match(r"^(\d{4}-\d{2}-\d{2})_?", str(d.get("title") or ""))
    if m:
        return m.group(1)
    return str(doc_dates.get(d.get("id", ""), ""))


def build_search_index_payload(snap_stamp=""):
    site = json.loads(_read_utf8(os.path.join(CONTENT_DIR, "site.json")))
    page_keys = site.get("pages", [])
    room_rank = dict((k, idx) for idx, k in enumerate(page_keys))

    pdf_blobs_path = os.path.join(CONTENT_DIR, "data", "pdf-files.json")
    pdf_blobs = json.loads(_read_utf8(pdf_blobs_path)) if os.path.isfile(pdf_blobs_path) else {}
    doc_dates_path = os.path.join(CONTENT_DIR, "data", "document-dates.json")
    doc_dates = json.loads(_read_utf8(doc_dates_path)) if os.path.isfile(doc_dates_path) else {}

    html_cache = {}
    plan_groups = {}
    plan_order = []

    for room_key in page_keys:
        docs_path = os.path.join(CONTENT_DIR, "pages", room_key, "documents.json")
        if not os.path.isfile(docs_path):
            continue
        room_docs = json.loads(_read_utf8(docs_path))
        for d in room_docs:
            if not isinstance(d, dict) or d.get("history"):
                continue
            href, is_local = _resolve_doc_href(d, pdf_blobs)
            if not href or REDIRECT_OR_HELD_RE.search(str(d.get("path") or "") + " " + str(d.get("htmlPath") or "")):
                continue
            kind = _plan_group_kind(d.get("groupEn", ""), d)
            fam_id = str(d.get("familyId") or "")
            fam_role = str(d.get("familyRole") or "")
            part_num = d.get("partNumber")
            has_part_num = fam_role == "part" and isinstance(part_num, int) and not isinstance(part_num, bool)

            # Canonical deduplication key collapses:
            # 1) cross-listed rooms, 2) pairId EN/ES/RU language siblings, 3) identical #plan:<slug> routes.
            if href.startswith("#plan:"):
                collapse_key = "plan-route::" + href
            elif fam_id and fam_role == "full":
                collapse_key = "family-full::" + fam_id
            elif fam_id and has_part_num:
                collapse_key = "family-part::" + fam_id + "::" + str(part_num)
            elif d.get("pairId"):
                collapse_key = "pair::" + kind + "::" + str(d["pairId"])
            else:
                collapse_key = "doc::" + kind + "::" + href

            dl = str(d.get("docLang") or d.get("lang") or "both").lower()
            short_en = scrub_crew_text(d.get("menuTitleEn") or _doc_fallback_title(d, "en"))
            short_es = scrub_crew_text(d.get("menuTitleEs") or _doc_fallback_title(d, "es") or short_en)
            short_ru = scrub_crew_text(d.get("menuTitleRu") or _doc_fallback_title(d, "ru") or short_en)
            full_en = _doc_fallback_title(d, "en")
            full_es = _doc_fallback_title(d, "es")
            full_ru = _doc_fallback_title(d, "ru")
            note_en = scrub_crew_text(d.get("menuNoteEn") or "")
            note_es = scrub_crew_text(d.get("menuNoteEs") or note_en)
            note_ru = scrub_crew_text(d.get("menuNoteRu") or note_en)
            dt = _doc_date(d, doc_dates)
            pages_cnt = int(d["pages"]) if isinstance(d.get("pages"), int) else 0

            # Extract HTML / interactive sheet callouts where available
            sheet_kw, body_en, body_es, body_ru = "", "", "", ""
            if href.startswith("#plan:"):
                slug = _plan_slug_from_raw(href)
                sheet_kw, body_en, body_es, body_ru = _extract_interactive_plan_digest(slug, html_cache)
            elif d.get("htmlPath"):
                sheet_kw, h_body = _extract_html_digest(d.get("htmlPath"), html_cache)
                body_en, body_es, body_ru = h_body, h_body, h_body
            elif isinstance(d.get("path"), str) and d.get("path", "").endswith(".html"):
                sheet_kw, h_body = _extract_html_digest(d.get("path"), html_cache)
                body_en, body_es, body_ru = h_body, h_body, h_body
            elif d.get("id") in KITCHEN_HOSTED_LINKS and KITCHEN_HOSTED_LINKS[d["id"]].endswith(".html"):
                sheet_kw, h_body = _extract_html_digest(KITCHEN_HOSTED_LINKS[d["id"]], html_cache)
                body_en, body_es, body_ru = h_body, h_body, h_body

            desc_en = full_en if (full_en and full_en.lower() != short_en.lower()) else ""
            desc_es = full_es if (full_es and full_es.lower() != short_es.lower()) else ""
            desc_ru = full_ru if (full_ru and full_ru.lower() != short_ru.lower()) else ""

            if collapse_key not in plan_groups:
                role_val = "full" if fam_role == "full" else ("part" if has_part_num else "standalone")
                rec = {
                    "id": collapse_key,
                    "category": "plan",
                    "kind": kind,
                    "role": role_val,
                    "familyId": fam_id,
                    "partNum": part_num if has_part_num else None,
                    "parentTitleEn": scrub_crew_text(d.get("familyTitleEn") or ""),
                    "parentTitleEs": scrub_crew_text(d.get("familyTitleEs") or d.get("familyTitleEn") or ""),
                    "parentTitleRu": scrub_crew_text(d.get("familyTitleRu") or d.get("familyTitleEn") or ""),
                    "rooms": [room_key],
                    "titleEn": short_en,
                    "titleEs": short_es,
                    "titleRu": short_ru,
                    "subEn": note_en,
                    "subEs": note_es,
                    "subRu": note_ru,
                    "hrefEn": href,
                    "hrefEs": href,
                    "hrefRu": href,
                    "isLocal": is_local,
                    "date": dt,
                    "pages": pages_cnt,
                    "langs": set(),
                    "review": bool(d.get("review")),
                    "kwParts": [full_en, full_es, full_ru, sheet_kw],
                    "bodyEnParts": [x for x in (desc_en, body_en) if x],
                    "bodyEsParts": [x for x in (desc_es, body_es) if x],
                    "bodyRuParts": [x for x in (desc_ru, body_ru) if x],
                }
                plan_groups[collapse_key] = rec
                plan_order.append(collapse_key)
            else:
                rec = plan_groups[collapse_key]
                if room_key not in rec["rooms"]:
                    rec["rooms"].append(room_key)
                if dt and (not rec["date"] or dt > rec["date"]):
                    rec["date"] = dt
                if pages_cnt and not rec["pages"]:
                    rec["pages"] = pages_cnt
                if d.get("review"):
                    rec["review"] = True
                if note_en and not rec["subEn"]:
                    rec["subEn"] = note_en
                if note_es and not rec["subEs"]:
                    rec["subEs"] = note_es
                if note_ru and not rec["subRu"]:
                    rec["subRu"] = note_ru
                for extra_kw in (full_en, full_es, full_ru, sheet_kw):
                    if extra_kw and extra_kw not in rec["kwParts"]:
                        rec["kwParts"].append(extra_kw)
                for b_val, b_list in ((desc_en, rec["bodyEnParts"]), (body_en, rec["bodyEnParts"]),
                                      (desc_es, rec["bodyEsParts"]), (body_es, rec["bodyEsParts"]),
                                      (desc_ru, rec["bodyRuParts"]), (body_ru, rec["bodyRuParts"])):
                    if b_val and b_val not in b_list:
                        b_list.append(b_val)

            if dl == "both":
                rec["langs"].update(["en", "es", "ru"])
                rec["hrefEn"] = href
                rec["hrefEs"] = href
                rec["hrefRu"] = href
            elif dl == "en":
                rec["langs"].add("en")
                rec["hrefEn"] = href
                if "es" not in rec["langs"]:
                    rec["hrefEs"] = href
                if "ru" not in rec["langs"]:
                    rec["hrefRu"] = href
                if d.get("menuTitleEn"):
                    rec["titleEn"] = short_en
            elif dl == "es":
                rec["langs"].add("es")
                rec["hrefEs"] = href
                if d.get("menuTitleEs"):
                    rec["titleEs"] = short_es
                if note_es:
                    rec["subEs"] = note_es
            elif dl == "ru":
                rec["langs"].add("ru")
                rec["hrefRu"] = href
                if d.get("menuTitleRu"):
                    rec["titleRu"] = short_ru
                if note_ru:
                    rec["subRu"] = note_ru

    # Wire family parts onto their parent full-plan record (preserving Part 0!)
    family_full_by_id = {}
    for ck in plan_order:
        rec = plan_groups[ck]
        if rec["role"] == "full" and rec["familyId"]:
            family_full_by_id[rec["familyId"]] = rec
            rec["parts"] = []

    for ck in plan_order:
        rec = plan_groups[ck]
        if rec["role"] == "part" and rec["familyId"] in family_full_by_id:
            parent = family_full_by_id[rec["familyId"]]
            if not rec["parentTitleEn"]:
                rec["parentTitleEn"] = parent["titleEn"]
                rec["parentTitleEs"] = parent["titleEs"]
                rec["parentTitleRu"] = parent["titleRu"]
            parent["parts"].append({
                "num": rec["partNum"],
                "titleEn": rec["titleEn"],
                "titleEs": rec["titleEs"],
                "titleRu": rec["titleRu"],
                "subEn": rec["subEn"],
                "subEs": rec["subEs"],
                "subRu": rec["subRu"],
                "hrefEn": rec["hrefEn"],
                "hrefEs": rec["hrefEs"],
                "hrefRu": rec["hrefRu"],
            })

    for parent in family_full_by_id.values():
        parent["parts"].sort(key=lambda x: x["num"] if isinstance(x["num"], int) else 999)

    items = []
    items_by_id = {}
    seen_manual_files = set()
    # Known OEM manual IDs that already have localized inline #doc: entries in documents.json
    manual_doc_aliases = {
        "zephyr-zsa-e30as-install": "doc::reference::#doc:1QH6N_nnFVBHvfaEZiU0ZP1pyJDXAeNz3",
        "zephyr-zsa-e30as-spec": "doc::reference::#doc:1D2YflscPC7hJGxr-AptP887Gci1LZLKO",
    }
    for ck in plan_order:
        rec = plan_groups[ck]
        rec["rooms"].sort(key=lambda r: room_rank.get(r, 999))
        langs_sorted = sorted(list(rec["langs"])) if rec["langs"] else ["en"]
        en_only = langs_sorted == ["en"]
        kw_joined = scrub_crew_text(" ".join(rec["kwParts"]))[:900]
        body_en_joined = scrub_crew_text(" · ".join(rec["bodyEnParts"]))[:750]
        body_es_joined = scrub_crew_text(" · ".join(rec["bodyEsParts"]) or body_en_joined)[:750]
        body_ru_joined = scrub_crew_text(" · ".join(rec["bodyRuParts"]) or body_en_joined)[:750]
        item = {
            "id": rec["id"],
            "category": "plan",
            "kind": rec["kind"],
            "role": rec["role"],
            "familyId": rec["familyId"],
            "partNum": rec["partNum"],
            "parentTitleEn": rec["parentTitleEn"],
            "parentTitleEs": rec["parentTitleEs"],
            "parentTitleRu": rec["parentTitleRu"],
            "rooms": rec["rooms"],
            "titleEn": rec["titleEn"],
            "titleEs": rec["titleEs"],
            "titleRu": rec["titleRu"],
            "subEn": rec["subEn"],
            "subEs": rec["subEs"],
            "subRu": rec["subRu"],
            "hrefEn": rec["hrefEn"],
            "hrefEs": rec["hrefEs"],
            "hrefRu": rec["hrefRu"],
            "isLocal": rec["isLocal"],
            "date": rec["date"],
            "pages": rec["pages"],
            "enOnly": en_only,
            "review": rec["review"],
            "keywords": kw_joined,
            "textEn": body_en_joined,
            "textEs": body_es_joined,
            "textRu": body_ru_joined,
        }
        if "parts" in rec:
            item["parts"] = rec["parts"]
        items.append(item)
        items_by_id[item["id"]] = item

    # B. OEM Manuals from content/data/unit4-oem-manuals-index.json (Reference open-book icon)
    manuals_path = os.path.join(CONTENT_DIR, "data", "unit4-oem-manuals-index.json")
    if os.path.isfile(manuals_path):
        manuals_obj = json.loads(_read_utf8(manuals_path))
        for m in manuals_obj.get("manuals", []):
            if not isinstance(m, dict):
                continue
            mid = str(m.get("id") or "").strip()
            fname = str(m.get("filename") or "").strip()
            if not mid or (fname and fname in seen_manual_files):
                continue
            if fname:
                seen_manual_files.add(fname)
            brand = scrub_crew_text(m.get("brand") or "")
            model = scrub_crew_text(m.get("model") or "")
            doc_type = scrub_crew_text(m.get("doc_type") or "Manual")
            notes = scrub_crew_text(m.get("unit4_rough_in_notes") or "")
            cat = scrub_crew_text(str(m.get("category") or "").replace("_", " "))
            extra_m_kw = scrub_crew_text(" ".join([brand, model, doc_type, cat, fname] + list(m.get("plan_ids") or [])))
            alias_target = manual_doc_aliases.get(mid)
            if alias_target and alias_target in items_by_id:
                existing = items_by_id[alias_target]
                if model and not existing["subEn"]:
                    existing["subEn"] = model
                    existing["subEs"] = model
                    existing["subRu"] = model
                if isinstance(m.get("pages"), int) and not existing["pages"]:
                    existing["pages"] = int(m["pages"])
                existing["keywords"] = scrub_crew_text(existing["keywords"] + " " + extra_m_kw)[:900]
                if notes:
                    existing["textEn"] = scrub_crew_text((existing["textEn"] + " · " + notes).strip(" ·"))[:750]
                    existing["textEs"] = scrub_crew_text((existing["textEs"] + " · " + notes).strip(" ·"))[:750]
                    existing["textRu"] = scrub_crew_text((existing["textRu"] + " · " + notes).strip(" ·"))[:750]
                continue
            wiki_rel = str(m.get("wiki_path") or "").strip()
            disk_rel = wiki_rel.lstrip("./")
            has_local_pdf = bool(disk_rel and os.path.isfile(os.path.join(ROOT, disk_rel)))
            href = wiki_rel if has_local_pdf else str(m.get("official_url") or m.get("download_url") or "")
            if not href:
                continue
            m_room = str(m.get("room") or "home").strip()
            if m_room not in room_rank:
                m_room = "kitchen" if m_room.startswith("kitchen") else "home"
            title_base = scrub_crew_text((brand + " " + model).strip()) or fname
            items.append({
                "id": "manual::" + mid,
                "category": "plan",
                "kind": "reference",
                "role": "manual",
                "familyId": "",
                "partNum": None,
                "parentTitleEn": "",
                "parentTitleEs": "",
                "parentTitleRu": "",
                "rooms": [m_room],
                "titleEn": title_base,
                "titleEs": title_base,
                "titleRu": title_base,
                "subEn": doc_type,
                "subEs": doc_type,
                "subRu": doc_type,
                "hrefEn": href,
                "hrefEs": href,
                "hrefRu": href,
                "isLocal": has_local_pdf,
                "date": "",
                "pages": int(m["pages"]) if isinstance(m.get("pages"), int) else 0,
                "enOnly": True,
                "review": False,
                "keywords": extra_m_kw[:600],
                "textEn": notes[:750],
                "textEs": notes[:750],
                "textRu": notes[:750],
            })

    # C. Wiki Room Sections, Key Facts, Checklists & Open Decisions (Group 2: Wiki Info)
    for room_key in page_keys:
        p_dir = os.path.join(CONTENT_DIR, "pages", room_key)
        meta_file = os.path.join(p_dir, "page.json")
        if not os.path.isfile(meta_file):
            continue
        meta = json.loads(_read_utf8(meta_file))
        r_en = scrub_crew_text(meta.get("label") or room_key)
        r_es = scrub_crew_text(meta.get("labelEs") or r_en)
        r_ru = scrub_crew_text(meta.get("labelRu") or r_en)

        # Markdown sections
        md_en = _read_utf8(os.path.join(p_dir, "en.md")) if os.path.isfile(os.path.join(p_dir, "en.md")) else ""
        md_es = _read_utf8(os.path.join(p_dir, "es.md")) if os.path.isfile(os.path.join(p_dir, "es.md")) else ""
        md_ru = _read_utf8(os.path.join(p_dir, "ru.md")) if os.path.isfile(os.path.join(p_dir, "ru.md")) else ""

        def _split_md_sections(md_raw):
            secs = []
            cur_h = ""
            cur_lines = []
            for ln in str(md_raw or "").replace("\r", "").split("\n"):
                if ln.startswith("# ") and not cur_h and not cur_lines:
                    continue
                if ln.startswith("## "):
                    if cur_h or cur_lines:
                        secs.append((scrub_crew_text(cur_h), strip_md("\n".join(cur_lines))))
                    cur_h = ln[3:].strip()
                    cur_lines = []
                else:
                    cur_lines.append(ln)
            if cur_h or cur_lines:
                secs.append((scrub_crew_text(cur_h), strip_md("\n".join(cur_lines))))
            return secs

        secs_en = _split_md_sections(md_en)
        secs_es = _split_md_sections(md_es)
        secs_ru = _split_md_sections(md_ru)
        for idx_s, (h_en, b_en) in enumerate(secs_en):
            if not b_en and not h_en:
                continue
            h_es = secs_es[idx_s][0] if idx_s < len(secs_es) and secs_es[idx_s][0] else h_en
            b_es = secs_es[idx_s][1] if idx_s < len(secs_es) and secs_es[idx_s][1] else b_en
            h_ru = secs_ru[idx_s][0] if idx_s < len(secs_ru) and secs_ru[idx_s][0] else h_en
            b_ru = secs_ru[idx_s][1] if idx_s < len(secs_ru) and secs_ru[idx_s][1] else b_en
            is_concept = bool(re.match(r"^(?:Concept|Concepto|READ FIRST|LEA PRIMERO)\b", h_en, re.IGNORECASE))
            target_hash = ("#" + room_key) if (room_key in ("home", "roadmap", "decisions") or is_concept or idx_s == 0) else ("#" + room_key + "/sec-details")
            items.append({
                "id": "wiki-sec::" + room_key + "::" + str(idx_s),
                "category": "wiki",
                "kind": "wiki",
                "role": "section",
                "familyId": "",
                "partNum": None,
                "parentTitleEn": "",
                "parentTitleEs": "",
                "parentTitleRu": "",
                "rooms": [room_key],
                "titleEn": (r_en + " — " + h_en) if h_en else r_en,
                "titleEs": (r_es + " — " + h_es) if h_es else r_es,
                "titleRu": (r_ru + " — " + h_ru) if h_ru else r_ru,
                "subEn": r_en,
                "subEs": r_es,
                "subRu": r_ru,
                "hrefEn": target_hash,
                "hrefEs": target_hash,
                "hrefRu": target_hash,
                "isLocal": True,
                "date": "",
                "pages": 0,
                "enOnly": False,
                "review": False,
                "keywords": scrub_crew_text(" ".join([r_en, r_es, r_ru, h_en, h_es, h_ru]))[:400],
                "textEn": b_en[:750],
                "textEs": b_es[:750],
                "textRu": b_ru[:750],
            })

        # Key facts
        kf_path = os.path.join(p_dir, "key-facts.json")
        if os.path.isfile(kf_path):
            kf_list = json.loads(_read_utf8(kf_path))
            if isinstance(kf_list, list) and kf_list:
                en_facts = " · ".join(scrub_crew_text(str(x.get("kEn", "")) + ": " + str(x.get("vEn", ""))) for x in kf_list if isinstance(x, dict))
                es_facts = " · ".join(scrub_crew_text(str(x.get("kEs", "")) + ": " + str(x.get("vEs", ""))) for x in kf_list if isinstance(x, dict))
                ru_facts = " · ".join(scrub_crew_text(str(x.get("kRu", "")) + ": " + str(x.get("vRu", ""))) for x in kf_list if isinstance(x, dict))
                items.append({
                    "id": "wiki-facts::" + room_key,
                    "category": "wiki",
                    "kind": "wiki",
                    "role": "fact",
                    "familyId": "",
                    "partNum": None,
                    "parentTitleEn": "",
                    "parentTitleEs": "",
                    "parentTitleRu": "",
                    "rooms": [room_key],
                    "titleEn": r_en + " — Key facts",
                    "titleEs": r_es + " — Datos clave",
                    "titleRu": r_ru + " — Ключевые данные",
                    "subEn": "Key facts",
                    "subEs": "Datos clave",
                    "subRu": "Ключевые данные",
                    "hrefEn": "#" + room_key,
                    "hrefEs": "#" + room_key,
                    "hrefRu": "#" + room_key,
                    "isLocal": True,
                    "date": "",
                    "pages": 0,
                    "enOnly": False,
                    "review": False,
                    "keywords": scrub_crew_text(r_en + " " + r_es + " " + r_ru),
                    "textEn": en_facts[:850],
                    "textEs": es_facts[:850],
                    "textRu": ru_facts[:850],
                })

        # Checklists
        cl_path = os.path.join(p_dir, "checklist.json")
        if os.path.isfile(cl_path):
            cl_obj = json.loads(_read_utf8(cl_path))
            steps = cl_obj.get("steps", []) if isinstance(cl_obj, dict) else []
            if steps:
                en_cl = " · ".join(scrub_crew_text(s.get("en", "")) for s in steps if isinstance(s, dict))
                es_cl = " · ".join(scrub_crew_text(s.get("es", "")) for s in steps if isinstance(s, dict))
                ru_cl = " · ".join(scrub_crew_text(s.get("ru", "")) for s in steps if isinstance(s, dict))
                items.append({
                    "id": "wiki-checklist::" + room_key,
                    "category": "wiki",
                    "kind": "wiki",
                    "role": "checklist",
                    "familyId": "",
                    "partNum": None,
                    "parentTitleEn": "",
                    "parentTitleEs": "",
                    "parentTitleRu": "",
                    "rooms": [room_key],
                    "titleEn": r_en + " — Checklist",
                    "titleEs": r_es + " — Lista de avance",
                    "titleRu": r_ru + " — Чек-лист",
                    "subEn": "Checklist",
                    "subEs": "Lista de avance",
                    "subRu": "Чек-лист",
                    "hrefEn": "#" + room_key,
                    "hrefEs": "#" + room_key,
                    "hrefRu": "#" + room_key,
                    "isLocal": True,
                    "date": "",
                    "pages": 0,
                    "enOnly": False,
                    "review": False,
                    "keywords": scrub_crew_text(r_en + " " + r_es + " " + r_ru),
                    "textEn": en_cl[:850],
                    "textEs": es_cl[:850],
                    "textRu": ru_cl[:850],
                })

    # Open decisions from content/data/project-planning-decisions.js
    dec_js_path = os.path.join(CONTENT_DIR, "data", "project-planning-decisions.js")
    if os.path.isfile(dec_js_path):
        raw_dec = _read_utf8(dec_js_path)
        m_arr = re.search(r"var\s+DEFAULT_OPEN_DECISIONS\s*=\s*(\[.*\])\s*;?\s*$", raw_dec, re.S)
        if m_arr:
            try:
                decs = json.loads(m_arr.group(1))
                for idx_d, dc in enumerate(decs):
                    if not isinstance(dc, dict):
                        continue
                    proj = str(dc.get("project") or "decisions")
                    rooms_d = [proj, "decisions"] if proj in room_rank and proj != "decisions" else ["decisions"]
                    q_en = scrub_crew_text(dc.get("question") or "")
                    q_es = scrub_crew_text(dc.get("questionEs") or q_en)
                    q_ru = scrub_crew_text(dc.get("questionRu") or q_en)
                    w_en = scrub_crew_text((dc.get("why") or "") + " " + (dc.get("options") or ""))
                    w_es = scrub_crew_text((dc.get("whyEs") or "") + " " + (dc.get("optionsEs") or "")) or w_en
                    w_ru = scrub_crew_text((dc.get("whyRu") or "") + " " + (dc.get("optionsRu") or "")) or w_en
                    items.append({
                        "id": "wiki-decision::dec-" + str(idx_d + 1),
                        "category": "wiki",
                        "kind": "wiki",
                        "role": "decision",
                        "familyId": "",
                        "partNum": None,
                        "parentTitleEn": "",
                        "parentTitleEs": "",
                        "parentTitleRu": "",
                        "rooms": rooms_d,
                        "titleEn": q_en,
                        "titleEs": q_es,
                        "titleRu": q_ru,
                        "subEn": "Project Planning",
                        "subEs": "Planificación del proyecto",
                        "subRu": "Планирование проекта",
                        "hrefEn": "#decisions",
                        "hrefEs": "#decisions",
                        "hrefRu": "#decisions",
                        "isLocal": True,
                        "date": "",
                        "pages": 0,
                        "enOnly": False,
                        "review": False,
                        "keywords": "decision open planning",
                        "textEn": w_en[:750],
                        "textEs": w_es[:750],
                        "textRu": w_ru[:750],
                    })
            except Exception:
                pass

    payload = {
        "schema": "unit4-crew-search-index-v1",
        "buildStamp": snap_stamp,
        "recordCount": len(items),
        "items": items,
    }
    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    leak = FORBIDDEN_ASSERT_RE.search(serialized)
    if leak:
        raise ValueError("Forbidden public leak token in generated search-index.json: " + leak.group(0))
    return serialized


def write_or_check_search_index(snap_stamp="", check_only=False):
    out_path = os.path.join(CONTENT_DIR, "data", "search-index.json")
    serialized = build_search_index_payload(snap_stamp=snap_stamp)
    if check_only:
        same = os.path.isfile(out_path) and _read_utf8(out_path) == serialized
        return same, out_path, len(serialized)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(serialized)
    return True, out_path, len(serialized)


if __name__ == "__main__":
    import sys
    chk = "--check" in sys.argv
    ok, path, nbytes = write_or_check_search_index(check_only=chk)
    if chk:
        print("search-index.json is up to date" if ok else "search-index.json is OUT OF DATE: run python3 tools/build.py")
        raise SystemExit(0 if ok else 1)
    print("built " + path + " (" + format(nbytes, ",") + " bytes)")
