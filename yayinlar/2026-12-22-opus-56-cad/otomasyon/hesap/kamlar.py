import sys; from kinematik import *
sys.stdout.reconfigure(encoding='utf-8')
Qu=(YP-YC,ZU-ZC); Ql=(YP-YC,ZL-ZC)
def kam(ad):
    o=OLAY[ad]; mn=min(0,np.min(yasa(o,np.linspace(0,360,721))[0]))
    # r0: teta=0 duruş yarıçapı; alçalan kamlarda üst bekleme yarıçapı
    if ad in('platen',):  return salinimli(Ql,A,R0,RF,+1,o,+1)
    if ad in('burc',):
        return salinimli(Qu,A,R0+R_EK[ad],RF,-1,o,-1)
    if ad=='magazin':
        return oteleme((-(R0+R_EK[ad]),0),(-1,0),RF,[(t,b,np.sign(g)*2*H_fl*sn(G_mg/2),k) for t,b,g,k in o])
    if ad=='itici': return oteleme((-R0,0),(-1,0),RF,[(t,b,np.sign(g)*2*H_fl*sn(G_ep/2),k) for t,b,g,k in o])
    return salinimli(Qu,A,R0,RF,-1,o,-1)
R_EK={'burc':11.0,'magazin':12.0}
KAM=['kaldirma','salinim','kavrayici','platen','pres','kaldirici','itici','magazin','burc']
if __name__=="__main__":
    for ad in KAM:
        r=kam(ad); rho=r['rhoC']; pos=rho[rho>0]; neg=rho[rho<0]
        print(f"{ad:10s} phi {r['phimax']:5.1f}  R(makara mrk) {r['R'].min():6.2f}..{r['R'].max():6.2f}  profil Rmaks {np.hypot(*r['P']).max():6.2f} rho_hatve dışbükey min {pos.min():6.1f} içbükey min {abs(neg).min() if len(neg) else np.inf:6.1f} -> profil min {pos.min()-RF:6.1f} chi0 {r.get('chi0',0):.3f} maks|g1| {np.abs(r['g1']).max():.2f}")
