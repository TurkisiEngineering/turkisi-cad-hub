"""SARMAL B. Units mm. Global Z upright. Local y runs from the shoulder to the cap."""
import cadquery as cq, json, math, time, os, sys
from pathlib import Path
from collections import defaultdict
import drive
root=Path(__file__).resolve().parents[1]
out=root/'03_STEP'; check=root/'09_Kontrol'; mesh=root/'08_Kod'/'mesh';mesh.mkdir(exist_ok=True)
V=cq.Vector; C=cq.Solid.makeCylinder; B=cq.Solid.makeBox
teal,ink,bronze,metal,black='#467875','#173D42','#DB9057','#D9DFD9','#263439'
ivory,terra,gold,tan='#F1E3CC','#C35A39','#F6BB51','#D5B792'
parts={}; groups=defaultdict(list)
def add(n,s,col=metal,g='frame'):
    if isinstance(s,cq.Workplane):s=s.val()
    assert n not in parts,n
    if len(s.Solids())!=1 or not s.isValid():raise ValueError((n,len(s.Solids())))
    parts[n]=(s,col,g);groups[g].append(n)
def block(x,y,z,w,d,h,r=0,all=False):
    obj=cq.Workplane().box(w,d,h)
    if r:obj=obj.edges() .fillet(r) if all else obj.edges('|Z').fillet(r)
    return obj.val().translate((x,y,z))
def cy(x,y,z,r,h):return C(r,h,(x,y,z),(0,1,0))
def cz(x,y,z,r,h):return C(r,h,(x,y,z))
def arc(x,y,r,a,b):
    # Sweep along circular arc, angle CCW from +X
    e=cq.Edge.makeCircle(r,(x,y,0),(0,0,1),a,b)
    return cq.Workplane(cq.Plane(origin=e.startPoint(),normal=e.tangentAt(0))).circle(.5).sweep(cq.Wire.assembleEdges([e])).val()
def hoop(x,y,ri,ro,z,d):return cz(x,y,z,ro,d).cut(cz(x,y,z-1,ri,d+2))
def wheels():
    profile=[(4,-4),(20.5,-4),(20.5,-2),(19,-2),(17.5,-.6),(17.5,.6),(19,2),(20.5,2),(20.5,4),(4,4)]
    rim=cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val()
    for a in range(0,360,60):
        t=math.radians(a);rim=rim.cut(cz(11*math.cos(t),11*math.sin(t),-5,3.5,10))
    for j,(x,y) in enumerate([(235,-18),(-235,-18),(36,-54),(-36,-54),(0,-82)]):
        n='P'+str(j); g='float' if j==4 else 'rollers'
        add(n+'_rim',rim.translate((x,y,0)),bronze,g)
        add(n+'_bush',hoop(x,y,3.05,4,-4,8),black,g)
        if j<4:
            add(n+'_pivot',cz(x,y,-126,3,132),metal,g)
            add(n+'_column',hoop(x,y,3.1,8,-122,117.5),ink,g)
            add(n+'_head',cz(x,y,6,5,3),black,g)
        else:
            add(n+'_pivot',cz(x,y,-9,3,18),metal,g)
            for f in [-1,1]:
                cheek=block(0,y-9,f*6.5,16,38,3,4).cut(cz(x,y,-12,3.1,24)).cut(cz(0,y-24,-12,2,24))
                add(n+'_fork'+str(f),cheek,teal,g)
            add(n+'_cross',cz(0,y-24,-8,2,16).cut(cy(0,y-28,0,.6,10)),metal,g)
    # guide the floating fork by the extended pin in the upper channel
    add('P4_follower',cz(0,-82,9,3,7),metal,'float')
    slot=block(0,-99,14,6.6,40.6,8,3.2)
    rail=block(0,-99,14,64,62,4,4).cut(slot)
    for x in [-26,26]:
        rail=rail.cut(cz(x,-122,10,2.1,10))
        add('P4_standoff'+str(x),hoop(x,-122,2.1,4,-122,134),ink,'rollers')
        add('P4_stud'+str(x),cz(x,-122,-126,2,144),metal,'rollers')
    add('P4_rail',rail,teal,'rollers')
    for f in [-1,1]:
        x=f*1.;lab='R' if f==1 else 'L'
        add('T_'+lab+'1',cy(253*f,-18,0,.5,466),gold,'line')
        add('T_'+lab+'2',arc(235*f,-18,18,270 if f==1 else 180,360 if f==1 else 270),gold,'line')
        add('T_'+lab+'3',C(.5,199,(36*f,-36,0),(f,0,0)),gold,'line')
        add('T_'+lab+'4',arc(36*f,-54,18,90 if f==1 else 0,180 if f==1 else 90),gold,'line')
        add('T_'+lab+'5',cy(18*f,-82,0,.5,28),gold,'line')
        # radially split disconnect sleeve and branch stop. Inboard face 34 from fixed guide.
        add('T_'+lab+'collar',C(4,12,(128*f,-36,0),(f,0,0)).cut(C(.6,14,(127*f,-36,0),(f,0,0))),terra,'line')
        stop=block(90*f,-36,-56,8,18,132,2).cut(C(1.8,10,(85*f,-36,0),(f,0,0)))
        add('P_stop_'+lab,stop,teal,'rollers')
    add('T_middle',arc(0,-82,18,180,360),gold,'line')
    add('T_in',cy(0,-168,0,.5,62),gold,'line')
    add('T_wrap',arc(-15,-168,15,270,360),gold,'line')
    add('T_tail',cy(-15,-183,0,.5,4.25).cut(parts['T_wrap'][0]),gold,'line')
def arms():
    for f,lab in [(1,'R'),(-1,'L')]:
        g='arm'+lab;x=f*275;u=f*253
        guide=cy(x,-2,0,31,4).cut(cy(u,-3,0,3,6)).cut(block(x,0,0,.4,6,24.2))
        for i in [-11,11]:
            for j in [-15,15]:guide=guide.cut(cy(x+i,-3,j,5,6))
        for i in range(13):
            y=10+36*i
            add('A'+lab+'_disc%02d'%i,guide.translate((0,y,0)),[teal,ink,bronze][min(i//4,2)],g)
            add('A'+lab+'_eye%02d'%i,cy(u,y-2,0,3,4).cut(cy(u,y-3,0,1.5,6)),ivory,g)
        add('A'+lab+'_blade',block(x,226,0,.3,436,24),metal,g)
        # shoulder socket and open access pin seat
        flange=cy(x,6,0,46,2).cut(cy(u,5,0,3,4))
        for t in [45,135,225,315]:
            c=math.cos(math.radians(t));s=math.sin(math.radians(t));xx=x+39*c;zz=39*s
            flange=flange.cut(cy(xx,5,zz,2.25,5))
            add('A'+lab+'_snap'+str(t),cy(xx,1,zz,2,7).fuse(cy(xx,8,zz,3.5,1.8)),bronze,g)
        add('A'+lab+'_mount',flange,teal,g)
        # soft hood with opening to withdrawal tab; idealised detachable terminal
        peg=cz(u,448,-6,2.5,12).cut(cy(u,444,0,.6,8))
        add('A'+lab+'_tip',peg,metal,g)
        fork=block(u,449,0,12,10,18,2).cut(block(u,449,0,16,14,12)).Solids()
        for j,ear in enumerate(fork):add('A'+lab+'_ear'+str(j),ear.cut(cz(u,448,-12,2.6,24)),teal,g)
        add('A'+lab+'_tab',cz(u,448,6,2.4,41),terra,g)
        cap=cy(x,442,0,47.8,48)
        cap=cq.Workplane(obj=cap).faces('>Y').edges().fillet(41).val().cut(cy(x,441,0,31.5,15)).cut(cz(u,448,0,3,53))
        add('A'+lab+'_cap',cap,terra,'pads')
        add('A'+lab+'_grip',block(u,448,50,13,10,6,2.7,True),terra,'pads')
def chassis():
    floor=block(0,-105,-124,664,214,4,32).cut(cz(-15,-168,-128,27,8))
    for x,y,r in [(i*235,-18,3.2) for i in [-1,1]]+[(i*36,-54,3.2) for i in [-1,1]]+[(i*26,-122,2.2) for i in [-1,1]]+[(-15+i,-168+j,2.25) for i in [-28,28] for j in [-22,22]]:
        floor=floor.cut(cz(x,y,-128,r,8))
    add('F01_tray',floor,metal)
    wall=block(0,-104.5,-62,680,221,288,39).cut(block(0,-105,-62,670,214,294,34))
    for f in [-1,1]:
        wall=wall.cut(cy(253*f,0,0,3,10)).cut(cz(235*f,-18,-6,21.7,12))
        for a in [45,135,225,315]:
            t=math.radians(a); wall=wall.cut(cy(275*f+39*math.cos(t),0,39*math.sin(t),2.25,10))
        for y in [-150,-54]:
            add('F02_lug'+str(f)+'_'+str(y),block(321*f,y,-133,28,40,14,3),ink)
    add('F03_wall',wall,teal)
    add('F04_lid',block(0,-104.5,86,680,221,8,39),ivory,'lid')
    add('F05_base',block(0,-104.5,-210,680,221,8,39),ink)
    for x in [-266,266]:
        for y in [-171,-42]:add('F06_foot'+str(x)+'_'+str(y),cz(x,y,-224,20,10),black)
    add('F07_cushion',block(0,20.5,-42,394,29,228,14,True),ivory,'pads')
    for f in [-1,1]:
        add('F08_tab'+str(f),block(275*f,13,-82,44,14,40,6,True),terra,'pads')
        add('F09_key'+str(f),cz(268*f,-70,90,25,6),ink,'lid')
        add('F10_cap'+str(f),cz(268*f,-70,96,17,5),terra,'lid')
    add('F11_light',block(0,-64,91,115,7,2,3),bronze,'lid')
def export():
    assembly=cq.Assembly(name='SARMAL_B')
    data=[]
    for g,ns in groups.items():
        sub=cq.Assembly(name=g)
        for n in ns:
            s,col,_=parts[n];b=s.BoundingBox()
            data.append(dict(name=n,group=g,color=col,box=[round(getattr(b,k),5) for k in ['xmin','ymin','zmin','xmax','ymax','zmax']],v=round(s.Volume(),6)))
            sub.add(s,name=n,color=cq.Color(col))
            s.exportStl(str(mesh/(n+'.stl')),tolerance=.12,angularTolerance=.14,relative=False,parallel=False)
        assembly.add(sub)
        if g!='fold':sub.export(str(out/(g+'.step')))
        print(g,len(ns),flush=True)
    (check/'parts.json').write_text(json.dumps(data,indent=1))
    assembly.export(str(out/'SARMAL_B.step'))
    for n in ['AR_disc01','AR_blade','P0_rim','F01_tray','D33_drum','P4_rail']:
        cq.exporters.export(parts[n][0],str(out/(n+'.step')))
if __name__=='__main__':
    for func in [wheels,arms,chassis,lambda:drive.build(add)]:
        func(); print(func.__name__,len(parts),flush=True)
    for i,s in enumerate(cq.importers.importStep(str(out/'Koruk.step')).solids().vals()):
        add('K%02d'%i,s,ivory,'fold')
    export()
    print('OK',len(parts),flush=True)
