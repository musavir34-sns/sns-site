# SEO, GEO ve AEO durumu

Son güncelleme: 19.12.2026 (SNS-MASTER-R09 madde 7; önceki sürüm 05.12.2026). Sayfa bazında ayrıntı: [SITE-ENVANTERI.md](SITE-ENVANTERI.md) · Son denetim: SNS-D004 (`SNS-MASTER-R07-DENETIM-RAPORU.md` §5) · Takip: `PROJE-DURUMU.md`.

## Uygulanmış olanlar

| Alan | Durum (19.12.2026) |
| --- | --- |
| Tarama erişimi | `robots.txt` tüm botlara açık (arama ve yapay zekâ botları dahil), site haritası bildirili |
| Site haritası | `sitemap.xml`: **119 adres** (05.12'de 100); `lastmod` içerik değişikliğine bağlı, kur bandı güncellemesi `lastmod` değiştirmez (denetim betiği zorunlu kılar) |
| Anlık bildirim | IndexNow (Bing, Yandex vb.) her gönderimde değişen adresleri bildirir |
| Doğrulama | Google Search Console, Bing Webmaster Tools, Yandex Webmaster |
| Yapay zekâ özeti | `llms.txt`: büro kimliği, adres, iletişim, bölüm ve araç listesi; FA sayfalarının tekrarı 12.12.2026'da giderildi (`7e20431`) |
| Dil | TR / EN / AR / FA; karşılıklı `hreflang` ve `x-default`; EN/AR/FA menüde "Hesaplama Merkezi (Türkçe)" bağlantısı `hreflang="tr"` ile (12.12.2026) |
| Yapılandırılmış veri | AccountingService ve Person (her sayfa), Article (yazılar), FAQPage (SSS'li sayfalar), WebApplication + BreadcrumbList (araçlar) |
| Kimlik tutarlılığı | Unvan, sicil no, adres, telefon ve e-posta tüm sayfalarda, llms.txt'de ve yapılandırılmış veride aynı; EN/AR/FA telefon ve WhatsApp tıklanabilir (12.12.2026) |
| Yazar ve güncellik | Araçlarda "Son güncelleme / Hazırlayan"; yazılarda yazar ve tarih; Hakkımızda'da birinci ağızdan özgeçmiş ve belgeli halka arz künyesi |
| Kaynak gösterimi | Araçlarda mevzuat kaynakları ve formüller; döküm: HESAPLAMA-KAYNAKLARI.md |
| Paylaşım | Open Graph / sosyal kartlar, sayfa bazında görsel |
| Teknik | Statik HTML, A1 Plus tasarım (11.12.2026), yazı tipleri sitenin kendi sunucusundan (11.12.2026; Google'a istek yok), mobil uyum (360–1440 px denetimi 12.12.2026), axe erişilebilirlik testi her gönderimde, PWA |
| Ölçüm | Cloudflare Web Analytics ve Metricool. **19.12.2026 canlı ölçümü: sitede 0 çerez, Metricool tarayıcı deposu kullanmıyor** (`KVKK-HAZIRLIK-R09.md` §1). Büro cihazları `?sayma=1` ile hariç; ölçüm kodu yalnız snsdanismanlik.com.tr'de ve otomasyon dışı tarayıcıda çalışır. **Analitik başlangıç dönemi 07.12.2026**; 10.12 (0) ve 11.12 (düşük) Metricool günleri eksik veri sayılır |

## Bilinen eksikler

| Kod | Eksik | Durum |
| --- | --- | --- |
| O-14 | `datePublished` yok (Article); 40 araç + 36 sayfada description 160 karakteri, 79 sayfada title 70 karakteri aşıyor | Ertelendi (12.12 kararı), onay bekliyor |
| O-15 | `sameAs` dillere göre farklı (TR: Google profili, Instagram, Facebook; EN: LinkedIn, X); TR'deki Instagram adresi `serdar.sarac2026` | Ertelendi; profil adları netleşince birlikte |
| — | `/kvkk-ve-cerezler/` sayfasında H1 yok (2 H2) — 19.12.2026'da yeniden doğrulandı | Açık (KVKK metin işiyle birlikte, onayla) |
| SNS-D001 | Search Console sorgu/sayfa verileri düzenli incelenmiyor; dökümü bekleniyor | 21.12.2026 karşılaştırmalı rapor (R09 madde 4) |
| SNS-D008 | Libya ülke sayfası taslakta (`taslak/libya-rehberi`), yayında değil; Katar, Irak yok | Ertelendi; ChatGPT denetimi olmadan yayımlanmaz |
| — | EN/AR/FA "About" sayfaları TR Hakkımızda'dan kısa (yaklaşık 4.000 / 5.000 kelime) | Bilgi; öncelik düşük |
| — | Yapay zekâ görünürlüğü düzenli ölçülmüyor (aylık aynı sorularla test önerisi) | Öneri |
| — | Farsça mesleki unvan önerisi | Ertelendi, Serdar Bey kararı |

## Kaldırılan / güncellenen eski kayıtlar (19.12.2026)

- "Site haritası 100 adres" → 119.
- "Uzun meta açıklamalar 165 karakteri aşıyor" → R07 denetim ölçütü (160 / 70) ve sayıları ile değiştirildi (O-14).
- Ölçüm satırına yazı tipi, çerez ve eksik veri günleri bilgisi eklendi.
