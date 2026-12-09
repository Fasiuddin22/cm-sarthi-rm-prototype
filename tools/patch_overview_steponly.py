import re
p='index.html';h=open(p,encoding='utf-8').read()
a='<p class="lb">Step ${S1.no} · ${S1.name}</p><h2>${st.s?\'Step \'+S1.no+\': \'+S1.name:\'Do this first\'}</h2><p class="mu">${T[p][2]}</p>'
assert h.count(a)==1,h.count(a)
h=h.replace(a,'<h2>Step ${S1.no} · ${S1.name}</h2>')
a2="<h4>Instructions</h4>`+\n   '<ul class=\"tl\">'+T.map(t=>`<li><strong>${t[0]}</strong><small>${t[1]}</small></li>`).join('')+'</ul>';"
assert h.count(a2)==1,h.count(a2)
h=h.replace(a2,'`;')
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
