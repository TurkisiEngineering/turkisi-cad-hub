"""SARMAL live playback. SolidCraft Desktop MCP only. No input emulation or screen access."""
import json,subprocess as sp,time,sys,os,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
design=root/'02_CAD'/'SARMAL_Tam.sc'
p=sp.Popen(['solidcraft-cli','mcp','--connect','127.0.0.1:27878','--allow-path',str(root),'--compact'],stdin=sp.PIPE,stdout=sp.PIPE,encoding='utf-8',creationflags=getattr(sp,'CREATE_NO_WINDOW',0))
seq=0
def req(method,params,notify=False):
    global seq
    seq+=1
    msg=dict(jsonrpc="2.0",method=method,params=params)
    if not notify:msg['id']=seq
    p.stdin.write(json.dumps(msg)+'\n');p.stdin.flush()
    if notify:return
    while True:
        line=p.stdout.readline()
        if not line:raise RuntimeError("MCP oturumu kapandı")
        x=json.loads(line)
        if x.get('id')==seq:
            if 'error' in x:raise RuntimeError(str(x['error'])[:200])
            return x['result']
def cmd(name,params=None,doc=None):
    args={'id':name,'params':params or {}}
    if doc:args['document']=doc
    x=req('tools/call',dict(name='call_command',arguments=args))
    s=x['content'][0]['text']
    if x.get('isError'):raise RuntimeError(s[:260])
    return json.loads(s)
def on_screen():
    listing=cmd('document.list')
    return next(v for v in listing['documents'] if v['active'])
def run():
    req('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'SarmalPlayback','version':'1.0'}})
    req('notifications/initialized',{},True)
    active=on_screen()
    if '--check' in sys.argv:
        print('SolidCraft live MCP ready',active['name']);return
    if active.get('path')!=str(design):
        cmd('doc.open',dict(path=str(design),new_tab=True))
        active=on_screen()
    if active.get('name')!='SARMAL_Tam':raise RuntimeError('SARMAL_Tam sekmesi açık olmalı.')
    doc=active['document_id']
    m=cmd('joint.list',{},doc)
    assert len(m['joints'])==43 and len(m['links'])==13 and not m['conflicts']
    print('43 joints / 13 links',flush=True)
    def play(step,preview):
        resp=cmd('motion.play',dict(study='SARMAL',step=step,preview=preview,quiet=True),doc)
        if resp.get('conflicts') or resp.get('unmoved'):raise RuntimeError('Mafsal uyarısı')
    views=[(0,1.570795,1320,[0,135,0]),(2.67,1.07,1560,[0,110,-25]),(0,1.56,480,[0,-87,0]),(math.pi+.52,1.02,1530,[0,103,-30])]
    if '--short' in sys.argv:views=views[:1]
    for yaw,pitch,distance,target in views:
        if on_screen()['document_id']!=doc:return
        cmd('view.apply',dict(camera=dict(yaw=yaw,pitch=pitch,distance=distance,target=target,fov=0)),doc)
        start=time.perf_counter()
        count=0
        while True:
            elapsed=time.perf_counter()-start
            t=min(144.,elapsed*12.)
            play(t,t<144)
            count+=1
            if t==144:break
            if count%20==0 and on_screen()['document_id']!=doc:return
            time.sleep(max(.001,1/24-(time.perf_counter()-start-elapsed)))
        print('cycle',count,'frames',round(time.perf_counter()-start,2),'s',flush=True)
        time.sleep(.45)
    if on_screen()['document_id']==doc:
        for i in range(33):
            play(2*i,i!=32)
            time.sleep(.055)
        j=cmd('joint.list',{},doc)
        print('Final',[(x['name'],round(x['values'][0]['value'],3)) for x in j['joints'] if x['name'] in ('Tambur','Kizak','Reduktor_mil','Kavrama_mil','BilezikL','BilezikR')],flush=True)
try: run()
finally:
    p.stdin.close()
    try:p.wait(timeout=4)
    except sp.TimeoutExpired:p.terminate()
