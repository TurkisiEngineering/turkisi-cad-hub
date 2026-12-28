"""Yedi bağımsız belge için tarayıcı ve ortam denetimi."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parents[1]
proof=json.loads((R/'kontrol/native.json').read_text())
out={}
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',headless=True,args=['--mute-audio'])
    page=b.new_page(offline=True,viewport={'width':1440,'height':900})
    errors=[]
    page.on('pageerror',lambda msg:errors.append(str(msg)))
    page.goto((R/'MONTAJ.html').as_uri(),timeout=90000)
    page.wait_for_selector('#pick a')
    assert page.locator('#pick a').count()==7
    for group in ['mobility','wheels','drone','arm','mast','sky','body']:
        page.locator('#pick a[href="#'+group+'"]').click()
        page.wait_for_function('name=>document.querySelector("#sc").href.endsWith("/"+name+".sc")',arg=group)
        text=page.locator('.stats b').all_inner_texts()
        assert list(map(int,text))==[proof[group][k] for k in ['closed','joints','links']]
        for k in ['sc','step','web','pdf','dxf','proof']:
            v=page.locator('#'+k).get_attribute('href')
            assert (R/v.split('#')[0]).is_file(),(group,k,v)
        for kind in ['hareket','patlatma','kesit']:
            page.locator('button[data-mode="'+kind+'"]').click()
            if kind=='kesit':
                page.wait_for_function('document.querySelector("#drawing").naturalWidth>0')
                assert page.locator('#drawing').is_visible()
            else:
                page.wait_for_function('v.readyState>=2 && v.currentTime>0')
                length=page.evaluate('v.duration')
                assert length==(8 if kind=='hareket' else 5)
                if group=='mobility' and kind=='hareket':
                    page.evaluate("v.pause();v.currentTime=4")
                    page.wait_for_function('v.readyState>=2 && !v.seeking')
                    page.screenshot(path=str(R/'kontrol/library.jpg'),quality=93)
            dest=page.locator('#file').get_attribute('href')
            assert (R/dest).exists(),dest
            out.setdefault(group,[]).append(dest)
        print(group,text,flush=True)
    for w in [1366,1024,390]:
        page.set_viewport_size({'width':w,'height':844})
        overflow=page.evaluate('document.documentElement.scrollWidth-innerWidth')
        assert overflow<=0,(w,overflow)
    page.screenshot(path=str(R/'kontrol/library_mobile.jpg'),quality=89)
    assert not errors,errors
    b.close()
(R/'kontrol/library.json').write_text(json.dumps(out,indent=2),'utf8')

