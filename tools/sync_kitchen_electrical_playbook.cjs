#!/usr/bin/env node
// Rewrites `cold_start_playbook` in both kitchen electrical plan-data files from the authored teaching sequence
// (plans/kitchen-electrical/teaching.js). Run it after changing step text in teaching.js, details.js or wiring.js,
// then run `node plans/kitchen-electrical/render-editions.cjs`. Needs only Node. Usage: node tools/sync_kitchen_electrical_playbook.cjs
const fs=require('fs'),path=require('path'),root=path.resolve(__dirname,'..');
const T=require(path.join(root,'plans/kitchen-electrical/teaching.js'));
for(const f of ['content/data/kitchen-electrical-plan-data.json','project-candidate/kitchen/kitchen-electrical-plan-data.json']){
  const file=path.join(root,f);
  if(!fs.existsSync(file)){console.log('skipped   '+f+' (not in this checkout)');continue;}
  const before=fs.readFileSync(file,'utf8'),d=JSON.parse(before);
  // Replace only the playbook block as text, so every other byte of the file (number formatting included) stays as it is.
  const key='\n  "cold_start_playbook": ',start=before.indexOf(key);
  if(start<0||before.indexOf(key,start+1)>=0)throw new Error('Expected exactly one top-level cold_start_playbook in '+f);
  const block=v=>key+JSON.stringify(v,null,2).replace(/\n/g,'\n  ');
  const old=block(d.cold_start_playbook);
  if(!before.startsWith(old,start))throw new Error('cold_start_playbook in '+f+' is not in the two-space layout this script writes; nothing changed');
  const after=before.slice(0,start)+block(T.playbook(d.cold_start_playbook))+before.slice(start+old.length);
  JSON.parse(after);
  if(after!==before)fs.writeFileSync(file,after);
  console.log((after===before?'unchanged ':'updated   ')+f);
}
