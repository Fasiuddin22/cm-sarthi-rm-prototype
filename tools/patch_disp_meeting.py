import json,re
p='index.html';h=open(p,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a))
    h=h.replace(a,b)
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
# skip the confirm-bag screens
swap={'DN-10':'DN-10b','DB-03':'DB-04a'}
for v in S.values():
    for x in v.get('hs',[]):
        x[4]=swap.get(x[4],x[4])
    if v.get('auto'):v['auto'][0]=swap.get(v['auto'][0],v['auto'][0])
S['DN-08']['hs']=[[24,323,342,110,'~DB-01'],[24,442,342,66,'~DB-01'],[20,771,350,48,'DN-10b']]
S['DB-01']['hs']=[[24,422,342,66,'~DB-02']]
S['DB-02']['hs']=[[24,442,342,111,'~DB-01'],[20,771,350,48,'DB-04a']]
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\/')+h[i+n:]
# skip the small-bag record screen: go back to the list with a toast
rep("code=ERR[code][0]}const s=S[code];","code=ERR[code][0]}let saved=false;if(['DN-13','DN-13n','DB-06'].includes(code)){code='DN-01';saved=true;stack.length=0;push=false;setTimeout(()=>toast('Small bag recorded'),60)}const s=S[code];")
# Done on the paste screen
rep('${title===\'RM Inward\'?\'Done\':"I\'ve pasted it"}','Done')
# Dispensing filter order: material number, material name, batch code, status
rep("const p=el('div','flt',page);p.hidden=true;","const p=el('div','flt',page);p.hidden=true;setTimeout(()=>{if(s.role!=='RM Dispensing')return;const box=p.lastElementChild,[nm,code]=box.children;const num=code.cloneNode(true);num.firstChild.textContent='Material number';num.querySelector('input').placeholder='Type number';nm.firstChild.textContent='Material name';nm.querySelector('select').innerHTML=['All','Natrlquest E30','Allantoin','Sepinov EMT-10','Eusolex 9020'].map(x=>`<option>${x}</option>`).join('');box.insertBefore(num,nm)});")
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
