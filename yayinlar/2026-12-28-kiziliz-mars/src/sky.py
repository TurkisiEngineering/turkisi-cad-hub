"""KIZILİZ / Sky Crane. mm. Yalnızca sistem seviyesinde paket ve aktarım temsili."""
from math import cos, sin, pi

ANCHORS=((760,-620),(760,620),(-850,0))
PORTS=[(x,y,1660) for x in (-1190,-890,890,1190) for y in (-1300,1300)]
ANGLE=15
R=75
STROKE=7000

def build(m):
    g='SKY'
    def box(n,c,a,b): m.box(g,n,c,a,b)
    def cyl(n,c,a,b,r,ri=0):m.cyl(g,n,c,a,b,r,ri)
    m.joint(g,'BODY',(0,0,2150),(0,0,1),0,STROKE,'slider')
    # İstasyon 0'da gergin halat temsili. Esnek yollar filmde yeniden hesaplanır.
    m.joint('LINES','BODY',(0,0,1180),(0,0,1),0,0,'rigid')
    st,ct=sin(ANGLE*pi/180),cos(ANGLE*pi/180)
    for s in (-1,1):
        box('Yan kiriş','white',(0,s*860,2150),(2200,80,100))
        box('Ön arka travers','white',(1060*s,0,2150),(80,1640,100))
        box('Tank yatağı iç boyuna kiriş','carbon',(0,285*s,2150),(2040,55,100))
        for a in (-1,1):
            box('Köşe emniyet levhası','copper',(a*1010,s*860,2206),(180,78,12))
            for x in (960,1060):
                cyl('Köşe bağlantı başı','steel',(a*x,s*860,2212),(a*x,s*860,2226),15)
            # Yana açılan motor köprüsü. İki paralel çan bir plakada.
            def point(x,t,v=0):return (a*x,s*(1300-st*t+ct*v),1660+ct*t+st*v)
            m.box(g,'Eğik motor tablası','ti',point(1040,420),(564,220,60),(s*15,0,0))
            for px in (836,1044):
                yz=[(a*px,s*900,2100),point(px,390,-110),point(px,450,-110),(a*px,s*900,2200)]
                m.poly(g,'Motor yatağı payandası','alu',yz,(a*40,0,0))
            for x in (890,1190):
                for ta,tb,r,ri,color in ((0,18,113,98,'black'),(18,76,104,85,'ti'),
                                      (76,136,91,70,'ti'),(136,194,77,55,'ti'),
                                      (194,240,62,45,'black')):
                    cyl('Açık çan kademesi',color,point(x,ta),point(x,tb),r,ri)
                m.cone(g,'Motor koruması','alu',point(x,240),point(x,340),62,83)
                cyl('İtki ölçüm bileziği','copper',point(x,340),point(x,360),91)
                cyl('Motor üst flanşı','black',point(x,360),point(x,390),82)
        # İki bağımsız tankın dış hacim zarfı ve dayanakları
        y=s*565
        cyl('Tank dış ısıl örtüsü','gold',(-540,y,2468),(540,y,2468),240)
        for a in (-1,1):
            m.cone(g,'Tank uç koruması','gold',(a*540,y,2468),(a*639,y,2468),240,90)
            cyl('Tank uç kapağı','black',(a*639,y,2468),(a*663,y,2468),89)
            cyl('Çevresel tank bağı','white',(a*275,y,2468),(a*340,y,2468),258,240)
            box('Tank alt sehpası','alu',(a*307.5,s*567,2205),(65,580,10))
            box('Tank yan dayanağı','ti',(a*307.5,s*835.5,2339),(65,25,258))
            box('Tank iç dayanağı','ti',(a*307.5,s*294.5,2339),(65,25,258))
            # Ara bağlantılar dışta, ana kirişin altında
            cyl('Motor telemetri kablosu','wire',(a*599,860*s,2092),(a*1010,860*s,2092),8)
            box('Kabuk geçişi','black',(a*580,860*s,2080),(38,38,40))
        # Aşağı bakan radar ve geniş açı optik algılayıcı
        box('Radar kaseti','black',(0,s*860,2045),(355,201,110))
        cyl('İrtifa radarı','white',(66,s*860,1990),(66,s*860,1944),90)
        cyl('Çevre optiği','alu',(-102,s*860,1990),(-102,s*860,1934),49)
        cyl('Kontrast merceği','cyan',(-102,s*860,1934),(-102,s*860,1924),38)
    # Sabit çaplı tamburlar, merkezlenmiş çıkış kılavuzları ve kilit gövdeleri
    for i,(x,y) in enumerate(ANCHORS):
        d='DR'+str(i)
        cx=x+R
        z=1960
        m.joint(d,g,(cx,y,z),(0,-1,0),0,STROKE/R*180/pi)
        if i<2:
            box('Askı ana mesnedi','alu',(cx,(820+312.5)/2*(1 if y>0 else -1),2150),(248,507.5,100))
        else:
            box('Arka askı mesnedi','alu',(cx,0,2150),(248,515,100))
        for a in (-1,1):
            m.cyl(d,'Tambur flanşı','ti',(cx,y+a*62,z),(cx,y+a*74,z),95,24)
            box('Tambur yatağı','white',(cx,y+a*94,2055),(100,36,90))
            cyl('Tambur rulmanı','black',(cx,y+a*76,z),(cx,y+a*112,z),50,24)
        m.cyl(d,'Tambur','alu',(cx,y-62,z),(cx,y+62,z),R-4,24)
        m.cyl(d,'Fren mili','steel',(cx,y-121,z),(cx,y+121,z),24)
        cyl('Fren paketi','copper',(cx,y+121,z),(cx,y+165,z),76)
        cyl('Yük izleme bileziği','black',(x,y,1830),(x,y,1860),27,7)
        cyl('Tambur çıkışı','wire',(x,y,1830),(x,y,1960),4)
        # Açık yanal kılavuz yükü tespit traversine taşır.
        box('Kılavuz omzu','ti',(x-43,y,1965),(32,36,270))
        m.cyl('LINES','Yük halatı','wire',(x,y,1210),(x,y,1830),4)
        m.cyl('LINES','Fırdöndü gözü','ti',(x,y-20,1180),(x,y+20,1180),30,18)
    m.cyl('LINES','Elektrik göbek hattı','copper',(-850,100,1110),(-850,100,1830),6)
    m.cyl('LINES','Göbek hattı fişi','black',(-850,100,1100),(-850,100,1110),19)
    cyl('Göbek hattı freni','copper',(-850,100,1830),(-850,100,2100),20,7)
    # Merkezi aviyonik taşıyıcı
    box('İniş bilgisayarı kaidesi','carbon',(0,0,2212),(480,620,24))
    box('İniş bilgisayarı','white',(0,0,2298),(440,445,148))
    for a in (-1,1):
        box('Bağımsız ölçüm birimi','black',(130*a,0,2400),(132,182,56))
        box('IMU hizalama noktası','copper',(130*a,0,2431),(66,48,6))
    for i in range(6):
        box('Radyatör kanadı','alu',(-225,-175+70*i,2298),(10,19,136))
