"""İsteğe bağlı çevrimdışı tarayıcı sınaması."""
from pathlib import Path
import json, hashlib
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parent
root=base.parent
proof={'demos':{},'hashes':{f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in ['cad/mesh.npz','cad/scene.json','sim/flight.json','sim/descent.json','app/model.js','app/viewer.js','app/index.html']}}
def shot(name):
    pg.wait_for_timeout(350)
    pg.screenshot(path=str(base/(name+'.jpg')),quality=91)
def setval(k,v):
    pg.locator('#'+k).evaluate("(n,v)=>{n.value=v;n.dispatchEvent(new Event('input'))}",v)
def txt(k):return pg.locator('#'+k).text_content()
def check_parts():
    models=json.loads((root/'cad/scene.json').read_text('utf-8-sig'))['parts']
    names={'body':('Taşıyıcı gövde','HGA_AZ'),'arm':('Robot kol','A1'),'mobility':('Rocker-bogie','L'),
           'wheels':('Petek tekerlekler','WL0'),'drone':('Mini hava aracı','SHIELD'),
           'sky':('Sky Crane','SKY'),'mast':('Keşif direği','MAST')}
    proof['parts']={}
    for system,(name,joint) in names.items():
        fragment='#part-'+system
        pg.goto((base/'index.html').as_uri()+fragment)
        if system=='body':
            pg.reload()
        pg.wait_for_function("name=>document.getElementById('head').textContent===name",arg=name)
        labels=pg.locator('#systems .sys:has(input:checked) button').all_text_contents()
        n=sum(part['sys']==system for part in models)
        assert labels==[name] and txt('count').startswith(str(n)+' / ') and '1 alt sistem' in txt('count')
        assert pg.locator('#list').input_value()==joint and pg.locator('#slide').is_enabled()
        assert txt('ratio')=='%0' and txt('cutValue')=='—' and txt('play')=='▶'
        proof['parts'][fragment]=dict(name=name,parts=n,joint=joint)
        if system=='drone':
            limits=[]
            for shield in [0,245,0]:
                pg.locator('#list').select_option('SHIELD')
                setval('slide',shield)
                pg.locator('#list').select_option('UAV')
                limits.append(float(pg.locator('#slide').get_attribute('max')))
                if not shield:
                    assert float(pg.locator('#slide').input_value())<=42.5
                setval('slide',295)
                assert float(pg.locator('#slide').input_value())==limits[-1]
            assert limits==[42.5,287.5,42.5]
            proof['manual_limits_mm']=limits
        if system=='sky':
            for item in ['A1','A2','A3','A4','A5','MAST','PAN','TILT']:
                pg.locator('#list').select_option(item)
                assert pg.locator('#slide').is_disabled()
    assert sum(p['parts'] for p in proof['parts'].values())==len(models)
    print('Standalone',proof['parts'],flush=True)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge', headless=True, args=['--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage'])
    pg=browser.new_page(viewport={'width':1366,'height':800},offline=True)
    errors=[];calls=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.on('request',lambda r:calls.append(r.url))
    pg.on('console',lambda m:print(m.type,m.text[:180]) if m.type=='error' else None)
    pg.goto((base/'index.html').as_uri(),timeout=60000)
    print('Head',pg.locator('#head').text_content(),pg.locator('#count').text_content(),'Errors',errors,flush=True)
    pg.wait_for_timeout(700)
    pg.screenshot(path=str(base/'overview.jpg'),quality=90)
    assert pg.locator('canvas').count()==1 and not errors
    pg.locator('#whole').click()
    proof['count']=txt('count')
    assert '1.342 / 1.342' in txt('count')
    proof['joints']=pg.locator('#list option').count()
    assert proof['joints']==48
    assert pg.locator('#slide').is_disabled()
    assert pg.evaluate('Object.entries(KZ.joints).every(([k,j])=>j.kind==="rigid"||document.querySelector("#list option[value="+k+"]"))')
    pg.locator('#clip button').nth(1).click()
    pg.locator('#spread').evaluate("n=>{n.value=45;n.dispatchEvent(new Event('input'))}")
    pg.locator('#list').select_option('SKY')
    pg.locator('#slide').evaluate("n=>{n.value=2000;n.dispatchEvent(new Event('input'))}")
    print('Cut',pg.locator('#cutValue').text_content(),'Spread',pg.locator('#ratio').text_content(),'Joint',pg.locator('#angle').text_content(),flush=True)
    assert txt('ratio')=='%45' and txt('cutValue')!='—'
    pg.locator('#home').click()
    pg.wait_for_timeout(250)
    pg.mouse.click(500,412)
    print('Selection',pg.locator('#part').text_content(),flush=True)
    assert pg.locator('#part').text_content()
    check_parts()
    for mode in ['arm','mast','road','descent','release','flight','hub']:
        pg.goto((base/'index.html').as_uri()+'#'+mode)
        pg.wait_for_function("k=>document.getElementById('scenario').value===k && document.getElementById('status').textContent!=='—'",arg=mode)
        pg.locator('#scenario').select_option(mode)
        proof['demos'][mode]=[]
        for x in {'descent':[0,150,540,620,744,780,1000],'flight':[0,230,500,720,1000],'release':[0,600,1000],'hub':[250,750]}.get(mode,[500]):
            setval('time',x)
            proof['demos'][mode].append([x,txt('status'),pg.locator('#readout').inner_text(),txt('angle'),txt('count')])
            if (mode,x) in {('descent',620),('flight',500),('hub',250),('release',600)}:shot(mode)
        print('Demo',mode,pg.locator('#status').text_content(),flush=True)
    assert '4,20 m' in proof['demos']['flight'][2][2]
    assert '44,0 s' in proof['demos']['flight'][-1][1]
    assert 'AYRILMA' in proof['demos']['descent'][-1][2]
    assert 'TEMAS' in proof['demos']['descent'][4][2]
    assert '3,000°' in proof['demos']['hub'][0][3]
    assert '-3,000°' in proof['demos']['hub'][1][3]
    assert '295 mm' in proof['demos']['release'][-1][2]
    t=txt('status')
    pg.locator('#play').click()
    pg.wait_for_timeout(500)
    pg.locator('#play').click()
    assert t!=txt('status')
    pg.locator('#upper').click()
    setval('slide',3)
    proof['stroke']={}
    for pre in ('R1','R2'):
        for suffix in ('S','P0','P1','P2'):
            g=pre+suffix
            pg.locator('#list').select_option(g)
            proof['stroke'][g]=txt('angle')
            assert txt('angle')=='0,419 mm'
    setval('slide',-.2)
    pg.locator('#list').select_option('R1A')
    assert txt('angle')=='-1,433°'
    pg.locator('#list').select_option('R2T')
    setval('slide',35)
    for g in ['ROT1','R1T','ROT2','R2T']:
        pg.locator('#list').select_option(g)
        assert txt('angle')==('-35,0°' if '1' in g else '35,0°')
    pg.locator('#systems button').nth(5).click()
    shot('detail')
    pg.locator('#home').click()
    pg.locator('#reset').click()
    pg.set_viewport_size({'width':414,'height':900})
    pg.wait_for_timeout(250)
    pg.screenshot(path=str(base/'mobile.jpg'),quality=89)
    pg.goto((base/'index.html').as_uri()+'#flight')
    pg.wait_for_function("document.getElementById('scenario').value==='flight'")
    setval('time',500)
    shot('mobile-flight')
    assert pg.evaluate("document.documentElement.scrollWidth===innerWidth")
    assert not errors,errors
    assert all(r.startswith('file:') for r in calls),calls
    print('OK',len(calls),'local requests')
    proof.update(offline=True,requests=len(calls),errors=errors,playback=True,mobile=True,cut=True,explode=True,coupling=True,selection=True,lock=True,browser=browser.version)
    assert all(hashlib.sha256((root/k).read_bytes()).hexdigest()==v for k,v in proof['hashes'].items())
    (root/'kontrol'/'viewer_r2.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding='utf-8')
    browser.close()
