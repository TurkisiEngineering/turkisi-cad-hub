"""VORON-2 7b32e40 montajından AP214 ürün ağacı ve BREP referansları ile Z tahriklerini ayır."""
from pathlib import Path
from collections import Counter,defaultdict
from array import array
import mmap,re,hashlib,json
P=Path(__file__).resolve().parent
src=P/'kaynak/Voron_2.4r2.step'
f=src.open('rb')
b=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
offset=array('I',[0])*4000000
counts=Counter()
inverses=defaultdict(list)
parents=defaultdict(list)
children=defaultdict(list)
names={}
rev={'PRODUCT_DEFINITION_SHAPE':-1,'SHAPE_DEFINITION_REPRESENTATION':0,'SHAPE_REPRESENTATION_RELATIONSHIP':0,
     'CONTEXT_DEPENDENT_SHAPE_REPRESENTATION':-1,'PRODUCT_RELATED_PRODUCT_CATEGORY':0,'STYLED_ITEM':-1}
ref=re.compile(rb'#(\d+)')
special={'NEXT_ASSEMBLY_USAGE_OCCURRENCE','PRODUCT_DEFINITION','APPLICATION_PROTOCOL_DEFINITION','MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION'}
def record(i):
 p=offset[i]
 assert p,i
 return b[p:b.find(b';\r\n',p)+1]
def links(r):return [int(n) for n in ref.findall(r)[1:]]
for m in re.finditer(rb'^#(\d+)=([A-Z_0-9]*)\(',b,re.M):
 i=int(m[1]);k=m[2].decode('ascii');offset[i]=m.start();counts[k]+=1
 if k not in rev and k not in special:continue
 r=record(i);ls=links(r)
 if k in rev:inverses[ls[rev[k]]].append(i)
 elif k=='PRODUCT_DEFINITION':names[i]=r.split(b"'")[1].decode('latin1')
 elif k=='NEXT_ASSEMBLY_USAGE_OCCURRENCE':
  a,c=ls
  children[a].append((i,c));parents[c].append((i,a))
 elif k=='APPLICATION_PROTOCOL_DEFINITION':apd=i
 elif k=='MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION':pres=i
drives=[i for i,n in names.items() if n.startswith('Z Belt Drive ')]
assert len(drives)==4
def leafs(i):
 if not children[i]:return 1
 return sum(leafs(c) for _,c in children[i])
print('nodes',len(names),'drives',[(names[i],leafs(i)) for i in drives],flush=True)
def pick(parts,ancestors,filename):
 selected=set()
 def down(i):
  selected.add(i)
  for rel,child in children[i]:
   selected.add(rel);down(child)
 def up(i):
  selected.add(i)
  for rel,parent in parents[i]:
   selected.add(rel);up(parent)
 for i in parts:
  down(i)
  if ancestors:up(i)
 keep=set()
 def expand(nodes):
  todo=list(nodes)
  while todo:
   i=todo.pop()
   if i in keep:continue
   keep.add(i)
   todo.extend(links(record(i)))
   todo.extend(inverses.get(i,()))
 expand(selected|{apd})
 data=links(record(pres));context=data[-1]
 styles=[i for i in data[:-1] if i in keep]
 expand([context])
 assert set(names)&keep==set(names)&selected
 with (P/filename).open('wb') as out:
  out.write(b[:offset[pres]].replace(src.name.encode(),filename.encode()).replace(b'Voron_2.4r2_Assembly.step',filename.encode()))
  out.write(b'/* VORON Design 2.4r2 GPL-3.0. Subassembly selection by Turkisi Engineering, 22 Dec 2026. */\r\n')
  if styles:
   out.write(b'#10=MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION(\'\',(')
   for pos,idx in enumerate(styles):
    if pos:out.write(b',\r\n' if pos%8==0 else b',')
    out.write(('#'+str(idx)).encode())
   out.write(('),#%d);\r\n'%context).encode())
  for i in sorted(keep):out.write(record(i)+b'\r\n')
  out.write(b'ENDSEC;\r\nEND-ISO-10303-21;\r\n')
 print(filename,len(keep),'product',len(set(names)&keep),'style',len(styles),flush=True)
pick(drives[:1],False,'01-Z-Drive-A.step')
pick(drives,True,'02-Z-Drive-4.step')
roots=[i for i in names if not parents[i]]
print('all leafs',[(names[i],leafs(i)) for i in roots])
(P/'kaynak'/'Sayim.json').write_text(json.dumps(dict(sha256=hashlib.sha256(b).hexdigest(),sayim=counts,yaprak=sum(leafs(i) for i in roots)),indent=2),encoding='utf8')
