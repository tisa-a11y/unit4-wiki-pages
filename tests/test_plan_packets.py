"""Plan packets: the airlock, the sheet tally and the page cap, for every packets.json manifest in the repo.

Run offline (stdlib only):
    python3 -m unittest tests/test_plan_packets.py -v

Each packet HTML, packet PDF and index is a public consumer (CLAUDE.md rule 3). It must carry no price with a
currency symbol, no crew or vendor name, no scheduling prose, no retired D04 code and no raw Todoist id. A packet
file that is missing, renamed or empty fails instead of passing. Every sheet of the full set sits in exactly one
packet (or is listed as dropped), every packet is 10 pages or fewer, and every sheet in a packet is byte for byte
the sheet in the full-set HTML. The word-for-word PDF comparison is run by tools/build_plan_packets.py --check.
"""
from __future__ import annotations

import collections
import importlib.util
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFESTS = sorted(list(REPO_ROOT.glob("plans/*/packets/packets.json")) + list(REPO_ROOT.glob("documents/*/packets/packets.json")))

_spec = importlib.util.spec_from_file_location("build_plan_packets", REPO_ROOT / "tools" / "build_plan_packets.py")
bpp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bpp)

B64_RE = re.compile(r"data:image/[a-zA-Z0-9.+-]+;base64,[A-Za-z0-9+/=]+")
CREW_RE = re.compile(
    r"\b(?:John|Ervin|Joel|Alex|Wilma|Serge|Brett|Daltile)\b"
    r"|(?:Джон\w*|Эрвин\w*|Джоэл\w*|Алекс\w*|Вилм\w*|Серж\w*|Бретт\w*)",
    re.UNICODE,
)
SCHED_RE = re.compile(
    r"(?:app\.todoist\.com|\bTodoist\b|return oversized|November\s+23|23\s+de\s+noviembre|\bNov\.?\s+23\b|\bNov\.?\s+24\b"
    r"|Installer\s*&\s*Date\s*Open|\bnot\s+assigned\b|\bassigned\s+(?:on\s+|for\s+|to\s+)?(?:November|Nov|December|Dec|\d)(?:\s+\d{1,2})?\b)",
    re.IGNORECASE | re.UNICODE,
)
PRICE_RE = re.compile(r"[$€£]\s?\d")
D04_RE = re.compile(r"\bD-?04\b")
TODOIST_RE = re.compile(r"\b6[A-Za-z0-9]{15}\b")


def visible(html: str) -> str:
    """What a reader can see: text outside <style>/<script>, plus SVG text. Base64 pictures are skipped."""
    s = B64_RE.sub("", html)
    s = re.sub(r"<(style|script)\b.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r'\s(?:d|points|transform|viewBox|href|src)="[^"]*"', " ", s)
    return re.sub(r"<[^>]+>", " ", s)


# Printed sheet text carried byte for byte from a full set, matched by a pattern above but not what the pattern guards:
# master sheet E-05 heads its owner decisions "LOCKED DECISIONS (NOV 24–26)" (Spanish "DECISIONES BLOQUEADAS
# (NOV 24–26)"), the dates the decisions were locked, not a crew shift. Exact phrases only; anything else still fails.
ALLOWED = (re.compile(r"(?:LOCKED DECISIONS|DECISIONES BLOQUEADAS) \(NOV 24[–-]26\)"),)


def airlock(label: str, html: str) -> list[str]:
    text = visible(html)
    for rx in ALLOWED:
        text = rx.sub(" ", text)
    out = []
    for name, rx in (("crew/vendor name", CREW_RE), ("scheduling prose", SCHED_RE), ("currency price", PRICE_RE),
                     ("retired D04 code", D04_RE), ("Todoist id", TODOIST_RE)):
        out += [f"{label}: {name} {h!r}" for h in rx.findall(text)]
    return out


def consumers(ps) -> dict[str, Path]:
    files = {}
    for lang in ps.langs:
        for p in ps.m["packets"]:
            for ext in ("html", "pdf"):
                files[f"{ps.m['set']} {p['key']} {lang} {ext}"] = ps.out / bpp.fname(p["key"], lang, ext)
        for ext in ("html", "pdf"):
            files[f"{ps.m['set']} index {lang} {ext}"] = ps.out / f"index-{lang}.{ext}"
    return files


class PlanPacketTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(MANIFESTS, "no packets.json manifest found (fail closed)")
        self.sets = [bpp.PlanSet(m) for m in MANIFESTS]

    def test_every_packet_file_exists_and_is_not_empty(self):
        for ps in self.sets:
            for label, path in consumers(ps).items():
                self.assertTrue(path.is_file() and path.stat().st_size > 0, msg=f"missing or empty: {label} -> {path}")

    def test_airlock_on_every_packet_html(self):
        for ps in self.sets:
            for label, path in consumers(ps).items():
                if path.suffix == ".html":
                    self.assertEqual(airlock(label, path.read_text(encoding="utf-8")), [])

    def test_airlock_fails_closed_on_injection(self):
        ps = self.sets[0]
        label, path = next((k, v) for k, v in consumers(ps).items() if v.suffix == ".html")
        clean = path.read_text(encoding="utf-8")
        for injected, kind in ((" Joel has the cutout tool. ", "crew/vendor name"), (" Bring $40 cash. ", "currency price"),
                               (" Panel D04 north. ", "retired D04 code"), (" assigned November 23 ", "scheduling prose")):
            mutated = clean.replace("</h1>", injected + "</h1>", 1)
            self.assertNotEqual(mutated, clean)
            self.assertTrue(any(kind in v for v in airlock(label, mutated)), msg=f"{injected!r} was not caught")

    def test_every_sheet_in_exactly_one_packet(self):
        for ps in self.sets:
            dropped = {d["sheet"] for d in ps.m.get("dropped", []) if "sheet" in d}
            for src in ps.m["sources"]:
                ids = ps.full[(src, ps.langs[0])][2]
                held = collections.Counter(s for p in ps.packets_of(src) for s in p["sheets"])
                for s in ids:
                    in_drop = s in dropped or f"{src}:{s}" in dropped
                    self.assertEqual(held[s] + (1 if in_drop else 0), 1, msg=f"{ps.m['set']} {src}:{s} held {held[s]} times, dropped={in_drop}")
                self.assertEqual(set(held) - set(ids), set(), msg=f"{ps.m['set']} {src}: packets name unknown sheets")

    def test_packets_are_ten_pages_or_fewer_and_counts_match(self):
        for ps in self.sets:
            for lang in ps.langs:
                for p in ps.m["packets"]:
                    pdf = ps.out / bpp.fname(p["key"], lang, "pdf")
                    n = bpp.page_count(pdf)
                    self.assertLessEqual(n, bpp.MAX_PAGES, msg=f"{pdf.name}: {n} pages")
                    self.assertEqual(p["pages"][lang], n, msg=f"{pdf.name}: manifest page count is stale")
                self.assertEqual(bpp.page_count(ps.out / f"index-{lang}.pdf"), 1, msg=f"{ps.m['set']} index-{lang} is not one page")

    def test_packet_sheets_are_byte_for_byte_the_full_set(self):
        for ps in self.sets:
            for lang in ps.langs:
                for p in ps.m["packets"]:
                    f = ps.out / bpp.fname(p["key"], lang)
                    code_re = ps.m["sources"][p["source"]].get("sheetCodeRegex", ps.code_re)
                    _, got, _, _ = bpp.split_sheets(f.read_text(encoding="utf-8"), code_re)
                    self.assertEqual([s for s, _ in got], p["sheets"], msg=f.name)
                    full = ps.full[(p["source"], lang)][1]
                    for s, chunk in got:
                        self.assertEqual(chunk, full[s], msg=f"{f.name}: sheet {s} differs from the full set")

    def test_regenerated_html_matches_the_committed_packets(self):
        """A source edit without a packet rebuild fails here."""
        for ps in self.sets:
            for lang in ps.langs:
                for p in ps.m["packets"]:
                    f = ps.out / bpp.fname(p["key"], lang)
                    self.assertEqual(f.read_text(encoding="utf-8"), ps.packet_html(lang, p), msg=f"{f.name} is stale: run tools/build_plan_packets.py")
                f = ps.out / f"index-{lang}.html"
                self.assertEqual(f.read_text(encoding="utf-8"), ps.index_html(lang), msg=f"{f.name} is stale")

    def test_cover_reads_rulings_and_open_items_inside_drawings(self):
        """A ruling tag or an OPEN line printed only inside an SVG drawing, wrapped over several <text> lines,
        reaches the cover; plain HTML lines still do; an OPEN line is not listed as locked."""
        sheet = ('<section id="X-01"><h1>Sheet</h1><p>Two dimmers [RUL-20261206-24].</p>'
                 '<svg viewBox="0 0 10 10"><text x="1" y="1">Top 9 and 10: Spare conduits: more than one (owner,</text>'
                 '<text x="1" y="2">[RUL-20261206-22]).</text>'
                 '<text x="1" y="3">OPEN: recommended two 1-1/4 in. EMT, sized by the electrician; not yet</text>'
                 '<text x="1" y="4">accepted.</text><text x="1" y="5">ABIERTO</text></svg></section>')
        locked = bpp.locked_lines([sheet], "en", r"\[RUL-\d{8}-\d+")
        self.assertIn("Two dimmers [RUL-20261206-24].", locked)
        self.assertIn("Top 9 and 10: Spare conduits: more than one (owner, [RUL-20261206-22]).", locked)
        self.assertFalse(any("OPEN: recommended" in t for t in locked), locked)
        self.assertEqual(bpp.open_lines([sheet], "en"),
                         ["OPEN: recommended two 1-1/4 in. EMT, sized by the electrician; not yet accepted"])
        no_svg = sheet.split("<svg")[0] + "</section>"
        self.assertNotIn("Top 9 and 10: Spare conduits: more than one (owner, [RUL-20261206-22]).",
                         bpp.locked_lines([no_svg], "en", r"\[RUL-\d{8}-\d+"))


if __name__ == "__main__":
    unittest.main()
