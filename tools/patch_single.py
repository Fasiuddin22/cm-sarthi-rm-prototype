import json
p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
i=s.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(s[i:])
G='display:grid;grid-template-columns:1fr 1fr;gap:2px 8px;'
K='<span style="color:#8C91A1;font-size:12px">%s</span>'
V='<b style="font-weight:500;font-size:14px">%s</b>'
card='background:#141721;border-radius:16px;padding:16px;'
S['DN-10b']['hs']=[[20,771,350,48,'DN-11n']];S['DN-10b']['auto']=['DN-11n',3000]
S['DN-11n']=dict(S['DB-05'],auto=['PRINT-DNn',5200],fill=[[20,550,350,158,card,
 '<b style="font-size:16px">Drawn from</b><div style="'+G+'margin-top:12px">'+K%'Bulk bag'+K%'Remaining after'+V%'R010000312'+V%'20.997 kg'+'</div><div style="'+G+'margin-top:10px">'+K%'Lower limit'+K%'Upper limit'+V%'1.996 kg'+V%'2.004 kg'+'</div>']])
S['PRINT-DNn']={"h":844,"role":"RM Dispensing","hs":[],"paste":["RM Dispensing","DN-12n"]}
S['DN-12n']=dict(S['DB-05b'],auto=['DN-13n',3500])
S['DN-13n']=dict(S['DB-06'],fill=[
 [30,143,330,70,'background:#112822;padding:0 6px;font-size:14px;line-height:20px;color:#C9CDD8','R010000401 · Natrlquest E30 2.002 kg ·<br>B260493 line 1.a · from R010000312'],
 [204,371,150,22,'background:linear-gradient(90deg,#192428,#161b23);font-size:14px;font-weight:500','AR261112'],
 [20,511,350,154,card,'<b style="font-size:16px">Bulk bag remaining</b><div style="display:flex;justify-content:space-between;margin-top:20px;font-size:14px"><span style="color:#5C9AFF">R010000312</span><span>22.999 kg → 20.997 kg</span></div>'],
 [44,765,308,35,'background:#fff;color:#0A0C11;font-size:12px;padding:2px 4px','Lot: AR261112 &nbsp; From: R010000312']])
s=s[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+s[i+n:]
sub(" if(s.weigh)weigh(page,s);"," if(s.fill)s.fill.forEach(([x,y,w,h,css,html])=>{const f=el('div','',page);f.style.cssText=`position:absolute;box-sizing:border-box;left:${x}px;top:${y}px;width:${w}px;height:${h}px;color:#F1F3F9;${css}`;f.innerHTML=html});\n if(s.weigh)weigh(page,s);")
sub("const INFO={","const INFO={'RM DispensingDN-12n':'Natrlquest E30 · 2.002 kg · R010000401',")
# finished Inward label: back arrow returns to the list
sub("function goBack(){","function goBack(){if(cur==='N-10')return show('N-01','back',false);")
open(p,'w',encoding='utf-8').write(s)
