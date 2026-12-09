import re,json
css='''.wg{position:absolute;left:20px;width:350px;background:#141721;border-radius:16px;overflow:hidden;pointer-events:none;text-align:center}
.wg>*{position:absolute}.wg .t{top:20px;width:100%;font-size:12px;font-weight:600;letter-spacing:.04em;color:#8C91A1}
.wg .bg{left:125px;top:64px;animation:drop .9s cubic-bezier(.5,0,.3,1.35) .3s both}@keyframes drop{from{transform:translateY(-70px);opacity:0}30%{opacity:1}}
.wg .pan{left:75px;top:187px;width:200px;height:38px;animation:dip .45s ease 1s}@keyframes dip{40%{transform:translateY(6px)}}
.wg .pan i{position:absolute;left:0;top:12px;width:200px;height:12px;border-radius:6px;background:#7C879C}.wg .pan b{position:absolute;left:82px;top:24px;width:36px;height:14px;background:#4A5166}
.wg .lcd{left:50px;top:222px;width:250px;height:130px;border-radius:14px;background:#1D202C;text-align:left;padding:8px 12px}
.wg .lcd small{display:block;font-size:10px;color:#8C91A1}.wg .num{margin-top:7px;height:54px;border-radius:8px;background:#0A0C11;display:flex;align-items:center;justify-content:space-between;padding:0 14px;color:#8C91A1}
.wg .num strong{font-size:38px;color:#5C9AFF;font-variant-numeric:tabular-nums}
.wg .chips{display:flex;gap:8px;margin-top:10px}.wg .chips span{flex:1;height:28px;border-radius:6px;background:#262A38;color:#8C91A1;font-size:12px;font-weight:600;display:flex;align-items:center;justify-content:center}
.wg .st{top:362px;left:0;right:0}.wg .st span{padding:4px 10px;border-radius:12px;font-size:12px;background:#005eff33;color:#5C9AFF}
.wg .nt{top:390px;left:20px;right:20px;font-size:12px;color:#8C91A1}
.wg.low .num strong{color:#FFC043}.wg.low .chips .l{background:#FFC043;color:#0A0C11}.wg.low .st span{background:#ffc04326;color:#FFC043}
.wg.ok .num strong{color:#32D583}.wg.ok .chips .o{background:#32D583;color:#04140B}.wg.ok .st span{background:#32d58326;color:#32D583}
'''
js='''function weigh(page,s){const[top,h,target,title,tol]=s.weigh,w=el('div','wg',page);w.style.top=top+'px';w.style.height=h+'px';
 w.innerHTML=`<div class="t">${title}</div><svg class="bg" width="100" height="123" viewBox="0 0 100 123" aria-hidden="true"><path d="M14 4Q50-3 86 4L92 18C99 50 101 85 98 112Q96 122 85 122H15Q4 122 2 112C-1 85 1 50 8 18Z" fill="#DDE1EA"/><path d="M14 4Q50-3 86 4L92 18Q50 11 8 18Z" fill="#C3C9D8"/><rect x="16" y="48" width="68" height="43" rx="4" fill="#fff"/><rect x="27" y="61" width="46" height="6" rx="3" fill="#C3C9D8"/><rect x="33" y="72" width="34" height="4" rx="2" fill="#DDE1EA"/></svg>
 <div class="pan"><i></i><b></b></div><div class="lcd"><small>SW40 · RAW MATERIAL</small><div class="num"><strong>0.000</strong>kg</div><div class="chips"><span class="l">LOW</span><span class="o">OK</span><span>HIGH</span></div></div>
 <div class="st" role="status"><span>● Waiting for the scale…</span></div><div class="nt">The label prints by itself when the weight is stable.</div>`;
 const n=w.querySelector('strong'),st=w.querySelector('.st span'),nt=w.querySelector('.nt'),t0=performance.now();
 const tick=setInterval(()=>{if(!w.isConnected)return clearInterval(tick);const p=Math.min(1,Math.max(0,(performance.now()-t0-1000)/2400)),v=target*(1-Math.pow(1-p,3));n.textContent=v.toFixed(3);
  if(p>0&&p<1){const low=v<target*.998;w.className='wg '+(low?'low':'');st.textContent=low?'● LOW · keep adding':'● Settling…'}
  if(p===1){clearInterval(tick);n.textContent=target.toFixed(3);w.className='wg ok';st.textContent='● OK · '+tol;nt.textContent='Stable. The label is printing.'}},60)}
function mark()'''
t=open('tools/tpl.html',encoding='utf-8').read()
i=open('index.html',encoding='utf-8').read()
def patch(s):
    s=s.replace('#toast{',css+'#toast{',1).replace('function mark()',js,1)
    return s.replace(' if(s.auto)timer=',' if(s.weigh)weigh(page,s);\n if(s.auto)timer=',1)
open('tools/tpl.html','w',encoding='utf-8').write(patch(t))
i=patch(i)
W={'N-08':([219,457,50.012,'SW40-01 · PLACE THE BAG','within ± 100 g'],'PRINT-IN'),
   'N-11':([219,457,50.012,'SW40-01 · PLACE THE BAG','within ± 100 g'],'PRINT-IN'),
   'DN-11':([73,422,60.040,'SW40-01 · TARGET 60.000 KG','within ± 120 g'],'PRINT-DN'),
   'DB-05':([73,422,2.002,'SW40-01 · TARGET 2.000 KG','within ± 4 g'],'PRINT-DB')}
m=re.search(r'const S=(\{.*\});\n',i)
S=json.loads(m.group(1))
for k,(w,n) in W.items(): S[k]['weigh']=w;S[k]['auto']=[n,5200]
i=i[:m.start(1)]+json.dumps(S,separators=(',',':'))+i[m.end(1):]
open('index.html','w',encoding='utf-8').write(i)
b=open('tools/build.py',encoding='utf-8').read()
add="for k,(w,n) in "+repr(W)+".items(): S[k]['weigh']=w; S[k]['auto']=[n,5200]\n\ndata = json.dumps"
open('tools/build.py','w',encoding='utf-8').write(b.replace('data = json.dumps',add,1))
