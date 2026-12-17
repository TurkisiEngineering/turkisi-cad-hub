using System;
using System.Collections.Generic;
using System.Text;
using SolidWorks.Interop.sldworks;
using SolidWorks.Interop.swconst;
using SolidWorks.Interop.swmotionstudy;

// Havalı mengene kurucusu. Bütün girişler inç; SolidWorks'e metre gider.
public class MB
{
    public const double IN = 0.0254;
    public SldWorks App;
    public ModelDoc2 Doc;
    public StringBuilder Log = new StringBuilder();
    MathUtility mu;
    public Feature PFront, PTop, PRight;

    public MB(object app) { App = (SldWorks)app; mu = (MathUtility)App.GetMathUtility(); }
    public void Lg(string s) { Log.AppendLine(s); }
    public string TakeLog() { string s = Log.ToString(); Log.Clear(); return s; }

    public ModelDoc2 NewPart(string templ)
    {
        Doc = (ModelDoc2)App.NewDocument(templ, 0, 0, 0);
        if (Doc == null) throw new Exception("NewDocument null");
        FindPlanes();
        return Doc;
    }
    public void Attach(object d) { Doc = (ModelDoc2)d; FindPlanes(); }

    void FindPlanes()
    {
        var list = new List<Feature>();
        Feature f = (Feature)Doc.FirstFeature();
        while (f != null && list.Count < 3)
        {
            if (f.GetTypeName2() == "RefPlane") list.Add(f);
            f = (Feature)f.GetNextFeature();
        }
        if (list.Count == 3) { PFront = list[0]; PTop = list[1]; PRight = list[2]; }
    }

    // ---------------- Taslak ----------------
    Sketch sk; MathTransform m2s; string pmode; double poff;
    public List<SketchSegment> Segs = new List<SketchSegment>();
    double[] cur, start;

    public void Begin(object planeOrFace, string mode, double off)
    {
        Doc.ClearSelection2(true);
        bool ok;
        if (planeOrFace is Feature) ok = ((Feature)planeOrFace).Select2(false, 0);
        else ok = ((Entity)planeOrFace).Select4(false, null);
        if (!ok) throw new Exception("düzlem seçilemedi");
        Doc.SketchManager.InsertSketch(true);
        sk = Doc.SketchManager.ActiveSketch;
        if (sk == null) throw new Exception("taslak açılmadı");
        m2s = sk.ModelToSketchTransform;
        pmode = mode; poff = off;
        Doc.SketchManager.AddToDB = true;
        Segs = new List<SketchSegment>();
    }

    public double[] ToSk(double x, double y, double z)
    {
        MathPoint p = (MathPoint)mu.CreatePoint(new double[] { x * IN, y * IN, z * IN });
        p = (MathPoint)p.MultiplyTransform(m2s);
        return (double[])p.ArrayData;
    }
    double[] S(double a, double b)
    {
        if (pmode == "xy") return ToSk(a, b, poff);
        if (pmode == "xz") return ToSk(a, poff, b);
        if (pmode == "zy") return ToSk(poff, b, a);
        throw new Exception("kip yok: " + pmode);
    }
    public void M(double a, double b) { start = new double[] { a, b }; cur = start; }
    public void Ln(double a, double b)
    {
        double[] p = S(cur[0], cur[1]); double[] q = S(a, b);
        SketchSegment s = Doc.SketchManager.CreateLine(p[0], p[1], 0, q[0], q[1], 0);
        if (s == null) throw new Exception("çizgi null " + a + "," + b);
        Segs.Add(s); cur = new double[] { a, b };
    }
    public void A3(double va, double vb, double ea, double eb)
    {
        double[] p = S(cur[0], cur[1]); double[] v = S(va, vb); double[] e = S(ea, eb);
        SketchSegment s = Doc.SketchManager.Create3PointArc(p[0], p[1], 0, e[0], e[1], 0, v[0], v[1], 0);
        if (s == null) throw new Exception("yay null " + ea + "," + eb);
        Segs.Add(s); cur = new double[] { ea, eb };
    }
    // merkezli küçük yay
    public void AC(double ca, double cb, double ea, double eb)
    {
        double a1 = Math.Atan2(cur[1] - cb, cur[0] - ca), a2 = Math.Atan2(eb - cb, ea - ca);
        double d = a2 - a1; while (d > Math.PI) d -= 2 * Math.PI; while (d <= -Math.PI) d += 2 * Math.PI;
        double r1 = Math.Sqrt((cur[0] - ca) * (cur[0] - ca) + (cur[1] - cb) * (cur[1] - cb));
        double r2 = Math.Sqrt((ea - ca) * (ea - ca) + (eb - cb) * (eb - cb));
        double r = 0.5 * (r1 + r2), am = a1 + d / 2;
        A3(ca + r * Math.Cos(am), cb + r * Math.Sin(am), ea, eb);
    }
    public void Close() { if (Math.Abs(cur[0] - start[0]) > 1e-9 || Math.Abs(cur[1] - start[1]) > 1e-9) Ln(start[0], start[1]); }
    public void Poly(double[] pts)
    {
        M(pts[0], pts[1]);
        for (int i = 2; i < pts.Length; i += 2) Ln(pts[i], pts[i + 1]);
        Close();
    }
    public void Circ(double ca, double cb, double r)
    {
        double[] c = S(ca, cb);
        SketchSegment s = Doc.SketchManager.CreateCircleByRadius(c[0], c[1], 0, r * IN);
        if (s == null) throw new Exception("daire null");
        Segs.Add(s);
    }
    public void Circ3(double x, double y, double z, double r)
    {
        double[] c = ToSk(x, y, z);
        SketchSegment s = Doc.SketchManager.CreateCircleByRadius(c[0], c[1], 0, r * IN);
        if (s == null) throw new Exception("daire null");
        Segs.Add(s);
    }
    public void CLine(double a1, double b1, double a2, double b2)
    {
        double[] p = S(a1, b1); double[] q = S(a2, b2);
        SketchSegment s = Doc.SketchManager.CreateCenterLine(p[0], p[1], 0, q[0], q[1], 0);
        if (s == null) throw new Exception("merkez çizgisi null");
        Segs.Add(s);
    }
    // altıgen: merkez (ca,cb), köşe yarıçapı R, ilk köşe açısı (derece, taslak 2B kipinde a/b eksenlerine göre)
    public void Hex(double ca, double cb, double R, double ang0)
    {
        double[] p = new double[12];
        for (int i = 0; i < 6; i++) { double t = (ang0 + 60 * i) * Math.PI / 180; p[2 * i] = ca + R * Math.Cos(t); p[2 * i + 1] = cb + R * Math.Sin(t); }
        Poly(p);
    }

    public Feature End(string name)
    {
        Doc.SketchManager.AddToDB = false;
        // çakışık noktaları birleştir
        for (int guard = 0; guard < 400; guard++)
        {
            object[] pts = (object[])sk.GetSketchPoints2();
            if (pts == null) break;
            bool merged = false;
            for (int i = 0; i < pts.Length && !merged; i++)
            {
                SketchPoint a = (SketchPoint)pts[i];
                for (int j = i + 1; j < pts.Length; j++)
                {
                    SketchPoint b = (SketchPoint)pts[j];
                    if (Math.Abs(a.X - b.X) < 2e-8 && Math.Abs(a.Y - b.Y) < 2e-8)
                    {
                        Doc.ClearSelection2(true);
                        ((Entity)a).Select4(false, null); ((Entity)b).Select4(true, null);
                        Doc.SketchAddConstraints("sgMERGEPOINTS");
                        merged = true; break;
                    }
                }
            }
            if (!merged) break;
        }
        // sabitle
        Doc.ClearSelection2(true);
        object[] ss = (object[])sk.GetSketchSegments();
        if (ss != null) foreach (object o in ss) ((SketchSegment)o).Select4(true, null);
        Doc.SketchAddConstraints("sgFIXED");
        Doc.ClearSelection2(true);
        int st = sk.GetConstrainedStatus();
        if (st != 3)
        {
            object[] pts = (object[])sk.GetSketchPoints2();
            if (pts != null) foreach (object o in pts) ((SketchPoint)o).Select4(true, null);
            Doc.SketchAddConstraints("sgFIXED");
            Doc.ClearSelection2(true);
            st = sk.GetConstrainedStatus();
        }
        Doc.SketchManager.InsertSketch(true);
        Feature f = (Feature)sk;
        f.Name = name;
        int nc = sk.GetSketchContourCount();
        Lg("  taslak " + name + ": durum " + st + ", kontur " + nc);
        if (st != 3) Lg("  UYARI: taslak tam tanımlı değil");
        return f;
    }

    // ---------------- Unsurlar ----------------
    // Düzlem normali (model, birim) ve düzlem ofseti (inç); ayar sınamasıyla doldurulur.
    public int Ax(Feature plane)
    {
        if (plane == PFront) return 2; if (plane == PTop) return 1; if (plane == PRight) return 0; return -1;
    }

    Feature Named(Feature f, string name, string what)
    {
        if (f == null) throw new Exception(what + " null: " + name);
        f.Name = name;
        int e = f.GetErrorCode();
        Lg("  " + what + " " + name + " hata " + e);
        return f;
    }

    // Taslak düzleminin normali boyunca [a,b] aralığında ekstrüzyon / kesme. c0 = düzlem konumu (inç).
    // dir1Pos: Yön 1 eksenin + yönüne mi gidiyor (ayar sınaması: true).
    public bool Dir1Pos = true;
    public bool OffsetFlipPos = true; // + yöndeki ofset için FlipStartOffset değeri
    public bool OffsetDirPos = true;  // + yönde ofsetten sonra derinlik yönü için Dir değeri

    public Feature Extrude(object sketchO, double c0, double a, double b, bool merge, string name)
    {
        Feature sketch = (Feature)sketchO; Doc.ClearSelection2(true); sketch.Select2(false, 0);
        FeatureManager fm = Doc.FeatureManager;
        Feature f;
        double ia = (a - c0) * IN, ib = (b - c0) * IN;
        if (ia < -1e-12 && ib > 1e-12)
        {
            double dp = ib, dn = -ia;
            f = fm.FeatureExtrusion3(false, false, !Dir1Pos, 0, 0, dp, dn, false, false, false, false, 0, 0, false, false, false, false, merge, true, true, 0, 0, false);
        }
        else if (ia >= -1e-12)
        {
            if (ia < 1e-12)
                f = fm.FeatureExtrusion3(true, false, !Dir1Pos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, merge, true, true, 0, 0, false);
            else
                f = fm.FeatureExtrusion3(true, false, !OffsetDirPos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, merge, true, true, 3, ia, !OffsetFlipPos);
        }
        else
        {
            if (ib > -1e-12)
                f = fm.FeatureExtrusion3(true, false, Dir1Pos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, merge, true, true, 0, 0, false);
            else
                f = fm.FeatureExtrusion3(true, false, OffsetDirPos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, merge, true, true, 3, -ib, OffsetFlipPos);
        }
        return Named(f, name, "ekstrüzyon");
    }

    public bool CutDir1Pos = false;
    public bool CutOffsetFlipPos = true;
    public bool CutOffsetDirPos = false;
    // flipSide = profilin dışını kes (kesişim). through = iki yöne tümünden.
    public Feature Cut(object sketchO, double c0, double a, double b, bool flipSide, bool through, string name)
    {
        Feature sketch = (Feature)sketchO; Doc.ClearSelection2(true); sketch.Select2(false, 0);
        FeatureManager fm = Doc.FeatureManager;
        Feature f;
        if (through)
        {
            f = fm.FeatureCut4(false, flipSide, false, 1, 1, 0.01, 0.01, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 0, 0, false, true);
            return Named(f, name, "kesme");
        }
        double ia = (a - c0) * IN, ib = (b - c0) * IN;
        if (ia < -1e-12 && ib > 1e-12)
            f = fm.FeatureCut4(false, flipSide, !CutDir1Pos, 0, 0, ib, -ia, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 0, 0, false, true);
        else if (ia >= -1e-12)
        {
            if (ia < 1e-12)
                f = fm.FeatureCut4(true, flipSide, !CutDir1Pos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 0, 0, false, true);
            else
                f = fm.FeatureCut4(true, flipSide, !CutOffsetDirPos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 3, ia, !CutOffsetFlipPos, true);
        }
        else
        {
            if (ib > -1e-12)
                f = fm.FeatureCut4(true, flipSide, CutDir1Pos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 0, 0, false, true);
            else
                f = fm.FeatureCut4(true, flipSide, CutOffsetDirPos, 0, 0, ib - ia, 0, false, false, false, false, 0, 0, false, false, false, false, false, true, true, true, true, false, 3, -ib, CutOffsetFlipPos, true);
        }
        return Named(f, name, "kesme");
    }

    public Feature Revolve(object sketchO, bool cut, string name)
    {
        Feature sketch = (Feature)sketchO; Doc.ClearSelection2(true); sketch.Select2(false, 0);
        Feature f = Doc.FeatureManager.FeatureRevolve2(true, true, false, cut, false, false, 0, 0, 2 * Math.PI, 0, false, false, 0, 0, 0, 0, 0, true, true, true);
        return Named(f, name, cut ? "döndürerek kesme" : "döndürme");
    }

    public bool MirrorGeom = false;
    public Feature Mirror(object planeO, object[] feats, string name)
    {
        Doc.ClearSelection2(true);
                foreach (object fo in feats) { ((Feature)fo).Select2(true, 1); }
        ((Feature)planeO).Select2(true, 2);
        Feature m = Doc.FeatureManager.InsertMirrorFeature2(false, MirrorGeom, false, false, 0);
        return Named(m, name, "ayna");
    }

    // c0 konumunda (inç), temel düzleme paralel ofset düzlem
    public Feature OffsetPlane(object basePlaneO, double d, string name)
    {
        Feature basePlane = (Feature)basePlaneO; Doc.ClearSelection2(true); basePlane.Select2(false, 0);
        int c = 8; if (d < 0) c |= 256;
        object o = Doc.FeatureManager.InsertRefPlane(c, Math.Abs(d) * IN, 0, 0, 0, 0);
        Feature f = (Feature)o;
        if (f == null) throw new Exception("düzlem null");
        f.Name = name;
        RefPlane rp = (RefPlane)f.GetSpecificFeature2();
        double[] t = (double[])rp.Transform.ArrayData;
        Lg("  düzlem " + name + " konum " + (t[9] / IN).ToString("0.####") + "," + (t[10] / IN).ToString("0.####") + "," + (t[11] / IN).ToString("0.####"));
        return f;
    }

    // p0'da, p0->p1 doğrusuna dik düzlem (3B taslak çizgisi + düzlem). Dönen [düzlem, 3B taslak].
    public object[] PlaneNormalAt(double x0, double y0, double z0, double x1, double y1, double z1, string name)
    {
        Doc.ClearSelection2(true);
        Doc.SketchManager.Insert3DSketch(true);
        Sketch s3 = Doc.SketchManager.ActiveSketch;
        Doc.SketchManager.AddToDB = true;
        SketchSegment ln = Doc.SketchManager.CreateLine(x0 * IN, y0 * IN, z0 * IN, x1 * IN, y1 * IN, z1 * IN);
        Doc.SketchManager.AddToDB = false;
        Doc.ClearSelection2(true); ln.Select4(false, null); ((SketchPoint)((SketchLine)ln).GetStartPoint2()).Select4(true, null); ((SketchPoint)((SketchLine)ln).GetEndPoint2()).Select4(true, null); Doc.SketchAddConstraints("sgFIXED"); Doc.ClearSelection2(true);
        int st = s3.GetConstrainedStatus();
        Doc.SketchManager.Insert3DSketch(true);
        Feature fs = (Feature)s3; fs.Name = name + " Ekseni";
        Lg("  3B taslak " + fs.Name + " durum " + st);
        Doc.ClearSelection2(true);
        SelectionMgr sm = (SelectionMgr)Doc.SelectionManager;
        SelectData sd = (SelectData)sm.CreateSelectData(); sd.Mark = 0;
        ln.Select4(false, sd);
        SketchPoint sp = (SketchPoint)((SketchLine)ln).GetStartPoint2();
        SelectData sd2 = (SelectData)sm.CreateSelectData(); sd2.Mark = 1;
        sp.Select4(true, sd2);
        Feature f = (Feature)Doc.FeatureManager.InsertRefPlane(2, 0, 4, 0, 0, 0);
        if (f == null) throw new Exception("dik düzlem null");
        f.Name = name;
        double[] t = PlaneXf(f);
        Lg("  düzlem " + name + " xf " + string.Join(" ", Array.ConvertAll(t, v => v.ToString("0.####"))));
        return new object[] { f, fs };
    }
    public void SetMode(string mode, double off) { pmode = mode; poff = off; }

    public Feature LastFeature() { return (Feature)Doc.FeatureByPositionReverse(0); }
    public void DeleteFeature(object fo)
    {
        Doc.ClearSelection2(true); ((Feature)fo).Select2(false, 0);
        Doc.Extension.DeleteSelection2(0); Doc.ClearSelection2(true);
    }
    // Daire taslağından helis. Yükseklik + hatve tanımı.
    public Feature Helix(object circleSketch, bool reversed, bool clockwise, bool tapered, bool outward, double height, double pitch, double taperDeg, double startDeg, string name)
    {
        Doc.ClearSelection2(true); ((Feature)circleSketch).Select2(false, 0);
        Feature before = LastFeature();
        Doc.InsertHelix(reversed, clockwise, tapered, outward, 2, height * IN, pitch * IN, 0, taperDeg * Math.PI / 180, startDeg * Math.PI / 180);
        Feature f = LastFeature();
        if (f == null || f.GetTypeName2() != "Helix") throw new Exception("helis oluşmadı (" + (f == null ? "null" : f.GetTypeName2()) + ")");
        f.Name = name;
        return f;
    }
    // helis: [başlangıç xyz, bitiş xyz, başlangıca yakın xyz] inç
    public double[] HelixProbe(object fo)
    {
        Feature f = (Feature)fo;
        ReferenceCurve rc = (ReferenceCurve)f.GetSpecificFeature2();
        Edge e = (Edge)rc.GetFirstSegment();
        Curve c = (Curve)e.GetCurve();
        double[] cp = (double[])e.GetCurveParams2();
        double t0 = cp[6], t1 = cp[7];
        double[] ps = (double[])c.Evaluate2(t0, 0);
        double[] pn = (double[])c.Evaluate2(t0 + 0.01 * (t1 - t0), 0);
        double[] pe = (double[])c.Evaluate2(t1, 0);
        return new double[] { ps[0] / IN, ps[1] / IN, ps[2] / IN, pe[0] / IN, pe[1] / IN, pe[2] / IN, pn[0] / IN, pn[1] / IN, pn[2] / IN };
    }
    public Feature SweepCut(object profileSketch, object path, string name)
    {
        Doc.ClearSelection2(true);
        SelectionMgr sm = (SelectionMgr)Doc.SelectionManager;
        SelectData d1 = (SelectData)sm.CreateSelectData(); d1.Mark = 1;
        SelectData d4 = (SelectData)sm.CreateSelectData(); d4.Mark = 4;
        ((Feature)profileSketch).Select2(false, 1);
        ((Feature)path).Select2(true, 4);
        Feature f = Doc.FeatureManager.InsertCutSwept5(false, true, 0, false, false, 0, 0, false, 0, 0, 0, 0, false, true, 0, true, false, true, true, false, 0, 0);
        if (f == null)
        {
            Lg("  InsertCutSwept5 null, InsertCutSwept4 deneniyor");
            Doc.ClearSelection2(true); ((Feature)profileSketch).Select2(false, 1); ((Feature)path).Select2(true, 4);
            f = Doc.FeatureManager.InsertCutSwept4(false, true, 0, false, false, 0, 0, false, 0, 0, 0, 0, false, true, 0, true, false, true, false);
        }
        return Named(f, name, "süpürme kesme");
    }

    public Feature AxisFromPlanes(object p1, object p2, string name)
    {
        Doc.ClearSelection2(true); ((Feature)p1).Select2(false, 0); ((Feature)p2).Select2(true, 0);
        bool ok = Doc.InsertAxis2(true);
        Feature f = LastFeature();
        if (!ok || f.GetTypeName2() != "RefAxis") throw new Exception("eksen oluşmadı");
        f.Name = name; return f;
    }
    public Feature CircPattern(object axis, object[] feats, int n, double angDeg, bool flip, string name)
    {
        Doc.ClearSelection2(true);
        ((Feature)axis).Select2(false, 1);
        foreach (object fo in feats) ((Feature)fo).Select2(true, 4);
        Feature f = Doc.FeatureManager.FeatureCircularPattern5(n, angDeg * Math.PI / 180, flip, "NULL", false, false, false, false, false, false, 1, 0, "NULL", false);
        return Named(f, name, "dairesel desen");
    }
    public double[] PlaneXf(object fo)
    {
        RefPlane rp = (RefPlane)((Feature)fo).GetSpecificFeature2();
        return (double[])rp.Transform.ArrayData;
    }

    public void HideRef(object f) { Doc.ClearSelection2(true); ((Feature)f).Select2(false, 0); Doc.BlankRefGeom(); Doc.ClearSelection2(true); }


    // ---------------- Montaj ----------------
    public object[] AddComps(object asmDoc, string[] paths, double[] xf)
    {
        AssemblyDoc ad = (AssemblyDoc)asmDoc;
        object r = ad.AddComponents3(paths, xf, new string[paths.Length]);
        return (object[])r;
    }
    public string FixAll(object asmDoc, object[] comps)
    {
        ModelDoc2 md = (ModelDoc2)asmDoc; AssemblyDoc ad = (AssemblyDoc)asmDoc;
        md.ClearSelection2(true);
        foreach (object o in comps) ((Component2)o).Select4(true, null, false);
        ad.FixComponent();
        md.ClearSelection2(true);
        var sb = new StringBuilder();
        foreach (object o in comps) { Component2 c = (Component2)o; sb.Append(c.Name2 + (c.IsFixed() ? " sabit; " : " SERBEST; ")); }
        return sb.ToString();
    }
    public string CompReport(object asmDoc)
    {
        AssemblyDoc ad = (AssemblyDoc)asmDoc;
        object[] comps = (object[])ad.GetComponents(true);
        var sb = new StringBuilder();
        double tv = 0, ta = 0, cx = 0, cy = 0, cz = 0;
        double X0 = 1e9, Y0 = 1e9, Z0 = 1e9, X1 = -1e9, Y1 = -1e9, Z1 = -1e9;
        double i3 = IN * IN * IN, i2 = IN * IN;
        foreach (object o in comps)
        {
            Component2 c = (Component2)o;
            ModelDoc2 md = (ModelDoc2)c.GetModelDoc2();
            MathTransform xf = c.Transform2;
            double[] mp = (double[])md.GetMassProperties();
            MathPoint pc = (MathPoint)mu.CreatePoint(new double[] { mp[0], mp[1], mp[2] });
            pc = (MathPoint)pc.MultiplyTransform(xf);
            double[] g = (double[])pc.ArrayData;
            double x0 = 1e9, y0 = 1e9, z0 = 1e9, x1 = -1e9, y1 = -1e9, z1 = -1e9; int nb = 0;
            object[] bodies = (object[])((PartDoc)md).GetBodies2((int)swBodyType_e.swSolidBody, true);
            foreach (object bo in bodies)
            {
                nb++;
                Body2 b = (Body2)((Body2)bo).Copy(); b.ApplyTransform(xf);
                double px, py, pz;
                b.GetExtremePoint(1, 0, 0, out px, out py, out pz); x1 = Math.Max(x1, px);
                b.GetExtremePoint(-1, 0, 0, out px, out py, out pz); x0 = Math.Min(x0, px);
                b.GetExtremePoint(0, 1, 0, out px, out py, out pz); y1 = Math.Max(y1, py);
                b.GetExtremePoint(0, -1, 0, out px, out py, out pz); y0 = Math.Min(y0, py);
                b.GetExtremePoint(0, 0, 1, out px, out py, out pz); z1 = Math.Max(z1, pz);
                b.GetExtremePoint(0, 0, -1, out px, out py, out pz); z0 = Math.Min(z0, pz);
            }
            double v = mp[3] / i3, a = mp[4] / i2;
            sb.AppendLine(string.Format("{0}|{1}|{2:0.0000}|{3:0.000}|{4:0.0000}|{5:0.0000}|{6:0.0000}|{7:0.0000}|{8:0.0000}|{9:0.0000}|{10:0.0000}|{11:0.0000}|{12:0.0000}",
                c.Name2, nb, v, a, g[0] / IN, g[1] / IN, g[2] / IN, x0 / IN, x1 / IN, y0 / IN, y1 / IN, z0 / IN, z1 / IN));
            tv += v; ta += a; cx += v * g[0] / IN; cy += v * g[1] / IN; cz += v * g[2] / IN;
            X0 = Math.Min(X0, x0); X1 = Math.Max(X1, x1); Y0 = Math.Min(Y0, y0); Y1 = Math.Max(Y1, y1); Z0 = Math.Min(Z0, z0); Z1 = Math.Max(Z1, z1);
        }
        sb.AppendLine(string.Format("TOPLAM|{0}|{1:0.0000}|{2:0.000}|{3:0.0000}|{4:0.0000}|{5:0.0000}|{6:0.0000}|{7:0.0000}|{8:0.0000}|{9:0.0000}|{10:0.0000}|{11:0.0000}",
            comps.Length, tv, ta, cx / tv, cy / tv, cz / tv, X0 / IN, X1 / IN, Y0 / IN, Y1 / IN, Z0 / IN, Z1 / IN));
        return sb.ToString();
    }
    public string Interference(object asmDoc)
    {
        AssemblyDoc ad = (AssemblyDoc)asmDoc;
        InterferenceDetectionMgr idm = ad.InterferenceDetectionManager;
        idm.TreatCoincidenceAsInterference = false;
        idm.TreatSubAssembliesAsComponents = true;
        idm.IncludeMultibodyPartInterferences = false;
        object[] ints = (object[])idm.GetInterferences();
        var sb = new StringBuilder();
        if (ints != null) foreach (object o in ints)
            {
                IInterference itf = (IInterference)o;
                object[] cs = (object[])itf.Components;
                var names = new List<string>();
                foreach (object co in cs) names.Add(((Component2)co).Name2);
                sb.AppendLine(string.Format("  {0}: {1:0.00} mm3", string.Join(" × ", names.ToArray()), itf.Volume * 1e9));
            }
        idm.Done();
        return sb.ToString();
    }

    // Unsur ölçülerini adlandır. apply=false: yalnız döküm. Ek eşleme: "Unsur|D3=Ad;..."
    public string NameDims(bool apply, string extra)
    {
        var map = new Dictionary<string, string>();
        if (!string.IsNullOrEmpty(extra)) foreach (string kv in extra.Split(';')) { int i = kv.IndexOf('='); if (i > 0) map[kv.Substring(0, i)] = kv.Substring(i + 1); }
        var sb = new StringBuilder();
        Feature f = (Feature)Doc.FirstFeature();
        while (f != null)
        {
            string tn = f.GetTypeName2();
            var list = new List<Dimension>();
            DisplayDimension dd = (DisplayDimension)f.GetFirstDisplayDimension();
            while (dd != null) { list.Add((Dimension)dd.GetDimension2(0)); dd = (DisplayDimension)f.GetNextDisplayDimension(dd); }
            foreach (Dimension d in list)
            {
                string n = d.Name;
                if (!System.Text.RegularExpressions.Regex.IsMatch(n, "^D\\d+$")) continue;
                double v = d.SystemValue;
                string nn = null, key = f.Name + "|" + n;
                if (map.ContainsKey(key)) nn = map[key];
                else if (tn == "Extrusion" || tn == "ICE") nn = n == "D1" ? "Derinlik" : n == "D2" ? "Derinlik2" : n == "D19" ? "BaslangicOfseti" : null;
                else if (tn == "Revolution" || tn == "RevCut") nn = n == "D1" ? "Aci" : null;
                else if (tn == "RefPlane") nn = n == "D1" ? "Ofset" : null;
                else if (tn == "CirPattern") nn = (v >= 2 && Math.Abs(v - Math.Round(v)) < 1e-9) ? "Adet" : "Aci";
                sb.AppendLine("  " + key + " = " + v.ToString("0.########") + " -> " + (nn ?? "?"));
                if (apply && nn != null) d.Name = nn;
            }
            f = (Feature)f.GetNextFeature();
        }
        return sb.ToString();
    }

    public string Fix3D(string name)
    {
        var sb = new StringBuilder();
        Feature f = (Feature)((PartDoc)Doc).FeatureByName(name);
        Sketch sk3 = (Sketch)f.GetSpecificFeature2();
        sb.AppendLine("önce durum " + sk3.GetConstrainedStatus());
        Doc.ClearSelection2(true); f.Select2(false, 0); Doc.EditSketch();
        Sketch a = Doc.SketchManager.ActiveSketch;
        sb.AppendLine("düzenleme: " + (a != null));
        object[] segs = (object[])a.GetSketchSegments();
        object[] pts = (object[])a.GetSketchPoints2();
        sb.AppendLine("çizgi " + (segs == null ? 0 : segs.Length) + ", nokta " + (pts == null ? 0 : pts.Length));
        SketchRelationManager rm = a.RelationManager;
        sb.AppendLine("ilişki sayısı " + rm.GetRelationsCount(0));
        foreach (object o in pts) { Doc.ClearSelection2(true); ((SketchPoint)o).Select4(false, null); Doc.SketchAddConstraints("sgFIXED"); }
        foreach (object o in segs) { Doc.ClearSelection2(true); ((SketchSegment)o).Select4(false, null); Doc.SketchAddConstraints("sgFIXED"); }
        Doc.ClearSelection2(true);
        sb.AppendLine("ilişki sayısı sonra " + rm.GetRelationsCount(0) + ", durum " + a.GetConstrainedStatus());
        Doc.SketchManager.Insert3DSketch(true);
        Doc.ForceRebuild3(false);
        sb.AppendLine("çıkış sonrası durum " + sk3.GetConstrainedStatus());
        return sb.ToString();
    }

    public bool SaveImage(object docO, string path)
    {
        ModelDoc2 d = (ModelDoc2)docO; int e = 0, w = 0;
        return d.Extension.SaveAs(path, 0, 1, null, ref e, ref w);
    }

    // ---------------- Mate ----------------
    public object Comp(object asmDoc, string name2)
    {
        object[] comps = (object[])((AssemblyDoc)asmDoc).GetComponents(true);
        foreach (object o in comps) if (((Component2)o).Name2 == name2) return (Component2)o;
        throw new Exception("bileşen yok: " + name2);
    }
    // r, nokta ve yön parça (yerel) koordinatında, inç
    public Face2 CylFace(object co, double r, double px, double py, double pz, double dx, double dy, double dz)
    {
        Component2 c = (Component2)co; object info;
        object[] bodies = (object[])c.GetBodies3((int)swBodyType_e.swSolidBody, out info);
        MathTransform xf = c.Transform2;
        MathPoint pg = (MathPoint)((MathPoint)mu.CreatePoint(new double[] { px * IN, py * IN, pz * IN })).MultiplyTransform(xf);
        MathVector vg = (MathVector)((MathVector)mu.CreateVector(new double[] { dx, dy, dz })).MultiplyTransform(xf);
        double[][] pts = new double[][] { new double[] { px * IN, py * IN, pz * IN }, (double[])pg.ArrayData };
        double[][] dirs = new double[][] { new double[] { dx, dy, dz }, (double[])vg.ArrayData };
        foreach (object bo in bodies)
        {
            object[] faces = (object[])((Body2)bo).GetFaces();
            foreach (object fo in faces)
            {
                Face2 f = (Face2)fo; Surface sf = (Surface)f.GetSurface();
                if (!sf.IsCylinder()) continue;
                double[] cp = (double[])sf.CylinderParams;
                if (Math.Abs(cp[6] - r * IN) > 1e-6) continue;
                for (int k = 0; k < 2; k++)
                {
                    double[] p = pts[k], d = dirs[k];
                    double dot = cp[3] * d[0] + cp[4] * d[1] + cp[5] * d[2];
                    if (Math.Abs(Math.Abs(dot) - 1) > 1e-6) continue;
                    double wx = p[0] - cp[0], wy = p[1] - cp[1], wz = p[2] - cp[2];
                    double t = wx * cp[3] + wy * cp[4] + wz * cp[5];
                    double ex = wx - t * cp[3], ey = wy - t * cp[4], ez = wz - t * cp[5];
                    if (Math.Sqrt(ex * ex + ey * ey + ez * ez) < 2e-6) return f;
                }
            }
        }
        throw new Exception("silindir yüzü yok: " + c.Name2 + " R" + r);
    }
    public Feature CPlane(object co, string plane) { Component2 c = (Component2)co; Feature f = (Feature)c.FeatureByName(plane); if (f == null) throw new Exception("düzlem yok " + c.Name2 + " " + plane); return f; }
    void SelM(object o, bool append)
    {
        SelectData sd = (SelectData)((SelectionMgr)Doc.SelectionManager).CreateSelectData(); sd.Mark = 1;
        if (o is Feature) ((Feature)o).Select2(append, 1);
        else if (o is Component2) ((Component2)o).Select4(append, sd, false);
        else ((Entity)o).Select4(append, sd);
    }
    public bool MateFlip = false;
    public Mate2 AddMate(object asmDoc, int type, object e1, object e2, double angle, string name)
    {
        Doc = (ModelDoc2)asmDoc; AssemblyDoc ad = (AssemblyDoc)asmDoc;
        Doc.ClearSelection2(true); SelM(e1, false); SelM(e2, true);
        int err;
        Mate2 m = ad.AddMate5(type, 2, MateFlip, 0, 0, 0, 1, 1, angle, 0, 0, false, false, 0, out err);
        Doc.ClearSelection2(true);
        if (m == null) throw new Exception("mate oluşmadı " + name + " hata " + err);
        Feature f = (Feature)m; f.Name = name;
        bool w; int fe = f.GetErrorCode2(out w);
        Lg("  mate " + name + " hata " + err + "/" + fe + (w ? " uyarı" : ""));
        return m;
    }
    public void Unfix(object asmDoc, object[] comps)
    {
        ModelDoc2 md = (ModelDoc2)asmDoc; md.ClearSelection2(true);
        foreach (object o in comps) ((Component2)o).Select4(true, null, false);
        ((AssemblyDoc)asmDoc).UnfixComponent(); md.ClearSelection2(true);
    }
    public double[] Xf(object c) { return (double[])((Component2)c).Transform2.ArrayData; }
    public double[] Pt(object co, double x, double y, double z)
    {
        MathPoint p = (MathPoint)((MathPoint)mu.CreatePoint(new double[] { x * IN, y * IN, z * IN })).MultiplyTransform(((Component2)co).Transform2);
        double[] a = (double[])p.ArrayData; return new double[] { a[0] / IN, a[1] / IN, a[2] / IN };
    }
    public string MateErrors(object asmDoc)
    {
        var sb = new StringBuilder(); Feature f = (Feature)((ModelDoc2)asmDoc).FirstFeature();
        while (f != null)
        {
            if (f.GetTypeName2() == "MateGroup")
            {
                Feature sf = (Feature)f.GetFirstSubFeature();
                while (sf != null) { bool w; int e = sf.GetErrorCode2(out w); if (e != 0 || w) sb.Append(sf.Name + " hata " + e + (w ? " uyarı" : "") + "; "); sf = (Feature)sf.GetNextSubFeature(); }
            }
            f = (Feature)f.GetNextFeature();
        }
        return sb.Length == 0 ? "mate hatası yok" : sb.ToString();
    }
    public bool SetMateAngle(object mateFeat, double deg)
    {
        Feature f = (Feature)mateFeat;
        DisplayDimension dd = (DisplayDimension)f.GetFirstDisplayDimension();
        Dimension d = (Dimension)dd.GetDimension2(0);
        int r = d.SetSystemValue3(deg * Math.PI / 180, (int)swSetValueInConfiguration_e.swSetValue_InThisConfiguration, null);
        return ((ModelDoc2)Doc).EditRebuild3() && r == 0;
    }

    // ---------------- Hareket etüdü ----------------
    public MotionStudy St;
    public Face2 PlaneFace(object co, double nx, double ny, double nz, double px, double py, double pz)
    {
        Component2 c = (Component2)co; object info;
        object[] bodies = (object[])c.GetBodies3((int)swBodyType_e.swSolidBody, out info);
        MathTransform xf = c.Transform2;
        double[] pg = (double[])((MathPoint)((MathPoint)mu.CreatePoint(new double[] { px * IN, py * IN, pz * IN })).MultiplyTransform(xf)).ArrayData;
        double[] vg = (double[])((MathVector)((MathVector)mu.CreateVector(new double[] { nx, ny, nz })).MultiplyTransform(xf)).ArrayData;
        double[][] pts = new double[][] { new double[] { px * IN, py * IN, pz * IN }, pg };
        double[][] dirs = new double[][] { new double[] { nx, ny, nz }, vg };
        foreach (object bo in bodies) foreach (object fo in (object[])((Body2)bo).GetFaces())
            {
                Face2 f = (Face2)fo; Surface sf = (Surface)f.GetSurface();
                if (!sf.IsPlane()) continue;
                double[] pp = (double[])sf.PlaneParams;
                double sg = f.FaceInSurfaceSense() ? -1 : 1;
                for (int k = 0; k < 2; k++)
                {
                    double[] p = pts[k], d = dirs[k];
                    double dot = sg * (pp[0] * d[0] + pp[1] * d[1] + pp[2] * d[2]);
                    if (dot < 0.999999) continue;
                    double dist = (p[0] - pp[3]) * pp[0] + (p[1] - pp[4]) * pp[1] + (p[2] - pp[5]) * pp[2];
                    if (Math.Abs(dist) < 2e-6) return f;
                }
            }
        throw new Exception("düzlem yüz yok: " + c.Name2);
    }
    public string StudySetup(object asm, object rodComp, object cylComp, double ampM, double freq, double dur, bool reverse, string motorName)
    {
        Doc = (ModelDoc2)asm; var sb = new StringBuilder();
        MotionStudyManager msm = (MotionStudyManager)Doc.Extension.GetMotionStudyManager();
        object[] names = (object[])msm.GetMotionStudyNames();
        sb.AppendLine("etütler: " + string.Join(", ", Array.ConvertAll(names, o => (string)o)));
        St = msm.GetMotionStudy((string)names[0]);
        St.Activate(); St.StudyType = 2;
        int sup; St.GetSupportedStudyTypes(out sup);
        sb.AppendLine("etüt " + St.Name + " tür " + St.StudyType + " desteklenen " + sup + " unsur " + St.GetMotionFeaturesCount());
        Face2 face = PlaneFace(rodComp, 0, 0, -1, 0, 0, -5.1732);
        SimulationMotorFeatureData d = (SimulationMotorFeatureData)St.CreateDefinition(77);
        d.Location = face; d.DirectionReference = face; d.RelativeComponent = (Component2)cylComp; d.ReverseDirection = reverse;
        d.OscillatingMotor(ampM, freq);
        object fo = St.CreateFeature(d);
        sb.AppendLine("motor: " + (fo == null ? "null" : ((Feature)fo).GetTypeName2()) + ", unsur " + St.GetMotionFeaturesCount());
        if (fo != null) { try { ((Feature)fo).Name = motorName; } catch { } }
        St.SetDuration(dur);
        bool ok = St.Calculate();
        var t0 = DateTime.Now;
        // üst sınır: 180 s; aşılırsa yaz
        while (St.IsPlaying && (DateTime.Now - t0).TotalSeconds < 180) System.Threading.Thread.Sleep(100);
        sb.AppendLine("hesap " + ok + ", oynatma " + (DateTime.Now - t0).TotalSeconds.ToString("0.0") + " s, hâlâ oynuyor " + St.IsPlaying);
        St.Stop();
        return sb.ToString();
    }
    public double SetT(double t)
    {
        St.SetTime(t);
        // üst sınır: 50 tur × 50 ms
        for (int i = 0; i < 50 && Math.Abs(St.GetTime() - t) > 1e-6; i++) { System.Threading.Thread.Sleep(50); St.SetTime(t); }
        System.Threading.Thread.Sleep(50);
        return St.GetTime();
    }
    public object MotionFeature(int i) { object[] a = (object[])St.GetMotionFeatures(); return a == null || a.Length <= i ? null : a[i]; }
    public bool SaveAvi(string path)
    {
        MotionStudyManager msm = (MotionStudyManager)Doc.Extension.GetMotionStudyManager();
        AVIParameter p = msm.CreateAVIParameter();
        return St.SaveToAVI(path, p);
    }
    public bool ModelTab() { return ((ModelViewManager)Doc.ModelViewManager).ActivateModelTab(); }

    public string RotaryReplace(object asm, object face, double ampRad, double freq, double dur, bool reverse, string motorName)
    {
        Doc = (ModelDoc2)asm; var sb = new StringBuilder();
        MotionStudyManager msm = (MotionStudyManager)Doc.Extension.GetMotionStudyManager();
        object[] names = (object[])msm.GetMotionStudyNames();
        St = msm.GetMotionStudy((string)names[0]); St.Activate();
        object[] fs = (object[])St.GetMotionFeatures();
        if (fs != null) foreach (object f in fs) { Doc.ClearSelection2(true); ((Feature)f).Select2(false, 0); Doc.EditDelete(); }
        Doc.ClearSelection2(true);
        sb.AppendLine("eski motorlar silindi, unsur " + St.GetMotionFeaturesCount());
        SimulationMotorFeatureData d = (SimulationMotorFeatureData)St.CreateDefinition(78);
        d.Location = face; d.DirectionReference = face; d.ReverseDirection = reverse;
        d.OscillatingMotor(ampRad, freq);
        object fo = St.CreateFeature(d);
        sb.AppendLine("motor: " + (fo == null ? "null" : ((Feature)fo).GetTypeName2()) + ", unsur " + St.GetMotionFeaturesCount());
        if (fo != null) { try { ((Feature)fo).Name = motorName; } catch { } }
        St.SetDuration(dur);
        bool ok = St.Calculate();
        var t0 = DateTime.Now;
        while (St.IsPlaying && (DateTime.Now - t0).TotalSeconds < 180) System.Threading.Thread.Sleep(100);
        sb.AppendLine("hesap " + ok + ", oynatma " + (DateTime.Now - t0).TotalSeconds.ToString("0.0") + " s");
        St.Stop();
        return sb.ToString();
    }

    public string UseStudy(object asm, string name)
    {
        Doc = (ModelDoc2)asm;
        MotionStudyManager msm = (MotionStudyManager)Doc.Extension.GetMotionStudyManager();
        St = msm.GetMotionStudy(name);
        return "etkin " + St.Activate() + ", unsur " + St.GetMotionFeaturesCount() + ", süre " + St.GetDuration();
    }
    public bool CalcWait()
    {
        bool ok = St.Calculate(); var t0 = DateTime.Now;
        while (St.IsPlaying && (DateTime.Now - t0).TotalSeconds < 120) System.Threading.Thread.Sleep(100);
        St.Stop(); return ok;
    }
    public string SumInfo(object d, int i) { return ((ModelDoc2)d).get_SummaryInfo(i); }

    public bool SetXf(object co, double[] a)
    {
        MathTransform t = (MathTransform)mu.CreateTransform(a);
        ((Component2)co).Transform2 = t; return true;
    }
    public bool RebuildMates(object asm) { return ((ModelDoc2)asm).Extension.Rebuild(4); }

    public string ClearStudy(object asm, string name)
    {
        Doc = (ModelDoc2)asm;
        MotionStudyManager msm = (MotionStudyManager)Doc.Extension.GetMotionStudyManager();
        St = msm.GetMotionStudy(name); St.Activate();
        object[] fs = (object[])St.GetMotionFeatures();
        if (fs != null) foreach (object f in fs) { Doc.ClearSelection2(true); ((Feature)f).Select2(false, 0); Doc.EditDelete(); }
        Doc.ClearSelection2(true);
        St.StudyType = 1;
        return "etüt unsuru " + St.GetMotionFeaturesCount();
    }
    // ---------------- Ölçüm ----------------
    public string Measure(string tag)
    {
        Doc.ForceRebuild3(false);
        PartDoc pd = (PartDoc)Doc;
        object[] bodies = (object[])pd.GetBodies2((int)swBodyType_e.swSolidBody, true);
        int nb = bodies == null ? 0 : bodies.Length;
        double[] mp = (double[])Doc.GetMassProperties();
        double x0 = 1e9, y0 = 1e9, z0 = 1e9, x1 = -1e9, y1 = -1e9, z1 = -1e9;
        if (bodies != null) foreach (object ob in bodies)
            {
                Body2 bd = (Body2)ob; double px, py, pz;
                bd.GetExtremePoint(1, 0, 0, out px, out py, out pz); if (px > x1) x1 = px;
                bd.GetExtremePoint(-1, 0, 0, out px, out py, out pz); if (px < x0) x0 = px;
                bd.GetExtremePoint(0, 1, 0, out px, out py, out pz); if (py > y1) y1 = py;
                bd.GetExtremePoint(0, -1, 0, out px, out py, out pz); if (py < y0) y0 = py;
                bd.GetExtremePoint(0, 0, 1, out px, out py, out pz); if (pz > z1) z1 = pz;
                bd.GetExtremePoint(0, 0, -1, out px, out py, out pz); if (pz < z0) z0 = pz;
            }
        double i3 = IN * IN * IN, i2 = IN * IN;
        string s = tag + ": gövde " + nb;
        if (mp != null)
            s += string.Format(" | V {0:0.0000} in3 | A {1:0.000} in2 | CoM ({2:0.0000}, {3:0.0000}, {4:0.0000})", mp[3] / i3, mp[4] / i2, mp[0] / IN, mp[1] / IN, mp[2] / IN);
        s += string.Format(" | X {0:0.0000}..{1:0.0000} Y {2:0.0000}..{3:0.0000} Z {4:0.0000}..{5:0.0000}", x0 / IN, x1 / IN, y0 / IN, y1 / IN, z0 / IN, z1 / IN);
        Lg(s);
        return s;
    }
    public double[] MassIn()
    {
        Doc.ForceRebuild3(false);
        double[] m = (double[])Doc.GetMassProperties();
        double i3 = IN * IN * IN;
        return new double[] { m[0] / IN, m[1] / IN, m[2] / IN, m[3] / i3, m[4] / (IN * IN) };
    }
    public string BodyBoxes()
    {
        PartDoc pd = (PartDoc)Doc; var sb = new StringBuilder();
        object[] bodies = (object[])pd.GetBodies2((int)swBodyType_e.swSolidBody, true);
        if (bodies != null) foreach (object ob in bodies)
            {
                Body2 bd = (Body2)ob; double[] b = (double[])bd.GetBodyBox();
                sb.AppendLine(string.Format("  {0}: X {1:0.###}..{2:0.###} Y {3:0.###}..{4:0.###} Z {5:0.###}..{6:0.###}", bd.Name, b[0] / IN, b[3] / IN, b[1] / IN, b[4] / IN, b[2] / IN, b[5] / IN));
            }
        return sb.ToString();
    }
    public int FaceCount()
    {
        PartDoc pd = (PartDoc)Doc; int n = 0;
        object[] bodies = (object[])pd.GetBodies2((int)swBodyType_e.swSolidBody, true);
        if (bodies != null) foreach (object ob in bodies) n += ((Body2)ob).GetFaceCount();
        return n;
    }
    public string Tree()
    {
        var sb = new StringBuilder();
        Feature f = (Feature)Doc.FirstFeature();
        bool started = false;
        while (f != null)
        {
            string tn = f.GetTypeName2();
            if (f == PRight) started = true;
            else if (started && tn != "OriginProfileFeature" && tn != "MaterialFolder")
            {
                bool w; int e = f.GetErrorCode2(out w);
                sb.AppendLine("  " + f.Name + " [" + tn + "] hata " + e + (w ? " uyarı" : ""));
            }
            f = (Feature)f.GetNextFeature();
        }
        return sb.ToString();
    }
}
