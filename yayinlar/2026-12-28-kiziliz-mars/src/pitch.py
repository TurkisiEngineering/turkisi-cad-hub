"""D19 · İki bağımsız kumanda tablası. Ana montajdan ayrı tasarım seçeneği."""
from math import sin, cos, pi, hypot, atan2, radians, degrees
from kernel import *
from OCP.STEPControl import STEPControl_Reader
from OCP.TopAbs import TopAbs_SOLID
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from scipy.optimize import brentq
V=CAD/'variant'
V.mkdir(exist_ok=True)
HUBS=(489.,565.)
X=13.5; L=8.; R=hypot(X,L); S=20.; H=11.9
def build(m):
    m.sys='R2'
    def c(g,n,t,r,ri,z0,z1,x=0.,y=0.):
        m.cyl(g,n,t,(x,y,z0),(x,y,z1),r,ri)
    c('BASE','Durağan iç boru','carbon',4,2.9,455,593)
    for idx,z in enumerate(HUBS):
        sign=1-2*idx; rotor='R'+str(idx+1)
        h=rotor+'H'; ring=rotor+'S'; top=rotor+'T'
        def hoop(g,n,t,r,ri,z0,z1):c(g,n,t,r,ri,z+z0,z+z1)
        hoop('BASE','Tahrik ve servo dayanağı','carbon',23.4,4,-33,-31.6)
        hoop('BASE','Motor stator yerleşimi','black',11.5,4,-31.6,-21)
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
        m.joint(h,'BASE',(0,0,z),(0,0,1),-3600,3600)
        m.joint(top,ring,(0,0,z-14),(0,0,1),-3600,3600)
        # 3 × 120° sabit tabla destekleri, bir dış dönme kılavuzu.
        for j in range(3):
            p=j*2*pi/3;x=S*cos(p);y=S*sin(p);q=rotor+'P'+str(j)
            m.joint(q,'BASE',(x,y,z-20),(0,0,1),-.8,.8,'slider')
            m.box('BASE','Lineer servo zarfı','black',(x,y,z-26.3),(5.,7.,10.6),(0,0,degrees(p)))
            c('BASE','Kılavuz kovanı','gold',2.2,1,z-21,z-19,x,y)
            c(q,'Servo pistonu','steel',.95,0,z-21,z-17.1,x,y)
            c(q,'Küresel uç zarfı','ti',1.7,0,z-17.1,z-15.2,x,y)
        # Dönmeyi kesen radyal çatal, her iki yanda kayma payı.
        m.box(ring,'Çatal dili','ti',(-23.95,0,z-14),(2.7,1.6,1.6))
        for sy in (-1,1):
            m.box('BASE','Çatal kolu','alu',(-24.45,sy*1.55,z-22.5),(1.8,1,19))
        m.box('BASE','Çatal mesnedi','alu',(-24.8,0,z-32.5),(2.8,4.1,1.))
        for a in (1,-1):
            g=rotor+('A' if a==1 else 'B')
            m.joint(g,h,(a*X,0,z),(a,0,0),-4,4)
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
            c(top,'Hareket çubuğu','carbon',.65,0,z-11,z-2.5,a*X,y*L)
            c(top,'Alt mafsal','ti',1.05,0,z-12.8,z-11,a*X,y*L)
def pose(q,sign,az):
    c,a,b=np.radians(q); gamma=atan2(sign*L,X)
    def dz(r,phi):return sign*L*(sin(c)+r/R*cos(c)*(a*cos(phi-gamma)+b*sin(phi-gamma)))
    servo=np.array([dz(S,2*j*pi/3) for j in range(3)])
    commands=[];angles=[]
    for t in [az,az+pi]:
        commands.append(c+a*cos(t)+b*sin(t))
        shift=dz(R,t+gamma)
        def residual(k):return (H+sign*L*sin(k)-shift)**2+(L*(1-cos(k)))**2-H**2
        angles.append(brentq(residual,-.15,.15))
    return np.degrees(commands),np.degrees(angles),servo
def volume(s):
    prop=GProp_GProps();BRepGProp.VolumeProperties_s(s,prop)
    return prop.Mass()
def check(m,sh,me):
    parts=[];vol=0.;rho=dict(alu=2.7,carbon=1.60,steel=7.8,ti=4.43,black=2.7,copper=2.7,gold=2.7)
    for p in m.parts:
        t=p['T'];u=me[p['id']].reshape(-1,3)@t[:3,:3].T+t[:3,3]
        parts.append((u.min(0),u.max(0),sh[p['id']].Moved(loc(t)),p['name']))
        vol+=volume(sh[p['id']])*rho[p['mat']]/1000
    err=[]
    for i,(a,b,s,n) in enumerate(parts):
        for c,d,o,r in parts[:i]:
            if min(np.minimum(b,d)-np.maximum(a,c))<1e-6:continue
            val=volume(BRepAlgoAPI_Common(s,o).Shape())
            if val>1e-4:err.append((n,r,val))
    return vol,err
def main():
    m=Model();build(m)
    sh={k:shape(v) for k,v in m.shapes.items()}
    assert all(BRepCheck_Analyzer(s).IsValid() for s in sh.values())
    me={k:mesh(v) for k,v in sh.items()}
    asm(m.parts,sh,V/'PITCH_R2.step','KIZILIZ R2')
    reader=STEPControl_Reader()
    assert reader.ReadFile(str(V/'PITCH_R2.step'))==IFSelect_RetDone
    reader.TransferRoots();exp=TopExp_Explorer(reader.OneShape(),TopAbs_SOLID);n=0
    while exp.More():
        assert BRepCheck_Analyzer(exp.Current()).IsValid();n+=1;exp.Next()
    assert n==len(m.parts)
    mass,err=check(m,sh,me)
    print(n,len(sh),mass,err,flush=True)
    (V/'pitch.json').write_text(json.dumps(serial(dict(shapes=m.shapes,parts=m.parts,joints=m.joints,staticIntersections=err,mass_equiv_g=mass)),ensure_ascii=False),'utf8')
    azi=np.linspace(0,360,361)
    with (V/'Hatve.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';');w.writerow(['rotor','azimut_deg','hedefA_deg','hedefB_deg','A_deg','B_deg','s1_mm','s2_mm','s3_mm'])
        for k in (1,-1):
            rows=[]
            for az in azi:
                tar,actual,servo=pose((2,.76,.50),k,k*radians(az))
                w.writerow([k,az,*tar,*actual,*servo]);rows.append([*tar,*actual,*servo])
            r=np.array(rows);print(k,r[0,4:],np.min(r[:,2:4]),np.max(r[:,2:4]),abs(r[:,2:4]-r[:,:2]).max(),flush=True)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from render import Renderer
    plt.rcParams.update({'font.family':'Segoe UI','text.color':'#e7f0ee','axes.labelcolor':'#bdd1d4','xtick.color':'#aac8c9','ytick.color':'#aac8c9'})
    fig=plt.figure(figsize=(15,8.4),facecolor='#12222d')
    class Lower:
        groups=list(dict.fromkeys(p['group'] for p in m.parts))
        def geometry(self):
            for p in m.parts:
                if p['T'][2,3]>521:continue
                t=p['T'];u=me[p['id']]@t[:3,:3].T+t[:3,3]
                if p['name']=='Durağan iç boru':u[:,:,2]=np.clip(u[:,:,2],455,499)
                yield p,(u-[0,0,474])*.035
    model=Lower();ren=Renderer(model,1560,1080,2048)
    shot=ren.render({g:np.eye(4) for g in model.groups},[1.97,-3.87,1.92],[0,0,0],28,span=4)
    ax=fig.add_axes([.042,.164,.495,.652]);ax.imshow(shot);ax.set_axis_off()
    fig.text(.05,.927,'TÜRKİŞİ ENGINEERING    /    KIZILİZ    +    R2',fontsize=15,color='#ff8858',weight='bold')
    fig.text(.05,.845,'Karşı dönüşlü rotorların hatve kumandası',fontsize=27,weight='bold')
    fig.text(.05,.095,'Alt rotor   /   Nötr geometri   •   3 doğrusal servo, 120° aralıklı',fontsize=13,color='#9bc7c7')
    a=fig.add_axes([.59,.32,.35,.39],facecolor='#12222d')
    a.plot(azi,r[:,2],color='#ff8858',lw=2.8,label='A kökü')
    a.plot(azi,r[:,3],color='#61d3ca',lw=2.8,label='B kökü')
    a.axhline(2,color='#e7f0ee',ls=':',lw=1)
    a.set(xlim=(0,360),xticks=np.arange(0,361,90),xlabel='Rotor dönüşü (°)',ylabel='Hatve artışı (°)')
    a.grid(alpha=.18);a.legend(frameon=False,ncol=2,loc='upper left',bbox_to_anchor=(0,1.2))
    for s in a.spines.values():s.set_visible(False)
    fig.text(.59,.17,'Kolektif 2°   /   Çevrimsel 0,76° ve 0,50°',fontsize=15,weight='bold')
    fig.text(.59,.11,'İdeal kinematik örneği. Uçuş yetkisi sağlamaz.',fontsize=13,color='#9bc7c7')
    fig.savefig(ROOT/'gorsel'/'pitch.png',dpi=100)
if __name__=='__main__':main()
