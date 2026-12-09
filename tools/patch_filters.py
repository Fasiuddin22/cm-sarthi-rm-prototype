import json
p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
i=s.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(s[i:])
for c in ['N-01','N-04','DN-01','DN-02','PN-01','PN-02','RP-01']:
    S[c]['hs']=[h for h in S[c]['hs'] if not (h[1]<183 and h[1]+h[3]>140 and h[2]>300)]
    S[c]['filter']=1
s=s[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+s[i+n:]
sub(" if(s.weigh)weigh(page,s);"," if(s.filter)filters(page,s);\n if(s.weigh)weigh(page,s);")
sub("function weigh(page,s){","""function filters(page,s){const inw=s.role==='RM Inward',names=inw?['Eusolex T AVO','Parsol 340 (Octocrylene)','Eusolex 9020','Parsol EHT']:['Minimalist SPF 50 Sunscreen','Minimalist Vitamin B5 10% Moisturizer','Nexxus Moisture Collagenizing Shampoo'];
 const open=el('button','fopen',page);open.setAttribute('aria-label','Open filters');
 const p=el('div','flt',page);p.hidden=true;p.innerHTML=`<button class="fh">☰ &nbsp;Filters<span>⌃</span></button><div><label>${inw?'Material name':'Product name'}<select><option>All</option>${names.map(x=>`<option>${x}</option>`).join('')}</select></label><label>${inw?'Bag number':'Batch code'}<input placeholder="${inw?'Type number':'Type code'}"></label></div>`;
 open.onclick=()=>{p.hidden=false};p.querySelector('.fh').onclick=()=>{p.hidden=true}}
function weigh(page,s){""")
sub("</style>",""".fopen{position:absolute;left:20px;top:130px;width:350px;height:53px;background:transparent;border:0;cursor:pointer;z-index:4}
.flt{position:absolute;left:20px;top:130px;width:350px;box-sizing:border-box;padding:0 16px 16px;border-radius:12px;background:#141721;box-shadow:0 12px 28px #000a;color:#F1F3F9;z-index:5;font:14px Inter,system-ui,sans-serif}
.flt[hidden]{display:none}.flt .fh{display:flex;justify-content:space-between;width:100%;height:53px;padding:0;align-items:center;background:none;border:0;color:#F1F3F9;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}
.flt>div{display:grid;grid-template-columns:1fr 1fr;gap:10px}.flt label{display:flex;flex-direction:column;gap:6px;font-size:12px;color:#8C91A1;min-width:0}
.flt select,.flt input{width:100%;box-sizing:border-box;height:44px;border:0;border-radius:10px;background:#1D202C;color:#F1F3F9;padding:0 10px;font:14px Inter,system-ui,sans-serif}
</style>""")
open(p,'w',encoding='utf-8').write(s)
