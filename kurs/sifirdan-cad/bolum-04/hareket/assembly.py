from bridge import *
from kin import *
parts={'P01':'01 Taban','P02':'02 Tasiyici','P03':'03 Catal','P04':'04 Baglanti','P05':'05 Yan kollar','P06':'06 Piston mili','P07':'07 Silindir','H1':'08 Baski vidasi','H2-a':'09 Ust rondela','H2-b':'10 Alt rondela','H3-a':'11 Ust somun','H3-b':'12 Alt somun','H4':'13 Tapa'}
def point(z):return [0,z.imag*25.4,z.real*25.4]
axis=[-1,0,0]
W=[0,((C0-T)/abs(C0-T)).imag,((C0-T)/abs(C0-T)).real]
def command(command,**params):return dict(command=command,params=params)
def components():
 return [command('component.create',parent='root',name=name,activate=False,grounded=k=='P01') for k,name in parts.items()]+[command('component.move_bodies',bodies=[k],component=name) for k,name in parts.items()]
def joint(label,a,b,p,kind='revolute',z=axis,lim=None):
 attr=dict(name=label,type=kind,a=parts[a],b=parts[b],at=dict(occurrence=parts[a],point=point(p),z=z))
 if lim:attr['limits']=[lim]
 return command('joint.as_built',**attr)
def rigids():
 return [joint('G'+str(i)+' '+parts[b][3:],a,b,p,'rigid') for i,(a,b,p) in enumerate([('P01','P02',complex(-.38,.122)),('P07','H4',complex(-4.02346,3.464256)),('P03','H2-a',complex(3.21,2.5755)),('P03','H2-b',complex(3.21,1.7885)),('H2-a','H3-a',complex(3.21,2.6685)),('H2-b','H3-b',complex(3.21,1.6955)),('H3-b','H1',complex(3.21,1.4755))],1)]
drive='J1 Yan kol'
def hinges():
 return [joint(drive,'P02','P05',D,lim=[0,driver(95)]),joint('J2 Catal','P02','P03',A),joint('J3 Sanal pim','P03','P04',B0),joint('J4 Muylu','P01','P07',T),joint('J5 Mil','P07','P06',T,'slider',W),joint('J6 Ust pim','P05','P04',C0),joint('J7 Mil ucu','P05','P06',C0)]
def call(c,t,**kw):
 err,v=c.tool(t,kw)
 while err and 'still running' in v:err,v=c.tool('pending',{})
 if err:raise ValueError(v[:920])
 try:return json.JSONDecoder().raw_decode(v.strip())[0]
 except:return v
def cmd(c,id,**params):return call(c,'call_command',id=id,params=params)
def batch(c,steps):
 v=call(c,'batch',commands=steps,verbose=False)
 if not isinstance(v,dict) or not v.get('ok') or v.get('failing'):raise ValueError(str(v)[:1050])
 return v
def log(s,data):Path(s+'.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
def setup(c,p='test'):
 h=hinges()
 for i,items in enumerate([components(),rigids()+h[:5],h[5:6],h[6:]]):
  print('stage',i,flush=True)
  response=batch(c,items)
  j=cmd(c,'joint.list');m=call(c,'measure',summary=True)
  print(m['body_count'],m['total'],j['fixed'],str(j['conflicts'])[:200],str(j['dof'])[:230],flush=True)
  log(p+str(i),[items,response,m,j])
  if j['conflicts'] or m['body_count']!=13 or not all(x['closed'] for x in m['bodies']):raise ValueError('stage failed')
def test():
 c=SC('--headless','--in',str(base/'girdi/mengene-r2.sc'))
 try:
  print('init',flush=True);setup(c)
  print(cmd(c,'file.save_as',path=str(base/'pilot.sc'),overwrite=True))
  for a in [10,30,45,driver(95),30,0]:
   print(str(cmd(c,'joint.drive',joint=drive,value=a))[:360])
   print([q['values'][0]['value'] for q in cmd(c,'joint.list')['joints'] if q['values']])
 finally:c.close()
if __name__=='__main__':test()
