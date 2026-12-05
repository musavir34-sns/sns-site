# Öneri değerlendirme ve karar defteri

ChatGPT (veya başka kaynak) önerileri burada kayda geçer. Değerlendirmeyi Claude teknik açıdan yapar, kararı Serdar Saraç verir.

## Şablon

```
### Ö-AAAAAAGG-NN · <kısa başlık>
- Kaynak: ChatGPT / diğer · tarih
- Öneri: <ne öneriliyor>
- Mevcut durum: <sitede bugün ne var; ilgili dosya/adres>
- Uyumluluk: <statik yapı, dil bölümleri, TÜRMOB kuralları, KVKK, erişilebilirlik ile uyumlu mu>
- Risk: <neyi bozabilir, geri alınabilir mi>
- İş yükü: küçük / orta / büyük
- Claude görüşü: Uygula · Değiştirerek uygula · Ertele · Önerilmez — <gerekçe>
- Alternatif(ler): <varsa, gerekçesiyle>
- Karar (Serdar Saraç): <karar> · <tarih>
- Uygulama: <commit / yol haritası maddesi>
```

## Karar defteri

### Ö-20261204-01 · "Dijital görünürlük, SEO ve yapay zekâ stratejisi" raporu (ChatGPT, 04.12.2026)
- **Uygulanmış durumda** (raporun yazıldığı sırada sitede zaten vardı veya o gün tamamlandı): robots.txt yapay zekâ botlarına açık; site haritası; IndexNow; Search Console/Bing/Yandex; Schema (AccountingService, Person, FAQPage, WebApplication, BreadcrumbList); llms.txt; TR/EN/AR/FA + hreflang; araçlarda yazar ve güncelleme tarihi; ÇVÖA ülke rehberi; Libya akreditif yazısı; aylık bülten.
- **Uygula**: mesleki yazar profili (Hakkımızda, 05.12.2026'da yayında); isimsiz vaka analizleri; ülke sayfaları (önce Libya); makale standardı (kısa cevap, tablo, kaynak, kontrol tarihi — mevcut yazılarla büyük ölçüde uyumlu).
- **Değiştirerek uygula**: "Veri merkezi" → önce araçların kaynak eksikleri, sonra indirilebilir tablolar.
- **Önerilmez**: GA4 (çerez/KVKK), ülke kodlu Arapça hreflang (ayrı içerik yok), şimdilik site içi yapay zekâ asistanı (mesleki sorumluluk).
- **Not**: rapordaki Arapça arama ifadeleri tablosu PDF'te bozuk; kullanılmadan önce anadil kontrolü gerekir. Rapordaki puanlar ölçüm değil, tahmindir.
- Karar (Serdar Saraç): yol haritasına alındı · 05.12.2026
