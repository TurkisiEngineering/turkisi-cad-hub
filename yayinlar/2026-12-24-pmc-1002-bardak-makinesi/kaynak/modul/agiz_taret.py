"""Ağız tareti (AT_): yedigen göbek, yedi dişi ağız kalıbı, yedi itici ve taretle dönmeyen orta direk (itici kamı, hava dağıtıcısı, tork kolu).
Çerçeve c_kol: x kalıp ekseni boyunca dışa, z yukarı. R: ağız taret ekseninden uzaklık. Sınıflar satır sonunda (B/Ö/H/V)."""
from iskelet import *
from sc import _ofset
from transfer_taret import yay_profil
A7=360/7; ZA=T.Z_MANDREN
ZB0,ZB1=190.0,2*T.Z_MANDREN-190.0                       # göbek 153,4 yüksek, bardak eksenine ortalı; V (sözleşme 150-160)
R_TB=T.A_AGIZ-T.BARDAK_BOY; R_DISK=R_TB+T.DIP_GIRINTI-T.T_DIP   # kalıptaki bardağın taban kenarı 158,45 ve dip diskinin iticiye bakan yüzü 165,77, H
BOS=0.15                                                # kalıp-bardak boşluğu, V (sözleşme)
def rk(R): return T.BARDAK_TABAN/2+BOS+(R-R_TB)*T.tanK  # koni delik yarıçapı; yarı açı 6,04° H (US3065677 ≈6° B)
RG=T.BARDAK_AGIZ/2-T.KIVRIM/2                           # kıvrım kanalı orta yarıçapı 43,05, H
# itici pimi 226-500 (Ö, SB 194.1 şekli; kanal ölçüleri B): boy 114, Ø19,05, ön plaka Ø52x6,2, omuz Ø44,5x4,9, gövde Ø22,5
R_ON=R_DISK-0.3; R_UC=R_ON-114.0; R_KURE=12.7           # plaka ön yüzü, küresel kuyruk ucu; küre 12,7 V (şekilde ≈12,2)
R_OMUZ=R_UC+54.5; R_KANAL=R_OMUZ-48.18                  # 48,18 B
S0,S1,S2,S3=4.49,4.99,5.01,5.51                         # itici kalkış/iniş taret konumları (istasyon birimi), V
class _Itici:
    """Fiziksel sabit kamın gerçekleştirebildiği itici yasası: kalkış taret AÇISININ değiştirilmiş sinüs fonksiyonu.
    T.Y['itici'] θ'ya göre yazıldığından taret dururken biter; kam tepesinde eğrilik 0,9 mm'ye düşüyor, 12,7'lik kuyruk izleyemiyordu."""
    p=7*360.0; ad="AT_itici"; strok=1.0
    def acidan(s,n): n=np.asarray(n,float)%7; return np.where(n<5,T.ms((n-S0)/(S1-S0))[0],1-T.ms((n-S2)/(S3-S2))[0])
    def __call__(s,th): return s.acidan(T.tau(th))
YASA=_Itici(); T.Y["AT_itici"]=YASA
def rho(al): return R_UC+R_KURE+T.ITICI_STROK*YASA.acidan(np.asarray(al)/A7)      # küre merkezinin taret ekseninden uzaklığı; al: alma istasyonundan açı
KAIDE_ACIKLIK=[]; IZIN=[]
def kol(i,z=0): return c_kol(T.A0,T.ACI_A[i],z)
def eks(c): return Cerceve(c.p((0,0,ZA)),c.v((0,0,1)),c.v((1,0,0)))               # donel için: z = kalıp ekseni (dışa), x = yukarı
def yedigen(a): return [(a/T.cosd(A7/2)*T.cosd(A7*(k+.5)),a/T.cosd(A7/2)*T.sind(A7*(k+.5))) for k in range(7)]
def tarete_bagli(m):
    m.ac("AgizTareti"); c0=kol(0); g="AT_gobek"; m.profil(g,c0.oteki((0,0,ZB0)),yedigen(T.R_GOBEK_A),ZB1-ZB0)
    m.donel(None,c0,[(0,189),(29,189),(29,192),(40.05,192),(40.05,212),(67,212),(67,ZB1+1),(0,ZB1+1)],"cut",g)
    for i in range(7):
        e=eks(kol(i)); m.donel(None,e,[(0,60),(14,60),(14,100),(24,100),(24,146),(0,146)],"cut",g); m.delik(g,8,(118,0,ZA+20),(0,0,1),60,kol(i))
    m.boru("AT_mil_flansi",164,100,(0,0,165),(0,0,1),24.95,c0); m.sil("AT_flans_civata",12,(68,0,157),(0,0,1),8,c0.don(A7/2))
    k="AT_ust_kapak"; m.donel(k,c0,[(40.05,333),(52,333),(52,ZB1),(140,ZB1),(140,ZB1+12),(32,ZB1+12),(32,353.1),(40.05,353.1)])
    for i in range(7): m.delik(k,8,(118,0,ZB1-1),(0,0,1),14,kol(i))
    m.sil("AT_kapak_civata",11,(133.8,0,ZB1+12),(0,0,1),5.5,c0.don(A7/2))
    c=kol(0); e=eks(c); d="AT_kalip"; u="AT_alt_kalip"; t20=math.tan(math.radians(20)); f=lambda r: T.R_KALIP-(r-47)*t20       # ön yüz boşaltması 20° B US3065677
    m.donel(d,e,[(27.05,145.02),(60,145.02),(60,155),(46,157),(46,243),(60,248),(60,f(60)),(52.02,f(52.02)),(52.02,253.98),(rk(253.98),253.98),(rk(158),158),(26.2,158),(26.2,156.6),(27.05,156.6)])
    r0=rk(T.R_KALIP-1.1); a0=math.degrees(math.acos((r0-RG)/(T.KIVRIM/2))); rk_=T.KIVRIM/2/math.cos(math.radians(a0/46)); kan=[(RG+rk_*T.cosd(a),T.R_KALIP-rk_*T.sind(a)) for a in np.linspace(0,a0,24)]      # yarım yuvarlak kanal; kirişler yaya dıştan teğet
    m.donel(u,e,[(rk(254),254),(52,254),(52,f(52)),(47,T.R_KALIP)]+kan); q=Cerceve(c.p((0,6,ZA)),c.v((1,0,0)),c.v((0,-1,0)))
    m.profil(None,q,[(158.2,rk(158.2)-3),(270,rk(270)-3),(270,rk(270)+.45),(158.2,rk(158.2)+.45)],12,op="cut",h=[d,u])                                               # yan dikiş boşluğu 12 x 0,45, V
    m.donel("AT_itici_yatagi",e,[(9.56,72),(13.99,72),(13.99,100.01),(23.9,100.01),(23.9,R_OMUZ-.05),(9.56,R_OMUZ-.05)])                                              # 226-501
    m.donel("AT_yay_kapagi",e,[(11.6,153),(11.6,156.5),(27,156.5),(27,145.05),(20.5,145.05),(20.5,153)]); B=[d,u,"AT_itici_yatagi","AT_yay_kapagi"]
    for j in range(4): b=f"AT_kalip_civata{j+1}"; m.sil(b,13,(53*T.cosd(45+90*j),53*T.sind(45+90*j),155),(0,0,1),7,e); B.append(b)
    m.birlestir(d,B[4:],"cut",sakla=True)          # cıvata yuvaları desenden önce açılır ki yedi kalıpta da olsun
    m.renk("mavi",g); m.renk("celik",k,"AT_mil_flansi"); m.renk("alu",d); m.renk("takim",u); m.renk("bronz","AT_itici_yatagi"); m.renk("celik","AT_yay_kapagi"); m.renk("siyah","AT_kapak_civata","AT_flans_civata",*B[4:])
    m.daire_desen(B+["AT_kapak_civata","AT_flans_civata"],c_taret("A"),7)
def itici(m):
    """itici pimi (geri konumda): küresel kuyruk sabit kamda, yay geri çeker"""
    c=kol(0); e=eks(c); m.uzuv("AT_itici","AT"); p="AT_itici_pimi"; am=math.degrees(math.asin(9.525/R_KURE)); C=R_UC+R_KURE
    m.donel(p,e,[(0,R_UC)]+[(R_KURE*T.sind(a),C-R_KURE*T.cosd(a)) for a in np.linspace(0,am,16)[1:]]+[(9.525,R_KANAL),(8.941,R_KANAL),(8.941,R_KANAL+2.184),(9.525,R_KANAL+2.184),(9.525,R_OMUZ),(22.25,R_OMUZ),(22.25,R_OMUZ+4.9),(11.25,R_OMUZ+4.9),(11.25,R_ON-6.2),(26,R_ON-6.2),(26,R_ON),(0,R_ON)])
    m.boru("AT_itici_segman",24,17.9,(0,0,R_KANAL+.06),(0,0,1),2.0,e); y="AT_itici_yayi"
    m.donel(y,e,yay_profil(19,3.5,R_OMUZ+4.95,31.6,5))
    m.renk("turuncu",p); m.renk("siyah","AT_itici_segman"); m.renk("beyaz",y)
def direk(m):
    """dönmeyen grup: Ø50 direk, itici kamı, yataklar, hava dağıtıcısı, tork kolu"""
    c=kol(0); m.uzuv("AT_direk","AT",sabit=True); m.sil("AT_orta_direk",50,(0,0,-400),(0,0,1),900,c); B=[]
    al=np.arange(0,360,.25); r=rho(al); a=np.radians(al); C=_ofset(np.stack([r*np.cos(a),r*np.sin(a)],1),R_KURE,True)           # kam çevresi = küre merkezi yolunun 12,7 içeri ofseti
    sec=[j for j,x in enumerate(al) if (x%1==0 if A7*4.4<x<A7*5.6 else x%6==0)]; m.egri_profil("AT_itici_kami",c.oteki((0,0,ZA-10)),C[sec],20,delikler=[(0,0,50)],eskiz_ad="AT_kam_cevresi"); m.boru("AT_kam_gobegi",76,50,(0,0,ZA-32),(0,0,1),21.95,c)
    for n,z in (("alt",192.05),("ust",337.0)): m.boru("AT_rulman_"+n,80,50,(0,0,z),(0,0,1),16,c); B.append("AT_rulman_"+n)
    n="AT_hava_dagitici"; z0=ZB1+12.05; m.donel(n,c,[(25,z0),(127,z0),(127,z0+16),(42,z0+16),(42,z0+36),(25,z0+36)])
    for b,s in ((-9,4*A7+18),(5*A7-9,18)): m.donel(None,c.don(b+s),[(113,z0-1),(123,z0-1),(123,z0+6),(113,z0+6)],"cut",n,aci=s)       # vakum yayı (alma..kapak kanalı) ve basınç yayı (tahliye), V
    for j,ist in enumerate((2,5)):
        q=kol(ist); h=f"AT_hava_rakoru{j+1}"; m.delik(n,9,(118,0,z0+5),(0,0,1),12,q); m.sil(h,18,(118,0,z0+16),(0,0,1),24,q); m.sil(None,14,(118,0,z0+31),(-1,0,0),26,q,"join",h); B.append(h)
    m.boru("AT_ara_boru",64,50,(0,0,z0+36),(0,0,1),462-z0-36,c)
    q=c_kol(T.A0,T.A_MA+180); t="AT_tork_kolu"; m.sil(t,130,(0,0,462),(0,0,1),32,q); m.kutu(t,(0,T.L_MA/2-.5),(-35,35),(462,494),q,"join",t); m.delik(t,50,(0,0,461),(0,0,1),34,q); m.boru("AT_tork_somun",84,50,(0,0,494),(0,0,1),6,q)
    X=(232.0,284.0,T.L_MA-284,T.L_MA-232)                # bağlantı plakaları: iki tork kolunu 4 cıvatayla birleştirir (4 cıvata B INST 106.1; diğer yarı mandren_taret)
    for x in X[:2]: m.delik(t,16,(x,-36,478),(0,1,0),72,q)
    for s in (-1,1): m.profil(f"AT_tork_plakasi_{'ab'[s>0]}",Cerceve(q.p((0,45.05 if s>0 else -35.05,478)),q.v((1,0,0)),q.v((0,-1,0))),[(212,-14),(T.L_MA-212,-14),(T.L_MA-212,14),(212,14)],10,delikler=[(x,0,15.2) for x in X])
    for j,x in enumerate(X): b=f"AT_tork_civata{j+1}"; m.donel(b,Cerceve(q.p((x,0,478)),q.v((1,0,0)),q.v((0,1,0))),[(0,-54),(12,-54),(12,-45.1),(7.5,-45.1),(7.5,45.1),(12,45.1),(12,56),(0,56)]); B.append(b)
    m.renk("celik","AT_orta_direk",n,"AT_ara_boru","AT_tork_plakasi_a","AT_tork_plakasi_b",*B[:2]); m.renk("kam","AT_itici_kami","AT_kam_gobegi"); m.renk("bronz",*B[2:4]); m.renk("beyaz",t); m.renk("siyah","AT_tork_somun",*B[4:])
def kur(m):
    m.grup("AT"); tarete_bagli(m); direk(m); itici(m); o=c_taret("A").o; m.kopya("AT_itici",7,o,(0,0,1),A7)
    m.donme("J_AT_kam","AgizTareti","AT_direk",(0,0,300),(0,0,1),c_taret("A"),x=(1,0,0))                 # taret ile sabit kam arasındaki bağıl dönüş (kapalı çevrim)
    for i in range(7):
        h=T.ITICI_STROK*float(YASA(360.*i)); c=kol(i,ZA); n=f"AT_itici:{i+1}"
        if h>1e-9: m.komut("occurrence.move",occurrence=n,translate=fl(c.v((h,0,0))))
        m.kayma(f"J_AT_itici_{i}","AgizTareti",n,(120,0,0),(1,0,0),c,x=(0,0,1)); m.kam_bag("J_AT_kam",f"J_AT_itici_{i}","AT_kam_cevresi",(R_UC+R_KURE+h,0,0),R_KURE,n,(0,0,1),c)
def _kam_sayi():
    """kam: en büyük basınç açısı (°) ve merkez eğrisinin en küçük dışbükey eğrilik yarıçapı (mm)"""
    al=np.linspace(0,360,7201); r=rho(al); pa=np.degrees(np.arctan(np.gradient(r,np.radians(al))/r)); a=np.arange(0,360,.5); r=rho(a); return float(np.abs(pa).max()),float(egrilik(np.stack([r*np.cos(np.radians(a)),r*np.sin(np.radians(a))],1))[0])
KAM_BASINC,KAM_EGRI=_kam_sayi()
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=round(float(nominal),3),tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
_P="SB 194.1 şekli, 226-500"
DV=[_d("AT_ITICI_STROK","itici kursu",T.ITICI_STROK,.01,"mm","V","kaynakta yok","J_AT_itici_4: θ=360 değeri - θ=0 değeri"),
 _d("AT_ITICI_BOY","itici pimi toplam boyu",114,.05,"mm","Ö",_P,"AT_itici_pimi eksen boyu"),
 _d("AT_ITICI_CAP","itici pimi çapı",19.05,.02,"mm","Ö",_P+" (3/4 in)","AT_itici_pimi arka silindir çapı"),
 _d("AT_ITICI_PLAKA","itici ön plaka çapı",52,.02,"mm","Ö",_P,"AT_itici_pimi ön disk çapı"),
 _d("AT_ITICI_KANAL","segman kanalı-omuz uzaklığı",48.18,.02,"mm","B",_P+", 1,897 in; belge makine modeli yazmıyor","AT_itici_pimi kanal kenarı ile omuz yüzü arası"),
 _d("AT_ITICI_KANAL_CAP","segman kanalı çapı",17.882,.02,"mm","B",_P+", 0,704 in","AT_itici_pimi kanal çapı"),
 _d("AT_DISK_ARALIK","itici geri konumda plaka-dip diski aralığı",.3,.01,"mm","V","sözleşme","θ=0, AT_itici_pimi (AT_itici:2) ön yüzü ile IS_A1_disk arası (R165,47 / R165,77)"),
 _d("AT_KAM_TEMAS","itici kuyruğu ile sabit kam arası",0,.05,"mm","H","kam profili yasadan üretildi","inspect.clearance AT_itici_pimi (AT_itici:5,:6) - AT_itici_kami, θ=280..360 ve 0..280"),
 _d("AT_KAM_BASINC","itici kamı en büyük basınç açısı (sınır 30)",KAM_BASINC,.1,"°","H","yasa ve küre merkezi yolundan","kod: _kam_sayi()"),
 _d("AT_KAM_EGRILIK","itici kamı merkez eğrisi en küçük dışbükey yarıçapı (sınır 12,7)",KAM_EGRI,.2,"mm","H","yasa ve küre merkezi yolundan","kod: _kam_sayi()"),
 _d("AT_KALIP_YUZ","ağız kalıbı ön yüzünün taret eksenine uzaklığı",T.R_KALIP,.01,"mm","Ö","S1 plan","AT_alt_kalip en dış nokta"),
 _d("AT_KALIP_FLANS","kalıp ön flanşı çapı",120,.05,"mm","V","S1 planından 133 ±6 okunur; 12 oz takımına göre 120 seçildi","AT_kalip en büyük çap"),
 _d("AT_KALIP_KONI","kalıp konik deliğinin yarı açısı",T.KONI,.02,"°","H","bardak ölçülerinden; US3065677 ≈6° (B)","AT_kalip iç koni yarı açısı"),
 _d("AT_KANAL_R","kıvrım kanalı orta yarıçapı",RG,.02,"mm","H","89,6/2 - 3,5/2","AT_alt_kalip kanal dibi yarıçapı"),
 _d("AT_KANAL_DERIN","kıvrım kanalı derinliği",T.KIVRIM/2,.01,"mm","H","3,5 mm kıvrımın yarısı","AT_alt_kalip ön yüzü ile kanal dibi arası"),
 _d("AT_GOBEK_A","yedigen göbek iç teğet yarıçapı",T.R_GOBEK_A,.02,"mm","V","S1 planından ≈154 okunur","AT_gobek düz yüzünün taret eksenine uzaklığı"),
 _d("AT_ES_EKSEN","evde kalıp 0 ile mandren 6 eksen kaçıklığı",0,.01,"mm","H","istasyon açıları A_MA ve A_MA+180","θ=0, AT_alt_kalip ile mandren 6 silindir/koni eksenleri arası uzaklık"),
 _d("AT_EKSEN_Z","kalıp ekseni yüksekliği",T.Z_MANDREN,.01,"mm","H","mandren merkezi (INST 106.1, B) + eş eksenli aktarım","AT_alt_kalip ekseni Z")]
BILGI=("Ağız tareti yedi dişi kalıp taşır; bardak mandrenden havayla kalıba geçer, ön yüzdeki yarım yuvarlak kanal kıvrımın alt kalıbıdır. Tahliyeye girerken her kalıbın iticisi bardağı dibinden 10 mm ileri iter. "
 "İticinin küresel kuyruğu, taretle dönmeyen orta direğe bağlı sabit kamda yürür ve yayla geri döner. İtici pimi ölçüleri 226-500 çiziminden (SB 194.1); sabit kam, kurs ve hava dağıtıcısı düzeni varsayımdır. "
 "Direğin üstündeki tork kolu mandren taretinin koluna iki plaka ve dört cıvatayla bağlanır (INST 106.1).")
