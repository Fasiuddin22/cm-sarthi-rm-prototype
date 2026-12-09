p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
# count visits; an error appears only on the 2nd pass (first demo run is clean)
sub("seen=new Set();","runs={},second=k=>(runs[k]=(runs[k]||0)+1)===2;let over2=false;")
sub("if(anim==='in'&&ERR[code]&&!seen.has(code)){seen.add(code);","if(anim==='in'&&ERR[code]&&second(code)){")
sub("function home(){seen.clear();","function home(){")
sub(" if(s.weigh)weigh(page,s);"," if(s.weigh){over2=anim==='in'&&s.weigh[2]>40&&second('scale'+s.weigh[2]);weigh(page,s)}")
sub(" if(s.auto)timer=setTimeout(()=>show(s.auto[0],'in',false),s.auto[1]);"," if(s.auto)timer=setTimeout(()=>show(s.auto[0],'in',false),over2&&s.weigh?8200:s.weigh?5200:s.auto[1]);")
sub(" const over=target>40?+(target>55?60.35:50.42):0,"," const over=over2?(target>55?60.35:50.42):0,")
sub("if(v==='cam'&&m[0]==='Solagum AX'&&!seen.has('pn')){seen.add('pn');","if(v==='cam'&&second('prep')){")
sub("w.querySelector('button').onclick=draw;return}","w.insertAdjacentHTML('beforeend',`<div style=\"position:absolute;left:34px;top:360px;width:300px;height:20px;background:#451b1f;color:#F1F3F9;font:500 14px/20px Inter,system-ui,sans-serif\">${m[0]}</div>`);w.querySelector('button').onclick=draw;return}")
open(p,'w',encoding='utf-8').write(s)
