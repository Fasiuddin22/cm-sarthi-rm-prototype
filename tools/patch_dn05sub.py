import json,re
p='index.html';h=open(p,encoding='utf-8').read()
i=h.index('const S=')+8;S,n=json.JSONDecoder().raw_decode(h[i:])
S['DN-05'].setdefault('fill',[]).append([32,268,326,76,'background:#0B0C11;color:#8C91A1;font:16px/22px Inter,system-ui,sans-serif;white-space:normal;text-align:left;padding:0','It comes first in the batch record. Press Next to weigh it. Choose another only if you can’t use this one now.'])
h=h[:i]+json.dumps(S,ensure_ascii=False,separators=(',',':'))+h[i+n:]
open(p,'w',encoding='utf-8').write(h)
js=re.search(r'<script>(.*)</script>',h,re.S).group(1);open('_c.js','w',encoding='utf-8').write(js)
