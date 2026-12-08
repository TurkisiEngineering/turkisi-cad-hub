"""Bölüm 1 mimari diyagramlarını diyagram.html'den üretir (1920x1080 PNG, Chrome + Playwright).

    python -X utf8 uret.py                 # altısı
    python -X utf8 uret.py 1 4             # yalnız 01 ve 04
    python -X utf8 uret.py --varlik <klasör>

Varlık klasörü (KUMPAS ve araç logoları): --varlik ya da TURKISI_VARLIK ortam değişkeni; verilmezse yayın klasöründeki
obs/varlik. Logolar repoya konmaz; yalnız üretilen PNG'ler commit edilir. Fontlar OBS katmanlarındaki gibi (Archivo,
JetBrains Mono: Google Fonts; Bahnschrift: Windows). Her görüntü önce geçici ada yazılır, sonra os.replace.
Denetim: font yüklendi mi, eksik görsel, tuval ya da kart dışına taşan öğe, 22 px'ten küçük yazı.
PNG 600 KB'yi geçerse yanına 1280 px genişlikte, 256 renge indirilmiş hafif PNG de yazılır (<ad>-1280.png; README bunu gösterir).
"""
import asyncio, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

BURASI = Path(__file__).resolve().parent
CIKTI = BURASI.parent
ADLAR = {1: "01-buyuk-resim", 2: "02-klasor-agaci", 3: "03-tek-kaynak-uc-arac", 4: "04-yonlendirme", 5: "05-bilgi-katmani", 6: "06-bolum-plani"}
CHROME = Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe"
if not CHROME.exists():
    CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")


def varlik_klasoru():
    a = sys.argv[1:]
    if "--varlik" in a:
        return Path(a[a.index("--varlik") + 1])
    if os.environ.get("TURKISI_VARLIK"):
        return Path(os.environ["TURKISI_VARLIK"])
    return Path(r"C:\Turkisi-canli\sifirdan-canli\obs\varlik")


async def main():
    secim = [int(x) for x in sys.argv[1:] if x.isdigit()] or list(ADLAR)
    varlik = varlik_klasoru()
    if not (varlik / "claude.svg").exists():
        sys.exit(f"varlık klasörü bulunamadı: {varlik}")
    url0 = (BURASI / "diyagram.html").as_uri()
    sorun = []
    async with async_playwright() as p:
        tar = await p.chromium.launch(executable_path=str(CHROME), args=["--allow-file-access-from-files", "--force-color-profile=srgb"])
        ctx = await tar.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        pg = await ctx.new_page()
        for d in secim:
            await pg.goto(f"{url0}?d={d}&v={varlik.as_uri()}", wait_until="load")
            r = await pg.evaluate("window.HAZIR")
            if not r["font"] or r["img"] or r["tas"] or r["kucuk"]:
                sorun.append(f"{ADLAR[d]}: {r}")
            hedef = CIKTI / f"{ADLAR[d]}.png"
            tmp = CIKTI / f"_{ADLAR[d]}.png"
            await pg.screenshot(path=str(tmp))
            os.replace(tmp, hedef)
            kb = hedef.stat().st_size / 1024
            print(f"{hedef.name}: {kb:.0f} KB")
            if kb > 600:
                from PIL import Image
                im = Image.open(hedef).convert("RGB")
                im = im.resize((1280, 720), Image.LANCZOS)
                q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.FLOYDSTEINBERG)
                q.save(CIKTI / f"{ADLAR[d]}-1280.png", optimize=True)
                print(f"  + {ADLAR[d]}-1280.png: {(CIKTI / f'{ADLAR[d]}-1280.png').stat().st_size / 1024:.0f} KB")
        await tar.close()
    if sorun:
        print("SORUN:\n  " + "\n  ".join(sorun))
    else:
        print("denetim: font tamam, eksik görsel yok, taşma yok, 22 px altı yazı yok")


asyncio.run(main())
