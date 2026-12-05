using System;
using SolidWorks.Interop.sldworks;

// Montaj 9: plunger köşesinde hareketli gövdenin alt yüz yüksekliği. CreateBodyFromBox3 geç ve tipli çağrıda DISP_E_ARRAYISLOCKED verdi
// (Düzeltme 3 / Sutun30.cs); burada iki yol: (1) ICreateBodyFromBox2(ref double) ile sütun gövdesi, (2) Face2.GetProjectedPointOn ile +Y ışını.
public static class FareKose30
{
    public static string Not = "";
    // alt yüz merkezi (x, y0, z), eksen +Y, kare kenar w, yükseklik h (metre)
    public static object Sutun(object app, double x, double y0, double z, double w, double h)
    {
        Modeler m = (Modeler)((SldWorks)app).GetModeler();
        double[] d = { x, y0, z, 0, 1, 0, w, w, h };
        try { return m.ICreateBodyFromBox2(ref d[0]); } catch (Exception ex) { Not = "ICreateBodyFromBox2: " + ex.Message; }
        try { return m.CreateBodyFromBox(d); } catch (Exception ex) { Not += " | CreateBodyFromBox: " + ex.Message; }
        return null;
    }
    // (x, y0, z)'den +Y yönünde gövde yüzlerine izdüşüm: y0'ın üstündeki en küçük y (m); yoksa NaN.
    public static double IsinAltY(object app, object[] govdeler, double x, double y0, double z)
    {
        MathUtility mu = (MathUtility)((SldWorks)app).GetMathUtility();
        MathPoint p = (MathPoint)mu.CreatePoint(new double[] { x, y0, z });
        MathVector v = (MathVector)mu.CreateVector(new double[] { 0, 1, 0 });
        double enk = double.NaN;
        foreach (object bo in govdeler)
            foreach (object fo in (object[])((Body2)bo).GetFaces())
            {
                MathPoint q = null;
                try { q = ((Face2)fo).GetProjectedPointOn(p, v) as MathPoint; } catch { }
                if (q == null) continue;
                double[] a = (double[])q.ArrayData;
                if (Math.Abs(a[0] - x) > 1e-7 || Math.Abs(a[2] - z) > 1e-7) continue;   // ışın üstünde değil
                if (a[1] < y0) continue;
                if (double.IsNaN(enk) || a[1] < enk) enk = a[1];
            }
        return enk;
    }
}
