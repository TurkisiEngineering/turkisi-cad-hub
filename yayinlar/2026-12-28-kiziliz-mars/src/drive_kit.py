"""D30 hacim itirazı üzerine alternatif R2E motor ve servo yerleşimi."""
from kernel import *
from pose import K
import drone,hub
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepBndLib import BRepBndLib
from OCP.Bnd import Bnd_Box
from OCP.TopAbs import TopAbs_SOLID
from OCP.STEPControl import STEPControl_Reader
from math import sin,cos,pi
def refit(m):
    remove={'Tahrik ve servo dayanağı','Motor stator yerleşimi','Çan tahrik zarfı','Çan omzu','Lineer servo zarfı','Kılavuz kovanı','Servo pistonu','Çatal kolu','Çatal mesnedi'}
    m.parts[:]=[p for p in m.parts if p['name'] not in remove]
    U='UAV'
    for i,z in enumerate([489,565],1):
        h='ROT'+str(i)
        def cyl(g,n,mat,a,b,ro,ri=0,x=0,y=0):
            m.cyl(g,n,mat,(x,y,z+a),(x,y,z+b),ro,ri)
        cyl(U,'Radyal taşıyıcı','carbon',-33,-31.6,56,4)
        cyl(U,'Dış rotorlu motor statoru','black',-31.6,-20.4,27.8,4)
        cyl(h,'Motor çanı','copper',-31.2,-20,30,28.1)
        cyl(h,'Çan kapağı','ti',-20,-19,30,6.8)
        for j in range(3):
            a=j*2*pi/3;x=cos(a);y=sin(a);p='R%dP%d'%(i,j)
            def box(g,n,mat,r,v,w,u,depth,height):
                m.box(g,n,mat,(r*x-v*y,r*y+v*x,z+w),(u,depth,height),(0,0,120*j))
            box(U,'Servo kutusu','black',43,0,-26.1,20,24,11)
            cyl(U,'Kovan','gold',-20.6,-19.35,3.3,1.6,43*x,43*y)
            cyl(p,'İtici','steel',-20.1,-18.35,1.5,0,43*x,43*y)
            box(p,'Radyal köprü','alu',31.5,0,-17.725,26.4,4,1.25)
            for off in (-1,1):
                cyl(U,'Servis vidası','steel',-20.6,-19.4,1.35,0,43*x-off*9*y,43*y+off*9*x)
        m.box(U,'Çatal mesnedi','alu',(-34,0,z-23.8),(4,6,15.6))
        for side in (-1,1):
            m.box(U,'Çatal kolu','alu',(-29.5,side*1.55,z-14.25),(13,1,3.5))
def inspect():
    m=Model();m.sys='drone';drone.build(m);refit(m)
    k=K.__new__(K);k.j=m.joints;k.groups=list(dict.fromkeys(p['group'] for p in m.parts))
    ss={p['id']:shape(m.shapes[p['id']]) for p in m.parts}
    assert all(BRepCheck_Analyzer(s).IsValid() for s in ss.values())
    tests=[]
    for pitch,az in [(0,0),(-3,23),(3,86),(1.5,167),(-3,90),(3,0),(-3,0)]:
        poses=k.pose(hub.command(pitch,az));combo=[];tested=0;hits=[]
        for p in m.parts:
            g=p['group'];T=poses[g].copy();T[:3,3]*=1000
            solid=ss[p['id']].Moved(loc(T@p['T']))
            b=Bnd_Box();BRepBndLib.AddOptimal_s(solid,b,False,False)
            q=np.array([b.CornerMin().X(),b.CornerMin().Y(),b.CornerMin().Z(),b.CornerMax().X(),b.CornerMax().Y(),b.CornerMax().Z()])
            for w,r,h,n in combo:
                if pitch and g==h:continue
                if np.min(np.minimum(q[3:],w[3:])-np.maximum(q[:3],w[:3]))<1e-6:continue
                c=BRepAlgoAPI_Common(solid,r);assert c.IsDone()
                gp=GProp_GProps();BRepGProp.VolumeProperties_s(c.Shape(),gp);tested+=1
                if gp.Mass()>.0001:hits.append([p['name'],n,g,h,round(gp.Mass(),6)])
            combo.append((q,solid,g,p['name']))
        tests.append(dict(deg=pitch,azimuth=az,checks=tested,hits=hits))
        print(pitch,az,tested,len(hits),hits[:6],flush=True)
    assert not any(t['hits'] for t in tests)
    out=CAD/'variant'/'ONCU_R2E.step'
    asm(m.parts,ss,out,'ONCU R2E')
    r=STEPControl_Reader();assert r.ReadFile(str(out))==IFSelect_RetDone;r.TransferRoots()
    it=TopExp_Explorer(r.OneShape(),TopAbs_SOLID);n=0
    while it.More():
        assert BRepCheck_Analyzer(it.Current()).IsValid()
        n+=1;it.Next()
    assert n==len(m.parts)
    vols=defaultdict(float)
    for p in m.parts:
        v=GProp_GProps();BRepGProp.VolumeProperties_s(ss[p['id']],v)
        vols[p['name']]+=v.Mass()/1000
    motor=sum(vols[n] for n in ['Dış rotorlu motor statoru','Motor çanı','Çan kapağı'])
    servo=vols['Servo kutusu']
    result=dict(motor_pair_cm3=motor,servo_six_cm3=servo,motor_gcc=260/motor,servo_gcc=90/servo,solids=n,tests=tests)
    print(n,motor,servo,260/motor,90/servo)
    (ROOT/'kontrol/drive_kit.json').write_text(json.dumps(result,indent=2))
    from render import Renderer,model_buf,Image
    k.mesh={id:mesh(s) for id,s in ss.items()};k.d={'parts':m.parts}
    r=Renderer(k,2800,1575,3072)
    im=r.render(k.pose(hub.command(2.5,-21)),[.153,-.198,.551],[0,0,.474],24,span=.21)
    im.save(ROOT/'gorsel/R2E.png');im.resize((800,450)).save(ROOT/'kontrol/R2E.jpg',quality=94)
if __name__=='__main__':inspect()

