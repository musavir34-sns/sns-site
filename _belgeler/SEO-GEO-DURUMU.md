# SEO, GEO ve AEO durumu

Son güncelleme: 05.12.2026. Sayfa bazında ayrıntı ve otomatik kontroller: [SITE-ENVANTERI.md](SITE-ENVANTERI.md).

## Uygulanmış olanlar

| Alan | Durum |
| --- | --- |
| Tarama erişimi | `robots.txt` tüm botlara açık (arama ve yapay zekâ botları dahil), site haritası bildirili |
| Site haritası | `sitemap.xml`: 100 adres, `lastmod` Git son değişiklik tarihinden |
| Anlık bildirim | IndexNow (Bing, Yandex vb.) her gönderimde değişen adresleri bildirir |
| Doğrulama | Google Search Console, Bing Webmaster Tools, Yandex Webmaster |
| Yapay zekâ özeti | `llms.txt`: büro kimliği, adres, iletişim, bölüm ve araç listesi |
| Dil | TR / EN / AR / FA; karşılıklı `hreflang` ve `x-default` |
| Yapılandırılmış veri | AccountingService ve Person (her sayfa), Article (yazılar), FAQPage (SSS'li sayfalar), WebApplication + BreadcrumbList (araçlar) |
| Kimlik tutarlılığı | Unvan, sicil no, adres, telefon ve e-posta tüm sayfalarda, llms.txt'de ve yapılandırılmış veride aynı |
| Yazar ve güncellik | Araçlarda "Son güncelleme / Hazırlayan"; yazılarda yazar ve tarih; Hakkımızda'da birinci ağızdan özgeçmiş ve belgeli halka arz künyesi |
| Kaynak gösterimi | Araçlarda mevzuat kaynakları ve formüller; döküm: HESAPLAMA-KAYNAKLARI.md |
| Paylaşım | Open Graph / sosyal kartlar, sayfa bazında görsel |
| Teknik | Statik HTML, hızlı yükleme, mobil uyum, erişilebilirlik testi (axe) her gönderimde, PWA |
| Ölçüm | Cloudflare Web Analytics ve Metricool (çerezsiz); büro cihazları `?sayma=1` ile hariç; ölçüm kodu yalnız snsdanismanlik.com.tr'de ve otomasyon dışı tarayıcıda çalışır (05.12.2026). **Analitik başlangıç dönemi 07.12.2026**; öncesi silinmez, karşılaştırmada kullanılmaz |

## Bilinen eksikler (yol haritasında)
- Uzun meta açıklamalar: çok sayıda sayfada açıklama 165 karakteri aşıyor; arama sonucunda kesilebilir (liste: SITE-ENVANTERI.md).
- KVKK ve çerezler sayfasında H1 yok (iki H2 var).
- Search Console sorgu ve gösterim verileri henüz düzenli incelenmiyor.
- İsimsiz vaka analizleri ve ülke sayfaları (Libya, Katar, Irak) henüz yok.
- EN / AR / FA "About" sayfaları Türkçe Hakkımızda anlatısıyla eşit değil.
- Yapay zekâ görünürlüğü düzenli ölçülmüyor (aylık aynı sorularla test önerisi var).
