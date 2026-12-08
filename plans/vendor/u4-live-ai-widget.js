/* ============================================================================
   Unit 4 Interactive Plans — Live AI Chat & Voice Guidance Widget (Wave G + RU)
   - Embedded in Persistent Shell (iframe / ?embedded=1): ZERO duplicate DOM/WS;
     forwards Ask AI / Field Note triggers via window.parent.postMessage('u4:ai-open')
   - Standalone (?standalone=1 / local): Full R9 msg.toolCall handler
     (show_plan_view, update_plan_state, capture_screen_snapshot, knowledge, intake),
     single shared AudioContext resumed AFTER getUserMedia, box-averaged 16kHz PCM,
     AudioWorklet (ScriptProcessor 1024 -> GainNode(0) fallback), 5-bar RMS meter,
     audioStreamEnd on Mute, first-class EN | ES | RU (ru-RU) & Classic 3-State UI
   ============================================================================ */
(function () {
  "use strict";

  var BACKEND_ORIGIN = "https://mac-mini.tailcf4007.ts.net";
  var PLAN_EDITS_ORIGIN = "https://mac-mini.tailcf4007.ts.net:8444";
  var VOICE_TOKEN_URL = BACKEND_ORIGIN + "/api/unit4/voice-token";
  var KNOWLEDGE_URL = BACKEND_ORIGIN + "/api/unit4/knowledge";
  var SPECIALIST_URL = BACKEND_ORIGIN + "/api/unit4/specialist-support";
  var PM_STANDUP_URL = BACKEND_ORIGIN + "/api/unit4/pm-standup";
  var INTAKE_URL = BACKEND_ORIGIN + "/api/unit4/wiki-intake";
  var INTAKE_FALLBACK_URL = BACKEND_ORIGIN + "/api/unit4/intake";
  var SENDER_STORAGE_KEY = "u4_sender_name";

  /* Unified to-triage/ intake poster: hits live /api/unit4/wiki-intake first and falls back to /api/unit4/intake on 404 */
  async function postToUnifiedIntake(payload, subPath) {
    var suffix = subPath || "";
    var hdrs = { "Content-Type": "application/json" };
    var bodyStr = JSON.stringify(payload);
    var res = await fetch(INTAKE_URL + suffix, { method: "POST", headers: hdrs, body: bodyStr });
    if (res.status === 404) {
      res = await fetch(INTAKE_FALLBACK_URL + suffix, { method: "POST", headers: hdrs, body: bodyStr });
    }
    return res;
  }

  var params = new URLSearchParams(window.location.search || "");
  var isPrintParam = params.get("print") === "1";
  if (isPrintParam && document.documentElement) {
    document.documentElement.setAttribute("data-u4-print", "1");
  }
  var isEmbedded = false;
  try { isEmbedded = (window.self !== window.top) || params.has("embedded"); } catch (_) { isEmbedded = true; }
  function parentTargetOrigin() {
    var o = window.location && window.location.origin;
    return (o && o !== "null" && o !== "file://") ? o : "*";
  }

  var cfg = {
    planId: "unit4-plan",
    room: "kitchen",
    titleEn: "Unit 4 Interactive Plan",
    titleEs: "Plano Interactivo Unidad 4",
    titleRu: "Интерактивный план Кв. 4",
    getContext: null,
    quickPrompts: null
  };

  var state = {
    inited: false,
    mountScheduled: false,
    lang: "en",
    open: false,
    liveActive: false,
    liveConnecting: false,
    muted: false,
    hasUserMsg: false,
    ws: null,
    micStream: null,
    audioCtx: null,
    captureNode: null,
    muteGain: null,
    workletUrl: null,
    playCursor: 0,
    playSources: [],
    generation: 0,
    stagedPhoto: null,
    noteMode: false,
    noteKind: "field_note",
    noteWho: "John",
    liveBriefCache: null,
    liveBriefAt: 0,
    streamBubble: null,
    streamRole: "",
    resumptionHandle: "",
    reconnecting: false
  };

  function normLang(raw) {
    var s = String(raw || "").trim().toLowerCase();
    if (s === "ru" || s.indexOf("ru-") === 0) return "ru";
    if (s === "es" || s.indexOf("es-") === 0) return "es";
    return "en";
  }

  function isEs() {
    return state.lang === "es";
  }

  function isRu() {
    return state.lang === "ru";
  }

  function L(en, es, ru) {
    if (state.lang === "ru") return ru != null ? ru : en;
    if (state.lang === "es") return es != null ? es : en;
    return en;
  }

  function escHtml(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  /* Anti-aliased box-averaged downsampler (e.g. 48kHz -> 16kHz PCM16LE base64) + RMS */
  function downsampleBoxAvg16k(float32Arr, inRate) {
    var outRate = 16000;
    var ratio = inRate / outRate;
    var outLen = Math.max(1, Math.floor(float32Arr.length / ratio));
    var buf = new ArrayBuffer(outLen * 2);
    var view = new DataView(buf);
    var sumSq = 0;

    for (var i = 0; i < outLen; i++) {
      var start = Math.floor(i * ratio);
      var end = Math.min(float32Arr.length, Math.max(start + 1, Math.floor((i + 1) * ratio)));
      var acc = 0;
      for (var k = start; k < end; k++) acc += float32Arr[k];
      var sample = Math.max(-1, Math.min(1, acc / (end - start)));
      sumSq += sample * sample;
      view.setInt16(i * 2, sample < 0 ? sample * 0x8000 : sample * 0x7fff, true);
    }

    var rms = Math.sqrt(sumSq / outLen);
    var bytes = new Uint8Array(buf);
    var bin = "";
    for (var j = 0; j < bytes.length; j++) bin += String.fromCharCode(bytes[j]);
    return { base64: btoa(bin), rms: rms };
  }

  function updateRmsBars(rms) {
    var lvl = state.muted ? 0 : Math.min(1, rms * 7.5);
    var weights = [0.55, 0.85, 1.0, 0.8, 0.5];
    document.querySelectorAll(".u4-lai-rms").forEach(function (meter) {
      var bars = meter.querySelectorAll("span");
      for (var i = 0; i < bars.length; i++) {
        var h = Math.round(4 + lvl * 14 * (weights[i] || 0.7));
        bars[i].style.height = h + "px";
      }
    });
  }

  function playBase64Pcm24k(b64) {
    if (!state.audioCtx || state.muted) return;
    try {
      if (state.audioCtx.state === "suspended") state.audioCtx.resume().catch(function () {});
      var bin = atob(b64);
      var len = Math.floor(bin.length / 2);
      var f32 = new Float32Array(len);
      for (var i = 0; i < len; i++) {
        var lo = bin.charCodeAt(i * 2);
        var hi = bin.charCodeAt(i * 2 + 1);
        var val = (hi << 8) | lo;
        if (val >= 0x8000) val -= 0x10000;
        f32[i] = val / 0x8000;
      }
      var abuf = state.audioCtx.createBuffer(1, len, 24000);
      abuf.getChannelData(0).set(f32);
      var src = state.audioCtx.createBufferSource();
      src.buffer = abuf;
      src.connect(state.audioCtx.destination);
      var now = state.audioCtx.currentTime;
      if (state.playCursor < now) state.playCursor = now + 0.02;
      src.start(state.playCursor);
      state.playCursor += abuf.duration;
      state.playSources.push(src);
      src.onended = function () {
        var idx = state.playSources.indexOf(src);
        if (idx >= 0) state.playSources.splice(idx, 1);
      };
    } catch (_) {}
  }

  function stopAudioPlayback() {
    state.playSources.forEach(function (s) { try { s.stop(); } catch (_) {} });
    state.playSources = [];
    if (state.audioCtx) state.playCursor = state.audioCtx.currentTime;
  }

  function appendMsg(role, text, extraAttr) {
    var log = document.getElementById("u4LaiLog");
    if (!log) return null;
    if (role === "user") {
      state.hasUserMsg = true;
      var chips = document.getElementById("u4LaiChips");
      if (chips) chips.hidden = true;
    }
    state.streamBubble = null;
    state.streamRole = "";
    var div = document.createElement("div");
    div.className = "u4-lai-msg is-" + role;
    if (extraAttr) div.setAttribute("data-u4-msg-kind", extraAttr);
    div.textContent = String(text || "");
    log.appendChild(div);
    log.scrollTop = log.scrollHeight;
    return div;
  }

  function appendSnapshotCard(dataUrl, label) {
    var log = document.getElementById("u4LaiLog");
    if (!log || !dataUrl) return;
    var fallbackLbl = L("Active plan snapshot", "Captura del plano activo", "Снимок активного плана");
    var card = document.createElement("div");
    card.className = "u4-lai-snap-card";
    card.innerHTML =
      '<img src="' + dataUrl + '" alt="' + escHtml(label || fallbackLbl) + '">' +
      '<div class="u4-lai-snap-cap">' + escHtml(label || fallbackLbl) + "</div>";
    log.appendChild(card);
    log.scrollTop = log.scrollHeight;
  }

  function appendStreamChunk(role, chunk) {
    var log = document.getElementById("u4LaiLog");
    if (!log || !chunk) return;
    if (state.streamBubble && state.streamRole === role) {
      state.streamBubble.textContent += chunk;
    } else {
      state.streamBubble = appendMsg(role, chunk);
      state.streamRole = role;
    }
    log.scrollTop = log.scrollHeight;
  }

  function setStatus(text) {
    var el = document.getElementById("u4LaiStatusTxt");
    if (el) el.textContent = text;
  }

  function greetingText() {
    return L(
      "🎙 Tap Live Voice above to talk hands-free about this plan — or type a question below.",
      "🎙 Toca Voz en Vivo arriba para hablar manos libres sobre este plano — o escribe tu pregunta abajo.",
      "🎙 Нажмите «Живой Голос» вверху для громкой связи по этому плану — или введите вопрос ниже."
    );
  }

  function idleStatusText() {
    return L(
      "🎙 Live Voice ready · Tap Live Voice to talk hands-free.",
      "🎙 Voz en Vivo lista · Toca Voz en Vivo para hablar.",
      "🎙 Готов · Нажмите «Живой Голос» для живого общения."
    );
  }

  function syncUi() {
    if (isEmbedded) return;
    var root = document.getElementById("u4LiveAiRoot");
    var dlg = document.getElementById("u4LaiDialog");
    var mini = document.getElementById("u4LaiMiniBar");
    var pill = document.getElementById("u4LaiPill");
    var pillLbl = document.getElementById("u4LaiPillLbl");
    var badge = document.getElementById("u4LaiBadge");
    var titleEl = document.getElementById("u4LaiTitle");
    var voiceBtn = document.getElementById("u4LaiVoiceBtn");
    var muteBtn = document.getElementById("u4LaiMuteBtn");
    var closeBtn = document.getElementById("u4LaiCloseBtn");
    var miniMute = document.getElementById("u4LaiMiniMute");
    var miniOpen = document.getElementById("u4LaiMiniOpen");
    var miniEnd = document.getElementById("u4LaiMiniEnd");
    var inp = document.getElementById("u4LaiInput");
    var noteBtn = document.getElementById("u4LaiNoteBtn");
    var photoBtn = document.getElementById("u4LaiPhotoBtn");
    var camBtn = document.getElementById("u4LaiCamBtn");
    var photoThumb = document.getElementById("u4LaiPhotoThumb");
    var photoClear = document.getElementById("u4LaiPhotoClear");
    var sendBtn = root ? root.querySelector(".u4-lai-send") : null;
    var chips = document.getElementById("u4LaiChips");

    if (root) {
      root.setAttribute("data-live", state.liveActive ? "on" : "off");
      root.setAttribute("data-open", state.open ? "true" : "false");
      root.setAttribute("data-lang", state.lang);
    }
    if (dlg) {
      dlg.hidden = !state.open;
      dlg.setAttribute("aria-label", L("Unit 4 Live AI Guidance", "Guía de IA en vivo Unidad 4", "Голосовой ИИ Кв. 4"));
    }
    if (mini) mini.hidden = !state.liveActive || state.open;
    if (pill) pill.setAttribute("aria-expanded", state.open ? "true" : "false");
    if (pillLbl) pillLbl.textContent = L("Live Voice / AI", "Voz en Vivo / IA", "Живой Голос / ИИ");
    if (pill) {
      /* On a phone (< 480px) the launcher shows only its icon; its name keeps the words. */
      var pillName = L("Live Voice / AI", "Voz en Vivo / IA", "Живой Голос / ИИ");
      pill.setAttribute("aria-label", pillName);
      pill.title = pillName;
    }
    if (badge) badge.textContent = state.liveConnecting ? "..." : (state.liveActive ? "LIVE" : L("VOICE", "VOZ", "ГОЛОС"));
    if (titleEl) titleEl.textContent = L("Live Voice & AI · Unit 4", "Voz en Vivo e IA · Unidad 4", "Живой Голос и ИИ · Кв. 4");
    if (closeBtn) closeBtn.setAttribute("aria-label", L("Close AI Helper", "Cerrar ayuda IA", "Закрыть ИИ-помощник"));

    if (voiceBtn) {
      voiceBtn.setAttribute("aria-pressed", state.liveActive ? "true" : "false");
      voiceBtn.textContent = state.liveConnecting
        ? L("Connecting...", "Conectando...", "Подключение…")
        : (state.liveActive ? L("End", "Detener", "Стоп") : L("🎙 Live Voice", "🎙 Voz en Vivo", "🎙 Живой Голос"));
    }
    if (muteBtn) {
      muteBtn.hidden = !state.liveActive;
      muteBtn.setAttribute("aria-pressed", state.muted ? "true" : "false");
      muteBtn.textContent = state.muted
        ? L("Unmute", "Activar", "Вкл. микр.")
        : L("Mute", "Silenciar", "Микрофон выкл.");
    }
    if (miniMute) {
      miniMute.setAttribute("aria-pressed", state.muted ? "true" : "false");
      miniMute.textContent = state.muted
        ? L("🔇 Muted", "🔇 Silenciado", "🔇 Микрофон выкл.")
        : L("🎙 Mute", "🎙 Silenciar", "🎙 Выкл. микр.");
    }
    if (miniOpen) miniOpen.textContent = L("Open", "Abrir", "Открыть");
    if (miniEnd) miniEnd.textContent = L("End", "Fin", "Стоп");
    if (noteBtn) {
      noteBtn.classList.toggle("is-active", state.noteMode);
      noteBtn.title = L("Field note or session minutes (to-triage)", "Nota de obra o minuta de sesión (to-triage)", "Заметка или протокол встречи (to-triage)");
      noteBtn.setAttribute("aria-label", noteBtn.title);
    }
    var noteMeta = document.getElementById("u4LaiNoteMeta");
    if (noteMeta) {
      noteMeta.hidden = !state.noteMode;
      Array.prototype.slice.call(noteMeta.querySelectorAll("[data-note-kind]")).forEach(function (b) {
        var k = b.getAttribute("data-note-kind");
        var on = k === state.noteKind;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
        if (k === "session_minutes") b.textContent = L("Session Minutes", "Minuta Sesión", "Протокол");
        else b.textContent = L("Field Note", "Nota Obra", "Заметка");
      });
      Array.prototype.slice.call(noteMeta.querySelectorAll("[data-note-who]")).forEach(function (b) {
        var w = b.getAttribute("data-note-who");
        var onW = String(state.noteWho || "").toLowerCase() === String(w || "").toLowerCase();
        b.classList.toggle("is-active", onW);
        b.setAttribute("aria-pressed", onW ? "true" : "false");
      });
    }
    if (photoBtn) {
      photoBtn.title = L("Photo", "Foto", "Фото");
      photoBtn.setAttribute("aria-label", photoBtn.title);
    }
    if (camBtn) {
      camBtn.title = L("Camera", "Cámara", "Камера");
      camBtn.setAttribute("aria-label", camBtn.title);
    }
    if (photoThumb) photoThumb.alt = L("Attached site photo", "Foto adjunta de obra", "Прикреплённое фото");
    if (photoClear) photoClear.setAttribute("aria-label", L("Remove photo", "Quitar foto", "Удалить фото"));
    if (sendBtn) {
      var sendLbl = L("Send", "Enviar", "Отправить");
      sendBtn.setAttribute("aria-label", sendLbl);
      sendBtn.title = sendLbl;
    }
    if (chips) chips.hidden = state.hasUserMsg;
    if (inp) {
      inp.placeholder = state.noteMode
        ? (state.noteKind === "session_minutes"
            ? L("Log session minutes / decisions (saved to to-triage)...", "Escribe acuerdos o notas de sesión (a to-triage)...", "Запишите итоги сессии (в to-triage)…")
            : L("Type field measurement or site note (to-triage)...", "Escribe nota o medida para to-triage...", "Введите замер или заметку с объекта…"))
        : L("Ask about this plan, STATUS-NOW, or recent notes...", "Pregunta sobre este plano, STATUS-NOW o notas...", "Спросите о плане, статусе или заметках…");
    }

    var welcomeEl = root ? root.querySelector('[data-u4-msg-kind="welcome"]') : null;
    if (welcomeEl && !state.hasUserMsg) {
      welcomeEl.textContent = greetingText();
    }
    if (!state.liveActive && !state.liveConnecting && state.open) {
      setStatus(idleStatusText());
    } else if (state.liveActive) {
      setStatus(state.muted
        ? L("Microphone muted.", "Micrófono silenciado.", "Микрофон выкл.")
        : L("Listening live...", "Escuchando en vivo...", "Слушаю…"));
    }

    renderChips();
  }

  function renderChips() {
    var box = document.getElementById("u4LaiChips");
    if (!box) return;
    var prompts = typeof cfg.quickPrompts === "function"
      ? cfg.quickPrompts(state.lang)
      : (Array.isArray(cfg.quickPrompts) ? cfg.quickPrompts : [
          L("Where do I start & what wire gauge?", "¿Dónde empiezo y qué calibre usar?", "С чего начать и какой кабель?"),
          L("What holds & STATUS-NOW updates apply?", "¿Qué pausas y notas recientes aplican?", "Какие паузы и обновления статуса?"),
          L("What must we photograph before drywall?", "¿Qué fotos tomar antes de cerrar?", "Какие фото сделать до зашивки?")
        ]);
    box.innerHTML = (prompts || []).slice(0, 3).map(function (p) {
      return '<button type="button" class="u4-lai-chip">' + escHtml(p) + "</button>";
    }).join("");
    Array.prototype.slice.call(box.querySelectorAll(".u4-lai-chip")).forEach(function (btn) {
      btn.addEventListener("click", function () {
        state.noteMode = false;
        syncUi();
        handleUserText(btn.textContent);
      });
    });
  }

  function buildSingleLangContext() {
    var extra = "";
    if (typeof cfg.getContext === "function") {
      try { extra = String(cfg.getContext(state.lang) || ""); } catch (_) {}
    }
    var ctrlSummary = "";
    var ctrlStateJson = "";
    if (window.U4PlanControl && typeof window.U4PlanControl.getState === "function") {
      try {
        var st = window.U4PlanControl.getState();
        if (st && st.summary && extra.indexOf(st.summary) < 0) ctrlSummary = " " + st.summary;
        if (st) ctrlStateJson = " LiveState=" + JSON.stringify(st).slice(0, 600);
      } catch (_) {}
    }
    var revStr = "";
    if (window.U4PlanNav && typeof window.U4PlanNav.getLastPlanRev === "function") {
      var lr = window.U4PlanNav.getLastPlanRev();
      if (lr) revStr = " [LiveJSON rev=" + lr + "]";
    }
    if (isRu()) {
      return "Активный интерактивный план: " + (cfg.titleRu || cfg.titleEn) + " (" + cfg.planId + ", помещение=" + cfg.room + ")" + revStr + ". " + extra + ctrlSummary + ctrlStateJson;
    }
    if (isEs()) {
      return "Plano interactivo activo: " + cfg.titleEs + " (" + cfg.planId + ", cuarto=" + cfg.room + ")" + revStr + ". " + extra + ctrlSummary + ctrlStateJson;
    }
    return "Active Interactive Plan: " + cfg.titleEn + " (" + cfg.planId + ", room=" + cfg.room + ")" + revStr + ". " + extra + ctrlSummary + ctrlStateJson;
  }

  /* Live grounding from :8791/api/unit4/pm-standup (STATUS-NOW + to-triage/ session minutes/notes) + :8444 plan JSON */
  async function fetchLiveProjectGrounding() {
    var now = Date.now();
    if (state.liveBriefCache && (now - state.liveBriefAt) < 15000) return state.liveBriefCache;
    var summaryParts = [];
    try {
      var ctl = new AbortController();
      var tm = setTimeout(function () { ctl.abort(); }, 1400);
      var planSlug = cfg.planId === "bathroom-tile" ? "bathroom" : cfg.planId;
      var pair = await Promise.all([
        fetch(PM_STANDUP_URL, { signal: ctl.signal }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }),
        fetch(PLAN_EDITS_ORIGIN + "/api/unit4/plans/" + encodeURIComponent(planSlug) + "?live_refresh=1", { cache: "no-store", signal: ctl.signal }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; })
      ]);
      clearTimeout(tm);
      var sb = pair[0];
      var pl = pair[1];
      if (sb && sb.ok) {
        if (sb.statusNowExcerpt) {
          summaryParts.push("STATUS-NOW (live): " + String(sb.statusNowExcerpt).replace(/\s+/g, " ").slice(0, 900));
        }
        var intakeList = Array.isArray(sb.pass1NewIntake) ? sb.pass1NewIntake.slice(0, 8).map(function (it) { return it.name; }).filter(Boolean) : [];
        if (intakeList.length) {
          summaryParts.push("Recent to-triage/ session minutes & field notes: " + intakeList.join(", "));
        }
      }
      if (pl && pl.ok && pl.base_rev) {
        summaryParts.push("Live :8444 plan revision (" + planSlug + "): " + pl.base_rev);
      }
    } catch (_) {}
    state.liveBriefCache = summaryParts.join("\n");
    state.liveBriefAt = now;
    return state.liveBriefCache;
  }

  function stopVoiceSession() {
    state.generation += 1;
    state.liveActive = false;
    state.liveConnecting = false;
    state.muted = false;
    stopAudioPlayback();
    updateRmsBars(0);
    if (state.ws) { try { state.ws.close(); } catch (_) {} state.ws = null; }
    if (state.captureNode) { try { state.captureNode.disconnect(); } catch (_) {} state.captureNode = null; }
    if (state.muteGain) { try { state.muteGain.disconnect(); } catch (_) {} state.muteGain = null; }
    if (state.workletUrl) { try { URL.revokeObjectURL(state.workletUrl); } catch (_) {} state.workletUrl = null; }
    if (state.micStream) {
      state.micStream.getTracks().forEach(function (t) { try { t.stop(); } catch (_) {} });
      state.micStream = null;
    }
    if (state.audioCtx) { try { state.audioCtx.close(); } catch (_) {} state.audioCtx = null; }
    setStatus(idleStatusText());
    syncUi();
  }

  function toggleMute() {
    if (!state.liveActive) return;
    state.muted = !state.muted;
    if (state.micStream) state.micStream.getAudioTracks().forEach(function (t) { t.enabled = !state.muted; });
    if (state.muted) {
      stopAudioPlayback();
      updateRmsBars(0);
      if (state.ws && state.ws.readyState === WebSocket.OPEN) {
        try { state.ws.send(JSON.stringify({ realtimeInput: { audioStreamEnd: true } })); } catch (_) {}
      }
    }
    setStatus(state.muted
      ? L("Microphone muted.", "Micrófono silenciado.", "Микрофон выкл.")
      : L("Listening live...", "Escuchando en vivo...", "Слушаю…"));
    syncUi();
  }

  async function wireMicCapture(ctx, stream, ws, isReadyFn) {
    var srcNode = ctx.createMediaStreamSource(stream);
    var zeroGain = ctx.createGain();
    zeroGain.gain.value = 0;
    state.muteGain = zeroGain;

    function sendChunk(f32) {
      if (!state.liveActive || state.muted || !isReadyFn() || ws.readyState !== WebSocket.OPEN) return;
      var out = downsampleBoxAvg16k(f32, ctx.sampleRate);
      updateRmsBars(out.rms);
      ws.send(JSON.stringify({ realtimeInput: { audio: { mimeType: "audio/pcm;rate=16000", data: out.base64 } } }));
    }

    if (ctx.audioWorklet && typeof AudioWorkletNode === "function") {
      try {
        var workletCode =
          "class U4PcmCap extends AudioWorkletProcessor {" +
          "  constructor(){ super(); this._buf = []; this._len = 0; }" +
          "  process(inputs){" +
          "    const ch = inputs[0] && inputs[0][0];" +
          "    if (!ch) return true;" +
          "    this._buf.push(new Float32Array(ch)); this._len += ch.length;" +
          "    if (this._len >= 1024){" +
          "      const out = new Float32Array(this._len); let off = 0;" +
          "      for (const b of this._buf){ out.set(b, off); off += b.length; }" +
          "      this._buf = []; this._len = 0;" +
          "      this.port.postMessage(out, [out.buffer]);" +
          "    }" +
          "    return true;" +
          "  }" +
          "}" +
          "registerProcessor('u4-pcm-cap', U4PcmCap);";
        var blob = new Blob([workletCode], { type: "application/javascript" });
        state.workletUrl = URL.createObjectURL(blob);
        await ctx.audioWorklet.addModule(state.workletUrl);
        var wn = new AudioWorkletNode(ctx, "u4-pcm-cap");
        wn.port.onmessage = function (ev) {
          if (ev.data) sendChunk(ev.data);
        };
        state.captureNode = wn;
        srcNode.connect(wn);
        wn.connect(zeroGain);
        zeroGain.connect(ctx.destination);
        return;
      } catch (_) {
        /* Fallback to ScriptProcessorNode(1024) -> GainNode(0) */
      }
    }

    var proc = ctx.createScriptProcessor(1024, 1, 1);
    state.captureNode = proc;
    proc.onaudioprocess = function (aev) {
      sendChunk(aev.inputBuffer.getChannelData(0));
    };
    srcNode.connect(proc);
    proc.connect(zeroGain);
    zeroGain.connect(ctx.destination);
  }

  // W3 (P5, 2026-12-04): declare and accept only what THIS page can really do. The
  // shared backend setup lists the full wiki-shell set; capabilities are read from the
  // page's actual controllers, and the same list drives declaration and dispatch.
  var WIKI_SHELL_ONLY_TOOLS = ["open_document", "focus_section", "go_to_document_page", "load_pm_skill", "apply_pm_action"];

  function cleanContainerTextAndSvgCallouts(container, maxLen) {
    if (!container) return "";
    var clone = container.cloneNode(true);
    Array.prototype.slice.call(clone.querySelectorAll(
      ".u4-pin-bar, .u4-pin-pop, .u4-pin-toast, #u4PinFloatingPill, .u4-live-ai-root, script, style"
    )).forEach(function (n) { if (n.parentNode) n.parentNode.removeChild(n); });
    var svgLabels = [];
    var seenSvg = {};
    Array.prototype.slice.call(clone.querySelectorAll("svg text, svg title")).forEach(function (t) {
      var s = String(t.textContent || "").replace(/\s+/g, " ").trim();
      if (s && s.length >= 2 && !seenSvg[s]) {
        seenSvg[s] = true;
        svgLabels.push(s);
      }
    });
    Array.prototype.slice.call(clone.querySelectorAll("svg")).forEach(function (sv) {
      if (sv.parentNode) sv.parentNode.removeChild(sv);
    });
    var prose = String(clone.textContent || "").replace(/\s+/g, " ").trim();
    var combined = prose;
    if (svgLabels.length) {
      combined = (prose ? (prose + " | Drawing callouts: ") : "Drawing callouts: ") + svgLabels.join(" · ");
    }
    return combined.slice(0, maxLen || 5200);
  }

  function extractVisiblePlanScreenText(maxChars) {
    var limit = maxChars || 5200;
    if (typeof document === "undefined" || !document.body) return "";
    var candidates = Array.prototype.slice.call(document.querySelectorAll(
      "section.sheet, .sheet-page, .pk-cover, .u4h-step-card, .u4b-card, section"
    )).filter(function (el) {
      if (!el || el.hidden || el.closest("[hidden], .u4-live-ai-root, .u4-pin-bar, .u4-pin-pop")) return false;
      if (el.tagName === "SECTION" && !el.classList.contains("sheet") && el.querySelector("section.sheet, .sheet-page")) return false;
      return true;
    });
    var rawSecs = candidates.filter(function (el) {
      return !candidates.some(function (other) { return other !== el && other.contains(el); });
    });
    if (!rawSecs.length) {
      var rootEl = document.getElementById("u4hBody") || document.querySelector("main") || document.body;
      return cleanContainerTextAndSvgCallouts(rootEl, limit);
    }
    var vh = (typeof window !== "undefined" && window.innerHeight) ? window.innerHeight : 844;
    var scored = rawSecs.map(function (el, idx) {
      var r = el.getBoundingClientRect();
      var overlap = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      var dist = r.bottom < 0 ? (-r.bottom) : (r.top > vh ? (r.top - vh) : 0);
      return { el: el, idx: idx, overlap: overlap, dist: dist, height: r.height };
    }).filter(function (it) { return it.height > 16; });
    scored.sort(function (a, b) {
      var aVis = a.overlap > 24 ? 1 : 0;
      var bVis = b.overlap > 24 ? 1 : 0;
      if (aVis !== bVis) return bVis - aVis;
      if (aVis && Math.abs(b.overlap - a.overlap) > 40) return b.overlap - a.overlap;
      if (!aVis && Math.abs(a.dist - b.dist) > 40) return a.dist - b.dist;
      return a.idx - b.idx;
    });
    var chunks = [];
    var used = 0;
    for (var i = 0; i < scored.length && used < limit - 120; i++) {
      var secEl = scored[i].el;
      var secTag = secEl.id ? ("[" + secEl.id + "] ") : "";
      var txt = cleanContainerTextAndSvgCallouts(secEl, limit - used - secTag.length);
      if (txt) {
        var entry = secTag + txt;
        chunks.push(entry);
        used += entry.length + 3;
      }
    }
    return chunks.join(" \n ").slice(0, limit);
  }

  function captureStaticPlanSnapshot(opts) {
    opts = opts || {};
    if (window.U4PlanNav && typeof window.U4PlanNav.captureActivePlanSnapshot === "function") {
      return window.U4PlanNav.captureActivePlanSnapshot(opts);
    }
    var vh = (typeof window !== "undefined" && window.innerHeight) ? window.innerHeight : 844;
    var svgs = Array.prototype.slice.call(document.querySelectorAll("svg")).filter(function (s) {
      if (!s || s.closest(".u4-live-ai-root, .u4-pin-bar, .u4-pin-pop, #u4PinFloatingPill")) return false;
      var r = s.getBoundingClientRect();
      return r.width >= 60 && r.height >= 60;
    });
    var bestSvg = null;
    var bestScore = -1e9;
    svgs.forEach(function (s) {
      var r = s.getBoundingClientRect();
      var overlap = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      var score = overlap * 10 + Math.min(400, r.width) - (overlap === 0 ? Math.abs(r.top) : 0);
      if (score > bestScore) { bestScore = score; bestSvg = s; }
    });
    var secHeading = "";
    if (bestSvg) {
      var hostSec = bestSvg.closest("section.sheet, .sheet-page, .pk-cover, section");
      var hEl = hostSec ? hostSec.querySelector("h1, h2, h3") : null;
      if (hEl) secHeading = String(hEl.textContent || "").replace(/\s+/g, " ").trim();
    }
    var label = opts.label || ((cfg.titleEn || cfg.planId) + (secHeading ? (" — " + secHeading) : ""));

    return new Promise(function (resolve) {
      function fallbackSummaryCanvas() {
        var c = document.createElement("canvas");
        c.width = 800;
        c.height = 420;
        var ctx = c.getContext("2d");
        ctx.fillStyle = "#ffffff";
        ctx.fillRect(0, 0, c.width, c.height);
        ctx.strokeStyle = "#1f5f7a";
        ctx.lineWidth = 4;
        ctx.strokeRect(12, 12, c.width - 24, c.height - 24);
        ctx.fillStyle = "#1d2326";
        ctx.font = "bold 22px sans-serif";
        ctx.fillText(String(label || "Unit 4 Plan Sheet").slice(0, 64), 32, 64);
        ctx.font = "15px sans-serif";
        ctx.fillStyle = "#3f4a4e";
        var snip = extractVisiblePlanScreenText(320);
        ctx.fillText(snip.slice(0, 92), 32, 112);
        if (snip.length > 92) ctx.fillText(snip.slice(92, 184), 32, 140);
        if (snip.length > 184) ctx.fillText(snip.slice(184, 276), 32, 168);
        var dataUrl = c.toDataURL("image/jpeg", 0.85);
        resolve({
          ok: true, synthetic: true, dataUrl: dataUrl, base64: dataUrl.split(",")[1] || "", mimeType: "image/jpeg",
          width: c.width, height: c.height, planId: cfg.planId, step: "", wall: secHeading, label: label
        });
      }

      if (!bestSvg) {
        fallbackSummaryCanvas();
        return;
      }
      try {
        var svgRectInit = bestSvg.getBoundingClientRect();
        var vb = bestSvg.viewBox && bestSvg.viewBox.baseVal;
        var vbW = (vb && vb.width) ? vb.width : (svgRectInit.width || 640);
        var vbH = (vb && vb.height) ? vb.height : (svgRectInit.height || 420);
        var outW = Math.min(1200, Math.max(640, Math.round(vbW * 1.6)));
        var outH = Math.max(320, Math.round((outW / Math.max(1, vbW)) * vbH));
        if (outH > 1600) {
          var scaleDown = 1600 / outH;
          outH = 1600;
          outW = Math.max(320, Math.round(outW * scaleDown));
        }

        var clone = bestSvg.cloneNode(true);
        clone.setAttribute("xmlns", "http://www.w3.org/2000/svg");
        clone.setAttribute("width", String(outW));
        clone.setAttribute("height", String(outH));
        if (!clone.getAttribute("viewBox")) clone.setAttribute("viewBox", "0 0 " + vbW + " " + vbH);
        var pageCss = Array.prototype.slice.call(document.querySelectorAll("style")).map(function (st) {
          return st.textContent || "";
        }).join("\n");
        var styleEl = document.createElementNS("http://www.w3.org/2000/svg", "style");
        styleEl.textContent = pageCss + "\ntext{font-family:'IBM Plex Sans',-apple-system,BlinkMacSystemFont,Arial,sans-serif;}";
        clone.insertBefore(styleEl, clone.firstChild);

        var xml = new XMLSerializer().serializeToString(clone);
        var svgDataUrl = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(xml);
        var img = new Image();
        img.onload = function () {
          try {
            var svgRect = bestSvg.getBoundingClientRect();
            var canvas = document.createElement("canvas");
            canvas.width = outW;
            canvas.height = outH;
            var ctx = canvas.getContext("2d");
            ctx.fillStyle = "#ffffff";
            ctx.fillRect(0, 0, outW, outH);
            ctx.drawImage(img, 0, 0, outW, outH);
            Array.prototype.slice.call(document.querySelectorAll(".u4-pin-dot")).forEach(function (dot, idx) {
              var dr = dot.getBoundingClientRect();
              var cxClient = dr.left + dr.width * 0.5;
              var cyClient = dr.top + dr.height * 0.5;
              if (svgRect.width > 0 && svgRect.height > 0 &&
                  cxClient >= svgRect.left && cxClient <= svgRect.right &&
                  cyClient >= svgRect.top && cyClient <= svgRect.bottom) {
                var px = ((cxClient - svgRect.left) / svgRect.width) * outW;
                var py = ((cyClient - svgRect.top) / svgRect.height) * outH;
                ctx.save();
                ctx.beginPath();
                ctx.arc(px, py, 14, 0, Math.PI * 2);
                ctx.fillStyle = "#c0392b";
                ctx.fill();
                ctx.lineWidth = 2.5;
                ctx.strokeStyle = "#ffffff";
                ctx.stroke();
                ctx.fillStyle = "#ffffff";
                ctx.font = "bold 12px sans-serif";
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                ctx.fillText(String(idx + 1), px, py + 0.5);
                ctx.restore();
              }
            });
            var dataUrl = canvas.toDataURL("image/jpeg", 0.86);
            resolve({
              ok: true, dataUrl: dataUrl, base64: dataUrl.split(",")[1] || "", mimeType: "image/jpeg",
              width: outW, height: outH, planId: cfg.planId, step: "", wall: secHeading, label: label
            });
          } catch (_) {
            fallbackSummaryCanvas();
          }
        };
        img.onerror = function () { fallbackSummaryCanvas(); };
        img.src = svgDataUrl;
      } catch (_) {
        fallbackSummaryCanvas();
      }
    });
  }

  function standaloneCapabilities() {
    var pc = window.U4PlanControl || {};
    var nav = window.U4PlanNav || {};
    var zp = window.U4ZoomPan || {};
    var caps = [
      "query_wiki_and_backend_knowledge", "search_project_knowledge", "query_todoist_cards",
      "get_pm_standup_brief", "show_room_renders", "set_language", "navigate_room",
      "read_active_document", "fill_draft_note", "submit_voice_memo",
      "propose_wiki_or_plan_edit", "log_field_note", "log_session_minutes"
    ];
    if (typeof pc.showView === "function" || typeof nav.planUrl === "function" || typeof zp.setPrimaryZoom === "function") caps.push("show_plan_view");
    if (typeof pc.applyChange === "function" || typeof zp.setPrimaryZoom === "function") caps.push("update_plan_state");
    if (typeof document !== "undefined" || typeof nav.captureActivePlanSnapshot === "function") {
      caps.push("capture_screen_snapshot", "capture_snapshot");
    }
    return caps;
  }

  function isStandaloneSupportedTool(name) {
    return standaloneCapabilities().indexOf(String(name || "")) >= 0;
  }

  // A controller result counts as success unless it explicitly says otherwise: false, or
  // an object with ok/success/applied === false. undefined (legacy) and state objects succeed.
  function controllerSucceeded(ret) {
    if (ret === false) return false;
    if (ret && typeof ret === "object" && (ret.ok === false || ret.success === false || ret.applied === false)) return false;
    return true;
  }

  function rejectedResult(name, ret) {
    return {
      ok: false,
      code: "PLAN_REJECTED_CHANGE",
      action: name,
      performed: false,
      controllerResult: (ret && typeof ret === "object") ? ret : false,
      message: "The plan did not accept that change (for example an unknown step, wall, action or value). Say so; do not report it as done."
    };
  }

  function currentPlanState() {
    return (window.U4PlanControl && typeof window.U4PlanControl.getState === "function") ? window.U4PlanControl.getState() : { planId: cfg.planId };
  }

  function unsupportedResult(name, message) {
    return {
      ok: false,
      code: "UNSUPPORTED_ON_STANDALONE_PLAN",
      action: name,
      performed: false,
      message: message || "This action is not available on this page. Say so; do not report it as done.",
      supportedActions: standaloneCapabilities()
    };
  }

  function filterSetupToolsForStandalone(setupPayload) {
    if (!setupPayload || !Array.isArray(setupPayload.tools)) return setupPayload;
    setupPayload.tools = setupPayload.tools.map(function (t) {
      if (!t || !Array.isArray(t.functionDeclarations)) return t;
      return Object.assign({}, t, {
        functionDeclarations: t.functionDeclarations.filter(function (fd) { return fd && isStandaloneSupportedTool(fd.name); })
      });
    }).filter(function (t) { return !(t && Array.isArray(t.functionDeclarations) && !t.functionDeclarations.length); });
    return setupPayload;
  }

  async function executeToolCall(fc, ws) {
    var name = String(fc.name || "");
    var args = (fc.args && typeof fc.args === "object") ? fc.args : {};
    var respObj = { ok: true };

    try {
      if (!isStandaloneSupportedTool(name)) {
        respObj = unsupportedResult(name, WIKI_SHELL_ONLY_TOOLS.indexOf(name) >= 0
          ? "This standalone plan page cannot do that. Say so, and offer navigate_room to return to the wiki, where documents and PM actions are available."
          : null);
      } else if (name === "show_plan_view") {
        if (args.plan && args.plan !== cfg.planId && window.U4PlanNav) {
          var targetUrl = window.U4PlanNav.planUrl(args.plan);
          if (args.step) targetUrl += "&step=" + encodeURIComponent(args.step);
          if (args.wall) targetUrl += "&wall=" + encodeURIComponent(args.wall);
          if (args.zoom) targetUrl += "&zoom=" + encodeURIComponent(args.zoom);
          respObj = { ok: true, navigating: args.plan, url: targetUrl };
          setTimeout(function () { window.location.href = targetUrl; }, 250);
        } else {
          var viewTried = false, viewOk = false, viewRet, zoomOk = null;
          if (window.U4PlanControl && typeof window.U4PlanControl.showView === "function") {
            viewTried = true;
            viewRet = window.U4PlanControl.showView(args);
            viewOk = controllerSucceeded(viewRet);
          }
          if (args.zoom != null && args.zoom !== "" && window.U4ZoomPan && typeof window.U4ZoomPan.setPrimaryZoom === "function") {
            zoomOk = window.U4ZoomPan.setPrimaryZoom(args.zoom) !== false;
          }
          if (viewOk || zoomOk) {
            respObj = { ok: true, performed: true, viewApplied: viewTried ? viewOk : null, zoomApplied: zoomOk, state: currentPlanState() };
          } else if (viewTried || zoomOk === false) {
            respObj = rejectedResult(name, viewRet);
          } else {
            respObj = unsupportedResult(name, "This page cannot change its view that way; only the controls shown on it are available.");
          }
        }
      } else if (name === "update_plan_state") {
        var wantsZoom = String(args.action || "").toLowerCase() === "zoom" || String(args.target || "").toLowerCase() === "zoom";
        var ctrlTried = false, ctrlOk = false, ctrlRet, zoomDone = null;
        if (window.U4PlanControl && typeof window.U4PlanControl.applyChange === "function") {
          ctrlTried = true;
          ctrlRet = window.U4PlanControl.applyChange(args);
          ctrlOk = controllerSucceeded(ctrlRet);
        }
        if (wantsZoom && window.U4ZoomPan && typeof window.U4ZoomPan.setPrimaryZoom === "function") {
          zoomDone = window.U4ZoomPan.setPrimaryZoom(args.value) !== false;
        }
        if (ctrlOk || zoomDone) {
          // Controller and zoom fallback are reported separately.
          respObj = { ok: true, performed: true, controllerApplied: ctrlTried ? ctrlOk : null, zoomApplied: zoomDone, state: currentPlanState() };
        } else if (ctrlTried || zoomDone === false) {
          respObj = rejectedResult(name, ctrlRet);
        } else {
          respObj = unsupportedResult(name, "This page cannot change that plan state; only zoom works here. Say so; do not report it as done.");
        }
      } else if (name === "capture_screen_snapshot" || name === "capture_snapshot") {
        var snap = await captureStaticPlanSnapshot(args);
        if (snap && snap.base64 && snap.base64.length > 100) {
          appendSnapshotCard(snap.dataUrl, snap.label);
          if (ws && ws.readyState === WebSocket.OPEN) {
            ws.send(JSON.stringify({
              realtimeInput: { video: { mimeType: snap.mimeType || "image/jpeg", data: snap.base64 } }
            }));
          }
          respObj = { ok: true, captured: true, synthetic: Boolean(snap.synthetic), label: snap.label, planId: snap.planId || cfg.planId, step: snap.step || "", wall: snap.wall || "", width: snap.width, height: snap.height };
        } else {
          respObj = { ok: false, error: "snapshot_unavailable" };
        }
      } else if (name === "query_wiki_and_backend_knowledge" || name === "search_project_knowledge") {
        var q = args.query || args.q || "";
        var r = args.room || cfg.room;
        var scScope = args.scope || "all";
        var kRes = await fetch(KNOWLEDGE_URL + "?q=" + encodeURIComponent(q) + "&room=" + encodeURIComponent(r) + "&scope=" + encodeURIComponent(scScope));
        if (kRes.ok) {
          var kJson = await kRes.json();
          var kHits = ((kJson && (kJson.results || kJson.matches)) || []).slice(0, 5).map(function (it) {
            var snip = String(it.snippet || it.excerpt || "").slice(0, 1100);
            return { id: it.id, room: it.room, title: it.title, snippet: snip, excerpt: snip };
          });
          respObj = { ok: true, count: kHits.length, results: kHits };
        } else {
          respObj = { ok: false, fallback: buildSingleLangContext() };
        }
      } else if (name === "query_todoist_cards") {
        var tdRes = await fetch(BACKEND_ORIGIN + "/api/unit4/todoist");
        var tdJson = tdRes.ok ? await tdRes.json() : {};
        var wantRoom = String(args.room || cfg.room || "all").toLowerCase();
        var kw = String(args.query || "").toLowerCase();
        var cards = [];
        ((tdJson && tdJson.rooms) || []).forEach(function (rm) {
          if (wantRoom !== "all" && String(rm.key || "").toLowerCase() !== wantRoom) return;
          ((rm && rm.items) || []).forEach(function (it) {
            if (args.status === "open" && it.done) return;
            if (args.status === "done" && !it.done) return;
            var txt = isRu() ? (it.ru || it.en) : (isEs() ? (it.es || it.en) : it.en);
            if (kw && String(txt).toLowerCase().indexOf(kw) < 0) return;
            cards.push({ room: rm.key, done: !!it.done, text: txt });
          });
        });
        respObj = { ok: true, count: cards.length, items: cards.slice(0, 12) };
      } else if (name === "get_pm_standup_brief") {
        var sbRes = await fetch(BACKEND_ORIGIN + "/api/unit4/pm-standup");
        var sb = sbRes.ok ? await sbRes.json() : {};
        respObj = { ok: sbRes.ok, statusNowExcerpt: String(sb.statusNowExcerpt || "").slice(0, 2400), roomChecklistSummary: sb.roomChecklistSummary || [] };
      } else if (name === "show_room_renders") {
        var rrRes = await fetch(BACKEND_ORIGIN + "/api/unit4/renders?room=" + encodeURIComponent(args.room || cfg.room || "all"));
        var rr = rrRes.ok ? await rrRes.json() : {};
        var renList = (rr && rr.renders) || [];
        renList.slice(0, 3).forEach(function (ren) {
          appendSnapshotCard(ren.thumbUrl || ren.driveUrl, L(ren.titleEn, ren.titleEs || ren.titleEn, ren.titleRu || ren.titleEn));
        });
        respObj = { ok: rrRes.ok, count: renList.length };
      } else if (name === "set_language") {
        var nl = normLang(args.language || args.lang || "en");
        state.lang = nl;
        if (window.U4PlanNav && typeof window.U4PlanNav.setLang === "function") {
          window.U4PlanNav.setLang(nl);
        }
        syncUi();
        respObj = { ok: true, language: nl };
      } else if (name === "navigate_room") {
        var dr = String(args.room || "home");
        setTimeout(function () { window.location.href = "../../index.html?lang=" + encodeURIComponent(state.lang) + "#" + encodeURIComponent(dr); }, 250);
        respObj = { ok: true, navigatingToRoom: dr };
      } else if (name === "read_active_document") {
        respObj = {
          ok: true,
          planId: cfg.planId,
          room: cfg.room,
          context: buildSingleLangContext(),
          screenText: extractVisiblePlanScreenText(5200)
        };
      } else if (name === "fill_draft_note") {
        state.noteMode = true;
        syncUi();
        var dIn = document.getElementById("u4LaiInput");
        if (dIn) dIn.value = String(args.text || "");
        respObj = { ok: true, draftFilled: true, nextStep: "Read back in 1 short sentence and confirm before submitting." };
      } else if (name === "submit_voice_memo" || name === "propose_wiki_or_plan_edit" || name === "log_field_note" || name === "log_session_minutes") {
        if (name !== "log_field_note" && name !== "log_session_minutes" && !args.spoken_confirmation) {
          state.noteMode = true;
          syncUi();
          var pIn = document.getElementById("u4LaiInput");
          if (pIn) pIn.value = String(args.verbatim_request || args.text || args.new_value || "");
          respObj = { ok: false, needsConfirmation: true, message: "Read back room, item, value, and boundary first." };
        } else {
          var isMinTool = name === "log_session_minutes" || args.edit_kind === "session_minutes";
          var pb = {
            room: args.room || cfg.room,
            edit_kind: args.edit_kind || (name === "propose_wiki_or_plan_edit" ? "plan_correction" : (isMinTool ? "session_minutes" : "field_note")),
            note_type: isMinTool ? "session_minutes" : "field_note",
            kind: isMinTool ? "Session Minutes" : "Field Note",
            targetDriveFolderName: "to-triage",
            senderName: args.senderName || args.author || state.noteWho || "",
            participants: args.participants || args.senderName || state.noteWho || "",
            target_item: args.target_item || args.item || "",
            new_value: args.new_value || args.measurement || "",
            measure_boundary: args.measure_boundary || args.datum || "n_a",
            verbatim_request: args.verbatim_request || args.text || args.summary || "",
            text: args.text || args.verbatim_request || args.summary || "",
            language: normLang(args.language || state.lang),
            spoken_confirmation: true
          };
          if (state.stagedPhoto && state.stagedPhoto.dataUrl) {
            pb.photo = { name: state.stagedPhoto.name || "site-photo.jpg", type: state.stagedPhoto.mime || "image/jpeg", data: state.stagedPhoto.dataUrl };
          }
          var iRes = await postToUnifiedIntake(pb, "/voice-memo");
          if (iRes.ok) { clearStagedPhoto(); state.noteMode = false; state.liveBriefAt = 0; syncUi(); }
          respObj = { ok: iRes.ok, status: iRes.status, destination: "to-triage" };
        }
      } else {
        respObj = unsupportedResult(name, null);
      }
    } catch (err) {
      respObj = { ok: false, error: String(err && err.message ? err.message : err) };
    }

    return { id: fc.id, name: name, response: respObj };
  }

  async function startVoiceSession(initialPrompt) {
    if (typeof WebSocket !== "function" || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      appendMsg("sys", L(
        "Live audio is not supported in this browser. Use text chat below.",
        "Este navegador no soporta audio en vivo. Usa el chat escrito abajo.",
        "Живой звук не поддерживается в этом браузере. Используйте текстовый чат ниже."
      ));
      return;
    }
    stopVoiceSession();
    var gen = state.generation;
    state.liveConnecting = true;
    setStatus(L("Connecting live voice...", "Conectando voz en vivo...", "Подключение голосового ИИ…"));
    syncUi();

    var speechLocale = isRu() ? "ru-RU" : (isEs() ? "es-MX" : "en-US");

    try {
      /* Wave G: Parallel fetch(voice-token) + getUserMedia (zero serial wait!) */
      var pair = await Promise.all([
        fetch(VOICE_TOKEN_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ room: cfg.room, planId: cfg.planId, uiLanguage: state.lang, speechLocale: speechLocale })
        }).then(function (r) {
          return r.json().catch(function () { return null; }).then(function (d) { return { ok: r.ok, status: r.status, data: d }; });
        }),
        navigator.mediaDevices.getUserMedia({
          audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true, channelCount: 1 }
        })
      ]);

      if (gen !== state.generation) {
        if (pair[1]) pair[1].getTracks().forEach(function (t) { t.stop(); });
        return;
      }

      var tokWrap = pair[0];
      var stream = pair[1];
      if (!tokWrap.ok || !tokWrap.data || !tokWrap.data.wsUrl) {
        stream.getTracks().forEach(function (t) { t.stop(); });
        throw new Error((tokWrap.data && tokWrap.data.error) || ("HTTP " + tokWrap.status));
      }
      var tokData = tokWrap.data;
      state.micStream = stream;

      /* Single shared AudioContext created & resumed AFTER getUserMedia (fixes iOS AVAudioSession suspend!) */
      var AudioCtx = window.AudioContext || window.webkitAudioContext;
      state.audioCtx = new AudioCtx();
      state.audioCtx.addEventListener("statechange", function () {
        if (state.liveActive && state.audioCtx && state.audioCtx.state === "suspended") {
          state.audioCtx.resume().catch(function () {});
        }
      });
      if (state.audioCtx.state === "suspended") await state.audioCtx.resume();
      state.playCursor = state.audioCtx.currentTime;

      var ws = new WebSocket(tokData.wsUrl);
      state.ws = ws;
      var setupDone = false;

      ws.onopen = function () {
        var setupPayload = filterSetupToolsForStandalone(tokData.setup ? Object.assign({}, tokData.setup) : { model: tokData.model || "models/gemini-3.8-live" });
        setupPayload.generationConfig = Object.assign({}, setupPayload.generationConfig || {});
        if (!setupPayload.generationConfig.speechConfig) {
          setupPayload.generationConfig.speechConfig = { languageCode: speechLocale };
        } else if (!setupPayload.generationConfig.speechConfig.languageCode) {
          setupPayload.generationConfig.speechConfig.languageCode = speechLocale;
        }
        setupPayload.inputAudioTranscription = setupPayload.inputAudioTranscription || {};
        setupPayload.outputAudioTranscription = setupPayload.outputAudioTranscription || {};
        setupPayload.contextWindowCompression = setupPayload.contextWindowCompression || { slidingWindow: {} };
        setupPayload.sessionResumption = state.resumptionHandle ? { handle: state.resumptionHandle } : (setupPayload.sessionResumption || {});
        ws.send(JSON.stringify({ setup: setupPayload }));
      };

      ws.onmessage = async function (ev) {
        if (gen !== state.generation) return;
        var raw = typeof ev.data === "string" ? ev.data : await ev.data.text();
        var msg;
        try { msg = JSON.parse(raw); } catch (_) { return; }

        if (msg.setupComplete && !setupDone) {
          setupDone = true;
          state.liveConnecting = false;
          state.liveActive = true;
          setStatus(L("Listening live...", "Escuchando en vivo...", "Слушаю…"));
          syncUi();

          /* Wire mic BEFORE sending initial context so first spoken words are never missed! */
          await wireMicCapture(state.audioCtx, stream, ws, function () { return setupDone; });

          var liveBrief = await fetchLiveProjectGrounding();
          var visibleSheet = extractVisiblePlanScreenText(2200);
          var fullCtx = buildSingleLangContext() +
            (visibleSheet ? ("\nVisible sheet on screen:\n" + visibleSheet) : "") +
            (liveBrief ? ("\n" + liveBrief) : "");
          var ctxPrompt = isRu()
            ? ("Контекст активного плана и to-triage (отвечай только на русском языке ru-RU в 1–2 коротких рабочих фразах, без цен и закрытых данных): " +
                fullCtx + (initialPrompt ? ("\nВопрос: " + initialPrompt) : ""))
            : (isEs()
              ? ("Contexto del plano activo, STATUS-NOW y notas en to-triage (responde en español de México en 1-2 frases concisas, sin precios ni datos privados): " +
                  fullCtx + (initialPrompt ? ("\nPregunta: " + initialPrompt) : ""))
              : ("Active plan, STATUS-NOW & to-triage session/field context (reply in English only in 1-2 concise sentences; never mention prices): " +
                  fullCtx + (initialPrompt ? ("\nQuestion: " + initialPrompt) : "")));

          ws.send(JSON.stringify({
            clientContent: {
              turns: [{ role: "user", parts: [{ text: ctxPrompt }] }],
              turnComplete: Boolean(initialPrompt)
            }
          }));
          return;
        }

        if (msg.sessionResumptionUpdate && msg.sessionResumptionUpdate.resumable && msg.sessionResumptionUpdate.newHandle) state.resumptionHandle = String(msg.sessionResumptionUpdate.newHandle);
        if (msg.goAway && state.liveActive && !state.reconnecting) { state.reconnecting = true; setTimeout(function () { state.reconnecting = false; startVoiceSession(""); }, 150); return; }
        /* Full Wave G msg.toolCall handler! */
        if (msg.toolCall && Array.isArray(msg.toolCall.functionCalls)) {
          var responses = [];
          for (var i = 0; i < msg.toolCall.functionCalls.length; i++) {
            responses.push(await executeToolCall(msg.toolCall.functionCalls[i], ws));
          }
          if (ws.readyState === WebSocket.OPEN) {
            ws.send(JSON.stringify({ toolResponse: { functionResponses: responses } }));
          }
          return;
        }

        if (msg.sessionResumptionUpdate && msg.sessionResumptionUpdate.newHandle) {
          state.sessionResumptionHandle = msg.sessionResumptionUpdate.newHandle;
        }
        if (msg.goAway) {
          state.goAwayTimeLeft = msg.goAway.timeLeft || null;
        }
        if (msg.serverContent) {
          var sc = msg.serverContent;
          if (sc.generationComplete) {
            state.streamBubble = null;
          }
          if (sc.interrupted) {
            stopAudioPlayback();
            state.streamBubble = null;
          }
          if (!state.muted && sc.inputTranscription && sc.inputTranscription.text) {
            appendStreamChunk("user", sc.inputTranscription.text);
          }
          if (sc.outputTranscription && sc.outputTranscription.text) {
            appendStreamChunk("ai", sc.outputTranscription.text);
          }
          if (sc.modelTurn && Array.isArray(sc.modelTurn.parts)) {
            sc.modelTurn.parts.forEach(function (pt) {
              if (pt && pt.inlineData && pt.inlineData.data && String(pt.inlineData.mimeType || "").indexOf("audio/pcm") === 0) {
                playBase64Pcm24k(pt.inlineData.data);
              } else if (pt && pt.text && !pt.thought && !(sc.outputTranscription && sc.outputTranscription.text)) {
                appendStreamChunk("ai", pt.text);
              }
            });
          }
          if (sc.turnComplete || sc.generationComplete) {
            state.streamBubble = null;
            state.streamRole = "";
          }
        }
      };

      ws.onerror = function () {
        if (gen !== state.generation) return;
        stopVoiceSession();
        appendMsg("sys", lnaTipText());
      };
      ws.onclose = function () {
        if ((state.liveActive || state.liveConnecting) && gen === state.generation) {
          stopVoiceSession();
        }
      };
    } catch (_) {
      if (gen !== state.generation) return;
      stopVoiceSession();
      appendMsg("sys", lnaTipText());
    }
  }

  function lnaTipText() {
    return L(
      "Live helper blocked by browser? Open Site Settings → Local network access → Allow. Built-in plan guidance still works.",
      "Si el navegador bloquea la conexión en vivo, toca Configuración del sitio → Acceso a red local → Permitir. La guía local sigue activa.",
      "Браузер заблокировал соединение? Откройте Настройки сайта → Доступ к локальной сети → Разрешить. Встроенный план продолжает работать."
    );
  }

  async function sendFieldNote(text, opts) {
    opts = opts || {};
    var kindKey = opts.noteKind || state.noteKind || "field_note";
    var isMin = kindKey === "session_minutes";
    var who = String(opts.senderName || state.noteWho || "John").trim();
    var ctrl = (window.U4PlanControl && typeof window.U4PlanControl.getState === "function") ? window.U4PlanControl.getState() : {};
    var tagLbl = isMin
      ? L("🗒 Session Minutes", "🗒 Minuta de Sesión", "🗒 Протокол")
      : L("📝 Field Note", "📝 Nota de Obra", "📝 Заметка");
    appendMsg("user", tagLbl + (who ? (" (" + who + ")") : "") + ": " + text);
    setStatus(L("Saving to to-triage/...", "Guardando en to-triage/...", "Сохранение в to-triage/…"));
    try {
      var prefixedText = (who ? ("[From: " + who + (isMin ? " · Session Minutes" : "") + "]\n") : "") + text;
      var payload = {
        room: opts.room || cfg.room,
        roomKey: opts.room || cfg.room,
        plan_id: cfg.planId,
        step: ctrl.step || "",
        pbp_step: ctrl.pbpStep || "",
        edit_kind: isMin ? "session_minutes" : "field_note",
        note_type: isMin ? "session_minutes" : "field_note",
        kind: isMin ? "Session Minutes" : "Field Note",
        noteType: isMin ? "Session Minutes" : "Field Note",
        targetDriveFolderName: "to-triage",
        senderName: who,
        author: who,
        participants: who,
        summary: "[" + cfg.planId + (isMin ? " · Session Minutes" : "") + (who ? (" · " + who) : "") + "] " + text,
        details: buildSingleLangContext() + "\nFrom: " + who + "\nKind: " + (isMin ? "Session Minutes" : "Field Note") + "\nMessage: " + text,
        text: prefixedText,
        raw: prefixedText,
        verbatim_request: text,
        source: "u4-live-ai-widget",
        source_page: window.location.pathname + window.location.hash,
        language: state.lang,
        ui_language: state.lang
      };
      if (state.stagedPhoto && state.stagedPhoto.dataUrl) {
        payload.photo = { name: state.stagedPhoto.name || "site-photo.jpg", type: state.stagedPhoto.mime || "image/jpeg", data: state.stagedPhoto.dataUrl };
        payload.photo_data_url = state.stagedPhoto.dataUrl;
        payload.photo_filename = state.stagedPhoto.name || "site-photo.jpg";
      }
      var res = await postToUnifiedIntake(payload, "");
      if (!res.ok) throw new Error("HTTP " + res.status);
      clearStagedPhoto();
      state.noteMode = false;
      state.liveBriefAt = 0;
      syncUi();
      appendMsg("ai", isMin
        ? L(
            "✓ Saved to to-triage/ — session minutes logged (" + who + ") for PM & agent pickup.",
            "✓ Guardado en to-triage/ — minuta de sesión registrada (" + who + ").",
            "✓ Сохранено в to-triage/ — протокол записан (" + who + ")."
          )
        : L(
            "✓ Saved to to-triage/ — field note logged (" + who + ") for Tisa & John.",
            "✓ Listo en to-triage/ — nota guardada (" + who + ") para Tisa y John.",
            "✓ Сохранено в to-triage/ — заметка отправлена (" + who + ")."
          ));
      setStatus(L("Saved to to-triage/.", "Guardado en to-triage/.", "Сохранено в to-triage/."));
      return { ok: true, destination: "to-triage", kind: payload.edit_kind, senderName: who };
    } catch (_) {
      appendMsg("sys", lnaTipText());
      setStatus(L("Could not reach intake right now.", "No se pudo conectar ahora.", "Нет связи с сервером приёма заметок."));
      return { ok: false };
    }
  }

  async function handleUserText(raw) {
    var text = String(raw || "").trim();
    if (!text) return;

    if (state.noteMode) {
      await sendFieldNote(text);
      return;
    }

    appendMsg("user", text);

    if (state.liveActive && state.ws && state.ws.readyState === WebSocket.OPEN) {
      var visLive = extractVisiblePlanScreenText(1800);
      var parts = [{ text: buildSingleLangContext() + (visLive ? ("\nVisible sheet on screen:\n" + visLive) : "") + "\n" + text }];
      if (state.stagedPhoto && state.stagedPhoto.base64) {
        parts.push({ inlineData: { mimeType: state.stagedPhoto.mime || "image/jpeg", data: state.stagedPhoto.base64 } });
        clearStagedPhoto();
      }
      state.ws.send(JSON.stringify({
        clientContent: { turns: [{ role: "user", parts: parts }], turnComplete: true }
      }));
      return;
    }

    setStatus(L("Asking Unit 4 AI Specialist...", "Consultando especialista IA Unidad 4...", "Запрос к ИИ-специалисту Кв. 4…"));
    try {
      var ctrlNow = currentPlanState() || {};
      var visCtx = extractVisiblePlanScreenText(2600);
      var sentPhoto = state.stagedPhoto;
      var specBody = {
        question: text,
        room: cfg.room,
        planId: cfg.planId,
        step: String(ctrlNow.step || ctrlNow.pbpStep || ""),
        uiLanguage: state.lang,
        contextSummary: ((visCtx ? ("Visible sheet on screen:\n" + visCtx + "\n") : "") + buildSingleLangContext().slice(0, 1600)).slice(0, 4200)
      };
      if (sentPhoto && sentPhoto.dataUrl) {
        specBody.photo = {
          name: sentPhoto.name || "site-photo.jpg",
          mimeType: sentPhoto.mime || "image/jpeg",
          dataUrl: sentPhoto.dataUrl
        };
      }
      var spCtl = new AbortController();
      var spTimer = setTimeout(function () { spCtl.abort(); }, 13500);
      var spData = null;
      try {
        var spRes = await fetch(SPECIALIST_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(specBody),
          signal: spCtl.signal
        }).catch(function () { return null; });
        if (spRes && spRes.ok) {
          spData = await spRes.json().catch(function () { return null; });
        }
      } finally {
        clearTimeout(spTimer);
      }
      if (spData && spData.ok && spData.answer) {
        if (sentPhoto && state.stagedPhoto === sentPhoto) clearStagedPhoto();
        appendMsg("ai", String(spData.answer).trim());
        setStatus(L("Ready · Tap 🎙 Live Voice for hands-free or 📝 to save to to-triage.", "Listo · Toca 🎙 Voz en Vivo o 📝 para guardar en to-triage.", "Готов · Нажмите «🎙 Живой Голос» или 📝 для записи в to-triage."));
        return;
      }

      var ctl = new AbortController();
      var timer = setTimeout(function () { ctl.abort(); }, 1600);
      var url = KNOWLEDGE_URL + "?q=" + encodeURIComponent(text) + "&room=" + encodeURIComponent(cfg.room) + "&scope=all";
      var pair = await Promise.all([
        fetch(url, { signal: ctl.signal }).then(function (r) { return r.ok ? r.json() : null; }).catch(function () { return null; }),
        fetchLiveProjectGrounding()
      ]);
      clearTimeout(timer);
      var data = pair[0];
      var liveBrief = pair[1] || "";
      var hits = (data && (data.results || data.matches || data.records)) || [];
      var activeStepCtx = buildSingleLangContext();
      var outBlocks = ["📍 " + activeStepCtx];
      if (hits.length) {
        hits.slice(0, 3).forEach(function (h) {
          var t = h.title || h.heading || h.id || "";
          var s = h.snippet || h.excerpt || h.summary || h.content || "";
          outBlocks.push((t ? "• " + t + ": " : "• ") + String(s).replace(/\s+/g, " ").slice(0, 360));
        });
      }
      if (liveBrief && /status|session|minute|triage|today|tomorrow|john|tisa|standup|hold|nota|pausa/i.test(text)) {
        outBlocks.push("📋 " + liveBrief.slice(0, 480));
      }
      if (outBlocks.length > 1 || hits.length) {
        appendMsg("ai", outBlocks.join("\n\n"));
      } else {
        appendMsg("ai", localFallbackAnswer(liveBrief));
      }
      setStatus(L("Ready · Tap 🎙 Live Voice for hands-free or 📝 to save to to-triage.", "Listo · Toca 🎙 Voz en Vivo o 📝 para guardar en to-triage.", "Готов · Нажмите «🎙 Живой Голос» или 📝 для записи в to-triage."));
    } catch (_) {
      appendMsg("ai", localFallbackAnswer(""));
      setStatus(L("Showing built-in plan guidance.", "Mostrando guía local de este plano.", "Показана встроенная справка плана."));
    }
  }

  function localFallbackAnswer(liveBrief) {
    var ctx = buildSingleLangContext() + (liveBrief ? ("\n\n" + liveBrief.slice(0, 360)) : "");
    return L(
      ctx + "\n\nOpen design or purchase choices always need Tisa's approval. Tap 📝 to log a field note or session minutes to to-triage/.",
      ctx + "\n\nTisa aprueba cualquier cambio abierto de diseño o compra. Toca 📝 para guardar nota o minuta en to-triage/.",
      ctx + "\n\nЛюбые открытые решения требуют подтверждения Тисы. Нажмите 📝 для записи заметки или протокола в to-triage/."
    );
  }

  function clearStagedPhoto() {
    state.stagedPhoto = null;
    var bar = document.getElementById("u4LaiPhotoBar");
    if (bar) bar.hidden = true;
  }

  function handlePhotoFile(file) {
    if (!file) return;
    var reader = new FileReader();
    reader.onload = function () {
      var dataUrl = String(reader.result || "");
      var base64 = dataUrl.indexOf(",") >= 0 ? dataUrl.split(",")[1] : "";
      state.stagedPhoto = { name: file.name, mime: file.type || "image/jpeg", dataUrl: dataUrl, base64: base64 };
      var bar = document.getElementById("u4LaiPhotoBar");
      var img = document.getElementById("u4LaiPhotoThumb");
      var lbl = document.getElementById("u4LaiPhotoName");
      if (img) img.src = dataUrl;
      if (lbl) lbl.textContent = file.name;
      if (bar) bar.hidden = false;
      state.noteMode = true;
      syncUi();
    };
    reader.readAsDataURL(file);
  }

  function forwardToParentAi(mode, promptText, zoneLabel) {
    var ctrl = (window.U4PlanControl && typeof window.U4PlanControl.getState === "function")
      ? window.U4PlanControl.getState()
      : {};
    var aboutPrefix = L("About ", "Sobre ", "По точке ");
    var fullText = (zoneLabel && promptText)
      ? ("[" + zoneLabel + "] " + promptText)
      : (promptText || (zoneLabel ? (aboutPrefix + zoneLabel + ": ") : ""));
    try {
      window.parent.postMessage({
        type: "u4:ai-open",
        mode: mode || "ask",
        noteKind: state.noteKind || "field_note",
        senderName: state.noteWho || "",
        prompt: String(promptText || ""),
        text: fullText,
        locationTag: String(zoneLabel || ""),
        planId: cfg.planId,
        room: cfg.room,
        lang: state.lang,
        step: ctrl.step || "",
        pbpStep: ctrl.pbpStep || "",
        wall: ctrl.wall || "",
        contextSummary: buildSingleLangContext()
      }, parentTargetOrigin());
    } catch (_) {}
  }

  /* The floating launcher can be dragged out of the way of the page (owner rule: floating controls are draggable
     and never cover content). A press that moves less than DRAG_SLOP px stays a tap and opens the helper. A drag moves
     the launcher; the spot is kept per device in localStorage (as a share of the free space, so it stays on the same
     side when the phone turns) and clamped to the viewport on load and on resize. Press and hold (LONG_PRESS_MS)
     without moving puts it back in its default spot. The panel, the mini-bar and every other behaviour are unchanged. */
  var DOCK_POS_KEY = "u4_lai_dock_pos";
  var DRAG_SLOP = 6;
  var LONG_PRESS_MS = 550;
  var dockDrag = { suppressClick: false };
  function viewportSize() {
    var de = document.documentElement;
    return { w: (de && de.clientWidth) || window.innerWidth, h: window.innerHeight || (de && de.clientHeight) };
  }
  function liftDock(dock) {
    dock.style.position = "fixed";
    dock.style.right = "auto";
    dock.style.bottom = "auto";
    dock.style.zIndex = "90";
    dock.setAttribute("data-moved", "true");
  }
  function placeDock(dock, left, top) {
    /* Lift it out first (fixed, sized to the pill), then measure and clamp to the viewport. */
    liftDock(dock);
    var r = dock.getBoundingClientRect(), vp = viewportSize(), pad = 4;
    var w = r.width || 48, h = r.height || 48;
    var x = Math.max(pad, Math.min(vp.w - w - pad, left));
    var y = Math.max(pad, Math.min(vp.h - h - pad, top));
    dock.style.left = Math.round(x) + "px";
    dock.style.top = Math.round(y) + "px";
    return { left: x, top: y, w: w, h: h, vw: vp.w, vh: vp.h };
  }
  function placeDockShare(dock, xf, yf) {
    liftDock(dock);
    var r = dock.getBoundingClientRect(), vp = viewportSize();
    placeDock(dock, xf * Math.max(0, vp.w - (r.width || 48)), yf * Math.max(0, vp.h - (r.height || 48)));
  }
  function saveDockPos(dock) {
    var r = dock.getBoundingClientRect(), vp = viewportSize();
    var xf = r.left / Math.max(1, vp.w - r.width), yf = r.top / Math.max(1, vp.h - r.height);
    try {
      window.localStorage.setItem(DOCK_POS_KEY, JSON.stringify({
        xf: Math.max(0, Math.min(1, xf)), yf: Math.max(0, Math.min(1, yf)), left: Math.round(r.left), top: Math.round(r.top)
      }));
    } catch (_) {}
  }
  function readDockPos() {
    try {
      var saved = JSON.parse(window.localStorage.getItem(DOCK_POS_KEY) || "null");
      if (saved && isFinite(saved.xf) && isFinite(saved.yf)) return saved;
    } catch (_) {}
    return null;
  }
  function resetDock(dock) {
    ["position", "left", "top", "right", "bottom", "zIndex"].forEach(function (k) { dock.style[k] = ""; });
    dock.removeAttribute("data-moved");
    try { window.localStorage.removeItem(DOCK_POS_KEY); } catch (_) {}
  }
  function wireDockDrag(dock, pill) {
    if (!dock || !pill || !window.PointerEvent) return;
    var saved = readDockPos();
    if (saved) placeDockShare(dock, saved.xf, saved.yf);
    var start = null;
    function clearHold() {
      if (start && start.holdTimer) { clearTimeout(start.holdTimer); start.holdTimer = null; }
      dock.classList.remove("is-held");
    }
    pill.addEventListener("pointerdown", function (ev) {
      if (ev.button !== undefined && ev.button !== 0) return;
      var r = dock.getBoundingClientRect();
      start = { id: ev.pointerId, x: ev.clientX, y: ev.clientY, left: r.left, top: r.top, moved: false, held: false, holdTimer: null };
      var mine = start;
      mine.holdTimer = setTimeout(function () {
        if (start !== mine || mine.moved) return;
        mine.held = true;
        dock.classList.add("is-held");
      }, LONG_PRESS_MS);
    });
    /* A long press must not open the phone's own menu or select the label. */
    pill.addEventListener("contextmenu", function (ev) { if (start || dockDrag.suppressClick) ev.preventDefault(); });
    /* Moves and the release are read on the window: a quick drag leaves the pill before the first move arrives. */
    window.addEventListener("pointermove", function (ev) {
      if (!start || ev.pointerId !== start.id) return;
      var dx = ev.clientX - start.x, dy = ev.clientY - start.y;
      if (!start.moved && Math.sqrt(dx * dx + dy * dy) <= DRAG_SLOP) return;
      if (!start.moved) {
        start.moved = true;
        clearHold();
        /* On a phone plan page the dock is a full-width bar: lift it out at the pill's own spot first, so it moves as the pill. */
        if (dock.getAttribute("data-moved") !== "true") {
          var pr = pill.getBoundingClientRect();
          placeDock(dock, pr.left, pr.top);
        }
        var nr = dock.getBoundingClientRect();
        start.left = nr.left; start.top = nr.top;
        try { pill.setPointerCapture(ev.pointerId); } catch (_) {}
        dock.classList.add("is-dragging");
      }
      ev.preventDefault();
      placeDock(dock, start.left + dx, start.top + dy);
    });
    function end(ev) {
      if (!start || (ev && ev.pointerId !== start.id)) return;
      var was = start;
      clearHold();
      start = null;
      if (ev && ev.type === "pointercancel") { dock.classList.remove("is-dragging"); if (was.moved) saveDockPos(dock); return; }
      if (was.moved) {
        dock.classList.remove("is-dragging");
        saveDockPos(dock);
      } else if (was.held) {
        resetDock(dock);
      } else {
        return; /* A plain tap: the click handler opens the helper as before. */
      }
      /* A drag or a long press is not a tap: it does not open the helper. */
      dockDrag.suppressClick = true;
      setTimeout(function () { dockDrag.suppressClick = false; }, 450);
    }
    window.addEventListener("pointerup", end);
    window.addEventListener("pointercancel", end);
    window.addEventListener("resize", function () {
      if (dock.getAttribute("data-moved") !== "true") return;
      var s = readDockPos();
      if (s) placeDockShare(dock, s.xf, s.yf);
      else { var r = dock.getBoundingClientRect(); placeDock(dock, r.left, r.top); }
    });
  }

  function mount() {
    if (isEmbedded) return; /* Persistent parent wiki shell owns the single Live AI UI! */
    if (document.getElementById("u4LiveAiRoot")) return;

    var root = document.createElement("div");
    root.id = "u4LiveAiRoot";
    root.className = "u4-live-ai-root no-print";
    root.setAttribute("data-live", "off");
    root.setAttribute("data-open", "false");
    root.setAttribute("data-lang", state.lang);
    root.innerHTML =
      '<div id="u4LaiDock" class="u4-lai-dock">' +
        '<button type="button" id="u4LaiPill" class="u4-lai-pill" aria-expanded="false" aria-controls="u4LaiDialog">' +
          '<span class="u4-lai-orb-icon" aria-hidden="true">' +
            '<svg viewBox="0 0 28 28" width="22" height="22" fill="none">' +
              '<rect x="4" y="10" width="2.6" height="8" rx="1.3" fill="currentColor"/>' +
              '<rect x="8.5" y="7" width="2.6" height="14" rx="1.3" fill="currentColor"/>' +
              '<rect x="13" y="4.5" width="2.8" height="19" rx="1.4" fill="currentColor"/>' +
              '<rect x="17.5" y="8" width="2.6" height="12" rx="1.3" fill="currentColor"/>' +
              '<rect x="22" y="11" width="2.4" height="6" rx="1.2" fill="currentColor"/>' +
            "</svg>" +
          "</span>" +
          '<span id="u4LaiPillLbl">AI Helper / Voice</span>' +
          '<span id="u4LaiBadge" class="u4-lai-badge">ASK</span>' +
        "</button>" +
      "</div>" +
      '<div id="u4LaiMiniBar" class="u4-lai-minibar" hidden>' +
        '<span class="u4-lai-dot" aria-hidden="true"></span>' +
        '<span class="u4-lai-rms" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>' +
        '<button type="button" id="u4LaiMiniMute" class="u4-lai-btn is-mute" aria-pressed="false">🎙 Mute</button>' +
        '<button type="button" id="u4LaiMiniOpen" class="u4-lai-btn">Open</button>' +
        '<button type="button" id="u4LaiMiniEnd" class="u4-lai-btn is-voice" aria-pressed="true">End</button>' +
      "</div>" +
      '<aside id="u4LaiDialog" class="u4-lai-dialog" role="dialog" aria-label="Unit 4 Live AI Guidance" hidden>' +
        '<div class="u4-lai-head">' +
          '<div class="u4-lai-title-wrap">' +
            '<span class="u4-lai-dot" aria-hidden="true"></span>' +
            '<span id="u4LaiTitle" class="u4-lai-title">Live AI · Unit 4</span>' +
          "</div>" +
          '<div class="u4-lai-head-btns">' +
            '<button type="button" id="u4LaiMuteBtn" class="u4-lai-btn is-mute" aria-pressed="false" hidden>Mute</button>' +
            '<button type="button" id="u4LaiVoiceBtn" class="u4-lai-btn is-voice" aria-pressed="false">Voice</button>' +
            '<button type="button" id="u4LaiCloseBtn" class="u4-lai-close" aria-label="Close AI Helper">&times;</button>' +
          "</div>" +
        "</div>" +
        '<div class="u4-lai-status" role="status" aria-live="polite">' +
          '<span id="u4LaiStatusTxt"></span>' +
          '<span class="u4-lai-rms" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>' +
        "</div>" +
        '<div id="u4LaiLog" class="u4-lai-log" role="log" aria-live="polite"></div>' +
        '<div class="u4-lai-foot">' +
          '<div id="u4LaiChips" class="u4-lai-chips"></div>' +
          '<div id="u4LaiPhotoBar" class="u4-lai-photo-bar" hidden>' +
            '<img id="u4LaiPhotoThumb" alt="Attached site photo">' +
            '<span id="u4LaiPhotoName" style="flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"></span>' +
            '<button type="button" id="u4LaiPhotoClear" class="u4-lai-close" aria-label="Remove photo">&times;</button>' +
          "</div>" +
          '<form id="u4LaiForm" class="u4-lai-form" novalidate>' +
            '<button type="button" id="u4LaiNoteBtn" class="u4-lai-icon-btn" title="Field note">📝</button>' +
            '<button type="button" id="u4LaiPhotoBtn" class="u4-lai-icon-btn" title="Photo">📎</button>' +
            '<button type="button" id="u4LaiCamBtn" class="u4-lai-icon-btn" title="Camera">📷</button>' +
            '<input id="u4LaiPhotoIn" type="file" accept="image/*" hidden>' +
            '<input id="u4LaiCamIn" type="file" accept="image/*" capture="environment" hidden>' +
            '<input id="u4LaiInput" class="u4-lai-input" type="text" autocomplete="off">' +
            '<button type="submit" class="u4-lai-send" aria-label="Send">&uarr;</button>' +
          "</form>" +
        "</div>" +
      "</aside>";

    document.body.appendChild(root);

    function openDialog() {
      state.open = true;
      syncUi();
      var log = document.getElementById("u4LaiLog");
      if (log && !log.children.length) {
        appendMsg("ai", greetingText(), "welcome");
      }
      if (!state.liveActive && !state.liveConnecting) {
        setStatus(idleStatusText());
      }
    }

    document.getElementById("u4LaiPill").addEventListener("click", function (ev) {
      /* A drag or a long press that just ended is not a tap: it moved or reset the launcher, it does not open the helper. */
      if (dockDrag.suppressClick) { dockDrag.suppressClick = false; ev.preventDefault(); return; }
      if (state.open) { state.open = false; syncUi(); }
      else openDialog();
    });
    wireDockDrag(document.getElementById("u4LaiDock"), document.getElementById("u4LaiPill"));

    document.getElementById("u4LaiCloseBtn").addEventListener("click", function () {
      state.open = false;
      syncUi();
    });

    document.getElementById("u4LaiMiniOpen").addEventListener("click", openDialog);
    document.getElementById("u4LaiMiniMute").addEventListener("click", toggleMute);
    document.getElementById("u4LaiMiniEnd").addEventListener("click", stopVoiceSession);

    document.getElementById("u4LaiVoiceBtn").addEventListener("click", function () {
      if (state.liveActive || state.liveConnecting) stopVoiceSession();
      else startVoiceSession("");
    });

    document.getElementById("u4LaiMuteBtn").addEventListener("click", toggleMute);

    document.getElementById("u4LaiNoteBtn").addEventListener("click", function () {
      state.noteMode = !state.noteMode;
      syncUi();
      var inp = document.getElementById("u4LaiInput");
      if (inp) inp.focus();
    });

    document.getElementById("u4LaiPhotoBtn").addEventListener("click", function () {
      document.getElementById("u4LaiPhotoIn").click();
    });
    document.getElementById("u4LaiCamBtn").addEventListener("click", function () {
      document.getElementById("u4LaiCamIn").click();
    });
    document.getElementById("u4LaiPhotoIn").addEventListener("change", function (e) {
      if (e.target.files && e.target.files[0]) handlePhotoFile(e.target.files[0]);
      e.target.value = "";
    });
    document.getElementById("u4LaiCamIn").addEventListener("change", function (e) {
      if (e.target.files && e.target.files[0]) handlePhotoFile(e.target.files[0]);
      e.target.value = "";
    });
    document.getElementById("u4LaiPhotoClear").addEventListener("click", clearStagedPhoto);

    document.getElementById("u4LaiForm").addEventListener("submit", function (ev) {
      ev.preventDefault();
      var inp = document.getElementById("u4LaiInput");
      if (!inp) return;
      var q = inp.value.trim();
      if (!q) return;
      inp.value = "";
      handleUserText(q);
    });

    /* U4_M_KEY_AND_LANG */
    document.addEventListener("keydown", function (e) {
      if (!state.liveActive || e.metaKey || e.ctrlKey || e.altKey) return;
      var tg = e.target;
      if (tg && (tg.tagName === "INPUT" || tg.tagName === "TEXTAREA" || tg.isContentEditable)) return;
      if (e.key === "m" || e.key === "M") { e.preventDefault(); toggleMute(); }
    });
    window.addEventListener("u4:lang-change", function (ev) {
      var nextL = (ev && ev.detail && ev.detail.lang) ? ev.detail.lang : document.documentElement.lang;
      var dl = normLang(nextL);
      if (dl !== state.lang) { state.lang = dl; syncUi(); }
    });
    syncUi();
  }

  function inferStaticPageMeta() {
    var p = String(window.location.pathname || "");
    var planId = "unit4-plan";
    var room = "general";
    var folderToRoom = {
      "attic": "attic-access",
      "bathroom": "bathroom",
      "electrical": "electrical",
      "hvac": "hvac",
      "kitchen": "kitchen",
      "laundry": "laundry",
      "bedroom": "bedroom",
      "hallway": "hallway",
      "living-dining": "living-dining",
      "paint-floors": "paint-floors"
    };
    var mPlan = p.match(/plans\/([^\/]+)/);
    if (mPlan && mPlan[1] && mPlan[1] !== "vendor") {
      planId = mPlan[1].toLowerCase();
    } else {
      var mDoc = p.match(/documents\/([^\/]+)\/([^\/\.]+)/);
      if (mDoc && mDoc[1]) {
        var sub = mDoc[1].toLowerCase();
        var base = (mDoc[2] || "").toLowerCase();
        room = folderToRoom[sub] || "general";
        if (sub === "bathroom") {
          if (base.indexOf("wainscot") >= 0) planId = "bathroom-wainscot";
          else if (base.indexOf("electrical") >= 0) planId = "bathroom-electrical";
          else if (base.indexOf("tile") >= 0) planId = "bathroom-tile";
          else planId = "bathroom-wall-trim";
        } else if (sub === "electrical") {
          planId = base.indexOf("dining-subpanel") >= 0 ? "dining-subpanel" : "whole-unit-electrical";
        } else if (sub === "kitchen") {
          if (base.indexOf("west-range") >= 0) planId = "kitchen-west-ks4";
          else if (base.indexOf("floor-and-cabinet") >= 0) planId = "kitchen-floor-plan";
          else planId = "kitchen-electrical";
        } else if (sub === "attic") planId = "attic-hatch";
        else if (sub === "hvac") planId = "hvac-layout";
        else if (sub === "laundry") planId = "murphy-door";
      } else {
        var mWiki = p.match(/wiki-docs\/([^\/\.]+)/);
        if (mWiki && mWiki[1]) {
          var wd = mWiki[1].toLowerCase();
          if (wd.indexOf("attic") >= 0) { planId = "attic-hatch"; room = "attic-access"; }
          else if (wd.indexOf("kitchen") >= 0) { planId = "kitchen-floor-plan"; room = "kitchen"; }
          else if (wd.indexOf("electrical") >= 0 || wd.indexOf("module2") >= 0) { planId = "whole-unit-electrical"; room = "electrical"; }
          else { planId = mWiki[1]; room = "general"; }
        }
      }
    }
    var planToRoom = {
      "bathroom-tile": "bathroom",
      "bathroom-wainscot": "bathroom",
      "bathroom-electrical": "bathroom",
      "bathroom-measurements": "bathroom",
      "bathroom-wall-trim": "bathroom",
      "kitchen-west-ks4": "kitchen-oven-range",
      "kitchen-floor-plan": "kitchen",
      "kitchen-electrical": "kitchen",
      "dining-subpanel": "electrical",
      "whole-unit-electrical": "electrical",
      "attic-hatch": "attic-access",
      "hvac-layout": "hvac",
      "attic-hvac": "hvac",
      "murphy-door": "laundry"
    };
    if (planToRoom[planId]) room = planToRoom[planId];
    var docTitle = String(document.title || "").trim() || "Unit 4 Plan";
    return {
      planId: planId,
      room: room,
      titleEn: docTitle,
      titleEs: docTitle,
      titleRu: docTitle,
      getContext: function () {
        var heads = Array.prototype.slice.call(document.querySelectorAll("h1, h2"))
          .slice(0, 6)
          .map(function (h) { return String(h.innerText || h.textContent || "").replace(/\s+/g, " ").trim(); })
          .filter(Boolean);
        return (docTitle ? (docTitle + " · ") : "") + heads.join(" | ").slice(0, 420);
      }
    };
  }

  window.U4LiveAi = {
    state: state,
    inferPageMeta: inferStaticPageMeta,
    init: function (options) {
      state.inited = true;
      if (options && typeof options === "object") {
        Object.assign(cfg, options);
      }
      var storedLang = "";
      var storedWho = "";
      try {
        storedLang = window.localStorage.getItem("u4_lang") || "";
        storedWho = window.localStorage.getItem(SENDER_STORAGE_KEY) || "";
      } catch (_) {}
      if (storedWho) state.noteWho = storedWho;
      var navLang = (window.U4PlanNav && typeof window.U4PlanNav.getLang === "function") ? window.U4PlanNav.getLang() : "";
      var docLang = String(document.documentElement.lang || "").trim();
      var fixedPageLang = /_(EN|ES|RU)\.html$|-(en|es|ru)\.html$/i.exec(String(window.location.pathname || ""));
      var qLang = params.get("lang") || (fixedPageLang ? docLang : "") || navLang || storedLang || docLang || "en";
      state.lang = normLang(qLang);
      if (isPrintParam) return;
      if (isEmbedded) {
        if (!window.U4PlanNav) {
          try {
            window.parent.postMessage({
              type: "u4:plan-context",
              planId: cfg.planId,
              room: cfg.room,
              lang: state.lang,
              step: "",
              pbpStep: "",
              wall: "",
              summary: buildSingleLangContext()
            }, parentTargetOrigin());
          } catch (_) {}
        }
        return;
      }
      if (document.getElementById("u4LiveAiRoot")) {
        syncUi();
        renderChips();
        return;
      }
      if (document.readyState === "loading") {
        if (!state.mountScheduled) {
          state.mountScheduled = true;
          document.addEventListener("DOMContentLoaded", mount, { once: true });
        }
      } else {
        mount();
      }
    },
    isEmbedded: function () { return isEmbedded; },
    getLang: function () { return state.lang; },
    setLang: function (lang) {
      state.lang = normLang(lang);
      syncUi();
    },
    refreshPrompts: function () {
      if (!isEmbedded) renderChips();
    },
    getContextSnapshot: function () {
      return buildSingleLangContext();
    },
    getCapabilities: function () {
      return standaloneCapabilities();
    },
    readActiveDocument: function () {
      return {
        ok: true,
        planId: cfg.planId,
        room: cfg.room,
        context: buildSingleLangContext(),
        screenText: extractVisiblePlanScreenText(5200)
      };
    },
    captureSnapshot: function (opts) {
      return captureStaticPlanSnapshot(opts || {});
    },
    logSessionNote: function (text, opts) {
      opts = opts || {};
      if (isEmbedded) {
        state.noteKind = opts.noteKind || "session_minutes";
        if (opts.senderName) state.noteWho = opts.senderName;
        forwardToParentAi("note", text, "");
        return Promise.resolve({ ok: true, forwardedToParent: true });
      }
      mount();
      state.open = true;
      state.noteMode = true;
      state.noteKind = opts.noteKind || "session_minutes";
      if (opts.senderName) state.noteWho = opts.senderName;
      syncUi();
      return sendFieldNote(String(text || ""), opts);
    },
    open: function (promptText, zoneLabel) {
      if (isEmbedded) {
        forwardToParentAi("ask", promptText, zoneLabel);
        return;
      }
      mount();
      state.open = true;
      state.noteMode = false;
      syncUi();
      var q = String(promptText || "").trim();
      if (zoneLabel && q) {
        handleUserText("[" + zoneLabel + "] " + q);
      } else if (q) {
        handleUserText(q);
      } else if (zoneLabel) {
        var inp = document.getElementById("u4LaiInput");
        if (inp) {
          inp.value = L("About ", "Sobre ", "По точке ") + zoneLabel + ": ";
          inp.focus();
        }
      }
    },
    openNote: function (prefillText, opts) {
      opts = opts || {};
      if (opts.noteKind) state.noteKind = opts.noteKind;
      if (opts.senderName) state.noteWho = opts.senderName;
      if (isEmbedded) {
        forwardToParentAi("note", prefillText, "");
        return;
      }
      mount();
      state.open = true;
      state.noteMode = true;
      syncUi();
      var inp = document.getElementById("u4LaiInput");
      if (inp) {
        inp.value = String(prefillText || "");
        inp.focus();
      }
    }
  };

  function autoBootstrapStaticPlanAi() {
    if (state.inited || isPrintParam) return;
    if (document.getElementById("u4-human-app") || document.getElementById("u4hTopbar")) return;
    setTimeout(function () {
      if (state.inited || isPrintParam) return;
      window.U4LiveAi.init(inferStaticPageMeta());
    }, 0);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", autoBootstrapStaticPlanAi, { once: true });
  } else {
    autoBootstrapStaticPlanAi();
  }
})();
