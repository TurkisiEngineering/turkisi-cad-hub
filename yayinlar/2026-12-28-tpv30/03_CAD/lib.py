"""TPV30 geometry register. Coordinates in mm. Store placements in world frame."""
from pathlib import Path
import cadquery as cq, math
from math import cos,sin,pi,radians
P=Path(__file__).resolve().parents[1]
items=[]
palette=dict(white='#E7ECE9',dark='#20323F',black='#101A22',teal='#00A696',steel='#96A5AD',silver='#D5DBDF',blue='#285779',orange='#F29532',red='#DF392C',brass='#BE874C',rubber='#2B3035',glass='#4C7687',yellow='#FFD53C')
def add(code,label,s,group,col='steel',mat='C45',method='Talaşlı imalat',mount='-',buy=False):
 if isinstance(s,cq.Workplane): s=s.val()
 assert isinstance(s,cq.Shape),code
 assert code.isascii() and all(c.isalnum() or c=='_' for c in code),code
 assert all(i['id']!=code for i in items),code
 items.append(dict(id=code,name=label,shape=s,group=group,color=palette.get(col,col),material=mat,process=method,interface=mount,buy=buy))
 return s
def box(x,y,z,dx,dy,dz,r=0,edges='|Z'):
 w=cq.Workplane('XY',origin=(x,y,z)).box(dx,dy,dz,centered=False)
 return (w.edges(edges).fillet(r) if r else w).val()
def cyl(x,y,z,r,L,ax='X'):
 return cq.Solid.makeCylinder(r,L,(x,y,z),{'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax])
def ring(x,y,z,ro,ri,L,ax='X'):
 return cyl(x,y,z,ro,L,ax).cut(cyl(x,y,z,ri,L,ax))
def compound(shapes):
 return cq.Compound.makeCompound(list(shapes))
def positions(n,r,deg=0):
 return [(r*cos(radians(deg)+2*pi*i/n),r*sin(radians(deg)+2*pi*i/n)) for i in range(n)]
