"""Dip hazırlama istasyonu (k=0): banttan dip kesme, çekme ve mandren ucuna bırakma. Kaynak: US5624367A Şekil 7-15, INST 106.1, SB 228.1, SB 237.1.
Bilinen sapmalar: kam basınç açısı 31,6° (kaynak yarıçapları ve 90°'lik yasa birlikte ≤30° vermiyor); kam çıkıntısı R 650-678 arasında yarı genişlik 95,3 mm.
Çerçeve c: orijin DH mili ekseni, +x mandrene, +z yukarı. Mandren uç yüzü x=299. Zımba parçaları cP'de "ön ölü noktada" ölçüyle verilir."""
from iskelet import *
c=c_ist(T.M0,T.ACI_M[0],T.RS_DH); ZD=T.Z_DIP; XM=T.RS_DH-T.R_UC          # XM=299 mandren ucu
Yc=T.Y["dh_cekme"]; E,FZ=T.DH_EKS,T.DH_FAZ
# ---- ölçüler
STROK=44.5                          # Ö US5624367A Şekil 7-8 (44,5±1,5)
MAK=44.45; RM=MAK/2                 # Ö 43,8 ölçülen; 1¾ in takipçi seçildi
R_MIN=39.4; R_TOP=123.9             # Ö en küçük temas yarıçapı; ön+arka temas yarıçapı toplamı
RHO_ON=R_MIN+RM; RHO_AR=R_TOP-R_MIN+RM   # evde makara merkezi uzaklıkları (61,625 ve 106,725)
Z_UST,Z_ALT,Z_EKS=243.0,212.5,179.5 # Ö kam ve eksantrik orta düzlemleri
L_KOL=224.0                         # Ö 222±5
KAM_K=20.0                          # V kam kalınlığı (çizim ≈22; makara 22 mm'den dar)
D_CUBUK,D_ZIMBA=38.1,88.9           # H (SB 228.1 keçe kodu + Parker EPS 5370): 1,500 ve 3,500 in
D_TASLAK=T.D_MANDREN+2*T.DIP_ETEK   # H 73,4
D_KOVAN=60.8                        # H disk eteği 60,7 + 0,1 boşluk (sözleşme ≈60,6; kağıt sıkması modellenmedi)
X_BANT=256.5                        # H çekme kafasının ev yüzünden 2,3 mm ileri (Ö 2,6)
X_NERV=260.6                        # Ö mil ekseninden nervürlü yüze 260,6
X_CIKIS=282.0                       # V kovan çıkışı R353: dönen mandrenlere yer (patent çizimi 291,2)
X_KAFA=XM-T.T_DIP-STROK-.005       # H çekme kafası ön yüzü evde 254,2; tam strokta 298,7 (0,005 sayısal pay: temas hacmi çıkmasın)
X_ZIMBA=X_NERV-T.T_DIP              # H zımba yüzü ön ölü noktada 260,3
D_RULO,Z_RULO=33.0,ZD+107           # Ö Ø32-35; eksenden 107 yukarıda
ADIM=78.5                           # H 1,07 x taslak çapı (oran Ö, Şekil 5)
BANT_G=80.0                         # V taslak + 2x3,3 mm kenar (Şekil 5 oranı 1,26 düşük güvenli)
D_AVARA,Z_AVARA=40.0,640.0          # V
ILERI=ADIM/(math.pi*D_RULO)*360     # H besleme rulosunun çevrim başına dönüşü 272,6°
Q_ARKA,Q_ON=X_BANT-T.T_DIP/2-D_RULO/2,X_BANT+T.T_DIP/2+D_RULO/2
def zimba_yol(th):
    """zımbanın ön ölü noktaya göre yeri (krank-biyel, 0..-13,6)"""
    f=np.radians(np.asarray(th,float)-FZ); return E*np.cos(f)-np.sqrt(L_KOL**2-(E*np.sin(f))**2)-(E-L_KOL)
def bant_kesir(th): return T.ms((np.asarray(th,float)-225)/93)[0]          # T.Y['dh_web'] penceresi, birikimli 0..1
PO=float(zimba_yol(0)); EX,EY=E*T.cosd(-FZ),E*T.sind(-FZ)
cP=c.oteki((PO,0,0))
CIV=[(-130,-58),(135,-58),(-130,58),(135,58),(-130,0)]                   # V montaj cıvatası yerleri (5 adet: B)
KAIDE_ACIKLIK=[("daire",float(c.o[0]),float(c.o[1]),126.0),("kutu",c,(243.0,270.0),(-48.0,48.0))]+[("daire",float(c.p((x,y,0))[0]),float(c.p((x,y,0))[1]),13.0) for x,y in CIV]
IZIN=[]
def eksen(k,x=0,y=0,z=ZD): return k.oteki((x,y,z),(0,0,1),(1,0,0))          # yerel z = +x (çekme ekseni); x=yukarı
def dik(k,x): return k.oteki((x,0,ZD),(0,1,0),(1,0,0))                      # levha düzlemi: (y, z-ZD), +x yönünde uzar
def disli(z,m,al=20.0,bos=0.0):
    """evolvent dişli dış hattı (z diş, modül m); diş 0 +x yönünde"""
    r=z*m/2; rb=r*T.cosd(al); ra,rf=r+m,r-1.25*m; inv=lambda q:math.tan(q)-q; hb=math.pi/2/z+inv(math.radians(al))-bos/r; P=[]
    for i in range(z):
        a0=2*math.pi*i/z; R=np.linspace(max(rb,rf),ra,4); H=[hb-inv(math.acos(min(1,rb/q))) for q in R]
        P+=[(rf,a0-hb)]+[(q,a0-h) for q,h in zip(R,H)]+[(q,a0+h) for q,h in zip(R[::-1],H[::-1])]+[(rf,a0+hb)]
    return [(q*math.cos(a),q*math.sin(a)) for q,a in P]
def uzuv(m,ad,k,sabit=False):
    """uzuv bileşenini k'nin planda dönüklüğüyle açar; böylece kutular tek komutla (solid.box) yerel eksende çizilir"""
    m.uzuv(ad,"DH",sabit=sabit); m.komut("occurrence.move",occurrence=ad+":1",axis=[0,0,1],origin=fl(k.o),angle=math.atan2(k.x[1],k.x[0]),**({"move_grounded":True} if sabit else {}))
def kutu(m,ad,x,y,z,k=c,op="new",h=None):
    """yerel aralıklı prizma; k, açık uzvun dönüklüğüyle aynı olmalı"""
    q=[sorted(x),sorted(y),sorted(z)]; m.komut("solid.box",center=fl(k.p([(a+b)/2 for a,b in q])),**{n:float(b-a) for n,(a,b) in zip(("length","width","height"),q)},**m._op(ad,op,h)); return ad
def dortlu(m,ad,k,dy,dz,eks=((0,1,0),(0,0,1))):
    """gövdeyi 2x2 ızgarada çoğaltır (adlar ad, ad2, ad3, ad4)"""
    n=[f"{ad}{i}" for i in (2,3,4)]; m.komut("solid.pattern.rectangular",bodies=[ad],dir1=fl(k.v(np.array(eks[0])*np.sign(dy))),count1=2,spacing1=abs(float(dy)),dir2=fl(k.v(np.array(eks[1])*np.sign(dz))),count2=2,spacing2=abs(float(dz)),name=m._ad("desen"),body_names=n)
    for q in n: m.govdeler[q]=m.et
    return [ad]+n
def desen(m,ad,k,adet):
    """ad gövdesini (ya da gövdelerini) k ekseni etrafında çoğaltır; adlar ad, ad2, ad3..."""
    ad=ad if isinstance(ad,list) else [ad]; n=[f"{a}{i}" for i in range(2,adet+1) for a in ad]; m.komut("solid.pattern.circular",bodies=ad,axis=dict(origin=fl(k.o),dir=fl(k.z)),count=adet,angle="360 deg",name=m._ad("desen"),body_names=n)
    for q in n: m.govdeler[q]=m.et
    return ad+n
RK={}
def renk(ad,*g): RK.setdefault(ad,[]).extend(g)                            # renkler kur() sonunda tek seferde verilir
def yer_ac(m,hedef,araclar): m.birlestir(hedef,araclar,"cut",True)        # vida/saplama yuvası: araç gövde kalır
def yay(m,ad,k,r0,r1,z0,z1,n):
    """sarımlı görünen yay gövdesi"""
    h=(z1-z0)/n; P=[(r0,z0),(r1-.6,z0)]
    for i in range(n): P+=[(r1,z0+h*(i+.3)),(r1,z0+h*(i+.6))]+([(r0+.8,z0+h*(i+.95))] if i<n-1 else [])
    return m.donel(ad,k,P+[(r1-.6,z1),(r0,z1)])
def konik_rulman(m,ad,z0,yon,dis_uzuv,ic_uzuv):
    """57,15x96,84x21 konik makaralı yatak (V: 387A/382A ölçüsü, mil çapı Ö 57-62)"""
    k=c.oteki((0,0,z0),(1,0,0),(0,0,yon)); m.ac(dis_uzuv); m.donel(ad+"_dis",k,[(48.42,0),(48.42,17),(40.6,17),(44.6,0)])
    m.ac(ic_uzuv); m.donel(ad+"_ic",k,[(28.575,0),(37.6,0),(37.6,1.4),(36.9,1.4),(33.5,17.6),(35.4,17.6),(35.4,21),(28.575,21)]); m.donel(ad+"_makara",k,[(37.0,1.6),(44.0,1.6),(40.45,16.9),(33.8,16.9)])
    renk("celik",ad+"_dis",ad+"_ic"); renk("takim",ad+"_makara")

def sabit(m):
    uzuv(m,"DH_sabit",c,sabit=True)
    # montaj kaidesi: 5 adet 1/2-13 cıvata (B INST 106.1); biçimi V
    A="DH_montaj_kaidesi"; kutu(m,A,(-150,150),(-80,80),(0,17),c); kutu(m,None,(-105,120),(-68,68),(16,105),c,"join",A); kutu(m,None,(-150,150),(-82,82),(104,119),c,"join",A)
    kutu(m,None,(-93,108),(-56,56),(17,104),c,"cut",A); m.sil(None,124,(0,0,-61.5),(0,0,1),91.5,c,"join",A); m.delik(A,72,(0,0,-63),(0,0,1),190,c); m.delik(A,96.84,(0,0,-63),(0,0,1),33,c)
    kutu(m,None,(-62,78),(-90,90),(34,90),c,"cut",A); kutu(m,None,(-110,125),(-36,36),(34,90),c,"cut",A); m.yuvarla(A,[(x,y,8) for x in (-150,150) for y in (-80,80)],12,c)
    CV=[(0,-31.7),(6.35,-31.7),(6.35,17),(13.5,17),(13.5,19.5),(10.5,19.5),(10.5,28),(0,28)]; m.donel("DH_kaide_civata",c.oteki((-130,-58,0)),CV); G=dortlu(m,"DH_kaide_civata",c,265,116,((1,0,0),(0,1,0)))+[m.donel("DH_kaide_civata5",c.oteki((-130,0,0)),CV)]
    yer_ac(m,A,G); m.donel("DH_alt_kapak",c.oteki((0,0,-61.5)),[(30,0),(48.3,0),(48.3,6),(38,6),(30,2.5)])
    # döküm gövde: genişlik 166, alt yüz Z119, boy 235 (Ö Şekil 7, 15). Kam çıkıntısı çizimde 213; bölge sınırı için 190,6
    B="DH_govde"; kutu(m,B,(-194,201),(-83,83),(119,345),c); m.sil(None,190.6,(0,0,119),(0,0,1),226,c,"join",B); kutu(m,None,(200,243),(-85,85),(ZD-75,ZD+75),c,"join",B)
    kutu(m,None,(-160,140),(-73,73),(130,335),c,"cut",B); m.sil(None,174.6,(0,0,130),(0,0,1),205,c,"cut",B); kutu(m,None,(-95,122),(-54,54),(334,346),c,"cut",B)
    m.sil(None,124,(-150,0,ZD),(-1,0,0),20,c,"join",B); m.sil(None,122,(0,0,129),(0,0,1),25,c,"join",B); m.delik(B,96.84,(0,0,130.5),(0,0,1),30,c); m.delik(B,72,(0,0,118),(0,0,1),20,c)
    m.delik(B,100,(-195,0,ZD),(1,0,0),390,c); kutu(m,None,(-195,-155),(-63,63),(146,204),c,"cut",B)
    m.delik(B,146,(190.5,0,ZD),(1,0,0),60,c); kutu(m,None,(204,244),(-46,46),(ZD-80,ZD+80),c,"cut",B)      # zımba başlığı boşluğu, toz açıklıkları 174
    m.yuvarla(B,[(-194,y,230) for y in (-83,83)],12,c)
    K="DH_ust_kapak"; kutu(m,K,(-104,131),(-63,63),(345,353),c); m.donel("DH_kapak_vida",c.oteki((-99.5,-58.5,0)),[(0,336.5),(3,336.5),(3,353),(5.5,353),(5.5,358),(0,358)]); V=dortlu(m,"DH_kapak_vida",c,226,117,((1,0,0),(0,1,0)))
    # zımba dönme engeli makaraları 178 ve çekme makaraları 182
    k=c.oteki((0,-26.05,0)); m.boru("DH_engel_makara",26,10.1,(0,0,318),(0,0,1),14,k); m.donel("DH_engel_saplama",k,[(0,316),(7,316),(7,317.8),(5,317.8),(5,332.2),(7,332.2),(7,345),(5,345),(5,353),(9,353),(9,361),(5,361),(5,364),(0,364)])
    desen(m,["DH_engel_makara","DH_engel_saplama"],c,2); S=["DH_engel_saplama","DH_engel_saplama2"]
    yer_ac(m,K,S+V); yer_ac(m,B,V)
    k=c.oteki((-91,0,263.02),(1,0,0),(0,1,0)); m.boru("DH_cekme_engel_makara",26,10.1,(0,0,50),(0,0,1),14,k); m.donel("DH_cekme_engel_saplama",k,[(0,48),(7,48),(7,49.8),(5,49.8),(5,64.2),(7,64.2),(7,73),(5,73),(5,83),(10,83),(10,84.8),(0,84.8)])
    m.komut("solid.pattern.rectangular",bodies=["DH_cekme_engel_makara","DH_cekme_engel_saplama"],dir1=[0,0,-1],count1=2,spacing1=42.04,name=m._ad("desen"),body_names=["DH_cekme_engel_makara2","DH_cekme_engel_saplama2"])
    for q in ("DH_cekme_engel_makara2","DH_cekme_engel_saplama2"): m.govdeler[q]=m.et
    yer_ac(m,B,["DH_cekme_engel_saplama","DH_cekme_engel_saplama2"])
    m.boru("DH_burc_on",100,89.0,(140,0,ZD),(1,0,0),48,c); m.boru("DH_kece_zimba",100,89.2,(188,0,ZD),(1,0,0),2.4,c); m.boru("DH_burc_arka",100,89.0,(-193,0,ZD),(1,0,0),43,c)
    # arka kapak 580 mm toplam boyu verir (Ö)
    R="DH_arka_kapak"; kutu(m,R,(-288,-198),(-76,76),(135,332),c); kutu(m,None,(-199,-194),(-83,83),(125,342),c,"join",R); kutu(m,None,(-283,-193),(-71,71),(140,327),c,"cut",R); m.yuvarla(R,[(-288,y,230) for y in (-76,76)],10,c)
    # kalıp bloğu 180 mm geniş (Ö): arka levha, ön levha, kesici halka 162, şekillendirme kovanı 84
    A1,A2="DH_kalip_arka","DH_kalip_on"; h=75; dk=lambda x:dik(c,x)
    m.profil(A1,dk(243),[(-90,-h),(90,-h),(90,h),(-90,h)],12.7,[(0,0,74.8)]); m.profil(A2,dk(255.7),[(-90,-h),(90,-h),(90,h),(-90,h)],19.3,[(0,0,81)])
    kutu(m,None,(255,257.3),(-41.5,41.5),(ZD-80,ZD+80),c,"cut",A2); m.delik(A2,100.1,(255,0,ZD),(1,0,0),16,c); kutu(m,None,(253.5,256),(-41.5,41.5),(ZD-76,ZD-66),c,"cut",A1)
    k=eksen(c); m.donel("DH_kesici_halka",k,[(D_TASLAK/2,256.95),(50,256.95),(50,265),(D_TASLAK/2,265)])
    q=D_KOVAN/2; F="DH_sekillendirme_kovani"; m.donel(F,k,[(q,X_NERV+1),(36.6,X_NERV+1),(36.6,265),(49.9,265),(49.9,271),(40,271),(40,X_CIKIS),(q,X_CIKIS)])
    P=[]
    for i in range(40):                                                     # 40 nervür, 9° adım (Ö Şekil 12)
        a=math.radians(9*i); g,n=math.radians(1.55),math.radians(2.0); P+=[(36.5*math.cos(a-g),36.5*math.sin(a-g)),(36.5*math.cos(a+g),36.5*math.sin(a+g)),(31.6*math.cos(a+n),31.6*math.sin(a+n)),(31.6*math.cos(a+math.radians(7)),31.6*math.sin(a+math.radians(7)))]
    m.profil(None,dk(X_NERV),P,1.5,[(0,0,61.6)],"join",F)
    m.donel("DH_kalip_civata",c.oteki((0,72,ZD+58),(0,0,1),(1,0,0)),[(0,212),(6,212),(6,275),(9.5,275),(9.5,281.5),(0,281.5)]); G=dortlu(m,"DH_kalip_civata",c,-144,-116)
    m.donel("DH_kovan_vida",eksen(c,0,0,ZD+45.5),[(0,266),(2.4,266),(2.4,271.5),(4.4,271.5),(4.4,274.8),(0,274.8)]); W=desen(m,"DH_kovan_vida",k,3)
    yer_ac(m,A2,G+W); yer_ac(m,A1,G); yer_ac(m,B,G); yer_ac(m,F,W)
    # bant kılavuz dudakları 158
    zt=ZD+h; kutu(m,"DH_dudak_arka",(254.3,255.8),(-46,46),(zt,zt+13),c); kutu(m,None,(240,255),(-46,46),(zt,zt+3),c,"join","DH_dudak_arka"); kutu(m,"DH_dudak_on",(257.2,258.7),(-46,46),(zt,zt+13),c); kutu(m,None,(258,273),(-46,46),(zt,zt+3),c,"join","DH_dudak_on")
    for g,x in (("DH_dudak_arka",247),("DH_dudak_on",266)):
        for y in (-34,34): m.sil(None,8,(x,y,zt+2.5),(0,0,1),3.5,c,"join",g)
    # rulo yan levhaları ve avara direği (V)
    N=[(222,zt),(281.5,zt),(281.5,zt+44),(268,zt+50),(252,zt+50),(249,zt+70),(249,Z_AVARA+16),(224,Z_AVARA+16),(224,zt+70)]
    for g,y0 in (("DH_rulo_levha_sag",-59),("DH_rulo_levha_sol",51)):
        m.profil(g,c.oteki((0,y0+8,0),(1,0,0),(0,-1,0)),N,8,[(Q_ARKA,Z_RULO,12.1),(Q_ON,Z_RULO,12.1),(X_BANT-.15-D_AVARA/2,Z_AVARA,12.1)])
        y1,y2=(-75,-58) if y0<0 else (58,75); kutu(m,None,(224,280),(y1,y2),(zt,zt+8),c,"join",g)
        for x in (232,272): m.sil(None,12,(x,(y1+y2)/2+(-3 if y0<0 else 3),zt+7),(0,0,1),7,c,"join",g)
    for i,z in enumerate((450.0,590.0)): m.sil(f"DH_direk_bag{i+1}",14,(234,-51,z),(0,1,0),102,c)
    # servo motor (B: bazı PMC makinelerinde dip bandı DKS servo; bu makinede varsayım) ve kayış
    mx,mz=188.0,388.0; kutu(m,"DH_servo",(mx-28,mx+28),(-48,56),(mz-28,mz+28),c); kutu(m,None,(mx-22,mx+22),(-66,-47),(mz-22,mz+22),c,"join","DH_servo")
    kutu(m,"DH_servo_ayak",(mx-31,mx+12.5),(56,64),(345,mz+30),c); kutu(m,None,(mx+12,mx+31),(56,64),(352,mz+30),c,"join","DH_servo_ayak"); kutu(m,None,(mx-31,mx+12.5),(63,82),(345,353),c,"join","DH_servo_ayak"); m.delik("DH_servo_ayak",24,(mx,50,mz),(0,1,0),20,c)
    def kayis(r):
        a,b=np.array([mx,mz]),np.array([Q_ARKA,Z_RULO]); f=math.atan2(*(b-a)[::-1]); L=[]
        for o,s in ((b,f-math.pi/2),(a,f+math.pi/2)): L+=[tuple(o+r*np.array([math.cos(s+t),math.sin(s+t)])) for t in np.linspace(0,math.pi,17)]
        return L
    k=c.oteki((0,81,0),(1,0,0),(0,-1,0)); m.profil("DH_kayis",k,kayis(17.3),8); m.profil(None,c.oteki((0,82,0),(1,0,0),(0,-1,0)),kayis(15.15),10,op="cut",h="DH_kayis")
    # hurda oluğu (V): kaideden geçer
    O="DH_hurda_olugu"; kutu(m,O,(245,268),(-46,46),(-70,60),c); kutu(m,None,(234,281),(-62,62),(0,5),c,"join",O); kutu(m,None,(247,266),(-44,44),(-71,61),c,"cut",O); k=c.oteki((0,46,0),(1,0,0),(0,-1,0))
    m.profil(None,k,[(245,59),(247,59),(240,95),(238,95)],92,op="join",h=O); m.profil(None,k,[(266,59),(268,59),(275,95),(273,95)],92,op="join",h=O)
    # dip bandı: eksende ve altında kesilmiş delikler (duran iş parçası)
    t=T.T_DIP/2; x0,r0=X_BANT-t-D_AVARA/2,D_AVARA/2; aa=np.radians(np.linspace(0,100,15)); dis=[(x0+(r0+2*t)*math.cos(a),Z_AVARA+(r0+2*t)*math.sin(a)) for a in aa]; ab=(aa[1:]+aa[:-1])/2; ri=r0/math.cos(aa[1]/2); ic=[(x0+ri*math.cos(a),Z_AVARA+ri*math.sin(a)) for a in ab]; u=np.array([-math.sin(aa[-1]),math.cos(aa[-1])])*55
    m.profil("DH_dip_bandi",c.oteki((0,BANT_G/2,0),(1,0,0),(0,-1,0)),[(X_BANT+t,-66)]+dis+[tuple(np.array(dis[-1])+u),(x0+r0*math.cos(aa[-1])+u[0],Z_AVARA+r0*math.sin(aa[-1])+u[1])]+ic[::-1]+[(X_BANT-t,-66)],BANT_G)
    for i in range(4): m.delik("DH_dip_bandi",D_TASLAK,(X_BANT-5,0,ZD-i*ADIM),(1,0,0),10,c)
    renk("dokum",A,"DH_arka_kapak","DH_alt_kapak"); renk("mavi",B); m.renk("cam",K,opak=.45); renk("bronz","DH_burc_on","DH_burc_arka"); renk("siyah","DH_kece_zimba","DH_servo","DH_kayis"); renk("alu","DH_servo_ayak","DH_rulo_levha_sag","DH_rulo_levha_sol","DH_hurda_olugu","DH_dudak_arka","DH_dudak_on","DH_direk_bag1","DH_direk_bag2")
    renk("celik",A1,A2,"DH_engel_makara","DH_engel_makara2","DH_cekme_engel_makara","DH_cekme_engel_makara2"); renk("takim","DH_kesici_halka",F); renk("kagit","DH_dip_bandi")
    renk("siyah","DH_kaide_civata",*[f"DH_kaide_civata{i}" for i in range(2,6)],*G,*W,*V,"DH_engel_saplama","DH_engel_saplama2","DH_cekme_engel_saplama","DH_cekme_engel_saplama2")

def mil(m):
    n=ist_mil(m,"DH",c,-255,-59.5,40,"DH"); g=n+"_govde"
    m.sil(None,57.15,(0,0,-60),(0,0,1),229.5,c,"join",g); m.sil(None,65,(EX,EY,169),(0,0,1),22,c,"join",g); m.sil(None,50,(0,0,190),(0,0,1),48,c,"join",g)     # eksantrik mille tek parça
    m.boru("DH_ara_burc",68,57.15,(0,0,151.6),(0,0,1),17.4,c); m.boru("DH_eks_rulman_ic",76,65,(EX,EY,170.5),(0,0,1),18,c); m.boru("DH_kam_ara_alt",62,50,(0,0,191),(0,0,1),Z_ALT-KAM_K/2-191,c)
    e1,_=plaka_kam(m,"DH_kam_ust",c.oteki((0,0,Z_UST-KAM_K/2)),lambda t:RHO_ON+Yc(t),0,RM,KAM_K,50,N=360); m.delik("DH_kam_ust",63,(0,0,238),(0,0,1),20,c)
    plaka_kam(m,"DH_kam_alt",c.oteki((0,0,Z_ALT-KAM_K/2)),lambda t:RHO_AR-Yc(t),180,RM,KAM_K,50,N=360); m.boru("DH_kam_ara_ust",72,50,(0,0,Z_ALT+KAM_K/2),(0,0,1),Z_UST-Z_ALT-KAM_K,c)
    m.donel("DH_mil_ucu_civata",c,[(0,215),(8,215),(8,238),(31,238),(31,242),(15,242),(15,251),(0,251)]); yer_ac(m,g,["DH_mil_ucu_civata"])
    konik_rulman(m,"DH_yatak_ust",151.5,-1,"DH_sabit",n); konik_rulman(m,"DH_yatak_alt",-51,1,"DH_sabit",n)
    renk("celik",g,"DH_eks_rulman_ic","DH_ara_burc"); renk("kam","DH_kam_ust","DH_kam_alt","DH_kam_ara_ust","DH_kam_ara_alt"); renk("siyah","DH_mil_ucu_civata"); return e1

def cekme(m,e1):
    uzuv(m,"DH_cekme",c); R="DH_cekme_mili"; m.sil(R,D_CUBUK,(-250,0,ZD),(1,0,0),X_KAFA-23+250,c); kutu(m,None,(-137,90),(-25,25),(240,255),c,"cut",R); kutu(m,None,(-137,90),(-25,25),(279,290),c,"cut",R)
    B="DH_cekme_blok"; kutu(m,B,(-RHO_AR-20,-RHO_AR+20),(-24,24),(224.5,255),c); kutu(m,None,(-139,-87),(23,66),(234,250),c,"join",B)          # blok 180 ve yan kolu
    for g,x,z in (("on",RHO_ON,Z_UST),("arka",-RHO_AR,Z_ALT)):
        k=c.oteki((x,0,0)); m.boru(f"DH_makara_{g}",MAK,19.05,(0,0,z-11),(0,0,1),22,k); z1=z+11
        m.donel(f"DH_makara_saplama_{g}",k,[(0,z-12),(15,z-12),(15,z-11),(9.525,z-11),(9.525,z1),(12.5,z1),(12.5,z1+1),(9.525,z1+1),(9.525,279),(14,279),(14,289),(9.525,289),(9.525,292),(0,292)])
    yer_ac(m,R,["DH_makara_saplama_on","DH_makara_saplama_arka"]); yer_ac(m,B,["DH_makara_saplama_arka"])
    a=eksen(c); H="DH_cekme_kafasi"; f=X_KAFA; m.donel(H,a,[(0,f-23),(20.5,f-23),(30,f-13),(30,f),(12.5,f),(12.5,f-2),(0,f-2)])           # ön kenar 13, konik arka 10 (Ö)
    m.donel("DH_cekme_kafa_civata",a,[(0,f-60),(8,f-60),(8,f-16),(12,f-16),(12,f-2),(0,f-2)]); yer_ac(m,H,["DH_cekme_kafa_civata"]); yer_ac(m,R,["DH_cekme_kafa_civata"])
    m.kayma("J_DH_cekme","DH_sabit","DH_cekme",(0,0,ZD),(1,0,0),c); m.kam_bag("J_mil_DH","J_DH_cekme",e1,(RHO_ON,0,Z_UST),RM,"DH_cekme",(1,0,0),c)
    renk("turuncu",B); renk("celik",R,"DH_makara_on","DH_makara_arka"); renk("takim",H); renk("siyah","DH_makara_saplama_on","DH_makara_saplama_arka","DH_cekme_kafa_civata")
    # iş parçası: çekilmiş dip (dış Ø60,7, etek 6,35, geriye bakar). Ayrı uzuv: koordinatör θ 150..399 arasında gizleyebilir
    uzuv(m,"DH_dip",c); q=T.D_MANDREN/2; t=T.T_DIP; m.donel("DH_dip_disk",a,[(0,f),(q-t,f),(q-t,f+t-T.DIP_ETEK),(q,f+t-T.DIP_ETEK),(q,f+t),(0,f+t)]); renk("kagit","DH_dip_disk")
    m.kayma("J_DH_dip","DH_sabit","DH_dip",(X_KAFA,0,ZD),(1,0,0),c); m.bagla("J_DH_cekme","J_DH_dip",1)

def zimba(m):
    uzuv(m,"DH_zimba",c); k=cP; a=eksen(k); G="DH_zimba_gomlek"
    m.sil(G,D_ZIMBA,(-211,0,ZD),(1,0,0),432,k); m.sil(None,134,(205.6,0,ZD),(1,0,0),11.4,k,"join",G); m.delik(G,48,(-212,0,ZD),(1,0,0),434,k); m.delik(G,64,(-141,0,ZD),(1,0,0),281,k)
    kutu(m,None,(-142.5,141.5),(-50,50),(215,257),k,"cut",G); kutu(m,None,(45,128),(-15,15),(285,315),k,"cut",G); kutu(m,None,(-126,-48),(-15,15),(285,315),k,"cut",G); kutu(m,None,(-34,34),(-14,14),(309,315),k,"cut",G)   # kam açıklığı, cıvata pencereleri
    m.boru("DH_ic_burc_on",47.98,38.2,(146,0,ZD),(1,0,0),67,k); m.boru("DH_ic_burc_arka",47.98,38.2,(-209,0,ZD),(1,0,0),51,k); m.boru("DH_kece_cekme",48,38.3,(213.2,0,ZD),(1,0,0),7,k)
    kutu(m,"DH_engel_blok",(-32,32),(-13,13),(309,334),k); V=[]
    for i,x in enumerate((-23,23)): g=f"DH_engel_blok_vida{i+1}"; m.donel(g,k.oteki((x,0,0)),[(0,300),(4,300),(4,326),(6.5,326),(6.5,334),(0,334)]); V.append(g)
    yer_ac(m,"DH_engel_blok",V); yer_ac(m,G,V)
    # zımba halkası 96: kare flanş 1,47 x çap, yükseklik ≈0,59 x çap, iki toz penceresi (Ö SB 237.1)
    Z="DH_zimba_halkasi"; f=X_ZIMBA; r=D_TASLAK/2-.05; h,p=54.0,42.0; m.profil(Z,dik(k,217),[(-h,-p),(-p,-h),(p,-h),(h,-p),(h,p),(p,h),(-p,h),(-h,p)],12.5)
    m.donel(None,a,[(0,229),(r,229),(r,f),(30.5,f),(30.5,f-14),(33,f-16.5),(33,229.4),(0,229.4)],"join",Z); m.delik(Z,38.8,(216,0,ZD),(1,0,0),15,k); m.delik(Z,89,(216,0,ZD),(1,0,0),5,k); kutu(m,None,(230.5,241.5),(-14,14),(ZD-45,ZD+45),k,"cut",Z)
    m.donel("DH_zimba_vida",k.oteki((0,42.3,ZD+42.3),(0,0,1),(1,0,0)),[(0,207),(5,207),(5,219.5),(8,219.5),(8,229.4),(0,229.4)]); V=desen(m,"DH_zimba_vida",a,4); yer_ac(m,Z,V); yer_ac(m,G,V)
    # arka plaka 134, pim 136
    P="DH_arka_plaka"; xp=E-L_KOL; m.profil(P,dik(k,-232),[(-52,-42),(-34,-60),(34,-60),(52,-42),(52,34),(34,52),(-34,52),(-52,34)],29,[(0,0,42)]); m.delik(P,D_ZIMBA,(-211,0,ZD),(1,0,0),12,k)
    m.donel("DH_plaka_vida",k.oteki((0,24.4,ZD+24.4),(0,0,1),(1,0,0)),[(0,-196),(4,-196),(4,-232),(7,-232),(7,-240),(0,-240)]); V=desen(m,"DH_plaka_vida",a,4); yer_ac(m,P,V); yer_ac(m,G,V)
    m.donel("DH_pim",k.oteki((xp,0,0)),[(0,219),(12.5,219),(12.5,170),(17,170),(17,166.5),(10,166.5),(10,158),(0,158)]); yer_ac(m,P,["DH_pim"]); m.boru("DH_pim_rulman_ic",31,25,(xp,0,172),(0,0,1),15,k)
    m.kayma("J_DH_zimba","DH_sabit","DH_zimba",(0,0,ZD),(1,0,0),c)
    renk("turuncu",G,P); renk("bronz","DH_ic_burc_on","DH_ic_burc_arka"); renk("siyah","DH_kece_cekme","DH_engel_blok_vida1","DH_engel_blok_vida2"); renk("takim",Z); renk("celik","DH_engel_blok","DH_pim","DH_pim_rulman_ic")

def kol(m):
    """biyel 126: ön parça 142, arka parça 144, iki yaylı aşırı yük cıvatası 90 mm arayla"""
    xp=EX-math.sqrt(L_KOL**2-EY**2); k=c.oteki((EX,EY,0),(xp-EX,-EY,0)); L=L_KOL; z0,z1=Z_EKS-11,Z_EKS+11
    uzuv(m,"DH_kol",k); A,B="DH_kol_on","DH_kol_arka"; m.sil(A,117.8,(0,0,z0),(0,0,1),22,k); m.profil(None,k.oteki((0,0,z0)),[(20,-55),(62,-36),(L-41,-34),(L-41,34),(62,36),(20,55)],22,op="join",h=A); kutu(m,None,(L-42,L-28),(-56,56),(z0,z1),k,"join",A); m.delik(A,100,(0,0,z0-1),(0,0,1),24,k)
    kutu(m,B,(L-28,L-14),(-56,56),(z0,z1),k); m.profil(None,k.oteki((0,0,z0)),[(L-27.5,-36)]+[(L+36*math.sin(a),-36*math.cos(a)) for a in np.linspace(0,math.pi,25)]+[(L-27.5,36)],22,op="join",h=B); m.delik(B,52,(L,0,z0-1),(0,0,1),24,k)
    q=k.oteki((0,-45,Z_EKS),(0,0,1),(1,0,0)); m.donel("DH_yayli_civata",q,[(0,L-50),(9.5,L-50),(9.5,L-42),(6,L-42),(6,L+30),(0,L+30)]); yay(m,"DH_asiri_yuk_yayi",q,6.3,8.7,L-14,L+12,5); m.boru("DH_yay_somunu",19,12,(L+12,-45,Z_EKS),(1,0,0),14,k)
    desen(m,["DH_yayli_civata","DH_asiri_yuk_yayi","DH_yay_somunu"],k.oteki((0,0,Z_EKS),(0,0,1),(1,0,0)),2); V=["DH_yayli_civata","DH_yayli_civata2"]
    for y in (-45,45): m.delik([A,B],12.4,(L-45,y,Z_EKS),(1,0,0),34,k)
    m.boru("DH_eks_rulman_dis",100,89,(0,0,Z_EKS-9),(0,0,1),18,k); m.donel("DH_eks_rulman_bilya",k.oteki((0,0,Z_EKS)),[(38.1,-2.5),(40,-5),(42.5,-5),(44.4,-2.5),(44.4,2.5),(42.5,5),(40,5),(38.1,2.5)])
    m.boru("DH_pim_rulman_dis",52,45,(L,0,Z_EKS-7.5),(0,0,1),15,k); m.donel("DH_pim_rulman_bilya",k.oteki((L,0,Z_EKS)),[(15.6,-1.8),(17.5,-4),(20.5,-4),(22.4,-1.8),(22.4,1.8),(20.5,4),(17.5,4),(15.6,1.8)])
    m.donme("J_DH_kol_eks","Mil_DH","DH_kol",(EX,EY,Z_EKS),(0,0,1),c,x=(1,0,0)); m.donme("J_DH_kol_pim","DH_kol","DH_zimba",(xp,0,Z_EKS),(0,0,1),c,x=(1,0,0))
    renk("yesil",A,B); renk("celik","DH_eks_rulman_dis","DH_pim_rulman_dis"); renk("takim","DH_eks_rulman_bilya","DH_pim_rulman_bilya"); renk("siyah",*V,"DH_yay_somunu","DH_yay_somunu2"); renk("sari","DH_asiri_yuk_yayi","DH_asiri_yuk_yayi2")

KS=50.0                             # bant sapma kamı ölçeği (yalnız kinematik yardımcı, mm)
def besleme(m):
    """bant ruloları: ortalama hız taşıyıcıda (J_ana oranı), aralıklı hareketin sapması gizli yasa eskizinden"""
    z=-300.0; k=c.oteki((0,0,z)); y=T.Yasa([(225,0),(318-1e-6,1)]); th=np.concatenate([np.arange(0,225,7.5),225+93*np.arange(0,62)/62,318+np.arange(0,42,7.0)]); r=80+KS*(bant_kesir(th)-th/360); a=np.radians(-th)
    m.ac("Mil_DH"); m.eskiz("DH_yasa_bant",k); m.komut("sketch.spline.fit_point",points=[fl(q) for q in np.stack([r*np.cos(a),r*np.sin(a)],1)],periodic=True); m.komut("sketch.finish")
    uzuv(m,"DH_katir_bant",c); m.kayma("J_DH_katir_bant","Sase","DH_katir_bant",(80,0,0),(1,0,0),k); m.kam_bag("J_mil_DH","J_DH_katir_bant","DH_yasa_bant",(80,0,0),0,"DH_katir_bant",(1,0,0),k)
    d=disli(33,1.0)
    for ad,x,zz,cap,yon in (("rulo1",Q_ARKA,Z_RULO,D_RULO,1),("rulo2",Q_ON,Z_RULO,D_RULO,-1),("avara",X_BANT-T.T_DIP/2-D_AVARA/2,Z_AVARA,D_AVARA,1),("servo_kasnak",188.0,388.0,D_RULO,1)):
        don=yon*ADIM/(math.pi*cap)*360; q=c.oteki((x,0,zz),(1,0,0),(0,1,0)); t="DH_tasiyici_"+ad; g="DH_"+ad
        m.uzuv(t,"DH"); m.donme("J_"+t,"Sase",t,(0,0,0),(0,0,1),q); m.bagla("J_ana","J_"+t,don/360); m.uzuv(g,"DH"); r=cap/2
        if ad=="servo_kasnak": m.donel(g+"_govde",q,[(0,58),(7,58),(7,72.5),(15,72.5),(15,81.5),(7,81.5),(7,84),(0,84)]); renk("celik",g+"_govde")
        elif ad=="avara": m.donel(g+"_govde",q,[(0,-60),(6,-60),(6,-49),(r+4,-49),(r+4,-41),(r,-41),(r,41),(r+4,41),(r+4,49),(6,49),(6,60),(0,60)]); renk("alu",g+"_govde")
        else:
            son=[(6,59.5),(6,72.5),(15,72.5),(15,81.5),(6,81.5),(6,84),(0,84)] if ad=="rulo1" else [(6,72),(0,72)]
            m.donel(g+"_govde",q,[(0,-61),(6,-61),(6,-49),(r,-49),(r,49),(6,49)]+son); m.profil(g+"_disli",q.oteki((0,0,60)),d,10,[(0,0,12)]); renk("siyah",g+"_govde"); renk("celik",g+"_disli")
        m.donme("J_"+g,t,g,(0,0,0),(0,0,1),q); m.bagla("J_DH_katir_bant","J_"+g,don/KS)

def kur(m):
    RK.clear(); m.grup("DH"); sabit(m); e1=mil(m); cekme(m,e1); zimba(m); kol(m); besleme(m)
    for ad,g in RK.items(): m.renk(ad,*g)

BILGI=("Dip hazırlama istasyonu, banttan Ø73,4 taslak keser, kenarını 6,35 mm eteğe çeker ve dibi mandren ucuna bırakır. Bütün hareket 1:1 dikey milden gelir. "
"Mil üstündeki iki eşlenik kam çekme milini 44,5 mm sürer: üst kam ön makarayı iter (ileri), alt kam arka makarayı iter (geri). Aynı milin 6,8 mm eksantriği biyel ile kesme zımbasını 13,6 mm götürüp getirir; biyel iki yaylı cıvatayla aşırı yükte ayrılır. "
"Bant, zımba geri çekilmişken (θ 225-318) iki ruloyla bir adım iner, delikli hurda oluktan kaide altına gider. Düzen ve oranlar US5624367A Şekil 7-15'ten, mil çapları SB 228.1 keçe kodlarından, eksen yüksekliği INST 106.1'den. Faz açıları, kaide biçimi, bant sürücüsü ve oluk varsayımdır.")
_K="US5624367A"
def _dv(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
DV=[
_dv("DH-01","çekme ekseni yüksekliği",266.827,.01,"mm","B","INST 106.1 s.2 (10,500+0,005 in)","DH_cekme_mili silindir ekseni Z"),
_dv("DH-02","çekme stroku",44.5,.01,"mm","Ö",_K+" Şekil 7-8 (±1,5)","J_DH_cekme θ=120 eksi θ=0"),
_dv("DH-03","çekme yasası sapması",0,.01,"mm","H","T.Y['dh_cekme']","J_DH_cekme ile yasa farkı, 20+ açı"),
_dv("DH-04","üst kam en küçük/en büyük yarıçapı",(39.4,83.9),.02,"mm","Ö",_K+" Şekil 7-8: 39,4 / 84,4","DH_kam_ust yan yüzü"),
_dv("DH-05","ön+arka temas yarıçapı toplamı",123.9,.02,"mm","Ö",_K+" Şekil 7-8","DH_makara_on/arka eksen aralığı 168,35 - 44,45"),
_dv("DH-06","kam basınç açısı (en büyük)",31.6,.2,"°","H","yasa ve temas yarıçapından; ≤30° kuralını 1,6° aşar","üst kam θ=53,5; alt kam 31,4°"),
_dv("DH-07","kam merkez eğrisi dışbükey eğrilik yarıçapı",54.3,.5,"mm","H","sc.egrilik; makara yarıçapı 22,2","üst 54,3 alt 54,8"),
_dv("DH-08","zımba stroku",13.6,.01,"mm","Ö",_K+" Şekil 8-14, eksantrik 6,8","J_DH_zimba θ=30 eksi θ=210"),
_dv("DH-09","biyel boyu",224.0,.01,"mm","Ö",_K+" Şekil 14 (222±5)","J_DH_kol_eks - J_DH_kol_pim eksen aralığı"),
_dv("DH-10","çekme mili çapı",38.1,.01,"mm","H","SB 228.1 keçe kodu + Parker EPS 5370","DH_cekme_mili"),
_dv("DH-11","zımba gömleği çapı",88.9,.01,"mm","H","SB 228.1 keçe kodu + Parker EPS 5370","DH_zimba_gomlek"),
_dv("DH-12","taslak çapı (kesici halka deliği)",73.4,.02,"mm","H","60,7+2x6,35","DH_kesici_halka delik"),
_dv("DH-13","zımba-kesici halka çap boşluğu",.10,.02,"mm","V","karton kesme boşluğu varsayımı","DH_zimba_halkasi / DH_kesici_halka"),
_dv("DH-14","kovan deliği",60.8,.02,"mm","H","disk 60,7 + 0,1 boşluk","DH_sekillendirme_kovani"),
_dv("DH-15","tam strokta disk yüzü - mandren ucu",0,.02,"mm","H","kafa yüzü x=298,695 + 0,30 karton (0,005 sayısal pay)","DH_dip_disk ile REF_mandren0 aralığı θ=120"),
_dv("DH-16","kovan çıkışı - mandren ucu",17.0,.02,"mm","V","R≥353 bölge sınırı; çizimde 7,7-13,9","DH_sekillendirme_kovani ön yüzü x=282"),
_dv("DH-17","nervür sayısı",40,0,"adet","Ö",_K+" Şekil 12","DH_sekillendirme_kovani arka yüzü"),
_dv("DH-18","bant adımı",78.5,.05,"mm","H","1,07 x taslak çapı (oran Ö Şekil 5)","DH_dip_bandi delik aralığı; rulo dönüşü 272,6°"),
_dv("DH-19","besleme rulosu çapı / yüksekliği",(33,107),.05,"mm","Ö",_K+" Şekil 7, 9: Ø32-35, eksenden 107","DH_rulo1_govde"),
_dv("DH-20","aşırı yük cıvataları aralığı",90,.01,"mm","Ö",_K+" Şekil 14","DH_yayli_civata / 2"),
_dv("DH-21","gövde genişliği (kam çıkıntısında)",(166,190.6),.1,"mm","Ö",_K+" Şekil 15: 166 / 213; çıkıntı bölge sınırı için küçültüldü","DH_govde"),
_dv("DH-22","montaj cıvatası",5,0,"adet","B","INST 106.1 s.2 (1/2-13, 75 ft-lb)","DH_kaide_civata1..5; yerleri V"),
_dv("DH-23","kalıp bloğu genişliği",180,.1,"mm","Ö",_K+" Şekil 15","DH_kalip_on"),
]
