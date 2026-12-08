#!/usr/bin/env python3
"""Build the Unit 4 trim plans (static HTML with inline SVG). One plan per room.

    python3 src/build_trim_update.py            # writes trim-update/**.html and figures/*.svg

Each room is its own plan (Bedroom, Living/Dining, Hallway). The start page only
links them and holds one shared key plan and height comparison.

To revise: edit numbers in src/data/*.json (geometry) or the wording in this
file, then re-run. Stdlib only. Nothing here touches the project folder.
"""
import re
import copy
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from trimdraw import C, fr, inch, elevation, plan, ladder  # noqa: E402
from pagekit import page, fig, nav, legend, ev, write_page  # noqa: E402
import details as D  # noqa: E402

ROOT = HERE.parent
DATA = HERE / 'data'
OUT = ROOT / 'trim-update'
ISSUE = '2026-12-06'
STATUS = 'DRAFT FOR OWNER REVIEW — NOT A CUT, ORDER OR INSTALL RELEASE'
M2IN = 39.37007874


EDIT_NOTES = []     # plain notes for whoever edited the data; the sheet builder prints them after every run


def soft(ok, text):
    """A check that only warns: the sheets are still written."""
    if not ok and text not in EDIT_NOTES:
        EDIT_NOTES.append(text)


def hard(ok, text):
    """A check that stops the build, in words, because the sheets would say something untrue."""
    if not ok:
        raise SystemExit('STOPPED. ' + text)


def SHEETS():
    """True while the paged sheet sets are being drawn (trimdraw.PRINT is set by build_sheet_sets.py)."""
    import trimdraw
    return bool(trimdraw.PRINT)


def load(name):
    return json.loads((DATA / name).read_text())


UNIT = load('unit-plan.json')
MO = UNIT['model_openings']
FACE = {k: v['model_run_in'] for k, v in UNIT['faces'].items()}


def source_list(items, extra=''):
    rows = ''.join(f"<li><code>{s['path']}</code> — {s['used_for']}.</li>" for s in items)
    return f'<ul class="small">{rows}{extra}</ul>'


def frame_rows(w, klass=None, cl=False):
    out = []
    for fm in w['frames']:
        wd, ht = fm['x1'] - fm['x0'], fm['y1'] - fm['y0']
        cells = [f"<td>{w['id']}</td>", f"<td><strong>{fm['id']}</strong></td>",
                 f"<td class='num'>{inch(fm['x0'])} → {inch(fm['x1'])}</td>"]
        if cl:
            sg = lambda v: ('−' if v < 0 else '+') + fr(abs(v))
            cells.append(f"<td class='num'>{sg(fm['x0'] - w['cl'])} → {sg(fm['x1'] - w['cl'])}</td>")
        apx = '≈' if (fm.get('approx') or w.get('approx_frames')) else ''
        cells += [f"<td class='num'>{apx}{inch(fm['y0'], not apx)} → {apx}{inch(fm['y1'], not apx)}</td>",
                  f"<td class='num'>{apx}{inch(wd, not apx)} × {apx}{inch(ht, not apx)}</td>"]
        if klass:
            cells.append(f'<td>{klass}</td>')
        out.append('<tr>' + ''.join(cells) + '</tr>')
    return ''.join(out)


def evfmt(text):
    """{{kind}} or {{kind|WORD}} in a data string becomes an evidence tag."""
    return re.sub(r'\{\{(\w+)(?:\|([^}]+))?\}\}', lambda m: ev(m.group(1), m.group(2)) if m.group(2) else ev(m.group(1)), text)


def net_in(w):
    return sum(2 * ((f['x1'] - f['x0']) + (f['y1'] - f['y0'])) for f in w['frames'])


def trim_over(wall, x):
    """Trim that sits in front of the stud bay at station x, bottom to top."""
    items = [(f['y0'], f['id']) for f in wall['frames'] if f['x0'] <= x <= f['x1']]
    items += [(r['y0'], 'rail') for r in wall.get('rails', []) if r['x0'] <= x <= r['x1']]
    return ' · '.join(n for _, n in sorted(items)) or 'no new trim'


def access_table(rows):
    """One row per outlet: where the plate goes, how the rough-in gets in, and what the trim has to know."""
    cols = ('Outlet', 'Where', 'Electrical record', 'Room-side faceplate position', 'Same bay / entry above',
            'Access method', 'Trim in front of this bay', 'Opening / patch')
    head = '<thead><tr>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr></thead>'
    # data-label lets a phone show each outlet as a stacked card instead of a wide table
    body = ''.join('<tr>' + ''.join(f'<td data-label="{h}">{c}</td>' for h, c in zip(cols, r)) + '</tr>' for r in rows)
    return f'<div class="table-scroll"><table class="access">{head}<tbody>{body}</tbody></table></div>'


TISA_OUTLET = '“horizontal and centered in the 4" space margin between the baseboard and start of the trim”.'


# ---------------------------------------------------------------------------
# Bedroom
# ---------------------------------------------------------------------------
def way_in_cell():
    return 'attic drill-down or local opening (patch)'


# owner, 2026-12-06 16:29 PT, relayed by root: "for the new circuits we will just fish the wire". Nothing here says when wire is pulled.
REC10 = 'new opening, on room circuit (daisy-chained from attic spine & J-boxes; zero old-panel circuits reused)'
PATCH_NONE = 'None marked. If a local opening is made, its patch is drawn as a line under the trim here; the plate does not move.'


def BAY_CELL():
    return ev('unk', 'NOT IDENTIFIED') + ' cavity not inspected'


def bedroom_page():
    bd = load('bedroom.json')
    dat = bd['datums']
    A, Cw = bd['walls']
    A['badge'] = ('lock', 'OPTION B + 2" RAIL — LOCKED DEC 2')
    Cw['badge'] = ('lock', 'OPTION B + 2" RAIL — LOCKED DEC 2')

    key = plan(
        UNIT, 'bed-key', (2.35, -2.8, 7.75, 1.8), 96,
        {
            'BED-A': dict(color=C['primary'], label='WALL A · frames + rail', label_at=(4.97, -1.93)),
            'BED-C': dict(color=C['primary'], label='WALL C · frames + rail', label_at=(4.95, 1.07)),
        },
        'Bedroom key plan', room_fill={'bedroom': '#e8f1f5', 'niche': '#f4eede'},
        labels=[
            dict(at=(5.2, -0.62), text='BEDROOM', size=14, weight=700),
            dict(at=(5.2, -0.38), text='155-3/4" × 142-3/16" (model)', size=10.5, fill=C['muted']),
            dict(at=(7.05, -0.4), text='WALL B · bay', size=11.5, weight=700, fill=C['muted'], rot=90),
            dict(at=(6.86, -0.4), text='paint only', size=10.5, fill=C['muted'], rot=90),
            dict(at=(3.62, 0.56), text='WALL D', size=11.5, weight=700, fill=C['muted'], anchor='start'),
            dict(at=(3.62, 0.76), text='door · no new trim', size=10.5, fill=C['muted'], anchor='start'),
            dict(at=(3.075, -1.3), text='CLOSET NICHE', size=10.5, weight=700, fill=C['fg'], rot=-90),
            dict(at=(3.26, -1.3), text='plain · no frames, no rail', size=10, fill=C['muted'], rot=-90),
            dict(at=(2.95, 0.55), text='Hall', size=11, fill=C['muted'], italic=True),
            dict(at=(5.0, 1.66), text='Living (beyond Wall C)', size=11, fill=C['muted'], italic=True),
        ],
        notes=['○ = station 0, where that wall’s widths start.', 'Blue line = wall that takes new trim.'],
    )
    elevA = elevation(A, dat, 'bed-a')
    elevC = elevation(Cw, dat, 'bed-c')
    stack = D.stack_strip(
        'bed-stack', 'Bedroom height stack, typical bay',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='RETAINED base 9-1/2"'),
               dict(y0=13.5, y1=31, kind='frame', label='lower frame 17-1/2"'),
               dict(y0=35, y1=37, kind='rail', label=''),
               dict(y0=41, y1=100, kind='frame', label='upper frame 59"'),
               dict(y0=104, y1=106, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 31, 35, 37, 41, 100, 104],
        from_base=[(13.5, '+4"'), (31, '+21-1/2"'), (35, '+25-1/2" rail bottom'), (36, '+26-1/2" rail centre'),
                   (37, '+27-1/2" rail top'), (41, '+31-1/2"'), (100, '+90-1/2"'), (104, '+94-1/2" confirmed')],
        notes=['Wall A centre upper H-B runs 55"–100" (45" tall, 18" above the rail): recorded exception.'])
    rail = D.rail_ends('bed-railends')
    scarf = D.scarf_zones('bed-scarf', [
        dict(id='A', length=122.125, frame_x=[(4.5625, 23.5625), (27.5625, 94.5625), (98.5625, 117.5625)],
             prop_zones=[(27.5625, 94.5625, 'behind headboard')]),
        dict(id='C', length=120.625, frame_x=[(4.0, 34.8125), (38.8125, 81.8125), (85.8125, 116.625)],
             prop_zones=[(34.8125, 38.8125, '4" gap'), (81.8125, 85.8125, '4" gap')]),
    ])
    corner = D.frame_corner('bed-corner')
    outlet = D.outlet_band('bed-outlet')
    proj = D.projection_order('bed-proj', with_rail=True)
    access = D.access_interface('bed-access', [
        dict(y0=0, y1=9.5, kind='ret', label='base'), dict(y0=13.5, y1=31, kind='frame', label='lower frame'),
        dict(y0=35, y1=37, kind='rail'), dict(y0=41, y1=100, kind='frame', label='upper frame'),
        dict(y0=104, y1=106, kind='ret')])
    rec_bed_new = (ev('lock', 'LOCKED') + ' new opening taking new 12/2 cable daisy-chained on one of the two shared room circuits '
                   '(zero old-panel circuits kept [RUL-20261207-32, -35, -37]); horizontal-only orientation [RUL-20261207-03]. '
                   + ev('rec') + ' Electrical record assigns circuit #10.')
    rec_bed_ex = (ev('lock', 'LOCKED') + ' 1 Bedroom spot uses an existing opening [RUL-20261207-35, -41], taking new 12/2 cable daisy-chained '
                  'on one of the two shared room circuits (zero old-panel circuits kept [RUL-20261207-32, -37]); unused existing holes: patch over. '
                  + ev('rec') + ' Electrical record assigns circuit #10.')
    plate_bed_a = (ev('lock', 'LOCKED') + ' Horizontal-only plate centred in the 4 in. gap above the 9-1/2 in. baseboard [RUL-20261207-03]. '
                   + ev('rec') + ' Standard 4-1/2 × 2-3/4 in. plate (5/8 in. clear top/bottom; plate style OPEN). '
                   + ev('unk', 'STATION OPEN') + ' Tape on site: ____.')
    plate_bed_c = (ev('lock', 'LOCKED') + ' Horizontal-only plate [RUL-20261207-03] in the 1 existing Bedroom opening [RUL-20261207-41]. '
                   + ev('obs', 'OBS') + ' Baseboard opening (~5 in. AFF right of centre): seen in photo, verify. '
                   + ev('unk', 'STATION OPEN') + ' Tape horizontal station on site: ____.')
    arows = [
        ('<strong>B1</strong>', 'Wall A (north headboard wall), west bedside — for bedside lamp &amp; phone charger (14-1/16 in. from niche line on R2 model; station OPEN).',
         rec_bed_new, plate_bed_a, BAY_CELL(), way_in_cell(), trim_over(A, A['devices'][0]['x']), PATCH_NONE),
        ('<strong>B2</strong>', 'Wall A (north headboard wall), east bedside — for bedside lamp &amp; phone charger (108-1/16 in. from niche line on R2 model; station OPEN).',
         rec_bed_new, plate_bed_a, BAY_CELL(), way_in_cell(), trim_over(A, A['devices'][1]['x']), PATCH_NONE),
        ('<strong>B3</strong>', 'Wall C (south wall opposite bed), right of centre — for dresser, mirror, TV &amp; vacuum [RUL-20261207-35, -41]. B3 now names the opposite-wall outlet (older papers used B3 for the dropped centre-line outlet); bay/closet B4, B5 also dropped.',
         rec_bed_ex, plate_bed_c, BAY_CELL(), way_in_cell(), trim_over(Cw, Cw['devices'][0]['x']), 'Unused existing holes: patch over.'),
    ]
    atable = access_table(arows)
    tk = bd['recorded_takeoff']
    soft(abs((net_in(A) + net_in(Cw)) / 12 - tk['frames_net_lf']) < 0.01,
         f"Bedroom: the frames now add up to {(net_in(A) + net_in(Cw)) / 12:.2f} ft of moulding, and \"recorded_takeoff\" in bedroom.json "
         f"says {tk['frames_net_lf']} ft. That record is the earlier packet's count. If the change is meant, leave the record and list the "
         "change in SAVE-POINT.md.")

    body = f'''
<header class="title-banner">
  <div class="doc-meta">1231 11TH AVENUE · UNIT 4 · BEDROOM TRIM PLAN · REV R3 DRAFT · {ISSUE}</div>
  <h1>Bedroom — picture frames with a 2 in. chair rail (Option B)</h1>
  <p class="lead-overview">Walls A and C take new picture-frame moulding and one 2 in. chair rail. The bay wall and the entry wall take none. The original baseboard and high trim stay, and the new work follows them as they sit.</p>
</header>
{nav('bedroom')}
<div class="status">{STATUS}</div>

<div class="callout lock">
  <div class="callout-title">Locked by owner — this plan draws these and does not reopen them</div>
  <ul>
    <li>{ev('lock')} <strong>Option B with a 2 in. middle chair rail</strong>, 35–37 in. above the floor, on Walls A and C. <span class="small">Dec 2.</span></li>
    <li>{ev('lock')} <strong>Buy ready-made paint-grade stock. No in-house milling.</strong> <span class="small">Dec 2.</span></li>
    <li>{ev('lock')} <strong>Tape-fit the four pieces of each frame on the wall.</strong> No bench jig, no preassembled frames. <span class="small">Nov 10.</span></li>
    <li>{ev('lock')} <strong>Follow the retained baseboard and high trim as they sit.</strong> A level or laser checks; it does not set the lines. If base and high trim are not parallel, stop and ask owner.</li>
    <li>{ev('lock', 'OWNER DEC 4')} <strong>Outlets:</strong> reuse an existing suitable opening as it sits, especially an existing baseboard hole; a new or relocated opening is {TISA_OUTLET} Chosen per outlet. B1, B2 and B3 are new outlets. Wall C also has an existing receptacle in the baseboard (14 Oct photos; station not measured), so the reuse rule applies there.</li>
  </ul>
</div>

<section id="key-plan">
  <h2>1. Key plan — which walls, and where the tape starts</h2>
  <div class="detail-grid wide-narrow">
    {fig(key, '<strong>BED-0.</strong> North is up. Wall A is the north (headboard) wall; its layout starts at the closet-niche opening line, not inside the niche. Wall C is the south wall shared with the Living room; its layout starts at the bay corner. Outline from the Magicplan model.', 'fig-bed-key')}
    <div class="stack">
      {fig(legend('bed-legend', outlets=('plate', 'exist', 'patch')), 'Line styles, outlet symbols and evidence tags used on every sheet.', 'fig-bed-legend')}
      <div class="callout plain">
        <div class="callout-title">How to stand</div>
        Stand at the bay windows facing the door. Wall A is on your right, Wall C on your left. Each wall is drawn as you see it standing in the room facing it.
      </div>
    </div>
  </div>
</section>

<section id="wall-a">
  <h2>2. Wall A — north, headboard wall</h2>
  {fig(elevA, '<strong>BED-A.</strong> Six frames and the rail on 122-1/8 in. Station 0 is the niche opening line (west). Chain: 4-9/16 · 19 · 4 · 67 · 4 · 19 · 4-9/16. The centre upper frame H-B starts at 55 in. so it sits above the headboard; the 18 in. field between the rail and H-B is intended. Outlets B1 and B2 are horizontal and centred in the 4 in. gap above the baseboard, under the side lower frames (section 6).', 'fig-bed-a')}
  <ul>
    <li>{ev('rec')} Frame sizes, the 4 in. gaps and the heights are the R2 set-out, unchanged. Both walls carry exactly 113 in. of frames; outer frame edges sit 56-1/2 in. either side of each centreline.</li>
    <li>{ev('rec')} If your tape differs from 122-1/8 in., keep every frame size and every 4 in. gap and split the difference between the two end margins.</li>
    <li>{ev('unk')} Headboard height is not recorded. {ev('prop')} A headboard top at 51 in. or lower keeps a 4 in. reveal under H-B.</li>
    <li>{ev('rec')} Rail ends: a neat return at the niche line; the rail does not enter the niche. {ev('prop')} Detail BR-1 draws it as a mitred self-return.</li>
  </ul>
</section>

<section id="wall-c">
  <h2>3. Wall C — south, shared with the Living room</h2>
  {fig(elevC, '<strong>BED-C.</strong> Six frames and the rail on 120-5/8 in. Station 0 is the bay corner (east), so east is on your left. Chain: 3-13/16 · 31 · 4 · 43 · 4 · 31 · 3-13/16. Upper and lower frames share the same vertical edges. Outlet B3 is on the centreline, horizontal in the gap above the baseboard (the R2 packet called it C3).', 'fig-bed-c')}
  <ul>
    <li>{ev('rec')} This wall backs the Living room. Locate wires and pipes before any fastening.</li>
    <li>{ev('rec')} The rail runs the full 120-5/8 in. and stops at both inside corners. Walls B and D take no rail. {ev('prop')} Detail BR-2: square cut, scribed to the adjoining wall.</li>
  </ul>
</section>

<section id="walls-b-d">
  <h2>4. Walls B and D — no new trim</h2>
  <ul>
    <li>{ev('rec')} <strong>Wall B, east bay:</strong> no frames, no rail. Keep the windows, casings, baseboard and high trim. Paint only.</li>
    <li>{ev('rec')} <strong>Wall D, west:</strong> entry door and the closet niche. The niche stays plain: no frames, no rail, one basic rod. Baseboard continues around the niche.</li>
    <li>{ev('hold')} <strong>Closet ceiling stays open.</strong> It is the temporary attic access. Do not close it until the low-voltage cable is in, the permanent hatch outside Door 4 exists, and furnace passage is cleared with NEXT. This is closet work, outside this trim plan.</li>
  </ul>
</section>

<section id="details">
  <h2>5. Details — heights, rail ends, corners, outlets</h2>
  <div class="detail-grid two">
    {fig(stack, '<strong>BED-D1.</strong> Typical bay, true scale. Right: heights above the floor and each piece. Left: the same marks measured up from the confirmed 9-1/2 in. baseboard top to the confirmed 104 in. upper-rail underside (94-1/2 in. clear wall space [RUL-20261207-21]). Closure 9-1/2 + 4 + 17-1/2 + 4 + 2 + 4 + 59 + 4 = 104.', 'fig-bed-stack')}
    <div class="stack">
      {fig(proj, '<strong>BED-D2.</strong> What to hold together at the trim counter. Retained projections are not recorded anywhere, so they are drawn as unknown.', 'fig-bed-proj')}
      <div class="callout plain">
        <div class="callout-title">Two rules the record does not give yet (for owner / Interior Design)</div>
        <ul>
          <li>{ev('lock', 'LOCKED')} Field datums confirmed [RUL-20261207-21]: baseboard height 9-1/2 in., floor to upper-rail underside 104 in., clear wall space 94-1/2 in. {ev('prop', 'OPEN')} Under T6, keep all 4 in. reveals and the 17-1/2 in. lowers, so the upper frames run 41–100 in. (59 in. tall).</li>
          <li>{ev('unk')} If the bought rail face is not exactly 2 in. {ev('prop')} Hold the rail centre at 26-1/2 in. above the base and keep both frame rows where they are.</li>
        </ul>
      </div>
    </div>
  </div>
  {fig(rail, '<strong>BED-D3.</strong> Rail ends in plan. Left: Wall A at the niche opening line. Right: the three inside-corner ends.', 'fig-bed-railends')}
  {fig(scarf, '<strong>BED-D4.</strong> Both rail runs are longer than 8 ft stock. A single 12 ft length per wall avoids a joint.', 'fig-bed-scarf')}
  {fig(corner, '<strong>BED-D5.</strong> Left: the typical frame corner. Schedule sizes are outside long point to outside long point; the moulding sits inside the pencil line and tape goes outside it. Right: the tape-fit order for one frame.', 'fig-bed-corner')}
  <ul>
    <li>{ev('lock', 'LOCKED')} Lath and plaster walls: “remember that it's lathe and plaster” [RUL-20261204-10]. {ev('rec')} Each piece is fixed with adhesive and brads to suit that wall (Nov 10).</li>
    <li>{ev('prop')} Let the adhesive carry the piece; aim brads at lath or studs and test one first. Keep brads out of the frame’s bottom piece beside and above each outlet box.</li>
  </ul>
</section>

<section id="outlets">
  <h2>6. Outlets — plate position, rough-in access and patches</h2>
  <p>Three outlets sit on the trimmed walls: B1 and B2 on Wall A, B3 on Wall C. B4 and B5 are on walls that get no new trim. The outlet direction is owner’s: a new opening goes in the gap; an existing suitable opening may be reused where it is. How each outlet is reached through the wall is marked outlet by outlet, on the elevations and in the table below, and stays open until it is known. No opening or patch is marked on either wall yet.</p>
  {fig(outlet, '<strong>BED-D6.</strong> The plate is centred in the finished gap between the baseboard top, as it sits, and the bottom edge of the lower frame. This is the gap above the baseboard, not the gaps beside the rail. Moulding is never notched around a plate.', 'fig-bed-outlet')}
  {fig(access, '<strong>BED-D7.</strong> What the trim plan needs to know about each outlet’s rough-in. The outlet and its bay are located first; both ways in are agreed methods and neither is the default. The faint outlines show which trim sits in front of the bay, so an opening or patch can be placed with the trim in mind.', 'fig-bed-access')}
  {atable}
  <p class="small">{ev('rec')} The same entries belong in the electrical plan. This sheet records them; it does not choose them.</p>
</section>

<section id="schedule">
  <h2>7. Frame schedule — outside sizes</h2>
  <p>All sizes are to the outside edge of the moulding. Heights are above the finished floor on the recorded guides. “From CL” is measured from that wall’s centreline.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">From CL</th><th class="num">Bottom → top</th><th class="num">Outside W × H</th></tr></thead>
    <tbody>{frame_rows(A, cl=True)}{frame_rows(Cw, cl=True)}
    <tr><td>A</td><td><strong>Rail</strong></td><td class="num">0" → 122-1/8"</td><td class="num">full run</td><td class="num">35" → 37"</td><td class="num">2" face</td></tr>
    <tr><td>C</td><td><strong>Rail</strong></td><td class="num">0" → 120-5/8"</td><td class="num">full run</td><td class="num">35" → 37"</td><td class="num">2" face</td></tr>
    </tbody></table></div>
  <p class="small">{ev('rec')} Recorded takeoff: {tk['frames']} frames, {tk['pieces']} mitred pieces, {tk['frames_net_lf']} LF of frame moulding and {tk['rail_net_lf']} LF of rail. The arithmetic re-adds (1,718 in. and 242-3/4 in.). It is not field-verified and is not an order. Sight opening = outside size minus twice the face width of the stick actually bought.</p>
</section>

<section id="changed">
  <h2>8. Changed, unchanged, unknown</h2>
  <div class="cuu">
    <div><h3>Changed from the R2 packet (Nov 8)</h3><ul>
      <li>Outlets follow owner’s Dec 4 direction: new openings horizontal and centred in the gap, set from the baseboard top as it sits; an existing suitable opening may be reused instead. Each outlet has a row for its faceplate position, rough-in access and any patch.</li>
      <li>Status: Option B with the 2 in. rail is now locked. R2 was a planning document.</li>
      <li>Method: tape-fit on the wall replaces the jig, preassembly and whole-frame mounting (R2 pages 9 and 14).</li>
      <li>Stock: ready-made only. No single profile is shown as chosen; it is matched at the counter.</li>
      <li>Outlet names follow the electrical spec: B1, B2 on Wall A; B3 on Wall C.</li>
      <li>Colours: the dark-wall drawings are gone. Colours and sheens are open.</li>
      <li>The priced purchase list is not carried.</li>
      <li>Frames are drawn with the moulding inside the outside line (R2 centred the stroke on it).</li>
    </ul></div>
    <div><h3>Unchanged</h3><ul>
      <li>Every frame size, gap, end margin and height from R2.</li>
      <li>Wall names A north, B east, C south, D west.</li>
      <li>Wall A starts at the niche opening line; nothing in the niche or on the bay wall.</li>
      <li>Outlet stations: ±47 in. from the Wall A centreline, and on the Wall C centreline. Their height is set from the wall: the packet’s 11-1/2 in. holds only if the base top is at 9-1/2 in. and the frames start at 13-1/2 in.</li>
      <li>Retained baseboard and high trim; no ceiling crown.</li>
    </ul></div>
    <div><h3>Unknown — verify before layout</h3><ul>
      <li>Taped lengths of Walls A and C (122-1/8 and 120-5/8 are model values).</li>
      <li>Whether base and high trim are parallel, and their real heights on each wall.</li>
      <li>Frame and rail profile, face width and projection (counter match).</li>
      <li>Retained casing, base-cap and high-trim projections.</li>
      <li>Headboard height; plate sizes; stud positions.</li>
      <li>Per outlet: faceplate position on the wall, the same bay above, the access method, and any opening or patch.</li>
      <li>Floor build-up t (no subfloor heights are issued).</li>
    </ul></div>
  </div>
</section>

<section id="sources">
  <h2>9. Sources this plan was drawn from</h2>
  {source_list(bd['sources'], '<li>owner, Dec 4 (relayed by oversight; recorded in <code>electrical/SPEC.md</code>, Owner Direction) — outlet plate rule; lath-and-plaster walls; the two planned access methods.</li><li>Design and millwork content: two specialist notes, on composition and on millwork details, kept with the project record. Source hashes are kept there too.</li>')}
</section>
<div class="foot">Unit 4 · Bedroom trim plan · R3 draft · {ISSUE} · English. Written dimensions govern; do not scale from a screen or print. Not a cut, order or install release.</div>
'''
    html = page('Unit 4 — Bedroom trim plan (R3 draft, EN)',
                f'1231 11th Ave Unit 4 · Bedroom trim plan · R3 draft ({ISSUE}) · not a cut/order release', body)
    dst = OUT / 'bedroom' / 'Unit4-Bedroom-Trim-Plan_R3_EN.html'
    write_page(dst, html)
    return dst


# ---------------------------------------------------------------------------
# Living / Dining
# ---------------------------------------------------------------------------
def ld_screening(ld, W):
    """What each wall is drawn on in this draft, beside R1's widths and the traced model. Returns (table rows html, info)."""
    cas = ld['implied_casing_in']
    mant = ld['illustrative_mantel_in']
    lw, de = MO['living_pocket_on_LW'], MO['dining_pocket_on_DE']
    fp = MO['living_fireplace_symbol']
    ln_run, ls_run, dn_run, ds_run, dw_run = FACE['LN'], FACE['LS'], FACE['DN'], FACE['DS'], FACE['DW']
    lw_s, lw_n = lw['south_pier_in'] - cas, lw['north_pier_in'] - cas
    de_n, de_s = de['north_pier_in'] - cas, de['south_pier_in'] - cas
    dn_c = dn_run - cas
    m_cl = fp['centre_from_east_return_in']
    f_e = m_cl - mant / 2
    f_w = ls_run - (m_cl + mant / 2)
    bay_w = (f_w - 12) / 2
    # Flank sizes quoted in the text are read off the stations printed on the drawing (each to the nearest 1/16),
    # so the text and the drawing add up the same way: 179-3/4 less 101 is 78-3/4, not the unrounded 78.70.
    r16 = lambda v: round(v * 16) / 16
    ap = lambda v: '≈' + inch(r16(v), False)
    f_e_st = r16(m_cl - mant / 2)
    f_w_st = r16(ls_run) - r16(m_cl + mant / 2)
    assert abs(f_w_st - f_w) < 0.07 and abs(f_e_st - f_e) < 0.04 and abs((f_w_st - 12) / 2 - r16(bay_w)) < 1e-9
    leaf = de['opening_in'] / 2
    # the three modeled walls in the data must agree with the model they say they follow
    fw = lambda wall, fid: next((f['x1'] - f['x0'] for f in wall['frames'] if f['id'] == fid), -1)
    off_model = ('{}: its length or frame widths no longer follow the scan-model numbers in unit-plan.json. If a tape number replaced '
                 'them, put the tape text in that wall\'s "taped" and rewrite its "source_line"; this note then goes away.')
    if not W['LS'].get('taped'):
        soft(abs(W['LS']['length'] - ls_run) < 0.02 and abs(fw(W['LS'], 'LS-U1') - (f_e - 8)) < 0.02
             and abs(fw(W['LS'], 'LS-U3') - bay_w) < 0.02 and abs(fw(W['LS'], 'LS-U4') - bay_w) < 0.02
             and abs(fw(W['LS'], 'LS-U2') - (mant - 8)) < 0.02, off_model.format('Living south (LS)'))
    if not W['DN'].get('taped'):
        soft(abs(W['DN']['length'] - dn_c) < 0.02 and abs(fw(W['DN'], 'DN-U1') - (dn_c - 12) / 2) < 0.02, off_model.format('Dining north (DN)'))
    if not W['DE'].get('taped'):
        soft(abs(W['DE']['length'] - (de['north_pier_in'] + de['opening_in'] + de['south_pier_in'])) < 0.02
             and abs(fw(W['DE'], 'DE-U1') - (de_n - 8)) < 0.02 and abs(fw(W['DE'], 'DE-U2') - (de_s - 8)) < 0.02,
             off_model.format('Dining east (DE)'))
    rows = [
        ('LN', '1 : 2 : 1 → u = (C − 16) ÷ 4; sides u, centre 2u', 'C = 124" (field note, Nov 2)', 'same',
         f'{inch(ln_run)} opening jamb → bay corner', f'Agrees if the casing is {inch(ln_run - 124)} wide.', 'ok'),
        ('LW', 'each pier: W = P − 8', 'P = 32.2" both piers, as R1 drew it', 'same (illustrative)',
         f'piers {inch(lw["south_pier_in"])} south, {inch(lw["north_pier_in"])} north; opening {inch(lw["opening_in"])}',
         f'With a {inch(cas)} casing the model gives frames {inch(lw_s - 8)} and {inch(lw_n - 8)}, against ≈24-3/16". Small, so R1’s drawing is kept.',
         'minor'),
        ('LS', 'flanks: W = F − 8; overmantel = mantel − 8',
         f'{inch(ls_run)} long; mantel centre {inch(m_cl)} from the east corner; flanks {ap(f_e_st)} east and {ap(f_w_st)} west with a {inch(mant)} mantel assumed',
         '150", mantel centred, flanks 45" each (illustrative)',
         f'{inch(ls_run)} bay corner → south-west corner; fireplace symbol centre {inch(m_cl)} from the east end',
         'Layout changed: the flanks are unequal. The west flank is drawn as two equal bays (proposed).', 'modeled'),
        ('DN', 'two bays: B = (C − 12) ÷ 2', f'C {inch(dn_c)} with a {inch(cas)} casing assumed; bays {inch((dn_c - 12) / 2)}',
         'C = 120"; bays 54" (illustrative)', f'{inch(dn_run)} door jamb → north-east corner', 'Sizes changed: narrower bays.', 'modeled'),
        ('DS', 'beside the built-in buffet, centred (owner-stated): recommended layout, not yet accepted', 'scan model ≈146-5/8"; no frame sized, because the buffet’s width and height are not on record',
         'two full bays behind a movable buffet (superseded by owner’s Dec 4 decision)', f'{inch(ds_run)} corner to corner',
         'Hold: sizes are entered when the numbers arrive.', 'hold'),
        ('DE', 'each pier: W = P − 8',
         f'piers {inch(de_n)} north and {inch(de_s)} south, clear of a {inch(cas)} casing assumed; frames {inch(de_n - 8)} and {inch(de_s - 8)}',
         'P = 32.2" both piers; frames ≈24-3/16" (illustrative)',
         f'piers {inch(de["north_pier_in"])} north, {inch(de["south_pier_in"])} south; opening {inch(de["opening_in"])}',
         'Layout changed: the two pairs are not the same width.', 'modeled'),
        ('DW', 'two bays: B = (C − 12) ÷ 2', 'C = 91-1/2" (model less casing)', 'same', f'{inch(dw_run)} window jamb → north-west corner',
         'Agrees by construction.', 'ok'),
    ]
    mark = {'ok': ev('model', 'AGREES'), 'minor': ev('inf', 'R1 KEPT'), 'modeled': ev('model', 'MODELED'), 'hold': ev('hold', 'HOLD')}
    # data-label lets a phone show each wall as a stacked card instead of a six-column table
    html = ''.join(f'<tr><td data-label="Wall"><strong>{a}</strong></td><td data-label="Width rule">{b}</td>'
                   f'<td data-label="This draft">{mark[k]} {c}</td><td data-label="R1, issued Dec 2 (history)">{r}</td>'
                   f'<td data-label="Traced model">{m}</td><td data-label="Note">{e}</td></tr>'
                   for a, b, c, r, m, e, k in rows)
    info = dict(f_e=f_e, f_w=f_w, f_w_one=ap(f_w_st - 8), dn_bay32='42-17/32', bay_w=bay_w, m_cl=m_cl, dn_c=dn_c, dn_bay=(dn_c - 12) / 2, de_n_fr=de_n - 8, de_s_fr=de_s - 8,
                leaf=leaf, cas=cas, mant=mant)
    return html, info


def living_dining_page():
    ld = load('living-dining.json')
    dat = ld['datums']
    W = {w['id']: w for w in ld['walls']}
    tk = ld['recorded_takeoff']
    R1 = {w['id']: w for w in ld['r1_as_issued_walls']}
    # R1's recorded takeoff must still re-add from R1's own frames (history)
    liv_r1 = (net_in(W['LN']) + net_in(W['LW']) + net_in(R1['LS'])) / 12
    din_r1 = (net_in(R1['DN']) + net_in(R1['DS']) + net_in(R1['DE']) + net_in(W['DW'])) / 12
    soft(abs(liv_r1 - tk['living_net_lf']) < 0.01 and abs(din_r1 - tk['dining_net_lf']) < 0.01,
         'Living and Dining: the frames on LN, LW or DW changed, so they no longer add up to the earlier R1 takeoff kept in '
         '"recorded_takeoff" (living-dining.json). That number is history and is not printed on the sheets.')
    # provisional totals on this draft's widths
    liv = sum(net_in(W[k]) for k in ('LN', 'LW', 'LS')) / 12
    din = sum(net_in(W[k]) for k in ('DN', 'DS', 'DE', 'DW')) / 12
    n_liv = sum(len(W[k]['frames']) for k in ('LN', 'LW', 'LS'))
    n_din = sum(len(W[k]['frames']) for k in ('DN', 'DS', 'DE', 'DW'))
    # Dining south: the built-in buffet is centred on the wall (owner-stated) but no size of it is on record. No frame is sized
    # there, so the wall adds nothing to the count or the length. The frames on the drawing are placeholders with blank sizes
    # (diagram_frames), and the buffet outline is a placeholder too.
    hold_ds = W['DS']['ds_hold']
    ds_notes = ''.join(f'<li>{evfmt(n)}</li>' for n in W['DS']['sheet_notes'])
    ds_rule = ''.join(f'<li>{it}</li>' for it in W['DS']['rule_steps'])
    screen_rows, info = ld_screening(ld, W)
    lw, de = MO['living_pocket_on_LW'], MO['dining_pocket_on_DE']
    lw_tot, de_tot = FACE['LW'], FACE['DE']
    fp = MO['living_fireplace_symbol']
    win = MO['dining_west_window']
    sub_y = win['north_jamb_y'] - (ld['implied_casing_in'] + 23.875) / M2IN

    # Taped Living South fireplace mantel: 65" shelf centred at 85" on the 170" taped South wall [RUL-20261207-26, -29]
    ls_x_east, ls_x_west = UNIT['faces']['LS']['from'][0], UNIT['faces']['LS']['to'][0]
    fp_x0 = ls_x_east + (ls_x_west - ls_x_east) * (117.5 / 170.0)
    fp_x1 = ls_x_east + (ls_x_west - ls_x_east) * (52.5 / 170.0)
    fp_xm = (ls_x_east + ls_x_west) / 2.0

    def ld_extras(g, PX, PY, k):
        # Dining Subpanel marker at its recorded position (23-7/8" from the window casing edge)
        g.rect(PX(-1.99), PY(sub_y - 0.194), 0.085 * k, 0.388 * k, fill=C['crimsonsoft'], stroke=C['crimson'], sw=1.4)
        # Centred fireplace mantel symbol at 85" CL on the 170" taped South wall [RUL-20261207-26, -29]
        g.rect(PX(fp_x0), PY(4.92), (fp_x1 - fp_x0) * k, 0.22 * k, fill='#ebe7dd', stroke=C['fg'], sw=1.1)
        g.line(PX(fp_xm), PY(4.84), PX(fp_xm), PY(5.22), stroke=C['crimson'], sw=1.1, dash='4 2')

    key = plan(
        UNIT, 'ld-key', (-2.55, 0.72, 7.75, 5.72), 84,
        {
            'LN': dict(color=C['primary'], label='LN', label_at=(4.85, 1.76), dash='9 4'),
            'LW': dict(color=C['primary'], label='LW', label_at=(2.24, 3.3), dash='9 4',
                       segments=[(0, lw['south_pier_in'] / lw_tot), ((lw['south_pier_in'] + lw['opening_in']) / lw_tot, 1)]),
            'LS': dict(color=C['primary'], label='LS', label_at=(2.75, 4.84)),
            'DN': dict(color=C['primary'], label='DN', label_at=(0.52, 1.42), dash='9 4'),
            'DE': dict(color=C['primary'], label='DE', label_at=(1.52, 3.3), dash='9 4',
                       segments=[(0, de['north_pier_in'] / de_tot), ((de['north_pier_in'] + de['opening_in']) / de_tot, 1)]),
            'DS': dict(color=C['primary'], label='DS', label_at=(-0.05, 4.84)),
            'DW': dict(color=C['primary'], label='DW', label_at=(-1.62, 1.92), dash='9 4'),
        },
        'Living and Dining key plan', room_fill={'living': '#e8f1f5', 'dining': '#eef3ea'},
        labels=[
            dict(at=(4.5, 3.1), text='LIVING', size=14, weight=700),
            dict(at=(4.5, 3.34), text=f'three framed walls · {n_liv} frames', size=10.5, fill=C['muted']),
            dict(at=(-0.05, 2.9), text='DINING', size=14, weight=700),
            dict(at=(-0.05, 3.14), text=f'four framed walls · {n_din} frames sized', size=10.5, fill=C['muted']),
            dict(at=(-0.05, 4.58), text='DS: built-in buffet, centred · HOLD', size=10.5, fill=C['crimson'], italic=True),
            dict(at=(6.98, 3.28), text='EAST BAY', size=11, weight=700, fill=C['muted'], rot=90),
            dict(at=(6.8, 3.28), text='paint only', size=10.5, fill=C['muted'], rot=90),
            dict(at=(-1.82, sub_y + 0.04), text='Dining Subpanel', size=10.5, weight=700, fill=C['crimson'], anchor='start'),
            dict(at=(fp_xm, 5.5), text='fireplace (65" taped, CL 85" centred)', size=10.5, fill=C['fg'], italic=True),
            dict(at=(0.8, 0.9), text='Hall', size=11, fill=C['muted'], italic=True),
            dict(at=(5.0, 1.2), text='Bedroom (beyond LN)', size=11, fill=C['muted'], italic=True),
            dict(at=(-2.3, 2.3), text='Kitchen', size=11, fill=C['muted'], italic=True, rot=-90),
        ],
        extras=[ld_extras],
        notes=['○ = station 0 for that wall. Solid blue = field-taped South walls (LS 170", DS buffet);',
               'dashed blue = untaped walls (LN, LW, DN, DE, DW). Gap in LW / DE = pocket opening between rooms.'],
    )

    def lr_extras(g, PX, PY, k):
        # Centred 65" fireplace mantel symbol at 85" CL on the 170" taped South wall [RUL-20261207-26, -29]
        g.rect(PX(fp_x0), PY(4.92), (fp_x1 - fp_x0) * k, 0.22 * k, fill='#ebe7dd', stroke=C['fg'], sw=1.15)
        g.line(PX(fp_xm), PY(4.82), PX(fp_xm), PY(5.22), stroke=C['crimson'], sw=1.15, dash='4 2')

    def dr_extras(g, PX, PY, k):
        g.rect(PX(-1.99), PY(sub_y - 0.194), 0.085 * k, 0.388 * k, fill=C['crimsonsoft'], stroke=C['crimson'], sw=1.4)

    lr_key = plan(
        UNIT, 'lr-key', (1.25, 0.72, 7.75, 5.72), 92,
        {
            'LN': dict(color=C['primary'], label='LN (dashed: untaped)', label_at=(4.85, 1.76), dash='9 4'),
            'LW': dict(color=C['primary'], label='LW', label_at=(2.24, 3.3), dash='9 4',
                       segments=[(0, lw['south_pier_in'] / lw_tot), ((lw['south_pier_in'] + lw['opening_in']) / lw_tot, 1)]),
            'LS': dict(color=C['primary'], label='LS (170" taped)', label_at=(2.75, 4.84)),
        },
        'Living Room key plan', room_fill={'living': '#e8f1f5'},
        labels=[
            dict(at=(4.5, 3.1), text='LIVING ROOM', size=14, weight=700),
            dict(at=(4.5, 3.36), text=f'three framed walls · {n_liv} frames', size=10.5, fill=C['muted']),
            dict(at=(6.98, 3.28), text='EAST BAY', size=11, weight=700, fill=C['muted'], rot=90),
            dict(at=(6.8, 3.28), text='paint only', size=10.5, fill=C['muted'], rot=90),
            dict(at=(fp_xm, 5.5), text='fireplace mantel · 65" taped, centred at CL 85"', size=10.5, fill=C['fg'], italic=True),
            dict(at=(1.62, 2.9), text='Dining (beyond LW)', size=10.5, fill=C['muted'], italic=True, rot=-90),
            dict(at=(5.0, 1.2), text='Bedroom (beyond LN)', size=11, fill=C['muted'], italic=True),
        ],
        extras=[lr_extras],
        notes=['○ = station 0. Solid blue = taped wall LS (170" governs [RUL-29]).',
               'Dashed blue = untaped walls LN (124" note) & LW (140" schematic); East bay = paint only.',
               'Living rail: 104" spec, pending re-tape (103-1/2" on fireplace photo).'],
    )
    fig(lr_key, 'Living Room key plan', 'fig-lr-key')

    dr_key = plan(
        UNIT, 'dr-key', (-2.55, 0.72, 3.25, 5.72), 92,
        {
            'DN': dict(color=C['primary'], label='DN', label_at=(0.52, 1.42)),
            'DE': dict(color=C['primary'], label='DE', label_at=(1.52, 3.3),
                       segments=[(0, de['north_pier_in'] / de_tot), ((de['north_pier_in'] + de['opening_in']) / de_tot, 1)]),
            'DS': dict(color=C['primary'], label='DS', label_at=(-0.05, 4.84)),
            'DW': dict(color=C['primary'], label='DW', label_at=(-1.62, 1.92)),
        },
        'Dining Room key plan', room_fill={'dining': '#e8f1f5'},
        labels=[
            dict(at=(-0.05, 2.86), text='DINING ROOM', size=14, weight=700),
            dict(at=(-0.05, 3.12), text=f'four framed walls · {n_din} frames', size=10.5, fill=C['muted']),
            dict(at=(-0.05, 4.56), text='DS: taped 3-bay buffet (76-1/4" × 54-1/2")', size=10.5, fill=C['primary'], italic=True),
            dict(at=(-1.82, sub_y + 0.04), text='Dining Subpanel', size=10.5, weight=700, fill=C['crimson'], anchor='start'),
            dict(at=(2.48, 3.1), text='Living (beyond DE)', size=10.5, fill=C['muted'], italic=True, rot=90),
            dict(at=(0.8, 0.9), text='Hall', size=11, fill=C['muted'], italic=True),
            dict(at=(-2.3, 2.3), text='Kitchen', size=11, fill=C['muted'], italic=True, rot=-90),
        ],
        extras=[dr_extras],
        notes=['○ = station 0. Wall DS uses 146" mantel-gap assumption (re-tape gap edges [RUL-20261207-25]);',
               'walls DN, DE and DW are from the scan model. Zero outlets on the Dining Subpanel wall (DW).'],
    )
    fig(dr_key, 'Dining Room key plan', 'fig-dr-key')

    stack = D.stack_strip(
        'ld-stack', 'Dining height stack, typical bay',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='RETAINED base 9-1/2"'),
               dict(y0=13.5, y1=37, kind='frame', status='recorded', label='lower frame 23-1/2"'),
               dict(y0=41, y1=100, kind='frame', status='recorded', label='upper frame 59"'),
               dict(y0=104, y1=106, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 37, 41, 100, 104],
        from_base=[(13.5, '+4"'), (37, '+27-1/2"'), (41, '+31-1/2"'), (100, '+90-1/2"'), (104, '+94-1/2" confirmed')],
        notes=['37–41: one open 4" reveal where a rail would have been. No rail.'])
    lr_stack = D.stack_strip(
        'lr-stack', 'Living height stack, typical bay (104 in. spec pending re-tape)',
        bands=[dict(y0=0, y1=9.5, kind='ret', label='RETAINED base 9-1/2"'),
               dict(y0=13.5, y1=37, kind='frame', status='recorded', label='lower frame 23-1/2"'),
               dict(y0=41, y1=100, kind='frame', status='recorded', label='upper frame ≈59"'),
               dict(y0=104, y1=106, kind='ret', label='')],
        marks_aff=[0, 9.5, 13.5, 37, 41, 100, 104],
        from_base=[(13.5, '+4"'), (37, '+27-1/2"'), (41, '+31-1/2"'), (100, '+90-1/2"'), (104, '+94-1/2" re-tape')],
        notes=['Living rail: 104" spec, pending re-tape (103-1/2" on fireplace photo [RUL-26, -27]).'])
    fig(lr_stack, 'Living height stack', 'fig-lr-stack')
    elev = {k: elevation(W[k], dat, f'ld-{k.lower()}') for k in ('LN', 'LW', 'LS', 'DN', 'DS', 'DE', 'DW')}
    hist = elevation(R1['LS'], dat, 'ld-ls-r1', target_px=560)
    corner = D.frame_corner('ld-corner')
    over = D.overmantel('ld-overmantel')
    subp = D.subpanel_bay('ld-subpanel')
    pier = D.pocket_pier('ld-pier')
    devr = D.device_rule('ld-device', show_r1=False)
    fig(D.device_rule('dr-device', show_r1=False), 'Dining outlet plate rule', 'fig-dr-device')
    proj = D.projection_order('ld-proj', with_rail=False)
    access = D.access_interface('ld-access', [
        dict(y0=0, y1=9.5, kind='ret', label='base'),
        dict(y0=13.5, y1=37, kind='frame', status='recorded', label='lower frame'),
        dict(y0=41, y1=100, kind='frame', status='recorded', label='upper frame'), dict(y0=104, y1=106, kind='ret')])
    rec_new = ev('rec') + ' ' + REC10 + '. Horizontal-only plate [RUL-20261207-03].'
    plate_new = (ev('unk', 'NOT ESTABLISHED') + ' on the wall. ' + ev('lock', 'LOCKED')
                 + ' Horizontal-only orientation [RUL-20261204-10, -12, RUL-20261207-03]: either reuse an existing suitable opening at this spot '
                 '(none is recorded), or cut a new opening with a horizontal 4-1/2 by 2-3/4 in. plate centred in the finished gap above the baseboard. '
                 + ev('unk', 'NOT CHOSEN') + ' Drawn horizontal in the gap.')
    assert plate_new.endswith(' Drawn horizontal in the gap.')
    plate_d3 = plate_new[:-len(' Drawn horizontal in the gap.')] + ' Shown as a dashed horizontal plate until its end of the wall is resolved.'
    arows = [
        ('<strong>L-N1</strong>', 'Living north (LN): 1 north outlet only, for sofa, console &amp; vacuum [RUL-20261207-33]. Station OPEN: reconcile 106-1/2 in. from Hall casing (2 Nov design) vs. 127 in. from Living NW corner (electrical data) vs. existing hole.',
         ev('lock', 'LOCKED') + ' existing opening or new opening, on room circuit #10 (daisy-chained from attic spine).', plate_new, BAY_CELL(), way_in_cell(), trim_over(W['LN'], 106.5), 'Unused north hole: patch over.'),
        ('<strong>L-S1, L-S2</strong>', 'Living south (LS): 2 outlets flanking fireplace (east &amp; west), for lamps, media &amp; seating [RUL-20261207-33].',
         ev('lock', 'LOCKED') + ' existing opening, on room circuit #10 (daisy-chained from attic spine).', plate_new, BAY_CELL(), way_in_cell(), 'LS-L1 / LS-L3', 'Unused holes: patch over.'),
        ('<strong>O-1</strong>', 'Dining north (DN): 1 north outlet only across ≈97 in. (≈8 ft 1 in.) clear run, for sideboard, serving &amp; vacuum [RUL-20261207-34]. Station OPEN: reconcile 71-3/4 in. DN-L2 centre vs. ≈68-7/16 in. from casing edge.',
         ev('lock', 'LOCKED') + ' existing opening or new opening, on room circuit #17 (daisy-chained from attic spine).', plate_new, BAY_CELL(), way_in_cell(), trim_over(W['DN'], 71.75), 'Unused north hole: patch over.'),
        ('<strong>O-2, O-3</strong>', 'Dining south (DS): 2 outlets flanking built-in buffet (east &amp; west), for buffet, serving &amp; lamps [RUL-20261207-34].',
         ev('lock', 'LOCKED') + ' existing opening or new opening, on room circuit #17 (daisy-chained from attic spine).', plate_new, BAY_CELL(), way_in_cell(), 'DS-L1 / DS-L3', 'Unused holes: patch over.'),
    ]
    arows.append(('<strong>Pocket piers; wall DW</strong>', 'Walls LW, DE, DW',
                  ev('rec') + ' no boxes in the pocket cavities; no outlet on the Dining Subpanel wall', '—', '—', '—', '—', '—'))
    atable = access_table(arows)
    klass = {'LN': ev('unk', '2 NOV NOTE'), 'LW': ev('unk', 'SCHEMATIC'), 'LS': ev('model', 'SCAN MODEL'),
             'DN': ev('model', 'SCAN MODEL'), 'DS': ev('hold', 'HOLD'), 'DE': ev('model', 'SCAN MODEL'), 'DW': ev('model', 'SCAN MODEL')}
    hold_row = (f"<tr><td>DS</td><td><strong>—</strong></td><td class='num'>no frame sized</td><td class='num'>—</td>"
                f"<td class='num'>—</td><td>{klass['DS']} recommended layout, not yet accepted; sizes are blanks until the buffet’s numbers are entered</td></tr>")
    sched = ''.join(hold_row if k == 'DS' else frame_rows(W[k], klass[k]) for k in ('LN', 'LW', 'LS', 'DN', 'DS', 'DE', 'DW'))
    mrows = ''.join(f'<tr><td data-label="Name"><strong>{m["n"]}</strong></td><td data-label="What it is">{m["name"]}</td>'
                    f'<td data-label="From where to where">{m["span"]}</td><td data-label="Value" class="blank">____</td></tr>'
                    for m in W['DS']['entry_list'])
    short = ''.join(f"<tr><td><strong>{s['name']}</strong></td><td>{s['size']}</td><td>{s['material']}</td><td>{s['check']}</td></tr>"
                    for s in ld['shortlist'])

    body = f'''
<header class="title-banner">
  <div class="doc-meta">1231 11TH AVENUE · UNIT 4 · LIVING &amp; DINING TRIM PLAN · REV R2 DRAFT · {ISSUE}</div>
  <h1>Living and Dining — picture frames, no chair rail (Option A)</h1>
  <p class="lead-overview">Seven walls take new picture-frame moulding in two tiers, with no middle rail. On Dining south the buffet is built in and centred; the frames beside and above it are a recommended layout with blank sizes, on hold. The east bay wall is paint only. The original baseboards, casings and high picture rail all stay, and the new work follows them as they sit.</p>
</header>
{nav('living-dining')}
<div class="status">{STATUS}</div>

<div class="callout lock">
  <div class="callout-title">Locked by owner — this plan draws these and does not reopen them</div>
  <ul>
    <li>{ev('lock')} <strong>Option A: no middle chair rail.</strong> Confirmed 9-1/2 in. baseboard and 104 in. upper-rail underside (94-1/2 in. wall space [RUL-20261207-21]); lower frames 13-1/2–37 in., upper frames 41–100 in. (59 in., 4 in. top reveal under T6).</li>
    <li>{ev('lock', 'OWNER DEC 4')} {hold_ds['locked_line']}</li>
    <li>{ev('lock')} <strong>Buy ready-made stock. No in-house milling.</strong> <span class="small">Dec 2.</span></li>
    <li>{ev('lock')} <strong>Tape-fit four separate pieces per frame on the wall.</strong> No bench jig. <span class="small">Nov 10.</span></li>
    <li>{ev('lock')} <strong>Keep the original baseboard, casings and high rail, and run new lines parallel to them as they sit.</strong></li>
    <li>{ev('lock', 'OWNER DEC 4')} <strong>Outlets:</strong> reuse an existing suitable opening as it sits, especially an existing baseboard hole; a new or relocated opening is {TISA_OUTLET} Chosen per outlet. The 18 in. height on older sheets was for the laundry-closet receptacle only (section 5).</li>
  </ul>
</div>

<div class="callout">
  <div class="callout-title">Before any stick is ordered or cut — three checks (carried from R1)</div>
  <ol>
    <li>Hold cut sample ends against the original casing at the trim counter.</li>
    <li>Tape every cased span, pier and flank on its own. Never mirror Living sizes onto Dining.</li>
    <li>Measure floor build-up t and how the base and high rail really run. New lines follow them, not a laser.</li>
  </ol>
</div>

<div class="callout plain">
  <div class="callout-title">What this revision found</div>
  The design is locked, but most wall <em>widths</em> are not taped. R1 drew four walls (LW, LS, DN, DE) at illustrative widths. The traced floor-plan model differs from three of them (LS, DN, DE) by enough to change frame sizes or the layout, so this draft draws those three on the model, marked MODELED. R1’s widths are kept in section 6 as history. Tape confirms every wall before anything is cut. Dining south changed too: the buffet is built in and centred, so R1’s two bays behind a movable buffet are gone, and that wall is on hold until its numbers are entered (section 3).
</div>

<section id="key-plan">
  <h2>1. Key plan and height stack</h2>
  {fig(key, '<strong>LD-0.</strong> North is up, drawn to scale from the Magicplan model. Seven walls are framed; the east bay is paint only. On Dining south (DS) the frames wait for the built-in buffet’s numbers. This corrects the R1 key plan: Dining’s north wall sits about 13 in. north of Living’s, the two rooms share a south wall line, and the Dining Subpanel marker is at its recorded position.', 'fig-ld-key')}
  <div class="detail-grid two">
    {fig(stack, '<strong>LD-1.</strong> Typical bay, true scale. Closure 9-1/2 + 4 + 23-1/2 + 4 + 59 + 4 = 104 (94-1/2 in. clear wall space [RUL-20261207-21]). Lower frames run 6 in. taller than in the Bedroom because there is no rail.', 'fig-ld-stack')}
    <div class="stack">
      {fig(legend('ld-legend', schematic=True, history=not SHEETS(), study=SHEETS(), open_label=SHEETS(), outlets=('plate', 'exist', 'patch')), 'Line styles, outlet symbols and evidence tags used on every sheet.', 'fig-ld-legend')}
      <div class="callout plain">
        <div class="callout-title">Room character</div>
        Living walls are composed in threes (LN three bays; LS flank, mantel, flank). Dining walls are composed in pairs. The fireplace wall leads Living; the buffet wall leads Dining. {ev('inf')}
      </div>
    </div>
  </div>
</section>

<section id="living">
  <h2>2. Living room — three framed walls</h2>
  {fig(elev['LN'], '<strong>LN.</strong> Three bays, 27 · 54 · 27, on a 124 in. clear span. The 124 comes from a Nov 2 field note; the model gives ' + inch(FACE['LN']) + ' from the opening jamb to the corner, which fits a casing a little under 4 in. wide. L2 is a new outlet, drawn to owner’s Dec 4 rule; L1 is an existing outlet whose position is not measured (see the notes below).', 'fig-ld-ln')}
  <ul>
    <li>{ev('rec')} Rule: u = (C − 16) ÷ 4. Side frames u, centre frame 2u. At C = 124, u = 27.</li>
    <li>{ev('lock', 'OWNER DEC 4')} L2 is a new outlet. It is drawn horizontal, centred in the gap above the baseboard. R1 drew it at 18 in. inside the frame; that height was for the laundry-closet receptacle only.</li>
    <li>{ev('unk', 'STATION NOT RESOLVED')} L2 is drawn centred under frame LN-L3, as the Nov 2 design placed it. The electrical data gives 127 in. east of the room corner instead. Neither is set on the wall.</li>
    <li>{ev('rec')} L1 is an existing outlet, and so are L3, L4, D1 and D4 on the other walls. Their old circuits are to be retired. Each location is to be re-fed (design target, not installed); how the new feed gets there is unresolved. {ev('lock', 'OWNER DEC 4 & 7')} Horizontal-only orientation [RUL-20261207-03]: each existing opening is reused as it sits where it is suitable, or moved to the gap [RUL-20261204-10, -12]; that is chosen outlet by outlet. {ev('unk')} Station and height are not measured, so each is drawn as a dashed horizontal plate with a question mark.</li>
    <li>{ev('obs')} A wall switch sits beside the Hall opening (site photo). {ev('unk')} Its position is not recorded. Plot it before layout and keep it outside the frames.</li>
  </ul>
  {fig(elev['LW'], '<strong>LW.</strong> One frame pair on each pier beside the pocket doors. R1 drew both piers alike at 32.2 in.; that width is illustrative. The traced model gives nearly the same piers, so R1’s drawing is kept here. Each pier is taped on its own and its frame is P − 8. Hatched: pocket cavities, where no screws or boxes are allowed.', 'fig-ld-lw')}
  {fig(elev['LS'], '<strong>LS.</strong> The fireplace wall on the traced model: ' + inch(FACE['LS']) + ' long, with the mantel centre ' + inch(info['m_cl']) + ' from the east corner, so the two flanks are unequal. A 60 in. mantel is assumed. The east flank takes one frame pair, ' + inch(info['f_e'] - 8) + ' wide. The long west flank is drawn as two equal bays, ' + inch(info['bay_w']) + ' each. The overmantel is set from the mantel (detail MT-1), and there is no lower frame under the mantel. L3 and L4 are existing outlets, drawn as dashed horizontal plates; the design drawing and the electrical data disagree about which is which.', 'fig-ld-ls')}
  <ul>
    <li>{ev('model', 'MODELED')} The wall length and the mantel position come from the traced floor-plan model; the mantel centre is read from the model’s fireplace symbol. {ev('unk')} Mantel width, shelf height and both flank widths are not taped. Tape them before cutting.</li>
    <li>{ev('obs', 'PHOTO')} Upright Dec 4 site photo IMG_0786 confirms plain plaster above the ~50 in. mantel shelf to the 104 in. upper picture rail [RUL-20261207-21] (zero wood overmantel clash with frame LS-U2).</li>
    <li>{ev('prop')} West flank: two equal bays, so it reads with the east bay. R1’s rule alone, one frame per flank at F − 8, would give a single frame {info['f_w_one']} wide.</li>
    <li>{ev('rec')} Rules kept from R1: flank frames sit 4 in. off the corner and 4 in. off the mantel; the overmantel is the mantel width less 8 in., starting 8 in. above the shelf.</li>
    <li>{ev('rec')} <strong>East bay wall:</strong> paint only. Keep the three bay-window casings, the baseboard and the high rail. No new frames.</li>
  </ul>
</section>

<section id="dining">
  <h2>3. Dining room — four framed walls</h2>
  {fig(elev['DN'], '<strong>DN.</strong> Two equal bays from the Hall-door casing to the corner, on the traced model. The model gives ' + inch(FACE['DN']) + ' from the door jamb; less an assumed ' + inch(ld['implied_casing_in']) + ' casing, that leaves C ' + inch(info['dn_c']) + ' and bays ' + inch(info['dn_bay']) + ' wide. D2 is a new horizontal outlet, drawn to the Dec 4 & Dec 7 rule; D1 is an existing outlet, drawn as a dashed horizontal plate (station and height not measured).', 'fig-ld-dn')}
  <ul>
    <li>{ev('unk')} The Hall-door casing width is not recorded. Each inch it differs from 4-1/2 changes both bays by half an inch. Tape C before cutting.</li>
    <li>{ev('inf')} The two bays are equal. Each works out to about {info['dn_bay32']} in.; the drawing shows it to the nearest 1/16, so its chain reads 1/16 longer than C.</li>
    <li>{ev('rec')} Rule: B = (C − 12) ÷ 2. Keep the switch by the door outside the frames. {ev('unk')} Its position is not recorded.</li>
    <li>{ev('prop', 'OPEN')} owner Dec 7 check (“too many?” on D1 + D2 across this ~97 in. / 8-ft wall [RUL-20261207-05]) — Recommended: keep 1 horizontal outlet on Dining north (drop second outlet); the ~11-ft unbroken wall line between the Hall door and DE pocket opening satisfies the 6-ft spacing rule with 1 outlet.</li>
  </ul>
  {fig(elev['DS'], '<strong>DS.</strong> The built-in buffet is centred on this wall (owner-stated). Its outline, and the five frames, are placeholders with blank sizes: a recommended layout, not yet accepted. The wall outline is from the scan model.', 'fig-ld-ds')}
  <ul>
    {ds_notes}
  </ul>
  <h3>Numbers to enter when they arrive (from owner only)</h3>
  <div class="table-scroll"><table class="access measure">
    <thead><tr><th>Name</th><th>What it is</th><th>From where to where</th><th>Value</th></tr></thead>
    <tbody>{mrows}</tbody></table></div>
  <div class="callout plain">
    <div class="callout-title">How each number turns into the drawing — recommended, not yet accepted</div>
    <ol>
      {ds_rule}
    </ol>
  </div>
  {fig(elev['DE'], '<strong>DE.</strong> The Dining side of the pocket-door wall, on the traced model. The north pier is about 14 in. longer than the south; the model and a site photo agree on that. So the two frame pairs are different widths: ' + inch(info['de_n_fr']) + ' north and ' + inch(info['de_s_fr']) + ' south, with a ' + inch(ld['implied_casing_in']) + ' casing assumed. Hatched: the pocket cavities.', 'fig-ld-de')}
  <ul>
    <li>{ev('rec')} No screws and no boxes in the pocket cavities. {ev('inf')} Each cavity is drawn one door leaf deep, {inch(info['leaf'])} from its jamb; R1’s text says about 33 in. Confirm at the wall.</li>
    <li>{ev('unk')} Each pier and each casing is taped on its own before cutting. R1 drew this wall as a mirror of the Living side; that is replaced in this draft by the modeled wall (tape before cutting).</li>
  </ul>
  {fig(elev['DW'], '<strong>DW.</strong> Facing west, with the window pair on your left. Two bays are drawn from the window casing edge to the corner; the two that cross the old Kitchen doorway are on hold. The Dining Subpanel sits centred in the left upper frame (detail EL-1). No outlet on this wall.', 'fig-ld-dw')}
</section>

<section id="details">
  <h2>4. Details — corners, mantel, Subpanel, pocket piers</h2>
  {fig(corner, '<strong>LD-D1.</strong> Left: the typical frame corner. Right: the tape-fit order for one frame. Same in every room.', 'fig-ld-corner')}
  {fig(over, '<strong>LD-D2.</strong> The overmantel is sized and centred from the mantel, never from the wall. Tape six things first: shelf width, shelf top height and depth, mantel centre against wall centre, whether the chimney breast projects, the firebox and surround edges at 13-1/2–37, and the high-rail underside above the mantel.', 'fig-ld-overmantel')}
  {fig(subp, '<strong>LD-D3.</strong> The cover should read as a picture hung inside an unbroken frame. The side clearances rest on a placeholder cover width.', 'fig-ld-subpanel')}
  {fig(pier, '<strong>LD-D4.</strong> Why the pocket piers are adhesive-first: a pin that is too long reaches the sliding door.', 'fig-ld-pier')}
  <div class="detail-grid two">
    {fig(proj, '<strong>LD-D5.</strong> What to hold together at the trim counter. Retained projections are not recorded.', 'fig-ld-proj')}
    <div class="callout plain">
      <div class="callout-title">If the profile changes at the counter, these stay the same</div>
      <ul>
        <li>{ev('rec')} Outside sizes and the 4 in. reveals. A wider or narrower face only changes the opening inside the frame.</li>
        <li>{ev('rec')} One frame profile for Living, Dining and the Bedroom.</li>
        <li>{ev('rec')} The profile is matched to the original casing with a sample end held against it.</li>
        <li>{ev('rec')} It must take adhesive plus short pins on the pocket piers.</li>
        <li>{ev('inf')} A frame never stands prouder than the casing it stops beside. Check this first with the deepest candidate.</li>
      </ul>
    </div>
  </div>
</section>

<section id="outlets">
  <h2>5. Outlets — plate position, rough-in access and patches</h2>
  <p>The outlet direction is owner’s. Three new outlets fall on the drawn walls: L2, D2 and D3. Five existing ones (L1, L3, L4, D1, D4) may be reused where they are. How each new outlet is reached through the wall is marked outlet by outlet, on the elevations and in the table below, and stays open until it is known. No opening or patch is marked on any wall yet. The electrical sheets still show the new outlets at 18 in.; that correction is assigned to the whole-unit electrical author.</p>
  {fig(devr, '<strong>LD-D6.</strong> Left: a new or relocated opening, plate centred between the baseboard top as it sits and the bottom edge of the lower frame. Middle: an existing suitable opening reused where it is; its real position is not measured. Right: how R1 drew room outlets. That 18 in. height was for the laundry-closet receptacle only, so it is struck out.', 'fig-ld-device')}
  {fig(access, '<strong>LD-D7.</strong> What the trim plan needs to know about each outlet’s rough-in. The outlet and its bay are located first; both ways in are agreed methods and neither is the default. The faint outlines show which trim sits in front of the bay, so an opening or patch can be placed with the trim in mind.', 'fig-ld-access')}
  {atable}
  <p class="small">{ev('rec')} The same entries belong in the electrical plan. This sheet records them; it does not choose them.</p>
</section>

<section id="widths">
  <h2>6. Wall widths — what each wall is drawn on</h2>
  <p>C is the clear span a rule works on: corner to corner, or outer casing edge to corner. P is one pocket pier; F is one fireplace flank. Model runs are jamb or corner distances traced from the floor-plan scan, before any casing is taken off. A {inch(ld['implied_casing_in'])} casing and a 60 in. mantel are assumptions, used only because neither is recorded.</p>
  <div class="table-scroll"><table class="access widths">
    <thead><tr><th>Wall</th><th>Width rule {ev('rec')}</th><th>This draft</th><th>R1, issued Dec 2 (history)</th><th>Traced model {ev('model')}</th><th>Note</th></tr></thead>
    <tbody>{screen_rows}</tbody></table></div>
  {fig(hist, '<strong>LS, R1 as issued (history).</strong> The same wall as R1 drew it on Dec 2: 150 in. wide with the mantel centred. Kept for reference only. Its widths are replaced in this draft by the modeled elevation in section 2 (tape before cutting); its frame rules are unchanged.', 'fig-ld-ls-r1')}
  <ul>
    <li>{ev('inf')} Provisional, on this draft’s widths: about {liv + din:.0f} LF of frame moulding in {n_liv + n_din} sized frames on six walls. Dining south is not counted: its frames have no size until the buffet’s numbers are entered. Three walls are modeled, and the casing and mantel sizes are assumed.</li>
    <li>{ev('rec')} R1 as issued: {tk['net_lf']} LF in {tk['frames']} frames, on its illustrative widths. History.</li>
    <li>Neither figure is a takeoff for ordering. Tape comes first.</li>
  </ul>
</section>

<section id="schedule">
  <h2>7. Frame schedule — this draft, outside edge to outside edge</h2>
  <p>The {n_liv + n_din} frames sized in this draft, on six walls. Dining south has none yet: its frames are sized after the buffet’s numbers are entered. “Width basis” says where each wall’s widths come from. A size marked ≈ is modeled or schematic and waits for tape. Heights are the same on every wall.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Wall</th><th>Frame</th><th class="num">Station, left → right</th><th class="num">Bottom → top</th><th class="num">Outside W × H</th><th>Width basis</th></tr></thead>
    <tbody>{sched}</tbody></table></div>
  <p class="small">{ev('inf')} Provisional totals from this schedule: Living {n_liv} frames, {liv:.1f} LF; Dining {n_din} frames, {din:.1f} LF on three walls, with Dining south not counted until the buffet’s numbers are entered; in all {n_liv + n_din} sized frames, {4 * (n_liv + n_din)} mitred pieces, about {liv + din:.0f} LF; no chair rail. {ev('rec')} R1 as issued (history): {tk['frames']} frames, {tk['pieces']} pieces, {tk['net_lf']} LF on its illustrative widths; that arithmetic still re-adds from R1’s own frames. Neither is field-verified and neither is an order.</p>
</section>

<section id="stock">
  <h2>8. Stock — recorded shortlist, not a selection</h2>
  <p>{ev('prop')} Three ready-made candidates were proposed on Dec 2. None is selected. Sizes are as recorded in R1; confirm them on the stick and against the original casing.</p>
  <div class="table-scroll"><table>
    <thead><tr><th>Candidate</th><th>Recorded size</th><th>Material</th><th>Counter check</th></tr></thead>
    <tbody>{short}</tbody></table></div>
  <ul>
    <li>{ev('rec')} One frame profile for Living, Dining and the Bedroom: the rooms are seen together through the doorways.</li>
    <li>{ev('inf')} R1’s “61 sticks with 15%” is length × 1.15 ÷ 8, not a cut-based count. Its own pairing map packs the 124 pieces into 58 eight-foot sticks. Both rest on R1’s illustrative widths. No quantity is released from this draft: tape comes first.</li>
  </ul>
</section>

<section id="method">
  <h2>9. Method, holds and lead-safe work</h2>
  <ul>
    <li>{ev('rec')} Mark each wall’s centreline. Pencil the outside frame lines with a 4 in. spacer block, parallel to the baseboard and the high rail. Outline the bays in painter’s tape and step back to check before cutting.</li>
    <li>{ev('rec')} Four separate mitred pieces per frame, dry-fit on the wall, mitres glued, then brads and adhesive to suit the wall.</li>
    <li>{ev('lock', 'LOCKED')} Lath and plaster walls: “remember that it's lathe and plaster” [RUL-20261204-10]. {ev('prop')} Let the adhesive carry the piece; aim brads at lath or studs and test one first.</li>
    <li>{ev('hold')} <strong>Pocket piers (LW, DE):</strong> no screws, no boxes. Adhesive plus shallow pins checked shorter than the plaster and lath. Roll both doors before and after each pier.</li>
    <li>{ev('hold')} <strong>Dining Subpanel (DW):</strong> the side-entry notch and wall closure stay on hold until the service and breaker details are cleared.</li>
    <li>{ev('hold')} <strong>Dining south (DS):</strong> {hold_ds['hold']} {hold_ds['salvage_hold']}</li>
    <li>{ev('rec')} Switches and thermostats stay outside the frames, 4 in. clear where practical. Never notch moulding around a plate.</li>
    <li>{ev('rec')} Lead-safe: this is pre-1978 paint. Use lead-safe containment, HEPA and wet methods whenever existing painted woodwork or plaster is disturbed.</li>
    <li>{ev('unk')} Colours and sheens are open. Prime raw sticks on every face and cut end; hold the topcoat until sample boards are approved in daylight.</li>
  </ul>
</section>

<section id="changed">
  <h2>10. Changed, unchanged, unknown</h2>
  <div class="cuu">
    <div><h3>Changed from R1 (Dec 2)</h3><ul>
      <li>One face-on elevation per wall, each with station 0, compass edges and a stated measure boundary.</li>
      <li>Walls LS, DN and DE are redrawn on the traced floor-plan model, marked MODELED, tape before cutting. R1’s illustrative widths for them are kept as history (section 6).</li>
      <li>Dining south: the buffet is built in (owner, Dec 4) and centred (owner, Dec 6). R1’s two full bays behind a movable buffet are superseded. No frame is sized on that wall until its numbers are entered, and it is left out of the provisional totals.</li>
      <li>Every wall width is labelled by how it is known: field note, model, or schematic.</li>
      <li>Key plan redrawn to scale from the model; three R1 key-plan errors corrected.</li>
      <li>Moulding drawn inside the outside line; casings shown as symbols, not widths.</li>
      <li>Outlets follow owner’s Dec 4 direction: an existing suitable opening is reused as it sits, and a new or relocated opening is horizontal, centred in the gap above the baseboard. R1 drew room outlets at 18 in. inside the lower frames; that height was for the laundry-closet receptacle only. Each new outlet has a row for its faceplate position, rough-in access and any patch.</li>
      <li>Dining Subpanel cover drawn as provisional, with its recorded hold.</li>
      <li>Stick-count wording corrected; no order quantity carried.</li>
      <li>Links to private files and task records removed from the sheet.</li>
    </ul></div>
    <div><h3>Unchanged</h3><ul>
      <li>Option A, no rail. Confirmed heights 9-1/2 · 13-1/2 · 37 · 41 · 100 · 104 (94-1/2 in. clear wall space [RUL-20261207-21]).</li>
      <li>Frame sizes and positions on LN, LW and DW, as R1 drew them.</li>
      <li>Width rules: P − 8, (C − 12) ÷ 2, 1 : 2 : 1, mantel − 8.</li>
      <li>East bay wall paint only.</li>
      <li>Pocket-pier rule; Dining Subpanel position and hold; three-candidate shortlist.</li>
    </ul></div>
    <div><h3>Unknown — verify before layout</h3><ul>
      <li>Taped width of every wall, pier and flank; every casing width. The modeled walls stand in for tape, they do not replace it.</li>
      <li>Mantel width, shelf height and centre; chimney-breast projection.</li>
      <li>Real base and high-rail heights, whether they are parallel, and t.</li>
      <li>Profile, face width and projection; retained projections.</li>
      <li>Dining south: the buffet’s width and height, where the baseboard stops each side, and the two outlet positions (entries N1 to N6).</li>
      <li>Which end of Dining south holds the new outlet D3; the station of L2; for each existing outlet (L1, L3, L4, D1, D4), where its opening is and whether it is reused or moved; plate sizes; the two switch positions.</li>
      <li>Per outlet: faceplate position on the wall, the same bay above, the access method, and any opening or patch.</li>
      <li>Subpanel cover size and mount; plaster and lath thickness at the pockets.</li>
    </ul></div>
  </div>
</section>

<section id="sources">
  <h2>11. Sources this plan was drawn from</h2>
  {source_list(ld['sources'], '<li>owner, Dec 4 (relayed by oversight; recorded in <code>electrical/SPEC.md</code>, Owner Direction) — outlet plate rule; lath-and-plaster walls; the two planned access methods.</li><li>owner, Dec 4 (her answer in the coordinating session, relayed by the project coordinator and recorded in <code>living-dining/SPEC.md</code>) — asked “Is the dining hutch staying as a built-in on the south dining wall?”, she answered “Yes, built-in.” The rule that the moulding beside the buffet is laid out from the cabinet’s real outer edges is the room spec’s.</li><li>Field lead’s Dec 3 debrief — cabinet modified to fit and installed permanently; a baseboard piece salvaged from the south wall. Reported, not field-verified.</li><li>Design and millwork content: two specialist notes, on composition and on millwork details, and two more for the buffet wall, on frame closure and on the baseboard and scribe. Kept with the project record. Source hashes are kept there too.</li>')}
</section>
<div class="foot">Unit 4 · Living &amp; Dining trim plan · R2 draft · {ISSUE} · English. Written dimensions govern; do not scale from a screen or print. Not a cut, order or install release.</div>
'''
    html = page('Unit 4 — Living & Dining trim plan (R2 draft, EN)',
                f'1231 11th Ave Unit 4 · Living & Dining trim plan · R2 draft ({ISSUE}) · not a cut/order release', body,
                extra_css='@media (max-width:760px){table.measure td:first-child::before{content:"Measure "}}')
    dst = OUT / 'living-dining' / 'Unit4-Living-Dining-Trim-Plan_R2_EN.html'
    write_page(dst, html)
    return dst


# ---------------------------------------------------------------------------
# Hallway study
# ---------------------------------------------------------------------------
def hall_columns(include_rooms=False):
    base = dict(y0=0, y1=9.5, kind='ret', label='base 9-1/2"')
    high = dict(y0=104, y1=106, kind='ret', label='')
    return [
        dict(title='Living / Dining', sub='Option A · no rail', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=37, kind='frame', label='lower 23-1/2"'),
                    dict(y0=41, y1=100, kind='frame', label='upper 59"'), high],
             marks=[9.5, 13.5, 37, 41, 100, 104]),
        dict(title='Hallway (HX-41)', sub='2-1/2" rail 38-1/2–41', status=('lock', 'DECIDED [RUL-43]'),
             bands=[base, dict(y0=13.5, y1=34.5, kind='frame', status='study', label='lower 21" (OPEN W)'),
                    dict(y0=38.5, y1=41, kind='rail', status='locked', label=''), high],
             marks=[9.5, 13.5, 34.5, 38.5, 41, 104]),
        dict(title='Bedroom', sub='Option B · 2" rail', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=31, kind='frame', label='lower 17-1/2"'),
                    dict(y0=35, y1=37, kind='rail', label=''),
                    dict(y0=41, y1=100, kind='frame', label='upper 59"'), high],
             marks=[9.5, 13.5, 31, 35, 37, 41, 100, 104]),
    ]


def hallway_page():
    hd = load('hallway.json')
    dat = hd['datums']
    W = hd['walls']
    mdl = hd['model']
    cor = mdl['corridor_in']

    def hall_dims(g, PX, PY, k):
        # corridor width between face L and face R (model)
        x = 1.32
        g.line(PX(x), PY(-0.0426), PX(x), PY(1.0232), stroke=C['fg'], sw=0.9)
        for yy in (-0.0426, 1.0232):
            g.line(PX(x) - 5, PY(yy) + 3.5, PX(x) + 5, PY(yy) - 3.5, stroke=C['fg'], sw=1.1)
        # Face R continuation west of 106-5/16" blank run: 33-11/16" Dining door (-0.768..-1.623) + ≈11-5/8" west pier (-1.623..-1.919 = P5)
        y_r = 1.023 - 0.075
        g.line(PX(-0.768), PY(y_r), PX(-1.623), PY(y_r), stroke=C['primary'], sw=2.2, dash='2.5 2.5')
        g.line(PX(-1.623), PY(y_r), PX(-1.919), PY(y_r), stroke=C['muted'], sw=4.2)
        for jx in (-0.768, -1.623, -1.919):
            g.line(PX(jx), PY(1.023 - 0.14), PX(jx), PY(1.023 + 0.08), stroke=C['fg'], sw=1.2)

    sweeps = D.sweep_extras(dict(hinge=tuple(mdl['bath_hinge_m']), leaf_m=mdl['bath_leaf_in'] / M2IN),
                            dict(jambs=tuple(tuple(p) for p in mdl['murphy_jambs_m']), leaf_m=mdl['murphy_leaf_in'] / M2IN))
    Ltot = 145.5
    key = plan(
        UNIT, 'hall-key', (-2.4, -1.5, 3.8, 1.78), 136,
        {
            'HALL-E': dict(color=C['open'], label='E', label_at=(-0.64, -0.6), dash='5 3', size=16),
            'HALL-L': dict(color=C['open'], label='L (H1 on Bath #13)', label_at=(1.36, 0.18), dash='5 3', size=12,
                           segments=[(0, 10.9375 / Ltot), (38.9375 / Ltot, 88.4375 / Ltot), (116.875 / Ltot, 1)]),
            'HALL-R': dict(color=C['open'], label='R (106-5/16" blank run)', label_at=(0.58, 0.86), dash='5 3', size=12),
        },
        'Hallway key plan with door sweeps', room_fill={'hall': '#fbf4e6'},
        labels=[
            dict(at=(-2.12, -0.52), text='Door 4', size=11, weight=700, rot=-90),
            dict(at=(-1.15, -1.22), text='lightwell window', size=10.5, fill=C['muted']),
            dict(at=(0.24, -0.4), text='Bath door A', size=10.5, weight=700),
            dict(at=(0.24, -0.24), text='hinge west (recorded)', size=10, fill=C['crimson']),
            dict(at=(2.21, -0.4), text='Laundry B', size=10.5, weight=700),
            dict(at=(2.21, -0.24), text='pivot side not recorded', size=10, fill=C['open']),
            dict(at=(3.52, 0.55), text='Bedroom door', size=10.5, fill=C['muted'], rot=90),
            dict(at=(2.62, 1.56), text='Living opening', size=10.5, fill=C['muted']),
            dict(at=(-1.19, 1.24), text='Dining door 33-11/16"', size=10.5, weight=700, fill=C['primary']),
            dict(at=(-1.19, 1.40), text='+ ≈11-5/8" W pier to P5 (151-5/8" total)', size=10, fill=C['fg']),
            dict(at=(-2.14, 0.62), text='Kitchen opening', size=10.5, fill=C['muted'], rot=-90),
            dict(at=(-0.3, 0.1), text='P0', size=10.5, weight=700, anchor='start'),
            dict(at=(-0.3, -1.0), text='P7', size=10.5, weight=700, anchor='start'),
            dict(at=(3.2, 0.1), text='P1', size=10.5, weight=700, anchor='end'),
            dict(at=(1.8, 0.96), text='P4', size=10.5, weight=700, anchor='end'),
            dict(at=(-1.88, 0.88), text='P5', size=10.5, weight=700, anchor='start'),
            dict(at=(1.38, 0.5), text=f'corridor {inch(cor)} (model)', size=10.5, anchor='start'),
            dict(at=(-1.1, -0.2), text='entry', size=11, fill=C['muted'], italic=True),
        ],
        extras=[hall_dims, sweeps],
        notes=['Amber dashed = the three hallway faces (R blank run = 106-5/16" to Dining-door E jamb + 33-11/16" door + ≈11-5/8" W pier = 151-5/8" to P5).',
               'Red arc = Bath door A (solid to 90°, dashed beyond: stop not recorded). Amber dotted arcs = Laundry B, both possible sides.'],
    )
    eE = elevation(W['E'], dat, 'hall-e', opts=dict(max_scale=0.95))
    eL = elevation(W['L'], dat, 'hall-l')
    eL1 = elevation(W['L1'], dat, 'hall-l1')
    eL2 = elevation(W['L2'], dat, 'hall-l2')
    eR = elevation(W['R'], dat, 'hall-r')
    hx = ladder(hall_columns(), 'hall-hx', 'Hallway decided HX-41 gallery rail aligned with Living/Dining and Bedroom doorway lines', top=109,
                scale=3.45, col_w=138, gap=74,
                guides=[dict(h=37, color=C['primary'], sw=1.1, dash='6 3'),
                        dict(h=41, color=C['primary'], sw=1.6, dash='6 3', bold=True)],
                notes=['Shared 41" line: Hallway 2-1/2" rail (38-1/2–41" AFF, HX-41) meets 41" upper frames [RUL-42, -43].',
                       'Lower frames run 13-1/2–34-1/2" AFF (21" tall); 41–104" stays a clear 63" gallery.',
                       'Superseded: R3 39-1/2–42" study, HX-B and HX-37.'])
    ends = D.hall_rail_ends('hall-ends')
    p2, p3 = mdl['pier_LP2_in'], mdl['pier_LP3_in']

    body = f'''
<header class="title-banner">
  <div class="doc-meta">1231 11TH AVENUE · UNIT 4 · HALLWAY · THREE-WALL DESIGN REVIEW · REV R4 DRAFT · {ISSUE}</div>
  <h1>Hallway — one middle rail with lower frames (study; nothing selected)</h1>
  <p class="lead-overview">Three hallway faces are studied: the entry face E, the doorway wall L and the long wall R. The original baseboard, casings, upper rail and crown stay. Everything new on this page is a proposal for owner to compare. It is its own plan, separate from the Bedroom and Living/Dining plans.</p>
</header>
{nav('hallway')}
<div class="status">DESIGN STUDY — NOTHING SELECTED · NOT A CUT, ORDER OR INSTALL RELEASE</div>

<div class="callout plain">
  <div class="callout-title">What is recorded</div>
  <ul>
    <li>{ev('rec')} Retained 9-1/2 in. baseboard, casings, 104 in. upper rail &amp; crown stay [RUL-21]; new trim follows existing lines.</li>
    <li>{ev('rec')} 2-1/2 in. Hall rail (19.66 LF gross / 18.83 LF sym.-net) is never pooled with Bedroom’s 2 in. rail; hold stick orders until taped.</li>
  </ul>
</div>
<div class="callout">
  <div class="callout-title">Open — for owner to choose (nothing below is chosen for her)</div>
  <ol>
    <li>Which pier(s) on Face L take frames: L-P2 only, L-P3 only, or both L-P2 and L-P3 (section 3).</li>
    <li>Entry Face E: single outline (like other rooms) or double outline (section 2), plus narrow end piers L-P1 &amp; Face R west pier.</li>
    <li>Ready-made profile SKU (589 vs. 719) and exact white shade &amp; sheen ladder.</li>
  </ol>
</div>

<section id="key-plan">
  <h2>1. Key plan — three faces and the doors that swing into the hall</h2>
  {fig(key, '<strong>H-0.</strong> North is up, to scale from the Magicplan model. E is seen first from Door 4. L carries the Bath and Laundry doors. R is the long blank wall with the Dining door at its west end. Door sweeps are drawn because any projecting trim has to clear them.', 'fig-hall-key')}
  <div class="detail-grid two">
    {fig(legend('hall-legend', study=True, new=True, open_label=SHEETS(), outlets=('r1',)), 'Line styles, the outlet symbol and evidence tags.', 'fig-hall-legend')}
    <div class="callout plain">
      <div class="callout-title">Names</div>
      E, L and R are the R3 face names used here. The hallway spec calls the same faces A, B and C. “Bedroom door” here is the door at the east end of the hall; it is not the Bedroom plan’s Wall C.
    </div>
  </div>
</section>

<section id="face-e">
  <h2>2. Face E — the entry face</h2>
  {fig(eE, '<strong>H-E.</strong> One lower panel with a second outline set 2 in. inside the first, under the study rail. Station 0 is the inside corner at the lightwell-window wall; the right end is the projecting corner P0.', 'fig-hall-e')}
      <ul>
        <li>{ev('rec')} R3 drew the double outline as the “special” entry. Every other frame in the unit has a single outline.</li>
        <li>{ev('inf')} With a 1-1/4 in. face and a 2 in. inset measured outside to outside, only 3/4 in. of flat wall shows between the two outlines. The inset basis needs stating before this is judged.</li>
        <li>{ev('rec')} Ready-made stock only: the inner outline needs the same profile or a lighter one from the shelf.</li>
        <li>{ev('unk')} Colours are open. R3’s deeper lower-wall colour is not carried; compare single against double in neutral.</li>
        <li>{ev('unk')} Finished width (the model face is {inch(W['E']['length'])}); Door 4’s sweep against this face.</li>
      </ul>
</section>

<section id="face-l">
  <h2>3. Face L — the doorway wall</h2>
  {fig(eL, '<strong>H-L.</strong> The whole wall with the study rail on the three fixed piers, stopping at the door casings. No frame is placed here: the two readings below show where it could go. Casing bands are a 2 in. drawing symbol, not a measured width.', 'fig-hall-l')}
  {fig(eL1, '<strong>H-L1.</strong> Reading 1, R3’s main view. Lower wall only.', 'fig-hall-l1')}
  {fig(eL2, '<strong>H-L2.</strong> Reading 2, R3’s alternate. Same scale, same rail, same casing symbol.', 'fig-hall-l2')}
  <div class="table-scroll"><table>
    <thead><tr><th>Compare (all OPEN)</th><th>Option 1 (REC) — L-P2 only</th><th>Option 2 — L-P3 only</th><th>Option 3 — Both L-P2 &amp; L-P3</th></tr></thead>
    <tbody>
      <tr><td>What gets framed {ev('prop', 'OPEN')}</td><td>Frame on wide pier <strong>L-P2</strong>; east pier <strong>L-P3</strong> stays unframed (rail only).</td><td>Frame on east pier <strong>L-P3</strong>; wide pier <strong>L-P2</strong> stays unframed (rail only).</td><td>Frames on <strong>both L-P2 and L-P3</strong>; narrow west L-P1 (&lt;12 in.) rail only.</td></tr>
      <tr><td>What it faces {ev('inf')}</td><td>The 3 panels on Face R.</td><td>Living opening (seen looking north from Living).</td><td>Both Face R and the Living opening sightline.</td></tr>
      <tr><td>21 in. frame size(s) (13-1/2–34-1/2 in.) {ev('inf')}</td><td>After 2 in. sym.: <strong>≈37-1/2 × 21 in.</strong> (pre-casing ≈41-1/2 × 21 in.).</td><td>After 2 in. sym.: <strong>≈18-5/8 × 21 in.</strong> (pre-casing ≈20-5/8 × 21 in.; &gt;12 in. rule).</td><td><strong>≈37-1/2 × 21 in.</strong> on L-P2 + <strong>≈18-5/8 × 21 in.</strong> on L-P3.</td></tr>
      <tr><td>Hallway frame LF (single / double E-1) {ev('inf')}</td><td><strong>43.90 LF</strong> single E-1 · <strong>51.49 LF</strong> double E-1 (52.66 LF pre-casing).</td><td><strong>40.75 LF</strong> single E-1 · <strong>48.35 LF</strong> double E-1 (49.18 LF pre-casing).</td><td><strong>50.50 LF</strong> single E-1 · <strong>58.10 LF</strong> double E-1 (59.61 LF pre-casing).</td></tr>
      <tr><td>Rhythm along Face L {ev('rec')}</td><td>rail · door · <strong>frame</strong> · door · rail only</td><td>rail · door · rail only · door · <strong>frame</strong></td><td>rail · door · <strong>frame</strong> · door · <strong>frame</strong></td></tr>
      <tr><td>Door sweeps {ev('unk')}</td><td>Bath latch side; Laundry sweeps if west-pivoted.</td><td>Laundry sweeps if east-pivoted; meets Bedroom door.</td><td>Check both Laundry pivot sweep &amp; Bath latch stop.</td></tr>
    </tbody></table></div>
  <p class="small">{ev('rec')} R3 could not tell which pier “the second L section” means. Only owner can say. No frame width is released for either reading.</p>
</section>

<section id="face-r">
  <h2>4. Face R — the long wall</h2>
  {fig(eR, '<strong>H-R.</strong> Three equal single-outline panels under the study rail, from the projecting corner P4 to the Dining-door casing. Widths are open: they come from the taped casing-to-corner span, C, as (C − 16) ÷ 3 with 4 in. reveals. H1 is drawn dotted: its station is not established.', 'fig-hall-r')}
  <ul>
    <li>{ev('rec')} The rail stops at the Dining-door casing. The short return beyond P4 is outside this study.</li>
    <li>{ev('model', 'DATA')} H1 at about 53 in. from P4 is converted from the electrical data (plan-derived, not set on the wall). It is drawn dotted in the gap above the baseboard, where owner’s rule puts it if lower panels are adopted here.</li>
    <li>{ev('unk')} Any switch or other cover plate on this wall. Plot it before panel centres are fixed; no moulding passes through a plate.</li>
  </ul>
</section>

<section id="heights">
  <h2>5. Rail height — the R3 study and three proposed comparisons</h2>
  {fig(hx, '<strong>H-6.</strong> Left: R3’s proportion study. The other three are proposed here so the hallway can be compared with the rooms seen through its doorways. HX-37 puts the rail top on 37. HX-41 puts it on 41. HX-B repeats the Bedroom’s 35–37 band at a 2 in. face.', 'fig-hall-hx')}
  <ul>
    <li>{ev('inf')} At 42 in., the study rail misses the neighbouring lines by small amounts: its lower frames top out at 35-1/2 against the Bedroom rail bottom at 35, and the rail top at 42 sits 1 in. above the Living upper-frame line at 41.</li>
    <li>{ev('prop')} HX-37, HX-41 and HX-B are comparisons, not recommendations and not selections.</li>
    <li>{ev('lock', 'LOCKED')} Baseboard top 9-1/2 in. and upper-rail underside 104 in. (94-1/2 in. clear wall space) are owner-confirmed field datums [RUL-20261207-21]; verify local run on each hallway face.</li>
  </ul>
</section>

<section id="ends">
  <h2>6. Rail ends, corners and door sweeps — what must be settled first</h2>
  {fig(ends, '<strong>H-D1, H-D2.</strong> How a rail could end at a retained casing, and how it could turn or stop at the projecting corner P0. Each depends on measured casing edges and the chosen profile.', 'fig-hall-ends')}
  <ul>
    <li>{ev('rec')} <strong>Bath door A:</strong> retained 28 in. × 1-3/8 in. slab, swings out into the hall, hinged on the west jamb, latch east. <span class="small">Bathroom spec, locked Nov 30.</span></li>
    <li>{ev('inf')} Open at 90°, that leaf leaves about {inch(cor - 28)} of the {inch(cor)} model corridor, before hardware. A screening figure only, not an accepted clearance.</li>
    <li>{ev('inf')} Opened past 90°, the leaf folds back over pier L-P1 and the corner P0. Its face and knob reach whatever is fixed there.</li>
    <li>{ev('unk')} Bath door stop, knob height and projection; Laundry door pivot side and its sweep (the laundry mock-up decides); Door 4’s sweep against face E.</li>
    <li>{ev('unk')} Inside corners P1 and P7: butt and scribe unless a casing lands within the rail band near the corner.</li>
    <li>{ev('lock', 'OWNER DEC 4')} <strong>Outlets:</strong> reuse an existing suitable opening as it sits, especially an existing baseboard hole; a new or relocated opening is {TISA_OUTLET} Chosen per outlet. If lower frames are adopted here, that gap is the one above the baseboard. {ev('rec')} H1 is the one new hall outlet. The electrical data models it on face R, across from the pier between the Bath and Laundry doors. The 18 in. height on older sheets was for the laundry-closet receptacle only, not for H1. {ev('unk')} Its faceplate position, the bay above and the access method are not established.</li>
    <li>{ev('lock', 'LOCKED')} Lath and plaster walls: “remember that it's lathe and plaster” [RUL-20261204-10]. Rough-in is by attic drill-down or a controlled local opening, chosen per outlet once the faceplate and the same bay above are located. The method used is marked per outlet.</li>
  </ul>
</section>

<section id="changed">
  <h2>7. Changed, unchanged, unknown</h2>
  <div class="cuu">
    <div><h3>Changed from R3 (Nov 25)</h3><ul>
      <li>Rebuilt as editable HTML drawings from the R3 generator and wall map.</li>
      <li>Face-on elevations with station 0, compass edges and stated measure boundaries.</li>
      <li>Wall L drawn with no frame placed, then the two readings at equal size.</li>
      <li>Bath door hinge side shown as recorded (west); sweeps drawn on the key plan.</li>
      <li>Rail-end and corner alternatives drawn; three proposed rail-height comparisons added.</li>
      <li>R3’s deeper entry colour is not carried: colours are open.</li>
    </ul></div>
    <div><h3>Unchanged</h3><ul>
      <li>R3’s composition: E double-outline panel, L with one frame on L-P2 or L-P3, R with three equal panels.</li>
      <li>Study values: rail 39-1/2–42, lower frames 13-1/2–35-1/2, clear upper gallery.</li>
      <li>Wall geometry from the verified wall map.</li>
      <li>Retained baseboard, casings, upper rail and crown.</li>
      <li>Nothing selected; no widths or quantities released.</li>
    </ul></div>
    <div><h3>Unknown — verify</h3><ul>
      <li>Rail or no rail; which L pier; single or double outline at E; rail height.</li>
      <li>Finished casing-to-casing spans and every casing width, edge and back band.</li>
      <li>Hallway base, upper-rail and crown heights and profiles; t.</li>
      <li>Door stops, hardware and sweeps for Bath A, Laundry B and Door 4.</li>
      <li>Device and switch positions on all three faces.</li>
    </ul></div>
  </div>
</section>

<section id="sources">
  <h2>8. Sources this study was drawn from</h2>
  {source_list(hd['sources'], '<li><code>bathroom/SPEC.md</code> — Bath door A: slab size, swing and hinge side (read by oversight; relayed).</li><li>Design and millwork content: two specialist notes, on composition and on millwork details, kept with the project record. Source hashes are kept there too.</li>')}
</section>
<div class="foot">Unit 4 · Hallway three-wall design review · R4 draft · {ISSUE} · English. A design study: nothing is selected, and no dimension here is a field mark.</div>
'''
    html = page('Unit 4 — Hallway three-wall design review (R4 draft, EN)',
                f'1231 11th Ave Unit 4 · Hallway design review · R4 draft ({ISSUE}) · study, nothing selected', body)
    dst = OUT / 'hallway' / 'Unit4_Hallway_Three-Wall_Design-Review_R4_EN.html'
    write_page(dst, html)
    return dst


# ---------------------------------------------------------------------------
# Start page (navigation and one shared comparison; not a combined plan)
# ---------------------------------------------------------------------------
def index_page():
    lw, de = MO['living_pocket_on_LW'], MO['dining_pocket_on_DE']
    lw_tot, de_tot = FACE['LW'], FACE['DE']
    Ltot = 145.454
    blue, amber = C['primary'], C['open']
    key = plan(
        UNIT, 'idx-key', (-6.0, -2.62, 7.75, 5.45), 62,
        {
            'BED-A': dict(color=blue, label='A', label_at=(4.97, -1.9), sw=4),
            'BED-C': dict(color=blue, label='C', label_at=(4.95, 1.04), sw=4),
            'LN': dict(color=blue, label='LN', label_at=(4.85, 1.82), sw=4),
            'LW': dict(color=blue, label='LW', label_at=(2.3, 3.3), sw=4,
                       segments=[(0, lw['south_pier_in'] / lw_tot), ((lw['south_pier_in'] + lw['opening_in']) / lw_tot, 1)]),
            'LS': dict(color=blue, label='LS', label_at=(4.2, 4.78), sw=4),
            'DN': dict(color=blue, label='DN', label_at=(0.52, 1.48), sw=4),
            'DE': dict(color=blue, label='DE', label_at=(1.46, 3.3), sw=4,
                       segments=[(0, de['north_pier_in'] / de_tot), ((de['north_pier_in'] + de['opening_in']) / de_tot, 1)]),
            'DS': dict(color=blue, label='DS', label_at=(-0.05, 4.78), sw=4),
            'DW': dict(color=blue, label='DW', label_at=(-1.56, 2.36), sw=4),
            'HALL-E': dict(color=amber, label='E', label_at=(-0.62, -0.22), dash='5 3', sw=4),
            'HALL-L': dict(color=amber, label='L', label_at=(1.25, 0.3), dash='5 3', sw=4,
                           segments=[(0, 10.919 / Ltot), (38.919 / Ltot, 88.405 / Ltot), (116.842 / Ltot, 1)]),
            'HALL-R': dict(color=amber, label='R', label_at=(0.6, 0.72), dash='5 3', sw=4),
        },
        'Unit 4 key plan: which walls each trim plan covers',
        room_fill={'bedroom': '#e8f1f5', 'living': '#e8f1f5', 'dining': '#eef3ea', 'hall': '#fbf4e6', 'niche': '#f4eede'},
        labels=[
            dict(at=(5.2, -0.5), text='BEDROOM', size=13, weight=700),
            dict(at=(5.2, -0.22), text='Option B · 2" rail', size=10.5, fill=C['muted']),
            dict(at=(4.5, 3.2), text='LIVING', size=13, weight=700),
            dict(at=(4.5, 3.48), text='Option A · no rail', size=10.5, fill=C['muted']),
            dict(at=(-0.05, 3.1), text='DINING', size=13, weight=700),
            dict(at=(-0.05, 3.38), text='Option A · no rail', size=10.5, fill=C['muted']),
            dict(at=(-1.3, -0.62), text='HALL', size=12, weight=700),
            dict(at=(-1.3, -0.38), text='study', size=10.5, fill=C['muted']),
            dict(at=(-3.9, 1.9), text='Kitchen', size=11, fill=C['muted'], italic=True),
            dict(at=(0.65, -1.25), text='Bath', size=11, fill=C['muted'], italic=True),
            dict(at=(2.14, -1.25), text='Laundry', size=11, fill=C['muted'], italic=True),
            dict(at=(7.02, -0.4), text='bay · paint only', size=10, fill=C['muted'], rot=90),
            dict(at=(6.92, 3.28), text='bay · paint only', size=10, fill=C['muted'], rot=90),
        ],
        notes=['Blue = new trim in a locked design. Amber dashed = hallway study, nothing selected. ○ = station 0 of that wall.',
               'Outline from the preserved Magicplan vector (model geometry, not field measurement).'],
    )
    base = dict(y0=0, y1=9.5, kind='ret', label='base')
    high = dict(y0=104, y1=106, kind='ret', label='')
    lad = ladder([
        dict(title='Bedroom', sub='Option B · 2" rail', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=31, kind='frame', label='lower 17-1/2'), dict(y0=35, y1=37, kind='rail'),
                    dict(y0=41, y1=100, kind='frame', label='upper 59'), high],
             marks=[9.5, 13.5, 31, 35, 37, 41, 100, 104]),
        dict(title='Living / Dining', sub='Option A · no rail', status=('lock', 'LOCKED'),
             bands=[base, dict(y0=13.5, y1=37, kind='frame', label='lower 23-1/2'),
                    dict(y0=41, y1=100, kind='frame', label='upper 59'), high],
             marks=[9.5, 13.5, 37, 41, 100, 104]),
        dict(title='Hallway (HX-41)', sub='2-1/2" rail · decided', status=('lock', 'DECIDED [RUL-43]'),
             bands=[base, dict(y0=13.5, y1=34.5, kind='frame', status='study', label='lower 21 (OPEN W)'),
                    dict(y0=38.5, y1=41, kind='rail', status='locked'), high],
             marks=[9.5, 13.5, 34.5, 38.5, 41, 104]),
    ], 'idx-ladder', 'Heights in the three plans, side by side', top=109, scale=2.92, col_w=136, gap=74,
        guides=[dict(h=37, color=C['primary'], sw=1.2, dash='6 3'), dict(h=41, color=C['primary'], sw=1.6, dash='6 3', bold=True)],
        notes=['Shared 41" line: Hallway 2-1/2" rail top (38-1/2–41", HX-41 [RUL-42, -43]) meets 41" upper frames.',
               '37" = Bedroom 2" rail top = Living/Dining lower-frame top; Hallway 41–104" stays clear gallery.'])
    body = f'''
<header class="title-banner">
  <div class="doc-meta">1231 11TH AVENUE · UNIT 4 · TRIM PLANS · UPDATED DRAWINGS · {ISSUE}</div>
  <h1>Unit 4 trim plans — three separate plans, drawn in HTML first</h1>
  <p class="lead-overview">Each room has its own plan and opens on its own. This page only links them and shows where each applies. Corrections are made in the drawing data and the pages are rebuilt.</p>
</header>
{nav('index')}
<div class="status">{STATUS}</div>

<div class="cards">
  <div class="card">
    <h3>Bedroom plan</h3>
    <p>{ev('lock')} Option B with a 2 in. chair rail on Walls A and C.</p>
    <p>R3 draft. Updates the Nov 8 packet to the Dec 2 lock and the tape-fit method.</p>
    <p class="go"><a href="bedroom/Unit4-Bedroom-Trim-Plan_R3_EN.html">Open the Bedroom plan</a></p>
  </div>
  <div class="card">
    <h3>Living &amp; Dining plan</h3>
    <p>{ev('lock')} Option A, no chair rail, on seven walls.</p>
    <p>R2 draft. Updates the Dec 2 plan. Three walls are redrawn on the traced model; every width still needs a tape. Dining south is on hold until the built-in buffet’s numbers are entered.</p>
    <p class="go"><a href="living-dining/Unit4-Living-Dining-Trim-Plan_R2_EN.html">Open the Living &amp; Dining plan</a></p>
  </div>
  <div class="card">
    <h3>Hallway study</h3>
    <p>{ev('prop', 'STUDY')} One middle rail with lower frames. Nothing selected.</p>
    <p>R4 draft. Rebuilds the Nov 25 review as editable drawings; four choices stay open.</p>
    <p class="go"><a href="hallway/Unit4_Hallway_Three-Wall_Design-Review_R4_EN.html">Open the Hallway study</a></p>
  </div>
</div>

<section id="key-plan">
  <h2>Where each plan applies</h2>
  {fig(key, '<strong>U4-0.</strong> North is up. Twelve wall faces are drawn across the three plans: two in the Bedroom, seven in Living and Dining, three in the hallway study. Both bay-window walls are paint only.', 'fig-idx-key')}
</section>

<section id="heights">
  <h2>Shared detail — heights seen through the doorways</h2>
  {fig(lad, '<strong>U4-1.</strong> One typical bay from each plan at the same scale. The Bedroom and Living/Dining designs are locked and share their main lines. The hallway rail height is still a study; its comparison is in the Hallway plan, section 5.', 'fig-idx-ladder')}
</section>

<section id="open">
  <h2>Open items across the three plans</h2>
  <ul>
    <li>{ev('unk')} <strong>All rooms:</strong> taped wall widths; real base and high-trim heights and whether they are parallel; the moulding profile (counter match); colours and sheens.</li>
    <li>{ev('unk')} <strong>Living &amp; Dining:</strong> walls LS, DN and DE are drawn on the traced model and wait for tape; the fireplace-wall mantel width and both casing widths are assumed. Dining south: the buffet is built in (owner, Dec 4) and centred (owner, Dec 6), but its width and height are not on record, so no frame on that wall has a size yet. Which end of that wall holds the new outlet D3: the design drawing and the electrical data disagree. For each of the five existing outlets: where is its opening, and is it reused as it sits or moved to the gap?</li>
    <li>{ev('unk')} <strong>Hallway:</strong> rail or no rail; which L pier takes the frame; single or double outline at the entry; rail height.</li>
    <li>{ev('unk')} <strong>Bedroom:</strong> headboard height; owner confirmation of T6 (59 in. upper frames 41–100 in. absorbing the confirmed 94-1/2 in. clear wall space [RUL-20261207-21]).</li>
    <li>{ev('unk')} <strong>Every new outlet on a trimmed wall:</strong> faceplate position on the wall, the same bay above, the access method (attic drill-down or a controlled local opening) and any patch. Marked per outlet in each plan and in the electrical record; none is assumed.</li>
  </ul>
</section>

<section id="edit">
  <h2>How these drawings are edited</h2>
  <ul class="small">
    <li>Geometry lives in <code>src/data/bedroom.json</code>, <code>living-dining.json</code>, <code>hallway.json</code> and <code>unit-plan.json</code>.</li>
    <li>Wording and page layout live in <code>src/build_trim_update.py</code>; drawing rules in <code>src/trimdraw.py</code> and <code>src/details.py</code>.</li>
    <li>Rebuild with <code>python3 src/build_trim_update.py</code>. Each drawing is also saved on its own under each plan’s <code>figures/</code> folder.</li>
    <li>These are drafts for review. The earlier editions they revise are kept unchanged as history; the source list with hashes is kept with the project record.</li>
  </ul>
</section>
<div class="foot">Unit 4 · trim plans start page · {ISSUE} · English. Drafts for owner review. Not a cut, order or install release.</div>
'''
    html = page('Unit 4 — trim plans (start page)', f'1231 11th Ave Unit 4 · trim plans start page ({ISSUE})', body)
    dst = OUT / 'index.html'
    write_page(dst, html)
    return dst


def main():
    built = [bedroom_page(), living_dining_page(), hallway_page(), index_page()]
    for b in built:
        figs = sorted(p.name for p in (b.parent / 'figures').glob('*.svg'))
        print('built', b.relative_to(ROOT), b.stat().st_size, 'bytes;', len(figs), 'figure files in', (b.parent / 'figures').relative_to(ROOT))


if __name__ == '__main__':
    main()
