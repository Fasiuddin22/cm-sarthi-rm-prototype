p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub("const{v,p,i}=st,","const{v,p,i,one}=st,")
# overview first, then one instruction per screen in the add-material layout
sub("if(v==='task'){body=steps(0)","""if(v==='task'&&one){const[l1,big,l3,art]=ART[T[p][0]]||['You will add',N+' materials','In BMR order, shown next',ART.bags];
   body=steps(0)+`<div class="one"><p class="lb">Step ${S1.no} · ${S1.name} · ${S1.eq}</p><h2>${T[p][0]}</h2><p class="mu">Instruction ${p+1} of ${T.length}.</p><div class="card take"><svg width="82" height="102" viewBox="0 0 96 116" aria-hidden="true">${art}</svg><div><small>${l1}</small><strong>${big}</strong><small>${l3}</small></div></div></div>`;
   foot=`<button class="pri" data-n>${T[p][3]}</button>`}
  else if(v==='task'){body=steps(0)""")
sub("""foot=`<button class="pri" data-n>${T[p][3]}</button>`}
  else if(v==='note'){""","""foot=`<button class="pri" data-n>Start</button>`}
  else if(v==='note'){""")
sub("const next=()=>{","const next=()=>{if(v==='task'&&!one)return go({v:'task',p,i:0,one:true});")
sub("go(p<T.length-1?{v:'task',p:p+1,i:0}:","go(p<T.length-1?{v:'task',p:p+1,i:0,one:true}:")
sub("function prepFlow(scr){","""const ART={bags:'<path d="M29 20h38l6 14c4 18 5 36 3 54q-1 8-9 8H29q-8 0-9-8c-2-18-1-36 3-54Z" fill="#DDE1EA"/><rect x="30" y="52" width="36" height="24" rx="4" fill="#fff"/><rect x="37" y="60" width="22" height="4" rx="2" fill="#262A38"/>'};
ART['Charge DM water']=['Charge','1196.36 kg','DM water · metered','<path d="M48 8C62 32 82 52 82 74a34 34 0 0 1-68 0C14 52 34 32 48 8Z" fill="#5C9AFF"/><path d="M30 74a18 18 0 0 0 18 18" stroke="#DDE1EA" stroke-width="6" fill="none" stroke-linecap="round"/>'];
ART['Heat to 85 °C']=['Heat until','85 °C','Run the stirrer at 30 RPM','<path d="M36 18a12 12 0 0 1 24 0v52a24 24 0 1 1-24 0Z" fill="#DDE1EA"/><circle cx="48" cy="90" r="15" fill="#FF483B"/><rect x="43" y="34" width="10" height="52" rx="5" fill="#FF483B"/>'];
function prepFlow(scr){""")
# home icon, as in Figma
sub('<button class="bk" aria-label="Back">←</button><div class="tt">Batch Preparation</div>','<button class="bk" aria-label="Back">←</button><div class="tt">Batch Preparation</div><button class="hm" aria-label="Home"><svg width="24" height="24" viewBox="0 0 24 24" fill="none"><path d="M3 11l9-7 9 7M5 10v10h5v-6h4v6h5V10" stroke="#F1F3F9" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>')
sub("w.querySelector('.bk').onclick=back;","w.querySelector('.bk').onclick=back;w.querySelector('.hm').onclick=home;")
sub(".pf .v-mat{display:flex;flex-direction:column}.pf .v-mat .sp{margin-bottom:0}",".pf .v-mat,.pf .v-task:has(.one){display:flex;flex-direction:column}.pf .v-mat .sp,.pf .v-task:has(.one) .sp{margin-bottom:0}.pf .hm{position:absolute;right:12px;top:6px;width:44px;height:44px;background:none;border:0;z-index:3;cursor:pointer}")
open(p,'w',encoding='utf-8').write(s)
