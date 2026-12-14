#!/usr/bin/env python3
"""Dual-list the four finalized Unit 4 Trim Builder Plan PDFs in unit4-wiki-pages documents.json."""
import json
import pathlib
import sys

ENTRIES = {
    "living-dining": [
        {
            "title": "Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf",
            "titleEn": "Living Room Trim — Builder Plan (Rev R3 · 15 Pages · No Chair Rail, Matching 1-1/4\" Profile) · English",
            "titleEs": "Molduras de Sala — Plano de Obra (Rev R3 · 15 Páginas · Sin Guardasilla, Perfil 1-1/4\") · inglés",
            "titleRu": "Молдинги гостиной — рабочий план (Rev R3 · 15 стр. · без среднего молдинга) · английский",
            "id": "u4-living-room-trim-builder-plan-r3-en",
            "path": "plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.pdf",
            "htmlPath": "plans/trim-sheets/living-room/Unit4-Living-Room-Trim-Plan-Sheets_R3_EN.html",
            "date": "2026-12-14",
            "pages": 15,
            "lang": "en",
            "pairId": "u4-living-room-trim-builder-plan",
            "pin": True,
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "menuTitleEn": "Living Room trim Builder Plan (R3)",
            "menuTitleEs": "Plano de obra de molduras: Sala (R3)",
            "menuTitleRu": "Рабочий план молдингов: Гостиная (R3)",
            "menuNoteEn": "No chair rail · matches Dining Room 1-1/4\" profile",
            "menuNoteEs": "Sin guardasilla · mismo perfil 1-1/4\" que Comedor",
            "menuNoteRu": "Без среднего молдинга · единый профиль со столовой",
        },
        {
            "title": "Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf",
            "titleEn": "Dining Room Trim — Builder Plan (Rev R3 · 16 Pages · No Chair Rail, Matching 1-1/4\" Profile) · English",
            "titleEs": "Molduras de Comedor — Plano de Obra (Rev R3 · 16 Páginas · Sin Guardasilla, Perfil 1-1/4\") · inglés",
            "titleRu": "Молдинги столовой — рабочий план (Rev R3 · 16 стр. · без среднего молдинга) · английский",
            "id": "u4-dining-room-trim-builder-plan-r3-en",
            "path": "plans/trim-sheets/dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.pdf",
            "htmlPath": "plans/trim-sheets/dining-room/Unit4-Dining-Room-Trim-Plan-Sheets_R3_EN.html",
            "date": "2026-12-14",
            "pages": 16,
            "lang": "en",
            "pairId": "u4-dining-room-trim-builder-plan",
            "pin": True,
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "menuTitleEn": "Dining Room trim Builder Plan (R3)",
            "menuTitleEs": "Plano de obra de molduras: Comedor (R3)",
            "menuTitleRu": "Рабочий план молдингов: Столовая (R3)",
            "menuNoteEn": "No chair rail · matches Living Room 1-1/4\" profile",
            "menuNoteEs": "Sin guardasilla · mismo perfil 1-1/4\" que Sala",
            "menuNoteRu": "Без среднего молдинга · единый профиль с гостиной",
        },
    ],
    "bedroom": [
        {
            "title": "Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf",
            "titleEn": "Bedroom Trim — Builder Plan (Rev R4 · 11 Pages · Middle Chair Rail at 36\" AFF, Dark Color-Drench) · English",
            "titleEs": "Molduras de Recámara — Plano de Obra (Rev R4 · 11 Páginas · Guardasilla a 36\" AFF) · inglés",
            "titleRu": "Молдинги спальни — рабочий план (Rev R4 · 11 стр. · средний молдинг 36\" AFF) · английский",
            "id": "u4-bedroom-trim-builder-plan-r4-en",
            "path": "plans/trim-sheets/bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.pdf",
            "htmlPath": "plans/trim-sheets/bedroom/Unit4-Bedroom-Trim-Plan-Sheets_R4_EN.html",
            "date": "2026-12-14",
            "pages": 11,
            "lang": "en",
            "pairId": "u4-bedroom-trim-builder-plan",
            "pin": True,
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "menuTitleEn": "Bedroom trim Builder Plan (R4)",
            "menuTitleEs": "Plano de obra de molduras: Recámara (R4)",
            "menuTitleRu": "Рабочий план молдингов: Спальня (R4)",
            "menuNoteEn": "36\" chair rail · dark color-drench · independent profile group",
            "menuNoteEs": "Guardasilla 36\" · color oscuro · grupo independiente",
            "menuNoteRu": "Молдинг 36\" · тёмная окраска · отдельная группа",
        }
    ],
    "hallway": [
        {
            "title": "Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf",
            "titleEn": "Hallway Trim — Builder Plan (Rev R5 · 10 Pages · 2-1/2\" Gallery Rail at 38-1/2\" to 41\" AFF & 21\" Lower Panels) · English",
            "titleEs": "Molduras de Pasillo — Plano de Obra (Rev R5 · 10 Páginas · Riel 2-1/2\" a 38-1/2\"–41\" AFF) · inglés",
            "titleRu": "Молдинги коридора — рабочий план (Rev R5 · 10 стр. · рейка 2-1/2\" на 38-1/2\"–41\" AFF) · английский",
            "id": "u4-hallway-trim-builder-plan-r5-en",
            "path": "plans/trim-sheets/hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.pdf",
            "htmlPath": "plans/trim-sheets/hallway/Unit4-Hallway-Trim-Plan-Sheets_R5_EN.html",
            "date": "2026-12-14",
            "pages": 10,
            "lang": "en",
            "pairId": "u4-hallway-trim-builder-plan",
            "pin": True,
            "groupEn": "Builder Plans",
            "groupEs": "Planos de obra",
            "groupRu": "Рабочие планы",
            "menuTitleEn": "Hallway trim Builder Plan (R5)",
            "menuTitleEs": "Plano de obra de molduras: Pasillo (R5)",
            "menuTitleRu": "Рабочий план молдингов: Коридор (R5)",
            "menuNoteEn": "2-1/2\" gallery rail · 21\" lower panels · H1 on Face R",
            "menuNoteEs": "Riel 2-1/2\" · paneles inferiores 21\" · H1 en Cara R",
            "menuNoteRu": "Рейка 2-1/2\" · нижние панели 21\" · H1 на стене R",
        }
    ],
}
ENTRIES["paint-floors"] = (
    ENTRIES["living-dining"] + ENTRIES["bedroom"] + ENTRIES["hallway"]
)


def main(repo_root: pathlib.Path) -> None:
    for slug, items in ENTRIES.items():
        doc_path = repo_root / "content" / "pages" / slug / "documents.json"
        if not doc_path.exists():
            continue
        existing = json.loads(doc_path.read_text())
        new_ids = {it["id"] for it in items}
        filtered = [e for e in existing if e.get("id") not in new_ids]
        updated = items + filtered
        doc_path.write_text(json.dumps(updated, indent=2, ensure_ascii=False) + "\n")
        print(f"Updated {doc_path} (+{len(items)} Builder Plan entries)")


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    main(root)
