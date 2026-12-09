import json,re,sys
from PIL import Image
Image.open(sys.argv[1]).convert('RGB').resize((780,1688)).save('screens/DN-06.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
assert 'XD-05' in S
S['DN-06']['hs']=[[20,771,169,48,'XD-05'],[201,771,169,48,'DN-08']]
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<'+chr(92)+'/')+h[i+n:]
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
