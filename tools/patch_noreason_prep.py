import json
from PIL import Image
im=Image.open('screens/PN-01.jpg').convert('RGB');W,H=im.size
out=Image.new('RGB',(W,H),im.getpixel((10,H-10)))
out.paste(im.crop((0,0,W,790)),(0,0));out.paste(im.crop((0,932,W,H)),(0,790))
out.save('screens/PN-01.jpg',quality=92)
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
hs=S['PN-01']['hs'];hs[2]=[20,237,350,174,'@B260492'];hs[3]=[20,427,350,175,'@B260491']
open(p,'w',encoding='utf-8').write(h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+h[i+n:])
