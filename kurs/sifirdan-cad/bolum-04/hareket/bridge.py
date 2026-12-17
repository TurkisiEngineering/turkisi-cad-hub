from pathlib import Path
import subprocess as sp,sys,json,os,time
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[1]/"skills/cad-solidcraft/scripts"))
from mcp_smoke import Server
class SC(Server):
 def __init__(self,*args):
  self.p=sp.Popen(["solidcraft-cli","mcp","--allow-path",str(base),"--compact",*args],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.PIPE,text=True,encoding="utf-8")
  self.n=0
  info=self.request("initialize",{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"Turkisi-design","version":"1"}})
  self.backend=info["instructions"].split('Backend:')[-1]
  self.notify("notifications/initialized")
 def do(self,tool,**kw):
  err,out=self.tool(tool,kw)
  if err:raise ValueError(out[:1200])
  try:return json.JSONDecoder().raw_decode(out.strip())[0]
  except:return out
 def cmd(self,id,**params):return self.do("call_command",id=id,params=params)
if __name__=="__main__":
 c=SC(); print(c.backend[-530:]);print(str(c.do('inspect_design',measure=False,sketches=False))[:500]);c.close()
