# Electricidad

## Plan Maestro de Toda la Unidad (Rev R9 · Opción 2 Híbrida)
- **Plano Interactivo de Toda la Unidad:** Abre el [Plano Eléctrico Interactivo General](./plans/kitchen-electrical/index.html) (filtro interactivo de circuitos `#1–#16` + Tablero Existente, 6 grupos de cuartos con elevaciones `1:1` y referencia de subpiso `+t`, tablero Eaton de 20 espacios y exportación PDF Maestro).
- **Juego Maestro Oficial de 6 Hojas (`E-01`–`E-06`, Rev R9):** [Abrir PDF Maestro — Español](#doc:2026-11-29_U4_Electrical_Master-Sheets_RevR9_ES) · [Abrir PDF Maestro — Inglés](#doc:2026-11-29_U4_Electrical_Master-Sheets_RevR9_EN) · [Hoja de Prueba y Fotos de Campana](#doc:2026-11-20_U4_kitchen_zephyr-savona-mock-hookup_04-hood-electrical_R2_ES).
- **Arquitectura de Protección (Cero Doble-GFCI):** Opción 2 Híbrida — GFCI en muro + pastilla AFCI/estándar (`#1, #2, #3, #5, #6, #13`) O pastilla Doble Función en el Subtablero Comedor detrás de equipos pesados (`#4` Refri, `#7` Estufa, `#14` Lavandería). Luces, apagadores y contactos existentes siguen en el **Tablero Existente (`0` espacios)**; detectores Humo/CO de **batería sellada 10 años** (`0` cables `14/3`).

## Subtablero Comedor (`#1`–`#20`) — 14 Circuitos Nuevos + 6 Reservas
- **Subtablero Comedor y Espacio Libre:** Eaton `BRP20L125G` (`125A`, 20 espacios) en el muro compartido Cocina Este / Comedor Oeste (`X = 147"`, `Y = 213.75"`), abriendo hacia el Comedor. Mantener `30" × 36" × 78"` libres al frente, **cero contactos en el muro del Subtablero** y **cero tornillos ni cajas** en el respaldo de Cocina (`13"–27-1/2"` N, `53"–77"` AFF).
- **Cocina (`#1`–`#9`):** `#1` Este (`BRN120AFCS + GFCI`), `#2` Sur (`BRN120AFCS + GFCI`, Pie-Safe sellado), `#3` Oeste (`BRN120AFCS + GFCI`, aros `~1"`), `#4` Refrigerador (`BRN120A1CS` + Doble Empotrado `15A TR` o Sencillo `20A 5-20R` @ `15"` AFF), `#5` Lavavajillas `24"` (`BRN120AFCS + GFCI 20A LINE`), `#6` Triturador (`BRN115AFCS + GFCI 15A LINE`), `#7` Estufa Gas (`BRN115A1CS / BRP115DF*`), `#8` Campana (`BRN115AFCS + bloqueo BRLWCS*`, caja `1-gang` `83"–86"` AFF), `#9` Luces (`BRN115AFCS`, 3-apagadores `6"` O de NE).
- **Cuartos Comunes (`#10` Solo Nuevos; `#11` y `#12` Reservas):** `#10` (`BRN120AFCS`) alimenta SOLO bajadas nuevas `12/2` (`D2, D3, L2, L5, H1` @ `18"` AFF + `B1–B5` placas negras horizontales @ `11-1/2"` AFF — **PAUSA ENT vacía sin cablear** `6hvRcQ7Gmh3fG5m7`). Luces y contactos existentes siguen en Tablero Existente (`0` espacios).
- **Baño, Lavandería y Ático (`#13`–`#16`) + Reservas (`#17`–`#20`):**
  - `#13` **Baño Todo-en-Uno** (`BR120` 20A estándar · `100% 12/2`): `V1` (`48"` Oeste) y `T1` (`12"–13"` Este, ramal `12/2` separado pre-azulejo para `#19`) cableados solo LINE. Puerta corrediza **RETIRADA** → puerta de `28"` abate hacia el pasillo.
  - `#14` **Lavandería** (`BRN120A1CS`): 1 contacto doble blanco TR en muro Este @ `38"` AFF para LG `WKG101HVA` (libra puerta Murphy `8-1/4"`).
  - `#15` **Calefactor F1** y `#16` **Servicio Ático** (GFCI `15A` solo LINE `<=25 pies`, apagador fuera Puerta 4, `2×` LEDs cerrados) — **alcance NEXT HVAC**.

## Pausas Activas Obligatorias
1. **Pausa ENT Vacía Fuera de Cocina (`6hvRcQ7Gmh3fG5m7`):** No jalar cable `#10` en muros cerrados (`D2, D3, L2, L5, H1, B1–B5`) hasta liberación post-inspección.
2. **Pausa Muescas y Cierre Subtablero Comedor (`6hvRcQ4XC9mr56g7`):** Conciliar alimentador `80A/#4` vs `100A/#3` con NEXT HVAC antes de cortar muescas o cerrar muro.
3. **Pausa Corte Escotilla Puerta 4 (`6j3RvWmJ329qPCc7`) y `@verification-photo`:** No cortar escotilla antes de visita reprogramada de NEXT; verificar eje de ventana Sur (`87"` o `90"`) y espesor de piso `+t` (`~3/4"`) antes de fijar cajas.
