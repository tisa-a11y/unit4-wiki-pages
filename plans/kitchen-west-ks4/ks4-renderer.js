/* Unit 4 Kitchen — West Range & Vent Hood Wall Interactive Renderer & Tailnet Client
 * Owned by @ag-unit-4-specialists (83beabda).
 *
 * Unified Integration Contract exposed on window.U4PLAN (with window.U4KS4 alias):
 *   - planId                  -> "kitchen-west-ks4"
 *   - getSvgElement()         -> <svg id="ks4-svg">
 *   - getState()              -> deep clone of live plan state
 *   - getTakeoff()            -> live gross proposed materials takeoff (ZERO prices)
 *   - getScaleInfo()          -> { view, scaleX, scaleY, uniform } (always scaleX === scaleY)
 *   - getView() / setView(v)  -> "elevation" | "coupled"
 *   - getLang()               -> "en" | "es"
 *   - getRevisionStamp()      -> single-line revision & sync status stamp
 *   - getAnnotationDataUrl()  -> PNG data URL of Circle-to-Correct canvas (or null if empty)
 *   - setLang(lang)           -> switch EN/ES programmatically
 *   - applyLocalPatch(patch)  -> apply local preview patch programmatically
 *   - render()                -> force re-render
 *
 * Security & privacy invariants:
 *   - Tailnet-only persistence origin (default https://mac-mini.tailcf4007.ts.net:8444,
 *     configurable via ?api= query parameter; voice knowledge via ?voice_api= or :8791).
 *   - ZERO fake PIN/token in client JS or browser web storage.
 *   - ZERO offline client storage sync queue.
 *   - Immutable flagged_clashes (never auto-resolved in code).
 *   - Zero fabricated dimensions (null stays "MEASURE ON SITE" / "MEDIR EN OBRA" with
 *     dashed provisional outline until measured).
 *   - Strict private-data firewall rejecting currency/pricing/estimates/mail links.
 */

(function () {
  'use strict';

  const DEFAULT_API_ORIGIN = 'https://mac-mini.tailcf4007.ts.net:8444';
  const DEFAULT_VOICE_ORIGIN = 'https://mac-mini.tailcf4007.ts.net:8791';
  const DEFAULT_LOOKUP_ORIGIN = 'https://mac-mini.tailcf4007.ts.net';
  const PLAN_ENDPOINT_BASE = '/api/unit4/plans/kitchen-west-ks4';
  const SVG_NS = 'http://www.w3.org/2000/svg';

  /* Exact baseline matching kitchen/kitchen-west-ks4-plan-data.json (schema 1.0.0) */
  const BASELINE_KS4_DATA = {
    schema_version: '1.0.0',
    project: '1231 11th Avenue Unit 4, San Francisco, CA',
    room_id: 'kitchen',
    wall_id: 'K-S4',
    title_en: 'Kitchen West Vent Hood Wall (K-S4)',
    title_es: 'Muro Oeste de Campana y Estufa (K-S4)',
    governing_spec: 'kitchen/SPEC.md',
    companion_specialist_plan: 'kitchen/SPEC.md',
    companion_mockup_guide: 'kitchen/SPEC.md',
    base_rev: 'rev-20261120-001',
    status: 'MOCKUP_ONLY_HOLD_CLOSEIN',
    orientation: {
      north_angle_deg: 0,
      wall_cardinal: 'WEST',
      left_corner_cardinal: 'SOUTH',
      left_corner_label_en: 'South Step Corner (0" ref)',
      left_corner_label_es: 'Esquina Escalonada Sur (0" ref)',
      right_corner_cardinal: 'NORTH',
      right_corner_label_en: 'North Corner (Hallway)',
      right_corner_label_es: 'Esquina Norte (Pasillo)'
    },
    appliances: {
      range: {
        model: 'Viking VGCC5304BSS',
        width_in: 29.875,
        clearance_min_in: 30.0,
        clearance_max_in: 36.0,
        source: 'Viking S10 Manual F20543H p. 11 (governs over Zephyr 28" min)'
      },
      hood: {
        model: 'Zephyr Savona ZSA-E30AS',
        width_in: 29.875,
        depth_in: 19.4375,
        chimney_width_in: 8.625,
        chimney_depth_in: 7.5,
        cfm: 685,
        duct_diameter_in: 6.0,
        line_b_offset_above_a_in: 9.5625,
        stock_cover_reach_min_in: 110.0,
        stock_cover_reach_max_in: 117.0,
        source: 'Zephyr Spec may08.0101 + Manual AUG06.0301'
      }
    },
    dimensions: {
      wall_width_in: {
        value: 66.25,
        measure_boundary: 'wall_to_wall',
        verified: 'VERIFY_ON_SITE',
        source: 'Magicplan MASTER abb2d2c6 + K-S4 R8'
      },
      ceiling_height_in: {
        value: 121.5,
        measure_boundary: 'aff',
        verified: 'VERIFY_ON_SITE',
        source: 'Magicplan MASTER abb2d2c6 (10.127 ft)'
      },
      floor_buildup_t_in: {
        value: 0.75,
        measure_boundary: 'subfloor',
        verified: 'MEASURE_ON_SITE',
        source: 'kitchen/SPEC.md provisional t (~3/4" TO MEASURE)'
      },
      counter_height_in: {
        value: 36.0,
        measure_boundary: 'aff',
        verified: 'LOCKED',
        source: 'kitchen/SPEC.md'
      },
      hood_bottom_aff_in: {
        value: 66.9375,
        measure_boundary: 'aff',
        verified: 'K_S4_BASELINE',
        source: 'K-S4 baseline 66-15/16" AFF (passes Viking 66"-72" AFF)'
      },
      left_base_cab_in: {
        value: 18.0,
        measure_boundary: 'wall_to_wall',
        verified: 'K_S4_BASELINE',
        source: 'K-S4 18" + 30" + 18" = 66" (+1/4" scribe)'
      },
      range_opening_in: {
        value: 30.0,
        measure_boundary: 'clear_between_casings',
        verified: 'LOCKED',
        source: 'Viking VGCC5304BSS 30" range bay'
      },
      right_base_cab_in: {
        value: 18.0,
        measure_boundary: 'wall_to_wall',
        verified: 'K_S4_BASELINE',
        source: 'K-S4 18" + 30" + 18" = 66" (+1/4" scribe)'
      },
      lower_blocking_min_aff_in: {
        value: 68.0,
        measure_boundary: 'aff',
        verified: 'LOCKED',
        source: 'kitchen/SPEC.md dual-datum backing 68"-86" AFF (+t)'
      },
      lower_blocking_max_aff_in: {
        value: 86.0,
        measure_boundary: 'aff',
        verified: 'LOCKED',
        source: 'kitchen/SPEC.md dual-datum backing 68"-86" AFF (+t)'
      },
      upper_blocking_min_aff_in: {
        value: 104.0,
        measure_boundary: 'aff',
        verified: 'LOCKED',
        source: 'kitchen/SPEC.md upper backing 104"-121-1/2" AFF (+t), 8"-10" duct bay clear'
      },
      left_chase_width_in: {
        value: null,
        measure_boundary: 'wall_to_wall',
        verified: 'MEASURE_ON_SITE',
        source: 'Site photo P03-IMG_5152.jpeg (framed pipe/flue chase width unmeasured)'
      }
    },
    options: {
      rear_trim: 'island_trim_1in',
      ceiling_gap_solution: 'option_a_soffit'
    },
    existing_original_trim: {
      baseboard_height_in: {
        value: 9.5,
        measure_boundary: 'aff',
        verified: 'VERIFY_ON_SITE',
        source: 'Existing Unit 4 Edwardian baseboard (measured 9-1/2" in bedroom; stops at base cabinet sides)'
      },
      high_picture_rail_height_in: {
        value: 103.0,
        measure_boundary: 'aff',
        verified: 'VERIFY_ON_SITE',
        source: 'Existing Unit 4 high picture rail (measured 103" above finished floor in bedroom)'
      },
      door_casing_width_in: {
        value: null,
        measure_boundary: 'to_casing_edge',
        verified: 'MEASURE_ON_SITE',
        source: 'Existing Edwardian door casing width (never fabricated)'
      },
      window_casing_width_in: {
        value: null,
        measure_boundary: 'to_casing_edge',
        verified: 'MEASURE_ON_SITE',
        source: 'Existing Edwardian window casing width (never fabricated)'
      },
      north_hall_opening_clear_in: {
        value: [29.375, 84.0],
        measure_boundary: 'clear_between_casings',
        verified: 'VERIFY_ON_SITE',
        source: 'Existing cased opening to North hallway (29-3/8" × 84" in kitchen/SPEC.md)'
      },
      preservation_rule_en: 'Preserve original Edwardian baseboard, high picture rail, and door/window casings. Never mix existing original trim counts with proposed new trim or moulding.',
      preservation_rule_es: 'Conservar zoclo, moldura alta para cuadros y chambranas originales Edwardian. Nunca mezclar molduras originales existentes con molduras nuevas propuestas.'
    },
    takeoff_settings: {
      waste_pct: 15,
      tile_box_sqft: null,
      deduct_chimney: false,
      south_edge_trim: 'ceramic_bullnose',
      north_corner_treatment: 'silicone_only_inside_90',
      selected_tile_product: null,
      tile_size_key: null,
      tile_orientation: 'horizontal',
      tile_pattern: 'brick50',
      cap_ceiling: false
    },
    flagged_clashes: [
      {
        id: 'clash-ks4-alcove',
        severity: 'HIGH',
        title_en: 'Alcove vs. Flat Wall Check',
        title_es: 'Revisión Nicho vs. Muro Liso',
        en: 'Earlier notes mention a 42" alcove / 4" pilasters vs. flat 66-1/4" West wall. Verify in field — never auto-resolved.',
        es: 'Notas previas mencionan nicho de 42" / pilastras de 4" vs. muro oeste liso de 66-1/4". Verificar en obra — nunca auto-resuelto.'
      },
      {
        id: 'clash-ks7-jbox',
        severity: 'HIGH',
        title_en: 'Zephyr Direct Hardwire: 1-Gang 2"×3" Box (~83"–86") Replaces 4×4 at 100"',
        title_es: 'Cableado Directo Zephyr: Caja 2"×3" (~83"–86") Reemplaza 4×4 a 100"',
        en: 'Zephyr ZSA-E30AS Manual p. 3 is direct hardwire via 1-gang 2"×3" box (~83"–86" above finished floor, C/L ± 2-1/4", ~1" proud for 1/2" HardieBacker + tile inside 8-5/8"×7-1/2" casing) — replacing the conflicting 4"×4" wall J-box at 100".',
        es: 'El manual Zephyr ZSA-E30AS p. 3 indica cableado directo en caja sencilla 2"×3" (~83"–86" sobre piso terminado, eje ± 2-1/4", ~1" salida para HardieBacker 1/2" + azulejo dentro del cubreducto 8-5/8"×7-1/2") — reemplazando la caja 4"×4" en conflicto a 100".'
      },
      {
        id: 'clash-left-chase',
        severity: 'MEDIUM',
        title_en: 'Left Chase = Former Hood Duct, Kept Separate — New Hood Vent Goes Through the Roof',
        title_es: 'Cajón Izq. = Ducto Viejo de Campana, Aparte — El Ducto Nuevo Sale por la Azotea',
        en: 'Existing left-side framed chase holds the former kitchen hood duct (kitchen/SPEC.md). The new hood exhaust is a separate dedicated run through the roof (Step 3); do not connect it to the old duct. Chase width is MEASURE ON SITE; trace and document the old duct\'s route and roof opening before deciding its closure. NEXT HVAC is furnace/heating only.',
        es: 'El cajón izquierdo existente contiene el ducto anterior de la campana de cocina (kitchen/SPEC.md). El nuevo ducto de la campana es exclusivo y sale por la azotea (Paso 3); no conectarlo al ducto viejo. Ancho del cajón: MEDIR EN OBRA; trazar y documentar la ruta y la abertura en la azotea del ducto viejo antes de decidir cómo cerrarlo. NEXT HVAC es solo calefacción.'
      }
    ],
    field_overrides: [],
    pins: []
  };

  const BOUNDARY_OPTIONS = [
    'wall_to_wall',
    'clear_between_casings',
    'to_casing_edge',
    'rough_opening',
    'aff',
    'subfloor'
  ];

  const I18N = {
    en: {
      doc_title: 'West Range & Hood Wall — Unit 4 Kitchen',
      hdr_title: 'West Range & Hood Wall',
      hdr_sub: 'True-to-Scale Interactive Plan · Viking 30" Range + Zephyr Savona Hood · Zero Prices',
      back_room: '← Back to Kitchen Page',
      btn_lang: 'Español (MX)',
      datum_both: 'Heights: Finished Floor + Subfloor (+t)',
      datum_sf: 'Heights: Subfloor (+t) Only',
      datum_aff: 'Heights: Finished Floor Only',
      btn_circle_on: 'Circle-to-Correct',
      btn_circle_off: 'Drawing Active…',
      btn_export_svg: 'Export SVG',
      btn_download_pdf: 'Download / Print PDF',
      hold_html: '<strong>HARD HOLD &amp; MOCKUP ONLY:</strong> Planning and open-stud pre-drywall mockup reference only. <strong>NOT</strong> final gas/electrical tie-in and <strong>NOT</strong> drywall close-in permission. Drywall staging delivery is not a close-in release.',
      conflict_text: 'A newer revision was saved on Tailnet by another editor (HTTP 409). Reload the latest plan and re-apply your change.',
      btn_reload: 'Reload Latest Plan',
      svg_panel_title_elev: 'True-to-Scale Wall Elevation — West Range Wall',
      svg_panel_title_coupled: 'True-to-Scale Coupled Corners & Floor Plan — West Wall Interface',
      tab_view_elevation: 'West Wall Elevation',
      tab_view_coupled: 'Coupled Corners & Floor Plan',
      link_full_floorplan: 'Kitchen Floor Plan & Cabinet Schedule →',
      lyr_framing: 'Framing & Backing',
      lyr_appliances: 'Range + Hood',
      lyr_mep: '6" Duct, Gas & Elec',
      lyr_clashes: 'Clashes & Measure Flags',
      circle_bar_hint: 'Draw a circle around any spot on the drawing (touch or mouse) to attach a callout note.',
      btn_clear_sketch: 'Clear Sketch',
      btn_circle_done: 'Exit Circle Mode',
      photo_panel_title: 'Actual Open-Stud West Wall (Site Photo)',
      photo_badge: 'VERIFY ON SITE',
      photo_left: '← SOUTH (0" ref)',
      photo_mid: 'WEST RANGE WALL',
      photo_right: 'NORTH (Hallway) →',
      photo_callouts: [
        '<li class="callout-alert"><strong>Hood Vent Through the Roof (Dec 4):</strong> A new dedicated 6&quot; rigid-metal run goes from the hood&rsquo;s top outlet through the attic to a roof cap (Step 3). The left-chase duct is the former hood duct: keep it separate, measure the chase width and trace the old duct before deciding its closure. <strong>NEXT HVAC is furnace/heating ONLY.</strong></li>',
        '<li><strong>South Step Corner (Left = 0"):</strong> All horizontal marks measure right (North) from this fixed corner.</li>',
        '<li><strong>Zephyr Direct Hardwire (Manual p. 3):</strong> 1-gang 2"&times;3" box at ~83"–86" above finished floor (C/L &plusmn; 2-1/4", ~1" proud for 1/2" HardieBacker + tile inside 8-5/8"&times;7-1/2" casing — replaces conflicting 4&times;4 box at 100").</li>',
        '<li><strong>Gas Tee &amp; Lower Framing:</strong> Relocate into rear 18"–48" bay at 0-9/16"–4-15/16" above finished floor (+t) with licensed plumber.</li>'
      ],
      concept_disclaimer_html: '<strong>Site Photo vs. Concept:</strong> Above photo is the real open-stud wall. Any separate 3D kitchen style renders in Drive are <em>Concept reference only — not to scale</em>; always build from this true-scale drawing.',
      clashes_title: 'Flagged Clashes & Field Checks (Never Auto-Resolved)',
      clashes_lock_pill: 'Immutable · Verify in Field',
      marks_title: 'Live Wall Mark Sheet (Crew Marks Directly From Subfloor +t)',
      th_feature: 'Feature / Reference',
      th_aff: 'Above Finished Floor',
      th_subfloor: 'Above Subfloor (+t)',
      th_horiz: 'Horizontal From South (0")',
      th_boundary: 'Boundary & Status',
      takeoff_title: 'Live Proposed Materials Takeoff (Quantities Only · Zero Prices)',
      takeoff_notice: 'Gross Proposed Quantities Only (Zero Prices) — Verify On-Hand Stock Before Ordering.',
      lbl_waste_pct: 'Waste / Overage (%):',
      btn_waste_10: '+10% Straight',
      btn_waste_15: '+15% Brick/Pattern',
      lbl_box_sqft: 'Tile Box Coverage (sq ft/box):',
      box_placeholder: 'Optional',
      lbl_deduct_chimney: 'Deduct chimney cover footprint from tile',
      trim_title: 'Existing Original Trim Baseline (Keep Separate From Proposed New Trim)',
      trim_badge: 'Edwardian Original',
      lbl_trim_base: 'Original Baseboard Height (in)',
      help_trim_base: 'Recorded 9-1/2" in Unit 4 (stops at base cabinet sides).',
      lbl_trim_rail: 'Original High Picture Rail Height (in)',
      help_trim_rail: 'Recorded 103" above finished floor (moves dashed reference line on elevation).',
      lbl_trim_door: 'Original Door Casing Width (in)',
      help_trim_door: 'North hallway opening clear: 29-3/8" × 84". Measure casing width in field.',
      lbl_trim_win: 'Original Window Casing Width (in)',
      help_trim_win: 'Never fabricated — leave blank until measured on site.',
      editor_title: 'Live Field Dimensions & Options',
      preset_lbl: 'Quick Check:',
      preset_baseline: 'Planned Height (66-15/16")',
      preset_fail64: 'Test 64" Height (FAIL)',
      preset_mid70: 'Test 70" Height (PASS)',
      btn_reset: 'Reset Baseline',
      lbl_author: 'Editor Name',
      lbl_floor_t: 'Floor Build-Up (t) (in)',
      help_floor_t: 'Provisional 3/4" — updates every Subfloor (+t) mark live.',
      lbl_wall_w: 'West Wall Width (in)',
      help_wall_w: '66-1/4" from South step corner to North corner (resizes elevation & tile live).',
      lbl_ceil_h: 'Ceiling Height (Above Finished Floor, in)',
      help_ceil_h: '121-1/2" above finished floor (10\'-1-1/2").',
      lbl_hood_aff: 'Hood Bottom Line A (Above Finished Floor, in)',
      help_hood_aff: 'Viking range rule governs: 30"–36" above 36" cooktop (66"–72" above finished floor). 64" FAILS.',
      lbl_left_chase: 'Left Pipe/Flue Chase Width (in)',
      help_left_chase: 'Leave blank until measured on site (dashed provisional outline until measured).',
      lbl_left_cab: 'Left Base Cabinet (in)',
      lbl_right_cab: 'Right Base Cabinet (in)',
      lbl_counter_h: 'Countertop Height (Above Finished Floor, in)',
      lbl_range_w: 'Range Opening Width (in)',
      lbl_rear_trim: 'Viking Rear Trim (Confirmed: Low Trim Only — No 8" Backguard)',
      opt_trim_1: 'Confirmed Low 1" Island Trim — Tile over HardieBacker non-combustible wall (verify 6" / city approval)',
      opt_trim_8: 'Optional 8" High Backguard (Not on owned unit — 0" rear clearance)',
      lbl_ceil_gap: 'Ceiling Gap Solution (measure the post-raise gap above the cover)',
      opt_gap_open: 'OPEN CHOICE — Decide after on-site mockup photos',
      opt_gap_a: 'Selected — Painted Rectangular Ceiling Box (color & size open)',
      opt_gap_b: 'Not selected — Zephyr Z1C-00SA Stainless Extension Kit',
      btn_apply_local: 'Apply Live Preview',
      btn_save_tailnet: 'Save Live to Tailnet',
      btn_export_json: 'Export Plan Snapshot',
      save_hint_off: 'Offline Read-Only / Local Export mode: live edits update preview & local exports only. Connect to Tisa\'s Tailscale network to save live overrides.',
      save_hint_on: 'Connected to Tailnet persistence (:8444). Saves apply immediately with revision stamp + EOD review log.',
      voice_title: 'Attached Comment Callouts & Voice Note',
      lbl_intent: 'Comment Action',
      intent_edit: 'Modify Plan / Field Measurement',
      intent_problem: 'Flag Problem / Clash',
      intent_question: 'Answer a Question ("What is this right here?")',
      lbl_note: 'Field Note or Spoken Command',
      note_placeholder: 'Example: "Set hood to 70 inches", "Floor buildup is 0.875", or "Left chase is 5.5 inches" (Zero prices)',
      btn_dictate: 'Dictate Voice Note',
      btn_dictate_stop: 'Listening… Tap to Stop',
      btn_apply_note: 'Attach Comment Pin',
      btn_pin_mic: 'Dictate',
      btn_pin_send: 'Send to Agent',
      pin_mode_modify: 'Modify Plan',
      pin_mode_question: 'Answer a Question',
      voice_idle: 'Tap Circle-to-Correct above to circle a spot on the drawing — each pin gets a visible leader line, mic button, and Send to Agent button.',
      voice_unsupported: 'Web Speech dictation is unavailable in this browser — type your field note directly.',
      sketch_none: 'No Circle Drawn',
      sketch_ready: 'Circle Ready to Attach',
      eod_title: 'End-of-Day Review & Revert (Tisa)',
      eod_desc: 'Workers never wait: saved tailnet edits stamp the live plan immediately with a revision ID. At end-of-day, Tisa taps <strong>Accept</strong> (promotes to the kitchen room spec) or <strong>Reject</strong> (reverts atomically).',
      btn_refresh_eod: 'Refresh From Tailnet',
      eod_empty: 'No pending end-of-day edits.',
      btn_accept: 'Accept → Room Spec',
      btn_reject: 'Reject → Revert',
      tailnet_live: 'Tailnet Live',
      tailnet_off: 'Offline · Read-Only / Local Export',
      mode_live: 'Tailnet Live Write Enabled',
      mode_local: 'Offline Read-Only + Local Export',
      measure_on_site: 'MEASURE ON SITE',
      provisional_outline: 'Measure on site — proportion provisional',
      verify_on_site: 'VERIFY ON SITE',
      not_yet_synced: 'Not Yet Synced (Local Preview)',
      pending_eod_stamp: 'Field Update · Pending EOD Review',
      synced_stamp: 'Synced to Baseline',
      firewall_err: 'Blocked by Private-Data Firewall: never enter currency symbols, prices, bids, estimates, financing, or mail links in crew plans.',
      svg: {
        sheet_title: 'WEST WALL — OVEN / RANGE & VENT HOOD RUN',
        sheet_title_coupled: 'COUPLED CORNERS & FLOOR PLAN — WEST WALL INTERFACE',
        sheet_sub: 'Viking 30" Gas Range + Zephyr Savona Hood · MOCKUP ONLY · NO UPPERS · True Scale X = Y',
        pass_badge: 'VIKING 30"–36": PASS',
        fail_badge: 'VIKING CLEARANCE FAIL',
        ceil_bay: '8"–10" CLEAR CEILING BAY · 6" SMOOTH RIGID DUCT',
        cl_lbl: 'FROM SOUTH STEP CORNER',
        south_ref: '← SOUTH (0" ref)',
        north_ref: 'NORTH (Hallway) →',
        range_lbl: 'Range',
        base_lbl: 'BASE',
        essex: 'Essex Green',
        side_trim: '+3/8" above counter',
        line_b_lbl: 'Line B Keyholes (+9-9/16" · 9-27/32" spread)',
        gas_zone: 'REAR GAS + 120V UTILITY BAY: 0-9/16"–4-15/16" Fin. Floor (+t) · Clear of Anti-Tip',
        antitip: 'ANTI-TIP (25-3/4" from S)',
        seam_lbl: '36" Seam: 1/2" Drywall (0.50") to 0.42" Hardie (~1/16" skim, NO shims)',
        clash_ks7: 'NO 4×4 BOX AT 100"!',
        clash_ks7_sub: 'Use 1-gang 2"×3" @ 83"–86"',
        canopy_box: '1-Gang 2"×3" (~83"–86", ±2-1/4", ~1" proud)',
        left_chase_null: 'OLD HOOD DUCT CHASE: MEASURE',
        left_chase_prov: 'Measure on site — proportion provisional',
        left_chase_val: 'OLD HOOD CHASE',
        orig_rail_lbl: 'Original Picture Rail',
        orig_base_lbl: 'Orig. Base',
        fail64_line: '64" (28" clear) — FAILS Viking 30" min',
        kp_title: 'TRUE-SCALE KEY PLAN & COMPASS (147" × 126")',
        kp_west: 'WEST WALL',
        kp_n: 'North (Open)',
        kp_s: 'South (Sink)',
        kp_e: 'East (Fridge)',
        kp_origin: 'Fixed Origin: South step corner = 0" horizontal ref',
        callouts_title: 'LIVE MEASUREMENTS & TAKEOFF SUMMARY',
        legend_title: 'SYMBOLS & MEASURE BOUNDARIES',
        leg_blk: 'Solid 2× / 3/4" ply backing (68"–86" & 104"–Ceil)',
        leg_duct: 'Dedicated 6" hood duct through the roof (NEXT HVAC = furnace only)',
        leg_valid: 'Valid Viking 30"–36" hood mount zone (66"–72" Fin. Floor)',
        leg_clash: 'DEPRECATED 4×4 box at 100" (collides w/ 6" duct)',
        leg_canopy: '1-gang 2"×3" direct hardwire (~83"–86", C/L ±2-1/4", ~1" proud)',
        leg_measure: 'Dashed = Measure on site — proportion provisional',
        leg_bounds: 'Boundaries: wall_to_wall · clear_between_casings · aff · subfloor',
        holds_title: 'CLASHES, HOLDS & ATTACHED CALLOUTS',
        holds_l1: '• NO upper cabinets on West range wall (locked).',
        holds_l2: '• Zephyr direct hardwire: 1-gang 2"×3" @ ~83"–86" (no 4×4 @ 100").',
        holds_l3: '• Hood vents through the roof (new run); left-chase duct = old, separate.',
        holds_l4: '• 685 CFM makeup-air + licensed multi-unit gas/elec tie-in.',
        scale_lbl: 'BAR SCALE (Uniform True Scale X = Y)',
        tb_proj: '1231 11th Ave · Unit 4 · Kitchen',
        tb_city: 'San Francisco, CA 94122 · Zero Prices',
        tb_src: 'Data: kitchen-west-ks4-plan-data.json · Magicplan MASTER',
        tb_title: 'West Range & Vent Hood Wall (Interactive)',
        tb_equip: 'Viking VGCC5304BSS + Zephyr ZSA-E30AS (685 CFM)',
        tb_status: 'STATUS: MOCKUP & PLANNING ONLY — NO CLOSE-IN',
        tb_scale: 'SCALE: Uniform True Scale (scaleX = scaleY)',
        tb_datums: 'HEIGHTS: Finished Floor + Subfloor (+t)',
        tb_lang: 'EN Governs · Verify all dims in field'
      }
    },
    es: {
      doc_title: 'Muro Oeste de Estufa y Campana — Cocina Unidad 4',
      hdr_title: 'Muro Oeste de Estufa y Campana',
      hdr_sub: 'Plano Interactivo a Escala Real · Estufa Viking 30" + Campana Zephyr Savona · Sin Precios',
      back_room: '← Volver a Página de Cocina',
      btn_lang: 'English (EN)',
      datum_both: 'Alturas: Piso Terminado + Subpiso (+t)',
      datum_sf: 'Alturas: Solo Subpiso (+t)',
      datum_aff: 'Alturas: Solo Piso Terminado',
      btn_circle_on: 'Circular para Corregir',
      btn_circle_off: 'Dibujo Activo…',
      btn_export_svg: 'Exportar SVG',
      btn_download_pdf: 'Descargar / Imprimir PDF',
      hold_html: '<strong>SUSPENSIÓN Y SOLO MAQUETA:</strong> Referencia de planeación y maqueta a muro abierto. <strong>NO</strong> autoriza conexión final de gas/electricidad ni cierre de tablaroca. El acopio de tablaroca no libera cierre.',
      conflict_text: 'Otro editor guardó una revisión más reciente en Tailnet (HTTP 409). Recarga el plano más reciente y vuelve a aplicar tu cambio.',
      btn_reload: 'Recargar Plano Actual',
      svg_panel_title_elev: 'Alzado a Escala Real — Muro Oeste de Estufa',
      svg_panel_title_coupled: 'Esquinas Acopladas y Planta a Escala Real — Interfaz Muro Oeste',
      tab_view_elevation: 'Alzado Muro Oeste',
      tab_view_coupled: 'Esquinas Acopladas y Planta',
      link_full_floorplan: 'Planta de Cocina y Lista de Gabinetes →',
      lyr_framing: 'Bastidor y Refuerzos',
      lyr_appliances: 'Estufa + Campana',
      lyr_mep: 'Ducto 6", Gas y Eléctrico',
      lyr_clashes: 'Choques y Medir en Obra',
      circle_bar_hint: 'Dibuja un círculo sobre cualquier punto del plano (dedo o ratón) para adjuntar un comentario.',
      btn_clear_sketch: 'Borrar Trazo',
      btn_circle_done: 'Salir de Círculo',
      photo_panel_title: 'Muro Oeste Real con Bastidor Abierto (Foto de Obra)',
      photo_badge: 'VERIFICAR EN OBRA',
      photo_left: '← SUR (0" ref)',
      photo_mid: 'MURO OESTE DE ESTUFA',
      photo_right: 'NORTE (Pasillo) →',
      photo_callouts: [
        '<li class="callout-alert"><strong>Ducto de Campana a la Azotea (4 dic):</strong> Un ducto exclusivo nuevo de metal rígido de 6" va desde la salida superior de la campana por el ático hasta una tapa en la azotea (Paso 3). El ducto del cajón izquierdo es el ducto viejo: mantenerlo aparte, medir el ancho del cajón y trazar el ducto viejo antes de decidir su cierre. <strong>NEXT HVAC es SOLO calefacción.</strong></li>',
        '<li><strong>Esquina Escalonada Sur (Izq. = 0"):</strong> Todas las cotas horizontales corren hacia la derecha (Norte) desde esta esquina fija.</li>',
        '<li><strong>Cableado Directo Zephyr (Manual p. 3):</strong> Caja sencilla 2"&times;3" a ~83"–86" sobre piso terminado (eje &plusmn; 2-1/4", ~1" salida para HardieBacker 1/2" + azulejo dentro del cubreducto 8-5/8"&times;7-1/2" — reemplaza caja 4&times;4 a 100").</li>',
        '<li><strong>Te de Gas y Enmarcado Bajo:</strong> Reubicar en vano trasero 18"–48" a 0-9/16"–4-15/16" sobre piso terminado (+t) con plomero con licencia.</li>'
      ],
      concept_disclaimer_html: '<strong>Foto de Obra vs. Concepto:</strong> La foto superior es el muro real abierto. Cualquier render 3D de estilo en Drive es <em>Referencia de concepto — no a escala</em>; construye siempre con este plano a escala real.',
      clashes_title: 'Choques Marcados y Revisiones de Obra (Nunca Auto-Resueltos)',
      clashes_lock_pill: 'Inmutable · Verificar en Obra',
      marks_title: 'Tabla Viva de Alturas (La Cuadrilla Marca Desde Subpiso +t)',
      th_feature: 'Elemento / Línea de Referencia',
      th_aff: 'Sobre Piso Terminado',
      th_subfloor: 'Sobre Subpiso (+t)',
      th_horiz: 'Horizontal desde Sur (0")',
      th_boundary: 'Límite y Estado',
      takeoff_title: 'Cuantificación Viva de Materiales Propuestos (Solo Cantidades · Sin Precios)',
      takeoff_notice: 'Solo Cantidades Brutas Propuestas (Sin Precios) — Verificar Inventario en Obra Antes de Pedir.',
      lbl_waste_pct: 'Desperdicio / Margen (%):',
      btn_waste_10: '+10% Recto',
      btn_waste_15: '+15% Ladrillo/Patrón',
      lbl_box_sqft: 'Rendimiento por Caja (pies²/caja):',
      box_placeholder: 'Opcional',
      lbl_deduct_chimney: 'Descontar huella de cubreducto del azulejo',
      trim_title: 'Molduras Originales Existentes (Separar de Molduras Nuevas Propuestas)',
      trim_badge: 'Original Edwardian',
      lbl_trim_base: 'Altura de Zoclo Original (pulg)',
      help_trim_base: 'Registrado 9-1/2" en Unidad 4 (termina al costado de gabinetes bajos).',
      lbl_trim_rail: 'Altura de Moldura Alta Original (pulg)',
      help_trim_rail: 'Registrada 103" sobre piso terminado (mueve la línea punteada en el alzado).',
      lbl_trim_door: 'Ancho de Chambrana de Puerta Original (pulg)',
      help_trim_door: 'Claro de acceso pasillo norte: 29-3/8" × 84". Medir ancho de chambrana en obra.',
      lbl_trim_win: 'Ancho de Chambrana de Ventana Original (pulg)',
      help_trim_win: 'Nunca inventado — dejar vacío hasta medir en obra.',
      editor_title: 'Medidas de Obra y Opciones en Vivo',
      preset_lbl: 'Prueba Rápida:',
      preset_baseline: 'Altura Planeada (66-15/16")',
      preset_fail64: 'Probar 64" Altura (FALLA)',
      preset_mid70: 'Probar 70" Altura (CUMPLE)',
      btn_reset: 'Restaurar Base',
      lbl_author: 'Nombre del Editor',
      lbl_floor_t: 'Espesor de Piso (t) (pulg)',
      help_floor_t: 'Provisional 3/4" — recalcula todas las marcas Sobre Subpiso (+t).',
      lbl_wall_w: 'Ancho Muro Oeste (pulg)',
      help_wall_w: '66-1/4" de esquina escalonada sur a esquina norte (redimensiona plano y azulejo en vivo).',
      lbl_ceil_h: 'Altura de Techo (Sobre Piso Terminado, pulg)',
      help_ceil_h: '121-1/2" sobre piso terminado (10\'-1-1/2").',
      lbl_hood_aff: 'Base Campana Línea A (Sobre Piso Terminado, pulg)',
      help_hood_aff: 'La regla Viking rige: 30"–36" sobre parrilla de 36" (66"–72" sobre piso terminado). 64" FALLA.',
      lbl_left_chase: 'Ancho Cajón Izq. Tuberías (pulg)',
      help_left_chase: 'Dejar vacío hasta medir en obra (contorno punteado provisional hasta medir).',
      lbl_left_cab: 'Gabinete Bajo Izq. (pulg)',
      lbl_right_cab: 'Gabinete Bajo Der. (pulg)',
      lbl_counter_h: 'Altura de Cubierta (Sobre Piso Terminado, pulg)',
      lbl_range_w: 'Claro para Estufa (pulg)',
      lbl_rear_trim: 'Remate Trasero Viking (Confirmado: Solo Remate Bajo — Sin Copete 8")',
      opt_trim_1: 'Remate Bajo 1" Confirmado — Azulejo sobre HardieBacker no combustible (confirmar 6" / permiso)',
      opt_trim_8: 'Copete Alto 8" Opcional (No incluido en unidad — 0" atrás)',
      lbl_ceil_gap: 'Solución Claro a Techo (medir el espacio sobre el cubreducto tras subir la campana)',
      opt_gap_open: 'DECISIÓN ABIERTA — Definir tras fotos de maqueta en obra',
      opt_gap_a: 'Elegida — Caja Rectangular Pintada al Plafón (color y medidas por definir)',
      opt_gap_b: 'No elegida — Extensión Inox. Zephyr Z1C-00SA',
      btn_apply_local: 'Aplicar Vista Previa',
      btn_save_tailnet: 'Guardar en Tailnet',
      btn_export_json: 'Exportar Copia',
      save_hint_off: 'Modo Solo Lectura / Exportación Local fuera de Tailnet: los cambios solo se previsualizan y exportan en este dispositivo. Conéctate a Tailscale de Tisa para guardar en vivo.',
      save_hint_on: 'Conectado a persistencia Tailnet (:8444). Los cambios se aplican al instante con sello de revisión y registro EOD.',
      voice_title: 'Comentarios Adjuntos y Nota de Voz',
      lbl_intent: 'Acción del Comentario',
      intent_edit: 'Modificar Plano / Medida en Obra',
      intent_problem: 'Reportar Problema / Choque',
      intent_question: 'Responder una Pregunta ("¿Qué es esto aquí?")',
      lbl_note: 'Nota de Obra o Comando Dictado',
      note_placeholder: 'Ejemplo: "Pon campana a 70 pulgadas", "Espesor de piso 0.875", o "Cajón izquierdo 5.5" (Sin precios)',
      btn_dictate: 'Dictar Nota de Voz',
      btn_dictate_stop: 'Escuchando… Toca para Parar',
      btn_apply_note: 'Adjuntar Pin de Comentario',
      btn_pin_mic: 'Dictar',
      btn_pin_send: 'Enviar al Agente',
      pin_mode_modify: 'Modificar Plano',
      pin_mode_question: 'Responder Pregunta',
      voice_idle: 'Toca Circular para Corregir arriba para marcar un punto — cada pin incluye línea guía, micrófono propio y botón Enviar al Agente.',
      voice_unsupported: 'El dictado Web Speech no está disponible en este navegador — escribe tu nota directamente.',
      sketch_none: 'Sin Círculo',
      sketch_ready: 'Círculo Listo para Adjuntar',
      eod_title: 'Revisión de Fin de Día y Reversión (Tisa)',
      eod_desc: 'La cuadrilla no espera: los cambios guardados en Tailnet sellan el plano vivo de inmediato. Al final del día, Tisa toca <strong>Aceptar</strong> (promueve a la hoja de cocina) o <strong>Rechazar</strong> (revierte).',
      btn_refresh_eod: 'Actualizar desde Tailnet',
      eod_empty: 'No hay cambios pendientes de revisión.',
      btn_accept: 'Aceptar → Hoja Cocina',
      btn_reject: 'Rechazar → Revertir',
      tailnet_live: 'Tailnet Activo',
      tailnet_off: 'Fuera de Tailnet · Solo Lectura / Exportar',
      mode_live: 'Guardado en Vivo Tailnet Activo',
      mode_local: 'Solo Lectura + Exportación Local',
      measure_on_site: 'MEDIR EN OBRA',
      provisional_outline: 'Medir en obra — proporción provisional',
      verify_on_site: 'VERIFICAR EN OBRA',
      not_yet_synced: 'Sin Sincronizar (Vista Local)',
      pending_eod_stamp: 'Cambio de Obra · Revisión EOD Pendiente',
      synced_stamp: 'Sincronizado con Base',
      firewall_err: 'Bloqueado por Filtro de Privacidad: nunca incluyas signos de moneda, precios, cotizaciones, presupuestos, financiamiento ni enlaces de correo.',
      svg: {
        sheet_title: 'MURO OESTE — ESTUFA Y CAMPANA DE EXTRACCIÓN',
        sheet_title_coupled: 'ESQUINAS ACOPLADAS Y PLANTA — INTERFAZ MURO OESTE',
        sheet_sub: 'Estufa Viking 30" + Campana Zephyr Savona · SOLO MAQUETA · SIN GABINETES ALTOS · Escala X = Y',
        pass_badge: 'VIKING 30"–36": CUMPLE',
        fail_badge: 'LIBRAMIENTO VIKING FALLA',
        ceil_bay: 'CLARO LIBRE EN TECHO 8"–10" · DUCTO RÍGIDO LISO 6"',
        cl_lbl: 'DESDE ESQ. ESCALONADA SUR',
        south_ref: '← SUR (0" ref)',
        north_ref: 'NORTE (Pasillo) →',
        range_lbl: 'Estufa',
        base_lbl: 'BASE',
        essex: 'Essex Green',
        side_trim: '+3/8" s/ cubierta',
        line_b_lbl: 'Ojales Línea B (+9-9/16" · sep. 9-27/32")',
        gas_zone: 'FRANJA GAS + 120V TRASERA: 0-9/16"–4-15/16" Piso Term. (+t) · Libre Antivuelco',
        antitip: 'ANTIVUELCO (25-3/4" de Sur)',
        seam_lbl: 'Junta 36": Tablaroca 1/2" (0.50") a Hardie 0.42" (~1/16" pasta, SIN calzas)',
        clash_ks7: '¡NO CAJA 4×4 A 100"!',
        clash_ks7_sub: 'Usar caja 2"×3" @ 83"–86"',
        canopy_box: 'Caja 2"×3" (~83"–86", ±2-1/4", ~1" salida)',
        left_chase_null: 'DUCTO VIEJO CAMPANA: MEDIR',
        left_chase_prov: 'Medir en obra — proporción provisional',
        left_chase_val: 'CAJÓN DUCTO VIEJO',
        orig_rail_lbl: 'Moldura Alta Original',
        orig_base_lbl: 'Zoclo Orig.',
        fail64_line: '64" (28" libre) — NO CUMPLE mín. 30" Viking',
        kp_title: 'PLANTA A ESCALA REAL Y BRÚJULA (147" × 126")',
        kp_west: 'MURO OESTE',
        kp_n: 'Norte (Abierto)',
        kp_s: 'Sur (Tarja)',
        kp_e: 'Este (Refri)',
        kp_origin: 'Origen Fijo: Esquina escalonada sur = 0" ref. horizontal',
        callouts_title: 'MEDIDAS EN VIVO Y RESUMEN DE MATERIALES',
        legend_title: 'SIMBOLOGÍA Y LÍMITES (measure_boundary)',
        leg_blk: 'Refuerzo 2× / triplay 3/4" (68"–86" y 104"–Techo)',
        leg_duct: 'Ducto exclusivo 6" de campana a la azotea (NEXT HVAC = solo calefacción)',
        leg_valid: 'Zona válida Viking 30"–36" (66"–72" Piso Term.)',
        leg_clash: 'Caja 4×4 a 100" DESCARTADA (choca con ducto 6")',
        leg_canopy: 'Caja sencilla 2"×3" directa (~83"–86", eje ±2-1/4", ~1" salida)',
        leg_measure: 'Punteado = Medir en obra — proporción provisional',
        leg_bounds: 'Límites: wall_to_wall · clear_between_casings · aff · subfloor',
        holds_title: 'CHOQUES, SUSPENSIONES Y COMENTARIOS ADJUNTOS',
        holds_l1: '• SIN gabinetes altos en el muro oeste (bloqueado).',
        holds_l2: '• Zephyr directo: caja sencilla 2"×3" @ ~83"–86" (no 4×4 @ 100").',
        holds_l3: '• Campana sale por la azotea (ducto nuevo); ducto izq. = viejo, aparte.',
        holds_l4: '• 685 CFM aire reposición + técnicos con licencia gas/eléc.',
        scale_lbl: 'ESCALA GRÁFICA (Escala Real Uniforme X = Y)',
        tb_proj: '1231 11th Ave · Unidad 4 · Cocina',
        tb_city: 'San Francisco, CA 94122 · Sin Precios',
        tb_src: 'Datos: kitchen-west-ks4-plan-data.json · Magicplan MASTER',
        tb_title: 'Muro Oeste de Estufa y Campana (Interactivo)',
        tb_equip: 'Viking VGCC5304BSS + Zephyr ZSA-E30AS (685 CFM)',
        tb_status: 'ESTADO: SOLO MAQUETA Y PLANEACIÓN — NO CERRAR MURO',
        tb_scale: 'ESCALA: Escala Real Uniforme (scaleX = scaleY)',
        tb_datums: 'ALTURAS: Piso Terminado + Subpiso (+t)',
        tb_lang: 'Inglés Rige · Verificar medidas en obra'
      }
    }
  };

  /* ── Runtime State (strictly in-memory, ZERO browser web storage) ── */
  const params = new URLSearchParams(window.location.search);
  if (typeof I18N === 'object' && I18N && I18N.en && !I18N.ru) {
    I18N.ru = Object.assign({}, I18N.en, {
      btn_lang: 'Русский (RU)',
      measure_on_site: 'ЗАМЕРИТЬ НА МЕСТЕ',
      verify_on_site: 'ПРОВЕРИТЬ НА МЕСТЕ',
      local_preview: 'Локальный просмотр',
      pending_eod: 'Ожидает проверки',
      synced_label: 'Синхронизировано',
      off_tailnet: 'Вне Tailnet (локальный режим)',
      sketch_none: 'Нет отметки',
      sketch_ready: 'Отметка готова',
      btn_dictate: 'Голосовой ввод'
    });
  }
  const _initLangRaw = String(params.get('lang') || '').toLowerCase();
  let currentLang = _initLangRaw.startsWith('ru') ? 'ru' : (_initLangRaw.startsWith('es') ? 'es' : 'en');
  let activeView = (params.get('view') || '').toLowerCase() === 'coupled' ? 'coupled' : 'elevation';
  let datumMode = 'both'; // 'both' | 'subfloor' | 'aff'
  let state = deepClone(BASELINE_KS4_DATA);
  let apiOrigin = resolveApiOrigin(params.get('api'), DEFAULT_API_ORIGIN);
  let voiceOrigin = resolveApiOrigin(params.get('voice_api'), DEFAULT_VOICE_ORIGIN);
  let lastScaleInfo = { view: 'elevation', scaleX: 1, scaleY: 1, uniform: true };
  let tailnetState = {
    checked: false,
    online: false,
    verified: false,
    user: null,
    pendingEod: []
  };
  let hasUnsyncedLocalEdits = false;
  let lastSavedRevId = null;
  let circleMode = false;
  let isDrawing = false;
  let drawPoints = [];
  let pendingCircleNorm = null; // { cx, cy, rx, ry } in normalized [0..1] SVG viewBox space
  let speechRecognition = null;
  let speechListening = false;
  let speechTargetPinIdx = null;
  let toastTimer = null;

  const layers = {
    framing: true,
    appliances: true,
    mep: true,
    clashes: true
  };

  /* ── Helpers ──────────────────────────────────────────────────────── */
  function deepClone(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function ensureStateDefaults(target) {
    if (!target.existing_original_trim) {
      target.existing_original_trim = deepClone(BASELINE_KS4_DATA.existing_original_trim);
    } else {
      Object.keys(BASELINE_KS4_DATA.existing_original_trim).forEach((k) => {
        if (target.existing_original_trim[k] === undefined) {
          target.existing_original_trim[k] = deepClone(BASELINE_KS4_DATA.existing_original_trim[k]);
        }
      });
    }
    if (!target.options) target.options = {};
    if (!target.options.floor_condition) target.options.floor_condition = 'bare_subfloor';
    if (target.options.stud_layout !== 'one_bay' && target.options.stud_layout !== 'center_stud') {
      target.options.stud_layout = 'one_bay';
    }
    target.options.rear_trim = 'island_trim_1in';
    if (!target.takeoff_settings) {
      target.takeoff_settings = deepClone(BASELINE_KS4_DATA.takeoff_settings);
    } else {
      if (!target.takeoff_settings.south_edge_trim) target.takeoff_settings.south_edge_trim = 'ceramic_bullnose';
      if (!target.takeoff_settings.north_corner_treatment) target.takeoff_settings.north_corner_treatment = 'silicone_only_inside_90';
      if (target.takeoff_settings.selected_tile_product === undefined) target.takeoff_settings.selected_tile_product = null;
      if (target.takeoff_settings.tile_size_key === undefined) target.takeoff_settings.tile_size_key = null;
      if (!target.takeoff_settings.tile_orientation) target.takeoff_settings.tile_orientation = 'horizontal';
      if (!target.takeoff_settings.tile_pattern) target.takeoff_settings.tile_pattern = 'brick50';
      if (target.takeoff_settings.cap_ceiling === undefined) target.takeoff_settings.cap_ceiling = false;
    }
    target.flagged_clashes = deepClone(BASELINE_KS4_DATA.flagged_clashes);
    if (!Array.isArray(target.pins)) target.pins = [];
    return target;
  }

  function resolveApiOrigin(raw, fallback) {
    const def = fallback || DEFAULT_API_ORIGIN;
    if (!raw) return def;
    try {
      const parsed = new URL(raw);
      if (parsed.protocol === 'https:' || parsed.hostname === '127.0.0.1' || parsed.hostname === 'localhost') {
        return parsed.origin;
      }
    } catch (_) {
      /* ignore invalid override */
    }
    return def;
  }

  function esc(str) {
    return String(str == null ? '' : str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function gcd(a, b) {
    let x = Math.abs(a);
    let y = Math.abs(b);
    while (y) {
      const t = y;
      y = x % y;
      x = t;
    }
    return x || 1;
  }

  /* Format inches to nearest 1/16" architectural fraction (never ugly floats) */
  function toFrac16(val) {
    if (val === null || val === undefined || Number.isNaN(Number(val))) {
      return I18N[currentLang].measure_on_site;
    }
    const num = Number(val);
    const sign = num < 0 ? '-' : '';
    const abs = Math.abs(num);
    let whole = Math.floor(abs);
    let sixteenths = Math.round((abs - whole) * 16);
    if (sixteenths === 16) {
      whole += 1;
      sixteenths = 0;
    }
    if (sixteenths === 0) {
      return `${sign}${whole}"`;
    }
    const g = gcd(sixteenths, 16);
    const n = sixteenths / g;
    const d = 16 / g;
    return whole === 0 ? `${sign}${n}/${d}"` : `${sign}${whole}-${n}/${d}"`;
  }

  function formatDualHeight(affVal, tVal) {
    const sf = affVal + tVal;
    if (datumMode === 'aff') return `${toFrac16(affVal)} AFF`;
    if (datumMode === 'subfloor') return `${toFrac16(sf)} SF`;
    return `${toFrac16(affVal)} AFF (${toFrac16(sf)} SF)`;
  }

  /* Private-data firewall check (currency, bids, estimates, financing, private mail) */
  function violatesPrivateFirewall(text) {
    if (!text) return false;
    const s = String(text);
    const blockedMail = ['mail', 'google', 'com'].join('\\.');
    const blockedFinance = [['go', 'green'].join(''), ['cal', 'coast'].join('')].join('|');
    const patterns = [
      new RegExp('\\x24\\s*\\d', 'i'),
      new RegExp('\\x24\\s*[a-z]', 'i'),
      /\b(usd|dollars|dolares|dólares|pesos|mxn|price|pricing|precio|precios|costo|costos|estimate\s*#|cotizaci[oó]n|presupuesto|invoice|factura|payroll|n[oó]mina|financing|financiamiento|bid\s+amount)\b/i,
      new RegExp('\\b(' + blockedFinance + ')\\b', 'i'),
      new RegExp(blockedMail, 'i')
    ];
    return patterns.some((rx) => rx.test(s));
  }

  function showToast(msg, variant) {
    const el = document.getElementById('status-toast');
    if (!el) return;
    el.textContent = msg;
    el.className = 'status-toast' + (variant === 'error' ? ' toast-error' : variant === 'ok' ? ' toast-ok' : '');
    el.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      el.hidden = true;
    }, 4500);
  }

  function computeDerived() {
    ensureStateDefaults(state);
    const d = state.dimensions;
    const wallW = Number(d.wall_width_in.value) || 66.25;
    const ceilH = Number(d.ceiling_height_in.value) || 121.5;
    const floorCondition = state.options.floor_condition === 'finished_installed' ? 'finished_installed' : 'bare_subfloor';
    const floorInstalled = floorCondition === 'finished_installed';
    const rawFloorT = d.floor_buildup_t_in.value === null ? 0 : Number(d.floor_buildup_t_in.value);
    const floorT = floorInstalled ? 0 : rawFloorT;
    const counterH = Number(d.counter_height_in.value) || 36.0;
    const hoodA = Number(d.hood_bottom_aff_in.value) || 66.9375;
    const leftCab = Number(d.left_base_cab_in.value) || 18.0;
    const rangeW = Number(d.range_opening_in.value) || 30.0;
    const rightCab = Number(d.right_base_cab_in.value) || 18.0;
    const lowBlkMin = Number(d.lower_blocking_min_aff_in.value) || 68.0;
    const lowBlkMax = Number(d.lower_blocking_max_aff_in.value) || 86.0;
    const upBlkMin = Number(d.upper_blocking_min_aff_in.value) || 104.0;
    const leftChase = d.left_chase_width_in.value === null || d.left_chase_width_in.value === ''
      ? null
      : Number(d.left_chase_width_in.value);

    const clearance = hoodA - counterH;
    const minClear = state.appliances.range.clearance_min_in; // 30
    const maxClear = state.appliances.range.clearance_max_in; // 36
    const vikingPass = clearance >= minClear - 1e-6 && clearance <= maxClear + 1e-6;
    const vikingDelta = clearance < minClear ? minClear - clearance : (clearance > maxClear ? clearance - maxClear : 0);

    const lineB = hoodA + state.appliances.hood.line_b_offset_above_a_in; // +9-9/16"
    const clX = leftCab + rangeW / 2.0; // 33" on K-S4 baseline
    const runSum = leftCab + rangeW + rightCab;
    const scribe = wallW - runSum;

    /* Stock telescoping cover reaches Line A + 44" (spec) to + 45" (manual) */
    const coverTopSpec = hoodA + 44.0;
    const coverTopManual = hoodA + 45.0;
    const gapMin = Math.max(0, ceilH - coverTopManual);
    const gapMax = Math.max(0, ceilH - coverTopSpec);

    const antitipX = leftCab + rangeW - 22.25; // 25-3/4" from South step corner
    const w1X = leftCab / 2.0; // 9"
    const w2X = leftCab + rangeW + rightCab / 2.0; // 57"

    return {
      wallW, ceilH, floorCondition, floorInstalled, rawFloorT, floorT, counterH, hoodA, leftCab, rangeW, rightCab,
      lowBlkMin, lowBlkMax, upBlkMin, leftChase,
      clearance, minClear, maxClear, vikingPass, vikingDelta,
      lineB, clX, runSum, scribe,
      coverTopSpec, coverTopManual, gapMin, gapMax,
      antitipX, w1X, w2X
    };
  }

  /* Live Proposed Materials Takeoff (Gross Proposed Quantities ONLY — ZERO prices) */
  function computeTakeoff() {
    ensureStateDefaults(state);
    const m = computeDerived();
    const cfg = state.takeoff_settings;
    const wastePct = Math.max(0, Math.min(35, Number(cfg.waste_pct != null ? cfg.waste_pct : 15)));
    const boxSqFt = cfg.tile_box_sqft !== null && cfg.tile_box_sqft !== '' && Number(cfg.tile_box_sqft) > 0
      ? Number(cfg.tile_box_sqft)
      : null;
    const deductChimney = !!cfg.deduct_chimney;

    const tileHeightIn = Math.max(0, m.ceilH - m.counterH);
    const grossWallSqFt = (m.wallW * tileHeightIn) / 144.0;

    /* Option A tiled soffit adds 2 tiled side returns (9.5" deep × ceiling gap height) */
    /* unit4-d34.4: the selected ceiling box is painted, not tiled, so it adds no tile area (its size is still open) */
    const soffitSideSqFt = 0;

    const chimHeightIn = Math.max(0, Math.min(m.ceilH, m.coverTopSpec) - (m.hoodA + 10.75));
    const chimneyDeductSqFt = deductChimney ? (state.appliances.hood.chimney_width_in * chimHeightIn) / 144.0 : 0;

    const netTileSqFt = Math.max(0, grossWallSqFt + soffitSideSqFt - chimneyDeductSqFt);
    const grossTileSqFt = netTileSqFt * (1 + wastePct / 100.0);
    const proposedBoxes = boxSqFt ? Math.ceil(grossTileSqFt / boxSqFt) : null;

    /* 1/2" drywall (0.50") meets 1/2" HardieBacker 500 (0.42") with NO stud shims (~1/16" feather/skim at transition only) */
    const backerNetSqFt = grossWallSqFt;
    const backerGrossSqFt = backerNetSqFt * 1.10;
    const backerSheets = Math.max(1, Math.ceil(backerGrossSqFt / 15.0));

    /* Solid wood blocking (2x10 / 2x8 lumber courses or 3/4" structural ply) */
    const lowerBandW = Math.min(m.wallW, 46.0);
    const lowerBandH = Math.max(0, m.lowBlkMax - m.lowBlkMin);
    const lowerCourses = Math.max(1, Math.ceil(lowerBandH / 9.25));
    const lowerLF = (lowerBandW * lowerCourses) / 12.0;

    const upperBandW = Math.min(m.wallW, 30.0);
    const upperBandH = Math.max(0, m.ceilH - m.upBlkMin);
    const upperCourses = Math.max(1, Math.ceil(upperBandH / 9.25));
    const upperLF = (Math.max(0, upperBandW - 9.0) * upperCourses) / 12.0; // leaves 8"-10" duct bay clear
    const blockingTotalLF = Math.ceil((lowerLF + upperLF) * 1.15);
    const blocking8ftSticks = Math.max(1, Math.ceil(blockingTotalLF / 8.0));

    /* Lower drywall + primer/adjacent wall paint coverage (1 gal ≈ 350 sq ft) */
    const lowerDrywallSqFt = (m.wallW * m.counterH) / 144.0;
    const paintGallonsMin = Math.max(1, Math.ceil((lowerDrywallSqFt * 2) / 350.0));

    /* Zero-Metal South Edge Trim Calculation (North 90° inside corner = silicone only; ZERO metal / NO Schluter / NO 45° miter) */
    const allowedEdgeKeys = ['ceramic_bullnose', 'ceramic_pencil', 'painted_wood_trim', 'glazed_edge_tile'];
    const southEdgeKey = allowedEdgeKeys.includes(cfg.south_edge_trim) ? cfg.south_edge_trim : 'ceramic_bullnose';
    const capCeiling = !!cfg.cap_ceiling;
    const edgeHeightIn = tileHeightIn + (capCeiling ? m.wallW : 0);
    const edgeNetLF = Number((edgeHeightIn / 12.0).toFixed(2));
    const edgeGrossLF = Math.ceil(edgeNetLF * (1 + wastePct / 100.0));
    const prod = cfg.selected_tile_product || null;
    const matchTrimArr = prod && Array.isArray(prod.matching_trim_parts) ? prod.matching_trim_parts : [];
    const bullMatch = matchTrimArr.find((p) => /bullnose/i.test(`${p.type || ''} ${p.name || ''}`) && Number(p.length_in) > 0);
    /* A selected product's bullnose count uses only its own listed matching part or bullnose length. If that length is not
       established, or bullnose is listed as not available, the count is unresolved. With no selected product the 8" piece is a stated assumption. */
    const bullLenIn = prod
      ? (prod.bullnose_available === false ? null : ((bullMatch && Number(bullMatch.length_in)) || (Number(prod.bullnose_length_in) > 0 ? Number(prod.bullnose_length_in) : null)))
      : 8.0;
    const bullAssumed = !prod;
    const bullWhyEn = prod && prod.bullnose_available === false ? 'bullnose listed as not available for this tile' : 'matching bullnose length not listed';
    const bullWhyEs = prod && prod.bullnose_available === false ? 'bullnose listado como no disponible para este azulejo' : 'largo del bullnose no listado';
    const bullNetPcs = bullLenIn ? Math.max(1, Math.ceil(edgeHeightIn / bullLenIn)) : null;
    const bullGrossPcs = bullNetPcs ? Math.ceil(bullNetPcs * (1 + wastePct / 100.0)) : null;
    const pencilSticks12 = Math.max(1, Math.ceil(edgeGrossLF));
    const capSuffixEn = capCeiling ? ' (incl. ceiling cap)' : '';
    const capSuffixEs = capCeiling ? ' (incl. remate techo)' : '';
    let southEdgeLabelEn = 'Ceramic Bullnose';
    let southEdgeLabelEs = 'Bullnose Cerámico';
    let southEdgeQtyEn = bullGrossPcs ? `${bullGrossPcs} pcs (${bullLenIn}" ea${bullAssumed ? ', assumed' : ''} · ${edgeNetLF} LF net${capSuffixEn})` : `count unresolved: ${bullWhyEn} (${edgeNetLF} LF net${capSuffixEn})`;
    let southEdgeQtyEs = bullGrossPcs ? `${bullGrossPcs} pzas (${bullLenIn}" c/u${bullAssumed ? ', supuesto' : ''} · ${edgeNetLF} LF neto${capSuffixEs})` : `cantidad sin resolver: ${bullWhyEs} (${edgeNetLF} LF neto${capSuffixEs})`;
    if (southEdgeKey === 'ceramic_pencil') {
      southEdgeLabelEn = 'Ceramic Pencil / Quarter-Round';
      southEdgeLabelEs = 'Lápiz / Cuarto de Redondo Cerámico';
      southEdgeQtyEn = `${edgeGrossLF} LF (${pencilSticks12} × 12" sticks${capSuffixEn})`;
      southEdgeQtyEs = `${edgeGrossLF} LF (${pencilSticks12} piezas 12"${capSuffixEs})`;
    } else if (southEdgeKey === 'painted_wood_trim') {
      southEdgeLabelEn = 'Painted Edwardian Wood Trim';
      southEdgeLabelEs = 'Moldura de Madera Pintada Edwardian';
      southEdgeQtyEn = `${edgeGrossLF} LF painted wood casing/stop${capSuffixEn} (separate from original trim)`;
      southEdgeQtyEs = `${edgeGrossLF} LF moldura madera pintada${capSuffixEs} (aparte de moldura original)`;
    } else if (southEdgeKey === 'glazed_edge_tile') {
      southEdgeLabelEn = 'Factory Glazed-Edge Tile';
      southEdgeLabelEs = 'Azulejo con Borde Esmaltado de Fábrica';
      southEdgeQtyEn = `0 trim sticks — verify glazed-edge end tiles (${edgeNetLF} LF edge${capSuffixEn})`;
      southEdgeQtyEs = `0 molduras extra — confirmar azulejos borde esmaltado (${edgeNetLF} LF${capSuffixEs})`;
    }

    return {
      waste_pct: wastePct,
      tile_box_sqft: boxSqFt,
      deduct_chimney: deductChimney,
      floor_condition: m.floorCondition,
      effective_floor_t_in: m.floorT,
      tile_net_sqft: Number(netTileSqFt.toFixed(2)),
      tile_gross_sqft: Number(grossTileSqFt.toFixed(2)),
      tile_soffit_extra_sqft: Number(soffitSideSqFt.toFixed(2)),
      tile_chimney_deduct_sqft: Number(chimneyDeductSqFt.toFixed(2)),
      tile_boxes_proposed: proposedBoxes,
      backer_net_sqft: Number(backerNetSqFt.toFixed(2)),
      backer_gross_sqft: Number(backerGrossSqFt.toFixed(2)),
      backer_sheets_3x5: backerSheets,
      drywall_thickness_in: 0.5,
      seam_transition_note: '1/2" drywall (0.50") meets 1/2" HardieBacker 500 (0.42") — NO stud shims (~1/16" feather/skim at seam only)',
      blocking_total_lf: blockingTotalLF,
      blocking_8ft_sticks: blocking8ftSticks,
      lower_drywall_sqft: Number(lowerDrywallSqFt.toFixed(2)),
      primer_paint_gallons_min: paintGallonsMin,
      zero_metal_enforced: true,
      north_corner_treatment: 'silicone_only_inside_90',
      north_corner_silicone_tubes: 1,
      south_edge_trim: southEdgeKey,
      south_edge_label_en: southEdgeLabelEn,
      south_edge_label_es: southEdgeLabelEs,
      south_edge_lf_net: edgeNetLF,
      south_edge_lf_gross: edgeGrossLF,
      south_edge_bullnose_pcs: bullGrossPcs,
      south_edge_qty_en: southEdgeQtyEn,
      south_edge_qty_es: southEdgeQtyEs,
      selected_tile_product: prod ? {
        name: prod.name || '',
        brand: prod.brand || '',
        sku: prod.sku || '',
        width_in: prod.width_in != null ? Number(prod.width_in) : null,
        height_in: prod.height_in != null ? Number(prod.height_in) : null,
        thickness_in: prod.thickness_in != null ? Number(prod.thickness_in) : null,
        sqft_per_box: prod.sqft_per_box != null ? Number(prod.sqft_per_box) : null,
        bullnose_available: prod.bullnose_available === true ? true : (prod.bullnose_available === false ? false : null),
        bullnose_length_in: prod.bullnose_length_in != null ? Number(prod.bullnose_length_in) : null,
        glazed_edge_available: prod.glazed_edge_available === true ? true : (prod.glazed_edge_available === false ? false : null),
        recommended_pattern: prod.recommended_pattern || null
      } : null
    };
  }

  function computeRevisionStamp() {
    const tr = I18N[currentLang];
    const rev = lastSavedRevId || state.base_rev || 'rev-20261120-001';
    if (hasUnsyncedLocalEdits) {
      return `${rev} · ${tr.not_yet_synced}`;
    }
    if ((tailnetState.pendingEod && tailnetState.pendingEod.length > 0) || (state.field_overrides && state.field_overrides.length > 0)) {
      return `${rev} · ${tr.pending_eod_stamp}`;
    }
    return `${rev} · ${tr.synced_stamp}`;
  }

  /* ── Anti-Collision Vertical Tick Layout ──────────────────────────── */
  function spreadTicks(ticks, minGap) {
    const sorted = ticks.slice().sort((a, b) => a.trueY - b.trueY);
    for (let i = 0; i < sorted.length; i++) {
      sorted[i].labelY = sorted[i].trueY;
    }
    for (let i = 1; i < sorted.length; i++) {
      if (sorted[i].labelY - sorted[i - 1].labelY < minGap) {
        sorted[i].labelY = sorted[i - 1].labelY + minGap;
      }
    }
    // Pull back gently if last tick pushed past floor + 10
    for (let i = sorted.length - 2; i >= 0; i--) {
      if (sorted[i + 1].labelY - sorted[i].labelY < minGap) {
        sorted[i].labelY = sorted[i + 1].labelY - minGap;
      }
    }
    return sorted;
  }

  /* ── Shared Attached Comment Callouts Layer (SVG Leader Lines) ────── */
  function buildPinsSvg() {
    const pins = state.pins || [];
    if (!pins.length) return '';
    return pins.map((pin, idx) => {
      const px = (pin.cx || 0.35) * 920;
      const py = (pin.cy || 0.45) * 1120;
      const rx = Math.max(14, (pin.rx || 0.03) * 920);
      const ry = Math.max(14, (pin.ry || 0.025) * 1120);
      const isQuestion = pin.mode === 'ask_question' || pin.intent === 'ask_question';
      const pinColor = pin.intent === 'flag_problem' ? '#b91c1c' : isQuestion ? '#15539e' : '#b45309';
      const badgeX = px + rx * 0.72;
      const badgeY = py - ry * 0.72;
      const cardX = 524;
      const cardY = Math.min(812, 744 + idx * 36);
      const snippet = String(pin.note || (currentLang === 'es' ? 'Comentario adjunto' : 'Attached comment')).slice(0, 44);
      const statusTxt = pin.agent_status === 'answered'
        ? (currentLang === 'es' ? 'Respondido' : 'Answered')
        : pin.agent_status === 'sent_applied'
          ? (currentLang === 'es' ? 'Enviado' : 'Sent')
          : (currentLang === 'es' ? 'Local' : 'Local');
      return `
        <g class="ks4-pin" data-pin-idx="${idx}" data-elem="attached-pin-${idx}">
          <ellipse cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" rx="${rx.toFixed(1)}" ry="${ry.toFixed(1)}"
                   fill="${pinColor}" fill-opacity="0.10" stroke="${pinColor}" stroke-width="2.4" stroke-dasharray="5,3"/>
          <polyline class="pin-leader" points="${badgeX.toFixed(1)},${badgeY.toFixed(1)} ${(cardX - 18).toFixed(1)},${(cardY + 13).toFixed(1)} ${cardX.toFixed(1)},${(cardY + 13).toFixed(1)}"
                    fill="none" stroke="${pinColor}" stroke-width="1.5" stroke-dasharray="4,2"/>
          <circle cx="${cardX.toFixed(1)}" cy="${(cardY + 13).toFixed(1)}" r="3.2" fill="${pinColor}"/>
          <circle cx="${badgeX.toFixed(1)}" cy="${badgeY.toFixed(1)}" r="10" fill="${pinColor}"/>
          <text x="${badgeX.toFixed(1)}" y="${(badgeY + 3.5).toFixed(1)}" font-size="9" text-anchor="middle" font-weight="700" fill="#ffffff">${idx + 1}</text>
          <rect x="${cardX.toFixed(1)}" y="${cardY.toFixed(1)}" width="362" height="27" rx="3" fill="#ffffff" fill-opacity="0.97" stroke="${pinColor}" stroke-width="1.2"/>
          <text x="${(cardX + 8).toFixed(1)}" y="${(cardY + 11.5).toFixed(1)}" font-size="7.4" font-weight="700" fill="${pinColor}">#${idx + 1} · ${esc(pin.author || 'Field')} [${esc(statusTxt)}]</text>
          <text x="${(cardX + 8).toFixed(1)}" y="${(cardY + 22.5).toFixed(1)}" font-size="7.2" fill="#10202b">${esc(snippet)}</text>
        </g>`;
    }).join('');
  }

  /* ── Coupled Corners & Floor Plan Tab (Strict Uniform scaleX === scaleY) ── */
  function renderCoupledSvg(svgEl, m, tk, tr, S, d) {
    const isEs = currentLang === 'es';
    const stamp = computeRevisionStamp();
    /* Uniform single pixels-per-inch scale for 147" x 126" kitchen polygon */
    const planScale = 2.65;
    lastScaleInfo = { view: 'coupled', scaleX: planScale, scaleY: planScale, uniform: true };

    const ox = 72;
    const oy = 186;
    const px = (xIn) => ox + xIn * planScale;
    const py = (yIn) => oy + yIn * planScale;
    const passColor = m.vikingPass ? '#2f4f42' : '#b91c1c';
    const passBg = m.vikingPass ? '#e6efe9' : '#fef2f2';

    /* West Wall runs along x = 31.5 from y = 66.25 (South Step 0") northward to y = 66.25 - m.wallW */
    const westTopY = 66.25 - m.wallW;
    const cabDepth = 24.0;
    const rangeDepth = 28.0625;
    const hoodDepth = 19.4375;
    const wRunStart = 66.25; // South step corner = 0"
    const wCab1End = wRunStart - m.leftCab;
    const wRangeEnd = wCab1End - m.rangeW;
    const wCab2End = wRangeEnd - m.rightCab;
    const wClY = wRunStart - m.clX;

    /* Walk clearance past West range run to South countertop overhang (24" base + 1.5" overhang = 25.5") */
    const southCounterFrontY = 126.0 - 25.5;
    const walkToSouthCounterIn = Math.max(0, southCounterFrontY - 66.25);

    /* Left Chase on West Wall in Plan (provisional dashed when null) */
    let chasePlanSvg = '';
    if (layers.clashes) {
      const chaseW = m.leftChase === null ? 5.5 : m.leftChase;
      const isProv = m.leftChase === null;
      if (chaseW > 0) {
        chasePlanSvg = `
          <rect data-elem="left-chase" x="${px(31.5).toFixed(2)}" y="${py(wRunStart - chaseW).toFixed(2)}"
                width="${(8.0 * planScale).toFixed(2)}" height="${(chaseW * planScale).toFixed(2)}"
                fill="url(#amberHatch)" fill-opacity="0.45" stroke="${isProv ? '#d97706' : '#b45309'}"
                stroke-width="1.5" ${isProv ? 'stroke-dasharray="4,3"' : ''}/>
          <text x="${(px(31.5) + 26).toFixed(2)}" y="${py(wRunStart - chaseW / 2).toFixed(2)}" font-size="6.8" font-weight="700" fill="#92400e">
            ${esc(isProv ? S.left_chase_prov : `${S.left_chase_val}: ${toFrac16(chaseW)}`)}
          </text>`;
      }
    }

    const ftPx = 12 * planScale;
    const barX = 526;
    const barY = 918;
    const pinsMarkup = buildPinsSvg();

    svgEl.innerHTML = `
      <defs>
        <pattern id="amberHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
          <line x1="0" y1="0" x2="0" y2="8" stroke="#d97706" stroke-width="1.1"/>
        </pattern>
      </defs>

      <rect x="10" y="10" width="900" height="1100" fill="#ffffff" stroke="#10202b" stroke-width="1.8"/>
      <rect x="10" y="10" width="900" height="54" fill="#f8fafc" stroke="#10202b" stroke-width="1.4"/>
      <text x="24" y="32" font-size="13.2" font-weight="700" fill="#10202b">${esc(S.sheet_title_coupled)}</text>
      <text x="24" y="49" font-size="8.6" fill="#4b5c69">${esc(S.sheet_sub)}</text>

      <rect x="606" y="18" width="290" height="38" rx="4" fill="${passBg}" stroke="${passColor}" stroke-width="1.3"/>
      <text x="751" y="33" font-size="9.5" text-anchor="middle" font-weight="700" fill="${passColor}">${esc(m.vikingPass ? S.pass_badge : S.fail_badge)} · ${esc(toFrac16(m.clearance))}</text>
      <text x="751" y="47" font-size="7.6" text-anchor="middle" fill="#334155">${esc(stamp)}</text>

      <!-- True-Scale Kitchen Polygon (147" x 126" with 31.5" x 59.75" SW Recess) -->
      <polygon data-elem="coupled-room-poly"
               points="${px(31.5).toFixed(2)},${py(westTopY).toFixed(2)} ${px(147).toFixed(2)},${py(westTopY).toFixed(2)} ${px(147).toFixed(2)},${py(126).toFixed(2)} ${px(0).toFixed(2)},${py(126).toFixed(2)} ${px(0).toFixed(2)},${py(66.25).toFixed(2)} ${px(31.5).toFixed(2)},${py(66.25).toFixed(2)}"
               fill="#fbfdfb" stroke="#10202b" stroke-width="2.4"/>

      <!-- Highlight Active West Range Wall -->
      <line data-elem="coupled-west-run" x1="${px(31.5).toFixed(2)}" y1="${py(westTopY).toFixed(2)}" x2="${px(31.5).toFixed(2)}" y2="${py(66.25).toFixed(2)}" stroke="#15539e" stroke-width="5.5"/>
      <circle cx="${px(31.5).toFixed(2)}" cy="${py(66.25).toFixed(2)}" r="4.5" fill="#b91c1c"/>
      <text x="${(px(31.5) - 6).toFixed(2)}" y="${(py(66.25) - 7).toFixed(2)}" font-size="7.2" text-anchor="end" font-weight="700" fill="#b91c1c">${isEs ? 'Esq. Sur 0"' : 'South Step 0"'}</text>

      <!-- Coupled West Wall Base Cabinets (24" deep) + Viking Range (28-1/16" nose) + Overhead Zephyr (19-7/16" deep) -->
      <rect data-elem="left-cab" x="${px(31.5).toFixed(2)}" y="${py(wCab1End).toFixed(2)}" width="${(cabDepth * planScale).toFixed(2)}" height="${(m.leftCab * planScale).toFixed(2)}" fill="#e6efe9" stroke="#2f4f42" stroke-width="1.6"/>
      <text x="${px(31.5 + 12).toFixed(2)}" y="${py((wRunStart + wCab1End) / 2 + 2).toFixed(2)}" font-size="7.4" text-anchor="middle" font-weight="700" fill="#2f4f42">${esc(toFrac16(m.leftCab))}×24"</text>

      <rect data-elem="range-bay" x="${px(31.5).toFixed(2)}" y="${py(wRangeEnd).toFixed(2)}" width="${(rangeDepth * planScale).toFixed(2)}" height="${(m.rangeW * planScale).toFixed(2)}" fill="#f1f5f9" stroke="#10202b" stroke-width="1.9"/>
      <text x="${px(31.5 + rangeDepth / 2).toFixed(2)}" y="${py((wCab1End + wRangeEnd) / 2 - 2).toFixed(2)}" font-size="7.6" text-anchor="middle" font-weight="700" fill="#10202b">${m.rangeW === 30 ? 'VIKING 30"' : esc(toFrac16(m.rangeW)) + ' RANGE'}</text>
      <text x="${px(31.5 + rangeDepth / 2).toFixed(2)}" y="${py((wCab1End + wRangeEnd) / 2 + 8).toFixed(2)}" font-size="6.5" text-anchor="middle" fill="#475569">28-1/16" D</text>

      <rect data-elem="right-cab" x="${px(31.5).toFixed(2)}" y="${py(wCab2End).toFixed(2)}" width="${(cabDepth * planScale).toFixed(2)}" height="${(m.rightCab * planScale).toFixed(2)}" fill="#e6efe9" stroke="#2f4f42" stroke-width="1.6"/>
      <text x="${px(31.5 + 12).toFixed(2)}" y="${py((wRangeEnd + wCab2End) / 2 + 2).toFixed(2)}" font-size="7.4" text-anchor="middle" font-weight="700" fill="#2f4f42">${esc(toFrac16(m.rightCab))}×24"</text>

      <!-- Overhead Zephyr Hood footprint (dashed, 19-7/16" deep — NO UPPERS) -->
      <rect data-elem="hood-canopy" x="${px(31.5).toFixed(2)}" y="${py(wClY - ((Number(state.appliances.hood.width_in) || 29.875) / 2)).toFixed(2)}" width="${(hoodDepth * planScale).toFixed(2)}" height="${(((Number(state.appliances.hood.width_in) || 29.875)) * planScale).toFixed(2)}"
            fill="none" stroke="#15539e" stroke-width="1.3" stroke-dasharray="4,3"/>
      <line x1="${px(22).toFixed(2)}" y1="${py(wClY).toFixed(2)}" x2="${px(66).toFixed(2)}" y2="${py(wClY).toFixed(2)}" stroke="#15539e" stroke-width="1" stroke-dasharray="6,2,2,2"/>
      <text x="${px(68).toFixed(2)}" y="${(py(wClY) + 3).toFixed(2)}" font-size="7.2" font-weight="700" fill="#15539e">C/L ${esc(toFrac16(m.clX))} (${isEs ? 'SIN ALTOS' : 'NO UPPERS'})</text>

      ${chasePlanSvg}

      <!-- Coupled South L-Run & East Fridge Context (24" deep base + 1.5" counter overhang + 12" optional East uppers dashed) -->
      <polygon points="${px(111).toFixed(2)},${py(126).toFixed(2)} ${px(147).toFixed(2)},${py(126).toFixed(2)} ${px(147).toFixed(2)},${py(90).toFixed(2)} ${px(123).toFixed(2)},${py(90).toFixed(2)} ${px(123).toFixed(2)},${py(102).toFixed(2)} ${px(111).toFixed(2)},${py(102).toFixed(2)}"
               fill="#eef2f6" stroke="#64748b" stroke-width="1.2"/>
      <rect x="${px(96).toFixed(2)}" y="${py(102).toFixed(2)}" width="${(15 * planScale).toFixed(2)}" height="${(24 * planScale).toFixed(2)}" fill="#eef2f6" stroke="#64748b" stroke-width="1.1"/>
      <rect x="${px(72).toFixed(2)}" y="${py(102).toFixed(2)}" width="${(24 * planScale).toFixed(2)}" height="${(24 * planScale).toFixed(2)}" fill="#ffffff" stroke="#64748b" stroke-width="1.1"/>
      <rect x="${px(42).toFixed(2)}" y="${py(102).toFixed(2)}" width="${(30 * planScale).toFixed(2)}" height="${(24 * planScale).toFixed(2)}" fill="#eef2f6" stroke="#64748b" stroke-width="1.1"/>
      <rect x="${px(35).toFixed(2)}" y="${py(102).toFixed(2)}" width="${(7 * planScale).toFixed(2)}" height="${(24 * planScale).toFixed(2)}" fill="#fffbeb" stroke="#d97706" stroke-width="1.1" stroke-dasharray="3,2"/>
      <text x="${px(84).toFixed(2)}" y="${py(116).toFixed(2)}" font-size="7.2" text-anchor="middle" fill="#475569">${isEs ? 'Tramo Sur (Tarja/Lavavajillas)' : 'South Run (Sink / DW)'}</text>

      <!-- East Fridge & Drawer Context + 12" optional uppers -->
      <rect x="${px(123).toFixed(2)}" y="${py(66).toFixed(2)}" width="${(24 * planScale).toFixed(2)}" height="${(24 * planScale).toFixed(2)}" fill="#eef2f6" stroke="#64748b" stroke-width="1.1"/>
      <rect x="${px(147 - 26.5625).toFixed(2)}" y="${py(38).toFixed(2)}" width="${(26.5625 * planScale).toFixed(2)}" height="${(28 * planScale).toFixed(2)}" fill="#ffffff" stroke="#64748b" stroke-width="1.3"/>
      <text x="${px(134).toFixed(2)}" y="${py(53).toFixed(2)}" font-size="6.8" text-anchor="middle" fill="#334155">HAIER</text>
      <rect x="${px(135).toFixed(2)}" y="${py(66).toFixed(2)}" width="${(12 * planScale).toFixed(2)}" height="${(60 * planScale).toFixed(2)}" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4,3"/>

      <!-- Coupled Walkway Clear Check between West Step Corner and South Countertop Overhang -->
      <line x1="${px(44).toFixed(2)}" y1="${py(66.25).toFixed(2)}" x2="${px(44).toFixed(2)}" y2="${py(southCounterFrontY).toFixed(2)}" stroke="#b91c1c" stroke-width="1.3"/>
      <rect x="${(px(44) + 5).toFixed(2)}" y="${(py((66.25 + southCounterFrontY) / 2) - 8).toFixed(2)}" width="136" height="16" rx="2" fill="#fef2f2" stroke="#b91c1c" stroke-width="0.9"/>
      <text x="${(px(44) + 73).toFixed(2)}" y="${(py((66.25 + southCounterFrontY) / 2) + 3).toFixed(2)}" font-size="7.1" text-anchor="middle" font-weight="700" fill="#b91c1c">${esc(toFrac16(walkToSouthCounterIn))} ${isEs ? 'paso libre (c/ vuelo)' : 'clear walk (w/ overhang)'}</text>

      <!-- Wall Labels & Overall True-Scale Dimensions -->
      <text x="${px(89).toFixed(2)}" y="${(py(westTopY) - 10).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700" fill="#10202b">${isEs ? 'MURO NORTE (Abierto · 115-1/2")' : 'NORTH WALL (Open · 115-1/2")'}</text>
      <text x="${px(73.5).toFixed(2)}" y="${(py(126) + 20).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700" fill="#10202b">${isEs ? 'MURO SUR (147" interior · Tarja y Ventana)' : 'SOUTH WALL (147" inside · Sink & Window)'}</text>
      <text x="${(px(31.5) - 12).toFixed(2)}" y="${py(westTopY + m.wallW / 2).toFixed(2)}" font-size="8.2" text-anchor="middle" font-weight="700" fill="#15539e" transform="rotate(-90 ${(px(31.5) - 12).toFixed(1)},${py(westTopY + m.wallW / 2).toFixed(1)})">${isEs ? 'MURO OESTE' : 'WEST WALL'}: ${esc(toFrac16(m.wallW))}</text>

      <!-- Right Column: Compass + Coupled Corner Notes + Takeoff Summary -->
      <rect x="514" y="76" width="382" height="178" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.1"/>
      <text x="526" y="96" font-size="9.2" font-weight="700" fill="#10202b">${isEs ? 'BRÚJULA Y ESQUINAS COMPARTIDAS (scaleX = scaleY)' : 'COMPASS & COUPLED CORNERS (scaleX = scaleY)'}</text>
      <g transform="translate(816, 154)">
        <circle cx="0" cy="0" r="36" fill="#ffffff" stroke="#334155" stroke-width="1.2"/>
        <polygon points="0,-28 6,-6 0,-11 -6,-6" fill="#10202b"/>
        <polygon points="0,28 6,6 0,11 -6,6" fill="#94a3b8"/>
        <polygon points="28,0 6,6 11,0 6,-6" fill="#94a3b8"/>
        <polygon points="-28,0 -6,6 -11,0 -6,-6" fill="#15539e"/>
        <text x="0" y="-39" font-size="9.5" text-anchor="middle" font-weight="700" fill="#10202b">N</text>
        <text x="0" y="47" font-size="8.5" text-anchor="middle" font-weight="700" fill="#475569">S</text>
        <text x="44" y="3" font-size="8.5" text-anchor="middle" font-weight="700" fill="#475569">E</text>
        <rect x="-56" y="-8" width="16" height="15" rx="2" fill="#15539e"/>
        <text x="-48" y="3" font-size="8.5" text-anchor="middle" font-weight="700" fill="#ffffff">W</text>
      </g>
      <text x="526" y="122" font-size="8.0" font-weight="700" fill="#15539e">• ${isEs ? 'Esquina Sur Escalonada = 0" Muro Oeste' : 'South Step Corner = 0" West Wall Origin'}</text>
      <text x="526" y="140" font-size="7.7" fill="#334155">• ${isEs ? 'Gabinetes bajos: 24" prof. · Estufa Viking: 28-1/16"' : 'Base cabinets: 24" deep · Viking range: 28-1/16" nose'}</text>
      <text x="526" y="158" font-size="7.7" fill="#334155">• ${isEs ? 'Campana Zephyr: 19-7/16" prof. · SIN gabinetes altos' : 'Zephyr hood: 19-7/16" deep · NO wall uppers'}</text>
      <text x="526" y="176" font-size="7.7" fill="#334155">• ${isEs ? 'Paso libre a cubierta sur:' : 'Clear walk to South counter:'} ${esc(toFrac16(walkToSouthCounterIn))}</text>
      <text x="526" y="198" font-size="7.7" font-weight="700" fill="#2f4f42">• ${isEs ? 'Ver Planta Completa de Cocina para editar Tramo Sur/Este' : 'Open Full Kitchen Floor Plan to edit South/East runs'}</text>

      <!-- Live Materials Takeoff Summary Box -->
      <rect x="514" y="268" width="382" height="176" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.1"/>
      <rect x="514" y="268" width="382" height="22" rx="4" fill="#e8f1fb"/>
      <text x="526" y="283" font-size="8.8" font-weight="700" fill="#15539e">${esc(S.callouts_title)} (${isEs ? 'SIN PRECIOS' : 'ZERO PRICES'})</text>
      <text x="526" y="308" font-size="8.2" font-weight="700" fill="#10202b">${isEs ? 'Azulejo Muro Estufa' : 'Statement Wall Tile'}: ${tk.tile_net_sqft} net → ${tk.tile_gross_sqft} sq ft (+${tk.waste_pct}%)</text>
      <text x="526" y="326" font-size="7.8" fill="#334155">HardieBacker 0.42" (3'×5'): ${tk.backer_sheets_3x5} ${isEs ? 'hojas' : 'sheets'} · ${isEs ? 'Tablaroca 1/2" (~1/16" pasta, sin calzas)' : '1/2" drywall (~1/16" skim, NO shims)'}</text>
      <text x="526" y="344" font-size="8.0" fill="#334155">${isEs ? 'Refuerzo Madera' : 'Solid Wood Blocking'}: ${tk.blocking_total_lf} LF (${tk.blocking_8ft_sticks} × 8' ${isEs ? 'piezas' : 'pcs'})</text>
      <text x="526" y="362" font-size="8.0" fill="#334155">${isEs ? 'Moldura Original' : 'Existing Original Trim'}: ${isEs ? 'Zoclo' : 'Base'} ${esc(toFrac16(state.existing_original_trim.baseboard_height_in.value))} · ${isEs ? 'Riel' : 'Rail'} ${esc(toFrac16(state.existing_original_trim.high_picture_rail_height_in.value))}</text>
      <text x="526" y="388" font-size="7.5" font-weight="700" fill="#92400e">${esc(tr.takeoff_notice)}</text>

      <!-- Bar Scale -->
      <text x="${barX}" y="${barY - 14}" font-size="8.2" font-weight="700" fill="#10202b">${esc(S.scale_lbl)}</text>
      <rect x="${barX}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#10202b" stroke="#10202b"/>
      <rect x="${(barX + ftPx).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#ffffff" stroke="#10202b"/>
      <rect x="${(barX + ftPx * 2).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#10202b" stroke="#10202b"/>
      <rect x="${(barX + ftPx * 3).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#ffffff" stroke="#10202b"/>
      <text x="${barX}" y="${barY + 14}" font-size="8.0" text-anchor="middle">0'</text>
      <text x="${(barX + ftPx).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">1'</text>
      <text x="${(barX + ftPx * 2).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">2'</text>
      <text x="${(barX + ftPx * 3).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">3'</text>
      <text x="${(barX + ftPx * 4).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">4'</text>

      <!-- Title Block -->
      <rect x="16" y="962" width="888" height="138" fill="#f8fafc" stroke="#10202b" stroke-width="1.4"/>
      <line x1="316" y1="962" x2="316" y2="1100" stroke="#10202b" stroke-width="1.1"/>
      <line x1="654" y1="962" x2="654" y2="1100" stroke="#10202b" stroke-width="1.1"/>
      <text x="28" y="988" font-size="11.2" font-weight="700" fill="#10202b">${esc(S.tb_proj)}</text>
      <text x="28" y="1008" font-size="9.0" fill="#334155">${esc(S.tb_city)}</text>
      <text x="28" y="1032" font-size="7.8" fill="#4b5c69">${esc(S.tb_src)}</text>
      <text x="28" y="1056" font-size="7.6" fill="#4b5c69">${isEs ? 'Vista Acoplada: Planta + Esquinas Sur/Norte' : 'Coupled View: Floor Plan + South/North Corners'}</text>
      <text x="330" y="990" font-size="12.0" font-weight="700" fill="#15539e">${esc(S.tb_title)}</text>
      <text x="330" y="1010" font-size="8.8" fill="#10202b">${esc(S.tb_equip)}</text>
      <text x="330" y="1034" font-size="8.5" font-weight="700" fill="#b91c1c">${esc(S.tb_status)}</text>
      <rect x="330" y="1050" width="310" height="34" rx="3" fill="${hasUnsyncedLocalEdits ? '#fffbeb' : '#e8f1fb'}" stroke="${hasUnsyncedLocalEdits ? '#d97706' : '#15539e'}" stroke-width="1"/>
      <text x="340" y="1064" font-size="7.6" font-weight="700" fill="#10202b">${isEs ? 'SELLO DE REVISIÓN:' : 'REVISION STAMP:'}</text>
      <text x="340" y="1077" font-size="8.0" font-weight="700" fill="${hasUnsyncedLocalEdits ? '#b45309' : '#15539e'}">${esc(stamp)}</text>
      <text x="668" y="990" font-size="9.2" font-weight="700" fill="#10202b">${esc(S.tb_scale)}</text>
      <text x="668" y="1012" font-size="8.4" fill="#334155">${esc(S.tb_datums)}</text>
      <text x="668" y="1034" font-size="8.4" fill="#334155">${isEs ? 'Espesor piso t' : 'Floor t'} = ${esc(toFrac16(m.floorT))}</text>
      <text x="668" y="1058" font-size="8.0" font-weight="700" fill="#10202b">${esc(S.tb_lang)}</text>

      <g id="ks4-pins-layer">${pinsMarkup}</g>
    `;
    syncCanvasSize();
  }

  /* ── Parametric SVG Renderer (viewBox 0 0 920 1120) ───────────────── */
  function renderSvg() {
    const svgEl = document.getElementById('ks4-svg');
    if (!svgEl) return;

    ensureStateDefaults(state);
    const m = computeDerived();
    const tk = computeTakeoff();
    const tr = I18N[currentLang];
    const S = tr.svg;
    const d = state.dimensions;
    const trim = state.existing_original_trim;

    if (activeView === 'coupled') {
      renderCoupledSvg(svgEl, m, tk, tr, S, d);
      return;
    }

    const ox = 152;
    const fy = 830;
    /* Strict Uniform True Scale: ONE scalar pxPerIn for both X and Y (scaleX === scaleY) */
    const pxPerIn = Math.min(332 / Math.max(m.wallW, 48), 614 / Math.max(m.ceilH, 84));
    lastScaleInfo = { view: 'elevation', scaleX: pxPerIn, scaleY: pxPerIn, uniform: true };
    const sx = (inches) => ox + inches * pxPerIn;
    const sy = (affIn) => fy - affIn * pxPerIn;

    const wTot = m.wallW * pxPerIn;
    const x0 = ox;
    const xEnd = ox + wTot;
    const x1 = sx(m.leftCab);
    const x2 = sx(m.leftCab + m.rangeW);
    const x3 = sx(m.leftCab + m.rangeW + m.rightCab);
    const xCl = sx(m.clX);

    const yCeil = sy(m.ceilH);
    const yCtr = sy(m.counterH);
    const yTrim = sy(m.counterH + 0.375);
    const yMin66 = sy(m.counterH + m.minClear);
    const yMax72 = sy(m.counterH + m.maxClear);
    const yFail64 = sy(m.counterH + 28.0);
    const yHoodBot = sy(m.hoodA);
    const yHoodTop = sy(m.hoodA + 10.75);
    const yLineB = sy(m.lineB);
    const yCoverTop = Math.max(yCeil, sy(m.coverTopSpec));
    const yLowBlkTop = sy(m.lowBlkMax);
    const yLowBlkBot = sy(m.lowBlkMin);
    const yUpBlkBot = sy(m.upBlkMin);
    const yUtilTop = sy(4.9375);
    const yUtilBot = sy(0.5625);

    /* Existing Original Trim reference heights (physically move on edit) */
    const railH = trim.high_picture_rail_height_in.value !== null ? Number(trim.high_picture_rail_height_in.value) : null;
    const baseH = trim.baseboard_height_in.value !== null ? Number(trim.baseboard_height_in.value) : null;
    const yOrigRail = railH !== null ? sy(railH) : null;
    const yOrigBase = baseH !== null ? sy(baseH) : null;

    const hoodW = state.appliances.hood.width_in * pxPerIn;
    const chimW = state.appliances.hood.chimney_width_in * pxPerIn;
    const ductW = state.appliances.hood.duct_diameter_in * pxPerIn;
    const soffitW = 10.625 * pxPerIn;
    const hoodX = xCl - hoodW / 2;
    const chimX = xCl - chimW / 2;
    const ductX = xCl - ductW / 2;
    const soffitX = xCl - soffitW / 2;

    /* Studs at 16" OC driven live by Where the Wall Studs Fall (1 bay ~14-1/2" vs Stud on center 2 bays) */
    const studLayout = state.options.stud_layout === 'center_stud' ? 'center_stud' : 'one_bay';
    const studs = [];
    const anchorStud = studLayout === 'center_stud' ? (m.clX - 0.75) : (m.clX - 8.75);
    let firstStud = anchorStud;
    while (firstStud - 16 >= 0) firstStud -= 16;
    if (firstStud > 1.5) studs.push(0);
    for (let pos = firstStud; pos < m.wallW - 1.5; pos += 16) {
      if (pos >= 0) studs.push(pos);
    }
    studs.push(Math.max(0, m.wallW - 1.5));

    const studsMarkup = studs.map((sp) => (
      `<rect x="${sx(sp).toFixed(2)}" y="${yCeil.toFixed(2)}" width="${(1.5 * pxPerIn).toFixed(2)}" height="${(fy - yCeil).toFixed(2)}" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="0.8"/>`
    )).join('');

    /* Lower & Upper Backing bands (compact 1-bay inside 30" hood vs 2-bay when stud lands on center) */
    const blkHalfLow = studLayout === 'center_stud' ? 16.0 : 8.75;
    const blkHalfUp = studLayout === 'center_stud' ? 16.0 : 8.75;
    const blkLowX1 = sx(Math.max(0, m.clX - blkHalfLow));
    const blkLowX2 = sx(Math.min(m.wallW, m.clX + blkHalfLow));
    const blkUpX1 = sx(Math.max(0, m.clX - blkHalfUp));
    const blkUpX2 = sx(Math.min(m.wallW, m.clX + blkHalfUp));

    /* Live Tile Layout Preview (ONLY drawn when user selects a neutral tile size or looks up a product — blank on startup!) */
    let tilePreviewMarkup = '';
    /* A selected product draws with its own size. If its size is unknown, nothing is drawn for it; a size the user picks
       afterwards is drawn as their own sketch and labelled as not the product's size. */
    let tileSketchOnly = false;
    const tkSel = (state.takeoff_settings || {}).selected_tile_product || null;
    const selSizeUnknown = !!(tkSel && !(Number(tkSel.width_in) > 0 && Number(tkSel.height_in) > 0));
    const tileDims = (() => {
      const tk = state.takeoff_settings || {};
      if (tk.selected_tile_product && Number(tk.selected_tile_product.width_in) > 0 && Number(tk.selected_tile_product.height_in) > 0) {
        return [Number(tk.selected_tile_product.width_in), Number(tk.selected_tile_product.height_in)];
      }
      if (selSizeUnknown) tileSketchOnly = true;
      if (tk.tile_size_key && /^\d+(?:\.\d+)?x\d+(?:\.\d+)?$/.test(tk.tile_size_key)) {
        const parts = tk.tile_size_key.split('x').map(Number);
        return [parts[0], parts[1]];
      }
      return null;
    })();
    if (tileDims) {
      const shortIn = Math.min(tileDims[0], tileDims[1]);
      const longIn = Math.max(tileDims[0], tileDims[1]);
      const orient = (state.takeoff_settings && state.takeoff_settings.tile_orientation) || 'horizontal';
      const pat = (state.takeoff_settings && state.takeoff_settings.tile_pattern) || 'brick50';
      const clipId = 'ks4-tile-wall-clip';
      const segs = [];
      const wallHIn = Math.max(1, m.ceilH - m.counterH);
      if (orient === 'herringbone') {
        const tw = longIn * pxPerIn;
        const th = shortIn * pxPerIn;
        const step = th;
        const cols = Math.ceil((wTot + (yCtr - yCeil)) / Math.max(6, step)) + 4;
        const rows = Math.ceil(((yCtr - yCeil) + wTot) / Math.max(6, step)) + 4;
        const ox = x0 - (yCtr - yCeil) * 0.55;
        const oy = yCeil - wTot * 0.35;
        for (let r = 0; r < rows && segs.length < 720; r++) {
          for (let c = 0; c < cols && segs.length < 720; c++) {
            const gx = ox + c * step;
            const gy = oy + r * step;
            const isHoriz = ((r + c) % 2) === 0;
            if (isHoriz) {
              segs.push(`<rect x="${gx.toFixed(1)}" y="${gy.toFixed(1)}" width="${tw.toFixed(1)}" height="${th.toFixed(1)}" fill="none" stroke="#64748b" stroke-opacity="0.46" stroke-width="0.65"/>`);
            } else {
              segs.push(`<rect x="${gx.toFixed(1)}" y="${gy.toFixed(1)}" width="${th.toFixed(1)}" height="${tw.toFixed(1)}" fill="none" stroke="#64748b" stroke-opacity="0.46" stroke-width="0.65"/>`);
            }
          }
        }
        tilePreviewMarkup = `<defs><clipPath id="${clipId}"><rect x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(yCtr - yCeil).toFixed(2)}"/></clipPath></defs><g clip-path="url(#${clipId})" opacity="0.92"><g transform="rotate(-45 ${(x0 + wTot / 2).toFixed(1)} ${(yCeil + (yCtr - yCeil) / 2).toFixed(1)})">${segs.join('')}</g></g>`;
      } else {
        const tileW = (orient === 'vertical' ? shortIn : longIn) * pxPerIn;
        const tileH = (orient === 'vertical' ? longIn : shortIn) * pxPerIn;
        const diag = orient === 'diagonal';
        const pad = diag ? Math.max(wTot, yCtr - yCeil) * 0.55 : 0;
        const startX = x0 - pad;
        const endX = xEnd + pad;
        const startY = yCeil - pad;
        const endY = yCtr + pad;
        let rowIdx = 0;
        for (let yy = endY - tileH; yy >= startY - tileH && segs.length < 720; yy -= tileH, rowIdx++) {
          const offsetFrac = pat === 'stacked' ? 0 : pat === 'third' ? ((rowIdx % 3) / 3) : ((rowIdx % 2) * 0.5);
          const xOff = -offsetFrac * tileW;
          for (let xx = startX + xOff; xx < endX && segs.length < 720; xx += tileW) {
            segs.push(`<rect x="${xx.toFixed(1)}" y="${yy.toFixed(1)}" width="${tileW.toFixed(1)}" height="${tileH.toFixed(1)}" fill="none" stroke="#64748b" stroke-opacity="0.46" stroke-width="0.65"/>`);
          }
        }
        const inner = diag
          ? `<g transform="rotate(-45 ${(x0 + wTot / 2).toFixed(1)} ${(yCeil + (yCtr - yCeil) / 2).toFixed(1)})">${segs.join('')}</g>`
          : segs.join('');
        tilePreviewMarkup = `<defs><clipPath id="${clipId}"><rect x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(yCtr - yCeil).toFixed(2)}"/></clipPath></defs><g clip-path="url(#${clipId})" data-tile-preview="${esc(orient)}">${inner}</g>`;
      }
      void wallHIn;
    }

    /* Left Chase indicator (dashed provisional outline when null, snaps to solid true scale when measured) */
    let chaseMarkup = '';
    if (layers.clashes) {
      if (m.leftChase === null) {
        const indW = 5.5 * pxPerIn;
        chaseMarkup = `
          <rect data-elem="left-chase" data-provisional="true" x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${indW.toFixed(2)}" height="${(fy - yCeil).toFixed(2)}"
                fill="url(#amberHatch)" fill-opacity="0.30" stroke="#d97706" stroke-width="1.4" stroke-dasharray="5,3"/>
          <rect x="${(x0 + 4).toFixed(2)}" y="${(yCeil + 68).toFixed(2)}" width="174" height="26" rx="3" fill="#fffbeb" stroke="#d97706" stroke-width="1"/>
          <text x="${(x0 + 10).toFixed(2)}" y="${(yCeil + 79).toFixed(2)}" font-size="6.9" font-weight="700" fill="#92400e">${esc(S.left_chase_null)}</text>
          <text x="${(x0 + 10).toFixed(2)}" y="${(yCeil + 89.5).toFixed(2)}" font-size="6.3" fill="#92400e">${esc(S.left_chase_prov)}</text>`;
      } else if (m.leftChase > 0) {
        const chW = Math.min(m.leftChase, m.wallW * 0.4) * pxPerIn;
        chaseMarkup = `
          <rect data-elem="left-chase" data-provisional="false" x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${chW.toFixed(2)}" height="${(fy - yCeil).toFixed(2)}"
                fill="url(#amberHatch)" fill-opacity="0.42" stroke="#b45309" stroke-width="1.6"/>
          <rect x="${(x0 + 4).toFixed(2)}" y="${(yCeil + 68).toFixed(2)}" width="116" height="24" rx="3" fill="#fffbeb" stroke="#b45309" stroke-width="1"/>
          <text x="${(x0 + 10).toFixed(2)}" y="${(yCeil + 79).toFixed(2)}" font-size="7.4" font-weight="700" fill="#78350f">${esc(S.left_chase_val)}: ${esc(toFrac16(m.leftChase))}</text>
          <text x="${(x0 + 10).toFixed(2)}" y="${(yCeil + 89).toFixed(2)}" font-size="6.4" fill="#92400e">[${esc(d.left_chase_width_in.measure_boundary)}]</text>`;
      }
    }

    /* Existing Original Trim reference overlays (strictly separate from proposed new trim) */
    const origTrimMarkup = `
      ${yOrigRail !== null && yOrigRail > yCeil + 8 && yOrigRail < fy - 20 ? `
        <line data-elem="picture-rail" x1="${x0.toFixed(2)}" y1="${yOrigRail.toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${yOrigRail.toFixed(2)}"
              stroke="#64748b" stroke-width="1.0" stroke-dasharray="4,4"/>
        <rect x="${(x0 + 6).toFixed(2)}" y="${(yOrigRail - 13).toFixed(2)}" width="116" height="11" rx="2" fill="#f8fafc" fill-opacity="0.95" stroke="#94a3b8" stroke-width="0.7"/>
        <text x="${(x0 + 64).toFixed(2)}" y="${(yOrigRail - 5).toFixed(2)}" font-size="6.2" text-anchor="middle" font-weight="700" fill="#475569">${esc(S.orig_rail_lbl)}: ${esc(toFrac16(railH))}</text>
      ` : ''}
      ${yOrigBase !== null && yOrigBase < fy - 4 ? `
        <line data-elem="orig-baseboard" x1="${x0.toFixed(2)}" y1="${yOrigBase.toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${yOrigBase.toFixed(2)}" stroke="#64748b" stroke-width="0.9" stroke-dasharray="3,3"/>
        <rect x="${(xEnd - 82).toFixed(2)}" y="${(yOrigBase - 12).toFixed(2)}" width="78" height="10" rx="2" fill="#f8fafc" fill-opacity="0.94" stroke="#94a3b8" stroke-width="0.6"/>
        <text x="${(xEnd - 43).toFixed(2)}" y="${(yOrigBase - 4.5).toFixed(2)}" font-size="6.0" text-anchor="middle" font-weight="700" fill="#475569">${esc(S.orig_base_lbl)} ${esc(toFrac16(baseH))}</text>
      ` : ''}
    `;

    /* Framing & Backing layer */
    const framingMarkup = layers.framing ? `
      <g id="layer-framing">
        ${studsMarkup}
        <!-- Upper Backing 104"-Ceil -->
        <rect x="${blkUpX1.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${(blkUpX2 - blkUpX1).toFixed(2)}" height="${(yUpBlkBot - yCeil).toFixed(2)}"
              fill="url(#woodHatch)" fill-opacity="0.42" stroke="#8f4a16" stroke-width="1.4"/>
        <!-- Lower Backing 68"-86" -->
        <rect x="${blkLowX1.toFixed(2)}" y="${yLowBlkTop.toFixed(2)}" width="${(blkLowX2 - blkLowX1).toFixed(2)}" height="${(yLowBlkBot - yLowBlkTop).toFixed(2)}"
              fill="url(#woodHatch)" fill-opacity="0.42" stroke="#8f4a16" stroke-width="1.5"/>
        <!-- 36" Backer Seam -->
        <line x1="${x0.toFixed(2)}" y1="${yCtr.toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${yCtr.toFixed(2)}" stroke="#0284c7" stroke-width="1.1" stroke-dasharray="6,3"/>
        ${origTrimMarkup}
      </g>` : origTrimMarkup;

    /* Ceiling gap visual based on options.ceiling_gap_solution */
    const gapMode = state.options.ceiling_gap_solution;
    const isEs = currentLang === 'es';
    let ceilGapSvg = '';
    if (yCoverTop > yCeil + 1) {
      if (gapMode === 'option_a_soffit') {
        ceilGapSvg = `
          <rect x="${soffitX.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${soffitW.toFixed(2)}" height="${(yCoverTop - yCeil + 6).toFixed(2)}"
                fill="url(#soffitDash)" fill-opacity="0.48" stroke="#15539e" stroke-width="1.6"/>
          <rect x="${(xCl - 58).toFixed(2)}" y="${((yCeil + yCoverTop) / 2 - 7).toFixed(2)}" width="116" height="14" rx="2" fill="#ffffff" fill-opacity="0.93" stroke="#15539e" stroke-width="0.8"/>
          <text x="${xCl.toFixed(2)}" y="${((yCeil + yCoverTop) / 2 + 3).toFixed(2)}" font-size="6.9" text-anchor="middle" font-weight="700" fill="#15539e">${isEs ? 'CAJA PINTADA' : 'PAINTED BOX'} (${esc(toFrac16(m.gapMax))})</text>`;
      } else if (gapMode === 'option_b_ext_z1c00sa') {
        ceilGapSvg = `
          <rect x="${chimX.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${chimW.toFixed(2)}" height="${(yCoverTop - yCeil).toFixed(2)}"
                fill="#cbd5e1" stroke="#10202b" stroke-width="1.4"/>
          <rect x="${(xCl - 56).toFixed(2)}" y="${((yCeil + yCoverTop) / 2 - 7).toFixed(2)}" width="112" height="14" rx="2" fill="#ffffff" fill-opacity="0.93" stroke="#10202b" stroke-width="0.8"/>
          <text x="${xCl.toFixed(2)}" y="${((yCeil + yCoverTop) / 2 + 3).toFixed(2)}" font-size="6.9" text-anchor="middle" font-weight="700" fill="#10202b">${isEs ? 'OPC B: EXT. Z1C-00SA' : 'OPT B: Z1C-00SA EXT'}</text>`;
      } else {
        ceilGapSvg = `
          <rect x="${soffitX.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${soffitW.toFixed(2)}" height="${(yCoverTop - yCeil).toFixed(2)}"
                fill="#fffbeb" fill-opacity="0.72" stroke="#d97706" stroke-width="1.2" stroke-dasharray="4,3"/>
          <rect x="${(xCl - 66).toFixed(2)}" y="${((yCeil + yCoverTop) / 2 - 7).toFixed(2)}" width="132" height="14" rx="2" fill="#ffffff" fill-opacity="0.94" stroke="#d97706" stroke-width="0.8"/>
          <text x="${xCl.toFixed(2)}" y="${((yCeil + yCoverTop) / 2 + 3).toFixed(2)}" font-size="6.8" text-anchor="middle" font-weight="700" fill="#b45309">${isEs ? 'CLARO' : 'GAP'} ${esc(toFrac16(m.gapMin))}–${esc(toFrac16(m.gapMax))} (${isEs ? 'ABIERTO' : 'OPEN'})</text>`;
      }
    }

    /* Rear trim visual (Locked: Owned Viking VGCC5304BSS has low 1" island trim ONLY — NO 8" high backguard) */
    const yBackguardTop = sy(m.counterH + 1.0);
    const backguardSvg = `<rect x="${x1.toFixed(2)}" y="${yBackguardTop.toFixed(2)}" width="${(m.rangeW * pxPerIn).toFixed(2)}" height="${(yTrim - yBackguardTop).toFixed(2)}" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>
         <rect x="${(xCl - 84).toFixed(2)}" y="${(yBackguardTop - 14.5).toFixed(2)}" width="168" height="12" rx="2" fill="#fffbeb" stroke="#d97706" stroke-width="0.85"/>
         <text x="${xCl.toFixed(2)}" y="${(yBackguardTop - 6.5).toFixed(2)}" font-size="5.5" text-anchor="middle" font-weight="700" fill="#92400e">${isEs ? 'REMATE 1" (SIN COPETE 8") · HARDIE 1/2" + AZULEJO' : 'LOW 1" TRIM (NO 8" BACKGUARD) · HARDIE 1/2" + TILE'}</text>`;

    /* Appliances & Cabinetry layer (strict scaleX === scaleY: 18" base : 30" range = 3:5, 36" H : 18" W = 2:1) */
    const hoodStroke = m.vikingPass ? '#10202b' : '#b91c1c';
    const hoodFill = m.vikingPass ? '#cbd5e1' : '#fecaca';
    const scrL = sx(m.clX - 4.921875);
    const scrR = sx(m.clX + 4.921875);

    const appliancesMarkup = layers.appliances ? `
      <g id="layer-appliances">
        <!-- Valid Viking 30"-36" Mount Band -->
        <rect x="${x0.toFixed(2)}" y="${yMax72.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(yMin66 - yMax72).toFixed(2)}"
              fill="#dbeafe" fill-opacity="0.48" stroke="#15539e" stroke-width="0.9" stroke-dasharray="4,3"/>
        <!-- 64" FAIL warning line -->
        <line x1="${x0.toFixed(2)}" y1="${yFail64.toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${yFail64.toFixed(2)}"
              stroke="#b91c1c" stroke-width="1.0" stroke-dasharray="3,3"/>
        <rect x="${(xEnd - 176).toFixed(2)}" y="${(yFail64 + 2).toFixed(2)}" width="172" height="12" rx="2" fill="#fef2f2" fill-opacity="0.95"/>
        <text x="${(xEnd - 90).toFixed(2)}" y="${(yFail64 + 10.5).toFixed(2)}" font-size="6.6" text-anchor="middle" font-weight="700" fill="#b91c1c">${esc(S.fail64_line)}</text>

        <!-- Stock Telescoping Chimney Cover + Ceiling Gap Solution -->
        ${ceilGapSvg}
        <rect x="${chimX.toFixed(2)}" y="${yCoverTop.toFixed(2)}" width="${chimW.toFixed(2)}" height="${Math.max(8, yHoodTop - yCoverTop).toFixed(2)}"
              fill="#e2e8f0" stroke="#10202b" stroke-width="1.4"/>

        <!-- Zephyr Savona ZSA-E30AS Hood Canopy -->
        <polygon data-elem="hood-canopy" points="${chimX.toFixed(2)},${yHoodTop.toFixed(2)} ${(chimX + chimW).toFixed(2)},${yHoodTop.toFixed(2)} ${(hoodX + hoodW).toFixed(2)},${(yHoodBot - 12).toFixed(2)} ${(hoodX + hoodW).toFixed(2)},${yHoodBot.toFixed(2)} ${hoodX.toFixed(2)},${yHoodBot.toFixed(2)} ${hoodX.toFixed(2)},${(yHoodBot - 12).toFixed(2)}"
                 fill="${hoodFill}" stroke="${hoodStroke}" stroke-width="1.9"/>
        <rect x="${(xCl - 74).toFixed(2)}" y="${(yHoodBot - 24).toFixed(2)}" width="148" height="13" rx="2" fill="#ffffff" fill-opacity="0.95"/>
        <text x="${xCl.toFixed(2)}" y="${(yHoodBot - 14.5).toFixed(2)}" font-size="8.0" text-anchor="middle" font-weight="700" fill="${hoodStroke}">ZEPHYR ZSA-E30AS (${esc(toFrac16(m.hoodA))})</text>

        <!-- Essex Green Left & Right Base Cabinets (exact 18" W x 36" H = 1:2 at baseline) -->
        <rect data-elem="left-cab" x="${x0.toFixed(2)}" y="${yCtr.toFixed(2)}" width="${Math.max(4, x1 - x0).toFixed(2)}" height="${(fy - yCtr).toFixed(2)}" fill="#e6efe9" stroke="#2f4f42" stroke-width="1.8"/>
        <rect x="${x0.toFixed(2)}" y="${yCtr.toFixed(2)}" width="${Math.max(4, x1 - x0).toFixed(2)}" height="${(1.5 * pxPerIn).toFixed(2)}" fill="#94a3b8" stroke="#10202b" stroke-width="1.1"/>
        <text x="${((x0 + x1) / 2).toFixed(2)}" y="${((yCtr + fy) / 2 - 2).toFixed(2)}" font-size="8.6" text-anchor="middle" font-weight="700" fill="#2f4f42">${esc(toFrac16(m.leftCab))} ${esc(S.base_lbl)}</text>
        <text x="${((x0 + x1) / 2).toFixed(2)}" y="${((yCtr + fy) / 2 + 10).toFixed(2)}" font-size="7.4" text-anchor="middle" fill="#2f4f42">${esc(S.essex)}</text>

        <rect data-elem="right-cab" x="${x2.toFixed(2)}" y="${yCtr.toFixed(2)}" width="${Math.max(4, x3 - x2).toFixed(2)}" height="${(fy - yCtr).toFixed(2)}" fill="#e6efe9" stroke="#2f4f42" stroke-width="1.8"/>
        <rect x="${x2.toFixed(2)}" y="${yCtr.toFixed(2)}" width="${Math.max(4, x3 - x2).toFixed(2)}" height="${(1.5 * pxPerIn).toFixed(2)}" fill="#94a3b8" stroke="#10202b" stroke-width="1.1"/>
        <text x="${((x2 + x3) / 2).toFixed(2)}" y="${((yCtr + fy) / 2 - 2).toFixed(2)}" font-size="8.6" text-anchor="middle" font-weight="700" fill="#2f4f42">${esc(toFrac16(m.rightCab))} ${esc(S.base_lbl)}</text>
        <text x="${((x2 + x3) / 2).toFixed(2)}" y="${((yCtr + fy) / 2 + 10).toFixed(2)}" font-size="7.4" text-anchor="middle" fill="#2f4f42">${esc(S.essex)}</text>

        <!-- Viking VGCC5304BSS 30" Range + Rear Trim (exact 30" W vs 18" base = 5:3) -->
        <rect data-elem="range-bay" x="${x1.toFixed(2)}" y="${yTrim.toFixed(2)}" width="${(m.rangeW * pxPerIn).toFixed(2)}" height="${(fy - yTrim).toFixed(2)}" fill="#f1f5f9" stroke="#10202b" stroke-width="2.0"/>
        ${backguardSvg}
        <text x="${xCl.toFixed(2)}" y="${((yCtr + fy) / 2 - 12).toFixed(2)}" font-size="8.8" text-anchor="middle" font-weight="700" fill="#10202b">VIKING VGCC5304BSS</text>
        <text x="${xCl.toFixed(2)}" y="${((yCtr + fy) / 2 + 2).toFixed(2)}" font-size="7.7" text-anchor="middle" fill="#334155">${esc(S.range_lbl)} (29-7/8" W)</text>
        <text x="${xCl.toFixed(2)}" y="${((yCtr + fy) / 2 + 14).toFixed(2)}" font-size="7.2" text-anchor="middle" fill="#4b5c69">${esc(S.side_trim)}</text>
      </g>` : '';

    /* 6" Duct, Clear Ceiling Bay, W1/W2, Gas/120V Utility Zone, 1-Gang 2"x3" Box @ ~83"-86" (replaces 4x4 @ 100") */
    const y100 = sy(100.0);
    const y1Gang = sy(84.5);
    const x1Gang = xCl + 2.25 * pxPerIn;
    const mepMarkup = layers.mep ? `
      <g id="layer-mep">
        <rect x="${(xCl - 4.5 * pxPerIn).toFixed(2)}" y="${(yCeil - 16).toFixed(2)}" width="${(9.0 * pxPerIn).toFixed(2)}" height="16"
              fill="url(#ductBay)" stroke="#0284c7" stroke-width="1.2"/>
        <rect x="${ductX.toFixed(2)}" y="${(yCeil - 14).toFixed(2)}" width="${ductW.toFixed(2)}" height="${Math.max(12, yHoodTop - (yCeil - 14)).toFixed(2)}"
              fill="#e0f2fe" fill-opacity="0.52" stroke="#0369a1" stroke-width="1.4" stroke-dasharray="4,2"/>

        <rect x="${(x1Gang - 5).toFixed(2)}" y="${(y1Gang - 8).toFixed(2)}" width="11" height="16" rx="2" fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>
        <line x1="${(x1Gang + 6).toFixed(2)}" y1="${y1Gang.toFixed(2)}" x2="${(xEnd - 126).toFixed(2)}" y2="${y1Gang.toFixed(2)}" stroke="#15803d" stroke-width="0.9"/>
        <rect x="${(xEnd - 126).toFixed(2)}" y="${(y1Gang - 12).toFixed(2)}" width="122" height="23" rx="2" fill="#f0fdf4" stroke="#15803d" stroke-width="0.95"/>
        <text x="${(xEnd - 65).toFixed(2)}" y="${(y1Gang - 2).toFixed(2)}" font-size="6.4" text-anchor="middle" font-weight="700" fill="#166534">${isEs ? 'Caja 2"×3" (~83"–86")' : '1-Gang 2"×3" (~83"–86")'}</text>
        <text x="${(xEnd - 65).toFixed(2)}" y="${(y1Gang + 7.5).toFixed(2)}" font-size="5.9" text-anchor="middle" fill="#166534">${isEs ? 'Eje ±2-1/4" · ~1" salida' : 'C/L ±2-1/4" · ~1" proud'}</text>

        ${layers.clashes ? `
          <rect x="${(xCl + 3.2 * pxPerIn).toFixed(2)}" y="${(y100 - 8).toFixed(2)}" width="16" height="16" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.5"/>
          <line x1="${(xCl + 3.2 * pxPerIn).toFixed(2)}" y1="${(y100 - 8).toFixed(2)}" x2="${(xCl + 3.2 * pxPerIn + 16).toFixed(2)}" y2="${(y100 + 8).toFixed(2)}" stroke="#b91c1c" stroke-width="1.4"/>
          <line x1="${(xCl + 3.2 * pxPerIn + 16).toFixed(2)}" y1="${(y100 - 8).toFixed(2)}" x2="${(xCl + 3.2 * pxPerIn).toFixed(2)}" y2="${(y100 + 8).toFixed(2)}" stroke="#b91c1c" stroke-width="1.4"/>
          <rect x="${(xCl + 6.8 * pxPerIn).toFixed(2)}" y="${(y100 - 13).toFixed(2)}" width="108" height="24" rx="2" fill="#fef2f2" stroke="#b91c1c" stroke-width="1"/>
          <text x="${(xCl + 6.8 * pxPerIn + 5).toFixed(2)}" y="${(y100 - 3).toFixed(2)}" font-size="7.0" font-weight="700" fill="#b91c1c">${esc(S.clash_ks7)}</text>
          <text x="${(xCl + 6.8 * pxPerIn + 5).toFixed(2)}" y="${(y100 + 7).toFixed(2)}" font-size="6.4" fill="#7f1d1d">${esc(S.clash_ks7_sub)}</text>
        ` : ''}

        <circle cx="${sx(m.w1X).toFixed(2)}" cy="${sy(m.counterH + 5).toFixed(2)}" r="6.2" fill="#ffffff" stroke="#10202b" stroke-width="1.3"/>
        <line x1="${(sx(m.w1X) - 2).toFixed(2)}" y1="${(sy(m.counterH + 5) - 3).toFixed(2)}" x2="${(sx(m.w1X) - 2).toFixed(2)}" y2="${(sy(m.counterH + 5) + 3).toFixed(2)}" stroke="#10202b" stroke-width="1.1"/>
        <line x1="${(sx(m.w1X) + 2).toFixed(2)}" y1="${(sy(m.counterH + 5) - 3).toFixed(2)}" x2="${(sx(m.w1X) + 2).toFixed(2)}" y2="${(sy(m.counterH + 5) + 3).toFixed(2)}" stroke="#10202b" stroke-width="1.1"/>
        <rect x="${(sx(m.w1X) - 23).toFixed(2)}" y="${(sy(m.counterH + 5) - 19).toFixed(2)}" width="46" height="11" rx="2" fill="#ffffff" fill-opacity="0.94"/>
        <text x="${sx(m.w1X).toFixed(2)}" y="${(sy(m.counterH + 5) - 11).toFixed(2)}" font-size="7.4" text-anchor="middle" font-weight="700" fill="#10202b">W1 (${esc(toFrac16(m.w1X))})</text>

        <circle cx="${sx(m.w2X).toFixed(2)}" cy="${sy(m.counterH + 5).toFixed(2)}" r="6.2" fill="#ffffff" stroke="#10202b" stroke-width="1.3"/>
        <line x1="${(sx(m.w2X) - 2).toFixed(2)}" y1="${(sy(m.counterH + 5) - 3).toFixed(2)}" x2="${(sx(m.w2X) - 2).toFixed(2)}" y2="${(sy(m.counterH + 5) + 3).toFixed(2)}" stroke="#10202b" stroke-width="1.1"/>
        <line x1="${(sx(m.w2X) + 2).toFixed(2)}" y1="${(sy(m.counterH + 5) - 3).toFixed(2)}" x2="${(sx(m.w2X) + 2).toFixed(2)}" y2="${(sy(m.counterH + 5) + 3).toFixed(2)}" stroke="#10202b" stroke-width="1.1"/>
        <rect x="${(sx(m.w2X) - 25).toFixed(2)}" y="${(sy(m.counterH + 5) - 19).toFixed(2)}" width="50" height="11" rx="2" fill="#ffffff" fill-opacity="0.94"/>
        <text x="${sx(m.w2X).toFixed(2)}" y="${(sy(m.counterH + 5) - 11).toFixed(2)}" font-size="7.4" text-anchor="middle" font-weight="700" fill="#10202b">W2 (${esc(toFrac16(m.w2X))})</text>

        <rect x="${(sx(m.antitipX) - 9).toFixed(2)}" y="${sy(11.5).toFixed(2)}" width="18" height="11" fill="#fef3c7" fill-opacity="0.88" stroke="#8f4a16" stroke-width="1.1" stroke-dasharray="2,2"/>
        <text x="${sx(m.antitipX).toFixed(2)}" y="${(sy(11.5) - 3).toFixed(2)}" font-size="6.4" text-anchor="middle" font-weight="700" fill="#78350f">${esc(S.antitip)}</text>

        <rect x="${(x1 + 10).toFixed(2)}" y="${yUtilTop.toFixed(2)}" width="${Math.max(20, (x2 - x1) - 20).toFixed(2)}" height="${Math.max(14, yUtilBot - yUtilTop).toFixed(2)}"
              fill="#fee2e2" fill-opacity="0.84" stroke="#b91c1c" stroke-width="1.5"/>
        <line x1="${(x1 + 2).toFixed(2)}" y1="${yUtilTop.toFixed(2)}" x2="${(x2 - 2).toFixed(2)}" y2="${yUtilTop.toFixed(2)}" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="5,2.5"/>
        <rect x="${(xCl - 84).toFixed(2)}" y="${(yUtilTop - 13.5).toFixed(2)}" width="168" height="12" rx="2" fill="#dc2626"/>
        <text x="${xCl.toFixed(2)}" y="${(yUtilTop - 5.5).toFixed(2)}" font-size="5.3" text-anchor="middle" font-weight="800" fill="#ffffff">${isEs
          ? `▲ MÁX. GAS Y CONTACTO: 4-15/16" PT${m.floorT > 0 ? ` (${toFrac16(4.9375 + m.floorT)} SP)` : ''} ▲`
          : `▲ MAX GAS &amp; OUTLET: 4-15/16" FF${m.floorT > 0 ? ` (${toFrac16(4.9375 + m.floorT)} SF)` : ''} ▲`}</text>
        <text x="${xCl.toFixed(2)}" y="${(yUtilTop + 9.2).toFixed(2)}" font-size="5.2" text-anchor="middle" font-weight="700" fill="#7f1d1d">${isEs ? '120V/15A (14/2 Cu · NO 240V) · Gas ≤2"' : '120V/15A (14/2 Cu · NO 240V) · Gas ≤2" proud'}</text>
      </g>` : '';

    /* Left Dual-Height Axis with automatic vertical anti-overlap */
    const ffTag = isEs ? 'PT' : 'FF';
    const sfTag = isEs ? 'SP' : 'SF';
    const rawTicks = [
      { key: 'ceil', trueY: yCeil, aff: `${toFrac16(m.ceilH)} ${ffTag}`, sf: `${toFrac16(m.ceilH + m.floorT)} ${sfTag}`, color: '#10202b' },
      { key: 'upblk', trueY: yUpBlkBot, aff: `${toFrac16(m.upBlkMin)} ${ffTag}`, sf: `${toFrac16(m.upBlkMin + m.floorT)} ${sfTag}`, color: '#8f4a16' },
      { key: 'loblk_top', trueY: yLowBlkTop, aff: `${toFrac16(m.lowBlkMax)} ${ffTag}`, sf: `${toFrac16(m.lowBlkMax + m.floorT)} ${sfTag}`, color: '#8f4a16' },
      { key: 'loblk_bot', trueY: yLowBlkBot, aff: `${toFrac16(m.lowBlkMin)} ${ffTag}`, sf: `${toFrac16(m.lowBlkMin + m.floorT)} ${sfTag}`, color: '#8f4a16' },
      { key: 'hood', trueY: yHoodBot, aff: `A: ${toFrac16(m.hoodA)}`, sf: `${toFrac16(m.hoodA + m.floorT)} ${sfTag}`, color: m.vikingPass ? '#15539e' : '#b91c1c' },
      { key: 'ctr', trueY: yCtr, aff: `${toFrac16(m.counterH)} ${ffTag}`, sf: `${toFrac16(m.counterH + m.floorT)} ${sfTag}`, color: '#10202b' },
      { key: 'floor', trueY: fy, aff: `0" ${ffTag}`, sf: `${toFrac16(m.floorT)} ${sfTag}`, color: '#10202b' }
    ];
    const placedTicks = spreadTicks(rawTicks, 28);
    const axisMarkup = placedTicks.map((tkItem) => {
      const showAff = datumMode !== 'subfloor';
      const showSf = datumMode !== 'aff';
      const line1 = showAff ? tkItem.aff : tkItem.sf;
      const line2 = showAff && showSf ? `(${tkItem.sf})` : '';
      return `
        <line x1="126" y1="${tkItem.trueY.toFixed(2)}" x2="${(x0 - 4).toFixed(2)}" y2="${tkItem.trueY.toFixed(2)}" stroke="${tkItem.color}" stroke-width="0.9"/>
        <line x1="114" y1="${tkItem.labelY.toFixed(2)}" x2="126" y2="${tkItem.trueY.toFixed(2)}" stroke="${tkItem.color}" stroke-width="0.8"/>
        <text x="110" y="${(tkItem.labelY + (line2 ? -1 : 3)).toFixed(2)}" font-size="8.0" text-anchor="end" font-weight="700" fill="${tkItem.color}">${esc(line1)}</text>
        ${line2 ? `<text x="110" y="${(tkItem.labelY + 9).toFixed(2)}" font-size="7.1" text-anchor="end" fill="#4b5c69">${esc(line2)}</text>` : ''}`;
    }).join('');

    const pinsMarkup = buildPinsSvg();

    /* True-scale mini Key Plan inset (strict scaleX === scaleY = 0.86 px/in) */
    const kpS = 0.86;
    const kpOx = 532;
    const kpOy = 104;
    const kpx = (v) => (kpOx + v * kpS).toFixed(1);
    const kpy = (v) => (kpOy + v * kpS).toFixed(1);

    /* Dynamic bar scale length for 1 foot (12 in) */
    const ftPx = 12 * pxPerIn;
    const barX = 526;
    const barY = 918;

    /* Live Callout values for Right Box B */
    const passColor = m.vikingPass ? '#2f4f42' : '#b91c1c';
    const passBg = m.vikingPass ? '#e6efe9' : '#fef2f2';
    const clearText = m.vikingPass
      ? `${toFrac16(m.clearance)} (${isEs ? 'CUMPLE 30"–36"' : 'PASS 30"–36"'})`
      : `${toFrac16(m.clearance)} (${isEs ? 'FALLA por' : 'FAILS by'} ${toFrac16(m.vikingDelta)})`;

    const gapChoiceLbl = gapMode === 'option_a_soffit'
      ? (isEs ? 'Caja pintada' : 'Painted box')
      : gapMode === 'option_b_ext_z1c00sa'
        ? (isEs ? 'Opc. B Z1C-00SA' : 'Opt B Z1C-00SA')
        : (isEs ? 'ABIERTO' : 'OPEN CHOICE');

    const rearTrimShort = isEs ? 'Remate bajo 1" (sin copete 8")' : 'Low 1" trim (no 8" backguard)';

    const scribeStatus = m.scribe < 0
      ? (isEs ? `EXCEDE ${toFrac16(Math.abs(m.scribe))}!` : `OVERFLOW ${toFrac16(Math.abs(m.scribe))}!`)
      : `+${toFrac16(m.scribe)} ${isEs ? 'ajuste' : 'scribe'}`;

    const stamp = computeRevisionStamp();

    svgEl.innerHTML = `
      <defs>
        <pattern id="tileGrid" width="14" height="9.5" patternUnits="userSpaceOnUse">
          <path d="M 14 0 L 0 0 0 9.5" fill="none" stroke="#e2e8f0" stroke-width="0.7"/>
        </pattern>
        <pattern id="woodHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <line x1="0" y1="0" x2="0" y2="8" stroke="#8f4a16" stroke-width="1.2"/>
        </pattern>
        <pattern id="ductBay" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
          <line x1="0" y1="0" x2="0" y2="6" stroke="#0284c7" stroke-width="0.9"/>
        </pattern>
        <pattern id="soffitDash" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
          <line x1="0" y1="0" x2="0" y2="7" stroke="#15539e" stroke-width="1.3"/>
        </pattern>
        <pattern id="amberHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">
          <line x1="0" y1="0" x2="0" y2="8" stroke="#d97706" stroke-width="1.1"/>
        </pattern>
      </defs>

      <!-- Outer Architectural Border -->
      <rect x="10" y="10" width="900" height="1100" fill="#ffffff" stroke="#10202b" stroke-width="1.8"/>

      <!-- Sheet Header Banner -->
      <rect x="10" y="10" width="900" height="54" fill="#f8fafc" stroke="#10202b" stroke-width="1.4"/>
      <text x="24" y="32" font-size="13.5" font-weight="700" fill="#10202b">${esc(S.sheet_title)}</text>
      <text x="24" y="49" font-size="8.6" fill="#4b5c69">${esc(S.sheet_sub)}</text>

      <!-- Top-Right Live Validator & Revision Pill -->
      <rect x="606" y="18" width="290" height="38" rx="4" fill="${passBg}" stroke="${passColor}" stroke-width="1.3"/>
      <text x="751" y="33" font-size="9.5" text-anchor="middle" font-weight="700" fill="${passColor}">${esc(m.vikingPass ? S.pass_badge : S.fail_badge)} · ${esc(toFrac16(m.clearance))}</text>
      <text x="751" y="47" font-size="7.6" text-anchor="middle" fill="#334155">${esc(stamp)}</text>

      <!-- Wall Envelope + Tile Backdrop -->
      <rect data-elem="wall-outline" x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(fy - yCeil).toFixed(2)}" fill="none" stroke="none"/>
      <rect x="${x0.toFixed(2)}" y="${yCeil.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(yCtr - yCeil).toFixed(2)}" fill="${tilePreviewMarkup ? '#f8fafc' : 'url(#tileGrid)'}" stroke="#475569" stroke-width="0.9"/>
      ${tilePreviewMarkup}
      ${selSizeUnknown ? `<text x="${(x0 + wTot / 2).toFixed(2)}" y="${(yCtr - 8).toFixed(2)}" text-anchor="middle" font-size="8" font-weight="700" fill="#92400e">${esc(tileSketchOnly && tilePreviewMarkup
        ? (currentLang === 'es' ? 'Boceto con la medida que elegiste: no es la medida del producto seleccionado (desconocida)' : 'Sketch at the size you chose: not the selected product\'s size (unknown)')
        : (currentLang === 'es' ? 'Medida del producto seleccionado desconocida: patrón no dibujado' : 'Selected product size unknown: pattern not drawn'))}</text>` : ''}
      <rect x="${x0.toFixed(2)}" y="${yCtr.toFixed(2)}" width="${wTot.toFixed(2)}" height="${(fy - yCtr).toFixed(2)}" fill="#ffffff" stroke="#475569" stroke-width="0.9"/>

      ${framingMarkup}
      ${chaseMarkup}
      ${appliancesMarkup}
      ${mepMarkup}
      ${layers.appliances ? `
        <!-- Top-Layer Line B Keyholes (+9-9/16" above Line A, always crisp over 6" duct) -->
        <circle cx="${scrL.toFixed(2)}" cy="${yLineB.toFixed(2)}" r="3.6" fill="#dc2626"/>
        <circle cx="${scrR.toFixed(2)}" cy="${yLineB.toFixed(2)}" r="3.6" fill="#dc2626"/>
        <line x1="${scrL.toFixed(2)}" y1="${yLineB.toFixed(2)}" x2="${scrR.toFixed(2)}" y2="${yLineB.toFixed(2)}" stroke="#dc2626" stroke-width="1.1"/>
        <rect x="${(xCl - 108).toFixed(2)}" y="${(yLineB - 18).toFixed(2)}" width="216" height="13" rx="2" fill="#ffffff" fill-opacity="0.97" stroke="#fca5a5" stroke-width="0.8"/>
        <text x="${xCl.toFixed(2)}" y="${(yLineB - 9).toFixed(2)}" font-size="6.7" text-anchor="middle" font-weight="700" fill="#dc2626">${esc(S.line_b_lbl)}: ${esc(toFrac16(m.lineB))}</text>
      ` : ''}

      <!-- Heavy Architectural Wall & Floor Cut Lines -->
      <line x1="${(x0 - 14).toFixed(2)}" y1="${yCeil.toFixed(2)}" x2="${(xEnd + 14).toFixed(2)}" y2="${yCeil.toFixed(2)}" stroke="#10202b" stroke-width="2.6"/>
      <line x1="${(x0 - 14).toFixed(2)}" y1="${fy.toFixed(2)}" x2="${(xEnd + 14).toFixed(2)}" y2="${fy.toFixed(2)}" stroke="#10202b" stroke-width="2.8"/>
      <line x1="${x0.toFixed(2)}" y1="${yCeil.toFixed(2)}" x2="${x0.toFixed(2)}" y2="${fy.toFixed(2)}" stroke="#10202b" stroke-width="2.4"/>
      <line x1="${xEnd.toFixed(2)}" y1="${yCeil.toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${fy.toFixed(2)}" stroke="#10202b" stroke-width="2.4"/>

      <!-- Centerline & Overhead Duct Bay Labels -->
      <line x1="${xCl.toFixed(2)}" y1="${(yCeil - 20).toFixed(2)}" x2="${xCl.toFixed(2)}" y2="${(fy + 16).toFixed(2)}" stroke="#15539e" stroke-width="1.1" stroke-dasharray="10,3,2,3"/>
      <text x="${xCl.toFixed(2)}" y="${(yCeil - 40).toFixed(2)}" font-size="8.2" text-anchor="middle" font-weight="700" fill="#0369a1">${esc(S.ceil_bay)}</text>
      <rect x="${(xCl - 134).toFixed(2)}" y="${(yCeil - 34).toFixed(2)}" width="268" height="13" rx="2" fill="#ffffff" fill-opacity="0.96"/>
      <text x="${xCl.toFixed(2)}" y="${(yCeil - 24.5).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700" fill="#15539e">C/L = ${esc(toFrac16(m.clX))} ${esc(S.cl_lbl)}</text>

      <!-- Left Dual-Height Axis -->
      <line x1="126" y1="${yCeil.toFixed(2)}" x2="126" y2="${fy.toFixed(2)}" stroke="#334155" stroke-width="1.1"/>
      ${axisMarkup}

      <!-- Bottom Cardinal Corners & Horizontal Dimension Strings -->
      <text x="${x0.toFixed(2)}" y="${(fy + 16).toFixed(2)}" font-size="8.2" font-weight="700" fill="#15539e">${esc(S.south_ref)}</text>
      <text x="${xEnd.toFixed(2)}" y="${(fy + 16).toFixed(2)}" font-size="8.2" text-anchor="end" font-weight="700" fill="#15539e">${esc(S.north_ref)}</text>

      <!-- Segment Dimension String -->
      <line x1="${x0.toFixed(2)}" y1="${(fy + 38).toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${(fy + 38).toFixed(2)}" stroke="#10202b" stroke-width="1.0"/>
      <line x1="${x0.toFixed(2)}" y1="${(fy + 22).toFixed(2)}" x2="${x0.toFixed(2)}" y2="${(fy + 72).toFixed(2)}" stroke="#10202b" stroke-width="0.9"/>
      <line x1="${x1.toFixed(2)}" y1="${(fy + 22).toFixed(2)}" x2="${x1.toFixed(2)}" y2="${(fy + 46).toFixed(2)}" stroke="#10202b" stroke-width="0.9"/>
      <line x1="${x2.toFixed(2)}" y1="${(fy + 22).toFixed(2)}" x2="${x2.toFixed(2)}" y2="${(fy + 46).toFixed(2)}" stroke="#10202b" stroke-width="0.9"/>
      <line x1="${x3.toFixed(2)}" y1="${(fy + 22).toFixed(2)}" x2="${x3.toFixed(2)}" y2="${(fy + 46).toFixed(2)}" stroke="#10202b" stroke-width="0.9"/>
      <line x1="${xEnd.toFixed(2)}" y1="${(fy + 22).toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${(fy + 72).toFixed(2)}" stroke="#10202b" stroke-width="0.9"/>

      <text x="${((x0 + x1) / 2).toFixed(2)}" y="${(fy + 34).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700">${esc(toFrac16(m.leftCab))}</text>
      <text x="${((x1 + x2) / 2).toFixed(2)}" y="${(fy + 34).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700">${esc(toFrac16(m.rangeW))} ${esc(S.range_lbl)}</text>
      <text x="${((x2 + x3) / 2).toFixed(2)}" y="${(fy + 34).toFixed(2)}" font-size="8.4" text-anchor="middle" font-weight="700">${esc(toFrac16(m.rightCab))}</text>

      <text x="${((x0 + x1) / 2).toFixed(2)}" y="${(fy + 49).toFixed(2)}" font-size="6.4" text-anchor="middle" fill="#4b5c69">[${esc(d.left_base_cab_in.measure_boundary)}]</text>
      <text x="${((x1 + x2) / 2).toFixed(2)}" y="${(fy + 49).toFixed(2)}" font-size="6.4" text-anchor="middle" fill="#4b5c69">[${esc(d.range_opening_in.measure_boundary)}]</text>
      <text x="${((x2 + x3) / 2).toFixed(2)}" y="${(fy + 49).toFixed(2)}" font-size="6.4" text-anchor="middle" fill="#4b5c69">[${esc(d.right_base_cab_in.measure_boundary)}]</text>

      <!-- Overall Wall Width String -->
      <line x1="${x0.toFixed(2)}" y1="${(fy + 64).toFixed(2)}" x2="${xEnd.toFixed(2)}" y2="${(fy + 64).toFixed(2)}" stroke="#10202b" stroke-width="1.3"/>
      <text x="${((x0 + xEnd) / 2).toFixed(2)}" y="${(fy + 78).toFixed(2)}" font-size="8.8" text-anchor="middle" font-weight="700" fill="${m.scribe < 0 ? '#b91c1c' : '#10202b'}">
        ${isEs ? 'MURO OESTE' : 'WEST WALL'}: ${esc(toFrac16(m.wallW))} [${esc(d.wall_width_in.measure_boundary)}] · ${esc(scribeStatus)}
      </text>
      <text x="${((x0 + xEnd) / 2).toFixed(2)}" y="${(fy + 93).toFixed(2)}" font-size="7.3" text-anchor="middle" font-weight="700" fill="#b91c1c">${esc(S.gas_zone)}</text>

      <!-- RIGHT ARCHITECTURAL INFO COLUMN (x = 514..896) -->

      <!-- Panel A: True-Scale Key Plan (scaleX === scaleY) + Mandatory N/S/E/W Compass Rose -->
      <rect x="514" y="76" width="382" height="178" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.1"/>
      <text x="526" y="94" font-size="8.8" font-weight="700" fill="#10202b">${esc(S.kp_title)}</text>

      <!-- True-Scale Kitchen Polygon Outline (147" x 126" at uniform 0.86 px/in) -->
      <polygon points="${kpx(31.5)},${kpy(0)} ${kpx(147)},${kpy(0)} ${kpx(147)},${kpy(126)} ${kpx(0)},${kpy(126)} ${kpx(0)},${kpy(66.25)} ${kpx(31.5)},${kpy(66.25)}"
               fill="#ffffff" stroke="#64748b" stroke-width="1.3"/>
      <line x1="${kpx(31.5)}" y1="${kpy(0)}" x2="${kpx(31.5)}" y2="${kpy(66.25)}" stroke="#15539e" stroke-width="4.5"/>
      <circle cx="${kpx(31.5)}" cy="${kpy(66.25)}" r="3.4" fill="#b91c1c"/>
      <text x="${(Number(kpx(31.5)) + 8).toFixed(1)}" y="${kpy(38)}" font-size="7.6" font-weight="700" fill="#15539e">${esc(S.kp_west)}</text>
      <text x="${kpx(90)}" y="${(Number(kpy(0)) + 12).toFixed(1)}" font-size="7.0" text-anchor="middle" fill="#475569">${esc(S.kp_n)}</text>
      <text x="${kpx(78)}" y="${(Number(kpy(126)) - 6).toFixed(1)}" font-size="7.0" text-anchor="middle" fill="#475569">${esc(S.kp_s)}</text>
      <text x="${(Number(kpx(147)) - 4).toFixed(1)}" y="${kpy(64)}" font-size="7.0" text-anchor="end" fill="#475569">${esc(S.kp_e)}</text>

      <!-- Crisp N/S/E/W Compass Rose -->
      <g transform="translate(816, 154)">
        <circle cx="0" cy="0" r="36" fill="#ffffff" stroke="#334155" stroke-width="1.2"/>
        <circle cx="0" cy="0" r="31" fill="none" stroke="#cbd5e1" stroke-width="0.7" stroke-dasharray="2,2"/>
        <polygon points="0,-28 6,-6 0,-11 -6,-6" fill="#10202b"/>
        <polygon points="0,28 6,6 0,11 -6,6" fill="#94a3b8"/>
        <polygon points="28,0 6,6 11,0 6,-6" fill="#94a3b8"/>
        <polygon points="-28,0 -6,6 -11,0 -6,-6" fill="#15539e"/>
        <text x="0" y="-39" font-size="9.5" text-anchor="middle" font-weight="700" fill="#10202b">N</text>
        <text x="0" y="47" font-size="8.5" text-anchor="middle" font-weight="700" fill="#475569">S</text>
        <text x="44" y="3" font-size="8.5" text-anchor="middle" font-weight="700" fill="#475569">E</text>
        <rect x="-56" y="-8" width="16" height="15" rx="2" fill="#15539e"/>
        <text x="-48" y="3" font-size="8.5" text-anchor="middle" font-weight="700" fill="#ffffff">W</text>
      </g>
      <text x="526" y="232" font-size="7.5" font-weight="700" fill="#10202b">${esc(S.kp_origin)}</text>
      <text x="526" y="245" font-size="7.2" fill="${m.floorInstalled ? '#2f4f42' : '#b91c1c'}" font-weight="700">${m.floorInstalled
        ? (isEs ? 'Piso terminado instalado · 0" ajuste' : 'Finished floor installed · 0" offset')
        : `${isEs ? 'Subpiso desnudo (+t)' : 'Bare subfloor (+t)'} = ${esc(toFrac16(m.floorT))} [${esc(d.floor_buildup_t_in.verified)}]`}</text>

      <!-- Panel B: Live Recalculated Measurements & Takeoff Summary -->
      <rect x="514" y="266" width="382" height="248" rx="4" fill="#ffffff" stroke="#94a3b8" stroke-width="1.1"/>
      <rect x="514" y="266" width="382" height="22" rx="4" fill="#f1f5f9"/>
      <text x="526" y="281" font-size="8.6" font-weight="700" fill="#15539e">${esc(S.callouts_title)}</text>

      <text x="526" y="304" font-size="8.0" font-weight="700" fill="${passColor}">1. ${isEs ? 'Libramiento Campana' : 'Hood Clearance'}: ${esc(clearText)}</text>
      <text x="526" y="316" font-size="7.2" fill="#4b5c69">${isEs ? 'Línea A' : 'Line A'} = ${esc(toFrac16(m.hoodA))} ${ffTag} (${esc(toFrac16(m.hoodA + m.floorT))} ${sfTag})</text>

      <text x="526" y="336" font-size="8.0" font-weight="700" fill="#dc2626">2. ${isEs ? 'Ojales Línea B (+9-9/16")' : 'Line B Hanger Screws (+9-9/16")'}: ${esc(toFrac16(m.lineB))} ${ffTag}</text>
      <text x="526" y="348" font-size="7.2" fill="#4b5c69">${isEs ? 'Sobre Subpiso (+t)' : 'Above Subfloor (+t)'}: ${esc(toFrac16(m.lineB + m.floorT))} · 9-27/32" ${isEs ? 'sep. en' : 'spread on'} C/L ${esc(toFrac16(m.clX))}</text>

      <text x="526" y="368" font-size="8.0" font-weight="700" fill="#8f4a16">3. ${isEs ? 'Refuerzos' : 'Backing Bands'}: ${esc(toFrac16(m.lowBlkMin))}–${esc(toFrac16(m.lowBlkMax))} &amp; ${esc(toFrac16(m.upBlkMin))}–${esc(toFrac16(m.ceilH))}</text>
      <text x="526" y="380" font-size="7.2" fill="#4b5c69">${isEs ? 'Subpiso (+t)' : 'Subfloor (+t)'}: ${esc(toFrac16(m.lowBlkMin + m.floorT))}–${esc(toFrac16(m.lowBlkMax + m.floorT))} &amp; ${esc(toFrac16(m.upBlkMin + m.floorT))}–${esc(toFrac16(m.ceilH + m.floorT))}</text>

      <text x="526" y="400" font-size="8.0" font-weight="700" fill="#15539e">4. ${isEs ? 'Claro a Techo' : 'Ceiling Gap'}: ${esc(toFrac16(m.gapMin))}–${esc(toFrac16(m.gapMax))} (${esc(gapChoiceLbl)})</text>
      <text x="526" y="412" font-size="7.2" fill="#4b5c69">${isEs ? 'Remate Viking' : 'Rear Trim'}: ${esc(rearTrimShort)} · ${isEs ? 'Cajón Izq.' : 'Left Chase'}: ${esc(m.leftChase === null ? tr.measure_on_site : toFrac16(m.leftChase))}</text>

      <line x1="526" y1="423" x2="884" y2="423" stroke="#cbd5e1" stroke-width="0.8"/>
      <text x="526" y="438" font-size="8.0" font-weight="700" fill="#2f4f42">5. ${isEs ? 'Azulejo (0 Metal / 0 Precios)' : 'Wall Tile (Zero Metal / Zero Prices)'}: ${tk.tile_net_sqft} → ${tk.tile_gross_sqft} sq ft (+${tk.waste_pct}%)</text>
      <text x="526" y="450" font-size="7.0" fill="#4b5c69">${isEs ? 'Borde Sur' : 'South Edge'}: ${esc(isEs ? tk.south_edge_label_es : tk.south_edge_label_en)} · ${isEs ? 'Norte 90°: Silicón' : 'North 90°: Silicone only'}</text>

      <text x="526" y="472" font-size="7.8" font-weight="700" fill="#475569">6. ${isEs ? 'Molduras Originales (Separadas)' : 'Existing Original Trim (Separate)'}: ${isEs ? 'Zoclo' : 'Base'} ${esc(toFrac16(baseH))} · ${isEs ? 'Riel' : 'Rail'} ${esc(toFrac16(railH))}</text>
      <text x="526" y="484" font-size="7.1" fill="#4b5c69">Hardie 0.42": ${tk.backer_sheets_3x5} ${isEs ? 'hojas' : 'sheets'} · ${isEs ? 'Refuerzo' : 'Blocking'}: ${tk.blocking_total_lf} LF · ${isEs ? 'Chambranas: MEDIR' : 'Casings: MEASURE'}</text>

      <text x="526" y="504" font-size="7.3" font-weight="700" fill="#334155">${isEs ? 'Cubierta' : 'Counter'} ${esc(toFrac16(m.counterH))} ${ffTag} (${esc(toFrac16(m.counterH + m.floorT))} ${sfTag}) · W1=${esc(toFrac16(m.w1X))}, W2=${esc(toFrac16(m.w2X))}</text>

      <!-- Panel C: Symbols & Measure Boundaries -->
      <rect x="514" y="526" width="382" height="186" rx="4" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.1"/>
      <text x="526" y="544" font-size="8.8" font-weight="700" fill="#10202b">${esc(S.legend_title)}</text>

      <rect x="526" y="554" width="18" height="11" fill="url(#woodHatch)" stroke="#8f4a16" stroke-width="1"/>
      <text x="552" y="563" font-size="7.5" fill="#10202b">${esc(S.leg_blk)}</text>

      <rect x="526" y="574" width="18" height="11" fill="#e0f2fe" stroke="#0369a1" stroke-width="1" stroke-dasharray="3,2"/>
      <text x="552" y="583" font-size="7.5" fill="#10202b">${esc(S.leg_duct)}</text>

      <rect x="526" y="594" width="18" height="11" fill="#dbeafe" stroke="#15539e" stroke-width="0.9" stroke-dasharray="3,2"/>
      <text x="552" y="603" font-size="7.5" fill="#10202b">${esc(S.leg_valid)}</text>

      <rect x="526" y="614" width="18" height="11" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.1"/>
      <text x="552" y="623" font-size="7.5" fill="#b91c1c" font-weight="700">${esc(S.leg_clash)}</text>

      <rect x="526" y="634" width="18" height="11" fill="#dcfce7" stroke="#15803d" stroke-width="1.1"/>
      <text x="552" y="643" font-size="7.5" fill="#166534">${esc(S.leg_canopy)}</text>

      <rect x="526" y="654" width="18" height="11" fill="url(#amberHatch)" stroke="#d97706" stroke-width="1" stroke-dasharray="3,2"/>
      <text x="552" y="663" font-size="7.5" fill="#92400e" font-weight="700">${esc(S.leg_measure)}</text>

      <line x1="526" y1="678" x2="884" y2="678" stroke="#cbd5e1" stroke-width="0.8"/>
      <text x="526" y="694" font-size="7.1" font-family="monospace" fill="#334155">${esc(S.leg_bounds)}</text>

      <!-- Panel D: Holds & Pins Box -->
      <rect x="514" y="724" width="382" height="134" rx="4" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.1"/>
      <text x="526" y="742" font-size="8.6" font-weight="700" fill="#991b1b">${esc(S.holds_title)}</text>
      <text x="526" y="760" font-size="7.6" fill="#7f1d1d">${esc(S.holds_l1)}</text>
      <text x="526" y="776" font-size="7.6" fill="#7f1d1d">${esc(S.holds_l2)}</text>
      <text x="526" y="792" font-size="7.6" fill="#7f1d1d">${esc(S.holds_l3)}</text>
      <text x="526" y="808" font-size="7.6" fill="#7f1d1d">${esc(S.holds_l4)}</text>
      <line x1="526" y1="822" x2="884" y2="822" stroke="#fca5a5" stroke-width="0.8"/>
      <text x="526" y="841" font-size="7.8" font-weight="700" fill="#10202b">
        ${isEs ? 'Comentarios Adjuntos Activos' : 'Active Attached Callouts'}: ${(state.pins || []).length} · ${isEs ? 'Cambios Pendientes EOD' : 'Pending EOD Revisions'}: ${(tailnetState.pendingEod || []).length}
      </text>

      <!-- Dynamic True Bar Scale -->
      <text x="${barX}" y="${barY - 14}" font-size="8.2" font-weight="700" fill="#10202b">${esc(S.scale_lbl)}</text>
      <rect x="${barX}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#10202b" stroke="#10202b"/>
      <rect x="${(barX + ftPx).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#ffffff" stroke="#10202b"/>
      <rect x="${(barX + ftPx * 2).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#10202b" stroke="#10202b"/>
      <rect x="${(barX + ftPx * 3).toFixed(1)}" y="${barY - 6}" width="${ftPx.toFixed(1)}" height="8" fill="#ffffff" stroke="#10202b"/>
      <text x="${barX}" y="${barY + 14}" font-size="8.0" text-anchor="middle">0'</text>
      <text x="${(barX + ftPx).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">1'</text>
      <text x="${(barX + ftPx * 2).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">2'</text>
      <text x="${(barX + ftPx * 3).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">3'</text>
      <text x="${(barX + ftPx * 4).toFixed(1)}" y="${barY + 14}" font-size="8.0" text-anchor="middle">4'</text>

      <!-- Architectural Title Block -->
      <rect x="16" y="962" width="888" height="138" fill="#f8fafc" stroke="#10202b" stroke-width="1.4"/>
      <line x1="316" y1="962" x2="316" y2="1100" stroke="#10202b" stroke-width="1.1"/>
      <line x1="654" y1="962" x2="654" y2="1100" stroke="#10202b" stroke-width="1.1"/>

      <text x="28" y="988" font-size="11.2" font-weight="700" fill="#10202b">${esc(S.tb_proj)}</text>
      <text x="28" y="1008" font-size="9.0" fill="#334155">${esc(S.tb_city)}</text>
      <text x="28" y="1032" font-size="7.8" fill="#4b5c69">${esc(S.tb_src)}</text>
      <text x="28" y="1050" font-size="7.8" fill="#4b5c69">${isEs ? 'Hoja de Cuarto' : 'Room Spec'}: ${esc(state.governing_spec)}</text>
      <text x="28" y="1084" font-size="7.4" fill="#4b5c69">${isEs ? 'Guías Relacionadas: Muro Estufa + Planta de Cocina' : 'Companions: West Range Wall Guide + Kitchen Floor Plan'}</text>

      <text x="330" y="990" font-size="12.0" font-weight="700" fill="#15539e">${esc(S.tb_title)}</text>
      <text x="330" y="1010" font-size="8.8" fill="#10202b">${esc(S.tb_equip)}</text>
      <text x="330" y="1034" font-size="8.5" font-weight="700" fill="#b91c1c">${esc(S.tb_status)}</text>
      <rect x="330" y="1050" width="310" height="34" rx="3" fill="${hasUnsyncedLocalEdits ? '#fffbeb' : '#e8f1fb'}" stroke="${hasUnsyncedLocalEdits ? '#d97706' : '#15539e'}" stroke-width="1"/>
      <text x="340" y="1064" font-size="7.6" font-weight="700" fill="#10202b">${isEs ? 'SELLO DE REVISIÓN:' : 'REVISION STAMP:'}</text>
      <text x="340" y="1077" font-size="8.0" font-weight="700" fill="${hasUnsyncedLocalEdits ? '#b45309' : '#15539e'}">${esc(stamp)}</text>

      <text x="668" y="990" font-size="9.2" font-weight="700" fill="#10202b">${esc(S.tb_scale)}</text>
      <text x="668" y="1012" font-size="8.4" fill="#334155">${esc(S.tb_datums)}</text>
      <text x="668" y="1034" font-size="8.4" fill="#334155">${isEs ? 'Espesor piso t' : 'Floor t'} = ${esc(toFrac16(m.floorT))} (${esc(d.floor_buildup_t_in.verified)})</text>
      <text x="668" y="1058" font-size="8.0" font-weight="700" fill="#10202b">${esc(S.tb_lang)}</text>
      <text x="668" y="1084" font-size="7.4" fill="#4b5c69">${isEs ? 'Brújula: Muro OESTE · ← Sur 0" | Norte →' : 'Compass: WEST wall · ← South 0" | North →'}</text>

      <!-- Persistent Circle-to-Correct Attached Comment Callouts Layer -->
      <g id="ks4-pins-layer">${pinsMarkup}</g>
    `;

    syncCanvasSize();
  }

  /* ── Render Clashes, Live Mark Table, Pills, Forms & EOD Drawer ──── */
  function renderStatusPills() {
    const m = computeDerived();
    const tr = I18N[currentLang];

    const vikingPill = document.getElementById('viking-pill');
    if (vikingPill) {
      vikingPill.className = `pill ${m.vikingPass ? 'pill-pass' : 'pill-fail'}`;
      vikingPill.textContent = m.vikingPass
        ? `${currentLang === 'es' ? 'Viking 30"–36": CUMPLE' : 'Viking 30"–36": PASS'} (${toFrac16(m.clearance)})`
        : `${currentLang === 'es' ? 'Viking 30"–36": FALLA' : 'Viking 30"–36": FAIL'} (${toFrac16(m.clearance)} · ${currentLang === 'es' ? 'fuera por' : 'off by'} ${toFrac16(m.vikingDelta)})`;
    }

    const gapPill = document.getElementById('gap-pill');
    if (gapPill) {
      const opt = state.options.ceiling_gap_solution;
      gapPill.className = `pill ${opt === 'open_tbd' ? 'pill-warn' : 'pill-info'}`;
      const tag = opt === 'option_a_soffit' ? (currentLang === 'es' ? 'Caja pintada' : 'Painted box') : opt === 'option_b_ext_z1c00sa' ? 'Z1C-00SA' : (currentLang === 'es' ? 'ABIERTO' : 'OPEN');
      gapPill.textContent = `${currentLang === 'es' ? 'Claro Techo' : 'Ceiling Gap'}: ${toFrac16(m.gapMin)}–${toFrac16(m.gapMax)} (${tag})`;
    }

    const scribePill = document.getElementById('scribe-pill');
    if (scribePill) {
      scribePill.className = `pill ${m.scribe < 0 ? 'pill-fail' : 'pill-info'}`;
      scribePill.textContent = `${currentLang === 'es' ? 'Tramo' : 'Run'}: ${toFrac16(m.runSum)} / ${toFrac16(m.wallW)} (${m.scribe < 0 ? 'OVERFLOW ' + toFrac16(Math.abs(m.scribe)) : '+' + toFrac16(m.scribe)})`;
    }

    const revBadge = document.getElementById('rev-badge');
    if (revBadge) revBadge.textContent = state.base_rev || 'rev-20261120-001';

    const syncPill = document.getElementById('sync-stamp-pill');
    if (syncPill) {
      syncPill.className = `pill ${hasUnsyncedLocalEdits ? 'pill-warn' : 'pill-pass'}`;
      syncPill.textContent = computeRevisionStamp();
    }

    const tailBadge = document.getElementById('tailnet-badge');
    const modePill = document.getElementById('editor-mode-pill');
    const saveBtn = document.getElementById('btn-save-tailnet');
    const saveHint = document.getElementById('save-hint');
    if (tailnetState.verified) {
      if (tailBadge) {
        tailBadge.className = 'pill pill-pass';
        tailBadge.textContent = `${tr.tailnet_live}${tailnetState.user ? ' · ' + tailnetState.user : ''}`;
      }
      if (modePill) {
        modePill.className = 'pill pill-pass';
        modePill.textContent = tr.mode_live;
      }
      if (saveBtn) saveBtn.disabled = false;
      if (saveHint) saveHint.textContent = tr.save_hint_on;
    } else {
      if (tailBadge) {
        tailBadge.className = 'pill pill-neutral';
        tailBadge.textContent = tr.tailnet_off;
      }
      if (modePill) {
        modePill.className = 'pill pill-neutral';
        modePill.textContent = tr.mode_local;
      }
      if (saveBtn) saveBtn.disabled = true;
      if (saveHint) saveHint.textContent = tr.save_hint_off;
    }
  }

  function renderClashes() {
    const grid = document.getElementById('clashes-grid');
    if (!grid) return;
    /* Immutable flagged_clashes from baseline/data — NEVER auto-resolved */
    const list = (state.flagged_clashes && state.flagged_clashes.length)
      ? state.flagged_clashes
      : BASELINE_KS4_DATA.flagged_clashes;

    grid.innerHTML = list.map((c) => {
      const sevClass = c.severity === 'MEDIUM' ? 'sev-medium' : 'sev-high';
      const pillClass = c.severity === 'MEDIUM' ? 'pill-warn' : 'pill-fail';
      const title = currentLang === 'es' ? (c.title_es || c.id) : (c.title_en || c.id);
      const body = currentLang === 'es' ? (c.es || c.en) : (c.en || c.es);
      return `
        <article class="clash-card ${sevClass}" data-clash-id="${esc(c.id)}">
          <div class="clash-card-head">
            <span><strong>${esc(title)}</strong></span>
            <span class="pill ${pillClass}">${esc(c.severity)}</span>
          </div>
          <div>${esc(body)}</div>
        </article>`;
    }).join('');
  }

  function renderMarkTable() {
    const tbody = document.getElementById('marks-tbody');
    const tPill = document.getElementById('marks-t-pill');
    if (!tbody) return;

    const m = computeDerived();
    const d = state.dimensions;
    const es = currentLang === 'es';

    if (tPill) {
      tPill.className = `pill ${m.floorInstalled ? 'pill-pass' : (d.floor_buildup_t_in.verified === 'MEASURE_ON_SITE' ? 'pill-warn' : 'pill-pass')}`;
      tPill.textContent = m.floorInstalled
        ? (es ? 'Piso terminado instalado · 0" ajuste' : 'Finished floor already down · 0" offset')
        : `${es ? 'Subpiso desnudo (+t)' : 'Bare subfloor (+t)'} = ${toFrac16(m.floorT)} (${d.floor_buildup_t_in.verified})`;
    }

    const rows = [
      {
        name: es ? 'Franja Gas + 120V Trasera (Estufa Viking)' : 'Rear Gas + 120V Utility Band (Viking Range)',
        aff: '0-9/16" – 4-15/16"',
        sf: `${toFrac16(0.5625 + m.floorT)} – ${toFrac16(4.9375 + m.floorT)}`,
        horiz: `${toFrac16(m.leftCab)} – ${toFrac16(m.leftCab + m.rangeW)} (${es ? 'libre antivuelco' : 'clear of anti-tip'})`,
        boundary: 'aff / subfloor',
        prov: 'LOCKED'
      },
      {
        name: es ? 'Soporte Antivuelco de Estufa' : 'Range Anti-Tip Bracket',
        aff: es ? 'Medida (A) + 1/4"' : 'Meas (A) + 1/4"',
        sf: es ? '(A + 1/4") + t' : '(A + 1/4") + t',
        horiz: `${toFrac16(m.antitipX)} (${es ? '22-1/4" izq. borde der.' : '22-1/4" L of R edge'})`,
        boundary: 'aff',
        prov: 'MEASURE_ON_SITE',
        rowClass: 'row-measure'
      },
      {
        name: es ? 'Cubierta Terminada (remate lateral +3/8")' : 'Finished Countertop (side trim +3/8")',
        aff: toFrac16(m.counterH),
        sf: toFrac16(m.counterH + m.floorT),
        horiz: `0"–${toFrac16(m.leftCab)} & ${toFrac16(m.leftCab + m.rangeW)}–${toFrac16(m.runSum)}`,
        boundary: d.counter_height_in.measure_boundary,
        prov: d.counter_height_in.verified
      },
      {
        name: es ? 'Contactos Barra Izq. y Der. (20A, aro 1")' : 'Counter Outlets Left & Right (20A, 1" ring)',
        aff: `${toFrac16(m.counterH + 5)} / ${toFrac16(m.counterH + 8)}`,
        sf: `${toFrac16(m.counterH + 5 + m.floorT)} / ${toFrac16(m.counterH + 8 + m.floorT)}`,
        horiz: `W1 = ${toFrac16(m.w1X)}, W2 = ${toFrac16(m.w2X)}`,
        boundary: 'aff',
        prov: 'VERIFY_ON_SITE'
      },
      {
        name: es ? 'Línea A — Base Campana (30"–36" sobre estufa)' : 'Line A — Hood Bottom (30"–36" above cooktop)',
        aff: `${toFrac16(m.hoodA)} (${m.vikingPass ? (es ? 'CUMPLE' : 'PASS') : (es ? 'FALLA' : 'FAIL')})`,
        sf: toFrac16(m.hoodA + m.floorT),
        horiz: `C/L ${toFrac16(m.clX)} (${toFrac16(m.clX - (state.appliances.hood.width_in || 29.875) / 2)}–${toFrac16(m.clX + (state.appliances.hood.width_in || 29.875) / 2)})`,
        boundary: d.hood_bottom_aff_in.measure_boundary,
        prov: d.hood_bottom_aff_in.verified,
        rowClass: m.vikingPass ? '' : 'row-fail'
      },
      {
        name: es ? 'Línea B — Ojales Soporte (+9-9/16")' : 'Line B — Hanger Keyholes (+9-9/16")',
        aff: toFrac16(m.lineB),
        sf: toFrac16(m.lineB + m.floorT),
        horiz: `C/L ${toFrac16(m.clX)} (±4-59/64" · 9-27/32" ${es ? 'sep.' : 'spread'})`,
        boundary: 'aff',
        prov: 'DERIVED'
      },
      {
        name: es ? 'Refuerzo Inferior Campana (2× / triplay 3/4")' : 'Lower Hood Backing Band (2× / 3/4" ply)',
        aff: `${toFrac16(m.lowBlkMin)} – ${toFrac16(m.lowBlkMax)}`,
        sf: `${toFrac16(m.lowBlkMin + m.floorT)} – ${toFrac16(m.lowBlkMax + m.floorT)}`,
        horiz: `${es ? 'Centrado en' : 'Across'} C/L ${toFrac16(m.clX)} + 1 ${es ? 'claro L/R' : 'bay L/R'}`,
        boundary: d.lower_blocking_min_aff_in.measure_boundary,
        prov: d.lower_blocking_min_aff_in.verified
      },
      {
        name: es ? 'Refuerzo Superior Cubreducto (continuo)' : 'Upper Duct-Cover Backing (continuous)',
        aff: `${toFrac16(m.upBlkMin)} – ${toFrac16(m.ceilH)}`,
        sf: `${toFrac16(m.upBlkMin + m.floorT)} – ${toFrac16(m.ceilH + m.floorT)}`,
        horiz: `${es ? 'Continuo en' : 'Continuous across'} C/L ${toFrac16(m.clX)} + 1 ${es ? 'claro L/R' : 'bay L/R'}`,
        boundary: d.upper_blocking_min_aff_in.measure_boundary,
        prov: d.upper_blocking_min_aff_in.verified
      },
      {
        name: es ? 'Techo Cocina + Claro Ducto 8"–10"' : 'Kitchen Ceiling + 8"–10" Clear Duct Bay',
        aff: toFrac16(m.ceilH),
        sf: toFrac16(m.ceilH + m.floorT),
        horiz: `C/L ${toFrac16(m.clX)} (${es ? 'ducto rígido liso 6"' : '6" rigid smooth duct'})`,
        boundary: d.ceiling_height_in.measure_boundary,
        prov: d.ceiling_height_in.verified
      },
      {
        name: es ? 'Cajón Izquierdo Existente de Tuberías' : 'Existing Left Pipe/Flue Chase',
        aff: es ? 'Piso a techo' : 'Floor to ceiling',
        sf: es ? 'Piso a techo' : 'Floor to ceiling',
        horiz: m.leftChase === null ? (es ? 'MEDIR EN OBRA (0" Sur)' : 'MEASURE ON SITE (0" South)') : `0" – ${toFrac16(m.leftChase)}`,
        boundary: d.left_chase_width_in.measure_boundary,
        prov: d.left_chase_width_in.verified,
        rowClass: m.leftChase === null ? 'row-measure' : ''
      }
    ];

    tbody.innerHTML = rows.map((r) => `
      <tr class="${r.rowClass || ''}">
        <td><strong>${esc(r.name)}</strong></td>
        <td>${esc(r.aff)}</td>
        <td><strong>${esc(r.sf)}</strong></td>
        <td>${esc(r.horiz)}</td>
        <td><span class="boundary-tag">${esc(r.boundary)}</span> <span class="pill pill-neutral">${esc(r.prov)}</span></td>
      </tr>
    `).join('');
  }

  function renderTakeoff() {
    const grid = document.getElementById('takeoff-grid');
    const pill = document.getElementById('takeoff-waste-pill');
    if (!grid) return;

    const tk = computeTakeoff();
    const es = currentLang === 'es';
    if (pill) {
      pill.textContent = `${es ? 'Margen' : 'Waste Factor'}: +${tk.waste_pct}%`;
    }

    const boxLine = tk.tile_boxes_proposed !== null
      ? (es
        ? `<strong>${tk.tile_boxes_proposed} cajas propuestas</strong> (${tk.tile_box_sqft} pies²/caja)`
        : `<strong>${tk.tile_boxes_proposed} proposed boxes</strong> (${tk.tile_box_sqft} sq ft/box)`)
      : (es ? 'Ingresa pies²/caja arriba para calcular cajas' : 'Enter sq ft/box above to calculate cartons');

    const extraNote = tk.tile_soffit_extra_sqft > 0
      ? (es ? ` · +${tk.tile_soffit_extra_sqft} pies² cajillo` : ` · +${tk.tile_soffit_extra_sqft} sq ft soffit sides`)
      : '';
    const dedNote = tk.tile_chimney_deduct_sqft > 0
      ? (es ? ` · −${tk.tile_chimney_deduct_sqft} pies² tiro` : ` · −${tk.tile_chimney_deduct_sqft} sq ft chimney`)
      : '';

    const prodLine = tk.selected_tile_product && tk.selected_tile_product.name
      ? `<div class="takeoff-card-sub"><strong>${esc(tk.selected_tile_product.name)}</strong>${tk.selected_tile_product.width_in && tk.selected_tile_product.height_in ? ` (${tk.selected_tile_product.width_in}"×${tk.selected_tile_product.height_in}"${tk.selected_tile_product.thickness_in ? ` · ${tk.selected_tile_product.thickness_in}"` : ''})` : ''}</div>`
      : (state.takeoff_settings.tile_size_key
        ? `<div class="takeoff-card-sub"><strong>${esc(state.takeoff_settings.tile_size_key.replace('x', '"×') + '"')}</strong> · ${esc(state.takeoff_settings.tile_orientation || 'horizontal')}</div>`
        : `<div class="takeoff-card-sub">${es ? 'Azulejo seleccionado: — (elige medida o busca producto)' : 'Selected tile: — (pick size or look up product)'}</div>`);

    grid.innerHTML = `
      <article class="takeoff-card card-primary" data-takeoff-card="tile">
        <div class="takeoff-card-title">${es ? 'Azulejo Muro de Estufa' : 'Statement Wall Tile'}</div>
        <div class="takeoff-card-big">${tk.tile_gross_sqft} sq ft</div>
        ${prodLine}
        <div class="takeoff-card-sub">${es ? 'Neto' : 'Net'}: ${tk.tile_net_sqft} sq ft (+${tk.waste_pct}%)${extraNote}${dedNote}</div>
        <div class="takeoff-card-sub">${boxLine}</div>
      </article>

      <article class="takeoff-card" data-takeoff-card="backer">
        <div class="takeoff-card-title">${es ? 'Panel Cemento 0.42" + Tablaroca 1/2"' : '0.42" HardieBacker + 1/2" Drywall'}</div>
        <div class="takeoff-card-big">${tk.backer_sheets_3x5} ${es ? 'hojas (3\'×5\')' : 'sheets (3\'×5\')'}</div>
        <div class="takeoff-card-sub">${es ? 'Neto' : 'Net'}: ${tk.backer_net_sqft} sq ft · ${es ? 'Bruto +10%' : 'Gross +10%'}: ${tk.backer_gross_sqft} sq ft</div>
        <div class="takeoff-card-sub">${es ? 'Tablaroca 1/2" (0.50") a Hardie 0.42" — SIN calzas (~1/16" pasta en junta)' : '1/2" drywall (0.50") to 0.42" Hardie — NO stud shims (~1/16" skim at seam)'}</div>
      </article>

      <article class="takeoff-card" data-takeoff-card="blocking">
        <div class="takeoff-card-title">${es ? 'Refuerzo Madera y Muro Bajo' : 'Solid Blocking & Lower Paint'}</div>
        <div class="takeoff-card-big">${tk.blocking_total_lf} LF (${tk.blocking_8ft_sticks} × 8')</div>
        <div class="takeoff-card-sub">${es ? 'Franjas 68"–86" y 104"–Techo (claro ducto 8"–10" libre)' : 'Bands 68"–86" & 104"–Ceil (8"–10" duct bay clear)'}</div>
        <div class="takeoff-card-sub">${es ? 'Sellador/pintura bajo cubierta' : 'Lower wall primer/paint'}: ${tk.primer_paint_gallons_min} gal (${tk.lower_drywall_sqft} sq ft)</div>
      </article>

      <article class="takeoff-card" data-takeoff-card="edge">
        <div class="takeoff-card-title">${es ? 'Remate Sin Metal (Cero Schluter)' : 'Zero-Metal Edge & Silicone'}</div>
        <div class="takeoff-card-big">${esc(es ? tk.south_edge_label_es : tk.south_edge_label_en)}</div>
        <div class="takeoff-card-sub">${es ? 'Sur (muro pintado):' : 'South (painted return):'} ${esc(es ? tk.south_edge_qty_es : tk.south_edge_qty_en)}</div>
        <div class="takeoff-card-sub">${es ? 'Norte 90° interior: 1 tubo silicón (0 moldura · 0 metal · 0 inglete 45°)' : 'North 90° inside: 1 tube silicone (zero trim · zero metal · no 45° miter)'}</div>
      </article>
    `;
  }

  /* ── Attached Comment Callouts (Per-Comment Mic Dictation + Send to Agent) ── */
  function buildLocalFallbackAnswer(questionText) {
    const q = String(questionText || '').toLowerCase();
    const m = computeDerived();
    const es = currentLang === 'es';
    if (q.includes('hood') || q.includes('campana') || q.includes('height') || q.includes('altura')) {
      return es
        ? `Base de campana planeada: ${toFrac16(m.hoodA)} sobre piso terminado (${toFrac16(m.hoodA + m.floorT)} sobre subpiso). La estufa Viking exige 30"–36" libres sobre la cubierta (66"–72").`
        : `Planned hood bottom: ${toFrac16(m.hoodA)} above finished floor (${toFrac16(m.hoodA + m.floorT)} above subfloor). Viking requires 30"–36" above the cooktop (66"–72").`;
    }
    if (q.includes('tile') || q.includes('azulejo') || q.includes('backer') || q.includes('material')) {
      const tk = computeTakeoff();
      return es
        ? `Cálculo en vivo: ${tk.tile_net_sqft} pies² netos → ${tk.tile_gross_sqft} pies² brutos (+${tk.waste_pct}%) y ${tk.backer_sheets_3x5} hojas HardieBacker 0.42" (sin precios; verificar stock).`
        : `Live takeoff: ${tk.tile_net_sqft} sq ft net → ${tk.tile_gross_sqft} sq ft gross (+${tk.waste_pct}%) and ${tk.backer_sheets_3x5} sheets 0.42" HardieBacker (zero prices; verify stock).`;
    }
    return es
      ? 'Fuera de Tailnet: conéctate a Tailscale de Tisa para consultar al Agente Unidad 4 en vivo (:8791), o guarda el comentario en tu exportación local.'
      : 'Offline: connect to Tisa\'s Tailscale network to query the live Unit 4 Agent (:8791), or keep this note in your local export.';
  }

  async function sendPinToAgent(idx) {
    const pins = state.pins || [];
    const pin = pins[idx];
    if (!pin) return;
    const tr = I18N[currentLang];
    const es = currentLang === 'es';
    const text = (pin.note || '').trim();
    if (!text) {
      showToast(es ? 'Escribe o dicta un comentario antes de enviar.' : 'Enter or dictate a comment before sending.', 'error');
      return;
    }
    if (violatesPrivateFirewall(text)) {
      showToast(tr.firewall_err, 'error');
      return;
    }

    const mode = pin.mode || (pin.intent === 'ask_question' ? 'ask_question' : 'modify_plan');
    if (mode === 'ask_question') {
      try {
        const qUrl = `${voiceOrigin}/api/unit4/knowledge?q=${encodeURIComponent(text)}&room=kitchen-oven-range`;
        const res = await fetchJsonWithTimeout(qUrl, { method: 'GET' }, 4500);
        if (res.ok && res.data) {
          const answer = res.data.answer || res.data.summary || (Array.isArray(res.data.matches) && res.data.matches[0]?.snippet) || JSON.stringify(res.data).slice(0, 260);
          pin.agent_status = 'answered';
          pin.agent_reply = String(answer);
          renderSvg();
          renderPinsList();
          showToast(es ? `Comentario #${idx + 1} respondido por el Agente` : `Comment #${idx + 1} answered by Agent`, 'ok');
          return;
        }
      } catch (_) {
        /* graceful offline fallback below */
      }
      pin.agent_status = 'local_answer';
      pin.agent_reply = buildLocalFallbackAnswer(text);
      renderSvg();
      renderPinsList();
      showToast(es ? 'Respuesta local (fuera de Tailnet)' : 'Local spec note (Offline)', 'ok');
      return;
    }

    /* Modify Plan mode -> apply parsed measurement locally + send to Tailnet :8444 override */
    const parsedCmd = parseSpokenFieldCommand(text);
    const patch = parsedCmd ? deepClone(parsedCmd) : {};
    patch.pin = deepClone(pin);
    patch.voice_note = text;
    if (parsedCmd) {
      applyPatchToLocalState(parsedCmd);
    }

    if (tailnetState.verified) {
      const ok = await saveOverrideToTailnet(patch, text);
      if (ok) {
        if (state.pins[idx]) {
          state.pins[idx].agent_status = 'sent_applied';
          state.pins[idx].agent_reply = es
            ? `Guardado en Tailnet (${lastSavedRevId || state.base_rev})`
            : `Saved to Tailnet (${lastSavedRevId || state.base_rev})`;
        }
        renderSvg();
        renderPinsList();
      }
    } else {
      pin.agent_status = 'local_only';
      pin.agent_reply = es
        ? 'Aplicado en vista previa local. Conéctate a Tailscale de Tisa para enviarlo en vivo (:8444).'
        : 'Applied in local preview only. Connect to Tisa\'s Tailscale network to send live (:8444).';
      hasUnsyncedLocalEdits = true;
      renderAll();
      showToast(es ? 'Guardado en vista local (sin Tailnet)' : 'Saved in local preview (Offline)', 'ok');
    }
  }

  function renderPinsList() {
    const listEl = document.getElementById('pin-list');
    if (!listEl) return;
    const tr = I18N[currentLang];
    const es = currentLang === 'es';
    const pins = state.pins || [];
    if (!pins.length) {
      listEl.innerHTML = '';
      return;
    }
    listEl.innerHTML = pins.map((pin, idx) => {
      const mode = pin.mode || (pin.intent === 'ask_question' ? 'ask_question' : 'modify_plan');
      const statusPill = pin.agent_status === 'answered'
        ? `<span class="pill pill-pass">${es ? 'Respondido' : 'Answered'}</span>`
        : pin.agent_status === 'sent_applied'
          ? `<span class="pill pill-info">${es ? 'Enviado al Agente' : 'Sent to Agent'}</span>`
          : pin.agent_status === 'local_answer' || pin.agent_status === 'local_only'
            ? `<span class="pill pill-warn">${es ? 'Local · Sin Tailnet' : 'Local · Offline'}</span>`
            : `<span class="pill pill-neutral">${es ? 'Borrador' : 'Draft'}</span>`;
      const cls = pin.agent_status === 'answered' ? 'pin-answered' : pin.agent_status === 'sent_applied' ? 'pin-sent' : '';
      return `
        <div class="pin-item ${cls}" data-pin-card="${idx}">
          <div class="eod-item-head">
            <strong>#${idx + 1} · ${esc(pin.author || 'Field')} (${Math.round((pin.cx || 0) * 100)}%, ${Math.round((pin.cy || 0) * 100)}%)</strong>
            ${statusPill}
          </div>
          <textarea class="pin-edit-box" data-pin-text="${idx}" rows="2" aria-label="Comment ${idx + 1}">${esc(pin.note || '')}</textarea>
          <div class="pin-actions-row">
            <select class="pin-mode-select" data-pin-mode="${idx}" aria-label="Action for comment ${idx + 1}">
              <option value="modify_plan" ${mode === 'modify_plan' ? 'selected' : ''}>${esc(tr.pin_mode_modify)}</option>
              <option value="ask_question" ${mode === 'ask_question' ? 'selected' : ''}>${esc(tr.pin_mode_question)}</option>
            </select>
            <button type="button" class="btn btn-sm" data-pin-mic="${idx}">&#127908; ${esc(tr.btn_pin_mic)}</button>
            <button type="button" class="btn btn-sm btn-primary" data-pin-send="${idx}">${esc(tr.btn_pin_send)}</button>
          </div>
          ${pin.agent_reply ? `<div class="pin-agent-answer ${pin.agent_status === 'local_only' || pin.agent_status === 'local_answer' ? 'answer-warn' : ''}">${esc(pin.agent_reply)}</div>` : ''}
        </div>
      `;
    }).join('');

    listEl.querySelectorAll('[data-pin-text]').forEach((ta) => {
      ta.addEventListener('input', () => {
        const i = Number(ta.getAttribute('data-pin-text'));
        if (state.pins[i]) {
          state.pins[i].note = ta.value;
          renderSvg();
        }
      });
    });
    listEl.querySelectorAll('[data-pin-mode]').forEach((sel) => {
      sel.addEventListener('change', () => {
        const i = Number(sel.getAttribute('data-pin-mode'));
        if (state.pins[i]) {
          state.pins[i].mode = sel.value;
          state.pins[i].intent = sel.value === 'ask_question' ? 'ask_question' : 'propose_edit';
          renderSvg();
        }
      });
    });
    listEl.querySelectorAll('[data-pin-mic]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const i = Number(btn.getAttribute('data-pin-mic'));
        toggleVoiceDictation(i);
      });
    });
    listEl.querySelectorAll('[data-pin-send]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const i = Number(btn.getAttribute('data-pin-send'));
        sendPinToAgent(i);
      });
    });
  }

  function renderEodDrawer() {
    const listEl = document.getElementById('eod-list');
    const countPill = document.getElementById('eod-count-pill');
    if (!listEl || !countPill) return;

    const tr = I18N[currentLang];
    const pending = tailnetState.pendingEod || [];
    const localCount = hasUnsyncedLocalEdits ? 1 : 0;
    const total = pending.length + localCount;
    countPill.textContent = `${total} ${currentLang === 'es' ? 'pend.' : 'pending'}`;
    countPill.className = `pill ${total > 0 ? 'pill-warn' : 'pill-pass'}`;

    const items = [];
    if (hasUnsyncedLocalEdits) {
      items.push(`
        <div class="eod-item">
          <div class="eod-item-head">
            <strong>${esc(tr.not_yet_synced)}</strong>
            <span class="pill pill-warn">LOCAL</span>
          </div>
          <div>${currentLang === 'es'
            ? 'Los cambios actuales solo están en vista previa local. Conéctate a Tailnet (:8444) y pulsa Guardar en Tailnet para enviarlos a revisión EOD.'
            : 'Current edits are local preview only. Connect to Tailnet (:8444) and tap Save Live to Tailnet to submit for EOD review.'}</div>
        </div>
      `);
    }

    pending.forEach((entry) => {
      const revId = entry.rev_id || entry.id || 'pending-rev';
      const author = entry.author || 'Field';
      const summary = entry.summary || entry.note_en || entry.note_es || JSON.stringify(entry.patch || {});
      items.push(`
        <div class="eod-item">
          <div class="eod-item-head">
            <strong><code>${esc(revId)}</code> · ${esc(author)}</strong>
            <span class="pill pill-warn">PENDING EOD</span>
          </div>
          <div>${esc(summary)}</div>
          <div class="eod-item-actions">
            <button type="button" class="btn btn-sm btn-essex" data-eod-action="accept" data-rev-id="${esc(revId)}" ${tailnetState.verified ? '' : 'disabled'}>${esc(tr.btn_accept)}</button>
            <button type="button" class="btn btn-sm btn-danger" data-eod-action="reject" data-rev-id="${esc(revId)}" ${tailnetState.verified ? '' : 'disabled'}>${esc(tr.btn_reject)}</button>
          </div>
        </div>
      `);
    });

    listEl.innerHTML = items.length ? items.join('') : `<p class="empty-note">${esc(tr.eod_empty)}</p>`;

    listEl.querySelectorAll('[data-eod-action]').forEach((btn) => {
      btn.addEventListener('click', () => {
        handleEodAction(btn.getAttribute('data-rev-id'), btn.getAttribute('data-eod-action'));
      });
    });
  }

  function populateBoundarySelects() {
    const ids = [
      'bnd-floor-t', 'bnd-wall-w', 'bnd-ceil-h', 'bnd-hood-aff',
      'bnd-left-chase', 'bnd-left-cab', 'bnd-right-cab', 'bnd-counter-h', 'bnd-range-w'
    ];
    ids.forEach((id) => {
      const sel = document.getElementById(id);
      if (!sel || sel.options.length > 0) return;
      BOUNDARY_OPTIONS.forEach((opt) => {
        const o = document.createElement('option');
        o.value = opt;
        o.textContent = opt;
        sel.appendChild(o);
      });
    });
  }

  function syncFormFromState() {
    populateBoundarySelects();
    const d = state.dimensions;
    const setVal = (id, v) => {
      const el = document.getElementById(id);
      if (el) el.value = v === null || v === undefined ? '' : String(v);
    };
    setVal('inp-floor-t', d.floor_buildup_t_in.value);
    setVal('bnd-floor-t', d.floor_buildup_t_in.measure_boundary);
    setVal('inp-wall-w', d.wall_width_in.value);
    setVal('bnd-wall-w', d.wall_width_in.measure_boundary);
    setVal('inp-ceil-h', d.ceiling_height_in.value);
    setVal('bnd-ceil-h', d.ceiling_height_in.measure_boundary);
    setVal('inp-hood-aff', d.hood_bottom_aff_in.value);
    setVal('bnd-hood-aff', d.hood_bottom_aff_in.measure_boundary);
    setVal('inp-left-chase', d.left_chase_width_in.value);
    setVal('bnd-left-chase', d.left_chase_width_in.measure_boundary);
    setVal('inp-left-cab', d.left_base_cab_in.value);
    setVal('bnd-left-cab', d.left_base_cab_in.measure_boundary);
    setVal('inp-right-cab', d.right_base_cab_in.value);
    setVal('bnd-right-cab', d.right_base_cab_in.measure_boundary);
    setVal('inp-counter-h', d.counter_height_in.value);
    setVal('bnd-counter-h', d.counter_height_in.measure_boundary);
    setVal('inp-range-w', d.range_opening_in.value);
    setVal('bnd-range-w', d.range_opening_in.measure_boundary);
    setVal('sel-rear-trim', state.options.rear_trim);
    setVal('sel-ceil-gap', state.options.ceiling_gap_solution);

    const setProv = (id, val) => {
      const el = document.getElementById(id);
      if (!el) return;
      el.textContent = val;
      el.className = `pill ${val === 'MEASURE_ON_SITE' ? 'pill-fail' : val === 'VERIFY_ON_SITE' ? 'pill-warn' : 'pill-info'}`;
    };
    setProv('prov-floor-t', d.floor_buildup_t_in.verified);
    setProv('prov-wall-w', d.wall_width_in.verified);
    setProv('prov-ceil-h', d.ceiling_height_in.verified);
    setProv('prov-hood-aff', d.hood_bottom_aff_in.verified);
    setProv('prov-left-chase', d.left_chase_width_in.verified);

    ensureStateDefaults(state);
    const trim = state.existing_original_trim;
    setVal('inp-trim-baseboard', trim.baseboard_height_in.value);
    setVal('inp-trim-rail', trim.high_picture_rail_height_in.value);
    setVal('inp-trim-door-casing', trim.door_casing_width_in.value);
    setVal('inp-trim-win-casing', trim.window_casing_width_in.value);
    setProv('prov-trim-base', trim.baseboard_height_in.verified);
    setProv('prov-trim-rail', trim.high_picture_rail_height_in.verified);
    setProv('prov-trim-door', trim.door_casing_width_in.verified);
    setProv('prov-trim-win', trim.window_casing_width_in.verified);

    const tk = state.takeoff_settings;
    setVal('inp-waste-pct', tk.waste_pct);
    setVal('inp-box-sqft', tk.tile_box_sqft);
    const chkChim = document.getElementById('chk-deduct-chimney');
    if (chkChim) chkChim.checked = !!tk.deduct_chimney;
    const chkCap = document.getElementById('chk-cap-ceiling');
    if (chkCap) chkCap.checked = !!tk.cap_ceiling;
    const b10 = document.getElementById('btn-waste-10');
    const b15 = document.getElementById('btn-waste-15');
    const b20 = document.getElementById('btn-waste-20');
    if (b10) b10.classList.toggle('btn-primary', Number(tk.waste_pct) === 10);
    if (b15) b15.classList.toggle('btn-primary', Number(tk.waste_pct) === 15);
    if (b20) b20.classList.toggle('btn-primary', Number(tk.waste_pct) === 20);
  }

  function applyUiLanguage() {
    const tr = I18N[currentLang];
    document.documentElement.lang = (window.U4PlanNav && typeof window.U4PlanNav.getLang === 'function') ? window.U4PlanNav.getLang() : currentLang;
    document.title = tr.doc_title;

    const setText = (id, text) => {
      const el = document.getElementById(id);
      if (el) el.textContent = text;
    };
    const setHtml = (id, html) => {
      const el = document.getElementById(id);
      if (el) el.innerHTML = html;
    };

    setText('hdr-title', tr.hdr_title);
    setText('hdr-sub', tr.hdr_sub);
    setText('link-back-room', tr.back_room);
    setText('link-full-floorplan-top', tr.link_full_floorplan);
    setText('btn-lang', tr.btn_lang);
    setText('btn-datum', datumMode === 'both' ? tr.datum_both : datumMode === 'subfloor' ? tr.datum_sf : tr.datum_aff);
    setText('btn-circle-toggle', circleMode ? tr.btn_circle_off : tr.btn_circle_on);
    setText('btn-export-svg', tr.btn_export_svg);
    setText('btn-download-pdf', tr.btn_download_pdf);
    setHtml('hold-banner', tr.hold_html);
    setText('conflict-text', tr.conflict_text);
    setText('btn-reload-latest', tr.btn_reload);
    setText('svg-panel-title', activeView === 'coupled' ? tr.svg_panel_title_coupled : tr.svg_panel_title_elev);
    setText('tab-view-elevation', tr.tab_view_elevation);
    setText('tab-view-coupled', tr.tab_view_coupled);
    setText('link-full-floorplan', tr.link_full_floorplan);
    setText('circle-bar-hint', tr.circle_bar_hint);
    setText('btn-clear-sketch', tr.btn_clear_sketch);
    setText('btn-circle-done', tr.btn_circle_done);
    setText('photo-panel-title', tr.photo_panel_title);
    setText('photo-badge', tr.photo_badge);
    setText('photo-left-lbl', tr.photo_left);
    setText('photo-mid-lbl', tr.photo_mid);
    setText('photo-right-lbl', tr.photo_right);
    setHtml('photo-callouts', tr.photo_callouts.join(''));
    setHtml('concept-disclaimer-box', tr.concept_disclaimer_html);
    setText('clashes-title', tr.clashes_title);
    setText('clashes-lock-pill', tr.clashes_lock_pill);
    setText('marks-title', tr.marks_title);
    setText('th-feature', tr.th_feature);
    setText('th-aff', tr.th_aff);
    setText('th-subfloor', tr.th_subfloor);
    setText('th-horiz', tr.th_horiz);
    setText('th-boundary', tr.th_boundary);
    setText('takeoff-title', tr.takeoff_title);
    setText('takeoff-notice', tr.takeoff_notice);
    setText('lbl-waste-pct', tr.lbl_waste_pct);
    setText('btn-waste-10', tr.btn_waste_10);
    setText('btn-waste-15', tr.btn_waste_15);
    setText('lbl-box-sqft', tr.lbl_box_sqft);
    setText('lbl-deduct-chimney', tr.lbl_deduct_chimney);
    setText('trim-title', tr.trim_title);
    setText('trim-badge', tr.trim_badge);
    ensureStateDefaults(state);
    setText('trim-rule-note', currentLang === 'es' ? state.existing_original_trim.preservation_rule_es : state.existing_original_trim.preservation_rule_en);
    setText('editor-title', tr.editor_title);
    setText('preset-lbl', tr.preset_lbl);
    setText('preset-baseline', tr.preset_baseline);
    setText('preset-fail64', tr.preset_fail64);
    setText('preset-mid70', tr.preset_mid70);
    setText('btn-reset-baseline', tr.btn_reset);
    setText('help-hood-aff', tr.help_hood_aff);
    setText('btn-apply-local', tr.btn_apply_local);
    setText('btn-save-tailnet', tr.btn_save_tailnet);
    setText('btn-export-json', tr.btn_export_json);
    setText('voice-title', tr.voice_title);
    setText('voice-lang-pill', currentLang === 'es' ? 'es-MX' : 'en-US');
    setText('btn-dictate', speechListening && speechTargetPinIdx === null ? tr.btn_dictate_stop : tr.btn_dictate);
    setText('btn-apply-note', tr.btn_apply_note);
    setText('sketch-status-pill', pendingCircleNorm ? tr.sketch_ready : tr.sketch_none);
    setText('eod-title', tr.eod_title);
    setHtml('eod-desc', tr.eod_desc);
    setText('btn-refresh-eod', tr.btn_refresh_eod);

    const tElev = document.getElementById('tab-view-elevation');
    const tCoup = document.getElementById('tab-view-coupled');
    if (tElev) {
      tElev.classList.toggle('active', activeView === 'elevation');
      tElev.setAttribute('aria-selected', String(activeView === 'elevation'));
    }
    if (tCoup) {
      tCoup.classList.toggle('active', activeView === 'coupled');
      tCoup.setAttribute('aria-selected', String(activeView === 'coupled'));
    }

    const scalePill = document.getElementById('scale-pill');
    if (scalePill) {
      scalePill.textContent = currentLang === 'es' ? 'Escala Real 1:1 (X = Y)' : 'True Scale 1:1 (X = Y)';
    }

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const k = el.getAttribute('data-i18n');
      if (tr[k]) el.textContent = tr[k];
    });

    const chaseInput = document.getElementById('inp-left-chase');
    if (chaseInput) chaseInput.placeholder = tr.measure_on_site;
    const doorTrimInput = document.getElementById('inp-trim-door-casing');
    if (doorTrimInput) doorTrimInput.placeholder = tr.measure_on_site;
    const winTrimInput = document.getElementById('inp-trim-win-casing');
    if (winTrimInput) winTrimInput.placeholder = tr.measure_on_site;
    const boxInput = document.getElementById('inp-box-sqft');
    if (boxInput) boxInput.placeholder = tr.box_placeholder;

    const noteInput = document.getElementById('inp-voice-note');
    if (noteInput) noteInput.placeholder = tr.note_placeholder;

    const selRear = document.getElementById('sel-rear-trim');
    if (selRear && selRear.options.length >= 1) {
      selRear.options[0].textContent = tr.opt_trim_1;
    }

    const selGap = document.getElementById('sel-ceil-gap');
    if (selGap && selGap.options.length >= 3) {
      selGap.options[0].textContent = tr.opt_gap_open;
      selGap.options[1].textContent = tr.opt_gap_a;
      selGap.options[2].textContent = tr.opt_gap_b;
    }

    const selIntent = document.getElementById('sel-pin-intent');
    if (selIntent && selIntent.options.length >= 3) {
      selIntent.options[0].textContent = tr.intent_edit;
      selIntent.options[1].textContent = tr.intent_problem;
      selIntent.options[2].textContent = tr.intent_question;
    }
  }

  function renderAll() {
    applyUiLanguage();
    resolveCrossLinks();
    renderSvg();
    renderStatusPills();
    renderClashes();
    renderMarkTable();
    renderStudBayBar();
    renderSubfloorBar();
    renderVisualSteps();
    renderTileSelectionControls();
    renderZeroMetalControls();
    renderProductLookupPanel();
    renderTakeoff();
    renderPinsList();
    renderEodDrawer();
  }

  /* ── Form Reading & Patch Building ────────────────────────────────── */
  function buildPatchFromForm() {
    const numOrNull = (id) => {
      const el = document.getElementById(id);
      if (!el || el.value.trim() === '') return null;
      const n = Number(el.value);
      return Number.isFinite(n) ? n : null;
    };
    const bnd = (id, fallback) => {
      const el = document.getElementById(id);
      return el && el.value ? el.value : fallback;
    };

    const dimSpecs = [
      ['floor_buildup_t_in', 'inp-floor-t', 'bnd-floor-t', true],
      ['wall_width_in', 'inp-wall-w', 'bnd-wall-w', false],
      ['ceiling_height_in', 'inp-ceil-h', 'bnd-ceil-h', false],
      ['hood_bottom_aff_in', 'inp-hood-aff', 'bnd-hood-aff', false],
      ['left_chase_width_in', 'inp-left-chase', 'bnd-left-chase', true],
      ['left_base_cab_in', 'inp-left-cab', 'bnd-left-cab', false],
      ['right_base_cab_in', 'inp-right-cab', 'bnd-right-cab', false],
      ['counter_height_in', 'inp-counter-h', 'bnd-counter-h', false],
      ['range_opening_in', 'inp-range-w', 'bnd-range-w', false]
    ];

    const dimensions = {};
    dimSpecs.forEach(([key, inpId, bndId, allowNull]) => {
      const val = numOrNull(inpId);
      const boundary = bnd(bndId, state.dimensions[key].measure_boundary);
      const cur = state.dimensions[key];
      if (val === null && !allowNull) return;
      if (val !== cur.value || boundary !== cur.measure_boundary) {
        dimensions[key] = {
          value: val,
          measure_boundary: boundary,
          verified: val === null ? 'MEASURE_ON_SITE' : 'FIELD_UPDATE_PENDING_EOD',
          date: new Date().toISOString().slice(0, 10)
        };
      }
    });

    const options = {};
    const rearTrim = document.getElementById('sel-rear-trim')?.value;
    const ceilGap = document.getElementById('sel-ceil-gap')?.value;
    if (rearTrim && rearTrim !== state.options.rear_trim) options.rear_trim = rearTrim;
    if (ceilGap && ceilGap !== state.options.ceiling_gap_solution) options.ceiling_gap_solution = ceilGap;

    const patch = {};
    if (Object.keys(dimensions).length) patch.dimensions = dimensions;
    if (Object.keys(options).length) patch.options = options;
    return patch;
  }

  function applyPatchToLocalState(patch) {
    if (!patch || typeof patch !== 'object') return;
    if (patch.dimensions) {
      Object.keys(patch.dimensions).forEach((k) => {
        if (!state.dimensions[k]) return;
        const upd = patch.dimensions[k];
        if (upd && typeof upd === 'object') {
          if ('value' in upd) state.dimensions[k].value = upd.value;
          if (upd.measure_boundary) state.dimensions[k].measure_boundary = upd.measure_boundary;
          if (upd.verified) state.dimensions[k].verified = upd.verified;
          if (upd.date) state.dimensions[k].date = upd.date;
        }
      });
    }
    if (patch.appliances && patch.appliances.hood && typeof patch.appliances.hood === 'object') {
      if (Number.isFinite(patch.appliances.hood.width_in)) {
        state.appliances.hood.width_in = patch.appliances.hood.width_in;
      }
    }
    if (patch.options) {
      if (patch.options.rear_trim) state.options.rear_trim = patch.options.rear_trim;
      if (patch.options.ceiling_gap_solution) state.options.ceiling_gap_solution = patch.options.ceiling_gap_solution;
      if (patch.options.floor_condition === 'bare_subfloor' || patch.options.floor_condition === 'finished_installed') {
        state.options.floor_condition = patch.options.floor_condition;
      }
    }
    ensureStateDefaults(state);
    if (patch.existing_original_trim) {
      Object.keys(patch.existing_original_trim).forEach((k) => {
        if (!state.existing_original_trim[k] || typeof state.existing_original_trim[k] !== 'object') return;
        const upd = patch.existing_original_trim[k];
        if (upd && typeof upd === 'object') {
          if ('value' in upd) state.existing_original_trim[k].value = upd.value;
          if (upd.verified) state.existing_original_trim[k].verified = upd.verified;
        }
      });
    }
    if (patch.takeoff_settings) {
      if ('waste_pct' in patch.takeoff_settings) state.takeoff_settings.waste_pct = patch.takeoff_settings.waste_pct;
      if ('tile_box_sqft' in patch.takeoff_settings) state.takeoff_settings.tile_box_sqft = patch.takeoff_settings.tile_box_sqft;
      if ('deduct_chimney' in patch.takeoff_settings) state.takeoff_settings.deduct_chimney = !!patch.takeoff_settings.deduct_chimney;
      if (['ceramic_bullnose', 'ceramic_pencil', 'painted_wood_trim', 'glazed_edge_tile'].includes(patch.takeoff_settings.south_edge_trim)) {
        state.takeoff_settings.south_edge_trim = patch.takeoff_settings.south_edge_trim;
      }
      if ('selected_tile_product' in patch.takeoff_settings) {
        state.takeoff_settings.selected_tile_product = sanitizeTileProduct(patch.takeoff_settings.selected_tile_product);
      }
    }
    if (patch.pin) {
      state.pins = state.pins || [];
      state.pins.push(patch.pin);
    }
    /* Immutable flagged_clashes guard: always restore canonical clashes */
    state.flagged_clashes = deepClone(BASELINE_KS4_DATA.flagged_clashes);
    hasUnsyncedLocalEdits = true;
    syncFormFromState();
    renderAll();
  }

  /* ── Circle-to-Correct Touch & Mouse Canvas ───────────────────────── */
  function syncCanvasSize() {
    const svg = document.getElementById('ks4-svg');
    const canvas = document.getElementById('ks4-sketch-canvas');
    if (!svg || !canvas) return;
    const rect = svg.getBoundingClientRect();
    if (rect.width < 10 || rect.height < 10) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.round(rect.width * dpr);
    const h = Math.round(rect.height * dpr);
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
      redrawCanvasStroke();
    }
  }

  function redrawCanvasStroke() {
    const canvas = document.getElementById('ks4-sketch-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (!drawPoints.length) return;
    ctx.save();
    ctx.strokeStyle = '#b91c1c';
    ctx.lineWidth = Math.max(3, canvas.width * 0.0045);
    ctx.lineCap = 'round';
    ctx.lineJoin = 'round';
    ctx.beginPath();
    drawPoints.forEach((pt, i) => {
      const x = pt.nx * canvas.width;
      const y = pt.ny * canvas.height;
      if (i === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();
    ctx.restore();
  }

  function clearSketch() {
    drawPoints = [];
    pendingCircleNorm = null;
    redrawCanvasStroke();
    const pill = document.getElementById('sketch-status-pill');
    if (pill) {
      pill.className = 'pill pill-neutral';
      pill.textContent = I18N[currentLang].sketch_none;
    }
  }

  function setCircleMode(enabled) {
    circleMode = !!enabled;
    const canvas = document.getElementById('ks4-sketch-canvas');
    const bar = document.getElementById('circle-bar');
    const btn = document.getElementById('btn-circle-toggle');
    if (canvas) canvas.classList.toggle('drawing-active', circleMode);
    if (bar) bar.hidden = !circleMode;
    if (btn) {
      btn.classList.toggle('btn-active', circleMode);
      btn.textContent = circleMode ? I18N[currentLang].btn_circle_off : I18N[currentLang].btn_circle_on;
    }
    syncCanvasSize();
  }

  function initCircleCanvas() {
    const canvas = document.getElementById('ks4-sketch-canvas');
    if (!canvas) return;

    const getNormPt = (evt) => {
      const rect = canvas.getBoundingClientRect();
      return {
        nx: Math.max(0, Math.min(1, (evt.clientX - rect.left) / rect.width)),
        ny: Math.max(0, Math.min(1, (evt.clientY - rect.top) / rect.height))
      };
    };

    canvas.addEventListener('pointerdown', (evt) => {
      if (!circleMode) return;
      evt.preventDefault();
      canvas.setPointerCapture(evt.pointerId);
      isDrawing = true;
      drawPoints = [getNormPt(evt)];
      redrawCanvasStroke();
    });

    canvas.addEventListener('pointermove', (evt) => {
      if (!circleMode || !isDrawing) return;
      evt.preventDefault();
      drawPoints.push(getNormPt(evt));
      redrawCanvasStroke();
    });

    const finishDraw = () => {
      if (!isDrawing) return;
      isDrawing = false;
      if (drawPoints.length >= 2) {
        let minX = 1, maxX = 0, minY = 1, maxY = 0;
        drawPoints.forEach((p) => {
          if (p.nx < minX) minX = p.nx;
          if (p.nx > maxX) maxX = p.nx;
          if (p.ny < minY) minY = p.ny;
          if (p.ny > maxY) maxY = p.ny;
        });
        pendingCircleNorm = {
          cx: (minX + maxX) / 2,
          cy: (minY + maxY) / 2,
          rx: Math.max(0.025, (maxX - minX) / 2),
          ry: Math.max(0.02, (maxY - minY) / 2)
        };
        const pill = document.getElementById('sketch-status-pill');
        if (pill) {
          pill.className = 'pill pill-fail';
          pill.textContent = I18N[currentLang].sketch_ready;
        }
        document.getElementById('inp-voice-note')?.focus();
      }
    };

    canvas.addEventListener('pointerup', finishDraw);
    canvas.addEventListener('pointercancel', finishDraw);

    if (typeof ResizeObserver !== 'undefined') {
      const ro = new ResizeObserver(() => syncCanvasSize());
      const stage = document.getElementById('svg-stage');
      if (stage) ro.observe(stage);
    }
    window.addEventListener('resize', syncCanvasSize);
  }

  /* ── Web Speech API + Natural Field Command Parser (EN & ES) ──────── */
  function parseSpokenFieldCommand(text) {
    const s = String(text || '').toLowerCase();
    const dimPatch = {};
    const numRe = '(\\d+(?:\\.\\d+)?)';

    const hoodMatch = s.match(new RegExp(`(?:hood|campana|line\\s*a|l[ií]nea\\s*a)[^\\d]{0,20}${numRe}`));
    if (hoodMatch) {
      const v = Number(hoodMatch[1]);
      if (v >= 58 && v <= 80) {
        dimPatch.hood_bottom_aff_in = { value: v, measure_boundary: 'aff', verified: 'FIELD_UPDATE_PENDING_EOD' };
      }
    }

    const floorMatch = s.match(new RegExp(`(?:floor|buildup|build-up|espesor\\s*(?:de\\s*)?piso|subfloor|subpiso)[^\\d]{0,20}${numRe}`));
    if (floorMatch) {
      const v = Number(floorMatch[1]);
      if (v >= 0 && v <= 4) {
        dimPatch.floor_buildup_t_in = { value: v, measure_boundary: 'subfloor', verified: 'FIELD_UPDATE_PENDING_EOD' };
      }
    }

    const chaseMatch = s.match(new RegExp(`(?:chase|caj[oó]n)[^\\d]{0,20}${numRe}`));
    if (chaseMatch) {
      const v = Number(chaseMatch[1]);
      if (v >= 0 && v <= 24) {
        dimPatch.left_chase_width_in = { value: v, measure_boundary: 'wall_to_wall', verified: 'FIELD_UPDATE_PENDING_EOD' };
      }
    }

    const wallMatch = s.match(new RegExp(`(?:wall\\s*width|ancho\\s*(?:de\\s*)?muro)[^\\d]{0,20}${numRe}`));
    if (wallMatch) {
      const v = Number(wallMatch[1]);
      if (v >= 48 && v <= 96) {
        dimPatch.wall_width_in = { value: v, measure_boundary: 'wall_to_wall', verified: 'FIELD_UPDATE_PENDING_EOD' };
      }
    }

    const ceilMatch = s.match(new RegExp(`(?:ceiling|techo)[^\\d]{0,20}${numRe}`));
    if (ceilMatch) {
      const v = Number(ceilMatch[1]);
      if (v >= 84 && v <= 156) {
        dimPatch.ceiling_height_in = { value: v, measure_boundary: 'aff', verified: 'FIELD_UPDATE_PENDING_EOD' };
      }
    }

    return Object.keys(dimPatch).length ? { dimensions: dimPatch } : null;
  }

  function toggleVoiceDictation(targetPinIdx) {
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    const statusEl = document.getElementById('voice-status');
    const tr = I18N[currentLang];
    const pinIdx = typeof targetPinIdx === 'number' && Number.isFinite(targetPinIdx) ? targetPinIdx : null;

    if (!SpeechRec) {
      if (statusEl) statusEl.textContent = tr.voice_unsupported;
      showToast(tr.voice_unsupported, 'error');
      return;
    }

    if (speechListening && speechRecognition) {
      speechRecognition.stop();
      return;
    }

    speechTargetPinIdx = pinIdx;
    speechRecognition = new SpeechRec();
    speechRecognition.lang = currentLang === 'es' ? 'es-MX' : 'en-US';
    speechRecognition.interimResults = false;
    speechRecognition.maxAlternatives = 1;

    speechRecognition.onstart = () => {
      speechListening = true;
      const btn = document.getElementById('btn-dictate');
      if (btn && speechTargetPinIdx === null) {
        btn.classList.add('btn-active');
        btn.textContent = tr.btn_dictate_stop;
      }
      if (statusEl) statusEl.textContent = currentLang === 'es' ? 'Habla ahora…' : 'Listening now…';
    };

    speechRecognition.onresult = (evt) => {
      const transcript = evt.results?.[0]?.[0]?.transcript || '';
      if (speechTargetPinIdx !== null && state.pins[speechTargetPinIdx] && transcript) {
        const cur = (state.pins[speechTargetPinIdx].note || '').trim();
        state.pins[speechTargetPinIdx].note = cur ? `${cur} ${transcript}` : transcript;
        renderSvg();
        renderPinsList();
      } else {
        const box = document.getElementById('inp-voice-note');
        if (box && transcript) {
          box.value = box.value ? `${box.value.trim()} ${transcript}` : transcript;
        }
      }
      if (statusEl) statusEl.textContent = `${currentLang === 'es' ? 'Capturado' : 'Captured'}: "${transcript}"`;
    };

    speechRecognition.onerror = (evt) => {
      if (statusEl) statusEl.textContent = `Speech error: ${evt.error}`;
    };

    speechRecognition.onend = () => {
      speechListening = false;
      speechTargetPinIdx = null;
      const btn = document.getElementById('btn-dictate');
      if (btn) {
        btn.classList.remove('btn-active');
        btn.textContent = I18N[currentLang].btn_dictate;
      }
    };

    speechRecognition.start();
  }

  /* ── Tailnet-Only Persistence Client (:8444 / ?api=) ──────────────── */
  async function fetchJsonWithTimeout(url, options, timeoutMs) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs || 4500);
    try {
      const res = await fetch(url, Object.assign({}, options, { signal: controller.signal }));
      const data = await res.json().catch(() => ({}));
      return { status: res.status, ok: res.ok, data };
    } finally {
      clearTimeout(timer);
    }
  }

  async function hydrateFromLocalJson() {
    if (window.location.protocol === 'file:') return;
    try {
      const res = await fetch('../../content/data/kitchen-west-ks4-plan-data.json', { cache: 'no-store' });
      if (!res.ok) return;
      const data = await res.json();
      if (data && data.dimensions && data.wall_id === 'K-S4') {
        state = ensureStateDefaults(deepClone(data));
        window.U4AcceptedInput = (window.U4AcceptedInput || []).concat([{ file: 'kitchen-west-ks4-plan-data.json', base_rev: String(data.base_rev || data.revision || ''), component: 'plan-renderer' }]); /* P4 S2: the input this renderer applied; the printed guide (#u4hBody) does not read it yet (S3) */
      }
    } catch (_) {
      /* Embedded baseline fallback stays active */
    }
  }

  async function checkTailnetAndLoad() {
    tailnetState.checked = true;
    try {
      const h = await fetchJsonWithTimeout(`${apiOrigin}${PLAN_ENDPOINT_BASE}/health`, { method: 'GET' }, 3000);
      if (h.ok && h.data && h.data.ok && h.data.tailnet_verified) {
        tailnetState.online = true;
        tailnetState.verified = true;
        tailnetState.user = h.data.user || null;

        const planRes = await fetchJsonWithTimeout(`${apiOrigin}${PLAN_ENDPOINT_BASE}`, { method: 'GET' }, 4000);
        if (planRes.ok && planRes.data && planRes.data.ok && planRes.data.data) {
          state = ensureStateDefaults(deepClone(planRes.data.data));
          tailnetState.pendingEod = Array.isArray(planRes.data.pending_eod) ? planRes.data.pending_eod : [];
          hasUnsyncedLocalEdits = false;
          document.getElementById('conflict-banner').hidden = true;
        }
      } else {
        tailnetState.online = false;
        tailnetState.verified = false;
      }
    } catch (_) {
      tailnetState.online = false;
      tailnetState.verified = false;
    }
    syncFormFromState();
    renderAll();
  }

  async function saveOverrideToTailnet(patch, noteText) {
    const tr = I18N[currentLang];
    if (!tailnetState.verified) {
      showToast(tr.save_hint_off, 'error');
      return false;
    }
    if (violatesPrivateFirewall(noteText) || violatesPrivateFirewall(JSON.stringify(patch))) {
      showToast(tr.firewall_err, 'error');
      return false;
    }

    const author = document.getElementById('inp-author')?.value || tailnetState.user || 'Field';
    const payload = {
      base_rev: state.base_rev,
      author,
      patch,
      note_en: currentLang === 'en' ? (noteText || '') : '',
      note_es: currentLang === 'es' ? (noteText || '') : ''
    };

    try {
      const res = await fetchJsonWithTimeout(`${apiOrigin}${PLAN_ENDPOINT_BASE}/override`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      }, 6000);

      if (res.status === 409) {
        document.getElementById('conflict-banner').hidden = false;
        showToast(tr.conflict_text, 'error');
        return false;
      }
      if (res.status === 400) {
        showToast(res.data?.error || tr.firewall_err, 'error');
        return false;
      }
      if (res.status === 403) {
        tailnetState.verified = false;
        renderStatusPills();
        showToast(tr.save_hint_off, 'error');
        return false;
      }
      if (res.ok && res.data && res.data.ok) {
        if (res.data.data) {
          state = deepClone(res.data.data);
          state.flagged_clashes = deepClone(BASELINE_KS4_DATA.flagged_clashes);
        }
        if (res.data.base_rev) state.base_rev = res.data.base_rev;
        lastSavedRevId = res.data.rev_id || state.base_rev;
        hasUnsyncedLocalEdits = false;
        document.getElementById('conflict-banner').hidden = true;
        await checkTailnetAndLoad();
        showToast(`Saved ${lastSavedRevId}`, 'ok');
        return true;
      }
      showToast(res.data?.error || `Save failed (HTTP ${res.status})`, 'error');
      return false;
    } catch (err) {
      showToast(`Tailnet unreachable: ${err.message}`, 'error');
      return false;
    }
  }

  async function handleEodAction(revId, action) {
    if (!tailnetState.verified || !revId) return;
    const actor = document.getElementById('inp-author')?.value || tailnetState.user || 'Tisa';
    try {
      const res = await fetchJsonWithTimeout(`${apiOrigin}${PLAN_ENDPOINT_BASE}/eod`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          base_rev: state.base_rev,
          rev_id: revId,
          action,
          actor
        })
      }, 6000);

      if (res.status === 409) {
        document.getElementById('conflict-banner').hidden = false;
        showToast(I18N[currentLang].conflict_text, 'error');
        return;
      }
      if (res.ok && res.data && res.data.ok) {
        await checkTailnetAndLoad();
        showToast(`${action.toUpperCase()} ${revId}`, 'ok');
      } else {
        showToast(res.data?.error || `EOD ${action} failed (HTTP ${res.status})`, 'error');
      }
    } catch (err) {
      showToast(`EOD error: ${err.message}`, 'error');
    }
  }

  /* ── Local File Exports (Vector SVG, JSON, Print/PDF) ─────────────── */
  function downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function exportLiveSvg() {
    const svgEl = document.getElementById('ks4-svg');
    if (!svgEl) return;
    const serializer = new XMLSerializer();
    const raw = '<?xml version="1.0" encoding="UTF-8"?>\n' + serializer.serializeToString(svgEl);
    const rev = (state.base_rev || 'ks4').replace(/[^a-zA-Z0-9_-]/g, '');
    downloadBlob(new Blob([raw], { type: 'image/svg+xml;charset=utf-8' }), `U4_kitchen_K-S4_${currentLang.toUpperCase()}_${rev}.svg`);
  }

  function exportLocalJson() {
    const out = deepClone(state);
    out.revision_stamp = computeRevisionStamp();
    out.exported_at = new Date().toISOString();
    downloadBlob(
      new Blob([JSON.stringify(out, null, 2)], { type: 'application/json;charset=utf-8' }),
      `kitchen-west-ks4-plan-data_${currentLang.toUpperCase()}.json`
    );
  }

  function triggerPdfExport() {
    if (window.U4PlanPdfExport && typeof window.U4PlanPdfExport.exportPdf === 'function') {
      window.U4PlanPdfExport.exportPdf();
    } else if (window.U4KS4PdfExport && typeof window.U4KS4PdfExport.exportPdf === 'function') {
      window.U4KS4PdfExport.exportPdf();
    } else {
      window.print();
    }
  }

  /* ── Wire Event Listeners ─────────────────────────────────────────── */
  function wireControls() {
    document.getElementById('btn-lang')?.addEventListener('click', () => {
      currentLang = currentLang === 'en' ? 'es' : 'en';
      renderAll();
    });

    document.getElementById('btn-datum')?.addEventListener('click', () => {
      datumMode = datumMode === 'both' ? 'subfloor' : datumMode === 'subfloor' ? 'aff' : 'both';
      renderAll();
    });

    document.getElementById('tab-view-elevation')?.addEventListener('click', () => {
      activeView = 'elevation';
      renderAll();
    });
    document.getElementById('tab-view-coupled')?.addEventListener('click', () => {
      activeView = 'coupled';
      renderAll();
    });

    document.getElementById('btn-circle-toggle')?.addEventListener('click', () => {
      setCircleMode(!circleMode);
    });
    document.getElementById('btn-circle-done')?.addEventListener('click', () => setCircleMode(false));
    document.getElementById('btn-clear-sketch')?.addEventListener('click', clearSketch);

    document.getElementById('btn-export-svg')?.addEventListener('click', exportLiveSvg);
    document.getElementById('btn-download-pdf')?.addEventListener('click', triggerPdfExport);
    document.getElementById('btn-export-json')?.addEventListener('click', exportLocalJson);
    document.getElementById('btn-reload-latest')?.addEventListener('click', checkTailnetAndLoad);
    document.getElementById('btn-refresh-eod')?.addEventListener('click', checkTailnetAndLoad);

    ['framing', 'appliances', 'mep', 'clashes'].forEach((k) => {
      const cb = document.getElementById(`lyr-${k}`);
      if (!cb) return;
      cb.addEventListener('change', () => {
        layers[k] = cb.checked;
        renderSvg();
      });
    });

    /* Live Materials Takeoff Controls (Zero Prices) */
    document.getElementById('btn-waste-10')?.addEventListener('click', () => {
      applyPatchToLocalState({ takeoff_settings: { waste_pct: 10 } });
    });
    document.getElementById('btn-waste-15')?.addEventListener('click', () => {
      applyPatchToLocalState({ takeoff_settings: { waste_pct: 15 } });
    });
    document.getElementById('inp-waste-pct')?.addEventListener('input', (e) => {
      const n = Number(e.target.value);
      if (Number.isFinite(n)) applyPatchToLocalState({ takeoff_settings: { waste_pct: Math.max(0, Math.min(35, n)) } });
    });
    document.getElementById('inp-box-sqft')?.addEventListener('input', (e) => {
      const raw = e.target.value.trim();
      const val = raw === '' ? null : Number(raw);
      applyPatchToLocalState({ takeoff_settings: { tile_box_sqft: Number.isFinite(val) && val > 0 ? val : null } });
    });
    document.getElementById('chk-deduct-chimney')?.addEventListener('change', (e) => {
      applyPatchToLocalState({ takeoff_settings: { deduct_chimney: !!e.target.checked } });
    });

    /* Existing Original Trim Baseline Inputs (physically updates SVG lines in real time) */
    const wireTrimInput = (id, key, allowNull) => {
      const el = document.getElementById(id);
      if (!el) return;
      el.addEventListener('input', () => {
        const raw = el.value.trim();
        const val = raw === '' ? null : Number(raw);
        if (val === null && !allowNull) return;
        const next = {};
        next[key] = {
          value: val !== null && Number.isFinite(val) ? val : null,
          verified: val === null ? 'MEASURE_ON_SITE' : 'FIELD_UPDATE_PENDING_EOD'
        };
        applyPatchToLocalState({ existing_original_trim: next });
      });
    };
    wireTrimInput('inp-trim-baseboard', 'baseboard_height_in', false);
    wireTrimInput('inp-trim-rail', 'high_picture_rail_height_in', false);
    wireTrimInput('inp-trim-door-casing', 'door_casing_width_in', true);
    wireTrimInput('inp-trim-win-casing', 'window_casing_width_in', true);

    /* Live preview while editing any dimension or option */
    const form = document.getElementById('ks4-form');
    if (form) {
      form.addEventListener('input', () => {
        const patch = buildPatchFromForm();
        if (Object.keys(patch).length) applyPatchToLocalState(patch);
      });
      form.addEventListener('change', () => {
        const patch = buildPatchFromForm();
        if (Object.keys(patch).length) applyPatchToLocalState(patch);
      });
    }

    document.getElementById('btn-apply-local')?.addEventListener('click', () => {
      const patch = buildPatchFromForm();
      if (Object.keys(patch).length) {
        applyPatchToLocalState(patch);
      } else {
        renderAll();
      }
      showToast(computeRevisionStamp(), 'ok');
    });

    document.getElementById('btn-save-tailnet')?.addEventListener('click', async () => {
      const patch = buildPatchFromForm();
      const note = document.getElementById('inp-voice-note')?.value?.trim() || '';
      if (!Object.keys(patch).length && !note) {
        showToast(currentLang === 'es' ? 'Sin cambios nuevos para guardar.' : 'No new changes to save.');
        return;
      }
      await saveOverrideToTailnet(patch, note);
    });

    /* Quick verification presets (including explicit 64" FAIL check) */
    document.getElementById('preset-baseline')?.addEventListener('click', () => {
      applyPatchToLocalState({
        dimensions: {
          hood_bottom_aff_in: { value: 66.9375, measure_boundary: 'aff', verified: 'K_S4_BASELINE' }
        }
      });
    });
    document.getElementById('preset-fail64')?.addEventListener('click', () => {
      applyPatchToLocalState({
        dimensions: {
          hood_bottom_aff_in: { value: 64.0, measure_boundary: 'aff', verified: 'FIELD_UPDATE_PENDING_EOD' }
        }
      });
    });
    document.getElementById('preset-mid70')?.addEventListener('click', () => {
      applyPatchToLocalState({
        dimensions: {
          hood_bottom_aff_in: { value: 70.0, measure_boundary: 'aff', verified: 'FIELD_UPDATE_PENDING_EOD' }
        }
      });
    });
    document.getElementById('btn-reset-baseline')?.addEventListener('click', () => {
      state = deepClone(BASELINE_KS4_DATA);
      hasUnsyncedLocalEdits = false;
      lastSavedRevId = null;
      clearSketch();
      syncFormFromState();
      renderAll();
      showToast(currentLang === 'es' ? 'Restaurado a base inicial' : 'Reset to baseline', 'ok');
    });

    /* Voice & Attached Comment Callout Submission */
    document.getElementById('btn-dictate')?.addEventListener('click', () => toggleVoiceDictation(null));

    document.getElementById('btn-apply-note')?.addEventListener('click', async () => {
      const noteInput = document.getElementById('inp-voice-note');
      const note = (noteInput?.value || '').trim();
      if (!note && !pendingCircleNorm) {
        showToast(currentLang === 'es' ? 'Agrega una nota o dibuja un círculo.' : 'Enter a field note or draw a circle first.', 'error');
        return;
      }
      if (violatesPrivateFirewall(note)) {
        showToast(I18N[currentLang].firewall_err, 'error');
        return;
      }

      const author = document.getElementById('inp-author')?.value || tailnetState.user || 'Field';
      const intent = document.getElementById('sel-pin-intent')?.value || 'propose_edit';
      const mode = intent === 'ask_question' ? 'ask_question' : 'modify_plan';
      const parsedCmd = mode === 'modify_plan' ? parseSpokenFieldCommand(note) : null;
      const patch = parsedCmd ? deepClone(parsedCmd) : {};

      if (pendingCircleNorm || note) {
        const pt = pendingCircleNorm || { cx: 0.34, cy: 0.45, rx: 0.032, ry: 0.025 };
        patch.pin = {
          cx: Number(pt.cx.toFixed(4)),
          cy: Number(pt.cy.toFixed(4)),
          rx: Number(pt.rx.toFixed(4)),
          ry: Number(pt.ry.toFixed(4)),
          intent,
          mode,
          author,
          note: note || (currentLang === 'es' ? 'Punto marcado en plano' : 'Circled spot on drawing'),
          agent_status: 'draft',
          agent_reply: '',
          created_at: new Date().toISOString()
        };
      }
      if (note) patch.voice_note = note;

      applyPatchToLocalState(patch);
      if (noteInput) noteInput.value = '';
      clearSketch();
      setCircleMode(false);

      const newIdx = (state.pins || []).length - 1;
      if (mode === 'ask_question' && newIdx >= 0) {
        await sendPinToAgent(newIdx);
      } else if (tailnetState.verified) {
        const ok = await saveOverrideToTailnet(patch, note);
        if (ok && state.pins[newIdx]) {
          state.pins[newIdx].agent_status = 'sent_applied';
          renderAll();
        }
      } else {
        showToast(currentLang === 'es' ? 'Comentario adjunto con línea guía (vista local)' : 'Attached comment pin with leader line (local preview)', 'ok');
      }
    });
  }

  /* ── Wave C: Zero-Metal Trim, Bare Subfloor, Visual Steps & Product Lookup ── */
  const lookupOrigin = resolveApiOrigin(params.get('lookup_api') || params.get('voice_api'), DEFAULT_LOOKUP_ORIGIN);
  const ZERO_METAL_ALLOWED = ['ceramic_bullnose', 'ceramic_pencil', 'painted_wood_trim', 'glazed_edge_tile'];
  const METAL_BAN_RE = /schluter|metal|aluminum|aluminium|steel|brass|chrome|j-?trim|l-?trim|miter|45\s*°|45\s*deg/i;
  const METAL_TEXT_STRIP_RE = /(?<!zero[\s-])(?<!no\s)\b(schluter(?:\s+[a-z0-9-]+)?|metal\s+edge(?:\s+trim)?|metal\s+trim|j-?trim|l-?trim)\b/gi;
  let activeLookupMode = 'query';
  let activeLookupMeta = { outcome: null, method: null, source: null, proposal: null, candidates: [], error: null, contract: false };
  let activeCamStream = null;
  let activeCamFacing = 'environment';
  let capturedCamDataUrl = null;

  const LOCAL_TILE_CATALOG = [
    {
      name: 'Bedrosians Cloe White 2.5" × 8" Ceramic',
      brand: 'Bedrosians',
      sku: 'DECCLOWHI28G',
      width_in: 2.5,
      height_in: 8.0,
      thickness_in: 0.375,
      sqft_per_box: 10.83,
      bullnose_available: true,
      bullnose_length_in: 8.0,
      glazed_edge_available: false,
      matching_trim_parts: [{ type: 'ceramic_bullnose', name: 'Cloe 2.5"×8" Ceramic Bullnose', length_in: 8.0, sku: 'DECCLOWHI28BN' }],
      zero_metal_trim_guidance: 'Zero metal trim: finish South flat painted return with matching Ceramic Bullnose, Ceramic Pencil/Quarter-Round, Painted Edwardian Wood Trim, or Factory Glazed-Edge Tile (silicone-only inside North 90° corner; no 45° miter).',
      recommended_trim_options: ['ceramic_bullnose', 'ceramic_pencil', 'painted_wood_trim'],
      recommended_pattern: 'brick',
      notes: 'Glossy ceramic wall tile. Zero metal trim — use matching ceramic bullnose or painted wood stop on South flat painted return; silicone-only inside North 90° corner.'
    },
    {
      name: 'Clé Zellige 4" × 4" Glazed Terracotta',
      brand: 'Clé',
      sku: 'ZELLIGE-4X4',
      width_in: 4.0,
      height_in: 4.0,
      thickness_in: 0.5,
      sqft_per_box: 5.5,
      bullnose_available: false,
      bullnose_length_in: null,
      glazed_edge_available: true,
      recommended_trim_options: ['glazed_edge_tile', 'painted_wood_trim', 'ceramic_pencil'],
      recommended_pattern: 'straight',
      notes: 'Thick handmade tile (~1/2"). Confirm 1-gang box projection for HardieBacker + tile thickness; finish South edge with factory glazed-edge end tiles or painted wood trim.'
    },
    {
      name: 'Classic 3" × 6" Glazed Ceramic Subway',
      brand: 'Ceramic Subway Reference',
      sku: 'SUBWAY-3X6',
      width_in: 3.0,
      height_in: 6.0,
      thickness_in: 0.3125,
      sqft_per_box: 12.5,
      bullnose_available: true,
      bullnose_length_in: 6.0,
      glazed_edge_available: false,
      recommended_trim_options: ['ceramic_bullnose', 'ceramic_pencil', 'painted_wood_trim'],
      recommended_pattern: 'brick',
      notes: 'Standard ceramic wall tile with matching 2×6 or 3×6 ceramic bullnose; zero metal trim anywhere.'
    },
    {
      name: '2" × 8" Handmade Glazed Ceramic Tile',
      brand: 'Ceramic Reference',
      sku: 'HANDMADE-2X8',
      width_in: 2.0,
      height_in: 8.0,
      thickness_in: 0.375,
      sqft_per_box: 9.6,
      bullnose_available: true,
      bullnose_length_in: 8.0,
      glazed_edge_available: true,
      recommended_trim_options: ['ceramic_bullnose', 'glazed_edge_tile', 'ceramic_pencil', 'painted_wood_trim'],
      recommended_pattern: 'brick',
      notes: 'Verify exact carton coverage on tile box before ordering; finish South edge zero-metal only.'
    }
  ];

  function sanitizeZeroMetalOptions(list) {
    const out = [];
    if (Array.isArray(list)) {
      list.forEach((item) => {
        const s = String(item || '').trim().toLowerCase();
        if (!s || METAL_BAN_RE.test(s)) return;
        if (ZERO_METAL_ALLOWED.includes(s) && !out.includes(s)) out.push(s);
      });
    }
    return out.length ? out : ZERO_METAL_ALLOWED.slice();
  }

    /* P5 product lookup (root decision 957a68df): a lookup result is shown as a proposal and never becomes the
     selection by itself. No-match, ambiguous, unavailable or error results leave the current selection, quantities,
     trim and waste unchanged. Unknown fields stay null; booleans are tri-state. Metal trim parts are kept as product
     evidence and flagged against the project's zero-metal trim rule rather than removed or reworded. */
  const LOOKUP_OUTCOMES = ['matched', 'ambiguous', 'no_match', 'unavailable'];
  const LOOKUP_SCHEMA = 'unit4-product-lookup/2';
  function triBool(v) {
    if (v === true || v === false) return v;
    if (typeof v === 'string') {
      const t = v.trim().toLowerCase();
      if (t === 'true') return true;
      if (t === 'false') return false;
    }
    return null;
  }

  function sanitizeTileProduct(raw) {
    if (!raw || typeof raw !== 'object') return null;
    const cleanText = (v) => String(v == null ? '' : v).replace(/[$€£¥]\s*[\d,]+(?:\.\d{1,2})?/g, '').trim();
    const numOrNull = (v) => {
      if (v === null || v === undefined || v === '') return null;
      const n = Number(v);
      return Number.isFinite(n) && n > 0 ? Number(n.toFixed(4)) : null;
    };
    const isMetal = (s) => METAL_BAN_RE.test(String(s || ''));
    const trimParts = Array.isArray(raw.matching_trim_parts)
      ? raw.matching_trim_parts
        .filter((p) => p && typeof p === 'object')
        .map((p) => ({
          type: cleanText(p.type) || null,
          name: cleanText(p.name) || null,
          length_in: numOrNull(p.length_in),
          sku: cleanText(p.sku) || null,
          conflicts_zero_metal_rule: isMetal(`${p.type || ''} ${p.name || ''}`)
        }))
      : [];
    const kind = cleanText(raw.kind) || null;
    const category = cleanText(raw.category || raw.product_type || '') || null;
    const ident = raw.identification && typeof raw.identification === 'object' ? {
      method: cleanText(raw.identification.method) || null,
      score: Number.isFinite(Number(raw.identification.score)) && raw.identification.score !== null ? Number(raw.identification.score) : null,
      verified: raw.identification.verified === true,
      provenance: cleanText(raw.identification.provenance) || null
    } : null;
    const sel = raw.selection && typeof raw.selection === 'object' ? {
      how: cleanText(raw.selection.how) || null,
      method: cleanText(raw.selection.method) || null,
      source: cleanText(raw.selection.source) || null,
      at: cleanText(raw.selection.at) || null
    } : null;
    return {
      name: cleanText(raw.name || raw.title) || null,
      brand: cleanText(raw.brand) || null,
      sku: cleanText(raw.sku) || null,
      kind,
      category,
      /* kind: 'tile' = tile; 'unspecified' = the source did not state a kind (unknown, still selectable); any other kind is not a tile. */
      is_tile: kind ? (kind === 'tile' ? true : (kind === 'unspecified' ? null : false)) : (category ? /tile/i.test(category) : null),
      identification: ident,
      unknown_fields: Array.isArray(raw.unknown_fields) ? raw.unknown_fields.map((f) => cleanText(f)).filter(Boolean) : [],
      invalid_fields: Array.isArray(raw.invalid_fields) ? raw.invalid_fields.map((f) => cleanText(f && f.field)).filter(Boolean) : [],
      width_in: numOrNull(raw.width_in),
      height_in: numOrNull(raw.height_in),
      thickness_in: numOrNull(raw.thickness_in),
      sqft_per_box: numOrNull(raw.sqft_per_box),
      bullnose_available: triBool(raw.bullnose_available),
      bullnose_length_in: numOrNull(raw.bullnose_length_in),
      glazed_edge_available: triBool(raw.glazed_edge_available),
      matching_trim_parts: trimParts,
      zero_metal_trim_guidance: cleanText(raw.zero_metal_trim_guidance) || null,
      recommended_trim_options: Array.isArray(raw.recommended_trim_options)
        ? raw.recommended_trim_options.map((s) => cleanText(s)).filter(Boolean) : [],
      recommended_pattern: cleanText(raw.recommended_pattern).toLowerCase() || null,
      source_url: raw.source_url && /^https?:\/\//i.test(String(raw.source_url)) ? String(raw.source_url) : null,
      notes: cleanText(raw.notes) || null,
      selection: sel
    };
  }

  /* Reads the versioned lookup result. A legacy response without an outcome (ok:true + product) is not a
     confirmed match: its product is offered only as an unconfirmed suggestion. A non-tile product never
     matches a tile request. */
  function normalizeLookupResponse(data) {
    const d = data && typeof data === 'object' ? data : {};
    const keepTile = (p) => p && p.is_tile !== false;
    const cands = (Array.isArray(d.candidates) ? d.candidates : []).map(sanitizeTileProduct).filter(keepTile);
    /* unit4-product-lookup/2 (405 contract R1 0e91aea5): source = actual method; method = {requested, attempted, used, model}. */
    const method = d.method && typeof d.method === 'object' ? (d.method.used ? String(d.method.used) : null) : (d.method ? String(d.method) : null);
    const source = d.source && d.source !== 'none' ? String(d.source) : null;
    const extra = {
      unavailable_reason: d.unavailable_reason ? String(d.unavailable_reason) : null,
      conflicts: Array.isArray(d.project_conflicts) ? d.project_conflicts.filter((c) => c && typeof c === 'object').map((c) => ({ field: String(c.field || ''), rule: String(c.rule || ''), detail: String(c.detail || '') })) : [],
      guidance: d.zero_metal_trim_guidance ? String(d.zero_metal_trim_guidance) : null,
      url_not_retrieved: !!(d.input && d.input.url_supplied && d.input.url_retrieved === false)
    };
    /* Only a declared unit4-product-lookup/2 result is read as a contract outcome; anything else is an unconfirmed legacy result. */
    if (d.schema === LOOKUP_SCHEMA && LOOKUP_OUTCOMES.includes(d.outcome)) {
      let outcome = d.outcome;
      let product = outcome === 'matched' ? sanitizeTileProduct(d.product) : null;
      if (outcome === 'matched' && !keepTile(product)) { outcome = 'no_match'; product = null; }
      if (outcome === 'matched' && !product) outcome = 'no_match';
      return Object.assign({ outcome, method, source, proposal: product, candidates: cands, contract: true }, extra);
    }
    const legacy = d.product && d.ok !== false && d.outcome !== 'no_match' && d.outcome !== 'unavailable' ? [sanitizeTileProduct(d.product)].filter(keepTile) : [];
    const all = legacy.concat(cands);
    return Object.assign({ outcome: all.length ? 'unconfirmed' : 'unavailable', method, source, proposal: null, candidates: all, contract: false }, extra);
  }

  function matchLocalTileFallback(queryText, urlText) {
    const hay = `${queryText || ''} ${urlText || ''}`.toLowerCase();
    const scored = LOCAL_TILE_CATALOG.map((item) => {
      let score = 0;
      if (hay.includes('cloe') || hay.includes('bedrosian') || hay.includes('2.5')) {
        if (item.sku === 'DECCLOWHI28G') score += 10;
      }
      if (hay.includes('zellige') || hay.includes('cle') || hay.includes('clé') || hay.includes('4x4')) {
        if (item.sku === 'ZELLIGE-4X4') score += 10;
      }
      if (hay.includes('subway') || hay.includes('3x6')) {
        if (item.sku === 'SUBWAY-3X6') score += 10;
      }
      if (hay.includes('2x8') || hay.includes('handmade')) {
        if (item.sku === 'HANDMADE-2X8') score += 8;
      }
      return { item, score };
    }).sort((a, b) => b.score - a.score);
    const hits = scored.filter((x) => x.score > 0);
    return {
      outcome: hits.length ? 'offline_suggestions' : 'no_match',
      method: 'offline_catalog',
      source: 'catalog built into this page',
      proposal: null,
      candidates: hits.map((x) => sanitizeTileProduct(deepClone(x.item))).filter(Boolean),
      contract: false
    };
  }

  function renderSubfloorBar() {
    ensureStateDefaults(state);
    const m = computeDerived();
    const es = currentLang === 'es';
    const bareBtn = document.getElementById('btn-floor-bare');
    const finBtn = document.getElementById('btn-floor-finished');
    const allowInp = document.getElementById('inp-subfloor-allow');
    const allowLbl = document.getElementById('lbl-subfloor-allow');
    const condLbl = document.getElementById('lbl-floor-cond');
    const noteEl = document.getElementById('subfloor-status-note');

    if (condLbl) condLbl.textContent = es ? 'Estado del Piso Hoy:' : 'Floor Condition Today:';
    if (bareBtn) {
      bareBtn.textContent = es ? 'Subpiso desnudo (piso sin instalar)' : 'Bare subfloor (not installed yet)';
      bareBtn.classList.toggle('btn-primary', !m.floorInstalled);
      bareBtn.setAttribute('aria-pressed', String(!m.floorInstalled));
    }
    if (finBtn) {
      finBtn.textContent = es ? 'Piso terminado ya instalado' : 'Finished floor already down';
      finBtn.classList.toggle('btn-primary', m.floorInstalled);
      finBtn.setAttribute('aria-pressed', String(m.floorInstalled));
    }
    if (allowLbl) {
      allowLbl.textContent = es ? 'Espesor piso futuro (+t):' : 'Finished-floor allowance (+t):';
    }
    if (allowInp) {
      allowInp.disabled = m.floorInstalled;
      if (document.activeElement !== allowInp) {
        allowInp.value = m.rawFloorT;
      }
    }
    if (noteEl) {
      noteEl.textContent = m.floorInstalled
        ? (es ? '0" de ajuste — midiendo directo sobre piso terminado' : '0" offset — measuring directly off finished floor')
        : (es
          ? `pulg (${toFrac16(m.floorT)} sumadas al marcar desde subpiso desnudo)`
          : `in (${toFrac16(m.floorT)} added to every mark pulled from bare subfloor)`);
    }
  }

  function renderStudBayBar() {
    ensureStateDefaults(state);
    const es = currentLang === 'es';
    const isCenter = state.options.stud_layout === 'center_stud';
    const lbl = document.getElementById('lbl-stud-layout');
    const btn1 = document.getElementById('btn-stud-one-bay');
    const btn2 = document.getElementById('btn-stud-center');
    const note = document.getElementById('stud-layout-note');
    if (lbl) lbl.textContent = es ? 'Dónde caen los barrotes del muro:' : 'Where the wall studs fall:';
    if (btn1) {
      btn1.textContent = es ? '1 vano (~14-1/2" entre barrotes)' : '1 bay (~14-1/2" between studs)';
      btn1.classList.toggle('btn-primary', !isCenter);
      btn1.setAttribute('aria-pressed', String(!isCenter));
    }
    if (btn2) {
      btn2.textContent = es ? 'Barrote al centro (2 vanos)' : 'Stud on center (2 bays)';
      btn2.classList.toggle('btn-primary', isCenter);
      btn2.setAttribute('aria-pressed', String(isCenter));
    }
    if (note) {
      note.textContent = isCenter
        ? (es ? 'Barrote en eje 33" → refuerzos en 2 vanos (izq. y der.)' : 'Stud lands on 33" center → wood blocking spans 2 bays (left & right)')
        : (es ? 'Cabe dentro de campana 30" — actualiza barrotes y refuerzos en vivo' : 'Fits inside 30" hood width — updates studs & wood blocking live');
    }
  }

  function renderTileSelectionControls() {
    ensureStateDefaults(state);
    const es = currentLang === 'es';
    const cfg = state.takeoff_settings;
    const setText = (id, t) => { const el = document.getElementById(id); if (el) el.textContent = t; };
    setText('lbl-tile-size', es ? 'Medida del Azulejo:' : 'Select Tile Size:');
    setText('lbl-tile-orient', es ? 'Orientación:' : 'Orientation:');
    setText('lbl-tile-pattern', es ? 'Patrón y margen:' : 'Pattern & waste:');
    setText('lbl-add-custom', es ? '+ Personalizar (pies²/caja, margen % y descuento tiro)' : '+ Add custom (box sq ft, custom waste % & chimney deduction)');
    setText('btn-waste-10', '+10%');
    setText('btn-waste-15', '+15%');
    setText('btn-waste-20', '+20%');

    const sizeKey = cfg.tile_size_key || null;
    document.querySelectorAll('#tile-size-pills [data-tile-size]').forEach((btn) => {
      const k = btn.getAttribute('data-tile-size');
      const on = k === sizeKey;
      btn.classList.toggle('active', on);
      btn.setAttribute('aria-checked', String(on));
    });
    const clearBtn = document.getElementById('btn-tile-size-clear');
    if (clearBtn) {
      clearBtn.hidden = !sizeKey && !cfg.selected_tile_product;
      clearBtn.textContent = es ? '× Limpiar' : '× Clear';
    }

    const orientLabels = {
      horizontal: es ? 'Horizontal' : 'Horizontal',
      vertical: es ? 'Vertical' : 'Vertical',
      diagonal: es ? 'Diagonal 45°' : 'Diagonal 45°',
      herringbone: es ? 'Espiga (Herringbone)' : 'Herringbone'
    };
    const curOrient = cfg.tile_orientation || 'horizontal';
    document.querySelectorAll('#tile-orient-pills [data-tile-orient]').forEach((btn) => {
      const k = btn.getAttribute('data-tile-orient');
      if (orientLabels[k]) btn.textContent = orientLabels[k];
      const on = k === curOrient;
      btn.classList.toggle('active', on);
      btn.setAttribute('aria-checked', String(on));
    });

    const patLabels = {
      stacked: es ? 'Alineado' : 'Stacked',
      brick50: es ? 'Ladrillo 50%' : '50% Brick',
      third: es ? 'Desfase 1/3' : '1/3 Offset'
    };
    const curPat = cfg.tile_pattern || 'brick50';
    const hidePat = curOrient === 'herringbone';
    document.querySelectorAll('#tile-pattern-pills [data-tile-pattern]').forEach((btn) => {
      const k = btn.getAttribute('data-tile-pattern');
      if (patLabels[k]) btn.textContent = patLabels[k];
      const on = k === curPat;
      btn.classList.toggle('active', on);
      btn.setAttribute('aria-pressed', String(on));
      btn.disabled = hidePat;
      btn.style.opacity = hidePat ? '0.45' : '1';
    });

    const b10 = document.getElementById('btn-waste-10');
    const b15 = document.getElementById('btn-waste-15');
    const b20 = document.getElementById('btn-waste-20');
    if (b10) b10.classList.toggle('btn-primary', Number(cfg.waste_pct) === 10);
    if (b15) b15.classList.toggle('btn-primary', Number(cfg.waste_pct) === 15);
    if (b20) b20.classList.toggle('btn-primary', Number(cfg.waste_pct) === 20);
  }

  function renderZeroMetalControls() {
    ensureStateDefaults(state);
    const es = currentLang === 'es';
    const cur = state.takeoff_settings.south_edge_trim || 'ceramic_bullnose';
    const capCeil = !!state.takeoff_settings.cap_ceiling;
    const tk = computeTakeoff();
    const titleEl = document.getElementById('zm-title');
    const northEl = document.getElementById('zm-north-pill');
    const descEl = document.getElementById('zm-south-desc');
    const capLbl = document.getElementById('lbl-cap-ceiling');
    if (titleEl) {
      titleEl.textContent = es
        ? 'Remates sin metal (Solo borde Izq. = 7.1 pies · Lado Norte topa muro)'
        : 'Zero-metal edge finishes (Left edge only = 7.1 ft · North side meets wall)';
    }
    if (northEl) {
      northEl.textContent = es
        ? 'Esquina Interior Norte 90°: Solo Silicón (Cero Moldura)'
        : 'North 90° Inside Corner: Silicone Only (Zero Trim)';
    }
    if (descEl) {
      descEl.innerHTML = es
        ? 'El borde Sur (Izq.) termina contra el muro pintado largo <strong>SIN vuelta azulejada</strong> (cero metal · sin Schluter · sin inglete 45°):'
        : 'South (Left) edge terminates against the long painted flat wall with <strong>NO tiled return</strong> (zero metal · no Schluter · no 45° miter):';
    }
    if (capLbl) {
      capLbl.textContent = es ? '+ Remate techo (5.5 pies)' : '+ Cap ceiling (5.5 ft)';
    }
    const labels = {
      ceramic_bullnose: es ? 'Bullnose Cerámico' : 'Ceramic Bullnose',
      ceramic_pencil: es ? 'Lápiz / 1/4-Redondo' : 'Pencil / 1/4-Round',
      painted_wood_trim: es ? 'Moldura Madera Pintada' : 'Painted Wood Trim',
      glazed_edge_tile: es ? 'Azulejo Borde Esmaltado' : 'Glazed-Edge Tile'
    };
    document.querySelectorAll('#zero-metal-options [data-edge-opt]').forEach((btn) => {
      const k = btn.getAttribute('data-edge-opt');
      if (labels[k]) btn.textContent = labels[k];
      const active = k === cur;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-checked', String(active));
    });
    const chkCap = document.getElementById('chk-cap-ceiling');
    if (chkCap) chkCap.checked = capCeil;

    /* Live Close-Up Top-Down Mockup SVG against the Long Painted Flat Wall (ZERO metal / NO tiled return) */
    const closeupWrap = document.getElementById('zm-closeup-wrap');
    if (closeupWrap) {
      const edgeMeta = {
        ceramic_bullnose: {
          badge: tk.south_edge_bullnose_pcs ? (es ? `BULLNOSE CERÁMICO (${tk.south_edge_bullnose_pcs} PZAS)` : `CERAMIC BULLNOSE (${tk.south_edge_bullnose_pcs} PCS)`) : (es ? 'BULLNOSE CERÁMICO (CANTIDAD SIN RESOLVER)' : 'CERAMIC BULLNOSE (COUNT UNRESOLVED)'),
          sub1: es ? 'Borde cerámico redondeado · cero metal' : 'Rounded factory glazed edge · zero metal',
          sub2: es ? 'Se integra limpio al muro pintado liso' : 'Softly curves down to the painted drywall',
          note: es
            ? 'Acabado clásico Edwardian en San Francisco: pieza bullnose cerámica del mismo tono redondea el borde izquierdo sin una sola tira metálica.'
            : 'Classic San Francisco Edwardian finish: matching rounded ceramic bullnose caps the Left edge cleanly against the painted wall — zero metal strips.',
          profileSvg: '<path d="M 192 92 L 222 92 L 222 66 L 204 66 Q 192 66 192 78 Z" fill="#dbeafe" stroke="#15539e" stroke-width="2"/><text x="207" y="83" font-size="7.5" text-anchor="middle" font-weight="800" fill="#15539e">BN</text>'
        },
        ceramic_pencil: {
          badge: es ? `LÁPIZ / 1/4-REDONDO CERÁMICO (${tk.south_edge_lf_gross} PIES)` : `CERAMIC PENCIL / 1/4-ROUND (${tk.south_edge_lf_gross} LF)`,
          sub1: es ? 'Enmarca el borde limpio · cero metal' : 'Frames raw edge cleanly · zero metal',
          sub2: es ? 'Funciona aunque el azulejo no tenga bullnose' : 'Works even if tile has no matching bullnose',
          note: es
            ? 'Acabado atemporal Edwardian en San Francisco: un lápiz o cuarto de redondo cerámico esmaltado enmarca el borde izquierdo limpio contra el muro pintado largo — funciona incluso si tu azulejo principal no tiene bullnose.'
            : 'Timeless San Francisco Edwardian finish: a slim glazed ceramic pencil liner or quarter-round frames the Left edge cleanly against the long painted wall — works even when your main tile has no matching bullnose.',
          profileSvg: '<path d="M 194 92 L 218 92 L 218 68 Q 194 68 194 92 Z" fill="#dbeafe" stroke="#15539e" stroke-width="2"/><circle cx="209" cy="83" r="3" fill="#15539e"/>'
        },
        painted_wood_trim: {
          badge: es ? `MOLDURA MADERA PINTADA (${tk.south_edge_lf_gross} PIES)` : `PAINTED WOOD TRIM (${tk.south_edge_lf_gross} LF)`,
          sub1: es ? 'Tope de madera pintada · cero metal' : 'Painted Edwardian casing/stop · zero metal',
          sub2: es ? 'Cubre transición HardieBacker 0.42" a tablaroca 0.50"' : 'Bridges 0.42" HardieBacker to 0.50" drywall',
          note: es
            ? 'Detalle tradicional de carpintería Edwardian: moldura fina de madera pintada al tono del muro/carpintería remata el borde del azulejo sin metal (aparte de la moldura original).'
            : 'Traditional San Francisco Edwardian millwork detail: painted wood casing/stop trim finishes the tile edge cleanly against the painted flat wall — zero metal (tracked separately from existing original trim).',
          profileSvg: '<rect x="190" y="62" width="28" height="30" rx="2" fill="#e6efe9" stroke="#2f4f42" stroke-width="2"/><line x1="196" y1="62" x2="196" y2="92" stroke="#2f4f42" stroke-width="1"/><text x="206" y="81" font-size="7.2" text-anchor="middle" font-weight="800" fill="#2f4f42">WD</text>'
        },
        glazed_edge_tile: {
          badge: es ? 'AZULEJO BORDE ESMALTADO (0 MOLDURAS)' : 'GLAZED-EDGE TILE (0 TRIM STICKS)',
          sub1: es ? 'Canto de fábrica esmaltado · cero metal' : 'Factory-glazed tile side · zero metal',
          sub2: es ? 'Confirmar cajas con borde esmaltado al pedir' : 'Confirm glazed-edge finish before ordering',
          note: es
            ? 'Solución minimalista sin metal: usa azulejos con canto esmaltado de fábrica en la columna izquierda + cordón fino de silicón/sellador pintable contra el muro.'
            : 'Minimal zero-metal finish: place factory glazed-edge tiles along the Left column with a clean bead of paintable caulk/silicone where tile meets the long painted wall.',
          profileSvg: '<rect x="194" y="68" width="28" height="24" rx="2" fill="#dbeafe" stroke="#15539e" stroke-width="2"/><line x1="194" y1="68" x2="194" y2="92" stroke="#0f766e" stroke-width="4"/>'
        }
      };
      const meta = edgeMeta[cur] || edgeMeta.ceramic_bullnose;
      const headLbl = es
        ? 'Vista cercana superior contra el muro pintado largo (plano, sin vuelta azulejada):'
        : 'Close-up top-down mockup against the long painted flat wall:';
      closeupWrap.innerHTML = `
        <div class="zm-closeup-head">${esc(headLbl)}</div>
        <svg class="zm-closeup-svg" viewBox="0 0 460 134" role="img" aria-label="${esc(meta.badge)}">
          <rect x="0" y="0" width="460" height="134" fill="#f8fafc"/>
          <!-- Long Painted Flat Wall (1/2" drywall 0.50") -->
          <rect x="16" y="92" width="178" height="28" fill="#e2e8f0" stroke="#64748b" stroke-width="1.4"/>
          <text x="105" y="110" font-size="8.5" text-anchor="middle" font-weight="800" fill="#334155">${es ? 'MURO PINTADO LARGO (1/2")' : 'LONG PAINTED WALL (1/2")'}</text>
          <!-- Range Wall Backing (1/2" HardieBacker 0.42", NO 3/16" shims) -->
          <rect x="194" y="92" width="250" height="28" fill="#cbd5e1" stroke="#475569" stroke-width="1.4"/>
          <text x="319" y="110" font-size="8.5" text-anchor="middle" font-weight="800" fill="#1e293b">${es ? 'MURO ESTUFA (HARDIE 0.42" · SIN CALZAS)' : 'RANGE WALL (0.42" HARDIE · NO SHIMS)'}</text>
          <!-- Main Field Tile -->
          <rect x="222" y="68" width="222" height="24" fill="#ffffff" stroke="#1e293b" stroke-width="1.5"/>
          <line x1="296" y1="68" x2="296" y2="92" stroke="#cbd5e1" stroke-width="1"/>
          <line x1="370" y1="68" x2="370" y2="92" stroke="#cbd5e1" stroke-width="1"/>
          <text x="333" y="83" font-size="8.2" text-anchor="middle" font-weight="700" fill="#334155">${es ? 'AZULEJO MURO DE ESTUFA' : 'RANGE WALL FIELD TILE'}</text>
          <!-- Active Zero-Metal Edge Profile -->
          ${meta.profileSvg}
          <!-- Callout Pill -->
          <line x1="206" y1="62" x2="206" y2="44" stroke="#15539e" stroke-width="1.3" stroke-dasharray="3,2"/>
          <rect x="18" y="10" width="424" height="34" rx="5" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.1"/>
          <text x="28" y="24" font-size="8.6" font-weight="800" fill="#15539e">${esc(meta.badge)}</text>
          <text x="28" y="37" font-size="7.8" fill="#334155">${esc(meta.sub1)} · ${esc(meta.sub2)}</text>
        </svg>
        <div class="zm-closeup-note">${esc(meta.note)}</div>
      `;
    }
  }

  const TOOL_ICONS = {
    tape: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="7" width="14" height="10" rx="2"/><path d="M17 14h4v3h-4"/><path d="M7 7v3m3-3v2m3-2v3"/></svg>',
    level: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="9" width="20" height="6" rx="1.5"/><rect x="9" y="10.5" width="6" height="3" rx="1"/><circle cx="12" cy="12" r="0.8" fill="currentColor"/></svg>',
    laser: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="8" width="8" height="8" rx="1.5"/><path d="M11 12h10M16 9l2 3-2 3"/></svg>',
    pencil: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 20l4-1 11-11-3-3L5 16l-1 4z"/><path d="M14 6l3 3"/></svg>',
    stud: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="7" y="4" width="10" height="16" rx="2"/><circle cx="12" cy="9" r="1.5"/><path d="M10 15h4"/></svg>',
    saw: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/><path d="M12 3v2m0 14v2M3 12h2m14 0h2"/></svg>',
    driver: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 8h10l2 2v3l-2 2H8l-2 5H4l1-5H3z"/><path d="M15 11.5h6"/></svg>',
    duct: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="12" cy="6" rx="6" ry="2.5"/><path d="M6 6v12c0 1.4 2.7 2.5 6 2.5s6-1.1 6-2.5V6"/></svg>',
    box: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="6" y="4" width="12" height="16" rx="1.5"/><circle cx="12" cy="9" r="1.5"/><circle cx="12" cy="15" r="1.5"/></svg>',
    tester: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    wrench: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14.7 6.3a4 4 0 0 0 5 5l-9 9a2 2 0 1 1-2.8-2.8l9-9a4 4 0 0 0-2.2-2.2z"/></svg>',
    trowel: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 17l7-9 7 4-7 9z"/><path d="M14 10l4-5"/></svg>',
    silicone: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 14h12l4-3v5l-4-2"/><path d="M7 14v5m4-5v3"/></svg>',
    spacer: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 4v16M4 12h16"/></svg>'
  };

  function renderVisualSteps() {
    const grid = document.getElementById('steps-grid');
    if (!grid) return;
    const es = currentLang === 'es';
    const m = computeDerived();
    const titleEl = document.getElementById('steps-title');
    const badgeEl = document.getElementById('steps-badge');
    if (titleEl) titleEl.textContent = es ? 'Pasos de Obra — Equipo Visual Necesario y Cálculo de Materiales' : 'Field Steps — Visual Equipment Needed & Material Calculator';
    if (badgeEl) badgeEl.textContent = es ? '4 Pasos Visuales · Cero Moldura Metálica' : '4 Visual Steps · Zero Metal Trim';

    const steps = [
      {
        num: 1,
        title: es ? 'Medir Muro y Subpiso Desnudo' : 'Measure Wall & Bare Subfloor',
        note: m.floorInstalled
          ? (es ? 'Piso terminado listo (0"). Confirma ancho 66-1/4" y cajón izquierdo desde esquina Sur 0".' : 'Finished floor down (0" offset). Confirm 66-1/4" width and left chase from South corner 0".')
          : (es ? `Subpiso desnudo: suma +${toFrac16(m.floorT)} al marcar alturas desde subpiso. Confirma cajón izquierdo.` : `Bare subfloor today: add +${toFrac16(m.floorT)} to finished heights when pulling from subfloor. Measure left chase.`),
        equip: [
          ['tape', es ? 'Cinta 25 pies' : '25\' Tape Measure'],
          ['laser', es ? 'Nivel Láser' : 'Cross Laser'],
          ['level', es ? 'Nivel 4 pies' : '4\' Box Level'],
          ['pencil', es ? 'Lápiz Obra' : 'Site Pencil']
        ]
      },
      {
        num: 2,
        title: es ? 'Refuerzos Madera y Ducto 6" Campana' : 'Wood Blocking & Dedicated 6" Duct',
        note: es
          ? 'Refuerzos 2× en 68"–86" y 104"–Techo (eje 33"). Ducto izq. es SOLO campana (≥6"); NEXT HVAC es solo calefacción.'
          : 'Solid 2× blocking at 68"–86" & 104"–Ceil (C/L 33"). Left-chase duct is hood ONLY (≥6"); NEXT HVAC is heating only.',
        equip: [
          ['stud', es ? 'Detector Vigas' : 'Stud Finder'],
          ['saw', es ? 'Sierra Circular' : 'Circular Saw'],
          ['driver', es ? 'Taladro Impacto' : 'Impact Driver'],
          ['duct', es ? 'Medidor Ducto 6"' : '6" Duct Check']
        ]
      },
      {
        num: 3,
        title: es ? 'Caja 1-Gang 2"×3", Gas y Contacto 120V' : '1-Gang 2"×3" Hood Box, Gas & 120V',
        note: es
          ? 'Cableado directo Zephyr caja 2"×3" (~83"–86", ~1" salida). Gas/120V atrás en 0-9/16"–4-15/16" con técnicos con licencia.'
          : 'Zephyr direct hardwire 1-gang 2"×3" box (~83"–86", ~1" proud). Rear gas/120V in 0-9/16"–4-15/16" bay (licensed trades).',
        equip: [
          ['box', es ? 'Caja 1-Gang 2"×3"' : '1-Gang 2"×3" Box'],
          ['tester', es ? 'Probador Voltaje' : 'Voltage Tester'],
          ['wrench', es ? 'Llave Gas' : 'Pipe Wrench'],
          ['level', es ? 'Nivel Corto' : 'Torpedo Level']
        ]
      },
      {
        num: 4,
        title: es ? 'HardieBacker 0.42" y Azulejo Sin Metal' : '0.42" HardieBacker & Zero-Metal Tile',
        note: es
          ? 'Tablaroca 1/2" (0.50") a HardieBacker 0.42" (~1/16" pasta, sin calzas). Norte 90° solo silicón; Sur pintado = bullnose, lápiz, madera o borde esmaltado (0 metal).'
          : '1/2" drywall (0.50") meets 0.42" HardieBacker (~1/16" skim, NO stud shims). North 90° = silicone only; South painted return = bullnose, pencil, wood, or glazed edge (zero metal).',
        equip: [
          ['trowel', es ? 'Llana Dentada' : 'Notched Trowel'],
          ['saw', es ? 'Cortadora Agua' : 'Wet Tile Saw'],
          ['spacer', es ? 'Separadores' : 'Tile Spacers'],
          ['silicone', es ? 'Pistola Silicón' : 'Silicone Gun']
        ]
      }
    ];

    grid.innerHTML = steps.map((st) => `
      <article class="step-card" data-step-card="${st.num}">
        <div>
          <div class="step-card-head">
            <span class="step-num">${st.num}</span>
            <h3 class="step-card-title">${esc(st.title)}</h3>
          </div>
          <p class="step-card-note" style="margin-top:6px;">${esc(st.note)}</p>
        </div>
        <details class="step-equip-details">
          <summary class="step-equip-summary">${es ? 'Equipo Necesario y Calcular Materiales' : 'Equipment Needed &amp; Calculate Materials'}</summary>
          <div class="step-equip-body">
            <div class="equip-strip">
              ${st.equip.map(([iconKey, lbl]) => `
                <div class="equip-chip">${TOOL_ICONS[iconKey] || ''}<span>${esc(lbl)}</span></div>
              `).join('')}
            </div>
            <div class="step-card-foot">
              <button type="button" class="btn btn-sm btn-essex step-calc-btn" data-calc-step="${st.num}">
                ${es ? 'Calcular Materiales' : 'Calculate Materials'} &darr;
              </button>
            </div>
          </div>
        </details>
      </article>
    `).join('');

    grid.querySelectorAll('[data-calc-step]').forEach((btn) => {
      btn.addEventListener('click', () => focusStepMaterials(Number(btn.getAttribute('data-calc-step'))));
    });
  }

  function focusStepMaterials(stepNum) {
    const tk = computeTakeoff();
    const m = computeDerived();
    const es = currentLang === 'es';
    const banner = document.getElementById('step-calc-banner');
    const panel = document.getElementById('takeoff-panel');
    const mapCards = { 1: ['tile', 'backer'], 2: ['blocking', 'backer'], 3: ['blocking'], 4: ['tile', 'backer', 'edge'] };
    const focusKeys = mapCards[stepNum] || ['tile'];

    const summaries = {
      1: es
        ? `<strong>Paso 1 (Medición y Subpiso):</strong> Muro ${toFrac16(m.wallW)} × ${toFrac16(m.ceilH)} · ${m.floorInstalled ? 'Piso terminado (0")' : `Subpiso desnudo (+${toFrac16(m.floorT)})`} → Área azulejo neta ${tk.tile_net_sqft} sq ft.`
        : `<strong>Step 1 (Wall & Floor Datum):</strong> Wall ${toFrac16(m.wallW)} × ${toFrac16(m.ceilH)} · ${m.floorInstalled ? 'Finished floor (0" offset)' : `Bare subfloor (+${toFrac16(m.floorT)})`} → Net tile area ${tk.tile_net_sqft} sq ft.`,
      2: es
        ? `<strong>Paso 2 (Refuerzos y Ducto):</strong> ${tk.blocking_total_lf} LF madera sólida (${tk.blocking_8ft_sticks} × 8') · Tablaroca 1/2" + HardieBacker 0.42" sin calzas · Ducto rígido liso ≥6" (campana únicamente).`
        : `<strong>Step 2 (Blocking & Duct):</strong> ${tk.blocking_total_lf} LF solid wood blocking (${tk.blocking_8ft_sticks} × 8' pcs) · 1/2" drywall to 0.42" HardieBacker (NO stud shims) · Dedicated ≥6" smooth rigid hood duct.`,
      3: es
        ? `<strong>Paso 3 (Eléctrico y Gas):</strong> 1 caja sencilla 2"×3" (~83"–86", ~1" salida) para cableado directo Zephyr 14/2 + 2 contactos 20A (W1/W2) + llave/tee gas en franja trasera (técnicos con licencia).`
        : `<strong>Step 3 (Rough-In MEP):</strong> 1× 1-gang 2"×3" box (~83"–86", ~1" proud) for Zephyr 14/2 direct hardwire + 2× 20A counter outlets (W1/W2) + rear gas stub/valve (licensed trades).`,
      4: es
        ? `<strong>Paso 4 (Respaldo y Azulejo Sin Metal):</strong> ${tk.tile_gross_sqft} sq ft azulejo (+${tk.waste_pct}%)${tk.tile_boxes_proposed ? ` · <strong>${tk.tile_boxes_proposed} cajas</strong>` : ''} + ${tk.backer_sheets_3x5} hojas HardieBacker 0.42" (junta ~1/16" pasta a tablaroca 1/2", sin calzas) + Sur: ${tk.south_edge_label_es} (${tk.south_edge_qty_es}) + 1 tubo silicón Norte 90°.`
        : `<strong>Step 4 (Backer & Zero-Metal Tile):</strong> ${tk.tile_gross_sqft} sq ft tile (+${tk.waste_pct}%)${tk.tile_boxes_proposed ? ` · <strong>${tk.tile_boxes_proposed} boxes</strong>` : ''} + ${tk.backer_sheets_3x5} sheets 0.42" HardieBacker (~1/16" skim to 1/2" drywall, NO stud shims) + South: ${tk.south_edge_label_en} (${tk.south_edge_qty_en}) + 1 tube silicone North 90°.`
    };

    if (banner) {
      banner.hidden = false;
      banner.innerHTML = `<span>${summaries[stepNum] || summaries[4]}</span><button type="button" class="btn btn-sm" id="btn-dismiss-step-calc">${es ? 'Cerrar' : 'Dismiss'}</button>`;
      const dis = document.getElementById('btn-dismiss-step-calc');
      if (dis) dis.addEventListener('click', () => {
        banner.hidden = true;
        document.querySelectorAll('#takeoff-grid .takeoff-card').forEach((c) => c.classList.remove('card-focus'));
      });
    }
    document.querySelectorAll('#takeoff-grid .takeoff-card').forEach((c) => {
      c.classList.toggle('card-focus', focusKeys.includes(c.getAttribute('data-takeoff-card')));
    });
    if (panel) panel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function renderProductLookupPanel() {
    ensureStateDefaults(state);
    const es = currentLang === 'es';
    const setText = (id, t) => { const el = document.getElementById(id); if (el) el.textContent = t; };
    setText('pl-title', es
      ? 'Buscador de Azulejo — resultados para que los confirmes (0 precios)'
      : 'Tile Product Lookup — results shown for you to confirm (zero prices)');
    setText('pl-tab-query', es ? 'Buscar Nombre / SKU' : 'Search Name / SKU');
    setText('pl-tab-url', es ? 'URL del Producto' : 'Product URL');
    setText('pl-tab-camera', es ? 'Cámara / Foto de Caja' : 'Camera / Box Photo');
    setText('btn-pl-search', es ? 'Buscar Azulejo' : 'Look Up Tile');
    setText('btn-pl-url', es ? 'Leer URL' : 'Fetch URL Specs');
    setText('btn-pl-camera', es ? 'Escanear Etiqueta con Cámara' : 'Scan Label w/ Camera');
    setText('btn-pl-upload', es ? 'Subir Foto de Caja/Etiqueta' : 'Upload Box / Tag Photo');
    setText('pl-camera-hint', es
      ? 'Toma o sube la foto de la etiqueta para buscarla. El resultado se muestra para revisarlo; nada cambia hasta que eliges “Usar este azulejo”.'
      : 'Snap or upload the carton label to look it up. The result is shown for you to check; nothing changes until you choose “Use this tile”.');

    ['query', 'url', 'camera'].forEach((mode) => {
      const tab = document.getElementById(`pl-tab-${mode}`);
      const pane = document.getElementById(`pl-pane-${mode}`);
      const on = activeLookupMode === mode;
      if (tab) { tab.classList.toggle('active', on); tab.setAttribute('aria-selected', String(on)); }
      if (pane) pane.hidden = !on;
    });

    const prod = state.takeoff_settings.selected_tile_product;
    const meta = activeLookupMeta;
    const resBox = document.getElementById('pl-result-box');
    const candRow = document.getElementById('pl-candidates-row');
    const srcPill = document.getElementById('pl-source-pill');
    const how = [...new Set([meta.method, meta.source].filter(Boolean))].join(' · ');
    const OUTCOME_TXT = {
      matched: es ? `Coincidencia encontrada${how ? ` · ${how}` : ''} — revisa y usa si es correcta` : `Match found${how ? ` · ${how}` : ''} — review, then use it if right`,
      ambiguous: es ? 'Varias coincidencias posibles — elige una o refina la búsqueda' : 'Several possible matches — pick one or refine the search',
      no_match: es ? 'Sin coincidencia — la selección actual no cambió' : 'No match — current selection unchanged',
      unavailable: es ? 'Búsqueda no disponible — la selección actual no cambió' : 'Lookup unavailable — current selection unchanged',
      unconfirmed: es ? 'Resultado no confirmado como coincidencia — elige solo si es correcto' : 'Result not confirmed as a match — pick only if it is right',
      offline_suggestions: es ? 'Búsqueda no disponible · sugerencias del catálogo de esta página (no identificadas)' : 'Lookup unavailable · suggestions from this page\'s catalog (not identified)'
    };
    if (srcPill) {
      if (meta.outcome) {
        srcPill.className = `pill ${meta.outcome === 'matched' ? 'pill-pass' : 'pill-warn'}`;
        srcPill.textContent = OUTCOME_TXT[meta.outcome] || meta.outcome;
      } else {
        srcPill.className = 'pill pill-info';
        srcPill.textContent = es ? 'Listo · Nombre, URL o Foto' : 'Ready · Name, URL, or Box Photo';
      }
    }
    const tri = (v, yes, no, unk) => (v === true ? yes : (v === false ? no : unk));
    const productHtml = (p) => {
      const dims = p.width_in && p.height_in
        ? `${p.width_in}" × ${p.height_in}"${p.thickness_in ? ` · ${p.thickness_in}" ${es ? 'espesor' : 'thick'}` : ''}`
        : (es ? 'Medida desconocida — confirmar en la caja' : 'Size unknown — confirm on the box');
      const boxTxt = p.sqft_per_box
        ? `${p.sqft_per_box} sq ft/${es ? 'caja' : 'box'}`
        : (es ? 'pies²/caja desconocido' : 'sq ft/box unknown');
      const trimTxt = [
        tri(p.bullnose_available,
          es ? `Bullnose listado${p.bullnose_length_in ? ` (${p.bullnose_length_in}")` : ''}` : `Bullnose listed${p.bullnose_length_in ? ` (${p.bullnose_length_in}")` : ''}`,
          es ? 'Bullnose listado como no disponible' : 'Bullnose listed as not available',
          es ? 'Bullnose: desconocido' : 'Bullnose: unknown'),
        tri(p.glazed_edge_available,
          es ? 'Borde esmaltado listado' : 'Glazed edge listed',
          es ? 'Borde esmaltado listado como no disponible' : 'Glazed edge listed as not available',
          es ? 'Borde esmaltado: desconocido' : 'Glazed edge: unknown')
      ].join(' · ');
      const parts = (p.matching_trim_parts || []).map((pt) => `${esc(pt.name || pt.type || '?')}${pt.length_in ? ` (${pt.length_in}")` : ''}${pt.sku ? ` <span class="boundary-tag">${esc(pt.sku)}</span>` : ''}${pt.conflicts_zero_metal_rule ? ` <span class="boundary-tag">${es ? 'metal — choca con la regla sin metal' : 'metal — conflicts with the zero-metal rule'}</span>` : ''}`);
      const partsHtml = parts.length ? `<div style="margin-top:4px;"><strong>${es ? 'Piezas de remate listadas:' : 'Trim parts listed:'}</strong> ${parts.join(' · ')}</div>` : '';
      const recs = [];
      if (p.recommended_pattern) recs.push(`${es ? 'patrón' : 'pattern'}: ${esc(p.recommended_pattern)}`);
      if (p.recommended_trim_options && p.recommended_trim_options.length) recs.push(`${es ? 'remate' : 'trim'}: ${p.recommended_trim_options.map(esc).join(', ')}`);
      const id = p.identification;
      const idTxt = id ? (id.verified
        ? (es ? `Registro de catálogo verificado${id.provenance ? ` · ${esc(id.provenance)}` : ''}` : `Verified catalog record${id.provenance ? ` · ${esc(id.provenance)}` : ''}`)
        : (id.method === 'model_extraction'
          ? (es ? 'Extracción del modelo (sin verificar)' : 'Model extraction (unverified)')
          : (es ? `${esc(id.method || 'catálogo')} (sin procedencia registrada)` : `${esc(id.method || 'catalog')} (no recorded provenance)`))) : '';
      const unk = (p.unknown_fields || []).concat(p.invalid_fields || []);
      const sel = p.selection ? `<div style="color:#4b5c69;margin-top:2px;">${es ? 'Elegido' : 'Chosen'}: ${esc(p.selection.how || '')}${p.selection.method || p.selection.source ? ` · ${esc([p.selection.method, p.selection.source].filter(Boolean).join(' · '))}` : ''}</div>` : '';
      return `
          <div><strong>${esc(p.name || p.sku || (es ? 'Producto sin nombre' : 'Unnamed product'))}</strong>${p.brand ? ` · ${esc(p.brand)}` : ''}${p.sku ? ` <span class="boundary-tag">${esc(p.sku)}</span>` : ''}</div>
          <div>${esc(dims)} · ${esc(boxTxt)}</div>
          <div style="color:#2f4f42;font-weight:600;">${esc(trimTxt)}</div>
          ${partsHtml}
          ${recs.length ? `<div style="color:#4b5c69;margin-top:2px;">${es ? 'Recomendado por la fuente (no aplicado)' : 'Source recommends (not applied)'}: ${recs.join(' · ')}</div>` : ''}
          ${p.zero_metal_trim_guidance ? `<div style="color:#2f4f42;margin-top:3px;">${esc(p.zero_metal_trim_guidance)}</div>` : ''}
          ${p.notes ? `<div style="color:#4b5c69;margin-top:2px;">${esc(p.notes)}</div>` : ''}
          ${idTxt ? `<div style="color:#4b5c69;margin-top:2px;">${idTxt}</div>` : ''}
          ${unk.length ? `<div style="color:#9a5b06;margin-top:2px;">${es ? 'Desconocido o no válido' : 'Unknown or invalid'}: ${unk.map(esc).join(', ')}</div>` : ''}
          ${sel}`;
    };
    if (resBox) {
      const tk = computeTakeoff();
      resBox.hidden = false;
      const parts = [];
      if (prod) {
        parts.push(`<div style="font-size:0.78rem;color:#4b5c69;">${es ? 'Selección actual (local hasta guardar)' : 'Current selection (local until saved)'}${tk.tile_boxes_proposed ? ` · <strong>${tk.tile_boxes_proposed} ${es ? 'cajas' : 'boxes'}</strong>` : ''}</div>${productHtml(prod)}`);
      } else {
        parts.push(es
          ? `<strong>Área del muro: ${tk.tile_net_sqft} pies² netos</strong> (${tk.tile_gross_sqft} pies² con +${tk.waste_pct}% margen) · Ningún azulejo seleccionado aún — busca por nombre, pega un enlace o escanea la etiqueta de la caja.`
          : `<strong>Wall area: ${tk.tile_net_sqft} sq ft net</strong> (${tk.tile_gross_sqft} sq ft w/ +${tk.waste_pct}% waste) · No tile selected yet — search by name, paste a URL, or scan a tile label.`);
      }
      if (meta.proposal) {
        parts.push(`<div style="margin-top:6px;border-top:1px dashed #cbd5e1;padding-top:4px;"><div style="font-size:0.78rem;color:#4b5c69;">${es ? 'Resultado de la búsqueda (no aplicado)' : 'Lookup result (not applied)'}</div>${productHtml(meta.proposal)}</div>`);
      }
      if (meta.unavailable_reason) parts.push(`<div style="margin-top:4px;">${es ? 'Motivo' : 'Reason'}: ${esc(meta.unavailable_reason)}</div>`);
      if (meta.url_not_retrieved) parts.push(`<div style="margin-top:4px;color:#4b5c69;">${es ? 'El enlace no se abrió; el resultado no viene de esa página.' : 'The link was not opened; the result does not come from that page.'}</div>`);
      (meta.conflicts || []).forEach((c) => parts.push(`<div style="margin-top:4px;color:#9a5b06;">${es ? 'Choca con una regla del proyecto' : 'Conflicts with a project rule'} (${esc(c.rule)}): ${esc(c.detail || c.field)}</div>`));
      if (meta.guidance) parts.push(`<div style="color:#2f4f42;margin-top:3px;">${esc(meta.guidance)}</div>`);
      if (meta.error) parts.push(`<div style="margin-top:4px;">${esc(meta.error)}</div>`);
      resBox.className = `pl-result-box${meta.outcome && meta.outcome !== 'matched' ? ' pl-fallback' : ''}`;
      resBox.innerHTML = parts.join('');
    }
    if (candRow) {
      const cands = meta.candidates || [];
      const btns = [];
      if (meta.proposal) btns.push(`<button type="button" class="pl-cand-btn" data-pl-use="1"><strong>${es ? 'Usar este azulejo' : 'Use this tile'}</strong></button>`);
      cands.slice(0, 4).forEach((c, idx) => btns.push(`<button type="button" class="pl-cand-btn" data-pl-cand="${idx}">${esc(c.name || c.sku || `${es ? 'Opción' : 'Option'} ${idx + 1}`)}</button>`));
      if (btns.length) {
        candRow.hidden = false;
        candRow.innerHTML = (cands.length ? `<span>${meta.outcome === 'matched' ? (es ? 'Otras opciones:' : 'Other options:') : (es ? 'Sugerencias (no identificadas):' : 'Suggestions (not identified):')}</span>` : '') + btns.join('');
        candRow.querySelector('[data-pl-use]')?.addEventListener('click', () => selectLookupProduct(meta.proposal, 'used lookup match'));
        candRow.querySelectorAll('[data-pl-cand]').forEach((btn) => {
          btn.addEventListener('click', () => {
            const picked = cands[Number(btn.getAttribute('data-pl-cand'))];
            if (picked) selectLookupProduct(picked, 'picked suggestion');
          });
        });
      } else {
        candRow.hidden = true;
      }
    }
  }

  function showLookupOutcome(result) {
    activeLookupMeta = {
      outcome: result.outcome || null,
      method: result.method || null,
      source: result.source || null,
      proposal: result.proposal || null,
      candidates: Array.isArray(result.candidates) ? result.candidates : [],
      error: result.error || null,
      contract: !!result.contract,
      unavailable_reason: result.unavailable_reason || null,
      conflicts: Array.isArray(result.conflicts) ? result.conflicts : [],
      guidance: result.guidance || null,
      url_not_retrieved: !!result.url_not_retrieved
    };
    renderAll();
  }

  /* Deliberate choice only (the "Use this tile" button or a picked suggestion). Fills the product's known fields as a
     visible local proposal; unknown fields stay unknown instead of keeping the previous tile's values. Trim and waste
     choices are left as they are; the product's recommendations are shown beside them. Saving is a separate step. */
  function selectLookupProduct(prod, how) {
    const clean = sanitizeTileProduct(prod);
    if (!clean) return;
    ensureStateDefaults(state);
    clean.selection = {
      how: how || 'picked',
      method: activeLookupMeta.method || null,
      source: activeLookupMeta.source || null,
      at: new Date().toISOString()
    };
    state.takeoff_settings.selected_tile_product = clean;
    state.takeoff_settings.tile_box_sqft = clean.sqft_per_box;
    /* The previous size sketch is not this product's size: clear it, so an unknown size stays unknown in the drawing. */
    if ('tile_size_key' in state.takeoff_settings) state.takeoff_settings.tile_size_key = null;
    hasUnsyncedLocalEdits = true;
    syncFormFromState();
    renderAll();
    const es = currentLang === 'es';
    const nm = clean.name || clean.sku || (es ? 'producto sin nombre' : 'unnamed product');
    showToast(es ? `Propuesta local: ${nm} (sin guardar)` : `Local proposal: ${nm} (not saved)`, 'ok');
  }

  /* Calls POST https://mac-mini.tailcf4007.ts.net/api/unit4/product-lookup (check_matching_trim_parts: true, WITHOUT include_retail_estimate; strict 0 $) */
  async function runProductLookup(payload) {
    const es = currentLang === 'es';
    const body = { category: 'tile', check_matching_trim_parts: true };
    if (payload.query) body.query = String(payload.query).trim();
    if (payload.url) body.url = String(payload.url).trim();
    if (payload.image_base64) {
      body.image_base64 = String(payload.image_base64);
      body.image_mime = payload.image_mime || 'image/jpeg';
    }
    const pill = document.getElementById('pl-source-pill');
    if (pill) {
      pill.className = 'pill pill-warn';
      pill.textContent = es ? 'Buscando especificaciones…' : 'Looking up tile specs…';
    }
    let result = null;
    try {
      const res = await fetchJsonWithTimeout(`${lookupOrigin}/api/unit4/product-lookup`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body)
      }, 8000);
      if (res.ok && res.data) result = normalizeLookupResponse(res.data);
    } catch (_) {
      result = null;
    }
    /* The backend's own attempt facts (reason, link not opened, conflicts, guidance) are kept even when offline suggestions are shown. */
    const backendFacts = result ? {
      unavailable_reason: result.unavailable_reason || null,
      url_not_retrieved: !!result.url_not_retrieved,
      conflicts: Array.isArray(result.conflicts) ? result.conflicts : [],
      guidance: result.guidance || null,
      backend_method: result.method || null,
      backend_source: result.source || null
    } : null;
    if (!result || result.outcome === 'unavailable') {
      /* Backend unavailable: offer offline catalog suggestions for typed text only. A photo cannot be matched offline. */
      const text = `${body.query || ''} ${body.url || ''}`.trim();
      result = text ? matchLocalTileFallback(body.query, body.url) : {
        outcome: 'unavailable', method: null, source: null, proposal: null, candidates: [], contract: false
      };
      result.backendUnavailable = true;
      if (backendFacts) Object.assign(result, backendFacts);
      if (result.outcome === 'no_match') result.outcome = 'unavailable';
    }
    showLookupOutcome(result);
    return { outcome: result.outcome, method: result.method, source: result.source, proposal: result.proposal, candidates: result.candidates };
  }

  function compressImageFileToBase64(file) {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onerror = () => reject(new Error('Could not read photo'));
      reader.onload = () => {
        const img = new Image();
        img.onerror = () => resolve({ dataUrl: String(reader.result || ''), mime: file.type || 'image/jpeg' });
        img.onload = () => {
          const maxDim = 1280;
          const scale = Math.min(1, maxDim / Math.max(img.width || 1, img.height || 1));
          const c = document.createElement('canvas');
          c.width = Math.max(1, Math.round(img.width * scale));
          c.height = Math.max(1, Math.round(img.height * scale));
          c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
          resolve({ dataUrl: c.toDataURL('image/jpeg', 0.82), mime: 'image/jpeg' });
        };
        img.src = String(reader.result || '');
      };
      reader.readAsDataURL(file);
    });
  }

  function stopTileCameraStream() {
    if (activeCamStream) {
      activeCamStream.getTracks().forEach((t) => { try { t.stop(); } catch (_) {} });
      activeCamStream = null;
    }
    const vid = document.getElementById('u4-cam-video');
    if (vid) vid.srcObject = null;
  }

  function closeTileCameraModal() {
    stopTileCameraStream();
    capturedCamDataUrl = null;
    const modal = document.getElementById('u4-tile-camera-modal');
    if (modal) modal.hidden = true;
  }

  async function openTileCameraModal() {
    const isTouch = 'ontouchstart' in window && navigator.maxTouchPoints > 0;
    if (isTouch || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      const camInp = document.getElementById('inp-pl-file-camera') || document.getElementById('inp-pl-file');
      if (camInp) camInp.click();
      return;
    }
    const modal = document.getElementById('u4-tile-camera-modal');
    const vid = document.getElementById('u4-cam-video');
    const prev = document.getElementById('u4-cam-preview');
    const btnCap = document.getElementById('btn-cam-capture');
    const btnRet = document.getElementById('btn-cam-retake');
    const btnUse = document.getElementById('btn-cam-use');
    const btnSw = document.getElementById('btn-cam-switch');
    const st = document.getElementById('cam-modal-status');
    if (!modal || !vid) return;

    capturedCamDataUrl = null;
    vid.hidden = false;
    if (prev) prev.hidden = true;
    if (btnCap) btnCap.hidden = false;
    if (btnRet) btnRet.hidden = true;
    if (btnUse) btnUse.hidden = true;
    modal.hidden = false;

    try {
      stopTileCameraStream();
      try {
        activeCamStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: { ideal: activeCamFacing } }, audio: false });
      } catch (_) {
        activeCamStream = await navigator.mediaDevices.getUserMedia({ video: true, audio: false });
      }
      vid.srcObject = activeCamStream;
      if (btnSw && navigator.mediaDevices.enumerateDevices) {
        const devs = await navigator.mediaDevices.enumerateDevices();
        btnSw.hidden = devs.filter((d) => d.kind === 'videoinput').length < 2;
      }
      if (st) st.textContent = currentLang === 'es' ? 'Apunta a la etiqueta de la caja de azulejo y toca Capturar.' : 'Point camera at the tile carton label and tap Capture Label.';
    } catch (_) {
      closeTileCameraModal();
      const fileInp = document.getElementById('inp-pl-file');
      if (fileInp) fileInp.click();
    }
  }

  function wireWaveCControls() {
    document.getElementById('btn-stud-one-bay')?.addEventListener('click', () => {
      ensureStateDefaults(state);
      state.options.stud_layout = 'one_bay';
      hasUnsyncedLocalEdits = true;
      renderAll();
    });
    document.getElementById('btn-stud-center')?.addEventListener('click', () => {
      ensureStateDefaults(state);
      state.options.stud_layout = 'center_stud';
      hasUnsyncedLocalEdits = true;
      renderAll();
    });

    document.querySelectorAll('#tile-size-pills [data-tile-size]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const k = btn.getAttribute('data-tile-size');
        ensureStateDefaults(state);
        state.takeoff_settings.tile_size_key = state.takeoff_settings.tile_size_key === k ? null : k;
        hasUnsyncedLocalEdits = true;
        renderAll();
      });
    });
    document.getElementById('btn-tile-size-clear')?.addEventListener('click', () => {
      ensureStateDefaults(state);
      state.takeoff_settings.tile_size_key = null;
      state.takeoff_settings.selected_tile_product = null;
      state.takeoff_settings.tile_box_sqft = null;
      activeLookupMeta = { outcome: null, method: null, source: null, proposal: null, candidates: [], error: null, contract: false };
      hasUnsyncedLocalEdits = true;
      syncFormFromState();
      renderAll();
    });

    document.querySelectorAll('#tile-orient-pills [data-tile-orient]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const o = btn.getAttribute('data-tile-orient');
        if (!['horizontal', 'vertical', 'diagonal', 'herringbone'].includes(o)) return;
        ensureStateDefaults(state);
        state.takeoff_settings.tile_orientation = o;
        if (o === 'diagonal' || o === 'herringbone') {
          state.takeoff_settings.waste_pct = 20;
        } else if (state.takeoff_settings.tile_pattern === 'stacked') {
          state.takeoff_settings.waste_pct = 10;
        } else {
          state.takeoff_settings.waste_pct = 15;
        }
        hasUnsyncedLocalEdits = true;
        syncFormFromState();
        renderAll();
      });
    });

    document.querySelectorAll('#tile-pattern-pills [data-tile-pattern]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const p = btn.getAttribute('data-tile-pattern');
        if (!['stacked', 'brick50', 'third'].includes(p)) return;
        ensureStateDefaults(state);
        state.takeoff_settings.tile_pattern = p;
        if (state.takeoff_settings.tile_orientation !== 'diagonal' && state.takeoff_settings.tile_orientation !== 'herringbone') {
          state.takeoff_settings.waste_pct = p === 'stacked' ? 10 : 15;
        }
        hasUnsyncedLocalEdits = true;
        syncFormFromState();
        renderAll();
      });
    });

    document.getElementById('btn-waste-20')?.addEventListener('click', () => {
      applyPatchToLocalState({ takeoff_settings: { waste_pct: 20 } });
    });

    document.getElementById('chk-cap-ceiling')?.addEventListener('change', (e) => {
      ensureStateDefaults(state);
      state.takeoff_settings.cap_ceiling = !!e.target.checked;
      hasUnsyncedLocalEdits = true;
      renderAll();
    });

    document.getElementById('btn-floor-bare')?.addEventListener('click', () => {
      ensureStateDefaults(state);
      state.options.floor_condition = 'bare_subfloor';
      hasUnsyncedLocalEdits = true;
      renderAll();
    });
    document.getElementById('btn-floor-finished')?.addEventListener('click', () => {
      ensureStateDefaults(state);
      state.options.floor_condition = 'finished_installed';
      hasUnsyncedLocalEdits = true;
      renderAll();
    });
    document.getElementById('inp-subfloor-allow')?.addEventListener('change', (e) => {
      const v = Number(e.target.value);
      if (Number.isFinite(v) && v >= 0 && v <= 4) {
        state.dimensions.floor_buildup_t_in.value = v;
        state.options.floor_condition = 'bare_subfloor';
        hasUnsyncedLocalEdits = true;
        syncFormFromState();
        renderAll();
      }
    });

    document.querySelectorAll('#zero-metal-options [data-edge-opt]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const opt = btn.getAttribute('data-edge-opt');
        if (ZERO_METAL_ALLOWED.includes(opt)) {
          ensureStateDefaults(state);
          state.takeoff_settings.south_edge_trim = opt;
          hasUnsyncedLocalEdits = true;
          renderAll();
        }
      });
    });

    document.querySelectorAll('[data-pl-mode]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeLookupMode = btn.getAttribute('data-pl-mode') || 'query';
        renderProductLookupPanel();
      });
    });

    const triggerQuery = () => {
      const q = document.getElementById('inp-pl-query')?.value?.trim() || '';
      if (!q) {
        showToast(currentLang === 'es' ? 'Escribe un nombre o SKU de azulejo.' : 'Enter a tile name or SKU to look up.', 'error');
        return;
      }
      if (violatesPrivateFirewall(q)) { showToast(I18N[currentLang].firewall_err, 'error'); return; }
      runProductLookup({ query: q });
    };
    document.getElementById('btn-pl-search')?.addEventListener('click', triggerQuery);
    document.getElementById('inp-pl-query')?.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') { e.preventDefault(); triggerQuery(); }
    });

    const triggerUrl = () => {
      const u = document.getElementById('inp-pl-url')?.value?.trim() || '';
      if (!/^https?:\/\//i.test(u)) {
        showToast(currentLang === 'es' ? 'Ingresa un enlace http(s) público del producto.' : 'Enter a public http(s) product URL.', 'error');
        return;
      }
      runProductLookup({ url: u });
    };
    document.getElementById('btn-pl-url')?.addEventListener('click', triggerUrl);
    document.getElementById('inp-pl-url')?.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') { e.preventDefault(); triggerUrl(); }
    });

    document.getElementById('btn-pl-camera')?.addEventListener('click', openTileCameraModal);
    document.getElementById('btn-pl-upload')?.addEventListener('click', () => document.getElementById('inp-pl-file')?.click());

    const handlePhotoFile = async (e) => {
      const file = e.target.files && e.target.files[0];
      e.target.value = '';
      if (!file) return;
      try {
        const { dataUrl, mime } = await compressImageFileToBase64(file);
        await runProductLookup({ image_base64: dataUrl, image_mime: mime });
      } catch (err) {
        showToast(`Photo error: ${err.message}`, 'error');
      }
    };
    document.getElementById('inp-pl-file')?.addEventListener('change', handlePhotoFile);
    document.getElementById('inp-pl-file-camera')?.addEventListener('change', handlePhotoFile);

    document.getElementById('btn-cam-close')?.addEventListener('click', closeTileCameraModal);
    document.getElementById('btn-cam-switch')?.addEventListener('click', () => {
      activeCamFacing = activeCamFacing === 'environment' ? 'user' : 'environment';
      openTileCameraModal();
    });
    document.getElementById('btn-cam-capture')?.addEventListener('click', () => {
      const vid = document.getElementById('u4-cam-video');
      const prev = document.getElementById('u4-cam-preview');
      if (!vid || !prev || !vid.videoWidth) return;
      const maxDim = 1280;
      const scale = Math.min(1, maxDim / Math.max(vid.videoWidth, vid.videoHeight));
      prev.width = Math.max(1, Math.round(vid.videoWidth * scale));
      prev.height = Math.max(1, Math.round(vid.videoHeight * scale));
      prev.getContext('2d').drawImage(vid, 0, 0, prev.width, prev.height);
      capturedCamDataUrl = prev.toDataURL('image/jpeg', 0.82);
      stopTileCameraStream();
      vid.hidden = true;
      prev.hidden = false;
      document.getElementById('btn-cam-capture').hidden = true;
      document.getElementById('btn-cam-retake').hidden = false;
      document.getElementById('btn-cam-use').hidden = false;
    });
    document.getElementById('btn-cam-retake')?.addEventListener('click', openTileCameraModal);
    document.getElementById('btn-cam-use')?.addEventListener('click', async () => {
      const dataUrl = capturedCamDataUrl;
      closeTileCameraModal();
      if (dataUrl) await runProductLookup({ image_base64: dataUrl, image_mime: 'image/jpeg' });
    });
  }

  /* ── Unified Public Integration Contract (window.U4PLAN + window.U4KS4 alias) ── */
  const U4PLAN_API = {
    planId: 'kitchen-west-ks4',
    getSvgElement() {
      return document.getElementById('ks4-svg');
    },
    getState() {
      return deepClone(state);
    },
    getTakeoff() {
      return computeTakeoff();
    },
    getScaleInfo() {
      return deepClone(lastScaleInfo);
    },
    getView() {
      return activeView;
    },
    setView(v) {
      if (v === 'elevation' || v === 'coupled') {
        activeView = v;
        renderAll();
      }
    },
    setStudLayout(layout) {
      if (layout === 'one_bay' || layout === 'center_stud') {
        ensureStateDefaults(state);
        state.options.stud_layout = layout;
        renderAll();
      }
    },
    setFloorCondition(cond) {
      if (cond === 'bare_subfloor' || cond === 'finished_installed') {
        ensureStateDefaults(state);
        state.options.floor_condition = cond;
        renderAll();
      }
    },
    setZeroMetalEdge(opt) {
      if (ZERO_METAL_ALLOWED.includes(opt)) {
        ensureStateDefaults(state);
        state.takeoff_settings.south_edge_trim = opt;
        renderAll();
      }
    },
    runProductLookup(payload) {
      return runProductLookup(payload || {});
    },
    getLang() {
      return currentLang;
    },
    getRevisionStamp() {
      return computeRevisionStamp();
    },
    getAnnotationDataUrl() {
      const canvas = document.getElementById('ks4-sketch-canvas');
      if (!canvas || !drawPoints.length) return null;
      try {
        return canvas.toDataURL('image/png');
      } catch (_) {
        return null;
      }
    },
    setLang(lang) {
      if (lang === 'en' || lang === 'es' || lang === 'ru') {
        currentLang = lang;
        renderAll();
      }
    },
    applyLocalPatch(patch) {
      applyPatchToLocalState(patch);
    },
    applyLiveData(payload) {
      const d = payload && payload.data && typeof payload.data === 'object' && !payload.dimensions && !payload.measured_dimensions ? payload.data : payload;
      if (!d || typeof d !== 'object') return false;
      const DIM_BOUNDS = {
        wall_width_in: [36, 120],
        ceiling_height_in: [84, 168],
        floor_buildup_t_in: [0, 4],
        counter_height_in: [24, 48],
        hood_bottom_aff_in: [60, 80],
        left_base_cab_in: [6, 48],
        range_opening_in: [20, 60],
        right_base_cab_in: [6, 48],
        lower_blocking_min_aff_in: [48, 120],
        lower_blocking_max_aff_in: [48, 120],
        upper_blocking_min_aff_in: [72, 168],
        left_chase_width_in: [1, 48]
      };
      function validFinite(rawVal, bounds) {
        if (rawVal === null || rawVal === undefined || typeof rawVal === 'boolean' || typeof rawVal === 'object') return null;
        if (typeof rawVal === 'string' && rawVal.trim() === '') return null;
        const num = Number(rawVal);
        if (!Number.isFinite(num)) return null;
        if (bounds && (num < bounds[0] || num > bounds[1])) return null;
        return num;
      }
      const cleanPatch = {};
      let appliedCount = 0;
      const srcDims = d.dimensions || d.measured_dimensions;
      if (srcDims && typeof srcDims === 'object') {
        const RUN_KEYS = ['wall_width_in', 'left_base_cab_in', 'range_opening_in', 'right_base_cab_in'];
        const candRun = {};
        let anyRunProvided = false;
        let anyRunInvalid = false;
        RUN_KEYS.forEach((rk) => {
          if (Object.prototype.hasOwnProperty.call(srcDims, rk)) {
            anyRunProvided = true;
            const u = srcDims[rk];
            const rv = (u && typeof u === 'object') ? u.value : u;
            const vv = validFinite(rv, DIM_BOUNDS[rk]);
            if (vv === null) anyRunInvalid = true;
            else candRun[rk] = vv;
          }
        });
        const effW = ('wall_width_in' in candRun) ? candRun.wall_width_in : (Number(state.dimensions.wall_width_in.value) || 66.25);
        const effL = ('left_base_cab_in' in candRun) ? candRun.left_base_cab_in : (Number(state.dimensions.left_base_cab_in.value) || 18);
        const effR = ('range_opening_in' in candRun) ? candRun.range_opening_in : (Number(state.dimensions.range_opening_in.value) || 30);
        const effN = ('right_base_cab_in' in candRun) ? candRun.right_base_cab_in : (Number(state.dimensions.right_base_cab_in.value) || 18);
        const candAppHw = (d.appliances && d.appliances.hood && typeof d.appliances.hood === 'object' && 'width_in' in d.appliances.hood)
          ? validFinite(d.appliances.hood.width_in, [24, 60])
          : (Object.prototype.hasOwnProperty.call(srcDims, 'hood_width_in')
            ? validFinite((srcDims.hood_width_in && typeof srcDims.hood_width_in === 'object') ? srcDims.hood_width_in.value : srcDims.hood_width_in, [24, 60])
            : (Number(state.appliances.hood.width_in) || 29.875));
        const runValidAndFits = !anyRunProvided || (!anyRunInvalid && (effL + effR + effN) <= (effW + 0.5) && candAppHw !== null && candAppHw <= (effW + 0.5));

        Object.keys(srcDims).forEach((k) => {
          if (!Object.prototype.hasOwnProperty.call(DIM_BOUNDS, k) || !state.dimensions[k]) return;
          if (RUN_KEYS.includes(k) && !runValidAndFits) return;
          const upd = srcDims[k];
          const rawV = (upd && typeof upd === 'object') ? upd.value : upd;
          const v = validFinite(rawV, DIM_BOUNDS[k]);
          if (v === null) return;
          if (!cleanPatch.dimensions) cleanPatch.dimensions = {};
          cleanPatch.dimensions[k] = {
            value: v,
            measure_boundary: (upd && typeof upd === 'object' && upd.measure_boundary) ? upd.measure_boundary : state.dimensions[k].measure_boundary,
            verified: (upd && typeof upd === 'object' && upd.verified) ? upd.verified : state.dimensions[k].verified,
            date: (upd && typeof upd === 'object' && upd.date) ? upd.date : state.dimensions[k].date
          };
          appliedCount++;
        });
        if (Object.prototype.hasOwnProperty.call(srcDims, 'hood_width_in')) {
          const updHw = srcDims.hood_width_in;
          const rawHw = (updHw && typeof updHw === 'object') ? updHw.value : updHw;
          const vHw = validFinite(rawHw, [24, 60]);
          const checkW = (cleanPatch.dimensions && cleanPatch.dimensions.wall_width_in)
            ? cleanPatch.dimensions.wall_width_in.value
            : (Number(state.dimensions.wall_width_in.value) || 66.25);
          if (vHw !== null && vHw <= checkW + 0.5) {
            cleanPatch.appliances = { hood: { width_in: vHw } };
            appliedCount++;
          }
        }
      }
      if (d.appliances && d.appliances.hood && typeof d.appliances.hood === 'object') {
        const vAppHw = validFinite(d.appliances.hood.width_in, [24, 60]);
        const checkW2 = (cleanPatch.dimensions && cleanPatch.dimensions.wall_width_in)
          ? cleanPatch.dimensions.wall_width_in.value
          : (Number(state.dimensions.wall_width_in.value) || 66.25);
        if (vAppHw !== null && vAppHw <= checkW2 + 0.5) {
          cleanPatch.appliances = { hood: { width_in: vAppHw } };
          appliedCount++;
        }
      }
      if (d.options && typeof d.options === 'object') {
        const co = {};
        if (d.options.rear_trim === 'island_trim_1in' || d.options.rear_trim === 'backguard_high') { co.rear_trim = d.options.rear_trim; appliedCount++; }
        if (['open_tbd', 'option_a_soffit', 'option_b_ext_z1c00sa', 'z1c_extension', 'custom_stainless', 'soffit_box', 'curved_arch'].includes(d.options.ceiling_gap_solution)) { co.ceiling_gap_solution = d.options.ceiling_gap_solution; appliedCount++; }
        if (d.options.floor_condition === 'bare_subfloor' || d.options.floor_condition === 'finished_installed') { co.floor_condition = d.options.floor_condition; appliedCount++; }
        if (d.options.stud_layout === 'one_bay' || d.options.stud_layout === 'center_stud') { co.stud_layout = d.options.stud_layout; appliedCount++; }
        if (Object.keys(co).length > 0) cleanPatch.options = co;
      }
      if (d.takeoff_settings && typeof d.takeoff_settings === 'object') {
        const ts = {};
        const wp = validFinite(d.takeoff_settings.waste_pct, [0, 50]);
        if (wp !== null) { ts.waste_pct = wp; appliedCount++; }
        const bs = validFinite(d.takeoff_settings.tile_box_sqft, [0.1, 200]);
        if (bs !== null) { ts.tile_box_sqft = bs; appliedCount++; }
        if (typeof d.takeoff_settings.deduct_chimney === 'boolean') { ts.deduct_chimney = d.takeoff_settings.deduct_chimney; appliedCount++; }
        if (ZERO_METAL_ALLOWED.includes(d.takeoff_settings.south_edge_trim)) { ts.south_edge_trim = d.takeoff_settings.south_edge_trim; appliedCount++; }
        if (Object.keys(ts).length > 0) cleanPatch.takeoff_settings = ts;
      }
      if (d.existing_original_trim && typeof d.existing_original_trim === 'object' && state.existing_original_trim) {
        const et = {};
        Object.keys(d.existing_original_trim).forEach((k) => {
          if (!state.existing_original_trim[k] || typeof state.existing_original_trim[k] !== 'object') return;
          const upd = d.existing_original_trim[k];
          const v = validFinite(upd && typeof upd === 'object' ? upd.value : upd, [0.0625, 24]);
          if (v === null) return;
          et[k] = { value: v, verified: (upd && typeof upd === 'object' && upd.verified) ? upd.verified : state.existing_original_trim[k].verified };
          appliedCount++;
        });
        if (Object.keys(et).length > 0) cleanPatch.existing_original_trim = et;
      }
      if (appliedCount === 0) return false;
      applyPatchToLocalState(cleanPatch);
      if (cleanPatch.options && cleanPatch.options.stud_layout) {
        state.options.stud_layout = cleanPatch.options.stud_layout;
        syncFormFromState();
        renderAll();
      }
      return true;
    },
    render() {
      renderAll();
    }
  };
  window.U4PLAN = U4PLAN_API;
  window.U4KS4 = U4PLAN_API;

  /* ── Smart Cross-Plan Jump Links ──────────────────────────────────── */
  function resolveCrossLinks() {
    const isWikiPlans = /\/plans\//.test(window.location.pathname || '');
    const backEl = document.getElementById('link-back-room');
    const fpTop = document.getElementById('link-full-floorplan-top');
    const fpMid = document.getElementById('link-full-floorplan');
    const langQ = `?lang=${currentLang}`;
    const backHref = isWikiPlans ? '../../#kitchen-oven-range' : '../../index.html#kitchen-oven-range';
    const fpHref = (isWikiPlans ? '../kitchen-floor-plan/index.html' : '../floor-plan-pilot/index.html') + langQ;
    if (backEl) backEl.href = backHref;
    if (fpTop) fpTop.href = fpHref;
    if (fpMid) fpMid.href = fpHref;
  }

  /* ── Boot Sequence ────────────────────────────────────────────────── */
  async function boot() {
    if (params.get('print') === '1') {
      document.body.classList.add('print-mode');
    }
    resolveCrossLinks();
    initCircleCanvas();
    wireControls();
    wireWaveCControls();
    await hydrateFromLocalJson();
    syncFormFromState();
    renderAll();
    await checkTailnetAndLoad();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
