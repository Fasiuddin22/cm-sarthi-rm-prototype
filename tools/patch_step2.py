import re
def sub(s,a,b):
    assert a in s,a
    return s.replace(a,b,1)
j=open('tools/prep.js',encoding='utf-8').read()
a=j.index('const MATS='); b=j.index('function prepFlow')
data='''const L=(n,q,bag,lot)=>[n,q,bag,lot];
const STEP=[
{no:1,name:'Aqueous phase',eq:'MV-01 Mfg vessel',plan:'30 min',next:'2 · Oil phase',
 tasks:[['Charge DM water','1196.36 kg · metered','Tap when the water is ready.','Water is ready · Next'],['Heat to 85 °C','Wait until it is reached','Tap when 85 °C is reached.','85 °C reached · Next'],['Add 5 materials','One by one, in order','Now add the materials one by one.','Start with material 1']],
 mats:[L('Natrlquest E30','2.000','R010000160','AR261012'),L('Allantoin','2.000','R010000161','AR261001'),L('Sepinov EMT-10','1.000','R010000162','AR261014'),L('Solagum AX','4.960','R010000163','AR261116'),L('Hybloom Sodium Hyaluronate','0.040','R010000164','AR261015')]},
{no:2,name:'Oil phase',eq:'WV-01 Wax vessel',plan:'60 min',next:'4 · Addition to mfg vessel',
 tasks:[['Add 9 materials','One by one, in order','Add the materials one by one.','Start with material 1']],
 mats:[['Dub Helioptima','100.000','AR261005'],['Vitamin F Forte','0.400','AR261018'],['D-Panthenol Care','0.040','AR261004'],['Finester CC 8010','40.000','AR261009'],['Parsol 340 (Octocrylene)','200.000','AR261119'],['Eusolex 9020','60.000','AR261006'],['Parsol EHT','20.000','AR261020'],['Montanov 202','60.000','AR261011'],['Arlacel 165 FL TH','20.000','AR261013']].map((m,k)=>L(m[0],m[1],'R0100001'+(70+k),m[2]))}];
'''
j=j[:a]+data+j[b:]
j=sub(j,"let st={v:'task',p:0,i:0}","let st={s:0,v:'task',p:0,i:0}")
j=sub(j,"const go=n=>{hist.push(st);st=n;draw()};","const go=n=>{hist.push(st);st={s:st.s,...n};draw()};")
j=sub(j,"const{v,p,i}=st,m=MATS[i];","const{v,p,i}=st,S1=STEP[st.s],MATS=S1.mats,N=MATS.length,T=S1.tasks,m=MATS[i];")
j=re.sub(r"const T=\[\['Charge DM water'.*?\]\];\n\s*","",j,count=1,flags=re.S)
j=sub(j,"<p class=\"lb\">Step 1 · Aqueous phase</p>","<p class=\"lb\">Step ${S1.no} · ${S1.name}</p>")
j=sub(j,"<h2>Do this first</h2>","<h2>${st.s?'Step '+S1.no+': '+S1.name:'Do this first'}</h2>")
j=sub(j,"cell('Equipment','MV-01 Mfg vessel')}${cell('Planned time','30 min')}${cell('Materials','5')}${cell('Next step','2 · Oil phase')","cell('Equipment',S1.eq)}${cell('Planned time',S1.plan)}${cell('Materials',N)}${cell('Next step',S1.next)")
j=sub(j,"foot=`<button class=\"pri\" data-n>${T[p][3]}</button>`}","foot=`<button class=\"pri\" data-n>${T[p][3]}</button>`}\n  else if(v==='note'){body=steps(2)+`<p class=\"lb\">Step ${S1.no} · ${S1.name}</p><h2>Add a comment (optional)</h2><p class=\"mu\">All ${N} materials are added.</p><textarea aria-label=\"Comment\" placeholder=\"Type a comment\"></textarea>`;foot=`<button class=\"pri\" data-n>${st.s<STEP.length-1?'Finish step · Open step '+STEP[st.s+1].no:'Finish step'}</button>`}")
j=sub(j,"<p class=\"lb\">Step 1 · Aqueous phase · MV-01 Mfg vessel</p>","<p class=\"lb\">Step ${S1.no} · ${S1.name} · ${S1.eq}</p>")
j=sub(j,"Material ${i+1} of 5 in step 1.","Material ${i+1} of ${N} in step ${S1.no}.")
j=sub(j,"cell('Vessel','MV-01 Mfg vessel')","cell('Vessel',S1.eq)")
j=sub(j,"${i<4?'Next: material '+(i+2)+' of 5':'All 5 added · Next'}","${i<N-1?'Next: material '+(i+2)+' of '+N:'All '+N+' added · Next'}")
j=sub(j,"if(v==='task')go(p<2?{v:'task',p:p+1,i:0}:{v:'mat',p:2,i:0});","if(v==='task')go(p<T.length-1?{v:'task',p:p+1,i:0}:{v:'mat',p,i:0});else if(v==='note'){if(st.s<STEP.length-1)go({s:st.s+1,v:'task',p:0,i:0});else show('PN-09','in',true)}")
j=sub(j,"else if(i<4)go({v:'mat',p,i:i+1});else show('PN-04b','in',true)};","else if(i<N-1)go({v:'mat',p,i:i+1});else go({v:'note',p,i})};")
open('tools/prep.js','w',encoding='utf-8').write(j)
for p in ['index.html','tools/tpl.html']:
    s=open(p,encoding='utf-8').read()
    x=s.index('/*PREPFLOW*/');y=s.index('/*ENDPREPFLOW*/')+len('/*ENDPREPFLOW*/')
    s=s[:x]+j.strip()+s[y:]
    s=s.replace('#toast{','.pf textarea{width:100%;height:140px;border:1px solid #262A38;border-radius:12px;background:#1D202C;color:#F1F3F9;padding:14px;font:14px Inter,system-ui,sans-serif;resize:none}\n#toast{',1)
    open(p,'w',encoding='utf-8').write(s)
