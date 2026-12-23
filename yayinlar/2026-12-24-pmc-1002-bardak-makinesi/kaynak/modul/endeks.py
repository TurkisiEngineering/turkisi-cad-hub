"""Endeks tahriki: ana mil, üç globoid kam, takipçi plakaları, taret milleri, alt gövdeler, ana mil yatakları."""
from iskelet import *
from globoid import Globoid
KAIDE_ACIKLIK=[("daire",*T.M0,191.0),("daire",*T.A0,181.0),("daire",*T.T0,154.0)]
IZIN=[]
SET=dict(T=(T.S_T,T.GLOB_T,130.0),M=(T.S_M,T.GLOB_M,240.0),A=(T.S_A,T.GLOB_A,156.0)); TARET=dict(T="TransferTareti",M="MandrenTareti",A="AgizTareti")
YATAK_S=[-760,-625,-455,-131,260,376,745,1090]      # V: istasyon milleri, kamlar ve kayışlarla en az 3 mm açıklık bırakan yerler
SAP=lambda G:22.225 if G.Z==10 else round(G.Ro*1.24,3)       # takipçi sapı: transfer 7/8 in (B, SB 229.1), ötekiler V
def c_kam(s): return Cerceve((*T.st2xy(s,0),T.Z_MIL),(*T.U,0),(0,0,1))
DV=[dict(id=f"EN_{k}_C",ne=f"{k} endeks eksen aralığı",nominal=round(v[1]["C"],3),tol=.01,birim="mm",sinif=dict(T="Ö",M="V",A="H")[k],kaynak="tasarim.GLOB_"+k,olcum="ana mil ekseni ile taret ekseni arası dik uzaklık") for k,v in SET.items()]
DV+=[dict(id="EN_T_sap",ne="transfer takipçisi sap çapı",nominal=22.225,tol=.01,birim="mm",sinif="B",kaynak="SB 229.1 (7/8 in)",olcum="EN_T_makara1 sap silindiri")]
BILGI="Tek ana mil üç globoid kamı taşır. Kam bir turda mandren ve ağız taretini 1/7, çift ağızlı transfer kamı beş duraklı tareti 1/5 tur ilerletir. Kaburga yüzeyleri makaraların zarfından üretildi."
def taret_alt(m,k):
    """dönen: mil + takipçi plakası + makaralar; sabit: alt gövde + konik makaralı yataklar"""
    s,g,_=SET[k]; c=c_taret(k); G=Globoid(**g); D,d,Hg,zb=dict(T=(74,0,153,-258),M=(110,56,190,-270),A=(100,56,180,-270))[k]; n=TARET[k]; m.ac(n); z=T.Z_MIL; t=dict(T=33,M=41,A=39)[k]; rp=G.r_ic-dict(T=1.0,M=1.0,A=1.0)[k]
    zt=z-t-8; m.sil(f"EN_{k}_mil",D,(0,0,zt),(0,0,1),190-zt,c)
    if d: m.sil(None,d,(0,0,zt-1),(0,0,1),190-zt+2,c,"cut",f"EN_{k}_mil")
    pl=f"EN_{k}_takipci_plakasi"; m.boru(pl,2*rp,D,(0,0,z-t),(0,0,1),2*t,c); renk=[]
    for i in range(G.Z):
        a=T.BETA-90+(i+.5)*360/G.Z; q=c.don(a); r0=G.r_ic                                             # taretten kama doğru -t̂ = β-90°
        m.sil(None,2*G.Ro+6,(rp-1.2,0,z),(1,0,0),4,q,"cut",pl); m.sil(None,SAP(G),(rp-22,0,z),(1,0,0),30,q,"cut",pl)
        b=f"EN_{k}_makara{i+1}"; m.sil(b,2*G.Ro,(r0,0,z),(1,0,0),G.B,q); m.sil(None,SAP(G),(rp-21.9,0,z),(1,0,0),r0-rp+22,q,"join",b); m.sil(None,G.Ro*.7,(G.r_dis-3,0,z),(1,0,0),4,q,"cut",b); renk.append(b)
    m.renk("takim",*renk); m.renk("celik",pl,f"EN_{k}_mil")
    for i in range(6): 
        q=c.don(60*i+T.BETA); m.sil(f"EN_{k}_plaka_civata{i+1}",dict(T=12,M=18,A=16)[k],((rp-26+D/2)/2,0,z-t-7),(0,0,1),7.0,q)
    m.renk("siyah",*[f"EN_{k}_plaka_civata{i+1}" for i in range(6)]); m.boru(f"EN_{k}_somun",D+26,D,(0,0,zb-10-.5),(0,0,1),-1*(zb-10-.5)+zb-1,c); m.renk("siyah",f"EN_{k}_somun")
    m.uzuv(f"EN_{k}_altgovde","EN",sabit=True); a=f"EN_{k}_govde"; bd=dict(T=(74,120,26),M=(110,170,38),A=(100,157,38))[k]
    m.donel(a,c,[(Hg/2-14,zb),(Hg/2,zb),(Hg/2,-T.KAIDE_KALINLIK-14),(Hg/2+24,-T.KAIDE_KALINLIK-14),(Hg/2+24,-T.KAIDE_KALINLIK),(Hg/2,-T.KAIDE_KALINLIK),(Hg/2,15),(bd[1]/2,15),(bd[1]/2,-26),(bd[1]/2-10,-26),(bd[1]/2-10,zb+45),(bd[1]/2,zb+45),(bd[1]/2,zb)] if bd[1]/2<Hg/2 else None); m.renk("mavi",a)
    for i in range(6): q=c.don(60*i+30); m.sil(f"EN_{k}_flans_civata{i+1}",14,(Hg/2+13,0,-T.KAIDE_KALINLIK-14-9),(0,0,1),9,q)
    m.renk("siyah",*[f"EN_{k}_flans_civata{i+1}" for i in range(6)])
    for j,z0 in enumerate((zb+2,15-bd[2]-3)):       # konik makaralı yatak: iç koni + makaralar bölgesi + dış bilezik (basitleştirilmiş)
        r1,r2=bd[0]/2,bd[1]/2; w=bd[2]; e=1 if j else -1; x=lambda v:z0+(v if e<0 else w-v)
        m.donel(f"EN_{k}_yatak{j+1}_ic",c,[(r1,x(0)),(r1+.42*(r2-r1),x(0)),(r1+.26*(r2-r1),x(w)),(r1,x(w))]); m.donel(f"EN_{k}_yatak{j+1}_dis",c,[(r2,x(2)),(r1+.86*(r2-r1),x(2)),(r1+.70*(r2-r1),x(w-1)),(r2,x(w-1))]); I_=lambda v:r1+(.42-.16*v/w)*(r2-r1)+.05; D_=lambda v:r1+(.86-.16*(v-2)/(w-3))*(r2-r1)-.05; m.donel(f"EN_{k}_yatak{j+1}_makara",c,[(I_(3),x(3)),(D_(3),x(3)),(D_(w-2),x(w-2)),(I_(w-2),x(w-2))])      # makara bileziklere 0,05 mm kala
        m.renk("celik",f"EN_{k}_yatak{j+1}_ic",f"EN_{k}_yatak{j+1}_dis"); m.renk("siyah",f"EN_{k}_yatak{j+1}_makara")
def yatak(m,i,s):
    """kaideden sarkan askılı ana mil yatağı"""
    c=c_mil(s-13); n=f"EN_yatak{i+1}"; k=c.oteki((0,0,0)); y1=-T.KAIDE_KALINLIK-T.Z_MIL     # kaide altı, mil eksenine göre
    m.profil(n+"_aski",c,[(-50,y1-16),(-50,y1),(50,y1),(50,y1-16),(34,y1-34),(46,40),(56,0),(40,-42),(0,-58),(-40,-42),(-56,0),(-46,40),(-34,y1-34)],26,delikler=[(0,0,100)]); m.renk("mavi",n+"_aski")
    m.boru(n+"_dis",100,86,(0,0,2),(0,0,1),22,c); m.boru(n+"_ic",78,65,(0,0,2),(0,0,1),22,c); m.boru(n+"_bilya",85.8,78.2,(0,0,5),(0,0,1),16,c); m.renk("celik",n+"_dis",n+"_ic"); m.renk("siyah",n+"_bilya")
def kur(m,kamlar="TMA",yalniz_kam=False):
    m.grup("EN")
    m.ac("AnaMil")
    for k in kamlar: s,g,Rd=SET[k]; Globoid(**g).yaz(m,f"EN_{k}_globoid_kam",c_kam(s),65,Rd); m.renk("kam",f"EN_{k}_globoid_kam")
    if yalniz_kam: return
    for k in "TMA": taret_alt(m,k)
    m.uzuv("EN_yataklar","EN",sabit=True)
    for i,s in enumerate(YATAK_S): yatak(m,i,s)
