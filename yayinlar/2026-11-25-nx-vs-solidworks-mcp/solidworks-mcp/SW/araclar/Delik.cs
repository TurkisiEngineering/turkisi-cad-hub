using System;
using System.Collections.Generic;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Text;

// Delik Sihirbazı yardımcıları (doğrulandı 2026-11-22, SW 2024 SP1). Uzunluklar metre, açılar radyan.
// Ortak yol: deliğin açılacağı yüz, deliğin İLK konumundaki noktadan SelectByID2('', 'FACE', x,y,z) ile seçilir,
// HoleWizard5 tek delik açar. Ek konumlar AddPoints ile konum taslağına eklenir.
// HoleWizard5 Value1..12 anlamı tipe göre değişir (sentinel denemesiyle bulundu):
//   Dişli (4)    : Diameter = matkap çapı, Depth = matkap derinliği, V1 = diş derinliği, V2 = ağız havşa çapı, V3 = ağız havşa açısı, V6 = matkap uç açısı
//   Havşa (1)    : Diameter = delik çapı, V1 = havşa çapı, V2 = havşa açısı, V3 = baş boşluğu, V6/V7 = alt havşa çapı/açısı
//   Yuva (0)     : Diameter = delik çapı, V1 = yuva çapı, V2 = yuva derinliği
//   Basit (2)    : Diameter = delik çapı, V2 = matkap uç açısı (kör delikte; V6 DEĞİL — 2026-11-22 kod doğrulama sina_f1, Clearance2)
//   Dişli (4) V2/V3 > 0 → yakın taraf havşası AÇIK (tip 31 → 32 / 46 → 47, NearSideCounterSink = true); bu dosyadaki dişli yardımcılar
//   V2 = V3 = 0 verir → NearSideCounterSink = false, tip 46/48 (sina_a1/a3, kapat-aç sonrası aynı).
// Değer tutarsızsa (yuva çapı < delik çapı gibi) HoleWizard5 null döner.
//
// İÇERİDE REBUILD (2026-11-24 kod turu, test seti 3 sentezi Y1 / A13). Aşağıdakiler ForceRebuild3 ya da konum taslağını düzenleme
// (EditSketch + InsertSketch2) yapar: ÇAĞRIDAN ÖNCE alınmış ham Edge / Face / SketchSegment nesneleri çağrıdan sonra RPC_E_DISCONNECTED
// verebilir (502-04-007, 115-03-023). Kenarı / yüzü çağrıdan SONRA yeniden bul ya da Sw.PersistRef / Sw.FromPersistRef kullan.
//   - Doğrudan: MoveFirstPoint (konum taslağı segmentsiz ve noktalıysa), AddPoints, AddPoints3D, FixTapped, StandartDerinlik,
//     TappedUpToNext, TappedNoCosmetic, Kapsam, KapsamGovdeler; TappedStandart (FixTapped ve StandartDerinlik üzerinden).
//   - HoleWizard5 sarmalayıcıları (Wizard deliği açınca MoveFirstPoint'i çağırır): Clearance, Clearance2, Tapped, TappedNominal,
//     TappedStandart, TappedUpToNext, TappedNoCosmetic, Counterbore, Countersink. Tapped ailesi ayrıca ModifyDefinition yapar.
//   - Rebuild YAPMAYANLAR: Name, Name2, Tanim, Tanim2, PositionSketch, YuzBul, ToSketch (Name2 sınaması: Name2'nin başında).
public static class Delik
{
    static object C(object o, string n, params object[] a) { return o.GetType().InvokeMember(n, BindingFlags.InvokeMethod, null, o, a); }
    static object G(object o, string n) { return o.GetType().InvokeMember(n, BindingFlags.GetProperty, null, o, null); }
    static void S(object o, string n, object v) { o.GetType().InvokeMember(n, BindingFlags.SetProperty, null, o, new object[] { v }); }
    public const double Uc118 = 118.0 * Math.PI / 180.0;

    // NOT: SelectByID2 yüzü GÖRÜNÜŞ YÖNÜNDEKİ ışınla seçer. Nokta o yönden görünmüyorsa (ör. ön görünüşte silindirin tepesi)
    // seçim başarısız olur; önce doc.ShowNamedView2("", 5 üst / 1 ön / 4 sağ ...) ile yüzü gören görünüşe geç.
    // Yüz ışınla değil NESNEYLE seçilsin istenirse (iç içe sac yüzlerinde ışın yanlış yüze gitti, 100-01-038 testi):
    // önce yüzü seç (ör. Sw.SelectPlanarFaceAt), sonra UseSelection = true yap; Wizard seçimi silmez.
    public static bool UseSelection = false;
    static object Wizard(object doc, double x, double y, double z, int type, int fastener, string size, short endType, double dia, double depth, double[] v)
    {
        if (!UseSelection)
        {
            C(doc, "ClearSelection2", true);
            bool ok = (bool)C(G(doc, "Extension"), "SelectByID2", "", "FACE", x, y, z, false, 0, new DispatchWrapper(null), 0);
            if (!ok) throw new Exception("Delik yüzü seçilemedi: (" + x * 1000 + ", " + y * 1000 + ", " + z * 1000 + ") mm");
        }
        double[] w = new double[12]; for (int i = 0; i < v.Length && i < 12; i++) w[i] = v[i];
        object f = C(G(doc, "FeatureManager"), "HoleWizard5", type, 8, fastener, size, endType, dia, depth, 0.0,
            w[0], w[1], w[2], w[3], w[4], w[5], w[6], w[7], w[8], w[9], w[10], w[11], "", false, true, true, false, false, false);
        if (f != null) MoveFirstPoint(doc, f, x, y, z);
        return f;
    }

    // HoleWizard5 deliği tıklanan noktaya tam koymuyor (0,1 mm kayma görüldü). İlk konum noktasını tam koordinata taşır.
    // İÇERİDE REBUILD: konum taslağı segmentsiz ve noktalıysa onu açıp kapatır (EditSketch / InsertSketch2) ve ForceRebuild3 çağırır;
    // değilse hiçbir şey yapmadan döner (dosya başındaki nota bak).
    public static void MoveFirstPoint(object doc, object feat, double x, double y, double z)
    {
        object skf = PositionSketch(feat);
        if (skf == null) return;
        object sk = C(skf, "GetSpecificFeature2");
        // 2026-11-22 denetimi: PositionSketch'in ikinci araması yardımcı çizgili taslak da döndürür; GetSketchPoints2 çizgi uçlarını da
        // verdiği için ilk nokta bir çizgi ucu olabilir. Segmentli taslağa dokunma (PositionSketch'in eski null dönüşüyle aynı davranış).
        object segs0 = C(sk, "GetSketchSegments");
        if (segs0 != null && ((object[])segs0).Length > 0) return;
        object pts = C(sk, "GetSketchPoints2");
        if (pts == null) return;
        object p0 = ((object[])pts)[0];
        bool is3d = (string)C(skf, "GetTypeName2") == "3DProfileFeature"; // eğri yüzeyde konum taslağı 3B olur
        double[] s = is3d ? new[] { x, y, z } : ToSketch(sk, x, y, z);
        C(doc, "ClearSelection2", true);
        C(skf, "Select2", false, 0);
        C(doc, "EditSketch");
        C(p0, "SetCoords", s[0], s[1], is3d ? s[2] : 0.0);
        C(doc, "InsertSketch2", true);
        C(doc, "ForceRebuild3", false);
    }

    // Boşluk deliği (ISO matkap boyutları). size: "Ø6.5" gibi. through=true → sonrakine kadar (kullanıcının ayarı), değilse kör (depth).
    // UYARI (607-01-009): KÖR modu (through=false) basit delikte yanlış geometri veriyor (5 × Ø4,3 × 1,5'te 108,9 yerine 5956 mm³, sonra hata 51).
    // V6'ya 118° yazılıyor ama basit delikte V6 uç açısı değil; sentinel denemesiyle yeniden eşlenene kadar kör basit delikte kullanma.
    // Kör basit delik iki parçada gerekti (607-01-009 Ø4,3 × 1,5; 114-05-007 tip 22 kör 42 / 22,25).
    // 2026-11-22 kod doğrulama (sina_f1): basit delikte uç açısı V2'dir; V6 = 118° hata 51 + bozuk geometri. Kör ve tümünden için
    // Clearance2 kullan (bu fonksiyonun through=true dalı kanıtlı olduğu için davranışı değiştirilmedi).
    public static object Clearance(object doc, double x, double y, double z, string size, double dia, bool through, double depth)
    {
        return Wizard(doc, x, y, z, 2, 143, size, (short)(through ? 2 : 0), dia, through ? 0.0 : depth, new double[] { 0, 0, 0, 0, 0, through ? 0 : Uc118 });
    }

    // (Eklendi 2026-11-22, kod doğrulama sina_f1/f3.) Basit Delik Sihirbazı deliği (ISO matkap boyutları, 143), üç uç koşulu:
    //   endType 0 = kör (depth = omuza kadar matkap derinliği; uç 118° → V2), 1 = tümünden (boydan boya; kullanıcı kararı), 2 = sonrakine kadar.
    // Eşleme (sina_f1, Ø6,5 x 12): uç açısı Value2 (DrillAngle 118°, kaldırılan 419,7968 mm³ = elle hesap); V2 = 0 veya V6 = 118° → hata 51.
    // Kör derinlik 0 → HoleWizard5 null; basit delikte SW standart derinliği yok (RestoreDefaultValues derinliğe dokunmadı): derinliği ver.
    // Tanım: kör Type 22 (HoleDiameter / HoleDepth / DrillAngle), tümünden Type 25 EndCondition 1, sonrakine kadar Type 25 EndCondition 2
    // (ThruHoleDiameter / ThruHoleDepth).
    // (2026-11-24 kod turu Y1, DAVRANIŞ DEĞİŞİKLİĞİ; 502-05-017-150ml.) HoleWizard5 null dönerse sessiz null yerine Exception fırlatır.
    // İleti: boyut adı ISO matkap tablosunda mı (MatkapCaplari: ISO_DATA_HW_DrillSizes, 179 ad, Ø0.15…Ø25.5), unsur sayısı önce → sonra,
    // en yakın tablo adı ve iki seçenek: özel boyut (tablodaki bir ad + istenen çap; 106-02-004'te kanıtlı) ya da Kes-Ekstrüzyon. Hangisinin
    // kullanılacağı SKILL §4 kararına bağlı (K9 ONAY bekliyor): özel boyut dalı EKLENMEDİ, ad kendiliğinden değiştirilmez.
    // Tablo denetimi deliği ENGELLEMEZ (önceden açılan delikler aynen açılır, dönüş aynı). Açılan delikte ad tabloda yoksa (SW adı başka
    // satırla eşleştirebiliyor: 502-04-007'de 'Ø35' → 'Ø0.35 (0.35) Çap Delik1') ya da çap adın tablo çapından farklıysa (özel boyut)
    // Clearance2Uyari doldurulur, değilse "". Yüz seçilemezse eskisi gibi Wizard'ın "Delik yüzü seçilemedi" hatası.
    // SINANDI (2026-11-24 kod turu, KT_Delik): 'Ø50' → istisna, unsur sayısı ve hacim değişmedi (eski sürüm aynı çağrıda sessiz null);
    // 'Ø6.5' / 6,5 → unsur, uyarı ""; 'Ø6.5' / 7 → unsur, "ÖZEL ÇAP"; 'Ø35' / 35 → unsur 'Ø0.35 (0.35) Çap Delik1', FastenerSize 'Ø35',
    // kaldırılan hacim Ø35 ile birebir (tabloda 'Ø0.35' satırı var; ad o satırla eşleşiyor, geometri verilen çapla açılıyor), "TABLO DIŞI AD".
    public static object Clearance2(object doc, double x, double y, double z, string size, double dia, int endType, double depth)
    {
        Clearance2Uyari = "";
        if (endType == 0 && depth <= 0) throw new ArgumentException("kör basit delikte derinlik > 0 olmalı (HoleWizard5 null döner)");
        double[] v = endType == 0 ? new double[] { 0, Uc118 } : new double[0];
        int n0 = UnsurSayisi(doc);
        object f = Wizard(doc, x, y, z, 2, 143, size, (short)endType, dia, endType == 0 ? depth : 0.0, v);
        if (f == null) throw new Exception(Clearance2Hata(doc, size, dia, endType, n0));
        Clearance2Uyari = Clearance2Bilgi(f, size, dia);
        return f;
    }

    // Son Clearance2 çağrısının uyarısı: "" (ad tabloda, çap tablo çapına eşit) ya da "TABLO DIŞI AD: …" / "ÖZEL ÇAP: …".
    public static string Clearance2Uyari = "";

    // ISO matkap boyutları (SW 2024 SP1: C:\SOLIDWORKS Data\lang\english\swbrowser.sldedb › ISO_DATA_HW_DrillSizes, 179 satır, hepsi etkin;
    // 2026-11-24 salt okunur sorgu). Boyut adı 'Ø' + bu yazım ('Ø0.2', 'Ø6.5', 'Ø14.25', 'Ø25.0'; tek ondalık kuralı YOK). Yalnız ileti ve uyarı için.
    const string MatkapCaplari = "0.15 0.16 0.17 0.18 0.19 0.2 0.22 0.25 0.28 0.3 0.32 0.35 0.38 0.4 0.42 0.45 0.48 0.5 0.55 0.6 0.65 0.7 0.75 0.8 0.85 " +
        "0.9 0.95 1.0 1.05 1.1 1.15 1.2 1.25 1.3 1.35 1.4 1.45 1.5 1.55 1.6 1.65 1.7 1.75 1.8 1.85 1.9 1.95 2.0 2.05 2.1 2.15 2.2 2.25 2.3 2.35 2.4 2.45 " +
        "2.5 2.6 2.7 2.8 2.9 3.0 3.1 3.2 3.3 3.4 3.5 3.6 3.7 3.8 3.9 4.0 4.1 4.2 4.3 4.4 4.5 4.6 4.7 4.8 4.9 5.0 5.1 5.2 5.3 5.4 5.5 5.6 5.7 5.8 5.9 " +
        "6.0 6.1 6.2 6.3 6.4 6.5 6.6 6.7 6.8 6.9 7.0 7.1 7.2 7.3 7.4 7.5 7.6 7.7 7.8 7.9 8.0 8.1 8.2 8.3 8.4 8.5 8.6 8.7 8.8 8.9 9.0 9.1 9.2 9.3 9.4 " +
        "9.5 9.6 9.7 9.8 9.9 10.0 10.2 10.5 10.8 11.0 11.2 11.5 11.8 12.0 12.2 12.5 12.8 13.0 13.2 13.5 13.8 14.0 14.25 14.5 14.75 15.0 15.25 15.5 " +
        "15.75 16.0 16.25 16.5 16.75 17.0 17.25 17.5 18.0 18.5 19.0 19.5 20.0 20.5 21.0 21.5 22.0 22.5 23.0 23.5 24.0 24.5 25.0 25.5";
    static readonly System.Globalization.CultureInfo Inv = System.Globalization.CultureInfo.InvariantCulture;
    static Dictionary<string, double> matkap;
    static Dictionary<string, double> Matkap()
    {
        if (matkap == null)
        {
            var m = new Dictionary<string, double>(StringComparer.Ordinal);
            foreach (string s in MatkapCaplari.Split(' ')) m["\u00D8" + s] = double.Parse(s, Inv);
            matkap = m;
        }
        return matkap;
    }

    static int UnsurSayisi(object doc)
    {
        try { return Convert.ToInt32(C(doc, "GetFeatureCount")); } catch { return -1; }
    }

    static string MmMetin(double m) { return Math.Round(m * 1000, 4).ToString(Inv); }

    static string EnYakinMatkapAdi(double dia)
    {
        string en = ""; double fark = double.MaxValue;
        foreach (KeyValuePair<string, double> kv in Matkap()) { double f = Math.Abs(kv.Value - dia * 1000); if (f < fark) { fark = f; en = kv.Key; } }
        return en;
    }

    static string Clearance2Hata(object doc, string size, double dia, int endType, int n0)
    {
        int n1 = UnsurSayisi(doc);
        double td;
        bool tabloda = Matkap().TryGetValue(size ?? "", out td);
        var sb = new StringBuilder();
        sb.Append("Clearance2: HoleWizard5 null döndü, delik AÇILMADI (size '" + size + "', çap " + MmMetin(dia) + " mm, endType " + endType +
                  ", unsur sayısı " + n0 + " → " + n1 + "). ");
        if (n1 != n0) sb.Append("UYARI: unsur sayısı değişti, son unsuru denetle. ");
        if (tabloda) sb.Append("Ad ISO matkap tablosunda (" + td.ToString(Inv) + " mm); neden ad değil, değerler tutarsız olabilir. ");
        else sb.Append("Ad ISO matkap boyutları tablosunda YOK (ISO_DATA_HW_DrillSizes: 179 ad, Ø0.15…Ø25.5; yazım 'Ø6.5', 'Ø14.25', 'Ø25.0'). ");
        sb.Append("Seçenekler: (1) özel boyut: tablodaki bir ad + istenen çap, ör. Clearance2(doc, x, y, z, \"" + EnYakinMatkapAdi(dia) + "\", " + dia.ToString(Inv) + ", " +
                  endType + ", depth) (106-02-004'te kanıtlı); (2) Kes-Ekstrüzyon (SKILL §4 istisnası). Hangisi: SKILL §4 kararı (K9, ONAY bekliyor).");
        return sb.ToString();
    }

    static string Clearance2Bilgi(object f, string size, double dia)
    {
        double td;
        if (!Matkap().TryGetValue(size ?? "", out td))
        {
            string ad = "?"; try { ad = Convert.ToString(G(f, "Name")); } catch { }
            string fs = "?"; try { fs = Convert.ToString(G(C(f, "GetDefinition"), "FastenerSize")); } catch { }
            return "TABLO DIŞI AD: '" + size + "' ISO matkap tablosunda yok, SW deliği yine de açtı; ad başka satırla eşleşmiş olabilir (unsur adı '" + ad +
                   "', FastenerSize '" + fs + "'; 502-04-007: 'Ø35' → 'Ø0.35 (0.35) Çap Delik1'). Tablo dışı delik yolu K9 kararına bağlı.";
        }
        if (Math.Abs(td - dia * 1000) > 1e-4)
            return "ÖZEL ÇAP: ad '" + size + "' (tablo çapı " + td.ToString(Inv) + " mm), çap " + MmMetin(dia) + " mm (özel boyut; kullanımı SKILL §4 kararına bağlı, K9).";
        return "";
    }

    // (Eklendi 2026-11-22, kod doğrulama sina_f2/f3.) Kör dişli delikte Delik Sihirbazı'nın STANDART derinliği (kullanıcı kararı: resimde
    // derinlik yoksa standart bırakılır): IWizardHoleFeatureData2.RestoreDefaultValues + ModifyDefinition. M8'de matkap 30 / diş 25 →
    // 22,25 / 16 (hacim farkı 281,4553 = elle hesap); tip 46, kozmetik diş tipi, anma çapı ve 118° korunur. Basit delikte derinlik değişmez.
    // Dönen: günlük (önce → sonra matkap / diş derinliği, mm).
    public static string StandartDerinlik(object doc, object feat)
    {
        object d0 = C(feat, "GetDefinition");
        string once = Deger(d0, "TapDrillDepth") + " / " + Deger(d0, "ThreadDepth");
        object d = C(feat, "GetDefinition");
        C(d, "AccessSelections", doc, new DispatchWrapper(null));
        C(d, "RestoreDefaultValues");
        bool ok = (bool)C(feat, "ModifyDefinition", d, doc, new DispatchWrapper(null));
        C(doc, "ForceRebuild3", false);
        object d1 = C(feat, "GetDefinition");
        return "RestoreDefaultValues " + ok + "; matkap / diş derinliği " + once + " → " + Deger(d1, "TapDrillDepth") + " / " + Deger(d1, "ThreadDepth") + " mm; tip " + Deger(d1, "Type") + "; ";
    }

    // (Eklendi 2026-11-22, kod doğrulama sina_f3.) Kör dişli delik, SW standart derinliğinde: TappedNominal (geçici derinlik: matkap 2,5·d,
    // diş 2·d; parça bu derinlikten inceyse önce kalınlığı denetle) → FixTapped('Drill Angle') → StandartDerinlik.
    public static object TappedStandart(object doc, double x, double y, double z, string size, double tapDrill, double nominalDia, out string log)
    {
        object f = TappedNominal(doc, x, y, z, size, tapDrill, nominalDia, 2.5 * nominalDia, 2.0 * nominalDia, false, out log);
        if (f == null) return null;
        log += FixTapped(doc, f, "Drill Angle");
        log += StandartDerinlik(doc, f);
        return f;
    }

    // Dişli delik + kozmetik diş. size "M8" (kaba diş adı yalnız M8), tapDrill 0.0068, drillDepth matkap derinliği, threadDepth diş derinliği.
    // through=true → tümünden dişli (drillDepth/threadDepth yok sayılır).
    // HoleWizard5 dişli deliği "dişi sök" geometrisiyle (diş bölgesi anma çapında) açıyor; ardından tipi kozmetik dişli yapıp
    // diş bölgesi çapını matkap çapına ve uç açısını 118°'ye çeviriyoruz (tek seferde değil, sırayla; her biri ModifyDefinition).
    public static object Tapped(object doc, double x, double y, double z, string size, double tapDrill, double drillDepth, double threadDepth, bool through, out string log)
    {
        var sb = new StringBuilder();
        object f = Wizard(doc, x, y, z, 4, 147, size, (short)(through ? 1 : 0), tapDrill, through ? tapDrill : drillDepth, new double[] { through ? 0 : threadDepth, 0, 0, 0, 0, Uc118 });
        if (f == null) { log = "HoleWizard5 null"; return null; }
        sb.Append(Mod(doc, f, "Type", through ? 48 : 46));          // swTapThruCosmeticThread / swTapBlindCosmeticThread
        sb.Append(Mod(doc, f, "CosmeticThreadType", 1));            // açıklamalı kozmetik diş
        sb.Append(Mod(doc, f, "ThreadDiameter", tapDrill));         // diş bölgesi delik çapı = matkap çapı
        if (!through) sb.Append(Mod(doc, f, "DrillAngle", Uc118));  // Type değişince uç açısı bozuluyor
        log = sb.ToString();
        return f;
    }

    // (Eklendi 2026-11-22, 304-03-013 testi.) Tapped kozmetik diş çapını MATKAP çapında bırakır (M12'de Ø10,2); resimde diş
    // dış çapı çizgileri Ø12'de çıkar. Kullanıcının orijinal parçasında ThreadDiameter = anma çapı (0,012), TapDrillDiameter = 0,0102
    // ve geometri yine matkap çapındadır. Bu fonksiyon Tapped'ı çağırır, en son ThreadDiameter'ı anma çapına çevirir:
    // kaldırılan hacim değişmez (deneme parçasında 2698,28 mm³ → 2698,28), kozmetik diş Diameter = 0,012 olur.
    // nominalDia: diş anma (dış) çapı, M12 → 0.012. Doğrulandı yalnız kör delikte.
    public static object TappedNominal(object doc, double x, double y, double z, string size, double tapDrill, double nominalDia, double drillDepth, double threadDepth, bool through, out string log)
    {
        object f = Tapped(doc, x, y, z, size, tapDrill, drillDepth, threadDepth, through, out log);
        if (f == null) return null;
        log += Mod(doc, f, "ThreadDiameter", nominalDia);
        return f;
    }

    // (Eklendi 2026-11-22, 405-05-032 testi.) Tapped / TappedNominal SONRASI düzeltmeler; mevcut fonksiyonların davranışını değiştirmez.
    //  - Tümünden dişli (Type 48): HoleWizard5 kozmetik dişi "kör, derinlik 0" bırakıyor (EndCondition 0, BlindDepth 0, D1 = 0).
    //    Delikte ThreadEndCondition = 1 (swEndThreadTypeTHROUGH_ALL), her kozmetik dişte EndCondition = 2 yazılır. Kullanıcının UI ile
    //    açtığı orijinal 405-05-032 M20 dişinde ApplyThread = 2, EndCondition = 2 idi. 2 kabul edilmezse 1 denenir (o da derinliği kaldırır).
    //  - Kör dişli (Type 46): profil taslağındaki uç açısı ölçüsü tip değişiminden sonra "Thread Major Dia." adını taşıyor (değer 118°);
    //    angleName verilirse (orijinallerdeki ad "Drill Angle") o ada çevrilir. Boş verilirse dokunulmaz.
    // Dönen: yapılanların kısa günlüğü.
    public static string FixTapped(object doc, object feat, string angleName)
    {
        var sb = new StringBuilder();
        int type = Convert.ToInt32(G(C(feat, "GetDefinition"), "Type"));
        sb.Append("tip " + type + "; ");
        if (type == 48)
        {
            string m = Mod(doc, feat, "ThreadEndCondition", 1);
            sb.Append(m == "" ? "ThreadEndCondition=1; " : m);
            object sub = C(feat, "GetFirstSubFeature");
            while (sub != null)
            {
                if ((string)C(sub, "GetTypeName2") == "CosmeticThread")
                {
                    int used = -1;
                    foreach (int ec in new[] { 2, 1 })
                    {
                        object cd = C(sub, "GetDefinition");
                        C(cd, "AccessSelections", doc, new DispatchWrapper(null));
                        S(cd, "EndCondition", ec);
                        if ((bool)C(sub, "ModifyDefinition", cd, doc, new DispatchWrapper(null))) { used = ec; break; }
                        try { C(cd, "ReleaseSelectionAccess"); } catch { }
                    }
                    sb.Append(G(sub, "Name") + " EndCondition=" + used + "; ");
                }
                sub = C(sub, "GetNextSubFeature");
            }
        }
        else if (type == 46 && !string.IsNullOrEmpty(angleName))
        {
            object sub = C(feat, "GetFirstSubFeature");
            while (sub != null)
            {
                if ((string)C(sub, "GetTypeName2") == "ProfileFeature")
                {
                    string sname = (string)G(sub, "Name");
                    object dd = C(sub, "GetFirstDisplayDimension");
                    while (dd != null)
                    {
                        object dim = C(dd, "GetDimension2", 0);
                        string[] parts = ((string)G(dim, "FullName")).Split('@');
                        if ((string)G(dim, "Name") == "Thread Major Dia." && parts.Length > 1 && parts[1] == sname)
                        { S(dim, "Name", angleName); sb.Append("uç açısı ölçüsü → " + angleName + "@" + sname + "; "); }
                        dd = C(sub, "GetNextDisplayDimension", dd);
                    }
                }
                sub = C(sub, "GetNextSubFeature");
            }
        }
        C(doc, "ForceRebuild3", false);
        return sb.ToString();
    }

    // Silindirik yuva (alyan başlı vida). size "M6", holeDia 0.0066, cbDia 0.011, cbDepth 0.0065.
    public static object Counterbore(object doc, double x, double y, double z, string size, double holeDia, double cbDia, double cbDepth, bool through, double depth)
    {
        return Wizard(doc, x, y, z, 0, 139, size, (short)(through ? 1 : 0), holeDia, through ? holeDia : depth, new double[] { cbDia, cbDepth });
    }

    // Konik havşa (düz havşa başlı vida). size "M6", holeDia 0.0066, cskDia 0.0134, angle π/2.
    public static object Countersink(object doc, double x, double y, double z, string size, double holeDia, double cskDia, double angle, bool through, double depth)
    {
        return Wizard(doc, x, y, z, 1, 141, size, (short)(through ? 1 : 0), holeDia, through ? holeDia : depth, new double[] { cskDia, angle });
    }

    static string Mod(object doc, object feat, string prop, object value)
    {
        object d = C(feat, "GetDefinition");
        C(d, "AccessSelections", doc, new DispatchWrapper(null));
        S(d, prop, value);
        bool ok = (bool)C(feat, "ModifyDefinition", d, doc, new DispatchWrapper(null));
        return ok ? "" : prop + " DEĞİŞMEDİ; ";
    }

    // Model (m) → taslak koordinatı, MathUtility gerektirmeden (ArrayData: 3x3 dönme satır vektörü düzeni, öteleme, ölçek).
    public static double[] ToSketch(object sk, double x, double y, double z)
    {
        double[] a = (double[])G(G(sk, "ModelToSketchTransform"), "ArrayData");
        double sc = a[12] == 0 ? 1 : a[12];
        return new double[] {
            (x * a[0] + y * a[3] + z * a[6]) * sc + a[9],
            (x * a[1] + y * a[4] + z * a[7]) * sc + a[10],
            (x * a[2] + y * a[5] + z * a[8]) * sc + a[11] };
    }

    // Konum taslağı: deliğin noktalı (segmentsiz) alt taslağı.
    // 2026-11-22 (100-01-083): konum taslağına yardımcı çizgi eklenince segmentsiz taslak kalmıyordu. İlk aramada bulunamazsa
    // noktası olan ve BÜTÜN segmentleri yardımcı olan alt taslak döner (delik profil taslağının gerçek çizgileri var, karışmaz).
    // İlk arama eski davranışın aynısıdır.
    public static object PositionSketch(object feat)
    {
        object sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            string t = (string)C(sub, "GetTypeName2");
            if (t == "ProfileFeature" || t == "3DProfileFeature")
            {
                object sk = C(sub, "GetSpecificFeature2");
                object segs = C(sk, "GetSketchSegments");
                if (segs == null || ((object[])segs).Length == 0) return sub;
            }
            sub = C(sub, "GetNextSubFeature");
        }
        sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            string t = (string)C(sub, "GetTypeName2");
            if (t == "ProfileFeature" || t == "3DProfileFeature")
            {
                try
                {
                    object sk = C(sub, "GetSpecificFeature2");
                    object[] pts = C(sk, "GetSketchPoints2") as object[];
                    object[] segs = C(sk, "GetSketchSegments") as object[];
                    if (pts != null && pts.Length > 0 && segs != null && segs.Length > 0)
                    {
                        bool hepsiYardimci = true;
                        foreach (object sg in segs) if (!(bool)G(sg, "ConstructionGeometry")) { hepsiYardimci = false; break; }
                        if (hepsiYardimci) return sub;
                    }
                }
                catch { }
            }
            sub = C(sub, "GetNextSubFeature");
        }
        return null;
    }

    // Model koordinatlarında (m) verilen noktalara ek delik konumu ekler: xyz düz dizi (x1,y1,z1, x2,y2,z2 ...).
    // Noktalar serbest eklenir; konumları ölçü/ilişkiyle tanımlamak ayrı iştir (taslak.md "Kalıplar").
    // İÇERİDE REBUILD: konum taslağını açıp kapatır (EditSketch / InsertSketch2) ve ForceRebuild3 çağırır (dosya başındaki nota bak).
    public static int AddPoints(object app, object doc, object feat, double[] xyz)
    {
        object skf = PositionSketch(feat);
        if (skf == null) return -1;
        object sk = C(skf, "GetSpecificFeature2");
        C(doc, "ClearSelection2", true);
        C(skf, "Select2", false, 0);
        C(doc, "EditSketch");
        object skm = G(doc, "SketchManager");
        S(skm, "AddToDB", true);
        int n = 0;
        for (int i = 0; i + 2 < xyz.Length; i += 3)
        {
            double[] s = ToSketch(sk, xyz[i], xyz[i + 1], xyz[i + 2]);
            if (C(skm, "CreatePoint", s[0], s[1], 0.0) != null) n++;
        }
        S(skm, "AddToDB", false);
        C(doc, "InsertSketch2", true);
        C(doc, "ForceRebuild3", false);
        return n;
    }

    // Deliği ve konum taslağını adlandırır: "M8 Ayak Bağlantı Delikleri" → taslak "M8 Ayak Bağlantı Delikleri Konumları".
    public static void Name(object feat, string name)
    {
        S(feat, "Name", name);
        object skf = PositionSketch(feat);
        if (skf != null) S(skf, "Name", name + " Konumları");
    }

    // (Eklendi 2026-11-22, test seti sentezi Y4.) Sac ve ince levhadaki dişli delik, kullanıcının yolu (3/3: 100-01-038 uç plakası,
    // 114-01-005, 100-01-083): Delik Sihirbazı tip 48, uç koşulu SONRAKİNE KADAR (endType 2, derinlik = t), ThreadEndCondition 2,
    // kozmetik diş EndCondition 1 + BlindDepth t, derinlik ölçüsü yok (038/114/083 karşılaştırma dökümleri; ilk sürüm 0 yazıyordu, 2026-11-22 denetimi).
    // Tapped(through=true) aynı geometriyi tümünden (endType 1) açar; unsur verisi farklıdır.
    // KANITLANDI (test seti 2: 114-05-007 4×M8 t2, 800-01-013 4×M6 t1): veri kullanıcınınkiyle birebir (tip 48, EndCondition 2,
    // ThreadEndCondition 2, kozmetik diş EndCondition 1 / BlindDepth t), kaldırılan hacim doğru (M8 t2: 72,64 mm³/delik; M6 t1: 19,64).
    // HoleWizard5'e endType 2 verilince tanımda EndCondition 1 okunuyor; fonksiyon ModifyDefinition ile 2 yazar.
    // nominalDia: anma çapı (M6 → 0.006). cosDepth: kozmetik diş BlindDepth (genelde t); 0 → kozmetik dişe dokunulmaz.
    // İÇERİDE REBUILD: Wizard (MoveFirstPoint) + ModifyDefinition'lar + ForceRebuild3 (dosya başındaki nota bak).
    public static object TappedUpToNext(object doc, double x, double y, double z, string size, double tapDrill, double nominalDia, double cosDepth, out string log)
    {
        var sb = new StringBuilder();
        object f = Wizard(doc, x, y, z, 4, 147, size, (short)2, tapDrill, 0.0, new double[] { cosDepth, 0, 0, 0, 0, Uc118 });
        if (f == null) { log = "HoleWizard5 null"; return null; }
        sb.Append(Mod(doc, f, "Type", 48));                 // swTapThruCosmeticThread
        sb.Append(Mod(doc, f, "CosmeticThreadType", 1));
        sb.Append(Mod(doc, f, "ThreadDiameter", tapDrill));  // Tapped ile aynı sıra (kanıtlı)
        sb.Append(Mod(doc, f, "ThreadDiameter", nominalDia)); // TappedNominal ile aynı: geometri değişmez
        try
        {
            int ec = Convert.ToInt32(G(C(f, "GetDefinition"), "EndCondition"));
            if (ec != 2) sb.Append("EndCondition " + ec + " → 2: " + Mod(doc, f, "EndCondition", 2));
        }
        catch (Exception ex) { sb.Append("EndCondition okunamadı: " + ex.Message + "; "); }
        try { string mt = Mod(doc, f, "ThreadEndCondition", 2); sb.Append(mt == "" ? "ThreadEndCondition=2; " : mt); }
        catch (Exception ex) { sb.Append("ThreadEndCondition yazılamadı: " + ex.Message + "; "); }
        if (cosDepth > 0)
        {
            object sub = C(f, "GetFirstSubFeature");
            while (sub != null)
            {
                if ((string)C(sub, "GetTypeName2") == "CosmeticThread")
                {
                    try
                    {
                        object cd = C(sub, "GetDefinition");
                        C(cd, "AccessSelections", doc, new DispatchWrapper(null));
                        S(cd, "EndCondition", 1);   // kullanıcının sac dişleri 1 (0 = HoleWizard5'in bozuk "kör" varsayılanı)
                        S(cd, "BlindDepth", cosDepth);
                        bool ok = (bool)C(sub, "ModifyDefinition", cd, doc, new DispatchWrapper(null));
                        sb.Append(G(sub, "Name") + " EndCondition 1, BlindDepth " + cosDepth * 1000 + " mm: " + ok + "; ");
                    }
                    catch (Exception ex) { sb.Append("kozmetik diş yazılamadı: " + ex.Message + "; "); }
                }
                sub = C(sub, "GetNextSubFeature");
            }
        }
        C(doc, "ForceRebuild3", false);
        sb.Append(Tanim(f));
        log = sb.ToString();
        return f;
    }

    // (Eklendi 2026-11-24, kod turu Y1; 502-04-007'deki D007.KozmetikDissiz'den taşındı, sentez A1.) Kozmetik dişi OLMAYAN dişli delik,
    // kullanıcının sac yolu (502-04-007, orijinal veriyle birebir): HoleWizard5(4, 147, size, sonrakine kadar, matkap, V1 = t, V6 = 118°)
    // → ilk tip 33; ModifyDefinition sırasıyla Type 48 → CosmeticThreadType 0 → ThreadDiameter = matkap çapı → EndCondition 2 →
    // ThreadEndCondition 2. Sonuç: tip 48, kozmetik diş alt unsuru YOK, ThreadDiameter = matkap çapı (M8 t2: 72,64 mm³/delik).
    // Yüz Wizard ile seçilir (UseSelection = false → SelectByID2(x, y, z); true → önceden nesneyle seçilmiş yüz) ve ilk konum noktası
    // Wizard içinde MoveFirstPoint ile (x, y, z)'ye taşınır: D007'de yüz Select4 ile seçilince nokta rastgele düştü (çağrılmayan denemede delik
    // kısmen dışarı taştı, 44,23 mm³). D007'nin mod 1'i (kalan CosmeticThread alt unsurlarını silme) alınmadı: CosmeticThreadType 0 ile alt
    // unsur oluşmuyor; oluşursa günlüğe "BEKLENMİYORDU" yazılır. size 'M8', tapDrill 0.0068, t: sac kalınlığı (m). Yakın taraf havşası kapalı.
    // SINANDI (2026-11-24 kod turu, KT_Delik, t2 M8): iki yolda da (Wizard seçimi ve UseSelection = true) ilk tip 33 → tip 48, EndCondition 2,
    // ThreadEndCondition 2, CosmeticThreadType 0, ThreadDiameter 6,8, NearSideCounterSink False, kozmetik alt unsur 0, hata 0,
    // kaldırılan 72,63 mm³; delik kenarı istenen (x, y)'de 1 µm içinde.
    // İÇERİDE REBUILD: Wizard (MoveFirstPoint) + ModifyDefinition'lar + ForceRebuild3 (dosya başındaki nota bak).
    public static object TappedNoCosmetic(object doc, double x, double y, double z, string size, double tapDrill, double t, out string log)
    {
        var sb = new StringBuilder();
        object f = Wizard(doc, x, y, z, 4, 147, size, (short)2, tapDrill, 0.0, new double[] { t, 0, 0, 0, 0, Uc118 });
        if (f == null) { log = "HoleWizard5 null"; return null; }
        sb.Append("ilk tip " + Deger(C(f, "GetDefinition"), "Type") + "; ");
        sb.Append(Mod(doc, f, "Type", 48));                 // swTapThruCosmeticThread
        sb.Append(Mod(doc, f, "CosmeticThreadType", 0));    // kozmetik diş yok
        sb.Append(Mod(doc, f, "ThreadDiameter", tapDrill)); // kullanıcının verisi: matkap çapı
        try
        {
            int ec = Convert.ToInt32(G(C(f, "GetDefinition"), "EndCondition"));
            if (ec != 2) sb.Append("EndCondition " + ec + " → 2: " + Mod(doc, f, "EndCondition", 2));
        }
        catch (Exception ex) { sb.Append("EndCondition okunamadı: " + ex.Message + "; "); }
        try { string mt = Mod(doc, f, "ThreadEndCondition", 2); sb.Append(mt == "" ? "ThreadEndCondition=2; " : mt); }
        catch (Exception ex) { sb.Append("ThreadEndCondition yazılamadı: " + ex.Message + "; "); }
        C(doc, "ForceRebuild3", false);
        int nk = 0;
        object sub = C(f, "GetFirstSubFeature");
        while (sub != null) { if ((string)C(sub, "GetTypeName2") == "CosmeticThread") nk++; sub = C(sub, "GetNextSubFeature"); }
        sb.Append("kozmetik diş alt unsuru " + nk + (nk > 0 ? " (BEKLENMİYORDU)" : "") + "; ");
        object d2 = C(f, "GetDefinition");
        foreach (string p in new[] { "Type", "EndCondition", "ThreadEndCondition", "CosmeticThreadType", "ThreadDiameter", "ThruTapDrillDiameter", "NearSideCounterSink" })
            sb.Append(p + "=" + Deger(d2, p) + "; ");
        sb.Append("hata " + C(f, "GetErrorCode"));
        log = sb.ToString();
        return f;
    }

    // (Eklendi 2026-11-22.) Delik Sihirbazı unsurunun doğrulama özeti: Type, EndCondition, FastenerSize, ThreadDiameter,
    // TapDrillDiameter ve her kozmetik dişin Diameter / EndCondition / BlindDepth değeri. Hacim kontrolü bu verileri yakalamaz.
    // Kanıtlandı (test seti 2, 7 parça); eksikleri: tümünden tiplerde matkap çapı ve dişlide matkap derinliği 0 okunur, havşa alanları
    // yok, kozmetik diş Size boş. Bu alanlar için Tanim2 (çıktı biçimi değişmesin diye Tanim aynen kaldı).
    public static string Tanim(object feat)
    {
        var sb = new StringBuilder();
        object d = C(feat, "GetDefinition");
        foreach (string p in new[] { "Type", "EndCondition", "FastenerSize", "ThreadDiameter", "TapDrillDiameter", "ThreadDepth", "Depth" })
        {
            try
            {
                object v = G(d, p);
                if (v is double) sb.Append(p + "=" + Math.Round((double)v * 1000, 4) + "; ");
                else sb.Append(p + "=" + v + "; ");
            }
            catch { sb.Append(p + "=?; "); }
        }
        object sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            string t = (string)C(sub, "GetTypeName2");
            if (t == "CosmeticThread" || t == "DerivedCosmeticThread")
            {
                sb.Append(G(sub, "Name") + ": ");
                try
                {
                    object cd = C(sub, "GetDefinition");
                    foreach (string p in new[] { "Diameter", "EndCondition", "BlindDepth", "Size" })
                    {
                        try
                        {
                            object v = G(cd, p);
                            if (v is double) sb.Append(p + "=" + Math.Round((double)v * 1000, 4) + " ");
                            else sb.Append(p + "=" + v + " ");
                        }
                        catch { sb.Append(p + "=? "); }
                    }
                }
                catch { sb.Append("tanım okunamadı"); }
                sb.Append("; ");
            }
            sub = C(sub, "GetNextSubFeature");
        }
        return sb.ToString();
    }

    // (Eklendi 2026-11-22, 607-01-009: K607.Kapsam.) Çok gövdeli parçada HoleWizard5 yalnız ilk noktanın gövdesini keser; AddPoints
    // ile eklenen öteki gövdelerdeki noktalar delinmez, "sonrakine kadar" öteki gövdelerde derinliği 0 bırakır ve hata vermez.
    // Bu fonksiyon unsurun kapsamını, sınır kutusu tamamen kutu içinde kalan gövdelere ayarlar: FeatureScope = true,
    // AutoSelect = false, FeatureScopeBodies = DispatchWrapper[]. kutu: x0,y0,z0,x1,y1,z1 (m). Sonra kaldırılan hacmi elle hesapla karşılaştır.
    public static string Kapsam(object doc, object feat, double[] kutu)
    {
        var sec = new List<object>();
        foreach (object b in (object[])C(doc, "GetBodies2", 0, true))
        {
            double[] bb = (double[])C(b, "GetBodyBox"); double t = 1e-5;
            if (bb[0] >= kutu[0] - t && bb[1] >= kutu[1] - t && bb[2] >= kutu[2] - t && bb[3] <= kutu[3] + t && bb[4] <= kutu[4] + t && bb[5] <= kutu[5] + t) sec.Add(b);
        }
        return KapsamYaz(doc, feat, sec);
    }

    // Kapsam'ın gövde listesiyle sürümü (gövdeler GetBodies2'den; PSObject sarmalı açılır). Kanıt: Kapsam ile aynı tanım yolu.
    // KANITLANDI 2026-11-22 kod doğrulama (sina_e1, r1): üst üste iki gövdede tümünden havşa; @(Üst) → Alt Blok 32000'e döndü,
    // @(Alt, Üst) / @(Alt) birebir, kapat-aç sonrası kapsam kaldı. Dönen metindeki "kapsam gövde sayısı" AccessSelections'sız okunduğu
    // için her zaman -1 yazar (AccessSelections sonrası doğru sayı: 1); doğrulamayı gövde hacmiyle yap.
    public static string KapsamGovdeler(object doc, object feat, object[] govdeler)
    {
        var sec = new List<object>();
        foreach (object b in govdeler) sec.Add(Ac(b));
        return KapsamYaz(doc, feat, sec);
    }

    static string KapsamYaz(object doc, object feat, List<object> sec)
    {
        var arr = new DispatchWrapper[sec.Count];
        for (int i = 0; i < sec.Count; i++) arr[i] = new DispatchWrapper(sec[i]);
        object d = C(feat, "GetDefinition");
        C(d, "AccessSelections", doc, new DispatchWrapper(null));
        S(d, "FeatureScope", true);
        S(d, "AutoSelect", false);
        S(d, "FeatureScopeBodies", arr);
        bool ok = (bool)C(feat, "ModifyDefinition", d, doc, new DispatchWrapper(null));
        C(doc, "ForceRebuild3", false);
        object d2 = C(feat, "GetDefinition");
        return "gövde " + sec.Count + ", ModifyDefinition " + ok + ", kapsam gövde sayısı " + C(d2, "GetFeatureScopeBodiesCount") + ", AutoSelect " + G(d2, "AutoSelect");
    }

    // PowerShell PSObject sarmalını açar (yansımayla; System.Management.Automation başvurusu gerekmez).
    static object Ac(object o)
    {
        if (o == null) return null;
        Type t = o.GetType();
        if (t.FullName == "System.Management.Automation.PSObject")
        {
            PropertyInfo p = t.GetProperty("BaseObject");
            if (p != null) return p.GetValue(o, null);
        }
        return o;
    }

    // ===== 2026-11-22 akşam (test seti 2 sentezi, Y3) eklenenler; Tanim, Name, AddPoints ve ötekilerin davranışı değişmedi. =====

    // (Y3) Tanim'in genişletilmiş sürümü (Tanim'in çıktısını okuyan çağıranlar var; o değişmedi). Set 2'de Tanim'in eksikleri:
    // tümünden tiplerde (48, 25) matkap çapı ThruTapDrillDiameter / ThruHoleDiameter'da (TapDrillDiameter 0); dişlide matkap
    // derinliği TapDrillDepth (Depth 0); havşada ThruHoleDiameter, CounterBoreDiameter, CounterBoreDepth (Diameter, HoleDiameter,
    // HoleDepth, Depth 0); kozmetik diş Size boş. Okunamayan alan "=?" yazılır. Uzunluklar mm, açılar derece.
    // 2026-11-22 kod doğrulama: çalıştı (sina_a1/a2 tip 46/48, sina_c tip 25, sina_e tip 14, sina_f3 tip 22/25/havşa). Aynı gün eklenen
    // alanlar: HoleDiameter / HoleDepth (basit kör tip 22 çapı ve derinliği yalnız burada), yakın/uzak taraf havşası (SKILL §4: dişli
    // delikte NearSideCounterSink = False olmalı). Kozmetik dişte ThreadClass özelliği yok ("?" dönüyordu), listeden çıkarıldı.
    // (2026-11-24 kod turu Y1; 102-04-007.) Ayna unsurunda (MirrorPattern) delik alanları aynanın tanımında yok, hepsi "?" yazılıyordu:
    // artık kaynak Delik Sihirbazı unsurlarının alanları "ayna kaynağı '<ad>': …" önekiyle yazılır (kaynak birden çoksa her biri);
    // aynanın kendi kozmetik diş alt unsurları eskisi gibi sonda. Kaynak delik bulunamayan aynada ve öteki unsurlarda çıktı değişmedi.
    // SINANDI (2026-11-24 kod turu, KT_Delik): Sağ Düzlem aynasında kaynak (GetParents yolu) tip 48 okundu, eski sürüm hepsini "?" yazdı;
    // ayna dışı üç delikte (tip 48 × 2, tip 25) çıktı eski sürümle karakter karakter aynı.
    public static string Tanim2(object feat)
    {
        if (feat == null) return "unsur null";
        var sb = new StringBuilder();
        object d;
        try { d = C(feat, "GetDefinition"); } catch (Exception ex) { return "tanım okunamadı: " + ex.Message; }
        List<object> kaynak = null;
        string tn = "";
        try { tn = (string)C(feat, "GetTypeName2"); } catch { }
        if (tn == "MirrorPattern") kaynak = AynaKaynakDelikleri(feat, d);
        if (kaynak != null && kaynak.Count > 0)
        {
            foreach (object k in kaynak)
            {
                sb.Append("ayna kaynağı '" + G(k, "Name") + "': ");
                object kd = null;
                try { kd = C(k, "GetDefinition"); } catch { }
                if (kd == null) { sb.Append("tanım okunamadı; "); continue; }
                foreach (string p in Tanim2Alanlari) sb.Append(p + "=" + Deger(kd, p) + "; ");
            }
        }
        else
            foreach (string p in Tanim2Alanlari) sb.Append(p + "=" + Deger(d, p) + "; ");
        object sub = null;
        try { sub = C(feat, "GetFirstSubFeature"); } catch { }
        while (sub != null)
        {
            string t = (string)C(sub, "GetTypeName2");
            if (t == "CosmeticThread" || t == "DerivedCosmeticThread")
            {
                sb.Append(G(sub, "Name") + ": ");
                try
                {
                    object cd = C(sub, "GetDefinition");
                    foreach (string p in new[] { "Size", "Diameter", "EndCondition", "BlindDepth", "ApplyThread", "Standard" })
                        sb.Append(p + "=" + Deger(cd, p) + " ");
                }
                catch { sb.Append("tanım okunamadı"); }
                sb.Append("; ");
            }
            sub = C(sub, "GetNextSubFeature");
        }
        return sb.ToString();
    }

    static readonly string[] Tanim2Alanlari = { "Type", "EndCondition", "FastenerSize", "FastenerType2", "Standard2", "ThreadEndCondition", "CosmeticThreadType", "ThreadClass",
                                                "ThreadDiameter", "TapDrillDiameter", "ThruTapDrillDiameter", "ThruHoleDiameter", "HoleDiameter", "ThreadDepth", "TapDrillDepth", "ThruHoleDepth", "HoleDepth", "Depth",
                                                "CounterBoreDiameter", "CounterBoreDepth", "CounterSinkDiameter", "CounterSinkAngle", "DrillAngle",
                                                "NearSideCounterSink", "NearCounterSinkDiameter", "NearCounterSinkAngle", "FarSideCounterSink" };

    // (Y1) Ayna unsurunun kaynak Delik Sihirbazı (HoleWzd) unsurları: önce Feature.GetParents (AccessSelections gerektirmez), bulunamazsa
    // tanımın PatternFeatureArray'i. Boş liste → Tanim2 eski çıktıyı verir.
    static List<object> AynaKaynakDelikleri(object feat, object d)
    {
        var l = new List<object>();
        object[] ps = null;
        try { ps = C(feat, "GetParents") as object[]; } catch { }
        if (ps != null)
            foreach (object p in ps) { try { if (p != null && (string)C(p, "GetTypeName2") == "HoleWzd") l.Add(p); } catch { } }
        if (l.Count == 0)
        {
            object[] fs = null;
            try { fs = G(d, "PatternFeatureArray") as object[]; } catch { }
            if (fs != null)
                foreach (object p in fs) { try { if (p != null && (string)C(p, "GetTypeName2") == "HoleWzd") l.Add(p); } catch { } }
        }
        return l;
    }

    static string Deger(object d, string p)
    {
        try
        {
            object v = G(d, p);
            if (v == null) return "null";
            if (v is double)
            {
                double x = (double)v;
                if (p.EndsWith("Angle")) return Math.Round(x * 180 / Math.PI, 3) + "°";
                return Math.Round(x * 1000, 4).ToString();
            }
            string s = Convert.ToString(v);
            return s.Length == 0 ? "\"\"" : s;
        }
        catch { return "?"; }
    }

    // (Y3; 405-04-001'deki yol.) Eğri yüzeye açılan deliğin 3B konum taslağına MODEL koordinatında (m) nokta ekler:
    // EditSketch + SketchManager.CreatePoint(x,y,z). İkinci delik kendi yüzey normalinde açılır. Noktaları sonra ilişkiyle bağla
    // (nokta + düzlem sgCOINCIDENT, nokta + silindir yüzü sgCOINCIDENT, nokta + düzlemsel yüz ölçüsü → durum 3; unsurlar.md).
    // AddPoints 3B taslağa uygun değil (CreatePoint(x,y,0) yazar). Dönen: eklenen nokta sayısı; -1 konum taslağı yok, -2 taslak 3B değil.
    // 2026-11-22 kod doğrulama: ilk sürüm noktayı ekledi ama delik AÇILMADI (sina_c1: GetSketchPointCount 2, hacim aynı). Düzeltildi:
    // her nokta bulunduğu model yüzüne sgCOINCIDENT bağlanır (YuzBul). KANITLANDI (sina_c2/c3: Ø40/Ø20 boruda +X ve −Y noktaları,
    // eksenler (1,0,0) / (0,−1,0), ek kaldırılan 2 × 213,24 mm³ ≈ integral 213,28). Yüz bulunamayan nokta AddPoints3DGunluk'ta yazılır.
    public static int AddPoints3D(object app, object doc, object feat, double[] xyz)
    {
        object skf = PositionSketch(feat);
        if (skf == null) return -1;
        if ((string)C(skf, "GetTypeName2") != "3DProfileFeature") return -2;
        C(doc, "ClearSelection2", true);
        C(skf, "Select2", false, 0);
        C(doc, "EditSketch");
        object skm = G(doc, "SketchManager");
        S(skm, "AddToDB", true);
        int n = 0;
        var yeniler = new List<object>(); var konum = new List<double[]>();
        try
        {
            for (int i = 0; i + 2 < xyz.Length; i += 3)
            {
                object p = C(skm, "CreatePoint", xyz[i], xyz[i + 1], xyz[i + 2]);
                if (p != null) { n++; yeniler.Add(p); konum.Add(new[] { xyz[i], xyz[i + 1], xyz[i + 2] }); }
            }
        }
        finally { S(skm, "AddToDB", false); }
        // Düzeltme (2026-11-22 kod doğrulama, sina_c1): serbest nokta konum taslağına eklenir ama delik AÇILMAZ (GetSketchPointCount 2,
        // hacim değişmedi). İlk noktada sihirbazın kendi "yüzde" ilişkisi var; ek noktaya da bulunduğu model yüzüyle sgCOINCIDENT gerekir.
        var sb = new StringBuilder();
        for (int i = 0; i < yeniler.Count; i++)
        {
            double[] q = konum[i];
            object yuz = YuzBul(doc, q[0], q[1], q[2], 1e-6);
            string yer = "(" + Math.Round(q[0] * 1000, 3) + ", " + Math.Round(q[1] * 1000, 3) + ", " + Math.Round(q[2] * 1000, 3) + ")";
            if (yuz == null) { sb.Append(yer + ": yüz bulunamadı (delik açılmaz); "); continue; }
            C(doc, "ClearSelection2", true);
            C(yeniler[i], "Select4", false, new DispatchWrapper(null));
            C(yuz, "Select4", true, new DispatchWrapper(null));
            C(doc, "SketchAddConstraints", "sgCOINCIDENT");
            sb.Append(yer + ": yüze çakışık; ");
        }
        C(doc, "ClearSelection2", true);
        AddPoints3DGunluk = sb.ToString();
        C(doc, "InsertSketch2", true);
        C(doc, "ForceRebuild3", false);
        return n;
    }

    // AddPoints3D'nin son çağrısında her noktanın yüz ilişkisi (yüz bulunamayan noktada delik açılmaz).
    public static string AddPoints3DGunluk = "";

    // Model noktasının (m) üzerinde durduğu yüz: bütün katı gövdelerin yüzlerinde GetClosestPointOn, en yakın olan (tol m içinde); yoksa null.
    public static object YuzBul(object doc, double x, double y, double z, double tol)
    {
        object enIyi = null; double enAz = double.MaxValue;
        object[] govdeler = C(doc, "GetBodies2", 0, true) as object[];
        if (govdeler == null) return null;
        foreach (object b in govdeler)
        {
            object[] yuzler = C(b, "GetFaces") as object[];
            if (yuzler == null) continue;
            foreach (object f in yuzler)
            {
                double[] p = C(f, "GetClosestPointOn", x, y, z) as double[];
                if (p == null || p.Length < 3) continue;
                double d = Math.Sqrt((p[0] - x) * (p[0] - x) + (p[1] - y) * (p[1] - y) + (p[2] - z) * (p[2] - z));
                if (d < enAz) { enAz = d; enIyi = f; }
            }
        }
        return enAz <= tol ? enIyi : null;
    }

    // (Y3/K13) Name'in genişletilmiş sürümü: deliği, konum taslağını ("<ad> Konumları") ve varsayılan adlı (Çizim<N>) öteki alt
    // taslakları ("<ad> Profili"; birden çoksa "<ad> Profili 2" ...) adlandırır. Kontrol.Rapor2 Delik Sihirbazı alt taslaklarının
    // varsayılan adını sorun sayar (405-04-001). Name'in davranışı değişmedi. Dönen: yapılanların günlüğü.
    // KANITLANDI 2026-11-22 kod doğrulama: 3B konum taslaklı (sina_c2/c3: "3B Çizim1" → Konumları, "Çizim2" → Profili) ve düzlemsel
    // (sina_f3: Çizim3 → Konumları, Çizim2 → Profili; kozmetik dişe dokunmaz) deliklerde; adlar kapat-aç sonrası kaldı (sina_r1).
    // REBUILD YAPMAZ: yalnız unsur ve alt taslak adlarını yazar (kodda ForceRebuild3 / EditSketch yok). SINANDI (2026-11-24 kod turu,
    // KT_Delik): Name2'den önce alınan ham delik kenarı iki Name2 çağrısından sonra okundu; kontrol: ForceRebuild3'ten sonra aynı kenar
    // RPC_E_DISCONNECTED verdi.
    public static string Name2(object feat, string name)
    {
        var sb = new StringBuilder();
        S(feat, "Name", name);
        object pos = PositionSketch(feat);
        if (pos != null) { string eski = (string)G(pos, "Name"); S(pos, "Name", name + " Konumları"); sb.Append(eski + " → " + name + " Konumları; "); }
        int k = 0;
        object sub = C(feat, "GetFirstSubFeature");
        while (sub != null)
        {
            string t = (string)C(sub, "GetTypeName2");
            if (t == "ProfileFeature" || t == "3DProfileFeature")
            {
                string ad = (string)G(sub, "Name");
                if (System.Text.RegularExpressions.Regex.IsMatch(ad, @"^(Çizim|3BÇizim|3B Çizim|Sketch|3DSketch)\s?\d+$"))
                {
                    k++;
                    string yeni = name + " Profili" + (k > 1 ? " " + k : "");
                    S(sub, "Name", yeni); sb.Append(ad + " → " + yeni + "; ");
                }
            }
            sub = C(sub, "GetNextSubFeature");
        }
        return sb.ToString();
    }
}
