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
              caption.textContent = translate("The schedule: all 20 spaces", "La tabla: los 20 espacios", "Таблица: все 20 мест");
              disclosure.append(caption);
              for (const part of directory.children) {
                if (!part.matches("header, footer")) disclosure.append(document.importNode(part, true));
              }
              body.querySelector("a[href='#E-02A-directory']")?.parentElement.remove();
              body.querySelector("footer")?.remove();
              body.append(disclosure);
            }
            for (const [extraId, en, es, ru] of [
              ["E-02A-notes", "Owner decisions and holds", "Decisiones de la dueña y pausas", "Решения владелицы и паузы"],
              ["E-02A-open", "Open items, the ten ruled room outlets and the spare conduits", "Puntos abiertos, diez contactos de cuartos y tubos de reserva", "Открытые вопросы, десять розеток комнат и резервные трубы"],
              ["E-02A-field", "Look and write down before any cable goes in", "Ver y anotar antes de meter cualquier cable", "Осмотреть и записать до прокладки кабеля"]
            ]) {
              const extra = doc.getElementById(extraId);
              if (!extra) continue;
              const more = document.createElement("details");
              more.className = "panel-directory";
              const cap = document.createElement("summary");
              cap.textContent = translate(en, es, ru);
              more.append(cap);
              for (const part of extra.children) {
                if (!part.matches("header, footer")) more.append(document.importNode(part, true));
              }
              body.append(more);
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
                if (space === null) return;
                result.textContent = row.dataset.panelFind || "";
              });
            } else {
              table.before(picker);
            }
          }
          region.prepend(body);
          if (lang === "ru") {
            const summary = document.createElement("p");
            const meanings = {
              "E-02A": "Щиток столовой. Слева — места автоматов по единой таблице щитка (14 линий, 6 резерва), справа — предлагаемые вводы кабелей; реальные отверстия корпуса ещё не записаны на объекте. Резервные трубы: больше одной; ОТКРЫТО: рекомендуются две трубы EMT 1-1/4 дюйма, расчёт электрика; ещё не принято; гофротрубу (ENT) в стене и на чердаке не ставить.",
              "E-04A": "Десять горизонтальных розеток комнат (0 старых линий щита): №10 шлейфом питает гостиную (3 в полосе 4 дюйма над плинтусом) и спальню (3, где южная B3 использует существующее отверстие в плинтусе); №17 шлейфом питает столовую (3 в полосе 4 дюйма, 0 на стене щита); коридорная H1 ставится горизонтально В неустановленный плинтус 9-1/2 дюйма на открытой стене ванной (Face L) и выводится в JB-BATH (№13) до зашивки ванной и установки плинтуса. Неиспользуемые отверстия заделываются.",
              "E-06A-kitchen": "Чердачные линии кухни: через западную коробку — 2 (западная ветка), 7 и 8; южную — 2, 5 и 6; коробку освещения — 9. Восточные линии 1 и 4 идут по стене (место 3 — резерв).",
              "E-06A-routes": "На схемах показаны две общие шлейфовые линии розеток (№10 и №17), линия ванной с коридорной H1 (№13 -> JB-BATH), прачечная (№14) и чердачное оборудование.",
              "E-06A-branches": "Две общие шлейфовые линии розеток: №10 (гостиная 3 + спальня 3) и №17 (столовая 3, без розеток на стене щита); розетка коридора H1 идёт на №13 (JB-BATH, 25.31/42 дюйм³) до зашивки ванной; место 12 — резерв (0 автоматов дыма/слаботочки); №9 — освещение вне ванной.",
              "E-06A": "Отдельные цепи за пределами кухни запланированы над общей стеной столовой и коридора. Из старых цепей сохраняется только освещение шкафа прачечной и проводка датчиков дыма с 10-летней батареей; переключение старых выключателей/света открыто. Питание стиральной машины №14 — отдельная новая цепь (18 дюймов у задней стены)."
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
