from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parents[1]
out={}
with sync_playwright() as p:
    browser=p.chromium.launch(channel='msedge',headless=True,args=['--mute-audio','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    pg=browser.new_page(offline=True,viewport={'width':1366,'height':900})
    errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.goto((R/'IZLE.html').as_uri(),timeout=90000)
    pg.locator('#hold').click()
    pg.screenshot(path=str(R/'kontrol/board.jpg'),quality=89)
    for label in ['design','research']:
        pg.locator('#'+label).click()
        out[label]=pg.locator('#people a').count()
        assert out[label]==30
    pg.locator('#next').click()
    pg.wait_for_function('document.querySelector("#render").naturalWidth>0')
    assert 'R2E' in pg.locator('#caption').inner_text()
    out['archive']=pg.evaluate('handoff[1].length')
    pg.goto((R/'app/index.html').as_uri(),timeout=90000)
    pg.wait_for_function('document.querySelector("#list").options.length>25')
    pg.locator('#home').click()
    def move(g,v):
        pg.select_option('#list',g)
        pg.evaluate('value=>{const s=document.querySelector("#slide");s.value=value;s.dispatchEvent(new Event("input"))}',str(v))
        return float(pg.locator('#slide').input_value())
    out['manual_limit']=move('UAV',295)
    assert out['manual_limit']==42.5
    move('SHIELD',245)
    out['lowered_limit']=move('UAV',295)
    assert out['lowered_limit']==287.5
    move('SHIELD',0)
    pg.select_option('#list','UAV')
    assert float(pg.locator('#slide').input_value())==42.5
    pg.locator('#whole').click()
    for g in ['MAST','A1','A3','A5']:
        pg.select_option('#list',g)
        assert pg.locator('#slide').is_disabled()
    out['sky_locks']=True
    browser.close()
    assert not errors,errors
print(out)
(R/'kontrol/testboard.json').write_text(json.dumps(out,indent=2))

