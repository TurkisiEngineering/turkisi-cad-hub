"""KIZILİZ R2. İki eş eksenli rotor ve 120° üçlü kumanda tablası. Uzunluklar mm."""
from math import sin,cos,pi,hypot,atan2,degrees,radians
import numpy as np
from scipy.optimize import brentq
HUBS=(489.,565.)
X=13.5; L=8.; R=hypot(X,L); S=20.; H=11.9
def build(m):
    m.sys='drone'
    def c(g,n,t,r,ri,z0,z1,x=0.,y=0.):
        m.cyl(g,n,t,(x,y,z0),(x,y,z1),r,ri)
    c('UAV','Durağan iç boru','carbon',4,2.9,455,607)
    for idx,z in enumerate(HUBS):
        sign=1-2*idx; rotor='R'+str(idx+1)
        h='ROT'+str(idx+1); ring=rotor+'S'; top=rotor+'T'
        def hoop(g,n,t,r,ri,z0,z1):c(g,n,t,r,ri,z+z0,z+z1)
        hoop('UAV','Tahrik ve servo dayanağı','carbon',23.4,4,-33,-31.6)
        hoop('UAV','Motor stator yerleşimi','black',11.5,4,-31.6,-21)
        hoop(h,'Çan tahrik zarfı','copper',12.6,11.65,-31.6,-20)
        hoop(h,'Çan omzu','alu',12.6,6.8,-20,-19)
        hoop(h,'Tahrik kovanı','ti',6.8,5.5,-20,-3.1)
        hoop(h,'Ana yatak','steel',5.5,4,-20,-17.5)
        hoop(h,'Üst yatak','steel',5.5,4,-5.6,-3.1)
        hoop(h,'Kanat taşıyıcı','alu',9.2,4.25,-3.1,3.2)
        hoop(h,'Kapak halkası','black',5.25,4.25,3.2,4.9)
        hoop(top,'Döner tabla','alu',17.1,9.3,-15.2,-12.8)
        hoop(top,'Tabla yatak izi','steel',18.3,17.1,-14.95,-13.05)
        hoop(ring,'Kumanda tablası','copper',22.6,18.3,-15.2,-12.8)
        m.joint(h,'UAV',(0,0,z),(0,0,1),-3600,3600)
        m.joint(ring,'UAV',(0,0,z-14),(0,0,1),-.8,.8,'slider')
        m.joint(top,ring,(0,0,z-14),(0,0,1),-3600,3600)
        # 3 × 120° sabit tabla destekleri, bir dış dönme kılavuzu.
        for j in range(3):
            p=j*2*pi/3;x=S*cos(p);y=S*sin(p);q=rotor+'P'+str(j)
            m.joint(q,'UAV',(x,y,z-20),(0,0,1),-.8,.8,'slider')
            m.box('UAV','Lineer servo zarfı','black',(x,y,z-26.3),(5.,7.,10.6),(0,0,degrees(p)))
            c('UAV','Kılavuz kovanı','gold',2.2,1,z-21,z-19,x,y)
            c(q,'Servo pistonu','steel',.95,0,z-20.18,z-17.1,x,y)
            c(q,'Küresel uç zarfı','ti',1.7,0,z-17.1,z-15.2,x,y)
        # Dönmeyi kesen radyal çatal, her iki yanda kayma payı.
        m.box(ring,'Çatal dili','ti',(-23.95,0,z-14),(2.7,1.6,1.6))
        for sy in (-1,1):
            m.box('UAV','Çatal kolu','alu',(-24.45,sy*1.55,z-22.5),(1.8,1,19))
        m.box('UAV','Çatal mesnedi','alu',(-24.8,0,z-32.5),(2.8,4.1,1.))
        for a in (1,-1):
            g=rotor+('A' if a==1 else 'B')
            m.joint(g,h,(a*X,0,z),(a*sign,0,0),-3,3)
            def spindle(gr,n,mat,x1,x2,r,ri=0.):
                m.cyl(gr,n,mat,(a*x1,0,z),(a*x2,0,z),r,ri)
            spindle(g,'Hatve mili','ti',10,25.5,1.8,.85)
            spindle(g,'Kol burcu','alu',12.5,14.5,2.5,1.8)
            spindle(h,'Çiftli yatak yuvası','alu',16.,25.,3.2,2.7)
            for b in (16.,22.5):spindle(h,'Kök rulmanı','steel',b,b+2.5,2.7,1.8)
            m.box(h,'Göbek omzu','alu',(a*14.85,0,z+4.1),(18.9,4.4,1.8))
            m.box(g,'Pala bağlantı tutucusu','carbon',(a*32.75,0,z),(14.5,9,5.6))
            for b in (29.,36.):
                c(g,'Sıkma cıvatası başı','ti',1.9,0,z+2.8,z+4,a*b,0)
                c(g,'Emniyet somunu','steel',1.75,0,z-4,z-2.8,a*b,0)
            y=a*sign
            m.box(g,'Hatve kolu','copper',(a*X,y*5.75,z),(2.,6.5,1.8))
            c(g,'Mafsal gözü','ti',1.05,0,z-2.5,z-.9,a*X,y*L)
            c(top,'Hareket çubuğu','carbon',.65,0,z-11,z-2.61,a*X,y*L)
            c(top,'Alt mafsal','ti',1.05,0,z-12.8,z-11,a*X,y*L)
def pose(q,sign,az):
    c,a,b=np.radians(q); gamma=atan2(sign*L,X)
    def dz(r,phi):return L*(sin(c)+r/R*cos(c)*(a*cos(phi-gamma)+b*sin(phi-gamma)))
    servo=np.array([dz(S,2*j*pi/3) for j in range(3)])
    commands=[];angles=[]
    for t in [az,az+pi]:
        commands.append(c+a*cos(t)+b*sin(t))
        shift=dz(R,t+gamma)
        def residual(k):return (H+L*sin(k)-shift)**2+(L*(1-cos(k)))**2-H**2
        angles.append(brentq(residual,-.15,.15))
    return np.degrees(commands),np.degrees(angles),servo

def command(angle,spin):
    """Kolektif derece, alt rotor azimutu derece. Doğrusal kızaklar mm."""
    assert abs(angle)<=3 and abs(spin)<=3600
    q={}
    for i in (1,2):
        pre='R'+str(i)
        q['ROT'+str(i)]=q[pre+'T']=spin*(3-2*i)
        q[pre+'A']=q[pre+'B']=angle
        for suffix in ('S','P0','P1','P2'):
            q[pre+suffix]=L*sin(radians(angle))
    return q

def verify():
    """Mafsal açıklarını nötr ve iki sınır duruşunda BRep ile örnekler."""
    from model import Model
    import drone
    from pose import K
    from kernel import shape,loc,BRepCheck_Analyzer,GProp_GProps,BRepGProp
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
    from OCP.BRepBndLib import BRepBndLib
    from OCP.Bnd import Bnd_Box
    m=Model();m.sys='drone';drone.build(m)
    k=K.__new__(K)
    k.j=m.joints
    k.groups=list(dict.fromkeys(p['group'] for p in m.parts))
    sh={id:shape(s) for id,s in m.shapes.items()}
    assert all(BRepCheck_Analyzer(v).IsValid() for v in sh.values())
    print('Geometri',len(sh),'Katı',len(m.parts),'Mafsal',len(m.joints),flush=True)
    for collective,spin in [(0,0),(-3,23),(3,86),(1.5,167)]:
        poseNow=k.pose(command(collective,spin))
        parts=[]
        for part in m.parts:
            group=part['group'];T=poseNow[group].copy();T[:3,3]*=1000
            solid=sh[part['id']].Moved(loc(T@part['T']))
            box=Bnd_Box();BRepBndLib.AddOptimal_s(solid,box,False,False)
            bb=np.array([box.CornerMin().X(),box.CornerMin().Y(),box.CornerMin().Z(),
                         box.CornerMax().X(),box.CornerMax().Y(),box.CornerMax().Z()])
            parts.append((bb[:3],bb[3:],solid,group,part['name']))
        hits=[];tested=0
        for j,(u,v,s,g,n) in enumerate(parts):
            for a,b,o,h,p in parts[:j]:
                if collective and g==h:continue
                if min(np.minimum(v,b)-np.maximum(u,a))<1.e-6:continue
                com=BRepAlgoAPI_Common(s,o)
                assert com.IsDone(),(n,p)
                gp=GProp_GProps();BRepGProp.VolumeProperties_s(com.Shape(),gp)
                tested+=1
                if gp.Mass()>1.e-4:hits.append((g,n,h,p,round(gp.Mass(),5)))
        print('Kolektif',collective,'azimut',spin,'çift',tested,'kesişim',len(hits),hits[:15],flush=True)
    for i in (1,-1):
        res=[pose((2,.76,.5),i,i*radians(t)) for t in range(361)]
        print('Rotor',i,'maks hata',max(np.max(abs(t-a)) for t,a,s in res),'piston',res[0][2],flush=True)
if __name__=='__main__':verify()
