import sys
def sub(s,a,b):
    assert a in s,a
    return s.replace(a,b,1)
for p in ['index.html','tools/tpl.html']:
    s=open(p,encoding='utf-8').read()
    # label feeds out once, slowly, and stays out
    s=sub(s,'.feed{animation:feed 1.1s ease-out infinite alternate}@keyframes feed{from{transform:translateY(-42px)}}',
          '.feed{animation:feed 3.6s steps(24,end) .6s both}@keyframes feed{from{transform:translateY(-100px)}}')
    s=sub(s,'.fly{animation:fly 3s','.fly{animation:fly 4s')
    s=sub(s,'.tick{opacity:0;animation:tick 3s','.tick{opacity:0;animation:tick 4s')
    # during printing: only Reprint label, full width
    s=sub(s,'.pt .act{','.pt.printing .act .pri{display:none}.pt .act{')
    s=sub(s,'<div class="act" hidden>','<div class="act">')
    s=sub(s,"""h.textContent='Paste the label on the bag';sm.textContent='Place it inside the blue box.';a.hidden=false};""",
            """h.textContent='Paste the label on the bag';sm.textContent='Place it inside the blue box.'};""")
    s=sub(s,"""h.textContent='Printing label…';sm.textContent='';a.hidden=true;clearTimeout(timer);timer=setTimeout(teach,2200)};""",
            """h.textContent='Printing label…';sm.textContent=INFO[s.paste[0]+s.paste[1]]||'';clearTimeout(timer);timer=setTimeout(()=>{h.textContent='Label printed';timer=setTimeout(teach,1500)},4400)};""")
    s=sub(s,'function pasteScreen(scr,s){',"const INFO={'RM InwardN-10':'Eusolex T AVO · 50.012 kg · R010000141','RM DispensingDN-12':'Eusolex 9020 · 60.040 kg','RM DispensingDB-05b':'Natrlquest E30 · 2.002 kg · R010000401'};\nfunction pasteScreen(scr,s){")
    # restarting the feed on reprint
    s=sub(s,"const print=()=>{w.classList.add('printing');","const print=()=>{w.classList.remove('printing');void w.offsetWidth;w.classList.add('printing');")
    open(p,'w',encoding='utf-8').write(s)
