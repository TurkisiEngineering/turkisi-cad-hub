"""CERN-OHL-S-2.0 · 22.12.2026. Marvin Bot Max ayak alt montajı. Ayrıntılar KAYNAK.md."""
from incele import *
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from OCP.BRepClass3d import BRepClass3d_SolidClassifier
from OCP.TopAbs import TopAbs_IN
from OCP.gp import gp_Pnt
def dist(a,b):
 d=BRepExtrema_DistShapeShape(a,b)
 assert d.IsDone()
 return round(d.Value(),5)
def common(a,b):
 op=BRepAlgoAPI_Common(a,b);op.Build()
 assert op.IsDone()
 p=GProp_GProps()
 BRepGProp.VolumeProperties_s(op.Shape(),p)
 return abs(p.Mass())
def derive():
 target=D/'Ayaklar.step'
 data=(cache/'left_foot_link.step').read_bytes()
 head=data[:data.index(b';',data.index(b'#132 = PRODUCT_RELATED_PRODUCT_CATEGORY'))+1]+b'\n'
 assert head.endswith(b'\n')
 head=head.replace(b"'marvin_bot_max'",b"'Marvin_Max_Ayaklar'").replace(b"'2000-01-01T00:00:00'",b"'2026-12-22T00:00:00'")
 with target.open('wb') as f:
  f.write(head)
  for name in ['left_ankle_link','left_foot_link','right_ankle_link','right_foot_link']:
   buf=(cache/(name+'.step')).read_bytes()
   f.write(buf[buf.index(b"#132 = PRODUCT_RELATED_PRODUCT_CATEGORY"):].split(b';',1)[1].rsplit(b'ENDSEC;',1)[0])
  f.write(b'ENDSEC;\nEND-ISO-10303-21;\n')
 return target

if __name__=='__main__':
 target=derive()
 parts={p[-1]:s for p,s in read(target)}
 assert len(parts)==26
 info={n:dict(**measure(s),valid=BRepCheck_Analyzer(s).IsValid()) for n,s in parts.items()}
 baseline=json.loads((D/'olcumler.json').read_text())['components']
 for key,report in info.items():
  old=next(x for x in baseline if x['name']==key)
  assert np.allclose(report['bounds'],old['bounds']) and abs(report['volume_mm3']-old['volume_mm3'])<.001
 report={'parts':info,'n_components':len(parts),'n_valid':sum(1 for x in info.values() if x['valid']),'n_solids':sum(x['solids'] for x in info.values())}
 for side in ['left','right']:
  sole,base,ankle=[parts[side+'_'+x] for x in ['foot_sole','foot_base','ankle_cross']]
  report[side]=dict(sole_to_base=dist(base,sole),sole_to_ankle=dist(sole,ankle),base_to_ankle=dist(base,ankle),
                    common_base_ankle=common(base,ankle),common_sole_base=common(sole,base),
                    common_sole_ankle=common(sole,ankle))
  print(side,report[side],flush=True)
 print(report['n_valid'],report['n_solids'],flush=True)
 (D/'ayak-test.json').write_text(json.dumps(report,indent=2),'utf8')
