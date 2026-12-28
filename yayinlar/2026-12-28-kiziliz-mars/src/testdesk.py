from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    bro=p.chromium.launch(channel='msedge',headless=True,args=['--mute-audio'])
    pg=bro.new_page(offline=True,viewport={'width':1400,'height':920})
    issues=[]
    pg.on('pageerror',lambda e:issues.append(str(e)))
    pg.goto((R/'KIZILIZ.html').as_uri(),timeout=90000)
    print('dashboard',pg.title(),pg.locator('button').count(),issues,flush=True)
    pg.screenshot(path=str(R/'kontrol'/'dosya.jpg'),quality=85)
    assert pg.locator('#links button').count()==14
    pg.locator('#links button').nth(8).click(timeout=15000)
    pg.wait_for_function('movie.currentTime>46 && movie.readyState>=2',timeout=18000)
    pg.evaluate('movie.pause()')
    a=pg.locator('#margin').inner_text()
    pg.locator('#weight').fill('1.95')
    b=pg.locator('#margin').inner_text()
    assert a!=b
    result={'23_controls': [a,b], 'film':pg.evaluate('[movie.duration,movie.currentTime,movie.videoWidth]')}
    for url in ['KIZILIZ.html','rapor/Muhendislik.html','rapor/Arastirma.html']:
        pg.goto((R/url).as_uri(),timeout=90000)
        assert pg.evaluate('[...document.images].every(i=>i.complete&&i.naturalWidth)')
        widths=[]
        for w in [1366,390]:
            pg.set_viewport_size({'width':w,'height':820})
            widths.append(pg.evaluate('document.documentElement.scrollWidth'))
        result[url]=widths
    print(result,issues)
    assert not issues
    (R/'kontrol'/'desktop.json').write_text(json.dumps(result))
    bro.close()
