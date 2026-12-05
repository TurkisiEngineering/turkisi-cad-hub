# -*- coding: utf-8 -*-
"""SolidWorks STEP çıktısını ISO 10303-21 uyumlu saf ASCII'ye çevirir ve doğrular. SolidWorks'e dokunmaz.

SW 2024 (Türkçe) STEP'e ASCII dışı baytları kaçışsız yazıyor: FILE_NAME ve gövde adları Windows-1254 (0xFD 'ı', 0xFE 'ş' ...),
PRODUCT_DEFINITION 'BİLİNMEY' UTF-8, PRODUCT_DEFINITION_FORMATION 'HERHANG\\xC4' kesik UTF-8 ('HERHANGİ'nin son baytı yok).
Son işlem: yalnız tırnak içi dizgilere dokunulur; her dizgi AYRI çözülür:
  1) UTF-8 (katı) çözülürse o;
  2) geçersizlik yalnız sonda eksik devam baytıysa (kesik UTF-8) önek UTF-8 çözülür, kesik harf anlamlı ASCII'ye onarılır
     (0xC4 → 'I'/'i', 0xC5 → 'S'/'s'; büyük/küçük, önceki harfe göre; tabloda yoksa (ör. 0xC3: Ç/Ö/Ü belirsiz) bayt atılır): 'HERHANGI';
  3) değilse Windows-1254.
ASCII dışı karakterler \\X2\\hhhh...\\X0\\ (UCS-2, büyük harf onaltılık; U+FFFF üstü \\X4\\) kaçışına çevrilir; ardışık karakterler tek blokta.
SW'nin kendi yazdığı küçük harfli kaçışlar (\\X2\\015f\\X0\\) büyük harfe çevrilir (ISO 10303-21 HEX = 0-9 A-F).
Satır sonları, satır sayısı, varlık numaraları ve dizgi dışı her bayt değişmez (denetlenir).

Kullanım (python -I):
  python -I step_ascii.py cevir <girdi.step> [--yaz] [--yedek <ham kopya yolu>]   # --yaz yoksa yalnız rapor
  python -I step_ascii.py dogrula <dosya.step>                                     # kendi ayrıştırıcıyla denetim
"""
import sys
import os
import re
import shutil

KESIK = {0xC4: ('I', 'i'), 0xC5: ('S', 's')}
# SW'nin kendi kaçışları küçük harf onaltılık (\X2\015f\X0\); ISO 10303-21 HEX yalnız 0-9 A-F → büyütülür
KUCUK = re.compile(rb'(\\X[24]\\)([0-9A-Fa-f]*[a-f][0-9A-Fa-f]*)(\\X0\\)')


def dizgiler(b):
    """Tırnak içi dizgilerin (başlangıç, bitiş) bayt aralıkları (tırnaklar hariç). '' kaçışı dizgi içidir. /* */ yorumları atlanır."""
    out, i, n = [], 0, len(b)
    while i < n:
        c = b[i]
        if c == 0x27:  # '
            j = i + 1
            while True:
                if j >= n:
                    raise ValueError('kapanmayan dizgi, bayt %d' % i)
                if b[j] == 0x27:
                    if j + 1 < n and b[j + 1] == 0x27:
                        j += 2
                        continue
                    break
                j += 1
            out.append((i + 1, j))
            i = j + 1
        elif c == 0x2F and i + 1 < n and b[i + 1] == 0x2A:  # /*
            k = b.find(b'*/', i + 2)
            if k < 0:
                raise ValueError('kapanmayan yorum')
            i = k + 2
        else:
            i += 1
    return out


def coz(s):
    try:
        return s.decode('utf-8'), 'utf-8'
    except UnicodeDecodeError as e:
        if e.reason == 'unexpected end of data' and e.end == len(s):
            onek = s[:e.start].decode('utf-8')
            lead = s[e.start]
            if lead in KESIK:
                buyuk = bool(onek) and onek[-1].isupper()
                return onek + KESIK[lead][0 if buyuk else 1], 'kesik-utf8 onarıldı'
            return onek, 'kesik-utf8 bayt atıldı'
        return s.decode('cp1254'), 'cp1254'


def kacis(metin):
    out, blok = [], []

    def bosalt():
        if blok:
            if all(ord(ch) <= 0xFFFF for ch in blok):
                out.append('\\X2\\' + ''.join('%04X' % ord(ch) for ch in blok) + '\\X0\\')
            else:
                out.append('\\X4\\' + ''.join('%08X' % ord(ch) for ch in blok) + '\\X0\\')
            blok.clear()
    for ch in metin:
        if ord(ch) < 128:
            bosalt()
            out.append(ch)
        else:
            blok.append(ch)
    bosalt()
    return ''.join(out)


def kaciscoz(s):
    """\\X2\\...\\X0\\ ve \\X4\\ kaçışlarını Unicode'a çevirir (doğrulama ve okunur rapor için)."""
    def x2(m):
        h = m.group(1)
        return ''.join(chr(int(h[k:k + 4], 16)) for k in range(0, len(h), 4))

    def x4(m):
        h = m.group(1)
        return ''.join(chr(int(h[k:k + 8], 16)) for k in range(0, len(h), 8))
    s = re.sub(r'\\X2\\([0-9A-Fa-f]+)\\X0\\', x2, s)
    s = re.sub(r'\\X4\\([0-9A-Fa-f]+)\\X0\\', x4, s)
    return s


def iskelet(b):
    """Dizgi içleri boşaltılmış metin (yapı karşılaştırması için)."""
    parcalar, son = [], 0
    for a, z in dizgiler(b):
        parcalar.append(b[son:a])
        son = z
    parcalar.append(b[son:])
    return b''.join(parcalar)


def cevir(yol, yaz, yedek):
    b = open(yol, 'rb').read()
    dz = dizgiler(b)
    ic = set()
    for a, z in dz:
        ic.update(range(a, z))
    disari = [k for k, c in enumerate(b) if c > 127 and k not in ic]
    if disari:
        raise SystemExit('HATA: dizgi dışında ASCII dışı bayt: %s' % disari[:10])
    parcalar, son, degisen = [], 0, []
    for a, z in dz:
        s = b[a:z]
        parcalar.append(b[son:a])
        if any(c > 127 for c in s):
            metin, yontem = coz(s)
            yeni = kacis(metin).encode('ascii')
            satir = b.count(b'\n', 0, a) + 1
            degisen.append((satir, s, metin, yontem, yeni))
            parcalar.append(yeni)
        elif KUCUK.search(s):
            yeni = KUCUK.sub(lambda m: m.group(1) + m.group(2).upper() + m.group(3), s)
            degisen.append((b.count(b'\n', 0, a) + 1, s, kaciscoz(s.decode('ascii')), 'küçük harf kaçış büyütüldü', yeni))
            parcalar.append(yeni)
        else:
            parcalar.append(s)
        son = z
    parcalar.append(b[son:])
    yb = b''.join(parcalar)
    # denetimler
    assert all(c < 128 for c in yb), 'ASCII dışı bayt kaldı'
    assert b.count(b'\n') == yb.count(b'\n') and b.count(b'\r\n') == yb.count(b'\r\n'), 'satır sayısı / satır sonu değişti'
    v0 = re.findall(rb'(?m)^#(\d+)\s*=', b)
    v1 = re.findall(rb'(?m)^#(\d+)\s*=', yb)
    assert v0 == v1, 'varlık numaraları değişti'
    assert iskelet(b) == iskelet(yb), 'dizgi dışı içerik değişti'
    assert len(dizgiler(b)) == len(dizgiler(yb)), 'dizgi sayısı değişti'
    print('girdi: %s (%d bayt, %d satır, %d varlık, %d dizgi)' % (os.path.basename(yol), len(b), b.count(b'\n'), len(v0), len(dz)))
    print('ASCII dışı bayt (önce): %d; değişen dizgi: %d' % (sum(1 for c in b if c > 127), len(degisen)))
    say = {}
    for satir, s, metin, yontem, yeni in degisen:
        say[yontem] = say.get(yontem, 0) + 1
        print('  satır %5d [%s] %r -> %r -> %s' % (satir, yontem, s, metin, yeni.decode('ascii')))
    print('yöntem sayıları: %s' % say)
    print('çıktı: %d bayt, %d satır, %d varlık; ASCII dışı bayt (sonra): 0; satır yapısı, varlık numaraları ve dizgi dışı içerik aynı' % (len(yb), yb.count(b'\n'), len(v1)))
    if yaz and degisen:
        if yedek:
            shutil.copyfile(yol, yedek)
            print('ham kopya: %s' % yedek)
        gecici = yol + '.ascii_tmp'
        with open(gecici, 'wb') as f:
            f.write(yb)
        os.replace(gecici, yol)
        print('YAZILDI: %s' % yol)
    elif yaz:
        print('değişiklik yok, dosya yazılmadı')


def dogrula(yol):
    sys.path.insert(0, r'C:\Claude SolidWorks Örnekleri\30 - DIY Oyuncu Faresi\_çalışma\03 Betikler\analiz')
    import step_ayristir as sa
    import numpy as np
    b = open(yol, 'rb').read()
    sorun = []
    na = sum(1 for c in b if c > 127)
    print('dosya: %s, %d bayt, %d satır; ASCII dışı bayt: %d' % (os.path.basename(yol), len(b), b.count(b'\n'), na))
    if na:
        sorun.append('ASCII dışı bayt %d' % na)
    t = b.decode('ascii', 'replace')
    for anahtar in ('ISO-10303-21;', 'HEADER;', 'FILE_DESCRIPTION', 'FILE_NAME', 'FILE_SCHEMA', 'ENDSEC;', 'DATA;', 'END-ISO-10303-21;'):
        if anahtar not in t:
            sorun.append('eksik: ' + anahtar)
    if not t.rstrip().endswith('END-ISO-10303-21;'):
        sorun.append('son satır END-ISO-10303-21; değil')
    sema = re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']*)'", t)
    fn = re.search(r"FILE_NAME\s*\(\s*'((?:[^']|'')*)'", t)
    fd = re.search(r"FILE_DESCRIPTION\s*\(\s*\(\s*'([^']*)'", t)
    print('FILE_DESCRIPTION: %s; FILE_SCHEMA: %s' % (fd.group(1) if fd else '?', sema.group(1) if sema else '?'))
    print('FILE_NAME: %s -> %s' % (fn.group(1), kaciscoz(fn.group(1))))
    # kaçış dizileri iyi biçimli mi: her \X2\ bir \X0\ ile kapanıyor, arada yalnız 4'ün katı onaltılık
    for m in re.finditer(r'\\X2\\', t):
        mm = re.match(r'\\X2\\([0-9A-F]*)\\X0\\', t[m.start():])
        if not mm or len(mm.group(1)) % 4:
            sorun.append('bozuk \\X2\\ kaçışı, konum %d' % m.start())
    E = sa.oku(yol)
    print('varlık: %d (satır başı #n = sayımı %d)' % (len(E), len(re.findall(r'(?m)^#\d+\s*=', t))))

    def refler(v):
        if isinstance(v, tuple):
            if v[0] == 'ref':
                yield v[1]
            elif v[0] == 'typed':
                yield from refler(v[2])
        elif isinstance(v, list):
            for x in v:
                yield from refler(x)
        elif isinstance(v, dict):
            for x in v.values():
                yield from refler(x)
    eksik = 0
    for i, (tp, a) in E.items():
        for r in refler(a):
            if r not in E:
                eksik += 1
    print('çözülemeyen başvuru: %d' % eksik)
    if eksik:
        sorun.append('çözülemeyen başvuru %d' % eksik)
    tip = {}
    for i, (tp, a) in E.items():
        tip[tp] = tip.get(tp, 0) + 1
    for k in ('PRODUCT', 'PRODUCT_DEFINITION', 'NEXT_ASSEMBLY_USAGE_OCCURRENCE', 'MANIFOLD_SOLID_BREP', 'ADVANCED_FACE', 'CLOSED_SHELL'):
        print('  %s: %d' % (k, tip.get(k, 0)))
    urunler = sorted(set(kaciscoz(a[0]) for i, (tp, a) in E.items() if tp == 'PRODUCT'))
    print('ürünler: ' + ' | '.join(urunler))
    pdler = sorted(set(kaciscoz(a[0]) for i, (tp, a) in E.items() if tp == 'PRODUCT_DEFINITION'))
    pdf = sorted(set(kaciscoz(a[0]) for i, (tp, a) in E.items() if tp == 'PRODUCT_DEFINITION_FORMATION_WITH_SPECIFIED_SOURCE'))
    print('PRODUCT_DEFINITION adları: %s; PDF_WSS adları: %s' % (pdler, pdf))
    govde = sorted(kaciscoz(a[0]) for i, (tp, a) in E.items() if tp == 'MANIFOLD_SOLID_BREP')
    print('gövde adları (%d): %s' % (len(govde), ' | '.join(govde)))
    # montaj yapısı ve örnek başına kutu (kenar noktalarından; montaj koordinatı, mm). Yerleşim yönü: CDSR'deki iki temsilden
    # hangisi alt ürünün temsiliyse dönüşüm ondan öteki temsile (M = T(üst öğe) · T(alt öğe)^-1). Katılar SRR zinciriyle toplanır.
    try:
        G, pd_urun, pd_temsil, _ = sa.montaj(E)
        R = sa.R
        srr = {}
        for i, (tp, a) in E.items():
            if tp == 'SHAPE_REPRESENTATION_RELATIONSHIP':
                r1, r2 = R(a[2]), R(a[3])
                srr.setdefault(r1, []).append(r2)
                srr.setdefault(r2, []).append(r1)

        def katilar(rep, ziyaret):
            if rep in ziyaret:
                return []
            ziyaret.add(rep)
            out = [R(it) for it in E[rep][1][1] if R(it) is not None and E[R(it)][0] == 'MANIFOLD_SOLID_BREP']
            for r in srr.get(rep, []):
                out += katilar(r, ziyaret)
            return out
        pds_nauo = {i: R(a[2]) for i, (tp, a) in E.items() if tp == 'PRODUCT_DEFINITION_SHAPE' and R(a[2]) is not None and E[R(a[2])][0] == 'NEXT_ASSEMBLY_USAGE_OCCURRENCE'}
        ornek = []
        for i, (tp, a) in E.items():
            if tp != 'CONTEXT_DEPENDENT_SHAPE_REPRESENTATION':
                continue
            rel = E[R(a[0])][1]
            idt = R(rel['REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION'][0])
            rr = rel['REPRESENTATION_RELATIONSHIP']
            rep1, rep2 = R(rr[2]), R(rr[3])
            it1, it2 = (R(x) for x in E[idt][1][2:4])
            nauo = pds_nauo[R(a[1])]
            na_ = E[nauo][1]
            alt = R(na_[4])
            alt_rep = pd_temsil[alt]
            if alt_rep == rep1:
                M = G.matris(it2) @ np.linalg.inv(G.matris(it1))
            elif alt_rep == rep2:
                M = G.matris(it1) @ np.linalg.inv(G.matris(it2))
            else:
                raise ValueError('NAUO #%d: alt ürün temsili CDSR temsillerinden biri değil' % nauo)
            ornek.append((kaciscoz(pd_urun[alt]), kaciscoz(na_[1]), alt_rep, M, 'rep_1' if alt_rep == rep1 else 'rep_2'))
        print('örnekler (CDSR): %d' % len(ornek))
        genel = [np.full(3, 1e9), np.full(3, -1e9)]
        toplam = 0
        for urun, ad, rep, M, yon in sorted(ornek, key=lambda o: (o[0], o[1])):
            ks = katilar(rep, set())
            toplam += len(ks)
            pts = [G.kati_noktalari(k) for k in ks]
            pts = [p for p in pts if len(p)]
            if pts:
                q = sa.donustur(M, np.vstack(pts))
                lo, hi = q.min(0), q.max(0)
                genel[0] = np.minimum(genel[0], lo)
                genel[1] = np.maximum(genel[1], hi)
                kt = 'x %.3f…%.3f, y %.3f…%.3f, z %.3f…%.3f' % (lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
            else:
                kt = '(gövde yok)'
                sorun.append('gövdesiz örnek %s' % ad)
            print('  %-24s %-28s katı %2d, alt temsil %s, öteleme (%.3f, %.3f, %.3f); kutu %s' % (urun, ad, len(ks), yon, M[0, 3], M[1, 3], M[2, 3], kt))
        print('örneklerdeki katı toplamı: %d' % toplam)
        print('MONTAJ KUTUSU (kenar noktaları): x %.3f…%.3f, y %.3f…%.3f, z %.3f…%.3f' % (genel[0][0], genel[1][0], genel[0][1], genel[1][1], genel[0][2], genel[1][2]))
    except Exception as ex:
        sorun.append('montaj yapısı okunamadı: %r' % ex)
    print('DOĞRULAMA: ' + ('TAMAM' if not sorun else 'SORUN: ' + '; '.join(sorun)))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    if sys.argv[1] == 'cevir':
        yedek = None
        if '--yedek' in sys.argv:
            yedek = sys.argv[sys.argv.index('--yedek') + 1]
        cevir(sys.argv[2], '--yaz' in sys.argv, yedek)
    elif sys.argv[1] == 'dogrula':
        dogrula(sys.argv[2])
    else:
        raise SystemExit(__doc__)
