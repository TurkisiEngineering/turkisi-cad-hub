"""KIZILİZ / 5R. Neutral fixture = stowed. All bearing origins are in mm."""
import numpy as np
from math import sin,cos,pi

Q0=np.array([90.,18.,-162.,54.,0.])
LIMITS=np.array([[-115,115],[-80,100],[-164,-8],[-125,125],[-175,175]])
O=np.array([1160.,-400.,930.])
L=np.array([830.,755.,280.])
X,Y,Z=np.eye(3)

def build(m):
    a=np.deg2rad(np.cumsum(Q0[1:4]))
    dirs=np.array([Y*cos(t)+Z*sin(t) for t in a])
    E,W,T=O+np.cumsum(L[:,None]*dirs,axis=0)
    for i,(o,n) in enumerate(zip([O,O,E,W,W],[Z,X,X,X,-Z])):
        m.joint('A'+str(i+1),'A'+str(i) if i else 'BODY',o,n,*(LIMITS[i]-Q0[i]))

    def dr(g,p,n):
        def make(label,mat,h0,h1,r,ri=0):
            m.cyl(g,label,mat,p+n*h0,p+n*h1,r,ri)
        return make

    # Yaw hollow hub, fixed outer race, rotating upper carrier.
    fixed=dr('BODY',O,Z)
    yaw=dr('A1',O,Z)
    fixed('Azimut soket flanşı','ti',-130,-124,89,26)
    fixed('A1 stator kovanı','white',-124,-87,84,74)
    fixed('A1 fırçasız motor','carbon',-124,-105,74,42)
    fixed('A1 dalga redüktörü','alu',-105,-87,62,42)
    fixed('A1 çapraz makaralı yatak','steel',-105,-87,74,62)
    yaw('A1 içi boş şaft','ti',-124,-87,42,26)
    yaw('Azimut kodlayıcı tamburu','black',-87,-80,80,26)
    yaw('A1 çıkış işareti','copper',-80,-77,82,26)
    yaw('Omuz taşıyıcı tablası','alu',-77,-71,85,26)
    m.box('A1','Omuz çatal yanağı','ti',O-70*X-35.5*Z,(12,64,71))
    for s in [-1,1]:
        m.box('A1','Yanak takviyesi','alu',O-56*X-68*Z+s*25*Y,(16,10,6))
    for t in range(5):
        q=O+68*(X*cos(t*1.05-2.10)+Y*sin(t*1.05-2.10))
        dr('A1',q,Z)('Kaide başlığı','steel',-71,-66,5)

    # Pitch joints use alternating handedness. The outer planes seat the
    # respective link plates. Axial shaft carries the harness in its bore.
    def pitch(i,p,r,hand):
        parent='A'+str(i-1)
        child='A'+str(i)
        n=hand*X
        base=dr(parent,p,n)
        out=dr(child,p,n)
        base('A%d giriş flanşı'%i,'alu',-64,-58,r,16)
        base('A%d toz labirenti'%i,'black',-58,-54,r-1,16)
        base('A%d stator kabuğu'%i,'white',-54,-4,r,r-6)
        base('A%d sargı paketi'%i,'carbon',-54,-30,r-6,24)
        base('A%d dalga üreteci'%i,'steel',-30,-4,r-16,24)
        base('A%d sabit çember'%i,'ti',-30,-4,r-6,r-16)
        out('A%d içi boş çıkış mili'%i,'ti',-54,57,24,16)
        out('A%d çapraz makara bileziği'%i,'steel',-4,12,r-5,24)
        out('A%d çıkış endeksi'%i,'copper',-4,12,r-1,r-5)
        out('A%d esnek tas'%i,'ti',12,49,r-10,r-15)
        out('A%d koruma çanı'%i,'white',12,49,r-1,r-10)
        out('A%d çıkış enkoderi'%i,'black',49,57,r,24)
        out('A%d kovan kapağı'%i,'alu',57,64,r,16)
        # Clean through-bore cap on the half opposite the outgoing plate.
        u=dirs[i-2]
        v=np.cross(n,u)
        for t in (-1.,0.,1.):
            pt=p+(r-10)*(-u*cos(t)+v*sin(t))
            dr(child,pt,n)('A%d kapak başlığı'%i,'steel',64,69,4.5)
    pitch(2,O,65,1)
    pitch(3,E,59,-1)
    pitch(4,W,49,1)

    # Rectangular end shoes terminate in a hollow CFRP main tube.
    def link(i,p,d,length,s):
        g='A'+str(i)
        n=s*X
        v=np.cross(n,d)
        def shoe(name,mat,lo,hi,x0,x1,width):
            m.poly(g,name,mat,[p+n*x0+d*b+v*c for b,c in
                [(lo,-width/2),(hi,-width/2),(hi,width/2),(lo,width/2)]],n*(x1-x0))
        for end in [0,1]:
            def a(z):return z if end==0 else length-z
            shoe('Dış mafsal kulağı','ti',a(0),a(74),64,76,52)
            shoe('Tüp adaptörü','white',a(74),a(114),24,76,52)
            for off in [-14,14]:
                dr(g,p+d*a(38)+v*off,n)('Kulak sabitleme başlığı','steel',76,82,4.5)
            for lo,hi,r,mat in [(114,143,27,'alu'),(143,152,25,'copper')]:
                dr(g,p+n*50,d)('Yapıştırma bileziği',mat,a(lo),a(hi),r,22)
        tube=dr(g,p+n*50,d)
        tube('Taşıyıcı karbon boru','carbon',114,length-114,22,18)
        tube('İnce ısıl kılıf','gold',165,length-165,22.8,22)
        for f in (.29,.50,.71):
            t=f*length
            tube('Kablo kelepçesi','black',t-6,t+6,25,22.8)
            shoe('Kablo pabucu','alu',t-5,t+5,75,78,12)
        # External service conduit, then short bends on both rigid ends.
        line=dr(g,p+n*82,d)
        line('Güç ve veri örgüsü','wire',94,length-94,4)
        for t in (88,length-88):
            shoe('Kablo fişi','black',t-6,t+6,76,88,12)
        tube('Optik kalibrasyon bandı','white',length*.36,length*.40,24,22.8)
    link(2,O,dirs[0],L[0],1)
    link(3,E,dirs[1],L[1],-1)

    # Wrist saddle, six-axis force/torque sensor and roll drive.
    m.box('A4','Bilek kılavuz yanağı','ti',W+70*X-32*Z,(12,44,64))
    m.box('A4','Bilek flanş bağı','ti',W+16*X-69*Z,(120,44,10))
    holder=dr('A4',W,-Z)
    holder('Bilek yük hücresi','alu',74,87,52,15)
    holder('Gerilme ölçer kuşak','copper',75,86,54,52)
    holder('A5 stator kabuğu','white',87,126,57,48)
    holder('A5 motor ve planet kartuş','black',87,126,48,28)
    holder('A5 çıkış yatağı','steel',112,126,28,17)
    tool=dr('A5',W,-Z)
    tool('A5 mil','ti',87,126,17,10)
    tool('Takım bağlantı yüzeyi','alu',126,138,55,10)
    tool('Takım fabrika referansı','copper',138,145,57,10)
    tool('Örnek tutucu kartuş','white',145,182,30,10)
    tool('Talaş siperliği','black',182,188,32,10)
    tool('İçi boş oyucu şaftı','steel',188,267,13,10)
    tool('Kesici halka','ti',267,278,15,10)
    # A probe on a removable crosspiece marks the theoretical contact point.
    m.poly('A5','Kılavuz köprüsü','steel',[W+x*X+y*Y-276*Z for x,y in
        [(-10,0),(-9.79,-2),(9.79,-2),(10,0),(9.79,2),(-9.79,2)]],4*Z)
    tool('Merkezleme ucu','steel',276,280,2)
    for k in range(4):
        pt=W+12.5*(X*cos(k*pi/2)+Y*sin(k*pi/2))
        dr('A5',pt,-Z)('Karot kesici diş','steel',278,280,2.3)
    for s in [1,-1]:
        optic=dr('A5',W+43*s*X,-Z)
        optic('Mikroskop' if s>0 else 'Raman ışın başlığı','black',145,170,12)
        optic('Optik çerçeve','alu',170,175,12,9)
        optic('Kaplamalı optik','cyan' if s>0 else 'glass',170,174,9)
