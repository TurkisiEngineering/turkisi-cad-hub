using System;
using System.Collections.Generic;
using System.Globalization;
using System.Text;
using SolidWorks.Interop.sldworks;

// Bağımsız montaj denetçisi (30 - DIY Oyuncu Faresi). Uzunluklar metre. Benzersiz tip adı: MontajDenetci30Bag.
// Montajı DEĞİŞTİRMEZ (yalnız okur; geçici gövdeler belgeye eklenmez).
public static class MontajDenetci30Bag
{
    static readonly CultureInfo Inv = CultureInfo.InvariantCulture;
    static string Mm(double v) { return (v * 1000).ToString("0.###", Inv); }

    // ---------------- bileşenler ----------------
    public static string Bilesenler(object asmObj)
    {
        var asm = (AssemblyDoc)asmObj;
        var sb = new StringBuilder();
        object[] comps = (object[])asm.GetComponents(true);
        sb.AppendLine("bileşen sayısı " + comps.Length);
        foreach (object o in comps)
        {
            var c = (Component2)o;
            string yol = c.GetPathName();
            bool dosya = System.IO.File.Exists(yol);
            object md = c.GetModelDoc2();
            object[] gv = c.GetBodies2(0) as object[];
            double[] a = (double[])((MathTransform)c.Transform2).ArrayData;
            string ww = "-";
            if (md != null) { try { ww = ((ModelDoc2)md).Extension.GetWhatsWrongCount().ToString(); } catch (Exception ex) { ww = "?" + ex.Message; } }
            sb.AppendFormat(Inv, "  {0} | yol {1} | dosya var {2} | model yüklü {3} | bastırma {4} (IsSuppressed {5}) | sabit {6} | durum {7} | konf '{8}' | gövde {9} | parça WhatsWrong {10} | t=({11:0.####},{12:0.####},{13:0.####}) mm R=[{14:0.####},{15:0.####},{16:0.####},{17:0.####},{18:0.####},{19:0.####},{20:0.####},{21:0.####},{22:0.####}]\n",
                c.Name2, yol, dosya, md != null, c.GetSuppression2(), c.IsSuppressed(), c.IsFixed(), c.GetConstrainedStatus(), c.ReferencedConfiguration,
                gv == null ? 0 : gv.Length, ww, a[9] * 1000, a[10] * 1000, a[11] * 1000, a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8]);
            if (gv != null)
                foreach (object b in gv) sb.AppendLine("      gövde: " + ((Body2)b).Name);
        }
        return sb.ToString();
    }

    // Parça koordinatında kesin kutu (bütün katı gövdeler, GetExtremePoint). [xmin,ymin,zmin,xmax,ymax,zmax] m
    public static double[] ParcaKutu(object compObj)
    {
        var c = (Component2)compObj;
        double[] k = { 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
        object[] gv = c.GetBodies2(0) as object[];
        if (gv == null) return k;
        double[][] yon = { new[] { 1.0, 0, 0 }, new[] { -1.0, 0, 0 }, new[] { 0, 1.0, 0 }, new[] { 0, -1.0, 0 }, new[] { 0, 0, 1.0 }, new[] { 0, 0, -1.0 } };
        foreach (object bo in gv)
        {
            var b = (Body2)bo;
            foreach (double[] d in yon)
            {
                double x, y, z;
                if (!b.GetExtremePoint(d[0], d[1], d[2], out x, out y, out z)) continue;
                double[] p = { x, y, z };
                for (int i = 0; i < 3; i++) { if (p[i] < k[i]) k[i] = p[i]; if (p[i] > k[3 + i]) k[3 + i] = p[i]; }
            }
        }
        return k;
    }

    // ---------------- mate'ler ----------------
    static string VarlikMetni(MateEntity2 me)
    {
        string bil = me.ReferenceComponent == null ? "(montaj)" : me.ReferenceComponent.Name2;
        object r = me.Reference;
        string tur = "?";
        try
        {
            if (r is Feature) tur = "unsur '" + ((Feature)r).Name + "'";
            else if (r is Face2)
            {
                Surface s = (Surface)((Face2)r).GetSurface();
                if (s.IsCylinder()) { double[] p = (double[])s.CylinderParams; tur = string.Format(Inv, "silindir yüz Ø{0:0.###} eksen ({1:0.###},{2:0.###},{3:0.###}) yön ({4:0.##},{5:0.##},{6:0.##})", p[6] * 2000, p[0] * 1000, p[1] * 1000, p[2] * 1000, p[3], p[4], p[5]); }
                else if (s.IsPlane()) tur = "düz yüz";
                else tur = "yüz";
            }
            else if (r != null) tur = r.GetType().Name;
        }
        catch (Exception ex) { tur = "okunamadı " + ex.Message; }
        return bil + " / " + tur + " (refTip " + me.ReferenceType2 + ")";
    }

    public static string Mateler(object asmObj)
    {
        var doc = (ModelDoc2)asmObj;
        var sb = new StringBuilder();
        int n = 0;
        Feature f = (Feature)doc.FirstFeature();
        while (f != null)
        {
            if (f.GetTypeName2() == "MateGroup")
            {
                Feature sf = (Feature)f.GetFirstSubFeature();
                while (sf != null)
                {
                    n++;
                    bool uy; int kod = sf.GetErrorCode2(out uy);
                    string ek = "";
                    try
                    {
                        object spec = sf.GetSpecificFeature2();
                        Mate2 m = spec as Mate2;
                        if (m != null)
                        {
                            ek = string.Format(" | tip {0} hizalama {1} flip {2} bastırılmış {3}", m.Type, m.Alignment, m.Flipped, sf.IsSuppressed());
                            int ne = m.GetMateEntityCount();
                            for (int i = 0; i < ne; i++) ek += "\n        varlık " + (i + 1) + ": " + VarlikMetni(m.MateEntity(i));
                        }
                        DisplayDimension dd = sf.GetFirstDisplayDimension() as DisplayDimension;
                        if (dd != null) ek += string.Format(Inv, "\n        ölçü {0:0.####} mm", ((Dimension)dd.GetDimension2(0)).SystemValue * 1000);
                    }
                    catch (Exception ex) { ek += " (ayrıntı okunamadı: " + ex.Message + ")"; }
                    sb.AppendFormat("  {0} [{1}] hata {2} uyarı {3}{4}\n", sf.Name, sf.GetTypeName2(), kod, uy, ek);
                    sf = (Feature)sf.GetNextSubFeature();
                }
            }
            f = (Feature)f.GetNextFeature();
        }
        sb.Insert(0, "mate sayısı " + n + "\n");
        return sb.ToString();
    }

    // Montaj ağacındaki (mate olmayan) unsurların hata kodları
    public static string AgacHatalari(object asmObj)
    {
        var doc = (ModelDoc2)asmObj;
        var sb = new StringBuilder(); int n = 0, h = 0;
        Feature f = (Feature)doc.FirstFeature();
        while (f != null)
        {
            bool uy; int kod = f.GetErrorCode2(out uy); n++;
            if (kod != 0 || uy) { h++; sb.AppendFormat("  HATALI: {0} [{1}] kod {2} uyarı {3}\n", f.Name, f.GetTypeName2(), kod, uy); }
            f = (Feature)f.GetNextFeature();
        }
        return "üst düzey unsur " + n + ", hatalı/uyarılı " + h + "\n" + sb.ToString();
    }

    // ---------------- girişim ----------------
    public static string Girisim(object asmObj, bool cokGovde, bool cakisik)
    {
        var asm = (AssemblyDoc)asmObj;
        var sb = new StringBuilder();
        InterferenceDetectionMgr idm = asm.InterferenceDetectionManager;
        try
        {
            idm.TreatCoincidenceAsInterference = cakisik;
            idm.TreatSubAssembliesAsComponents = false;
            idm.IncludeMultibodyPartInterferences = cokGovde;
            idm.IgnoreHiddenBodies = true;
            idm.MakeInterferingPartsTransparent = false;
            idm.CreateFastenersFolder = false;
            sb.AppendLine("  ayar: çakışık=" + idm.TreatCoincidenceAsInterference + " çok gövde=" + idm.IncludeMultibodyPartInterferences);
            object arr = idm.GetInterferences();
            object[] liste = arr as object[];
            sb.Insert(0, "GİRİŞİM sayısı " + (liste == null ? 0 : liste.Length) + " (GetInterferenceCount " + idm.GetInterferenceCount() + ")\n");
            if (liste != null)
            {
                int i = 0;
                foreach (object it in liste)
                {
                    i++;
                    var g = (IInterference)it;
                    var ad = new List<string>();
                    foreach (object c in (object[])g.Components) ad.Add(((Component2)c).Name2);
                    string kutu = "";
                    try { Body2 b = (Body2)g.GetInterferenceBody(); if (b != null) { double[] bb = (double[])b.GetBodyBox(); kutu = string.Format(Inv, " kutu x {0:0.###}…{1:0.###}, y {2:0.###}…{3:0.###}, z {4:0.###}…{5:0.###}", bb[0] * 1000, bb[3] * 1000, bb[1] * 1000, bb[4] * 1000, bb[2] * 1000, bb[5] * 1000); } }
                    catch (Exception ex) { kutu = " (kutu yok: " + ex.Message + ")"; }
                    sb.AppendFormat(Inv, "  #{0}: {1} | hacim {2:0.####} mm³{3}\n", i, string.Join(" ↔ ", ad.ToArray()), g.Volume * 1e9, kutu);
                }
            }
        }
        catch (Exception ex) { sb.AppendLine("GİRİŞİM HATA: " + ex.Message); }
        finally { idm.Done(); }
        return sb.ToString();
    }

    // ---------------- dönüşümler (ArrayData: satır vektörü düzeni, p' = p·M + t; M[i][j] = a[3i+j]) ----------------
    public static double[] Birim() { return new double[] { 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0 }; }
    public static double[] Otele(double dx, double dy, double dz) { return new double[] { 1, 0, 0, 0, 1, 0, 0, 0, 1, dx, dy, dz, 1, 0, 0, 0 }; }
    // (px,py,pz)'den geçen u ekseni çevresinde sağ el kuralıyla θ dönme
    public static double[] Don(double ux, double uy, double uz, double px, double py, double pz, double th)
    {
        double n = Math.Sqrt(ux * ux + uy * uy + uz * uz); ux /= n; uy /= n; uz /= n;
        double c = Math.Cos(th), s = Math.Sin(th), v = 1 - c;
        double[,] R = {
            { c + ux*ux*v,     ux*uy*v - uz*s, ux*uz*v + uy*s },
            { uy*ux*v + uz*s,  c + uy*uy*v,    uy*uz*v - ux*s },
            { uz*ux*v - uy*s,  uz*uy*v + ux*s, c + uz*uz*v } };
        double[] a = new double[16];
        for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) a[3 * i + j] = R[j, i];
        double[] p = { px, py, pz };
        for (int j = 0; j < 3; j++) { double rp = R[j, 0] * px + R[j, 1] * py + R[j, 2] * pz; a[9 + j] = p[j] - rp; }
        a[12] = 1;
        return a;
    }
    // önce A sonra B uygula
    public static double[] Bilesim(double[] A, double[] B)
    {
        double[] r = new double[16];
        for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) { double s = 0; for (int k = 0; k < 3; k++) s += A[3 * i + k] * B[3 * k + j]; r[3 * i + j] = s; }
        for (int j = 0; j < 3; j++) { double s = B[9 + j]; for (int k = 0; k < 3; k++) s += A[9 + k] * B[3 * k + j]; r[9 + j] = s; }
        r[12] = 1; return r;
    }
    public static double[] BilesenXf(object comp) { return (double[])((MathTransform)((Component2)comp).Transform2).ArrayData; }
    public static double[] Uygula(double[] a, double x, double y, double z)
    {
        return new double[] { x * a[0] + y * a[3] + z * a[6] + a[9], x * a[1] + y * a[4] + z * a[7] + a[10], x * a[2] + y * a[5] + z * a[8] + a[11] };
    }

    // ---------------- geçici gövdeler ----------------
    // Bileşen gövdelerinin kopyaları; bileşen dönüşümü + ek dönüşüm uygulanmış (montaj koordinatı). adFiltre boş değilse ad içinde geçmeli.
    public static object[] Gecici(object app, object compObj, double[] ek, string adFiltre)
    {
        var c = (Component2)compObj;
        MathUtility mu = (MathUtility)((SldWorks)app).GetMathUtility();
        double[] top = Bilesim(BilesenXf(c), ek ?? Birim());
        var l = new List<object>();
        object[] gv = c.GetBodies2(0) as object[];
        if (gv == null) return new object[0];
        foreach (object bo in gv)
        {
            var b = (Body2)bo;
            if (!string.IsNullOrEmpty(adFiltre) && b.Name.IndexOf(adFiltre, StringComparison.OrdinalIgnoreCase) < 0) continue;
            Body2 k = (Body2)b.Copy();
            MathTransform t = (MathTransform)mu.CreateTransform(top);
            k.ApplyTransform(t);
            Ad[k] = b.Name;
            l.Add(k);
        }
        return l.ToArray();
    }
    static readonly Dictionary<object, string> Ad = new Dictionary<object, string>();
    public static string GovdeAdi(object b) { string s; return Ad.TryGetValue(b, out s) ? s : ((Body2)b).Name; }
    public static void Temizle() { Ad.Clear(); }

    static bool KutuYakin(double[] a, double[] b, double pay)
    {
        for (int i = 0; i < 3; i++) { if (a[i] - pay > b[3 + i] || b[i] - pay > a[3 + i]) return false; }
        return true;
    }
    static double[] YuzKutu(Face2 f) { return (double[])f.GetBox(); }

    // İki gövde kümesi arasındaki en kısa mesafe (yüz-yüz IEntity.GetDistance), kutular 'pay' içinde değilse atlanır (sonuç ≥ pay demektir).
    // Dönen: [mesafe m (yoksa 1e9), p1x,p1y,p1z, p2x,p2y,p2z]; ad çıkışı: gövde adları.
    public static double[] MinMesafe(object[] A, object[] B, double pay, out string adlar)
    {
        double enk = 1e9; double[] p1 = null, p2 = null; adlar = "";
        foreach (object ao in A)
        {
            var a = (Body2)ao; double[] ka = (double[])a.GetBodyBox();
            foreach (object bo in B)
            {
                var b = (Body2)bo; double[] kb = (double[])b.GetBodyBox();
                if (!KutuYakin(ka, kb, pay)) continue;
                object[] fa = (object[])a.GetFaces(); object[] fb = (object[])b.GetFaces();
                var fbk = new List<double[]>(); foreach (object x in fb) fbk.Add(YuzKutu((Face2)x));
                foreach (object xa in fa)
                {
                    double[] kfa = YuzKutu((Face2)xa);
                    if (!KutuYakin(kfa, kb, Math.Min(pay, enk))) continue;
                    for (int j = 0; j < fb.Length; j++)
                    {
                        if (!KutuYakin(kfa, fbk[j], Math.Min(pay, enk))) continue;
                        object q1, q2; double d;
                        int st = ((Entity)xa).GetDistance(fb[j], true, null, out q1, out q2, out d);
                        if (st != 0) continue;
                        if (d < enk) { enk = d; p1 = (double[])q1; p2 = (double[])q2; adlar = GovdeAdi(a) + " ↔ " + GovdeAdi(b); }
                    }
                }
            }
        }
        double[] r = new double[7]; r[0] = enk;
        if (p1 != null) { r[1] = p1[0]; r[2] = p1[1]; r[3] = p1[2]; r[4] = p2[0]; r[5] = p2[1]; r[6] = p2[2]; }
        return r;
    }

    // Gövde kümesinin bir yöndeki uç noktası (montaj koordinatı)
    public static double[] UcNokta(object[] A, double dx, double dy, double dz)
    {
        double enb = -1e9; double[] r = null;
        foreach (object ao in A)
        {
            double x, y, z;
            if (!((Body2)ao).GetExtremePoint(dx, dy, dz, out x, out y, out z)) continue;
            double s = x * dx + y * dy + z * dz;
            if (s > enb) { enb = s; r = new double[] { x, y, z }; }
        }
        return r;
    }

    public static string KesisimNot = "";
    // İki gövdenin kesişimi (kopyalar üzerinde): [hacim mm³, xmin, ymin, zmin, xmax, ymax, zmax (mm)]; kesişim yoksa hacim 0.
    public static double[] Kesisim(object aObj, object bObj)
    {
        double[] k = { 0, 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
        Body2 a = ((Body2)aObj).Copy() as Body2; Body2 b = ((Body2)bObj).Copy() as Body2;
        if (a == null || b == null) { KesisimNot = "Copy null"; return k; }
        int hata = 0;
        object r = null;
        try { r = a.Operations2(15901, b, out hata); } catch (Exception ex) { KesisimNot = "Operations2 " + ex.Message; return k; }
        KesisimNot = "hata " + hata;
        object[] l = r as object[];
        if (l == null) return k;
        foreach (object o in l)
        {
            var g = o as Body2;
            if (g == null) continue;
            double[] bb = g.GetBodyBox() as double[];
            if (bb == null) continue;
            double[] mp = g.GetMassProperties(1.0) as double[];
            if (mp != null) k[0] += mp[3] * 1e9;
            else { k[0] += (bb[3] - bb[0]) * (bb[4] - bb[1]) * (bb[5] - bb[2]) * 1e9; KesisimNot += " (hacim kutudan)"; }
            for (int i = 0; i < 3; i++) { if (bb[i] * 1000 < k[1 + i]) k[1 + i] = bb[i] * 1000; if (bb[3 + i] * 1000 > k[4 + i]) k[4 + i] = bb[3 + i] * 1000; }
        }
        return k;
    }

    // Noktadan gövde kümesine en kısa mesafe (yüzlerde GetClosestPointOn). [mesafe m, x, y, z]
    public static double[] NoktaMesafe(object[] A, double x, double y, double z, out string ad)
    {
        double enk = 1e9; double[] r = { 1e9, 0, 0, 0 }; ad = "";
        foreach (object ao in A)
            foreach (object fo in (object[])((Body2)ao).GetFaces())
            {
                double[] p = ((Face2)fo).GetClosestPointOn(x, y, z) as double[];
                if (p == null) continue;
                double d = Math.Sqrt((p[0] - x) * (p[0] - x) + (p[1] - y) * (p[1] - y) + (p[2] - z) * (p[2] - z));
                if (d < enk) { enk = d; r = new double[] { d, p[0], p[1], p[2] }; ad = GovdeAdi(ao); }
            }
        return r;
    }

    // Dur açısı: hareketli bileşeni (pivot, eksen) çevresinde 0'dan isaret*thMax'a döndürürken hedef gövdelere ilk temas açısı (ikiye bölme).
    // Hareketli küme: compObj gövdeleri (adFiltre); temas ölçütü MinMesafe < tol. Dönen [θ, θ'daki mesafe].
    public static double[] DurAci(object app, object compObj, string adFiltre, double ux, double uy, double uz, double px, double py, double pz,
                                  double thMax, object[] hedef, double tol, int adim)
    {
        double lo = 0, hi = thMax; string ad;
        object[] g = Gecici(app, compObj, Don(ux, uy, uz, px, py, pz, hi), adFiltre);
        double dhi = MinMesafe(g, hedef, 0.002, out ad)[0];
        if (dhi > tol) return new double[] { double.NaN, dhi };
        for (int i = 0; i < adim; i++)
        {
            double m = (lo + hi) / 2;
            g = Gecici(app, compObj, Don(ux, uy, uz, px, py, pz, m), adFiltre);
            double d = MinMesafe(g, hedef, 0.002, out ad)[0];
            if (d > tol) lo = m; else hi = m;
        }
        g = Gecici(app, compObj, Don(ux, uy, uz, px, py, pz, lo), adFiltre);
        return new double[] { lo, MinMesafe(g, hedef, 0.002, out ad)[0] };
    }
    // ---------------- Measure ile bileşen yüzleri arası en kısa mesafe (montaj bağlamı, bileşen dönüşümleri dahil) ----------------
    static double[] KutuDonustur(double[] b, double[] a)
    {
        double[] k = { 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
        for (int i = 0; i < 8; i++)
        {
            double x = (i & 1) == 0 ? b[0] : b[3], y = (i & 2) == 0 ? b[1] : b[4], z = (i & 4) == 0 ? b[2] : b[5];
            double[] p = Uygula(a, x, y, z);
            for (int j = 0; j < 3; j++) { if (p[j] < k[j]) k[j] = p[j]; if (p[j] > k[3 + j]) k[3 + j] = p[j]; }
        }
        return k;
    }
    static List<object[]> YuzListesi(object compObj, string filt)
    {
        var c = (Component2)compObj; double[] a = BilesenXf(c);
        var l = new List<object[]>();
        object[] gv = c.GetBodies2(0) as object[];
        if (gv == null) return l;
        foreach (object bo in gv)
        {
            var b = (Body2)bo;
            if (!string.IsNullOrEmpty(filt) && b.Name.IndexOf(filt, StringComparison.OrdinalIgnoreCase) < 0) continue;
            foreach (object f in (object[])b.GetFaces()) l.Add(new object[] { f, KutuDonustur((double[])((Face2)f).GetBox(), a), b.Name });
        }
        return l;
    }
    public static string OlcumHata = "";
    // Dönen [mesafe m (yoksa 1e9), denenen çift sayısı]; bilgi: gövde adları ve iki yüzün montaj kutusu merkezi
    public static double[] Olc(object asmObj, object compA, string filtA, object compB, string filtB, double pay, out string bilgi)
    {
        ModelDocExtension ext = ((ModelDoc2)asmObj).Extension;
        Measure m = (Measure)ext.CreateMeasure();
        try { m.ArcOption = 1; } catch { }
        var A = YuzListesi(compA, filtA); var B = YuzListesi(compB, filtB);
        double enk = 1e9; int n = 0; bilgi = ""; OlcumHata = "";
        foreach (object[] fa in A)
            foreach (object[] fb in B)
            {
                double p = Math.Min(pay, enk);
                if (!KutuYakin((double[])fa[1], (double[])fb[1], p)) continue;
                n++;
                bool ok = false;
                try { ok = m.Calculate(new object[] { fa[0], fb[0] }); }
                catch (Exception ex) { OlcumHata = ex.Message; }
                if (!ok) { try { ok = m.Calculate(new System.Runtime.InteropServices.DispatchWrapper[] { new System.Runtime.InteropServices.DispatchWrapper(fa[0]), new System.Runtime.InteropServices.DispatchWrapper(fb[0]) }); } catch (Exception ex) { OlcumHata = ex.Message; } }
                if (!ok) continue;
                double d = m.Distance;
                if (d < 0) continue;
                if (d < enk)
                {
                    enk = d; double[] ka = (double[])fa[1], kb = (double[])fb[1];
                    bilgi = string.Format(Inv, "{0} ↔ {1}; yüz kutuları x {2:0.##}…{3:0.##} y {4:0.###}…{5:0.###} z {6:0.##}…{7:0.##} / x {8:0.##}…{9:0.##} y {10:0.###}…{11:0.###} z {12:0.##}…{13:0.##}",
                        fa[2], fb[2], ka[0] * 1000, ka[3] * 1000, ka[1] * 1000, ka[4] * 1000, ka[2] * 1000, ka[5] * 1000, kb[0] * 1000, kb[3] * 1000, kb[1] * 1000, kb[4] * 1000, kb[2] * 1000, kb[5] * 1000);
                }
            }
        return new double[] { enk, n };
    }

    // ---------------- kesişim (Parasolid boolean) ile dur arama ----------------
    static double KesisimHacim(object[] A, object[] B)
    {
        double v = 0;
        foreach (object a in A) foreach (object b in B)
            {
                double[] ka = (double[])((Body2)a).GetBodyBox(), kb = (double[])((Body2)b).GetBodyBox();
                if (!KutuYakin(ka, kb, 0)) continue;
                v += Kesisim(a, b)[0];
            }
        return v;
    }
    // Hareketi (ek dönüşüm üreten fonksiyon) 0..1 parametresiyle uygular; hedefle kesişim hacmi > esik olan ilk parametre (ikiye bölme). [s, hacim(s_lo), hacim(s_hi)]
    static double[] DurAra(object app, object compMov, string filt, Func<double, double[]> xf, double sMax, object[] hedef, double esik, int adim)
    {
        double lo = 0, hi = sMax;
        double vhi = KesisimHacim(Gecici(app, compMov, xf(hi), filt), hedef);
        if (vhi <= esik) return new double[] { double.NaN, 0, vhi };
        double vlo = KesisimHacim(Gecici(app, compMov, xf(lo), filt), hedef);
        if (vlo > esik) return new double[] { 0, vlo, vhi };
        for (int i = 0; i < adim; i++)
        {
            double m = (lo + hi) / 2;
            double v = KesisimHacim(Gecici(app, compMov, xf(m), filt), hedef);
            if (v > esik) { hi = m; vhi = v; } else { lo = m; vlo = v; }
        }
        return new double[] { (lo + hi) / 2, vlo, vhi };
    }
    public static double[] DurAciK(object app, object compMov, string filt, double ux, double uy, double uz, double px, double py, double pz, double thMax, object[] hedef, double esik, int adim)
    {
        return DurAra(app, compMov, filt, th => Don(ux, uy, uz, px, py, pz, th), thMax, hedef, esik, adim);
    }
    public static double[] DurOteleK(object app, object compMov, string filt, double dx, double dy, double dz, double sMax, object[] hedef, double esik, int adim)
    {
        return DurAra(app, compMov, filt, s => Otele(dx * s, dy * s, dz * s), sMax, hedef, esik, adim);
    }
    // Hareketli gövdelerin (ek dönüşümle) her hedef gövdeyle kesişimi: hacim > esik olanlar
    public static string KesisimListesi(object[] A, object[] B, double esik)
    {
        var sb = new StringBuilder();
        foreach (object a in A) foreach (object b in B)
            {
                double[] ka = (double[])((Body2)a).GetBodyBox(), kb = (double[])((Body2)b).GetBodyBox();
                if (!KutuYakin(ka, kb, 0)) continue;
                double[] k = Kesisim(a, b);
                if (k[0] > esik) sb.AppendFormat(Inv, "    kesişim {0} ↔ {1}: {2:0.####} mm³, kutu x {3:0.###}…{4:0.###} y {5:0.###}…{6:0.###} z {7:0.###}…{8:0.###}\n", GovdeAdi(a), GovdeAdi(b), k[0], k[1], k[4], k[2], k[5], k[3], k[6]);
            }
        return sb.Length == 0 ? "    kesişim yok\n" : sb.ToString();
    }

    // Öteleme için dur: yön (dx,dy,dz) boyunca 0..sMax, ilk temas.
    public static double[] DurOtele(object app, object compObj, string adFiltre, double dx, double dy, double dz, double sMax, object[] hedef, double tol, int adim)
    {
        double lo = 0, hi = sMax; string ad;
        object[] g = Gecici(app, compObj, Otele(dx * hi, dy * hi, dz * hi), adFiltre);
        double dhi = MinMesafe(g, hedef, 0.002, out ad)[0];
        if (dhi > tol) return new double[] { double.NaN, dhi };
        for (int i = 0; i < adim; i++)
        {
            double m = (lo + hi) / 2;
            g = Gecici(app, compObj, Otele(dx * m, dy * m, dz * m), adFiltre);
            double d = MinMesafe(g, hedef, 0.002, out ad)[0];
            if (d > tol) lo = m; else hi = m;
        }
        g = Gecici(app, compObj, Otele(dx * lo, dy * lo, dz * lo), adFiltre);
        return new double[] { lo, MinMesafe(g, hedef, 0.002, out ad)[0] };
    }
}
