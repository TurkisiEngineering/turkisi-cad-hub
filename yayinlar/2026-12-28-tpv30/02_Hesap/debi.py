"""E01 TPV30 Rev B steady, reduced-order pump/load model. Standard library. SI."""
from pathlib import Path
from math import atan, cos, exp, pi, sin, tanh
import csv

OUT = Path(__file__).resolve().parent
BORE, CREST, FEED_CORE, METER_CORE = .030, .02992, .02092, .02652
PITCH, LAND, LENGTH = .030, .003, .420
GAP = (BORE - CREST) / 2
H = (BORE - METER_CORE) / 2
ANGLE = atan(PITCH / (pi * BORE))
W, PATH = (PITCH - LAND) * cos(ANGLE), LENGTH / sin(ANGLE)
A = H / W
FD = 16 / (pi**3 * A) * sum(tanh(i*pi*A/2) / i**3 for i in range(1,8000,2))
FP = 1 - 192*A/pi**5 * sum(tanh(i*pi/(2*A)) / i**5 for i in range(1,8000,2))
N, KAPP = .248, 18555
RAB = (3*N + 1)/(4*N)
QREF = 7/3600/840
HEAD_CC = 50
FEED_RHO = 550


def inventory(rho=840):
    # Annuli less axial fraction of land, with flight-top clearance included.
    def area(d):
        return pi/4 * ((BORE**2 - d**2) - (CREST**2 - d**2)*LAND/PITCH)
    v_feed = area(FEED_CORE)*.180
    v_meter = area(METER_CORE)*LENGTH
    v_trans = v_rho = 0.0
    for i in range(1000):
        f = (i+.5)/1000
        d = FEED_CORE+(METER_CORE-FEED_CORE)*f
        dv = .240/1000*area(d)
        v_trans += dv
        v_rho += dv*(FEED_RHO+f*(rho-FEED_RHO))
    return v_feed, v_trans, v_meter, FEED_RHO*v_feed + v_rho + rho*v_meter


def point(rpm, q, *, temp=190, rho=840, d_mm=3, load_bar=15,
          ratio=1, beta=.025, eta_mult=1, drag_mult=1, dp_mult=1,
          gap_um=40, cross_leak=False):
    """q in m3/s; zero residual when estimated pump flow equals load flow."""
    proxy = KAPP*ratio*exp(-beta*(temp-190))
    k = proxy/RAB**N
    def capillary(d, length, holes):
        gamma = 32*q/(holes*pi*d**3)
        return gamma, 4*length/d*proxy*gamma**N
    g_die, die = capillary(d_mm/1000, .036, 1)
    g_plate, plate = capillary(.003, .012, 37)
    extra = load_bar*1e5*(q/QREF)**N
    pressure = die+plate+extra
    delta_p = pressure*dp_mult
    gap = gap_um*1e-6
    v = pi*BORE*rpm/60
    u = v*cos(ANGLE)
    gamma = u/H
    eta = k*gamma**(N-1)*eta_mult
    gd = v/gap
    eta_gap = k*gd**(N-1)*eta_mult
    drag = drag_mult*FD*W*H*u/2*(1-gap/H)
    back = FP*W*H**3*delta_p/(12*eta*PATH)
    leak = (pi*BORE/cos(ANGLE))*gap**3*(delta_p/14)/(12*eta_gap*LAND*cos(ANGLE))
    pump = drag-back-(leak if cross_leak else 0)
    inv = inventory(rho)[3] if q else 0
    return dict(residual=pump-q, rpm=rpm, Q_kg_h=q*rho*3600, Q_cc_s=1e6*q,
                p_bar=pressure/1e5, die_bar=die/1e5, plate_bar=plate/1e5,
                extra_bar=extra/1e5, drag_cc_s=drag*1e6, back_cc_s=back*1e6,
                leak_scale_cc_s=leak*1e6, gamma_channel_s=gamma, gamma_gap_s=gd,
                gamma_die_app_s=g_die, gamma_plate_app_s=g_plate, eta_Pa_s=eta,
                v_extrudate_mm_s=q*4e9/(pi*d_mm**2), screw_s=inv/(q*rho) if q else 0,
                head_s=HEAD_CC*1e-6/q if q else 0, D_die_mm=d_mm, T_model_C=temp,
                rho_kg_m3=rho, K_app=proxy, eta_mult=eta_mult, drag_mult=drag_mult,
                dp_mult=dp_mult, gap_um=gap_um, cross_leak=int(cross_leak))


def solve(rpm=None, **p):
    """Solve for rpm at 7 kg/h or, given rpm, for the mass flow."""
    if rpm is None:
        q = 7/3600/p.get('rho',840)
        f = lambda r: point(r,q,**p)
        lo, hi, sign = 5, 250, 1
    else:
        f = lambda q: point(rpm,q,**p)
        lo, hi, sign = 0, 1e-4, -1
    assert sign*f(lo)['residual'] < 0 < sign*f(hi)['residual']
    for _ in range(48):
        x = (lo+hi)/2
        if sign*f(x)['residual'] < 0:
            lo = x
        else:
            hi = x
    result = f((lo+hi)/2)
    assert abs(result.pop('residual')) < 1e-14
    return result


def scenarios():
    opts = [('Referans', {})]
    for key, vals in dict(temp=[180,185,195,200,204],rho=[780,900],d_mm=[2.5,3.5,4],
                          ratio=[.5,1.5,2],load_bar=[5,35,65],eta_mult=[.5,2],
                          drag_mult=[.8,.9,1.1],dp_mult=[.5,1.5],gap_um=[30,50,80],
                          cross_leak=[True]).items():
        opts.extend((str(key)+'='+str(x), {key:x}) for x in vals)
    opts.append(('Birleşik düşük debi',dict(rho=780,drag_mult=.85,eta_mult=.7,load_bar=35)))
    for name, p in opts:
        yield dict(case=name,mode='7 kg/h', **solve(**p))
        yield dict(case=name,mode='76 rpm', **solve(76,**p))
    for r in [40,50,55,60,65,70,75,80,85,90,94]:
        yield dict(case='Devir taraması', mode='rpm', **solve(r))


if __name__ == '__main__':
    assert abs(inventory()[3] - .120017293)<1e-8, "Rev B inventory changed"
    rows = list(scenarios())
    assert abs(rows[0]['rpm']-75.87471)<.001 and abs(rows[0]['p_bar']-69.26719)<.001
    assert all(solve(r)['Q_kg_h'] < solve(r+1)['Q_kg_h'] for r in (30,60,75,90))
    with (OUT/'Senaryolar.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0])
        w.writeheader()
        for row in rows:
            w.writerow({k: round(v,7) if isinstance(v,float) else v for k,v in row.items()})
    print(f'Fd {FD:.6f}, Fp {FP:.6f}, W {W:.6f}, Z {PATH:.6f}, Rab {RAB:.6f}')
    print(inventory(),rows[0])
    for i, row in enumerate(rows):
        if row['mode']=='7 kg/h':
            print('%s %.3f %.2f %.3f' % (row['case'],row['rpm'],row['p_bar'],rows[i+1]['Q_kg_h']))
        elif row['mode']=='rpm':
            print('%.1f %.3f %.2f' % (row['rpm'],row['Q_kg_h'],row['p_bar']))

