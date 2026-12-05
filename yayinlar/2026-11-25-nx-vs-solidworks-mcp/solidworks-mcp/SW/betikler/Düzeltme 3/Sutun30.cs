using System;
using SolidWorks.Interop.sldworks;

// Düzeltme turu 3: plunger köşesinde dikey sütun (geçici kutu gövdesi). Geç bağlamada CreateBodyFromBox3 DISP_E_ARRAYISLOCKED verdi; tipli çağrı.
public static class D3Sutun30
{
    // taban merkezi (x, y0, z) m, eksen +Y, kare kenar w, yükseklik h
    public static object Kutu(object app, double x, double y0, double z, double w, double h)
    {
        Modeler m = (Modeler)((SldWorks)app).GetModeler();
        double[] d = { x, y0, z, 0, 1, 0, w, w, h };
        return m.CreateBodyFromBox3(d);
    }
}
