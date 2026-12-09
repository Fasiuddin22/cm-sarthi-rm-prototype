import json,re
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
font="font:14px Inter,system-ui,sans-serif;color:#F1F3F9;border:0;outline:0;cursor:pointer;text-align:left"
pick="const d=this.closest('.dd');d.querySelector('b').textContent=this.textContent;d.querySelectorAll('[role=option]').forEach(o=>{o.style.background='transparent';o.setAttribute('aria-selected','false')});this.style.background='#313648';this.setAttribute('aria-selected','true');d.querySelector('[role=listbox]').hidden=true"
items=''.join(f'<button type="button" role="option" aria-selected="{"true" if k==0 else "false"}" onclick="{pick}" style="display:block;width:100%;height:44px;padding:0 16px;border-radius:8px;background:{"#313648" if k==0 else "transparent"};{font}">{x}</button>' for k,x in enumerate(['Printer out of paper','Printer jam','Label missed','Label damaged','Other']))
html=('<div class="dd" style="position:relative;height:100%">'
 f'<button type="button" aria-label="Reason" aria-haspopup="listbox" onclick="const l=this.nextElementSibling;l.hidden=!l.hidden" style="display:flex;align-items:center;justify-content:space-between;width:100%;height:100%;padding:0 16px;border-radius:12px;background:#1D202C;{font}"><b style="font-weight:400">Printer out of paper</b><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 8l5 5 5-5" fill="none" stroke="#8C91A1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
 f'<div role="listbox" hidden style="position:absolute;left:0;top:52px;width:100%;box-sizing:border-box;padding:4px;border-radius:12px;background:#262A38;box-shadow:0 12px 32px rgba(0,0,0,.5);z-index:9">{items}</div></div>')
S['X-18']['fill']=[[44,431,302,48,'z-index:9',html]]
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\/')+h[i+n:]
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
