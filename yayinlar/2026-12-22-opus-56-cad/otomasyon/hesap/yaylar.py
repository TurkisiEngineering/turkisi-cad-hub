"""Kam kapama yayları (bası yayı, EN 10270-1 SH, G=81500). Yük kaynağı: KUVVET_GUC.md, 'ikisi birden' senaryosu (çene 35 N, kavrama yayı kol ile gövde arasında). Analitik hesap; tel dayanımı formülü tipik değer.
Model kuralı: yay, bütün çevrimdeki en sıkışık boyunda ve gövdeye sabit çizilir."""
import math
G=81500; ZD=300.
# ad: F0 makarada [N], makara pivotu ve home konumu (y,z), kol dönüşü [°] (+: makara yukarı), yay x, y, d, D, n
K={"Kavrama":(222,(180,205),(120.8,214.7),18.53,205.5,135,4,26,9.5),"Kaldirma":(40,(180,205),(120.8,214.7),15.97,245,135,1.6,14,13.5),"Pres":(180,(180,205),(120.8,214.7),16.97,-100,135,3.2,22,12),
   "Salinim":(130,(180,205),(120.8,214.7),15.48,170,133,2.8,20,13),"Burc":(70,(180,205),(123.6,225.4),-11.28,-50,135,2.0,16,12.5),"Kaldirici":(40,(180,205),(120.8,214.7),8.5,50,135,1.6,14,13.5)}
def yay(F,s,d,D,n,L):
    k=G*d**4/(8*D**3*n); Fm=F+k*s; w=D/d; W=(4*w-1)/(4*w-4)+.615/w; tau=8*Fm*D/math.pi/d**3*W; Rm=1980-740*math.log10(d); Ls=(n+1.5)*d
    return dict(d=d,D=D,n=n,F0=F,k=k,strok=s,Fmaks=Fm,tau=tau,tau_Rm=tau/Rm,kati=Ls,sikisik=L,serbest=L+s+F/k)
def ust(ad):
    F0,(py,pz),(ry,rz),fi,x,y,d,D,n=K[ad]; R=(D+d)/2; t=abs(math.radians(fi))/2; zc=rz+12+4.8+R*math.sin(t); r=py-y
    f=math.radians(fi); dz=r*math.sin(f)+(zc-pz)*(math.cos(f)-1); H0=ZD-zc; Hm=min(H0,H0-dz); L=Hm-R*math.sin(t)-.3
    # home'da oturma eğimi: strokun yarısı, böylece iki uçta eşit ve zıt
    return dict(ad=ad,x=x,y=y,zc=zc,R=R,egim=math.copysign(math.degrees(t),fi),L=L,**yay(F0*(py-ry)/r,abs(dz),d,D,n,Hm))
ALT=dict(ad="Platform",x=0,y=236,zc=108,R=11.4,**yay(190*60/56,56*math.sin(math.radians(10.2)),2.8,20,14,55.5))
ITME={"Magazin":dict(x=262,F=100,strok=12.14,**{}),"Itici":dict(x=148,F=90,strok=10.46)}
for a,L,n in (("Magazin",53,15),("Itici",54,16.5)): ITME[a].update(L=L,**{k:v for k,v in yay(ITME[a]['F'],ITME[a]['strok'],2.5,22,n,L).items() if k!='strok'})
if __name__=="__main__":
    for q in [ust(a) for a in K]+[ALT]+[dict(ad=a,**v) for a,v in ITME.items()]: print({k:round(v,2) if isinstance(v,float) else v for k,v in q.items()},"UYGUN" if q['tau_Rm']<.5 and q.get('L',q['sikisik'])>=q['kati'] else "KONTROL")
