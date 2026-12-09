import re
fn='''function barcode(x,y,w,h,code){const m=[2,1,1];let seed=7;for(const c of String(code))seed=(seed*31+c.charCodeAt(0))%2147483647;
 for(let k=0;k<22;k++){seed=(seed*48271)%2147483647;m.push(1+seed%3,1+(seed>>4)%2,1+(seed>>8)%3,1+(seed>>12)%2)}m.push(2,3,1,1,2);if(m.length%2===0)m.push(2);
 const u=w/m.reduce((a,b)=>a+b,0);let p=x,s='';m.forEach((n,i)=>{if(i%2===0)s+=`<rect x="${p.toFixed(2)}" y="${y}" width="${(n*u).toFixed(2)}" height="${h}" fill="#0A0C11"/>`;p+=n*u});return `<g shape-rendering="crispEdges">${s}</g>`}
function bagArt(code){return `<svg width="82" height="102" viewBox="0 0 100 124" aria-hidden="true"><path d="M14 4Q50-3 86 4L92 18C99 50 101 85 98 112Q96 122 85 122H15Q4 122 2 112C-1 85 1 50 8 18Z" fill="#DDE1EA"/><path d="M14 4Q50-3 86 4L92 18Q50 11 8 18Z" fill="#C3C9D8"/><rect x="11" y="46" width="78" height="46" rx="5" fill="#fff"/>${barcode(18,53,64,26,code)}<text x="50" y="88" text-anchor="middle" font-size="7.5" font-weight="700" fill="#0A0C11">${code}</text></svg>`}
'''
def sub(s,a,b):
    assert a in s,a
    return s.replace(a,b,1)
for p in ['index.html','tools/tpl.html','tools/prep.js']:
    s=open(p,encoding='utf-8').read()
    if 'function prepFlow' in s:
        s=sub(s,'<span aria-hidden="true">▥</span>','${bagArt(m[2])}')
        s,n=re.subn(r"\$\{'<svg width=\"190\".*?</svg>'\}",lambda _:'<svg width="230" height="72" aria-label="Barcode">${barcode(0,0,230,72,m[2])}</svg>',s,count=1)
        assert n==1
        s=s.replace('.pf .take>span{width:70px;height:90px;border-radius:16px;background:#DDE1EA;color:#0A0C11;font-size:34px;display:flex;align-items:center;justify-content:center}','.pf .take>svg{flex:none}')
    if 'function pasteScreen' in s:
        s,n=re.subn(r"function bars\(x,y,h\)\{.*?return s\}\n",lambda _:fn,s,count=1,flags=re.S);assert n==1
        s=sub(s,'${bars(112,188,44)}${bars(178,188,44)}',"${barcode(108,184,134,52,'R010000141')}")
        s=sub(s,'${bars(129,207,36)}',"${barcode(120,204,110,40,'R010000141')}")
    s=s.replace('.pf .take>span{width:70px;height:90px;border-radius:16px;background:#DDE1EA;color:#0A0C11;font-size:34px;display:flex;align-items:center;justify-content:center}','.pf .take>svg{flex:none}')
    open(p,'w',encoding='utf-8').write(s)
