/* Kitchen electrical, R14.4: Part 5 · Kitchen lights (circuit 8), its own pass after the west range wall (part 4) and
   before "before the walls close" (part 6). DRAFT (owner, 2026-12-16): five recessed downlights R1 to R5 on Dimmer 1 and
   a sink pendant P1 on Dimmer 2; the positions are NOT fixed. The owner sets the layout once the cabinets are in and
   final; no ceiling hole until then. Before the north wall closes only the entry box and its three cables go in; after
   the ceiling drywall and the cabinets: mark and drill the holes from below, set the boxes from the attic, then run
   the attic cables. Its own file; render-editions.cjs places builderLights and guidedLights
   after the west range wall, and goes.js lists this part's FIELD and OWNER rows in part 0 and part 8.
   Source of every fact: electrical/SPEC (circuit 8 and the accepted walkthrough details), kitchen/SPEC section 5,
   CURRENT-DECISIONS, and the plan data. English first. Drawings are inline SVG from the plan data; the plan and the
   elevation are at equal x and y scale, the run picture is a diagram. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js');
  const {esc,num,svg}=D;
  const GO=5,NEXT=6;
  const rd=n=>Math.round(n*100)/100;
  const inch=n=>num(n)+'″';
  const T=(x,y,s,cl='small',anchor='middle')=>'<text class="'+cl+'" x="'+x+'" y="'+y+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const M=(x,y,lines,cl='small',anchor='middle',lh=14)=>D.mtxt(x,y,lines,cl,anchor,lh);
  const L=(x1,y1,x2,y2,cl)=>'<line class="'+cl+'" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'"/>';
  const R=(x,y,w,h,cl,extra='')=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" class="'+cl+'"'+extra+'/>';
  const P=(pts,style)=>'<path d="'+pts.map((p,i)=>(i?'L':'M')+p[0]+' '+p[1]).join(' ')+'" '+style+'/>';
  const WALL='fill="none" stroke="#15766a" stroke-width="2.6"';            /* cable inside a wall */
  const ATTIC='fill="none" stroke="#15766a" stroke-width="2.6" stroke-dasharray="8 5"'; /* cable in the open attic */
  const ALT='fill="none" stroke="#98a8a4" stroke-width="1.6" stroke-dasharray="3 4"';   /* the square alternative */
  const page=(d,l,id,heading,lead,body,guided)=>B.layout(d,l,id,heading,lead,body,guided).replace('<section class="sheet"','<section class="sheet go"');
  const fig=(s,cap,cl='fig-full')=>B.fig(s,cap,cl);
  const ul=items=>'<ul>'+items.map(t=>'<li>'+t+'</li>').join('')+'</ul>';
  const ol=items=>'<ol class="steps">'+items.map(t=>'<li>'+t+'</li>').join('')+'</ol>';
  const note=(head,inner,cl='note')=>'<div class="'+cl+'"><strong>'+head+'</strong>'+inner+'</div>';
  const quote=s=>'<p class="owner-words">The owner: “'+esc(s)+'”</p>';
  const table=(head,rows)=>'<table><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td>'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';
  const dev=(d,id)=>d.kitchen_devices.find(v=>v.id===id);
  const T_FLOOR=0.75; /* provisional finished-floor build-up; measured on site in part 0 */
  const num_=(x,y,n)=>'<circle cx="'+x+'" cy="'+y+'" r="9" fill="#fffefa" stroke="#15766a" stroke-width="1.6"/>'+T(x,y+4,String(n),'tag');

  /* The numbers this part uses, read from the plan data so nothing is typed twice. */
  function facts(d){
    const sw=dev(d,'SW-ENTRY'),r=d.planned_wire_routes.find(v=>v.sp===8);
    const legs=r.leg_cut_lengths_ft||{};
    const g=d.room_geometry_in,s=g.walls.south.wall_features_from_se_west_in;
    const lights=d.kitchen_devices.filter(v=>v.wall==='ceiling');
    const L_=id=>lights.find(v=>v.id===id);
    return {sw,r,legs,lights,L:L_,p1:L_('P1'),ceil:g.ceiling_height_aff,counter:g.counter_height_aff,
      win:s.find(v=>v.id==='south-window'),door:s.find(v=>v.id==='rear-door'),
      pc:d.subpanel_dining.kitchen_backside_station_from_se_model_in};
  }
  /* The draft feed order on Dimmer 1, then Dimmer 2 (electrical SPEC circuit 8). */
  const TREE=[['ENTRY','R2',1],['R2','R3',1],['R2','R1',1],['R1','R4',1],['R4','R5',1],['ENTRY','P1',2]];
  const DRAFT_LINE='DRAFT: light positions are not fixed. The owner sets the layout once the cabinets are in and final. No ceiling hole until then.';

  /* ---------- Field decisions and open owner choices of this part (same shape as FIELD and OWNER in goes.js) ---------- */
  const FIELD=[
    {box:true,go:GO,what:'Kitchen Light Box',range:'Kitchen Light Box: 4-11/16″ square × 2-1/8″ deep metal box (42 cu in) at the north end of the row of boxes on the backer board above the Subpanel (part 1); above the insulation, top at least 1 1/2″ below the roof deck',governs:'Main metal lighting junction box: the kitchen lights and the four room-light feeds (dining, living, bedroom, hallway) are spliced in it now. Code: junction box stays reachable and sized for total conductor fill',code:'CEC 314.29',start:'North end of the box row above the panel',who:'Electrician, within the range'},
    {box:true,go:GO,what:'Entry dimmer box',range:'4″ to 10″ west of the NE corner on the entry wall, on the nearest stud, the plate clear of the corner trim; center 48″ up. It goes in with its three cables before the north wall closes',governs:'Owner: at the entry, the first thing the right hand finds walking in. Trade practice: 48″ up',start:'6″ from the corner, 48″ up',who:'Electrician, within the range'},
    {go:GO,what:'Each light hole, inside its draft range',range:'Only after the owner sets the layout, once the ceiling drywall and the cabinets are in. Inside the range printed for each light; move only to miss a joist. Measure from the finished wall faces, not the studs',governs:'Owner: the layout is a draft until the cabinets are final. Framing: never cut or notch a joist',start:'The draft spot of each light',brief:'The draft spot; move only to miss a joist',short:'Inside the printed range, only to miss a joist, after the owner sets the layout',who:'Electrician, inside the range, after the owner sets the layout'},
    {go:GO,what:'Attic path of each run',range:'Straight or diagonal, whichever is shorter, through holes drilled in the middle of each joist: 2″ or more from the top and bottom, no wider than a third of the joist depth, out of the bearing ends',governs:'Framing limits. Owner: a diagonal is fine when it is still drilled',start:'A diagonal to each light, marked with a straight line first',brief:'A diagonal to each light',short:'Straight or diagonal, whichever is shorter, through holes drilled in the middle of each joist',who:'Electrician'},
    {go:GO,what:'Holes through the top plate of the entry wall',range:'Centered in the plate. The three cables in one hole, or one hole each. Fire caulk in every hole',governs:'Code: three cables in one sealed hole are derated together: six wires at 80%, never above the 60 °C value, so 14/2 still carries the 15 A it needs',code:'CEC 334.80',start:'One hole for the three',brief:'One hole for the three',short:'One hole for the three, or one each, centered in the plate; fire caulk in every hole',who:'Electrician, within the limits'}
  ];
  const OWNER=[
    {go:GO,what:'Light layout',options:'Draft: five 4″ recessed downlights, R1 to R5, on Dimmer 1, and one sink pendant, P1, on Dimmer 2, at the draft spots in this part. The owner decides how many lights and where once the cabinets are in and final.',same:'The entry box, its two dimmers and its three cables go in before the north wall closes either way. No ceiling hole until the layout is set.'},
    {go:GO,what:'Pendant fixture',options:'Sink pendant P1: the fixture model and how low it hangs are not chosen yet.',same:'P1’s metal box goes in from the attic, rated for the pendant, after the ceiling drywall and the cabinets.'},
    {go:GO,what:'Dimmer model',options:'Two plain wall dimmers; model not chosen yet. No hub, no remote, no pairing, no sensor.',same:'The 2-gang box and all three cables go in either way.'}
  ];
  const gov=f=>(f.code?f.governs.replace('Code:','Code ('+f.code+'):'):f.governs)+(f.codeNote||'');
  const fieldRest=()=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>!f.box).map(f=>[f.what,f.range,gov(f),f.start,f.who]));
  const draftBanner=()=>'<div class="hold" role="note"><strong>DRAFT — light positions are not fixed</strong><p>The owner sets the light layout once the cabinets are in and final. Do not drill any ceiling hole until then. Before the north wall closes, only the entry box and its three cables go in.</p></div>';

  /* ---------- Drawings ---------- */
  /* Run picture, a diagram: the attic above the ceiling line, the kitchen below. Solid: now, before the walls close.
     Dashed: later, after the ceiling drywall and the cabinets, once the owner has set the layout. */
  function runPicture(){
    let b='';const cy=118;
    b+='<rect x="8" y="8" width="704" height="'+(cy-8)+'" fill="#f4f1e6" stroke="none"/>';
    b+=L(8,cy,712,cy,'floor');
    b+=T(704,26,'Attic','datum','end')+T(24,cy+20,'Kitchen','datum','start');
    b+=R(36,222,128,64,'cab')+M(100,246,['Subpanel','breaker 8'],'label',undefined,16);
    b+=P([[100,222],[100,88]],WALL)+num_(100,170,1);
    b+='<rect x="12" y="32" width="196" height="56" fill="#fdf5e2" stroke="#1d4945" stroke-width="1.8" stroke-dasharray="5 3"/>'+M(110,48,['Kitchen Light Box'],'tag')+T(110,64,'4-11/16″ × 2-1/8″ metal','tiny')+T(110,78,'room lights spliced now','tiny');
    b+=P([[208,64],[286,64]],ATTIC)+P([[286,64],[286,206]],WALL)+num_(247,64,2);
    b+=R(240,206,150,56,'shell')+M(315,226,['Entry box','2 dimmers'],'label',undefined,16);
    /* the two dimmer legs up through the top plate: now; coiled in the attic until the layout is set */
    b+=P([[330,206],[330,96]],WALL)+P([[362,206],[362,96]],WALL);
    b+='<circle cx="330" cy="88" r="7" fill="none" stroke="#15766a" stroke-width="2"/><circle cx="362" cy="88" r="7" fill="none" stroke="#15766a" stroke-width="2"/>';
    b+=T(330,186,'D1','tiny')+T(362,186,'D2','tiny');
    /* later: the draft runs, dashed grey-green */
    const LATER='fill="none" stroke="#7ea79c" stroke-width="2" stroke-dasharray="6 4"';
    const lx={R2:430,R3:480,R1:530,R4:590,R5:650,P1:700-8};
    b+=P([[337,88],[430,88],[430,cy]],LATER)+P([[430,100],[480,100],[480,cy]],LATER)+P([[430,76],[530,76],[530,cy]],LATER)+P([[530,94],[590,94],[590,cy]],LATER)+P([[590,104],[650,104],[650,cy]],LATER);
    b+=P([[369,88],[392,88],[392,40],[692,40],[692,cy]],LATER);
    for(const id of ['R2','R3','R1','R4','R5'])b+='<circle cx="'+lx[id]+'" cy="'+(cy+7)+'" r="7" fill="#fff" stroke="#15766a" stroke-width="2" stroke-dasharray="3 2"/>'+T(lx[id],cy+30,id,'tag');
    b+=L(692,cy,692,cy+24,'arrow')+'<path d="M680 '+(cy+44)+' L704 '+(cy+44)+' L697 '+(cy+24)+' L687 '+(cy+24)+' Z" fill="#fff" stroke="#15766a" stroke-width="2" stroke-dasharray="3 2"/>'+T(692,cy+60,'P1','tag');
    b+=T(540,cy+58,'Draft, not fixed: after the cabinets','tag');
    b+=P([[36,318],[80,318]],WALL)+T(88,322,'Now: in a wall, before the walls close','small','start');
    b+=P([[36,338],[80,338]],LATER)+T(88,342,'Later: after the ceiling drywall and the cabinets','small','start');
    b+=M(404,322,['1 power up · 2 across and down to the entry box','D1 leg: R2, R3, R1, R4, R5 · D2 leg: P1'],'small','start',20);
    return svg(720,352,'Run picture of circuit 8: breaker 8 up to the Kitchen Light Box, across and down to the entry box with two dimmers; the two dimmer legs go up now; the draft runs to the recessed lights and the pendant come later',b);
  }

  /* Kitchen from above, north up, equal x and y scale: the draft spots, the range each may move in, and the runs. */
  function atticPlan(d){
    const f=facts(d),g=d.room_geometry_in.walls,W=g.south.length_in,H=g.east.length_in,N=g.north.length_in,A=g.west.range_run_length_in;
    const k=2.5,ox=176,oy=70,X=x=>ox+(W-x)*k,Y=n=>oy+(H-n)*k; /* x: inches west of the fridge wall; n: inches north of the south wall */
    const pts=[[N,H],[0,H],[0,0],[W,0],[W,H-A],[N,H-A]];
    let b='<polygon class="shell" points="'+pts.map(([x,n])=>X(x)+','+Y(n)).join(' ')+'"/>';
    const eh=g.east.zones_from_se_north_in.find(z=>z.id==='east-hall-open');
    b+=R(X(0)-3,Y(eh.end_in),6,(eh.end_in-eh.start_in)*k,'opening')+M(X(0)+12,Y((eh.start_in+eh.end_in)/2)-3,['Hallway','opening'],'small','start');
    b+=R(X(f.win.end_in),Y(0)-3,(f.win.end_in-f.win.start_in)*k,6,'opening');
    b+=R(X(f.door.end_in),Y(0)-3,(f.door.end_in-f.door.start_in)*k,6,'opening');
    b+='<rect x="'+(X(0)+1)+'" y="'+Y(27.5)+'" width="9" height="'+(14.5*k)+'" fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"/>';
    b+=M(X(0)+16,Y(f.pc)-6,['Subpanel,','behind','this wall'],'small','start');
    const ax=X(5),ay=Y(f.pc+11),ex=X(f.sw.station_in),ey=Y(H);
    b+='<rect x="'+X(10)+'" y="'+(ey-5)+'" width="'+rd(6*k)+'" height="10" fill="#d9efe6" stroke="#15766a" stroke-width="1" stroke-dasharray="3 3"/>';
    b+=P([[ax,ay-7],[ax,ey+8],[ex+2,ey+8]],WALL);
    const at=id=>id==='ENTRY'?[ex,ey+8]:[X(f.L(id).east_west_x_in),Y(f.L(id).south_north_y_in)];
    const LATER='fill="none" stroke="#7ea79c" stroke-width="2" stroke-dasharray="6 4"';
    for(const [a,z] of TREE)b+=P([at(a),at(z)],LATER);
    for(const v of f.lights){
      const [x0,x1]=v.x_range_in,[n0,n1]=v.y_range_in;
      b+='<rect x="'+X(x1)+'" y="'+Y(n1)+'" width="'+rd((x1-x0)*k)+'" height="'+rd((n1-n0)*k)+'" fill="#d9efe6" stroke="#15766a" stroke-width="1" stroke-dasharray="3 3"/>';
      const [cx,cy0]=at(v.id);
      b+='<circle cx="'+cx+'" cy="'+cy0+'" r="'+(v.id==='P1'?8:6.5)+'" fill="#fff" stroke="#15766a" stroke-width="2.2" stroke-dasharray="3 2"/>';
    }
    const lab=(id,dx,dy,anchor)=>{const [cx,cy0]=at(id),v=f.L(id);return M(cx+dx,cy0+dy,[id+(id==='P1'?' pendant':''),inch(v.east_west_x_in)+' W, '+inch(v.south_north_y_in)+' N'],'tag',anchor,13);};
    b+=lab('R1',0,-36,'middle')+lab('R2',0,-36,'middle')+lab('R3',0,24,'middle')+lab('R4',-12,-30,'end')+lab('R5',0,24,'middle')+lab('P1',16,-4,'start');
    b+='<rect x="'+(ax-7)+'" y="'+(ay-7)+'" width="14" height="14" fill="#fdf5e2" stroke="#1d4945" stroke-width="1.8" stroke-dasharray="4 2"/>'+R(ex-6,ey-6,12,12,'symbol');
    b+=M(ex-14,ey-34,['Entry box, 2 dimmers',inch(f.sw.station_in)+' from the NE corner, '+inch(f.sw.aff_in)+' up'],'tag','end');
    b+=L(ex-10,ey-22,ex-3,ey-8,'leader');
    b+=M(X(0)+14,ay-34,['Kitchen Light Box','4-11/16″ metal','room lights spliced'],'small','start');
    b+=L(X(0)+12,ay-14,ax+7,ay-2,'leader');
    b+=T((X(f.win.start_in)+X(f.win.end_in))/2+44,Y(0)+16,'Window','small')+T((X(f.door.start_in)+X(f.door.end_in))/2,Y(0)+16,'Rear door','small');
    b+=T(X(0)+8,Y(0)+16,'SE corner (0, 0)','datum','start');
    b+=T(X(N)+4,Y(H)-54,'Entry wall (north)','datum','start')+D.vtxt(X(0)+114,Y(96),'Fridge wall (east)','datum')+D.vtxt(X(N)-14,Y(H-A/2),'West range wall','datum');
    b+=T(40,oy+4,'N','label')+L(40,oy+12,40,oy+46,'arrow')+'<path d="M35 '+(oy+20)+' L40 '+(oy+11)+' L45 '+(oy+20)+'" class="arrow"/>';
    const sx=30,sy=Y(0)+26;b+=L(sx,sy,sx+24*k,sy,'dim')+L(sx,sy-5,sx,sy+5,'dim')+L(sx+24*k,sy-5,sx+24*k,sy+5,'dim')+T(sx+12*k,sy+16,'24″','small');
    b+=T(X(W/2),sy+18,'W = west of the finished east wall face · N = north of the finished south wall face','small');
    b+='<rect x="8" y="256" width="200" height="54" rx="4" fill="#fff2e7" stroke="#ae4e29" stroke-width="1.4"/>'+M(108,272,['DRAFT spots: not fixed','until the owner','sets the layout'],'tag','middle',15);
    return svg(720,sy+30,'Kitchen from above, north up: the draft spots of the five recessed lights and the sink pendant, the range each may move in, the entry box and the Kitchen Light Box',b);
  }

  /* South wall, face on from inside the kitchen (SE corner on the left), equal scale: the pendant spot over the sink. */
  function pendantElevation(d){
    const f=facts(d),W=d.room_geometry_in.walls.south.length_in,C=f.ceil,p=f.p1;
    const k=2.2,ox=150,oy=20,X=x=>ox+x*k,Y=h=>oy+(C-h)*k;
    const UB=55.375,UT=95.375,CU=24,SH=f.win.start_in;
    let b=R(X(0),Y(C),W*k,C*k,'shell');
    b+=R(X(f.win.start_in),Y(f.win.head_aff_in),(f.win.end_in-f.win.start_in)*k,(f.win.head_aff_in-f.win.sill_aff_in)*k,'opening');
    b+=R(X(f.door.start_in),Y(f.door.height_aff_in),(f.door.end_in-f.door.start_in)*k,f.door.height_aff_in*k,'opening');
    const sb=d.room_geometry_in.walls.south.zones_from_se_west_in.find(v=>v.id==='cab-s-sink');
    b+=R(X(0),Y(f.counter),sb.end_in*k,f.counter*k,'cab')+'<rect x="'+X(sb.start_in)+'" y="'+Y(f.counter)+'" width="'+rd((sb.end_in-sb.start_in)*k)+'" height="'+rd(f.counter*k)+'" fill="none" stroke="#74928b"/>';
    b+=R(X(0),Y(UT),CU*k,(UT-UB)*k,'cab');
    b+='<rect x="'+X(CU)+'" y="'+Y(UT)+'" width="'+((SH-CU)*k)+'" height="'+((UT-UB)*k)+'" fill="#f4ead8" stroke="#8a6a3a" stroke-width="1.4" stroke-dasharray="6 3"/>';
    const px=X(p.east_west_x_in),[x0,x1]=p.x_range_in;
    b+='<rect x="'+X(x0)+'" y="'+Y(C)+'" width="'+rd((x1-x0)*k)+'" height="6" fill="#d9efe6" stroke="#15766a" stroke-width="1"/>';
    b+=R(px-7,Y(C),14,5,'symbol')+L(px,Y(C)+5,px,Y(78),'dash');
    b+='<path d="M'+(px-4.5*k)+' '+Y(70)+' L'+(px+4.5*k)+' '+Y(70)+' L'+(px+4)+' '+Y(78)+' L'+(px-4)+' '+Y(78)+' Z" fill="none" stroke="#15766a" stroke-width="2" stroke-dasharray="4 3"/>';
    b+=M(px-12,Y(113),['P1: fixture and hang height open'],'small','end',13);
    b+=M(X(CU/2),Y(91),['Corner','upper,','built'],'small');
    b+=M(X((CU+SH)/2),Y(89)+4,['Open shelves'],'small')+M(X((CU+SH)/2),Y(76)+4,['(planned)'],'small');
    b+=T(X(111),Y(110),'Window','small','start')+L(X(110),Y(108),X(105),Y(101),'leader')+M(X((f.door.start_in+f.door.end_in)/2),Y(48),['Rear','door'],'small');
    b+=T(X(36),Y(14),'Base cabinets','small')+M(X(sb.center_in),Y(22),['Sink','base'],'small');
    for(const [h,s] of [[C,inch(C)+' ceiling'],[f.counter,inch(f.counter)+' counter'],[0,'Finished floor']])b+=L(X(0)-8,Y(h),X(0),Y(h),'dim')+T(X(0)-12,Y(h)+4,s,'small','end');
    const ay=Y(0)+20;b+=L(X(0),ay,px,ay,'dim')+L(X(0),ay-6,X(0),ay+6,'dim')+L(px,ay-6,px,ay+6,'dim')+T(X(0),ay+16,inch(p.east_west_x_in)+' to P1 (draft), '+inch(p.south_north_y_in)+' out','tag','start');
    b+=T(X(0)-12,ay+4,'SE corner','small','end');
    const sx=X(W)-24*k,sy=ay+30;b+=L(sx,sy,sx+24*k,sy,'dim')+L(sx,sy-5,sx,sy+5,'dim')+L(sx+24*k,sy-5,sx+24*k,sy+5,'dim')+T(sx+12*k,sy+16,'24″','small');
    return svg(490,ay+54,'South wall seen from inside the kitchen: the draft spot of the sink pendant P1 over the sink, the fixture and its hang height still open',b);
  }

  /* Side of one attic joist with the cable hole: a diagram of the limits, not a measured joist. */
  function joistHole(){
    let b='';const x0=150,x1=500,y0=10,y1=84,cy=(y0+y1)/2,hx=330;
    b+='<rect x="'+x0+'" y="'+y0+'" width="'+(x1-x0)+'" height="'+(y1-y0)+'" fill="#f4ead8" stroke="#8a6a3a" stroke-width="1.6"/>';
    b+='<circle cx="'+hx+'" cy="'+cy+'" r="8" fill="#fffefa" stroke="#15766a" stroke-width="2.2"/>';
    b+=L(hx,y0,hx,cy-8,'dim')+L(hx-5,y0,hx+5,y0,'dim')+L(hx-5,cy-8,hx+5,cy-8,'dim');
    b+=L(hx,cy+8,hx,y1,'dim')+L(hx-5,y1,hx+5,y1,'dim')+L(hx-5,cy+8,hx+5,cy+8,'dim');
    b+=T(hx+12,y0+17,'2″ or more','small','start')+T(hx+12,y1-7,'2″ or more','small','start');
    b+=M(hx-20,cy-3,['Hole in the middle,','3/4″ for one cable'],'small','end');
    b+=M(x0-10,cy-10,['Side of a joist','in the attic'],'small','end');
    b+=T((x0+x1)/2,y1+18,'Hole no wider than a third of the joist depth. No notches. Not in the ends that sit on the walls.','small');
    return svg(650,y1+26,'Side of an attic joist: the cable hole in the middle of the height, 2 inches or more from the top and the bottom',b);
  }

  /* ---------- Tables ---------- */
  function placement(d){
    const f=facts(d),sub=h=>'<span class="legend">'+inch(h+T_FLOOR)+' from the bare subfloor</span>';
    return table(['Box','Start at','Where it may move','Height','When','Why here'],[
      ['Kitchen Light Box<br><span class="legend">4-11/16″ × 2-1/8″ metal box (42 cu in), blank cover, bonded to green ground screw</span>','North end of the box row above the Subpanel','On the backer board with the spare conduit boxes (part 1)','Above insulation; top 1 1/2″ or more below the roof deck','Now','Main junction box on circuit 8: the kitchen lights and the four room-light feeds, spliced now'],
      ['Entry dimmer box<br><span class="legend">deep 2-gang plastic, 24 cu in or more</span>',inch(f.sw.station_in)+' west of the NE corner, on the entry wall','4″ to 10″ from the corner, on the nearest stud, the plate clear of the corner trim','Center '+inch(f.sw.aff_in)+' above the floor<br>'+sub(f.sw.aff_in),'Before the north wall closes, with its three cables','The first thing the right hand finds walking in from the hallway']
    ]);
  }
  function lightTable(d){
    const f=facts(d),rng=v=>inch(v.x_range_in[0])+' to '+inch(v.x_range_in[1])+' W, '+inch(v.y_range_in[0])+' to '+inch(v.y_range_in[1])+' N';
    return table(['Light (draft)','Draft spot','Where it may move','Dimmer','Notes'],f.lights.map(v=>[v.id+(v.id==='P1'?', sink pendant':', 4″ recessed'),inch(v.east_west_x_in)+' W, '+inch(v.south_north_y_in)+' N',rng(v),String(v.dimmer),v.crew_note_en||'—']))+
      '<p class="legend">From the SE inside corner: W = west of the finished east wall face, N = north of the finished south wall face. Measure from the finished faces, not the studs. Mark from below; move inside the range only to miss a joist.</p>';
  }
  function cableTable(d){
    const f=facts(d),ft=n=>n?n+' ft':'measure';
    return table(['Cable','From','To','Where it lies','When','Plan length'],[
      ['1','Breaker 8, top of the Subpanel','Kitchen Light Box (4-11/16″ metal)','Straight up inside the panel stud bay, through fire-caulked top plate','Now',ft(f.legs.panel_to_attic_box)],
      ['2','Kitchen Light Box','Entry 2-gang dimmer box','Across the attic above the fridge wall, then straight down the entry wall','Before the north wall closes',ft(f.legs.attic_box_to_entry_dimmers)],
      ['D1 leg','Entry box, Dimmer 1','Up through the top plate, coiled in the attic','Then to R2; R2 to R3 and to R1; R1 to R4; R4 to R5','Leg now; the runs after the cabinets','measure'],
      ['D2 leg','Entry box, Dimmer 2','Up through the top plate, coiled in the attic','Then to P1','Leg now; the run after the cabinets','measure']
    ])+'<p class="legend">All runs: white 14/2 on the 15 A AFCI breaker 8. Leave a loop at each light spot. The light runs are measured once the owner sets the layout.</p>';
  }
  const joinTable=()=>table(['Box','Which wires join'],[
    ['Kitchen Light Box (4-11/16″ metal)','Six 14/2 spliced live now on bridged Wago 221-415 blocks: cable 1 (panel feed), cable 2 (entry box) and the four room-light feeds (dining, living, bedroom, hallway).'],
    ['Entry 2-gang dimmer box','Cable 2 feeds both plain dimmers; Dimmer 1 feeds its leg to the recessed lights, Dimmer 2 its leg to the sink pendant (three cables in this box).'],
    ['R2','Three 14/2: from the entry box, on to R3 and to R1. If its junction box is not marked for three cables, splice in a bonded 4″ square metal box, at least 1 1/2″ deep, with a blank cover, above the insulation on the joist beside it.']
  ]);
  const ORDER=[
    '<strong>Now, before the north wall closes:</strong> the entry box, center 48″ up, and its three cables: the feed (cable 2) and one leg up for each dimmer, pulled up through the top plate and coiled in the attic. Cable 1 from the panel to the Kitchen Light Box.',
    '<strong>Wait:</strong> the owner sets the light layout once the cabinets are in and final. No ceiling hole before then.',
    '<strong>After the ceiling drywall and the cabinets:</strong> mark each spot on the ceiling from below and drill the holes first.',
    'Then set each box from the attic, right where its hole is.',
    'Then run the cables in the attic.'
  ];
  const ATTIC_RULES=[
    'Find the joists from the attic first: which way they run and where they fall. Never cut or notch a joist for a light or a cable.',
    'Mark a straight line from the entry wall to each light, straight or diagonal, whichever is shorter.',
    'Drill each joist in the middle of its height: the hole 2″ or more from the top and from the bottom, no wider than a third of the joist depth (3/4″ is enough for one 14/2), and out of the bearing ends.',
    'Fasten each cable within 12″ of every box and every 4 1/2′ where it runs along a joist.',
    'Cables and boxes stay 1 1/2″ or more below the roof deck. No screw goes into the roof deck.',
    'A drilled run needs no guard strips. Where a cable lies on top of the joists within 6′ of the attic hatch, a 1×2 wood strip on each side, as tall as the cable, screwed into the joists only.',
    'Seal every ceiling and top-plate hole airtight; fire caulk at the top plates.'
  ];
  const WHY_ENTRY=[
    'At the entry: 6″ west of the NE corner, 48″ up, the first thing the right hand finds walking in from the hallway.',
    'There is no good second spot, so there is no 3-way and no second switch box.',
    'Nothing at the rear door: the door opens onto the wall beside it, so a switch there would sit behind the open door.',
    'Two plain dimmers: Dimmer 1 for the recessed lights, Dimmer 2 for the sink pendant. No hub, no remote, no pairing, no sensor.'
  ];
  const pendantLimits=d=>{const f=facts(d),p=f.p1;return [
    'P1 sits on the sink center (the sink base follows the cabinet order; confirm when the cabinets are set), '+inch(p.east_west_x_in)+' west of the SE corner and '+inch(p.south_north_y_in)+' out from the finished south wall (draft; range '+inch(p.x_range_in[0])+' to '+inch(p.x_range_in[1])+' W, '+inch(p.y_range_in[0])+' to '+inch(p.y_range_in[1])+' N).',
    'The fixture and how low it hangs are not chosen yet: they are set with the fixture.',
    'Its metal ceiling box is rated for the pendant, set from the attic over its hole on 2× blocking added between the joists, and carries the weight from the framing, never from the ceiling finish.',
    'R4 is taped from P1 once P1 is set: R4 center at least 22″ from P1 center.'
  ];};

  /* ---------- Builder Plan ---------- */
  function builderLights(d,l){
    const s1=page(d,l,'go5-run','Part '+GO+': Kitchen Lights — DRAFT · Circuit Run & Order','Circuit 8, its own pass after the outlet and appliance circuits. 15 A, white 14/2, AFCI breaker; the lights need no GFCI. '+DRAFT_LINE,
      draftBanner()+
      fig(runPicture(),'Run picture of circuit 8, a diagram, not to scale. Solid: now, before the walls close. Dashed: later, after the ceiling drywall and the cabinets, once the owner has set the layout.')+
      '<h2>Order of work</h2><ol class="steps">'+ORDER.map(t=>'<li>'+t+'</li>').join('')+'</ol>'+
      '<h2>Cables in this part</h2>'+cableTable(d));
    const s2=page(d,l,'go5-boxes','Part '+GO+': Kitchen Lights — DRAFT · Ceiling Spots','Seen from above. The light spots are a draft: they are not fixed until the owner sets the layout, once the cabinets are in.',
      fig(atticPlan(d),'Kitchen from above, north up, equal horizontal and vertical scale. Squares: the Kitchen Light Box and the entry box. Dashed circles: the draft light spots; light green: the range each may move in. Dashed green: the draft runs (the line through the joists is set on site). Joists are not drawn: find them from the attic.')+
      '<h2>Draft light spots</h2>'+lightTable(d)+
      '<h2>Boxes that go in now</h2>'+placement(d));
    const s3=page(d,l,'go5-pendant','Part '+GO+': Kitchen Lights — DRAFT · Sink Pendant & Switch','Why the switch is at the entry, where the sink pendant goes, and what the owner has not chosen yet.',
      fig(pendantElevation(d),'South wall from inside the kitchen, SE corner on the left, equal horizontal and vertical scale. Light green: the draft range for P1 along the wall. The pendant outline is a placeholder: fixture and hang height open.','fig-mid')+'<div class="two even"><div><h2>The switch, and why</h2>'+ul(WHY_ENTRY)+
      '</div><div><h2>The sink pendant</h2>'+ul(pendantLimits(d))+'</div></div>'+
      '<h2>Which wires join where</h2>'+joinTable()+
      '<h2>Owner choices, open</h2>'+table(['Owner choice, open','The options','Built now either way'],OWNER.map(o=>[o.what,o.options,o.same]))+
      '<p class="legend">Downlights: 4″ canless LED, IC and airtight rated, Title 24 JA8, dimmable; each has its own junction box; R5 flush trim only. Dimmers: plain single-location LED wall dimmers, rated for the lamps they run when two sit side by side in one box.</p>');
    const s4=page(d,l,'go5-attic','Part '+GO+': Kitchen Lights — Joist Holes & Check','How the attic runs are drilled and sealed, what is settled on site, what to bring, and the checks.',
      fig(joistHole(),'Where the hole goes in each joist. A diagram, not to scale.')+
      '<div class="two even"><div><h2>In the attic</h2>'+ul(ATTIC_RULES)+'</div><div><h2>Top plates and fire caulk</h2>'+ul([
        'Cable 1 has its own hole in the top plate above the panel. Cable 2 and the two dimmer legs pass the top plate of the entry wall: one hole for the three, or one each, centered in the plate.',
        'Every top plate hole is sealed with fire caulk once its cables are pulled. In the entry wall the three cables run only straight up and down, in the stud bay of the box.'
      ])+'<h2>Check before part '+NEXT+'</h2>'+ul([
        'Entry box inside its range, center 48″ up; three cables in it, each labeled at both ends: 2 entry feed, D1 leg, D2 leg.',
        'The two dimmer legs coiled and labeled in the attic; no ceiling hole drilled.',
        'The Kitchen Light Box at the north end of the box row above the panel, cover reachable; fire caulk in every top plate hole.'
      ])+'</div></div>'+
      '<h2>Field decisions in this part</h2>'+fieldRest()+
      '<p><strong>Equipment & Supplies for part '+GO+'.</strong> <strong>Now:</strong> compact impact driver (or right-angle drill), 3/4″ stubby auger bit (1/4″ hex), tape, headlamp; white 14/2, about '+(facts(d).r.cut_length_ft||'—')+' ft for cables 1 and 2, plus the two dimmer legs (measure on site); the Kitchen Light Box (4-11/16″ × 2-1/8″ metal) with blank cover and ground screw; one deep 2-gang plastic new-work box; snap-in connectors, insulated staples, fire caulk, labels; a 15 A AFCI breaker. <strong>Later, once the layout is set:</strong> the downlights with their junction boxes, one metal pendant box, 2× blocking, a 4″ square metal box for R2 if needed, lever connectors, airtight sealant, 1×2 strips near the hatch.</p>'+
      '<p class="legend"><strong>Check after the lights go in:</strong> the owner has set the layout; each hole inside its range; each box set from the attic over its hole, P1’s box on blocking, fastened to wood; joist holes in the middle, no notches; every ceiling hole sealed airtight.</p>');
    return s1+s2+s3+s4;
  }

  const API={GO,FIELD,OWNER,TREE,builderLights,runPicture,atticPlan,pendantElevation,joistHole};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGoLights=API;
})(typeof window==='undefined'?globalThis:window);
