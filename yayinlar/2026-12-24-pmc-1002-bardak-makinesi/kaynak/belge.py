"""Ölçü tabloları: tasarim.PAR + modüllerin DV listeleri → OLCULER.md ve olculer.csv. python belge.py cikti_klasoru"""
import sys,os,csv,importlib,collections; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import tasarim as T; from kur import MOD
SINIF=[("B","Belgede yazan ölçüler"),("Ö","Kaynak çizim veya fotoğraftan ölçeklenen ölçüler"),("H","Hesaplanan ölçüler"),("V","Tasarım varsayımları")]
ADI=dict(endeks="Ana mil ve endeks",mandren_taret="Mandren tareti",transfer_taret="Transfer tareti",agiz_taret="Ağız tareti",sarma="Sarma istasyonu",dip_hazirlama="Dip hazırlama",isitma="Dip ısıtma",ice_kivirma="İçe kıvırma",dip_son="Dip son işlem",agiz_istasyon="Ağız istasyonları",besleme="Besleme ve ısıtıcılar",tahrik="Tahrik",sase="Şase",is_parcasi="Karton",genel="Genel yerleşim ve yasalar")
def deg(v):
    if isinstance(v,dict): return ", ".join(f"{k} {deg(x)}" for k,x in v.items())
    if isinstance(v,(tuple,list)): return " / ".join(deg(x) for x in v)
    return (f"{v:.4f}".rstrip("0").rstrip(".") if isinstance(v,float) else str(v)).replace(".",",")
AD_=dict(KAIDE_X="kaide plakasının X sınırları",KAIDE_Y="kaide plakasının Y sınırları",BARDAK_BOY="bitmiş bardak boyu",KONI="bardak yarı konikliği")
_YH="tel ve sarım gerekli kuvvetten seçildi"
YAY=dict(DI=("isitma","dip ısıtma kızakları","adet belgeli (SB 183.1, SP-12136), ölçü varsayım, hesapla denetlendi"),DS=("dip_son","iki kızak arası","dış çap ve boy SB 235.1 kesitinden (SP-12962); "+_YH),KA=("sarma","A kanadı","yay çubuğu düzeni INST 98.1 çizim 503-716; "+_YH),KB=("sarma","B kanadı","yay çubuğu düzeni INST 98.1 çizim 503-716; "+_YH),
 KI=("sarma","kağıt pabucu kızağı","INST 98.1 çizim 503-716 kızakta uzun yay gösterir (parça 31); adet ve ölçü boşluğa göre, "+_YH),SP=("sarma","tutucu açma pimi","belgede yay görünmüyor; "+_YH),BP=("besleme","tutucu açma pimi","belgede yay görünmüyor; "+_YH),IS=("besleme","taslak ısıtıcısı","ölçü varsayım, hesapla denetlendi"),
 SE=("mandren_taret","kıskaç segmanı","belgede yok; "+_YH),KS=("mandren_taret","dikiş kıskacı","kapatma yayı US5752907; "+_YH),MM=("mandren_taret","mandren mili geri","ölçü varsayım, hesapla denetlendi"),IT=("agiz_taret","ağız kalıbı iticisi","ölçü varsayım, hesapla denetlendi"),YG=("agiz_istasyon","tampon-yağlama kolu","belgede yok; "+_YH),TU=("transfer_taret","tutucu","SB 217.2 / 227.1: SP-10018, tel 0,090 in, dış çap 5/8 in (B); etkin sarım çizimden sayıldı (Ö)"))
EKN=dict(PIM_ARALIK="belge makine modeli yazmıyor")
def satirlar():
    R=[dict(modul="genel",id=k,ne=(a or AD_[k]),nominal=deg(d),birim=b,sinif=s,kaynak=q+("; "+EKN[k] if k in EKN else "")) for k,(d,b,s,q,a) in T.PAR.items()]
    for k,y in T.Y.items(): R.append(dict(modul="genel",id="yasa_"+k,ne=f"hareket yasası {k}: düğümler (θ°, değer)",nominal="; ".join(f"{deg(round(a,1))}→{deg(b)}" for a,b in y.d),birim="",sinif="V",kaynak=y.kaynak))
    for m in ["endeks",*MOD]:
        for d in getattr(importlib.import_module(m),"DV",[]): R.append(dict(modul=m,id=d["id"],ne=d["ne"],nominal=deg(d["nominal"]),birim=d["birim"],sinif=d["sinif"],kaynak=d["kaynak"],tol=deg(d["tol"]) if d.get("tol") is not None else "",olcum=d.get("olcum","")))
    import kuvvet
    for k,y in kuvvet.yaylar().items():
        m,ne,q=YAY[k]; R.append(dict(modul=m,id="yay_"+k,ne=f"{ne} yayı: tel çapı / dış çap / etkin sarım",nominal=deg((y["d"],y["D"],y["na"])),birim="mm / mm / -",sinif="B" if k=="TU" else "H",kaynak=q+f"; {y['adet']} adet. Kuvvet ve gerilme HESAPLAR.md'de",olcum="yay gövdesinin tel ve dış çapı"))
    return R
def yaz(d):
    R=satirlar(); say=collections.Counter(r["sinif"] for r in R); t=lambda s:str(s).replace("|","/").replace("\n"," ")
    L=["# Ölçüler: belgelenen ve varsayılan","",f"Toplam {len(R)} kayıt: {say['B']} belgeli, {say['Ö']} ölçeklenmiş, {say['H']} hesaplanmış, {say['V']} varsayım.","",
       "- **B**: ölçü bir PMC belgesinde, bardak veri sayfasında ya da katalogda yazıyor.","- **Ö**: ölçü yazmıyor; kaynak çizim veya fotoğraf, belgelenmiş bir ölçüyle ölçeklenerek okundu. Tipik belirsizlik yüzde birkaç.","- **H**: B, Ö ve V değerlerinden hesapla çıktı.","- **V**: kaynak yok. Model çalışsın diye seçildi; makineden ölçülünce değiştirilmeli.",""]
    for s,b in SINIF:
        L+=[f"## {s} · {b}","","| bölüm | kimlik | özellik | değer | birim | kaynak ya da gerekçe |","|---|---|---|---|---|---|"]+[f"| {ADI.get(r['modul'],r['modul'])} | `{r['id']}` | {t(r['ne'])} | {t(r['nominal'])} | {r['birim']} | {t(r['kaynak'])} |" for r in R if r["sinif"]==s]+[""]
    open(os.path.join(d,"OLCULER.md"),"w",encoding="utf-8").write("\n".join(L)); w=csv.DictWriter(open(os.path.join(d,"olculer.csv"),"w",encoding="utf-8-sig",newline=""),["modul","id","ne","nominal","tol","birim","sinif","kaynak","olcum"],delimiter=";"); w.writeheader(); w.writerows(R); print(say,len(R)); return R
if __name__=="__main__": yaz(sys.argv[1])
