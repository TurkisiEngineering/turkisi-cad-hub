"""D09. Gravity sensitivity of isolated, fully clamped blade. N, mm, degree."""
import json, math, csv
from pathlib import Path
p=Path(__file__).resolve().parents[1]
c=next(x for x in json.loads((p/'04_Analiz/poses.json').read_text())['cases'] if (x['w'],x['d'],x['dx'])==(330,300,40))
E=200000;G=77000;t=.30;h=24;L=432
I=h*t**3/12;Iz=t*h**3/12;J=h*t**3*(1-.63*t/h)/3
W=.42*9.81;F=.03*9.81
print(I,Iz,J,E*I/32,E*I/36,E*Iz/32,W*L**3/(8*E*Iz)+F*L**3/(3*E*Iz))
with (p/'04_Analiz/Flex.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f);w.writerow(['T_N','side','cell','q_deg','stress32_MPa','stress36_MPa','M_torsion_Nmm','twist_increment_deg'])
    for v in c['frames']:
        for side in ('R','L'):
            xy=v[side]
            def mid(i):return [(a+b)/2 for a,b in zip(xy[i],xy[i+1])]
            twist=0
            for i,q in enumerate(v['q'+side]):
                a=math.radians(q)
                dx,dy=[b-a for a,b in zip(xy[i],xy[i+1])]
                def lever(r):
                    return (dx*(r[1]-mid(i)[1])-dy*(r[0]-mid(i)[0]))/math.hypot(dx,dy)
                m=F*lever(xy[-1])+sum(W/12*lever(mid(j)) for j in range(i+1,12))
                dphi=math.degrees(m*32/(G*J));twist+=dphi
                w.writerow([v['T'],side,i+1,q,*[round(u,5) for u in [E*t*a/64,E*t*a/72,m,dphi]]])
                if i==0 and v['T']==8:print(side,'root',m,'Nmm')
            if v['T']==8:print(side,'twist',twist,'deg')
