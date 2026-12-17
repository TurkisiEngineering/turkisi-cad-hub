from taper import *
def place(a,t):
 x=polar(a-90);y=[-i for i in W];z=polar(a);o=pt(C(w=-3.9173))
 add('solid.move',bodies=[t],matrix=[list(r) for r in zip(x,y,z,o)],name=t+' place')
 add('solid.combine',target='P07',tools=[t],operation='cut',name='P07 tapered '+str(a))
def ports():
 for a in [90,135]:
  t=tool(a,-35.4)
  place(a,t)
if __name__=='__main__':
 P07()
 del steps[179:]
 ports()
 Path('port-pair.json').write_text(json.dumps(dict(commands=steps)))
 v=sp.run(['solidcraft-cli','eval','port-pair.json'],capture_output=True,text=True,timeout=210)
 print(v.returncode,v.stderr[-690:],v.stdout[:1100])
