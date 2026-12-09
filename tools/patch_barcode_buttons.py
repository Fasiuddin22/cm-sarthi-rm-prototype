import json,re,sys
from PIL import Image
for k in ['DN-08','DB-02','DN-10b','DN-08c','DB-04a','DB-04b']:
    Image.open(f'{sys.argv[1]}/{k}-v2.png').convert('RGB').resize((780,1688)).save(f'screens/{k}.jpg',quality=92)
Image.open('screens/DN-08c.jpg').save('screens/DB-08c.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
S['DN-08']['hs']=S['DN-08']['hs'][:2]+[[20,771,169,48,'DN-08c'],[201,771,169,48,'DN-10b']]
S['DB-02']['hs']=S['DB-02']['hs'][:1]+[[20,771,169,48,'DB-08c'],[201,771,169,48,'DB-04a']]
S['DN-10b']['hs']=[]
inp='<input aria-label="Barcode number" value="R010000312" style="width:100%;height:100%;box-sizing:border-box;border:0;outline:0;border-radius:12px;padding:0 16px;background:#1D202C;color:#F1F3F9;font:14px Inter,system-ui,sans-serif">'
for k,nxt in (('DN-08c','DN-11n'),('DB-08c','DB-05')):
    S[k]={'h':844,'role':'RM Dispensing','hs':[[44,489,145,44,'<'],[201,489,145,44,nxt]],'fill':[[44,421,302,48,'',inp]]}
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<'+chr(92)+'/')+h[i+n:]
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
