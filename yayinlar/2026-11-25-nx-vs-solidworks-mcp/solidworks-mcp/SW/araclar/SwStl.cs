// Parça 01 ajanından alındı (2026-11-21). SolidWorks STL dışa aktarma dosya yazmadığında karşılaştırma ağı üretmek ve yüz tiplerini saymak için.
// Kullanım (PowerShell): Add-Type -Path '...\04_araclar\SwStl.cs'; [SwStl]::FaceTessToStl($doc, 'cikti.stl'); [SwStl]::FaceStats($doc)
// Not: GetTessTriangles ekran üçgenlemesidir; eğri yüzlerde kaba olabilir. Önce SolidWorks STL dışa aktarmayı (tercih 71=true) dene.
using System;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Collections.Generic;

public static class SwStl
{
    static object Call(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object Get(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void Set(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new object[] { v }); }
    static readonly object NoData = new DispatchWrapper(null);

    // Fallback: per-face GetTessTriangles (display tessellation).
    public static string FaceTessToStl(object doc, string path)
    {
        var sb = new System.Text.StringBuilder("solid m\n"); int n = 0;
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object f in (object[])Call(body, "GetFaces"))
            {
                float[] t = (float[])Call(f, "GetTessTriangles", true);
                if (t == null) continue;
                for (int i = 0; i + 8 < t.Length; i += 9)
                {
                    sb.Append("facet normal 0 0 0\nouter loop\n");
                    for (int k = 0; k < 3; k++) sb.AppendFormat(System.Globalization.CultureInfo.InvariantCulture, "vertex {0:R} {1:R} {2:R}\n", t[i + 3 * k] * 1000.0, t[i + 3 * k + 1] * 1000.0, t[i + 3 * k + 2] * 1000.0);
                    sb.Append("endloop\nendfacet\n"); n++;
                }
            }
        sb.Append("endsolid m\n");
        System.IO.File.WriteAllText(path, sb.ToString());
        return "triangles=" + n;
    }

    public static string FaceStats(object doc)
    {
        var d = new Dictionary<string, int>(); int tot = 0;
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object f in (object[])Call(body, "GetFaces"))
            {
                object s = Call(f, "GetSurface");
                string t = (bool)Call(s, "IsPlane") ? "duzlem" : (bool)Call(s, "IsCylinder") ? "silindir" : (bool)Call(s, "IsCone") ? "koni" :
                           (bool)Call(s, "IsSphere") ? "kure" : (bool)Call(s, "IsTorus") ? "torus" : "diger(" + Call(s, "Identity") + ")";
                if (!d.ContainsKey(t)) d[t] = 0; d[t]++; tot++;
            }
        var sb = new System.Text.StringBuilder("toplam=" + tot);
        foreach (var kv in d) sb.Append(" " + kv.Key + "=" + kv.Value);
        sb.Append(" govde=" + ((object[])Call(doc, "GetBodies2", 0, true)).Length);
        return sb.ToString();
    }

    // ===== 2026-11-23 eklenenler (SW API sınaması, DisaAktarma; kanıt: 13 - SW API Sınama\DisaAktarma\rapor.md). Mevcut fonksiyonlar değişmedi. =====
    // (Bu blok kendi küçük yardımcılarını kullanır; yukarıdaki Call/Get/Set'e dokunmaz.)
    static string Hata(Exception ex) { return ex.InnerException != null ? ex.InnerException.Message : ex.Message; }

    // Belgeyi ActivateDoc2(ad, sessiz, ref hata) ile etkinleştirir; etkin belgenin başlığı ada eşitse "" döner, değilse hata metni.
    // STL dışa aktarma ETKİN belgeyi yazar (2026-11-23: Kutu etkinken Parça1 nesnesinden SaveAs → STL'de Kutu'nun 12 üçgeni vardı);
    // STEP belge nesnesini yazdı (aynı denemede Parça1). İkisinde de önce etkinleştir.
    static string Etkinlestir(object app, object doc)
    {
        string ad = (string)Call(doc, "GetTitle");
        object[] a = { ad, true, 0 };
        var pm = new ParameterModifier(3); pm[2] = true;
        try { app.GetType().InvokeMember("ActivateDoc2", BindingFlags.InvokeMethod, null, app, a, new[] { pm }, null, null); }
        catch (Exception ex) { return "ActivateDoc2 HATA " + Hata(ex); }
        object ad2 = Get(app, "ActiveDoc");
        string t = ad2 == null ? "(yok)" : (string)Call(ad2, "GetTitle");
        return t == ad ? "" : "etkin belge " + t + " (beklenen " + ad + ")";
    }

    // Extension.SaveAs(yol, 0, 1, null, out hata, out uyarı). Dönen: "ok=.. err=.. warn=..".
    static string ExtSaveAs(object doc, string path)
    {
        object ext = Get(doc, "Extension");
        object[] a = { path, 0, 1, new DispatchWrapper(null), 0, 0 };
        var pm = new ParameterModifier(6); pm[4] = true; pm[5] = true;
        object r = ext.GetType().InvokeMember("SaveAs", BindingFlags.InvokeMethod, null, ext, a, new[] { pm }, null, null);
        return "ok=" + r + " err=" + a[4] + " warn=" + a[5];
    }

    // STL dışa aktarma, sapma ve açı kontrollü (2026-11-23, DA_Parca1'de doğrulandı: en büyük kiriş sapması = sapma; 2e-5 m → 0,0200 mm,
    // 1e-6 m → 0,0010 mm). sapmaM metre, aciRad radyan (en çok 0,5236 = 30°; büyüğü kırpılır). Kalite 3 (özel) yazılır: kalite 1/2 yazmak
    // sapma/açıyı kendi ön ayarına çeker (kaba 30°, ince 10°), sapma/açı yazmak kaliteyi 3'e çevirir. Ötelemesiz (71 = true), ikili,
    // bilgi/önizleme penceresi kapalı. ksAdi boş değilse çıktı o koordinat sisteminde yazılır (belge düzeyi tercih 16
    // swFileSaveAsCoordinateSystem; 134 swExportOutputCoordinateSystem etkisiz). Tercihler finally'de geri yazılır.
    // Dönen: "STL TAMAM: ucgen=.. boyut=.. ..." ya da "STL HATA: ...". Dosya yazılmadıysa (bilinen belirti) HATA döner.
    public static string SaveStl(object app, object doc, string path, double sapmaM, double aciRad, string ksAdi)
    {
        object ext = Get(doc, "Extension");
        bool t71 = false, t70 = false, t191 = false, t69 = false; int q = 0; double d2 = 0, d3 = 0; string k16 = null;
        bool okundu = false;
        try
        {
            string e = Etkinlestir(app, doc);
            if (e != "") return "STL HATA: " + e;
            Call(doc, "ClearSelection2", true);
            t71 = (bool)Call(app, "GetUserPreferenceToggle", 71); t70 = (bool)Call(app, "GetUserPreferenceToggle", 70);
            t191 = (bool)Call(app, "GetUserPreferenceToggle", 191); t69 = (bool)Call(app, "GetUserPreferenceToggle", 69);
            q = Convert.ToInt32(Call(app, "GetUserPreferenceIntegerValue", 78));
            d2 = Convert.ToDouble(Call(app, "GetUserPreferenceDoubleValue", 2)); d3 = Convert.ToDouble(Call(app, "GetUserPreferenceDoubleValue", 3));
            k16 = (string)Call(ext, "GetUserPreferenceString", 16, 0);
            okundu = true;
            Call(app, "SetUserPreferenceToggle", 71, true); Call(app, "SetUserPreferenceToggle", 70, false);
            Call(app, "SetUserPreferenceToggle", 191, false); Call(app, "SetUserPreferenceToggle", 69, true);
            Call(app, "SetUserPreferenceDoubleValue", 2, sapmaM); Call(app, "SetUserPreferenceDoubleValue", 3, aciRad);
            Call(app, "SetUserPreferenceIntegerValue", 78, 3);
            string ks = string.IsNullOrEmpty(ksAdi) ? "" : ksAdi;
            Call(ext, "SetUserPreferenceString", 16, 0, ks);
            string ksOku = (string)Call(ext, "GetUserPreferenceString", 16, 0);
            if (ksOku != ks) return "STL HATA: koordinat sistemi tercihi yazılamadı ('" + ks + "' istendi, '" + ksOku + "' okundu; KS adı doğru mu?)";
            double dOku = Convert.ToDouble(Call(app, "GetUserPreferenceDoubleValue", 2)), aOku = Convert.ToDouble(Call(app, "GetUserPreferenceDoubleValue", 3));
            if (System.IO.File.Exists(path)) System.IO.File.Delete(path);
            string r = ExtSaveAs(doc, path);
            if (!System.IO.File.Exists(path)) return "STL HATA: dosya yazılmadı (" + r + ")";
            long boy = new System.IO.FileInfo(path).Length;
            long n = -1;
            if (boy >= 84)
            {
                byte[] bas = new byte[84];
                using (var fs = System.IO.File.OpenRead(path)) fs.Read(bas, 0, 84);
                long m = BitConverter.ToUInt32(bas, 80);
                if (84 + 50 * m == boy) n = m;
            }
            return string.Format(System.Globalization.CultureInfo.InvariantCulture,
                "STL TAMAM: ucgen={0} boyut={1} ({2}); sapma okunan={3:G4} m, açı={4:G4} rad; KS='{5}'", n, boy, r, dOku, aOku, ks);
        }
        catch (Exception ex) { return "STL HATA: " + Hata(ex); }
        finally
        {
            if (okundu)
            {
                try
                {
                    Call(app, "SetUserPreferenceToggle", 71, t71); Call(app, "SetUserPreferenceToggle", 70, t70);
                    Call(app, "SetUserPreferenceToggle", 191, t191); Call(app, "SetUserPreferenceToggle", 69, t69);
                    Call(app, "SetUserPreferenceDoubleValue", 2, d2); Call(app, "SetUserPreferenceDoubleValue", 3, d3);
                    Call(app, "SetUserPreferenceIntegerValue", 78, q);
                    Call(ext, "SetUserPreferenceString", 16, 0, k16 ?? "");
                }
                catch { }
            }
        }
    }

    // STEP dışa aktarma (2026-11-23): Extension.SaveAs(yol, 0, 1) — doc.SaveAs3(yol, 2/0, 1), Extension.SaveAs3(yol, 2/0, 1) ile aynı
    // geometriyi verdi (sürüm parametresi STEP'te etkisiz). AP sürümü tercih 75'ten (203/214). Periyodik yüz bölme (396) kapalı yazılır.
    // ksAdi boş değilse çıktı o koordinat sisteminde (belge tercihi 16; iki Gövde Taşı unsuruyla taşınmış gövdenin STEP'iyle aynı geometri:
    // köşe farkı 0, yüzey örnekleri 0). Tercihler finally'de geri yazılır. Dönen: "STEP TAMAM: kati=.. yuz=.. ..." ya da "STEP HATA: ...".
    public static string SaveStep(object app, object doc, string path, string ksAdi)
    {
        object ext = Get(doc, "Extension");
        bool t396 = true; string k16 = null; bool okundu = false;
        try
        {
            string e = Etkinlestir(app, doc);
            if (e != "") return "STEP HATA: " + e;
            Call(doc, "ClearSelection2", true);
            t396 = (bool)Call(app, "GetUserPreferenceToggle", 396);
            k16 = (string)Call(ext, "GetUserPreferenceString", 16, 0);
            okundu = true;
            Call(app, "SetUserPreferenceToggle", 396, false);
            string ks = string.IsNullOrEmpty(ksAdi) ? "" : ksAdi;
            Call(ext, "SetUserPreferenceString", 16, 0, ks);
            string ksOku = (string)Call(ext, "GetUserPreferenceString", 16, 0);
            if (ksOku != ks) return "STEP HATA: koordinat sistemi tercihi yazılamadı ('" + ks + "' istendi, '" + ksOku + "' okundu; KS adı doğru mu?)";
            if (System.IO.File.Exists(path)) System.IO.File.Delete(path);
            string r = ExtSaveAs(doc, path);
            if (!System.IO.File.Exists(path)) return "STEP HATA: dosya yazılmadı (" + r + ")";
            string metin = System.IO.File.ReadAllText(path);
            int kati = System.Text.RegularExpressions.Regex.Matches(metin, @"MANIFOLD_SOLID_BREP\s*\(").Count;
            int yuz = System.Text.RegularExpressions.Regex.Matches(metin, @"ADVANCED_FACE\s*\(").Count;
            int bs = System.Text.RegularExpressions.Regex.Matches(metin, @"B_SPLINE_SURFACE").Count;
            var sema = System.Text.RegularExpressions.Regex.Match(metin, @"FILE_SCHEMA\s*\(\s*\(\s*'([^']*)'");
            return "STEP TAMAM: kati=" + kati + " yuz=" + yuz + " B_SPLINE_SURFACE satırı=" + bs + " şema=" + (sema.Success ? sema.Groups[1].Value : "?") +
                   " boyut=" + new System.IO.FileInfo(path).Length + " (" + r + "); KS='" + ks + "'";
        }
        catch (Exception ex) { return "STEP HATA: " + Hata(ex); }
        finally
        {
            if (okundu)
            {
                try { Call(app, "SetUserPreferenceToggle", 396, t396); Call(ext, "SetUserPreferenceString", 16, 0, k16 ?? ""); } catch { }
            }
        }
    }}
