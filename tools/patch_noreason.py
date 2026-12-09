from PIL import Image, ImageDraw, ImageFont
import json
BG=None
for c in ['N-01','DN-01']:
    o=Image.open('screens/%s.jpg'%c).convert('RGB');bg=o.getpixel((20,1520))
    clean=o.copy();px=clean.load()
    for y in range(1526,1660):
        for x in range(620,752): px[x,y]=px[618,y] if x<738 else bg
    new=Image.new('RGB',o.size,bg);new.paste(clean.crop((0,0,780,790)),(0,0));new.paste(clean.crop((0,932,780,1688)),(0,790))
    if c=='N-01':
        row=new.crop((0,1500,780,1501))
        for y in range(1516,1560): new.paste(row,(0,y))
        new.paste(clean.crop((0,1315,780,1352)),(0,1553))
        new.paste(Image.new('RGB',(780,1688-1590),bg),(0,1590))
        d=ImageDraw.Draw(new);f=ImageFont.truetype('segoeui.ttf',29)
        d.text((80,1534),'39.960 kg',font=f,fill=(241,243,249),anchor='lm');d.text((411,1534),'30-11-2026 10:20',font=f,fill=(241,243,249),anchor='lm')
    m=Image.new('L',(448,448),0);ImageDraw.Draw(m).ellipse((0,0,447,447),fill=255);m=m.resize((112,112),Image.LANCZOS)
    new.paste(o.crop((628,1536,740,1648)),(628,1536),m);new.save('screens/%s.jpg'%c,quality=93)
p='index.html';s=open(p,encoding='utf-8').read()
i=s.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(s[i:])
for h in S['N-01']['hs']:
    if h[:4]==[20,237,350,245]: h[3]=175
    elif h[:4]==[20,498,350,175]: h[1]=427
    elif h[:4]==[20,689,350,155]: h[1]=618
for h in S['DN-01']['hs']:
    if h[:4]==[20,237,350,245]: h[3]=175
    elif h[:4]==[20,498,350,175]: h[1]=427
s=s[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+s[i+n:]
a="(over-(target>55?60:50))";assert s.count(a)==1;s=s.replace(a,"(over-(target>55?60.12:50.1))")
open(p,'w',encoding='utf-8').write(s)
