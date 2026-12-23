"""İçe kıvırma istasyonu (roller incurl, mandren istasyonu k=4). Önek IK_.
Kaynaklar: US5556364A Şekil 5-10 (taşıyıcı, kam çifti, V ray, yaylı kovan), SB 182.2 kesiti (PMC-1002 kafa ölçüleri).
Yerel çerçeve: orijin istasyon mili ekseni, +x mandrene, +z yukarı. Taşıyıcı parçaları strok s=0 (geri) konumundaki x değerleriyle
yazılır ve θ=0 yasa değeri kadar (IK_X0) ileride çizilir. Sınıflar: B belgede yazan, Ö çizimden ölçeklenen, H hesaplanan, V varsayım."""
from iskelet import *
C=c_ist(T.M0,T.ACI_M[4],T.RS_IK); Yik=T.Y["ik"]; IK_X0=float(Yik(0)); HZ=T.Z_MANDREN
# ---- kam ve takipçi
R_MAK=25.4; B_MAK=31.75                    # Ö: takipçi 2 x 1,25 in (Şekil 5 ölçeği ≈Ø49x32)
R_UST=40.0; TOPLAM=122.6                   # Ö: üst kam temas yarıçapı 40..72, iki kamın toplamı 122,6
rho_on=lambda th:R_UST+R_MAK+Yik(th)                   # ön takipçi merkezi (üst kam, iter)
rho_arka=lambda th:TOPLAM-R_UST+R_MAK-Yik(th)          # arka takipçi merkezi (alt kam, geri çeker)
X_ON=R_UST+R_MAK; X_ARKA=-(TOPLAM-R_UST+R_MAK)         # taşıyıcı üzerindeki sabit takipçi yerleri (65,4 ve -108)
Z_UST,H_UST,Z_ALT,H_ALT=73.5,29.6,39.0,28.6            # Ö: kam orta düzlemleri ve kalınlıkları
# ---- biçimlendirme geometrisi (yerel x; disk düzlemi 102, bardak taban kenarı 94,38, kıvrılmamış kenar 87,58)
X_DISK=T.RS_IK-T.R_UC; X_TABAN=T.RS_IK-T.R_TABAN; X_ETEK=T.RS_IK-T.R_ETEK; STROK=Yik.strok
X_TAPA=X_DISK-0.8-STROK                    # H: tapa yüzü ileri konumda diskten 0,8 mm (iki karton kalınlığı)
R_TAPA=28.5                                # H: kıvrılmamış kenarın iç yarıçapı 28,82 olduğundan 0,3 boşlukla girer ve kıvrılmış ağızdan geri çıkar
R_BEL=28.1/2                               # Ö: SB 182.2 makara beli Ø28,1
X_MER=X_TABAN-R_BEL-STROK                  # H: makara beli ileri konumda bardak taban kenarına değer (makara braketten eksenel ayarlıdır)
MER_IC=28.8                                # H: makara küçük yüzü tapa kenarının 0,3 mm dışında
D_KASNAK,R_KAYIS,R_KAYIS_M=136.0,63.0,19.0  # kasnak Ø136 Ö; kayış orta yarıçapları V
ORAN_MOTOR=T.IK_DEVIR*R_KAYIS/R_KAYIS_M; ORAN_MER=T.IK_DEVIR*29.7/R_BEL   # H: kayış oranı; kağıt kenarında kaymasız yuvarlanma
ZM=113.3                                   # V: motor ekseninin kafa ekseninden yüksekliği
KAIDE_ACIKLIK=[("daire",float(C.o[0]),float(C.o[1]),120.0)]
def _ek(m): return m.k[-1]["params"]["name"]
def ozdes(m,c,adet):
    """son kesme/ekleme unsurunu c'nin z ekseni etrafında çoğalt"""
    m.komut("solid.pattern.circular",features=[_ek(m)],axis=dict(origin=fl(c.o),dir=fl(c.z)),count=adet,name=m._ad("oz"))
def govde_desen(m,ad,c,adet):
    """gövdeyi çoğalt; kopya adları <ad>_1, <ad>_2 ..."""
    m.komut("solid.pattern.circular",bodies=[ad],axis=dict(origin=fl(c.o),dir=fl(c.z)),count=adet,name=m._ad("gd"),body_name_template=ad+"_{i}"); return [ad]+[f"{ad}_{i}" for i in range(1,adet)]
def altigen(aa): r=aa/math.sqrt(3); return [(r*math.cos(math.radians(60*i+30)),r*math.sin(math.radians(60*i+30))) for i in range(6)]
def kayis_yolu(R,r,L,n=18):
    """kasnak (0,0) ve motor kasnağı (0,L) çevresindeki kapalı kayış çizgisi"""
    a=math.degrees(math.asin((R-r)/L)); A=np.radians(np.linspace(180-a,360+a,n)); B=np.radians(np.linspace(a,180-a,n//2))
    return [(R*math.cos(t),R*math.sin(t)) for t in A]+[(r*math.cos(t),L+r*math.sin(t)) for t in B]
def kur(m):
    c=C; k=c.oteki((IK_X0,0,0)); h=k.oteki((0,0,HZ),(0,0,1),(1,0,0))        # h: kafa ekseni; z=ileri, x=yukarı, y=-(yerel y)
    yz=c.oteki((0,0,0),(0,1,0),(1,0,0)); kyz=k.oteki((0,0,0),(0,1,0),(1,0,0)); hyz=k.oteki((0,0,HZ),(0,1,0),(1,0,0))   # y-z kesit çerçeveleri, +x yönünde uzar
    m.grup("IK")
    # ================================================================ sabit gövde
    m.uzuv("IK_sabit","IK",sabit=True); s="IK_sasi"
    m.profil(s,yz.oteki((0,0,-172)),[(-124,0),(124,0),(124,17),(105,17),(105,78),(116,86),(116,112),(104.05,112),(104.05,90),(-104.05,90),(-104.05,112),(-116,112),(-116,86),(-105,78),(-105,17),(-124,17)],314)
    m.sil(None,118,(0,0,-60),(0,0,1),62,c,"join",s)
    m.kutu(None,(-160,130),(-93,93),(17,78),c,"cut",s); m.kutu(None,(-160,130),(-80,80),(77,91),c,"cut",s)      # Ö: iç genişlik 186
    m.kutu(None,(-118,98),(-118,118),(27,68),c,"cut",s)                                                          # yan bakım pencereleri
    m.delik(s,80,(0,0,-61),(0,0,1),80,c); m.delik(s,100,(0,0,-8),(0,0,1),27,c); m.delik(s,90,(0,0,-61),(0,0,1),27,c)
    m.boru("IK_rulman_ust",99.96,60.2,(0,0,-7.8),(0,0,1),21.8,c); m.boru("IK_rulman_alt",89.96,50.2,(0,0,-56),(0,0,1),22,c)
    for i,(x,y) in enumerate([(-150,114.5),(118,114.5),(118,-114.5),(-150,-114.5)]): m.sil(f"IK_kaide_civata{i+1}",18,(x,y,17),(0,0,1),11,c)
    ray=[(104,90),(84.5,90),(84.5,91.57),(74.07,102),(84.5,112.43),(84.5,113.5),(104,113.5)]                      # Ö: V ray ekseni Z=102, aralık ≈155
    for ad,q in (("IK_ray_sol",1),("IK_ray_sag",-1)):
        m.profil(ad,yz.oteki((0,0,-168)),[(q*a,b) for a,b in ray],306)
        for x in (-140,-15,110): m.sil(None,11,(x,q*96,113.5),(0,0,1),5,c,"join",ad); m.sil(f"{ad}_ayar{x}",12,(x,q*116,102),(0,q,0),7,c)
    for ad,q in (("IK_pencere_sol",1),("IK_pencere_sag",-1)): m.kutu(ad,(-124,104),(q*105,q*108),(21,74),c)
    m.renk("mavi",s); m.renk("celik","IK_rulman_ust","IK_rulman_alt"); m.renk("takim","IK_ray_sol","IK_ray_sag"); m.renk("cam","IK_pencere_sol","IK_pencere_sag",opak=.3)
    m.renk("siyah",*[f"IK_kaide_civata{i}" for i in range(1,5)],*[f"IK_ray_{q}_ayar{x}" for q in ("sol","sag") for x in (-140,-15,110)])
    # ================================================================ istasyon mili ve eşlenik kam çifti
    n=ist_mil(m,"IK",c,-255,88.3,40,"IK"); g=n+"_govde"
    for d,z0,z1 in ((58,-61.5,-56.5),(50,-56.5,-20),(60,-20,14.5),(78,14.5,24.7),(66,24.7,88.3)): m.sil(None,d,(0,0,z0),(0,0,1),z1-z0,c,"join",g)   # Ö: kam yerinde Ø66
    e_alt,_=plaka_kam(m,"IK_kam_alt",c.oteki((0,0,Z_ALT-H_ALT/2)),rho_arka,180,R_MAK,H_ALT,66.0)
    e_ust,_=plaka_kam(m,"IK_kam_ust",c.oteki((0,0,Z_UST-H_UST/2)),rho_on,0,R_MAK,H_UST,66.0)
    m.boru("IK_kam_ara",76,66,(0,0,Z_ALT+H_ALT/2),(0,0,1),Z_UST-H_UST/2-Z_ALT-H_ALT/2,c)
    m.sil("IK_mil_kapak",72,(0,0,88.3),(0,0,1),5.5,c); m.sil(None,9,(22,0,93),(0,0,1),5.5,c,"join","IK_mil_kapak"); ozdes(m,c,3)
    m.renk("celik",g,"IK_kam_ara","IK_mil_kapak"); m.renk("kam","IK_kam_alt","IK_kam_ust")
    # ================================================================ taşıyıcı (kam ile ileri geri)
    m.uzuv("IK_araba","IK"); a="IK_araba_govde"
    m.kutu(a,(-165,94),(-57.5,57.5),(92,143.2),k); m.kutu(None,(-70,40),(-38,38),(91,105),k,"cut",a); m.delik(a,44,(X_ON,0,122),(0,0,1),22,k)
    m.delik(a,22.3,(X_ON,0,91),(0,0,1),32,k); m.delik(a,22.3,(X_ARKA,0,91),(0,0,1),30,k)
    kz=[(57.5,91),(81.5,91),(81.5,94.5),(74,102),(81.5,109.5),(81.5,113),(57.5,113)]
    for ad,q in (("IK_vkizak_sol",1),("IK_vkizak_sag",-1)): m.profil(ad,kyz.oteki((0,0,-165)),[(q*u,v) for u,v in kz],259)
    for ad,x,z in (("on",X_ON,Z_UST),("arka",X_ARKA,Z_ALT)):
        m.boru(f"IK_makara_{ad}",2*R_MAK,22.3,(x,0,z-B_MAK/2),(0,0,1),B_MAK,k)
        ust=122 if ad=="on" else 119; m.sil(f"IK_saplama_{ad}",22.22,(x,0,z-B_MAK/2-1.5),(0,0,1),ust+(14 if ad=="on" else 0)-(z-B_MAK/2-1.5),k); m.sil(None,32,(x,0,z-B_MAK/2-3.5),(0,0,1),3,k,"join",f"IK_saplama_{ad}")
    m.boru("IK_makara_ara",38,22.3,(X_ARKA,0,Z_ALT+B_MAK/2+.6),(0,0,1),92-Z_ALT-B_MAK/2-.6,k)                      # Ö: arka takipçi ara parçayla alt kam düzlemine iner
    m.profil("IK_makara_somun",k.oteki((X_ON,0,122)),altigen(32),12)
    # ayak + yatak gövdesi (SB 182.2 505-953; kesit US5556364A Şekil 10)
    b="IK_ayak"; m.profil(b,hyz.oteki((0,0,-176)),[(-60,-110.7),(-34,-95),(-34,-62),(-84,-44),(-84,44),(84,44),(84,-44),(34,-62),(34,-95),(60,-110.7)],138)
    m.kutu(None,(-165,40),(-56,56),(143.2,157),k,"join",b); m.delik(b,66,(-177,0,HZ),(1,0,0),140,k)
    m.kutu(None,(-140,-64),(-85,85),(HZ-31,HZ+31),k,"cut",b); m.kutu(None,(-136,-68),(-26,26),(HZ+29,HZ+45),k,"cut",b)
    for q in (1,-1): m.delik(b,12.4,(-177,q*73,HZ),(1,0,0),140,k)
    for i,(x,y) in enumerate([(-20,40),(25,40),(25,-40),(-20,-40)]): m.sil(f"IK_ayak_civata{i+1}",16,(x,y,157),(0,0,1),9,k)
    m.boru("IK_burc_on",66,57.25,(-64,0,HZ),(1,0,0),26,k); m.boru("IK_burc_arka",66,57.25,(-176,0,HZ),(1,0,0),36,k)
    # yaylı kovan Ø57,15 (Ö SB 182.2) + yay kolu; normal çalışmada ön duvara dayalı durur
    m.donel("IK_kovan",h,[(17,-171),(21,-171),(21,-196),(28.575,-196),(28.575,-34),(42,-34),(42,-4),(31,-4),(31,-29.5),(17,-29.5)])
    m.kutu("IK_yay_kolu",(-82,-64),(-83,83),(HZ-16,HZ+16),k); m.sil(None,61.5,(-82,0,HZ),(1,0,0),18,k,"join","IK_yay_kolu"); m.delik("IK_yay_kolu",57.15,(-83,0,HZ),(1,0,0),20,k)
    for q in (1,-1): m.delik("IK_yay_kolu",12.4,(-83,q*73,HZ),(1,0,0),20,k)
    m.sil("IK_yay_civata",12,(-172,-73,HZ),(1,0,0),144,k); m.sil(None,19,(-38,-73,HZ),(1,0,0),9,k,"join","IK_yay_civata"); m.sil(None,19,(-138,-73,HZ),(1,0,0),8,k,"join","IK_yay_civata")
    m.komut("solid.coil",base=fl(k.p((-128.1,-73,HZ))),axis=fl(k.v((1,0,0))),diameter=19.3,section_size=3.6,pitch=8.48,revolutions=5,name="IK_yay_sarim",body_name="IK_yay",operation="new"); m.govdeler["IK_yay"]="IK_araba"   # Ö: yay dış çapı 23, ±73
    yy=[]
    for q in ("IK_yay_civata","IK_yay"): yy+=govde_desen(m,q,h,2)
    m.boru("IK_rulman_on",61.95,30.2,(-29.4,0,HZ),(1,0,0),23.8,k); m.boru("IK_rulman_arka",41.95,30.2,(-193.5,0,HZ),(1,0,0),22,k)      # 5206 (62x30x23,8) ve iğneli rulman, eksenleri arası ≈165 Ö
    m.boru("IK_rulman_kapak",84,48,(-4,0,HZ),(1,0,0),4,k); m.sil(None,6,(36.5,0,-1),(0,0,1),4,h,"join","IK_rulman_kapak"); ozdes(m,h,6)
    m.kutu("IK_kilavuz_blok",(-116,-90),(-8,8),(HZ+28.2,HZ+43),k); m.delik("IK_kilavuz_blok",57.15,(-117,0,HZ),(1,0,0),30,k)
    m.kutu("IK_kilavuz_kapak",(-142,-66),(-34,34),(HZ+44,HZ+51),k)
    for q in (1,-1): m.sil("IK_kilavuz_makara"+("1" if q>0 else "2"),16,(-103,q*16.05,HZ+31.5),(0,0,1),12.4,k); m.sil(None,13,(-103,q*16.05,HZ+51),(0,0,1),6,k,"join","IK_kilavuz_kapak")
    for ad,q in (("IK_yan_kapak_sol",1),("IK_yan_kapak_sag",-1)): m.kutu(ad,(-148,-56),(q*84.6,q*87.6),(HZ-38,HZ+38),k)
    # dönmeyen merkez tapa, tapa mili ve arka destek (SB 182.2: 224-426, 317-904)
    m.donel("IK_tapa_mili",h,[(0,-300),(4.75,-300),(4.75,-262),(7,-262),(7,45),(0,45)])
    m.donel("IK_tapa",h,[(0,45),(12,45),(12,50),(23,57),(R_TAPA,61),(R_TAPA-.4,X_TAPA),(10,X_TAPA),(10,X_TAPA-7),(0,X_TAPA-7)]); m.sil("IK_tapa_civata",16,(X_TAPA-7,0,HZ),(1,0,0),6,k)
    m.profil("IK_arka_destek",k.oteki((0,20,HZ),(1,0,0),(0,-1,0)),[(x,v) for x,v in [(-142,44),(-142,58),(-171,58),(-187,86),(-284,86),(-284,-16),(-270,-16),(-270,72),(-198,72),(-182,44)]],40); m.delik("IK_arka_destek",10,(-285,0,HZ),(1,0,0),16,k)
    for x in (-164,-150): m.sil(None,12,(x,0,HZ+58),(0,0,1),7,k,"join","IK_arka_destek")
    for i,(d,x,b_) in enumerate(((26,-270,4),(16,-266,4),(26,-288,4),(16,-294,6))): m.boru(f"IK_destek_somun{i+1}",d,9.5,(x,0,HZ),(1,0,0),b_,k)
    # motor (taşıyıcıyla birlikte gider: V), braketi ve kayış
    m.kutu("IK_motor_plaka",(-188,-176),(-46,46),(HZ-40,HZ+ZM+40),k); m.delik("IK_motor_plaka",60,(-189,0,HZ),(1,0,0),14,k); m.kutu(None,(-189,-175),(-22,22),(HZ+42,HZ+90),k,"cut","IK_motor_plaka"); m.delik("IK_motor_plaka",22,(-189,0,HZ+ZM),(1,0,0),14,k)
    m.sil("IK_motor",80,(-176,0,HZ+ZM),(1,0,0),118,k); m.sil(None,76,(-58,0,HZ+ZM),(1,0,0),20,k,"join","IK_motor"); m.delik("IK_motor",16,(-177,0,HZ+ZM),(1,0,0),6,k); m.kutu("IK_motor_kutu",(-140,-90),(36,62),(HZ+ZM-22,HZ+ZM+22),k)
    w=kayis_yolu(R_KAYIS+3,R_KAYIS_M+3,ZM); w2=kayis_yolu(R_KAYIS-2.8,R_KAYIS_M-2.8,ZM)
    kc=Cerceve(k.p((-222-4.6,0,HZ)),k.v((0,1,0)),k.v((1,0,0))); m.profil("IK_kayis",kc,w,9.2); m.profil(None,kc.oteki((0,0,-1)),w2,11.2,op="cut",h="IK_kayis")
    m.donel("IK_siper",h,[(44,4),(94,4),(94,60),(92,60),(92,6),(44,6)]); m.kutu(None,(5,24),(-34,34),(143.2,174.5),k,"join","IK_siper")
    m.renk("turuncu",a); m.renk("takim","IK_vkizak_sol","IK_vkizak_sag","IK_makara_on","IK_makara_arka","IK_tapa","IK_kilavuz_makara1","IK_kilavuz_makara2"); m.renk("dokum",b,"IK_arka_destek","IK_motor_plaka")
    m.renk("celik","IK_saplama_on","IK_saplama_arka","IK_makara_ara","IK_kovan","IK_yay_kolu","IK_rulman_on","IK_rulman_arka","IK_rulman_kapak","IK_kilavuz_blok","IK_tapa_mili","IK_yay_civata","IK_yay_civata_1","IK_kilavuz_kapak")
    m.renk("bronz","IK_burc_on","IK_burc_arka"); m.renk("sari","IK_yay","IK_yay_1"); m.renk("cam","IK_yan_kapak_sol","IK_yan_kapak_sag","IK_siper",opak=.28); m.renk("yesil","IK_motor"); m.renk("siyah","IK_makara_somun","IK_motor_kutu","IK_kayis","IK_tapa_civata",*[f"IK_ayak_civata{i}" for i in range(1,5)],*[f"IK_destek_somun{i}" for i in range(1,5)])
    m.kayma("J_ik","IK_sabit","IK_araba",(IK_X0,0,102),(1,0,0),c); m.kam_bag("J_mil_IK","J_ik",e_ust,(X_ON+IK_X0,0,Z_UST),R_MAK,"IK_araba",(1,0,0),c,flip=True)   # flip: SolidCraft bu doğrultuda varsayılan olarak kamın karşı yanını okuyor (lift.min ile doğrulandı)
    # ================================================================ dönen kafa: içi boş iğ + makara plakası + beş braket + kasnak
    m.uzuv("IK_kafa","IK")
    m.donel("IK_ig",h,[(9.5,-258),(13,-258),(13,-246),(15,-246),(15,-5),(20,-5),(20,3),(31.8,3),(31.8,13),(9.5,13)]); m.profil("IK_ig_somun",h.oteki((0,0,-257)),altigen(38),11,delikler=[(0,0,26)])
    p="IK_makara_plaka"; m.donel(p,h,[(15,13),(79.4,13),(79.4,40),(74,40),(74,25),(15,25)]); m.boru("IK_rulman_tapa",30,14.2,(13.5,0,HZ),(1,0,0),9,k)      # Ö: plaka Ø158,8
    m.sil(None,7,(25.5,0,24),(0,0,1),4,h,"join",p); ozdes(m,h,5)                                                 # flanş cıvataları, delik çemberi Ø51 Ö
    r=h.oteki((0,0,X_MER),(0,0,1),(1,0,0)); q="IK_braket"                                                        # makara ekseni radyal: r.z dışa, r.x ileri
    m.kutu(q,(38,62),(-11,11),(25,X_MER),h); m.sil(None,22,(0,0,38),(0,0,1),24,r,"join",q); m.delik(q,19.05,(0,0,37),(0,0,1),26,r)
    m.sil("IK_ayar_eksenel",11,(52,0,7.5),(0,0,1),5.5,h); m.sil("IK_ayar_radyal",10,(79.4,0,32.5),(1,0,0),5,h); m.sil(None,6,(62,0,32.5),(1,0,0),18,h,"join","IK_ayar_radyal")
    m.boru("IK_rulman_s1",19.0,9.72,(0,0,40),(0,0,1),20,r)                                                       # iki S1KDD tek boru olarak
    D=[]
    for x in (q,"IK_ayar_eksenel","IK_ayar_radyal","IK_rulman_s1"): D.append(govde_desen(m,x,h,5))
    m.donel("IK_kasnak",h,[(15,-246),(27,-246),(27,-234),(68,-234),(68,-229.6),(56,-225.5),(56,-218.5),(68,-214.4),(68,-210),(27,-210),(27,-200),(15,-200)]); m.delik("IK_kasnak",16,(41,0,-235),(0,0,1),26,h); ozdes(m,h,5)
    m.renk("celik","IK_ig",*D[3],"IK_rulman_tapa"); m.renk("alu",p,"IK_kasnak"); m.renk("turuncu",*D[0]); m.renk("siyah","IK_ig_somun",*D[1],*D[2])
    m.donme("J_ik_kafa","IK_araba","IK_kafa",(0,0,0),(0,0,-1),h); m.bagla("J_ana","J_ik_kafa",T.IK_DEVIR)            # Şekil 9: mandrenden bakınca saat yönünde
    # beş makara: her biri kendi mafsalında, kağıt kenarında yuvarlanma oranıyla
    m.uzuv("IK_merdane","IK"); yay=[(R_BEL+2.3-math.sqrt(2.3**2-u*u),MER_IC+1.55+u) for u in np.linspace(-1.55,1.9,8)]  # Ö: bel Ø28,1, iç kenar Ø29,3, yay ≈2,3
    m.donel("IK_merdane_govde",r,[(0,26.4),(6,26.4),(6,MER_IC)]+yay+[(17.9,MER_IC+6),(17.9,MER_IC+6.5),(7,MER_IC+6.5),(7,37.5),(4.76,37.5),(4.76,71),(0,71)]); m.profil("IK_merdane_somun",r.oteki((0,0,63)),altigen(14),6.5,delikler=[(0,0,9.52)])
    m.renk("takim","IK_merdane_govde"); m.renk("siyah","IK_merdane_somun"); m.kopya("IK_merdane",5,h.o,h.z,72)
    for i in range(5):
        w=h.don(72*i); o="IK_merdane" if i==0 else f"IK_merdane:{i+1}"; m.donme(f"J_ik_merdane{i+1}","IK_kafa",o,(0,0,X_MER),(-1,0,0),w); m.bagla("J_ana",f"J_ik_merdane{i+1}",ORAN_MER)
    m.uzuv("IK_motor_kasnak","IK"); hm=h.oteki((ZM,0,0)); m.donel("IK_motor_kasnak_govde",hm,[(0,-236),(24,-236),(24,-229.6),(12,-225.5),(12,-218.5),(24,-214.4),(24,-208),(7,-208),(7,-172),(0,-172)])
    m.sil(None,5,(17,0,-237),(0,0,1),30,hm,"cut","IK_motor_kasnak_govde"); ozdes(m,hm,3); m.renk("alu","IK_motor_kasnak_govde"); m.donme("J_ik_motor","IK_araba","IK_motor_kasnak",(0,0,0),(0,0,-1),hm); m.bagla("J_ana","J_ik_motor",ORAN_MOTOR)
IZIN=[("IK_merdane","MandrenTareti","REF_bardak4 kıvrılmamış düz kovandır. İleri konumda makaralar gerçek makinede içe kıvırdıkları son 6,8 mm'lik kağıt payının (yerel x 87,6..94,4) yerini alır. Mandren, kıskaç ve disk düzlemiyle temas yoktur.")]
def _d(id,ne,nominal,tol,birim,sinif,kaynak,olcum): return dict(id=id,ne=ne,nominal=nominal,tol=tol,birim=birim,sinif=sinif,kaynak=kaynak,olcum=olcum)
_P,_S="US5556364A ","SB 182.2 kesiti (rulman ölçüleriyle ölçekli) "
DV=[_d("IK-1","taşıyıcı stroku",STROK,.01,"mm","Ö",_P+"Şekil 5, 32±1 mm","J_ik θ=115 ile θ=300 farkı"),
    _d("IK-2","üst kam temas yarıçapı, geri / ileri",(R_UST,R_UST+STROK),.01,"mm","Ö",_P+"Şekil 5: 40 / ≈72","IK_kam_ust: mil ekseninden mandren yönünde kam yüzü, θ=300 / 115"),
    _d("IK-3","alt kam temas yarıçapı, geri / ileri",(TOPLAM-R_UST,TOPLAM-R_UST-STROK),.01,"mm","Ö",_P+"Şekil 5: 82,5 / 50,5","IK_kam_alt: mil ekseninden arkaya kam yüzü, θ=300 / 115"),
    _d("IK-4","iki takipçi eksen aralığı",TOPLAM+2*R_MAK,.01,"mm","Ö",_P+"Şekil 5, temas yarıçapları toplamı 122,6","IK_makara_on ve IK_makara_arka eksenleri"),
    _d("IK-5","takipçi çapı x genişliği",(50.8,31.75),.01,"mm","Ö",_P+"Şekil 5 ≈Ø49x32; 2 x 1,25 in seçildi","IK_makara_on"),
    _d("IK-6","en büyük basınç açısı, üst / alt kam",(21.99,19.58),.05,"°","H","sınır 30°","T.Y['ik'] ve temas yarıçaplarıyla hesap"),
    _d("IK-7","merkez eğrisinin en küçük dışbükey eğrilik yarıçapı, üst / alt",(60.4,69.6),.2,"mm","H","takipçi yarıçapı 25,4'ten büyük olmalı","egrilik(M)"),
    _d("IK-8","kafa ekseninin kaide üstünden yüksekliği",HZ,.01,"mm","H","mandren merkezi (INST 106.1, B) ile eş eksenli","IK_ig ekseni Z"),
    _d("IK-9","kafa ekseninden taşıyıcı üst yüzüne",123.5,.01,"mm","Ö",_S+"","IK_araba_govde üst yüzü Z=143,2"),
    _d("IK-10","kam orta düzlemleri Z, üst / alt",(Z_UST,Z_ALT),.01,"mm","Ö",_P+"Şekil 10","IK_kam_ust, IK_kam_alt"),
    _d("IK-11","V ray ekseni Z / iki ray aralığı",(102.0,155.5),.1,"mm","Ö",_P+"Şekil 10: yükseklik 102; aralık ≈166 okunur, yer darlığından 155,5 seçildi (V)","IK_ray_sol, IK_ray_sag"),
    _d("IK-12","makara plakası çapı",158.8,.05,"mm","Ö",_S,"IK_makara_plaka"),
    _d("IK-13","kayar kovan çapı",57.15,.01,"mm","Ö",_S,"IK_kovan"),
    _d("IK-14","ön bilyalı rulman ile arka iğneli rulman aralığı",165.0,.1,"mm","Ö",_S,"IK_rulman_on ve IK_rulman_arka orta düzlemleri"),
    _d("IK-15","kasnak dış çapı",D_KASNAK,.05,"mm","Ö",_S,"IK_kasnak"),
    _d("IK-16","aşırı yük yayı dış çapı / eksenden uzaklığı",(22.9,73.0),.1,"mm","Ö",_P+"Şekil 10: ≈23 / 73","IK_yay"),
    _d("IK-17","kıvırma makarası: dış / bel / iç kenar çapı, kalınlık",(35.8,28.1,29.3,6.5),.05,"mm","Ö",_S,"IK_merdane_govde"),
    _d("IK-18","makara adedi",5,0,"adet","V",_P+"s.11 (tercih edilen beş, en az dört); PMC-1002 adedi yayımlanmamış","IK_merdane yerleşimleri"),
    _d("IK-19","kafa devri",T.IK_DEVIR,.001,"dev/çevrim","V",_P+"300-600 dev/dk; 300 bardak/dk'da 600 dev/dk","J_ik_kafa / J_ana"),
    _d("IK-20","makara ekseni ile tapa yüzü arası",X_TAPA-X_MER,.02,"mm","H",_S+"19,2 mm; 7,62 mm dip girintisine göre braketten 1,7 mm geri ayarlandı","IK_merdane ekseni, IK_tapa ön yüzü"),
    _d("IK-21","tapa ile disk düzlemi arası, ileri konum",.8,.02,"mm","H","iki karton kalınlığı (0,42+0,30) ve pay","IK_tapa - REF_mandren4 uzaklığı, θ=115"),
    _d("IK-22","tapa yarıçapı",R_TAPA,.01,"mm","H","gövde kenarı iç yarıçapı 28,83 mm; daha büyük tapa kenara çarpar","IK_tapa; IK_tapa - REF_bardak4 uzaklığı ≥0,3, θ=0..360"),
    _d("IK-23","kasnak-motor oranı",round(R_KAYIS/R_KAYIS_M,3),.001,"-","V","motor ve kayış yayımlanmamış","J_ik_motor / J_ik_kafa"),
    _d("IK-24","makara dönüşü / kafa dönüşü",round(29.7/R_BEL,3),.001,"-","H","kağıt kenarı yarıçapı 29,7, bel yarıçapı 14,05","J_ik_merdane1 / J_ik_kafa")]
BILGI=("İçe kıvırma istasyonu, bardak gövdesinin dip diskinden taşan 6,8 mm'lik kenarını içeri çevirip disk eteğinin üstüne katlar. "
 "Ana mille 1:1 dönen dikey mildeki eşlenik kam çifti taşıyıcıyı V raylarda sürer: üst kam ön takipçiyi mandrene iter, alt kam arka takipçiyi geri çeker. "
 "Taşıyıcının üstünde ayrı motorla dönen kafa beş yarım makara taşır; içi boş iğin içinden geçen dönmeyen mildeki tapa kağıdı içeriden karşılar. "
 "Kafanın kovanı iki yayla öne bastırılır, sert bir cisme çarparsa geri kaçar. "
 "Mekanizma US5556364A Şekil 5-10'dan, kafa ölçüleri PMC-1002 bülteni SB 182.2'nin kesitinden ölçeklendi. Motorun yeri ve kayış oranı varsayımdır.")
