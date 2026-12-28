"""KIZILİZ D20. Giriş ve paraşüt geçişi için iki serbestlikli tarama, SI."""
from pathlib import Path
from math import sin,cos,pi,radians,exp,hypot
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import csv,numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pose import K, transform
root=Path(__file__).resolve().parents[1]
G=3.71; R=3390000; H=10800
dry=831.41+590.37+340
open_mass=dry+480; entry_mass=open_mass+520
cd=.55
def area(d):return pi*d*d/4
def transit(D=20,density=.016,c=cd,shell=5.24,up=.10,step=1.):
    # Durum h, yatay hız ve aşağı yönlü hız. Dönmeyen küresel gezegen.
    h,u,v=125000,5334*cos(radians(15.5)),5334*sin(radians(15.5))
    initial=np.array([h,u,v]); t=0; rows=[]
    for phase in range(3):
        mass=[entry_mass,entry_mass,open_mass][phase]
        def rhs(time,y):
            z,ux,vz=y
            r=R+z
            speed=hypot(ux,vz)
            ramp=min(1,max(0,(time-t)/1.67)) if phase else 0
            ca=(1.45*area(shell) if phase<2 else 10.)+ramp*c*area(D)
            if phase==2: ca=10+c*area(D)
            drag=.5*density*exp(-z/H)*speed*ca/mass
            lift=up*drag if phase==0 else 0.
            return [-vz,ux*vz/r-drag*ux+lift*vz,G*(R/r)**2-ux*ux/r-drag*vz-lift*ux]
        def threshold(time,y):
            z,ux,vz=y
            if phase==2:
                return z-(1400+vz+.5*G)
            return hypot(ux,vz)-[414.22,144.9][phase]
        threshold.direction=-1;threshold.terminal=True
        sol=solve_ivp(rhs,(t,t+700),initial,events=threshold,max_step=step,atol=1e-7,rtol=1e-8)
        assert sol.status==1
        for ti,(z,ux,vz) in zip(sol.t,sol.y.T):
            rows.append([phase,ti,z,ux,vz,hypot(ux,vz),.5*density*exp(-z/H)*(ux**2+vz**2)])
        initial=sol.y[:,-1];t=sol.t[-1]
        if phase==0:deploy=initial[0]
        if phase==1:heat=initial[0]
    h,u,v=initial
    v+=G
    rows.append([3,t+1,1400,u,v,hypot(u,v),.5*density*exp(-1400/H)*(v*v+u*u)])
    return np.array(rows),deploy,heat,v
def sections():
    k=K();m=k.pose({'MAST':-90,'LIFT':100})
    p=np.vstack([transform(a.reshape(-1,3),m[part['group']]) for part,a in k.geometry()])
    radius=np.hypot(*p[:,:2].T)
    h=p[:,2]+.80
    outer=np.interp(h,[.68,1.75,3.25,3.75,3.8,4.04],[2.62,2.53,1.8,.8,.46,.46])
    front=np.interp(radius,[0,2.49,2.62],[.30,.70,.68])
    return radius.max(),(outer-radius).min(),(h-front).min(),(radius/outer).max()*5.24
if __name__=='__main__':
    r,gap,base,need=sections()
    rows,deploy,heat,v=transit()
    assert abs(transit(step=.2)[3]-v)<.01
    curves=[];cross=[]
    for rho in [.012,.0145,.016,.0185]:
        d=brentq(lambda d:transit(d,rho)[-1]-80,14,38)
        case=transit(20,rho)
        cross.append((rho*1000,case[1],case[2],case[3],d))
        for diameter in (20,24,d):
            vals=transit(diameter,rho)[0]
            curves.extend([[rho,diameter,*row] for row in vals])
    with (root/'sim'/'entry.csv').open('w',newline='',encoding='utf-8-sig') as out:
        w=csv.writer(out);w.writerow(('rho0_kg_m3','D_m','phase','time_s','AGL_m','u_m_s','down_m_s','speed_m_s','q_Pa'))
        w.writerows(curves)
    print('fit',r,gap,base,need,'mass',entry_mass,'CdA',1.45*area(5.24),'qmax',max(rows[:,6]),'u',rows[-1,3],cross,flush=True)
    fig,axes=plt.subplots(1,2,figsize=(13,5.8),dpi=140)
    bg='#101a22';fg='#eaf1ec';cyan='#6cdbca';orange='#ff8a50'
    fig.set_facecolor(bg)
    for ax in axes:
        ax.set_facecolor(bg);ax.tick_params(colors=fg);ax.spines[:].set_visible(False);ax.grid(alpha=.13)
        ax.xaxis.label.set_color(fg);ax.yaxis.label.set_color(fg)
    ax=axes[0]
    for i,color,txt in [(0,cyan,'Giriş'),(1,orange,'Şişme ve fren'),(2,fg,'Paraşüt')]:
        a=rows[rows[:,0]==i]
        ax.plot(a[:,5],a[:,2]/1000,color=color,lw=2.8,label=txt)
    ax.set_xscale('log');ax.set_xlabel('Hava hızı (m/s)');ax.set_ylabel('Yerden yükseklik (km)')
    ax.legend(frameon=False,labelcolor=fg);ax.set_title('20 m  /  16 g/m³',color=fg)
    ax=axes[1]
    for d,color in [(20,orange),(24,cyan)]:
        ax.plot([a[0] for a in cross],[transit(d,a[0]*.001)[-1] for a in cross],'-o',color=color,lw=2.5,label=f'{d} m')
    ax.axhline(80,color=fg,linestyle='--',label='D02 sınır koşulu')
    ax.set_title('Motorlu inişe devir  /  1.400 m',color=fg)
    ax.set_xlabel('Yüzey yoğunluğu (g/m³)');ax.set_ylabel('Düşey hız (m/s)');ax.legend(frameon=False,labelcolor=fg)
    fig.subplots_adjust(wspace=.25,bottom=.18,top=.78)
    fig.text(.08,.91,'KIZILİZ     /     Giriş ve paraşüt geçişi',color=fg,weight='bold',fontsize=19)
    fig.text(.08,.035,'D20     •     Sabit katsayılı nokta kütle modeli     /     Bir saniye serbest düşüş     /     Uçuş yeterliliği açık',color=fg)
    fig.savefig(root/'gorsel'/'entry.png')
    print('up',[(l,transit(up=l)[1]) for l in [0,.1,.15]],'CD',[(c,transit(c=c)[3]) for c in [.45,.65]],flush=True)
