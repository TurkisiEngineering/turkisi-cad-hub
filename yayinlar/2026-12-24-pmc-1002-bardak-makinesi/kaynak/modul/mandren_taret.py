"""Mandren tareti: yedigen gövde, 7 mandren + uzayan mil, 7 dikiş kıskacı, sabit mil kamı, hava dağıtımı, halka kam ve hareketli segmanı.
Taret saat yönünde döner. Ölçü sınıfları: B belge, Ö çizimden ölçek (D_s = mandren uç çapı 60,7), H hesap, V varsayım."""
from iskelet import *
ZM=T.Z_MANDREN; A7=T.adimM; M0=(0.,0.,0.)
KAIDE_ACIKLIK=[]; IZIN=[]; DV=[]
def _dv(id,ne,nominal,tol,birim,sinif,kaynak,olcum): DV.append(dict(id="MT_"+id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum))
BILGI=("Yedi mandrenli taret her çevrimde 1/7 tur saat yönünde ilerler. Mandren mili (stem), gövde içindeki sabit kam ile sürülür: kam üst iki temas makarasını iter, eksantrik plaka döner, "
"alttaki makara milin pimini 7,9 mm dışarı iter; içe kıvırma, dip son işlem ve devir istasyonlarında mil uzamış kalır (US5752907; PMC-1002'de istifte üç makara, SB 193.1). "
"Dikiş kıskacını iki dikey mil taşır; alttaki boyunduruk makarası kaidedeki sabit halka kama basar, yay kıskacı kapatır. Sarma istasyonunda halka kamın 26 derecelik parçası ana mil kamı ve külbütörle inip kalkar. "
"Halka kam ve segman PMC-1002 için belgelenmemiştir; US4490130A'daki düzenden alınan varsayımdır. Üstte vakum/basınç/tahliye yarıklı sabit manifold, kıskaç kaldırma kabı ve tork kolu vardır. "
"Kap burada dinlenme (alt) konumunda sabittir: makine dururken hava ile bütün kıskaçları birlikte açar, çevrimde kıskaca değmez.")
# ================================================================ sayılar
# ---- mil uzatma mekanizması (taret kolu çerçevesi, x dışa)
XE,EKS,RR=65.0,12.0,14.0                  # eksantrik plaka eksen yarıçapı (Ö 0,46·150=69, V 65), eksantriklik V, temas makarası Ø28 (Ö 0,47·D_s)
STR=T.MIL_STROK; X0=XE-STR/2               # geri konumda makara merkezi
PIM_UC=X0+RR                               # itme piminin iç ucu (mil geride)
_G=np.linspace(0,1,40001); _S=T.ms(_G)[0]
def _T(q): return np.interp(q,_S,_G)       # bölüntü kesri -> endeks süresi kesri
def _yasa_kap(ad,kap):                     # yasayı taret konumunun fonksiyonu olarak ver: kap = başvuru istasyonundan bu yana kesirli bölüntü
    kap=np.asarray(kap,float)%7; n=np.floor(kap); return T.Y[ad](360*n+200+160*_T(kap-n))
def mil_u(kap): return STR*_yasa_kap("mil_uzama",kap)
def eks_aci(u): return np.degrees(np.arcsin((np.asarray(u)-STR/2)/EKS))
def eks_makara(phi):
    """makara merkezi, taret kolu çerçevesi; phi = kamın tarete göre saatin tersi dönüşü (dip ısıtma istasyonundan)"""
    a=np.radians(eks_aci(mil_u(np.asarray(phi)/A7))); return np.stack([XE+EKS*np.sin(a),-EKS+EKS*np.cos(a)],1)
def kam_nokta(konum,th,r):
    """kam_salinim'in aralığı serbest hali (donus=+1): duraklarda seyrek, geçişte sık nokta. Eşit aralıklı sık noktada joint.cam durakta kök kaçırıyor."""
    def M(t): Q=np.asarray(konum(t),float); a=np.radians(-t); c,s=np.cos(a),np.sin(a); return np.stack([c*Q[:,0]-s*Q[:,1],s*Q[:,0]+c*Q[:,1]],1)
    P=M(th); d=M(th+.01)-M(th-.01); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([d[:,1],-d[:,0]],1); n*=np.sign((n*P).sum(1))[:,None]; return P,P-r*n
def _th(*ara):                             # (baş, son, parça) aralıkları -> artan açı dizisi (son uç dahil değil)
    return np.concatenate([a+(b-a)*np.arange(n)/n for a,b,n in ara])
_g0,_g1=A7*float(T.ms(.25)[0]),A7*float(T.ms(.75)[0])       # geçişin tarette başladığı/bittiği açı
def th_mil(n1,d1,n2,d2): return _th((_g0,_g1,n1),(_g1,3*A7+_g0,d1),(3*A7+_g0,3*A7+_g1,n2),(3*A7+_g1,360+_g0,d2))
TH_MIL=th_mil(26,14,26,18); MK_M,MK_P=kam_nokta(eks_makara,TH_MIL,RR)
TH_MIL_B=th_mil(24,16,26,27)               # aynı eğri, başka nokta dizisi: 6. takipçi için (joint.cam 1. dizide durakta kök kaçırıyor)
# ---- kıskaç, halka kam
R_K,RM_K,Z_K,H_K=T.KISKAC_R,T.KISKAC_MAK_D/2,T.KISKAC_MAK_Z,T.KISKAC_KALKIS
CENE=109.0; ARA=0.5; Z_ALT=Z_K-RM_K-ARA; Z_UST=Z_K-RM_K+H_K     # halka kamın alçak / yüksek yüzü 33,2 / 48,7
HR=(110.0,138.0); SEG=T.PIM_YAY            # halka kam genişliği, segman boşluğu yarı açısı
YUZ=0.03; Z_YUK=Z_UST-YUZ                  # V: rampa, yüksek yüz ve segman, makaranın yolundan 0,03 mm aşağıda (montaj boşluğu; joint.cam'in 1° örneklemesi 0,021 mm'ye kadar sapıyor)
def _B(f):
    """kam yüzeyi yükselmesi (alçak yüzden değil, kapalı makara altından): f>0,14 iken (kalkış 2,1 mm) makara tam temasta, kapalıyken 0,5 mm aralık"""
    f=np.asarray(f,float); return H_K*f-ARA*(1-T.ms(f/.14)[0])
def _zc(phi): return Z_K+_B(_yasa_kap("kiskac",3+np.clip(np.asarray(phi)/A7,0,1-1e-12)))      # rampa: dip son işlem istasyonundan sonraki taret açısı phi
_PH=np.linspace(-15,75,9001); _ZC=np.where(_PH<0,Z_K-ARA,np.where(_PH>=A7,Z_K+H_K,_zc(_PH)))
def halka_z(r,az):
    """rampa yüzeyi: makaranın bütün konumlarının alt zarfı (r yarıçapı, az açısı)"""
    out=[]
    for a in np.atleast_1d(az):
        y=r*np.sin(np.radians(a-_PH)); m=np.abs(y)<RM_K*.9999; out.append((_ZC[m]-np.sqrt(RM_K**2-y[m]**2)).min())
    return np.array(out)
RAMPA=np.concatenate([np.linspace(10,51.4,37),[52.7,54.]])      # rampa sektörü eğri açıları (dip son işlem istasyonundan dönüş yönünde)
RAMPA_X=(101.0,120.0,139.0); RAMPA_M=32.0  # rampa loft kesitleri: orta doğrultuya dik düzlemler
def rampa_z(r,az):
    """yüksek düzlüğe kadar rampa; üstünde teğet uzatılır, fazlası Z_UST düzleminde kesilir"""
    az=np.atleast_1d(np.asarray(az,float)); e=halka_z(r,[51.3,51.5]); return np.where(az<=51.5,halka_z(r,np.minimum(az,51.5)),e[1]+(az-51.5)*(e[1]-e[0])/.2)
_AZ=np.arange(-8,70,.05); _RG=np.linspace(R_K-11,R_K+11,7)           # makaranın silindirik genişliği boyunca yarıçaplar
_HZ=[np.where(_AZ<RAMPA[0],Z_ALT,np.where(_AZ>RAMPA[-1],Z_UST,np.minimum(rampa_z(r,_AZ),Z_UST))) for r in _RG]
def _temas(phi):
    """makaranın halka kam üzerinde gerçekten oturduğu yükseklik - yasa yüksekliği: rampa sonundaki alt kesilme. Makaranın bütün genişliğine bakılır; rampa sonunda önce dış kenar değer"""
    e=[]
    for r,z in zip(_RG,_HZ): y=r*np.sin(np.radians(_AZ-phi)); m=np.abs(y)<RM_K*.9999; e.append((z[m]+np.sqrt(RM_K**2-y[m]**2)).max())
    return max(e)-np.interp(phi,_PH,_ZC)
_GPH=np.linspace(0,A7+10,1501); _GAP=np.array([_temas(p) for p in _GPH]); _GAP[(_GPH<20)|(_GPH>A7+8)]=0; _GAP[np.abs(_GAP)<2e-4]=0
class _KiskacGercek:
    """T.Y['kiskac'] ile aynı; yalnız açılma rampasının sonunda Ø48 makaranın izleyebildiği yol (yasa orada R4 mm eğrilik ister, makara R24)"""
    p=2520.0; g=[(105.,1.),(154.,0.),(1336.,0.),(1400.,.9),(1432.,.99),(1440.,.991),(1640.,.991),(1720.,1.),(105.+2520,1.)]
    def __call__(s,th):
        th=np.asarray(th,float); y=T.Y["kiskac"](th); t=(th-105)%2520.+105; phi=A7*(T.tau(t)-3); return np.where((t>1336)&(t<1760),y+np.interp(phi,_GPH,_GAP)/H_K,y)
def segman_h(th): return _B(T.Y["segman"](th))-_B(1.0)      # evde (kalkık) 0, inikken -15,5
# ---- segman külbütörü: ana mil düzlemi (x=t, y=Z); s konumları
SR,TR=T.xy2st(T.yer(T.M0,T.A_SARMA,160.0)); ZMIL=T.Z_MIL
PK=(125.0,-250.0); LT=174.2; FK=(122.0,ZMIL); RMK=19.05; LL=52.0; TIP0=-250.0+7.6       # külbütör ekseni, uç kolu, kam makarası (orta konum), makara 1½ in, biyel boyu: V
_LF=math.hypot(FK[0]-PK[0],FK[1]-PK[1]); _GF=math.atan2(FK[1]-PK[1],FK[0]-PK[0])
ZR0=TIP0+math.sqrt(LL**2-(TR-PK[0]-math.sqrt(LT**2-(TIP0-PK[1])**2))**2)                 # çatal pimi ev yüksekliği
def kulb_aci(h):
    """çatal pimi ZR0+h iken uç kolunun yataya açısı (rad): iki çember kesişimi"""
    dx,dy=TR-PK[0],ZR0+np.asarray(h,float)-PK[1]; D=np.hypot(dx,dy); return np.arctan2(dy,dx)-np.arccos((LT**2+D**2-LL**2)/(2*LT*D))
def kulb_makara(th): b=kulb_aci(segman_h(th))+_GF; return np.stack([PK[0]+_LF*np.cos(b),PK[1]+_LF*np.sin(b)-ZMIL],1)
TH_SEG=_th((105,154,60),(154,250,20),(250,308,60),(308,465,30))      # V: bu düğüm dizisi küçük modelde joint.cam ile sınandı (48 açı, sapma 0,0004 mm); başka dizilerde çözücü durakta takipçiyi kaçırıyor
SK_M,SK_P=kam_nokta(kulb_makara,TH_SEG,RMK)
def basinc_acisi(M,konum,donus,th,yon):
    """merkez eğrisi normali ile makara hareket yönü arasındaki açı (°). yon(th): (N,2) makara hız yönü"""
    d=(np.asarray(konum(th+.05))-np.asarray(konum(th-.05)))/.1; Q=np.asarray(konum(th)); w=np.radians(1.)*donus; vb=np.stack([d[:,0]+w*Q[:,1],d[:,1]-w*Q[:,0]],1)   # kama göre hız
    n=np.stack([vb[:,1],-vb[:,0]],1); n/=np.linalg.norm(n,axis=1)[:,None]; y=yon(th); y=y/np.linalg.norm(y,axis=1)[:,None]; return np.degrees(np.arccos(np.clip(np.abs((n*y).sum(1)),0,1)))
def kam_sayilari():
    t=np.arange(.13,360,.25); a1=basinc_acisi(None,eks_makara,1,t,lambda th:np.stack([np.cos(np.radians(eks_aci(mil_u(th/A7)))),-np.sin(np.radians(eks_aci(mil_u(th/A7))))],1))
    def y2(th): Q=kulb_makara(th); return np.stack([-(Q[:,1]+ZMIL-PK[1]),Q[:,0]-PK[0]],1)
    a2=basinc_acisi(None,kulb_makara,1,t,y2); dz=np.gradient(_ZC,np.radians(_PH)*R_K); return dict(mil=(a1.max(),)+egrilik(kam_salinim(eks_makara,1,RR,7200)[0]),segman=(a2.max(),)+egrilik(kam_salinim(kulb_makara,1,RMK,7200)[0]),halka=np.degrees(np.arctan(np.nanmax(dz))),alt_kesilme=-_GAP.min())
# ================================================================ gövdeler
Z0,Z1=ZM-63,ZM+63                          # taret gövdesi 203,7..329,7 (Ö 2,08·D_s = 126)
ZP=(Z1,Z1+16)                              # dönen pnömatik plaka
def ck(i,z=0.): return c_kol(T.M0,T.ACI_M[i],z)                                     # taret kolu i, x dışa
def cx(i,x=0.): return ck(i,ZM).oteki((x,0,0),(0,0,1),(1,0,0))                      # mandren ekseni çerçevesi: z dışa, x yukarı (dönel parçalar için)
def son(m): return m.k[-1]["params"]["name"]
def desen(m,oz,adet=7,o=M0,z=(0,0,1),aci=360): m.komut("solid.pattern.circular",features=oz,axis=dict(origin=fl(o),dir=fl(z)),count=adet,angle=f"{aci} deg",name=m._ad("MT_ozdesen"))
def cogalt(m,ad,adet=7):
    """gövde ad_1 -> ad_2.. saat yönünde (istasyon sırasıyla)"""
    m.komut("solid.pattern.circular",bodies=[ad+"_1"],axis=dict(origin=[0,0,0],dir=[0,0,-1]),count=adet,body_name_template=ad+"_{i}",body_name_start=2,name=m._ad("MT_desen")); L=[f"{ad}_{k+1}" for k in range(adet)]
    for b in L[1:]: m.govdeler[b]=m.et
    return L
def dilim(m,ad,a0,a1,rz,op="new",h=None):
    """düşey eksen etrafında a0..a1 (a0<a1) azimut dilimi. solid.revolve kısmi açıda eksene göre negatif yöne süpürdüğü için üst açıdan başlatılır"""
    return m.donel(ad,DUNYA.don(a1),rz,op,h,aci=round(float(a1-a0),9))
def kopyala(m,ad): m.kopya(ad,7,(0,0,0),(0,0,-1),A7)     # ad:2.. ad:7, istasyon sırasıyla. Bileşen deseni kullanılmaz: desen, sonradan verilen ev konumu kaydırmasını geri alıyor
_RENK={}
def rk(ad,*g): _RENK.setdefault(ad,[]).extend(g)          # renkler sonda tek komutta verilir
def yay(m,ad,D,tel,p,eksen,boy,tur,c=DUNYA):
    """silindirik baskı yayı: boy uçtan uca"""
    m.govdeler[ad]=m.et; m.komut("solid.coil",diameter=float(D),section_size=float(tel),base=fl(c.p(np.asarray(p)+birim(eksen)*tel/2)),axis=fl(birim(c.v(eksen))),height=float(boy-tel),revolutions=float(tur),operation="new",name=ad,body_name=ad); return ad
def govde(m):
    """MandrenTareti'ye bağlı dönen gövde parçaları"""
    m.ac("MandrenTareti"); r=T.R_GOBEK_M/math.cos(math.pi/7); g="MT_govde"
    m.profil(g,DUNYA.oteki((0,0,Z0)),[(r*T.cosd(a),r*T.sind(a)) for a in [T.ACI_M[0]+A7*(k+.5) for k in range(7)]],Z1-Z0)
    m.yuvarla(g,[(r*T.cosd(a),r*T.sind(a),ZM) for a in [T.ACI_M[0]+A7*(k+.5) for k in range(7)]],6)
    m.donel(None,DUNYA,[(0,Z0-1),(52,Z0-1),(52,Z0+18),(90,Z0+18),(90,303),(96,303),(96,Z1+1),(0,Z1+1)],op="cut",h=g)      # kam boşluğu ve üst yuva
    c=ck(0); L=[]
    for y in (38.5,-38.5): m.delik(g,26,(R_K,y,Z0-1),(0,0,1),Z1-Z0+2,c); L.append(son(m))                                 # kıskaç mil burçları, aralık 77 (Ö 1,27·D_s)
    m.delik(g,20,(88,0,ZM),(1,0,0),64,c); L.append(son(m)); m.delik(g,33,(R_K,0,Z0-1),(0,0,1),25.3,c); L.append(son(m))   # pim burcu, yay yuvası (dip Z 228)
    m.delik(g,6,(107,0,ZM),(0,0,1),64,c); L.append(son(m)); m.sil(None,16,(R_K,0,Z1),(0,0,1),6.0,c,"join",g); L.append(son(m)); desen(m,L)   # hava kanalı 118, dayama vidası 156
    m.donel("MT_gobek_flansi",DUNYA,[(28.2,190),(78,190),(78,Z0),(51.97,Z0),(51.97,216),(28.2,216)])                       # endeks mili üst flanşı
    m.sil("MT_gobek_civata_1",19,(41.5,0,216),(0,0,1),8); GL=cogalt(m,"MT_gobek_civata",4)                                # (4) 1/2-20 (B INST 106.1)
    # mandren: içi boş konik gövde + flanş (Ö 2,0·D_s x 0,2·D_s)
    q=cx(0); w=lambda R:T.r_mandren(R); n="MT_mandren_1"
    m.donel(n,q,[(23,150),(60.5,150),(60.5,163),(41.5,163),(41.5,213),(w(216),216),(w(308),308),(w(308)-6,308),(w(224)-6,224),(19.5,224),(19.5,308),(15,308),(15,214),(23,214)])
    m.sil(None,14,(52.5*T.cosd(30),52.5*T.sind(30),162.5),(0,0,1),8.5,q,"join",n); desen(m,[son(m)],6,q.o,q.z); ML=cogalt(m,"MT_mandren")
    m.donel("MT_burun_1",q,[(20,308.02),(w(308.02),308.02),(w(T.R_UC),T.R_UC),(27.2,T.R_UC),(27.2,313.5),(20,313.5)]); BL=cogalt(m,"MT_burun")                       # ayrı burun halkası (B SB 177.1)
    m.donel("MT_mil_burcu_1",q,[(12.03,218),(15,218),(15,307.9),(12.03,307.9),(12.03,286),(12.6,286),(12.6,240),(12.03,240)]); UL=cogalt(m,"MT_mil_burcu")
    m.boru("MT_pim_burcu_1",20,12.05,(91,0,ZM),(1,0,0),57,c); m.delik("MT_pim_burcu_1",6,(107,0,ZM),(0,0,1),12,c); PL=cogalt(m,"MT_pim_burcu")
    KL=[]
    for h,y in (("a",38.5),("b",-38.5)): m.boru(f"MT_kiskac_burcu_{h}_1",26,20.05,(R_K,y,Z0-2),(0,0,1),Z1-Z0+4,c); KL+=cogalt(m,f"MT_kiskac_burcu_{h}")
    # eksantrik taşıyıcı 104 ve pnömatik plaka 114
    t="MT_eks_tasiyici"; m.boru(t,191.6,59,(0,0,306),(0,0,1),Z1-306,DUNYA); m.delik(t,52,(XE,-EKS,305),(0,0,1),30,c); desen(m,[son(m)])
    p="MT_pnomatik_plaka"; m.boru(p,220,80,(0,0,ZP[0]),(0,0,1),16); m.delik(p,6,(70,0,Z1+6.3),(1,0,0),36,c); L=[son(m)]; m.delik(p,7,(73.5,0,Z1+6.3),(0,0,1),12,c); L.append(son(m)); m.delik(p,6,(107,0,Z1-1),(0,0,1),7.3,c); L.append(son(m))
    k=c.don(A7/2); m.sil(None,13,(102.5,0,ZP[1]),(0,0,1),6.5,k,"join",p); L.append(son(m)); desen(m,L)
    m.donel("MT_merkez_rulman",DUNYA,[(25,ZP[0]),(40,ZP[0]),(40,ZP[1]),(35.5,ZP[1]),(35.5,ZP[1]-1.5),(30,ZP[1]-1.5),(30,ZP[1]),(25,ZP[1])])                                 # 6010 (50x80x16) V
    rk("dokum",g,"MT_gobek_flansi",t); rk("celik",*ML,p,"MT_merkez_rulman"); rk("takim",*BL); rk("bronz",*PL,*KL,*UL); rk("siyah",*GL)
def mil_uzatma(m):
    """7 uzayan mil, 7 eksantrik plaka, 7 itme makarası; sabit kamdan gerçek temasla sürülür. i=0 mandreninde çizilir, kopyalanır"""
    u0=float(mil_u((0-3)%7)); assert abs(u0)<1e-9; q=cx(0); c=ck(0,ZM); a0=float(eks_aci(0.)); P=(XE,-EKS,0); e=ck(0).oteki(P).don(-a0)     # e: eksantrik çerçevesi, y ekseni makara pimine
    m.uzuv("MT_mil","MT"); hf=T.R_UC-STR
    m.donel("MT_mil_govde",q,[(3,186),(10.4,186),(10.4,204),(11.98,204),(11.98,311),(27.0,316.1),(27.0,hf),(0,hf),(0,321),(3,318)])
    m.profil(None,Cerceve(q.p((0,1.5,0)),q.x,-q.y),[(1,318.5),(3,318.5),(20,324.5),(22.5,hf+1),(15,hf+1),(1,322)],3,op="cut",h="MT_mil_govde"); L=[son(m)]; desen(m,L,8,q.o,q.z)      # 8 eğik hava yarığı 45° (Ö US5752907 Şekil 6)
    m.donel("MT_mil_ara_parca",q,[(6.2,151),(22.5,151),(22.5,157),(16.5,157),(16.5,204),(10.4,204),(10.4,157),(6.2,157)])                                 # 222-820 taşlama ara parçası (B SB 177.1)
    m.donel("MT_mil_pim",q,[(0,PIM_UC),(5.2,PIM_UC),(6,PIM_UC+.8),(6,157),(10,157),(10,161),(6,161),(6,183),(2.5,183),(2.5,100),(0,100)]); m.delik("MT_mil_pim",5,(103,0,0),(0,0,1),8,c)
    yay(m,"MT_mil_geri_yay",40,4,(0,0,157),(0,0,1),49-.1,5.5,q); yay(m,"MT_mil_tampon_yay",16.8,2.4,(0,0,161),(0,0,1),25,6,q)
    rk("takim","MT_mil_govde"); rk("sari","MT_mil_ara_parca"); rk("celik","MT_mil_pim"); rk("siyah","MT_mil_geri_yay","MT_mil_tampon_yay"); kopyala(m,"MT_mil")
    m.uzuv("MT_eksantrik","MT"); m.sil("MT_eks_plaka",42,(0,0,304),(0,0,1),20,e)
    m.donel("MT_eks_pim",e.oteki((0,EKS,0)),[(0,252),(9,252),(9,259.2),(6,259.2),(6,272.8),(8,272.8),(8,274.1),(6,274.1),(6,300),(8,300),(8,304),(0,304)]); m.sil("MT_eks_civata",16,(0,EKS,324),(0,0,1),5.3,e)
    m.donel("MT_eks_rulman",e,[(21,308),(25.97,308),(25.97,324),(24,324),(24,322.5),(23,322.5),(23,324),(21,324)])
    m.donel("MT_eks_kam_makarasi",e.oteki((0,EKS,0)),[(6,274.2),(12.8,274.2),(RR,275.2),(RR,285.4),(12.5,286.2),(12.5,287.7),(RR,288.5),(RR,298.7),(12.8,299.7),(6,299.7)])
    rk("celik","MT_eks_plaka","MT_eks_pim","MT_eks_rulman"); rk("takim","MT_eks_kam_makarasi"); rk("siyah","MT_eks_civata"); kopyala(m,"MT_eksantrik")
    m.uzuv("MT_itme_makarasi","MT"); m.donel("MT_itme_bilezik",e.oteki((0,EKS,0)),[(6.02,ZM-6),(12.8,ZM-6),(RR,ZM-5),(RR,ZM+5),(12.8,ZM+6),(6.02,ZM+6)]); rk("takim","MT_itme_bilezik"); kopyala(m,"MT_itme_makarasi")
    for i in range(7):
        k=(i-3)%7; u=float(mil_u(k)); ci=ck(i,ZM); da=float(eks_aci(u))-a0; d=lambda ad:f"{ad}:{i+1}"; Pi=ci.p(P)
        if u>1e-9:
            for ad in ("MT_mil","MT_itme_makarasi"): m.komut("occurrence.move",occurrence=d(ad),translate=fl(ci.v((u,0,0))))
            m.komut("occurrence.move",occurrence=d("MT_eksantrik"),axis=[0,0,1],origin=fl(Pi),angle=math.radians(-da))
        w=(X0+u,-EKS+EKS*T.cosd(a0+da),0); ei=ci.oteki(P).don(-(a0+da))                                                     # makara merkezi
        m.donme(f"J_MT_eks{i}","MandrenTareti",d("MT_eksantrik"),(0,0,0),(0,0,-1),ei); m.kam_bag("J_MT_kam","J_MT_eks%d"%i,"MT_yasa_mil_kami_b" if i==6 else "MT_yasa_mil_kami",(0,EKS,20),RR,d("MT_eksantrik"),(0,0,1),ei)
        m.kayma(f"J_MT_mil{i}","MandrenTareti",d("MT_mil"),(120,0,0),(1,0,0),ci); m.donme(f"J_MT_itme{i}",d("MT_eksantrik"),d("MT_itme_makarasi"),w,(0,0,-1),ci); m.kayma(f"J_MT_itme_y{i}",d("MT_mil"),d("MT_itme_makarasi"),w,(0,1,0),ci)
def ust(m):
    """dönmeyen üst grup: direk, mil kamı, manifold, kaldırma kabı, tork kolu, hava boruları"""
    m.uzuv("MT_ust","MT",sabit=True); c3=ck(3)
    m.sil("MT_direk",50,(0,0,-400),(0,0,1),900); m.egri_profil("MT_mil_kami",c3.oteki((0,0,274.7)),MK_P,24.5,delikler=[(0,0,50)],eskiz_ad="MT_yasa_mil_kami"); m.eskiz("MT_yasa_mil_kami_b",c3.oteki((0,0,274.7))); m.komut("sketch.spline.fit_point",points=[fl(q) for q in kam_nokta(eks_makara,TH_MIL_B,RR)[1]],periodic=True); m.komut("sketch.finish"); m.boru("MT_mil_kami_gobek",76,50,(0,0,252),(0,0,1),22.7)
    n="MT_manifold"; a,b=ZP[1]+.05,362.; m.boru(n,186,50,(0,0,a),(0,0,1),b-a); rs=73.5                                    # yarık yarıçapı 0,79·R (Ö Şekil 7)
    for ist,aci in ((1,108.),(3,18.),(6,22.)): dilim(m,None,T.ACI_M[ist]-aci/2,T.ACI_M[ist]+aci/2,[(rs-4,a-1),(rs+4,a-1),(rs+4,a+6),(rs-4,a+6)],"cut",n)     # vakum / tahliye / basınç
    m.donel("MT_silindir",DUNYA,[(25,362),(86,362),(86,432),(38,432),(38,462),(25,462)]); m.donel("MT_kiskac_kaldirma_kabi",DUNYA,[(88,372),(106,372),(106,378),(95,378),(95,436),(91,440),(38.2,440),(38.2,432),(88,432)])
    ca=c_kol(T.M0,T.A_MA); t="MT_tork_kolu"; m.sil(t,184,(0,0,462),(0,0,1),32); m.kutu(t,(0,T.L_MA/2-.5),(-35,35),(462,494),ca,"join",t); m.delik(t,50,(0,0,461),(0,0,1),34)
    for x in (232,284): m.delik(t,16,(x,-36,478),(0,1,0),72,ca)                                                           # bağlantı plakası cıvata delikleri (4 cıvata: B INST 106.1)
    m.boru("MT_tork_somun",84,50,(0,0,494),(0,0,1),6)
    B=[]
    for j,ist in enumerate((1,3,6)):
        k=ck(ist); m.delik(["MT_silindir","MT_kiskac_kaldirma_kabi",t],14.1,(rs,0,361),(0,0,1),140,k); m.delik(n,7,(rs,0,a+5),(0,0,1),20,k); m.boru(f"MT_hava_borusu{j+1}",14,9,(rs,0,362),(0,0,1),{0:166,1:158,2:166}[j],k); B.append(f"MT_hava_borusu{j+1}")
    for j,ist in ((1,1),(2,6)):
        k=ck(ist).oteki((rs,0,528)); m.sil(f"MT_vana{j}",26,(0,0,0),(0,0,1),34,k); m.sil(None,20,(-20,0,17),(1,0,0),40,k,"join",f"MT_vana{j}"); m.kutu(f"MT_vana_kolu{j}",(20,24),(-7,48),(9,25),k)
    rk("celik","MT_direk","MT_manifold",*B); rk("kam","MT_mil_kami","MT_mil_kami_gobek"); rk("alu","MT_silindir"); rk("siyah","MT_kiskac_kaldirma_kabi","MT_tork_somun"); rk("beyaz",t); rk("bronz","MT_vana1","MT_vana2"); rk("sari","MT_vana_kolu1","MT_vana_kolu2")
    m.donme("J_MT_kam","MandrenTareti","MT_ust",(0,0,300),(0,0,1))                                                        # taret ile sabit kam arasındaki bağıl dönüş (kapalı çevrim: çözücü bulur)
def kiskaclar(m):
    """7 dikiş kıskacı: i=0'da açık (kalkık) çizilir, kopyalanır"""
    T.Y["MT_kiskac"]=_KiskacGercek(); k_ev=[(i-2)%7 for i in range(7)]; y=T.Y["MT_kiskac"]; f0=float(y(360.*k_ev[0])); c=ck(0,H_K*f0)      # bu çerçevede z'ler KAPALI konum değerleridir
    m.uzuv("MT_kiskac","MT"); W=["MT_kiskac_mili_a","MT_kiskac_mili_b"]; n=W[0]
    for n,yy in zip(W,(38.5,-38.5)): m.sil(n,20,(R_K,yy,78),(0,0,1),336,c); m.sil(None,28,(R_K,yy,76),(0,0,1),11.9,c,"join",n); m.sil(None,30,(R_K,yy,412.1),(0,0,1),4,c,"join",n); m.sil(None,19,(R_K,yy,416),(0,0,1),9,c,"join",n)
    b="MT_kiskac_boyunduruk"; m.profil(b,c.oteki((0,0,88)),[(108,-50.8),(114,-54),(140,-54),(140,54),(114,54),(108,50.8)],20); m.kutu(None,(92,109.5),(-16,16),(43.7,108),c,"join",b)
    for yy in (38.5,-38.5): m.delik(b,20,(R_K,yy,87),(0,0,1),22,c)
    m.delik(b,20.7,(91,0,Z_K),(1,0,0),20,c); m.sil("MT_kiskac_makara_mili",20.7,(92,0,Z_K),(1,0,0),52,c); m.sil(None,30,(136.4,0,Z_K),(1,0,0),2.5,c,"join","MT_kiskac_makara_mili"); m.sil(None,26,(138.9,0,Z_K),(1,0,0),8,c,"join","MT_kiskac_makara_mili")     # 505-364 (B SB 205.1): makara, mil 108-840, somun
    m.donel("MT_kiskac_makara",c.oteki((0,0,Z_K),(0,0,1),(1,0,0)),[(10.35,112),(22.8,112),(24,113),(24,135),(22.8,136),(10.35,136)])
    yay(m,"MT_kiskac_yayi",24.5,5,(R_K,0,108),(0,0,1),228-H_K-.3-108,11,c)                 # H: 330/dk'da temas (kuvvet.py); ortalama çap, tel
    # kol (tutucu): ters U kesitli döküm
    k="MT_kiskac_kolu"; w=lambda x0,x1,z0,z1:[(x0,z0),(x1,z1)]; pl=c.oteki((0,0,340)); xz=c.oteki((0,60,0),(1,0,0),(0,-1,0))                    # xz çerçevesi: x dışa, y yukarı
    m.profil(k,pl,[(116,-30),(116,30),(128,50),(140,50),(234,22),(322,20),(322,-20),(234,-22),(140,-50),(128,-50)],72)
    m.profil(None,xz,[(158,413),(158,412),(323,378),(323,413)],120,op="cut",h=k)
    m.profil("MT_x",pl,[(131,-34),(131,34),(138,38),(233,14),(330,14),(330,-14),(233,-14),(138,-38)],70); m.profil(None,xz,[(130,413),(130,401),(158,401),(331,365.5),(331,413)],120,op="cut",h="MT_x"); m.birlestir(k,"MT_x","cut"); m.govdeler.pop("MT_x")
    for yy in (38.5,-38.5): m.sil(None,34,(R_K,yy,340),(0,0,1),72,c,"join",k); m.delik(k,20,(R_K,yy,339),(0,0,1),75,c)
    px,pz=284.0,ZM+64.0; m.kutu(None,(270,298),(-14.5,14.5),(322,374),c,"join",k); m.kutu(None,(269,299),(-6,6),(321,344),c,"cut",k); m.delik(k,9.5,(px,-20,pz),(0,1,0),40,c)
    m.sil(None,16,(R_K,0,336.6),(0,0,1),3.4,c,"join",k); m.sil("MT_kiskac_kaldirma_civatasi",10,(100.5,0,386),(1,0,0),31.5,c); m.sil(None,17,(131.05,0,386),(1,0,0),7,c,"join","MT_kiskac_kaldirma_civatasi"); m.delik(k,10,(110,0,386),(1,0,0),21.0,c)
    # çene çubuğu: dikiş çizgisine teğet düz taban; iki kat karton 0,84
    r0=T.r_mandren(226)+2*T.T_GOVDE; ch=c.oteki((226,0,ZM+r0),(T.cosd(T.KONI),0,-T.sind(T.KONI)),(0,-1,0)); L=CENE/T.cosd(T.KONI); s_="MT_kiskac_cenesi"      # x çubuk boyunca, y normal yukarı, z = -y
    m.profil(s_,ch.oteki((0,0,-9.5)),[(0,6),(L,6),(L,10),(L-18,15),(18,15),(0,10)],19); m.profil(None,ch.oteki((0,0,-5)),[(0,0),(L,0),(L,6.5),(0,6.5)],10,op="join",h=s_)
    pv=ch.yerel(c.p((px,0,pz))); m.profil(None,ch.oteki((0,0,-5.9)),[(pv[0]-8,14),(pv[0]+8,14),(pv[0]+8,pv[1]),(pv[0]+4,pv[1]+8),(pv[0]-4,pv[1]+8),(pv[0]-8,pv[1])],11.8,op="join",h=s_); m.delik(s_,9.5,(px,-20,pz),(0,1,0),40,c)
    m.sil("MT_kiskac_mafsal_pimi",9.5,(px,-16,pz),(0,1,0),32,c); m.sil(None,13,(px,14.6,pz),(0,1,0),2,c,"join","MT_kiskac_mafsal_pimi")
    rk("celik",*W,"MT_kiskac_makara_mili","MT_kiskac_mafsal_pimi"); rk("dokum",b); rk("takim","MT_kiskac_makara"); rk("kirmizi","MT_kiskac_yayi"); rk("beyaz",k); rk("siyah",s_,"MT_kiskac_kaldirma_civatasi")
    kopyala(m,"MT_kiskac")
    for i in range(7):
        d=H_K*(float(y(360.*k_ev[i]))-f0)
        if abs(d)>1e-9: m.komut("occurrence.move",occurrence=f"MT_kiskac:{i+1}",translate=[0,0,round(d,6)])
        m.kayma(f"J_MT_kiskac{i}","MandrenTareti",f"MT_kiskac:{i+1}",(R_K,0,ZM),(0,0,1),ck(i))
    for i,j in enumerate(faz_yasa(m,"MT_kiskac",7,k_ev)): m.bagla(j,f"J_MT_kiskac{i}",H_K/FAZ_GENLIK)
def halka(m):
    """kaideye bağlı halka kam: alçak yay, loft rampa, yüksek yay; sarma istasyonunda segman boşluğu"""
    m.uzuv("MT_halka","MT",sabit=True); A2,A5=T.ACI_M[2],T.ACI_M[5]; kes=lambda zt:[(98,0),(150,0),(150,12),(HR[1],12),(HR[1],zt),(HR[0],zt),(HR[0],12),(98,12)]
    # açılar: taret saat yönünde döner -> A5'ten sonra azalan açı. alçak: A2-SEG'den azalarak A5-RAMPA[0]'a; yüksek: A5-RAMPA[-1]'den azalarak A2+SEG'e
    al=(A2-SEG)-(A5-RAMPA[0]); yu=(A5-RAMPA[-1])-(A2+SEG-360); dilim(m,"MT_halka_alcak",A5-RAMPA[0],A2-SEG,kes(Z_ALT)); dilim(m,"MT_halka_yuksek",A2+SEG-360,A5-RAMPA[-1],kes(Z_YUK))
    q=DUNYA.don(A5-RAMPA_M); S=[]                          # rampa: aynı açılardan geçen eğrili kesitler arasında loft -> makara zarfına uyan yüzey
    for x in RAMPA_X:
        y=x*np.tan(np.radians(RAMPA-RAMPA_M)); z=[rampa_z(x/T.cosd(a-RAMPA_M),a)[0]-YUZ for a in RAMPA]; e=m._ad("MT_es"); m.eskiz(e,Cerceve(q.p((x,0,0)),-q.y,-q.x)); m.komut("sketch.spline.fit_point",points=[fl(p) for p in zip(y,z)],periodic=False)
        m.komut("sketch.line",points=[fl(p) for p in ((y[-1],z[-1]),(y[-1],5),(y[0],5),(y[0],z[0]))],closed=False); m.komut("sketch.finish"); S.append(e)
    r_="MT_halka_rampa"; m.govdeler[r_]=m.et; m.komut("solid.loft",sections=[dict(sketch=e) for e in S],operation="new",name=r_,body_name=r_)
    da=float(RAMPA[-1]-RAMPA[0]); dilim(m,"MT_x2",A5-RAMPA[-1],A5-RAMPA[0],[(HR[0],5),(HR[1],5),(HR[1],Z_YUK),(HR[0],Z_YUK)]); m.birlestir(r_,"MT_x2","intersect"); m.govdeler.pop("MT_x2"); dilim(m,None,A5-RAMPA[-1],A5-RAMPA[0],[(98,0),(150,0),(150,12),(98,12)],"join",r_)
    for ad,a0,n,yon,ac in (("alcak",A2-SEG-8,5,-1,al-16),("yuksek",A2+SEG+8,5,1,yu-16),("rampa",A5-RAMPA[0]-6,2,-1,da-12)):       # kaide cıvataları
        m.sil(None,13,(144,0,12),(0,0,1),7,DUNYA.don(a0),"join","MT_halka_"+ad); desen(m,[son(m)],n,z=(0,0,yon),aci=round(ac,6))
    rk("kam","MT_halka_alcak","MT_halka_yuksek","MT_halka_rampa")
def segman(m):
    """sarma istasyonundaki hareketli segman: ana mil kamı -> külbütör -> biyel -> dikey kızak"""
    m.ac("AnaMil"); m.egri_profil("MT_segman_kami",c_mil(-166),SK_P,14,delikler=[(0,0,65)],eskiz_ad="MT_yasa_segman_kami"); m.boru("MT_segman_kami_gobek",96,65,(0,0,-152),(0,0,1),6.5,C_MIL); rk("kam","MT_segman_kami","MT_segman_kami_gobek")
    m.delik("MT_segman_kami",32,(0,66,-167),(0,0,1),16,C_MIL); desen(m,[son(m)],3,C_MIL.o,C_MIL.z)
    r=Cerceve((*T.st2xy(0,0),0),(*T.NV,0),(*T.U,0)); q=c_kol(T.M0,T.A_SARMA)                                               # r: (t, Z, s); q: sarma istasyonu doğrultusu
    p1=q.yerel((*T.yer(T.M0,T.A_SARMA,160.),0)); p2=(163.0,40.0,0); t2=r.yerel(q.p(p2)); KAIDE_ACIKLIK[:]=[("daire",*fl(q.p(p1)[:2]),40.5),("daire",*fl(q.p(p2)[:2]),22.5)]
    # sabit: kızak yatağı + külbütör askısı
    m.uzuv("MT_segman_yatagi","MT",sabit=True); n="MT_segman_govde"; ust_=-T.KAIDE_KALINLIK
    m.profil(n,r.oteki((0,0,-170)),[(PK[0]-34,ust_-16),(TR+24,ust_-16),(TR+24,ust_),(PK[0]-34,ust_)],44)
    for z0,z1 in ((-134,-126),(-162,-150)): m.profil(None,r.oteki((0,0,z0)),[(PK[0]-32,ust_-15),(PK[0]-20,PK[1]-8),(PK[0]-12,PK[1]-20),(PK[0]+12,PK[1]-20),(PK[0]+20,PK[1]-8),(PK[0]+62,ust_-15)],z1-z0,op="join",h=n)
    m.sil(None,46,(TR,-125,SR),(0,1,0),125+ust_,r,"join",n); m.sil(None,40,(TR,ust_-1,SR),(0,1,0),-ust_+1,r,"join",n); m.sil(None,22,(t2[0],-95,t2[2]),(0,1,0),95,r,"join",n)
    m.delik(n,30,(TR,-126,SR),(0,1,0),130,r); m.delik(n,36,(TR,-126,SR),(0,1,0),26,r); m.delik(n,12.05,(t2[0],-96,t2[2]),(0,1,0),100,r); m.delik(n,20,(PK[0],PK[1],-171),(0,0,1),50,r)
    m.boru("MT_segman_burcu",30,24.05,(TR,-100,SR),(0,1,0),100,r); m.sil("MT_kulbutor_mili",20,(PK[0],PK[1],-164),(0,0,1),40,r)
    rk("mavi",n); rk("bronz","MT_segman_burcu"); rk("celik","MT_kulbutor_mili")
    # segman: evde (θ=0) kalkık, üst yüz 48,67
    m.uzuv("MT_segman","MT"); ya=12.8; dilim(m,"MT_segman_parcasi",T.A_SARMA-ya,T.A_SARMA+ya,[(HR[0],18),(HR[1],18),(HR[1],Z_YUK),(HR[0],Z_YUK)])
    m.profil(None,DUNYA.don(T.A_SARMA-ya).oteki((105,0,Z_YUK),(0,1,0),(1,0,0)),[(-1,1),(-1,-1.4),(2.5,0),(2.5,1)],38,op="cut",h="MT_segman_parcasi")      # V: çıkış kenarında 2,5 x 1 pah; segment kalkarken ayrılan makaraya köşesi değmesin (θ 261-265)
    m.profil("MT_segman_konsolu",q.oteki((0,0,18)),[(136,-24),(153,-24),(168,-17),(175,-8),(175,50),(154,50),(153,24),(136,24)],14); m.kutu(None,(130,139),(-22,22),(18,32),q,"cut","MT_segman_konsolu")
    m.sil("MT_segman_mili",24,(TR,ZR0+22,SR),(0,1,0),18-ZR0-22,r); m.sil("MT_segman_pimi",12,(t2[0],-90,t2[2]),(0,1,0),108,r)
    y=ZR0; f_="MT_segman_catali"; m.kutu(f_,(TR-14,TR+14),(y-13,y+22),(SR-13,SR+13),r); m.kutu(None,(TR-15,TR+15),(y-14,y+15),(SR-5.6,SR+5.6),r,"cut",f_); m.delik(f_,12,(TR,y,SR-14),(0,0,1),28,r); m.sil("MT_segman_catal_pimi",12,(TR,y,SR-15),(0,0,1),30,r)
    yay(m,"MT_segman_yayi",30.5,3.6,(TR,y+22,SR),(0,1,0),-100.3-(y+22),6,r)
    rk("kam","MT_segman_parcasi"); rk("turuncu","MT_segman_konsolu",f_); rk("celik","MT_segman_mili","MT_segman_pimi","MT_segman_catal_pimi"); rk("kirmizi","MT_segman_yayi")
    # külbütör (çift kollu) ve biyel
    b0=float(kulb_aci(0.)); uc=(PK[0]+LT*math.cos(b0),PK[1]+LT*math.sin(b0)); mk=(PK[0]+_LF*math.cos(b0+_GF),PK[1]+_LF*math.sin(b0+_GF)); s0,s1=-147.5,-135.5
    m.uzuv("MT_kulbutor","MT"); g="MT_kulbutor_govde"; m.sil(g,44,(*PK,s0),(0,0,1),s1-s0,r); m.sil(None,28,(*uc,s0),(0,0,1),s1-s0,r,"join",g); m.sil(None,34,(*mk,s0),(0,0,1),s1-s0,r,"join",g)
    for (x,z),w1,w2 in ((uc,20,12),(mk,18,15)):
        d=np.array([x-PK[0],z-PK[1]]); L=np.linalg.norm(d); d/=L; nn=np.array([-d[1],d[0]]); P0=np.array(PK); m.profil(None,r.oteki((0,0,s0)),[tuple(P0+nn*w1),tuple(P0-nn*w1),tuple(P0+d*L-nn*w2),tuple(P0+d*L+nn*w2)],s1-s0,op="join",h=g)
    m.delik(g,20.05,(*PK,s0-1),(0,0,1),14,r); m.delik(g,14,(*uc,s0-1),(0,0,1),14,r); m.delik(g,16,(*mk,s0-1),(0,0,1),14,r)
    m.sil("MT_kulbutor_saplama",16,(*mk,-166),(0,0,1),32.5,r); m.sil(None,24,(*mk,s1),(0,0,1),8,r,"join","MT_kulbutor_saplama"); m.boru("MT_kulbutor_makara",2*RMK,16,(*mk,-165.5),(0,0,1),15,r); m.sil("MT_kulbutor_uc_pimi",14,(*uc,SR-5.6),(0,0,1),s1-SR+5.6,r)
    rk("turuncu",g); rk("celik","MT_kulbutor_saplama","MT_kulbutor_uc_pimi"); rk("takim","MT_kulbutor_makara")
    m.uzuv("MT_biyel","MT"); g="MT_biyel_govde"; b1,b2=SR-5.4,SR+5.4; m.sil(g,26,(*uc,b1),(0,0,1),b2-b1,r); m.sil(None,24,(TR,ZR0,b1),(0,0,1),b2-b1,r,"join",g); d=TR-uc[0]
    m.profil(None,r.oteki((0,0,b1)),[(uc[0]-9,uc[1]),(uc[0]+9,uc[1]),(TR+9,ZR0),(TR-9,ZR0)],b2-b1,op="join",h=g); m.delik(g,14.05,(*uc,b1-1),(0,0,1),13,r); m.delik(g,12.05,(TR,ZR0,b1-1),(0,0,1),13,r); rk("turuncu",g)
    m.donme("J_MT_kulbutor","MT_segman_yatagi","MT_kulbutor",(*PK,SR),(0,0,1),r); m.kam_bag("J_ana","J_MT_kulbutor","MT_yasa_segman_kami",(*mk,-158),RMK,"MT_kulbutor",(0,0,1),r)
    m.donme("J_MT_biyel_alt","MT_kulbutor","MT_biyel",(*uc,SR),(0,0,1),r); m.donme("J_MT_biyel_ust","MT_biyel","MT_segman",(TR,ZR0,SR),(0,0,1),r); m.kayma("J_MT_segman","MT_segman_yatagi","MT_segman",(TR,-50,SR),(0,1,0),r)
def kur(m,parca="GUMKHS",ertele=None):
    """Mafsal komutları modülün sonuna alınır: kapalı çevrimler kurulduktan sonra her komut bütün mekanizmayı yeniden çözer.
    ertele: liste verilirse mafsal komutları oraya eklenir, çağıran montajın en sonunda m.k'ye katar."""
    n0=len(m.k); _RENK.clear(); m.grup("MT")
    for h,f in dict(G=govde,U=ust,M=mil_uzatma,K=kiskaclar,H=halka,S=segman).items():
        if h in parca: f(m)
    for ad,g in _RENK.items(): m.renk(ad,*g)
    J=[k for k in m.k[n0:] if k["command"].startswith("joint.")]; m.k[n0:]=[k for k in m.k[n0:] if not k["command"].startswith("joint.")]
    if ertele is None: m.k+=J
    else: ertele+=J
# ================================================================ denetim listesi
def _doldur():
    k=kam_sayilari(); U="US5752907 çiziminden oran (D_s=60,7)"; r2=lambda v:round(float(v),2)
    for x in [
     ("eksen","mandren ekseninin kaide üstünden yüksekliği",266.7,.02,"mm","B","INST 106.1 s.2","MT_mandren_1 ekseni Z"),
     ("adet","mandren sayısı",7,0,"adet","Ö","S1 s.2 planı görsel sayımı; INST 90.3 yedi takipçi seti endeks kamı içindir","MT_mandren_1..7"),
     ("gobek","yedigen gövde iç teğet yarıçapı",150.0,.1,"mm","V","S1 planından ≈141 okunur; kıskaç milleri sığsın diye 150","taret ekseni - MT_govde yan yüzü"),
     ("gobek_boy","gövde yüksekliği",126.0,.1,"mm","Ö",U+" 2,08·D_s","MT_govde Z 203,7..329,7"),
     ("uc","mandren ucu / uzamış mil yüzü yarıçapı",336.0,.05,"mm","Ö","S1 planı 332-346","θ=0, istasyon 4-6: MT_mil_govde ve MT_burun ön yüzü aynı düzlemde"),
     ("uc_cap","mandren uç çapı",60.7,.05,"mm","H","Huhtamaki 12 oz bardak iç çapı","MT_burun_1 R336"),
     ("koni","mandren yarı koniklik",6.04,.02,"°","H","Huhtamaki 12 oz ölçüleri","MT_mandren_1 / MT_burun_1 dış yüzü"),
     ("flans","mandren flanşı çapı",121.0,.1,"mm","Ö",U+" 2,0·D_s","MT_mandren_1, R150-163"),
     ("burun","ayrı burun halkası boyu",28.0,.1,"mm","Ö","SB 177.1 Şekil 1, 0,4-0,5·D_s","MT_burun_1 R308..336"),
     ("mil_strok","mil uzama stroku",7.9,.02,"mm","Ö","SB 177.1 Şekil 1, 0,13·D_s","J_MT_mil3: θ=200 ve θ=340 farkı"),
     ("yarik","mil başındaki hava yarığı",8,0,"adet","Ö","US5752907 Şekil 6, 45°","MT_mil_govde ön yüzü"),
     ("istif","istifteki temas makarası sayısı",3,0,"adet","Ö","SB 193.1 fotoğrafı L38-01 (PMC-1002 #503-672) sayımı; metin adet yazmaz","2 kam makarası (MT_eks_kam_makarasi) + 1 itme makarası (MT_itme_bilezik); işlev paylaşımı V"),
     ("makara","temas makarası çapı",28.0,.02,"mm","Ö",U+" 0,47·D_s","MT_eks_kam_makarasi"),
     ("eks_R","eksantrik plaka ekseni yarıçapı",r2(math.hypot(XE,EKS)),.05,"mm","V","Şekil 5 oranı 0,46·150=69; rulman sığsın diye 66,1","MT_eks_plaka ekseni"),
     ("eks","makara piminin eksantrikliği",12.0,.02,"mm","V","kaynak yok","MT_eks_plaka ekseni - MT_eks_pim ekseni"),
     ("mk_basinc","mil kamı en büyük basınç açısı (salınımlı)",r2(k["mil"][0]),.5,"°","H","kam_sayilari(); sınır 45°","hesap"),
     ("mk_egri","mil kamı merkez eğrisi en küçük dışbükey yarıçap",r2(k["mil"][1]),.5,"mm","H","kam_sayilari(); makara yarıçapı 14","hesap"),
     ("mk_temas","mil kamı - kam makarası aralığı, bütün çevrim",0.0,.05,"mm","H","kam profili yasadan","mesafe MT_mil_kami / MT_eks_kam_makarasi"),
     ("kis_R","kıskaç mili ve makarasının taret yarıçapı",124.0,.05,"mm","Ö",U+" 2,04·D_s","MT_kiskac_makara orta düzlemi"),
     ("kis_ara","kıskaç mil çifti aralığı",77.0,.05,"mm","Ö",U+" 1,27·D_s","MT_kiskac_mili_a - MT_kiskac_mili_b"),
     ("kis_strok","kıskaç kalkışı",15.0,.02,"mm","Ö",U+" 0,24·D_s","J_MT_kiskac2: θ=0 ve θ=140 farkı"),
     ("kis_mak","boyunduruk makarası çapı",48.0,.02,"mm","Ö",U+" 0,79·D_s; bağlama düzeni SB 205.1 (505-364)","MT_kiskac_makara"),
     ("kis_mak_z","kıskaç kapalıyken makara merkezi",57.7,.02,"mm","Ö",U+" 3,45·D_s","MT_kiskac_makara, istasyon 3-5"),
     ("cene_boy","çene çubuğu boyu (radyal izdüşüm)",CENE,.1,"mm","V","çene mandren ucundan 1 mm önce biter; dip ısıtıcı, içe kıvırma ve dip son işlem takımlarına yer kalır","MT_kiskac_cenesi R226..335"),
     ("cene_pim","çene mafsal pimi",9.5,.05,"mm","H","SB 189.1 segman kodu -37 = 3/8 in (yorum)","MT_kiskac_mafsal_pimi"),
     ("cene_temas","kapalı çene - mandren yüzeyi aralığı (iki kat karton)",0.84,.03,"mm","H","2 x 0,42 mm karton","mesafe MT_kiskac_cenesi / MT_mandren, istasyon 3-5"),
     ("halka_ara","kıskaç kapalıyken makara - halka kam aralığı",0.5,.03,"mm","V","kaynak yok; kıskacın yayla basması için","mesafe MT_kiskac_makara / MT_halka_alcak"),
     ("halka_temas","kıskaç kalkıkken makara - halka kam aralığı",YUZ,.03,"mm","V","montaj boşluğu; kaynak yok, endeks kamlarının yazılı 0,0025-0,033 mm aralığıyla aynı düzeyde","mesafe MT_kiskac_makara / MT_halka_yuksek, MT_halka_rampa"),
     ("halka_egim","halka kam rampası en büyük eğimi",r2(k["halka"]),.5,"°","H","kam_sayilari(); sınır 30°","hesap"),
     ("halka_kesilme","rampa sonunda gerçek kalkışın T.Y['kiskac'] yasasından farkı",r2(k["alt_kesilme"]),.02,"mm","H","yasa R4 mm eğrilik ister, Ø48 makara izleyemez","J_MT_kiskac5, θ=340..360"),
     ("segman_strok","halka kam segmanı stroku",15.5,.02,"mm","V","15 kalkış + 0,5 aralık","J_MT_segman: θ=0 ve θ=200 farkı"),
     ("sk_basinc","segman kamı en büyük basınç açısı (salınımlı)",r2(k["segman"][0]),.5,"°","H","kam_sayilari(); sınır 45°","hesap"),
     ("sk_egri","segman kamı merkez eğrisi en küçük dışbükey yarıçap",r2(k["segman"][1]),.5,"mm","H","kam_sayilari(); makara yarıçapı 19,05","hesap"),
     ("man_vak","manifold vakum yarığı",108.0,1,"°","Ö","US5752907 Şekil 7 (±5°)","MT_manifold alt yüzü, istasyon 0-2"),
     ("man_bas","manifold basınç yarığı",22.0,1,"°","Ö","US5752907 Şekil 7 (±5°)","MT_manifold alt yüzü, istasyon 6"),
     ("man_tah","manifold tahliye yarığı",18.0,1,"°","Ö","US5752907 Şekil 7 (±5°)","MT_manifold alt yüzü, istasyon 3"),
     ("kap","kıskaç kaldırma kabı dış çapı",190.0,.1,"mm","Ö",U+" 3,14·D_s","MT_kiskac_kaldirma_kabi"),
     ("tork","tork kolu ucu, mandren ekseninden",T.L_MA/2-.5,.1,"mm","V","iki kolun ortası; bağlantı plakası ve 4 cıvata INST 106.1","MT_tork_kolu"),
    ]: _dv(*x)
_doldur()
if __name__=="__main__":
    k=kam_sayilari(); print(k); print("mil kamı r",np.linalg.norm(MK_P,axis=1).min(),np.linalg.norm(MK_P,axis=1).max(),"segman kamı r",np.linalg.norm(SK_P,axis=1).min(),np.linalg.norm(SK_P,axis=1).max())
    print("SR,TR",SR,TR,"ZR0",ZR0,"külb açı",np.degrees(kulb_aci(np.array([0,-7.75,-15.5]))),"alt kesilme",_GAP.min(),_GPH[_GAP.argmin()],"0,05 üstü",_GPH[_GAP<-.05][[0,-1]] if (_GAP<-.05).any() else None); y=_KiskacGercek(); print([(t,round(15*float(y(t)),4),round(15*float(T.Y["kiskac"](t)),4)) for t in (0,112,123,134,1336,1360,1400,1420,1426,1430,1432,1439,1440,1640,1660,1680,1700,1720)])
