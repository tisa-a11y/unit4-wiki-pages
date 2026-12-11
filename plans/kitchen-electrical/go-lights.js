/* Kitchen electrical, R14: Part 5 · Kitchen lights (circuit 8), its own pass after the west range wall (part 4) and
   before "before the walls close" (part 6). Its own file; render-editions.cjs places builderLights and guidedLights
   after the west range wall, and goes.js lists this part's FIELD and OWNER rows in part 0 and part 8.
   Source of every fact: electrical/SPEC (circuit 8 and the accepted walkthrough details), kitchen/SPEC section 5,
   CURRENT-DECISIONS, and the plan data. English first. Drawings are inline SVG from the plan data; the plan and the
   elevation are at equal x and y scale, the run picture is a diagram. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js');
  const {esc,num,svg}=D;
  const GO=5,NEXT=6;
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
    const sw=dev(d,'SW-ENTRY'),lm=dev(d,'L1-MAIN'),pd=dev(d,'T1-T2-T3'),r=d.planned_wire_routes.find(v=>v.sp===8);
    const legs=r.leg_cut_lengths_ft||{};
    const g=d.room_geometry_in,s=g.walls.south.wall_features_from_se_west_in;
    return {sw,lm,pd,r,legs,ceil:g.ceiling_height_aff,counter:g.counter_height_aff,
      win:s.find(v=>v.id==='south-window'),door:s.find(v=>v.id==='rear-door'),
      pc:d.subpanel_dining.kitchen_backside_station_from_se_model_in,
      sink:pd.stations_from_se_in[0],out:pd.offset_from_south_wall_in,shade:pd.shade_bottom_aff_in};
  }

  /* ---------- Field decisions and open owner choices of this part (same shape as FIELD and OWNER in goes.js) ---------- */
  const FIELD=[
    {box:true,go:GO,what:'Attic light box',range:'Metal junction box (box size to be determined) at the north end of the row of boxes on the backer board above the Subpanel (part 1); above the insulation, top at least 1 1/2″ below the roof deck',governs:'Main metal lighting junction box where the lights for both the kitchen and the entire apartment branch from. Code: junction box stays reachable and sized for total conductor fill',code:'CEC 314.29',start:'North end of the box row above the panel (size to be determined)',who:'Electrician, within the range'},
    {box:true,go:GO,what:'Entry dimmer box',range:'4″ to 10″ west of the NE corner on the entry wall, on the nearest stud, the plate clear of the corner trim; center 48″ up',governs:'Owner: at the entry, the first thing the right hand finds walking in. Trade practice: 48″ up',start:'6″ from the corner, 48″ up',who:'Electrician, within the range'},
    {box:true,go:GO,what:'Main ceiling light box',range:'Within 6″ of the start in any direction, on a joist side or on blocking between two joists; never cut a joist',governs:'The room: the middle of the open floor between the counter fronts. Framing: the box is fastened to wood',start:'58″ west of the fridge wall, 75″ north of the south wall',brief:'58″ west, 75″ north',who:'Electrician, within the range'},
    {box:true,go:GO,what:'Pendant box',range:'Three existing south-counter ceiling holes (about 13″ to 14 1/2″ out from the south wall; verify centers on site): two east holes for flush-mount lights, and the over-the-sink hole fixed on 87″ (12″ to 14″ out) for the pendant light. Fasten boxes to a joist or blocking',governs:'Owner: 3 ceiling holes on the south run — 2 east holes used for flush mounts (clearing the corner upper and shelves) while the over-the-sink hole at 87″ remains a pendant',start:'Sink pendant 87″ west, 13″ out; 2 east holes flush-mount',brief:'87″ pendant + 2 flush holes',who:'Electrician; 87″ sink pendant is fixed'},
    {go:GO,what:'Attic path of each run',range:'Straight or diagonal, whichever is shorter, through holes drilled in the middle of each joist: 2″ or more from the top and bottom, no wider than a third of the joist depth, out of the bearing ends',governs:'Framing limits. Owner: a diagonal is fine when it is still drilled',start:'A diagonal to each light, marked with a straight line first',brief:'A diagonal to each light',short:'Straight or diagonal, whichever is shorter, through holes drilled in the middle of each joist',who:'Electrician'},
    {go:GO,what:'Holes through the top plate of the entry wall',range:'Centered in the plate. The three cables in one hole, or one hole each. Fire caulk in every hole',governs:'Code: three cables in one sealed hole are derated together: six wires at 80%, never above the 60 °C value, so 14/2 still carries the 15 A it needs',code:'CEC 334.80',start:'One hole for the three',brief:'One hole for the three',short:'One hole for the three, or one each, centered in the plate; fire caulk in every hole',who:'Electrician, within the limits'}
  ];
  const OWNER=[
    {go:GO,what:'Pendant fixture',options:'Over-the-sink hole (87″) remains a pendant light (fixture model open; shade bottom 68″ up). Two east ceiling holes get flush-mount fixtures (models open). Dimmer grouping open: (a) 2 flush mounts on Dimmer 2 with the sink pendant, or (b) 2 flush mounts on Dimmer 1 with the main ceiling light.',same:'All four ceiling boxes (main, 2 flush mounts, 1 sink pendant) and the 2-gang entry dimmer box go in either way.'},
    {go:GO,what:'Dimmer model',options:'Two plain wall dimmers; model not chosen yet. No hub, no remote, no pairing, no sensor.',same:'The 2-gang box and all three cables go in either way.'}
  ];
  const gov=f=>(f.code?f.governs.replace('Code:','Code ('+f.code+'):'):f.governs)+(f.codeNote||'');
  const fieldRest=()=>table(['Decision','Range and limits','What sets the limit','Start at','Who settles it'],FIELD.filter(f=>!f.box).map(f=>[f.what,f.range,gov(f),f.start,f.who]));

  /* ---------- Drawings ---------- */
  /* Run picture, a diagram: the attic above the ceiling line, the kitchen below. Solid: in a wall. Dashed: open attic. */
  function runPicture(){
    let b='';const cy=118;
    b+='<rect x="8" y="8" width="704" height="'+(cy-8)+'" fill="#f4f1e6" stroke="none"/>';
    b+=L(8,cy,712,cy,'floor');
    b+=T(704,26,'Attic','datum','end')+T(704,cy+20,'Kitchen','datum','end');
    /* panel and cable 1 */
    b+=R(36,222,128,64,'cab')+M(100,246,['Subpanel','breaker 8'],'label',undefined,16);
    b+=P([[100,222],[100,88]],WALL)+num_(100,170,1);
    b+='<rect x="34" y="34" width="144" height="54" fill="#fdf5e2" stroke="#1d4945" stroke-width="1.8" stroke-dasharray="5 3"/>'+M(106,52,['Metal light box (size TBD)'],'tag')+T(106,68,'kitchen & apartment branch','tiny');
    /* cable 2: across and down */
    b+=P([[178,64],[286,64]],ATTIC)+P([[286,64],[286,206]],WALL)+num_(232,64,2);
    b+=R(240,206,150,56,'shell')+M(315,226,['Entry box','2 dimmers'],'label',undefined,16);
    b+=T(315,280,'Kitchen dimmer split','tag');
    /* cables 3 and 4 + attic jumpers to 2 flush-mount holes */
    b+=P([[330,206],[330,90]],WALL)+P([[330,90],[454,90],[454,cy]],ATTIC)+num_(398,90,3);
    b+=P([[362,206],[362,50]],WALL)+P([[362,50],[662,50],[662,cy]],ATTIC)+P([[540,50],[540,cy]],ATTIC)+P([[596,50],[596,cy]],ATTIC)+num_(488,50,4);
    b+=R(440,cy-6,28,12,'symbol')+'<path d="M432 '+(cy+8)+' L476 '+(cy+8)+' L468 '+(cy+24)+' L440 '+(cy+24)+' Z" fill="#fff" stroke="#15766a" stroke-width="2"/>';
    b+=T(454,cy+42,'Main light','tag');
    for(const fx of [540,596])b+=R(fx-12,cy-5,24,10,'symbol')+'<rect x="'+(fx-14)+'" y="'+(cy+6)+'" width="28" height="10" rx="2" fill="#fff" stroke="#15766a" stroke-width="1.8"/>';
    b+=T(568,cy+34,'2 flush mounts','tag')+T(568,cy+48,'(existing holes)','tiny');
    b+=R(648,cy-6,28,12,'symbol')+L(662,cy+6,662,cy+78,'arrow')+'<path d="M648 '+(cy+102)+' L676 '+(cy+102)+' L667 '+(cy+78)+' L657 '+(cy+78)+' Z" fill="#fff" stroke="#15766a" stroke-width="2"/>';
    b+=T(662,cy+122,'Sink pendant (87″)','tag');
    /* key */
    b+=P([[36,318],[80,318]],WALL)+T(88,322,'In a wall: pulled before the walls close','small','start');
    b+=P([[36,338],[80,338]],ATTIC)+T(88,342,'In the open attic','small','start');
    b+=M(372,322,['1 power up · 2 across and down to the entry box','3 back up to the main light · 4 back up to the pendant'],'small','start',20);
    return svg(720,352,'Run picture of circuit 8: breaker 8 up to the attic light box, across and down to the entry box with two dimmers, and two cables back up, one to each light',b);
  }

  /* Kitchen from above, north up, equal x and y scale: the four boxes, where each may move, and the attic runs. */
  function atticPlan(d){
    const f=facts(d),g=d.room_geometry_in.walls,W=g.south.length_in,H=g.east.length_in,N=g.north.length_in,A=g.west.range_run_length_in;
    const k=2.5,ox=176,oy=70,X=x=>ox+(W-x)*k,Y=n=>oy+(H-n)*k; /* x: inches west of the fridge wall; n: inches north of the south wall */
    const pts=[[N,H],[0,H],[0,0],[W,0],[W,H-A],[N,H-A]];
    let b='<polygon class="shell" points="'+pts.map(([x,n])=>X(x)+','+Y(n)).join(' ')+'"/>';
    /* openings and landmarks */
    const eh=g.east.zones_from_se_north_in.find(z=>z.id==='east-hall-open');
    b+=R(X(0)-3,Y(eh.end_in),6,(eh.end_in-eh.start_in)*k,'opening')+M(X(0)+12,Y((eh.start_in+eh.end_in)/2)-3,['Hallway','opening'],'small','start');
    b+=R(X(f.win.end_in),Y(0)-3,(f.win.end_in-f.win.start_in)*k,6,'opening');
    b+=R(X(f.door.end_in),Y(0)-3,(f.door.end_in-f.door.start_in)*k,6,'opening');
    /* rear door swing: it opens onto the short wall beside it */
    const hx=X(f.door.end_in),hy=Y(0),rr=(f.door.end_in-f.door.start_in)*k;
    b+='<path d="M'+(hx+rr)+' '+hy+' A'+rr+' '+rr+' 0 0 0 '+hx+' '+(hy-rr)+'" class="dash" fill="none"/>'+L(hx,hy,hx,hy-rr,'dash');
    b+=M(X(W)-10,Y(34),['Rear door opens','onto this wall:','no switch here'],'small','end');
    b+=L(X(W)-8,Y(26),X(W)-1,Y(20),'leader');
    /* the panel behind the fridge wall, the attic box above it and where it may move */
    b+='<rect x="'+(X(0)+1)+'" y="'+Y(27.5)+'" width="9" height="'+(14.5*k)+'" fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"/>';
    b+=M(X(0)+16,Y(f.pc)-6,['Subpanel,','behind','this wall'],'small','start');
    const zone=(x,y,w,h)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="#d9efe6" stroke="#15766a" stroke-width="1" stroke-dasharray="3 3"/>';
    /* the light box at the north end of the row of boxes above the panel (part 1): about 11″ north of the panel center */
    const ax=X(5),ay=Y(f.pc+11);
    /* entry box and its zone */
    const ex=X(f.sw.station_in),ey=Y(H);
    b+=zone(X(10),ey-5,6*k,10);
    /* lights and their zones */
    const mx=X(f.lm.east_west_x_in),my=Y(f.lm.south_north_y_in),px=X(f.sink),py=Y(f.out);
    b+=zone(mx-6*k,my-6*k,12*k,12*k);
    b+=zone(px-5,Y(14),10,2*k);
    /* runs: cable 2 along the fridge wall; 3 and 4 on the diagonal, with the square path shown light */
    b+=P([[ax,ay-7],[ax,ey+8],[ex+2,ey+8]],ATTIC);
    const f1x=X(17.75),f2x=X(53.75);
    b+=P([[ex-3,ey+8],[mx+5,my-6]],ATTIC)+P([[ex-8,ey+9],[px+3,py-8]],ATTIC)+P([[px,py],[f2x,py],[f1x,py]],ATTIC);
    b+=num_(ax-16,Y(70),2)+num_((ex+mx)/2+12,(ey+my)/2-8,3)+num_((ex+px)/2-18,(ey+py)/2+34,4);
    b+='<rect x="'+(ax-7)+'" y="'+(ay-7)+'" width="14" height="14" fill="#fdf5e2" stroke="#1d4945" stroke-width="1.8" stroke-dasharray="4 2"/>'+R(ex-6,ey-6,12,12,'symbol');
    for(const [cx,cy0] of [[mx,my],[px,py],[f1x,py],[f2x,py]])b+='<circle cx="'+cx+'" cy="'+cy0+'" r="8" fill="#fff" stroke="#15766a" stroke-width="2.2"/>';
    b+=T((f1x+f2x)/2,py-14,'2 flush-mount holes','tag');
    /* labels */
    b+=M(ex-14,ey-34,['Entry box, 2 dimmers',inch(f.sw.station_in)+' from the NE corner, '+inch(f.sw.aff_in)+' up'],'tag','end');
    b+=L(ex-10,ey-22,ex-3,ey-8,'leader');
    b+=M(X(0)+14,ay-34,['Metal light box','(size TBD): kitchen','& apartment branch'],'small','start');
    b+=L(X(0)+12,ay-14,ax+7,ay-2,'leader');
    b+=M(mx-20,my+30,['Main ceiling light',inch(f.lm.east_west_x_in)+' from the','fridge wall, '+inch(f.lm.south_north_y_in),'from the south wall'],'tag','end');
    b+=L(mx-18,my+22,mx-7,my+7,'leader');
    /* pendant dimensions */
    const dy=Y(0)+26;
    b+=L(px,dy,X(0),dy,'dim')+L(px,dy-6,px,dy+6,'dim')+L(X(0),dy-6,X(0),dy+6,'dim');
    b+=T((px+X(0))/2,dy+16,'3 south holes: 2 east flush mounts + sink pendant at '+inch(f.sink),'tag');
    b+=L(px-30,py,px-30,Y(0),'dim')+L(px-36,py,px-24,py,'dim')+L(px-36,Y(0),px-24,Y(0),'dim');
    b+=T(px-36,(py+Y(0))/2+4,inch(f.out)+' out','tag','end');
    b+=T((X(f.win.start_in)+X(f.win.end_in))/2+44,Y(0)+16,'Window','small')+T((X(f.door.start_in)+X(f.door.end_in))/2,Y(0)+16,'Rear door','small');
    b+=T(X(0)+8,Y(0)+16,'SE corner','datum','start');
    b+=T(X(N)+4,Y(H)-54,'Entry wall (north)','datum','start')+D.vtxt(X(0)+114,Y(96),'Fridge wall (east)','datum')+D.vtxt(X(N)-14,Y(H-A/2),'West range wall','datum');
    b+=T(40,oy+4,'N','label')+L(40,oy+12,40,oy+46,'arrow')+'<path d="M35 '+(oy+20)+' L40 '+(oy+11)+' L45 '+(oy+20)+'" class="arrow"/>';
    /* scale bar */
    const sx=30,sy=Y(0)+26;b+=L(sx,sy,sx+24*k,sy,'dim')+L(sx,sy-5,sx,sy+5,'dim')+L(sx+24*k,sy-5,sx+24*k,sy+5,'dim')+T(sx+12*k,sy+16,'24″','small');
    return svg(720,Y(0)+52,'Kitchen from above, north up: the attic light box above the panel, the entry box, the main light and the pendant, with the attic runs between them',b);
  }

  /* South wall, face on from inside the kitchen (SE corner on the left), equal scale: the pendant and what it must clear. */
  function pendantElevation(d){
    const f=facts(d),W=d.room_geometry_in.walls.south.length_in,C=f.ceil;
    const k=2.2,ox=150,oy=20,X=x=>ox+x*k,Y=h=>oy+(C-h)*k;
    const UB=55.375,UT=95.375,CU=24,SH=f.win.start_in; /* corner upper 24 wide; shelves drawn at the largest case, to the window casing */
    let b='<defs><pattern id="nohang" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#d9a58c" stroke-width="1.6"/></pattern></defs>';
    b+=R(X(0),Y(C),W*k,C*k,'shell');
    b+='<rect x="'+X(0)+'" y="'+Y(C)+'" width="'+(SH*k)+'" height="'+((C-UB)*k)+'" fill="url(#nohang)" stroke="#9f482b" stroke-width="1" stroke-dasharray="4 3"/>';
    b+=R(X(0),Y(UT),CU*k,(UT-UB)*k,'cab');
    b+='<rect x="'+X(CU)+'" y="'+Y(UT)+'" width="'+((SH-CU)*k)+'" height="'+((UT-UB)*k)+'" fill="#f4ead8" stroke="#8a6a3a" stroke-width="1.4" stroke-dasharray="6 3"/>';
    for(const h of [UB+(UT-UB)/3,UB+2*(UT-UB)/3])b+='<line x1="'+X(CU)+'" y1="'+Y(h)+'" x2="'+X(SH)+'" y2="'+Y(h)+'" stroke="#8a6a3a" stroke-width="1.2"/>';
    b+=R(X(f.win.start_in),Y(f.win.head_aff_in),(f.win.end_in-f.win.start_in)*k,(f.win.head_aff_in-f.win.sill_aff_in)*k,'opening');
    b+=R(X(f.door.start_in),Y(f.door.height_aff_in),(f.door.end_in-f.door.start_in)*k,f.door.height_aff_in*k,'opening');
    b+=R(X(0),Y(f.counter),108*k,f.counter*k,'cab')+'<rect x="'+X(72)+'" y="'+Y(f.counter)+'" width="'+(30*k)+'" height="'+(f.counter*k)+'" fill="none" stroke="#74928b"/>';
    /* 2 east flush mounts + 1 sink pendant */
    for(const fx of [17.75,53.75])b+='<rect x="'+(X(fx)-11)+'" y="'+Y(C)+'" width="22" height="7" rx="2" fill="#fff" stroke="#15766a" stroke-width="2"/>';
    const px=X(f.sink),sb=Y(f.shade),st=Y(f.shade+8);
    b+=R(px-7,Y(C),14,5,'symbol')+L(px,Y(C)+5,px,st,'arrow');
    b+='<path d="M'+(px-4.5*k)+' '+sb+' L'+(px+4.5*k)+' '+sb+' L'+(px+4)+' '+st+' L'+(px-4)+' '+st+' Z" fill="#fff" stroke="#15766a" stroke-width="2"/>';
    /* labels */
    b+=M(X(SH/2),Y(C)+22,['2 east holes: flush mounts only (no hanging pendant)'],'small');
    b+=M(X(CU/2),Y(91),['Corner','upper,','built'],'small');
    b+=M(X((CU+SH)/2),Y(89)+4,['Open shelves'],'small')+M(X((CU+SH)/2),Y(76)+4,['(planned)'],'small')+M(X((CU+SH)/2),Y(62)+4,['width not set'],'small');
    b+=T(X(111),Y(110),'Window','small','start')+L(X(110),Y(108),X(105),Y(101),'leader')+M(X((f.door.start_in+f.door.end_in)/2),Y(48),['Rear','door'],'small');
    b+=T(X(36),Y(14),'Base cabinets','small')+M(X(87),Y(22),['Sink','base'],'small');
    /* heights on the left */
    for(const [h,s] of [[C,inch(C)+' ceiling'],[f.shade,inch(f.shade)+' shade bottom,'],[f.counter,inch(f.counter)+' counter'],[0,'Finished floor']])b+=L(X(0)-8,Y(h),X(0),Y(h),'dim')+T(X(0)-12,Y(h)+4,s,'small','end');
    b+=T(X(0)-12,Y(f.shade)+18,inch(f.shade-f.counter)+' above the counter','small','end')+L(X(0),Y(f.shade),px-4.5*k,Y(f.shade),'leader');
    /* along the wall */
    const ay=Y(0)+20;b+=L(X(0),ay,px,ay,'dim')+L(X(0),ay-6,X(0),ay+6,'dim')+L(px,ay-6,px,ay+6,'dim')+T(X(0),ay+16,inch(f.sink)+' from the SE corner to the sink center','tag','start');
    b+=T(X(0)-12,ay+4,'SE corner','small','end');
    const sx=X(W)-24*k,sy=ay+10;b+=L(sx,sy,sx+24*k,sy,'dim')+L(sx,sy-5,sx,sy+5,'dim')+L(sx+24*k,sy-5,sx+24*k,sy+5,'dim')+T(sx+12*k,sy+16,'24″','small');
    return svg(490,ay+34,'South wall seen from inside the kitchen: one pendant on the sink center at 87 inches, shade bottom 68 inches up, clear of the corner upper and the open shelves',b);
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
    return table(['Box','Start at','Where it may move','Height','Faces','Why here'],[
      ['Attic metal lighting junction box<br><span class="legend">metal box — size to be determined, blank cover, bonded to green ground screw</span>','North end of the box row above the Subpanel','On the backer board with the conduit boxes (part 1)','Above insulation; top 1 1/2″ or more below the roof deck','Cover reachable from the attic','Main metal junction box where the lights for both the kitchen and the entire apartment branch from on Circuit 8'],
      ['Entry dimmer box<br><span class="legend">deep 2-gang plastic, 24 cu in or more</span>',inch(f.sw.station_in)+' west of the NE corner, on the entry wall','4″ to 10″ from the corner, on the nearest stud, the plate clear of the corner trim','Center '+inch(f.sw.aff_in)+' above the floor<br>'+sub(f.sw.aff_in),'Upright','The first thing the right hand finds walking in from the hallway'],
      ['Main ceiling light box<br><span class="legend">fixture-rated ceiling box</span>',inch(f.lm.east_west_x_in)+' west of the fridge wall, '+inch(f.lm.south_north_y_in)+' north of the south wall','6″ in any direction, on a joist side or on blocking','Ceiling','Down','Middle of the open floor between the counter fronts'],
      ['3 south-counter ceiling holes<br><span class="legend">3 fixture-rated boxes: 2 flush mounts + 1 sink pendant</span>','Existing 3 south holes (~17 3/4″, ~53 3/4″, and '+inch(f.sink)+' sink center), ~'+inch(f.out)+' out','Verify existing hole centers on site; '+inch(f.sink)+' sink pendant stays centered on sink, 12″ to 14″ out; fasten to joist or blocking','Ceiling','Down','Two east holes take flush-mount lights (clearing corner upper & shelves); over-the-sink hole at '+inch(f.sink)+' remains a pendant']
    ]);
  }
  function cableTable(d){
    const f=facts(d),ft=n=>n?n+' ft':'measure';
    return table(['Cable','From','To','Where it lies','Plan length'],[
      ['1','Breaker 8, top of the Subpanel','Attic metal lighting junction box (size TBD)','Straight up inside the panel stud bay, through fire-caulked top plate',ft(f.legs.panel_to_attic_box)],
      ['2','Attic metal lighting junction box','Entry 2-gang dimmer box','Across the attic above the fridge wall, then straight down the entry wall',ft(f.legs.attic_box_to_entry_dimmers)],
      ['3','Entry 2-gang dimmer box (Dimmer 1)','Main ceiling light','Straight up the entry wall, then across the attic',ft(f.legs.dimmers_to_main_light)],
      ['4 + 2 attic jumpers','Entry 2-gang dimmer box (Dimmer 2)','Sink pendant + 2 south flush-mount holes','Up entry wall, across attic, daisy-chained between the 3 south ceiling boxes (or chain flush mounts from Dimmer 1 per owner choice)',ft(f.legs.dimmers_to_pendant)+' + ~10 ft jumpers']
    ])+'<p class="legend">All runs: white 14/2 on 15 A AFCI Breaker 8. Keeping the two flush-mount jumpers in the attic leaves only three 14/2 cables inside the 24 cu in 2-gang entry box. Measure before cutting.</p>';
  }
  const joinTable=()=>table(['Box','Which wires join'],[
    ['Attic metal lighting junction box (size TBD)','Cable 1 feeds Cable 2 (kitchen) plus open lever-connector ports where the lights for the rest of the apartment branch off after Stage 1.'],
    ['Entry 2-gang dimmer box','Cable 2 feeds both plain dimmers; Dimmer 1 feeds Cable 3, Dimmer 2 feeds Cable 4 (only 3 cables in this box).'],
    ['Main light & 3 south ceiling holes','2 east holes take flush mounts and the 87″ sink hole remains a pendant, linked in the attic per owner dimmer grouping.']
  ]);
  const ATTIC_RULES=[
    'Find the joists from the attic first: which way they run and where they fall. Never cut or notch a joist for a light or a cable.',
    'Mark a straight line from the entry wall to each light, straight or diagonal, whichever is shorter.',
    'Drill each joist in the middle of its height: the hole 2″ or more from the top and from the bottom, no wider than a third of the joist depth (3/4″ is enough for one 14/2), and out of the bearing ends.',
    'Fasten each cable within 12″ of every box and every 4 1/2′ where it runs along a joist.',
    'Cables and boxes stay 1 1/2″ or more below the roof deck. No screw goes into the roof deck.',
    'A drilled run needs no guard strips. Where a cable lies on top of the joists within 6′ of the attic hatch, a 1×2 wood strip on each side, as tall as the cable.'
  ];
  const WHY_ENTRY=[
    'At the entry: 6″ west of the NE corner, 48″ up, the first thing the right hand finds walking in from the hallway.',
    'There is no good second spot, so there is no 3-way and no second switch box.',
    'Nothing at the rear door: the door opens onto the wall beside it, so a switch there would sit behind the open door.',
    'Two plain dimmers, one for the main light and one for the pendant. No hub, no remote, no pairing, no sensor.'
  ];
  const pendantLimits=d=>{const f=facts(d);return [
    'Three existing ceiling holes along the south counter run (~'+inch(f.out)+' out): the over-the-sink hole ('+inch(f.sink)+' west of the SE corner) remains a pendant light, while the two east holes are used for flush-mount lights.',
    'Shade bottom '+inch(f.shade)+' above the finished floor: '+inch(f.shade-f.counter)+' above the counter, '+inch(f.ceil-f.shade)+' down from the '+inch(f.ceil)+' ceiling. The fixture must reach that drop.',
    'No hanging fixture between the SE corner and the window: using flush-mount lights in the two east holes keeps full clearance above the built corner upper and planned open shelves.',
    'The shade stays clear of the shelf ends and the window trim, and behind the counter edge.',
    'The ceiling box carries the fixture’s weight from the framing, never from the ceiling finish.'
  ];};

  /* ---------- Builder Plan ---------- */
  function builderLights(d,l){
    const s1=page(d,l,'go5-run','Part '+GO+': Kitchen Lights — Circuit Run','Circuit 8, done as its own pass after the outlet and appliance circuits. 15 A, white 14/2, AFCI breaker; the lights need no GFCI. This is where the attic light box comes in.',
      fig(runPicture(),'Run picture of circuit 8, a diagram, not to scale. One cable up, one across and down, the split at the entry box, two back up.')+
      quote('one line goes up to the attic junction box … then it runs horizontally to the attic before going down to the 2 gang box switch location, here they’re split into two. hence one line runs down to the 2 gang box, 2 go back up to the attic and reach its respective light')+
      '<h2>Cables in this part</h2>'+cableTable(d)+
      '<h2>Which wires join where</h2>'+joinTable()+
      '<p class="legend">The metal attic lighting junction box (box size to be determined) is the main hub where the lights for both the kitchen and the entire apartment (all other rooms except the bathroom and laundry closet) branch from on Circuit 8.</p>');
    const s2=page(d,l,'go5-boxes','Part '+GO+': Kitchen Lights — Ceiling & Attic Boxes','Seen from above. Each box has a start point and a range; the exact spot between the joists is set on site.',
      fig(atticPlan(d),'Kitchen from above, north up, equal horizontal and vertical scale. Squares: the attic light box and the entry box. Circles: the four ceiling lights (main, 2 flush mounts, sink pendant). Light green: where each box may move. Dashed green: attic runs, drawn on the diagonal; a run square to the walls is the other way. Joists are not drawn: find them from the attic.')+
      '<h2>Box placement</h2>'+placement(d));
    const s3=page(d,l,'go5-pendant','Part '+GO+': Kitchen Lights — Flush Mounts & Sink Pendant','Why the switch is at the entry, what the pendant must clear, and what the owner has not chosen yet.',
      fig(pendantElevation(d),'South wall from inside the kitchen, SE corner on the left, equal horizontal and vertical scale. Hatched: nothing hangs here.','fig-mid')+'<div class="two even"><div><h2>The switch, and why</h2>'+ul(WHY_ENTRY)+
      quote('3 way switches are not … easy when there’s no good place to put the switch')+'</div><div><h2>The pendant</h2>'+ul(pendantLimits(d))+quote('consider where it lands so that it doesn’t block the uppers or planned shelving')+'</div></div>'+
      '<h2>Owner choices, open</h2>'+table(['Owner choice, open','The options','Built now either way'],OWNER.map(o=>[o.what,o.options,o.same]))+
      '<p class="legend">Limits for the fixture: the pendant list above. Limits for the dimmers: plain single-location LED wall dimmers, rated for the lamps they run when two sit side by side in one box.</p>');
    const s4=page(d,l,'go5-attic','Part '+GO+': Kitchen Lights — Joist Holes & Check','How the attic runs are drilled and sealed, what is settled on site, and what to bring.',
      fig(joistHole(),'Where the hole goes in each joist. A diagram, not to scale.')+
      '<div class="two even"><div><h2>In the attic</h2>'+ul(ATTIC_RULES)+'</div><div><h2>Top plates and fire caulk</h2>'+ul([
        'Cable 1 has its own hole in the top plate above the panel.',
        'Cables 2, 3 and 4 pass the top plate of the entry wall: one hole for the three, or one each, centered in the plate.',
        'Every top plate hole is sealed with fire caulk once its cables are pulled.',
        'In the entry wall the three cables run only straight up and down, in the stud bay of the box.'
      ])+'</div></div>'+
      '<h2>Field decisions in this part</h2>'+fieldRest()+
      '<div class="two even"><div><h2>Equipment & Supplies for part '+GO+'</h2><p>Compact impact driver (or right-angle drill) and 3/4″ stubby auger bit (1/4″ hex), chalk line, laser, tape, headlamp; white 14/2, about '+(facts(d).r.cut_length_ft||66)+' ft by the plan estimate; one metal attic lighting junction box with blank cover and ground screw (box size to be determined); one deep 2-gang plastic new-work box; four fixture-rated ceiling boxes (main light, two flush mounts, one sink pendant); 2× blocking; 5-port, 3-port and 2-port lever connectors (Wago 221); snap-in connectors, insulated staples, fire caulk, labels; 1×2 strips if any cable lies on the joist tops near the hatch; a 15 A AFCI breaker; eye protection.</p></div><div><h2>Check before part '+NEXT+'</h2>'+ul([
        'Four white 14/2 cables, each labeled at both ends: 1 panel, 2 entry feed, 3 main light, 4 pendant.',
        'The attic light box at the north end of the box row above the panel, cover reachable, nothing joined in it but cables 1 and 2.',
        'Entry box inside its range, center 48″ up; three cables in it, running straight up.',
        'Pendant box on 87″; main light box inside its range; both fastened to wood.',
        'Joist holes in the middle, no notches; fire caulk in every top plate hole.'
      ])+'</div></div>');
    return s1+s2+s3+s4;
  }

  /* ---------- Guided Plan ---------- */
  function guidedLights(d,l){
    const f=facts(d);
    const s1=page(d,l,'g-go5-run','Part '+GO+' · Kitchen lights: what you are wiring','The lights are their own pass, after all the outlet and appliance circuits. One circuit, number 8, and four cables.',
      fig(runPicture(),'Follow the numbers: 1 up, 2 across and down, 3 and 4 back up. Solid lines are inside a wall; dashed lines lie in the open attic.')+
      quote('one line goes up to the attic junction box … then it runs horizontally to the attic before going down to the 2 gang box switch location, here they’re split into two. hence one line runs down to the 2 gang box, 2 go back up to the attic and reach its respective light')+
      '<div class="two even"><div><h2>The parts</h2>'+ul([
        '<strong>Attic metal lighting junction box (size to be determined)</strong>: the metal junction box above the Subpanel where the lights for both the kitchen and the entire apartment branch from.',
        '<strong>Entry box</strong>: a 2-gang box on the entry wall with two dimmers. The circuit splits here.',
        '<strong>Main ceiling light</strong>, in the middle of the open floor.',
        '<strong>Three south-counter ceiling holes</strong>: two east holes used for <strong>flush-mount lights</strong>, and the over-the-sink hole (87″) remaining a <strong>pendant light</strong>.',
        'The range is lit by the hood’s own light.'
      ])+'<h2>The circuit</h2><p>Circuit 8: 15 A, white 14/2, on an AFCI breaker. The lights need no GFCI.</p></div><div><h2>Why the switch is at the entry</h2>'+ul(WHY_ENTRY)+
      quote('3 way switches are not … easy when there’s no good place to put the switch')+'</div></div>',true);
    const s2=page(d,l,'g-go5-boxes','Part '+GO+' · Kitchen lights: set the four boxes','Start at the entry wall, then go up into the attic. Each box has a start point and a range; you settle the exact spot between the joists.',
      fig(atticPlan(d),'The kitchen from above, north up. Start each box at its mark and move it only inside the light green area. Joists are not drawn: find them from the attic.')+
      '<div class="two even"><div><h2>From the kitchen</h2>'+ul([
        '<strong>Entry box</strong>, upright, 2-gang. Start '+inch(f.sw.station_in)+' west of the NE corner, center '+inch(f.sw.aff_in)+' up ('+inch(f.sw.aff_in+T_FLOOR)+' from the bare subfloor).<br>Along the wall: 4″ to 10″ from the corner, on the nearest stud, the plate clear of the corner trim.',
        '<strong>Three south-counter ceiling holes</strong>: verify the 3 existing holes along the south counter (~'+inch(f.out)+' out). The <strong>two east holes take flush-mount lights</strong>; the <strong>over-the-sink hole at '+inch(f.sink)+' remains a pendant light</strong> (12″ to 14″ out; '+inch(f.sink)+' does not move).',
        '<strong>Main light</strong>: mark the ceiling '+inch(f.lm.east_west_x_in)+' west of the fridge wall and '+inch(f.lm.south_north_y_in)+' north of the south wall.<br>It may move 6″ in any direction to land beside a joist.'
      ])+'</div><div><h2>From the attic</h2>'+ul([
        '<strong>Attic metal lighting junction box (size to be determined)</strong>: at the north end of the board above the Subpanel, above insulation, top 1 1/2″ or more below the roof deck, cover reachable. Lights for the kitchen and the entire apartment branch here.',
        'Set each <strong>ceiling box</strong> on a joist side, or on blocking between two joists when the mark falls between them. The pendant box holds a hanging fixture: fasten it to wood.',
        'Never cut or notch a joist. No screw goes into the roof deck.'
      ])+'</div></div>',true);
    const s3=page(d,l,'g-go5-pull','Part '+GO+' · Kitchen lights: drill, pull and seal','The three cables in the entry wall go in before the walls close. The attic runs are done from the attic.',
      fig(joistHole(),'Where the hole goes in each joist. A diagram, not to scale.')+
      '<div class="two even"><div><h2>Drill the attic runs</h2>'+ol(ATTIC_RULES)+'</div><div><h2>Pull</h2>'+ol([
        '<strong>Cable 1</strong>: from the top of the panel straight up through the top plate, in its own hole, into the attic light box. About '+f.legs.panel_to_attic_box+' ft.',
        '<strong>Cable 2</strong>: from the attic light box across the attic above the fridge wall, then straight down the entry wall into the entry box. About '+f.legs.attic_box_to_entry_dimmers+' ft.',
        '<strong>Cable 3</strong>: from the entry box straight up, then across the attic to the main light. About '+f.legs.dimmers_to_main_light+' ft.',
        '<strong>Cable 4 + 2 attic jumpers</strong>: from the entry box up and across the attic to the sink pendant and the two south flush-mount holes (about '+f.legs.dimmers_to_pendant+' ft plus ~10 ft for the two jumpers).'
      ])+'<p class="legend">Lengths are plan estimates. Measure your own path before cutting.</p><h2>Label</h2><p>Both ends of every cable, as you pull it: 1 panel, 2 entry feed, 3 main light, 4 pendant. Cables 3 and 4 look the same in the entry box.</p></div></div>'+
      '<h2>Which wires join where</h2>'+joinTable()+
      '<div class="two even"><div><h2>Seal</h2>'+ul([
        'Fire caulk in the hole above the panel and in the top plate of the entry wall, once the cables are through.',
        'Three cables may share one hole in the entry wall plate.'
      ])+'</div><div><h2>Decided on site in this part</h2>'+table(['What','Range','Start at'],FIELD.filter(v=>!v.box).map(v=>[v.what,v.short||v.range,v.brief||v.start]))+'</div></div>',true);
    const s4=page(d,l,'g-go5-pendant','Part '+GO+' · Kitchen lights: the pendant, open choices and the check','What the pendant must clear, what the owner has not chosen yet, and the check before part '+NEXT+'.',
      fig(pendantElevation(d),'The south wall from inside the kitchen, SE corner on your left. Hatched: nothing hangs here.','fig-mid')+
      '<div class="two even"><div><h2>The pendant</h2>'+ul(pendantLimits(d))+quote('the designer has to consider what kind of pendant light or how low it can even hang')+'</div><div><h2>Not chosen yet</h2>'+
      '<p><strong>Pendant fixture</strong>: '+OWNER[0].options+' '+OWNER[0].same+'</p><p><strong>Dimmer model</strong>: '+OWNER[1].options+' '+OWNER[1].same+'</p>'+
      '<h2>Check before part '+NEXT+'</h2>'+ul([
        'Four cables, labeled at both ends.',
        'Attic light box above the panel, cover reachable.',
        'Entry box center 48″ up, inside its range.',
        'Pendant box on 87″, fastened to wood.',
        'Joist holes in the middle; fire caulk in every top plate hole.'
      ])+'</div></div>'+
      '<p class="legend"><strong>Bring</strong>: compact impact driver (or right-angle drill) and 3/4″ stubby auger bit (1/4″ hex), chalk line, tape, headlamp, white 14/2, one metal attic lighting junction box with blank cover and ground screw (box size to be determined), one deep 2-gang plastic new-work box, four fixture-rated ceiling boxes (main light, two flush mounts, one sink pendant), 2× blocking, lever connectors (Wago 221; 5-port for the attic light box), snap-in connectors, staples, fire caulk, labels, eye protection.</p>',true);
    return s1+s2+s3+s4;
  }

  const API={GO,FIELD,OWNER,builderLights,guidedLights,runPicture,atticPlan,pendantElevation,joistHole};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGoLights=API;
})(typeof window==='undefined'?globalThis:window);
