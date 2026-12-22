"""Parça ve burçların hangi taşıyıcıda göründüğü: yalnız ana mil açısından hesaplanır (hesaplanmış gösterim, çözülmüş temas değil)."""
import json,os
KOP=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kurulum/parca_kopyalari.json')))
F=.137
KOP={'kule_p0':'IP_is_parcasi:1','kule_b0':'Burc_parcasi:1',**KOP}
def kule(t,tur,al,in_):
    N=max(0,8-tur)          # her turda bir parça eksilir; al: itici alttakini alır, in_: itici döner, yığın bir adım iner
    return range(N) if t<al else range(1,N) if t<in_ else range(N-1)
def gorunen(th):
    tur=int(th//360); t=th-360*tur; g={f'kule_p{k}' for k in kule(t,tur,90+F,232)}|{f'kule_b{k}' for k in kule(t,tur,125+F,262)}
    # yuva i: ilk açısı 60 i; indeksten sonra istasyon = i+tur(+1) ; istasyon no 0=S1..5=S6
    ist=lambda i:(i+tur+(1 if t>60+F else 0))%6
    for i in range(6):
        k=ist(i); p=yuk=tam=False
        if t<=60+F:                       # tur başı: S1 yeni parça, S2, S3 burç ön geçmiş, S4,S5 tam, S6 boş
            p=k!=5; yuk=k==2; tam=k in(3,4)
        else:
            if k==0: p=t>=163             # yeni yerleştirme (çene açıldıktan sonra)
            elif k in(1,2): p=True; yuk=(k==2 and t>=255+F)
            elif k==3: p=True; yuk=t<185.5; tam=t>=250+F      # koç burca 185,5 derecede (Z415) değer
            elif k==4: p=True; tam=True
            elif k==5: p=tam=t<157.78        # kaldırıcı parçayı 26 mm sonra alır
        if p: g.add(f"yuva{i}_p")
        if yuk: g.add(f"yuva{i}_yuk")
        if tam: g.add(f"yuva{i}_tam")
    if t<163 or t>=340: g.add("robot_p")
    if 90+F<=t<170: g.add("surgu_p")
    if 170<=t<340: g.add("alma_p")
    if 157.78<=t<185: g|={"kaldirici_p","kaldirici_b"}
    if 185<=t<262: g|={"bicak_p","bicak_b"}
    if 125+F<=t<200: g.add("itici_b")
    if 200<=t<255+F: g.add("zimba_b")
    if 185.5<=t<250+F: g.add("koc_b")
    return g
def gizli(th): return sorted(set(KOP)-gorunen(th))
_Y={}
def yollar(sc):
    if not _Y:
        c=sc.cmd("component.list",{})['components']; ust={o['component']:(x['id'],o['id']) for x in c for o in x['children']}; ev={o['id']:x['id'] for x in c for o in x['children']}
        ad_id={o['name']:o['id'] for x in c for o in x['children']}
        for k,i in KOP.items():
            i=ad_id[i] if isinstance(i,str) else i
            y=[i]; b=ev[i]
            while b in ust: b,oi=ust[b]; y.insert(0,oi)
            _Y[k]=y
    return _Y
def uygula(sc,th,onceki=None):
    Y=yollar(sc)
    g=gorunen(th);
    if onceki==g: return g
    ac=g if onceki is None else g-onceki; kap=set(KOP)-g if onceki is None else onceki-g; st=[]
    if kap: st.append(("browser.visibility",dict(visible=False,paths=[Y[k] for k in sorted(kap)])))
    if ac: st.append(("browser.visibility",dict(visible=True,paths=[Y[k] for k in sorted(ac)])))
    if st:
        for _ in range(12):
            ok,m=sc.batch(st)
            if ok or "connections" not in str(m): break
            __import__("time").sleep(1)
        if not ok: print("GORUNUM",str(m)[:300])
    return g
