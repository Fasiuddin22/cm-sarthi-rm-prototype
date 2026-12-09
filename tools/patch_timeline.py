import re
p='index.html';h=open(p,encoding='utf-8').read()
a=h.index("T.map((t,k)=>`<div class=\"task ");b=h.index(".join('');",a)
h=h[:a]+"'<ul class=\"tl\">'+T.map(t=>`<li><strong>${t[0]}</strong><small>${t[1]}</small></li>`).join('')+'</ul>'"+h[b+len(".join('')"):] if False else h[:a]+"'<ul class=\"tl\">'+T.map(t=>`<li><strong>${t[0]}</strong><small>${t[1]}</small></li>`).join('')+'</ul>'"+h[b+len(".join('')"):]
css=".pf .tl{list-style:none;margin:12px 0 0;padding:0}.pf .tl li{position:relative;padding:0 0 20px 28px}.pf .tl li:before{content:'';position:absolute;left:2px;top:4px;width:4px;height:4px;border:4px solid #262A38;background:#8C91A1;border-radius:50%}.pf .tl li:after{content:'';position:absolute;left:7px;top:20px;bottom:0;width:2px;background:#262A38}.pf .tl li:last-child:after{display:none}.pf .tl strong{display:block;font:600 14px/20px Inter,system-ui,sans-serif;color:#F1F3F9}.pf .tl small{display:block;font:12px/18px Inter,system-ui,sans-serif;color:#8C91A1}"
assert h.count('</style>')>=1
h=h.replace('</style>',css+'</style>',1)
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
