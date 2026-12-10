#!/usr/bin/env python3
"""Printed-sheet readability check for Unit 4 plan editions.

Scans the visible text of printed plan editions (Builder and Guided Plan HTML,
documents and packets) and fails on text written for a machine instead of a
person: ruling ids, timestamps, arrows and equals chains, decimals with a unit,
all-caps runs, exclamation marks, compliance or backend phrases, and long
sentences repeated across sheets.

Usage:
    python3 tools/check_print_sheets.py FILE.html [FILE.html ...]
    python3 tools/check_print_sheets.py --json FILE.html
Exit 0 when no findings, 1 when findings, 2 on bad input.
Python 3.9+ standard library only.
"""
from __future__ import annotations

import argparse
import html
import json
import pathlib
import re
import sys
from html.parser import HTMLParser

SKIP_TAGS = {"script", "style", "nav", "title", "head"}


class _Visible(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.sheets: list[list[str]] = []
        self.current: list[str] | None = None
        self.loose: list[str] = []
        self.depth_section = 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP_TAGS:
            self.skip += 1
        cls = dict(attrs).get("class") or ""
        if tag == "section" and "sheet" in cls.split():
            self.current = []
            self.sheets.append(self.current)
        if tag in {"p", "div", "li", "tr", "br", "h1", "h2", "h3", "figcaption", "td", "th", "text", "tspan"}:
            self._add("\n")

    def handle_endtag(self, tag):
        if tag in SKIP_TAGS and self.skip:
            self.skip -= 1
        if tag in {"p", "div", "li", "tr", "td", "th", "text", "tspan"}:
            self._add("\n")

    def handle_data(self, data):
        if self.skip:
            return
        self._add(data)

    def _add(self, s: str) -> None:
        (self.current if self.current is not None else self.loose).append(s)


def visible_sheets(path: pathlib.Path) -> list[str]:
    p = _Visible()
    p.feed(path.read_text(encoding="utf-8", errors="replace"))
    sheets = ["".join(s) for s in p.sheets] or ["".join(p.loose)]
    return [html.unescape(re.sub(r"[ \t\r\f\v]+", " ", s)) for s in sheets]


RULES: list[tuple[str, re.Pattern[str]]] = [
    ("ruling id", re.compile(r"\bRUL-\d{8}")),
    ("timestamp", re.compile(r"\b\d{1,2}:\d{2}\s?(?:PT|UTC|Z)\b|\b20\d\d-\d\d-\d\d\b")),
    ("arrow", re.compile(r"->|<-|→|←|↔|⇒|=>")),
    ("comparison shorthand", re.compile(r">=|<=|≥|≤")),
    ("equals chain", re.compile(r"\b[A-Za-z][\w-]*\s?=\s?[A-Za-z#]")),
    # A code section number after its code name (CEC 210.52, CBC 2308.6, NEC 314.16) is a citation, not a measurement.
    ("decimal number", re.compile(r"(?<!CEC )(?<!CBC )(?<!NEC )(?<![\w.])\d+\.\d+(?![\w.])")),
    ("exclamation mark", re.compile(r"!")),
    ("all-caps run", re.compile(r"\b(?:[A-Z][A-Z'&-]{2,}\s+){2,}[A-Z][A-Z'&-]{2,}\b")),
    ("backend phrase", re.compile(
        r"(?i)\b(?:zero\s+pricing|no prices|pricing|mandate|not opened|refused the request|"
        r"source\s*[:·]|project checker|project planner|model, not tape|magicplan|"
        r"drawn to the recommendation|date and method not recorded|now being redrawn|"
        r"not yet accepted|accepted by the owner|carried, not read|illustrated guide|"
        r"diy guide|final qc|section per page|zero hardcoded)\b")),
    ("unused-item note", re.compile(
        r"(?i)\b(?:not required|optional|omitted|is dropped|no product is named|"
        r"nothing for that fallback|no under-cabinet|zero\s+\w+|no glue|no mdf)\b")),
    ("permit wording", re.compile(r"(?i)\b(?:permit holder|permit|inspection disposition)\b")),
]

# Circuit title rows and one-line open-item flags may repeat where they apply.
REPEAT_OK = re.compile(r"^(?:#\d+ · |Open item \d+ · |Punto abierto \d+ · )")

ALLOWED_CAPS = re.compile(r"\b(?:GFCI|AFCI|LINE|LOAD|OPEN|NM-B|LED|TR|EMT|AWG|CEC|AFF|SE|SW|NE|NW|PG&E|USB|DECIDED|LOCKED|RECOMMENDED|PARKED|VERIFY|IN|FIELD|HOLD)\b")


def check(paths: list[pathlib.Path]) -> list[dict]:
    findings: list[dict] = []
    for path in paths:
        sheets = visible_sheets(path)
        seen: dict[str, int] = {}
        for idx, text in enumerate(sheets, start=1):
            for name, rx in RULES:
                for m in rx.finditer(text):
                    hit = m.group(0)
                    if name == "all-caps run":
                        words = hit.split()
                        if all(ALLOWED_CAPS.fullmatch(w) for w in words):
                            continue
                    lo = max(0, m.start() - 40)
                    findings.append({
                        "file": str(path), "sheet": idx, "rule": name, "hit": hit,
                        "context": text[lo:m.end() + 40].replace("\n", " ").strip(),
                    })
            for sent in re.split(r"(?<=[.?])\s+|\n", text):
                s = sent.strip()
                if len(s) >= 60 and not REPEAT_OK.match(s):
                    if s in seen and seen[s] != idx:
                        findings.append({"file": str(path), "sheet": idx, "rule": "repeated sentence",
                                         "hit": s[:80], "context": f"also on sheet {seen[s]}"})
                    seen.setdefault(s, idx)
    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    paths = [pathlib.Path(f) for f in args.files]
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        print("missing: " + ", ".join(missing), file=sys.stderr)
        return 2
    findings = check(paths)
    if args.json:
        print(json.dumps({"ok": not findings, "count": len(findings), "findings": findings}, indent=2))
    else:
        by_rule: dict[str, int] = {}
        for f in findings:
            by_rule[f["rule"]] = by_rule.get(f["rule"], 0) + 1
            print(f'{pathlib.Path(f["file"]).name} sheet {f["sheet"]} [{f["rule"]}] {f["hit"]!r} :: {f["context"]}')
        print(("PRINT SHEETS PASS" if not findings else "PRINT SHEETS FAIL") + f" ({len(findings)} findings) " + json.dumps(by_rule))
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main())
