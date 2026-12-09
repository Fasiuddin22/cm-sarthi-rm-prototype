import re,json,os
from PIL import Image
if os.path.exists('_a.png'):
    for f,k in (('_a.png','RP-01'),('_b.png','RP-02')):
        im=Image.open(f).convert('RGB');im.save('screens/%s.jpg'%k,quality=90);os.remove(f);print(k,im.size)
def fix(S):
    for k in ('RP-01','RP-02'):
        hs=[h for h in S[k]['hs'] if not (h[4]=='RP-05' or str(h[4]).startswith('!Report'))]
        y=201 if k=='RP-01' else 405
        if k=='RP-01': hs+=[[320,yy+8,46,40,'!Report downloaded (CSV)'] for yy in (396,591)]
        else: hs+=[[320,yy+8,46,40,'!Report downloaded (CSV)'] for yy in (600,795)]
        hs.append([20,y,350,179,'RP-05'])   # only the under-review card opens
        S[k]['hs']=hs
    S['RP-02']['h']=Image.open('screens/RP-02.jpg').size[1]//2
i=open('index.html',encoding='utf-8').read()
m=re.search(r'const S=(\{.*\});\n',i);S=json.loads(m.group(1));fix(S)
open('index.html','w',encoding='utf-8').write(i[:m.start(1)]+json.dumps(S,separators=(',',':'))+i[m.end(1):])
