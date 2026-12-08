/* Kitchen electrical, R14: one page group per crew go, in the order the owner set (CURRENT-DECISIONS, electrical/SPEC
   "Plan segments"): the Dining Subpanel layout first, then the fridge wall, the south wall (sink), the west range wall;
   the kitchen lights are their own segment, built later.
   Go 0 start · Go 1 Dining Subpanel · Go 2 fridge wall · Go 3 south wall (sink) · Go 4 west range wall ·
   Go 5 before the walls close · Go 6 devices after close-in · Go 7 decisions and models · kitchen lights later.
   This build carries go 0 to go 3. English first: Spanish is made from the fixed English at the owner's publish go.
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
  const T_FLOOR=0.75; /* provisional finished-floor build-up; measured on site in go 0 */
  const sub=h=>'<span class="legend">'+inch(h+T_FLOOR)+' from the bare subfloor</span>';
  const both=h=>inch(h)+' above the floor<br>'+sub(h);
  const COUNTER=36;
  /* Counter outlets lead with the height above the counter (owner, 2026-12-08). */
  const overCounter=h=>'<strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' above the floor on a 36″ counter)<br>'+sub(h)+'<br><span class="legend">Range 6″ to 12″ above the counter (42″ to 48″ up)</span>';

  /* ---------- Field decisions. Each has a range, its limits with their source, a suggested start and who settles it.
     Printed short in go 0 and in full in the go that uses it. ---------- */
  const FIELD=[
    {box:true,go:2,what:'East 1 position',range:'4″ to 18″ north of the SE corner, and East 1 plus South 1 (each measured from the corner) no more than 48″',governs:'Code: every counter point within 24″ of an outlet, measured along the wall and around the corner',start:'10″',who:'Electrician, within the range'},
    {box:true,go:2,what:'East 2 position',range:'30″ to 52″ north of the SE corner, and no more than 48″ from East 1',governs:'Code: 24″ coverage up to the fridge space at 54″',start:'45″',who:'Electrician, within the range'},
    {box:true,go:2,what:'Fridge outlet',range:'68″ to 79″ north of the SE corner (north half of the fridge space); center 40″ to 56″ up, below the fridge top',governs:'Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back. Owner: near the north edge, for reach',start:'78″, 44″ up',who:'Electrician, within the range'},
    {go:2,what:'Counter outlet height, all six',range:'Center 6″ to 12″ above the counter (42″ to 48″ above the floor on a 36″ counter), the plate clear of the backsplash or tile edge',governs:'Code: box no more than 20″ above the counter. If the counter is not 36″, measure from the actual counter',start:'8″ above the counter (44″ up)',who:'Electrician; one height for all six'},
    {go:2,what:'Runs for circuits 1 and 2',range:'24″ to 34″ above the floor, each in its own holes, behind the base cabinets and below the counter; at least 2″ from the 30″ row holes; out of the panel strip (53″ and up)',governs:'Code: hole edge 1 1/4″ from each stud face or a steel nail plate. Panel strip: owner rule',start:'Circuit 1 at 34″, circuit 2 at 24″',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 1 position',range:'27″ to 38″ west of the SE corner, on the new cover wall, measured around the pipe',governs:'Code: 24″ coverage, with East 1 around the corner. The room: the pipe at about 20″, the cover wall from 26″',start:'30″',who:'Electrician, within the range'},
    {box:true,go:3,what:'South 2 position',range:'48″ to 58″ west of the SE corner, on the new cover wall',governs:'Code: 24″ coverage to the sink edge at 72″. The room: the cover wall ends at 59″',start:'55″',who:'Electrician, within the range'},
    {go:3,what:'Sink wall outlet height',range:'The same height chosen for East 1 and East 2 in go 2: center 6″ to 12″ above the counter',governs:'Code: box top within 20″ of the counter',start:'8″ above the counter (44″ up)',who:'Electrician; match go 2'},
    {box:true,go:3,what:'Under-sink box',range:'74″ to 82″ west of the SE corner, inside the sink base (72″ to 102″), east of the drain; center 15″ to 20″ up',governs:'Code: GFCI buttons reachable, 15″ to 48″ up. Dishwasher and disposal cords must reach. Never behind the dishwasher',start:'76″, 15″ up',who:'Electrician, within the range'},
    {go:3,what:'Drilled row height',range:'28″ to 32″, one level row for cable A, 4 and 5, centered in each stud, at least 2″ from the holes for circuits 1 and 2',governs:'The room: above the pipe run at about 22″ and below the outlets. Code: hole edge 1 1/4″ from each stud face or a steel nail plate',start:'30″',who:'Electrician, within the range'},
    {go:3,what:'Through the corner framing',range:'Drill through where the holes stay in the middle of the wood, clear of every pipe and brace',governs:'Trade practice and the framing limits on the corner page',start:'Two holes, one from each wall, meeting in the middle',who:'Electrician; if it cannot be drilled, stop: the owner decides',whoBrief:'Electrician; the owner if it cannot be drilled'},
    {box:true,go:4,what:'West 1 and West 2 positions',range:'On the counter each side of the range, within the 24″ coverage limit, center 6″ to 12″ above the counter',governs:'Code: counter coverage and the 20″ height limit',start:'9″ and 57″ north of the south step',who:'Electrician, within the range'},
    {box:true,go:4,what:'Range cabinet box',range:'Back wall of the right base cabinet, center 12″ to 20″ up, clear of the drawer slides',governs:'Owner: right base, because the left base has the gas connection. Code: the box stays reachable',start:'62″ north of the south step, 15″ up',who:'Electrician, within the range'},
    {box:true,go:4,what:'Outlet behind the range',range:'Inside the range maker’s outlet pocket, beside the gas shutoff, both reachable with the range pulled out',governs:'Range manual: outlet and shutoff pocket',start:'33″ north of the south step, 3″ up',who:'Electrician with the gas fitter'},
    {box:true,go:4,what:'Hood box',range:'Box edges clear of the duct space, within the hood’s wiring area',governs:'Hood manual',start:'33″ north of the south step, 83″ to 86″ up',who:'Electrician'},
    {go:4,what:'Attic path for the bundle',range:'Straight or diagonal across the joists; holes in the middle of each joist, at least 2″ from each edge, no wider than a third of the joist depth',governs:'Framing limits; no splices in the attic',start:'The shorter path',who:'Electrician'},
    {go:1,what:'Holes through the top plate above the panel',range:'Centered in the plate and sealed with fire caulk; up to four 2-wire cables in one sealed hole (eight wires at 70%: 12/2 keeps 21 A, 14/2 keeps 17 1/2 A); five or more need another hole',governs:'Code: cables sharing a sealed hole are checked together (the cable bundling rule); fire caulk at every top plate hole into the attic',start:'The bundle (cable B, 6, 7) in one hole; 11 to 14 in a second; 8 in its own',brief:'Three holes: the bundle; 11 to 14; 8',who:'Electrician, within the limits'},
    {go:1,what:'Where each Stage 2 cable ends in the attic',range:'In a junction box above the insulation, reachable from the attic walkway, fastened to a joist side',governs:'Code: junction boxes stay reachable without opening a finished surface',start:'Beside the walkway, nearest the room it serves',who:'Electrician'}
  ];
  const OWNER=[
    {go:2,what:'Outlet on the north (entry) wall',options:'(a) One outlet midway along the north wall, on circuit 1 or 3. (b) None, where fixed cabinets cover that wall.',same:'Nothing on the fridge wall changes either way. The owner and the electrician settle the spacing rule for that wall.'},
    {go:3,what:'Disposal',options:'(a) A disposal worked by an air push button by the faucet. (b) No disposal.',same:'Circuit 5 and the right outlet under the sink go in either way. No wall switch either way.'},
    {go:3,what:'Dishwasher model',options:'A 24″ finished-front dishwasher; model not chosen yet.',same:'Circuit 4 and the left outlet under the sink go in either way.'},
    {go:4,what:'Range protection',options:'(a) A GFCI outlet in the range cabinet box with a standard AFCI breaker. (b) An AFCI/GFCI breaker.',same:'The cabinet box and the outlet behind the range go in either way.'},
    {go:4,what:'Outlet near the step corner',options:'(a) One outlet near the step corner on the range wall. (b) None.',same:'Nothing else on the range wall changes.'}
  ];
  const fieldTable=(go)=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go).map(f=>[f.what,f.range,f.governs,f.start,f.who]));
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
    for(const [id,lab,dy] of [['W1','West 1',4],['RG-CAB','Range cabinet box',-2],['RG-1','Range outlet, hood above',4],['W2','West 2',8]]){const v=dv(id);if(v)b+=sq(wx,Y(A-v.station_in),lab,'end',-10,dy);}
    const sw=dv('SW-ENTRY');if(sw)b+=sq(X(W-sw.station_in),Y(0),'Entry dimmers','middle',0,-12);
    const lm=dv('L1-MAIN'),pd=dv('T1-T2-T3');
    if(lm)b+='<circle cx="'+X(W-lm.east_west_x_in)+'" cy="'+Y(H-lm.south_north_y_in)+'" r="7" fill="#fff" stroke="#15766a" stroke-width="2"/>'+T(X(W-lm.east_west_x_in),Y(H-lm.south_north_y_in)+24,'Main light','tag');
    if(pd)b+='<circle cx="'+X(W-pd.stations_from_se_in[0])+'" cy="'+Y(H-pd.offset_from_south_wall_in)+'" r="7" fill="#fff" stroke="#15766a" stroke-width="2"/>'+T(X(W-pd.stations_from_se_in[0])-12,Y(H-pd.offset_from_south_wall_in)+4,'Pendant over the sink','tag','end');
    b+=T(X(W-N/2),Y(0)-28,'Entry wall (north)','datum');
    b+=T(X(W/2),Y(H)+62,'South wall (sink): go 3','datum');
    b+=D.vtxt(X(W)+104,Y(H/2)+60,'Fridge wall (east): go 2','datum');
    b+=D.vtxt(X(W-N)-170,Y(A/2),'West range wall: go 4','datum');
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
      lab+=T(X(W)+12,E(st('E1'))+4,'East 1 · #1','tag','start')+T(X(W)+12,E(st('E2'))+4,'East 2 · #1','tag','start')+T(X(W)+12,E(st('REF-1'))+4,'Fridge · #2','tag','start');
      lab+=T(ex(2)-12,E(pc)-4,'Dining Subpanel: cables','tag','end')+T(ex(2)-12,E(pc)+10,'leave its bottom','tag','end');
      lab+=T(ex(2)-12,E(60),'#1 and #2 in their','tag','end')+T(ex(2)-12,E(60)+14,'own holes, 24″ to 34″ up','tag','end');
      lab+=T(X(W/2),Y(H)+22,'South wall (sink): go 3','small');
    }else{
      const s1=st('S1'),s2=st('S2'),sk=st('DW-GD');
      for(const [lane,end] of [[0,s2],[1,sk],[2,sk]])b+=P([[X(W),E(pc)],[ex(lane),E(pc)],[ex(lane),sy(lane)],[S(end),sy(lane)],[S(end),Y(H)]],CABLE);
      b+=L(S(s1),sy(0),S(s1),Y(H),'floor');
      b+=sq(S(s1),Y(H))+sq(S(s2),Y(H))+sq(S(sk),Y(H));
      lab+=T(ex(2)-12,E(pc)-4,'Dining Subpanel: cable A, 4','tag','end')+T(ex(2)-12,E(pc)+10,'and 5 leave its bottom','tag','end');
      lab+=T(S(s1),Y(H)+20,'South 1','tag')+T(S(s1),Y(H)+34,'#3 cable A','tag');
      lab+=T(S(s2),Y(H)+20,'South 2','tag')+T(S(s2),Y(H)+34,'#3 cable A','tag');
      lab+=T(S(sk),Y(H)+20,'Under sink','tag')+T(S(sk),Y(H)+34,'#4 and #5','tag');
      lab+=T(ex(2)-12,E(60),'30″ row from the panel','tag','end')+T(ex(2)-12,E(60)+14,'south to the corner','tag','end');
      lab+=T(S(102),sy(2)-14,'Through the SE corner framing, then west behind the base cabinets','tag');
      lab+=D.vtxt(X(W)+22,E(80),'Fridge wall: go 2');
    }
    lab+=T(X(W)+12,Y(H)+20,'SE corner','datum','start');
    lab+=T(X(W-N/2),Y(H*0.3),'Kitchen','room');
    lab+=D.vtxt(X(W-N)-12,Y(A/2),'West range wall: go 4');
    return svg(720,Y(H)+52,seg===2?'Plan of go 2: circuits 1 and 2 from the panel bottom along the fridge wall':'Plan of go 3: cable A and circuits 4 and 5 from the panel bottom, through the corner, along the south wall',b+lab);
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
  /* Circuit 3 splits inside the Dining Subpanel: one breaker, one pigtail, two cables. */
  function splitPicture(view){
    let b='',lab='';const UP=view==='south'?GREY:CABLE2,UPB=view==='south'?GREY:CABLE;
    b+=R(220,90,200,130,'cab');
    const brk=(x,n)=>R(x,110,30,22,'shell','')+T(x+15,125,n,'tag');
    b+=brk(235,'6')+brk(275,'7');
    b+='<rect x="345" y="110" width="50" height="22" fill="#fffefa" stroke="#1d4945" stroke-width="2"/>'+T(370,125,'3','tag');
    b+='<rect x="300" y="175" width="30" height="18" fill="#f3e9c8" stroke="#7a5a2a" stroke-width="1.4"/>';
    b+=P([[330,184],[370,184],[370,132]],'fill="none" stroke="#9f482b" stroke-width="2.4"');
    b+=P([[250,110],[250,56],[40,56]],UP)+P([[290,110],[290,48],[40,48]],UP);
    b+=P([[315,175],[315,40],[40,40]],UPB);
    b+=P([[315,193],[315,250],[700,250]],CABLE);
    b+=R(600,242,20,16,'symbol')+R(670,242,20,16,'symbol');
    lab+=T(40,28,'Up to the range wall with 6 and 7','label','start');
    lab+=T(40,74,view==='south'?'Cable B: go 4':'Cable B, 6, 7: go 4','small','start');
    lab+=T(335,74,'The three leave the panel top together','small','start');
    lab+=T(335,238,'Right to the sink-wall counter outlets','label','start');
    lab+=T(335,268,'Cable A, 30″ row, SE corner','small','start');
    lab+=T(610,276,'South 1','tag')+T(680,276,'South 2','tag');
    lab+=T(210,165,'Dining Subpanel','label','end')+T(210,181,'(dining side of the fridge wall)','small','end');
    lab+=L(395,121,440,121,'leader')+T(446,125,'Breaker 3: only the pigtail on its terminal','small','start');
    lab+=T(446,147,'Breakers 6 and 7: their own cables','small','start');
    lab+=L(330,186,440,184,'leader')+M(446,180,['Lever connector: the pigtail,','cable A and cable B joined'],'small','start');
    return svg(720,286,'Circuit 3 splits inside the Dining Subpanel: cable A to the south wall, cable B up with circuits 6 and 7',b+lab);
  }
  /* Fridge wall, facing east (SE corner on the right): bands where each box can move, the runs for circuits 1 and 2.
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
    /* runs band for circuits 1 and 2 */
    b+=box(0,82,24,34,'',' fill="#f1e6c6" opacity=".75"');
    b+=L(X(54),Y(C),X(0),Y(C),'floor');
    const zone=(s0,s1,h0,h1)=>box(s0,s1,h0,h1,'',' fill="#bfe6d6" stroke="#15766a" stroke-width="1"');
    b+=zone(4,18,42,48)+zone(30,52,42,48)+zone(68,79,40,56);
    /* the 30 in row belongs to go 3: grey */
    b+=P([[X(20.25),Y(53)],[X(20.25),Y(30)],[X(0),Y(30)]],GREY);
    /* circuit 1: panel to East 1, then the cut-over under the panel to East 2 */
    b+=P([[X(17),Y(53)],[X(17),Y(34)],[X(10),Y(34)],[X(10),Y(44)]],CABLE);
    b+=P([[X(10),Y(34)],[X(45),Y(34)],[X(45),Y(44)]],CABLE);
    /* circuit 2: panel to the fridge outlet */
    b+=P([[X(23.5),Y(53)],[X(23.5),Y(24)],[X(78),Y(24)],[X(78),Y(44)]],CABLE);
    b+=R(X(10)-7,Y(44)-4,14,8,'symbol')+R(X(45)-7,Y(44)-4,14,8,'symbol')+R(X(78)-4,Y(44)-7,8,14,'symbol');
    lab+=T(X(11),Y(48)-6,'East 1','tag')+T(X(41),Y(48)-6,'East 2','tag')+T(X(73.5),Y(56)-6,'Fridge outlet','tag');
    lab+=T(X(30),Y(34)+14,'#1, 34″','tag')+T(X(62),Y(24)-5,'#2, 24″','tag');
    lab+=M(X(9),Y(30)+14,['30″ row,','go 3'],'tiny');
    lab+=M(X(20.25),Y(57.6),['Panel:','no screws'],'tiny','middle',11);
    lab+=T(X(44),Y(56.6),'Upper cabinet','tiny');
    lab+=T(X(18),Y(14),'Corner base','tiny')+M(X(45),Y(18),['Drawer','base'],'tiny')+T(X(68),Y(12),'Fridge space','tiny')+M(X(111.25),Y(50),['Hall','opening'],'tiny');
    lab+=T(X(0),Y(top)-10,'SE corner','datum','end')+T(X(Lw),Y(top)-10,'North end','datum','start');
    for(const h of [24,30,34,44,53]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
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
    for(const [id,name] of [['cab-s-corner','Corner base'],['cab-s-trash','Pullout'],['cab-s-dw','Dishwasher'],['cab-s-sink','Sink base'],['cab-s-filler','']]){const v=z(id);b+=R(X(v.start_in),Y(C),(v.end_in-v.start_in)*k,C*k,'cab');if(name)lab+=T(X((v.start_in+v.end_in)/2),Y(5),name,'tiny');}
    b+=R(X(win.start_in),Y(top),(win.end_in-win.start_in)*k,(top-win.sill_aff_in)*k,'opening');
    lab+=M(X(win.center_in),Y(62),['Window:','no outlet','fits below'],'tiny');
    b+='<rect x="'+X(108)+'" y="'+Y(top)+'" width="'+(door.start_in-108)*k+'" height="'+top*k+'" fill="#f6e2d6" stroke="#9f482b" stroke-dasharray="4 3"/>';
    lab+=D.vtxt(X(112.2)+4,Y(top/2),'Door casing to come','tiny');
    b+=R(X(door.start_in),Y(top),(126-door.start_in)*k,top*k,'opening');
    lab+=M(X(121.2),Y(56),['Rear','door'],'tiny');
    const p0=pie.photo_scaled_start_in,p1=pie.photo_scaled_end_in;
    b+='<rect x="'+X(p0)+'" y="'+Y(top)+'" width="'+(p1-p0)*k+'" height="'+(top-pie.aff_bottom_model_in)*k+'" fill="#eef4ee" stroke="#567881" stroke-dasharray="6 4"/>';
    lab+=M(X((p0+p1)/2),Y(63.2),['Old pie-safe recess:','new cover wall'],'tiny');
    b+=P([[X(pipe.station_in),Y(top)],[X(pipe.station_in),Y(pipe.run_aff_in)],[X(pipe.run_end_in),Y(pipe.run_aff_in)]],'fill="none" stroke="#b8642f" stroke-width="4" opacity=".8"');
    lab+=M(X(pipe.station_in)-6,Y(52),['Pipe,','about 20″'],'tiny','end');
    b+=L(X(0),Y(C),X(win.start_in),Y(C),'floor');
    b+='<line x1="'+X(0)+'" x2="'+X(72)+'" y1="'+Y(C+20)+'" y2="'+Y(C+20)+'" stroke="#932f26" stroke-width="1" stroke-dasharray="3 3"/>';
    lab+=M(X(1),Y(C+20)-18,['Code top','limit 56″'],'tiny','start',12);
    const zone=(a,z0,h0,h1)=>'<rect x="'+X(a)+'" y="'+Y(h1)+'" width="'+(z0-a)*k+'" height="'+(h1-h0)*k+'" fill="#bfe6d6" stroke="#15766a" stroke-width="1"/>';
    b+=zone(27,38,42,48)+zone(48,58,42,48)+zone(74,82,15,20);
    b+=P([[X(0),Y(30)],[X(sk.station_in),Y(30)],[X(sk.station_in),Y(sk.aff_in)+6]],CABLE)+P([[X(s1.station_in),Y(30)],[X(s1.station_in),Y(s1.aff_in)]],CABLE)+P([[X(s2.station_in),Y(30)],[X(s2.station_in),Y(s2.aff_in)]],CABLE);
    lab+=T(X(60),Y(30)+14,'30″ row: A, 4, 5','tag');
    const spot=(s,h)=>R(X(s)-7,Y(h)-4,14,8,'symbol');
    b+=spot(s1.station_in,s1.aff_in)+spot(s2.station_in,s2.aff_in)+R(X(sk.station_in)-6,Y(sk.aff_in)-6,12,12,'symbol');
    lab+=T(X(27)+2,Y(48)-6,'South 1','tag','start')+T(X(58),Y(48)-6,'South 2','tag','end');
    lab+=T(X(82)+6,Y(17)+4,'Under-sink box','tag','start');
    for(const h of [15,22,30,36,44,56]){b+=L(ox-8,Y(h),ox,Y(h),'dim');lab+=T(ox-11,Y(h)+4,inch(h),'tiny','end');}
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
    b+=tag(318,470,['South 1','about 30″'],'end');
    b+=tag(560,750,['South 2','about 55″']);
    b+=tag(20,90,['Foam pipe,','about 20″','from corner']);
    b+=tag(400,280,['Old pie-safe recess:','covered by a new wall']);
    b+=tag(870,610,['Window: nothing','fits below it']);
    b+=tag(1390,380,['Door casing','still to','go in'],'end');
    return svg(W,H,'Reference photo of the south wall, facing south, before cover',b);
  }

  /* Dining Subpanel seen from the dining room: 20 spaces, odd numbers on the left, every cable exit. 16 units per inch. */
  const SPACES={1:['East counter','k'],2:['Fridge','k'],3:['South and range wall counters','k'],4:['Dishwasher','k'],5:['Disposal','k'],6:['Range','k'],7:['Hood','k'],8:['Lights','k'],9:['Furnace (HVAC contractor)','h'],10:['Attic service outlet (HVAC)','h'],11:['Stage 2: living room, bedroom','s'],12:['Stage 2: dining room, hallway','s'],13:['Stage 2: bathroom','s'],14:['Stage 2: laundry closet','s']};
  function panelFront(){
    let b='',lab='';const x0=245,y0=104,w=230,h=222,rh=20.4;
    b+=R(x0,y0,w,h,'cab');
    b+=L(x0+w/2,y0+12,x0+w/2,y0+h-12,'dim');
    const fill={k:'fill="#fffefa" stroke="#1d4945" stroke-width="1.6"',h:'fill="#e4e8e6" stroke="#69817b"',s:'fill="#f1e6c6" stroke="#9a7b3c"',x:'fill="none" stroke="#69817b" stroke-dasharray="4 3"'};
    for(let r=0;r<10;r++){for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w/2+8:x0+10,y=y0+12+r*rh,sp=SPACES[n]||['Spare','x'];
      b+='<rect x="'+x+'" y="'+y+'" width="'+(w/2-18)+'" height="'+(rh-5)+'" '+fill[sp[1]]+'/>'+T(x+(w/2-18)/2,y+12.5,String(n),'tag');
      lab+=side?T(x0+w+8,y+12.5,sp[0],'small','start'):T(x0-8,y+12.5,sp[0],'small','end');
    }}
    /* top exits */
    const tops=[['3B, 6, 7',262,'bundle'],['8',294],['11',320],['12',346],['13',372],['14',398],['Spare EMT',428,'emt'],['EMT: range',456,'emt']];
    for(const [name,x,kind] of tops){
      if(kind==='bundle'){for(const dx of [-5,0,5])b+=L(x+dx,y0,x+dx,76,'floor');b+=R(x-11,y0-8,22,10,'symbol');}
      else if(kind==='emt')b+='<rect x="'+(x-5)+'" y="76" width="10" height="'+(y0-76)+'" fill="#fffefa" stroke="#35524d" stroke-width="1.4"/>';
      else b+='<line x1="'+x+'" x2="'+x+'" y1="'+y0+'" y2="76" stroke="#15766a" stroke-width="2.4"/>';
      lab+=D.vtxt(x,38,name,'tiny');
    }
    /* bottom exits */
    [['1',300],['2',330],['3A',360],['4',390],['5',420]].forEach(([n,x])=>{b+='<line x1="'+x+'" x2="'+x+'" y1="'+(y0+h)+'" y2="'+(y0+h+40)+'" stroke="#15766a" stroke-width="2.4"/>';lab+=T(x,y0+h+56,n,'tag');});
    lab+=T(x0-8,82,'Top: straight up to the attic','small','end')+T(x0-8,98,'Square: the clamp for the bundle','small','end');
    lab+=T(x0+w+8,82,'Feeder: side entry, on hold','small','start')+T(x0+w+8,y0+h+30,'Bottom: down the panel bay','small','start');
    return svg(720,y0+h+64,'Dining Subpanel seen from the dining room: twenty spaces and the cables leaving its top and bottom',b+lab);
  }

  /* ---------- Placement tables: every box with its start, its range along and up the wall, and why ---------- */
  const PLACE_HEAD=['Box','Circuit and device','Start (box center)','Range, set on site by the electrician','Faces','Why here'];
  const cStart=(st,from,h)=>inch(st)+' '+from+'; <strong>'+inch(h-COUNTER)+' above the counter</strong> ('+inch(h)+' up; '+inch(h+T_FLOOR)+' from the bare subfloor)';
  const cRange=along=>'Along the wall: '+along+'.<br>Height: 6″ to 12″ above the counter (42″ to 48″ up).';
  function placementFridge(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['East 1','#1, GFCI outlet. Cable in, cable on to East 2 and a pigtail join; only the pigtail on LINE',cStart(v('E1').station_in,'north of the SE corner',v('E1').aff_in),cRange('4″ to 18″ from the corner; East 1 plus South 1 no more than 48″'),'Horizontal','Code: counter within 24″ of an outlet, around the corner. In the bay south of the panel, below the panel strip'],
      ['East 2','#1, GFCI outlet, on the cable from East 1',cStart(v('E2').station_in,'north, over the drawer base',v('E2').aff_in),cRange('30″ to 52″ from the corner, within 48″ of East 1'),'Horizontal','Code: covers the counter up to the fridge space at 54″'],
      ['Fridge outlet','#2, plain tamper-resistant outlet',inch(v('REF-1').station_in)+' north, 4″ inside the north edge of the fridge space; '+inch(v('REF-1').aff_in)+' up ('+inch(v('REF-1').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 68″ to 79″ from the corner.<br>Height: 40″ to 56″ up, below the fridge top.','Vertical, flush box','Owner: north side, for reach. Fridge manual: its own grounded outlet, no extension cord, 2″ gap at the back']
    ]);
  }
  function placementSouth(d){
    const v=id=>dev(d,id);
    return table(PLACE_HEAD,[
      ['South 1','#3 cable A, GFCI outlet. Cable in, cable on to South 2 and a pigtail join; only the pigtail on LINE',cStart(v('S1').station_in,'west of the SE corner, measured around the pipe',v('S1').aff_in),cRange('27″ to 38″ from the corner'),'Horizontal, on new blocking in the cover wall','Owner: horizontal, to code. Code: 24″ coverage with East 1 around the corner'],
      ['South 2','#3 cable A, GFCI outlet, last on cable A',cStart(v('S2').station_in,'west of the SE corner',v('S2').aff_in),cRange('48″ to 58″ from the corner'),'Horizontal, on new blocking in the cover wall','Owner: horizontal, to code. Code: covers the counter to the sink edge at 72″'],
      ['Under-sink box','#4 left and #5 right: two GFCI outlets in a deep 2-gang box. Only the two grounds join; hots and neutrals never touch',inch(v('DW-GD').station_in)+' west of the SE corner, 11″ east of the sink center; '+inch(v('DW-GD').aff_in)+' up ('+inch(v('DW-GD').aff_in+T_FLOOR)+' from the bare subfloor)','Along the wall: 74″ to 82″ from the corner, inside the sink base, east of the drain.<br>Height: 15″ to 20″ up.','Vertical 2-gang','Trade practice: low beside the drain where both cords reach; never behind the dishwasher. Code: buttons 15″ to 48″ up']
    ]);
  }
  const len=(d,n)=>'about '+route(d,n).cut_length_ft+' ft';
  function cableTable1(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#1',B.wirePill(d,1,l),'20 A AFCI','Panel bottom, down the panel bay to its run height (start 34″), south in its own holes to East 1; a second piece back north under the panel, same height, to East 2',len(d,1)],
      ['#2',B.wirePill(d,2,l),'20 A AFCI/GFCI','Panel bottom, down the panel bay to its run height (start 24″), north in its own holes, up into the fridge box',len(d,2)]
    ]);
  }
  function cableTable2(d,l){
    return table(['Circuit','Cable','Breaker','Route','Plan length'],[
      ['#3 cable A',B.wirePill(d,3,l),'20 A AFCI, shared with cable B by a pigtail','Panel bottom, south along the 30″ row, through the corner (sheet %CORNER%), west to South 1, then South 2','about '+route(d,3).cable_a_cut_length_ft+' ft'],
      ['#4',B.wirePill(d,4,l),'20 A AFCI','Same holes as cable A, through the corner, down into the under-sink box, left outlet',len(d,4)],
      ['#5',B.wirePill(d,5,l),'15 A AFCI','Same holes as cable A, through the corner, down into the under-sink box, right outlet',len(d,5)]
    ]);
  }
  /* Field decisions that are not a box spot (box spots are in the placement tables). */
  const fieldRest=go=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>f.go===go&&!f.box).map(f=>[f.what,f.range,f.governs,f.start,f.who]));

  /* ---------- Go 0 ---------- */
  const GOES=[
    ['0','Start','Starting corner, floor reference, boxes, field decisions','All walls'],
    ['1','Dining Subpanel','Breaker order, cable exits, the circuit 3 split, Stage 2 runs, spare conduits','Panel and attic'],
    ['2','Fridge wall','Circuits 1 and 2 in their own holes; East 1, East 2, the fridge outlet','Fridge wall (east)'],
    ['3','South wall (sink)','Cable A, 4 and 5 on the 30″ row through the SE corner; the sink wall boxes','South wall'],
    ['4','West range wall','Cable B, 6 and 7 as one bundle across the attic; the range wall boxes','West range wall'],
    ['5','Before the walls close','Cable-by-cable checklist','Every wall'],
    ['6','Devices after close-in','Outlets and the hood, wall by wall','Every wall'],
    ['7','Decisions and models','What is decided and open, appliance models and manuals, materials takeoff','Reference'],
    ['Later','Kitchen lights','Its own segment, coming next','Entry wall and ceiling']
  ];
  function panelSchedule(d,l){
    const W=n=>B.wirePill(d,n,l);
    return table(['Space','Breaker','Cable','Leaves by','Serves','Go'],[
      ['1','20 A AFCI',W(1),'Bottom','East 1, then East 2','2'],
      ['2','20 A AFCI/GFCI',W(2),'Bottom','Fridge outlet; protected at the breaker','2'],
      ['3','20 A AFCI',W(3)+' ×2, pigtailed','A bottom, B top','South 1, South 2 (A); West 1, West 2 (B)','3 and 4'],
      ['4','20 A AFCI',W(4),'Bottom','Dishwasher: left under-sink outlet','3'],
      ['5','15 A AFCI',W(5),'Bottom','Disposal: right under-sink outlet','3'],
      ['6','15 A AFCI or AFCI/GFCI (open)',W(6),'Top','Range: cabinet box, then outlet behind the range','4'],
      ['7','15 A AFCI, handle lock',W(7),'Top','Hood, wired straight in','4'],
      ['8','15 A AFCI',W(8),'Top','Lights: all but the bathroom and laundry closet','Lights, later'],
      ['9','HVAC contractor','Theirs','Top, theirs','Attic furnace','—'],
      ['10','HVAC contractor or our crew (open)','—','Top, theirs','Attic service outlet','—'],
      ['11','20 A AFCI','Yellow 12/2','Top','Stage 2: living room and bedroom outlets','1'],
      ['12','20 A AFCI','Yellow 12/2','Top','Stage 2: dining room and hallway outlets','1'],
      ['13','20 A','Yellow 12/2','Top','Stage 2: bathroom, GFCI outlets at the wall','1'],
      ['14','20 A AFCI/GFCI','Yellow 12/2','Top','Stage 2: laundry closet outlet','1'],
      ['15 to 20','Spares','Two empty 1″ EMT','Top','Three two-pole breakers later; future range wires via a spare EMT','1']
    ]);
  }
  const fieldShort=()=>{const fl=FIELD.slice().sort((p,q)=>p.go-q.go).map(f=>[String(f.go),f.what,f.brief||f.start]),h=Math.ceil(fl.length/2);return '<div class="two even"><div>'+table(['Go','Decision','Start at'],fl.slice(0,h))+'</div><div>'+table(['Go','Decision','Start at'],fl.slice(h))+'</div></div>';};
  function builderGo0(d,l){
    const s1=page(d,l,'go0-start','Go 0 · Start here','One group of pages for each crew go, in order. Read go 0 first.',
      fig(overviewPlan(d),'Floor plan, north up. Squares are boxes; circles are ceiling lights. Each wall carries its name and the go that wires it.')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        '<strong>Dining Subpanel</strong>: on the dining side of the fridge wall; kitchen breakers 1 to 8.',
        '<strong>AFCI breaker</strong>: trips on sparking; on every kitchen circuit.',
        '<strong>GFCI outlet</strong>: Test and Reset buttons. The six counter outlets and the two under the sink, each on LINE only.',
        '<strong>AFCI/GFCI breaker</strong>: both in one, for the fridge, whose outlet hides behind it.'
      ])+'</div><div><h2>Cable and stages</h2>'+ul(['Yellow 12/2 on the 20 A circuits 1 to 4; white 14/2 on the 15 A circuits 5 to 8.','In walls, cables run only straight up, straight down or level.','Plain outlets behind the fridge and the range; the hood wired straight in.','Stage 1: the kitchen, wired and connected. Stage 2: the other rooms, pulled now and capped (go 1).'])+'</div></div>'+
      '<h2>The goes, in order</h2>'+table(['Go','Name','What is done'],GOES.map(g=>[g[0],g[1],g[2]])));
    const s2=page(d,l,'go0-corner','Go 0 · Corner, floor, boxes and field decisions','Where every measurement starts, the floor reference, the boxes, and every spot set on site.',
      '<div class="two even"><div><h2>Where to start measuring</h2>'+ul([
        '<strong>Fridge wall and south wall</strong>: from the inside southeast (SE) corner, where the cabinet runs meet: north along the fridge wall, west along the south wall. Write “SE 0” on tape on both walls.',
        '<strong>West range wall</strong>: from the inside step at its south end, north.',
        '<strong>Entry wall</strong>: from the inside northeast corner, west.'
      ])+'</div><div><h2>Floor reference</h2><p>Heights are above the <strong>finished floor</strong>, not down yet. Measure the build-up from a sample (about ¾″, called t) and mark from the bare subfloor at plan height plus t: 44″ is marked at 44 ¾″. Counter outlets are also given above the counter: 8″ above a 36″ counter is 44″.</p></div></div>'+
      fig(floorSection(),'Plan heights are above the finished floor; add t when marking from the bare subfloor.','fig-mid')+
      '<p><strong>Boxes</strong>: plastic new-work boxes nailed to a stud or blocking; a plastic snap-in connector at every cable entry and exit; grounds join in a lever connector with a pigtail to each device. The hood box stays as installed; the future range box is metal (go 4).</p>'+
      '<h2>Field decisions, all goes</h2>'+fieldShort()+
      '<p class="legend">Each go gives its decisions in full: range, limits and what sets them. Kitchen lights: its own segment, coming next.</p>'+
      '<p><strong>Owner choices still open</strong>, each drawn as options in its go: '+OWNER.map(o=>o.what+' (go '+o.go+')').join('; ')+'.</p>'+
      '<p class="legend"><strong>Words used.</strong> LINE: the terminals where power comes in; the LOAD terminals keep their tape. Pigtail: a short wire from a lever connector to a device or breaker. Drilled row: one line of holes at one height. Nail plate: 1/16″ steel over a hole closer than 1 1/4″ to a stud face. <strong>Bring for go 0</strong>: two tapes, a cross-line laser, painter’s tape, a marker, a floor sample.</p>');
    return s1+s2;
  }

  /* ---------- Go 1: Dining Subpanel ---------- */
  function connectorTable(){
    return table(['Where','Cables','Opening and connector','Count'],[
      ['Bottom','1, 2, 3 cable A, 4, 5','One knockout and one plastic snap-in connector each (two cables in one only where its sheet allows)','5'],
      ['Top','The bundle: 3 cable B, 6, 7','One knockout if its clamp is rated for three cables; otherwise two side by side','1 (or 2)'],
      ['Top','8, kitchen lights','One knockout and connector, used in the kitchen lights segment','1'],
      ['Top','11, 12, 13, 14','One knockout and connector each','4'],
      ['Top','Two empty 1″ EMT','An EMT connector each, with a bushing and a pull string. Mark one “spare; the future range cable is pulled through here later”','2'],
      ['Side','Feeder','On hold: no side cut until the feeder details are final','—'],
      ['Total','','11 cable connectors (12 if the bundle takes two knockouts) and 2 EMT connectors','13 or 14']
    ]);
  }
  function stage2Table(){
    return table(['Circuit','Cable','From the panel top to','At the attic box'],[
      ['11','Yellow 12/2','The common attic junction box on the attic spine','Capped, labeled “11, living room and bedroom, not connected”'],
      ['12','Yellow 12/2','The same common attic junction box','Capped, labeled “12, dining room and hallway, not connected”'],
      ['13','Yellow 12/2','The bathroom attic junction box','Capped, labeled “13, bathroom, not connected”'],
      ['14','Yellow 12/2','The laundry attic junction box','Capped, labeled “14, laundry closet, not connected”'],
      ['Spares 15 to 20','Two empty 1″ EMT','Up into the attic','Bushings on both ends, a pull string in each. One marked “spare; the future range cable is pulled through here later”']
    ]);
  }
  function builderPanel(d,l){
    const s1=page(d,l,'go1-layout','Go 1 · Dining Subpanel: breaker order and cable exits','The panel is laid out before any wall is drilled, so every cable knows its space and its knockout.',
      fig(panelFront(),'From the dining room: odd spaces on the left. Counter circuits 1 and 3 on opposite legs of the bus, for balance. No smoke-alarm or low-voltage breakers. The hired electrician confirms the final layout.')+
      panelSchedule(d,l));
    const s2=page(d,l,'go1-split','Go 1 · Dining Subpanel: the circuit 3 split, the bundle and the openings','Circuit 3 is one 20 A breaker with two cables, joined inside the panel. Cable B leaves the top with circuits 6 and 7 as one bundle.',
      fig(splitPicture('panel'),'Circuit 3 splits inside the panel, the owner’s decision. The panel enclosure is the junction: no new box.')+
      '<div class="two even"><div><h2>The split</h2>'+ul([
        'Cable A (bottom, go 3) and cable B (top, go 4) end in one lever connector with one short pigtail; only the pigtail goes on breaker 3, because a breaker terminal is made for one wire.',
        'Neutrals join the same way with a short white pigtail to the breaker’s load neutral terminal (an AFCI breaker carries the circuit neutral). Grounds go to the ground bar.',
        'Label both at the panel: “3A south counter”, “3B range wall counter”.'
      ])+'</div><div><h2>The top bundle</h2>'+ul([
        'Cable B, 6 and 7 leave the top together, straight up to the attic, across it and down the range wall (go 4). No splice in the attic.',
        'Seal the top plate hole with fire caulk once all three are pulled.'
      ])+note('The bundle check','<p>Cable B is yellow 12/2; 6 and 7 are white 14/2. Bundled or in one sealed hole they are six current-carrying wires, counted at 80%: 12/2 keeps 24 A for its 20 A breaker, 14/2 keeps 20 A for its 15 A breakers. It passes.</p>')+'</div></div>'+
      '<h2>Openings and connectors</h2>'+connectorTable());
    const s3=page(d,l,'go1-stage2','Go 1 · Dining Subpanel: Stage 2 runs, spares and the check','Circuits 11 to 14 are pulled now and left capped in attic junction boxes; the two spare conduits go in empty.',
      stage2Table()+
      '<div class="two even"><div><h2>At the panel</h2>'+ul([
        'Stage 2 cables stay off their breakers; the room runs end capped in the same attic boxes. Romex for 11 to 14 runs on its own, never in conduit.',
        'Panel not mounted yet: mark its outline and knockouts; each cable ends in its labeled 36″ coil at the knockout it will use.',
        'Never through the back of the panel. The feeder side entry and the wall closure stay on hold.'
      ])+'</div><div><h2>In the attic</h2>'+ul([
        'Every attic junction box stays reachable, above the insulation.',
        'Within 6′ of the attic hatch, the walkway or a junction box approach, 1×2 guard strips on both sides of cables crossing the joists.',
        'Fire caulk in every top plate hole once its cables are pulled.',
        'Nothing for the future range is pulled now. The future range cable is pulled later as individual stranded THHN/THWN-2 wires through the spare 1″ EMT, not Romex, in conduit all the way: up to a junction box in the attic, a raceway across the attic, and down the range-wall conduit. The electrician sizes the wires and the crossing when it is pulled.'
      ])+'</div></div>'+
      '<h2>Field decisions in this go</h2>'+fieldRest(1)+
      '<div class="two even"><div><h2>Equipment & Supplies for go 1</h2>'+ul([
        '11 plastic snap-in connectors and a cable clamp rated for three cables',
        'Two 1″ EMT with connectors, bushings and pull strings',
        'Yellow 12/2 for 11 to 14',
        'Three plastic attic junction boxes, caps or lever connectors, labels, fire caulk, 1×2 guard strips'
      ])+'</div><div><h2>Check before go 2</h2>'+ul([
        'Every space labeled 1 to 20; each kitchen cable’s knockout marked.',
        '11 to 14 capped and labeled in the attic, none on a breaker.',
        'Two empty EMT with bushings and pull strings, one marked for the future range; top plate holes sealed.'
      ])+'</div></div>');
    return s1+s2+s3;
  }
  function guidedPanel(d,l){
    const s1=page(d,l,'g-go1-panel','Go 1 · Dining Subpanel','Lay out the panel first: every breaker space, which cable leaves the top and which the bottom, and how circuit 3 splits.',
      fig(panelFront(),'The panel from the dining room. Kitchen 1 to 8; the HVAC contractor’s 9 and 10; Stage 2 11 to 14; spares at the bottom.')+
      '<div class="two even"><div><h2>Which way each cable leaves</h2>'+ul([
        '<strong>Bottom</strong>: 1, 2, 3 cable A, 4 and 5. They go to the fridge wall and the south wall.',
        '<strong>Top</strong>: the bundle (3 cable B, 6, 7), 8, Stage 2 11 to 14, and two empty spare conduits; the future range cable goes through one of them later.',
        'Never through the back of the panel; the feeder side entry is on hold.'
      ])+'</div><div><h2>Circuit 3 splits here</h2><p>One 20 A breaker, two cables. Cable A, cable B and one short pigtail join in a lever connector; only the pigtail goes on breaker 3. The panel is the junction.</p><p><strong>Field tip</strong>: panel not mounted yet? Mark its outline and knockouts; each cable waits in a labeled 36″ coil.</p></div></div>',true);
    const s2=page(d,l,'g-go1-stage2','Go 1 · Stage 2 runs and spares','Pull 11 to 14 to the attic now and cap them; put in the two empty conduits.',
      fig(splitPicture('panel'),'Circuit 3 splits inside the panel: cable A down and right to the south wall, cable B up with 6 and 7.')+
      '<div class="two even"><div><h2>Pull and cap</h2>'+ul([
        '11 and 12: to the common attic junction box. 13: to the bathroom attic box. 14: to the laundry attic box.',
        'Cap every wire and label each cable “not connected”. Leave Stage 2 cables off their breakers.',
        'Two empty 1″ conduits from the panel top to the attic, with bushings and pull strings, for spares 15 to 20. Mark one “spare; the future range cable is pulled through here later”: stranded wires, never Romex, in conduit.'
      ])+'</div><div><h2>Check</h2>'+ul([
        'Every space labeled; bundle clamp rated for three cables, or two knockouts.',
        'Guard strips near the attic hatch and walkway; fire caulk in every top plate hole.'
      ])+'<h2>Bring</h2><p>Snap-in connectors, a three-cable clamp, two 1″ EMT with fittings, yellow 12/2, three plastic junction boxes, caps, labels, fire caulk, 1×2 strips.</p></div></div>'+
      '<h2>Decided on site in this go</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===1).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2;
  }

  /* ---------- Go 2: fridge wall ---------- */
  function builderFridge(d,l){
    const s1=page(d,l,'go2-boxes','Go 2 · Fridge wall: boxes and runs','Circuits 1 and 2 leave the panel bottom and run level, each in its own holes, to East 1, East 2 and the fridge outlet. Counter outlets are measured from the counter first.',
      fig(eastZones(d),'Fridge wall from inside the kitchen, facing east, equal horizontal and vertical scale. Dark marks: suggested spots. Light boxes: where each may move. Tan band: where the runs may go. Tinted strip: the panel; keep boxes and fasteners out. Grey: the go 3 row.')+
      placementFridge(d));
    const s2=page(d,l,'go2-runs','Go 2 · Fridge wall: cables, holes, choices and the check','Each circuit from the panel to its boxes, how the holes are drilled, and what to bring.',
      fig(runPicture([['#1 · 20 A · yellow 12/2',[['East 1','10″ north'],['East 2','45″ north']]],['#2 · 20 A · yellow 12/2',[['Fridge outlet','78″ north']]]],null,'Run picture of go 2: circuits 1 and 2 from the panel to their boxes in order'),'Circuit 1: panel to East 1, then a second cable to East 2. Circuit 2: its own cable to the fridge outlet.')+
      cableTable1(d,l)+
      '<div class="two even"><div><h2>At the panel</h2>'+ul([
        'Bottom knockouts, one plastic snap-in connector each, ¼″ of jacket inside the panel.',
        'Drop inside the panel’s own stud bay to each run height; never through the back of the panel; side cuts on hold.',
        'A 36″ labeled coil at the panel; label both ends with the circuit and where it goes.'
      ])+'</div><div><h2>Holes</h2>'+ul([
        'Each circuit on one level line in its own holes, 2″ or more from the 30″ row holes of go 3.',
        '3/4″ to 1″, centered; drill, never notch. A 1/16″ nail plate where a hole edge is within 1 1/4″ of a face, and behind every cabinet back rail.',
        'Staple within 8″ of a 1-gang box and every 4 1/2′; two cables at most under one staple.'
      ])+'</div></div>'+
      '<h2>Field decisions in this go</h2>'+fieldRest(2)+
      note('Owner choice, open: outlet on the north (entry) wall','<p>'+OWNER[0].options+' '+OWNER[0].same+'</p>')+
      '<div class="two even"><div><h2>Equipment & Supplies for go 2</h2><p>Right-angle drill, 1″ nail-tolerant auger bit and side handle; 1 1/4″ gauge block, laser, tape; 1/16″ nail plates; yellow 12/2; three 1-gang plastic new-work boxes, snap-in connectors, insulated staples, labels; eye and hearing protection.</p></div><div><h2>Check before go 3</h2>'+ul([
        'Each box inside its range, the measurement on the stud; counter outlets one height above the counter.',
        'Circuits 1 and 2 level, in their own holes, inside 24″ to 34″; nothing in the panel strip.',
        'Each cable labeled at both ends; 36″ coil at the panel.'
      ])+'</div></div>');
    return s1+s2;
  }

  /* ---------- Go 3: south wall (sink) ---------- */
  function builderSouth(d,l){
    const s1=page(d,l,'go3-boxes','Go 3 · South wall (sink): the split, the boxes and the cables','Cable A, 4 and 5 leave the panel bottom, share one row at about 30″, turn through the SE corner and run west behind the base cabinets.',
      fig(splitPicture('south'),'Seen from the south wall: circuit 3 splits inside the panel, the owner’s decision; the panel enclosure is the junction, no new box.')+
      quote('all the circuits on this wall should do the same')+
      '<h2>Box placement</h2>'+placementSouth(d)+
      '<h2>Cables in this go</h2>'+cableTable2(d,l)+'<p class="legend">The south wall elevation, with the row and where each box may move, is on sheet %ZONES%.</p>');
    const s2=page(d,l,'go3-corner','Go 3 · South wall (sink): through the corner framing','Cable A, 4 and 5 turn from the fridge wall onto the south wall through the SE corner framing, staying level. This is the one corner page; it covers all three.',
      quote('we would probably best go horizontally even through the corner joist if possible')+
      fig(cornerSection(),'Plan view at the drilled row. Two holes, one from each wall, meet in the middle of the corner wood.')+
      '<h2>The corner steps</h2>'+cornerList()+
      '<div class="two wide-fig"><div><h2>What to watch for</h2>'+ul([
        'A corner is two or three studs plus blocking: 4 1/2″ to 6″ of old, hard wood.',
        'The drill can kick hard: brace your body, use the side handle.',
        'No notches in the corner: holes only.'
      ])+note('If it cannot be drilled','<p>Stop. The owner decides how the cables reach the south wall. No notching, no reroute on your own.</p>','hold')+'</div><div>'+fig(holeNarrow(),'Every hole in this go.','fig-small')+'</div></div>');
    const s3=page(d,l,'go3-zones','Go 3 · South wall (sink): why the boxes go where they go','The sink boxes are the owner’s main worry: placed to code, horizontal, each with its reason and its limits.',
      quote('i’m most worried about the placement of the sink boxes')+quote('placed to be according to code. also make them horizontal')+
      ul([
        'The sink is set at 87″ from the SE corner (sink base 72″ to 102″); the cabinets leave no better layout. The owner: this is the best that fits.',
        'The window runs from about 73″ to 107″: nothing fits under it. A door casing still goes in by the rear door, and there is no space at all to the right of the window: keep boxes clear of both.',
        'The 6″ filler right of the sink is under 12″: no outlet needed there.',
        'So both south counter outlets go left of the sink, on new blocking in the cover wall over the old pie-safe recess (26″ to 59″). If South 1 moves, recheck East 1 and South 2.'
      ])+
      fig(sinkZones(d),'South wall from inside, equal scale. Teal: the 30″ row; cable A rises to South 1 and South 2, 4 and 5 drop to the under-sink box. Dark marks: suggested spots. Light boxes: where each box can move and still meet code. Bars: which outlet covers which part of the counter. Brown: the pipe.'));
    const s4=page(d,l,'go3-cables','Go 3 · South wall (sink): the row, choices and the check','How the cables leave the panel and share the row, what is set on site, the owner’s open choices, and what to bring.',

      '<div class="two even"><div><h2>Leaving the panel and the row</h2>'+ul([
        'Bottom knockouts, one snap-in connector each; drop in the panel’s bay to the row; never through the back. Cable A’s end waits in its 36″ coil for the pigtail.',
        'Row holes 3/4″ to 1″, centered; nail plates where a hole edge is within 1 1/4″ of a face and behind every cabinet back rail.'
      ])+'</div><div>'+note('Three cables share each hole: the check','<p>Cable A, 4 and 5. In a sealed hole (fire caulk at fire blocking) they are six current-carrying wires at 80%: 80% of 30 A leaves 12/2 24 A for its 20 A breaker; 80% of 25 A leaves 14/2 20 A for its 15 A breaker. Both pass. Never a fourth cable; no foam in the holes.</p>')+'</div></div>'+
      '<h2>Field decisions in this go</h2>'+fieldRest(3)+
      '<h2>Owner choices that touch this go</h2>'+ownerTable(3)+
      note('Disposal: two options, same rough-in','<p><strong>Option A</strong>: a disposal worked by an air push button by the faucet, in one 1 1/4″ hole placed at countertop templating. A thin air tube runs to a small control box under the sink; the control box plugs into the right outlet and the disposal plugs into it. No electricity at the button. <strong>Option B</strong>: no disposal; the right outlet stays a spare. No wall switch either way.</p>')+
      '<div class="two even"><div><h2>Equipment & Supplies for go 3</h2><p>Right-angle drill, long nail-tolerant 1″ auger bit, side handle; gauge block, laser, tape, flashlight and a small mirror for the corner; nail plates and fire caulk; yellow 12/2 (cable A, 4) and white 14/2 (5); two 1-gang and one deep 2-gang plastic new-work box; 2×4 blocking; snap-in connectors, staples, pull string, labels; eye and hearing protection.</p></div><div><h2>Check before go 4</h2>'+ul([
        'Boxes inside their ranges, measured on the studs; South 1 and 2 at the East 1 and 2 height above the counter.',
        'Row level, holes centered, plates where needed; three cables per hole, loose around the corner.',
        'Under the sink: hots and neutrals of 4 and 5 apart and tagged. Labels at both ends.'
      ])+'</div></div>');
    return (s1+s2+s3+s4).split('%CORNER%').join(sheetOf(s2)).split('%ZONES%').join(sheetOf(s3));
  }

  /* ---------- Guided Plan: one step per go ---------- */
  function guidedGo0(d,l){
    const s1=page(d,l,'g-go0-design','Go 0 · What you are building','Before any drilling: what the finished kitchen electrical is, its parts, and the order of the work.',
      fig(overviewPlan(d),'The finished kitchen, north up. Squares are boxes; circles are ceiling lights.')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        'The <strong>Dining Subpanel</strong> sits on the dining side of the fridge wall. Every kitchen cable starts there.',
        'Six <strong>counter outlets</strong>, each a GFCI outlet (Test and Reset buttons), sideways, 8″ above the counter.',
        'Two GFCI outlets under the sink: dishwasher and disposal.',
        'Plain outlets behind the fridge and behind the range; the hood wired straight in.'
      ])+'</div><div><h2>How the work is grouped</h2><p>One step per go.</p><ol>'+GOES.filter(g=>g[0]!=='Later').map(g=>'<li value="'+g[0]+'"><strong>'+g[1]+'</strong>: '+g[3]+'</li>').join('')+'</ol><p class="legend">Kitchen lights: its own segment, coming next.</p></div></div>'+
      '<p><strong>Cable for each circuit</strong>: '+[1,2,3,4,5,6,7,8].map(n=>'#'+n+' '+B.wirePill(d,n,l)).join(' · ')+'</p>',true);
    const fl=FIELD.slice().sort((p,q)=>p.go-q.go).map(f=>[String(f.go),f.what,f.brief||f.start]),h=Math.ceil(fl.length/2);
    const s2=page(d,l,'g-go0-start','Go 0 · Before you start','Set your zero, your floor reference and your boxes. Every later step uses them.',
      '<div class="two even"><div><h2>1. Find your starting corner</h2><p>Enter from the hall and face the sink. The inside southeast corner, where the two cabinet runs meet, is where you measure the fridge wall and the south wall from. Write “SE 0” on tape on both walls.</p><h2>2. Set your floor reference</h2><p>The finished floor is not down yet. Measure a sample of the whole build-up (about ¾″): that is t. Mark from the bare subfloor at plan height plus t: a box at 44″ is marked at 44 ¾″.</p></div><div><h2>3. Know your boxes</h2><p>Every new box is a <strong>plastic new-work box</strong>, nailed to a stud or blocking. A plastic <strong>snap-in connector</strong> holds each cable where it enters or leaves. Grounds join in one lever connector with a short pigtail to each device.</p><h2>Field tip</h2><p>A spot shown with a range is yours to set on site, inside that range. Start at the suggested spot; move only if something is in the way.</p></div></div>'+
      fig(floorSection(),'Plan heights are above the finished floor.','fig-mid')+
      '<h2>Spots you set on site</h2><div class="two even"><div>'+table(['Go','What','Start at'],fl.slice(0,h))+'</div><div>'+table(['Go','What','Start at'],fl.slice(h))+'</div></div>'+
      '<p class="legend">Kitchen lights: its own segment, coming next. <strong>Bring</strong>: two tapes, a cross-line laser, painter’s tape, a marker, a floor sample.</p>',true);
    return s1+s2;
  }
  function guidedFridge(d,l){
    const s1=page(d,l,'g-go2-boxes','Go 2 · Fridge wall: set the boxes and runs','Face the fridge wall. Measure along the wall from the SE corner on your right, and up from the counter for the counter outlets.',
      fig(eastZones(d),'Start at the dark mark. Move only inside the light box or the tan band.')+
      '<div class="two even"><div><h2>Boxes</h2>'+ul([
        '<strong>East 1</strong>, sideways. Start 10″ from the corner, 8″ above the counter (44″ up).<br>Along the wall: 4″ to 18″ from the corner.<br>Height: 6″ to 12″ above the counter (42″ to 48″ up).',
        '<strong>East 2</strong>, sideways, over the drawer base. Start 45″, 8″ above the counter.<br>Along the wall: 30″ to 52″, within 48″ of East 1.<br>Height: 6″ to 12″ above the counter.',
        '<strong>Fridge outlet</strong>, upright, a regular flush box. Start 78″, 44″ up, near the north edge of the fridge space so it can be reached.<br>Along the wall: 68″ to 79″.<br>Height: 40″ to 56″ up, below the fridge top.'
      ])+'</div><div><h2>Runs</h2>'+ul([
        '<strong>Circuit 1</strong>: start 34″ up. Panel bay south to East 1; a second cable from East 1 back north under the panel to East 2.',
        '<strong>Circuit 2</strong>: start 24″ up. Panel bay north to the fridge box.',
        'Either may move between 24″ and 34″, behind the base cabinets. Stay 2″ from the go 3 row at 30″ and out of the panel strip.',
        'A 1″ hole in the middle of each stud; gauge block on both faces; closer than 1 1/4″, a steel nail plate.'
      ])+'<h2>Why</h2><p>Code: no counter point more than 24″ from an outlet, and no box more than 20″ above the counter. Fridge manual: its own grounded outlet, no extension cord.</p></div></div>',true);
    const s2=page(d,l,'g-go2-pull','Go 2 · Fridge wall: pull, label and check','Pull both cables one at a time and check the go before moving on.',
      fig(runPicture([['#1 · 20 A · yellow 12/2',[['East 1','10″ north'],['East 2','45″ north']]],['#2 · 20 A · yellow 12/2',[['Fridge outlet','78″ north']]]],null,'Run picture of go 2'),'Each cable, from the panel to its boxes in order.')+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Leave the panel through bottom knockouts, each cable in a snap-in connector. Never through the back of the panel.',
        'Circuit 1: panel to East 1, then a second cable East 1 to East 2.',
        'Circuit 2: panel to the fridge box.',
        'Staple within 8″ of each box; never more than two cables under one staple.'
      ])+'<h2>Label</h2><p>Both ends of every cable: circuit number and where it goes. A 36″ coil at the panel.</p></div><div><h2>Check</h2>'+ul([
        'Each box inside its range, the measurement written on the stud.',
        'East 1 and East 2 at the same height above the counter.',
        'Nail plates where a hole is close to a face, and behind the cabinet rails.',
        'Nothing in the panel strip.'
      ])+'<h2>Bring</h2><p>Right-angle drill, 1″ nail-tolerant bit, gauge block, nail plates, yellow 12/2, three 1-gang plastic new-work boxes, snap-in connectors, staples, labels, eye and ear protection.</p></div></div>'+
      '<h2>Decided on site in this go</h2>'+table(['What','Range','What sets the limit','Start at'],FIELD.filter(f=>f.go===2&&!f.box).map(f=>[f.what,f.range,f.governs,f.start])),true);
    return s1+s2;
  }
  function guidedSouth(d,l){
    const s1=page(d,l,'g-go3-plan','Go 3 · South wall (sink)','One go: circuit 3 cable A and circuits 4 and 5 leave the panel bottom, share one row of holes at about 30″, go through the SE corner and west behind the base cabinets. Set the three sink wall boxes.',
      fig(splitPicture('south'),'Circuit 3 splits inside the panel: cable A comes this way; cable B goes up with 6 and 7 in go 4.')+
      quote('all the circuits on this wall should do the same')+
      '<div class="two even"><div><h2>The order</h2><ol><li>Identify every pipe.</li><li>Mark the three boxes on tape.</li><li>Drill the row along the fridge wall.</li><li>Drill through the corner.</li><li>Drill the row along the south wall.</li><li>Nail the boxes.</li><li>Pull, label and check.</li></ol></div><div><h2>Before you drill</h2>'+ul([
        'Every pipe found and named; an unknown pipe treated as gas.',
        'Laser line at 30″ above the finished floor (30 ¾″ above bare wood). Range 28″ to 32″, above the pipe and below the boxes; keep one height.',
        'The go 2 holes for circuits 1 and 2 found: stay 2″ away.',
        'Brace, siding depth and nails checked at the corner; eye protection on.'
      ])+'</div></div>',true);
    const s2=page(d,l,'g-go3-corner','Go 3 · Drill the row and the corner','One row of holes carries cable A, 4 and 5 through the SE corner framing. Follow every corner step.',
      quote('we would probably best go horizontally even through the corner joist if possible')+
      fig(cornerSection(),'The corner from above: two holes meet in the middle.')+
      '<h2>The corner steps</h2>'+cornerList()+
      '<div class="two wide-fig"><div><h2>Drill the row</h2>'+ul([
        'A 1″ hole in the middle of each stud; line the holes up with the laser so the cables pull straight.',
        'Gauge block on both faces; closer than 1 1/4″, a steel nail plate.',
        'Fridge wall: stay clear of the panel strip, 13″ to 27 1/2″ from the corner and from 53″ up.'
      ])+note('If it cannot be drilled','<p>Stop and tell the owner. She decides; no notching, no new route.</p>','hold')+'<p><strong>Check</strong>: a string pulls through the corner without binding.</p></div><div>'+fig(holeNarrow(),'One hole, on the side of the stud.','fig-small')+'</div></div>',true);
    const s3=page(d,l,'g-go3-sink','Go 3 · Set the sink wall boxes','Face the south wall. Measure along the wall from the SE corner on your left, and up from the counter. These boxes need the most care.',
      quote('i’m most worried about the placement of the sink boxes')+quote('placed to be according to code. also make them horizontal')+
      fig(sinkZones(d),'Facing the south wall, SE corner on your left. Teal: the row and the cables. Start at the dark mark; move only inside the light box.')+
      '<div class="two even"><div><h2>Set them</h2>'+ul([
        '<strong>South 1</strong>, sideways. Start 30″ from the corner, measured around the pipe, 8″ above the counter.<br>Along the wall: 27″ to 38″.<br>Height: 6″ to 12″ above the counter, the same as East 1 and East 2.',
        '<strong>South 2</strong>, sideways. Start 55″, 8″ above the counter.<br>Along the wall: 48″ to 58″.<br>Height: 6″ to 12″ above the counter.',
        '<strong>Under-sink box</strong>, a deep 2-gang box inside the sink base. Start 76″, 15″ up.<br>Along the wall: 74″ to 82″, never behind the dishwasher.<br>Height: 15″ to 20″ up.'
      ])+'</div><div><h2>Field tip</h2><p>If South 1 has to move toward 38″, move East 1 toward the corner so the two still add up to 48″ or less.</p><h2>Why</h2><p>Code: no counter point more than 24″ from an outlet, no box more than 20″ above the counter, GFCI buttons 15″ to 48″ up.</p></div></div>',true);
    const s4=page(d,l,'g-go3-pull','Go 3 · Why here, then pull, label and check','Why the boxes can only go here, then pull the three cables one at a time and check the go.',
      fig(sinkPhoto(),'Facing south, before cover. The marks are approximate; the tape decides.','fig-mid')+
      ul([
        'The sink is set at 87″; the cabinets leave no better layout. Nothing fits under the window.',
        'A door casing still goes in by the rear door, and there is no space at all right of the window: stay clear of both.',
        'So both outlets go on new blocking in the wall that covers the old pie-safe recess.'
      ])+
      '<div class="two even"><div><h2>Pull</h2>'+ul([
        'Out the panel bottom, one snap-in connector per cable.',
        'Cable A: panel, through the corner, South 1, then on to South 2. Its panel end waits for the pigtail.',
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

  const API={FIELD,OWNER,GOES,builderGo0,builderPanel,builderFridge,builderSouth,guidedGo0,guidedPanel,guidedFridge,guidedSouth};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGoes=API;
})(typeof window==='undefined'?globalThis:window);
