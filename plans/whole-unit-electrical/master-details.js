// The two interactive subpanel guide URLs load the reconciled working sheet drawings.
(function () {
  "use strict";
  const sections = [
    ["E-02", "Panel front, knockouts & top plate", "Frente del tablero, orificios y solera", "Фасад щита, вводы и верхняя обвязка"],
    ["E-03", "Breaker schedule (spaces 1 to 20)", "Tabla de interruptores (espacios 1 a 20)", "Таблица автоматов (места 1–20)"],
    ["E-06", "Kitchen West wall & 5-can + pendant lights", "Cocina muro Oeste y 5 luces + colgante", "Кухня: западная стена и 5 светильников + подвес"],
    ["E-07", "Room outlets: Living & Bedroom (9)", "Contactos: Sala y Recámara (9)", "Розетки: гостиная и спальня (9)"],
    ["E-08", "Room outlets: Dining & Hallway (10)", "Contactos: Comedor y Pasillo (10)", "Розетки: столовая и коридор (10)"],
    ["E-10", "Attic boxes & one-pass home runs", "Cajas del ático y bajadas directas", "Коробки чердака и прямые линии"],
  ];
  const editions = new Map();
  const chosen = new Map();
  function editionURL() {
    return "../whole-unit-electrical/builder-en.html";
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
      const previous = chosen.has(selectionKey) ? chosen.get(selectionKey) : "E-02";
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
          button.setAttribute("aria-expanded", String(button.dataset.section === id));
        });
        region.replaceChildren();
        if (!id) return;
        const url = editionURL();
        const link = document.createElement("a");
        link.href = url + "#" + id;
        link.textContent = translate("Open sheet " + id, "Abrir hoja " + id + " (EN)", "Открыть лист " + id + " (EN)");
        region.append(link);
        try {
          const doc = await sourceDocument(url);
          if (!this.isConnected || this.currentSection !== id) return;
          const sheet = doc.getElementById(id);
          if (!sheet || !sheet.matches("section.sheet, section.field-detail") || !sheet.querySelector("svg, table, .route-list")) {
            throw new Error("Missing sheet");
          }
          const body = document.importNode(sheet, true);
          body.removeAttribute("id");
          body.className = "master-detail-body";
          body.lang = "en";
          body.querySelector("footer")?.remove();
          const table = body.querySelector("table");
          if (table && table.tBodies && table.tBodies[0]) {
            const picker = document.createElement("select");
            picker.setAttribute("aria-label", translate("Filter the table", "Filtrar la tabla", "Фильтр таблицы"));
            picker.add(new Option(translate("All rows", "Todas las filas", "Все строки"), ""));
            const rows = Array.from(table.tBodies[0].rows);
            rows.forEach((row, index) => {
              const c0 = row.cells[0] ? row.cells[0].textContent.trim() : "";
              const c1 = row.cells[1] ? row.cells[1].textContent.trim() : "";
              picker.add(new Option(c0 + " · " + c1, String(index)));
            });
            picker.addEventListener("change", () => {
              rows.forEach((row, i) => { row.hidden = picker.value !== "" && Number(picker.value) !== i; });
            });
            table.before(picker);
          }
          region.prepend(body);
          if (lang === "ru") {
            const summary = document.createElement("p");
            const meanings = {
              "E-02": "Щиток столовой (Eaton BRP20L125G, 20 мест, без главного автомата): южный ввод фидера 80 А в трубе EMT 1 дюйм, 1 или 2 верхние резервные трубы EMT 1-1/4 дюйма (Conduit B по центру, опционально Conduit C) и прямые кабельные спуски NM-B для линий 1–12.",
              "E-03": "Полная таблица мест 1–20 в один этап: 1–2 столешницы кухни, 3 холодильник, 4 посудомойка, 5 розетка измельчителя, 6 газовая плита, 7 вытяжка с замком BRLWCS, 8 освещение квартиры, 9 гостиная и спальня, 10 столовая и коридор H1, 11 только ванная, 12 прачечная, 13–20 восемь мест резерва (печь и сервисная розетка чердака исключены из плана; 0 автоматов дыма и слаботочки).",
              "E-06": "Западная стена кухни (W1 и W2 остаются на местах горизонтально, плита #6 в правом шкафу, вытяжка #7) и черновой план света кухни (линия 8): два простых диммера у входа SW-ENTRY, пять встраиваемых светильников 4\" ICAT JA8 (R1–R5) на Диммере 1 и подвес над мойкой P1 (91-1/2\" З, низ 68\"–72\" AFF) на Диммере 2 (отверстия в потолке и коробка P1 — только после потолка и шкафов).",
              "E-07": "Линия 9 (ROOMS-A, 20 А, жёлтый кабель 12/2, автомат BRN120AFCS): шлейфом питает 3 горизонтальные розетки гостиной и 3 горизонтальные розетки спальни (южная B3 использует существующее отверстие в плинтусе) через коробку JB-COMMON прямо на место 9 в один этап.",
              "E-08": "Линия 10 (ROOMS-B, 20 А, жёлтый кабель 12/2, автомат BRN120AFCS): шлейфом питает 3 горизонтальные розетки столовой (0 розеток на стене щита) и розетку коридора H1 (на стене напротив ванной) через коробку JB-COMMON прямо на место 10 в один этап.",
              "E-10": "Пять (или шесть с Conduit C) металлических заземлённых коробок на чердаке: JB-CONDUIT-B (и опционально JB-CONDUIT-C), коробка света кухни (линия 8 со светом 4 комнат в один этап), JB-COMMON (линии 9 и 10), JB-BATH (только линия 11 ванной) и JB-LAUNDRY (линия 12 прачечной) с защитными деревянными рейками 1×2."
            };
            summary.textContent = (meanings[id] || "") + " Подробный чертёж ниже — на английском.";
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
