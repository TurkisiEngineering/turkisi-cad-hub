"""Senkron doğrulaması: ana mil çevrim boyunca sürülür, parçaların dünya konumu SolidCraft'tan alınır (motion.export), her mafsalın değeri bu konumlardan hesaplanır.
python kinematik.py model.sc cikti.json [--tur 1] [--adim 361] [--sina 0,137,250]
1) Yasa: ölçülen mafsal değeri, tasarım yasasıyla karşılaştırılır (en büyük sapma, mm ya da °).
2) Bağ: bütün mafsallarda serbest olmayan yöndeki kayma ve dönme ölçülür; mekanizmanın kopmadığını gösterir.
3) --sina: verilen açılarda SolidCraft'ın kendi mafsal değerleri (joint.list) okunur ve konumdan hesaplananla karşılaştırılır."""
import sys,os,json,argparse; import numpy as np; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import math,tasarim as T; from sc import *
def beklenen():
    """mafsal adı -> (θ'ya bağlı beklenen değer, birim, tolerans, açıklama). Beklenen değerler yasalardan bağımsız hesaplanır, modelden okunmaz."""
    import sarma as SR,dip_hazirlama as DH,isitma as ISI,ice_kivirma as IK,dip_son as DS,besleme as BS,mandren_taret as MT,transfer_taret as TT,agiz_taret as AT,tahrik as TH
    Y=T.Y; Y.setdefault("MT_kiskac",MT._KiskacGercek()); E={}; fark=lambda f:(lambda t,f=f:float(f(t))-float(f(0.)))
    def ek(ad,f,b,tol,ac): E[ad]=(fark(f),b,tol,ac)
    for k,a,yon,n in (("M",T.adimM,-1,"mandren"),("A",T.adimA,1,"ağız"),("T",T.adimT,1,"transfer")): ek("*"+k,lambda t,a=a,y=yon:y*a*float(T.tau(t)),"°",.01,f"{n} tareti toplam dönüşü")
    for k in ("DH","DI1","DI","IK","DS","OK","SK","YG"): ek("J_mil_"+k,lambda t:t,"°",.001,"istasyon mili, ana mille 1:1")
    # mandren tareti
    for i in range(7):
        ek(f"J_MT_mil{i}",lambda t,k=(i-3)%7:MT.mil_u(k+float(T.tau(t))),"mm",.05,f"mandren {i+1} mil uzaması")
        ek(f"J_MT_kiskac{i}",lambda t,k=(i-2)%7:MT.H_K*Y["MT_kiskac"](t+360*k),"mm",.05,f"mandren {i+1} dikiş kıskacı kalkışı")
        ek(f"J_AT_itici_{i}",lambda t,k=i:T.ITICI_STROK*AT.YASA(t+360*k),"mm",.05,f"ağız kalıbı {i+1} iticisi")
    ek("J_MT_segman",MT.segman_h,"mm",.05,"sarma istasyonu halka kam parçası")
    for i in range(5): ek(f"J_TT_surgu_{i}",lambda t,k=TT.K_EV[i]:TT.HK*Y["tutucu"](t+360*k),"mm",.05,f"tutucu {i+1} açma sürgüsü")
    # sarma
    ek("J_SR_capraz",lambda t:-t,"°",.001,"çapraz mil 1:1 ters"); ek("J_SR_pabuc",lambda t:float(SR.h_pabuc(t)),"mm",.05,"kağıt pabucu"); ek("J_SR_pim",lambda t:float(SR.KPIM.z(t)),"mm",.05,"tutucu açma pimi (sarma)")
    for q,n in ((1,"B"),(-1,"A")): ek("J_SR_kanat"+n,lambda t,q=q:float(SR.b_kanat(q,t)),"°",.05,f"{n} sarma kanadı")
    for q,n in ((1,"B"),(-1,"A")): ek("J_SR_cekme"+n,lambda t,q=q:float(SR.ZRC(SR.f_kanat(q,t))[0]),"mm",.05,f"{n} kanadının yay çubuğu"); ek(f"J_SR_YayKanat{n}_5",lambda t,q=q:-4/7*float(SR.ZRC(SR.f_kanat(q,t))[0]),"mm",.05,f"{n} kanadı yayının orta sarımı")
    ek("J_SR_YayKizak_3",lambda t:-.5*float(SR.h_pabuc(t)),"mm",.05,"kağıt pabucu yaylarının orta sarımı")
    # dip istasyonları
    zmb=lambda t:DH.E*math.cos(math.radians(t-DH.FZ)) ; E["#zimba"]=None
    ek("J_DH_cekme",Y["dh_cekme"],"mm",.02,"dip çekme zımbası"); ek("J_DH_katir_bant",lambda t:DH.KS*(float(DH.bant_kesir(t%360 if t%360 or not t else 360.))-(t%360 if t%360 or not t else 360.)/360),"mm",.05,"dip bandı ilerleme sapması")
    ek("J_di1",Y["di1"],"mm",.02,"1. dip ısıtıcı kızağı"); ek("J_di",Y["di"],"mm",.02,"2. dip ısıtıcı kızağı"); ek("J_ik",Y["ik"],"mm",.02,"içe kıvırma arabası")
    ek("J_ik_kafa",lambda t:T.IK_DEVIR*t,"°",.01,"içe kıvırma kafası"); ek("J_DS_k1",DS.Y1,"mm",.02,"dip son işlem 1. kızak"); ek("J_DS_k2",lambda t:float(DS.Y1(t))+float(DS.EK(t)),"mm",.02,"dip son işlem 2. kızak")
    ek("J_DS_rampa",lambda t:float(DS.EK(t))/T.cosd(DS.A_R),"mm",.02,"rampa kovanı kayması"); ek("J_DS_ig",lambda t:T.DS_DEVIR*t,"°",.01,"dip son işlem iği")
    # ağız istasyonları ve besleme
    ek("J_AI_OK",Y["ok"],"mm",.02,"ön kıvırma kalıbı"); ek("J_AI_SK",Y["sk"],"mm",.02,"son kıvırma kalıbı"); ek("J_AI_YG_kizak",Y["yaglama"],"mm",.05,"tampon-yağlama kızağı")
    ek("J_BS_pim",BS.z_pabuc,"mm",.05,"tutucu açma pimi (besleme)"); ek("J_BS_is1",BS.d_is1,"mm",.05,"1. gövde ısıtıcısı"); ek("J_BS_is2",BS.d_is2,"mm",.05,"2. gövde ısıtıcısı")
    ek("J_BS_kafa",lambda t:t/4,"°",.001,"besleme kafası 90°/çevrim"); ek("J_BS_vak1",lambda t:-3*t/4,"°",.001,"vakum mili")
    ek("J_TH_red_giris",lambda t:TH.RED_ORAN*t,"°",.001,"redüktör girişi"); ek("J_TH_motor",lambda t:TH.RED_ORAN*TH.R_RED/TH.R_MOT*t,"°",.01,"ana motor")
    E.pop("#zimba"); return E
def olc_liste(p,ths,d,etiket="kin"):
    K=[]
    for v in ths: K+=[dict(command="joint.drive",params=dict(joint="J_ana",value=float(v),quiet=True)),dict(command="joint.list",params=dict(quiet=True))]
    R=calistir(K,girdi=p,etiket=etiket,klasor=d)["results"]; return [{x["name"]:x["values"][0]["value"] for x in R[2*i+1]["joints"] if x["values"]} for i in range(len(ths))]
def konumdan(h,mafsallar):
    """mafsal adı -> değer dizisi; ayrıca mafsal adı -> (serbest olmayan kayma mm, serbest olmayan dönme °). Mafsal eksenleri kurulum komutlarından, hareket konumlardan gelir."""
    from denetim import pozlar
    ad,M=pozlar(h); D=M@np.linalg.inv(M[0])[None]; ix={a:i for i,a in enumerate(ad)}; V={}; B={}
    for j in mafsallar:
        A,C=D[:,ix[j["a"]["occurrence"]]],D[:,ix[j["b"]["occurrence"]]]; R=np.linalg.inv(A)@C; z,x,p=[np.array(j["a"][k],float) for k in ("z","x","point")]; y=np.cross(z,x); r=R[:,:3,:3]; w=(np.einsum("nij,j->ni",r,p)+R[:,:3,3])-p
        egim=np.degrees(np.arctan2(np.linalg.norm(np.cross(np.einsum("nij,j->ni",r,z),z),axis=1),np.einsum("nij,j,i->n",r,z,z))); aci=np.unwrap(np.arctan2(np.einsum("nij,j,i->n",r,x,y),np.einsum("nij,j,i->n",r,x,x))); aci=np.degrees(aci-aci[0]); s=w@z; yan=np.linalg.norm(w-s[:,None]*z,axis=1); top=np.linalg.norm(w,axis=1); t=j["type"]
        V[j["name"]]=aci if t in("revolute","cylindrical") else s
        k,q=dict(revolute=(top,egim),slider=(yan,np.maximum(egim,abs(aci))),rigid=(top,np.maximum(egim,abs(aci))),ball=(top,0*top),planar=(abs(s),egim),cylindrical=(yan,egim),pin_slot=(np.maximum(abs(s),abs(w@y)),egim))[t]; B[j["name"]]=(float(k.max()),float(np.max(q)),t)
    return V,B
def karsilastir(p,d,ths,sina=()):
    import kur; from denetim import disa_aktar
    J=[c["params"] for c in kur.kur()[0].k if c["command"]=="joint.create"]; h,_=disa_aktar(p,d,len(ths),float(ths[0]),float(ths[-1]),"" if (len(ths),ths[-1])==(361,360.) else f"_{ths[-1]:.0f}_{len(ths)}"); V,B=konumdan(h,J); E=beklenen(); S=[]
    for ad,(f,b,tol,ac) in E.items():
        if ad.startswith("*"): k=ad[1:]; v=V["J_tas_"+k]+V["J_"+k]; ad=f"J_tas_{k}+J_{k}"
        else:
            if ad not in V: S.append(dict(mafsal=ad,hata="modelde yok")); continue
            v=V[ad]
        q=np.array([f(float(t)) for t in ths]); e=v-q; i=int(np.abs(e).argmax()); S.append(dict(mafsal=ad,ne=ac,birim=b,tol=tol,en_buyuk_sapma=round(float(abs(e[i])),5),teta=round(float(ths[i]),2),olculen=round(float(v[i]),4),beklenen=round(float(q[i]),4),strok=round(float(np.ptp(v)),4),sonuc="GEÇTİ" if abs(e[i])<=tol else "KALDI"))
    X=[]
    if sina:
        L=olc_liste(p,sina,d,"kin_sina")
        for q,l in zip(sina,L):
            i=int(np.abs(np.asarray(ths)-q).argmin()); X.append(dict(teta=q,karsilastirilan=sum(n in V for n in l),en_buyuk_fark=max(((round(abs(V[n][i]-l[n]),5),n,round(float(V[n][i]),4),round(l[n],4)) for n in l if n in V and B[n][2] in("revolute","slider")),key=lambda a:a[0])))
    return S,B,X
if __name__=="__main__":
    A=argparse.ArgumentParser(); A.add_argument("m"); A.add_argument("c"); A.add_argument("--tur",type=float,default=1); A.add_argument("--adim",type=int,default=361); A.add_argument("--sina",default=""); A.add_argument("--klasor",default=""); o=A.parse_args(); d=o.klasor or os.path.join(os.path.dirname(os.path.abspath(o.c)),"_denetim"); os.makedirs(d,exist_ok=True)
    S,B,X=karsilastir(o.m,d,np.linspace(0,360*o.tur,o.adim),[float(x) for x in o.sina.split(",") if x]); ko=[(n,round(a,4),round(b,4),t) for n,(a,b,t) in B.items() if a>.05 or b>.05]
    json.dump(dict(tur=o.tur,adim=o.adim,sonuc=S,bag=[dict(mafsal=n,tur=t,kayma_mm=round(a,5),donme_derece=round(b,5)) for n,(a,b,t) in B.items()],sinama=X),open(o.c,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(len(S),"yasa,",o.adim,"açı,",o.tur,"tur; KALAN:",[(s["mafsal"],s.get("en_buyuk_sapma"),s.get("teta"),s.get("olculen"),s.get("beklenen"),s.get("hata")) for s in S if s.get("sonuc")!="GEÇTİ"]); print("en büyük göreli sapmalar",sorted([(round(s["en_buyuk_sapma"]/s["tol"],3),s["mafsal"],s["en_buyuk_sapma"],s["birim"]) for s in S if "tol" in s])[-6:])
    print(len(B),"mafsal bağı; en büyük kayma",max((round(a,5),n) for n,(a,b,t) in B.items()),"en büyük dönme",max((round(b,5),n) for n,(a,b,t) in B.items()),"SINIRI AŞAN:",ko); [print("sınama",x) for x in X]
