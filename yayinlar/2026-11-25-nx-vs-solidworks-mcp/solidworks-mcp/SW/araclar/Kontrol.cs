using System;
using System.Collections.Generic;
using System.Reflection;
using System.Text;
using System.Text.RegularExpressions;

// Teslim öncesi kontrol (SKILL.md bölüm 5). [Kontrol]::Rapor(doc) → metin rapor. Belgeyi değiştirmez (yalnız ForceRebuild3;
// bu yüzden rapordan sonra kaydet).
// Kontrol edilenler: rebuild hataları, varsayılan adlı unsurlar/taslaklar (yeniden üretilmiş yapısal eleman adı dahil), D1 gibi
// adsız ölçüler, eksik/fazla tanımlı taslaklar, delik verisi (kozmetik diş çapı, tip 48'de "kör 0" diş, "Thread Major Dia." adlı
// uç açısı), boş kesim listesi öğeleri, gövde sayısı, hacim, dış ölçüler, malzeme, özel özellikler (Boyut, Adet, HM Malzeme; HM yok ama eski ad DK Malzeme doluysa sorun),
// konfigürasyon sayısı, kaydedilmemiş değişiklik (rapordan önceki durum).
// (Güncellendi 2026-11-22, yüzey oturumu, Cad dataları oturumunun isteğiyle:) KESİN dış ölçüler (Body2.GetExtremePoint;
// GetPartBox(true) B-spline yüzeyde 2–5 mm gevşek); birden çok unsurun paylaştığı taslak bir kez sayılır (kör test 2:
// 15 taslak 18 uyarı veriyordu); varsayılan ad = bilinen SW öneki + rakam ya da harfe BİTİŞİK sayaç ("Kesit Düzlemi 3" sayılmaz).
// Konfigürasyon başına hacim: [Kontrol]::KonfHacim(doc) (konfigürasyon değiştirir, sonra geri alır).
// (2026-11-22 akşam, test seti 2:) Rapor 10/10 parçada çalıştı, yanlış alarm 0. Kaçırdıkları için [Kontrol]::Rapor2(doc) = Rapor +
// EkDenetim (aynalanmamış kozmetik dişte adsız D1/D2, Delik Sihirbazı alt taslak adları, Sac-Levha boşaltma oranı). Rapor aynen kaldı.
// Rapor2 null/parça dışı belgede ve yarıda kalan denetimde hata fırlatmaz, sorun sayar (denetim düzeltmesi; bu dallar henüz sınanmadı).
// (2026-11-23, kod doğrulama, Kontrol alanı:) Rapor2 + EkDenetim KANITLANDI: bilinçli hatalı iki deneme parçasında 6/6 hata yakalandı
// (adsız kozmetik diş D1/D2, iki Delik Sihirbazı profil alt taslağı, adsız köşe boşluğu D8, sac oran 0), düzeltilince ve kaydet-kapat-aç
// sonrası "sorun bulunmadı"; set 2'nin 9 parça kopyasında yanlış alarm yok, 405-05-006'nın bilinen adsız D1/D2'si yakalandı.
// KonfHacim düzeltmesi KANITLANDI (3 konfigürasyon, etkin olan dahil, elle hesapla birebir). Yeni: Rapor2(doc, ayriGovdeBeklenen)
// (sunum modelinde satın alınan parça / kaplama gövdesi: adlı ayrı gövdeler "beklenen" sayılır; Rapor ve Rapor2(doc) aynen kaldı).
// (2026-11-23, SW API sınama, Kontrol alanı K1–K4:) yeni Rapor3(doc[, ayriGovdeBeklenen[, camPlastik]]) = Rapor2 + ürün türü + Boyut
// ayıracı ve cam/plastikte kesin dış kutu + gövde malzemeleri + kaynaklıda çok gövde beklenen; ayrıca UrunTuru, KaynakliMi, BoyutDenetim,
// GovdeMalzemeleri, MalzemeSinifi, VeritabaniEkle. Rapor, Rapor2, EkDenetim, KonfHacim değişmedi (dosya sonundaki bölüm).
// (2026-11-23, şablon DK→HM, 15 - Şablon DK-HM:) özellik adı "DK Malzeme" → "HM Malzeme": Rapor zorunlu listesi Boyut, Adet, HM Malzeme;
// HM Malzeme boş ama eski ad DK Malzeme doluysa "Özellik adı (...): eski ad DK Malzeme; HM Malzeme yaz" satırı ve 1 sorun (kapsam başına);
// MalzemeAilesi (cam/plastik) önce HM Malzeme, yoksa DK Malzeme okur. Başka davranış değişmedi.
// (2026-11-23, 18 - Kontrol Malzeme, GrabCAD dökümü bulgusu:) hiç malzeme atanmamış parçada IPartDoc.MaterialIdName ayraçsız "Steel"
// dönüyor (yoğunluk 1000 kg/m³) ve atanmış sayılıyordu. Artık "atanmış" = IPartDoc.GetMaterialPropertyName2(aktif konfigürasyon) adı
// boş değil (ParcaMalzemesi). Rapor/Rapor2/Rapor3: "Malzeme: ATANMAMIŞ ..." + 1 sorun; MalzemeAilesi/UrunTuru HM Malzeme (yoksa DK
// Malzeme) özelliğine düşer; GovdeMalzemeleri parça malzemesini "YOK" yazar. Atanmış parçada çıktı değişmedi. Başka davranış değişmedi.
public static class Kontrol
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static object GP(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, a); }

    static readonly HashSet<string> Klasor = new HashSet<string> {
        "HistoryFolder", "SensorFolder", "DocsFolder", "DetailCabinet", "SurfaceBodyFolder", "SolidBodyFolder", "MaterialFolder",
        "EnvFolder", "CommentsFolder", "FavoriteFolder", "SelectionSetFolder", "EqnFolder", "InkMarkupFolder", "OriginProfileFeature",
        "MateReferenceGroupFolder", "CutListFolder", "SubWeldFolder", "SubAtomFolder", "BlockFolder", "LiveSectionFolder", "MarkupCommentFolder",
        "GridFeature", "ProfileCenterMark", "RefAxis_Hidden" };
    static readonly HashSet<string> SabitAd = new HashSet<string> { "Ön Düzlem", "Üst Düzlem", "Sağ Düzlem", "Orijin" };
    // Delik Sihirbazı'nın iç taslakları, kozmetik diş (aynalananı dahil) ve düz açınımın SW iç alt unsurları: adlandırma beklenmez.
    static readonly HashSet<string> IcAltUnsur = new HashSet<string> { "CosmeticThread", "DerivedCosmeticThread", "SketchBend", "OneBend", "SM3dBend", "UiBend", "FoldUpDownSketchFolder" };
    static readonly HashSet<string> DuzAcinim = new HashSet<string> { "FlatPattern", "TemplateFlatPattern" };

    public static string Rapor(object doc)
    {
        var sb = new StringBuilder();
        int sorun = 0;
        bool kirliOnce = false;
        try { kirliOnce = (bool)C(doc, "GetSaveFlag"); } catch { }
        C(doc, "ForceRebuild3", false);
        var hatali = new List<string>(); var varsayilan = new List<string>(); var taslak = new List<string>(); var olcu = new List<string>();
        var delik = new List<string>(); var bosKesim = new List<string>(); var bilgi = new List<string>();
        var gorulen = new HashSet<string>();   // paylaşılan taslak (loft + düzlemsel yüzey gibi) her sahibin altında tekrar görünür: bir kez incele
        object f = C(doc, "FirstFeature");
        while (f != null)
        {
            string ftip = (string)C(f, "GetTypeName2");
            if (gorulen.Add(Ad(f))) Incele(f, null, null, hatali, varsayilan, taslak, olcu);
            if (ftip == "WeldMemberFeat") ElemanAdi(f, varsayilan);
            if (ftip == "HoleWzd") DelikKontrol(f, delik, bilgi);
            if (ftip == "SolidBodyFolder" || ftip == "CutListFolder") KesimListesi(f, bosKesim, bilgi);
            object sub = Klasor.Contains(ftip) ? null : C(f, "GetFirstSubFeature");
            while (sub != null) { if (gorulen.Add(Ad(sub))) Incele(sub, (string)G(f, "Name"), ftip, hatali, varsayilan, taslak, olcu); sub = C(sub, "GetNextSubFeature"); }
            f = C(f, "GetNextFeature");
        }
        sorun += Bolum(sb, "Rebuild hatası olan unsurlar", hatali);
        sorun += Bolum(sb, "Varsayılan adlı unsur/taslak (anlamlı ad ver)", varsayilan);
        sorun += Bolum(sb, "Tam tanımlı olmayan taslaklar", taslak);
        sorun += Bolum(sb, "Adsız ölçüler (D1 gibi)", olcu);
        sorun += Bolum(sb, "Delik verisi (unsurlar.md, Delik Sihirbazı)", delik);
        sorun += Bolum(sb, "Boş kesim listesi öğeleri (Sw.DeleteFeature ile sil)", bosKesim);

        object[] bodies = (object[])C(doc, "GetBodies2", 0, true);
        int nb = bodies == null ? 0 : bodies.Length;
        sb.AppendFormat("Katı gövde sayısı: {0}{1}\n", nb, nb == 1 ? "" : "  <-- tek gövde beklenir mi?");
        if (nb != 1) sorun++;
        double[] mp = (double[])C(doc, "GetMassProperties");
        if (mp != null) sb.AppendFormat("Hacim: {0:0.###} mm³   Kütle: {1:0.###} kg\n", mp[3] * 1e9, mp[5]);
        double[] bx = (double[])C(doc, "GetPartBox", true);
        if (bx != null)
            sb.AppendFormat("Dış ölçüler: {0:0.###} x {1:0.###} x {2:0.###} mm  (min {3:0.##},{4:0.##},{5:0.##})\n",
                (bx[3] - bx[0]) * 1000, (bx[4] - bx[1]) * 1000, (bx[5] - bx[2]) * 1000, bx[0] * 1000, bx[1] * 1000, bx[2] * 1000);
        double[] kk = KesinKutu(doc);
        if (kk != null)
        {
            double kx = (kk[3] - kk[0]) * 1000, ky = (kk[4] - kk[1]) * 1000, kz = (kk[5] - kk[2]) * 1000;
            bool gevsek = bx != null && (Math.Abs((bx[3] - bx[0]) * 1000 - kx) > 0.05 || Math.Abs((bx[4] - bx[1]) * 1000 - ky) > 0.05 || Math.Abs((bx[5] - bx[2]) * 1000 - kz) > 0.05);
            sb.AppendFormat("Kesin dış ölçüler: {0:0.###} x {1:0.###} x {2:0.###} mm  (min {3:0.##},{4:0.##},{5:0.##}; Body2.GetExtremePoint){6}\n",
                kx, ky, kz, kk[0] * 1000, kk[1] * 1000, kk[2] * 1000, gevsek ? "  <-- GetPartBox gevşek: ölçü kontrolünde kesin ölçüyü kullan" : "");
        }
        else sb.Append("Kesin dış ölçüler: -\n");
        string mat, matHam;   // (2026-11-23, 18 - Kontrol Malzeme) MaterialIdName "Steel" (ayraçsız) malzemesiz parçada da gelir: ParcaMalzemesi
        bool matYok = ParcaMalzemesi(doc, out mat, out matHam).Length == 0;
        sb.AppendFormat("Malzeme: {0}\n", matYok ? "ATANMAMIŞ (kütle 1000 kg/m³ ile hesaplanır"
            + (matHam.Trim('|', ' ').Length > 0 ? "; MaterialIdName '" + matHam + "' atanmış sayılmadı" : "") + ")" : mat);
        if (matYok) sorun++;

        string conf = (string)G(C(doc, "GetActiveConfiguration"), "Name");
        object ext = G(doc, "Extension");
        foreach (string kapsam in new[] { conf, "" })
        {
            object cpm = GP(ext, "CustomPropertyManager", kapsam);
            var eksik = new List<string>(); var var_ = new List<string>();
            string eskiDk = null;   // (2026-11-23, şablon DK→HM) HM Malzeme yok ama eski ad DK Malzeme dolu
            foreach (string ad in new[] { "Boyut", "Adet", "HM Malzeme" })
            {
                string v = Ozellik(cpm, ad);
                if (string.IsNullOrEmpty(v))
                {
                    eksik.Add(ad);
                    if (ad == "HM Malzeme") { string dk = Ozellik(cpm, "DK Malzeme"); if (!string.IsNullOrEmpty(dk)) eskiDk = dk; }
                }
                else var_.Add(ad + " = " + v);
            }
            sb.AppendFormat("Özellikler ({0}): {1}{2}\n", kapsam == "" ? "dosya" : "konfigürasyon " + kapsam,
                var_.Count == 0 ? "-" : string.Join("; ", var_), eksik.Count == 0 ? "" : "   eksik: " + string.Join(", ", eksik));
            if (eskiDk != null)
            {
                sb.AppendFormat("Özellik adı ({0}): eski ad DK Malzeme; HM Malzeme yaz (DK Malzeme = {1})\n", kapsam == "" ? "dosya" : "konfigürasyon " + kapsam, eskiDk);
                sorun++;
            }
        }
        try
        {
            string[] konfs = Konfigurasyonlar(doc);
            if (konfs.Length > 1)
                sb.AppendFormat("Konfigürasyonlar: {0} ({1}); hacmi her birinde kontrol et: [Kontrol]::KonfHacim(doc)\n", konfs.Length, string.Join(" | ", konfs));
        }
        catch { }
        bool kirli = (bool)C(doc, "GetSaveFlag");
        sb.AppendFormat("Kaydedilmemiş değişiklik: {0}{1}\n", kirliOnce ? "VAR" : "yok",
            kirli && !kirliOnce ? " (raporun ForceRebuild3'ü belgeyi kirletti; kapatmadan önce kaydet)" : "");
        foreach (string s in bilgi) sb.AppendFormat("Bilgi: {0}\n", s);
        sb.Insert(0, sorun == 0 ? "KONTROL: sorun bulunmadı\n" : "KONTROL: " + sorun + " sorun\n");
        return sb.ToString();
    }

    static string Ad(object f) { try { return (string)G(f, "Name") ?? ""; } catch { return ""; } }

    // SW'nin bilinen varsayılan önekleri (TR + EN) + rakam (araya boşluk konmuş olsa da). "Kesit Düzlemi 3" gibi kullanıcı adı eşleşmez.
    static readonly Regex VarsayilanOnek = new Regex(@"^(Çizim|3BÇizim|3B Çizim|Sketch|3DSketch|Düzlem|Plane|Eksen|Axis|Nokta|Point|Koordinat Sistemi|Coordinate System|"
        + @"Kes-Ekstrüzyon|Cut-Extrude|Yükseklik-Ekstrüzyon|Boss-Extrude|Kes-Döndür|Cut-Revolve|Yükseklik-Döndür|Boss-Revolve|Döndür|Revolve|"
        + @"Radyus|Fillet|Pah|Chamfer|Aynalama|Ayna|Mirror|LÇoğaltma|LPattern|DÇoğaltma|CirPattern|Taban-Flanş|Base-Flange|Kenar-Flanş|Edge-Flange|"
        + @"Delik|Hole|Kabuk|Shell|Süpürme|Sweep|Loft|Kes-Loft|Cut-Loft|Surface-[\p{L}/]+|Yüzey-[\p{L}/]+|Boundary-Surface|Helix/Spiral|Helis/Spiral|"
        + @"Body-[\p{L}/]+|Gövde-[\p{L}/]+|Cosmetic Thread|Kozmetik Diş)\s?\d+$", RegexOptions.IgnoreCase);

    // Varsayılan ad: bilinen önek + rakam YA DA sondaki sayaç harfe/işarete BİTİŞİK (SW sayacı boşluksuz ekler: "Surface-Trim19",
    // "Kes-Ekstrüzyon1"). Boşlukla ayrılmış sayı ("Kesit Düzlemi 3", "Sac 1,5") ve ölçü sonekleri (Ø8, M6, R2, 40x40) kullanıcı adıdır.
    static bool VarsayilanAd(string ad)
    {
        if (string.IsNullOrEmpty(ad)) return false;
        if (Regex.IsMatch(ad, @"(Ø|M|R|x)\s?\d+([.,]\d+)?$")) return false;
        if (VarsayilanOnek.IsMatch(ad)) return true;
        return Regex.IsMatch(ad, @"[^\s\d.,]\d+$");
    }

    // Kesin dış kutu [x0,y0,z0,x1,y1,z1] m: görünür katı gövdelerin ±X/±Y/±Z uç noktaları (Body2.GetExtremePoint). Gövde yok ya da hata → null.
    static double[] KesinKutu(object doc)
    {
        try
        {
            object[] gs = C(doc, "GetBodies2", 0, true) as object[];
            if (gs == null || gs.Length == 0) return null;
            double[] k = { 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
            double[][] yon = { new[] { 1.0, 0, 0 }, new[] { -1.0, 0, 0 }, new[] { 0, 1.0, 0 }, new[] { 0, -1.0, 0 }, new[] { 0, 0, 1.0 }, new[] { 0, 0, -1.0 } };
            foreach (object b in gs)
                foreach (double[] d in yon)
                {
                    try
                    {
                        object[] a = { d[0], d[1], d[2], 0.0, 0.0, 0.0 };
                        var pm = new ParameterModifier(6); pm[3] = true; pm[4] = true; pm[5] = true;
                        object r = b.GetType().InvokeMember("GetExtremePoint", BindingFlags.InvokeMethod, null, b, a, new[] { pm }, null, null);
                        if (r is bool && !(bool)r) continue;
                        for (int i = 0; i < 3; i++) { double v = Convert.ToDouble(a[3 + i]); if (v < k[i]) k[i] = v; if (v > k[3 + i]) k[3 + i] = v; }
                    }
                    catch { }
                }
            return (k[3] < k[0] || k[4] < k[1] || k[5] < k[2]) ? null : k;
        }
        catch { return null; }
    }

    static void Incele(object f, string sahibi, string sahibiTip, List<string> hatali, List<string> varsayilan, List<string> taslak, List<string> olcu)
    {
        string tip = (string)C(f, "GetTypeName2");
        string ad = (string)G(f, "Name");
        if (Klasor.Contains(tip)) return;
        string yer = sahibi == null ? ad : sahibi + " > " + ad;
        int err = Convert.ToInt32(C(f, "GetErrorCode"));
        if (err != 0) hatali.Add(yer + " (hata " + err + ")");
        bool delikIci = sahibiTip == "HoleWzd" && tip == "ProfileFeature";
        // Düz açınımın SW taslakları (Büküm-Çizgileri, Sınırlandırma-Kutusu; durum 2 normal): adı ve durumu beklenmez (114-01-005, 100-01-083).
        bool duzIci = sahibiTip != null && DuzAcinim.Contains(sahibiTip) && (tip == "ProfileFeature" || tip == "3DProfileFeature");
        if (!SabitAd.Contains(ad) && !IcAltUnsur.Contains(tip) && !delikIci && !duzIci && VarsayilanAd(ad))
            varsayilan.Add(yer + " [" + tip + "]");
        if ((tip == "ProfileFeature" || tip == "3DProfileFeature") && !duzIci)
        {
            object sk = C(f, "GetSpecificFeature2");
            int st = Convert.ToInt32(C(sk, "GetConstrainedStatus"));
            object segs = C(sk, "GetSketchSegments");
            bool bos = segs == null || ((object[])segs).Length == 0;
            if (st != 3 && !(delikIci && !bos))
                taslak.Add(yer + " (durum " + st + (st == 2 ? " eksik" : st == 4 ? " fazla" : "") + (bos ? ", yalnız nokta" : "") + ")");
        }
        object dd = C(f, "GetFirstDisplayDimension");
        while (dd != null)
        {
            object dim = C(dd, "GetDimension2", 0);
            string dn = (string)G(dim, "Name");
            // GetFirstDisplayDimension üst/alt unsurların ölçülerini de döndürür; yalnız sahibi bu unsur olanı say (FullName: Ad@Sahip@Belge).
            string[] parca = ((string)G(dim, "FullName")).Split('@');
            bool kendi = parca.Length > 1 && parca[1] == ad;
            if (kendi && Regex.IsMatch(dn, @"^D\d+$") && !delikIci && !duzIci && tip != "HoleWzd" && !IcAltUnsur.Contains(tip)) olcu.Add(dn + "@" + ad);
            dd = C(f, "GetNextDisplayDimension", dd);
        }
    }

    // Yapısal eleman adı her rebuild'de ve yeniden açılışta "<profil> <boyut>(n)" olarak yeniden üretilebiliyor (607-01-009, 112-01-102).
    // Ad sonu "(n)" ise anlamlı ad kaybolmuştur: son rebuild'den sonra adlandır, rebuild etmeden kaydet (kaynakli.md).
    static void ElemanAdi(object f, List<string> varsayilan)
    {
        try
        {
            string ad = (string)G(f, "Name");
            if (Regex.IsMatch(ad, @"\(\d+\)\s*$")) varsayilan.Add(ad + " [WeldMemberFeat; ad yeniden üretilmiş: <profil> <boyut>(n)]");
        }
        catch { }
    }

    // Delik Sihirbazı verisi: hacim kontrolünün yakalamadığı hatalar (304-03-013, 405-05-032, 102-05-013).
    static void DelikKontrol(object f, List<string> delik, List<string> bilgi)
    {
        string ad = "?";
        try
        {
            ad = (string)G(f, "Name");
            object d = C(f, "GetDefinition");
            int type = Convert.ToInt32(G(d, "Type"));
            if (type == 46 || type == 48)
            {
                double anma = 0;
                try
                {
                    Match m = Regex.Match(Convert.ToString(G(d, "FastenerSize")) ?? "", @"^M(\d+(?:[.,]\d+)?)");
                    if (m.Success) anma = double.Parse(m.Groups[1].Value.Replace(',', '.'), System.Globalization.CultureInfo.InvariantCulture) / 1000.0;
                }
                catch { }
                double td = Convert.ToDouble(G(d, "ThreadDiameter"));
                if (anma > 0 && td < anma - 1e-5)
                    delik.Add(string.Format("{0}: kozmetik diş çapı Ø{1:0.###}, anma Ø{2:0.###} (Delik.TappedNominal kullan)", ad, td * 1000, anma * 1000));
            }
            object sub = C(f, "GetFirstSubFeature");
            while (sub != null)
            {
                string st = (string)C(sub, "GetTypeName2");
                string sad = (string)G(sub, "Name");
                if (type == 48 && st == "CosmeticThread")
                {
                    try
                    {
                        object cd = C(sub, "GetDefinition");
                        int ec = Convert.ToInt32(G(cd, "EndCondition"));
                        double bd = Convert.ToDouble(G(cd, "BlindDepth"));
                        if (ec == 0 && bd < 1e-7) delik.Add(ad + " > " + sad + ": tip 48'de kozmetik diş \"kör, derinlik 0\" (Delik.FixTapped)");
                    }
                    catch { }
                }
                if (st == "ProfileFeature")
                {
                    object dd = C(sub, "GetFirstDisplayDimension");
                    while (dd != null)
                    {
                        object dim = C(dd, "GetDimension2", 0);
                        string[] parca = ((string)G(dim, "FullName")).Split('@');
                        // Uç açısı ölçüsü radyan (118° = 2,06); çap ölçüsü metre (< 0,5). Ad "Thread Major Dia." kalmışsa tip değişimi bozmuştur.
                        if ((string)G(dim, "Name") == "Thread Major Dia." && parca.Length > 1 && parca[1] == sad && Convert.ToDouble(G(dim, "SystemValue")) > 0.5)
                            delik.Add(ad + " > " + sad + ": uç açısı ölçüsünün adı \"Thread Major Dia.\" (Delik.FixTapped(doc, delik, 'Drill Angle'))");
                        dd = C(sub, "GetNextDisplayDimension", dd);
                    }
                }
                sub = C(sub, "GetNextSubFeature");
            }
        }
        catch (Exception ex) { bilgi.Add(ad + ": delik verisi okunamadı (" + ex.Message + ")"); }
    }

    // Gövdesi kalmamış kesim listesi öğeleri (gövde değişince kalıyor; 607-01-009).
    static void KesimListesi(object f, List<string> bosKesim, List<string> bilgi)
    {
        try
        {
            var l = new List<object>();
            if ((string)C(f, "GetTypeName2") == "CutListFolder") l.Add(f);
            object sub = C(f, "GetFirstSubFeature");
            while (sub != null) { if ((string)C(sub, "GetTypeName2") == "CutListFolder") l.Add(sub); sub = C(sub, "GetNextSubFeature"); }
            foreach (object k in l)
            {
                object bf = C(k, "GetSpecificFeature2");
                int n = Convert.ToInt32(C(bf, "GetBodyCount"));
                string ad = (string)G(k, "Name");
                if (n == 0 && !bosKesim.Contains(ad)) bosKesim.Add(ad);
            }
        }
        catch (Exception ex) { bilgi.Add("kesim listesi okunamadı (" + ex.Message + ")"); }
    }

    static string[] Konfigurasyonlar(object doc)
    {
        object o = C(doc, "GetConfigurationNames");
        string[] s = o as string[];
        if (s != null) return s;
        object[] a = o as object[];
        if (a == null) return new string[0];
        var l = new List<string>();
        foreach (object x in a) l.Add(Convert.ToString(x));
        return l.ToArray();
    }

    // (Eklendi 2026-11-22.) Her konfigürasyonda hacim ve gövde sayısı. Kaynaklıda API ile açılan delik "Kaynaklanmış Olarak"ta
    // kendiliğinden bastırılmaz; SetSuppression2 sonrası her konfigürasyonda hacmi kontrol et (112-01-102). Konfigürasyonları
    // sırayla etkinleştirir (ShowConfiguration2), sonunda eski etkin konfigürasyona döner. Belgeyi kirletebilir; sonra kaydet.
    public static string KonfHacim(object doc)
    {
        var sb = new StringBuilder();
        object ac = C(doc, "GetActiveConfiguration");
        if (ac == null) return "etkin konfigürasyon yok";
        string aktif = (string)G(ac, "Name");
        try
        {
            foreach (string k in Konfigurasyonlar(doc))
            {
                // (Düzeltme 2026-11-22 akşam, test seti 2: 106-06-007, 102-06-008.) Zaten etkin olan konfigürasyonda ShowConfiguration2 false
                // döndüğü için "etkinleştirilemedi" yazılıyordu: etkinse geçiş yapmadan doğrudan ölç. Çıktı biçimi aynı.
                string simdiki = null;
                try { object sc = C(doc, "GetActiveConfiguration"); if (sc != null) simdiki = (string)G(sc, "Name"); } catch { }
                bool ok = k == simdiki || (bool)C(doc, "ShowConfiguration2", k);
                if (!ok) { sb.AppendFormat("{0}: etkinleştirilemedi\n", k); continue; }
                C(doc, "ForceRebuild3", false);
                double[] mp = (double[])C(doc, "GetMassProperties");
                object[] bodies = null;
                try { bodies = (object[])C(doc, "GetBodies2", 0, true); } catch { }   // montajda GetBodies2 yok
                sb.AppendFormat("{0}: hacim {1:0.###} mm³, gövde {2}\n", k, mp == null ? double.NaN : mp[3] * 1e9, bodies == null ? 0 : bodies.Length);
            }
        }
        finally
        {
            C(doc, "ShowConfiguration2", aktif);
            C(doc, "ForceRebuild3", false);
        }
        return sb.ToString();
    }

    static string Ozellik(object cpm, string ad)
    {
        try
        {
            var args = new object[] { ad, false, "", "", false };
            var pm = new ParameterModifier(5); pm[2] = true; pm[3] = true; pm[4] = true;
            cpm.GetType().InvokeMember("Get5", BindingFlags.InvokeMethod, null, cpm, args, new[] { pm }, null, null);
            return (string)args[3];
        }
        catch { return ""; }
    }

    static int Bolum(StringBuilder sb, string baslik, List<string> l)
    {
        if (l.Count == 0) { sb.AppendFormat("{0}: yok\n", baslik); return 0; }
        sb.AppendFormat("{0}: {1}\n", baslik, l.Count);
        foreach (string s in l) sb.AppendFormat("  - {0}\n", s);
        return l.Count;
    }

    // ===== 2026-11-22 akşam (test seti 2 sentezi, Y4). Rapor'un davranışı değişmedi; ek denetimler Rapor2 / EkDenetim'de. =====

    // (Y4) Rapor + EkDenetim. İlk satır toplam sorun sayısıdır ("KONTROL: N sorun" / "KONTROL: sorun bulunmadı"). Rapor gibi
    // ForceRebuild3 yapar (belgeyi kirletir; rapordan sonra kaydet). Rapor kısmı set 2'de 10/10 parçada kanıtlandı (yanlış alarm 0);
    // EkDenetim kısmı 2026-11-23'te kanıtlandı (kod doğrulama a1–a5). (Denetim düzeltmesi, 2026-11-22 gece; null/montaj dalları sınanmadı:) null belgede "KONTROL: belge null" döner; parça
    // dışı belgede (montaj, resim: GetBodies2/GetMassProperties yok) veya Rapor hata verirse 1 sorun sayar, EkDenetim yine eklenir.
    public static string Rapor2(object doc)
    {
        if (doc == null) return "KONTROL: belge null\n";
        int belgeTipi = 1;
        try { belgeTipi = Convert.ToInt32(C(doc, "GetType")); } catch { }
        string r;
        if (belgeTipi != 1) r = "KONTROL: 1 sorun\nRapor yalnız parça için (belge tipi " + belgeTipi + "; 2 montaj, 3 resim): Rapor kısmı atlandı\n";
        else
        {
            try { r = Rapor(doc); }
            catch (Exception ex) { r = "KONTROL: 1 sorun\nRapor yarıda kaldı (" + HataMetni(ex) + ")\n"; }
        }
        int nl = r.IndexOf('\n');
        string ilk = nl < 0 ? r : r.Substring(0, nl);
        string govde = nl < 0 ? "" : r.Substring(nl + 1);
        int n0 = 0;
        Match m = Regex.Match(ilk, @"KONTROL: (\d+) sorun");
        if (m.Success) n0 = int.Parse(m.Groups[1].Value);
        int n1;
        string ek = EkDenetimIc(doc, out n1);
        int n = n0 + n1;
        return (n == 0 ? "KONTROL: sorun bulunmadı\n" : "KONTROL: " + n + " sorun" + (n1 > 0 ? " (" + n1 + " tanesi ek denetimlerden)" : "") + "\n") + govde + ek;
    }

    // (2026-11-23, kod doğrulama b) Rapor2 + ayrı gövde istisnası. ayriGovdeBeklenen = true: sunum/görsel modelde satın alınan parça
    // aynı parçada birleştirmesiz ayrı gövde olabilir (kullanıcı kararı, GrabCAD 7; SKILL §10) ve kaplama ayrı gövdedir (1a satır 28).
    // Gövde sayısı > 1 ve görünür katı gövdelerin HEPSİ adlıysa (varsayılan ad değil; "[n]" eki atılarak bakılır) Rapor'un
    // "tek gövde beklenir mi?" sorunu "ayrı gövde beklenen" satırına çevrilir ve sorun sayısından düşülür. Varsayılan adlı gövde varsa
    // sorun kalır ve adları listelenir (Yuzey.GovdeAdi). 0 veya 1 gövdede ve ayriGovdeBeklenen = false iken çıktı Rapor2(doc) ile aynıdır.
    // Kaynaklı çok gövdeli parça için değildir (kesim listesi gövde adları SW üretir).
    public static string Rapor2(object doc, bool ayriGovdeBeklenen)
    {
        string r = Rapor2(doc);
        if (!ayriGovdeBeklenen || doc == null) return r;
        try { return AyriGovde(doc, r); }
        catch (Exception ex) { return r + "Bilgi: ayrı gövde denetimi yapılamadı (" + HataMetni(ex) + "); gövde sorunu olduğu gibi sayıldı\n"; }
    }

    static string AyriGovde(object doc, string r)
    {
        string[] sat = r.Split('\n');
        int idx = -1;
        for (int i = 0; i < sat.Length; i++) if (sat[i].StartsWith("Katı gövde sayısı:")) { idx = i; break; }
        if (idx < 0 || !sat[idx].Contains("<-- tek gövde beklenir mi?")) return r;
        object[] gs = null;
        try { gs = C(doc, "GetBodies2", 0, true) as object[]; } catch { }
        int nb = gs == null ? 0 : gs.Length;
        if (nb < 2) return r;
        var adlar = new List<string>(); var varsayilanAdli = new List<string>();
        foreach (object b in gs)
        {
            string ad = "";
            try { ad = (string)G(b, "Name") ?? ""; } catch { }
            adlar.Add(ad);
            string kok = Regex.Replace(ad, @"\[\d+\]\s*$", "");
            if (kok.Trim().Length == 0 || VarsayilanAd(kok)) varsayilanAdli.Add(ad.Length == 0 ? "(adsız)" : ad);
        }
        if (varsayilanAdli.Count > 0)
        {
            sat[idx] = "Katı gövde sayısı: " + nb + "  <-- ayrı gövde beklenen (sunum modeli/kaplama) ama gövde adı varsayılan: "
                + string.Join(", ", varsayilanAdli) + " (Yuzey.GovdeAdi ile adlandır)";
            return string.Join("\n", sat);
        }
        sat[idx] = "Katı gövde sayısı: " + nb + "  (ayrı gövde beklenen: sunum modeli/kaplama; gövdeler: " + string.Join(", ", adlar) + ")";
        Match m = Regex.Match(sat[0], @"^KONTROL: (\d+) sorun(.*)$");
        if (m.Success)
        {
            int n = int.Parse(m.Groups[1].Value) - 1;
            sat[0] = n <= 0 ? "KONTROL: sorun bulunmadı" : "KONTROL: " + n + " sorun" + m.Groups[2].Value;
        }
        return string.Join("\n", sat);
    }

    // (Y4) Rapor'un set 2'de kaçırdıkları, rebuild yapmadan: aynalanmamış kozmetik dişte adsız D1/D2 (405-05-006), Delik Sihirbazı alt
    // taslaklarında varsayılan ad (405-04-001; Delik.Name2), Sac-Levha oto. boşaltma tipi/oranı (114-05-007; Sac.SetRelief; oturum içi 0 tuzağı aşağıda).
    // Okunamayan tek unsur atlanır ("Bilgi" satırı); ağaç gezintisi yarıda kalırsa (null belge, RPC hatası) 1 sorun sayılır, böylece
    // yarım denetim "sorun bulunmadı" demez. 3B konum taslağının (3DProfileFeature) varsayılan adını Rapor zaten sayıyor; burada
    // yalnız Rapor'un iç taslak sayıp atladığı ProfileFeature denetlenir (çift sayım olmasın). KANITLANDI 2026-11-23 (kod doğrulama a1–a5).
    public static string EkDenetim(object doc)
    {
        int n;
        string s = EkDenetimIc(doc, out n);
        return (n == 0 ? "EK DENETİM: sorun bulunmadı\n" : "EK DENETİM: " + n + " sorun\n") + s;
    }

    static string EkDenetimIc(object doc, out int sorun)
    {
        var sb = new StringBuilder();
        var kozmetik = new List<string>(); var delikTaslak = new List<string>(); var sac = new List<string>(); var bilgi = new List<string>();
        bool yarida = false;
        try
        {
            object f = C(doc, "FirstFeature");
            while (f != null)
            {
                string ftip = "";
                try { ftip = (string)C(f, "GetTypeName2"); } catch { }
                string fad = Ad(f);
                if (ftip == "SheetMetal") SacBosaltma(f, fad, sac, bilgi);
                if (ftip == "CosmeticThread") KozmetikOlcu(f, null, kozmetik);
                if (!Klasor.Contains(ftip))
                {
                    object sub = null;
                    try { sub = C(f, "GetFirstSubFeature"); } catch { }
                    while (sub != null)
                    {
                        string st = "";
                        try { st = (string)C(sub, "GetTypeName2"); } catch { }
                        if (st == "CosmeticThread") KozmetikOlcu(sub, fad, kozmetik);
                        if (ftip == "HoleWzd" && st == "ProfileFeature")   // 3DProfileFeature'ı Rapor.Incele zaten sayıyor
                        {
                            string sad = Ad(sub);
                            if (VarsayilanAd(sad)) delikTaslak.Add(fad + " > " + sad + " [" + st + "]");
                        }
                        try { sub = C(sub, "GetNextSubFeature"); } catch { sub = null; }
                    }
                }
                f = C(f, "GetNextFeature");
            }
        }
        catch (Exception ex) { yarida = true; bilgi.Add("ek denetim yarıda kaldı (" + HataMetni(ex) + ")"); }
        sorun = 0;
        sorun += Bolum(sb, "Kozmetik diş ölçüleri adsız (D1 derinlik, D2 çap; Sw.RenameDim)", kozmetik);
        sorun += Bolum(sb, "Delik Sihirbazı alt taslağı varsayılan adlı (Delik.Name2)", delikTaslak);
        sorun += Bolum(sb, "Sac-Levha oto. boşaltma (yeni taban flanşında oturum içinde 0 okunur, ölçüm tuzağı: kaydet-kapat-aç sonrası yeniden çalıştır; yeniden açılmış belgede de 0 ise Sac.SetRelief)", sac);
        if (yarida) { sb.Append("Ek denetim yarıda kaldı: 1 (sonuçlar eksik)\n"); sorun++; }
        foreach (string s in bilgi) sb.AppendFormat("Bilgi: {0}\n", s);
        return sb.ToString();
    }

    static string HataMetni(Exception ex)
    {
        Exception e = ex is TargetInvocationException && ex.InnerException != null ? ex.InnerException : ex;
        return e.Message;
    }

    // Aynalanmamış kozmetik dişin kendi D* ölçüleri. DerivedCosmeticThread (aynalanmış) sayılmaz: set 1'de yanlış alarm veriyordu.
    static void KozmetikOlcu(object f, string sahibi, List<string> l)
    {
        try
        {
            string ad = Ad(f);
            object dd = C(f, "GetFirstDisplayDimension");
            while (dd != null)
            {
                object dim = C(dd, "GetDimension2", 0);
                string dn = (string)G(dim, "Name");
                string[] parca = ((string)G(dim, "FullName")).Split('@');
                if (parca.Length > 1 && parca[1] == ad && Regex.IsMatch(dn, @"^D\d+$"))
                {
                    string yer = (sahibi == null ? "" : sahibi + " > ") + dn + "@" + ad;
                    if (!l.Contains(yer)) l.Add(yer);
                }
                dd = C(f, "GetNextDisplayDimension", dd);
            }
        }
        catch { }
    }

    // Sac-Levha: oto. boşaltma açık, tip 1 (dikdörtgen), oran > 0 bekleniyor (arşiv: dikdörtgen, 0,5). (2026-11-23 kod doğrulama a6:)
    // BaseFlangeOpenK'dan hemen sonra AYNI OTURUMDA oran 0 ve taban flanşında UseReliefRatio False okunur; SetRelief çağrılmadan
    // kaydet-kapat-aç sonrası 0,5 / True okundu (KD-Oran; set 2'deki 114-05-007'nin kopyası da 0,5). Yani oturum içindeki 0 ölçüm tuzağıdır;
    // bu denetim yalnız yeniden açılmış belgede güvenilirdir (bölüm başlığı bunu söyler).
    static void SacBosaltma(object f, string ad, List<string> sac, List<string> bilgi)
    {
        try
        {
            object d = C(f, "GetDefinition");
            bool oto = true; int tip = -1; double oran = double.NaN;
            try { oto = Convert.ToBoolean(G(d, "UseAutoRelief")); } catch { }
            try { tip = Convert.ToInt32(G(d, "AutoReliefType")); } catch { }
            try { oran = Convert.ToDouble(G(d, "ReliefRatio")); } catch { }
            string ozet = string.Format("{0}: oto. boşaltma {1}, tip {2}, oran {3}", ad, oto ? "açık" : "KAPALI", tip, double.IsNaN(oran) ? "?" : oran.ToString("0.###"));
            if (!oto || tip != 1 || double.IsNaN(oran) || oran < 1e-6) sac.Add(ozet + " (arşiv varsayılanı: açık, dikdörtgen = 1, oran 0,5)");
            else bilgi.Add(ozet);
        }
        catch (Exception ex) { bilgi.Add(ad + ": Sac-Levha tanımı okunamadı (" + ex.Message + ")"); }
    }

    // ===== 2026-11-23 (13 - SW API Sınama, Kontrol alanı, K1–K4). Rapor, Rapor2, EkDenetim, KonfHacim DEĞİŞMEDİ; yalnız yeni fonksiyonlar. =====
    // Rapor3(doc[, ayriGovdeBeklenen[, camPlastik]]) = Rapor2(doc, ayriGovdeBeklenen) + şu satırlar (rapor sonuna eklenir):
    //  - "Ürün türü:" UrunTuru (kaynaklı / sac / cam-plastik / plastik-talaşlı).
    //  - K4: kaynaklıda (IPartDoc.IsWeldment veya WeldmentFeature) "tek gövde beklenir mi?" sorunu düşülür, gövde satırı kesim listesi sayısını yazar.
    //  - K1: Boyut (konfigürasyon ve dosya düzeyi) içinde '*', '×' veya rakamlar arası 'X' varsa sorun; düzeltilmiş yazım önerilir (ayıraç her zaman x).
    //  - K2: cam/plastik üründe Boyut = kesin dış kutu (Body2.GetExtremePoint); sıra serbest, tolerans BoyutTol mm; eksikse önerilen değer.
    //    camPlastik verilmezse UrunTuru'na göre (cam malzeme → evet; plastik malzeme → yalnız serbest form yüz varsa evet).
    //  - K3: 2+ gövdede gövde malzemeleri; adında "kaplama" geçen gövdenin kendi SW malzemesi yoksa sorun.
    public static double BoyutTol = 1.0;   // mm; cam/plastik Boyut ile kesin dış kutu arasındaki en büyük izinli fark (tam sayıya yuvarlama ve yukarı yuvarlama dahil)

    public static string Rapor3(object doc) { return Rapor3Ic(doc, false, null); }
    public static string Rapor3(object doc, bool ayriGovdeBeklenen) { return Rapor3Ic(doc, ayriGovdeBeklenen, null); }
    public static string Rapor3(object doc, bool ayriGovdeBeklenen, bool camPlastik) { return Rapor3Ic(doc, ayriGovdeBeklenen, camPlastik); }

    static string Rapor3Ic(object doc, bool ayriGovdeBeklenen, bool? camPlastik)
    {
        string r = Rapor2(doc, ayriGovdeBeklenen);
        if (doc == null) return r;
        int belgeTipi = 1;
        try { belgeTipi = Convert.ToInt32(C(doc, "GetType")); } catch { }
        if (belgeTipi != 1) return r;
        var ek = new StringBuilder(); var bilgi = new List<string>();
        int ekSorun = 0, dusulen = 0;
        string[] sat = r.Split('\n');
        try
        {
            string kay = KaynakliMi(doc);
            string tur = UrunTuru(doc);
            bool cp = camPlastik.HasValue ? camPlastik.Value : tur.StartsWith("cam-plastik");
            ek.AppendFormat("Ürün türü: {0}{1}\n", tur.Length == 0 ? "-" : tur,
                camPlastik.HasValue ? "  (cam/plastik çağıran tarafından " + (cp ? "EVET" : "HAYIR") + " verildi)" : "");
            if (kay.Length > 0)
            {
                for (int i = 0; i < sat.Length; i++)
                {
                    if (!sat[i].StartsWith("Katı gövde sayısı:")) continue;
                    int[] ks = KesimSayilari(doc);
                    object[] gs = null;
                    try { gs = C(doc, "GetBodies2", 0, true) as object[]; } catch { }
                    int nb = gs == null ? 0 : gs.Length;
                    if (sat[i].Contains("<--")) dusulen = 1;   // Rapor'un "tek gövde" ya da AyriGovde'nin "gövde adı varsayılan" uyarısı
                    sat[i] = "Katı gövde sayısı: " + nb + "  (kaynaklı: çok gövde beklenen; kesim listesi " + ks[0] + " öğe, " + ks[1] + " gövde)";
                    if (ks[1] != nb) bilgi.Add("kesim listesindeki gövde toplamı " + ks[1] + " ≠ katı gövde sayısı " + nb + ": kesim listesini güncelle");
                    break;
                }
            }
            int bs; ek.Append(BoyutIc(doc, cp, out bs)); ekSorun += bs;
            int ms; ek.Append(GovdeMalzemeIc(doc, false, out ms)); ekSorun += ms;
        }
        catch (Exception ex) { ek.AppendFormat("Rapor3 denetimi yarıda kaldı ({0}): 1\n", HataMetni(ex)); ekSorun++; }
        foreach (string s in bilgi) ek.AppendFormat("Bilgi: {0}\n", s);
        Match m = Regex.Match(sat[0], @"^KONTROL: (\d+) sorun(.*)$");
        int n = (m.Success ? int.Parse(m.Groups[1].Value) : 0) - dusulen + ekSorun;
        sat[0] = n <= 0 ? "KONTROL: sorun bulunmadı" : "KONTROL: " + n + " sorun" + (m.Success ? m.Groups[2].Value : "")
            + (ekSorun > 0 ? " (" + ekSorun + " tanesi Rapor3 denetimlerinden)" : "");
        return string.Join("\n", sat) + ek.ToString();
    }

    // K4: kaynaklı mı? "" değilse gerekçe. IPartDoc.IsWeldment ve/veya ağaçta WeldmentFeature ("Kaynak") unsuru.
    public static string KaynakliMi(object doc)
    {
        var n = new List<string>();
        if (doc == null) return "";
        try { if (Convert.ToBoolean(C(doc, "IsWeldment"))) n.Add("IPartDoc.IsWeldment True"); } catch { }
        try
        {
            object f = C(doc, "FirstFeature");
            while (f != null) { if ((string)C(f, "GetTypeName2") == "WeldmentFeature") { n.Add("WeldmentFeature unsuru '" + Ad(f) + "'"); break; } f = C(f, "GetNextFeature"); }
        }
        catch { }
        return string.Join("; ", n.ToArray());
    }

    // Kesim listesi: [gövdeli öğe sayısı, gövde toplamı]. Üst düzey ve Katı Gövdeler altındaki CutListFolder'lar (adla tekilleştirilir).
    static int[] KesimSayilari(object doc)
    {
        int oge = 0, govde = 0;
        var gorulen = new HashSet<string>();
        try
        {
            object f = C(doc, "FirstFeature");
            while (f != null)
            {
                string t = (string)C(f, "GetTypeName2");
                var l = new List<object>();
                if (t == "CutListFolder") l.Add(f);
                if (t == "SolidBodyFolder" || t == "CutListFolder")
                {
                    object sub = C(f, "GetFirstSubFeature");
                    while (sub != null) { if ((string)C(sub, "GetTypeName2") == "CutListFolder") l.Add(sub); sub = C(sub, "GetNextSubFeature"); }
                }
                foreach (object k in l)
                {
                    if (!gorulen.Add(Ad(k))) continue;
                    int b = Convert.ToInt32(C(C(k, "GetSpecificFeature2"), "GetBodyCount"));
                    if (b > 0) { oge++; govde += b; }
                }
                f = C(f, "GetNextFeature");
            }
        }
        catch { }
        return new[] { oge, govde };
    }

    // K2: ürün türü. Dönen metin önekle başlar: "kaynaklı:", "sac:", "cam-plastik:", "plastik-talaşlı:" ya da "" (bilinmiyor/öteki).
    // Cam malzeme → her zaman cam-plastik. Plastik malzeme → serbest form yüz (Identity 4006 B-spline, 4008 ofset, 4009 ekstrüzyon,
    // 4010 dönel yüzey; 4007 radyus blend sayılmaz) varsa cam-plastik (döküm/şişirme), yoksa plastik-talaşlı (Delrin/PVC/Teflon blok:
    // Boyut = ham malzeme). Malzeme: önce SW malzemesinin sldmat sınıfı (Plastikler/Plastics/Plastik; adı Cam/Glass), SW malzemesi yoksa HM Malzeme (yoksa eski ad DK Malzeme) sözcükleri.
    public static string UrunTuru(object doc)
    {
        if (doc == null) return "";
        string k = KaynakliMi(doc);
        if (k.Length > 0) return "kaynaklı: " + k;
        try
        {
            object f = C(doc, "FirstFeature");
            while (f != null) { if ((string)C(f, "GetTypeName2") == "SheetMetal") return "sac: Sac-Levha unsuru '" + Ad(f) + "'"; f = C(f, "GetNextFeature"); }
        }
        catch { }
        string aile = MalzemeAilesi(doc);
        if (aile.Length == 0) return "";
        if (aile.StartsWith("cam")) return "cam-plastik: " + aile;
        int sy = SerbestYuz(doc);
        if (sy > 0) return "cam-plastik: " + aile + ", serbest form yüz " + sy;
        return "plastik-talaşlı: " + aile + ", serbest form yüz yok (Boyut = ham malzeme; döküm/şişirme ürünse Rapor3(doc, ayriGovdeBeklenen, true))";
    }

    static int SerbestYuz(object doc)
    {
        int n = 0;
        try
        {
            object[] gs = C(doc, "GetBodies2", 0, true) as object[];
            if (gs == null) return 0;
            foreach (object b in gs)
            {
                object[] fs = C(b, "GetFaces") as object[];
                if (fs == null) continue;
                foreach (object fc in fs)
                {
                    try { int id = Convert.ToInt32(C(C(fc, "GetSurface"), "Identity")); if (id == 4006 || id == 4008 || id == 4009 || id == 4010) n++; } catch { }
                }
            }
        }
        catch { }
        return n;
    }

    static readonly Regex DkCam = new Regex(@"(^|[^\p{L}])(cam|glass)([^\p{L}]|$)", RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);
    static readonly Regex DkPlastik = new Regex(@"(^|[^\p{L}])(plastik|plastic|pet|pp|pe|hdpe|ldpe|pvc|ps|abs|pc|pmma|akrilik|polietilen|polipropilen|polikarbonat|delrin|pom|teflon|ptfe|naylon|poliamid)([^\p{L}]|$)", RegexOptions.IgnoreCase | RegexOptions.CultureInvariant);

    // "cam (...)" / "plastik (...)" / "". SW malzemesi atanmışsa yalnız ona bakılır (HM/DK Malzeme ile çelişse bile).
    // (2026-11-23, 18 - Kontrol Malzeme) "atanmış" = ParcaMalzemesi adı dolu; malzemesiz parçanın ayraçsız "Steel" MaterialIdName'i sayılmaz.
    static string MalzemeAilesi(object doc)
    {
        string id, ham;
        string ad = ParcaMalzemesi(doc, out id, out ham).Trim();
        if (ad.Length > 0)
        {
            string sinif = MalzemeSinifi(id);
            bool elyaf = sinif.IndexOf("Elyaf", StringComparison.OrdinalIgnoreCase) >= 0 || sinif.IndexOf("Fiber", StringComparison.OrdinalIgnoreCase) >= 0;
            if (!elyaf && Regex.IsMatch(ad, @"^(Cam|Glass)(\s|,|\(|$)", RegexOptions.IgnoreCase)) return "cam (SW malzemesi '" + ad + "', sınıf " + (sinif.Length == 0 ? "?" : sinif) + ")";
            if (sinif.StartsWith("Plasti", StringComparison.OrdinalIgnoreCase)) return "plastik (SW malzemesi '" + ad + "', sınıf " + sinif + ")";
            return "";
        }
        string dk = "", kaynak = "HM Malzeme";   // (2026-11-23, şablon DK→HM) önce HM Malzeme, yoksa eski ad DK Malzeme
        try
        {
            string conf = (string)G(C(doc, "GetActiveConfiguration"), "Name");
            object ext = G(doc, "Extension");
            dk = Ozellik(GP(ext, "CustomPropertyManager", conf), "HM Malzeme") ?? "";
            if (dk.Length == 0) dk = Ozellik(GP(ext, "CustomPropertyManager", ""), "HM Malzeme") ?? "";
            if (dk.Length == 0)
            {
                kaynak = "DK Malzeme";
                dk = Ozellik(GP(ext, "CustomPropertyManager", conf), "DK Malzeme") ?? "";
                if (dk.Length == 0) dk = Ozellik(GP(ext, "CustomPropertyManager", ""), "DK Malzeme") ?? "";
            }
        }
        catch { }
        if (dk.Length == 0) return "";
        if (DkCam.IsMatch(dk) && dk.IndexOf("elyaf", StringComparison.OrdinalIgnoreCase) < 0) return "cam (SW malzemesi yok; " + kaynak + " '" + dk + "')";
        if (DkPlastik.IsMatch(dk)) return "plastik (SW malzemesi yok; " + kaynak + " '" + dk + "')";
        return "";
    }

    // (2026-11-23, 18 - Kontrol Malzeme) Parçanın SW malzemesi. Dönen: malzeme adı; "" = ATANMAMIŞ. idName: atanmışsa MaterialIdName
    // ("veritabanı|ad|no"; boşsa "veritabanı|ad"), atanmamışsa "". ham: MaterialIdName'in ham değeri (rapor için).
    // KANIT (18 - Kontrol Malzeme\log\e1_kanit.log, <firma> Parça.PRTDOT'tan blok): hiç atanmamış parçada MaterialIdName = "Steel"
    // (ayraçsız; şablondan yeni, oturum içi ve kaydet-kapat-aç sonrası aynı), GetMaterialPropertyName2("" ve aktif konfigürasyon adı) = ""
    // ve db "", yoğunluk 1000 kg/m³. AISI 304 atanınca ad "AISI 304", db "solidworks materials", MaterialIdName
    // "solidworks materials|AISI 304|1", yoğunluk 8000. SetMaterialPropertyName2(konf, "", "") ile kaldırılınca ikisi de "".
    // Extension.MaterialIdName yok (DISP_E_UNKNOWNNAME). GetMaterialPropertyName2 çağrılamazsa yalnız ayraçlı MaterialIdName atanmış sayılır.
    static string ParcaMalzemesi(object doc, out string idName, out string ham)
    {
        idName = ""; ham = "";
        if (doc == null) return "";
        try { ham = (string)GP(doc, "MaterialIdName") ?? ""; } catch { }
        string ad = null, db = "";
        try
        {
            string conf = "";
            try { conf = (string)G(C(doc, "GetActiveConfiguration"), "Name") ?? ""; } catch { }
            object[] a = { conf, "" };
            var pm = new ParameterModifier(2); pm[1] = true;
            object r = doc.GetType().InvokeMember("GetMaterialPropertyName2", BindingFlags.InvokeMethod, null, doc, a, new[] { pm }, null, null);
            ad = (Convert.ToString(r) ?? "").Trim();
            db = (Convert.ToString(a[1]) ?? "").Trim();
        }
        catch { ad = null; }
        if (ad == null)   // GetMaterialPropertyName2 yok/hata: ayraçsız MaterialIdName ("Steel") atanmış sayılmaz
        {
            string[] p = ham.Split('|');
            ad = p.Length >= 2 ? p[1].Trim() : "";
            if (ad.Length > 0) idName = ham;
            return ad;
        }
        if (ad.Length == 0) return "";
        idName = ham.IndexOf('|') >= 0 ? ham : (db.Length > 0 ? db + "|" + ad : ad);
        return ad;
    }

    // SW malzeme veritabanları (.sldmat, XML: classification > material). Varsayılan klasörler + VeritabaniEkle(app) ile eklenenler.
    public static string[] MalzemeKlasorleri = {
        @"C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\turkish\sldmaterials",
        @"C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\english\sldmaterials",
        @"C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\Özel Malzemeler",
        @"C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\Sustainability" };
    static readonly List<string> ekVeritabani = new List<string>();
    static Dictionary<string, Dictionary<string, string>> sinifOnbellek;   // veritabanı adı (küçük harf) → malzeme adı → sınıf

    // ISldWorks.GetMaterialDatabases() yollarını ekler (kullanıcının kendi veritabanı başka klasördeyse). Dönen: eklenen yol sayısı.
    public static int VeritabaniEkle(object app)
    {
        int n = 0;
        object o = C(app, "GetMaterialDatabases");
        var l = new List<string>();
        string[] s = o as string[];
        if (s != null) l.AddRange(s);
        else { object[] a = o as object[]; if (a != null) foreach (object x in a) l.Add(Convert.ToString(x)); }
        foreach (string y in l) if (!string.IsNullOrEmpty(y) && !ekVeritabani.Contains(y)) { ekVeritabani.Add(y); n++; }
        sinifOnbellek = null;
        return n;
    }

    // Malzemenin sldmat sınıfı ("Plastikler", "Çelik", "Diğer Ametaller" ...). idName: "veritabanı|ad|no" (MaterialIdName) ya da yalnız ad.
    // Bulunamazsa "". Aynı adlı veritabanı birden çok klasörde varsa ilk okunan (Türkçe) önce gelir.
    public static string MalzemeSinifi(string idName)
    {
        if (string.IsNullOrEmpty(idName)) return "";
        string[] p = idName.Split('|');
        string db = p.Length >= 2 ? p[0].Trim().ToLowerInvariant() : "";
        string ad = (p.Length >= 2 ? p[1] : p[0]).Trim();
        if (ad.Length == 0) return "";
        SinifOnbellekKur();
        string sinif;
        Dictionary<string, string> d;
        if (db.Length > 0 && sinifOnbellek.TryGetValue(db, out d) && d.TryGetValue(ad, out sinif)) return sinif;
        foreach (var kv in sinifOnbellek) if (kv.Value.TryGetValue(ad, out sinif)) return sinif;
        return "";
    }

    static readonly Regex SldmatEtiket = new Regex(@"<(/?)(?:[\w.-]+:)?(classification|material)\b([^>]*?)(/?)>");
    static readonly Regex SldmatAd = new Regex(@"\bname=""([^""]*)""");
    static string XmlCoz(string s) { return s.Replace("&lt;", "<").Replace("&gt;", ">").Replace("&quot;", "\"").Replace("&apos;", "'").Replace("&amp;", "&"); }

    static void SinifOnbellekKur()
    {
        if (sinifOnbellek != null) return;
        var o = new Dictionary<string, Dictionary<string, string>>();
        var dosyalar = new List<string>();
        foreach (string k in MalzemeKlasorleri)
            try { if (System.IO.Directory.Exists(k)) dosyalar.AddRange(System.IO.Directory.GetFiles(k, "*.sldmat")); } catch { }
        foreach (string y in ekVeritabani)
            try { if (System.IO.File.Exists(y)) dosyalar.Add(y); else if (System.IO.Directory.Exists(y)) dosyalar.AddRange(System.IO.Directory.GetFiles(y, "*.sldmat")); } catch { }
        foreach (string dosya in dosyalar)
        {
            try
            {
                string db = System.IO.Path.GetFileNameWithoutExtension(dosya).ToLowerInvariant();
                Dictionary<string, string> d;
                if (!o.TryGetValue(db, out d)) { d = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase); o[db] = d; }
                // System.Xml'e başvurmadan (ortak Add-Type -Path ek derleme başvurusu vermiyor): etiket taraması. Dosyalar UTF-16 BOM'lu.
                string metin = System.IO.File.ReadAllText(dosya);
                var yigin = new Stack<string>();
                foreach (Match t in SldmatEtiket.Matches(metin))
                {
                    bool kapanis = t.Groups[1].Value == "/", tekil = t.Groups[4].Value == "/";
                    string tur = t.Groups[2].Value;
                    if (tur == "classification")
                    {
                        if (kapanis) { if (yigin.Count > 0) yigin.Pop(); continue; }
                        Match nm = SldmatAd.Match(t.Groups[3].Value);
                        if (!tekil) yigin.Push(nm.Success ? XmlCoz(nm.Groups[1].Value) : "");
                    }
                    else if (!kapanis && yigin.Count > 0)
                    {
                        Match nm = SldmatAd.Match(t.Groups[3].Value);
                        if (nm.Success) { string mad = XmlCoz(nm.Groups[1].Value); if (!d.ContainsKey(mad)) d[mad] = yigin.Peek(); }
                    }
                }
            }
            catch { }
        }
        sinifOnbellek = o;
    }

    // K1 + K2 tek başına. camPlastik verilmezse UrunTuru'na göre. İlk satır "BOYUT: N sorun" / "BOYUT: sorun bulunmadı". ForceRebuild3 yapmaz.
    public static string BoyutDenetim(object doc) { return BoyutDenetim(doc, doc != null && UrunTuru(doc).StartsWith("cam-plastik")); }
    public static string BoyutDenetim(object doc, bool camPlastik)
    {
        if (doc == null) return "BOYUT: belge null\n";
        int n; string s;
        try { s = BoyutIc(doc, camPlastik, out n); }
        catch (Exception ex) { s = "Boyut denetimi yarıda kaldı (" + HataMetni(ex) + ")\n"; n = 1; }
        return (n == 0 ? "BOYUT: sorun bulunmadı\n" : "BOYUT: " + n + " sorun\n") + s;
    }

    static string BoyutIc(object doc, bool cp, out int sorun)
    {
        sorun = 0;
        var sb = new StringBuilder();
        string conf = (string)G(C(doc, "GetActiveConfiguration"), "Name");
        object ext = G(doc, "Extension");
        var degerler = new List<string[]>();
        foreach (string kapsam in new[] { conf, "" })
            degerler.Add(new[] { kapsam == "" ? "dosya" : "konfigürasyon " + kapsam, Ozellik(GP(ext, "CustomPropertyManager", kapsam), "Boyut") ?? "" });
        foreach (string[] d in degerler)
        {
            if (d[1].Length == 0) continue;
            string duz = AyiracDuzelt(d[1]);
            if (duz != d[1]) { sb.AppendFormat("Boyut ayıracı ({0}): '{1}'  <-- ayıraç her zaman x: '{2}'\n", d[0], d[1], duz); sorun++; }
        }
        if (!cp) return sb.ToString();
        double[] kk = KesinKutu(doc);
        if (kk == null) { sb.Append("Boyut (cam/plastik): kesin dış kutu alınamadı  <-- gövde yok?\n"); sorun++; return sb.ToString(); }
        double[] olc = { (kk[3] - kk[0]) * 1000, (kk[4] - kk[1]) * 1000, (kk[5] - kk[2]) * 1000 };
        string kutu = string.Format("{0:0.##} x {1:0.##} x {2:0.##} mm", olc[0], olc[1], olc[2]);
        string oneri = Yuvarla(olc[0]) + "x" + Yuvarla(olc[1]) + "x" + Yuvarla(olc[2]);
        bool hicVar = false;
        foreach (string[] d in degerler)
        {
            if (d[1].Length == 0) continue;
            hicVar = true;
            double[] b = BoyutSayilari(AyiracDuzelt(d[1]));
            if (b == null || b.Length != 3) { sb.AppendFormat("Boyut (cam/plastik, {0}): '{1}'  <-- üç ölçü olmalı (kesin dış kutu {2}); önerilen '{3}'\n", d[0], d[1], kutu, oneri); sorun++; continue; }
            double fark = KutuFarki(b, olc);
            if (fark > BoyutTol + 1e-9) { sb.AppendFormat("Boyut (cam/plastik, {0}): '{1}'  <-- kesin dış kutu {2} ile uyuşmuyor (en büyük fark {3:0.##} mm > {4:0.##}); önerilen '{5}'\n", d[0], d[1], kutu, fark, BoyutTol, oneri); sorun++; }
            else sb.AppendFormat("Boyut (cam/plastik, {0}): '{1}' = kesin dış kutu {2} (en büyük fark {3:0.##} mm)\n", d[0], d[1], kutu, fark);
        }
        if (!hicVar) { sb.AppendFormat("Boyut (cam/plastik): eksik  <-- kesin dış kutu {0}; önerilen '{1}' (konfigürasyon ve dosya düzeyine yaz)\n", kutu, oneri); sorun++; }
        return sb.ToString();
    }

    // '*' ve '×' → 'x'; rakamlar arasındaki büyük 'X' → 'x' (boşluklar korunur).
    static string AyiracDuzelt(string s)
    {
        if (string.IsNullOrEmpty(s)) return s ?? "";
        string t = s.Replace('*', 'x').Replace('×', 'x');
        return Regex.Replace(t, @"(?<=\d\s*)X(?=\s*[\dØ])", "x");
    }

    // 'AxBxC' → sayılar (her parçadaki ilk sayı; virgül ondalık). Sayısız parça → null.
    static double[] BoyutSayilari(string s)
    {
        var l = new List<double>();
        foreach (string parca in s.Split('x'))
        {
            Match m = Regex.Match(parca, @"\d+(?:[.,]\d+)?");
            if (!m.Success) return null;
            l.Add(double.Parse(m.Value.Replace(',', '.'), System.Globalization.CultureInfo.InvariantCulture));
        }
        return l.ToArray();
    }

    // Sıradan bağımsız: iki üçlü küçükten büyüğe sıralanır, en büyük mutlak fark (mm).
    static double KutuFarki(double[] a, double[] b)
    {
        double[] x = (double[])a.Clone(), y = (double[])b.Clone();
        Array.Sort(x); Array.Sort(y);
        double f = 0;
        for (int i = 0; i < 3; i++) f = Math.Max(f, Math.Abs(x[i] - y[i]));
        return f;
    }

    static string Yuvarla(double v) { return Math.Round(v, 0, MidpointRounding.AwayFromZero).ToString("0", System.Globalization.CultureInfo.InvariantCulture); }

    // K3: görünür katı gövdelerin malzemesi (gövde düzeyi; yoksa parça malzemesi). Satır: "Gövde malzemeleri: Ad = malzeme (gövde|parça); ...".
    // Okuma: IBody2.GetMaterialPropertyName(konf, ref veritabanı). ATAMA İÇİN IBody2.SetMaterialProperty KULLANMA: 1 (hata yok) döndürüp
    // etkisiz kaldı (2026-11-23, sina_k3/k3b); çalışan yol: gövdeyi Body2.Select2(false, null) ile seç + IPartDoc.SetMaterialPropertyName2.
    public static string GovdeMalzemeleri(object doc)
    {
        if (doc == null) return "Gövde malzemeleri: belge null\n";
        int n;
        try { return GovdeMalzemeIc(doc, true, out n); }
        catch (Exception ex) { return "Gövde malzemeleri okunamadı (" + HataMetni(ex) + ")\n"; }
    }

    static string GovdeMalzemeIc(object doc, bool hepsi, out int sorun)
    {
        sorun = 0;
        object[] gs = null;
        try { gs = C(doc, "GetBodies2", 0, true) as object[]; } catch { }
        if (gs == null || gs.Length == 0 || (!hepsi && gs.Length < 2)) return "";
        string conf = (string)G(C(doc, "GetActiveConfiguration"), "Name");
        string pid, pham;
        string parcaAd = ParcaMalzemesi(doc, out pid, out pham);   // (2026-11-23, 18 - Kontrol Malzeme) malzemesiz parçanın ayraçsız "Steel"i sayılmaz → "YOK"
        var l = new List<string>(); var kaplamaEksik = new List<string>();
        foreach (object b in gs)
        {
            string ad = "";
            try { ad = (string)G(b, "Name") ?? ""; } catch { }
            string gm = GovdeMalzemeAdi(b, conf);
            l.Add(ad + " = " + (gm.Length > 0 ? gm + " (gövde)" : parcaAd.Length > 0 ? parcaAd + " (parça)" : "YOK"));
            if (gm.Length == 0 && ad.IndexOf("kaplama", StringComparison.OrdinalIgnoreCase) >= 0) kaplamaEksik.Add(ad);
        }
        var sb = new StringBuilder();
        sb.AppendFormat("Gövde malzemeleri: {0}\n", string.Join("; ", l.ToArray()));
        if (kaplamaEksik.Count > 0)
        {
            sb.AppendFormat("Kaplama gövdesinin kendi SW malzemesi yok: {0}  <-- 1a satır 28 (gövdeyi seç + SetMaterialPropertyName2)\n", string.Join(", ", kaplamaEksik.ToArray()));
            sorun++;
        }
        return sb.ToString();
    }

    static string GovdeMalzemeAdi(object b, string konf)
    {
        try
        {
            object[] a = { konf, "" };
            var pm = new ParameterModifier(2); pm[1] = true;
            object r = b.GetType().InvokeMember("GetMaterialPropertyName", BindingFlags.InvokeMethod, null, b, a, new[] { pm }, null, null);
            return Convert.ToString(r) ?? "";
        }
        catch { return ""; }
    }
}
