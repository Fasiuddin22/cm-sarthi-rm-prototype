import json
p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
def L(x): return [i.split('=',1) for i in x.split('|')]
G=[
 ['RM Inward',L("X-01=Material not found|X-02=New lot: pack size and expiry|X-03=Lot not allowed|X-04=No bag on scale|X-05=Weight too low|X-06=Weight too high|X-07=Weight OK, prints by itself|X-08=Weight not stable|X-09=Scale offline|X-10=Record not received|X-11=Tag already exists|X-12=No network|X-13=Printer offline|X-14=Printer out of paper|X-15=No bags yet|X-16=No filter results|X-17=Search: no match|X-18=Reprint label: reason")],
 ['RM Dispensing',L("XD-02=Batch code already exists|XD-04=No usable bulk bag|XD-05=Raise escalation|XD-06=Escalation raised|XD-07=Escalation resolved|XD-08=Wrong bulk bag|XD-09=Bulk bag expired|XD-10=Bulk bag on QC hold|XD-11=Line already dispensed|XD-12=Weight low|XD-13=Weight high|XD-14=Weigh from two bags|XD-15=Scale offline|XD-16=Wrong small-bag label|XD-17=All materials dispensed|XD-18=No batches yet|XD-19=No filter results|XD-20=No network|XD-21=Printer offline")],
 ['Batch Preparation',L("PN-10=Wrong material|PN-04c=Raw material not available|XP-01=Not a raw material bag|XP-02=Unknown tag|XP-03=Bulk bag scanned|XP-04=Bag from another batch|XP-05=Already added|XP-06=Wrong step|XP-07=Small bag expired|XP-08=Small bag on QC hold|PN-08=Undo confirmation|XP-09=Undo locked|XP-18=No batches yet|XP-19=No filter results|XP-20=No network")],
 ['Batch Reporting',L("RP-04=No results|SC-1=Looking for a barcode|SC-2=Scanned|SC-3=Wrong kind of tag|SC-4=Cannot read|SC-5=Not found|SC-6=Camera off|RP-07=Wrong PIN")]]
i=s.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(s[i:])
miss=[c for _,l in G for c,_ in l if c not in S];assert not miss,miss
S['STATES']={"h":844,"role":"Error states","hs":[]}
s=s[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+s[i+n:]
sub("function goBack(){","const STATES="+json.dumps(G,ensure_ascii=False,separators=(',',':'))+";\nlet statesTop=0;\nfunction statesPage(scr){const w=el('div','st-list',scr);w.innerHTML='<button class=\"bk\" aria-label=\"Back\">←</button><div class=\"tt\">Error states</div><div class=\"bd\">'+STATES.map(([r,l])=>`<h4>${r}</h4>`+l.map(([c,t])=>`<button class=\"it\" data-c=\"${c}\"><span>${t}</span><i>›</i></button>`).join('')).join('')+'</div>';\n const bd=w.querySelector('.bd');bd.scrollTop=statesTop;w.querySelector('.bk').onclick=home;w.querySelectorAll('.it').forEach(b=>b.onclick=()=>{statesTop=bd.scrollTop;show(b.dataset.c,'in',true)})}\nfunction goBack(){if(stack[stack.length-1]==='STATES')return show(stack.pop(),'back',false);")
sub(" const img=el('img','',page);img.src=src;"," if(code==='STATES'){sc.remove();statesPage(scr);history.replaceState(null,'','#STATES');mark();return}\n const img=el('img','',page);img.src=src;")
sub(".forEach(([c,x,y,n])=>hot(h,x,y,169,136,c,n));",".forEach(([c,x,y,n])=>hot(h,x,y,169,136,c,n));const t=el('button','sttile',h);t.innerHTML='<b>!</b>Error states';t.onclick=()=>{statesTop=0;show('STATES','in',true)};")
sub("</style>",""".sttile{position:absolute;left:201px;top:368px;width:169px;height:136px;border:1px solid #262A38;border-radius:16px;background:#141721;color:#F1F3F9;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}
.sttile b{width:44px;height:44px;border-radius:50%;background:#FF483B26;color:#FF483B;display:flex;align-items:center;justify-content:center;font-size:22px}
.st-list{position:absolute;inset:0;background:#0A0C11;color:#F1F3F9;font:14px Inter,system-ui,sans-serif}.st-list .bk{position:absolute;left:12px;top:6px;width:44px;height:44px;background:none;border:0;color:#F1F3F9;font-size:22px;cursor:pointer}
.st-list .tt{position:absolute;left:60px;top:15px;font-size:20px;font-weight:600}.st-list .bd{position:absolute;left:0;right:0;top:56px;bottom:0;overflow-y:auto;padding:4px 20px 24px;scrollbar-width:none}
.st-list h4{font-size:13px;color:#5C9AFF;margin:18px 0 8px}.st-list .it{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:48px;margin-bottom:8px;padding:0 14px;border:0;border-radius:12px;background:#141721;color:#F1F3F9;font:14px Inter,system-ui,sans-serif;text-align:left;cursor:pointer}.st-list .it i{font-style:normal;color:#8C91A1;font-size:20px}
</style>""")
open(p,'w',encoding='utf-8').write(s)
