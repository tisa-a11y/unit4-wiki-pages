/* Kitchen electrical, R14: one page group per crew part, in the order the owner set (CURRENT-DECISIONS, electrical/SPEC
   "Plan segments"): the Dining Subpanel layout first, then the fridge wall, the south wall (sink), the west range wall;
   then the kitchen lights (part 5, its own pass, in go-lights.js).
   Part 0 start · Part 1 Dining Subpanel · Part 2 fridge wall · Part 3 south wall (sink) · Part 4 west range wall ·
   Part 5 kitchen lights · Part 6 before the walls close · Part 7 devices after close-in · Part 8 decisions and models.
   This build carries part 0 to part 3. English first: Spanish is made from the fixed English at the owner's publish go.
   All drawings are inline SVG computed from the plan data, equal x and y scale. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js');
  const {esc,num,svg}=D;
  const inch=n=>num(n)+'″';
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
  const T_FLOOR=0.75; /* provisional finished-floor build-up; measured on site in part 0 */
  const sub=h=>'<span class="legend">'+inch(h+T_FLOOR)+' from the bare subfloor</span>';
  const both=h=>inch(h)+' above the floor<br>'+sub(h);
  const COUNTER=36;
  /* Counter outlets lead with the height above the counter (owner, 2026-12-08). */
  const overCounter=h=>'<strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' above the floor on a 36″ counter)<br>'+sub(h)+'<br><span class="legend">Range 6″ to 12″ above the counter (42″ to 48″ up)</span>';

  /* ---------- Field decisions. Each has a range, its limits with their source, a suggested start and who settles it.
     Printed short in part 0 and in full in the part that uses it. ---------- */
  const FIELD=[
    {box:true,go:2,what:'East 1 position',range:'4″ to 18″ north of the SE corner, and East 1 plus South 1 (each measured from the corner) no more than 48″',governs:'Code: every counter point within 24″ of an outlet, measured along the wall and around the corner',code:'CEC 210.52(C)(1)',start:'10″',who:'Electrician, within the range'},
    {box:true,go:2,what:'East 2 position',range:'30″ to 52″ north of the SE corner, and no more than 48″ from East 1',governs:'Code: 24″ coverage up to the fridge space at 54″',code:'CEC 210.52(C)(1)',start:'45″',who:'Electrician, within the range'},
    {box:true,go:2,what:'Fridge outlet',range:'68″ to 79″ north of the SE corner, near the north (left) edge of the fridge space, behind the fridge; center 12″ above the finished floor, a flush box',governs:'Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back, so a flush box. Owner: near the north edge, for reach; center 12″ up',start:'78″, 12″ up',who:'Electrician, along the wall within the range; the height is set'},
    {go:2,what:'Counter outlet height, all six',range:'Center 6″ to 12″ above the counter (42″ to 48″ above the floor on a 36″ counter), the plate clear of the backsplash or tile edge',governs:'Code: box no more than 20″ above the counter. If the counter is not 36″, measure from the actual counter',code:'CEC 210.52(C)(3)',start:'8″ above the counter (44″ up)',who:'Electrician; one height for all six'},
    {go:2,what:'Runs for circuits 1 and 3',range:'24″ to 34″ above the floor, each in its own holes, behind the base cabinets and below the counter; at least 2″ from the 30″ row holes; out of the strip behind the panel (53″ and up)',governs:'Code: hole edge 1 1/4″ from each stud face or a steel nail plate. The strip behind the panel: owner rule',code:'CEC 300.4(A)(1)',start:'Circuit 1 at 34″, circuit 3 at 24″',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 1 position',range:'27″ to 38″ west of the SE corner, on the new cover wall, measured around the pipe',governs:'Code: 24″ coverage, with East 1 around the corner. The room: the pipe at about 20″, the cover wall from 26″',code:'CEC 210.52(C)(1)',start:'30″',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 2 position',range:'48″ to 58″ west of the SE corner, on the new cover wall',governs:'Code: 24″ coverage to the sink edge at 72″. The room: the cover wall ends at 59″',code:'CEC 210.52(C)(1)',start:'55″',who:'Electrician, within the range'},
    {go:3,what:'Sink wall outlet height',range:'The same height chosen for East 1 and East 2 in part 2: center 6″ to 12″ above the counter',governs:'Code: box top within 20″ of the counter',code:'CEC 210.52(C)(3)',start:'8″ above the counter (44″ up)',who:'Electrician; match part 2'},
    {box:true,go:3,what:'Under-sink box',range:'74″ to 82″ west of the SE corner, inside the sink base (72″ to 102″), east of the drain; center 14″ to 20″ up',governs:'SPEC: inside the sink base, never behind the dishwasher; the dishwasher and disposal cords must reach',start:'76″, 15″ up',who:'Electrician, within the range'},
    {go:3,what:'Drilled row height',range:'28″ to 32″, one level row for cable A, 4 and 5, centered in each stud, at least 2″ from the holes for circuits 1 and 3',governs:'The room: below the outlets, clear of the pipe at about 20″ (identify it first). Code: hole edge 1 1/4″ from each stud face or a steel nail plate',code:'CEC 300.4(A)(1)',start:'30″',who:'Electrician, within the range'},
    {go:3,what:'Through the corner framing',range:'Drill through where the holes stay in the middle of the wood, clear of every pipe and brace',governs:'Trade practice and the framing limits on the corner page',start:'Two holes, one from each wall, meeting in the middle',who:'Electrician; if it cannot be drilled, stop: the owner decides',whoBrief:'Electrician; the owner if it cannot be drilled'},
    {go:1,what:'Holes through the top plate above the panel',range:'Sealed with fire caulk; up to four 2-wire cables in one sealed hole (eight wires at 70%, never above the 60 °C value: 12/2 still carries 20 A, 14/2 15 A); five or more need another hole; one hole for each conduit',governs:'Code: three or more cables in one sealed hole are derated together; fire caulk at every top plate hole into the attic',code:'CEC 334.80',codeNote:' (fireblocking: CRC R302.11 item 4 in a house; for this R-2 building, CBC section to confirm)',start:'At the north end, beside the stud, the bundle (cable B, 6, 7) and 8, each in its own hole; one hole for each of conduits B, C and D; 9 and 10 (HVAC contractor) in one hole at the south end; conduit A in its own hole past the south stud',brief:'North: the bundle; 8. One per conduit. South: 9, 10',who:'Electrician, within the limits'},
    {box:true,go:4,what:'West 1 and West 2 positions',range:'West 1: 4″ to 14″ north of the step, over the left base. West 2: 52″ to 62″, over the right base. Center 6″ to 12″ above the counter',governs:'Code: each counter piece 12″ or wider gets an outlet, every point within 24″, box no more than 20″ above the counter. Clear of the range sides',code:'CEC 210.52(C)(1) and (C)(3)',start:'9″ and 57″, 8″ above the counter (44″ up)',who:'Electrician, within the range'},
    {box:true,go:4,what:'Range outlet, in the right base',range:'Back wall of the right base (48″ to 66″ north of the step): 50″ to 64″; center 12″ to 20″ up, clear of the drawer slides, reachable with the door open',governs:'Owner: the range plugs in inside the right base; the left base has the gas connection. Range manual (Viking VGCC5304BSS): a 4′ cord (pages 8 and 12) that leaves the range in a band 4 3/8″ high along the floor of the range opening (page 13) and passes into the right base low on its side, so the box sits low, near the range side',start:'52″, 12″ up',who:'Electrician, within the range'},
    {go:4,what:'Cable B cut-over, West 1 to West 2',range:'Level behind the range at 40″ to 48″ up, below the hood blocking (68″), through the middle of each stud',governs:'Code: a steel nail plate wherever a hole edge is closer than 1 1/4″ to a stud face. Clear of the gas outlet',code:'CEC 300.4(A)(1)',start:'44″, the box height',who:'Electrician, within the range'},
    {go:4,what:'Attic path for the bundle',range:'A diagonal through holes drilled at mid-height in the joists where shorter, or along the joists. Holes at least 2″ from top and bottom, edge 1 1/4″ from the wood edge, 1″ holes for the bundle (3/4″ for one cable), never wider than a third of the joist depth, out of the bearing ends',governs:'SPEC attic limits. No attic box, no splice in the attic',start:'The diagonal, on a straight line marked first',brief:'The diagonal, if shorter',who:'Electrician'},
    {go:4,what:'Range-wall conduit and covered box',range:'One empty metal conduit from the attic down the range wall to a covered metal box behind the range, clear of the gas outlet; a pull string left in',governs:'SPEC: the future range wires come later as stranded THHN/THWN-2 in conduit all the way, never Romex',start:'1″ EMT; box in the north half of the range space, low (about 42″ north of the step, 6″ up)',brief:'1″ EMT; box about 42″, 6″ up',who:'Electrician'},
    {go:1,what:'Where each Stage 2 cable ends in the attic',range:'In a junction box above the insulation, reachable from the attic walkway, fastened to a joist side',governs:'Code: junction boxes stay reachable without opening a finished surface',code:'CEC 314.29',start:'Later: box A, at the top of conduit A, in the row of boxes directly above the panel',brief:'Later: box A above the panel',who:'Electrician'}
  ];
  const OWNER=[
    {go:2,what:'Outlet on the north (entry) wall',options:'(a) One outlet midway along the north wall, on circuit 1 or 2. (b) None, where fixed cabinets cover that wall.',same:'Nothing on the fridge wall changes either way. The owner and the electrician settle the spacing rule for that wall.'},
    {go:3,what:'Disposal',options:'(a) A disposal worked by an air push button by the faucet. (b) No disposal.',same:'Circuit 5 and the right outlet under the sink go in either way. No wall switch either way.'},
    {go:3,what:'Dishwasher model',options:'A 24″ finished-front dishwasher; model not chosen yet.',same:'Circuit 4 and the left outlet under the sink go in either way.'},
    {go:4,what:'Range protection',options:'(a) A GFCI outlet in the right base with a standard AFCI breaker: recommended, as the Viking manual (page 4) advises against a GFCI breaker. (b) An AFCI/GFCI breaker with a plain outlet.',same:'The outlet box in the right base and its cable go in either way. Suggested start: (a).'},
    {go:4,what:'Outlet on the step wall',options:'(a) One outlet near the step corner, on circuit 1 or 2. (b) None, where fixed cabinets cover that wall.',same:'Nothing on the range wall changes. The owner and the electrician agree the outlet spacing there.'}
  ];
  /* Part 5 (kitchen lights) keeps its own rows in go-lights.js; listed here so part 0 and part 8 include them. */
  {const GL=require('./go-lights.js');FIELD.push(...GL.FIELD);OWNER.push(...GL.OWNER);}
  /* The Builder prints each limit with its code section; the plain words alone (governs) are what the Interactive shows. */
  const gov=f=>(f.code?f.governs.replace('Code:','Code ('+f.code+'):'):f.governs)+(f.codeNote||'');
  const fieldTable=(go)=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go).map(f=>[f.what,f.range,gov(f),f.start,f.who]));
  const ownerTable=(go)=>table(['Owner choice, open','The options','Built now either way'],OWNER.filter(o=>o.go===go).map(o=>[o.what,o.options,o.same]));

  /* The corner-framing steps: one shared page inside the south wall work (owner ruling). */
  const CORNER_STEPS=[
    'Identify every pipe first: the sink drain and supply, any gas, any old wiring. Treat a pipe you cannot name as gas. The foam-insulated pipe about 20″ along the south wall is one to identify.',
    'Drill through the middle of each stud, on one level line, clear of the sink pipes.',
    'Keep each hole under 40% of the stud depth (about 1 3/8″ on a 3 1/2″ stud): drill 3/4″ to 1″. Drill; never notch.',
    'Use a right-angle drill with a long or nail-tolerant bit, and drill the corner from both sides so the holes meet in the middle.',
    'Never cut a brace let into the studs.',
    'This is an outside wall: never let the bit come out through the siding.',
    'Old wood hides nails and the drill can kick: eye protection and a firm grip, with the side handle.',
    'A steel nail plate wherever a hole edge is within 1 1/4″ of a stud face.',
    'Where a hole passes through fire blocking, seal it with fire caulk after pulling.',
    'After pulling, no cable kinked or pulled tight around the corner.',
    'If it cannot be drilled, stop: the owner decides.'
  ];
  const cornerList=()=>'<ol class="steps">'+CORNER_STEPS.map(t=>'<li>'+t+'</li>').join('')+'</ol>';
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
    b+=T(X(W)-12,Y(H-pc)+4,'Dining Subpanel (back)','tag','end');
    b+=sq(X(W-dv('S1').station_in),Y(H),'South 1','middle',0,24)+sq(X(W-dv('S2').station_in),Y(H),'South 2','middle',0,38)+sq(X(W-dv('DW-GD').station_in),Y(H),'Under sink','middle',0,24);
    const wx=X(W-N);
    for(const [id,lab,dy,anc,dx] of [['W1','West 1',4],['RG-CAB','Range outlet (right base)',4,'start',10],['W2','West 2',8]]){const v=dv(id);if(v)b+=sq(wx,Y(A-v.station_in),lab,anc||'end',dx||-10,dy);}
    const sw=dv('SW-ENTRY');if(sw)b+=sq(X(W-sw.station_in),Y(0),'Entry dimmers','middle',0,-12);
    const lm=dv('L1-MAIN'),pd=dv('T1-T2-T3');
    if(lm)b+='<circle cx="'+X(W-lm.east_west_x_in)+'" cy="'+Y(H-lm.south_north_y_in)+'" r="7" fill="#fff" stroke="#15766a" stroke-width="2"/>'+T(X(W-lm.east_west_x_in),Y(H-lm.south_north_y_in)+24,'Main light','tag');
    if(pd)b+='<circle cx="'+X(W-pd.stations_from_se_in[0])+'" cy="'+Y(H-pd.offset_from_south_wall_in)+'" r="7" fill="#fff" stroke="#15766a" stroke-width="2"/>'+T(X(W-pd.stations_from_se_in[0])-12,Y(H-pd.offset_from_south_wall_in)+4,'Pendant over the sink','tag','end');
    b+=T(X(W-N/2),Y(0)-28,'Entry wall (north) and ceiling lights: part 5','datum');
    b+=T(X(W/2),Y(H)+62,'South wall (sink): part 3','datum');
    b+=D.vtxt(X(W)+104,Y(H/2)+60,'Fridge wall (east): part 2','datum');
    b+=D.vtxt(X(W-N)-170,Y(A/2),'West range wall: part 4','datum');
    b+=T(X(W)+6,Y(H)+18,'SE corner','datum','start');
    b+=T(X(W-N/2),Y(H*0.36),'Kitchen','room');
    b+=T(40,Y(0)+4,'N','label')+L(40,Y(0)+12,40,Y(0)+46,'arrow')+'<path d="M35 '+(Y(0)+20)+' L40 '+(Y(0)+11)+' L45 '+(Y(0)+20)+'" class="arrow"/>';
    return svg(720,Y(H)+72,'Kitchen floor plan, north up, with every kitchen box and light',b);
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
      lab+=T(ex(2)-12,E(pc)-4,'Dining Subpanel: cables','tag','end')+T(ex(2)-12,E(pc)+10,'leave its bottom','tag','end');
      lab+=T(ex(2)-12,E(60),'#1 and #3 in their','tag','end')+T(ex(2)-12,E(60)+14,'own holes, 24″ to 34″ up','tag','end');
      lab+=T(X(W/2),Y(H)+22,'South wall (sink): part 3','small');
    }else{
      const s1=st('S1'),s2=st('S2'),sk=st('DW-GD');
      for(const [lane,end] of [[0,s2],[1,sk],[2,sk]])b+=P([[X(W),E(pc)],[ex(lane),E(pc)],[ex(lane),sy(lane)],[S(end),sy(lane)],[S(end),Y(H)]],CABLE);
      b+=L(S(s1),sy(0),S(s1),Y(H),'floor');
      b+=sq(S(s1),Y(H))+sq(S(s2),Y(H))+sq(S(sk),Y(H));
      lab+=T(ex(2)-12,E(pc)-4,'Dining Subpanel: cable A, 4','tag','end')+T(ex(2)-12,E(pc)+10,'and 5 leave its bottom','tag','end');
      lab+=T(S(s1),Y(H)+20,'South 1','tag')+T(S(s1),Y(H)+34,'#2 cable A','tag');
      lab+=T(S(s2),Y(H)+20,'South 2','tag')+T(S(s2),Y(H)+34,'#2 cable A','tag');
      lab+=T(S(sk),Y(H)+20,'Under sink','tag')+T(S(sk),Y(H)+34,'#4 and #5','tag');
      lab+=T(ex(2)-12,E(60),'30″ row from the panel','tag','end')+T(ex(2)-12,E(60)+14,'south to the corner','tag','end');
      lab+=T(S(102),sy(2)-14,'Through the SE corner framing, then west behind the base cabinets','tag');
      lab+=D.vtxt(X(W)+22,E(80),'Fridge wall: part 2');
    }
    lab+=T(X(W)+12,Y(H)+20,'SE corner','datum','start');
    lab+=T(X(W-N/2),Y(H*0.3),'Kitchen','room');
    lab+=D.vtxt(X(W-N)-12,Y(A/2),'West range wall: part 4');
    return svg(720,Y(H)+52,seg===2?'Plan of part 2: circuits 1 and 3 from the panel bottom along the fridge wall':'Plan of part 3: cable A and circuits 4 and 5 from the panel bottom, through the corner, along the south wall',b+lab);
  }
  /* Run picture: one line per cable, each box in order. */
  function runPicture(rows,noteLines,label){
    let b='';const y0=40,dy=56,px=20;
    b+=R(px,y0-14,112,dy*rows.length-14,'cab')+M(px+56,y0+dy*rows.length/2-26,['Dining','Subpanel'],'label');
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
  /* Circuit 2 splits inside the Dining Subpanel: one breaker, one pigtail, two cables. */
  function splitPicture(view){
    let b='',lab='';const UP=view==='south'?GREY:view==='range'?CABLE:CABLE2,UPB=view==='south'?GREY:CABLE,AC=view==='range'?GREY:CABLE;
    b+=R(220,90,200,130,'cab');
    const brk=(x,n)=>R(x,110,30,22,'shell','')+T(x+15,125,n,'tag');
    b+='<rect x="235" y="110" width="50" height="22" fill="#fffefa" stroke="#1d4945" stroke-width="2"/>'+T(260,125,'2','tag');
    b+=brk(300,'6')+brk(340,'7');
    b+='<rect x="300" y="175" width="30" height="18" fill="#f3e9c8" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+=P([[260,132],[260,184],[300,184]],'fill="none" stroke="#9f482b" stroke-width="2.4"');
    /* 6, 7 and cable B leave the panel top together at its north edge (right, seen from the dining room), tight to the stud */
    b+=P([[315,110],[315,100],[396,100],[396,30]],UP)+P([[355,110],[355,104],[404,104],[404,30]],UP);
    b+=P([[330,184],[412,184],[412,30]],UPB);
    b+=P([[315,193],[315,250],[700,250]],AC);
    b+=R(600,242,20,16,'symbol')+R(670,242,20,16,'symbol');
    lab+=T(424,36,'Up to the range wall with 6 and 7','label','start');
    lab+=T(424,54,view==='south'?'Cable B: part 4':view==='range'?'Cable B, 6 and 7: this part':'Cable B, 6, 7: part 4','small','start');
    lab+=T(424,72,'The three leave the panel top together,','small','start')+T(424,86,'at its north edge, beside the stud','small','start');
    lab+=T(335,238,'Right to the sink-wall counter outlets','label','start');
    lab+=T(335,268,view==='range'?'Cable A: part 3':'Cable A, 30″ row, SE corner','small','start');
    lab+=T(610,276,'South 1','tag')+T(680,276,'South 2','tag');
    lab+=L(235,121,214,121,'leader')+T(210,125,'Breaker 2, 20 A: both cables','small','end');
    lab+=T(210,147,'Breakers 6 and 7: their own cables','small','end');
    lab+=T(210,171,'Dining Subpanel','label','end')+T(210,187,'(dining side of the fridge wall)','small','end');
    lab+=L(300,190,214,208,'leader')+T(210,212,'Cable A and cable B join here','small','end');
    lab+=T(224,104,'South','tiny','start')+T(424,104,'North','tiny','start');
    return svg(720,286,'Circuit 2 splits inside the Dining Subpanel: cable A to the south wall, cable B up the north edge with circuits 6 and 7',b+lab);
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
    /* runs band for circuits 1 and 3 */
    b+=box(0,82,24,34,'',' fill="#f1e6c6" opacity=".75"');
    b+=L(X(54),Y(C),X(0),Y(C),'floor');
    const zone=(s0,s1,h0,h1)=>box(s0,s1,h0,h1,'',' fill="#bfe6d6" stroke="#15766a" stroke-width="1"');
    b+=zone(4,18,42,48)+zone(30,52,42,48)+zone(68,79,10.5,13.5);
    /* the 30 in row belongs to part 3: grey */
    b+=P([[X(20.25),Y(53)],[X(20.25),Y(30)],[X(0),Y(30)]],GREY);
    /* circuit 1: panel to East 1, then the cut-over under the panel to East 2 */
    b+=P([[X(17),Y(53)],[X(17),Y(34)],[X(10),Y(34)],[X(10),Y(44)]],CABLE);
    b+=P([[X(10),Y(34)],[X(45),Y(34)],[X(45),Y(44)]],CABLE);
    /* circuit 3: panel to the fridge outlet */
    b+=P([[X(23.5),Y(53)],[X(23.5),Y(24)],[X(78),Y(24)],[X(78),Y(12)]],CABLE);
    b+=R(X(10)-7,Y(44)-4,14,8,'symbol')+R(X(45)-7,Y(44)-4,14,8,'symbol')+R(X(78)-4,Y(12)-7,8,14,'symbol');
    lab+=T(X(11),Y(48)-6,'East 1','tag')+T(X(41),Y(48)-6,'East 2','tag')+M(X(76.6),Y(20.4),['Fridge outlet,','12″ up'],'tag','start',13);
    lab+=T(X(30),Y(34)+14,'#1, 34″','tag')+T(X(62),Y(24)-5,'#3, 24″','tag');
    lab+=M(X(9),Y(30)+14,['30″ row,','part 3'],'tiny');
    lab+=M(X(20.25),Y(57.6),['Panel:','no screws'],'tiny','middle',11);
    lab+=T(X(44),Y(56.6),'Upper cabinet','tiny');
    lab+=T(X(18),Y(14),'Corner base','tiny')+M(X(45),Y(18),['Drawer','base'],'tiny')+T(X(68),Y(40),'Fridge space','tiny')+M(X(111.25),Y(50),['Hall','opening'],'tiny');
    lab+=T(X(0),Y(top)-10,'SE corner','datum','end')+T(X(Lw),Y(top)-10,'North end','datum','start');
    for(const h of [12,24,30,34,44,53]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    const cy=Y(0)+18;
    const bar=(s0,s1,yy,text)=>'<rect x="'+X(s1)+'" y="'+(yy-5)+'" width="'+(s1-s0)*k+'" height="7" fill="#7cc4ad"/>'+T(X(s1)-5,yy+3,text,'tiny','end');
    b+=bar(0,34,cy,'East 1 reaches 34″');b+=bar(21,54,cy+16,'East 2 reaches the fridge space');
    const sy=cy+44;b+=L(X(Lw),sy,X(0),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*14,inch(s),'tiny');};
    [0,13,27.5,45,54,78,96.5].forEach(s=>tick(s,0));[4,18,30,36,52,68,82].forEach(s=>tick(s,1));
    return svg(720,sy+40,'Fridge wall facing east: where each box and run can move',b+lab);
  }
  /* The SE corner, seen from above at the drilled row. 1 drawing unit = 1/14 in. */
  function cornerSection(){
    const k=11,OX=330,OY=262,X=x=>OX-x*k,Y=y=>OY-y*k;
    const wood='fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"';
    const box=(x0,x1,y0,y1,st)=>'<rect x="'+X(x1)+'" y="'+Y(y1)+'" width="'+(x1-x0)*k+'" height="'+(y1-y0)*k+'" '+st+'/>';
    let b='';
    b+=box(0,21,0,1,'fill="#d8e2df" stroke="#69817b"')+box(0,1,1,21,'fill="#d8e2df" stroke="#69817b"');
    b+=box(1,3,1,5,wood)+box(3,5,1,5,wood)+box(1,5,5,7,wood);
    b+=box(17,19,1,5,wood)+box(1,5,18,20,wood);
    b+='<path d="M'+X(3)+' '+Y(17)+' L'+X(3)+' '+Y(3)+' L'+X(16)+' '+Y(3)+'" fill="none" stroke="#15766a" stroke-width="5" stroke-linejoin="round"/>';
    b+='<circle cx="'+X(3)+'" cy="'+Y(3)+'" r="8" fill="none" stroke="#932f26" stroke-width="2"/>';
    let lab='';const R0=410;
    lab+=T(X(10),Y(-1)+2,'Outside: siding','small');
    lab+=T(X(0.5),Y(21)-8,'Dining room side','small','middle');
    lab+=L(X(5)+2,Y(12),R0-8,Y(12)+0,'leader')+M(R0,Y(12)-4,['Fridge wall bay: the cables come','down the row from the panel'],'small','start');
    lab+=L(X(1)+2,Y(6),R0-8,Y(7.4),'leader')+M(R0,Y(7.4)-4,['Hole 1: drill south from the','fridge wall bay'],'small','start');
    lab+=L(X(5)+2,Y(4.4),R0-8,Y(4.4),'leader')+M(R0,Y(4.4)-4,['Corner post: two or three studs plus','blocking, 4 1/2″ to 6″ of old wood'],'small','start');
    lab+=L(X(3)+10,Y(2.2),R0-8,Y(1.4),'leader')+M(R0,Y(1.4)-4,['Meet in the middle of the wood,','never closer than 1 1/4″ to a face'],'small','start');
    lab+=M(X(12),Y(9.5),['Hole 2: drill east from','the first south wall bay'],'small','middle');
    lab+=T(X(10),Y(-2.8),'Plan view at the drilled row, north up','small');
    return svg(720,OY+56,'The southeast corner framing seen from above, with the two holes meeting in the middle',b+lab);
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
  /* South wall, outlet zones, facing south (SE corner on the left). 5 drawing units per inch. */
  function sinkZones(d){
    const g=d.room_geometry_in,w=g.walls.south,C=g.counter_height_aff,k=5,ox=60,top=66,oy=30;
    const X=s=>ox+s*k,Y=h=>oy+(top-h)*k;
    const f=id=>w.wall_features_from_se_west_in.find(v=>v.id===id),z=id=>w.zones_from_se_west_in.find(v=>v.id===id);
    const win=f('south-window'),door=f('rear-door'),pie=f('pie-safe-niche'),pipe=f('foam-pipe');
    const s1=dev(d,'S1'),s2=dev(d,'S2'),sk=dev(d,'DW-GD'),e1=dev(d,'E1');
    let b=R(X(0),Y(top),126*k,top*k,'shell'),lab='';
    for(const [id,name] of [['cab-s-corner','Corner base'],['cab-s-trash','Pullout'],['cab-s-dw','Dishwasher'],['cab-s-sink','Sink base'],['cab-s-filler','']]){const v=z(id);b+=R(X(v.start_in),Y(C),(v.end_in-v.start_in)*k,C*k,'cab');if(name)lab+=T(id==='cab-s-corner'?X(9):X((v.start_in+v.end_in)/2),Y(5),name,'tiny');}
    b+=R(X(win.start_in),Y(top),(win.end_in-win.start_in)*k,(top-win.sill_aff_in)*k,'opening');
    lab+=M(X(win.center_in),Y(62),['Window:','no outlet','fits below'],'tiny');
    b+='<rect x="'+X(108)+'" y="'+Y(top)+'" width="'+(door.start_in-108)*k+'" height="'+top*k+'" fill="#f6e2d6" stroke="#9f482b" stroke-dasharray="4 3"/>';
    lab+=D.vtxt(X(112.2)+4,Y(top/2),'Door casing to come','tiny');
    b+=R(X(door.start_in),Y(top),(126-door.start_in)*k,top*k,'opening');
    lab+=M(X(121.2),Y(56),['Rear','door'],'tiny');
    const p0=pie.photo_scaled_start_in,p1=pie.photo_scaled_end_in;
    b+='<rect x="'+X(p0)+'" y="'+Y(top)+'" width="'+(p1-p0)*k+'" height="'+(top-pie.aff_bottom_model_in)*k+'" fill="#eef4ee" stroke="#567881" stroke-dasharray="6 4"/>';
    lab+=M(X((p0+p1)/2),Y(63.2),['Old pie-safe recess:','new cover wall'],'tiny');
    b+=P([[X(pipe.station_in),Y(top)],[X(pipe.station_in),Y(0)]],'fill="none" stroke="#b8642f" stroke-width="4" opacity=".8" stroke-dasharray="8 4"');
    lab+=M(X(pipe.station_in)-6,Y(52),['Pipe ~20″:','identify','on site'],'tiny','end');
    b+=L(X(0),Y(C),X(win.start_in),Y(C),'floor');
    b+='<line x1="'+X(0)+'" x2="'+X(72)+'" y1="'+Y(C+20)+'" y2="'+Y(C+20)+'" stroke="#932f26" stroke-width="1" stroke-dasharray="3 3"/>';
    lab+=M(X(1),Y(C+20)-18,['Code top','limit 56″'],'tiny','start',12);
    const zone=(a,z0,h0,h1)=>'<rect x="'+X(a)+'" y="'+Y(h1)+'" width="'+(z0-a)*k+'" height="'+(h1-h0)*k+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1"/>';
    b+=zone(27,38,42,48)+zone(48,58,42,48)+zone(74,82,14,20);
    b+=P([[X(0),Y(30)],[X(sk.station_in),Y(30)],[X(sk.station_in),Y(sk.aff_in)+6]],CABLE)+P([[X(s1.station_in),Y(30)],[X(s1.station_in),Y(s1.aff_in)]],CABLE)+P([[X(s2.station_in),Y(30)],[X(s2.station_in),Y(s2.aff_in)]],CABLE);
    lab+=T(X(60),Y(30)+14,'30″ row: A, 4, 5','tag');
    const spot=(s,h)=>R(X(s)-7,Y(h)-4,14,8,'symbol');
    b+=spot(s1.station_in,s1.aff_in)+spot(s2.station_in,s2.aff_in)+R(X(sk.station_in)-6,Y(sk.aff_in)-6,12,12,'symbol');
    lab+=T(X(27)+2,Y(48)-6,'South 1','tag','start')+T(X(58),Y(48)-6,'South 2','tag','end');
    lab+=T(X(82)+6,Y(17)+4,'Under-sink box','tag','start');
    for(const h of [15,30,36,44,56]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    lab+=T(X(0),Y(top)-10,'East end (SE corner)','datum','start')+T(X(126),Y(top)-10,'West','datum','end');
    const cy=Y(0)+20;
    const bar=(a,z0,yy,text)=>'<rect x="'+X(a)+'" y="'+(yy-5)+'" width="'+(z0-a)*k+'" height="7" fill="#7cc4ad"/>'+T(X(z0)+5,yy+3,text,'tiny','start');
    b+=bar(0,24-e1.station_in,cy,'East 1, around the corner');
    b+=bar(s1.station_in-24,s1.station_in+24,cy+16,'South 1');
    b+=bar(s2.station_in-24,72,cy+32,'South 2, to the sink edge');
    lab+=M(X(0),cy+54,['Counter covered within 24″ of an outlet; the sink breaks the counter at 72″.','The 6″ filler right of the sink is under 12″ and needs no outlet.'],'tiny','start');
    const sy=cy+92;b+=L(X(0),sy,X(126),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*14,inch(s),'tiny');};
    [0,26,55,72,102].forEach(s=>tick(s,0));[20,30,59,87,108].forEach(s=>tick(s,1));
    return svg(720,sy+40,'South wall: the suggested outlet spots and the band each can move within',b+lab);
  }
  /* The reference photo of the south wall, with marks on what matters. */
  function sinkPhoto(){
    const W=1400,H=1050;let b='<image href="./assets/south-sink-wall.jpg" x="0" y="0" width="'+W+'" height="'+H+'"/>';
    const tag=(x,y,lines,anchor='start')=>{const w=Math.max(...lines.map(s=>s.length))*19+28,h=lines.length*40+18,x0=anchor==='end'?x-w:x;return '<rect x="'+x0+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="8" fill="#fffefa" fill-opacity=".92" stroke="none"/>'+lines.map((s,i)=>'<text x="'+(x0+14)+'" y="'+(y+44+i*40)+'" style="font-size:34px;font-weight:700;fill:#172d2c">'+esc(s)+'</text>').join('');};
    const ring=(x,y,r)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="none" stroke="#e8590c" stroke-width="7"/>';
    b+=ring(429,603,30)+ring(676,603,30);
    b+='<line x1="330" y1="80" x2="330" y2="800" stroke="#e8590c" stroke-width="5" stroke-dasharray="18 12"/>';
    b+=tag(340,642,['South 1','about 30″']);
    b+=tag(590,642,['South 2','about 55″']);
    b+=tag(20,90,['Foam pipe,','about 20″','from corner']);
    b+=tag(400,280,['Old pie-safe recess:','covered by a new wall']);
    b+=tag(870,610,['Window: nothing','fits below it']);
    b+=tag(1390,380,['Door casing','still to','go in'],'end');
    return svg(W,H,'Reference photo of the south wall, facing south, before cover',b);
  }

  /* Dining Subpanel seen from the dining room: 20 spaces, odd numbers on the left, every cable exit. 16 units per inch. */
  const SPACES={1:['Counter #1 (east counter)','k'],2:['Counter #2 (south and west counters)','k'],3:['Fridge','k'],4:['Dishwasher','k'],5:['Disposal','k'],6:['Range','k'],7:['Hood','k'],8:['Lights','k'],9:['Furnace (HVAC contractor)','h'],10:['Attic service outlet (HVAC)','h'],11:['Stage 2: living room, bedroom','s'],12:['Stage 2: dining room, hallway','s'],13:['Stage 2: bathroom','s'],14:['Stage 2: laundry closet','s']};
  function panelFront(){
    let b='',lab='';const x0=245,y0=104,w=230,h=222,rh=20.4;
    b+=R(x0,y0,w,h,'cab');
    b+=L(x0+w/2,y0+12,x0+w/2,y0+h-12,'dim');
    const fill={k:'fill="#fffefa" stroke="#1d4945" stroke-width="1.6"',h:'fill="#e4e8e6" stroke="#69817b"',s:'fill="#f1e6c6" stroke="#9a7b3c"',x:'fill="none" stroke="#69817b" stroke-dasharray="4 3"'};
    for(let r=0;r<10;r++){for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w/2+8:x0+10,y=y0+12+r*rh,sp=SPACES[n]||['Spare','x'];
      b+='<rect x="'+x+'" y="'+y+'" width="'+(w/2-18)+'" height="'+(rh-5)+'" '+fill[sp[1]]+'/>'+T(x+(w/2-18)/2,y+12.5,String(n),'tag');
      lab+=side?T(x0+w+16,y+12.5,sp[0],'small','start'):T(x0-34,y+12.5,sp[0],'small','end');
    }}
    /* top exits, final (Tisa 2026-12-09; Eaton CA08100002E page 33, the X2 box knockout drawing, undimensioned:
       spots scaled to about 0.1 in, tape-check on the panel). Box 14.30 W x 21.10 H x 3.80 D; 16.08 px per inch across.
       South to north: 9 and 10 (HVAC contractor) about 1.0 in from the south end, beside the stud; conduit C, 1-1/4 in
       EMT, about 2.6 in; conduit B, 1-1/4 in EMT, the center knockout; 8 about 2.5 in from the north end; conduit D,
       1 in EMT, about 1.2 in; the bundle about 1.0 in, beside the north stud (D and the bundle sit at different depths,
       drawn side by side). Conduit A, 1 in EMT, leaves the south side about 2.6 in below the top, through the stud,
       then 90 degrees up; later it carries 11 to 14. Each conduit runs to its own box above the panel. */
    for(const sx of [x0-10,x0+w+2])b+='<rect x="'+sx+'" y="30" width="8" height="'+(y0+h+20-30)+'" fill="#efe4c8" stroke="#b59a63" stroke-width="1"/>';
    lab+=T(x0-6,24,'Stud','tiny','middle')+T(x0+w+12,24,'Stud','tiny','start');
    for(const x of [259,263])b+='<line x1="'+x+'" x2="'+x+'" y1="'+y0+'" y2="'+(y0-14)+'" stroke="#69817b" stroke-width="2.4"/>';
    lab+=T(261,84,'9, 10','tiny','middle');
    for(const [x,wd,n] of [[287,12,'C'],[360,12,'B'],[449,9,'D']]){b+='<rect x="'+(x-wd/2)+'" y="64" width="'+wd+'" height="'+(y0-64)+'" fill="#fffefa" stroke="#35524d" stroke-width="1.4"/>';lab+=T(x,58,n,'tiny','middle');}
    const ya=y0+27;
    b+='<path d="M'+x0+' '+ya+' H222 V64" fill="none" stroke="#35524d" stroke-width="10" stroke-linejoin="round"/><path d="M'+x0+' '+ya+' H222 V64" fill="none" stroke="#fffefa" stroke-width="7" stroke-linejoin="round"/>';
    lab+=T(222,58,'A','tiny','middle');
    const tops=[['8',434],['2B, 6, 7',465,'bundle']];
    for(const [name,x,kind] of tops){
      if(kind==='bundle'){for(const dx of [-5,0,5])b+=L(x+dx,y0,x+dx,76,'floor');b+=R(x-10,y0-8,21,10,'symbol');}
      else b+='<line x1="'+x+'" x2="'+x+'" y1="'+y0+'" y2="76" stroke="#15766a" stroke-width="2.4"/>';
      lab+=D.vtxt(x,38,name,'tiny');
    }
    /* bottom exits */
    [['1',300],['2A',330],['3',360],['4',390],['5',420]].forEach(([n,x])=>{b+='<line x1="'+x+'" x2="'+x+'" y1="'+(y0+h)+'" y2="'+(y0+h+40)+'" stroke="#15766a" stroke-width="2.4"/>';lab+=T(x,y0+h+56,n,'tag');});
    lab+=T(x0-34,34,'Top, south to north:','small','end')+T(x0-34,50,'9, 10 (HVAC); C, B: 1-1/4″ EMT;','small','end')+T(x0-34,66,'8; D: 1″ EMT; the bundle.','small','end')+T(x0-34,82,'South side: A, 1″ EMT, through','small','end')+T(x0-34,98,'the stud, then 90° up','small','end');
    lab+=T(x0+w+16,82,'Feeder: north side entry, on hold','small','start')+T(x0+w+16,98,'Square: the clamp for the bundle','small','start')+T(x0+w+16,y0+h+30,'Bottom: down the panel bay','small','start');
    lab+=T(x0,y0+h+16,'South','tiny','start')+T(x0+w,y0+h+16,'North','tiny','end');
    return svg(720,y0+h+64,'Dining Subpanel seen from the dining room: twenty spaces and the cables leaving its top and bottom',b+lab);
  }

  /* West range wall, facing west (south step on the left). Stations north from the south end of the 66 1/4 in range bay. 5 units per inch. */
  function westElev(d){
    const g=d.room_geometry_in,w=g.walls.west,Lw=w.range_run_length_in,C=g.counter_height_aff,k=3.5,ox=60,top=88,oy=26;
    const X=s=>ox+s*k,Y=h=>oy+(top-h)*k,hc=w.hood_and_chase;
    const v=id=>dev(d,id);
    let b='<rect x="'+X(0)+'" y="'+Y(top)+'" width="'+Lw*k+'" height="'+top*k+'" class="shell"/>',lab='';
    b+=R(X(0),Y(C),18*k,C*k,'cab')+R(X(48),Y(C),18*k,C*k,'cab')+R(X(18),Y(36),30*k,36*k,'appliance');
    lab+=M(X(9),Y(30),['Left','base'],'tiny','middle',12)+M(X(57),Y(30),['Right','base'],'tiny','middle',12)+T(X(26),Y(22),'Range','tiny');
    const cb=67.5,ct=hc.hood_canopy_top_at_67_5_aff_in,sw=hc.chimney_shroud_clear_w_in;
    b+=R(X(18),Y(ct),30*k,(ct-cb)*k,'appliance')+R(X(33-sw/2),Y(top),sw*k,(top-ct)*k,'opening');
    lab+=T(X(25),Y(74),'Hood','tiny');
    const zone=(a,z0,h0,h1)=>'<rect x="'+X(a)+'" y="'+Y(h1)+'" width="'+(z0-a)*k+'" height="'+(h1-h0)*k+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1"/>';
    b+=zone(4,14,42,48)+zone(52,62,42,48)+zone(50,64,12,20);
    /* routes */
    b+=P([[X(9),Y(top)],[X(9),Y(44)],[X(57),Y(44)]],CABLE);
    b+=P([[X(52),Y(top)],[X(52),Y(12)]],CABLE);
    /* the range cord: leaves the range in its connection band along the floor, into the right base low on its side */
    b+='<rect x="'+X(18)+'" y="'+Y(4.375)+'" width="'+30*k+'" height="'+4.375*k+'" fill="#f3e9c8" stroke="#9a7b3c" stroke-width="1" stroke-dasharray="3 2"/>';
    b+=P([[X(21),Y(2.2)],[X(48.75),Y(2.2)],[X(52),Y(12)-6]],'fill="none" stroke="#7a5a2a" stroke-width="2" stroke-dasharray="2 3"');
    b+=P([[X(35.25),Y(top)],[X(35.25),Y(84.5)]],CABLE);
    b+=P([[X(42),Y(top)],[X(42),Y(6)+5]],'fill="none" stroke="#35524d" stroke-width="3" stroke-dasharray="9 4"');
    b+=R(X(9)-7,Y(44)-4,14,8,'symbol')+R(X(57)-7,Y(44)-4,14,8,'symbol')+R(X(52)-4,Y(12)-7,8,14,'symbol')+R(X(35.25)-6,Y(84.5)-4,12,8,'symbol');
    b+='<rect x="'+(X(42)-6)+'" y="'+(Y(6)-6)+'" width="12" height="12" fill="#fff" stroke="#35524d" stroke-width="1.6"/>';
    lab+=T(X(9),Y(48)-6,'West 1','tag')+T(X(57),Y(48)-6,'West 2','tag');
    const RX=X(Lw)+16;
    lab+=L(X(35.25)+7,Y(84.5),RX-4,Y(84.5),'leader')+T(RX,Y(84.5)+4,'Hood box, existing · #7','small','start');
    lab+=T(RX,Y(60),'#2 cable B: down into West 1,','small','start')+T(RX,Y(60)+14,'then level at 44″ to West 2','small','start');
    lab+=L(X(52)+5,Y(12),RX-4,Y(18),'leader')+T(RX,Y(18)+4,'Range outlet · #6, in the right base:','small','start')+T(RX,Y(18)+18,'the range plugs in here','small','start');
    lab+=L(X(42)+7,Y(6),RX-4,Y(6),'leader')+T(RX,Y(6)+4,'Future range: empty conduit','small','start')+T(RX,Y(6)+18,'to a covered metal box','small','start');
    lab+=T(X(33),Y(0)+14,'Range cord, 4′: band 4 3/8″ up','tag');
    for(const h of [12,36,44,67.5,84.5]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
    lab+=T(X(0),Y(top)-10,'South (step corner)','datum','start')+T(X(Lw),Y(top)-10,'North','datum','end');
    const sy=Y(0)+30;b+=L(X(0),sy,X(Lw),sy,'dim');
    const tick=(s,row)=>{b+=L(X(s),sy-4,X(s),sy+4,'dim');lab+=T(X(s),sy+16+row*14,inch(s),'tiny');};
    [0,18,33,48,57].forEach(s=>tick(s,0));[9,42,52].forEach(s=>tick(s,1));
    return svg(720,sy+38,'West range wall facing west: boxes, runs and the empty conduit',b+lab);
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
    lab+=T(X(px)+12,Y(py)+4,'Top plate hole above the panel','small','start')+T(X(px)+12,Y(py)+18,'(Dining Subpanel)','small','start');
    lab+=M(X(100),Y(14),['Diagonal: holes drilled at mid-height','in the joists, where shorter'],'small','middle');
    lab+=M(X(80),Y(py)+22,['Or square to the walls,','along the joists (dashed)'],'small','middle');
    lab+=T(X(W/2),Y(H)+24,'Drops: 2B to West 1, 7 to the hood box, 6 to the range outlet in the right base','small');
    lab+=T(X(W/2),Y(H)+40,'No attic box, no splice: three unbroken cables','small');
    return svg(720,Y(H)+50,'Attic view of the range-wall bundle, north up',b+lab);
  }
  /* ---------- Placement tables: every box with its start, its range along and up the wall, and why ---------- */
  const PLACE_HEAD=['Box','Circuit and device','Start (box center)','Range, set on site by the electrician','Faces','Why here'];
  const cStart=(st,from,h)=>inch(st)+' '+from+'; <strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' up; '+inch(h+T_FLOOR)+' from the bare subfloor)';
  const cRange=along=>'Along the wall: '+along+'.<br>Height: 6″ to 12″ above the counter (42″ to 48″ up).';
  function placementFridge(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['East 1','#1, GFCI outlet; the cable goes on to East 2',cStart(v('E1').station_in,'north of the SE corner',v('E1').aff_in),cRange('4″ to 18″ from the corner; East 1 plus South 1 no more than 48″'),'Horizontal','Code (CEC 210.52(C)(1)): counter within 24″ of an outlet, around the corner. In the bay south of the panel, below the strip behind the panel'],
      ['East 2','#1, GFCI outlet, on the cable from East 1',cStart(v('E2').station_in,'north, over the drawer base',v('E2').aff_in),cRange('30″ to 52″ from the corner, within 48″ of East 1'),'Horizontal','Code (CEC 210.52(C)(1)): covers the counter up to the fridge space at 54″'],
      ['Fridge outlet','#3, plain tamper-resistant outlet',inch(v('REF-1').station_in)+' north, 4″ inside the north edge of the fridge space; '+inch(v('REF-1').aff_in)+' up ('+inch(v('REF-1').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 68″ to 79″ from the corner.<br>Height: center 12″ above the finished floor, set; circuit 3 drops to it from its 24″ run.','Vertical, flush box','Owner: north side, for reach; center 12″ up. Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back']
    ]);
  }
  function placementSouth(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['South 1','#2 cable A, GFCI outlet; the cable goes on to South 2',cStart(v('S1').station_in,'west of the SE corner, measured around the pipe',v('S1').aff_in),cRange('27″ to 38″ from the corner'),'Horizontal, on new blocking in the cover wall','Owner: horizontal, to code. Code (CEC 210.52(C)(1)): 24″ coverage with East 1 around the corner'],
      ['South 2','#2 cable A, GFCI outlet, last on cable A',cStart(v('S2').station_in,'west of the SE corner',v('S2').aff_in),cRange('48″ to 58″ from the corner'),'Horizontal, on new blocking in the cover wall','Owner: horizontal, to code. Code (CEC 210.52(C)(1)): covers the counter to the sink edge at 72″'],
      ['Under-sink box','#4 left and #5 right: two GFCI outlets in a deep 2-gang box. Only the two grounds join; hots and neutrals never touch',inch(v('DW-GD').station_in)+' west of the SE corner, 11″ east of the sink center; '+inch(v('DW-GD').aff_in)+' up ('+inch(v('DW-GD').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 74″ to 82″ from the corner, inside the sink base, east of the drain.<br>Height: 14″ to 20″ up.','Vertical 2-gang','Buttons easier to see and reach; box higher off the cabinet floor if the sink leaks. Never behind the dishwasher']
    ]);
  }
  const len=(d,n)=>'about '+route(d,n).cut_length_ft+' ft';
  function cableTable1(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#1',B.wirePill(d,1,l),'20 A AFCI','Panel bottom, down the panel bay to its run height (start 34″), south in its own holes to East 1; a second piece back north under the panel, same height, to East 2',len(d,1)],
      ['#3',B.wirePill(d,3,l),'20 A AFCI/GFCI','Panel bottom, down the panel bay to its run height (start 24″), north in its own holes, then down to the fridge box (center 12″)',len(d,3)]
    ]);
  }
  function cableTable2(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#2 cable A',B.wirePill(d,2,l),'20 A AFCI, shared with cable B','Panel bottom, south along the 30″ row, through the corner (sheet %CORNER%), west to South 1, then South 2','about '+route(d,2).cable_a_cut_length_ft+' ft'],
      ['#4',B.wirePill(d,4,l),'20 A AFCI','Same holes as cable A, through the corner, down into the under-sink box, left outlet',len(d,4)],
      ['#5',B.wirePill(d,5,l),'15 A AFCI','Same holes as cable A, through the corner, down into the under-sink box, right outlet',len(d,5)]
    ]);
  }
  /* Field decisions that are not a box spot (box spots are in the placement tables). */
  const fieldRest=go=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go&&!f.box).map(f=>[f.what,f.range,gov(f),f.start,f.who]));

  /* ---------- Part 0 ---------- */
  const GOES=[
    ['0','Start','Starting corner, floor reference, boxes, field decisions','All walls'],
    ['1','Dining Subpanel','Breaker order, cable exits, the circuit 2 split, four conduits and their attic boxes','Panel and attic'],
    ['2','Fridge wall','Circuits 1 and 3 in their own holes; East 1, East 2, the fridge outlet','Fridge wall (east)'],
    ['3','South wall (sink)','Cable A, 4 and 5 on the 30″ row through the SE corner; the sink wall boxes','South wall'],
    ['4','West range wall','Cable B, 6 and 7 as one bundle across the attic; the range wall boxes','West range wall'],
    ['5','Kitchen lights','Circuit 8: the attic light box, the entry box with two dimmers, the main light and the pendant','Entry wall, attic and ceiling'],
    ['6','Before the walls close','The check before cover','Every wall'],
    ['7','Devices after close-in','One table for every device','Every wall'],
    ['8','Decisions and models','What is decided and open, appliance models and manuals, cable takeoff','Reference']
  ];
  function panelSchedule(d,l){
    const W=n=>B.wirePill(d,n,l);
    return table(['Space','Breaker','Cable','Leaves by','Serves','Part'],[
      ['1','20 A AFCI',W(1),'Bottom','Counter #1 (east counter): East 1, then East 2','2'],
      ['2','20 A AFCI',W(2)+' ×2','A bottom, B top','Counter #2 (south and west counters): South 1, South 2 (A); West 1, West 2 (B)','3 and 4'],
      ['3','20 A AFCI/GFCI',W(3),'Bottom','Fridge outlet; protected at the breaker','2'],
      ['4','20 A AFCI',W(4),'Bottom','Dishwasher: left under-sink outlet','3'],
      ['5','15 A AFCI',W(5),'Bottom','Disposal: right under-sink outlet','3'],
      ['6','15 A AFCI or AFCI/GFCI (open)',W(6),'Top','Range: its outlet in the right base','4'],
      ['7','15 A AFCI, handle lock',W(7),'Top','Hood, wired straight in','4'],
      ['8','15 A AFCI',W(8),'Top','Lights: the kitchen now; other rooms (not bath or laundry) join at the attic light box, later','5'],
      ['9','HVAC contractor','Theirs','Top, theirs','Attic furnace','—'],
      ['10','HVAC contractor or our crew (open)','—','Top, theirs','Attic service outlet','—'],
      ['11','20 A AFCI','Later: THHN in conduit A','South side','Stage 2: living room and bedroom outlets','1'],
      ['12','20 A AFCI','Later: THHN in conduit A','South side','Stage 2: dining room and hallway outlets','1'],
      ['13','20 A','Later: THHN in conduit A','South side','Stage 2: bathroom, GFCI outlets at the wall','1'],
      ['14','20 A AFCI/GFCI','Later: THHN in conduit A','South side','Stage 2: laundry closet outlet','1'],
      ['15 to 20','Spares','Later, in B, C or D','Top','Three two-pole breakers later; the future range wires in B','1']
    ]);
  }
  const fieldShort=()=>{const fl=FIELD.slice().sort((p,q)=>p.go-q.go).map(f=>[String(f.go),f.what,f.brief||f.start]),h=Math.ceil((fl.length+1)/2); /* one more row on the left: the right column's rows wrap more */return '<div class="two even"><div>'+table(['Part','Decision','Start at'],fl.slice(0,h))+'</div><div>'+table(['Part','Decision','Start at'],fl.slice(h))+'</div></div>';};
  function builderGo0(d,l){
    const s1=page(d,l,'go0-start','Part 0 · Start here','One group of pages for each crew part, in order. Read part 0 first.',
      fig(overviewPlan(d),'Floor plan, north up. Squares are boxes; circles are ceiling lights. Each wall carries its name and the part that wires it.')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        '<strong>Dining Subpanel</strong>: on the dining side of the fridge wall; kitchen breakers 1 to 8.',
        '<strong>AFCI breaker</strong>: trips on sparking; on every kitchen circuit.',
        '<strong>GFCI outlet</strong>: Test and Reset buttons. The six counter outlets and the two under the sink.',
        '<strong>AFCI/GFCI breaker</strong>: both in one, for the fridge, whose outlet hides behind it.'
      ])+'</div><div><h2>Cable and stages</h2>'+ul(['Yellow 12/2 on the 20 A circuits 1 to 4; white 14/2 on the 15 A circuits 5 to 8.','In walls, cables run only straight up, straight down or level.','A plain outlet behind the fridge; the range plugs in inside the right base; the hood wired straight in.','Stage 1: the kitchen, wired and connected. Stage 2: the other rooms, connected later through conduit A (part 1).'])+'</div></div>'+
      '<h2>The parts, in order</h2>'+table(['Part','Name','What is done'],GOES.map(g=>[g[0],g[1],g[2]])));
    const s2=page(d,l,'go0-corner','Part 0 · Corner, floor, boxes and field decisions','Where every measurement starts, the floor reference, the boxes, and every spot set on site.',
      '<div class="two even"><div><h2>Where to start measuring</h2>'+ul([
        '<strong>Fridge wall and south wall</strong>: from the inside southeast (SE) corner, where the cabinet runs meet: north along the fridge wall, west along the south wall. Write “SE 0” on tape on both walls.',
        '<strong>West range wall</strong>: from the inside step at its south end, north.',
        '<strong>Entry wall</strong>: from the inside northeast corner, west.'
      ])+'</div><div><h2>Floor reference</h2><p>Heights are above the <strong>finished floor</strong>, not down yet. Measure the build-up from a sample (about ¾″, called t) and mark from the bare subfloor at plan height plus t: 44″ is marked at 44 ¾″. Counter outlets are also given above the counter: 8″ above a 36″ counter is 44″.</p></div></div>'+
      fig(floorSection(),'','fig-mid fig-floor')+ /* the Floor reference text above says it; no caption, so the page fits */
      '<p><strong>Boxes</strong>: plastic new-work boxes nailed to a stud or blocking; a plastic snap-in connector at every cable entry and exit. The hood box stays as installed; the future range box is metal (part 4); every attic junction box is a metal square box (parts 1 and 5).</p>'+
      '<h2>Field decisions, all parts <span class="legend">(in full, with limits, in each part)</span></h2>'+fieldShort()+
      '<p><strong>Owner choices still open</strong>, each drawn as options in its part: '+OWNER.map(o=>o.what+' (part '+o.go+')').join('; ')+'.</p>'+
      '<p class="legend"><strong>Words used.</strong> Drilled row: one line of holes at one height. Nail plate: 1/16″ steel over a hole closer than 1 1/4″ to a stud face. <strong>Bring for part 0</strong>: two tapes, a cross-line laser, painter’s tape, a marker, a floor sample.</p>');
    return s1+s2;
  }

  /* ---------- Part 1: Dining Subpanel ---------- */
  function connectorTable(){
    return table(['Where','Cables','Opening and connector','Count'],[
      ['Bottom','1, 2 cable A, 3, 4, 5','One knockout and one plastic snap-in connector each (two cables in one only where its sheet allows)','5'],
      ['Top, north end','The bundle: 2 cable B, 6, 7','About 1″ from the north end, beside the stud; one connector listed for three cables','1'],
      ['Top, north end','8, kitchen lights','About 2 1/2″ from the north end; used in part 5','1'],
      ['Top','Conduits C, B, D, empty','C 1-1/4″, about 2 5/8″ from the south end; B 1-1/4″, center; D 1″, about 1 1/4″ from the north end. Insulated-throat connectors, a pull string in each; B marked “spare; the future range cable is pulled through here later”','3'],
      ['South side','Conduit A, 1″ (11 to 14 later)','About 2 5/8″ below the top, mid-depth, 1-1/4 to 1″ reducing washers; a centered 1 3/8″ hole in the south stud, then a 90° up','1'],
      ['Top, south end','9, 10','About 1″ from the south end, beside the stud: the HVAC contractor’s','—'],
      ['North side','Feeder','On hold: no side cut until the feeder details are final','—'],
      ['Total','','7 cable connectors, 4 EMT connectors; unused single 1/2″ knockouts stay closed','11']
    ]);
  }
  function boxTable(){
    return table(['Box','Metal box','Holds','Fill, cu in'],[
      ['JB-CONDUIT-A','4-11/16″ square × 2-1/8″, 1-1/2″ ring','11 to 14, later','41 1/8 of 71 1/2'],
      ['JB-CONDUIT-B','6×6×4, screw cover','Empty: the future range or larger cables','0 of 144'],
      ['JB-CONDUIT-C','6×6×4, screw cover','Empty spare','0 of 144'],
      ['JB-CONDUIT-D','4-11/16″ square × 2-1/8″','Empty spare, up to 3 circuits','0 of 42'],
      ['JB-KIT-LIGHT','4-11/16″ square × 2-1/8″','8, the kitchen lights (part 5)','29 of 42'],
      ['JB-COMMON','4-11/16″ square × 2-1/8″','11 and 12 room wiring, capped now','32 5/8 of 42'],
      ['JB-BATH','4-11/16″ square × 2-1/8″','13 room wiring, capped now','27 5/8 of 42'],
      ['JB-LAUNDRY','4″ square × 2-1/8″, owner’s stock','14 room wiring, capped now','13 1/2 of 30']
    ]);
  }
  /* The row of boxes above the panel, from the dining room, 11 px per inch both ways. s: inches north of the panel's
     south end. Each conduit to its own box (Tisa 2026-12-09). The two 6x6x4 boxes are 4.55 in apart on their
     conduits, so C sits higher on the board than B; A, B, D and the light box sit in the low row. */
  function atticRow(){
    const k=11,X=v=>150+k*v,yp=250,low=184;let b='',lab='';
    b+='<rect x="'+X(-11)+'" y="40" width="'+(X(21.5)-X(-11))+'" height="150" fill="#efe4c8" stroke="#b59a63" stroke-width="1.2"/>';
    lab+=T(X(-11)+4,34,'Backer board across the joists, directly above the panel','tiny','start');
    b+='<rect x="'+X(-11)+'" y="208" width="'+(X(21.5)-X(-11))+'" height="16" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"/>';
    lab+=T(X(-6)+2,220,'top plate','tiny','start');
    for(const [s0,s1] of [[-1.6,-0.1],[14.4,15.9]])b+='<rect x="'+X(s0)+'" y="224" width="'+(X(s1)-X(s0))+'" height="86" fill="#efe4c8" stroke="#b59a63" stroke-width="1"/>';
    b+='<rect x="'+X(0)+'" y="'+yp+'" width="'+(X(14.3)-X(0))+'" height="56" rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="1.6"/>';
    lab+=T(X(7.15),yp+46,'Dining Subpanel','tiny','middle');
    const emt=(x,y1,y2,od)=>'<rect x="'+(x-od*k/2)+'" y="'+y1+'" width="'+od*k+'" height="'+(y2-y1)+'" fill="#fffefa" stroke="#35524d" stroke-width="1.3"/>';
    const box=(x,sz,bot,n,ring)=>{const w=sz*k;return '<rect x="'+(x-w/2)+'" y="'+(bot-w)+'" width="'+w+'" height="'+w+'" rx="2" fill="#e4e8e6" stroke="#35524d" stroke-width="1.6"/>'+(ring?'<rect x="'+(x-w/2+5)+'" y="'+(bot-w+5)+'" width="'+(w-10)+'" height="'+(w-10)+'" rx="2" fill="none" stroke="#69817b" stroke-width="1" stroke-dasharray="3 2"/>':'')+T(x,bot-w/2+5,n,'tag');};
    const xA=X(-7),xC=X(2.6),xB=X(7.15),xD=X(13.1),xL=X(18.5),hi=112;
    b+=emt(xC,hi,yp,1.51)+emt(xB,low,yp,1.51)+emt(xD,low,yp,1.163);
    const ya=yp+2.6*k;
    b+='<path d="M'+X(0)+' '+ya+' H'+xA+' V'+low+'" fill="none" stroke="#35524d" stroke-width="'+(1.163*k+2)+'" stroke-linejoin="round"/><path d="M'+X(0)+' '+ya+' H'+xA+' V'+low+'" fill="none" stroke="#fffefa" stroke-width="'+(1.163*k-1)+'" stroke-linejoin="round"/>';
    b+='<path d="M'+X(11.8)+' '+yp+' V196 H'+xL+' V'+low+'" fill="none" stroke="#15766a" stroke-width="2.4"/>';
    b+=box(xA,4.6875,low,'A',true)+box(xB,6,low,'B')+box(xD,4.6875,low,'D')+box(xL,4.6875,low,'8')+box(xC,6,hi,'C');
    const lx=410;[['A: 11 to 14 later; 4-11/16″ with a ring',62],['B: empty, the roomiest; 6×6×4',80],['C: empty spare; 6×6×4, set higher',98],['D: empty spare; 4-11/16″',116],['8: the kitchen light box; 4-11/16″',134],['A leaves the south side, through',158],['the stud, then 90° up',176]].forEach(([t,y])=>{lab+=T(lx,y,t,'small','start');});
    lab+=T(X(0),326,'South','tiny','start')+T(X(14.3),326,'North','tiny','end');
    return svg(720,334,'The row of boxes above the Dining Subpanel, seen from the dining room: each conduit to its own box on a backer board across the joists',b+lab);
  }
  function builderPanel(d,l){
    const s1=page(d,l,'go1-layout','Part 1 · Dining Subpanel: breaker order and cable exits','The panel is laid out before any wall is drilled, so every cable knows its space and its knockout.',
      fig(panelFront(),'From the dining room: odd spaces on the left. Top, south to north: 9 and 10 (HVAC contractor); conduits C and B, 1-1/4″ EMT; 8; conduit D, 1″ EMT; the bundle beside the north stud. Conduit A, 1″ EMT, leaves the south side through the stud and turns up; later it carries 11 to 14. Each conduit to its own box above the panel. Knockout spots scaled from the maker’s drawing: tape-check on the panel. No smoke-alarm or low-voltage breakers.')+
      panelSchedule(d,l));
    const s2=page(d,l,'go1-split','Part 1 · Dining Subpanel: the circuit 2 split, the bundle and the openings','Circuit 2 is one 20 A breaker with two cables, joined inside the panel. Cable B leaves the top with circuits 6 and 7 as one bundle.',
      fig(splitPicture('panel'),'Circuit 2 splits inside the panel, the owner’s decision. The panel enclosure is the junction: no new box.')+
      '<div class="two even"><div><h2>The split</h2>'+ul([
        'Circuit 2 splits in the panel: cable A to the south wall (part 3), cable B up with 6 and 7 (part 4). No new box.',
        'Label both at the panel: “2A sink wall”, “2B range wall”.'
      ])+'</div><div><h2>The top bundle</h2>'+ul([
        'Cable B, 6 and 7 leave the top together, straight up to the attic, across it and down the range wall (part 4). No splice in the attic; fire caulk in their top plate hole.'
      ])+note('The bundle check','<p>Cable B yellow 12/2, 6 and 7 white 14/2: six current-carrying wires at 80%, never above the 60 °C value (CEC 334.80). 12/2 keeps 20 A, 14/2 keeps 15 A: it passes.</p>')+'</div></div>'+
      '<h2>Openings and connectors</h2>'+connectorTable()+'<p class="legend">Each knockout: one listed connector, no more cables than its listing, never more than 3 (CEC 312.5(C), section to confirm).</p>');
    const s3=page(d,l,'go1-stage2','Part 1 · Dining Subpanel: the four conduits and the attic boxes','Four empty conduits, each to its own metal box in a row on a backer board directly above the panel. Nothing for 11 to 14 connects to the panel now.',
      fig(atticRow(),'Above the panel, from the dining room. C sits higher on the board so the two 6×6×4 boxes clear each other; 8 runs behind D to the light box at the north end. The bundle and 9, 10 are left off.')+
      boxTable()+
      '<p class="legend">Fills (CEC 314.16(B), section to confirm; each ground past four adds 1/4) are planned from the room cable counts; a box that gets more cables steps up to a 6×6×4. B and C: if #4 or larger is ever pulled through, a straight pull needs a box 8 times the trade size long, 10″ for 1-1/4″ (CEC 314.28, section to confirm). Every box bonded: the ground pigtail to its green screw.</p>'+
      '<div class="two even"><div><h2>At the panel</h2>'+ul([
        'Spaces 11 to 14 wait for their THHN, later, in conduit A only: 4 hots (2 black, 2 red), 4 whites, 1 green, about 10 ft each. The room Romex runs from JB-COMMON, JB-BATH and JB-LAUNDRY to JB-CONDUIT-A and is spliced there.',
        'Conduit A: through a centered 1 3/8″ hole in the south stud (39% of a 2×4), then a 90° up in the next bay.',
        'Never through the back of the panel. The feeder enters on the north side; it and the wall closure stay on hold.'
      ])+'</div><div><h2>In the attic</h2>'+ul([
        'Top plate holes: about 1 3/4″ for 1-1/4″ EMT, 1 3/8″ for 1″; a steel strap over the 1-1/4″ holes, kept though they take exactly half the plate (CRC R602.6.1 starts past half; CBC section for this R-2 building to confirm).',
        'Within 6′ of the attic hatch, the walkway or a junction box approach, 1×2 guard strips on both sides of cables crossing the joists.',
        'Fire caulk in every top plate hole once its cables are pulled.',
        'Nothing for the future range is pulled now: later stranded THHN/THWN-2 through conduit B and its box, a raceway across the attic and down the range-wall conduit, never Romex. The electrician sizes it.'
      ])+'</div></div>');
    const s4=page(d,l,'go1-check','Part 1 · Dining Subpanel: field decisions, supplies and the check','What is set on site in part 1, what to bring, and the check before part 2.',
      '<h2>Field decisions in this part</h2>'+fieldRest(1)+
      '<div class="two even"><div><h2>Equipment & Supplies for part 1</h2>'+ul([
        '7 plastic snap-in connectors, one listed for three cables (the bundle)',
        'EMT 1″ 2 × 10 ft and 1-1/4″ 2 × 10 ft; a 1″ 90° elbow, 2 couplings; insulated-throat connectors and one-hole straps, 4 of each size; reducing washers; 4 pull strings',
        'Boxes: 2 × 6×6×4, 5 × 4-11/16″ with covers, one 4-11/16″ ring, the 4″ box on hand, 8 ground screws, a backer board, a steel strap',
        'Labels, fire caulk, 1×2 guard strips'
      ])+'</div><div><h2>Check before part 2</h2>'+ul([
        'Every space labeled 1 to 20; each kitchen cable’s knockout marked.',
        'Four conduits, each in its own covered box, a pull string in each, B marked for the future range; top plate holes sealed and strapped.'
      ])+'</div></div>');
    return s1+s2+s3+s4;
  }
  function guidedPanel(d,l){
    const s1=page(d,l,'g-go1-panel','Part 1 · Dining Subpanel','Lay out the panel first: every breaker space, which cable leaves the top and which the bottom, and how circuit 2 splits.',
      fig(panelFront(),'The panel from the dining room. Kitchen 1 to 8; the HVAC contractor’s 9 and 10; Stage 2 11 to 14; spares at the bottom.')+
      '<div class="two even"><div><h2>Which way each cable leaves</h2>'+ul([
        '<strong>Bottom</strong>: 1, 2 cable A, 3, 4 and 5. They go to the fridge wall and the south wall.',
        '<strong>Top</strong>: Stage 2 11 to 14 up the south edge, tight to the stud, with 9 and 10 (HVAC contractor, their own route) next to them; 8 and the bundle (2 cable B, 6, 7) up the north edge, tight to the stud, the bundle outermost; four empty spare conduits from the center; the future range cable goes through one of them later.',
        'Never through the back of the panel; the feeder side entry is on hold.'
      ])+'</div><div><h2>Circuit 2 splits here</h2><p>Circuit 2 splits in the panel: cable A to the south wall, cable B up with 6 and 7. No new box.</p><p><strong>Field tip</strong>: panel not mounted yet? Mark its outline and knockouts; each cable waits in a labeled 36″ coil.</p></div></div>',true);
    const s2=page(d,l,'g-go1-stage2','Part 1 · Stage 2 runs and spares','Pull 11 to 14 to the attic now and cap them; put in the four empty conduits.',
      fig(splitPicture('panel'),'Circuit 2 splits inside the panel: cable A down and right to the south wall, cable B up with 6 and 7.')+
      '<div class="two even"><div><h2>Pull and cap</h2>'+ul([
        '11 and 12: to the common attic junction box. 13: to the bathroom attic box. 14: to the laundry attic box.',
        'Cap every wire and label each cable “not connected”. Leave Stage 2 cables off their breakers.',
        'Four empty 1″ conduits from the panel top to the attic, with bushings and pull strings, for spares and future runs. Mark one “spare; the future range cable is pulled through here later”: stranded wires, never Romex, in conduit.'
      ])+'</div><div><h2>Check</h2>'+ul([
        'Every space labeled; bundle clamp rated for three cables, or two knockouts.',
        'Guard strips near the attic hatch and walkway; fire caulk in every top plate hole.'
      ])+'<h2>Bring</h2><p>Snap-in connectors, a three-cable clamp, four 1″ EMT with fittings, yellow 12/2, three plastic junction boxes, caps, labels, fire caulk, 1×2 strips.</p></div></div>'+
      '<h2>Decided on site in this part</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===1).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2;
  }

  /* ---------- Part 2: fridge wall ---------- */
  function builderFridge(d,l){
    const s1=page(d,l,'go2-boxes','Part 2 · Fridge wall: boxes and runs','Circuits 1 and 3 leave the panel bottom and run level, each in its own holes, to East 1, East 2 and the fridge outlet. Counter outlets are measured from the counter first.',
      fig(eastZones(d),'Fridge wall from inside the kitchen, facing east, equal horizontal and vertical scale. Dark marks: suggested spots. Light boxes: where each may move. Tan band: where the runs may go. Tinted strip: the strip behind the panel; keep boxes and fasteners out. Grey: the part 3 row.')+
      placementFridge(d));
    const s2=page(d,l,'go2-runs','Part 2 · Fridge wall: cables, holes, choices and the check','Each circuit from the panel to its boxes, how the holes are drilled, and what to bring.',
      fig(runPicture([['#1 · 20 A · yellow 12/2',[['East 1','10″ north'],['East 2','45″ north']]],['#3 · 20 A · yellow 12/2',[['Fridge outlet','78″ north']]]],null,'Run picture of part 2: circuits 1 and 3 from the panel to their boxes in order'),'Circuit 1: panel to East 1, then a second cable to East 2. Circuit 3: its own cable to the fridge outlet, down from its 24″ run to 12″ up.')+
      cableTable1(d,l)+
      '<div class="two even"><div><h2>At the panel</h2>'+ul([
        'Bottom knockouts, one plastic snap-in connector each.',
        'Drop inside the panel’s own stud bay to each run height; never through the back of the panel; side cuts on hold.',
        'A 36″ labeled coil at the panel; label both ends with the circuit and where it goes.'
      ])+'</div><div><h2>Holes</h2>'+ul([
        'Each circuit on one level line in its own holes, 2″ or more from the 30″ row holes of part 3.',
        '3/4″ to 1″, centered; drill, never notch. A 1/16″ nail plate where a hole edge is within 1 1/4″ of a face, and behind every cabinet back rail.',
        'Staple within 8″ of a 1-gang box and every 4 1/2′; two cables at most under one staple.'
      ])+'</div></div>'+
      '<h2>Field decisions in this part</h2>'+fieldRest(2)+
      note('Owner choice, open: outlet on the north (entry) wall','<p>'+OWNER[0].options+' '+OWNER[0].same+'</p>')+
      '<div class="two even"><div><h2>Equipment & Supplies for part 2</h2><p>Right-angle drill, 1″ nail-tolerant auger bit and side handle; 1 1/4″ gauge block, laser, tape; 1/16″ nail plates; yellow 12/2; three 1-gang plastic new-work boxes, snap-in connectors, insulated staples, labels; eye and hearing protection.</p></div><div><h2>Check before part 3</h2>'+ul([
        'Each box inside its range, the measurement on the stud; counter outlets one height above the counter.',
        'Circuits 1 and 3 level, in their own holes, inside 24″ to 34″; nothing in the strip behind the panel.',
        'Each cable labeled at both ends; 36″ coil at the panel.'
      ])+'</div></div>');
    return s1+s2;
  }

  /* ---------- Part 3: south wall (sink) ---------- */
  function builderSouth(d,l){
    const s1=page(d,l,'go3-boxes','Part 3 · South wall (sink): the split, the boxes and the cables','Cable A, 4 and 5 leave the panel bottom, share one row at about 30″, turn through the SE corner and run west behind the base cabinets.',
      fig(splitPicture('south'),'Seen from the south wall: circuit 2 splits inside the panel, the owner’s decision; the panel enclosure is the junction, no new box.')+
      quote('all the circuits on this wall should do the same')+
      '<h2>Box placement</h2>'+placementSouth(d)+
      '<h2>Cables in this part</h2>'+cableTable2(d,l)+'<p class="legend">The south wall elevation, with the row and where each box may move, is on sheet %ZONES%.</p>');
    const s2=page(d,l,'go3-corner','Part 3 · South wall (sink): through the corner framing','Cable A, 4 and 5 turn from the fridge wall onto the south wall through the SE corner framing, staying level. This is the one corner page; it covers all three.',
      quote('we would probably best go horizontally even through the corner joist if possible')+
      fig(cornerSection(),'Plan view at the drilled row. Two holes, one from each wall, meet in the middle of the corner wood.')+
      '<h2>The corner steps</h2>'+cornerList()+
      '<div class="two wide-fig"><div><h2>What to watch for</h2>'+ul([
        'A corner is two or three studs plus blocking: 4 1/2″ to 6″ of old, hard wood.',
        'The drill can kick hard: brace your body, use the side handle.',
        'No notches in the corner: holes only.'
      ])+note('If it cannot be drilled','<p>Stop. The owner decides how the cables reach the south wall. No notching, no reroute on your own.</p>','hold')+'</div><div>'+fig(holeNarrow(),'Every hole in this part.','fig-small')+'</div></div>');
    const s3=page(d,l,'go3-zones','Part 3 · South wall (sink): why the boxes go where they go','The sink boxes are the owner’s main worry: placed to code, horizontal, each with its reason and its limits.',
      quote('i’m most worried about the placement of the sink boxes')+quote('placed to be according to code. also make them horizontal')+
      ul([
        'The sink is set at 87″ from the SE corner (sink base 72″ to 102″); the cabinets leave no better layout. The owner: this is the best that fits.',
        'The window runs from about 73″ to 107″: nothing fits under it. A door casing still goes in by the rear door, and there is no space at all to the right of the window: keep boxes clear of both.',
        'The 6″ filler right of the sink is under 12″: no outlet needed there.',
        'So both south counter outlets go left of the sink, on new blocking in the cover wall over the old pie-safe recess (26″ to 59″). If South 1 moves, recheck East 1 and South 2.'
      ])+
      fig(sinkZones(d),'South wall from inside, equal scale. Teal: the 30″ row; cable A rises to South 1 and South 2, 4 and 5 drop to the under-sink box. Dark marks: suggested spots. Light boxes: where each box can move and still meet code. Bars: which outlet covers which part of the counter. Brown dashed: the pipe at about 20″, to identify on site.'));
    const s4=page(d,l,'go3-cables','Part 3 · South wall (sink): the row, choices and the check','How the cables leave the panel and share the row, what is set on site, the owner’s open choices, and what to bring.',

      '<div class="two even"><div><h2>Leaving the panel and the row</h2>'+ul([
        'Bottom knockouts, one snap-in connector each; drop in the panel’s bay to the row; never through the back. Cable A’s end waits in its 36″ coil.',
        'Row holes 3/4″ to 1″, centered; nail plates where a hole edge is within 1 1/4″ of a face and behind every cabinet back rail.'
      ])+'</div><div>'+note('Three cables share each hole: the check','<p>Cable A, 4 and 5. In a sealed hole (fire caulk at fire blocking) they are six current-carrying wires at 80%: 80% of 30 A leaves 12/2 24 A for its 20 A breaker; 80% of 25 A leaves 14/2 20 A for its 15 A breaker. Both pass. Never a fourth cable; no foam in the holes.</p>')+'</div></div>'+
      '<h2>Field decisions in this part</h2>'+fieldRest(3)+
      '<h2>Owner choices that touch this part</h2>'+ownerTable(3)+
      note('Disposal: two options, same rough-in','<p><strong>Option A</strong>: a disposal worked by an air push button by the faucet, in one 1 1/4″ hole placed at countertop templating. A thin air tube runs to a small control box under the sink; the control box plugs into the right outlet and the disposal plugs into it. No electricity at the button. <strong>Option B</strong>: no disposal; the right outlet stays a spare. No wall switch either way.</p>')+
      '<div class="two even"><div><h2>Equipment & Supplies for part 3</h2><p>Right-angle drill, long nail-tolerant 1″ auger bit, side handle; gauge block, laser, tape, flashlight and a small mirror for the corner; nail plates and fire caulk; yellow 12/2 (cable A, 4) and white 14/2 (5); two 1-gang and one deep 2-gang plastic new-work box; 2×4 blocking; snap-in connectors, staples, pull string, labels; eye and hearing protection.</p></div><div><h2>Check before part 4</h2>'+ul([
        'Boxes inside their ranges, measured on the studs; South 1 and 2 at the East 1 and 2 height above the counter.',
        'Row level, holes centered, plates where needed; three cables per hole, loose around the corner.',
        'Under the sink: hots and neutrals of 4 and 5 apart and tagged. Labels at both ends.'
      ])+'</div></div>');
    return (s1+s2+s3+s4).split('%CORNER%').join(sheetOf(s2)).split('%ZONES%').join(sheetOf(s3));
  }

  /* ---------- Part 4: west range wall ---------- */
  const W_ZERO='north of the south step corner (the south end of the 66 1/4″ range bay)';
  function placementWest(d){
    const v=id=>dev(d,id),hd=v('HD-1');
    return table(PLACE_HEAD,[
      ['West 1','#2 cable B, GFCI outlet; on to West 2',cStart(v('W1').station_in,'north',v('W1').aff_in),'Along the wall: 4″ to 14″, over the left base.<br>Height: 6″ to 12″ above the counter.','Horizontal','Code (CEC 210.52(C)(1)): the 18″ counter left of the range needs an outlet'],
      ['West 2','#2 cable B, GFCI outlet, last on cable B',cStart(v('W2').station_in,'north',v('W2').aff_in),'Along the wall: 52″ to 62″, over the right base.<br>Height: 6″ to 12″ above the counter.','Horizontal','Code (CEC 210.52(C)(1)): the 18″ counter right of the range'],
      ['Range outlet','#6: GFCI outlet (a) or plain outlet (b); the range plugs in here',inch(v('RG-CAB').station_in)+' north, back wall of the right base; '+inch(v('RG-CAB').aff_in)+' up ('+inch(v('RG-CAB').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 50″ to 64″.<br>Height: 12″ to 20″ up, clear of the drawer slides.','Vertical','Owner: inside the right base (the left base has the gas). Range manual: the 4′ cord leaves along the floor and enters the right base low on its side; low and near the range side, it reaches with slack'],
      ['Hood box','#7, the hood wired straight in',inch(hd.station_in)+' north: the hood centerline '+inch(hd.hood_cl_in)+' plus '+inch(hd.offset_from_hood_cl_in)+'; '+inch(hd.aff_in)+' up','Already installed; it stays. Height band 83″ to 86″.','Existing flush 1-gang','Kitchen SPEC. The centerline and the box are measured from the same zero, the step corner'],
      ['Future range box','Empty 1″ EMT to a covered metal box','About 42″ north, 6″ up','North half of the range space, low, clear of the gas outlet.','Covered','SPEC: the future range wires go in conduit all the way, stranded THHN/THWN-2, never Romex']
    ]);
  }
  function cableTable4(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#2 cable B',B.wirePill(d,2,l),'20 A AFCI, shared with cable A','Panel top with 6 and 7, across the attic, down the bay over the left base into West 1; a second piece level at 44″ behind the range to West 2','about '+route(d,2).cable_b_cut_length_ft+' ft, plus about '+route(d,2).w1_w2_cut_length_ft+' ft'],
      ['#6',B.wirePill(d,6,l),'15 A AFCI or AFCI/GFCI (owner choice)','Panel top with the bundle, across the attic, down the right base bay into the range outlet box',len(d,6)],
      ['#7',B.wirePill(d,7,l),'15 A AFCI, handle lock','Panel top with the bundle, across the attic, down inside the chimney cover, clear of the duct, into the existing hood box',len(d,7)],
      ['Future range','Empty 1″ EMT, pull string','None now','From the attic down the range wall to the covered metal box; stranded THHN/THWN-2 pulled later','—']
    ]);
  }
  const RANGE_OPTIONS=()=>runPicture([['(a) AFCI breaker',[['Right base','GFCI outlet']]],['(b) AFCI/GFCI',[['Right base','plain outlet']]]],null,'Range protection, two options: a GFCI outlet in the right base with an AFCI breaker, or a plain outlet with an AFCI/GFCI breaker');
  const BUNDLE_CHECK=note('Cable B, 6 and 7 bundled: the derating check','<p>Where the three run together (the shared knockout, the top plate hole, any sealed attic hole) count six current-carrying wires and hold each to 80%: yellow 12/2 (cable B) still carries 24 A for its 20 A breaker; white 14/2 (6 and 7) still carries 20 A for its 15 A breaker. All three pass. No fourth cable joins them.</p>');
  function builderWest(d,l){
    const s1=page(d,l,'go4-boxes','Part 4 · West range wall: the boxes','Facing west, the south step on the left. Every spot is measured '+W_ZERO+'; heights from the finished floor.',
      fig(westElev(d),'West range wall from inside, equal scale. Light boxes: where each box may move. Dark marks: suggested spots. Teal: cables; dashed: the empty conduit for a future range; dotted: the range cord, from its band along the floor into the right base.')+
      placementWest(d));
    const s2=page(d,l,'go4-bundle','Part 4 · West range wall: the split and the attic run','Cable B, 6 and 7 leave the panel top together and stay together across the attic until each drops into its own stud bay.',
      fig(splitPicture('range'),'Seen from the range wall: circuit 2 splits inside the panel; cable B goes up with 6 and 7. Cable A went in part 3.')+
      fig(atticView(d),'From above, north up. Solid: the drilled diagonal, used where it is shorter. Dashed: along the joists.')+
      '<div class="two even"><div>'+BUNDLE_CHECK+'</div><div><h2>Attic holes</h2>'+ul([
        'At mid-height in each joist, at least 2″ from top and bottom; 1″ holes for the bundle (3/4″ for one cable), never wider than a third of the joist depth; out of the bearing ends.',
        'Mark a straight line first. Staple every 4 1/2′ where the bundle runs along a joist.',
        'Fire caulk in the top plate hole after the pull.'
      ])+'</div></div>');
    const s3=page(d,l,'go4-cables','Part 4 · West range wall: the cables and the range options','Each cable from the panel to its boxes in order, and the two ways to protect the range circuit.',
      fig(runPicture([['#2 B · 20 A · yellow 12/2',[['West 1','9″ north'],['West 2','57″ north']]],['#6 · 15 A · white 14/2',[['Range outlet, right base','52″, 12″ up']]],['#7 · 15 A · white 14/2',[['Hood box','35 1/4″, 84 1/2″ up']]]],null,'Run picture of part 4: cable B, 6 and 7 from the panel to their boxes in order'),'Each cable, from the panel to its boxes in order.')+
      cableTable4(d,l)+
      fig(RANGE_OPTIONS(),'Range protection, owner choice, open. Both breakers 15 A. Suggested start: (a). In (a) the feed lands on LINE; LOAD stays taped.'));
    const s4=page(d,l,'go4-check','Part 4 · West range wall: field decisions and the check','What is set on site in this part, the owner’s open choices, what to bring, and the check before the walls close.',
      '<h2>Field decisions in this part</h2>'+fieldRest(4)+
      '<h2>Owner choices that touch this part</h2>'+ownerTable(4)+
      '<div class="two even"><div><h2>Equipment & Supplies for part 4</h2><p>Right-angle drill, 1″ nail-tolerant auger bit, also for the attic joists; gauge block, laser, tape; nail plates, fire caulk; yellow 12/2 (cable B), white 14/2 (6, 7); two 1-gang and one deep 1-gang plastic new-work box; 1″ EMT, a covered metal box, pull string; a three-cable connector; staples, labels; eye and hearing protection.</p></div><div><h2>Check before the walls close</h2>'+ul([
        'Each box inside its range, measured from the step corner and written on the stud.',
        'The range outlet box low in the right base, near the range side, so the 4′ cord reaches.',
        'Cable B, 6 and 7 unbroken from panel to box: no attic box, no splice.',
        'Conduit empty with a pull string, its box covered. Labels at both ends.'
      ])+'</div></div>');
    return s1+s2+s3+s4;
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
        '<strong>Future range box</strong>: a covered metal box at about 42″, 6″ up, on empty 1″ metal conduit with a pull string. The range wires come later, stranded THHN/THWN-2, never Romex.'
      ])+'<h2>Owner choice, open: step wall</h2><p>'+OWNER[4].options+' Nothing on the range wall changes either way.</p></div></div>',true);
    const s3=page(d,l,'g-go4-pull','Part 4 · Pull, label and check','Pull the three cables one at a time, then check the part.',
      fig(runPicture([['#2 B · 20 A · yellow 12/2',[['West 1','9″ north'],['West 2','57″ north']]],['#6 · 15 A · white 14/2',[['Range outlet, right base','52″, 12″ up']]],['#7 · 15 A · white 14/2',[['Hood box','35 1/4″, 84 1/2″ up']]]],null,'Run picture of part 4'),'Each cable, from the panel to its boxes in order.')+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Out the panel top through one knockout and one top plate hole, all three together.',
        'Cable B: down into West 1; a second piece level at 44″ to West 2.',
        'Circuit 6: down into the range outlet box in the right base.',
        'Circuit 7: down inside the chimney cover to the hood box.',
        'No attic box, no splice in the attic.'
      ])+'<h2>Range protection, the owner’s choice</h2><p>(a) A GFCI outlet in the right base with an AFCI breaker; suggested. (b) An AFCI/GFCI breaker with a plain outlet. The box and cable are the same either way.</p></div><div><h2>Check</h2>'+ul([
        'Each box inside its range, the measurement on the stud.',
        'The range outlet box low in the right base, near the range side.',
        'Nail plates where a hole is close to a face; fire caulk in the top plate hole.',
        'Labels at both ends; conduit empty with a pull string.'
      ])+'<h2>Bring</h2><p>Right-angle drill, 1″ and 3/4″ bits, gauge block, nail plates, fire caulk, yellow 12/2, white 14/2, plastic new-work boxes, 1″ EMT, a covered metal box, staples, labels, eye and ear protection.</p></div></div>'+
      '<h2>Decided on site in this part</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===4&&!f.box).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2+s3;
  }

  /* ---------- Part 6: before the walls close ---------- */
  const WALL_CHECKS=[
    ['Dining Subpanel','Bottom: 1, 2 cable A, 3, 4, 5. Top, south to north: 9 and 10 (HVAC contractor); conduits C and B; 8; conduit D; the bundle (2 cable B, 6, 7) beside the north stud. South side: conduit A','A listed connector in every knockout; each cable end coiled 36″ and labeled; top plate holes sealed with fire caulk; nothing screwed into the strip behind the panel'],
    ['Fridge wall','East 1, East 2, fridge outlet','Circuits 1 and 3 level in their own holes, 24″ to 34″, at least 2″ from the 30″ row; plates on close holes and behind the cabinet rails'],
    ['South wall','South 1, South 2, under-sink box','The 30″ row level through the SE corner, three cables per hole, no foam; South 1 and East 1 add up to 48″ or less; under-sink box east of the drain, never behind the dishwasher'],
    ['Range wall','West 1, West 2, range outlet box in the right base, hood box, future range box','West 1 and West 2 set out to finish flush with the tile; range outlet box low in the right base, near the range side; conduit empty with a pull string, its metal box covered'],
    ['Attic','The bundle; the row of boxes above the panel, each conduit in its own box, covers on','The bundle unbroken: no attic box, no splice on the range-wall run; joist holes at mid-height, out of the bearing ends; guard strips by the hatch and walkway']
  ];
  function builderBeforeClose(d,l){
    return page(d,l,'go6-check','Part 6 · Before the walls close','One walk of every wall with the plan in hand. Nothing is covered until each line below is true and photographed. The box map is on sheet 1; kitchen lights: see Part 5.',
      '<h2>Wall by wall</h2>'+table(['Where','Boxes and cables','True before cover'],WALL_CHECKS)+
      '<div class="two even"><div><h2>On every wall</h2>'+ul([
        'Each box center inside its range, the measurement written on the stud beside it.',
        'Counter outlets one height above the counter, all six; horizontal.',
        'Box fronts set for the finish: 1/2″ drywall, or HardieBacker and tile on the range wall.',
        'Holes 3/4″ to 1″ centered in the stud; drilled, never notched; a nail plate wherever a hole edge is closer than 1 1/4″ to a face.',
        'Staples every 4 1/2′ and near each box; two cables at most under one staple.',
        'Every cable labeled at both ends with its circuit and its box.'
      ])+'</div><div><h2>Photo record</h2>'+ul([
        'Each wall in full, then each box close up with a tape in the shot reading along the wall and up from the floor.',
        'The SE corner holes, the panel top and bottom, the attic bundle at the top plate.',
        'Photos named by wall and box, kept with the plan.'
      ])+note('What stops the cover','<p>A box outside its range, a hole without a needed plate, a spliced bundle, or a cable without a label. Fix it first; the owner decides anything outside a range.</p>','hold')+'</div></div>'+
      '<p><strong>After close-in (part 7)</strong>: devices, plates, breakers on, and the tests. Nothing is connected at the panel before then. <span class="legend"><strong>Bring</strong>: the plan, a tape, a marker, a flashlight, a phone camera, spare labels and nail plates.</span></p>');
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
        '☐ Photos: every wall, every box, the corner, the panel, the attic bundle.'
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
    ['Under-sink, right','#5','15 A GFCI outlet','LINE only; grounds joined with #4','Disposal cord, or the air-switch module (option A); a spare outlet in option B'],
    ['West 1','#2 B','20 A GFCI outlet','Pigtail: on to West 2','Horizontal; front flush with the tile'],
    ['West 2','#2 B','20 A GFCI outlet','LINE only','Horizontal; front flush with the tile'],
    ['Range outlet, right base','#6','(a) 15 A GFCI outlet, or (b) plain 15 A outlet','(a) LINE only. (b) Direct','Owner choice, open; (b) needs the AFCI/GFCI breaker. The range plugs in here'],
    ['Hood','#7','Hood wired straight in','From the existing hood box into the hood’s wiring box','Handle lock on breaker 7'],
    ['Future range box','None','Blank cover','None','Conduit stays empty'],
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
    ['East 1, South 1, West 1','Two 12/2 (in, and on to the next box)','4 wires 9 + device 4 1/2 + grounds 2 1/4 + connectors 2 1/4','18','1-gang deep plastic new-work'],
    ['East 2, South 2, West 2; fridge','One 12/2','4 1/2 + 4 1/2 + 2 1/4 + 2 1/4','13 1/2','1-gang deep; the fridge 1-gang regular, flush'],
    ['Under the sink','12/2 (4) and 14/2 (5), two outlets','wires 4 1/2 + 4; devices 4 1/2 + 4; grounds 2 1/4; connectors 2 1/4','21 1/2','Deep 2-gang plastic new-work'],
    ['Range outlet','One 14/2','4 + 4 + 2 + 2','12','Deep 1-gang plastic new-work'],
    ['Entry dimmers','Three 14/2, two dimmers','6 wires 12 + 2 dimmers 8 + grounds 2 + connectors 2','24','Deep 2-gang plastic new-work'],
    ['Main light; pendant','One 14/2 each','4 + grounds 2 + connectors 2','8','Ceiling box rated for the fixture']
  ];
  function builderDevices(d,l){
    return page(d,l,'go7-devices','Part 7 · Devices after close-in','Every kitchen device in one table, the wall-box fill, then the breakers and the tests.',
      deviceTable()+
      '<h2>Wall-box fill</h2>'+table(['Box','Cables','Count, cu in','Needed, cu in','Box'],WALL_FILL)+'<p class="legend">CEC 314.16(B), section to confirm: each 12 AWG wire 2 1/4 cu in, each 14 AWG 2; each device twice its largest wire; all grounds once; the snap-in connectors once. Use a box marked inside at least the needed volume.</p>'+
      '<div class="two even"><div><h2>For every device</h2>'+ul(DEVICE_RULES)+'</div><div><h2>Plates and finish</h2>'+ul([
        'Plates horizontal on the six counter outlets; plain plates elsewhere.',
        'Range wall: plate tight to the tile; no gap behind it.',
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
  const OWNER_SHORT={'Outlet on the north (entry) wall':'One outlet, or none where cabinets cover the wall','Disposal':'A disposal on an air push button, or none','Dishwasher model':'A 24″ finished-front model, still to choose','Range protection':'A GFCI outlet (suggested), or an AFCI/GFCI breaker with a plain outlet','Outlet on the step wall':'One outlet near the step corner, or none','Pendant fixture':'The designer’s milk-glass pendant (not chosen), or a semi-flush light','Dimmer model':'Two plain dimmers; model still to choose'};
  const ownerShort=()=>table(['Choice','The options, in short','Part'],OWNER.map(o=>[o.what,OWNER_SHORT[o.what]||o.options,String(o.go)]));
  const DECIDED=[
    ['Panel order','Dining Subpanel spaces 1 to 20 in the part 1 order, no gaps','1'],
    ['Two stages','Stage 1 the kitchen; Stage 2 (11 to 14) later, as THHN down conduit A','1'],
    ['Circuit 2','Counter #2. Splits in the panel: cable A to the south wall, cable B up with 6 and 7','1, 3, 4'],
    ['The bundle','2 cable B, 6 and 7 unbroken across the attic; no south or west kitchen attic box','4'],
    ['Counter outlets','Each its own GFCI outlet on LINE only, horizontal, placed within the code limits','2–4'],
    ['Fridge outlet','Its own circuit; a flush box near the north edge, 12″ up; protected at the breaker','2'],
    ['Sink','Center 87″ from the SE corner; under-sink box inside the sink base, never behind the dishwasher','3'],
    ['Range outlet','In the right base; the range’s 4′ cord passes in low on its side','4'],
    ['Hood box','Stays as installed; the hood wired straight in','4'],
    ['Boxes','Plastic new-work boxes, snap-in connectors; the attic boxes and the range box metal','All'],
    ['Kitchen lights','Main light and sink pendant; two plain dimmers at the entry; no 3-way, nothing at the rear door','5'],
    ['Future range','240 V. No cable now; later stranded THHN/THWN-2 through conduit B and the range-wall conduit','1, 4']
  ];
  const MODELS=[
    ['Dining Subpanel','Eaton BRP20L125G','Eaton catalog CA08100002E, p. 33','Knockout spots, top and south side (part 1); undimensioned, so tape-check each on the panel'],
    ['Range','Viking VGCC5304BSS, 30″ gas','Installation manual','Its own circuit; a 4′ cord, low at the back (pages 8, 12, 13), into its outlet low in the right base; page 4 advises against a GFCI breaker (part 4)'],
    ['Hood','Zephyr Savona ZSA-E30AS, 30″ wall chimney','Installation manual and spec sheet','Wired straight in from the hood box; the chimney cover space the cable runs in'],
    ['Fridge','Haier QJS15HYRFS, 28″ counter depth','Installation manual (p. 8); dimension sheet','Its own grounded outlet, no extension cord, 2″ gap at the back'],
    ['Dishwasher','24″ finished front; model open','When chosen','Cord reach to the left under-sink outlet'],
    ['Disposal (option A)','InSinkErator Badger, SinkTop air switch; suggested','Disposal manual; air switch manual and submittal','The module plugs into the right under-sink outlet; one 1 1/4″ hole set at templating'],
    ['Breakers','Type BR AFCI and AFCI/GFCI, handle lock for 7','Breaker spec sheets','Fit the Dining Subpanel; the handle lock keeps the hood circuit off for service'],
    ['GFCI outlets','Slim self-test tamper-resistant, 20 A and 15 A','Installation leaflet','Slim body leaves room in the box for the joins']
  ];
  const modelsTable=()=>table(['Item','Model','Manual','What it sets in this plan'],MODELS);
  function takeoffRows(d){
    const r=n=>route(d,n),rows=[
      ['#1','Yellow 12/2','Panel to East 1, East 1 to East 2',r(1).cut_length_ft],
      ['#2 cable A','Yellow 12/2','Panel to South 1, on to South 2',r(2).cable_a_cut_length_ft],
      ['#2 cable B','Yellow 12/2','Panel, attic, West 1',r(2).cable_b_cut_length_ft],
      ['#2, West 1 to West 2','Yellow 12/2','Level behind the range',r(2).w1_w2_cut_length_ft],
      ['#3','Yellow 12/2','Panel to the fridge outlet',r(3).cut_length_ft],
      ['#4','Yellow 12/2','Panel to the under-sink box',r(4).cut_length_ft],
      ['#5','White 14/2','Panel to the under-sink box',r(5).cut_length_ft],
      ['#6','White 14/2','Panel, attic, range outlet (right base)',r(6).cut_length_ft],
      ['#7','White 14/2','Panel, attic, hood box',r(7).cut_length_ft],
      ['#8','White 14/2','Panel, attic light box, dimmers, lights (part 5)',r(8).cut_length_ft]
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
    ]))+'<p class="legend">Plan lengths come from the drawing; check each against a pull string. 11 to 14: later, in conduit A.</p>';
  }
  const PARTS=[
    ['Breakers','20 A AFCI ×3 (1, 2, 4); 20 A AFCI/GFCI ×1 (3); 15 A AFCI ×3 (5, 7, 8); for 6, 15 A AFCI (a) or 15 A AFCI/GFCI (b); one handle lock (7)'],
    ['GFCI outlets','20 A ×7 (East 1, East 2, South 1, South 2, West 1, West 2, under-sink left); 15 A ×1 (under-sink right); 15 A ×1 more in option (a) for the range'],
    ['Plain outlets','20 A ×1 (fridge); 15 A ×1 for the range in option (b); tamper-resistant'],
    ['Dimmers','Plain wall dimmers ×2 (main light, pendant); model open'],
    ['Wall boxes','1-gang deep plastic new-work ×6 (counter outlets); 1-gang flush ×1 (fridge); deep 1-gang ×1 (range outlet, in the right base); deep 2-gang ×2 (under the sink; entry dimmers); ceiling boxes rated for a fixture ×2 (main light, pendant); hood box: none, it stays'],
    ['Panel conduits','1″ EMT 2 × 10 ft, 1-1/4″ 2 × 10 ft; elbow, 2 couplings; connectors and straps, 4 per size; washers; 4 strings'],
    ['Attic boxes','Metal: 6×6×4 ×2, 4-11/16″ ×5 with covers, 1 ring, the 4″ on hand; 8 ground screws; backer board'],
    ['Future range','1″ EMT down the range wall, connectors, straps, a covered metal box, a pull string'],
    ['Plates','Horizontal plates ×6; a 2-gang plate for the dimmers; plain plates for the rest'],
    ['Small parts','Snap-in connectors at every box entry (18, 5 of them in part 5) and the panel count in part 1; lever connectors; nail plates, fire caulk, staples, labels']
  ];
  const partsTable=()=>table(['Part','Count'],PARTS.concat([['Later, 11 to 14','THHN in conduit A only: 4 hots (2 black, 2 red), 4 whites, 1 green, about 10 ft each'],['Top plate','Steel strap ×1 across the plate over the 1-1/4″ conduit holes']]));
  function builderReference(d,l){
    const s1=page(d,l,'go8-decisions','Part 8 · Decisions, models and manuals','What is decided, the owner’s open choices, and the manuals that set the plan.',
      '<h2>Decided</h2>'+table(['Decision','What it is','Part'],DECIDED)+
      '<h2>Owner choices still open</h2>'+ownerShort()+'<p class="legend">Each is drawn as options in its part; the rough-in there goes in either way.</p>'+
      '<h2>Models and manuals</h2>'+modelsTable());
    const s2=page(d,l,'go8-takeoff','Part 8 · Cable and parts takeoff','Every kitchen cable by circuit and the parts count for circuits 1 to 8. Check stock on hand before ordering.',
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
        'The <strong>Dining Subpanel</strong> sits on the dining side of the fridge wall. Every kitchen cable starts there.',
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
      ])+'<h2>Bring</h2><p>Right-angle drill, 1″ nail-tolerant bit, gauge block, nail plates, yellow 12/2, three 1-gang plastic new-work boxes, snap-in connectors, staples, labels, eye and ear protection.</p></div></div>'+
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
      fig(cornerSection(),'The corner from above: two holes meet in the middle.')+
      '<h2>The corner steps</h2>'+cornerList()+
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
  const API={FIELD,OWNER,GOES,DECIDED,MODELS,PARTS,OWNER_SHORT,cableTakeoff,builderGo0,builderPanel,builderFridge,builderSouth,guidedGo0,guidedPanel,guidedFridge,guidedSouth,builderWest,guidedWest,builderBeforeClose,guidedBeforeClose,builderDevices,guidedDevices,builderReference,guidedReference};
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
    'Counter outlet height, all six':{id:'counterH',kind:'height',min:6,max:12,start:8,codeMax:20},
    'Runs for circuits 1 and 3':{id:'runs12',kind:'runs',min:24,max:34,start1:34,start2:24,clear:2,strip:53},
    'South 1 position':{id:'S1',kind:'box',wall:'south',min:27,max:38,start:30},
    'South 2 position':{id:'S2',kind:'box',wall:'south',min:48,max:58,start:55},
    'Sink wall outlet height':{id:'counterH',kind:'same'},
    'Under-sink box':{id:'DW-GD',kind:'box',wall:'south',min:74,max:82,start:76,hmin:14,hmax:20,hstart:15},
    'Drilled row height':{id:'row',kind:'level',min:28,max:32,start:30,clear:2},
    'Through the corner framing':{id:'corner',kind:'yesno'},
    'Holes through the top plate above the panel':{id:'holes',kind:'holes',max:4},
    'West 1 and West 2 positions':{id:'W',kind:'pair',wall:'west',boxes:[{id:'W1',min:4,max:14,start:9},{id:'W2',min:52,max:62,start:57}]},
    'Range outlet, in the right base':{id:'RG-CAB',kind:'box',wall:'west',min:50,max:64,start:52,hmin:12,hmax:20,hstart:12},
    'Cable B cut-over, West 1 to West 2':{id:'cutB',kind:'level',min:40,max:48,start:44,block:68},
    'Attic path for the bundle':{id:'attic',kind:'choice'},
    'Range-wall conduit and covered box':{id:'conduit',kind:'fixed',at:42,up:6},
    'Where each Stage 2 cable ends in the attic':{id:'stage2box',kind:'note'},
    /* Part 5, the lights: read in the Interactive Plan from the Guided pages, no live control. */
    'Attic light box':{id:'LT-ATTIC',kind:'note'},
    'Entry dimmer box':{id:'LT-ENTRY',kind:'note'},
    'Main ceiling light box':{id:'LT-MAIN',kind:'note'},
    'Pendant box':{id:'LT-PEND',kind:'note'},
    'Attic path of each run':{id:'LT-PATH',kind:'note'},
    'Holes through the top plate of the entry wall':{id:'LT-HOLES',kind:'note'}
  };
  const ES={
    'East 1 position':{what:'Posición de Este 1',range:'De 4″ a 18″ al norte de la esquina SE, y Este 1 más Sur 1 (cada uno medido desde la esquina) no más de 48″',governs:'Código: cada punto de la cubierta a no más de 24″ de un contacto, medido a lo largo del muro y dando vuelta en la esquina',start:'10″',who:'Electricista, dentro del rango'},
    'East 2 position':{what:'Posición de Este 2',range:'De 30″ a 52″ al norte de la esquina SE, y a no más de 48″ de Este 1',governs:'Código: 24″ de alcance hasta el espacio del refrigerador en 54″',start:'45″',who:'Electricista, dentro del rango'},
    'Fridge outlet':{what:'Contacto del refrigerador',range:'De 68″ a 79″ al norte de la esquina SE, cerca del borde norte (izquierdo) del espacio del refrigerador, detrás del refrigerador; centro a 12″ sobre el piso terminado, caja al ras',governs:'Manual del refrigerador: su propio contacto con tierra física, sin extensión, 2″ de espacio atrás, por eso una caja al ras. La propietaria: cerca del borde norte, para alcanzarlo; centro a 12″ de alto',start:'78″, 12″ de alto',who:'Electricista, a lo largo del muro dentro del rango; la altura ya está fijada'},
    'Counter outlet height, all six':{what:'Altura de los contactos de cubierta, los seis',range:'Centro de 6″ a 12″ sobre la cubierta (de 42″ a 48″ sobre el piso con una cubierta de 36″), la tapa libre del salpicadero o del borde del azulejo',governs:'Código: caja a no más de 20″ sobre la cubierta. Si la cubierta no es de 36″, mide desde la cubierta real',start:'8″ sobre la cubierta (44″ de alto)',who:'Electricista; una sola altura para los seis'},
    'Runs for circuits 1 and 3':{what:'Recorridos de los circuitos 1 y 3',range:'De 24″ a 34″ sobre el piso, cada uno en sus propios barrenos, detrás de los gabinetes bajos y debajo de la cubierta; al menos a 2″ de los barrenos de la fila de 30″; fuera de la franja del subtablero (de 53″ para arriba)',governs:'Código: borde del barreno a 1 1/4″ de cada cara del montante o una placa protectora de acero. Franja del subtablero: regla de la propietaria',start:'Circuito 1 a 34″, circuito 3 a 24″',who:'Electricista, dentro del rango'},
    'South 1 position':{what:'Posición de Sur 1',range:'De 27″ a 38″ al oeste de la esquina SE, en el muro nuevo que tapa la alacena, medido rodeando el tubo',governs:'Código: 24″ de alcance, junto con Este 1 dando vuelta en la esquina. El cuarto: el tubo a aprox. 20″, el muro nuevo desde 26″',start:'30″',who:'Electricista, dentro del rango'},
    'South 2 position':{what:'Posición de Sur 2',range:'De 48″ a 58″ al oeste de la esquina SE, en el muro nuevo que tapa la alacena',governs:'Código: 24″ de alcance hasta la orilla de la tarja en 72″. El cuarto: el muro nuevo termina en 59″',start:'55″',who:'Electricista, dentro del rango'},
    'Sink wall outlet height':{what:'Altura de contactos del muro de la tarja',range:'La misma altura que elegiste para Este 1 y Este 2 en la parte 2: centro de 6″ a 12″ sobre la cubierta',governs:'Código: parte de arriba de la caja a no más de 20″ de la cubierta',start:'8″ sobre la cubierta (44″ de alto)',who:'Electricista; igual que en la parte 2'},
    'Under-sink box':{what:'Caja bajo la tarja',range:'De 74″ a 82″ al oeste de la esquina SE, dentro del gabinete de la tarja (de 72″ a 102″), al este del desagüe; centro de 14″ a 20″ de alto',governs:'SPEC: dentro del gabinete de la tarja, nunca detrás del lavavajillas; los cordones del lavavajillas y del triturador deben alcanzar',start:'76″, 15″ de alto',who:'Electricista, dentro del rango'},
    'Drilled row height':{what:'Altura de la hilera de barrenos',range:'De 28″ a 32″, una sola hilera a nivel para el cable A, 4 y 5, al centro de cada montante, al menos a 2″ de los barrenos de los circuitos 1 y 3',governs:'El cuarto: debajo de los contactos, lejos del tubo a aprox. 20″ (identifícalo primero). Código: borde del barreno a 1 1/4″ de cada cara del montante o una placa protectora de acero',start:'30″',who:'Electricista, dentro del rango'},
    'Through the corner framing':{what:'A través de la estructura de la esquina',range:'Barrena por donde los barrenos queden en medio de la madera, lejos de todo tubo y tirante',governs:'Práctica del oficio y los límites de la estructura en la página de la esquina',start:'Dos barrenos, uno desde cada muro, que se juntan en medio',who:'Electricista; si no se puede barrenar, para: decide la propietaria'},
    'Holes through the top plate above the panel':{what:'Barrenos en la solera superior arriba del subtablero',range:'Sellados con sellador contra fuego; hasta cuatro cables de 2 conductores en un barreno sellado (ocho conductores al 70%, nunca arriba del valor de 60 °C: el 12/2 sigue dando 20 A, el 14/2 15 A); cinco o más necesitan otro barreno; un barreno para cada tubo',governs:'Código: tres o más cables en un mismo barreno sellado se reducen juntos (la regla de cables agrupados); sellador contra fuego en cada barreno de la solera superior hacia el ático',start:'En el extremo norte, junto al montante, el paquete (cable B, 6, 7) y 8, cada uno en su barreno; un barreno para cada tubo B, C y D; 9 y 10 (contratista de HVAC) en un barreno en el extremo sur; el tubo A en su propio barreno, pasando el montante sur',who:'Electricista, dentro de los límites'},
    'West 1 and West 2 positions':{what:'Posiciones de Oeste 1 y Oeste 2',range:'Oeste 1: de 4″ a 14″ al norte del quiebre, sobre el gabinete bajo izquierdo. Oeste 2: de 52″ a 62″, sobre el gabinete bajo derecho. Centro de 6″ a 12″ sobre la cubierta',governs:'Código: cada tramo de cubierta de 12″ o más lleva un contacto, cada punto a no más de 24″, caja a no más de 20″ sobre la cubierta. Lejos de los lados de la estufa',start:'9″ y 57″, 8″ sobre la cubierta (44″ de alto)',who:'Electricista, dentro del rango'},
    'Range outlet, in the right base':{what:'Contacto de la estufa, en el gabinete derecho',range:'En el fondo del gabinete bajo derecho (de 48″ a 66″ al norte del quiebre): de 50″ a 64″; centro de 12″ a 20″ de alto, lejos de las correderas de los cajones, al alcance con la puerta abierta',governs:'La propietaria: la estufa se conecta dentro del gabinete derecho; el izquierdo tiene la conexión del gas. Manual de la estufa (Viking VGCC5304BSS): un cordón de 4′ (páginas 8 y 12) que sale de la estufa en una franja de 4 3/8″ de alto a lo largo del piso del hueco de la estufa (página 13) y entra al gabinete derecho abajo, por su costado; por eso la caja va abajo, cerca del lado de la estufa',start:'52″, 12″ de alto',who:'Electricista, dentro del rango'},
    'Cable B cut-over, West 1 to West 2':{what:'Cruce del cable B, de Oeste 1 a Oeste 2',range:'A nivel tras la estufa, de 40″ a 48″ de altura, bajo el refuerzo de madera de la campana (68″), por el centro de cada montante',governs:'Código: placa protectora de acero si el borde del barreno queda a menos de 1 1/4″ de la cara del montante. Lejos de la salida de gas',start:'44″, la altura de la caja',who:'Electricista, dentro del rango'},
    'Attic path for the bundle':{what:'Ruta del paquete en el ático',range:'En diagonal por barrenos a media altura de las viguetas si es más corto, o a lo largo de ellas. Barrenos a 2″ mín. de arriba y abajo, borde a 1 1/4″ del canto, de 1″ para el paquete (3/4″ para un cable), nunca más de un tercio del peralte, fuera de los extremos de apoyo',governs:'Límites del SPEC para el ático. Sin caja en el ático, sin empalme en el ático',start:'En diagonal, si es más corta',who:'Electricista'},
    'Range-wall conduit and covered box':{what:'Tubo EMT y caja tapada del muro de la estufa',range:'Un tubo EMT vacío del ático, bajando por el muro de la estufa, a una caja metálica tapada tras la estufa, lejos de la salida de gas; con cordón guía',governs:'SPEC: los conductores de la futura estufa van después, THHN/THWN-2 de varios hilos en tubo todo el trayecto, nunca cable Romex (NM-B)',start:'Tubo EMT de 1″; caja a aprox. 42″, 6″ de alto',who:'Electricista'},
    'Where each Stage 2 cable ends in the attic':{what:'Dónde termina en el ático cada cable de la Etapa 2',range:'En una caja de conexiones arriba del aislamiento, al alcance desde la pasarela del ático, fijada al costado de una vigueta',governs:'Código: las cajas de conexiones quedan accesibles sin abrir una superficie terminada',start:'Después: la caja A, arriba del tubo A, en la fila de cajas justo arriba del subtablero',who:'Electricista'},
    'Attic light box':{what:'Caja de luces del ático',start:'Al extremo norte de la fila de cajas arriba del subtablero',range:'Al extremo norte de la fila de cajas, en la tabla de respaldo arriba del subtablero del comedor; arriba del aislamiento, la parte de arriba a 1 1/2″ o más bajo el entablado del techo',governs:'La propietaria: una caja de conexiones justo arriba para las luces. Código: una caja de conexiones queda al alcance',who:'Electricista, dentro del rango'},
    'Entry dimmer box':{what:'Caja de atenuadores de la entrada',start:'6″ de la esquina, 48″ de alto',range:'De 4″ a 10″ al oeste de la esquina NE en el muro de la entrada, en el montante más cercano, la placa libre de la moldura de la esquina; centro a 48″ de alto',governs:'La propietaria: en la entrada, lo primero que encuentra la mano derecha al entrar. Práctica del oficio: 48″ de alto',who:'Electricista, dentro del rango'},
    'Main ceiling light box':{what:'Caja de la luz central del techo',start:'58″ al oeste del muro del refrigerador, 75″ al norte del muro sur',range:'Hasta 6″ del inicio en cualquier dirección, en el costado de una vigueta o en un refuerzo entre dos viguetas; nunca cortes una vigueta',governs:'El cuarto: el centro del piso libre entre los frentes de las cubiertas. Estructura: la caja va fijada a madera',who:'Electricista, dentro del rango'},
    'Pendant box':{what:'Caja del colgante',start:'87″ al oeste de la esquina SE, 13″ hacia fuera',range:'En el centro de la tarja, 87″: no se mueve a lo largo del muro. De 12″ a 14″ hacia fuera del muro sur terminado. Si una vigueta estorba, pon la caja en un refuerzo entre viguetas',governs:'La propietaria: un colgante centrado en la tarja, libre del gabinete alto de la esquina y de las repisas',who:'Electricista; las 87″ no se mueven'},
    'Attic path of each run':{what:'Ruta en el ático de cada recorrido',start:'Una diagonal a cada luz, marcada antes con una línea recta',range:'Recta o en diagonal, la más corta, por barrenos al centro de cada vigueta: a 2″ o más de arriba y de abajo, no más anchos que un tercio del peralte de la vigueta, fuera de los apoyos',governs:'Límites de la estructura. La propietaria: una diagonal está bien si va barrenada',who:'Electricista'},
    'Holes through the top plate of the entry wall':{what:'Barrenos en la solera superior del muro de la entrada',start:'Un barreno para los tres',range:'Centrados en la solera. Los tres cables en un barreno, o uno cada uno. Sellador contra fuego en cada barreno',governs:'Código: tres cables en un mismo barreno sellado se reducen juntos: seis conductores al 80 %, nunca arriba del valor de 60 °C, así que el 14/2 sigue dando los 15 A que necesita',who:'Electricista, dentro de los límites'},
  };
  const OWNER_ES={
    'Outlet on the north (entry) wall':{what:'Contacto en el muro norte (entrada)',options:'(a) Un contacto a la mitad del muro norte, en el circuito 1 o 2. (b) Ninguno, donde gabinetes fijos cubren ese muro.',same:'En el muro del refrigerador no cambia nada en ninguno de los dos casos. La propietaria y el electricista fijan la regla de separación para ese muro.'},
    'Disposal':{what:'Triturador',options:'(a) Un triturador con botón neumático junto a la llave del agua. (b) Sin triturador.',same:'El circuito 5 y el contacto derecho bajo la tarja se instalan en los dos casos. Sin apagador de pared en ningún caso.'},
    'Dishwasher model':{what:'Modelo del lavavajillas',options:'Un lavavajillas de frente terminado de 24″; modelo pendiente.',same:'El circuito 4 y el contacto izquierdo bajo la tarja se instalan en los dos casos.'},
    'Range protection':{what:'Protección de la estufa',options:'(a) Un contacto GFCI en el gabinete bajo derecho con una pastilla AFCI normal: recomendado, porque el manual de Viking (página 4) desaconseja una pastilla GFCI. (b) Una pastilla AFCI/GFCI con un contacto sencillo.',same:'La caja del contacto en el gabinete derecho y su cable se instalan en los dos casos. Para empezar: (a).'},
    'Outlet on the step wall':{what:'Contacto en el muro del quiebre',options:'(a) Un contacto cerca de la esquina del quiebre, en el circuito 1 o 2. (b) Ninguno, donde gabinetes fijos cubren ese muro.',same:'En el muro de la estufa no cambia nada. La propietaria y el electricista acuerdan la separación de contactos ahí.'},
    'Pendant fixture':{what:'Lámpara colgante',options:'(a) La sugerencia del diseñador de iluminación, no elegida: una pantalla de vidrio opalino de unas 9″ de ancho en un tubo rígido de latón. (b) Una lámpara semi-empotrada de techo en el mismo lugar, la alternativa del diseñador.',same:'La caja del colgante a 87″, su cable y su atenuador se instalan en los dos casos.'},
    'Dimmer model':{what:'Modelo de atenuador',options:'Dos atenuadores de pared sencillos; modelo aún sin elegir. Sin hub, sin control remoto, sin emparejar, sin sensor.',same:'La caja doble y los tres cables se instalan en los dos casos.'},
  };
  G.FIELD.forEach(r=>{if(CTL[r.what])r.ctl=CTL[r.what];if(ES[r.what])r.es=ES[r.what];});
  G.OWNER.forEach(r=>{if(OWNER_ES[r.what])r.es=OWNER_ES[r.what];});
})(typeof window==='undefined'?globalThis:window);
