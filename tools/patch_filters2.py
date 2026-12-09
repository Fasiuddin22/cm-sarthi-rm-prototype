p='index.html';s=open(p,encoding='utf-8').read()
a=s.index("function filters(page,s){");b=s.index("function weigh(page,s){")
chev='<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 8l5 5 5-5" fill="none" stroke="#8C91A1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
icon='<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 5h14M6 10h8M8.5 15h3" stroke="#F1F3F9" stroke-width="2" stroke-linecap="round"/></svg>'
s=s[:a]+"""function filters(page,s){const inw=s.role==='RM Inward',names=inw?['Eusolex T AVO','Parsol 340 (Octocrylene)','Eusolex 9020','Parsol EHT']:['Minimalist SPF 50 Sunscreen','Minimalist Vitamin B5 10% Moisturizer','Nexxus Moisture Collagenizing Shampoo'];
 const CUT=184,EX=93,img=page.querySelector('img');
 const open=el('button','fopen',page);open.setAttribute('aria-label','Open filters');
 const p=el('div','flt',page);p.hidden=true;p.innerHTML=`<button class="fh">"""+icon+"""<b>Filters</b>"""+chev+"""</button><div><label>${inw?'Material name':'Product name'}<span><select><option>All</option>${names.map(x=>`<option>${x}</option>`).join('')}</select>"""+chev+"""</span></label><label>${inw?'Bag number':'Batch code'}<input placeholder="${inw?'Type number':'Type code'}"></label></div>`;
 let low=null,fab=null,moved=[];
 open.onclick=()=>{p.hidden=false;img.style.clipPath=`inset(0 0 ${s.h-CUT}px 0)`;
  low=el('img','flow-low');low.src=img.src;low.alt='';low.style.cssText=`position:absolute;left:0;top:${EX}px;width:390px;height:${s.h}px;clip-path:inset(${CUT}px 0 0 0)`;img.after(low);
  page.style.height=s.h+'px';page.style.overflow='hidden';
  moved=[...page.children].filter(n=>n!==open&&n!==p&&n!==img&&n!==low&&parseFloat(n.style.top)>=CUT);
  const plus=moved.find(n=>parseFloat(n.style.left)===314&&parseFloat(n.style.top)===768);
  moved.forEach(n=>n.style.top=parseFloat(n.style.top)+EX+'px');
  if(plus){fab=el('button','fab',page);fab.textContent='+';fab.setAttribute('aria-label','Add');fab.onclick=()=>plus.click()}};
 p.querySelector('.fh').onclick=()=>{p.hidden=true;img.style.clipPath='';low.remove();if(fab){fab.remove();fab=null}page.style.height='';page.style.overflow='';moved.forEach(n=>n.style.top=parseFloat(n.style.top)-EX+'px')}}
"""+s[b:]
a=s.index(".flt{position:absolute");b=s.index("</style>",s.index(".flt select,.flt input{"))
c=s.index("\n",s.index(".flt select,.flt input{"))+1
s=s[:a]+""".flt{position:absolute;left:20px;top:130px;width:350px;height:146px;box-sizing:border-box;padding:0 16px;border-radius:12px;background:#141721;color:#F1F3F9;z-index:5;font:14px Inter,system-ui,sans-serif}
.flt[hidden]{display:none}.flt .fh{display:flex;gap:12px;width:100%;height:53px;padding:0;align-items:center;background:none;border:0;color:#F1F3F9;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}.flt .fh b{flex:1;text-align:left;font-weight:600}.flt .fh svg:last-child{transform:rotate(180deg)}
.flt>div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}.flt label{display:flex;flex-direction:column;gap:7px;font-size:12px;color:#8C91A1;min-width:0}
.flt select,.flt input{width:100%;box-sizing:border-box;height:48px;border:1px solid #262A38;border-radius:10px;background:#1D202C;color:#F1F3F9;padding:0 12px;font:14px Inter,system-ui,sans-serif}
.flt label span{position:relative;display:block}.flt select{appearance:none;padding-right:34px;text-overflow:ellipsis}.flt label span svg{position:absolute;right:10px;top:14px;pointer-events:none}
.fab{position:absolute;left:314px;top:768px;width:56px;height:56px;border:0;border-radius:50%;background:#005EFF;color:#fff;font-size:28px;z-index:6;cursor:pointer}
"""+s[c:]
open(p,'w',encoding='utf-8').write(s)
