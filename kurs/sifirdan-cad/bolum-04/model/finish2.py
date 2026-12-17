from live import *
c=live()
try:
 x=c.do('inspect_design',measure=False,sketches=False)
 assert Path(x['path']).name=='ara-r2.sc'
 print('marker',x['marker'],[i for i in x['timeline'] if i.get('error') or i.get('warning')])
 m=c.do('measure')
 print(m['total'],[(b['name'],round(b['volume_mm3'],3),b['closed']) for b in m['bodies']])
 assert m['body_count']==13 and all(b['closed'] for b in m['bodies'])
 assert all(abs(b['volume_mm3']-v)<t for b in m['bodies'] for key,v,t in [('H1',5103,102),('P07',255876,1279)] if b['name']==key)
 Path('mcp-r2.json').write_text(json.dumps(m,indent=2))
 v=c.cmd('view.apply',view='Kapali')['camera']
 v.pop('up',None);v.update(distance=365,pitch=.48,target=[-28,49,-121])
 print(c.cmd('view.apply',camera=v))
 print(c.cmd('file.save_as',path=str(base/'mengene-r2.sc')))
finally:c.close()
