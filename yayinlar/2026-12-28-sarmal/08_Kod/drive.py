"""SARMAL D. Bench test cartridge. Dimensions mm, +Z output. COTS interiors omitted."""
import cadquery as cq
from math import cos, sin, radians, sqrt
X,Y=-15,-168
INK,JADE,BRASS,METAL,COAL='#173D42','#467875','#DB9057','#D9DFD9','#263439'

def cyl(r,a,b,x=0,y=0):
    return cq.Solid.makeCylinder(r,b-a,(x,y,a))

def box(w,d,a,b,x=0,y=0):
    return cq.Solid.makeBox(w,d,b-a,(x-w/2,y-d/2,a))

def ring(r,ri,a,b,x=0,y=0):
    return cyl(r,a,b,x,y).cut(cyl(ri,a-1,b+1,x,y))

def hexagon(af,a,b,x,y):
    return cq.Workplane('XY',origin=(x,y,a)).polygon(6,2*af/sqrt(3)).extrude(b-a).val()

def screw(d,a,b,x,y,inv=False):
    c=cyl(d*.49,a,b,x,y)
    if inv:
        return c.fuse(cyl(.89*d,a-d,a,x,y)).cut(hexagon(.76*d,a-d-.1,a-.48*d,x,y))
    return c.fuse(cyl(.89*d,b,b+d,x,y)).cut(hexagon(.76*d,b+.48*d,b+d+.1,x,y))

def rp(w,d,a,b,rad=4):
    return cq.Workplane('XY',origin=(0,0,a)).rect(w,d).extrude(b-a).edges('|Z').fillet(rad).val()

def dshaft(a,b,flat=2):
    return cyl(3,a,b).cut(box(8,4,a-1,b+1,flat+2,0))

def build(add):
    def emit(n,s,col=METAL,g='drive'):
        add('D'+n,s.translate((X,Y,0)),col,g)
    def rot(n,s,col=METAL):
        emit(n,s,col,'spool')
    # motor axis displaced 7 mm relative to shaft, six M3 blind holes.
    emit('01_encoder',cyl(17,-194.5,-179.1,0,-7),COAL)
    emit('02_motor',cyl(17.4,-179.1,-148.5,0,-7),JADE)
    gear=cyl(18.4,-148.5,-122,0,-7)
    base=rp(66,60,-122,-116).cut(cyl(6.5,-123,-115))
    for i in range(6):
        t=radians(60*i)
        x,y=15.5*cos(t),15.5*sin(t)-7
        gear=gear.cut(cyl(1.5,-125,-121,x,y))
        base=base.cut(cyl(1.7,-123,-115,x,y))
        emit('04_motor_M3_'+str(i),screw(3,-124,-116,x,y),COAL)
    emit('03_gear_102',gear)
    emit('05_pilot',ring(6,3.15,-122,-119.1),BRASS)
    emit('06_D6',dshaft(-122,-106))
    for i,(x,y) in enumerate([(x,y) for x in (-28,28) for y in (-22,22)]):
        base=base.cut(cyl(2.25,-123,-115,x,y))
        emit('07_floor_M4_'+str(i),screw(4,-126,-112,x,y,True),COAL)
        emit('08_nut_'+str(i),hexagon(7,-116,-112.8,x,y).cut(cyl(2,-117,-111,x,y)),BRASS)
    # D extension drives clutch input only. No continuous shaft bypassing disconnect.
    ext=cyl(8,-111,-95).cut(dshaft(-112,-105)).fuse(dshaft(-95,-59.2))
    emit('09_input_hub',ext,INK)
    # 24 V MIC5E. Lug on the non-rotating coil with slotted restraint.
    coil=ring(15,9,-95,-72)
    lug=box(8,10,-93,-90.4,0,-18).cut(box(3.2,6,-94,-89,0,-21.5))
    emit('10_MIC5E_coil',coil.fuse(lug),INK)
    emit('11_MIC5E_rotor',cyl(8.8,-95,-72).fuse(cyl(15,-72,-70)).cut(dshaft(-96,-69)),BRASS)
    emit('12_MIC5E_armature',ring(15,3.2,-69.6,-59))
    emit('13_stator_stop',cyl(1.5,-116,-88,0,-21),BRASS)
    base=base.cut(cyl(1.6,-123,-115,0,-21))
    emit('14_flange',ring(15,4.25,-59,-53),JADE)
    emit('15_SK1_input',ring(16,4.25,-53,-46),INK)
    emit('16_SK1_trip',ring(15,4.25,-46,-42),BRASS)
    rot('17_SK1_output',ring(14,4,-42,-30),COAL)
    rot('18_output8',cyl(4,-52,21))
    # Dual 608 bearing bridges. Lower plate supported on four OD8 posts.
    lo=rp(62,38,-19,-12).cut(cyl(11,-20,-11))
    hi=rp(62,38,9,16).cut(cyl(11,8,17))
    for i,(x,y) in enumerate([(x,y) for x in (-25,25) for y in (-12,12)]):
        base=base.cut(cyl(2,-121,-115,x,y))
        lo=lo.cut(cyl(2.2,-20,-11,x,y))
        hi=hi.cut(cyl(2.2,8,17,x,y))
        # one tie rod per column, projecting above bridge
        emit('19_standoff_'+str(i),ring(4,2.15,-116,-19,x,y),JADE)
        emit('20_spacer_'+str(i),ring(4,2.15,-12,9,x,y),JADE)
        emit('21_rod_'+str(i),cyl(1.96,-120.5,21,x,y),COAL)
        emit('22_topnut_'+str(i),hexagon(7,16,19.2,x,y).cut(cyl(2,15,20,x,y)),BRASS)
    emit('24_base',base,INK)
    emit('25_low',lo,INK)
    emit('26_high',hi,INK)
    for i,z in enumerate((-19,9)):
        emit('27_608_outer_'+str(i),ring(11,6.1,z,z+7))
        rot('28_608_inner_'+str(i),ring(6,4,z,z+7),COAL)
    rot('29_lower_collar',ring(5.9,4,-24,-19),BRASS)
    rot('30_upper_collar',ring(5.9,4,16,20),BRASS)
    rot('31_low_bush',ring(5.9,4,-12,-8))
    rot('32_top_bush',ring(5.9,4,3,9))
    # U-bottom with flared entry. A radial through-hole enters the recessed ferrule pocket.
    profile=[(4,-8),(8,-8),(8,-3),(19,-3),(19,-1.5),(16,-1.5),
             (14.5,-.65),(14.5,.65),(16,1.5),(19,1.5),(19,3),(4,3)]
    spool=cq.Workplane('XZ').polyline(profile).close().revolve(360,(0,0),(0,1)).val()
    for a in [0,45,90,135,180,225,315]:
        t=radians(a)
        spool=spool.cut(cyl(2.15,-4,4,10.75*cos(t),10.75*sin(t)))
    spool=spool.cut(cyl(1.65,-4,4,0,-10.75))
    spool=spool.cut(cq.Solid.makeCylinder(.75,9,(0,-19.5,0),(0,1,0)))
    spool=spool.cut(cq.Solid.makeCylinder(1.5,5,(4,0,-5.5),(1,0,0)))
    rot('33_drum',spool,BRASS)
    rot('34_M3_lock',cq.Solid.makeCylinder(1.47,4,(4,0,-5.5),(1,0,0)),COAL)
    rot('35_ferrule',cq.Solid.makeCylinder(1.45,2,(0,-10.75,-1),(0,0,1)).cut(
        cq.Solid.makeCylinder(.53,4,(0,-12.75,0),(0,1,0))),COAL)
    emit('36_torque_pin',cyl(1.45,-122,-116,0,-21),BRASS)

if __name__=='__main__':
    parts=[]
    def collect(n,s,c,g):
        assert s.isValid() and len(s.Solids())==1,n
        parts.append((n,s,s.BoundingBox()))
    build(collect)
    problems=[]
    for i,(n,s,b) in enumerate(parts):
        for m,t,d in parts[:i]:
            if all(min(getattr(b,k+'max'),getattr(d,k+'max'))-max(getattr(b,k+'min'),getattr(d,k+'min'))>1e-5 for k in 'xyz'):
                v=s.intersect(t).Volume()
                if v>1e-5: problems.append((n,m,v))
    print('Solids',len(parts),'positive intersections mm3',problems,flush=True)
