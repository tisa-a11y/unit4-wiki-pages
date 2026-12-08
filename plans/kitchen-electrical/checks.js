/* Kitchen electrical R14 Interactive Plan: the live limit checks. Pure functions, no page access, so Node can test them.
   Every limit comes from a FIELD row's `ctl` numbers (goes.js); the only fixed numbers are the code numbers the
   Guided Plan prints: 24″ coverage, 48″ between counter outlets, 20″ above the counter, 1 1/4″ to a stud face,
   40% of the stud depth, four 2-wire cables in one sealed hole.
   Each check returns {ok, code, v}: `code` names the reason, `v` its numbers; reason(lang, result) words it. */
(function(root){
  'use strict';
  const COVER=24, GAP=48, CODE_MAX=20, FACE=1.25, HOLE_SHARE=0.4, HOLE_CABLES=4;

  /* Inches as a tape reads them: whole inches and sixteenths, never decimals. */
  function inch(x){
    if(!Number.isFinite(x))return '';
    const neg=x<0;let v=Math.round(Math.abs(x)*16);const w=Math.floor(v/16);let f=v%16,d=16;
    while(f&&f%2===0){f/=2;d/=2;}
    return (neg?'−':'')+(w||!f?String(w):'')+(f?(w?' ':'')+f+'/'+d:'')+'″';
  }

  const R=(ok,code,v={})=>({ok,code,v});

  /* A box or a level run inside its range. */
  function range(c,x,lo='min',hi='max'){
    if(!Number.isFinite(x))return R(false,'unset',{start:c.start});
    if(x<c[lo])return R(false,'low',{x,min:c[lo],max:c[hi]});
    if(x>c[hi])return R(false,'high',{x,min:c[lo],max:c[hi]});
    return R(true,'inside',{x,min:c[lo],max:c[hi]});
  }

  /* Counter outlet centre above the actual counter: the plan range first, the code limit over it. */
  function counterHeight(c,h){
    if(!Number.isFinite(h))return R(false,'unset',{start:c.start});
    if(h>(c.codeMax||CODE_MAX))return R(false,'codeHigh',{x:h,max:c.codeMax||CODE_MAX});
    return range(c,h);
  }

  /* Coverage of one counter piece, as a straight line (an L counter is unfolded around its corner).
     piece {from,to}; outlets [{name,at}] in the same line. Returns the uncovered stretches and any pair of
     neighbouring outlets more than 48″ apart (named in the order they were given). */
  function coverage(piece,outlets){
    const pts=outlets.map((o,i)=>Object.assign({i},o)).filter(o=>Number.isFinite(o.at)).sort((a,b)=>a.at-b.at);
    const gaps=[];let reach=piece.from;
    for(const o of pts){
      const lo=Math.max(piece.from,o.at-COVER);
      if(lo>reach+1e-9)gaps.push({from:reach,to:lo,len:lo-reach});
      reach=Math.max(reach,Math.min(piece.to,o.at+COVER));
    }
    if(piece.to>reach+1e-9)gaps.push({from:reach,to:piece.to,len:piece.to-reach});
    const spread=[];
    for(let i=1;i<pts.length;i++){const d=pts[i].at-pts[i-1].at;if(d>GAP+1e-9){const [x,y]=pts[i-1].i<pts[i].i?[pts[i-1],pts[i]]:[pts[i],pts[i-1]];spread.push({a:x.name,b:y.name,len:d});}}
    const ok=!gaps.length&&!spread.length;
    return {ok,code:ok?'covered':(spread.length?'spread':'gap'),v:{gaps,spread,len:gaps.reduce((s,g)=>s+g.len,0)}};
  }

  /* Two outlets around a corner, each measured from the corner: their sum is the distance between them. */
  function aroundCorner(a,b){
    if(!Number.isFinite(a)||!Number.isFinite(b))return R(true,'pending',{});
    return a+b>GAP+1e-9?R(false,'corner',{x:a+b,max:GAP}):R(true,'cornerOk',{x:a+b,max:GAP});
  }

  /* The fridge wall runs: inside 24″ to 34″, 2″ clear of the drilled row, below the panel strip. */
  function run(c,x,row){
    const r=range(c,x);if(!r.ok)return r;
    if(x>=c.strip)return R(false,'strip',{x,strip:c.strip});
    if(Number.isFinite(row)&&Math.abs(x-row)<c.clear)return R(false,'nearRow',{x,row,clear:c.clear});
    return r;
  }
  /* The drilled row: inside its range and 2″ clear of the two fridge-wall runs. */
  function row(c,x,runs){
    const r=range(c,x);if(!r.ok)return r;
    for(const y of runs||[])if(Number.isFinite(y)&&Math.abs(x-y)<c.clear)return R(false,'nearRun',{x,run:y,clear:c.clear});
    return r;
  }

  /* Top plate holes: up to four 2-wire cables in one sealed hole. */
  function hole(n,max=HOLE_CABLES){
    if(!Number.isFinite(n)||n<1)return R(true,'empty',{});
    return n>max?R(false,'tooMany',{x:n,max}):R(true,'holeOk',{x:n,max});
  }

  /* A stud hole: no wider than 40% of the stud depth; a steel nail plate when its edge is under 1 1/4″ from a face. */
  function studHole(depth,dia,edge){
    if(![depth,dia,edge].every(Number.isFinite))return R(true,'pending',{});
    if(dia>depth*HOLE_SHARE+1e-9)return R(false,'holeWide',{x:dia,max:depth*HOLE_SHARE});
    if(edge<FACE)return R(true,'plate',{x:edge,face:FACE});
    return R(true,'studOk',{x:edge,face:FACE});
  }

  const WORDS={
    en:{
      unset:v=>'Not set yet. Suggested start: '+inch(v.start)+'.',
      inside:v=>inch(v.x)+': inside '+inch(v.min)+' to '+inch(v.max)+'.',
      low:v=>inch(v.x)+' is below the range '+inch(v.min)+' to '+inch(v.max)+'.',
      high:v=>inch(v.x)+' is past the range '+inch(v.min)+' to '+inch(v.max)+'.',
      codeHigh:v=>'Code: no box more than '+inch(v.max)+' above the counter.',
      covered:()=>'Every counter point is within 24″ of an outlet.',
      gap:v=>'Code: '+inch(v.len)+' of counter is more than 24″ from an outlet.',
      spread:v=>'Code: '+v.spread.map(s=>s.a+' and '+s.b+' are '+inch(s.len)+' apart').join('; ')+'; 48″ is the most.',
      pending:()=>'Set both to check.',
      corner:v=>'Code: the two add up to '+inch(v.x)+' around the corner; 48″ is the most.',
      cornerOk:v=>'Around the corner: '+inch(v.x)+', within 48″.',
      strip:v=>'Panel strip: nothing at '+inch(v.strip)+' or higher.',
      nearRow:v=>'Too close to the drilled row at '+inch(v.row)+': stay '+inch(v.clear)+' away.',
      nearRun:v=>'Too close to a fridge wall run at '+inch(v.run)+': stay '+inch(v.clear)+' away.',
      empty:()=>'No cables in this hole.',
      holeOk:v=>v.x+' cables: fits one sealed hole.',
      tooMany:v=>v.x+' cables: needs another hole (four at most).',
      holeWide:v=>'Hole wider than 40% of the stud ('+inch(v.max)+' at most).',
      plate:v=>'Edge '+inch(v.x)+' from the face: a steel nail plate.',
      studOk:v=>'Edge '+inch(v.x)+' from the face: no plate needed.'
    },
    es:{
      unset:v=>'Todavía sin marcar. Para empezar: '+inch(v.start)+'.',
      inside:v=>inch(v.x)+': dentro de '+inch(v.min)+' a '+inch(v.max)+'.',
      low:v=>inch(v.x)+' queda abajo del rango de '+inch(v.min)+' a '+inch(v.max)+'.',
      high:v=>inch(v.x)+' se pasa del rango de '+inch(v.min)+' a '+inch(v.max)+'.',
      codeHigh:v=>'Código: ninguna caja a más de '+inch(v.max)+' sobre la cubierta.',
      covered:()=>'Cada punto de la cubierta queda a 24″ o menos de un contacto.',
      gap:v=>'Código: '+inch(v.len)+' de cubierta quedan a más de 24″ de un contacto.',
      spread:v=>'Código: '+v.spread.map(s=>s.a+' y '+s.b+' quedan a '+inch(s.len)).join('; ')+'; lo máximo es 48″.',
      pending:()=>'Marca los dos para revisar.',
      corner:v=>'Código: los dos suman '+inch(v.x)+' dando vuelta en la esquina; lo máximo es 48″.',
      cornerOk:v=>'Dando vuelta en la esquina: '+inch(v.x)+', dentro de 48″.',
      strip:v=>'Franja del subtablero: nada a '+inch(v.strip)+' o más arriba.',
      nearRow:v=>'Muy cerca de la hilera de barrenos en '+inch(v.row)+': deja '+inch(v.clear)+'.',
      nearRun:v=>'Muy cerca de un recorrido del muro del refrigerador en '+inch(v.run)+': deja '+inch(v.clear)+'.',
      empty:()=>'Sin cables en este barreno.',
      holeOk:v=>v.x+' cables: caben en un barreno sellado.',
      tooMany:v=>v.x+' cables: hace falta otro barreno (cuatro como máximo).',
      holeWide:v=>'Barreno más ancho que el 40% del montante ('+inch(v.max)+' como máximo).',
      plate:v=>'Orilla a '+inch(v.x)+' de la cara: placa protectora de acero.',
      studOk:v=>'Orilla a '+inch(v.x)+' de la cara: no hace falta placa.'
    }
  };
  function reason(lang,res){const w=(WORDS[lang]||WORDS.en)[res.code];return w?w(res.v||{}):'';}

  const API={COVER,GAP,CODE_MAX,FACE,HOLE_SHARE,HOLE_CABLES,inch,range,counterHeight,coverage,aroundCorner,run,row,hole,studHole,reason};
  if(typeof module!=='undefined'&&module.exports)module.exports=API;else root.KitchenChecks=API;
})(typeof window==='undefined'?globalThis:window);
