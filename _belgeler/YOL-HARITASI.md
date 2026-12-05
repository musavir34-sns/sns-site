# Yol haritası

Son güncelleme: 05.12.2026. Durum işaretleri: ✅ tamamlandı · 🔄 sürüyor · ⏳ sırada · 🕓 girdi/onay bekliyor · ⏸ ertelendi · ✖ önerilmiyor

## 1. Temel altyapı ✅
- ✅ Statik site, GitHub Pages, ayrı adresli bölüm sayfaları, site haritası (`lastmod`), robots.txt (arama ve yapay zekâ botlarına açık), llms.txt
- ✅ Search Console, Bing Webmaster, Yandex doğrulaması; IndexNow
- ✅ Yapılandırılmış veri: AccountingService, Person, Article, FAQPage, WebApplication, BreadcrumbList
- ✅ TR / EN / AR / FA dil bölümleri ve hreflang
- ✅ Erişilebilirlik (axe testi CI'da), çerezsiz ölçüm, `?sayma=1` büro istisnası
- ✅ Hesaplama Merkezi (35+ araç, kategoriler, PWA/çevrimdışı), aylık bülten arşivi ve PDF, Hakkımızda anlatısı (05.12.2026)
- ✅ Proje belgeleri (`_belgeler/`), formül/kaynak dökümü otomatik

## 2. Sırada ⏳ (öncelik sırasıyla)
1. ✅ **Eksik formül/kaynak tamamlama** (05.12.2026): Commercial Invoice/Packing List, Incoterms, Kâr marjı, 12 aylık nakit akış kaynak listeleri; Türkiye'de iş kurma maliyetine 4 dilde formül bölümü. Tüm araçlarda formül ve kaynak var.
2. ⏳ **EN / AR / FA "About" sayfaları**: Türkçe Hakkımızda anlatısıyla eşitleme (AR/FA anadil kontrolü sonrası yayın).
3. ⏳ **İlk isimsiz vaka analizi**: Irak'ta medya merkezi projesi — ihracat yapısı ve finansal kontrol (yöntem ayrıntısı verilmeden).
4. ⏳ **Yazı ↔ araç çapraz bağlantıları**: her yazıda ilgili araç, her araçta ilgili yazı.
5. ⏳ **Ülke sayfaları**: önce Libya, sonra Katar ve Irak (TR/EN/AR); yalnızca gerçek deneyime dayalı; yerel mevzuat bölümleri "yerel meslek mensubuyla teyit" uyarılı.
6. ⏳ **Araç SSS'leri**: en çok kullanılan 8–10 araca kısa SSS (FAQPage).

7. ⏳ **Meta açıklamaların kısaltılması** (≤ 160 karakter) — SITE-ENVANTERI.md listesine göre; önce Hesaplama Merkezi ve yabancı dil sayfaları.
8. ⏳ **KVKK sayfasına H1**; **çerez politikasında tarayıcı belleği (localStorage) ifadesinin** işlevsel kullanımı kapsayacak şekilde düzeltilmesi (Serdar Bey onayıyla, yasal metin).
9. ⏳ **Bağımsız denetim (ChatGPT)**: HESAPLAMA-TESTLERI.md üzerinden araç sonuçlarının doğrulanması; bulgular ONERI-DEGERLENDIRME.md'ye.
10. ✅ `kaynak/` ve `araclar/` klasörleri yayından çıkarıldı (`_config.yml`, 05.12.2026).
11. ✅ Değer artış aracında 2027 istisnası "tahmini 190.000 TL" olarak işaretlendi (05.12.2026).

## 3. Girdi veya onay bekleyen 🕓
- 🕓 Profesyonel portre fotoğrafı; plaket ve belgelerin net fotoğrafları (Hakkımızda "Belgeler").
- 🕓 Aylık bülten zamanlanmış görevinin metninde adres (49/1 İç Kapı No: 2) ve e-posta düzeltmesi; onaydan sonra bültenin siteye eklenmesi adımı.
- 🕓 Araç kullanımı, PDF indirme, WhatsApp/telefon tıklaması için çerezsiz olay sayaçları (öneri sunuldu).
- 🕓 Google Search Console sorgu raporlarının aylık incelenmesi (Serdar Bey'in girişi gerekiyor).
- 🕓 Google İşletme Profili doğrulaması; Apple İşletme konum incelemesi.

## 4. Dönemsel bakım
- Ocak ve Temmuz: yıllık parametreler (gelir vergisi tarifesi, asgari ücret, SGK taban/tavan, kıdem tavanı, maktu tutarlar, binek oto sınırları) — zamanlanmış kontrol görevi var.
- Her ayın başı: aylık bülten taslağı (zamanlanmış görev) → onay → site + PDF.
- Ocak 2027: Aralık 2026 Yİ-ÜFE ile değer artış aracı; 2027 tarifesi yayımlanınca tüm araçlar.
- Her hafta: TÜRMOB/İSMMMO mevzuat taraması raporu (zamanlanmış görev).

## 5. Ertelenen veya önerilmeyen (gerekçeli)
- ⏸ **Sitede yapay zekâ asistanı**: verdiği cevaplar mesleki sorumluluk doğurur; içerik kütüphanesi olgunlaşınca yeniden değerlendirilecek.
- ✖ **Google Analytics 4**: çerez onayı ve KVKK yurt dışı aktarım açık rızası gerektirir; çerezsiz ölçüm bu ölçekte yeterli.
- ✖ **Ülke kodlu Arapça hreflang (ar-LY, ar-QA, ar-IQ)**: ayrı içerik olmadıkça gereksiz; tek `ar` yeterli.
- ⏸ **Tarihsel veri merkezi (CSV/JSON indirme)**: değerli, ancak önce mevcut araçların kaynak eksikleri kapanmalı.
