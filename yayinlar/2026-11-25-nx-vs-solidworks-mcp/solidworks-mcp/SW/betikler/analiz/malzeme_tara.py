# sldmat dosyalarinda plastik siniflarini ve PLA/PETG/ABS adaylarini listeler (salt okunur).
# Kullanim: python -I malzeme_tara.py <klasor|dosya> ...
import sys, re, glob, os

def oku(f):
    b = open(f, 'rb').read()
    if b[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return b.decode('utf-16')
    return b.decode('utf-8', 'ignore')

for y in sys.argv[1:]:
    dosyalar = glob.glob(os.path.join(y, '*.sldmat')) if os.path.isdir(y) else [y]
    for f in dosyalar:
        try:
            t = oku(f)
        except Exception as e:
            print('OKUNAMADI', f, e)
            continue
        print('==', f)
        for m in re.finditer(r'<classification name="([^"]*)"(.*?)</classification>', t, re.S):
            sinif = m.group(1)
            adlar = re.findall(r'<material name="([^"]*)"', m.group(2))
            aday = [a for a in adlar if re.search(r'PLA|PETG|PET\b|ABS|laktik|lactic', a, re.I)]
            if re.search(r'plasti', sinif, re.I) or aday:
                print(' sinif:', sinif, '| adet', len(adlar), '| aday:', aday[:25])
