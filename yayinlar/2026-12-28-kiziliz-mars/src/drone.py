"""KIZILİZ • kanatçık, uçağın taşıma kilidi ve alt koruma. Boyutlar mm."""
from math import cos, sin, radians, sqrt, pi

RADIUS = 640
ROTOR_Z = (489,565)
PANEL = (284,166)

def section(x,hand,z,c,beta):
    # Kamburlu ince dört basamaklı aile. Kapalı firar kenarı, sonlu örnekleme.
    a=radians(beta)
    pts=[]
    for j in range(24):
        s=(1-cos(pi*j/12))/2
        t=.085*5*(.2969*sqrt(s)-.126*s-.3516*s**2+.2843*s**3-.1036*s**4)
        w=c*(.5-s)
        v=c*(.03*(2*.4*s-s*s)/.4**2 if s<.4 else .03*(.2+.8*s-s*s)/.6**2)
        v+=c*(t if j<=12 else -t)
        pts.append((x,hand*(w*cos(a)-v*sin(a)),z+w*sin(a)+v*cos(a)))
    return pts

def build(m):
    U='UAV'
    B='BODY'
    S='SHIELD'
    def ring(g,n,t,x,y,z1,z2,r,ri=0):
        m.cyl(g,n,t,(x,y,z1),(x,y,z2),r,ri)
    def pad(g,n,t,x,y,z,a,b,c,d):
        m.poly(g,n,t,[(x+i,y+j,z) for i,j in ((-a+d,-b),(a-d,-b),(a,d-b),(a,b-d),(a-d,b),(d-a,b),(-a,b-d),(-a,d-b))],(0,0,c))
    m.joint(U,B,(0,0,625),(0,0,-1),0,295,'slider')
    m.joint(S,B,(0,0,287),(0,0,-1),0,245,'slider')
    # Bırakılan parça alçak bir kızak. Dört askı çubuğu araçta kalır.
    pad(S,'Taş kalkanı','carbon',0,0,245,724,369,7,70)
    for s in (-1,1):
        m.box(S,'Yan deflektör','ti',(0,s*358,269.5),(1250,8,35))
        m.box(S,'Ön ve arka deflektör','ti',(s*713,0,269.5),(8,570,35))
        for v in (-1,1):
            x,y=s*664,v*309
            ring(S,'Kalkan oturma burcu','alu',x,y,252,287,21)
            ring(B,'Ayırma kartuşu','copper',x,y,287,329,18)
            ring(B,'Kalkan askı çubuğu','carbon',x,y,329,628,10,8)
            ring(B,'Askı flanşı','ti',x,y,628,650,26)
    # Merkez kilit bir vinç mandreni ve yalnızca bağlı konumda bulunan başlık.
    pad(B,'Vinç motor kartuşu','carbon',0,0,632,101,49,18,12)
    ring(B,'Ayırma çenesi','steel',0,0,625,632,26)
    ring(U,'Taşıma başlığı','copper',0,0,617,625,17)
    # Rijit iniş ayakları. Kamera ve irtifa sensörü alttan görüşe açık.
    pad(U,'Batarya alt plakası','carbon',0,0,355,89,74,5,18)
    pad(U,'Isıl örtülü aviyonik kutusu','gold',0,0,360,88,73,87,17)
    pad(U,'Motor tablası','white',0,0,447,89,74,8,18)
    for x,n,r in ((41,'Akış kamerası',16),(-41,'İrtifa optiği',12)):
        ring(U,n,'black',x,0,335,355,r)
        ring(U,'Optik cam','cyan',x,0,332,335,r-3)
    for s in (-1,1):
        m.box(U,'Yan veri yolu','black',(s*90,0,408),(4,76,38))
        m.box(U,'Hava aracı işaret şeridi','copper',(s*93,0,408),(2,60,11))
        m.box(U,'Isıl kilit bandı','white',(0,s*74,387),(114,2,7))
        for v in (-1,1):
            m.box(U,'Ayak kök pabucu','ti',(s*60,v*81,428),(20,16,26))
            def leg(r):
                return [(s*60+r*cos(j*pi/8),v*81+r*sin(j*pi/8),415) for j in range(16)]
            m.poly(U,'İniş ayağı','carbon',leg(6),(s*157,v*105,-99),[leg(4.7)])
            ring(U,'Kum pabucu','black',s*217,v*186,295,302,20)
            ring(U,'Elastik tampon','copper',s*217,v*186,302,312,11)
            ring(U,'Yük hücresi','ti',s*217,v*186,312,316,8)
    import hub
    hub.build(m)
    ring(U,'Panel adaptörü','white',0,0,594,607,17,4)
    pad(U,'Panel arkalığı','carbon',0,0,607,PANEL[0]/2,PANEL[1]/2,5,10)
    ring(U,'Merkez bağlantısı','black',0,0,612,617,18)
    for j in (-1,1):
        for k in (-1,1):
            m.box(U,'Fotovoltaik dizi','blue',(j*80,k*40,613),(116,76,2))
            m.box(U,'Güneş hücresi','blue',(j*10,k*50,613),(17,55,2))
        for k in (-1,0,1):
            m.box(U,'Akım toplayıcı','gold',(j*(80+29*k),0,614.2),(1,154,.4))
    # Palalar göbekten sonra yerel hatve mafsalına bağlıdır.
    for i,z in enumerate(ROTOR_Z):
        for d in (-1,1):
            g='R'+str(i+1)+('A' if d==1 else 'B')
            # Beş veter ve hatve istasyonu, her birinde kapalı profil ekstrüzyonu.
            for k,(x0,x1,c,beta) in enumerate(((40,108,51,17),(108,223,84,15),(223,400,92,12),(400,556,76,10),(556,RADIUS,55,8))):
                t=section(x0*d,d*(1-2*i),z,c,beta)
                m.poly(g,'Pala kesimi '+str(k+1),'carbon' if k!=4 else 'copper',t,(d*(x1-x0),0,0))
