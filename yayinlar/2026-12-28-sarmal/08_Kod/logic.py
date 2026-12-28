"""Offline event model for the isolated manikin bench. No device I/O."""
from dataclasses import dataclass, replace
from pathlib import Path
from math import isfinite
import csv

@dataclass(frozen=True)
class Frame:
    tick: int
    start: bool=False
    reset: bool=False
    enabled: bool=True
    clear: bool=True
    power: bool=True
    estop: bool=False
    escape: bool=False
    credible: bool=True
    jam: bool=False
    slip: bool=False
    open_verified: bool=True
    release_confirmed: bool=True
    tensions: tuple=(0.,0.)
    travels: tuple=(0.,0.)
    drum: float=0.
    gap: float=454.

class Model:
    def __init__(self):
        self.state='KİLİT'
        self.last=-1
        self.pressed=True
        self.since=None
        self.release=None

    def step(self,f):
        edge=f.start and not self.pressed
        valid_time=self.last<0 or 0<f.tick-self.last<=100
        self.last,self.pressed=f.tick,f.start
        nums=(*f.tensions,*f.travels,f.drum,f.gap)
        valid=f.credible and all(isfinite(n) and n>=0 for n in nums)
        unloaded=(valid and f.release_confirmed and f.open_verified
                  and max(f.tensions)<.2 and max(f.travels)<.5 and f.drum<.5)
        tests=[
            (not f.power,'enerji'),
            (not valid_time or not valid,'belirsiz'),
            (f.estop or f.escape,'kaçış'),
            (not f.clear or not f.enabled,'izin'),
            (f.jam or f.slip,'aktarma'),
            (max(f.tensions)>=8,'gerilim'),
            (max(f.travels)>=33 or f.drum>=33,'strok'),
            (f.gap<=25,'açıklık'),
            (abs(f.drum-sum(f.travels)/2)>1,'uyuşmazlık'),
            (self.state=='ÇEK' and f.tick-self.since>=5000,'süre'),
            (self.state=='ÇEK' and (not f.start or f.reset),'bırak'),
            (self.state=='HAZIR' and not unloaded,'açık değil')]
        why=next((r for trip,r in tests if trip),'')
        if self.state=='KİLİT' and self.release is not None:
            if unloaded:
                self.release=None
            elif f.tick-self.release>=500:
                return 'ALARM',False,'boşalma teyitsiz'
        if why:
            if self.state=='ÇEK' or not unloaded:
                if self.release is None:self.release=f.tick
            self.state='KİLİT'
        elif self.state=='KİLİT' and f.reset and not f.start and unloaded:
            self.state='HAZIR'
        elif self.state=='HAZIR' and edge and not f.reset and unloaded:
            self.state='ÇEK'
            self.since=f.tick
        return self.state,self.state=='ÇEK',why

def main():
    rows=[]
    def check(name,m,f,expect,reason=None):
        state,on,why=m.step(f)
        good=state==expect and on==(expect=='ÇEK') and (reason is None or why==reason)
        rows.append([name,f.tick,expect,state,int(on),why,int(good)])
        assert good,rows[-1]
    base=Frame(0)
    active=Frame(100,start=True)
    def run(name):
        m=Model()
        check(name,m,replace(base,reset=True),'HAZIR')
        check(name,m,active,'ÇEK')
        return m
    for name,kwargs,reason in [
        ('enerji kaybı',dict(power=False),'enerji'),
        ('kafes açık',dict(clear=False),'izin'),
        ('onay yok',dict(enabled=False),'izin'),
        ('acil duruş',dict(estop=True),'kaçış'),
        ('kurtarma',dict(escape=True),'kaçış'),
        ('sıkışma',dict(jam=True),'aktarma'),
        ('kayma',dict(slip=True),'aktarma'),
        ('örnek yok',dict(credible=False),'belirsiz'),
        ('kopuk ölçüm',dict(tensions=(float('nan'),2)),'belirsiz'),
        ('sol eşik',dict(tensions=(8.,1.)),'gerilim'),
        ('sağ eşik',dict(tensions=(1.,8.)),'gerilim'),
        ('dal sonu',dict(travels=(33.,1.),drum=17.),'strok'),
        ('açıklık',dict(gap=25),'açıklık'),
        ('tel farkı',dict(travels=(11.,4.),drum=5.),'uyuşmazlık'),
        ('kumanda kalktı',dict(start=False),'bırak'),
        ('harekette sıfırla',dict(reset=True),'bırak')]:
        m=run(name)
        check(name,m,replace(active,tick=200,**kwargs),'KİLİT',reason)
        check(name,m,replace(active,tick=300),'KİLİT')
        check(name,m,replace(active,tick=400,reset=True),'KİLİT')
        check(name,m,replace(base,tick=500,reset=True),'HAZIR')
    m=Model()
    check('açılış',m,replace(base,start=True,reset=True),'KİLİT')
    check('giriş engelli',m,replace(base,tick=100,reset=True,clear=False),'KİLİT')
    check('yük altında',m,replace(base,tick=200,reset=True,tensions=(.3,.1)),'KİLİT')
    m=run('gecikme')
    check('gecikme',m,replace(active,tick=201),'KİLİT','belirsiz')
    m=run('süre')
    for tick in range(200,5100,100):
        check('süre',m,replace(active,tick=tick),'ÇEK')
    check('süre',m,replace(active,tick=5100),'KİLİT','süre')
    m=run('teyit yok')
    for tick in range(200,701,100):
        check('teyit yok',m,replace(base,tick=tick,release_confirmed=False),
              'ALARM' if tick==700 else 'KİLİT')
    out=Path(__file__).resolve().parents[1]/'09_Kontrol'
    with (out/'D13.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(['test','ms','beklenen','gözlenen','çekiş_izni','neden','geçti'])
        w.writerows(rows)
    print(len(rows),len(set(r[0] for r in rows)))
if __name__=='__main__':
    main()
