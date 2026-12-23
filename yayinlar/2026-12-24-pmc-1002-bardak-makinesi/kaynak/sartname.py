"""DESIGN_SPEC.md üretir. python sartname.py cikti.md on_yapi.json   on_yapi.json: {"govde":n,"hacim":mm3,"kutu":[[x0,y0,z0],[x1,y1,z1]]} (modelden önceki deneme yapısının ağ hacmi)
Beklenen değerler tasarim.py ve modül yasalarından gelir, teslim modelinden okunmaz."""
import sys,os,json,math,datetime; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import numpy as np, tasarim as T, kinematik as K, kur as KUR; from revizyon import GECMIS,REV
S0={"B":"belgeli","Ö":"ölçeklenen","H":"hesaplanan","V":"varsayım"}
def satirlar():
    import sase as SA, sarma as SR, dip_hazirlama as DH, dip_son as DS, besleme as BS, mandren_taret as MT
    D=[]; ek=lambda *a:D.append(a); f=lambda v,n=2:f"{v:.{n}f}"
    sil="silindir ekseni (model.faces)"
    ek("mandren ekseni yüksekliği Z",f(T.Z_MANDREN),"±0.05","mm",f"MT_burun_1 ya da MT_mandren_1 yüzey ekseni Z, {sil}","Z_MANDREN","INST 106.1 (B)")
    ek("dip hazırlama zımba ekseni yüksekliği Z",f(T.Z_DIP,3),"±0.02","mm",f"DH_zimba_gomlek gövdesi, R 44.45 yüzeyi, {sil}, Z","Z_DIP","INST 106.1 (B)")
    ek("transfer-mandren eksen uzaklığı",f(T.L_TM),"±0.05","mm","EN_T_mil ve EN_M_mil silindir eksenleri arası yatay uzaklık","L_TM","S1 plan (Ö)")
    ek("mandren-ağız eksen uzaklığı",f(T.L_MA),"±0.05","mm","EN_M_mil ve EN_A_mil silindir eksenleri arası yatay uzaklık","L_MA","S1 plan (Ö)")
    ek("ana mil çapı","65.00","±0.05","mm","AnaMil_govde, silindir yarıçapı × 2","D_ANA","V")
    ek("ana mil ekseni Z",f(T.Z_MIL),"±0.05","mm",f"aynı gövde, {sil} Z","Z_MIL","INST 226.1 + yerleşim (V)")
    ek("kaide plakası kalınlığı",f(T.KAIDE_KALINLIK),"±0.02","mm","SA_kaide sınır kutusu Z boyu","KAIDE_KALINLIK","INST 98.1 (Ö)")
    ek("kaide plakası boyu X",f(T.KAIDE_X[1]-T.KAIDE_X[0]),"±0.05","mm","SA_kaide sınır kutusu X boyu","KAIDE_X","S1 plan (Ö)")
    ek("ayar ayakları arası X",f(T.AYAK_X),"±0.05","mm","SA_taban_00 ve SA_taban_10 silindir eksenleri arası X","AYAK_X","S1 s.2, 98 in (B)")
    ek("mandren adedi","7","0","adet","MT_mandren_1..7 gövde sayısı","N_M","S1 (Ö)")
    ek("ağız kalıbı adedi","7","0","adet","AgizTareti oluşumundaki AT_kalip gövdeleri (AT_alt_kalip hariç)","N_A","S1 (Ö)")
    ek("transfer tutucusu adedi","5","0","adet","TT_cene bileşeninin yerleşim sayısı","N_T","S1, SB 229.1, SB 217.2 (H)")
    ek("transfer takipçisi sap çapı","22.225","±0.02","mm","EN_T_makara1 sap silindiri yarıçapı × 2","SAP(T)","SB 229.1, 7/8 in (B)")
    ek("bitmiş bardak boyu",f(T.BARDAK_BOY),"±0.05","mm","IS_A4_govde: köşelerin bardak ekseni üzerindeki izdüşümünün en büyüğü − en küçüğü (bardak ekseni, ağız taretinin merkezinden geçen yatay doğrultudur)","BARDAK_BOY","Huhtamaki 50001881 (B)")
    ek("bitmiş bardak ağız dış çapı",f(T.BARDAK_AGIZ),"±0.10","mm","IS_A4_govde sınır kutusu Z boyu","BARDAK_AGIZ","Huhtamaki 50001881 (B)")
    ek("itici segman kanalı-omuz uzaklığı","48.18","±0.03","mm","AT_itici_pimi: Ø44.5 başın ağız yönündeki omuz düzlemi (alan ≈1270 mm²) ile segman kanalının uçtaki, uzak kenar düzlemi (alan ≈33.9 mm²) arası, pim ekseni boyunca","-","SB 194.1 (B)")
    # senkron
    sur="joint.drive J_ana=360, joint.list"
    ek("mandren tareti endeks adımı",f(-T.adimM,4),"±0.01","°",f"{sur}: J_tas_M + J_M","adimM","360/7 (H)")
    ek("ağız tareti endeks adımı",f(T.adimA,4),"±0.01","°",f"{sur}: J_tas_A + J_A","adimA","360/7 (H)")
    ek("transfer tareti endeks adımı",f(T.adimT,4),"±0.01","°",f"{sur}: J_tas_T + J_T","adimT","360/5 (H)")
    for k,n in (("M","mandren"),("A","ağız"),("T","transfer")): ek(f"{n} tareti durakta dönme","0.00","±0.02","°",f"J_ana=0,40,80,120,160,200: J_tas_{k} + J_{k} en büyük mutlak değer","ENDEKS_ACI","tasarım koşulu (V)")
    ek("istasyon milleri / ana mil oranı","360.00","±0.01","°",f"{sur}: J_mil_DH (öteki yedi istasyon mili aynı olmalı)","-","1:1 zincir (V)")
    ek("içe kıvırma kafası dönüşü, çevrim başına",f(360*T.IK_DEVIR),"±0.05","°",f"{sur}: J_ik_kafa","IK_DEVIR","V")
    ek("dip son işlem iği dönüşü, çevrim başına",f(360*T.DS_DEVIR),"±0.05","°",f"{sur}: J_DS_ig","DS_DEVIR","V")
    ek("besleme kafası adımı","90.00","±0.01","°",f"{sur}: J_BS_kafa","-","INST 96.1 dört kol (H)")
    fk=lambda a,b,j:f"{j}: J_ana={a} ile J_ana={b} değerleri farkı, mutlak"
    ek("sarma pabucu stroku",f(SR.KURS),"±0.02","mm",fk(100,280,"J_SR_pabuc"),"KURS","V")
    ek("sarma açma pimi stroku",f(SR.PIM_K,3),"±0.02","mm",fk(150,0,"J_SR_pim"),"PIM_K","H")
    ek("dip çekme stroku",f(T.Y["dh_cekme"].strok),"±0.02","mm",fk(*_uc("dh_cekme"),"J_DH_cekme"),"dh_cekme","Ö/V")
    ek("dip kesme zımbası stroku",f(2*DH.E),"±0.02","mm","J_DH_zimba: bir çevrimde (12 eşit açı + uç konumlar θ=30 ve 210) en büyük − en küçük","E","US5624367A (Ö)")
    for j,y,n in (("J_di1","di1","1. dip ısıtıcı"),("J_di","di","2. dip ısıtıcı"),("J_ik","ik","içe kıvırma arabası"),("J_AI_OK","ok","ön kıvırma"),("J_AI_SK","sk","son kıvırma"),("J_AI_YG_kizak","yaglama","tampon-yağlama")): ek(f"{n} stroku",f(T.Y[y].strok),"±0.03","mm",fk(*_uc(y),j),y,"Ö/V")
    ek("dip son işlem 1. kızak stroku",f(T.Y["ds1"].strok),"±0.02","mm",fk(100,280,"J_DS_k1"),"ds1","SB 235.1 (Ö)")
    ek("dip son işlem 2. kızak göreli stroku",f(DS.S_EK),"±0.02","mm","(J_DS_k2 − J_DS_k1): J_ana=100 ile J_ana=280 farkı, mutlak","ds2_ek","SB 235.1 (Ö)")
    ek("itici stroku",f(T.ITICI_STROK),"±0.02","mm",fk(360,0,"J_AT_itici_4"),"ITICI_STROK","V")
    ek("mandren mili uzaması","7.90","±0.05","mm","J_MT_mil3: J_ana=0 ile J_ana=360 farkı, mutlak","mil_uzama","SB 177.1 (Ö)")
    ek("dikiş kıskacı kapanma stroku",f(T.KISKAC_KALKIS),"±0.05","mm",fk(0,180,"J_MT_kiskac2"),"KISKAC_KALKIS","US5752907 (Ö)")
    ek("tutucu makarası açma stroku",f(T.TUTUCU_KALKIS),"±0.05","mm",fk(0,60,f"J_TT_surgu_{_tut()}"),"TUTUCU_KALKIS","V")
    # yasa tablosu
    for j,n in YT: ek(f"yasa sapması: {n}","0.00","±0.05",K_E[j][1],f"{j}: Ek A'daki 13 açıda ölçülen − tablo değeri, en büyük mutlak fark","-","Ek A (H)")
    # yön ve temas
    ek("kıskaç çenesi ile mandreni arasındaki açı, en büyük","0.00","±0.10","°","J_ana=0: her MT_kiskac yerleşiminde MT_kiskac_cenesi ağırlık merkezinin taret ekseninden yönü ile en yakın MT_mandren ekseninin yönü farkı, 7 kopyanın en büyüğü","-","dikiş ekseni (H)")
    ek("eksantrik pim uzaklığı","12.00","±0.02","mm","MT_eks_pim ekseni ile MT_eks_plaka ekseni arası, 7 kopyada","EKS","V")
    ek("eksantrik itme makarasının mil piminden ayrılması, en büyük","0.00","±0.10","mm","J_ana=0,90,180,270: MT_itme_bilezik ekseninin, bastığı MT_mil_pim uç düzlemine uzaklığı eksi makara yarıçapı 14,00 mm; mutlak değerce en büyük, 7 kopya","-","H")
    for k,n in (("T","transfer"),("M","mandren"),("A","ağız")): ek(f"{n} globoid kamı en küçük kaburga-makara açıklığı","0.018","±0.017","mm",f"J_ana=0: EN_{k} kamı ile EN_{k}_makara gövdeleri arasında inspect.clearance en küçüğü, 0'dan büyük olmalı","KAM_BOSLUK","INST 90.3: 0,0025-0,033 (B)")
    ek("çevrim boyunca izin listesi dışında kalan girişim sayısı","0","0","adet","motion.export ile J_ana 0..360, en az 121 konum; ağda ortak hacminin ortalama derinliği (2V/A) 0,01 mm üstünde olan çiftler inspect.clearance ile ağa göre en derin açıda, hareketli çiftler birbirinden en az 5° uzak en çok 3 açıda yeniden ölçülür (çakışık yüzeyde sonuç alınamayan çift 0,001 mm kirişli ağla); kesin derinliği 0,002 mm üstünde olanlar sayılır (kaynak/cakisma.py ya da eşdeğeri); Ek B listesindekiler hariç","-","tam çevrim koşulu")
    ek("birbirine değmeyen parçalardan oluşan gövde sayısı","0","0","adet","motion.export GLB ağında, gövde başına bağlantısız üçgen parça sayısı (köşeler 1 µm'ye yuvarlanıp birleştirilir) 1'den büyük olan gövdeler","-","tek parça koşulu")
    ek("kanat yay çubuğunun stroku",f(float(np.ptp(SR.ZRC(SR.f_kanat(1,np.arange(0,360,.5)))))),"±0.05","mm","J_SR_cekmeB: J_ana 0..360, 5° adımla en büyük − en küçük","RC","H")
    ek("dip son işlem yayı dış çapı","38.10","±0.10","mm","DS_yay_arka_L sınır kutusu Z boyu","SP-12962","SB 235.1 (B/Ö)")
    ek("300 bardak/dk'da makarası kamdan ayrılan ya da yayı 870 MPa'yı aşan yaylı izleyici sayısı","0","0","adet","Ek C'deki her izleyici için: kütleler gövde hacmi × yoğunluktan (bölüm 6), ivmeler motion.export konumlarından; önyük, teması %10 payla koruyan en küçük değer (yay başına en az 50 N); Wahl gerilmesi (kaynak/kuvvet.py ya da eşdeğeri)","-","kuvvet koşulu (H)")
    return D
def _uc(y):
    q=T.Y[y]; t=np.linspace(0,360,361); v=np.asarray(q(t)); return int(t[v.argmax()]+5 if v.max()==v[int((t[v.argmax()]+5)%360)] else t[v.argmax()]),int(t[v.argmin()])
def _tut():
    import transfer_taret as TT; return [i for i in range(5) if TT.K_EV[i]==0][0]
K_E=K.beklenen(); YT=[("J_SR_kanatA","A sarma kanadı"),("J_SR_kanatB","B sarma kanadı"),("J_SR_pabuc","sarma pabucu"),("J_DH_cekme","dip çekme"),("J_di","2. dip ısıtıcı"),("J_ik","içe kıvırma arabası"),("J_DS_k2","dip son 2. kızak"),("J_AI_OK","ön kıvırma"),("J_AI_YG_kizak","tampon"),("J_BS_pim","besleme açma pimi"),("J_MT_mil3","mandren 4 mil uzaması"),("J_MT_kiskac2","mandren 3 kıskacı"),("J_AT_itici_4","ağız kalıbı 5 iticisi")]
R=[("Ana milden sürülen tek girdili, bütün mekanizmaları birlikte çalışan bir SolidCraft montajı olacak.","{senkron}, {parca}; V0..V5","istek: çalışan, senkronize montaj; solidcraft kullan"),
 ("PMC-1002'nin işlem sırası kurulacak: besleme, transfer, dip hazırlama, ön ısıtma, sarma, dip ısıtma, içe kıvırma, dip son işlem, devir, tampon-yağlama, ön ve son ağız kıvırma, tahliye.","{adet}; modeldeki bileşen grupları (BS, TT, DH, DI1, SR, DI, IK, DS, AT, AI) S1 planındaki istasyon sırasıyla karşılaştırılır","istek; PMC-1002/OKU.md, S1"),
 ("Belgelenen ölçüler modelde aynen yer alacak ve varsayımlardan ayrı listelenecek.","{belgeli}; OLCULER.md içinde her ölçü B/Ö/H/V sınıfı ve kaynağıyla","istek: belgelenen ölçülerle varsayımları ayır"),
 ("Eksik bilgiler araştırma ve mühendislik hesabıyla tamamlanacak.","HESAPLAR.md: hız, ivme, basınç açısı, tork, Hertz, yay ve bardak geometrisi; her sayı yöntem ve kaynakla","istek: eksikleri tamamla"),
 ("Bir tam çevrimde hareketler tasarım yasalarını izleyecek.","{yasa}, {strok}, {yon}","istek: tam çevrimi doğrula"),
 ("Bir tam çevrimde izin verilen şekillendirme temasları dışında parça çakışması olmayacak.","{girisim}, {kam}","istek: tam çevrimi doğrula"),
 ("Çalışma ayrı bir model klasöründe, yeniden üretilebilir kaynaklarıyla duracak; PMC-1002 kaynak klasörü değişmeyecek.","PMC-1002-Model klasörü; girdi/kaynak-dosyalar.csv ve kaynak/ek-kaynaklar.csv SHA-256 özetleri kaynak dosyalarla karşılaştırılır","istek: ayrı klasör")]
def yaz(cikti,on):
    D=satirlar(); id_=[f"D{i+1}" for i in range(len(D))]; ara=lambda *p:", ".join(i for i,d in zip(id_,D) if any(q in d[0] for q in p)); g=dict(senkron=ara("endeks adımı","durakta","oranı","dönüşü","kafası adımı"),adet=ara("adedi"),belgeli=", ".join(i for i,d in zip(id_,D) if "(B)" in d[6]),yasa=ara("yasa sapması"),strok=ara("stroku","uzaması"),yon=ara("arasındaki açı","eksantrik"),girisim=ara("girişim"),kam=ara("globoid"),parca=ara("değmeyen"))
    b=on["kutu"]; izin=KUR.izin(); ths=np.linspace(0,360,13); t=lambda s:s.replace("|","/")
    L=[f"# DESIGN_SPEC · pmc-1002 · r{REV}","",f"- Program: SolidCraft 0.59.0",f"- Tarih: {datetime.date.today()}","- Hazırlayan: spec-writer (ana oturum)","- İstek: REQUEST.md","","## 1 · Amaç ve bağlam","",
     "PMC-1002 karton bardak makinesinin mekanizma montajı. Üç taret (transfer, mandren, ağız) globoid kamlarla endekslenir; istasyonlar aynı ana milden 1:1 zincir ve kayışlarla sürülür. Montaj, makinenin nasıl çalıştığını gösteren mühendislik yorumudur. PMC'nin üretim çizimi değildir.","",
     "Ölçü sınıfları: B belgeli, Ö çizimden ölçeklenen, H hesaplanan, V varsayım. Bütün ölçüler OLCULER.md dosyasında.","","## 2 · Gereksinimler","","| id | gereksinim | nasıl kontrol edilir | kaynak |","|---|---|---|---|"]
    L+=[f"| R{i+1} | {a} | {q.format(**g)} | {c} |" for i,(a,q,c) in enumerate(R)]
    L+=["","## 3 · Orijin ve eksenler","","- Birim: mm, açı derece. Z yukarı, sağ el.","- Orijin: mandren tareti ekseni ile kaide plakası üst yüzünün kesişimi. Kaide üst yüzü Z=0, zemin Z=−840.","- θ: ana mil açısı (`J_ana`). θ=0 durağın başıdır; 0-200° durak, 200-360° endeks.","- Taretin toplam dönüşü iki mafsalın toplamıdır: `J_tas_k` + `J_k` (k = M, A, T).","","## 4 · Boyut tablosu","","| id | özellik | nominal | tolerans | birim | nasıl ölçülür | parametre | kaynak |","|---|---|---|---|---|---|---|---|"]
    L+=[f"| {i} | "+" | ".join(t(str(x)) for x in d)+" |" for i,d in zip(id_,D)]
    L+=["","## 5 · Beklenen değerler","","| id | büyüklük | beklenen | tolerans | birim | nasıl ölçülür |","|---|---|---|---|---|---|",f"| V0 | katı sayısı | {on['govde']} | 0 | adet | katı sorgusu (eval) |",f"| V1 | toplam hacim | {on['hacim']:.1f} | ±0.5% | mm³ | hacim aracı, bütün katıların toplamı |"]
    L+=[f"| V{2+i} | sınır kutusu {e} | {b[0][i]:.2f}..{b[1][i]:.2f} | ±0.50 | mm | sınır kutusu {e.lower()}min..{e.lower()}max, θ=0 |" for i,e in enumerate("XYZ")]
    L+=["| V5 | katı geçerliliği | 1 | 0 | adet | bütün katılar kapalı ve geçerliyse 1, değilse 0 |","",
     "Dayanak. Katı sayısı, üretim komutlarından sayıldı: yeni gövdeler, desen kopyaları, birleştirmede tüketilenler ve bileşen yerleşimleri (`kur.py`). "+str(on["govde"])+" katının hacmi elle toplanmadı: beklenen hacim, bu revizyonun üçgen ağından diverjans integraliyle hesaplandı. Bu yöntem B-rep hacim aracından ayrıdır, ama aynı geometriye dayanır; bu yüzden V1 bir aktarım ve bütünlük denetimidir, ölçülerin doğruluğunu D satırları gösterir."+on.get("ek","")+" Elle sağlanan büyük gövdeler:","",on.get("elle",""),"","### STEP aktarım ölçütleri","","STEP dosyası, onu yazan programdan ayrı bir CAD çekirdeğinde geri okunur ve kaynak modelle karşılaştırılır.","","- Katı sayısı aynı, bütün katılar geçerli.","- Toplam hacim farkı en çok %0,1. OCCT, çok düğümlü spline yüzlerde (kamlar) hacim integralini %4'e kadar sapmayla hesaplıyor; tek gövde karşılaştırması bu yüzden üçgen ağ hacmiyle yapılır, sınır %0,7 (yaylarda kiriş payı).","- Sınır kutusu uçları ve seçilen D ölçüleri en çok 0,01 mm oynar. Bu, D tablosundaki en dar uzunluk toleransının (±0,02) yarısıdır.","","## 6 · Malzeme ve üretim","","Malzemeler yayımlanmamıştır. Hesaplarda çelik 7,85, döküm 7,2, alüminyum 2,7, bronz 8,8, karton 0,8 g/cm³ varsayıldı. Üretim yöntemi ve toleranslar kapsam dışı.","","## 7 · İlgili bilgi kartları","","Kart kullanılmadı. Kaynaklar OLCULER.md ve HESAPLAR.md dosyalarında.","","| kart | durum | Sayılar satırı | değer ve birim | satırın kaynağı | bağlı R/D | CAD'de doğrula |","|---|---|---|---|---|---|---|","","## 8 · Açık sorular","","| id | soru | cevap gelmezse varsayım | kritik mi |","|---|---|---|---|",
     "| Q1 | Makinenin gerçek zamanlama kartı (kam açıları) bulunabilir mi? | durak 200°, endeks 160°; yasalar OLCULER.md içindeki varsayımlar | hayır |","| Q2 | Bardak ölçüsü 12 oz dışında olacak mı? | Huhtamaki 50001881, 12 oz | hayır |","| Q3 | Ana mil tahrik motorunun gücü ve redüktör oranı biliniyor mu? | S1 planındaki yerleşim, oran tahrik.py | hayır |","","## 9 · Değişiklik geçmişi","","| tarih | revizyon | değişiklik |","|---|---|---|",*[f"| {t_} | r{r} | "+{1:"İlk şartname",2:"Gövde ve kıskaç kamı düzeltmeleri (MODEL_LOG.md); D63 ve aktarım ölçütleri eklendi, D62 eşiği 0,03 mm'den 0,01 mm'ye indi, D14 ve D58'in ölçüm tarifi netleşti",3:"Eksik geri getirme yayları eklendi, zayıf olanlar büyütüldü (MODEL_LOG.md); D64-D66 ve Ek C eklendi, redüktörün çıkışı ana mile bağlandı"}[r]+" |" for r,t_,_,_ in GECMIS],"",
     "## Ek A · Yasa tablosu","","Mafsalların θ=0 değerine göre beklenen yer değiştirmesi (mm ya da °).","","| mafsal | "+" | ".join(f"{x:.0f}" for x in ths)+" |","|---|"+"---|"*13]
    L+=[f"| {j} | "+" | ".join(f"{K_E[j][0](float(x)):.3f}" for x in ths)+" |" for j,_ in YT]
    L+=["","## Ek B · İzin verilen girişimler","","İş parçaları istasyona geldikleri halleriyle rijit çizilir. Takım kağıdı şekillendirirken bu gövdelerle iç içe geçer. Ad, gövde ya da bileşen adının başıdır.","","| 1. ad | 2. ad | gerekçe | modül |","|---|---|---|---|"]
    L+=[f"| {a} | {b_} | {t(c)} | {m} |" for a,b_,c,m in izin]
    import kuvvet as KV; g=lambda q:f"{q:g}"; AD=dict(DI="dip ısıtma ve ön dip ısıtma kızakları (DI_kizak, DI1_kizak)",DS="dip son işlem, iki kızak arası",KA="A sarma kanadı kolu (SR_CekmeA üstünden)",KB="B sarma kanadı kolu (SR_CekmeB üstünden)",KI="kağıt pabucu kızağı (SR_KagitKizagi)",SP="sarma açma pimi (SR_AcmaPimi)",BP="besleme açma pimi (BS_pim_kizak)",IS="taslak ısıtıcıları (BS_is1, BS_is2; ayrı ayrı)",SE="kıskaç segmanı (MT_segman)",KS="dikiş kıskacı (MT_kiskac)",MM="mandren mili geri yayı (MT_mil)",IT="ağız kalıbı iticisi (AT_itici)",YG="tampon-yağlama kolu (AI_YG_kartus)",TU="transfer tutucusu sürgüsü (TT_surgu)")
    L+=["","## Ek C · Geri getirme yayları","","Etkin sarım sayısı hesaba girer; çizilen toplam sarım, iki uç sarımı da kapsar.","","| izleyici | adet | tel Ø mm | dış Ø mm | etkin sarım |","|---|---:|---:|---:|---:|"]+[f"| {AD[k]} | {y['adet']} | {g(y['d'])} | {g(y['D'])} | {g(y['na'])} |" for k,y in KV.yaylar().items()]
    open(cikti,"w",encoding="utf-8").write("\n".join(L)+"\n"); return D
if __name__=="__main__":
    D=yaz(sys.argv[1],json.load(open(sys.argv[2],encoding="utf-8"))); print("D satırı",len(D))
