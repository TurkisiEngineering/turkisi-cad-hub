"""D22. D20 uç durumlarını D02 düşey kademesine aktarır. SI."""
import ast
import csv
import math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=ast.parse((root/'src/descent.py').read_text(encoding='utf-8-sig'))
# Yalnızca dört fonksiyonu al. Betik düzeyindeki kaydetme ve çalıştırma işlemlerini dışarıda bırak.
src.body=[x for x in src.body if isinstance(x,ast.FunctionDef) and x.name in {'clip','S','allow','run'}]
assert len(src.body)==4
ns={k:getattr(math,k) for k in ['sin','cos','radians','degrees','sqrt']}
C=math.cos(math.radians(15))
ns.update(G=3.71,GE=9.80665,C=C)
exec(compile(src,'D02 functions','exec'),ns)
params=dict(m=831.41,dry=590.37,prop=340.,isp=210.,share=.483)
mass=params['m']+params['dry']+params['prop']
def row(rho,d,v,u):
    _,ev,s=ns['run'](**params,v0=v)
    assert 400<s['min_N']<s['max_N']<3000
    impulse=mass*abs(u)
    energy=.5*mass*u*u
    penalty=impulse/(C*9.80665*params['isp'])
    return dict(rho0_gm3=rho,diameter_m=d,down_m_s=v,horizontal_m_s=u,
         payout_s=ev['payout'],touch_s=ev['touch'],cut_s=ev['release'],
         low_N=s['min_N'],high_N=s['max_N'],rear_N=s['bridle_peak'],
         touch_prop_kg=340-s['at_touch'],left300_kg=s['fuel_left'],
         horizontal_Ns=impulse,horizontal_J=energy,separate_prop_kg=penalty,
         screened_left300_kg=s['fuel_left']-penalty)
cases=[row(0.,0.,80.,0.)]
with (root/'sim/entry.csv').open(encoding='utf-8-sig') as f:
    for c in csv.DictReader(f):
        if float(c['phase'])!=3:continue
        assert float(c['AGL_m'])==1400.
        cases.append(row(1000*float(c['rho0_kg_m3']),float(c['D_m']),float(c['down_m_s']),float(c['u_m_s'])))
assert len(cases)==13
with (root/'sim/edl_link.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(cases[0]))
    w.writeheader()
    for c in cases:w.writerow({k:round(v,6) for k,v in c.items()})
for c in cases:print(' '.join(f'{v:.2f}' for v in c.values()))
nom=next(c for c in cases if c['rho0_gm3']==16 and c['diameter_m']==20)
assert abs(nom['down_m_s']-87.43)<.01 and abs(nom['horizontal_m_s']-6.69)<.01
