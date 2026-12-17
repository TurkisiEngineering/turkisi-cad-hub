"""Piston and cylinder for the closed clamp. C dimensions in inches, see girdi/spec.md §§1,4."""
from kit import *
from math import sqrt, sin, cos, radians, atan2, pi, tan


# Make the pin centres the two datums instead of rounding C rotation to six decimals.
angle=atan2(3.432-2.44,3.81-.37)
U=(1,0,0)
V=(0,cos(angle),-sin(angle))
W=(0,sin(angle),cos(angle))
OC=(0,2.44,-3.81)
O6=(0,3.432,-.37)
def delta(a,b,k=1):
    return tuple(x+y*k for x,y in zip(a,b))
def C(u=0,v=0,w=0):
    return delta(delta(delta(OC,U,u),V,v),W,w)
def polar(deg):
    a=radians(deg)
    return (cos(a),sin(a)*V[1],sin(a)*V[2])
def hexagon(af):
    r=af/sqrt(3)
    return [(r*cos(pi/6+i*pi/3),r*sin(pi/6+i*pi/3)) for i in range(6)]

def P06():
    """Rod and round end, inclined cuts and through pin hole."""
    b='P06'
    r=.29528
    rr=r/sqrt(2)
    rev(b,'rod-and-ball',O6,W,V,[
        (-5.1732,0),(-5.1732,.1606),(-5.1370,.19685),(-4.3661,.19685),
        (-4.3661,.31496),(-.6839,.31496),(-.6496,r),(.0197,r),(.0197+rr,rr,.0197+r,0)])
    for s,tag in ((1,'right'),(-1,'left')):
        ext(b,'clevis-'+tag,(O6,W,U),[(-.6462,.29528*s),(-.4749,.124*s),(.5,.124*s),(.5,.45*s),(-.6462,.45*s)],-.5,.5,'cut')
    cyl(b,'clevis-pin',delta(O6,U,-.4),U,.188,.8,'cut')

def P07(threads=True):
    b='P07'
    # Tube and four slots in the cylinder's local coordinate frame.
    rear=-4.2126
    head=-.3937
    cyl(b,'barrel',C(w=rear),W,1.04331,head-rear)
    for a in (167,193,10,-10):
        if a>90:
            path=[(.8584,-.128),(.9855,-.128),(.9855,-.1024),(1.2,-.1024),
                  (1.2,.1024),(.9855,.1024),(.9855,.128),(.8584,.128)]
        else:
            x=.9451+sqrt(.0827**2-.06**2)
            path=[(1.2,-.06),(1.2,.06),(x,.06),(.9451-.0827,0,x,-.06)]
        ext(b,'groove-'+str(a%360),(OC,polar(a),polar(a+90)),path,rear-.1,head+.1,'cut')
    x=1.1614
    y=1.04331
    r=.2362
    a=x-r
    d=y-r
    k=r/sqrt(2)
    ext(b,'head-block',(OC,U,V),[(a,-y),(a+k,-d-k,x,-d),(x,d),(a+k,d+k,a,y),
        (-a,y),(-a-k,d+k,-x,d),(-x,-d),(-a-k,-d-k,-a,-y)],head,.5512,'join')
    for a in (90,135):
        ext(b,'flat-'+str(a),(OC,polar(a),polar(a+90)),[(.9843,-.6),(1.3,-.6),(1.3,.6),(.9843,.6)],rear-.1,-3.5827,'cut')
    # Underside flat in global coordinates. Normal defined by the spec. 
    ext(b,'underside',((0,.53511,-7.64494),U,(0,-.007746,-.999970)),
        [(-1.5,-6),(1.5,-6),(1.5,2),(-1.5,2)],-2,0,'cut')
    cyl(b,'rod-bore',C(w=-3.3858),W,.31496,4.1,'cut')

    for s,tag in ((1,'right'),(-1,'left')):
        rev(b,'trunnion-'+tag,OC,(s,0,0),V,[(1.1614,0),(1.1614,.155),(1.5875,.155),(1.6014,.1411),(1.6014,0)],'join')
        ext(b,'socket-'+tag,(OC,V,W),hexagon(.161),*sorted((1.4414*s,1.7*s)),'cut')
    for i,(u,v) in enumerate(((0,-.9055),(.6403,.6403),(-.6403,.6403)),1):
        cyl(b,'counterbore-'+str(i),C(u,v,.3543),W,.1575,.25,'cut')
        cyl(b,'screw-'+str(i),C(u,v,.3543),W,.1378,.5276-.3543,'join')
        ext(b,'socket-'+str(i),(C(u,v),U,V),hexagon(.1575),.4528,.6,'cut')

    rev(b,'plug-port',C(w=.0787),V,U,[(.5602,0),(.6575,.1684),(.7283,.1684),
        (1.0183,.1775),(1.04331,.2025),(1.15,.2025),(1.15,0)],'cut')
    # Pilot drill and rear ports. threads=False is only for an isolated pilot-bore test.
    O=C(w=-3.9173)
    for a in (90,135):
        axis=polar(a)
        f=polar(a-90)
        if threads:
            rad=.176
            path=[(.7204,rad),(1.1,rad)]
        else:
            slope=tan(radians(1.783))
            rad=(.1862+.2107)/2
            z=.9843-(.2207-rad)/(1-slope)
            path=[(.7204,rad-(.9843-.7204)*slope),(z,rad-(.9843-z)*slope),(.9843,.2207),(1.1,.2207)]
        rev(b,'rear-port-'+str(a),O,axis,f,[(.4363,0),(.5118,.1308),(.7204,.1308),*path,(1.1,0)],'cut')
        if threads:
            pt=delta(delta(O,axis,.94),f,rad)
            add("solid.thread",name='P07-npt-'+str(a),faces=[dict(body=b,point=[x*25.4 for x in pt])],
                form="npt",designation="1/8-27 NPT",modeled=True,**{"from":[x*25.4 for x in delta(O,axis,.9843)]})
            rev(b,'countersink-'+str(a),O,axis,f,[(.7636,0),(1.02,.2564),(1.02,0)],'cut')

