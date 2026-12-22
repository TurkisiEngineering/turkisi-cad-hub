"""SolidCraft'a standart giriş/çıkış üzerinden bağlanan küçük MCP istemcisi."""
import subprocess, json, os
CLI=os.path.join(os.environ['LOCALAPPDATA'],'Programs','SolidCraft','solidcraft-cli.exe')
class SC:
    def __init__(s,dosya=None):
        a=[CLI,'mcp','--headless','--all-tools','--allow-any-path']+(['--in',dosya] if dosya else [])
        s.p=subprocess.Popen(a,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,encoding='utf-8'); s.n=0
        s._('initialize',{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'betik','version':'1'}})
        s.p.stdin.write(json.dumps({'jsonrpc':'2.0','method':'notifications/initialized'})+'\n'); s.p.stdin.flush()
    def _(s,m,p):
        s.n+=1; s.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':s.n,'method':m,'params':p})+'\n'); s.p.stdin.flush()
        while True:
            l=s.p.stdout.readline()
            if not l: raise RuntimeError('kapandı')
            r=json.loads(l)
            if r.get('id')==s.n:
                if 'error' in r: raise RuntimeError(r['error'])
                return r['result']
    def arac(s,ad,**p):
        r=s._('tools/call',{'name':ad,'arguments':p}); t=r['content'][0].get('text','')
        if r.get('isError'): raise RuntimeError(ad+': '+t[:3000])
        try: return json.loads(t)
        except Exception: return t
    def k(s,id,**p): return s.arac('call_command',id=id,params=p)
    def kapat(s): s.p.stdin.close(); s.p.wait(20)
