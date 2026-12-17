/* Kitchen electrical, R14: one page group per crew part, in the order the owner set (CURRENT-DECISIONS, electrical/SPEC
   "Plan segments"): the Subpanel layout first, then the fridge wall, the south wall (sink), the west range wall;
   then the kitchen lights (part 5, its own pass, in go-lights.js).
   Part 0 start · Part 1 Subpanel · Part 2 fridge wall · Part 3 south wall (sink) · Part 4 west range wall ·
   Part 5 kitchen lights · Part 6 before the walls close · Part 7 devices after close-in · Part 8 decisions and models.
   This build carries part 0 to part 3. English first: Spanish is made from the fixed English at the owner's publish go.
   All drawings are inline SVG computed from the plan data, equal x and y scale. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js'),PH=require('./photos.js');
  const {esc,num,svg}=D;
  const inch=n=>num(n)+'″';
  /* Sink-base centre from the plan data: derived from the 33″ sink base, follows the cabinet order (owner, 2026-12-15/16). */
  const sinkC=d=>(d.room_geometry_in.walls.south.zones_from_se_west_in.find(v=>v.id==='cab-s-sink')||{}).center_in;
  const T=(x,y,s,cl='small',anchor='middle')=>'<text class="'+cl+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const M=(x,y,lines,cl='small',anchor='middle',lh=14)=>D.mtxt(x,y,lines,cl,anchor,lh);
  const L=(x1,y1,x2,y2,cl)=>'<line class="'+cl+'" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'"/>';
  const R=(x,y,w,h,cl,extra='')=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" class="'+cl+'"'+extra+'/>';
  const P=(pts,style)=>'<path d="'+pts.map((p,i)=>(i?'L':'M')+p[0]+' '+p[1]).join(' ')+'" '+style+'/>';
  const CABLE='fill="none" stroke="#15766a" stroke-width="2.4"';
  const CABLE2='fill="none" stroke="#15766a" stroke-width="2.4" stroke-dasharray="7 5"';
  const GREY='fill="none" stroke="#98a8a4" stroke-width="2" stroke-dasharray="6 4"';
  const page=(d,l,id,heading,lead,body,guided)=>B.layout(d,l,id,heading,lead,body,guided).replace('<section class="sheet"','<section class="sheet go"');
  const fig=(s,cap,cl='fig-full')=>B.fig(s,cap,cl);
  const ul=items=>'<ul>'+items.map(t=>'<li>'+t+'</li>').join('')+'</ul>';
  const note=(head,inner,cl='note')=>'<div class="'+cl+'"><strong>'+head+'</strong>'+inner+'</div>';
  const quote=s=>'<p class="owner-words">The owner: “'+esc(s)+'”</p>';
  const table=(head,rows)=>'<table><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td>'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';
  const dev=(d,id)=>d.kitchen_devices.find(v=>v.id===id);
  const route=(d,n)=>d.planned_wire_routes.find(r=>r.sp===n);
  /* In elevation, the two exits are schematic. Confirm the north bay and fittings on site. */
  const EAST_COUNTER_HOME={min:24,max:34,start:34,dropStation:28.5,exitHeight:54};
  const eastCounterPath=(strip,e1,boxHeight,homeHeight=EAST_COUNTER_HOME.start,boxTop=0)=>{
    const north=strip.s_from_se_end_in, lane=north+EAST_COUNTER_HOME.dropStation-27.5;
    return [[north,EAST_COUNTER_HOME.exitHeight],[lane,EAST_COUNTER_HOME.exitHeight],[lane,homeHeight],[e1,homeHeight],[e1,boxHeight-boxTop]];
  };
  const T_FLOOR=0.75; /* provisional finished-floor build-up; measured on site in part 0 */
  const sub=h=>'<span class="legend">'+inch(h+T_FLOOR)+' from the bare subfloor</span>';
  const both=h=>inch(h)+' above the floor<br>'+sub(h);
  const COUNTER=36;
  /* Counter outlets lead with the height above the counter (owner, 2026-12-08). */
  const overCounter=h=>'<strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' above the floor on a 36″ counter)<br>'+sub(h)+'<br><span class="legend">Height set by the owner</span>';

  /* ---------- Field decisions. Each has a range, its limits with their source, a suggested start and who settles it.
     Printed short in part 0 and in full in the part that uses it. ---------- */
  const FIELD=[
    {box:true,go:2,what:'East 1 position',range:'4″ to 18″ north of the SE corner, and East 1 plus South 1 (each measured from the corner) no more than 48″',governs:'Code: every counter point within 24″ of an outlet, measured along the wall and around the corner',code:'CEC 210.52(C)(1)',start:'10″',who:'Electrician, within the range'},
    {box:true,go:2,what:'East 2 position',range:'30″ to 52″ north of the SE corner, and no more than 48″ from East 1',governs:'Code: 24″ coverage up to the fridge space at 54″',code:'CEC 210.52(C)(1)',start:'45″',who:'Electrician, within the range'},
    {box:true,go:2,what:'Fridge outlet',range:'68″ to 79″ north of the SE corner, near the north (left) edge of the fridge space, behind the fridge; center 12″ above the finished floor, a flush box',governs:'Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back, so a flush box. Owner: near the north edge, for reach; center 12″ up',start:'78″, 12″ up',who:'Electrician, along the wall within the range; the height is set'},
    {go:2,what:'Counter outlet heights',range:'East 1, East 2, South 1, South 2: center 6″ above the counter (42″ above the floor on a 36″ counter). West 1 and West 2: center 3 1/2″ above the counter (39 1/2″ up), under the stone ledge. The plate clear of the stone or tile edge',governs:'Owner: these heights are set. Code: box no more than 20″ above the counter. If the counter is not 36″, measure from the actual counter',code:'CEC 210.52(C)(3)',start:'6″ above the counter (42″ up); range wall 3 1/2″ above (39 1/2″ up)',who:'Set by the owner; the electrician checks the counter height'},
    {go:2,what:'Runs for circuits 1 and 3',range:'CTR 1 (#1) exits lower north, drops outside the no-screw strip, and turns south to East 1 in its own holes at 24″–34″ above the finished floor. Rise into East 1 from below. The separate East 1–East 2 leg runs level at box height (42″). Home run outside the panel strip (53″ and up). REF (#3): its own holes, 24″–34″. Both runs 2″ or more from the 30″ row.',governs:'Code: hole edge 1 1/4″ from each stud face or a steel nail plate. The strip behind the panel: owner rule',code:'CEC 300.4(A)(1)',start:'CTR 1 home run: 34″ (34¾″ on bare wood if t = ¾″). East 1–East 2: 42″ at box height. REF: 24″.',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 1 position',range:'27″ to 38″ west of the SE corner, on the new cover wall, measured around the pipe',governs:'Code: 24″ coverage, with East 1 around the corner. The room: the pipe at about 20″, the cover wall from 26″',code:'CEC 210.52(C)(1)',start:'30″',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 2 position',range:'48″ to 58″ west of the SE corner, on the new cover wall',governs:'Code: 24″ coverage to the sink base at 75″. The room: the cover wall ends at 59″',code:'CEC 210.52(C)(1)',start:'55″',who:'Electrician, within the range'},
    {go:3,what:'Sink wall outlet height',range:'The same height as East 1 and East 2 in part 2: center 6″ above the counter (42″ up)',governs:'Owner: the height is set. Code: box top within 20″ of the counter',code:'CEC 210.52(C)(3)',start:'6″ above the counter (42″ up)',who:'Set by the owner; match part 2'},
    {box:true,go:3,what:'Under-sink box',range:'78 1/2″ to 80″ west of the SE corner, inside the 33″ sink base (75″ to 108″; follows the cabinet order; confirm when the cabinets are set), east of the drain; center 14″ to 20″ up',governs:'SPEC: wholly inside the sink base (the cover plate is about 4 9/16″ wide; the base’s east side takes 75″ to 75 3/4″); aim 79″, never less than 78 1/2″. Set from the delivered cabinet or the vendor’s final drawing, never behind the dishwasher (51″ to 75″); set it with the plumber so it clears the water supplies and the trap; the dishwasher cord must reach. No disposal: the right outlet stays for a tenant',start:'79″, 15″ up',who:'Electrician, within the range'},
    {go:3,what:'Drilled row height',range:'28″ to 32″, one level route for cable A, 4 and 5: stapled to the back of the new 3 1/2″ cover-wall wood studs inside the empty rear cavity, or centered holes in solid studs (3/4″ for 1 cable, 7/8″ to 1″ for 2, 1″ for 3 max), at least 2″ from the holes for circuits 1 and 3',governs:'The room: below the outlets, clear of the pipe at about 20″ (identify it first) and dead flues (keep wire off metal; fire-block cavity top and bottom). Code: hole edge 1 1/4″ from each stud face or a hammered 1/16″ pronged steel nail plate',code:'CEC 300.4(A)(1) & (D)',start:'30″',who:'Electrician, within the range'},
    {go:1,what:'Holes through the top plate above the panel',range:'Sealed with fire caulk; up to four 2-wire cables in one sealed hole (eight wires at 70%, never above the 60 °C value: 12/2 still carries 20 A, 14/2 15 A); five or more need another hole; one hole for each conduit',governs:'Code: three or more cables in one sealed hole are derated together; fire caulk at every top plate hole into the attic',code:'CEC 334.80',codeNote:' (fireblocking: CBC, section to confirm)',start:'At the north end, beside the stud, the bundle (cable B, 6, 7) and 8, each in its own hole; 11 to 14 in two holes, two cables per hole; one hole for each spare conduit (B, and C if run); 9 and 10 (HVAC contractor) in one hole at the south end',brief:'North: bundle, 8, 11–14 (2 holes). Top: B (C if run). South: 9, 10',who:'Electrician, within the limits'},
    {box:true,go:4,what:'West 1 and West 2 positions',range:'West 1: 4″ to 14″ north of the step, over the left base; the only hole in the 9″ stone strip. West 2: on the north wall, centre 5 3/4″ east of the bare west wall studs, 5 1/2″ to 6 1/2″ from the bare studs, never more (about 4 1/8″ to 5 1/8″ from the finished stone face). Both centered 3 1/2″ above the counter (39 1/2″ up), under the stone ledge. West 2 on new 2× blocking, never on the corner post; corner post more than 4 1/2″ from the bare west studs: stop and ask before cutting',governs:'Code: each counter piece 12″ or wider gets an outlet, every point within 24″ along the wall line, box no more than 20″ above the counter. Reach: 18 1/4″ (range-side counter end to the finished north wall) plus the finished stone face to the West 2 centre, about 22 5/8″ at the aim, 23 1/2″ or less (code maximum 24″); before close-in the electrician tapes both legs from the framing, allows for the finishes (north wall 1/2″ drywall; west wall about 1 3/8″ of backer, bed and stone) and records the finished sum. Owner: West 2 moves to the north wall; both under the stone ledge. Clear of the range sides',code:'CEC 210.52(C)(1) and (C)(3)',start:'West 1 9″; West 2 5 3/4″ east of the bare west studs; both 39 1/2″ up',who:'Electrician, within the range; the heights are set'},
    {box:true,go:4,what:'Range outlet, in the right base',range:'Back wall of the right base (48″ to 66″ north of the step): 50″ to 64″; center 12″ to 20″ up, clear of the drawer slides, reachable with the door open',governs:'Owner: the range plugs in inside the right base; the left base has the gas connection. Range manual (Viking VGCC5304BSS): a 4′ cord (pages 8 and 12) that leaves the range in a band 4 3/8″ high along the floor of the range opening (page 13) and passes into the right base low on its side, so the box sits low, near the range side',start:'52″, 12″ up',who:'Electrician, within the range'},
    {go:4,what:'Cable B cut-over, West 1 to West 2',range:'Level at 39 1/2″ from West 1 through the middle of each stud, round the northwest corner (corner posts drilled centered) to West 2 on the north wall; below the 2×6 stone-ledge blocking (40 1/4″ up; 41″ in the West 1 bay)',governs:'Code: a steel nail plate wherever a hole edge is closer than 1 1/4″ to a stud face; plates stay below the blocking so the cleat screws hit wood. Clear of the gas outlet',code:'CEC 300.4(A)(1)',start:'39 1/2″, the box height',who:'Electrician; the height is set'},
    {go:4,what:'Attic path for the bundle',range:'A diagonal through holes drilled at mid-height in the joists where shorter, or along the joists. Holes at least 2″ from top and bottom, edge 1 1/4″ from the wood edge, 1″ holes for the bundle (3/4″ for one cable), never wider than a third of the joist depth, out of the bearing ends',governs:'SPEC attic limits. No attic box, no splice in the attic',start:'The diagonal, on a straight line marked first',brief:'The diagonal, if shorter',who:'Electrician'},
    {go:4,what:'Range-wall conduit and covered box',range:'One empty metal conduit from the attic down the range wall to a covered metal box behind the range, clear of the gas outlet; left empty with a pull string for potential future 240 V range upgrades',governs:'SPEC: stays empty now; future 240 V range wires pull later as stranded THHN/THWN-2 in conduit all the way, never Romex',start:'Empty 1″ EMT for future 240 V; box low (about 42″ north of the step, 6″ up)',brief:'Empty 1″ EMT (future 240 V); box 42″, 6″ up',who:'Electrician'},
    {go:1,what:'Where circuits 11 to 14 splice in the attic',range:'In a metal junction box above the insulation, reachable from the attic walkway, fastened to a joist side, bonded, sized by box fill',governs:'Code: junction boxes stay reachable without opening a finished surface',code:'CEC 314.29',start:'Now: the common box (11, 12), the bathroom box (13), the laundry box (14), each home run straight into its space',brief:'Now: common, bathroom and laundry boxes',who:'Electrician'}
  ];
  const OWNER=[
    {go:2,what:'Outlet on the north (entry) wall',options:'(a) One outlet midway along the north wall, on circuit 1 or 2. (b) None, where fixed cabinets cover that wall.',same:'Nothing on the fridge wall changes either way. The owner and the electrician settle the spacing rule for that wall.'},
    {go:3,what:'Dishwasher model',options:'A 24″ finished-front dishwasher; model not chosen yet.',same:'Circuit 4 and the left outlet under the sink go in either way.'},
    {go:4,what:'Outlet on the step wall',options:'(a) One outlet near the step corner, on circuit 1 or 2. (b) None, where fixed cabinets cover that wall.',same:'Nothing on the range wall changes. The owner and the electrician agree the outlet spacing there.'}
  ];
  /* Part 5 (kitchen lights) keeps its own rows in go-lights.js; listed here so part 0 and part 8 include them. */
  {const GL=require('./go-lights.js');FIELD.push(...GL.FIELD);OWNER.push(...GL.OWNER);}
  /* The Builder prints each limit with its code section; the plain words alone (governs) are what the Interactive shows. */
  const gov=f=>(f.code?f.governs.replace('Code:','Code ('+f.code+'):'):f.governs)+(f.codeNote||'');
  const fieldTable=(go)=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go).map(f=>[f.what,f.range,gov(f),f.start,f.who]));
  const ownerTable=(go)=>table(['Owner choice, open','The options','Built now either way'],OWNER.filter(o=>o.go===go).map(o=>[o.what,o.options,o.same]));

  const sheetOf=html=>{const m=/Sheet (\d+)<\/span><\/footer>/.exec(html);return m?m[1]:'';};

  /* ---------- Drawings ---------- */
  function shellPts(d){const g=d.room_geometry_in.walls,W=g.south.length_in,H=g.east.length_in,N=g.north.length_in,A=g.west.range_run_length_in;return {W,H,N,A,pts:[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]]};}
  /* Overview plan, north up: the walls by the owner's names, the panel, every kitchen box and the two lights. */
  function overviewPlan(d){
    const {W,H,N,A,pts}=shellPts(d);
    const k=2.55,ox=175,oy=40,X=x=>ox+x*k,Y=y=>oy+y*k;
    let b='<polygon class="shell" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>';
    const sq=(x,y,lab,anchor,dx,dy)=>R(x-5,y-5,10,10,'symbol')+T(x+dx,y+dy,lab,'tag',anchor);
    const dv=id=>dev(d,id);
    b+=sq(X(W),Y(H-dv('E1').station_in),'East 1','start',10,4)+sq(X(W),Y(H-dv('E2').station_in),'East 2','start',10,4)+sq(X(W),Y(H-dv('REF-1').station_in),'Fridge outlet','start',10,4);
    const pc=d.subpanel_dining.kitchen_backside_station_from_se_model_in;
    b+='<rect x="'+(X(W)+1)+'" y="'+(Y(H-27.5))+'" width="9" height="'+(14.5*k)+'" fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"/>';
    b+=T(X(W)-12,Y(H-pc)+4,'Subpanel (back)','tag','end');
    b+=sq(X(W-dv('S1').station_in),Y(H),'South 1','middle',0,24)+sq(X(W-dv('S2').station_in),Y(H),'South 2','middle',0,38)+sq(X(W-dv('DW-GD').station_in),Y(H),'Under sink','middle',0,24);
    const wx=X(W-N);
    for(const [id,lab,dy,anc,dx] of [['W1','West 1',4],['RG-CAB','Range outlet (right base)',4,'start',10]]){const v=dv(id);if(v)b+=sq(wx,Y(A-v.station_in),lab,anc||'end',dx||-10,dy);}
    {const v=dv('W2');if(v)b+=sq(X(W-N+v.station_in),Y(0),'West 2','end',-10,-10);}
    const sw=dv('SW-ENTRY');if(sw)b+=sq(X(W-sw.station_in),Y(0),'Entry dimmers','middle',0,-12);
    /* ceiling lights: the draft layout (positions not fixed; set by the owner once the cabinets are in) */
    for(const v of d.kitchen_devices.filter(v=>v.wall==='ceiling'))b+='<circle cx="'+X(W-v.east_west_x_in)+'" cy="'+Y(H-v.south_north_y_in)+'" r="'+(v.id==='P1'?7:5.5)+'" fill="#fff" stroke="#15766a" stroke-width="2" stroke-dasharray="3 2"/>';
    b+=T(X(W-N/2),Y(H*0.62),'Ceiling lights: draft, not fixed (part 5)','tag');
    b+=T(X(W-N/2),Y(0)-28,'Entry wall (north) and ceiling lights: part 5','datum');
    b+=T(X(W/2),Y(H)+62,'South wall (sink): part 3','datum');
    b+=D.vtxt(X(W)+104,Y(H/2)+60,'Fridge wall (east): part 2','datum');
    b+=D.vtxt(X(W-N)-170,Y(A/2),'West range wall: part 4','datum');
    b+=T(X(W)+6,Y(H)+18,'SE corner','datum','start');
    b+=T(X(W-N/2),Y(H*0.36),'Kitchen','room');
    b+=T(40,Y(0)+4,'N','label')+L(40,Y(0)+12,40,Y(0)+46,'arrow')+'<path d="M35 '+(Y(0)+20)+' L40 '+(Y(0)+11)+' L45 '+(Y(0)+20)+'" class="arrow"/>';
    return svg(720,Y(H)+72,'Kitchen floor plan, north up, with every kitchen box and the draft ceiling light spots',b);
  }
  function floorSection(){
    let b='';const x0=20,w=260;
    b+='<rect x="'+x0+'" y="100" width="'+w+'" height="30" fill="#fff" stroke="#69817b" stroke-dasharray="5 3"/>';
    b+=R(x0,130,w,30,'cab');
    b+=T(x0+w+12,119,'Finished floor, to come','small','start')+T(x0+w+12,149,'Subfloor, bare wood now','small','start');
    b+=L(x0+40,20,x0+40,100,'dim')+L(x0+30,20,x0+50,20,'dim');
    b+=L(x0+180,20,x0+180,130,'dim')+L(x0+170,20,x0+190,20,'dim');
    b+=T(x0+48,60,'Plan height','small','start')+T(x0+188,60,'You mark','small','start')+T(x0+188,76,'plan height + t','small','start');
    b+=T(x0+w+12,176,'t, about ¾″: the difference','small','start');
    return svg(470,195,'Section through the floor: plan heights are above the finished floor',b);
  }
  /* Plan view of one segment: only that segment's runs, drawn as lanes beside the wall. */
  function segPlan(d,seg){
    const {W,H,N,A,pts}=shellPts(d);
    const k=3.6,ox=48,oy=30,X=x=>ox+x*k,Y=y=>oy+y*k;
    let b='<polygon class="shell" points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>',lab='';
    const pc=d.subpanel_dining.kitchen_backside_station_from_se_model_in,E=s=>Y(H-s),S=s=>X(W-s);
    const ex=lane=>X(W)-9-lane*7,sy=lane=>Y(H)-9-lane*7;
    b+='<rect x="'+(X(W)+1)+'" y="'+E(27.5)+'" width="9" height="'+(14.5*k)+'" fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"/>';
    const st=id=>dev(d,id).station_in;
    const sq=(x,y)=>R(x-5,y-5,10,10,'symbol');
    if(seg===2){
      b+=P([[X(W),E(pc)],[ex(0),E(pc)],[ex(0),E(st('REF-1'))],[X(W),E(st('REF-1'))]],CABLE);
      b+=P([[X(W),E(pc)],[ex(1),E(pc)],[ex(1),E(st('E1'))],[X(W),E(st('E1'))]],CABLE);
      b+=P([[X(W),E(st('E1'))+4],[ex(2),E(st('E1'))+4],[ex(2),E(st('E2'))],[X(W),E(st('E2'))]],CABLE);
      b+=sq(X(W),E(st('E1')))+sq(X(W),E(st('E2')))+sq(X(W),E(st('REF-1')));
      lab+=T(X(W)+12,E(st('E1'))+4,'East 1 · #1','tag','start')+T(X(W)+12,E(st('E2'))+4,'East 2 · #1','tag','start')+T(X(W)+12,E(st('REF-1'))+4,'Fridge · #3','tag','start');
      lab+=T(ex(2)-12,E(pc)-4,'Subpanel: cables','tag','end')+T(ex(2)-12,E(pc)+10,'leave side knockouts','tag','end');
      lab+=T(ex(2)-12,E(60),'#1 and #3 in their','tag','end')+T(ex(2)-12,E(60)+14,'own holes, 24″ to 34″ up','tag','end');
      lab+=T(X(W/2),Y(H)+22,'South wall (sink): part 3','small');
    }else{
      const s1=st('S1'),s2=st('S2'),sk=st('DW-GD');
      for(const [lane,end] of [[0,s2],[1,sk],[2,sk]])b+=P([[X(W),E(pc)],[ex(lane),E(pc)],[ex(lane),sy(lane)],[S(end),sy(lane)],[S(end),Y(H)]],CABLE);
      b+=L(S(s1),sy(0),S(s1),Y(H),'floor');
      b+=sq(S(s1),Y(H))+sq(S(s2),Y(H))+sq(S(sk),Y(H));
      lab+=T(ex(2)-12,E(pc)-4,'Subpanel: CTR 2, DW,','tag','end')+T(ex(2)-12,E(pc)+10,'DISP out south side','tag','end');
      lab+=T(S(s1),Y(H)+20,'South 1','tag')+T(S(s1),Y(H)+34,'#2 cable A','tag');
      lab+=T(S(s2),Y(H)+20,'South 2','tag')+T(S(s2),Y(H)+34,'#2 cable A','tag');
      lab+=T(S(sk),Y(H)+20,'Under sink','tag')+T(S(sk),Y(H)+34,'#4 and #5','tag');
      lab+=T(ex(2)-12,E(60),'30″ row from the panel','tag','end')+T(ex(2)-12,E(60)+14,'south to the corner','tag','end');
      lab+=T(S(102),sy(2)-14,'30″ route: behind cover-wall studs or centered stud holes','tag');
      lab+=D.vtxt(X(W)+22,E(80),'Fridge wall: part 2');
    }
    lab+=T(X(W)+12,Y(H)+20,'SE corner','datum','start');
    lab+=T(X(W-N/2),Y(H*0.3),'Kitchen','room');
    lab+=D.vtxt(X(W-N)-12,Y(A/2),'West range wall: part 4');
    return svg(720,Y(H)+52,seg===2?'Plan of part 2: CTR 1 and REF from the panel side knockouts along the fridge wall':'Plan of part 3: CTR 2 (sink), DW and DISP from the south-side knockouts along the 30 inch south-wall route',b+lab);
  }
  /* Run picture: one line per cable, each box in order. */
  function runPicture(rows,noteLines,label){
    let b='';const y0=40,dy=56,px=20;
    b+=R(px,y0-14,112,dy*rows.length-14,'cab')+T(px+56,y0+dy*rows.length/2-18,'Subpanel','label');
    rows.forEach(([name,boxes,later],i)=>{
      const y=y0+i*dy+8;let x=132;const st=later?CABLE2:CABLE;
      boxes.forEach(([bn,where],j)=>{
        const bx=300+j*190;b+=P([[x,y],[bx,y]],st);
        b+=R(bx,y-18,150,36,later?'opening':'cab')+T(bx+75,y-2,bn,'tag')+T(bx+75,y+12,where,'tiny');x=bx+150;
      });
      b+=T(146,y-6,name,'tag','start');
    });
    if(noteLines)b+=M(20,y0+dy*rows.length+18,noteLines,'small','start');
    return svg(720,y0+dy*rows.length+(noteLines?20+noteLines.length*14:10),label,b);
  }
  /* Circuit 2 splits inside the Subpanel: one breaker, one pigtail, two cables. */
  function splitPicture(view){
    let b='',lab='';const UP=view==='south'?GREY:view==='range'?CABLE:CABLE2,UPB=view==='south'?GREY:CABLE,AC=view==='range'?GREY:CABLE;
    b+=R(220,90,200,130,'cab');
    const brk=(x,n)=>R(x,110,30,22,'shell','')+T(x+15,125,n,'tag');
    b+='<rect x="235" y="110" width="50" height="22" fill="#fffefa" stroke="#1d4945" stroke-width="2"/>'+T(260,125,'2','tag');
    b+=brk(300,'6')+brk(340,'7');
    b+='<rect x="300" y="175" width="30" height="18" fill="#f3e9c8" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+=P([[260,132],[260,180],[300,180]],'fill="none" stroke="#9f482b" stroke-width="2.4"');
    /* 6, 7 and cable B leave the panel top together at its north edge (right, seen from the dining room), tight to the stud */
    b+=P([[315,110],[315,100],[396,100],[396,30]],UP)+P([[355,110],[355,104],[404,104],[404,30]],UP);
    b+=P([[330,184],[412,184],[412,30]],UPB);
    /* Cable A exits lower south-side (left) knockout with listed connector; 80 A feeder enters high south-side knockout; bottom branch cables stay */
    b+='<path d="M 145 110 L 220 110" fill="none" stroke="#35524d" stroke-width="8"/><path d="M 145 110 L 220 110" fill="none" stroke="#f9fbfa" stroke-width="4.5"/>';
    b+='<rect x="215" y="191" width="10" height="10" rx="2" fill="#fffefa" stroke="#15766a" stroke-width="1.6"/>';
    b+=P([[300,188],[250,188],[250,196],[196,196],[196,256],[700,256]],AC);
    b+=R(600,248,20,16,'symbol')+R(670,248,20,16,'symbol');
    lab+=T(424,36,'Up to the range wall with 6 and 7','label','start');
    lab+=T(424,54,view==='south'?'Cable B: part 4':view==='range'?'Cable B, 6 and 7: this part':'Cable B, 6, 7: part 4','small','start');
    lab+=T(424,72,'Top north knockout (snap-on connector),','small','start')+T(424,86,'stapled up north stud to attic','small','start');
    lab+=T(140,104,'80 A feeder · 1″ EMT (south)','tiny','end');
    lab+=T(320,234,'Bottom KOs: existing branch cables stay (listed connectors)','tiny','middle');
    lab+=T(212,248,'Out lower south-side knockout to 30″ sink-wall route','label','start');
    lab+=T(212,274,view==='range'?'Cable A: part 3':'Cable A (with #4 & #5), 30″ sink-wall route','small','start');
    lab+=T(610,280,'South 1','tag')+T(680,280,'South 2','tag');
    lab+=L(235,121,206,121,'leader')+T(202,125,'Breaker 2, 20 A: both cables','small','end');
    lab+=T(202,145,'Breakers 6 and 7: their own cables','small','end');
    lab+=T(202,167,'Subpanel (electrician only)','label','end');
    lab+=L(300,182,186,182,'leader')+T(182,185,'Cable A & B splice','small','end');
    lab+=T(226,104,'SOUTH (left)','tiny','start')+T(414,104,'NORTH (right)','tiny','end');
    lab+=T(320,16,'Subpanel from dining · (from the kitchen: north = left)','tiny','middle');
    return svg(720,288,'Circuit 2 splits inside the Subpanel: cable A out lower south-side knockout to south wall, cable B up top-north knockout with circuits 6 and 7, 80 A feeder at high south-side knockout',b+lab);
  }
  /* Fridge wall, facing east (SE corner on the right): bands where each box can move, the runs for circuits 1 and 3.
     5 drawing units per inch, equal x and y. */
  function eastZones(d){
    const g=d.room_geometry_in,w=g.walls.east,Lw=w.length_in,C=g.counter_height_aff,k=5,ox=50,top=60,oy=34;
    const X=s=>ox+(Lw-s)*k,Y=h=>oy+(top-h)*k;
    const z=id=>w.zones_from_se_north_in.find(v=>v.id===id);
    const box=(s0,s1,h0,h1,cl,extra='')=>'<rect x="'+X(s1)+'" y="'+Y(h1)+'" width="'+(s1-s0)*k+'" height="'+(h1-h0)*k+'"'+(cl?' class="'+cl+'"':'')+extra+'/>';
    let b='<rect x="'+X(Lw)+'" y="'+Y(top)+'" width="'+Lw*k+'" height="'+top*k+'" class="shell"/>',lab='';
    b+=box(0,36,0,C,'cab')+box(36,54,0,C,'cab');
    const fr=z('app-fridge');b+=box(fr.start_in,fr.end_in,0,Math.min(fr.height_in,top),'appliance');
    const ho=z('east-hall-open');b+=box(ho.start_in,ho.end_in,0,Math.min(79,top),'opening');
    b+=box(0,54,55.125,top,'',' fill="none" stroke="#74928b" stroke-dasharray="5 3"');
    const ez=w.exclusion_zones[0];b+=box(ez.s_from_se_start_in,ez.s_from_se_end_in,ez.aff_bottom_in,top,'',' fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"');
    /* low band for REF (24-28 in) and Part 3 row (30 in) */
    b+=box(0,82,24,32,'',' fill="#f1e6c6" opacity=".75"');
    b+=L(X(54),Y(C),X(0),Y(C),'floor');
    const zone=(s0,s1,h0,h1)=>box(s0,s1,h0,h1,'',' fill="#bfe6d6" stroke="#15766a" stroke-width="1"');
    const EH=d.kitchen_devices.find(v=>v.id==='E1').aff_in;
    b+=zone(4,18,EH-1.5,EH+1.5)+zone(30,52,EH-1.5,EH+1.5)+zone(68,79,10.5,13.5);
    /* the 30 in row belongs to part 3: grey (from south-side knockouts at 13 in, dropping clear of East 1 to 30 in) */
    b+=P([[X(13),Y(55)],[X(6),Y(55)],[X(6),Y(30)],[X(0),Y(30)]],GREY);
    /* CTR 1: lower north exit, outside the strip, then across below the enclosure. */
    b+=P(eastCounterPath(ez,10,EH).map(([s,h])=>[X(s),Y(h)]),CABLE);
    b+=P([[X(10),Y(EH)],[X(45),Y(EH)]],CABLE);
    /* REF (#3): out lower north-side knockout (27.5 in) down to 24 in, level north to 78 in, straight down to 12 in */
    b+=P([[X(27.5),Y(56)],[X(29.5),Y(56)],[X(29.5),Y(24)],[X(78),Y(24)],[X(78),Y(12)]],CABLE);
    b+=R(X(10)-7,Y(EH)-4,14,8,'symbol')+R(X(45)-7,Y(EH)-4,14,8,'symbol')+R(X(78)-4,Y(12)-7,8,14,'symbol');
    lab+=T(X(9),Y(EH+5.8),'East 1','tag','middle')+T(X(45),Y(EH+5.8),'East 2','tag')+M(X(75),Y(16.5),['Fridge outlet,','12″ up'],'tag','end',13);
    lab+=T(X(31),Y(EH)-12,'E1 to E2 · '+inch(EH),'tag')+T(X(39),Y(34)+16,'#1 home run · 34″','tag')+T(X(61),Y(24)-5,'REF, 24″','tag');
    lab+=M(X(5),Y(30)+14,['30″ row,','part 3'],'tiny');
    lab+=M(X(20.25),Y(57.6),['Panel:','no screws'],'tiny','middle',11);
    lab+=T(X(44),Y(56.6),'Upper cabinet','tiny');
    lab+=T(X(18),Y(14),'Corner base','tiny')+M(X(45),Y(18),['Drawer','base'],'tiny')+T(X(68),Y(40),'Fridge space','tiny')+M(X(111.25),Y(50),['Hall','opening'],'tiny');
    lab+=T(X(0),Y(top)-10,'SOUTH · SE corner (0″)','datum','end')+T(X(Lw),Y(top)-10,'NORTH · left','datum','start')+T(X(Lw/2),Y(top)-10,'(from the kitchen: north = left)','small','middle');
    for(const h of [12,24,30,34,EH,53]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    const cy=Y(0)+18;
    const bar=(s0,s1,yy,text)=>'<rect x="'+X(s1)+'" y="'+(yy-5)+'" width="'+(s1-s0)*k+'" height="7" fill="#7cc4ad"/>'+T(X(s1)-5,yy+3,text,'tiny','end');
    b+=bar(0,34,cy,'East 1 reaches 34″');b+=bar(21,54,cy+16,'East 2 reaches the fridge space');
    const sy=cy+44;b+=L(X(Lw),sy,X(0),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*14,inch(s),'tiny');};
    [0,13,27.5,45,54,78,96.5].forEach(s=>tick(s,0));[4,18,30,36,52,68,82].forEach(s=>tick(s,1));
    return svg(720,sy+40,'Fridge wall facing east: where each box and run can move',b+lab);
  }
  /* One stud hole on the stud's side face. 40 units per inch. */
  function holeDetail(){
    const k=40,ox=90,oy=40,depth=3.5,X=x=>ox+x*k;let b='';
    b+='<rect x="'+X(0)+'" y="'+oy+'" width="'+depth*k+'" height="200" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+='<circle cx="'+X(depth/2)+'" cy="'+(oy+100)+'" r="'+(0.5*k)+'" fill="#fffefa" stroke="#15766a" stroke-width="2"/>';
    b+=L(X(0),oy+215,X(depth/2-0.5),oy+215,'dim')+L(X(0),oy+208,X(0),oy+222,'dim')+L(X(depth/2-0.5),oy+208,X(depth/2-0.5),oy+222,'dim');
    b+=T(X(0.62),oy+236,'1 1/4″','tiny');
    b+=L(X(depth/2+0.5),oy+215,X(depth),oy+215,'dim')+L(X(depth),oy+208,X(depth),oy+222,'dim')+L(X(depth/2+0.5),oy+208,X(depth/2+0.5),oy+222,'dim');
    b+=T(X(2.88),oy+236,'1 1/4″','tiny');
    b+=T(X(0)-8,oy+104,'Room face','tiny','end')+T(X(depth)+8,oy+104,'Back face','tiny','start');
    b+=L(X(depth/2)+22,oy+82,X(depth)+46,oy+40,'leader')+M(X(depth)+50,oy+30,['1″ hole in the middle:','1 1/4″ left each side','on a 3 1/2″ stud'],'small','start');
    b+=M(X(depth)+50,oy+150,['Closer than 1 1/4″ to a face:','a 1/16″ steel nail plate','on that face'],'small','start');
    b+=T(X(depth/2),oy-14,'Stud, 3 1/2″ to 4″ deep','small');
    return svg(470,oy+250,'One stud hole: centered, at least 1 1/4 inches from each face',b);
  }
  /* One stud hole, narrow, to sit in a text column. 32 units per inch. */
  function holeNarrow(){
    const k=24,ox=14,oy=30,depth=3.5,X=x=>ox+x*k;let b='';
    b+='<rect x="'+X(0)+'" y="'+oy+'" width="'+depth*k+'" height="110" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+='<circle cx="'+X(depth/2)+'" cy="'+(oy+55)+'" r="'+(0.5*k)+'" fill="#fffefa" stroke="#15766a" stroke-width="2"/>';
    b+=L(X(0),oy+124,X(depth/2-0.5),oy+124,'dim')+L(X(0),oy+118,X(0),oy+130,'dim')+L(X(depth/2-0.5),oy+118,X(depth/2-0.5),oy+130,'dim');
    b+=L(X(depth/2+0.5),oy+124,X(depth),oy+124,'dim')+L(X(depth),oy+118,X(depth),oy+130,'dim')+L(X(depth/2+0.5),oy+118,X(depth/2+0.5),oy+130,'dim');
    b+=T(X(0.62),oy+146,'1 1/4″','tiny')+T(X(2.88),oy+146,'1 1/4″','tiny');
    b+=T(X(depth/2),oy-12,'Stud, 3 1/2″','small');
    b+=M(X(depth)+8,oy+20,['1″ hole,','centered'],'small','start');
    b+=M(X(depth)+8,oy+70,['Closer than','1 1/4″: a','1/16″ steel','nail plate'],'small','start');
    return svg(200,oy+156,'One stud hole: centered, at least 1 1/4 inches from each face',b);
  }
  /* South wall, outlet zones, facing south (SE corner on the left). Equal X/Y scale (4.8 px/in). */
  function sinkZones(d){
    const g=d.room_geometry_in,w=g.walls.south,C=g.counter_height_aff,k=4.7,ox=108,top=64,oy=26;
    const X=s=>ox+s*k,Y=h=>oy+(top-h)*k;
    const f=id=>w.wall_features_from_se_west_in.find(v=>v.id===id),z=id=>w.zones_from_se_west_in.find(v=>v.id===id);
    const win=f('south-window'),door=f('rear-door'),pie=f('pie-safe-niche'),pipe=f('foam-pipe');
    const s1=dev(d,'S1'),s2=dev(d,'S2'),sk=dev(d,'DW-GD'),e1=dev(d,'E1');
    let b='<defs><pattern id="dwhatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#f3f5f4"/><line x1="0" y1="0" x2="0" y2="8" stroke="#c8d4d0" stroke-width="2"/></pattern></defs>',lab='';
    b+=R(X(0),Y(top),126*k,top*k,'shell');
    for(const [id,name] of [['cab-s-corner','Corner base'],['cab-s-trash','15″ base'],['cab-s-dw','Dishwasher'],['cab-s-sink','Sink base'],['cab-s-filler','']]){
      const v=z(id);
      if(id==='cab-s-dw')b+='<rect x="'+X(v.start_in)+'" y="'+Y(C)+'" width="'+(v.end_in-v.start_in)*k+'" height="'+C*k+'" fill="url(#dwhatch)" stroke="#74928b" stroke-width="1.2"/>';
      else b+=R(X(v.start_in),Y(C),(v.end_in-v.start_in)*k,C*k,'cab');
      if(name)lab+=T(id==='cab-s-corner'?X(11):X((v.start_in+v.end_in)/2),Y(4.5),name,'tiny');
    }
    const dwz=z('cab-s-dw'),skz=z('cab-s-sink'),SC=skz.center_in;
    lab+=T(X((dwz.start_in+dwz.end_in)/2),Y(14),'No boxes behind','tiny');
    b+=R(X(win.start_in),Y(top),(win.end_in-win.start_in)*k,(top-win.sill_aff_in)*k,'opening');
    lab+=M(X(win.center_in),Y(59.5),['Window (73″–107″):','no outlet fits below'],'tiny');
    b+='<rect x="'+X(108)+'" y="'+Y(top)+'" width="'+(door.start_in-108)*k+'" height="'+top*k+'" fill="#f6e2d6" stroke="#9f482b" stroke-dasharray="4 3"/>';
    lab+=D.vtxt(X(112.2)+4,Y(top/2),'Door casing to come','tiny');
    b+=R(X(door.start_in),Y(top),(126-door.start_in)*k,top*k,'opening');
    lab+=M(X(121.2),Y(54),['Rear','door'],'tiny');
    const p0=pie.photo_scaled_start_in,p1=pie.photo_scaled_end_in;
    b+='<rect x="'+X(p0)+'" y="'+Y(top)+'" width="'+(p1-p0)*k+'" height="'+(top-pie.aff_bottom_model_in)*k+'" fill="#eef4ee" stroke="#567881" stroke-dasharray="6 4"/>';
    lab+=M(X((p0+p1)/2),Y(60.5),['New 2×4 cover wall (26″–59″):','empty rear cavity behind studs'],'tiny');
    b+=P([[X(pipe.station_in),Y(top)],[X(pipe.station_in),Y(0)]],'fill="none" stroke="#b8642f" stroke-width="3.6" opacity=".85" stroke-dasharray="8 4"');
    lab+=M(X(pipe.station_in)-5,Y(50.5),['Pipe ~20″:','identify first'],'tiny','end');
    b+=L(X(0),Y(C),X(108),Y(C),'floor');
    b+='<line x1="'+X(0)+'" x2="'+X(72)+'" y1="'+Y(C+20)+'" y2="'+Y(C+20)+'" stroke="#932f26" stroke-width="1" stroke-dasharray="3 3"/>';
    lab+=T(X(1.5),Y(C+20)-4,'56″ code top','tiny','start');
    /* Sink drain at the sink-base centre (follows the cabinet order; confirm when the cabinets are set), 18" AFF */
    b+='<circle cx="'+X(SC)+'" cy="'+Y(18)+'" r="5.8" fill="#fffefa" stroke="#567881" stroke-width="1.8"/>';
    lab+=T(X(SC),Y(12.2),inch(SC)+' drain*','tiny');
    /* Allowed green adjustment bands */
    const zone=(a,z0,h0,h1)=>'<rect x="'+X(a)+'" y="'+Y(h1)+'" width="'+(z0-a)*k+'" height="'+(h1-h0)*k+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1.1"/>';
    b+=zone(27,38,s1.aff_in-1.5,s1.aff_in+1.5)+zone(48,58,s2.aff_in-1.5,s2.aff_in+1.5)+zone(78.5,80,14,20);
    /* Incoming callout at SE 0" corner from East-wall Subpanel bay + 3 cables along 30" route */
    b+=P([[16,Y(30)],[X(0),Y(30)]],'fill="none" stroke="#15766a" stroke-width="3.2"');
    b+='<polygon points="'+(X(0)-2)+','+Y(30)+' '+(X(0)-9)+','+(Y(30)-4)+' '+(X(0)-9)+','+(Y(30)+4)+'" fill="#15766a"/>';
    lab+=M(48,Y(30)+14,['From East','Subpanel bay','(36″ coils)'],'tiny','middle',11);
    b+=P([[X(0),Y(30)],[X(sk.station_in),Y(30)],[X(sk.station_in),Y(sk.aff_in)+6]],CABLE);
    b+=P([[X(s1.station_in),Y(30)],[X(s1.station_in),Y(s1.aff_in)]],CABLE)+P([[X(s1.station_in)+4,Y(s1.aff_in)],[X(s1.station_in)+4,Y(30)],[X(s2.station_in),Y(30)],[X(s2.station_in),Y(s2.aff_in)]],CABLE);
    b+='<rect x="'+X(36)+'" y="'+(Y(30)+3)+'" width="126" height="15" rx="3" fill="#fffefa" fill-opacity="0.92"/>';
    lab+=T(X(49.5),Y(30)+14,'30″ route: 2A, #4, #5','tag');
    const spot=(s,h)=>R(X(s)-7,Y(h)-4,14,8,'symbol');
    b+=spot(s1.station_in,s1.aff_in)+spot(s2.station_in,s2.aff_in)+R(X(sk.station_in)-6,Y(sk.aff_in)-6,12,12,'symbol');
    lab+=T(X(s1.station_in),Y(s1.aff_in+4)-6,'South 1 (30″)','tag')+T(X(s2.station_in),Y(s2.aff_in+4)-6,'South 2 (55″)','tag');
    /* 2-gang label to the right of the drop line, inside the sink base */
    lab+=M(X(sk.station_in)+5,Y(31.5),['2-gang ('+inch(sk.station_in)+', '+inch(sk.aff_in)+'):','#4 left · #5 right'],'tiny','start',11.5);
    for(const h of [15,36,s1.aff_in,56]){b+=L(ox-7,Y(h),ox,Y(h),'dim');lab+=T(ox-10,Y(h)+4,inch(h),'tiny','end');}
    b+=L(ox-7,Y(30),ox,Y(30),'dim');lab+=T(ox-10,Y(30)-5,'30″','tiny','end');
    lab+=T(X(0),Y(top)-9,'SE corner (0″)','datum','start')+T(X(126),Y(top)-9,'West','datum','end');
    const cy=Y(0)+16;
    const bar=(a,z0,yy,text)=>'<rect x="'+X(a)+'" y="'+(yy-5)+'" width="'+(z0-a)*k+'" height="6" fill="#7cc4ad"/>'+T(X(z0)+5,yy+2,text,'tiny','start');
    b+=bar(0,24-e1.station_in,cy,'East 1 wrap (40″ around corner with South 1, 48″ max)');
    b+=bar(s1.station_in-24,s1.station_in+24,cy+13,'South 1 coverage (24″ each way)');
    b+=bar(s2.station_in-24,skz.start_in,cy+26,'South 2 coverage (to '+inch(skz.start_in)+')');
    const sy=cy+46;b+=L(X(0),sy,X(126),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+14+row*13,inch(s),'tiny');};
    [0,26,51,59,sk.station_in,108].forEach(s=>tick(s,0));[20,30,55,75,SC].forEach(s=>tick(s,1));
    lab+=T(X(126),sy+40,'* Sink centre '+inch(SC)+': follows the cabinet order; confirm when the cabinets are set','tiny','end');
    return svg(720,sy+48,'South sink wall elevation from inside the kitchen (equal scale): 30 inch route from East Subpanel bay, South 1 at 30 in, South 2 at 55 in, and the under-sink 2-gang at '+num(sk.station_in)+' in, east of the drain at the sink centre ('+num(SC)+' in, following the cabinet order)',b+lab);
  }
  /* Annotated real site framing photo of the Unit 4 south sink wall (compact panoramic crop for Sheet 10). */
  function sinkPhoto(){
    const W=720,H=268;
    let b='<defs><clipPath id="sinkphclip"><rect x="0" y="0" width="'+W+'" height="'+H+'" rx="6"/></clipPath></defs>';
    b+='<g clip-path="url(#sinkphclip)"><image href="'+PH.sinkWall.uri+'" x="0" y="-62" width="'+W+'" height="392" preserveAspectRatio="xMidYMid slice"/></g>';
    b+='<rect x="0.8" y="0.8" width="'+(W-1.6)+'" height="'+(H-1.6)+'" rx="6" fill="none" stroke="#1d4945" stroke-width="1.4"/>';
    const tag=(x,y,w,lines)=>{const h=10+lines.length*15;
      return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="4" fill="#fffefa" fill-opacity="0.94" stroke="#1d4945" stroke-width="1.5"/>'+
        lines.map((s,i)=>T(x+9,y+15+i*15,s,'tiny','start')).join('');};
    b+=tag(14,214,208,['1. ~20″ pipe: identify first,','keep 30″ route clear']);
    b+=tag(152,12,242,['2. New 2×4 cover wall (26″–59″):','empty rear cavity behind wood studs']);
    b+=tag(428,12,276,['3. South 1 (30″) and South 2 (55″):','horizontal on new 2×4 blocking at 42″ up']);
    b+=tag(418,214,286,['4. Sink drain moves with the 33″ sink base:','2-gang box east of it at 78 1/2″–80″, 15″ up']);
    return svg(W,H,'Unit 4 south sink wall site framing photo showing 20 inch pipe, new 2x4 cover-wall studs with empty rear cavity, blocking zone, and sink drain',b);
  }
  /* Three-panel Sink Wall engineering detail: A) Top-down cover-wall cavity section; B) Solid-stud hole chart & nail plate; C) Box wiring (#2A LINE-only & 2-gang separate neutrals). */
  function sinkEngineeringSvg(){
    let b='',lab='';
    /* Panel A (top full-width): Top-down plan section from SE corner across 26"-59" cover wall to 76" under-sink box */
    b+='<rect x="4" y="4" width="712" height="156" rx="5" fill="#f7faf8" stroke="#9ab0aa" stroke-width="1.3"/>';
    lab+=T(16,21,'A. Top-down section at 30″ up: SE corner, new 2×4 cover-wall cavity (26″–59″), and solid studs','label','start');
    /* Old backing / exterior south wall */
    lab+=T(382,38,'Existing exterior / backing wall','tiny');
    b+='<rect x="52" y="43" width="646" height="9" fill="#8c9c98" stroke="#5b6b68" stroke-width="1"/>';
    /* East wall stub on left (SE 0" corner) */
    b+='<rect x="42" y="43" width="10" height="90" fill="#8c9c98" stroke="#5b6b68" stroke-width="1"/>';
    lab+=D.vtxt(26,90,'East wall','tiny');
    /* Rear empty cavity (x=226..496 = 26"..59") */
    b+='<rect x="226" y="52" width="270" height="44" fill="#eef4ee" stroke="#567881" stroke-width="1" stroke-dasharray="4 3"/>';
    b+='<circle cx="272" cy="71" r="10.5" fill="#fad2cf" stroke="#b53324" stroke-width="1.5"/>';
    b+='<circle cx="334" cy="71" r="10.5" fill="#fad2cf" stroke="#b53324" stroke-width="1.5"/>';
    lab+=T(354,68,'Dead metal flues:','tiny','start')+T(354,81,'keep cables off metal','tiny','start');
    /* ~20" pipe */
    b+='<circle cx="184" cy="73" r="7.5" fill="#f6e2d6" stroke="#b8642f" stroke-width="1.8"/>';
    lab+=T(184,61,'~20″ pipe','tiny');
    /* Solid studs left (0"-26") & right (59"-76") */
    for(const sx of [62,130,530,608]){
      b+='<rect x="'+sx+'" y="52" width="18" height="72" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"/>';
      b+='<circle cx="'+(sx+9)+'" cy="92" r="5" fill="#fffefa" stroke="#15766a" stroke-width="1.6"/>';
      b+='<rect x="'+(sx-1)+'" y="123" width="20" height="3.5" fill="#4f5b60"/>';
    }
    lab+=T(105,70,'Solid studs:','tiny')+T(105,82,'1″ hole + plate','tiny');
    /* New 2x4 cover-wall wood studs (3.5" deep, y=96..124) with cables stapled to BACK (y=92) */
    for(const sx of [240,322,404,478]){
      b+='<rect x="'+sx+'" y="96" width="18" height="28" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.3"/>';
      b+='<rect x="'+(sx+2)+'" y="89" width="14" height="5" rx="1" fill="#1d4945"/>';
    }
    /* Continuous 3-cable bundle at 30" AFF */
    b+='<path d="M 48 39 L 48 92 L 664 92 L 664 108" fill="none" stroke="#f2c418" stroke-width="4.2" stroke-linejoin="round"/>';
    b+='<path d="M 48 39 L 48 92 L 664 92 L 664 108" fill="none" stroke="#15766a" stroke-width="1.6" stroke-dasharray="6 4"/>';
    /* Under-sink 2-gang box at x=650 */
    b+='<rect x="650" y="104" width="28" height="20" fill="#fffefa" stroke="#15766a" stroke-width="2"/>';
    lab+=T(664,84,'Under-sink 2-gang','tiny','end');
    /* Kitchen 1/2" drywall face across front (y=124..131) */
    b+='<rect x="52" y="124" width="646" height="7" fill="#dadce0" stroke="#7f8c89" stroke-width="1"/>';
    b+='<rect x="224" y="101" width="276" height="15" rx="2" fill="#fffefa" fill-opacity="0.88"/>';
    lab+=T(362,112,'Staple cables to BACK of new 3 1/2″ wood studs (0 holes)','tag');
    lab+=T(132,149,'1/16″ nail plates on solid studs','tiny')+T(375,149,'Kitchen 1/2″ drywall face','tiny')+T(604,149,'Corner post: see Drilling Manual','tiny');

    /* Panel B (bottom-left): Solid-stud cross-section, 1/16" nail plate & 1/2/3-cable hole chart */
    b+='<rect x="4" y="168" width="348" height="176" rx="5" fill="#fffefa" stroke="#9ab0aa" stroke-width="1.3"/>';
    lab+=T(16,186,'B. Solid studs: stubby auger holes and plate','label','start');
    /* Stud cross-section */
    b+='<rect x="18" y="204" width="68" height="88" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+='<circle cx="52" cy="248" r="13" fill="#fffefa" stroke="#15766a" stroke-width="2.2"/>';
    lab+=T(52,252,'1″','tag')+T(52,199,'3 1/2″ stud','tiny');
    /* Hammer-on pronged nail plate on kitchen face (right side of stud) */
    b+='<rect x="86" y="224" width="5" height="48" fill="#4f5b60"/>';
    b+=L(78,229,86,229,'floor')+L(78,267,86,267,'floor');
    b+=L(18,304,39,304,'dim')+L(65,304,86,304,'dim');
    lab+=T(28,318,'1 1/4″','tiny')+T(76,318,'1 1/4″','tiny');
    lab+=T(98,214,'1/16″ steel plate:','tag','start')+T(98,228,'hammer prongs','tiny','start')+T(98,241,'flat on stud face','tiny','start')+T(98,254,'(no screws; no','tiny','start')+T(98,267,'caulk sideways)','tiny','start');
    /* 1 / 2 / 3 cable hole circles on right side of Panel B */
    b+='<line x1="204" y1="196" x2="204" y2="332" stroke="#d5e0dc" stroke-width="1"/>';
    b+='<circle cx="222" cy="214" r="8" fill="#fffefa" stroke="#15766a" stroke-width="1.8"/><circle cx="222" cy="214" r="3.2" fill="#f2c418" stroke="#7a5a10" stroke-width="1"/>';
    lab+=T(238,218,'1 cable: 3/4″','small','start');
    b+='<circle cx="222" cy="254" r="10" fill="#fffefa" stroke="#15766a" stroke-width="1.8"/><circle cx="218.5" cy="254" r="3.1" fill="#f2c418" stroke="#7a5a10" stroke-width="1"/><circle cx="225.5" cy="254" r="3.1" fill="#f2c418" stroke="#7a5a10" stroke-width="1"/>';
    lab+=T(238,258,'2 cables: 7/8″–1″','small','start');
    b+='<circle cx="222" cy="298" r="11.5" fill="#fffefa" stroke="#15766a" stroke-width="2"/><circle cx="218" cy="300" r="3" fill="#f2c418" stroke="#7a5a10" stroke-width="1"/><circle cx="226" cy="300" r="3" fill="#f2c418" stroke="#7a5a10" stroke-width="1"/><circle cx="222" cy="293.5" r="2.8" fill="#ffffff" stroke="#4f5f5c" stroke-width="1"/>';
    lab+=T(238,296,'3 max: 1″ hole','small','start')+T(238,311,'(2A + #4 + #5)','tiny','start');

    /* Panel C (bottom-right): Box connections (South 1/2 LINE-only & Under-sink 2-gang separate circuits) */
    b+='<rect x="364" y="168" width="352" height="176" rx="5" fill="#fffefa" stroke="#9ab0aa" stroke-width="1.3"/>';
    lab+=T(376,186,'C. Box wiring: LINE-only and 2-gang split','label','start');
    /* Top sub-box: South 1 -> South 2 */
    b+='<rect x="374" y="196" width="332" height="60" rx="4" fill="#f7faf8" stroke="#bfd0cc" stroke-width="1"/>';
    b+=R(382,212,52,28,'symbol')+R(486,212,52,28,'symbol');
    lab+=T(408,229,'South 1','tag')+T(512,229,'South 2','tag');
    b+=P([[434,226],[486,226]],CABLE);
    lab+=T(460,219,'2A 12/2','tiny');
    lab+=T(548,213,'Wago 221 pigtails','tiny','start')+T(548,226,'to LINE only','tiny','start')+T(548,239,'(tape LOAD screws)','tiny','start');
    /* Bottom sub-box: Under-sink deep 2-gang (32+ cu in) */
    b+='<rect x="374" y="264" width="332" height="72" rx="4" fill="#f7faf8" stroke="#bfd0cc" stroke-width="1"/>';
    b+='<rect x="382" y="274" width="104" height="50" rx="3" fill="#fffefa" stroke="#1d4945" stroke-width="1.8"/>';
    b+='<rect x="388" y="282" width="42" height="34" fill="#fff3c4" stroke="#7a5a10" stroke-width="1.2"/>';
    b+='<rect x="438" y="282" width="42" height="34" fill="#ffffff" stroke="#5b6b68" stroke-width="1.2"/>';
    lab+=T(409,297,'#4 DW','tiny')+T(409,310,'20 A','tiny');
    lab+=T(459,297,'#5 DISP','tiny')+T(459,310,'15 A','tiny');
    lab+=T(496,282,'Deep 2-gang (32+ cu in):','tag','start');
    lab+=T(496,297,'Join bare grounds ONLY.','tiny','start');
    lab+=T(496,311,'Keep #4 and #5 hots and','tiny','start')+T(496,324,'neutrals separate.','tag','start');
    return svg(720,348,'Sink wall engineering details: A) top-down cover-wall cavity stapling and solid-stud nail plates; B) 1/4 inch hex stubby auger hole sizes; C) LINE-only counter GFCIs and under-sink 2-gang two-circuit separation',b+lab);
  }
  /* Divided Part 1 Subpanel Drawings:
     1) panelFront() -> Breaker Directory ONLY (20 spaces, large legible tags & names, zero cables/conduits).
     2) panelRomexSvg() -> Romex Knockouts & Weight-Bearing Flanking Studs ONLY (zero conduits, zero 20-space clutter). */
  const SPACES={
    1:['CTR 1 · East counter','k'],
    2:['CTR 2 · Sink & range counters','k'],
    3:['REF · Refrigerator','k'],
    4:['DW · Dishwasher','k'],
    5:['DISP · Disposal','k'],
    6:['RNG · Range','k'],
    7:['HOOD · Range hood','k'],
    8:['LT · Kitchen lights','k'],
    9:['HVAC · Furnace','h'],
    10:['HVAC · Attic outlet','h'],
    11:['Living & bedroom','s'],
    12:['Dining & hallway','s'],
    13:['Bathroom','s'],
    14:['Laundry','s']
  };
  const BREAKER_MARKS={1:'AFCI',2:'AFCI',3:'*',4:'AFCI',5:'AFCI',6:'AFCI',7:'AFCI',8:'AFCI',9:'HVAC',10:'HVAC',11:'AFCI',12:'AFCI',13:'STD',14:'*'};
  const BREAKER_KEY='* AFCI/GFCI protection';
  const FEEDER_HOLD='80 A feeder: 1″ EMT into the south-side knockout through a centred 1-3/8″ bore in the south stud. Bottom cables stay (listed connectors). No rear entry.';
  const FEEDER_CHECK='Electrician confirms south-side 80 A feeder clearance from 2A/4/5 connectors and HVAC conduit, lug bending space, and exterior seal/flashing.';
  const NORTH_FIT='Electrician confirms south-side 80 A feeder clearance (from 2A/4/5 & HVAC), lug space and exterior seal, and the top spare conduit fit (B, and C if run) before drilling. Conduits A and D are not installed.';
  function panelFront(){
    let b='',lab='';const x0=250,y0=40,w=220,h=224,rh=20.6;
    b+=R(x0,y0,w,h,'cab');
    b+=L(x0+w/2,y0+10,x0+w/2,y0+h-10,'dim');
    const fill={k:'fill="#fffefa" stroke="#1d4945" stroke-width="1.6"',h:'fill="#e4e8e6" stroke="#69817b"',s:'fill="#f1e6c6" stroke="#9a7b3c"',x:'fill="none" stroke="#69817b" stroke-dasharray="4 3"'};
    for(let r=0;r<10;r++){for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w/2+8:x0+10,y=y0+10+r*rh,sp=SPACES[n]||['Spare','x'];
      b+='<rect x="'+x+'" y="'+y+'" width="'+(w/2-18)+'" height="'+(rh-4.6)+'" '+fill[sp[1]]+'/>'+T(x+(w/2-18)/2,y+12.5,String(n)+(BREAKER_MARKS[n]==='*'?' *':BREAKER_MARKS[n]?' · '+BREAKER_MARKS[n]:''),'label');
      lab+=side?T(x0+w+14,y+12.5,sp[0],'label','start'):T(x0-14,y+12.5,sp[0],'label','end');
    }}
    lab+=T(360,15,'Subpanel front · from dining room (from the kitchen: north = left)','small','middle');
    lab+=T(x0,31,'SOUTH (left · odd)','small','start')+T(x0+w,31,'NORTH (right · even)','small','end');
    lab+=T(360,283,BREAKER_KEY+' · STD means standard breaker · 6: AFCI breaker + GFCI outlet in right base','label');
    return svg(720,293,'Subpanel breaker directory from the dining room: spaces 1 to 20 with SOUTH and NORTH labels',b+lab);
  }
  function panelRomexSvg(){
    const label=(x,y,s,anchor='middle',cl='tag')=>T(x,y,s,cl,anchor);
    const emt=(pts,w)=>P(pts,'fill="none" stroke="#35524d" stroke-width="'+w+'" stroke-linejoin="round"')+P(pts,'fill="none" stroke="#f9fbfa" stroke-width="'+(w-3.5)+'" stroke-linejoin="round"');
    const cond=(pts,w)=>P(pts,'fill="none" stroke="#536b66" stroke-width="'+w+'" stroke-dasharray="5 3" stroke-linejoin="round"');
    let b='';
    b+=label(240,14,'FRONT · from dining room','middle','label');
    b+=label(240,27,'(from the kitchen: north = left)','middle','tiny');
    /* Top plate */
    b+='<rect x="148" y="116" width="184" height="10" fill="#e8d9b5" stroke="#7a5a2a"/>';
    /* Recessed blocking between the two non-structural doorframe studs */
    b+='<rect x="174" y="126" width="132" height="178" fill="#f6efe0" stroke="#cbb88a" stroke-dasharray="3 2"/>';
    /* Non-structural flanking doorframe studs */
    for(const x of [162,306])b+='<rect x="'+x+'" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>';
    /* Subpanel enclosure */
    b+='<rect x="178" y="148" width="124" height="150" rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>';
    b+=label(240,176,'Dining Subpanel','middle','tag');
    b+=label(240,194,'Doorframe studs','middle','tiny')+label(240,207,'(not structural)','middle','tiny');
    b+=label(240,226,'Recessed blocking','middle','tiny')+label(240,239,'holds panel','middle','tiny');
    b+=label(240,260,'No rear entry','middle','tiny');
    b+=label(8,139,'SOUTH (left)','start','tag')+label(472,139,'NORTH (right)','end','tag');
    /* High SOUTH (left): 80 A feeder 1" EMT directly into a south-side knockout */
    b+=emt([[8,176],[178,176]],9);
    b+='<rect x="174" y="170" width="6" height="12" fill="#35524d"/>';
    b+='<text class="tag" x="8" y="163" text-anchor="start" fill="#9f482b">80 A feeder · 1″ EMT</text>';
    b+=label(8,192,'South KO, 1-3/8″ bore','start','tiny');
    /* Side branch cables: SOUTH (left) = 2A, 4, 5; NORTH (right) = 3, 1 */
    for(const [x,y,n] of [[178,228,'2A · Sink'],[178,252,'4 · Dishwasher'],[178,276,'5 · Disposal'],[302,232,'3 · Fridge'],[302,264,'1 · East counters']]){
      const left=x<240,end=left?146:334;
      b+=P([[x,y],[end,y]],CABLE);
      b+='<rect x="'+(x-2)+'" y="'+(y-4)+'" width="4" height="8" fill="#35524d"/>';
      b+=label(end+(left?-6:6),y+4,n,left?'end':'start');
    }
    /* Top exits (SOUTH/left to NORTH/right): HVAC, C (1-1/4" spare), B (1-1/4" future range), 8 · Lights, D (1" spare), 2B · 6 · 7 */
    b+=P([[185,148],[185,101]],GREY)+P([[189,148],[189,101]],GREY);
    b+=label(178,105,'HVAC','end','tiny');
    b+=cond([[204,148],[204,78]],4.4)+'<rect x="200" y="144" width="8" height="5" fill="#35524d"/>';
    b+=P([[204,78],[192,78]],'fill="none" stroke="#536b66" stroke-width="1.2"')+label(188,82,'C · 1-1/4″ EMT · optional','end','tiny');
    b+=cond([[236,148],[236,44]],4.4)+'<rect x="232" y="144" width="8" height="5" fill="#35524d"/>';
    b+=P([[236,44],[224,44]],'fill="none" stroke="#536b66" stroke-width="1.2"')+label(220,48,'B · 1-1/4″ EMT · future range','end','tiny');
    b+=P([[256,148],[256,62]],CABLE);
    b+=P([[256,62],[268,62]],'fill="none" stroke="#15766a" stroke-width="1.2"')+label(272,66,'8 · Lights','start','tiny');
    for(const x of [268,271,277,280])b+=P([[x,148],[x,82]],CABLE);
    b+=P([[281,82],[286,82]],'fill="none" stroke="#15766a" stroke-width="1.2"')+label(290,86,'11–14 · 4 cables, 2 holes','start','tiny');
    for(const x of [288,292,296])b+=P([[x,148],[x,101]],CABLE);
    b+=label(304,105,'2B · 6 · 7','start','tiny');
    /* Bottom exits: existing branch cables stay (center/south) */
    for(const bx of [198,220]){
      b+=P([[bx,298],[bx,322]],CABLE);
      b+='<rect x="'+(bx-3)+'" y="295" width="6" height="5" fill="#35524d"/>';
    }
    b+=label(188,320,'Existing bottom cables stay','end','tiny');
    b+=label(188,333,'(own listed connectors)','end','tiny');
    b+=label(240,358,'Conduits A and D: not installed','middle','tag');
    b+=label(240,372,'One or two spare conduits (B, C): not yet decided','middle','tiny');
    return svg(480,384,'Front of Dining Subpanel from dining room: SOUTH left (80 A feeder high, 2A/4/5 lower), NORTH right (3 and 1 lower), top spare conduits C (optional) and B plus HVAC, 8 Lights, 11 to 14 and 2B/6/7, existing bottom cables stay; Conduits A and D not installed.','<g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">'+b+'</g>');
  }
  function panelBackSvg(){
    const label=(x,y,s,anchor='middle',cl='tag')=>T(x,y,s,cl,anchor);
    const emt=(pts,w)=>P(pts,'fill="none" stroke="#35524d" stroke-width="'+w+'" stroke-linejoin="round"')+P(pts,'fill="none" stroke="#f9fbfa" stroke-width="'+(w-3.5)+'" stroke-linejoin="round"');
    const cond=(pts,w)=>P(pts,'fill="none" stroke="#536b66" stroke-width="'+w+'" stroke-dasharray="5 3" stroke-linejoin="round"');
    let b='';
    b+=label(240,14,'BACK · seen from kitchen','middle','label');
    b+=label(240,27,'(from the kitchen: north = left)','middle','tiny');
    /* Top plate */
    b+='<rect x="148" y="116" width="184" height="10" fill="#e8d9b5" stroke="#7a5a2a"/>';
    /* Recessed blocking between flanking doorframe studs (visible from kitchen side) */
    b+='<rect x="174" y="126" width="132" height="178" fill="#f6efe0" stroke="#cbb88a" stroke-dasharray="3 2"/>';
    /* Non-structural flanking doorframe studs */
    for(const x of [162,306])b+='<rect x="'+x+'" y="126" width="12" height="178" fill="#efe4c8" stroke="#b59a63"/>';
    /* Back of subpanel enclosure */
    b+='<rect x="178" y="148" width="124" height="150" rx="4" fill="#f3e3d8" stroke="#9f482b" stroke-width="2"/>';
    b+=label(240,168,'Subpanel BACK','middle','tag');
    b+=label(240,183,'Doorframe studs','middle','tiny')+label(240,196,'(not structural)','middle','tiny');
    b+=label(240,213,'Recessed blocking:','middle','tiny')+label(240,226,'1-1/4″+ behind','middle','tiny')+label(240,239,'stud faces (never','middle','tiny')+label(240,252,'on stud face);','middle','tiny')+label(240,265,'plate if closer','middle','tiny');
    b+=label(240,285,'No rear KO','middle','tiny');
    b+=label(8,139,'NORTH (left)','start','tag')+label(472,139,'SOUTH (right)','end','tag');
    /* High SOUTH (right in kitchen view): 80 A feeder 1" EMT entering south side */
    b+=emt([[472,176],[302,176]],9);
    b+='<rect x="300" y="170" width="6" height="12" fill="#35524d"/>';
    b+='<text class="tag" x="472" y="163" text-anchor="end" fill="#9f482b">80 A feeder · 1″ EMT</text>';
    b+=label(472,192,'South KO, 1-3/8″ bore','end','tiny');
    /* Mirrored side branch cables: NORTH (left) = 3, 1; SOUTH (right) = 2A, 4, 5 */
    for(const [x,y,n] of [[178,232,'3 · Fridge'],[178,264,'1 · East counters'],[302,228,'2A · Sink'],[302,252,'4 · Dishwasher'],[302,276,'5 · Disposal']]){
      const left=x<240,end=left?146:334;
      b+=P([[x,y],[end,y]],CABLE);
      b+='<rect x="'+(x-2)+'" y="'+(y-4)+'" width="4" height="8" fill="#35524d"/>';
      b+=label(end+(left?-6:6),y+4,n,left?'end':'start');
    }
    /* Mirrored top exits (NORTH/left to SOUTH/right): 2B · 6 · 7, D (1" spare), 8 · Lights, B (1-1/4" future range), C (1-1/4" spare), HVAC */
    for(const x of [184,188,192])b+=P([[x,148],[x,101]],CABLE);
    b+=label(176,105,'2B · 6 · 7','end','tiny');
    for(const x of [200,203,209,212])b+=P([[x,148],[x,82]],CABLE);
    b+=P([[199,82],[194,82]],'fill="none" stroke="#15766a" stroke-width="1.2"')+label(190,86,'11–14 · 4 cables, 2 holes','end','tiny');
    b+=P([[224,148],[224,62]],CABLE);
    b+=P([[224,62],[212,62]],'fill="none" stroke="#15766a" stroke-width="1.2"')+label(208,66,'8 · Lights','end','tiny');
    b+=cond([[244,148],[244,44]],4.4)+'<rect x="240" y="144" width="8" height="5" fill="#35524d"/>';
    b+=P([[244,44],[256,44]],'fill="none" stroke="#536b66" stroke-width="1.2"')+label(260,48,'B · 1-1/4″ EMT · future range','start','tiny');
    b+=cond([[276,148],[276,78]],4.4)+'<rect x="272" y="144" width="8" height="5" fill="#35524d"/>';
    b+=P([[276,78],[288,78]],'fill="none" stroke="#536b66" stroke-width="1.2"')+label(292,82,'C · 1-1/4″ EMT · optional','start','tiny');
    b+=P([[291,148],[291,101]],GREY)+P([[295,148],[295,101]],GREY);
    b+=label(302,105,'HVAC','start','tiny');
    /* Mirrored bottom exits: existing branch cables stay (center/south) */
    for(const bx of [260,282]){
      b+=P([[bx,298],[bx,322]],CABLE);
      b+='<rect x="'+(bx-3)+'" y="295" width="6" height="5" fill="#35524d"/>';
    }
    b+=label(292,320,'Existing bottom cables stay','start','tiny');
    b+=label(292,333,'(own listed connectors)','start','tiny');
    b+=label(240,358,'Conduits A and D: not installed','middle','tag');
    b+=label(240,372,'One or two spare conduits (B, C): not yet decided','middle','tiny');
    return svg(480,384,'Back of Dining Subpanel seen from the kitchen: NORTH on the left (3 and 1 lower), SOUTH on the right (80 A feeder high, 2A/4/5 lower), mirrored top: 2B/6/7, 11 to 14, 8 Lights, spare conduits B and C (optional) and HVAC; Conduits A and D not installed; flanking doorframe studs and recessed blocking, existing bottom cables stay.','<g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">'+b+'</g>');
  }

  /* West range wall, facing west (south step on the left). Stations north from the south end of the 66 1/4 in range bay. 5 units per inch. */
  function westElev(d){
    const g=d.room_geometry_in,w=g.walls.west,Lw=w.range_run_length_in,C=g.counter_height_aff,k=3.5,ox=60,top=88,oy=26;
    const X=s=>ox+s*k,Y=h=>oy+(top-h)*k,hc=w.hood_and_chase;
    const v=id=>dev(d,id),WH=v('W1').aff_in,w1=v('W1').station_in;
    let b='<rect x="'+X(0)+'" y="'+Y(top)+'" width="'+Lw*k+'" height="'+top*k+'" class="shell"/>',lab='';
    b+=R(X(0),Y(C),18*k,C*k,'cab')+R(X(48),Y(C),18*k,C*k,'cab')+R(X(18),Y(36),30*k,36*k,'appliance');
    lab+=M(X(9),Y(30),['Left','base'],'tiny','middle',12)+M(X(57),Y(30),['Right','base'],'tiny','middle',12)+T(X(26),Y(22),'Range','tiny');
    const cb=67.5,ct=hc.hood_canopy_top_at_67_5_aff_in,sw=hc.chimney_shroud_clear_w_in;
    b+=R(X(18),Y(ct),30*k,(ct-cb)*k,'appliance')+R(X(33-sw/2),Y(top),sw*k,(top-ct)*k,'opening');
    lab+=T(X(25),Y(74),'Hood','tiny');
    /* 2×6 stone-ledge blocking, 40 1/4″ to 45 3/4″ (41″ in the West 1 bay), and the steel cleats at 43 3/4″ */
    const BL0=40.25,BL1=45.75,BLW1=41,CLEAT=43.75;
    b+='<rect x="'+X(0)+'" y="'+Y(BL1)+'" width="'+Lw*k+'" height="'+(BL1-BL0)*k+'" fill="#efe1c4" stroke="#8a6a3a" stroke-width="1" stroke-dasharray="4 3"/>';
    b+='<rect x="'+X(4)+'" y="'+Y(BL0)+'" width="'+10*k+'" height="'+(BLW1-BL0)*k+'" fill="#fffefa"/>';
    b+=L(X(0),Y(CLEAT),X(Lw),Y(CLEAT),'dash');
    const zone=(a,z0,h0,h1)=>'<rect x="'+X(a)+'" y="'+Y(h1)+'" width="'+(z0-a)*k+'" height="'+(h1-h0)*k+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1"/>';
    b+=zone(4,14,WH-1.5,WH+1.5)+zone(50,64,12,20);
    /* routes: cable B down into West 1, then level at the box height round the northwest corner */
    b+=P([[X(w1),Y(top)],[X(w1),Y(WH)]],CABLE)+P([[X(w1),Y(WH)],[X(Lw),Y(WH)]],CABLE);
    b+='<path d="M'+(X(Lw)-1)+' '+(Y(WH)-5)+' L'+(X(Lw)+7)+' '+Y(WH)+' L'+(X(Lw)-1)+' '+(Y(WH)+5)+' Z" fill="#15766a"/>';
    b+=P([[X(52),Y(top)],[X(52),Y(12)]],CABLE);
    /* the range cord: leaves the range in its connection band along the floor, into the right base low on its side */
    b+='<rect x="'+X(18)+'" y="'+Y(4.375)+'" width="'+30*k+'" height="'+4.375*k+'" fill="#f3e9c8" stroke="#9a7b3c" stroke-width="1" stroke-dasharray="3 2"/>';
    b+=P([[X(21),Y(2.2)],[X(48.75),Y(2.2)],[X(52),Y(12)-6]],'fill="none" stroke="#7a5a2a" stroke-width="2" stroke-dasharray="2 3"');
    b+=P([[X(35.25),Y(top)],[X(35.25),Y(84.5)]],CABLE);
    b+=P([[X(42),Y(top)],[X(42),Y(6)+5]],'fill="none" stroke="#35524d" stroke-width="3" stroke-dasharray="9 4"');
    b+=R(X(w1)-7,Y(WH)-4,14,8,'symbol')+R(X(52)-4,Y(12)-7,8,14,'symbol')+R(X(35.25)-6,Y(84.5)-4,12,8,'symbol');
    b+='<rect x="'+(X(42)-6)+'" y="'+(Y(6)-6)+'" width="12" height="12" fill="#fff" stroke="#35524d" stroke-width="1.6"/>';
    lab+=T(X(w1)+8,Y(60),'West 1','tag','start')+L(X(w1)+6,Y(60)+2,X(w1)+2,Y(WH)-5,'leader');
    lab+=T(X(Lw)-4,Y(BL1)-5,'2×6 ledge blocking, cleats at '+inch(CLEAT),'tiny','end');
    const RX=X(Lw)+16;
    lab+=L(X(35.25)+7,Y(84.5),RX-4,Y(84.5),'leader')+T(RX,Y(84.5)+4,'Hood box, existing · #7','small','start');
    lab+=T(RX,Y(WH)+4,'#2 cable B: down into West 1,','small','start')+T(RX,Y(WH)+18,'level at '+inch(WH)+' round the corner','small','start')+T(RX,Y(WH)+32,'to West 2 on the north wall','small','start');
    lab+=L(X(52)+5,Y(12),RX-4,Y(18),'leader')+T(RX,Y(18)+4,'Range outlet · #6, in the right base:','small','start')+T(RX,Y(18)+18,'the range plugs in here','small','start');
    lab+=L(X(42)+7,Y(6),RX-4,Y(6),'leader')+T(RX,Y(6)+4,'Future range: empty conduit','small','start')+T(RX,Y(6)+18,'to a covered metal box','small','start');
    lab+=T(X(33),Y(0)+14,'Range cord, 4′: band 4 3/8″ up','tag');
    for(const h of [12,36,WH,BL1,67.5,84.5]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    lab+=T(X(0),Y(top)-10,'South (step corner)','datum','start')+T(X(Lw),Y(top)-10,'North','datum','end');
    const sy=Y(0)+30;b+=L(X(0),sy,X(Lw),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*14,inch(s),'tiny');};
    [0,18,33,48,66.25].forEach(s=>tick(s,0));[w1,42,52].forEach(s=>tick(s,1));
    return svg(720,sy+38,'West range wall facing west: boxes, runs, the stone-ledge blocking and the empty conduit',b+lab);
  }
  /* North wall, west end, facing north (the range wall corner on the left), equal scale: West 2 after the move.
     Measured east from the BARE west wall stud face (0); the finished stone face sits about 1 3/8″ east of it. */
  function northReturnElev(d){
    const g=d.room_geometry_in,C=g.counter_height_aff,w2=dev(d,'W2'),WH=w2.aff_in,st=w2.station_in,rg=w2.station_range_in||[st,st];
    const FIN=1.375,BT=WH-1.125,r1=n=>Math.round(n*10)/10;/* finish build-up on the west wall; blocking top at the box bottom */
    const k=6,ox=200,top=50,oy=46,len=30,X=s=>ox+s*k,Y=h=>oy+(top-h)*k;
    let b='<rect x="'+X(0)+'" y="'+Y(top)+'" width="'+len*k+'" height="'+top*k+'" class="shell"/>',lab='';
    b+='<rect x="'+X(0)+'" y="'+Y(top)+'" width="'+r1(3.5*k)+'" height="'+r1(top*k)+'" fill="none" stroke="#7a5a2a" stroke-width="1.2" stroke-dasharray="4 3"/>';
    b+='<rect x="'+X(0)+'" y="'+Y(top)+'" width="'+r1(FIN*k)+'" height="'+r1((top-C)*k)+'" fill="#e6e0d4" stroke="#8a7b62" stroke-width="1"/>';
    b+=R(X(FIN),Y(C),(24-FIN)*k,C*k,'cab');lab+=M(X(13),Y(20),['Right base','(its side)'],'tiny','middle',12);
    b+=L(X(FIN),Y(C),X(24),Y(C),'floor');
    b+='<rect x="'+X(3.5)+'" y="'+Y(BT)+'" width="'+r1(12.5*k)+'" height="'+r1(1.5*k)+'" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"/>';
    b+='<rect x="'+X(rg[0])+'" y="'+Y(WH+1.5)+'" width="'+r1(Math.max((rg[1]-rg[0])*k,3))+'" height="'+r1(3*k)+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1"/>';
    b+=P([[X(0)-14,Y(WH)],[X(st)-2.25*k,Y(WH)]],CABLE);
    b+=R(r1(X(st)-2.25*k),r1(Y(WH)-1.125*k),r1(4.5*k),r1(2.25*k),'symbol');
    b+=L(X(0),Y(top),X(0),Y(0),'floor');
    lab+=T(X(st)+3*k,Y(WH)+4,'West 2','tag','start');
    lab+=M(X(0)-24,Y(WH)-44,['Cable B from West 1,','round the corner,','level into the box’s west end'],'tiny','end',12);
    lab+=M(X(0)-60,Y(0)+26+72,['Corner post (dashed): east face 4 1/2″ or less from the bare studs','(1 1/2″ or 3″ fine; 4″ with the centre at 6″ or more).','Corner post more than 4 1/2″: stop and ask before cutting.'],'tiny','start',12);
    const NX=X(len)+18;
    lab+=M(NX,Y(24),['2× blocking, top at','the box bottom (~'+num(BT)+'″)'],'tiny','start',11)+L(NX-4,Y(23.4),X(13),Y(BT),'leader');
    lab+=M(NX,Y(WH)-30,['West 2, centre '+num(st)+'″ east of the BARE','west wall studs ('+num(rg[0])+'″ to '+num(rg[1])+'″, never more);','about '+num(rg[0]-FIN)+'″ to '+num(rg[1]-FIN)+'″ east of the finished','stone face. Flush in 1/2″ drywall, on','new 2× blocking, never on the corner post'],'tiny','start',13);
    lab+=M(NX,Y(12),['Reach: 18 1/4″ (range-side counter end to the','finished north wall) + stone face to the','West 2 centre ≈ '+num(18.25+st-FIN)+'″; 23 1/2″ or less','(code maximum 24″). The electrician tapes both','legs before close-in and records the sum.'],'tiny','start',13);
    for(const h of [C,WH]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    lab+=T(X(0)-4,Y(top)-8,'Bare west studs (0″)','datum','end')+T(X(len),Y(top)-8,'East →','datum','end');
    const sy=Y(0)+26;b+=L(X(0),sy,X(len),sy,'dim');
    for(const [s,row] of [[0,0],[FIN,2],[rg[0],0],[st,1],[rg[1],3],[24,0]]){b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*13,inch(s),'tiny');}
    lab+=T(X(0)-6,sy+16+26,'stone face →','tiny','end');
    return svg(720,sy+104,'North wall at its west end, facing north: West 2 after its move, centre '+num(st)+' inches east of the bare west wall studs, '+num(WH)+' inches up',b+lab);
  }
  /* Attic view, north up: the bundle from above the panel to the range wall. */
  function atticView(d){
    const {W,H,N,A,pts}=shellPts(d);
    const k=1.9,ox=150,oy=20,X=x=>ox+x*k,Y=y=>oy+y*k;
    let b='<polygon points="'+pts.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'" fill="#fffefa" stroke="#9aa9a5" stroke-width="1.6" stroke-dasharray="6 4"/>',lab='';
    const pc=d.subpanel_dining.kitchen_backside_station_from_se_model_in,px=W,py=H-pc,wx=W-N,ry=s=>A-s;
    b+=R(X(px)-6,Y(py)-6,12,12,'symbol');
    b+=P([[X(px),Y(py)],[X(wx)+8,Y(ry(33))]],'fill="none" stroke="#15766a" stroke-width="4"');
    b+=P([[X(px),Y(py)],[X(wx)+8,Y(py)],[X(wx)+8,Y(ry(33))]],'fill="none" stroke="#15766a" stroke-width="2" stroke-dasharray="7 5"');
    for(const [s,n] of [[9,'2B'],[35.25,'7'],[52,'6']]){b+=P([[X(wx)+8,Y(ry(33))],[X(wx)+8,Y(ry(s))],[X(wx),Y(ry(s))]],CABLE);b+=R(X(wx)-4,Y(ry(s))-4,8,8,'symbol');lab+=T(X(wx)-10,Y(ry(s))+4,'#'+n,'tag','end');}
    lab+=T(X(px)+12,Y(py)+4,'Top plate hole above the panel','small','start')+T(X(px)+12,Y(py)+18,'(Subpanel)','small','start');
    lab+=M(X(100),Y(14),['Diagonal: holes drilled at mid-height','in the joists, where shorter'],'small','middle');
    lab+=M(X(80),Y(py)+22,['Or square to the walls,','along the joists (dashed)'],'small','middle');
    lab+=T(X(W/2),Y(H)+24,'Drops: 2B to West 1, 7 to the hood box, 6 to the range outlet in the right base','small');
    lab+=T(X(W/2),Y(H)+40,'No attic box, no splice: three unbroken cables','small');
    return svg(720,Y(H)+50,'Attic view of the range-wall bundle, north up',b+lab);
  }
  /* ---------- Placement tables: every box with its start, its range along and up the wall, and why ---------- */
  const PLACE_HEAD=['Box','Circuit and device','Start (box center)','Range, set on site by the electrician','Faces','Why here'];
  const cStart=(st,from,h)=>inch(st)+' '+from+'; <strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' up; '+inch(h+T_FLOOR)+' from the bare subfloor)';
  const cRange=(along,h)=>'Along the wall: '+along+'.<br>Height: center '+inch(h)+' up, set by the owner.';
  function placementFridge(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['East 1','#1, GFCI outlet; the cable goes on to East 2',cStart(v('E1').station_in,'north of the SE corner',v('E1').aff_in),cRange('4″ to 18″ from the corner; East 1 plus South 1 no more than 48″',v('E1').aff_in),'Horizontal','Code (CEC 210.52(C)(1)): counter within 24″ of an outlet, around the corner. In the bay south of the panel, below the strip behind the panel'],
      ['East 2','#1, GFCI outlet, on the cable from East 1',cStart(v('E2').station_in,'north, over the drawer base',v('E2').aff_in),cRange('30″ to 52″ from the corner, within 48″ of East 1',v('E2').aff_in),'Horizontal','Code (CEC 210.52(C)(1)): covers the counter up to the fridge space at 54″'],
      ['Fridge outlet','#3, plain tamper-resistant outlet',inch(v('REF-1').station_in)+' north, 4″ inside the north edge of the fridge space; '+inch(v('REF-1').aff_in)+' up ('+inch(v('REF-1').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 68″ to 79″ from the corner.<br>Height: center 12″ above the finished floor, set; circuit 3 drops to it from its 24″ run.','Vertical, flush box','Owner: north side, for reach; center 12″ up. Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back']
    ]);
  }
  function placementSouth(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['South 1','#2 cable A (20 A), horizontal GFCI on LINE only; feeds South 2',cStart(v('S1').station_in,'west of the SE corner',v('S1').aff_in),cRange('27″ to 38″ from the SE corner',v('S1').aff_in),'Horizontal, on new 2×4 blocking in cover wall','Code (CEC 210.52(C)(1)): keeps East 1 + South 1 within 48″ around the SE corner'],
      ['South 2','#2 cable A (20 A), horizontal GFCI on LINE only; end of cable A',cStart(v('S2').station_in,'west of the SE corner',v('S2').aff_in),cRange('48″ to 58″ from the SE corner',v('S2').aff_in),'Horizontal, on new 2×4 blocking in cover wall','Code (CEC 210.52(C)(1)): covers counter up to the sink base at 75″ (the end filler right of the sink, under 12″, needs no outlet)'],
      ['Under-sink 2-gang','#4 DW (left, 20 A) & #5 DISP (right, 15 A): two GFCIs in a deep 2-gang (32+ cu in). Join bare grounds only; keep hots & neutrals separate',inch(v('DW-GD').station_in)+' west of the SE corner (about 12 1/2″ east of the sink drain at '+inch(sinkC(d))+', follows the cabinet order; confirm when the cabinets are set); '+inch(v('DW-GD').aff_in)+' up ('+inch(v('DW-GD').aff_in+T_FLOOR)+' from bare subfloor)','Along the wall: 78 1/2″ to 80″ from the SE corner, inside the sink base, east of drain.<br>Height: 14″ to 20″ up.','Vertical deep 2-gang','Accessible inside the 33″ sink base (75″–108″), clear of drain pipes and high off cabinet floor; never behind the 51″–75″ dishwasher. No disposal: the right outlet stays for a tenant']
    ]);
  }
  const len=(d,n)=>'about '+route(d,n).cut_length_ft+' ft';
  function cableTable1(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#1 · East counters',B.wirePill(d,1,l),'20 A AFCI','Lower north-side exit in its own listed NM connector. Drop outside the panel strip to 34″, run south, then rise into East 1. Separate level leg: East 1 to East 2 at 42″.',len(d,1)],
      ['#3 · Refrigerator',B.wirePill(d,3,l),'20 A AFCI/GFCI','Lower north-side Subpanel knockout (snap-on plastic connector), down to 24″, north in its own holes, then straight down to the fridge box (center 12″)',len(d,3)]
    ]);
  }
  function cableTable2(d,l){
    return table(['Circuit','Cable','Breaker','Route (leave 36″ labeled coils at Subpanel bay)','Plan length'],[
      ['2A · Sink counters',B.wirePill(d,2,l),'20 A AFCI (splits with 2B in Subpanel)','From 36″ coil at Subpanel bay (lower south-side KO by electrician), level at 30″ around SE corner (behind 2×4 cover-wall studs or 1″ centered solid-stud holes) to South 1 (30″), then South 2 (55″)','about '+route(d,2).cable_a_cut_length_ft+' ft'],
      ['4 · Dishwasher',B.wirePill(d,4,l),'20 A AFCI','From 36″ coil at Subpanel bay, shares 30″ route with 2A & #5 past dishwasher bay to the under-sink 2-gang ('+inch(dev(d,'DW-GD').station_in)+', left GFCI)',len(d,4)],
      ['5 · Disposal circuit',B.wirePill(d,5,l),'15 A AFCI','From 36″ coil at Subpanel bay, shares 30″ route with 2A & #4 past dishwasher bay to the under-sink 2-gang ('+inch(dev(d,'DW-GD').station_in)+', right GFCI). No disposal is installed; the outlet stays for a tenant',len(d,5)]
    ]);
  }
  /* Field decisions that are not a box spot (box spots are in the placement tables). */
  const fieldRest=go=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go&&!f.box).map(f=>[f.what,f.range,gov(f),f.start,f.who]));

  /* ---------- Part 0 ---------- */
  const GOES=[
    ['0','Start','Starting corner, floor reference, boxes, field decisions','All walls'],
    ['1','Subpanel (electrician only)','Electrician only (crew skips Part 1): breaker directory, Romex knockouts, one or two spare conduits and attic boxes','Panel and attic'],
    ['2','Fridge wall','Circuits 1 and 3 in their own holes; East 1, East 2, the fridge outlet','Fridge wall (east)'],
    ['3','South wall (sink)','Cable A, 4 and 5 along the 30″ cover-wall / stud route; the sink wall boxes','South wall'],
    ['4','West range wall','Cable B, 6 and 7 as one bundle across the attic; the range wall boxes','West range wall'],
    ['5','Kitchen lights','Circuit 8: the Kitchen Light Box and the entry box with two dimmers now; the ceiling lights (draft, not fixed) after the cabinets are in','Entry wall, attic and ceiling'],
    ['6','Before the walls close','The check before cover','Every wall'],
    ['7','Devices after close-in','One table for every device','Every wall'],
    ['8','Decisions and models','What is decided and open, appliance models and manuals, cable takeoff','Reference']
  ];
  function circuitLegend(){
    return table(['Tag','Circuit name','Tag','Circuit name','Tag','Circuit name'],[
      ['<strong>CTR 1</strong>','East counter (Space 1)','<strong>DW</strong>','Dishwasher (Space 4)','<strong>HOOD</strong>','Range hood (Space 7)'],
      ['<strong>CTR 2</strong>','Sink & range counters (Space 2)','<strong>DISP</strong>','Disposal (Space 5)','<strong>LT</strong>','Kitchen lights (Space 8)'],
      ['<strong>REF</strong>','Refrigerator (Space 3)','<strong>RNG</strong>','Range (Space 6)','<strong>HVAC / 11–14</strong>','Furnace (9–10) / other rooms (11–14)']
    ]);
  }
  const BREAKER_DIRECTORY=[
    {group:'Kitchen · circuits 1–8, wired and connected now'},
    {circuit:'1',serves:'East counters',protection:'AFCI'},
    {circuit:'2',serves:'Sink &amp; range',protection:'AFCI'},
    {circuit:'3',serves:'Fridge',protection:'AFCI/GFCI',highlight:true},
    {circuit:'4',serves:'Dishwasher',protection:'AFCI'},
    {circuit:'5',serves:'Disposal',protection:'AFCI'},
    {circuit:'6',serves:'Range',protection:'AFCI breaker + GFCI outlet in right base'},
    {circuit:'7',serves:'Vent hood',protection:'AFCI'},
    {circuit:'8',serves:'Lights',protection:'AFCI'},
    {group:'HVAC 9–10 (their contractor) · rooms 11–14, wired and connected now'},
    {circuit:'9',serves:'Furnace',protection:'HVAC contractor selection open'},
    {circuit:'10',serves:'Attic outlet',protection:'HVAC contractor selection open'},
    {circuit:'11',serves:'Living &amp; bed',protection:'AFCI'},
    {circuit:'12',serves:'Dining &amp; hall',protection:'AFCI'},
    {circuit:'13',serves:'Bathroom',protection:'Standard breaker; GFCI outlets'},
    {circuit:'14',serves:'Laundry',protection:'AFCI/GFCI',highlight:true},
    {circuit:'15–20',serves:'Spare',protection:'—'}
  ];
  function breakerDirectoryHtml(renderCircuit = circuit => circuit){
    return '<div class="breaker-directory"><table><thead><tr><th scope="col">Circuit</th><th scope="col">Serves</th><th scope="col">Breaker protection</th></tr></thead><tbody>'+BREAKER_DIRECTORY.map(r=>r.group?'<tr class="directory-group"><th colspan="3">'+r.group+'</th></tr>':'<tr class="directory-row'+(r.highlight?' is-highlight':'')+'"><th scope="row">'+renderCircuit(r.circuit)+'</th><td>'+r.serves+'</td><td>'+r.protection+'</td></tr>').join('')+'</tbody></table><p class="directory-note"><strong>Circuit 6:</strong> standard AFCI breaker; GFCI outlet in the right base cabinet (owner decision, 14 Dec 2026).</p></div>';
  }
  function panelSchedule(d,l){
    const W=n=>B.wirePill(d,n,l);
    if(l==='es'){
      return table(['Espacio','Clave y circuito','Pastilla','Cable','Salida del subtablero','Parte'],[
        ['1','CTR 1 · Cubierta este','20 A AFCI',W(1),'Costado norte inferior (izq. desde cocina)','2'],
        ['2','CTR 2 · Cubiertas tarja y estufa','20 A AFCI',W(2)+' ×2','Costado sur inf. y arriba','3, 4'],
        ['3','REF · Refrigerador','20 A AFCI/GFCI *',W(3),'Costado norte inferior (izq. desde cocina)','2'],
        ['4','DW · Lavavajillas','20 A AFCI',W(4),'Costado sur inferior','3'],
        ['5','DISP · Triturador','15 A AFCI',W(5),'Costado sur inferior','3'],
        ['6','RNG · Estufa','15 A AFCI + contacto GFCI en base derecha',W(6),'Arriba (extremo norte)','4'],
        ['7','HOOD · Campana','15 A AFCI, seguro de palanca',W(7),'Arriba (extremo norte)','4'],
        ['8','LT · Luces de cocina','15 A AFCI',W(8),'Arriba (extremo norte)','5'],
        ['9, 10','HVAC · Calefactor y contacto ático','Contratista HVAC','De ellos','Arriba (extremo sur)','—'],
        ['11','Sala y recámara','20 A AFCI','12/2 amarillo, ahora','Arriba, mitad norte (2 barrenos, 2 por barreno)','1C'],
        ['12','Comedor y pasillo','20 A AFCI','12/2 amarillo, ahora','Arriba, mitad norte (2 barrenos, 2 por barreno)','1C'],
        ['13','Baño','20 A estándar + contactos GFCI','12/2 amarillo, ahora','Arriba, mitad norte (2 barrenos, 2 por barreno)','1C'],
        ['14','Lavandería','20 A AFCI/GFCI *','12/2 amarillo, ahora','Arriba, mitad norte (2 barrenos, 2 por barreno)','1C'],
        ['15–20','Reservas (estufa futura en Tubo B)','Reservas','Después: B (C si se pone)','Arriba','1C']
      ]);
    }
    return table(['Space','Tag & circuit','Breaker','Cable','Panel exit','Part'],[
      ['1','CTR 1 · East counter','20 A AFCI',W(1),'Lower north side (left from kitchen)','2'],
      ['2','CTR 2 · Sink & range counters','20 A AFCI',W(2)+' ×2','Lower south side & top','3, 4'],
      ['3','REF · Refrigerator','20 A AFCI/GFCI *',W(3),'Lower north side (left from kitchen)','2'],
      ['4','DW · Dishwasher','20 A AFCI',W(4),'Lower south side','3'],
      ['5','DISP · Disposal','15 A AFCI',W(5),'Lower south side','3'],
      ['6','RNG · Range','15 A AFCI + GFCI outlet in right base',W(6),'Top (north end)','4'],
      ['7','HOOD · Range hood','15 A AFCI, handle lock',W(7),'Top (north end)','4'],
      ['8','LT · Kitchen lights','15 A AFCI',W(8),'Top (north end)','5'],
      ['9, 10','HVAC · Furnace & attic outlet','HVAC contractor','Theirs','Top (south end)','—'],
      ['11','Living room & bedroom','20 A AFCI','Yellow 12/2, now','Top, north half (2 holes, 2 per hole)','1C'],
      ['12','Dining room & hallway','20 A AFCI','Yellow 12/2, now','Top, north half (2 holes, 2 per hole)','1C'],
      ['13','Bathroom','20 A standard + GFCI outlets','Yellow 12/2, now','Top, north half (2 holes, 2 per hole)','1C'],
      ['14','Laundry','20 A AFCI/GFCI *','Yellow 12/2, now','Top, north half (2 holes, 2 per hole)','1C'],
      ['15–20','Spares (future range in Conduit B)','Spares','Later: B (C if run)','Top','1C']
    ]);
  }
  const fieldShort=()=>{const fl=FIELD.slice().sort((p,q)=>p.go-q.go).map(f=>[String(f.go),f.what,f.brief||f.start]),h=Math.ceil((fl.length+1)/2); /* one more row on the left: the right column's rows wrap more */return '<div class="two even"><div>'+table(['Part','Decision','Start at'],fl.slice(0,h))+'</div><div>'+table(['Part','Decision','Start at'],fl.slice(h))+'</div></div>';};
  function builderGo0(d,l){
    const s1=page(d,l,'go0-start','Part 0: Before You Start','One group of pages for each crew part, in order. Read part 0 first.',
      fig(overviewPlan(d),'Floor plan, north up. Squares are boxes; circles are ceiling lights. Each wall carries its name and the part that wires it.')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        '<strong>Subpanel</strong>: on the dining side of the fridge wall; kitchen breakers 1 to 8.',
        '<strong>AFCI breaker</strong>: trips on sparking; on every kitchen circuit.',
        '<strong>GFCI outlet</strong>: Test and Reset buttons. The six counter outlets and the two under the sink.',
        '<strong>AFCI/GFCI breaker</strong>: both in one, for the fridge, whose outlet hides behind it.'
      ])+'</div><div><h2>Cable and one pass</h2>'+ul(['Yellow 12/2 on the 20 A circuits 1 to 4; white 14/2 on the 15 A circuits 5 to 8.','In walls, cables run only straight up, straight down or level.','A plain outlet behind the fridge; the range plugs in inside the right base; the hood wired straight in.','One pass: circuits 1 to 8 and 11 to 14 and the room-light feeds are pulled, landed and connected now. There is no Stage 2 hold.'])+'</div></div>'+
      '<h2>The parts, in order</h2>'+table(['Part','Name','What is done'],GOES.map(g=>[g[0],g[1],g[2]])));
    const s2=page(d,l,'go0-corner','Part 0: Starting Corners & Floor Build-Up','Where every measurement starts, the floor reference, the boxes, and every spot set on site.',
      '<div class="two even"><div><h2>Where to start measuring</h2>'+ul([
        '<strong>Fridge wall and south wall</strong>: from the inside southeast (SE) corner, where the cabinet runs meet: north along the fridge wall, west along the south wall. Write “SE 0” on tape on both walls.',
        '<strong>West range wall</strong>: from the inside step at its south end, north.',
        '<strong>Entry wall</strong>: from the inside northeast corner, west.'
      ])+'</div><div><h2>Floor reference</h2><p>Heights are above the <strong>finished floor</strong>, not down yet. Measure the build-up from a sample (about ¾″, called t) and mark from the bare subfloor at plan height plus t: 42″ is marked at 42 ¾″. Counter outlets are also given above the counter: 6″ above a 36″ counter is 42″.</p></div></div>'+
      fig(floorSection(),'','fig-mid fig-floor')+ /* the Floor reference text above says it; no caption, so the page fits */
      '<p><strong>Boxes</strong>: plastic new-work boxes nailed to a stud or blocking; a plastic snap-in connector at every cable entry and exit. The hood box stays as installed; the future range box is metal (part 4); every attic junction box is a metal square box (parts 1 and 5).</p>'+
      '<h2>Field decisions, all parts <span class="legend">(in full, with limits, in each part)</span></h2>'+fieldShort()+
      '<p><strong>Owner choices still open</strong>, each drawn as options in its part: '+OWNER.map(o=>o.what+' (part '+o.go+')').join('; ')+'.</p>'+
      '<p class="legend"><strong>Words used.</strong> Drilled row: one line of holes at one height. Nail plate: 1/16″ steel over a hole closer than 1 1/4″ to a stud face. <strong>Bring for part 0</strong>: two tapes, a cross-line laser, painter’s tape, a marker, a floor sample.</p>');
    return s1+s2;
  }

  /* ---------- Part 1: Subpanel (divided into 1A Directory, 1B Cable Exits & Framing, 1C Conduits · Electrician Only, 1D Check) ---------- */
  function romexConnectorTable(){
    return table(['Panel location','Circuits','Connector and framing protection','Count'],[
      ['Lower south (left dining; right kitchen)','2A, 4, 5','Separate listed NM connectors, vertically spaced holes; 1/16″ nail plate if under 1-1/4″ from the face.','3'],
      ['Lower north (right dining; left kitchen)','1 · East counters, 3 · Fridge','Separate listed NM connectors and separate stud holes. Confirm fit on site.','2'],
      ['Top, north end','CTR 2 (range), RNG, HOOD; LT','Snap-on plastic connectors (3-cable + 1-cable); fire-caulked 1″ & 3/4″ top-plate holes.','2'],
      ['Top, north half','11, 12, 13, 14 (other rooms)','Four yellow 12/2 home runs in two listed 2-cable NM clamps; two separate fire-caulked top-plate holes, two cables per hole.','2'],
      ['Top, spare conduits','B (1-1/4″, future range, top centre); C (1-1/4″, optional, 2 5/8″ from south)','Empty EMT with insulated-throat connectors & pull strings straight up to attic boxes (Part 1C). One or two spare conduits: not yet decided. If only B is run, seal the C knockout.','1 or 2'],
      ['Bottom knockouts','Existing cables','Existing bottom cables stay (listed connectors). Conduits A and D are not installed.','As run'],
      ['South-side KO','80 A feeder (1″ EMT)','1″ EMT through a centred 1-3/8″ bore in the south stud into the south-side KO, plastic insulating bushing. No feeder or conduit on the north side. Confirm 2A/4/5 & HVAC clearance, lug space, exterior seal.','1']
    ]);
  }
  function conduitBoxTable(d,l){
    return table(['Conduit / Box','Opening & raceway (electrician only)','Attic box & purpose (electrician only)'],[
      ['80 A Feeder (south side)','South-side knockout: 1″ EMT through a centred 1-3/8″ bore in the south stud (never from north), plastic insulating bushing.','Electrician confirms clearance from 2A/4/5 south-side connectors and HVAC conduit, lug bending space, and exterior seal/flashing.'],
      ['Conduit B · JB-CONDUIT-B','Top centre knockout (7 1/8″), 1-1/4″ EMT with insulated-throat connector & pull string','6″ × 6″ × 4″ metal screw-cover box (144 cu in), blank cover, bonded. Empty for a future 240 V range.'],
      ['Conduit C · JB-CONDUIT-C (optional)','Top (2 5/8″ from south), 1-1/4″ EMT with insulated-throat connector & pull string. Not run: seal this knockout.','6″ × 6″ × 4″ metal screw-cover box (144 cu in), blank cover, bonded. Empty spare. One or two spare conduits: not yet decided.'],
      ['Conduits A and D','Not installed','JB-CONDUIT-A and JB-CONDUIT-D are retired.'],
      ['8 · LT (lights)','Top (~2 1/2″ from north), '+B.wirePill(d,8,l)+' in snap-on plastic connector','Kitchen Light Box: 4-11/16″ square × 2-1/8″ deep metal box (42 cu in). The four room-light feeds (dining, living, bedroom, hallway) are spliced in it live now.'],
      ['11–14 · other rooms','Top, north half: four yellow 12/2 through two fire-caulked top-plate holes, two per hole','Each home run spliced now in its attic box: JB-COMMON (11, 12), JB-BATH (13), JB-LAUNDRY (14); metal, bonded, sized by box fill.']
    ]);
  }
  function atticRow(){
    /* Routing schematic from the dining room. Locations of the field-bored holes and factory knockouts are confirmed on site. */
    let b='<rect x="12" y="23" width="536" height="110" fill="#efe4c8" stroke="#b59a63"/>';
    b+='<rect x="12" y="151" width="536" height="12" fill="#e8d9b5" stroke="#7a5a2a"/>';
    b+='<rect x="196" y="185" width="166" height="62" rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"/>';
    const emt=(pts,w)=>P(pts,'fill="none" stroke="#35524d" stroke-width="'+w+'" stroke-linejoin="round"')+P(pts,'fill="none" stroke="#f9fbfa" stroke-width="'+(w-3)+'" stroke-linejoin="round"');
    const emtDash=(pts,w)=>P(pts,'fill="none" stroke="#35524d" stroke-width="'+w+'" stroke-dasharray="7 5" stroke-linejoin="round"')+P(pts,'fill="none" stroke="#f9fbfa" stroke-width="'+(w-3.5)+'" stroke-dasharray="7 5" stroke-linejoin="round"');
    const box=(x,y,n,w=40,h=32)=>'<rect x="'+(x-w/2)+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="3" fill="#fff7df" stroke="#35524d" stroke-width="1.6" stroke-dasharray="4 3"/>'+T(x,y+h/2+5,n,'label');
    /* 80 A feeder: 1" EMT entering high through south exterior wall into south-side (left) knockout */
    b+=emt([[12,213],[196,213]],10);
    b+='<text class="tiny" x="12" y="200" text-anchor="start" fill="#9f482b">80 A feeder · 1″ EMT</text>';
    b+=T(12,230,'South KO, 1-3/8″ bore','tiny','start');
    /* Conduits C (optional), B and LT out the TOP; 11 to 14 as four cables, two per top-plate hole */
    b+=emt([[216,185],[216,120]],11)+emt([[266,185],[266,64]],11);
    for(const x of [336,340,348,352])b+=P([[x,185],[x,40]],CABLE);
    b+=P([[304,185],[304,119]],CABLE);
    /* Existing bottom branch cables stay (center/south) */
    for(const bx of [220,242]){
      b+=P([[bx,247],[bx,270]],CABLE);
      b+='<rect x="'+(bx-3)+'" y="244" width="6" height="5" fill="#35524d"/>';
    }
    b+=T(208,266,'Existing bottom cables stay','tiny','end')+T(208,280,'(own listed connectors)','tiny','end');
    /* Attic boxes on backer board */
    b+=box(216,88,'C',40,32)+box(266,32,'B',40,32)+box(304,88,'LT',36,31);
    /* Purpose labels inside attic backer board (zero border strikes) */
    b+=P([[246,48],[236,48]],'fill="none" stroke="#35524d" stroke-width="1.2"')+T(232,52,'B · 1-1/4″ EMT · future range','tiny','end');
    b+=P([[196,104],[186,104]],'fill="none" stroke="#35524d" stroke-width="1.2"')+T(182,108,'C · 1-1/4″ EMT · optional','tiny','end');
    b+=P([[356,48],[366,48]],'fill="none" stroke="#15766a" stroke-width="1.2"')+T(370,52,'11–14 · 4 × 12/2','tiny','start')+T(370,66,'2 per hole, to','tiny','start')+T(370,80,'their attic boxes','tiny','start');
    b+=P([[322,104],[332,104]],'fill="none" stroke="#15766a" stroke-width="1.2"')+T(370,108,'LT: room lights','tiny','start')+T(370,122,'spliced now','tiny','start');
    b+=T(280,302,'Conduits A and D: not installed','tag','middle');
    b+=T(280,317,'One or two spare conduits (B, C): not yet decided','tiny','middle');
    b+=T(280,15,'Attic backer board · from dining room','label')+T(20,147,'Top plate','small','start')+T(279,221,'Dining Subpanel','label');
    b+=T(16,338,'SOUTH · left','label','start')+T(544,338,'NORTH · right','label','end');
    b+=T(280,351,'(from the kitchen: north = left)','tiny','middle');
    return svg(560,358,'Subpanel from the dining room: 80 A feeder enters the SOUTH (left) side; spare conduits B (future range) and C (optional) and the light cable 8 leave the top; circuits 11 to 14 leave the top north half as four cables, two per top-plate hole; Conduits A and D are not installed.','<g fill="#173d38" font-family="system-ui, sans-serif" font-size="12">'+b+'</g>');
  }
  function builderPanel(d,l){
    const p1=(id,h,lead,body)=>page(d,l,id,h,lead,body).replace('class="sheet go"','class="sheet go p1-div"');
    const s1=p1('go1-layout',l==='en'?'Part 1A: Subpanel — Breaker Directory (Electrician Only)':'Part 1A: Subpanel — Breaker Map (Electrician Only)','All of Part 1 (Sheets 1A to 1D) is for the electrician only — the crew skips Part 1 and leaves 36″ labeled coils at the Subpanel bay on Parts 2 to 5.',
      note('Electrician only — crew skips Part 1','<p>All Subpanel layout, breaker terminations, side/top/bottom connectors, the 80 A feeder and the spare conduits are performed by the electrician only.</p>','hold')+
      (l==='en'?breakerDirectoryHtml():fig(panelFront(),'Facing the Dining Subpanel (Eaton BRP20L125G family, 20 spaces). Cable exits and conduits are on Sheets 1B and 1C.')+
      '<h2>Breaker directory</h2>'+panelSchedule(d,l)));
    const s2=p1('go1-split','Part 1B: Subpanel — Cable Exits & Back View (Electrician Only)','Side knockouts carry wall circuits; the 80 A feeder enters the south side; spare conduit B (and C if run) and 11 to 14 rise to the attic; bottom cables stay. No rear entry.',
      '<div class="two even">'+
        fig(panelRomexSvg(),'Front (dining): SOUTH left, NORTH right; top: C (optional), B, 8, 11 to 14.')+
        fig(panelBackSvg(),'Back (kitchen, mirrored): NORTH left, SOUTH right; top: 11 to 14, 8, B, C (optional).')+
      '</div>'+
      romexConnectorTable()+
      '<div class="two even"><div><h2>Drill bits to use</h2>'+ul([
        '<strong>Compact impact driver (or right-angle drill)</strong>: fits flat inside 14 1/2″ stud bays without wrist kickback; stop and shift 2″ if hitting a nail.',
        '<strong>3/4″ and 1″ impact-rated stubby auger bits (1/4″ hex shank, 4 1/2″ to 6″ long)</strong>: 3/4″ for 1 cable, 7/8″ to 1″ for 2 cables, 1″ for 3 cables max (avoid 7/16″ fat shanks in impact chucks).',
        '<strong>Avoid flat spade/paddle bits</strong>: they grab hidden nails violently and wander toward the stud face.'
      ])+'</div><div><h2>Flanking doorframe studs &amp; recessed blocking</h2>'+ul([
        '<strong>Old doorframe studs (not structural)</strong>: the two studs flanking the panel are the old doorframe and are not structural. Everything between them is <strong>recessed blocking</strong> that holds the panel.',
        '<strong>Recessed blocking setback</strong>: cables may lie on the recessed blocking only if they sit at least <strong>1-1/4″ behind the flanking stud faces</strong>. <strong>Never</strong> run a cable on a stud face.',
        '<strong>Hole spacing &amp; nail plates</strong>: center 3/4″–1″ holes and space them at least <strong>2″ apart vertically</strong>. Any hole closer than <strong>1-1/4″</strong> to a stud face gets a <strong>1/16″ steel nail plate</strong> (CEC 300.4(A)(1)).'
      ])+'</div></div>');
    const s3=p1('go1-stage2','Part 1C: Subpanel — 80 A Feeder, Spare Conduits & Attic Boxes (Electrician Only)','One pass: 11 to 14 and the room lights are wired and connected now. Feeder, spare conduits and attic boxes are for the electrician only. Confirm site fit before drilling.',
      note('Electrician only — conduits &amp; feeder','<p>'+NORTH_FIT+' Keep each spare conduit empty with a pull string.</p>','hold')+
      fig(atticRow(),'From dining (kitchen: north = left): 80 A feeder south side; C (optional), B, 8 and 11 to 14 out the top; Conduits A and D not installed.','fig-mid')+
      conduitBoxTable(d,l)+
      '<div class="two even"><div><h2>Conduit &amp; feeder routing (electrician only)</h2>'+ul([
        '<strong>80 A feeder</strong>: 1″ EMT through a centred 1-3/8″ bore in the south stud into the south-side KO, plastic insulating bushing (never north). Confirm 2A/4/5 &amp; HVAC clearance, lug space, exterior seal.',
        '<strong>Spare conduits (top)</strong>: B (1-1/4″, future range, top centre) and, optional, C (1-1/4″, 2 5/8″ from south), straight up through fire-caulked 1-3/4″ top-plate holes with a steel strap, pull string in each. One or two spare conduits: not yet decided.',
        '<strong>11 to 14 (top, north half)</strong>: four yellow 12/2 home runs in two listed 2-cable NM clamps, two fire-caulked top-plate holes, two cables per hole; landed now. Conduits A and D are not installed.'
      ])+'</div><div><h2>Attic boxes (electrician only)</h2>'+ul([
        'Confirm final conductor fill and pull requirements for the scheduled boxes.',
        'Bond every metal box; add 1×2 wood guard strips within 6′ of the attic hatch.'
      ])+'</div></div>');
    const s4=p1('go1-check','Part 1D: Subpanel — Supplies & Check (Electrician Only)','Electrician-only on-site limits, Subpanel supplies, and the Part 1 check before landing branch coils.',
      '<h2>Field decisions in Part 1</h2>'+table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],[
        ['Top-plate holes above panel','Up to 4 two-wire Romex cables in one fire-caulked hole; one hole per conduit','Code (CEC 334.80): 3+ cables in a sealed hole derate together (12/2 keeps 20 A, 14/2 keeps 15 A); fire caulk every attic hole','North: CTR 2, RNG, HOOD in one 1″ hole; LT in one 3/4″ hole; 11 to 14 in two holes, two per hole. Spare conduit B (and C if run): electrician only','Electrician, within limits'],
        ['Conduit attic boxes (electrician only)','Metal boxes above insulation, reachable from walkway','Code (CEC 314.29): junction boxes must stay reachable without opening finished surfaces','Mount JB-CONDUIT-B (and JB-CONDUIT-C if run) on the attic backer above the panel. Use Part 1C schedule.','Electrician']
      ])+
      '<div class="two even"><div><h2>Electrician only: Romex knockouts &amp; stud boring</h2>'+ul([
        '<strong>Compact impact driver (or right-angle drill)</strong> and <strong>3/4″ &amp; 1″ impact-rated stubby auger bits (1/4″ hex shank)</strong>',
        '<strong>Listed snap-on plastic Romex connectors</strong> (5 side, 2 top, plus one for every existing bottom branch cable)',
        '<strong>1/16″ steel nail plates</strong>, circuit labels (CTR 1 to LT), fire caulk, 1×2 guard strips'
      ])+'<h2>Electrician only: conduits &amp; feeder</h2>'+ul([
        '1″ EMT (feeder), 1-1/4″ EMT (Conduit B, and C if run), couplings, insulated-throat connectors, straps, reducing washers, pull strings, exterior seal/flashing',
        '1 or 2 metal conduit boxes (6 × 6 × 4″) with blank covers and ground screws, backer board, steel top-plate strap'
      ])+'</div><div><h2>Check before Part 2</h2>'+ul([
        'Spaces 1 to 20 labeled with circuit tags and appliance names (circuit 6: standard AFCI breaker + GFCI outlet in right base).',
        'Separate listed NM connectors for <strong>2A, 4 and 5</strong> (south), <strong>1 and 3</strong> (north; left from kitchen), and every <strong>existing bottom branch cable</strong>.',
        'Doorframe-stud holes centered (3/4″–1″, spaced 2″+ vertically) with <strong>1/16″ steel nail plates</strong> wherever closer than 1-1/4″ to a face; recessed-blocking cables sit at least <strong>1-1/4″ behind the flanking stud faces</strong> (never on a stud face).',
        'Top Romex knockouts fitted with <strong>snap-on plastic connectors</strong> for <strong>LT</strong> and <strong>CTR 2, RNG, HOOD</strong>.',
        '<strong>80 A feeder</strong>: 1″ EMT through the centred 1-3/8″ south-stud bore into the south-side knockout (confirm clearance from 2A/4/5 &amp; HVAC, lug bending space, exterior seal/flashing). No rear entry.',
        '<strong>11 to 14</strong>: four yellow 12/2 home runs landed in spaces 11 to 14, two per top-plate hole, fire-caulked.',
        '<strong>Electrician only</strong>: spare conduit B (future range), and C if run, out the top, each in its own covered metal box with a pull string. Conduits A and D are not installed.'
      ])+'</div></div>');
    return s1+s2+s3+s4;
  }
  function guidedPanel(d,l){
    const s1=page(d,l,'g-go1-panel','Part 1 · Subpanel','Lay out the panel first: every breaker space, which cable leaves the top and which the bottom, and how circuit 2 splits.',
      fig(panelFront(),'The panel from the dining room. Kitchen 1 to 8; the HVAC contractor’s 9 and 10; the other rooms 11 to 14; spares at the bottom.')+
      '<div class="two even"><div><h2>Which way each cable leaves</h2>'+ul([
        '<strong>Bottom</strong>: 1, 2 cable A, 3, 4 and 5. They go to the fridge wall and the south wall.',
        '<strong>Top</strong>: 11 to 14 up the north half, two per hole, tight to the stud, with 9 and 10 (HVAC contractor, their own route) next to them; 8 and the bundle (2 cable B, 6, 7) up the north edge, tight to the stud, the bundle outermost; one or two empty spare conduits (not yet decided); the future range cable goes through B later.',
        'Never through the back of the panel; the feeder enters the south side.'
      ])+'</div><div><h2>Circuit 2 splits here</h2><p>Circuit 2 splits in the panel: cable A to the south wall, cable B up with 6 and 7. No new box.</p><p><strong>Field tip</strong>: panel not mounted yet? Mark its outline and knockouts; each cable waits in a labeled 36″ coil.</p></div></div>',true);
    const s2=page(d,l,'g-go1-stage2','Part 1 · Other rooms and spares','Pull 11 to 14 now, splice them in their attic boxes and land them; put in one or two spare conduits.',
      fig(splitPicture('panel'),'Circuit 2 splits inside the panel: cable A down and right to the south wall, cable B up with 6 and 7.')+
      '<div class="two even"><div><h2>Pull and connect</h2>'+ul([
        '11 and 12: to the common attic junction box. 13: to the bathroom attic box. 14: to the laundry attic box.',
        'Splice each home run in its box and land it on its breaker now.',
        'Spare conduit B (1-1/4″, future range) and, if run, C, each to its own covered 6 × 6 × 4″ box with a pull string. One or two spare conduits: not yet decided.'
      ])+'</div><div><h2>Check</h2>'+ul([
        'Every space labeled; bundle clamp rated for three cables, or two knockouts.',
        'Guard strips near the attic hatch and walkway; fire caulk in every top plate hole.'
      ])+'<h2>Bring</h2><p>Snap-in connectors, a three-cable clamp, 1-1/4″ EMT with fittings, yellow 12/2, three metal junction boxes, lever connectors, labels, fire caulk, 1×2 strips.</p></div></div>'+
      '<h2>Decided on site in this part</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===1).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2;
  }

  /* ---------- Part 2: fridge wall ---------- */
  function builderFridge(d,l){
    const s1=page(d,l,'go2-boxes','Part 2: Fridge Wall — Boxes & Runs','Both home runs leave the lower north side of the Dining Subpanel in separate listed NM connectors. North is left in this kitchen view. Exit positions are schematic.',
      fig(eastZones(d),'Fridge wall from inside the kitchen, facing east, equal horizontal and vertical scale. Dark marks: suggested spots. Light boxes: where each may move. Tan band: where the runs may go. Tinted strip: the strip behind the panel; keep boxes and fasteners out. Grey: the part 3 row.')+
      placementFridge(d));
    const s2=page(d,l,'go2-runs','Part 2: Fridge Wall — Cables & Stud Holes','Each circuit from the panel to its boxes, how the holes are drilled, and what to bring.',
      fig(runPicture([['#1 · 20 A · yellow 12/2',[['East 1','10″ north'],['East 2','45″ north']]],['#3 · 20 A · yellow 12/2',[['Fridge outlet','78″ north']]]],null,'Run picture of part 2: circuits 1 and 3 from the panel to their boxes in order'),'#1: lower north exit, down outside the strip to 34″, south to East 1, then up into the box. The separate East 1–East 2 cable runs level at 42″. #3: lower north exit to the 24″ row, north to 78″, down to the 12″ fridge box.')+
      cableTable1(d,l)+
      '<div class="two even"><div><h2>At the panel</h2>'+ul([
        '#1 and #3: separate listed NM connectors, lower north side (right from the dining room, left from the kitchen); confirm fit on site.',
        '80 A feeder: south side (right from the kitchen). Existing bottom cables stay, each in a listed connector.',
        'A 36″ labeled coil at the panel, both ends labeled.'
      ])+'</div><div><h2>Bits, doorframe studs &amp; recessed blocking</h2>'+ul([
        'Use a compact impact driver (or right-angle drill) with 3/4″ and 1″ impact-rated stubby auger bits (1/4″ hex shank; never flat spade bits).',
        'Panel bay framing: the two flanking studs are the old doorframe and are not structural; everything between them is recessed blocking. Cables may lie on the recessed blocking only if they sit at least 1-1/4″ behind the flanking stud faces — never on a stud face. Center 3/4″–1″ holes spaced 2″+ vertically from the 30″ Part 3 row; add 1/16″ steel nail plates wherever a hole is closer than 1-1/4″ to a face and behind cabinet rails.',
        'Staple within 8″ of a 1-gang box and every 4 1/2′ (CEC 334.30; 8″ exception: CEC 314.17(B)(3), section to confirm).'
      ])+'</div></div>'+
      '<h2>Field decisions in this part</h2>'+fieldRest(2)+
      note('Owner choice, open: outlet on the north (entry) wall','<p>'+OWNER[0].options+' '+OWNER[0].same+'</p>')+
      '<div class="two even"><div><h2>Equipment & Supplies for part 2</h2><p>Compact impact driver (or right-angle drill), 3/4″ and 1″ stubby auger bits (1/4″ hex); 1 1/4″ gauge block, laser, tape; 1/16″ nail plates; yellow 12/2; three 1-gang plastic new-work boxes, snap-in connectors, insulated staples, labels; eye and hearing protection.</p></div><div><h2>Check before part 3</h2>'+ul([
        'Each box inside its range, measured on the stud; counter outlets 42″ up.',
        'CTR 1 into East 1, level at 42″ to East 2; REF at 24″; nothing in the panel strip (53″ and up).',
        'Cables labeled both ends; 36″ coil at the panel.'
      ])+'</div></div>');
    return s1+s2;
  }

  /* ---------- Part 3: south wall (sink) ---------- */
  function builderSouth(d,l){
    const s1=page(d,l,'go3-boxes','Part 3: Sink Wall — Elevation, Boxes & Cables','Facing the south sink wall from inside the kitchen (SE corner 0″ on the left). Three cables (2A counter yellow 12/2, #4 dishwasher yellow 12/2, and #5 disposal white 14/2) run from 36″ labeled coils at the East-wall Subpanel bay along one level 30″ route onto this wall.',
      fig(sinkZones(d),'South sink wall elevation (equal scale). Dark teal squares: target box centers (South 1 at 30″, South 2 at 55″, Under-sink 2-gang at '+inch(dev(d,'DW-GD').station_in)+'). Mint bands: allowed on-site adjustment zones. Hatched bay ('+num(51)+'″–75″): dishwasher keep-out (never place a box behind the dishwasher). The sink base follows the cabinet order; confirm when the cabinets are set.')+
      '<h2>Box placement</h2>'+placementSouth(d)+
      '<h2>Cables in Part 3</h2>'+cableTable2(d,l));
    const s3=page(d,l,'go3-zones','Part 3: Sink Wall — Site Framing & 30″ Routing Details','Open-wall framing landmarks before drywall, top-down section through the 26″–59″ new 2×4 cover wall vs. solid studs, auger hole sizing, and box terminations.',
      (l==='es'?fig(sinkPhoto(),'Actual Unit 4 South Sink Wall framing before drywall: (1) ~20″ vertical pipe on left; (2) new 2×4 cover-wall studs (26″–59″) with empty rear cavity; (3) horizontal counter-box blocking zone; (4) 87″ sink drain under window (2-gang box mounts to its left at 76″).'):'')+
      fig(sinkEngineeringSvg(),'Engineering details: (A) top-down section at 30″ AFF showing back-of-stud stapling inside the 26″–59″ cover-wall cavity and 1″ centered holes with 1/16″ plates in solid studs (for packed corner studs, use the standalone Drilling Corner Studs Manual); (B) hole sizes by cable count; (C) LINE-only counter GFCIs and separated circuits in the under-sink 2-gang box.'));
    const s4=page(d,l,'go3-cables','Part 3: Sink Wall — Framing Rules, Choices & Check','Framing protection rules, ampacity verification, on-site tolerances, open appliance choices, and pre-drywall inspection checklist.',
      '<div class="two even"><div><h2>Cover-wall cavity vs. solid studs</h2>'+ul([
        '<strong>New 2×4 cover wall (26″–59″ empty rear cavity)</strong>: confirm old metal flues are dead/disconnected and identify the ~20″ pipe first (treat unknown pipes as gas). Staple 2A, #4 and #5 to the <strong>back face of the new 3 1/2″ wood studs</strong> (3 1/2″ behind drywall, clear of sheet-metal flues; fire-block cavity top and bottom before drywall).',
        '<strong>Solid studs (0″–26″ &amp; 59″–76″, no rear cavity)</strong>: bore centered level holes at 30″ using a <strong>compact impact driver (or right-angle drill)</strong> and <strong>1/4″ hex stubby auger bit</strong> (<strong>3/4″</strong> for 1 cable, <strong>7/8″–1″</strong> for 2, <strong>1″</strong> for 3 max; never use flat spade bits or notch bearing studs; shift 2″ if hitting a nail).',
        '<strong>1/16″ pronged steel nail plates &amp; fire caulk</strong>: hammer built-in plate prongs flat onto the 1 1/2″ stud face over every 1″ hole and where wire turns into a box (CEC 300.4(A)(1)). Leave sideways stud holes uncaulked; apply fire caulk only at ceiling top plates or fireblocks.'
      ])+'</div><div>'+note(' Why counter outlets sit at 30″ & 55″ (no box right of sink)','<p>The window spans 73″–107″ (no counter outlet fits below the sill), future door casing fills 108″–116″, and the end filler right of the 75″–108″ sink base is under 12″ (needs no receptacle per CEC 210.52(C)(1)). Placing horizontal GFCIs at <strong>30″</strong> and <strong>55″</strong> covers every inch of counter from 0″ to the 75″ sink base while keeping East 1 plus South 1 at 40″ (within 48″ max) around the SE corner.</p>')+note('Three-cable ampacity check (2A, #4, #5)','<p>Sideways stud holes stay uncaulked. Even where 2A (12/2), #4 (12/2) and #5 (14/2) pass together through any fire-blocked penetration (6 current-carrying conductors at 80% per CEC 334.80, 60 °C cap), 12/2 keeps 20 A and 14/2 keeps 15 A. Never add a fourth cable to a 1″ hole.</p>')+'</div></div>'+
      '<h2>Field decisions in Part 3</h2>'+fieldRest(3)+
      '<h2>Open owner choices</h2>'+ownerTable(3)+
      note('No disposal (owner, decided)','<p>No disposal is installed. Circuit 5 and the right under-sink GFCI still go in, so a tenant can plug one in later. No wall switch, no air button, no countertop hole.</p>')+
      note('Sink run follows the cabinet order','<p>From the SE corner: corner base 0″–36″, 15″ base 36″–51″, dishwasher 51″–75″, 33″ sink base 75″–108″, then an end panel and filler (size open). The sink centre, '+inch(sinkC(d))+', is worked out from the sink base: it follows the cabinet order and is confirmed when the cabinets are set. Keep the under-sink box at 78 1/2″–80″, aim 79″. Set from the delivered cabinet or the vendor’s final drawing. If one is already set near 76″, check it on site before the wall closes.</p>')+
      '<div class="two even"><div><h2>Equipment &amp; Supplies for Part 3</h2><p>Compact impact driver (or right-angle drill), 3/4″ and 1″ impact-rated stubby auger bits (1/4″ hex shank); laser, tape, level; 1/16″ pronged steel nail plates and fire caulk; yellow 12/2 (2A, #4) and white 14/2 (#5); two deep 1-gang and one deep 2-gang (32+ cu in) plastic new-work boxes; 2×4 blocking; snap-on connectors, insulated staples, Wago 221 lever connectors, labels.</p></div><div><h2>Check before Part 4</h2>'+ul([
        'South 1 (30″) and South 2 (55″) horizontal at Part 2 height (42″ up); East 1 plus South 1 within 48″ around SE corner; no box behind the 51″–75″ dishwasher.',
        'Rear-cavity cables stapled behind wood studs off metal flues; solid-stud holes centered with hammered 1/16″ steel nail plates.',
        'Under-sink 2-gang ('+inch(dev(d,'DW-GD').station_in)+', inside the sink base, east of the drain): #4 left &amp; #5 right hots/neutrals kept separate; 36″ labeled coils left at Subpanel bay.'
      ])+'</div></div>');
    return s1+s3+s4;
  }

  /* ---------- Part 4: west range wall ---------- */
  const W_ZERO='north of the south step corner (the south end of the 66 1/4″ range bay)';
  function placementWest(d){
    const v=id=>dev(d,id),hd=v('HD-1');
    return table(PLACE_HEAD,[
      ['West 1','#2 cable B, GFCI outlet; on to West 2',cStart(v('W1').station_in,'north',v('W1').aff_in),'Along the wall: 4″ to 14″, over the left base; the only hole in the 9″ stone strip.<br>Height: center '+inch(v('W1').aff_in)+' up, set, under the stone ledge. In this stud bay only, the 2×6 blocking starts at 41″ so the box top clears it: measure the real box first.','Horizontal; front flush with the 3/4″ stone over 1/2″ backer (1-gang adjustable box or tile ring, not a 4″ square box)','Code (CEC 210.52(C)(1)): the 18″ counter left of the range needs an outlet'],
      ['West 2, on the north wall','#2 cable B, GFCI outlet, last on cable B',cStart(v('W2').station_in,'east of the bare west wall studs',v('W2').aff_in),'Along the north wall: 5 1/2″ to 6 1/2″ from the bare west wall studs, never more (about 4 1/8″ to 5 1/8″ from the finished stone face).<br>Height: center '+inch(v('W2').aff_in)+' up, set.','Horizontal; flush in 1/2″ drywall, on new 2× blocking between the corner post and the next north-wall stud (top at the box bottom, about 38 3/8″); never on the corner post; cable B into its west end, level. Corner post more than 4 1/2″ from the bare studs: stop and ask before cutting','Code (CEC 210.52(C)(1)): the 18″ counter right of the range. Reach: 18 1/4″ plus the stone face to the West 2 centre, about 22 5/8″, 23 1/2″ or less (code maximum 24″); the electrician tapes both legs before close-in and records the finished sum. Owner: moved off the range wall'],
      ['Range outlet','#6: 15 A GFCI outlet on LINE only (standard 15 A AFCI breaker); the range plugs in here',inch(v('RG-CAB').station_in)+' north, back wall of the right base; '+inch(v('RG-CAB').aff_in)+' up ('+inch(v('RG-CAB').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 50″ to 64″.<br>Height: 12″ to 20″ up, clear of the drawer slides.','Vertical','Owner: inside the right base (the left base has the gas). Range manual: the 4′ cord leaves along the floor and enters the right base low on its side; low and near the range side, it reaches with slack'],
      ['Hood box','#7, the hood wired straight in',inch(hd.station_in)+' north: the hood centerline '+inch(hd.hood_cl_in)+' plus '+inch(hd.offset_from_hood_cl_in)+'; '+inch(hd.aff_in)+' up','Already installed; it stays. Height band 83″ to 86″.','Existing flush 1-gang','Kitchen SPEC. The centerline and the box are measured from the same zero, the step corner'],
      ['Future 240 V range box','Empty 1″ EMT to a covered metal box (no wires now)','About 42″ north, 6″ up','North half of the range space, low, clear of the gas outlet.','Covered','Stays empty with a pull string for potential future 240 V range upgrades (stranded THHN/THWN-2 pulled later in conduit all the way)']
    ]);
  }
  function cableTable4(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['2B · Range counters',B.wirePill(d,2,l),'20 A AFCI (splits with 2A in panel)','Top north snap-on connector, stapled up north stud, together across attic, stapled down left base bay into West 1, level at 39 1/2″ round the northwest corner to West 2 on the north wall','about '+route(d,2).cable_b_cut_length_ft+' ft, plus about '+route(d,2).w1_w2_cut_length_ft+' ft'],
      ['6 · Oven / range',B.wirePill(d,6,l),'15 A AFCI (GFCI outlet in right base)','Top north with 2B & 7, stapled up north stud, together across attic, stapled down right base bay to oven/range outlet',len(d,6)],
      ['7 · Vent hood',B.wirePill(d,7,l),'15 A AFCI, handle lock','Top north with 2B & 6, stapled up north stud, together across attic, down inside chimney cover to vent hood box',len(d,7)],
      ['Future 240 V upgrade','Empty 1″ EMT, pull string','None now (empty)','From the attic down the range wall to the covered metal box; stays empty for potential future 240 V range upgrades','—']
    ]);
  }
  const RANGE_OPTIONS=()=>runPicture([['#6 · 15 A AFCI breaker',[['Right base','15 A GFCI outlet (LINE only)']]]],null,'Range protection decided: standard 15 A AFCI breaker with a 15 A GFCI outlet in the right base cabinet');
  const BUNDLE_CHECK=note('2B (range counters), 6 (oven/range) and 7 (vent hood) bundled: derating check','<p>Where 2B (yellow 12/2, range-wall counter circuits), 6 (white 14/2, oven/range) and 7 (white 14/2, vent hood) share one fire-caulked hole, six current-carrying wires at 80% cap at the 60 °C column (CEC 334.80): 12/2 keeps 20 A and 14/2 keeps 15 A.</p>');
  function atticProfileSvg(){
    const r1=n=>Math.round(n*10)/10;
    const k=2.05,ox=188,oy=24,W=147,Ceil=96,X=x=>r1(ox+x*k),Y=h=>r1(oy+(110-h)*k);
    let b='',lab='';
    b+=L(X(0),Y(0),X(W),Y(0),'floor');
    b+='<rect x="'+r1(X(0)-6)+'" y="'+Y(Ceil+3)+'" width="'+r1(W*k+12)+'" height="'+r1(3*k)+'" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"/>';
    b+='<rect x="'+X(W)+'" y="'+Y(Ceil)+'" width="7" height="'+r1(Ceil*k)+'" fill="#efe4c8" stroke="#b59a63" stroke-width="1"/>';
    b+='<rect x="'+r1(X(0)-7)+'" y="'+Y(Ceil)+'" width="7" height="'+r1(Ceil*k)+'" fill="#efe4c8" stroke="#b59a63" stroke-width="1"/>';
    b+='<rect x="'+r1(X(W)+7)+'" y="'+Y(74)+'" width="18" height="'+r1(21*k)+'" fill="#dfe9e2" stroke="#1d4945" stroke-width="1.6"/>';
    lab+=T(r1(X(W)+32),Y(65),'Subpanel','label','start')+T(r1(X(W)+32),Y(58),'(east wall)','tiny','start');
    b+='<path d="M'+r1(X(W)+12)+' '+Y(74)+' V'+Y(102)+' H'+X(3)+' V'+Y(12)+'" fill="none" stroke="#15766a" stroke-width="4" stroke-linejoin="round"/>';
    for(const h of [79,90])b+='<line x1="'+X(W)+'" y1="'+Y(h)+'" x2="'+r1(X(W)+16)+'" y2="'+Y(h)+'" stroke="#172d2c" stroke-width="2.4"/>';
    for(const h of [89,66,50,30,18])b+='<line x1="'+r1(X(0)-7)+'" y1="'+Y(h)+'" x2="'+r1(X(0)+8)+'" y2="'+Y(h)+'" stroke="#172d2c" stroke-width="2.4"/>';
    b+=R(r1(X(0)-3),r1(Y(84.5)-4),10,8,'symbol')+R(r1(X(0)-3),r1(Y(39.5)-4),10,8,'symbol')+R(r1(X(0)-3),r1(Y(12)-5),8,10,'symbol');
    lab+=T(r1(X(0)-14),r1(Y(84.5)+4),'7 · Vent hood (84 1/2″)','small','end');
    lab+=T(r1(X(0)-14),r1(Y(39.5)+4),'2B · Counters (39 1/2″)','small','end');
    lab+=T(r1(X(0)-14),r1(Y(12)+4),'6 · Oven / range (12″)','small','end');
    lab+=T(r1(X(W)+32),Y(88),'1. Exit top & staple','label','start')+T(r1(X(W)+32),Y(81),'up north stud to ceiling','small','start');
    lab+=T(X(W/2),Y(107),'2. Travel together across ceiling joists: 2B (counters), 6 (oven/range), 7 (vent hood)','label','middle');
    lab+=T(X(56),Y(64),'3. Drop down range wall','label','start')+T(X(56),Y(57),'& staple to studs','small','start');
    return svg(720,r1(Y(0)+16),'East-to-west section: 2B, 6 and 7 stapled up the subpanel stud, traveling together across the ceiling, and stapled down the range-wall studs',b+lab);
  }
  function builderWest(d,l){
    const s1=page(d,l,'go4-boxes','Part 4: Range Wall — Boxes','Facing west, the south step on the left. Every spot is measured '+W_ZERO+'; heights from the finished floor.',
      fig(westElev(d),'West range wall from inside, equal scale. 2B serves counter outlet West 1, then runs level round the northwest corner to West 2; 6 serves the oven/range outlet in the right base; 7 serves the vent hood. Tan band: the 2×6 stone-ledge blocking; dashed line: the steel cleats.')+
      placementWest(d));
    const s1b=page(d,l,'go4-north','Part 4: Range Wall — West 2 on the North Wall','West 2 leaves the range wall. Facing north, the range wall corner on the left; measured east from the bare west wall studs (the finished stone face is about 1 3/8″ further east); heights from the finished floor.',
      fig(northReturnElev(d),'North wall at its west end, facing north, equal horizontal and vertical scale: West 2 after its move off the range wall. Pale band: where West 2 may move (5 1/2″ to 6 1/2″ from the bare studs). Open on site: the 66 1/4″ west wall length (wall to wall, not taped), the stone thickness and setting bed, and where the corner post’s east face is. Corner post more than 4 1/2″ from the bare studs: stop and ask before cutting.')+
      '<h2>Cable B to West 2</h2>'+ul(['From West 1, cable B runs level at '+inch(dev(d,'W1').aff_in)+' through the middle of each stud, round the northwest corner (drill the corner posts centered), into West 2.','It stays below the 2×6 stone-ledge blocking; where it must pass the blocking it sits at least 1 1/4″ back from the stud faces.','A steel nail plate wherever a hole edge is under 1 1/4″ from a face, kept below the blocking so the cleat screws hit wood.']));
    const s2=page(d,l,'go4-bundle','Part 4: Range Wall — Attic Route','2B (range-wall counter circuits), 6 (oven/range) and 7 (vent hood) exit the top north knockout, are stapled up the north stud to the ceiling, travel together across the attic, and drop down the range-wall studs.',
      fig(atticProfileSvg(),'Vertical path (equal scale): 1) exit panel top with snap-on plastic connector and staple up north stud; 2) travel together across ceiling joists; 3) drop down range-wall bays and staple to studs.')+
      fig(atticView(d),'Attic plan from above, north up: 2B (counters), 6 (oven/range) and 7 (vent hood) stay together across the ceiling until each drops into its range-wall bay.')+
      '<div class="two even"><div>'+BUNDLE_CHECK+'</div><div><h2>Stud stapling & attic run</h2>'+ul([
        '<strong>Up & down the studs</strong>: fasten with insulated staples within 8″–12″ of the panel/boxes and every 4 1/2′ along the stud (at most 2 cables under one staple).',
        '<strong>Across the ceiling</strong>: 1″ centered mid-height joist holes (at least 2″ from top/bottom, under 1/3 joist depth) or stapled along joists; 1×2 guard strips within 6′ of hatch; fire caulk both top-plate holes.'
      ])+'</div></div>');
    const s3=page(d,l,'go4-cables','Part 4: Range Wall — Wire Sizes & Conduit','Special wire-size check (one 12/2 cable and two 14/2 cables), empty conduit for potential future 240 V upgrades, and range protection options.',
      note('Special callout: two of these three cables are a different size (white 14/2)','<p><strong>2B</strong> (range-wall counter circuits) is <strong>yellow 12/2</strong> (20 A), while <strong>two of these cables are a different size — white 14/2</strong> (15 A): <strong>6</strong> (oven / range) and <strong>7</strong> (vent hood). Also note that the <strong>1″ metal conduit behind the range stays empty</strong> (pull string only) for <strong>potential future 240 V upgrades</strong>.</p>','hold')+
      fig(runPicture([['2B · Counters (12/2)',[['West 1','9″ north'],['West 2','north wall, 5 3/4″ east of bare studs']]],['6 · Oven/range (14/2)',[['Range outlet, right base','52″, 12″ up']]],['7 · Vent hood (14/2)',[['Vent hood box','35 1/4″, 84 1/2″ up']]]],null,'Run picture of part 4: 2B (yellow 12/2) and the two white 14/2 cables (6 oven/range and 7 vent hood)'),'2B is yellow 12/2 (20 A); 6 and 7 are white 14/2 (15 A).')+
      cableTable4(d,l)+
      fig(RANGE_OPTIONS(),'Range protection decided: standard 15 A AFCI breaker with a 15 A GFCI outlet in the right base cabinet. Feed lands on LINE; LOAD stays taped.'));
    const s4=page(d,l,'go4-check','Part 4: Range Wall — Choices & Check','What is set on site in this part, the owner’s open choices, what to bring, and the check before the walls close.',
      '<h2>Field decisions in this part</h2>'+fieldRest(4)+
      '<h2>Owner choices that touch this part</h2>'+ownerTable(4)+
      '<div class="two even"><div><h2>Equipment & Supplies for part 4</h2><p>Compact impact driver (or right-angle drill), 3/4″ and 1″ stubby auger bits (1/4″ hex), also for the attic joists; gauge block, laser, tape; nail plates, fire caulk; yellow 12/2 (cable B), white 14/2 (6, 7); a 1-gang adjustable box (or tile ring) for West 1, a 1-gang plastic new-work box for West 2 and a deep 1-gang plastic new-work box for the range outlet; 1″ EMT, a covered metal box, pull string; a three-cable connector; staples, labels; eye and hearing protection.</p></div><div><h2>Check before the walls close</h2>'+ul([
        'Each box inside its range, measured from the step corner and written on the stud.',
        'The range outlet box low in the right base, near the range side, so the 4′ cord reaches.',
        'Cable B, 6 and 7 unbroken from panel to box: no attic box, no splice.',
        '2B in yellow 12/2 and both 6 and 7 in white 14/2; 1″ conduit behind range left empty with pull string for potential future 240 V upgrades; labels at both ends.'
      ])+'</div></div>');
    return s1+s1b+s2+s3+s4;
  }
  function guidedWest(d,l){
    const s1=page(d,l,'g-go4-plan','Part 4 · West range wall','One part: circuit 2 cable B and circuits 6 and 7 leave the panel top together, cross the attic, and drop into the range wall. Set four boxes and one empty conduit.',
      fig(splitPicture('range'),'Circuit 2 splits inside the panel: cable B goes up with 6 and 7. Cable A went in part 3.')+
      fig(atticView(d),'From above, north up. Solid: the drilled diagonal, if it is shorter. Dashed: along the joists.')+
      '<div class="two even"><div><h2>The order</h2><ol><li>Find the gas pipe and the existing hood box.</li><li>Mark the boxes on tape.</li><li>Drill the top plate and the attic line.</li><li>Drill the level run.</li><li>Nail the boxes; run the conduit.</li><li>Pull, label and check.</li></ol></div><div>'+BUNDLE_CHECK+'</div></div>',true);
    const s2=page(d,l,'g-go4-boxes','Part 4 · Set the range wall boxes','Face the range wall, the south step on your left. Measure along the wall '+W_ZERO+'.',
      fig(westElev(d),'Start at the dark mark; move only inside the light box.')+
      '<div class="two even"><div><h2>Boxes</h2>'+ul([
        '<strong>West 1</strong>, sideways. Start 9″, 8″ above the counter (44″ up).<br>Along the wall: 4″ to 14″.<br>Height: 6″ to 12″ above the counter.',
        '<strong>West 2</strong>, sideways. Start 57″, 8″ above the counter.<br>Along the wall: 52″ to 62″.<br>Height: 6″ to 12″ above the counter.',
        '<strong>Range outlet</strong>, back wall of the right base; the range plugs in here. Start 52″, 12″ up.<br>Along the wall: 50″ to 64″.<br>Height: 12″ to 20″, clear of the drawer slides.'
      ])+'</div><div><h2>Behind the range</h2>'+ul([
        '<strong>Hood box</strong>: already in, at 35 1/4″ (the hood centerline 33″ plus 2 1/4″), 84 1/2″ up. Leave it.',
        '<strong>Future 240 V range box</strong>: a covered metal box at about 42″, 6″ up, on an empty 1″ metal conduit with a pull string, meant for potential future 240 V upgrades (stranded THHN/THWN-2 pulled later, never Romex).'
      ])+'<h2>Owner choice, open: step wall</h2><p>'+OWNER[4].options+' Nothing on the range wall changes either way.</p></div></div>',true);
    const s3=page(d,l,'g-go4-pull','Part 4 · Pull, label and check','Pull the three cables one at a time, then check the part.',
      fig(runPicture([['#2 B · 20 A · yellow 12/2',[['West 1','9″ north'],['West 2','north wall, 5 3/4″ east of bare studs']]],['#6 · 15 A · white 14/2',[['Range outlet, right base','52″, 12″ up']]],['#7 · 15 A · white 14/2',[['Hood box','35 1/4″, 84 1/2″ up']]]],null,'Run picture of part 4'),'Each cable, from the panel to its boxes in order.')+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Out the panel top through one knockout and one top plate hole, all three together.',
        'Cable B: down into West 1; a second piece level at 39 1/2″ round the corner to West 2 on the north wall.',
        'Circuit 6: down into the range outlet box in the right base.',
        'Circuit 7: down inside the chimney cover to the hood box.',
        'No attic box, no splice in the attic.'
      ])+'<h2>Range protection, the owner’s choice</h2><p>(a) A GFCI outlet in the right base with an AFCI breaker; suggested. (b) An AFCI/GFCI breaker with a plain outlet. The box and cable are the same either way.</p></div><div><h2>Check</h2>'+ul([
        'Each box inside its range, the measurement on the stud.',
        'The range outlet box low in the right base, near the range side.',
        'Nail plates where a hole is close to a face; fire caulk in the top plate hole.',
        'Labels at both ends; conduit empty with a pull string.'
      ])+'<h2>Bring</h2><p>Compact impact driver (or right-angle drill), 3/4″ and 1″ stubby auger bits (1/4″ hex), gauge block, nail plates, fire caulk, yellow 12/2, white 14/2, plastic new-work boxes, 1″ EMT, a covered metal box, staples, labels, eye and ear protection.</p></div></div>'+
      '<h2>Decided on site in this part</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===4&&!f.box).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2+s3;
  }

  /* ---------- Part 6: before the walls close ---------- */
  const WALL_CHECKS=[
    ['Subpanel','Lower south: 2A, 4, 5. South side: 80 A feeder (1″ EMT, centred 1-3/8″ bore in the south stud). Lower north (left from kitchen): 1 and 3, separate listed NM connectors. Top: spare conduit B (range) and C if run, plus 8, 2B/6/7 and 11 to 14 (two per hole). Bottom: existing branch cables stay (listed connectors). Conduits A and D not installed. No rear entry.','Listed connectors on every side, top and existing bottom knockout; doorframe-stud holes centered with 1/16″ nail plates within 1-1/4″; recessed-blocking cables at least 1-1/4″ behind stud faces (never on a stud face); 36″ labeled coils; top-plate holes fire-caulked'],
    ['Fridge wall','East 1, East 2, fridge outlet','CTR 1 (#1) straight down into East 1 and level at 42″ to East 2; REF (#3) level at 24″; centered auger holes at least 2″ from the 30″ row with 1/16″ nail plates'],
    ['South wall','South 1, South 2, under-sink box','30″ route (stapled behind new cover-wall studs clear of dead flues, or centered 1″ holes with 1/16″ nail plates); South 1 plus East 1 48″ or less; under-sink box east of drain, never behind dishwasher'],
    ['Range wall','West 1, West 2 (north wall), range outlet in right base, hood box, empty future-240 V box','2B in yellow 12/2 and both 6 & 7 in white 14/2; West 1 flush with the stone, West 2 flush in drywall, both 39 1/2″ up; cable B below the ledge blocking or at least 1 1/4″ behind its face; range outlet low in right base; 1″ metal conduit left empty with pull string for potential future 240 V upgrades'],
    ['Attic','2B, 6, 7 together across ceiling; Kitchen Light Box (4-11/16″, the four room-light feeds spliced now); JB-COMMON, JB-BATH, JB-LAUNDRY spliced now; spare conduit box B (and C if run)','2B, 6, 7 stapled up north stud, traveling together unbroken across ceiling, stapled down range-wall studs; entry box and its three cables up through the top plate (no ceiling holes: the lights wait for the cabinets); 1×2 guard strips within 6′ of hatch']
  ];
  function builderBeforeClose(d,l){
    return page(d,l,'go6-check','Part 6: Before Closing Walls','One walk of every wall with the plan in hand. Nothing is covered until each line below is true and photographed. The box map is on sheet 1; kitchen lights: see Part 5.',
      '<h2>Wall by wall</h2>'+table(['Where','Boxes and cables','True before cover'],WALL_CHECKS)+
      '<div class="two even"><div><h2>On every wall</h2>'+ul([
        'Each box center inside its range, the measurement written on the stud beside it.',
        'Counter outlets horizontal: 42″ up on the fridge and sink walls, 39 1/2″ up for West 1 and West 2.',
        'Box fronts set for the finish: 1/2″ drywall, or the 3/4″ stone over 1/2″ backer at West 1.',
        'Holes 3/4″ to 1″ centered in the stud; drilled, never notched; a nail plate wherever a hole edge is closer than 1 1/4″ to a face.',
        'Staples every 4 1/2′ and near each box; two cables at most under one staple.',
        'Every cable labeled at both ends with its circuit and its box.'
      ])+'</div><div><h2>Photo record</h2>'+ul([
        'Each wall in full, then each box close up with a tape in the shot reading along the wall and up from the floor.',
        'The cover-wall backing, the panel side and top exits, the attic bundle at the top plate.',
        'Photos named by wall and box, kept with the plan.'
      ])+note('What stops the cover','<p>A box outside its range, a hole without a needed plate, a spliced bundle, or a cable without a label. Fix it first; the owner decides anything outside a range.</p>','hold')+'</div></div>'+
      '<p><strong>After close-in (part 7)</strong>: devices, plates and the tests. The circuits are landed and connected at the panel in this pass (part 1). <span class="legend"><strong>Bring</strong>: the plan, a tape, a marker, a flashlight, a phone camera, spare labels and nail plates.</span></p>');
  }
  function guidedBeforeClose(d,l){
    return page(d,l,'g-go6-check','Part 6 · Before the walls close','Walk every wall with this page. Tick each line; photograph each box with a tape in the shot.',
      fig(overviewPlan(d),'Every box from part 2 to part 4. Kitchen lights: see Part 5.')+
      '<div class="two even"><div><h2>Wall by wall</h2>'+ul(WALL_CHECKS.map(w=>'☐ <strong>'+w[0]+'</strong>: '+w[2]+'.'))+'</div><div><h2>Every wall</h2>'+ul([
        '☐ Each box inside its range, the measurement on the stud.',
        '☐ The six counter outlets one height above the counter, horizontal.',
        '☐ Box fronts ready for the finish (tile on the range wall).',
        '☐ Plates on close holes; staples near each box.',
        '☐ Labels on both ends of every cable.',
        '☐ Photos: every wall, every box, the cover-wall backing, the panel, the attic bundle.'
      ])+'<h2>If something is wrong</h2><p>Do not cover it. Fix it, or ask the owner if it is outside a range.</p></div></div>',true);
  }

  /* ---------- Part 7: devices after close-in: one table for every device ---------- */
  const DEVICES=[
    ['East 1','#1','20 A GFCI outlet','Pigtail: the feed and the cable on to East 2 share LINE','Horizontal'],
    ['East 2','#1','20 A GFCI outlet','LINE only','Horizontal; last on circuit 1'],
    ['Fridge outlet','#3','Plain 20 A outlet','Direct','Flush box; protected by the AFCI/GFCI breaker'],
    ['South 1','#2 A','20 A GFCI outlet','Pigtail: on to South 2','Horizontal'],
    ['South 2','#2 A','20 A GFCI outlet','LINE only','Horizontal'],
    ['Under-sink, left','#4','20 A GFCI outlet','LINE only; grounds joined with #5','Dishwasher cord. Hots and neutrals of 4 and 5 never touch'],
    ['Under-sink, right','#5','15 A GFCI outlet','LINE only; grounds joined with #4','No disposal installed: the outlet stays for a tenant’s use'],
    ['West 1','#2 B','20 A GFCI outlet','Pigtail: on to West 2','Horizontal; front flush with the stone'],
    ['West 2 (north wall)','#2 B','20 A GFCI outlet','LINE only','Horizontal; flush in drywall'],
    ['Range outlet, right base','#6','15 A GFCI outlet','LINE only','Standard 15 A AFCI breaker; GFCI outlet in right base cabinet. The range plugs in here'],
    ['Hood','#7','Hood wired straight in','From the existing hood box into the hood’s wiring box','Handle lock on breaker 7'],
    ['Future 240 V range box','None now','Blank cover','None','1″ metal conduit stays empty (pull string inside) for potential future 240 V upgrades'],
    ['Kitchen lights','#8','See Part 5','—','—']
  ];
  const deviceTable=()=>table(['Device','Circuit','What goes in','Connection','Anything unusual'],DEVICES);
  const DEVICE_RULES=[
    'Every outlet tamper-resistant. Every GFCI outlet wired on LINE only: its LOAD stays taped.',
    'Breakers in the part 1 order. Circuit 2: cable A and cable B join one pigtail to breaker 2.',
    'Test after the breakers are on: each GFCI outlet trips and resets; each AFCI breaker trips with its test button; the hood runs; the panel directory written to the part 1 order.'
  ];
  /* Wall-box fill, from the box types in the plan data (kitchen_devices box_type) and the entry box's project check
     (24 cu in). Per box: each 12 AWG wire 2 1/4, each 14 AWG 2; each device twice its largest wire; all grounds once
     (the largest); the snap-in connectors once, as the project checker counts them. */
  const WALL_FILL=[
    ['East 1, South 1, West 1','Two 12/2 (in, and on to the next box)','4 wires 9 + device 4 1/2 + grounds 2 1/4 + connectors 2 1/4','18','1-gang deep plastic new-work; West 1: 1-gang adjustable box (or tile ring), flush with the stone'],
    ['East 2, South 2, West 2; fridge','One 12/2','4 1/2 + 4 1/2 + 2 1/4 + 2 1/4','13 1/2','1-gang deep; the fridge 1-gang regular, flush'],
    ['Under the sink','12/2 (4) and 14/2 (5), two outlets','wires 4 1/2 + 4; devices 4 1/2 + 4; grounds 2 1/4; connectors 2 1/4','21 1/2','Deep 2-gang plastic new-work'],
    ['Range outlet','One 14/2','4 + 4 + 2 + 2','12','Deep 1-gang plastic new-work'],
    ['Entry dimmers','Three 14/2, two dimmers','6 wires 12 + 2 dimmers 8 + grounds 2','22 (box 24)','Deep 2-gang plastic new-work'],
    ['Ceiling lights (draft): recessed R1 to R5, sink pendant P1','One or two 14/2; R2 three','By each light’s own junction box listing','—','Each downlight has its own junction box; R2 with three cables: a bonded 4″ square metal box at least 1 1/2″ deep if its box is not marked for three; P1 a metal box rated for the pendant']
  ];
  function builderDevices(d,l){
    return page(d,l,'go7-devices','Part 7: Outlets, Switches & Lights','Every kitchen device in one table, the wall-box fill, then the breakers and the tests.',
      deviceTable()+
      '<h2>Wall-box fill</h2>'+table(['Box','Cables','Count, cu in','Needed, cu in','Box'],WALL_FILL)+'<p class="legend">CEC 314.16(B), section to confirm: each 12 AWG wire 2 1/4 cu in, each 14 AWG 2; each device twice its largest wire; all grounds once; the snap-in connectors once. Use a box marked inside at least the needed volume.</p>'+
      '<div class="two even"><div><h2>For every device</h2>'+ul(DEVICE_RULES)+'</div><div><h2>Plates and finish</h2>'+ul([
        'Plates horizontal on the six counter outlets; plain plates elsewhere.',
        'Range wall: West 1 plate tight to the 3/4″ stone; no gap behind it.',
        'Fridge and range: check each appliance plugs in and pushes back flush.'
      ])+'<h2>Bring</h2><p>The devices and plates in the part 8 takeoff, a GFCI tester, a voltage tester, labels, the panel directory card.</p></div></div>');
  }
  function guidedDevices(d,l){
    return page(d,l,'g-go7-devices','Part 7 · Devices after close-in','Put in every device from the table, turn the breakers on, then test.',
      deviceTable()+
      '<div class="two even"><div><h2>Remember</h2>'+ul(DEVICE_RULES)+'</div><div><h2>Check</h2>'+ul([
        '☐ Every device from the table in, plates on.',
        '☐ Every GFCI outlet trips and resets.',
        '☐ Every AFCI breaker trips with its test button.',
        '☐ Fridge and range plug in and push back flush; the hood runs.',
        '☐ Panel directory written.'
      ])+'</div></div>',true);
  }

  /* ---------- Part 8: decisions, models and manuals, and the takeoff ---------- */
  const OWNER_SHORT={'Outlet on the north (entry) wall':'One outlet, or none where cabinets cover the wall','Dishwasher model':'A 24″ finished-front model, still to choose','Range protection':'A GFCI outlet (suggested), or an AFCI/GFCI breaker with a plain outlet','Outlet on the step wall':'One outlet near the step corner, or none','Light layout':'Draft: 5 recessed + sink pendant; set by the owner once the cabinets are in','Pendant fixture':'Model and hang height still to choose','Dimmer model':'Two plain dimmers; model still to choose'};
  const ownerShort=()=>table(['Choice','The options, in short','Part'],OWNER.map(o=>[o.what,OWNER_SHORT[o.what]||o.options,String(o.go)]));
  const DECIDED=[
    ['Panel order','Subpanel spaces 1 to 20 in the part 1 order, no gaps','1'],
    ['One pass','Circuits 1 to 8 and 11 to 14 and the room-light feeds pulled, landed and connected now; no Stage 2 hold; Conduits A and D not installed','1'],
    ['Circuit 2','Counter #2. Splits in the panel: cable A to the south wall, cable B up with 6 and 7','1, 3, 4'],
    ['The bundle','2 cable B, 6 and 7 unbroken across the attic; no south or west kitchen attic box','4'],
    ['Counter outlets','Each its own GFCI outlet on LINE only, horizontal, placed within the code limits','2–4'],
    ['Counter outlet heights','Centers 42″ up on the fridge and sink walls; West 1 and West 2 at 39 1/2″, under the stone ledge; West 2 on the north wall, 5 3/4″ east of the bare west wall studs (5 1/2″ to 6 1/2″), reach 23 1/2″ or less','2–4'],
    ['Fridge outlet','Its own circuit; a flush box near the north edge, 12″ up; protected at the breaker','2'],
    ['Sink','33″ sink base at 75″–108″, centre 91 1/2″ from the SE corner (follows the cabinet order; confirm when the cabinets are set); under-sink box at 78 1/2″–80″, inside the sink base, never behind the dishwasher (51″–75″)','3'],
    ['Disposal','None installed; circuit 5 and the right under-sink outlet go in for a tenant’s use; no wall switch','3'],
    ['Range outlet','In the right base: standard 15 A AFCI breaker + 15 A GFCI outlet; the range’s 4′ cord passes in low on its side','4'],
    ['Subpanel exits &amp; framing','1 &amp; 3 lower north (left from kitchen); 80 A feeder high south-side KO; bottom cables stay in listed connectors; doorframe studs non-structural; recessed-blocking cables 1-1/4″+ behind stud faces','1, 2'],
    ['Hood box','Stays as installed; the hood wired straight in','4'],
    ['Boxes','Plastic new-work boxes, snap-in connectors; the attic boxes and the range box metal','All'],
    ['Kitchen lights','Kitchen Light Box (4-11/16″ metal; the four room-light feeds spliced now); 2 plain entry dimmers: Dimmer 1 recessed lights, Dimmer 2 sink pendant. Light positions are a draft, not fixed','5'],
    ['Future 240 V range','Empty 1″ EMT down range wall + empty 1-1/4″ Conduit B (no wire now; for potential future 240 V upgrades using stranded THHN/THWN-2)','1, 4']
  ];
  const MODELS=[
    ['Subpanel','Eaton BRP20L125G','Eaton catalog CA08100002E, p. 33','Knockout spots, top and south side (part 1); undimensioned, so tape-check each on the panel'],
    ['Range','Viking VGCC5304BSS, 30″ gas','Installation manual','Its own circuit; a 4′ cord, low at the back (pages 8, 12, 13), into its outlet low in the right base; page 4 advises against a GFCI breaker (part 4)'],
    ['Hood','Zephyr Savona ZSA-E30AS, 30″ wall chimney','Installation manual and spec sheet','Wired straight in from the hood box; the chimney cover space the cable runs in'],
    ['Fridge','Haier QJS15HYRFS, 28″ counter depth','Installation manual (p. 8); dimension sheet','Its own grounded outlet, no extension cord, 2″ gap at the back'],
    ['Dishwasher','24″ finished front; model open','When chosen','Cord reach to the left under-sink outlet'],
    ['Breakers','Type BR AFCI and AFCI/GFCI, handle lock for 7','Breaker spec sheets','Fit the Subpanel; the handle lock keeps the hood circuit off for service'],
    ['GFCI outlets','Slim self-test tamper-resistant, 20 A and 15 A','Installation leaflet','Slim body leaves room in the box for the joins']
  ];
  const modelsTable=()=>table(['Item','Model','Manual','What it sets in this plan'],MODELS);
  function takeoffRows(d){
    const r=n=>route(d,n),rows=[
      ['#1','Yellow 12/2','Panel to East 1, East 1 to East 2',r(1).cut_length_ft],
      ['#2 cable A','Yellow 12/2','Panel to South 1, on to South 2',r(2).cable_a_cut_length_ft],
      ['#2 cable B','Yellow 12/2','Panel, attic, West 1',r(2).cable_b_cut_length_ft],
      ['#2, West 1 to West 2','Yellow 12/2','Level round the northwest corner',r(2).w1_w2_cut_length_ft],
      ['#3','Yellow 12/2','Panel to the fridge outlet',r(3).cut_length_ft],
      ['#4','Yellow 12/2','Panel to the under-sink box',r(4).cut_length_ft],
      ['#5','White 14/2','Panel to the under-sink box',r(5).cut_length_ft],
      ['#6','White 14/2','Panel, attic, range outlet (right base)',r(6).cut_length_ft],
      ['#7','White 14/2','Panel, attic, hood box',r(7).cut_length_ft],
      ['#8','White 14/2','Panel, Kitchen Light Box, entry dimmers (the light runs are measured once the layout is set)',r(8).cut_length_ft]
    ];
    const sum=c=>rows.filter(x=>x[1]===c).reduce((a,x)=>a+x[3],0);
    return {rows:rows.map(x=>[x[0],x[1],x[2],'about '+x[3]+' ft']),y:sum('Yellow 12/2'),w:sum('White 14/2')};
  }
  const withWaste=n=>Math.ceil(n*1.15);
  function cableTakeoff(d){
    const t=takeoffRows(d);
    return table(['Circuit','Cable','From and to','Plan length'],t.rows.concat([
      ['Yellow 12/2, total','','Circuits 1 to 4','about '+t.y+' ft; with 15% waste '+withWaste(t.y)+' ft'],
      ['White 14/2, total','','Circuits 5 to 8','about '+t.w+' ft; with 15% waste '+withWaste(t.w)+' ft']
    ]))+'<p class="legend">Plan lengths come from the drawing; check each against a pull string. 11 to 14: yellow 12/2 home runs from their attic boxes, not counted here.</p>';
  }
  const PARTS=[
    ['Breakers','20 A AFCI ×3 (1, 2, 4); 20 A AFCI/GFCI ×1 (3); 15 A AFCI ×4 (5, 6, 7, 8); one handle lock (7)'],
    ['GFCI outlets','20 A ×7 (East 1, East 2, South 1, South 2, West 1, West 2, under-sink left); 15 A ×2 (under-sink right, range in right base)'],
    ['Plain outlets','20 A ×1 (fridge); tamper-resistant'],
    ['Dimmers','Plain wall dimmers ×2 (recessed lights, sink pendant); model open'],
    ['Wall boxes','1-gang deep plastic new-work ×5 (counter outlets); 1-gang adjustable ×1 (West 1, flush with the stone); 1-gang flush ×1 (fridge); deep 1-gang ×1 (range outlet, in the right base); deep 2-gang ×2 (under the sink; entry dimmers); ceiling lights: counted once the owner sets the layout (draft: 5 recessed downlights with their own junction boxes, 1 metal pendant box); hood box: none, it stays'],
    ['Panel conduits','1-1/4″ EMT 1 or 2 × 10 ft (B, and C if run; not yet decided); couplings; connectors and straps; washers; pull strings'],
    ['Attic metal boxes','Kitchen Light Box 4-11/16″ × 2-1/8″ (42 cu in; the four room-light feeds spliced now) + JB-CONDUIT-B 6″ × 6″ × 4″ (and JB-CONDUIT-C if run), blank covers, ground screws, backer board'],
    ['Future 240 V upgrade','Empty 1″ EMT down the range wall, connectors, straps, covered metal box, pull string (stays empty now)'],
    ['Plates','Horizontal plates ×6; a 2-gang plate for the dimmers; plain plates for the rest'],
    ['Small parts','Snap-in connectors at every box entry (the light boxes counted once the layout is set) and the panel count in part 1; lever connectors; nail plates, fire caulk, staples, labels']
  ];
  const partsTable=()=>table(['Part','Count'],PARTS.concat([['Top plate','Steel strap ×1 across the plate over the 1-1/4″ conduit holes']]));
  function builderReference(d,l){
    const s1=page(d,l,'go8-decisions','Part 8: Decisions & Appliance Manuals','What is decided, the owner’s open choices, and the manuals that set the plan.',
      '<h2>Decided</h2>'+table(['Decision','What it is','Part'],DECIDED)+
      '<h2>Owner choices still open</h2>'+ownerShort()+'<p class="legend">Each is drawn as options in its part; the rough-in there goes in either way.</p>'+
      '<h2>Models and manuals</h2>'+modelsTable());
    const s2=page(d,l,'go8-takeoff','Part 8: Cable & Supplies Takeoff','Every kitchen cable by circuit and the parts count for circuits 1 to 8. Check stock on hand before ordering.',
      '<h2>Cable, by circuit</h2>'+cableTakeoff(d)+
      '<h2>Parts</h2>'+partsTable()+
      '<p class="legend">Every field decision, with its start, is listed on sheet 2 and in full in its part.</p>');
    return s1+s2;
  }
  function guidedReference(d,l){
    const s1=page(d,l,'g-go8-models','Part 8 · Appliance models and manuals','Which appliances and parts this plan was drawn for, and what each manual sets. Keep the manuals with the plan.',
      modelsTable()+
      '<h2>Still the owner’s choice</h2>'+ul(OWNER.map(o=>'<strong>'+o.what+'</strong> (part '+o.go+'): '+(OWNER_SHORT[o.what]||o.options)))+
      '<h2>Decided</h2>'+ul(DECIDED.map(x=>'<strong>'+x[0]+'</strong>: '+x[1]+'.')),true);
    const s2=page(d,l,'g-go8-takeoff','Part 8 · Cable and parts takeoff','How much cable each circuit takes, and the parts count for the kitchen.',
      '<h2>Cable for each circuit</h2>'+cableTakeoff(d)+
      '<h2>Parts</h2>'+partsTable(),true);
    return s1+s2;
  }

  /* ---------- Guided Plan: one step per part ---------- */
  function guidedGo0(d,l){
    const s1=page(d,l,'g-go0-design','Part 0 · What you are building','Before any drilling: what the finished kitchen electrical is, its parts, and the order of the work.',
      fig(overviewPlan(d),'The finished kitchen, north up. Squares are boxes; circles are ceiling lights.')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        'The <strong>Subpanel</strong> sits on the dining side of the fridge wall. Every kitchen cable starts there.',
        'Six <strong>counter outlets</strong>, each a GFCI outlet (Test and Reset buttons), sideways, 8″ above the counter.',
        'Two GFCI outlets under the sink: dishwasher and disposal.',
        'A plain outlet behind the fridge; the range plugs in inside the right base; the hood wired straight in.'
      ])+'</div><div><h2>How the work is grouped</h2><p>One step per part.</p><ol>'+GOES.filter(g=>g[0]!=='Later').map(g=>'<li value="'+g[0]+'"><strong>'+g[1]+'</strong>: '+g[3]+'</li>').join('')+'</ol></div></div>'+
      '<p><strong>Cable for each circuit</strong>: '+[1,2,3,4,5,6,7,8].map(n=>'#'+n+' '+B.wirePill(d,n,l).replace(' Cu NM-B',' cable ('+(n<=4?'20':'15')+' A)')).join(' · ')+'</p>',true);
    const fl=FIELD.slice().sort((p,q)=>p.go-q.go).map(f=>[String(f.go),f.what,f.brief||f.start]),h=Math.ceil(fl.length/2);
    const s2=page(d,l,'g-go0-start','Part 0 · Before you start','Set your zero, your floor reference and your boxes. Every later step uses them.',
      '<div class="two even"><div><h2>1. Find your starting corner</h2><p>Enter from the hall and face the sink. The inside southeast corner, where the two cabinet runs meet, is where you measure the fridge wall and the south wall from. Write “SE 0” on tape on both walls.</p><h2>2. Set your floor reference</h2><p>The finished floor is not down yet. Measure a sample of the whole build-up (about ¾″): that is t. Mark from the bare subfloor at plan height plus t: a box at 44″ is marked at 44 ¾″.</p></div><div><h2>3. Know your boxes</h2><p>Every new box is a <strong>plastic new-work box</strong>, nailed to a stud or blocking. A plastic <strong>snap-in connector</strong> holds each cable where it enters or leaves.</p><h2>Field tip</h2><p>A spot shown with a range is yours to set on site, inside that range. Start at the suggested spot; move only if something is in the way.</p></div></div>'+
      fig(floorSection(),'Plan heights are above the finished floor.','fig-mid')+
      '<h2>Spots you set on site</h2><div class="two even"><div>'+table(['Part','What','Start at'],fl.slice(0,h))+'</div><div>'+table(['Part','What','Start at'],fl.slice(h))+'</div></div>'+
      '<p class="legend"><strong>Bring</strong>: two tapes, a cross-line laser, painter’s tape, a marker, a floor sample.</p>',true);
    return s1+s2;
  }
  function guidedFridge(d,l){
    const s1=page(d,l,'g-go2-boxes','Part 2 · Fridge wall: set the boxes and runs','Face the fridge wall. Measure along the wall from the SE corner on your right, and up from the counter for the counter outlets.',
      fig(eastZones(d),'Start at the dark mark. Move only inside the light box or the tan band.')+
      '<div class="two even"><div><h2>Boxes</h2>'+ul([
        '<strong>East 1</strong>, sideways. Start 10″ from the corner, 8″ above the counter (44″ up).<br>Along the wall: 4″ to 18″ from the corner.<br>Height: 6″ to 12″ above the counter (42″ to 48″ up).',
        '<strong>East 2</strong>, sideways, over the drawer base. Start 45″, 8″ above the counter.<br>Along the wall: 30″ to 52″, within 48″ of East 1.<br>Height: 6″ to 12″ above the counter.',
        '<strong>Fridge outlet</strong>, upright, a regular flush box behind the fridge. Start 78″, center 12″ above the finished floor, near the north edge of the fridge space so it can be reached.<br>Along the wall: 68″ to 79″.<br>Height: 12″, set.'
      ])+'</div><div><h2>Runs</h2>'+ul([
        '<strong>Circuit 1</strong>: start 34″ up. Panel bay south to East 1; a second cable from East 1 back north under the panel to East 2.',
        '<strong>Circuit 3</strong>: start 24″ up. Panel bay north along its 24″ run, then down to the fridge box at 12″.',
        'Either may move between 24″ and 34″, behind the base cabinets. Stay 2″ from the part 3 row at 30″ and out of the strip behind the panel.',
        'A 1″ hole in the middle of each stud; gauge block on both faces; closer than 1 1/4″, a steel nail plate.'
      ])+'<h2>Why</h2><p>Code: no counter point more than 24″ from an outlet, and no box more than 20″ above the counter. Fridge manual: its own grounded outlet, no extension cord.</p></div></div>',true);
    const s2=page(d,l,'g-go2-pull','Part 2 · Fridge wall: pull, label and check','Pull both cables one at a time and check the part before moving on.',
      fig(runPicture([['#1 · 20 A · yellow 12/2',[['East 1','10″ north'],['East 2','45″ north']]],['#3 · 20 A · yellow 12/2',[['Fridge outlet','78″ north']]]],null,'Run picture of part 2'),'Each cable, from the panel to its boxes in order.')+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Leave the panel through bottom knockouts, each cable in a snap-in connector. Never through the back of the panel.',
        'Circuit 1: panel to East 1, then a second cable East 1 to East 2.',
        'Circuit 3: panel to the fridge box.',
        'Staple within 8″ of each box; never more than two cables under one staple.'
      ])+'<h2>Label</h2><p>Both ends of every cable: circuit number and where it goes. A 36″ coil at the panel.</p></div><div><h2>Check</h2>'+ul([
        'Each box inside its range, the measurement written on the stud.',
        'East 1 and East 2 at the same height above the counter.',
        'Nail plates where a hole is close to a face, and behind the cabinet rails.',
        'Nothing in the strip behind the panel.'
      ])+'<h2>Bring</h2><p>Compact impact driver (or right-angle drill), 1″ stubby auger bit (1/4″ hex), gauge block, nail plates, yellow 12/2, three 1-gang plastic new-work boxes, snap-in connectors, staples, labels, eye and ear protection.</p></div></div>'+
      '<h2>Decided on site in this part</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===2&&!f.box).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2;
  }
  function guidedSouth(d,l){
    const s1=page(d,l,'g-go3-plan','Part 3 · South wall (sink)','One part: circuit 2 cable A and circuits 4 and 5 leave the panel bottom, share one row of holes at about 30″, go through the SE corner and west behind the base cabinets. Set the three sink wall boxes.',
      fig(splitPicture('south'),'Circuit 2 splits inside the panel: cable A comes this way; cable B goes up with 6 and 7 in part 4.')+
      quote('all the circuits on this wall should do the same')+
      '<div class="two even"><div><h2>The order</h2><ol><li>Identify every pipe.</li><li>Mark the three boxes on tape.</li><li>Drill the row along the fridge wall.</li><li>Drill through the corner.</li><li>Drill the row along the south wall.</li><li>Nail the boxes.</li><li>Pull, label and check.</li></ol></div><div><h2>Before you drill</h2>'+ul([
        'Every pipe found and named; an unknown pipe treated as gas.',
        'Laser line at 30″ above the finished floor (30 ¾″ above bare wood). Range 28″ to 32″, below the boxes and clear of the pipe at about 20″; keep one height.',
        'The part 2 holes for circuits 1 and 3 found: stay 2″ away.',
        'Brace, siding depth and nails checked at the corner; eye protection on.'
      ])+'</div></div>',true);
    const s2=page(d,l,'g-go3-corner','Part 3 · Drill the row and the corner','One row of holes carries cable A, 4 and 5 through the SE corner framing. Follow every corner step.',
      quote('we would probably best go horizontally even through the corner joist if possible')+
      
      
      '<div class="two wide-fig"><div><h2>Drill the row</h2>'+ul([
        'A 1″ hole in the middle of each stud; line the holes up with the laser so the cables pull straight.',
        'Gauge block on both faces; closer than 1 1/4″, a steel nail plate.',
        'Fridge wall: stay clear of the strip behind the panel, 13″ to 27 1/2″ from the corner and from 53″ up.'
      ])+note('If it cannot be drilled','<p>Stop and tell the owner. She decides; no notching, no new route.</p>','hold')+'<p><strong>Check</strong>: a string pulls through the corner without binding.</p></div><div>'+fig(holeNarrow(),'One hole, on the side of the stud.','fig-small')+'</div></div>',true);
    const s3=page(d,l,'g-go3-sink','Part 3 · Set the sink wall boxes','Face the south wall. Measure along the wall from the SE corner on your left, and up from the counter. These boxes need the most care.',
      quote('i’m most worried about the placement of the sink boxes')+quote('placed to be according to code. also make them horizontal')+
      fig(sinkZones(d),'Facing the south wall, SE corner on your left. Teal: the row and the cables. Start at the dark mark; move only inside the light box.')+
      '<div class="two even"><div><h2>Set them</h2>'+ul([
        '<strong>South 1</strong>, sideways. Start 30″ from the corner, measured around the pipe, 8″ above the counter.<br>Along the wall: 27″ to 38″.<br>Height: 6″ to 12″ above the counter, the same as East 1 and East 2.',
        '<strong>South 2</strong>, sideways. Start 55″, 8″ above the counter.<br>Along the wall: 48″ to 58″.<br>Height: 6″ to 12″ above the counter.',
        '<strong>Under-sink box</strong>, a deep 2-gang box inside the sink base. Start 76″, 15″ up.<br>Along the wall: 74″ to 82″, never behind the dishwasher.<br>Height: 14″ to 20″ up.'
      ])+'</div><div><h2>Field tip</h2><p>If South 1 has to move toward 38″, move East 1 toward the corner so the two still add up to 48″ or less.</p><h2>Why</h2><p>Code: no counter point more than 24″ from an outlet, no box more than 20″ above the counter.</p></div></div>',true);
    const s4=page(d,l,'g-go3-pull','Part 3 · Why here, then pull, label and check','Why the boxes can only go here, then pull the three cables one at a time and check the part.',
      fig(sinkPhoto(),'Facing south, before cover. The marks are approximate; the tape decides.','fig-mid')+
      ul([
        'The sink is set at 87″; the cabinets leave no better layout. Nothing fits under the window.',
        'A door casing still goes in by the rear door, and there is no space at all right of the window: stay clear of both.',
        'So both outlets go on new blocking in the wall that covers the old pie-safe recess.'
      ])+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Out the panel bottom, one snap-in connector per cable.',
        'Cable A: panel, through the corner, South 1, then on to South 2. Its panel end waits in its coil.',
        'Circuits 4 and 5: panel, through the corner, down into the under-sink box, 4 on the left, 5 on the right.',
        'Three cables per hole, no more; no foam. Staples within 8″ of each box, two cables at most under one.'
      ])+'</div><div><h2>Check</h2>'+ul([
        'All three boxes inside their ranges, measurements on the studs.',
        'Plates on close holes and behind every cabinet rail; fire caulk in any hole through fire blocking.',
        'Under the sink: only the grounds of 4 and 5 join; hots and neutrals apart and tagged.',
        'Each cable loose around the corner; labels at both ends.'
      ])+'</div></div>'+
      '<p><strong>Disposal, the owner’s choice</strong>: A, a disposal on an air push button by the faucet; the button only pushes air to a control box under the sink, which plugs into the right outlet. B, no disposal. Either way circuit 5 and the right outlet go in now.</p>'+
      '<p class="legend"><strong>Bring</strong>: right-angle drill, long 1″ nail-tolerant bit, gauge block, flashlight and mirror, nail plates, fire caulk, yellow 12/2 and white 14/2, two 1-gang and one deep 2-gang plastic new-work box, 2×4 blocking, snap-in connectors, staples, pull string, labels, eye and ear protection.</p>',true);
    return s1+s2+s3+s4;
  }

  /* DECIDED, MODELS, PARTS and cableTakeoff are also read by guided.js for the Guided Plan end pages. */
  const API={BREAKER_DIRECTORY,breakerDirectoryHtml,panelSchedule,EAST_COUNTER_HOME,eastCounterPath,BREAKER_MARKS,BREAKER_KEY,FEEDER_HOLD,FEEDER_CHECK,NORTH_FIT,atticRow,panelRomexSvg,panelBackSvg,FIELD,OWNER,GOES,DECIDED,MODELS,PARTS,OWNER_SHORT,cableTakeoff,builderGo0,builderPanel,builderFridge,builderSouth,guidedGo0,guidedPanel,guidedFridge,guidedSouth,builderWest,guidedWest,builderBeforeClose,guidedBeforeClose,builderDevices,guidedDevices,builderReference,guidedReference};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGoes=API;
})(typeof window==='undefined'?globalThis:window);

/* ---------- Interactive Plan additions (R14). Additive only: nothing above this line changes.
   1. `ctl` on each FIELD row: the numbers the live control needs. Every number is printed in that row's own
      words (range, start or what sets the limit); tests/test_kitchen_electrical_interactive.py checks it.
   2. `es` on each FIELD and OWNER row: the Spanish words, taken from the Guided Plan Spanish edition (diy-es.html)
      where it prints them, so the Interactive Plan speaks the same crew Spanish.
   Read by interactive.js through KitchenGoes. ---------- */
(function(root){
  'use strict';
  const G=(typeof module!=='undefined'&&module.exports&&module.exports.FIELD)?module.exports:root.KitchenGoes;
  if(!G||!G.FIELD)return;
  const CTL={
    'East 1 position':{id:'E1',kind:'box',wall:'east',min:4,max:18,start:10},
    'East 2 position':{id:'E2',kind:'box',wall:'east',min:30,max:52,start:45},
    'Fridge outlet':{id:'REF-1',kind:'box',wall:'east',min:68,max:79,start:78,hmin:12,hmax:12,hstart:12},
    'Counter outlet heights':{id:'counterH',kind:'height',min:6,max:6,start:6,codeMax:20,west:3.5},
    'Runs for circuits 1 and 3':{id:'runs12',kind:'runs',min:24,max:34,start1:34,start2:24,clear:2,strip:53},
    'South 1 position':{id:'S1',kind:'box',wall:'south',min:27,max:38,start:30},
    'South 2 position':{id:'S2',kind:'box',wall:'south',min:48,max:58,start:55},
    'Sink wall outlet height':{id:'counterH',kind:'same'},
    'Under-sink box':{id:'DW-GD',kind:'box',wall:'south',min:78.5,max:80,start:79,hmin:14,hmax:20,hstart:15},
    'Drilled row height':{id:'row',kind:'level',min:28,max:32,start:30,clear:2},
    'Holes through the top plate above the panel':{id:'holes',kind:'holes',max:4},
    'West 1 and West 2 positions':{id:'W',kind:'pair',wall:'west',boxes:[{id:'W1',min:4,max:14,start:9},{id:'W2',wall:'north',min:5.5,max:6.5,start:5.75}]},
    'Range outlet, in the right base':{id:'RG-CAB',kind:'box',wall:'west',min:50,max:64,start:52,hmin:12,hmax:20,hstart:12},
    'Cable B cut-over, West 1 to West 2':{id:'cutB',kind:'level',min:39.5,max:39.5,start:39.5,block:40.25},
    'Attic path for the bundle':{id:'attic',kind:'choice'},
    'Range-wall conduit and covered box':{id:'conduit',kind:'fixed',at:42,up:6},
    'Where circuits 11 to 14 splice in the attic':{id:'stage2box',kind:'note'},
    /* Part 5, the lights: read in the Interactive Plan from the Guided pages, no live control. */
    'Kitchen Light Box':{id:'LT-ATTIC',kind:'note'},
    'Entry dimmer box':{id:'LT-ENTRY',kind:'note'},
    'Each light hole, inside its draft range':{id:'LT-HOLE',kind:'note'},
    'Attic path of each run':{id:'LT-PATH',kind:'note'},
    'Holes through the top plate of the entry wall':{id:'LT-HOLES',kind:'note'}
  };
  const ES={
    'East 1 position':{what:'Posición de Este 1',range:'De 4″ a 18″ al norte de la esquina SE, y Este 1 más Sur 1 (cada uno medido desde la esquina) no más de 48″',governs:'Código: cada punto de la cubierta a no más de 24″ de un contacto, medido a lo largo del muro y dando vuelta en la esquina',start:'10″',who:'Electricista, dentro del rango'},
    'East 2 position':{what:'Posición de Este 2',range:'De 30″ a 52″ al norte de la esquina SE, y a no más de 48″ de Este 1',governs:'Código: 24″ de alcance hasta el espacio del refrigerador en 54″',start:'45″',who:'Electricista, dentro del rango'},
    'Fridge outlet':{what:'Contacto del refrigerador',range:'De 68″ a 79″ al norte de la esquina SE, cerca del borde norte (izquierdo) del espacio del refrigerador, detrás del refrigerador; centro a 12″ sobre el piso terminado, caja al ras',governs:'Manual del refrigerador: su propio contacto con tierra física, sin extensión, 2″ de espacio atrás, por eso una caja al ras. La propietaria: cerca del borde norte, para alcanzarlo; centro a 12″ de alto',start:'78″, 12″ de alto',who:'Electricista, a lo largo del muro dentro del rango; la altura ya está fijada'},
    'Counter outlet heights':{what:'Alturas de los contactos de cubierta',range:'Este 1, Este 2, Sur 1, Sur 2: centro a 6″ sobre la cubierta (42″ sobre el piso con una cubierta de 36″). Oeste 1 y Oeste 2: centro a 3 1/2″ sobre la cubierta (39 1/2″ de alto), bajo la repisa de piedra. La tapa libre del borde de la piedra o del azulejo',governs:'La propietaria: estas alturas ya están fijadas. Código: caja a no más de 20″ sobre la cubierta. Si la cubierta no es de 36″, mide desde la cubierta real',start:'6″ sobre la cubierta (42″ de alto); muro de la estufa 3 1/2″ sobre la cubierta (39 1/2″ de alto)',who:'Fijadas por la propietaria; el electricista revisa la altura de la cubierta'},
    'Runs for circuits 1 and 3':{what:'Recorridos de los circuitos 1 y 3',range:'CTR 1 (#1) sale por el costado norte inferior (izquierdo desde la cocina), baja fuera de la franja y cruza al sur a 24″–34″ hasta Este 1; el tramo Este 1–Este 2 va a nivel a 42″. REF (#3) sale por el costado norte inferior en sus propios barrenos a 24″–34″. Al menos a 2″ de la fila de 30″; fuera de la franja del subtablero (53″+)',governs:'Código: borde del barreno a 1 1/4″ de cada cara del poste o placa de acero de 1/16″; cables sobre bloque hundido a 1 1/4″+ detrás de los postes. Franja del subtablero: regla de la propietaria',start:'CTR 1: 34″ (34¾″ en subpiso). Este 1–Este 2: 42″. REF: 24″',who:'Electricista, dentro del rango'},
    'South 1 position':{what:'Posición de Sur 1',range:'De 27″ a 38″ al oeste de la esquina SE, en el muro nuevo que tapa la alacena, medido rodeando el tubo',governs:'Código: 24″ de alcance, junto con Este 1 dando vuelta en la esquina. El cuarto: el tubo a aprox. 20″, el muro nuevo desde 26″',start:'30″',who:'Electricista, dentro del rango'},
    'South 2 position':{what:'Posición de Sur 2',range:'De 48″ a 58″ al oeste de la esquina SE, en el muro nuevo que tapa la alacena',governs:'Código: 24″ de alcance hasta el gabinete de la tarja en 75″. El cuarto: el muro nuevo termina en 59″',start:'55″',who:'Electricista, dentro del rango'},
    'Sink wall outlet height':{what:'Altura de contactos del muro de la tarja',range:'La misma altura que Este 1 y Este 2 en la parte 2: centro a 6″ sobre la cubierta (42″ de alto)',governs:'La propietaria: la altura ya está fijada. Código: parte de arriba de la caja a no más de 20″ de la cubierta',start:'6″ sobre la cubierta (42″ de alto)',who:'Fijada por la propietaria; igual que en la parte 2'},
    'Under-sink box':{what:'Caja bajo la tarja',range:'De 78 1/2″ a 80″ al oeste de la esquina SE, dentro del gabinete de la tarja de 33″ (de 75″ a 108″; según el pedido de gabinetes, confirmar al colocarlos), al este del desagüe; centro de 14″ a 20″ de alto',governs:'SPEC: completa dentro del gabinete (tapa de unas 4 9/16″; costado este en 75″ a 75 3/4″); objetivo 79″, nunca menos de 78 1/2″; según el gabinete entregado o el dibujo final del proveedor; nunca tras el lavavajillas; con el plomero, libre de alimentaciones y sifón. Sin triturador: contacto derecho para el inquilino',start:'79″, 15″ de alto',who:'Electricista, dentro del rango'},
    'Drilled row height':{what:'Altura de la ruta a 30″',range:'De 28″ a 32″, una sola ruta a nivel para el cable A, 4 y 5: engrapada detrás de los postes nuevos de 3 1/2″ del muro falso en la cavidad vacía, o barrenos centrados en postes sólidos (3/4″ para 1 cable, 7/8″ a 1″ para 2, 1″ para 3 máx.), al menos a 2″ de los barrenos de los circuitos 1 y 3',governs:'El cuarto: debajo de los contactos, lejos del tubo a aprox. 20″ (identifícalo primero) y tiros muertos (lejos del metal; sellar cavidad arriba y abajo). Código: borde del barreno a 1 1/4″ de la cara o placa de acero de 1/16″ clavada',start:'30″',who:'Electricista, dentro del rango'},
    'Holes through the top plate above the panel':{what:'Barrenos en la solera superior arriba del subtablero',range:'Sellados con sellador contra fuego; hasta cuatro cables de 2 conductores en un barreno sellado (ocho conductores al 70%, nunca arriba del valor de 60 °C: el 12/2 sigue dando 20 A, el 14/2 15 A); cinco o más necesitan otro barreno; un barreno para cada tubo',governs:'Código: tres o más cables en un mismo barreno sellado se reducen juntos (la regla de cables agrupados); sellador contra fuego en cada barreno de la solera superior hacia el ático',start:'En el extremo norte, junto al montante, el paquete (cable B, 6, 7) y 8, cada uno en su barreno; 11 a 14 en dos barrenos, dos cables por barreno; un barreno para cada tubo de reserva (B, y C si se pone); 9 y 10 (contratista de HVAC) en un barreno en el extremo sur',who:'Electricista, dentro de los límites'},
    'West 1 and West 2 positions':{what:'Posiciones de Oeste 1 y Oeste 2',range:'Oeste 1: de 4″ a 14″ al norte del quiebre, sobre el gabinete bajo izquierdo; el único hueco en la franja de piedra de 9″. Oeste 2: en el muro norte, centro a 5 3/4″ al este de los postes sin forrar del muro oeste, de 5 1/2″ a 6 1/2″ desde los postes, nunca más (unas 4 1/8″ a 5 1/8″ desde la cara terminada de la piedra). Los dos con centro a 3 1/2″ sobre la cubierta (39 1/2″ de alto), bajo la repisa de piedra. Oeste 2 en bloque 2× nuevo, nunca en el poste de la esquina; poste de esquina a más de 4 1/2″ de los postes sin forrar del muro oeste: detente y pregunta antes de cortar',governs:'Código: cada tramo de cubierta de 12″ o más lleva un contacto, cada punto a no más de 24″ por el muro, caja a no más de 20″ sobre la cubierta. Alcance: 18 1/4″ (fin de la cubierta del lado de la estufa al muro norte terminado) más la cara terminada de la piedra al centro de Oeste 2, unas 22 5/8″, 23 1/2″ o menos (máximo del código 24″); antes de cerrar, el electricista mide ambos tramos desde la estructura, suma los acabados (muro norte tablaroca de 1/2″; muro oeste unas 1 3/8″ de base, mortero y piedra) y anota la suma terminada. La propietaria: Oeste 2 pasa al muro norte; los dos bajo la repisa de piedra. Lejos de los lados de la estufa',start:'Oeste 1 a 9″; Oeste 2 a 5 3/4″ al este de los postes sin forrar del muro oeste; los dos a 39 1/2″ de alto',who:'Electricista, dentro del rango; las alturas ya están fijadas'},
    'Range outlet, in the right base':{what:'Contacto de la estufa, en el gabinete derecho',range:'En el fondo del gabinete bajo derecho (de 48″ a 66″ al norte del quiebre): de 50″ a 64″; centro de 12″ a 20″ de alto, lejos de las correderas de los cajones, al alcance con la puerta abierta',governs:'La propietaria: la estufa se conecta dentro del gabinete derecho; el izquierdo tiene la conexión del gas. Manual de la estufa (Viking VGCC5304BSS): un cordón de 4′ (páginas 8 y 12) que sale de la estufa en una franja de 4 3/8″ de alto a lo largo del piso del hueco de la estufa (página 13) y entra al gabinete derecho abajo, por su costado; por eso la caja va abajo, cerca del lado de la estufa',start:'52″, 12″ de alto',who:'Electricista, dentro del rango'},
    'Cable B cut-over, West 1 to West 2':{what:'Cruce del cable B, de Oeste 1 a Oeste 2',range:'A nivel a 39 1/2″ desde Oeste 1 por el centro de cada montante, dando vuelta en la esquina noroeste (postes de la esquina barrenados al centro) hasta Oeste 2 en el muro norte; debajo del bloque de 2×6 de la repisa de piedra (40 1/4″ de alto; 41″ en el espacio de Oeste 1)',governs:'Código: placa protectora de acero si el borde del barreno queda a menos de 1 1/4″ de la cara del montante; las placas van debajo del bloque para que los tornillos de las escuadras agarren madera. Lejos de la salida de gas',start:'39 1/2″, la altura de la caja',who:'Electricista; la altura ya está fijada'},
    'Attic path for the bundle':{what:'Ruta del paquete en el ático',range:'En diagonal por barrenos a media altura de las viguetas si es más corto, o a lo largo de ellas. Barrenos a 2″ mín. de arriba y abajo, borde a 1 1/4″ del canto, de 1″ para el paquete (3/4″ para un cable), nunca más de un tercio del peralte, fuera de los extremos de apoyo',governs:'Límites del SPEC para el ático. Sin caja en el ático, sin empalme en el ático',start:'En diagonal, si es más corta',who:'Electricista'},
    'Range-wall conduit and covered box':{what:'Tubo EMT y caja tapada del muro de la estufa',range:'Un tubo EMT vacío del ático, bajando por el muro de la estufa, a una caja metálica tapada tras la estufa, lejos de la salida de gas; con cordón guía',governs:'SPEC: los conductores de la futura estufa van después, THHN/THWN-2 de varios hilos en tubo todo el trayecto, nunca cable Romex (NM-B)',start:'Tubo EMT de 1″; caja a aprox. 42″, 6″ de alto',who:'Electricista'},
    'Where circuits 11 to 14 splice in the attic':{what:'Dónde se empalman en el ático los circuitos 11 a 14',range:'En una caja de conexiones metálica arriba del aislamiento, al alcance desde la pasarela del ático, fijada al costado de una vigueta, aterrizada, del tamaño que pida el llenado',governs:'Código: las cajas de conexiones quedan accesibles sin abrir una superficie terminada',start:'Ahora: la caja común (11, 12), la del baño (13) y la de lavandería (14); cada línea directo a su espacio',who:'Electricista'},
    'Kitchen Light Box':{what:'Caja de luces de la cocina',start:'Al extremo norte de la fila de cajas arriba del subtablero',range:'Caja metálica de 4-11/16″ × 2-1/8″ (42 pulg³), al extremo norte de la fila de cajas, en la tabla de respaldo arriba del subtablero (parte 1); arriba del aislamiento, la parte de arriba a 1 1/2″ o más bajo el entablado del techo',governs:'La propietaria: una caja de conexiones justo arriba para las luces. Código: una caja de conexiones queda al alcance',who:'Electricista, dentro del rango'},
    'Entry dimmer box':{what:'Caja de atenuadores de la entrada',start:'6″ de la esquina, 48″ de alto',range:'De 4″ a 10″ al oeste de la esquina NE en el muro de la entrada, en el montante más cercano, la placa libre de la moldura de la esquina; centro a 48″ de alto. Va con sus tres cables antes de cerrar el muro norte',governs:'La propietaria: en la entrada, lo primero que encuentra la mano derecha al entrar. Práctica del oficio: 48″ de alto',who:'Electricista, dentro del rango'},
    'Each light hole, inside its draft range':{what:'Cada hueco de luz, dentro de su rango de borrador',start:'El lugar de borrador de cada luz',range:'Solo cuando la propietaria fije el acomodo, con la tablaroca del techo y los gabinetes ya puestos. Dentro del rango impreso para cada luz; muévelo solo para librar una vigueta. Mide desde las caras terminadas de los muros, no desde los postes',governs:'La propietaria: el acomodo es un borrador hasta que los gabinetes estén finales. Estructura: nunca cortes ni ranures una vigueta',who:'Electricista, dentro del rango, cuando la propietaria fije el acomodo'},
    'Attic path of each run':{what:'Ruta en el ático de cada recorrido',start:'Una diagonal a cada luz, marcada antes con una línea recta',range:'Recta o en diagonal, la más corta, por barrenos al centro de cada vigueta: a 2″ o más de arriba y de abajo, no más anchos que un tercio del peralte de la vigueta, fuera de los apoyos',governs:'Límites de la estructura. La propietaria: una diagonal está bien si va barrenada',who:'Electricista'},
    'Holes through the top plate of the entry wall':{what:'Barrenos en la solera superior del muro de la entrada',start:'Un barreno para los tres',range:'Centrados en la solera. Los tres cables en un barreno, o uno cada uno. Sellador contra fuego en cada barreno',governs:'Código: tres cables en un mismo barreno sellado se reducen juntos: seis conductores al 80 %, nunca arriba del valor de 60 °C, así que el 14/2 sigue dando los 15 A que necesita',who:'Electricista, dentro de los límites'},
  };
  const OWNER_ES={
    'Outlet on the north (entry) wall':{what:'Contacto en el muro norte (entrada)',options:'(a) Un contacto a la mitad del muro norte, en el circuito 1 o 2. (b) Ninguno, donde gabinetes fijos cubren ese muro.',same:'En el muro del refrigerador no cambia nada en ninguno de los dos casos. La propietaria y el electricista fijan la regla de separación para ese muro.'},
    'Dishwasher model':{what:'Modelo del lavavajillas',options:'Un lavavajillas de frente terminado de 24″; modelo pendiente.',same:'El circuito 4 y el contacto izquierdo bajo la tarja se instalan en los dos casos.'},
    'Range protection':{what:'Protección de la estufa',options:'(a) Un contacto GFCI en el gabinete bajo derecho con una pastilla AFCI normal: recomendado, porque el manual de Viking (página 4) desaconseja una pastilla GFCI. (b) Una pastilla AFCI/GFCI con un contacto sencillo.',same:'La caja del contacto en el gabinete derecho y su cable se instalan en los dos casos. Para empezar: (a).'},
    'Outlet on the step wall':{what:'Contacto en el muro del quiebre',options:'(a) Un contacto cerca de la esquina del quiebre, en el circuito 1 o 2. (b) Ninguno, donde gabinetes fijos cubren ese muro.',same:'En el muro de la estufa no cambia nada. La propietaria y el electricista acuerdan la separación de contactos ahí.'},
    'Light layout':{what:'Acomodo de las luces',options:'Borrador: cinco luces empotradas de 4″, R1 a R5, en el Atenuador 1, y un colgante del fregadero, P1, en el Atenuador 2, en los lugares de borrador de esta parte. La propietaria decide cuántas luces y dónde cuando los gabinetes estén puestos y finales.',same:'La caja de la entrada, sus atenuadores y sus cables van antes de cerrar el muro norte. Sin huecos en el techo hasta fijar el acomodo.'},
    'Pendant fixture':{what:'Lámpara colgante',options:'Colgante del fregadero P1: el modelo y qué tan bajo cuelga aún no se eligen.',same:'La caja de P1, apta para colgante, va desde el ático, después del techo y los gabinetes.'},
    'Dimmer model':{what:'Modelo de atenuador',options:'Dos atenuadores de pared sencillos; modelo aún sin elegir. Sin hub, sin control remoto, sin emparejar, sin sensor.',same:'La caja doble y los tres cables se instalan en los dos casos.'},
  };
  G.FIELD.forEach(r=>{if(CTL[r.what])r.ctl=CTL[r.what];if(ES[r.what])r.es=ES[r.what];});
  G.OWNER.forEach(r=>{if(OWNER_ES[r.what])r.es=OWNER_ES[r.what];});
})(typeof window==='undefined'?globalThis:window);
