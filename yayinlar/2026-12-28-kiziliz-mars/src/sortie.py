"""D25 · R2 koşullu 44 s sorti. D12 gövde yönleri, D23 rotor ve atalet modeli."""
from pathlib import Path
import csv,json
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
m,g,rho,rpm,ramp=2.24216,3.71,.0185,2600.,10.
om=rpm*np.pi/30
area=np.pi*.64**2
data=[(40,108,51,17),(108,223,84,15),(223,400,92,12),(400,556,76,10),(556,640,55,8)]
r,c,b,dr=np.array([(l+(h-l)*(k+.5)/40,ch,beta,(h-l)/40) for l,h,ch,beta in data for k in range(40)]).T
r,c,dr=r*.001,c*.001,dr*.001
J=.189*np.sum(c*dr*r*r)/np.sum(c*dr)
def aero(T,q,vz=0.):
    v=om*r
    w=vz/2+np.sqrt((vz/2)**2+T/(2*rho*area))
    phi=np.arctan2(w,v)
    cl=np.clip(5.1*(np.radians(b+2+q)-phi),-.9,.9)
    cd=.045+.05*cl**2
    f=2*rho*(v*v+w*w)*dr*c
    return (f*(cl*np.cos(phi)-cd*np.sin(phi))).sum(),1.14*(v*f*(cl*np.sin(phi)+cd*np.cos(phi))).sum()
def solve(T,vz):
    q=brentq(lambda q:aero(T,q,vz)[0]-T,-6,8)
    return q,aero(T,q,vz)[1]
def smooth(s):
    x=np.clip(s,0,1)
    return x**3*(10-15*x+6*x*x)
t=np.arange(1101)/25
air=(t>=10)&(t<=40)
u=t[air]-10
a=2*np.pi*smooth((u-8)/10)
xyz=np.zeros((len(t),3))
xyz[air]=np.stack([-4*np.sin(a)/9,6*(1-np.cos(a))/9,4.2*(smooth(u/8)-smooth((u-20)/10))],axis=1)
v=np.gradient(xyz[air],.04,axis=0)
th=m*(np.gradient(v,.04,axis=0)+[0,0,g])+.5*rho*.075*np.linalg.norm(v,axis=1)[:,None]*v
T=np.linalg.norm(th,axis=1)
N=(th/T[:,None]).T
nx,ny,nz=N
yaw=np.pi*(smooth((t-10)/8)-2*smooth((t-18)/10))
y=yaw[air]
pitch=np.zeros_like(t); roll=pitch.copy()
pitch[air]=np.arctan2(nx*np.cos(y)+ny*np.sin(y),nz)
roll[air]=np.arcsin(nx*np.sin(y)-ny*np.cos(y))
q0,shaft0=solve(m*g,0)
q=np.full_like(t,q0);shaft=np.full_like(t,shaft0)
q[air],shaft[air]=np.array([solve(Ti,vi) for Ti,vi in zip(T,v[:,2])]).T
s=np.clip(t/ramp,0,1)
f=smooth(s)-smooth((t-40)/4)
p_rot=J*om**2*f*30*s*s*(1-s)**2/ramp
power=(shaft*f**3+p_rot)/.86+25
E=cumulative_trapezoid(power,t,initial=0)/3600
thrust=np.where(air,m*g,m*g*f*f)
thrust[air]=T
tmax=brentq(lambda z:aero(z,3.)[0]-z,0,30)
hmargin=100*(tmax/(m*g)-1)
fmargin=100*(tmax/T.max()-1)
tilt=np.degrees(np.arccos(nz.clip(-1,1)))
# D19 plate law for pure collective. These values are not cyclic commands.
lift=8*np.sin(np.radians(q))
keys='t x y z rpm yaw pitch roll collective_deg power_W'.split()
mat=np.c_[t,xyz,rpm*f,np.degrees(np.stack([yaw,pitch,roll],axis=1)),q,power]
frames=[dict(zip(keys,row.tolist())) for row in mat.round(8)]
ref=next(x for x in csv.DictReader((root/'sim/r2sortie.csv').open(encoding='utf-8-sig')) if x['rho_gm3']=='18.5' and x['ramp_s']=='10' and x['loop_s']=='10' and x['blade_kg']=='0.189')
assert len(frames)==1101 and np.allclose(xyz[[0,-1]],0) and np.isfinite(mat).all()
assert abs(float(ref['energy_Wh'])-E[-1])<.001 and abs(float(ref['peak_W'])-power.max())<.1
assert power.max()<530 and 1.25*E[-1]<5.14 and min(hmargin,fmargin)>20 and max(abs(q))<3 and max(abs(lift))<.8
assert max(abs(aero(Ti,qi,wi)[0]-Ti) for Ti,qi,wi in zip(T,q[air],v[:,2]))<1e-9
assert np.max(abs(np.cos(pitch[air])*np.cos(roll[air])-nz))<1e-9
(root/'sim/flight.json').write_text(json.dumps({'frames':frames},separators=(',',':')),'utf-8')
with (root/'sim/flight.csv').open('w',encoding='utf-8-sig',newline='') as fh:
    writer=csv.writer(fh);writer.writerow(keys+['T_N','E_Wh','lower_z_mm','upper_z_mm'])
    writer.writerows(np.c_[mat,thrust,E,lift,lift].round(8))
print('D25',q0,q.min(),q.max(),max(abs(lift)),max(tilt),hmargin,fmargin,power.max(),E[-1],1.25*E[-1],flush=True)
bg='#101b24';fg='#eaf0f0';dim='#a2b8c4';orange='#ff8453';teal='#7fe1d3'
plt.rcParams.update({'font.family':'Segoe UI','text.color':fg,'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':dim,'axes.edgecolor':'#324654','figure.facecolor':bg,'axes.facecolor':bg,'font.size':12})
fig,axs=plt.subplots(2,2,figsize=(15.5,8.6),dpi=110)
fig.subplots_adjust(top=.83,bottom=.13,hspace=.54,wspace=.21,left=.08,right=.95)
fig.text(.08,.933,'TÜRKİŞİ ENGINEERING     /     KIZILİZ  R2     /     D25',color=orange,weight='bold')
fig.text(.08,.875,'Öncü   •   44 saniyelik kısa uçuş deneyi',size=22,weight='bold')
fig.text(.95,.885,'18,5 g/m³    •    2,242 kg    •    2.600 dev/dak',ha='right',size=14)
for ax,(arr,title,col) in zip(axs.flat,[(xyz[:,2],'Ayak yüksekliği  /  m',teal),(q,'Kolektif hatve  /  °',orange),(power,'Elektrik gücü  /  W',orange),(E*1.25,'Dönüş payı dahil enerji  /  Wh',teal)]):
    ax.plot(t,arr,c=col,lw=2.7)
    ax.axvspan(18,28,alpha=.09,color=teal)
    ax.set_xlim(0,44);ax.set_xticks([0,10,18,28,30,40,44]);ax.set_title(title,loc='left',pad=9)
    ax.grid(alpha=.11);ax.set_xlabel('Zaman  /  s')
for ax,lim,txt in [(axs[1,0],530,'530 W'),(axs[1,1],5.14,'5,14 Wh')]:
    ax.set_ylim(0,lim*1.12);ax.axhline(lim,ls='--',color=fg,lw=1)
    ax.text(1,lim*1.015,txt,size=10)
fig.text(.08,.034,'Turkuaz alan yatay keşif evresini gösterir. Ters dinamik ve yaklaşık pala poları kullanıldı. Fiziksel uçuş izni kapalı.',color=dim)
fig.savefig(root/'gorsel/sortie.png')
def tr(x,d=3):return f'{x:.{d}f}'.replace('.',',')
report=f"""# D25 · Öncü R2 kısa uçuş çözümü

**Sonuç.** Sayısal kısa tur, hedef sınırlar içinde kaldı. İniş sonrası serbest uçuş kararı için gerçek rotor deneyi ve kumanda doğrulaması gerekir. 2,24216 kg, 189 g pala takımı dahil bir hesap girdisidir. Kütle ölçülmedi. D23 ile aynı 18,5 g/m³ yoğunlukta devirlenme 8 saniyeden 10 saniyeye uzatıldı.

![R2 kısa tur](../gorsel/sortie.png)

## Hareket ve güç

| Evre | Süre aralığı | Durum |
|---|---|---|
| Devirlenme | 0–10 s | Zeminde, 0–2.600 dev/dak |
| Yükseliş | 10–18 s | Ayak düzlemi 4,2 m’ye çıkar |
| Keşif | 18–28 s | Yanal en uzak nokta 1,333 m. X yarıçapı 0,444 m |
| Sabit konum | 28–30 s | Başlangıç noktasının üstü |
| İniş | 30–40 s | Düz zemine dik iniş |
| Yavaşlama | 40–44 s | Zeminde, geri kazanım yok |

D23’ün 200 radyal örnekli dört pala modeli kullanıldı. T = ‖m(a + g ez) + ρ CdA ‖v‖ v / 2‖. Her havadaki örnekte düşey hıza göre indüklenmiş akışla kolektif hatve sayısal olarak çözüldü. İki rotorun toplam pala ataleti {tr(J,5)} kg·m². Devirlenmede şaft gücüne Jωω′ eklendi. Profil gücü devir oranının küpüyle ölçeklendi. Elektrik verimi %86, aviyonik yükü 25 W. Dururken askı hatvesi hazır bekletiliyor. Zemindeki kuvvet, askı kuvvetinin devir oranının karesiyle ölçeklenmiş temsili değeridir.

| Ölçüt | Hesap | Ön eleme |
|---|---|---|
| Tepe elektrik gücü | {tr(max(power),1)} W | 530 W |
| Enerji | {tr(E[-1])} Wh | %25 dönüş payıyla {tr(E[-1]*1.25)} / 5,14 Wh |
| Statik +3° itkisinin askı ve en yüksek talebe göre payı | %{tr(hmargin,2)} ve %{tr(fmargin,2)} | %20 hedefi. Düşey hızla değişen pay için [D30](reconcile.md) |
| Askı kolektifi | {tr(q0)}° | Sıfır çevrimsel komut |
| Kolektif aralık | {tr(q.min())}° … {tr(q.max())}° | ±3° |
| En yüksek saf kolektif tabla hareketi | {tr(abs(lift).max())} mm | ±0,8 mm mekanik varsayım |

D12 eksenleriyle Rz(yaw) Ry(pitch) Rx(roll) kullanılır. Eğimin en büyük değeri {tr(tilt.max(),2)}°. Bu gövde eğimi, palaya aynı açıda çevrimsel kumanda uygulanacağı anlamına gelmez. R2’de 8 mm hatve kolları birbirinin aynasıdır. Her iki tabla +8 sin θ mm ötelenir. Hatve komutları, rotorlar arası faz ve tork farkı ile yanal kumanda otoritesini kanıtlamaz. Rotorların birbirinin akışını değiştirmesi, servo gücü ve ataletleri, irtifaya göre yoğunluk değişimi, soğuk batarya ve rüzgâr modellenmedi. Yalnız askı ve yörünge kuvvetlerine dayalı ön elemedir.

## Kontrol

25 Hz’de iki uç dahil 1.101 örnek üretildi. Devirlenme ve duruş için D23’teki sık zaman ızgarasına göre enerji farkı {tr(abs(float(ref['energy_Wh'])-E[-1]),6)} Wh, tepe güç farkı {tr(abs(float(ref['peak_W'])-power.max()),4)} W. Düşey yükle açıların tutarlılığı ve pala kök çözümü denetlendi. Düşük basınçta bağlı testte güç ve kuvveti birlikte ölçmek, ardından yanal hareket, rüzgâr ve yönelim kontrolünü sınamak gerekir.

[Uçuş verisi](../sim/flight.csv) · [Kareler](../sim/flight.json) · [Kod](../src/sortie.py) · [D23 taraması](../sim/r2sortie.csv)
"""
(root/'rapor/flight.md').write_text(report,'utf-8')

