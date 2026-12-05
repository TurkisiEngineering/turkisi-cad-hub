# STL dosyasinin ucgen sayisini, ikili/ASCII oldugunu ve dis kutusunu (dosya birimi) yazar. SolidWorks'e dokunmaz.
# Kullanim: python -I stl_kutu.py dosya1.stl [dosya2.stl ...]
import sys, struct, os

def ikili_mi(b):
    if len(b) < 84:
        return False
    n = struct.unpack('<I', b[80:84])[0]
    return 84 + 50 * n == len(b)

def kutu(yol):
    b = open(yol, 'rb').read()
    lo = [1e30] * 3
    hi = [-1e30] * 3
    if ikili_mi(b):
        n = struct.unpack('<I', b[80:84])[0]
        for i in range(n):
            o = 84 + 50 * i + 12
            v = struct.unpack('<9f', b[o:o + 36])
            for k in range(3):
                for j in range(3):
                    x = v[3 * k + j]
                    if x < lo[j]: lo[j] = x
                    if x > hi[j]: hi[j] = x
        tur = 'ikili'
    else:
        n = 0
        for satir in b.decode('ascii', 'ignore').splitlines():
            s = satir.split()
            if len(s) == 4 and s[0] == 'vertex':
                for j in range(3):
                    x = float(s[1 + j])
                    if x < lo[j]: lo[j] = x
                    if x > hi[j]: hi[j] = x
            elif s[:1] == ['facet']:
                n += 1
        tur = 'ascii'
    olcu = [hi[j] - lo[j] for j in range(3)]
    print('%s: %s, ucgen %d, kutu %.3f x %.3f x %.3f (X %.3f..%.3f, Y %.3f..%.3f, Z %.3f..%.3f), %d bayt' % (
        os.path.basename(yol), tur, n, olcu[0], olcu[1], olcu[2], lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], len(b)))

for y in sys.argv[1:]:
    try:
        kutu(y)
    except Exception as e:
        print('HATA', y, e)
