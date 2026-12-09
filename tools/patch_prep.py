css='''.pf{position:absolute;inset:0;background:#0A0C11}.pf .bk{position:absolute;left:12px;top:6px;width:44px;height:44px;background:none;border:0;color:#F1F3F9;font-size:22px;z-index:3;cursor:pointer}
.pf .tt{position:absolute;left:60px;top:15px;font-size:20px;font-weight:600}.pf .bd{position:absolute;left:0;right:0;top:56px;bottom:89px;overflow-y:auto;padding:6px 20px 16px;scrollbar-width:none}
.pf .bd.v-cam{bottom:0}.pf .act{position:absolute;left:0;right:0;bottom:0;height:89px;background:#141721;display:flex;gap:12px;padding:16px 20px}
.pf .act button{flex:1;height:48px;border:0;border-radius:10px;background:#1D202C;color:#F1F3F9;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}.pf .act .pri{background:#005EFF;flex:3}
.pf .sp{display:flex;gap:6px;margin:4px 0 34px}.pf .sp i{flex:1;height:4px;border-radius:2px;background:#262A38}.pf .sp .d{background:#32D583}.pf .sp .c{background:#005EFF}
.pf .lb{font-size:13px;color:#5C9AFF}.pf h2{font-size:26px;font-weight:500;margin:8px 0}.pf .mu{color:#8C91A1;margin-bottom:12px}.pf small{display:block;font-size:12px;color:#8C91A1}
.pf .card{background:#141721;border-radius:12px;padding:14px 16px;margin-bottom:12px}.pf .card strong{display:block;font-size:16px;margin:3px 0}.pf .g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pf .warn{background:#2A1417;border-left:3px solid #FF483B;border-radius:12px;padding:12px 16px;line-height:1.5;margin-bottom:16px}.pf .warn b{display:block;color:#FF483B;font-size:12px}
.pf h4{font-size:16px;margin-bottom:10px}.pf h4.big{font-size:20px;margin:8px 0 14px}
.pf .task,.pf .row{display:flex;align-items:center;gap:12px}.pf .task{background:#141721;border-radius:12px;padding:10px 12px;min-height:60px;margin-bottom:8px;opacity:.65}.pf .task.c,.pf .task.d{opacity:1}.pf .task strong{font-size:16px}
.pf i{font-style:normal}.pf .task>i,.pf .row>i{flex:none;width:26px;height:26px;border-radius:50%;background:#262A38;display:flex;align-items:center;justify-content:center;font-size:12px;color:#C3C7D3}
.pf .c>i{background:#005EFF;color:#fff}.pf .d>i{background:#32D583;color:#04140B}
.pf .row{padding:7px 0;color:#8C91A1}.pf .row.c,.pf .row.d{color:#F1F3F9}.pf .row.c{font-weight:600}.pf .row span{flex:1}.pf .row em{font-style:normal;font-size:12px;color:#8C91A1}
.pf .take{display:flex;gap:18px;align-items:center;padding:22px}.pf .take>span{width:70px;height:90px;border-radius:16px;background:#DDE1EA;color:#0A0C11;font-size:34px;display:flex;align-items:center;justify-content:center}.pf .take strong{font-size:22px}
.pf .howimg{position:absolute;left:0;top:-56px;width:390px}.pf .v-how{padding:0;overflow:hidden}.pf .v-how .how{top:-56px!important}
.pf .over{position:absolute;left:20px;top:14px;width:350px;height:81px;border-radius:12px;background:#141b2e;padding:12px 16px}.pf .over strong{font-size:16px}
.pf .view{position:relative;height:300px;margin:10px 0 14px;border:3px solid #3D82F6;border-radius:18px;background:radial-gradient(circle,#2A2F3A,#08090C);display:flex;align-items:center;justify-content:center}
.pf .lab{background:#fff;color:#0A0C11;border-radius:8px;padding:16px 20px;text-align:center}.pf .lab b{display:block;margin-top:6px}.pf .ctr{text-align:center;margin-bottom:6px;font-size:15px}
.pf .type{width:100%;margin-top:18px;height:52px;border:0;border-radius:12px;background:#1D202C;color:#8C91A1;display:flex;align-items:center;justify-content:space-between;padding:0 4px 0 16px;cursor:pointer;font:14px Inter,system-ui,sans-serif}
.pf .type span{background:#005EFF;color:#fff;border-radius:8px;padding:13px 20px;font-weight:600}
.pf .ver{border-left:3px solid #32D583;background:#14261F}.pf .ver em{float:right;font-style:normal;color:#32D583}.pf .ver .g{border-top:1px solid #ffffff14;padding-top:10px;margin-top:8px}
'''
js=open('tools/prep.js',encoding='utf-8').read()
for p in ['index.html','tools/tpl.html']:
    s=open(p,encoding='utf-8').read()
    s=s.replace('#toast{',css+'#toast{',1).replace('function mark()',js+'function mark()',1)
    a=" const img=el('img','',page);"
    assert a in s
    s=s.replace(a," if(code==='PN-03'){sc.remove();prepFlow(scr);history.replaceState(null,'','#'+code);mark();return}\n"+a,1)
    open(p,'w',encoding='utf-8').write(s)
