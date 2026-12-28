"""Kısa bağlı yükselme deneyi. D25 aerodinamik işlevlerini yeniden kullanır."""
from pathlib import Path
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
import numpy as np, csv
R=Path(__file__).resolve().parents[1]
from math import pi
# Aynı kaynaktan sadece sabit ve işlevleri içe aktar, uçuş çıktılarını değiştirme.
import ast
f=R/'src/sortie.py'
module=ast.parse(f.read_text('utf8'))
module.body=module.body[:next(i for i,n in enumerate(module.body) if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='t')]
exec(compile(module,str(f),'exec'))
def bench(density,kg,height,rise,hold,spinup,blade=.276):
    global rho
    rho=density
    time=np.arange((spinup+rise*2+hold+4)*25+1)/25
    u=time-spinup
    z=height*(smooth(u/rise)-smooth((u-rise-hold)/rise))
    vz=np.gradient(z,.04)
    acc=np.gradient(vz,.04)
    force=kg*(g+acc)+.5*rho*.075*np.abs(vz)*vz
    pitch,shaft=np.array([solve(t,v) for t,v in zip(force,vz)]).T
    inertia=blade*np.sum(c*dr*r*r)/np.sum(c*dr)
    tau=np.clip(time/spinup,0,1)
    frac=smooth(tau)-smooth((u-rise*2-hold)/4)
    p=(shaft*frac**3+inertia*om**2*frac*30*tau*tau*(1-tau)**2/spinup)/.86+25
    E=cumulative_trapezoid(p,time,initial=0)/3600
    reserve=100*(brentq(lambda a:aero(a,3)[0]-a,0,30)/force.max()-1)
    # Hızlı denetim için çıkış ve inişteki eksenel hızı da hesaba kat.
    extra=100*(min(brentq(lambda a:aero(a,3,vv)[0]-a,0,30)/tt for vv,tt in zip(vz,force))-1)
    good=bool(min(reserve,extra)>=20 and max(abs(pitch))<=3 and p.max()<=530 and E[-1]*1.25<=5.14)
    key=(density,kg,height,rise,hold,spinup,time[-1],p.max(),E[-1],E[-1]*1.25,reserve,extra,pitch.max(),good)
    return key,np.c_[time,z,vz,acc,frac*2600,pitch,p,E]
if __name__=='__main__':
    out=[]
    for den in (.0185,.018,.016):
        for mass in (2.496,2.54):
            for h,s in ((.5,8),(.8,9),(1.,9)):
                key,v=bench(den,mass,h,s,4,14)
                out.append(key);print([round(float(x),4) for x in key],flush=True)
                if den==.0185 and mass==2.496 and h==.8:
                    np.savetxt(R/'sim/vertical.csv',v,delimiter=',',fmt='%.8f',header='t,z,vz,az,rpm,collective_deg,power_W,energy_Wh',comments='')
    with (R/'sim/vertical_sweep.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('rho_kg_m3,m_kg,h_m,rise_s,hold_s,ramp_s,full_s,peak_W,Wh,Wh125,static_margin_pct,axial_margin_pct,max_pitch_deg,pass'.split(','));w.writerows(out)

