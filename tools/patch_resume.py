import re,json
def sub(s,a,b):
    assert a in s,a
    return s.replace(a,b,1)
for p in ['index.html','tools/tpl.html','tools/prep.js']:
    s=open(p,encoding='utf-8').read()
    if 'function prepFlow' in s:
        # each batch remembers where it stopped; B260491 is already 3 materials into step 1
        s=sub(s,'function prepFlow(scr){',"let BATCH='B260491';\nconst SAVED={B260491:{s:0,v:'mat',p:2,i:3},B260492:{s:0,v:'task',p:0,i:0}};\nfunction resume(x){if(x.v==='how'||x.v==='cam'||x.v==='conf')return{...x,v:'mat'};if(x.v==='added')return x.i<STEP[x.s].mats.length-1?{...x,v:'mat',i:x.i+1}:{...x,v:'note'};return{...x}}\nfunction prepFlow(scr){")
        s=sub(s,"let st={s:0,v:'task',p:0,i:0};","let st=resume(SAVED[BATCH]);")
        s=sub(s,"function draw(){clearTimeout(timer);","function draw(){clearTimeout(timer);SAVED[BATCH]=st;")
        s=sub(s,"cell('Batch code','B260491')","cell('Batch code',BATCH)")
        s=sub(s,"else show('PN-09','in',true)}","else{SAVED[BATCH]={s:0,v:'task',p:0,i:0};show('PN-09','in',true)}}")
    if 'function act(to){' in s:
        s=sub(s,'function act(to){',"function act(to){if(to[0]==='@'){BATCH=to.slice(1);return show('PN-03','in',true)}")
    if p=='index.html':
        m=re.search(r'const S=(\{.*\});\n',s);S=json.loads(m.group(1))
        for h in S['PN-01']['hs']:
            if h[4]=='PN-03': h[4]='@B260492' if h[1]==237 else '@B260491'
        s=s[:m.start(1)]+json.dumps(S,separators=(',',':'))+s[m.end(1):]
    open(p,'w',encoding='utf-8').write(s)
b=open('tools/build.py',encoding='utf-8').read()
b=b.replace("hs('PN-01', 20, 237, 350, 245, 'PN-03'); hs('PN-01', 20, 498, 350, 175, 'PN-03')","hs('PN-01', 20, 237, 350, 245, '@B260492'); hs('PN-01', 20, 498, 350, 175, '@B260491')")
open('tools/build.py','w',encoding='utf-8').write(b)
