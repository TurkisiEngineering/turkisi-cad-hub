"""Çoğaltılan parçaların yönü ve gerçek konumu: mafsal değerine değil, dünya koordinatındaki geometriye bakar.
python yon.py ag.glb hareket.json [cikti.json]   (denetim.disa_aktar çıktıları)"""
import sys,os,json,math; import numpy as np; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),"modul")]
import tasarim as T; from denetim import aglar,pozlar
def yaw(v): return math.degrees(math.atan2(v[1],v[0]))
def fark(a): return (a+180)%360-180
def _ev_mt(f):
    import mandren_taret as MT; T.Y.setdefault("MT_kiskac",MT._KiskacGercek()); return f(MT)
def _ev_at(): import agiz_taret as AT; return [T.ITICI_STROK*float(AT.YASA(360.*i)) for i in range(7)]
def _ev_tt(): import transfer_taret as TT; return [TT.HK*float(T.Y["tutucu"](360.*TT.K_EV[i])) for i in range(5)]
EV=dict(MT_mil=lambda:_ev_mt(lambda MT:[float(MT.mil_u((i-3)%7)) for i in range(7)]),MT_kiskac=lambda:_ev_mt(lambda MT:[MT.H_K*float(T.Y["MT_kiskac"](360.*((i-2)%7))) for i in range(7)]),AT_itici=_ev_at,TT_surgu=_ev_tt)      # θ=0'da her kopyanın strok konumu
def denetle(g,h):
    ad,M=pozlar(h); ix={a:i for i,a in enumerate(ad)}; Q=M@np.linalg.inv(M[0])[None]; N=len(M); th=np.linspace(0,360,N); B={}; S=[]
    for n,u,v,f in aglar(g): B.setdefault(u,{})[n]=v
    def ort(u,bas,t=0): v=next(v for n,v in B[u].items() if n.startswith(bas)); A=Q[t,ix[u]]; p=(v.min(0)+v.max(0))/2; return A[:3,:3]@p+A[:3,3]          # ev konumunda gövde merkezi, sonra parçayla rijit taşınır
    def ekle(ne,birim,tol,deg): deg=[float(x) for x in deg]; e=max(map(abs,deg)); S.append(dict(ne=ne,birim=birim,tol=tol,en_buyuk=round(e,4),degerler=[round(x,4) for x in deg],sonuc="GEÇTİ" if e<=tol else "KALDI"))
    R0=lambda u,t=0:Q[t,ix[u]][:3,:3]
    for aile,merkez,ac,adim in (("MT_mil",T.M0,T.ACI_M,-1),("MT_kiskac",T.M0,T.ACI_M,-1),("AT_itici",T.A0,T.ACI_A,1),("TT_surgu",T.T0,T.ACI_T,1)):
        L=[f"{aile}:{i+1}" for i in range(len(ac))]
        if not all(u in B for u in L): continue
        # sabit gövde noktalarının kendi kol çerçevesindeki yeri kopyadan kopyaya aynı olmalı (yalnız strok yönünde kayar)
        n0=max(B[L[0]],key=lambda n:len(B[L[0]][n])).rsplit("_",1); W=[]
        for i,u in enumerate(L):
            v=max(B[u].values(),key=len); a=math.radians(ac[i]); e=np.array([[math.cos(a),math.sin(a),0],[-math.sin(a),math.cos(a),0],[0,0,1]]); p=(v-np.array([*merkez,0]))@e.T; W.append(p)
        ekle(f"{aile}: kol eksenine dik (teğetsel) yer, kopyalar arası","mm",.02,[np.abs(w[:,1].min()-W[0][:,1].min())+np.abs(w[:,1].max()-W[0][:,1].max()) for w in W])
        ev=EV[aile](); k=0 if aile in("MT_mil","AT_itici") else 2; ekle(f"{aile}: ev konumunda kopyanın gerçek yeri - yasa","mm",.03,[(float((w-W[0])[:,k].mean())-(ev[i]-ev[0])) if len(w)==len(W[0]) else 99. for i,w in enumerate(W)])
        yb=[w-W[0] if len(w)==len(W[0]) else None for w in W]; ekle(f"{aile}: kopyanın kendi kolunda dönüklüğü (köşe sapmasının yayılımı)","mm",.05,[0 if y is None else float((y-y.mean(0)).__abs__().max()) for y in yb])
    if "MT_eksantrik:1" in B:
        E1=[];E2=[]
        for i in range(7):
            K0=len(E2)
            u=f"MT_eksantrik:{i+1}"; w=f"MT_itme_makarasi:{i+1}"; k=f"MT_mil:{i+1}"
            for t in range(0,N,max(1,(N-1)//12)):
                b,c,m=ort(u,"MT_eks_pim",t),ort(w,"MT_itme_bilezik",t),ort(k,"MT_mil_ara_parca",t); m0=ort(k,"MT_mil_ara_parca"); a=math.radians(T.ACI_M[i]-T.A7*float(T.tau(th[t])) if hasattr(T,"A7") else T.ACI_M[i]-360/7*float(T.tau(th[t]))); r=np.array([math.cos(a),math.sin(a)])
                E1.append(float(np.hypot(*(b-c)[:2]))); E2.append(float((c-m)[:2]@r))
            o=E2[K0]; E2[K0:]=[x-o for x in E2[K0:]]          # kopyanın kendi ev değerinden sapma
        ekle("MT_itme_makarasi ekseni ile MT_eks_pim ekseni arası, 7 kopya x 13 açı","mm",.03,E1); ekle("itme makarası ile mil yarığı arasında radyal kayma (evden sapma), 7 kopya x 13 açı","mm",.05,E2)
    if "MT_kiskac:1" in B: ekle("kıskaç çenesi yönü - mandren kolu yönü, 7 kopya","°",.05,[fark(yaw((ort(f"MT_kiskac:{i+1}","MT_kiskac_cenesi")-np.array([*T.M0,0])))-T.ACI_M[i]) for i in range(7)])
    # dünya koordinatında mil uzaması ve kıskaç kalkışı (mafsal değeri kullanılmaz)
    if "MT_mil:1" in B:
        import mandren_taret as MT; T.Y.setdefault("MT_kiskac",MT._KiskacGercek()); e=[]; e2=[]
        for i in range(7):
            v0=B[f"MT_mil:{i+1}"]; r=[]; z=[]
            for t in range(0,N,max(1,(N-1)//24)): r.append((float(np.hypot(*(ort(f"MT_mil:{i+1}","MT_mil_pim",t)-np.array([*T.M0,0]))[:2])),th[t])); z.append((float(ort(f"MT_kiskac:{i+1}","MT_kiskac_cenesi",t)[2]),th[t]))
            y=[x-float(MT.mil_u((i-3)%7+float(T.tau(t)))) for x,t in r]; e+=[a-y[0] for a in y]; q=[x-MT.H_K*float(T.Y["MT_kiskac"](t+360*((i-2)%7))) for x,t in z]; e2+=[a-q[0] for a in q]
        ekle("mandren milinin dünya koordinatında radyal hareketi - yasa","mm",.05,e); ekle("kıskaç çenesinin dünya koordinatında düşey hareketi - yasa","mm",.05,e2)
    return S
if __name__=="__main__":
    S=denetle(sys.argv[1],sys.argv[2])
    for s in S: print(s["sonuc"],s["ne"],s["en_buyuk"],s["birim"],"(sınır",s["tol"],")")
    if len(sys.argv)>3: json.dump(S,open(sys.argv[3],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
