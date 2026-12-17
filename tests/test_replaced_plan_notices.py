"""Replaced plans carry the red R14 notice; the Electrical page text carries the current Dining Subpanel schedule.

Run offline (stdlib only):
    python3 -m unittest tests/test_replaced_plan_notices.py -v

Tisa, 2026-12-09: "the current plans organization is a mess. i don't know what's current and what's not" and
"The electrical plan on the main electrical page also has the old subpanel". The retired Dec 7 breaker numbers
(rooms on #10/#17, attic HVAC on #15/#16, spares #3, #11, #12, #18-#20) live on in plans another editor owns;
each of those pages must open with the red notice that points to Kitchen Electrical R14, Part 1. The Electrical
room page itself must never fall back to the retired numbering. Every check fails closed (mutation tests).
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTICE_ID = 'id="r14-replaced-notice"'

# Replaced documents that still print the retired schedule, with the languages their notice speaks.
NOTICE_PAGES = {
    "documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html": ("en",),
    "documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_ES.html": ("es",),
}
RECONCILED_PLAN_PAGES = (
    "plans/dining-subpanel/index.html",
    "plans/whole-unit-electrical/index.html",
)
NOTICE_WORDS = {
    "en": ("Kitchen Electrical R14", "Part 1"),
    "es": ("eléctrico de cocina R14", "Parte 1"),
    "ru": ("электроплан кухни R14", "часть 1"),
}

ELECTRICAL = ROOT / "content" / "pages" / "electrical"
RETIRED = re.compile(
    r"#1[05-7]\b|#3\b|#11\b|#12\b|#1[89]\b|#20\b"     # Dec 7 room, HVAC and spare spaces written as #N
    r"|\b14 (?:circuits|circuitos|линий)\b"           # "14 circuits + 6 spares"
    r"|\bE-02A\b|\bRUL-\d"                            # retired sheet name, backend ruling IDs
    r"|\bNEXT\b"                                      # vendor name (say "the HVAC contractor")
    r"|inspection|inspecci|инспекц|\bpermit|\bpermiso|разрешени",
    re.IGNORECASE,
)
CURRENT = {
    "en": ("Kitchen Electrical R14, Part 1", "3 refrigerator", "four EMT conduits", "THHN"),
    "es": ("eléctrico de cocina R14, Parte 1", "3 refrigerador", "cuatro tubos EMT", "THHN"),
    "ru": ("электроплане кухни R14, часть 1", "3 холодильник", "четыре трубы EMT", "THHN"),
}


def notice_problems(rel: str, text: str, langs) -> list[str]:
    problems = []
    i = text.find(NOTICE_ID)
    if i < 0:
        return [f"{rel}: no #r14-replaced-notice"]
    body = text.find("<body")
    if body < 0 or i < body:
        problems.append(f"{rel}: notice is not in the page body")
    hold = text.find('id="u4hHoldStrip"')
    if hold >= 0 and hold < i:
        problems.append(f"{rel}: notice must sit above the hold strip, at the top of the page")
    tag = text[text.rfind("<", 0, i): text.find(">", i) + 1]
    if 'role="alert"' not in tag:
        problems.append(f"{rel}: notice needs role=alert")
    for lang in langs:
        for word in NOTICE_WORDS[lang]:
            if word.casefold() not in text.casefold():
                problems.append(f"{rel}: notice has no {lang} text {word!r}")
    packets = set(re.findall(r"kitchen-electrical/packets/([gk]-1-(?:en|es))\.pdf", text))
    packets |= {m for m in re.findall(r'"([gk]-1-(?:en|es))"', text)}
    for lang in langs:
        want = {"g-1-" + ("es" if lang == "es" else "en"), "k-1-" + ("es" if lang == "es" else "en")}
        if not want <= packets:
            problems.append(f"{rel}: {lang} notice must link Part 1 Guided and Builder {sorted(want)}")
    for name in packets:
        if not (ROOT / "plans" / "kitchen-electrical" / "packets" / f"{name}.pdf").is_file():
            problems.append(f"{rel}: linked packet {name}.pdf is missing")
    return problems


def page_text_problems(lang: str, md: str) -> list[str]:
    problems = [f"electrical/{lang}.md: retired or forbidden text {m.group(0)!r}" for m in RETIRED.finditer(md)]
    for phrase in CURRENT[lang]:
        if phrase.lower() not in md.lower():
            problems.append(f"electrical/{lang}.md: missing current phrase {phrase!r}")
    return problems


def json_texts(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("img", "imgEs", "imgRu", "fileId"):
                continue
            yield from json_texts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from json_texts(v)
    elif isinstance(obj, str):
        yield obj


class ReplacedPlanNoticeTests(unittest.TestCase):
    def test_every_replaced_page_opens_with_the_notice(self):
        problems = []
        for rel, langs in NOTICE_PAGES.items():
            path = ROOT / rel
            self.assertTrue(path.is_file(), msg=f"{rel} is missing (fail closed)")
            problems += notice_problems(rel, path.read_text(encoding="utf-8"), langs)
        self.assertEqual(problems, [])

    def test_reconciled_plan_pages_drop_temporary_notices_and_show_hold_strip(self):
        for rel in RECONCILED_PLAN_PAGES:
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertNotIn('id="r14-replaced-notice"', text, msg=f"{rel}: reconciled page must not show replaced notice")
            self.assertNotIn('id="r15-one-pass-notice"', text, msg=f"{rel}: reconciled page must not show temporary out-of-date banner")
            self.assertNotRegex(text, r'<div id="u4hHoldStrip"[^>]*style="display:none"', msg=f"{rel}: reconciled hold strip must be visible")

    def test_notice_check_fails_closed(self):
        rel = "documents/electrical/2026-11-30_U4_Dining-Subpanel_Breaker-and-JBox-Plan_RevR9_EN.html"
        text = (ROOT / rel).read_text(encoding="utf-8")
        self.assertTrue(notice_problems(rel, text.replace(NOTICE_ID, 'id="gone"'), ("en",)))
        self.assertTrue(notice_problems(rel, text.replace("Part 1", "Part one"), ("en",)))
        self.assertTrue(notice_problems(rel, text.replace("k-1-en", "k-9-en"), ("en",)))
        moved = text.replace(NOTICE_ID, NOTICE_ID + ' data-x="1"')
        moved = moved.replace("<body>", '<body><div id="u4hHoldStrip"></div>', 1)
        if '<div id="u4hHoldStrip">' not in moved:
            moved = re.sub(r"(<body[^>]*>)", r'\1<div id="u4hHoldStrip"></div>', moved, count=1)
        self.assertTrue(notice_problems(rel, moved, ("en",)))


class ElectricalPageScheduleTests(unittest.TestCase):
    def test_room_text_uses_the_current_schedule(self):
        problems = []
        for lang in ("en", "es", "ru"):
            problems += page_text_problems(lang, (ELECTRICAL / f"{lang}.md").read_text(encoding="utf-8"))
        self.assertEqual(problems, [])

    def test_facts_checklist_and_picture_use_the_current_schedule(self):
        problems = []
        for name in ("key-facts.json", "checklist.json", "visuals.json"):
            obj = json.loads((ELECTRICAL / name).read_text(encoding="utf-8"))
            for s in json_texts(obj):
                problems += [f"{name}: retired or forbidden text {m.group(0)!r} in {s[:60]!r}" for m in RETIRED.finditer(s)]
        visuals = json.loads((ELECTRICAL / "visuals.json").read_text(encoding="utf-8"))["items"]
        self.assertTrue(visuals, msg="Electrical page needs its lead picture")
        lead = visuals[0]
        for key in ("img", "imgEs", "imgRu"):
            self.assertIn("dining-subpanel-breaker-list", lead.get(key, ""), msg=f"lead picture {key} must be the current breaker list")
            self.assertTrue((ROOT / lead[key]).is_file(), msg=f"{lead[key]} is missing")
        for lang in ("EN", "ES", "RU"):
            svg = (ROOT / "wiki-images" / f"2026-12-09_U4_dining-subpanel-breaker-list_{lang}.svg").read_text(encoding="utf-8")
            problems += [f"breaker list {lang}: retired or forbidden text {m.group(0)!r}" for m in RETIRED.finditer(svg)]
        self.assertEqual(problems, [])

    def test_schedule_check_fails_closed(self):
        md = (ELECTRICAL / "en.md").read_text(encoding="utf-8")
        for poison in ("Room outlets on #10 and #17.", "14 circuits + 6 spares", "See sheet E-02A.",
                       "Owner ruling [RUL-20261207-09].", "Agree with NEXT.", "No wire pull before inspection."):
            self.assertTrue(page_text_problems("en", md + "\n" + poison), msg=f"not caught: {poison!r}")
        self.assertTrue(page_text_problems("en", md.replace("3 refrigerator", "2 refrigerator")))


if __name__ == "__main__":
    unittest.main()
