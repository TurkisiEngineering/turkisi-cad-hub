"""R2 komut önkoşulları. Uçuş yazılımı değildir."""
from pathlib import Path
import json,csv
R=Path(__file__).resolve().parents[1]
with (R/'sim/descent.csv').open(encoding='utf8') as fp:
    rows=list(csv.DictReader(fp))
def evaluate(bad='',guard=True):
    since=None
    for row in rows:
        if row['phase'] not in ('verify','lower','payout','approach') and not 39<=float(row['t'])<=49.45:continue
        t,z,v,p,d,c=[float(row[x]) for x in ['t','z','vz_stage','payout','deploy','cable_N']]
        if t>49.45:break
        # İkinci yol hazır bir sinyale değil, ayrı bir fiziksel anahtara karşılık gelir.
        mech=z==0 and bad!='open'
        if bad=='welded':mech=True
        a=b=.5 if z==0 else 0
        tension=c/(.483*831.41*3.71)
        healthy=not(bad=='stale' or (bad=='gap' and 49.13<=t<=49.14))
        if bad in ('common','welded') and 45<=t<46:
            a=b=.5;z=tension=v=0
        if bad=='left':a=0
        if bad=='loaded':tension=.5
        if bad=='range':z=-.01
        if bad=='fold':d=.9
        if bad=='cable':p=5
        if bad=='shock' and 45<t<45.18:a=b=.5
        ok=healthy and min(a,b)>.25 and 0<=tension<.15 and 0<=z<.08 and abs(v)<.06 and p>=6.99 and d==1 and (mech or not guard)
        if not ok:since=None
        elif since is None:since=t
        elif round((t-since)*1000)>=450:return t
    return None
cuts={x:evaluate(x) for x in ('clean','common','welded','open','stale','gap','left','loaded','range','fold','cable','shock')}
cuts['unprotected']=evaluate('common',False)
print(cuts)
assert all(cuts[x]==49.45 for x in ['clean','shock','common'])
assert cuts['unprotected']==cuts['welded']==45.45
assert all(cuts[x] is None for x in 'open stale gap left loaded range fold cable'.split())
def decide(stage=False,shield=True,shield_distance=0.,rotor_distance=0.,tool_home=True,qualified=False,motion_ok=False,peak=594.28,energy=5.199,margin=10.091448):
    mast=not stage and tool_home
    lower=mast and not shield and shield_distance>=4.15
    start=lower and rotor_distance>=3.0 and qualified and motion_ok and peak<=530 and energy<=5.14 and margin>=20
    return [mast,lower,start]
base=dict(shield=False,shield_distance=4.15,rotor_distance=3.,qualified=True,motion_ok=True,peak=465.04,energy=4.596,margin=22.554905)
cases=dict(transport=dict(stage=True),shield=dict(shield=True),near=dict(shield_distance=4.14),under=dict(rotor_distance=2.99),arm=dict(tool_home=False),bench=dict(qualified=False),cyclic=dict(motion_ok=False),peak=dict(peak=594.28),battery=dict(energy=5.199),margin=dict(margin=10.091448),ideal={})
flags={n:decide(**(base|d)) for n,d in cases.items()}
assert flags['ideal']==[True]*3 and not any(f[-1] for n,f in flags.items() if n!='ideal')
assert not flags['transport'][0] and not flags['shield'][1] and not flags['near'][1]
out=dict(cuts=cuts,gate_cases=flags,current=decide(shield=False,shield_distance=4.15,rotor_distance=3.))
(R/'kontrol/events.json').write_text(json.dumps(out,indent=2))

