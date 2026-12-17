"""SolidCraft construction for spec §4–5, D50–D90 + D98 (inch inputs).
Stage plan: compare each completed body against the explicit D rows,
including screw 5103.2, saddles 1053, nuts 689.3, plug 486.9 mm³.
"""
from kit import *
from math import atan2,cos,sin,sqrt,radians,tan,hypot,pi
_U=(1,0,0)
_Y=(0,1,0)
_z=3.21
_af=.56
def _hex(af,z=0):
    a,r=af/2,af/sqrt(3)
    return [(0,z+r),(-a,z+r/2),(-a,z-r/2),(0,z-r),(a,z-r/2),(a,z+r/2)]

def H1():
    y=1.2255
    ext('H1','hex-head','XZ',_hex(_af,_z),y,y+.25)
    cyl('H1','shank',(0,y+.25,_z),_Y,.1875,2.75,'join')
    add('solid.thread',name='H1-unc-3-8-16',designation='3/8-16 UNC',hand='right',
        face=[.1875*25.4,4.0*25.4,_z*25.4],modeled=True,tip='start',chamfer_depth=.0469*25.4,**{'from':[0,4.2255*25.4,_z*25.4]})

def _mid(a,c,b):
    u,v=a[0]-c[0],a[1]-c[1]
    i,j=b[0]-c[0],b[1]-c[1]
    r=(hypot(u,v)+hypot(i,j))/2
    t=atan2(v,u)+atan2(u*j-i*v,u*i+v*j)/2
    return c[0]+r*cos(t),c[1]+r*sin(t)

def _saddle(b,y,sign):
    a=(.375,0);p=(.4688,-.095);q=(.4688,-.002);d=(.375,.093)
    m=_mid(a,(.4713,.0013),p);n=_mid(q,(.3628,-.0128),d)
    def pnt(p,k=1):return (p[0]*k,y+sign*p[1])
    prof=[pnt(a,-1),pnt(a),pnt(m)+pnt(p),pnt(q),pnt(n)+pnt(d),
          pnt(d,-1),pnt(n,-1)+pnt(q,-1),pnt(p,-1),pnt(m,-1)+pnt(a,-1)]
    ext(b,'saddle-lips','XY',prof,_z-.6,_z+.6)
    cyl(b,'trim',(0,y-.15,_z),_Y,.5,.30,'intersect')
    cyl(b,'bore',(0,y-.15,_z),_Y,.2055,.30,'cut')

def H2a():_saddle('H2-a',2.5755,1)
def H2b():_saddle('H2-b',1.7885,-1)

def _nut(b,y):
    h=.22
    t=.06/tan(radians(75))
    ext(b,'hex-body','XZ',_hex(_af,_z),y,y+h)
    profile=[(0,.1875),(0,.28),(t,.34),(h-t,.34),(h,.28),(h,.1875),
             (h-.0339,.1536),(.0339,.1536)]
    rev(b,'chamfers-and-bore',(0,y,_z),_Y,_U,profile,'intersect')

def H3a():_nut('H3-a',2.6685)
def H3b():_nut('H3-b',1.4755)

def H4():
    c,s=3.81-.37,3.432-2.44
    c,s=c/hypot(c,s),s/hypot(c,s)
    o=(0,2.44+c*1.04331+s*.0787,-3.81-s*1.04331+c*.0787)
    w=(0,c,-s);v=(0,-s,-c)
    profile=[(0,0),(0,.2053),(-.026,.2045),(-.026,.1744),
             (-.0445,.2039),(-.0634,.1726),(-.0823,.2027),(-.1012,.1714),
             (-.1201,.2016),(-.1390,.1703),(-.1579,.2004),(-.1768,.1691),
             (-.1957,.1992),(-.2146,.1679),(-.2335,.1980),(-.2524,.1667),
             (-.2713,.1969),(-.2901,.1656),(-.2901,0)]
    rev('H4','seven-ridges',o,w,_U,profile)
    ext('H4','socket',(o,_U,v),_hex(.1875),-.0725,.01,'cut')


