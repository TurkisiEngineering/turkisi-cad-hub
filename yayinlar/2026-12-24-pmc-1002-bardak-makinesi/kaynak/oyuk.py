"""Bağlantı elemanlarının (civata, pim, mil, saplama) ve iç içe duran parçaların yuvaları: hedef gövdeden araç gövdenin biçimi çıkarılır, araç durur.
Böylece montajda aynı yeri iki katı doldurmaz. Diş anma çapıyla çizilir.
Desenle çoğaltılan gövdede (AT_kalip) kullanılmaz: sonradan yapılan kesim yalnız ilk gövdeye işler; orada yuva desenden önce açılır.
Not: bileşen içinde solid.pattern ile çoğaltılan gövdeler bileşenin sonraki kopyalarına geçmiyor; kopyalanacak bileşende parçalar tek tek çizilir (BS_vak vantuzları)."""
AB=[f"SR_Cubuk{x}" for x in "AB"]
OYUK=dict(
 sarma=[(q+s,[q+"_civata1",q+"_civata2"]) for q in AB for s in ("_alt_goz","_yay_tablasi")]+[(h,[h+"_civata1",h+"_civata2"]) for h in ("SR_A_aski1","SR_A_aski2","SR_B_aski1","SR_B_aski2","SR_G_aski")],
 mandren_taret=[("MT_segman_konsolu",["MT_segman_parcasi"])],
 transfer_taret=[(f"TT_ray_ayagi{i}",[f"TT_ray_civata{i}a",f"TT_ray_civata{i}b"]) for i in (1,2,3)],
 dip_son=[("DS_k1_govde",["DS_gres1"]),("DS_k1_sogutma",["DS_su_rakoru0","DS_su_rakoru1"])],
 besleme=[(f"BS_{a}_aski_govde",[f"BS_{a}_aski_mil"]) for a in ("is1","is2","pim")]+[("BS_pim_kopru",["BS_pim_ust_pim"])]
  +[(f"BS_{a}_blok",[f"BS_{a}_pim",f"BS_{a}_kelepce"]) for a in ("is1","is2")]+[(f"BS_{a}_taban",[f"BS_{a}_direk1",f"BS_{a}_direk2"]) for a in ("is1","is2")]+[(f"BS_{a}_meme",[f"BS_{a}_boru"]) for a in ("is1","is2")]
  +[(f"BS_hazne_cerceve{i}",[f"BS_kilavuz{k}" for k in range(1,9)]) for i in (1,2)],
 ice_kivirma=[("IK_siper",["IK_ayak","IK_ayak_civata2","IK_ayak_civata3"]),("IK_motor_kutu",["IK_motor"]),("IK_makara_somun",["IK_saplama_on"]),("IK_makara_plaka",["IK_ayar_radyal"]+[f"IK_ayar_radyal_{i}" for i in (1,2,3,4)])],
)
def uygula(m,modul):
    for h,A in OYUK.get(modul,()):
        k=m.govdeler[h]; assert all(m.govdeler.get(a,k)==k for a in A),(h,A,k); m.ac(k)          # desenle çoğaltılan aracın adı kayıtlı değildir; yoksa SolidCraft hata verir
        m.birlestir(h,A,"cut",sakla=True)
