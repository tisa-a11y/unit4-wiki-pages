"""Kitchen electrical: crew-name airlock (negative mutation, fail closed) and cable jacket badges.

Run offline (stdlib only):
    python3 -m unittest tests/test_kitchen_electrical_public_airlock.py -v

Rule 3 of CLAUDE.md lists the public consumers: compiled DOM, embedded datasets, UI renderers,
packets.json and room documents.json / visuals.json. The kitchen electrical plan adds its own public
consumers (four printed editions, the onsite page with its embedded snapshot, the plan renderers and
the public plan model). A crew first name in any of them must fail, and a renamed or missing consumer
must fail too.
"""

from __future__ import annotations

import importlib.util
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KE = REPO_ROOT / "plans" / "kitchen-electrical"

CREW_FIRST_NAMES = ("John", "Ervin", "Joel", "Alex", "Wilma", "Serge", "Brett")
CREW_RE = re.compile(
    r"\b(?:John|Ervin|Joel|Alex|Wilma|Serge|Brett|Daltile)\b"
    r"|(?:Джон\w*|Эрвин\w*|Джоэл\w*|Алекс\w*|Вилм\w*|Серж\w*|Бретт\w*)",
    re.UNICODE,
)

# Every kitchen-electrical public consumer, by role. A path that no longer exists is a failure, not a skip.
KE_TEXT_CONSUMERS = {
    "edition builder EN": KE / "builder-en.html",
    "edition builder ES": KE / "builder-es.html",
    "edition illustrated guide EN": KE / "diy-en.html",
    "edition illustrated guide ES": KE / "diy-es.html",
    "onsite page (compiled DOM + embedded snapshot)": KE / "index.html",
    "renderer artwork": KE / "artwork.js",
    "renderer builder": KE / "builder.js",
    "renderer details (onsite tools drawer)": KE / "details.js",
    "renderer wiring": KE / "wiring.js",
    "renderer teaching": KE / "teaching.js",
    "renderer onsite guide": KE / "kelec-human-guide.js",
    "renderer legacy workspace": KE / "kitchen-electrical-renderer.js",
    "public plan model": REPO_ROOT / "content" / "data" / "kitchen-electrical-plan-data.json",
}
SHELL_CONSUMERS = {
    "compiled DOM + embedded datasets + UI renderers": REPO_ROOT / "index.html",
    "packets.json": REPO_ROOT / "content" / "packets.json",
    "kitchen documents.json": REPO_ROOT / "content" / "pages" / "kitchen" / "documents.json",
    "kitchen visuals.json": REPO_ROOT / "content" / "pages" / "kitchen" / "visuals.json",
    "electrical documents.json": REPO_ROOT / "content" / "pages" / "electrical" / "documents.json",
    "electrical visuals.json": REPO_ROOT / "content" / "pages" / "electrical" / "visuals.json",
}


def crew_hits(text: str) -> list[str]:
    return CREW_RE.findall(text)


def scan_ke_consumers(texts: dict[str, str]) -> list[str]:
    """Fail closed: every declared consumer must be present and non-empty, and none may name a crew member."""
    violations = []
    for label in KE_TEXT_CONSUMERS:
        text = texts.get(label)
        if not text:
            violations.append(f"{label}: consumer missing or empty")
            continue
        for hit in crew_hits(text):
            violations.append(f"{label}: crew name {hit!r}")
    return violations


def _shell_collector():
    """The shared shell airlock collector (compiled DOM, embedded datasets, UI renderers, packets, room documents/visuals)."""
    spec = importlib.util.spec_from_file_location("u4_feature_health", REPO_ROOT / "tests" / "test_unit4_feature_health.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.OfflineRepoContractTests._collect_public_airlock_violations


class KitchenElectricalCrewNameAirlockTests(unittest.TestCase):
    def _texts(self) -> dict[str, str]:
        return {label: (path.read_text(encoding="utf-8") if path.is_file() else "") for label, path in KE_TEXT_CONSUMERS.items()}

    def test_every_public_consumer_exists(self):
        for label, path in {**KE_TEXT_CONSUMERS, **SHELL_CONSUMERS}.items():
            self.assertTrue(path.is_file(), msg=f"Public consumer renamed or missing (fail closed): {label} -> {path}")
        onsite = KE_TEXT_CONSUMERS["onsite page (compiled DOM + embedded snapshot)"].read_text(encoding="utf-8")
        self.assertRegex(onsite, r'<script id="ke-issued" type="application/json">\{', msg="Onsite embedded snapshot not found")
        for src in ("artwork.js", "builder.js", "details.js", "wiring.js", "teaching.js", "kelec-human-guide.js", "kitchen-electrical-renderer.js"):
            self.assertIn(src, onsite, msg=f"Onsite page no longer loads {src}; update the consumer list")

    def test_no_crew_first_name_in_any_kitchen_electrical_consumer(self):
        self.assertEqual(scan_ke_consumers(self._texts()), [])

    def test_crew_name_mutation_fails_closed_in_every_consumer(self):
        clean = self._texts()
        self.assertEqual(scan_ke_consumers(clean), [], msg="Baseline must be clean before mutating")
        # 1. A crew first name injected into any one consumer is caught, for every consumer and every name form.
        injections = [f" {name} has the cutout tool. " for name in CREW_FIRST_NAMES] + [" У Джона есть насадка. "]
        for label in KE_TEXT_CONSUMERS:
            for injected in injections:
                mutated = dict(clean)
                cut = len(mutated[label]) // 2
                mutated[label] = mutated[label][:cut] + injected + mutated[label][cut:]
                found = scan_ke_consumers(mutated)
                self.assertTrue(any(v.startswith(label + ": crew name") for v in found), msg=f"Injected {injected!r} into {label} was not caught")
        # 2. A consumer that is renamed, removed or emptied fails instead of passing silently.
        for label in KE_TEXT_CONSUMERS:
            missing = {k: v for k, v in clean.items() if k != label}
            self.assertIn(f"{label}: consumer missing or empty", scan_ke_consumers(missing))
            emptied = dict(clean, **{label: ""})
            self.assertIn(f"{label}: consumer missing or empty", scan_ke_consumers(emptied))
        # 3. The snapshot embedded in the onsite page is scanned as data, not skipped as a script.
        label = "onsite page (compiled DOM + embedded snapshot)"
        marker = '<script id="ke-issued" type="application/json">{'
        self.assertIn(marker, clean[label])
        mutated = dict(clean, **{label: clean[label].replace(marker, marker + '"note":"Ervin has the cutout",', 1)})
        self.assertTrue(any("'Ervin'" in v for v in scan_ke_consumers(mutated)))

    def test_shell_consumers_reject_an_injected_crew_first_name(self):
        collect = _shell_collector()
        compiled = SHELL_CONSUMERS["compiled DOM + embedded datasets + UI renderers"].read_text(encoding="utf-8")
        self.assertEqual([v for v in collect(compiled, repo_root=REPO_ROOT) if "crew/vendor name" in v], [])
        # compiled DOM
        dom = compiled.replace("</body>", "<p>Joel has the receptacle cutout.</p></body>", 1)
        self.assertNotEqual(dom, compiled)
        self.assertTrue(any("crew/vendor name 'Joel'" in v for v in collect(dom)), msg="Crew name in the compiled DOM was not caught")
        # embedded dataset
        m = re.search(r"(?:const|var)\s+PACKETS\s*=\s*", compiled)
        self.assertIsNotNone(m, msg="Embedded PACKETS dataset not found (fail closed)")
        # packets.json, room documents.json and visuals.json, as the display objects the shell renders
        for label in ("packets.json", "kitchen documents.json", "kitchen visuals.json", "electrical documents.json", "electrical visuals.json"):
            obj = json.loads(SHELL_CONSUMERS[label].read_text(encoding="utf-8"))
            poisoned = {"original": obj, "title": "Wilma has the cutout tool"}
            found = collect(compiled, extra_metadata_objs=[(label, poisoned)])
            self.assertTrue(any(label in v and "'Wilma'" in v for v in found), msg=f"Crew name in {label} was not caught")
        # UI renderer block
        ui = re.search(r"const\s+UI\s*=\s*\{", compiled)
        self.assertIsNotNone(ui, msg="UI renderer block not found (fail closed)")
        poisoned_ui = compiled[: ui.end()] + ' crewNote: "Serge has the cutout", ' + compiled[ui.end():]
        self.assertTrue(any("'Serge'" in v for v in collect(poisoned_ui)), msg="Crew name in a UI renderer block was not caught")


class KitchenElectricalCableJacketBadgeTests(unittest.TestCase):
    """R9 printed the cable jacket colour inline on every route (wire badges). R10 dropped them; this restores the requirement."""

    EDITIONS = {"builder-en.html": "en", "builder-es.html": "es", "diy-en.html": "en", "diy-es.html": "es"}
    WORD = {"en": {"Yellow": "Yellow", "White": "White"}, "es": {"Yellow": "Amarillo", "White": "Blanco"}}
    PILL_RE = re.compile(r'<span class="u4-wire-pill (wire-yellow|wire-white)" data-circuit="(\d+)" data-jacket="(yellow|white)">([^<]*)</span>')
    ROUTE_RE = re.compile(r'<div class="route"[^>]*>(.*?)</div>', re.DOTALL)

    def _routes(self):
        data = json.loads((REPO_ROOT / "content" / "data" / "kitchen-electrical-plan-data.json").read_text(encoding="utf-8"))
        return {int(r["sp"]): r for r in data["planned_wire_routes"] if str(r.get("sp", "")).isdigit() and 1 <= int(r["sp"]) <= 9}

    def audit(self, html: str, lang: str) -> list[str]:
        problems, routes, seen = [], self._routes(), set()
        strips = self.ROUTE_RE.findall(html)
        if not strips:
            problems.append("no route strips found")
        for strip in strips:
            if not self.PILL_RE.search(strip):
                problems.append("route strip without a cable jacket badge: " + re.sub(r"<[^>]+>", " ", strip)[:60].strip())
        for css, circuit, jacket, text in self.PILL_RE.findall(html):
            n = int(circuit)
            seen.add(n)
            route = routes[n]
            gauge = route["wire_gauge_awg"]
            expected = "Yellow" if gauge.startswith("12") else "White"
            if jacket != expected.lower() or expected != route["jacket_color"] or css != "wire-" + expected.lower():
                problems.append(f"#{n}: badge colour {jacket}/{css} does not match {gauge} ({route['jacket_color']})")
            if self.WORD[lang][expected] not in text or gauge not in text:
                problems.append(f"#{n}: badge text {text!r} does not print the colour word and gauge")
        for n in range(1, 10):
            if n not in seen:
                problems.append(f"#{n}: no cable jacket badge")
        if len(self.PILL_RE.findall(html)) < 9:
            problems.append("fewer than 9 cable jacket badges")
        return problems

    def test_every_edition_prints_the_jacket_colour_on_every_route(self):
        for name, lang in self.EDITIONS.items():
            html = (KE / name).read_text(encoding="utf-8")
            self.assertEqual(self.audit(html, lang), [], msg=name)

    def test_badge_audit_fails_closed(self):
        html = (KE / "builder-en.html").read_text(encoding="utf-8")
        stripped = self.PILL_RE.sub("", html)
        self.assertTrue(any("no cable jacket badge" in p for p in self.audit(stripped, "en")))
        wrong = html.replace('class="u4-wire-pill wire-white" data-circuit="9" data-jacket="white"', 'class="u4-wire-pill wire-yellow" data-circuit="9" data-jacket="yellow"')
        self.assertNotEqual(wrong, html)
        self.assertTrue(any(p.startswith("#9: badge colour") for p in self.audit(wrong, "en")))

    def test_onsite_route_strip_uses_the_same_badge(self):
        builder = (KE / "builder.js").read_text(encoding="utf-8")
        self.assertIn("u4-wire-pill", builder)
        start = builder.index("function route(")
        body = builder[start: builder.index("\n  }", start)]
        self.assertIn("wirePill(d,n,l)", body, msg="route() must print the jacket badge; the onsite guide renders routes through it")
        onsite = (KE / "index.html").read_text(encoding="utf-8")
        snapshot = json.loads(re.search(r'<script id="ke-issued" type="application/json">(.*?)</script>', onsite, re.DOTALL).group(1))
        for route in snapshot["planned_wire_routes"]:
            if str(route.get("sp", "")).isdigit() and 1 <= int(route["sp"]) <= 9:
                self.assertIn(route.get("jacket_color"), ("Yellow", "White"), msg=f"Onsite snapshot route #{route['sp']} lost its jacket colour")


if __name__ == "__main__":
    unittest.main()
