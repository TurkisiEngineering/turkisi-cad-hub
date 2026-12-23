"""İş parçaları: bardağın istasyona GELDİĞİ andaki hali (ev konumu θ=0). Hepsi hesaplanan bardak ölçülerinden üretilir.
Bardak yerel koordinatı: u = taban kenarından ağza doğru eksenel uzaklık (0..111,3 bitmiş; 120,9 kıvrılmamış kenar), r = yarıçap."""
from iskelet import *
G,D=T.T_GOVDE,T.T_DIP; UD=T.DIP_GIRINTI; H=T.BARDAK_BOY; UK=H+9.6
def ri(u): return T.D_MANDREN/2+(u-UD)*T.tanK           # gövde iç yüzü = mandren yüzeyi
def dis(u,k=G): return ri(u)+k/T.cosd(T.KONI)
def disk(koni=True,g=.01,ara=0.):
    """etekli dip diski; etek taban kenarına doğru. koni: sarıldıktan sonra etek gövde koniğine uyar; ara: mil yüzüyle temas payı"""
    e=lambda u:(ri(u) if koni else T.D_MANDREN/2)-g; a,b=UD-ara,UD-T.DIP_ETEK
    return [(0,a),(e(a),a),(e(b),b),(e(b)-D,b),(e(a-D)-D,a-D),(0,a-D)]
def govde(asama):
    """'duz' katlanmamış boru, 'icekivrik' alt uç içe katlanmış, 'onkivrik' ağız kısmen kıvrılmış, 'bitmis' ağız kıvrımı 3,5 mm"""
    g=.01; a=-T.DIP_KATLAMA; P=[]
    if asama=="duz": P=[(ri(a)+g,a),(dis(a)+g,a),(dis(UK)+g,UK),(ri(UK)+g,UK)]; return P
    # taban kıvrımı: dış duvar u=0'da 180° döner, iç kat disk eteğinin içinden diske doğru çıkar
    ic=lambda u:ri(u)-D-2*g; t=G+D+3*g; y=(t+G)/2; n=9; k0=dis(y)+g
    dal=[(k0-y+y*math.cos(q),y-y*math.sin(q)) for q in np.linspace(0,math.pi,n)]        # dış yay
    dal+= [(ic(UD-D-.15)-G,UD-D-.15),(ic(UD-D-.15),UD-D-.15),(ic(y+.4),y+.4)]
    y2=y-G; dal+=[(k0-y+y2*math.cos(q),y-y2*math.sin(q)) for q in np.linspace(math.pi,0,7)]
    alt=dal
    if asama=="icekivrik": return alt+[(ri(UK)+g,UK),(dis(UK)+g,UK)]
    R=T.KIVRIM/2; 
    if asama=="onkivrik":     # ağız payı 9,7 mm: üst uç dışa 150° dönmüş açık kıvrım (merkez yarıçapı 2,4)
        ro=2.6; u0=UK-ro*math.radians(200)+.5; cx=dis(u0)+g+ro-G; S=[(cx-ro*math.cos(q),u0+ro*math.sin(q)) for q in np.linspace(0,math.radians(200),11)]; I=[(cx-(ro-G)*math.cos(q),u0+(ro-G)*math.sin(q)) for q in np.linspace(math.radians(200),0,11)]; return alt+S+I
    cx=T.BARDAK_AGIZ/2-R; u0=H-R; S=[(cx-R*math.cos(q),u0+R*math.sin(q)) for q in np.linspace(math.radians(-12),math.radians(325),21)]; I=[(cx-(R-G)*math.cos(q),u0+(R-G)*math.sin(q)) for q in np.linspace(math.radians(325),math.radians(-4),19)]
    ud=u0-2.0; return alt+[(ri(ud)+g,ud)]+S+I+[(dis(ud)+g,ud)]      # duvar kıvrımın 2 mm altına kadar gerçek konide kalır, sonra kıvrıma geçer
# taslak (düz açınım): koni açınımı, merkez açı ve yarıçaplar
sK=T.sind(T.KONI); L1=(ri(-T.DIP_KATLAMA)+G/2)/sK; L2=(ri(UK)+G/2)/sK; ACIM=360*sK; BIND=math.degrees(T.DIKIS/((L1+L2)/2))
def c_uc(taret,k,R0,yon):
    """bardak çerçevesi: z = u yönü"""
    o,a=(T.M0,T.ACI_M[k]) if taret=="M" else (T.A0,T.ACI_A[k]); c=c_kol(o,a,T.Z_MANDREN); return c.oteki((R0,0,0),(0,0,1),(yon,0,0))
c_man=lambda k:c_uc("M",k,T.R_TABAN,-1)                       # mandrende: u artınca R azalır
c_agz=lambda k:c_uc("A",k,T.A_AGIZ-H,1)
def taslak(m,ad,k):
    """transfer durağı k'da düz taslak; iç yay merkezi kol ekseninde, iç kenarın kol üzerindeki noktası R=L_TM-R_ETEK"""
    c=c_kol(T.T0,T.ACI_T[k],T.Z_TASLAK-G/2); r0=T.L_TM-T.R_ETEK; x0=r0-L1; a=math.radians(ACIM/2+BIND/2); e=m._ad("es"); m.eskiz(e,c); p=lambda R,t:fl((x0+R*math.cos(t),R*math.sin(t)))
    m.komut("sketch.line",points=[p(L1,a),p(L2,a)]); m.komut("sketch.arc.three_point",start=p(L2,a),end=p(L2,-a),through=p(L2,0)); m.komut("sketch.line",points=[p(L2,-a),p(L1,-a)]); m.komut("sketch.arc.three_point",start=p(L1,-a),end=p(L1,a),through=p(L1,0)); m.komut("sketch.finish"); m.komut("solid.extrude",sketch=e,distance=G,**m._op(ad,"new",None)); m.renk("kagit",ad)
def itici_ev(k): return T.ITICI_STROK*float(T.Y["AT_itici"](360.*k)) if "AT_itici" in T.Y else 0.0       # θ=0'da k durağındaki iticinin çıkıklığı
_D="taslak geldiği düz haliyle çizilir; sarma takımı kağıdı mandrenin çevresine sarar"
IZIN=[("SR_Kanat","IS_taslak3",_D),("SR_Cubuk","IS_taslak3",_D),("SR_pabuc","IS_taslak3",_D),("SR_pabuc","IS_taslak2","pabuç, gelen düz taslağa taret durduktan sonra değer ve kağıdı mandrene kaldırır"),
 ("IK_merdane","IS_M4_govde","gövde alt ucu kıvrılmamış çizilir; makaralar bu payı içe kıvırır"),("DS_merdane_tirtil","IS_M5_govde","tırtıllı merdane kıvrılmış dibi sıkıştırır; kağıt sıkışmamış kalınlığıyla çizilir")]
KAIDE_ACIKLIK=[]
BILGI="İş parçaları istasyona gelen halleriyle taretlere bağlı durur: disk, düz taslak, sarılmış gövde, dibi kıvrılmış, ağzı ön kıvrılmış ve bitmiş bardak. İşlem anındaki biçim değişimi görüntüleyicide canlandırılır."
DV=[dict(id="IS_L1",ne="taslak iç yarıçapı",nominal=round(L1,2),tol=.05,birim="mm",sinif="H",kaynak="koni açınımı",olcum="IS_taslak1 iç yay"),dict(id="IS_L2",ne="taslak dış yarıçapı",nominal=round(L2,2),tol=.05,birim="mm",sinif="H",kaynak="koni açınımı",olcum="IS_taslak1 dış yay"),dict(id="IS_aci",ne="taslak açısı (bindirme dahil)",nominal=round(ACIM+BIND,3),tol=.02,birim="°",sinif="H",kaynak="360·sin(6,04°)+8 mm bindirme",olcum="IS_taslak1 yan kenarlar arası açı"),
    dict(id="IS_boy",ne="bitmiş bardak boyu",nominal=H,tol=.05,birim="mm",sinif="B",kaynak="Huhtamaki 50001881",olcum="IS_A4_govde eksenel boy"),dict(id="IS_agiz",ne="bitmiş ağız dış çapı",nominal=T.BARDAK_AGIZ,tol=.1,birim="mm",sinif="B",kaynak="Huhtamaki 50001881",olcum="IS_A4_govde en büyük çap")]
def kur(m):
    m.grup("IS")
    def bag(ad,ust): m.kaynak("J_"+ad,ust,ad,(0,0,0))
    for k in (1,2,3,4,5,6):
        n=f"IS_M{k}"; m.uzuv(n,"IS"); c=c_man(k); m.donel(n+"_disk",c,disk(k>2,ara=.01)); m.renk("kagit",n+"_disk")
        if k>2: m.donel(n+"_govde",c,govde("duz" if k<5 else "icekivrik")); m.renk("kagit",n+"_govde")
        bag(n,"MandrenTareti")
    for k in (1,2,3,4,5):
        n=f"IS_A{k}"; m.uzuv(n,"IS"); it=f"AT_itici:{k+1}" if "J_AT_itici_0" in m.mafsallar else None; c=c_agz(k).oteki((0,0,itici_ev(k) if it else 0)); m.donel(n+"_disk",c,disk()); m.donel(n+"_govde",c,govde({1:"icekivrik",2:"icekivrik",3:"onkivrik"}.get(k,"bitmis"))); m.renk("kagit",n+"_disk",n+"_govde"); bag(n,it or "AgizTareti")      # bardak iticinin plakasına oturur, itilince birlikte çıkar
    for k in (1,2,3): n=f"IS_T{k}"; m.uzuv(n,"IS"); taslak(m,f"IS_taslak{k}",k); bag(n,"TransferTareti")
