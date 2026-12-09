import re
p='index.html';h=open(p,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a[:60],h.count(a))
    h=h.replace(a,b)
# bag screen: Type barcode + Scan, straight to the camera
rep('foot=`<button class="pri" data-n>Scan small bag</button>`}','foot=`<button data-t>Type barcode</button><button class="pri" data-n>Scan</button>`}')
rep("else if(v==='mat')go({v:'how',p,i});","else if(v==='mat')go({v:'cam',p,i});")
# full-page camera
a=h.index("else if(v==='cam'){body=`<div class=\"card\">");b=h.index("else{const done=v==='added'",a)
h=h[:a]+"""else if(v==='cam'){body=`<div class="full"><div class="lab"><svg width="260" height="96" aria-label="Barcode">${barcode(0,0,260,96,m[2])}</svg><b>${m[2]}</b></div><div class="line" style="left:24px;top:260px;width:342px;--t:200px"></div><p>Hold the label inside the frame</p><small>Confirm opens by itself</small></div>`}
  """+h[b:]
# popup for typing the barcode
rep("const n=w.querySelector('[data-n]');if(n)n.onclick=next;","""const n=w.querySelector('[data-n]');if(n)n.onclick=next;const t=w.querySelector('[data-t]');if(t)t.onclick=()=>{const d=el('div','pop',w);d.innerHTML=`<div role="dialog" aria-label="Type barcode"><h3>Type barcode</h3><p>Use this if the barcode will not scan.</p><label>Barcode number<input value="${m[2]}"></label><div><button>Cancel</button><button class="pri">OK</button></div></div>`;const[c,ok]=d.querySelectorAll('button');c.onclick=()=>d.remove();ok.onclick=()=>go({v:'conf',p,i})};""")
css=(".pf .full{position:absolute;left:0;right:0;top:0;bottom:0;background:radial-gradient(circle at 50% 35%,#2A2F3A,#05060A);display:flex;flex-direction:column;align-items:center;padding-top:220px}"
".pf .full p{margin:140px 0 6px;font-size:16px}.pf .full small{color:#8C91A1}"
".pf .pop{position:absolute;inset:0;background:rgba(5,6,9,.35);backdrop-filter:blur(8px);display:flex;align-items:center;justify-content:center;z-index:9}"
".pf .pop>div{width:350px;box-sizing:border-box;padding:24px;border-radius:16px;background:#141721}.pf .pop h3{margin:0 0 16px;font-size:20px}.pf .pop p{margin:0 0 20px;color:#8C91A1;font-size:14px}.pf .pop label{display:block;font-size:14px;margin-bottom:20px}"
".pf .pop input{display:block;width:100%;box-sizing:border-box;height:48px;margin-top:6px;border:0;border-radius:12px;padding:0 16px;background:#1D202C;color:#F1F3F9;font:14px Inter,system-ui,sans-serif}"
".pf .pop>div>div{display:flex;gap:12px}.pf .pop button{flex:1;height:44px;border:0;border-radius:10px;background:#1D202C;color:#F1F3F9;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}.pf .pop button.pri{background:#005EFF}"
".pf .act [data-t]+.pri{flex:1}")
h=h.replace('</style>',css+'</style>',1)
rep("function resume(x){if(x.v==='how'||","function resume(x){if(x.v==='how'||")
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
