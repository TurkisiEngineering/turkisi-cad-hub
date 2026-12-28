"""KIZILİZ R2 / D26. D20 devrinden sonra bağlı yatay ve düşey noktasal kütle çözümü."""
from pathlib import Path
from math import sin,cos,radians,degrees,atan2,hypot
import json,csv
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
G,GE,C=3.71,9.80665,cos(radians(15))
def clip(q): return min(1,max(0,q))
def S(q):
    u=clip(q)
    return u**3*(10+u*(-15+6*u))
def allow(fold,tension,wleft,wright,radar,vel,valid):
    return fold>=1 and tension<.15 and min(wleft,wright)>.25 and 0<=radar<.08 and abs(vel)<.06 and valid
def inlet(density):
    with (ROOT/'sim/entry.csv').open(encoding='utf-8-sig') as f:
        candidates=[d for d in csv.DictReader(f) if float(d['phase'])==3 and float(d['D_m'])==20 and float(d['AGL_m'])==1400 and abs(float(d['rho0_kg_m3'])-density)<1e-10]
    assert len(candidates)==1
    return float(candidates[0]['down_m_s']),float(candidates[0]['u_m_s'])
def brake(t,u,T):
    b=clip(t/T)
    integral=b-b**4*(2.5-3*b+b*b)
    return u*T*(integral-.5),u*(1-S(b)),-30*u*b*b*(1-b)**2/T
def run(v0,u0,m=831.41,dry=590.37,prop=340.,isp=210.,sway=.05,share=.483,dt=.01,brake_time=20.):
    H=1400.; start=18.6; v=.75; pay=6.; stop=.20
    acc=(v0*v0-v*v)/(2*(H-start))
    end=(v0-v)/acc
    assert brake_time<end
    slow=end+(start-7-1.5)/v
    ramp=2.5; touchdown=slow+ramp+(1.5-ramp*(v+stop)/2)/stop
    rows=[];events=dict(brake=0,payout=end,extended=end+pay,touch=touchdown,horizontal_stop=brake_time)
    angle=rate=x=vx=vz=energy=0.
    cut=None;hold=0;initial=prop
    for i in range(int(120/dt)):
        t=i*dt; u=clip((t-end)/pay)
        ext=7*S(u); ed=7/pay*30*u*u*(1-u)**2; edd=7/pay**2*60*u*(1-u)*(1-2*u)
        deploy=S((t-end-.25)/4.5)
        theta=ax=a=0.; br=t-touchdown
        if t<end:
            z=H-v0*t+acc*t*t/2; h=z; vz=-v0+acc*t
            a=acc; phase='brake'
            x,vx,ax=brake(t,u0,brake_time)
            theta=degrees(atan2(ax,G+a))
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
        # Düşey askı kuvveti, rijit devrede aracın taşıyıcıya düşey yükü.
        tension=m*(G+a-edd) if t<touchdown else 0.
        if end<=t<touchdown:
            length=.65+ext
            disturbance=sway*sin((t-end)*3) if 0<t-end<2 else 0
            rate+=dt*(-(2*ed/length+.08)*rate-(G+a)*sin(angle)/length-disturbance/length)
            angle+=dt*rate
            energy+=dt*tension*ed
        if cut is None:
            w=(1-clip(tension/(m*G)))/2
            ok=allow(deploy,tension/(m*G),w,w,z,vz,br>=0)
            hold=hold+1 if ok else 0
            if (hold-1)*dt>=.45-1e-10:
                cut=t; events.update(release=cut,tilt=cut+1.3)
        stage_mass=dry+prop
        fx=(stage_mass+(m if t<end else 0))*ax
        fz=stage_mass*(G+a)+tension
        thrust=hypot(fx,fz)/(n*C)
        assert abs(n*C*thrust*sin(radians(theta))-fx)<1e-8
        assert abs(n*C*thrust*cos(radians(theta))-fz)<1e-8
        flow=n*thrust/(GE*isp)
        rows.append(dict(t=t,z=z,stage=h,engines=n,thrust=thrust,dx=x,deploy=deploy,pitch=theta,
                         phase=phase,payout=ext,fuel=prop,vz_stage=vz,vz_rover=(vz-ed if br<0 else 0.),
                         cable_N=tension*share if t>=end else 0.,swing_deg=degrees(angle) if br<0 else 0.,
                         vx=vx,ax=ax,az=a,Fx_N=fx,Fz_N=fz,flow_kg_s=flow))
        if x>=300: break
        prop-=flow*dt
        if cut is not None:
            x+=vx*dt+ax*dt*dt/2; vx+=ax*dt
            h+=vz*dt+a*dt*dt/2; vz+=a*dt
    assert x>=300 and cut>touchdown and 0<prop<initial and min(r['z'] for r in rows)>=-1e-6
    summary=dict(fuel_used=initial-prop,at_touch=initial-next(r['fuel'] for r in rows if r['t']>=touchdown),
        fuel_left=prop,min_N=min(r['thrust'] for r in rows),max_N=max(r['thrust'] for r in rows),
        bridle_peak=max(r['cable_N'] for r in rows),work_kJ=energy/1000.,
        sway=max(abs(r['swing_deg']) for r in rows),time_to_300=t,max_x=x,final_h=h,cut_delay=cut-touchdown,
        initial_vx=u0,initial_down=v0,initial_dx=rows[0]['dx'],min_pitch=min(r['pitch'] for r in rows),
        peak_brake_N=-min(r['Fx_N'] for r in rows),peak_ax=-min(r['ax'] for r in rows))
    return rows,events,summary

def rounded(row):
    return {k:round(v,6) if isinstance(v,float) else v for k,v in row.items()}

if __name__=='__main__':
    v0,u0=inlet(.016)
    assert abs(v0-87.43)<.01 and abs(u0-6.69)<.01
    rows,events,s=run(v0,u0)
    _,_,reference=run(v0,0.)
    _,_,light=run(*inlet(.012))
    _,_,fine=run(v0,u0,dt=.005)
    for a in [s,reference,fine,light]:
        assert 400<=a['min_N'] and a['max_N']<=3000
    assert abs(fine['fuel_used']-s['fuel_used'])<.12
    # İtki kayıtlarından serbest yatay tümleme. Düşey askı açılmadan sıfır hız testi.
    xa=s['initial_dx'];va=u0
    for r in rows:
        if r['phase']!='brake':break
        a=r['Fx_N']/(r['fuel']+831.41+590.37)
        xa+=.01*va+.00005*a;va+=.01*a
    assert abs(xa)<.04 and abs(va)<1e-6
    assert all(abs(r['vx'])+abs(r['dx'])<1e-9 for r in rows if events['horizontal_stop']<=r['t']<=events['release'])
    with (ROOT/'sim/descent.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader();w.writerows(map(rounded,rows))
    frames=rows[::4]
    if frames[-1]!=rows[-1]: frames.append(rows[-1])
    (ROOT/'sim/descent.json').write_text(json.dumps(dict(events=rounded(events),nominal=rounded(s),
        stress=rounded(light),frames=[rounded(r) for r in frames]),separators=(',',':')),encoding='utf-8')
    print(rounded(events),rounded(s),rounded(light),flush=True)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    blue='#79decf';orange='#ff8654';white='#f4f3ef';bg='#101a22'
    plt.rcParams.update({'axes.facecolor':bg,'figure.facecolor':bg,'axes.edgecolor':'#41505d','text.color':white,
    'xtick.color':'#b8ced5','ytick.color':'#b8ced5','font.size':11,'axes.labelcolor':'#cad7dc'})
    fig,axes=plt.subplots(2,2,figsize=(16,9))
    fig.subplots_adjust(top=.82,bottom=.10,left=.08,right=.95,hspace=.53,wspace=.21)
    fig.text(.075,.935,'TÜRKİŞİ ENGINEERING     /     KIZILİZ                                  R2     /     D26',color=orange,weight='bold')
    fig.text(.075,.866,'İki eksende frenleme ve yüzeye devir',fontsize=25,weight='bold')
    def col(k):return np.array([r[k] for r in rows])
    t=col('t')
    for ax,title in zip(axes.flat,['Yatay hareket  /  m','Frenleme eğimi  /  °','Motor başına itki  /  N','Kalan yakıt  /  kg']):
        ax.set_title(title,loc='left',fontsize=14,pad=12)
        ax.grid(alpha=.16); ax.spines[['right','top']].set_visible(False)
        ax.set_xlabel('Zaman  /  s')
    a,b,c,d=axes.flat
    a.plot(t,col('dx'),color=blue,lw=2);a.set_xlim(0,31);a.set_ylim(-70,6)
    b.plot(t,col('pitch'),color=orange,lw=2);b.set_xlim(0,31);b.set_ylim(-6,1)
    for ax in [a,b]:ax.axvline(20,color=white,ls=':',label='Yatay hız sıfır');ax.legend(loc='lower right')
    c.plot(t,col('thrust'),color=orange,lw=2);c.set_ylim(0,2100)
    c.axvline(events['payout'],color=blue,ls='--',label='8 → 4 motor');c.legend(loc='lower left')
    d.plot(t,col('fuel'),color=blue,lw=2);d.axvline(events['release'],color=orange,ls='--',label='Kesme');d.legend()
    fig.savefig(ROOT/'gorsel/terminal.png')
    report=f"""# D26 · İki eksenli devir hesabı

**Sonuç.** 20 m kanopi ve 16 g/m³ yüzey yoğunluğu için 1.400 m irtifadaki düşey {v0:.3f} m/s ve yatay {u0:.3f} m/s hızlarını aynı itki vektörü ile frenledik. 831,41 kg araç, 590,37 kg kuru kademe, 340 kg ilk yakıt ve 0,483 arka yük payı kullanıldı. Kütleler modül tahminidir. D20 atmosfer kabulü iniş gününe aittir. Hava aracının 18,5 g/m³ koşulu için ayrı bir uçuş penceresi aranır.

![Fren, itki ve yakıt](../gorsel/terminal.png)

## Model ve sonuçlar

Motorlu fazın ilk 20 saniyesinde yatay hız, başlangıç değerinden sıfıra beşinci derece yumuşak bir geçişle azalır. Konum bu hızın tümlevi, ivme türevidir. Başlangıç ötelemesi {s['initial_dx']:.3f} m, tepe fren ivmesi {s['peak_ax']:.3f} m/s² ve en büyük eğim {s['min_pitch']:.3f}° oldu. Düşey yavaşlama 18,6 m irtifada sonlanır. İlk evrede birleşik kütle ile yatay kuvvet M·aₓ, düşey kuvvet M·(3,71+a_z) hesaplanır. Eğim bu iki bileşenin açısıdır. Motor başı itki bileşke kuvvetin etkin motor sayısına ve 15° sabit dış açının kosinüsüne bölünmesinden gelir. 210 s özgül itki ve 9,80665 m/s² Dünya referansı ile anlık yakıt akışı bulunur.

| Olay veya büyüklük | Sayısal sonuç |
|---|---:|
| Askı açılışı ve sonu | {events['payout']:.3f} / {events['extended']:.3f} s |
| Temas ve kesme | {events['touch']:.3f} / {events['release']:.3f} s |
| Etkin motor başına itki | {s['min_N']:.1f} – {s['max_N']:.1f} N |
| Arka hat tepe yükü | {s['bridle_peak']:.1f} N |
| Temasta kalan yakıt | {340-s['at_touch']:.3f} kg |
| 300 m uzaklaşma sonunda kalan | {s['fuel_left']:.3f} kg |
| Düşey çözümle karşılaştırılan ek sarf | {s['fuel_used']-reference['fuel_used']:.3f} kg |

D22’deki ayrı yatay impuls karşılığı 5,92 kg idi. Burada düşey fren sürerken aynı anda küçük bir yatay bileşen istendiği için ek maliyet düşer. İki hesabın payları üst üste çıkarılmamalıdır. Düşük yoğunlukta 12 g/m³ için ilk yatay hız {light['initial_vx']:.2f} m/s, eğim {light['min_pitch']:.2f}° ve son yakıt {light['fuel_left']:.2f} kg bulundu. Bu durumda yatay hareket alanının ve yönelim yetkisinin yeterli olup olmadığı ayrıca sınanmalıdır.

## Sayısal denetim ve sınırlar

İlk itki aralığında yön ve kuvvet denklemleri her adımda kontrol edildi. 10 ms kayıtların yatay kuvvetinden tekrar tümlemede artık hız {abs(va):.2e} m/s, konum farkı {abs(xa)*1000:.1f} mm bulundu. 5 ms ile 10 ms çözümlerin toplam yakıt farkı {abs(fine['fuel_used']-s['fuel_used']):.4f} kg. Yatay hız ve öteleme, askıdan önce sıfıra iner. Kesme için 100 Hz'de ilk geçerli damgadan itibaren en az 450 ms beklenir. İki yan teker yükleri ideal ve simetrik kabul edildi.

Bu bir ters dinamik senaryodur. Rüzgâr, kapalı çevrim hedefleme, ağırlık merkezi hareketi, motor geçiş süreleri, eğim momentleri, çalkantı, egzoz etkisi, engebe ve arıza durumlarıyla uçuşa uygunluk kanıtlanmadı. Sayısal 400–3.000 N bandı referans performanstır. Donanım ve kalıntı yakıt marjı deneyle belirlenmelidir.

CSV ve JSON içindeki dx, frenlemede rover ile kademenin ortak yatay konumudur. Uzaklaşma sırasında yalnızca kademenin konumu değişir. pitch, +Y etrafında derece olarak aynı kuralı izler. z açık teker referansının düşey ötelemesi, stage ise kademe referansının 2,15 m üzerinden düşey ötelemesidir. JSON olay zamanları tam çözümden gelir. Görsel kareler 25 Hz örnekli, son kayıt 300 m geçişine yuvarlanır.

[Ana seri](../sim/descent.csv) · [Kareler](../sim/descent.json) · [Kaynak](../src/terminal.py) · [D20](entry.md) · [D22](edl_link.md) · [D02](descent_R11.md)
"""
    (ROOT/'rapor/descent.md').write_text(report,'utf-8')
