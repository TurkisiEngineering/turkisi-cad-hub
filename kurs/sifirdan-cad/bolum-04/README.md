# Bölüm 4: design-spec.md: kaliteli girdi nasıl hazırlanır

**Sıfırdan Yapay Zekâ ile CAD** · 17 Aralık 2026 Perşembe, 21:00 (TRT)

[Canlı yayını izle](https://youtu.be/Uyi-0OIiNaU) · [Serinin tüm bölümleri](../README.md) · [Toplulukta soru sor](https://github.com/TurkisiEngineering/turkisi-cad-hub/discussions)

## Havalı mafsallı mengene

[![Havalı mengene: kol sıkılı konumdan 96°'ye açılıp kapanıyor](havali-mengene/views/havali-mengene-hareket.gif)](havali-mengene/)

Görsel yok, teknik resim yok, yalnızca bir [`DESIGN_SPEC.md`](havali-mengene/DESIGN_SPEC.md) var. Yapay zekâ bu dosyadan 11 parçalı, 13 gövdelik bir havalı mengeneyi SolidWorks'te kurdu, şartnamedeki kabul tablosuyla gövde gövde karşılaştırdı, mate'leri bağladı ve mekanizmayı hareket ettirdi.

- **Ölçülebilir şartname:** her gövdenin hacmi, ağırlık merkezi ve dış kutusu şartnamede yazılı. 13 gövdenin 12'si şartname toleransı içinde (H1 vidanın ağırlık merkezi x'i ayrılıyor), montaj hacmi %0,01 içinde.
- **Kasıtlı tuhaflıklar ve belirsizlikler açıkça yazılı:** modelci uydurmak yerine şartnamenin kararını uyguladı.
- **Çıktılar:** SolidWorks dosyaları, STEP, SolidCraft `.sc`, kurulum betikleri ve notlar.

**[Projenin tüm dosyalarına git →](havali-mengene/)**

← [Kurs sayfası](../README.md)
