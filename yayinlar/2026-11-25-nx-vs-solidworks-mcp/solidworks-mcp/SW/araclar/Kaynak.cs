using System;
using System.Collections;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;

// Kaynaklı konstrüksiyon yardımcıları (doğrulandı 2026-11-22, SW 2024 SP1).
// ANAHTAR: StructuralMemberGroup.Segments ve InsertStructuralWeldment5 Groups dizileri DispatchWrapper[] olmalı; object[] ile null döner.
public static class Kaynak
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void S(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new object[] { v }); }

    // PowerShell pipeline'ından (Where-Object, ForEach-Object) gelen nesneler PSObject sarmalıdır; DispatchWrapper onlarla
    // InvalidCastException veriyor (112-01-102). Sarmalı yansımayla açar (System.Management.Automation başvurusu gerekmez).
    static object Ac(object o)
    {
        if (o == null) return null;
        Type t = o.GetType();
        if (t.FullName == "System.Management.Automation.PSObject")
        {
            PropertyInfo p = t.GetProperty("BaseObject");
            if (p != null) return p.GetValue(o, null);
        }
        return o;
    }

    public const string ProfilKlasoru = @"C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\data\weldment profiles";
    // ISO kare profil: ProfilKlasoru\iso\square tube.sldlfp, konfigürasyonlar "20 x 20 x 2", "30 x 30 x 2.6", "40 x 40 x 4", "80 x 80 x 5".
    // Diğer ISO dosyaları: angle iron, c channel, pipe, rectangular tube, sb beam. Boyut listesi: app.GetConfigurationNames(yol).
    public static string IsoProfil(string ad) { return ProfilKlasoru + @"\iso\" + ad + ".sldlfp"; }

    // Kaynak unsuru yoksa ekler (her yapısal elemandan önce gerekir; ikinci kez eklenirse ağaçta fazladan "Kaynak1" kalır).
    public static void KaynakUnsuru(object doc)
    {
        object f = C(doc, "FirstFeature");
        while (f != null) { if ((string)C(f, "GetTypeName2") == "WeldmentFeature") return; f = C(f, "GetNextFeature"); }
        C(G(doc, "FeatureManager"), "InsertWeldmentFeature");
    }

    // Yapısal eleman: segs = taslak çizgileri (tek grup). corner: 0 köşe işlemi yok, 1 gönye, 2/3 alın, 4 kırp.
    // Profil taslak çizgisine merkezlenir (dış ölçü = taslak + profil genişliği). angle: profil dönüşü (rad).
    // Konfigürasyonsuz özel profilde (.sldlfp) boyut olarak "" ver; "Varsayılan" ile null döner (112-01-102).
    // PSObject sarmalı segmentler 2026-11-22'den beri kabul edilir (önceden InvalidCastException veriyordu).
    public static object Eleman(object doc, string profilYolu, string boyut, object[] segs, int corner, double angle)
    {
        KaynakUnsuru(doc);
        object fm = G(doc, "FeatureManager");
        object grp = C(fm, "CreateStructuralMemberGroup");
        var arr = new DispatchWrapper[segs.Length];
        for (int i = 0; i < segs.Length; i++) arr[i] = new DispatchWrapper(Ac(segs[i]));
        S(grp, "Segments", arr);
        S(grp, "Angle", angle);
        S(grp, "ApplyCornerTreatment", corner > 0);
        if (corner > 0) S(grp, "CornerTreatmentType", corner);
        return C(fm, "InsertStructuralWeldment5", profilYolu, 1, true, new DispatchWrapper[] { new DispatchWrapper(grp) }, boyut);
    }

    // (Eklendi 2026-11-22, 607-01-009 testindeki K607.Eleman.) Çok gruplu yapısal eleman: TEK unsurda birden çok grup.
    // gruplar[i] = o grubun taslak segmentleri (object[] veya liste; PSObject sarmalı açılır). Grup içindeki segmentler bitişik
    // ya da paralel olmalı; iki ayrı taslaktaki paralel ayaklar tek grupta kabul edildi. corner: 0 yok, 1 gönye. angle: rad.
    // PowerShell'de grupları @(,$g1) / @($g1,$g2) biçiminde ver (tek grubu dizi düzleşmesinden koru).
    public static object ElemanGruplu(object doc, string profilYolu, string boyut, object[] gruplar, int corner, double angle)
    {
        KaynakUnsuru(doc);
        object fm = G(doc, "FeatureManager");
        var gw = new DispatchWrapper[gruplar.Length];
        for (int i = 0; i < gruplar.Length; i++)
        {
            var segs = new List<object>();
            object g = Ac(gruplar[i]);
            if (g is Array) { foreach (object s in (Array)g) segs.Add(Ac(s)); }
            else if (g is IList && !Marshal.IsComObject(g)) { foreach (object s in (IList)g) segs.Add(Ac(s)); }
            else segs.Add(g);   // tek segment
            object grp = C(fm, "CreateStructuralMemberGroup");
            var arr = new DispatchWrapper[segs.Count];
            for (int k = 0; k < segs.Count; k++) arr[k] = new DispatchWrapper(segs[k]);
            S(grp, "Segments", arr);
            S(grp, "Angle", angle);
            S(grp, "ApplyCornerTreatment", corner > 0);
            if (corner > 0) S(grp, "CornerTreatmentType", corner);
            gw[i] = new DispatchWrapper(grp);
        }
        return C(fm, "InsertStructuralWeldment5", profilYolu, 1, true, gw, boyut);
    }

    // Profil kapama: önce kapanacak uç yüzü seç (Sw.SelectPlanarFace). kalinlik m; inward 0 dışa (boy uzar), 1 içe.
    // offset: kapak kenarının profil dış kenarından içeri payı (m). Dışa 40x40x4 kapak = 40x40 düz plaka (köşe radyusu yok).
    public static object Kapama(object doc, double kalinlik, double offset, int inward)
    {
        return C(G(doc, "FeatureManager"), "InsertEndCapFeature3", kalinlik, true, false, offset, 0.5, 0.0, false, 0.0, false, inward);
    }

    // (Eklendi 2026-11-22, 607-01-009: K607.Kapak.) Köşe RADYUSLU profil kapama. Önce kapanacak uç yüzler seçili olmalı.
    // InsertEndCapFeature3(Depth, BIsGivenOffset, BIsChamfer=false, OffsetValue, WallThicknessRatio, ChamferValue=R,
    //   BIsCornerTreatment, DepthOffset, BIsReverse, BIsEndCapInward). koseR = 0 → köşe işlemi yok (Kapama ile aynı).
    // Kanıt: 10 mm, R6 kapakta hacim elle hesapla birebir (62 763,9 mm³).
    public static object Kapak(object doc, double kalinlik, double ofset, double koseR, int inward)
    {
        return C(G(doc, "FeatureManager"), "InsertEndCapFeature3", kalinlik, true, false, ofset, 0.5, koseR, koseR > 0, 0.0, false, inward);
    }

    // Kapak tanımını okur (doğrulama için).
    public static string KapakTanim(object feat)
    {
        object d = C(feat, "GetDefinition");
        var sb = new StringBuilder();
        foreach (string p in new[] { "Thickness", "UseThicknessRatioForOffset", "OffsetDistance", "UseChamferCorners", "ChamferDistance", "UseCornerTreatment", "DepthDistance", "UseReverse", "IsEndCapInward" })
        {
            try { sb.Append(p + "=" + G(d, p) + "; "); } catch { sb.Append(p + "=?; "); }
        }
        return sb.ToString();
    }

    // (Eklendi 2026-11-22, 607-01-009: K607.ProfilDegistir.) Yapısal elemanın gömülü profil taslağındaki, değeri eski[i] (m) olan
    // ölçüleri yeni[i] yapar (SetSystemValue3(..., 2 = tüm konfigürasyonlar)); önce hepsini yazar, sonra EditRebuild3.
    // Kullanıcının yolu: ISO profili seçip ölçüleri değiştirmek. square tube: D1 (dış R), Thickness, V_leg; rectangular tube:
    // V_leg, H_leg, Thickness, D1. İç R = R − t kendiliğinden gelir, kesim listesi açıklaması da güncellenir.
    // Örnek: ProfilDegistir(doc, eleman, [double[]]@(0.004, 0.008), [double[]]@(0.0015, 0.003)) → 40x40x1,5 R3.
    public static string ProfilDegistir(object doc, object feat, double[] eski, double[] yeni)
    {
        var sb = new StringBuilder();
        var hedef = new List<object[]>();
        object sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            if ((string)C(sub, "GetTypeName2") == "ProfileFeature")
            {
                object dd = C(sub, "GetFirstDisplayDimension");
                while (dd != null)
                {
                    object dim = C(dd, "GetDimension2", 0);
                    double v = Convert.ToDouble(G(dim, "SystemValue"));
                    for (int i = 0; i < eski.Length; i++)
                        if (Math.Abs(v - eski[i]) < 1e-7) { hedef.Add(new object[] { dim, yeni[i] }); break; }
                    dd = C(sub, "GetNextDisplayDimension", dd);
                }
            }
            sub = C(sub, "GetNextSubFeature");
        }
        foreach (object[] h in hedef)
        {
            object dim = h[0];
            string ad = (string)G(dim, "FullName");
            double v0 = Convert.ToDouble(G(dim, "SystemValue"));
            object r = C(dim, "SetSystemValue3", (double)h[1], 2, null);
            sb.Append(ad + ": " + Math.Round(v0 * 1000, 3) + " → " + Math.Round((double)h[1] * 1000, 3) + " (dönüş " + r + "); ");
        }
        C(doc, "EditRebuild3");
        C(doc, "ForceRebuild3", false);
        return sb.Length == 0 ? "eşleşen ölçü yok" : sb.ToString();
    }

    // ===== 2026-11-22 akşam (test seti 2 sentezi, Y5): 102-06-008 testindeki K008 yardımcıları (kanıtlı). Mevcutlar değişmedi. =====

    static double Mm(double m) { return Math.Round(m * 1000, 3); }

    // Yapısal elemanın gömülü profil taslağı (alt unsur ProfileFeature) → Sketch; yoksa null.
    static object ProfilTaslagi(object feat)
    {
        object sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            if ((string)C(sub, "GetTypeName2") == "ProfileFeature") return C(sub, "GetSpecificFeature2");
            sub = C(sub, "GetNextSubFeature");
        }
        return null;
    }

    // Profil taslağında (x, y) mm noktasına 0,01 mm içinde en yakın taslak noktası; yoksa null.
    static object ProfilNoktasi(object feat, double xMm, double yMm)
    {
        object sk = ProfilTaslagi(feat);
        if (sk == null) return null;
        object pts = C(sk, "GetSketchPoints2");
        if (pts == null) return null;
        object best = null; double bd = 1e9;
        foreach (object p in (object[])pts)
        {
            double d = Math.Abs(Convert.ToDouble(G(p, "X")) * 1000 - xMm) + Math.Abs(Convert.ToDouble(G(p, "Y")) * 1000 - yMm);
            if (d < bd) { bd = d; best = p; }
        }
        return bd < 0.01 ? best : null;
    }

    // (K008.ProfilNoktalari) Profil taslağındaki noktalar "i: (x, y)" mm (taslak koordinatı) + segment sayısı. Delme noktası seçmek
    // için: ISO square tube'da kenar ortaları (±h/2, 0), (0, ±h/2), köşeler ve merkez nokta olarak var (102-06-008).
    public static string ProfilNoktalari(object feat)
    {
        var sb = new StringBuilder();
        object sk = ProfilTaslagi(feat);
        if (sk == null) return "profil taslağı yok";
        object pts = C(sk, "GetSketchPoints2");
        if (pts == null) return "nokta yok";
        int i = 0;
        foreach (object p in (object[])pts)
        {
            sb.Append("    " + i + ": (" + Mm(Convert.ToDouble(G(p, "X"))) + ", " + Mm(Convert.ToDouble(G(p, "Y"))) + ")\n");
            i++;
        }
        object segs = C(sk, "GetSketchSegments");
        sb.Append("    segment " + (segs == null ? 0 : ((object[])segs).Length) + "\n");
        return sb.ToString();
    }

    // (K008.Gruplar) Grupları okur: segment sayısı, MirrorProfile, Angle, LocateProfilePoint (taslak koordinatı, mm). Doğrulama için.
    public static string Gruplar(object doc, object feat)
    {
        var sb = new StringBuilder();
        object def = C(feat, "GetDefinition");
        C(def, "AccessSelections", doc, new DispatchWrapper(null));
        object[] gr = (object[])G(def, "Groups");
        for (int i = 0; i < gr.Length; i++)
        {
            string lp = "-";
            try { object p = G(gr[i], "LocateProfilePoint"); if (p != null) lp = "(" + Mm(Convert.ToDouble(G(p, "X"))) + ", " + Mm(Convert.ToDouble(G(p, "Y"))) + ")"; }
            catch (Exception ex) { lp = "? " + ex.Message; }
            sb.Append("    grup " + i + ": segment " + C(gr[i], "GetSegmentsCount") + ", ayna " + G(gr[i], "MirrorProfile") + ", açı " + G(gr[i], "Angle") + ", delme " + lp + "\n");
        }
        C(def, "ReleaseSelectionAccess");
        return sb.ToString();
    }

    // (K008.DelmeHepsi; kanıtlandı 102-06-008.) Delme noktası (LocateProfilePoint): bütün grupların noktasını TEK ModifyDefinition'da
    // yazar (grup grup yazınca önceki grupların noktası silindi). xs[i], ys[i]: grup i için profil taslağındaki nokta (mm; ProfilNoktalari).
    // Aynı gruptaki paralel çizgiler çizim yönünden bağımsız aynı yöne kayar: her çizgiyi ayrı grup yap, noktayı aynala, gövde kutusuyla
    // doğrula. Önce ProfilDegistir, sonra delme noktası (noktalar yeni ölçüye taşınır).
    public static string DelmeHepsi(object doc, object feat, double[] xs, double[] ys)
    {
        var sb = new StringBuilder();
        object def = C(feat, "GetDefinition");
        bool acc = (bool)C(def, "AccessSelections", doc, new DispatchWrapper(null));
        object[] gr = (object[])G(def, "Groups");
        sb.Append("AccessSelections " + acc + "; grup " + gr.Length + "; ");
        for (int i = 0; i < gr.Length && i < xs.Length; i++)
        {
            object pt = ProfilNoktasi(feat, xs[i], ys[i]);
            if (pt == null) { C(def, "ReleaseSelectionAccess"); return sb + "nokta bulunamadı: grup " + i; }
            S(gr[i], "LocateProfilePoint", pt);
        }
        var gw = new DispatchWrapper[gr.Length];
        for (int i = 0; i < gr.Length; i++) gw[i] = new DispatchWrapper(gr[i]);
        S(def, "Groups", gw);
        bool ok = (bool)C(feat, "ModifyDefinition", def, doc, new DispatchWrapper(null));
        sb.Append("ModifyDefinition " + ok);
        C(doc, "ForceRebuild3", false);
        return sb.ToString();
    }

    // (K008.AciOlcu; kanıtlandı 102-06-008.) AÇIK TASLAKTA iki çizgi arasında açı ölçüsü. Önce Select4, ölçü oluşmazsa SelectByID2
    // (çizgi adı + üzerindeki nokta; 106-06-007'de bu yol çalıştı). p1/p2: çizgiler üzerindeki noktalar, yazi: yazı konumu (MODEL
    // koordinatı, m). Ölçülen ilk değer hedefe mi tümlerine mi yakınsa o değer yazılır (tümler tuzağı: 135° ölçen ölçüye 45° yazınca
    // çizgi ters döner). Dönen: tam ad + izlenen yol + ilk değer.
    public static string AciOlcu(object app, object doc, object s1, object s2, double[] p1, double[] p2, double[] yazi, double hedefDer, string ad)
    {
        bool tog = (bool)C(app, "GetUserPreferenceToggle", 10);
        C(app, "SetUserPreferenceToggle", 10, false);
        string yol = "Select4";
        object dd = null;
        try
        {
            C(doc, "ClearSelection2", true);
            object sm = G(doc, "SelectionManager");
            object sd = C(sm, "CreateSelectData");
            C(s1, "Select4", false, sd);
            C(s2, "Select4", true, sd);
            dd = C(doc, "AddDimension2", yazi[0], yazi[1], yazi[2]);
            if (dd == null)
            {
                yol = "SelectByID2";
                object ext = G(doc, "Extension");
                C(doc, "ClearSelection2", true);
                string n1 = (string)C(s1, "GetName"), n2 = (string)C(s2, "GetName");
                C(ext, "SelectByID2", n1, "SKETCHSEGMENT", p1[0], p1[1], p1[2], false, 0, new DispatchWrapper(null), 0);
                C(ext, "SelectByID2", n2, "SKETCHSEGMENT", p2[0], p2[1], p2[2], true, 0, new DispatchWrapper(null), 0);
                dd = C(doc, "AddDimension2", yazi[0], yazi[1], yazi[2]);
            }
        }
        finally { C(app, "SetUserPreferenceToggle", 10, tog); C(doc, "ClearSelection2", true); }
        if (dd == null) return "AÇI ÖLÇÜSÜ EKLENEMEDİ (" + yol + ")";
        object dim = C(dd, "GetDimension2", 0);
        double v0 = Convert.ToDouble(G(dim, "SystemValue")) * 180 / Math.PI;
        double hedef = Math.Abs(v0 - hedefDer) <= Math.Abs(v0 - (180 - hedefDer)) ? hedefDer : 180 - hedefDer;
        C(dim, "SetSystemValue3", hedef * Math.PI / 180, 1, null);
        if (!string.IsNullOrEmpty(ad)) S(dim, "Name", ad);
        return G(dim, "FullName") + " (" + yol + ") ilk " + Math.Round(v0, 3) + "° → " + hedef + "°";
    }

    // ===== 2026-11-23 kod doğrulama (12 - Kod Doğrulama\Kaynak; KDK.cs denemelerinden). Mevcut fonksiyonlar değişmedi. =====
    // Kanıtlar: kesim listesi okuma, kesim listesi tablosu, Buda/Uzat (sina_*.ps1 ve log\*.log).

    static object GI(object o, string n, params object[] idx) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, idx); }
    static DispatchWrapper[] DWDizi(object[] a)
    {
        var w = new DispatchWrapper[a.Length];
        for (int i = 0; i < a.Length; i++) w[i] = new DispatchWrapper(Ac(a[i]));
        return w;
    }
    static string OzellikOku(object cpm, string ad)
    {
        object[] args = { ad, false, "", "" };
        var pm = new ParameterModifier(4); pm[2] = true; pm[3] = true;
        cpm.GetType().InvokeMember("Get4", BindingFlags.InvokeMethod, null, cpm, args, new[] { pm }, null, null);
        return args[3] == null ? "" : args[3].ToString();
    }
    // "440", "45°", "45,00°" → sayı; okunamazsa NaN.
    static double Sayi(string s)
    {
        if (string.IsNullOrEmpty(s)) return double.NaN;
        var sb = new StringBuilder();
        foreach (char ch in s) { if (char.IsDigit(ch) || ch == '-') sb.Append(ch); else if (ch == ',' || ch == '.') sb.Append('.'); }
        double v;
        return double.TryParse(sb.ToString(), System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out v) ? v : double.NaN;
    }

    // Kutusu (mm) verilen model noktasını içeren ilk görünür katı gövde; yoksa null. Buda/Uzat'a gövde seçmek için (kanıtlandı, KD_Budama).
    public static object GovdeNoktada(object doc, double xMm, double yMm, double zMm)
    {
        object bodies = C(doc, "GetBodies2", 0, true);
        if (bodies == null) return null;
        double t = 1e-5, px = xMm / 1000, py = yMm / 1000, pz = zMm / 1000;
        foreach (object b in (object[])bodies)
        {
            double[] bb = (double[])C(b, "GetBodyBox");
            if (px >= bb[0] - t && px <= bb[3] + t && py >= bb[1] - t && py <= bb[4] + t && pz >= bb[2] - t && pz <= bb[5] + t) return b;
        }
        return null;
    }

    // Kırp/Uzat (Buda/Uzat, uç budama). kirpilacak: kırpılacak/uzatılacak gövdeler; sinir: sınır gövdeleri (veya düzlemsel yüzler, denenmedi).
    // FeatureManager.InsertWeldmentTrimFeature2(EndCond = 4 swEndConditionTrim, Options, GapValue, BodiesToTrim, BodiesOrFaces); diziler DispatchWrapper[].
    // secenek: swWeldmentTrimExtendOptionType_e bit maskesi; KANITLI: 1 (AllowTrimmedExtensionTrim = kırpılan gövde uzayabilir), bosluk 0.
    // Kanıt (KD_Budama): kiriş eksenine kadar uzanan dikme 20 mm kırpıldı, kirişin 30 mm altında biten dikme uzatıldı; ikisi de 280,
    // hacim beklenenle 0,00 mm³; kesim listesi 280 x 2 tek öğede; kapat-aç sonrası aynı. Unsur tipi "WeldCornerFeat", varsayılan ad "Buda/Uzat1".
    // Gövde adları unsur adını alır ("Buda/Uzat1[1]"); unsuru adlandırınca gövde adları da değişir.
    public static object Budama(object doc, object[] kirpilacak, object[] sinir, int secenek, double bosluk)
    {
        return C(G(doc, "FeatureManager"), "InsertWeldmentTrimFeature2", 4, secenek, bosluk, DWDizi(kirpilacak), DWDizi(sinir));
    }

    // Buda/Uzat tanımı: köşe tipi, kırpılan gövde ve sınır sayısı, sınır seçim tipi (76 = katı gövde).
    public static string BudamaTanim(object doc, object feat)
    {
        var sb = new StringBuilder();
        object def = C(feat, "GetDefinition");
        try { sb.Append("CornerType " + G(def, "CornerType") + "; "); } catch { sb.Append("CornerType ?; "); }
        C(def, "AccessSelections", doc, new DispatchWrapper(null));
        try
        {
            sb.Append("kırpılan " + C(def, "GetBodiesToBeTrimmedCount") + ", sınır " + C(def, "GetTrimmingBoundaryCount"));
            object[] args = { 0 };
            var pm = new ParameterModifier(1); pm[0] = true;
            def.GetType().InvokeMember("GetTrimmingBoundary", BindingFlags.InvokeMethod, null, def, args, new[] { pm }, null, null);
            sb.Append(", sınır tipi " + args[0]);
        }
        finally { C(def, "ReleaseSelectionAccess"); }
        return sb.ToString();
    }

    // Parçanın kesim listesi: her dolu kesim listesi öğesi için ad, gövde sayısı ve özellikler (çözülmüş değer).
    // Türkçe SW 2024'te özellik adları: UZUNLUK, AÇI1, AÇI2, QUANTITY, Tanım, TOTAL LENGTH, MALZEME. Önce BodyFolder.UpdateCutList (belgeyi kirletebilir).
    // Satır biçimi: "ad | gövde n | UZUNLUK=440 | AÇI1=45° | AÇI2=45° | QUANTITY=2 | Tanım=TUBE, SQUARE 40,00 X 40,00 X 4,00".
    public static string KesimListesi(object doc)
    {
        var sb = new StringBuilder();
        string[] adlar = { "UZUNLUK", "AÇI1", "AÇI2", "QUANTITY", "Tanım" };
        object f = C(doc, "FirstFeature");
        while (f != null)
        {
            if ((string)C(f, "GetTypeName2") == "SolidBodyFolder")
            {
                try { C(C(f, "GetSpecificFeature2"), "UpdateCutList"); } catch { }
                object sub = C(f, "GetFirstSubFeature");
                while (sub != null)
                {
                    if ((string)C(sub, "GetTypeName2") == "CutListFolder")
                    {
                        int nb = Convert.ToInt32(C(C(sub, "GetSpecificFeature2"), "GetBodyCount"));
                        if (nb > 0)
                        {
                            sb.Append(G(sub, "Name") + " | gövde " + nb);
                            object cpm = G(sub, "CustomPropertyManager");
                            foreach (string a in adlar) { string v = ""; try { v = OzellikOku(cpm, a); } catch { v = "?"; } sb.Append(" | " + a + "=" + v); }
                            sb.Append("\n");
                        }
                    }
                    sub = C(sub, "GetNextSubFeature");
                }
            }
            f = C(f, "GetNextFeature");
        }
        return sb.ToString();
    }

    public const string KesimSablonu = @"C:\Program Files\SOLIDWORKS Corp\SOLIDWORKS\lang\turkish\cut list.sldwldtbt";

    // Teknik resimde SolidWorks KESİM LİSTESİ TABLOSU: IView.InsertWeldmentTable(UseAnchorPoint, X, Y, AnchorType, Configuration, TableTemplate).
    // x, y: tablonun sol üst köşesi (sayfa, m). KANIT (KD_Cerceve.SLDDRW): Configuration'a görünüşün ReferencedConfiguration'ı
    // ("Varsayılan<Makinelenmiş Olarak>") veya "Varsayılan" verilince null döndü (seçimli/seçimsiz, ActivateView ile de); "" ile tablo oluştu.
    // Tablo görünüşe değil SAYFAYA bağlanır (View.GetTableAnnotationCount 0 kalır; sayfa görünüşünde tip 4 tablo). Resim unsuru "WeldmentTableFeat".
    // Önce seçimsiz dener, null dönerse görünüşü seçip yeniden dener. Dönen: WeldmentCutListAnnotation (TableAnnotation üyeleri de çağrılabilir) veya null.
    public static object KesimTablosu(object drw, object view, double x, double y, string sablon, out string log)
    {
        if (string.IsNullOrEmpty(sablon)) sablon = KesimSablonu;
        C(drw, "ClearSelection2", true);
        object t = C(view, "InsertWeldmentTable", false, x, y, 1, "", sablon);
        log = "seçimsiz " + (t != null ? "oluştu" : "null");
        if (t == null)
        {
            object ext = G(drw, "Extension");
            bool s = (bool)C(ext, "SelectByID2", (string)G(view, "Name"), "DRAWINGVIEW", 0.0, 0.0, 0.0, false, 0, new DispatchWrapper(null), 0);
            t = C(view, "InsertWeldmentTable", false, x, y, 1, "", sablon);
            log += "; görünüş seçili (" + s + ") " + (t != null ? "oluştu" : "null");
            C(drw, "ClearSelection2", true);
        }
        return t;
    }

    // Sütunu kesim listesi özelliğine bağlar: SetColumnType(c, 404 = swWeldTableColumnType_CustomProperty) + SetColumnCustomProperty(c, ad).
    // KANIT (sina_a5): kullanıcı tanımlı (tip 0) sütunda SetColumnCustomProperty tek başına False döndü, hücreler boş kaldı;
    // SetColumnType(c, 404) False DÖNDÜRÜYOR AMA tipi 404 yapıyor, ardından SetColumnCustomProperty True. SetColumnType3(c, 404, false, ad) -1 döndü,
    // hiçbir şey değişmedi. Bağlanınca başlık özellik adı olur ("Tanım", "AÇI1"); baslik verilirse SetColumnTitle ile geri yazılır.
    static string SutunBagla(object tbl, int c, string ozellik, string baslik)
    {
        object rt = null; try { rt = C(tbl, "SetColumnType", c, 404); } catch (Exception ex) { rt = "hata " + ex.Message; }
        object rp = C(tbl, "SetColumnCustomProperty", c, ozellik);
        object rb = "-";
        if (!string.IsNullOrEmpty(baslik)) { try { rb = C(tbl, "SetColumnTitle", c, baslik); } catch (Exception ex) { rb = "hata " + ex.Message; } }
        string p = ""; try { p = (string)C(tbl, "GetColumnCustomProperty", c); } catch { }
        return "sütun " + c + " → " + ozellik + " (SetColumnType " + rt + ", SetColumnCustomProperty " + rp + ", başlık " + rb + "; tip "
            + C(tbl, "GetColumnType", c) + ", özellik '" + p + "', başlık '" + C(tbl, "GetColumnTitle", c) + "')" + (p == ozellik ? "" : " BAĞLANAMADI") + "; ";
    }

    // Türkçe "cut list" şablonu ÖĞE NO. | MİKT. | TANIM | UZUNLUK verir; TANIM sütunu kullanıcı tanımlı (tip 0) ve BOŞ gelir, açı sütunu yoktur.
    // Bu fonksiyon: başlığı tanimBaslik olan özelliksiz sütunu kesim listesi özelliği "Tanım"a bağlar; özelliği "AÇI1"/"AÇI2" olan sütun yoksa
    // UZUNLUK sütunundan sonra ekler (InsertColumn2(3 = sonrasına, ...) + SutunBagla). Başlıklar: TANIM, AÇI 1, AÇI 2.
    // Kullanıcı kararı (2026-11-22): eleman, boy, açı, adet.
    public static string KesimTablosuSutunlar(object tbl, string tanimBaslik)
    {
        var sb = new StringBuilder();
        int nc = Convert.ToInt32(G(tbl, "ColumnCount"));
        int uz = -1; bool a1 = false, a2 = false;
        for (int c = 0; c < nc; c++)
        {
            string p = ""; try { p = (string)C(tbl, "GetColumnCustomProperty", c); } catch { }
            string bas = (string)C(tbl, "GetColumnTitle", c);
            if (p == "UZUNLUK") uz = c;
            if (p == "AÇI1") a1 = true;
            if (p == "AÇI2") a2 = true;
            if (!string.IsNullOrEmpty(tanimBaslik) && bas == tanimBaslik && string.IsNullOrEmpty(p))
                sb.Append(SutunBagla(tbl, c, "Tanım", tanimBaslik));
        }
        if (uz < 0) uz = nc - 1;
        int sonra = uz;
        foreach (string ad in new[] { "AÇI1", "AÇI2" })
        {
            if ((ad == "AÇI1" && a1) || (ad == "AÇI2" && a2)) continue;
            string bas = ad == "AÇI1" ? "AÇI 1" : "AÇI 2";
            bool ok = (bool)C(tbl, "InsertColumn2", 3, sonra, bas, 0);
            int yeni = sonra + 1;
            sb.Append(ad + " ekle " + ok + ": " + (ok ? SutunBagla(tbl, yeni, ad, bas) : "") + " ");
            sonra = yeni;
        }
        return sb.Length == 0 ? "değişiklik yok" : sb.ToString();
    }

    // Tablo biçimi: yazı yüksekliği (m; 0 = dokunma), sütun genişlikleri (m; null = dokunma), sol üst köşe (sayfa, m).
    // KANIT (sina_a5): SetTextFormat(false, tf) True; SetColumnWidth(c, w, 0) uygulandı; Annotation.SetPosition2 True. Varsayılan şablonda
    // 6 sütun A4 sayfadan taştı (sina_a4 PDF); 3,5 mm yazıda ÖĞE NO. 16, MİKT. 14, TANIM 60, UZUNLUK 24, AÇI 14+14 mm sığar.
    public static string KesimTablosuBicim(object tbl, double yazi, double[] genislik, double x, double y)
    {
        var sb = new StringBuilder();
        if (yazi > 0)
        {
            object tf = C(tbl, "GetTextFormat");
            S(tf, "CharHeight", yazi);
            sb.Append("yazı " + C(tbl, "SetTextFormat", false, tf) + "; ");
        }
        if (genislik != null)
        {
            int nc = Convert.ToInt32(G(tbl, "ColumnCount"));
            for (int c = 0; c < nc && c < genislik.Length; c++) C(tbl, "SetColumnWidth", c, genislik[c], 0);
            sb.Append("genişlik ");
            for (int c = 0; c < nc; c++) sb.Append(Mm(Convert.ToDouble(C(tbl, "GetColumnWidth", c))) + (c < nc - 1 ? "/" : "; "));
        }
        object an = C(tbl, "GetAnnotation");
        sb.Append("konum " + C(an, "SetPosition2", x, y, 0.0));
        return sb.ToString();
    }

    // Tanım karşılaştırması için sayıları sadeleştirir: "40,000 X 4,000" ve "40,00 X 4,00" → "40 X 4" (resimde ondalık sayısı belge ayarından gelir).
    static string Sade(string s)
    {
        if (s == null) return "";
        return System.Text.RegularExpressions.Regex.Replace(s.Trim(), @"\d+([.,]\d+)?", delegate (System.Text.RegularExpressions.Match m)
        {
            double v; return double.TryParse(m.Value.Replace(',', '.'), System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out v)
                ? v.ToString("G", System.Globalization.CultureInfo.InvariantCulture) : m.Value;
        });
    }

    // Tablo dökümü: "[satır] hücre | hücre |" (DisplayedText).
    public static string TabloOku(object tbl)
    {
        var sb = new StringBuilder();
        int nr = Convert.ToInt32(G(tbl, "RowCount")), nc = Convert.ToInt32(G(tbl, "ColumnCount"));
        sb.Append("tablo tipi " + G(tbl, "Type") + ", " + nr + " x " + nc + "\n");
        for (int r = 0; r < nr; r++)
        {
            sb.Append("  [" + r + "] ");
            for (int c = 0; c < nc; c++) { string t = ""; try { t = (string)GI(tbl, "DisplayedText", r, c); } catch { t = "?"; } sb.Append(t + " | "); }
            sb.Append("\n");
        }
        return sb.ToString();
    }

    // Kesim listesi tablosunu parçanın kesim listesiyle karşılaştırır: her dolu kesim listesi öğesi için tabloda adet, UZUNLUK, AÇI1, AÇI2
    // ve Tanım değerleri aynı olan kullanılmamış bir satır arar. Sütunlar özellik adından (GetColumnCustomProperty), adet sütunu tipten (402)
    // bulunur; satır 0 başlık sayılır. Beş sütun da ZORUNLU (kullanıcı kararı: eleman, boy, açı, adet).
    // DÜZELTME (2026-11-23, denetim.md çekince 2): eski sürüm bulunamayan sütunu atlıyor, boş/okunamayan hücreyi (Sayi = NaN; NaN karşılaştırması
    // false) eşleşmiş sayıyordu (sina_a4: açı ve tanım sütunları yokken "eşleşen 4 / 4"). Şimdi:
    //  - eksik sütun: öğe yalnız mevcut sütunlarda uysa da "?" (doğrulanamadı) yazılır, eşleşen SAYILMAZ;
    //  - boş veya sayıya çevrilemeyen tablo hücresi ya da parçadaki değer "okunamadı" olur, o alan eşleşmez;
    //  - tabloda hiçbir öğeye karşılık gelmeyen veri satırı ve parçada dolu öğe olmaması da uyuşmazlıktır.
    // Dönen: ilk satır "SONUÇ: TAMAM — eşleşen n / m (tablo veri satırı k)" veya "SONUÇ: UYUŞMAZLIK — eşleşen ...; nedenler",
    // ardından sütun indeksleri, okunamayan hücreler, öğe öğe ✓ / ? / ✗ (✗ için en yakın satırdaki farklar).
    public static string KesimKarsilastir(object part, object tbl)
    {
        var sb = new StringBuilder();
        int nr = Convert.ToInt32(G(tbl, "RowCount")), nc = Convert.ToInt32(G(tbl, "ColumnCount"));
        string[] alan = { "adet", "uzunluk", "açı1", "açı2", "tanım" };
        string[] oz = { "QUANTITY", "UZUNLUK", "AÇI1", "AÇI2", "Tanım" };   // KesimListesi anahtarları; tablo sütun özellikleri (adet hariç)
        int[] col = { -1, -1, -1, -1, -1 };
        for (int c = 0; c < nc; c++)
        {
            string p = ""; try { p = (string)C(tbl, "GetColumnCustomProperty", c); } catch { }
            int tip = -1; try { tip = Convert.ToInt32(C(tbl, "GetColumnType", c)); } catch { }
            if (tip == 402 && col[0] < 0) col[0] = c;
            for (int k = 1; k < 5; k++) if (p == oz[k] && col[k] < 0) col[k] = c;
        }
        var eksik = new List<string>();
        for (int k = 0; k < 5; k++) if (col[k] < 0) eksik.Add(alan[k]);
        string eksikMetin = string.Join(", ", eksik.ToArray());
        sb.Append("sütunlar: adet " + col[0] + ", uzunluk " + col[1] + ", açı1 " + col[2] + ", açı2 " + col[3] + ", tanım " + col[4]
            + (eksik.Count > 0 ? "  → EKSİK SÜTUN: " + eksikMetin + " (bu alanlar doğrulanamaz, öğeler eşleşen sayılmaz)" : "") + "\n");

        // Alan karşılaştırması: 1 eşit, 0 farklı, -1 tablo hücresi okunamadı (boş / sayı değil), -2 parçadaki değer okunamadı.
        Func<int, string, string, int> karsilastir = (k, t, p) =>
        {
            if (k == 4)
            {
                if (p == null || p.Trim().Length == 0 || p == "?") return -2;
                if (t == null || t.Trim().Length == 0) return -1;
                return Sade(t) == Sade(p) ? 1 : 0;
            }
            double pv = Sayi(p), tv = Sayi(t);
            if (double.IsNaN(pv) || double.IsInfinity(pv)) return -2;
            if (double.IsNaN(tv) || double.IsInfinity(tv)) return -1;
            return Math.Abs(tv - pv) <= 0.01 ? 1 : 0;
        };

        // Hücreler bir kez okunur (okunamayan = null); boş / sayı olmayan hücreler listelenir.
        var hucre = new string[Math.Max(nr, 1), 5];
        var okunamayan = new List<string>();
        for (int r = 1; r < nr; r++)
            for (int k = 0; k < 5; k++)
            {
                if (col[k] < 0) continue;
                string t = null; try { t = (string)GI(tbl, "DisplayedText", r, col[k]); } catch { t = null; }
                hucre[r, k] = t;
                bool bos = t == null || t.Trim().Length == 0;
                if (bos || (k < 4 && double.IsNaN(Sayi(t)))) okunamayan.Add("satır " + r + " " + alan[k] + " (" + (t == null ? "okunamadı" : "'" + t + "'") + ")");
            }
        if (okunamayan.Count > 0) sb.Append("okunamayan hücre: " + string.Join("; ", okunamayan.ToArray()) + "\n");

        var kullanildi = new bool[Math.Max(nr, 1)];
        int n = 0, ok = 0, dogrulanamayan = 0, eslesmeyen = 0;
        foreach (string satir in KesimListesi(part).Split(new[] { '\n' }, StringSplitOptions.RemoveEmptyEntries))
        {
            n++;
            var d = new Dictionary<string, string>();
            foreach (string parca in satir.Split('|')) { int e = parca.IndexOf('='); if (e > 0) d[parca.Substring(0, e).Trim()] = parca.Substring(e + 1).Trim(); }
            var bek = new string[5];
            for (int k = 0; k < 5; k++) bek[k] = d.ContainsKey(oz[k]) ? d[oz[k]] : "";
            int bul = -1, yakin = -1, yakinPuan = -1;
            for (int r = 1; r < nr && bul < 0; r++)
            {
                if (kullanildi[r]) continue;
                bool esit = true; int puan = 0;
                for (int k = 0; k < 5; k++) { if (col[k] < 0) continue; if (karsilastir(k, hucre[r, k], bek[k]) == 1) puan++; else esit = false; }
                if (esit) bul = r;
                else if (puan > yakinPuan) { yakinPuan = puan; yakin = r; }
            }
            string ozet = bek[0] + " x " + bek[1] + " (" + bek[2] + "/" + bek[3] + ")";
            if (bul > 0 && eksik.Count == 0) { ok++; kullanildi[bul] = true; sb.Append("  ✓ " + ozet + " → tablo satırı " + bul + "\n"); }
            else if (bul > 0)
            {
                dogrulanamayan++; kullanildi[bul] = true;
                sb.Append("  ? " + ozet + " → tablo satırı " + bul + " yalnız mevcut sütunlarda uyuyor; DOĞRULANAMADI (eksik sütun: " + eksikMetin + ")\n");
            }
            else
            {
                eslesmeyen++;
                sb.Append("  ✗ tabloda yok: " + satir + "\n");
                if (yakin > 0)
                {
                    var fark = new List<string>();
                    for (int k = 0; k < 5; k++)
                    {
                        if (col[k] < 0) continue;
                        int e = karsilastir(k, hucre[yakin, k], bek[k]);
                        string tm = hucre[yakin, k] == null ? "null" : "'" + hucre[yakin, k] + "'";
                        if (e == 0) fark.Add(alan[k] + " tablo " + tm + " ≠ parça '" + bek[k] + "'");
                        else if (e == -1) fark.Add(alan[k] + " tablo hücresi OKUNAMADI (" + tm + "; parça '" + bek[k] + "')");
                        else if (e == -2) fark.Add(alan[k] + " parçadaki değer OKUNAMADI ('" + bek[k] + "')");
                    }
                    sb.Append("      en yakın satır " + yakin + ": " + string.Join("; ", fark.ToArray()) + "\n");
                }
            }
        }
        var karsiliksiz = new List<string>();
        for (int r = 1; r < nr; r++) if (!kullanildi[r]) karsiliksiz.Add(r.ToString());
        if (karsiliksiz.Count > 0) sb.Append("  ! tabloda karşılığı olmayan veri satırı: " + string.Join(", ", karsiliksiz.ToArray()) + "\n");

        bool tamam = n > 0 && ok == n && eksik.Count == 0 && karsiliksiz.Count == 0;
        string bas = "SONUÇ: " + (tamam ? "TAMAM" : "UYUŞMAZLIK") + " — eşleşen " + ok + " / " + n + " (tablo veri satırı " + Math.Max(nr - 1, 0) + ")";
        if (!tamam)
        {
            var neden = new List<string>();
            if (n == 0) neden.Add("parçada dolu kesim listesi öğesi yok");
            if (eksik.Count > 0) neden.Add("eksik sütun: " + eksikMetin);
            if (dogrulanamayan > 0) neden.Add("doğrulanamayan öğe " + dogrulanamayan);
            if (eslesmeyen > 0) neden.Add("eşleşmeyen/okunamayan öğe " + eslesmeyen);
            if (karsiliksiz.Count > 0) neden.Add("karşılıksız tablo satırı " + karsiliksiz.Count);
            bas += "; " + string.Join("; ", neden.ToArray());
        }
        sb.Insert(0, bas + "\n");
        return sb.ToString();
    }
}
