using System;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;

// Montaj yardımcıları. Uzunluklar metre. Mate tipleri (swMateType_e): 0 çakışık, 1 eş merkezli, 2 dik, 3 paralel, 4 teğet, 5 mesafe, 6 açı, 11 genişlik, 21 yuva.
// Hizalama (swMateAlign_e): 0 hizalı, 1 ters hizalı, 2 en yakın.
public static class Montaj
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void S(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new object[] { v }); }

    public const string Sablon = @"C:\ProgramData\SOLIDWORKS\SOLIDWORKS 2024\templates\<firma> Montaj.ASMDOT";

    public static object Yeni(object app, string yol)
    {
        object asm = C(app, "NewDocument", Sablon, 0, 0.0, 0.0);
        if (asm == null) throw new Exception("Montaj belgesi oluşturulamadı");
        C(asm, "SaveAs3", yol, 0, 1);
        return asm;
    }

    // Bileşen ekler. Parça bellekte açık olmalı; değilse açılır (görünür). x,y,z: bileşen orijininin montajdaki konumu.
    public static object Ekle(object app, object asm, string parcaYolu, double x, double y, double z)
    {
        bool acik = false;
        object d = C(app, "GetFirstDocument");
        while (d != null) { if (string.Equals((string)C(d, "GetPathName"), parcaYolu, StringComparison.OrdinalIgnoreCase)) { acik = true; break; } d = C(d, "GetNext"); }
        if (!acik) C(app, "OpenDoc", parcaYolu, 1);
        return C(asm, "AddComponent5", parcaYolu, 0, "", false, "", x, y, z);
    }

    // AddComponent5 bileşenin SINIR KUTUSU MERKEZİNİ x,y,z'ye koyar (orijinini değil). İlk bileşeni montaj orijinine
    // oturtmak için (parça orijini = montaj orijini, eksenler aynı) bunu Sabitle'den önce çağır.
    public static void OrijineAl(object app, object comp)
    {
        object xf = C(C(app, "GetMathUtility"), "CreateTransform", new double[] { 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0 });
        S(comp, "Transform2", xf);
    }

    public static void Sabitle(object asm, object comp)
    {
        C(asm, "ClearSelection2", true);
        C(comp, "Select4", false, new DispatchWrapper(null), false);
        C(asm, "FixComponent");
        C(asm, "ClearSelection2", true);
    }

    // İki varlık arasında mate. e1, e2: Yuz/Duzlem ile bulunan nesneler. Dönen: mate unsuru veya null; hata: swAddMateError_e (1 = başarılı).
    public static object Mate(object asm, int tip, int hizalama, bool flip, double mesafe, double aci, object e1, object e2, out int hata)
    {
        C(asm, "ClearSelection2", true);
        object sm = G(asm, "SelectionManager");
        object sd = C(sm, "CreateSelectData");
        S(sd, "Mark", 1);
        C(e1, "Select4", true, sd);
        C(e2, "Select4", true, sd);
        var args = new object[] { tip, hizalama, flip, mesafe, mesafe, mesafe, 0.0, 0.0, aci, aci, aci, false, false, 0, 0 };
        var pm = new ParameterModifier(15); pm[14] = true;
        object m = asm.GetType().InvokeMember("AddMate5", BindingFlags.InvokeMethod, null, asm, args, new[] { pm }, null, null);
        hata = Convert.ToInt32(args[14]);
        C(asm, "ClearSelection2", true);
        return m;
    }

    // Bileşenin düzlemsel yüzü: montaj koordinatında dış normal (nx,ny,nz) ve orijine uzaklık d. Bulunamazsa null.
    public static object DuzYuz(object comp, double nx, double ny, double nz, double d)
    {
        foreach (object f in Yuzler(comp))
        {
            object s = C(f, "GetSurface");
            if (!(bool)C(s, "IsPlane")) continue;
            double[] p = (double[])G(s, "PlaneParams");
            double[] n = (double[])C(f, "Normal");
            double[] q = Donustur(comp, p[3], p[4], p[5]);
            double[] nn = DonusturYon(comp, n[0], n[1], n[2]);
            if (Math.Abs(nn[0] - nx) > 1e-6 || Math.Abs(nn[1] - ny) > 1e-6 || Math.Abs(nn[2] - nz) > 1e-6) continue;
            if (Math.Abs(q[0] * nx + q[1] * ny + q[2] * nz - d) > 1e-7) continue;
            return f;
        }
        return null;
    }

    // Aynısı, PARÇA koordinatında (parçayı çizerken bilinen değerler; bileşen nerede olursa olsun çalışır). Önerilen yol bu.
    public static object DuzYuzYerel(object comp, double nx, double ny, double nz, double d)
    {
        foreach (object f in Yuzler(comp))
        {
            object s = C(f, "GetSurface");
            if (!(bool)C(s, "IsPlane")) continue;
            double[] p = (double[])G(s, "PlaneParams");
            double[] n = (double[])C(f, "Normal");
            if (Math.Abs(n[0] - nx) > 1e-6 || Math.Abs(n[1] - ny) > 1e-6 || Math.Abs(n[2] - nz) > 1e-6) continue;
            if (Math.Abs(p[3] * nx + p[4] * ny + p[5] * nz - d) > 1e-7) continue;
            return f;
        }
        return null;
    }

    // Bileşenin silindirik yüzü (yarıçap r, m). Birden çok varsa ilki.
    public static object SilindirYuz(object comp, double r)
    {
        foreach (object f in Yuzler(comp))
        {
            object s = C(f, "GetSurface");
            if (!(bool)C(s, "IsCylinder")) continue;
            double[] p = (double[])G(s, "CylinderParams");
            if (Math.Abs(p[6] - r) < 1e-7) return f;
        }
        return null;
    }

    // Bileşenin referans düzlemi: ad "Ön Düzlem" gibi (Feature nesnesi; Select4 yerine Select2 ile seçilir → Mate'e Feature verilebilir).
    public static object Duzlem(object comp, string ad) { return C(comp, "FeatureByName", ad); }

    static List<object> Yuzler(object comp)
    {
        var l = new List<object>();
        object bodies = C(comp, "GetBodies2", 0);
        if (bodies == null) return l;
        foreach (object b in (object[])bodies) foreach (object f in (object[])C(b, "GetFaces")) l.Add(f);
        return l;
    }

    static double[] Xf(object comp) { return (double[])G(G(comp, "Transform2"), "ArrayData"); }
    static double[] Donustur(object comp, double x, double y, double z)
    {
        double[] a = Xf(comp);
        return new[] { x * a[0] + y * a[3] + z * a[6] + a[9], x * a[1] + y * a[4] + z * a[7] + a[10], x * a[2] + y * a[5] + z * a[8] + a[11] };
    }
    static double[] DonusturYon(object comp, double x, double y, double z)
    {
        double[] a = Xf(comp);
        return new[] { x * a[0] + y * a[3] + z * a[6], x * a[1] + y * a[4] + z * a[7], x * a[2] + y * a[5] + z * a[8] };
    }

    // Bileşen konumu (orijinin montajdaki yeri, mm) ve tam tanımlı mı.
    public static string Durum(object comp)
    {
        double[] a = Xf(comp);
        int st = Convert.ToInt32(C(comp, "GetConstrainedStatus"));
        return string.Format("{0}: orijin ({1:0.###}, {2:0.###}, {3:0.###}) mm, durum {4}{5}", G(comp, "Name2"), a[9] * 1000, a[10] * 1000, a[11] * 1000, st,
            st == 3 ? " tam" : st == 2 ? " eksik" : st == 4 ? " fazla" : "");
    }
}
