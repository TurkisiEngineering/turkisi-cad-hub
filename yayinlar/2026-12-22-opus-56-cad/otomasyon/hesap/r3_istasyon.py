"""r3 istasyon hesapları: POM burç geçmesi, kilit payı, yaylı takımların temas açıları, burcun düşme süresi. Analitik."""
import math
F=.137
def d345(x): return 10*x**3-15*x**4+6*x**5
def platform(t):                                   # platformun üst konumdan inişi [mm]
    a,b,c,d=195+F,255+F,275+F,335+F
    return 0. if t<=a or t>=d else 32. if b<=t<=c else 32*d345((t-a)/60) if t<b else 32*(1-d345((t-c)/60))
def acilar(esik):                                   # platform inişi >= esik olan aralık
    def kok(f,l,h):
        for _ in range(60): m=(l+h)/2; l,h=(m,h) if f(m) else (l,m)
        return l
    return kok(lambda t:platform(t)<esik,195+F,255+F),kok(lambda t:platform(t)>=esik,275+F,335+F)
def gecme(delta,mu,L,Eb,nb,d=20.,D=40.,di=14.,Eo=210e3,no=.3):
    p=(delta/d)/(((D*D+d*d)/(D*D-d*d)+no)/Eo+((d*d+di*di)/(d*d-di*di)-nb)/Eb); return p,mu*p*math.pi*d*L,p*(d*d+di*di)/(d*d-di*di)
if __name__=="__main__":
    print("halka teması (>=31):",[round(x,2) for x in acilar(31.)]," prob teması (>=30):",[round(x,2) for x in acilar(30.)])
    for ad,E,n,L,dl in (("CuSn8 H7/p6",110e3,.34,20,(.001,.0185,.035)),("POM-C, 20 +0,045/+0,090",2800.,.35,15,(.024,.057,.090))):
        for x in dl: print(ad,x,[f"mu {m}: p {gecme(x,m,L,E,n)[0]:.2f} MPa F {gecme(x,m,L,E,n)[1]:.0f} N sigma {gecme(x,m,L,E,n)[2]:.1f}" for m in((.08,.12) if E>1e4 else (.15,.30))])
    h=28.; t=math.sqrt(2*h/9810); print("28 mm serbest düşme",round(t*1000,1),"ms =",round(t*180,1),"derece")
    R=56; k=6.4; print("mandal: 45° koni, 19 N ->",round(19*R/1000,3),"N·m")
