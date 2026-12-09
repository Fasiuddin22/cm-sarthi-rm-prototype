import json,re
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
opts=''.join(f'<option>{x}</option>' for x in ['Printer out of paper','Printer jam','Label missed','Label damaged','Other'])
sel=('<select aria-label="Reason" style="appearance:none;-webkit-appearance:none;width:100%;height:100%;border:0;border-radius:12px;padding:0 44px 0 16px;background:#1D202C;color:#F1F3F9;font:14px Inter,system-ui,sans-serif;cursor:pointer;color-scheme:dark">'+opts+'</select>'
 '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true" style="position:absolute;right:16px;top:14px;pointer-events:none"><path d="M5 8l5 5 5-5" fill="none" stroke="#8C91A1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
S['X-18']['fill']=[[44,431,302,48,'',sel]]
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+h[i+n:]
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
