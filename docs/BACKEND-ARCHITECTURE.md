# Unit 4 Backend Architecture, Networking & Operational Runbook (Canonical)

- **Updated 2026-12-21 (`unit4-dzv`):** Retired the legacy `7.3 MB` static `wiki-assets/unit4-backend-knowledge.json` mirror; static offline voice knowledge fallback (`loadCachedBackendKnowledgeMirror()` / `query_wiki_and_backend_knowledge`) and the global `#u4SearchModal` keyword search now share the deterministic build-generated `content/data/search-index.json` (`unit4-crew-search-index-v1`, `0` private/pricing/retired-code leaks).
- **Updated 2026-12-11:** Documented the current-branch static UI implementation for room-page `Plans & Docs` grouping and rows and the curated `#home` links (§7.2), localized menu-only title/note fields, and the expandable plan-part chooser (§7.3); no backend API schema or daemon changes. The prior live-facing baseline dated `2026-12-10` described Tisa's order (**`Interactive Plans` → `Guided Plans` → `Builder Plans` → `Reference`**), newest-first ISO date sorting (`u4SortDocsNewestFirst()`), and 3 distinct plan-type SVG icon/widget contracts (`unit4-c4f`); builds on the `2026-12-09` three-plan-type architecture and Kitchen Electrical build/packet pipeline (§7.1), language-following Print PDF routing and replaced-plan notices (§7.3), 9-gate publishing pipeline (§7.4), gated on-demand specialist packs (§8.3), and standalone-clone `agy -p` execution & model-routing pointers (§9).
- **Backend, Ingress & Storage Owner:** `@ag-unit-4-backend` (`antigravity:conv:e32a9ccf`)
- **Frontend & Style Counterpart:** `work-control/UNIT4-FRONTEND-STYLE-GUIDE.md` (`@ag-unit-4-wiki-frontend`, `antigravity:conv:0ed9bd5d`)
- **Authority & Mandate:** Tisa Vo (`2026-11-20 PT`):
  - *"make sure the backend work is documented as well as any frontend design or style guides. the documentation has to exist in all the places needed including gdrive and not just github"*
- **Locations:** this document's source is the repo file `docs/BACKEND-ARCHITECTURE.md`. Edit it there; after merge it is safe-written byte-identical to the project copy below. Software and agent task state lives in Beads, not here. Backend script paths named below remain the services' own canonical code locations.
  1. **SMB / Google Drive project copy (derived):** `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/work-control/UNIT4-BACKEND-ARCHITECTURE-AND-RUNBOOK.md` (and native Google Doc mirror in Drive `work-control` folder `1RKGCkcRPvIJG55AUF2vUQ084pHRsk4MV`).
  2. **Service-Specific Companion Runbooks:**
     - `work-control/unit4-gemini-live-mini-r5/README.md` (Voice Agent R9 — Live Voice `models/gemini-3.8-live`, Non-Voice Specialist Support, `origin/main` Plan-Sheet Knowledge Pipeline, Field Notes, Photo/Camera Upload, and Product Lookup on `:8791`).
     - `work-control/unit4-plan-edits-r1/README.md` (Tailscale-Only Interactive Plan Edits & End-of-Day Review on `:8444` -> `127.0.0.1:8792`).
  3. **Indexed Knowledge Base & Published Plan-Sheet Snapshot:** Automatically compiled into `work-control/unit4-backend-knowledge-latest.json` (mirrored to `/Users/tisavo/.local/share/unit4-intake/base-knowledge.json` on Mac mini) and `work-control/unit4-published-plan-sheets-index.json` (`origin/main`-pinned HTML plan/packet sheet snapshot) by `work-control/unit4-gemini-live-mini-r5/build_r8_knowledge.py`.
- **Privacy & Security Contract:** Strictly zero currency symbols or pricing amounts, zero raw API keys or tokens, zero private owner or tenant identifiers, zero retired 3-character subpanel codes (`Dining Subpanel` only), and zero unverified external URLs.

---

## 1. End-to-End System Architecture & Two-Tier Ingress Split

The 1231 11th Avenue Unit 4 renovation platform separates public static crew delivery (GitHub Pages CDN) from two isolated Python HTTP services hosted on the always-on Mac mini (`mac-mini.tailcf4007.ts.net`):

1. **Tier 1 — Public Tailscale Funnel Ingress (`:443 /api/unit4/*` -> `127.0.0.1:8791`):**
   - Managed by LaunchAgent `com.tisa.unit4-wiki-intake` (`work-control/unit4-gemini-live-mini-r5/mini_unit4_live_server.py`).
   - Serves **two distinct AI paths** (`[RUL-20261207-44]`):
     - **Path A — Live Voice (`#1` Priority):** `POST /api/unit4/voice-token` mints ephemeral tokens for Google **`models/gemini-3.8-live`** bidirectional native audio/vision WebSocket sessions (`18` tools across `16` allowlisted rooms, explicit `planId` + viewport `<svg><text>` callout grounding, and iOS-bounded SVG-to-Canvas JPEG `capture_screen_snapshot` across interactive guides and static HTML plan/packet sheets). Live Voice never routes through Gemma or Ollama.
     - **Path B — Non-Voice Typed & Secondary `Ask AI` Specialist Support (when Live Voice is OFF):** `POST /api/unit4/specialist-support` (`11.5s` server budget inside the widget's `12s` timeout; `Gemini 4 Neon`/`Carbon` primary -> resident Mac mini Apple Silicon `ollama/gemma4:26b` warm failover -> unbilled free-tier open-weights Gemma 4 cloud backup -> deterministic handbook excerpt; strictly zero `Gemini Flash` and zero retired `Argon`).
   - Also serves Drag-and-Comment pin intake (`POST /api/unit4/wiki-intake` -> `to-triage/`, defaulting to `Field Note / Correction` `intent: "fix"` per `[RUL-20261207-45]`), field notes, voice memos, `/api/unit4/dictate`, multi-photo/camera uploads, dual 2-bucket room galleries, scrubbed multi-source + `origin/main` plan-sheet knowledge search (`GET /api/unit4/knowledge`), OEM manuals (`GET /api/unit4/manuals`), and zero-metal tile/material product lookups (`POST /api/unit4/product-lookup`).
2. **Tier 2 — Tailnet-Only Plan-Edit & End-of-Day Review Ingress (`:8444 /api/unit4/plans/*` -> `127.0.0.1:8792`):**
   - Managed by LaunchAgent `com.tisa.unit4-plan-edits` (`work-control/unit4-plan-edits-r1/mini_unit4_plan_edits_server.py`).
   - Exposed exclusively on the private Tailscale tailnet (`https://mac-mini.tailcf4007.ts.net:8444`), never on Tailscale Funnel.
   - Rejects any request carrying `Tailscale-Funnel-Request` with HTTP `403`, verifies `Tailscale-User-Login` identity on mutation endpoints, enforces optimistic concurrency (`base_rev`), validates `measure_boundary` and private-data regex firewall rules, writes plan seed JSON files in place (`r+`/`seek(0)`/`write`/`truncate`/`fsync`) so inodes and Google Drive File IDs never change, and promotes End-of-Day (`EOD`) accepted overrides into governing room `SPEC.md` files via `work-control/safe_unit4_write.py`.

```mermaid
flowchart TD
  subgraph Clients["Human & Crew Clients (Desktop, iPad, iPhone)"]
    GHP["GitHub Pages Static Wiki, Guided Plans & HTML Packets<br/>https://tisa-a11y.github.io/unit4-wiki-pages/"]
    CREW["Off-Tailnet Crew Browser<br/>Resolves Funnel Public IPs:<br/>208.111.34.11 / 208.111.35.209"]
    TAIL["On-Tailnet Owner / PM Browser<br/>Resolves MagicDNS CGNAT IP:<br/>100.114.3.50 (Chrome LNA -> Allow)"]
  end

  subgraph LiveVoiceCloud["Path A — Live Voice (#1 Priority)"]
    GLIVE["Google Gemini Live API WebSocket<br/>models/gemini-3.8-live (16 kHz PCM -> 24 kHz Voice + 18 Tools)"]
  end

  subgraph Edge["Mac mini Tailscale Ingress (mac-mini.tailcf4007.ts.net)"]
    FUNNEL["Tailscale Funnel HTTPS :443<br/>Path: /api/unit4/*"]
    SERVE["Tailscale Serve HTTPS :8444 (Tailnet-Only)<br/>Injects Tailscale-User-Login Header"]
  end

  subgraph Services["Mac mini Local Daemons (launchd gui/501)"]
    S8791["com.tisa.unit4-wiki-intake (127.0.0.1:8791)<br/>mini_unit4_live_server.py (R9)<br/>16 Rooms | 18 Voice Tools | Specialist Q&A | PNA: true"]
    OLLAMA["Path B Failover — Mac mini Ollama (127.0.0.1:11434)<br/>gemma4:26b (Non-Voice /specialist-support ONLY)"]
    S8792["com.tisa.unit4-plan-edits (127.0.0.1:8792)<br/>mini_unit4_plan_edits_server.py (v3)<br/>12 Allowlisted plan_ids + ?live_refresh=1 | PNA: true"]
  end

  subgraph Storage["Mac mini Local Runtime & Shared SMB / Google Drive Folder"]
    SQLITE["Local SQLite WAL & Scrubbed R8 Knowledge<br/>~/.local/share/unit4-intake/<br/>unit4_wiki_intake.sqlite3 & base-knowledge.json"]
    SHEETIDX["origin/main Published Plan-Sheet Snapshot<br/>work-control/unit4-published-plan-sheets-index.json<br/>+ continuity/TISA-RULINGS.md (0 Unmerged Branches)"]
    TRIAGE["Shared Intake & EOD Queue<br/>to-triage/ (Field Notes, Drag-Pins, Photos, Audio, EOD JSON)"]
    PLANS["12 Allowlisted Plan & Room Seed JSON Files<br/>6 Trade Modules + 6 RoomModel v1 Seeds<br/>In-Place r+/seek/truncate (Inode Preserved)"]
    SAFE["Single-PM Inode-Safe Writer<br/>work-control/safe_unit4_write.py<br/>.unit4-writer.lock + continuity/_superseded/"]
    SPECS["Governing Room Specs, STATUS-NOW & START-HERE.md<br/>*/SPEC.md, STATUS-NOW.md, TISA-RULINGS.md"]
  end

  GHP --> CREW
  GHP --> TAIL
  CREW -->|"HTTPS :443 (/voice-token, /wiki-intake, /specialist-support)"| FUNNEL
  TAIL -->|"HTTPS :443 + PNA Preflight"| FUNNEL
  CREW & TAIL <-->|"WSS Ephemeral Token (Path A Live Voice)"| GLIVE
  TAIL -->|"HTTPS :8444 (Tailnet-Only + PNA)"| SERVE
  FUNNEL -->|"Proxy 127.0.0.1:8791"| S8791
  SERVE -->|"Proxy 127.0.0.1:8792"| S8792
  S8791 -->|"Typed Q&A 429 Failover (Path B Only)"| OLLAMA
  SHEETIDX & SPECS -->|"build_r8_knowledge.py"| SQLITE
  S8791 --> SQLITE
  S8791 -->|"Dual-Write Notes, Pins & Photos"| TRIAGE
  S8792 -->|"In-Place Override & Snapshot"| PLANS
  S8792 -->|"EOD Review Receipt"| TRIAGE
  S8792 -->|"EOD Accept Promotion"| SAFE
  SAFE --> SPECS
```

---

## 2. Service 1 — Live Voice Agent R9 (`models/gemini-3.8-live`), Non-Voice Specialist Q&A, Published Plan-Sheet Knowledge, Intake & Galleries (`:8791`)

- **LaunchAgent Label:** `com.tisa.unit4-wiki-intake`
- **Plist Path:** `/Users/tisavo/Library/LaunchAgents/com.tisa.unit4-wiki-intake.plist`
- **Deployed Script (Mac mini):** `/Users/tisavo/.local/share/unit4-intake/mini_unit4_live_server.py`
- **Canonical SMB Source:** `work-control/unit4-gemini-live-mini-r5/mini_unit4_live_server.py`
- **Knowledge Compiler:** `work-control/unit4-gemini-live-mini-r5/build_r8_knowledge.py` (invoked automatically by `:8791`'s `90s` `origin/main` SHA watcher and `POST /api/unit4/knowledge/refresh` whenever `tisa-a11y/unit4-wiki-pages` `origin/main` advances)
- **Published Plan-Sheet Snapshot:** `work-control/unit4-published-plan-sheets-index.json`
- **Unit Test Suites:** `work-control/unit4-gemini-live-mini-r5/test_voice_r8_server.py` (`8/8` tests `OK`), `work-control/tests/test_unit4_dd2_voice_and_plan_qa.py` (`4/4` tests `OK`), `work-control/tests/test_unit4_lhz_auto_knowledge_discovery.py` (`4/4` tests `OK` on Python 3.14 & Mac mini Python 3.9.6), and repo `tests/test_plan_pages_ai_and_drag_ask.py` *(Superseded 2026-12-09 (see §7.4): `2/2` passing count no longer holds on `main`, where `1` pre-existing non-blocking failure is tracked)*
- **Public Funnel Base URL:** `https://mac-mini.tailcf4007.ts.net/api/unit4`

### 2.0 Two-Path AI Helper Architecture, Automatic `origin/main` & Dynamic Room/Manual Knowledge Sync & Pin-to-Triage Contract (`2026-12-07`, `[RUL-20261207-44, -45, -54]`)

To keep hands-free onsite voice instant while ensuring typed questions still answer reliably during cloud rate limits — and to guarantee published page updates and newly dropped Drive documents appear automatically without leaking unpublished draft plans — `:8791` and the shared frontend (`src/template.html`, `plans/vendor/u4-live-ai-widget.{js,css}`, `plans/vendor/u4-pin-dragger.{js,css}`) separate **Live Voice**, **Non-Voice Specialist Support**, **Automatic `origin/main` + Dynamic Room/Manual Knowledge Sync**, and **Drag-to-Triage Pins** cleanly:

```mermaid
flowchart LR
  subgraph Client["Browser Page (Wiki Room, #plan:* Guide, or Static HTML Sheet/Packet)"]
    PIN["u4-pin-dragger.js<br/>Default Tab: Field Note / Correction (intent: fix)<br/>Secondary Tab: Ask AI (intent: ask)"]
    VOICE_UI["Live Voice Button (#1 Priority)<br/>16 kHz Mic -> 24 kHz Speaker + 1-Tap Mute"]
    TEXT_UI["Typed Question / Secondary Ask AI<br/>(Used ONLY when Live Voice is OFF)"]
  end

  subgraph PathA["Path A — Live Voice (100% Gemini Live)"]
    VTOK["POST :8791/api/unit4/voice-token<br/>{room, planId, uiLanguage, speechLocale} + Referer"]
    WSS["Google models/gemini-3.8-live WebSocket<br/>18 Tools + read_active_document (<svg><text>)<br/>+ SVG-to-Canvas JPEG capture_screen_snapshot"]
  end

  subgraph PathB["Path B — Non-Voice Specialist Q&A (11.5s Ceiling, 0 Flash)"]
    SPEC_EP["POST :8791/api/unit4/specialist-support<br/>{question, room, planId, step, contextSummary, photo}"]
    T1["1. Gemini 4 Neon / Carbon (4.0s cap; 300s 429 cooldown)"]
    T2["2. Mac mini Ollama :11434 gemma4:26b<br/>num_ctx=8192, num_predict=130 (~3.3-4.8s warm)"]
    T3["3. Unbilled Free-Tier Open-Weights Gemma 4<br/>gemma-4-26b-a4b-it / 31b-it (user-inlined prompt)"]
    T4["4. Deterministic Scrubbed Handbook Excerpt"]
  end

  subgraph IntakeAndIndex["Shared Triage Gate, 90s origin/main Watcher & Dynamic Room/Manual Overlay"]
    INT["POST :8791/api/unit4/wiki-intake -> to-triage/"]
    AUTOSYNC["90s origin/main SHA Watcher + POST /knowledge/refresh<br/>git fetch under flock -> rebuilds only on new SHA"]
    KB["build_r8_knowledge.py + Dynamic <room>/ & manuals/*.pdf Hot Overlay<br/>STATUS-NOW + SPEC.md + TISA-RULINGS.md + active room .md/.html/.json<br/>+ git show origin/main:<html-sheet> (0 trim-sheets, 0 unmerged branches)"]
  end

  PIN -->|"intent: fix (Default)"| INT
  PIN -->|"intent: ask (Voice ON)"| WSS
  PIN -->|"intent: ask (Voice OFF)"| SPEC_EP
  VOICE_UI --> VTOK --> WSS
  TEXT_UI --> SPEC_EP --> T1
  T1 -->|"HTTP 429 / Timeout"| T2 -->|"Unreachable"| T3 -->|"Unreachable"| T4
  AUTOSYNC --> KB
  KB --> VTOK & SPEC_EP & WSS
```

1. **Path A — Live Voice (`#1` Priority, `[RUL-20261207-44]`):**
   - Runs **100% on Google `models/gemini-3.8-live`** over a direct browser-to-Google bidirectional multimodal WebSocket (`16 kHz` PCM audio input -> `24 kHz` voice audio output, automatic VAD, barge-in playback flush on `"interrupted": true`, and 1-tap `Mute` / `M`). **Live Voice never uses Gemma or Ollama.**
   - `POST /api/unit4/voice-token` accepts `{room, planId, uiLanguage: "en|es|ru", speechLocale}` (with server-side `Referer` URL path inference across `/plans/<slug>/`, `/documents/<room>/...`, and `/wiki-docs/...` when a caller omits `planId`) and preloads `_prepare_unit4_context(...)` into `setup.systemInstruction`: `STATUS-NOW.md`, active plan JSON & holds, governing `<room>/SPEC.md`, dynamically discovered room addenda/sheets, matched published HTML plan/packet sheets, `continuity/TISA-RULINGS.md`, `electrical/UNIT4-FIELD-ELECTRICAL-GUIDE-HANDBOOK.md`, and `manuals/UNIT4-OEM-MANUALS-INDEX.json` (plus any newly dropped unindexed `manuals/*.pdf` files).
   - **Active-Screen Grounding Across Interactive & Static Sheets:**
     - `read_active_document` checks `#u4PlanShell:not([hidden])` -> `#u4PlanFrame.contentDocument` first (before falling back to parent room text), isolates the active guided step or the `.sheet` / `<section>` currently intersecting the viewport, and appends visible `<svg><text>` callouts plus active `.u4-pin-dot` coordinates so spoken answers match the exact drawing on screen.
     - `capture_screen_snapshot` serializes the visible `<svg>` together with computed page `<style>` rules and overlaid `.u4-pin-dot` markers into an iOS-safe bounded Canvas (`maxSide <= 1600px`, `<= 2.56 MP`) JPEG (`quality 0.84`) on both interactive `#plan:*` guides and standalone static HTML builder/DIY/packet sheets (`documents/electrical/packets/*`, `documents/kitchen/packets/*`, `plans/kitchen-electrical/builder-{en,es}.html`, etc.).
2. **Path B — Non-Voice Typed Chat & Secondary `Ask AI` Specialist Support (`POST /api/unit4/specialist-support`):**
   - Used **only when Live Voice is OFF** (typed questions in `#u4VoiceChatDialog` / `u4-live-ai-widget.js`, or the secondary `Ask AI` tab on a dropped pin).
   - Enforces an `11.5s` total server budget (fitting inside the widget's `12s` `AbortController`) and **strictly forbids `Gemini Flash` and retired `Argon`**:
     - **Tier 1:** `models/gemini-4-neon` (or `models/gemini-4-carbon` when `tier="carbon"`), capped at `4.0s` per attempt; an HTTP `429` records a `300s` per-model quota cooldown so follow-up questions fail over in `0ms` without burning budget.
     - **Tier 2:** Resident Mac mini Apple Silicon Ollama (`http://127.0.0.1:11434/api/chat`, trying `gemma4:26b` -> `gemma4:12b` -> `qwen3.8:27b`) with a compact grounded prompt (`5,600` chars max, `1,800` chars per context section) and `options: {"temperature": 0.2, "num_ctx": 8192, "num_predict": 130}` (`~3.3–4.8s` warm response; fixed `num_ctx=8192` avoids `NUM_PARALLEL=1` KV-cache reallocation stalls).
     - **Tier 3:** Unbilled free-tier open-weights Gemini API (`models/gemma-4-26b-a4b-it`, `models/gemma-4-31b-it`), folding `sys_prompt` into the first `user` turn with zero `systemInstruction` field (Gemma `v1beta` rejects `systemInstruction` with HTTP `400`).
     - **Tier 4:** Deterministic handbook fallback (`model_used: "deterministic/unit4-specialist-handbook-r1"`, `generated_by: "deterministic_excerpt"`), returning scrubbed governing excerpts if every model runtime is unreachable.
3. **Automatic `origin/main` Published Plan-Sheet Sync, Dynamic `<room>/` & `manuals/*.pdf` Discovery & Ingress Airlock (`build_r8_knowledge.py` + `mini_unit4_live_server.py`, `[RUL-20261207-54]`):**
   - Indexes `START-HERE.md`, `STATUS-NOW.md`, `CURRENT-UNIT4-BRIEF.md`, `continuity/TISA-RULINGS.md`, room `SPEC.md` & `CHECKLIST.md` files, canonical `<room>-plan-data.json` seeds, dynamically discovered top-level active `<room>/` documents, OEM manual index + newly dropped `manuals/*.pdf` files, `to-triage/` records, software docs, and every **published** HTML plan, builder drawing, guided plan, packet (`E-1..E-6`, `K-1..K-4`, `DS-*`), document, and wiki-doc sheet.
   - **Git-Ref Publication Boundary (`origin/main` Only) & Automatic `90s` Watcher:** Whenever an `origin` remote is configured, `_enumerate_published_html_sources` and `_resolve_published_wiki_ref_and_sha` resolve **strictly** `origin/main` via `git rev-parse` / `git ls-tree -r --name-only` / `git show origin/main:<path>` (with zero fallback to local unpushed `main`, never reading dirty working-tree files or unmerged draft branches) and explicitly exclude held `plans/trim-sheets/` (`[RUL-20261207-20]`) and redirect stubs (`_REDIRECT_HTML_RELS`). Inside `mini_unit4_live_server.py` (`com.tisa.unit4-wiki-intake`), a zero-cost (zero-LLM) background daemon thread polls `origin/main` on `/Users/tisavo/Code/unit4-wiki-pages` every `90s` under an exclusive `fcntl.flock` (paired with on-demand `POST /api/unit4/knowledge/refresh`) and rebuilds `work-control/unit4-published-plan-sheets-index.json`, `work-control/unit4-backend-knowledge-latest.json`, and `base-knowledge.json` in place (`st_ino` preserved) **only** when `origin/main` advances to a new commit SHA.
   - **Dynamic `<room>/` & `manuals/*.pdf` Hot Discovery (Zero Restart Needed):** Both `_collect_hot_overlay_records` (reused by `_prepare_unit4_context` via `st_mtime_ns` signature caching) and `build_r8_knowledge.py` dynamically scan top-level entries across all 10 room folders (`kitchen`, `bathroom`, `electrical`, `laundry`, `bedroom`, `living-dining`, `hallway`, `paint-floors`, `hvac`, `attic`) for newly dropped, edited, or removed `.md`, highest-revision `.html` (`_R<N>` / `-R<N>` deduplicated and split per sheet via `_PlanSheetHTMLParser`), and `*-plan-data.json` / `*-schedule.json` / `*-master-data.json` / `WORKING-VERSIONS.json` files — while rejecting `_superseded/`, subdirectories, symlinks, dotfiles, `.manifest.json`, held `Living-Dining-Trim-Plan`, and financial filenames (`bid`, `quote`, `purchase`, `payroll`, `lease`, `invoice`, `pricing`, `estimate`, `finance`, `financial`, `budget`, `cost`, `receipt`, `payment` across separator, CamelCase, all-caps underscore, and concatenated tokens). Newly dropped `%PDF-` files in `manuals/*.pdf` not yet listed in `manuals/UNIT4-OEM-MANUALS-INDEX.json` are auto-detected and flagged as `[UNINDEXED OEM MANUAL]` in `/api/unit4/manuals` (`unindexedManuals`, `unindexedCount`), `/api/unit4/knowledge?scope=manuals`, and Live Voice context.
   - **Tag-Specific Sheet Splitting, Tolerant Readers & Ingress Airlock:** `_PlanSheetHTMLParser` tracks tag-specific nesting depth (`_sheet_nest`, `_svg_nest`) so nested `<div class="hdr">` wrappers inside `<div class="sheet">` never truncate multi-page sheets; `_load_kb_json_tolerant` caches parsed `base-knowledge.json` by `(st_ino, st_mtime_ns, st_size)` with retry/fallback against transient in-place rewrites; and `_scrub_public_and_retired(...)` scrubs every hot-reloaded disk overlay at ingress (`0` currency amounts, `0` retired 3-character subpanel codes, `0` Private folder IDs), returning match-centered `snippet` windows and boosting governing records (`+45` `SPEC.md` / `STATUS-NOW.md` / `TISA-RULINGS.md`, `+32` interactive & published plan sheets) above archived `to-triage/_done/` items (`-40`).
4. **Drag-and-Comment Default to Triage (`plans/vendor/u4-pin-dragger.{js,css}`, `[RUL-20261207-45]`):**
   - Dropping or tapping a pin across any wiki room page, `#plan:*` interactive guide (including `u4-mode-blueprint` layout tools), or static HTML plan/packet sheet defaults to **`Field Note / Correction`** (`intent: "fix"`, first active tab -> `POST /api/unit4/wiki-intake` straight into `to-triage/`), with **`Ask AI`** (`intent: "ask"`) as the secondary tab beside it. Mobile popovers (`z-index: 96`) hide floating dock pills via `:has(.u4-pin-pop:not([hidden]))` while open, and `@media print` / `?print=1` (`html[data-u4-print="1"]`) hides 100% of widget and pin chrome on exported PDFs.

### 2.1 HTTP Endpoints & Wire Schemas on `:8791`

| Method & Path | Auth Header | Purpose | Request / Query Schema | Response Contract |
|---|---|---|---|---|
| `OPTIONS /api/unit4/*` | None | CORS & Private Network Access preflight | `Origin`, `Access-Control-Request-Method`, `Access-Control-Request-Private-Network: true` | HTTP `204 No Content` with `Access-Control-Allow-Origin`, `Access-Control-Allow-Methods`, `Access-Control-Allow-Headers`, and `Access-Control-Allow-Private-Network: true` |
| `GET /api/unit4/healthz` (aliases: `/api/unit4/health`, `/healthz`) | None (or `X-Unit4-Key`) | Service health, R9 capabilities, `knowledgeAutoSync` telemetry & counts | None | HTTP `200 OK`: `{"ok": true, "version": "r9-voice-18tools-persistent-live-ai", "geminiModel": "models/gemini-3.8-live", "knowledgeRefreshEndpoint": "/api/unit4/knowledge/refresh", "knowledgeAutoSync": {"backgroundPollEnabled": true, "publishedRef": "origin/main", "indexedOriginMainSha": "...", "lastCheckedAt": "...", "lastRebuiltAt": "...", "rebuildCount": N, "dynamicRoomDiscovery": true, "dynamicManualPdfDiscovery": true, "unindexedManualsCount": M}, "galleryEndpoint": "/api/unit4/gallery", "galleryUploadEndpoint": "/api/unit4/gallery/upload", "allowedGalleries": ["renders", "references"], "allowedRooms": [...], "voiceTools": [...18 tools...]}` |
| `POST /api/unit4/voice-token` | Allowlisted `Origin` | Mint single-use Gemini Live `models/gemini-3.8-live` ephemeral token (`<450ms` cached-model fast path) pre-grounded on active room & `planId` | JSON body: `{"room": "<slug>", "planId": "<optional-plan-slug>", "uiLanguage": "en\|es\|ru", "speechLocale": "en-US\|es-MX\|ru-RU"}` (infers `planId`/`room` from `Referer` across `/plans/*`, `/documents/*`, `/wiki-docs/*` when omitted) | HTTP `200 OK`: `{"ok": true, "token": "auth_tokens/...", "model": "models/gemini-3.8-live", "uiLanguage": "en\|es\|ru", "room": "...", "planId": "...", "preloadedSkills": [...], "preloadedManuals": [...], "setup": {"realtimeInputConfig": {"automaticActivityDetection": {"startOfSpeechSensitivity": "START_SENSITIVITY_HIGH", "endOfSpeechSensitivity": "END_SENSITIVITY_HIGH", "prefixPaddingMs": 100, "silenceDurationMs": 450}}, "systemInstruction": {...}, "tools": [...18 tools...]}, "wsUrl": "wss://..."}` |
| `GET\|POST /api/unit4/knowledge` | None (or `X-Unit4-Key`) | Search scrubbed R8 project knowledge (`STATUS-NOW`, `SPEC.md`, `TISA-RULINGS.md`, dynamic `<room>/` docs, `origin/main` HTML plan/packet sheets, manuals & triage) | Query params (or JSON body): `q` / `query` (search string), `room` (optional room slug), `plan_id` (optional plan slug), `scope` (`all`, `wiki`, `specs`, `architecture`, `interactive_plan`, `manuals`, `triage`), `limit` (1–50) | HTTP `200 OK`: `{"ok": true, "schema": "unit4-knowledge-query-v1", "count": N, "totalMatched": M, "results": [{"id": "...", "title": "...", "snippet": "...match-centered excerpt...", "text": "...", ...}], "interactivePlans": {...}, "allowedRooms": [...]}` (strictly `0` currency symbols, `0` retired 3-character panel codes, `0` secrets) |
| `POST /api/unit4/knowledge/refresh` | Allowlisted `Origin` (`403` if missing/disallowed) | Trigger immediate `origin/main` SHA check & in-place knowledge rebuild after a GitHub push (supplements the `90s` background watcher) | Empty or `{}` JSON body; global singleton rate bucket (`4/min`, immune to `X-Forwarded-For` / `Tailscale-User-Login` rotation; callers exceeding `4/min` receive `429` while the `90s` daemon continues syncing) + `15s` server-side minimum fetch interval under `fcntl.flock` | HTTP `200 OK`: `{"ok": true, "rebuilt": true\|false, "throttled": false\|true, "sourceRef": "origin/main", "sourceSha": "<40-hex>", "recordCount": N, "lastCheckedAt": "...", "lastRebuiltAt": "..."}` (`503` if git ref unavailable) |
| `POST /api/unit4/wiki-intake` & `/api/unit4/wiki-intake/voice-memo` (also `/api/unit4/intake`) | Allowlisted `Origin` (or `X-Unit4-Key`) | Field notes, Drag-and-Comment pin corrections (`intent: "fix"`), voice memos, multi-photo/camera capture & structured `proposed_edit` intake | JSON body: `{"room": "<slug>", "planId": "<optional>", "author": "<name>", "note": "<text>", "transcript": "<text>", "edit_kind": "pin_correction\|...", "document_id": "...", "pdf_page": 1, "x_pct": 42.5, "y_pct": 31.0, "photo": {...} or "<data-url>", "photos": [...], "proposed_edit": {...}}` | HTTP `200 OK`: `{"ok": true, "submission_id": "u4-...", "room": "...", "triage_markdown_path": "...", "saved_photos": [...], "interactive_plan_hint": {...}}` |
| `POST\|GET /api/unit4/product-lookup` | None (or `X-Unit4-Key`) | Tile & material lookup by name, HTTPS URL, or live camera photo with matching trim & zero-metal validation (`unit4-product-lookup/2`) | JSON body (or `?q=`): `{"mode": "query_search\|url_search\|camera_vision", "query": "...", "url": "https://...", "image_data_url": "data:image/...", "room": "kitchen-oven-range", "check_matching_trim_parts": true, "include_retail_estimate": false}` | HTTP `200 OK`: `{"ok": true, "outcome": "matched\|ambiguous\|no_match\|unavailable", "product": {...}, "candidates": [...], "source": "...", "zero_metal_trim_guidance": "..."}` |
| `GET /api/unit4/gallery` | None | Fetch per-room dual galleries (`renders` = Rendered Images & Mockups, `references` = Reference Photos) | Query params: `room=<room_key>` (one of 16 `ALLOWED_ROOMS`, room alias, or `all`), optional `gallery=renders\|references` | HTTP `200 OK`: `{"ok": true, "schema": "unit4-room-gallery-v2-dual", "room": "...", "galleryFilter": "all", "allowedGalleries": ["renders", "references"], "rendersCount": N, "referencesCount": M, "count": N+M, "renders": [...], "references": [...]}` (`400` on invalid room or gallery key) |
| `POST /api/unit4/gallery/upload` | Allowlisted `Origin` | Upload an image to a room's `renders` or `references` gallery on Drive-synced SMB storage without touching locked `.md` specs | Supports `application/json` (`{"room": "<room_key>", "gallery": "renders\|references", "caption": "...", "author": "...", "filename": "...", "image_base64": "data:image/...;base64,..."}`) or `multipart/form-data` (`room`, `gallery`, `caption`, `author`, file `file`/`image`/`photo`) | Validates `room` in `ALLOWED_ROOMS`, `gallery` in `{"renders", "references"}`, magic-byte MIME (`image/jpeg`, `image/png`, `image/webp`, `image/gif`, `image/heic`), max `15 MB`, scrubs currency/private strings, writes `<Unit 4 Root>/room-gallery/<room>/<gallery>/<filename>` + atomic in-place `gallery-manifest.json`, returns HTTP `200 OK` |
| `GET /api/unit4/gallery/file/<room_key>/<gallery>/<filename>` (and `/file/<room_key>/<filename>`) | None | Serve binary gallery image with traversal guard & PNA/CORP headers | URL path segments `<room_key>`, `<gallery>` (`renders\|references`), `<filename>` (`^[A-Za-z0-9][A-Za-z0-9._-]{0,120}`) | HTTP `200 OK` binary image with `Content-Type`, `Cache-Control: public, max-age=3600`, `X-Content-Type-Options: nosniff`, `Cross-Origin-Resource-Policy: cross-origin`, `Access-Control-Allow-Origin`, `Access-Control-Allow-Private-Network: true` (`400` on traversal/invalid key, `404` if missing) |
| `GET /api/unit4/manuals` & `/manuals/file/<pdf>` | None | Serve verified `%PDF-` OEM installation manuals, `UNIT4-OEM-MANUALS-INDEX.json`, and newly dropped unindexed `manuals/*.pdf` entries | Optional `room`, `plan_id`, `category`, `q` filters | HTTP `200 OK` JSON index (`count`, `manuals`, `unindexedCount`, `unindexedManuals`) or binary `%PDF-` stream (`0` currency symbols, `PNA: true`) |
| `POST\|GET /api/unit4/specialist-support` (alias `/api/unit4/field-support`) & `GET /api/unit4/pm-skill` | None (or `X-Unit4-Key`) | Non-voice typed & secondary `Ask AI` Specialist consultation (`11.5s` ceiling: `Gemini 4 Neon`/`Carbon` -> Mac mini `ollama/gemma4:26b` -> unbilled open-weights Gemma 4 -> deterministic excerpt; `sips` `.heic`->`JPEG`, `0` Flash) & skill hydration | JSON body (or `multipart/form-data` / `?q=`): `{"question": "...", "room": "<slug>", "planId": "<optional>", "step": "<optional>", "uiLanguage": "en\|es\|ru", "contextSummary": "<active viewport/SVG/pin context>", "tier": "neon\|carbon", "photo": "<optional data-url>"}` | HTTP `200 OK`: `{"ok": true, "answer": "...", "model_used": "...", "generated_by": "model\|deterministic_excerpt", "matched_specialists": [...], "matched_manuals": [...], "latency_ms": N}` (outbound scrubbed: `0` currency symbols, `Dining Subpanel` naming, `0` Private leaks) |
| `POST /api/unit4/dictate` | None (or `X-Unit4-Key`) | Transcribe short recorded audio clip verbatim (`0` Flash) | JSON body: `{"audio": "data:audio/...;base64,...", "language": "en\|es\|ru"}` | HTTP `200 OK`: `{"ok": true, "transcript": "...", "language": "..."}` (structured JSON error on malformed audio) |

### 2.2 All 16 Allowlisted Rooms (`ALLOWED_ROOMS`)

`home`, `roadmap`, `decisions`, `kitchen`, `kitchen-oven-range`, `kitchen-sink-north`, `bathroom`, `electrical`, `laundry`, `bedroom`, `living-dining`, `hallway`, `paint-floors`, `hvac`, `attic-access`, `agents`.

### 2.3 All 18 Voice Agent R9 Tools (`VOICE_TOOLS_DECLARATION`)

1. `query_todoist_cards` — Search and filter Unit 4 Todoist cards and synchronized wiki checklist/spec items by room, keyword, card ID, or status (`all`, `open`, `done`).
2. `navigate_room` — Open an approved Unit 4 room or overview page and return its governing spec, checklist, and document list.
3. `focus_section` — Scroll to and focus a section heading inside the current room page.
4. `open_document` — Open an approved crew PDF drawing or plan in the in-page viewer (optionally at a specific page).
5. `go_to_document_page` — Scroll the currently open in-page PDF document to a specific 1-based page number.
6. `read_active_document` — Read the governing spec, checklist, active `#u4PlanFrame` / standalone guided plan step, or viewport-visible static HTML builder/DIY/packet `.sheet` / `<section>` currently open on screen, including visible `<svg><text>` drawing callouts and active `.u4-pin-dot` spot markers.
7. `set_language` — Switch the wiki UI chrome between English (`en`), Mexican Spanish (`es`), and Russian (`ru`) without clearing drafts.
8. `fill_draft_note` — Populate a visible draft note in the room Field Reports form or Quick-Post panel verbatim in the speaker's language.
9. `submit_voice_memo` — Route a confirmed note verbatim into Google Drive `to-triage/` after mandatory 2-step readback confirmation.
10. `show_room_renders` — Display clickable Unit 4 concept renders / visual mockups in chat and on the room page.
11. `get_pm_standup_brief` — Fetch the live Unit 4 Project Manager standup brief from Mac mini (`STATUS-NOW.md` excerpt, Pass 1 new `to-triage/` items, Pass 2 `_deferred/` items, and room checklist counts).
12. `load_pm_skill` — Load a Unit 4 Project Manager or trade specialist `SKILL.md` playbook (with scrubbed `references/*.md` and removable Unit 4 overlay context) by slug from the synced Unit 4 workspace.
13. `apply_pm_action` — PIN-gated PM action (`X-Unit4-PM-Pin` required). **Required behaviour (contract R3; product spec §2.11):** a new Todoist card is created only for a scoped human request or a proposal Tisa has approved and assigned; otherwise the action prepares a proposal in `to-triage/` and creates no card. **Installed behaviour (2026-12-04):** 405's narrow containment (T1a, release `43e091b`) is installed on the Mini and both services were reloaded (13:12Z). An agent-initiated create now produces a proposal (`proposed_pending_tisa_decision`) instead of a card. The PM PIN is still not configured, so `POST /api/unit4/pm-action` is refused (HTTP 403). Still pending: actual proposal use in normal work, and the approved-creation route (T1b) with human-request binding, idempotent retry and reconciliation (405, `unit4-bi4.3`). The wider Todoist workflow is not yet repaired.
14. `query_wiki_and_backend_knowledge` — Search all scrubbed R8 records (`START-HERE.md`, `STATUS-NOW.md`, `continuity/TISA-RULINGS.md`, room `SPEC.md`s & `CHECKLIST.md`s, canonical JSON plan models, all published `origin/main` HTML builder/DIY/packet/document/wiki-doc sheets, OEM manuals, frontend style guide, and backend runbooks) with match-centered `snippet` retrieval and governing-authority ranking.
15. `propose_wiki_or_plan_edit` — Capture a structured edit proposal (`room`, `edit_kind`, `target_item`, `new_value`, `old_value`, `measure_boundary`, `author`, `verbatim_request`, `spoken_confirmation`) into `to-triage/` with an automatic `:8444` interactive-plan routing hint.
16. `show_plan_view` — Open or switch to any published interactive plan (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`, `kitchen-floor-plan`, `kitchen-west-ks4`, `kitchen-electrical`, `whole-unit-electrical`, `dining-subpanel`, `attic-hatch`, `hvac-layout`, `murphy-door`) and/or switch its active wall elevation (`south`, `east`, `west`, `north`, `plan`, `all`), `step` number, or `zoom` level.
17. `update_plan_state` — Live-edit or adjust a dimension, slider, option toggle, or movable node (`action`, `target`, `value`) on the currently active interactive plan in real time.
18. `capture_screen_snapshot` — Capture an iOS-bounded (`<= 1600px`, `<= 2.56 MP`) SVG-to-Canvas JPEG visual snapshot (`target`, `label`) of the currently visible interactive plan step or static HTML builder/DIY/packet sheet (including computed page `<style>` rules and overlaid `.u4-pin-dot` markers) so it appears in the conversation and `models/gemini-3.8-live` inspects what is on screen.

### 2.4 Product Lookup SSRF Protection & Zero-Metal Edge Rule

- **SSRF Guard (`url_search` mode):**
  - Only `https://` URLs with a valid public hostname are permitted (`http://`, `file://`, `ftp://`, `data://`, and credentials in URLs are rejected with HTTP `400`).
  - Resolves target hostnames via `socket.getaddrinfo` before any outbound fetch and rejects any IP address that is loopback (`127.0.0.0/8`, `::1`), private (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), link-local (`169.254.0.0/16`, `fe80::/10`), multicast, unspecified, or Tailscale CGNAT (`100.64.0.0/10`), as well as `.local`, `.lan`, `.internal`, and `.ts.net` suffixes.
- **Matching Trim Parts & Zero-Metal Enforcement:**
  - `check_matching_trim_parts` defaults to `true`: every product result returns `matching_trim_parts[]` (surface bullnose, pencil liner, quarter-round molding, cove base) and `recommended_trim_options[]`.
  - Any metallic or aluminum edge profile strings are scrubbed from `edge_profile_options`, `recommended_trim_options`, and product `notes`.
  - `zero_metal_trim_guidance` enforces Unit 4's locked standard: ceramic bullnose, glazed pencil trim, quarter-round ceramic molding, or color-matched 100% silicone at inside 90-degree corners, and **never** 45-degree mitered tile edges on flat wall returns (which expose a fragile 90-degree lip where tile meets flat painted drywall).
- **Default Zero-Currency Contract:**
  - `include_retail_estimate` defaults to `false`. When `false` (mandatory for all public GitHub Pages crew pages), `retail_estimate` is `null` and the serialized JSON response contains zero currency symbols.

---

## 3. Service 2 — Tailscale-Only Interactive Plan Edits & End-of-Day Review (`:8444` -> `127.0.0.1:8792`)

- **LaunchAgent Label:** `com.tisa.unit4-plan-edits`
- **Plist Path:** `/Users/tisavo/Library/LaunchAgents/com.tisa.unit4-plan-edits.plist`
- **Deployed Script (Mac mini):** `/Users/tisavo/.local/share/unit4-plan-edits/mini_unit4_plan_edits_server.py`
- **Canonical SMB Source:** `work-control/unit4-plan-edits-r1/mini_unit4_plan_edits_server.py`
- **Unit Test Suite:** `work-control/unit4-plan-edits-r1/test_mini_unit4_plan_edits_server.py` (`5/5` tests `OK`)
- **Tailnet-Only HTTPS Base URL:** `https://mac-mini.tailcf4007.ts.net:8444/api/unit4/plans`

### 3.1 All 12 Allowlisted `:8444` `plan_id`s (6 Trade Modules + 6 `RoomModel v1` Room Seeds)

| `plan_id` | Canonical Seed JSON Path (SMB & Drive) | Governing Spec (`EOD accept` Target) | `room_id` | `element_label` | Live GitHub Pages Route |
|---|---|---|---|---|---|
| `kitchen-west-ks4` | `kitchen/kitchen-west-ks4-plan-data.json` | `kitchen/SPEC.md` | `kitchen` | `K-S4` | `./plans/kitchen-west-ks4/` |
| `kitchen-floor-plan` | `kitchen/kitchen-cabinet-schedule.json` | `kitchen/SPEC.md` | `kitchen` | `KITCHEN-FLOOR-PLAN` | `./plans/kitchen-floor-plan/` |
| `kitchen-electrical` | `kitchen/kitchen-electrical-plan-data.json` | `kitchen/SPEC.md` | `kitchen` | `KITCHEN-ELECTRICAL-01` | `./plans/kitchen-electrical/` |
| `attic-hatch` | `attic/attic-hatch-plan-data.json` | `attic/SPEC.md` | `attic` | `ATTIC-HATCH-01` | `./plans/attic-hatch/` |
| `hvac-layout` | `hvac/hvac-layout-plan-data.json` | `hvac/SPEC.md` | `hvac` | `HVAC-ATTIC-LAYOUT-01` | `./plans/hvac-layout/` |
| `murphy-door` | `laundry/murphy-door-plan-data.json` | `laundry/SPEC.md` | `laundry` | `MURPHY-DOOR-B` | `./plans/murphy-door/` |
| `bathroom` | `bathroom/bathroom-plan-data.json` | `bathroom/SPEC.md` | `bathroom` | `BATHROOM-ROOM-SEED` | `./plans/bathroom-electrical/`, `./plans/bathroom-tile/`, `./plans/bathroom-wainscot/` |
| `kitchen` | `kitchen/kitchen-plan-data.json` | `kitchen/SPEC.md` | `kitchen` | `KITCHEN-ROOM-SEED` | `./plans/kitchen-floor-plan/` |
| `bedroom` | `bedroom/bedroom-plan-data.json` | `bedroom/SPEC.md` | `bedroom` | `BEDROOM-ROOM-SEED` | `#bedroom` |
| `living-dining` | `living-dining/living-dining-plan-data.json` | `living-dining/SPEC.md` | `living-dining` | `LIVING-DINING-ROOM-SEED` | `#living-dining` |
| `hallway` | `hallway/hallway-plan-data.json` | `hallway/SPEC.md` | `hallway` | `HALLWAY-ROOM-SEED` | `#hallway` |
| `laundry` | `laundry/laundry-plan-data.json` | `laundry/SPEC.md` | `laundry` | `LAUNDRY-ROOM-SEED` | `#laundry` |

### 3.2 HTTP Endpoints & Optimistic Concurrency on `:8444` (`:8792`)

| Method & Path | Tailnet Guard | Purpose | Request Schema | Response & Storage Contract |
|---|---|---|---|---|
| `OPTIONS /api/unit4/plans/*` | Rejects Funnel (`403`) | CORS & PNA preflight | `Origin: https://tisa-a11y.github.io`, `Access-Control-Request-Private-Network: true` | HTTP `204 No Content` with `Access-Control-Allow-Private-Network: true` |
| `GET /api/unit4/plans/health` | Rejects Funnel (`403`) | Service-level health across all 6 plans | None | HTTP `200 OK`: `{"ok": true, "service": "unit4-plan-edits-r1", "allowlisted_plans": [...]}` |
| `GET /api/unit4/plans/<plan_id>/health` | Rejects Funnel (`403`) | Per-plan health, seed readiness & revision check | None | HTTP `200 OK`: `{"ok": true, "plan_id": "...", "seed_ready": true, "base_rev": "...", "pending_eod_count": 0, "governing_spec": "..."}` |
| `GET /api/unit4/plans/<plan_id>` | Rejects Funnel (`403`) | Fetch live seed JSON & pending EOD queue | None | HTTP `200 OK`: `{"ok": true, "plan_id": "...", "base_rev": "...", "plan_data": {...}, "pending_eod": [...]}` |
| `POST /api/unit4/plans/<plan_id>/override` | Requires `Tailscale-User-Login` (Rejects Funnel `403`) | Apply an immediate in-place field override & queue for EOD review | `{"base_rev": "<current-rev>", "author": "...", "reason": "...", "measure_boundary": "wall_to_wall|to_outer_casing|to_casing_edge|clear_between_casings|rough_opening|aff|subfloor", "patch": {...}}` | Verifies `base_rev` (returns HTTP `409 Conflict` on mismatch), validates schema & private-data regex firewall (returns HTTP `400` on violation or attempt to mutate `flagged_clashes`), snapshots exact pre-edit bytes, writes JSON in place (`r+`/`seek(0)`/`write`/`truncate`/`fsync`), and logs an EOD review record to `to-triage/`. |
| `POST /api/unit4/plans/<plan_id>/eod` | Requires `Tailscale-User-Login` (Rejects Funnel `403`) | End-of-Day `accept` (promote to `SPEC.md`) or `reject` (atomic byte revert) | `{"action": "accept|reject", "base_rev": "<current-rev>", "override_id": "optional-id", "reviewer": "...", "note": "..."}` | **`reject`**: atomically restores exact pre-edit byte snapshot in place (`st_ino` preserved). **`accept`**: invokes `work-control/safe_unit4_write.py` to record accepted dimension/option in the governing room `SPEC.md` (`st_ino` and Google Drive File ID preserved). |

---

## 4. Networking, Tailscale DNS Split & Chrome 142+ Local Network Access (LNA / PNA)

### 4.1 Why Off-Tailnet and On-Tailnet Devices Resolve `mac-mini.tailcf4007.ts.net` Differently

| Client Network State | DNS Resolver Used | Resolved IP for `mac-mini.tailcf4007.ts.net` | Reachable Ports | Browser Network Classification (From `https://tisa-a11y.github.io`) |
|---|---|---|---|---|
| **Off-Tailnet** (e.g., crew phone or tablet on cellular / external Wi-Fi) | Public DNS | `208.111.34.11` / `208.111.35.209` (Tailscale Funnel public ingress relays) | `:443 /api/unit4/*` (`:8791` Funnel) | **Public -> Public HTTPS** (Zero Chrome LNA prompt; standard CORS) |
| **On-Tailnet** (e.g., Tisa's or John's MacBook / iPhone connected to Tailscale) | Tailscale MagicDNS (`100.100.100.100`) | `100.114.3.50` (Tailscale CGNAT `100.64.0.0/10`) | `:443 /api/unit4/*` (`:8791`) **AND** `:8444 /api/unit4/plans/*` (`:8792` Tailnet-Only) | **Public (`github.io`) -> Private/CGNAT (`100.114.3.50`)** — Triggers Chromium Private Network Access (`PNA`) & Chrome 142+ Local Network Access (`LNA`) checks |

### 4.2 Server-Side PNA Headers & Client-Side Chrome 142+ Site Permission

1. **Mandatory Server Header (`Access-Control-Allow-Private-Network: true`):**
   - Both `mini_unit4_live_server.py` (`:8791`) and `mini_unit4_plan_edits_server.py` (`:8792` / `:8444`) emit `Access-Control-Allow-Private-Network: true` on **every** `OPTIONS` preflight and HTTP response when `Origin` matches the allowlist (`https://tisa-a11y.github.io` or `http(s)://localhost:*` / `127.0.0.1:*`).
   - Enforced by automated unit tests in `test_voice_r8_server.py` and `test_mini_unit4_plan_edits_server.py`.
2. **One-Time Chrome 142+ User Action on Tailnet Devices:**
   - When browsing `https://tisa-a11y.github.io/unit4-wiki-pages/` on a device actively connected to Tailscale, Chrome 142+ gates fetches to `100.114.3.50` behind a browser site permission (`Local network access`).
   - If the permission was dismissed or blocked in Chrome:
     1. Click the **tune / lock icon** on the left side of the Chrome address bar on `https://tisa-a11y.github.io/unit4-wiki-pages/`.
     2. Set **`Local network access`** to **`Allow`**.
     3. Reload the page (`Cmd+R`). Both `:443` (`/api/unit4/*`) and `:8444` (`/api/unit4/plans/*`) will connect immediately (`200 OK`).

---

## 5. Storage Integrity, Inode Preservation, SQLite WAL & LaunchAgent Operations

### 5.1 File-Overwrite & Inode Preservation Guard (`AGENTS.md` Mandatory Rule)

1. **One Mac Write Path:**
   - All writes to the Unit 4 project folder MUST go through the canonical SMB / local Mini path:
     - MacBook Pro: `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4` (or `~/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4`)
     - Mac mini local disk: `/Users/tisavo/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4`
   - Never write through `~/Tisa AI/Agent Shared - Mini Hosted (Drive)` / `GoogleDrive-*` (blocked by `work-control/safe_unit4_write.py` to prevent dual-sync inode splits and `(1)` conflict copies).
2. **In-Place File Mutations (`st_ino` & Google Drive File ID Preserved):**
   - `work-control/safe_unit4_write.py` acquires `work-control/.unit4-writer.lock`, verifies `--expected-sha256`, archives the prior snapshot to `continuity/_superseded/`, and writes strictly via `r+`, `seek(0)`, `write()`, `truncate()`, and `os.fsync()`.
   - `mini_unit4_plan_edits_server.py` and `build_r8_knowledge.py` use the exact same `r+` / `seek(0)` / `write()` / `truncate()` / `os.fsync()` contract under `fcntl.flock` when updating plan seed JSON files and `work-control/unit4-backend-knowledge-latest.json`.

### 5.2 SQLite WAL & Dual-Write Intake Persistence

- **Local SQLite WAL Database (Mac mini):** `/Users/tisavo/.local/share/unit4-intake/unit4_wiki_intake.sqlite3` (`PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;`).
- **Local JSONL Audit Log (Mac mini):** `/Users/tisavo/.local/share/unit4-intake/submissions.jsonl`.
- **Shared Google Drive Triage Folder (`to-triage/`):**
  - Every field note, voice transcript, photo upload (`dict` `{name, type, size, data}` or `str` data URL or `photos[]` array), and structured `proposed_edit` writes a timestamped Markdown intake card and decoded media files directly into `/Users/tisavo/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/to-triage/` (Drive folder ID `17YOsBteJtPSV6KiByPPvtVkiu-dr11kA`).

### 5.3 LaunchAgent Backup, Restart & Verification Runbook (`changing-live-services`)

Before modifying any live script or plist on `mac-mini-agent`:

1. **Back Up Outside `~/Library/LaunchAgents/`:**
   ```bash
   mkdir -p /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name
   chmod 700 /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name
   cp -p /Users/tisavo/.local/share/unit4-intake/mini_unit4_live_server.py /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/mini_unit4_live_server.py.bak
   cp -p /Users/tisavo/.local/share/unit4-intake/base-knowledge.json /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/base-knowledge.json.bak
   cp -p /Users/tisavo/.local/share/unit4-plan-edits/mini_unit4_plan_edits_server.py /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/mini_unit4_plan_edits_server.py.bak
   cp -p /Users/tisavo/Library/LaunchAgents/com.tisa.unit4-wiki-intake.plist /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/com.tisa.unit4-wiki-intake.plist.bak
   cp -p /Users/tisavo/Library/LaunchAgents/com.tisa.unit4-plan-edits.plist /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/com.tisa.unit4-plan-edits.plist.bak
   chmod 600 /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/*.bak
   shasum -a 256 /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/*.bak > /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/SHA256SUMS.manifest
   chmod 600 /Users/tisavo/.local/share/tisa-skill-backups/YYYY-MM-DD-unit4-change-name/SHA256SUMS.manifest
   ```
2. **Fetch `origin/main`, Rebuild Knowledge Base & Run Full Unit-Test Suites:**
   ```bash
   git -C /Users/tisavo/Code/unit4-wiki-pages fetch origin --prune
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-intake/build_r8_knowledge.py
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-intake/test_voice_r8_server.py -v
   /usr/bin/python3 "/Users/tisavo/Tisa AI/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/work-control/tests/test_unit4_dd2_voice_and_plan_qa.py" -v
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-plan-edits/test_mini_unit4_plan_edits_server.py -v
   /usr/bin/python3 -m unittest /Users/tisavo/Code/unit4-wiki-pages/tests/test_plan_pages_ai_and_drag_ask.py -v
   ```
3. **Restart LaunchAgents & Verify Live PIDs + Tailscale Routing:**
   ```bash
   launchctl kickstart -k gui/501/com.tisa.unit4-wiki-intake
   launchctl kickstart -k gui/501/com.tisa.unit4-plan-edits
   launchctl list | grep -E "com.tisa.unit4-(wiki-intake|plan-edits)"
   /Applications/Tailscale.app/Contents/MacOS/Tailscale funnel status
   ```
   - Confirm `:443 /api/unit4` proxies to `http://127.0.0.1:8791/api/unit4` (`Funnel on`) and `:8444` proxies to `http://127.0.0.1:8792` (`tailnet only`).
4. **Verify Live Endpoints Over Tailscale (`12/12` `:8444` Plans + `:8791` Health, Voice Token, Knowledge & Specialist Support):**
   - `GET https://mac-mini.tailcf4007.ts.net/api/unit4/healthz` -> HTTP `200 OK`, `Access-Control-Allow-Private-Network: true`, `18` `voiceTools` on `models/gemini-3.8-live`.
   - `POST https://mac-mini.tailcf4007.ts.net/api/unit4/specialist-support` with `Origin: https://tisa-a11y.github.io` -> HTTP `200 OK`, `latency_ms < 11500`, `0` currency symbols, `0` retired 3-character panel codes.
   - `GET https://mac-mini.tailcf4007.ts.net:8444/api/unit4/plans/<plan_id>/health` across all 12 allowlisted `plan_id`s (`kitchen-west-ks4`, `kitchen-floor-plan`, `kitchen-electrical`, `attic-hatch`, `hvac-layout`, `murphy-door`, `bathroom`, `kitchen`, `bedroom`, `living-dining`, `hallway`, `laundry`) with header `Origin: https://tisa-a11y.github.io` -> HTTP `200 OK`, `seed_ready: true`, `Access-Control-Allow-Private-Network: true`.

---

## 6. Cross-References & Governing Documents

- **Frontend Style Guide & Two-Layer UI Contract:** `work-control/UNIT4-FRONTEND-STYLE-GUIDE.md`
- **Service 1 (`:8791`) Detailed Runbook:** `work-control/unit4-gemini-live-mini-r5/README.md`
- **Service 2 (`:8444` / `:8792`) Detailed Runbook:** `work-control/unit4-plan-edits-r1/README.md`
- **Compiled Knowledge Snapshot (SMB / Drive):** `work-control/unit4-backend-knowledge-latest.json`
- **Project Front Door & Standing Rules:** `START-HERE.md` and `AGENTS.md`

---

## 6. Canonical `to-triage/` Gate -> `STATUS-NOW.md` Promotion Pipeline & 3-Surface AI Parity (`2026-11-29`)

Every Unit 4 assistant surface — **(1) Tisa's Local & Cloud Agents** (Antigravity, Gemini, Claude, ChatGPT, Codex), **(2) John's Loaded `R5` Project Manager Plugin**, and **(3) the `:8791` Crew Wiki Live AI Helper** — shares one single intake gate and promotion pipeline (`work-control/unit4_pipeline.py` + `work-control/pin_autofix_router.py` + `work-control/safe_unit4_write.py`):

```mermaid
flowchart TD
  subgraph Inbound["Step 1 — ONE Single Intake Drop Gate: to-triage/ (17YOsBteJtPSV6KiByPPvtVkiu-dr11kA)"]
    SOLO_T["Solo Tisa Session Minutes / Rulings<br/>speaker_role: tisa_owner"]
    SOLO_J["Solo John Debriefs & Tape Measurements<br/>speaker_role: john_lead (Zero manual filing)"]
    JOINT["Joint Tisa + John Session Minutes<br/>Draft -> Approved by Tisa -> Triaged"]
    FIELD["Wiki +Note, Camera, Verbatim Audio & Drag-Pins<br/>:8791 /wiki-intake & :8444 /override"]
    TD_DONE["7-Day Completed Todoist Tasks<br/>sync_completed_todoist_to_triage.py (*_todoist-completed_*)"]
  end

  TRIAGE["to-triage/ Structured TriageEnvelope v1<br/>+ Zero-Lag pending_triage_notes[] Badge"]

  subgraph Gate["Step 2 — Two-Pass Triage, Photo & Authority Gates (unit4_pipeline.py)"]
    L1["Lane A: Tisa Owner Lock (tisa_owner -> Locked by Tisa)<br/>OR Verified Field Fact (photo + tape + measure_boundary)<br/>OR Evidence-Reviewed Completion (photo/test actually reviewed)"]
    L2["Lane B: Non-Tisa Scope/Design/Purchase/Assignment/Hold Question<br/>Clamped to Open — Needs Tisa (NEVER Locked by Tisa)"]
    L3["Lane C: Completion without photo yet, or Blank Shell<br/>Record completion as reported; later photo enriches same card; blank shell held in to-triage/"]
  end

  subgraph Promote["Step 3 — Atomic In-Place Same-Pass Promotion & to-triage/_done/ Archive"]
    SN["STATUS-NOW.md (1–2 Page Live Snapshot)<br/>+ continuity/STATUS-HISTORY.md<br/>via safe_unit4_write.py (st_ino preserved)"]
    BRIEF["work-control/CURRENT-UNIT4-BRIEF.{md,json}<br/>+ :8791 base-knowledge.json (3-Surface Startup Parity)"]
    PJSON["Master Room <room>/<room>-plan-data.json<br/>status_sync + active_holds + measured_dimensions<br/>Instant ↻ Refresh (:8444?live_refresh=1)"]
    SPEC["<room>/SPEC.md + CHECKLIST.md + Todoist 1:1<br/>+ Per-Trade Wall-by-Wall Reference PDFs"]
    ARCH_DONE["to-triage/_done/ (1XQN1VVJVUryx40nLPK0R670hHTmD1bXs)<br/>ALL Routed Minutes, Field Notes, Pins & Checks<br/>(sessions/ = Frozen Historical Archive Only)"]
    ARCH_DEF["to-triage/_deferred/ (1hprlZ5SfLt_WrUzo9A1nJrRnu3a2QOLV)<br/>Open Owner Deliberations"]
  end

  SOLO_T & SOLO_J & JOINT & FIELD & TD_DONE --> TRIAGE
  TRIAGE --> L1 & L2 & L3
  L1 --> SN & BRIEF & PJSON & SPEC
  SN & SPEC --> ARCH_DONE
  L2 --> ARCH_DEF
```

### 6.1 Step-by-Step `to-triage/` -> `STATUS-NOW.md` Promotion Specification

1. **Step 1 — Structured `TriageEnvelope v1` Capture Into the ONE `to-triage/` Gate (`17YOsBteJtPSV6KiByPPvtVkiu-dr11kA`):**
   - **No session bypasses `to-triage/` (`sessions/` is Frozen Historical Archive Only):** Solo-Tisa sessions, solo-John sessions, joint Tisa+John sessions, `:8791` field notes/photos/verbatim audio transcripts, `wiki_pin_correction` drag-pins, and `*_todoist-completed_*` 7-day Todoist checks ALL write into `to-triage/` first — never write or archive new files into `sessions/`.
   - **Structured `TriageEnvelope` Fields (`unit4_pipeline.py sync-triage`):** Tags `speaker_role` (`tisa_owner | john_lead | crew`), `session_mode` (`solo_tisa | solo_john | joint_tisa_john | field_note | wiki_pin | todoist_completed`), `rooms[]`, `item_kind` (`measured_fact | task_completion | open_question | owner_decision`), and `measure_boundary` at capture time.
   - **Zero-Lag Pending Visibility (`pending_triage_notes[]`):** `python3 work-control/unit4_pipeline.py status --write-brief` surfaces untriaged `to-triage/` items immediately in `CURRENT-UNIT4-BRIEF.{json,md}` and `:8791` responses with explicit badge **`PENDING TRIAGE — NOT YET LOCKED`**, giving all 3 AI surfaces immediate awareness before formal closeout without overwriting locked `SPEC.md` scope.
2. **Step 2 — Two-Pass Classification, Completion Evidence, Blank-Shell & Authority Gates** (verification photos are requested, not required):
   - **Strict Speaker Authority Gate:** Only `speaker_role == "tisa_owner"` can lock an `owner_decision`, crew assignment, or schedule release (`Locked by Tisa`). Any solo-John or crew item proposing a layout, finish, SKU, purchase, crew assignment, schedule date, or hold-release change is automatically clamped by `unit4_pipeline.py` to `item_kind: "open_question"`, `decision_state: "needs_tisa"`. It stays as a prepared item in `to-triage/` (or `to-triage/_deferred/` `1hprlZ5SfLt_WrUzo9A1nJrRnu3a2QOLV`), never as a new Todoist card, until Tisa decides (contract R3).
   - **Factual Measurement Gate:** Clear photo + tape reading with named `measure_boundary` (`wall_to_wall`, `to_outer_casing`, `to_casing_edge`, `clear_between_casings`, `rough_opening`, `aff`, `subfloor`) qualifies as `field_verified` unless it conflicts with a locked design choice (flagged **Conflict for Tisa & John**).
   - **Completion & Blank-Shell Handling (contract R3):** a human check-off before its photo or report is a valid completion. Record it promptly (actor, time, task) as *reported*; later notes and photos enrich the same card and event, and it becomes *field-verified* only with evidence. A missing photo alone never reopens a card, sets a due date or assigns anyone; a genuine contradiction or unmet prerequisite is surfaced for a person. Any installed code still reopening cards is legacy behaviour under correction by 405. Zero-char blank cloud doc shells remain held in `to-triage/` until confirmed.
3. **Step 3 — Atomic Same-Pass Promotion & Single Post-Gate `to-triage/_done/` Archive:**
   - Each written surface is read back on its own; a same-pass write does not by itself prove that the runtime, issued PDFs or the deployed site changed.
   - **Living Markdown (`safe_unit4_write.py`):** Locks `work-control/.unit4-writer.lock`, archives pre-edit bytes to `continuity/_superseded/`, updates `STATUS-NOW.md` (kept lean at `1–2` human-first pages, with historical weeks archived in `continuity/STATUS-HISTORY.md`) and `<room>/SPEC.md` + `CHECKLIST.md` + `CURRENT.md` strictly in place (`st_ino` & Drive File ID preserved).
   - **Master Room JSON + 3-Surface Brief (`unit4_pipeline.py` + `build_r8_knowledge.py`):** Updates `status_sync` (`status_now_sha256`, `verified_installed`, `pending_triage_notes[]`) and `active_holds` inside `<room>/<room>-plan-data.json` (`r+b`), regenerates `work-control/CURRENT-UNIT4-BRIEF.{json,md}`, syncs Todoist `1:1` (kept invisible in public Crew Wiki UI via `todoist-sync-index.json`), and rebuilds `:8791` `base-knowledge.json`.
   - **Post-Gate Archive Into `to-triage/_done/` Only (After 100% Verified Readback):** Once every action item in a session minutes file, field note, pin, or completed-task check has verified routing links & readback, move the record via `os.rename` into **`to-triage/_done/`** (`1XQN1VVJVUryx40nLPK0R670hHTmD1bXs`), leaving open owner deliberations in **`to-triage/_deferred/`** (`1hprlZ5SfLt_WrUzo9A1nJrRnu3a2QOLV`) and keeping `sessions/` untouched as a frozen historical archive.

---

## 7. Plan Architecture, Room Documents, Printing & Publishing Pipeline (`v4`, updated `2026-12-09`)

To eliminate drift between `STATUS-NOW.md`, room specs, plans, and printable sheets while keeping every artifact intuitive for human builders on site, Unit 4 pairs a single room source of truth with **three distinct plan types per room** (see §7.1 and the `plan-producer` skill for the authoritative rules):

1. **Layer 1 — Governing Spec Per Room + Plan Data Resolved Per `plan_id` (`<room>/SPEC.md` + the plan's seed JSON from §3.1, e.g. `kitchen-floor-plan` -> `kitchen/kitchen-cabinet-schedule.json`; on SMB/`:8444`, mirrored to `content/data/`):**
   - Single source of truth per room so wall dimensions, openings, datums, and holds never drift across trades inside that room — while rooms remain independent of each other (working in the Bathroom never requires opening Kitchen files).
   - Carries `status_sync` (`STATUS-NOW.md` installed state + `pending_triage_notes[]`), `active_holds` (Step 1 red hold banners + SVG no-cut zones), `measured_dimensions` (`1:1` geometry + `measure_boundary` + provenance), `planned_routes` & `schedules` (orthogonal wire/pipe/duct paths with explicit wire gauge & jacket color per run + zero-price SKU BOM + cut maps), and `cold_start_playbook` (`EN | ES | RU` wall-by-wall 5-slot crew cards, with **zero hardcoded crew names or shift dates**).
2. **Layer 2 — Focused Per-Trade Interactive Guided Plans (`plans/<slug>/index.html` = Hands-On Site Deployment):** *Superseded 2026-12-09 (see §7.1): Guided Plans and Interactive Plans are now separate plan types with distinct roles and sources, rather than one combined "Interactive Guided Plan" layer; older `plans/<slug>/index.html` modules remain in place until migrated.*
   - `#home` opens with a **"Walk-In — Where to Start"** `1 -> 2 -> 3` card; each guide covers **one room and one focused trade/job** (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`; `kitchen-west-ks4`, `kitchen-electrical`, `kitchen-floor-plan`; `murphy-door`; `attic-hatch`; `hvac-layout`; `dining-subpanel` strictly for landing breakers at the subpanel — **zero multi-trade Master Plans**).
   - **1 Step = 1 Wall or 1 Immediate Section:** Renders **ONE straight-on `1:1` (`scaleX === scaleY`) SVG of ONLY that wall/section** + **100% of immediate info inline while doing it** (`0"` tape corner, `+t` subfloor marks, `1/2"` vs `1"` mud ring, exact wire size & color e.g. `YELLOW 12/2 (20A)` vs `WHITE 14/2 (15A)` + cut length + both ends + Sharpie tag, mistake guard, photo check) -> `Done — Next Step →`.
3. **Layer 3 — Issued Builder Sheets & Printable Teaching Units (`?print=1&snapshot=1&lang=en|es` -> `_EN.pdf` / `_ES.pdf`) & `<200ms` `?live_refresh=1`:** *Superseded 2026-12-09 (see §7.1): "Printable Teaching Units" terminology is retired in favor of **Builder Plan**, **Guided Plan**, and **Interactive Plan**; new plans render static HTML/SVG editions directly and build Chrome PDFs and per-part packets rather than routing solely through `tools/generate_static_plan_pdfs.py`. The `generate_static_plan_pdfs.py` P4 S2/S3 route below remains active for legacy interactive plans not yet migrated.*
   - Generates clean single-trade reference PDFs from the same room spec and wall-by-wall logic (`1` clean wall/section per page with readable callouts, cut maps, and that trade's materials check — never a lumped multi-trade dump).
   - `GET :8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`) swaps `planData` in memory and re-renders all SVGs, dimensions, routes, and Step-1 holds in `<200ms` while preserving `#step=`, `u4_lang`, `u4_theme`, subfloor toggle, and zoom/pan state. It does not regenerate already-issued PDFs or a deployed static export; those are regenerated and published separately and verified as such.
   - **Issued PDF route (P4 S2, `jg-gcl.61.4`):** `tools/generate_static_plan_pdfs.py` *(Superseded 2026-12-09 for static-HTML-first plans — see §7.1; retained for legacy interactive plans)* is the producer for legacy issued EN/ES plan pairs.
     - It renders offline from a declared input: the repo `content/data/` files at the recorded commit, or an explicit `--snapshot` file (`unit4-plan-input-snapshot/1`). Backend calls get an honest offline reply, never a mock success.
     - **What counts as complete:** a fetched file is not enough. Components record the input they actually applied, after their own identity check (`window.U4AcceptedInput`: file, revision and component). A pair is `complete` only when the printed component (the guide in `#u4hBody`, `printed-guide`) applied every input it read at that file's revision, and the input has Spanish text wherever it has English. Dining-subpanel and attic-hatch can issue; both kitchens, hvac and murphy stay preview only until their guides are bound (S3). Otherwise it is `incomplete`, and can only be previewed.
     - **Printed fact bindings (P4 S3, attic-hatch first):** a guide that states plan facts declares them in a small view adapter (`FACT_DECL` in the guide; `fact_bindings` in the producer's plan spec), each with its JSON path in the accepted input. The guide applies one input revision to all of them at once, or keeps the previous values and says "Not refreshed". For such a plan, the producer reads what the printed view actually shows (`data-u4-fact` text slots, `data-u4-hold` holds, `data-u4-geom` drawing elements, and the final sheet text) and compares it with the input bytes it served: every declared fact needs at least one printed slot equal to the input, unresolved (`null`) inputs must print as unresolved, drawing ratios must match the input ratios (scale-free, so a proportional drawing makes no actual-size claim), and a changed value may not leave its built-in pair printed anywhere on the sheet. The guide's own acceptance record is not enough on its own. Printed conclusions that depend on facts (attic: kit reconciliation, joist bay gate, furnace pass and margins) carry `data-u4-derived` states that the producer recomputes from the input. A page that refuses a loaded refresh payload calls `U4PlanNav.rejectPlanData(reason)`, so the shared revision stays on the last accepted one.
     - Each pair gets `<base_name>.manifest.json` (`unit4-plan-pdf-pair/1`). It records:
       - the input bytes read and the inputs accepted;
       - `render_generation` (hashes of the plan's renderer files, the shared plan scripts and this producer);
       - the scope and the EN and ES editions;
       - the output hashes;
       - the S1 item counts (labelled as selected-content preservation only);
       - `status`.
     - **Reusing an issued pair** needs matching input hashes, matching `render_generation`, the same plan, scope and edition, and matching output hashes. A repo commit or revision label alone is not enough.
     - Every sheet prints its data revision and says it is an offline print.
     - `--out-dir` stages a preview and touches no issued file. It refuses a folder inside `documents/` or `wiki-pdfs/`.
     - **Issuing:** without `--out-dir`, `documents/` and `wiki-pdfs/` are written only when every requested pair is complete. The whole set is written in sequence, each file read back, with the issued manifests last. On any failure, every changed file is restored and the run reports not issued (exit 4). These are sequential writes, not atomic ones. The wiki copies are published by PR.
     - Project copies are written only by `unit4_pipeline.py`'s validated publication step, from a staged pair whose manifest says `complete` for both languages. Missing HTML or a missing Spanish edition is an unresolved result, never a title-only page or English relabelled Spanish. (`--sync-smb` and `plans/generate_official_pdfs.py` are retired.)

### 7.1 Three Plan Types Per Room & Kitchen Electrical Build Pipeline (`2026-12-09`)

Every room plan set follows **three distinct plan types** from one shared set of facts (authoritative authoring, readability, and review rules live in the `plan-producer` skill, `~/Agent-Skills/skills/plan-producer/SKILL.md`, and its Unit 4 overlay `unit4-plan-producer`):

1. **Builder Plan** — the complete trade reference: measured elevations, wiring/framing details, panel and device schedules, box-fill tables, materials takeoff, tolerances, holds, code citations, and rationale.
2. **Guided Plan** — field steps plus on-site field decisions and how to make them (decision range, code/manufacturer limits in plain words, planned starting point, and who settles each choice), grouped one job/part at a time without Builder schedule or code-citation overload.
3. **Interactive Plan** — bite-size and mobile first, built from the Guided Plan: one task per screen, live field-decision controls, per-segment Equipment & Supplies, and fuller Guided notes one tap away.

**Built reference pipeline (`plans/kitchen-electrical/`):**
- **Authoring sources:**
  - `plans/kitchen-electrical/goes.js` (with `go-lights.js`) — Builder Plan part sheets (`Part 0`–`Part 8`);
  - `plans/kitchen-electrical/builder.js`, `details.js`, `artwork.js` — shared programmatic SVG elevations, wall/panel/box details, and artwork primitives;
  - `plans/kitchen-electrical/guided.js` (with `guided.css` and `guided-words-es.js`) — Guided Plan crew task cards (`diy-en.html`, `diy-es.html`; `builder-es.html` is hand-maintained Spanish and not overwritten by `render-editions.cjs`).
- **Build & sync sequence (in order):**
  1. `node plans/kitchen-electrical/render-editions.cjs` — renders `builder-en.html`, `diy-en.html`, `diy-es.html`, and refreshes the embedded offline snapshot (`<script id="ke-issued">`) in `plans/kitchen-electrical/index.html`. (`node plans/kitchen-electrical/render-interactive.cjs` copies Guided Plan words into `<script id="ke-guided">` in `index.html`.)
  2. `python3 tools/build_kitchen_electrical_pdfs.py` — prints the four full-edition PDFs (`builder-en.pdf`, `builder-es.pdf`, `diy-en.pdf`, `diy-es.pdf`) via plain headless Chrome (`--print-to-pdf`, Letter, CSS page size, backgrounds on, headers/footers off).
  3. `python3 tools/build_plan_packets.py plans/kitchen-electrical/packets/packets.json` — splits the full-set HTML editions byte-for-byte into `<=10`-page per-part packets (`k-0`..`k-8-{en,es}.{html,pdf}` for Builder; `g-0`..`g-8-{en,es}.{html,pdf}` for Guided) plus `index-{en,es}.{html,pdf}`, prints each packet PDF with Chrome, and verifies sheet tally, page cap, byte-for-byte sheet parity, and word-for-word PDF text match.
  4. Refresh the `wiki-pdfs/` menu copies (e.g., `wiki-pdfs/2026-12-08_U4_Kitchen-Electrical_Guided-Plan_R14_{EN,ES}.pdf`, `wiki-pdfs/2026-12-08_U4_Kitchen-Electrical_R14_Part-1-Dining-Subpanel_{EN,ES}.pdf`, and Builder menu PDFs) from the newly built PDFs so room menu links and downloads match.
  5. `python3 tools/build.py` — compiles root `index.html` deterministically from `src/template.html` and `content/**`. **Never hand-edit root `index.html`.**

### 7.2 Room Pages: Collapsible Plan Groups and Document Rows (Updated `2026-12-11`; current-branch implementation, publication pending)

- **Room overview order and grouped collapsible sections (`src/template.html` `docsBlock()`, built by `tools/build.py`):** Every room overview with current documents places `#sec-docs` after room navigation/area links and before the lead image, key facts, checklist, and galleries (`"plansFirst": true`). The block, titled **Plans & Docs** / `Planos y docs` / `Планы и документы`, groups `content/pages/<room>/documents.json` entries in native `<details>` sections in this order: **Interactive Plans → Guided Plans → Builder Plans → Reference**. Each group starts open and presents a distinct header surface with a larger icon and heading, item count, short subtitle, and chevron; users may fold a group, but core task content, key facts, active holds, and required checks are not collapsed by default. Group folds retain their per-room session state using `u4_docgrp:<room>:<group>` in `sessionStorage`.
- **Sorted rows:** Entries with ISO `date` sort newest first within each group, preserving deterministic source order for ties. Rows use a smaller medium-weight title, thin dividers, muted date and page-count metadata, applicable review or English-only indicators, and a trailing arrow affordance. The plan type is available to assistive technology but is not repeated visibly on each row. Avoid repeated plan-type badges, date pills, or card tiles.
- **Localized menu labels, family metadata, and notes:** In room `documents.json` records, optional `menuTitleEn`, `menuTitleEs`, and `menuTitleRu` fields provide concise localized catalog titles while the localized menu title may also serve as the visible PDF-viewer heading. Keep canonical full `title` available in document context, accessible naming, and search. Family metadata is repeated on each related `documents.json` record: `familyId`, `familyRole` (`full` or `part`), `familyTitleEn`/`familyTitleEs`/`familyTitleRu`, and integer `partNumber` on parts only. Related full and part records also carry localized `menuTitleEn`/`menuTitleEs`/`menuTitleRu`: short family title for the full plan; task names without numeric prefixes for parts. The renderer nests the family in a default-open disclosure within the existing plan-type group, with one prominent Full plan row and indented children sorted by `partNumber`, including Part 0 where supplied. Kitchen Electrical family IDs are `kitchen-electrical-guided` and `kitchen-electrical-builder`; the same records may be listed under Electrical, Kitchen, and Living & Dining. Revision identifiers remain in filenames or full document context, not short visible headings. Catalog icons are 18–20 px, headings fit one line where space permits, and row targets are at least 44 px. Optional `menuNoteEn`, `menuNoteEs`, and `menuNoteRu` fields provide a brief important restriction or context note. When absent, the menu falls back to the existing title and has no note. These fields affect catalog and viewer presentation only; they do not rename or alter the underlying document.
- **Home weekly links:** `goalsBlock()` renders the curated links from `content/pages/home/<en|es|ru>.md`. Home shows the plans relevant to this week and next. The former `SIDEBAR_PLANS` directory is removed from Home. The optional `menuTitle*` and `menuNote*` fields apply to room `documents.json` catalogs.
- **Outdated plans off lists, files kept:** Retired/superseded plans are removed from active `documents.json` lists while underlying files remain untouched. Existing packet menu suppression remains governed by `content/packets.json` (`inMenu: false` for packets represented by the room catalog).
- **Readable page and PDF composition:** Crew views use short task headings, clear next actions and locations, visible drawings/current values/checks/active holds, and one deliberate place for supporting detail. Remove repeated information and backend noise. Use a single-column hierarchy first; do not treat a desktop sheet squeezed into a phone viewport as the primary interaction. Keep facts, holds, code/manufacturer limits, and required OEM/model guidance complete across the applicable plan/reference set, not duplicated on every screen. Build and check a representative phone composition before mass generation; preserve desktop and print readability. Room key-fact cards use one column on phones (16px normal body text at 1.55 line height; 13px labels) and two columns at widths >=700px; phone subsection controls remain at least 44px high with 14px text.
- **PDF viewer workspace:** Use the available workspace rather than a narrow prose column, one scroll region, and stable native PDF page geometry. Provide fit-width, fit-page, and custom zoom, focal delta-based wheel/pinch zoom, previous/page-number/next navigation, accessible icon-only Print and short-text Pin actions, and lazy high-quality rerendering of visible pages after zoom changes. This is a frontend composition contract; it adds no backend endpoint or daemon behavior.
- **Runtime boundary:** This is a static presentation change. It adds no endpoint, request or response schema, storage migration, or daemon behavior. Room and plan URLs, language/theme preferences, and section-fold persistence remain intact.

### 7.3 Plan Navigation, Printing, Language Routing & Replaced-Plan Notices (Updated `2026-12-11`)

- **Shared plan header, Pin, and print:** The shared plan header uses a single icon-only Print control and a short-text Pin action and retains language-following PDF routing: `en` opens EN, `es` opens ES, and `ru` falls back to EN. The required behavior is current-part printing in the displayed language with a whole-plan link; browser print must render the active part. This revision retains each plan's existing PDF mapping; Kitchen Electrical uses its current-part `g-N` packet mapping, while other plans keep their own mappings and are not newly certified for current-part PDF compliance. The expandable current-part chooser retains the plans' existing selection callbacks and progress, with Previous/Next navigation. These controls are static UI behavior and do not change service contracts.
- **Replaced plan pages:** `plans/dining-subpanel/index.html` and `plans/whole-unit-electrical/index.html` display a top red `#r14-replaced-notice` (`role="alert"`) in EN/ES/RU pointing to Kitchen Electrical R14 Part 1 (`g-1-{en,es}.pdf` Guided / `k-1-{en,es}.pdf` Builder), hide the retired Dec 7 hold bar, and route header Print PDF (`STATIC_PDF_MAP`) to `plans/kitchen-electrical/packets/g-1-{en,es}.pdf` (PR #39). Removal of the legacy inline R9 `"⬇ Panel Schedule PDF"` button inside `plans/dining-subpanel/whole-unit-elec-guide.js` and `plans/whole-unit-electrical/whole-unit-elec-guide.js` (still present on `origin/main` `c7bb210`) is staged on open PR #42 (`root/whole-unit-electrical-r13`).


### 7.4 Publishing Pipeline & Known Non-Blocking Test Failures on `main` (Updated `2026-12-14`, `unit4-6uy`, `[RUL-20261214-03]`)

1. **Branch & hook setup:** Create a branch from `origin/main` and enable the repository hook (`git config core.hooksPath .githooks`). Run `python3 tools/fast_preflight.py` (`<12s`) before pushing.
2. **Pre-push gate (`.githooks/pre-push` -> `tools/pre_push_gate.py`, 3-tier fail-closed impact scaling + exact-tree pass receipt; `--no-verify` forbidden):**
   - **Changed-file impact classification (`collect_changed_files_against_base()` + `classify_push_impact()`):** Inspects the union of `origin/main...HEAD`, unstaged/staged diffs against `HEAD`, and untracked non-ignored files, scaling gate runtime by impact while failing closed to **Tier 3** on any unknown path, core/shared code (`src/`, `plans/vendor/`, `tools/`, `.githooks/`, `tests/`, `content/packets.json`, `wiki-images/**`), unresolved `origin/main`, empty diff, or explicit `--full-gates` / `UNIT4_PRE_PUSH_FULL=1`:
     - **Tier 1 (`<5s` Copy / Markdown / Docs / Metadata Fast Path):** Triggered when every changed file is page copy/metadata (`content/pages/<slug>/{en,es,ru}.md` or `checklist/key-facts/visuals/documents/page.json`), rebuilt `index.html`, `CHANGELOG.md`, `README.md`, `docs/**`, `04 Reviews/**`, `documents/manuals/*.{md,json}`, `content/data/unit4-oem-manuals-index.json`, or `content/data/search-index.json`. Runs Gate 0 (`tools/fast_preflight.py`), Gate 1 (`build.py --check`), Gate 3 (`validate-seeds`), Gate 5 (Zero-Price Public Airlock), Gate 7 (`test_unit4_feature_health.py`, `test_fast_preflight.py`), and fast Gate 8 non-browser DOM checks (`test_usability_editorial.py`, `test_editorial_dom.py`); skips JS syntax, interactive plan completeness loop, printable playbooks, and 13-page Playwright `usability_gate.py`.
     - **Tier 2 (`~15s` Scoped Plan / Room Seed Path):** Triggered when changes combine Tier 1 paths with scoped `plans/<slug>/**` (matching `usability_gate.py --only-pages` plan slugs) and/or mapped `content/data/<seed>.json` files. Runs Gates 0, 1, conditional 2 (JS syntax when `.js` changed), 3, scoped 4 (affected `EDITABLE_PLAN_PAIRS`), 5, 7, 8, and Gate 9 scoped via `tools/usability_gate.py --only-pages <sorted-affected-pages>`.
     - **Tier 3 (Full 9-Gate + 13-Page Playwright Suite):** Runs all 9 gates unconditionally:
       - Gate 0: Fast changed-page editorial preflight (`tools/fast_preflight.py --editorial-only`).
       - Gate 1: Deterministic `index.html` build parity (`tools/build.py --check`).
       - Gate 2: JavaScript syntax check (`node --check` on all non-`.min.js` files in `plans/**/*.js`).
       - Gate 3: Canonical SMB room seed validation (`work-control/unit4_pipeline.py validate-seeds`).
       - Gate 4: Interactive plan completeness gate (`check_interactive_plan_completeness.py` across all `EDITABLE_PLAN_PAIRS`).
       - Gate 5: Zero-price public airlock gate (`content/data/*.json` + SMB `UNIT4-PHYSICAL-INVENTORY-LEDGER.json`).
       - Gate 6: Printable playbook 1-wall-per-page & owner-lock gate (`check_printable_playbooks()`).
       - Gate 7: Offline + SMB feature health & zero-leak contracts (`tests/test_unit4_feature_health.py`, `tests/test_fast_preflight.py`).
       - Gate 8: Editorial heuristics, repair DOM & interactive plan readability suite (`test_usability_editorial.py`, `test_editorial_dom.py`, `test_interactive_plan_readability.py`, `test_wiki_repair_dom.py`).
       - Gate 9: Full 13-gate browser usability, dark contrast, SVG collision & golden visual baselines suite (`tools/usability_gate.py`).
   - **Exact-tree pass receipt (`.git/unit4-pre-push-pass-receipt.json`, TTL `900s`):** Keyed on `compute_exact_tree_digest()` (1-byte sensitive across `HEAD^{tree}`, index stage, and all tracked/untracked worktree bytes) and tagged with `"tier": 1 | 2 | 3` so an immediate `git push` after a local gate run skips duplicate work while a lower-tier receipt never satisfies a higher-tier requirement (`--no-receipt` / `UNIT4_PRE_PUSH_FORCE=1` bypasses cached receipts).
3. **Pull Request & Merge:** Open a PR (`gh pr create`), pass required review (and Tisa's explicit publish go for plans), and merge to `main`.
4. **GitHub Pages Deploy:** Merging to `main` triggers `.github/workflows/build-wiki.yml` (when `content/**`, `src/**`, or `tools/build.py` change) and GitHub's `pages-build-deployment` workflow to publish `https://tisa-a11y.github.io/unit4-wiki-pages/`.
5. **Post-Deploy Live Byte-Compare:** Download the published files from `https://tisa-a11y.github.io/unit4-wiki-pages/` and byte-compare them against the merge commit on `origin/main` to verify live parity (while `:8791`'s `90s` `origin/main` watcher or `POST /api/unit4/knowledge/refresh` refreshes server knowledge).
6. **Pre-existing test failures on `main` (not release blockers):**
   - `tests/test_unit4_browser_e2e.py` — `4` pre-existing failures on `main`.
   - `tests/test_plan_pages_ai_and_drag_ask.py` — `1` pre-existing failure on `main`.
   - `tests/test_plan_packets.py` — fails on the stale `e-1` packet (`documents/electrical/packets/e-1-en.html`).

---

## 8. Hierarchical Trade Specialist Suites (`v2.0.0`), Two-Ring Context Isolation & Multi-Surface Delivery (`2026-11-30`)

To give generalist builders master-tradesperson precision onsite while keeping every specialist 100% reusable for future renovations and the planned **Handy John** platform (`~/Tisa AI/Handy John`), Unit 4 enforces a machine-validated **Two-Ring Specialist Architecture** (`work-control/specialist_suite.py` + `work-control/test_specialist_suites.py`):

```mermaid
flowchart LR
  subgraph Ring1["Ring 1 — Reusable General-Trade Specialist Core (.agents/suites/ + general skills)"]
    CAT["8 Suite Catalogs (*.suite.json)<br/>22 Subspecializations | 69 Reusable Agents"]
    RES["22 TradeResearchContext v2.0.0 Packs<br/>2025 CA/SF Codes, Physics Traps, Tool Kits, Procedures & ES-MX Terms"]
    PB["22 Unique Dedicated Craft Playbooks<br/>Zero Shared Placeholders (references/*.md)"]
    CALC["18 Python 3.9/3.14 Stdlib --json Calculators<br/>Box Fill, Load/V-Drop, Slope, Gas BTU, MUA, Joist, Closure, Egress, Pan, STC, Floor, Takeoff"]
  end

  subgraph Ring2["Ring 2 — Removable Unit 4 ProjectPack Overlay (work-control/project-context/)"]
    OV["unit4-context-overlay.json<br/>Maps 22 Subspecs -> Room Truth & Holds"]
    U4SK["27 Preserved unit4-* Skills & 2 unit4-* Agents<br/>Pointed to via project_skill_ids[]"]
    OEM["unit4-appliances.json + manuals/UNIT4-OEM-MANUALS-INDEX.json<br/>49 Verified %PDF- OEM Manuals & 26 Models"]
    SEEDS["Room SPEC.md + <room>-plan-data.json (:8444)"]
  end

  subgraph Surfaces["3 Synchronized Delivery Surfaces"]
    LOCAL["Local CLI & IDE (Antigravity / Codex / Claude Code)<br/>specialist_suite.py brief|calc + resolve_skills.py --hydrate-json"]
    R6["Unified ChatGPT / Claude Plugin R6<br/>work-control/2026-11-30_U4_PM-and-Specialist-Suite_Plugin_R6.zip"]
    GEM["Consumer Gemini Unit 4 Specialization Notebook (8357fb12-0da7-4b24-ad21-eda98239c0cc)<br/>notebook-sources-v2/ (8 Master Handbooks) + :8791/api/unit4/specialist-support & /manuals"]
  end

  CAT --> RES & PB & CALC
  OV --> U4SK & OEM & SEEDS
  Ring1 --> LOCAL & R6 & GEM
  Ring2 --> LOCAL & R6 & GEM
```

### 8.1 Architectural Invariants & CLI Verification Gates
1. **Zero Unit 4 Hardcoding in Ring 1 (`FORBIDDEN_REUSABLE_PATTERNS`):** All `8` `.suite.json` catalogs, `22` `.research.json` (`v2.0.0`) packs, `22` craft playbooks, `18` stdlib `--json` calculators, general `trade-*` `SKILL.md` files, and `69` reusable `.agents/agents/*.md` profiles (`207` scanned files total) contain **zero** `"Unit 4"`/`"unit4"` strings, street addresses, crew names, project SKUs, panel codes, hold IDs, or currency symbols.
2. **Non-Destructive `unit4-*` Skill Binding (`Ring 2`):** All `27` `unit4-*` skills and `2` `unit4-*` agents remain intact in `.agents/skills/unit4-*/` and `.agents/agents/unit4-*.md` and bind dynamically via `work-control/project-context/unit4-context-overlay.json`. Running `python3 work-control/specialist_suite.py brief <target> --no-overlay` proves 100% clean standalone operation (`overlay_removal_simulation_pass: true`).
3. **100% Dedicated Playbook & Deterministic Calculator Coverage (`22/22` Subspecializations):**
   - `appliances-and-roughin-gates`: `appliance_clearance_crosscheck.py`, `closein_gate_and_scale_datum_calc.py`
   - `carpentry`: `joist_notch_bore_and_catwalk_check.py`, `stick_yield_and_bay_solver.py`, `murphy_swing_and_louver_check.py`, `cabinet_run_closure_and_filler_calc.py`, `rough_opening_and_egress_calc.py`
   - `electrical`: `cec_box_fill_and_clearance_check.py`, `dwelling_load_and_voltage_drop_calc.py`, `alarm_interconnect_and_poe_budget_calc.py`
   - `plumbing-and-piping`: `plumbing_roughin_and_slope_check.py`, `gas_pipe_btu_sizing_calc.py`
   - `mechanical-hvac`: `vent_pitch_and_clearance_check.py`, `exhaust_duct_and_makeup_air_calc.py`
   - `wet-areas-and-tile`: `shower_pan_preslope_and_flood_calc.py`, `tile_layout_and_sliver_check.py`
   - `walls-floors-and-finishes`: `board_shim_and_stc_assembly_calc.py`, `subfloor_flatness_and_coating_spread_calc.py`
   - `code-design-and-pm-governance`: `closein_gate_and_scale_datum_calc.py`, `inventory_and_takeoff_calc.py`
4. **Canonical Build & Validation Commands:**
   - Validate isolation & schemas: `python3 work-control/specialist_suite.py validate` (`status: "PASS"`, `207` files, `0` errors) & `python3 work-control/test_specialist_suites.py` (`4/4` tests `OK`).
   - Unit 4 specialist plugin: built from master-library (`tools/unit4-specialist-plugin/build_v634.py` plus its `overlay/`) by the package owner (6d), and installed through the reviewed installer. The current release line is 6.3.x, with 6.3.7 pending. The former `work-control/build_chatgpt_specialist_plugin.py` was retired on 2026-12-04 (reversible archive `~/.local/share/retired/20261204-unit4-ugk-r6-plugin-builder`); do not recreate it.
   - Rebuild Consumer Gemini Notebook Handbooks (`8` handbooks): `python3 work-control/build_gemini_notebook_corpus.py`.
   - **Isolated Test Virtualenv Dependencies (`work-control/requirements-dev.txt`, `2026-11-30` Codex PM Note):** Crew Wiki pixel screenshot-comparison gates (`tools/usability_gate.py` `gate_12_visual_baselines_report`) and browser E2E (`tests/test_unit4_browser_e2e.py`) require `Pillow>=13.0.0` and `playwright>=1.49.0` installed inside an **isolated `.venv`** (`python3 -m venv .venv && .venv/bin/pip install -r work-control/requirements-dev.txt` — never system-wide). All `:8791`/`:8444` runtime servers and all `18` ChatGPT/Codex Plugin `R6` (`/mnt/data`) calculators remain `100%` zero-dependency Python stdlib.

### 8.2 Active Unit 4 `ProjectPack #1` Overlay Locks (`2026-11-30 04:51 PT`, Isolated in `work-control/project-context/`)
- **Live Consumer Gemini Specialization Notebook (Unshared, Separate from *Tisa Homework Notebook*):** `https://gemini.google.com/notebook/8357fb12-0da7-4b24-ad21-eda98239c0cc` (`8` `notebook-sources-v2/` Master Handbooks + `49` verified `%PDF-` OEM manuals across `26` `unit4-appliances.json` models).
- **Live Mac mini `:8791` / `:8443` Streamable HTTP MCP & Specialist Endpoints (`com.tisa.unit4-wiki-intake` + `work-control/unit4_mcp_server.py`):** `POST https://mac-mini.tailcf4007.ts.net:8443/api/unit4/mcp` (dedicated `:8443` Tailscale Funnel TLS origin avoiding `:443` `:8787` OAuth `invalid_target`, exposing 6 deterministic `outputSchema`-typed MCP tools: `unit4_call_project_manager`, `unit4_hydrate_context`, `unit4_run_calculator`, `unit4_get_room_plan_and_manuals`, `unit4_list_specialists_and_calculators`, `unit4_submit_triage_intake`; `10/10` `test_unit4_mcp_server.py` + `71/71` `test_chatgpt_plugin_e2e.py` `OK` across Python 3.9 & 3.14), plus `POST /api/unit4/specialist-support`, `GET /api/unit4/manuals`, and all `22` `25–28 KB` (`602 KB` total) `TradeResearchContext v2.0.0` Master Packs (`285` Ring-1 files validated `0` leaks).
- **Bathroom `BSW` (`04:46 PT` Tisa Lock):** **ZERO dimmers** — `Sw1` non-dimming Title 24 vacancy ON/OFF (`Lutron MS-VPS2H`) for `BLT`; `Sw2` plain ON/OFF for `2x B20` in `4 x 1-1/2` octagon boxes.
- **`Dining Subpanel` (`[RUL-20261207-09, -18, -19, -37, -38]`, updated `2026-12-17` `[RUL-20261217-84, -85]` Tisa Locks):** **`12` active circuits (`#1–#12`: `1–8` kitchen & unit lights, `9` Living+Bedroom, `10` Dining+Hallway `H1`, `11` Bathroom, `12` Laundry; attic furnace, attic outlet, and attic light removed) + `8` open spares (`#13–#20`)** in the `20`-space Eaton `Dining Subpanel`: two dedicated `20A` kitchen countertop small-appliance circuits (`#1` & `#2`), zero smoke-alarm or low-voltage breakers in the subpanel (smoke/CO alarms stay on existing house alarm wiring), two shared room-outlet circuits (`#9` & `#10`) daisy-chained from the attic spine across Living Room (`3`), Bedroom (`3`), Dining Room (`3`), and Hallway `H1` (`1`), Bathroom devices only on `#11`, and Laundry `18"` AFF WashTower on `#12` (`electrical/SPEC.md` is the governing schedule).
- **Kitchen East `13"–27.5"` N Protection Zone (`04:51 PT` Tisa Lock):** Full **`53"–121.5"` AFF** no-screw / `1/16"` steel-plate zone behind upper cabinet `E-U2`.
- **Attic `1×2` Wooden Cable Guard Strips (`2026-11-30 16:38 PT` Tisa Lock · `2025 CEC 334.23 -> 320.23(A)`):** Ordinary `1×2 × 8 ft` wood furring lumber (`8` strips gross staging, `0` roof screws) screwed into ceiling joists along both sides of exposed attic NM-B runs within `72"` of hatches & across joist tops, standing **at least as high as the cables** (`3/4"` flat single; `1-1/2"` on-edge crossings; physical barrier while NM-B jacket insulates), enforced by `cec_box_fill_and_clearance_check.py attic-guard`.

### 8.3 Gated On-Demand Specialist Packs (`2026-12-09`, `master-library` PR #179 — Pending Merge)

Implemented in `tisa-a11y/master-library` branch `feat/usage-routing-and-reviews` (PR #179, **pending merge** as of `2026-12-09`; working checkout `/Users/tisavo/Code/ml-ag-usage`, `tools/specialist_pack.py` and `tools/specialist_pack_hook.py`):

- **Trade-work gating (`is_trade_work()` / `infer_suites()`):** Claude Code hooks (`--pre-agent` on `PreToolUse`, `--subagent-start` on `SubagentStart`, `--prompt` on `UserPromptSubmit`) infer and attach specialist packs **only** for catalog trade-specialist `subagent_type`s, real trade authoring, or Build trade reviews — never for git/worktree plumbing, CSS/UI chrome, test/gate runs, records/docs updates, or usability/Reader reviews.
- **On-demand section index:** `tools/specialist_pack.py` generates a `## Section index` (heading -> exact line range) at the top of every assembled pack (`~/.local/share/specialist-packs/<suites>-<pack_id>.md`) and instructs agents via `brief_block()` to read the section index first and load only the sections required for their task (via offset/limit reads) rather than reading the entire pack, while preserving the `LOADED <pack_id>` + used-facts receipt contract.
- **Explicit brief markers:**
  - `SPECIALIST-PACK: none (<reason>)` — opt out of pack injection with an explicit reason (`OPT_OUT_RE`, checked in `is_trade_work()` and `pre_agent()`).
  - `SPECIALIST-PACK: trade` — explicitly force pack inference/injection even when UI/test/git/records terms also appear (`FORCE_TRADE_RE` in `tools/specialist_pack.py` and `tools/specialist_pack_hook.py`; present in `/Users/tisavo/Code/ml-ag-usage` working tree on `feat/usage-routing-and-reviews`, pending commit/merge to PR #179).

---

## 9. Agent Execution & Model Routing (`2026-12-09`)

- **Standalone clones under active worktree hold:** While `~/.config/tisa-agents/holds/worktree.hold` is active, the pre-tool guard blocks Antigravity in linked git worktrees. Run Antigravity CLI (`agy -p`) inside standalone clones (`git clone`), and never edit the hold file.
- **Close stdin for background CLI runs:** Always close stdin (`< /dev/null`) when launching `agy -p` in the background so the process does not block waiting on input.
- **Model routing (pointer):** Route mechanical / non-judgment work (HTML/SVG/CSS/JS coding, tests, gate fixes, git plumbing, data sync, doc/records updates) to **Gemini 4 Neon**; reserve **Gemini 4 Carbon (High)** or **Claude Opus 5.5** strictly for judgment (architecture, design/plan decisions, trade reviews, coordination); never use Flash or retired Argon. See the `select-agent-model` skill (`~/Agent-Skills/skills/select-agent-model/SKILL.md` and `references/model-registry.md`) for the complete routing rules, `agy -p` dispatch gotchas, and agent hygiene rules.
