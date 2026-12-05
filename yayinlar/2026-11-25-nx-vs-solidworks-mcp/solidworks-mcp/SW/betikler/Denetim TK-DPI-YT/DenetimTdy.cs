using System;
using System.Collections.Generic;
using System.Reflection;
using System.Text;

// Bağımsız denetim yardımcısı (Tekerlek / DPI Tuşu / Yan Tuş; DenetimAkYt kopyası + ışın ölçümü). Salt okunur: belgeyi değiştirmez.
public static class DenetimTdy
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static string F(double v) { return (v * 1000).ToString("0.####", System.Globalization.CultureInfo.InvariantCulture); }
    static string Fr(double v) { return v.ToString("0.#####", System.Globalization.CultureInfo.InvariantCulture); }
    static string Dz(object o, bool mm)
    {
        double[] a = o as double[]; if (a == null) return "?";
        var l = new List<string>(); foreach (double v in a) l.Add(mm ? F(v) : Fr(v)); return string.Join(",", l.ToArray());
    }

    // Her katı gövdenin her yüzü: tip, parametreler (mm), alan (mm²), kutu (mm).
    public static string Yuzler(object doc)
    {
        var sb = new StringBuilder();
        object[] gs = C(doc, "GetBodies2", 0, true) as object[];
        if (gs == null) return "GOVDE YOK\n";
        int gi = 0;
        foreach (object b in gs)
        {
            object[] fs = C(b, "GetFaces") as object[];
            sb.AppendFormat("GOVDE {0} '{1}' yuz {2}\n", gi, G(b, "Name"), fs == null ? 0 : fs.Length);
            if (fs == null) continue;
            int fi = 0;
            foreach (object f in fs)
            {
                object s = C(f, "GetSurface");
                int id = Convert.ToInt32(C(s, "Identity"));
                double alan = Convert.ToDouble(C(f, "GetArea")) * 1e6;
                string kutu = Dz(C(f, "GetBox"), true);
                string p = "";
                double[] pr;
                switch (id)
                {
                    case 4001:
                        pr = G(s, "PlaneParams") as double[];
                        // normal (3) + kök nokta (3, m)
                        p = string.Format("n=({0},{1},{2}) p=({3},{4},{5})", Fr(pr[0]), Fr(pr[1]), Fr(pr[2]), F(pr[3]), F(pr[4]), F(pr[5]));
                        double[] nf = G(f, "Normal") as double[];
                        if (nf != null) p += string.Format(" yuzNormal=({0},{1},{2})", Fr(nf[0]), Fr(nf[1]), Fr(nf[2]));
                        break;
                    case 4002:
                        pr = G(s, "CylinderParams") as double[];
                        p = string.Format("o=({0},{1},{2}) eks=({3},{4},{5}) R={6}", F(pr[0]), F(pr[1]), F(pr[2]), Fr(pr[3]), Fr(pr[4]), Fr(pr[5]), F(pr[6]));
                        break;
                    case 4003:
                        pr = G(s, "ConeParams") as double[];
                        p = string.Format("o=({0},{1},{2}) eks=({3},{4},{5}) R={6} yariAci={7}", F(pr[0]), F(pr[1]), F(pr[2]), Fr(pr[3]), Fr(pr[4]), Fr(pr[5]), F(pr[6]), Fr(pr[7] * 180 / Math.PI));
                        break;
                    case 4005:
                        pr = G(s, "TorusParams") as double[];
                        p = string.Format("o=({0},{1},{2}) eks=({3},{4},{5}) Rb={6} rk={7}", F(pr[0]), F(pr[1]), F(pr[2]), Fr(pr[3]), Fr(pr[4]), Fr(pr[5]), F(pr[6]), F(pr[7]));
                        break;
                }
                int dongu = 0; try { dongu = Convert.ToInt32(C(f, "GetLoopCount")); } catch { }
                int kenar = 0; try { kenar = Convert.ToInt32(C(f, "GetEdgeCount")); } catch { }
                sb.AppendFormat("Y{0} tip={1} alan={2} kutu=[{3}] dongu={4} kenar={5} {6}\n", fi, id, alan.ToString("0.###", System.Globalization.CultureInfo.InvariantCulture), kutu, dongu, kenar, p);
                fi++;
            }
            gi++;
        }
        return sb.ToString();
    }

    static string TaslakDurum(object f)
    {
        try { object sk = C(f, "GetSpecificFeature2"); return C(sk, "GetConstrainedStatus").ToString(); } catch { return "?"; }
    }
    static string Olculer(object f)
    {
        var l = new List<string>();
        try
        {
            object dd = C(f, "GetFirstDisplayDimension");
            while (dd != null)
            {
                object dim = C(dd, "GetDimension2", 0);
                double v = Convert.ToDouble(G(dim, "SystemValue"));
                string fn = (string)G(dim, "FullName");
                int tip = 0; try { tip = Convert.ToInt32(C(dim, "GetType")); } catch { }
                // açısal ölçü radyan döner: değer < 7 ve adı Aci içeriyorsa derece göster
                bool aci = false; try { aci = Convert.ToInt32(C(dd, "GetType")) == 1 || Convert.ToInt32(C(dd, "Type2")) == 1; } catch { }
                string dv = fn.ToLower().Contains("aci") || fn.Contains("Açı") ? Fr(v * 180 / Math.PI) + "°" : F(v);
                l.Add(fn + "=" + dv);
                dd = C(f, "GetNextDisplayDimension", dd);
            }
        }
        catch (Exception ex) { l.Add("olcu hatası " + ex.Message); }
        return string.Join("; ", l.ToArray());
    }
    static string Hata(object f)
    {
        try
        {
            object[] a = { false };
            var pm = new ParameterModifier(1); pm[0] = true;
            object r = f.GetType().InvokeMember("GetErrorCode2", BindingFlags.InvokeMethod, null, f, a, new[] { pm }, null, null);
            return "hata " + r + " uyarı " + a[0];
        }
        catch (Exception ex) { return "hata ?" + ex.Message; }
    }

    // Bütün ağaç (üst düzey + alt unsurlar): ad, tip, hata, gizlilik, bastırılma, taslak durumu, ölçüler.
    public static string Agac(object doc)
    {
        var sb = new StringBuilder();
        object f = C(doc, "FirstFeature");
        int i = 0;
        while (f != null)
        {
            string tn = (string)C(f, "GetTypeName2");
            string ad = (string)G(f, "Name");
            string ek = "";
            if (tn == "ProfileFeature" || tn == "3DProfileFeature") ek += " taslakDurum=" + TaslakDurum(f);
            if (tn == "RefPlane" || tn == "RefAxis") { try { ek += " Visible=" + G(f, "Visible"); } catch { } }
            bool[] bs = null; try { object sup = C(f, "IsSuppressed2", 1, null); bs = sup as bool[]; } catch { }
            if (bs != null && bs.Length > 0 && bs[0]) ek += " BASTIRILMIŞ";
            string o = Olculer(f);
            sb.AppendFormat("{0}. {1} [{2}] {3}{4}{5}\n", i, ad, tn, Hata(f), ek, o.Length > 0 ? " | " + o : "");
            object sub = null; try { sub = C(f, "GetFirstSubFeature"); } catch { }
            while (sub != null)
            {
                string st = (string)C(sub, "GetTypeName2");
                string sek = (st == "ProfileFeature" || st == "3DProfileFeature") ? " taslakDurum=" + TaslakDurum(sub) : "";
                string so = Olculer(sub);
                sb.AppendFormat("    - {0} [{1}] {2}{3}{4}\n", G(sub, "Name"), st, Hata(sub), sek, so.Length > 0 ? " | " + so : "");
                sub = C(sub, "GetNextSubFeature");
            }
            f = C(f, "GetNextFeature");
            i++;
        }
        return sb.ToString();
    }

    public static string Denklemler(object doc)
    {
        var sb = new StringBuilder();
        try
        {
            object em = C(doc, "GetEquationMgr");
            int n = Convert.ToInt32(G(em, "GetCount"));
            for (int i = 0; i < n; i++)
            {
                string e = (string)C(em, "Equation", i);
                double v = 0; try { v = Convert.ToDouble(C(em, "Value", i)); } catch { }
                sb.AppendFormat("  {0}: {1}  => {2}\n", i, e, Fr(v));
            }
            try { sb.AppendFormat("  Status={0}\n", G(em, "Status")); } catch { }
        }
        catch (Exception ex) { sb.Append("denklem okunamadı: " + ex.Message + "\n"); }
        return sb.ToString();
    }

    public static string GovdeDenetim(object doc)
    {
        var sb = new StringBuilder();
        object[] gs = C(doc, "GetBodies2", 0, false) as object[];
        sb.AppendFormat("katı gövde (gizli dahil) {0}\n", gs == null ? 0 : gs.Length);
        object[] ys = C(doc, "GetBodies2", 1, false) as object[];
        sb.AppendFormat("yüzey gövde {0}\n", ys == null ? 0 : ys.Length);
        if (gs != null)
            foreach (object b in gs)
            {
                string chk = "?"; try { chk = C(b, "Check").ToString(); } catch (Exception ex) { chk = "hata " + ex.Message; }
                string chk3 = "?";
                try { object r = C(b, "Check3"); object[] arr = r as object[]; chk3 = arr == null ? "null (hata yok)" : arr.Length + " kusur"; } catch (Exception ex) { chk3 = "hata " + ex.Message; }
                string kat = "?"; try { kat = C(b, "GetType").ToString(); } catch { }
                sb.AppendFormat("  '{0}' Check={1} Check3={2} GovdeTipi={3}\n", G(b, "Name"), chk, chk3, kat);
            }
        return sb.ToString();
    }

    // Işın ölçümü (mm girdi/çıktı): katı gövdelerle ModelDoc2.RayIntersections. Dönüş: her vuruş "t=... (x,y,z) tip=.. n=(..)" ışın boyunca sıralı.
    public static string Isin(object doc, double x, double y, double z, double dx, double dy, double dz)
    {
        try
        {
            object[] gs = C(doc, "GetBodies2", 0, true) as object[];
            if (gs == null) return "GOVDE YOK";
            var dw = new System.Runtime.InteropServices.DispatchWrapper[gs.Length];
            for (int i = 0; i < gs.Length; i++) dw[i] = new System.Runtime.InteropServices.DispatchWrapper(gs[i]);
            double L = Math.Sqrt(dx * dx + dy * dy + dz * dz); dx /= L; dy /= L; dz /= L;
            double[] bp = { x / 1000, y / 1000, z / 1000 };
            double[] vv = { dx, dy, dz };
            object n = doc.GetType().InvokeMember("RayIntersections", BindingFlags.InvokeMethod, null, doc, new object[] { dw, bp, vv, 1 | 4, 1e-7, 0.0 });
            int cnt = Convert.ToInt32(n);
            double[] r = C(doc, "GetRayIntersectionsPoints") as double[];
            if (r == null) return "vuruş " + cnt + " nokta null";
            var l = new List<KeyValuePair<double, string>>();
            for (int i = 0; i + 8 < r.Length; i += 9)
            {
                double px = r[i + 3] * 1000, py = r[i + 4] * 1000, pz = r[i + 5] * 1000;
                double t = (px - x) * dx + (py - y) * dy + (pz - z) * dz;
                l.Add(new KeyValuePair<double, string>(t, string.Format(System.Globalization.CultureInfo.InvariantCulture,
                    "t={0:0.####} ({1:0.####},{2:0.####},{3:0.####}) tip={4} n=({5:0.###},{6:0.###},{7:0.###})", t, px, py, pz, r[i + 2], r[i + 6], r[i + 7], r[i + 8])));
            }
            l.Sort((a, b) => a.Key.CompareTo(b.Key));
            var sb = new StringBuilder(); sb.Append("vuruş " + cnt + ": ");
            foreach (var kv in l) sb.Append(kv.Value + " | ");
            return sb.ToString();
        }
        catch (Exception ex) { return "ISIN HATA " + (ex.InnerException != null ? ex.InnerException.Message : ex.Message); }
    }
}
