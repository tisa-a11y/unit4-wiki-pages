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
import os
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
    "renderer interactive plan": KE / "interactive.js",
    "renderer interactive checks": KE / "checks.js",
    "renderer parts (FIELD, OWNER)": KE / "goes.js",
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
        # R14 Interactive Plan: the page loads these renderers (details/wiring/teaching and the R9 workspace stay
        # scanned as public files above, but the page no longer loads them).
        for src in ("artwork.js", "builder.js", "goes.js", "checks.js", "interactive.js", "kelec-human-guide.js"):
            self.assertIn(src, onsite, msg=f"Onsite page no longer loads {src}; update the consumer list")
        self.assertRegex(onsite, r'<script id="ke-guided" type="application/json">\{', msg="Interactive Guided words slot not found")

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


# Rule 3 backend leaks other than crew names: raw Todoist task ids, Todoist links, vendor (store or contractor)
# names and return or delivery note. Holds print as text with no raw id (the pattern main uses for crew
# pages). Scanned as raw text, so data inside <script> blocks and JSON is read too.
BACKEND_LEAK_PATTERNS = (
    # Not \b: an id glued to a snake_case word ("..._verify_<id>") has no word boundary before it.
    ("raw Todoist id", re.compile(r"(?<![A-Za-z0-9])6[A-Za-z0-9]{15}(?![A-Za-z0-9])")),
    ("Todoist link", re.compile(r"todoist\.com", re.IGNORECASE)),
    ("vendor name", re.compile(r"(?<![A-Za-z0-9])(?:Lowe['\u2019]?s|next[ _]hvac)(?![A-Za-z0-9])", re.IGNORECASE)),
    ("return or delivery note", re.compile(
        r"return[_]watch|\breturn[ -](?:by|policy|trip|label)\b|\breturn window\b(?!\.)|\bstore[- ]return"
        r"|\breturns? (?:it |them )?to (?:the )?store|\brestock|\breports? delivered|\bdelivery (?:status|window|date)\b",
        re.IGNORECASE)),
)
# The three consumers the PR 20 review named, then every other kitchen electrical consumer.
BACKEND_LEAK_REQUIRED = ("public plan model", "renderer legacy workspace", "onsite page (compiled DOM + embedded snapshot)")


def backend_leak_hits(text: str) -> list[tuple[str, str]]:
    return [(kind, hit if isinstance(hit, str) else "".join(hit)) for kind, rx in BACKEND_LEAK_PATTERNS for hit in rx.findall(text)]


def scan_backend_leaks(texts: dict[str, str]) -> list[str]:
    """Fail closed: a missing or empty consumer is a violation, and so is any id, link, vendor or return/delivery note."""
    violations = []
    for label in KE_TEXT_CONSUMERS:
        text = texts.get(label)
        if not text:
            violations.append(f"{label}: consumer missing or empty")
            continue
        for kind, hit in backend_leak_hits(text):
            violations.append(f"{label}: {kind} {hit!r}")
    return violations


def _fixtures() -> dict[str, list[str]]:
    """Injected strings, assembled at run time so no forbidden literal sits in this file."""
    task_id = "6" + "".join("hVq3K9xZp2Lm7Rt"[i] for i in range(15))
    store = "Lo" + "we" + "\u2019s"
    contractor = "NE" + "XT" + " " + "HV" + "AC"
    return {
        "raw Todoist id": [f" hold ({task_id}) ", f'"status":"hold_field_verify_{task_id}"'],
        "Todoist link": [" https://app." + "todo" + "ist.com/app/task/" + task_id + " "],
        "vendor name": [f" {store} reports the roll. ", f" {contractor} supplies and terminates. ", " " + "next" + "_" + "hvac" + "_attic "],
        "return or delivery note": [' "return' + '_watch_note": "x" ', " Drywall delivery " + "status: " + "reports" + " delivered. ",
                                             " keep the box inside the return " + "window for now "],
    }


class KitchenElectricalBackendLeakAirlockTests(unittest.TestCase):
    """CLAUDE.md rule 3 on the plan data, the legacy workspace renderer and the onsite page (PR 20 review, blocking 3)."""

    def _texts(self) -> dict[str, str]:
        return {label: (path.read_text(encoding="utf-8") if path.is_file() else "") for label, path in KE_TEXT_CONSUMERS.items()}

    def test_required_consumers_are_declared(self):
        for label in BACKEND_LEAK_REQUIRED:
            self.assertIn(label, KE_TEXT_CONSUMERS)
        self.assertEqual(KE_TEXT_CONSUMERS["public plan model"].name, "kitchen-electrical-plan-data.json")
        self.assertEqual(KE_TEXT_CONSUMERS["renderer legacy workspace"].name, "kitchen-electrical-renderer.js")
        self.assertEqual(KE_TEXT_CONSUMERS["onsite page (compiled DOM + embedded snapshot)"].relative_to(REPO_ROOT).as_posix(), "plans/kitchen-electrical/index.html")

    def test_no_task_id_link_vendor_or_return_note_in_any_consumer(self):
        self.assertEqual(scan_backend_leaks(self._texts()), [])

    def test_plan_model_holds_carry_text_not_ids(self):
        data = json.loads(KE_TEXT_CONSUMERS["public plan model"].read_text(encoding="utf-8"))
        holds = list(data["active_holds"]) + list(data["site_state"]["active_holds"]) + list(data["status_sync"]["active_holds"])
        self.assertTrue(holds, msg="hold lists vanished (fail closed)")
        for hold in holds:
            self.assertTrue(hold.strip(), msg="empty hold")
            self.assertEqual(backend_leak_hits(hold), [], msg=hold)

    def test_backend_leak_mutation_fails_closed_in_every_consumer(self):
        clean = self._texts()
        self.assertEqual(scan_backend_leaks(clean), [], msg="Baseline must be clean before mutating")
        for label in KE_TEXT_CONSUMERS:
            for kind, injections in _fixtures().items():
                for injected in injections:
                    mutated = dict(clean)
                    cut = len(mutated[label]) // 2
                    mutated[label] = mutated[label][:cut] + injected + mutated[label][cut:]
                    found = scan_backend_leaks(mutated)
                    self.assertTrue(any(v.startswith(f"{label}: {kind}") for v in found), msg=f"{kind} injected into {label} was not caught: {injected!r}")
        for label in BACKEND_LEAK_REQUIRED:
            missing = {k: v for k, v in clean.items() if k != label}
            self.assertIn(f"{label}: consumer missing or empty", scan_backend_leaks(missing))
            self.assertIn(f"{label}: consumer missing or empty", scan_backend_leaks(dict(clean, **{label: ""})))
        # A hold restored with its raw id inside the onsite page's embedded snapshot is caught as data.
        label = "onsite page (compiled DOM + embedded snapshot)"
        marker = '<script id="ke-issued" type="application/json">{'
        task_id = _fixtures()["raw Todoist id"][0].strip()[1:-1]
        mutated = dict(clean, **{label: clean[label].replace(marker, marker + '"hold":"side-entry (' + task_id + ')",', 1)})
        self.assertTrue(any(v.startswith(label + ": raw Todoist id") for v in scan_backend_leaks(mutated)))

    def test_hold_bar_prints_the_plan_hold_from_a_scanned_consumer(self):
        # The onsite hold bar (#u4hHoldStrip) prints builder.js guarded() text; both files are scanned consumers above.
        guide = KE_TEXT_CONSUMERS["renderer onsite guide"].read_text(encoding="utf-8")
        self.assertIn("getElementById('u4hHoldStrip')", guide)
        body = guide[guide.index("function holdBar("): guide.index("function draw(")]
        self.assertIn("B.guarded(data,lang)", body, msg="hold bar must print the plan's own hold text")
        self.assertIn("el.hidden=true", body, msg="an empty hold must hide the bar, not leave a blank strip")
        self.assertIn("holdBar();", guide[guide.index("function draw("):])
        builder = KE_TEXT_CONSUMERS["renderer builder"].read_text(encoding="utf-8")
        start = builder.index("function guarded(")
        self.assertEqual(backend_leak_hits(builder[start: builder.index("\n  }", start)]), [])

    def test_harmless_code_is_not_a_false_positive(self):
        # JavaScript that merely looks similar must stay clean, or the gate would be switched off in anger.
        for benign in ("return window.KitchenComparisonSeed;", "String(x).toLowerCase()", '"target_delivery_date": "2026-11-21"', "returned to zero"):
            self.assertEqual(backend_leak_hits(benign), [], msg=benign)


class KitchenElectricalCableJacketBadgeTests(unittest.TestCase):
    """R9 printed the cable jacket colour inline on every route (wire badges). R10 dropped them; this restores the requirement."""

    # English-first rule (plan-producer skill, section 1, rule 6): Spanish editions are made only on the
    # owner's publish go, so while a plan is iterated the Spanish files are stale by design and are not
    # audited against the current plan data. Set UNIT4_PUBLISH=1 when publishing to audit them as well.
    ENGLISH_EDITIONS = {"builder-en.html": "en", "diy-en.html": "en"}
    SPANISH_EDITIONS = {"builder-es.html": "es", "diy-es.html": "es"}
    EDITIONS = {**ENGLISH_EDITIONS, **(SPANISH_EDITIONS if os.environ.get("UNIT4_PUBLISH") == "1" else {})}
    WORD = {"en": {"Yellow": "Yellow", "White": "White"}, "es": {"Yellow": "Amarillo", "White": "Blanco"}}
    PILL_RE = re.compile(r'<span class="u4-wire-pill (wire-yellow|wire-white)" data-circuit="(\d+)" data-jacket="(yellow|white)">([^<]*)</span>')
    ROUTE_RE = re.compile(r'<div class="route"[^>]*>(.*?)</div>', re.DOTALL)

    def _routes(self):
        data = json.loads((REPO_ROOT / "content" / "data" / "kitchen-electrical-plan-data.json").read_text(encoding="utf-8"))
        return {int(r["sp"]): r for r in data["planned_wire_routes"] if str(r.get("sp", "")).isdigit() and 1 <= int(r["sp"]) <= 9}

    def audit(self, html: str, lang: str) -> list[str]:
        problems, routes, seen = [], self._routes(), set()
        # R14 groups the plan by crew go: routes are printed in cable tables and the panel schedule
        # (Builder) and in a cable key (Guided), not in per-circuit route strips. Every badge is still
        # checked against the plan data, and every circuit must carry one.
        for css, circuit, jacket, text in self.PILL_RE.findall(html):
            n = int(circuit)
            seen.add(n)
            route = routes[n]
            gauge = route["wire_gauge_awg"]
            expected = "Yellow" if gauge.startswith("12") else "White"
            if jacket != expected.lower() or expected != route["jacket_color"] or css != "wire-" + expected.lower():
                problems.append(f"#{n}: badge colour {jacket}/{css} does not match {gauge} ({route['jacket_color']})")
            if self.WORD[lang][expected].lower() not in text.lower() or gauge not in text:  # Spanish writes the colour lowercase after the noun: 'Cable amarillo'
                problems.append(f"#{n}: badge text {text!r} does not print the colour word and gauge")
        for n in sorted(routes):
            if n not in seen:
                problems.append(f"#{n}: no cable jacket badge")
        if len(self.PILL_RE.findall(html)) < len(routes):
            problems.append(f"fewer than {len(routes)} cable jacket badges")
        return problems

    def test_every_edition_prints_the_jacket_colour_on_every_route(self):
        for name, lang in self.EDITIONS.items():
            html = (KE / name).read_text(encoding="utf-8")
            self.assertEqual(self.audit(html, lang), [], msg=name)

    def test_badge_audit_fails_closed(self):
        html = (KE / "builder-en.html").read_text(encoding="utf-8")
        stripped = self.PILL_RE.sub("", html)
        self.assertTrue(any("no cable jacket badge" in p for p in self.audit(stripped, "en")))
        wrong = html.replace('class="u4-wire-pill wire-white" data-circuit="8" data-jacket="white"', 'class="u4-wire-pill wire-yellow" data-circuit="8" data-jacket="yellow"')
        self.assertNotEqual(wrong, html)
        self.assertTrue(any(p.startswith("#8: badge colour") for p in self.audit(wrong, "en")))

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


GO_JARGON_RE = re.compile(r"\b[Gg]o(?:es)? \d|\b(?:this|the|each|per|its|every|next|one|crew) go\b|\bGo\b")


def printed_text(html: str) -> str:
    html = re.sub(r"<style.*?</style>|<script.*?</script>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


class KitchenElectricalNoGoJargonTests(unittest.TestCase):
    """Tisa, 2026-12-08: plans say "Part N", never "Go N"; "go" is internal jargon and must not print."""

    def _pages(self):
        pages = [KE / "builder-en.html", KE / "diy-en.html", KE / "builder-es.html", KE / "diy-es.html", KE / "index.html"]
        pages += sorted((KE / "packets").glob("*.html"))
        return pages

    @staticmethod
    def interactive_words() -> str:
        """Everything the Interactive Plan can print: its own UI strings (interactive.js string literals), the
        Guided words it copies (#ke-guided) and the FIELD/OWNER words with their Spanish (goes.js literals).
        The browser test tests/test_kitchen_electrical_interactive.py scans the rendered parts as well."""
        out = []
        for name in ("interactive.js", "goes.js"):
            src = (KE / name).read_text(encoding="utf-8")
            out += [m.group(1) for m in re.finditer(r"'((?:[^'\\\n]|\\.){3,})'", src)]
        html = (KE / "index.html").read_text(encoding="utf-8")
        slot = re.search(r'<script id="ke-guided" type="application/json">(.*?)</script>', html, re.S).group(1)
        def walk(node):
            if isinstance(node, str):
                out.append(node)
            elif isinstance(node, dict):
                for v in node.values():
                    walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)
        walk(json.loads(slot))
        return "\n".join(out)

    def test_no_printed_go_jargon(self):
        for page in self._pages():
            hits = [m.group(0) for m in GO_JARGON_RE.finditer(printed_text(page.read_text(encoding="utf-8")))]
            self.assertEqual(hits, [], msg=f"{page.name} prints internal 'go' wording: {hits[:5]}")

    def test_interactive_plan_prints_part_never_go(self):
        words = self.interactive_words()
        self.assertIn("Part", words)
        self.assertIn("Parte", words)
        hits = sorted({m.group(0) for m in GO_JARGON_RE.finditer(words)})
        self.assertEqual(hits, [], msg=f"Interactive Plan words carry internal 'go' wording: {hits[:5]}")
        # Fail closed: a 'Go N' string added to the UI words is caught.
        self.assertTrue(GO_JARGON_RE.search(words + "\nGo 4 · West range wall"))

    def test_go_jargon_check_fails_closed(self):
        for bad in ("<h1>Go 4 · West range wall</h1>", "<p>Check before go 6.</p>", "<li>in this go</li>"):
            self.assertTrue(GO_JARGON_RE.search(printed_text(bad)), msg=bad)
        for ok in ("<p>the cables go in either way</p>", '<section id="go4-boxes">Part 4</section>', "<script>const go=4</script>"):
            self.assertIsNone(GO_JARGON_RE.search(printed_text(ok)), msg=ok)


if __name__ == "__main__":
    unittest.main()
