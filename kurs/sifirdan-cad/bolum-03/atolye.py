"""Bölüm 3 • Hızlı alıştırma. Kayıtlı R1 STEP dosyasını değiştirmez."""

from pathlib import Path

from build123d import Edge, import_step

DOSYA = Path(__file__).resolve().parent / "seramik-karo" / "seramik-karo-r1.step"
# DESIGN_SPEC.md içindeki D18..D25 örnekleme noktaları. Tüm uzunluklar mm.
NOKTALAR = {
    "A": (40, 114), "B": (45, 35), "C": (140, 15), "D": (110, 100),
    "E": (90, 135), "F": (50, 75), "G": (15, 75), "H": (100, 40),
}


def dikey_kesit(kati, x, y):
    """Düşey doğrunun katı içinde kalan tek parçasının uçlarını ölç."""
    prob = Edge.make_line((x, y, -2), (x, y, 16))
    parcalar = list(kati.intersect(prob))
    if len(parcalar) != 1 or len(parcalar[0].vertices()) != 2:
        raise ValueError(f"({x}, {y}) noktasında tek bir dolu aralık bulunamadı.")
    alt, ust = sorted(v.Z for v in parcalar[0].vertices())
    return alt, ust


def main():
    model = import_step(str(DOSYA))
    katilar = list(model.solids())
    if len(katilar) != 1 or not model.is_valid or not model.is_manifold:
        raise ValueError("Tek, geçerli ve kapalı bir katı bekleniyor.")
    kati = katilar[0]
    boyut = kati.bounding_box().size
    print(f"Dış boyutlar   {boyut.X:g} × {boyut.Y:g} × {boyut.Z:g} mm")
    print(f"Hacim          {kati.volume:.6f} mm³")
    araliklar = {ad: dikey_kesit(kati, *xy) for ad, xy in NOKTALAR.items()}
    sifir = araliklar["A"][1]
    print("\nBölge      X      Y   Alt Z   Üst Z    Kot   Kalınlık   (mm)")
    for ad, (x, y) in NOKTALAR.items():
        alt, ust = araliklar[ad]
        print(f"{ad:5} {x:7} {y:6} {alt:7.2f} {ust:7.2f} {ust-sifir:6.2f} {ust-alt:10.2f}")
    print("\nA yüzünün kotu sıfır. Kalınlığını bulmak için üst Z'den alt Z'yi çıkar.")


if __name__ == "__main__":
    main()
