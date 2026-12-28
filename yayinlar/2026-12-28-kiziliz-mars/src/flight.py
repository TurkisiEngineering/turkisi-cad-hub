"""KIZILIZ / D12. Atmosfer, pala elemanları, ters uçuş dinamiği ve enerji."""
from pathlib import Path
import csv,json
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[1]
m,g,R,omega0,rho0=1.95,3.71,.64,2600*np.pi/30,.016
W=m*g
A=np.pi*R**2
sound,mu=230.,1.05e-5
seg=[(40,108,51,17),(108,223,84,15),(223,400,92,12),(400,556,76,10),(556,640,55,8)]
r,c,b,dr=np.concatenate([np.array([np.linspace(l+(h-l)/80,h-(h-l)/80,40)/1000,np.full(40,ch/1000),np.full(40,beta),np.full(40,(h-l)/40000)]) for l,h,ch,beta in seg],axis=1)
def rotor(T,rho,collective=0,vz=0):
    # Approximate ideal axial flow through the common disk, 4 blades.
    u=vz/2+np.sqrt((vz/2)**2+T/(2*rho*A))
    v=omega0*r
    phi=np.arctan2(u,v)
    cl=np.clip(5.1*(np.radians(b+2+collective)-phi),-.90,.90)
    cd=.045+.05*cl**2
    f=2*rho*(v*v+u*u)*dr*c
    lift=np.sum(f*(cl*np.cos(phi)-cd*np.sin(phi)))
    power=np.sum(v*f*(cl*np.sin(phi)+cd*np.cos(phi)))
    return lift,power*1.14
def hover(rho,coll):
    return brentq(lambda T:rotor(T,rho,coll)[0]-T,0,40)
def req(T,rho,vz):
    coll=brentq(lambda q:rotor(T,rho,q,vz)[0]-T,-6,8)
    shaft=rotor(T,rho,coll,vz)[1]
    return coll,shaft,shaft/.86+25

t=np.arange(1501)/25
def s(a,b):
    v=np.clip((t-a)/(b-a),0,1)
    return v**3*(10-15*v+6*v*v)
angle=2*np.pi*s(14,44)
yaw=np.pi*s(6,14)-angle
xyz=np.array([-4*np.sin(angle),6*(1-np.cos(angle)),4.2*(s(6,14)-s(46,56))]).T
v=np.gradient(xyz,.04,axis=0)
acc=np.gradient(v,.04,axis=0)
th=m*(acc+[0,0,g])+.5*rho0*.075*np.linalg.norm(v,axis=1)[:,None]*v
T=np.linalg.norm(th,axis=1)
nx,ny,nz=(th/T[:,None]).T
pitch=np.arctan2(nx*np.cos(yaw)+ny*np.sin(yaw),nz)
roll=np.arcsin(nx*np.sin(yaw)-ny*np.cos(yaw))
f=s(0,6)-s(56,60)
rpm=2600*f
q,shaft,power=np.array([req(F,rho0,vz) for F,vz in zip(T,v[:,2])]).T
shaft*=f**3
# Total rotor inertia estimate for two carbon pairs. Braking not recuperated.
p_spin=np.maximum(0,np.gradient(.5*.018*(omega0*f)**2,.04))
power=(shaft+p_spin)/.86+25
energy=cumulative_trapezoid(power,t,initial=0)/3600
frames=[]
for vals in np.c_[t,xyz,rpm,np.degrees(np.stack([yaw,pitch,roll],axis=1))]:
    frames.append(dict(zip(['t','x','y','z','rpm','yaw','pitch','roll'],np.round(vals,7))))
(root/'sim/flight_R11.json').write_text(json.dumps(dict(frames=frames),separators=(',',':')),encoding='utf-8')
with open(root/'sim/flight_R11.csv','w',encoding='utf-8-sig',newline='') as out:
    w=csv.writer(out)
    w.writerow(list(frames[0])+['vx_m_s','vy_m_s','vz_m_s','T_N','collective_deg','P_W','E_Wh'])
    w.writerows(np.round(np.c_[t,xyz,rpm,np.degrees(np.stack([yaw,pitch,roll],axis=1)),v,T*f*f,q,power,energy],7))
assert max(q)<3 and min(q)>-3 and max(power)<530 and np.max(np.abs(xyz[-1]))<1e-8
rows=[]
for rho in [.012,.0145,.016,.0185]:
    cb,ps,pe=req(W,rho,0)
    ideal=W**1.5/np.sqrt(2*rho*A)
    re=rho*omega0*.75*R*.076/mu
    rows.append([rho,hover(rho,0),cb,100*(hover(rho,3)/W-1),ideal,pe,ps/(2*omega0),re])
print(np.round(rows,4))
print('Pmax, E, T, coll, horizontal, vz, M',power.max(),energy[-1],T.max(),q.min(),q.max(),np.linalg.norm(v[:,:2],axis=1).max(),v[:,2].max(),(omega0*R+np.linalg.norm(v[:,:2],axis=1).max())/sound)
print('tau, power spin',np.max((shaft+p_spin)[151:1399]/(2*omega0)),p_spin.max())
for irradiation,ua in [(3000,.017),(1500,.017),(3000,.034)]:
    gen=irradiation*.039004*.29*.78
    heat=ua*65*14
    demand=heat+.17*24.66+energy[-1]
    print('Irradiation, UA, generation, heat, cost and margin Wh',irradiation,ua,gen,heat,demand,gen-demand)
print('Max shaft torque from spin-up approximation',max(.018*omega0*np.gradient(f,.04)/2+np.divide(shaft,2*omega0*f,out=np.zeros_like(f),where=f>0)))
plt.rcParams.update({'figure.facecolor':'#101a22','axes.facecolor':'#152631','axes.edgecolor':'#436072','text.color':'#eef3f2','axes.labelcolor':'#e0eded','xtick.color':'#aec4ce','ytick.color':'#aec4ce','font.size':12,'axes.grid':True,'grid.color':'#2b4553','axes.titleweight':'bold','axes.titlepad':15})
fig,ax=plt.subplots(2,2,figsize=(16,9),dpi=110)
orange='#ff8c57'
cyan='#80e0d1'
fig.text(.06,.938,'KIZILİZ   /   D12      •      60 saniyelik keşif uçuşu',fontsize=25,weight='bold')
fig.text(.94,.946,'TÜRKİŞİ ENGINEERING',ha='right',color=orange,weight='bold',fontsize=15)
a=ax[0,0]
a.plot(xyz[:,0],xyz[:,1],color=cyan,lw=2.6)
a.scatter([0],[0],color=orange,s=60,label='Kalkış ve iniş')
a.scatter([3],[0],marker='s',s=70,color='white',label='Rover')
a.scatter(*xyz[410:1100:70,:2].T,color=cyan,s=15)
a.legend(loc='center',fontsize=10,facecolor='#152631')
a.set(xlabel='X (m)',ylabel='Y (m)',title='Yer izi  ·  +Y yönünde 12 m')
a=ax[0,1];a.plot(t,xyz[:,2],color=orange,lw=2.5);a.set(xlabel='Zaman (s)',ylabel='Ayak yüksekliği (m)',title='İrtifa  ·  Düz zemin kabulü')
a=ax[1,0];a.plot(t,power,lw=2.5,color=cyan);a.axhline(530,color=orange,ls='--');a.set(xlabel='Zaman (s)',ylabel='Elektrik gücü (W)',title=f'Sorti  ·  {energy[-1]:.2f} Wh   /   {power.max():.0f} W tepe')
a=ax[1,1]
a.bar([str(round(x[0]*1000,1)) for x in rows],[x[3] for x in rows],color=[orange if x[3]<20 else cyan for x in rows],width=.45)
a.axhline(20,color='white',ls='--')
a.set(xlabel='Yoğunluk (g/m³)',ylabel='Askı itki payı (%)',title='Kolektif +3°  ·  Önerilen eşik %20')
fig.subplots_adjust(left=.075,right=.95,wspace=.21,hspace=.60,top=.84,bottom=.13)
fig.text(.075,.035,'Ters dinamik ve temsili pala poları   /   1,95 kg   •   2.600 dev/dak   •   16 g/m³   •   Uçuş deneyi gerekir',color='#b4c8ce')
fig.savefig(root/'gorsel/flight.png')

