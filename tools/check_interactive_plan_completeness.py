#!/usr/bin/env python3
"""Deterministic Completeness, Data-Accuracy, Orientation & Live-Refresh Validator
for Unit 4 Interactive Guided Plans (`check_interactive_plan_completeness.py`).

Validates:
  1. Zero-leak & canon hygiene (zero '$' currency amounts, zero retired 'D04'
     subpanel codes, zero Private Drive folder IDs, zero leaked backend plumbing
     phrases in default visible HTML).
  2. 3-Layer Guided Plan Rules (`forbid_crew_and_dates`, `forbid_bulk_master_plans`,
     `require_inline_wire_specs`): zero hardcoded crew names ('Ervin', 'Joel',
     'Alex', 'Wilma') or volatile shift dates inside plans, zero multi-trade
     'Master Plan' lumping, and explicit inline wire gauge + jacket color on
     electrical routes ('YELLOW 12/2' / 'WHITE 14/2').
  3. Cold-start Guide + Plan DOM structure (5-slot crew card `[data-crew-slot=
     "where|grab|actions|guard|check"]`, `>= 3` checkable actions, visible `<svg>`,
     and One-Tap `↻ Refresh` / `?live_refresh=1` hook when `--require-*` flags set).
  4. Canonical JSON seed accuracy (`base_rev`/`revision`, `status_sync` +
     `active_holds` linkage to `STATUS-NOW.md`, `measure_boundary` 7-value enum,
     continuous `dimension_chains` arithmetic within `1/16"`, True Interior
     Face-On Right-Hand wall orientation, and orthogonal wire/pipe/duct polylines
     with zero diagonal crow-flies segments).

Python 3.9+ standard library only.
"""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

ALLOWED_MEASURE_BOUNDARIES = frozenset({
    "wall_to_wall",
    "to_outer_casing",
    "to_casing_edge",
    "clear_between_casings",
    "rough_opening",
    "aff",
    "subfloor",
})

EXPECTED_FACE_ON_EDGES: Dict[str, Tuple[str, str]] = {
    "east": ("north", "south"),
    "north": ("west", "east"),
    "west": ("south", "north"),
    "south": ("east", "west"),
}

CREW_SLOTS: Tuple[str, ...] = ("where", "grab", "actions", "guard", "check")

CURRENCY_RE = re.compile(r"\$\s*\d")
RETIRED_D04_RE = re.compile(r"\bD04\b")
PRIVATE_ID_RE = re.compile(r"1SPCSXyofn6o8HRDL4doY4w71ja4UGhhC")
VISIBLE_PLUMBING_RE = re.compile(
    r"\b(?:Tailnet Live|Off-tailnet|EOD Review|K_S4_BASELINE|Download JSON)\b",
    re.IGNORECASE,
)
OFF_TAILNET_RE = re.compile(r"\boff-tailnet\b", re.IGNORECASE)
GARBLED_SCRUB_RE = re.compile(
    r"\bcrew\s+Speer\b"
    r"|\bscheduled\s+(?:date|window|phase)\s+(?:per\s+scheduled|&\s*scheduled|day\s+debrief|to\s+\*{0,2}scheduled)"
    r"|\bassigned\s+installer[A-Za-z]+"
    r"|[A-Za-z]+assigned\s+installer\b",
    re.IGNORECASE,
)
HARDCODED_CREW_RE = re.compile(r"\b(?:Ervin|Joel|Alex|Wilma)\b")
PLAN_HARDCODED_CREW_RE = re.compile(r"\b(?:John|Ervin|Joel|Alex|Wilma)\b")
VOLATILE_SHIFT_DATE_RE = re.compile(
    r"\b(?:Mon(?:day)?|Tue(?:sday)?|Wed(?:nesday)?|Thu(?:rsday)?|Fri(?:day)?)\s*,?\s*"
    r"(?:Nov(?:ember)?|Dec(?:ember)?)\s+\d{1,2}\b",
    re.IGNORECASE,
)
PLAN_WEEKDAY_RE = re.compile(
    r"\b(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday|"
    r"lunes|martes|miércoles|miercoles|jueves|viernes|sábado|sabado|domingo)\b",
    re.IGNORECASE,
)
# Crew/date rule scope (root R2 context-fidelity contract 928e9d79; Home PR11 code review R1, F1).
# The rule detects crew names and shift dates that a plan AUTHORS as an assignment or a schedule. It is bound to
# schema and surface roles, never to words near a date or to a leaf named who/date: recorded facts, holds, decisions,
# measurement sources and issue stamps are not assignments, so "Drywall delivered Tue, Dec 1; Ervin & Joel are NOT
# doing tile" stays. Text outside those roles is not machine-classified; the report says so (coverage notes).
ASSIGNMENT_FIELDS = frozenset({
    "owner", "assignee", "assignees", "assigned_to", "crew", "crew_lead", "installer", "installer_assignment",
    "lead_owner_on_site",
})
SCHEDULE_FIELDS = frozenset({"scheduled_date", "scheduled_for", "shift", "shift_date", "start_date", "due_date"})
# Authored action records in a seed. Inside a record only its instruction fields are crew-facing instructions; its
# guard, hold, check, title and context fields carry facts and constraints (a recorded negative decision, a dated
# delivery) and are not read as assignments. Explicit assignment/schedule fields keep their role anywhere.
ACTION_RECORD_PATHS = (
    re.compile(r"^cold_start_playbook\.steps\[\d+\]$"),
    re.compile(r"^steps_8_phase\[\d+\]$"),
)
INSTRUCTION_TEXT_PATHS = (re.compile(r"^cold_start_playbook\.where_to_start_(?:en|es|ru)$"),)
INSTRUCTION_FIELDS = frozenset({
    "text", "instruction", "instructions", "actions", "where", "grab", "steps", "steps_en", "steps_es", "steps_ru",
})
DERIVED_SEED_KEYS = frozenset({"site_state", "status_sync"})
PROVENANCE_KEYS = frozenset({"source", "sources", "provenance", "evidence", "history", "revision_history"})
ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
# Plan files: the crew-facing instruction surface is the static 5-slot crew card's where/grab/actions slots (guard and
# check slots carry holds and verification facts); explicit assignment/schedule properties are structured. Both are
# matched by role (element attribute / property name), not by nearby words. Slots are read from plan HTML files with
# a nesting-aware parser, so a nested element's close does not end the slot.
INSTRUCTION_SLOTS = frozenset({"where", "grab", "actions"})
_PLAN_ROLE_NAMES = "|".join(sorted(ASSIGNMENT_FIELDS | SCHEDULE_FIELDS, key=len, reverse=True))
PLAN_ROLE_PROP_RE = re.compile(
    r"""(?:\b(?P<k>""" + _PLAN_ROLE_NAMES + r""")["']?\s*[:=]\s*"""
    r"""|\bdata-(?P<a>owner|assignee|crew|installer|scheduled-date|shift-date|start-date|due-date)\s*=\s*)"""
    r"""(?P<q>["'`])(?P<v>[^"'`]*)(?P=q)"""
)
CREW_DATE_COVERAGE_PLAN = (
    "crew/date rule (plan files): machine-checked = the where/grab/actions data-crew-slot elements of plan HTML files "
    "and explicit assignment/schedule properties; guard/check slots and other plan text (labels, notes, provenance, "
    "script-built text) are not machine-classified and need content review"
)
CREW_DATE_COVERAGE_SEED = (
    "crew/date rule (seed JSON): machine-checked = assignment/schedule fields and the instruction fields of authored "
    "action records (cold_start_playbook steps and where_to_start, steps_8_phase: actions/instruction/text/where/grab/"
    "steps_*); guard/check/hold/title/context fields, holds, decisions, measurements, sources and the derived "
    "site_state/status_sync are not machine-classified"
)


def _role_strings(node: Any, path: str, role: str) -> List[Tuple[str, str, str]]:
    """(role, path, text) for checked strings under a node. Provenance subtrees are skipped; an assignment/schedule
    field takes its own role; an instruction field inside a record becomes 'action'; anything else inherits the
    current role, and strings with no role are not checked."""
    if isinstance(node, str):
        return [(role, path, node)] if role else []
    if isinstance(node, Mapping):
        out: List[Tuple[str, str, str]] = []
        for k, v in node.items():
            k = str(k)
            if k in PROVENANCE_KEYS:
                continue
            sub_role = ("schedule" if k in SCHEDULE_FIELDS else "assignment" if k in ASSIGNMENT_FIELDS
                        else "action" if k in INSTRUCTION_FIELDS and not role else role)
            out.extend(_role_strings(v, f"{path}.{k}", sub_role))
        return out
    if isinstance(node, list):
        return [x for i, v in enumerate(node) for x in _role_strings(v, f"{path}[{i}]", role)]
    return []


def _seed_crew_date_targets(node: Any, path: str = "") -> List[Tuple[str, str, str]]:
    """(role, path, text) for assignment/schedule fields and the instruction fields of authored action records."""
    out: List[Tuple[str, str, str]] = []
    if isinstance(node, Mapping):
        for k, v in node.items():
            k = str(k)
            if (not path and k in DERIVED_SEED_KEYS) or k in PROVENANCE_KEYS:
                continue
            sub = f"{path}.{k}" if path else k
            if k in SCHEDULE_FIELDS or k in ASSIGNMENT_FIELDS:
                out.extend(_role_strings(v, sub, "schedule" if k in SCHEDULE_FIELDS else "assignment"))
            elif any(r.match(sub) for r in INSTRUCTION_TEXT_PATHS):
                out.extend(_role_strings(v, sub, "action"))
            else:
                out.extend(_seed_crew_date_targets(v, sub))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            sub = f"{path}[{i}]"
            if any(r.match(sub) for r in ACTION_RECORD_PATHS):
                out.extend(_role_strings(v, sub, ""))
            else:
                out.extend(_seed_crew_date_targets(v, sub))
    return out


_VOID_TAGS = frozenset({"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source",
                        "track", "wbr"})


class _CrewSlotExtractor(HTMLParser):
    """Collects the full text of each data-crew-slot element, closing it at its matching end tag."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: List[Tuple[str, Optional[str]]] = []
        self.slots: List[Tuple[str, List[str]]] = []
        self._open: List[int] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        if tag in _VOID_TAGS:
            return
        self.handle_data(" ")
        slot = dict(attrs).get("data-crew-slot")
        self.stack.append((tag, slot))
        if slot is not None:
            self.slots.append((slot.strip().lower(), []))
            self._open.append(len(self.slots) - 1)

    def handle_endtag(self, tag: str) -> None:
        if not any(t == tag for t, _ in self.stack):
            return
        self.handle_data(" ")
        while self.stack:
            t, slot = self.stack.pop()
            if slot is not None:
                self._open.pop()
            if t == tag:
                break

    def handle_data(self, data: str) -> None:
        for i in self._open:
            self.slots[i][1].append(data)


def _plan_crew_date_targets(raw_text: str, *, is_html: bool) -> List[Tuple[str, str]]:
    """(role, text) for instruction crew-slot elements (plan HTML files) and explicit assignment/schedule properties."""
    out: List[Tuple[str, str]] = []
    if is_html:
        parser = _CrewSlotExtractor()
        parser.feed(raw_text)
        parser.close()
        out.extend(("action", " ".join("".join(parts).split())) for slot, parts in parser.slots if slot in INSTRUCTION_SLOTS)
    for m in PLAN_ROLE_PROP_RE.finditer(raw_text):
        name = (m.group("k") or m.group("a") or "").replace("-", "_")
        out.append(("schedule" if name in SCHEDULE_FIELDS else "assignment", m.group("v")))
    return out


JB_TAG_RE = re.compile(r"\bJB-[A-Z0-9-]+\b")
ATTIC_JB_RE = re.compile(r"\bJB-(?:KIT|BATH|SMOKE|LAUNDRY|COMMON)[A-Z0-9-]*\b")
ATTIC_GUARD_RE = re.compile(
    r"(?:\b1\s*[x×]\s*2\b.{0,160}?(?:furring|guard|liston|wood|madera|cable))|attic_cable_guard",
    re.IGNORECASE | re.DOTALL,
)
GUESSED_FURRING_QTY_RE = re.compile(r"\b8\s*(?:strips|tiras|реек|[x×]\s*8\s*ft)\b", re.IGNORECASE)
ELECTRICAL_ATTIC_PLAN_SLUGS = frozenset({
    "kitchen-electrical",
    "bathroom-electrical",
    "dining-subpanel",
    "whole-unit-electrical",
})
BULK_MASTER_PLAN_RE = re.compile(
    r"\b(?:Bathroom|Whole[- ]Unit|Complete)\s+(?:Electrical\s+)?Master\s+(?:Plan|Sheets)\b",
    re.IGNORECASE,
)
WIRE_GAUGE_RE = re.compile(r"\b(?:14/2|14/3|12/2|12/3|10/2|10/3|8/3|6/3|#4|#3)\b", re.IGNORECASE)
WIRE_COLOR_RE = re.compile(
    r"\b(?:yellow|white|black|orange|red|amarillo|blanco|negro|naranja|rojo)\b",
    re.IGNORECASE,
)
SCRIPT_OR_STYLE_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.IGNORECASE | re.DOTALL)
HIDDEN_PRINT_RE = re.compile(
    r"<(?:section|div)\b[^>]*\bid=['\"](?:u4PrintRoot|blueprint-sheet-shell)['\"][^>]*>.*?</(?:section|div)>",
    re.IGNORECASE | re.DOTALL,
)
TAG_RE = re.compile(r"<[^>]+>")
ORTH_POLYLINE_RE = re.compile(
    r"<polyline\b[^>]*class=['\"][^'\"]*\bu4-orth-route\b[^'\"]*['\"][^>]*>",
    re.IGNORECASE,
)
POINTS_ATTR_RE = re.compile(r"\bpoints=['\"]([^'\"]+)['\"]", re.IGNORECASE)
SLOT_BLOCK_RE_TEMPLATE = (
    r"<(?P<tag>[a-z0-9]+)\b[^>]*\bdata-crew-slot=['\"]{slot}['\"][^>]*>(?P<inner>.*?)</(?P=tag)>"
)
CHECK_ROW_RE = re.compile(r"\bclass=['\"][^'\"]*\b(?:u4h-check-row|u4b-check)\b[^'\"]*['\"]")


def _strip_tags(fragment: str) -> str:
    return re.sub(r"\s+", " ", TAG_RE.sub(" ", fragment)).strip()


def _check_orthogonal_points(
    pts: Sequence[Tuple[float, float]],
    label: str,
    errors: List[str],
    tol: float = 0.6,
) -> None:
    for idx in range(1, len(pts)):
        dx = abs(pts[idx][0] - pts[idx - 1][0])
        dy = abs(pts[idx][1] - pts[idx - 1][1])
        if dx > tol and dy > tol:
            errors.append(
                f"{label}: non-orthogonal diagonal route segment #{idx} "
                f"(dx={dx:.2f}, dy={dy:.2f}); draw orthogonal stud-bore / joist-bay runs only"
            )


def _scan_text_hygiene(
    raw_text: str,
    visible_text: str,
    label: str,
    errors: List[str],
    *,
    forbid_crew_and_dates: bool = False,
    forbid_bulk_master_plans: bool = False,
    is_plan_dir_file: bool = False,
) -> None:
    if CURRENCY_RE.search(raw_text):
        errors.append(f"{label}: contains forbidden '$' currency figure on crew/public surface")
    if RETIRED_D04_RE.search(raw_text):
        errors.append(
            f"{label}: contains retired subpanel label 'D04' (use 'Subpanel' / 'Subtablero')"
        )
    if PRIVATE_ID_RE.search(raw_text):
        errors.append(f"{label}: contains restricted Private Drive folder ID leak")
    m_plumb = VISIBLE_PLUMBING_RE.search(visible_text)
    if m_plumb:
        errors.append(
            f"{label}: visible HTML leaks backend plumbing token {m_plumb.group(0)!r}"
        )
    m_off = OFF_TAILNET_RE.search(raw_text)
    if m_off:
        errors.append(
            f"{label}: leaks forbidden plumbing label {m_off.group(0)!r} (use 'Offline')"
        )
    m_garb = GARBLED_SCRUB_RE.search(raw_text)
    if m_garb:
        errors.append(
            f"{label}: contains garbled regex-scrub prose {m_garb.group(0)!r} (write clean human English/Spanish instead of mechanical word replacement)"
        )
    scan_target = visible_text if visible_text else raw_text
    if forbid_crew_and_dates and is_plan_dir_file:
        for role, txt in _plan_crew_date_targets(raw_text, is_html=label.lower().endswith((".html", ".htm"))):
            m_crew = PLAN_HARDCODED_CREW_RE.search(txt)
            if m_crew:
                errors.append(
                    f"{label}: {role} text hardcodes crew name {m_crew.group(0)!r} inside plan (state physical steps & prerequisites only)"
                )
            m_date = VOLATILE_SHIFT_DATE_RE.search(txt) or (ISO_DATE_RE.search(txt) if role == "schedule" else None)
            if m_date:
                errors.append(
                    f"{label}: {role} text hardcodes shift date {m_date.group(0)!r} inside plan (keep volatile schedule dates out of plans)"
                )
            m_day = PLAN_WEEKDAY_RE.search(txt)
            if m_day:
                errors.append(
                    f"{label}: {role} text hardcodes volatile weekday {m_day.group(0)!r} inside plan (use 'on site' / 'en obra')"
                )
    if forbid_bulk_master_plans:
        m_master = BULK_MASTER_PLAN_RE.search(scan_target)
        if m_master:
            errors.append(
                f"{label}: uses banned multi-trade/cross-room Master Plan title {m_master.group(0)!r} (use One Room, One Trade focused guides)"
            )


def _validate_plan_dir(
    plan_dir: Path,
    *,
    require_5slot: bool,
    require_live_refresh: bool,
    forbid_crew_and_dates: bool,
    forbid_bulk_master_plans: bool,
    errors: List[str],
    warnings: List[str],
) -> Dict[str, Any]:
    info: Dict[str, Any] = {"path": str(plan_dir), "files_scanned": 0}
    if forbid_crew_and_dates:
        info["crew_date_scope"] = CREW_DATE_COVERAGE_PLAN
    if not plan_dir.is_dir():
        errors.append(f"plan_dir does not exist or is not a directory: {plan_dir}")
        return info

    index_html = plan_dir / "index.html"
    if not index_html.is_file():
        errors.append(f"{plan_dir}: missing required index.html")
        return info

    combined_code = []
    for fpath in sorted(plan_dir.iterdir()):
        if fpath.is_file() and fpath.suffix.lower() in {".html", ".js", ".css", ".md"}:
            txt = fpath.read_text(encoding="utf-8")
            if fpath.suffix.lower() in {".html", ".js", ".css"}:
                combined_code.append(txt)
            info["files_scanned"] += 1
            if fpath.name == "index.html":
                vis = SCRIPT_OR_STYLE_RE.sub(" ", txt)
                vis = HIDDEN_PRINT_RE.sub(" ", vis)
                vis_plain = _strip_tags(vis)
                _scan_text_hygiene(
                    txt,
                    vis_plain,
                    str(fpath),
                    errors,
                    forbid_crew_and_dates=forbid_crew_and_dates,
                    forbid_bulk_master_plans=forbid_bulk_master_plans,
                    is_plan_dir_file=True,
                )
            else:
                _scan_text_hygiene(
                    txt,
                    "",
                    str(fpath),
                    errors,
                    forbid_crew_and_dates=forbid_crew_and_dates,
                    forbid_bulk_master_plans=forbid_bulk_master_plans,
                    is_plan_dir_file=True,
                )

    joined_bundle = "\n".join(combined_code)
    html_text = index_html.read_text(encoding="utf-8")

    if "<svg" not in joined_bundle.lower():
        errors.append(f"{plan_dir}: missing programmatic <svg> diagram")

    for poly_m in ORTH_POLYLINE_RE.finditer(joined_bundle):
        tag_txt = poly_m.group(0)
        pts_m = POINTS_ATTR_RE.search(tag_txt)
        if not pts_m:
            continue
        parsed_pts: List[Tuple[float, float]] = []
        for tok in pts_m.group(1).strip().split():
            parts = tok.split(",")
            if len(parts) == 2:
                try:
                    parsed_pts.append((float(parts[0]), float(parts[1])))
                except ValueError:
                    continue
        _check_orthogonal_points(parsed_pts, f"{plan_dir.name} polyline.u4-orth-route", errors)

    missing_slots: List[str] = []
    for slot in CREW_SLOTS:
        pat = re.compile(SLOT_BLOCK_RE_TEMPLATE.format(slot=re.escape(slot)), re.IGNORECASE | re.DOTALL)
        m_slot = pat.search(html_text)
        if m_slot:
            inner_txt = _strip_tags(m_slot.group("inner"))
            if len(inner_txt) < 15:
                msg = f"{plan_dir.name}: [data-crew-slot='{slot}'] text is too short (<15 chars)"
                (errors if require_5slot else warnings).append(msg)
        elif f'data-crew-slot="{slot}"' not in joined_bundle and f"data-crew-slot='{slot}'" not in joined_bundle:
            missing_slots.append(slot)

    if missing_slots:
        msg = f"{plan_dir.name}: missing 5-slot crew card marker(s) data-crew-slot={missing_slots}"
        (errors if require_5slot else warnings).append(msg)

    if require_5slot and not CHECK_ROW_RE.search(joined_bundle):
        errors.append(f"{plan_dir.name}: missing checkable action rows (.u4h-check-row / .u4b-check)")

    has_refresh_hook = (
        "live_refresh=1" in joined_bundle
        or "data-u4-refresh" in joined_bundle
        or "u4hRefreshBtn" in joined_bundle
    )
    if not has_refresh_hook:
        msg = f"{plan_dir.name}: missing One-Tap Refresh hook (live_refresh=1 / #u4hRefreshBtn / data-u4-refresh)"
        (errors if require_live_refresh else warnings).append(msg)

    info["has_live_refresh"] = has_refresh_hook
    info["missing_crew_slots"] = missing_slots
    return info


def _validate_seed_json(
    seed_path: Path,
    *,
    require_status_sync: bool,
    forbid_crew_and_dates: bool,
    forbid_bulk_master_plans: bool,
    require_inline_wire_specs: bool,
    errors: List[str],
    warnings: List[str],
) -> Dict[str, Any]:
    info: Dict[str, Any] = {"path": str(seed_path)}
    if not seed_path.is_file():
        errors.append(f"seed_json does not exist: {seed_path}")
        return info

    raw = seed_path.read_text(encoding="utf-8")
    # Every other hygiene check still reads the whole seed; the crew/date rule is scoped below.
    _scan_text_hygiene(
        raw,
        "",
        str(seed_path),
        errors,
        forbid_crew_and_dates=False,
        forbid_bulk_master_plans=forbid_bulk_master_plans,
    )

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"{seed_path}: invalid JSON ({exc})")
        return info

    if not isinstance(data, Mapping):
        errors.append(f"{seed_path}: root JSON value must be an object")
        return info

    if forbid_crew_and_dates:
        info["crew_date_scope"] = CREW_DATE_COVERAGE_SEED
        for role, fpath, txt in _seed_crew_date_targets(data):
            m_crew = HARDCODED_CREW_RE.search(txt)
            if m_crew:
                errors.append(
                    f"{seed_path}: {fpath} ({role}) assigns crew name {m_crew.group(0)!r} in an authored plan field (state physical steps & prerequisites only)"
                )
            m_date = VOLATILE_SHIFT_DATE_RE.search(txt) or (ISO_DATE_RE.search(txt) if role == "schedule" else None)
            if m_date:
                errors.append(
                    f"{seed_path}: {fpath} ({role}) schedules shift date {m_date.group(0)!r} in an authored plan field (keep volatile schedule dates out of plans)"
                )

    rev = data.get("base_rev") or data.get("revision") or data.get("schema_version")
    if not rev:
        errors.append(f"{seed_path.name}: missing 'base_rev' or 'revision' stamp")
    info["revision"] = rev

    has_status_sync = isinstance(data.get("status_sync"), Mapping) or isinstance(data.get("site_state"), Mapping)
    has_active_holds = isinstance(data.get("active_holds"), list) or isinstance(data.get("holds"), list)
    if not has_status_sync:
        msg = f"{seed_path.name}: missing 'status_sync' / 'site_state' linkage to STATUS-NOW.md"
        (errors if require_status_sync else warnings).append(msg)
    if not has_active_holds:
        msg = f"{seed_path.name}: missing 'active_holds' list for Step 1 hold banners"
        (errors if require_status_sync else warnings).append(msg)

    def _walk_boundaries(node: Any, path_prefix: str) -> None:
        if isinstance(node, Mapping):
            if "measure_boundary" in node:
                mb = str(node["measure_boundary"]).strip()
                if mb not in ALLOWED_MEASURE_BOUNDARIES:
                    errors.append(
                        f"{seed_path.name} ({path_prefix}.measure_boundary): invalid value {mb!r}; "
                        f"expected one of {sorted(ALLOWED_MEASURE_BOUNDARIES)}"
                    )
            for k, v in node.items():
                _walk_boundaries(v, f"{path_prefix}.{k}")
        elif isinstance(node, list):
            for i, item in enumerate(node):
                _walk_boundaries(item, f"{path_prefix}[{i}]")

    _walk_boundaries(data, "$")

    def _walk_multilingual_jb_parity(node: Any, path_prefix: str) -> None:
        if isinstance(node, Mapping):
            if isinstance(node.get("en"), str):
                en_jbs = set(JB_TAG_RE.findall(node["en"]))
                if len(en_jbs) >= 2:
                    for lang_k in ("es", "ru"):
                        lval = node.get(lang_k)
                        if isinstance(lval, str):
                            loc_jbs = set(JB_TAG_RE.findall(lval))
                            if loc_jbs and loc_jbs != en_jbs:
                                missing_jb = sorted(en_jbs - loc_jbs)
                                extra_jb = sorted(loc_jbs - en_jbs)
                                errors.append(
                                    f"{seed_path.name} ({path_prefix}.{lang_k}): multilingual JB-* enumeration drift "
                                    f"vs en (missing={missing_jb}, extra={extra_jb})"
                                )
            for k, v in node.items():
                _walk_multilingual_jb_parity(v, f"{path_prefix}.{k}")
        elif isinstance(node, list):
            for i, item in enumerate(node):
                _walk_multilingual_jb_parity(item, f"{path_prefix}[{i}]")

    _walk_multilingual_jb_parity(data, "$")

    chains = data.get("dimension_chains")
    if isinstance(chains, list):
        for idx, ch in enumerate(chains):
            if not isinstance(ch, Mapping):
                continue
            overall = ch.get("overall_in")
            segs = ch.get("segments_in")
            if isinstance(overall, (int, float)) and isinstance(segs, list) and segs:
                if all(isinstance(x, (int, float)) for x in segs):
                    total = float(sum(segs))
                    if abs(total - float(overall)) > 0.0625:
                        errors.append(
                            f"{seed_path.name} dimension_chains[{idx}] ({ch.get('wall', '?')}): "
                            f"segments sum to {total:.4f} in != overall_in {float(overall):.4f} in (> 1/16 in tolerance)"
                        )

    orientations = data.get("wall_orientations")
    if isinstance(orientations, list):
        for idx, item in enumerate(orientations):
            if not isinstance(item, Mapping):
                continue
            wall = str(item.get("wall", "")).strip().lower()
            left_edge = str(item.get("left_edge", "")).strip().lower()
            right_edge = str(item.get("right_edge", "")).strip().lower()
            if wall in EXPECTED_FACE_ON_EDGES:
                exp_left, exp_right = EXPECTED_FACE_ON_EDGES[wall]
                if (left_edge, right_edge) != (exp_left, exp_right):
                    errors.append(
                        f"{seed_path.name} wall_orientations[{idx}]: interior Face-On {wall.title()} wall "
                        f"must have Left={exp_left.title()}, Right={exp_right.title()} "
                        f"(got Left={left_edge.title()!r}, Right={right_edge.title()!r})"
                    )

    routes = data.get("planned_wire_routes") or data.get("orthogonal_routes")
    if isinstance(routes, list):
        for idx, rt in enumerate(routes):
            if isinstance(rt, Mapping):
                if isinstance(rt.get("points"), list):
                    pts: List[Tuple[float, float]] = []
                    for pt in rt["points"]:
                        if isinstance(pt, (list, tuple)) and len(pt) == 2:
                            try:
                                pts.append((float(pt[0]), float(pt[1])))
                            except (TypeError, ValueError):
                                continue
                    _check_orthogonal_points(
                        pts,
                        f"{seed_path.name} route[{rt.get('id', idx)}]",
                        errors,
                    )
                if require_inline_wire_specs:
                    rt_blob = json.dumps(rt)
                    if not (WIRE_GAUGE_RE.search(rt_blob) and WIRE_COLOR_RE.search(rt_blob)):
                        errors.append(
                            f"{seed_path.name} route[{rt.get('id', idx)}]: missing inline wire gauge & jacket color "
                            f"(e.g. 'YELLOW 12/2' or 'WHITE 14/2') required while executing the run"
                        )

    return info


def validate_plan_bundle(
    *,
    plan_dir: Optional[Path] = None,
    seed_json: Optional[Path] = None,
    require_5slot: bool = False,
    require_status_sync: bool = False,
    require_live_refresh: bool = False,
    forbid_crew_and_dates: bool = False,
    forbid_bulk_master_plans: bool = False,
    require_inline_wire_specs: bool = False,
    require_attic_cable_guards: bool = False,
    strict_warnings: bool = False,
) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    plan_report: Optional[Dict[str, Any]] = None
    seed_report: Optional[Dict[str, Any]] = None

    if plan_dir is None and seed_json is None:
        errors.append("At least one of plan_dir or seed_json must be provided")

    if plan_dir is not None:
        plan_report = _validate_plan_dir(
            Path(plan_dir),
            require_5slot=require_5slot,
            require_live_refresh=require_live_refresh,
            forbid_crew_and_dates=forbid_crew_and_dates,
            forbid_bulk_master_plans=forbid_bulk_master_plans,
            errors=errors,
            warnings=warnings,
        )

    if seed_json is not None:
        seed_report = _validate_seed_json(
            Path(seed_json),
            require_status_sync=require_status_sync,
            forbid_crew_and_dates=forbid_crew_and_dates,
            forbid_bulk_master_plans=forbid_bulk_master_plans,
            require_inline_wire_specs=require_inline_wire_specs,
            errors=errors,
            warnings=warnings,
        )

    if plan_dir is not None:
        pdir = Path(plan_dir)
        for fpath in sorted(pdir.glob("*.css")) + sorted(pdir.glob("*.js")):
            ftxt = fpath.read_text(encoding="utf-8", errors="replace")
            for blk in re.findall(r"\{[^{}]{0,400}\}", ftxt):
                if "background: var(--accent)" in blk and re.search(r"color:\s*#fff(?:fff)?\b", blk, re.I):
                    errors.append(f"{fpath.name}: hardcodes white text on background: var(--accent) (2.01:1 contrast in dark mode; use color: var(--panel))")

    # Cross-boundary Attic 1x2 wooden furring cable guard check (CEC 334.23 / 320.23(A))
    attic_chunks: List[str] = []
    plan_slug = Path(plan_dir).name if plan_dir is not None else ""
    if plan_dir is not None and Path(plan_dir).is_dir():
        for fp in sorted(Path(plan_dir).iterdir()):
            if fp.is_file() and fp.suffix.lower() in {".html", ".js", ".md"}:
                attic_chunks.append(fp.read_text(encoding="utf-8", errors="replace"))
    if seed_json is not None and Path(seed_json).is_file():
        attic_chunks.append(Path(seed_json).read_text(encoding="utf-8", errors="replace"))
    attic_haystack = "\n".join(attic_chunks)
    should_check_attic_guards = require_attic_cable_guards or (
        plan_slug in ELECTRICAL_ATTIC_PLAN_SLUGS and bool(ATTIC_JB_RE.search(attic_haystack))
    )
    if should_check_attic_guards and attic_haystack:
        lbl = plan_slug or (Path(seed_json).name if seed_json is not None else "plan_bundle")
        if ATTIC_JB_RE.search(attic_haystack) and not ATTIC_GUARD_RE.search(attic_haystack):
            errors.append(
                f"{lbl}: references Attic splice boxes (JB-*) without Attic 1x2 wooden furring cable guard strips "
                f"(CEC 334.23 / 320.23(A), standing >= cable height, zero roof screws)"
            )
        m_guess = GUESSED_FURRING_QTY_RE.search(attic_haystack)
        if m_guess:
            errors.append(
                f"{lbl}: hardcodes guessed furring-strip quantity {m_guess.group(0)!r}; "
                f"use 'Measure runs' / 'to_measure_verify_stock' unless field-measured"
            )

    if strict_warnings and warnings:
        errors.extend(f"[strict-warning] {w}" for w in warnings)

    return {
        "status": "PASS" if not errors else "FAIL",
        "plan": plan_report,
        "seed": seed_report,
        "errors": errors,
        "warnings": warnings,
        "coverage": [r["crew_date_scope"] for r in (plan_report, seed_report) if r and r.get("crew_date_scope")],
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan-dir", type=Path, default=None, help="Interactive plan directory (plans/<slug>)")
    parser.add_argument("--seed-json", type=Path, default=None, help="Canonical *-plan-data.json seed file")
    parser.add_argument("--require-5slot", action="store_true", help="Require all 5 crew-card slots in HTML/JS")
    parser.add_argument("--require-status-sync", action="store_true", help="Require status_sync + active_holds in JSON")
    parser.add_argument("--require-live-refresh", action="store_true", help="Require live_refresh=1 / refresh button hook")
    parser.add_argument("--forbid-crew-and-dates", action="store_true", help="Reject hardcoded crew names and shift dates")
    parser.add_argument("--forbid-bulk-master-plans", action="store_true", help="Reject multi-trade/cross-room Master Plan titles")
    parser.add_argument("--require-inline-wire-specs", action="store_true", help="Require wire gauge & jacket color on every electrical route")
    parser.add_argument("--require-attic-cable-guards", action="store_true", help="Require 1x2 furring cable guard strips when Attic JB-* boxes are present")
    parser.add_argument("--strict-warnings", action="store_true", help="Promote warnings to errors")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    report = validate_plan_bundle(
        plan_dir=args.plan_dir,
        seed_json=args.seed_json,
        require_5slot=args.require_5slot,
        require_status_sync=args.require_status_sync,
        require_live_refresh=args.require_live_refresh,
        forbid_crew_and_dates=args.forbid_crew_and_dates,
        forbid_bulk_master_plans=args.forbid_bulk_master_plans,
        require_inline_wire_specs=args.require_inline_wire_specs,
        require_attic_cable_guards=args.require_attic_cable_guards,
        strict_warnings=args.strict_warnings,
    )
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        if report["status"] == "PASS":
            print(f"PASS: interactive plan check succeeded ({len(report['warnings'])} warnings).")
            for w in report["warnings"]:
                print(f"  WARN: {w}")
            for note in report["coverage"]:
                print(f"  COVERAGE: {note}")
        else:
            print(f"FAIL: {len(report['errors'])} error(s):", file=sys.stderr)
            for err in report["errors"]:
                print(f"  - {err}", file=sys.stderr)
            for note in report["coverage"]:
                print(f"  COVERAGE: {note}", file=sys.stderr)
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
