# Unit 4 Backend Architecture, Networking & Operational Runbook (Canonical)

- **Backend, Ingress & Storage Owner:** `@ag-unit-4-backend` (`antigravity:conv:e32a9ccf`)
- **Frontend & Style Counterpart:** `work-control/UNIT4-FRONTEND-STYLE-GUIDE.md` (`@ag-unit-4-wiki-frontend`, `antigravity:conv:0ed9bd5d`)
- **Authority & Mandate:** Tisa Vo (`2026-11-20 PT`):
  - *"make sure the backend work is documented as well as any frontend design or style guides. the documentation has to exist in all the places needed including gdrive and not just github"*
- **Locations:** this document's source is the repo file `docs/BACKEND-ARCHITECTURE.md`. Edit it there; after merge it is safe-written byte-identical to the project copy below. Software and agent task state lives in Beads, not here. Backend script paths named below remain the services' own canonical code locations.
  1. **SMB / Google Drive project copy (derived):** `/Volumes/tisavo/Agent Shared - Mini Hosted/1231 11th Avenue Unit 4/work-control/UNIT4-BACKEND-ARCHITECTURE-AND-RUNBOOK.md` (and native Google Doc mirror in Drive `work-control` folder `1RKGCkcRPvIJG55AUF2vUQ084pHRsk4MV`).
  2. **Service-Specific Companion Runbooks:**
     - `work-control/unit4-gemini-live-mini-r5/README.md` (Voice Agent R8, Knowledge Base, Field Notes, Photo/Camera Upload, and Product Lookup on `:8791`).
     - `work-control/unit4-plan-edits-r1/README.md` (Tailscale-Only Interactive Plan Edits & End-of-Day Review on `:8444` -> `127.0.0.1:8792`).
  3. **Indexed Knowledge Base:** Automatically compiled into `work-control/unit4-backend-knowledge-latest.json` (and `/Users/tisavo/.local/share/unit4-intake/base-knowledge.json` on Mac mini) by `work-control/unit4-gemini-live-mini-r5/build_r8_knowledge.py`.
- **Privacy & Security Contract:** Strictly zero currency symbols or pricing amounts, zero raw API keys or tokens, zero private owner or tenant identifiers, and zero unverified external URLs.

---

## 1. End-to-End System Architecture & Two-Tier Ingress Split

The 1231 11th Avenue Unit 4 renovation platform separates public static crew delivery (GitHub Pages CDN) from two isolated Python HTTP services hosted on the always-on Mac mini (`mac-mini.tailcf4007.ts.net`):

1. **Tier 1 — Public Tailscale Funnel Ingress (`:443 /api/unit4/*` -> `127.0.0.1:8791`):**
   - Managed by LaunchAgent `com.tisa.unit4-wiki-intake` (`work-control/unit4-gemini-live-mini-r5/mini_unit4_live_server.py`).
   - Serves field-note and voice-memo intake (`to-triage/`), multi-photo and live camera uploads, Gemini Live 3.8 bidirectional voice sessions (R9 — 18 tools across 16 allowlisted rooms, dual 2-bucket galleries, and /api/unit4/dictate), scrubbed knowledge search (`GET /api/unit4/knowledge`), and zero-metal tile/material product lookups (`POST /api/unit4/product-lookup`).
2. **Tier 2 — Tailnet-Only Plan-Edit & End-of-Day Review Ingress (`:8444 /api/unit4/plans/*` -> `127.0.0.1:8792`):**
   - Managed by LaunchAgent `com.tisa.unit4-plan-edits` (`work-control/unit4-plan-edits-r1/mini_unit4_plan_edits_server.py`).
   - Exposed exclusively on the private Tailscale tailnet (`https://mac-mini.tailcf4007.ts.net:8444`), never on Tailscale Funnel.
   - Rejects any request carrying `Tailscale-Funnel-Request` with HTTP `403`, verifies `Tailscale-User-Login` identity on mutation endpoints, enforces optimistic concurrency (`base_rev`), validates `measure_boundary` and private-data regex firewall rules, writes plan seed JSON files in place (`r+`/`seek(0)`/`write`/`truncate`/`fsync`) so inodes and Google Drive File IDs never change, and promotes End-of-Day (`EOD`) accepted overrides into governing room `SPEC.md` files via `work-control/safe_unit4_write.py`.

```mermaid
flowchart TD
  subgraph Clients["Human & Crew Clients (Desktop, iPad, iPhone)"]
    GHP["GitHub Pages Static Wiki & Interactive Plans<br/>https://tisa-a11y.github.io/unit4-wiki-pages/"]
    CREW["Off-Tailnet Crew Browser<br/>Resolves Funnel Public IPs:<br/>208.111.34.11 / 208.111.35.209"]
    TAIL["On-Tailnet Owner / PM Browser<br/>Resolves MagicDNS CGNAT IP:<br/>100.114.3.50 (Chrome LNA -> Allow)"]
  end

  subgraph Edge["Mac mini Tailscale Ingress (mac-mini.tailcf4007.ts.net)"]
    FUNNEL["Tailscale Funnel HTTPS :443<br/>Path: /api/unit4/*"]
    SERVE["Tailscale Serve HTTPS :8444 (Tailnet-Only)<br/>Injects Tailscale-User-Login Header"]
  end

  subgraph Services["Mac mini Local Daemons (launchd gui/501)"]
    S8791["com.tisa.unit4-wiki-intake (127.0.0.1:8791)<br/>mini_unit4_live_server.py (R9)<br/>16 Rooms | 18 Voice Tools | PNA: true"]
    S8792["com.tisa.unit4-plan-edits (127.0.0.1:8792)<br/>mini_unit4_plan_edits_server.py (v3)<br/>12 Allowlisted plan_ids + ?live_refresh=1 | PNA: true"]
  end

  subgraph Storage["Mac mini Local Runtime & Shared SMB / Google Drive Folder"]
    SQLITE["Local SQLite WAL & Base Knowledge<br/>~/.local/share/unit4-intake/<br/>unit4_wiki_intake.sqlite3 & base-knowledge.json"]
    TRIAGE["Shared Intake & EOD Queue<br/>to-triage/ (Markdown, Photos, Audio, EOD JSON)"]
    PLANS["6 Canonical Plan Seed JSON Files<br/>kitchen/, attic/, hvac/, laundry/<br/>In-Place r+/seek/truncate (Inode Preserved)"]
    SAFE["Single-PM Inode-Safe Writer<br/>work-control/safe_unit4_write.py<br/>.unit4-writer.lock + continuity/_superseded/"]
    SPECS["Governing Room Specs & START-HERE.md<br/>kitchen/SPEC.md, attic/SPEC.md, hvac/SPEC.md, laundry/SPEC.md"]
  end

  GHP --> CREW
  GHP --> TAIL
  CREW -->|"HTTPS :443 (Public Funnel)"| FUNNEL
  TAIL -->|"HTTPS :443 + PNA Preflight"| FUNNEL
  TAIL -->|"HTTPS :8444 (Tailnet-Only + PNA)"| SERVE
  FUNNEL -->|"Proxy 127.0.0.1:8791"| S8791
  SERVE -->|"Proxy 127.0.0.1:8792"| S8792
  S8791 --> SQLITE
  S8791 -->|"Dual-Write Notes & Photos"| TRIAGE
  S8792 -->|"In-Place Override & Snapshot"| PLANS
  S8792 -->|"EOD Review Receipt"| TRIAGE
  S8792 -->|"EOD Accept Promotion"| SAFE
  SAFE --> SPECS
```

---

## 2. Service 1 — Voice Agent R8, Knowledge Base, Field Notes, Photos & Product Lookup (`:8791`)

- **LaunchAgent Label:** `com.tisa.unit4-wiki-intake`
- **Plist Path:** `/Users/tisavo/Library/LaunchAgents/com.tisa.unit4-wiki-intake.plist`
- **Deployed Script (Mac mini):** `/Users/tisavo/.local/share/unit4-intake/mini_unit4_live_server.py`
- **Canonical SMB Source:** `work-control/unit4-gemini-live-mini-r5/mini_unit4_live_server.py`
- **Knowledge Compiler:** `work-control/unit4-gemini-live-mini-r5/build_r8_knowledge.py`
- **Unit Test Suite:** `work-control/unit4-gemini-live-mini-r5/test_voice_r8_server.py` (`8/8` tests `OK`)
- **Public Funnel Base URL:** `https://mac-mini.tailcf4007.ts.net/api/unit4`

### 2.1 HTTP Endpoints & Wire Schemas on `:8791`

| Method & Path | Auth Header | Purpose | Request / Query Schema | Response Contract |
|---|---|---|---|---|
| `OPTIONS /api/unit4/*` | None | CORS & Private Network Access preflight | `Origin`, `Access-Control-Request-Method`, `Access-Control-Request-Private-Network: true` | HTTP `204 No Content` with `Access-Control-Allow-Origin`, `Access-Control-Allow-Methods`, `Access-Control-Allow-Headers`, and `Access-Control-Allow-Private-Network: true` |
| `GET /api/unit4/healthz` | None (or `X-Unit4-Key`) | Service health, R9 capabilities & counts | None | HTTP `200 OK`: `{"ok": true, "version": "r9-voice-18tools-persistent-live-ai", "galleryEndpoint": "/api/unit4/gallery", "galleryUploadEndpoint": "/api/unit4/gallery/upload", "allowedGalleries": ["renders", "references"], "allowedRooms": [...], "voiceTools": [...18 tools...]}` |
| `POST /api/unit4/voice-token` | None | Mint single-use Gemini Live ephemeral token (`<450ms` direct cached-model fast path) | JSON body: `{"uiLanguage": "en\|es"}` | HTTP `200 OK`: `{"ok": true, "token": "auth_tokens/...", "model": "models/gemini-3.8-live", "uiLanguage": "en\|es", "setup": {"realtimeInputConfig": {"automaticActivityDetection": {"startOfSpeechSensitivity": "START_SENSITIVITY_HIGH", "endOfSpeechSensitivity": "END_SENSITIVITY_HIGH", "prefixPaddingMs": 100, "silenceDurationMs": 450}}, "systemInstruction": {...}, "tools": [...18 tools...]}, "wsUrl": "wss://..."}` |
| `GET /api/unit4/knowledge` | `X-Unit4-Key` | Search scrubbed project knowledge & interactive plan directory | Query params: `q` (search string), `room` (optional room slug), `scope` (`all`, `specs`, `checklists`, `interactive_plans`, `architecture`, `triage`), `format` (`all`, `md`, `json`, `html`, `pdf`), `limit` (1–50) | HTTP `200 OK`: `{"ok": true, "schema": "unit4-knowledge-query-v1", "count": 2, "totalMatched": 2, "results": [...], "interactivePlans": {...}, "allowedRooms": [...]}` (strictly `0` currency symbols, `0` secrets) |
| `POST /api/unit4/wiki-intake/voice-memo` (also `/api/unit4/intake`) | `X-Unit4-Key` | Field notes, voice memos, multi-photo/camera capture & structured `proposed_edit` intake | JSON body: `{"room": "<slug>", "author": "<name>", "note": "<text>", "transcript": "<text>", "photo": {"name": "...", "type": "image/jpeg", "size": 12345, "data": "data:image/...;base64,..."} or "<data-url>", "photos": [...], "proposed_edit": {"target_type": "interactive_plan|room_spec|checklist", "plan_id": "...", "element_id": "...", "proposed_value": "...", "measure_boundary": "..."}}` | HTTP `200 OK`: `{"ok": true, "submission_id": "u4-...", "room": "...", "triage_markdown_path": "...", "saved_photos": [...], "interactive_plan_hint": {...}}` |
| `POST /api/unit4/product-lookup` | `X-Unit4-Key` | Tile & material lookup by name, HTTPS URL, or live camera photo with matching trim & zero-metal validation | JSON body: `{"mode": "query_search|url_search|camera_vision", "query": "...", "url": "https://...", "image_data_url": "data:image/...", "room": "kitchen-oven-range", "check_matching_trim_parts": true, "include_retail_estimate": false}` | HTTP `200 OK`: `{"ok": true, "mode": "...", "products": [{"name": "...", "nominal_size_in": "...", "actual_size_in": "...", "thickness_in": "...", "material": "...", "edge_profile_options": [...], "matching_trim_parts": [...], "recommended_trim_options": [...], "retail_estimate": null}], "zero_metal_trim_guidance": "..."}` |
| `GET /api/unit4/gallery` | None | Fetch per-room dual galleries (`renders` = Rendered Images & Mockups, `references` = Reference Photos) | Query params: `room=<room_key>` (one of 16 `ALLOWED_ROOMS` or `all`), optional `gallery=renders\|references` | HTTP `200 OK`: `{"ok": true, "schema": "unit4-room-gallery-v2-dual", "room": "...", "galleryFilter": "all", "allowedGalleries": ["renders", "references"], "rendersCount": 1, "referencesCount": 1, "count": 2, "renders": [...], "references": [...], "items": [...], "photos": [...], "conceptRenders": [...]}` (`400` on invalid room or gallery key) |
| `POST /api/unit4/gallery/upload` | None | Upload an image to a room's `renders` or `references` gallery on Drive-synced SMB storage without touching locked `.md` specs | Supports `application/json` (`{"room": "<room_key>", "gallery": "renders\|references", "caption": "...", "author": "...", "filename": "...", "image_base64": "data:image/...;base64,..."}`) or `multipart/form-data` (`room`, `gallery`, `caption`, `author`, file `file`/`image`/`photo`) | Validates `room` in `ALLOWED_ROOMS`, `gallery` in `{"renders", "references"}`, magic-byte MIME (`image/jpeg`, `image/png`, `image/webp`, `image/gif`, `image/heic`), max `15 MB`, scrubs currency/private strings, writes `<Unit 4 Root>/room-gallery/<room>/<gallery>/<filename>` + atomic in-place `gallery-manifest.json`, returns HTTP `200 OK` with `item`, `renders`, `references` |
| `GET /api/unit4/gallery/file/<room_key>/<gallery>/<filename>` (and `/file/<room_key>/<filename>`) | None | Serve binary gallery image with traversal guard & PNA/CORP headers | URL path segments `<room_key>`, `<gallery>` (`renders\|references`), `<filename>` (`^[A-Za-z0-9][A-Za-z0-9._-]{0,120}`) | HTTP `200 OK` binary image with `Content-Type`, `Cache-Control: public, max-age=3600`, `X-Content-Type-Options: nosniff`, `Cross-Origin-Resource-Policy: cross-origin`, `Access-Control-Allow-Origin`, `Access-Control-Allow-Private-Network: true` (`400` on traversal/invalid key, `404` if missing) |
| `GET /api/unit4/manuals` & `/manuals/file/<pdf>` | None | Serve `49` verified `%PDF-` OEM installation manuals & `UNIT4-OEM-MANUALS-INDEX.json` (`26` models in `unit4-appliances.json`) | Optional `room`, `category`, `q` filters | HTTP `200 OK` JSON index or binary `%PDF-` stream (`0` currency symbols, `PNA: true`) |
| `POST /api/unit4/specialist-support` & `/api/unit4/pm-skill` | `X-Unit4-Key` | Live on-demand Specialist Suite consultation (`sips` `.heic`->`JPEG` vision transcode, `0` Flash) & `64 KB` `project-context` + `.research.json` skill hydration | JSON body: `{"target": "<subspec_or_agent>", "room": "<slug>", "question": "...", "image_data_url": "..."}` | HTTP `200 OK` structured specialist brief/verdict hydrated from `.agents/suites/` + `work-control/project-context/` (`PID 66525`) |
| `POST /api/unit4/gemini-live/session` & `/api/unit4/voice-turn` | `X-Unit4-Key` | Bidirectional Gemini Live 3.8 Live voice session & tool execution | Audio PCM/WebM chunks or text turn + active room context | Live audio/transcript stream + executed tool results across 18 declared R9 voice tools |

### 2.2 All 16 Allowlisted Rooms (`ALLOWED_ROOMS`)

`home`, `roadmap`, `decisions`, `kitchen`, `kitchen-oven-range`, `kitchen-sink-north`, `bathroom`, `electrical`, `laundry`, `bedroom`, `living-dining`, `hallway`, `paint-floors`, `hvac`, `attic-access`, `agents`.

### 2.3 All 18 Voice Agent R9 Tools (`VOICE_TOOLS_DECLARATION`)

1. `query_todoist_cards` — Search and filter Unit 4 Todoist cards and synchronized wiki checklist/spec items by room, keyword, card ID, or status (`all`, `open`, `done`).
2. `navigate_room` — Open an approved Unit 4 room or overview page and return its governing spec, checklist, and document list.
3. `focus_section` — Scroll to and focus a section heading inside the current room page.
4. `open_document` — Open an approved crew PDF drawing or plan in the in-page viewer (optionally at a specific page).
5. `go_to_document_page` — Scroll the currently open in-page PDF document to a specific 1-based page number.
6. `read_active_document` — Read the full governing spec, checklist, or extracted PDF page text currently open on screen.
7. `set_language` — Switch the wiki UI chrome between English (`en`) and Mexican Spanish (`es`) without clearing drafts.
8. `fill_draft_note` — Populate a visible draft note in the room Field Reports form or Quick-Post panel verbatim in the speaker's language.
9. `submit_voice_memo` — Route a confirmed note verbatim into Google Drive `to-triage/` after mandatory 2-step readback confirmation.
10. `show_room_renders` — Display clickable Unit 4 concept renders / visual mockups in chat and on the room page.
11. `get_pm_standup_brief` — Fetch the live Unit 4 Project Manager standup brief from Mac mini (`STATUS-NOW.md` excerpt, Pass 1 new `to-triage/` items, Pass 2 `_deferred/` items, and room checklist counts).
12. `load_pm_skill` — Load a Unit 4 Project Manager or trade specialist `SKILL.md` playbook by slug from the synced Unit 4 workspace.
13. `apply_pm_action` — PIN-gated PM action (`X-Unit4-PM-Pin` required). **Required behaviour (contract R3; product spec §2.11):** a new Todoist card is created only for a scoped human request or a proposal Tisa has approved and assigned; otherwise the action prepares a proposal in `to-triage/` and creates no card. **Installed behaviour (2026-12-04):** 405's narrow containment (T1a, release `43e091b`) is installed on the Mini and both services were reloaded (13:12Z). An agent-initiated create now produces a proposal (`proposed_pending_tisa_decision`) instead of a card. The PM PIN is still not configured, so `POST /api/unit4/pm-action` is refused (HTTP 403). Still pending: actual proposal use in normal work, and the approved-creation route (T1b) with human-request binding, idempotent retry and reconciliation (405, `unit4-bi4.3`). The wider Todoist workflow is not yet repaired.
14. `query_wiki_and_backend_knowledge` — Search all compiled records (`START-HERE.md`, room `SPEC.md`s, `CHECKLIST.md`s, 6 JSON plan models, PDFs, frontend style guide, and backend runbooks).
15. `propose_wiki_or_plan_edit` — Capture a structured edit proposal (`room`, `edit_kind`, `target_item`, `new_value`, `old_value`, `measure_boundary`, `author`, `verbatim_request`, `spoken_confirmation`) into `to-triage/` with an automatic `:8444` interactive-plan routing hint.
16. `show_plan_view` — Open or switch to one of the 6 interactive plans (`kitchen-floor-plan`, `kitchen-west-ks4`, `kitchen-electrical`, `attic-hatch`, `hvac-layout`, `murphy-door`) and/or switch its active wall elevation (`south`, `east`, `west`, `north`, `plan`, `all`), `step` number, or `zoom` level.
17. `update_plan_state` — Live-edit or adjust a dimension, slider, option toggle, or movable node (`action`, `target`, `value`) on the currently active interactive plan in real time.
18. `capture_screen_snapshot` — Take a live visual screenshot / snapshot (`target`, `label`) of the currently visible interactive plan, SVG drawing, PDF page, or room view so it appears in the conversation and the Live AI can inspect what is on screen.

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

### 3.1 All 6 Allowlisted Interactive `plan_id`s

| `plan_id` | Canonical Seed JSON Path (SMB & Drive) | Governing Spec (`EOD accept` Target) | `room_id` | `element_label` | Live GitHub Pages Route |
|---|---|---|---|---|---|
| `kitchen-west-ks4` | `kitchen/kitchen-west-ks4-plan-data.json` | `kitchen/SPEC.md` | `kitchen` | `K-S4` | `./plans/kitchen-west-ks4/` |
| `kitchen-floor-plan` | `kitchen/kitchen-cabinet-schedule.json` | `kitchen/SPEC.md` | `kitchen` | `KITCHEN-FLOOR-PLAN` | `./plans/kitchen-floor-plan/` |
| `kitchen-electrical` | `kitchen/kitchen-electrical-plan-data.json` | `kitchen/SPEC.md` | `kitchen` | `KITCHEN-ELECTRICAL-01` | `./plans/kitchen-electrical/` |
| `attic-hatch` | `attic/attic-hatch-plan-data.json` | `attic/SPEC.md` | `attic` | `ATTIC-HATCH-01` | `./plans/attic-hatch/` |
| `hvac-layout` | `hvac/hvac-layout-plan-data.json` | `hvac/SPEC.md` | `hvac` | `HVAC-ATTIC-LAYOUT-01` | `./plans/hvac-layout/` |
| `murphy-door` | `laundry/murphy-door-plan-data.json` | `laundry/SPEC.md` | `laundry` | `MURPHY-DOOR-B` | `./plans/murphy-door/` |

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
2. **Rebuild Knowledge Base & Run Full Unit-Test Suites (`10/10` Tests):**
   ```bash
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-intake/build_r8_knowledge.py
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-intake/test_voice_r8_server.py -v
   /usr/bin/python3 /Users/tisavo/.local/share/unit4-plan-edits/test_mini_unit4_plan_edits_server.py -v
   ```
3. **Restart LaunchAgents & Verify Live PIDs + Tailscale Routing:**
   ```bash
   launchctl kickstart -k gui/501/com.tisa.unit4-wiki-intake
   launchctl kickstart -k gui/501/com.tisa.unit4-plan-edits
   launchctl list | grep -E "com.tisa.unit4-(wiki-intake|plan-edits)"
   /Applications/Tailscale.app/Contents/MacOS/Tailscale funnel status
   ```
   - Confirm `:443 /api/unit4` proxies to `http://127.0.0.1:8791/api/unit4` (`Funnel on`) and `:8444` proxies to `http://127.0.0.1:8792` (`tailnet only`).
4. **Verify Live Endpoints Over Tailscale (`6/6` `:8444` Plans + `:8791` Health & Knowledge):**
   - `GET https://mac-mini.tailcf4007.ts.net/api/unit4/healthz` -> HTTP `200 OK`, `Access-Control-Allow-Private-Network: true`.
   - `GET https://mac-mini.tailcf4007.ts.net:8444/api/unit4/plans/<plan_id>/health` across all 6 allowlisted `plan_id`s (`kitchen-west-ks4`, `kitchen-floor-plan`, `kitchen-electrical`, `attic-hatch`, `hvac-layout`, `murphy-door`) with header `Origin: https://tisa-a11y.github.io` -> HTTP `200 OK`, `seed_ready: true`, `Access-Control-Allow-Private-Network: true`.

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

## 7. Clean 3-Layer Room Spec -> Interactive Guided Plan -> Per-Trade Reference PDF Architecture (`v4`)

To eliminate drift between `STATUS-NOW.md`, room specs, interactive guides, and printable sheets while keeping every artifact intuitive for human builders on site, Unit 4 enforces a strict **3-Layer Model**:

1. **Layer 1 — Governing Spec Per Room + Plan Data Resolved Per `plan_id` (`<room>/SPEC.md` + the plan's seed JSON from §3.1, e.g. `kitchen-floor-plan` -> `kitchen/kitchen-cabinet-schedule.json`; on SMB/`:8444`, mirrored to `content/data/`):**
   - Single source of truth per room so wall dimensions, openings, datums, and holds never drift across trades inside that room — while rooms remain independent of each other (working in the Bathroom never requires opening Kitchen files).
   - Carries `status_sync` (`STATUS-NOW.md` installed state + `pending_triage_notes[]`), `active_holds` (Step 1 red hold banners + SVG no-cut zones), `measured_dimensions` (`1:1` geometry + `measure_boundary` + provenance), `planned_routes` & `schedules` (orthogonal wire/pipe/duct paths with explicit wire gauge & jacket color per run + zero-price SKU BOM + cut maps), and `cold_start_playbook` (`EN | ES | RU` wall-by-wall 5-slot crew cards, with **zero hardcoded crew names or shift dates**).
2. **Layer 2 — Focused Per-Trade Interactive Guided Plans (`plans/<slug>/index.html` = Hands-On Site Deployment):**
   - `#home` opens with a **"Walk-In — Where to Start"** `1 -> 2 -> 3` card; each guide covers **one room and one focused trade/job** (`bathroom-electrical`, `bathroom-tile`, `bathroom-wainscot`; `kitchen-west-ks4`, `kitchen-electrical`, `kitchen-floor-plan`; `murphy-door`; `attic-hatch`; `hvac-layout`; `dining-subpanel` strictly for landing breakers at the subpanel — **zero multi-trade Master Plans**).
   - **1 Step = 1 Wall or 1 Immediate Section:** Renders **ONE straight-on `1:1` (`scaleX === scaleY`) SVG of ONLY that wall/section** + **100% of immediate info inline while doing it** (`0"` tape corner, `+t` subfloor marks, `1/2"` vs `1"` mud ring, exact wire size & color e.g. `YELLOW 12/2 (20A)` vs `WHITE 14/2 (15A)` + cut length + both ends + Sharpie tag, mistake guard, photo check) -> `Done — Next Step →`.
3. **Layer 3 — Issued Builder Sheets & Printable Teaching Units (`?print=1&snapshot=1&lang=en|es` -> `_EN.pdf` / `_ES.pdf`) & `<200ms` `?live_refresh=1`:**
   - Generates clean single-trade reference PDFs from the same room spec and wall-by-wall logic (`1` clean wall/section per page with readable callouts, cut maps, and that trade's materials check — never a lumped multi-trade dump).
   - `GET :8444/api/unit4/plans/<plan_id>?live_refresh=1` (`Cache-Control: no-store`) swaps `planData` in memory and re-renders all SVGs, dimensions, routes, and Step-1 holds in `<200ms` while preserving `#step=`, `u4_lang`, `u4_theme`, subfloor toggle, and zoom/pan state. It does not regenerate already-issued PDFs or a deployed static export; those are regenerated and published separately and verified as such.
   - **Issued PDF route (P4 S2, `jg-gcl.61.4`):** `tools/generate_static_plan_pdfs.py` is the one producer of the issued EN/ES plan pairs.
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
- **`Dining Subpanel` (`2026-12-07` Tisa Rulings `[RUL-20261207-18, -19]`):** **`14` circuits (the one schedule is sheet E-02A)** (`#1` East Counter, `#2` South & West Counters via `JB-KIT-SOUTH -> JB-KIT-WEST`, `#4–#10`, `#13–#17`; zero smoke-alarm or low-voltage planned breakers, `6` `4-11/16"` Attic J-Boxes) + **`6` spares (`#3`, `#11`, `#12`, `#18–#20`)**.
- **Kitchen East `13"–27.5"` N Protection Zone (`04:51 PT` Tisa Lock):** Full **`53"–121.5"` AFF** no-screw / `1/16"` steel-plate zone behind upper cabinet `E-U2`.
- **Attic `1×2` Wooden Cable Guard Strips (`2026-11-30 16:38 PT` Tisa Lock · `2025 CEC 334.23 -> 320.23(A)`):** Ordinary `1×2 × 8 ft` wood furring lumber (`8` strips gross staging, `0` roof screws) screwed into ceiling joists along both sides of exposed attic NM-B runs within `72"` of hatches & across joist tops, standing **at least as high as the cables** (`3/4"` flat single; `1-1/2"` on-edge crossings; physical barrier while NM-B jacket insulates), enforced by `cec_box_fill_and_clearance_check.py attic-guard`.
