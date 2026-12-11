# Teknik yapı (mimari)

## Özet
- **Statik site**: sunucu tarafı kod, veritabanı, üyelik, çerez yok. Her şey HTML + CSS + JavaScript.
- **Barındırma**: GitHub Pages (depo `musavir34-sns/sns-site`, dal `main`), alan adı `snsdanismanlik.com.tr` (`CNAME`).
- **Derleme**: `python3 araclar/sayfala.py` kaynak dosyalardan tüm sayfaları, `sitemap.xml`, `robots.txt`, `llms.txt` ve proje belgesi `_belgeler/HESAPLAMA-KAYNAKLARI.md`'yi üretir.
- **Diller**: Türkçe (kök), İngilizce `/en/`, Arapça `/ar/` (sağdan sola), Farsça `/fa/`; sayfalar arası `hreflang`.

## Klasörler

| Yol | Ne | Elle düzenlenir mi? |
| --- | --- | --- |
| `kaynak/tek-sayfa.html` | Türkçe ana sayfa ve bölüm sayfalarının tek kaynağı (menü, Hakkımızda, Hizmetler, Pratik bilgiler, iletişim, ortak betikler) | **Evet** |
| `kaynak/yazilar/*.html` | Türkçe yazılar (başta `<!--META {...} -->`) | **Evet** |
| `kaynak/sayfalar/*.html` | Özel sayfalar (ör. Şirket İşlemleri Rehberi) | **Evet** |
| `kaynak/hesap/*.html` | Hesaplama Merkezi araçları; `index.html` katalog; `_ortak.css`, `_ortak.js` ortak stil ve yardımcılar | **Evet** |
| `kaynak/bulten/AAAA-AA.html` | Aylık bülten içeriği; `_tablolar-AAAA.html`, `_sureler.html` ortak tablolar | **Evet** |
| `kaynak/en`, `kaynak/ar`, `kaynak/fa` | Yabancı dil sayfaları ve yazıları | **Evet** |
| Kökteki bölüm klasörleri (`hizmetler/`, `yazilar/…`, `hesaplama-merkezi/…`, `bulten/…`, `en/` …) | **Üretilen** sayfalar | **Hayır** — `sayfala.py` yazar |
| `bulten/pdf/` | Bülten PDF'leri (`node araclar/bulten_pdf.js`) | Betikle |
| `sosyal/`, `og/` | Sosyal medya görselleri/videoları, paylaşım kartları | Evet |
| `vendor/` | Üçüncü taraf kütüphane (ExcelJS 4.4.0, MIT) | Hayır |
| `araclar/` | Derleme ve otomasyon betikleri | Evet (dikkatle) |
| `_belgeler/` | Proje belgeleri (yayınlanmaz) | Evet |
| `_config.yml` | GitHub Pages ayarı: `kaynak/`, `araclar/`, `README.md` yayından hariç | Dikkatle |

## Derleme betikleri (`araclar/`)
- `sayfala.py`: ana derleme. Menü verisi, sayfa başlıkları, yapılandırılmış veri (AccountingService, Person, Article, FAQPage, WebApplication, BreadcrumbList), Open Graph, hreflang, site haritası (`lastmod` Git tarihinden), Cloudflare ve Metricool ölçüm kodu (`?sayma=1` istisnası; yalnızca snsdanismanlik.com.tr alan adında ve otomasyon tarayıcısı değilken çalışır), araç sayfalarında "Son güncelleme / Hazırlayan" satırı ve "İlgili araçlar" bloğu; yazı ↔ araç bağlantıları `YAZI_ARAC` (Türkçe) ve `YAZI_ARAC_DIL` (yalnızca o dilde çalışan araçlar) tablolarından üretilir, tabloda olmayan yazı veya araç adı derlemeyi durdurur.
- `belge_hesap.py`: araçların formül/kaynak dökümü → `_belgeler/HESAPLAMA-KAYNAKLARI.md` (sayfala.py sonunda otomatik çalışır).
- `belge_envanter.py`: sayfa envanteri ve SEO kontrolleri → `_belgeler/SITE-ENVANTERI.md` (sayfala.py sonunda otomatik çalışır).
- `hesap_testleri.js`: yerel sunucu açıkken her araçta örnek veriyi çalıştırıp girdi/sonuç dökümü → `_belgeler/HESAPLAMA-TESTLERI.md` (elle çalıştırılır; formül değişikliğinden sonra yenilenir).
- `bulten_pdf.js`: `araclar/bulten-baski/*.html` (sayfala.py üretir, Git'e girmez) → `bulten/pdf/SNS-Bulten-<Ay>-<Yıl>.pdf`. Fraunces ve Manrope yazı tiplerinin yerel kurulu olması gerekir.
- `kurlar.py`, `duyurular.py`: otomatik işler (aşağıda).
- `erisim_testi.js`: axe ile erişilebilirlik testi (CI).
- `yazi_inceleme.py`: yazı taslağı inceleme yardımcısı.

## Otomatik işler (GitHub Actions)

| İş akışı | Zaman | Ne yapar |
| --- | --- | --- |
| TCMB kurlarını güncelle | Hafta içi 15:50 (İstanbul) | `kurlar.json` (döviz alış/satış) |
| TÜRMOB ve İSMMMO duyurularını güncelle | Her gün 08:10, 13:10, 18:10 | `duyurular.json` (Gündem ve ana sayfa başlıkları) |
| Erişilebilirlik testi | Her gönderimde | axe testi; hata varsa kırmızı |
| IndexNow bildirimi | Her gönderimde | Değişen adresleri Bing/Yandex'e bildirir |
| pages build and deployment | Her gönderimde | GitHub Pages yayını |

Otomatik işler depoya kendi commit'lerini attığı için yerelde gönderimden önce her zaman:
`git fetch && git rebase origin/main && git -c push.negotiate=true push origin HEAD:main`

## Hesaplama Merkezi
- Araç kaynağı `kaynak/hesap/<ad>.html`; başta `<!--META {"yol","baslik","aciklama"} -->`.
- Sayfa iskeleti: `section.hm` → `hm-yol` (gezinti), `<!--PDFBASLIK-->`, `hm-ust`, `h1`, `hm-giris`, `hm-kart`/`hm-ayar` (girdiler), `hm-izgara`/`hm-kutu` (sonuç kutuları), `hm-tablo`, `hm-formul` (nasıl hesaplanır), `hm-uyari`, `hm-kaynak` (mevzuat), `<!--PDFALT-->`.
- `_ortak.js` yardımcıları: `HM.sayi` (Türkçe sayı okuma), `HM.f` (biçimleme), `HM.pdf` (PDF çıktısı), `HM.kurlar()` (`kurlar.json`), `HM.pbSecenek` (para birimi listesi).
- Katalog (`kaynak/hesap/index.html`): kategori bölümleri (`hk-bolum`) ve kartlar (`hm-arac`); kategori sayıları araç eklendikçe güncellenir.
- Kurulabilir uygulama (PWA): `hesaplama-merkezi/manifest.webmanifest` ve `sw.js`; araçlar bir kez açıldıktan sonra çevrimdışı çalışır. Uygulama içi tarayıcılar (LinkedIn, Instagram vb.) algılanır, Safari/Chrome'da açma yönlendirmesi gösterilir.

## Dış hizmetler
- **Yazı tipleri yerelde** (SNS-UI-008, 11.12.2026): `yazi-tipleri/` (Fraunces, Manrope, JetBrains Mono, Noto Naskh Arabic; WOFF2; OFL lisansları aile klasörlerinde). Üretim `araclar/yazi_tipi_uret.py`, sayfaya ekleme `araclar/yazi_tipleri.py` (satır içi @font-face, ölçüsü eşitlenmiş sistem yedekleri, AR/FA'da Naskh ön yüklemesi). Google Fonts isteği yok. **Google Haritalar** gömülü harita (iletişim).
- **Cloudflare Web Analytics** (çerezsiz, musavir34 hesabı), **Metricool** ziyaret ölçümü (çerezsiz).
- **Microsoft Forms** (okuyucu soruları), **TCMB** (kurlar), **TÜRMOB/İSMMMO** (duyurular).
- Doğrulamalar: Google Search Console, Bing Webmaster, Yandex Webmaster, IndexNow anahtar dosyası.

## Yeni içerik ekleme (kısa)
- **Yazı**: `kaynak/yazilar/<adres>.html` (META + gövde) → `sayfala.py` → test → commit/push → sosyal medya.
- **Araç**: `kaynak/hesap/<ad>.html` (iskelete uygun, formül ve kaynak zorunlu) → katalog kartı ve kategori sayısı → gerekiyorsa menü (`tek-sayfa.html`, `M` verisi) → `sayfala.py` → 1280/390 test.
- **Bülten**: `kaynak/bulten/AAAA-AA.html` (META: ay, ad, özet, başlıklar; `<!--SAYFA-->` ile 3 sayfa) → `sayfala.py` → `node araclar/bulten_pdf.js AAAA-AA` → altbilgi çakışma uyarısı yoksa commit.
