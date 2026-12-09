import json,re,sys
from PIL import Image
d=sys.argv[1]
for k in ['N-01','N-04','N-06','N-07','N-08','N-11','X-04','X-15','X-16']:
    new=Image.open(f'{d}/{k}.png').convert('RGB');old=Image.open(f'{d}/old/{k}.jpg')
    print(k,old.size,new.size)
    new.resize((780,round(new.height*780/new.width))).crop((0,0,*old.size)).save(f'screens/{k}.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
hs=S['N-04']['hs'];hs[2]=[20,237,350,227,'X-18'];hs[3]=[20,480,350,227,'X-18'];hs[4]=[20,723,350,121,'X-18']
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\/')+h[i+n:]
a="<button class=\"pri\">I've pasted it</button>"
assert h.count(a)==1
h=h.replace(a,'<button class="pri">${title===\'RM Inward\'?\'Done\':"I\'ve pasted it"}</button>')
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
