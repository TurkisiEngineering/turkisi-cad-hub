"""Independent D17 reconstruction. Other design scripts are not imported."""
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import brentq
from PIL import Image,ImageDraw,ImageFont
from math import cos,sin,radians,pi,sqrt
root=Path(__file__).resolve().parents[1]
g=3.71
def blend(v):
    q=np.clip(v,0,1)
    return q**3*(10-15*q+6*q*q)
def descent(m,dry,v0=80.,isp=210.,delay=0.,dt=.002):
    # Piecewise midpoint propagation. The separation interval follows D02.
    ab=(v0**2-.75**2)/(2*(1400-18.6))
    brake=(v0-.75)/ab
    flare=brake+(18.6-7-1.5)/.75
    touch=flare+2.5+(1.5-2.5*(.75+.2)/2)/.2
    # D02 100 Hz. First valid sample above the speed threshold, then 450 ms.
    cut=np.ceil((touch+max(.14,delay))*100)*.01+.45
    t=np.arange(dt/2,110,dt)
    tau=t-cut
    pitch=np.deg2rad(40*blend((tau-1.30)/2.25))
    a=np.select([t<brake,t<flare,t<flare+2.5,t<touch,t<touch+.20,t<cut],
                [ab,0,.22,0,1,0],default=2.4*(1-blend((tau-1.4)/1.2)))
    ax=(g+a)*np.tan(pitch)
    dx=dt**2*(np.cumsum(np.cumsum(ax))-.5*np.cumsum(ax))
    stop=np.searchsorted(dx,300)+1
    u=np.clip((t-brake)/6,0,1)
    udd=7/36*60*u*(1-u)*(1-2*u)
    load=m*(g+a-udd)*(t<touch)
    n=np.where(t<brake,8.,4.)
    k=1/(cos(radians(15))*np.cos(pitch)*9.80665*isp)
    # On every interval dM/dt = -k[(g+a)M + load].
    coeff=np.exp(-dt*k*(g+a))
    A=np.cumprod(coeff)
    M=A*(dry+340+np.cumsum((coeff-1)*load/((g+a)*A)))
    thrust=((np.r_[dry+340,M[:-1]]+M)/2*(g+a)+load)/(n*cos(radians(15))*np.cos(pitch))
    thrust=thrust[:stop]
    x=-23*630/m
    rear=(760-x)/1610
    peak=m*(g+7/36*10/sqrt(3))
    result=[m,dry,dry+340+m,x,rear,peak*rear,peak*(1-rear)/2,peak*rear*.075,
            340+dry-M[np.searchsorted(t,touch)],340+dry-M[stop-1],M[stop-1]-dry,
            thrust.min(),thrust.max()]
    assert 0<rear<1 and stop<len(t) and result[10]>0
    return result
cases=[descent(820,510),descent(831.41,590.37),descent(876.41,590.37),descent(876.41,590.37,90,200,.75)]
assert abs(cases[0][9]-239.4)<.3
seg=np.array([[40,108,51,17],[108,223,84,15],[223,400,92,12],[400,556,76,10],[556,640,55,8]])
R=.64; omega=2600*pi/30; area=pi*R**2
xs,ws=np.polynomial.legendre.leggauss(16)
r=[];wc=[];theta=[]
for l,h,c,b in seg:
    r.extend(((l+h)+(h-l)*xs)/2000)
    wc.extend(ws*c*(h-l)/2e6)
    theta.extend([b]*len(xs))
r=np.array(r);wc=np.array(wc);theta=np.array(theta)
def shaft(T,rho,beta):
    vi=sqrt(T/(2*rho*area))
    a=np.arctan2(vi,omega*r)
    cl=np.clip(5.1*(np.deg2rad(theta+2+beta)-a),-.9,.9)
    cd=.045+.05*cl**2
    q=2*rho*(vi**2+(omega*r)**2)*wc
    return (q@(cl*np.cos(a)-cd*np.sin(a)),1.14*(q*omega*r)@(cl*np.sin(a)+cd*np.cos(a)))
def thrust(rho,beta):
    return brentq(lambda T:T-shaft(T,rho,beta)[0],0,30)
def ramp(J,shaftpower,duration):
    u=np.linspace(0,1,3001)
    f=blend(u)
    return (25+(shaftpower*f**3+J*omega**2*f*30*u**2*(1-u)**2/duration)/.86).max()
def flight(m,density):
    rho=density*.001;W=g*m
    b=brentq(lambda b:shaft(W,rho,b)[0]-W,-8,15)
    p=shaft(W,rho,b)[1]
    t0=thrust(rho,0);t3=thrust(rho,3)
    return [m,density,W,t0,t3,100*(t0/W-1),100*(t3/W-1),t3/(1.2*g),b,p/.86+25,p]
air=[flight(m,d) for m in [1.95,2.41] for d in [12,14.5,16,18.5]]
J=(wc@(r*r))/wc.sum()*np.array([.189,.276])
spin=[]
for j,a in zip(J,air[2::4]):
    t=brentq(lambda t:ramp(j,a[-1],t)-530,1,60)
    spin.append([a[0],j,ramp(j,a[-1],6),t,ramp(j,a[-1],np.ceil(t))])
assert abs(air[2][3]-7.26)<.02
names=['Hedef','Nominal','Paylı','Olumsuz']
with (root/'sim/review_mass.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f)
    hk='rover_kg stage_dry_kg total_kg folded_cg_x_mm rear_fraction rear_peak_N front_peak_each_N drum_Nm fuel_to_touch_kg fuel_300m_kg remain_kg min_motor_N max_motor_N'.split()
    ha='uav_kg rho_g_m3 weight_N fixed_N plus3_N fixed_margin_pct plus3_margin_pct limit_kg hover_pitch_deg electric_W shaft_W'.split()
    hs='spin_mass_kg inertia_kgm2 peak6_W minimum_ramp_s peak_rounded_up_W'.split()
    w.writerow(['case']+hk+ha+hs)
    for name,c in zip(names,cases):w.writerow([name]+list(c)+['']*(len(ha)+len(hs)))
    for a in air:w.writerow(['Rotor']+['']*len(hk)+a+['']*len(hs))
    for s in spin:w.writerow(['Spin']+['']*(len(hk)+len(ha))+s)
print(np.round(cases,3),np.round(air,3),np.round(spin,4),flush=True)
def make_chart():
    im=Image.new('RGB',(1600,900),'#111d26'); d=ImageDraw.Draw(im)
    def text(x,y,s,size=23,col='#ecf2f4',bold=False):
        f=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if bold else '')+'.ttf',size)
        d.text((x,y),s,font=f,fill=col)
    blue='#78e0d0';orange='#ff9660';gray='#aec5ce'
    text(72,45,'TÜRKİŞİ ENGINEERING     /     KIZILİZ     •     D17',24,orange,True)
    text(70,98,'Kütle artışı iki sistemi nasıl etkiliyor?',48,bold=True)
    text(72,226,'300 m uzaklaşmada kalan yakıt',31,blue,True)
    text(820,226,'Rotor itki payı  /  +3° varsayımı',31,blue,True)
    for i,(name,c) in enumerate(zip(names,cases)):
        y=321+93*i
        text(72,y+2,name,24)
        d.rectangle([220,y,220+3.7*c[10],y+40],blue if i<3 else orange)
        text(235+3.7*c[10],y+2,f'{c[10]:.1f} kg',23)
    def pt(x,y):return (894+(x-12)*90,651-(y+25)*4.4)
    for a in [-20,0,20,40,60]:
        x,y=pt(12,a)
        d.line((x,y,x+585,y),gray if a==20 else '#33515e',2)
        text(x-64,y-16,f'{a}%',20,gray)
    for i,b in enumerate([12,14.5,16,18.5]):text(pt(b,0)[0]-12,661,str(b),21)
    for i,col in enumerate([blue,orange]):
        pts=[pt(a[1],a[6]) for a in air[4*i:4*i+4]]
        d.line(pts,col,5)
        for x,y in pts:d.ellipse((x-7,y-7,x+7,y+7),fill=col)
        text(896+177*i,704,['1,95 kg','2,41 kg'][i],22,col,True)
    text(1237,704,'Yoğunluk  /  g·m⁻³',22,gray)
    text(73,710,'340 kg başlangıç stoğu  •  Ters dinamik',22,gray)
    d.line((70,770,1520,770),'#36505e',2)
    text(73,806,'2,41 kg ve 16 g/m³ için +3° ile %'+f'{air[6][6]:.1f}'+'.  Önerilen %20 eşik için bu koşulda uçuşu erteleyin.',27,orange,True)
    im.save(root/'gorsel/review_mass.png')
make_chart()
