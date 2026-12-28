"""D23. R2 uçuş ön elemesi. Yalnız yerel D12 kesitlerini ve polar yaklaşımını kullanır."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
root=Path(__file__).resolve().parents[1]
g=3.71
omega=2600*np.pi/30
A=np.pi*.64**2
sections=[(40,108,51,17),(108,223,84,15),(223,400,92,12),(400,556,76,10),(556,640,55,8)]
r,c,b,dr=np.array([(l+(h-l)*(j+.5)/40,ch,beta,(h-l)/40) for l,h,ch,beta in sections for j in range(40)]).T
r,c,dr=r/1000,c/1000,dr/1000
def aero(T,rho,vz,theta):
    u=vz/2+np.sqrt((vz/2)**2+T/(2*rho*A))
    phi=np.arctan2(u[...,None],omega*r)
    cl=np.clip(5.1*(np.radians(b+2+np.asarray(theta)[...,None])-phi),-.90,.90)
    cd=.045+.05*cl**2
    q=2*rho*((omega*r)**2+u[...,None]**2)*c*dr
    return (q*(cl*np.cos(phi)-cd*np.sin(phi))).sum(-1),1.14*(q*omega*r*(cl*np.sin(phi)+cd*np.cos(phi))).sum(-1)
def smooth(x):
    x=np.clip(x,0,1)
    return x**3*(10-15*x+6*x*x)
def mission(m,rho,route):
    # Original 50 s airborne profile, or a proportionately smaller loop.
    dt=.04
    t=np.arange((20+route)*25+1)*dt
    angle=2*np.pi*smooth((t-8)/route)
    # Scale distance with duration squared to preserve peak lateral acceleration.
    xyz=np.stack([-4*np.sin(angle)*(route/30)**2,6*(1-np.cos(angle))*(route/30)**2,4.2*(smooth(t/8)-smooth((t-10-route)/10))],axis=1)
    v=np.gradient(xyz,dt,axis=0)
    T=np.linalg.norm(m*(np.gradient(v,dt,axis=0)+[0,0,g])+.5*rho*.075*np.linalg.norm(v,axis=1)[:,None]*v,axis=1)
    lo,hi=-6.,8.
    for _ in range(28):
        q=(lo+hi)/2
        feasible=aero(T,rho,v[:,2],q)[0]>=T
        lo,hi=np.where(feasible,lo,q),np.where(feasible,q,hi)
    power=aero(T,rho,v[:,2],q)[1]/.86+25
    return np.trapezoid(power,t),power.max(),q.min(),q.max(),T.max()
s=np.linspace(0,1,2001)
f=smooth(s)
rows=[]
for blade in [.189,.276]:
    # 2.143 kg already includes 189 g blades. Do not double count the change.
    m=2.143+.09916+blade-.189
    J=blade*np.sum(c*dr*r*r)/np.sum(c*dr)
    for rho in [.016,.0185]:
        tmax=brentq(lambda t:aero(t,rho,0,3)[0]-t,0,30)
        margin=100*(tmax/(m*g)-1)
        hover_angle=brentq(lambda q:aero(m*g,rho,0,q)[0]-m*g,-6,8)
        shaft=aero(m*g,rho,0,hover_angle)[1]
        for route in [30,10]:
            e,peak,qmin,qmax,T=mission(m,rho,route)
            for ramp in range(8,17):
                spin=(shaft*f**3+J*omega**2*f*30*s*s*(1-s)**2/ramp)/.86+25
                down=shaft*f**3/.86+25
                E=(e+np.trapezoid(spin,s)*ramp+np.trapezoid(down,s)*4)/3600
                P=max(peak,spin.max())
                ok=bool(margin>=20 and P<=530 and E*1.25<=5.14 and max(abs(qmin),abs(qmax))<=3)
                rows.append([m,blade,J,rho*1000,route,ramp,route+ramp+24,margin,100*(tmax/T-1),qmin,qmax,P,E,1.25*E,ok])
with (root/'sim/r2sortie.csv').open('w',encoding='utf-8-sig',newline='') as fh:
    w=csv.writer(fh)
    w.writerow('mass_kg blade_kg J_kgm2 rho_gm3 loop_s ramp_s total_s hover_margin_pct peak_force_margin_pct theta_min_deg theta_max_deg peak_W energy_Wh reserved_Wh conditional'.split())
    w.writerows(rows)
assert len(rows)==72
for i in range(0,72,9):
    cases=rows[i:i+9]
    print(np.round(next((x for x in cases if x[11]<=530),cases[-1]),4),[x[5] for x in cases if x[-1]])
