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

### Ö-20261205-01 · ChatGPT ilk değerlendirmesi: denetim başlıkları, 6 aşamalı yol haritası, ek dosya talebi (05.12.2026)
- **Öneri**: 10 denetim başlığı (uluslararası proje kârlılığı–AKV, ÇVÖA ülke doğrulaması, 2027 tahmini/kesin tutar ayrımı, KDV tevkifatı, kâr dağıtımı, kredi/BSMV/KKDF, amortisman, değerleme çarpanları, finansal sağlık puanı, iş kurma kaynakları); 6 aşamalı yol haritası; 6 ek dosya.
- **Mevcut durum**: Yanıtta henüz somut bulgu (hatalı formül/oran) yok; başlıklar denetim planıdır.
- **Claude görüşü**: Uygula.
  - Denetim başlıkları mevcut yol haritasıyla uyumlu; ChatGPT'nin aşamaları bizim §2–§4 ile örtüşüyor (Aşama 1 = bağımsız doğrulama, 2–3 = SEO/GEO ve ülke sayfaları, 5 = vaka analizleri/rehberler, 6 = ölçüm).
  - "2027 tahmini tutarlar" başlığı kontrol edildi: 2027 tutarı kesinmiş gibi kullanılan tek yer değer artış aracıydı (191.745 TL). GVK md. 123/2 (%5'i aşmayan kesirler dikkate alınmaz) ve geçmiş yılların ilan edilen tutarları (2025: 120.000, 2026: 150.000) dikkate alınarak araçta **tahmini 190.000 TL** olarak işaretlendi; kesin tutar tebliğle güncellenecek.
  - İstenen dosyalar üretildi: 3 → SITE-ENVANTERI.md (otomatik), 4 → SEO-GEO-DURUMU.md, 5 → DEGISIKLIK-GECMISI.md, 6 → YOL-HARITASI.md, 7 → HESAPLAMA-TESTLERI.md (çalışan koddan alınmış örnek sonuçlar; ChatGPT'nin "formül doğru yazılsa da kod yanlış hesaplayabilir" uyarısı yerinde). 8 numaralı denetim dosyasını ChatGPT hazırlayacak.
- **Bu çalışmada Claude'un kendi tespitleri**: (1) `kaynak/` ve `araclar/` klasörleri canlı sitede erişilebilir durumdaydı → `_config.yml` ile yayından çıkarıldı; (2) 60'tan fazla sayfada meta açıklama 165 karakteri aşıyor; (3) KVKK sayfasında H1 yok; (4) çerez politikası "cihaza bilgi kaydetmez" diyor, oysa site işlevsel amaçla tarayıcı belleği (localStorage) kullanıyor (taslak kaydetme, uygulama bandı, `?sayma=1`) → metin hukuki açıdan gözden geçirilmeli.
- **Sonraki adım**: ChatGPT, HESAPLAMA-TESTLERI.md'deki her sonucu bağımsız hesaplayıp yalnızca farkları, kaynak bağlantısıyla bildirecek.
- Karar (Serdar Saraç): bekleniyor
