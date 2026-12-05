using System;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;

// Yüzey modelleme yardımcıları (GrabCAD yüzey oturumu, 2026-11-22). YALNIZ SolidWorks 2024'te kanıtlanmış yollar.
// Kanıt ve ayrıntı: _öğrenme\grabcad\_dokumler\_API_DENEME.md ; skill: references\yuzey-modelleme.md
// Kullanım (PowerShell): Add-Type -Path "$arac\SwCom.cs", "$arac\Yuzey.cs"   (SwCom'dan bağımsız derlenir)
//
// TEMEL TUZAK: InsertNetBlend2 ve InsertLoftRefSurface2 null DÖNDÜRÜR ama unsuru OLUŞTURUR. Bu yüzden her oluşturucu
// Yeni(...) ile çağrılır: unsur sayısı önce/sonra, son unsurun tipi ve hata kodu kontrol edilir.
public static class Yuzey
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void S(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new[] { v }); }
    static object Bos() { return new DispatchWrapper(null); }

    public static string SonHata = "";

    // ---------- Seçim ve unsur ----------
    public static void Temizle(object doc) { C(doc, "ClearSelection2", true); }

    public static bool SecAd(object doc, string ad, string tur, bool ekle, int mark)
    {
        return (bool)C(G(doc, "Extension"), "SelectByID2", ad, tur, 0.0, 0.0, 0.0, ekle, mark, Bos(), 0);
    }

    // Nokta vererek seç (SelectByID2 + koordinat, m). Loft profillerinde bağlayıcı seçilen noktaya en yakın yerden başlar.
    public static bool SecNokta(object doc, string ad, string tur, double x, double y, double z, bool ekle, int mark)
    {
        return (bool)C(G(doc, "Extension"), "SelectByID2", ad, tur, x, y, z, ekle, mark, Bos(), 0);
    }

    // Unsuru adıyla bul, Feature.Select2 ile seç (SelectByID2 tür adı gerekmez; 'REFERENCECURVES' izdüşüm eğrisini seçmedi).
    public static bool SecUnsur(object doc, string ad, bool ekle, int mark)
    {
        object f = C(doc, "FeatureByName", ad);
        return f != null && (bool)C(f, "Select2", ekle, mark);
    }

    public static void GovdeleriSec(object doc, int tur /*0 katı, 1 yüzey*/, int mark)
    {
        object[] g = C(doc, "GetBodies2", tur, true) as object[];
        if (g == null) return;
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", mark);
        foreach (object b in g) C(b, "Select2", true, sd);
    }

    // Ağacın son GERÇEK unsuru. Sac parçada yeni unsur ve taslaklar Düz-Çoğaltma'nın (FlatPattern) ÖNÜNE eklenir;
    // FeatureByPositionReverse(0) Düz-Çoğaltma'yı verir (2026-11-22: taslak yerine Düz-Çoğaltma adlandırılmıştı).
    public static object Son(object doc)
    {
        for (int i = 0; i < 8; i++)
        {
            object f = null; try { f = C(doc, "FeatureByPositionReverse", i); } catch { }
            if (f == null) return null;
            if ((string)C(f, "GetTypeName2") != "FlatPattern") return f;
        }
        return C(doc, "FeatureByPositionReverse", 0);
    }

    // Çağrıyı yap; DÖNÜŞ DEĞERİNE GÜVENME. Yeni unsur oluştuysa ve hatasızsa onu döndürür, yoksa null (SonHata'ya yazar).
    // Başarı: dönen unsur != null VE SonHata == "". Yanlış tip ya da hatalı unsurda unsur döner ama SonHata doludur.
    // TİP ADLARI: yalnız parçanın İLK KATI UNSURU olan ekstrüzyon "Extrusion"; sonraki her ekstrüzyon (birleşik, birleştirmesiz, kes) ve katı
    // loft/Döndür/Knit'ten sonraki ilk ekstrüzyon "ICE" (yuzey-test 7 +
    // arşiv dökümleri: Merge=True 27 Boss-Extrude'un hepsi ICE). Emin değilsen tipi null ver, katıda YeniKati'nin hacim denetimine güven.
    // KATI üreten/değiştiren unsurda bu YETMEZ (kör test 2: kabuk hata kodu 0, SonHata boş, hacim 0): YeniKati kullan.
    public static object Yeni(object doc, Func<object> cagri, string beklenenTip)
    {
        SonHata = "";
        int once = Convert.ToInt32(C(doc, "GetFeatureCount"));
        // Çağrıdan ÖNCE var olan son unsurlar: geriye aramada eski bir unsur (ör. parçanın ilk Extrusion'ı) yeni sanılmasın
        // (2026-11-22 doğrulama bulgusu: ikinci ekstrüzyonun tipi ICE; 'Extrusion' beklenince taban ekstrüzyonu bulunup yeniden adlandırılabilirdi).
        var eskiAd = new HashSet<string>();
        for (int i = 0; i < 10; i++) { object g = null; try { g = C(doc, "FeatureByPositionReverse", i); } catch { } if (g == null) break; try { eskiAd.Add((string)G(g, "Name")); } catch { } }
        string istisna = null;
        try { cagri(); } catch (Exception e) { istisna = (e.InnerException ?? e).Message; }
        int sonra = Convert.ToInt32(C(doc, "GetFeatureCount"));
        if (sonra <= once) { SonHata = "yeni unsur yok" + (istisna != null ? " (" + istisna + ")" : ""); return null; }
        object f = beklenenTip == "FlatPattern" ? C(doc, "FeatureByPositionReverse", 0) : Son(doc);
        string tip = (string)C(f, "GetTypeName2");
        // PowerShell $null'ı [string] parametrede "" yapar: boş tip = tip kontrolü yok (yuzey-test 5. bölüm, 2026-11-22)
        if (!string.IsNullOrEmpty(beklenenTip) && tip != beklenenTip)
        {
            // Bazı çağrılar birden çok unsur ekler (ör. loft bükümü: Sac-Levha + LoftedBend + FlatPattern); beklenen tipi YALNIZ YENİ unsurlarda geriye doğru ara
            object bulunan = null;
            for (int i = 0; i < sonra - once + 2; i++)
            {
                object g = null; try { g = C(doc, "FeatureByPositionReverse", i); } catch { }
                if (g == null) continue;
                string ga = ""; try { ga = (string)G(g, "Name"); } catch { }
                if (eskiAd.Contains(ga)) continue;
                if ((string)C(g, "GetTypeName2") == beklenenTip) { bulunan = g; break; }
            }
            if (bulunan == null) { SonHata = "beklenen tip yok: " + beklenenTip + " (son unsur " + tip + ")"; return f; }
            f = bulunan; tip = beklenenTip;
        }
        int hata = Convert.ToInt32(C(f, "GetErrorCode"));
        if (hata != 0) { SonHata = "unsur hatalı: " + tip + " hata=" + hata; return f; }
        return f;
    }

    public static string Adlandir(object f, string ad) { if (f == null) return null; S(f, "Name", ad); return (string)G(f, "Name"); }

    // ---------- Taslak ----------
    static double[] TK(object app, object sk, double x, double y, double z)
    {
        object p = C(C(app, "GetMathUtility"), "CreatePoint", new double[] { x, y, z });
        return (double[])G(C(p, "MultiplyTransform", G(sk, "ModelToSketchTransform")), "ArrayData");
    }

    // Düzlemde taslak aç. Dönen: etkin taslak.
    public static object TaslakAc(object doc, string duzlem)
    {
        Temizle(doc);
        SecAd(doc, duzlem, "PLANE", false, 0);
        C(doc, "InsertSketch2", true);
        return C(doc, "GetActiveSketch2");
    }

    // Taslağı kapat ve son unsuru (taslak) adlandır.
    public static string TaslakKapat(object doc, string ad)
    {
        C(doc, "InsertSketch2", true);
        return Adlandir(Son(doc), ad);
    }

    // 3 NOKTALI yay (model koordinatı): başlangıç a, bitiş b, yay ÜZERİNDE ara nokta k.
    // CreateArc(merkez, yön) Sağ/Üst Düzlem'de taslak ekseni ters olduğu için uzun yayı verdi; bunu kullan.
    public static object Yay3(object app, object doc, double[] a, double[] b, double[] k)
    {
        object sk = C(doc, "GetActiveSketch2");
        double[] A = TK(app, sk, a[0], a[1], a[2]), B = TK(app, sk, b[0], b[1], b[2]), K = TK(app, sk, k[0], k[1], k[2]);
        return C(G(doc, "SketchManager"), "Create3PointArc", A[0], A[1], 0.0, B[0], B[1], 0.0, K[0], K[1], 0.0);
    }

    // Spline (model koordinatı noktalar). İlk nokta = son nokta → KAPALI periyodik spline (1 segment, 1 kontur; kör test 2, 15 x 64 nokta).
    public static object Spline(object app, object doc, double[][] p)
    {
        object sk = C(doc, "GetActiveSketch2");
        var d = new double[p.Length * 3];
        for (int i = 0; i < p.Length; i++) { double[] t = TK(app, sk, p[i][0], p[i][1], p[i][2]); d[3 * i] = t[0]; d[3 * i + 1] = t[1]; }
        return C(G(doc, "SketchManager"), "CreateSpline2", d, true);
    }

    // Çoklu çizgi (açık/kapalı), UÇLAR BİRLEŞİK. CreateLine uçları kendiliğinden birleştirmez; birleşmemiş profille
    // sac loft bükümü sessizce null döner. Dönen: birleştirilen köşe sayısı (açık n nokta -> n-2, kapalı n -> n).
    public static int CokluCizgi(object app, object doc, double[][] p, bool kapali)
    {
        object sk = C(doc, "GetActiveSketch2"); object sm = G(doc, "SketchManager");
        int n = p.Length, son = kapali ? n : n - 1;
        S(sm, "AddToDB", true);
        var c = new List<object>();
        for (int i = 0; i < son; i++)
        {
            double[] a = TK(app, sk, p[i][0], p[i][1], p[i][2]), b = TK(app, sk, p[(i + 1) % n][0], p[(i + 1) % n][1], p[(i + 1) % n][2]);
            c.Add(C(sm, "CreateLine", a[0], a[1], 0.0, b[0], b[1], 0.0));
        }
        S(sm, "AddToDB", false);
        int k = 0;
        for (int i = 0; i < c.Count - (kapali ? 0 : 1); i++)
        {
            object l1 = c[i], l2 = c[(i + 1) % c.Count];
            if (l1 == null || l2 == null) continue;
            Temizle(doc);
            C(C(l1, "GetEndPoint2"), "Select4", false, Bos());
            C(C(l2, "GetStartPoint2"), "Select4", true, Bos());
            try { C(doc, "SketchAddConstraints", "sgMERGEPOINTS"); k++; } catch { }
        }
        return k;
    }

    // ---------- Referans ----------
    public static object OfsetDuzlem(object doc, string refDuzlem, double d, string ad)
    {
        Temizle(doc); SecAd(doc, refDuzlem, "PLANE", false, 0);
        object p = C(G(doc, "FeatureManager"), "InsertRefPlane", 8, d, 0, 0.0, 0, 0.0);
        return p == null ? null : (object)Adlandir(p, ad);
    }

    // İki düzlemsel taslaktan 3B eğri (izdüşüm eğrisi, taslak üstüne taslak). Tip RefCurve.
    public static object IzdusumEgrisi(object doc, string taslak1, string taslak2, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak1, false, 0); SecUnsur(doc, taslak2, true, 0);
        object f = Yeni(doc, () => C(doc, "InsertProjectedSketch2", 0), "RefCurve");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // ---------- Yüzeyler ----------
    // Boundary (Sınır yüzeyi): yon1 ve yon2 eğri/taslak unsur adları. 4 kenarlı ağda kanıtlı. Tip NetBlend.
    public static object Boundary(object doc, string[] yon1, string[] yon2, string ad)
    {
        Temizle(doc);
        bool ilk = true;
        foreach (string s in yon1) { SecUnsur(doc, s, !ilk, 1); ilk = false; }
        foreach (string s in yon2) SecUnsur(doc, s, true, 2);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertNetBlend2", (short)2, (short)yon1.Length, (short)yon2.Length, false, 1.0, false, false, false, false, false, 0.0, 0.0, false, (short)0, false, false, 0.0, false, 0.0, false, false), "NetBlend");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Loft yüzey: profiller mark 1, kılavuzlar mark 2. Tip BlendRefSurface. (Tanımı API'den okunamaz.)
    // Kör test 4 (2026-11-23): 8 açık yarım kesit + 2 kılavuz ilk denemede oluştu. Seçim denetimi (Y2 karşılaştırma önerisi): bir profil ya da
    // kılavuz seçilemezse unsur KURULMAZ, SonHata dolar (önceden kılavuz seçilemezse sessizce kılavuzsuz loft oluşabilirdi). Kılavuzun gerçekten
    // kullanıldığını Ebeveynler(unsur) ile doğrula.
    public static object LoftYuzey(object doc, string[] profiller, string[] kilavuzlar, string ad)
    {
        SonHata = ""; Temizle(doc);
        bool ilk = true;
        foreach (string s in profiller) { if (!SecUnsur(doc, s, !ilk, 1)) { SonHata = "seçim başarısız: profil '" + s + "'"; Temizle(doc); return null; } ilk = false; }
        if (kilavuzlar != null) foreach (string s in kilavuzlar) if (!SecUnsur(doc, s, true, 2)) { SonHata = "seçim başarısız: kılavuz '" + s + "'"; Temizle(doc); return null; }
        object f = Yeni(doc, () => C(doc, "InsertLoftRefSurface2", false, true, false, 1.0, (short)0, (short)0), "BlendRefSurface");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Katı loft (Blend). Her profil, EŞLENECEK KÖŞENİN hemen yanındaki model noktasından SelectByID2 ile seçilir:
    // bağlayıcı en yakın köşeden başlar. Noktasız (Select2) seçimde köşeler kaydı, hacim ~9,5 kat yanlış çıktı (hata vermeden).
    public static object KatiLoft(object doc, string[] profiller, double[][] secimNoktasi, bool birlestir, string ad)
    {
        Temizle(doc);
        for (int i = 0; i < profiller.Length; i++)
            C(G(doc, "Extension"), "SelectByID2", profiller[i], "SKETCH", secimNoktasi[i][0], secimNoktasi[i][1], secimNoktasi[i][2], i > 0, 1, Bos(), 0);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertProtrusionBlend2", false, true, false, 1.0, (short)0, (short)0, 1.0, 1.0, false, false, false, 0.0, 0.0, (short)0, birlestir, false, false, 0), "Blend");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Kes-loft (BlendCut). Profil olarak model KENARI (ör. cep tabanının dairesel kenarı) + taslak (kanıtlı); yalnız taslak profiller denenmedi; hepsi mark 1.
    public static object KesLoft(object doc, object kenarProfil, string[] taslakProfiller, string ad)
    {
        Temizle(doc);
        bool ekle = false;
        if (kenarProfil != null) { object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1); C(kenarProfil, "Select4", false, sd); ekle = true; }
        foreach (string s in taslakProfiller) { SecUnsur(doc, s, ekle, 1); ekle = true; }
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertCutBlend", false, true, false, 1.0, (short)0, (short)0, false, 0.0, 0.0, (short)0, false, false), "BlendCut");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Dairesel profiller arası Kes-Loft BURULABİLİR (hata kodu 0, hacim eksik): bağlayıcı, taslağın seçim noktasına göre kayar.
    // Taslağı merkez + r·(cos a·u + sin a·v) noktasından seçer, a = 0/90/180/270°; kalkan hacim beklenene (kesik koni:
    // π·L/3·(R²+R·r+r²), mm3) tolOran içinde eşitse unsuru tutar, değilse siler ve sonraki açıyı dener (kesloft-hiza.ps1, 2026-11-22:
    // cep kenarı Select4 + ağız taslağı 0°/90°/180°/270° → 357/199/355,5/513,1 mm3; formül 513,1).
    // kenarProfil: kenar nesnesi ya da Func<object> kenar bulucu. Silme + rebuild eski kenar nesnesini geçersiz kılar
    // (RPC_E_DISCONNECTED); bulucu verilmezse GetSafeEntity denenir.
    public static object KesLoftHizali(object doc, object kenarProfil, string taslak, double[] merkez, double r, double[] u, double[] v, double beklenenMm3, double tolOran, string ad)
    {
        string kayit = "";
        object fm = G(doc, "FeatureManager");
        Func<object> bul = kenarProfil as Func<object>;
        object guvenli = null;
        if (bul == null && kenarProfil != null) { try { guvenli = C(kenarProfil, "GetSafeEntity"); } catch { } if (guvenli == null) guvenli = kenarProfil; }
        for (int k = 0; k < 4; k++)
        {
            double a = k * Math.PI / 2, ca = Math.Cos(a), sa = Math.Sin(a);
            Temizle(doc);
            bool ekle = false;
            object kenar = bul != null ? bul() : guvenli;
            if (kenar != null) { object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1); C(kenar, "Select4", false, sd); ekle = true; }
            SecNokta(doc, taslak, "SKETCH", merkez[0] + r * (ca * u[0] + sa * v[0]), merkez[1] + r * (ca * u[1] + sa * v[1]), merkez[2] + r * (ca * u[2] + sa * v[2]), ekle, 1);
            double once = Hacim(doc);
            object f = Yeni(doc, () => C(fm, "InsertCutBlend", false, true, false, 1.0, (short)0, (short)0, false, 0.0, 0.0, (short)0, false, false), "BlendCut");
            if (f == null) { kayit += " " + (k * 90) + "°: " + SonHata + ";"; continue; }
            double kalkan = once - Hacim(doc);
            kayit += " " + (k * 90) + "°=" + Math.Round(kalkan, 1) + ";";
            if (SonHata == "" && Math.Abs(kalkan - beklenenMm3) <= tolOran * beklenenMm3) { Adlandir(f, ad); return f; }
            Temizle(doc); C(f, "Select2", false, 0); C(G(doc, "Extension"), "DeleteSelection2", 0);
        }
        SonHata = "hizalı açı bulunamadı (beklenen " + Math.Round(beklenenMm3, 1) + " mm3):" + kayit;
        return null;
    }

    // Parçanın toplam katı hacmi, mm3.
    public static double Hacim(object doc)
    {
        try { return Convert.ToDouble(G(C(G(doc, "Extension"), "CreateMassProperty"), "Volume")) * 1e9; } catch { return -1; }
    }

    // Kapalı taslaktan düzlemsel yüzey. Tip PlanarSurface.
    public static object DuzlemselYuzey(object doc, string taslak, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak, false, 0);
        object f = Yeni(doc, () => C(doc, "InsertPlanarRefSurface"), "PlanarSurface");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Gövde aynası: düzlem mark 2, gövdeler mark 256. tur 1 = yüzey gövdeleri (kanıtlı), 0 = katı (yuzey-test 5. bölümde denenir); birleştirmez. Tip MirrorSolid.
    public static object GovdeAynasi(object doc, string duzlem, int tur, string ad)
    {
        Temizle(doc); SecAd(doc, duzlem, "PLANE", false, 2); GovdeleriSec(doc, tur, 256);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertMirrorFeature2", true, false, false, false, 0), "MirrorSolid");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Ofset yüzey: verilen yüzleri seç, d (m) ofsetle (3 mm kanıtlı). 0 = yüz kopyası (yuzey-test 5. bölümde denenir). Tip OffsetRefSurface (dönüş null, unsur oluşur).
    public static object OfsetYuzey(object doc, object[] yuzler, double d, bool ters, string ad)
    {
        Temizle(doc);
        foreach (object f in yuzler) C(f, "Select4", true, Bos());
        object u = Yeni(doc, () => C(doc, "InsertOffsetSurface", d, ters), "OffsetRefSurface");
        if (u != null && SonHata == "") Adlandir(u, ad);
        return u;
    }

    // Taslaktan ekstrüzyon yüzeyi (kör, tek yön, d m). Referans/teğetlik şeridi ve kırpma aracı için. Tip ExtruRefSurface.
    public static object EkstruzyonYuzey(object doc, string taslak, double d, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak, false, 0);
        object fm = G(doc, "FeatureManager");
        object u = Yeni(doc, () => C(fm, "FeatureExtruRefSurface3", true, false, 0, 0.0, 0, 0, d, 0.0, false, false, false, false, 0.0, 0.0, false, false, false, false, false, false, false, false), "ExtruRefSurface");
        if (u != null && SonHata == "") Adlandir(u, ad);
        return u;
    }

    // Yüz Sil: secenek 0 sil (katı açılır -> yüzey gövdesi), 1 sil ve yamala, 3 teğetle doldur (yalnız 0 kanıtlı). Tip DelFace.
    public static object YuzSil(object doc, object[] yuzler, int secenek, string ad)
    {
        Temizle(doc);
        foreach (object f in yuzler) C(f, "Select4", true, Bos());
        object u = Yeni(doc, () => C(doc, "InsertDeleteFace2", secenek), "DelFace");
        if (u != null && SonHata == "") Adlandir(u, ad);
        return u;
    }

    // Gövdedeki açık (tek yüze bağlı) kenarlar
    public static object[] AcikKenarlar(object body)
    {
        var l = new List<object>();
        object[] es = C(body, "GetEdges") as object[];
        if (es != null) foreach (object e in es) { object[] fc = C(e, "GetTwoAdjacentFaces2") as object[]; int k = 0; if (fc != null) foreach (object x in fc) if (x != null) k++; if (k < 2) l.Add(e); }
        return l.ToArray();
    }

    // Dolgu yüzeyi: sınır kenarları MARK 1 ile seçili -> InsertFillSurface2(2, 1, null, null, null, null). Tip FillRefSurface.
    // Kenar koşulu TEMAS olarak oluşur; teğet (oluştururken dizi ya da sonradan SetCurvatureControl) bu ortamda uygulanmadı.
    public static object Dolgu(object doc, object[] kenarlar, string ad)
    {
        Temizle(doc);
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1);
        foreach (object e in kenarlar) C(e, "Select4", true, sd);
        object fm = G(doc, "FeatureManager");
        object u = Yeni(doc, () => C(fm, "InsertFillSurface2", 2, 1, null, null, null, null), "FillRefSurface");
        if (u != null && SonHata == "") Adlandir(u, ad);
        return u;
    }

    // Gövde-Sil/Tut: verilen gövdeleri seç; tut=false siler, tut=true yalnız onları tutar (tut=true denenmedi; yüzey gövdesinde kanıtlı, katı gövde yuzey-test 5. bölümde). Tip DeleteBody.
    public static object GovdeSil(object doc, object[] govdeler, bool tut, string ad)
    {
        Temizle(doc);
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 0);
        foreach (object b in govdeler) C(b, "Select2", true, sd);
        object fm = G(doc, "FeatureManager");
        object u = Yeni(doc, () => C(fm, "InsertDeleteBody2", tut), "DeleteBody");
        if (u != null && SonHata == "") Adlandir(u, ad);
        return u;
    }

    // Adı verilen yüzey gövdesi (gövde adı çoğunlukla oluşturan unsurun adıdır)
    public static object YuzeyGovdesi(object doc, string ad)
    {
        object[] g = C(doc, "GetBodies2", 1, true) as object[];
        if (g != null) foreach (object b in g) if ((string)G(b, "Name") == ad) return b;
        return null;
    }

    // ---------- Örme ve katı ----------
    // Bir gövdedeki açık (tek yüze bağlı) kenar sayısı. 0 ise gövde kapalıdır.
    public static int AcikKenar(object body)
    {
        object[] es = C(body, "GetEdges") as object[]; int acik = 0;
        if (es != null) foreach (object e in es) { object[] fc = C(e, "GetTwoAdjacentFaces2") as object[]; int k = 0; if (fc != null) foreach (object x in fc) if (x != null) k++; if (k < 2) acik++; }
        return acik;
    }

    // Knit parametreleri (2026-11-22/23 gecesi, api-oneri.ps1 / api-oneri3.ps1): InsertSewRefSurface(UseGapFilters, TryToFormSolid, MergeEntities, KnitTolerance, MaxGap).
    // UseGapFilters = FALSE iken geri kalan HER ŞEY YOK SAYILIR (tanımda TryToFormSolid=False, Merge=False, tolerans 2,5E-06); (false,…,1e-4,1e-3) ve (false,…,1e-5,1e-4) aynı: neden değerler değil.
    // TRUE iken uygulanır: (true,true,true,1e-5,1e-4) ve (true,true,true,1e-4,1e-3) açık küp + kapak → doğrudan katı 8000 mm³. Tolerans METRE; şart: Min (2,5E-06) ≤ tol ≤ min(1e-4, MaxGap).
    // Varsayılan kanıtlı değerler; büyük boşluklu modelde çağırmadan önce artırılabilir ([Yuzey]::KnitTol = 5e-5), şart yukarıda.
    public static double KnitTol = 0.00001, KnitMaxBosluk = 0.0001;

    // Tüm yüzey gövdelerini ör; katiDene=true ise katı oluşturmayı dene (çağrıda; tanımda kapalı kalırsa ModifyDefinition ile açılır).
    public static object KnitKati(object doc, bool katiDene, string ad)
    {
        Temizle(doc); GovdeleriSec(doc, 1, 1);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertSewRefSurface", true, katiDene, true, KnitTol, KnitMaxBosluk), "SewRefSurface");
        if (f == null || SonHata != "") return f;
        Adlandir(f, ad);
        // Örmeden sonra açık kenar: 0 değilse katı oluşmaz (önce boşluğu kapat). Yardımcı yüzeyler de örülür: önce sil.
        int acik = 0; object[] yg = C(doc, "GetBodies2", 1, true) as object[];
        if (yg != null) foreach (object b in yg) acik += AcikKenar(b);
        if (katiDene)
        {
            object d = C(f, "GetDefinition");
            if (!Convert.ToBoolean(G(d, "UseTryToFormSolid")))
            {
                C(d, "AccessSelections", doc, Bos());
                S(d, "UseTryToFormSolid", true);
                C(f, "ModifyDefinition", d, doc, Bos());
            }
            object[] kg = C(doc, "GetBodies2", 0, true) as object[];
            if (acik > 0 && (kg == null || kg.Length == 0)) SonHata = "örme sonrası açık kenar " + acik + ": katı oluşmadı";
        }
        return f;
    }

    // ---------- Sac ----------
    // Sac Loft İle Bükme (kazan konisi, huni, kare-yuvarlak geçiş). İki AÇIK profil taslağı (uçları CokluCizgi ile birleşik
    // ya da tek parça açık yay). bukulmus=true: abkant (faset), false: şekillendirilmiş. Kiriş toleransı fasetleme.
    // Oluşan: Sac-Levha + LoftedBend + FlatPattern. Dönen: LoftedBend unsuru. K faktörü API ile 0,5 gelir ve SONRADAN DEĞİŞMEZ.
    public static object SacLoftBukum(object doc, string profil1, string profil2, double t, double r, bool bukulmus, double kirisTol, string ad)
    {
        Temizle(doc); SecUnsur(doc, profil1, false, 1); SecUnsur(doc, profil2, true, 1);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertSheetMetalLoftedBend2", 0, t, !bukulmus, r, true, 0, kirisTol, 0, 0.0, 0.0), "LoftedBend");
        if (f != null && SonHata == "")
        {
            Adlandir(f, ad);
            // Kullanıcı kuralı (sac-metal.md "Sac klasörleri"): Sac-Levha ve Düz-Çoğaltma'yı da adlandır (görünen klasör + iç unsur)
            try { object g = C(doc, "FeatureByName", "Sac-Levha"); if (g != null) Adlandir(g, "Sac Ayarları"); } catch { }
            try { object g = C(doc, "FeatureByName", "Düz-Çoğaltma"); if (g != null) Adlandir(g, "Düz Açınım"); } catch { }
            for (int i = 0; i < 6; i++)
            {
                object g = null; try { g = C(doc, "FeatureByPositionReverse", i); } catch { }
                if (g == null) break;
                string tp = (string)C(g, "GetTypeName2");
                try { if (tp == "SheetMetal") Adlandir(g, ad + " Sac Ayarları"); else if (tp == "FlatPattern") Adlandir(g, ad + " Düz Açınım"); } catch { }
            }
        }
        return f;
    }

    // ---------- Ayrı gövde, gövde adı, klasör, kapalı kenar (kör test 2'de kanıtlandı: kor-test\ParfumKor.cs, 2026-11-22) ----------
    // 360° Döndür, BİRLEŞTİRME KAPALI: ayrı katı gövde (sunum modelinde karşı parça; yuzey-modelleme.md bölüm 7). Taslakta eksen
    // olarak tek merkez çizgisi olmalı. FeatureRevolve2'nin 18. parametresi Merge = false. Tip Revolution. Katı gövde sayısı artmazsa SonHata.
    public static object DondurAyri(object doc, string taslak, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak, false, 0);
        object fm = G(doc, "FeatureManager");
        int once = KatiSayisi(doc);
        object f = YeniKati(doc, () => C(fm, "FeatureRevolve2", true, true, false, false, false, false, 0, 0, 2 * Math.PI, 0.0, false, false, 0.0, 0.0, 0, 0.0, 0.0, false, false, true), "Revolution", 1);
        if (f != null && SonHata == "" && KatiSayisi(doc) <= once) SonHata = "ayrı gövde oluşmadı (katı " + once + " → " + KatiSayisi(doc) + ")";
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Kör ekstrüzyon, BİRLEŞTİRME KAPALI (FeatureExtrusion3 18. parametre Merge = false): ayrı katı gövde. d m; ters = yönü çevir.
    // DİKKAT: tip adı birleştirmeyi ayırt etmez: yalnız parçanın ilk katı unsuru olan ekstrüzyon "Extrusion", sonraki her ekstrüzyon (birleşik, birleştirmesiz,
    // kes) "ICE" (yuzey-test 7 tip tuzağı + tani-ayri + arşiv dökümleri, 2026-11-22). Bu yüzden tip denetimi yok; başarı = hacim arttı
    // (YeniKati) + katı gövde sayısı arttı.
    public static object EkstruzyonAyri(object doc, string taslak, double d, bool ters, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak, false, 0);
        object fm = G(doc, "FeatureManager");
        int once = KatiSayisi(doc);
        object f = YeniKati(doc, () => C(fm, "FeatureExtrusion3", true, false, ters, 0, 0, d, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, false, false, true, 0, 0.0, false), null, 1);
        if (f != null && SonHata == "" && KatiSayisi(doc) <= once) SonHata = "ayrı gövde oluşmadı (katı " + once + " → " + KatiSayisi(doc) + ")";
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Görünür katı gövde sayısı
    public static int KatiSayisi(object doc)
    {
        object[] kg = null; try { kg = C(doc, "GetBodies2", 0, true) as object[]; } catch { }
        return kg == null ? 0 : kg.Length;
    }

    // Gövde adı (Body2.Name). Aynı ad başka gövdede varsa önce geçici ad ver (kör test 2). Dönen: geri okunan ad.
    public static string GovdeAdi(object govde, string ad)
    {
        if (govde == null) return null;
        S(govde, "Name", ad);
        return (string)G(govde, "Name");
    }

    // Seçili unsurları İÇEREN ağaç klasörü: FeatureManager.InsertFeatureTreeFolder2(2) (swFeatureTreeFolder_Containing).
    // Kanıt: ardışık unsurlarla 6 klasör (kör test 2); ardışık olmayan unsurlar denenmedi. Tip FtrFolder. Hata → null + SonHata.
    public static object Klasor(object doc, string[] unsurlar, string ad)
    {
        SonHata = ""; Temizle(doc);
        foreach (string u in unsurlar)
        {
            object f = C(doc, "FeatureByName", u);
            if (f == null) { SonHata = "unsur yok: " + u; return null; }
            C(f, "Select2", true, 0);
        }
        object k = C(G(doc, "FeatureManager"), "InsertFeatureTreeFolder2", 2);
        if (k == null) { SonHata = "klasör oluşmadı"; return null; }
        Adlandir(k, ad);
        return k;
    }

    // KAPALI kenar seçimi. SwCom.SelectEdgesInBox kapalı spline kenarını SEÇMEZ (uç noktası yok; kör test 2: 0 kenar).
    // Dış normali (nx,ny,nz) ve orijine işaretli uzaklığı d (m) olan TEK düzlemsel yüzün bütün kenarlarını seçer (ekle=false: önce temizle).
    // Dönen: seçilen kenar sayısı; yüz yoksa ya da birden çoksa -1. Ardından ör. [Sw]::Fillet(FeatureManager, r).
    public static int KapaliKenarSec(object doc, double nx, double ny, double nz, double d, bool ekle)
    {
        object eslesen = null; int adet = 0;
        object[] gs = C(doc, "GetBodies2", 0, true) as object[];
        if (gs != null) foreach (object b in gs)
            {
                object[] yuzler = C(b, "GetFaces") as object[];
                if (yuzler == null) continue;
                foreach (object y in yuzler)
                {
                    object s = C(y, "GetSurface");
                    if (!(bool)C(s, "IsPlane")) continue;
                    double[] p = (double[])G(s, "PlaneParams");
                    double yon = (bool)G(y, "FaceInSurfaceSense") ? -1 : 1;
                    if (Math.Abs(p[0] * yon - nx) > 1e-6 || Math.Abs(p[1] * yon - ny) > 1e-6 || Math.Abs(p[2] * yon - nz) > 1e-6) continue;
                    if (Math.Abs(p[3] * nx + p[4] * ny + p[5] * nz - d) > 1e-7) continue;
                    eslesen = y; adet++;
                }
            }
        if (adet != 1) return -1;
        if (!ekle) Temizle(doc);
        object[] ks = C(eslesen, "GetEdges") as object[];
        int n = 0;
        if (ks != null) foreach (object k in ks) { C(k, "Select4", true, Bos()); n++; }
        return n;
    }

    // ---------- Dönel gövde + helisel nervür (tarif e3; e3-deneme.ps1 / e3-kirpma*.ps1, 2026-11-22) ----------
    // Döndürme yüzeyi: taslakta profil + eksen olarak tek merkez çizgisi. aci rad (2π = tam tur). FeatureManager.InsertRevolvedRefSurface. Tip RevolvRefSurf.
    public static object DondurmeYuzeyi(object doc, string taslak, double aci, string ad)
    {
        Temizle(doc); SecUnsur(doc, taslak, false, 0);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertRevolvedRefSurface", aci, false, 0.0, 0), "RevolvRefSurf");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Helis: daire taslağından, yükseklik + hatve ile (swHelixDefinedByHeightAndPitch = 2; tur = yükseklik / hatve).
    // IModelDoc2.InsertHelix (void). Kanıt: R30, 100/100 → 1 tur, baş (0, 0, 30), son (0, 100, 30) mm. Tip Helix.
    public static object Helis(object doc, string daireTaslak, double yukseklik, double hatve, bool saatYonu, string ad)
    {
        Temizle(doc); SecUnsur(doc, daireTaslak, false, 0);
        object f = Yeni(doc, () => C(doc, "InsertHelix", false, saatYonu, false, false, 2, yukseklik, hatve, yukseklik / hatve, 0.0, 0.0), "Helix");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Süpürme YÜZEYİ: profil taslağı mark 1 (daireselCap > 0 ise profil yok, dairesel profil), yol (taslak/helis/3B taslak) mark 4.
    // FeatureManager.InsertSweepSurface3 (resmi olarak eski, 2024'te çalışıyor). Twist 0 = yolu izle. Tip SweepRefSurface.
    public static object SupurmeYuzeyi(object doc, string profil, string yol, double daireselCap, string ad)
    {
        Temizle(doc);
        if (!string.IsNullOrEmpty(profil)) SecUnsur(doc, profil, false, 1);
        SecUnsur(doc, yol, true, 4);
        bool dairesel = daireselCap > 0;
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertSweepSurface3", false, 0, false, false, 0, 0, 0, true, true, 0.0, true, dairesel, dairesel ? daireselCap : 0.0, 0), "SweepRefSurface");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // KATI süpürme (yükseklik): profil mark 1 ya da dairesel profil (daireselCap > 0), yol mark 4. birlestir = Merge.
    // FeatureManager.InsertProtrusionSwept4. Kanıt: küre çekirdekte kesişim taslağı boyunca Ø10, birleşik (katı 1). Tip Sweep. Hacim denetimli.
    public static object KatiSupurme(object doc, string profil, string yol, double daireselCap, bool birlestir, string ad)
    {
        Temizle(doc);
        if (!string.IsNullOrEmpty(profil)) SecUnsur(doc, profil, false, 1);
        SecUnsur(doc, yol, true, 4);
        bool dairesel = daireselCap > 0;
        object fm = G(doc, "FeatureManager");
        object f = YeniKati(doc, () => C(fm, "InsertProtrusionSwept4", false, false, 0, false, false, 0, 0, false, 0.0, 0.0, 0, 0, birlestir, true, true, 0.0, true, dairesel, dairesel ? daireselCap : 0.0, 0), "Sweep", 1);
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Kesişim eğrisi (3B taslak): verilen yüzler seçilir → IModelDoc2.Sketch3DIntersections (TASLAK AÇMADAN). SW yeni 3B taslak açar
    // ve AÇIK bırakır: burada kapatılır. Kanıt: helikoid yüzü + küre yüzü (yüzey ya da katı yüzü) → 1 segment, durum 3 (tam tanımlı).
    // ISketchManager.IntersectCurves aynı seçimle unsur ÜRETMEDİ (taslaklı/taslaksız). Tip 3DProfileFeature.
    public static object KesisimEgrisi(object doc, object[] yuzler, string ad)
    {
        SonHata = ""; Temizle(doc);
        object sm = G(doc, "SketchManager");
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData");
        foreach (object y in yuzler) C(y, "Select4", true, sd);
        int once = Convert.ToInt32(C(doc, "GetFeatureCount"));
        try { C(doc, "Sketch3DIntersections"); } catch (Exception e) { SonHata = "Sketch3DIntersections: " + (e.InnerException ?? e).Message; }
        try { if (C(doc, "GetActiveSketch2") != null) C(sm, "Insert3DSketch", true); } catch { }
        int sonra = Convert.ToInt32(C(doc, "GetFeatureCount"));
        if (sonra <= once) { if (SonHata == "") SonHata = "kesişim taslağı oluşmadı (yüzler kesişiyor mu?)"; return null; }
        object f = Son(doc);
        if ((string)C(f, "GetTypeName2") != "3DProfileFeature") { SonHata = "beklenen tip yok: 3DProfileFeature (son unsur " + C(f, "GetTypeName2") + ")"; return f; }
        Adlandir(f, ad);
        return f;
    }

    // İki düzlemin kesişiminden referans eksen (ör. Ön ∩ Sağ = Y ekseni). IModelDoc2.InsertAxis2(true). Tip RefAxis.
    public static object Eksen(object doc, string duzlem1, string duzlem2, string ad)
    {
        Temizle(doc); SecAd(doc, duzlem1, "PLANE", false, 0); SecAd(doc, duzlem2, "PLANE", true, 0);
        object f = Yeni(doc, () => C(doc, "InsertAxis2", true), "RefAxis");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Dairesel desen, eşit aralık 360°: eksen mark 1 + unsurlar mark 4 (unsurlar != null) ya da gövdeler mark 256 (govdeler != null).
    // FeatureManager.FeatureCircularPattern5 (resmi olarak eski, çalışıyor). CreateDefinition(swFmCirPattern) + BodyPattern unsur ÜRETMEDİ.
    // Kanıt: yüzey gövdesi deseni (yüzey 2 → 7) ve katı süpürme unsuru deseni (hacim 277 170 → 321 248 mm³). Tip CirPattern.
    public static object DaireselDesen(object doc, object eksen, string[] unsurlar, object[] govdeler, int adet, string ad)
    {
        Temizle(doc);
        C(eksen, "Select2", false, 1);
        if (unsurlar != null) foreach (string u in unsurlar) SecUnsur(doc, u, true, 4);
        if (govdeler != null)
        {
            object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 256);
            foreach (object g in govdeler) C(g, "Select2", true, sd);
        }
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "FeatureCircularPattern5", adet, 2 * Math.PI, false, "NULL", false, true, false, false, false, false, 1, 0.0, "NULL", false), "CirPattern");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Ara (seçili gövdeli) Knit: yalnız verilen yüzey gövdeleri mark 1 ile örülür; katı bayrağı kapalı. Kanıt: 3 kareden komşu 2'si → yüzey 3 → 2. Tip SewRefSurface.
    // MergeEntities etkin (boşluk filtresi açık): eş düzlemli bitişik iki kare TEK yüz olur (api-oneri2: merge false 2 yüz, true 1 yüz). Yüz/kenar sayısı değişir: sonra yeniden bul.
    public static object KnitSecili(object doc, object[] govdeler, string ad)
    {
        Temizle(doc);
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1);
        foreach (object g in govdeler) C(g, "Select2", true, sd);
        object fm = G(doc, "FeatureManager");
        object f = Yeni(doc, () => C(fm, "InsertSewRefSurface", true, false, true, KnitTol, KnitMaxBosluk), "SewRefSurface");
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Kalınlaştır (api-oneri / api-oneri2 / api-oneri3). Yüzey gövdesi Body2.Select2 ile MARK 1 seçili olmalı (aynı gövdede mark 0: unsur oluşmadı, düz ve hacmi doldur;
    // eski "Kalınlaştır ✗" kaydı mark 1'i denememişti). FeatureBossThicken(t, yon, 0, hacmiDoldur, birlestir, false, true). Tip Thicken. birlestir: true mevcut katıya ekler (8200 mm³, katı 1), false ayrı gövde.
    // yon: 0 yüz normalinin gösterdiği taraf (Face2.Normal (0,1,0) → +Y), 1 ters taraf, 2 iki yana t (toplam 2t; 20x20 kare, 2 mm: 800 / 800 / 1600 mm³). Kalınlık mevcut katının içinde kalırsa YeniKati yanlış alarm verir.
    public static object Kalinlastir(object doc, object govde, double t, int yon, bool birlestir, string ad)
    {
        SonHata = ""; Temizle(doc);
        if (govde == null) { SonHata = "gövde null"; return null; }
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1);
        if (!Convert.ToBoolean(C(govde, "Select2", false, sd))) { SonHata = "seçim başarısız: yüzey gövdesi"; return null; }
        object fm = G(doc, "FeatureManager");
        object f = YeniKati(doc, () => C(fm, "FeatureBossThicken", t, yon, 0, false, birlestir, false, true), "Thicken", 1);
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Kalınlaştır "hacmi doldur": KAPALI yüzey gövdesinden katı (kalınlık ve yön yok sayılır). Kanıt: açık küp + kapak, knit katısız → 0 açık kenar → 8000 mm³.
    public static object KalinlastirDoldur(object doc, object govde, bool birlestir, string ad)
    {
        SonHata = ""; Temizle(doc);
        if (govde == null) { SonHata = "gövde null"; return null; }
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 1);
        if (!Convert.ToBoolean(C(govde, "Select2", false, sd))) { SonHata = "seçim başarısız: yüzey gövdesi"; return null; }
        object fm = G(doc, "FeatureManager");
        object f = YeniKati(doc, () => C(fm, "FeatureBossThicken", 0.001, 0, 0, true, birlestir, false, true), "Thicken", 1);
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Yüzeyle Kes: kesen düzlem (adıyla) YA DA yüz (yüzey gövdesinin yüzü, Select4 mark 0); öteki null. InsertCutSurface(flip, 0, false, true, null, out hata).
    // flip=false kesenin NORMALİ tarafını TUTAR (Face2.Normal ile ölçüldü: Sağ Düzlem +X → x 0…20; düzlemsel yüzey (0,1,0) → y 10…20; şerit (0,−1,0) → y 0…10). Kesin kutuyla doğrula.
    // Bütün katı gövdeleri keser (otomatik kapsam; iki blok 12000 → 6000 mm³, katı 2). Tip SurfCut; içte YeniKati (−1). Kanıt: 40x20x20 blok 16000 → 8000 mm³ (düzlem, düzlemsel yüzey, şerit).
    public static int KesHata = 0;
    public static object YuzeyleKes(object doc, string duzlem, object yuz, bool flip, string ad)
    {
        SonHata = ""; Temizle(doc);
        bool secildi;
        if (duzlem != null && duzlem != "") secildi = SecAd(doc, duzlem, "PLANE", false, 0);
        else if (yuz != null) { object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 0); secildi = Convert.ToBoolean(C(yuz, "Select4", false, sd)); }
        else { SonHata = "kesen yok (düzlem adı ve yüz boş)"; return null; }
        if (!secildi) { SonHata = "seçim başarısız: " + (duzlem != null && duzlem != "" ? duzlem : "yüz"); return null; }
        object fm = G(doc, "FeatureManager");
        object f = YeniKati(doc, () =>
        {
            object[] a = { flip, 0, false, true, null, 0 };
            var pm = new ParameterModifier(6); pm[5] = true;
            object r = fm.GetType().InvokeMember("InsertCutSurface", BindingFlags.InvokeMethod, null, fm, a, new[] { pm }, null, null);
            try { KesHata = Convert.ToInt32(a[5]); } catch { KesHata = -1; }
            return r;
        }, "SurfCut", -1);
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // Boşluk sayısı (IBody2.Diagnose().GetGapsCount()): açık küp 1, tek kare levha 1, kapalı 0 (açık sınır halkası sayısı gibi; çıkarım). Hata: −1. Birincil ölçüt AcikKenar.
    public static int Bosluk(object govde)
    {
        try { object r = C(govde, "Diagnose"); return r == null ? -1 : Convert.ToInt32(C(r, "GetGapsCount")); } catch { return -1; }
    }

    // Kabuk: açık bırakılacak yüzler ÖNCEDEN seçili. disa = true: dışa kabuk (modellenen yüzey iç yüz olur; her kapalı tarafta dış
    // ölçü t büyür, ağız tarafı değişmez). Her iki yönde gövde yalnız cidardır: hacim düşebilir (20³ küp, 2 mm: dışa 8000 → 4672,
    // içe → 3392 mm³), bu yüzden dışada yön 0, içede −1. Kesin kutu önce/sonra bu fonksiyonun dışında karşılaştırılır. Tip Shell.
    public static object Kabuk(object doc, double t, bool disa, string ad)
    {
        object f = YeniKati(doc, () => C(doc, "InsertFeatureShell", t, disa), "Shell", disa ? 0 : -1);
        if (f != null && SonHata == "") Adlandir(f, ad);
        return f;
    }

    // İki unsur kümesi ARASINDAKİ kenarları seç: kenarın iki yüzünden biri A kümesindeki, öteki B kümesindeki unsura ait (Face2.GetFeature adı).
    // Ör. nervür dibi: A = {Nervür, Nervür Deseni}, B = {Çekirdek} → e3 deneme parçasında 12 kenar = 2 · 6 nervür → R1 radyus ✓ (yuzey-test 8; aynı mantık e3-tam.ps1'de satır içi).
    // Yalnız görünür KATI gövdeleri tarar; yüzey gövdesinde 0 döner. Çok yan yüzlü çekirdekte kenar sayısı 2·N'den büyük çıkar.
    // Kabuktan sonra da dış yüzler kendi unsurunu korur. Dönen: seçilen kenar sayısı (ekle=false: önce temizle).
    public static int UnsurlarArasiKenarSec(object doc, string[] a, string[] b, bool ekle)
    {
        if (!ekle) Temizle(doc);
        var sa = new HashSet<string>(a); var sb = new HashSet<string>(b); int n = 0;
        object[] gs = C(doc, "GetBodies2", 0, true) as object[];
        if (gs == null) return 0;
        object sd = C(G(doc, "SelectionManager"), "CreateSelectData");
        foreach (object g in gs)
        {
            object[] es = C(g, "GetEdges") as object[];
            if (es == null) continue;
            foreach (object e in es)
            {
                object[] fc = C(e, "GetTwoAdjacentFaces2") as object[];
                if (fc == null || fc.Length < 2 || fc[0] == null || fc[1] == null) continue;
                string u0 = "", u1 = "";
                try { object f0 = C(fc[0], "GetFeature"); if (f0 != null) u0 = (string)G(f0, "Name"); } catch { }
                try { object f1 = C(fc[1], "GetFeature"); if (f1 != null) u1 = (string)G(f1, "Name"); } catch { }
                if ((sa.Contains(u0) && sb.Contains(u1)) || (sa.Contains(u1) && sb.Contains(u0))) { C(e, "Select4", true, sd); n++; }
            }
        }
        return n;
    }

    // ---------- Kontrol ----------
    // Katı üreten ya da değiştiren unsur: Yeni + HACİM denetimi. Kör test 2: kabuk "hatasız" döndü (hata kodu 0, SonHata boş) ama
    // hacim 0, kutu 376 mm. yon: +1 hacim artmalı (ekstrüzyon, döndür), -1 azalmalı (kesme, kabuk), 0 yalnız > 0. Bozuksa unsur döner,
    // SonHata dolar (sil, kaydetme, yedek yola geç). Kabukta ayrıca KesinKutu önce/sonra karşılaştır.
    public static object YeniKati(object doc, Func<object> cagri, string beklenenTip, int yon)
    {
        double once = Hacim(doc);
        object f = Yeni(doc, cagri, beklenenTip);
        if (f == null || SonHata != "") return f;
        double sonra = Hacim(doc);
        if (sonra <= 0 || (yon > 0 && sonra <= once + 1e-6) || (yon < 0 && sonra >= once - 1e-6))
            SonHata = "hacim denetimi: önce " + Math.Round(once, 1) + " mm3, sonra " + Math.Round(sonra, 1) + " mm3 (beklenen yön " + yon + ")";
        return f;
    }

    // KESİN dış kutu [x0,y0,z0,x1,y1,z1] m: verilen türdeki (0 katı, 1 yüzey) görünür gövdelerin ±X/±Y/±Z uç noktaları (Body2.GetExtremePoint).
    // GetPartBox(true) B-spline yüzeyli gövdede 2–5 mm GEVŞEK (2026-11-22: GrabCAD parfüm GetPartBox 146,81 x 151,26 x 146,81 ↔ kesin
    // 142,87 x 146,00 x 143,91; kör test 2 loft gövdesi 149,2 ↔ 146,81). Ürün ölçüsü ve kabuk önce/sonra kontrolü bununla. Gövde yoksa null.
    // PowerShell'den GetExtremePoint'i doğrudan çağırma: $body.GetType() IBody2.GetType()'ı (int) çağırır.
    public static double[] KesinKutu(object doc, int tur)
    {
        object[] gs = null;
        try { gs = C(doc, "GetBodies2", tur, true) as object[]; } catch { }
        if (gs == null || gs.Length == 0) return null;
        double[] k = { 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
        double[][] yonler = { new[] { 1.0, 0, 0 }, new[] { -1.0, 0, 0 }, new[] { 0, 1.0, 0 }, new[] { 0, -1.0, 0 }, new[] { 0, 0, 1.0 }, new[] { 0, 0, -1.0 } };
        foreach (object b in gs)
            foreach (double[] d in yonler)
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

    // Unsurun ebeveyn unsurlarının adları (Feature.GetParents). Kılavuzlu loft'ta kılavuz taslaklarının listede olup olmadığını denetlemek için.
    public static string[] Ebeveynler(object f)
    {
        var l = new List<string>();
        if (f == null) return l.ToArray();
        object[] p = null; try { p = C(f, "GetParents") as object[]; } catch { }
        if (p != null) foreach (object e in p) { try { l.Add((string)G(e, "Name")); } catch { } }
        return l.ToArray();
    }

    // ---------- Tam tanımlı sac loft profilleri (kör test 3, 2026-11-23: kor-test\K3.cs'ten taşındı; ikisi de durum 3) ----------
    static void SecM(object doc, object e, bool ekle) { object sd = C(G(doc, "SelectionManager"), "CreateSelectData"); S(sd, "Mark", 0); C(e, "Select4", ekle, sd); }
    static void Iliski1(object doc, string r, object a) { Temizle(doc); SecM(doc, a, false); C(doc, "SketchAddConstraints", r); }
    static void Iliski2(object doc, string r, object a, object b) { Temizle(doc); SecM(doc, a, false); SecM(doc, b, true); C(doc, "SketchAddConstraints", r); }
    static void IliskiOrijin(object doc, string r, object a) { Temizle(doc); SecM(doc, a, false); C(G(doc, "Extension"), "SelectByID2", "Point1@Orijin", "EXTSKETCHPOINT", 0.0, 0.0, 0.0, true, 0, Bos(), 0); C(doc, "SketchAddConstraints", r); }
    static string TaslakDurum(object doc) { object sk = C(doc, "GetActiveSketch2"); return sk == null ? "?" : C(sk, "GetConstrainedStatus").ToString(); }
    static double[] TaslaktanModele(object sk, double x, double y)
    {
        double[] a = (double[])G(G(sk, "ModelToSketchTransform"), "ArrayData");
        double sc = a[12] == 0 ? 1 : a[12];
        double px = (x - a[9]) / sc, py = (y - a[10]) / sc, pz = (0 - a[11]) / sc;
        return new double[] { px * a[0] + py * a[1] + pz * a[2], px * a[3] + py * a[4] + pz * a[5], px * a[6] + py * a[7] + pz * a[8] };
    }
    // Ölçü ekle (açık taslakta): a, b varlık (b null olabilir); yazı konumu taslak koordinatı; değer m; diametric: yay/daire çapı. Dönen: tam ad ya da hata.
    static string Olcu(object app, object doc, object a, object b, double tx, double ty, double deger, string ad, bool diametric)
    {
        bool tog = (bool)C(app, "GetUserPreferenceToggle", 10); C(app, "SetUserPreferenceToggle", 10, false);
        Temizle(doc); SecM(doc, a, false); if (b != null) SecM(doc, b, true);
        double[] m = TaslaktanModele(C(doc, "GetActiveSketch2"), tx, ty);
        object dd = C(doc, "AddDimension2", m[0], m[1], m[2]);
        C(app, "SetUserPreferenceToggle", 10, tog); Temizle(doc);
        if (dd == null) return "ÖLÇÜ EKLENEMEDİ (" + ad + ")";
        if (diametric) S(dd, "Diametric", true);
        object dim = C(dd, "GetDimension2", 0);
        C(dim, "SetSystemValue3", deger, 1, null); S(dim, "Name", ad);
        return (string)G(dim, "FullName");
    }

    // AÇIK TASLAKTA (Üst Düzlem ya da ona paralel; taslak +x = model +X): kenarı a, orijine merkezli kare; +x kenarının ortasında g dikiş boşluğu
    // (açık zincir: 5 çizgi, 4 birleşik köşe). Tam tanım: 3 dikey + 2 yatay, üç tam kenar eşit, iki yarım kenar eşit, yardımcı köşegenin orta
    // noktası orijinde (sgATMIDDLE), kenar ölçüsü aAd, boşluk ölçüsü gAd (boşluk uçları arası). KANITLANDI: kör test 3 (508 + 0,5 → durum 3;
    // ilişkilerden sonra 2, ölçülerden sonra 3). Sac loft bükümünün kapalı huni alt profili (tarif a adım 3). Dönen: [l1..l5, köşegen].
    public static object[] KareAcik(object app, object doc, double a, double g, string aAd, string gAd, out string log)
    {
        object skm = G(doc, "SketchManager"); double x = a / 2, y = a / 2, h = g / 2;
        S(skm, "AddToDB", true);
        object l1 = C(skm, "CreateLine", x, h, 0.0, x, y, 0.0), l2 = C(skm, "CreateLine", x, y, 0.0, -x, y, 0.0), l3 = C(skm, "CreateLine", -x, y, 0.0, -x, -y, 0.0);
        object l4 = C(skm, "CreateLine", -x, -y, 0.0, x, -y, 0.0), l5 = C(skm, "CreateLine", x, -y, 0.0, x, -h, 0.0), dg = C(skm, "CreateLine", -x, y, 0.0, x, -y, 0.0);
        S(skm, "AddToDB", false);
        S(dg, "ConstructionGeometry", true);
        object[] L = { l1, l2, l3, l4, l5 };
        for (int i = 0; i < 4; i++) Iliski2(doc, "sgMERGEPOINTS", C(L[i], "GetEndPoint2"), C(L[i + 1], "GetStartPoint2"));
        Iliski2(doc, "sgMERGEPOINTS", C(dg, "GetStartPoint2"), C(l3, "GetStartPoint2"));
        Iliski2(doc, "sgMERGEPOINTS", C(dg, "GetEndPoint2"), C(l5, "GetStartPoint2"));
        Iliski1(doc, "sgVERTICAL2D", l1); Iliski1(doc, "sgVERTICAL2D", l3); Iliski1(doc, "sgVERTICAL2D", l5);
        Iliski1(doc, "sgHORIZONTAL2D", l2); Iliski1(doc, "sgHORIZONTAL2D", l4);
        Iliski2(doc, "sgSAMELENGTH", l2, l3); Iliski2(doc, "sgSAMELENGTH", l3, l4); Iliski2(doc, "sgSAMELENGTH", l1, l5);
        IliskiOrijin(doc, "sgATMIDDLE", dg);
        string d0 = TaslakDurum(doc);
        string o1 = Olcu(app, doc, l3, null, -x - 0.02, 0, a, aAd, false);
        string o2 = Olcu(app, doc, C(l1, "GetStartPoint2"), C(l5, "GetEndPoint2"), x + 0.02, 0, g, gAd, false);
        log = "ilişkiden sonra durum " + d0 + "; " + o1 + "; " + o2 + "; durum " + TaslakDurum(doc);
        return new object[] { l1, l2, l3, l4, l5, dg };
    }

    // AÇIK TASLAKTA: orijine (izdüşümüne) merkezli, çapı d olan açık yay; boşluk +x tarafında, uçlar arası g (sac loft bükümünün yuvarlak ağzı).
    // Create3PointArc (CreateArc Üst Düzlem'de istenmeyen yayı verdi; taslak.md), ara nokta (−r, 0): taslak y yönünden bağımsız.
    // Tam tanım: merkez orijinle çakışık + uçlar dikey hizalı (sgVERTICALPOINTS2D; yoksa yay merkez etrafında döner, durum 2) + çap dAd
    // (Diametric) + boşluk gAd. KANITLANDI: kör test 3 (Ø457,2, yay boyu 1435,8 = π·d − g, durum 3). Dönen: yay.
    public static object YayAcik(object app, object doc, double d, double g, string dAd, string gAd, out string log)
    {
        object skm = G(doc, "SketchManager"); double r = d / 2, h = g / 2, x0 = Math.Sqrt(r * r - h * h);
        S(skm, "AddToDB", true);
        object arc = C(skm, "Create3PointArc", x0, h, 0.0, x0, -h, 0.0, -r, 0.0, 0.0);
        S(skm, "AddToDB", false);
        if (arc == null) { log = "Create3PointArc null"; return null; }
        string s = string.Format("yay boyu {0:0.#} mm (beklenen ~{1:0.#}); ", Convert.ToDouble(C(arc, "GetLength")) * 1000, (Math.PI * d - g) * 1000);
        IliskiOrijin(doc, "sgCOINCIDENT", C(arc, "GetCenterPoint2"));
        object p1 = C(arc, "GetStartPoint2"), p2 = C(arc, "GetEndPoint2");
        Iliski2(doc, "sgVERTICALPOINTS2D", p1, p2);
        s += "ilişkiden sonra durum " + TaslakDurum(doc) + "; ";
        s += Olcu(app, doc, arc, null, -r - 0.02, 0.02, d, dAd, true) + "; ";
        s += Olcu(app, doc, p1, p2, x0 + 0.02, 0, g, gAd, false) + "; ";
        log = s + "durum " + TaslakDurum(doc);
        return arc;
    }

    // "a x b x c" mm (kutu null ise "-")
    public static string KutuMetni(double[] k)
    {
        return k == null ? "-" : string.Format("{0:0.###} x {1:0.###} x {2:0.###}", (k[3] - k[0]) * 1000, (k[4] - k[1]) * 1000, (k[5] - k[2]) * 1000);
    }

    public static string Ozet(object doc)
    {
        object[] kg = C(doc, "GetBodies2", 0, true) as object[];
        object[] yg = C(doc, "GetBodies2", 1, true) as object[];
        string s = "katı " + (kg == null ? 0 : kg.Length) + ", yüzey " + (yg == null ? 0 : yg.Length);
        // Gizli gövdeler (Y2, kör test 4 karşılaştırması): GetBodies2(…, true) yalnız GÖRÜNÜR gövdeleri verir; gizli araç yüzeyi "yüzey 0"
        // denetimini geçer (Plastik şişe orijinali: görünür 1, toplam 3 yüzey). Gizli varsa ayrıca yazılır.
        try
        {
            object[] kt = C(doc, "GetBodies2", 0, false) as object[], yt = C(doc, "GetBodies2", 1, false) as object[];
            int gk = (kt == null ? 0 : kt.Length) - (kg == null ? 0 : kg.Length), gy = (yt == null ? 0 : yt.Length) - (yg == null ? 0 : yg.Length);
            if (gk > 0 || gy > 0) s += " (GİZLİ: katı " + gk + ", yüzey " + gy + ")";
        }
        catch { }
        try { s += ", hacim " + Math.Round(Convert.ToDouble(G(C(G(doc, "Extension"), "CreateMassProperty"), "Volume")) * 1e9, 1) + " mm3"; } catch { }
        // Kesin kutu (katı; katı yoksa yüzey gövdeleri). GetPartBox farklıysa yanına yazılır (serbest formda gevşek).
        try
        {
            bool yuzeyKutu = kg == null || kg.Length == 0;
            double[] kk = KesinKutu(doc, yuzeyKutu ? 1 : 0);
            if (kk != null)
            {
                s += ", kesin kutu " + KutuMetni(kk) + " mm" + (yuzeyKutu ? " (yüzey)" : "");
                double[] b = C(doc, "GetPartBox", true) as double[];
                if (b != null && (Math.Abs((b[3] - b[0]) - (kk[3] - kk[0])) > 5e-5 || Math.Abs((b[4] - b[1]) - (kk[4] - kk[1])) > 5e-5 || Math.Abs((b[5] - b[2]) - (kk[5] - kk[2])) > 5e-5))
                    s += " (GetPartBox " + KutuMetni(b) + ", gevşek)";
            }
        }
        catch { }
        if (yg != null) foreach (object b in yg) s += " [yüzey gövdesi açık kenar " + AcikKenar(b) + "]";
        return s;
    }

    // Ağaçta hatalı unsurlar (ad<tip>[hata]) — teslimden önce boş olmalı.
    public static string HataliUnsurlar(object doc)
    {
        var l = new List<string>();
        object f = C(doc, "FirstFeature");
        while (f != null) { int e = Convert.ToInt32(C(f, "GetErrorCode")); if (e != 0) l.Add(G(f, "Name") + "<" + C(f, "GetTypeName2") + ">[" + e + "]"); f = C(f, "GetNextFeature"); }
        return l.Count == 0 ? "yok" : string.Join(", ", l.ToArray());
    }

    // "Sorun Ne" (What's Wrong) modal penceresi açılışta SolidWorks'ü kilitler: tercih 77'yi geçici kapat, sonra eski değeri yaz.
    public static bool SorunNeKapat(object app) { bool eski = (bool)C(app, "GetUserPreferenceToggle", 77); C(app, "SetUserPreferenceToggle", 77, false); return eski; }
    public static void SorunNeGeri(object app, bool eski) { C(app, "SetUserPreferenceToggle", 77, eski); }
}
