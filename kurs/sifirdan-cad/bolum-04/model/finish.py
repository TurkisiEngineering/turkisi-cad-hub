from live import *
c=live()
try:
 m=c.do('measure')
 print(m['total'],[(b['name'],round(b['volume_mm3'],3),b['closed']) for b in m['bodies']])
 assert m['body_count']==13 and all(b['closed'] for b in m['bodies'])
 Path('mcp-full.json').write_text(json.dumps(m,indent=2))
 print(c.cmd('browser.visibility',folder='origin',visible=False))
 cam=c.cmd('view.apply',view='iso')['camera'];print(cam)
 cam.pop('up',None)
 for name,yaw,pitch in [('Mafsal',pi/2,0),('Ust',pi/2,pi/2-1e-6),('Kapali',1.13,.39)]:
  cam.update(yaw=yaw,pitch=pitch)
  c.cmd('view.save',name=name,camera=cam)
 c.cmd('view.set_home',camera=cam)
 c.cmd('view.apply',camera=cam);c.cmd('view.fit')
 print(c.cmd('file.save_as',path=str(base/'mengene-r1.sc')))
finally:c.close()
