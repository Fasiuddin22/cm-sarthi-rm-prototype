import json,re
p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# remove the Home tile and list page
sub("const t=el('button','sttile',h);t.innerHTML='<b>!</b>Error states';t.onclick=()=>{statesTop=0;show('STATES','in',true)};","")
a=s.index("const STATES=[");b=s.index("function goBack(){",a);s=s[:a]+s[b:]
sub("if(stack[stack.length-1]==='STATES')return show(stack.pop(),'back',false);","")
sub(" if(code==='STATES'){sc.remove();statesPage(scr);history.replaceState(null,'','#STATES');mark();return}\n","")
a=s.index(".sttile{");b=s.index("</style>",a);s=s[:a]+s[b:]
i=s.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(s[i:])
del S['STATES']
for c in ['N-08','N-11','DN-11']: S[c]['auto'][1]=8200
s=s[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+s[i+n:]
# errors that happen once inside the demo flow
sub("function show(code,anim,push){","""const ERR={'PRINT-IN':['X-13','PRINT-IN'],'DN-13':['XD-16','DN-12'],'RP-08':['RP-07']},seen=new Set();
function show(code,anim,push){let retry=null;if(anim==='in'&&ERR[code]&&!seen.has(code)){seen.add(code);retry=ERR[code][1];code=ERR[code][0]}""")
sub(" if(s.filter)filters(page,s);"," if(retry){const go=retry;page.querySelectorAll('.hs').forEach(b=>{if(parseFloat(b.style.top)>700)b.onclick=()=>show(go,'in',false)})}\n if(s.filter)filters(page,s);")
sub("function home(){","function home(){seen.clear();")
# scale: low, then too high, then OK
a=s.index(" const n=w.querySelector('strong'),st=w.querySelector('.st span')");b=s.index("/*PREPFLOW*/")
s=s[:a]+""" const n=w.querySelector('strong'),st=w.querySelector('.st span'),nt=w.querySelector('.nt'),t0=performance.now();
 const over=target>40?+(target>55?60.35:50.42):0,note=nt.textContent;
 const set=(v,c,msg,help)=>{n.textContent=v.toFixed(3);w.className='wg '+c;st.textContent=msg;nt.textContent=help||note};
 const tick=setInterval(()=>{if(!w.isConnected)return clearInterval(tick);const t=performance.now()-t0-1000;if(t<0)return;const peak=over||target;
  if(t<2400){const v=peak*(1-Math.pow(1-t/2400,3));return v<target*.998?set(v,'low','● LOW · keep adding'):set(v,'','● Settling…')}
  if(over){if(t<4600)return set(over,'high','● HIGH · remove '+(over-(target>55?60:50)).toFixed(3)+' kg','Too much. It will not save or print.');
   if(t<5800)return set(over-(over-target)*((t-4600)/1200),'high','● HIGH · keep removing','Too much. It will not save or print.')}
  clearInterval(tick);set(target,'ok','● OK · '+tol,'Stable. The label is printing.')},60)}
"""+s[b:]
sub("<span>HIGH</span>",'<span class="h">HIGH</span>')
sub(".wg.ok .num strong{",".wg.high .num strong{color:#FF483B}.wg.high .chips .h{background:#FF483B;color:#0A0C11}.wg.high .st span{background:#ff483b26;color:#FF483B}\n.wg.ok .num strong{")
# Batch Prep: first Solagum scan reads the wrong bag
sub("const next=()=>{if(v==='task')","const next=()=>{if(v==='cam'&&m[0]==='Solagum AX'&&!seen.has('pn')){seen.add('pn');clearTimeout(timer);w.innerHTML='<img src=\"screens/PN-10.jpg\" alt=\"Wrong material, blocked\" style=\"display:block;width:390px;height:844px\"><button aria-label=\"Scan again\" style=\"position:absolute;left:20px;top:771px;width:350px;height:48px;background:transparent;border:0;cursor:pointer\"></button>';w.querySelector('button').onclick=draw;return}if(v==='task')")
open(p,'w',encoding='utf-8').write(s)
