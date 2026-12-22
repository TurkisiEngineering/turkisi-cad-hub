"""Pres aşırı yük yayı (r2): modeldeki yayın boyut kontrolü. EN 13906-1 formülleri; tel dayanımı EN 10270-1 SH alt sınırı (hafızadan, standarttan doğrulanmadı). Analitik hesap."""
import math
G=81500; d,D,n,L=6.,30.,12.,109.8; F0=1300.
def yay(u):
    k=G*d**4/(8*D**3*n); f0=F0/k; serbest=L+f0; kati=(n+1.5)*d; c=D/d; K=(c+.5)/(c-.75); Rm=2220-820*math.log10(d); t=lambda F:8*F*D/math.pi/d**3
    F2=F0+k*u; Fk=k*(serbest-kati); Sa=n*(.0015*D*D/d+.1*d)
    return dict(k=k,serbest=serbest,kati=kati,F_takili=F2,Rm=Rm,tau_on=t(F0)*K,tau_on_oran=t(F0)*K/Rm,tau_takili=t(F2)*K,tau_takili_oran=t(F2)/Rm,tau_kati_oran=t(Fk)/Rm,kalan_bosluk=L-u-kati,Sa=Sa,narinlik=serbest/D)
if __name__=="__main__":
    import sys
    for a,b in yay(float(sys.argv[1]) if len(sys.argv)>1 else 17.).items(): print(a,round(b,3))
