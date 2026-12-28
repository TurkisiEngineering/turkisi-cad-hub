"""D11 · KIZILİZ. Ana model kaynakları salt okunur. W, Wh, mm, kg, derece Celsius."""
from pathlib import Path
import json, csv, math
from collections import defaultdict
from importlib import import_module
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from model import Model,ROOT,serial

# Yerleşim bütçesi. Yüzey aracında sistem yedeği ayrıca tutulur.
budget=dict(body=386.05,mobility=158,wheels=120,mast=35,arm=54,drone=21.95,reserve=45)
assert abs(sum(budget.values())-820)<1e-6
rho=dict(alu=2.70,white=2.70,black=2.70,copper=2.70,red=2.70,ti=4.43,
         steel=7.8,niti=6.45,carbon=1.60,wire=4.0,gold=1.42,cyan=2.2,glass=2.5,blue=5.3)
def mass():
    scene=json.loads((ROOT/'cad/scene.json').read_text('utf-8'))
    vol=json.loads((ROOT/'cad/volumes.json').read_text())
    def key(v):return json.dumps(v,sort_keys=True)
    known={key(v):vol[i] for i,v in scene['shapes'].items() if i in vol}
    m=Model()
    for mod in 'body mobility wheels arm mast drone sky'.split():
        m.sys=mod
        import_module(mod).build(m)
    props={}
    for k,s in serial(m.shapes).items():
        if key(s) not in known:
            from kernel import shape,GProp_GProps,BRepGProp
            G=GProp_GProps()
            BRepGProp.VolumeProperties_s(shape(s),G)
            known[key(s)]=G.Mass()
        props[k]=known[key(s)]
    raw=defaultdict(float)
    members=defaultdict(float)
    flying={'UAV'}
    while True:
        children={g for g,j in m.joints.items() if j['parent'] in flying}
        if children<=flying:break
        flying.update(children)
    n_fly=0
    for p in m.parts:
        val=props[p['id']]*rho[p['mat']]*1e-6
        raw[p['sys']]+=val
        members[p['name']]+=val
        if p['group'] in flying:
            assert p['sys']=='drone'
            raw['uav']+=val
            n_fly+=1
    # İkinci kontrol CAD sahnesindeki uçuşa katılmayan iki grubu dışlar.
    parts=[p for p in scene['parts'] if p['sys']=='drone' and p['group'] not in {'SHIELD','BODY'}]
    assert len(parts)==n_fly and {p['group'] for p in parts}==flying
    assert np.isclose(raw['uav'],sum(vol[p['id']]*rho[p['mat']]*1e-6 for p in parts),rtol=1e-9)
    print('kg',dict(raw),flush=True)
    return raw,members,len(flying),n_fly

SOL=24.66
# Her senaryoda ayrı, tam 1479 adımlı sol.
N=1479
dt=SOL/N
cases=[('Başlangıç',0,0,1,25,2,1),('Yıl 5',5,0,1,25,2,1),
       ('Soğuk arıza',5,-25,2,0,1,1),('Koruma',5,-25,2,0,1,0),
       ('Uzun rota',5,0,1,25,2,1.46),('Kısa sürüş',5,0,1,25,2,0.5),
       ('Isıl yedek',5,-25,1.3,0,1,0)]
def thermal(name,years,cold,bridge,recovery,packs,drive):
    source=110*.97**years*.90
    cap=28*43*packs*(1 if years==0 else .8)
    bat=cap*.75;Tb=9.;Te=10.;rows=[]
    for sol in range(3):
        for i in range(N):
            h=i*dt
            env=-56+cold+41*math.cos((h-14)*math.tau/SOL)
            # Yükler baradaki elektrik gücü. Gece radyatör by-pass.
            tasks=[(8,0.5,100),(9,1.2*drive,300),(11,.5,85),(12,1,210),
                   (13.2,.75,40),(14,.2,85)]
            active=sum(w for start,t,w in tasks if start<=h<start+t) if drive else 0.
            radio=60*int(7<h<=7+8/60 or 17<h<=17+8/60)
            heat=min(95,max(0,(8-Tb)*22))
            qrec=min(recovery,max(0,(12-Te)*5))
            rad=max(0,min(1.5,.2*(Te-20)))
            transfer=.60*(Te-Tb)
            load=(36 if drive else 21)+radio+active+heat
            qbox=12+.10*(active+radio)+qrec-transfer-(bridge*.32+rad)*(Te-env)
            qbat=heat+transfer-.28*bridge*(Tb-env)
            Tb+=qbat*dt*3600/28000
            Te+=qbox*dt*3600/64000
            delta=source-load
            pot=delta*.93 if delta>0 and 0<=Tb<=25 else min(0,delta)/.92
            # Sanal açık çevrim talebi. Negatif bakiye karşılanmayan enerjidir.
            bat=min(.95*cap,bat+pot*dt)
            rows.append([name,sol+1,round(h,6),env,Tb,Te,load,heat,source,
                         bat,bat/cap*100,pot,max(0,-pot)/(24*packs)])
    a=np.asarray([r[1:] for r in rows],float)
    b=a[-N:]
    print(name,'Wh,ısıtıcı,marj,tepe,akım,SoC min,Tb min,max,Te min,max',
          *np.round([b[:,5].sum()*dt,b[:,6].sum()*dt,b[:,10].sum()*dt,
                     a[:,5].max(),a[:,11].max(),a[:,9].min(),
                     a[:,3].min(),a[:,3].max(),a[:,4].min(),a[:,4].max()],2),flush=True)
    return rows,a

def beam(g):
    I=(100*58**3-92*50**3)/12
    L=1610.
    F=820*g/2
    return F*L/4*29/I,F*L**3/(48*69000*I)

def alternative(raw,m):
    # Her çiftte ilk değer hafif seçeneğin, ikincisi nominal seçeneğin katsayısıdır.
    def pair(a,b):return np.array([a,b],float)
    def kg(names):return sum(m[k] for k in names.split('|'))
    def replace(system,blocks):
        left=raw[system]-sum(kg(names) for names,_ in blocks)
        assert left>0
        return left+sum(val for names,val in blocks)
    electronic='Veri dağıtım birimi|Uçuş bilgisayarı|Güç regülatörü'
    eq_v=(m['Veri dağıtım birimi']/4.43+kg('Uçuş bilgisayarı|Güç regülatörü')/2.7)
    panel='Üst tabla ve servis pencereleri|Karın taşıyıcı paneli'
    area=m['Üst tabla ve servis pencereleri']/40.5+m['Karın taşıyıcı paneli']/19.2
    sides='Yan ısıl kalkan|Yan örtü|Uç perde'
    supports='Askı ve kızak dikmesi|Köşe taşıyıcı sütun'
    gen='Radyatör kanadı|Jeneratör arka kapağı|Jeneratör ön flanşı|Jeneratör dış muhafazası|Isı dağıtım diski|Isı yayıcı kenar'
    carriers='Isı yayıcı taban|Sökülebilir servis kaseti|Servis kaseti flanşı'
    body=replace('body',[
        ('Batarya modülü',pair(26.5,30)),(gen,pair(45,45)),(electronic,eq_v*pair(.38,.56)),
        (panel,area*pair(5.3,7.5)),(sides,kg(sides)*pair(.18,.27)),
        (supports,kg(supports)*pair(.24,.38)),(carriers,kg(carriers)*pair(.42,.63))
    ])+pair(55,76)
    tanks='Tank dış ısıl örtüsü|Tank uç koruması|Tank uç kapağı|Çevresel tank bağı'
    trusses='Eğik motor tablası|Yan kiriş|Ön arka travers|Askı ana mesnedi|Arka askı mesnedi|Tank yatağı iç boyuna kiriş'
    flight='İniş bilgisayarı|Radar kaseti|Bağımsız ölçüm birimi'
    engines='Açık çan kademesi|Motor koruması|Motor üst flanşı|İtki ölçüm bileziği'
    sky=replace('sky',[(tanks,pair(47,68)),(trusses,kg(trusses)*pair(.25,.38)),
                      (flight,kg(flight)/2.7*pair(.38,.56)),(engines,8*pair(13,18))])+pair(45,75)
    # Rotorun dört palasının tam planformu iki yüz için kullanılır.
    blade=4*sum(a*b for a,b in [(68,51),(115,84),(177,92),(156,76),(84,55)])*1e-6
    rotor=2*blade*1.6*pair(.20,.30)+pair(.072,.100)
    uav=rotor+pair(.31,.36)+pair(.46,.62)+pair(.28,.37)+pair(.31,.40)+pair(.13,.18)+pair(.14,.20)
    drone=uav+pair(5,7)+pair(9,13)
    cut='Rocker ana gövdesi|Bogie denge kirişi'
    susp=raw['mobility']-kg(cut)*pair(.65,.45)+pair(12,20)
    mast=raw['mast']-m['Ortak optik tabla']*pair(.62,.40)+pair(2,4)
    wheels=raw['wheels']*pair(1.04,1.10)
    arm=pair(54,54)
    rover=body+drone+susp+mast+wheels+arm
    def row(n,p):return f'|{n}|{p[0]:.2f}|{p[1]:.2f}|'
    print('alt',body,sky,uav,rover,flush=True)
    t='\n'.join(row(n,p) for n,p in [('Gövde',body),('Yürüyüş',susp),('Teker',wheels),
            ('Direk',mast),('Kol',arm),('UAV, yalnız uçan kısım',uav),('UAV dahil taşıma grubu',drone),
            ('Yüzey aracı, yedeksiz',rover),('Yüzey aracı, 45 kg payla',rover+45),
            ('İniş kademesi, kuru',sky),('Motorlu iniş başlangıcı, yedeksiz ve 340 kg yakıtla',rover+sky+340)])
    return f"""## İki alternatif donanım kestirimi

Aynı yerleşimde belirli katılar yerine aşağıdaki modülleri koyan iki hesap yapıldı. Kalan kalemler çizili kütleleriyle taşındı. Uçan araç alt satırı toplama ikinci kez eklenmedi. Bunlar dağılımın alt ve üst güven sınırları değildir.

|Kütle • kg|İyimser|Nominal|
|---|---:|---:|
{t}

**Sonuç.** Büyüme payı eklenmeden nominal araç ile 820 kg hedef arasındaki fark {rover[1]-820:+.1f} kg. Kademe ile 510 kg farkı {sky[1]-510:+.1f} kg. 1,95 kg ile uçan alt sistem farkı {uav[1]-1.95:+.2f} kg. CAD üzerinde hafifletme ve modüller ayrı ölçülene kadar D01–03 ve uçuş hesapları hedef kütleye bağlı kalır. Aynı rotor alanında ideal askı gücü nominal kütlede (m/1,95)¹·⁵ = {(uav[1]/1.95)**1.5:.2f} çarpanıyla değişir.

* **Gövde.** [JPL görev dosyası](https://www.jpl.nasa.gov/news/press_kits/mars_2020/download/mars_2020_launch_press_kit.pdf#page=38) iki pakette 26,5 kg ve jeneratörde 45 kg bildirir. Paket için ilk değere nominalde 3,5 kg ekledim. Veri kutuları, bilgisayarlar ve regülatörlerin {eq_v:.1f} L zarfına kabuk ve kartlar için 0,38 / 0,56 kg/L varsaydım. Üst ve alt panelde {area:.2f} m² × 5,3 / 7,5 kg/m² sandviç, yan kapak ve uç perdelerde dolu kesitin %18 / %27’si, dikmelerde içi boş kesitle %24 / %38’i, kaset ve ısı yayıcılarda %42 / %63’ü kaldı. Bilim yükü ve resmedilmemiş termal tesisat için 55 / 76 kg eklendi.
* **Uçan araç.** 4 palanın {blade:.3f} m² tek yüzüne iki tarafta 0,20 / 0,30 mm CFRP, toplam 72 / 100 g kiriş ve çekirdek eklendi. Rotor palaları {rotor[0]*1000:.0f} / {rotor[1]*1000:.0f} g. [NASA batarya çalışmasındaki](https://www.nasa.gov/wp-content/uploads/2024/01/battery-system-design-testing-and-operation-for-the-mars-perseverance-rover-and-ingenuity-helicopter.pdf#page=18) 273 g hücre grubunu ambalajla 310 / 360 g aldım. Tahrik ve rotor kafası 460 / 620, elektronik ve optik 280 / 370, gövde ve ayak 310 / 400, panel 130 / 180, ısı ve kablo 140 / 200 g modül tahminidir. Roverda kalkan 5 / 7 kg ve tutucu, vinç, arayüz 9 / 13 kg. İnce kabuk burkulması, rezonans ve enerji yeterliliği ayrıca sınanmalı.
* **Kademe.** Dolu tank ve uç hacimleri yerine destek bantları dahil 47 / 68 kg kapalı donanım tahsisi, motor ve arayüz için birim başına 13 / 18 kg, çizilmeyen ortak servisler için 45 / 75 kg ayrıldı. Tablayla ana kiriş ve askı mesnetleri cepli kesitte dolu değerin %25 / %38’i, üç tür aviyonik zarf gövdeyle aynı etkin yoğunlukta. Bu sayılar ekipman teklifleriyle sınanacak varsayımlardır.
* **Diğerleri.** Rocker ve bogie kesitinin %35 / %55’i, optik tablanın %38 / %60’ı bırakıldı. Hareket ve direk için sırasıyla 12 / 20 ile 2 / 4 kg eyleyici ve bağlantı eklendi. Teker setine %4 / %10 bağlantı payı geldi. Boş ekipmanlı kol için D03’ün 54 kg tahsisi korundu.
"""

def main():
    raw,m,n_group,n_fly=mass()
    ts=[thermal(*c) for c in cases]
    with (ROOT/'sim/budgets.csv').open('w',encoding='utf-8-sig',newline='') as f:
        out=csv.writer(f)
        out.writerow('case,sol,h,env_C,battery_C,box_C,load_W,heater_W,bus_W,virtual_store_Wh,SOC_pct,net_before_curtail_W,A_per_pack_24V'.split(','))
        for rows,_ in ts:out.writerows(rows)
    colors=['#237c78','#263e56','#bc492f','#855515','#8764a5','#408ed1','#787434']
    fig,ax=plt.subplots(2,2,figsize=(15,8.5),layout='constrained')
    bg='#f5f3eb'
    fig.set_facecolor(bg)
    for axis in ax.ravel():
        axis.set_facecolor(bg);axis.grid(axis='y',alpha=.24)
        axis.spines[['right','top']].set_visible(False)
    for j,(_,a) in enumerate(ts):
        b=a[-N:]
        x=(a[:,0]-1)*SOL+a[:,1]
        ax[1,0].plot(x,a[:,9],color=colors[j],label=cases[j][0],lw=1.6)
        if j in [1,2]:
            ax[1,1].plot(b[:,1],b[:,3],color=colors[j],label='Batarya • '+cases[j][0])
            ax[1,1].plot(b[:,1],b[:,4],color=colors[j],ls='--',label='Aviyonik • '+cases[j][0])
        if j==1:
            ax[0,1].plot(b[:,1],b[:,5],color=colors[1],label='Talep')
            ax[0,1].plot(b[:,1],b[:,7],color=colors[2],label='Üretim sonrası bara')
    ax[1,0].axhline(20,ls=':',color='k')
    ax[1,0].set_ylim(0,102)
    labels=['Gövde','Yürüyüş','Tekerler','Direk','Kol','Drone ve taşıyıcı']
    keys=list(budget)[:-1]
    ix=np.arange(len(keys))
    ax[0,0].barh(ix-.18,[budget[k] for k in keys],.36,label='Tahsis',color=colors[0])
    ax[0,0].barh(ix+.18,[raw[k] for k in keys],.36,label='Dolu zarf eşdeğeri',color=colors[2])
    ax[0,0].set_yticks(ix,labels);ax[0,0].invert_yaxis()
    for a,title,x in zip(ax.ravel(),['Zarf ve bütçe farkı • kg','5. yıl • üçüncü sol • W','Depolama • %  |  20 altı görev kesme','Sıcaklık • üçüncü sol • °C'],['Sistem yedeği 45 kg ayrıca','Yerel saat','Başlangıçtan itibaren saat','Yerel saat']):
        a.set_title(title,loc='left',fontweight='bold',pad=10);a.set_xlabel(x)
        a.legend(frameon=False,fontsize=8,ncol=3 if a is ax[1,0] else 1,loc='lower right' if a is ax[1,0] else 'best')
    fig.suptitle('KIZILİZ    /    Kütle tahsisi ve güç sürekliliği',fontsize=19,fontweight='bold')
    fig.savefig(ROOT/'gorsel/budgets.png',dpi=120)
    plt.close(fig)
    names=labels+['Sky Crane kuru']
    index=keys+['sky']
    total=sum(raw[k] for k in keys)
    table='\n'.join(f'|{n}|{budget.get(k,510):.2f}|{raw[k]:.1f}|{raw[k]-budget.get(k,510):+.1f}|' for n,k in zip(names,index))
    table2=''
    for case,(_,a) in zip(cases,ts):
        b=a[-N:]
        table2+=f'|{case[0]}|{b[:,7].sum()*dt:.0f}|{b[:,5].sum()*dt:.0f}|{b[:,6].sum()*dt:.0f}|{b[:,10].sum()*dt:+.0f}|{a[:,5].max():.0f}|{a[:,11].max():.1f}|{max(0,a[:,9].min()):.1f}|{a[:,3].min():.1f} … {a[:,3].max():.1f}|{a[:,4].min():.1f} … {a[:,4].max():.1f}|\n'
    arm=np.genfromtxt(ROOT/'sim/arm.csv',delimiter=',',skip_header=1)[:,14:17]
    start=arm[0];peak=arm[np.argmax(arm[:,0])]
    folded=start+23/820*np.array([-630,0,-630])
    no_cover=(start*820-7*np.array([0,0,265]))/813
    no_uav=(no_cover*813-1.95*np.array([0,0,460]))/811.05
    f=lambda p:' / '.join(f'{v:.2f}' for v in p)
    report=f"""# D11 · Kütle, yük yolları ve sol boyunca enerji

**Kapsam.** D11, ilk tahsisleri ve üç solluk ısıl hesabı korur. Dolu zarf sütunu, ana montajdaki tüm R2 parçalarıyla yeniden hesaplandı. Güncel uçuş kütleleri ve kabul ölçütleri [D30 incelemesinde](reconcile.md) yer alır.

**Kütle bütçesi henüz kapanmadı.** 820 kg, hareket ve iniş hesaplarında kullanılan tasarım hedefi. Parçaların CAD malzeme etiketleri tüm hacme uygulandığında yüzey aracında {total:.1f} kg eşdeğeri elde ediliyor. {total-820:.1f} kg fark, hem zarf modelleme hem hafifletme işidir. Gerçek kütleyi belirlemek için içi boş ekipman modelleri, tedarikçi verileri ve tartım gerekir. Bu çalışmadaki yük değerleri tahsise bağlıdır.

![Kütle ve güç karşılaştırması](../gorsel/budgets.png)

## Tahsis ve hacim denetimi

|Birim|Tahsis kg|Dolu zarf kg|Fark kg|
|---|---:|---:|---:|
{table}

Altı yüzey alt sistemi 775 kg. Sisteme ayrılan 45 kg büyüme payı ile 820 kg. Gövdede 160 kg kabuk ve taşıyıcılar, 80 kg jeneratör, ısı devresi ve radyatör, 30 kg batarya paketi, 65 kg aviyonik, dağıtım ve haberleşme, 51,05 kg bilim yükü ve altyapısı ayrıldı. Bunlar kütle hedefleri. Drone kaleminde 1,95 kg uçan araç, 7 kg kalkan ve 13 kg tutucu, vinç ve arayüz bulunur. İniş öncesi montaj 820 + 510 + 340 = 1.670 kg. Yakıt yalnız 340 kg kaleminde hesaba katılır.

UAV kökü ve mafsal ağacındaki altları toplam {n_group} grupta {n_fly} katı içeriyor. Uçan parçaların dolu zarf eşdeğeri {format(raw['uav'],'.3f').replace('.',',')} kg. Kalkan ve araç üzerinde kalan bağlantılar bu değere katılmadı. Dolu zarf hesabı yalnızca hacim tutarlılığını denetler.

Hesap her tekrar için CAD katı hacmi ile yoğunluk çarpımını toplar. Varsayılan yoğunluklar kg/L olarak Al 2,70, Ti 4,43, çelik 7,8, NiTi 6,45, CFRP 1,60, poliimid 1,42, cam 2,5, silis 2,2, kablo 4,0 ve hücre 5,3. Renk kodu copper turuncu anodize Al. Ekipmanların gövdeleri dolu prizma veya silindir, örneğin iki batarya zarfı {m['Batarya modülü']:.1f} kg ve iki tankın silindirik ısıl örtü zarfı {m['Tank dış ısıl örtüsü']:.1f} kg çıkıyor. Önce bunların gerçek donanım kütlelerini girin. Dolu üst tabla {m['Üst tabla ve servis pencereleri']:.1f} kg. 15 mm yerine iki 1 mm Al yüz ve 13 mm, 80 kg/m³ çekirdek, kenar dolgusu hariç yaklaşık {m['Üst tabla ve servis pencereleri']*(2*2.7+13*.08)/(15*2.7):.1f} kg verir. Bu değişiklik ancak yüz burkulması, burç çekme ve titreşim deneyiyle kabul edilebilir. Sonraki adım masif rocker gövdelerini ve askı mesnetlerini boşaltmak. Füzyon, kablo ayrıntıları, rezerve edilen ancak çizilmeyen donanım ve gerçek kompozit layup dikkate alınmadı.

{alternative(raw,m)}
## Kütle merkezi

D03 referansı direk dik, kol katlı, yükler yerindeyken CG = (0, 0, 820) mm varsayar. Aşağıdaki değişimler Σmᵢrᵢ / Σmᵢ ile bu kalibrasyona uygulanır. Direğin hareketli 23 kg kısmının dik merkezini (650, 330, 1860) mm, kalkan ve helikopter merkezlerini (0, 0, 265) ve (0, 0, 460) mm aldım. Kalibrasyon gerçek tartımın yerini tutmaz.

|Durum|kg|X / Y / Z mm|
|---|---:|---|
|Direk katlı, tekerler açık|820|{f(folded)}|
|Direk dik, kol kapalı|820|{f(start)}|
|Kol en ileri CG konumunda|820|{f(peak)}|
|Kol yuvada, kalkan ayrıldı|813|{f(no_cover)}|
|Helikopter de ayrıldı|811,05|{f(no_uav)}|

Direk katlıyken D07 arka askı oranı {(760-folded[0])/1610*100:.2f} %. D02 nominal tepe toplamı 3.963 N alınırsa arkada {3963*(760-folded[0])/1610:.0f} N oluşur. Bu, tam merkezli 1.871 N tahminini yükseltir. Kızak 100 mm yukarı giderse en çok 278 kg yürüyüş+teker tahsisiyle Z artışı ≤33,9 mm. Kademe, kuru ve yakıt merkezleri (0,0,2150) ve (0,0,2468) mm varsayılırsa fren başında birleşik Z yaklaşık {(820*folded[2]+510*2150+340*2468)/1670:.0f} mm, 7 m askıda temas öncesi 126,7 kg yakıtla {(820*folded[2]+510*9150+126.7*9468)/(820+510+126.7):.0f} mm. İkinci değer iki ayrı gövdenin bileşkesidir. Yüzeyde devrilme hesabı için araç merkezi kullanılmalı.

## Şasi ve yerçekimi

Üst iki 100 × 58 × 4 mm alüminyum kutu kirişin her biri için 1.610 mm açıklıklı basit mesnet, merkezde 820 g/2 yük ve E = 69 GPa varsayıldı. Düşey boyut 58 mm. I = (100×58³ − 92×50³)/12. Eğilme gerilmesi FLh/(8I), sehim FL³/(48EI). Mars 3,71 m/s² için {beam(3.71)[0]:.1f} MPa ve {beam(3.71)[1]:.2f} mm. Dünya 9,80665 m/s² için {beam(9.80665)[0]:.1f} MPa ve {beam(9.80665)[1]:.2f} mm. D02 toplam 3,86 kN ortalama temas tepkisiyle {beam(3860/820)[0]:.1f} MPa. 1,5 katsayılı Dünya statik deneyi en az {1.5*beam(9.80665)[0]:.1f} MPa izin verilebilir gerilme gerektirir. Gerçek birleşimler, alt kirişlerin katkısı, burulma ve dinamik tepe yükü ile sonuç değişir. Çapraz teker testinde şasiye gerinim ölçer ve deplasman sensörü bağlanmalı.

## Isı ve batarya • üç sol simülasyonu

Bir sol 24,66 saat. Elektrik üretimi 110 W, dağıtım %90, yıllık azalma senaryosu %3. İki 43 Ah, 28 V paket başlangıçta toplam 2.408 Wh. Beşinci yılda %80 kapasite, soğuk arızada ayrıca tek paket. Başlangıç %75, üst sınır %95, görev kesme %20. Şarj %93, deşarj %92 verim, şarj yalnız 0…25 °C. Hücre gerilim eğrisi ve soğuk kapasite kaybı çözülmedi.

Taban 36 W. Yerel saatte 08.00'de 30 dakika 100 W ön ısı, 09.00'da 72 dakika 300 W sürüş, 11.00'de 30 dakika 85 W tarama, 12.00'de 60 dakika 210 W bilim, 13.12'de 45 dakika 40 W araç altı destek, 14.00'te 12 dakika 85 W görüntüleme eklenir. UHF 07.00 ve 17.00'de 8'er dakika 60 W. Uzun rotada sürüş süresi %46 artar. Koruma kipinde taban 21 W ve yalnız haberleşme, ısıtma aktiftir.

İki ısıl düğüm 28 ve 64 kJ/K. Batarya ve aviyonik dış iletkenlikleri 0,28 ve 0,32 W/K, aralarında 0,6 W/K. Kutuda 12 W temel ısı ve ek yüklerin %10'u kalır. Çevre −56 ± 41 °C sinüs, tepe 14.00. Aviyonik 12 °C altında MMRTG atık ısısından en çok 25 W alır, 20 °C üstünde radyatör en çok 1,5 W/K ekler. Batarya 8 °C altında 95 W ile sınırlı oransal ısıtıcı kullanır. Başlangıç 9 ve 10 °C. Soğuk ve koruma örneklerinde çevre 25 K daha soğuk, dış iletkenlik iki kat ve ısı geri kazanımı sıfır. Enerji dengesi yaklaşık 60 s ileri Euler adımıyla çözülür.

|Senaryo|Bara Wh|Yük Wh|Isıtıcı Wh|Net Wh|Tepe W|A/paket|En düşük %|Batarya °C|Aviyonik °C|
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
{table2}
Enerjiler üçüncü sol, uç değerler üç sol boyunca. Net, depolama kayıpları sonrasında üst sınırda kısılmadan önceki denge. Akım 24 V altında eşit paylaşımlı talep. Negatif net uzun görevde sürdürülemez. %20 altı plan kabul edilmez. CSV’de sıfır altı sanal bakiye talebin karşılanamadığını gösterir. Isıl eğriler kesme eşiğinden sonra harici besleme varsa geçerlidir. Körlemesine görev sürdürmek yerine bir sonraki sol için enerji tahmini, düşük kapasitede sürüş iptali, yedek paket ve ısı köprüsü onarımı tasarım kapısıdır.

**Revize operasyon.** Beşinci yılın standart planındaki marj 2 Wh/sol altında kalıyor. O nedenle günlük sürüşe 36 dakika tavan öneriyorum. Üçüncü solda depolama kayıpları sonrası ek pay {ts[5][1][-N:,10].sum()*dt:.0f} Wh. Köprü iletkenliğinin iki katına çıktığı arızada yalnız yük kesmek yetersiz. Önceden yerleştirilecek ayrık ısı köprüleri ve yalıtım ile arıza anı toplam dış iletkenliğini nominalin 1,3 katında sınırlayan yedek tasarımda, tek paket ve ısı geri kazanımı kaybıyla koruma kipi {ts[6][1][-N:,10].sum()*dt:+.0f} Wh/sol veriyor. Kabul için termal odada bu sınır ve en düşük aviyonik sıcaklığı doğrulanmalı. İki tasarım da henüz denenmedi.

## Veri ve dayanıklılık

İki 480 s röle penceresi × 1 Mbit/s × %70 / 8 = 84 MB/sol. Örnek kota sağlık 4, rota 12, bilim 46, uçuş 18 MB. 4 MB yedek kalır. Bir pencere kaybı 38 MB birikim yaratır. Sağlık ve özetler öne alınır, ham bilim kayıtları tutulur. Bağımsız olay belleği, tek bit düzeltme, yedek bilgisayar geçişi ve aktüatör akım kilidi için toz ve sıcaklık testlerine hata enjeksiyonu eklenmeli. X bandı anteninin sınırlı görüşü nedeniyle sürekli doğrudan bağlantı varsayılmıyor.

[Hesap kodu](../src/budgets.py) · [Zaman serisi](../sim/budgets.csv) · [Isı](../arastirma/21.md) · [Üretim](../arastirma/22.md) · [Batarya](../arastirma/23.md) · [Röle](../arastirma/24.md) · [Şasi](../arastirma/25.md) · [Toz](../arastirma/26.md) · [Radyasyon](../arastirma/27.md) · [Rota](../arastirma/20.md)
"""
    (ROOT/'rapor/budgets.md').write_text(report,'utf-8')

if __name__=='__main__':main()
