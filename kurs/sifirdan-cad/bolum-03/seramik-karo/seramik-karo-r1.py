"""Seramik karo R1 • Rev C • build123d 0.13 / 0.14 • uzunluklar mm.

Parametreler make_tile imzasındadır. Örnek değişiklik: make_tile(block_w=46).
İçe aktarınca 'part' hazır olur. Doğrudan çalıştırınca aşama ölçümleri yazılır.
Dosya yazmaz. Gerekirse başka bir betikten build123d.export_step kullanın.
R1 nominal hedefi 234707 mm³ ve [0,150] × [0,150] × [0,12] mm'de tek katı.
Köşedeki yerel düzeltmenin gerekçesi ve etkisi MODEL_LOG.md dosyasındadır.
"""
from math import isclose

from build123d import Align, Box, Part, Polygon, Pos, extrude


def make_tile(
    *,
    width=150.0, depth=150.0,                      # D1, D2
    base=7.0, low=2.0, mid=4.0, high=5.0,          # D18–D25, D36–D39
    strip_w=31.0, band_base=69.0, band_top_w=28.0, # D3–D7, D26
    triangle_h=47.0, band_h=37.0, top_h=27.0,      # D8–D11
    block_y=55.0, block_h=50.0,                    # D12–D14
    recess_w=21.0, block_w=48.0,                   # D15–D17
    corner_trim=0.001,                             # H'nin yalnız alt sol ucu
    trace=False,
) -> Part:
    """Düz arka yüzden (+Z) sekiz bölgeli tek katıyı üret."""
    top_y = depth - top_h
    band_y = triangle_h + band_h
    band_x = width - band_top_w
    toe_x = strip_w + band_base
    recess_x = strip_w + recess_w
    block_right = strip_w + block_w
    block_top = block_y + block_h
    if not (
        0 < strip_w < recess_x < block_right < band_x < width
        and 0 <= corner_trim < min(band_base, band_x - strip_w)
        and toe_x < width and 0 < triangle_h < band_y < top_y < depth
        and 0 < block_y < band_y < block_top < top_y
        and 0 < base and 0 < low < mid < high
    ):
        raise ValueError("Ölçüler Rev C bölgelerinin konum sırasını bozuyor.")

    # Birbirinden bağımsız iki doğrultu. Uzun eğik çizgi üzerinde kal.
    slope = band_y / (band_x - strip_w)
    cut_x = strip_w + corner_trim
    cut_y = slope * corner_trim
    if (block_right - strip_w) * slope >= block_y:
        raise ValueError("F alanı H bandına temas ediyor veya taşıyor.")

    # Her adım öncesi analitik beklenti. Yalnız yükseltilen bölge eklenir.
    d_area = ((width - recess_x) * (top_y - block_top)
              + (width - block_right) * (block_top - band_y))
    e_area = (width - strip_w) * top_h
    f_area = block_w * block_h
    g_area = strip_w * depth
    h_area = ((width - strip_w) * band_y
              - (band_x - strip_w) * band_y / 2
              - (width - toe_x) * triangle_h / 2
              - corner_trim * cut_y / 2)
    volume = width * depth * base

    def check(solid, name, z_max):
        bounds = solid.bounding_box()
        size = (*bounds.min, *bounds.max)
        target = (0, 0, 0, width, depth, z_max)
        actual = solid.volume
        n_solids = len(solid.solids())
        valid = solid.is_valid
        manifold = solid.is_manifold
        if trace:
            print(name, n_solids, valid, manifold, len(solid.faces()),
                  len(solid.edges()), actual, size)
        if not (n_solids == 1 and valid and manifold
                and isclose(actual, volume, rel_tol=1e-10, abs_tol=1e-7)
                and all(abs(v-t) < 1e-6 for v, t in zip(size, target))):
            raise ValueError(f"{name} aşamasında hacim, sınır veya katı hatası")

    tile = Box(width, depth, base, align=(Align.MIN,) * 3)
    tile.label = "base-plate"
    check(tile, tile.label, base)

    def add_region(name, points, rise, area):
        nonlocal tile, volume
        profile = Polygon(*points, align=None)
        profile.label = name + "-profile"
        prism = Pos(0, 0, base) * extrude(profile, amount=rise)
        prism.label = name
        volume += area * rise
        tile = tile + prism
        check(tile, name, base + rise)

    def rectangle(x0, y0, x1, y1):
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]

    # A, B, C taban üzerinde dolu kalır. D, E, F, G, H yukarı uzatılır.
    add_region("d-terrace", [
        (block_right, band_y), (width, band_y), (width, top_y),
        (recess_x, top_y), (recess_x, block_top), (block_right, block_top),
    ], low, d_area)
    add_region("e-crown", rectangle(strip_w, top_y, width, depth), mid, e_area)
    add_region("f-center", rectangle(strip_w, block_y, block_right, block_top),
               mid, f_area)
    add_region("g-strip", rectangle(0, 0, strip_w, depth), high, g_area)

    # Kırpma 0 ise nominal deneme, dört komşulu kenar check içinde reddedilir.
    band = [(cut_x, 0), (toe_x, 0), (width, triangle_h),
            (width, band_y), (band_x, band_y)]
    if corner_trim:
        band.append((cut_x, cut_y))
    add_region("h-band", band, high, h_area)
    tile.label = "seramik-karo-r1"
    return tile


part = make_tile(trace=__name__ == "__main__")

