from live import *
from ports import *
def r2steps():
 steps.clear()
 add('timeline.delete',features=['H1 shank','H1-unc-3-8-16']+[f'P07 {x}-{a} profil' for a in (90,135) for x in ('rear-port','countersink')]+['P07-npt-90','P07-npt-135'])
 thread=json.loads(Path('H1-coil.json').read_text())['commands']
 for s in thread:
  if s['params'].get('name')=='H1 hex-head profil':break
  steps.append(json.loads(json.dumps(s).replace('"H1"','"Vida"')))
 add('solid.combine',name='H1 tam profil',target='H1',tools=['Vida'],operation='join')
 tool(90,-35.4)
 for a in [90,135]:
  x=polar(a-90);y=[-i for i in W];z=polar(a);o=pt(C(w=-3.9173))
  add('solid.move',bodies=['N90'],copy=(a==90),matrix=[list(r) for r in zip(x,y,z,o)],name='NPT '+str(a)+' tasima')
  add('solid.combine',target='P07',tools=['N90 (2)' if a==90 else 'N90'],operation='cut',name='P07 konik '+str(a))
def do(c,tool,**args):
 err,v=c.tool(tool,args)
 while err and 'still running' in v:
  print('Devam ediyor',flush=True);err,v=c.tool('pending',{})
 if err:raise ValueError(v[:800])
 return json.JSONDecoder().raw_decode(v.strip())[0]
def send(c,k,l):
 group=steps[k:l]
 print(k,l,group[-1]['params'].get('name'),flush=True)
 v=do(c,'batch',commands=group,verbose=False)
 if not v.get('ok') or v.get('failing'):print(str(v)[:1300]);raise SystemExit(1)
 m=do(c,'measure',summary=True)
 with open('stages-r2.jsonl','a') as out:print(json.dumps(dict(start=k,stop=l,commands=group,measure=m)),file=out)
 print([(b['name'],round(b['volume_mm3'],3),b['closed']) for b in m['bodies'] if b['name'] in ['P07','H1','Vida'] or b['name'].startswith('N')],flush=True)
if __name__=='__main__':
 r2steps()
 if len(sys.argv)<2:
  print([(i,s['command'],s['params'].get('name')) for i,s in enumerate(steps) if not s['command'].startswith('sketch.')]);sys.exit()
 c=live()
 try:
  x=c.do('inspect_design',measure=False,sketches=False)
  assert Path(x['path']).name in ['mengene-r1.sc','ara-r2.sc']
  if sys.argv[1]=='0':
   assert not x['dirty'] and x['marker']==166
   print(c.cmd('file.save_as',path=str(base/'ara-r2.sc')))
  j=int(sys.argv[1])
  for l in map(int,sys.argv[2:]):
   send(c,j,l);j=l
   time.sleep(1.7)
  print(c.cmd('file.save_as',path=str(base/'ara-r2.sc'),overwrite=True))
 finally:c.close()
