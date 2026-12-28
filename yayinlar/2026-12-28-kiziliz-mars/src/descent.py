"""KIZILİZ • Boyuna ters dinamik, askı sarkacı, temas mantığı ve serbest uzaklaşma."""
from pathlib import Path
from math import sin,cos,radians,degrees,sqrt
import json,csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
G,GE,C=3.71,9.80665,cos(radians(15))
def clip(q): return min(1,max(0,q))
def S(q):
    u=clip(q)
    return u**3*(10+u*(-15+6*u))
def allow(fold, tension, wleft, wright, radar, vel, valid):
    return fold>=1 and tension<.15 and min(wleft,wright)>.25 and 0<=radar<.08 and abs(vel)<.06 and valid
def run(m=820,dry=510,prop=340,isp=210,sway=.05,share=1/3,delay=0,dt=.01,v0=80):
    H=1400.; start=18.6; v=.75; pay=6.; stop=.20
    acc=(v0*v0-v*v)/(2*(H-start))
    end=(v0-v)/acc
    slow=end+(start-7-1.5)/v
    ramp=2.5; touchdown=slow+ramp+(1.5-ramp*(v+stop)/2)/stop
    rows=[]; events=dict(brake=0,payout=end,extended=end+pay,touch=touchdown)
    angle=rate=x=vx=vz=energy=hold=0.
    cut=None; slack=.02
    for i in range(int(120/dt)):
        t=i*dt; u=clip((t-end)/pay)
        ext=7*S(u); ed=7/pay*30*u*u*(1-u)**2; edd=7/pay**2*60*u*(1-u)*(1-2*u)
        deploy=S((t-end-.25)/4.5)
        theta=0.; ax=0.; a=0.; br=t-touchdown
        if t<end:
            z=H-v0*t+acc*t*t/2; h=z; vz=-v0+acc*t
            a=acc; phase='brake'
        elif t<slow:
            h=start-v*(t-end); vz=-v; z=h-ext; phase='payout' if u<1 else 'lower'
        elif t<slow+ramp:
            b=t-slow
            a=(v-stop)/ramp; vz=-v+a*b; z=1.5-v*b+a*b*b/2; h=z+7; phase='flare'
        elif t<touchdown:
            vz=-stop; z=-br*stop; h=z+7; phase='contact_approach'
        elif cut is None:
            z=0.; phase='verify'
            a=1. if br<.2 else 0.
            b=min(.2,br); vz=-stop+b; h=7-stop*b+b*b/2
        else:
            z=0.; phase='flyaway'
            tau=t-cut
            theta=40*S((tau-1.3)/2.25)
            a=2.4*(1-S((tau-1.4)/1.2))
            ax=(G+a)*sin(radians(theta))/cos(radians(theta))
        n=8 if t<end else 4
        tension=m*(G+a-edd) if t<touchdown else 0.
        if end<=t<touchdown:
            length=.65+ext
            disturbance=sway*sin((t-end)*3) if 0<t-end<2 else 0
            rate+=dt*(-(2*ed/length+.08)*rate-(G+a)*sin(angle)/length-disturbance/length)
            angle+=dt*rate
            energy+=dt*tension*ed
        if cut is None:
            w=(1-clip(tension/(m*G)))/2
            ok=allow(deploy,tension/(m*G),w,w,z,vz,br>=delay)
            # Süre, ilk ve son doğru örneğin zaman damgaları arasındadır.
            hold=hold+1 if ok else 0
            if (hold-1)*dt>=.45-1e-10:
                cut=t; events.update(release=cut,tilt=cut+1.3)
        thrust=((dry+prop)*(G+a)+tension)/(n*C*cos(radians(theta)))
        rows.append(dict(t=t,z=z,stage=h,engines=n,thrust=thrust,dx=x,deploy=deploy,pitch=theta,
                         phase=phase,payout=ext,fuel=prop,vz_stage=vz,vz_rover=(vz-ed if br<0 else 0.),
                         cable_N=tension*share if t>=end else 0.,swing_deg=degrees(angle) if br<0 else 0.))
        if x>=300: break
        prop-=n*thrust*dt/(GE*isp)
        if cut is not None:
            x+=vx*dt+ax*dt*dt/2; vx+=ax*dt
            h+=vz*dt+a*dt*dt/2; vz+=a*dt
    assert x>=300 and cut>touchdown and 0<prop<340 and min(r['z'] for r in rows)>=-1e-6
    summary=dict(fuel_used=340-prop,at_touch=340-next(r['fuel'] for r in rows if r['t']>=touchdown),
        fuel_left=prop,min_N=min(r['thrust'] for r in rows),max_N=max(r['thrust'] for r in rows),
        bridle_peak=max(r['cable_N'] for r in rows),work_kJ=energy/1000.,
        sway=max(abs(r['swing_deg']) for r in rows),time_to_300=t,max_x=x,final_h=h,cut_delay=cut-touchdown)
    return rows,events,summary

rows,events,s=run()
_,_,worst=run(m=902,dry=561,isp=200,sway=.20,share=.50,delay=.75,v0=90)
_,_,fine=run(dt=.005)
for a in [s,worst,fine]:
    assert 400<=a['min_N'] and a['max_N']<=3000
assert not allow(.9,0,.5,.5,0,0,True) and not allow(1,0,.5,0,0,0,True)
assert not allow(1,0,.5,.5,0,0,False) and not allow(1,0,.5,.5,-.1,0,True)
assert not allow(1,.5,.5,.5,0,0,True) and allow(1,0,.5,.5,.04,0,True)
assert abs(fine['fuel_used']-s['fuel_used'])<.12
def rounded(row):return {k:round(v,6) if isinstance(v,float) else v for k,v in row.items()}
with (ROOT/'sim/descent_R11.csv').open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0])); writer.writeheader()
    writer.writerows(map(rounded,rows))
frames=rows[::4]
if frames[-1]!=rows[-1]: frames.append(rows[-1])
(ROOT/'sim/descent_R11.json').write_text(json.dumps(dict(events=rounded(events),nominal=rounded(s),
    stress=rounded(worst),frames=[rounded(r) for r in frames]),separators=(',',':')),encoding='utf-8')
print(events,s,worst)

blue='#79decf'; orange='#ff8654'; white='#f4f3ef'; bg='#101a22'
plt.rcParams.update({'axes.facecolor':bg,'figure.facecolor':bg,'axes.edgecolor':'#41505d','text.color':white,
'xtick.color':'#b8ced5','ytick.color':'#b8ced5','font.size':11,'axes.labelcolor':'#cad7dc'})
fig,axes=plt.subplots(2,2,figsize=(16,9))
fig.subplots_adjust(top=.82,bottom=.10,left=.08,right=.95,hspace=.53,wspace=.21)
fig.text(.075,.935,'TÜRKİŞİ ENGINEERING     /     KIZILİZ                                        GÖREV DİNAMİĞİ   02',color=orange,weight='bold')
fig.text(.075,.866,'Yüzeye temas ve askının boşalması',fontsize=25,weight='bold')
def col(k):return np.array([r[k] for r in rows])
t=col('t')
for ax,title in zip(axes.flat,['Motor başına itki  /  N','Açık teker ve platform referansı  /  m','Tek halat yükü  /  N','Platformun uzaklaşması  /  m']):
    ax.set_title(title,loc='left',fontsize=14,pad=12)
    ax.grid(alpha=.16); ax.spines[['right','top']].set_visible(False)
    ax.set_xlabel('Zaman  /  s')
a,b,c,d=axes.flat
a.plot(t,col('thrust'),color=orange,lw=2); a.axhline(400,color=white,ls=':',label='Alt sınır 400 N'); a.set_ylim(0,1900)
a.axvline(events['payout'],color=blue,ls='--',label='8 → 4 motor')
b.plot(t,col('stage')+2.15,label='Platform (+2,15 m)',color=orange,lw=2)
b.plot(t,col('z'),label='Teker',color=blue,lw=2)
b.set_xlim(events['payout']-.05,events['release']+1); b.set_ylim(-.6,23)
c.plot(t,col('cable_N'),color=blue,lw=2,label='Eşit paylaşım'); c.axvline(events['touch'],color=orange,ls='--',label='Temas')
c.set_xlim(events['payout']-.5,events['release']+1)
mask=t>=events['release']; d.plot(col('dx')[mask],2.15+col('stage')[mask],color=orange,lw=2,label='İrtifa')
d.set_xlabel('Yatay uzaklık  /  m')
for ax in axes.flat: ax.legend(frameon=False,fontsize=10)
fig.savefig(ROOT/'gorsel/descent.png',dpi=105)

def reportrow(label,a):
    return f"| {label} | {a['at_touch']:.1f} | {a['fuel_used']:.1f} | {a['fuel_left']:.1f} | {a['min_N']:.0f}–{a['max_N']:.0f} | {a['bridle_peak']:.0f} | {a['sway']:.2f} |"
text=f"""# Sky Crane • motorlu iniş ve ayrılma

**Ön sonuç.** Düz yüzeydeki ters dinamik modelde sekiz motorla fren, dört motorla askı ve uzaklaşma, nominal ve birleşik olumsuz örnekte motor başına 400–3.000 N referans bandına sığdı. Motor kısma oranı, itki süresi, uçuş kontrolü ve sıcak çalışma yeterliliği bu hesapla kanıtlanmaz.

![İniş profili](../gorsel/descent.png)

## Yük ve itki

Başlangıçta 820 kg araç, 510 kg kuru kademe, 340 kg yakıt vardır. Kapsül ayrımı öncesindeki sarf dahil edilmedi. Yüzeyden 1.400 m ve 80 m/s düşey hız başlangıç koşullarıdır. [R03, JPL görev dosyası](https://www.jpl.nasa.gov/news/press_kits/MSLLaunch.pdf#page=31) ve [MSL tasarım verisi](https://ntrs.nasa.gov/api/citations/20090007730/downloads/20090007730.pdf#page=7) referans alındı. 15° dışa eğim ve 210 s sabit özgül itki kendi varsayımlarımızdır. Düşey hareket yukarı pozitif. Platformun istenen ivmesi a, askı boyu değişimi ℓ, kademenin kuru ve yakıt toplamı M iken askıdaki düşey yük P = m(g + a − ℓ″), motor başına itki T = [M(g + a) + P] / [n cos(15°) cos(θ)]. Rijit durumda P aynı yük yolunu temsil eder. Temasta P sıfıra iner. Sarf hızı nT/(9,80665 Isp). Mars'ta g = 3,71 m/s². Aerodinamik sürükleme ve yatay düzeltmelerin inişteki sarfı dışarıda.

| Durum | Temasa dek kg | 300 m’ye dek kg | Kalan kg | Tek motor N | Halat tepe N | Salınım ° |
|---|---:|---:|---:|---:|---:|---:|
{reportrow("Nominal",s)}
{reportrow("Birleşik yük",worst)}

Birleşik durumda kuru kütleler %10 arttı, hız 90 m/s, özgül itki 200 s, bir askının payı %50, temas verisi gecikmesi 0,75 s oldu. Açılmanın ilk iki saniyesinde 3 rad/s sinüzoidal yanal ivme genliği 0,05 yerine 0,20 m/s². L = 0,65 + ℓ için tek düzlem yaklaşımı φ″ + (2L′/L + 0,08)φ′ + (g + a)sinφ/L = −aᵧ/L. Bu, yanal açıklık ve karmaşık üçlü askı burulması için ön elemedir. Merkez kaçıklığı ölçülerek üç gerçek halat kuvveti ayrıca çözülmelidir.

## Uçuş olayları

1. Sabit ivmeli fren {events['payout']:.2f} s sürer. Açık teker referansı 18,6 m ve hız 0,75 m/s iken dört motor kapanır. Ani itki geçişi varsayıldı. Eşit itki korunurken dört motorun erken kapanmasıyla oluşabilecek 0,2 s yarım itki aralığı, sabit hız rejiminde yaklaşık 0,37 m/s ilave aşağı hız demektir. Motorların bindirmeli geçişi tezgâhta doğrulanmalıdır.
2. Altı saniyede 7 m ilave askı açılır. Normalize zaman u için ℓ = 7(10u³ − 15u⁴ + 6u⁵). Askı açılma işi ∫P dℓ = {s['work_kJ']:.1f} kJ. [R04 fren çalışması](https://ntrs.nasa.gov/api/citations/20130008824/downloads/20130008824.pdf#page=267) ile aynı mertebededir. Üç mekanik halattan ayrı elektrik hattı vardır. Süspansiyon bu aralıkta 4,5 s içinde açılır. Teker açıklığı, gövde kütle kayması ve kilit darbeleri yaklaşım modelinde ayrıca çözülmedi.
3. Son 1,5 m'de hız 0,20 m/s’ye iner. {events['touch']:.2f} s’de teker temasıyla araçta 16,4 J düşey kinetik enerji bulunur. Örnek 20 mm durma mesafesinde ortalama toplam yüzey reaksiyonu yaklaşık 3,86 kN olur. Gerçek darbe tepesi için sönüm ve teker testi gerekir. Kademe 0,2 s boyunca 1 m/s² net yukarı ivmeyle durur, 20 mm askı boşluğu oluşur.
4. [R28’in erken temas dersi](https://llis.nasa.gov/lesson/938) gereği açılma bitmiş, iki yanın her biri araç ağırlığının %25’inden fazla yük almış, askı yükü %15 altına inmiş, geçerli bağımsız yüzey uzaklığı 0–80 mm ve kademe hızı 0,06 m/s altında olmalıdır. 0,45 s sürekli doğrulama sonrası {events['release']:.2f} s’de kesme varsayılır. Birleşik durumda gecikme {worst['cut_delay']:.2f} s. Yan yükler simetrik ideal sensörlerden gelir. Yanlış açılma sinyali, tek yan, veri geçersizliği, negatif radar ve yüklü halat için mantık denemeleri geçti. Sahada radar, yük ve yönelim hataları birbirinden bağımsız olmayabilir.
5. Kesim onayı sonrası önce dikey çıkış, 1,3 s sonra 40° eğime geçiş gelir. {s['time_to_300']:.2f} s’de yatay 300 m eşiğinde hareket durumu kaydedilir. İrtifa {s['final_h']+2.15:.1f} m. Bu noktadan sonraki uzak bölgeye düşüş modellenmedi. [MSL uzaklaşma hedefi](https://ntrs.nasa.gov/api/citations/20070016022/downloads/20070016022.pdf#page=8) ile son konum kabulü farklıdır.

## Sayısal ve fiziksel doğrulama

Hız ve konum ilk bölümlerde analitik, yakıt ve salınım adım hesabıyla, uzaklaşma ise ivme integraliyle bulunur. 10 ms adımı 5 ms’ye indirmek toplam sarfı {abs(s['fuel_used']-fine['fuel_used']):.3f} kg değiştirdi. 100 Hz CSV ve 25 Hz JSON kaydında z açık teker referansını, stage ilk montaja göre kademe ofsetini, dx ayrılma sonrası ilerlemeyi metre ile verir. Yükselme sırasında halat bağlantısı yoktur. Pitch +Y çevresinde derece, thrust etkin motor başına N’dur.

Bu bir komut profili uygulanabilirlik incelemesidir. Uçuş bilgisayarı kapalı çevrim sınaması, motor geçiş tepkisi, 6 serbestlik dereceli rüzgâr ve yakıt çalkantısı modeli, egzozun toz kaldırması, eğimli tek teker teması, kesici arızası ve kademenin son çarpma bölgesi açık kalır. Dünya kulesinde araç ve kademe ağırlıkları ayrı dengelenerek gerçek kütle ve atalet korunmalıdır.
"""
(ROOT/'rapor/descent_R11.md').write_text(text,encoding='utf-8')
