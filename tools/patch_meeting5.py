import json,re
from PIL import Image
# 1. History cards: equal space above and below Reprint label
im=Image.open('screens/N-04.jpg').convert('RGB');W,H=im.size
out=Image.new('RGB',(W,H+28),im.getpixel((10,H-10)));y=0;prev=0
for cut in (788,1254):
    seg=im.crop((0,prev,W,cut));out.paste(seg,(0,y));y+=seg.height
    row=im.crop((0,cut,W,cut+1)).resize((W,14),Image.NEAREST);out.paste(row,(0,y));y+=14;prev=cut
out.paste(im.crop((0,prev,W,H)),(0,y))
out.crop((0,0,W,H)).save('screens/N-04.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
def rep(a,b,c=1):
    global h
    assert h.count(a)==c,(a,h.count(a))
    h=h.replace(a,b)
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
hs=S['N-04']['hs'];hs[2]=[20,237,350,224,'X-18'];hs[3]=[20,477,350,224,'X-18'];hs[4]=[20,717,350,127,'X-18']
# 2. Blur behind the reprint dialog
hole="M0 0H390V844H0Z M36 277H354A16 16 0 0 1 370 293V551A16 16 0 0 1 354 567H36A16 16 0 0 1 20 551V293A16 16 0 0 1 36 277Z"
S['X-18']['fill'].insert(0,[0,0,390,844,f"pointer-events:none;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);background:rgba(5,6,9,.35);clip-path:path(evenodd,'{hole}')",''])
# 3. After a reprint, go to history, not back to the popup
S['REPRINT-IN']['paste']=['RM Inward','N-04']
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\/')+h[i+n:]
# 4. No Reprint button while printing
rep('.printing .act .pri{display:none}','.printing .act{display:none}')
# 5. Larger barcode on both label screens
rep('<rect x="55" y="90" width="240" height="105" rx="16" fill="#2E3342"/><circle cx="266" cy="116"','<rect x="40" y="90" width="270" height="105" rx="16" fill="#2E3342"/><circle cx="282" cy="116"')
rep('<rect x="80" y="165" width="190" height="8"','<rect x="55" y="165" width="240" height="8"')
rep('<rect x="95" y="170" width="160" height="92" rx="6" fill="#fff"/>${barcode(108,184,134,52,','<rect x="60" y="170" width="230" height="130" rx="6" fill="#fff"/>${barcode(74,186,202,88,')
rep('@keyframes feed{from{transform:translateY(-100px)}}','@keyframes feed{from{transform:translateY(-138px)}}')
rep('<rect x="105" y="190" width="140" height="82"','<rect x="82" y="180" width="186" height="108"')
rep('<rect x="110" y="195" width="130" height="72" rx="6" fill="#fff" stroke="#C3C9D8"/>${barcode(120,204,110,40,','<rect x="87" y="185" width="176" height="98" rx="6" fill="#fff" stroke="#C3C9D8"/>${barcode(97,194,156,66,')
rep('<rect x="145" y="252" width="60" height="5"','<rect x="145" y="272" width="60" height="5"')
rep('<circle cx="248" cy="190" r="16" fill="#32D583"/><path d="M241 190 l5 5','<circle cx="270" cy="180" r="16" fill="#32D583"/><path d="M263 180 l5 5')
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
