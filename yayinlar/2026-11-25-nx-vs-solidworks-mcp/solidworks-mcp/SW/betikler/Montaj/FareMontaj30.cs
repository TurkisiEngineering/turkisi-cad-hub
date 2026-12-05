using System;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;
using System.Globalization;

// DIY oyuncu faresi montajı (30) yardımcıları. Uzunluklar metre. Benzersiz tip adı: FareMontaj30.
public static class FareMontaj30
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void S(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new object[] { v }); }
    static string H(Exception ex) { return ex.InnerException != null ? ex.InnerException.Message : ex.Message; }
    static readonly CultureInfo Inv = CultureInfo.InvariantCulture;

    // Belgeyi ActivateDoc2(ad, sessiz, ref hata) ile etkinleştirir; "" = tamam.
    public static string Etkinlestir(object app, object doc)
    {
        string ad = (string)C(doc, "GetTitle");
        object[] a = { ad, true, 0 };
        var pm = new ParameterModifier(3); pm[2] = true;
        try { app.GetType().InvokeMember("ActivateDoc2", BindingFlags.InvokeMethod, null, app, a, new[] { pm }, null, null); }
        catch (Exception ex) { return "ActivateDoc2 HATA " + H(ex); }
        object ad2 = G(app, "ActiveDoc");
        string t = ad2 == null ? "(yok)" : (string)C(ad2, "GetTitle");
        return t == ad ? "" : "etkin belge " + t + " (beklenen " + ad + ")";
    }

    // AddComponents3(yollar, 16*n dönüşüm, koordinat sistemi adları ''). Dönen bileşen dizisi (null olabilir).
    public static object[] Ekle3(object asm, string[] yollar, double[] donusumler)
    {
        string[] ks = new string[yollar.Length];
        for (int i = 0; i < ks.Length; i++) ks[i] = "";
        object r = C(asm, "AddComponents3", yollar, donusumler, ks);
        return r as object[];
    }

    // Bileşenin silindirik yüzü: yarıçap r, eksen (ax,ay,az)'ye paralel, eksen (px,py,pz) noktasından geçer (PARÇA koordinatı);
    // govde boş değilse yalnız o adlı gövde; yüz kutusu merkezinin x'i [xmin, xmax] içinde. Eşleşme sayısı 'adet'e yazılır, ilki döner.
    public static object Silindir(object comp, string govde, double r, double ax, double ay, double az, double px, double py, double pz,
                                  double xmin, double xmax, out int adet)
    {
        adet = 0; object ilk = null;
        double an = Math.Sqrt(ax * ax + ay * ay + az * az); ax /= an; ay /= an; az /= an;
        object bodies = C(comp, "GetBodies2", 0);
        if (bodies == null) return null;
        foreach (object b in (object[])bodies)
        {
            if (!string.IsNullOrEmpty(govde) && (string)G(b, "Name") != govde) continue;
            foreach (object f in (object[])C(b, "GetFaces"))
            {
                object s = C(f, "GetSurface");
                if (!(bool)C(s, "IsCylinder")) continue;
                double[] p = (double[])G(s, "CylinderParams");
                if (Math.Abs(p[6] - r) > 1e-7) continue;
                double cx = p[4] * az - p[5] * ay, cy = p[5] * ax - p[3] * az, cz = p[3] * ay - p[4] * ax;
                if (Math.Sqrt(cx * cx + cy * cy + cz * cz) > 1e-6) continue;
                double dx = px - p[0], dy = py - p[1], dz = pz - p[2];
                double t = dx * ax + dy * ay + dz * az;
                double ex = dx - t * ax, ey = dy - t * ay, ez = dz - t * az;
                if (Math.Sqrt(ex * ex + ey * ey + ez * ez) > 1e-6) continue;
                double[] bx = (double[])C(f, "GetBox");
                double mx = (bx[0] + bx[3]) / 2;
                if (mx < xmin || mx > xmax) continue;
                adet++; if (ilk == null) ilk = f;
            }
        }
        return ilk;
    }

    // Montaj Mates klasöründeki mate'ler: ad, tip, GetErrorCode2.
    public static string MateListesi(object asm)
    {
        var sb = new StringBuilder();
        object f = C(asm, "FirstFeature");
        while (f != null)
        {
            if ((string)C(f, "GetTypeName2") == "MateGroup")
            {
                object sf = C(f, "GetFirstSubFeature");
                while (sf != null)
                {
                    object[] a = { false };
                    var pm = new ParameterModifier(1); pm[0] = true;
                    object kod = sf.GetType().InvokeMember("GetErrorCode2", BindingFlags.InvokeMethod, null, sf, a, new[] { pm }, null, null);
                    sb.AppendFormat("  {0} [{1}] hata {2} uyarı {3}\n", G(sf, "Name"), C(sf, "GetTypeName2"), kod, a[0]);
                    sf = C(sf, "GetNextSubFeature");
                }
            }
            f = C(f, "GetNextFeature");
        }
        return sb.ToString();
    }

    // Mate unsurunu adıyla bulur (Mates klasörü içinde).
    public static object MateBul(object asm, string ad)
    {
        object f = C(asm, "FirstFeature");
        while (f != null)
        {
            if ((string)C(f, "GetTypeName2") == "MateGroup")
            {
                object sf = C(f, "GetFirstSubFeature");
                while (sf != null) { if ((string)G(sf, "Name") == ad) return sf; sf = C(sf, "GetNextSubFeature"); }
            }
            f = C(f, "GetNextFeature");
        }
        return null;
    }

    static double[] Xf(object comp) { return (double[])G(G(comp, "Transform2"), "ArrayData"); }

    // Bileşenin montaj koordinatında kesin kutusu (gövde GetExtremePoint, dönüşüm uygulanır). [xmin,ymin,zmin,xmax,ymax,zmax] m.
    public static double[] BilesenKutu(object comp)
    {
        double[] a = Xf(comp);
        double[] k = { 1e9, 1e9, 1e9, -1e9, -1e9, -1e9 };
        object bodies = C(comp, "GetBodies2", 0);
        if (bodies == null) return null;
        double[][] yon = { new[] { 1.0, 0, 0 }, new[] { -1.0, 0, 0 }, new[] { 0, 1.0, 0 }, new[] { 0, -1.0, 0 }, new[] { 0, 0, 1.0 }, new[] { 0, 0, -1.0 } };
        foreach (object b in (object[])bodies)
            foreach (double[] d in yon)
            {
                // montaj yönü d → parça yönü R^T d (satır düzeni: parça X ekseninin montajdaki yönü a[0..2])
                double qx = a[0] * d[0] + a[1] * d[1] + a[2] * d[2];
                double qy = a[3] * d[0] + a[4] * d[1] + a[5] * d[2];
                double qz = a[6] * d[0] + a[7] * d[1] + a[8] * d[2];
                object[] arg = { qx, qy, qz, 0.0, 0.0, 0.0 };
                var pm = new ParameterModifier(6); pm[3] = true; pm[4] = true; pm[5] = true;
                object r = b.GetType().InvokeMember("GetExtremePoint", BindingFlags.InvokeMethod, null, b, arg, new[] { pm }, null, null);
                if (r is bool && !(bool)r) continue;
                double x = Convert.ToDouble(arg[3]), y = Convert.ToDouble(arg[4]), z = Convert.ToDouble(arg[5]);
                double[] m = { x * a[0] + y * a[3] + z * a[6] + a[9], x * a[1] + y * a[4] + z * a[7] + a[10], x * a[2] + y * a[5] + z * a[8] + a[11] };
                for (int i = 0; i < 3; i++) { if (m[i] < k[i]) k[i] = m[i]; if (m[i] > k[3 + i]) k[3 + i] = m[i]; }
            }
        return k;
    }

    // Girişim denetimi. cokGovde = çok gövdeli parça içi girişimleri de dahil et. Dönen metin: sayı + her girişim (bileşenler, hacim mm³, kutu).
    public static string Girisim(object asm, bool cokGovde) { return Girisim(asm, cokGovde, false); }
    public static string Girisim(object asm, bool cokGovde, bool cakisik)
    {
        var sb = new StringBuilder();
        object idm = G(asm, "InterferenceDetectionManager");
        if (idm == null) return "GİRİŞİM HATA: InterferenceDetectionManager null";
        try
        {
            try { S(idm, "TreatCoincidenceAsInterference", cakisik); } catch (Exception ex) { sb.AppendLine("  (TreatCoincidenceAsInterference yazılamadı: " + H(ex) + ")"); }
            try { S(idm, "TreatSubAssembliesAsComponents", false); } catch { }
            try { S(idm, "IncludeMultibodyPartInterferences", cokGovde); } catch (Exception ex) { sb.AppendLine("  (IncludeMultibodyPartInterferences yazılamadı: " + H(ex) + ")"); }
            try { S(idm, "IgnoreHiddenBodies", true); } catch { }
            try { sb.AppendLine("  ayarlar: çakışık=" + G(idm, "TreatCoincidenceAsInterference") + " çok gövde=" + G(idm, "IncludeMultibodyPartInterferences")); } catch { }
            int n = -1;
            try { n = Convert.ToInt32(C(idm, "GetInterferenceCount")); } catch (Exception ex) { sb.AppendLine("  GetInterferenceCount HATA " + H(ex)); }
            object arr = C(idm, "GetInterferences");
            object[] liste = arr as object[];
            sb.Insert(0, "GİRİŞİM: sayı " + n + ", liste " + (liste == null ? "null" : liste.Length.ToString()) + "\n");
            if (liste != null)
            {
                int i = 0;
                foreach (object it in liste)
                {
                    i++;
                    var ad = new List<string>();
                    try { foreach (object c in (object[])G(it, "Components")) ad.Add((string)G(c, "Name2")); } catch (Exception ex) { ad.Add("(bileşen okunamadı: " + H(ex) + ")"); }
                    double v = double.NaN; try { v = Convert.ToDouble(G(it, "Volume")) * 1e9; } catch { }
                    string olasi = ""; try { olasi = " olası=" + G(it, "IsPossibleInterference"); } catch { }
                    string kutu = "";
                    try
                    {
                        object gb = C(it, "GetInterferenceBody");
                        if (gb != null) { double[] bb = (double[])C(gb, "GetBodyBox"); kutu = string.Format(Inv, " kutu x {0:0.###}…{1:0.###}, y {2:0.###}…{3:0.###}, z {4:0.###}…{5:0.###}", bb[0] * 1000, bb[3] * 1000, bb[1] * 1000, bb[4] * 1000, bb[2] * 1000, bb[5] * 1000); }
                    }
                    catch (Exception ex) { kutu = " (kutu yok: " + H(ex) + ")"; }
                    sb.AppendLine(string.Format(Inv, "  #{0}: {1} | hacim {2:0.###} mm³{3}{4}", i, string.Join(" ↔ ", ad.ToArray()), v, olasi, kutu));
                }
            }
        }
        catch (Exception ex) { sb.AppendLine("GİRİŞİM HATA: " + H(ex)); }
        finally { try { C(idm, "Done"); } catch { } }
        return sb.ToString();
    }
}
