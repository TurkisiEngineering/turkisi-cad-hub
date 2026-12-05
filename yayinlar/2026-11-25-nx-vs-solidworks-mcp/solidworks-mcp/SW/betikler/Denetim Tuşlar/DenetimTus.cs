using System;
using System.Collections.Generic;
using System.Globalization;
using System.Reflection;
using System.Text;

// Bağımsız denetim yardımcısı (Sağ Tuş / Sol Tuş). Salt okunur: belgeyi değiştirmez; yalnız geçici gövde kopyalarıyla çalışır.
public static class DenetimTus
{
    static CultureInfo IC = CultureInfo.InvariantCulture;
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }

    // Işın vuruşları (mm): her vuruş [t, x, y, z, nx, ny, nz], t'ye göre sıralı.
    public static List<double[]> Vurus(object doc, double x, double y, double z, double dx, double dy, double dz)
    {
        var l = new List<double[]>();
        object[] gs = C(doc, "GetBodies2", 0, true) as object[];
        if (gs == null) return l;
        var dw = new System.Runtime.InteropServices.DispatchWrapper[gs.Length];
        for (int i = 0; i < gs.Length; i++) dw[i] = new System.Runtime.InteropServices.DispatchWrapper(gs[i]);
        double L = Math.Sqrt(dx * dx + dy * dy + dz * dz); dx /= L; dy /= L; dz /= L;
        object n = doc.GetType().InvokeMember("RayIntersections", BindingFlags.InvokeMethod, null, doc,
            new object[] { dw, new double[] { x / 1000, y / 1000, z / 1000 }, new double[] { dx, dy, dz }, 1 | 4, 1e-7, 0.0 });
        double[] r = C(doc, "GetRayIntersectionsPoints") as double[];
        if (r == null) return l;
        for (int i = 0; i + 8 < r.Length; i += 9)
        {
            double px = r[i + 3] * 1000, py = r[i + 4] * 1000, pz = r[i + 5] * 1000;
            double t = (px - x) * dx + (py - y) * dy + (pz - z) * dz;
            l.Add(new double[] { t, px, py, pz, r[i + 6], r[i + 7], r[i + 8] });
        }
        l.Sort((a, b) => a[0].CompareTo(b[0]));
        return l;
    }

    public static string VurusMetni(object doc, double x, double y, double z, double dx, double dy, double dz)
    {
        try
        {
            var l = Vurus(doc, x, y, z, dx, dy, dz);
            var sb = new StringBuilder(); sb.Append(l.Count + ": ");
            foreach (var v in l) sb.AppendFormat(IC, "({0:0.####},{1:0.####},{2:0.####}) n({3:0.###},{4:0.###},{5:0.###}) | ", v[1], v[2], v[3], v[4], v[5], v[6]);
            return sb.ToString();
        }
        catch (Exception ex) { return "ISIN HATA " + (ex.InnerException != null ? ex.InnerException.Message : ex.Message); }
    }

    // Normal doğrultusunda et: (x,z) düşeyinde yukarıdan ilk vuruşun yüz normalinin tersi boyunca ilk iki vuruş arası (mm).
    public static string NormalEt(object doc, double x, double z)
    {
        try
        {
            var l = Vurus(doc, x, 80, z, 0, -1, 0);
            if (l.Count == 0) return "vuruş yok";
            double[] p = l[0];
            double nx = p[4], ny = p[5], nz = p[6];
            if (ny < 0) { nx = -nx; ny = -ny; nz = -nz; }
            double sx = p[1] + nx * 0.5, sy = p[2] + ny * 0.5, sz = p[3] + nz * 0.5;
            var m = Vurus(doc, sx, sy, sz, -nx, -ny, -nz);
            var sb = new StringBuilder();
            sb.AppendFormat(IC, "ust=({0:0.###},{1:0.###},{2:0.###}) n=({3:0.###},{4:0.###},{5:0.###}) dusey vurus:", p[1], p[2], p[3], nx, ny, nz);
            foreach (var v in l) sb.AppendFormat(IC, " {0:0.###}", v[2]);
            if (m.Count >= 2) sb.AppendFormat(IC, " | NORMAL ET = {0:0.####}", m[1][0] - m[0][0]);
            else sb.Append(" | normal ışını " + m.Count + " vuruş");
            return sb.ToString();
        }
        catch (Exception ex) { return "HATA " + (ex.InnerException != null ? ex.InnerException.Message : ex.Message); }
    }

    static double Hacim(object body)
    {
        double[] mp = C(body, "GetMassProperties", 1.0) as double[];
        return mp == null ? double.NaN : mp[3] * 1e9;
    }

    // İki belgenin katı gövdeleri arasındaki kesişim hacmi (geçici kopyalarla, Body2.Operations2 SWBODYINTERSECT = 15901).
    public static string Kesisim(object docA, object docB)
    {
        var sb = new StringBuilder();
        object[] ga = C(docA, "GetBodies2", 0, true) as object[];
        object[] gb = C(docB, "GetBodies2", 0, true) as object[];
        if (ga == null || gb == null) return "gövde yok\n";
        double toplam = 0;
        foreach (object a in ga)
            foreach (object b in gb)
            {
                string ad = G(a, "Name") + " ∩ " + G(b, "Name");
                try
                {
                    object ca = C(a, "Copy"); object cb = C(b, "Copy");
                    object[] args = { 15901, cb, 0 };
                    var pm = new ParameterModifier(3); pm[2] = true;
                    object r = ca.GetType().InvokeMember("Operations2", BindingFlags.InvokeMethod, null, ca, args, new[] { pm }, null, null);
                    object[] sonuc = r as object[];
                    double v = 0; int adet = 0;
                    if (sonuc != null) foreach (object s in sonuc) if (s != null) { v += Hacim(s); adet++; }
                    toplam += v;
                    sb.AppendFormat(IC, "  {0}: hata {1}, parça {2}, hacim {3:0.######} mm3\n", ad, args[2], adet, v);
                }
                catch (Exception ex) { sb.AppendFormat("  {0}: HATA {1}\n", ad, ex.InnerException != null ? ex.InnerException.Message : ex.Message); }
            }
        sb.AppendFormat(IC, "  TOPLAM kesişim {0:0.######} mm3\n", toplam);
        return sb.ToString();
    }

    // Gövde adları ve kutuları (GetBodyBox, mm) + kopya hacmi.
    public static string GovdeKutulari(object doc)
    {
        var sb = new StringBuilder();
        object[] gs = C(doc, "GetBodies2", 0, true) as object[];
        if (gs == null) return "gövde yok\n";
        foreach (object b in gs)
        {
            double[] k = C(b, "GetBodyBox") as double[];
            sb.AppendFormat(IC, "  '{0}': x {1:0.###}…{2:0.###} y {3:0.###}…{4:0.###} z {5:0.###}…{6:0.###} hacim {7:0.###}\n",
                G(b, "Name"), k[0] * 1000, k[3] * 1000, k[1] * 1000, k[4] * 1000, k[2] * 1000, k[5] * 1000, Hacim(C(b, "Copy")));
        }
        return sb.ToString();
    }
}
