import json,re,sys
from PIL import Image
for k in ['N-11','N-08','X-04','X-05','X-06']:
    Image.open(f'{sys.argv[1]}/{k}-nobtn.png').convert('RGB').resize((780,1688)).save(f'screens/{k}.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
for k in ['N-11','N-08','X-04','X-05','X-06']:
    S[k]['hs']=[x for x in S[k].get('hs',[]) if x[1]<700]
    print(k,S[k]['hs'])
open(p,'w',encoding='utf-8').write(h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<'+chr(92)+'/')+h[i+n:])
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',open(p,encoding='utf-8').read(),re.S).group(1))
