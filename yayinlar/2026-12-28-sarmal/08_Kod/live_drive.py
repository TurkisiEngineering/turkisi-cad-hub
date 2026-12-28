"""Kinematic partitions in assembly coordinates. Transparent rail and bearing bridge for inspection."""
import model as m
import cadquery as cq
from collections import defaultdict

dest=m.out/'Hareket'
dest.mkdir(exist_ok=True)
bucket=defaultdict(list)
orange='#FF6609'
def flush(group):
    sub=cq.Assembly(name=group)
    for n in bucket[group]:
        s,col,g=m.parts[n]
        color=cq.Color(orange if g=='line' and 'collar' not in n else col)
        if n in ('P4_rail','D26_high'):
            color=cq.Color(.1,.39,.41,.18)
        sub.add(s,name=n,color=color)
    sub.export(str(dest/(group+'.step')))
    print(group,len(bucket[group]),flush=True)

m.wheels()
for side,f in [('R',1),('L',-1)]:
    m.add('T_'+side+'_root',m.cy(253*f,-18,0,.5,28),orange,'line')
for n,(_,_,g) in m.parts.items():
    if n.endswith('_rim'):k='pul'+n[1]
    elif g=='float' or n=='T_middle':k='carriage'
    elif n in ('T_wrap','T_tail'):k='drum'
    elif g=='rollers':k='base'
    elif n.endswith('collar'):k='stop'+n[2]
    elif n in ('T_R1','T_L1','T_in','T_R5','T_L5'):continue
    else:k='fixedline'
    bucket[k].append(n)
for group in ['pul0','pul1','pul2','pul3','pul4','carriage','fixedline','stopR','stopL']:
    flush(group)
m.chassis()
for g in ['frame','pads']:bucket['base']+=m.groups[g]
bucket['top']+=m.groups['lid']
flush('top')
m.drive.build(m.add)
bucket['base']+=m.groups['drive']
bucket['drum']+=m.groups['spool']
flush('drum')
flush('base')
