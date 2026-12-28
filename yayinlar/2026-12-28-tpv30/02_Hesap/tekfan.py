"""MİHENK 30 Rev C. SI units, geometry in mm. Screening only."""
from math import pi
from pathlib import Path
import csv

Q=200/3600
rho=1.20
cp=1005
def dyn(v):
    return rho*v*v/2
def vduct(w,h):
    return Q/(w*h*1e-6)
def vbranch(m3h):
    return m3h/3600/(pi*.078**2/4)
def loss(height=55, Qbranch=90, k1=1.1,k2=.85,k3=7, screen=30):
    dh=2*.124*.056/(.124+.056)
    friction=.025*.656/dh*dyn(vduct(124,56))
    return screen+k1*dyn(vduct(104,height))+k2*dyn(vduct(104,44))+friction+k3*dyn(vbranch(Qbranch))
def fin_area():
    count=sum(len(range(1,L-1,5)) for L in (14,15,49))
    return count*(2*pi*(.053**2-.038**2)+pi*.106*.0015)+pi*.076*(.078-count*.0015)
if __name__=="__main__":
    assert abs(loss(17)-879.98)<.1
    assert 290<loss(55)<291
    print("Fin area",fin_area(),"m2 per zone")
    with Path(__file__).with_name("TekFan.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f,delimiter=";")
        w.writerow(["Dikey net mm","v m/s","Dinamik Pa","Talep Pa","Dirençli durum Pa","450Pa farkı, baz Pa"])
        for h in (17,44,50,55,60):
            v=vduct(104,h)
            w.writerow([h,*[round(k,2) for k in (v,dyn(v),loss(h),loss(h,90,1.5,1.2,10,65),450-loss(h))]])
            print(h,loss(h),loss(h,90,1.5,1.2,10,65))
    for q in (40,50,60,75,90):
        print(q, vbranch(q), [round(r*cp*q/3600*30,2) for r in (1.15,1.20)])
