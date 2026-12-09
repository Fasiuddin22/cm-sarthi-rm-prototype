import re,json
from PIL import Image
i=open('index.html',encoding='utf-8').read()
m=re.search(r'const S=(\{.*\});\n',i);S=json.loads(m.group(1))
for k in ['A-01','A-02','A-03','A-01b','A-02b','A-03b']: S[k]['h']=Image.open('screens/%s.jpg'%k).size[1]//2
open('index.html','w',encoding='utf-8').write(i[:m.start(1)]+json.dumps(S,separators=(',',':'))+i[m.end(1):])
