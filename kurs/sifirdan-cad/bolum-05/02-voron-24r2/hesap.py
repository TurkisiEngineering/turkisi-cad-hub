"""VORON 2.4r2 Z kinematiği. OCP çıktılarından ölçü denetimi ve nominal kayış geometrisi."""
from pathlib import Path
from math import asin,cos,pi,hypot,sqrt,degrees,dist
from collections import defaultdict
import json
P=Path(__file__).resolve().parent
def L(c,n):
    r=n/pi
    R=80/pi
    a=asin((R-r)/c)
    return 2*c*cos(a)+pi*(r+R)+2*(R-r)*a
def C(n):
    low,high=30.,60.
    for _ in range(60):
        c=(low+high)/2
        if L(c,n)<188:low=c
        else:high=c
    return (low+high)/2
def axis(part):
    points=next(v[0] for v in part['cylinders'] if v[1]==2.5 and v[2]>12)
    return [v for v in points if v is not None]
def inspect(group):
    def one(prefix):
        values=[r for r in group if r['name'].startswith(prefix)]
        assert len(values)==1
        return values[0]
    small=one('GT2 16T');large=one('GT2 80T');belt=one('GT2 188mm')
    assert abs(min(belt['dimensions'])-6)<.001
    assert dist(axis(large),axis(one('GT2 20T 9mm')))<.001
    before=dist(axis(small),axis(large))
    assert abs(before-hypot(41,1))<.001
    return before
def read(name,n,solids):
    items=json.loads((P/(name+'.json')).read_text('utf8'))
    assert len(items)==n and sum(r['solids'] for r in items)==solids
    assert all(r['valid'] and r['solids'] for r in items)
    return items
def main():
    c=inspect(read('01-Z-Drive-A',45,51))
    corners=defaultdict(list)
    for r in read('02-Z-Drive-4',180,204):
        corners[r['tree'][2]].append(r)
    assert len(corners)==4
    for name,sub in corners.items():
        print(name,len(sub),sum(r['solids'] for r in sub),f'{inspect(sub):.6f} mm')
    print('Özgün ve yeni millerin eş konumunda nominal boylar',L(c,16),L(c,20))
    print('188 mm kayış ve 16T için C',C(16))
    print('188 mm kayış ve 20T için C',C(20))
    print('Y yönünde motor kayması',41-sqrt(C(20)**2-1))
    a=pi-2*asin(60/pi/C(20))
    print('Yeni küçük kasnak sarımı',degrees(a),'derece,',20*a/(2*pi),'diş')
    assert abs(L(C(20),20)-188)<1e-8
if __name__=='__main__':main()
