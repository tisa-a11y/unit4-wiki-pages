/* Kitchen electrical, R14.3 Guided Plan — drawing-led crew guide.
   Simple human titles ("Part 3: Sink Wall"), short scannable bullet lines (2–4 per step), and large equal-scale
   diagrams that carry all heights, distances, allowed site ranges, bit sizes, nail-plate rules and wire gauges
   directly on the SVG rather than burying numbers in prose blocks. */
(function(root){
  'use strict';
  const D=require('./artwork.js'),B=require('./builder.js'),G=require('./goes.js'),PH=require('./photos.js');
  const {esc,num}=D;
  const inch=n=>num(n)+'″';
  const span=(a,z)=>(num(a)+'–'+num(z)).replace(/[  ]/g,'');
  const fin=n=>num(n);
  const plain=s=>String(s).replace(/\bRomex\b/g,'cable');

  /* ---------- Facts from goes.js, go-lights.js and plan data ---------- */
  const row=what=>{const r=G.FIELD.find(f=>f.what===what);if(!r)throw Error('FIELD row missing: '+what);return r;};
  const C=what=>{const r=row(what);if(!r.ctl)throw Error('FIELD row has no ctl: '+what);return r.ctl;};
  const E1=C('East 1 position'),E2=C('East 2 position'),FR=C('Fridge outlet'),CH=C('Counter outlet heights'),RUNS=C('Runs for circuits 1 and 3');
  const S1=C('South 1 position'),S2=C('South 2 position'),SK=C('Under-sink box'),ROW=C('Drilled row height');
  const WP=C('West 1 and West 2 positions'),W1=WP.boxes[0],W2=WP.boxes[1];
  const RC=C('Range outlet, in the right base'),CUTB=C('Cable B cut-over, West 1 to West 2'),COND=C('Range-wall conduit and covered box');
  const CORD_BAND=4.375;
  const LT={atticEither:12,deck:1.5,entryMin:4,entryMax:10,mainMove:6,pendMin:12,pendMax:14};
  const COIL=36,STAPLE=8;
  const HOLE_BUNDLE='1″',HOLE_ONE='3/4″';
  const T_NOTE='Heights are from the finished floor (add t on bare wood).';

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

  /* ---------- SVG kit: 380 units wide, equal x and y scale inside each wall/room drawing ---------- */
  const VW=380;
  const ESX=n=>LANG==='es'?n:0;
  const r1=n=>Math.round(n*10)/10;
  const T=(x,y,s,cl,anchor='middle')=>'<text class="'+cl+'" x="'+r1(x)+'" y="'+r1(y)+'" text-anchor="'+anchor+'">'+esc(s)+'</text>';
  const line=(x1,y1,x2,y2,a)=>'<line x1="'+r1(x1)+'" y1="'+r1(y1)+'" x2="'+r1(x2)+'" y2="'+r1(y2)+'" '+a+'/>';
  const path=(pts,a)=>'<path d="'+pts.map((p,i)=>(i?'L':'M')+r1(p[0])+' '+r1(p[1])).join(' ')+'" fill="none" '+a+'/>';
  const rect=(x,y,w,h,a)=>'<rect x="'+r1(Math.min(x,x+w))+'" y="'+r1(Math.min(y,y+h))+'" width="'+r1(Math.abs(w))+'" height="'+r1(Math.abs(h))+'" '+a+'/>';
  const DEFS='<defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#35524d"/></marker>'+
    '<marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7.5" markerHeight="7.5" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#0c6862"/></marker>'+
    '<pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#f6dccb"/><line x1="0" y1="0" x2="0" y2="8" stroke="#c4704f" stroke-width="3"/></pattern></defs>';
  const draw=(h,label,body)=>'<svg role="img" aria-label="'+esc(label)+'" viewBox="0 0 '+VW+' '+r1(h)+'" xmlns="http://www.w3.org/2000/svg"><title>'+esc(label)+'</title>'+DEFS+body+'</svg>';
  const DIM='stroke="#35524d" stroke-width="1.5" marker-start="url(#ar)" marker-end="url(#ar)"';
  const ARROW='stroke="#0c6862" stroke-width="2.6" marker-end="url(#arw)"';
  const cable=(pts,kind,w=6.5)=>kind==='grey'?path(pts,'stroke="#b9c5c2" stroke-width="3" stroke-linejoin="round"'):
    path(pts,'stroke="'+(kind==='yellow'?'#6d5a10':'#4f5f5c')+'" stroke-width="'+w+'" stroke-linejoin="round"')+path(pts,'stroke="'+(kind==='yellow'?'#f2c418':'#ffffff')+'" stroke-width="'+r1(w*0.6)+'" stroke-linejoin="round"');
  const conduit=pts=>path(pts,'stroke="#35524d" stroke-width="5" stroke-linejoin="round"')+path(pts,'stroke="#e9eef0" stroke-width="2.6" stroke-dasharray="5 4"');
  const badge=(x,y,n)=>{const w=String(n).length>1?28:22;return rect(x-w/2,y-11,w,22,'rx="11" fill="#123f37" stroke="#fff" stroke-width="1.8"')+T(x,y+5.2,n,'num-in');};
  const ring=(x,y,n)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="11" fill="#fffefa" stroke="#123f37" stroke-width="2.2"/>'+T(x,y+5,n,'num-dk');
  const staple=(x,y,vertical=true)=>vertical?line(x-6,y,x+6,y,'stroke="#222" stroke-width="2.8"'):line(x,y-6,x,y+6,'stroke="#222" stroke-width="2.8"');
  const holes=(x1,y1,x2,y2)=>line(x1,y1,x2,y2,'stroke="#15766a" stroke-width="4" stroke-linecap="round" stroke-dasharray="0.1 8.5"');
  const check=(x,y,s,anchor='start')=>T(x,y,'✓ '+s,'lab-b',anchor);
  const pillBox=(x,y,w,h,fill='#fffefa',stroke='#b6c9c5')=>rect(x,y,w,h,'rx="5" fill="'+fill+'" stroke="'+stroke+'" stroke-width="1.2"');

  function wall(o){
    const k=o.k,X=o.dir==='rtl'?s=>o.ox+(o.s1-s)*k:s=>o.ox+(s-o.s0)*k,Y=h=>o.oy+(o.hmax-h)*k;
    const R=(sa,sb,h0,h1,a)=>rect(Math.min(X(sa),X(sb)),Y(h1),Math.abs(X(sb)-X(sa)),(h1-h0)*k,a);
    const box=(s,h,sideways,fill='#0c6862',w2=null)=>{const w=(w2||(sideways?4.5:2.75))*k,hh=(sideways?2.75:4.5)*k;return rect(X(s)-w/2,Y(h)-hh/2,w,hh,'rx="2" fill="'+fill+'" stroke="#fff" stroke-width="1.5"');};
    const band=(a,z,h,half)=>R(a,z,h-half,h+half,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');
    const vdim=(s,h0,h1)=>line(X(s),Y(h0),X(s),Y(h1),DIM);
    const base='<rect x="'+r1(Math.min(X(o.s0),X(o.s1)))+'" y="'+r1(Y(o.hmax))+'" width="'+r1(Math.abs(X(o.s1)-X(o.s0)))+'" height="'+r1((o.hmax-(o.hmin||0))*k)+'" fill="#fffefa"/>';
    const floor=(o.hmin||0)===0?line(X(o.s0),Y(0),X(o.s1),Y(0),'stroke="#123f37" stroke-width="2.8"'):'';
    const corner=line(X(o.s0),Y(o.hmin||0),X(o.s0),Y(o.hmax),'stroke="#123f37" stroke-width="2.8"');
    const tape=(ty,marks,label)=>{let b=line(X(o.s0),ty,X(o.send||o.s1),ty,'stroke="#123f37" stroke-width="1.8"')+line(X(o.s0),ty-7,X(o.s0),ty+7,'stroke="#123f37" stroke-width="2"'),t='';
      for(const m of marks){if(m.range){b+=line(X(m.range[0]),ty+5,X(m.range[1]),ty+5,'stroke="#123f37" stroke-width="1.8"')+line(X(m.range[0]),ty,X(m.range[0]),ty+8,'stroke="#123f37" stroke-width="1.8"')+line(X(m.range[1]),ty,X(m.range[1]),ty+8,'stroke="#123f37" stroke-width="1.8"');}
        else b+=line(X(m.s),ty,X(m.s),ty+8,'stroke="#123f37" stroke-width="1.8"');
        t+=T(m.x!=null?m.x:X(m.range?(m.range[0]+m.range[1])/2:m.s),ty+26,m.text,'big',m.anchor||'middle');}
      t+=T(X(o.s0),ty-8,label,'ctx',o.dir==='rtl'?'end':'start');
      return {b,t};};
    return {X,Y,R,box,band,vdim,base,floor,corner,tape,k};
  }

  function panelMini(lit,labels={},title='Subpanel'){
    const x0=146,w=88,y0=34,rh=16.5,cw=36;
    let b=rect(x0,y0,w,10*rh+8,'rx="4" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"'),t='';
    for(let r=0;r<10;r++)for(const side of [0,1]){
      const n=2*r+1+side,x=side?x0+w-6-cw:x0+6,y=y0+4+r*rh,on=lit.includes(n);
      b+=rect(x,y,cw,rh-3.5,'rx="2" '+(on?'fill="#0c6862" stroke="#0c6862"':'fill="#f1f3f2" stroke="#c2ccc9"'));
      b+='<text x="'+r1(x+cw/2)+'" y="'+r1(y+rh-5)+'" text-anchor="middle" style="font-size:13px;font-weight:'+(on?800:500)+';fill:'+(on?'#fff':'#98a6a2')+';stroke:none">'+n+'</text>';
      if(labels[n]){const ry=y+(rh-3.5)/2;
        b+=side?line(x0+w-6,ry,x0+w+4,ry,'stroke="#0c6862" stroke-width="1.8"'):line(x0-4,ry,x0+6,ry,'stroke="#0c6862" stroke-width="1.8"');
        t+=side?T(x0+w+7,ry+4.5,labels[n],'lab-b','start'):T(x0-7,ry+4.5,labels[n],'lab-b','end');}
    }
    t+=T(x0+w/2,14,title,'lab-b')+T(x0-6,28,'SOUTH','ctx','end')+T(x0+w+6,28,'NORTH','ctx','start');
    t+=T(x0+w/2,y0+10*rh+22,'seen from dining room','ctx')+T(x0+w/2,y0+10*rh+37,'(from the kitchen: north = left)','ctx');
    return draw(y0+10*rh+44,'Subpanel breaker map for this part',b+t);
  }

  function plan(f,o={}){
    const k=o.k||2.15,ox=o.ox||28,oy=o.oy||28,X=x=>ox+x*k,Y=y=>oy+y*k;
    const {W,H,N,A}=f,pts=[[W-N,0],[W,0],[W,H],[0,H],[0,A],[W-N,A]];
    let b='<polygon points="'+pts.map(([x,y])=>r1(X(x))+','+r1(Y(y))).join(' ')+'" fill="#fffefa" stroke="#123f37" stroke-width="2.8"/>',t='';
    const hy0=H-f.hall.end_in,hy1=H-f.hall.start_in;
    b+=line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#fffefa" stroke-width="5"')+line(X(W),Y(hy0),X(W),Y(hy1),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    b+=line(X(W-f.win.end_in),Y(H),X(W-f.win.start_in),Y(H),'stroke="#8fb6c6" stroke-width="5"');
    b+=line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#fffefa" stroke-width="5"')+line(X(W-f.door.end_in),Y(H),X(W-f.door.start_in),Y(H),'stroke="#8ea5a0" stroke-width="2" stroke-dasharray="5 4"');
    if(o.panel!==false)b+=rect(X(W)+1.5,Y(H-f.strip.s_from_se_end_in),6,(f.strip.s_from_se_end_in-f.strip.s_from_se_start_in)*k,'fill="#f3ceb3" stroke="#9f482b" stroke-width="1.4"');
    t+=T(16,20,'N ↑','lab-b','start');
    return {X,Y,k,b,t,W,H,N,A,E:s=>[W,H-s],S:s=>[W-s,H],Wr:s=>[W-N,A-s],Nw:s=>[W-s,0],at:(p)=>[X(p[0]),Y(p[1])]};
  }
  const sq=(x,y,fill='#0c6862',s=10)=>rect(x-s/2,y-s/2,s,s,'fill="'+fill+'" stroke="#fff" stroke-width="1.5"');
  const lamp=(x,y)=>'<circle cx="'+r1(x)+'" cy="'+r1(y)+'" r="7.5" fill="#fff" stroke="#0c6862" stroke-width="2.4"/>';

  /* ---------- Simple Part Titles & Scannable Page Components ---------- */
  const PART_NAMES=[
    'Part 0: Before You Start',
    'Part 1: Subpanel (Electrician Only)',
    'Part 2: Fridge Wall',
    'Part 3: Sink Wall',
    'Part 4: Range Wall',
    'Part 5: Kitchen Lights',
    'Part 6: Before Closing Walls',
    'Part 7: Outlets, Switches & Lights',
    'Part 8: Open Choices & Supplies'
  ];
  let sheetNo=0;
  const sheet=(id,inner)=>{sheetNo+=1;const m=/^g-go(\d)-/.exec(id),p=m?Number(m[1]):null,pn=p!=null?PART_NAMES[p]:'',el=p===1;
    const isOp=inner.includes('class="opener')||inner.includes('class="endpage');
    const cont=(!isOp&&p!=null)?'<div class="part-cont'+(el?' is-elec':'')+'"><span class="part-kicker'+(el?' is-elec':'')+'">'+pn+'</span> · Sheet '+sheetNo+(el?' · Electrician only':'')+'</div>':'';
    return '<section class="sheet" id="'+id+'"><div class="kicker"><span>1231 11th Avenue · Unit 4</span><span>'+(B.reviewSheet(LANG,id)?B.REVIEW_STATUS:'Issued for work · 10 Dec 2026')+'</span></div>'+cont+inner+'<footer><span>Kitchen electrical · Guided Plan'+(p!=null?' · '+pn:'')+'</span><span>Rev '+B.REV+' · Sheet '+sheetNo+'</span></footer></section>';};
  const PROG_SHORT=['0 Start','1 Subpanel (Elec)','2 Fridge','3 Sink','4 Range','5 Lights','6 Check','7 Devices','8 Supplies'];
  const progStrip=p=>'<div class="prog-strip" aria-label="Job order">'+PROG_SHORT.map((s,i)=>'<div class="prog-pill'+(i===p?' is-now'+(p===1?' is-elec':''):'')+'">'+s+'</div>').join('')+'</div>';
  const opener=(p,cue,notes,panel,cap)=>'<div class="opener'+(p===1?' is-elec':'')+'" id="part'+p+'"><div class="words">'+progStrip(p)+'<p class="part-name">Guided Plan'+(p===1?' · Electrician Only':'')+'</p><h1>'+PART_NAMES[p]+'</h1><p class="cue">'+cue+'</p>'+notes.map(n=>'<p class="note-line">'+n+'</p>').join('')+'</div><figure class="panel-fig">'+panel+(cap?'<figcaption>'+cap+'</figcaption>':'')+'</figure></div>';
  const bullets=items=>'<ul class="steps-list">'+items.map(s=>'<li>'+s+'</li>').join('')+'</ul>';
  const action=(p,n,head,src,items,extras,cue,art,cap)=>'<div class="action" id="p'+p+'-a'+n+'"><!-- '+src+' --><div class="words"><h2><span class="n">'+n+'</span> '+head+'</h2>'+bullets(items)+(extras||[]).join('')+'</div><figure>'+(cue?'<p class="fig-cue">'+cue+'</p>':'')+art+(cap?'<figcaption>'+cap+'</figcaption>':'')+'</figure></div>';
  const ask=s=>'<p class="ask"><b>Ask owner:</b> '+s+'</p>';
  const stop=s=>'<p class="ask"><b>Stop &amp; ask owner</b> '+s+'</p>';
  const withWhat=s=>'<p class="tools"><b>Tools &amp; parts:</b> '+s+'</p>';
  const call=lines=>bullets(lines);
  const checkBar=(p,n,text)=>'<div class="check-bar" id="p'+p+'-a'+n+'"><h2><span class="n">✓</span>Quick check</h2><p>'+text+'</p></div>';
  const tbl=(head,rows,cls='stack')=>'<table class="'+cls+'"><thead><tr>'+head.map(h=>'<th>'+h+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td data-label="'+esc(head[i])+'">'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';

  /* =============================== Part 0: Before You Start =============================== */
  function part0(d){
    const f=facts(d);
    const corners=()=>{
      const P=plan(f,{k:2.1,ox:30,oy:28});let b=P.b,t=P.t;const {X,Y}=P;
      t+=T(X(P.W-P.N/2)-18,Y(0)-9,'Entry wall · Part 5','lab-b');
      t+=T(X(P.W/2),Y(P.H)+20,'Sink wall · Part 3','lab-b');
      t+=T(X(P.W)-10,Y(56),'Fridge wall','lab-b','end')+T(X(P.W)-10,Y(56)+16,'Part 2','lab','end');
      t+=T(X(P.W-P.N)+10,Y(22),'Range wall','lab-b','start')+T(X(P.W-P.N)+10,Y(22)+16,'Part 4','lab','start');
      t+=T(X(P.W)-10,Y(P.H-33),'Subpanel · Part 1','warn','end')+T(X(P.W)-10,Y(P.H-33)+15,'(electrician only)','ctx','end');
      t+=T(X(P.W)-10,Y(P.H-f.hall.start_in-14)+4,'hallway','ctx','end');
      const z=(x,y,lab,dx,dy,anchor,arrows)=>{b+='<circle cx="'+r1(X(x))+'" cy="'+r1(Y(y))+'" r="6" fill="#a84519"/>';
        for(const [ax,ay] of arrows)b+=line(X(x)+Math.sign(ax)*9,Y(y)+Math.sign(ay)*9,X(x)+ax,Y(y)+ay,ARROW);
        t+=T(X(x)+dx,Y(y)+dy,lab,'big',anchor);};
      z(P.W,P.H,'SE 0″',-10,-12,'end',[[0,-52],[-52,0]]);
      z(P.W-P.N,P.A,'Step 0″',8,22,'start',[[0,-48]]);
      z(P.W,0,'NE 0″',-8,22,'end',[[-52,0]]);
      return draw(Y(P.H)+28,'Kitchen map from above: 3 starting corners and Part numbers by wall',b+t);
    };
    const floorSec=()=>{
      const k=2.7,fy=206,tk=22;
      let b='',s='';
      b+=rect(32,fy-tk,304,tk,'fill="#fff" stroke="#8ea5a0" stroke-width="1.6" stroke-dasharray="6 4"')+rect(32,fy,304,18,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.4"');
      const PH_=f.dev('E1').aff_in;
      b+=rect(210,fy-tk-PH_*k+5,16,10,'rx="2" fill="#0c6862"');
      b+=line(114,fy-tk,114,fy-tk-PH_*k+10,DIM)+line(276,fy,276,fy-tk-PH_*k+10,DIM)+line(114,fy-tk-PH_*k+10,300,fy-tk-PH_*k+10,'stroke="#0c6862" stroke-width="1.4" stroke-dasharray="5 4"');
      s+=T(106,fy-tk-60,inch(PH_),'big','end')+T(106,fy-tk-42,'plan height','lab','end');
      s+=T(284,fy-106,num(PH_)+' ¾″','big','start')+T(284,fy-88,'mark from','lab','start')+T(284,fy-72,'bare wood','lab','start');
      s+=T(42,fy-tk+15,'finished floor (not down yet)','ctx','start')+T(42,fy+14,'bare wood subfloor now','lab','start');
      b+=line(350,fy-tk,350,fy,DIM);s+=T(364,fy-tk/2+6,'t','big','start');
      return draw(fy+24,'Floor thickness t: add t when measuring up from bare wood subfloor',b+s);
    };
    const flexTbl='<div class="decisions-box"><h2>On-site adjustment summary (green zones on each wall drawing)</h2>'+tbl(['Item','Planned start & allowed range on site'],[
      ['<b>6 counter outlets</b>','Heights set: <b>42″ up</b> on the fridge and sink walls, <b>39 1/2″ up</b> for West 1 and West 2; shift sideways inside green zones (max 48″ apart)'],
      ['<b>Fridge outlet (Part 2)</b>','Start <b>78″</b> from SE corner (range 68″–79″); height fixed at <b>12″ up</b>'],
      ['<b>Under-sink box (Part 3)</b>','Start <b>'+inch(SK.start)+'</b> from SE corner (range '+span(SK.min,SK.max)+'″, inside the 33″ sink base, east of drain); height <b>15″ up</b> (range 14″–20″)'],
      ['<b>Range outlet (Part 4)</b>','Start <b>52″</b> from south step (range 50″–64″) inside right base cabinet; height <b>12″ up</b> (range 12″–20″)'],
      ['<b>Lights &amp; dimmers (Part 5)</b>','Entry dimmers <b>6″</b> from NE corner (4″–10″), <b>48″ up</b>; ceiling lights are a <b>draft</b>, not fixed: the owner sets them once the cabinets are in']
    ])+'</div>';
    return sheet('g-go0-start',
      opener(0,'Face the sink wall. The SE corner is on your left.',
        ['All heights are measured from the finished floor.',
         '<b>Part 1 (Subpanel) is electrician only</b> — the crew skips Part 1 and wires Parts 2 to 5.'],
        panelMini([1,2,3,4,5,6,7,8]),'Breakers 1 to 8 serve the kitchen.')+
      action(0,1,'Mark your three 0″ corners','Sources: goes.js builderGo0.',
        ['Put painter’s tape marked <b>SE 0″</b>, <b>Step 0″</b>, and <b>NE 0″</b> at the three red dots.',
         'Measure along each wall in the arrow direction.',
         'Leave <b>36″ labeled cable coils</b> at the Subpanel bay for the electrician.'],
        [withWhat('tape measure, painter’s tape, marker.')],
        'Top view, north up.',corners(),'Red dots: where your tape starts at 0″.'))+
    sheet('g-go0-floor',
      action(0,2,'Add floor thickness t on bare wood','Sources: goes.js builderGo0 floor reference.',
        ['Measure a scrap of the new flooring to find <b>t</b> (about <b>¾″</b>).',
         'Add <b>t</b> to every plan height when measuring up from bare subfloor.',
         'Write <b>t</b> on a stud near the Subpanel so everyone uses one number.'],
        [withWhat('flooring sample, tape measure, marker.')],
        'Side view at the floor.',floorSec(),'')+
      checkBar(0,3,'0″ corners taped and t written near the Subpanel. Crew skips Part 1 and starts Part 2.')+
      flexTbl);
  }

  /* =============================== Part 1: Subpanel (Electrician Only) =============================== */
  function part1(d){
    const cue1='Facing the Subpanel from the dining room. SOUTH is on your left, NORTH on your right (from the kitchen: north = left).';
    const directorySvg=()=>G.breakerDirectoryHtml();
    const romexSvg=()=>G.panelRomexSvg();
    const backSvg=()=>G.panelBackSvg();
    const conduits=()=>G.atticRow();
    return sheet('g-go1-panel',
      '<div class="endpage is-elec">'+progStrip(1)+'<p class="part-name">Guided Plan · Electrician Only</p><h1>Part 1: Subpanel (Electrician Only)</h1><p class="ask"><b>Crew skips Part 1:</b> all Subpanel breakers, knockouts, feeder, and spare conduits are for the electrician only. One pass: circuits 1 to 8 and 11 to 14 and the room-light feeds are wired and connected now. Crew leaves 36″ labeled coils at the Subpanel bay on Parts 2 to 5.</p></div>'+
      action(1,1,'Breaker protection','Sources: goes.js BREAKER_DIRECTORY.',[], [],'',directorySvg(),''))+
    sheet('g-go1-split',
      action(1,2,'Cable exits & future conduits — front','Sources: goes.js panelRomexSvg; Eaton BRP20L125G.',
        ['<b>Lower right (NORTH):</b> #1 east counters and #3 fridge, each in a listed connector (from the kitchen: north = left).',
         '<b>Lower left (SOUTH):</b> 2A sink, #4 dishwasher, #5 disposal. <b>80 A feeder</b> (1″ EMT) enters the SOUTH side through a centred 1-3/8″ bore in the south stud.',
         '<b>Top:</b> spare conduit <b>B</b> (1-1/4″ future range) and, optional, <b>C</b> (1-1/4″ spare), plus HVAC, #8 lights, 2B, #6, #7 and <b>11 to 14</b> (four cables, two per top-plate hole).',
         '<b>Bottom:</b> existing branch cables stay (listed connectors). Conduits A and D are not installed. No rear entry.'],
        [withWhat('compact impact driver (or right-angle drill), ¾″ & 1″ stubby auger bits (¼″ hex), listed snap-on plastic connectors, 1/16″ nail plates, fire caulk.')],
        'Front view from dining room (SOUTH left, NORTH right).',romexSvg(),'')+
      action(1,3,'Back of subpanel — seen from kitchen','Sources: goes.js panelBackSvg; owner decisions 14 Dec 2026.',
        ['<b>NORTH is on your LEFT</b> from the kitchen: #1 and #3 exit lower left; the top runs mirrored: 11 to 14, #8, <b>B</b>, <b>C</b> (optional).',
         '<b>SOUTH is on your RIGHT:</b> 80 A feeder (1″ EMT) enters the south side (right) through the south-stud bore; 2A, #4, #5 exit lower right.',
         '<b>Doorframe studs (not structural):</b> cables on recessed blocking must sit <b>1 ¼″+ behind stud faces</b>; never on a stud face; plate holes closer than 1 ¼″.'],
        [],
        'Mirrored back view from kitchen (NORTH left, SOUTH right).',backSvg(),''))+
    sheet('g-go1-stage2',
      action(1,4,'80 A feeder, 11 to 14, spare conduits & attic boxes','Sources: goes.js builderPanel Part 1C; electrical/SPEC.md Rev R15.',
        ['<b>80 A feeder:</b> 1″ EMT through a centred 1-3/8″ bore in the south stud into the SOUTH-side knockout (confirm clearance from 2A/4/5 &amp; HVAC, lug bending space, exterior seal).',
         '<b>11 to 14, now:</b> four yellow 12/2 home runs through two fire-caulked top-plate holes, two per hole, landed on their breakers. Spliced in the common attic box (11, 12), the bathroom attic box (13) and the laundry attic box (14). The Kitchen Light Box splices the four room-light feeds now.',
         '<b>Spare conduits (top):</b> <b>B</b> (1-1/4″ future range) and, optional, <b>C</b> (1-1/4″ spare), each to its own covered 6 × 6 × 4″ metal box with a pull string. One or two spare conduits: not yet decided. Conduits A and D are not installed.'],
        [withWhat('1″ EMT (feeder) and 1¼″ EMT (spares), fittings, exterior seal/flashing, backer, steel strap and pull strings. Metal boxes: LT is 4-11/16″ square × 2-1/8″ deep; B and C are 6″ × 6″ × 4″.')],
        'Conduits &amp; feeder (electrician only).',conduits(),'')+
      checkBar(1,5,'Spaces labeled (6: AFCI + GFCI outlet). Listed connectors on side, top and existing bottom cables. 80 A feeder south side. 11 to 14 landed, two per top-plate hole. Spare conduit B (and C if run) mounted.'));
  }

  /* =============================== Part 2: Fridge Wall =============================== */
  function part2(d){
    const f=facts(d),BOX_H=f.dev('E1').aff_in,FRIDGE_H=f.dev('REF-1').aff_in,COUNTER=f.counter;
    const S0=84,K=4.05;
    const frame=(hmax,opt={})=>{
      const Wl=wall({k:K,s0:0,s1:S0,hmax,dir:'rtl',ox:20,oy:28});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of [f.cornerBase,f.drawerBase])b+=R(c.start_in,c.end_in,0,COUNTER,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=line(X(f.drawerBase.end_in),Y(COUNTER),X(0),Y(COUNTER),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.fridge.start_in,f.fridge.end_in,0,hmax,'fill="none" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="7 4"');
      const st=f.strip;
      if(opt.panel)b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,hmax,opt.panel==='skip'?'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.6"':'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="5 3"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),19,'SOUTH · SE (0″)','lab-b','end')+T(X(S0),19,'NORTH (left)','ctx','start');
      if(opt.counterLabel)t+=T(X(f.drawerBase.end_in)+4,Y(COUNTER-3.4),'36″ counter','ctx','start');
      if(opt.fridgeLabel)t+=T(X((f.fridge.start_in+f.fridge.end_in)/2),Y(opt.fridgeLabel),'fridge bay','ctx');
      return {...Wl,b,t};
    };
    const paths=F=>{const {X,Y}=F;return {
      c1:G.eastCounterPath(f.strip,E1.start,BOX_H,undefined,1.4).map(([s,h])=>[X(s),Y(h)]),
      c1b:[[X(E1.start+2.25),Y(BOX_H)],[X(E2.start-2.25),Y(BOX_H)]],
      c2:[[X(27.5),Y(56)],[X(29.5),Y(56)],[X(29.5),Y(RUNS.start2)],[X(FR.start),Y(RUNS.start2)],[X(FR.start),Y(FRIDGE_H+2.25)]]};};
    const mark=()=>{const F=frame(60,{panel:'skip',counterLabel:true,fridgeLabel:48}),{X,Y}=F;let b=F.b,t=F.t;const st=f.strip;
      b+=F.band(E1.min,E1.max,BOX_H,2.25)+F.band(E2.min,E2.max,BOX_H,2.25)+F.band(FR.min,FR.max,FRIDGE_H,3);
      b+=line(X(E2.start),Y(BOX_H),X(E1.start),Y(BOX_H),'stroke="#0c6862" stroke-width="1.5" stroke-dasharray="5 4"');
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=T(X(st.s_from_se_end_in)-5,Y(55.5),'Subpanel back (53″+): keep clear','warn','end');
      t+=T(X(E1.start),Y(BOX_H+4.4),'East 1','lab-b')+T(X(E2.start),Y(BOX_H+4.4),'East 2','lab-b');
      t+=T(X((E1.min+E1.max)/2),Y(BOX_H-6.2),'range '+span(E1.min,E1.max)+'″','ctx')+T(X((E2.min+E2.max)/2),Y(BOX_H-6.2),'range '+span(E2.min,E2.max)+'″','ctx');
      b+=F.vdim(27,0,BOX_H);t+=T(X(27)+5,Y(20),inch(BOX_H)+' up','big','start')+T(X(27)+5,Y(15),'(set height)','ctx','start');
      b+=F.vdim(64,0,FRIDGE_H)+line(X(64),Y(FRIDGE_H),X(FR.start+1.4),Y(FRIDGE_H),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');
      t+=T(X(64)-5,Y(2),inch(FRIDGE_H)+' fixed','big','end')+T(X((FR.min+FR.max)/2),Y(FRIDGE_H+12.5),'Fridge (flush box)','lab-b')+T(X((FR.min+FR.max)/2),Y(FRIDGE_H+7.5),'range '+span(FR.min,FR.max)+'″','ctx');
      const tp=F.tape(Y(0)+25,[{s:E1.start,text:inch(E1.start)},{s:E2.start,text:inch(E2.start)},{s:FR.start,text:inch(FR.start)}],'distance from SE corner');
      return draw(Y(0)+60,'Fridge wall box positions and allowed green zones',b+tp.b+t+tp.t);};
    const drill=()=>{const F=frame(62,{panel:'skip',fridgeLabel:50}),{X,Y,R}=F;let b=F.b,t=F.t;const st=f.strip;
      t+=T(X(st.s_from_se_end_in)-6,Y(56),'Subpanel back (53″+): no holes','warn','end');
      b+=R(13,0,ROW.start-ROW.clear,ROW.start+ROW.clear,'fill="#e4e8e6" stroke="#8a9a96" stroke-dasharray="4 3"');
      b+=line(X(13),Y(ROW.start),X(0),Y(ROW.start),'stroke="#69817b" stroke-width="1.6" stroke-dasharray="6 4"');
      t+=T(X(0)-5,Y(30)+20,'30″ row · Part 3','ctx','end');
      b+=F.box(E1.start,BOX_H,true,'#c9d3d1')+F.box(E2.start,BOX_H,true,'#c9d3d1');
      b+=holes(X(E2.start-2.5),Y(BOX_H),X(E1.start+2.5),Y(BOX_H))+holes(X(FR.start),Y(RUNS.start2),X(29.5),Y(RUNS.start2));
      t+=T(X(28),Y(BOX_H+5),'East 1 to East 2: '+inch(BOX_H),'lab-b');
      {
        const home=G.EAST_COUNTER_HOME.start;
        b+=holes(X(E1.start),Y(home),X(G.EAST_COUNTER_HOME.dropStation),Y(home));
        t+=T(X(24),Y(home)+16,'#1 home run: 34″','lab-b');
      }
      t+=T(X(56),Y(RUNS.start2)+19,inch(RUNS.start2)+' up (24″–34″)','big')+T(X(56),Y(RUNS.start2)+35,'#3 Fridge holes','lab-b');
      t+=T(190,Y(3.5),'¾″–1″ centered · blocking 1 ¼″+ back · 1/16″ plates','ctx');
      return draw(Y(0)+12,'Fridge wall stud holes: #1 home run at 34 inches, East 1 to East 2 at '+BOX_H+' inches, #3 at 24 inches',b+t);};
    const pull=()=>{const F=frame(62,{panel:'ghost',fridgeLabel:50}),{X,Y}=F,P=paths(F);let b=F.b,t=F.t;const st=f.strip;
      t+=T(X(f.bay),Y(59.5),'Subpanel','lab-b')+T(X(36),Y(59.5),'leave 36″ coils','ctx','end');
      b+=cable(P.c1,'yellow',3.2)+cable(P.c1b,'yellow')+cable(P.c2,'yellow',3.2);
      b+=F.box(E1.start,BOX_H,true)+F.box(E2.start,BOX_H,true)+F.box(FR.start,FRIDGE_H,false);
      t+=T(X(E1.start)-12,Y(BOX_H+1),'East 1','lab-b','start')+T(X(E2.start),Y(BOX_H+5.8),'East 2','lab-b','middle')+T(X(FR.start)+10,Y(FRIDGE_H-1),'Fridge','lab-b','start');
      b+=badge(X(10),Y(G.EAST_COUNTER_HOME.start),'1')+badge(X(28),Y(BOX_H),'1')+badge(X(56),Y(RUNS.start2),'3');
      t+=T(X(31),Y(54.8),'#1, #3 · north exits (left)','lab-b','end');
      t+=T(X(51),Y(34)+9,'#1 home run · 34″','lab-b');
      t+=T(X(45),Y(BOX_H-4),'East 1 to East 2 · '+inch(BOX_H),'ctx');
      const ny=Y(0)+22;
      b+=cable([[24,ny-5],[54,ny-5]],'yellow');t+=T(62,ny,'Yellow 12/2 (20 A) · staple within 8″','lab-b','start');
      return draw(ny+10,'Fridge wall cable paths for #1 east counters and #3 fridge',b+t);};
    const cue2='Face the fridge wall. Measure left (north) from the SE corner on your right (from the kitchen: north = left).';
    return sheet('g-go2-boxes',
      opener(2,cue2,[T_NOTE],panelMini([1,3],{1:'#1 · East outlets',3:'#3 · Fridge'}),'Part 2 uses breakers 1 and 3.')+
      action(2,1,'Mark the 3 outlet boxes','Sources: goes.js FIELD East 1, East 2, Fridge outlet.',
        ['<b>East 1:</b> sideways deep 1-gang box inside its green zone (East 1 + South 1 within <b>48″</b> around corner).',
         '<b>East 2:</b> sideways deep 1-gang box at the same height as East 1 (<b>'+inch(BOX_H)+' up</b>).',
         '<b>Fridge outlet:</b> upright regular flush 1-gang box near the left edge of the fridge bay (12″ up).'],
        [ask('add one outlet on the north entry wall, or skip where fixed cabinets cover it?'),
         withWhat('tape measure, level, 2 deep 1-gang plastic boxes, 1 regular flush 1-gang box.')],
        'SE corner is on your right.',mark(),'Green bands show how far each box may shift on site.'))+
    sheet('g-go2-holes',
      action(2,2,'Drill the studs & check panel framing','Sources: goes.js FIELD Runs for circuits 1 and 3.',
        ['Use a <b>compact impact driver</b> (or right-angle drill) with a <b>¾″–1″ stubby auger bit (¼″ hex)</b> — no flat spade bits.',
         'Use separate centered hole rows: #1 home run <b>34″</b>, East 1 to East 2 <b>'+inch(BOX_H)+'</b>, and #3 fridge <b>24″</b> (keep 2″ from Part 3’s 30″ row).',
         'Panel doorframe studs are not structural. Cables on recessed blocking must sit <b>1 ¼″+ behind stud faces</b>; never on a stud face; plate holes closer than 1 ¼″.'],
        [withWhat('compact impact driver (or right-angle drill), ¾″ & 1″ stubby auger bits (¼″ hex), 1/16″ pronged nail plates.')],
        'Dotted lines: centered auger holes.',drill(),'Measure from finished floor. With a ¾″ floor, mark 34¾″, '+num(BOX_H)+'¾″ and 24¾″ from bare wood.')+
      action(2,3,'Pull yellow 12/2 cables','Sources: plan data routes 1 and 3.',
        ['<b>#1 East counters</b> '+f.pill(1)+' from the lower north exit (left from kitchen). Drop outside the strip, turn south at 34″ to East 1, then level at '+inch(BOX_H)+' to East 2.',
         'From its separate lower north exit, pull <b>#3 fridge</b> '+f.pill(3)+' along the 24″ row and down into the 12″ fridge box.',
         'Staple within <b>8″</b> of boxes and leave <b>36″ labeled coils</b> at the Subpanel bay.'],
        [withWhat('yellow 12/2 cable, snap-on plastic connectors, insulated staples, labels.')],
        'Numbers match breaker spaces.',pull(),'Exit locations are schematic. The electrician verifies clearances before drilling.')+
      checkBar(2,4,'Boxes level and set for drywall, nail plates & staples installed, recessed-blocking setback checked, 36″ coils labeled at both ends.'));
  }

  /* =============================== Part 3: Sink Wall =============================== */
  function part3(d){
    const f=facts(d),C0=f.counter,H1=f.dev('S1').aff_in,HS=f.dev('DW-GD').aff_in;
    const cue3='Face the sink wall. Measure right (west) from the SE corner on your left.';
    const sFrame=(hmax,opt={})=>{
      const Wl=wall({k:4.1,s0:0,s1:84,hmax,dir:'ltr',ox:18,oy:28});const {X,Y,R}=Wl;
      let b=Wl.base;
      for(const c of f.sCab){if(c.start_in>=84)continue;b+=R(c.start_in,Math.min(c.end_in,84),0,C0,c.id==='cab-s-dw'?'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"':'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');}
      b+=line(X(0),Y(C0),X(84),Y(C0),'stroke="#7b918c" stroke-width="2"');
      b+=R(f.win.start_in,84,f.win.sill_aff_in,hmax,'fill="#e3eef2" stroke="#8fb6c6" stroke-width="1.4"');
      if(opt.pipe)b+=path([[X(f.pipe.station_in),Y(hmax)],[X(f.pipe.station_in),Y(f.pipe.run_aff_in)],[X(f.pipe.run_end_in),Y(f.pipe.run_aff_in)]],'stroke="#b8642f" stroke-width="3" stroke-dasharray="8 5"');
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),19,'SE corner (0″)','lab-b','start')+T(X(84),19,'west','ctx','end');
      t+=T(X(78.4),Y(hmax)+18,'window','ctx','middle')+(opt.dw===false?'':T(X(63),Y(opt.dwY||6),'dishwasher','ctx'));
      return {...Wl,b,t};
    };
    /* Real Unit 4 camera site photo of the Sink Wall showing the new 2x4 cover-wall studs, empty rear cavity, ~20 in pipe, sideways boxes & sink drain */
    const sinkSitePhoto=()=>{
      let b='<image href="'+PH.sinkWall.uri+'" x="6" y="4" width="368" height="276" preserveAspectRatio="xMidYMid meet"/>',t='';
      const call=(cx,cy,lx,ly,txt,w,warn=false)=>{
        const stroke=warn?'#c93b1e':'#0c6862',bg=warn?'#fff3ee':'#fffefa',fill=warn?'#962f12':'#123f37';
        return '<circle cx="'+cx+'" cy="'+cy+'" r="8" fill="none" stroke="#fff" stroke-width="3.2"/>'+
          '<circle cx="'+cx+'" cy="'+cy+'" r="8" fill="none" stroke="'+stroke+'" stroke-width="2"/>'+
          line(cx,cy,lx+w/2,ly+10,'stroke="#fff" stroke-width="2.8"')+line(cx,cy,lx+w/2,ly+10,'stroke="'+stroke+'" stroke-width="1.6"')+
          rect(lx,ly,w,20,'rx="4" fill="'+bg+'" stroke="'+stroke+'" stroke-width="1.4"')+
          '<text x="'+r1(lx+w/2)+'" y="'+r1(ly+14)+'" text-anchor="middle" style="font-size:12.2px;font-weight:750;fill:'+fill+'">'+esc(txt)+'</text>';
      };
      b+=call(91,141,10,252,'~20″ pipe (identify first)',168,true);
      b+=call(136,52,58,10,'New 2×4 cover wall + rear cavity',232,false);
      b+=call(186,86,196,38,'South 1 & 2 sideways',164,false);
      b+=call(228,164,186,252,'Sink drain (box goes left)',184,false);
      return draw(284,'Unit 4 sink wall site photo showing new cover-wall studs, rear cavity, 20 inch pipe and sink drain',b+t);
    };
    const mark=()=>{const F=sFrame(58,{pipe:true,dwY:24}),{X,Y}=F;let b=F.b,t=F.t;
      b+=F.band(S1.min,S1.max,H1,2.25)+F.band(S2.min,S2.max,H1,2.25)+F.band(SK.min,SK.max,HS,3);
      b+=line(X(S1.start),Y(H1),X(S2.start),Y(H1),'stroke="#0c6862" stroke-width="1.5" stroke-dasharray="5 4"');
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      t+=T(X(S1.start),Y(H1+4.4),'South 1','lab-b')+T(X(S2.start),Y(H1+4.4),'South 2','lab-b');
      t+=T(X((S1.min+S1.max)/2),Y(H1-6.2),span(S1.min,S1.max)+'″','ctx')+T(X((S2.min+S2.max)/2),Y(H1-6.2),span(S2.min,S2.max)+'″','ctx');
      t+=T(X(45),Y(54.5),'East 1 + South 1: 48″ max','ctx','middle');
      b+=rect(X(33),Y(21),X(66.5)-X(33),26,'rx="3" fill="#eef4f2" fill-opacity="0.92"');
      t+=T(X(66),Y(17.5),'Under-sink (2-gang)','lab-b','end')+T(X(66),Y(12.5),'range '+span(SK.min,SK.max)+'″ · east of drain','ctx','end');
      b+=F.vdim(7,0,H1);b+=rect(X(8),Y(32.5),88,28,'rx="3" fill="#fffefa" fill-opacity="0.92"');
      t+=T(X(8.5),Y(28),inch(H1)+' up','big','start')+T(X(8.5),Y(23),'(match Part 2)','ctx','start');
      b+=F.vdim(69,0,HS)+line(X(69),Y(HS),X(SK.start-2.25),Y(HS),'stroke="#35524d" stroke-width="1.2" stroke-dasharray="3 3"');
      t+=T(X(67),Y(4),inch(HS)+' up (14″–20″)','lab-b','end');
      t+=T(X(f.pipe.station_in)-3,Y(53),'pipe ~20″','warn','end');
      const tp=F.tape(Y(0)+25,[{s:S1.start,text:inch(S1.start)},{s:S2.start,text:inch(S2.start)},{s:SK.start,text:inch(SK.start)}],'distance from SE corner');
      return draw(Y(0)+60,'Sink wall box positions and allowed green zones',b+tp.b+t+tp.t);};
    const routeManual=()=>{
      let b='',t='';
      b+=pillBox(6,4,368,116,'#f7faf8','#bfd0cc');
      t+=T(16,20,'A. New cover wall (top view): staple behind studs','lab-b','start');
      b+=rect(20,26,340,8,'rx="2" fill="#8c9c98"');
      b+=rect(20,34,340,42,'fill="#eef3f1"');
      b+='<circle cx="44" cy="51" r="11" fill="#fad2cf" stroke="#b53324" stroke-width="1.6"/>';
      t+=T(60,55,'Dead flue: keep wire off metal','warn','start');
      b+='<circle cx="344" cy="51" r="7.5" fill="#f2cca8" stroke="#9a4e1c" stroke-width="1.6"/>';
      t+=T(332,55,'~20″ pipe','ctx','end');
      b+=rect(28,72,324,5,'rx="2.5" fill="#f2c418" stroke="#7a5a10" stroke-width="1"');
      for(const sx of [38,184,322]){
        b+=rect(sx+1,69,14,8,'rx="1.5" fill="#1a73e8"');
        b+=rect(sx,77,16,24,'rx="2" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.3"');
      }
      t+=T(118,93,'3 ½″ studs (0 holes)','ctx','middle');
      t+=T(261,93,'✓ Staple to BACK','lab-b','middle');
      b+=rect(20,101,340,6,'rx="1.5" fill="#dadce0" stroke="#7f8c89" stroke-width="1"');
      t+=T(190,116,'Kitchen ½″ drywall · 3 ½″ deep (no plates on run)','ctx','middle');
      b+=pillBox(6,126,186,116,'#fffefa','#bfd0cc');
      t+=T(14,142,'B. Solid stud + plate','lab-b','start');
      const sx=14,sw=48,sy=152,sh=54,cx=sx+sw/2,cy=sy+26;
      b+=rect(sx,sy,sw,sh,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.3"');
      b+='<circle cx="'+r1(cx)+'" cy="'+r1(cy)+'" r="10.5" fill="#fffefa" stroke="#0c6862" stroke-width="2.2"/>';
      t+=T(cx,cy+4.5,'1″','lab-b');
      b+=rect(sx+sw,cy-16,4.5,32,'fill="#4f5b60"');
      b+=line(sx+sw-7,cy-13,sx+sw,cy-13,'stroke="#4f5b60" stroke-width="2.2"')+line(sx+sw-7,cy+13,sx+sw,cy+13,'stroke="#4f5b60" stroke-width="2.2"');
      t+=T(cx,sy+sh+20,'1 ¼″ edge','ctx','middle');
      t+=T(72,167,'1/16″ plate','lab-b','start');
      t+=T(72,185,'Hammer teeth','ctx','start');
      t+=T(72,202,'flat (no screws)','ctx','start');
      b+=pillBox(198,126,176,116,'#fffefa','#bfd0cc');
      t+=T(206,142,'C. Hole size','lab-b','start');
      b+='<circle cx="218" cy="164" r="8" fill="#fffefa" stroke="#0c6862" stroke-width="2"/>';
      b+='<circle cx="218" cy="164" r="3.2" fill="#f2c418" stroke="#6d5a10" stroke-width="1"/>';
      t+=T(234,168,'1 cable: ¾″','lab-b','start');
      b+='<circle cx="218" cy="192" r="9.8" fill="#fffefa" stroke="#0c6862" stroke-width="2"/>';
      b+='<circle cx="214.5" cy="192" r="3.2" fill="#f2c418" stroke="#6d5a10" stroke-width="1"/>';
      b+='<circle cx="221.5" cy="192" r="3.2" fill="#f2c418" stroke="#6d5a10" stroke-width="1"/>';
      t+=T(234,196,'2 cables: ⅞″–1″','lab-b','start');
      b+='<circle cx="218" cy="222" r="11" fill="#fffefa" stroke="#0c6862" stroke-width="2.2"/>';
      b+='<circle cx="214" cy="224" r="3.1" fill="#f2c418" stroke="#6d5a10" stroke-width="1"/>';
      b+='<circle cx="222" cy="224" r="3.1" fill="#f2c418" stroke="#6d5a10" stroke-width="1"/>';
      b+='<circle cx="218" cy="217.5" r="2.8" fill="#ffffff" stroke="#4f5f5c" stroke-width="1"/>';
      t+=T(234,226,'3 max: 1″ hole','lab-b','start');
      return draw(248,'Cover-wall rear cavity stapling, hammer-on nail plates, and 1 to 3 cable hole sizes',b+t);
    };
    /* Photo + Diagram Visual Card: Real impact driver photo, lifelike 1/4 in hex stubby auger vs 7/16 in fat shank & real flat spade bit photo, plus real caulk gun photo & top-plate seal */
    const toolAndSeal=()=>{
      let b='',t='';
      b+=pillBox(6,4,182,252,'#fffefa','#bfd0cc');
      t+=T(14,20,'A. Impact driver & bit','lab-b','start');
      b+='<image href="'+PH.impactDriver.uri+'" x="14" y="26" width="166" height="92" preserveAspectRatio="xMidYMid slice"/>';
      b+=rect(14,26,166,92,'fill="none" stroke="#bfd0cc" stroke-width="1"');
      t+=T(97,132,'✓ Fits 14 ½″ stud gap','lab-b','middle');
      /* Lifelike 1/4 in hex stubby tri-flute auger silhouette */
      b+='<polygon points="12,151 18,149 18,153" fill="#1a73e8"/>'+rect(18,146,22,10,'rx="2" fill="#1a73e8"')+rect(40,149,10,4,'fill="#4f5b60"')+rect(50,148,8,6,'rx="1" fill="#4f5b60"');
      t+=T(64,155,'✓ ¼″ hex stubby','lab-b','start');
      /* Fat 7/16 in shank */
      b+=rect(18,171,40,12,'rx="2" fill="#fad2cf" stroke="#b53324" stroke-width="1.3"');
      t+=T(64,181,'✕ 7/16″ fat hex','warn','start');
      /* Real flat spade bit photo with red X */
      b+=rect(14,194,166,42,'rx="3" fill="#fff" stroke="#e2b4ad" stroke-width="1.2"');
      b+='<image href="'+PH.spadeBit.uri+'" x="18" y="200" width="158" height="30" preserveAspectRatio="xMidYMid meet"/>';
      t+=T(97,248,'✕ No flat spade bits','warn','middle');

      /* Right card: Fire caulk gun photo + top-plate rule */
      b+=pillBox(194,4,180,252,'#fffefa','#bfd0cc');
      t+=T(204,20,'B. Fire caulk rule','lab-b','start');
      b+='<image href="'+PH.caulkGun.uri+'" x="202" y="26" width="164" height="92" preserveAspectRatio="xMidYMid slice"/>';
      b+=rect(202,26,164,92,'fill="none" stroke="#bfd0cc" stroke-width="1"');
      t+=T(284,132,'Fire-block caulk tube','ctx','middle');
      /* Mini wall frame + 2-step seal */
      b+=rect(208,144,152,10,'rx="1.5" fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.2"');
      for(const wx of [218,280,340])b+=rect(wx,154,11,36,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1"');
      b+=path([[212,175],[312,175],[312,140]],'stroke="#f2c418" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"');
      b+='<circle cx="312" cy="149" r="5" fill="#e8710a" stroke="#b53324" stroke-width="1.2"/>';
      t+=T(284,203,'✓ Stud holes: NO caulk','lab-b','middle');
      b+='<circle cx="236" cy="224" r="12.5" fill="#fffefa" stroke="#7a5a2a" stroke-width="1.3"/>'+rect(227,221,18,6,'rx="3" fill="#f2c418" stroke="#6d5a10" stroke-width="1"');
      t+=T(236,249,'1. Pull wire','ctx','middle');
      b+='<circle cx="330" cy="224" r="12.5" fill="#e8710a" stroke="#b53324" stroke-width="1.3"/>'+rect(321,221,18,6,'rx="3" fill="#f2c418" stroke="#6d5a10" stroke-width="1"');
      t+=T(330,249,'2. Seal gap','lab-b','middle');
      return draw(260,'Real compact impact driver, spade bit exclusion, and top-plate fire caulk guide',b+t);
    };
    const L3=34.5,L4=28.5,L5=25;
    const lines=F=>{const {X,Y}=F;return {
      a:[[X(0),Y(L3)],[X(S1.start-2.1),Y(L3)],[X(S1.start-2.1),Y(H1-1.4)]],
      a2:[[X(S1.start+2.1),Y(H1-1.4)],[X(S1.start+2.1),Y(L3)],[X(S2.start),Y(L3)],[X(S2.start),Y(H1-1.4)]],
      c4:[[X(0),Y(L4)],[X(SK.start-1.2),Y(L4)],[X(SK.start-1.2),Y(HS+2.25)]],
      c5:[[X(0),Y(L5)],[X(SK.start+1.2),Y(L5)],[X(SK.start+1.2),Y(HS+2.25)]]};};
    const pull=()=>{const F=sFrame(50),{X,Y}=F,P=lines(F);let b=F.b,t=F.t;
      b+=cable(P.a,'yellow',6)+cable(P.a2,'yellow',6)+cable(P.c4,'yellow',6)+cable(P.c5,'white',6);
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      b+=badge(X(11),Y(L3),'2A')+badge(X(56),Y(L4),'4')+badge(X(65),Y(L5),'5');
      t+=T(X(S1.start),Y(H1+4.2),'South 1','lab-b')+T(X(S2.start),Y(H1+4.2),'South 2','lab-b')+T(X(SK.start-4),Y(HS)+4,'Under-sink (4 left, 5 right)','lab-b','end');
      t+=T(X(43),Y(L3-3.4),'2A jumper','ctx');
      const ny=Y(0)+22;
      b+=cable([[18,ny-5],[46,ny-5]],'yellow',6);t+=T(53,ny,'2A & 4: yellow 12/2','lab-b','start');
      b+=cable([[210,ny-5],[238,ny-5]],'white',6);t+=T(245,ny,'5: white 14/2','lab-b','start');
      return draw(ny+12,'Sink wall cable pulls for 2A sink outlets, 4 dishwasher and 5 disposal',b+t);};
    const chk=()=>{const F=sFrame(50,{dw:false}),{X,Y}=F,P=lines(F);let b=F.b,t=F.t;
      for(const p of [P.a,P.a2,P.c4,P.c5])b+=cable(p,'grey');
      b+=line(X(S1.start),Y(H1),X(S2.start),Y(H1),'stroke="#0c6862" stroke-width="1.8" stroke-dasharray="6 4"');
      b+=F.box(S1.start,H1,true)+F.box(S2.start,H1,true)+F.box(SK.start,HS,false,'#0c6862',4.5);
      t+=check(X(4),Y(H1+3.5),inch(H1)+' height matches Part 2','start');
      t+=check(X(4),Y(22),'off metal flues · plates on front holes','start');
      t+=check(X(83),Y(5),'36″ coils labeled both ends','end');
      return draw(Y(0)+12,'Sink wall rough-in checks',b+t);};
    return sheet('g-go3-plan',
      opener(3,cue3,[T_NOTE],panelMini([2,4,5],{2:'2A · Sink outlets',4:'#4 · Dishwasher',5:'#5 · Spare'}),'Part 3 uses breakers 2, 4 and 5.')+
      action(3,1,'Spot the cover wall, pipe & drain','Sources: goes.js FIELD South 1, South 2, Under-sink box and plan data south wall.',
        ['<b>~20″ pipe:</b> identify it first (treat unknown pipes as gas) and confirm old flues behind the recess are dead.',
         '<b>New 2×4 cover wall (26″–59″):</b> empty cavity behind the new wood studs lets cables run behind the studs.',
         '<b>Sink drain (under window):</b> the 2-gang under-sink box mounts to the left (east) of the drain. The 33″ sink base (75″–108″) follows the cabinet order; sink centre 91 ½″.'],
        [],'Standing in the kitchen facing the sink wall.',mark(),'Sink wall elevation. Follow the dashed pipe at the left to orient yourself.'))+
    sheet('g-go3-boxes',
      action(3,2,'Mark the 3 sink-wall boxes','Sources: goes.js FIELD South 1, South 2, Under-sink box.',
        ['<b>South 1:</b> sideways on 2×4 blocking in the new cover wall (match Part 2 height; East 1 + South 1 within <b>48″</b>).',
         '<b>South 2:</b> sideways on 2×4 blocking in the new cover wall, matching South 1 height.',
         '<b>Under-sink 2-gang:</b> upright inside the sink base, east of the drain, centre 78 ½″–80″ (aim 79″). Set from the delivered cabinet or the vendor’s final drawing. Never behind the dishwasher.'],
        [withWhat('tape measure, level, 2 deep 1-gang plastic boxes, 1 deep 2-gang plastic box, 2×4 blocking.')],
        'SE corner is on your left.',mark(),'Green bands show allowed on-site range.')+
      action(3,3,'Route at 30″: cover-wall cavity or stud holes','Sources: goes.js FIELD Drilled row height.',
        ['<b>New cover wall (empty rear cavity):</b> confirm old flues are dead and identify the ~20″ pipe, then <b>staple cables to the BACK of the new 3 ½″ wood studs</b> (keep off metal flues; fire-block cavity top &amp; bottom).',
         '<b>Solid studs (no rear cavity):</b> drill centered holes level at <b>30″</b> (<b>¾″</b> for 1 cable, <b>⅞″–1″</b> for 2, <b>1″</b> for 3 max; never notch).',
         '<b>1/16″ nail plates:</b> hammer prong teeth flat onto the stud front over every 1″ hole and where wire turns into a box.'],
        [withWhat('compact impact driver (or right-angle drill), ¾″ & 1″ stubby auger bits (¼″ hex), 1/16″ pronged nail plates, staples, fire caulk.')],
        '',routeManual(),''))+
    sheet('g-go3-tools',
      action(3,4,'Impact driver, bit shank & fire caulk','Sources: crew field manual.',
        ['<b>Impact driver:</b> fits inside a <b>14 ½″ stud bay</b> without wrist kickback.',
         '<b>Bit shank check:</b> buy a <b>¼″ hex stubby auger</b> (4 ½″–6″); a 7/16″ fat shank does not fit an impact chuck, and flat spade bits grab nails.',
         '<b>If you hit a nail:</b> stop and shift 2″ up or down (do not hammer through metal).',
         '<b>Fire caulk:</b> sideways stud holes stay open; squeeze fire caulk only around wires crossing a ceiling top plate or fireblock.'],
        [],'',toolAndSeal(),''))+
    sheet('g-go3-pull',
      action(3,5,'Pull & label the 3 sink-wall cables','Sources: plan data routes 2, 4, 5.',
        ['<b>2A sink outlets</b> '+f.pill(2)+' (Part 4 runs 2B): Subpanel bay to South 1, plus jumper to South 2.',
         '<b>#4 dishwasher</b> '+f.pill(4)+' (left) &amp; <b>#5 spare</b> '+f.pill(5)+' (right): Subpanel bay to under-sink 2-gang box. No disposal is installed; the outlet for one stays.',
         'Staple within <b>8″</b> of sink boxes and leave <b>36″ labeled coils</b> at the Subpanel.'],
        [withWhat('yellow 12/2 (2A, #4), white 14/2 (#5), snap-on plastic connectors, staples, labels.')],
        'Two cable colors: yellow 12/2 and white 14/2.',pull(),'')+
      action(3,6,'Quick check before Part 4','No new numbers.',
        ['South 1 &amp; South 2 match Part 2 height; East 1 + South 1 stay within 48″; under-sink box sits east of drain.',
         'Rear-cavity wires sit off metal flues; nail plates cover front stud holes; 36″ coils labeled at both ends. Next: Part 4 Range Wall.'],
        [],'',chk(),''));
  }

  /* =============================== Part 4: Range Wall =============================== */
  function part4(d){
    const f=facts(d),C0=f.counter,HW=f.dev('W1').aff_in,A=f.A,hc=f.hood;
    const HB=f.dev('HD-1'),CAB=f.dev('RG-CAB');
    const cue4='Face the range wall. Measure right (north) from the south step on your left.';
    const rFrame=(k,hmax,opt={})=>{
      const Wl=wall({k,s0:0,s1:A,hmax,dir:'ltr',ox:(VW-A*k)/2,oy:28});const {X,Y,R}=Wl;
      let b=Wl.base;
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=line(X(0),Y(C0),X(f.wLeft.end_in),Y(C0),'stroke="#7b918c" stroke-width="2"')+line(X(f.wRight.start_in),Y(C0),X(A),Y(C0),'stroke="#7b918c" stroke-width="2"');
      if(hmax>70){const cb=67.5,ct=hc.hood_canopy_top_at_67_5_aff_in,sw=hc.chimney_shroud_clear_w_in;
        b+=R(f.range.start_in,f.range.end_in,cb,ct,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4"')+R(hc.center_from_south_step_in-sw/2,hc.center_from_south_step_in+sw/2,ct,hmax,'fill="#eef1f1" stroke="#8ea5a0" stroke-width="1.4" stroke-dasharray="5 3"');}
      b+=Wl.floor+Wl.corner;
      let t=T(X(0),19,'South step (0″)','lab-b','start')+T(X(A),19,'north','ctx','end')+(opt.rangeLabel===false?'':T(X(33),Y(28),'30″ range','ctx'));
      if(hmax>70&&opt.hoodLabel!==false)t+=T(X(f.range.start_in)+4,Y(70.4),'hood','ctx','start');
      return {...Wl,b,t};
    };
    const LEDGE=[40.25,45.75],LEDGE_W1=41,CLEAT=43.75;
    const markCounter=()=>{const F=rFrame(4.4,58),{X,Y,R}=F;let b=F.b,t=F.t;
      b+=R(0,A,LEDGE[0],LEDGE[1],'fill="#efe1c4" stroke="#8a6a3a" stroke-width="1" stroke-dasharray="4 3"')+R(W1.min,W1.max,LEDGE[0],LEDGE_W1,'fill="#fffefa"');
      b+=line(X(0),Y(CLEAT),X(A),Y(CLEAT),'stroke="#896e5c" stroke-width="1.2" stroke-dasharray="5 3"');
      b+=F.band(W1.min,W1.max,HW,2.25);
      b+=line(X(W1.start),Y(HW),X(A),Y(HW),'stroke="#0c6862" stroke-width="1.5" stroke-dasharray="5 4"');
      b+=path([[X(A)-6,Y(HW)-5],[X(A),Y(HW)],[X(A)-6,Y(HW)+5]],'stroke="#0c6862" stroke-width="1.8"');
      b+=F.box(W1.start,HW,true);
      t+=T(X(W1.start),Y(28),'West 1','lab-b')+T(X(W1.start),Y(24),'range '+span(W1.min,W1.max)+'″','ctx');
      t+=T(X(A)-4,Y(LEDGE[1])-5,'stone-ledge blocking','ctx','end');
      t+=T(X(A)-4,Y(HW)+16,'→ West 2 (north wall)','lab-b','end');
      b+=F.vdim(16,0,HW);t+=T(X(16)+5,Y(18),inch(HW)+' up (set)','lab-b','start');
      t+=T(X(33),Y(54),'West 1: front flush with the stone','warn');
      const tp=F.tape(Y(0)+25,[{s:W1.start,text:inch(W1.start)}],'distance from south step');
      return draw(Y(0)+60,'Range wall counter box West 1 under the stone-ledge blocking; cable B runs level round the corner to West 2',b+tp.b+t+tp.t);};
    const markNorth=()=>{const F=wall({k:5.4,s0:0,s1:40,hmax:48,dir:'ltr',ox:60,oy:28}),{X,Y,R}=F;let b=F.base,t='';
      b+=R(0,24,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+line(X(0),Y(C0),X(24),Y(C0),'stroke="#7b918c" stroke-width="2"');
      b+=F.band(W2.min,W2.max,HW,2.25)+F.floor+F.corner;
      b+=line(X(0)-24,Y(HW),X(W2.start),Y(HW),'stroke="#0c6862" stroke-width="1.5" stroke-dasharray="5 4"');
      b+=F.box(W2.start,HW,true);
      t+=T(X(W2.start)+22,Y(HW)+5,'West 2','lab-b','start');
      t+=T(X(0),19,'West studs (0″)','lab-b','start')+T(X(40),19,'east','ctx','end');
      t+=T(X(12),Y(20),'right base (side)','ctx');
      t+=T(X(40)-2,Y(45),'not on the corner post','warn','end');
      b+=F.vdim(32,0,HW);t+=T(X(32)+5,Y(20),inch(HW)+' up','big','start');
      const tp=F.tape(Y(0)+25,[{range:[W2.min,W2.max],text:span(W2.min,W2.max)+'″'}],'from the bare west wall studs');
      return draw(Y(0)+60,'North wall at its west end, facing north: West 2, '+num(W2.start)+' inches east of the bare west wall studs',b+tp.b+t+tp.t);};
    const markBack=()=>{const F=rFrame(3.2,90,{rangeLabel:false,hoodLabel:false}),{X,Y}=F;let b=F.b,t=F.t;const sw=hc.chimney_shroud_clear_w_in;
      b+=F.band(RC.min,RC.max,(RC.hmin+RC.hmax)/2,(RC.hmax-RC.hmin)/2+2.25);
      b+=F.R(f.range.start_in,f.range.end_in,0,CORD_BAND,'fill="#f3e9c8" stroke="#9a7b3c" stroke-width="1" stroke-dasharray="3 2"');
      b+=path([[X(f.range.start_in+3),Y(2.2)],[X(f.wRight.start_in+0.75),Y(2.2)],[X(CAB.station_in),Y(CAB.aff_in-2.25)]],'stroke="#7a5a2a" stroke-width="2.4" stroke-dasharray="2 4"');
      b+=conduit([[X(COND.at),Y(90)],[X(COND.at),Y(COND.up+2)]]);
      b+=F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      b+=rect(X(18),Y(32),X(65)-X(18),24,'rx="3" fill="#eef4f2" fill-opacity="0.93"');
      t+=T(X(64.5),Y(28.5),'Range outlet (right base)','lab-b','end')+T(X(64.5),Y(23.2),'50″–64″ · 12″–20″ up','ctx','end');
      b+=F.vdim(A+3,0,CAB.aff_in);t+=T(X(A+3)+5,Y(6),inch(CAB.aff_in),'big','start');
      t+=T(X(1),Y(6.5),'4 ft range cord','ctx','start');
      t+=T(X(COND.at)-8,Y(12),'42″, 6″ up','lab-b','end');
      b+=rect(X(2),Y(80),X(39.5)-X(2),16,'rx="3" fill="#fffefa" fill-opacity="0.93"');
      t+=T(X(3),Y(76),'hood box (84 ½″): leave it','lab-b','start');
      t+=T(X(COND.at)-5,Y(56),'Empty 1″ conduit','warn','end')+T(X(COND.at)-5,Y(50.5),'(pull string · future 240 V)','ctx','end');
      const tp=F.tape(Y(0)+25,[{s:CAB.station_in,text:inch(CAB.station_in)}],'distance from south step');
      return draw(Y(0)+58,'Range outlet in right cabinet, existing hood box, and empty future 240 V conduit',b+tp.b+t+tp.t);};
    const attic=()=>{
      let b='',t='';
      /* Top wire-size callout banner inside SVG */
      b+=pillBox(10,6,360,26,'#fff4eb','#b54716');
      t+=T(190,23,'2B: yellow 12/2 (20A) · 6 & 7: white 14/2 (15A)','warn');
      /* Middle: Side elevation (1. Up stud -> 2. Together across attic -> 3. Down studs) */
      const xL=54,xR=318,yFl=154,yCe=60;
      b+=line(xL-12,yFl,xR+22,yFl,'stroke="#123f37" stroke-width="2.2"');
      b+=rect(xL-10,yCe-7,xR-xL+26,7,'fill="#e8d9b5" stroke="#7a5a2a" stroke-width="1.3"');
      b+=rect(xR,yCe,7,yFl-yCe,'fill="#efe4c8" stroke="#b59a63" stroke-width="1.2"');
      b+=rect(xL-7,yCe,7,yFl-yCe,'fill="#efe4c8" stroke="#b59a63" stroke-width="1.2"');
      b+=rect(xR+7,88,16,30,'rx="2" fill="#dfe9e2" stroke="#1d4945" stroke-width="1.8"');
      b+=path([[xR+11,88],[xR+11,yCe-12],[xL+4,yCe-12],[xL+4,138]],'stroke="#0c6862" stroke-width="4.5" stroke-linejoin="round"');
      for(const sy of [78,68])b+=staple(xR+7,sy,true);
      for(const sy of [68,88,108,126])b+=staple(xL,sy,true);
      b+=sq(xL,72,'#0c6862',8.5)+sq(xL,108,'#0c6862',8.5)+sq(xL,138,'#0c6862',8.5);
      t+=T(186,44,'2. Travel together across attic (1″ joist holes)','lab-b');
      t+=T(xR-6,112,'Subpanel','lab-b','end')+T(xR-6,94,'1. Staple up stud','lab','end');
      t+=T(xL+12,75,'7 · Vent hood (14/2)','lab','start')+T(xL+12,111,'2B · Counters (12/2)','lab-b','start')+T(xL+12,141,'6 · Oven/range (14/2)','lab','start');
      t+=T(xL+12,127,'3. Staple down','ctx','start');
      /* Bottom: Top-down attic plan */
      const P=plan(f,{k:1.48,ox:66,oy:176});b+=P.b;t+=P.t.replace('y="20"','y="174"');const {X,Y}=P;
      const px=P.W-4,py=P.H-f.bay,wx=P.W-P.N+4,ry=s=>P.A-s,mid=ry(33.25);
      b+=path([[X(px),Y(py)],[X(wx),Y(py)],[X(wx),Y(mid)]],'stroke="#98a8a4" stroke-width="2" stroke-dasharray="5 4"');
      b+=path([[X(px),Y(py)],[X(wx),Y(mid)]],'stroke="#0c6862" stroke-width="5.5"');
      for(const [s] of [[f.dev('W1').station_in],[HB.station_in],[CAB.station_in]]){
        b+=path([[X(wx),Y(mid)],[X(wx),Y(ry(s))],[X(P.W-P.N),Y(ry(s))]],'stroke="#0c6862" stroke-width="2.6"');
        b+=sq(X(P.W-P.N),Y(ry(s)));
      }
      b+=badge(X(wx)+18,Y(ry(f.dev('W1').station_in))+4,'2B')+badge(X(wx)+18,Y(ry(HB.station_in))+7,'7')+badge(X(wx)+18,Y(ry(CAB.station_in))-9,'6');
      b+=sq(X(px),Y(py),'#a84519',10);
      t+=T(X(px)-6,Y(py)+17,'up from Subpanel','lab-b','end');
      t+=T(X(58)+44,174,'together across ceiling','lab-b','middle');
      return draw(Y(P.H)+12,'3-stage attic route for 2B (12/2), 6 (14/2) and 7 (14/2)',b+t);};
    const runs=()=>{const F=rFrame(3.2,90,{hoodLabel:false}),{X,Y,R}=F;let b=F.b,t=F.t;
      const HBL=hc.blocking_lower_aff_in[0];
      b+=R(f.range.start_in,f.range.end_in,HBL,86,'fill="url(#hatch)" stroke="#9f482b" stroke-width="1.4"');
      b+=R(0,A,LEDGE[0],LEDGE[1],'fill="#efe1c4" stroke="#8a6a3a" stroke-width="1" stroke-dasharray="4 3"')+R(W1.min,W1.max,LEDGE[0],LEDGE_W1,'fill="#fffefa"');
      b+=F.box(W1.start,HW,true,'#c9d3d1')+F.box(CAB.station_in,CAB.aff_in,false,'#c9d3d1');
      b+=holes(X(W1.start),Y(CUTB.start),X(A),Y(CUTB.start));
      t+=T(X(33),Y(HBL+7),inch(HBL)+'+ hood blocking: do not drill','warn');
      t+=T(X(33),Y(LEDGE[1]+1.5),'ledge blocking: plates below it','ctx');
      t+=T(X(33),Y(58),inch(CUTB.start)+' up (set) → West 2','big')+T(X(33),Y(CUTB.start)+14,'2B cut-over · ¾″ auger · 1/16″ plates','lab-b');
      return draw(Y(0)+12,'Range wall level cut-over for 2B at '+num(CUTB.start)+' inches, round the corner to West 2',b+t);};
    const pts=F=>{const {X,Y}=F,top=96;return {
      b1:[[X(W1.start-1.6),Y(top)],[X(W1.start-1.6),Y(HW+1.4)]],
      b2:[[X(W1.start+2.25),Y(HW)],[X(A),Y(HW)]],
      c6:[[X(CAB.station_in),Y(top)],[X(CAB.station_in),Y(CAB.aff_in+2.25)]],
      c7:[[X(HB.station_in),Y(top)],[X(HB.station_in),Y(HB.aff_in+1.4)]],
      em:[[X(COND.at),Y(top)],[X(COND.at),Y(COND.up+2)]]};};
    const pull=()=>{const F=rFrame(2.95,96,{rangeLabel:false,hoodLabel:false}),{X,Y}=F,P=pts(F);let b=F.b,t=F.t;
      b+=conduit(P.em);
      b+=cable(P.b1,'yellow',6)+cable(P.b2,'yellow',6)+cable(P.c6,'white',6)+cable(P.c7,'white',6);
      b+=F.box(W1.start,HW,true)+F.box(CAB.station_in,CAB.aff_in,false)+F.box(HB.station_in,HB.aff_in,true,'#98a6a2');
      b+=rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      b+=badge(X(W1.start-1.6),Y(70),'2B')+badge(X(CAB.station_in),Y(70),'6')+badge(X(HB.station_in),Y(91),'7');
      t+=T(X(25),Y(HW)-9,'2B · yellow 12/2','lab-b')+T(X(CAB.station_in)+4,Y(32),'6 · 14/2','lab-b','start')+T(X(HB.station_in)-6,Y(77),'7 · white 14/2','lab-b','end');
      t+=T(X(COND.at)-6,Y(26),'Empty 1″ conduit','warn','end')+T(X(COND.at)-6,Y(20),'(future 240 V)','ctx','end');
      return draw(Y(0)+12,'Range wall cable drops: 2B in yellow 12/2, 6 and 7 in white 14/2, plus empty future 240 V conduit',b+t);};
    const rangeSitePhoto=()=>{
      let b='<image href="'+PH.rangeWall.uri+'" x="6" y="4" width="368" height="276" preserveAspectRatio="xMidYMid meet"/>';
      const call=(cx,cy,lx,ly,txt,w,warn=false)=>{
        const stroke=warn?'#c93b1e':'#0c6862',bg=warn?'#fff3ee':'#fffefa',fill=warn?'#962f12':'#123f37';
        return '<circle cx="'+cx+'" cy="'+cy+'" r="8" fill="none" stroke="#fff" stroke-width="3.2"/>'+
          '<circle cx="'+cx+'" cy="'+cy+'" r="8" fill="none" stroke="'+stroke+'" stroke-width="2"/>'+
          line(cx,cy,lx+w/2,ly+10,'stroke="#fff" stroke-width="2.8"')+line(cx,cy,lx+w/2,ly+10,'stroke="'+stroke+'" stroke-width="1.6"')+
          rect(lx,ly,w,20,'rx="4" fill="'+bg+'" stroke="'+stroke+'" stroke-width="1.4"')+
          '<text x="'+r1(lx+w/2)+'" y="'+r1(ly+14)+'" text-anchor="middle" style="font-size:12.2px;font-weight:750;fill:'+fill+'">'+esc(txt)+'</text>';
      };
      b+=call(180,107,14,14,'High hood box (stays)',166,false);
      b+=call(186,152,182,40,'Metal flues: keep wire off',186,true);
      b+=call(205,198,12,250,'Gas stub: locate first',166,true);
      b+=call(234,208,188,250,'Right cabinet box zone',180,false);
      return draw(284,'Unit 4 west range wall site photo showing high hood box, metal flues and brass gas stub',b);
    };
    return sheet('g-go4-plan',
      opener(4,cue4,[T_NOTE],panelMini([2,6,7],{2:'2B · Counters',6:'#6 · Oven/range',7:'#7 · Vent hood'}),'Part 4 uses breakers 2, 6 and 7.')+
      action(4,1,'Spot the hood box, flues & gas stub','Source: Unit 4 west range wall site photo.',
        ['<b>Brass gas stub:</b> locate it first before drilling the cut-over or setting the future 240 V box.',
         '<b>Metal flues in bay:</b> keep all cables stapled to wood framing clear of sheet-metal flues.',
         '<b>High hood box:</b> already installed near top center and stays in place.'],
        [],'Standing in the kitchen facing the range wall.',rangeSitePhoto(),'Real framing view of the west range wall.'))+
    sheet('g-go4-counter',
      action(4,2,'Mark the 2 counter boxes','Sources: goes.js FIELD West 1 and West 2 positions.',
        ['<b>West 1:</b> sideways 1-gang adjustable box over the left cabinet, center <b>'+inch(HW)+' up</b>, front flush with the ¾″ stone over ½″ backer. It is the only hole in the stone strip.',
         'In the West 1 stud bay only, the 2×6 ledge blocking starts at <b>41″</b>, so the box top clears it. Measure the real box first.',
         '<b>West 2</b> moves to the <b>north wall</b>: center <b>'+inch(W2.start)+'</b> east of the <b>bare</b> west wall studs ('+span(W2.min,W2.max)+'″, never more), <b>'+inch(HW)+' up</b>, flush in ½″ drywall, on new 2× blocking, never on the corner post.'],
        [ask('add one outlet on the short step wall, or skip where fixed cabinets cover it?'),
         withWhat('tape measure, level, 1-gang adjustable box (West 1), deep 1-gang plastic box (West 2), 2×4 blocking.')],
        'South step is on your left.',markCounter(),'')+
      action(4,3,'Mark range box & empty 240 V conduit','Sources: goes.js FIELD Range outlet and Range-wall conduit.',
        ['<b>Range outlet:</b> upright deep 1-gang box inside right base cabinet (clear of drawer slides; no outlet behind range).',
         '<b>Hood box:</b> leave the existing high vent-hood box in place.',
         '<b>Future 240 V box:</b> electrician runs an empty 1″ metal conduit with pull string to a covered metal box behind range.'],
        [withWhat('1 deep 1-gang plastic box, 1″ EMT + straps, covered metal box, pull string.')],
        '',markBack(),''))+
    sheet('g-go4-north',
      action(4,4,'Mark West 2 on the north wall','Sources: goes.js FIELD West 1 and West 2 positions.',
        ['Face the <b>north wall</b>: the range wall corner is on your left.',
         'Measure from the <b>bare</b> west wall studs: center <b>'+inch(W2.start)+'</b> ('+span(W2.min,W2.max)+'″, never more). From the finished stone face that is about 4 1/8″ to 5 1/8″.',
         'Box center <b>'+inch(HW)+' up</b>, sideways, on new 2× blocking between the corner post and the next north-wall stud, its top at the box bottom; never on the corner post; flush in ½″ drywall. Cable B comes in level at the box’s west end. <b>Corner post more than 4 1/2″ from the bare studs: stop and ask before cutting.</b>',
         'Reach: 18 1/4″ plus the stone face to the West 2 center must be <b>23 1/2″</b> or less (code maximum 24″). The electrician tapes both legs before close-in and records the sum.'],
        [withWhat('tape measure, level, deep 1-gang plastic box, 2×4 blocking.')],
        'Range wall corner on your left.',markNorth(),''))+
    sheet('g-go4-boxes',
      action(4,5,'Run 2B, 6 & 7 up, across attic, and down','Sources: electrical/SPEC attic runs.',
        ['<b>Watch wire sizes:</b> <b>2B</b> (counters) is <b>yellow 12/2</b>; <b>6</b> (oven/range) and <b>7</b> (vent hood) are <b>two white 14/2 cables</b>.',
         '<b>1. Up:</b> staple all 3 cables up the north Subpanel stud into one fire-caulked 1″ top-plate hole.',
         '<b>2. Across:</b> keep all 3 cables together across the attic joists (no splices; 1×2 guard strips within 6 ft of hatch).',
         '<b>3. Down:</b> drop each cable into its range-wall bay and staple down the stud.'],
        [withWhat('compact impact driver (or right-angle drill) + 1″ stubby auger (¼″ hex), staples, snap-on connector, fire caulk, 1×2 guard strips.')],
        '',attic(),''))+
    sheet('g-go4-runs',
      action(4,6,'Drill the cut-over round the corner','Sources: goes.js FIELD Cable B cut-over.',
        ['Locate the gas pipe first, then drill centered <b>¾″ stubby auger holes</b> level at <b>'+inch(CUTB.start)+'</b> from West 1 to the northwest corner; drill the corner posts centered, on to West 2.',
         'Stay below the stone-ledge blocking; where cable B passes it, keep the cable at least <b>1 1/4″</b> back from the stud faces. Never notch studs.',
         'Add <b>1/16″ steel nail plates</b> where a hole edge is under 1 1/4″ from a face, kept below the blocking, before the backer goes up.'],
        [withWhat('compact impact driver (or right-angle drill) + ¾″ stubby auger bit (¼″ hex), 1/16″ pronged nail plates.')],
        '',runs(),'')+
      action(4,7,'Land cables in the range-wall boxes','Sources: plan data routes 2, 6, 7.',
        ['Land <b>2B counters</b> '+f.pill(2)+' in West 1 and across at '+inch(CUTB.start)+' round the corner to West 2.',
         'Land <b>#6 oven/range</b> '+f.pill(6)+' in the right-cabinet box, and <b>#7 vent hood</b> '+f.pill(7)+' in the hood box (never put 14/2 on a 20 A breaker).',
         'Leave the 1″ range conduit <b>empty with pull string</b> for future 240 V upgrades, and leave <b>36″ labeled coils</b> at the Subpanel.'],
        [withWhat('yellow 12/2 (2B), white 14/2 (#6 & #7), snap-on connectors, staples, labels.')],
        '',pull(),'')+
      checkBar(4,8,'West 1 flush with the stone, West 2 on the north wall; 2B in yellow 12/2; #6 & #7 in white 14/2; range box in right cabinet; empty 240 V conduit capped with pull string; nail plates & fire caulk on.'));
  }

  /* =============================== Part 5: Kitchen Lights =============================== */
  function part5(d){
    const f=facts(d),sw=f.dev('SW-ENTRY'),lights=d.kitchen_devices.filter(v=>v.wall==='ceiling'),Lt=id=>lights.find(v=>v.id===id);
    const ceil=f.ceil;
    const st=f.strip,pc=f.bay,canTop=st.aff_top_in;
    const TREE=[['ENTRY','R2'],['R2','R3'],['R2','R1'],['R1','R4'],['R4','R5'],['ENTRY','P1']];
    const LATER='stroke="#7ea79c" stroke-width="2.4" stroke-dasharray="6 4"';
    const cue5='Face the entry wall. Measure left (west) from the NE corner on your right.';
    const atticBox=()=>{
      const AT=96,Wl=wall({k:3.4,s0:0,s1:46,hmin:50,hmax:ceil,dir:'rtl',ox:72,oy:24+AT});const {X,Y,R}=Wl;
      let b=Wl.base,t='';const top=Y(ceil),deck=top-AT+10,by=top-22;
      b+=rect(X(46),deck,X(0)-X(46),top-deck,'fill="#f4f1e6"')+line(X(46),deck,X(0)+46,deck,'stroke="#7a5a2a" stroke-width="3"')+line(X(46),top,X(0),top,'stroke="#123f37" stroke-width="2.4"');
      b+=R(st.s_from_se_start_in,st.s_from_se_end_in,st.aff_bottom_in,canTop,'fill="#e9eef0" stroke="#567881" stroke-width="1.4" stroke-dasharray="6 4"');
      b+=line(X(46),Y(50),X(0),Y(50),'stroke="#9fb0ac" stroke-width="1.2" stroke-dasharray="4 4"')+Wl.corner;
      const sqb=(sv,sz,bot,extra)=>rect(X(sv)-sz*1.7,bot-sz*3.4,sz*3.4,sz*3.4,extra);
      for(const [sv,sz,bot] of [[20.15,6,by+8],[15.6,6,by-15]])b+=sqb(sv,sz,bot,'rx="2" fill="none" stroke="#8a9a96" stroke-width="1.1" stroke-dasharray="4 3"');
      b+=cable([[X(24.8),Y(canTop)],[X(24.8),by+16],[X(31.3),by+16],[X(31.3),by+8]],'white',6);
      b+=sqb(31.3,4.6875,by+8,'rx="2" fill="#fdf5e2" stroke="#0c6862" stroke-width="2.2" stroke-dasharray="5 3"');
      b+=ring(X(24.8),Y(99),'1');
      t+=T(190,deck-6,'roof deck: 1 ½″ min clearance (no screws)','warn','middle');
      t+=T(X(0)+6,top+14,'ceiling','ctx','start');
      t+=T(X(st.s_from_se_end_in)-6,Y(66),'Subpanel','lab-b','end');
      t+=T(X(24.8)-16,Y(99)+4,'Cable 1 (14/2)','lab-b','end');
      t+=T(X(46),by-36,'Kitchen Light Box (4-11/16″ × 2-1/8″)','lab-b','start')+T(X(46),by-22,'Room lights spliced now','warn','start');
      return draw(Y(50)+18,'Kitchen Light Box above the Subpanel, with the spare conduit boxes B and C (C optional)',b+t);
    };
    const entry=()=>{
      const F=wall({k:3.2,s0:0,s1:58,hmax:74,dir:'rtl',ox:78,oy:26}),{X,Y}=F;let b=F.base,t='';
      b+=F.band(LT.entryMin,LT.entryMax,sw.aff_in,3.4)+F.box(sw.station_in,sw.aff_in,false,'#0c6862',4);
      b+=F.floor+F.corner;
      b+=F.vdim(48,0,sw.aff_in);t+=T(X(48)-6,Y(24),inch(sw.aff_in)+' up','big','end');
      t+=T(X(LT.entryMax)-6,Y(sw.aff_in+3),'Entry box (deep 2-gang)','lab-b','end')+T(X(LT.entryMax)-6,Y(sw.aff_in-2),'2 plain dimmers · range 4″–10″','ctx','end');
      t+=T(X(0),18,'NE corner (0″)','lab-b','end')+T(X(58),18,'west','ctx','start')+T(X(0)+6,Y(54),'hallway','ctx','start');
      const tp=F.tape(Y(0)+24,[{s:sw.station_in,text:inch(sw.station_in)}],'from NE corner');
      return draw(Y(0)+56,'Entry dimmer box on north wall',b+tp.b+t+tp.t);
    };
    /* Now: cable 1 up, cable 2 across and down, the two dimmer legs back up and coiled. Later (dashed): the draft runs. */
    const runPic=()=>{
      let b='',t='';const deck=24,ceil0=134;
      b+=rect(12,deck,356,ceil0-deck,'fill="#f4f1e6"')+line(12,deck,368,deck,'stroke="#7a5a2a" stroke-width="2.8"')+line(12,ceil0,368,ceil0,'stroke="#123f37" stroke-width="2.4"');
      b+=rect(22,176,54,40,'rx="3" fill="#dfe9e2" stroke="#1d4945" stroke-width="2"');
      b+=cable([[48,176],[48,82]],'white',6)+cable([[60,70],[326,70],[326,192]],'white',6);
      b+=cable([[314,192],[314,104]],'white',5)+cable([[302,192],[302,104]],'white',5);
      b+='<circle cx="314" cy="96" r="7" fill="none" stroke="#0c6862" stroke-width="2.2"/><circle cx="302" cy="96" r="7" fill="none" stroke="#0c6862" stroke-width="2.2"/>';
      b+=path([[295,96],[110,96],[110,140]],LATER)+path([[200,96],[200,140]],LATER)+path([[160,96],[160,140]],LATER);
      for(const x of [110,160,200])b+='<circle cx="'+x+'" cy="148" r="7" fill="#fff" stroke="#0c6862" stroke-width="2.2" stroke-dasharray="3 2"/>';
      b+=rect(36,58,24,24,'rx="3" fill="#fdf5e2" stroke="#0c6862" stroke-width="2" stroke-dasharray="4 3"')+rect(296,192,38,36,'rx="3" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=ring(48,154,'1')+ring(296,70,'2');
      t+=T(49,234,'Subpanel','lab-b');
      t+=T(68,51,'Kitchen Light Box','lab-b','start')+T(68,64,'room lights spliced now','ctx','start');
      t+=T(290,214,'Entry box','lab-b','end')+T(290,229,'(2 dimmers)','ctx','end');
      t+=T(276,118,'2 legs coiled','lab-b','end');
      t+=T(160,172,'later: draft lights','ctx');
      t+=T(360,42,'attic','ctx','end');
      return draw(244,'Now: 1 up to the attic box, 2 across and down to the entry box, two dimmer legs back up and coiled. Later, dashed: the draft runs to the lights',b+t);
    };
    const at=(P,id)=>id==='ENTRY'?[P.X(P.W-sw.station_in),P.Y(0)+2]:[P.X(P.W-Lt(id).east_west_x_in),P.Y(P.H-Lt(id).south_north_y_in)];
    const ceilingMarks=()=>{
      const P=plan(f,{k:2.0,ox:30,oy:24});let b=P.b,t=P.t;const {X,Y}=P;
      for(const v of lights){const [x0,x1]=v.x_range_in,[n0,n1]=v.y_range_in;
        b+=rect(X(P.W-x1),Y(P.H-n1),(x1-x0)*P.k,(n1-n0)*P.k,'fill="#bfe6d6" stroke="#15766a" stroke-width="1.2"');}
      for(const v of lights){const [cx,cy]=at(P,v.id);b+='<circle cx="'+r1(cx)+'" cy="'+r1(cy)+'" r="7.5" fill="#fff" stroke="#0c6862" stroke-width="2.4" stroke-dasharray="3 2"/>';}
      const lab=(id,dx,dy,anchor)=>{const [cx,cy]=at(P,id);return T(cx+dx,cy+dy,id,'lab-b',anchor);};
      t+=lab('R1',0,-12,'middle')+lab('R2',0,-12,'middle')+lab('R3',0,22,'middle')+lab('R4',-12,22,'end')+lab('R5',0,-12,'middle')+lab('P1',12,-8,'start');
      b+=sq(...at(P,'ENTRY'),'#0c6862',11);
      const dy=Y(P.H)+15;
      t+=T(190,dy+6,'DRAFT spots: not fixed','warn')+T(190,dy+22,'W = west of east wall · N = north of south wall','ctx');
      return draw(dy+30,'Draft ceiling light spots, not fixed: five recessed lights and the sink pendant, each with the range it may move in',b+t);
    };
    const runsPlan=()=>{
      const P=plan(f,{k:1.85,ox:26,oy:24});let b=P.b,t=P.t;const {X,Y}=P;
      const ax=P.W-5,ay=P.H-pc;
      b+=path([[X(ax),Y(ay)],[X(ax),Y(4)],at(P,'ENTRY')],'stroke="#0c6862" stroke-width="3"');
      for(const [a,z] of TREE)b+=path([at(P,a),at(P,z)],LATER);
      for(const v of lights){const [cx,cy]=at(P,v.id);b+='<circle cx="'+r1(cx)+'" cy="'+r1(cy)+'" r="7" fill="#fff" stroke="#0c6862" stroke-width="2.2" stroke-dasharray="3 2"/>';}
      b+=sq(X(ax),Y(ay),'#fdf5e2',13)+sq(...at(P,'ENTRY'),'#0c6862',13);
      t+=T(X(ax)-12,Y(ay)-32,'Kitchen Light Box','lab','end');
      t+=T(at(P,'ENTRY')[0]-14,Y(0)-5,'entry dimmers','lab-b','end');
      t+=T(X(P.W/2),Y(P.H*0.55),'D1: R2, R3, R1, R4, R5 · D2: P1','lab-b');
      const jy=Y(P.H)+12;
      b+=pillBox(14,jy,352,32,'#f7faf7','#bfd0cc');
      t+=T(190,jy+20,'Joist holes: ¾″ centered (2″+ from edges) · never cut','warn');
      return draw(jy+48,'Later, after the cabinets: the draft attic runs and the joist-hole rule',b+t);
    };
    return sheet('g-go5-run',
      opener(5,cue5,['Circuit 8 (15 A white 14/2) feeds the Kitchen Light Box in the attic. The four room-light feeds are spliced in it now.','<b>DRAFT:</b> the light positions are not fixed. The owner sets them once the cabinets are in. Before the north wall closes, only the entry box and its three cables go in.',T_NOTE],panelMini([8],{8:'#8 · Lights'}),'Part 5 uses breaker 8.')+
      action(5,1,'Set the Kitchen Light Box','Sources: go-lights.js FIELD Kitchen Light Box; electrical/SPEC.md Rev R15.',
        ['The <b>Kitchen Light Box</b> above the Subpanel: a <b>4-11/16″ × 2-1/8″ metal box</b> (42 cu in), bonded, blank cover.',
         'Its six 14/2 are <b>spliced live now</b> on bridged Wago 221-415 blocks: cable 1 from the panel, cable 2 to the entry box and the four room-light feeds (dining, living, bedroom, hallway).',
         'Run <b>Cable 1</b> straight up from the Subpanel bay through a fire-caulked ¾″ hole into this box.'],
        [withWhat('4-11/16″ × 2-1/8″ metal box + blank cover, cable clamps, Wago 221-415 lever connectors with #14 jumpers.')],
        'Facing the fridge wall; attic above ceiling.',atticBox(),''))+
    sheet('g-go5-boxes',
      action(5,2,'Mark the entry dimmer box','Sources: go-lights.js FIELD Entry dimmer box.',
        ['Mount a deep 2-gang plastic box upright on the nearest stud inside <b>4″–10″</b> from the NE corner, <b>48″ up</b>.',
         'Keep the cover plate clear of hallway corner trim.',
         'It goes in <b>before the north wall closes</b>.'],
        [withWhat('tape measure, level, 1 deep 2-gang plastic box.')],
        'NE corner is on your right.',entry(),'')+
      action(5,3,'Pull the entry box cables, then stop','Sources: plan data route 8.',
        ['All lighting runs use '+f.pill(8)+' on 15 A Circuit 8.',
         '<b>Cable 2</b> crosses the attic and drops into the entry box.',
         '<b>Two legs</b>, one per dimmer, go back up through the top plate. Coil and label them in the attic: <b>D1 recessed</b>, <b>D2 pendant</b>.',
         '<b>Do not drill any ceiling hole.</b> The lights wait for the owner’s layout.'],
        [withWhat('white 14/2 cable, snap-on connectors, staples, labels, fire caulk.')],
        'Side diagram: solid now, dashed later.',runPic(),''))+
    sheet('g-go5-pull',
      action(5,4,'Later: the ceiling lights (DRAFT)','Sources: go-lights.js OWNER Light layout.',
        ['<b>Wait</b> until the ceiling drywall and the cabinets are in and the owner has set the layout.',
         'Then <b>mark each spot from below and drill the holes first</b>, inside the green range; move only to miss a joist.',
         'Then <b>set each box from the attic</b> over its hole; P1 on 2× blocking, its box rated for the pendant.',
         'Measure from the finished wall faces, not the studs.'],
        [ask('set the light layout once the cabinets are in.'),
         withWhat('tape measure, 4″ downlights with their junction boxes, metal pendant box, 2× blocking.')],
        'Top view, north up. Green: the range each light may move in.',ceilingMarks(),'')+
      action(5,5,'Later: run the attic cables & seal','Sources: go-lights.js FIELD Attic path.',
        ['Then run the cables in the attic: <b>D1</b> to R2; R2 to R3 and to R1; R1 to R4; R4 to R5. <b>D2</b> to P1.',
         'R2 takes three cables: if its box is not marked for three, splice in a bonded 4″ square metal box, at least 1 ½″ deep, beside it.',
         'Cross joists through centered <b>¾″ mid-height holes</b> (2″+ from top and bottom). Seal every ceiling and top-plate hole airtight; fire caulk at the top plates.'],
        [withWhat('compact impact driver (or right-angle drill) + ¾″ stubby auger bit (¼″ hex), headlamp, staples, airtight sealant, fire caulk.')],
        'Top view of the draft attic paths.',runsPlan(),'')+
      checkBar(5,6,'Before close-in: cable 1 to the attic box; entry box at 48″ with its three cables labeled; D1 and D2 legs coiled in the attic; top plates fire-caulked; no ceiling holes.'));
  }

  /* =============================== Part 6: Before Closing Walls =============================== */
  const ALL8=[1,2,3,4,5,6,7,8];
  const DIR={1:'#1 East',2:'#2 Sink/rng',3:'#3 Fridge',4:'#4 Dishw.',5:'#5 Disp.',6:'#6 Range',7:'#7 Hood',8:'#8 Lights'};
  function boxesPlan(f,P){
    let b='';const {X,Y}=P;
    for(const id of ['E1','E2','REF-1']){const v=f.dev(id);b+=sq(X(P.W),Y(P.H-v.station_in),'#0c6862',9);}
    for(const id of ['S1','S2','DW-GD']){const v=f.dev(id);b+=sq(X(P.W-v.station_in),Y(P.H),'#0c6862',9);}
    for(const id of ['W1','RG-CAB']){const v=f.dev(id);b+=sq(X(P.W-P.N),Y(P.A-v.station_in),'#0c6862',9);}
    {const v=f.dev('W2');b+=sq(X(P.W-P.N+v.station_in),Y(0),'#0c6862',9);}
    const sw=f.dev('SW-ENTRY');
    b+=sq(X(P.W-sw.station_in),Y(0),'#0c6862',9);
    return b;
  }
  function part6(d){
    const f=facts(d),cue6='Walk every wall clockwise starting at the fridge wall.';
    const walk=()=>{const P=plan(f,{k:1.95,ox:30,oy:24});let b=P.b+boxesPlan(f,P),t=P.t;const {X,Y}=P;
      t+=check(X(P.W)-10,Y(56),'Fridge wall','end')+check(X(P.W)-10,Y(80),'36″ Subpanel coils','end');
      t+=check(X(42),Y(95),'Sink wall & cover cavity','start')+check(X(P.W-P.N)+10,Y(42),'Range wall','start');
      t+=check(X(P.W-P.N/2),Y(0)+18,'Entry dimmers','middle')+check(X(P.W-P.N)+10,Y(26),'Attic: no ceiling holes','start');
      return draw(Y(P.H)+12,'Rough-in inspection walk map',b+t);};
    const photo=()=>{let b='',t='';
      b+=rect(90,10,200,196,'rx="16" fill="#fffefa" stroke="#123f37" stroke-width="2.4"')+rect(102,26,176,160,'fill="#eef3f1" stroke="#9fb0ac" stroke-width="1.2"');
      b+=line(116,26,116,186,'stroke="#123f37" stroke-width="2.4"')+line(102,176,278,176,'stroke="#123f37" stroke-width="2.4"');
      b+=rect(182,82,34,20,'rx="2" fill="#0c6862" stroke="#fff" stroke-width="1.5"');
      b+=rect(116,118,88,11,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"')+rect(240,94,11,82,'fill="#f6d23c" stroke="#8a6d00" stroke-width="1.2"');
      for(let x=126;x<200;x+=12)b+=line(x,118,x,123,'stroke="#5a4700" stroke-width="1.2"');
      for(let y=170;y>98;y-=12)b+=line(240,y,245,y,'stroke="#5a4700" stroke-width="1.2"');
      t+=T(199,73,'box','lab-b')+T(160,141,'tape from corner','lab','middle')+T(234,158,'tape from','lab','end')+T(234,171,'floor','lab','end');
      return draw(214,'Photo framing with two tape measures',b+t);};
    return sheet('g-go6-check',
      opener(6,cue6,['Do not close any wall until every check and photo is complete.'],panelMini(ALL8),'All 8 kitchen circuits.')+
      action(6,1,'Check boxes, nail plates & labels','Sources: goes.js WALL_CHECKS.',
        ['All boxes sit inside green zones; counter outlets at 42″, West 1 and West 2 at 39 1/2″; West 1 flush with the stone.',
         'All stud holes are centered (no notches) with <b>1/16″ steel nail plates</b> and staples within 8″.',
         'Cables are labeled at both ends with <b>36″ coils</b> at the Subpanel; empty 1″ range conduit has pull string.',
         'Every top-plate hole is sealed with fire caulk. Electrician checks #1 and #3 lower north, 80 A feeder south side, existing bottom connectors, and 1 ¼″ setback on recessed blocking.'],
        [withWhat('tape measure, marker, flashlight, spare labels, 1/16″ nail plates, fire caulk.')],
        '',walk(),'Squares: wall boxes. The ceiling lights wait for the owner’s layout.')+
      action(6,2,'Take tape-measure photos before drywall','Source: goes.js builderBeforeClose.',
        ['Shoot each full wall, then close-ups of every box with horizontal and vertical tapes readable in frame.',
         'Shoot the Subpanel coils, cover-wall backing, and attic top-plate penetrations.'],
        [stop('before covering if any box sits outside its green zone or an owner choice is open.'),
         withWhat('phone camera, 2 tape measures.')],
        '',photo(),''));
  }

  /* =============================== Part 7: Outlets, Switches & Lights =============================== */
  function part7(d){
    const f=facts(d),A=f.A,C0=f.counter,cue7='Install devices only after walls, tile and paint are finished.';
    const CAB=f.dev('RG-CAB'),lights=d.kitchen_devices.filter(v=>v.wall==='ceiling');
    const counters=()=>{const P=plan(f,{k:2.05,ox:30,oy:24});let b=P.b,t=P.t;const {X,Y}=P;
      const e=id=>f.dev(id).station_in;
      for(const id of ['E1','E2'])b+=sq(X(P.W),Y(P.H-e(id)),'#0c6862',12);
      for(const id of ['S1','S2'])b+=sq(X(P.W-e(id)),Y(P.H),'#0c6862',12);
      b+=sq(X(P.W-P.N),Y(P.A-e('W1')),'#0c6862',12)+sq(X(P.W-P.N+e('W2')),Y(0),'#0c6862',12);
      t+=T(X(P.W)-12,Y(P.H-e('E1'))+5,'East 1','lab-b','end')+T(X(P.W)-12,Y(P.H-e('E2'))+5,'East 2','lab-b','end');
      t+=T(X(P.W-e('S1')),Y(P.H)+22,'South 1','lab-b')+T(X(P.W-e('S2')),Y(P.H)-13,'South 2','lab-b');
      t+=T(X(P.W-P.N)+12,Y(P.A-e('W1'))-6,'West 1','lab-b','start')+T(X(P.W-P.N+e('W2'))+10,Y(0)+18,'West 2','lab-b','start');
      t+=T(X(P.W/2)-16,Y(P.H*0.62),'All 6: 20 A GFCI · sideways · LINE only','lab-b');
      return draw(Y(P.H)+30,'Six sideways 20 A GFCI counter outlets',b+t);};
    const faces=()=>{let b='',t='';
      const plate=(x,y,w,h)=>rect(x,y,w,h,'rx="6" fill="#fffefa" stroke="#123f37" stroke-width="2.2"');
      const duplex=(cx,cy)=>{let s='';for(const dy of [-18,18]){s+='<ellipse cx="'+cx+'" cy="'+(cy+dy)+'" rx="15" ry="13" fill="#eef1f1" stroke="#35524d" stroke-width="1.6"/>'+rect(cx-8,cy+dy-6,3,9,'fill="#35524d"')+rect(cx+5,cy+dy-6,3,9,'fill="#35524d"')+'<circle cx="'+cx+'" cy="'+(cy+dy+7)+'" r="2.4" fill="#35524d"/>';}return s;};
      const gfci=(cx,cy)=>{let s='';for(const dy of [-22,22])s+=rect(cx-15,cy+dy-11,30,22,'rx="4" fill="#eef1f1" stroke="#35524d" stroke-width="1.6"')+rect(cx-6,cy+dy-6,3,9,'fill="#35524d"')+rect(cx+3,cy+dy-6,3,9,'fill="#35524d"');
        s+=rect(cx-11,cy-5,9,10,'rx="2" fill="#123f37"')+rect(cx+2,cy-5,9,10,'rx="2" fill="#a84519"');return s;};
      b+=plate(28,54,74,108)+duplex(65,108);
      b+=plate(158,54,202,108)+gfci(206,108)+gfci(312,108);
      t+=T(65,36,'Fridge (12″ up)','lab-b')+T(65,182,'Plain 20 A','lab-b')+T(65,199,'(GFCI at breaker)','ctx');
      t+=T(259,36,'Under-sink 2-gang (15″ up)','lab-b')+T(206,182,'20 A GFCI','lab-b')+T(206,199,'#4 Dishwasher','ctx');
      t+=T(312,182,'15 A GFCI','lab-b')+T(312,199,'#5 Spare','ctx');
      return draw(212,'Fridge outlet and under-sink 2-gang outlets',b+t);};
    const rangeDevices=()=>{
      const k=4.5,Wl=wall({k,s0:0,s1:A,hmax:48,dir:'ltr',ox:(VW-A*k)/2,oy:26});const {X,Y,R}=Wl;let b=Wl.base,t='';
      b+=R(f.wLeft.start_in,f.wLeft.end_in,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"')+R(f.wRight.start_in,A,0,C0,'fill="#e8eeea" stroke="#a9bab5" stroke-dasharray="5 3"');
      b+=R(f.range.start_in,f.range.end_in,0,C0,'fill="#f3f5f5" stroke="#a9bab5" stroke-dasharray="2 3"');
      b+=Wl.floor+Wl.corner;
      b+=Wl.box(CAB.station_in,CAB.aff_in,false)+rect(X(COND.at)-7,Y(COND.up)-7,14,14,'fill="#fff" stroke="#35524d" stroke-width="2"');
      t+=T(X(0),18,'South step (0″)','lab-b','start')+T(X(A),18,'north','ctx','end');
      t+=T(X(COND.at)-9,Y(9),'Empty 240 V box:','lab-b','end')+T(X(COND.at)-9,Y(4.5),'blank metal cover','ctx','end');
      t+=T(X(CAB.station_in),Y(24),'15 A range outlet','lab-b')+T(X(CAB.station_in),Y(19.5),'(52″, 12″ up)','ctx');
      return draw(Y(0)+12,'Range outlet in right cabinet and blank cover on future 240 V box',b+t);};
    const pendant=()=>{
      const P=plan(f,{k:2.0,ox:30,oy:24});let b=P.b,t=P.t;const {X,Y}=P;
      for(const v of lights){const cx=X(P.W-v.east_west_x_in),cy=Y(P.H-v.south_north_y_in);b+='<circle cx="'+r1(cx)+'" cy="'+r1(cy)+'" r="7.5" fill="#fff" stroke="#0c6862" stroke-width="2.4" stroke-dasharray="3 2"/>';t+=T(cx,cy-12,v.id,'lab-b');}
      const sw=f.dev('SW-ENTRY');b+=sq(X(P.W-sw.station_in),Y(0)+2,'#0c6862',11);
      const dy=Y(P.H)+15;
      t+=T(190,dy+6,'DRAFT: owner sets the layout first','warn');
      return draw(dy+20,'Draft ceiling light spots: five recessed lights on Dimmer 1, the sink pendant P1 on Dimmer 2',b+t);};
    const devicePhotos=()=>{
      let b='',t='';
      b+=pillBox(6,4,116,144,'#fff','#bfd0cc');
      b+='<image href="'+PH.gfci20a.uri+'" x="18" y="10" width="92" height="96" preserveAspectRatio="xMidYMid meet"/>';
      t+=T(64,121,'20 A TR GFCI','lab-b')+T(64,140,'LINE only','ctx');
      b+=pillBox(132,4,116,144,'#fff','#bfd0cc');
      b+='<image href="'+PH.wago221.uri+'" x="138" y="14" width="104" height="90" preserveAspectRatio="xMidYMid meet"/>';
      t+=T(190,121,'Wago 221','lab-b')+T(190,140,'lever splice','ctx');
      b+=pillBox(258,4,116,144,'#fff','#bfd0cc');
      b+='<image href="'+PH.boxCeil.uri+'" x="264" y="14" width="104" height="90" preserveAspectRatio="xMidYMid meet"/>';
      t+=T(316,121,'Pendant box','lab-b')+T(316,140,'Part 5, later','ctx');
      return draw(152,'Real hardware photos: 20 A TR GFCI outlet, Wago 221 lever connector, and a metal ceiling box for the pendant',b+t);};
    return sheet('g-go7-devices',
      opener(7,cue7,[T_NOTE],panelMini(ALL8),'All 8 kitchen circuits.')+
      action(7,1,'Install the 6 counter GFCI outlets','Sources: goes.js DEVICES.',
        ['Mount six <b>20 A tamper-resistant GFCI outlets</b> sideways with horizontal cover plates.',
         'Wire every counter GFCI on <b>LINE terminals only</b> (keep LOAD taped; pigtail power forward).'],
        [withWhat('six 20 A GFCI outlets, six horizontal plates, lever connectors.')],
        '',counters(),'')+
      action(7,2,'Match the outlets & lever splices','Source: Unit 4 OEM manuals.',
        ['<b>Wago 221 lever connectors:</b> lift orange lever, push stripped copper in fully, snap lever flat.',
         '<b>No disposal:</b> nothing goes on the counter or the wall for one; the right under-sink outlet stays ready for a tenant.'],
        [],'',devicePhotos(),''))+
    sheet('g-go7-outlets',
      action(7,3,'Install fridge & under-sink outlets','Sources: goes.js DEVICES.',
        ['<b>Fridge:</b> plain 20 A tamper-resistant outlet upright.',
         '<b>Under-sink 2-gang:</b> 20 A GFCI on left (#4 dishwasher) and 15 A GFCI on right (#5, no disposal: kept for a tenant), wired on LINE only with separate neutrals.'],
        [withWhat('1 plain 20 A outlet + plate, 1 × 20 A GFCI, 1 × 15 A GFCI, 2-gang plate.')],
        '',faces(),'')+
      action(7,4,'Install range outlet, hood & blank cover','Sources: goes.js DEVICES.',
        ['<b>Range cabinet box:</b> 15 A GFCI outlet on LINE only inside right base cabinet (standard 15 A AFCI breaker).',
         '<b>Vent hood:</b> hardwire straight from the high hood box.',
         '<b>Empty 240 V box:</b> fit a blank metal cover (conduit stays empty).'],
        [withWhat('15 A GFCI outlet + plate, blank metal cover.')],
        '',rangeDevices(),''))+
    sheet('g-go7-lights',
      action(7,5,'Install dimmers & ceiling lights','Sources: go-lights.js OWNER.',
        ['<b>Entry 2-gang box:</b> two plain LED wall dimmers (no hub, no remote, no pairing, no sensor): <b>Dimmer 1</b> recessed lights, <b>Dimmer 2</b> sink pendant.',
         '<b>Ceiling (DRAFT):</b> 4″ recessed downlights and the sink pendant P1, where the owner sets them once the cabinets are in.'],
        [ask('confirm the light layout, the dimmer and the pendant models before buying.'),
         withWhat('2 plain LED dimmers + 2-gang plate, the recessed downlights, the sink pendant.')],
        '',pendant(),'')+
      action(7,6,'Electrician checks breakers & tests','Sources: goes.js DEVICE_RULES.',
        ['<b>Electrician only:</b> circuits 1–8 are landed and connected in this pass (Part 1 order); check the handle lock on breaker 7 (hood).',
         'Test every GFCI and AFCI button, verify hood & lights, confirm fridge and range push back flush, and fill in the panel card.'],
        [withWhat('Type BR breakers, breaker 7 handle lock, plug-in GFCI tester, panel directory card.')],
        '',panelMini(ALL8,DIR),''));
  }

  /* =============================== Part 8: Open Choices & Supplies =============================== */
  function part8(d){
    const routes=[1,2,3,4,5,6,7,8].map(n=>d.planned_wire_routes.find(v=>v.sp===n));
    const yFt=routes[0].cut_length_ft+routes[1].cable_a_cut_length_ft+routes[1].cable_b_cut_length_ft+routes[1].w1_w2_cut_length_ft+routes[2].cut_length_ft+routes[3].cut_length_ft;
    const wFt=routes[4].cut_length_ft+routes[5].cut_length_ft+routes[6].cut_length_ft+routes[7].cut_length_ft;
    const yBuy=Math.ceil(yFt*1.15),wBuy=Math.ceil(wFt*1.15);
    const choices=[
      ['North entry wall outlet','One outlet midway on circuit 1 or 2, or none where fixed cabinets cover wall','Part 2'],
      ['Short step wall outlet','One outlet near step corner on circuit 1 or 2, or none where cabinets cover wall','Part 4'],
      ['Dishwasher model','24″ finished-front dishwasher model open (circuit 4 & left outlet go in now)','Parts 3, 7'],
      ['Light layout (draft)','Draft: 5 recessed lights on Dimmer 1 and a sink pendant on Dimmer 2; the owner sets the layout once the cabinets are in','Parts 5, 7'],
      ['Sink pendant fixture','Model and hang height open','Parts 5, 7'],
      ['Dimmer model','Two plain LED wall dimmers (no hub, no remote, no pairing, no sensor)','Parts 5, 7']
    ];
    const shop=[
      ['Romex cable','Yellow 12/2: ~'+yBuy+' ft ('+yFt+' ft plan + 15%) · White 14/2: ~'+wBuy+' ft ('+wFt+' ft plan + 15%; the light runs measured once the layout is set)'],
      ['Type BR breakers','20 A AFCI ×3 (#1, #2, #4); 20 A AFCI/GFCI ×1 (#3); 15 A AFCI ×4 (#5, #6, #7, #8); handle lock ×1 (#7)'],
      ['Outlets & dimmers','20 A GFCI ×7; 15 A GFCI ×2 (#5 under sink, #6 range right base); plain 20 A ×1 (fridge); plain LED dimmers ×2'],
      ['Plastic & ceiling boxes','Deep 1-gang plastic ×6 (5 counters + range); 1-gang adjustable box (or tile ring) ×1 (West 1, flush with the stone); flush 1-gang ×1 (fridge); deep 2-gang ×2 (under-sink + entry); ceiling light boxes: once the owner sets the layout'],
      ['Conduits & metal boxes','Electrician: 1 ¼″ EMT for spare conduit B (and C if run; one or two not yet decided) + fittings, a 6″ × 6″ × 4″ covered metal box for each; empty 1″ range conduit + covered metal box; Kitchen Light Box 4-11/16″ × 2-1/8″ metal'],
      ['Drilling & hardware','Compact impact driver (or right-angle drill); ¾″ & 1″ impact-rated stubby auger bits (¼″ hex shank); snap-on plastic connectors; Wago lever connectors; 1/16″ pronged steel nail plates; staples; fire caulk; pull strings; 1×2 guard strips; labels']
    ];
    const suppliesPhotoGrid=()=>{
      let b='',t='';
      const card=(x,y,img,w,h,title,sub)=>{
        return pillBox(x,y,180,130,'#fff','#bfd0cc')+
          '<image href="'+img+'" x="'+(x+10)+'" y="'+(y+8)+'" width="'+w+'" height="'+h+'" preserveAspectRatio="xMidYMid meet"/>'+
          T(x+90,y+105,title,'lab-b')+T(x+90,y+122,sub,'ctx');
      };
      b+=card(6,4,PH.impactDriver.uri,160,80,'Compact impact driver','+ ✓ ¼″ hex stubby bit');
      b+=card(194,4,PH.box1g.uri,160,80,'Deep plastic wall box','1-gang & 2-gang boxes');
      b+=card(6,142,PH.boxCeil.uri,160,80,'Fixture ceiling box','after the layout');
      b+=card(194,142,PH.wago221.uri,160,80,'Wago 221 splice','2, 3 & 5-port levers');
      b+=card(6,280,PH.gfci20a.uri,160,80,'20 A & 15 A TR GFCI','7 × 20 A + 2 × 15 A');
      b+=card(194,280,PH.caulkGun.uri,160,80,'Fire-block caulk','Top-plate & fireblocks');
      /* Bottom strip: Pronged 1/16 in steel nail plate + Snap-on plastic Romex connector */
      b+=pillBox(6,418,180,74,'#fffefa','#bfd0cc');
      b+=rect(18,432,34,42,'rx="2" fill="#cfd6d9" stroke="#4f5b60" stroke-width="1.5"');
      b+=line(13,438,18,438,'stroke="#4f5b60" stroke-width="2.2"')+line(13,468,18,468,'stroke="#4f5b60" stroke-width="2.2"');
      b+=line(52,438,57,438,'stroke="#4f5b60" stroke-width="2.2"')+line(52,468,57,468,'stroke="#4f5b60" stroke-width="2.2"');
      t+=T(64,450,'1/16″ nail plate','lab-b','start')+T(64,468,'hammer teeth flat','ctx','start');
      b+=pillBox(194,418,180,74,'#fffefa','#bfd0cc');
      b+='<circle cx="222" cy="455" r="15" fill="#dfe5e8" stroke="#4f5b60" stroke-width="2"/>';
      b+='<circle cx="222" cy="455" r="7.5" fill="#fffefa" stroke="#0c6862" stroke-width="1.8"/>';
      b+=rect(210,437,24,4.5,'rx="2" fill="#1a73e8"');
      t+=T(246,450,'Snap-on clamp','lab-b','start')+T(246,468,'side & top exits','ctx','start');
      return draw(498,'Visual hardware and supplies recognition guide',b+t);
    };
    return sheet('g-go8-models',
      '<div class="endpage" id="p8-owner">'+progStrip(8)+'<p class="part-name">Guided Plan</p><h1>Part 8: Open Choices &amp; Supplies</h1><p class="note-line">Rough-in boxes and cables go in now. Ask the owner before covering walls or buying open fixtures.</p>'+
      '<h2>Open owner choices</h2>'+tbl(['Choice','Options','Where'],choices)+
      '<h2>Supplies checklist (Parts 1 to 7)</h2>'+tbl(['Category','Items'],shop,'stack parts')+'</div>')+
    sheet('g-go8-supplies',
      '<div class="endpage" id="p8-photos"><h2>Visual parts &amp; tool guide</h2><p class="note-line">Match these parts in the supply bin before starting rough-in and device trim.</p><figure style="max-width:460px;margin:6px auto">'+suppliesPhotoGrid()+'</figure></div>');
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

  const ES_PRINT_CSS='@media print{.action p{margin:1.8px 0;line-height:1.22}.endpage th,.endpage td{line-height:1.18;padding-top:1.5px;padding-bottom:1.5px}.endpage table{margin:2px 0}.endpage h2{margin:4px 0 1px}}';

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
