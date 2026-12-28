from export import *
import shutil
print('Control + D21',flush=True)
allitems=[];assembly=cq.Assembly(name='MIHENK_30')
for m in 'frame drive controls feed barrel head vidab revc'.split():
 items.clear()
 if '--regen' in sys.argv or m=='drive':build(m)
 else:importlib.import_module(m)
 for i in items:
  if i['id'] in ('K060','K061','D20','D21'):
   v=i['shape'].Volume()
   b=cq.importers.importStep(str(F/(i['id']+'.step'))).val()
   print('Check',i['id'],v,b.Volume(),b.isValid(),flush=True)
   assert b.isValid() and abs(v-b.Volume())<.1
 allitems.extend(items)
print('Ready to assemble',len(allitems),flush=True)
records=sum([json.loads((C/(m+'.json')).read_text(encoding='utf8')) for m in 'frame drive controls feed barrel head vidab revc'.split()],[])
assert [i['id'] for i in records]==[i['id'] for i in allitems]
for g in dict.fromkeys(i['group'] for i in allitems):
 group=cq.Assembly(name=g)
 for i in allitems:
  if i['group']==g:group.add(i['shape'],name=i['id'],color=col(i['color']))
 assembly.add(group)
(C/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=1),encoding='utf8')
with (P/'07_Kilavuz'/'Parca_listesi.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,list(records[0]),delimiter=';');w.writeheader();w.writerows(records)
print('Exporting',flush=True)
assembly.export(str(A/'RevC.step'))
(A/'RevC.step').replace(A/'MIHENK_30.step')
print('READY C',flush=True)
