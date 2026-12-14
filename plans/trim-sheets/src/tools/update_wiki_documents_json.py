from __future__ import annotations
"""Dual-list all eight finalized Unit 4 Trim Builder Plan PDFs (4 EN + 4 ES) in unit4-wiki-pages documents.json."""
import json
import pathlib
import sys


def _pair(stem: str, folder: str, rev: str, pages: int, pair_id: str,
          en_room: str, es_room: str, ru_room: str,
          note_en: str, note_es: str, note_ru: str) -> list[dict]:
    out = []
    for lang, sfx, lang_en, lang_es, lang_ru in [
        ("en", "EN", "English", "inglés", "английский"),
        ("es", "ES", "Spanish", "español", "испанский"),
    ]:
        fname = f"{stem}_{rev}_{sfx}"
        out.append({
            "title": f"{fname}.pdf",
            "titleEn": f"{en_room} Trim — Builder Plan (Rev {rev} · {pages} Pages) · {lang_en}",
            "titleEs": f"Molduras de {es_room} — Plano de Obra (Rev {rev} · {pages} Páginas) · {lang_es}",
            "titleRu": f"Молдинги ({ru_room}) — рабочий план (Rev {rev} · {pages} стр.) · {lang_ru}",
            "id": f"{pair_id}-{rev.lower()}-{lang}",
            "path": f"plans/trim-sheets/{folder}/{fname}.pdf",
            "htmlPath": f"plans/trim-sheets/{folder}/{fname}.html",
            "date": "2026-12-14",
            "pages": pages,
            "lang": lang,
            "pairId": pair_id,
            "pin": True,
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "menuTitleEn": f"{en_room} trim Builder Plan ({rev})",
            "menuTitleEs": f"Plano de obra de molduras: {es_room} ({rev})",
            "menuTitleRu": f"Рабочий план молдингов: {ru_room} ({rev})",
            "menuNoteEn": note_en,
            "menuNoteEs": note_es,
            "menuNoteRu": note_ru,
        })
    return out


LIVING = _pair(
    "Unit4-Living-Room-Trim-Plan-Sheets", "living-room", "R3", 15,
    "u4-living-room-trim-builder-plan", "Living Room", "Sala", "Гостиная",
    "No chair rail · matches Dining Room 1-1/4\" profile",
    "Sin guardasilla · mismo perfil 1-1/4\" que Comedor",
    "Без среднего молдинга · единый профиль со столовой",
)
DINING = _pair(
    "Unit4-Dining-Room-Trim-Plan-Sheets", "dining-room", "R3", 16,
    "u4-dining-room-trim-builder-plan", "Dining Room", "Comedor", "Столовая",
    "Dining walls around the built-in hutch · same frame profile as the Living Room",
    "Muros del comedor alrededor del aparador fijo · mismo perfil que la Sala",
    "Без среднего молдинга · единый профиль с гостиной",
)
BEDROOM = _pair(
    "Unit4-Bedroom-Trim-Plan-Sheets", "bedroom", "R4", 11,
    "u4-bedroom-trim-builder-plan", "Bedroom", "Recámara", "Спальня",
    "36\" chair rail · dark color-drench · independent profile group",
    "Guardasilla 36\" · acabado oscuro · grupo independiente",
    "Молдинг 36\" · тёмная окраска · отдельная группа",
)
HALLWAY = _pair(
    "Unit4-Hallway-Trim-Plan-Sheets", "hallway", "R5", 10,
    "u4-hallway-trim-builder-plan", "Hallway", "Pasillo", "Коридор",
    "2-1/2\" gallery rail · middle North panel locked · H1 on Face R",
    "Riel 2-1/2\" · marco central norte fijo · H1 en Cara R",
    "Рейка 2-1/2\" · центральная северная панель · H1 на стене R",
)

ENTRIES = {
    "living-dining": LIVING + DINING,
    "bedroom": BEDROOM,
    "hallway": HALLWAY,
    "paint-floors": LIVING + DINING + BEDROOM + HALLWAY,
}


def main(repo_root: pathlib.Path) -> None:
    for slug, items in ENTRIES.items():
        doc_path = repo_root / "content" / "pages" / slug / "documents.json"
        if not doc_path.exists():
            continue
        existing = json.loads(doc_path.read_text(encoding="utf-8"))
        pair_ids = {it["pairId"] for it in items}
        new_ids = {it["id"] for it in items}
        filtered = [e for e in existing if e.get("id") not in new_ids and e.get("pairId") not in pair_ids]
        updated = items + filtered
        doc_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Updated {doc_path} (+{len(items)} EN/ES Builder Plan entries)")


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    main(root)
