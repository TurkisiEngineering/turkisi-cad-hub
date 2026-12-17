"""SolidCraft MCP command builder. Dimensions in inches, converted once."""
from math import *
steps=[]
def add(command,**params):steps.append(dict(command=command,params=params))
def mm(t):return round(25.4*t,10) if not isinstance(t,str) else t
def pt(p):return [mm(x) for x in p]
def args(b,label,op):
 return dict(name=b+' '+label,operation=op,**({'body_name':b} if op=='new' else {'targets':b if type(b)==list else [b]}))
def cyl(b,label,base3,axis3,r,h,op='new'):
 add('solid.cylinder',base=pt(base3),axis=axis3,radius=mm(r),height=mm(h),**args(b,label,op))
def sk(b,label,frame,profile,lo):
 name=b+' '+label+' profil'
 if isinstance(frame,str):
  plane={'ZY':'YZ'}.get(frame,frame)
  def cv(p):return pt([p[1],p[0]] if frame=='ZY' else [p[0],-p[1]] if frame=='XZ' else p)
 else:
  o,x,y=frame
  plane=dict(origin=pt(o),x_dir=x,y_dir=y)
  cv=pt
 add('sketch.create',name=name,plane=plane,offset=mm(lo))
 p=cv(profile[0]);start=p
 ids=[];nl=na=0
 for q in list(profile[1:])+[profile[0]]:
  end=cv(q[-2:])
  if p==end:continue
  if len(q)==4:
   na+=1;ids.append('a'+str(na))
   add('sketch.arc.three_point',start=p,through=cv(q[:2]),end=end,connect=False)
  else:
   nl+=1;ids.append('l'+str(nl))
   add('sketch.line',points=[p,end],infer=False,connect=False)
  p=end
 add('sketch.constraint.fix',entities=ids,fixed=True)
 add('sketch.solve')
 add('sketch.finish')
 return name
def ext(b,label,frame,profile,lo,hi,op='new'):
 name=sk(b,label,frame,profile,lo)
 add('solid.extrude',sketch=name,distance=mm(hi-lo),**args(b,label,op))
def rev(b,label,origin3,axis3,radial3,profile,op='new'):
 name=sk(b,label,(origin3,axis3,radial3),profile,0)
 add('solid.revolve',sketch=name,axis='x',angle='360 deg',**args(b,label,op))
def arc(a,c,b):
 v=atan2(a[1]-c[1],a[0]-c[0]);w=atan2(b[1]-c[1],b[0]-c[0])
 t=v+remainder(w-v,2*pi)/2;r=(dist(a,c)+dist(b,c))/2
 return (c[0]+r*cos(t),c[1]+r*sin(t),*b)
