#!/usr/bin/env python3
"""Render the Electrical page's lead picture: the Dining Subpanel breaker list, 1 to 20, in EN, ES and RU.

This is a list, not a drawing: it shows what each breaker feeds, grouped by stage, and nothing about
positions. Positions, cable exits and conduit layout live in Kitchen Electrical R14, Part 1.

Source: electrical/SPEC.md "Dining Subpanel Schedule" (breakers 2 and 3 swapped 2026-12-09) and the
2026-12-09 conduit and Stage 2 directions. Standard library only. Re-run after a schedule change:

    python3 tools/render_dining_subpanel_list.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "wiki-images"
STAMP = "2026-12-09"

COLORS = {
    "kitchen": ("#116e66", "#e3f1ee"),
    "hvac": ("#5b6b73", "#eef1f2"),
    "rooms": ("#8a4b1f", "#f6ebe2"),
    "spare": ("#6b7a78", "#ffffff"),
}

TEXT = {
    "en": {
        "title": "Dining Subpanel · breakers 1 to 20",
        "sub": "Updated 9 Dec 2026 · Panel layout: Kitchen Electrical R14, Part 1",
        "groups": [
            ("kitchen", "Kitchen · Stage 1 · wired now", [
                ("1", "Counter #1 · east counter"),
                ("2", "Counter #2 · south + west counters (cable A, cable B)"),
                ("3", "Refrigerator"),
                ("4", "Dishwasher"),
                ("5", "Disposal"),
                ("6", "Gas range · outlet in the right base cabinet"),
                ("7", "Hood"),
                ("8", "Lights · kitchen now, other rooms later"),
            ]),
            ("hvac", "HVAC contractor · their own run", [
                ("9", "Attic furnace"),
                ("10", "Attic service outlet"),
            ]),
            ("rooms", "Rooms · Stage 2 · Romex to attic boxes now, connect later", [
                ("11", "Living room + bedroom outlets"),
                ("12", "Dining room + hallway outlets"),
                ("13", "Bathroom"),
                ("14", "Laundry-closet outlet"),
            ]),
            ("spare", "Spares · conduits A to D, each to its own metal box", [
                ("15–20", "Six spares, together at the bottom"),
                ("A", "1 in EMT, south side with a bend · later 11–14"),
                ("B", "1-1/4 in EMT, top center · empty, future range"),
                ("C", "1-1/4 in EMT, top · empty spare"),
                ("D", "1 in EMT, top · empty spare"),
            ]),
        ],
        "foot": "A list, not a drawing. Where each cable leaves the panel: Part 1.",
    },
    "es": {
        "title": "Subtablero del comedor · pastillas 1 a 20",
        "sub": "Actualizado 9 dic 2026 · Orden en el tablero: eléctrico de cocina R14, Parte 1",
        "groups": [
            ("kitchen", "Cocina · Etapa 1 · se cablea ahora", [
                ("1", "Cubierta #1 · cubierta este"),
                ("2", "Cubierta #2 · cubiertas sur y oeste (cable A, cable B)"),
                ("3", "Refrigerador"),
                ("4", "Lavavajillas"),
                ("5", "Triturador"),
                ("6", "Estufa de gas · contacto en el gabinete bajo derecho"),
                ("7", "Campana"),
                ("8", "Luces · cocina ahora, otros cuartos después"),
            ]),
            ("hvac", "Contratista de calefacción · su propia línea", [
                ("9", "Calefactor del ático"),
                ("10", "Contacto de servicio del ático"),
            ]),
            ("rooms", "Cuartos · Etapa 2 · Romex al ático ahora, conexión después", [
                ("11", "Contactos de sala y recámara"),
                ("12", "Contactos del comedor y del pasillo"),
                ("13", "Baño"),
                ("14", "Contacto del clóset de lavandería"),
            ]),
            ("spare", "Reservas · tubos A a D, cada uno a su caja metálica", [
                ("15–20", "Seis reservas, juntas abajo"),
                ("A", "EMT de 1\", lado sur con curva · después 11 a 14"),
                ("B", "EMT de 1-1/4\", arriba al centro · vacío, estufa futura"),
                ("C", "EMT de 1-1/4\", arriba · reserva vacía"),
                ("D", "EMT de 1\", arriba · reserva vacía"),
            ]),
        ],
        "foot": "Es una lista, no un dibujo. Por dónde sale cada cable: Parte 1.",
    },
    "ru": {
        "title": "Щиток столовой · автоматы 1–20",
        "sub": "Обновлено 9 дек. 2026 · Расположение: электроплан кухни R14, часть 1",
        "groups": [
            ("kitchen", "Кухня · этап 1 · подключается сейчас", [
                ("1", "Столешница №1 · восточная"),
                ("2", "Столешница №2 · южная и западная (кабели A и B)"),
                ("3", "Холодильник"),
                ("4", "Посудомойка"),
                ("5", "Измельчитель"),
                ("6", "Газовая плита · розетка в правой нижней тумбе"),
                ("7", "Вытяжка"),
                ("8", "Свет · кухня сейчас, комнаты позже"),
            ]),
            ("hvac", "Подрядчик по отоплению · своя линия", [
                ("9", "Печь на чердаке"),
                ("10", "Сервисная розетка на чердаке"),
            ]),
            ("rooms", "Комнаты · этап 2 · Romex на чердак, подключить позже", [
                ("11", "Розетки гостиной и спальни"),
                ("12", "Розетки столовой и коридора"),
                ("13", "Ванная"),
                ("14", "Розетка кладовой прачечной"),
            ]),
            ("spare", "Резерв · трубы A–D, каждая в свою коробку", [
                ("15–20", "Шесть резервных мест, вместе внизу"),
                ("A", "EMT 1\", с юга с изгибом · позже 11–14"),
                ("B", "EMT 1-1/4\", сверху по центру · пустая, для плиты"),
                ("C", "EMT 1-1/4\", сверху · пустой резерв"),
                ("D", "EMT 1\", сверху · пустой резерв"),
            ]),
        ],
        "foot": "Это список, не чертёж. Где выходит каждый кабель: часть 1.",
    },
}

W = 680
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def render(lang):
    d = TEXT[lang]
    out = []
    y = 0
    out.append(f'<rect x="0" y="0" width="{W}" height="__H__" rx="14" fill="#fffefa" stroke="#b6c9c5" stroke-width="2"/>')
    y += 44
    out.append(f'<text x="24" y="{y}" font-size="27" font-weight="700" fill="#172d2c">{escape(d["title"])}</text>')
    y += 28
    out.append(f'<text x="24" y="{y}" font-size="16.5" fill="#465c5a">{escape(d["sub"])}</text>')
    y += 18
    for kind, head, rows in d["groups"]:
        ink, tint = COLORS[kind]
        y += 14
        top = y
        box_h = 36 + 34 * len(rows) + 6
        dash = ' stroke-dasharray="7 5"' if kind == "spare" else ""
        out.append(f'<rect x="16" y="{top}" width="{W - 32}" height="{box_h}" rx="10" fill="{tint}" stroke="{ink}" stroke-width="2"{dash}/>')
        out.append(f'<text x="30" y="{top + 25}" font-size="17" font-weight="700" fill="{ink}">{escape(head)}</text>')
        ry = top + 36
        bw = max(34 if len(num) <= 2 else 28 + 9 * len(num) for num, _ in rows)
        for num, label in rows:
            cy = ry + 17
            fill = "#ffffff" if kind == "spare" else ink
            txt = ink if kind == "spare" else "#ffffff"
            out.append(f'<rect x="30" y="{cy - 14}" width="{bw}" height="28" rx="14" fill="{fill}" stroke="{ink}" stroke-width="2"/>')
            out.append(f'<text x="{30 + bw / 2}" y="{cy + 6}" font-size="16" font-weight="700" fill="{txt}" text-anchor="middle">{escape(num)}</text>')
            out.append(f'<text x="{30 + bw + 14}" y="{cy + 7}" font-size="19" fill="#172d2c">{escape(label)}</text>')
            ry += 34
        y = top + box_h
    y += 30
    out.append(f'<text x="24" y="{y}" font-size="15.5" fill="#465c5a">{escape(d["foot"])}</text>')
    h = y + 22
    body = "\n  ".join(out).replace("__H__", str(h))
    title = escape(d["title"])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'font-family="{FONT}" role="img" aria-label="{title}">\n  <title>{title}</title>\n  {body}\n</svg>\n')


def main():
    for lang in ("en", "es", "ru"):
        path = OUT / f"{STAMP}_U4_dining-subpanel-breaker-list_{lang.upper()}.svg"
        path.write_text(render(lang), encoding="utf-8")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
