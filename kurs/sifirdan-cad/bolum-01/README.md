# Bölüm 1: Kurulum: Claude, Codex, Antigravity + CAD araçları

**Sıfırdan Yapay Zekâ ile CAD** · 8 Aralık 2026 Salı, 22:00 (TRT)

Saat notu: seri yayınları Salı ve Perşembe, 21:00 ile 23:00 arasında. Bazen 21:00'de, bazen 22:00'de başlıyoruz; bu akşam 22:00. Kesin saat her yayının YouTube sayfasında.

Yayın: https://youtu.be/xC7chdxmgaU

← [Kurs sayfası](../README.md)

Serinin ilk bölümü kurulum günü. Üç yapay zekâ ajan aracını (Claude Code, OpenAI Codex, Google Antigravity) ve dört CAD tarafını (SolidCraft, build123d, FreeCAD, Fusion 360) kuruyor, hepsinin gerçekten çalıştığını yayında deniyoruz. Sonra serinin geri kalanında birlikte büyüteceğimiz ajan merkezini, [turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent)'ı kurmaya başlıyoruz.

> **Durum (8 Aralık 2026):** turkisi-cad-agent'ta dört program adaptörü, 13 skill, 7 rol ve ortak kurallar ilk taslak olarak yazıldı. **SolidCraft ve build123d** MCP'si bir Windows makinede çalıştırıldı ve duman testi parçası ölçüldü (40 x 30 x 10 mm blok, Ø8 delik, 11497.345 mm³). **FreeCAD ve Fusion 360** kaynak repolardan yazıldı, henüz denenmedi: yayında birlikte deneyeceğiz. 51 bilgi kartı hâlâ taslak (stub). Repoyu klonlayıp `programs/<program>/smoke-test.md` adımlarını kendi bilgisayarınızda deneyebilirsiniz.

## Bu bölümde

- Claude, Codex ve Antigravity kurulumu
- SolidCraft + Python + build123d + FreeCAD kurulumu
- Fusion 360 MCP bağlantısı
- Hepsinden smoke test
- turkisi-cad-agent hub'ını kurmaya başlıyoruz

[![Bölüm 1 planı: kurulum günü, altı adımlık yayın akışı](gorsel/06-bolum-plani-1280.png)](gorsel/06-bolum-plani.png)

## Yayın akışı

1. **Ajan araçları:** Claude, Codex, Antigravity kurulumu
2. **CAD tarafı:** SolidCraft + Python + build123d + FreeCAD
3. **Fusion 360 MCP bağlantısı**
4. **Smoke test:** hepsi çalışıyor mu, her araçtan küçük bir deneme
5. **turkisi-cad-agent'ı klonla,** mimariyi gez
6. **İlk dosyaları birlikte doldur:** bir PROGRAM.md, bir smoke-test

## Kurulum kontrol listesi

Kurulum komutları ve sürüm numaraları bilerek burada yok: hepsini yayında, o günkü resmî sayfadan doğrulayarak yapıyoruz.

**Ajan araçları**

- [ ] [Claude Code](https://claude.com/claude-code)
- [ ] [OpenAI Codex](https://openai.com/codex)
- [ ] [Google Antigravity](https://antigravity.google)

**CAD tarafı**

- [ ] [SolidCraft](https://github.com/tangency-labs/solidcraft)
- [ ] [Python](https://www.python.org)
- [ ] [build123d](https://github.com/gumyr/build123d)
- [ ] [FreeCAD](https://www.freecad.org)
- [ ] [Fusion 360](https://www.autodesk.com/products/fusion-360) ve MCP bağlantısı

**Smoke test**

- [ ] Her ajan aracı bir soruya cevap veriyor
- [ ] Her CAD programına ajan üzerinden basit bir parça çizdirildi ve ölçüldü

## Araçların üç katmanı: birincil kaynaklar

Her CAD aracının üç katmanı var: **programın kendisi**, onu ajana açan **MCP sunucusu** ve işi tarif eden **skill'ler**. Bu katmanları nereden aldığımız önemli. İlk yayında birincil kaynakları kullanıyoruz; eksik kalanı seri ilerledikçe [turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent) içinde kapatacağız.

| Program | CAD | MCP | Skill |
|---|---|---|---|
| SolidCraft | [tangency-labs/solidcraft](https://github.com/tangency-labs/solidcraft) | aynı repo (programla birlikte gelir) | aynı repo: [`skills/`](https://github.com/tangency-labs/solidcraft/tree/main/skills) |
| build123d | [gumyr/build123d](https://github.com/gumyr/build123d) | [pzfreo/build123d-mcp](https://github.com/pzfreo/build123d-mcp) | aynı repo, MCP ile birlikte gelir |
| Fusion 360 | [Autodesk Fusion 360](https://www.autodesk.com/products/fusion-360) | [faust-machines/fusion360-mcp-server](https://github.com/faust-machines/fusion360-mcp-server) | kaynakta yok: hub'da yazacağız |
| FreeCAD | [FreeCAD](https://www.freecad.org) | [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp) | kaynakta yok: hub'da yazacağız |

SolidCraft isteğe bağlı olarak komut satırından (CLI) da kullanılabilir; o da aynı repoda.

### Bütün linkler tek görüntüde

Telefonla QR'ı okutun: ders sayfası, hub, dört programın kaynakları, ajan araçları ve uv.

[![Bu akşam gereken bütün linkler QR kod olarak](gorsel/07-kaynaklar-1280.png)](gorsel/07-kaynaklar.png)

## turkisi-cad-agent mimarisi

[turkisi-cad-agent](https://github.com/TurkisiEngineering/turkisi-cad-agent), mekanik CAD için modelden bağımsız bir ajan merkezi: tek repo, üç ajan aracı, dört CAD programı. Aşağıdaki beş görsel yapıyı adım adım anlatıyor.

### 1 · Büyük resim

[![Büyük resim: üç ajan aracı, AGENTS.md yönlendiricisi, üç katman ve dört CAD programı](gorsel/01-buyuk-resim-1280.png)](gorsel/01-buyuk-resim.png)

- Üç ajan aracı da aynı yönlendiriciyi okur: `AGENTS.md`. Claude Code için `CLAUDE.md` tek satırdır: `@AGENTS.md`.
- `AGENTS.md` kısa bir tablo: hangi program, hangi skill, hangi MCP.
- Altında üç katman var: **PROGRAM + MCP** (`programs/`, programa nasıl bağlanılır), **SKILL** (`skills/`, iş nasıl yapılır), **BİLGİ** (`knowledge/`, mühendislik kartları, ihtiyaç olunca okunur).
- En altta dört CAD programı. Yandaki `agents/` klasörü rolleri tutar: spec-writer, cad-modeler, verifier, design-reviewer, dfm-reviewer, drafter, renderer.

### 2 · Klasör yapısı

[![Klasör yapısı: elle yazılan tek kaynak ve üretilen klasörler](gorsel/02-klasor-agaci-1280.png)](gorsel/02-klasor-agaci.png)

- Üstteki büyük kutu **elle yazılan tek kaynak**: `AGENTS.md`, `programs/`, `skills/`, `knowledge/`, `agents/`, `shared/`, `templates/`, `tools/`.
- Her program klasöründe aynı dosyalar: `PROGRAM.md`, `mcp.json`, `install-windows.md`, `smoke-test.md`, `conventions.md`, `known-traps.md`, `verify.md`, `examples/`.
- Skill'ler iki grup: önce `using-cad-agent` (programı tanı, yalnız onu yükle), sonra programa özel `cad-*` skill'leri ve programdan bağımsız işler (`design-spec`, `cad-verify`, `design-review`, `dfm-review`, `step-exchange`, `render-views`, `technical-drawing`, `reverse-engineering`).
- Alttaki kesik çizgili kutu **üretilir, elle düzenlenmez**: `.claude/`, `.agents/`, `.codex/`, `.mcp.json`, `registry.json`.

### 3 · Tek kaynak, üç araç

[![Tek kaynak, üç araç: tools/sync.py kaynağı Claude Code, Codex ve Antigravity'nin okuduğu yerlere kopyalar](gorsel/03-tek-kaynak-uc-arac-1280.png)](gorsel/03-tek-kaynak-uc-arac.png)

Her araç talimatı, skill'leri, MCP ayarını ve alt ajanları farklı bir yerden okur (araçların belgelerinden doğrulandı, 8 Aralık 2026):

| | Claude Code | Codex | Antigravity |
|---|---|---|---|
| Talimat | `CLAUDE.md` → `@AGENTS.md` | `AGENTS.md` | `AGENTS.md` |
| Skill | `.claude/skills/` | `.agents/skills/` | `.agents/skills/` |
| MCP | `.mcp.json` | `.codex/config.toml` | `.agents/mcp_config.json` |
| Alt ajan | `.claude/agents/*.md` | `.codex/agents/*.toml` | `.agents/agents/*.md` |

Biz yalnız tek yeri düzenleriz (`AGENTS.md`, `programs/`, `skills/`, `knowledge/`, `agents/`). `python tools/sync.py` araçlara özel kopyaları yazar, `python tools/validate.py` adları, boyutları ve bağlantıları denetler. Kopya üretilir, symlink yok: Windows'ta bozulmaz.

### 4 · Bir istek nasıl yol alır

[![Bir istek nasıl yol alır: FreeCAD'de 2 mm sacdan L braket örneği, altı adım ve kademeli yükleme](gorsel/04-yonlendirme-1280.png)](gorsel/04-yonlendirme.png)

Örnek istek: *"FreeCAD'de 2 mm sacdan L braket çiz"*

1. `AGENTS.md` programı tanır: FreeCAD.
2. Yalnız `cad-freecad` skill'i yüklenir; diğer üç programın skill'i bağlama girmez.
3. MCP: `freecad` ([freecad-mcp](https://github.com/neka-nat/freecad-mcp), eklenti + RPC; yayında doğrulanacak).
4. Bilgi: `knowledge/INDEX.md` üzerinden yalnız `sheet-metal-design` ve `sheet-metal-dfm` kartları okunur.
5. Doğrula: `cad-verify` ölçer, şartnameyle karşılaştırır.
6. `design-review` karar verir: ONAY ya da DÜZELT.

Sağdaki çubuk **kademeli yükleme**yi gösterir: önce yalnız skill adları ve açıklamaları, eşleşince `SKILL.md`, gerekince kartlar. Oranlar temsilî, ölçüm değil.

### 5 · Bilgi katmanı

[![Bilgi katmanı: 11 alan, 51 kart ve bir kartın anatomisi](gorsel/05-bilgi-katmani-1280.png)](gorsel/05-bilgi-katmani.png)

- `knowledge/` içinde **11 alan, 51 kart**: materials (3), tolerancing (5), fastening-joining (7), mechanisms (7), machine-elements (7), dfm-moulding (5), dfm-machining (3), dfm-additive (4), dfm-other (3), assembly (2), enclosures (5). `00-meta` yalnız kart şablonunu ve TR-EN sözlüğü tutar, sayılmaz.
- Vektör veritabanı yok: ajan `INDEX.md`'yi okur, gereken düz dosyayı açar.
- Her kartın başında aynı alanlar: `id`, `title`, `domain`, `summary`, `when_to_use`, `keywords`, `status`, `sources`. Gövdede: Özet, Temel kurallar, Sayılar (değer | birim | kaynak), Kontrol listesi, CAD'de doğrula.
- Bugün hepsi taslak (stub): seri boyunca birlikte dolduracağız.

### Sekiz tasarım ilkesi

1. **Tek kaynak, araçlara üretim:** elle bir yer düzenlenir, araçlara özel kopyalar üretilir.
2. **Kısa AGENTS.md + yönlendirme tablosu:** bağlam dosyası küçük kalır, ayrıntı yönlendirdiği yerdedir.
3. **Her skill bir klasör, ad = klasör adı.**
4. **Kademeli yükleme:** önce yalnız ad + açıklama, eşleşince `SKILL.md`, gerekince `references/`.
5. **Bilgi ile prosedür ayrı:** "ne doğru" kartlarda, "nasıl yapılır" skill'lerde.
6. **Vektör veritabanı yok:** `INDEX.md` + düz dosya, ajan arayıp okur.
7. **Ölçmeden konuşmayız:** her iddia ölçümle.
8. **Şablon + doğrulama (CI):** yeni dosya şablondan başlar, `validate.py` denetler.

## Neden böyle

Bu yapıyı kurmadan önce en çok yıldız alan açık kaynak ajan repolarını inceledik ve işe yarayan kalıpları aldık: [obra/superpowers](https://github.com/obra/superpowers), [anthropics/skills](https://github.com/anthropics/skills), [wshobson/agents](https://github.com/wshobson/agents), [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills), [github/awesome-copilot](https://github.com/github/awesome-copilot). Skill biçimi [agentskills.io](https://agentskills.io) belirtimine, bağlam dosyası [agents.md](https://agents.md) standardına dayanıyor. Bu sayede aynı içerik üç aracın her birinde kendi yerinden okunuyor ve hiçbir araca bağlı kalmıyoruz.

## Yayında birlikte yapacaklarımız

- [x] Dört programın `PROGRAM.md`, `smoke-test.md` ve skill dosyalarının ilk taslağı (yayın öncesi yazıldı)
- [x] SolidCraft ve build123d MCP yolu doğrulandı (bir Windows makinede)
- [ ] Herkes kendi bilgisayarında: repoyu klonla, bir programın `smoke-test.md` adımlarını uygula, hacmi ölç
- [ ] FreeCAD ve Fusion 360 duman testi (geçerse `mcp.json` içinde `active` yapılır)
- [ ] Codex ve Antigravity ile aynı hub'ın denenmesi
- [ ] `python tools/sync.py` ve `python tools/validate.py` ile üretim ve denetim

## Sonraki bölüm

[Bölüm 2: Yazıyla CAD: MCP + GUI ile metinden modele](../bolum-02/)

---

Görseller `gorsel/` klasöründe (1920x1080 PNG; sayfada 1280 px hafif kopyaları gösteriliyor, tıklayınca tam boy açılır). Kaynakları `gorsel/src/`: `python gorsel/src/uret.py` hepsini yeniden üretir.
