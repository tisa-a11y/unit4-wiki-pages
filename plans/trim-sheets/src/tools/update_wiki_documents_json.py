#!/usr/bin/env python3
"""Dual-list all Unit 4 Room Trim Guided Plans and Builder Plans in both their room pages and Walls & Floors.

Updates:
  - content/pages/{living-dining,bedroom,hallway,paint-floors}/documents.json
  - content/data/pdf-files.json
  - content/data/document-dates.json

Defaults to English-only (--en-only) while staged for owner review; pass --include-es at publish time
once the Spanish editions are generated.
"""
from __future__ import annotations

import argparse
import json
import pathlib

ISSUE_DATE = "2026-12-17"


def _make_entries(
    *,
    kind: str,
    stem: str,
    folder: str,
    rev: str,
    pages: int,
    pair_id: str,
    en_room: str,
    es_room: str,
    ru_room: str,
    note_en: str,
    note_es: str,
    note_ru: str,
    include_es: bool,
) -> list[dict]:
    is_guided = kind == "guided"
    langs = [("en", "EN", "English", "inglés", "английский")]
    if include_es:
        langs.append(("es", "ES", "Spanish", "español", "испанский"))

    out = []
    for lang, sfx, lang_en, lang_es, lang_ru in langs:
        fname = f"{stem}_{rev}_{sfx}"
        if is_guided:
            title_en = f"{en_room} Trim — Guided Plan (Rev {rev} · {pages} Parts) · {lang_en}"
            title_es = f"Molduras de {es_room} — Guía Paso a Paso (Rev {rev} · {pages} Partes) · {lang_es}"
            title_ru = f"Молдинги ({ru_room}) — пошаговый план (Rev {rev} · {pages} ч.) · {lang_ru}"
            group_en, group_es, group_ru = "Guided Plans", "Planos guiados", "Пошаговые планы"
            menu_en = f"{en_room} trim — Guided Plan ({rev})"
            menu_es = f"Molduras de {es_room} — guía paso a paso ({rev})"
            menu_ru = f"Молдинги ({ru_room}) — пошаговый план ({rev})"
        else:
            title_en = f"{en_room} Trim — Builder Plan (Rev {rev} · {pages} Pages) · {lang_en}"
            title_es = f"Molduras de {es_room} — Plano de Obra (Rev {rev} · {pages} Páginas) · {lang_es}"
            title_ru = f"Молдинги ({ru_room}) — рабочий план (Rev {rev} · {pages} стр.) · {lang_ru}"
            group_en, group_es, group_ru = "Builder Plans", "Planos de obra", "Рабочие планы"
            menu_en = f"{en_room} trim — Builder Plan ({rev})"
            menu_es = f"Molduras de {es_room} — plano de obra ({rev})"
            menu_ru = f"Молдинги ({ru_room}) — рабочий план ({rev})"

        out.append(
            {
                "title": f"{fname}.pdf",
                "titleEn": title_en,
                "titleEs": title_es,
                "titleRu": title_ru,
                "id": f"{pair_id}-{rev.lower()}-{lang}",
                "path": f"plans/trim-sheets/{folder}/{fname}.pdf",
                "htmlPath": f"plans/trim-sheets/{folder}/{fname}.html",
                "date": ISSUE_DATE,
                "rev": rev,
                "pages": pages,
                "lang": lang,
                "pairId": pair_id,
                "pin": True,
                "groupEn": group_en,
                "groupEs": group_es,
                "groupRu": group_ru,
                "menuTitleEn": menu_en,
                "menuTitleEs": menu_es,
                "menuTitleRu": menu_ru,
                "menuNoteEn": note_en,
                "menuNoteEs": note_es,
                "menuNoteRu": note_ru,
            }
        )
    return out


def build_catalog(include_es: bool) -> tuple[dict[str, list[dict]], list[dict]]:
    lr_g = _make_entries(
        kind="guided",
        stem="Unit4-Living-Room-Trim-Guided-Plan",
        folder="living-room",
        rev="R3",
        pages=5,
        pair_id="u4-living-room-trim-guided-plan",
        en_room="Living Room",
        es_room="Sala",
        ru_room="Гостиная",
        note_en="5 parts in wall build order · fireplace, North & pocket doors · shopping list",
        note_es="5 partes en orden de montaje · chimenea, muro norte, puertas corredizas y compras",
        note_ru="5 частей по порядку монтажа · камин, северная стена, раздвижные двери и список покупок",
        include_es=include_es,
    )
    dr_g = _make_entries(
        kind="guided",
        stem="Unit4-Dining-Room-Trim-Guided-Plan",
        folder="dining-room",
        rev="R3",
        pages=6,
        pair_id="u4-dining-room-trim-guided-plan",
        en_room="Dining Room",
        es_room="Comedor",
        ru_room="Столовая",
        note_en="6 parts in wall build order · built-in buffet, pocket doors, Dining Subpanel hold & shopping list",
        note_es="6 partes en orden de montaje · aparador fijo, puertas corredizas, subtablero y compras",
        note_ru="6 частей по порядку монтажа · встроенный буфет, раздвижные двери, подщиток и покупки",
        include_es=include_es,
    )
    br_g = _make_entries(
        kind="guided",
        stem="Unit4-Bedroom-Trim-Guided-Plan",
        folder="bedroom",
        rev="R4",
        pages=4,
        pair_id="u4-bedroom-trim-guided-plan",
        en_room="Bedroom",
        es_room="Recámara",
        ru_room="Спальня",
        note_en="4 parts · 36\" middle chair rail on headboard & South walls · dark paint prep & shopping list",
        note_es="4 partes · guardasilla central a 36\" en cabecera y muro sur · acabado oscuro y compras",
        note_ru="4 части · средний молдинг 36\" на изголовье и южной стене · тёмная окраска и покупки",
        include_es=include_es,
    )
    hw_g = _make_entries(
        kind="guided",
        stem="Unit4-Hallway-Trim-Guided-Plan",
        folder="hallway",
        rev="R5",
        pages=5,
        pair_id="u4-hallway-trim-guided-plan",
        en_room="Hallway",
        es_room="Pasillo",
        ru_room="Коридор",
        note_en="5 parts · 41\" gallery chair rail & 21\" lower panels across Entry, North & South walls",
        note_es="5 partes · riel de galería a 41\" y paneles bajos de 21\" en entrada, norte y sur",
        note_ru="5 частей · галерейная рейка 41\" и нижние панели 21\" на входной, северной и южной стенах",
        include_es=include_es,
    )

    lr_b = _make_entries(
        kind="builder",
        stem="Unit4-Living-Room-Trim-Plan-Sheets",
        folder="living-room",
        rev="R3",
        pages=17,
        pair_id="u4-living-room-trim-builder-plan",
        en_room="Living Room",
        es_room="Sala",
        ru_room="Гостиная",
        note_en="No chair rail · white color-drench · shared store profile choice across all 4 rooms",
        note_es="Sin guardasilla · acabado blanco · elección de perfil en tienda compartida en los 4 cuartos",
        note_ru="Без среднего молдинга · белая окраска · общий выбор профиля в магазине для 4 комнат",
        include_es=include_es,
    )
    dr_b = _make_entries(
        kind="builder",
        stem="Unit4-Dining-Room-Trim-Plan-Sheets",
        folder="dining-room",
        rev="R3",
        pages=18,
        pair_id="u4-dining-room-trim-builder-plan",
        en_room="Dining Room",
        es_room="Comedor",
        ru_room="Столовая",
        note_en="Built-in buffet & Dining Subpanel holds · shared store profile choice across all 4 rooms",
        note_es="Aparador fijo y espera en subtablero · elección de perfil compartida en los 4 cuartos",
        note_ru="Встроенный буфет и подщиток · общий выбор профиля в магазине для 4 комнат",
        include_es=include_es,
    )
    br_b = _make_entries(
        kind="builder",
        stem="Unit4-Bedroom-Trim-Plan-Sheets",
        folder="bedroom",
        rev="R4",
        pages=13,
        pair_id="u4-bedroom-trim-builder-plan",
        en_room="Bedroom",
        es_room="Recámara",
        ru_room="Спальня",
        note_en="36\" middle chair rail · dark color-drench · shared store frame profile choice",
        note_es="Guardasilla central a 36\" · acabado oscuro · elección de perfil compartida en tienda",
        note_ru="Средний молдинг 36\" · тёмная окраска · общий выбор профиля рамок в магазине",
        include_es=include_es,
    )
    hw_b = _make_entries(
        kind="builder",
        stem="Unit4-Hallway-Trim-Plan-Sheets",
        folder="hallway",
        rev="R5",
        pages=13,
        pair_id="u4-hallway-trim-builder-plan",
        en_room="Hallway",
        es_room="Pasillo",
        ru_room="Коридор",
        note_en="2-1/2\" gallery rail at 41\" · middle North panel & 3 South panels · South gallery outlet",
        note_es="Riel de galería de 2-1/2\" a 41\" · panel central norte, 3 paneles sur y contacto horizontal",
        note_ru="Галерейная рейка 2-1/2\" на 41\" · центральная северная панель, 3 южные панели и розетка",
        include_es=include_es,
    )

    by_page = {
        "living-dining": lr_g + dr_g + lr_b + dr_b,
        "bedroom": br_g + br_b,
        "hallway": hw_g + hw_b,
        "paint-floors": lr_g + dr_g + br_g + hw_g + lr_b + dr_b + br_b + hw_b,
    }
    all_unique = lr_g + dr_g + br_g + hw_g + lr_b + dr_b + br_b + hw_b
    return by_page, all_unique


def update_repo(repo_root: pathlib.Path, include_es: bool) -> None:
    by_page, all_unique = build_catalog(include_es=include_es)

    for slug, items in by_page.items():
        doc_path = repo_root / "content" / "pages" / slug / "documents.json"
        if not doc_path.exists():
            continue
        existing = json.loads(doc_path.read_text(encoding="utf-8"))
        pair_ids = {it["pairId"] for it in items}
        new_ids = {it["id"] for it in items}
        filtered = [e for e in existing if e.get("id") not in new_ids and e.get("pairId") not in pair_ids]
        updated = items + filtered
        doc_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Updated {doc_path.relative_to(repo_root)} (+{len(items)} Guided & Builder entries)")

    pdf_map_path = repo_root / "content" / "data" / "pdf-files.json"
    if pdf_map_path.exists():
        pdf_map = json.loads(pdf_map_path.read_text(encoding="utf-8"))
        for it in all_unique:
            pdf_map[it["id"]] = "./" + it["path"].lstrip("./")
        if not include_es:
            for it in all_unique:
                es_id = it["id"].rsplit("-en", 1)[0] + "-es"
                pdf_map.pop(es_id, None)
        pdf_map_path.write_text(json.dumps(pdf_map, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Updated {pdf_map_path.relative_to(repo_root)} (+{len(all_unique)} PDF routes)")

    dates_path = repo_root / "content" / "data" / "document-dates.json"
    if dates_path.exists():
        dates_map = json.loads(dates_path.read_text(encoding="utf-8"))
        for it in all_unique:
            dates_map[it["id"]] = ISSUE_DATE
        if not include_es:
            for it in all_unique:
                es_id = it["id"].rsplit("-en", 1)[0] + "-es"
                dates_map.pop(es_id, None)
        dates_path.write_text(json.dumps(dates_map, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Updated {dates_path.relative_to(repo_root)} (+{len(all_unique)} dates)")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("repo_root", nargs="?", default=".")
    ap.add_argument("--include-es", action="store_true", help="Also emit Spanish (_ES) entries at publish time")
    args = ap.parse_args()
    update_repo(pathlib.Path(args.repo_root).resolve(), include_es=args.include_es)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
