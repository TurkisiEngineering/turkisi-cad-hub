"""Bölüm 1 mimari diyagramlarını diyagram.html'den üretir (1920x1080 PNG, Chrome + Playwright).

    python -X utf8 uret.py                 # yedisi (07 = kaynaklar ve linkler, QR'lı)
    python -X utf8 uret.py 1 4             # yalnız 01 ve 04
    python -X utf8 uret.py 7               # yalnız 07: önce qr07.js, sonra PNG, sonra her QR geri çözülür
    python -X utf8 uret.py --varlik <klasör>

Varlık klasörü (KUMPAS ve araç logoları): --varlik ya da TURKISI_VARLIK ortam değişkeni; verilmezse yayın klasöründeki
obs/varlik. Logolar repoya konmaz; yalnız üretilen PNG'ler commit edilir. Fontlar OBS katmanlarındaki gibi (Archivo,
JetBrains Mono: Google Fonts; Bahnschrift: Windows). Her görüntü önce geçici ada yazılır, sonra os.replace.
Denetim: font yüklendi mi, eksik görsel, tuval ya da kart dışına taşan öğe, 22 px'ten küçük yazı.
PNG 600 KB'yi geçerse (07'de her zaman) yanına 1280 px genişlikte, 256 renge indirilmiş hafif PNG de yazılır (<ad>-1280.png; README bunu gösterir).

07 · QR: linkler diyagram.html'deki LINK07'de (tek yer). Bu betik sayfadan adresleri okur, OpenCV QRCodeEncoder ile yerelde
matris üretir (küçük kartlar sürüm 3: M sığmazsa L, o da olmazsa sürüm 4 M; büyük iki kart sürüm serbest, M) ve src/qr07.js'e yazar; sayfa QR'ları
oradan çizer (ağdan QR kütüphanesi yüklenmez). Üretimden sonra her QR, PNG'den cv2.QRCodeDetector ile tek tek kırpılıp
çözülür; adres birebir tutmazsa SORUN yazılır. 1280'lik kopya ve %75 küçültülmüş hâl (OBS 13 · Mimari paneli) de denenir.
"""
import asyncio, json, os, sys
from pathlib import Path
from playwright.async_api import async_playwright

BURASI = Path(__file__).resolve().parent
CIKTI = BURASI.parent
ADLAR = {1: "01-buyuk-resim", 2: "02-klasor-agaci", 3: "03-tek-kaynak-uc-arac", 4: "04-yonlendirme", 5: "05-bilgi-katmani", 6: "06-bolum-plani",
         7: "07-kaynaklar"}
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


def qr_matris(url, buyuk):
    """OpenCV ile QR modül matrisi (sessiz bölge çıkarılmış), satırlar '0'/'1'. Küçük kart: sürüm 3 (M, sonra L), sığmazsa sürüm 4 M."""
    import cv2, numpy as np
    denemeler = [(None, cv2.QRCODE_ENCODER_CORRECT_LEVEL_M)] if buyuk else \
        [(3, cv2.QRCODE_ENCODER_CORRECT_LEVEL_M), (3, cv2.QRCODE_ENCODER_CORRECT_LEVEL_L), (4, cv2.QRCODE_ENCODER_CORRECT_LEVEL_M)]
    for surum, sev in denemeler:
        p = cv2.QRCodeEncoder_Params(); p.correction_level = sev
        if surum:
            p.version = surum
        try:
            m = cv2.QRCodeEncoder.create(p).encode(url)
        except cv2.error:
            continue
        if m is None or m.size == 0:
            continue
        koyu = np.argwhere(m < 128)
        y0, x0 = koyu.min(0); y1, x1 = koyu.max(0)
        s = m[y0:y1 + 1, x0:x1 + 1]
        n = s.shape[0]
        if s.shape[1] != n or (n - 17) % 4:
            continue
        v = (n - 17) // 4
        if surum and v != surum:
            continue
        return {"n": int(n), "surum": int(v), "seviye": "M" if sev == cv2.QRCODE_ENCODER_CORRECT_LEVEL_M else "L",
                "rows": ["".join("1" if s[y, x] < 128 else "0" for x in range(n)) for y in range(n)]}
    raise SystemExit(f"QR üretilemedi: {url}")


def qr_coz(png, kutular, olcek=1.0):
    """kutular: [(url, x, y, w)] PNG koordinatında; her QR'ı kenar payıyla kırpıp çözer."""
    import cv2
    img = cv2.imread(str(png)); det = cv2.QRCodeDetector(); sonuc = []
    for url, x, y, w in kutular:
        x, y, w = x * olcek, y * olcek, w * olcek
        p = max(6, int(w * .08))
        kr = img[max(0, int(y) - p):int(y + w) + p, max(0, int(x) - p):int(x + w) + p]
        val, _, _ = det.detectAndDecode(kr)
        if not val:   # büyüterek bir kez daha
            kr2 = cv2.resize(kr, None, fx=2, fy=2, interpolation=cv2.INTER_NEAREST)
            val, _, _ = det.detectAndDecode(kr2)
        if not val:   # 1280'de modül 3.3 px: gri + yumuşak büyütme + eşik (telefon kamerasının yaptığına yakın)
            g = cv2.resize(cv2.cvtColor(kr, cv2.COLOR_BGR2GRAY), None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
            val, _, _ = det.detectAndDecode(cv2.threshold(g, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1])
        sonuc.append((url, val))
    return sonuc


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
            if d == 7:   # QR matrisleri: adresler sayfadan (LINK07), matris OpenCV'den -> qr07.js
                await pg.goto(f"{url0}?d=7&v={varlik.as_uri()}", wait_until="load")
                linkler = await pg.evaluate("window.URL07")
                qr = {l["url"]: qr_matris(l["url"], l["buyuk"]) for l in linkler}
                tmp = BURASI / "_qr07.js"
                tmp.write_text("// uret.py yazar (OpenCV QRCodeEncoder, yerelde). Elle düzenlemeyin.\nwindow.QR07 = "
                               + json.dumps(qr, ensure_ascii=False) + ";\n", encoding="utf-8")
                os.replace(tmp, BURASI / "qr07.js")
                print("qr07.js: " + ", ".join(f"v{m['surum']}{m['seviye']}" for m in qr.values()))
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
            if kb > 600 or d == 7:
                from PIL import Image
                im = Image.open(hedef).convert("RGB")
                im = im.resize((1280, 720), Image.LANCZOS)
                q = im.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE if d == 7 else Image.Dither.FLOYDSTEINBERG)   # 07: QR'lar titreşimsiz kalsın
                q.save(CIKTI / f"{ADLAR[d]}-1280.png", optimize=True)
                print(f"  + {ADLAR[d]}-1280.png: {(CIKTI / f'{ADLAR[d]}-1280.png').stat().st_size / 1024:.0f} KB")
            if d == 7:
                kutular = await pg.evaluate("[...document.querySelectorAll('.qr[data-url]')].map(q => { const r = q.getBoundingClientRect();"
                                            " return [q.dataset.url, r.left, r.top, r.width, +q.dataset.k]; })")
                urls = [l["url"] for l in linkler]
                if sorted(k[0] for k in kutular) != sorted(urls):
                    sorun.append("07: çizilen QR sayısı / adresleri LINK07 ile tutmuyor")
                from PIL import Image
                im = Image.open(hedef).convert("RGB")
                k75 = CIKTI / "_07_75.png"
                im.resize((1440, 810), Image.LANCZOS).save(k75)
                tablo = []
                for ad, png, olcek in (("1920", hedef, 1.0), ("1280", CIKTI / f"{ADLAR[d]}-1280.png", 1280 / 1920), ("OBS %75", k75, .75)):
                    cz = qr_coz(png, [k[:4] for k in kutular], olcek)
                    for (url, val), k in zip(cz, kutular):
                        tablo.append((ad, url, val, k))
                k75.unlink()
                print("QR çözümü (beklenen -> çözülen):")
                for ad, url, val, k in tablo:
                    ok = val == url
                    if not ok and ad == "1920":
                        sorun.append(f"07 QR çözülmedi/yanlış: {url} -> {val!r}")
                    print(f"  {'OK  ' if ok else 'HATA'} [{ad:7}] kutu {k[3]:.0f}px, modül {k[4] * (1 if ad == '1920' else (2 / 3 if ad == '1280' else .75)):.1f}px  {url}  ->  {val!r}")
        await tar.close()
    if sorun:
        print("SORUN:\n  " + "\n  ".join(sorun))
    else:
        print("denetim: font tamam, eksik görsel yok, taşma yok, 22 px altı yazı yok" + ("; 07'deki bütün QR'lar birebir çözüldü" if 7 in secim else ""))


asyncio.run(main())
