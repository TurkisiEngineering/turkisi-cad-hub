"""PMC-1002 CAD modelinin tek veri kaynağı: ölçüler, yerleşim, zamanlama ve hareket yasaları.
Sınıflar: B = belgede yazan değer · Ö = belgedeki çizimden ölçeklenen · H = hesaplanan · V = tasarım varsayımı.
Eksenler: orijin mandren taret ekseni ile kaide üst yüzünün kesişimi, +X sağ, +Y operatörden arkaya, +Z yukarı. mm, derece."""
import math, numpy as np
from collections import OrderedDict
PAR=OrderedDict()
def P(ad,deger,birim,sinif,kaynak,aciklama=""):
    assert sinif in "BÖHV" and ad not in PAR,ad
    PAR[ad]=(deger,birim,sinif,kaynak,aciklama); globals()[ad]=deger; return deger
pi=math.pi; sind=lambda a:math.sin(math.radians(a)); cosd=lambda a:math.cos(math.radians(a))

# ---------------------------------------------------------------- hareket yasası (değiştirilmiş sinüs)
def ms(T):
    """Değiştirilmiş sinüs: (s, v, a); T 0..1 dışında kırpılır. Cv=1,7596 Ca=5,528"""
    T=np.clip(np.asarray(T,float),0,1); k=4+pi
    a=(pi*T-np.sin(4*pi*T)/4)/k; b=(2+pi*T-9/4*np.sin(4*pi*T/3+pi/3))/k; c=(4+pi*T-np.sin(4*pi*T)/4)/k
    s=np.where(T<=1/8,a,np.where(T<=7/8,b,c))
    va=(pi-pi*np.cos(4*pi*T))/k; vb=(pi-3*pi*np.cos(4*pi*T/3+pi/3))/k
    aa=4*pi**2*np.sin(4*pi*T)/k; ab=4*pi**2*np.sin(4*pi*T/3+pi/3)/k
    m=(T<=1/8)|(T>7/8)
    return s,np.where(m,va,vb),np.where(m,aa,ab)
class Yasa:
    """Periyodik yasa. dug: [(θ, değer), ...] artan θ; aynı değerli komşular durak, farklılar değiştirilmiş sinüs geçiş.
    Son düğümden (ilk düğüm + periyot)a dönüş de aynı kuralla. çağrı: yasa(θ) -> değer; yasa.vua(θ) -> (s, ds/dθ°, d²s/dθ°²)"""
    def __init__(s,dug,periyot=360.0,ad=""):
        s.d=[(float(a),float(b)) for a,b in dug]; s.p=float(periyot); s.ad=ad
        assert all(s.d[i][0]<s.d[i+1][0] for i in range(len(s.d)-1)) and s.d[-1][0]<s.d[0][0]+s.p,(ad,dug)
        s.g=s.d+[(s.d[0][0]+s.p,s.d[0][1])]
    def vua(s,th):
        th=np.asarray(th,float); r=(th-s.d[0][0])%s.p+s.d[0][0]; S=np.zeros_like(r);V=np.zeros_like(r);A=np.zeros_like(r)
        for (a,ya),(b,yb) in zip(s.g[:-1],s.g[1:]):
            m=(r>=a)&(r<=b); x,v,q=ms((r-a)/(b-a)); h=yb-ya
            S=np.where(m,ya+h*x,S); V=np.where(m,h*v/(b-a),V); A=np.where(m,h*q/(b-a)**2,A)
        return S,V,A
    def __call__(s,th): return s.vua(th)[0]
    @property
    def strok(s): v=[b for _,b in s.d]; return max(v)-min(v)

# ---------------------------------------------------------------- hız ve çevrim
P("n_uretim",300,"adet/dk","B","S1 s.2","azami üretim hızı")
P("n_tasarim",330,"adet/dk","B","S1 s.2","tasarım hızı")
P("ENDEKS_BAS",200.0,"°","V","US5337622A PDF s.13: klasik endeksli taret örneği 160° hareket / 200° durak; PMC-1002 için yayımlanmış değer yok","ana mil açısı, θ=0 durak başlangıcı")
P("ENDEKS_ACI",160.0,"°","V","US5337622A PDF s.13","üç taret aynı pencerede ilerler")
def tau(th):
    """tamamlanan bölüntü sayısı (kesirli). θ=0..200 durak, 200..360 endeks"""
    th=np.asarray(th,float); n=np.floor(th/360); r=th-360*n; return n+ms((r-ENDEKS_BAS)/ENDEKS_ACI)[0]

# ---------------------------------------------------------------- yerleşim
P("Z_MANDREN",266.7,"mm","B","INST 106.1 s.2 (10,500 in)","mandren ekseninin kaide üstünden yüksekliği")
P("Z_DIP",266.827,"mm","B","INST 106.1 s.2 (+0,005 in)","dip hazırlama ve dip son işlem istasyon ekseni")
P("Z_ZEMIN",-840.0,"mm","Ö","S1 s.2 yan görünüş, 79 in = 163 px ölçeği (±15 mm)","zemin; kaide üstü 0")
P("KAIDE_KALINLIK",31.75,"mm","Ö","INST 98.1 çizimi, ≈31 mm","kaide plakası")
P("KAIDE_X",(-968.0,1484.0),"mm","Ö","S1 s.2 plan; ölçek yazılı 98 in ayak aralığından","")
P("KAIDE_Y",(-923.0,701.0),"mm","Ö","S1 s.2 plan","")
P("N_M",7,"adet","Ö","S1 s.2 planı görsel sayımı; INST 90.3 yedi takipçi seti yalnız endeks kamı içindir, yazılı mandren adedi yok","mandren sayısı")
P("N_A",7,"adet","Ö","S1 plan ve US7686753B2 Şekil 1 sayımı","ağız kalıbı sayısı")
P("N_T",5,"adet","H","S1 s.2 sayımı; SB 229.1 on takipçi / INST 90.3 çift ağız = 5 bölüntü; SB 217.2 beş adaptör plakası","transfer tutucu modülü sayısı")
P("L_TM",556.6,"mm","Ö","S1 s.2 plan","transfer-mandren eksen uzaklığı")
P("L_MA",620.2,"mm","Ö","S1 s.2 plan","mandren-ağız eksen uzaklığı")
P("A_MA",math.degrees(math.atan2(112,610)),"°","Ö","S1 s.2 plan (610, 112)","mandrenden ağız taretine doğrultu")
adimM=360/7; adimA=360/7; adimT=72.0
A_SARMA=A_MA+4*adimM                      # 216,118°: mandrenden transfer taretine doğrultu; S1 ölçümü 216,12°
M0=np.array([0.,0.]); A0=L_MA*np.array([cosd(A_MA),sind(A_MA)]); T0=L_TM*np.array([cosd(A_SARMA),sind(A_SARMA)])
# mandren istasyonları (saat yönünde ilerler), k=0..6
IST_M=["dip_hazirlama","dip_isitma_on","sarma","dip_isitma","ice_kivirma","dip_son","devir"]
ACI_M=[A_SARMA+(2-k)*adimM for k in range(7)]
# ağız taret istasyonları (saatin tersine)
IST_A=["alma","yaglama","on_kivirma","son_kivirma","kapak_kanali","tahliye","bos"]
ACI_A=[A_MA+180+k*adimA for k in range(7)]
# transfer istasyonları (saatin tersine)
IST_T=["besleme","isitici1","isitici2","sarma","bos"]
ACI_T=[A_SARMA-180+(k-3)*adimT for k in range(5)]
# ---------------------------------------------------------------- ana mil ve endeks kamları
P("C_T",190.5,"mm","Ö","SB 229.1 vektör çizimi (7,50 in), 7/8 in saplamaya göre ölçek","transfer endeks eksen aralığı")
P("C_M",342.9,"mm","V","US5544537A Şekil 1 ≈340 mm; 13,5 in seçildi","mandren endeks eksen aralığı")
def _mil():
    from scipy.optimize import brentq
    f=lambda b:-T0[0]*math.sin(b)+T0[1]*math.cos(b)+C_M-C_T
    return math.degrees(brentq(f,math.radians(5),math.radians(40)))
P("BETA",_mil(),"°","H","tek doğrusal mil, C_T ve C_M koşulundan; servis fotoğrafı ≈18°, US5544537A ≈20°","ana milin planda +X ile açısı")
U=np.array([cosd(BETA),sind(BETA)]); NV=np.array([-sind(BETA),cosd(BETA)])       # mil doğrultusu û, dik t̂ (taretlere doğru)
P("C_A",float(NV@A0+C_M),"mm","H","doğrusal mil koşulu; US5544537A Şekil 1 ≈245 mm","ağız endeks eksen aralığı")
P("Z_MIL",-334.0,"mm","V","INST 226.1 kesiti: takipçi ekseni alt gövdenin üst ucundan 334 mm aşağıda; gövde üst ucunun kaide üstünde olması varsayım","ana mil ekseni")
def st2xy(s,t): return U*s+NV*(t-C_M)
def xy2st(p): p=np.asarray(p,float)[:2]; return float(U@p),float(NV@p+C_M)
S_T,S_M,S_A=xy2st(T0)[0],0.0,xy2st(A0)[0]
# globoid takımları: C eksen aralığı, Rf makara orta yarıçapı, Ro makara yarıçapı, B makara genişliği, Z makara, H ağız sayısı, W kam yarı boyu, yon taret dönüşü (+1 saatin tersi)
P("GLOB_T",dict(C=C_T,Rf=104.0,Ro=19.05,B=22.225,Z=10,H=2,W=63.5,yon=1),"mm","Ö","SB 229.1 (10 takipçi, 1½ in makara, uç R115, kam boyu 5 in); INST 90.3 çift ağız","transfer")
P("GLOB_M",dict(C=C_M,Rf=160.0,Ro=31.75,B=38.1,Z=7,H=1,W=114.0,yon=-1),"mm","V","INST 90.3 fotoğraf ölçeği makara ≈68 mm, US5544537A kam boyu ≈228 mm; 2½ in makara seçildi. SB 082.1 eski kodu 2 in","mandren")
P("GLOB_A",dict(C=C_A,Rf=129.0,Ro=28.575,B=31.75,Z=7,H=1,W=91.0,yon=1),"mm","V","INST 90.3 fotoğraf ölçeği makara ≈58 mm, US5544537A kam boyu ≈182 mm; 2¼ in makara seçildi. SB 082.1 (model adı yok) 1½ in yazar","ağız")
P("AYAK_X",2489.2,"mm","B","S1 s.2: 98 in, plan ve ön görünüşte köşe ayaklarının eksenleri arası","X yönünde ayak aralığı")
P("AYAK_Y",1884.0,"mm","Ö","S1 s.2 plan: ayak merkezleri kaide plakasının dışında","Y yönünde ayak aralığı")
P("KAM_BOSLUK",0.018,"mm","H","yazılı 0,0025-0,033 mm aralığının (INST 90.3, B) ortası","endeks kamı-makara boşluğu")
# ---------------------------------------------------------------- ürün: 12 oz bardak
_H="Huhtamaki 50001881 (12 oz)"
P("BARDAK_AGIZ",89.6,"mm","B",_H,"kıvrık ağız dış çapı")
P("BARDAK_TABAN",59.9,"mm","B",_H,"taban dış çapı")
P("BARDAK_BOY",111.3,"mm","B",_H,"")
P("KIVRIM",3.5,"mm","B",_H,"ağız kıvrımı kalınlığı")
P("T_GOVDE",0.42,"mm","V","malzeme seçimi: başka üreticinin 12 oz kartonu 0,419 mm (US12234059B2 Tablo 1); TruServ 419 mikron sınıfı","gövde kartonu")
P("T_DIP",0.30,"mm","V","malzeme seçimi. TruServ föyünde dip kartonu 0,315 mm (kaplamasız), bir yüzü kaplı 0,348 mm; model ince sınıfta (0,287 + kaplama) kalır","dip kartonu")
P("DIP_GIRINTI",7.62,"mm","V","Visstun C913 dip derinliği 0,300 in değerinden benzetildi; Huhtamaki hacim hesabı ≈6,3 mm verir","taban kenarından diske; başka üreticinin bardağından")
P("DIP_ETEK",6.35,"mm","V","kaynak yok; 7,62 mm girintiye sığan 1/4 in","disk eteği")
P("DIP_KATLAMA",6.8,"mm","V","girintiye sığma koşulu","gövdenin içe katlanan payı")
P("KIVRIM_PAYI",9.7,"mm","H","π·(3,5−0,42)","ağız kıvırma payı, kesik kenar kıvrık ağız düzleminden 9,6 mm ileride")
P("DIKIS",8.0,"mm","V","US7311243: 6,35-9,5 mm aralığı","yan dikiş bindirmesi")
P("KONI",6.04,"°","H","Huhtamaki ölçülerinden yarı koniklik","")
P("D_MANDREN",60.7,"mm","H","bardak iç çapı, disk düzleminde","mandren uç çapı")
tanK=math.tan(math.radians(KONI))
# ---------------------------------------------------------------- taret yarıçapları (mandren ekseninden R)
P("R_UC",336.0,"mm","Ö","S1 plan 332-346 mm","mandren ucu (uzamış mil yüzü = burun kenarı = disk düzlemi)")
R_TABAN=R_UC+DIP_GIRINTI                  # bardak taban kenarı
R_ETEK=R_TABAN+DIP_KATLAMA                # katlanmamış gövde alt kenarı
R_AGIZ=R_TABAN-BARDAK_BOY                 # kıvrık ağız düzlemi
R_KESIK=R_AGIZ-9.6                        # kıvrılmamış ağız kenarı
def r_mandren(R): return D_MANDREN/2+(R_UC-R)*tanK     # mandren yüzey yarıçapı
P("R_GOBEK_M",150.0,"mm","V","S1 planından ≈141 mm, US5752907 oranından 139,6 mm okunur; kıskaç milleri ve mil geri yayı için 150 seçildi","yedigen gövde iç teğet yarıçapı")
P("R_KALIP",268.0,"mm","Ö","S1 plan ağız kalıbı flanşı R247-270","ağız kalıbı ön yüzü, ağız taret ekseninden")
P("R_GOBEK_A",145.0,"mm","V","S1 planından ≈154 mm iç teğet okunur; itici yayı ve omuz konumu için 145 seçildi","ağız gövdesi iç teğet yarıçapı")
P("R_TRANSFER",205.0,"mm","Ö","S1 plan transfer diski ≈204-208 mm","transfer diski")
P("Z_TASLAK",221.5,"mm","V","mandren altı ile 2-14 mm boşluk","taslak kartonun orta düzlemi")
P("MIL_STROK",7.9,"mm","Ö","SB 177.1 Şekil 1: ≈0,13·D_s","mandren mili uzama stroku")
P("KISKAC_KALKIS",15.0,"mm","Ö","US5752907 ≈0,24·D_s","dikiş kıskacı kalkışı")
# ağız taretinde bardak: kıvrık ağız düzlemi
A_AGIZ=R_KALIP+1.75                       # kıvrım alt kalıp kanalına yarım gömülü (kıvrımın dış ucu R_KALIP+1,75... )
DEVIR_YOL=(L_MA-A_AGIZ-9.6)-R_KESIK       # bardağın mandrenden kalıba kayma yolu
# ---------------------------------------------------------------- istasyon milleri (kaidedeki dikey 1:1 miller): taret merkezinden uzaklık
P("RS_DH",635.0,"mm","Ö","US5624367A Şekil 7: mil-mandren yüzü 299 mm","dip hazırlama")
P("RS_DI1",480.0,"mm","V","S1 plan istasyon gövdesi R≈370-840","ön dip ısıtma (reformer heat)")
P("RS_DI",480.0,"mm","V","S1 plan","dip ısıtma")
P("RS_IK",438.0,"mm","Ö","US5556364A Şekil 5: geri konumda mil-disk düzlemi 102 mm","içe kıvırma")
P("RS_DS",527.6,"mm","Ö","US5569143A Şekil 5-6: mil-bardak kenarı 181-186 mm; SB 235.1 takım ön yüzü 168 mm","dip son işlem")
P("RS_OK",440.0,"mm","V","S1 plan","ön kıvırma, ağız taretinden")
P("RS_SK",440.0,"mm","V","S1 plan","son kıvırma, ağız taretinden")
def yer(merkez,aci,R): return np.asarray(merkez)+R*np.array([cosd(aci),sind(aci)])
MILLER=OrderedDict([("DH",yer(M0,ACI_M[0],RS_DH)),("DI1",yer(M0,ACI_M[1],RS_DI1)),("DI",yer(M0,ACI_M[3],RS_DI)),("IK",yer(M0,ACI_M[4],RS_IK)),("DS",yer(M0,ACI_M[5],RS_DS)),("OK",yer(A0,ACI_A[2],RS_OK)),("SK",yer(A0,ACI_A[3],RS_SK))])
# ---------------------------------------------------------------- modüller arası arayüz ölçüleri
P("TUTUCU_R",146.0,"mm","V","","tutucu makarasının transfer ekseninden yarıçapı; makara ekseni radyal")
P("TUTUCU_Z",176.0,"mm","V","","tutucu kapalıyken makaranın alt noktası")
P("TUTUCU_KALKIS",12.0,"mm","V","","makara kalkışı; açık konumda makara altı 188")
P("PIM_ARALIK",0.508,"mm","B","SB 195.1 (0,020 in)","tutucu kapalı, pim aşağıdayken makara-pim aralığı")
P("PIM_YAY",13.0,"°","V","","açma pimi pabucunun ve kıskaç segmanının yarı açısı")
P("KISKAC_R",124.0,"mm","Ö","US5752907 2,04·D_s","kıskaç mil çifti ve boyunduruk makarasının mandren ekseninden yarıçapı")
P("KISKAC_MAK_D",48.0,"mm","Ö","US5752907 0,79·D_s","boyunduruk makarası çapı, ekseni radyal")
P("KISKAC_MAK_Z",57.7,"mm","Ö","US5752907 3,45·D_s","kıskaç kapalıyken boyunduruk makarası merkezi")
# ---------------------------------------------------------------- zamanlama (θ ana mil, 0 = durak başlangıcı). Hepsi V sınıfı: yayımlanmış faz yok.
Y=OrderedDict()
def yasa(ad,dug,kaynak="V: faz açısı yayımlanmamış",periyot=360.0): Y[ad]=Yasa(dug,periyot,ad); Y[ad].kaynak=kaynak; return Y[ad]
yasa("dh_cekme",[(15,0),(105,44.5),(150,44.5),(240,0)],"strok Ö US5624367A 44,5 mm; fazlar V")
P("DH_EKS",6.8,"mm","Ö","US5624367A Şekil 7-14 eksantrik ≈6,8 mm","kesme zımbası eksantriği (strok 13,6)")
P("DH_FAZ",30.0,"°","V","","kesme zımbası ön ölü noktası")
yasa("dh_web",[(225,0),(318,1)],"dip bandı ilerlemesi (adım kesri), zımba geri konumdayken")
yasa("di1",[(-20,0),(75,40),(130,40),(215,0)],"ön dip ısıtma memesi, strok V; US4490130A çevrimin ≈%50'si geride")
yasa("di",[(-20,0),(75,40),(130,40),(215,0)],"dip ısıtma memesi")
yasa("ik",[(-22,0),(88,32),(142,32),(242,0)],"içe kıvırma taşıyıcısı, strok Ö US5556364A 32 mm")
P("IK_DEVIR",2,"dev/çevrim","V","US5556364A 300-600 dev/dk; 300 adet/dk'da 600 dev/dk","içe kıvırma kafası")
yasa("ds1",[(-50,0),(25,21.3),(159,21.3),(234,0)],"dip son işlem 1. kızak, strok Ö SB 235.1 kam 59→80,3")
yasa("ds2_ek",[(10,0),(45,12.9),(139,12.9),(174,0)],"2. kızağın göreli ilerlemesi, Ö SB 235.1 34,2−21,3")
P("DS_DEVIR",5,"dev/çevrim","V","US5569143A en az 1, tipik 1¼ tur; durakta sığması için 1500 dev/dk","tırtıllı merdane iğinin dönüşü")
yasa("sarma_pabuc",[(-20,0),(20,1),(160,1),(215,0)],"alt pabuç kursu (0..1 kesir); taslağa değme θ≈354, taret 0,3 mm içinde durmuşken")
yasa("sarma_A",[(12,0),(92,.95),(107,1),(150,1),(222,0)],"önce kapanan kanat (0..1 kesir); açılar Ö US3745891A Şekil 7: 80/15/35/72")
yasa("sarma_B",[(20,0),(100,.95),(115,1),(150,1),(222,0)],"sonra kapanan kanat, 8° geriden")
yasa("tutucu",[(14,0),(36,1),(2*360+60,1),(2*360+85,0)],"tutucu açıklığı (0 kapalı,1 açık); θ, tutucunun sarma istasyonuna varışından; besleme istasyonu 2 çevrim sonra",5*360.0)
yasa("kiskac",[(105,1),(154,0),(3*360+200+0.35*160,0),(3*360+200+0.95*160,1)],"dikiş kıskacı kalkışı (1 açık); θ, mandrenin sarma istasyonuna varışından",7*360.0)
yasa("pim_sarma",[(14,0),(36,1),(250,1),(308,0)],"sarma istasyonundaki tutucu açma pimi (0 aşağı, 1 yukarı)")
yasa("pim_besleme",[(60,1),(85,0),(250,0),(308,1)],"besleme istasyonundaki tutucu açma pimi")
yasa("segman",[(105,1),(154,0),(250,0),(308,1)],"halka kamın sarma istasyonundaki hareketli segmanı (1 yukarı: kıskaç açık)")
yasa("mil_uzama",[(200+0.25*160,0),(200+0.75*160,1),(3*360+200+0.25*160,1),(3*360+200+0.75*160,0)],"mandren mili uzaması; θ, mandrenin dip ısıtma istasyonuna varışından",7*360.0)
yasa("itici",[(4*360+200+0.55*160,0),(4*360+200+0.98*160,1),(5*360+200+0.05*160,1),(5*360+200+0.5*160,0)],"ağız kalıbı iticisi; θ, kalıbın alma istasyonuna varışından",7*360.0)
P("ITICI_STROK",10.0,"mm","V","226-500 pimi (Ø19,1×114) arkadan itiliyor; strok yayımlanmamış","ağız kalıbı iticisi")
yasa("yaglama",[(0,0),(75,45),(110,45),(185,0)],"tamper/yağlama")
yasa("ok",[(-22,0),(92,32),(118,32),(232,0)],"ön kıvırma kafası")
yasa("sk",[(-22,0),(92,32),(118,32),(232,0)],"son kıvırma kafası")
yasa("isitici",[(-25,0),(20,1),(175,1),(222,0)],"taslak ısıtıcıları yaklaşması")
P("BES_ORAN",0.25,"dev/çevrim","H","4 vakum mili, çevrim başına bir taslak (INST 96.1)","besleme kafası")
yasa("devir_bardak",[(18,0),(112,1)],"bardağın hava ile kalıba kayması (iş parçası, 0..1); sonraki çevrimde yeniden başlar")
yasa("tahliye_bardak",[(15,0),(120,1)],"bardağın tahliyesi (iş parçası)")

def tablo():
    return [(k,)+v for k,v in PAR.items()]
if __name__=="__main__":
    print("β",round(BETA,3),"C_A",round(C_A,2),"T0",T0.round(2),"A0",A0.round(2),"S_T",round(S_T,1),"S_A",round(S_A,1))
    for k,v in MILLER.items(): print(k,v.round(1),"(s,t)",[round(q,1) for q in xy2st(v)])
    print("R_TABAN",R_TABAN,"R_ETEK",R_ETEK,"R_AGIZ",round(R_AGIZ,2),"R_KESIK",round(R_KESIK,2),"DEVIR_YOL",round(DEVIR_YOL,2))
    print("istasyon açıları M",[round(a%360,2) for a in ACI_M],"A",[round(a%360,2) for a in ACI_A],"T",[round(a%360,2) for a in ACI_T])
    for k,y in Y.items(): print(k,"strok",round(y.strok,3),"periyot",y.p,[(round(a,1),b) for a,b in y.d])
    from collections import Counter; print(Counter(v[2] for v in PAR.values()))
