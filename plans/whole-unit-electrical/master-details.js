// The two existing panel guide URLs reuse the issued master sheet detail drawings.
(function () {
  "use strict";
  const sections = [
    ["E-02A", "Cable and breaker map", "Mapa de cables y espacios", "Кабели и места автоматов"],
    ["E-04A", "Outlets and wall access", "Contactos y acceso al muro", "Розетки и доступ к стене"],
    ["E-06A", "Attic branches", "Ramales en el ático", "Чердачные ответвления"],
  ];
  const editions = new Map();
  const chosen = new Map();
  function editionURL(lang) {
    return "../../documents/electrical/2026-11-29_U4_Electrical_Master-Sheets_RevR9_" +
      (lang === "es" ? "ES" : "EN") + ".html";
  }
  function sourceDocument(url) {
    if (!editions.has(url)) {
      const request = fetch(url).then(response => {
        if (!response.ok) throw new Error(String(response.status));
        return response.text();
      }).then(html => new DOMParser().parseFromString(html, "text/html"));
      editions.set(url, request);
      request.catch(() => editions.delete(url));
    }
    return editions.get(url);
  }
  class MasterDetails extends HTMLElement {
    connectedCallback() {
      this.replaceChildren();
      const lang = this.getAttribute("lang") || "en";
      const number = lang === "ru" ? 3 : lang === "es" ? 2 : 1;
      const translate = (en, es, ru) => [en, es, ru][number - 1];
      const selectionKey = this.getAttribute("data-route") || location.pathname;
      const previous = chosen.has(selectionKey) ? chosen.get(selectionKey) : "E-02A";
      const nav = document.createElement("div");
      nav.className = "master-detail-nav";
      const heading = document.createElement("h2");
      heading.textContent = translate("Working drawings", "Dibujos de trabajo", "Рабочие чертежи");
      this.append(heading, nav);
      const region = document.createElement("div");
      region.className = "master-detail-region";
      this.append(region);
      const draw = async (id) => {
        this.currentSection = id;
        chosen.set(selectionKey, id);
        nav.querySelectorAll("button").forEach(button => {
          button.setAttribute("aria-expanded", String(button.dataset.section === id || (button.dataset.section === "E-06A" && ["E-06A-branches","E-06A-routes","E-06A-kitchen"].includes(id))));
        });
        region.replaceChildren();
        if (!id) return;
        const url = editionURL(lang);
        const link = document.createElement("a");
        link.href = url + "#" + id;
        link.textContent = translate("Open sheet " + id, "Abrir hoja " + id, "Открыть лист " + id + " (EN)");
        region.append(link);
        try {
          const doc = await sourceDocument(url);
          if (!this.isConnected || this.currentSection !== id) return;
          const sheet = doc.getElementById(id);
          if (!sheet || !sheet.matches("section.field-detail") || !sheet.querySelector("svg, table, .route-list")) {
            throw new Error("Missing sheet");
          }
          const body = document.importNode(sheet, true);
          body.removeAttribute("id");
          body.className = "master-detail-body";
          body.lang = lang === "es" ? "es" : "en";
          if (id === "E-02A") {
            body.classList.add("panel-map-sheet");
            const directory = doc.getElementById("E-02A-directory");
            if (directory) {
              const disclosure = document.createElement("details");
              disclosure.className = "panel-directory";
              const caption = document.createElement("summary");
              caption.textContent = translate("Circuit directory and field knockout record", "Directorio y registro de orificios en obra", "Перечень цепей и запись фактических вводов");
              disclosure.append(caption);
              for (const part of directory.children) {
                if (!part.matches("header, footer")) disclosure.append(document.importNode(part, true));
              }
              body.querySelector("a[href='#E-02A-directory']")?.parentElement.remove();
              body.querySelector("footer")?.remove();
              body.append(disclosure);
            }
          }
          if (id === "E-06A") body.classList.add("branch-overview");
          if (id === "E-06A-branches") body.classList.add("branch-traces");
          if (id === "E-06A-routes") body.classList.add("branch-layout");
          for (const anchor of body.querySelectorAll("a[data-draw-to]")) {
            anchor.addEventListener("click", event => {
              event.preventDefault();
              draw(anchor.dataset.drawTo);
              nav.scrollIntoView({block:"start"});
            });
          }
          if (id === "E-06A-kitchen") body.classList.add("kitchen-route-atlas");
          const table = body.querySelector("table");
          if (table) {
            const picker = document.createElement("select");
            picker.setAttribute("aria-label", translate("Filter the schedule", "Filtrar la tabla", "Фильтр таблицы"));
            picker.add(new Option(translate("All rows", "Todas las filas", "Все строки"), ""));
            const rows = Array.from(table.tBodies[0].rows);
            rows.forEach((row, index) => {
              const label = id === "E-02A"
                ? row.cells[1].textContent + " · " + row.cells[0].textContent
                : row.cells[0].textContent + " · " + row.cells[1].textContent;
              picker.add(new Option(label, String(index)));
            });
            picker.addEventListener("change", () => {
              rows.forEach((row, i) => { row.hidden = picker.value !== "" && Number(picker.value) !== i; });
            });
            if (id === "E-02A") {
              const map = body.querySelector(".panel-front-map");
              const label = document.createElement("label");
              label.className = "panel-find";
              label.append(translate("Find a room or device", "Buscar un cuarto o equipo", "Найти помещение или прибор"), picker);
              const result = document.createElement("p");
              result.className = "panel-find-result";
              result.setAttribute("aria-live", "polite");
              map.before(label, result);
              picker.addEventListener("change", () => {
                const row = rows[Number(picker.value)];
                const space = picker.value === "" ? null : Number(row.dataset.panelRow);
                for (const trace of map.querySelectorAll("[data-panel-space]")) {
                  trace.classList.toggle("panel-selected", Number(trace.dataset.panelSpace) === space);
                }
                result.textContent = "";
                if (space === null) {
                  delete map.dataset.selectedBank;
                  return;
                }
                map.dataset.selectedBank = space % 2 ? "left" : "right";
                const bank = space % 2 ? translate("left", "izquierda", "слева") : translate("right", "derecha", "справа");
                const zone = space <= 9 ? translate("upper kitchen entry zone △", "zona superior de cocina △", "верхняя зона кухни △") : translate("upper room/attic entry zone □", "zona superior de cuartos y ático □", "верхняя зона комнат и чердака □");
                result.textContent = row.cells[1].textContent.split(" · ")[0] + " → " + zone + " → " +
                  translate("proposed row ", "fila propuesta ", "предлагаемый ряд ") + Math.ceil(space / 2) + ", " + bank + " · " +
                  translate("space ", "espacio ", "место ") + space;
              });
            } else {
              table.before(picker);
            }
          }
          region.prepend(body);
          if (lang === "ru") {
            const summary = document.createElement("p");
            const meanings = {
              "E-02A": "Маркируйте кабели по цепи и назначению. Фактические вводы и клеммы ещё предстоит определить. Вводы на один или два кабеля подбираются по маркировке. Заказаны вводы ½ и ¾ дюйма, модель и получение не подтверждены. Сейчас канал до щита остаётся пустым. Позднее предусмотрен кабель NM-B (Romex). Материал пока не выбран. Раздел 362.10 Сан-Франциско не подтверждает допустимость ENT для предложенного пути в деревянном каркасе. Количество, размеры, маршрут и доступные концы ещё не определены.",
              "E-04A": "Сначала проверьте, можно ли сохранить существующее отверстие, особенно в плинтусе. Для нового отверстия в полосе 4 дюйма расположите лицевую пластину горизонтально между фактическими краями. Сначала отметьте розетку и найдите ту же полость сверху; затем выберите проход с чердака или местное вскрытие. Высота 18 дюймов относится только к розетке в шкафу прачечной.",
              "E-06A-kitchen": "Чердачные линии кухни: через западную коробку — 3, 7 и 8; южную — 2, 5 и 6; коробку освещения — 9. Восточные линии 1 и 4 идут по стене.",
              "E-06A-routes": "На схемах показаны независимые линии розеток, ванной, прачечной и чердачного оборудования.",
              "E-06A-branches": "Назначение групп розеток и освещения показано как проектное предложение. Цепь 12 служит датчикам дыма/CO, цепь 16 — сервисной розетке на чердаке, а цепь 9 — освещению вне ванной.",
              "E-06A": "Отдельные цепи за пределами кухни запланированы над общей стеной столовой и коридора. Коробки показаны по модели, положение необходимо проверить. Из старых цепей сохраняется только освещение шкафа прачечной. Питание стиральной машины №14 — отдельная новая цепь."
            };
            summary.textContent = meanings[id] + " Подробный чертёж ниже — на английском.";
            region.prepend(summary);
          }
        } catch (err) {
          if (!this.isConnected || this.currentSection !== id) return;
          const msg = document.createElement("p");
          msg.textContent = translate("Inline drawing unavailable. Use the sheet link.", "No se pudo mostrar el dibujo. Abrir el enlace a la hoja.", "Чертёж не загрузился. Откройте ссылку на лист.");
          region.prepend(msg);
        }
      };
      for (const section of sections) {
        const button = document.createElement("button");
        button.type = "button";
        button.dataset.section = section[0];
        button.className = "u4h-pill";
        button.textContent = section[number];
        button.setAttribute("aria-expanded", "false");
        button.addEventListener("click", () => draw(this.currentSection === section[0] ? null : section[0]));
        nav.append(button);
      }
      if (previous) draw(previous);
    }
  }
  customElements.define("u4-master-details", MasterDetails);
})();
