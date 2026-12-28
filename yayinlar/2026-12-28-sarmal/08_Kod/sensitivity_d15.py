"""Follow D01 solver and warm-start minimization separately around the suspect stop."""
import contact as c
from scipy.optimize import minimize
import csv
import numpy as np
from pathlib import Path

arms = [c.Arm(260,300,dx,ybase=90) for dx in (40,-40)]
def warm(arm,T,initial):
    res = minimize(arm.eval, initial, args=(T,), jac=True, method='L-BFGS-B',
        bounds=[(0,c.qmax)]*c.N, options=dict(ftol=1e-15,gtol=1e-8,maxiter=800,maxls=60))
    return arm.eval(res.x,T,True)
Q=[np.zeros(12),np.zeros(12)]
for t in np.arange(0,6.26,.25):
    Q=[arm.solve(t,q)['q'] for arm,q in zip(arms,Q)]
ts=[6.25,6.35,6.40,6.41,6.42,6.421,6.42110,6.42114,6.421146,6.421147,6.421148,6.421149,6.42115,6.42116,6.4212,6.422,6.43,6.45,6.50]
rows=[]
for tag,fn in [('default',lambda a,t,q:a.solve(t,q)),('warm',warm)]:
    qq=Q.copy()
    for t in ts:
        row=dict(mode=tag,T=t)
        for j,(a,k) in enumerate(zip(arms,'RL')):
            sol=fn(a,t,qq[j]);qq[j]=sol['q']
            free=np.clip((c.r*t-c.m)/c.k,0,c.qmax)
            row['freegap'+k]=a.eval(free,t,True)['gap']
            for key in ('pull','xmin','residual','gap','normal','energy'):
                row[key+k]=sol[key]
            for i,q in enumerate(sol['q']):row['deg'+k+str(i+1)]=np.rad2deg(q)
        row['s']=(row['pullL']+row['pullR'])/2
        row['valid_geom']=int(max(row['pullL'],row['pullR'])<=34 and min(row['xminL'],row['xminR'])>=58)
        rows.append(row)
        print(tag,t,*[round(float(row[key]),8) for key in ('freegapL','pullL','xminL','residualL','normalL','valid_geom')])
with (Path(__file__).resolve().parents[1]/'09_Kontrol'/'D15.csv').open('w',encoding='utf-8-sig',newline='') as file:
    w=csv.DictWriter(file,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
