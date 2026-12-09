import io,re,os,base64,glob,json
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__)); app=os.path.dirname(here)
s=io.open(os.path.join(app,'index.html'),encoding='utf-8',newline='').read()
img={}
def enc(f,key):
    im=Image.open(f); im=im.convert('RGBA') if f.endswith('.png') and key.startswith('I:') else im.convert('RGB'); b=io.BytesIO()
    if im.mode=='RGBA': im.save(b,'PNG',optimize=True); mime='png'
    else: im.save(b,'JPEG',quality=82,optimize=True); mime='jpeg'
    img[key]='data:image/%s;base64,'%mime+base64.b64encode(b.getvalue()).decode()
for f in sorted(glob.glob(os.path.join(app,'screens','*.jpg'))+glob.glob(os.path.join(app,'screens','*.png'))):
    enc(f,os.path.splitext(os.path.basename(f))[0])
for f in sorted(glob.glob(os.path.join(app,'screens','light','*.jpg'))):
    enc(f,'L:'+os.path.splitext(os.path.basename(f))[0])
for f in sorted(glob.glob(os.path.join(app,'screens','icons','*.png'))):
    enc(f,'I:'+os.path.splitext(os.path.basename(f))[0])
def rep(pat,new,n):
    global s
    s,k=re.subn(pat,lambda m:new,s); assert k==n,(pat,k)
rep(r"/\*IM\*/.*?/\*IMEND\*/","const IM=c=>{const k=LIGHT&&LS.has(c);return IMG[k?'L:'+c:c]+(LIGHT&&!k?'#fb':'')};",1)
rep(r"LIGHT\?'screens/light/HOME\.jpg\?v=1':'screens/HOME\.png'","IMG[LIGHT?'L:HOME':'HOME']",1)
rep(r"'<img src=\"screens/icons/'\+i\+'\.png\" alt=\"\">'","'<img src=\"'+IMG['I:'+i]+'\" alt=\"\">'",1)
assert 'screens/' not in s
i=s.index('<script')
s=s[:i]+'<script>const IMG='+json.dumps(img)+';</script>\n'+s[i:]
out=os.path.join(here,'CM-Sarthi-RM-prototype.html')
io.open(out,'w',encoding='utf-8',newline='').write(s)
print(out,len(img),round(os.path.getsize(out)/1e6,1),'MB')
os.makedirs(os.path.join(here,'cm-sarthi-rm'),exist_ok=True)
import shutil; shutil.copy(out,os.path.join(here,'cm-sarthi-rm','index.html'))
