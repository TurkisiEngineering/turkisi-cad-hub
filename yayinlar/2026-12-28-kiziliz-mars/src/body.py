"""KIZILİZ 01. Uçuş gövdesi ve haberleşme, mm ve dünya koordinatları."""
from math import pi,sin,cos

def build(m):
    g='BODY'
    def box(n,k,c,d):
        m.box(g,n,k,c,d)
    def cyl(n,k,a,b,r,ri=0):
        m.cyl(g,n,k,a,b,r,ri)
    def corner(x,y,z,a,b,c):
        return [(x+u,y+v,z) for u,v in ((-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),
                                         (a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c))]
    def slab(n,k,x,y,z,a,b,c,t):
        m.poly(g,n,k,corner(x,y,z,a,b,c),(0,0,t))
    def long(y,z):
        def ring(d):
            return [(-915,y+p*(50-d),z+q*(29-d)) for p,q in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        m.poly(g,'Boyuna kutu kiriş 100×58×4','alu',ring(0),(1830,0,0),[ring(4)])
    def cross(x,z):
        def ring(d):
            return [(x+p*(43-d),-570,z+q*(29-d)) for p,q in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        m.poly(g,'Enine kutu kiriş 86×58×4','alu',ring(0),(0,1140,0),[ring(4)])
    # Taban ve servis kapakları. Kiriş yüzeyleri arasında 307 mm serbest açıklık.
    slab('Karın taşıyıcı paneli','carbon',0,0,650,1000,700,80,12)
    bays=[(x,y) for x in (-355,355) for y in (-290,290)]
    m.poly(g,'Üst tabla ve servis pencereleri','white',corner(0,0,1085,1000,700,80),
           (0,0,15),[corner(x,y,1085,208,211,25) for x,y in bays])
    for s in (-1,1):
        for z in (691,1056):
            long(620*s,z)
            cross(-850 if s<0 else 760,z)
            box('Kızak yatay ankrajı','ti',(0,685*s,z),(316,30,58))
        for x in (-850,-134,134,760):
            box('Askı ve kızak dikmesi','alu',(x,620*s,873.5),(48,100,307))
        for sx in (-1,1):
            box('Kızak düşey ankrajı','ti',(134*sx,685*s,873.5),(48,30,307))
            box('Yan ısıl kalkan','black',(536.5*sx,674*s,873.5),(757,8,307))
            slab('Köşe taşıyıcı sütun','alu',954*sx,550*s,662,31,46,12,423)
            # İki kademeli, köşeleri kırpılmış değiştirilebilir dış koruma panelleri.
            def wall(n,k,xa,xb,za,zb,sty,depth,c):
                path=[(u*sx,sty*s,w) for u,w,_ in corner((xa+xb)/2,(za+zb)/2,0,(xb-xa)/2,(zb-za)/2,c)]
                m.poly(g,n,k,path,(0,s*depth,0))
            wall('Yan örtü','white',176,900,703,1045,678,12,39)
            wall('Alt eşik şeridi','copper',213,863,716,745,690,4,10)
            wall('Servis girintisi çerçevesi','carbon',242,535,797,967,690,5,23)
            for j in range(4):
                box('Isıl lâmeller','alu',((288+67*j)*sx,697.5*s,882),(21,5,126))
            for z in (772,991):
                cyl('Kapak bağlantısı','ti',(825*sx,690*s,z),(825*sx,697*s,z),10)
    for sx in (-1,1):
        box('Uç perde','white',(992.5*sx,0,873.5),(15,1200,423))
        for s in (-1,1):
            m.poly(g,'Pah sızdırmazlık çıtası','ti',[(a*sx,b*s,662) for a,b in
                 ((915,678),(915,670),(985,600),(995,600))],(0,0,423))
    for x,y in bays:
        slab('Sökülebilir servis kaseti','carbon',x,y,1085,206,209,24,15)
        slab('Servis kaseti flanşı','alu',x,y,1100,222,225,28,5)
        slab('Isıl üst örtü','gold' if x<0 else 'white',x,y,1105,198,201,21,3)
        for i in (-1,1):
            cyl('Tutucu başı','ti',(x+i*210,y,1105),(x+i*210,y,1111),7)
    # Her çifti ayrı dağıtım kolunda iki enerji ve işlemci kaseti.
    for s in (-1,1):
        for i,(name,x,h,mat) in enumerate((('Batarya modülü',363,210,'black'),('Uçuş bilgisayarı',-355,158,'alu'))):
            y=s*290
            slab('Isı yayıcı taban','alu',x,y,662,194,184,24,19)
            slab(name,mat,x,y,681,179,170,18,h)
            slab('Yalıtım örtüsü','gold',x,y,681+h,166,157,14,6)
            for a in (-1,1):
                box('Kaset kilit kayışı','ti',(x+92*a,y,691+h),(19,325,8))
            cyl('Güç fişi','copper',(x,y,687+h),(x,y,700+h),19)
            cyl('Kablo yükseltici','wire',(x,y,700+h),(x,y,965),9)
        # Yassı kablo kılıfı, XZ düzleminde diferansiyelin üstünden geçer.
        route=[(-341,979),(-195,979),(-148,1017),(148,1017),(195,979),(349,979)]
        section=[(a,290*s-8,b-8) for a,b in route]+[(a,290*s-8,b+8) for a,b in route[::-1]]
        m.poly(g,'Ayrılmış güç ve veri demeti','wire',section,(0,16,0))
        box('Veri dağıtım birimi','ti',(-681,290*s,761),(194,310,198))
        box('Güç regülatörü','alu',(632,290*s,745),(144,302,166))
        for x in (-681,-355,363,632):
            box('Dirsek konnektörü','copper',(x,s*290,979),(28,28,28))
        cyl('Dağıtım kablosu','wire',(-681,s*290,860),(-681,s*290,965),8)
        cyl('Dağıtım kablosu','wire',(-667,s*290,979),(-369,s*290,979),8)
        cyl('Regülatör kablosu','wire',(632,s*290,828),(632,s*290,965),8)
        cyl('Regülatör kablosu','wire',(618,s*290,979),(377,s*290,979),8)
    # Çift kesme askı kulakları. Pim ekseni Y, delik 36 mm, pim 35 mm.
    for x,y in ((760,-620),(760,620),(-850,0)):
        slab('Askı pabucu','ti',x,y,1100,75,68,12,16)
        for s in (-1,1):
            b=y+32*s
            profile=[(x+u,b,z) for u,z in [(-55,1116),(55,1116),(35,1194),(18,1212),(-18,1212),(-35,1194)]]
            hole=[(x+18*cos(i*pi/16),b,1180+18*sin(i*pi/16)) for i in range(32)]
            m.poly(g,'Askı çatalı','ti',profile,(0,s*16,0),[hole])
        cyl('Askı pimi','steel',(x,y-57,1180),(x,y+57,1180),17.5)
        for s in (-1,1):
            cyl('Pim emniyeti','copper',(x,y+48*s,1180),(x,y+56*s,1180),24,17.5)
    # Kolun oturma yüzeyi. Omuz momenti iki üçgen payanda ile uç perdeye aktarılır.
    for y in (-470,-342):
        m.poly(g,'Kol konsol payandası','ti',[(1000,y,677),(1210,y,769),(1000,y,769)],(0,12,0))
    slab('Kol konsolu','alu',1128,-400,769,128,107,18,17)
    cyl('Omuz merkezleme bileziği','ti',(1160,-400,786),(1160,-400,800),90,48)
    # Ön ve arka engel kameraları. Arka çift, ısıl ünitenin iki yanından bakar.
    for s in (-1,1):
        for sx in (-1,1):
            y=s*(552 if sx>0 else 505)
            cyl('Hazcam gövdesi','black',(sx*1000,y,976),(sx*1035,y,976),37)
            cyl('Hazcam koruyucu','alu',(sx*1035,y,976),(sx*1051,y,976),35,26)
            cyl('Hazcam camı','glass',(sx*1035,y,976),(sx*1048,y,976),25.8)
    # MMRTG mekanik dış zarfı ve radyal ısı dağıtıcılar. Kaynak içi kapsam dışı.
    def axial(n,k,xa,xb,r,ri=0):
        cyl(n,k,(-xa,0,879),(-xb,0,879),r,ri)
    axial('Isıl yalıtıcı ara parça','ti',1000,1060,187,145)
    axial('Jeneratör ön flanşı','alu',1060,1090,209)
    axial('Jeneratör dış muhafazası','carbon',1090,1610,152,143)
    axial('Jeneratör arka kapağı','ti',1610,1640,175)
    axial('Isı dağıtım diski','black',1640,1656,124)
    for i in range(8):
        theta=i*pi/4+pi/8
        def fin(x,radial,tangential):
            return (-x,radial*cos(theta)-tangential*sin(theta),879+radial*sin(theta)+tangential*cos(theta))
        m.poly(g,'Radyatör kanadı','alu',[fin(a,r,-5) for a,r in ((1090,152),(1610,152),(1610,277),(1562,310),(1138,310),(1090,277))],
               (0,-10*sin(theta),10*cos(theta)))
        cyl('Isı yayıcı kenar','black',fin(1138,316,0),fin(1562,316,0),6)
    # Ana anten. Her iki mafsal da doğrudan eksenli. Gündelik park durumunda açıklık +Z yönünde.
    x,y=-670,-370
    cyl('Anten kaidesi','black',(x,y,1100),(x,y,1130),83)
    m.joint('HGA_AZ',g,(x,y,1130),(0,0,1),-160,160)
    m.cyl('HGA_AZ','Azimut tablası','copper',(x,y,1130),(x,y,1152),74)
    for s in (-1,1):
        m.box('HGA_AZ','Anten çatalı','alu',(x,y+s*52,1196),(48,18,88))
    m.joint('HGA_EL','HGA_AZ',(x,y,1240),(0,1,0),-21,21)
    m.cyl('HGA_EL','Yükseliş göbeği','ti',(x,y-43,1240),(x,y+43,1240),32)
    m.cyl('HGA_EL','Anten boynu','black',(x,y,1272),(x,y,1292),30)
    m.cone('HGA_EL','X bandı anten sırtı','white',(x,y,1292),(x,y,1338),78,177)
    m.cyl('HGA_EL','Anten ağız kuşağı','ti',(x,y,1338),(x,y,1356),177,168)
    m.cyl('HGA_EL','Düzlemsel dizi','gold',(x,y,1338),(x,y,1352),168)
    for rad in (64,118):
        m.cyl('HGA_EL','Dizi koruma halkası','alu',(x,y,1352),(x,y,1354),rad,rad-4)
    cyl('UHF röle ayağı','black',(-710,519,1100),(-710,519,1145),41)
    m.cone(g,'UHF yalıtkanı','white',(-710,519,1145),(-710,519,1200),35,15)
    cyl('UHF monopolu','ti',(-710,519,1200),(-710,519,1388),6)
