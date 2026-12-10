/* Kitchen electrical, R14 Guided Plan in the crew-guide form the owner approved on 2026-12-08 (the Part 2 sample:
   "This is the right form"). Every part: a title, the one-line facing cue, the Dining Subpanel mini diagram with that
   part's breakers lit, then numbered actions in work order. Each action carries only its own numbers and one big
   drawing of just that bit of wall (or of the attic, from above), with the facing cue. Owner choices appear only as
   "ask the owner before ..." at the step where they matter; the full list, the electrician's limits, the models and
   the takeoff are on the Part 8 end pages. The Builder Plan keeps the reference tables.

   Facts are not typed here twice: positions and ranges come from goes.js (FIELD rows and their `ctl` numbers) and
   go-lights.js (FIELD rows of part 5), the room, boxes and cables from content/data/kitchen-electrical-plan-data.json,
   the cable colours from builder.js. A number that has no field in those files is set below with its source.
   Sheets: one <section class="sheet"> prints as one Letter page. Anchors the Interactive Plan links to stay as the
   first sheet of each part: g-go0-start, g-go1-panel, g-go2-boxes, g-go3-plan, g-go4-plan, g-go5-run, g-go6-check,
   g-go7-devices, g-go8-models. render-editions.cjs calls guided(data,'en') for diy-en.html and guided(data,'es') for
   diy-es.html: the Spanish is the same sheets and drawings with every phrase looked up in guided-words-es.js (see
   toSpanish below), so a fix is made here once and the Spanish words file gets the matching line. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js'),G=require('./goes.js'),GL=require('./go-lights.js');
  const {esc,num}=D;
  const inch=n=>num(n)+'″';
  const span=(a,z)=>(num(a)+'–'+num(z)).replace(/[  ]/g,'');
  const fin=n=>num(n);
  /* Plain words for FIELD text printed on the end pages. */
  const plain=s=>String(s).replace(/the panel strip/g,'the strip behind the panel').replace(/Panel strip/g,'Strip behind the panel').replace(/panel strip/g,'strip behind the panel').replace(/out of the bearing ends/g,'away from where the joists rest on the walls').replace(/bearing ends/g,'ends of the joists').replace(/\bRomex\b/g,'cable');

  /* ---------- Facts ---------- */
  const row=what=>{const r=G.FIELD.find(f=>f.what===what);if(!r)throw Error('FIELD row missing: '+what);return r;};
  const C=what=>{const r=row(what);if(!r.ctl)throw Error('FIELD row has no ctl: '+what);return r.ctl;};
  const E1=C('East 1 position'),E2=C('East 2 position'),FR=C('Fridge outlet'),CH=C('Counter outlet height, all six'),RUNS=C('Runs for circuits 1 and 3');
  const S1=C('South 1 position'),S2=C('South 2 position'),SK=C('Under-sink box'),ROW=C('Drilled row height');
  const WP=C('West 1 and West 2 positions'),W1=WP.boxes[0],W2=WP.boxes[1];
  const RC=C('Range outlet, in the right base'),CUTB=C('Cable B cut-over, West 1 to West 2'),COND=C('Range-wall conduit and covered box');
  /* The range cord leaves the range in a band 4 3/8 in high along the floor of the range opening (Viking manual page 13). */
  const CORD_BAND=4.375;
  /* Part 5 ranges, from go-lights.js FIELD words (no ctl numbers there): attic box 12 either way along the fridge wall,
     top 1 1/2 below the roof deck; entry box 4 to 10 from the NE corner; main light within 6 of its start; pendant 12 to
     14 out, on the sink center. */
  const LT={atticEither:12,deck:1.5,entryMin:4,entryMax:10,mainMove:6,pendMin:12,pendMax:14};
  /* Coil, staples and fasteners as the R14 Guided Plan printed them (goes.js guidedFridge, guidedSouth, go-lights). */
  const COIL=36,STAPLE=8;
  /* Hole sizes: electrical/SPEC attic limits (1 in for the three-cable bundle, 3/4 in for one cable). */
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
  /* A few Spanish labels are wider than their English: ESX(n) moves such a label n units in the Spanish edition only. */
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
  /* Cables: a dark edge and a coloured core; yellow for 12/2, white for 14/2; grey for context. */
  const cable=(pts,kind,w=7)=>kind==='grey'?path(pts,'stroke="#b9c5c2" stroke-width="3" stroke-linejoin="round"'):
    path(pts,'stroke="'+(kind==='yellow'?'#6d5a10':'#4f5f5c')+'" stroke-width="'+w+'" stroke-linejoin="round"')+path(pts,'stroke="'+(kind==='yellow'?'#f2c418':'#ffffff')+'" stroke-width="'+(w*0.6)+'" stroke-linejoin="round"');
  const conduit=pts=>path(pts,'stroke="#35524d" stroke-width="5" stroke-linejoin="round"')+path(pts,'stroke="#e9eef0" stroke-width="2.6" stroke-dasharray="5 4"');
  const badge=(x,y,n)=>{const w=String(n).length>1?30:24;return rect(x-w/2,y-12,w,24,'rx="12" fill="#123f37" stroke="#fff" stroke-width="2"')+T(x,y+5.6,n,'num-in');};
  const ring=(x,y,n)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="12" fill="#fffefa" stroke="#123f37" stroke-width="2.4"/>'+T(x,y+5.4,n,'num-dk');
  const staple=(x,y,vertical=true)=>vertical?line(x-6,y,x+6,y,'stroke="#222" stroke-width="3"'):line(x,y-6,x,y+6,'stroke="#222" stroke-width="3"');
  const holes=(x1,y1,x2,y2)=>line(x1,y1,x2,y2,'stroke="#15766a" stroke-width="4" stroke-linecap="round" stroke-dasharray="0.1 9"');
  const check=(x,y,s,anchor='start')=>T(x,y,'✓ '+s,'lab-b',anchor);

  /* A wall face on. dir 'rtl': stations grow to the left (the corner is on the right); 'ltr': to the right. */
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
      t+=T(X(o.s0)+(o.dir==='rtl'?0:0),ty-8,label,'ctx',o.dir==='rtl'?'end':'start');
      return {b,t};};
    return {X,Y,R,box,band,vdim,base,floor,corner,tape,k};
  }

  /* The Dining Subpanel, small, seen from the dining room: this part's breakers lit, the rest grey. Odd spaces left. */
  function panelMini(lit,labels={},title='Dining Subpanel'){
    const x0=134,w=92,y0=30,rh=19,cw=38;
    let b=rect(x0,y0,w,10*rh+12,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"'),t='';
    for(let r=0;r<10;r++)for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w-6-cw:x0+6,y=y0+6+r*rh,on=lit.includes(n);
      b+=rect(x,y,cw,rh-4,'rx="2" '+(on?'fill="#0c6862" stroke="#0c6862"':'fill="#f1f3f2" stroke="#c2ccc9"'));
      b+='<text x="'+(x+cw/2)+'" y="'+(y+rh-5.8)+'" text-anchor="middle" style="font-size:15px;font-weight:'+(on?800:500)+';fill:'+(on?'#fff':'#98a6a2')+';stroke:none">'+n+'</text>';
      if(labels[n]){const ry=y+(rh-4)/2;
        b+=side?line(x0+w-6,ry,x0+w+4,ry,'stroke="#0c6862" stroke-width="2"'):line(x0-4,ry,x0+6,ry,'stroke="#0c6862" stroke-width="2"');
        t+=side?T(x0+w+8,ry+5,labels[n],'lab-b','start'):T(x0-8,ry+5,labels[n],'lab-b','end');}
    }
    t+=T(x0+w/2,y0-10,title,'lab-b')+T(x0+w/2,y0+10*rh+34,'seen from the dining room','ctx');
    return draw(y0+10*rh+44,'Dining Subpanel from the dining room: the breakers of this part lit, the rest grey',b+t);
  }

  /* The kitchen from above, north up. x: inches from the west wall, y: inches from the north wall. */
  function plan(f,o={}){
    const k=o.k||2.1,ox=o.ox||22,oy=o.oy||34,X=x=>ox+x*k,Y=y=>oy+y*k;
    const {W,H,N,A}=f,pts=[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]];
    let b='<polygon points="'+pts.map(([x,y])=>r1(X(x))+','+r1(Y(y))).join(' ')+'" fill="#fffefa" stroke="#123f37" stroke-width="3"/>',t='';
    /* the hall opening on the east wall, the window and the rear door on the south wall */
    const hy0=H-f.hall.end_in,hy1=H-f.hall.start_in;
    b+=line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#fffefa" stroke-width="5"')+line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    b+=line(X(W-f.win.end_in),Y(H),X(W-f.win.start_in),Y(H),'stroke="#8fb6c6" stroke-width="5"');
    b+=line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#fffefa" stroke-width="5"')+line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    /* the panel, behind the fridge wall */
    if(o.panel!==false)b+=rect(X(W)+1.5,Y(H-f.strip.s_from_se_end_in),6,(f.strip.s_from_se_end_in-f.strip.s_from_se_start_in)*k,'fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"');
    t+=T(16,22,'N ↑','lab-b','start');
    const P={X,Y,k,b,t,W,H,N,A,
      E:s=>[W,H-s],S:s=>[W-s,H],Wr:s=>[W-N,A-s],Nw:s=>[W-s,0],
      at:(p)=>[X(p[0]),Y(p[1])]};
    return P;
  }
  const sq=(x,y,fill='#0c6862',s=10)=>rect(x-s/2,y-s/2,s,s,'fill="'+fill+'" stroke="#fff" stroke-width="1.5"');
  const lamp=(x,y)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="8" fill="#fff" stroke="#0c6862" stroke-width="2.6"/>';

  /* ---------- Page pieces ---------- */
  let sheetNo=0;
  const sheet=(id,inner)=>{sheetNo+=1;return '<section class="sheet" id="'+id+'"><div class="kicker"><span>1231 11th Avenue · Unit 4</span><span>Issued for work · 9 Dec 2026</span></div>'+inner+'<footer><span>Kitchen electrical · Guided Plan</span><span>Rev '+B.REV+' · Sheet '+sheetNo+'</span></footer></section>';};
  const opener=(p,title,cue,notes,panel,cap)=>'<div class="opener" id="part'+p+'"><div class="words"><p class="part-name">Kitchen electrical · Guided Plan · Part '+p+'</p><h1>'+title+'</h1><p class="cue">'+cue+'</p>'+notes.map(n=>'<p class="note-line">'+n+'</p>').join('')+'</div><figure class="panel-fig">'+panel+'<figcaption>'+cap+'</figcaption></figure></div>';
  const action=(p,n,head,src,paras,cue,art,cap)=>'<div class="action" id="p'+p+'-a'+n+'"><!-- '+src+' --><div class="words"><h2><span class="n">'+n+'</span>'+head+'</h2>'+paras.map(x=>x.startsWith('<p')?x:'<p>'+x+'</p>').join('')+'</div><figure><p class="fig-cue">'+cue+'</p>'+art+(cap?'<figcaption>'+cap+'</figcaption>':'')+'</figure></div>';
  const ask=s=>'<p class="ask"><b>Ask the owner</b> '+s+'</p>';

  /* =============================== Part 0 · Before you start =============================== */
  function part0(d){
    const f=facts(d);
    const corners=(mode)=>{
      const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      /* wall names with their part */
      t+=T(X(P.W-P.N/2)-24,Y(0)-8,'Entry wall · Part 5','lab')+T(X(P.W/2),Y(P.H)+20,'Sink wall · Part 3','lab');
      t+=T(X(P.W)-10,Y(62),'Fridge wall','lab','end')+T(X(P.W)-10,Y(62)+18,'Part 2','lab','end');
      t+=T(X(P.W-P.N)+8,Y(20),'Range wall','lab','start')+T(X(P.W-P.N)+8,Y(20)+18,'Part 4','lab','start');
      t+=T(X(P.W)-10,Y(P.H-36),'panel behind','ctx','end')+T(X(P.W)-10,Y(P.H-36)+18,'this wall · Part 1','ctx','end');
      t+=T(X(P.W)-12,Y(P.H-f.hall.start_in-14)+5,'hall','ctx','end');
      const z=(x,y,lab,dx,dy,anchor,arrows)=>{b+='<circle cx="'+r1(X(x))+'" cy="'+r1(Y(y))+'" r="6" fill="#a84519"/>';
        if(mode==='arrows')for(const [ax,ay] of arrows)b+=line(X(x)+Math.sign(ax)*9,Y(y)+Math.sign(ay)*9,X(x)+ax,Y(y)+ay,ARROW);
        t+=mode==='check'?check(X(x)+dx,Y(y)+dy,lab,anchor):T(X(x)+dx,Y(y)+dy,lab,'big',anchor);};
      z(P.W,P.H,'SE 0',-12,-14,'end',[[0,-54],[-54,0]]);
      z(P.W-P.N,P.A,'Step 0',10,24,'start',[[0,-50]]);
      z(P.W,0,'NE 0',-4,-8,'end',[[-54,0]]);
      return draw(Y(P.H)+30,mode==='check'?'The kitchen from above: the three starting points marked':'The kitchen from above, north up: the three starting points and which way to measure from each',b+t);
    };
    const floorSec=()=>{
      /* a wall stub on the subfloor, the finished floor to come above it, a box at 44 in; 3 units per inch, t drawn larger */
      const k=3.2,ox=40,fy=250,t=0.75,tk=26,X=x=>ox+x*k;
      let b='',s='';
      b+=rect(30,fy-tk,300,tk,'fill="#fff" stroke="#8ea5a0" stroke-width="1.6" stroke-dasharray="6 4"')+rect(30,fy,300,22,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"');
      b+=rect(212,fy-tk-44*k+6,14,9,'rx="2" fill="#0c6862"');
      b+=line(110,fy-tk,110,fy-tk-44*k+10,DIM)+line(275,fy,275,fy-tk-44*k+10,DIM)+line(110,fy-tk-44*k+10,300,fy-tk-44*k+10,'stroke="#0c6862" stroke-width="1.4" stroke-dasharray="5 4"');
      s+=T(104,fy-tk-70,'44″','big','end')+T(104,fy-tk-48,'plan height','lab','end');
      s+=T(282,fy-128,'44 ¾″','big','start')+T(282,fy-106,'you mark','lab','start')+T(282,fy-88,'from bare','lab','start')+T(282,fy-70,'wood','lab','start');
      s+=T(40,fy-tk+18,'finished floor, to come','ctx','start')+T(40,fy+16,'subfloor, bare wood now','lab','start');
      b+=line(347,fy-tk,347,fy,DIM);s+=T(340,fy-tk/2+8,'t','big','end');
      return draw(fy+30,'Section through the floor: plan heights are above the finished floor; mark from the bare subfloor at the plan height plus t',b+s);
    };
    const cue0='From above, north up. The SE corner is bottom right.';
    return sheet('g-go0-start',
      opener(0,'Before you start: your corners and your floor','You’re facing the sink wall. The SE corner is on your left.',
        ['Every plan height in this guide is above the finished floor.','Each part is one wall or one trip: Part 1 the panel, Part 2 the fridge wall, Part 3 the sink wall, Part 4 the range wall, Part 5 the lights.'],
        panelMini([1,2,3,4,5,6,7,8]),'The kitchen breakers: 1 to 8. Each part lights its own.')+
      action(0,1,'Mark your starting corners.','Sources: goes.js builderGo0 "Where to start measuring" (SE corner for the fridge and sink walls, the step for the range wall, the NE corner for the entry wall); plan data room_geometry_in.',
        ['<b>Fridge wall and sink wall</b>: from the inside SE corner, where the two cabinet runs meet. Write “SE 0” on tape on both walls.',
         '<b>Range wall</b>: from the inside step at its south end, north.',
         '<b>Entry wall</b>: from the inside NE corner, west.'],
        cue0,corners('arrows'),'Arrows: which way to measure from each start.'))+
    sheet('g-go0-floor',
      action(0,2,'Measure t, your floor build-up.','Sources: goes.js guidedGo0 and builderGo0 "Floor reference" (about 3/4 in, called t; 44 marked at 44 3/4); T_FLOOR 0.75 provisional.',
        ['The finished floor is not down yet. Measure a sample of the whole floor build-up: that is <b>t</b>, about ¾ in.',
         'Mark every height from the bare subfloor at the plan height plus t: a box at 44 in is marked at 44 ¾ in.',
         'Write t on the wall by the panel.'],
        'A cut through the floor, beside a wall.',floorSec(),'The plan gives heights above the finished floor.')+
      action(0,3,'Check before moving on.','No new numbers.',
        ['SE 0 on both walls, the step and the NE corner marked, t written by the panel.'],
        cue0,corners('check'),''));
  }

  /* =============================== Part 1 · Dining Subpanel =============================== */
  function part1(d){
    const f=facts(d);
    const cue1='You’re facing the panel from the dining room. The kitchen SE corner is to your left.';
    /* The panel front, larger: 20 spaces, the cables leaving its top and bottom. */
    const front=(mode)=>{
      const x0=110,w=140,y0=110,rh=19,cw=56,h=10*rh+10;
      let b=rect(x0,y0,w,h,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"'),t='';
      for(let r=0;r<10;r++)for(const side of [0,1]){const n=2*r+1+side,x=side?x0+w-6-cw:x0+6,y=y0+5+r*rh,k1=n<=8,s2=n>=11&&n<=14;
        b+=rect(x,y,cw,rh-4,'rx="2" fill="'+(k1?'#0c6862':s2?'#7a6a2a':'#f1f3f2')+'" stroke="#9fb0ac"');
        b+='<text x="'+(x+cw/2)+'" y="'+(y+rh-5.8)+'" text-anchor="middle" style="font-size:15px;font-weight:700;fill:'+(k1||s2?'#fff':'#7d8b88')+';stroke:none">'+n+'</text>';}
      const top=y0,upA=56,upB=36,bot0=y0+h;
      /* final top (Tisa 2026-12-09; Eaton X2 box knockout drawing, scaled, tape-check on the panel), 9.79 px per inch.
         South to north: 9 and 10 (HVAC contractor) beside the south stud; conduit C (1-1/4 in) about 2.6 in from the
         south end; conduit B (1-1/4 in) at the center; 8 about 2.5 in from the north end; conduit D (1 in, back row)
         and the bundle (front row) at the north end, beside the stud, drawn side by side. Conduit A (1 in) leaves the
         south side through the stud and turns up; later it carries 11 to 14. Each conduit to its own box (step 4). */
      if(mode!=='check')for(const sx of [x0-10,x0+w+2])b+=rect(sx,upB-14,8,bot0+22-(upB-14),'fill="#efe4c8" stroke="#b59a63" stroke-width="1"');
      for(const x of [118,122])b+=line(x,top,x,top-14,'stroke="#7d8b88" stroke-width="2.6"');
      for(const [x,wd] of [[135.5,11],[180,11],[232,9]])b+=rect(x-wd/2,upA,wd,top-upA,'fill="#e9eef0" stroke="#35524d" stroke-width="1.6"');
      const side=[[x0,y0+25],[30,y0+25],[30,upA]];
      b+=path(side,'stroke="#35524d" stroke-width="10" stroke-linejoin="round"')+path(side,'stroke="#e9eef0" stroke-width="7" stroke-linejoin="round"');
      b+=line(221,top,221,upA+14,'stroke="#0c6862" stroke-width="2.6"');
      for(const x of [240,244,248])b+=line(x,top,x,upB,'stroke="#0c6862" stroke-width="2.6"');
      const bot=y0+h;[0,1,2,3,4].forEach(i=>{b+=line(x0+26+i*22,bot,x0+26+i*22,bot+30,'stroke="#0c6862" stroke-width="2.6"');});
      ['1','2A','3','4','5'].forEach((n,i)=>{t+=T(x0+26+i*22,bot+48,n,'lab-b');});
      t+=T(x0,bot+66,'south','ctx','start')+T(x0+w,bot+66,'north','ctx','end');
      const cl=mode==='check'?'lab':'lab-b';
      t+=T(244,upB-20,'2B 6 7',cl)+T(216,upA+28,'8',cl,'end')+T(135.5,upA-6,'C',cl)+T(180,upA-6,'B',cl)+T(232,upA-6,'D',cl)+T(96,top-26,'9, 10','lab-b','end')+T(96,top-10,'HVAC','ctx','end');
      t+=T(4,upA-32,'A: out the','lab','start')+T(4,upA-14,'side, then up','lab','start');
      if(mode==='check'){
        t+=check(x0-8,y0+30,'spaces','end')+T(x0-8,y0+48,'labeled 1–20','lab-b','end');
        t+=check(x0+w+6,y0+30,'knockouts','start')+T(x0+w+6,y0+48,'marked','lab-b','start');
        t+=check(x0+w+6,y0+110,'fire caulk','start')+T(x0+w+6,y0+128,'in the top','lab-b','start')+T(x0+w+6,y0+146,'plate holes','lab-b','start');
      }else{
        t+=T(x0+w+16,y0-36,'top: up to','lab-b','start')+T(x0+w+16,y0-18,'the attic','lab','start');
        t+=T(x0-16,bot+12,'bottom:','lab-b','end')+T(x0-16,bot+30,'down the','lab','end')+T(x0-16,bot+48,'panel bay','lab','end');
        t+=T(x0+w+14,upB+10,'stud','ctx','start');
        t+=T(x0+w+16,y0+40,'feeder:','lab','start')+T(x0+w+16,y0+58,'on hold','warn','start');
        t+=T(x0+w+16,y0+120,'never out','lab','start')+T(x0+w+16,y0+138,'the back','warn','start');
      }
      return draw(bot+76,'The Dining Subpanel from the dining room: along the top, south to north, 9 and 10 (HVAC contractor), conduits C and B, 8, conduit D and the bundle beside the north stud; conduit A out the south side through the stud; the cables that leave the bottom',b+t);
    };
    const split=()=>{
      let b='',t='';const x0=110,y0=60,w=140,h=150;
      b+=rect(x0,y0,w,h,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"');
      b+=rect(x0+20,y0+40,50,22,'rx="2" fill="#0c6862"')+T(x0+45,y0+56,'2','num-in');
      b+='<circle cx="'+(x0+90)+'" cy="'+(y0+100)+'" r="6" fill="#123f37"/>';
      b+=path([[x0+45,y0+62],[x0+45,y0+100],[x0+84,y0+100]],'stroke="#123f37" stroke-width="2.4"');
      /* cable B leaves the top at the north edge (right), beside the stud */
      b+=cable([[x0+96,y0+100],[x0+124,y0+100],[x0+124,y0-50]],'yellow');
      b+=cable([[x0+90,y0+106],[x0+90,y0+h+50]],'yellow');
      b+=badge(x0+124,y0+10,'2B')+badge(x0+90,y0+h+22,'2A');
      t+=T(x0+112,y0-36,'up with 6 and 7','lab-b','end')+T(x0+112,y0-18,'to the range wall · Part 4','ctx','end');
      t+=T(x0+68,y0+h+30,'down to the sink wall','lab-b','end')+T(x0+68,y0+h+48,'Part 3','ctx','end');
      t+=T(x0-8,y0+50,'breaker 2','lab-b','end')+T(x0-8,y0+68,'feeds both','lab','end');
      t+=T(x0+w+8,y0+104,'joined here,','lab','start')+T(x0+w+8,y0+122,'in the panel','lab','start');
      t+=T(x0-8,y0+112,'no new','lab','end')+T(x0-8,y0+130,'box','lab','end');
      return draw(y0+h+62,'Circuit 2 splits inside the Dining Subpanel: cable A down to the sink wall, cable B up the north edge to the range wall',b+t);
    };
    const plate=()=>{
      /* the top plate above the panel, seen from the attic, north on the right, the dining room side down. Matches the
         knockout drawing: 9 and 10 at the south end; C; B at the center; 8; at the north end D (back row) and the
         bundle (front row, dining side), beside the stud; conduit A past the south stud. Panel bay 46 to 314. */
      let b='',t='';const y=110,x0=30,x1=330,S=v=>46+v*18.74,N=v=>314-v*18.74;
      b+=rect(6,y-26,x1-6,52,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.6"');
      for(const sx of [x0,x1-16])b+=rect(sx,y-26,16,52,'fill="none" stroke="#7a5a2a" stroke-width="1.2" stroke-dasharray="4 3"');
      const emt=(x,cy,r,n)=>{b+='<circle cx="'+x+'" cy="'+cy+'" r="'+r+'" fill="#e9eef0" stroke="#35524d" stroke-width="2.2"/>';t+=T(x,cy+5,n,'lab-b');};
      emt(S(2.6),y,13,'C');emt(S(7.15),y,13,'B');emt(N(1.2),y-12,10,'D');emt(18,y,10,'A');
      b+='<circle cx="'+N(1.0)+'" cy="'+(y+13)+'" r="9" fill="#fffefa" stroke="#15766a" stroke-width="2.4"/>';
      b+='<circle cx="'+N(2.5)+'" cy="'+(y+8)+'" r="8" fill="#fffefa" stroke="#15766a" stroke-width="2.4"/>';
      b+='<circle cx="'+S(1.0)+'" cy="'+y+'" r="8" fill="#fffefa" stroke="#7d8b88" stroke-width="2" stroke-dasharray="3 3"/>';
      t+=T(x1,y+64,'the bundle: 2B 6 7','lab-b','end');
      t+=T(N(2.5),y+44,'8 · lights','lab-b')+T(S(1.0)+4,y+44,'9, 10 · HVAC','lab');
      t+=T(6,y+64,'conduits A to D','lab','start');
      t+=T(6,y-76,'south','ctx','start')+T(x1,y-76,'north','ctx','end');
      t+=T(180,y+110,'fire caulk in each hole after the pull','warn');
      t+=T(6,y+134,'top plate above the panel, from the attic','ctx','start')+T(6,y+152,'dashed ends: the studs','ctx','start')+T(6,y+170,'down: the dining room side','ctx','start');
      return draw(y+182,'The top plate above the panel seen from the attic, north on the right: conduit A past the south stud; the 9 and 10 hole (HVAC contractor) at the south end; conduits C and B; 8; at the north end conduit D behind the bundle, beside the stud',b+t);
    };
    const conduits=()=>{
      /* the row of boxes above the panel, from the dining room, 9.5 px per inch both ways; s inches north of the
         panel's south end. Each conduit to its own box on a backer board across the joists (Tisa 2026-12-09). The two
         6x6x4 boxes (B, C) are 4.55 in apart on their conduits, so C sits higher than B. Low row: A, B, D, the light box. */
      let b='',t='';const k=9.5,X=v=>100+k*v,yp=300,low=190,hi=124;
      b+=rect(X(-10),56,X(21)-X(-10),144,'fill="#efe4c8" stroke="#b59a63" stroke-width="1.2"');
      b+=rect(6,246,324,16,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"')+T(232,258,'plate','ctx','start');
      for(const [s0,s1] of [[-1.6,-0.1],[14.4,15.9]])b+=rect(X(s0),262,X(s1)-X(s0),98,'fill="#efe4c8" stroke="#b59a63" stroke-width="1"');
      b+=rect(X(0),yp,X(14.3)-X(0),60,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"')+T(X(7.15),yp+44,'panel','lab-b');
      const emt=(x,y1,y2,od)=>rect(x-od*k/2,y1,od*k,y2-y1,'fill="#e9eef0" stroke="#35524d" stroke-width="1.6"')+line(x,y1+2,x,y2,'stroke="#a84519" stroke-width="1.2" stroke-dasharray="3 3"');
      const box=(x,sz,bot,n,ring)=>{const w=sz*k;return rect(x-w/2,bot-w,w,w,'rx="2" fill="#dfe3e6" stroke="#35524d" stroke-width="2"')+(ring?rect(x-w/2+4,bot-w+4,w-8,w-8,'rx="2" fill="none" stroke="#69817b" stroke-width="1" stroke-dasharray="3 2"'):'')+T(x,bot-w/2+6,n,'lab-b');};
      const xA=X(-6.5),xC=X(2.6),xB=X(7.15),xD=X(13.1),xL=X(18.3);
      b+=emt(xC,hi,yp,1.51)+emt(xB,low,yp,1.51)+emt(xD,low,yp,1.163);
      const ya=yp+2.6*k,sd=[[X(0),ya],[xA,ya],[xA,low]];
      b+=path(sd,'stroke="#35524d" stroke-width="13" stroke-linejoin="round"')+path(sd,'stroke="#e9eef0" stroke-width="9.4" stroke-linejoin="round"')+path(sd,'stroke="#a84519" stroke-width="1.2" stroke-dasharray="3 3"');
      b+=path([[X(11.8),yp],[X(11.8),226],[xL,226],[xL,low]],'stroke="#0c6862" stroke-width="2.6"');
      b+=box(xA,4.6875,low,'A',true)+box(xB,6,low,'B')+box(xD,4.6875,low,'D')+box(xL,4.6875,low,'8')+box(xC,6,hi,'C');
      t+=T(168,24,'each conduit to its own box','lab-b')+T(168,42,'on a board across the joists','lab');
      t+=T(8,384,'A: out the side, through','lab','start')+T(8,402,'the stud, then up','lab','start');
      return draw(412,'Above the panel, from the dining room: four empty conduits, each to its own box on a board across the joists; C sits higher than B so both boxes fit; the kitchen light box at the north end',b+t);
    };
    return sheet('g-go1-panel',
      opener(1,'Dining Subpanel: lay it out, then put in the conduits',cue1,[T_NOTE],panelMini([...Array(20)].map((_,i)=>i+1)),'Part 1 lays out every space, 1 to 20.')+
      action(1,1,'Mark the panel and its knockouts.','Sources: goes.js guidedPanel and panelFront (bottom 1, 2 cable A, 3, 4, 5; top: 8 and the bundle 2B 6 7 at the north edge, tight to the stud, the bundle outermost; a stub for 9 and 10, HVAC contractor, at the south edge; three empty conduits from the center and one out the south side, bent up; never through the back; feeder on the north side, on hold; panel not mounted: mark outline and knockouts); Tisa rulings 2026-12-09 (Romex up the outer edges, conduits centered; four conduits; one out the side with a bend; 11 to 14 later).',
        ['<b>Bottom</b>: 1, 2 cable A, 3, 4 and 5. They go down the panel bay to the fridge wall and the sink wall.',
         '<b>Top</b>, from your left (south) to your right (north): 9 and 10 (HVAC contractor) beside the south stud; conduits C and B; 8; conduit D, then the bundle (2 cable B, 6 and 7) beside the north stud. <b>South side</b>: conduit A leaves the side, goes through the stud and turns up.',
         'Never out the back of the panel; the feeder comes in on the north side, on hold. Panel not up yet? Mark its outline and knockouts on the wall.'],
        cue1,front('mark'),'Teal: kitchen 1 to 8. Brown: Stage 2, 11 to 14, later, in conduit A. Grey: 9, 10 (HVAC contractor), their own route. Conduits A to D go in empty, each to its own box (step 4).'))+
    sheet('g-go1-split',
      action(1,2,'Split circuit 2 in the panel.','Sources: goes.js builderPanel "The split" and splitPicture (breaker 2, cable A to the south wall, cable B up the north edge with 6 and 7, no new box; labels 2A and 2B); electrical/SPEC circuit 2. Shown once, here.',
        ['Breaker 2 feeds two cables, joined inside the panel. No new box.',
         '<b>Cable A</b> leaves the bottom for the sink wall (Part 3). <b>Cable B</b> leaves the top with 6 and 7 for the range wall (Part 4).',
         'Label them at the panel: “2A sink wall” and “2B range wall”.'],
        cue1,split(),'')+
      action(1,3,'Drill the top plate holes.','Sources: goes.js FIELD "Holes through the top plate above the panel" (the bundle in one hole and 8 in its own, at the north end, tight to the stud; the three center conduits through the middle; the side conduit and 9 and 10 at the south end; fire caulk); builderPanel.',
        ['Holes in the top plate above the panel. At the north end, beside the stud: one for the bundle (2B, 6, 7) and one for 8. One for each conduit: C, B and D. At the south end: one for 9 and 10 (HVAC contractor). Conduit A comes up past the south stud through its own hole.',
         'Fire caulk in each hole once its cables are through.'],
        'Looking down on the top plate from the attic, north on your right.',plate(),''))+
    sheet('g-go1-stage2',
      action(1,4,'Put in the four conduits and their boxes.','Sources: goes.js builderPanel and stage2Table (four empty 1 in EMT into the attic, three from the center of the top and one out the south side bent up; bushings and pull strings; later JB-CONDUIT-A for 11 and 12 and JB-CONDUIT-B for 13 and 14 on top of two, one for the future range, one spare); Tisa rulings 2026-12-09.',
        ['Four empty conduits into the attic, a pull string in each, each to its own metal box. C, B and D go straight up from the panel top; A leaves the south side, goes through the stud and turns up in the next bay.',
         'The boxes sit in a row on a board across the joists, directly above the panel, the kitchen light box at the north end. C sits higher than B so their big boxes fit.',
         'A takes 11 to 14, later. B, C and D stay empty for future and larger cables; mark B “spare: the future range cable is pulled through here later”. Nothing for 11 to 14 connects to the panel now. Leave 9 and 10 to the HVAC contractor and keep the hatch and walkway clear.'],
        cue1,conduits(),'A: 11 to 14, later. B: the roomiest, for the future range. C and D: spares. 8: the kitchen light box.'))+
    sheet('g-go1-check',
      action(1,5,'Check before moving on.','No new numbers. Source: goes.js builderPanel "Check before part 2".',
        ['Every space labeled 1 to 20, each kitchen cable’s knockout marked, four conduits each in its own covered box with a string, B marked, fire caulk in every top plate hole.'],
        cue1,front('check'),''));
  }

  /* =============================== Part 2 · Fridge wall =============================== */
  function part2(d){
    const f=facts(d),BOX_H=f.dev('E1').aff_in,FRIDGE_H=f.dev('REF-1').aff_in,COUNTER=f.counter;
    const S0=84,K=4,DROP1=17,DROP2=23.5; /* drops in the panel bay, as goes.js eastZones draws them */
    const frame=(hmax,opt={})=>{
      const Wl=wall({k:K,s0:0,s1:S0,hmax,dir:'rtl',ox:12,oy:34});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of [f.cornerBase,f.drawerBase])b+=R(c.start_in,c.end_in,0,COUNTER,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=line(X(f.drawerBase.end_in),Y(COUNTER),X(0),Y(COUNTER),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.fridge.start_in,f.fridge.end_in,0,hmax,'fill="none" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="7 4"');
      const st=f.strip;
      if(opt.panel)b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,hmax,opt.panel==='skip'?'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.6"':'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="5 3"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),22,'SE corner','lab-b','end')+T(X(S0),22,'north','ctx','start');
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
      b+=F.vdim(65,0,FRIDGE_H)+line(X(65),Y(FRIDGE_H),X(FR.start+1.4),Y(FRIDGE_H),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');
      t+=T(X(65)-6,Y(1.4),inch(FRIDGE_H),'big','end')+T(X(f.fridge.end_in)+4,Y(FRIDGE_H+4.8),'Fridge outlet','lab-b','start');
      const tp=F.tape(Y(0)+30,[{s:E1.start,text:inch(E1.start)},{s:E2.start,text:inch(E2.start)},{range:[FR.min,FR.max],text:span(FR.min,FR.max)+'″'}],'along the wall from the SE corner');
      return draw(Y(0)+70,'Fridge wall, face on, SE corner on the right: where to mark East 1, East 2 and the fridge outlet',b+tp.b+t+tp.t);};
    const drill=()=>{const F=frame(64,{panel:'skip',fridgeLabel:45}),{X,Y,R}=F;let b=F.b,t=F.t;const st=f.strip;
      t+=T(X((st.s_from_se_start_in+st.s_from_se_end_in)/2),Y(st.aff_bottom_in+4.4),'skip','warn');
      t+=T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+6.4),'Strip behind the panel','warn','end')+T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+1.4),span(st.s_from_se_start_in,st.s_from_se_end_in)+'″, '+inch(st.aff_bottom_in)+' and up','warn','end');
      b+=R(f.bay,0,ROW.start-ROW.clear,ROW.start+ROW.clear,'fill="#e4e8e6" stroke="#8a9a96" stroke-dasharray="4 3"');
      b+=line(X(f.bay),Y(ROW.start),X(0),Y(ROW.start),'stroke="#69817b" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=line(X(6),Y(ROW.start-ROW.clear),X(6),Y(19.4),'stroke="#69817b" stroke-width="1.2"');
      t+=T(X(0)-4,Y(15.4),'Sink-wall row, '+inch(ROW.start)+' up:','lab','end')+T(X(0)-4,Y(10.4),'keep '+inch(ROW.clear)+' clear','lab','end');
      b+=holes(X(E2.start),Y(RUNS.start1),X(E1.start),Y(RUNS.start1))+holes(X(FR.start),Y(RUNS.start2),X(DROP2),Y(RUNS.start2));
      b+=line(X(f.drawerBase.end_in+1),Y(RUNS.start1),X(E2.start+2),Y(RUNS.start1),'stroke="#15766a" stroke-width="1"');
      t+=T(X(f.drawerBase.end_in+1.5),Y(RUNS.start1+5.6),'Circuit 1','lab-b','end')+T(X(f.drawerBase.end_in+1.5),Y(RUNS.start1-2),inch(RUNS.start1)+' up','big','end');
      t+=T(X(66),Y(RUNS.start2-6.6),inch(RUNS.start2)+' up','big')+T(X(66),Y(RUNS.start2-12.4),'Circuit 3','lab-b');
      return draw(Y(0)+14,'Fridge wall, face on: where the holes for circuits 1 and 3 go, and what not to drill',b+t);};
    const pull=()=>{const F=frame(64,{panel:'ghost',fridgeLabel:45}),{X,Y}=F,P=paths(F);let b=F.b,t=F.t;const st=f.strip;
      t+=T(X(f.bay)+ESX(9),Y(st.aff_bottom_in+4.4),'panel','lab-b')+T(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+4.4),'Leave a '+inch(COIL)+' coil at the panel','lab-b','end');
      b+=cable(P.c1,'yellow')+cable(P.c1b,'yellow')+cable(P.c2,'yellow');
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=T(X(0)-4,Y(BOX_H+4.2),'East 1','lab-b','end')+T(X(E2.start),Y(BOX_H+4.2),'East 2','lab-b')+T(X(FR.start)+10,Y(FRIDGE_H-1.4),'Fridge outlet','lab-b','start');
      b+=badge(X(DROP1),Y(48.5),'1')+badge(X(DROP2),Y(41),'3')+badge(X(62),Y(RUNS.start2),'3');
      t+=T(X(E2.start+1.2),Y(30.4),'1 · second cable','lab-b','end');
      const ny=Y(0)+26;
      b+=cable([[X(S0)+4,ny-5],[X(S0)+34,ny-5]],'yellow');t+=T(X(S0)+42,ny,'All three cables: '+f.word(1),'lab-b','start');
      return draw(ny+12,'Fridge wall, face on: the cables for circuits 1 and 3 from the panel to the boxes',b+t);};
    const chk=()=>{const F=frame(64,{panel:'ghost'}),{X,Y}=F,P=paths(F);let b=F.b,t=F.t;const st=f.strip;
      t+=T(X(f.bay)+ESX(9),Y(st.aff_bottom_in+4.4),'panel','lab-b');
      for(const p of [P.c1,P.c1b,P.c2])b+=cable(p,'grey');
      b+=line(X(E2.start),Y(BOX_H),X(E1.start),Y(BOX_H),'stroke="#0c6862" stroke-width="1.8" stroke-dasharray="6 4"');
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=check(X(26),Y(BOX_H+3.4),'level, one height','end')+check(X(st.s_from_se_end_in)-6,Y(st.aff_bottom_in+4.4),'labels on both ends','end');
      t+=check(X(FR.start)+10,Y(FRIDGE_H-1.4),'box fronts set for the finish','start');
      return draw(Y(0)+12,'Fridge wall, face on: what to check before moving on',b+t);};
    const cue2='You’re facing the fridge wall. The SE corner is on your right.';
    return sheet('g-go2-boxes',
      opener(2,'Fridge wall: two outlets and the fridge outlet','You’re facing the fridge wall. The SE corner is on your right; the panel is behind this wall on the dining side.',[T_NOTE],panelMini([1,3],{1:'East 1, East 2',3:'Fridge outlet'}),'The breakers for this part: 1 (Counter #1) and 3 (the fridge).')+
      action(2,1,'Mark the boxes.','Sources: goes.js FIELD East 1 position (4 to 18, start 10), East 2 position (30 to 52, start 45), Counter outlet height (44 up), Fridge outlet (68 to 79, start 78, center 12 up); plan data E1, E2, REF-1; electrical/SPEC circuits 1 and 3; CURRENT-DECISIONS (counter outlets sideways; fridge outlet 12 in, flush, near the north edge).',
        ['Measure along the wall from the SE corner.',
         '<b>East 1</b>: '+fin(E1.start)+' in from the corner, center '+fin(BOX_H)+' in above the floor, sideways.',
         '<b>East 2</b>: '+fin(E2.start)+' in, same height, sideways.',
         '<b>Fridge outlet</b>: near the left (north) edge of the fridge space, '+span(FR.min,FR.max)+' in from the corner, center '+fin(FRIDGE_H)+' in above the floor.',
         'If a stud is on your mark, slide the box to the stud’s side: East 1 can sit '+span(E1.min,E1.max)+' in, East 2 '+span(E2.min,E2.max)+' in.'],
        cue2,mark(),'Light band: where a box can slide if a stud is on the mark.'))+
    sheet('g-go2-holes',
      action(2,2,'Drill the holes.','Sources: goes.js FIELD Runs for circuits 1 and 3 (start 34 and 24, 2 in from the 30 in row, out of the strip from 53 up); plan data east exclusion zone (13 to 27 1/2 from the SE corner, 53 up); FIELD Drilled row height (30); eastZones (where the holes go).',
        ['<b>Circuit 1</b> runs at '+fin(RUNS.start1)+' in, <b>circuit 3</b> at '+fin(RUNS.start2)+' in, behind the base cabinets.',
         'Skip the strip behind the panel ('+span(f.strip.s_from_se_start_in,f.strip.s_from_se_end_in)+' in from the corner, '+fin(f.strip.aff_bottom_in)+' in and up) and stay '+fin(ROW.clear)+' in clear of the sink-wall row at '+fin(ROW.start)+' in.'],
        cue2,drill(),'Dotted lines: where the holes go.')+
      action(2,3,'Pull the cables (yellow 12/2).','Sources: plan data routes 1 and 3 (yellow 12/2, 20 A); goes.js guidedFridge (circuit 1 panel to East 1, then a second cable to East 2; circuit 3 panel to the fridge box; 36 in coil; staples within 8 in; label both ends); electrical/SPEC circuit 2 (drops from its 24 in run).',
        ['<b>Circuit 1</b> '+f.pill(1)+': panel to East 1, then a second cable East 1 to East 2.',
         '<b>Circuit 3</b> '+f.pill(3)+': panel to the fridge box, dropping from its '+fin(RUNS.start2)+' in run to the box.',
         'Leave a '+fin(COIL)+' in coil at the panel and label both ends.'],
        cue2,pull(),'The number on each cable is its circuit.'))+
    sheet('g-go2-check',
      action(2,4,'Check before moving on.','No new numbers. Source: the owner-approved model page, step 4.',
        ['Boxes level and at one height, fronts set for the finish, labels on.'],
        cue2,chk(),''));
  }

  /* =============================== Part 3 · Sink wall =============================== */
  function part3(d){
    const f=facts(d),C0=f.counter,H1=f.dev('S1').aff_in,HS=f.dev('DW-GD').aff_in;
    const cue3='You’re facing the sink wall. The SE corner is on your left.';
    const sFrame=(hmax,opt={})=>{
      const Wl=wall({k:4,s0:0,s1:82,hmax,dir:'ltr',ox:16,oy:34});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of f.sCab){if(c.start_in>=82)continue;b+=R(c.start_in,Math.min(c.end_in,82),0,C0,c.id==='cab-s-dw'?'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"':'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');}
      b+=line(X(0),Y(C0),X(82),Y(C0),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.win.start_in,82,f.win.sill_aff_in,hmax,'fill="#e3eef2" stroke="#8fb6c6" stroke-width="1.4"');
      if(opt.pipe)b+=path([[X(f.pipe.station_in),Y(hmax)],[X(f.pipe.station_in),Y(f.pipe.run_aff_in)],[X(f.pipe.run_end_in),Y(f.pipe.run_aff_in)]],'stroke="#b8642f" stroke-width="3" stroke-dasharray="8 5"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),22,'SE corner','lab-b','start')+T(X(82),22,'west','ctx','end');
      t+=T(X((f.win.start_in+82)/2),Y(hmax)+20,'window','ctx')+(opt.dw===false?'':T(X(58),Y(opt.dwY||6),'dishwasher','ctx'));
      return {...Wl,b,t};
    };
    const corner=()=>{
      /* plan view at the drilled row, north up, equal scale: x inches west of the outside face of the fridge wall, y inches north of the outside face of the sink wall.
         The inside corner (where the tape starts) is at x 5, y 5, so the pipe 20 in along the sink wall sits at x 25. */
      const k=9.5,OX=306,OY=240,X=x=>OX-x*k,Y=y=>OY-y*k,bx=(x0,x1,y0,y1,a)=>rect(X(x1),Y(y1),(x1-x0)*k,(y1-y0)*k,a);
      const wood='fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"',IN=5,px=IN+f.pipe.station_in;
      let b='',t='';
      b+=bx(0,30,0,1,'fill="#d8e2df" stroke="#69817b"')+bx(0,1,1,19,'fill="#d8e2df" stroke="#69817b"');
      b+=bx(1,3,1,5,wood)+bx(3,5,1,5,wood)+bx(1,5,5,7,wood)+bx(17,19,1,5,wood)+bx(1,5,17,19,wood);
      b+=line(X(IN),Y(IN),X(30),Y(IN),'stroke="#69817b" stroke-width="1.4"')+line(X(IN),Y(IN),X(IN),Y(19),'stroke="#69817b" stroke-width="1.4"');
      b+=path([[X(3),Y(19)],[X(3),Y(3)],[X(30),Y(3)]],'stroke="#0c6862" stroke-width="6" stroke-linejoin="round"');
      b+='<circle cx="'+X(3)+'" cy="'+Y(3)+'" r="13" fill="none" stroke="#a84519" stroke-width="2.6"/>';
      b+=line(X(IN)-14,Y(14),X(IN)-14,Y(8.2),ARROW)+line(X(14),Y(IN)-14,X(8.2),Y(IN)-14,ARROW);
      b+='<circle cx="'+X(px)+'" cy="'+Y(6.1)+'" r="9" fill="#e9b28f" stroke="#8a4a1f" stroke-width="2"/>';
      t+=T(18,30,'Row at '+inch(ROW.start)+' up','big','start');
      t+=T(X(3),Y(19)-10,'fridge wall','ctx','middle');
      t+=T(X(IN)-10,Y(16.8),'2A, 4 and 5','lab-b','end')+T(X(IN)-10,Y(15),'from the panel bay','lab','end');
      t+=T(X(IN)-24,Y(12)+4,'drill from','lab','end')+T(X(IN)-24,Y(10.2)+4,'this bay','lab','end');
      t+=T(X(IN)-24,Y(IN)-26,'drill from this bay','lab','end');
      t+=T(X(px)+14,Y(6.1)+5,'pipe','warn','start');
      t+=T(X(0)+6+ESX(-4),Y(3)-2,'holes','lab-b','start')+T(X(0)+6+ESX(-4),Y(3)+16,'meet','lab-b','start');
      t+=T(14,Y(0)+22,'outside','ctx','start')+T(X(16),Y(0)+22,'sink wall','ctx','middle');
      const dy=Y(0)+40;
      b+=line(X(px),Y(6.1)+10,X(px),dy+6,'stroke="#8a4a1f" stroke-width="1" stroke-dasharray="3 3"')+line(X(IN),Y(IN),X(IN),dy+6,'stroke="#35524d" stroke-width="1" stroke-dasharray="3 3"');
      b+=line(X(px),dy,X(IN),dy,DIM);
      t+=T((X(px)+X(IN))/2,dy+22,'pipe about '+inch(f.pipe.station_in)+' from the corner','lab-b','middle');
      return draw(dy+32,'The SE corner from above at the drilled row, equal scale: two holes, one from each wall, meet in the corner wood; the pipe about 20 inches along the sink wall',b+t);
    };
    const mark=()=>{const F=sFrame(62,{pipe:true,dwY:25.5}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(S1.min,S1.max,H1,2.25)+F.band(S2.min,S2.max,H1,2.25)+F.band(SK.min,SK.max,HS,3);
      b+=line(X(S1.start),Y(H1),X(S2.start),Y(H1),'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      t+=T(X(S1.start),Y(H1+4.2),'South 1','lab-b')+T(X(S2.start),Y(H1+4.2),'South 2','lab-b');
      t+=T(X((S1.min+S1.max)/2),Y(H1+9.4),span(S1.min,S1.max)+'″','lab')+T(X((S2.min+S2.max)/2),Y(H1+9.4),span(S2.min,S2.max)+'″','lab');
      t+=T(X(SK.min)-4,Y(HS)+5,'Under-sink box','lab-b','end')+T(X((SK.min+SK.max)/2),Y(HS-3)+17,span(SK.min,SK.max)+'″','lab');
      b+=F.vdim(23,0,H1);t+=T(X(23)+6,Y(30.5),inch(H1),'big','start');
      b+=F.vdim(70,0,HS)+line(X(70),Y(HS),X(SK.start-2.25),Y(HS),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');t+=T(X(70)-6,Y(2),inch(HS),'big','end');
      t+=T(X(f.pipe.station_in)-4,Y(57),'pipe','warn','end');
      const tp=F.tape(Y(0)+30,[{s:S1.start,text:inch(S1.start)},{s:S2.start,text:inch(S2.start)},{s:SK.start,text:inch(SK.start)}],'along the wall from the SE corner');
      return draw(Y(0)+70,'Sink wall, face on, SE corner on the left: where to mark South 1, South 2 and the under-sink box',b+tp.b+t+tp.t);};
    const drill=()=>{const F=sFrame(50,{pipe:true}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.box(S1.start,H1,true,'#c9d3d1')+F.box(S2.start,H1,true,'#c9d3d1')+F.box(SK.start,HS,false,'#c9d3d1',4.5);
      b+=holes(X(0),Y(ROW.start),X(SK.start),Y(ROW.start));
      t+=T(X(44),Y(ROW.start)-10,inch(ROW.start)+' up','big')+T(X(44),Y(ROW.start)-36,'cable A, 4 and 5','lab-b');
      t+=T(X(f.pipe.station_in+4),Y(f.pipe.run_aff_in-4.5),'pipe: keep clear','warn','start');
      return draw(Y(0)+14,'Sink wall, face on: the one row of holes at 30 inches for cable A, 4 and 5',b+t);};
    const L3=34.5,L4=28.5,L5=25;
    const lines=F=>{const {X,Y}=F;return {
      a:[[X(0),Y(L3)],[X(S1.start-2.1),Y(L3)],[X(S1.start-2.1),Y(H1-1.4)]],
      a2:[[X(S1.start+2.1),Y(H1-1.4)],[X(S1.start+2.1),Y(L3)],[X(S2.start),Y(L3)],[X(S2.start),Y(H1-1.4)]],
      c4:[[X(0),Y(L4)],[X(SK.start-1.2),Y(L4)],[X(SK.start-1.2),Y(HS+2.25)]],
      c5:[[X(0),Y(L5)],[X(SK.start+1.2),Y(L5)],[X(SK.start+1.2),Y(HS+2.25)]]};};
    const pull=()=>{const F=sFrame(50),{X,Y}=F,P=lines(F);let b=F.b,t=F.t;/* dishwasher label stays low */
      b+=cable(P.a,'yellow',6)+cable(P.a2,'yellow',6)+cable(P.c4,'yellow',6)+cable(P.c5,'white',6);
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      b+=badge(X(11),Y(L3),'2A')+badge(X(58),Y(L4),'4')+badge(X(66),Y(L5),'5');
      t+=T(X(S1.start),Y(H1+4.2),'South 1','lab-b')+T(X(S2.start),Y(H1+4.2),'South 2','lab-b')+T(X(SK.start-3),Y(HS)+5,'under-sink box','lab-b','end');
      t+=T(X(45),Y(L3-3.4),'2A · second cable','lab-b');
      const ny=Y(0)+26;
      b+=cable([[X(0)+4,ny-5],[X(0)+34,ny-5]],'yellow',6);t+=T(X(0)+42,ny,'2A and 4: '+f.word(2),'lab-b','start');
      b+=cable([[X(0)+4,ny+19],[X(0)+34,ny+19]],'white',6);t+=T(X(0)+42,ny+24,'5: '+f.word(5),'lab-b','start');
      return draw(ny+34,'Sink wall, face on: cable A to South 1 and on to South 2; circuits 4 and 5 down into the under-sink box',b+t);};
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
      action(3,1,'Drill through the SE corner.','Sources: electrical/SPEC corner-joist drilling (circuit 2 cable A, 4 and 5 on one row through the SE corner); goes.js FIELD Drilled row height (30) and Through the corner framing (two holes, one from each wall, meeting in the middle; if it cannot be drilled the owner decides); CORNER_STEPS (identify every pipe, unknown pipe treated as gas; never cut a brace; outside wall, not through the siding); FIELD Runs for circuits 1 and 3 (2 in clear).',
        ['<b>Cable A</b> of circuit 2, <b>4</b> and <b>5</b> are the only cables through the corner. One row at '+fin(ROW.start)+' in, from the panel bay along the fridge wall, through the corner framing, onto the sink wall. Stay '+fin(ROW.clear)+' in clear of the Part 2 holes.',
         'Two holes, one from each wall, meet in the corner wood.',
         'Find the pipe about '+fin(f.pipe.station_in)+' in along the sink wall first; treat a pipe you can’t name as gas. Don’t cut a brace, and don’t let the bit come out through the siding: this is an outside wall.',
         ask('before trying another way if the corner can’t be drilled.')],
        'From above, at the row. The fridge wall is on the right.',corner(),'Two holes meet in the corner wood.'))+
    sheet('g-go3-boxes',
      action(3,2,'Mark the boxes.','Sources: goes.js FIELD South 1 position (27 to 38, start 30, measured around the pipe), South 2 position (48 to 58, start 55), Sink wall outlet height (same as East 1 and 2), Under-sink box (74 to 82, start 76, 15 up, inside the sink base, never behind the dishwasher); plan data S1, S2, DW-GD; CURRENT-DECISIONS (counter outlets sideways).',
        ['Measure along the wall from the SE corner, around the pipe.',
         '<b>South 1</b>: '+fin(S1.start)+' in, center '+fin(H1)+' in above the floor, sideways.',
         '<b>South 2</b>: '+fin(S2.start)+' in, same height, sideways.',
         '<b>Under-sink box</b>: '+fin(SK.start)+' in, center '+fin(HS)+' in above the floor, inside the sink base, east of the drain. Never behind the dishwasher.',
         'If a stud is on your mark, slide the box to the stud’s side: South 1 can sit '+span(S1.min,S1.max)+' in, South 2 '+span(S2.min,S2.max)+' in, the under-sink box '+span(SK.min,SK.max)+' in.'],
        cue3,mark(),'Light band: where a box can slide if a stud is on the mark.')+
      action(3,3,'Drill the row.','Sources: goes.js FIELD Drilled row height (30, one level row for cable A, 4 and 5); guidedSouth (clear of the pipe; cables per hole on the electrician end page).',
        ['One row at '+fin(ROW.start)+' in carries cable A, 4 and 5, from the corner to the sink base, behind the base cabinets.',
         'Keep the holes clear of the pipe.'],
        cue3,drill(),'Dotted line: where the holes go.'))+
    sheet('g-go3-pull',
      action(3,4,'Pull the cables (yellow 12/2, white 14/2).','Sources: plan data routes 2, 4, 5 (yellow 12/2, yellow 12/2, white 14/2); goes.js guidedSouth (cable A panel, corner, South 1, on to South 2; its panel end waits in its coil; 4 and 5 down into the under-sink box, 4 left, 5 right); 36 in coil, staples within 8 in, labels.',
        ['<b>Cable A</b> '+f.pill(2)+': panel, through the corner, to South 1, then a second cable South 1 to South 2.',
         '<b>Circuit 4</b> '+f.pill(4)+' and <b>circuit 5</b> '+f.pill(5)+': panel, through the corner, down into the under-sink box, 4 on the left, 5 on the right.',
         'Leave a '+fin(COIL)+' in coil at the panel and label both ends.'],
        cue3,pull(),'The number on each cable is its circuit.')+
      action(3,5,'Check before moving on.','No new numbers. Source: goes.js guidedSouth check.',
        ['South 1 and South 2 level, at the East 1 and East 2 height; fronts set for the finish; each cable loose around the corner; labels on.'],
        cue3,chk(),''));
  }

  /* =============================== Part 4 · Range wall =============================== */
  function part4(d){
    const f=facts(d),C0=f.counter,HW=f.dev('W1').aff_in,A=f.A,hc=f.hood;
    const HB=f.dev('HD-1'),CAB=f.dev('RG-CAB');
    const cue4='You’re facing the range wall. The south step is on your left.';
    const rFrame=(k,hmax,opt={})=>{
      const Wl=wall({k,s0:0,s1:A,hmax,dir:'ltr',ox:(VW-A*k)/2,oy:34});const {X,Y,R}=Wl;
      let b=Wl.base;
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=line(X(0),Y(C0),X(f.wLeft.end_in),Y(C0),'stroke="#7b918c" stroke-width="2"')+line(X(f.wRight.start_in),Y(C0),X(A),Y(C0),'stroke="#7b918c" stroke-width="2"');
      if(hmax>70){const cb=67.5,ct=hc.hood_canopy_top_at_67_5_aff_in,sw=hc.chimney_shroud_clear_w_in;
        b+=R(f.range.start_in,f.range.end_in,cb,ct,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4"')+R(hc.center_from_south_step_in-sw/2,hc.center_from_south_step_in+sw/2,ct,hmax,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="5 3"');}
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),22,'South step','lab-b','start')+T(X(A),22,'north','ctx','end')+(opt.rangeLabel===false?'':T(X(28),Y(28),'range','ctx'));
      if(hmax>70&&opt.hoodLabel!==false)t+=T(X(f.range.start_in)+4,Y(70.4),'hood','ctx','start');
      return {...Wl,b,t};
    };
    const markCounter=()=>{const F=rFrame(4.5,58),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(W1.min,W1.max,HW,2.25)+F.band(W2.min,W2.max,HW,2.25);
      b+=line(X(W1.start),Y(HW),X(W2.start),Y(HW),'stroke="#0c6862" stroke-width="1.6" stroke-dasharray="6 4"');
      b+=F.box(W1.start,HW,true)+F.box(W2.start,HW,true);
      t+=T(X(W1.start),Y(HW+4.2),'West 1','lab-b')+T(X(W2.start),Y(HW+4.2),'West 2','lab-b');
      t+=T(X((W1.min+W1.max)/2),Y(HW-6.4),span(W1.min,W1.max)+'″','lab')+T(X((W2.min+W2.max)/2),Y(HW-6.4),span(W2.min,W2.max)+'″','lab');
      b+=F.vdim(16,0,HW);t+=T(X(16)+6,Y(16),inch(HW),'big','start');
      const tp=F.tape(Y(0)+30,[{s:W1.start,text:inch(W1.start)},{s:W2.start,text:inch(W2.start)}],'north from the south step');
      return draw(Y(0)+70,'Range wall, face on, south step on the left: where to mark West 1 and West 2',b+tp.b+t+tp.t);};
    const markBack=()=>{const F=rFrame(3.4,92),{X,Y}=F;let b=F.b,t=F.t;const sw=hc.chimney_shroud_clear_w_in;
      b+=F.band(RC.min,RC.max,(RC.hmin+RC.hmax)/2,(RC.hmax-RC.hmin)/2+2.25);
      /* the range cord: leaves the range in its band along the floor of the opening, into the right base low on its side */
      b+=F.R(f.range.start_in,f.range.end_in,0,CORD_BAND,'fill="#f3e9c8" stroke="#9a7b3c" stroke-width="1" stroke-dasharray="3 2"');
      b+=path([[X(f.range.start_in+3),Y(2.2)],[X(f.wRight.start_in+0.75),Y(2.2)],[X(CAB.station_in),Y(CAB.aff_in-2.25)]],'stroke="#7a5a2a" stroke-width="2.4" stroke-dasharray="2 4"');
      b+=conduit([[X(COND.at),Y(92)],[X(COND.at),Y(COND.up+2)]]);
      b+=F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=T(X((RC.min+RC.max)/2),Y(RC.hmax+9.8),'outlet for','lab-b')+T(X((RC.min+RC.max)/2),Y(RC.hmax+4.2),'the range','lab-b');
      b+=F.vdim(A+3.2,0,CAB.aff_in);t+=T(X(A+3.2)+5,Y(6),inch(CAB.aff_in),'big','start');
      t+=T(X(1),Y(6.5),'range cord, 4 ft','lab','start');
      t+=T(X(COND.at)-6,Y(14),'future box','lab','end');
      t+=T(X(hc.center_from_south_step_in-sw/2)-4,Y(90.4),'hood box:','lab-b','end')+T(X(hc.center_from_south_step_in-sw/2)-4,Y(85.2),'leave it','lab-b','end');
      t+=T(X(COND.at)+8,Y(60),'empty','lab','start')+T(X(COND.at)+8,Y(55),'conduit','lab','start');
      const tp=F.tape(Y(0)+30,[{s:CAB.station_in,text:inch(CAB.station_in)}],'north from the south step');
      return draw(Y(0)+70,'Range wall, face on: the range outlet in the right base, where the range cord comes in, the hood box and the future range box',b+tp.b+t+tp.t);};
    const attic=()=>{const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      const px=P.W-4,py=P.H-f.bay,wx=P.W-P.N+4,ry=s=>P.A-s,mid=ry(33.25);
      b+=path([[X(px),Y(py)],[X(wx),Y(py)],[X(wx),Y(mid)]],'stroke="#98a8a4" stroke-width="2.4" stroke-dasharray="7 5"');
      b+=cable([[X(px),Y(py)],[X(wx),Y(mid)]],'grey');
      b+=path([[X(px),Y(py)],[X(wx),Y(mid)]],'stroke="#0c6862" stroke-width="7"');
      for(const [s,n] of [[f.dev('W1').station_in,'2B'],[HB.station_in,'7'],[CAB.station_in,'6']]){b+=path([[X(wx),Y(mid)],[X(wx),Y(ry(s))],[X(P.W-P.N),Y(ry(s))]],'stroke="#0c6862" stroke-width="3"');b+=sq(X(P.W-P.N),Y(ry(s)));}
      b+=badge(X(wx)+22,Y(ry(f.dev('W1').station_in)),'2B')+badge(X(wx)+22,Y(ry(HB.station_in))+14,'7')+badge(X(wx)+22,Y(ry(CAB.station_in))-12,'6');
      b+=sq(X(px),Y(py),'#a84519',12);
      t+=T(X(px)-6,Y(py)+24,'above the panel','lab-b','end');
      t+=T(X(105),Y(52)-18,'2B, 6 and 7','lab-b','middle')+T(X(105),Y(52),'as one bundle','lab-b','middle');
      t+=T(X(P.W/2),Y(P.H)+22,'no attic box, no splice','warn');
      return draw(Y(P.H)+34,'The attic from above, north up: cable B, 6 and 7 from above the panel to the range wall as one bundle',b+t);};
    const runs=()=>{const F=rFrame(3.4,92,{hoodLabel:false}),{X,Y,R}=F;let b=F.b,t=F.t;
      b+=R(f.range.start_in,f.range.end_in,CUTB.block,86,'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.4"');
      b+=F.box(W1.start,HW,true,'#c9d3d1')+F.box(W2.start,HW,true,'#c9d3d1')+F.box(CAB.station_in,CAB.aff_in,false,'#c9d3d1');
      b+=holes(X(W1.start),Y(CUTB.start),X(W2.start),Y(CUTB.start));
      t+=T(X(33),Y(CUTB.block+6),'skip: hood blocking,','warn')+T(X(33),Y(CUTB.block+1.6),inch(CUTB.block)+' and up','warn');
      t+=T(X(33),Y(CUTB.start)-10,inch(CUTB.start)+' up','big')+T(X(33),Y(CUTB.start)+22,'cable B','lab-b');
      return draw(Y(0)+14,'Range wall, face on: the level run for cable B at 44 inches, below the hood blocking',b+t);};
    const pts=F=>{const {X,Y}=F,top=100;return {
      b1:[[X(W1.start-1.6),Y(top)],[X(W1.start-1.6),Y(HW+1.4)]],
      b2:[[X(W1.start+2.25),Y(HW)],[X(W2.start-2.25),Y(HW)]],
      c6:[[X(CAB.station_in),Y(top)],[X(CAB.station_in),Y(CAB.aff_in+2.25)]],
      c7:[[X(HB.station_in),Y(top)],[X(HB.station_in),Y(HB.aff_in+1.4)]],
      em:[[X(COND.at),Y(top)],[X(COND.at),Y(COND.up+2)]]};};
    const pull=()=>{const F=rFrame(3.2,100),{X,Y}=F,P=pts(F);let b=F.b,t=F.t;
      b+=conduit(P.em);
      b+=cable(P.b1,'yellow',6)+cable(P.b2,'yellow',6)+cable(P.c6,'white',6)+cable(P.c7,'white',6);
      b+=F.box(W1.start,HW,true)+F.box(W2.start,HW,true)+F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      b+=badge(X(W1.start-1.6),Y(72),'2B')+badge(X(CAB.station_in),Y(72),'6')+badge(X(HB.station_in),Y(94),'7');
      t+=T(X(33),Y(HW)-8,'2B · second cable','lab-b');
      t+=T(X(COND.at)-6,Y(58),'empty','lab','end')+T(X(COND.at)-6,Y(52.2),'conduit','lab','end');
      t+=T(X(A)+6,Y(97),'from the','ctx','start')+T(X(A)+6,Y(92),'attic','ctx','start');
      return draw(Y(0)+14,'Range wall, face on: cable B, 6 and 7 from the attic to their boxes, and the empty conduit',b+t);};
    const chk=()=>{const F=rFrame(4.5,50,{rangeLabel:false}),{X,Y}=F;let b=F.b,t=F.t;const top=50;
      b+=conduit([[X(COND.at),Y(top)],[X(COND.at),Y(COND.up+2)]]);
      b+=cable([[X(W1.start-1.6),Y(top)],[X(W1.start-1.6),Y(HW+1.4)]],'grey')+cable([[X(W1.start+2.25),Y(HW)],[X(W2.start-2.25),Y(HW)]],'grey');
      b+=cable([[X(CAB.station_in),Y(top)],[X(CAB.station_in),Y(CAB.aff_in+2.25)]],'grey');
      b+=F.box(W1.start,HW,true)+F.box(W2.start,HW,true)+F.box(CAB.station_in,CAB.aff_in,false);
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=check(X(12),Y(48),'at their marks','start');
      t+=check(X(19)+ESX(14),Y(31),'conduit','start')+T(X(19)+ESX(14),Y(27),'empty,','lab-b','start')+T(X(19)+ESX(14),Y(23),'string in','lab-b','start');
      t+=check(X(53.2),Y(31),'outlet','start')+T(X(53.2),Y(27),'low, here','lab-b','start');
      t+=check(X(0.6),Y(31),'labels','start')+T(X(0.6),Y(27),'both ends','lab-b','start');
      return draw(Y(0)+14,'Range wall, face on, lower part: what to check before moving on',b+t);};
    return sheet('g-go4-plan',
      opener(4,'Range wall: across the attic, the boxes and the hood',cue4,[T_NOTE],panelMini([2,6,7],{2:'Cable B',6:'Range',7:'Hood'}),'The breakers for this part: 2 (Counter #2, cable B), 6 and 7.')+
      action(4,1,'Mark the counter boxes.','Sources: goes.js FIELD West 1 and West 2 positions (4 to 14, start 9; 52 to 62, start 57; 44 up); plan data W1, W2; CURRENT-DECISIONS (counter outlets sideways).',
        ['Measure north from the south step.',
         '<b>West 1</b>: '+fin(W1.start)+' in, center '+fin(HW)+' in above the floor, sideways.',
         '<b>West 2</b>: '+fin(W2.start)+' in, same height, sideways.',
         'If a stud is on your mark, slide the box to the stud’s side: West 1 can sit '+span(W1.min,W1.max)+' in, West 2 '+span(W2.min,W2.max)+' in.'],
        cue4,markCounter(),'Light band: where a box can slide if a stud is on the mark.'))+
    sheet('g-go4-boxes',
      action(4,2,'Mark the range outlet and the boxes behind the range.','Sources: goes.js FIELD Range outlet, in the right base (50 to 64, start 52, 12 to 20 up, start 12, back wall of the right base; the range plugs in here; 4 ft cord, Viking manual pages 8 and 12; cord band 4 3/8 high along the floor of the opening, page 13), Range-wall conduit and covered box (about 42, 6 up, empty 1 in EMT, pull string); plan data RG-CAB, HD-1 (35 1/4, 84 1/2, existing); Tisa ruling 2026-12-09 (no outlet behind the range).',
        ['<b>Range outlet</b>: '+fin(CAB.station_in)+' in, on the back wall of the right base, center '+fin(CAB.aff_in)+' in up. The range plugs in here: its 4 ft cord comes into the right base low on its side. If a stud is on the mark it can sit '+span(RC.min,RC.max)+' in.',
         'No outlet behind the range.',
         '<b>Hood box</b>: already in; leave it.',
         '<b>Future range box</b>: a covered metal box about '+fin(COND.at)+' in, '+fin(COND.up)+' in up, on an empty 1 in conduit from the attic.'],
        cue4,markBack(),'Grey: the hood box that is already in. Dotted: the range cord.'))+
    sheet('g-go4-attic',
      action(4,3,'Cross the attic with the bundle.','Sources: electrical/SPEC attic runs and attic limits (cable B, 6 and 7 up together, across the attic unbroken, no attic box, no splice; hole sizes on the electrician end page; diagonal where shorter or along the joists; nothing into the roof deck); goes.js guidedWest (one knockout, one top plate hole; 2B left base bay, 7 inside the chimney cover, 6 right base bay); FIELD Attic path for the bundle; fire caulk.',
        ['Cable B, 6 and 7 go up together through one hole in the top plate above the panel, cross the attic as one bundle and drop into the range wall: 2B into the bay over the left base, 7 inside the chimney cover to the hood box, 6 into the bay over the right base.',
         'On the diagonal where it is shorter, or along the joists.',
         'No attic box and no splice on these three. Nothing goes into the roof deck. Fire caulk in the top plate hole once all three are through.'],
        'The attic from above, north up. The fridge wall is on the right.',attic(),'Solid: the diagonal. Dashed: along the joists.'))+
    sheet('g-go4-runs',
      action(4,4,'Drill the level run.','Sources: goes.js FIELD Cable B cut-over (40 to 48, start 44, below the hood blocking at 68); plan data bore bands west (hood blocking 68 to 86); FIELD (clear of the gas outlet).',
        ['<b>Cable B</b>: level at '+fin(CUTB.start)+' in behind the range, from West 1 to West 2.',
         'Skip the hood blocking, '+fin(CUTB.block)+' in and up. Find the gas pipe first and keep the holes clear of it.'],
        cue4,runs(),'Dotted lines: where the holes go.')+
      action(4,5,'Pull the cables (yellow 12/2, white 14/2).','Sources: plan data routes 2, 6, 7; goes.js guidedWest pull (cable B down into West 1, a second piece at 44 to West 2; 6 down into the range outlet box in the right base; 7 inside the chimney cover to the hood box; no attic box, no splice); FIELD Range-wall conduit (empty, pull string); 36 in coil, staples within 8 in, labels.',
        ['<b>Cable B</b> '+f.pill(2)+': down into West 1, then a second cable level at '+fin(CUTB.start)+' in to West 2.',
         '<b>Circuit 6</b> '+f.pill(6)+': down into the range outlet box in the right base.',
         '<b>Circuit 7</b> '+f.pill(7)+': down inside the chimney cover to the hood box.',
         'The empty conduit: from the attic down to the future range box, a pull string in it. Leave a '+fin(COIL)+' in coil at the panel and label both ends.'],
        cue4,pull(),'The number on each cable is its circuit.'))+
    sheet('g-go4-check',
      action(4,6,'Check before moving on.','No new numbers. Source: goes.js guidedWest check.',
        ['Boxes at their marks; the range outlet low in the right base, near the range side; fire caulk in the top plate hole; the conduit empty with a pull string; labels on both ends.'],
        cue4,chk(),''));
  }

  /* =============================== Part 5 · Kitchen lights =============================== */
  function part5(d){
    const f=facts(d),sw=f.dev('SW-ENTRY'),lm=f.dev('L1-MAIN'),pd=f.dev('T1-T2-T3');
    const SINK=pd.stations_from_se_in[0],OUT=pd.offset_from_south_wall_in,ceil=f.ceil;
    const st=f.strip,pc=f.bay,canTop=st.aff_top_in;
    const cue5='You’re facing the entry wall. The NE corner is on your right.';
    const cueE='You’re facing the fridge wall. The SE corner is on your right.';
    /* A1: the fridge wall above the counter, face on, equal scale; the attic drawn above the ceiling line as a band, not to scale in height */
    const atticBox=()=>{
      const AT=84,Wl=wall({k:3.6,s0:0,s1:46,hmin:50,hmax:ceil,dir:'rtl',ox:66,oy:34+AT});const {X,Y,R}=Wl;
      let b=Wl.base,t='';const top=Y(ceil),deck=top-AT+8,by=top-30;
      b+=rect(X(46),deck,X(0)-X(46),top-deck,'fill="#f4f1e6"')+line(X(46),deck,X(0)+40,deck,'stroke="#7a5a2a" stroke-width="3"')+line(X(46),top,X(0),top,'stroke="#123f37" stroke-width="2.4"');
      b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,canTop,'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="6 4"');
      b+=line(X(46),Y(50),X(0),Y(50),'stroke="#9fb0ac" stroke-width="1.2" stroke-dasharray="4 4"')+Wl.corner;
      /* the row of boxes from Part 1, seen from the kitchen (north on the left): stations from SE = 13 in + inches north
         of the panel's south end. A 6.5, C 15.6 (set higher), B 20.15, D 26.1, the light box 31.3; cable 1 leaves the
         panel top at 24.8. */
      const sq=(sv,sz,bot,extra)=>rect(X(sv)-sz*1.8,bot-sz*3.6,sz*3.6,sz*3.6,extra);
      for(const [sv,sz,bot] of [[6.5,4.6875,by+8.5],[20.15,6,by+8.5],[26.1,4.6875,by+8.5],[15.6,6,by-16]])b+=sq(sv,sz,bot,'rx="2" fill="none" stroke="#69817b" stroke-width="1.2" stroke-dasharray="4 3"');
      b+=cable([[X(24.8),Y(canTop)],[X(24.8),by+18],[X(31.3),by+18],[X(31.3),by+8.5]],'white',6);
      b+=sq(31.3,4.6875,by+8.5,'rx="2" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=ring(X(24.8),Y(100),'1');
      t+=T(X(0)+40,deck-8,'roof deck: nothing goes in','warn','end');
      t+=T(X(0)+6,top+16,'ceiling','ctx','start');
      t+=T(X(st.s_from_se_end_in)-6,Y(68),'panel, behind','lab','end')+T(X(st.s_from_se_end_in)-6,Y(63),'this wall','lab','end');
      t+=T(X(24.8)-18,Y(100)+5,'cable 1','lab-b','end');
      t+=T(X(0),Y(50)+20,'SE corner','lab-b','end')+T(X(46),Y(50)+20,'north','ctx','start');
      t+=T(X(46)+4,by-22,'light box','lab-b','start');
      return draw(Y(50)+30,'Fridge wall above the counter, face on, SE corner on the right, with the attic above the ceiling: the attic light box at the north end of the row of boxes above the panel',b+t);
    };
    const entry=()=>{
      const F=wall({k:3.6,s0:0,s1:60,hmax:84,dir:'rtl',ox:70,oy:34}),{X,Y}=F;let b=F.base,t='';
      b+=F.band(LT.entryMin,LT.entryMax,sw.aff_in,3.4)+F.box(sw.station_in,sw.aff_in,false,'#0c6862',4);
      b+=F.floor+F.corner;
      b+=F.vdim(50,0,sw.aff_in);t+=T(X(50)-6,Y(24),inch(sw.aff_in),'big','end');
      t+=T(X(LT.entryMax)-6,Y(sw.aff_in+2.5),'entry box,','lab-b','end')+T(X(LT.entryMax)-6,Y(sw.aff_in-2.5),'two dimmers','lab-b','end');
      t+=T(X((LT.entryMin+LT.entryMax)/2),Y(sw.aff_in-3.4)+17,span(LT.entryMin,LT.entryMax)+'″','lab');
      t+=T(X(0),22,'NE corner','lab-b','end')+T(X(60),22,'west','ctx','start')+T(X(0)+6,Y(60),'hallway','ctx','start');
      const tp=F.tape(Y(0)+30,[{s:sw.station_in,text:inch(sw.station_in)}],'from the NE corner');
      return draw(Y(0)+70,'Entry wall, face on, NE corner on the right: the entry box, 6 inches from the corner and 48 inches up',b+tp.b+t+tp.t);
    };
    const ceilingMarks=()=>{
      const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      const mx=P.W-lm.east_west_x_in,my=P.H-lm.south_north_y_in,px=P.W-SINK,py=P.H-OUT,mv=LT.mainMove;
      b+=rect(X(mx-mv),Y(my-mv),2*mv*P.k,2*mv*P.k,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
      b+=rect(X(px)-6,Y(P.H-LT.pendMax),12,(LT.pendMax-LT.pendMin)*P.k,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
      b+=lamp(X(mx),Y(my))+lamp(X(px),Y(py));
      b+=line(X(mx)+10,Y(my),X(P.W),Y(my),DIM)+line(X(mx),Y(my)+10,X(mx),Y(P.H),DIM);
      t+=T((X(mx)+X(P.W))/2,Y(my)-8,inch(lm.east_west_x_in),'big')+T(X(mx)-8,(Y(my)+Y(P.H))/2+8,inch(lm.south_north_y_in),'big','end');
      t+=T(X(mx),Y(my-mv)-10,'main light','lab-b');
      const dy=Y(P.H)+18;
      b+=line(X(px),Y(py)+9,X(px),dy+6,'stroke="#35524d" stroke-width="1" stroke-dasharray="3 3"')+line(X(px),dy,X(P.W),dy,DIM);
      t+=T((X(px)+X(P.W))/2,dy+24,inch(SINK)+' from the SE corner','lab-b');
      t+=T(X(px)-12,Y(py)+5,inch(OUT)+' out','lab-b','end')+T(X(px),Y(py)-22,'pendant','lab-b');
      return draw(dy+34,'The kitchen from above, north up: the main light 58 inches from the fridge wall and 75 inches from the sink wall; the pendant 87 inches from the SE corner, 13 inches out',b+t);
    };
    const runsPlan=()=>{
      const P=plan(f);let b=P.b,t=P.t;const {X,Y}=P;
      const ax=P.W-5,ay=P.H-pc,ex=P.W-sw.station_in,ey=4,mx=P.W-lm.east_west_x_in,my=P.H-lm.south_north_y_in,px=P.W-SINK,py=P.H-OUT;
      b+=path([[X(ax),Y(ay)],[X(ax),Y(ey)],[X(ex),Y(ey)]],'stroke="#0c6862" stroke-width="3"');
      b+=path([[X(ex),Y(ey)],[X(mx),Y(my)]],'stroke="#0c6862" stroke-width="3"')+path([[X(ex)-3,Y(ey)],[X(px),Y(py)]],'stroke="#0c6862" stroke-width="3"');
      b+=sq(X(ax),Y(ay),'#0c6862',14)+sq(X(ex),Y(0)+2,'#0c6862',14)+lamp(X(mx),Y(my))+lamp(X(px),Y(py));
      b+=ring(X(ax)-16,Y(60),'2')+ring((X(ex)+X(mx))/2+12,(Y(ey)+Y(my))/2-6,'3')+ring((X(ex)+X(px))/2-14,(Y(ey)+Y(py))/2+8,'4');
      t+=T(X(ax)-12,Y(ay)+24,'attic box','lab-b','end');
      t+=T(X(ex)-16,Y(0)-8,'entry box','lab-b','end');
      t+=T(X(mx)-14,Y(my)+5,'main light','lab-b','end')+T(X(px)+14,Y(py)-4,'pendant','lab-b','start');
      t+=T(X(P.W/2),Y(P.H)+22,'never cut a joist','warn')+T(X(P.W/2),Y(P.H)+40,'nothing into the roof deck','warn');
      return draw(Y(P.H)+50,'The attic from above, north up: cable 2 along above the fridge wall to the entry wall; cables 3 and 4 from the entry wall to the two lights',b+t);
    };
    /* the four cables as a diagram, not to scale */
    const runPic=(grey,checks)=>{
      let b='',t='';const deck=30,ceil0=150;
      const col=grey?'grey':'white';
      b+=rect(10,deck,340,ceil0-deck,'fill="#f4f1e6"')+line(10,deck,350,deck,'stroke="#7a5a2a" stroke-width="3"')+line(10,ceil0,350,ceil0,'stroke="#123f37" stroke-width="2.4"');
      b+=rect(20,196,52,44,'rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"');
      b+=cable([[46,196],[46,92]],col,6)+cable([[58,80],[312,80],[312,214]],col,6);
      b+=cable([[300,214],[300,110],[132,110],[132,176]],col,6)+cable([[290,214],[290,136],[214,136],[214,158]],col,6);
      b+=rect(34,68,24,24,'rx="3" fill="#0c6862" stroke="#fff" stroke-width="1.5"')+rect(282,214,38,40,'rx="3" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=lamp(214,166)+'<path d="M120 192 L144 192 L138 176 L126 176 Z" fill="#fff" stroke="#0c6862" stroke-width="2.4"/>';
      if(!grey)b+=ring(46,172,'1')+ring(180,80,'2')+ring(252,136,'3')+ring(172,110,'4');
      t+=T(46+ESX(-3),262,'panel','lab-b');
      if(!checks){
        t+=T(64,64,'attic light box','lab-b','start')+T(276,240,'entry box,','lab-b','end')+T(276,258,'two dimmers','lab-b','end');
        t+=T(214,194,'main light','lab-b')+T(132,214,'pendant','lab-b');
        t+=T(344,48,'attic','ctx','end')+T(173,168,'ceiling','ctx');
      }else{
        t+=check(64,64,'cover reachable','start')+check(350,276,'48″ up, in its range','end');
        t+=check(132+ESX(8),232,'on 87″,','middle')+T(132+ESX(8),250,'fixed to wood','lab-b','middle')+check(344,48,'labels on both ends','end');
        t+=check(280,196,'fire caulk','end')+T(280,214,'in the plate holes','lab-b','end');
      }
      return draw(checks?290:272,'Diagram, not to scale: cable 1 up from the panel to the attic box, cable 2 across and down to the entry box, cables 3 and 4 back up to the main light and the pendant',b+t);
    };
    return sheet('g-go5-run',
      opener(5,'Kitchen lights: the attic box, the entry dimmers and two ceiling lights',cue5,['The lights are their own pass, after the outlet circuits. One circuit, 8, and four cables.',T_NOTE],panelMini([8],{8:'Lights'}),'The breaker for this part: 8.')+
      action(5,1,'Set the attic light box.','Sources: go-lights.js FIELD Attic light box (directly above the Dining Subpanel, on a joist side or on blocking, within 12 in either way along the fridge wall; above the insulation, top at least 1 1/2 in below the roof deck; reachable) and placement (4-11/16 in square metal box, 2-1/8 in deep, no ring, blank cover; Tisa 2026-12-09: all junction boxes metal, box sizes by the math); cableTable cable 1 (breaker 8 straight up, through the top plate, its own hole from Part 1).',
        ['From the attic: at the north end of the row of boxes above the panel (Part 1), on the same board, a 4-11/16 in square metal box, 2-1/8 in deep, with a blank cover.',
         'Above the insulation, its top at least '+fin(LT.deck)+' in below the roof deck. Keep the cover where a person can reach it.',
         '<b>Cable 1</b> goes straight up from the top of the panel, through its own hole from Part 1, into this box.'],
        cueE,atticBox(),'Dashed: the conduit boxes from Part 1. The attic is drawn shorter than it is.'))+
    sheet('g-go5-boxes',
      action(5,2,'Mark the entry box.','Sources: go-lights.js FIELD Entry dimmer box (4 to 10 west of the NE corner, nearest stud, plate clear of the corner trim; center 48 up; start 6) and placement (deep 2-gang plastic, upright, two plain dimmers); plan data SW-ENTRY (6, 48).',
        ['<b>Entry box</b>: '+fin(sw.station_in)+' in west of the NE corner, center '+fin(sw.aff_in)+' in above the floor, upright, a deep 2-gang box for two dimmers.',
         'On the nearest stud, '+span(LT.entryMin,LT.entryMax)+' in from the corner, with the plate clear of the corner trim. It is the first thing the right hand finds walking in from the hallway.'],
        cue5,entry(),'Light band: where the box can sit.'))+
    sheet('g-go5-ceiling',
      action(5,3,'Mark the two ceiling boxes.','Sources: go-lights.js FIELD Main ceiling light box (58 west of the fridge wall, 75 north of the south wall, within 6 in any direction, on a joist side or blocking, never cut a joist) and Pendant box (87 west of the SE corner on the sink center, not moved; 12 to 14 out from the finished south wall; blocking between joists); plan data L1-MAIN, T1-T2-T3.',
        ['<b>Main light</b>: '+fin(lm.east_west_x_in)+' in west of the fridge wall, '+fin(lm.south_north_y_in)+' in north of the sink wall. It can move up to '+fin(LT.mainMove)+' in any way to land beside a joist.',
         '<b>Pendant</b>: '+fin(SINK)+' in west of the SE corner, on the sink center, '+fin(OUT)+' in out from the finished sink wall ('+span(LT.pendMin,LT.pendMax)+'). '+fin(SINK)+' in does not move.',
         'Set each box on a joist side, or on blocking where the mark falls between joists. The pendant box holds a hanging light: fix it to wood. Never cut a joist.'],
        'The kitchen from above, north up. The fridge wall is on the right.',ceilingMarks(),'Light square: where the main light can move.'))+
    sheet('g-go5-pull',
      action(5,4,'Cross the attic.','Sources: go-lights.js cableTable and FIELD Attic path of each run (cable 2 above the fridge wall then down the entry wall; 3 and 4 straight or diagonal, whichever is shorter; never cut or notch a joist; nothing into the roof deck) and Holes through the top plate of the entry wall (one hole for the three; fire caulk). Hole sizes on the electrician end page; run paths as drawn, held for the owner.',
        ['<b>Cable 2</b>: from the attic box, along above the fridge wall to the entry wall, then down into the entry box.',
         '<b>Cables 3 and 4</b>: from the entry box back up, each to its light, straight or on the diagonal, whichever is shorter.',
         'Cables 2, 3 and 4 share one hole in the top plate of the entry wall; fire caulk it. Never cut a joist; nothing goes into the roof deck.'],
        'The attic from above, north up. The fridge wall is on the right.',runsPlan(),'Joists are not drawn: find them from the attic.')+
      action(5,5,'Pull the four cables ('+f.word(8)+').','Sources: plan data route 8 (white 14/2, 15 A AFCI); go-lights.js cableTable (1 panel to attic box; 2 attic box to entry box; 3 entry box to main light; 4 entry box to pendant) and the label list; joinTable (the split is at the entry box).',
        ['<b>All four</b> '+f.pill(8)+', all on circuit 8: <b>1</b> panel to attic box, <b>2</b> attic box to entry box, <b>3</b> entry box to main light, <b>4</b> entry box to pendant.',
         'Label both ends as you pull: 1 panel, 2 entry feed, 3 main light, 4 pendant. Cables 3 and 4 look the same in the entry box.',
         'Leave a '+fin(COIL)+' in coil at the panel.'],
        'The four cables, as a diagram.',runPic(false,false),'Diagram, not to scale. The ringed numbers are the cable numbers.'))+
    sheet('g-go5-check',
      action(5,6,'Check before moving on.','No new numbers. Source: go-lights.js guidedLights check.',
        ['Four cables, labeled at both ends. The attic box above the panel, its cover reachable. The entry box '+fin(sw.aff_in)+' in up, inside its range. The pendant box on '+fin(SINK)+' in, fixed to wood. Fire caulk in every top plate hole.'],
        'The four cables, as a diagram.',runPic(true,true),'Diagram, not to scale.'));
  }

  /* =============================== Part 6 · Before the walls close =============================== */
  const ALL8=[1,2,3,4,5,6,7,8];
  const DIR={1:'Counter #1',2:'Counter #2',3:'Fridge',4:'Dishwasher',5:'Disposal',6:'Range',7:'Hood',8:'Lights'};
  function boxesPlan(f,P){
    /* every kitchen wall box from Parts 2 to 5, from the plan data, as small squares; the two lights as circles */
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
    const walk=()=>{const P=plan(f);let b=P.b+boxesPlan(f,P),t=P.t;const {X,Y}=P;
      t+=check(X(P.W)-12,Y(P.H/2)+5,'fridge wall','end')+check(X(P.W)-12,Y(P.H-f.bay)-14,'panel','end');
      t+=check(X(P.W/2+18)+ESX(20),Y(P.H)-16,'sink wall','middle')+check(X(P.W-P.N)+12,Y(P.A/2)+5,'range wall','start');
      t+=check(X(P.W-P.N/2),Y(0)+24,'entry wall','middle')+check(18,Y(30),'attic','start');
      return draw(Y(P.H)+14,'The kitchen from above, north up: every wall and the attic get one walk before cover; squares are boxes, circles are ceiling lights',b+t);};
    const photo=()=>{let b='',t='';
      b+=rect(70,14,220,300,'rx="22" fill="#fffefa" stroke="#123f37" stroke-width="3"')+rect(84,40,192,240,'fill="#eef3f1" stroke="#9fb0ac" stroke-width="1.2"');
      b+=line(98,40,98,280,'stroke="#123f37" stroke-width="3"')+line(84,268,276,268,'stroke="#123f37" stroke-width="3"');
      b+=rect(176,124,36,22,'rx="2" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=rect(98,176,96,14,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"')+rect(240,146,14,122,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"');
      for(let x=108;x<194;x+=12)b+=line(x,176,x,182,'stroke="#5a4700" stroke-width="1.2"');
      for(let y=258;y>146;y-=12)b+=line(240,y,246,y,'stroke="#5a4700" stroke-width="1.2"');
      t+=T(194,112,'one box','lab-b')+T(146,206,'along the wall','lab','middle')+T(232,242,'up from','lab','end')+T(232,260,'the floor','lab','end');
      t+=T(104,58,'corner','ctx','start')+T(180,300,'floor','ctx','middle');
      return draw(324,'Diagram: one photo per box, with a tape along the wall from the corner and a tape up from the floor in the shot',b+t);};
    const asks=()=>{const P=plan(f,{panel:false});let b=P.b,t=P.t;const {X,Y}=P;
      b+=line(X(P.W-P.N),Y(0),X(P.W),Y(0),'stroke="#a84519" stroke-width="7"')+line(X(0),Y(P.A),X(P.W-P.N),Y(P.A),'stroke="#a84519" stroke-width="7"');
      t+=T(X(P.W-P.N/2),Y(0)+26,'entry wall: outlet or none?','warn')+T(X(2),Y(P.A)+24,'step wall:','warn','start')+T(X(2),Y(P.A)+42,'outlet or none?','warn','start');
      return draw(Y(P.H)+14,'The kitchen from above, north up: the entry wall and the step wall, where the owner decides one outlet or none',b+t);};
    return sheet('g-go6-check',
      opener(6,'Before the walls close: one walk, then photos',cue6,['Nothing is covered until every line here is true and photographed.',T_NOTE],panelMini(ALL8),'Every kitchen circuit, 1 to 8.')+
      action(6,1,'Walk every wall.','Sources: goes.js WALL_CHECKS (panel, fridge wall, south wall, range wall, attic) and guidedBeforeClose; go-lights.js check. Hole sizes, plates and staples on the electrician end page.',
        ['<b>Panel</b>: each cable in its marked knockout, coiled '+fin(COIL)+' in and labeled; four conduits, each in its own covered box; fire caulk in the top plate holes; nothing screwed into the strip behind the panel.',
         '<b>Fridge wall</b>: East 1, East 2 and the fridge outlet at their marks; circuits 1 and 3 level in their own holes.',
         '<b>Sink wall</b>: South 1, South 2 and the under-sink box; the '+fin(ROW.start)+' in row level through the corner; the under-sink box east of the drain, never behind the dishwasher.',
         '<b>Range wall</b>: West 1 and West 2 set to finish flush with the tile; the range outlet low in the right base, near the range side; the conduit empty with a pull string, its box covered.',
         '<b>Entry wall and attic</b>: the entry box at '+fin(f.dev('SW-ENTRY').aff_in)+' in; the bundle unbroken across the attic; every light cable labeled.',
         'Every box inside its range. Write the measurement on the stud beside it.'],
        'The kitchen from above, north up. The fridge wall is on the right.',walk(),'Squares are boxes; circles are ceiling lights.'))+
    sheet('g-go6-photos',
      action(6,2,'Photograph before you cover.','Source: goes.js builderBeforeClose photo record.',
        ['Each wall in full, then each box close up with a tape in the shot: along the wall from the corner, and up from the floor.',
         'Also the SE corner holes, the top and bottom of the panel, and the bundle at the top plate in the attic.',
         'Name each photo by wall and box, and keep them with the plan.'],
        'One photo per box, as a diagram.',photo(),'')+
      action(6,3,'Ask the owner about two walls.','Sources: goes.js OWNER Outlet on the north (entry) wall and Outlet on the step wall (one outlet, or none where cabinets cover the wall); guidedBeforeClose (outside a range: do not cover, fix or ask the owner).',
        [ask('before the entry wall closes: one outlet midway along it, or none where cabinets cover it.'),
         ask('before the step wall closes: one outlet near the step corner, or none.'),
         'Something outside its range? Don’t cover it: fix it, or ask the owner.'],
        'The kitchen from above, north up. The fridge wall is on the right.',asks(),'Orange: the two walls the owner decides.'));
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
      return draw(Y(P.H)+34,'The kitchen from above, north up: the six counter outlets, East 1 and 2, South 1 and 2, West 1 and 2',b+t);};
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
      return draw(240,'Diagram, not to scale: the fridge outlet, a plain 20 amp outlet; the under-sink box, a 20 amp GFCI outlet for the dishwasher on the left and a 15 amp GFCI outlet for the disposal on the right',b+t);};
    const rangeDevices=()=>{
      const k=4.5,Wl=wall({k,s0:0,s1:A,hmax:50,dir:'ltr',ox:(VW-A*k)/2,oy:34});const {X,Y,R}=Wl;let b=Wl.base,t='';
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=Wl.floor+Wl.corner;
      b+=Wl.box(CAB.station_in,CAB.aff_in,false)+rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=T(X(0),22,'South step','lab-b','start')+T(X(A),22,'north','ctx','end');
      t+=T(X(COND.at)-10,Y(9),'future box:','lab-b','end')+T(X(COND.at)-10,Y(5),'blank cover','lab','end');
      t+=T(X(CAB.station_in-5),Y(25),'range outlet:','lab-b')+T(X(CAB.station_in-5),Y(21),'ask the owner','warn');
      t+=T(X(28),Y(30),'range','ctx');
      return draw(Y(0)+14,'Range wall, face on, lower part: the range outlet in the right base and the future range box',b+t);};
    const pendant=()=>{
      const k=2.8,S1=110,Wl=wall({k,s0:0,s1:S1,hmax:f.ceil,dir:'ltr',ox:28,oy:34});const {X,Y,R}=Wl;let b=Wl.base,t='';
      const UB=55.375,UT=95.375,CU=24,SH=f.win.start_in; /* corner upper and open shelves, as go-lights.js pendantElevation draws them */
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
      t+=T(X(12),Y(UT)-8,'corner upper','lab','middle')+T(X(12),Y(116),'nothing','warn','middle')+T(X(12),Y(116)+18,'hangs here','warn','middle');
      t+=T(X((CU+SH)/2),Y(UB+20),'shelves','lab','middle')+T(X(SINK)+ESX(-8),Y(f.ceil)+26,'pendant','lab-b','start');
      t+=T(X(0),22,'SE corner','lab-b','start')+T(X(S1),22,'west','ctx','end');
      const tp=Wl.tape(Y(0)+30,[{s:SINK,text:inch(SINK)}],'from the SE corner');
      return draw(Y(0)+70,'Sink wall, face on, SE corner on the left: the pendant on the sink center at 87 inches, shade bottom 68 inches up, clear of the corner upper and the shelves',b+tp.b+t+tp.t);};
    return sheet('g-go7-devices',
      opener(7,'Devices after close-in: outlets, lights, breakers and tests',cue7,['After the walls are closed and finished.',T_NOTE],panelMini(ALL8),'Every kitchen circuit, 1 to 8.')+
      action(7,1,'Put in the counter outlets.','Sources: goes.js DEVICES (East 1, East 2, South 1, South 2, West 1, West 2: 20 A GFCI outlets, horizontal; West 1 and 2 fronts flush with the tile) and builderDevices plates; CURRENT-DECISIONS (counter outlets sideways). Wiring on the electrician end page.',
        ['Six 20 A GFCI outlets, sideways, each with a sideways plate: East 1, East 2, South 1, South 2, West 1, West 2.',
         'On the range wall, West 1 and West 2 sit flush with the tile, the plates tight to it.'],
        'The kitchen from above, north up. The fridge wall is on the right.',counters(),''))+
    sheet('g-go7-outlets',
      action(7,2,'Put in the fridge and under-sink outlets.','Sources: goes.js DEVICES (fridge: plain 20 A, protected by the AFCI/GFCI breaker; under-sink left 20 A GFCI dishwasher, right 15 A GFCI disposal) and OWNER Disposal (air push button, or none); MODELS (fridge: its own grounded outlet, no extension cord).',
        ['<b>Fridge outlet</b>: a plain 20 A outlet, upright. The breaker protects it.',
         '<b>Under-sink box</b>: left, a 20 A GFCI outlet for the dishwasher; right, a 15 A GFCI outlet for the disposal.',
         ask('before setting up the disposal: a disposal worked by an air push button by the faucet, or no disposal. The right outlet goes in either way.')],
        'The two boxes, face on, as a diagram.',faces(),'')+
      action(7,3,'Put in the range-wall devices.','Sources: goes.js DEVICES (range outlet in the right base: (a) 15 A GFCI outlet or (b) plain 15 A outlet; hood wired straight in from the existing box; future range box blank cover, conduit empty) and OWNER Range protection.',
        ['<b>Range outlet</b>, in the right base: the range plugs in here.',
         '<b>Hood</b>: wired straight in from its box; the hood box stays.',
         '<b>Future range box</b>: a blank cover; the conduit stays empty.',
         ask('before you fit the range outlet: a GFCI outlet (suggested), or a plain outlet with an AFCI/GFCI breaker for circuit 6.')],
        'You’re facing the range wall. The south step is on your left.',rangeDevices(),''))+
    sheet('g-go7-lights',
      action(7,4,'Put in the dimmers and the lights.','Sources: go-lights.js OWNER Pendant fixture and Dimmer model; pendantLimits (one pendant on the sink center, 87; shade bottom 68 above the finished floor, 32 above the counter; nothing hangs between the SE corner and the window; clear of the shelf ends and the window trim); plan data SW-ENTRY (two plain dimmers: main light and pendant).',
        ['<b>Entry box</b>: two plain dimmers, one for the main light and one for the pendant. Label which is which.',
         ask('which dimmer model before buying: two plain dimmers, no hub, remote or sensor.'),
         '<b>Pendant</b>: on the sink center, '+fin(SINK)+' in from the SE corner. Shade bottom '+fin(SHADE)+' in above the floor, '+fin(SHADE-C0)+' in above the counter, clear of the shelves and the window trim.',
         ask('before hanging the pendant: the designer’s milk-glass pendant (not chosen yet), or a semi-flush light at the same spot.')],
        'You’re facing the sink wall. The SE corner is on your left.',pendant(),'Hatched: nothing hangs here.'))+
    sheet('g-go7-test',
      action(7,5,'Breakers on, then test.','Sources: goes.js DEVICE_RULES (breakers in the part 1 order; each GFCI outlet trips and resets; each AFCI breaker trips with its test button; the hood runs; panel directory) and guidedDevices check (fridge and range plug in and push back flush).',
        ['Breakers in the Part 1 order. Then test: each GFCI outlet trips and resets; each AFCI breaker trips with its test button; the hood runs; the fridge and the range plug in and push back flush.',
         'Write the panel directory: 1 Counter #1 (east counter), 2 Counter #2 (south and west counters), 3 fridge, 4 dishwasher, 5 disposal, 6 range, 7 hood, 8 kitchen lights.'],
        'You’re facing the Dining Subpanel from the dining room.',panelMini(ALL8,DIR),''));
  }

  /* =============================== Part 8 · End pages =============================== */
  const tbl=(head,rows)=>'<table class="stack"><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td data-label="'+esc(head[i])+'">'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';
  const endpage=(id,title,inner)=>'<div class="endpage" id="'+id+'"><p class="part-name">Kitchen electrical · Guided Plan · Part 8</p><h1>'+title+'</h1>'+inner+'</div>';
  const pw=s=>plain(String(s).replace(/,? never Romex/g,'')).replace(/ on LINE only/g,', each protecting only itself').replace(/\bLINE\b/g,'line side');
  function part8(d){
    const f=facts(d),legs=f.r(8).leg_cut_lengths_ft;
    const owner=tbl(['Choice','The options','Goes in either way','Part'],G.OWNER.map(o=>[o.what,pw(o.options),pw(o.same),String(o.go)]));
    const decided=tbl(['Decided','What it is','Part'],G.DECIDED.map(r=>[r[0],pw(r[1]),r[2]]));
    const models=tbl(['Item','Model','Manual','What it sets in this plan'],G.MODELS.map(r=>r.map(pw)));
    const limits=[
      'Holes drilled, never notched, centered in the stud. A steel nail plate wherever a hole edge is closer than 1 1/4″ to a stud face.',
      'Hole sizes: '+HOLE_ONE+' for one cable; '+HOLE_BUNDLE+' for the bundle (cable B, 6 and 7) through the attic joists.',
      'Cables per hole: the 30″ row, three (cable A, 4 and 5). The top plate above the panel, up to four 2-wire cables in one sealed hole (eight wires at 70%: 12/2 keeps 21 A, 14/2 keeps 17 1/2 A); five or more need another hole. The entry wall plate, cables 2, 3 and 4 in one hole (six wires at 80%: 14/2 keeps 20 A).',
      'Attic joists: holes at mid-height, 2″ or more from the top and the bottom, no wider than a third of the joist depth, away from where the joists rest on the walls. Never cut or notch a joist. Cables and boxes '+fin(LT.deck)+'″ or more below the roof deck; no screw into the roof deck. Guard strips beside a cable lying on the joists within 6′ of the hatch.',
      'Staples within '+fin(STAPLE)+'″ of each box and every 4 1/2′; two cables at most under one staple. Fire caulk in every top plate hole into the attic.',
      'Every outlet tamper-resistant. Each GFCI outlet protects only itself; the cable on to the next box joins ahead of it. Under the sink, the grounds of 4 and 5 join; their hots and neutrals never touch.',
      'Circuit 2: cable A and cable B join to breaker 2 in the panel. A handle lock on breaker 7 (hood).',
      'Future range: no cable now; later stranded THHN/THWN-2 in conduit all the way.'
    ];
    const lights=tbl(['Light cable','From and to','Plan length'],[['1','Panel to the attic light box','about '+legs.panel_to_attic_box+' ft'],['2','Attic light box to the entry box','about '+legs.attic_box_to_entry_dimmers+' ft'],['3','Entry box to the main light','about '+legs.dimmers_to_main_light+' ft'],['4','Entry box to the pendant','about '+legs.dimmers_to_pendant+' ft']]);
    const parts=tbl(['Part','Count'],G.PARTS.map(r=>r.map(pw))).replace('<table','<table class="parts"');
    const cue8='You’re facing the Dining Subpanel from the dining room.';
    return sheet('g-go8-models',
      opener(8,'End pages: the owner’s choices, models and manuals',cue8,['Nothing here is new work. Keep these pages with the plan.'],panelMini(ALL8,DIR),'The kitchen circuits, 1 to 8.')+
      endpage('p8-owner','Still the owner’s choice',owner+'<p>Each is asked at its step. What goes in either way is built now.</p>'))+
    sheet('g-go8-decided',endpage('p8-decided','Decided, and the models',decided+'<h2>Models and manuals</h2>'+models))+
    sheet('g-go8-limits',endpage('p8-limits','For the electrician',ul(limits)))+
    sheet('g-go8-takeoff',endpage('p8-takeoff','Cable and parts',G.cableTakeoff(d).replace('<td data-label="From and to">See Part 5</td>','<td>Below</td>').replace('>See Part 5<','>Below<')+'<h2>Kitchen lights, circuit 8</h2>'+lights+'<p>White 14/2. Plan lengths; measure each path before cutting.</p><h2>Parts</h2>'+parts));
  }
  const ul=items=>'<ul>'+items.map(t=>'<li>'+t+'</li>').join('')+'</ul>';

  /* ---------- Spanish ----------
     The Spanish edition is not a second copy of the plan. guided(d,'es') builds the same sheets, drawings and numbers
     as the English, then swaps each printed English phrase for its Spanish from guided-words-es.js. A phrase is one
     run of text between block tags (a paragraph, a list item, a table cell, a heading, a drawing label, a title or an
     aria-label / data-label), with its bold kept in place. It is looked up with its numbers taken out ({n}) and its
     cable badges taken out ({pill}), so one entry serves every number; the numbers and badges go back in, in order
     ({0}, {1} ... when the Spanish needs another order). A phrase with no Spanish entry stops the build and lists
     what is missing, so an English change cannot reach the Spanish silently. The cable badges are built in Spanish
     ("Amarillo 12/2", "Blanco 14/2"); their colour and gauge come from builder.js as in English. */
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

  /* Spanish runs longer than English: on paper the Part 8 tables close up a little so each end page stays one sheet.
     render-editions.cjs adds this after guided.css in diy-es.html only. */
  const ES_PRINT_CSS='@media print{.endpage th,.endpage td{line-height:1.2;padding-top:1.5px;padding-bottom:1.5px}.endpage table{margin:3px 0}.endpage h2{margin:5px 0 1px}}';

  /* The whole Guided Plan, Parts 0 to 8, in work order: English, or the same plan in Spanish. */
  let LANG='en';
  function guided(d,l){
    if(l!=='en'&&l!=='es')throw Error('The Guided Plan is written in English and Spanish only');
    sheetNo=0;LANG=l;
    try{
      const html=[part0,part1,part2,part3,part4,part5,part6,part7,part8].map(fn=>fn(d)).join('');
      return l==='en'?html:toSpanish(html,require('./guided-words-es.js'));
    }finally{LANG='en';}
  }

  const API={guided,toSpanish,ES_PRINT_CSS,facts,part0,part1,part2,part3,part4,part5,part6,part7,part8,panelMini,plan,wall,sheet,opener,action,ask,draw,T,line,path,rect,cable,conduit,badge,ring,staple,holes,check,sq,lamp,span,inch,fin,plain,row,C,LT,COIL,STAPLE,HOLE_BUNDLE,HOLE_ONE,T_NOTE,DIM,ARROW,E1,E2,FR,CH,RUNS,S1,S2,SK,ROW,W1,W2,RC,CUTB,COND,CORD_BAND,
    resetSheets:()=>{sheetNo=0;}};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenGuided=API;
})(typeof window==='undefined'?globalThis:window);
