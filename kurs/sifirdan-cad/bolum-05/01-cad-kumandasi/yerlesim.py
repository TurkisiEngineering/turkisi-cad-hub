"""FreeCAD Python • Doğrulanmış, özgün STEP girdilerini konumlandır. İnternet gerekmez."""
import FreeCAD as App
import Part
import Import
import MeshPart
from pathlib import Path
from itertools import combinations
from hashlib import sha1, sha256
import json
import math
import sys

K = Path(__file__).resolve().parent
V = App.Vector
GIT = {
    "QT-Py-RP2040.step": "7faecac3897440024282c86be2961999cf31ebc6",
    "Enkoder-5880.step": "ae13027df9d57837329d2738faa7f2e6e2bfa891",
    "Cherry-MX-Plate.step": "0e6508a0c8b575687f267437c76982cafca4c68f",
    "Adafruit-MIT.txt": "19a9cd8546f62f1fe25919da52882cb67c52dbba",
    "KiSwitch-MIT.txt": "f1d0c9330b261f0ce455c3a92b17c1b780a3e18d",
    "KiSwitch-CC-BY-SA.txt": "d72235b22a282b7ba22ea5ad1f49fe6ac144faf8",
}


def xyz(v):
    return [round(float(x), 6) for x in v]


def kutu(bb):
    return {"min": xyz((bb.XMin, bb.YMin, bb.ZMin)),
            "max": xyz((bb.XMax, bb.YMax, bb.ZMax)),
            "olcu": xyz((bb.XLength, bb.YLength, bb.ZLength))}


def dogrula(isim, d, beklenen, tol=0.002):
    if len(d) != len(beklenen) or any(abs(x-y) > tol for x,y in zip(d,beklenen)):
        raise ValueError(f"{isim} ölçümü {d}, beklenen {beklenen}")


def incele(p, adet):
    if len(p.Solids) != adet or not p.isValid() or not all(s.isClosed() for s in p.Solids):
        raise ValueError("Geçersiz STEP geometrisi veya katı adedi.")
    return {"gecerli": True, "kapali_kati": adet, **kutu(p.optimalBoundingBox())}


def ag(p, yol):
    mesh = MeshPart.meshFromShape(Shape=p, LinearDeflection=.023,
                                  AngularDeflection=.16, Relative=False)
    mesh.write(str(yol))


def kaynak_oku():
    ozetler = {}
    for ad, git in GIT.items():
        veri = (K / "kaynak" / ad).read_bytes()
        git_yerel = sha1(b"blob " + str(len(veri)).encode("ascii") + b"\0" + veri).hexdigest()
        if git_yerel != git:
            raise ValueError(f"{ad} kaynak sürümüne uymuyor.")
        ozetler[ad] = {"git_blob": git, "sha256": sha256(veri).hexdigest()}
    return ozetler


def uret():
    rapor = {"birim": "mm", "FreeCAD": App.Version()[:3], "dosyalar": kaynak_oku()}
    parcalar = []
    for ad, n, hedef in [("QT-Py-RP2040", 72, [17.78,21.757,5.87]),
                          ("Enkoder-5880", 46, [25.4,25.4,25.93]),
                          ("Cherry-MX-Plate", 7, [15.6,15.6,18.6])]:
        p = Part.read(str(K / "kaynak" / (ad+".step")))
        oz = incele(p, n)
        dogrula(ad, oz["olcu"], hedef)
        rapor["dosyalar"][ad+".step"].update(oz)
        parcalar.append(p)
    kart, enkoder, mx = parcalar
    # Montaj datumu QT Py üzerinde USB-C ağız merkezi, enkoderde mil ekseni,
    # MX'te plaka temas yüzü üzerindeki artı gövde merkezi.
    bag = rapor["baglantilar"] = {}
    kart.translate(V(-23.89,5.83,5))
    usb = kart.Solids[67].optimalBoundingBox()
    agiz = V(usb.Center.x, usb.YMax, (usb.ZMax + 5 + 1.56) / 2)
    dogrula("USB-C", list(agiz), [-15,27.50,8.165])
    bag["USB_C"] = {"merkez": xyz(agiz), "yon": "+Y", "govde":kutu(usb)}
    bag["QT_Py_kart"] = kutu(kart.Solids[0].optimalBoundingBox())
    bag["QT_Py_STEMMA"] = kutu(kart.Solids[3].optimalBoundingBox())
    enkoder.rotate(V(),V(1,0,0),180)
    enkoder.translate(V(17.3,13.7,8))
    delikler = sorted([xyz(f.Surface.Center)[:2] for f in enkoder.Solids[0].Faces
                        if isinstance(f.Surface, Part.Cylinder) and abs(f.Surface.Radius-1.25)<1e-4])
    if delikler != [[19.84,-9.16],[19.84,11.16],[40.16,-9.16],[40.16,11.16]]:
        raise ValueError("Enkoder bağlantı delikleri")
    bag["enkoder_kart"] = {**kutu(enkoder.Solids[0].optimalBoundingBox()),
                          "delik_merkezleri_XY":delikler, "delik_capi":2.5}
    mil = max((f for f in enkoder.Solids[23].Faces if isinstance(f.Surface,Part.Cylinder)),
              key=lambda x: x.Area)
    dogrula("Mil", [mil.Surface.Center.x,mil.Surface.Center.y,mil.Surface.Radius],[30,1,3])
    duz = max((f for f in enkoder.Solids[23].Faces if isinstance(f.Surface,Part.Plane)
               and f.BoundBox.ZMin>22.3),key=lambda x:x.Area)
    normal = duz.normalAt(0,0)
    k = (duz.CenterOfMass-V(30,1,0)).dot(normal)
    dogrula("D yüz", [k,duz.BoundBox.ZMin,duz.BoundBox.ZMax],[1.5,22.9,29.4])
    bag["D_mil"] = {"eksen_XY":[30,1],"cap":6, "duz_yuz_normali":xyz(normal),
                    "duz_yuz_eksene_mesafe":round(k,5), "duz_yuz_Z":[22.9,29.4]}
    bag["enkoder_STEMMA"] = [kutu(enkoder.Solids[i].optimalBoundingBox()) for i in (30,29)]
    referans = {"QT_Py_RP2040":kart, "Enkoder_5880":enkoder}
    bag["MX"] = []
    for i, x in enumerate([-34.05,-15,4.05],1):
        t = mx.copy()
        b = t.optimalBoundingBox()
        z = min(f.BoundBox.ZMin for f in t.Solids[0].Faces
                if f.BoundBox.ZLength < 1e-5 and f.BoundBox.XMax>b.XMax-.002)
        dogrula("Tuş omzu", [z],[5.04252])
        t.translate(V(x-b.Center.x,-14-b.Center.y,15-z))
        dogrula("Tuş üstü", [t.optimalBoundingBox().ZMax],[25.4])
        referans[f"MX_{i}"] = t
        bag["MX"].append({"omuz_XYZ":[x,-14,15],"artı_govde_Z":25.4,
                          "kontak_Z8_kesiti":[kutu(t.Solids[j].section(Part.makePlane(
                              150,150,V(-75,-75,8))).BoundBox) for j in (3,4)]})
    rapor["yerlesim"] = {ad:kutu(p.optimalBoundingBox()) for ad,p in referans.items()}
    # Her parça çifti en az bir eksende ayrık. Pozitif sınır kutusu mesafesi
    # gerçek katılar arası uzaklığın güvenli alt sınırını verir.
    aralik = rapor["kutular_arasi_min_mesafe"] = {}
    for a,b in combinations(referans,2):
        m,n = rapor["yerlesim"][a],rapor["yerlesim"][b]
        ayrim = [max(0,m["min"][i]-n["max"][i],n["min"][i]-m["max"][i]) for i in range(3)]
        if not any(ayrim):
            raise ValueError("Çakışan bileşen kutuları")
        aralik[a+"__"+b] = round(math.hypot(*ayrim),4)
    doc = App.newDocument("CAD_Kumanda")
    nesneler = []
    for ad,p in referans.items():
        o = doc.addObject("Part::Feature", ad)
        o.Label = ad
        o.Shape = p
        nesneler.append(o)
    doc.recompute()
    Import.export(nesneler, str(K / "referans.step"))
    App.closeDocument(doc.Name)
    sonuc = Part.read(str(K / "referans.step"))
    rapor["referans"] = incele(sonuc,139)
    dogrula("Yerleşim", rapor["referans"]["olcu"], [84.55,49.3,25.93])
    (K/"kontrol.json").write_text(json.dumps(rapor,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(rapor["referans"], "En küçük kutu aralığı", min(aralik.values()), flush=True)
    if "--render" not in sys.argv:
        return
    # Yalnızca görselleştirme için parçaları yüzey rengine göre gruplandır.
    renk = {}
    for ad,p in referans.items():
        for i,t in enumerate(p.Solids):
            if ad.startswith("MX"):
                mat = ["grafit","govde","tus","pirinc","pirinc","celik","komur"][i]
            elif ad.startswith("Enkoder"):
                mat = {0:"mavi",23:"celik",29:"beyaz",30:"beyaz",45:"beyaz"}.get(i,"komur")
            else:
                mat = {0:"yesil",67:"celik",3:"beyaz",4:"beyaz",69:"altin",70:"altin"}.get(i,"komur")
            renk.setdefault(mat,[]).append(t)
    (K/"ag").mkdir(exist_ok=True)
    for ad, cisimler in renk.items():
        ag(Part.makeCompound(cisimler), K/"ag"/(ad+".stl"))


if __name__=="__main__":
    uret()
