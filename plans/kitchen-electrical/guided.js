/* Kitchen electrical, R14.2 Guided Plan in the crew-guide form the owner approved on 2026-12-08.
   Every part: a title, the one-line facing cue, the Dining Subpanel mini diagram with that part's breakers lit,
   then numbered actions in work order. Each action carries only its own numbers, what to bring ("With what"),
   any on-site decision ("Your call on site": range, plain-word limit, start, who settles), any open owner choice
   at the step where it matters, and one big drawing of just that bit of wall (or of the attic, from above).
   Part 8 is one single end page: the open owner choices in plain words and a shopping list. Code citations,
   decided history, manual tables, circuit takeoff and trade derating/fill notes live in the Builder Plan only. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js'),G=require('./goes.js');
  const {esc,num}=D;
  const inch=n=>num(n)+'″';
  const span=(a,z)=>(num(a)+'–'+num(z)).replace(/[  ]/g,'');
  const fin=n=>num(n);
  const plain=s=>String(s).replace(/the panel strip/g,'the strip behind the panel').replace(/Panel strip/g,'Strip behind the panel').replace(/panel strip/g,'strip behind the panel').replace(/out of the bearing ends/g,'away from where the joists rest on the walls').replace(/bearing ends/g,'ends of the joists').replace(/\bRomex\b/g,'cable');

  /* ---------- Facts from goes.js, go-lights.js and plan data (never from memory) ---------- */
  const row=what=>{const r=G.FIELD.find(f=>f.what===what);if(!r)throw Error('FIELD row missing: '+what);return r;};
  const C=what=>{const r=row(what);if(!r.ctl)throw Error('FIELD row has no ctl: '+what);return r.ctl;};
  const E1=C('East 1 position'),E2=C('East 2 position'),FR=C('Fridge outlet'),CH=C('Counter outlet height, all six'),RUNS=C('Runs for circuits 1 and 3');
  const S1=C('South 1 position'),S2=C('South 2 position'),SK=C('Under-sink box'),ROW=C('Drilled row height');
  const WP=C('West 1 and West 2 positions'),W1=WP.boxes[0],W2=WP.boxes[1];
  const RC=C('Range outlet, in the right base'),CUTB=C('Cable B cut-over, West 1 to West 2'),COND=C('Range-wall conduit and covered box');
  const HOLES_TOP=C('Holes through the top plate above the panel');
  const CORD_BAND=4.375;
  const LT={atticEither:12,deck:1.5,entryMin:4,entryMax:10,mainMove:6,pendMin:12,pendMax:14};
  const COIL=36,STAPLE=8;
  const HOLE_BUNDLE='1″',HOLE_ONE='3/4″';
  const T_NOTE='Every height is above the finished floor. Floor not down yet? Add t from Part 0.';

  function facts(d){
    const g=d.room_geometry_in,w=g.walls,dev=id=>d.kitchen_devices.find(v=>v.id===id);
    const ez=w.east.zones_from_se_north_in,sz=w.south.zones_from_se_west_in,sf=w.south.wall_features_from_se_west_in,wz=w.west.zones_from_south_step_north_in;
    const z=(list,id)=>list.find(v=>v.id===id);
    const r=n=>d.planned_wire_routes.find(v=>v.sp===n);
    const pill=n=>{const j=B.jacket(r(n),LANG);return '<span class="u4-wire-pill wire-'+j.key+'" data-circuit="'+n+'" data-jacket="'+j.key+'">'+(LANG==='en'?j.word.toLowerCase():j.word)+' '+esc(r(n).wire_gauge_awg)+'</span>';};
    const word=n=>B.jacket(r(n),'en').word.toLowerCase()+' '+r(n).wire_gauge_awg;
    return {g,w,dev,r,pill,word,
      W:w.south.length_in,H:w.east.length_in,N:w.north.length_in,A:w.west.range_run_length_in,
      counter:g.counter_height_aff,ceil:g.ceiling_height_aff,
      cornerBase:z(ez,'cab-e-corner'),drawerBase:z(ez,'cab-e-drawer'),fridge:z(ez,'app-fridge'),hall:z(ez,'east-hall-open'),
      strip:w.east.exclusion_zones[0],bay:d.subpanel_dining.kitchen_backside_station_from_se_model_in,
      sCab:['cab-s-corner','cab-s-trash','cab-s-dw','cab-s-sink','cab-s-filler'].map(id=>z(sz,id)),
      win:z(sf,'south-window'),door:z(sf,'rear-door'),pie:z(sf,'pie-safe-niche'),pipe:z(sf,'foam-pipe'),
      wLeft:z(wz,'cab-w-left'),range:z(wz,'app-range'),wRight:z(wz,'cab-w-right'),hood:w.west.hood_and_chase};
  }

  /* ---------- SVG kit: 360 units wide, equal x and y scale inside each drawing ---------- */
  const VW=360;
  const ESX=n=>LANG==='es'?n:0;
  const T=(x,y,s,cl,anchor='middle')=>'<text class="'+cl+'" x="'+r1(x)+'" y="'+r1(y)+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const r1=n=>Math.round(n*10)/10;
  const line=(x1,y1,x2,y2,a)=>'<line x1="'+r1(x1)+'" y1="'+r1(y1)+'" x2="'+r1(x2)+'" y2="'+r1(y2)+'" '+a+'/>';
  const path=(pts,a)=>'<path d="'+pts.map((p,i)=>(i?'L':'M')+r1(p[0])+' '+r1(p[1])).join(' ')+'" fill="none" '+a+'/>';
  const rect=(x,y,w,h,a)=>'<rect x="'+r1(Math.min(x,x+w))+'" y="'+r1(Math.min(y,y+h))+'" width="'+r1(Math.abs(w))+'" height="'+r1(Math.abs(h))+'" '+a+'/>';
  const DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#35524d"/></marker>'+
    '<marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#0c6862"/></marker>'+
    '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#f6dccb"/><line x1="0" y1="0" x2="0" y2="8" stroke="#c4704f" stroke-width="3"/></pattern></defs>';
  const draw=(h,label,body)=>'<svg role="img" aria-label="'+esc(label)+'" viewBox="0 0 '+VW+' '+r1(h)+'" xmlns="http://www.w3.org/2000/svg"><title>'+esc(label)+'</title>'+DEFS+body+'</svg>';
  const DIM='stroke="#35524d" stroke-width="1.6" marker-start="url(#ar)" marker-end="url(#ar)"';
  const ARROW='stroke="#0c6862" stroke-width="2.6" marker-end="url(#arw)"';
  const cable=(pts,kind,w=7)=>kind==='grey'?path(pts,'stroke="#b9c5c2" stroke-width="3" stroke-linejoin="round"'):
    path(pts,'stroke="'+(kind==='yellow'?'#6d5a10':'#4f5f5c')+'" stroke-width="'+w+'" stroke-linejoin="round"')+path(pts,'stroke="'+(kind==='yellow'?'#f2c418':'#ffffff')+'" stroke-width="'+(w*0.6)+'" stroke-linejoin="round"');
  const conduit=pts=>path(pts,'stroke="#35524d" stroke-width="5" stroke-linejoin="round"')+path(pts,'stroke="#e9eef0" stroke-width="2.6" stroke-dasharray="5 4"');
  const badge=(x,y,n)=>{const w=String(n).length>1?30:24;return rect(x-w/2,y-12,w,24,'rx="12" fill="#123f37" stroke="#fff" stroke-width="2"')+T(x,y+5.6,n,'num-in');};
  const ring=(x,y,n)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="12" fill="#fffefa" stroke="#123f37" stroke-width="2.4"/>'+T(x,y+5.4,n,'num-dk');
  const staple=(x,y,vertical=true)=>vertical?line(x-6,y,x+6,y,'stroke="#222" stroke-width="3"'):line(x,y-6,x,y+6,'stroke="#222" stroke-width="3"');
  const holes=(x1,y1,x2,y2)=>line(x1,y1,x2,y2,'stroke="#15766a" stroke-width="4" stroke-linecap="round" stroke-dasharray="0.1 9"');
  const check=(x,y,s,anchor='start')=>T(x,y,'✓ '+s,'lab-b',anchor);

  function wall(o){
    const k=o.k,X=o.dir==='rtl'?s=>o.ox+(o.s1-s)*k:s=>o.ox+(s-o.s0)*k,Y=h=>o.oy+(o.hmax-h)*k;
    const R=(sa,sb,h0,h1,a)=>rect(Math.min(X(sa),X(sb)),Y(h1),Math.abs(X(sb)-X(sa)),(h1-h0)*k,a);
    const box=(s,h,sideways,fill='#0c6862',w2=null)=>{const w=(w2||(sideways?4.5:2.75))*k,hh=(sideways?2.75:4.5)*k;return rect(X(s)-w/2,Y(h)-hh/2,w,hh,'rx="2" fill="'+fill+'" stroke="#fff" stroke-width="1.5"');};
    const band=(a,z,h,half)=>R(a,z,h-half,h+half,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
    const vdim=(s,h0,h1)=>line(X(s),Y(h0),X(s),Y(h1),DIM);
    const base='<rect x="'+r1(Math.min(X(o.s0),X(o.s1)))+'" y="'+r1(Y(o.hmax))+'" width="'+r1(Math.abs(X(o.s1)-X(o.s0)))+'" height="'+r1((o.hmax-(o.hmin||0))*k)+'" fill="#fffefa"/>';
    const floor=(o.hmin||0)===0?line(X(o.s0),Y(0),X(o.s1),Y(0),'stroke="#123f37" stroke-width="3"'):'';
    const corner=line(X(o.s0),Y(o.hmin||0),X(o.s0),Y(o.hmax),'stroke="#123f37" stroke-width="3"');
    const tape=(ty,marks,label)=>{let b=line(X(o.s0),ty,X(o.send||o.s1),ty,'stroke="#123f37" stroke-width="2"')+line(X(o.s0),ty-8,X(o.s0),ty+8,'stroke="#123f37" stroke-width="2"'),t='';
      for(const m of marks){if(m.range){b+=line(X(m.range[0]),ty+5,X(m.range[1]),ty+5,'stroke="#123f37" stroke-width="2"')+line(X(m.range[0]),ty,X(m.range[0]),ty+9,'stroke="#123f37" stroke-width="2"')+line(X(m.range[1]),ty,X(m.range[1]),ty+9,'stroke="#123f37" stroke-width="2"');}
        else b+=line(X(m.s),ty,X(m.s),ty+8,'stroke="#123f37" stroke-width="2"');
        t+=T(m.x!=null?m.x:X(m.range?(m.range[0]+m.range[1])/2:m.s),ty+31,m.text,'big',m.anchor||'middle');}
      t+=T(X(o.s0),ty-8,label,'ctx',o.dir==='rtl'?'end':'start');
      return {b,t};};
    return {X,Y,R,box,band,vdim,base,floor,corner,tape,k};
  }

  function panelMini(lit,labels={},title='Dining Subpanel'){
    const x0=134,w=92,y0=28,rh=18,cw=38;
    let b=rect(x0,y0,w,10*rh+10,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"'),t='';
    for(let r=0;r<10;r++)for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w-6-cw:x0+6,y=y0+5+r*rh,on=lit.includes(n);
      b+=rect(x,y,cw,rh-4,'rx="2" '+(on?'fill="#0c6862" stroke="#0c6862"':'fill="#f1f3f2" stroke="#c2ccc9"'));
      b+='<text x="'+(x+cw/2)+'" y="'+(y+rh-5.4)+'" text-anchor="middle" style="font-size:14.5px;font-weight:'+(on?800:500)+';fill:'+(on?'#fff':'#98a6a2')+';stroke:none">'+n+'</text>';
      if(labels[n]){const ry=y+(rh-4)/2;
        b+=side?line(x0+w-6,ry,x0+w+4,ry,'stroke="#0c6862" stroke-width="2"'):line(x0-4,ry,x0+6,ry,'stroke="#0c6862" stroke-width="2"');
        t+=side?T(x0+w+8,ry+5,labels[n],'lab-b','start'):T(x0-8,ry+5,labels[n],'lab-b','end');}
    }
    t+=T(x0+w/2,y0-9,title,'lab-b')+T(x0+w/2,y0+10*rh+28,'seen from the dining room','ctx');
    return draw(y0+10*rh+36,'Dining Subpanel from the dining room: the breakers of this part lit, the rest grey',b+t);
  }

  function plan(f,o={}){
    const k=o.k||2.05,ox=o.ox||22,oy=o.oy||30,X=x=>ox+x*k,Y=y=>oy+y*k;
    const {W,H,N,A}=f,pts=[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]];
    let b='<polygon points="'+pts.map(([x,y])=>r1(X(x))+','+r1(Y(y))).join(' ')+'" fill="#fffefa" stroke="#123f37" stroke-width="3"/>',t='';
    const hy0=H-f.hall.end_in,hy1=H-f.hall.start_in;
    b+=line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#fffefa" stroke-width="5"')+line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    b+=line(X(W-f.win.end_in),Y(H),X(W-f.win.start_in),Y(H),'stroke="#8fb6c6" stroke-width="5"');
    b+=line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#fffefa" stroke-width="5"')+line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    if(o.panel!==false)b+=rect(X(W)+1.5,Y(H-f.strip.s_from_se_end_in),6,(f.strip.s_from_se_end_in-f.strip.s_from_se_start_in)*k,'fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"');
    t+=T(16,20,'N ↑','lab-b','start');
    return {X,Y,k,b,t,W,H,N,A,E:s=>[W,H-s],S:s=>[W-s,H],Wr:s=>[W-N,A-s],Nw:s=>[W-s,0],at:(p)=>[X(p[0]),Y(p[1])]};
  }
  const sq=(x,y,fill='#0c6862',s=10)=>rect(x-s/2,y-s/2,s,s,'fill="'+fill+'" stroke="#fff" stroke-width="1.5"');
  const lamp=(x,y)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="8" fill="#fff" stroke="#0c6862" stroke-width="2.6"/>';

  /* ---------- Page pieces ---------- */
  let sheetNo=0;
  const sheet=(id,inner)=>{sheetNo+=1;return '<section class="sheet" id="'+id+'"><div class="kicker"><span>1231 11th Avenue · Unit 4</span><span>Issued for work · 9 Dec 2026</span></div>'+inner+'<footer><span>Kitchen electrical · Guided Plan</span><span>Rev '+B.REV+' · Sheet '+sheetNo+'</span></footer></section>';};
  const opener=(p,title,cue,notes,panel,cap)=>'<div class="opener" id="part'+p+'"><div class="words"><p class="part-name">Kitchen electrical · Guided Plan · Part '+p+'</p><h1>'+title+'</h1><p class="cue">'+cue+'</p>'+notes.map(n=>'<p class="note-line">'+n+'</p>').join('')+'</div><figure class="panel-fig">'+panel+'<figcaption>'+cap+'</figcaption></figure></div>';
  const action=(p,n,head,src,paras,cue,art,cap)=>'<div class="action" id="p'+p+'-a'+n+'"><!-- '+src+' --><div class="words"><h2><span class="n">'+n+'</span>'+head+'</h2>'+paras.map(x=>/^<(?:p|div|table|ul|ol)\b/.test(x)?x:'<p>'+x+'</p>').join('')+'</div><figure><p class="fig-cue">'+cue+'</p>'+art+(cap?'<figcaption>'+cap+'</figcaption>':'')+'</figure></div>';
  const ask=s=>'<p class="ask"><b>Ask the owner</b> '+s+'</p>';
  const withWhat=s=>'<p class="with"><b>With what</b>: '+s+'</p>';
  const call=lines=>'<div class="call"><p class="call-head"><b>Your call</b></p>'+lines.map(s=>'<p>'+s+'</p>').join('')+'</div>';
  const checkBar=(p,n,text)=>'<div class="check-bar" id="p'+p+'-a'+n+'"><h2><span class="n">✓</span>Check before moving on.</h2><p>'+text+'</p></div>';
  const tbl=(head,rows,cls='stack')=>'<table class="'+cls+'"><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td data-label="'+esc(head[i])+'">'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';

  /* =============================== Part 0 · Before you start =============================== */
  function part0(d){
    const f=facts(d);
    const corners=()=>{
      const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      t+=T(X(P.W-P.N/2)-24,Y(0)-8,'Entry wall · Part 5','lab')+T(X(P.W/2),Y(P.H)+20,'Sink wall · Part 3','lab');
      t+=T(X(P.W)-10,Y(62),'Fridge wall','lab','end')+T(X(P.W)-10,Y(62)+18,'Part 2','lab','end');
      t+=T(X(P.W-P.N)+8,Y(20),'Range wall','lab','start')+T(X(P.W-P.N)+8,Y(20)+18,'Part 4','lab','start');
      t+=T(X(P.W)-10,Y(P.H-36),'panel behind','ctx','end')+T(X(P.W)-10,Y(P.H-36)+18,'this wall · Part 1','ctx','end');
      t+=T(X(P.W)-12,Y(P.H-f.hall.start_in-14)+5,'hall','ctx','end');
      const z=(x,y,lab,dx,dy,anchor,arrows)=>{b+='<circle cx="'+r1(X(x))+'" cy="'+r1(Y(y))+'" r="6" fill="#a84519"/>';
        for(const [ax,ay] of arrows)b+=line(X(x)+Math.sign(ax)*9,Y(y)+Math.sign(ay)*9,X(x)+ax,Y(y)+ay,ARROW);
        t+=T(X(x)+dx,Y(y)+dy,lab,'big',anchor);};
      z(P.W,P.H,'SE 0',-12,-14,'end',[[0,-54],[-54,0]]);
      z(P.W-P.N,P.A,'Step 0',10,24,'start',[[0,-50]]);
      z(P.W,0,'NE 0',-4,-8,'end',[[-54,0]]);
      return draw(Y(P.H)+28,'The kitchen from above, north up: the three starting points and which way to measure from each',b+t);
    };
    const floorSec=()=>{
      const k=2.9,ox=40,fy=220,tk=24;
      let b='',s='';
      b+=rect(30,fy-tk,300,tk,'fill="#fff" stroke="#8ea5a0" stroke-width="1.6" stroke-dasharray="6 4"')+rect(30,fy,300,20,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"');
      b+=rect(212,fy-tk-44*k+6,14,9,'rx="2" fill="#0c6862"');
      b+=line(110,fy-tk,110,fy-tk-44*k+10,DIM)+line(275,fy,275,fy-tk-44*k+10,DIM)+line(110,fy-tk-44*k+10,300,fy-tk-44*k+10,'stroke="#0c6862" stroke-width="1.4" stroke-dasharray="5 4"');
      s+=T(104,fy-tk-62,'44″','big','end')+T(104,fy-tk-42,'plan height','lab','end');
      s+=T(282,fy-116,'44 ¾″','big','start')+T(282,fy-96,'you mark','lab','start')+T(282,fy-78,'from bare','lab','start')+T(282,fy-60,'wood','lab','start');
      s+=T(40,fy-tk+17,'finished floor, to come','ctx','start')+T(40,fy+15,'subfloor, bare wood now','lab','start');
      b+=line(347,fy-tk,347,fy,DIM);s+=T(340,fy-tk/2+7,'t','big','end');
      return draw(fy+26,'Section through the floor: plan heights are above the finished floor; mark from the bare subfloor at the plan height plus t',b+s);
    };
    const sorted=G.FIELD.slice().sort((p,q)=>p.go-q.go).map(r=>['Part '+r.go,r.what]);
    const half=Math.ceil(sorted.length/2);
    const decisionsList='<div class="decisions-box"><h2>Every field decision ("Your call") and where it comes up</h2><p class="note-line">Each step below gives the allowed range, the limit in plain words, where to start and who settles it.</p><div class="two-col"><div>'+tbl(['Where','Field decision'],sorted.slice(0,half))+'</div><div>'+tbl(['Where','Field decision'],sorted.slice(half))+'</div></div></div>';
    const cue0='From above, north up. The SE corner is bottom right.';
    return sheet('g-go0-start',
      opener(0,'Before you start: your corners and your floor','You’re facing the sink wall. The SE corner is on your left.',
        ['Every plan height in this guide is above the finished floor.','Each part is one wall or one trip: Part 1 the panel, Part 2 the fridge wall, Part 3 the sink wall, Part 4 the range wall, Part 5 the lights.'],
        panelMini([1,2,3,4,5,6,7,8]),'The kitchen breakers: 1 to 8. Each part lights its own.')+
      action(0,1,'Mark your starting corners.','Sources: goes.js builderGo0 "Where to start measuring"; plan data room_geometry_in.',
        ['<b>Fridge wall and sink wall</b>: from the inside SE corner, where the two cabinet runs meet. Write “SE 0” on tape on both walls.',
         '<b>Range wall</b>: from the inside step at its south end, north.',
         '<b>Entry wall</b>: from the inside NE corner, west.',
         withWhat('tape measure, painter’s tape, marker.')],
        cue0,corners(),'Arrows: which way to measure from each start.'))+
    sheet('g-go0-floor',
      action(0,2,'Measure t, your floor build-up.','Sources: goes.js builderGo0 "Floor reference" (about 3/4 in, called t; 44 marked at 44 3/4).',
        ['The finished floor is not down yet. Measure a sample of the whole floor build-up: that is <b>t</b>, about ¾ in.',
         'Mark every height from the bare subfloor at the plan height plus t: a box at 44 in is marked at 44 ¾ in.',
         'Write t on the wall by the panel.',
         withWhat('floor build-up sample, tape measure, marker.')],
        'A cut through the floor, beside a wall.',floorSec(),'The plan gives heights above the finished floor.')+
      checkBar(0,3,'SE 0 on both walls, the step and the NE corner marked, t written by the panel.')+
      decisionsList);
  }

  /* =============================== Part 1 · Dining Subpanel =============================== */
  function part1(d){
    const cue1='You’re facing the panel from the dining room. The kitchen SE corner is to your left.';
    const front=(mode)=>{
      const x0=110,w=140,y0=mode==='check'?84:108,rh=18,cw=56,h=10*rh+10;
      let b=rect(x0,y0,w,h,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"'),t='';
      for(let r=0;r<10;r++)for(const side of [0,1]){const n=2*r+1+side,x=side?x0+w-6-cw:x0+6,y=y0+5+r*rh,k1=n<=8,s2=n>=11&&n<=14;
        b+=rect(x,y,cw,rh-4,'rx="2" fill="'+(k1?'#0c6862':s2?'#7a6a2a':'#f1f3f2')+'" stroke="#9fb0ac"');
        b+='<text x="'+(x+cw/2)+'" y="'+(y+rh-5.4)+'" text-anchor="middle" style="font-size:14.5px;font-weight:700;fill:'+(k1||s2?'#fff':'#7d8b88')+';stroke:none">'+n+'</text>';}
      const top=y0,upA=y0-52,upB=y0-70,bot0=y0+h;
      if(mode!=='check')for(const sx of [x0-10,x0+w+2])b+=rect(sx,upB-12,8,bot0+20-(upB-12),'fill="#efe4c8" stroke="#b59a63" stroke-width="1"');
      for(const x of [118,122])b+=line(x,top,x,top-14,'stroke="#7d8b88" stroke-width="2.6"');
      for(const [x,wd] of [[135.5,11],[180,11],[232,9]])b+=rect(x-wd/2,upA,wd,top-upA,'fill="#e9eef0" stroke="#35524d" stroke-width="1.6"');
      const side=[[x0,y0+24],[30,y0+24],[30,upA]];
      b+=path(side,'stroke="#35524d" stroke-width="10" stroke-linejoin="round"')+path(side,'stroke="#e9eef0" stroke-width="7" stroke-linejoin="round"');
      b+=line(221,top,221,upA+14,'stroke="#0c6862" stroke-width="2.6"');
      for(const x of [240,244,248])b+=line(x,top,x,upB,'stroke="#0c6862" stroke-width="2.6"');
      const bot=y0+h;[0,1,2,3,4].forEach(i=>{b+=line(x0+26+i*22,bot,x0+26+i*22,bot+26,'stroke="#0c6862" stroke-width="2.6"');});
      ['1','2A','3','4','5'].forEach((n,i)=>{t+=T(x0+26+i*22,bot+43,n,'lab-b');});
      t+=T(x0,bot+60,'south','ctx','start')+T(x0+w,bot+60,'north','ctx','end');
      const cl=mode==='check'?'lab':'lab-b';
      t+=T(244,upB-9,'2B 6 7',cl)+T(216,upA+26,'8',cl,'end')+T(135.5,upA-5,'C',cl)+T(180,upA-5,'B',cl)+T(232,upA-5,'D',cl)+T(96,top-24,'9, 10','lab-b','end')+T(96,top-8,'HVAC','ctx','end');
      t+=T(4,upA-18,'A: out the','lab','start')+T(4,upA-2,'side, then up','lab','start');
      if(mode==='check'){
        t+=check(x0-8,y0+58,'spaces','end')+T(x0-8,y0+76,'labeled 1–20','lab-b','end');
        t+=check(x0+w+6,y0+30,'knockouts','start')+T(x0+w+6,y0+48,'marked','lab-b','start');
        t+=check(x0+w+6,y0+106,'fire caulk','start')+T(x0+w+6,y0+124,'in the top','lab-b','start')+T(x0+w+6,y0+142,'plate holes','lab-b','start');
      }else{
        t+=T(x0+w+16,y0-34,'top: up to','lab-b','start')+T(x0+w+16,y0-16,'the attic','lab','start');
        t+=T(x0-16,bot+10,'bottom:','lab-b','end')+T(x0-16,bot+28,'down the','lab','end')+T(x0-16,bot+46,'panel bay','lab','end');
        t+=T(x0+w+14,upB+10,'stud','ctx','start');
        t+=T(x0+w+16,y0+40,'feeder:','lab','start')+T(x0+w+16,y0+58,'on hold','warn','start');
        t+=T(x0+w+16,y0+118,'never out','lab','start')+T(x0+w+16,y0+136,'the back','warn','start');
      }
      return draw(bot+68,'The Dining Subpanel from the dining room: along the top, south to north, 9 and 10 (HVAC contractor), conduits C and B, 8, conduit D and the bundle beside the north stud; conduit A out the south side through the stud; the cables that leave the bottom',b+t);
    };
    const split=()=>{
      let b='',t='';const x0=110,y0=56,w=140,h=138;
      b+=rect(x0,y0,w,h,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"');
      b+=rect(x0+20,y0+36,50,22,'rx="2" fill="#0c6862"')+T(x0+45,y0+52,'2','num-in');
      b+='<circle cx="'+(x0+90)+'" cy="'+(y0+92)+'" r="6" fill="#123f37"/>';
      b+=path([[x0+45,y0+58],[x0+45,y0+92],[x0+84,y0+92]],'stroke="#123f37" stroke-width="2.4"');
      b+=cable([[x0+96,y0+92],[x0+124,y0+92],[x0+124,y0-46]],'yellow');
      b+=cable([[x0+90,y0+98],[x0+90,y0+h+46]],'yellow');
      b+=badge(x0+124,y0+10,'2B')+badge(x0+90,y0+h+20,'2A');
      t+=T(x0+112,y0-32,'up with 6 and 7','lab-b','end')+T(x0+112,y0-14,'to the range wall · Part 4','ctx','end');
      t+=T(x0+68,y0+h+28,'down to the sink wall','lab-b','end')+T(x0+68,y0+h+46,'Part 3','ctx','end');
      t+=T(x0-8,y0+46,'breaker 2','lab-b','end')+T(x0-8,y0+64,'feeds both','lab','end');
      t+=T(x0+w+8,y0+96,'joined here,','lab','start')+T(x0+w+8,y0+114,'in the panel','lab','start');
      t+=T(x0-8,y0+104,'no new','lab','end')+T(x0-8,y0+122,'box','lab','end');
      return draw(y0+h+56,'Circuit 2 splits inside the Dining Subpanel: cable A down to the sink wall, cable B up the north edge to the range wall',b+t);
    };
    const plate=()=>{
      let b='',t='';const y=78,x0=30,x1=330,S=v=>46+v*18.74,N=v=>314-v*18.74;
      b+=rect(6,y-26,x1-6,52,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.6"');
      for(const sx of [x0,x1-16])b+=rect(sx,y-26,16,52,'fill="none" stroke="#7a5a2a" stroke-width="1.2" stroke-dasharray="4 3"');
      const emt=(x,cy,r,n)=>{b+='<circle cx="'+x+'" cy="'+cy+'" r="'+r+'" fill="#e9eef0" stroke="#35524d" stroke-width="2.2"/>';t+=T(x,cy+5,n,'lab-b');};
      emt(S(2.6),y,13,'C');emt(S(7.15),y,13,'B');emt(N(1.2),y-12,10,'D');emt(18,y,10,'A');
      b+='<circle cx="'+N(1.0)+'" cy="'+(y+13)+'" r="9" fill="#fffefa" stroke="#15766a" stroke-width="2.4"/>';
      b+='<circle cx="'+N(2.5)+'" cy="'+(y+8)+'" r="8" fill="#fffefa" stroke="#15766a" stroke-width="2.4"/>';
      b+='<circle cx="'+S(1.0)+'" cy="'+y+'" r="8" fill="#fffefa" stroke="#7d8b88" stroke-width="2" stroke-dasharray="3 3"/>';
      t+=T(x1,y+56,'the bundle: 2B 6 7','lab-b','end');
      t+=T(N(2.5),y+40,'8 · lights','lab-b')+T(S(1.0)+4,y+40,'9, 10 · HVAC','lab');
      t+=T(6,y+56,'conduits A to D','lab','start');
      t+=T(6,y-44,'south','ctx','start')+T(x1,y-44,'north','ctx','end');
      t+=T(180,y+86,'fire caulk in each hole after the pull','warn');
      t+=T(6,y+108,'top plate above the panel, from the attic','ctx','start')+T(6,y+125,'down: the dining room side','ctx','start');
      return draw(y+136,'The top plate above the panel seen from the attic, north on the right: conduit A past the south stud; the 9 and 10 hole (HVAC contractor) at the south end; conduits C and B; 8; at the north end conduit D behind the bundle, beside the stud',b+t);
    };
    const conduits=()=>{
      let b='',t='';const k=9.0,X=v=>100+k*v,yp=276,low=174,hi=112;
      b+=rect(X(-10),48,X(21)-X(-10),134,'fill="#efe4c8" stroke="#b59a63" stroke-width="1.2"');
      b+=rect(6,226,324,15,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"')+T(232,238,'plate','ctx','start');
      for(const [s0,s1] of [[-1.6,-0.1],[14.4,15.9]])b+=rect(X(s0),241,X(s1)-X(s0),90,'fill="#efe4c8" stroke="#b59a63" stroke-width="1"');
      b+=rect(X(0),yp,X(14.3)-X(0),55,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"')+T(X(7.15),yp+40,'panel','lab-b');
      const emt=(x,y1,y2,od)=>rect(x-od*k/2,y1,od*k,y2-y1,'fill="#e9eef0" stroke="#35524d" stroke-width="1.6"')+line(x,y1+2,x,y2,'stroke="#a84519" stroke-width="1.2" stroke-dasharray="3 3"');
      const box=(x,sz,bot,n,ring)=>{const w=sz*k;return rect(x-w/2,bot-w,w,w,'rx="2" fill="#dfe3e6" stroke="#35524d" stroke-width="2"')+(ring?rect(x-w/2+4,bot-w+4,w-8,w-8,'rx="2" fill="none" stroke="#69817b" stroke-width="1" stroke-dasharray="3 2"'):'')+T(x,bot-w/2+6,n,'lab-b');};
      const xA=X(-6.5),xC=X(2.6),xB=X(7.15),xD=X(13.1),xL=X(18.3);
      b+=emt(xC,hi,yp,1.51)+emt(xB,low,yp,1.51)+emt(xD,low,yp,1.163);
      const ya=yp+2.6*k,sd=[[X(0),ya],[xA,ya],[xA,low]];
      b+=path(sd,'stroke="#35524d" stroke-width="12" stroke-linejoin="round"')+path(sd,'stroke="#e9eef0" stroke-width="8.6" stroke-linejoin="round"')+path(sd,'stroke="#a84519" stroke-width="1.2" stroke-dasharray="3 3"');
      b+=path([[X(11.8),yp],[X(11.8),208],[xL,208],[xL,low]],'stroke="#0c6862" stroke-width="2.6"');
      b+=box(xA,4.6875,low,'A',true)+box(xB,6,low,'B')+box(xD,4.6875,low,'D')+box(xL,4.6875,low,'8')+box(xC,6,hi,'C');
      t+=T(168,20,'each conduit to its own box','lab-b')+T(168,38,'on a board across the joists','lab');
      t+=T(8,348,'A: out the side, through the stud, then up','lab','start');
      return draw(358,'Above the panel, from the dining room: four empty conduits, each to its own box on a board across the joists; C sits higher than B so both boxes fit; the kitchen light box at the north end',b+t);
    };
    return sheet('g-go1-panel',
      opener(1,'Dining Subpanel: lay it out, then put in the conduits',cue1,[T_NOTE],panelMini([...Array(20)].map((_,i)=>i+1)),'Part 1 lays out every space, 1 to 20.')+
      action(1,1,'Mark the panel and its knockouts.','Sources: goes.js builderPanel and panelFront; Eaton BRP20L125G knockout layout.',
        ['<b>Bottom</b>: 1, 2 cable A, 3, 4 and 5. They go down the panel bay to the fridge wall and the sink wall.',
         '<b>Top</b>, from your left (south) to your right (north): 9 and 10 (HVAC contractor) beside the south stud; conduits C and B; 8; conduit D, then the bundle (2 cable B, 6 and 7) beside the north stud. <b>South side</b>: conduit A leaves the side, goes through the stud and turns up.',
         'Never out the back of the panel; the feeder comes in on the north side, on hold. Panel not up yet? Mark its outline and knockouts on the wall.',
         withWhat('subpanel box (or tape and marker if not mounted yet), level, 7 plastic snap-in cable connectors (one listed for 3 cables).')],
        cue1,front('mark'),'Teal: kitchen 1 to 8. Brown: Stage 2, 11 to 14, later, in conduit A. Grey: 9, 10 (HVAC contractor), their own route. Conduits A to D go in empty, each to its own box (step 4).'))+
    sheet('g-go1-split',
      action(1,2,'Split circuit 2 in the panel.','Sources: goes.js builderPanel "The split"; electrical/SPEC circuit 2.',
        ['Breaker 2 feeds two cables, joined inside the panel. No new box.',
         '<b>Cable A</b> leaves the bottom for the sink wall (Part 3). <b>Cable B</b> leaves the top with 6 and 7 for the range wall (Part 4).',
         'Label them at the panel: “2A sink wall” and “2B range wall”.',
         withWhat('yellow 12/2 for cables 2A and 2B, 20 A AFCI breaker, labels.')],
        cue1,split(),'')+
      action(1,3,'Drill the top plate holes.','Sources: goes.js FIELD "Holes through the top plate above the panel"; builderPanel.',
        ['At the north end, beside the stud: one hole for the bundle (2B, 6, 7) and one for 8. One hole for each conduit: C, B and D. At the south end: one hole for 9 and 10 (HVAC contractor). Conduit A comes up past the south stud through its own hole.',
         'Fire caulk in each hole once its cables are through, and fasten the steel strap across the plate over the 1-1/4 in conduit holes.',
         call(['<b>Top plate holes</b>: up to '+HOLES_TOP.max+' two-wire cables in one sealed hole (five or more need another hole); one hole per conduit. Limit: bundled cables in a fire-caulked hole warm each other, and up to four keep their full rating; fire caulk is required at every top plate hole into the attic. Start: bundle and 8 in separate north holes, one per conduit, 9 and 10 at the south end. Settles: Electrician, within the limits.']),
         withWhat('1 3/4 in hole for each 1-1/4 in EMT, 1 3/8 in hole for each 1 in EMT (and south-stud hole for conduit A), 1 in hole for the bundle, 3/4 in hole for circuit 8, 1 steel top-plate strap, fire caulk.')],
        'Looking down on the top plate from the attic, north on your right.',plate(),''))+
    sheet('g-go1-stage2',
      action(1,4,'Put in the four conduits and their boxes.','Sources: goes.js builderPanel and FIELD "Where each Stage 2 cable ends in the attic".',
        ['Four empty conduits into the attic, a pull string in each, each to its own metal box. C, B and D go straight up from the panel top; A leaves the south side, goes through the stud and turns up in the next bay.',
         'The boxes sit in a row on a board across the joists, directly above the panel, the kitchen light box at the north end. C sits higher than B so their big boxes fit.',
         'A takes 11 to 14, later. B, C and D stay empty for future and larger cables; mark B “spare: the future range cable is pulled through here later”. Nothing for 11 to 14 connects to the panel now. Leave 9 and 10 to the HVAC contractor and keep the hatch and walkway clear.',
         call(['<b>Stage 2 attic boxes</b>: metal junction box above the insulation, fastened to framing, reachable from the walkway. Limit: junction boxes must stay reachable without opening a finished wall or ceiling. Start: later, box A on conduit A in the row above the panel. Settles: Electrician.']),
         withWhat('two 10 ft sticks of 1 in EMT, one 1 in 90° elbow, two 10 ft sticks of 1-1/4 in EMT, 2 couplings, 4 EMT connectors and 4 straps per size, 1-1/4 to 1 in reducing washers, two 6×6×4 metal boxes, two 4-11/16 in metal boxes with covers, one 1-1/2 in ring, ground screws, backer board, 4 pull strings, 1×2 wood guard strips within 6 ft of hatch or walkway.')],
        cue1,conduits(),'A: 11 to 14, later. B: the roomiest, for the future range. C and D: spares. 8: the kitchen light box.')+
      checkBar(1,5,'Every space labeled 1 to 20, each kitchen cable’s knockout marked, four conduits each in its own covered box with a string, B marked, steel strap and fire caulk on the top plate holes.'));
  }

  /* =============================== Part 2 · Fridge wall =============================== */
  function part2(d){
    const f=facts(d),BOX_H=f.dev('E1').aff_in,FRIDGE_H=f.dev('REF-1').aff_in,COUNTER=f.counter;
    const S0=84,K=4,DROP1=17,DROP2=23.5;
    const frame=(hmax,opt={})=>{
      const Wl=wall({k:K,s0:0,s1:S0,hmax,dir:'rtl',ox:12,oy:30});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of [f.cornerBase,f.drawerBase])b+=R(c.start_in,c.end_in,0,COUNTER,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=line(X(f.drawerBase.end_in),Y(COUNTER),X(0),Y(COUNTER),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.fridge.start_in,f.fridge.end_in,0,hmax,'fill="none" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="7 4"');
      const st=f.strip;
      if(opt.panel)b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,hmax,opt.panel==='skip'?'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.6"':'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="5 3"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),20,'SE corner','lab-b','end')+T(X(S0),20,'north','ctx','start');
      if(opt.counterLabel)t+=T(X(f.drawerBase.end_in)+4,Y(COUNTER-3.4),'counter','ctx','start');
      if(opt.fridgeLabel)t+=T(X((f.fridge.start_in+f.fridge.end_in)/2),Y(opt.fridgeLabel),'fridge space','ctx');
      return {...Wl,b,t};
    };
    const paths=F=>{const {X,Y}=F,top=f.strip.aff_bottom_in;return {
      c1:[[X(DROP1),Y(top)],[X(DROP1),Y(35.5)],[X(E1.start+2.1),Y(35.5)],[X(E1.start+2.1),Y(BOX_H-1.4)]],
      c1b:[[X(E1.start-2.1),Y(BOX_H-1.4)],[X(E1.start-2.1),Y(31.5)],[X(E2.start),Y(31.5)],[X(E2.start),Y(BOX_H-1.4)]],
      c2:[[X(DROP2),Y(top)],[X(DROP2),Y(RUNS.start2)],[X(FR.start),Y(RUNS.start2)],[X(FR.start),Y(FRIDGE_H+2.25)]]};};
    const mark=()=>{const F=frame(56,{counterLabel:true,fridgeLabel:50}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(E1.min,E1.max,BOX_H,2.25)+F.band(E2.min,E2.max,BOX_H,2.25)+F.band(FR.min,FR.max,FRIDGE_H,3);
      b+=line(X(E2.start),Y(BOX_H),X(E1.start),Y(BOX_H),'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=T(X(E1.start),Y(BOX_H+4.2),'East 1','lab-b')+T(X(E2.start),Y(BOX_H+4.2),'East 2','lab-b');
      t+=T(X((E1.min+E1.max)/2),Y(BOX_H-6.4),span(E1.min,E1.max)+'″','lab')+T(X((E2.min+E2.max)/2),Y(BOX_H-6.4),span(E2.min,E2.max)+'″','lab');
      b+=F.vdim(27,0,BOX_H);t+=T(X(27)+6,Y(18),inch(BOX_H),'big','start');
      b+=F.vdim(64,0,FRIDGE_H)+line(X(64),Y(FRIDGE_H),X(FR.start+1.4),Y(FRIDGE_H),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');
      t+=T(X(64)-5,Y(1.4),inch(FRIDGE_H),'big','end')+T(X((FR.min+FR.max)/2),Y(FRIDGE_H+13),'Fridge outlet','lab-b')+T(X((FR.min+FR.max)/2),Y(FRIDGE_H+7.5),span(FR.min,FR.max)+'″','lab');
      const tp=F.tape(Y(0)+28,[{s:E1.start,text:inch(E1.start)},{s:E2.start,text:inch(E2.start)},{s:FR.start,text:inch(FR.start)}],'along the wall from the SE corner');
      return draw(Y(0)+66,'Fridge wall, face on, SE corner on the right: where to mark East 1, East 2 and the fridge outlet',b+tp.b+t+tp.t);};
    const drill=()=>{const F=frame(62,{panel:'skip',fridgeLabel:45}),{X,Y,R}=F;let b=F.b,t=F.t;const st=f.strip;
      t+=T(X((st.s_from_se_start_in+st.s_from_se_end_in)/2),Y(st.aff_bottom_in+4.2),'skip','warn');
      t+=T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+6.2),'Strip behind the panel','warn','end')+T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+1.2),span(st.s_from_se_start_in,st.s_from_se_end_in)+'″, '+inch(st.aff_bottom_in)+' and up','warn','end');
      b+=R(f.bay,0,ROW.start-ROW.clear,ROW.start+ROW.clear,'fill="#e4e8e6" stroke="#8a9a96" stroke-dasharray="4 3"');
      b+=line(X(f.bay),Y(ROW.start),X(0),Y(ROW.start),'stroke="#69817b" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=line(X(6),Y(ROW.start-ROW.clear),X(6),Y(19.4),'stroke="#69817b" stroke-width="1.2"');
      t+=T(X(0)-4,Y(15.4),'Sink-wall row, '+inch(ROW.start)+' up:','lab','end')+T(X(0)-4,Y(10.4),'keep '+inch(ROW.clear)+' clear','lab','end');
      b+=holes(X(E2.start),Y(RUNS.start1),X(E1.start),Y(RUNS.start1))+holes(X(FR.start),Y(RUNS.start2),X(DROP2),Y(RUNS.start2));
      b+=line(X(f.drawerBase.end_in+1),Y(RUNS.start1),X(E2.start+2),Y(RUNS.start1),'stroke="#15766a" stroke-width="1"');
      t+=T(X(f.drawerBase.end_in+1.5),Y(RUNS.start1+5.6),'Circuit 1','lab-b','end')+T(X(f.drawerBase.end_in+1.5),Y(RUNS.start1-2),inch(RUNS.start1)+' up','big','end');
      t+=T(X(66),Y(RUNS.start2-6.6),inch(RUNS.start2)+' up','big')+T(X(66),Y(RUNS.start2-12.4),'Circuit 3','lab-b');
      return draw(Y(0)+12,'Fridge wall, face on: where the holes for circuits 1 and 3 go, and what not to drill',b+t);};
    const pull=()=>{const F=frame(62,{panel:'ghost',fridgeLabel:45}),{X,Y}=F,P=paths(F);let b=F.b,t=F.t;const st=f.strip;
      t+=T(X(f.bay)+ESX(9),Y(st.aff_bottom_in+4.2),'panel','lab-b')+T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+4.2),'Leave a '+inch(COIL)+' coil at the panel','lab-b','end');
      b+=cable(P.c1,'yellow')+cable(P.c1b,'yellow')+cable(P.c2,'yellow');
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=T(X(0)-4,Y(BOX_H+4.2),'East 1','lab-b','end')+T(X(E2.start),Y(BOX_H+4.2),'East 2','lab-b')+T(X(FR.start)+10,Y(FRIDGE_H-1.4),'Fridge outlet','lab-b','start');
      b+=badge(X(DROP1),Y(48.5),'1')+badge(X(DROP2),Y(41),'3')+badge(X(62),Y(RUNS.start2),'3');
      t+=T(X(E2.start+1.2),Y(30.4),'1 · second cable','lab-b','end');
      const ny=Y(0)+22;
      b+=cable([[X(S0)+4,ny-5],[X(S0)+34,ny-5]],'yellow');t+=T(X(S0)+42,ny,'All three cables: '+f.word(1),'lab-b','start');
      return draw(ny+10,'Fridge wall, face on: the cables for circuits 1 and 3 from the panel to the boxes',b+t);};
    const cue2='You’re facing the fridge wall. The SE corner is on your right.';
    return sheet('g-go2-boxes',
      opener(2,'Fridge wall: two outlets and the fridge outlet','You’re facing the fridge wall. The SE corner is on your right; the panel is behind this wall on the dining side.',[T_NOTE],panelMini([1,3],{1:'East 1, East 2',3:'Fridge outlet'}),'The breakers for this part: 1 (Counter #1) and 3 (the fridge).')+
      action(2,1,'Mark the boxes.','Sources: goes.js FIELD East 1, East 2, Counter outlet height, Fridge outlet; OWNER Outlet on the north (entry) wall; plan data E1, E2, REF-1.',
        ['Measure along the wall from the SE corner.',
         '<b>East 1</b>: '+fin(E1.start)+' in from the corner, center '+fin(BOX_H)+' in above the floor, sideways. <b>East 2</b>: '+fin(E2.start)+' in, same height, sideways.',
         '<b>Fridge outlet</b>: start at '+fin(FR.start)+' in from the corner (near the left, north edge of the fridge space), center '+fin(FRIDGE_H)+' in above the floor, upright in a flush box.',
         call([
           '<b>East 1 and East 2</b>: East 1 '+span(E1.min,E1.max)+' in from the corner, and East 1 plus South 1 no more than 48 in around the corner; East 2 '+span(E2.min,E2.max)+' in, within 48 in of East 1. Limit: every counter point within 24 in of an outlet up to the fridge space at '+fin(f.fridge.start_in)+' in, out of the strip behind the panel. Start: '+fin(E1.start)+' in and '+fin(E2.start)+' in. Settles: Electrician, within the range.',
           '<b>Counter height, all six</b>: center '+span(CH.min,CH.max)+' in above the actual counter ('+span(COUNTER+CH.min,COUNTER+CH.max)+' in up on a '+fin(COUNTER)+' in counter). Limit: box no more than '+fin(CH.codeMax)+' in above the counter, plate clear of backsplash or tile edge; measure from the actual counter if not '+fin(COUNTER)+' in. Start: '+fin(CH.start)+' in above the counter ('+fin(BOX_H)+' in up). Settles: Electrician; one height for all six.',
           '<b>Fridge outlet</b>: '+span(FR.min,FR.max)+' in from the corner; height fixed at '+fin(FRIDGE_H)+' in up. Limit: near the north edge for reach; fridge manual asks for its own grounded outlet, no extension cord, 2 in back gap. Start: '+fin(FR.start)+' in, '+fin(FRIDGE_H)+' in up. Settles: Electrician along the wall; height is set.'
         ]),
         ask('before marking the entry (north) wall: add one outlet midway on that wall, or none where fixed cabinets cover it? A yes adds one box and a short cable on circuit 1 or 2.'),
         withWhat('tape measure, level or laser, marker, two deep 1-gang plastic new-work boxes (East 1, East 2), one regular flush 1-gang plastic new-work box (fridge).')],
        cue2,mark(),'Light band: where each box can move within its limits.'))+
    sheet('g-go2-holes',
      action(2,2,'Drill the holes.','Sources: goes.js FIELD Runs for circuits 1 and 3; plan data east exclusion zone.',
        ['<b>Circuit 1</b> runs at '+fin(RUNS.start1)+' in, <b>circuit 3</b> at '+fin(RUNS.start2)+' in, behind the base cabinets.',
         'Skip the strip behind the panel ('+span(f.strip.s_from_se_start_in,f.strip.s_from_se_end_in)+' in from the corner, '+fin(f.strip.aff_bottom_in)+' in and up) and stay '+fin(ROW.clear)+' in clear of the sink-wall row at '+fin(ROW.start)+' in.',
         call(['<b>Runs for circuits 1 and 3</b>: '+span(RUNS.min,RUNS.max)+' in above the floor, each in its own level holes behind the base cabinets. Limit: at least '+fin(RUNS.clear)+' in from the '+fin(ROW.start)+' in sink-wall row, out of the strip behind the panel ('+fin(RUNS.strip)+' in and up), and a steel nail plate wherever a hole is close to a stud face. Start: circuit 1 at '+fin(RUNS.start1)+' in, circuit 3 at '+fin(RUNS.start2)+' in. Settles: Electrician, within the range.']),
         withWhat('3/4 in to 1 in hole size, 1/16 in steel nail plates (at close holes and behind cabinet rails).')],
        cue2,drill(),'Dotted lines: where the holes go.')+
      action(2,3,'Pull the cables (yellow 12/2).','Sources: plan data routes 1 and 3; goes.js builderFridge.',
        ['<b>Circuit 1</b> '+f.pill(1)+': panel bottom to East 1, then a second cable East 1 to East 2.',
         '<b>Circuit 3</b> '+f.pill(3)+': panel bottom to the fridge box, dropping from its '+fin(RUNS.start2)+' in run to '+fin(FRIDGE_H)+' in.',
         'Fasten with staples within '+fin(STAPLE)+' in of each 1-gang box and every 4 ½ ft. Leave a '+fin(COIL)+' in coil at the panel and label both ends.',
         withWhat('yellow 12/2, plastic snap-in connectors, insulated staples, labels.')],
        cue2,pull(),'The number on each cable is its circuit.')+
      checkBar(2,4,'Boxes level and at one height, fronts set for the finish, nail plates and staples on, '+fin(COIL)+' in coil at the panel, labels on both ends.'));
  }

  /* =============================== Part 3 · Sink wall =============================== */
  function part3(d){
    const f=facts(d),C0=f.counter,H1=f.dev('S1').aff_in,HS=f.dev('DW-GD').aff_in;
    const cue3='You’re facing the sink wall. The SE corner is on your left.';
    const sFrame=(hmax,opt={})=>{
      const Wl=wall({k:4,s0:0,s1:82,hmax,dir:'ltr',ox:16,oy:30});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of f.sCab){if(c.start_in>=82)continue;b+=R(c.start_in,Math.min(c.end_in,82),0,C0,c.id==='cab-s-dw'?'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"':'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');}
      b+=line(X(0),Y(C0),X(82),Y(C0),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.win.start_in,82,f.win.sill_aff_in,hmax,'fill="#e3eef2" stroke="#8fb6c6" stroke-width="1.4"');
      if(opt.pipe)b+=path([[X(f.pipe.station_in),Y(hmax)],[X(f.pipe.station_in),Y(f.pipe.run_aff_in)],[X(f.pipe.run_end_in),Y(f.pipe.run_aff_in)]],'stroke="#b8642f" stroke-width="3" stroke-dasharray="8 5"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),20,'SE corner','lab-b','start')+T(X(82),20,'west','ctx','end');
      t+=T(X((f.win.start_in+82)/2),Y(hmax)+20,'window','ctx')+(opt.dw===false?'':T(X(58),Y(opt.dwY||6),'dishwasher','ctx'));
      return {...Wl,b,t};
    };
    const corner=()=>{
      const k=9.0,OX=302,OY=226,X=x=>OX-x*k,Y=y=>OY-y*k,bx=(x0,x1,y0,y1,a)=>rect(X(x1),Y(y1),(x1-x0)*k,(y1-y0)*k,a);
      const wood='fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"',IN=5,px=IN+f.pipe.station_in;
      let b='',t='';
      b+=bx(0,30,0,1,'fill="#d8e2df" stroke="#69817b"')+bx(0,1,1,19,'fill="#d8e2df" stroke="#69817b"');
      b+=bx(1,3,1,5,wood)+bx(3,5,1,5,wood)+bx(1,5,5,7,wood)+bx(17,19,1,5,wood)+bx(1,5,17,19,wood);
      b+=line(X(IN),Y(IN),X(30),Y(IN),'stroke="#69817b" stroke-width="1.4"')+line(X(IN),Y(IN),X(IN),Y(19),'stroke="#69817b" stroke-width="1.4"');
      b+=path([[X(3),Y(19)],[X(3),Y(3)],[X(30),Y(3)]],'stroke="#0c6862" stroke-width="6" stroke-linejoin="round"');
      b+='<circle cx="'+X(3)+'" cy="'+Y(3)+'" r="13" fill="none" stroke="#a84519" stroke-width="2.6"/>';
      b+=line(X(IN)-14,Y(14),X(IN)-14,Y(8.2),ARROW)+line(X(14),Y(IN)-14,X(8.2),Y(IN)-14,ARROW);
      b+='<circle cx="'+X(px)+'" cy="'+Y(6.1)+'" r="9" fill="#e9b28f" stroke="#8a4a1f" stroke-width="2"/>';
      t+=T(18,28,'Row at '+inch(ROW.start)+' up','big','start');
      t+=T(X(3),Y(19)-10,'fridge wall','ctx','middle');
      t+=T(X(IN)-10,Y(16.8),'2A, 4 and 5','lab-b','end')+T(X(IN)-10,Y(15),'from the panel bay','lab','end');
      t+=T(X(IN)-24,Y(12)+4,'drill from','lab','end')+T(X(IN)-24,Y(10.2)+4,'this bay','lab','end');
      t+=T(X(IN)-24,Y(IN)-26,'drill from this bay','lab','end');
      t+=T(X(px)+14,Y(6.1)+5,'pipe','warn','start');
      t+=T(X(0)+6+ESX(-4),Y(3)-2,'holes','lab-b','start')+T(X(0)+6+ESX(-4),Y(3)+16,'meet','lab-b','start');
      t+=T(14,Y(0)+20,'outside','ctx','start')+T(X(16),Y(0)+20,'sink wall','ctx','middle');
      const dy=Y(0)+36;
      b+=line(X(px),Y(6.1)+10,X(px),dy+6,'stroke="#8a4a1f" stroke-width="1" stroke-dasharray="3 3"')+line(X(IN),Y(IN),X(IN),dy+6,'stroke="#35524d" stroke-width="1" stroke-dasharray="3 3"');
      b+=line(X(px),dy,X(IN),dy,DIM);
      t+=T((X(px)+X(IN))/2,dy+20,'pipe about '+inch(f.pipe.station_in)+' from the corner','lab-b','middle');
      return draw(dy+28,'The SE corner from above at the drilled row, equal scale: two holes, one from each wall, meet in the corner wood; the pipe about 20 inches along the sink wall',b+t);
    };
    const mark=()=>{const F=sFrame(60,{pipe:true,dwY:25.5}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(S1.min,S1.max,H1,2.25)+F.band(S2.min,S2.max,H1,2.25)+F.band(SK.min,SK.max,HS,3);
      b+=line(X(S1.start),Y(H1),X(S2.start),Y(H1),'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      t+=T(X(S1.start),Y(H1+4.2),'South 1','lab-b')+T(X(S2.start),Y(H1+4.2),'South 2','lab-b');
      t+=T(X((S1.min+S1.max)/2),Y(H1+9.4),span(S1.min,S1.max)+'″','lab')+T(X((S2.min+S2.max)/2),Y(H1+9.4),span(S2.min,S2.max)+'″','lab');
      t+=T(X(SK.min)-4,Y(HS)+5,'Under-sink box','lab-b','end')+T(X((SK.min+SK.max)/2),Y(HS-3)+17,span(SK.min,SK.max)+'″','lab');
      b+=F.vdim(23,0,H1);t+=T(X(23)+6,Y(30.5),inch(H1),'big','start');
      b+=F.vdim(70,0,HS)+line(X(70),Y(HS),X(SK.start-2.25),Y(HS),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');t+=T(X(70)-6,Y(2),inch(HS),'big','end');
      t+=T(X(f.pipe.station_in)-4,Y(55),'pipe','warn','end');
      const tp=F.tape(Y(0)+28,[{s:S1.start,text:inch(S1.start)},{s:S2.start,text:inch(S2.start)},{s:SK.start,text:inch(SK.start)}],'along the wall from the SE corner');
      return draw(Y(0)+66,'Sink wall, face on, SE corner on the left: where to mark South 1, South 2 and the under-sink box',b+tp.b+t+tp.t);};
    const drill=()=>{const F=sFrame(48,{pipe:true}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.box(S1.start,H1,true,'#c9d3d1')+F.box(S2.start,H1,true,'#c9d3d1')+F.box(SK.start,HS,false,'#c9d3d1',4.5);
      b+=holes(X(0),Y(ROW.start),X(SK.start),Y(ROW.start));
      t+=T(X(44),Y(ROW.start)-10,inch(ROW.start)+' up','big')+T(X(44),Y(ROW.start)-36,'cable A, 4 and 5','lab-b');
      t+=T(X(f.pipe.station_in+4),Y(f.pipe.run_aff_in-4.5),'pipe: keep clear','warn','start');
      return draw(Y(0)+12,'Sink wall, face on: the one row of holes at 30 inches for cable A, 4 and 5',b+t);};
    const L3=34.5,L4=28.5,L5=25;
    const lines=F=>{const {X,Y}=F;return {
      a:[[X(0),Y(L3)],[X(S1.start-2.1),Y(L3)],[X(S1.start-2.1),Y(H1-1.4)]],
      a2:[[X(S1.start+2.1),Y(H1-1.4)],[X(S1.start+2.1),Y(L3)],[X(S2.start),Y(L3)],[X(S2.start),Y(H1-1.4)]],
      c4:[[X(0),Y(L4)],[X(SK.start-1.2),Y(L4)],[X(SK.start-1.2),Y(HS+2.25)]],
      c5:[[X(0),Y(L5)],[X(SK.start+1.2),Y(L5)],[X(SK.start+1.2),Y(HS+2.25)]]};};
    const pull=()=>{const F=sFrame(50),{X,Y}=F,P=lines(F);let b=F.b,t=F.t;
      b+=cable(P.a,'yellow',6)+cable(P.a2,'yellow',6)+cable(P.c4,'yellow',6)+cable(P.c5,'white',6);
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      b+=badge(X(11),Y(L3),'2A')+badge(X(58),Y(L4),'4')+badge(X(66),Y(L5),'5');
      t+=T(X(S1.start),Y(H1+4.2),'South 1','lab-b')+T(X(S2.start),Y(H1+4.2),'South 2','lab-b')+T(X(SK.start-3),Y(HS)+5,'under-sink box','lab-b','end');
      t+=T(X(45),Y(L3-3.4),'2A · second cable','lab-b');
      const ny=Y(0)+24;
      b+=cable([[X(0)+4,ny-5],[X(0)+34,ny-5]],'yellow',6);t+=T(X(0)+42,ny,'2A and 4: '+f.word(2),'lab-b','start');
      b+=cable([[X(0)+4,ny+19],[X(0)+34,ny+19]],'white',6);t+=T(X(0)+42,ny+24,'5: '+f.word(5),'lab-b','start');
      return draw(ny+32,'Sink wall, face on: cable A to South 1 and on to South 2; circuits 4 and 5 down into the under-sink box',b+t);};
    const chk=()=>{const F=sFrame(50,{dw:false}),{X,Y}=F,P=lines(F);let b=F.b,t=F.t;
      for(const p of [P.a,P.a2,P.c4,P.c5])b+=cable(p,'grey');
      b+=line(X(S1.start),Y(H1),X(S2.start),Y(H1),'stroke="#0c6862" stroke-width="1.8" stroke-dasharray="6 4"');
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      t+=check(X(4),Y(H1+3.4),'one height with East 1, 2','start');
      t+=check(X(4),Y(21),'loose around the corner','start');
      t+=check(X(82),Y(5),'labels on both ends','end');
      return draw(Y(0)+12,'Sink wall, face on: what to check before moving on',b+t);};
    return sheet('g-go3-plan',
      opener(3,'Sink wall: through the corner, two outlets and the under-sink box',cue3,[T_NOTE],panelMini([2,4,5],{2:'Cable A',4:'Dishwasher',5:'Disposal'}),'The breakers for this part: 2 (Counter #2, cable A), 4 and 5.')+
      action(3,1,'Drill through the SE corner.','Sources: electrical/SPEC corner-joist drilling; goes.js FIELD Drilled row height and Through the corner framing.',
        ['<b>Cable A</b> of circuit 2, <b>4</b> and <b>5</b> are the only cables through the corner. One row at '+fin(ROW.start)+' in, from the panel bay along the fridge wall, through the corner framing, onto the sink wall. Stay '+fin(ROW.clear)+' in clear of the Part 2 holes.',
         'Find the pipe about '+fin(f.pipe.station_in)+' in along the sink wall first; treat a pipe you can’t name as gas. Don’t cut a brace, and don’t let the bit come out through the siding: this is an outside wall.',
         call(['<b>Through the corner framing</b>: two holes, one from each wall, meeting in the corner wood on the '+span(ROW.min,ROW.max)+' in row. Limit: clear of every pipe, corner brace and exterior siding. Start: two holes at '+fin(ROW.start)+' in up. Settles: Electrician; if it cannot be drilled, stop and the owner decides.']),
         ask('before trying another way if the corner can’t be drilled.'),
         withWhat('3/4 in to 1 in hole size, flashlight, small mirror, 1/16 in steel nail plates, fire caulk, eye protection.')],
        'From above, at the row. The fridge wall is on the right.',corner(),'Two holes meet in the corner wood.'))+
    sheet('g-go3-boxes',
      action(3,2,'Mark the boxes.','Sources: goes.js FIELD South 1, South 2, Sink wall outlet height, Under-sink box; plan data S1, S2, DW-GD.',
        ['Measure along the wall from the SE corner, around the pipe.',
         '<b>South 1</b>: '+fin(S1.start)+' in, center '+fin(H1)+' in above the floor, sideways. <b>South 2</b>: '+fin(S2.start)+' in, same height, sideways, both on new blocking in the cover wall.',
         '<b>Under-sink box</b>: '+fin(SK.start)+' in, center '+fin(HS)+' in above the floor, inside the sink base, east of the drain. Never behind the dishwasher.',
         call([
           '<b>South 1 and South 2</b>: South 1 '+span(S1.min,S1.max)+' in, South 2 '+span(S2.min,S2.max)+' in from the corner; center '+span(CH.min,CH.max)+' in above the counter (match Part 2). Limit: every counter point within 24 in of an outlet around the corner and up to the sink edge at 72 in, box within '+fin(CH.codeMax)+' in above the counter; if South 1 moves, recheck East 1 (East 1 plus South 1 no more than 48 in). Start: '+fin(S1.start)+' in and '+fin(S2.start)+' in, '+fin(H1)+' in up. Settles: Electrician, within the range.',
           '<b>Under-sink box</b>: '+span(SK.min,SK.max)+' in from the corner, center '+span(SK.hmin,SK.hmax)+' in up. Limit: inside the 72–102 in sink base, east of the drain, never behind the dishwasher, where both cords reach. Start: '+fin(SK.start)+' in, '+fin(HS)+' in up. Settles: Electrician, within the range.'
         ]),
         withWhat('tape measure, level or laser, two deep 1-gang plastic new-work boxes (South 1, South 2), one deep 2-gang plastic new-work box (under sink), 2×4 blocking.')],
        cue3,mark(),'Light band: where each box can move within its limits.')+
      action(3,3,'Drill the row.','Sources: goes.js FIELD Drilled row height (28 to 32, start 30).',
        ['One row at '+fin(ROW.start)+' in carries cable A, 4 and 5, from the corner to the sink base, behind the base cabinets. Keep the holes clear of the pipe, and fire caulk any hole through fire blocking.',
         call(['<b>Drilled row height</b>: '+span(ROW.min,ROW.max)+' in up, one level line for cable A, 4 and 5. Limit: below the outlets, clear of the pipe at about '+fin(f.pipe.station_in)+' in, at least '+fin(ROW.clear)+' in from Part 2 holes, and a steel nail plate wherever a hole is close to a stud face. Start: '+fin(ROW.start)+' in. Settles: Electrician, within the range.']),
         withWhat('1 in hole size, 1/16 in steel nail plates (at close holes and behind cabinet rails), fire caulk.')],
        cue3,drill(),'Dotted line: where the holes go.'))+
    sheet('g-go3-pull',
      action(3,4,'Pull the cables (yellow 12/2, white 14/2).','Sources: plan data routes 2, 4, 5; goes.js builderSouth.',
        ['<b>Cable A</b> '+f.pill(2)+': panel bottom, through the corner, to South 1, then a second cable South 1 to South 2.',
         '<b>Circuit 4</b> '+f.pill(4)+' and <b>circuit 5</b> '+f.pill(5)+': panel bottom, through the corner, down into the under-sink box, 4 on the left, 5 on the right (circuit 5 goes in either way while the disposal choice is open).',
         'Three cables per hole, no foam. Fasten with staples, leave a '+fin(COIL)+' in coil at the panel and label both ends.',
         withWhat('yellow 12/2 (cable A, circuit 4), white 14/2 (circuit 5), plastic snap-in connectors, insulated staples, pull string, labels.')],
        cue3,pull(),'The number on each cable is its circuit.')+
      action(3,5,'Check before moving on.','No new numbers.',
        ['South 1 and South 2 level at the Part 2 height; East 1 plus South 1 no more than 48 in; fronts set for the finish; nail plates and staples on; each cable loose around the corner; labels on both ends.'],
        cue3,chk(),''));
  }

  /* =============================== Part 4 · Range wall =============================== */
  function part4(d){
    const f=facts(d),C0=f.counter,HW=f.dev('W1').aff_in,A=f.A,hc=f.hood;
    const HB=f.dev('HD-1'),CAB=f.dev('RG-CAB');
    const cue4='You’re facing the range wall. The south step is on your left.';
    const rFrame=(k,hmax,opt={})=>{
      const Wl=wall({k,s0:0,s1:A,hmax,dir:'ltr',ox:(VW-A*k)/2,oy:30});const {X,Y,R}=Wl;
      let b=Wl.base;
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=line(X(0),Y(C0),X(f.wLeft.end_in),Y(C0),'stroke="#7b918c" stroke-width="2"')+line(X(f.wRight.start_in),Y(C0),X(A),Y(C0),'stroke="#7b918c" stroke-width="2"');
      if(hmax>70){const cb=67.5,ct=hc.hood_canopy_top_at_67_5_aff_in,sw=hc.chimney_shroud_clear_w_in;
        b+=R(f.range.start_in,f.range.end_in,cb,ct,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4"')+R(hc.center_from_south_step_in-sw/2,hc.center_from_south_step_in+sw/2,ct,hmax,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="5 3"');}
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),20,'South step','lab-b','start')+T(X(A),20,'north','ctx','end')+(opt.rangeLabel===false?'':T(X(28),Y(28),'range','ctx'));
      if(hmax>70&&opt.hoodLabel!==false)t+=T(X(f.range.start_in)+4,Y(70.4),'hood','ctx','start');
      return {...Wl,b,t};
    };
    const markCounter=()=>{const F=rFrame(4.3,58),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(W1.min,W1.max,HW,2.25)+F.band(W2.min,W2.max,HW,2.25);
      b+=line(X(W1.start),Y(HW),X(W2.start),Y(HW),'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=F.box(W1.start,HW,true)+F.box(W2.start,HW,true);
      t+=T(X(W1.start),Y(HW+4.2),'West 1','lab-b')+T(X(W2.start),Y(HW+4.2),'West 2','lab-b');
      t+=T(X((W1.min+W1.max)/2),Y(HW-6.4),span(W1.min,W1.max)+'″','lab')+T(X((W2.min+W2.max)/2),Y(HW-6.4),span(W2.min,W2.max)+'″','lab');
      b+=F.vdim(16,0,HW);t+=T(X(16)+6,Y(16),inch(HW),'big','start');
      const tp=F.tape(Y(0)+28,[{s:W1.start,text:inch(W1.start)},{s:W2.start,text:inch(W2.start)}],'north from the south step');
      return draw(Y(0)+66,'Range wall, face on, south step on the left: where to mark West 1 and West 2',b+tp.b+t+tp.t);};
    const markBack=()=>{const F=rFrame(3.15,90),{X,Y}=F;let b=F.b,t=F.t;const sw=hc.chimney_shroud_clear_w_in;
      b+=F.band(RC.min,RC.max,(RC.hmin+RC.hmax)/2,(RC.hmax-RC.hmin)/2+2.25);
      b+=F.R(f.range.start_in,f.range.end_in,0,CORD_BAND,'fill="#f3e9c8" stroke="#9a7b3c" stroke-width="1" stroke-dasharray="3 2"');
      b+=path([[X(f.range.start_in+3),Y(2.2)],[X(f.wRight.start_in+0.75),Y(2.2)],[X(CAB.station_in),Y(CAB.aff_in-2.25)]],'stroke="#7a5a2a" stroke-width="2.4" stroke-dasharray="2 4"');
      b+=conduit([[X(COND.at),Y(90)],[X(COND.at),Y(COND.up+2)]]);
      b+=F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=T(X((RC.min+RC.max)/2),Y(RC.hmax+9.8),'outlet for','lab-b')+T(X((RC.min+RC.max)/2),Y(RC.hmax+4.2),'the range','lab-b');
      b+=F.vdim(A+3.2,0,CAB.aff_in);t+=T(X(A+3.2)+5,Y(6),inch(CAB.aff_in),'big','start');
      t+=T(X(1),Y(6.5),'range cord, 4 ft','lab','start');
      t+=T(X(COND.at)-6,Y(14),'future box','lab','end');
      t+=T(X(hc.center_from_south_step_in-sw/2)-4,Y(88.4),'hood box:','lab-b','end')+T(X(hc.center_from_south_step_in-sw/2)-4,Y(83.2),'leave it','lab-b','end');
      t+=T(X(COND.at)+8,Y(58),'empty','lab','start')+T(X(COND.at)+8,Y(53),'conduit','lab','start');
      const tp=F.tape(Y(0)+28,[{s:CAB.station_in,text:inch(CAB.station_in)}],'north from the south step');
      return draw(Y(0)+64,'Range wall, face on: the range outlet in the right base, where the range cord comes in, the hood box and the future range box',b+tp.b+t+tp.t);};
    const attic=()=>{const P=plan(f,{k:1.95,oy:26});let b=P.b,t=P.t;const {X,Y}=P;
      const px=P.W-4,py=P.H-f.bay,wx=P.W-P.N+4,ry=s=>P.A-s,mid=ry(33.25);
      b+=path([[X(px),Y(py)],[X(wx),Y(py)],[X(wx),Y(mid)]],'stroke="#98a8a4" stroke-width="2.4" stroke-dasharray="7 5"');
      b+=cable([[X(px),Y(py)],[X(wx),Y(mid)]],'grey');
      b+=path([[X(px),Y(py)],[X(wx),Y(mid)]],'stroke="#0c6862" stroke-width="7"');
      for(const [s,n] of [[f.dev('W1').station_in,'2B'],[HB.station_in,'7'],[CAB.station_in,'6']]){b+=path([[X(wx),Y(mid)],[X(wx),Y(ry(s))],[X(P.W-P.N),Y(ry(s))]],'stroke="#0c6862" stroke-width="3"');b+=sq(X(P.W-P.N),Y(ry(s)));}
      b+=badge(X(wx)+22,Y(ry(f.dev('W1').station_in)),'2B')+badge(X(wx)+22,Y(ry(HB.station_in))+14,'7')+badge(X(wx)+22,Y(ry(CAB.station_in))-12,'6');
      b+=sq(X(px),Y(py),'#a84519',12);
      t+=T(X(px)-6,Y(py)+24,'above the panel','lab-b','end');
      t+=T(X(105),Y(52)-18,'2B, 6 and 7','lab-b','middle')+T(X(105),Y(52),'as one bundle','lab-b','middle');
      t+=T(X(P.W/2),Y(P.H)+20,'no attic box, no splice','warn');
      return draw(Y(P.H)+30,'The attic from above, north up: cable B, 6 and 7 from above the panel to the range wall as one bundle',b+t);};
    const runs=()=>{const F=rFrame(3.15,90,{hoodLabel:false}),{X,Y,R}=F;let b=F.b,t=F.t;
      b+=R(f.range.start_in,f.range.end_in,CUTB.block,86,'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.4"');
      b+=F.box(W1.start,HW,true,'#c9d3d1')+F.box(W2.start,HW,true,'#c9d3d1')+F.box(CAB.station_in,CAB.aff_in,false,'#c9d3d1');
      b+=holes(X(W1.start),Y(CUTB.start),X(W2.start),Y(CUTB.start));
      t+=T(X(33),Y(CUTB.block+6),'skip: hood blocking,','warn')+T(X(33),Y(CUTB.block+1.6),inch(CUTB.block)+' and up','warn');
      t+=T(X(33),Y(CUTB.start)-10,inch(CUTB.start)+' up','big')+T(X(33),Y(CUTB.start)+22,'cable B','lab-b');
      return draw(Y(0)+12,'Range wall, face on: the level run for cable B at 44 inches, below the hood blocking',b+t);};
    const pts=F=>{const {X,Y}=F,top=96;return {
      b1:[[X(W1.start-1.6),Y(top)],[X(W1.start-1.6),Y(HW+1.4)]],
      b2:[[X(W1.start+2.25),Y(HW)],[X(W2.start-2.25),Y(HW)]],
      c6:[[X(CAB.station_in),Y(top)],[X(CAB.station_in),Y(CAB.aff_in+2.25)]],
      c7:[[X(HB.station_in),Y(top)],[X(HB.station_in),Y(HB.aff_in+1.4)]],
      em:[[X(COND.at),Y(top)],[X(COND.at),Y(COND.up+2)]]};};
    const pull=()=>{const F=rFrame(3.05,96),{X,Y}=F,P=pts(F);let b=F.b,t=F.t;
      b+=conduit(P.em);
      b+=cable(P.b1,'yellow',6)+cable(P.b2,'yellow',6)+cable(P.c6,'white',6)+cable(P.c7,'white',6);
      b+=F.box(W1.start,HW,true)+F.box(W2.start,HW,true)+F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      b+=badge(X(W1.start-1.6),Y(70),'2B')+badge(X(CAB.station_in),Y(70),'6')+badge(X(HB.station_in),Y(91),'7');
      t+=T(X(24),Y(HW)-8,'2B · second cable','lab-b');
      t+=T(X(COND.at)-6,Y(56),'empty','lab','end')+T(X(COND.at)-6,Y(50.2),'conduit','lab','end');
      t+=T(X(A)+6,Y(93),'from the','ctx','start')+T(X(A)+6,Y(88),'attic','ctx','start');
      return draw(Y(0)+12,'Range wall, face on: cable B, 6 and 7 from the attic to their boxes, and the empty conduit',b+t);};
    return sheet('g-go4-plan',
      opener(4,'Range wall: across the attic, the boxes and the hood',cue4,[T_NOTE],panelMini([2,6,7],{2:'Cable B',6:'Range',7:'Hood'}),'The breakers for this part: 2 (Counter #2, cable B), 6 and 7.')+
      action(4,1,'Mark the counter boxes.','Sources: goes.js FIELD West 1 and West 2 positions; OWNER Outlet on the step wall; plan data W1, W2.',
        ['Measure north from the south step.',
         '<b>West 1</b>: '+fin(W1.start)+' in, center '+fin(HW)+' in above the floor, sideways. <b>West 2</b>: '+fin(W2.start)+' in, same height, sideways. Set both boxes out so their fronts finish flush with the tile.',
         call(['<b>West 1 and West 2</b>: West 1 '+span(W1.min,W1.max)+' in (over the left base), West 2 '+span(W2.min,W2.max)+' in (over the right base); center '+span(CH.min,CH.max)+' in above the actual counter (match Part 2). Limit: each 18 in counter piece needs an outlet, every point within 24 in, box within '+fin(CH.codeMax)+' in above the counter, clear of the range sides. Start: '+fin(W1.start)+' in and '+fin(W2.start)+' in, '+fin(HW)+' in up. Settles: Electrician, within the range.']),
         ask('before marking the step wall: add one outlet near the step corner, or none where fixed cabinets cover it? A yes adds one box and a short cable on circuit 1 or 2.'),
         withWhat('tape measure, level or laser, two deep 1-gang plastic new-work boxes (set out for 1/2 in backer and tile).')],
        cue4,markCounter(),'Light band: where each box can move within its limits.'))+
    sheet('g-go4-boxes',
      action(4,2,'Mark the range outlet and the boxes behind the range.','Sources: goes.js FIELD Range outlet, in the right base (50 to 64, 12 to 20 up, clear of drawer slides) and Range-wall conduit and covered box (clear of gas outlet); plan data RG-CAB, HD-1.',
        ['<b>Range outlet</b>: '+fin(CAB.station_in)+' in, on the back wall of the right base, center '+fin(CAB.aff_in)+' in up. The range plugs in here: its 4 ft cord enters the right base low on its side. No outlet behind the range.',
         '<b>Hood box</b>: already in; leave it. <b>Future range box</b>: a covered metal box about '+fin(COND.at)+' in, '+fin(COND.up)+' in up, on an empty 1 in conduit from the attic.',
         call([
           '<b>Range outlet, right base</b>: '+span(RC.min,RC.max)+' in north of the step, center '+span(RC.hmin,RC.hmax)+' in up, clear of the drawer slides and reachable with the door open. Limit: left base holds the gas; the range’s 4 ft cord leaves along the floor band and enters the right base low on its side. Start: '+fin(CAB.station_in)+' in, '+fin(CAB.aff_in)+' in up. Settles: Electrician, within the range.',
           '<b>Future range conduit and box</b>: empty 1 in EMT down to a covered metal box in the north half of the range space, low, clear of the gas outlet. Limit: future range wires pull later as stranded wire in conduit all the way. Start: about '+fin(COND.at)+' in, '+fin(COND.up)+' in up, pull string inside. Settles: Electrician.'
         ]),
         withWhat('tape measure, one deep 1-gang plastic new-work box (range outlet), 1 in EMT with connectors and straps, one covered metal box, pull string.')],
        cue4,markBack(),'Grey: the hood box that is already in. Dotted: the range cord.')+
      action(4,3,'Cross the attic with the bundle.','Sources: electrical/SPEC attic runs; goes.js FIELD Attic path for the bundle.',
        ['Cable B, 6 and 7 go up together through one hole in the top plate above the panel, cross the attic as one bundle and drop into the range wall: 2B over the left base, 7 inside the chimney cover to the hood box, 6 over the right base. No attic box, no splice, nothing into the roof deck; fire caulk in the top plate hole.',
         call(['<b>Attic path for the bundle</b>: drilled diagonal through joists where shorter, or along the joists. Limit: joist holes at least 2 in from top and bottom, no wider than a third of the joist depth, away from where joists rest on walls; unbroken cables with no attic box. Start: diagonal on a marked straight line. Settles: Electrician.']),
         withWhat(HOLE_BUNDLE+' hole size (for the 3-cable bundle), chalk line, insulated staples, fire caulk, 1×2 wood guard strips within 6 ft of hatch or walkway.')],
        'The attic from above, north up. The fridge wall is on the right.',attic(),'Solid: the diagonal. Dashed: along the joists.'))+
    sheet('g-go4-runs',
      action(4,4,'Drill the level run.','Sources: goes.js FIELD Cable B cut-over (40 to 48, start 44, below hood blocking at 68, clear of gas outlet).',
        ['<b>Cable B</b>: level at '+fin(CUTB.start)+' in behind the range, from West 1 to West 2. Skip the hood blocking ('+fin(CUTB.block)+' in and up) and find the gas pipe first.',
         call(['<b>Cable B cut-over</b>: '+span(CUTB.min,CUTB.max)+' in up, level behind the range. Limit: below the hood blocking ('+fin(CUTB.block)+' in and up), clear of the gas outlet, and a steel nail plate wherever a hole is close to a stud face or behind tile backer. Start: '+fin(CUTB.start)+' in. Settles: Electrician, within the range.']),
         withWhat(HOLE_ONE+' hole size, 1/16 in steel nail plates (behind tile backer and cabinet rails).')],
        cue4,runs(),'Dotted line: where the holes go.')+
      action(4,5,'Pull the cables (yellow 12/2, white 14/2).','Sources: plan data routes 2, 6, 7; goes.js builderWest.',
        ['<b>Cable B</b> '+f.pill(2)+': down into West 1, then a second cable level at '+fin(CUTB.start)+' in to West 2.',
         '<b>Circuit 6</b> '+f.pill(6)+': down into the range outlet box in the right base. <b>Circuit 7</b> '+f.pill(7)+': down inside the chimney cover to the hood box.',
         'Run the empty 1 in conduit down to the future range box with a pull string, staple the cables, leave a '+fin(COIL)+' in coil at the panel and label both ends.',
         withWhat('yellow 12/2 (cable B), white 14/2 (circuits 6, 7), 3-cable panel connector, plastic snap-in connectors, insulated staples, pull string, labels.')],
        cue4,pull(),'The number on each cable is its circuit.')+
      checkBar(4,6,'Boxes at their marks; the range outlet low in the right base, clear of the drawer slides; future box clear of the gas outlet; nail plates and fire caulk in place; conduit empty with a pull string; labels on both ends.'));
  }

  /* =============================== Part 5 · Kitchen lights =============================== */
  function part5(d){
    const f=facts(d),sw=f.dev('SW-ENTRY'),lm=f.dev('L1-MAIN'),pd=f.dev('T1-T2-T3');
    const SINK=pd.stations_from_se_in[0],OUT=pd.offset_from_south_wall_in,ceil=f.ceil;
    const st=f.strip,pc=f.bay,canTop=st.aff_top_in;
    const cue5='You’re facing the entry wall. The NE corner is on your right.';
    const cueE='You’re facing the fridge wall. The SE corner is on your right.';
    const atticBox=()=>{
      const AT=80,Wl=wall({k:3.4,s0:0,s1:46,hmin:50,hmax:ceil,dir:'rtl',ox:66,oy:30+AT});const {X,Y,R}=Wl;
      let b=Wl.base,t='';const top=Y(ceil),deck=top-AT+8,by=top-28;
      b+=rect(X(46),deck,X(0)-X(46),top-deck,'fill="#f4f1e6"')+line(X(46),deck,X(0)+40,deck,'stroke="#7a5a2a" stroke-width="3"')+line(X(46),top,X(0),top,'stroke="#123f37" stroke-width="2.4"');
      b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,canTop,'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="6 4"');
      b+=line(X(46),Y(50),X(0),Y(50),'stroke="#9fb0ac" stroke-width="1.2" stroke-dasharray="4 4"')+Wl.corner;
      const sqb=(sv,sz,bot,extra)=>rect(X(sv)-sz*1.7,bot-sz*3.4,sz*3.4,sz*3.4,extra);
      for(const [sv,sz,bot] of [[6.5,4.6875,by+8],[20.15,6,by+8],[26.1,4.6875,by+8],[15.6,6,by-15]])b+=sqb(sv,sz,bot,'rx="2" fill="none" stroke="#69817b" stroke-width="1.2" stroke-dasharray="4 3"');
      b+=cable([[X(24.8),Y(canTop)],[X(24.8),by+17],[X(31.3),by+17],[X(31.3),by+8]],'white',6);
      b+=sqb(31.3,4.6875,by+8,'rx="2" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=ring(X(24.8),Y(100),'1');
      t+=T(X(0)+40,deck-7,'roof deck: nothing goes in','warn','end');
      t+=T(X(0)+6,top+16,'ceiling','ctx','start');
      t+=T(X(st.s_from_se_end_in)-6,Y(68),'panel, behind','lab','end')+T(X(st.s_from_se_end_in)-6,Y(63),'this wall','lab','end');
      t+=T(X(24.8)-18,Y(100)+5,'cable 1','lab-b','end');
      t+=T(X(0),Y(50)+18,'SE corner','lab-b','end')+T(X(46),Y(50)+18,'north','ctx','start');
      t+=T(X(46)+4,by-20,'light box','lab-b','start');
      return draw(Y(50)+26,'Fridge wall above the counter, face on, SE corner on the right, with the attic above the ceiling: the attic light box at the north end of the row of boxes above the panel',b+t);
    };
    const entry=()=>{
      const F=wall({k:3.1,s0:0,s1:60,hmax:76,dir:'rtl',ox:70,oy:28}),{X,Y}=F;let b=F.base,t='';
      b+=F.band(LT.entryMin,LT.entryMax,sw.aff_in,3.4)+F.box(sw.station_in,sw.aff_in,false,'#0c6862',4);
      b+=F.floor+F.corner;
      b+=F.vdim(50,0,sw.aff_in);t+=T(X(50)-6,Y(24),inch(sw.aff_in),'big','end');
      t+=T(X(LT.entryMax)-6,Y(sw.aff_in+2.5),'entry box,','lab-b','end')+T(X(LT.entryMax)-6,Y(sw.aff_in-2.5),'two dimmers','lab-b','end');
      t+=T(X((LT.entryMin+LT.entryMax)/2),Y(sw.aff_in-3.4)+17,span(LT.entryMin,LT.entryMax)+'″','lab');
      t+=T(X(0),19,'NE corner','lab-b','end')+T(X(60),19,'west','ctx','start')+T(X(0)+6,Y(56),'hallway','ctx','start');
      const tp=F.tape(Y(0)+26,[{s:sw.station_in,text:inch(sw.station_in)}],'from the NE corner');
      return draw(Y(0)+62,'Entry wall, face on, NE corner on the right: the entry box, 6 inches from the corner and 48 inches up',b+tp.b+t+tp.t);
    };
    const ceilingMarks=()=>{
      const P=plan(f,{k:1.95,oy:26});let b=P.b,t=P.t;const {X,Y}=P;
      const mx=P.W-lm.east_west_x_in,my=P.H-lm.south_north_y_in,px=P.W-SINK,py=P.H-OUT,mv=LT.mainMove;
      b+=rect(X(mx-mv),Y(my-mv),2*mv*P.k,2*mv*P.k,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
      b+=rect(X(px)-6,Y(P.H-LT.pendMax),12,(LT.pendMax-LT.pendMin)*P.k,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
      b+=lamp(X(mx),Y(my))+lamp(X(px),Y(py));
      b+=line(X(mx)+10,Y(my),X(P.W),Y(my),DIM)+line(X(mx),Y(my)+10,X(mx),Y(P.H),DIM);
      t+=T((X(mx)+X(P.W))/2,Y(my)-8,inch(lm.east_west_x_in),'big')+T(X(mx)-8,(Y(my)+Y(P.H))/2+8,inch(lm.south_north_y_in),'big','end');
      t+=T(X(mx),Y(my-mv)-10,'main light','lab-b');
      const dy=Y(P.H)+16;
      b+=line(X(px),Y(py)+9,X(px),dy+5,'stroke="#35524d" stroke-width="1" stroke-dasharray="3 3"')+line(X(px),dy,X(P.W),dy,DIM);
      t+=T((X(px)+X(P.W))/2,dy+22,inch(SINK)+' from the SE corner','lab-b');
      t+=T(X(px)-12,Y(py)+5,inch(OUT)+' out','lab-b','end')+T(X(px),Y(py)-20,'pendant','lab-b');
      return draw(dy+30,'The kitchen from above, north up: the main light 58 inches from the fridge wall and 75 inches from the sink wall; the pendant 87 inches from the SE corner, 13 inches out',b+t);
    };
    const runsPlan=()=>{
      const P=plan(f,{k:1.95,oy:26});let b=P.b,t=P.t;const {X,Y}=P;
      const ax=P.W-5,ay=P.H-pc,ex=P.W-sw.station_in,ey=4,mx=P.W-lm.east_west_x_in,my=P.H-lm.south_north_y_in,px=P.W-SINK,py=P.H-OUT;
      b+=path([[X(ax),Y(ay)],[X(ax),Y(ey)],[X(ex),Y(ey)]],'stroke="#0c6862" stroke-width="3"');
      b+=path([[X(ex),Y(ey)],[X(mx),Y(my)]],'stroke="#0c6862" stroke-width="3"')+path([[X(ex)-3,Y(ey)],[X(px),Y(py)]],'stroke="#0c6862" stroke-width="3"');
      b+=sq(X(ax),Y(ay),'#0c6862',14)+sq(X(ex),Y(0)+2,'#0c6862',14)+lamp(X(mx),Y(my))+lamp(X(px),Y(py));
      b+=ring(X(ax)-16,Y(60),'2')+ring((X(ex)+X(mx))/2+12,(Y(ey)+Y(my))/2-6,'3')+ring((X(ex)+X(px))/2-14,(Y(ey)+Y(py))/2+8,'4');
      t+=T(X(ax)-12,Y(ay)+24,'attic box','lab-b','end');
      t+=T(X(ex)-16,Y(0)-6,'entry box','lab-b','end');
      t+=T(X(mx)-14,Y(my)+5,'main light','lab-b','end')+T(X(px)-12,Y(py)+4,'pendant','lab-b','end');
      t+=T(X(P.W/2),Y(P.H)+20,'never cut a joist','warn')+T(X(P.W/2),Y(P.H)+37,'nothing into the roof deck','warn');
      return draw(Y(P.H)+46,'The attic from above, north up: cable 2 along above the fridge wall to the entry wall; cables 3 and 4 from the entry wall to the two lights',b+t);
    };
    const runPic=()=>{
      let b='',t='';const deck=26,ceil0=140;
      b+=rect(10,deck,340,ceil0-deck,'fill="#f4f1e6"')+line(10,deck,350,deck,'stroke="#7a5a2a" stroke-width="3"')+line(10,ceil0,350,ceil0,'stroke="#123f37" stroke-width="2.4"');
      b+=rect(20,184,52,42,'rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"');
      b+=cable([[46,184],[46,84]],'white',6)+cable([[58,72],[312,72],[312,200]],'white',6);
      b+=cable([[300,200],[300,102],[132,102],[132,164]],'white',6)+cable([[290,200],[290,126],[214,126],[214,148]],'white',6);
      b+=rect(34,60,24,24,'rx="3" fill="#0c6862" stroke="#fff" stroke-width="1.5"')+rect(282,200,38,38,'rx="3" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=lamp(214,156)+'<path d="M120 180 L144 180 L138 164 L126 164 Z" fill="#fff" stroke="#0c6862" stroke-width="2.4"/>';
      b+=ring(46,160,'1')+ring(180,72,'2')+ring(252,126,'3')+ring(172,102,'4');
      t+=T(46+ESX(-3),246,'panel','lab-b');
      t+=T(64,56,'attic light box','lab-b','start')+T(276,224,'entry box,','lab-b','end')+T(276,242,'two dimmers','lab-b','end');
      t+=T(214,184,'main light','lab-b')+T(132,202,'pendant','lab-b');
      t+=T(344,44,'attic','ctx','end')+T(173,158,'ceiling','ctx');
      return draw(256,'Diagram, not to scale: cable 1 up from the panel to the attic box, cable 2 across and down to the entry box, cables 3 and 4 back up to the main light and the pendant',b+t);
    };
    return sheet('g-go5-run',
      opener(5,'Kitchen lights: the attic box, the entry dimmers and two ceiling lights',cue5,['The lights are their own pass, after the outlet circuits. One circuit, 8, and four cables.',T_NOTE],panelMini([8],{8:'Lights'}),'The breaker for this part: 8.')+
      action(5,1,'Set the attic light box.','Sources: go-lights.js FIELD Attic light box and placement.',
        ['From the attic: at the north end of the row of boxes above the panel (Part 1), on the same board, set a 4-11/16 in square metal box, 2-1/8 in deep, with a blank cover.',
         '<b>Cable 1</b> goes straight up from the top of the panel, through its own hole from Part 1, into this box.',
         call(['<b>Attic light box</b>: north end of the box row on the board above the panel, above the insulation, top at least '+fin(LT.deck)+' in below the roof deck. Limit: junction box cover stays reachable from the attic; nothing goes into the roof deck. Start: north end of the box row above the panel. Settles: Electrician, within the range.']),
         withWhat('one 4-11/16 in square metal box (2-1/8 in deep) with blank cover, ground screw, cable clamps, 5-port lever connectors.')],
        cueE,atticBox(),'Dashed: the conduit boxes from Part 1. The attic is drawn shorter than it is.'))+
    sheet('g-go5-boxes',
      action(5,2,'Mark the entry box.','Sources: go-lights.js FIELD Entry dimmer box; plan data SW-ENTRY.',
        ['<b>Entry box</b>: '+fin(sw.station_in)+' in west of the NE corner, center '+fin(sw.aff_in)+' in above the floor, upright, a deep 2-gang box for two dimmers.',
         call(['<b>Entry dimmer box</b>: '+span(LT.entryMin,LT.entryMax)+' in west of the NE corner on the nearest stud, center '+fin(sw.aff_in)+' in up. Limit: plate clear of the corner trim, right where the hand finds it walking in from the hallway. Start: '+fin(sw.station_in)+' in from the corner, '+fin(sw.aff_in)+' in up. Settles: Electrician, within the range.']),
         withWhat('tape measure, level, one deep 2-gang plastic new-work box.')],
        cue5,entry(),'Light band: where the box can sit.')+
      action(5,3,'Mark the two ceiling boxes.','Sources: go-lights.js FIELD Main ceiling light box and Pendant box; plan data L1-MAIN, T1-T2-T3.',
        ['<b>Main light</b>: '+fin(lm.east_west_x_in)+' in west of the fridge wall, '+fin(lm.south_north_y_in)+' in north of the sink wall. <b>Pendant</b>: '+fin(SINK)+' in west of the SE corner (on the sink center), '+fin(OUT)+' in out from the finished sink wall.',
         'Set each box on a joist side, or on blocking between joists; fix the pendant box to wood and never cut a joist.',
         call(['<b>Ceiling boxes</b>: main light within '+fin(LT.mainMove)+' in any way; pendant fixed on '+fin(SINK)+' in, '+span(LT.pendMin,LT.pendMax)+' in out from the finished sink wall. Limit: fastened to framing without cutting a joist; pendant clears the corner upper and shelves. Start: main light '+fin(lm.east_west_x_in)+' in west and '+fin(lm.south_north_y_in)+' in north; pendant '+fin(SINK)+' in, '+fin(OUT)+' in out. Settles: Electrician ('+fin(SINK)+' in is fixed).']),
         withWhat('tape measure, two fixture-rated ceiling boxes, 2× blocking.')],
        'The kitchen from above, north up. The fridge wall is on the right.',ceilingMarks(),'Light square: where the main light can move.'))+
    sheet('g-go5-pull',
      action(5,4,'Cross the attic.','Sources: go-lights.js FIELD Attic path of each run and Holes through the top plate of the entry wall.',
        ['<b>Cable 2</b>: from the attic box, along above the fridge wall to the entry wall, then down into the entry box. <b>Cables 3 and 4</b>: from the entry box back up, each to its light. Fire caulk the top plate hole; never cut a joist and put nothing into the roof deck.',
         call(['<b>Attic paths and entry top-plate holes</b>: straight or drilled diagonal in joists (2 in or more from top and bottom, no wider than a third of the joist depth, away from wall ends); cables 2, 3 and 4 in one centered top-plate hole or one each. Limit: three 14/2 cables in one sealed hole keep their full 15 A rating; fire caulk in every top plate hole. Start: marked diagonal to each light; one shared entry top-plate hole. Settles: Electrician, within the limits.']),
         withWhat(HOLE_ONE+' hole size, chalk line, headlamp, insulated staples, fire caulk.')],
        'The attic from above, north up. The fridge wall is on the right.',runsPlan(),'Joists are not drawn: find them from the attic.')+
      action(5,5,'Pull the four cables ('+f.word(8)+').','Sources: plan data route 8; go-lights.js cableTable.',
        ['<b>All four</b> '+f.pill(8)+', all on circuit 8: <b>1</b> panel to attic box, <b>2</b> attic box to entry box, <b>3</b> entry box to main light, <b>4</b> entry box to pendant.',
         'Label both ends as you pull: 1 panel, 2 entry feed, 3 main light, 4 pendant. Fasten with staples and leave a '+fin(COIL)+' in coil at the panel.',
         withWhat('white 14/2, plastic snap-in connectors, lever connectors, insulated staples, labels.')],
        'The four cables, as a diagram.',runPic(),'Diagram, not to scale. The ringed numbers are the cable numbers.')+
      checkBar(5,6,'Four cables labeled at both ends; attic box cover reachable; entry box '+fin(sw.aff_in)+' in up inside its range; pendant box on '+fin(SINK)+' in fixed to wood; fire caulk in every top plate hole.'));
  }

  /* =============================== Part 6 · Before the walls close =============================== */
  const ALL8=[1,2,3,4,5,6,7,8];
  const DIR={1:'Counter #1',2:'Counter #2',3:'Fridge',4:'Dishwasher',5:'Disposal',6:'Range',7:'Hood',8:'Lights'};
  function boxesPlan(f,P){
    let b='';const {X,Y}=P;
    for(const id of ['E1','E2','REF-1']){const v=f.dev(id);b+=sq(X(P.W),Y(P.H-v.station_in),'#0c6862',9);}
    for(const id of ['S1','S2','DW-GD']){const v=f.dev(id);b+=sq(X(P.W-v.station_in),Y(P.H),'#0c6862',9);}
    for(const id of ['W1','W2','RG-CAB']){const v=f.dev(id);b+=sq(X(P.W-P.N),Y(P.A-v.station_in),'#0c6862',9);}
    const sw=f.dev('SW-ENTRY'),lm=f.dev('L1-MAIN'),pd=f.dev('T1-T2-T3');
    b+=sq(X(P.W-sw.station_in),Y(0),'#0c6862',9)+lamp(X(P.W-lm.east_west_x_in),Y(P.H-lm.south_north_y_in))+lamp(X(P.W-pd.stations_from_se_in[0]),Y(P.H-pd.offset_from_south_wall_in));
    return b;
  }
  function part6(d){
    const f=facts(d),cue6='Start facing the fridge wall. The SE corner is on your right.';
    const walk=()=>{const P=plan(f,{k:1.9,oy:26});let b=P.b+boxesPlan(f,P),t=P.t;const {X,Y}=P;
      t+=check(X(P.W)-12,Y(P.H/2)+5,'fridge wall','end')+check(X(P.W)-12,Y(P.H-f.bay)-14,'panel','end');
      t+=check(X(P.W/2+18)+ESX(28),Y(P.H)-16,'sink wall','middle')+check(X(P.W-P.N)+12,Y(P.A/2)+5,'range wall','start');
      t+=check(X(P.W-P.N/2),Y(0)+24,'entry wall','middle')+check(18,Y(30),'attic','start');
      return draw(Y(P.H)+12,'The kitchen from above, north up: every wall and the attic get one walk before cover; squares are boxes, circles are ceiling lights',b+t);};
    const photo=()=>{let b='',t='';
      b+=rect(80,10,200,210,'rx="18" fill="#fffefa" stroke="#123f37" stroke-width="2.6"')+rect(92,28,176,172,'fill="#eef3f1" stroke="#9fb0ac" stroke-width="1.2"');
      b+=line(106,28,106,200,'stroke="#123f37" stroke-width="2.6"')+line(92,190,268,190,'stroke="#123f37" stroke-width="2.6"');
      b+=rect(172,88,34,20,'rx="2" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=rect(106,126,88,12,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"')+rect(232,102,12,88,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"');
      for(let x=116;x<190;x+=12)b+=line(x,126,x,131,'stroke="#5a4700" stroke-width="1.2"');
      for(let y=182;y>104;y-=12)b+=line(232,y,237,y,'stroke="#5a4700" stroke-width="1.2"');
      t+=T(189,78,'one box','lab-b')+T(150,152,'along the wall','lab','middle')+T(224,164,'up from','lab','end')+T(224,180,'the floor','lab','end');
      t+=T(112,44,'corner','ctx','start')+T(180,214,'floor','ctx','middle');
      return draw(226,'Diagram: one photo per box, with a tape along the wall from the corner and a tape up from the floor in the shot',b+t);};
    return sheet('g-go6-check',
      opener(6,'Before the walls close: one walk, then photos',cue6,['Nothing is covered until every line here is true and photographed.',T_NOTE],panelMini(ALL8),'Every kitchen circuit, 1 to 8.')+
      action(6,1,'Walk every wall.','Sources: goes.js WALL_CHECKS and builderBeforeClose.',
        ['<b>Panel</b>: each cable in its marked knockout, coiled '+fin(COIL)+' in and labeled; four conduits each in its own covered box; steel strap and fire caulk on the top plate holes; nothing screwed into the strip behind the panel.',
         '<b>Fridge and sink walls</b>: East 1, East 2, fridge outlet, South 1, South 2 and under-sink box inside their ranges; East 1 plus South 1 no more than 48 in; under-sink box east of the drain, never behind the dishwasher.',
         '<b>Range wall, entry wall and attic</b>: West 1 and West 2 set flush with the tile; range outlet low in the right base, clear of drawer slides; future box clear of gas; entry box at '+fin(f.dev('SW-ENTRY').aff_in)+' in; bundle unbroken; nail plates, staples and labels on; measurement written on each stud.',
         withWhat('tape measure, marker, flashlight, spare labels, 1/16 in steel nail plates, fire caulk.')],
        'The kitchen from above, north up. The fridge wall is on the right.',walk(),'Squares are boxes; circles are ceiling lights.')+
      action(6,2,'Photograph before you cover.','Source: goes.js builderBeforeClose photo record.',
        ['Each wall in full, then each box close up with a tape in the shot: along the wall from the corner, and up from the floor. Also photograph the SE corner holes, the panel top and bottom, and the attic top plate.',
         'Something outside its range, or the entry-wall or step-wall outlet question still open? Don’t cover it: fix it, or ask the owner.',
         withWhat('phone camera, two tape measures.')],
        'One photo per box, as a diagram.',photo(),''));
  }

  /* =============================== Part 7 · Devices after close-in =============================== */
  function part7(d){
    const f=facts(d),A=f.A,C0=f.counter,cue7='Start facing the fridge wall. The SE corner is on your right.';
    const CAB=f.dev('RG-CAB'),pd=f.dev('T1-T2-T3'),SINK=pd.stations_from_se_in[0],SHADE=pd.shade_bottom_aff_in;
    const counters=()=>{const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      const e=id=>f.dev(id).station_in;
      for(const id of ['E1','E2'])b+=sq(X(P.W),Y(P.H-e(id)),'#0c6862',12);
      for(const id of ['S1','S2'])b+=sq(X(P.W-e(id)),Y(P.H),'#0c6862',12);
      for(const id of ['W1','W2'])b+=sq(X(P.W-P.N),Y(P.A-e(id)),'#0c6862',12);
      t+=T(X(P.W)-12,Y(P.H-e('E1'))+5,'East 1','lab-b','end')+T(X(P.W)-12,Y(P.H-e('E2'))+5,'East 2','lab-b','end');
      t+=T(X(P.W-e('S1')),Y(P.H)+24,'South 1','lab-b')+T(X(P.W-e('S2')),Y(P.H)-14,'South 2','lab-b');
      t+=T(X(P.W-P.N)+12,Y(P.A-e('W1'))+5,'West 1','lab-b','start')+T(X(P.W-P.N)+12,Y(P.A-e('W2'))+5,'West 2','lab-b','start');
      return draw(Y(P.H)+32,'The kitchen from above, north up: the six counter outlets, East 1 and 2, South 1 and 2, West 1 and 2',b+t);};
    const faces=()=>{let b='',t='';
      const plate=(x,y,w,h)=>rect(x,y,w,h,'rx="6" fill="#fffefa" stroke="#123f37" stroke-width="2.4"');
      const duplex=(cx,cy)=>{let s='';for(const dy of [-18,18]){s+='<ellipse cx="'+cx+'" cy="'+(cy+dy)+'" rx="15" ry="13" fill="#eef1f1" stroke="#35524d" stroke-width="1.6"/>'+rect(cx-8,cy+dy-6,3,9,'fill="#35524d"')+rect(cx+5,cy+dy-6,3,9,'fill="#35524d"')+'<circle cx="'+cx+'" cy="'+(cy+dy+7)+'" r="2.4" fill="#35524d"/>';}return s;};
      const gfci=(cx,cy)=>{let s='';for(const dy of [-22,22])s+=rect(cx-15,cy+dy-11,30,22,'rx="4" fill="#eef1f1" stroke="#35524d" stroke-width="1.6"')+rect(cx-6,cy+dy-6,3,9,'fill="#35524d"')+rect(cx+3,cy+dy-6,3,9,'fill="#35524d"');
        s+=rect(cx-11,cy-5,9,10,'rx="2" fill="#123f37"')+rect(cx+2,cy-5,9,10,'rx="2" fill="#a84519"');return s;};
      b+=plate(20,60,70,110)+duplex(55,115);
      b+=plate(160,60,180,110)+gfci(205,115)+gfci(295,115);
      t+=T(55,40,'fridge outlet','lab-b')+T(55,192,'plain 20 A','lab-b')+T(55,210,inch(f.dev('REF-1').aff_in)+' up','lab','middle');
      t+=T(250,40,'under-sink box','lab-b')+T(205,192,'left: 20 A','lab-b')+T(205,210,'GFCI','lab')+T(205,228,'dishwasher','lab');
      t+=T(295,192,'right: 15 A','lab-b')+T(295,210,'GFCI','lab')+T(295,228,'disposal','lab');
      return draw(238,'Diagram, not to scale: the fridge outlet, a plain 20 amp outlet; the under-sink box, a 20 amp GFCI outlet for the dishwasher on the left and a 15 amp GFCI outlet for the disposal on the right',b+t);};
    const rangeDevices=()=>{
      const k=4.5,Wl=wall({k,s0:0,s1:A,hmax:50,dir:'ltr',ox:(VW-A*k)/2,oy:30});const {X,Y,R}=Wl;let b=Wl.base,t='';
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=Wl.floor+Wl.corner;
      b+=Wl.box(CAB.station_in,CAB.aff_in,false)+rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=T(X(0),20,'South step','lab-b','start')+T(X(A),20,'north','ctx','end');
      t+=T(X(COND.at)-10,Y(9),'future box:','lab-b','end')+T(X(COND.at)-10,Y(5),'blank cover','lab','end');
      t+=T(X(CAB.station_in-5),Y(25),'range outlet:','lab-b')+T(X(CAB.station_in-5),Y(21),'ask the owner','warn');
      t+=T(X(28),Y(30),'range','ctx');
      return draw(Y(0)+12,'Range wall, face on, lower part: the range outlet in the right base and the future range box',b+t);};
    const pendant=()=>{
      const k=2.55,S1=110,Wl=wall({k,s0:0,s1:S1,hmax:f.ceil,dir:'ltr',ox:28,oy:28});const {X,Y,R}=Wl;let b=Wl.base,t='';
      const UB=55.375,UT=95.375,CU=24,SH=f.win.start_in;
      b+=R(0,SH,UB,f.ceil,'fill="url(#hatch)" stroke="#9f482b" stroke-width="1" stroke-dasharray="4 3" opacity=".55"');
      b+=R(0,CU,UB,UT,'fill="#f4ead8" stroke="#8a6a3a" stroke-width="1.4"')+R(CU,SH,UB,UT,'fill="#f4ead8" stroke="#8a6a3a" stroke-width="1.4" stroke-dasharray="6 3"');
      b+=R(f.win.start_in,f.win.end_in,f.win.sill_aff_in,f.win.head_aff_in,'fill="#e3eef2" stroke="#8fb6c6" stroke-width="1.4"');
      b+=R(0,108,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+line(X(0),Y(C0),X(108),Y(C0),'stroke="#7b918c" stroke-width="2"');
      b+=Wl.floor+Wl.corner+line(X(0),Y(f.ceil),X(S1),Y(f.ceil),'stroke="#123f37" stroke-width="2.4"');
      const px=X(SINK),sb=Y(SHADE),st=Y(SHADE+8);
      b+=rect(px-7,Y(f.ceil),14,5,'fill="#0c6862"')+line(px,Y(f.ceil)+5,px,st,'stroke="#123f37" stroke-width="2"');
      b+='<path d="M'+r1(px-4.5*k)+' '+r1(sb)+' L'+r1(px+4.5*k)+' '+r1(sb)+' L'+r1(px+4)+' '+r1(st)+' L'+r1(px-4)+' '+r1(st)+' Z" fill="#fff" stroke="#0c6862" stroke-width="2.4"/>';
      b+=Wl.vdim(98,0,SHADE)+Wl.vdim(78,C0,SHADE);
      t+=T(X(98)+6,Y(SHADE/2),inch(SHADE),'big','start')+T(X(78)-6,Y((C0+SHADE)/2)+6,inch(SHADE-C0),'big','end');
      t+=T(X(12),Y(UT)-8,'corner upper','lab','middle')+T(X(12),Y(115),'nothing','warn','middle')+T(X(12),Y(115)+17,'hangs here','warn','middle');
      t+=T(X((CU+SH)/2),Y(UB+20),'shelves','lab','middle')+T(X(SINK)+ESX(-8),Y(f.ceil)+24,'pendant','lab-b','start');
      t+=T(X(0),19,'SE corner','lab-b','start')+T(X(S1),19,'west','ctx','end');
      const tp=Wl.tape(Y(0)+26,[{s:SINK,text:inch(SINK)}],'from the SE corner');
      return draw(Y(0)+62,'Sink wall, face on, SE corner on the left: the pendant on the sink center at 87 inches, shade bottom 68 inches up, clear of the corner upper and the shelves',b+tp.b+t+tp.t);};
    return sheet('g-go7-devices',
      opener(7,'Devices after close-in: outlets, lights, breakers and tests',cue7,['After the walls are closed and finished.',T_NOTE],panelMini(ALL8),'Every kitchen circuit, 1 to 8.')+
      action(7,1,'Put in the counter outlets.','Sources: goes.js DEVICES and DEVICE_RULES.',
        ['Six 20 A GFCI outlets, sideways, each with a sideways plate: East 1, East 2, South 1, South 2, West 1, West 2.',
         'Counter GFCI outlets: LINE terminals only.',
         'On the range wall, West 1 and West 2 sit flush with the tile, the plates tight to it.',
         withWhat('six 20 A tamper-resistant GFCI outlets, six horizontal plates, lever connectors.')],
        'The kitchen from above, north up. The fridge wall is on the right.',counters(),''))+
    sheet('g-go7-outlets',
      action(7,2,'Put in the fridge and under-sink outlets.','Sources: goes.js DEVICES and OWNER Disposal.',
        ['<b>Fridge outlet</b>: a plain 20 A outlet, upright. The breaker protects it.',
         '<b>Under-sink box</b>: left, a 20 A GFCI outlet for the dishwasher; right, a 15 A GFCI outlet for the disposal (LINE terminals only; separate neutrals).',
         ask('before setting up the disposal: a disposal worked by an air push button by the faucet, or no disposal. The right outlet goes in either way.'),
         withWhat('one plain 20 A tamper-resistant outlet and plate, one 20 A GFCI outlet (left), one 15 A GFCI outlet (right), one 2-gang plate, lever connectors.')],
        'The two boxes, face on, as a diagram.',faces(),'')+
      action(7,3,'Put in the range-wall devices.','Sources: goes.js DEVICES and OWNER Range protection.',
        ['<b>Range outlet</b>, in the right base: the range plugs in here. <b>Hood</b>: wired straight in from its box. <b>Future range box</b>: a blank cover; the conduit stays empty.',
         ask('before you fit the range outlet: a 15 A GFCI outlet (suggested), or a plain 15 A outlet with an AFCI/GFCI breaker for circuit 6.'),
         withWhat('15 A GFCI outlet (option a) or plain 15 A tamper-resistant outlet (option b) and plate, blank metal cover for the future range box.')],
        'You’re facing the range wall. The south step is on your left.',rangeDevices(),''))+
    sheet('g-go7-lights',
      action(7,4,'Put in the dimmers and the lights.','Sources: go-lights.js OWNER Pendant fixture and Dimmer model; pendantLimits.',
        ['<b>Entry box</b>: two plain dimmers, one for the main light and one for the pendant. Label which is which.',
         ask('which dimmer model before buying: two plain dimmers, no hub, no remote, no pairing, no sensor.'),
         '<b>Pendant</b>: on the sink center, '+fin(SINK)+' in from the SE corner. Shade bottom '+fin(SHADE)+' in above the floor, '+fin(SHADE-C0)+' in above the counter, clear of the shelves and the window trim.',
         ask('before hanging the pendant: the designer’s milk-glass pendant (not chosen yet), or a semi-flush light at the same spot.'),
         withWhat('two plain wall dimmers and 2-gang plate, main ceiling fixture, sink pendant fixture.')],
        'You’re facing the sink wall. The SE corner is on your left.',pendant(),'Hatched: nothing hangs here.')+
      action(7,5,'Breakers on, then test.','Sources: goes.js DEVICE_RULES.',
        ['Breakers in the Part 1 order, with a handle lock on breaker 7. Then test: each GFCI outlet trips and resets; each AFCI breaker trips with its test button; the hood runs; the fridge and the range plug in and push back flush.',
         'Write the panel directory: 1 Counter #1 (east counter), 2 Counter #2 (south and west counters), 3 fridge, 4 dishwasher, 5 disposal, 6 range, 7 hood, 8 kitchen lights.',
         withWhat('Type BR breakers (three 20 A AFCI, one 20 A AFCI/GFCI, three 15 A AFCI, circuit 6 breaker per owner choice, breaker 7 handle lock), plug-in GFCI tester, panel directory card.')],
        'You’re facing the Dining Subpanel from the dining room.',panelMini(ALL8,DIR),''));
  }

  /* =============================== Part 8 · One end page: open choices and shopping list =============================== */
  function part8(d){
    /* Derive cable totals straight from goes.js takeoff math so nothing comes from memory. */
    const routes=[1,2,3,4,5,6,7,8].map(n=>d.planned_wire_routes.find(v=>v.sp===n));
    const yFt=routes[0].cut_length_ft+routes[1].cable_a_cut_length_ft+routes[1].cable_b_cut_length_ft+routes[1].w1_w2_cut_length_ft+routes[2].cut_length_ft+routes[3].cut_length_ft;
    const wFt=routes[4].cut_length_ft+routes[5].cut_length_ft+routes[6].cut_length_ft+routes[7].cut_length_ft;
    const yBuy=Math.ceil(yFt*1.15),wBuy=Math.ceil(wFt*1.15);
    const choices=[
      ['Outlet on the north (entry) wall','One outlet midway on circuit 1 or 2, or none where fixed cabinets cover that wall','Owner and electrician','Part 2'],
      ['Outlet on the step wall','One outlet near the step corner on circuit 1 or 2, or none where fixed cabinets cover that wall','Owner and electrician','Part 4'],
      ['Disposal','Disposal worked by an air push button by the faucet, or no disposal (circuit 5 and right outlet go in either way)','Owner','Parts 3, 7'],
      ['Dishwasher model','24 in finished-front dishwasher, model still to choose (circuit 4 and left outlet go in either way)','Owner','Parts 3, 7'],
      ['Range protection','15 A GFCI outlet in the right base with a 15 A AFCI breaker (suggested), or a plain 15 A outlet with a 15 A AFCI/GFCI breaker','Owner','Parts 4, 7'],
      ['Pendant fixture','Milk-glass shade about 9 in wide on a brass stem (suggested), or a semi-flush ceiling light at 87 in','Owner','Parts 5, 7'],
      ['Dimmer model','Two plain wall dimmers: no hub, no remote, no pairing, no sensor; model still to choose','Owner','Parts 5, 7']
    ];
    const shop=[
      ['Cable','Yellow 12/2: about '+yBuy+' ft (plan '+yFt+' ft plus 15% waste) · White 14/2: about '+wBuy+' ft (plan '+wFt+' ft plus 15% waste); check stock first'],
      ['Breakers','Type BR: 20 A AFCI ×3 (1, 2, 4); 20 A AFCI/GFCI ×1 (3); 15 A AFCI ×3 (5, 7, 8); for 6, 15 A AFCI or 15 A AFCI/GFCI; handle lock ×1 (7)'],
      ['Outlets and dimmers','20 A GFCI ×7 (six counters, under-sink left); 15 A GFCI ×1 (under-sink right, plus ×1 if range uses GFCI); plain 20 A ×1 (fridge, plus plain 15 A ×1 if range uses breaker GFCI); plain wall dimmers ×2'],
      ['Wall and ceiling boxes','Deep 1-gang plastic new-work ×7 (six counters, range); regular flush 1-gang plastic ×1 (fridge); deep 2-gang plastic ×2 (under sink, entry dimmers); fixture-rated ceiling boxes ×2'],
      ['Conduits and attic boxes','1 in EMT (two 10 ft sticks plus range-wall drop) and one 1 in 90° elbow; 1-1/4 in EMT (two 10 ft sticks); 2 couplings; EMT connectors and straps; 1-1/4 to 1 in reducing washers; covered metal range box; metal attic boxes: 6×6×4 ×2, 4-11/16 in ×5 with covers, one 1-1/2 in ring (plus existing 4 in box), 8 ground screws, backer board'],
      ['Plates and hardware','Horizontal plates ×6, 2-gang dimmer plate ×1, plain plates; plastic snap-in connectors (18 at boxes plus 7 at panel, one listed for 3 cables); lever connectors; 1/16 in steel nail plates; 1 steel top-plate strap; insulated staples; fire caulk; pull strings; 1×2 wood guard strips (measure runs); labels']
    ];
    return sheet('g-go8-models',
      '<div class="endpage" id="p8-owner"><p class="part-name">Kitchen electrical · Guided Plan · Part 8</p><h1>End page: open owner choices and shopping list</h1><p>Every rough-in cable and box goes in now; ask before closing a wall or buying an open item. Complete tables, models, manuals and code notes are in the Builder Plan.</p>'+
      '<h2>Open owner choices</h2>'+tbl(['Choice','The options','Who decides','Part'],choices)+
      '<h2>Shopping list (circuits 1 to 8 and panel conduits)</h2>'+tbl(['Item','What to have on hand'],shop,'stack parts')+'</div>');
  }

  /* ---------- Spanish ---------- */
  const PILL_RE=/<span class="u4-wire-pill [^"]*"[^>]*>[^<]*<\/span>/g;
  const HAS_WORDS=/[A-Za-zÀ-ÿ]{2,}/;
  function toSpanish(html,words){
    const missing=new Set(),pills=[];
    const swap=(core)=>{
      const nums=[];
      const key=core.replace(/\u0001/g,'{pill}').replace(/\d+/g,m=>{nums.push(m);return '{n}';});
      if(!HAS_WORDS.test(key.replace(/<[^>]+>|\{n\}|\{pill\}/g,'')))return core;
      const es=words[key];
      if(es===undefined){missing.add(key);return core;}
      let i=0;
      const indexed=/\{\d+\}/.test(es);
      const out=es.replace(/\{(n|\d+)\}/g,(m,k)=>{const v=indexed?nums[+k]:nums[i++];if(v===undefined)throw Error('Spanish words: too many numbers in '+JSON.stringify(es));return v;});
      if(!indexed&&i!==nums.length)throw Error('Spanish words: '+nums.length+' numbers in '+JSON.stringify(key)+' but '+i+' in '+JSON.stringify(es));
      if((es.match(/\{pill\}/g)||[]).length!==(key.match(/\{pill\}/g)||[]).length)throw Error('Spanish words: cable badges differ in '+JSON.stringify(es));
      return out.replace(/\{pill\}/g,'\u0001');
    };
    const unit=s=>{const m=s.match(/^(\s*)([\s\S]*?)(\s*)$/);return m[2]?m[1]+swap(m[2])+m[3]:s;};
    const marked=html.replace(PILL_RE,m=>{pills.push(m);return '\u0001';});
    const toks=marked.split(/(<!--[\s\S]*?-->|<[^>]+>)/);
    let out='',run='';
    const flush=()=>{out+=unit(run);run='';};
    for(const t of toks){
      if(!t)continue;
      if(t.startsWith('<!--')){flush();out+=t;continue;}
      if(t[0]==='<'){
        if(/^<\/?b>$/.test(t)){run+=t;continue;}
        flush();
        out+=t.replace(/ (aria-label|data-label)="([^"]*)"/g,(m,a,v)=>' '+a+'="'+swap(v)+'"');
        continue;
      }
      run+=t;
    }
    flush();
    if(missing.size)throw Error('guided-words-es.js has no Spanish for '+missing.size+' phrase(s):\n'+[...missing].map(k=>JSON.stringify(k)).join('\n'));
    let p=0;
    return out.replace(/\u0001/g,()=>pills[p++]);
  }

  const ES_PRINT_CSS='@media print{.action p{margin:1.8px 0;line-height:1.22}.action .call p{margin:1.4px 0;line-height:1.19}.endpage th,.endpage td{line-height:1.18;padding-top:1.5px;padding-bottom:1.5px}.endpage table{margin:2px 0}.endpage h2{margin:4px 0 1px}}';

  let LANG='en';
  function guided(d,l){
    if(l!=='en'&&l!=='es')throw Error('The Guided Plan is written in English and Spanish only');
    sheetNo=0;LANG=l;
    try{
      const html=[part0,part1,part2,part3,part4,part5,part6,part7,part8].map(fn=>fn(d)).join('');
      return l==='en'?html:toSpanish(html,require('./guided-words-es.js'));
    }finally{LANG='en';}
  }

  const API={guided,toSpanish,ES_PRINT_CSS,facts,part0,part1,part2,part3,part4,part5,part6,part7,part8,panelMini,plan,wall,sheet,opener,action,ask,withWhat,call,checkBar,draw,T,line,path,rect,cable,conduit,badge,ring,staple,holes,check,sq,lamp,span,inch,fin,plain,row,C,LT,COIL,STAPLE,HOLE_BUNDLE,HOLE_ONE,T_NOTE,DIM,ARROW,E1,E2,FR,CH,RUNS,S1,S2,SK,ROW,W1,W2,RC,CUTB,COND,CORD_BAND,
    resetSheets:()=>{sheetNo=0;}};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGuided=API;
})(typeof window==='undefined'?globalThis:window);
