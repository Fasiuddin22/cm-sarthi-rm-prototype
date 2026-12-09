/*PREPFLOW*/
const L=(n,q,bag,lot)=>[n,q,bag,lot];
const STEP=[
{no:1,name:'Aqueous phase',eq:'MV-01 Mfg vessel',plan:'30 min',next:'2 · Oil phase',
 tasks:[['Charge DM water','1196.36 kg · metered','Tap when the water is ready.','Water is ready · Next'],['Heat to 85 °C','Wait until it is reached','Tap when 85 °C is reached.','85 °C reached · Next'],['Add 5 materials','One by one, in order','Now add the materials one by one.','Start with material 1']],
 mats:[L('Natrlquest E30','2.000','R010000160','AR261012'),L('Allantoin','2.000','R010000161','AR261001'),L('Sepinov EMT-10','1.000','R010000162','AR261014'),L('Solagum AX','4.960','R010000163','AR261116'),L('Hybloom Sodium Hyaluronate','0.040','R010000164','AR261015')]},
{no:2,name:'Oil phase',eq:'WV-01 Wax vessel',plan:'60 min',next:'4 · Addition to mfg vessel',
 tasks:[['Add 9 materials','One by one, in order','Add the materials one by one.','Start with material 1']],
 mats:[['Dub Helioptima','100.000','AR261005'],['Vitamin F Forte','0.400','AR261018'],['D-Panthenol Care','0.040','AR261004'],['Finester CC 8010','40.000','AR261009'],['Parsol 340 (Octocrylene)','200.000','AR261119'],['Eusolex 9020','60.000','AR261006'],['Parsol EHT','20.000','AR261020'],['Montanov 202','60.000','AR261011'],['Arlacel 165 FL TH','20.000','AR261013']].map((m,k)=>L(m[0],m[1],'R0100001'+(70+k),m[2]))}];
let BATCH='B260491';
const SAVED={B260491:{s:0,v:'mat',p:2,i:3},B260492:{s:0,v:'task',p:0,i:0}};
function resume(x){if(x.v==='how'||x.v==='cam'||x.v==='conf')return{...x,v:'mat'};if(x.v==='added')return x.i<STEP[x.s].mats.length-1?{...x,v:'mat',i:x.i+1}:{...x,v:'note'};return{...x}}
function prepFlow(scr){const w=el('div','pf',scr),hist=[];let st=resume(SAVED[BATCH]);
 const go=n=>{hist.push(st);st={s:st.s,...n};draw()};const back=()=>{if(hist.length){st=hist.pop();draw()}else goBack()};
 const steps=n=>`<div class="sp">${[0,1,2].map(k=>`<i class="${k<n?'d':k===n?'c':''}"></i>`).join('')}</div>`;
 const bar=h=>`<div class="act">${h}</div>`;
 const cell=(a,b)=>`<div><small>${a}</small>${b}</div>`;
 function draw(){clearTimeout(timer);SAVED[BATCH]=st;const{v,p,i}=st,S1=STEP[st.s],MATS=S1.mats,N=MATS.length,T=S1.tasks,m=MATS[i];let body='',foot='';
  if(v==='task'){body=steps(0)+`<p class="lb">Step ${S1.no} · ${S1.name}</p><h2>${st.s?'Step '+S1.no+': '+S1.name:'Do this first'}</h2><p class="mu">${T[p][2]}</p>
   <div class="card g">${cell('Equipment',S1.eq)}${cell('Planned time',S1.plan)}${cell('Materials',N)}${cell('Next step',S1.next)}</div>
   <div class="warn"><b>Caution</b>Wear mask and gloves at all times.<br>Check identity and weight before use.<br>Mix until clear before the next ingredient.</div><h4>Instructions</h4>`+
   T.map((t,k)=>`<div class="task ${k<p?'d':k===p?'c':''}"><i>${k<p?'✓':k+1}</i><div><strong>${t[0]}</strong><small>${k<p?'Done':t[1]}</small></div></div>`).join('');
   foot=`<button class="pri" data-n>${T[p][3]}</button>`}
  else if(v==='note'){body=steps(2)+`<p class="lb">Step ${S1.no} · ${S1.name}</p><h2>Add a comment (optional)</h2><p class="mu">All ${N} materials are added.</p><textarea aria-label="Comment" placeholder="Type a comment"></textarea>`;foot=`<button class="pri" data-n>${st.s<STEP.length-1?'Finish step · Open step '+STEP[st.s+1].no:'Finish step'}</button>`}
  else if(v==='mat'){body=steps(1)+`<p class="lb">Step ${S1.no} · ${S1.name} · ${S1.eq}</p><h2>Add ${m[0]}</h2><p class="mu">Material ${i+1} of ${N} in step ${S1.no}. Scan its small bag.</p>
   <div class="card take">${bagArt(m[2])}<div><small>Take this bag</small><strong>${m[2]}</strong><small>Check the number on its label</small></div></div>`+
   MATS.map((x,k)=>`<div class="row ${k<i?'d':k===i?'c':''}"><i>${k<i?'✓':k+1}</i><span>${x[0]}</span><em>${x[1]} kg</em></div>`).join('');
   foot=`<button class="pri" data-n>Scan small bag</button>`}
  else if(v==='how'){body=`<img class="howimg" src="screens/PN-05b.jpg" alt="Worker scanning a bag with the phone"><div class="over"><small>Scan this bag</small><strong>${m[0]} · ${m[1]} kg</strong><small>${m[2]} · Lot ${m[3]}</small></div>
   <div class="how" style="left:0;top:0;width:390px;height:844px"><div class="ring" style="left:147px;top:322px;width:96px;height:50px"></div><div class="line" style="left:150px;top:316px;width:90px"></div><div class="ok">✓ Scanned</div></div>`;
   foot=`<button class="pri" data-n>Open camera</button>`}
  else if(v==='cam'){body=`<div class="card"><small>Scan this bag</small><strong>${m[0]} · ${m[1]} kg</strong><small>${m[2]} · Lot ${m[3]}</small></div>
   <div class="view"><div class="lab"><svg width="230" height="72" aria-label="Barcode">${barcode(0,0,230,72,m[2])}</svg><b>${m[2]}</b></div><div class="line" style="left:16px;top:70px;width:318px;--t:120px"></div></div>
   <p class="ctr">Hold the label inside the frame</p><p class="ctr mu">Confirm opens by itself</p><button class="type" data-n>Or type the barcode number<span>OK</span></button>`}
  else{const done=v==='added';body=`<h4 class="big">${done?'Added':'Confirm added'}</h4><div class="card ver"><small>${m[2]} <em>● ${done?'Added':'Verified'}</em></small><strong>${m[0]}${done?' added':''}</strong>
   <div class="g">${cell('Weight',m[1]+' kg')}${cell('Lot',m[3])}${cell('Batch code',BATCH)}${cell('Vessel',S1.eq)}</div></div>`;
   foot=done?`<button class="pri" data-n>${i<N-1?'Next: material '+(i+2)+' of '+N:'All '+N+' added · Next'}</button>`:`<button data-b>Cancel</button><button class="pri" data-n>Confirm added</button>`}
  w.innerHTML=`<button class="bk" aria-label="Back">←</button><div class="tt">Batch Preparation</div><div class="bd v-${v}">${body}</div>${foot?bar(foot):''}`;
  const next=()=>{if(v==='task')go(p<T.length-1?{v:'task',p:p+1,i:0}:{v:'mat',p,i:0});else if(v==='note'){if(st.s<STEP.length-1)go({s:st.s+1,v:'task',p:0,i:0});else{SAVED[BATCH]={s:0,v:'task',p:0,i:0};show('PN-09','in',true)}}else if(v==='mat')go({v:'how',p,i});else if(v==='how')go({v:'cam',p,i});else if(v==='cam')go({v:'conf',p,i});else if(v==='conf')go({v:'added',p,i});else if(i<N-1)go({v:'mat',p,i:i+1});else go({v:'note',p,i})};
  w.querySelector('.bk').onclick=back;const n=w.querySelector('[data-n]');if(n)n.onclick=next;const b=w.querySelector('[data-b]');if(b)b.onclick=back;
  if(v==='cam')timer=setTimeout(next,3200)}
 draw()}
/*ENDPREPFLOW*/
