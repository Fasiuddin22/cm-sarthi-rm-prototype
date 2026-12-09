import re
p='index.html';h=open(p,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,a
    h=h.replace(a,b)
rep("const next=()=>{if(v==='task'&&!one)return go({v:'task',p,i:0,one:true});","const next=()=>{if(v==='task'&&!one)return go(ART[T[p][0]]?{v:'task',p,i:0,one:true}:{v:'mat',p,i:0});")
rep("if(v==='task')go(p<T.length-1?{v:'task',p:p+1,i:0,one:true}:{v:'mat',p,i:0});","if(v==='task')go(p<T.length-1&&ART[T[p+1][0]]?{v:'task',p:p+1,i:0,one:true}:{v:'mat',p,i:0});")
rep("const[l1,big,l3,art]=ART[T[p][0]]||['You will add',N+' materials','In BMR order, shown next',ART.bags];","const[l1,big,l3,art]=ART[T[p][0]];")
rep("Instruction ${p+1} of ${T.length}.","Instruction ${p+1} of ${T.filter(t=>ART[t[0]]).length}.")
h=re.sub(r"const ART=\{bags:'[^\n]*'\};","const ART={};",h)
open(p,'w',encoding='utf-8').write(h)
open('_c.js','w',encoding='utf-8').write(re.search(r'<script>(.*)</script>',h,re.S).group(1))
