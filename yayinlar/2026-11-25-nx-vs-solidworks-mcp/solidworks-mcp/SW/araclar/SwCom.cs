using System;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Runtime.InteropServices.ComTypes;

public static class Sw
{
    [DllImport("ole32.dll")] static extern int GetRunningObjectTable(int r, out IRunningObjectTable p);
    [DllImport("ole32.dll")] static extern int CreateBindCtx(int r, out IBindCtx p);

    public static object App()
    {
        IRunningObjectTable rot; GetRunningObjectTable(0, out rot);
        IEnumMoniker e; rot.EnumRunning(out e);
        var m = new IMoniker[1]; IBindCtx c; CreateBindCtx(0, out c);
        while (e.Next(1, m, IntPtr.Zero) == 0)
        {
            string n; m[0].GetDisplayName(c, null, out n);
            if (n.StartsWith("SolidWorks_PID_")) { object o; rot.GetObject(m[0], out o); return o; }
        }
        throw new Exception("SolidWorks ROT girdisi yok");
    }

    public static object Call(object o, string name, params object[] args)
    {
        return o.GetType().InvokeMember(name, BindingFlags.InvokeMethod, null, o, args);
    }

    public static bool SelectEdge(object ext, double x, double y, double z, bool append)
    {
        object r = ext.GetType().InvokeMember("SelectByID2", BindingFlags.InvokeMethod, null, ext,
            new object[] { "", "EDGE", x, y, z, append, 1, new DispatchWrapper(null), 0 });
        return (bool)r;
    }

    public static bool DeleteFeature(object doc, string name)
    {
        object feat = Call(doc, "FeatureByName", name);
        if (feat == null) return false;
        Call(feat, "Select2", false, 0);
        object ext = Get(doc, "Extension");
        return (bool)Call(ext, "DeleteSelection2", 0);
    }

    public static object Fillet(object fm, double radius)
    {
        return fm.GetType().InvokeMember("FeatureFillet3", BindingFlags.InvokeMethod, null, fm,
            new object[] { 195, radius, 0, 0, null, null, null });
    }

    // Selects straight edges parallel to Z whose X/Y lies at the plate's outer corners.
    public static int SelectCornerEdges(object doc, double halfX, double halfY)
    {
        object bodies = Call(doc, "GetBodies2", 0, true);
        int count = 0;
        foreach (object body in (object[])bodies)
        {
            foreach (object edge in (object[])Call(body, "GetEdges"))
            {
                object sv = Call(edge, "GetStartVertex");
                object ev = Call(edge, "GetEndVertex");
                if (sv == null || ev == null) continue;
                double[] a = (double[])Call(sv, "GetPoint");
                double[] b = (double[])Call(ev, "GetPoint");
                bool vertical = Math.Abs(a[0] - b[0]) < 1e-7 && Math.Abs(a[1] - b[1]) < 1e-7 && Math.Abs(a[2] - b[2]) > 1e-6;
                bool corner = Math.Abs(Math.Abs(a[0]) - halfX) < 1e-6 && Math.Abs(Math.Abs(a[1]) - halfY) < 1e-6;
                if (vertical && corner)
                {
                    edge.GetType().InvokeMember("Select4", BindingFlags.InvokeMethod, null, edge, new object[] { true, new DispatchWrapper(null) });
                    count++;
                }
            }
        }
        return count;
    }

    static readonly object NoData = new DispatchWrapper(null);

    public static void Sel(object entity, bool append)
    {
        entity.GetType().InvokeMember("Select4", BindingFlags.InvokeMethod, null, entity, new object[] { append, NoData });
    }

    // Annotations (dimensions, notes) are selected with Select3, not Select4.
    public static bool SelAnn(object annotation, bool append)
    {
        // Select3 seçmiyor (resimde doğrulandı 2026-11-20); Select2(append, 0) çalışıyor.
        return (bool)annotation.GetType().InvokeMember("Select2", BindingFlags.InvokeMethod, null, annotation, new object[] { append, 0 });
    }

    public static bool SelectById(object doc, string name, string type, bool append)
    {
        object ext = Get(doc, "Extension");
        return (bool)ext.GetType().InvokeMember("SelectByID2", BindingFlags.InvokeMethod, null, ext,
            new object[] { name, type, 0.0, 0.0, 0.0, append, 0, NoData, 0 });
    }

    public static double Num(object o, string prop) { return Convert.ToDouble(Get(o, prop)); }

    public static string DimText(object dispDim)
    {
        if (dispDim == null) return "OLUSMADI";
        object dim = Call(dispDim, "GetDimension2", 0);
        return Get(dim, "FullName") + " = " + Math.Round(Convert.ToDouble(Get(dim, "SystemValue")) * 1000, 3) + " mm";
    }

    // Blind extruded cut of the selected sketch, depth in metres.
    public static object CutBlind(object doc, double depth)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureCut4", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, false, 0, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, false, false, true, false, false, false, 0, 0.0, false, false });
    }

    // Bounding box (xmin, ymin, xmax, ymax) of planar faces lying at height z (e.g. engraved letter floors).
    public static double[] FloorFacesBox(object doc, double z)
    {
        double[] r = { double.MaxValue, double.MaxValue, double.MinValue, double.MinValue };
        object bodies = Call(doc, "GetBodies2", 0, true);
        foreach (object body in (object[])bodies)
            foreach (object face in (object[])Call(body, "GetFaces"))
            {
                double[] b = (double[])Call(face, "GetBox");
                if (Math.Abs(b[2] - z) < 1e-6 && Math.Abs(b[5] - z) < 1e-6)
                {
                    r[0] = Math.Min(r[0], b[0]); r[1] = Math.Min(r[1], b[1]);
                    r[2] = Math.Max(r[2], b[3]); r[3] = Math.Max(r[3], b[4]);
                }
            }
        return r;
    }

    // Imports a neutral file (.x_t, .step, ...) with LoadFile4; returns the new ModelDoc2 or null.
    public static object Import(object app, string path, out int errors)
    {
        object[] args = { path, "r", new DispatchWrapper(null), 0 };
        var pm = new ParameterModifier(4); pm[3] = true;
        object doc = app.GetType().InvokeMember("LoadFile4", BindingFlags.InvokeMethod, null, app, args,
            new[] { pm }, null, null);
        errors = Convert.ToInt32(args[3]);
        return doc;
    }

    static string Mm(double v) { return (Math.Round(v * 1000, 3)).ToString(System.Globalization.CultureInfo.InvariantCulture); }
    static string Vec(double[] a, int i) { return Math.Round(a[i], 4) + "," + Math.Round(a[i + 1], 4) + "," + Math.Round(a[i + 2], 4); }
    static string Pt(double[] a, int i) { return Mm(a[i]) + "," + Mm(a[i + 1]) + "," + Mm(a[i + 2]); }

    // One line per face: surface type, defining parameters (mm), area and box.
    public static string DescribeFaces(object doc)
    {
        var sb = new System.Text.StringBuilder();
        object bodies = Call(doc, "GetBodies2", 0, true);
        int bi = 0;
        foreach (object body in (object[])bodies)
        {
            object[] faces = (object[])Call(body, "GetFaces");
            sb.AppendLine("GOVDE " + bi++ + ": " + faces.Length + " yuzey");
            int fi = 0;
            foreach (object face in faces)
            {
                object s = Call(face, "GetSurface");
                string d;
                if ((bool)Call(s, "IsPlane"))
                {
                    double[] p = (double[])Get(s, "PlaneParams");
                    d = "DUZLEM n=(" + Vec(p, 0) + ") p=(" + Pt(p, 3) + ")";
                }
                else if ((bool)Call(s, "IsCylinder"))
                {
                    double[] p = (double[])Get(s, "CylinderParams");
                    d = "SILINDIR o=(" + Pt(p, 0) + ") eksen=(" + Vec(p, 3) + ") R=" + Mm(p[6]);
                }
                else if ((bool)Call(s, "IsCone")) d = "KONI";
                else if ((bool)Call(s, "IsTorus")) d = "TORUS";
                else if ((bool)Call(s, "IsSphere")) d = "KURE";
                else d = "DIGER(" + Call(s, "Identity") + ")";
                double[] b = (double[])Call(face, "GetBox");
                double area = Convert.ToDouble(Call(face, "GetArea"));
                sb.AppendLine("  F" + fi++ + " " + d + " alan=" + Math.Round(area * 1e6, 2) + "mm2 kutu=(" + Pt(b, 0) + ")-(" + Pt(b, 3) + ")");
            }
        }
        return sb.ToString();
    }

    // Selects an entity with a selection mark (e.g. 4 = wrap sketch, 1 = wrap face).
    public static void SelMark(object doc, object entity, bool append, int mark)
    {
        object sm = Get(doc, "SelectionManager");
        object data = Call(sm, "CreateSelectData");
        Set(data, "Mark", mark);
        entity.GetType().InvokeMember("Select4", BindingFlags.InvokeMethod, null, entity, new object[] { append, data });
    }

    // Non-planar face with the highest (or lowest) Z extent — e.g. the top skin of a wavy plate.
    public static object ExtremeCurvedFace(object doc, bool top)
    {
        object best = null; double bestZ = top ? double.MinValue : double.MaxValue;
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object face in (object[])Call(body, "GetFaces"))
            {
                if ((bool)Call(Call(face, "GetSurface"), "IsPlane")) continue;
                double[] b = (double[])Call(face, "GetBox");
                double z = top ? b[5] : b[2];
                if (top ? z > bestZ : z < bestZ) { bestZ = z; best = face; }
            }
        return best;
    }

    // Wrap the mark-4 sketch onto the mark-1 face. type: 0 emboss, 1 engrave, 2 scribe; method 0 analytical.
    public static object Wrap(object doc, int type, double thickness, bool reverse)
    {
        object fm = Get(doc, "FeatureManager");
        return Call(fm, "InsertWrapFeature2", type, thickness, reverse, 0, 0);
    }

    // Like SelectPlanarFace, but when several faces match, picks the one whose box contains (px,py,pz).
    public static bool SelectPlanarFaceAt(object doc, double nx, double ny, double nz, double d, double px, double py, double pz, bool append)
    {
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object face in (object[])Call(body, "GetFaces"))
            {
                object s = Call(face, "GetSurface");
                if (!(bool)Call(s, "IsPlane")) continue;
                double[] p = (double[])Get(s, "PlaneParams");
                double sense = (bool)Get(face, "FaceInSurfaceSense") ? -1 : 1;
                if (Math.Abs(p[0] * sense - nx) > 1e-6 || Math.Abs(p[1] * sense - ny) > 1e-6 || Math.Abs(p[2] * sense - nz) > 1e-6) continue;
                if (Math.Abs(p[3] * nx + p[4] * ny + p[5] * nz - d) > 1e-7) continue;
                double[] b = (double[])Call(face, "GetBox");
                double t = 1e-6;
                if (px < b[0] - t || px > b[3] + t || py < b[1] - t || py > b[4] + t || pz < b[2] - t || pz > b[5] + t) continue;
                Sel(face, append);
                return true;
            }
        return false;
    }

    // Custom property raw value and resolved value: "raw -> resolved".
    public static string GetProp(object cpm, string name)
    {
        object[] args = { name, false, "", "" };
        var pm = new ParameterModifier(4); pm[2] = true; pm[3] = true;
        cpm.GetType().InvokeMember("Get4", BindingFlags.InvokeMethod, null, cpm, args, new[] { pm }, null, null);
        return args[2] + " -> " + args[3];
    }

    // (2026-11-24 kod turu Y4; 102-04-007.) GetProp'un "ham -> çözülmüş" metnini bölmeden ayrı okur (ham değerde " -> " geçerse
    // -split yanlış bölerdi). Aynı Get4(ad, false, ham, çözülmüş) çağrısı; özellik yoksa "" döner. GetProp aynen kaldı.
    // SINANDI (2026-11-24 kod turu, KT_SwCom): şablonun 'Malzeme'si Raw '"SW-Malzeme@<dosya>"' (tırnaklı), Resolved 'Malzeme <belirli değil>';
    // üç özellikte GetProp = Raw + " -> " + Resolved; 'a -> b' değeri bölünmeden döndü (eski -split yolu 'a' verirdi); olmayan özellik "".
    public static string GetPropRaw(object cpm, string name) { string r, v; GetPropParts(cpm, name, out r, out v); return r; }
    public static string GetPropResolved(object cpm, string name) { string r, v; GetPropParts(cpm, name, out r, out v); return v; }

    static void GetPropParts(object cpm, string name, out string raw, out string resolved)
    {
        object[] args = { name, false, "", "" };
        var pm = new ParameterModifier(4); pm[2] = true; pm[3] = true;
        cpm.GetType().InvokeMember("Get4", BindingFlags.InvokeMethod, null, cpm, args, new[] { pm }, null, null);
        raw = Convert.ToString(args[2]); resolved = Convert.ToString(args[3]);
    }

    // Adds or replaces a text custom property (swCustomInfoText = 30, swCustomPropertyReplaceValue = 2).
    public static int SetProp(object cpm, string name, string value)
    {
        return Convert.ToInt32(Call(cpm, "Add3", name, 30, value, 2));
    }

    // Selects (appends) edges whose geometry lies inside the box (metres).
    // kind: 0 = any, 1 = straight line, 2 = circle/arc, 3 = any except full circles (e.g. skip hole rims).
    // For lines/arcs both end vertices must be inside;
    // for full circles (no vertices) the centre must be inside. Returns the number selected.
    public static int SelectEdgesInBox(object doc, double x0, double y0, double z0, double x1, double y1, double z1, int kind)
    {
        int n = 0; const double t = 1e-6;
        Func<double[], bool> inBox = p => p[0] >= x0 - t && p[0] <= x1 + t && p[1] >= y0 - t && p[1] <= y1 + t && p[2] >= z0 - t && p[2] <= z1 + t;
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object edge in (object[])Call(body, "GetEdges"))
            {
                object c = Call(edge, "GetCurve");
                bool isLine = (bool)Call(c, "IsLine"), isCircle = (bool)Call(c, "IsCircle");
                if (kind == 1 && !isLine) continue;
                if (kind == 2 && !isCircle) continue;
                object sv = Call(edge, "GetStartVertex"), ev = Call(edge, "GetEndVertex");
                bool ok;
                if (sv == null || ev == null)
                {
                    if (!isCircle || kind == 3) continue;
                    double[] cp = (double[])Get(c, "CircleParams");
                    ok = inBox(new[] { cp[0], cp[1], cp[2] });
                }
                else ok = inBox((double[])Call(sv, "GetPoint")) && inBox((double[])Call(ev, "GetPoint"));
                if (!ok) continue;
                Sel(edge, true); n++;
            }
        return n;
    }

    // Returns the circular edge with centre (cx,cy,cz) and radius r (metres), or null.
    public static object FindCircularEdge(object doc, double cx, double cy, double cz, double r)
    {
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object edge in (object[])Call(body, "GetEdges"))
            {
                object c = Call(edge, "GetCurve");
                if (!(bool)Call(c, "IsCircle")) continue;
                double[] p = (double[])Get(c, "CircleParams"); // cx,cy,cz, ax,ay,az, r
                if (Math.Abs(p[0] - cx) < 1e-6 && Math.Abs(p[1] - cy) < 1e-6 && Math.Abs(p[2] - cz) < 1e-6 && Math.Abs(p[6] - r) < 1e-6)
                    return edge;
            }
        return null;
    }

    // Boss extrusion of the selected sketch. endCond: 0 = blind, 6 = mid plane.
    public static object Extrude(object doc, int endCond, double depth)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureExtrusion3", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, false, endCond, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, true, false, true, 0, 0.0, false });
    }

    // Boss extrusion that starts at an offset from the sketch plane (swStartOffset = 3). Lengths in metres.
    public static object ExtrudeOffset(object doc, double startOffset, double depth)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureExtrusion3", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, false, 0, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, true, false, true, 3, startOffset, false });
    }

    // Boss extrusion with draft. angleRad > 0; outward=false drafts inward (section shrinks). endCond: 0 = blind.
    public static object ExtrudeDraft(object doc, int endCond, double depth, double angleRad, bool outward, bool reverse = false)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureExtrusion3", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, reverse, endCond, 0, depth, 0.0, true, false, outward, false, angleRad, 0.0,
            false, false, false, false, true, false, true, 0, 0.0, false });
    }

    // Move/Copy Body on the first body: translate (m) and rotate (rad) about point (px,py,pz). Use separate calls for rotate and translate.
    public static object MoveBody(object doc, double tx, double ty, double tz, double px, double py, double pz, double rx, double ry, double rz)
    {
        object[] bodies = (object[])Call(doc, "GetBodies2", 0, true);
        object sm = Get(doc, "SelectionManager");
        object sd = Call(sm, "CreateSelectData");
        Set(sd, "Mark", 1);
        Call(doc, "ClearSelection2", true);
        Call(bodies[0], "Select2", false, sd);
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("InsertMoveCopyBody2", BindingFlags.InvokeMethod, null, fm,
            new object[] { tx, ty, tz, 0.0, px, py, pz, rx, ry, rz, false, 1 }); // 4th = TransDist (unused)
    }

    // 45° angle-distance chamfer on the currently selected edges. dist in metres.
    // (Verified: Options=4, ChamferType=1 changes the volume; Options=0 + EqualDistance(4) created an empty feature.)
    public static object Chamfer(object doc, double dist)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("InsertFeatureChamfer", BindingFlags.InvokeMethod, null, fm,
            new object[] { 4, 1, dist, Math.PI / 4, dist, 0.0, 0.0, 0.0 });
    }


    // Full 360° revolved CUT of the selected sketch (axis = centerline).
    public static object RevolveCut(object doc)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureRevolve2", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, true, false, true, false, false, 0, 0, 2 * Math.PI, 0.0, false, false, 0.0, 0.0, 0, 0.0, 0.0, true, false, true });
    }

    // Extruded boss starting at an offset plane, either direction. reverse flips direction. Lengths in metres.
    public static object ExtrudeEx(object doc, int endCond, double depth, bool reverse, double startOffset)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureExtrusion3", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, reverse, endCond, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, true, false, true, startOffset > 0 ? 3 : 0, startOffset, false });
    }

    // Full 360° revolve of the selected sketch (axis = the sketch's centerline).
    public static object Revolve(object doc)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureRevolve2", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, true, false, false, false, false, 0, 0, 2 * Math.PI, 0.0, false, false, 0.0, 0.0, 0, 0.0, 0.0, true, false, true });
    }

    // Extruded cut of the selected sketch. endCond: 0 = blind, 1 = through all.
    // reverseDir reverses the cut direction (FeatureCut4 "Dir"). NOTE: FeatureCut4's 2nd argument
    // ("Flip") flips the side to cut, i.e. it removes everything OUTSIDE the profile; keep it false.
    public static object Cut(object doc, int endCond, double depth, bool reverseDir)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureCut4", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, reverseDir, endCond, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, false, false, true, false, false, false, 0, 0.0, false, false });
    }

    // Reference plane at a distance from the selected plane. flip puts it on the other side.
    public static object OffsetPlane(object doc, double distance, bool flip)
    {
        object fm = Get(doc, "FeatureManager");
        int constraint = 8 | (flip ? 256 : 0); // swRefPlaneReferenceConstraint_Distance (+ OptionFlip)
        return fm.GetType().InvokeMember("InsertRefPlane", BindingFlags.InvokeMethod, null, fm,
            new object[] { constraint, distance, 0, 0.0, 0, 0.0 });
    }

    // Converts a model point (metres) into the active sketch's 2D coordinates.
    public static double[] ToSketch(object app, object sketch, double x, double y, double z)
    {
        object mu = Call(app, "GetMathUtility");
        object pt = Call(mu, "CreatePoint", new double[] { x, y, z });
        object xf = Get(sketch, "ModelToSketchTransform");
        object r = Call(pt, "MultiplyTransform", xf);
        return (double[])Get(r, "ArrayData");
    }

    // Renames a dimension, e.g. RenameDim(doc, "D1@Mil Profili", "GobekCap"). Returns the new full name.
    public static string RenameDim(object doc, string fullName, string newName)
    {
        object dim = Call(doc, "Parameter", fullName);
        if (dim == null) return "BULUNAMADI: " + fullName;
        Set(dim, "Name", newName);
        return (string)Get(dim, "FullName");
    }

    // Lists every dimension of a feature (and of its sketch) as "FullName = value mm".
    // (2026-11-24 kod turu Y4, DAVRANIŞ DEĞİŞİKLİĞİ; 502-05-017-150ml.) Tamsayı ölçü (COM Dimension.GetType() = 2,
    // swDimensionParamTypeInteger; desen adedi) ×1000 basılmaz: '20000' yerine '20'. Doğrusal (0) ve açı (1) ölçüleri eskisi gibi
    // SystemValue × 1000 (açı radyan × 1000; değişmedi). Tip okunamazsa eski davranış. SINANDI (2026-11-24 kod turu, KT_SwCom): doğrusal
    // desende D1 adet tip 2 → '3' (eski '3000'), D3 aralık tip 0 → '20' (eskiyle aynı); gövde ve delik unsurlarında çıktı eskiyle aynı.
    public static string FeatureDims(object doc, string featureName)
    {
        var sb = new System.Text.StringBuilder();
        object feat = Call(doc, "FeatureByName", featureName);
        if (feat == null) return "Unsur yok: " + featureName;
        object dd = Call(feat, "GetFirstDisplayDimension");
        while (dd != null)
        {
            object dim = Call(dd, "GetDimension2", 0);
            double sv = Convert.ToDouble(Get(dim, "SystemValue"));
            int tip = -1;
            try { tip = Convert.ToInt32(Call(dim, "GetType")); } catch { }
            sb.AppendLine("  " + Get(dim, "FullName") + " = " + (tip == 2 ? Math.Round(sv, 3) : Math.Round(sv * 1000, 3)));
            dd = Call(feat, "GetNextDisplayDimension", dd);
        }
        return sb.ToString();
    }

    // Selects the planar face whose outward normal is (nx,ny,nz) and which lies at signed distance d
    // (metres) along that normal from the origin. Returns true when exactly one face matched.
    public static bool SelectPlanarFace(object doc, double nx, double ny, double nz, double d, bool append)
    {
        object match = null; int count = 0;
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object face in (object[])Call(body, "GetFaces"))
            {
                object s = Call(face, "GetSurface");
                if (!(bool)Call(s, "IsPlane")) continue;
                double[] p = (double[])Get(s, "PlaneParams");
                double sense = (bool)Get(face, "FaceInSurfaceSense") ? -1 : 1;
                double fx = p[0] * sense, fy = p[1] * sense, fz = p[2] * sense;
                if (Math.Abs(fx - nx) > 1e-6 || Math.Abs(fy - ny) > 1e-6 || Math.Abs(fz - nz) > 1e-6) continue;
                double dist = p[3] * nx + p[4] * ny + p[5] * nz;
                if (Math.Abs(dist - d) > 1e-7) continue;
                match = face; count++;
            }
        if (count != 1) return false;
        Sel(match, append);
        return true;
    }

    // Ölçü ekler, değerini yazar ve adlandırır (tek çağrı). AÇIK TASLAKTA çağrılır.
    // a, b: ölçülecek taslak varlıkları (çizgi, nokta, daire; b null olabilir). kind: 'a' AddDimension2 (hizalı/çap/açı), 'h' yatay, 'v' dikey.
    // tx, ty: yazı konumu (TASLAK koordinatı, m; Ön Düzlem'e paralel taslakta model X/Y ile aynı). value: m veya rad. name: "Genislik" ("" → adlandırma yok).
    // Ölçü geometriyi ÖLÇER; değer sonra yazılır ve geometri ona göre değişir. Dönen: tam ad ("Genislik@Çizim1") veya hata metni.
    public static string Dim(object app, object doc, object a, object b, char kind, double tx, double ty, double value, string name)
    {
        bool tog = (bool)Call(app, "GetUserPreferenceToggle", 10);
        Call(app, "SetUserPreferenceToggle", 10, false);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, a, false, 0);
        if (b != null) SelMarked(doc, b, true, 0);
        object sk = Call(doc, "GetActiveSketch2");
        double[] m = sk == null ? new double[] { tx, ty, 0 } : SketchToModel(sk, tx, ty);
        string meth = kind == 'h' ? "AddHorizontalDimension2" : kind == 'v' ? "AddVerticalDimension2" : "AddDimension2";
        object dd = Call(doc, meth, m[0], m[1], m[2]);
        Call(app, "SetUserPreferenceToggle", 10, tog);
        Call(doc, "ClearSelection2", true);
        if (dd == null) return "ÖLÇÜ EKLENEMEDİ";
        object dim = Call(dd, "GetDimension2", 0);
        Call(dim, "SetSystemValue3", value, 1, null);
        if (!string.IsNullOrEmpty(name)) Set(dim, "Name", name);
        return (string)Get(dim, "FullName");
    }

    // Döndürme profilinde çap ölçüsü: çizgi (veya nokta) a ile merkez çizgisi axis arasında; Diametric = true, değer ÇAP (m).
    public static string DimDiameter(object app, object doc, object a, object axis, double tx, double ty, double diameter, string name)
    {
        bool tog = (bool)Call(app, "GetUserPreferenceToggle", 10);
        Call(app, "SetUserPreferenceToggle", 10, false);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, a, false, 0);
        SelMarked(doc, axis, true, 0);
        object sk = Call(doc, "GetActiveSketch2");
        double[] m = sk == null ? new double[] { tx, ty, 0 } : SketchToModel(sk, tx, ty);
        object dd = Call(doc, "AddDimension2", m[0], m[1], m[2]);
        Call(app, "SetUserPreferenceToggle", 10, tog);
        Call(doc, "ClearSelection2", true);
        if (dd == null) return "ÇAP ÖLÇÜSÜ EKLENEMEDİ";
        Set(dd, "Diametric", true);
        object dim = Call(dd, "GetDimension2", 0);
        Call(dim, "SetSystemValue3", diameter, 1, null);
        if (!string.IsNullOrEmpty(name)) Set(dim, "Name", name);
        return (string)Get(dim, "FullName");
    }

    // (Eklendi 2026-11-22, 501-03-016 testindeki CapOlcu.) DimDiameter'ın denetimli sürümü. a YARDIMCI çizgiyse onun yerine
    // başlangıç NOKTASI ölçülür (iki yardımcı çizgi arasında Diametric uygulanmadı, değer yarıçap olarak yazıldı, taslak durumu 5 oldu).
    // Ölçü sıfırsa (nokta eksen üzerinde), Diametric'ten sonra değer iki katına çıkmazsa veya ölçü bağımlıysa (DrivenState = 1) DEĞER YAZILMAZ, hata metni döner;
    // o ölçüyü sil, başka uç noktadan yeniden ekle. Başarıda tam ad döner. Eksene paralel çizgide uçların ikisi de aynı çapı verir.
    public static string DimDiameter2(object app, object doc, object a, object axis, double tx, double ty, double diameter, string name)
    {
        object pick = a;
        try { if ((bool)Get(a, "ConstructionGeometry")) pick = Call(a, "GetStartPoint2"); } catch { }   // nokta ise özellik yok
        bool tog = (bool)Call(app, "GetUserPreferenceToggle", 10);
        Call(app, "SetUserPreferenceToggle", 10, false);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, pick, false, 0);
        SelMarked(doc, axis, true, 0);
        object sk = Call(doc, "GetActiveSketch2");
        double[] m = sk == null ? new double[] { tx, ty, 0 } : SketchToModel(sk, tx, ty);
        object dd = Call(doc, "AddDimension2", m[0], m[1], m[2]);
        Call(app, "SetUserPreferenceToggle", 10, tog);
        Call(doc, "ClearSelection2", true);
        if (dd == null) return "ÇAP ÖLÇÜSÜ EKLENEMEDİ";
        object dim = Call(dd, "GetDimension2", 0);
        double v0 = Convert.ToDouble(Get(dim, "SystemValue"));
        Set(dd, "Diametric", true);
        double v1 = Convert.ToDouble(Get(dim, "SystemValue"));
        string ad = (string)Get(dim, "FullName");
        if (Math.Abs(v0) < 1e-9 || Math.Abs(v1 - 2 * v0) > 1e-7)
            return "ÇAP OLMADI: Diametric uygulanmadı (" + ad + " ilk " + Math.Round(v0 * 1000, 4) + ", sonra " + Math.Round(v1 * 1000, 4) + "); değer yazılmadı";
        int ds = 2;
        try { ds = Convert.ToInt32(Get(dim, "DrivenState")); } catch { }
        if (ds == 1) return "BAĞIMLI ÖLÇÜ (DrivenState = 1): " + ad + "; değer yazılmadı, ölçüyü sil ve başka uç noktadan ekle";
        Call(dim, "SetSystemValue3", diameter, 1, null);
        if (!string.IsNullOrEmpty(name)) Set(dim, "Name", name);
        return (string)Get(dim, "FullName");
    }

    // Taslak (m) → model koordinatı (AddDimension2 yazı konumu model koordinatı ister).
    public static double[] SketchToModel(object sk, double x, double y)
    {
        double[] a = (double[])Get(Get(sk, "ModelToSketchTransform"), "ArrayData");
        double sc = a[12] == 0 ? 1 : a[12];
        double px = (x - a[9]) / sc, py = (y - a[10]) / sc, pz = (0 - a[11]) / sc;
        // dönme ortonormal: ters = devrik (satır vektörü düzeninde p_model = p_sk · Rᵀ)
        return new double[] { px * a[0] + py * a[1] + pz * a[2], px * a[3] + py * a[4] + pz * a[5], px * a[6] + py * a[7] + pz * a[8] };
    }

    // Bir taslaktaki serbest noktaları orijinden yatay + dikey ölçüyle tanımlar (delik konum taslağı gibi).
    // Orijin üzerindeki eksende kalan nokta için ölçü yerine yatay/dikey hizalama ilişkisi verilir. Ölçü adları: prefix + "X1", "Y1"...
    // Tasarım amacı taşımaz (her nokta orijine bağlanır); simetri/eşit aralık gerekiyorsa taslak.md "Kalıplar" yolunu kullan.
    public static string DimPointsFromOrigin(object app, object doc, object sketchFeat, string prefix)
    {
        var sb = new System.Text.StringBuilder();
        object sk = Call(sketchFeat, "GetSpecificFeature2");
        Call(doc, "ClearSelection2", true);
        Call(sketchFeat, "Select2", false, 0);
        Call(doc, "EditSketch");
        object[] pts = (object[])Call(sk, "GetSketchPoints2");
        object ext = Get(doc, "Extension");
        int i = 0;
        foreach (object p in pts)
        {
            i++;
            double x = Convert.ToDouble(Get(p, "X")), y = Convert.ToDouble(Get(p, "Y"));
            if (Math.Abs(x) < 1e-9 && Math.Abs(y) < 1e-9) { OrgRel(doc, ext, p, "sgCOINCIDENT"); continue; }
            if (Math.Abs(x) < 1e-9) OrgRel(doc, ext, p, "sgVERTICALPOINTS2D");
            else sb.Append(DimToOrigin(app, doc, ext, p, 'h', x / 2, y + Math.Sign(y == 0 ? 1 : y) * 0.008, Math.Abs(x), prefix + "X" + i)).Append("; ");
            if (Math.Abs(y) < 1e-9) OrgRel(doc, ext, p, "sgHORIZONTALPOINTS2D");
            else sb.Append(DimToOrigin(app, doc, ext, p, 'v', x + Math.Sign(x == 0 ? 1 : x) * 0.008, y / 2, Math.Abs(y), prefix + "Y" + i)).Append("; ");
        }
        sb.Append("durum " + Call(sk, "GetConstrainedStatus"));
        Call(doc, "InsertSketch2", true);
        Call(doc, "ForceRebuild3", false);
        return sb.ToString();
    }

    static void OrgRel(object doc, object ext, object p, string rel)
    {
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, p, false, 0);
        Call(ext, "SelectByID2", "Point1@Orijin", "EXTSKETCHPOINT", 0.0, 0.0, 0.0, true, 0, new System.Runtime.InteropServices.DispatchWrapper(null), 0);
        Call(doc, "SketchAddConstraints", rel);
    }

    // Taslak noktası p ile orijin arasında yatay ('h') veya dikey ('v') ölçü; ext = doc.Extension. Yazı konumu taslak koordinatı.
    public static string DimToOrigin(object app, object doc, object ext, object p, char kind, double tx, double ty, double value, string name)
    {
        bool tog = (bool)Call(app, "GetUserPreferenceToggle", 10);
        Call(app, "SetUserPreferenceToggle", 10, false);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, p, false, 0);
        Call(ext, "SelectByID2", "Point1@Orijin", "EXTSKETCHPOINT", 0.0, 0.0, 0.0, true, 0, new System.Runtime.InteropServices.DispatchWrapper(null), 0);
        object sk = Call(doc, "GetActiveSketch2");
        double[] m = SketchToModel(sk, tx, ty);
        object dd = Call(doc, kind == 'h' ? "AddHorizontalDimension2" : "AddVerticalDimension2", m[0], m[1], m[2]);
        Call(app, "SetUserPreferenceToggle", 10, tog);
        if (dd == null) return name + " EKLENEMEDİ";
        object dim = Call(dd, "GetDimension2", 0);
        Call(dim, "SetSystemValue3", value, 1, null);
        Set(dim, "Name", name);
        return name + "=" + Math.Round(value * 1000, 3);
    }

    // Orijine merkezli, tam tanımlı dikdörtgen (AÇIK TASLAKTA; taslak düzlemi orijinden geçmeli).
    // 4 çizgi + köşe birleştirme + yatay/dikey + yardımcı köşegen (orta noktası orijinde) + genişlik/yükseklik ölçüsü → durum 3.
    // CreateCenterRectangle yerine kullan (köşeleri mevcut geometriye yapışıp çözümsüz kalabiliyor).
    // Dönen: [alt, sağ, üst, sol, köşegen] çizgileri. log: ölçü adları ve taslak durumu.
    public static object[] CenterRect(object app, object doc, double w, double h, string wName, string hName, out string log)
    {
        object skm = Get(doc, "SketchManager");
        double x = w / 2, y = h / 2;
        Set(skm, "AddToDB", true);
        object l1 = Call(skm, "CreateLine", -x, -y, 0.0, x, -y, 0.0);
        object l2 = Call(skm, "CreateLine", x, -y, 0.0, x, y, 0.0);
        object l3 = Call(skm, "CreateLine", x, y, 0.0, -x, y, 0.0);
        object l4 = Call(skm, "CreateLine", -x, y, 0.0, -x, -y, 0.0);
        object dg = Call(skm, "CreateLine", -x, -y, 0.0, x, y, 0.0);
        Set(skm, "AddToDB", false);
        Set(dg, "ConstructionGeometry", true);
        object[] L = { l1, l2, l3, l4 };
        for (int i = 0; i < 4; i++) Rel2(doc, "sgMERGEPOINTS", Call(L[i], "GetEndPoint2"), Call(L[(i + 1) % 4], "GetStartPoint2"));
        Rel2(doc, "sgMERGEPOINTS", Call(dg, "GetStartPoint2"), Call(l1, "GetStartPoint2"));
        Rel2(doc, "sgMERGEPOINTS", Call(dg, "GetEndPoint2"), Call(l3, "GetStartPoint2"));
        Rel1(doc, "sgHORIZONTAL2D", l1); Rel1(doc, "sgHORIZONTAL2D", l3);
        Rel1(doc, "sgVERTICAL2D", l2); Rel1(doc, "sgVERTICAL2D", l4);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, dg, false, 0);
        Call(Get(doc, "Extension"), "SelectByID2", "Point1@Orijin", "EXTSKETCHPOINT", 0.0, 0.0, 0.0, true, 0, new System.Runtime.InteropServices.DispatchWrapper(null), 0);
        Call(doc, "SketchAddConstraints", "sgATMIDDLE");
        string a = Dim(app, doc, l3, null, 'a', 0, y + 0.01, w, wName);
        string b = Dim(app, doc, l2, null, 'a', x + 0.01, 0, h, hName);
        object sk = Call(doc, "GetActiveSketch2");
        log = a + "; " + b + "; durum " + (sk == null ? "?" : Call(sk, "GetConstrainedStatus").ToString());
        return new object[] { l1, l2, l3, l4, dg };
    }

    // (2026-11-24 kod turu Y4; 106-02-004.) Kullanıcının arayüz merkez dikdörtgeni kalıbı: 4 kenar + 2 YARDIMCI köşegen + merkez noktası.
    // Orijinal (106-02-004 Çizim1): 6 çizgi (2'si yardımcı); ilişkiler yatay 2, dikey 2, çakışık 3 (merkez noktası iki köşegende ve orijinde;
    // Agac dökümü rel{R1:2 R4:2 R5:2 R9:3}). CenterRect (tek köşegen, sgATMIDDLE) aynen kaldı. AÇIK TASLAKTA; taslak düzlemi orijinden
    // geçmeli. Genişlik / yükseklik ölçüsü → durum 3. Dönen: [alt, sağ, üst, sol, köşegen1 (sol alt → sağ üst), köşegen2 (sağ alt → sol üst),
    // merkez noktası] ya da null. log: ölçü adları ve taslak durumu. SINANDI (2026-11-24 kod turu, KT_SwCom): 100 × 60 → durum 3,
    // Agac dökümü seg{çizgi:6 yardımcı:2} rel{R1:2 R4:2 R5:2 R9:3} (106-02-004 Çizim1 ile aynı); Genislik 140 → kutu ±70, ortalı kaldı.
    public static object[] CenterRect2(object app, object doc, double w, double h, string wName, string hName, out string log)
    {
        object skm = Get(doc, "SketchManager");
        double x = w / 2, y = h / 2;
        Set(skm, "AddToDB", true);
        object l1 = Call(skm, "CreateLine", -x, -y, 0.0, x, -y, 0.0);
        object l2 = Call(skm, "CreateLine", x, -y, 0.0, x, y, 0.0);
        object l3 = Call(skm, "CreateLine", x, y, 0.0, -x, y, 0.0);
        object l4 = Call(skm, "CreateLine", -x, y, 0.0, -x, -y, 0.0);
        object d1 = Call(skm, "CreateLine", -x, -y, 0.0, x, y, 0.0);
        object d2 = Call(skm, "CreateLine", x, -y, 0.0, -x, y, 0.0);
        object cp = Call(skm, "CreatePoint", 0.0, 0.0, 0.0);
        Set(skm, "AddToDB", false);
        if (l1 == null || l2 == null || l3 == null || l4 == null || d1 == null || d2 == null || cp == null) { log = "çizim null"; return null; }
        Set(d1, "ConstructionGeometry", true);
        Set(d2, "ConstructionGeometry", true);
        object[] L = { l1, l2, l3, l4 };
        for (int i = 0; i < 4; i++) Rel2(doc, "sgMERGEPOINTS", Call(L[i], "GetEndPoint2"), Call(L[(i + 1) % 4], "GetStartPoint2"));
        Rel2(doc, "sgMERGEPOINTS", Call(d1, "GetStartPoint2"), Call(l1, "GetStartPoint2"));   // sol alt
        Rel2(doc, "sgMERGEPOINTS", Call(d1, "GetEndPoint2"), Call(l3, "GetStartPoint2"));     // sağ üst
        Rel2(doc, "sgMERGEPOINTS", Call(d2, "GetStartPoint2"), Call(l2, "GetStartPoint2"));   // sağ alt
        Rel2(doc, "sgMERGEPOINTS", Call(d2, "GetEndPoint2"), Call(l4, "GetStartPoint2"));     // sol üst
        Rel1(doc, "sgHORIZONTAL2D", l1); Rel1(doc, "sgHORIZONTAL2D", l3);
        Rel1(doc, "sgVERTICAL2D", l2); Rel1(doc, "sgVERTICAL2D", l4);
        Rel2(doc, "sgCOINCIDENT", cp, d1);
        Rel2(doc, "sgCOINCIDENT", cp, d2);
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, cp, false, 0);
        Call(Get(doc, "Extension"), "SelectByID2", "Point1@Orijin", "EXTSKETCHPOINT", 0.0, 0.0, 0.0, true, 0, new DispatchWrapper(null), 0);
        Call(doc, "SketchAddConstraints", "sgCOINCIDENT");
        string a = Dim(app, doc, l3, null, 'a', 0, y + 0.01, w, wName);
        string b = Dim(app, doc, l2, null, 'a', x + 0.01, 0, h, hName);
        object sk = Call(doc, "GetActiveSketch2");
        log = a + "; " + b + "; durum " + (sk == null ? "?" : Call(sk, "GetConstrainedStatus").ToString());
        return new object[] { l1, l2, l3, l4, d1, d2, cp };
    }

    static void Rel1(object doc, string rel, object a) { Call(doc, "ClearSelection2", true); SelMarked(doc, a, false, 0); Call(doc, "SketchAddConstraints", rel); }
    static void Rel2(object doc, string rel, object a, object b) { Call(doc, "ClearSelection2", true); SelMarked(doc, a, false, 0); SelMarked(doc, b, true, 0); Call(doc, "SketchAddConstraints", rel); }

    // Seçim verisiyle (mark) seçer.
    public static void SelMarked(object doc, object entity, bool append, int mark)
    {
        object sd = Call(Get(doc, "SelectionManager"), "CreateSelectData");
        Set(sd, "Mark", mark);
        Call(entity, "Select4", append, sd);
    }

    // Doğrusal desen (doğrulandı 2026-11-22). edge1/edge2: yön kenarları (edge2 null → tek yön).
    // d1/d2: istenen yön vektörü (model). Yön = kenarın başlangıç→bitiş yönü; istenenle ters ise flip otomatik verilir.
    // feats: desenlenecek unsurlar (BODYFEATURE, mark 4). Örnekler yön kenarını değil kaynağı izler.
    public static object LinearPattern(object doc, object edge1, double[] d1, int n1, double s1, object edge2, double[] d2, int n2, double s2, object[] feats)
    {
        bool f1 = EdgeDot(edge1, d1) < 0, f2 = edge2 != null && EdgeDot(edge2, d2) < 0;
        Call(doc, "ClearSelection2", true);
        SelMarked(doc, edge1, true, 1);
        if (edge2 != null) SelMarked(doc, edge2, true, 2);
        foreach (object f in feats) Call(f, "Select2", true, 4);
        if (edge2 == null) { n2 = 1; s2 = 0; }
        return Call(Get(doc, "FeatureManager"), "FeatureLinearPattern5", n1, s1, n2, s2, f1, f2, "NULLEDGE", "NULLEDGE", false, false,
            false, false, false, false, false, false, false, false, 0.0, 0.0, false, false);
    }

    static double EdgeDot(object edge, double[] d)
    {
        double[] a = (double[])Call(Call(edge, "GetStartVertex"), "GetPoint"), b = (double[])Call(Call(edge, "GetEndVertex"), "GetPoint");
        return (b[0] - a[0]) * d[0] + (b[1] - a[1]) * d[1] + (b[2] - a[2]) * d[2];
    }

    // Unsur aynası (doğrulandı 2026-11-22): düzlem mark 2, unsurlar mark 1. plane: 'Sağ Düzlem' gibi düzlem adı.
    public static object MirrorFeatures(object doc, string plane, object[] feats)
    {
        Call(doc, "ClearSelection2", true);
        Call(Get(doc, "Extension"), "SelectByID2", plane, "PLANE", 0.0, 0.0, 0.0, true, 2, new DispatchWrapper(null), 0);
        foreach (object f in feats) Call(f, "Select2", true, 1);
        return Call(Get(doc, "FeatureManager"), "InsertMirrorFeature2", false, false, false, false, 0);
    }

    // İki yönlü kesme ekstrüzyon (seçili taslak). t1/t2: uç koşulu (0 kör, 1 tümünden); d1/d2: kör derinlik (m).
    // Örnek: CutTwoDir(doc, 1, 0.01, 1, 0.01) → düzlemin iki yanına "Tümünden" (boydan boya delik, boy değişse de delik kalır).
    // Eklendi 2026-11-22 (501-03-031 testi).
    public static object CutTwoDir(object doc, int t1, double d1, int t2, double d2)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureCut4", BindingFlags.InvokeMethod, null, fm, new object[] {
            false, false, false, t1, t2, d1, d2, false, false, false, false, 0.0, 0.0,
            false, false, false, false, false, false, true, false, false, false, 0, 0.0, false, false });
    }

    public static void Set(object o, string name, object value)
    {
        o.GetType().InvokeMember(name, BindingFlags.SetProperty, null, o, new object[] { value });
    }

    public static object Get(object o, string name)
    {
        return o.GetType().InvokeMember(name, BindingFlags.GetProperty, null, o, null);
    }

    // ===== 2026-11-22 akşam (test seti 2 sentezi, Y6) eklenenler; mevcut fonksiyonların davranışı değişmedi. =====

    // (Y6) Kayıt sağlık kontrolü: SaveAs3(yol, 0, 1) dönüşü 0 OLMALI ve dosyanın LastWriteTime'ı DEĞİŞMELİ. copyTest = true ise ayrıca
    // geçici klasöre sessiz kopya kaydeder (SaveAs3(geçici, 0, 3)), boyut > 0 testi yapar ve kopyayı siler. Reddedilen atıflı
    // denklemden sonra SaveAs3 1 döndü, dosya saati değişmedi, kopya 0 bayt çıktı (501-03-015, 102-06-008).
    // Dönen "KAYIT TAMAM ..." / "KAYIT ŞÜPHELİ ..." / "KAYIT BAŞARISIZ ..."; başarısızsa BELGEYİ KAPATMA (bellekteki iş kaybolur).
    // ModelDoc2.Save çağırmaz (modal pencere riski). Kaynaklar: SaveAs3 dönüş denetimi 102-06-008'deki K008.Kaydet'ten
    // (o başarısızlıkta Save3'e düşüyordu; burada düşmez), kopya testi 501-03-015'teki KopyaTest'ten (SaveAs3(kopya, 0, 3) + boyut > 0),
    // dosya saati denetimi test seti 2 sentezinden (A2).
    // Kanıtlandı (kod doğrulama 2026-11-23, 12 - Kod Doğrulama\Kontrol): TAMAM; salt okunur ve kilitli hedefte, olmayan klasörde BAŞARISIZ
    // (SaveAs3 1, dosya saati değişmedi, belge yolu ve kirli bayrağı korundu). ŞÜPHELİ dalı sınanmadı.
    public static string SaveChecked(object doc, string path, bool copyTest)
    {
        DateTime once = System.IO.File.Exists(path) ? System.IO.File.GetLastWriteTimeUtc(path) : DateTime.MinValue;
        int r = -1; string hata = "";
        try { r = Convert.ToInt32(Call(doc, "SaveAs3", path, 0, 1)); }
        catch (Exception ex) { hata = ex.InnerException != null ? ex.InnerException.Message : ex.Message; }
        DateTime sonra = System.IO.File.Exists(path) ? System.IO.File.GetLastWriteTimeUtc(path) : DateTime.MinValue;
        bool zaman = sonra > once;
        var sb = new System.Text.StringBuilder();
        sb.Append("SaveAs3 → " + (hata != "" ? "HATA " + hata : r.ToString()) + "; dosya saati " + (zaman ? "değişti" : "DEĞİŞMEDİ"));
        long kopya = -1;
        if (copyTest)
        {
            string tmp = System.IO.Path.Combine(System.IO.Path.GetTempPath(), "swkayit_" + Guid.NewGuid().ToString("N") + System.IO.Path.GetExtension(path));
            try
            {
                int r2 = Convert.ToInt32(Call(doc, "SaveAs3", tmp, 0, 3));
                kopya = System.IO.File.Exists(tmp) ? new System.IO.FileInfo(tmp).Length : 0;
                sb.Append("; kopya testi SaveAs3 → " + r2 + ", " + kopya + " bayt");
            }
            catch (Exception ex) { kopya = 0; sb.Append("; kopya testi HATA " + (ex.InnerException != null ? ex.InnerException.Message : ex.Message)); }
            finally { try { if (System.IO.File.Exists(tmp)) System.IO.File.Delete(tmp); } catch { } }
        }
        bool basarisiz = hata != "" || r != 0 || (copyTest && kopya <= 0);
        bool ok = !basarisiz && zaman;
        string bas = ok ? "KAYIT TAMAM: " : basarisiz ? "KAYIT BAŞARISIZ (belgeyi kapatma): " : "KAYIT ŞÜPHELİ (dosya saati değişmedi; yolu ve GetSaveFlag'ı kontrol et): ";
        string kirli = "?";
        try { kirli = Convert.ToString(Call(doc, "GetSaveFlag")); } catch { }
        return bas + sb.ToString() + "; kirli " + kirli;
    }

    // (Y6; 800-01-013 testindeki Y013.SlotManual, kanıtlı: 4 yuva, 7 ölçü + 3 hiza ile durum 3.) AÇIK TASLAKTA elle düz yuva.
    // CreateSketchSlot aynı taslakta 3. yuvada SolidWorks'ü çökertti (800-01-013). Yatay yardımcı merkez çizgisi (cx±hl, cy), üst/alt
    // çizgi, iki uç yayı (Create3PointArc), orta nokta (taslak koordinatı, m; r = yarı genişlik). İlişkiler: uçlar birleşik, yay
    // merkezleri merkez çizgisi uçlarında, 4 teğet, yaylar eşit, nokta merkez çizgisinin ortasında. Kalan 5 serbestlik: konum (2),
    // merkez çizgisi boyu ve açısı, yarıçap. Dönen: [merkez çizgisi, sağ yay, sol yay, üst çizgi, alt çizgi, orta nokta] veya null.
    public static object[] SlotManual(object doc, double cx, double cy, double hl, double r, out string log)
    {
        object skm = Get(doc, "SketchManager");
        Set(skm, "AddToDB", true);
        object cl = Call(skm, "CreateLine", cx - hl, cy, 0.0, cx + hl, cy, 0.0);
        object lt = Call(skm, "CreateLine", cx - hl, cy + r, 0.0, cx + hl, cy + r, 0.0);
        object lb = Call(skm, "CreateLine", cx + hl, cy - r, 0.0, cx - hl, cy - r, 0.0);
        object ar = Call(skm, "Create3PointArc", cx + hl, cy - r, 0.0, cx + hl, cy + r, 0.0, cx + hl + r, cy, 0.0);
        object al = Call(skm, "Create3PointArc", cx - hl, cy + r, 0.0, cx - hl, cy - r, 0.0, cx - hl - r, cy, 0.0);
        object p = Call(skm, "CreatePoint", cx, cy, 0.0);
        Set(skm, "AddToDB", false);
        if (cl == null || lt == null || lb == null || ar == null || al == null || p == null) { log = "çizim null"; return null; }
        Set(cl, "ConstructionGeometry", true);
        object[] lineEnds = { Call(lt, "GetStartPoint2"), Call(lt, "GetEndPoint2"), Call(lb, "GetStartPoint2"), Call(lb, "GetEndPoint2") };
        int nm = 0;
        foreach (object arc in new[] { ar, al })
            foreach (object ap in new[] { Call(arc, "GetStartPoint2"), Call(arc, "GetEndPoint2") })
            {
                double ax = Convert.ToDouble(Get(ap, "X")), ay = Convert.ToDouble(Get(ap, "Y"));
                foreach (object lp in lineEnds)
                    if (Math.Abs(Convert.ToDouble(Get(lp, "X")) - ax) < 1e-7 && Math.Abs(Convert.ToDouble(Get(lp, "Y")) - ay) < 1e-7) { RelTemiz(doc, "sgMERGEPOINTS", ap, lp); nm++; break; }
            }
        RelTemiz(doc, "sgCOINCIDENT", Call(ar, "GetCenterPoint2"), Call(cl, "GetEndPoint2"));
        RelTemiz(doc, "sgCOINCIDENT", Call(al, "GetCenterPoint2"), Call(cl, "GetStartPoint2"));
        RelTemiz(doc, "sgTANGENT", lt, ar); RelTemiz(doc, "sgTANGENT", lt, al);
        RelTemiz(doc, "sgTANGENT", lb, ar); RelTemiz(doc, "sgTANGENT", lb, al);
        RelTemiz(doc, "sgSAMELENGTH", ar, al);
        RelTemiz(doc, "sgATMIDDLE", p, cl);
        object sk = Call(doc, "GetActiveSketch2");
        log = "birleşen uç " + nm + ", durum " + (sk == null ? "?" : Convert.ToString(Call(sk, "GetConstrainedStatus")));
        return new object[] { cl, ar, al, lt, lb, p };
    }

    static void RelTemiz(object doc, string rel, object a, object b)
    {
        Call(doc, "ClearSelection2", true); SelMarked(doc, a, false, 0); if (b != null) SelMarked(doc, b, true, 0);
        Call(doc, "SketchAddConstraints", rel);
        Call(doc, "ClearSelection2", true);
    }

    // (Y6; 106-06-007 testindeki Y106.SelectPlanarFaceTol, kanıtlı.) Normal (nx,ny,nz) ve orijine işaretli uzaklığı d (m) olan, kutusu
    // (px,py,pz)'yi içeren düzlemsel yüzü tol toleransıyla seçer. SelectPlanarFace(At)'in toleransı 1e-6 / 1e-7: 45° gönye yüzlerinde
    // tol = 1e-6 ile bul. Dönen: "seçildi d=…, alan …" veya "EŞLEŞME n" (n ≠ 1 ise seçmez).
    public static string SelectPlanarFaceTol(object doc, double nx, double ny, double nz, double d, double px, double py, double pz, double tol, bool append)
    {
        int n = 0; object match = null; string bilgi = "";
        foreach (object body in (object[])Call(doc, "GetBodies2", 0, true))
            foreach (object face in (object[])Call(body, "GetFaces"))
            {
                object s = Call(face, "GetSurface");
                if (!(bool)Call(s, "IsPlane")) continue;
                double[] p = (double[])Get(s, "PlaneParams");
                double sense = (bool)Get(face, "FaceInSurfaceSense") ? -1 : 1;
                double fx = p[0] * sense, fy = p[1] * sense, fz = p[2] * sense;
                if (Math.Abs(fx - nx) > tol || Math.Abs(fy - ny) > tol || Math.Abs(fz - nz) > tol) continue;
                double dist = p[3] * nx + p[4] * ny + p[5] * nz;
                if (Math.Abs(dist - d) > tol) continue;
                double[] b = (double[])Call(face, "GetBox");
                double t = 1e-5;
                if (px < b[0] - t || px > b[3] + t || py < b[1] - t || py > b[4] + t || pz < b[2] - t || pz > b[5] + t) continue;
                n++; match = face;
                bilgi = "d=" + Math.Round(dist * 1000, 6) + " mm, alan " + Math.Round(Convert.ToDouble(Call(face, "GetArea")) * 1e6, 3) + " mm²";
            }
        if (n != 1) return "EŞLEŞME " + n;
        object sd = Call(Get(doc, "SelectionManager"), "CreateSelectData");
        bool ok = (bool)Call(match, "Select4", append, sd);
        return (ok ? "seçildi " : "SEÇİLEMEDİ ") + bilgi;
    }

    // (Y6) Hacim (mm³); GetMassProperties null dönerse (gövdesiz parça; 106-06-007) NaN döner, hata vermez.
    // Kanıtlandı (kod doğrulama 2026-11-23): boş ve yalnız taslaklı parçada NaN; Ø40x20 silindirde 25132,741 mm³ (elle aynı).
    public static double Hacim(object doc)
    {
        double[] mp = null;
        try { mp = Call(doc, "GetMassProperties") as double[]; } catch { }
        return mp == null || mp.Length < 4 ? double.NaN : mp[3] * 1e9;
    }

    // ===== 2026-11-23 (SW API sınaması, UnsurSecim ajanı) eklenenler; mevcut fonksiyonların davranışı değişmedi. =====

    // Sac: katlı halde NORMAL KESİM (FeatureCut4 18. parametre NormalCut = true). Önce taslağı seç. endCond 0 kör / 1 tümünden; reverseDir = Dir.
    // Sınama (13 - SW API Sınama\UnsurSecim, sina_S2): 45° flanşa dikey Ø8 tümünden kesimde normal kesimsiz duvar dikey silindir kaldı ve açınımda
    // iki yüzdeki delik çevresi t·tan45° = 2 mm kaydı; NormalCut ile duvar sac yüzüne dik (yüz tipi 4009), açınımda iki yüz çevresi çakışık.
    // Kaldırılan hacim 142,21 → 174,01 mm³: normal kesim iki yüz izinin zarfını keser (eğik yüzde delik eğim yönünde t·tanα kadar uzar).
    public static object CutNormal(object doc, int endCond, double depth, bool reverseDir)
    {
        object fm = Get(doc, "FeatureManager");
        return fm.GetType().InvokeMember("FeatureCut4", BindingFlags.InvokeMethod, null, fm, new object[] {
            true, false, reverseDir, endCond, 0, depth, 0.0, false, false, false, false, 0.0, 0.0,
            false, false, false, false, true, false, true, false, false, false, 0, 0.0, false, false });
    }

    // Kalıcı başvuru (IModelDocExtension.GetPersistReference3): ForceRebuild3'ten sonra ham Edge/Face nesneleri RPC_E_DISCONNECTED verir
    // (sina_15b). Varlığın kalıcı kimliğini (bayt dizisi) alır; FromPersistRef ile geri bulunur.
    public static object PersistRef(object doc, object ent)
    {
        return Call(Get(doc, "Extension"), "GetPersistReference3", ent);
    }

    // Kalıcı başvurudan varlık (GetObjectByPersistReference3; out parametresi PowerShell'den geçmediği için burada). err 0 = bulundu.
    // Unsur + ForceRebuild3 sonrası kenar bulundu ve radyusta kullanıldı (sina_15b). Kenar sonradan bölünürse parçalardan BİRİ döner,
    // kısalırsa yeni hali döner (sina_15: 60 mm kenar yarıkla bölündü → 25 mm parça; radyusla kısalan kenar → 37 mm).
    public static object FromPersistRef(object doc, object pid, out int err)
    {
        object ext = Get(doc, "Extension");
        object[] a = { pid, 0 };
        var pm = new ParameterModifier(2); pm[1] = true;
        object r = ext.GetType().InvokeMember("GetObjectByPersistReference3", BindingFlags.InvokeMethod, null, ext, a, new[] { pm }, null, null);
        err = Convert.ToInt32(a[1]);
        return r;
    }
}