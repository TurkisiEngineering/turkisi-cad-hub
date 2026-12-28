"""KIZILİZ • AÇI stereo/lidar direği. Boyutlar mm, açık konum."""
X,Y,Z=650,330,1230
H=950
BASELINE=340
def build(m):
    head=Z+H
    pan=head-200
    g='BODY'
    def p(x,y,z): return (X+x,Y+y,z)
    def b(n,k,x,y,z,w,d,h): m.box(g,n,k,p(x,y,z),(w,d,h))
    def cy(n,k,y1,y2,z,r,ri=0): m.cyl(g,n,k,p(0,y1,z),p(0,y2,z),r,ri)
    def cz(n,k,z1,z2,r,ri=0): m.cyl(g,n,k,p(0,0,z1),p(0,0,z2),r,ri)
    def cx(n,k,x1,x2,y,z,r,ri=0): m.cyl(g,n,k,p(x1,y,z),p(x2,y,z),r,ri)
    b('Kilitli direk kaidesi','ti',12,0,1106,160,236,12)
    for s in (-1,1):
        for a in (-1,1):
            u,v=12+60*a,s*97
            m.cyl(g,'Kaide tutucusu','steel',p(u,v,1112),p(u,v,1121),8)
        b('Alt çatal','alu',0,73*s,1151,72,22,78)
        cy('Alt yatak dış yuvası','ti',62*s,84*s,Z,40,33)
        cy('Alt çapraz makaralı yatak','steel',62*s,84*s,Z,33,24)
        cy('Labirent toz dudağı','black',58*s,62*s,Z,35,25)
    cy('Katlama redüktörü','copper',-84,-107,Z,40)
    cy('Fırçasız kaldırma motoru','black',-107,-143,Z,32)
    cy('Açı algılayıcı','alu',-143,-150,Z,23)
    cy('Kama kilit gövdesi','black',84,102,Z,40)
    cy('Kilit yayı kapağı','copper',102,111,Z,28)
    cy('Sınır göstergesi','steel',111,117,Z,14)
    g='MAST'
    m.joint(g,'BODY',p(0,0,Z),(0,1,0),-90,0)
    cy('Hareketli içi boş mil','ti',-84,84,Z,24,15)
    cy('Göbek bileziği','alu',-58,58,Z,50,24)
    cz('Direk alt flanşı','ti',Z+50,Z+76,51,24)
    cz('Direk borusu','carbon',Z+76,pan-88,35,31.5)
    cz('Yalıtılmış servis kanalı','wire',Z+76,pan-88,10)
    for i,z in enumerate((Z+76,Z+250,pan-242,pan-106)):
        cz('Dairesel kelepçe','copper' if i in (0,3) else 'alu',z,z+18,42,35)
        b('Hat tespit kulağı','ti',0,-51,z+9,15,18,18)
    m.cyl(g,'Yedek veri demeti','wire',p(0,-66,Z+85),p(0,-66,pan-97),6)
    for z,s in ((Z+85,1),(pan-97,-1)):m.cyl(g,'Kablo koruyucu körük','gold',p(0,-66,z+s*9),p(0,-66,z+s*26),9,6)
    cz('Azimut adaptörü','alu',pan-88,pan-74,56,22)
    cz('Azimut redüktörü','black',pan-74,pan-20,69,22)
    cz('Azimut enkoder bandı','copper',pan-20,pan-12,68,22)
    cz('Dönüş yatağı','steel',pan-12,pan,65,22)
    g='PAN'
    m.joint(g,'MAST',p(0,0,pan),(0,0,1),-175,175)
    cz('Azimut çıkışı','ti',pan,pan+12,65,22)
    b('Çatal alt köprüsü','white',0,0,pan+26,65,510,28)
    b('Çatal nervürü','carbon',0,0,pan+46,57,410,12)
    for s in (-1,1):
        b('Eğim mesnedi','white',0,s*244,(pan+40+head-32)/2,52,22,head-pan-72)
        cy('Eğim yatağı','ti',s*233,s*255,head,32,17)
        cy('Toz sıyırıcı','black',s*230,s*233,head,28,18)
        cy('Eğim tahriki' if s<0 else 'Eğim enkoderi','copper',s*255,s*269,head,29)
        cy('Yanal muhafaza','black',s*269,s*282,head,21)
    g='TILT'
    m.joint(g,'PAN',p(0,0,head),(0,1,0),-40,65)
    for s in (-1,1):cy('Eğim kısa mili','steel',s*230,s*255,head,17,10)
    profile=[(-56,-49),(-37,-68),(27,-68),(42,-53),(42,53),(27,68),(-37,68),(-56,49)]
    m.poly(g,'Ortak optik tabla','white',[p(a,-230,head+h) for a,h in profile],(0,460,0))
    b('Optik siperlik','black',45,0,head,6,450,104)
    b('Üst ısıl örtü','gold',-5,0,head+70,59,408,4)
    b('Güneşlik','white',60,0,head+60,36,426,4)
    b('Güneşlik ayağı','white',45,0,head+55,6,426,6)
    b('Isıl arka taşıyıcı','ti',-59,0,head,6,392,86)
    for i in range(7):b('Radyatör çıkıntısı','black',-70,0,head+(i-3)*12,16,368,4)
    for s in (-1,1):
        y=s*BASELINE/2
        cx('Stereo lens yatağı','alu',48,58,y,head,45)
        cx('Odak grubu','black',58,80,y,head,41)
        cx('Tanı halkası','copper',80,87,y,head,42,30)
        cx('Optik başlık','ti',87,110,y,head,38,30)
        cx('Stereo odak camı','glass',80,92,y,head,29.9)
        cx('Koruyucu silis','cyan',95,98,y,head,30,25)
        for t in (-1,1):cx('Optik tabla tutucu','steel',48,53,s*211,head+t*40,4)
        cx('Yardımcı spektral kamera','ti',48,74,s*92,head,27)
        cx('Filtre yuvası','black',74,84,s*92,head,25,19)
        cx('Spektral filtre','glass',74,82,s*92,head,19)
        for t in (-1,1):cx('Kalibrasyon işareti','white',48,50,s*92,head+t*38,5)
    cx('Lidar tarama motoru','carbon',48,70,0,head,47)
    cx('Döner ayna muhafazası','alu',70,90,0,head,43)
    cx('Alıcı çerçevesi','copper',90,97,0,head,43,35)
    cx('Toz siperi','black',97,113,0,head,41,35)
    cx('Alıcı açıklığı','glass',90,102,0,head,35,14)
    cx('Verici izolasyonu','ti',90,104,0,head,14,10)
    cx('Lidar çıkış penceresi','cyan',90,106,0,head,10)
