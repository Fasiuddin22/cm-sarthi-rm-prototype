p='index.html';s=open(p,encoding='utf-8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
sub("CUT=184,EX=93,","CUT=184,EX=170,")
sub("""<input placeholder="${inw?'Type number':'Type code'}"></label></div>`""",
    """<input placeholder="${inw?'Type number':'Type code'}"></label><label>Status<span><select>${['All',...(s.role==='Batch Reporting'?['Under review','In progress','Completed']:['Pending','In use'])].map(x=>`<option>${x}</option>`).join('')}</select>${p0}</span></label></div>`""")
# reuse the same chevron for the new dropdown
i=s.index('<select><option>All</option>');j=s.index('</select>',i)+len('</select>');k=s.index('</svg>',j)+len('</svg>');chev=s[j:k]
s=s.replace('${p0}',chev)
sub("height:146px;box-sizing:border-box","height:223px;box-sizing:border-box")
sub(".flt>div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}",".flt>div{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}.flt>div{row-gap:12px}")
open(p,'w',encoding='utf-8').write(s)
